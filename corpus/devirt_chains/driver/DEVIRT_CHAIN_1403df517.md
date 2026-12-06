# Devirtualized pseudocode — chain driver_1403df517

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403df517` |
| seed | `0x34ab2db358c367d5` |
| insns_emulated | `3745` |
| expected_insns | `1134` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1106 |
| raw mem_writes | 6261 |
| stmts after lifting | 2427 |
| constant-only writes before fold | 1281 |
| constant-only writes after fold  | 1281 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 754 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259b4
```

## CSE common sub-expressions

```
    t1 = (0x3 + v3127)
    t2 = (v3129 >> 0x3f)
    t3 = (v3138 >> 0x3f)
    t4 = zext<?>(v3147)
    t5 = concat(extract<63:8>(v3148), (extract<7:0>(v3140) ^ extract<7:0>(v3131)))
    t6 = zext<?>(v3157)
    t7 = concat(extract<63:8>(v3158), (extract<7:0>(v3140) ^ 0xb3))
    t8 = zext<?>(v3167)
    t9 = (v3187 ^ v3174)
   t10 = (v3189 * v3174)
   t11 = (v3200 >> 0x3c)
   t12 = (v3209 >> 0x20)
   t13 = (v3211 >> (zext<64>(extract<7:0>(v3202)) & 0x3f))
   t14 = concat(extract<63:8>(v3148), ((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0xb3)))
   t15 = concat(extract<63:8>(v3148), (((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0xb3)) ^ extract<7:0>(v3131)))
   t16 = (v3218 ^ v3196)
   t17 = (v3239 * v3174)
   t18 = (v3252 ^ v3250)
   t19 = (v3256 * v3250)
   t20 = (v3267 >> 0x3c)
   t21 = (v3276 >> 0x20)
   t22 = (v3278 >> (zext<64>(extract<7:0>(v3269)) & 0x3f))
   t23 = (v3285 ^ v3263)
   t24 = (v3292 * v3250)
   t25 = (v3299 ^ v3246)
   t26 = (v3127 ^ v3310)
   t27 = (v3323 * v3310)
   t28 = (v3334 >> 0x3c)
   t29 = (v3343 >> 0x20)
   t30 = (v3345 >> (zext<64>(extract<7:0>(v3336)) & 0x3f))
   t31 = (v3359 ^ v3303)
   t32 = (v3352 ^ v3330)
   t33 = (v3368 * v3310)
   t34 = (v3375 ^ v3246)
   t35 = (v3386 ^ v3379)
   t36 = (v3388 | v3361)
   t37 = (v3254 ^ v3402)
   t38 = (v3404 * v3402)
   t39 = (v3415 >> 0x3c)
   t40 = (v3424 >> 0x20)
   t41 = (v3426 >> (zext<64>(extract<7:0>(v3417)) & 0x3f))
   t42 = (v3433 ^ v3411)
   t43 = (v3440 * v3402)
   t44 = (v3447 ^ v3246)
   t45 = (v3458 ^ v3451)
   t46 = (v3460 | v3395)
   t47 = concat(0x1d2e42, ((v3508 == 0) ? 0x1 : 0x0))
   t48 = concat(extract<63:8>(v3148), ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0xb3)) ^ extract<7:0>(v3131))))
   t49 = concat(0x1d2e42, (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0xb3)) ^ extract<7:0>(v3131)))))
   t50 = concat(extract<63:8>(v3140), (extract<7:0>(v3140) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0xb3)) ^ extract<7:0>(v3131))))))
   t51 = concat(extract<63:8>(v3140), ((extract<7:0>(v3140) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0xb3)) ^ extract<7:0>(v3131))))) & (extract<7:0>(v3140) ^ 0xb3)))
   t52 = concat(extract<63:8>(v3140), (((extract<7:0>(v3140) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0xb3)) ^ extract<7:0>(v3131))))) & (extract<7:0>(v3140) ^ 0xb3)) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0xb3)) ^ extract<7:0>(v3131))))))
   t53 = zext<?>(v3756)
   t54 = (v3759 * v3757)
   t55 = (v3717 + v3761)
   t56 = (v3949 * v3765)
   t57 = (v3987 + v3995)
   t58 = (v4188 * v3765)
   t59 = (v4218 + v4226)
   t60 = (v5810 ^ v5806)
   t61 = (v5812 * v5806)
   t62 = (v5823 >> 0x3c)
   t63 = (v5832 >> 0x20)
   t64 = (v5834 >> (zext<64>(extract<7:0>(v5825)) & 0x3f))
   t65 = (v5850 ^ v5848)
   t66 = (v5852 * v5848)
   t67 = (v5863 >> 0x3c)
   t68 = (v5872 >> 0x20)
   t69 = (v5874 >> (zext<64>(extract<7:0>(v5865)) & 0x3f))
   t70 = (v5841 ^ v5819)
   t71 = (v5888 * v5806)
   t72 = (v5881 ^ v5859)
   t73 = (v5899 * v5848)
   t74 = (v5895 ^ v5906)
   t75 = (v5917 ^ v5910)
   t76 = (v5928 ^ v5926)
   t77 = (v5930 * v5926)
   t78 = (v5941 >> 0x3c)
   t79 = (v5950 >> 0x20)
   t80 = (v5952 >> (zext<64>(extract<7:0>(v5943)) & 0x3f))
   t81 = (v5959 ^ v5937)
   t82 = (v5966 * v5926)
   t83 = (v5973 ^ v5906)
   t84 = (v5984 ^ v5977)
   t85 = (v5986 | v5919)
   t86 = concat(0xf4a4baa1eded41, ((v6034 == 1) ? 0x1 : 0x0))
   t87 = (v6063 ^ v6061)
   t88 = (v6065 * v6061)
   t89 = (v6076 >> 0x3c)
   t90 = (v6085 >> 0x20)
   t91 = (v6087 >> (zext<64>(extract<7:0>(v6078)) & 0x3f))
   t92 = concat(0xf4a4baa1eded41, (((v6034 == 1) ? 0x1 : 0x0) & 0x1))
   t93 = (v6094 ^ v6072)
   t94 = (v6123 * v6061)
   t95 = (v6130 ^ v5906)
   t96 = concat(0x0, ((v6156 == 1) ? 0x1 : 0x0))
   t97 = (v6162 ^ v6160)
   t98 = (v6164 * v6160)
   t99 = (v6175 >> 0x3c)
  t100 = (v6184 >> 0x20)
  t101 = (v6186 >> (zext<64>(extract<7:0>(v6177)) & 0x3f))
  t102 = zext<?>(v6201)
  t103 = zext<?>(v6204)
  t104 = (v6193 ^ v6171)
  t105 = (v6212 * v6160)
  t106 = (v6219 ^ v5906)
  t107 = (v6241 - v5798)
  t108 = (v6243 - v6025)
  t109 = (v6263 ^ v6259)
  t110 = (v6265 * v6259)
  t111 = (v6276 >> 0x3c)
  t112 = (v6285 >> 0x20)
  t113 = (v6287 >> (zext<64>(extract<7:0>(v6278)) & 0x3f))
  t114 = (v6301 + v6251)
  t115 = (v6294 ^ v6272)
  t116 = (v6311 * v6259)
  t117 = (v6324 ^ v6322)
  t118 = (v6326 * v6322)
  t119 = (v6337 >> 0x3c)
  t120 = (v6346 >> 0x20)
  t121 = (v6348 >> (zext<64>(extract<7:0>(v6339)) & 0x3f))
  t122 = (v6355 ^ v6333)
  t123 = (v6362 * v6322)
  t124 = (v6318 ^ v6369)
  t125 = (v6382 ^ v6380)
  t126 = (v6384 * v6380)
  t127 = (v6395 >> 0x3c)
  t128 = (v6404 >> 0x20)
  t129 = (v6406 >> (zext<64>(extract<7:0>(v6397)) & 0x3f))
  t130 = (v6420 ^ v6373)
  t131 = (v6413 ^ v6391)
  t132 = (v6429 * v6380)
  t133 = (v6436 ^ v6369)
  t134 = (v6449 ^ v6447)
  t135 = (v6451 * v6447)
  t136 = (v6462 >> 0x3c)
  t137 = (v6471 >> 0x20)
  t138 = (v6473 >> (zext<64>(extract<7:0>(v6464)) & 0x3f))
  t139 = (v6487 ^ v6440)
  t140 = (v6489 | v6422)
  t141 = (v6480 ^ v6458)
  t142 = (v6503 * v6447)
  t143 = (v6510 ^ v6369)
  t144 = (v6521 ^ v6514)
  t145 = (v6303 * v6205)
  t146 = (v6547 + v6530)
  t147 = (v6557 - v6549)
  t148 = (v6523 | v6496)
  t149 = concat(extract<63:8>(v6496), ((v6580 == 1) ? 0x1 : 0x0))
  t150 = concat(extract<63:8>(v6584), (v3755 | ((v6580 == 1) ? 0x1 : 0x0)))
  t151 = zext<?>(v6594)
  t152 = (v6614 - v6606)
  t153 = (v6632 + v6530)
  t154 = (v6656 + v6648)
  t155 = (v6691 - v6693)
  t156 = concat(extract<63:8>(v6648), 0x0)
  t157 = concat(extract<63:8>(v6648), 0xb2)
  t158 = -(v6777)
  t159 = (v6695 - v6799)
  t160 = (v6841 - v6795)
  t161 = (v6795 + v6777)
  t162 = (v6865 * v6205)
  t163 = (v6849 - v6867)
  t164 = (v6807 - v6867)
  t165 = (v6857 + v6867)
  t166 = (v6948 - v6940)
  t167 = (v6950 + v6987)
  t168 = (v6995 - v6940)
  t169 = (v6997 - v6991)
  t170 = (v7005 + v6987)
  t171 = (v6950 - v6991)
  t172 = (v7027 - v7023)
  t173 = (v7035 + v6987)
  t174 = (v6991 + v6940)
  t175 = (v7013 - v7023)
  t176 = (v7053 + v7023)
  t177 = (v7077 * v6205)
  t178 = (v7061 - v7090)
  t179 = (v7051 - v7090)
  t180 = (v7069 + v7090)
  t181 = (v7149 + v7141)
  t182 = (v7263 * v7289)
  t183 = zext<?>(v7334)
  t184 = zext<?>(v7342)
  t185 = zext<?>(v7377)
  t186 = zext<?>(v7380)
  t187 = zext<?>(v7388)
  t188 = (v7412 >> 0x1c)
  t189 = zext<?>(v7421)
  t190 = zext<?>(v7424)
  t191 = zext<?>(v7432)
  t192 = zext<?>(v7435)
  t193 = concat(0x0, (((~(v7469) & ~(v7473)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v7487)
  t195 = zext<?>(v7503)
  t196 = zext<?>(v7512)
  t197 = (v7504 << 0x1c)
  t198 = (v7332 >> 0x38)
  t199 = concat(0x0, extract<7:0>(v7534))
  t200 = concat(extract<63:8>(v7425), 0x0)
  t201 = concat(extract<63:8>(v7425), (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v7690)
  t203 = zext<?>(v7699)
  t204 = concat(extract<63:8>(v7700), ((v7713 == 1) ? 0x1 : 0x0))
  t205 = (v7733 & v7527)
  t206 = concat(0x0, ((((~(v7469) & ~(v7473)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0)))
  t207 = concat(0x0, (((((~(v7469) & ~(v7473)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0)) | (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, ((((((~(v7469) & ~(v7473)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0)) | (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7534)))
  t209 = zext<?>(v7764)
  t210 = concat(extract<63:16>(v7765), (zext<16>(((((((~(v7469) & ~(v7473)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0)) | (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7534))) * 0xff))
  t211 = concat(0x0, (extract<7:0>(v7534) + extract<7:0>((zext<16>(((((((~(v7469) & ~(v7473)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0)) | (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7534))) * 0xff))))
  t212 = zext<?>(v7780)
  t213 = (v7781 << 0x38)
  t214 = (v7735 | v7783)
  t215 = (v7849 - v7790)
  t216 = (v7842 * v7851)
  t217 = (v7865 & v7863)
  t218 = (v7830 & v7863)
  t219 = (v7819 >> 0x26)
  t220 = zext<?>(v7897)
  t221 = zext<?>(v7913)
  t222 = zext<?>(v7937)
  t223 = (v7938 << 0x26)
  t224 = (v7953 - v7790)
  t225 = (v7859 + v7790)
  t226 = (v7960 - v7859)
  t227 = (v7978 - v7859)
  t228 = (v8125 | v7271)
  t229 = (v8166 * v8174)
  t230 = (v8181 + v8147)
  t231 = (v8174 | v8143)
  t232 = (v8211 * v8204)
  t233 = (v8217 + v8213)
  t234 = (v8219 * v3639)
  t235 = (v8258 * v8246)
  t236 = zext<?>(v8315)
  t237 = zext<?>(v8335)
  t238 = (v8343 * v8327)
  t239 = (v8373 - v8375)
  t240 = (v8375 + v3535)
  t241 = (v8395 + v8393)
  t242 = (v8444 * v8304)
  t243 = (v8434 - v8452)
  t244 = (v8464 + v8456)
  t245 = (v8486 + v8478)
  t246 = (v8524 + v8452)
  t247 = (v8556 + v8548)
  t248 = (v8558 + v6672)
  t249 = (v8742 * v8740)
  t250 = (v8748 >> 0x20)
  t251 = (v8757 >> 0x3c)
  t252 = (v8750 >> (zext<64>(extract<7:0>(v8759)) & 0x3f))
  t253 = (v8766 ^ v8744)
  t254 = (v8775 * v8740)
  t255 = (v8782 ^ v8736)
  t256 = (v8738 << 0x30)
  t257 = (v8793 | v8632)
  t258 = (v8807 * v8786)
  t259 = -(v8809)
  t260 = (v8825 * v8786)
  t261 = (v8831 ^ v8736)
  t262 = (v8833 ^ v8827)
  t263 = (v8847 * v8786)
  t264 = (v8853 - v8849)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v2403)
  t329 = extract<55:48>(v2403)
  t330 = extract<47:40>(v2403)
  t331 = extract<39:32>(v2403)
  t332 = extract<31:24>(v2403)
  t333 = extract<23:16>(v2403)
  t334 = extract<15:8>(v2403)
  t335 = extract<63:56>(v2059)
  t336 = extract<55:48>(v2059)
  t337 = extract<47:40>(v2059)
  t338 = extract<39:32>(v2059)
  t339 = extract<31:24>(v2059)
  t340 = extract<23:16>(v2059)
  t341 = extract<15:8>(v2059)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<31:0>(v3140)
  t350 = extract<31:0>(v3160)
  t351 = extract<63:56>(v3127)
  t352 = extract<55:48>(v3127)
  t353 = extract<47:40>(v3127)
  t354 = extract<39:32>(v3127)
  t355 = extract<31:24>(v3127)
  t356 = extract<23:16>(v3127)
  t357 = extract<15:8>(v3127)
  t358 = extract<63:56>(v3548)
  t359 = extract<55:48>(v3548)
  t360 = extract<47:40>(v3548)
  t361 = extract<39:32>(v3548)
  t362 = extract<31:24>(v3548)
  t363 = extract<23:16>(v3548)
  t364 = extract<15:8>(v3548)
  t365 = extract<63:56>(v3561)
  t366 = extract<55:48>(v3561)
  t367 = extract<47:40>(v3561)
  t368 = extract<39:32>(v3561)
  t369 = extract<31:24>(v3561)
  t370 = extract<23:16>(v3561)
  t371 = extract<15:8>(v3561)
  t372 = extract<63:56>(v3574)
  t373 = extract<55:48>(v3574)
  t374 = extract<47:40>(v3574)
  t375 = extract<39:32>(v3574)
  t376 = extract<31:24>(v3574)
  t377 = extract<23:16>(v3574)
  t378 = extract<15:8>(v3574)
  t379 = extract<63:56>(v3587)
  t380 = extract<55:48>(v3587)
  t381 = extract<47:40>(v3587)
  t382 = extract<39:32>(v3587)
  t383 = extract<31:24>(v3587)
  t384 = extract<23:16>(v3587)
  t385 = extract<15:8>(v3587)
  t386 = extract<63:56>(v3600)
  t387 = extract<55:48>(v3600)
  t388 = extract<47:40>(v3600)
  t389 = extract<39:32>(v3600)
  t390 = extract<31:24>(v3600)
  t391 = extract<23:16>(v3600)
  t392 = extract<15:8>(v3600)
  t393 = extract<63:56>(v3626)
  t394 = extract<55:48>(v3626)
  t395 = extract<47:40>(v3626)
  t396 = extract<39:32>(v3626)
  t397 = extract<31:24>(v3626)
  t398 = extract<23:16>(v3626)
  t399 = extract<15:8>(v3626)
  t400 = extract<63:56>(v3639)
  t401 = extract<55:48>(v3639)
  t402 = extract<47:40>(v3639)
  t403 = extract<39:32>(v3639)
  t404 = extract<31:24>(v3639)
  t405 = extract<23:16>(v3639)
  t406 = extract<15:8>(v3639)
  t407 = extract<63:56>(v3652)
  t408 = extract<55:48>(v3652)
  t409 = extract<47:40>(v3652)
  t410 = extract<39:32>(v3652)
  t411 = extract<31:24>(v3652)
  t412 = extract<23:16>(v3652)
  t413 = extract<15:8>(v3652)
  t414 = extract<63:56>(v3665)
  t415 = extract<55:48>(v3665)
  t416 = extract<47:40>(v3665)
  t417 = extract<39:32>(v3665)
  t418 = extract<31:24>(v3665)
  t419 = extract<23:16>(v3665)
  t420 = extract<15:8>(v3665)
  t421 = (((extract<7:0>(v3140) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0xb3)) ^ extract<7:0>(v3131))))) & (extract<7:0>(v3140) ^ 0xb3)) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0xb3)) ^ extract<7:0>(v3131)))))
  t422 = zext<?>(v3755)
  t423 = extract<63:56>(v3765)
  t424 = extract<55:48>(v3765)
  t425 = extract<47:40>(v3765)
  t426 = extract<39:32>(v3765)
  t427 = extract<31:24>(v3756)
  t428 = extract<23:16>(v3756)
  t429 = extract<15:8>(v3756)
  t430 = (v6134 - v6141)
  t431 = (((v6034 == 1) ? 0x1 : 0x0) & 0x1)
  t432 = zext<?>(v6200)
  t433 = (extract<31:0>(v6158) & v6201)
  t434 = extract<63:56>(v6223)
  t435 = extract<55:48>(v6223)
  t436 = extract<47:40>(v6223)
  t437 = extract<39:32>(v6223)
  t438 = extract<31:24>(v6223)
  t439 = extract<23:16>(v6223)
  t440 = extract<15:8>(v6223)
  t441 = (v3755 | ((v6580 == 1) ? 0x1 : 0x0))
  t442 = zext<?>(v6593)
  t443 = extract<63:56>(v6672)
  t444 = extract<55:48>(v6672)
  t445 = extract<47:40>(v6672)
  t446 = extract<39:32>(v6672)
  t447 = extract<31:24>(v6672)
  t448 = extract<23:16>(v6672)
  t449 = extract<15:8>(v6672)
  t450 = extract<63:56>(v6205)
  t451 = extract<55:48>(v6205)
  t452 = extract<47:40>(v6205)
  t453 = extract<39:32>(v6205)
  t454 = extract<31:24>(v6204)
  t455 = extract<23:16>(v6204)
  t456 = extract<15:8>(v6204)
  t457 = extract<63:56>(v7174)
  t458 = extract<55:48>(v7174)
  t459 = extract<47:40>(v7174)
  t460 = extract<39:32>(v7174)
  t461 = extract<31:24>(v7174)
  t462 = extract<23:16>(v7174)
  t463 = extract<15:8>(v7174)
  t464 = extract<63:56>(v7271)
  t465 = extract<55:48>(v7271)
  t466 = extract<47:40>(v7271)
  t467 = extract<39:32>(v7271)
  t468 = extract<63:56>(v7289)
  t469 = extract<55:48>(v7289)
  t470 = extract<47:40>(v7289)
  t471 = extract<39:32>(v7289)
  t472 = extract<63:56>(v7311)
  t473 = extract<55:48>(v7311)
  t474 = extract<47:40>(v7311)
  t475 = extract<39:32>(v7311)
  t476 = extract<31:24>(v7311)
  t477 = extract<23:16>(v7311)
  t478 = extract<15:8>(v7311)
  t479 = extract<31:0>(v7332)
  t480 = (v7377 & 0xfffffff)
  t481 = (v7342 & 0xfffffff)
  t482 = extract<31:0>(v7414)
  t483 = (v7421 & 0xfffffff)
  t484 = -(v7388)
  t485 = (v7432 & 0xfffffff)
  t486 = -(extract<31:0>(v7475))
  t487 = (0xfffffff & v7503)
  t488 = (v7512 - v7487)
  t489 = extract<63:56>(v7638)
  t490 = extract<55:48>(v7638)
  t491 = extract<47:40>(v7638)
  t492 = extract<39:32>(v7638)
  t493 = extract<31:24>(v7638)
  t494 = extract<23:16>(v7638)
  t495 = extract<15:8>(v7638)
  t496 = extract<63:56>(v6923)
  t497 = extract<55:48>(v6923)
  t498 = extract<47:40>(v6923)
  t499 = extract<39:32>(v6923)
  t500 = extract<31:24>(v6923)
  t501 = extract<23:16>(v6923)
  t502 = extract<15:8>(v6923)
  t503 = extract<63:56>(v7662)
  t504 = extract<55:48>(v7662)
  t505 = extract<47:40>(v7662)
  t506 = extract<39:32>(v7662)
  t507 = extract<31:24>(v7662)
  t508 = extract<23:16>(v7662)
  t509 = extract<15:8>(v7662)
  t510 = extract<63:56>(v7675)
  t511 = extract<55:48>(v7675)
  t512 = extract<47:40>(v7675)
  t513 = extract<39:32>(v7675)
  t514 = extract<31:24>(v7675)
  t515 = extract<23:16>(v7675)
  t516 = extract<15:8>(v7675)
  t517 = (v7435 + extract<31:0>(v7475))
  t518 = -(v7690)
  t519 = (v7699 & 0xfffffff)
  t520 = extract<31:0>(v7756)
  t521 = (extract<7:0>(v7534) + extract<7:0>((zext<16>(((((((~(v7469) & ~(v7473)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0)) | (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7534))) * 0xff)))
  t522 = zext<?>(v7779)
  t523 = extract<31:0>(v7881)
  t524 = (v7874 - v7867)
  t525 = (extract<31:0>(v7881) + zext<?>(v7907))
  t526 = (v7913 - (v7897 + zext<?>(v7931)))
  t527 = extract<63:56>(v8016)
  t528 = extract<55:48>(v8016)
  t529 = extract<47:40>(v8016)
  t530 = extract<39:32>(v8016)
  t531 = extract<31:24>(v8016)
  t532 = extract<23:16>(v8016)
  t533 = extract<15:8>(v8016)
  t534 = extract<63:56>(v8185)
  t535 = extract<55:48>(v8185)
  t536 = extract<47:40>(v8185)
  t537 = extract<39:32>(v8185)
  t538 = extract<31:24>(v8185)
  t539 = extract<23:16>(v8185)
  t540 = extract<15:8>(v8185)
  t541 = extract<63:56>(v8227)
  t542 = extract<55:48>(v8227)
  t543 = extract<47:40>(v8227)
  t544 = extract<39:32>(v8227)
  t545 = extract<31:24>(v8227)
  t546 = extract<23:16>(v8227)
  t547 = extract<15:8>(v8227)
  t548 = extract<63:56>(v8269)
  t549 = extract<55:48>(v8269)
  t550 = extract<47:40>(v8269)
  t551 = extract<39:32>(v8269)
  t552 = extract<31:24>(v8269)
  t553 = extract<23:16>(v8269)
  t554 = extract<15:8>(v8269)
  t555 = (0xb3 & v6204)
  t556 = (v8315 & 0x1)
  t557 = extract<63:56>(v8354)
  t558 = extract<55:48>(v8354)
  t559 = extract<47:40>(v8354)
  t560 = extract<39:32>(v8354)
  t561 = extract<31:24>(v8354)
  t562 = extract<23:16>(v8354)
  t563 = extract<15:8>(v8354)
  t564 = extract<63:56>(v8409)
  t565 = extract<55:48>(v8409)
  t566 = extract<47:40>(v8409)
  t567 = extract<39:32>(v8409)
  t568 = extract<31:24>(v8409)
  t569 = extract<23:16>(v8409)
  t570 = extract<15:8>(v8409)
  t571 = extract<63:56>(v8614)
  t572 = extract<55:48>(v8614)
  t573 = extract<47:40>(v8614)
  t574 = extract<39:32>(v8614)
  t575 = extract<31:24>(v8614)
  t576 = extract<23:16>(v8614)
  t577 = extract<15:8>(v8614)
  t578 = extract<63:56>(v8622)
  t579 = extract<55:48>(v8622)
  t580 = extract<47:40>(v8622)
  t581 = extract<39:32>(v8622)
  t582 = extract<31:24>(v8622)
  t583 = extract<23:16>(v8622)
  t584 = extract<15:8>(v8622)
  t585 = extract<63:56>(v8654)
  t586 = extract<55:48>(v8654)
  t587 = extract<47:40>(v8654)
  t588 = extract<39:32>(v8654)
  t589 = extract<31:24>(v8654)
  t590 = extract<23:16>(v8654)
  t591 = extract<15:8>(v8654)
  t592 = extract<63:56>(v8652)
  t593 = extract<55:48>(v8652)
  t594 = extract<47:40>(v8652)
  t595 = extract<39:32>(v8652)
  t596 = extract<31:24>(v8652)
  t597 = extract<23:16>(v8652)
  t598 = extract<15:8>(v8652)
  t599 = extract<7:0>(v8800)
  t600 = (0x2 * extract<7:0>(v8800))
  t601 = (0x3 * extract<7:0>(v8800))
  t602 = (0x4 * extract<7:0>(v8800))
  t603 = (0x5 * extract<7:0>(v8800))
  t604 = (0x6 * extract<7:0>(v8800))
  t605 = (0x7 * extract<7:0>(v8800))
  t606 = (0x8 * extract<7:0>(v8800))
  t607 = (0x9 * extract<7:0>(v8800))
  t608 = (0xa * extract<7:0>(v8800))
  t609 = (0xb * extract<7:0>(v8800))
  t610 = (0xc * extract<7:0>(v8800))
  t611 = (0xd * extract<7:0>(v8800))
  t612 = (0xe * extract<7:0>(v8800))
  t613 = (0xf * extract<7:0>(v8800))
  t614 = (0x10 * extract<7:0>(v8800))
  t615 = (0x11 * extract<7:0>(v8800))
  t616 = (0x12 * extract<7:0>(v8800))
  t617 = (0x13 * extract<7:0>(v8800))
  t618 = (0x14 * extract<7:0>(v8800))
  t619 = (0x15 * extract<7:0>(v8800))
  t620 = (0x16 * extract<7:0>(v8800))
  t621 = (0x17 * extract<7:0>(v8800))
  t622 = (0x18 * extract<7:0>(v8800))
  t623 = (0x19 * extract<7:0>(v8800))
  t624 = (0x1a * extract<7:0>(v8800))
  t625 = (0x1b * extract<7:0>(v8800))
  t626 = (0x1c * extract<7:0>(v8800))
  t627 = (0x1d * extract<7:0>(v8800))
  t628 = (0x1e * extract<7:0>(v8800))
  t629 = (0x1f * extract<7:0>(v8800))
  t630 = (0x20 * extract<7:0>(v8800))
  t631 = (0x21 * extract<7:0>(v8800))
  t632 = (0x22 * extract<7:0>(v8800))
  t633 = (0x23 * extract<7:0>(v8800))
  t634 = (0x24 * extract<7:0>(v8800))
  t635 = (0x25 * extract<7:0>(v8800))
  t636 = (0x26 * extract<7:0>(v8800))
  t637 = (0x27 * extract<7:0>(v8800))
  t638 = (0x28 * extract<7:0>(v8800))
  t639 = (0x29 * extract<7:0>(v8800))
  t640 = (0x2a * extract<7:0>(v8800))
  t641 = (0x2b * extract<7:0>(v8800))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421595ae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414d136b: mov rbp, rsp
    rbp = v2770;

    // 0x1414d1375: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1414d137d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1414d1399: mov rdx, rcx
    rdx = v2805;

    // 0x1414d139c: mov r8, rcx
    r8 = v2805;

    // 0x1414d13ae: mov rax, rdx
    rax = v2822;

    // 0x1414d13e4: mov rdi, rdx
    rdi = v2903;

    // 0x1414d13eb: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1414d1424: mov rax, rsi
    rax = v2967;

    // 0x1414d1427: or rax, rdi
    rax = v2905;

    // 0x1414d1431: add r10, rax
    r10 = v2993;

    // 0x1414d143b: mov rcx, rdx
    rcx = v2918;

    // 0x1414d1491: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1414d1499: lea r14, [rax + 3]
    r14 = t1;

    // 0x1414d149d: shr r14, 0x3f
    r14 = t2;

    // 0x1414d14a1: mov r11, rax
    r11 = v3127;

    // 0x1414d14a4: shr r11, 0x3f
    r11 = t3;

    // 0x1414d14a8: mov ebx, r11d
    rbx = t4;

    // 0x1414d14ab: xor bl, r14b
    rbx = t5;

    // 0x1414d14ae: mov ecx, r11d
    rcx = t6;

    // 0x1414d14b1: xor cl, r9b
    rcx = t7;

    // 0x1414d14b4: mov edi, ecx
    rdi = t8;

    // 0x1414d14ca: mov r12, rax
    r12 = v3127;

    // 0x1414d14cd: xor r12, rsi
    r12 = t9;

    // 0x1414d14d0: imul r12, rsi
    r12 = t10;

    // 0x1414d14d4: mov rcx, r12
    rcx = v3196;

    // 0x1414d14d7: shr rcx, 0x3c
    rcx = t11;

    // 0x1414d14db: mov rdx, r12
    rdx = v3196;

    // 0x1414d14de: shr rdx, 0x20
    rdx = t12;

    // 0x1414d14e2: shr rdx, cl
    rdx = t13;

    // 0x1414d14e5: and bl, dil
    rbx = t14;

    // 0x1414d14e8: xor bl, r14b
    rbx = t15;

    // 0x1414d14eb: xor rdx, r12
    rdx = t16;

    // 0x1414d14ee: imul rdx, rsi
    rdx = t17;

    // 0x1414d14fc: mov r12, rax
    r12 = v3127;

    // 0x1414d14ff: mov rsi, rax
    rsi = v3127;

    // 0x1414d1502: xor r12, rdi
    r12 = t18;

    // 0x1414d1505: imul r12, rdi
    r12 = t19;

    // 0x1414d1509: mov rcx, r12
    rcx = v3263;

    // 0x1414d150c: shr rcx, 0x3c
    rcx = t20;

    // 0x1414d1510: mov r14, r12
    r14 = v3263;

    // 0x1414d1513: shr r14, 0x20
    r14 = t21;

    // 0x1414d1517: shr r14, cl
    r14 = t22;

    // 0x1414d151a: xor r14, r12
    r14 = t23;

    // 0x1414d151d: imul r14, rdi
    r14 = t24;

    // 0x1414d1521: xor r14, rdx
    r14 = t25;

    // 0x1414d1535: xor rax, r8
    rax = t26;

    // 0x1414d1538: imul rax, r8
    rax = t27;

    // 0x1414d153c: mov rcx, rax
    rcx = v3330;

    // 0x1414d153f: shr rcx, 0x3c
    rcx = t28;

    // 0x1414d1543: mov r12, rax
    r12 = v3330;

    // 0x1414d1546: shr r12, 0x20
    r12 = t29;

    // 0x1414d154a: shr r12, cl
    r12 = t30;

    // 0x1414d1557: xor rcx, r14
    rcx = t31;

    // 0x1414d155a: xor r12, rax
    r12 = t32;

    // 0x1414d155d: imul r12, r8
    r12 = t33;

    // 0x1414d1561: xor r12, rdx
    r12 = t34;

    // 0x1414d156e: xor r14, r12
    r14 = t35;

    // 0x1414d1571: or r14, rcx
    r14 = t36;

    // 0x1414d157e: xor rsi, rax
    rsi = t37;

    // 0x1414d1581: imul rsi, rax
    rsi = t38;

    // 0x1414d1585: mov rcx, rsi
    rcx = v3411;

    // 0x1414d1588: shr rcx, 0x3c
    rcx = t39;

    // 0x1414d158c: mov r12, rsi
    r12 = v3411;

    // 0x1414d158f: shr r12, 0x20
    r12 = t40;

    // 0x1414d1593: shr r12, cl
    r12 = t41;

    // 0x1414d1596: xor r12, rsi
    r12 = t42;

    // 0x1414d1599: imul r12, rax
    r12 = t43;

    // 0x1414d159d: xor r12, rdx
    r12 = t44;

    // 0x1414d15aa: xor rax, r12
    rax = t45;

    // 0x1414d15ad: mov r8, qword ptr [rbp - 0x28]
    r8 = v2937;

    // 0x1414d15b1: imul r15, r8
    r15 = v3060;

    // 0x1414d15c5: or rax, r14
    rax = t46;

    // 0x1414d15c8: setne cl
    rcx = t47;

    // 0x1414d15cb: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x1414d15ec: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x1414d15f6: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x1414d1601: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x1414d160c: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x1414d1617: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x1414d1622: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x1414d1630: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2406;

    // 0x1414d163e: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x1414d164c: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x1414d165a: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x1414d1665: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x1414d167d: add rsi, qword ptr [rax + r10]
    rsi = v3531;

    // 0x1414d169c: not bl
    rbx = t48;

    // 0x1414d169e: and cl, bl
    rcx = t49;

    // 0x1414d16a0: xor r11b, cl
    r11 = t50;

    // 0x1414d16a3: and r11b, byte ptr [rbp - 0x38]
    r11 = t51;

    // 0x1414d16a7: xor r11b, cl
    r11 = t52;

    // 0x1414d16aa: movzx eax, r11b
    rax = t53;

    // 0x1414d16ae: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3108;

    // 0x1414d16b2: imul rcx, rax
    rcx = t54;

    // 0x1414d16b6: mov rbx, rax
    rbx = v3757;

    // 0x1414d16b9: add rdx, rcx
    rdx = t55;

    // 0x1414d16bc: mov r12, qword ptr [rbp - 0x10]
    r12 = v2903;

    // 0x1414d16f5: mov r10, r9
    r10 = v2794;

    // 0x1414d16fb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2822;

    // 0x1414d170f: imul rax, rcx
    rax = v3848;

    // 0x1414d1713: mov r15, rcx
    r15 = v3834;

    // 0x1414d171a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2918;

    // 0x1414d1721: mov r9, qword ptr [rbp - 0x50]
    r9 = v2792;

    // 0x1414d1758: mov r11, qword ptr [rbp - 0x40]
    r11 = v3079;

    // 0x1414d176f: imul rcx, r8
    rcx = v3920;

    // 0x1414d1786: imul rdi, rbx
    rdi = t56;

    // 0x1414d1791: add rdx, rdi
    rdx = t57;

    // 0x1414d17a1: add r14, rdx
    r14 = v4034;

    // 0x1414d17c2: mov rsi, r10
    rsi = v3832;

    // 0x1414d17d5: imul rdx, r15
    rdx = v4095;

    // 0x1414d17ec: mov r10, rdx
    r10 = v4107;

    // 0x1414d1809: mov r11, rsi
    r11 = v4083;

    // 0x1414d181d: mov rsi, rdx
    rsi = v4176;

    // 0x1414d182d: imul rax, r8
    rax = v4136;

    // 0x1414d1844: imul rdx, rbx
    rdx = t58;

    // 0x1414d1848: add rsi, rdx
    rsi = t59;

    // 0x1414d1855: add r10, rsi
    r10 = v4246;

    // 0x1414d1861: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3613;

    // 0x1414d1868: mov r9, r12
    r9 = v4279;

    // 0x1414d186e: mov rax, r12
    rax = v4279;

    // 0x1414d188c: mov r15, r10
    r15 = v4315;

    // 0x1414d189a: add r15, r13
    r15 = v4328;

    // 0x1414d18a4: mov rcx, r11
    rcx = v4340;

    // 0x1414d18ab: add rcx, r15
    rcx = v4332;

    // 0x1414d18fe: mov rax, r12
    rax = v4279;

    // 0x1414d1915: mov r9, rsi
    r9 = v4370;

    // 0x1414d19cf: mov rax, qword ptr [rbp - 0xa0]
    rax = v2918;

    // 0x1414d19da: mov rdx, rsi
    rdx = v4830;

    // 0x1414d19ed: mov r11, qword ptr [rbp - 0x20]
    r11 = v3834;

    // 0x1414d19f1: imul rax, r11
    rax = v4864;

    // 0x1414d19ff: mov r15, qword ptr [rbp - 0x58]
    r15 = v4083;

    // 0x1414d1a29: mov r14, qword ptr [rbp - 0x28]
    r14 = v2937;

    // 0x1414d1a2d: imul rsi, r14
    rsi = v4907;

    // 0x1414d1a59: add rbx, rdi
    rbx = v4974;

    // 0x1414d1a74: mov rdx, rcx
    rdx = v4996;

    // 0x1414d1a77: mov rdi, rcx
    rdi = v4996;

    // 0x1414d1a7a: xor rdx, rax
    rdx = v5000;

    // 0x1414d1a81: mov rcx, rdx
    rcx = v5013;

    // 0x1414d1a88: mov rsi, rdx
    rsi = v5013;

    // 0x1414d1a9f: mov r8, rdi
    r8 = v5004;

    // 0x1414d1aa2: mov r9, rdi
    r9 = v5004;

    // 0x1414d1aa5: xor r8, rdx
    r8 = v5049;

    // 0x1414d1aac: mov rcx, r8
    rcx = v5062;

    // 0x1414d1ab3: mov rdi, r8
    rdi = v5062;

    // 0x1414d1ad5: mov r8, r9
    r8 = v5053;

    // 0x1414d1ad8: mov r10, r9
    r10 = v5053;

    // 0x1414d1adb: xor r8, rax
    r8 = v5113;

    // 0x1414d1ae2: mov rcx, r8
    rcx = v5126;

    // 0x1414d1ae9: mov r9, r8
    r9 = v5126;

    // 0x1414d1b21: mov r8, r10
    r8 = v5117;

    // 0x1414d1b2b: xor r8, rax
    r8 = v5192;

    // 0x1414d1b32: mov rcx, r8
    rcx = v5214;

    // 0x1414d1b39: mov r9, r8
    r9 = v5214;

    // 0x1414d1b6c: mov r8, r10
    r8 = v5117;

    // 0x1414d1b6f: xor r8, rdi
    r8 = v5286;

    // 0x1414d1b76: mov rcx, r8
    rcx = v5297;

    // 0x1414d1b7d: mov r9, r8
    r9 = v5297;

    // 0x1414d1ba8: mov r10, rcx
    r10 = v5358;

    // 0x1414d1bb9: mov r12, qword ptr [rbp - 0x60]
    r12 = v3514;

    // 0x1414d1bbd: mov rdi, r12
    rdi = v5380;

    // 0x1414d1bc7: mov rcx, rdi
    rcx = v5391;

    // 0x1414d1bce: mov rsi, rdi
    rsi = v5391;

    // 0x1414d1be5: mov r9, r12
    r9 = v5380;

    // 0x1414d1bef: mov rcx, r9
    rcx = v5438;

    // 0x1414d1bf6: mov rdi, r9
    rdi = v5438;

    // 0x1414d1c18: mov r8, r12
    r8 = v5380;

    // 0x1414d1c22: mov rcx, r8
    rcx = v5500;

    // 0x1414d1c29: mov r9, r8
    r9 = v5500;

    // 0x1414d1c64: mov r8, r12
    r8 = v5380;

    // 0x1414d1c6e: mov rcx, r8
    rcx = v5583;

    // 0x1414d1c75: mov r9, r8
    r9 = v5583;

    // 0x1414d1c9d: mov r9, r11
    r9 = v4872;

    // 0x1414d1cb1: sub rdi, rdx
    rdi = v5665;

    // 0x1414d1cb4: imul rdi, r8
    rdi = v5667;

    // 0x1414d1cc6: mov r10, rax
    r10 = v5690;

    // 0x1414d1cd7: mov r8, r12
    r8 = v5380;

    // 0x1414d1ce1: mov rcx, r8
    rcx = v5721;

    // 0x1414d1ce8: mov r9, r8
    r9 = v5721;

    // 0x1414d1cfc: add rdi, rdx
    rdi = v5675;

    // 0x1414d1d13: add rax, rdi
    rax = v5768;

    // 0x1414d1d20: mov r13, qword ptr [rbp - 0x70]
    r13 = v3652;

    // 0x1414d1d24: mov rdi, r13
    rdi = v5808;

    // 0x1414d1d27: xor rdi, rsi
    rdi = t60;

    // 0x1414d1d2a: imul rdi, rsi
    rdi = t61;

    // 0x1414d1d2e: mov rcx, rdi
    rcx = v5819;

    // 0x1414d1d31: shr rcx, 0x3c
    rcx = t62;

    // 0x1414d1d35: mov rdx, rdi
    rdx = v5819;

    // 0x1414d1d38: shr rdx, 0x20
    rdx = t63;

    // 0x1414d1d3c: shr rdx, cl
    rdx = t64;

    // 0x1414d1d49: mov r10, r13
    r10 = v5808;

    // 0x1414d1d4c: xor r10, r9
    r10 = t65;

    // 0x1414d1d4f: imul r10, r9
    r10 = t66;

    // 0x1414d1d53: mov rcx, r10
    rcx = v5859;

    // 0x1414d1d56: shr rcx, 0x3c
    rcx = t67;

    // 0x1414d1d5a: mov r8, r10
    r8 = v5859;

    // 0x1414d1d5d: shr r8, 0x20
    r8 = t68;

    // 0x1414d1d61: shr r8, cl
    r8 = t69;

    // 0x1414d1d64: xor rdx, rdi
    rdx = t70;

    // 0x1414d1d67: imul rdx, rsi
    rdx = t71;

    // 0x1414d1d6b: xor r8, r10
    r8 = t72;

    // 0x1414d1d6e: imul r8, r9
    r8 = t73;

    // 0x1414d1d72: xor rdx, r8
    rdx = t74;

    // 0x1414d1d7f: xor rsi, rdx
    rsi = t75;

    // 0x1414d1d8c: mov rdi, r13
    rdi = v5808;

    // 0x1414d1d8f: xor rdi, rdx
    rdi = t76;

    // 0x1414d1d92: imul rdi, rdx
    rdi = t77;

    // 0x1414d1d96: mov rcx, rdi
    rcx = v5937;

    // 0x1414d1d99: shr rcx, 0x3c
    rcx = t78;

    // 0x1414d1d9d: mov r9, rdi
    r9 = v5937;

    // 0x1414d1da0: shr r9, 0x20
    r9 = t79;

    // 0x1414d1da4: shr r9, cl
    r9 = t80;

    // 0x1414d1da7: xor r9, rdi
    r9 = t81;

    // 0x1414d1daa: imul r9, rdx
    r9 = t82;

    // 0x1414d1dae: xor r9, r8
    r9 = t83;

    // 0x1414d1dbb: xor rcx, r9
    rcx = t84;

    // 0x1414d1dd9: imul rdx, rdi
    rdx = v6004;

    // 0x1414d1ddd: or rcx, rsi
    rcx = t85;

    // 0x1414d1de4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3777;

    // 0x1414d1df6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4046;

    // 0x1414d1e02: sete sil
    rsi = t86;

    // 0x1414d1e10: mov r9, r13
    r9 = v5808;

    // 0x1414d1e13: xor r9, rdi
    r9 = t87;

    // 0x1414d1e16: imul r9, rdi
    r9 = t88;

    // 0x1414d1e1a: mov rcx, r9
    rcx = v6072;

    // 0x1414d1e1d: shr rcx, 0x3c
    rcx = t89;

    // 0x1414d1e21: mov r10, r9
    r10 = v6072;

    // 0x1414d1e24: shr r10, 0x20
    r10 = t90;

    // 0x1414d1e28: shr r10, cl
    r10 = t91;

    // 0x1414d1e35: mov r12, qword ptr [rbp - 0x68]
    r12 = v4258;

    // 0x1414d1e3d: and sil, r14b
    rsi = t92;

    // 0x1414d1e40: xor r10, r9
    r10 = t93;

    // 0x1414d1e43: imul r10, rdi
    r10 = t94;

    // 0x1414d1e47: xor r10, r8
    r10 = t95;

    // 0x1414d1e5a: sete r12b
    r12 = t96;

    // 0x1414d1e68: mov r9, r13
    r9 = v5808;

    // 0x1414d1e6b: xor r9, rdi
    r9 = t97;

    // 0x1414d1e6e: imul r9, rdi
    r9 = t98;

    // 0x1414d1e72: mov rcx, r9
    rcx = v6171;

    // 0x1414d1e75: shr rcx, 0x3c
    rcx = t99;

    // 0x1414d1e79: mov rbx, r9
    rbx = v6171;

    // 0x1414d1e7c: shr rbx, 0x20
    rbx = t100;

    // 0x1414d1e80: shr rbx, cl
    rbx = t101;

    // 0x1414d1e83: movzx ecx, sil
    rcx = t102;

    // 0x1414d1e87: and r12d, ecx
    r12 = t103;

    // 0x1414d1e8a: xor rbx, r9
    rbx = t104;

    // 0x1414d1e8d: imul rbx, rdi
    rbx = t105;

    // 0x1414d1e91: xor rbx, r8
    rbx = t106;

    // 0x1414d1e98: mov rsi, rbx
    rsi = v6223;

    // 0x1414d1e9b: sub rsi, rax
    rsi = t107;

    // 0x1414d1e9e: sub rsi, rdx
    rsi = t108;

    // 0x1414d1eab: mov r13, qword ptr [rbp - 0x80]
    r13 = v3587;

    // 0x1414d1eaf: mov r10, r13
    r10 = v6261;

    // 0x1414d1eb2: xor r10, r9
    r10 = t109;

    // 0x1414d1eb5: imul r10, r9
    r10 = t110;

    // 0x1414d1eb9: mov rcx, r10
    rcx = v6272;

    // 0x1414d1ebc: shr rcx, 0x3c
    rcx = t111;

    // 0x1414d1ec0: mov rdi, r10
    rdi = v6272;

    // 0x1414d1ec3: shr rdi, 0x20
    rdi = t112;

    // 0x1414d1ec7: shr rdi, cl
    rdi = t113;

    // 0x1414d1ed4: add r8, rsi
    r8 = t114;

    // 0x1414d1ed7: xor rdi, r10
    rdi = t115;

    // 0x1414d1eda: imul rdi, r9
    rdi = t116;

    // 0x1414d1ee8: mov r10, r13
    r10 = v6261;

    // 0x1414d1eeb: xor r10, r9
    r10 = t117;

    // 0x1414d1eee: imul r10, r9
    r10 = t118;

    // 0x1414d1ef2: mov rcx, r10
    rcx = v6333;

    // 0x1414d1ef5: shr rcx, 0x3c
    rcx = t119;

    // 0x1414d1ef9: mov rsi, r10
    rsi = v6333;

    // 0x1414d1efc: shr rsi, 0x20
    rsi = t120;

    // 0x1414d1f00: shr rsi, cl
    rsi = t121;

    // 0x1414d1f03: xor rsi, r10
    rsi = t122;

    // 0x1414d1f06: imul rsi, r9
    rsi = t123;

    // 0x1414d1f0a: xor rdi, rsi
    rdi = t124;

    // 0x1414d1f17: mov rbx, r13
    rbx = v6261;

    // 0x1414d1f1a: xor rbx, r10
    rbx = t125;

    // 0x1414d1f1d: imul rbx, r10
    rbx = t126;

    // 0x1414d1f21: mov rcx, rbx
    rcx = v6391;

    // 0x1414d1f24: shr rcx, 0x3c
    rcx = t127;

    // 0x1414d1f28: mov r9, rbx
    r9 = v6391;

    // 0x1414d1f2b: shr r9, 0x20
    r9 = t128;

    // 0x1414d1f2f: shr r9, cl
    r9 = t129;

    // 0x1414d1f3c: xor r14, rdi
    r14 = t130;

    // 0x1414d1f3f: xor r9, rbx
    r9 = t131;

    // 0x1414d1f42: imul r9, r10
    r9 = t132;

    // 0x1414d1f46: xor r9, rsi
    r9 = t133;

    // 0x1414d1f53: mov rbx, r13
    rbx = v6261;

    // 0x1414d1f56: xor rbx, rdi
    rbx = t134;

    // 0x1414d1f59: imul rbx, rdi
    rbx = t135;

    // 0x1414d1f5d: mov rcx, rbx
    rcx = v6458;

    // 0x1414d1f60: shr rcx, 0x3c
    rcx = t136;

    // 0x1414d1f64: mov r10, rbx
    r10 = v6458;

    // 0x1414d1f67: shr r10, 0x20
    r10 = t137;

    // 0x1414d1f6b: shr r10, cl
    r10 = t138;

    // 0x1414d1f78: xor rcx, r9
    rcx = t139;

    // 0x1414d1f7b: or rcx, r14
    rcx = t140;

    // 0x1414d1f7e: xor r10, rbx
    r10 = t141;

    // 0x1414d1f81: imul r10, rdi
    r10 = t142;

    // 0x1414d1f85: xor r10, rsi
    r10 = t143;

    // 0x1414d1f92: xor rsi, r10
    rsi = t144;

    // 0x1414d1f95: imul r8, r12
    r8 = t145;

    // 0x1414d1f99: mov r10, qword ptr [rbp - 0x10]
    r10 = v2903;

    // 0x1414d1fa0: mov r14, r15
    r14 = v4880;

    // 0x1414d1faa: add rdi, r8
    rdi = t146;

    // 0x1414d1fb7: sub r9, rdi
    r9 = t147;

    // 0x1414d1fc1: mov r13, rbx
    r13 = v6567;

    // 0x1414d1fc4: or rsi, rcx
    rsi = t148;

    // 0x1414d1fc7: sete cl
    rcx = t149;

    // 0x1414d1fca: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3765;

    // 0x1414d1fd1: or sil, cl
    rsi = t150;

    // 0x1414d1fd4: movzx ecx, sil
    rcx = t151;

    // 0x1414d1fdb: mov rsi, rcx
    rsi = v6597;

    // 0x1414d1fde: add rdi, r9
    rdi = v6549;

    // 0x1414d1feb: sub rcx, rdi
    rcx = t152;

    // 0x1414d1ff8: add rax, r8
    rax = t153;

    // 0x1414d1ffb: add rax, r9
    rax = v6640;

    // 0x1414d2008: add rdx, rax
    rdx = t154;

    // 0x1414d200f: mov r10, rsi
    r10 = v6604;

    // 0x1414d2012: add rdx, rcx
    rdx = v6658;

    // 0x1414d2019: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3548;

    // 0x1414d2020: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3626;

    // 0x1414d2027: sub rdx, rsi
    rdx = t155;

    // 0x1414d2035: mov al, byte ptr [rbp - 1]
    rax = t156;

    // 0x1414d2038: or al, cl
    rax = t157;

    // 0x1414d203d: mov r15, qword ptr [rbp - 0x40]
    r15 = v5358;

    // 0x1414d2044: mov r8, qword ptr [rbp - 0x20]
    r8 = v5690;

    // 0x1414d204f: mov rdi, r14
    rdi = v6538;

    // 0x1414d205a: mov r9, r11
    r9 = v6040;

    // 0x1414d2060: add rsi, rax
    rsi = v6693;

    // 0x1414d2063: sub r9, rsi
    r9 = t158;

    // 0x1414d2066: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6012;

    // 0x1414d206a: imul r9, rbx
    r9 = v6785;

    // 0x1414d206e: add rax, r9
    rax = v6795;

    // 0x1414d2071: sub rdx, rax
    rdx = t159;

    // 0x1414d207c: mov rax, r11
    rax = v6040;

    // 0x1414d2082: sub rax, rsi
    rax = t158;

    // 0x1414d2085: sub rax, r9
    rax = t160;

    // 0x1414d2088: add r9, rsi
    r9 = t161;

    // 0x1414d208b: mov rcx, rdx
    rcx = v6807;

    // 0x1414d208e: imul rcx, r12
    rcx = t162;

    // 0x1414d2092: sub rax, rcx
    rax = t163;

    // 0x1414d2095: sub rdx, rcx
    rdx = t164;

    // 0x1414d2098: add r9, rcx
    r9 = t165;

    // 0x1414d209f: mov rcx, rdx
    rcx = v6879;

    // 0x1414d20a2: sub rcx, rax
    rcx = v6899;

    // 0x1414d20a5: add r9, rax
    r9 = v6887;

    // 0x1414d20a8: mov r14, r10
    r14 = v6670;

    // 0x1414d20af: add r9, rcx
    r9 = v6909;

    // 0x1414d20c3: mov r10, qword ptr [rbp - 0x90]
    r10 = v3561;

    // 0x1414d20ca: sub r10, rdx
    r10 = t166;

    // 0x1414d20cd: mov rax, r8
    rax = v6736;

    // 0x1414d20d0: or rax, qword ptr [rbp - 0x48]
    rax = v5647;

    // 0x1414d20d4: mov rsi, rax
    rsi = v6960;

    // 0x1414d20d7: or rsi, r15
    rsi = v6967;

    // 0x1414d20e8: lea rcx, [r10 + rdi]
    rcx = t167;

    // 0x1414d20ec: imul rcx, rsi
    rcx = v6989;

    // 0x1414d20f0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3639;

    // 0x1414d20f7: sub rsi, rdx
    rsi = t168;

    // 0x1414d20fa: sub rsi, rcx
    rsi = t169;

    // 0x1414d20fd: add rsi, rdi
    rsi = t170;

    // 0x1414d2100: mov r8, rsi
    r8 = v7013;

    // 0x1414d2103: imul r8, rbx
    r8 = v7021;

    // 0x1414d2107: sub r10, rcx
    r10 = t171;

    // 0x1414d210a: sub r10, r8
    r10 = t172;

    // 0x1414d210d: add r10, rdi
    r10 = t173;

    // 0x1414d2110: mov rdi, r10
    rdi = v7043;

    // 0x1414d2113: add rcx, rdx
    rcx = t174;

    // 0x1414d2116: sub rsi, r8
    rsi = t175;

    // 0x1414d2119: add rcx, r8
    rcx = t176;

    // 0x1414d211c: mov rdx, r10
    rdx = v7043;

    // 0x1414d2123: imul rdx, r12
    rdx = t177;

    // 0x1414d2127: sub rsi, rdx
    rsi = t178;

    // 0x1414d212a: sub rdi, rdx
    rdi = t179;

    // 0x1414d212d: add rcx, rdx
    rcx = t180;

    // 0x1414d2138: sub rdi, rsi
    rdi = v7102;

    // 0x1414d213b: add rcx, rsi
    rcx = v7110;

    // 0x1414d2148: add rdx, rcx
    rdx = t181;

    // 0x1414d2153: add rdx, rdi
    rdx = v7151;

    // 0x1414d216b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3514;

    // 0x1414d2173: imul rax, rdi
    rax = v7197;

    // 0x1414d2177: mov rcx, rax
    rcx = v7203;

    // 0x1414d218f: mov rdx, rdi
    rdx = v7197;

    // 0x1414d2196: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3680;

    // 0x1414d21a3: imul rsi, rbx
    rsi = v7235;

    // 0x1414d21ad: or r12, r13
    r12 = v6205;

    // 0x1414d21b7: or r12, r14
    r12 = v7271;

    // 0x1414d21c1: imul rdx, r12
    rdx = t182;

    // 0x1414d21c5: add rdx, rcx
    rdx = v7307;

    // 0x1414d21cf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3574;

    // 0x1414d21d6: or eax, r8d
    rax = t183;

    // 0x1414d21d9: lea r12d, [r11 + r8]
    r12 = t184;

    // 0x1414d21dd: mov esi, r12d
    rsi = t184;

    // 0x1414d21e3: mov rax, qword ptr [rbp - 0x30]
    rax = v6703;

    // 0x1414d21f3: mov ecx, r8d
    rcx = t185;

    // 0x1414d21f6: and ecx, edx
    rcx = t186;

    // 0x1414d21f8: and esi, edx
    rsi = t187;

    // 0x1414d21fd: mov r14, r11
    r14 = v6040;

    // 0x1414d2204: mov rax, r8
    rax = v7332;

    // 0x1414d2207: shr rax, 0x1c
    rax = t188;

    // 0x1414d220b: mov ebx, eax
    rbx = t189;

    // 0x1414d220d: and ebx, edx
    rbx = t190;

    // 0x1414d220f: lea edi, [r14 + rax]
    rdi = t191;

    // 0x1414d2213: or eax, r14d
    rax = t192;

    // 0x1414d2224: seta cl
    rcx = t193;

    // 0x1414d2227: add edi, r13d
    rdi = t191;

    // 0x1414d222a: mov esi, edi
    rsi = t191;

    // 0x1414d222c: and esi, edx
    rsi = t194;

    // 0x1414d2230: sub edi, ecx
    rdi = t195;

    // 0x1414d2232: and edx, edi
    rdx = t196;

    // 0x1414d2234: shl rdi, 0x1c
    rdi = t197;

    // 0x1414d2238: or r12, rdi
    r12 = v7520;

    // 0x1414d223b: shr r8, 0x38
    r8 = t198;

    // 0x1414d223f: mov rdi, r11
    rdi = v6040;

    // 0x1414d2249: or r10b, r8b
    r10 = t199;

    // 0x1414d224c: mov r15, qword ptr [rbp - 0x58]
    r15 = v4083;

    // 0x1414d225e: seta bl
    rbx = t200;

    // 0x1414d2277: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x1414d227e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6672;

    // 0x1414d2289: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7174;

    // 0x1414d2294: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7311;

    // 0x1414d229c: seta bl
    rbx = t201;

    // 0x1414d229f: add eax, ecx
    rax = t202;

    // 0x1414d22a1: neg eax
    rax = t203;

    // 0x1414d22a8: sete al
    rax = t204;

    // 0x1414d22ab: add dil, r8b
    rdi = t199;

    // 0x1414d22ae: add dil, r13b
    rdi = t199;

    // 0x1414d22bb: and rdx, r12
    rdx = t205;

    // 0x1414d22be: and cl, al
    rcx = t206;

    // 0x1414d22c0: or cl, bl
    rcx = t207;

    // 0x1414d22c2: add cl, r10b
    rcx = t208;

    // 0x1414d22c5: mov eax, ecx
    rax = t209;

    // 0x1414d22c7: mul byte ptr [rbp - 0x58]
    rax = t210;

    // 0x1414d22ca: add dil, al
    rdi = t211;

    // 0x1414d22cd: movzx eax, dil
    rax = t212;

    // 0x1414d22d1: shl rax, 0x38
    rax = t213;

    // 0x1414d22d5: or rdx, rax
    rdx = t214;

    // 0x1414d22d8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7357;

    // 0x1414d22dc: or rdi, qword ptr [rbp - 0x100]
    rdi = v2967;

    // 0x1414d22e7: mov rax, r11
    rax = v6040;

    // 0x1414d22ea: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3574;

    // 0x1414d22f1: or rax, r14
    rax = v7819;

    // 0x1414d22f4: lea rcx, [r11 + r14]
    rcx = v7819;

    // 0x1414d22f8: mov rsi, rcx
    rsi = v7828;

    // 0x1414d22fe: mov rax, qword ptr [rbp - 0x18]
    rax = v6205;

    // 0x1414d2302: or rax, rdi
    rax = v7840;

    // 0x1414d2305: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3600;

    // 0x1414d230c: sub r10, rdx
    r10 = t215;

    // 0x1414d230f: imul rax, r10
    rax = t216;

    // 0x1414d231d: mov r8, r14
    r8 = v7819;

    // 0x1414d2320: and r8, rdi
    r8 = t217;

    // 0x1414d2323: and rsi, rdi
    rsi = t218;

    // 0x1414d2326: shr r14, 0x26
    r14 = t219;

    // 0x1414d2331: or ebx, r14d
    rbx = t220;

    // 0x1414d2337: adc r11d, r14d
    r11 = t221;

    // 0x1414d2340: sbb r11d, ebx
    r11 = t222;

    // 0x1414d2343: shl r11, 0x26
    r11 = t223;

    // 0x1414d2347: or r11, rcx
    r11 = v7946;

    // 0x1414d234a: sub r11, rdx
    r11 = t224;

    // 0x1414d234d: lea rcx, [rax + rdx]
    rcx = t225;

    // 0x1414d2351: sub r11, rax
    r11 = t226;

    // 0x1414d2354: mov rdx, r10
    rdx = v7851;

    // 0x1414d2357: sub rdx, rax
    rdx = t227;

    // 0x1414d235a: mov r13, qword ptr [rbp - 0x68]
    r13 = v6573;

    // 0x1414d2362: add rcx, r11
    rcx = v7968;

    // 0x1414d2365: sub rdx, r11
    rdx = v7980;

    // 0x1414d2368: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6917;

    // 0x1414d2370: add rdx, rcx
    rdx = v7994;

    // 0x1414d2384: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3613;

    // 0x1414d238b: mov rdx, rdi
    rdx = v8037;

    // 0x1414d2392: add rdx, qword ptr [rbp - 0xf0]
    rdx = v4830;

    // 0x1414d23a3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5358;

    // 0x1414d23b5: add r9, r11
    r9 = v8061;

    // 0x1414d23b8: mov r8, qword ptr [rbp - 0x48]
    r8 = v5647;

    // 0x1414d23bc: imul r9, r8
    r9 = v8063;

    // 0x1414d23d0: mov r10, qword ptr [rbp - 0x20]
    r10 = v5690;

    // 0x1414d23d8: sub r11, r14
    r11 = v8077;

    // 0x1414d23e8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6012;

    // 0x1414d23ec: imul r12, rcx
    r12 = v8111;

    // 0x1414d23f0: or rcx, r10
    rcx = v8119;

    // 0x1414d23f3: or rcx, qword ptr [rbp - 0x90]
    rcx = t228;

    // 0x1414d23fa: imul rdx, r8
    rdx = v8045;

    // 0x1414d23fe: mov r10, r8
    r10 = v8071;

    // 0x1414d2401: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5117;

    // 0x1414d2408: add r8, rdx
    r8 = v8139;

    // 0x1414d2415: or rcx, rsi
    rcx = v8132;

    // 0x1414d2418: imul rax, rcx
    rax = t229;

    // 0x1414d241c: add rax, r8
    rax = t230;

    // 0x1414d2426: or rcx, r10
    rcx = t231;

    // 0x1414d2433: imul rax, rcx
    rax = t232;

    // 0x1414d2441: add rcx, rax
    rcx = t233;

    // 0x1414d2444: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t234;

    // 0x1414d2455: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3127;

    // 0x1414d245c: sub rcx, rax
    rcx = v8244;

    // 0x1414d245f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7289;

    // 0x1414d2466: mov r8, qword ptr [rbp - 0x10]
    r8 = v7799;

    // 0x1414d246a: or rdx, r8
    rdx = v8254;

    // 0x1414d246d: imul rdx, rcx
    rdx = t235;

    // 0x1414d2471: add rdx, rax
    rdx = v8265;

    // 0x1414d2485: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6205;

    // 0x1414d2489: or r8d, edi
    r8 = t103;

    // 0x1414d248f: and eax, r8d
    rax = t236;

    // 0x1414d2492: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3665;

    // 0x1414d2499: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6046;

    // 0x1414d249d: sub rcx, rdx
    rcx = v8323;

    // 0x1414d24a0: and eax, 1
    rax = t237;

    // 0x1414d24a3: or eax, esi
    rax = t237;

    // 0x1414d24a5: imul rax, rcx
    rax = t238;

    // 0x1414d24a9: add rax, rdx
    rax = v8350;

    // 0x1414d24bd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6223;

    // 0x1414d24c1: sub rax, rcx
    rax = t239;

    // 0x1414d24c4: add rcx, qword ptr [rbp - 0xc8]
    rcx = t240;

    // 0x1414d24cb: mov rdx, rcx
    rdx = v8385;

    // 0x1414d24d8: add rcx, rdx
    rcx = t241;

    // 0x1414d24df: add rcx, rax
    rcx = v8397;

    // 0x1414d2507: imul rcx, rdi
    rcx = t242;

    // 0x1414d250b: sub r11, rcx
    r11 = t243;

    // 0x1414d2518: add rdx, r11
    rdx = t244;

    // 0x1414d251f: sub r11, rdx
    r11 = v8456;

    // 0x1414d252c: add rdi, r11
    rdi = t245;

    // 0x1414d2533: add rax, qword ptr [rbp - 0xa0]
    rax = v2918;

    // 0x1414d253d: add rax, r14
    rax = v8508;

    // 0x1414d2543: add rax, rcx
    rax = t246;

    // 0x1414d2546: add rax, rdx
    rax = v8532;

    // 0x1414d2549: add rax, rdi
    rax = v8540;

    // 0x1414d2556: add rcx, rax
    rcx = t247;

    // 0x1414d2559: add rcx, qword ptr [rbp - 0x28]
    rcx = t248;

    // 0x1414d255d: mov r12, r15
    r12 = v7636;

    // 0x1414d2567: pop rbp
    rbp = v2057;

    // 0x1403f4ea6: mov rsp, r12
    rsp = v8574;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6923;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7662;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7675;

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
    r9 = v8016;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8185;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8227;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8269;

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
    rdx = v8354;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8608;

    // 0x14014ff7b: mov rax, rcx
    rax = v8602;

    // 0x14014ff88: mov r10, rsi
    r10 = v8736;

    // 0x14014ff8b: imul r10, r8
    r10 = t249;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8744;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t250;

    // 0x14014ff96: mov rcx, r10
    rcx = v8744;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t251;

    // 0x14014ff9d: shr rbx, cl
    rbx = t252;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8658;

    // 0x14014ffa3: xor rbx, r10
    rbx = t253;

    // 0x14014ffa6: imul rbx, r8
    rbx = t254;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t255;

    // 0x14014ffad: shl rax, 0x30
    rax = t256;

    // 0x14014ffb1: or rax, r9
    rax = t257;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t258;

    // 0x14014ffc9: neg rcx
    rcx = t259;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t260;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t261;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t262;

    // 0x14014fff8: imul rdx, rbx
    rdx = t263;

    // 0x140150003: sub r9, rdx
    r9 = t264;

    // 0x140150006: mov rdx, rax
    rdx = v8800;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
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
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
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
    *(uint8_t*)0x7fff001feecf = t286;
    *(uint8_t*)0x7fff001feece = t287;
    *(uint8_t*)0x7fff001feecd = t288;
    *(uint8_t*)0x7fff001feecc = t289;
    *(uint8_t*)0x7fff001feecb = t290;
    *(uint8_t*)0x7fff001feeca = t291;
    *(uint8_t*)0x7fff001feec9 = t292;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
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
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t314;
    *(uint8_t*)0x7fff001fef46 = t315;
    *(uint8_t*)0x7fff001fef45 = t316;
    *(uint8_t*)0x7fff001fef44 = t317;
    *(uint8_t*)0x7fff001fef43 = t318;
    *(uint8_t*)0x7fff001fef42 = t319;
    *(uint8_t*)0x7fff001fef41 = t320;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef97 = t328;
    *(uint8_t*)0x7fff001fef96 = t329;
    *(uint8_t*)0x7fff001fef95 = t330;
    *(uint8_t*)0x7fff001fef94 = t331;
    *(uint8_t*)0x7fff001fef93 = t332;
    *(uint8_t*)0x7fff001fef92 = t333;
    *(uint8_t*)0x7fff001fef91 = t334;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t335;
    *(uint8_t*)0x7fff001fef9e = t336;
    *(uint8_t*)0x7fff001fef9d = t337;
    *(uint8_t*)0x7fff001fef9c = t338;
    *(uint8_t*)0x7fff001fef9b = t339;
    *(uint8_t*)0x7fff001fef9a = t340;
    *(uint8_t*)0x7fff001fef99 = t341;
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
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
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

    // 0x1403df52e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421595bf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421595d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414d136a: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414d139f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1414d13a6: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2822;

    // 0x1414d13aa: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1414d13cb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xed327d7198e8e53f;

    // 0x1414d13ce: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1414d13de: cmp r9, rax
    *(bytes<0>*)<sym> = 0xed327d7198e8e540;

    // 0x1414d13e7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2903;

    // 0x1414d13ff: cmp r9, rax
    *(bytes<0>*)<sym> = 0x38f3b8593ca12fc0;

    // 0x1414d1406: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2937;

    // 0x1414d1416: cmp r9, rax
    *(bytes<0>*)<sym> = 0x38f3b8593ca12fbf;

    // 0x1414d141d: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2967;

    // 0x1414d1434: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2918;

    // 0x1414d1441: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3022;

    // 0x1414d1479: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3079;

    // 0x1414d148d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3108;

    // 0x1414d14a8: mov ebx, r11d
    *(bytes<0>*)<sym> = t349;

    // 0x1414d14ae: mov ecx, r11d
    *(bytes<0>*)<sym> = t349;

    // 0x1414d14b4: mov edi, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x1414d14c3: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1414d152e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t351;
    *(uint8_t*)0x7fff001fed26 = t352;
    *(uint8_t*)0x7fff001fed25 = t353;
    *(uint8_t*)0x7fff001fed24 = t354;
    *(uint8_t*)0x7fff001fed23 = t355;
    *(uint8_t*)0x7fff001fed22 = t356;
    *(uint8_t*)0x7fff001fed21 = t357;
    *(uint64_t*)0x7fff001fed20 = v3127;

    // 0x1414d15d6: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3514;

    // 0x1414d15ef: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xf;
    *(uint8_t*)0x7fff001fed6e = 0x2a;
    *(uint8_t*)0x7fff001fed6d = 0x44;
    *(uint8_t*)0x7fff001fed6c = 0xbc;
    *(uint8_t*)0x7fff001fed6b = 0xee;
    *(uint8_t*)0x7fff001fed6a = 0xc4;
    *(uint8_t*)0x7fff001fed69 = 0x20;
    *(uint64_t*)0x7fff001fed68 = v3535;

    // 0x1414d15fa: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t358;
    *(uint8_t*)0x7fff001fed56 = t359;
    *(uint8_t*)0x7fff001fed55 = t360;
    *(uint8_t*)0x7fff001fed54 = t361;
    *(uint8_t*)0x7fff001fed53 = t362;
    *(uint8_t*)0x7fff001fed52 = t363;
    *(uint8_t*)0x7fff001fed51 = t364;
    *(uint64_t*)0x7fff001fed50 = v3548;

    // 0x1414d1605: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t365;
    *(uint8_t*)0x7fff001feda6 = t366;
    *(uint8_t*)0x7fff001feda5 = t367;
    *(uint8_t*)0x7fff001feda4 = t368;
    *(uint8_t*)0x7fff001feda3 = t369;
    *(uint8_t*)0x7fff001feda2 = t370;
    *(uint8_t*)0x7fff001feda1 = t371;
    *(uint64_t*)0x7fff001feda0 = v3561;

    // 0x1414d1610: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t372;
    *(uint8_t*)0x7fff001fed86 = t373;
    *(uint8_t*)0x7fff001fed85 = t374;
    *(uint8_t*)0x7fff001fed84 = t375;
    *(uint8_t*)0x7fff001fed83 = t376;
    *(uint8_t*)0x7fff001fed82 = t377;
    *(uint8_t*)0x7fff001fed81 = t378;
    *(uint64_t*)0x7fff001fed80 = v3574;

    // 0x1414d161e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t379;
    *(uint8_t*)0x7fff001fedb6 = t380;
    *(uint8_t*)0x7fff001fedb5 = t381;
    *(uint8_t*)0x7fff001fedb4 = t382;
    *(uint8_t*)0x7fff001fedb3 = t383;
    *(uint8_t*)0x7fff001fedb2 = t384;
    *(uint8_t*)0x7fff001fedb1 = t385;
    *(uint64_t*)0x7fff001fedb0 = v3587;

    // 0x1414d1629: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t386;
    *(uint8_t*)0x7fff001fed3e = t387;
    *(uint8_t*)0x7fff001fed3d = t388;
    *(uint8_t*)0x7fff001fed3c = t389;
    *(uint8_t*)0x7fff001fed3b = t390;
    *(uint8_t*)0x7fff001fed3a = t391;
    *(uint8_t*)0x7fff001fed39 = t392;
    *(uint64_t*)0x7fff001fed38 = v3600;

    // 0x1414d1637: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3613;

    // 0x1414d1645: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t393;
    *(uint8_t*)0x7fff001fed5e = t394;
    *(uint8_t*)0x7fff001fed5d = t395;
    *(uint8_t*)0x7fff001fed5c = t396;
    *(uint8_t*)0x7fff001fed5b = t397;
    *(uint8_t*)0x7fff001fed5a = t398;
    *(uint8_t*)0x7fff001fed59 = t399;
    *(uint64_t*)0x7fff001fed58 = v3626;

    // 0x1414d1653: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t400;
    *(uint8_t*)0x7fff001fed76 = t401;
    *(uint8_t*)0x7fff001fed75 = t402;
    *(uint8_t*)0x7fff001fed74 = t403;
    *(uint8_t*)0x7fff001fed73 = t404;
    *(uint8_t*)0x7fff001fed72 = t405;
    *(uint8_t*)0x7fff001fed71 = t406;
    *(uint64_t*)0x7fff001fed70 = v3639;

    // 0x1414d1661: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t407;
    *(uint8_t*)0x7fff001fedc6 = t408;
    *(uint8_t*)0x7fff001fedc5 = t409;
    *(uint8_t*)0x7fff001fedc4 = t410;
    *(uint8_t*)0x7fff001fedc3 = t411;
    *(uint8_t*)0x7fff001fedc2 = t412;
    *(uint8_t*)0x7fff001fedc1 = t413;
    *(uint64_t*)0x7fff001fedc0 = v3652;

    // 0x1414d166c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t414;
    *(uint8_t*)0x7fff001fed2e = t415;
    *(uint8_t*)0x7fff001fed2d = t416;
    *(uint8_t*)0x7fff001fed2c = t417;
    *(uint8_t*)0x7fff001fed2b = t418;
    *(uint8_t*)0x7fff001fed2a = t419;
    *(uint8_t*)0x7fff001fed29 = t420;
    *(uint64_t*)0x7fff001fed28 = v3665;

    // 0x1414d1681: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3680;

    // 0x1414d16aa: movzx eax, r11b
    *(bytes<0>*)<sym> = t421;
    *(bytes<0>*)<sym> = t422;

    // 0x1414d16c4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3777;

    // 0x1414d16df: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8e856c9561db29bf;

    // 0x1414d16e2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1414d16f2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8e856c9561db29c0;

    // 0x1414d1716: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3834;

    // 0x1414d178a: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t423;
    *(uint8_t*)0x7fff001fed66 = t424;
    *(uint8_t*)0x7fff001fed65 = t425;
    *(uint8_t*)0x7fff001fed64 = t426;
    *(uint8_t*)0x7fff001fed63 = t427;
    *(uint8_t*)0x7fff001fed62 = t428;
    *(uint8_t*)0x7fff001fed61 = t429;
    *(uint64_t*)0x7fff001fed60 = v3765;

    // 0x1414d17a4: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v4046;

    // 0x1414d180c: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4083;

    // 0x1414d1858: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4258;

    // 0x1414d18e3: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d191f: cmp r13, r15
    *(bytes<0>*)<sym> = v4328;

    // 0x1414d1926: cmp rsi, r15
    *(bytes<0>*)<sym> = v4370;

    // 0x1414d193a: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d197d: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d1984: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d199e: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d19c8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xb4;
    *(uint8_t*)0x7fff001fed46 = 0x73;
    *(uint8_t*)0x7fff001fed45 = 0xee;
    *(uint8_t*)0x7fff001fed44 = 0x7a;
    *(uint8_t*)0x7fff001fed43 = 0xc7;
    *(uint8_t*)0x7fff001fed42 = 0xc8;
    *(uint8_t*)0x7fff001fed41 = 0xba;
    *(uint64_t*)0x7fff001fed40 = v4830;

    // 0x1414d1b24: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5117;

    // 0x1414d1b9b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1c511b729f03447b;

    // 0x1414d1bab: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5358;

    // 0x1414d1ca3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5647;

    // 0x1414d1cc9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5690;

    // 0x1414d1dd5: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6012;

    // 0x1414d1dfe: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6046;

    // 0x1414d1e39: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4986;

    // 0x1414d1e57: cmp r10, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x1414d1e83: movzx ecx, sil
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x1414d1e87: and r12d, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x1414d1e94: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t434;
    *(uint8_t*)0x7fff001fedc6 = t435;
    *(uint8_t*)0x7fff001fedc5 = t436;
    *(uint8_t*)0x7fff001fedc4 = t437;
    *(uint8_t*)0x7fff001fedc3 = t438;
    *(uint8_t*)0x7fff001fedc2 = t439;
    *(uint8_t*)0x7fff001fedc1 = t440;
    *(uint64_t*)0x7fff001fedc0 = v6223;

    // 0x1414d1fd4: movzx ecx, sil
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x1414d2015: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t443;
    *(uint8_t*)0x7fff001fee0e = t444;
    *(uint8_t*)0x7fff001fee0d = t445;
    *(uint8_t*)0x7fff001fee0c = t446;
    *(uint8_t*)0x7fff001fee0b = t447;
    *(uint8_t*)0x7fff001fee0a = t448;
    *(uint8_t*)0x7fff001fee09 = t449;
    *(uint64_t*)0x7fff001fee08 = v6672;

    // 0x1414d2031: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6703;

    // 0x1414d20da: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6969;

    // 0x1414d211f: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t450;
    *(uint8_t*)0x7fff001fee1e = t451;
    *(uint8_t*)0x7fff001fee1d = t452;
    *(uint8_t*)0x7fff001fee1c = t453;
    *(uint8_t*)0x7fff001fee1b = t454;
    *(uint8_t*)0x7fff001fee1a = t455;
    *(uint8_t*)0x7fff001fee19 = t456;
    *(uint64_t*)0x7fff001fee18 = v6205;

    // 0x1414d2130: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6573;

    // 0x1414d214b: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6917;

    // 0x1414d2156: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t457;
    *(uint8_t*)0x7fff001fedae = t458;
    *(uint8_t*)0x7fff001fedad = t459;
    *(uint8_t*)0x7fff001fedac = t460;
    *(uint8_t*)0x7fff001fedab = t461;
    *(uint8_t*)0x7fff001fedaa = t462;
    *(uint8_t*)0x7fff001feda9 = t463;
    *(uint64_t*)0x7fff001feda8 = v7174;

    // 0x1414d21b0: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t464;
    *(uint8_t*)0x7fff001feda6 = t465;
    *(uint8_t*)0x7fff001feda5 = t466;
    *(uint8_t*)0x7fff001feda4 = t467;
    *(uint8_t*)0x7fff001feda3 = t454;
    *(uint8_t*)0x7fff001feda2 = t455;
    *(uint8_t*)0x7fff001feda1 = t456;
    *(uint64_t*)0x7fff001feda0 = v7271;

    // 0x1414d21ba: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t468;
    *(uint8_t*)0x7fff001fed9e = t469;
    *(uint8_t*)0x7fff001fed9d = t470;
    *(uint8_t*)0x7fff001fed9c = t471;
    *(uint8_t*)0x7fff001fed9b = t454;
    *(uint8_t*)0x7fff001fed9a = t455;
    *(uint8_t*)0x7fff001fed99 = t456;
    *(uint64_t*)0x7fff001fed98 = v7289;

    // 0x1414d21c8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t472;
    *(uint8_t*)0x7fff001fedd6 = t473;
    *(uint8_t*)0x7fff001fedd5 = t474;
    *(uint8_t*)0x7fff001fedd4 = t475;
    *(uint8_t*)0x7fff001fedd3 = t476;
    *(uint8_t*)0x7fff001fedd2 = t477;
    *(uint8_t*)0x7fff001fedd1 = t478;
    *(uint64_t*)0x7fff001fedd0 = v7311;

    // 0x1414d21d6: or eax, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x1414d21d9: lea r12d, [r11 + r8]
    *(bytes<0>*)<sym> = t479;

    // 0x1414d21ea: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7357;

    // 0x1414d21f3: mov ecx, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x1414d21f6: and ecx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x1414d21f8: and esi, edx
    *(bytes<0>*)<sym> = t481;

    // 0x1414d220b: mov ebx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1414d220d: and ebx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x1414d220f: lea edi, [r14 + rax]
    *(bytes<0>*)<sym> = t482;

    // 0x1414d2213: or eax, r14d
    *(bytes<0>*)<sym> = t482;

    // 0x1414d2219: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d2221: cmp r12d, esi
    *(bytes<0>*)<sym> = t484;

    // 0x1414d222c: and esi, edx
    *(bytes<0>*)<sym> = t485;

    // 0x1414d2230: sub edi, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x1414d2232: and edx, edi
    *(bytes<0>*)<sym> = t487;

    // 0x1414d2258: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0xc5;
    *(uint8_t*)0x7fff001fedde = 0xb8;
    *(uint8_t*)0x7fff001feddd = 0xd0;
    *(uint8_t*)0x7fff001feddc = 0x26;
    *(uint8_t*)0x7fff001feddb = 0x1d;
    *(uint8_t*)0x7fff001fedda = 0x2e;
    *(uint8_t*)0x7fff001fedd9 = 0x42;
    *(uint64_t*)0x7fff001fedd8 = v7568;

    // 0x1414d225c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d2264: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d2275: cmp edx, esi
    *(bytes<0>*)<sym> = t488;

    // 0x1414d2282: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t489;
    *(uint8_t*)0x7fff001fee46 = t490;
    *(uint8_t*)0x7fff001fee45 = t491;
    *(uint8_t*)0x7fff001fee44 = t492;
    *(uint8_t*)0x7fff001fee43 = t493;
    *(uint8_t*)0x7fff001fee42 = t494;
    *(uint8_t*)0x7fff001fee41 = t495;
    *(uint64_t*)0x7fff001fee40 = v7638;

    // 0x1414d2285: mov qword ptr [r15 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t496;
    *(uint8_t*)0x7fff001fee4e = t497;
    *(uint8_t*)0x7fff001fee4d = t498;
    *(uint8_t*)0x7fff001fee4c = t499;
    *(uint8_t*)0x7fff001fee4b = t500;
    *(uint8_t*)0x7fff001fee4a = t501;
    *(uint8_t*)0x7fff001fee49 = t502;
    *(uint64_t*)0x7fff001fee48 = v6923;

    // 0x1414d2290: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t503;
    *(uint8_t*)0x7fff001fee76 = t504;
    *(uint8_t*)0x7fff001fee75 = t505;
    *(uint8_t*)0x7fff001fee74 = t506;
    *(uint8_t*)0x7fff001fee73 = t507;
    *(uint8_t*)0x7fff001fee72 = t508;
    *(uint8_t*)0x7fff001fee71 = t509;
    *(uint64_t*)0x7fff001fee70 = v7662;

    // 0x1414d2298: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t510;
    *(uint8_t*)0x7fff001fee8e = t511;
    *(uint8_t*)0x7fff001fee8d = t512;
    *(uint8_t*)0x7fff001fee8c = t513;
    *(uint8_t*)0x7fff001fee8b = t514;
    *(uint8_t*)0x7fff001fee8a = t515;
    *(uint8_t*)0x7fff001fee89 = t516;
    *(uint64_t*)0x7fff001fee88 = v7675;

    // 0x1414d229f: add eax, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1414d22a1: neg eax
    *(bytes<0>*)<sym> = t518;

    // 0x1414d22a3: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t519;

    // 0x1414d22c5: mov eax, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1414d22cd: movzx eax, dil
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x1414d22e3: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7799;

    // 0x1414d2331: or ebx, r14d
    *(bytes<0>*)<sym> = t523;

    // 0x1414d2334: cmp rsi, r8
    *(bytes<0>*)<sym> = t524;

    // 0x1414d2337: adc r11d, r14d
    *(bytes<0>*)<sym> = t525;

    // 0x1414d233d: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7874;

    // 0x1414d2340: sbb r11d, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x1414d2373: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t527;
    *(uint8_t*)0x7fff001fef2e = t528;
    *(uint8_t*)0x7fff001fef2d = t529;
    *(uint8_t*)0x7fff001fef2c = t530;
    *(uint8_t*)0x7fff001fef2b = t531;
    *(uint8_t*)0x7fff001fef2a = t532;
    *(uint8_t*)0x7fff001fef29 = t533;
    *(uint64_t*)0x7fff001fef28 = v8016;

    // 0x1414d241f: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t534;
    *(uint8_t*)0x7fff001fef36 = t535;
    *(uint8_t*)0x7fff001fef35 = t536;
    *(uint8_t*)0x7fff001fef34 = t537;
    *(uint8_t*)0x7fff001fef33 = t538;
    *(uint8_t*)0x7fff001fef32 = t539;
    *(uint8_t*)0x7fff001fef31 = t540;
    *(uint64_t*)0x7fff001fef30 = v8185;

    // 0x1414d244c: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t541;
    *(uint8_t*)0x7fff001fef46 = t542;
    *(uint8_t*)0x7fff001fef45 = t543;
    *(uint8_t*)0x7fff001fef44 = t544;
    *(uint8_t*)0x7fff001fef43 = t545;
    *(uint8_t*)0x7fff001fef42 = t546;
    *(uint8_t*)0x7fff001fef41 = t547;
    *(uint64_t*)0x7fff001fef40 = v8227;

    // 0x1414d2474: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t548;
    *(uint8_t*)0x7fff001fef66 = t549;
    *(uint8_t*)0x7fff001fef65 = t550;
    *(uint8_t*)0x7fff001fef64 = t551;
    *(uint8_t*)0x7fff001fef63 = t552;
    *(uint8_t*)0x7fff001fef62 = t553;
    *(uint8_t*)0x7fff001fef61 = t554;
    *(uint64_t*)0x7fff001fef60 = v8269;

    // 0x1414d248f: and eax, r8d
    *(bytes<0>*)<sym> = t555;

    // 0x1414d24a0: and eax, 1
    *(bytes<0>*)<sym> = t556;

    // 0x1414d24ac: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t557;
    *(uint8_t*)0x7fff001fefb6 = t558;
    *(uint8_t*)0x7fff001fefb5 = t559;
    *(uint8_t*)0x7fff001fefb4 = t560;
    *(uint8_t*)0x7fff001fefb3 = t561;
    *(uint8_t*)0x7fff001fefb2 = t562;
    *(uint8_t*)0x7fff001fefb1 = t563;
    *(uint64_t*)0x7fff001fefb0 = v8354;

    // 0x1414d24e2: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t564;
    *(uint8_t*)0x7fff001fefde = t565;
    *(uint8_t*)0x7fff001fefdd = t566;
    *(uint8_t*)0x7fff001fefdc = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v8409;

    // 0x1403f4ea9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1403f4eae;

    // 0x1403f4eb6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1403f4eba;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t571;
    *(uint8_t*)0x7fff001feff6 = t572;
    *(uint8_t*)0x7fff001feff5 = t573;
    *(uint8_t*)0x7fff001feff4 = t574;
    *(uint8_t*)0x7fff001feff3 = t575;
    *(uint8_t*)0x7fff001feff2 = t576;
    *(uint8_t*)0x7fff001feff1 = t577;
    *(uint64_t*)0x7fff001feff0 = v8614;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t578;
    *(uint8_t*)0x7fff001fefee = t579;
    *(uint8_t*)0x7fff001fefed = t580;
    *(uint8_t*)0x7fff001fefec = t581;
    *(uint8_t*)0x7fff001fefeb = t582;
    *(uint8_t*)0x7fff001fefea = t583;
    *(uint8_t*)0x7fff001fefe9 = t584;
    *(uint64_t*)0x7fff001fefe8 = v8622;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t585;
    *(uint8_t*)0x7fff001fefe6 = t586;
    *(uint8_t*)0x7fff001fefe5 = t587;
    *(uint8_t*)0x7fff001fefe4 = t588;
    *(uint8_t*)0x7fff001fefe3 = t589;
    *(uint8_t*)0x7fff001fefe2 = t590;
    *(uint8_t*)0x7fff001fefe1 = t591;
    *(uint64_t*)0x7fff001fefe0 = v8654;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t592;
    *(uint8_t*)0x7fff001fefde = t593;
    *(uint8_t*)0x7fff001fefdd = t594;
    *(uint8_t*)0x7fff001fefdc = t595;
    *(uint8_t*)0x7fff001fefdb = t596;
    *(uint8_t*)0x7fff001fefda = t597;
    *(uint8_t*)0x7fff001fefd9 = t598;
    *(uint64_t*)0x7fff001fefd8 = v8652;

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
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;
```
