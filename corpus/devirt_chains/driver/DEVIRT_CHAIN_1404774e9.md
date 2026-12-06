# Devirtualized pseudocode — chain driver_1404774e9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404774e9` |
| seed | `0x473ed6fac1b1e5cb` |
| insns_emulated | `3950` |
| expected_insns | `1243` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a72` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1220 |
| raw mem_writes | 6467 |
| stmts after lifting | 2555 |
| constant-only writes before fold | 1287 |
| constant-only writes after fold  | 1287 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 716 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a74
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3158)
    t2 = zext<?>(v3167)
    t3 = zext<?>(v3177)
    t4 = zext<?>(v3180)
    t5 = zext<?>(v3188)
    t6 = zext<?>(v3191)
    t7 = zext<?>(v3201)
    t8 = zext<?>(v3211)
    t9 = concat(0x0, (((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3236)
   t11 = zext<?>(v3245)
   t12 = zext<?>(v3256)
   t13 = zext<?>(v3264)
   t14 = zext<?>(v3272)
   t15 = zext<?>(v3275)
   t16 = zext<?>(v3283)
   t17 = concat(extract<63:8>(v3284), (extract<7:0>(v3283) + extract<7:0>(v3275)))
   t18 = zext<?>(v3301)
   t19 = concat(extract<63:8>(v3212), (((~(v3311) & ~(v3315)) == 1) ? 0x1 : 0x0))
   t20 = concat(extract<63:8>(v3237), ((v3324 == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, ((((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0) & ((v3324 == 1) ? 0x1 : 0x0)))
   t22 = concat(0x0, (((((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0) & ((v3324 == 1) ? 0x1 : 0x0)) | (((~(v3311) & ~(v3315)) == 1) ? 0x1 : 0x0)))
   t23 = concat(0x0, ((((((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0) & ((v3324 == 1) ? 0x1 : 0x0)) | (((~(v3311) & ~(v3315)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3283) + extract<7:0>(v3275))))
   t24 = zext<?>(v3351)
   t25 = zext<?>(v3354)
   t26 = zext<?>(v3366)
   t27 = zext<?>(v3374)
   t28 = (v3384 ^ v3382)
   t29 = (v3386 * v3382)
   t30 = (v3397 >> 0x3c)
   t31 = (v3406 >> 0x20)
   t32 = (v3408 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
   t33 = (v3415 ^ v3393)
   t34 = (v3422 * v3382)
   t35 = (v3437 ^ v3435)
   t36 = (v3441 * v3435)
   t37 = (v3452 >> 0x3c)
   t38 = (v3461 >> 0x20)
   t39 = (v3463 >> (zext<64>(extract<7:0>(v3454)) & 0x3f))
   t40 = (v3470 ^ v3448)
   t41 = (v3477 * v3435)
   t42 = (v3484 ^ v3433)
   t43 = (v3497 ^ v3488)
   t44 = (v3508 ^ v3506)
   t45 = (v3521 * v3506)
   t46 = (v3532 >> 0x3c)
   t47 = (v3541 >> 0x20)
   t48 = (v3543 >> (zext<64>(extract<7:0>(v3534)) & 0x3f))
   t49 = (v3550 ^ v3528)
   t50 = (v3557 * v3506)
   t51 = (v3564 ^ v3495)
   t52 = (v3586 ^ v3568)
   t53 = (v3588 | v3499)
   t54 = concat(0x0, ((v3607 == 1) ? 0x1 : 0x0))
   t55 = (v3613 ^ v3611)
   t56 = (v3615 * v3611)
   t57 = (v3626 >> 0x3c)
   t58 = (v3635 >> 0x20)
   t59 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
   t60 = (v3644 ^ v3622)
   t61 = (v3651 * v3611)
   t62 = (v3658 ^ v3495)
   t63 = concat(0x0, ((v3677 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v3843)
   t65 = (v3099 * v3844)
   t66 = (v3876 + v3862)
   t67 = (v3783 - v3928)
   t68 = (v3943 + v3935)
   t69 = (v3999 >> 0x28)
   t70 = (0x8 + v3175)
   t71 = (v4008 & v4010)
   t72 = zext<?>(v4027)
   t73 = (v4028 << 0x28)
   t74 = (v4036 | v4012)
   t75 = (v4059 - v4043)
   t76 = (v4221 * v4273)
   t77 = (v4265 + v4275)
   t78 = (v4434 * v4273)
   t79 = (v4474 + v4482)
   t80 = (v4618 * v4273)
   t81 = (v4650 + v4658)
   t82 = (v5726 ^ v5722)
   t83 = (v5728 * v5722)
   t84 = (v5739 >> 0x3c)
   t85 = (v5748 >> 0x20)
   t86 = (v5750 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
   t87 = (v5757 ^ v5735)
   t88 = (v5773 ^ v5771)
   t89 = (v5775 * v5771)
   t90 = (v5786 >> 0x3c)
   t91 = (v5795 >> 0x20)
   t92 = (v5797 >> (zext<64>(extract<7:0>(v5788)) & 0x3f))
   t93 = (v5764 * v5722)
   t94 = (v5804 ^ v5782)
   t95 = (v5815 * v5771)
   t96 = (v5822 ^ v5811)
   t97 = (v5835 ^ v5833)
   t98 = (v5837 * v5833)
   t99 = (v5848 >> 0x3c)
  t100 = (v5857 >> 0x20)
  t101 = (v5859 >> (zext<64>(extract<7:0>(v5850)) & 0x3f))
  t102 = (v5873 ^ v5826)
  t103 = (v5866 ^ v5844)
  t104 = (v5882 * v5833)
  t105 = (v5889 ^ v5811)
  t106 = (v5900 ^ v5893)
  t107 = (v5902 | v5875)
  t108 = (v5918 ^ v5916)
  t109 = (v5920 * v5916)
  t110 = (v5931 >> 0x3c)
  t111 = (v5940 >> 0x20)
  t112 = (v5942 >> (zext<64>(extract<7:0>(v5933)) & 0x3f))
  t113 = (v5949 ^ v5927)
  t114 = (v5956 * v5916)
  t115 = (v5963 ^ v5811)
  t116 = (v5974 ^ v5967)
  t117 = (v5976 | v5909)
  t118 = concat(0x0, ((v6026 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v6036)
  t120 = (v6057 ^ v6055)
  t121 = (v6059 * v6055)
  t122 = (v6070 >> 0x3c)
  t123 = (v6079 >> 0x20)
  t124 = (v6081 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
  t125 = (v6088 ^ v6066)
  t126 = (v6095 * v6055)
  t127 = (v6102 ^ v5811)
  t128 = (v6106 - v5714)
  t129 = (v6113 - v6017)
  t130 = (v6129 + v6121)
  t131 = (v6131 * v6037)
  t132 = (v6435 - v6411)
  t133 = (v6482 ^ v6480)
  t134 = (v6484 * v6480)
  t135 = (v6495 >> 0x3c)
  t136 = (v6504 >> 0x20)
  t137 = (v6506 >> (zext<64>(extract<7:0>(v6497)) & 0x3f))
  t138 = (v6513 ^ v6491)
  t139 = (v6520 * v6480)
  t140 = (v6527 ^ v3495)
  t141 = (v6531 - v6431)
  t142 = (v6538 - v6411)
  t143 = (v6577 + v6569)
  t144 = (v6595 + v6411)
  t145 = (v6619 + v6611)
  t146 = (v6862 * v6878)
  t147 = -(v6885)
  t148 = (v6979 - v6997)
  t149 = (v6971 - v6997)
  t150 = (v7031 + v7059)
  t151 = (v7047 - v7059)
  t152 = (v7057 - v7059)
  t153 = (v7071 * v6889)
  t154 = (v7063 + v7087)
  t155 = (v7099 - v7087)
  t156 = (v7211 >> 0x28)
  t157 = zext<?>(v7229)
  t158 = zext<?>(v7232)
  t159 = (v7251 & v7242)
  t160 = (v7201 & v7242)
  t161 = zext<?>(v7282)
  t162 = zext<?>(v7301)
  t163 = (v7302 << 0x28)
  t164 = (v7328 - v7321)
  t165 = zext<?>(v7396)
  t166 = (v7397 << 0x28)
  t167 = -(v7380)
  t168 = (v7429 + v7422)
  t169 = (v7330 - v7449)
  t170 = zext<?>(v7469)
  t171 = zext<?>(v7477)
  t172 = (v7490 * v6878)
  t173 = (v7380 + v7445)
  t174 = (v7507 + v7492)
  t175 = zext<?>(v7539)
  t176 = (v7572 >> 0x1c)
  t177 = zext<?>(v7581)
  t178 = zext<?>(v7584)
  t179 = concat(0x0, (((~(v7601) & ~(v7605)) == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, (((~(v7618) & ~(v7622)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7626)
  t182 = zext<?>(v7637)
  t183 = zext<?>(v7646)
  t184 = (v7647 << 0x1c)
  t185 = zext<?>(v7673)
  t186 = zext<?>(v7681)
  t187 = (v7190 >> 0x38)
  t188 = concat(0x0, extract<7:0>(v7689))
  t189 = concat(0x0, (((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v7722)
  t191 = concat(extract<63:8>(v7723), ((v7736 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, ((((~(v7601) & ~(v7605)) == 1) ? 0x1 : 0x0) & ((v7736 == 1) ? 0x1 : 0x0)))
  t193 = concat(0x0, (((((~(v7601) & ~(v7605)) == 1) ? 0x1 : 0x0) & ((v7736 == 1) ? 0x1 : 0x0)) | (((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0)))
  t194 = concat(extract<63:8>(v7723), (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7764)
  t196 = zext<?>(v7773)
  t197 = concat(extract<63:8>(v7674), ((v7787 == 1) ? 0x1 : 0x0))
  t198 = concat(0x0, (extract<7:0>(v7689) + (((((~(v7601) & ~(v7605)) == 1) ? 0x1 : 0x0) & ((v7736 == 1) ? 0x1 : 0x0)) | (((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0))))
  t199 = concat(0x0, ((((~(v7618) & ~(v7622)) == 1) ? 0x1 : 0x0) & ((v7787 == 1) ? 0x1 : 0x0)))
  t200 = concat(0x0, (((((~(v7618) & ~(v7622)) == 1) ? 0x1 : 0x0) & ((v7787 == 1) ? 0x1 : 0x0)) | (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)))
  t201 = concat(0x0, ((((((~(v7618) & ~(v7622)) == 1) ? 0x1 : 0x0) & ((v7787 == 1) ? 0x1 : 0x0)) | (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7689)))
  t202 = concat(0x0, ((extract<7:0>(v7689) + (((((~(v7601) & ~(v7605)) == 1) ? 0x1 : 0x0) & ((v7736 == 1) ? 0x1 : 0x0)) | (((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0))) - ((((((~(v7618) & ~(v7622)) == 1) ? 0x1 : 0x0) & ((v7787 == 1) ? 0x1 : 0x0)) | (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7689))))
  t203 = (v7837 & v7664)
  t204 = (v7839 - v7380)
  t205 = (v7846 - v7445)
  t206 = zext<?>(v7863)
  t207 = (v7864 << 0x38)
  t208 = (v7854 + v7866)
  t209 = (v7873 - v7492)
  t210 = (v7903 | v6004)
  t211 = (v7914 | v7905)
  t212 = (v7944 * v7937)
  t213 = (v7950 + v7946)
  t214 = (v7975 * v7977)
  t215 = (v8010 * v7977)
  t216 = (v8025 * v8019)
  t217 = (v8027 + v7979)
  t218 = zext<?>(v8048)
  t219 = zext<?>(v8057)
  t220 = (v8066 * v8058)
  t221 = (v8019 * v7973)
  t222 = (v8023 * v8017)
  t223 = (v8072 + v8076)
  t224 = (v8068 + v8080)
  t225 = (v8104 ^ v8100)
  t226 = (v8106 * v8100)
  t227 = (v8117 >> 0x3c)
  t228 = (v8126 >> 0x20)
  t229 = (v8128 >> (zext<64>(extract<7:0>(v8119)) & 0x3f))
  t230 = zext<?>(v8158)
  t231 = zext<?>(v8166)
  t232 = (v8173 ^ v8171)
  t233 = (v8175 * v8171)
  t234 = (v8186 >> 0x3c)
  t235 = (v8195 >> 0x20)
  t236 = (v8197 >> (zext<64>(extract<7:0>(v8188)) & 0x3f))
  t237 = zext<?>(v8211)
  t238 = zext<?>(v8219)
  t239 = zext<?>(v8224)
  t240 = zext<?>(v8234)
  t241 = zext<?>(v8239)
  t242 = zext<?>(v8247)
  t243 = zext<?>(v8255)
  t244 = zext<?>(v8258)
  t245 = zext<?>(v8269)
  t246 = zext<?>(v8280)
  t247 = zext<?>(v8288)
  t248 = zext<?>(v8293)
  t249 = zext<?>(v8303)
  t250 = zext<?>(v8315)
  t251 = concat(0x0, (((~(v8332) & ~(v8336)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v8340)
  t253 = zext<?>(v8349)
  t254 = zext<?>(v8358)
  t255 = zext<?>(v8366)
  t256 = zext<?>(v8374)
  t257 = zext<?>(v8382)
  t258 = zext<?>(v8390)
  t259 = concat(extract<63:8>(v8391), (extract<7:0>(v8390) + extract<7:0>(v8382)))
  t260 = concat(extract<63:8>(v8304), (((~(v8408) & ~(v8412)) == 1) ? 0x1 : 0x0))
  t261 = concat(extract<63:8>(v8341), ((v8497 == 1) ? 0x1 : 0x0))
  t262 = concat(0x0, ((((~(v8332) & ~(v8336)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)))
  t263 = concat(0x0, (((((~(v8332) & ~(v8336)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)) | (((~(v8408) & ~(v8412)) == 1) ? 0x1 : 0x0)))
  t264 = concat(0x0, ((((((~(v8332) & ~(v8336)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)) | (((~(v8408) & ~(v8412)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8390) + extract<7:0>(v8382))))
  t265 = zext<?>(v8525)
  t266 = zext<?>(v8534)
  t267 = zext<?>(v8537)
  t268 = zext<?>(v8545)
  t269 = (v8546 + v8150)
  t270 = (v8607 * v8597)
  t271 = (v8629 - v8614)
  t272 = (v8653 + v8645)
  t273 = (v8695 - v8688)
  t274 = (v8697 + v8705)
  t275 = (v8741 - v8737)
  t276 = (v8749 + v8705)
  t277 = (v8815 * v6878)
  t278 = -(v8823)
  t279 = (v8859 + v8823)
  t280 = (v8883 + v8875)
  t281 = (v9051 * v6037)
  t282 = (v9041 - v9059)
  t283 = (v9071 + v9063)
  t284 = (v9093 + v9085)
  t285 = (v9131 + v9059)
  t286 = (v9163 + v9155)
  t287 = (v9165 + v6633)
  t288 = (v9347 * v9345)
  t289 = (v9353 >> 0x20)
  t290 = (v9362 >> 0x3c)
  t291 = (v9355 >> (zext<64>(extract<7:0>(v9364)) & 0x3f))
  t292 = (v9371 ^ v9349)
  t293 = (v9380 * v9345)
  t294 = (v9387 ^ v9341)
  t295 = (v9343 << 0x30)
  t296 = (v9398 | v9237)
  t297 = (v9412 * v9391)
  t298 = -(v9414)
  t299 = (v9430 * v9391)
  t300 = (v9436 ^ v9341)
  t301 = (v9438 ^ v9432)
  t302 = (v9452 * v9391)
  t303 = (v9458 - v9454)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v3145)
  t389 = extract<55:48>(v3145)
  t390 = extract<47:40>(v3145)
  t391 = extract<39:32>(v3145)
  t392 = extract<31:24>(v3145)
  t393 = extract<23:16>(v3145)
  t394 = extract<15:8>(v3145)
  t395 = (0x45bd9167 * extract<31:0>(v3145))
  t396 = (v3158 & 0x3fff)
  t397 = extract<31:0>((v3159 + v3175))
  t398 = (v3177 & 0x3fff)
  t399 = extract<31:0>(v3175)
  t400 = (v3188 >> 0xe)
  t401 = (v3158 >> 0xe)
  t402 = (v3201 & 0x3fff)
  t403 = (extract<15:0>(v3167) - extract<15:0>(v3180))
  t404 = (v3191 + extract<31:0>(v3234))
  t405 = (v3201 + v3236)
  t406 = (v3245 << 0xe)
  t407 = (v3256 | v3180)
  t408 = (v3272 >> 0x1c)
  t409 = (v3158 >> 0x1c)
  t410 = (v3245 & 0x3fff)
  t411 = (extract<15:0>(v3211) - extract<15:0>(v3301))
  t412 = (v3236 & 0x3fff)
  t413 = ((((((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0) & ((v3324 == 1) ? 0x1 : 0x0)) | (((~(v3311) & ~(v3315)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3283) + extract<7:0>(v3275)))
  t414 = zext<?>(v3350)
  t415 = (v3351 << 0x1c)
  t416 = (v3264 & 0xfffffff)
  t417 = (v3366 | v3354)
  t418 = extract<63:56>(v3439)
  t419 = extract<55:48>(v3439)
  t420 = extract<47:40>(v3439)
  t421 = extract<39:32>(v3439)
  t422 = extract<31:24>(v3374)
  t423 = extract<23:16>(v3374)
  t424 = extract<15:8>(v3374)
  t425 = extract<63:56>(v3495)
  t426 = extract<55:48>(v3495)
  t427 = extract<47:40>(v3495)
  t428 = extract<39:32>(v3495)
  t429 = extract<31:24>(v3495)
  t430 = extract<23:16>(v3495)
  t431 = extract<15:8>(v3495)
  t432 = (v3662 - v3669)
  t433 = extract<63:56>(v3703)
  t434 = extract<55:48>(v3703)
  t435 = extract<47:40>(v3703)
  t436 = extract<39:32>(v3703)
  t437 = extract<31:24>(v3703)
  t438 = extract<23:16>(v3703)
  t439 = extract<15:8>(v3703)
  t440 = extract<63:56>(v3716)
  t441 = extract<55:48>(v3716)
  t442 = extract<47:40>(v3716)
  t443 = extract<39:32>(v3716)
  t444 = extract<31:24>(v3716)
  t445 = extract<23:16>(v3716)
  t446 = extract<15:8>(v3716)
  t447 = extract<63:56>(v3744)
  t448 = extract<55:48>(v3744)
  t449 = extract<47:40>(v3744)
  t450 = extract<39:32>(v3744)
  t451 = extract<31:24>(v3744)
  t452 = extract<23:16>(v3744)
  t453 = extract<15:8>(v3744)
  t454 = extract<63:56>(v3770)
  t455 = extract<55:48>(v3770)
  t456 = extract<47:40>(v3770)
  t457 = extract<39:32>(v3770)
  t458 = extract<31:24>(v3770)
  t459 = extract<23:16>(v3770)
  t460 = extract<15:8>(v3770)
  t461 = extract<63:56>(v3785)
  t462 = extract<55:48>(v3785)
  t463 = extract<47:40>(v3785)
  t464 = extract<39:32>(v3785)
  t465 = extract<31:24>(v3785)
  t466 = extract<23:16>(v3785)
  t467 = extract<15:8>(v3785)
  t468 = extract<63:56>(v3798)
  t469 = extract<55:48>(v3798)
  t470 = extract<47:40>(v3798)
  t471 = extract<39:32>(v3798)
  t472 = extract<31:24>(v3798)
  t473 = extract<23:16>(v3798)
  t474 = extract<15:8>(v3798)
  t475 = extract<63:56>(v3811)
  t476 = extract<55:48>(v3811)
  t477 = extract<47:40>(v3811)
  t478 = extract<39:32>(v3811)
  t479 = extract<31:24>(v3811)
  t480 = extract<23:16>(v3811)
  t481 = extract<15:8>(v3811)
  t482 = (extract<31:0>(v3841) & extract<31:0>(v3609))
  t483 = extract<63:56>(v3844)
  t484 = extract<55:48>(v3844)
  t485 = extract<47:40>(v3844)
  t486 = extract<39:32>(v3844)
  t487 = extract<31:24>(v3843)
  t488 = extract<23:16>(v3843)
  t489 = extract<15:8>(v3843)
  t490 = extract<63:56>(v3175)
  t491 = extract<55:48>(v3175)
  t492 = extract<47:40>(v3175)
  t493 = extract<39:32>(v3175)
  t494 = extract<31:24>(v3175)
  t495 = extract<23:16>(v3175)
  t496 = extract<15:8>(v3175)
  t497 = (v4012 - 0x8)
  t498 = (extract<31:0>(v4001) + zext<?>(v4021))
  t499 = (extract<31:0>(v6034) & 0x1)
  t500 = extract<63:56>(v6037)
  t501 = extract<55:48>(v6037)
  t502 = extract<47:40>(v6037)
  t503 = extract<39:32>(v6037)
  t504 = extract<31:24>(v6036)
  t505 = extract<23:16>(v6036)
  t506 = extract<15:8>(v6036)
  t507 = extract<63:56>(v6633)
  t508 = extract<55:48>(v6633)
  t509 = extract<47:40>(v6633)
  t510 = extract<39:32>(v6633)
  t511 = extract<31:24>(v6633)
  t512 = extract<23:16>(v6633)
  t513 = extract<15:8>(v6633)
  t514 = extract<63:56>(v6878)
  t515 = extract<55:48>(v6878)
  t516 = extract<47:40>(v6878)
  t517 = extract<39:32>(v6878)
  t518 = extract<63:56>(v6924)
  t519 = extract<55:48>(v6924)
  t520 = extract<47:40>(v6924)
  t521 = extract<39:32>(v6924)
  t522 = extract<31:24>(v6924)
  t523 = extract<23:16>(v6924)
  t524 = extract<15:8>(v6924)
  t525 = extract<63:56>(v7113)
  t526 = extract<55:48>(v7113)
  t527 = extract<47:40>(v7113)
  t528 = extract<39:32>(v7113)
  t529 = extract<31:24>(v7113)
  t530 = extract<23:16>(v7113)
  t531 = extract<15:8>(v7113)
  t532 = extract<31:0>(v7213)
  t533 = (v7229 - (v7232 + zext<?>(v7276)))
  t534 = (v7260 - v7253)
  t535 = (v7282 + zext<?>(v7293))
  t536 = (v7282 + zext<?>(v7390))
  t537 = extract<31:0>(v7190)
  t538 = extract<63:56>(v7492)
  t539 = extract<55:48>(v7492)
  t540 = extract<47:40>(v7492)
  t541 = extract<39:32>(v7492)
  t542 = extract<31:24>(v7492)
  t543 = extract<23:16>(v7492)
  t544 = extract<15:8>(v7492)
  t545 = extract<63:56>(v7509)
  t546 = extract<55:48>(v7509)
  t547 = extract<47:40>(v7509)
  t548 = extract<39:32>(v7509)
  t549 = extract<31:24>(v7509)
  t550 = extract<23:16>(v7509)
  t551 = extract<15:8>(v7509)
  t552 = (v7477 & 0xfffffff)
  t553 = extract<31:0>(v7574)
  t554 = -(v7539)
  t555 = (v7581 + extract<31:0>(v7607))
  t556 = (v7626 - v7584)
  t557 = (v7637 - extract<31:0>(v7624))
  t558 = (v7626 & 0xfffffff)
  t559 = (v7646 & 0xfffffff)
  t560 = -(v7673)
  t561 = (extract<31:0>(v7574) + extract<31:0>(v7607))
  t562 = (v7722 & 0xfffffff)
  t563 = (v7681 - v7673)
  t564 = (v7584 + extract<31:0>(v7624))
  t565 = -(v7764)
  t566 = (v7773 & 0xfffffff)
  t567 = ((extract<7:0>(v7689) + (((((~(v7601) & ~(v7605)) == 1) ? 0x1 : 0x0) & ((v7736 == 1) ? 0x1 : 0x0)) | (((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0))) - ((((((~(v7618) & ~(v7622)) == 1) ? 0x1 : 0x0) & ((v7787 == 1) ? 0x1 : 0x0)) | (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7689)))
  t568 = zext<?>(v7862)
  t569 = (0x687a923d + extract<31:0>(v8017))
  t570 = (v8048 + 0x2dc71c5c)
  t571 = (extract<31:0>(v8113) ^ extract<31:0>(v8135))
  t572 = (0x4cdb9dcd * v8158)
  t573 = (extract<31:0>(v8182) ^ extract<31:0>(v8204))
  t574 = (0x24a64631 * v8211)
  t575 = (v8219 ^ v8166)
  t576 = extract<31:0>(v8232)
  t577 = (v8234 & 0x3fff)
  t578 = (v8224 ^ 0x32a1ba07)
  t579 = extract<31:0>((v8248 + v8017))
  t580 = (v8255 + 0xb5901c7d)
  t581 = (v8247 + 0xb5901c7d)
  t582 = (v8258 & 0x3fff)
  t583 = (v8288 >> 0xe)
  t584 = (v8293 & 0x3fff)
  t585 = (v8269 >> 0xe)
  t586 = (extract<15:0>(v8239) - extract<15:0>(v8280))
  t587 = (v8315 + extract<31:0>(v8338))
  t588 = (v8293 + v8340)
  t589 = (0x3fff & v8349)
  t590 = (v8349 << 0xe)
  t591 = (v8366 | v8280)
  t592 = (extract<31:0>(v8291) >> 0x1c)
  t593 = (v8269 >> 0x1c)
  t594 = (extract<15:0>(v8303) - extract<15:0>(v8358))
  t595 = extract<63:56>(v8416)
  t596 = extract<55:48>(v8416)
  t597 = extract<47:40>(v8416)
  t598 = extract<39:32>(v8416)
  t599 = extract<31:24>(v8416)
  t600 = extract<23:16>(v8416)
  t601 = extract<15:8>(v8416)
  t602 = extract<63:56>(v8429)
  t603 = extract<55:48>(v8429)
  t604 = extract<47:40>(v8429)
  t605 = extract<39:32>(v8429)
  t606 = extract<31:24>(v8429)
  t607 = extract<23:16>(v8429)
  t608 = extract<15:8>(v8429)
  t609 = extract<63:56>(v8442)
  t610 = extract<55:48>(v8442)
  t611 = extract<47:40>(v8442)
  t612 = extract<39:32>(v8442)
  t613 = extract<31:24>(v8442)
  t614 = extract<23:16>(v8442)
  t615 = extract<15:8>(v8442)
  t616 = extract<63:56>(v7895)
  t617 = extract<55:48>(v7895)
  t618 = extract<47:40>(v7895)
  t619 = extract<39:32>(v7895)
  t620 = extract<31:24>(v7895)
  t621 = extract<23:16>(v7895)
  t622 = extract<15:8>(v7895)
  t623 = (v8340 & 0x3fff)
  t624 = (v8374 & 0xfffffff)
  t625 = ((((((~(v8332) & ~(v8336)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)) | (((~(v8408) & ~(v8412)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8390) + extract<7:0>(v8382)))
  t626 = zext<?>(v8533)
  t627 = (v8534 << 0x1c)
  t628 = (v8525 | v8537)
  t629 = extract<63:56>(v8567)
  t630 = extract<55:48>(v8567)
  t631 = extract<47:40>(v8567)
  t632 = extract<39:32>(v8567)
  t633 = extract<31:24>(v8567)
  t634 = extract<23:16>(v8567)
  t635 = extract<15:8>(v8567)
  t636 = extract<63:56>(v8667)
  t637 = extract<55:48>(v8667)
  t638 = extract<47:40>(v8667)
  t639 = extract<39:32>(v8667)
  t640 = extract<31:24>(v8667)
  t641 = extract<23:16>(v8667)
  t642 = extract<15:8>(v8667)
  t643 = extract<63:56>(v8897)
  t644 = extract<55:48>(v8897)
  t645 = extract<47:40>(v8897)
  t646 = extract<39:32>(v8897)
  t647 = extract<31:24>(v8897)
  t648 = extract<23:16>(v8897)
  t649 = extract<15:8>(v8897)
  t650 = extract<63:56>(v9219)
  t651 = extract<55:48>(v9219)
  t652 = extract<47:40>(v9219)
  t653 = extract<39:32>(v9219)
  t654 = extract<31:24>(v9219)
  t655 = extract<23:16>(v9219)
  t656 = extract<15:8>(v9219)
  t657 = extract<63:56>(v9227)
  t658 = extract<55:48>(v9227)
  t659 = extract<47:40>(v9227)
  t660 = extract<39:32>(v9227)
  t661 = extract<31:24>(v9227)
  t662 = extract<23:16>(v9227)
  t663 = extract<15:8>(v9227)
  t664 = extract<63:56>(v9259)
  t665 = extract<55:48>(v9259)
  t666 = extract<47:40>(v9259)
  t667 = extract<39:32>(v9259)
  t668 = extract<31:24>(v9259)
  t669 = extract<23:16>(v9259)
  t670 = extract<15:8>(v9259)
  t671 = extract<63:56>(v9257)
  t672 = extract<55:48>(v9257)
  t673 = extract<47:40>(v9257)
  t674 = extract<39:32>(v9257)
  t675 = extract<31:24>(v9257)
  t676 = extract<23:16>(v9257)
  t677 = extract<15:8>(v9257)
  t678 = extract<7:0>(v9405)
  t679 = (0x2 * extract<7:0>(v9405))
  t680 = (0x3 * extract<7:0>(v9405))
  t681 = (0x4 * extract<7:0>(v9405))
  t682 = (0x5 * extract<7:0>(v9405))
  t683 = (0x6 * extract<7:0>(v9405))
  t684 = (0x7 * extract<7:0>(v9405))
  t685 = (0x8 * extract<7:0>(v9405))
  t686 = (0x9 * extract<7:0>(v9405))
  t687 = (0xa * extract<7:0>(v9405))
  t688 = (0xb * extract<7:0>(v9405))
  t689 = (0xc * extract<7:0>(v9405))
  t690 = (0xd * extract<7:0>(v9405))
  t691 = (0xe * extract<7:0>(v9405))
  t692 = (0xf * extract<7:0>(v9405))
  t693 = (0x10 * extract<7:0>(v9405))
  t694 = (0x11 * extract<7:0>(v9405))
  t695 = (0x12 * extract<7:0>(v9405))
  t696 = (0x13 * extract<7:0>(v9405))
  t697 = (0x14 * extract<7:0>(v9405))
  t698 = (0x15 * extract<7:0>(v9405))
  t699 = (0x16 * extract<7:0>(v9405))
  t700 = (0x17 * extract<7:0>(v9405))
  t701 = (0x18 * extract<7:0>(v9405))
  t702 = (0x19 * extract<7:0>(v9405))
  t703 = (0x1a * extract<7:0>(v9405))
  t704 = (0x1b * extract<7:0>(v9405))
  t705 = (0x1c * extract<7:0>(v9405))
  t706 = (0x1d * extract<7:0>(v9405))
  t707 = (0x1e * extract<7:0>(v9405))
  t708 = (0x1f * extract<7:0>(v9405))
  t709 = (0x20 * extract<7:0>(v9405))
  t710 = (0x21 * extract<7:0>(v9405))
  t711 = (0x22 * extract<7:0>(v9405))
  t712 = (0x23 * extract<7:0>(v9405))
  t713 = (0x24 * extract<7:0>(v9405))
  t714 = (0x25 * extract<7:0>(v9405))
  t715 = (0x26 * extract<7:0>(v9405))
  t716 = (0x27 * extract<7:0>(v9405))
  t717 = (0x28 * extract<7:0>(v9405))
  t718 = (0x29 * extract<7:0>(v9405))
  t719 = (0x2a * extract<7:0>(v9405))
  t720 = (0x2b * extract<7:0>(v9405))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14137eef7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408f4b92: mov rbp, rsp
    rbp = v2770;

    // 0x1408f4b9c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1408f4bd4: mov rsi, rdx
    rsi = v2834;

    // 0x1408f4bf1: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1408f4c12: mov rcx, rdx
    rcx = v2898;

    // 0x1408f4c15: or rcx, rsi
    rcx = v2836;

    // 0x1408f4c22: mov rax, r9
    rax = v2922;

    // 0x1408f4c35: imul rdx, rcx
    rdx = v2942;

    // 0x1408f4c49: mov rdx, rdi
    rdx = v2792;

    // 0x1408f4c5f: imul r9, rcx
    r9 = v2991;

    // 0x1408f4c86: mov rsi, rdx
    rsi = v2972;

    // 0x1408f4c98: mov rax, r11
    rax = v2879;

    // 0x1408f4cb2: mov rax, rdx
    rax = v3055;

    // 0x1408f4cca: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1408f4cd9: imul ecx, eax
    rcx = t1;

    // 0x1408f4ce1: mov r14d, ecx
    r14 = t1;

    // 0x1408f4ce4: and r14d, ebx
    r14 = t2;

    // 0x1408f4ce7: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1408f4cec: lea r13d, [rcx + rsi]
    r13 = t3;

    // 0x1408f4cf0: and r13d, ebx
    r13 = t4;

    // 0x1408f4cf3: mov r11d, esi
    r11 = t5;

    // 0x1408f4cf6: shr r11d, 0xe
    r11 = t6;

    // 0x1408f4cfa: mov eax, ecx
    rax = t1;

    // 0x1408f4cfc: shr eax, 0xe
    rax = t7;

    // 0x1408f4cff: mov edx, eax
    rdx = t7;

    // 0x1408f4d01: and edx, ebx
    rdx = t8;

    // 0x1408f4d09: seta bl
    rbx = t9;

    // 0x1408f4d0c: add r11d, ebx
    r11 = t10;

    // 0x1408f4d0f: add eax, r11d
    rax = t11;

    // 0x1408f4d12: mov r14d, eax
    r14 = t11;

    // 0x1408f4d15: shl eax, 0xe
    rax = t12;

    // 0x1408f4d18: or eax, r13d
    rax = t13;

    // 0x1408f4d1b: mov r13d, esi
    r13 = t14;

    // 0x1408f4d1e: shr r13d, 0x1c
    r13 = t15;

    // 0x1408f4d22: shr ecx, 0x1c
    rcx = t16;

    // 0x1408f4d25: add cl, r13b
    rcx = t17;

    // 0x1408f4d2e: and r14d, r13d
    r14 = t18;

    // 0x1408f4d35: seta dl
    rdx = t19;

    // 0x1408f4d3f: sete r11b
    r11 = t20;

    // 0x1408f4d43: and bl, r11b
    rbx = t21;

    // 0x1408f4d46: or bl, dl
    rbx = t22;

    // 0x1408f4d48: add bl, cl
    rbx = t23;

    // 0x1408f4d4a: movzx edx, bl
    rdx = t24;

    // 0x1408f4d4d: shl edx, 0x1c
    rdx = t25;

    // 0x1408f4d55: mov rbx, rax
    rbx = v3265;

    // 0x1408f4d58: and ebx, ecx
    rbx = t26;

    // 0x1408f4d5a: or ebx, edx
    rbx = t27;

    // 0x1408f4d66: mov r11, rbx
    r11 = v3375;

    // 0x1408f4d69: xor r11, rax
    r11 = t28;

    // 0x1408f4d6c: imul r11, rax
    r11 = t29;

    // 0x1408f4d70: mov rcx, r11
    rcx = v3393;

    // 0x1408f4d73: shr rcx, 0x3c
    rcx = t30;

    // 0x1408f4d77: mov rdx, r11
    rdx = v3393;

    // 0x1408f4d7a: shr rdx, 0x20
    rdx = t31;

    // 0x1408f4d7e: shr rdx, cl
    rdx = t32;

    // 0x1408f4d81: xor rdx, r11
    rdx = t33;

    // 0x1408f4d84: imul rdx, rax
    rdx = t34;

    // 0x1408f4d88: mov r14, rdx
    r14 = v3429;

    // 0x1408f4d95: mov r11, rbx
    r11 = v3375;

    // 0x1408f4d98: mov rdx, rbx
    rdx = v3375;

    // 0x1408f4d9b: xor r11, rax
    r11 = t35;

    // 0x1408f4d9e: imul r11, rax
    r11 = t36;

    // 0x1408f4da2: mov rcx, r11
    rcx = v3448;

    // 0x1408f4da5: shr rcx, 0x3c
    rcx = t37;

    // 0x1408f4da9: mov rbx, r11
    rbx = v3448;

    // 0x1408f4dac: shr rbx, 0x20
    rbx = t38;

    // 0x1408f4db0: shr rbx, cl
    rbx = t39;

    // 0x1408f4db3: xor rbx, r11
    rbx = t40;

    // 0x1408f4db6: imul rbx, rax
    rbx = t41;

    // 0x1408f4dba: xor rbx, r14
    rbx = t42;

    // 0x1408f4dbd: mov r13, r14
    r13 = v3433;

    // 0x1408f4dca: xor rax, rbx
    rax = t43;

    // 0x1408f4dd7: mov rbx, rdx
    rbx = v3439;

    // 0x1408f4de1: xor rbx, r11
    rbx = t44;

    // 0x1408f4de4: imul rbx, r11
    rbx = t45;

    // 0x1408f4de8: mov rcx, rbx
    rcx = v3528;

    // 0x1408f4deb: shr rcx, 0x3c
    rcx = t46;

    // 0x1408f4def: mov r14, rbx
    r14 = v3528;

    // 0x1408f4df2: shr r14, 0x20
    r14 = t47;

    // 0x1408f4df6: shr r14, cl
    r14 = t48;

    // 0x1408f4df9: xor r14, rbx
    r14 = t49;

    // 0x1408f4dfc: imul r14, r11
    r14 = t50;

    // 0x1408f4e00: xor r14, r13
    r14 = t51;

    // 0x1408f4e11: xor rcx, r14
    rcx = t52;

    // 0x1408f4e16: or rcx, rax
    rcx = t53;

    // 0x1408f4e19: sete bl
    rbx = t54;

    // 0x1408f4e26: mov r11, rdx
    r11 = v3439;

    // 0x1408f4e29: xor r11, rax
    r11 = t55;

    // 0x1408f4e2c: imul r11, rax
    r11 = t56;

    // 0x1408f4e30: mov rcx, r11
    rcx = v3622;

    // 0x1408f4e33: shr rcx, 0x3c
    rcx = t57;

    // 0x1408f4e37: mov r14, r11
    r14 = v3622;

    // 0x1408f4e3a: shr r14, 0x20
    r14 = t58;

    // 0x1408f4e3e: shr r14, cl
    r14 = t59;

    // 0x1408f4e41: xor r14, r11
    r14 = t60;

    // 0x1408f4e44: imul r14, rax
    r14 = t61;

    // 0x1408f4e48: xor r14, r13
    r14 = t62;

    // 0x1408f4e5f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1408f4e6a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1408f4e73: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1408f4e85: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1408f4e8d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1408f4e9c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1408f4eab: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1408f4eba: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1408f4ec2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1408f4ece: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1408f4edd: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1408f4f06: sete al
    rax = t63;

    // 0x1408f4f09: and eax, ebx
    rax = t64;

    // 0x1408f4f0f: imul r15, rax
    r15 = t65;

    // 0x1408f4f13: mov r13, qword ptr [rbp - 0x58]
    r13 = v3109;

    // 0x1408f4f1d: add rdi, r15
    rdi = t66;

    // 0x1408f4f20: mov r12, qword ptr [rbp - 0x60]
    r12 = v2879;

    // 0x1408f4f2a: mov r15, qword ptr [rbp - 8]
    r15 = v3020;

    // 0x1408f4f32: add r8, rdi
    r8 = v3902;

    // 0x1408f4f3f: mov r10, qword ptr [rbp - 0x38]
    r10 = v2972;

    // 0x1408f4f46: sub rcx, rax
    rcx = t67;

    // 0x1408f4f53: add rdx, rcx
    rdx = t68;

    // 0x1408f4f67: add rcx, rdx
    rcx = v3955;

    // 0x1408f4f7c: mov rax, rsi
    rax = v3175;

    // 0x1408f4f7f: shr rax, 0x28
    rax = t69;

    // 0x1408f4f83: lea rcx, [rsi + 8]
    rcx = t70;

    // 0x1408f4f91: and rcx, rdx
    rcx = t71;

    // 0x1408f4f98: adc eax, 0
    rax = t72;

    // 0x1408f4f9b: shl rax, 0x28
    rax = t73;

    // 0x1408f4f9f: or rax, rcx
    rax = t74;

    // 0x1408f4faf: sub rdx, rax
    rdx = t75;

    // 0x1408f4feb: mov rcx, r14
    rcx = v3742;

    // 0x1408f4ff1: mov rdx, rcx
    rdx = v4123;

    // 0x1408f500a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2866;

    // 0x1408f500e: imul rax, rbx
    rax = v4141;

    // 0x1408f5022: mov rdx, r14
    rdx = v3742;

    // 0x1408f504f: mov r15, qword ptr [rbp - 0x30]
    r15 = v2834;

    // 0x1408f5053: imul rdi, r15
    rdi = v4182;

    // 0x1408f5057: mov r11, r13
    r11 = v3866;

    // 0x1408f505a: mov rsi, r13
    rsi = v3866;

    // 0x1408f5070: mov r13, qword ptr [rbp - 0x28]
    r13 = v3844;

    // 0x1408f5074: imul r9, r13
    r9 = t76;

    // 0x1408f5078: add r8, r9
    r8 = t77;

    // 0x1408f5081: mov r9, qword ptr [rbp - 8]
    r9 = v3020;

    // 0x1408f5089: add rax, r8
    rax = v4295;

    // 0x1408f50de: imul rax, rbx
    rax = v4368;

    // 0x1408f5112: imul rcx, r15
    rcx = v4407;

    // 0x1408f5116: mov rsi, r11
    rsi = v4243;

    // 0x1408f512c: imul rdx, r13
    rdx = t78;

    // 0x1408f5130: add rdi, rdx
    rdi = t79;

    // 0x1408f513d: add rax, rdi
    rax = v4502;

    // 0x1408f516a: imul rsi, rbx
    rsi = v4550;

    // 0x1408f5181: mov r8, rsi
    r8 = v4562;

    // 0x1408f51af: mov rdi, r15
    rdi = v4237;

    // 0x1408f51b2: imul rcx, r15
    rcx = v4591;

    // 0x1408f51c9: imul rsi, r13
    rsi = t80;

    // 0x1408f51cd: add rdx, rsi
    rdx = t81;

    // 0x1408f51da: add r8, rdx
    r8 = v4678;

    // 0x1408f520b: imul rcx, rbx
    rcx = v4737;

    // 0x1408f520f: mov r15, rbx
    r15 = v4166;

    // 0x1408f5232: imul rsi, rdi
    rsi = v4778;

    // 0x1408f5236: mov r12, rdi
    r12 = v4626;

    // 0x1408f5274: add rdx, rdi
    rdx = v4845;

    // 0x1408f5288: mov r8, qword ptr [rbp - 0x90]
    r8 = v4319;

    // 0x1408f528f: mov rsi, r8
    rsi = v4878;

    // 0x1408f5292: xor rsi, rdx
    rsi = v4876;

    // 0x1408f5299: mov rcx, rsi
    rcx = v4889;

    // 0x1408f52a0: mov rdi, rsi
    rdi = v4889;

    // 0x1408f52b4: mov r10, r8
    r10 = v4878;

    // 0x1408f52b7: xor r10, r9
    r10 = v4918;

    // 0x1408f52be: mov rcx, r10
    rcx = v4929;

    // 0x1408f52c5: mov r11, r10
    r11 = v4929;

    // 0x1408f52e7: mov r9, r8
    r9 = v4878;

    // 0x1408f52ea: xor r9, rsi
    r9 = v4980;

    // 0x1408f52f1: mov rcx, r9
    rcx = v4991;

    // 0x1408f52f8: mov rdx, r9
    rdx = v4991;

    // 0x1408f5316: mov r9, r8
    r9 = v4878;

    // 0x1408f5319: xor r9, rsi
    r9 = v5038;

    // 0x1408f5320: mov rcx, r9
    rcx = v5049;

    // 0x1408f5327: mov r10, r9
    r10 = v5049;

    // 0x1408f537f: mov r10, r8
    r10 = v4878;

    // 0x1408f5382: xor r10, r9
    r10 = v5158;

    // 0x1408f5389: mov rcx, r10
    rcx = v5169;

    // 0x1408f5390: mov r11, r10
    r11 = v5169;

    // 0x1408f53bb: mov r14, rcx
    r14 = v5230;

    // 0x1408f53cc: mov r13, qword ptr [rbp - 0x48]
    r13 = v3729;

    // 0x1408f53d0: mov r9, r13
    r9 = v5252;

    // 0x1408f53da: mov rcx, r9
    rcx = v5263;

    // 0x1408f53e1: mov rdi, r9
    rdi = v5263;

    // 0x1408f53f5: mov r11, r13
    r11 = v5252;

    // 0x1408f53ff: mov rcx, r11
    rcx = v5303;

    // 0x1408f5406: mov rbx, r11
    rbx = v5303;

    // 0x1408f542e: mov r8, rcx
    r8 = v5363;

    // 0x1408f5442: mov r9, r13
    r9 = v5252;

    // 0x1408f544c: mov rcx, r9
    rcx = v5394;

    // 0x1408f5453: mov r10, r9
    r10 = v5394;

    // 0x1408f5474: mov r11, rcx
    r11 = v5443;

    // 0x1408f5488: mov r9, r13
    r9 = v5252;

    // 0x1408f5492: mov rcx, r9
    rcx = v5474;

    // 0x1408f5499: mov r10, r9
    r10 = v5474;

    // 0x1408f54ba: mov r10, rcx
    r10 = v5523;

    // 0x1408f54c8: mov r14, qword ptr [rbp - 0x38]
    r14 = v2972;

    // 0x1408f54e0: sub rsi, rdx
    rsi = v5569;

    // 0x1408f54e3: imul rsi, rcx
    rsi = v5571;

    // 0x1408f54e7: mov rcx, r11
    rcx = v5450;

    // 0x1408f54f7: mov rbx, r9
    rbx = v5606;

    // 0x1408f550b: mov rcx, r13
    rcx = v5619;

    // 0x1408f5512: mov r11, r13
    r11 = v5619;

    // 0x1408f552d: add rsi, rdx
    rsi = v5579;

    // 0x1408f5544: add rdx, rsi
    rdx = v5684;

    // 0x1408f5551: mov r15, qword ptr [rbp - 0x40]
    r15 = v3175;

    // 0x1408f5555: mov rdi, r15
    rdi = v5724;

    // 0x1408f5558: xor rdi, rsi
    rdi = t82;

    // 0x1408f555b: imul rdi, rsi
    rdi = t83;

    // 0x1408f555f: mov rcx, rdi
    rcx = v5735;

    // 0x1408f5562: shr rcx, 0x3c
    rcx = t84;

    // 0x1408f5566: mov r9, rdi
    r9 = v5735;

    // 0x1408f5569: shr r9, 0x20
    r9 = t85;

    // 0x1408f556d: shr r9, cl
    r9 = t86;

    // 0x1408f5570: xor r9, rdi
    r9 = t87;

    // 0x1408f557d: mov r11, r15
    r11 = v5724;

    // 0x1408f5580: xor r11, r10
    r11 = t88;

    // 0x1408f5583: imul r11, r10
    r11 = t89;

    // 0x1408f5587: mov rcx, r11
    rcx = v5782;

    // 0x1408f558a: shr rcx, 0x3c
    rcx = t90;

    // 0x1408f558e: mov rdi, r11
    rdi = v5782;

    // 0x1408f5591: shr rdi, 0x20
    rdi = t91;

    // 0x1408f5595: shr rdi, cl
    rdi = t92;

    // 0x1408f5598: imul r9, rsi
    r9 = t93;

    // 0x1408f559c: xor rdi, r11
    rdi = t94;

    // 0x1408f559f: imul rdi, r10
    rdi = t95;

    // 0x1408f55a3: xor rdi, r9
    rdi = t96;

    // 0x1408f55b0: mov r10, r15
    r10 = v5724;

    // 0x1408f55b3: xor r10, rsi
    r10 = t97;

    // 0x1408f55b6: imul r10, rsi
    r10 = t98;

    // 0x1408f55ba: mov rcx, r10
    rcx = v5844;

    // 0x1408f55bd: shr rcx, 0x3c
    rcx = t99;

    // 0x1408f55c1: mov r11, r10
    r11 = v5844;

    // 0x1408f55c4: shr r11, 0x20
    r11 = t100;

    // 0x1408f55c8: shr r11, cl
    r11 = t101;

    // 0x1408f55d5: xor rcx, rdi
    rcx = t102;

    // 0x1408f55d8: xor r11, r10
    r11 = t103;

    // 0x1408f55db: imul r11, rsi
    r11 = t104;

    // 0x1408f55df: xor r11, r9
    r11 = t105;

    // 0x1408f55ec: xor rsi, r11
    rsi = t106;

    // 0x1408f55ef: or rsi, rcx
    rsi = t107;

    // 0x1408f55fc: mov r10, r15
    r10 = v5724;

    // 0x1408f55ff: xor r10, rdi
    r10 = t108;

    // 0x1408f5602: imul r10, rdi
    r10 = t109;

    // 0x1408f5606: mov rcx, r10
    rcx = v5927;

    // 0x1408f5609: shr rcx, 0x3c
    rcx = t110;

    // 0x1408f560d: mov r11, r10
    r11 = v5927;

    // 0x1408f5610: shr r11, 0x20
    r11 = t111;

    // 0x1408f5614: shr r11, cl
    r11 = t112;

    // 0x1408f5617: xor r11, r10
    r11 = t113;

    // 0x1408f561a: imul r11, rdi
    r11 = t114;

    // 0x1408f561e: xor r11, r9
    r11 = t115;

    // 0x1408f562b: xor rcx, r11
    rcx = t116;

    // 0x1408f562e: mov r10, r12
    r10 = v4790;

    // 0x1408f564c: imul rdi, r8
    rdi = v5996;

    // 0x1408f5650: or rcx, rsi
    rcx = t117;

    // 0x1408f5667: sete r8b
    r8 = t118;

    // 0x1408f566b: and r8d, r10d
    r8 = t119;

    // 0x1408f567c: mov r10, r15
    r10 = v5724;

    // 0x1408f567f: xor r10, rax
    r10 = t120;

    // 0x1408f5682: imul r10, rax
    r10 = t121;

    // 0x1408f5686: mov rcx, r10
    rcx = v6066;

    // 0x1408f5689: shr rcx, 0x3c
    rcx = t122;

    // 0x1408f568d: mov rsi, r10
    rsi = v6066;

    // 0x1408f5690: shr rsi, 0x20
    rsi = t123;

    // 0x1408f5694: shr rsi, cl
    rsi = t124;

    // 0x1408f5697: xor rsi, r10
    rsi = t125;

    // 0x1408f569a: imul rsi, rax
    rsi = t126;

    // 0x1408f569e: xor rsi, r9
    rsi = t127;

    // 0x1408f56a1: sub rsi, rdx
    rsi = t128;

    // 0x1408f56a4: sub rsi, rdi
    rsi = t129;

    // 0x1408f56b1: add r9, rsi
    r9 = t130;

    // 0x1408f56be: mov r15, r11
    r15 = v6030;

    // 0x1408f56c1: mov rax, r11
    rax = v6030;

    // 0x1408f56c4: xor rax, r10
    rax = v6139;

    // 0x1408f56cb: mov rcx, rax
    rcx = v6152;

    // 0x1408f56d2: mov rsi, rax
    rsi = v6152;

    // 0x1408f56e9: mov rbx, r15
    rbx = v6141;

    // 0x1408f56ec: xor rbx, r11
    rbx = v6188;

    // 0x1408f56f3: mov rcx, rbx
    rcx = v6199;

    // 0x1408f56fa: mov rax, rbx
    rax = v6199;

    // 0x1408f571c: mov r11, r15
    r11 = v6141;

    // 0x1408f5723: xor r11, r10
    r11 = v6250;

    // 0x1408f572a: mov rcx, r11
    rcx = v6272;

    // 0x1408f5731: mov rbx, r11
    rbx = v6272;

    // 0x1408f576c: mov r11, r15
    r11 = v6141;

    // 0x1408f576f: xor r11, r10
    r11 = v6344;

    // 0x1408f5776: mov rcx, r11
    rcx = v6355;

    // 0x1408f577d: mov rbx, r11
    rbx = v6355;

    // 0x1408f579e: imul r9, r8
    r9 = t131;

    // 0x1408f57bd: sub rax, r9
    rax = t132;

    // 0x1408f57c0: mov rcx, qword ptr [rbp - 8]
    rcx = v3020;

    // 0x1408f57c7: mov r15, qword ptr [rbp - 0x28]
    r15 = v3844;

    // 0x1408f57dc: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3439;

    // 0x1408f57e3: xor r11, r10
    r11 = t133;

    // 0x1408f57e6: imul r11, r10
    r11 = t134;

    // 0x1408f57ea: mov rcx, r11
    rcx = v6491;

    // 0x1408f57ed: shr rcx, 0x3c
    rcx = t135;

    // 0x1408f57f1: mov rbx, r11
    rbx = v6491;

    // 0x1408f57f4: shr rbx, 0x20
    rbx = t136;

    // 0x1408f57f8: shr rbx, cl
    rbx = t137;

    // 0x1408f57fb: xor rbx, r11
    rbx = t138;

    // 0x1408f57fe: imul rbx, r10
    rbx = t139;

    // 0x1408f5802: xor rbx, qword ptr [rbp - 0x78]
    rbx = t140;

    // 0x1408f5806: sub rbx, rsi
    rbx = t141;

    // 0x1408f5811: sub rbx, r9
    rbx = t142;

    // 0x1408f5814: sub rbx, rax
    rbx = v6561;

    // 0x1408f5821: add rcx, rbx
    rcx = t143;

    // 0x1408f582e: add rdx, r9
    rdx = t144;

    // 0x1408f5831: add rdx, rax
    rdx = v6603;

    // 0x1408f583e: add rax, rdx
    rax = t145;

    // 0x1408f5845: add rax, rcx
    rax = v6621;

    // 0x1408f584c: mov r11, qword ptr [rbp - 0x50]
    r11 = v3703;

    // 0x1408f5850: mov r12, qword ptr [rbp - 0x90]
    r12 = v4319;

    // 0x1408f5857: sub r11, r12
    r11 = v6652;

    // 0x1408f585a: mov r15, qword ptr [rbp - 0x60]
    r15 = v5230;

    // 0x1408f585e: mov rdx, r15
    rdx = v6664;

    // 0x1408f586e: mov r8, r12
    r8 = v6654;

    // 0x1408f5878: sub r8, rax
    r8 = v6691;

    // 0x1408f5880: add rdx, r8
    rdx = v6708;

    // 0x1408f5883: sub r11, rdx
    r11 = v6656;

    // 0x1408f588f: mov rdx, r12
    rdx = v6654;

    // 0x1408f5895: mov rsi, r11
    rsi = v6720;

    // 0x1408f5898: mov r10, qword ptr [rbp - 0x18]
    r10 = v5648;

    // 0x1408f58a0: sub rdx, rax
    rdx = v6747;

    // 0x1408f58a3: sub rdx, r8
    rdx = v6762;

    // 0x1408f58af: mov rdi, r12
    rdi = v6654;

    // 0x1408f58b5: sub rdx, rsi
    rdx = v6770;

    // 0x1408f58b8: mov r9, qword ptr [rbp - 0x10]
    r9 = v6004;

    // 0x1408f58c0: sub rdi, rax
    rdi = v6797;

    // 0x1408f58c3: sub rdi, r8
    rdi = v6818;

    // 0x1408f58c6: sub rdi, rsi
    rdi = v6826;

    // 0x1408f58cd: sub rdi, rdx
    rdi = v6834;

    // 0x1408f58d0: add r8, rax
    r8 = v6698;

    // 0x1408f58d3: mov rax, r11
    rax = v6720;

    // 0x1408f58d6: sub rax, rcx
    rax = v6860;

    // 0x1408f58d9: add r8, rcx
    r8 = v6842;

    // 0x1408f58dc: or r13, qword ptr [rbp - 0x30]
    r13 = v6037;

    // 0x1408f58e0: imul rax, r13
    rax = t146;

    // 0x1408f58e4: mov r11, r13
    r11 = v6878;

    // 0x1408f58eb: sub rdi, rax
    rdi = t147;

    // 0x1408f58ee: add r8, rax
    r8 = v6885;

    // 0x1408f58f1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6462;

    // 0x1408f58f9: add r8, rdi
    r8 = v6910;

    // 0x1408f5900: mov r13, qword ptr [rbp - 0x58]
    r13 = v6141;

    // 0x1408f5904: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3716;

    // 0x1408f5908: sub rsi, r13
    rsi = v6945;

    // 0x1408f590b: mov rax, r15
    rax = v6664;

    // 0x1408f5912: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3785;

    // 0x1408f5916: sub rdx, r13
    rdx = v6961;

    // 0x1408f5919: sub rdx, rax
    rdx = v6963;

    // 0x1408f591c: sub rsi, rax
    rsi = v6947;

    // 0x1408f591f: add rax, r13
    rax = v6943;

    // 0x1408f5922: mov rcx, rdx
    rcx = v6971;

    // 0x1408f5925: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6995;

    // 0x1408f592a: add rax, rcx
    rax = v6997;

    // 0x1408f592d: sub rsi, rcx
    rsi = t148;

    // 0x1408f5930: sub rdx, rcx
    rdx = t149;

    // 0x1408f5933: mov rcx, rsi
    rcx = v7009;

    // 0x1408f593a: add rax, rcx
    rax = v7001;

    // 0x1408f593d: sub rdx, rcx
    rdx = v7017;

    // 0x1408f5940: sub rsi, rcx
    rsi = v7009;

    // 0x1408f5943: mov rcx, rdx
    rcx = v7039;

    // 0x1408f5946: mov r14, rdx
    r14 = v7039;

    // 0x1408f5949: imul rcx, r9
    rcx = v7055;

    // 0x1408f594d: add rax, rcx
    rax = t150;

    // 0x1408f5950: sub rsi, rcx
    rsi = t151;

    // 0x1408f5953: sub r14, rcx
    r14 = t152;

    // 0x1408f5956: imul rsi, r11
    rsi = t153;

    // 0x1408f595a: add rax, rsi
    rax = t154;

    // 0x1408f595d: mov rcx, r14
    rcx = v7079;

    // 0x1408f5960: sub rcx, rsi
    rcx = t155;

    // 0x1408f5967: add rcx, rax
    rcx = v7091;

    // 0x1408f5978: mov r8, qword ptr [rbp - 0x38]
    r8 = v2972;

    // 0x1408f597f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3729;

    // 0x1408f5997: add rdx, rcx
    rdx = v7143;

    // 0x1408f599e: mov r11, r12
    r11 = v6654;

    // 0x1408f59a1: mov rcx, r12
    rcx = v6654;

    // 0x1408f59a4: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3798;

    // 0x1408f59ab: or rcx, r12
    rcx = v7190;

    // 0x1408f59ae: lea r10, [r11 + r12]
    r10 = v7190;

    // 0x1408f59b2: mov rax, r10
    rax = v7199;

    // 0x1408f59b8: mov rdx, r12
    rdx = v7190;

    // 0x1408f59bb: shr rdx, 0x28
    rdx = t156;

    // 0x1408f59bf: mov rsi, r11
    rsi = v7186;

    // 0x1408f59c6: lea ecx, [rsi + rdx]
    rcx = t157;

    // 0x1408f59c9: or esi, edx
    rsi = t158;

    // 0x1408f59cb: mov rdx, r11
    rdx = v7186;

    // 0x1408f59db: mov r9, r12
    r9 = v7190;

    // 0x1408f59de: and r9, rdi
    r9 = t159;

    // 0x1408f59e1: and rax, rdi
    rax = t160;

    // 0x1408f59ea: sbb ecx, esi
    rcx = t161;

    // 0x1408f59ef: mov r15d, ecx
    r15 = t161;

    // 0x1408f59f2: adc r15d, 0
    r15 = t162;

    // 0x1408f59fb: shl r15, 0x28
    r15 = t163;

    // 0x1408f59ff: or r15, r10
    r15 = v7314;

    // 0x1408f5a02: mov r14, qword ptr [rbp - 0x88]
    r14 = v3744;

    // 0x1408f5a09: sub r14, r15
    r14 = t164;

    // 0x1408f5a14: or r13, qword ptr [rbp - 0xa0]
    r13 = v2898;

    // 0x1408f5a1b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5648;

    // 0x1408f5a1f: or rdi, r13
    rdi = v7347;

    // 0x1408f5a26: mov rsi, r14
    rsi = v7330;

    // 0x1408f5a2d: add r15, rsi
    r15 = v7321;

    // 0x1408f5a33: adc ecx, 0
    rcx = t165;

    // 0x1408f5a40: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4690;

    // 0x1408f5a44: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4857;

    // 0x1408f5a4f: shl rcx, 0x28
    rcx = t166;

    // 0x1408f5a53: sub r10, r15
    r10 = t167;

    // 0x1408f5a56: add r10, rcx
    r10 = t168;

    // 0x1408f5a59: imul r10, qword ptr [rbp - 0x10]
    r10 = v7437;

    // 0x1408f5a5e: add rsi, r10
    rsi = v7445;

    // 0x1408f5a61: sub r14, rsi
    r14 = t169;

    // 0x1408f5a64: mov rsi, r11
    rsi = v7186;

    // 0x1408f5a69: or eax, r12d
    rax = t170;

    // 0x1408f5a6c: lea r9d, [r11 + r12]
    r9 = t171;

    // 0x1408f5a70: mov edi, r9d
    rdi = t171;

    // 0x1408f5a76: mov rcx, r14
    rcx = v7457;

    // 0x1408f5a79: imul rcx, qword ptr [rbp - 0x50]
    rcx = t172;

    // 0x1408f5a85: lea rax, [r15 + r10]
    rax = t173;

    // 0x1408f5a89: add rax, rcx
    rax = t174;

    // 0x1408f5a99: and edi, ecx
    rdi = t175;

    // 0x1408f5a9e: mov r8, r11
    r8 = v7186;

    // 0x1408f5aab: mov rdx, r12
    rdx = v7190;

    // 0x1408f5aae: shr rdx, 0x1c
    rdx = t176;

    // 0x1408f5ab2: lea ebx, [r8 + rdx]
    rbx = t177;

    // 0x1408f5ab6: or r8d, edx
    r8 = t178;

    // 0x1408f5abd: seta cl
    rcx = t179;

    // 0x1408f5ac5: seta al
    rax = t180;

    // 0x1408f5ac8: add ebx, ecx
    rbx = t181;

    // 0x1408f5aca: mov edi, ebx
    rdi = t181;

    // 0x1408f5acc: sub ebx, r8d
    rbx = t182;

    // 0x1408f5acf: sub ebx, eax
    rbx = t183;

    // 0x1408f5ad1: mov r11d, ebx
    r11 = t183;

    // 0x1408f5ad4: shl rbx, 0x1c
    rbx = t184;

    // 0x1408f5ad8: or r9, rbx
    r9 = v7657;

    // 0x1408f5ae0: and edi, ebx
    rdi = t185;

    // 0x1408f5ae2: and r11d, ebx
    r11 = t186;

    // 0x1408f5ae5: shr r12, 0x38
    r12 = t187;

    // 0x1408f5aef: or bl, r12b
    rbx = t188;

    // 0x1408f5af5: seta r14b
    r14 = t189;

    // 0x1408f5af9: add edx, ecx
    rdx = t190;

    // 0x1408f5b01: sete dl
    rdx = t191;

    // 0x1408f5b04: and cl, dl
    rcx = t192;

    // 0x1408f5b06: or cl, r14b
    rcx = t193;

    // 0x1408f5b0c: seta dl
    rdx = t194;

    // 0x1408f5b0f: add r8d, eax
    r8 = t195;

    // 0x1408f5b12: neg r8d
    r8 = t196;

    // 0x1408f5b1c: sete dil
    rdi = t197;

    // 0x1408f5b20: add sil, r12b
    rsi = t188;

    // 0x1408f5b23: add sil, cl
    rsi = t198;

    // 0x1408f5b26: and al, dil
    rax = t199;

    // 0x1408f5b29: or al, dl
    rax = t200;

    // 0x1408f5b2b: add al, bl
    rax = t201;

    // 0x1408f5b2d: sub sil, al
    rsi = t202;

    // 0x1408f5b3a: and r8, r9
    r8 = t203;

    // 0x1408f5b3d: sub r8, r15
    r8 = t204;

    // 0x1408f5b40: sub r8, r10
    r8 = t205;

    // 0x1408f5b43: movzx eax, sil
    rax = t206;

    // 0x1408f5b47: shl rax, 0x38
    rax = t207;

    // 0x1408f5b4b: add r8, rax
    r8 = t208;

    // 0x1408f5b4e: sub r8, qword ptr [rbp - 0x88]
    r8 = t209;

    // 0x1408f5b55: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6462;

    // 0x1408f5b5d: add r8, qword ptr [rbp - 0x70]
    r8 = v7509;

    // 0x1408f5b61: mov r11, qword ptr [rbp - 0x30]
    r11 = v6037;

    // 0x1408f5b65: or r11, qword ptr [rbp - 0x10]
    r11 = t210;

    // 0x1408f5b69: mov rax, qword ptr [rbp - 0x20]
    rax = v5551;

    // 0x1408f5b6d: or rax, qword ptr [rbp - 0x18]
    rax = v7912;

    // 0x1408f5b71: or rax, r11
    rax = t211;

    // 0x1408f5b74: or rax, rcx
    rax = v7921;

    // 0x1408f5b77: mov r9, qword ptr [rbp - 0x40]
    r9 = v6453;

    // 0x1408f5b7b: or rax, r9
    rax = v7928;

    // 0x1408f5b88: imul rcx, rax
    rcx = t212;

    // 0x1408f5b96: add r15, rcx
    r15 = t213;

    // 0x1408f5ba1: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5523;

    // 0x1408f5bbd: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3145;

    // 0x1408f5bc4: imul rcx, rdi
    rcx = t214;

    // 0x1408f5bd2: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2898;

    // 0x1408f5be3: or r13, r11
    r13 = v7905;

    // 0x1408f5be6: mov rsi, rdi
    rsi = v7977;

    // 0x1408f5be9: imul r13, rdi
    r13 = t215;

    // 0x1408f5bfb: imul r14, r13
    r14 = t216;

    // 0x1408f5bff: add r14, rcx
    r14 = t217;

    // 0x1408f5c02: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2972;

    // 0x1408f5c0c: add ecx, esi
    rcx = t218;

    // 0x1408f5c0e: add ecx, 0x2dc71c5c
    rcx = t219;

    // 0x1408f5c1e: imul rdx, rcx
    rdx = t220;

    // 0x1408f5c22: imul r13, rax
    r13 = t221;

    // 0x1408f5c26: imul rdi, rsi
    rdi = t222;

    // 0x1408f5c2a: add r13, rdi
    r13 = t223;

    // 0x1408f5c2d: add rdx, r13
    rdx = t224;

    // 0x1408f5c3e: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3439;

    // 0x1408f5c45: mov rdi, r10
    rdi = v8102;

    // 0x1408f5c48: xor rdi, rax
    rdi = t225;

    // 0x1408f5c4b: imul rdi, rax
    rdi = t226;

    // 0x1408f5c4f: mov rcx, rdi
    rcx = v8113;

    // 0x1408f5c52: shr rcx, 0x3c
    rcx = t227;

    // 0x1408f5c56: mov r9, rdi
    r9 = v8113;

    // 0x1408f5c59: shr r9, 0x20
    r9 = t228;

    // 0x1408f5c5d: shr r9, cl
    r9 = t229;

    // 0x1408f5c60: add r14, rdx
    r14 = v8031;

    // 0x1408f5c63: sub r13, rdx
    r13 = v8080;

    // 0x1408f5c66: xor edi, r9d
    rdi = t230;

    // 0x1408f5c69: imul eax, edi
    rax = t231;

    // 0x1408f5c76: mov r9, r10
    r9 = v8102;

    // 0x1408f5c79: xor r9, rdx
    r9 = t232;

    // 0x1408f5c7c: imul r9, rdx
    r9 = t233;

    // 0x1408f5c80: mov rcx, r9
    rcx = v8182;

    // 0x1408f5c83: shr rcx, 0x3c
    rcx = t234;

    // 0x1408f5c87: mov rdi, r9
    rdi = v8182;

    // 0x1408f5c8a: shr rdi, 0x20
    rdi = t235;

    // 0x1408f5c8e: shr rdi, cl
    rdi = t236;

    // 0x1408f5c91: xor r9d, edi
    r9 = t237;

    // 0x1408f5c94: imul edx, r9d
    rdx = t238;

    // 0x1408f5c98: xor edx, eax
    rdx = t239;

    // 0x1408f5c9a: mov rdi, rsi
    rdi = v8017;

    // 0x1408f5c9d: mov r9d, edi
    r9 = t240;

    // 0x1408f5ca5: and r9d, eax
    r9 = t241;

    // 0x1408f5ca8: xor edx, 0x32a1ba07
    rdx = t242;

    // 0x1408f5cae: lea r10d, [rdx + rsi]
    r10 = t243;

    // 0x1408f5cb2: add r10d, 0xb5901c7d
    r10 = t244;

    // 0x1408f5cb9: mov ecx, edx
    rcx = t242;

    // 0x1408f5cbb: add ecx, 0xb5901c7d
    rcx = t245;

    // 0x1408f5cc6: and r10d, edx
    r10 = t246;

    // 0x1408f5cc9: mov eax, edi
    rax = t247;

    // 0x1408f5ccb: mov r12, rsi
    r12 = v8017;

    // 0x1408f5cce: shr eax, 0xe
    rax = t248;

    // 0x1408f5cd1: mov ebx, eax
    rbx = t248;

    // 0x1408f5cd3: and ebx, edx
    rbx = t249;

    // 0x1408f5cda: mov edi, ecx
    rdi = t245;

    // 0x1408f5cdc: shr edi, 0xe
    rdi = t250;

    // 0x1408f5ce5: seta dl
    rdx = t251;

    // 0x1408f5ce8: add edi, edx
    rdi = t252;

    // 0x1408f5cea: add eax, edi
    rax = t253;

    // 0x1408f5cec: and esi, eax
    rsi = t254;

    // 0x1408f5cee: shl eax, 0xe
    rax = t255;

    // 0x1408f5cf1: or eax, r10d
    rax = t256;

    // 0x1408f5cf4: shr r12d, 0x1c
    r12 = t257;

    // 0x1408f5cf8: shr ecx, 0x1c
    rcx = t258;

    // 0x1408f5cfb: add cl, r12b
    rcx = t259;

    // 0x1408f5d01: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x1408f5d08: mov rsi, qword ptr [rbp - 8]
    rsi = v6633;

    // 0x1408f5d10: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6924;

    // 0x1408f5d19: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7113;

    // 0x1408f5d22: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7167;

    // 0x1408f5d3b: seta bl
    rbx = t260;

    // 0x1408f5d44: sete dil
    rdi = t261;

    // 0x1408f5d48: and dl, dil
    rdx = t262;

    // 0x1408f5d4b: or dl, bl
    rdx = t263;

    // 0x1408f5d4d: add dl, cl
    rdx = t264;

    // 0x1408f5d54: and eax, ecx
    rax = t265;

    // 0x1408f5d56: movzx ecx, dl
    rcx = t266;

    // 0x1408f5d59: shl ecx, 0x1c
    rcx = t267;

    // 0x1408f5d5c: or eax, ecx
    rax = t268;

    // 0x1408f5d5e: add rax, r13
    rax = t269;

    // 0x1408f5d61: mov r15, qword ptr [rbp - 0x28]
    r15 = v6462;

    // 0x1408f5d69: add rax, r14
    rax = v8142;

    // 0x1408f5d74: or r11, qword ptr [rbp - 0x68]
    r11 = v7905;

    // 0x1408f5d78: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3826;

    // 0x1408f5d7f: mov rax, qword ptr [rbp - 0x108]
    rax = v3770;

    // 0x1408f5d86: sub rax, rcx
    rax = v8595;

    // 0x1408f5d89: mov r13, qword ptr [rbp - 0x40]
    r13 = v6453;

    // 0x1408f5d8d: or r11, r13
    r11 = v8586;

    // 0x1408f5d90: imul r11, rax
    r11 = t270;

    // 0x1408f5d9e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2972;

    // 0x1408f5da5: sub rax, rcx
    rax = v8622;

    // 0x1408f5da8: add rcx, r11
    rcx = v8614;

    // 0x1408f5dab: sub rax, r11
    rax = t271;

    // 0x1408f5db8: add rdx, rax
    rdx = t272;

    // 0x1408f5dbf: add rdx, rcx
    rdx = v8637;

    // 0x1408f5dd7: mov r8, qword ptr [rbp - 0x110]
    r8 = v3811;

    // 0x1408f5dde: sub r8, rcx
    r8 = t273;

    // 0x1408f5deb: lea rax, [r8 + rsi]
    rax = t274;

    // 0x1408f5def: mov r11, qword ptr [rbp - 0x60]
    r11 = v5230;

    // 0x1408f5df7: mov r9, qword ptr [rbp - 0x58]
    r9 = v6141;

    // 0x1408f5dfe: sub r9, rax
    r9 = v8717;

    // 0x1408f5e05: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5551;

    // 0x1408f5e09: imul rdx, rbx
    rdx = v8733;

    // 0x1408f5e0d: sub r8, rax
    r8 = v8697;

    // 0x1408f5e10: sub r8, rdx
    r8 = t275;

    // 0x1408f5e13: add r8, rsi
    r8 = t276;

    // 0x1408f5e16: mov rdi, r8
    rdi = v8757;

    // 0x1408f5e19: mov r14, qword ptr [rbp - 0x18]
    r14 = v5648;

    // 0x1408f5e24: sub r9, rdi
    r9 = v8773;

    // 0x1408f5e2a: mov rsi, r9
    rsi = v8789;

    // 0x1408f5e2d: mov r10, r9
    r10 = v8789;

    // 0x1408f5e30: mov r9, qword ptr [rbp - 0x10]
    r9 = v6004;

    // 0x1408f5e38: sub r8, rdi
    r8 = v8757;

    // 0x1408f5e3b: sub r8, rsi
    r8 = v8807;

    // 0x1408f5e3e: imul r8, qword ptr [rbp - 0x50]
    r8 = t277;

    // 0x1408f5e43: add rax, rcx
    rax = v8688;

    // 0x1408f5e49: add rax, rdi
    rax = v8835;

    // 0x1408f5e4c: sub r10, rsi
    r10 = v8799;

    // 0x1408f5e4f: add rax, rsi
    rax = v8843;

    // 0x1408f5e52: sub r10, r8
    r10 = t278;

    // 0x1408f5e55: add rax, r8
    rax = t279;

    // 0x1408f5e62: add rcx, rax
    rcx = t280;

    // 0x1408f5e69: add rcx, r10
    rcx = v8885;

    // 0x1408f5e7e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5114;

    // 0x1408f5e8f: mov rdx, rcx
    rdx = v8928;

    // 0x1408f5ea3: add rcx, rax
    rcx = v8940;

    // 0x1408f5ed4: add rcx, rdx
    rcx = v8983;

    // 0x1408f5ed7: imul rcx, rbx
    rcx = v8985;

    // 0x1408f5eef: sub rdx, rsi
    rdx = v8997;

    // 0x1408f5eff: imul rdi, r9
    rdi = v9029;

    // 0x1408f5f13: imul r8, qword ptr [rbp - 0x30]
    r8 = t281;

    // 0x1408f5f18: sub rdx, r8
    rdx = t282;

    // 0x1408f5f25: add r9, rdx
    r9 = t283;

    // 0x1408f5f2c: sub rdx, r9
    rdx = v9063;

    // 0x1408f5f39: add r10, rdx
    r10 = t284;

    // 0x1408f5f40: add rax, qword ptr [rbp - 0x98]
    rax = v3742;

    // 0x1408f5f4a: add rax, rsi
    rax = v9115;

    // 0x1408f5f50: add rax, r8
    rax = t285;

    // 0x1408f5f53: add rax, r9
    rax = v9139;

    // 0x1408f5f56: add rax, r10
    rax = v9147;

    // 0x1408f5f63: add rcx, rax
    rcx = t286;

    // 0x1408f5f66: add rcx, qword ptr [rbp - 8]
    rcx = t287;

    // 0x1408f5f71: pop rbp
    rbp = v2057;

    // 0x14041689f: mov rsp, r12
    rsp = v8414;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8429;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8442;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8455;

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
    r9 = v7895;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7960;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8567;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8667;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8897;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9213;

    // 0x14014ff7b: mov rax, rcx
    rax = v9207;

    // 0x14014ff88: mov r10, rsi
    r10 = v9341;

    // 0x14014ff8b: imul r10, r8
    r10 = t288;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9349;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t289;

    // 0x14014ff96: mov rcx, r10
    rcx = v9349;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t290;

    // 0x14014ff9d: shr rbx, cl
    rbx = t291;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9263;

    // 0x14014ffa3: xor rbx, r10
    rbx = t292;

    // 0x14014ffa6: imul rbx, r8
    rbx = t293;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t294;

    // 0x14014ffad: shl rax, 0x30
    rax = t295;

    // 0x14014ffb1: or rax, r9
    rax = t296;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t297;

    // 0x14014ffc9: neg rcx
    rcx = t298;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t299;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t300;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t301;

    // 0x14014fff8: imul rdx, rbx
    rdx = t302;

    // 0x140150003: sub r9, rdx
    r9 = t303;

    // 0x140150006: mov rdx, rax
    rdx = v9405;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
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
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x140477500: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14137ef08: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14137ef19: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408f4b91: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408f4bbb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x263e300c16350721;

    // 0x1408f4bce: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x263e300c16350722;

    // 0x1408f4bd7: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2834;

    // 0x1408f4be7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4b8db237abe2f760;

    // 0x1408f4bed: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2866;

    // 0x1408f4c05: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4b8db237abe2f75f;

    // 0x1408f4c0b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2898;

    // 0x1408f4c6f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf06f2b6977793992;

    // 0x1408f4c75: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3020;

    // 0x1408f4c89: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xd9;
    *(uint8_t*)0x7fff001fedfe = 0x60;
    *(uint8_t*)0x7fff001fedfd = 0x65;
    *(uint8_t*)0x7fff001fedfc = 0x58;
    *(uint8_t*)0x7fff001fedfb = 0x93;
    *(uint8_t*)0x7fff001fedfa = 0xb4;
    *(uint8_t*)0x7fff001fedf9 = 0x6f;
    *(uint64_t*)0x7fff001fedf8 = v2972;

    // 0x1408f4c94: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v2879;

    // 0x1408f4c9e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3070;

    // 0x1408f4cb8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3109;

    // 0x1408f4cd2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t388;
    *(uint8_t*)0x7fff001fed3e = t389;
    *(uint8_t*)0x7fff001fed3d = t390;
    *(uint8_t*)0x7fff001fed3c = t391;
    *(uint8_t*)0x7fff001fed3b = t392;
    *(uint8_t*)0x7fff001fed3a = t393;
    *(uint8_t*)0x7fff001fed39 = t394;
    *(uint64_t*)0x7fff001fed38 = v3145;

    // 0x1408f4cd9: imul ecx, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1408f4ce4: and r14d, ebx
    *(bytes<0>*)<sym> = t396;

    // 0x1408f4cec: lea r13d, [rcx + rsi]
    *(bytes<0>*)<sym> = t397;

    // 0x1408f4cf0: and r13d, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x1408f4cf3: mov r11d, esi
    *(bytes<0>*)<sym> = t399;

    // 0x1408f4cf6: shr r11d, 0xe
    *(bytes<0>*)<sym> = t400;

    // 0x1408f4cfc: shr eax, 0xe
    *(bytes<0>*)<sym> = t401;

    // 0x1408f4d01: and edx, ebx
    *(bytes<0>*)<sym> = t402;

    // 0x1408f4d05: cmp r14w, r13w
    *(bytes<0>*)<sym> = t403;

    // 0x1408f4d0c: add r11d, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x1408f4d0f: add eax, r11d
    *(bytes<0>*)<sym> = t405;

    // 0x1408f4d15: shl eax, 0xe
    *(bytes<0>*)<sym> = t406;

    // 0x1408f4d18: or eax, r13d
    *(bytes<0>*)<sym> = t407;

    // 0x1408f4d1b: mov r13d, esi
    *(bytes<0>*)<sym> = t399;

    // 0x1408f4d1e: shr r13d, 0x1c
    *(bytes<0>*)<sym> = t408;

    // 0x1408f4d22: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t409;

    // 0x1408f4d2e: and r14d, r13d
    *(bytes<0>*)<sym> = t410;

    // 0x1408f4d31: cmp dx, r14w
    *(bytes<0>*)<sym> = t411;

    // 0x1408f4d38: test r11d, 0x3fff
    *(bytes<0>*)<sym> = t412;

    // 0x1408f4d4a: movzx edx, bl
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x1408f4d4d: shl edx, 0x1c
    *(bytes<0>*)<sym> = t415;

    // 0x1408f4d58: and ebx, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x1408f4d5a: or ebx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1408f4dda: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t418;
    *(uint8_t*)0x7fff001fed8e = t419;
    *(uint8_t*)0x7fff001fed8d = t420;
    *(uint8_t*)0x7fff001fed8c = t421;
    *(uint8_t*)0x7fff001fed8b = t422;
    *(uint8_t*)0x7fff001fed8a = t423;
    *(uint8_t*)0x7fff001fed89 = t424;
    *(uint64_t*)0x7fff001fed88 = v3439;

    // 0x1408f4e03: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t425;
    *(uint8_t*)0x7fff001fedbe = t426;
    *(uint8_t*)0x7fff001fedbd = t427;
    *(uint8_t*)0x7fff001fedbc = t428;
    *(uint8_t*)0x7fff001fedbb = t429;
    *(uint8_t*)0x7fff001fedba = t430;
    *(uint8_t*)0x7fff001fedb9 = t431;
    *(uint64_t*)0x7fff001fedb8 = v3495;

    // 0x1408f4e55: cmp r14, rax
    *(bytes<0>*)<sym> = t432;

    // 0x1408f4e58: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x1408f4e63: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x78;
    *(uint8_t*)0x7fff001fed86 = 0xd;
    *(uint8_t*)0x7fff001fed85 = 0xca;
    *(uint8_t*)0x7fff001fed84 = 0xc1;
    *(uint8_t*)0x7fff001fed83 = 0xb;
    *(uint8_t*)0x7fff001fed82 = 0xcc;
    *(uint8_t*)0x7fff001fed81 = 0x39;
    *(uint64_t*)0x7fff001fed80 = v3690;

    // 0x1408f4e6f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t433;
    *(uint8_t*)0x7fff001fede6 = t434;
    *(uint8_t*)0x7fff001fede5 = t435;
    *(uint8_t*)0x7fff001fede4 = t436;
    *(uint8_t*)0x7fff001fede3 = t437;
    *(uint8_t*)0x7fff001fede2 = t438;
    *(uint8_t*)0x7fff001fede1 = t439;
    *(uint64_t*)0x7fff001fede0 = v3703;

    // 0x1408f4e78: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t440;
    *(uint8_t*)0x7fff001fedce = t441;
    *(uint8_t*)0x7fff001fedcd = t442;
    *(uint8_t*)0x7fff001fedcc = t443;
    *(uint8_t*)0x7fff001fedcb = t444;
    *(uint8_t*)0x7fff001fedca = t445;
    *(uint8_t*)0x7fff001fedc9 = t446;
    *(uint64_t*)0x7fff001fedc8 = v3716;

    // 0x1408f4e81: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3729;

    // 0x1408f4e95: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t447;
    *(uint8_t*)0x7fff001fedae = t448;
    *(uint8_t*)0x7fff001fedad = t449;
    *(uint8_t*)0x7fff001fedac = t450;
    *(uint8_t*)0x7fff001fedab = t451;
    *(uint8_t*)0x7fff001fedaa = t452;
    *(uint8_t*)0x7fff001feda9 = t453;
    *(uint64_t*)0x7fff001feda8 = v3744;

    // 0x1408f4ea4: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3757;

    // 0x1408f4eb3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t454;
    *(uint8_t*)0x7fff001fed2e = t455;
    *(uint8_t*)0x7fff001fed2d = t456;
    *(uint8_t*)0x7fff001fed2c = t457;
    *(uint8_t*)0x7fff001fed2b = t458;
    *(uint8_t*)0x7fff001fed2a = t459;
    *(uint8_t*)0x7fff001fed29 = t460;
    *(uint64_t*)0x7fff001fed28 = v3770;

    // 0x1408f4eca: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t461;
    *(uint8_t*)0x7fff001fedb6 = t462;
    *(uint8_t*)0x7fff001fedb5 = t463;
    *(uint8_t*)0x7fff001fedb4 = t464;
    *(uint8_t*)0x7fff001fedb3 = t465;
    *(uint8_t*)0x7fff001fedb2 = t466;
    *(uint8_t*)0x7fff001fedb1 = t467;
    *(uint64_t*)0x7fff001fedb0 = v3785;

    // 0x1408f4ed6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t468;
    *(uint8_t*)0x7fff001fed5e = t469;
    *(uint8_t*)0x7fff001fed5d = t470;
    *(uint8_t*)0x7fff001fed5c = t471;
    *(uint8_t*)0x7fff001fed5b = t472;
    *(uint8_t*)0x7fff001fed5a = t473;
    *(uint8_t*)0x7fff001fed59 = t474;
    *(uint64_t*)0x7fff001fed58 = v3798;

    // 0x1408f4ee5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t475;
    *(uint8_t*)0x7fff001fed26 = t476;
    *(uint8_t*)0x7fff001fed25 = t477;
    *(uint8_t*)0x7fff001fed24 = t478;
    *(uint8_t*)0x7fff001fed23 = t479;
    *(uint8_t*)0x7fff001fed22 = t480;
    *(uint8_t*)0x7fff001fed21 = t481;
    *(uint64_t*)0x7fff001fed20 = v3811;

    // 0x1408f4efa: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3826;

    // 0x1408f4f09: and eax, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x1408f4f0b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t483;
    *(uint8_t*)0x7fff001fee0e = t484;
    *(uint8_t*)0x7fff001fee0d = t485;
    *(uint8_t*)0x7fff001fee0c = t486;
    *(uint8_t*)0x7fff001fee0b = t487;
    *(uint8_t*)0x7fff001fee0a = t488;
    *(uint8_t*)0x7fff001fee09 = t489;
    *(uint64_t*)0x7fff001fee08 = v3844;

    // 0x1408f4f74: mov qword ptr [rax + r8], rcx
    *(uint8_t*)0x7fff001fed17 = 0x30;
    *(uint8_t*)0x7fff001fed16 = 0x55;
    *(uint8_t*)0x7fff001fed15 = 0x4;
    *(uint8_t*)0x7fff001fed14 = 0x5b;
    *(uint8_t*)0x7fff001fed13 = 0x35;
    *(uint8_t*)0x7fff001fed12 = 0xbb;
    *(uint8_t*)0x7fff001fed11 = 0x9d;
    *(uint64_t*)0x7fff001fed10 = v3967;

    // 0x1408f4f78: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t490;
    *(uint8_t*)0x7fff001fedf6 = t491;
    *(uint8_t*)0x7fff001fedf5 = t492;
    *(uint8_t*)0x7fff001fedf4 = t493;
    *(uint8_t*)0x7fff001fedf3 = t494;
    *(uint8_t*)0x7fff001fedf2 = t495;
    *(uint8_t*)0x7fff001fedf1 = t496;
    *(uint64_t*)0x7fff001fedf0 = v3175;

    // 0x1408f4f94: cmp rcx, 8
    *(bytes<0>*)<sym> = t497;

    // 0x1408f4f98: adc eax, 0
    *(bytes<0>*)<sym> = t498;

    // 0x1408f4fb9: mov dword ptr [rdx + rax], r11d
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint32_t*)0x8 = 0x0;

    // 0x1408f4fe4: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3742;

    // 0x1408f509a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4319;

    // 0x1408f51dd: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4690;

    // 0x1408f5277: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v4857;

    // 0x1408f5358: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x4f;
    *(uint8_t*)0x7fff001fed56 = 0x58;
    *(uint8_t*)0x7fff001fed55 = 0xc5;
    *(uint8_t*)0x7fff001fed54 = 0xc6;
    *(uint8_t*)0x7fff001fed53 = 0xa1;
    *(uint8_t*)0x7fff001fed52 = 0xf8;
    *(uint8_t*)0x7fff001fed51 = 0x36;
    *(uint64_t*)0x7fff001fed50 = v5114;

    // 0x1408f53ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x264908129c9b1734;

    // 0x1408f53be: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5230;

    // 0x1408f5431: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x50;
    *(uint8_t*)0x7fff001fed6e = 0x53;
    *(uint8_t*)0x7fff001fed6d = 0x52;
    *(uint8_t*)0x7fff001fed6c = 0xa5;
    *(uint8_t*)0x7fff001fed6b = 0x57;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xfe;
    *(uint64_t*)0x7fff001fed68 = v5363;

    // 0x1408f5477: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5e;
    *(uint8_t*)0x7fff001fed76 = 0x81;
    *(uint8_t*)0x7fff001fed75 = 0xb1;
    *(uint8_t*)0x7fff001fed74 = 0xca;
    *(uint8_t*)0x7fff001fed73 = 0xef;
    *(uint8_t*)0x7fff001fed72 = 0x5e;
    *(uint8_t*)0x7fff001fed71 = 0x34;
    *(uint64_t*)0x7fff001fed70 = v5443;

    // 0x1408f54bd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x5b;
    *(uint8_t*)0x7fff001fed7e = 0xb0;
    *(uint8_t*)0x7fff001fed7d = 0x42;
    *(uint8_t*)0x7fff001fed7c = 0x3b;
    *(uint8_t*)0x7fff001fed7b = 0xd2;
    *(uint8_t*)0x7fff001fed7a = 0xae;
    *(uint8_t*)0x7fff001fed79 = 0xe2;
    *(uint64_t*)0x7fff001fed78 = v5523;

    // 0x1408f54d2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5551;

    // 0x1408f551f: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5648;

    // 0x1408f5648: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6004;

    // 0x1408f566b: and r8d, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x1408f566e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t500;
    *(uint8_t*)0x7fff001fee06 = t501;
    *(uint8_t*)0x7fff001fee05 = t502;
    *(uint8_t*)0x7fff001fee04 = t503;
    *(uint8_t*)0x7fff001fee03 = t504;
    *(uint8_t*)0x7fff001fee02 = t505;
    *(uint8_t*)0x7fff001fee01 = t506;
    *(uint64_t*)0x7fff001fee00 = v6037;

    // 0x1408f571f: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6141;

    // 0x1408f57ce: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6462;

    // 0x1408f580d: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6453;

    // 0x1408f5848: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t507;
    *(uint8_t*)0x7fff001fee2e = t508;
    *(uint8_t*)0x7fff001fee2d = t509;
    *(uint8_t*)0x7fff001fee2c = t510;
    *(uint8_t*)0x7fff001fee2b = t511;
    *(uint8_t*)0x7fff001fee2a = t512;
    *(uint8_t*)0x7fff001fee29 = t513;
    *(uint64_t*)0x7fff001fee28 = v6633;

    // 0x1408f58e7: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t514;
    *(uint8_t*)0x7fff001fede6 = t515;
    *(uint8_t*)0x7fff001fede5 = t516;
    *(uint8_t*)0x7fff001fede4 = t517;
    *(uint8_t*)0x7fff001fede3 = t504;
    *(uint8_t*)0x7fff001fede2 = t505;
    *(uint8_t*)0x7fff001fede1 = t506;
    *(uint64_t*)0x7fff001fede0 = v6878;

    // 0x1408f58fc: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t518;
    *(uint8_t*)0x7fff001fedbe = t519;
    *(uint8_t*)0x7fff001fedbd = t520;
    *(uint8_t*)0x7fff001fedbc = t521;
    *(uint8_t*)0x7fff001fedbb = t522;
    *(uint8_t*)0x7fff001fedba = t523;
    *(uint8_t*)0x7fff001fedb9 = t524;
    *(uint64_t*)0x7fff001fedb8 = v6924;

    // 0x1408f596a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t525;
    *(uint8_t*)0x7fff001fedb6 = t526;
    *(uint8_t*)0x7fff001fedb5 = t527;
    *(uint8_t*)0x7fff001fedb4 = t528;
    *(uint8_t*)0x7fff001fedb3 = t529;
    *(uint8_t*)0x7fff001fedb2 = t530;
    *(uint8_t*)0x7fff001fedb1 = t531;
    *(uint64_t*)0x7fff001fedb0 = v7113;

    // 0x1408f599a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v7167;

    // 0x1408f59c6: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t532;

    // 0x1408f59c9: or esi, edx
    *(bytes<0>*)<sym> = t532;

    // 0x1408f59e7: cmp rax, r10
    *(bytes<0>*)<sym> = v7260;

    // 0x1408f59ea: sbb ecx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x1408f59ec: cmp rax, r9
    *(bytes<0>*)<sym> = t534;

    // 0x1408f59f2: adc r15d, 0
    *(bytes<0>*)<sym> = t535;

    // 0x1408f5a22: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7356;

    // 0x1408f5a30: cmp rax, rdx
    *(bytes<0>*)<sym> = v7260;

    // 0x1408f5a33: adc ecx, 0
    *(bytes<0>*)<sym> = t536;

    // 0x1408f5a4b: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7409;

    // 0x1408f5a69: or eax, r12d
    *(bytes<0>*)<sym> = t537;

    // 0x1408f5a6c: lea r9d, [r11 + r12]
    *(bytes<0>*)<sym> = t537;

    // 0x1408f5a7e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t538;
    *(uint8_t*)0x7fff001fedae = t539;
    *(uint8_t*)0x7fff001fedad = t540;
    *(uint8_t*)0x7fff001fedac = t541;
    *(uint8_t*)0x7fff001fedab = t542;
    *(uint8_t*)0x7fff001fedaa = t543;
    *(uint8_t*)0x7fff001feda9 = t544;
    *(uint64_t*)0x7fff001feda8 = v7492;

    // 0x1408f5a8c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t545;
    *(uint8_t*)0x7fff001fedc6 = t546;
    *(uint8_t*)0x7fff001fedc5 = t547;
    *(uint8_t*)0x7fff001fedc4 = t548;
    *(uint8_t*)0x7fff001fedc3 = t549;
    *(uint8_t*)0x7fff001fedc2 = t550;
    *(uint8_t*)0x7fff001fedc1 = t551;
    *(uint64_t*)0x7fff001fedc0 = v7509;

    // 0x1408f5a99: and edi, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x1408f5ab2: lea ebx, [r8 + rdx]
    *(bytes<0>*)<sym> = t553;

    // 0x1408f5ab6: or r8d, edx
    *(bytes<0>*)<sym> = t553;

    // 0x1408f5abb: cmp eax, edi
    *(bytes<0>*)<sym> = t554;

    // 0x1408f5ac2: cmp r9d, edi
    *(bytes<0>*)<sym> = t554;

    // 0x1408f5ac8: add ebx, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x1408f5acc: sub ebx, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x1408f5acf: sub ebx, eax
    *(bytes<0>*)<sym> = t557;

    // 0x1408f5ae0: and edi, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x1408f5ae2: and r11d, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x1408f5af2: cmp r14d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x1408f5af9: add edx, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1408f5afb: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t562;

    // 0x1408f5b09: cmp r11d, edi
    *(bytes<0>*)<sym> = t563;

    // 0x1408f5b0f: add r8d, eax
    *(bytes<0>*)<sym> = t564;

    // 0x1408f5b12: neg r8d
    *(bytes<0>*)<sym> = t565;

    // 0x1408f5b15: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t566;

    // 0x1408f5b43: movzx eax, sil
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x1408f5c0c: add ecx, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1408f5c0e: add ecx, 0x2dc71c5c
    *(bytes<0>*)<sym> = t570;

    // 0x1408f5c66: xor edi, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x1408f5c69: imul eax, edi
    *(bytes<0>*)<sym> = t572;

    // 0x1408f5c91: xor r9d, edi
    *(bytes<0>*)<sym> = t573;

    // 0x1408f5c94: imul edx, r9d
    *(bytes<0>*)<sym> = t574;

    // 0x1408f5c98: xor edx, eax
    *(bytes<0>*)<sym> = t575;

    // 0x1408f5c9d: mov r9d, edi
    *(bytes<0>*)<sym> = t576;

    // 0x1408f5ca5: and r9d, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1408f5ca8: xor edx, 0x32a1ba07
    *(bytes<0>*)<sym> = t578;

    // 0x1408f5cae: lea r10d, [rdx + rsi]
    *(bytes<0>*)<sym> = t579;

    // 0x1408f5cb2: add r10d, 0xb5901c7d
    *(bytes<0>*)<sym> = t580;

    // 0x1408f5cbb: add ecx, 0xb5901c7d
    *(bytes<0>*)<sym> = t581;

    // 0x1408f5cc6: and r10d, edx
    *(bytes<0>*)<sym> = t582;

    // 0x1408f5cc9: mov eax, edi
    *(bytes<0>*)<sym> = t576;

    // 0x1408f5cce: shr eax, 0xe
    *(bytes<0>*)<sym> = t583;

    // 0x1408f5cd3: and ebx, edx
    *(bytes<0>*)<sym> = t584;

    // 0x1408f5cdc: shr edi, 0xe
    *(bytes<0>*)<sym> = t585;

    // 0x1408f5ce1: cmp r9w, r10w
    *(bytes<0>*)<sym> = t586;

    // 0x1408f5ce8: add edi, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1408f5cea: add eax, edi
    *(bytes<0>*)<sym> = t588;

    // 0x1408f5cec: and esi, eax
    *(bytes<0>*)<sym> = t589;

    // 0x1408f5cee: shl eax, 0xe
    *(bytes<0>*)<sym> = t590;

    // 0x1408f5cf1: or eax, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x1408f5cf4: shr r12d, 0x1c
    *(bytes<0>*)<sym> = t592;

    // 0x1408f5cf8: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t593;

    // 0x1408f5cfe: cmp bx, si
    *(bytes<0>*)<sym> = t594;

    // 0x1408f5d0c: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t595;
    *(uint8_t*)0x7fff001fee46 = t596;
    *(uint8_t*)0x7fff001fee45 = t597;
    *(uint8_t*)0x7fff001fee44 = t598;
    *(uint8_t*)0x7fff001fee43 = t599;
    *(uint8_t*)0x7fff001fee42 = t600;
    *(uint8_t*)0x7fff001fee41 = t601;
    *(uint64_t*)0x7fff001fee40 = v8416;

    // 0x1408f5d14: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t602;
    *(uint8_t*)0x7fff001fee4e = t603;
    *(uint8_t*)0x7fff001fee4d = t604;
    *(uint8_t*)0x7fff001fee4c = t605;
    *(uint8_t*)0x7fff001fee4b = t606;
    *(uint8_t*)0x7fff001fee4a = t607;
    *(uint8_t*)0x7fff001fee49 = t608;
    *(uint64_t*)0x7fff001fee48 = v8429;

    // 0x1408f5d1d: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t609;
    *(uint8_t*)0x7fff001fee76 = t610;
    *(uint8_t*)0x7fff001fee75 = t611;
    *(uint8_t*)0x7fff001fee74 = t612;
    *(uint8_t*)0x7fff001fee73 = t613;
    *(uint8_t*)0x7fff001fee72 = t614;
    *(uint8_t*)0x7fff001fee71 = t615;
    *(uint64_t*)0x7fff001fee70 = v8442;

    // 0x1408f5d26: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8455;

    // 0x1408f5d2b: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t616;
    *(uint8_t*)0x7fff001fef2e = t617;
    *(uint8_t*)0x7fff001fef2d = t618;
    *(uint8_t*)0x7fff001fef2c = t619;
    *(uint8_t*)0x7fff001fef2b = t620;
    *(uint8_t*)0x7fff001fef2a = t621;
    *(uint8_t*)0x7fff001fef29 = t622;
    *(uint64_t*)0x7fff001fef28 = v7895;

    // 0x1408f5d33: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7960;

    // 0x1408f5d3e: test edi, 0x3fff
    *(bytes<0>*)<sym> = t623;

    // 0x1408f5d54: and eax, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x1408f5d56: movzx ecx, dl
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x1408f5d59: shl ecx, 0x1c
    *(bytes<0>*)<sym> = t627;

    // 0x1408f5d5c: or eax, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x1408f5d6c: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t629;
    *(uint8_t*)0x7fff001fef3e = t630;
    *(uint8_t*)0x7fff001fef3d = t631;
    *(uint8_t*)0x7fff001fef3c = t632;
    *(uint8_t*)0x7fff001fef3b = t633;
    *(uint8_t*)0x7fff001fef3a = t634;
    *(uint8_t*)0x7fff001fef39 = t635;
    *(uint64_t*)0x7fff001fef38 = v8567;

    // 0x1408f5dc2: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t636;
    *(uint8_t*)0x7fff001fef46 = t637;
    *(uint8_t*)0x7fff001fef45 = t638;
    *(uint8_t*)0x7fff001fef44 = t639;
    *(uint8_t*)0x7fff001fef43 = t640;
    *(uint8_t*)0x7fff001fef42 = t641;
    *(uint8_t*)0x7fff001fef41 = t642;
    *(uint64_t*)0x7fff001fef40 = v8667;

    // 0x1408f5e6c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
    *(uint64_t*)0x7fff001fefb0 = v8897;

    // 0x1408f5ea6: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8952;

    // 0x1404168a2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1404168a7;

    // 0x1404168af: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1404168b3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t650;
    *(uint8_t*)0x7fff001feff6 = t651;
    *(uint8_t*)0x7fff001feff5 = t652;
    *(uint8_t*)0x7fff001feff4 = t653;
    *(uint8_t*)0x7fff001feff3 = t654;
    *(uint8_t*)0x7fff001feff2 = t655;
    *(uint8_t*)0x7fff001feff1 = t656;
    *(uint64_t*)0x7fff001feff0 = v9219;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t657;
    *(uint8_t*)0x7fff001fefee = t658;
    *(uint8_t*)0x7fff001fefed = t659;
    *(uint8_t*)0x7fff001fefec = t660;
    *(uint8_t*)0x7fff001fefeb = t661;
    *(uint8_t*)0x7fff001fefea = t662;
    *(uint8_t*)0x7fff001fefe9 = t663;
    *(uint64_t*)0x7fff001fefe8 = v9227;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t664;
    *(uint8_t*)0x7fff001fefe6 = t665;
    *(uint8_t*)0x7fff001fefe5 = t666;
    *(uint8_t*)0x7fff001fefe4 = t667;
    *(uint8_t*)0x7fff001fefe3 = t668;
    *(uint8_t*)0x7fff001fefe2 = t669;
    *(uint8_t*)0x7fff001fefe1 = t670;
    *(uint64_t*)0x7fff001fefe0 = v9259;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t671;
    *(uint8_t*)0x7fff001fefde = t672;
    *(uint8_t*)0x7fff001fefdd = t673;
    *(uint8_t*)0x7fff001fefdc = t674;
    *(uint8_t*)0x7fff001fefdb = t675;
    *(uint8_t*)0x7fff001fefda = t676;
    *(uint8_t*)0x7fff001fefd9 = t677;
    *(uint64_t*)0x7fff001fefd8 = v9257;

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
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;
```
