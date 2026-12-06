# Devirtualized pseudocode — chain driver_1403bd04a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bd04a` |
| seed | `0x3d21fcb6d44435fd` |
| insns_emulated | `4000` |
| expected_insns | `1134` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d07b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1069 |
| raw mem_writes | 6795 |
| stmts after lifting | 7864 |
| constant-only writes before fold | 6950 |
| constant-only writes after fold  | 6950 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 6359 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d07d
```

## CSE common sub-expressions

```
    t1 = (0x3 + v3127)
    t2 = (v3129 >> 0x3f)
    t3 = (v3138 >> 0x3f)
    t4 = zext<?>(v3147)
    t5 = concat(extract<63:8>(v3148), (extract<7:0>(v3140) ^ extract<7:0>(v3131)))
    t6 = zext<?>(v3157)
    t7 = concat(extract<63:8>(v3158), (extract<7:0>(v3140) ^ 0x8b))
    t8 = zext<?>(v3167)
    t9 = (v3187 ^ v3174)
   t10 = (v3189 * v3174)
   t11 = (v3200 >> 0x3c)
   t12 = (v3209 >> 0x20)
   t13 = (v3211 >> (zext<64>(extract<7:0>(v3202)) & 0x3f))
   t14 = concat(extract<63:8>(v3148), ((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0x8b)))
   t15 = concat(extract<63:8>(v3148), (((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0x8b)) ^ extract<7:0>(v3131)))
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
   t47 = concat(0x18eb0c, ((v3508 == 0) ? 0x1 : 0x0))
   t48 = concat(extract<63:8>(v3148), ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0x8b)) ^ extract<7:0>(v3131))))
   t49 = concat(0x18eb0c, (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0x8b)) ^ extract<7:0>(v3131)))))
   t50 = concat(extract<63:8>(v3140), (extract<7:0>(v3140) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0x8b)) ^ extract<7:0>(v3131))))))
   t51 = concat(extract<63:8>(v3140), ((extract<7:0>(v3140) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0x8b)) ^ extract<7:0>(v3131))))) & (extract<7:0>(v3140) ^ 0x8b)))
   t52 = concat(extract<63:8>(v3140), (((extract<7:0>(v3140) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0x8b)) ^ extract<7:0>(v3131))))) & (extract<7:0>(v3140) ^ 0x8b)) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0x8b)) ^ extract<7:0>(v3131))))))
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
   t86 = concat(0xf4a53a9fadd9b2, ((v6034 == 1) ? 0x1 : 0x0))
   t87 = (v6063 ^ v6061)
   t88 = (v6065 * v6061)
   t89 = (v6076 >> 0x3c)
   t90 = (v6085 >> 0x20)
   t91 = (v6087 >> (zext<64>(extract<7:0>(v6078)) & 0x3f))
   t92 = (v6094 ^ v6072)
   t93 = (v6123 * v6061)
   t94 = (v6130 ^ v5906)
   t95 = concat(0x0, ((v6156 == 1) ? 0x1 : 0x0))
   t96 = (v6162 ^ v6160)
   t97 = (v6164 * v6160)
   t98 = (v6175 >> 0x3c)
   t99 = (v6184 >> 0x20)
  t100 = (v6186 >> (zext<64>(extract<7:0>(v6177)) & 0x3f))
  t101 = (v6193 ^ v6171)
  t102 = (v6209 * v6160)
  t103 = (v6216 ^ v5906)
  t104 = (v6238 - v5798)
  t105 = (v6260 ^ v6256)
  t106 = (v6262 * v6256)
  t107 = (v6273 >> 0x3c)
  t108 = (v6282 >> 0x20)
  t109 = (v6284 >> (zext<64>(extract<7:0>(v6275)) & 0x3f))
  t110 = (v6298 + v6248)
  t111 = (v6291 ^ v6269)
  t112 = (v6308 * v6256)
  t113 = (v6321 ^ v6319)
  t114 = (v6323 * v6319)
  t115 = (v6334 >> 0x3c)
  t116 = (v6343 >> 0x20)
  t117 = (v6345 >> (zext<64>(extract<7:0>(v6336)) & 0x3f))
  t118 = (v6352 ^ v6330)
  t119 = (v6359 * v6319)
  t120 = (v6315 ^ v6366)
  t121 = (v6379 ^ v6377)
  t122 = (v6381 * v6377)
  t123 = (v6392 >> 0x3c)
  t124 = (v6401 >> 0x20)
  t125 = (v6403 >> (zext<64>(extract<7:0>(v6394)) & 0x3f))
  t126 = (v6417 ^ v6370)
  t127 = (v6410 ^ v6388)
  t128 = (v6426 * v6377)
  t129 = (v6433 ^ v6366)
  t130 = (v6446 ^ v6444)
  t131 = (v6448 * v6444)
  t132 = (v6459 >> 0x3c)
  t133 = (v6468 >> 0x20)
  t134 = (v6470 >> (zext<64>(extract<7:0>(v6461)) & 0x3f))
  t135 = (v6484 ^ v6437)
  t136 = (v6486 | v6419)
  t137 = (v6477 ^ v6455)
  t138 = (v6500 * v6444)
  t139 = (v6507 ^ v6366)
  t140 = (v6518 ^ v6511)
  t141 = (v6520 | v6493)
  t142 = concat(extract<63:8>(v6493), ((v6577 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v6581), (v3755 | ((v6577 == 1) ? 0x1 : 0x0)))
  t144 = zext<?>(v6591)
  t145 = (v6688 - v6690)
  t146 = -(v6774)
  t147 = (v6945 - v6937)
  t148 = (v6947 + v6984)
  t149 = (v6992 - v6937)
  t150 = (v6994 - v6988)
  t151 = (v7002 + v6984)
  t152 = (v6947 - v6988)
  t153 = (v7032 + v6984)
  t154 = (v6988 + v6937)
  t155 = (v7146 + v7138)
  t156 = zext<?>(v7331)
  t157 = zext<?>(v7339)
  t158 = zext<?>(v7374)
  t159 = zext<?>(v7377)
  t160 = zext<?>(v7385)
  t161 = (v7409 >> 0x1c)
  t162 = zext<?>(v7418)
  t163 = zext<?>(v7421)
  t164 = zext<?>(v7429)
  t165 = zext<?>(v7432)
  t166 = concat(0x0, (((~(v7466) & ~(v7470)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7484)
  t168 = zext<?>(v7500)
  t169 = zext<?>(v7509)
  t170 = (v7501 << 0x1c)
  t171 = (v7329 >> 0x38)
  t172 = concat(0x0, extract<7:0>(v7531))
  t173 = concat(extract<63:8>(v7422), 0x0)
  t174 = concat(extract<63:8>(v7422), (((~(v7627) & ~(v7631)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v7687)
  t176 = zext<?>(v7696)
  t177 = concat(extract<63:8>(v7697), ((v7710 == 1) ? 0x1 : 0x0))
  t178 = (v7730 & v7524)
  t179 = concat(0x0, ((((~(v7466) & ~(v7470)) == 1) ? 0x1 : 0x0) & ((v7710 == 1) ? 0x1 : 0x0)))
  t180 = concat(0x0, (((((~(v7466) & ~(v7470)) == 1) ? 0x1 : 0x0) & ((v7710 == 1) ? 0x1 : 0x0)) | (((~(v7627) & ~(v7631)) == 1) ? 0x1 : 0x0)))
  t181 = concat(0x0, ((((((~(v7466) & ~(v7470)) == 1) ? 0x1 : 0x0) & ((v7710 == 1) ? 0x1 : 0x0)) | (((~(v7627) & ~(v7631)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7531)))
  t182 = zext<?>(v7761)
  t183 = concat(extract<63:16>(v7762), (zext<16>(((((((~(v7466) & ~(v7470)) == 1) ? 0x1 : 0x0) & ((v7710 == 1) ? 0x1 : 0x0)) | (((~(v7627) & ~(v7631)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7531))) * 0xf7))
  t184 = concat(0x0, (extract<7:0>(v7531) + extract<7:0>((zext<16>(((((((~(v7466) & ~(v7470)) == 1) ? 0x1 : 0x0) & ((v7710 == 1) ? 0x1 : 0x0)) | (((~(v7627) & ~(v7631)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7531))) * 0xf7))))
  t185 = zext<?>(v7777)
  t186 = (v7778 << 0x38)
  t187 = (v7732 | v7780)
  t188 = (v7846 - v7787)
  t189 = (v7862 & v7860)
  t190 = (v7827 & v7860)
  t191 = (v7816 >> 0x26)
  t192 = zext<?>(v7894)
  t193 = zext<?>(v7910)
  t194 = zext<?>(v7934)
  t195 = (v7935 << 0x26)
  t196 = (v7950 - v7787)
  t197 = (v7856 + v7787)
  t198 = (v7957 - v7856)
  t199 = (v8368 - v8370)
  t200 = (v8370 + v3535)
  t201 = (v8390 + v8388)
  t202 = extract<63:56>(v2048)
  t203 = extract<55:48>(v2048)
  t204 = extract<47:40>(v2048)
  t205 = extract<39:32>(v2048)
  t206 = extract<31:24>(v2048)
  t207 = extract<23:16>(v2048)
  t208 = extract<15:8>(v2048)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2054)
  t217 = extract<55:48>(v2054)
  t218 = extract<47:40>(v2054)
  t219 = extract<39:32>(v2054)
  t220 = extract<31:24>(v2054)
  t221 = extract<23:16>(v2054)
  t222 = extract<15:8>(v2054)
  t223 = extract<63:56>(v2058)
  t224 = extract<55:48>(v2058)
  t225 = extract<47:40>(v2058)
  t226 = extract<39:32>(v2058)
  t227 = extract<31:24>(v2058)
  t228 = extract<23:16>(v2058)
  t229 = extract<15:8>(v2058)
  t230 = extract<63:56>(v2056)
  t231 = extract<55:48>(v2056)
  t232 = extract<47:40>(v2056)
  t233 = extract<39:32>(v2056)
  t234 = extract<31:24>(v2056)
  t235 = extract<23:16>(v2056)
  t236 = extract<15:8>(v2056)
  t237 = extract<63:56>(v2051)
  t238 = extract<55:48>(v2051)
  t239 = extract<47:40>(v2051)
  t240 = extract<39:32>(v2051)
  t241 = extract<31:24>(v2051)
  t242 = extract<23:16>(v2051)
  t243 = extract<15:8>(v2051)
  t244 = extract<63:56>(v2053)
  t245 = extract<55:48>(v2053)
  t246 = extract<47:40>(v2053)
  t247 = extract<39:32>(v2053)
  t248 = extract<31:24>(v2053)
  t249 = extract<23:16>(v2053)
  t250 = extract<15:8>(v2053)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2057)
  t259 = extract<55:48>(v2057)
  t260 = extract<47:40>(v2057)
  t261 = extract<39:32>(v2057)
  t262 = extract<31:24>(v2057)
  t263 = extract<23:16>(v2057)
  t264 = extract<15:8>(v2057)
  t265 = extract<63:56>(v2403)
  t266 = extract<55:48>(v2403)
  t267 = extract<47:40>(v2403)
  t268 = extract<39:32>(v2403)
  t269 = extract<31:24>(v2403)
  t270 = extract<23:16>(v2403)
  t271 = extract<15:8>(v2403)
  t272 = extract<63:56>(v2059)
  t273 = extract<55:48>(v2059)
  t274 = extract<47:40>(v2059)
  t275 = extract<39:32>(v2059)
  t276 = extract<31:24>(v2059)
  t277 = extract<23:16>(v2059)
  t278 = extract<15:8>(v2059)
  t279 = extract<63:56>(v2049)
  t280 = extract<55:48>(v2049)
  t281 = extract<47:40>(v2049)
  t282 = extract<39:32>(v2049)
  t283 = extract<31:24>(v2049)
  t284 = extract<23:16>(v2049)
  t285 = extract<15:8>(v2049)
  t286 = extract<31:0>(v3140)
  t287 = extract<31:0>(v3160)
  t288 = extract<63:56>(v3127)
  t289 = extract<55:48>(v3127)
  t290 = extract<47:40>(v3127)
  t291 = extract<39:32>(v3127)
  t292 = extract<31:24>(v3127)
  t293 = extract<23:16>(v3127)
  t294 = extract<15:8>(v3127)
  t295 = extract<63:56>(v3548)
  t296 = extract<55:48>(v3548)
  t297 = extract<47:40>(v3548)
  t298 = extract<39:32>(v3548)
  t299 = extract<31:24>(v3548)
  t300 = extract<23:16>(v3548)
  t301 = extract<15:8>(v3548)
  t302 = extract<63:56>(v3561)
  t303 = extract<55:48>(v3561)
  t304 = extract<47:40>(v3561)
  t305 = extract<39:32>(v3561)
  t306 = extract<31:24>(v3561)
  t307 = extract<23:16>(v3561)
  t308 = extract<15:8>(v3561)
  t309 = extract<63:56>(v3574)
  t310 = extract<55:48>(v3574)
  t311 = extract<47:40>(v3574)
  t312 = extract<39:32>(v3574)
  t313 = extract<31:24>(v3574)
  t314 = extract<23:16>(v3574)
  t315 = extract<15:8>(v3574)
  t316 = extract<63:56>(v3587)
  t317 = extract<55:48>(v3587)
  t318 = extract<47:40>(v3587)
  t319 = extract<39:32>(v3587)
  t320 = extract<31:24>(v3587)
  t321 = extract<23:16>(v3587)
  t322 = extract<15:8>(v3587)
  t323 = extract<63:56>(v3600)
  t324 = extract<55:48>(v3600)
  t325 = extract<47:40>(v3600)
  t326 = extract<39:32>(v3600)
  t327 = extract<31:24>(v3600)
  t328 = extract<23:16>(v3600)
  t329 = extract<15:8>(v3600)
  t330 = extract<63:56>(v3626)
  t331 = extract<55:48>(v3626)
  t332 = extract<47:40>(v3626)
  t333 = extract<39:32>(v3626)
  t334 = extract<31:24>(v3626)
  t335 = extract<23:16>(v3626)
  t336 = extract<15:8>(v3626)
  t337 = extract<63:56>(v3639)
  t338 = extract<55:48>(v3639)
  t339 = extract<47:40>(v3639)
  t340 = extract<39:32>(v3639)
  t341 = extract<31:24>(v3639)
  t342 = extract<23:16>(v3639)
  t343 = extract<15:8>(v3639)
  t344 = extract<63:56>(v3652)
  t345 = extract<55:48>(v3652)
  t346 = extract<47:40>(v3652)
  t347 = extract<39:32>(v3652)
  t348 = extract<31:24>(v3652)
  t349 = extract<23:16>(v3652)
  t350 = extract<15:8>(v3652)
  t351 = extract<63:56>(v3665)
  t352 = extract<55:48>(v3665)
  t353 = extract<47:40>(v3665)
  t354 = extract<39:32>(v3665)
  t355 = extract<31:24>(v3665)
  t356 = extract<23:16>(v3665)
  t357 = extract<15:8>(v3665)
  t358 = (((extract<7:0>(v3140) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0x8b)) ^ extract<7:0>(v3131))))) & (extract<7:0>(v3140) ^ 0x8b)) ^ (((v3508 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3140) ^ extract<7:0>(v3131)) & (extract<7:0>(v3140) ^ 0x8b)) ^ extract<7:0>(v3131)))))
  t359 = zext<?>(v3755)
  t360 = extract<63:56>(v3765)
  t361 = extract<55:48>(v3765)
  t362 = extract<47:40>(v3765)
  t363 = extract<39:32>(v3765)
  t364 = extract<31:24>(v3756)
  t365 = extract<23:16>(v3756)
  t366 = extract<15:8>(v3756)
  t367 = (v6134 - v6141)
  t368 = extract<63:56>(v6220)
  t369 = extract<55:48>(v6220)
  t370 = extract<47:40>(v6220)
  t371 = extract<39:32>(v6220)
  t372 = extract<31:24>(v6220)
  t373 = extract<23:16>(v6220)
  t374 = extract<15:8>(v6220)
  t375 = (v3755 | ((v6577 == 1) ? 0x1 : 0x0))
  t376 = zext<?>(v6590)
  t377 = extract<63:56>(v7171)
  t378 = extract<55:48>(v7171)
  t379 = extract<47:40>(v7171)
  t380 = extract<39:32>(v7171)
  t381 = extract<31:24>(v7171)
  t382 = extract<23:16>(v7171)
  t383 = extract<15:8>(v7171)
  t384 = extract<31:0>(v7329)
  t385 = (v7374 & 0xfffffff)
  t386 = (v7339 & 0xfffffff)
  t387 = extract<31:0>(v7411)
  t388 = (v7418 & 0xfffffff)
  t389 = -(v7385)
  t390 = (v7429 & 0xfffffff)
  t391 = -(extract<31:0>(v7472))
  t392 = (0xfffffff & v7500)
  t393 = (v7509 - v7484)
  t394 = extract<63:56>(v6920)
  t395 = extract<55:48>(v6920)
  t396 = extract<47:40>(v6920)
  t397 = extract<39:32>(v6920)
  t398 = extract<31:24>(v6920)
  t399 = extract<23:16>(v6920)
  t400 = extract<15:8>(v6920)
  t401 = extract<63:56>(v7659)
  t402 = extract<55:48>(v7659)
  t403 = extract<47:40>(v7659)
  t404 = extract<39:32>(v7659)
  t405 = extract<31:24>(v7659)
  t406 = extract<23:16>(v7659)
  t407 = extract<15:8>(v7659)
  t408 = (v7432 + extract<31:0>(v7472))
  t409 = -(v7687)
  t410 = (v7696 & 0xfffffff)
  t411 = extract<31:0>(v7753)
  t412 = (extract<7:0>(v7531) + extract<7:0>((zext<16>(((((((~(v7466) & ~(v7470)) == 1) ? 0x1 : 0x0) & ((v7710 == 1) ? 0x1 : 0x0)) | (((~(v7627) & ~(v7631)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7531))) * 0xf7)))
  t413 = zext<?>(v7776)
  t414 = extract<31:0>(v7878)
  t415 = (v7871 - v7864)
  t416 = (extract<31:0>(v7878) + zext<?>(v7904))
  t417 = (v7910 - (v7894 + zext<?>(v7928)))
  t418 = extract<63:56>(v8013)
  t419 = extract<55:48>(v8013)
  t420 = extract<47:40>(v8013)
  t421 = extract<39:32>(v8013)
  t422 = extract<31:24>(v8013)
  t423 = extract<23:16>(v8013)
  t424 = extract<15:8>(v8013)
  t425 = extract<63:56>(v8224)
  t426 = extract<55:48>(v8224)
  t427 = extract<47:40>(v8224)
  t428 = extract<39:32>(v8224)
  t429 = extract<31:24>(v8224)
  t430 = extract<23:16>(v8224)
  t431 = extract<15:8>(v8224)
  t432 = extract<63:56>(v8266)
  t433 = extract<55:48>(v8266)
  t434 = extract<47:40>(v8266)
  t435 = extract<39:32>(v8266)
  t436 = extract<31:24>(v8266)
  t437 = extract<23:16>(v8266)
  t438 = extract<15:8>(v8266)
  t439 = extract<63:56>(v8349)
  t440 = extract<55:48>(v8349)
  t441 = extract<47:40>(v8349)
  t442 = extract<39:32>(v8349)
  t443 = extract<31:24>(v8349)
  t444 = extract<23:16>(v8349)
  t445 = extract<15:8>(v8349)
  t446 = extract<63:56>(v8404)
  t447 = extract<55:48>(v8404)
  t448 = extract<47:40>(v8404)
  t449 = extract<39:32>(v8404)
  t450 = extract<31:24>(v8404)
  t451 = extract<23:16>(v8404)
  t452 = extract<15:8>(v8404)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ae193: mov rax, qword ptr [r12]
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
    rax = v2980;

    // 0x1414d142a: imul rax, rcx
    rax = v2864;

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

    // 0x1414d168c: sub r13, r15
    r13 = v3699;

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

    // 0x1414d1776: sub rsi, rcx
    rsi = v3969;

    // 0x1414d1786: imul rdi, rbx
    rdi = t56;

    // 0x1414d1791: add rdx, rdi
    rdx = t57;

    // 0x1414d179a: add r14, rcx
    r14 = v4026;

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

    // 0x1414d1834: sub rcx, rax
    rcx = v4200;

    // 0x1414d1844: imul rdx, rbx
    rdx = t58;

    // 0x1414d1848: add rsi, rdx
    rsi = t59;

    // 0x1414d184e: add r10, rax
    r10 = v4238;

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

    // 0x1414d1a31: sub rdx, rsi
    rdx = v4924;

    // 0x1414d1a44: add rax, rsi
    rax = v4956;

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

    // 0x1414d1ddd: or rcx, rsi
    rcx = t85;

    // 0x1414d1de0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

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

    // 0x1414d1e40: xor r10, r9
    r10 = t92;

    // 0x1414d1e43: imul r10, rdi
    r10 = t93;

    // 0x1414d1e47: xor r10, r8
    r10 = t94;

    // 0x1414d1e5a: sete r12b
    r12 = t95;

    // 0x1414d1e68: mov r9, r13
    r9 = v5808;

    // 0x1414d1e6b: xor r9, rdi
    r9 = t96;

    // 0x1414d1e6e: imul r9, rdi
    r9 = t97;

    // 0x1414d1e72: mov rcx, r9
    rcx = v6171;

    // 0x1414d1e75: shr rcx, 0x3c
    rcx = t98;

    // 0x1414d1e79: mov rbx, r9
    rbx = v6171;

    // 0x1414d1e7c: shr rbx, 0x20
    rbx = t99;

    // 0x1414d1e80: shr rbx, cl
    rbx = t100;

    // 0x1414d1e8a: xor rbx, r9
    rbx = t101;

    // 0x1414d1e8d: imul rbx, rdi
    rbx = t102;

    // 0x1414d1e91: xor rbx, r8
    rbx = t103;

    // 0x1414d1e98: mov rsi, rbx
    rsi = v6220;

    // 0x1414d1e9b: sub rsi, rax
    rsi = t104;

    // 0x1414d1e9e: sub rsi, rdx
    rsi = v6240;

    // 0x1414d1eab: mov r13, qword ptr [rbp - 0x80]
    r13 = v3587;

    // 0x1414d1eaf: mov r10, r13
    r10 = v6258;

    // 0x1414d1eb2: xor r10, r9
    r10 = t105;

    // 0x1414d1eb5: imul r10, r9
    r10 = t106;

    // 0x1414d1eb9: mov rcx, r10
    rcx = v6269;

    // 0x1414d1ebc: shr rcx, 0x3c
    rcx = t107;

    // 0x1414d1ec0: mov rdi, r10
    rdi = v6269;

    // 0x1414d1ec3: shr rdi, 0x20
    rdi = t108;

    // 0x1414d1ec7: shr rdi, cl
    rdi = t109;

    // 0x1414d1ed4: add r8, rsi
    r8 = t110;

    // 0x1414d1ed7: xor rdi, r10
    rdi = t111;

    // 0x1414d1eda: imul rdi, r9
    rdi = t112;

    // 0x1414d1ee8: mov r10, r13
    r10 = v6258;

    // 0x1414d1eeb: xor r10, r9
    r10 = t113;

    // 0x1414d1eee: imul r10, r9
    r10 = t114;

    // 0x1414d1ef2: mov rcx, r10
    rcx = v6330;

    // 0x1414d1ef5: shr rcx, 0x3c
    rcx = t115;

    // 0x1414d1ef9: mov rsi, r10
    rsi = v6330;

    // 0x1414d1efc: shr rsi, 0x20
    rsi = t116;

    // 0x1414d1f00: shr rsi, cl
    rsi = t117;

    // 0x1414d1f03: xor rsi, r10
    rsi = t118;

    // 0x1414d1f06: imul rsi, r9
    rsi = t119;

    // 0x1414d1f0a: xor rdi, rsi
    rdi = t120;

    // 0x1414d1f17: mov rbx, r13
    rbx = v6258;

    // 0x1414d1f1a: xor rbx, r10
    rbx = t121;

    // 0x1414d1f1d: imul rbx, r10
    rbx = t122;

    // 0x1414d1f21: mov rcx, rbx
    rcx = v6388;

    // 0x1414d1f24: shr rcx, 0x3c
    rcx = t123;

    // 0x1414d1f28: mov r9, rbx
    r9 = v6388;

    // 0x1414d1f2b: shr r9, 0x20
    r9 = t124;

    // 0x1414d1f2f: shr r9, cl
    r9 = t125;

    // 0x1414d1f3c: xor r14, rdi
    r14 = t126;

    // 0x1414d1f3f: xor r9, rbx
    r9 = t127;

    // 0x1414d1f42: imul r9, r10
    r9 = t128;

    // 0x1414d1f46: xor r9, rsi
    r9 = t129;

    // 0x1414d1f53: mov rbx, r13
    rbx = v6258;

    // 0x1414d1f56: xor rbx, rdi
    rbx = t130;

    // 0x1414d1f59: imul rbx, rdi
    rbx = t131;

    // 0x1414d1f5d: mov rcx, rbx
    rcx = v6455;

    // 0x1414d1f60: shr rcx, 0x3c
    rcx = t132;

    // 0x1414d1f64: mov r10, rbx
    r10 = v6455;

    // 0x1414d1f67: shr r10, 0x20
    r10 = t133;

    // 0x1414d1f6b: shr r10, cl
    r10 = t134;

    // 0x1414d1f78: xor rcx, r9
    rcx = t135;

    // 0x1414d1f7b: or rcx, r14
    rcx = t136;

    // 0x1414d1f7e: xor r10, rbx
    r10 = t137;

    // 0x1414d1f81: imul r10, rdi
    r10 = t138;

    // 0x1414d1f85: xor r10, rsi
    r10 = t139;

    // 0x1414d1f92: xor rsi, r10
    rsi = t140;

    // 0x1414d1f99: mov r10, qword ptr [rbp - 0x10]
    r10 = v2903;

    // 0x1414d1fa0: mov r14, r15
    r14 = v4880;

    // 0x1414d1fa6: lea rdi, [rax + rdx]
    rdi = v5798;

    // 0x1414d1faa: add rdi, r8
    rdi = v6544;

    // 0x1414d1fc1: mov r13, rbx
    r13 = v6564;

    // 0x1414d1fc4: or rsi, rcx
    rsi = t141;

    // 0x1414d1fc7: sete cl
    rcx = t142;

    // 0x1414d1fca: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3765;

    // 0x1414d1fd1: or sil, cl
    rsi = t143;

    // 0x1414d1fd4: movzx ecx, sil
    rcx = t144;

    // 0x1414d1fdb: mov rsi, rcx
    rsi = v6594;

    // 0x1414d1fde: add rdi, r9
    rdi = v6546;

    // 0x1414d1ff5: add rax, rdx
    rax = v6621;

    // 0x1414d1ff8: add rax, r8
    rax = v6629;

    // 0x1414d1ffb: add rax, r9
    rax = v6637;

    // 0x1414d200f: mov r10, rsi
    r10 = v6601;

    // 0x1414d2012: add rdx, rcx
    rdx = v6655;

    // 0x1414d2019: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3548;

    // 0x1414d2020: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3626;

    // 0x1414d2027: sub rdx, rsi
    rdx = t145;

    // 0x1414d203d: mov r15, qword ptr [rbp - 0x40]
    r15 = v5358;

    // 0x1414d2044: mov r8, qword ptr [rbp - 0x20]
    r8 = v5690;

    // 0x1414d204f: mov rdi, r14
    rdi = v6535;

    // 0x1414d205a: mov r9, r11
    r9 = v6040;

    // 0x1414d2060: add rsi, rax
    rsi = v6690;

    // 0x1414d2063: sub r9, rsi
    r9 = t146;

    // 0x1414d2066: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6012;

    // 0x1414d206e: add rax, r9
    rax = v6792;

    // 0x1414d2071: sub rdx, rax
    rdx = v6692;

    // 0x1414d207c: mov rax, r11
    rax = v6040;

    // 0x1414d2082: sub rax, rsi
    rax = t146;

    // 0x1414d2085: sub rax, r9
    rax = v6838;

    // 0x1414d2088: add r9, rsi
    r9 = v6774;

    // 0x1414d208b: mov rcx, rdx
    rcx = v6804;

    // 0x1414d2092: sub rax, rcx
    rax = v6846;

    // 0x1414d2095: sub rdx, rcx
    rdx = v6804;

    // 0x1414d2098: add r9, rcx
    r9 = v6854;

    // 0x1414d209f: mov rcx, rdx
    rcx = v6876;

    // 0x1414d20a2: sub rcx, rax
    rcx = v6896;

    // 0x1414d20a5: add r9, rax
    r9 = v6884;

    // 0x1414d20a8: mov r14, r10
    r14 = v6667;

    // 0x1414d20af: add r9, rcx
    r9 = v6906;

    // 0x1414d20c3: mov r10, qword ptr [rbp - 0x90]
    r10 = v3561;

    // 0x1414d20ca: sub r10, rdx
    r10 = t147;

    // 0x1414d20cd: mov rax, r8
    rax = v6733;

    // 0x1414d20d0: or rax, qword ptr [rbp - 0x48]
    rax = v5647;

    // 0x1414d20d4: mov rsi, rax
    rsi = v6957;

    // 0x1414d20d7: or rsi, r15
    rsi = v6964;

    // 0x1414d20e8: lea rcx, [r10 + rdi]
    rcx = t148;

    // 0x1414d20ec: imul rcx, rsi
    rcx = v6986;

    // 0x1414d20f0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3639;

    // 0x1414d20f7: sub rsi, rdx
    rsi = t149;

    // 0x1414d20fa: sub rsi, rcx
    rsi = t150;

    // 0x1414d20fd: add rsi, rdi
    rsi = t151;

    // 0x1414d2100: mov r8, rsi
    r8 = v7010;

    // 0x1414d2107: sub r10, rcx
    r10 = t152;

    // 0x1414d210a: sub r10, r8
    r10 = v7024;

    // 0x1414d210d: add r10, rdi
    r10 = t153;

    // 0x1414d2110: mov rdi, r10
    rdi = v7040;

    // 0x1414d2113: add rcx, rdx
    rcx = t154;

    // 0x1414d2116: sub rsi, r8
    rsi = v7010;

    // 0x1414d2119: add rcx, r8
    rcx = v7050;

    // 0x1414d211c: mov rdx, r10
    rdx = v7040;

    // 0x1414d2127: sub rsi, rdx
    rsi = v7058;

    // 0x1414d212a: sub rdi, rdx
    rdi = v7048;

    // 0x1414d212d: add rcx, rdx
    rcx = v7066;

    // 0x1414d2138: sub rdi, rsi
    rdi = v7099;

    // 0x1414d213b: add rcx, rsi
    rcx = v7107;

    // 0x1414d2148: add rdx, rcx
    rdx = t155;

    // 0x1414d2153: add rdx, rdi
    rdx = v7148;

    // 0x1414d216b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3514;

    // 0x1414d2173: imul rax, rdi
    rax = v7194;

    // 0x1414d2177: mov rcx, rax
    rcx = v7200;

    // 0x1414d218f: mov rdx, rdi
    rdx = v7194;

    // 0x1414d2196: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3680;

    // 0x1414d21a7: add rcx, rsi
    rcx = v7212;

    // 0x1414d21aa: sub rdx, rsi
    rdx = v7240;

    // 0x1414d21ad: or r12, r13
    r12 = v6570;

    // 0x1414d21b7: or r12, r14
    r12 = v6914;

    // 0x1414d21c5: add rdx, rcx
    rdx = v7252;

    // 0x1414d21cf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3574;

    // 0x1414d21d6: or eax, r8d
    rax = t156;

    // 0x1414d21d9: lea r12d, [r11 + r8]
    r12 = t157;

    // 0x1414d21dd: mov esi, r12d
    rsi = t157;

    // 0x1414d21e3: mov rax, qword ptr [rbp - 0x30]
    rax = v6700;

    // 0x1414d21f3: mov ecx, r8d
    rcx = t158;

    // 0x1414d21f6: and ecx, edx
    rcx = t159;

    // 0x1414d21f8: and esi, edx
    rsi = t160;

    // 0x1414d21fd: mov r14, r11
    r14 = v6040;

    // 0x1414d2204: mov rax, r8
    rax = v7329;

    // 0x1414d2207: shr rax, 0x1c
    rax = t161;

    // 0x1414d220b: mov ebx, eax
    rbx = t162;

    // 0x1414d220d: and ebx, edx
    rbx = t163;

    // 0x1414d220f: lea edi, [r14 + rax]
    rdi = t164;

    // 0x1414d2213: or eax, r14d
    rax = t165;

    // 0x1414d2224: seta cl
    rcx = t166;

    // 0x1414d2227: add edi, r13d
    rdi = t164;

    // 0x1414d222a: mov esi, edi
    rsi = t164;

    // 0x1414d222c: and esi, edx
    rsi = t167;

    // 0x1414d2230: sub edi, ecx
    rdi = t168;

    // 0x1414d2232: and edx, edi
    rdx = t169;

    // 0x1414d2234: shl rdi, 0x1c
    rdi = t170;

    // 0x1414d2238: or r12, rdi
    r12 = v7517;

    // 0x1414d223b: shr r8, 0x38
    r8 = t171;

    // 0x1414d223f: mov rdi, r11
    rdi = v6040;

    // 0x1414d2249: or r10b, r8b
    r10 = t172;

    // 0x1414d224c: mov r15, qword ptr [rbp - 0x58]
    r15 = v4083;

    // 0x1414d225e: seta bl
    rbx = t173;

    // 0x1414d2277: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x1414d227e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6669;

    // 0x1414d2289: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7171;

    // 0x1414d2294: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7308;

    // 0x1414d229c: seta bl
    rbx = t174;

    // 0x1414d229f: add eax, ecx
    rax = t175;

    // 0x1414d22a1: neg eax
    rax = t176;

    // 0x1414d22a8: sete al
    rax = t177;

    // 0x1414d22ab: add dil, r8b
    rdi = t172;

    // 0x1414d22ae: add dil, r13b
    rdi = t172;

    // 0x1414d22bb: and rdx, r12
    rdx = t178;

    // 0x1414d22be: and cl, al
    rcx = t179;

    // 0x1414d22c0: or cl, bl
    rcx = t180;

    // 0x1414d22c2: add cl, r10b
    rcx = t181;

    // 0x1414d22c5: mov eax, ecx
    rax = t182;

    // 0x1414d22c7: mul byte ptr [rbp - 0x58]
    rax = t183;

    // 0x1414d22ca: add dil, al
    rdi = t184;

    // 0x1414d22cd: movzx eax, dil
    rax = t185;

    // 0x1414d22d1: shl rax, 0x38
    rax = t186;

    // 0x1414d22d5: or rdx, rax
    rdx = t187;

    // 0x1414d22d8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7354;

    // 0x1414d22dc: or rdi, qword ptr [rbp - 0x100]
    rdi = v2967;

    // 0x1414d22e7: mov rax, r11
    rax = v6040;

    // 0x1414d22ea: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3574;

    // 0x1414d22f1: or rax, r14
    rax = v7816;

    // 0x1414d22f4: lea rcx, [r11 + r14]
    rcx = v7816;

    // 0x1414d22f8: mov rsi, rcx
    rsi = v7825;

    // 0x1414d22fe: mov rax, qword ptr [rbp - 0x18]
    rax = v6202;

    // 0x1414d2302: or rax, rdi
    rax = v7796;

    // 0x1414d2305: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3600;

    // 0x1414d230c: sub r10, rdx
    r10 = t188;

    // 0x1414d230f: imul rax, r10
    rax = v7848;

    // 0x1414d231d: mov r8, r14
    r8 = v7816;

    // 0x1414d2320: and r8, rdi
    r8 = t189;

    // 0x1414d2323: and rsi, rdi
    rsi = t190;

    // 0x1414d2326: shr r14, 0x26
    r14 = t191;

    // 0x1414d2331: or ebx, r14d
    rbx = t192;

    // 0x1414d2337: adc r11d, r14d
    r11 = t193;

    // 0x1414d2340: sbb r11d, ebx
    r11 = t194;

    // 0x1414d2343: shl r11, 0x26
    r11 = t195;

    // 0x1414d2347: or r11, rcx
    r11 = v7943;

    // 0x1414d234a: sub r11, rdx
    r11 = t196;

    // 0x1414d234d: lea rcx, [rax + rdx]
    rcx = t197;

    // 0x1414d2351: sub r11, rax
    r11 = t198;

    // 0x1414d2354: mov rdx, r10
    rdx = v7848;

    // 0x1414d235a: mov r13, qword ptr [rbp - 0x68]
    r13 = v6570;

    // 0x1414d2362: add rcx, r11
    rcx = v7965;

    // 0x1414d2365: sub rdx, r11
    rdx = v7977;

    // 0x1414d2368: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6914;

    // 0x1414d2370: add rdx, rcx
    rdx = v7991;

    // 0x1414d2384: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3613;

    // 0x1414d238b: mov rdx, rdi
    rdx = v8034;

    // 0x1414d2392: add rdx, qword ptr [rbp - 0xf0]
    rdx = v4830;

    // 0x1414d23a3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5358;

    // 0x1414d23b5: add r9, r11
    r9 = v8058;

    // 0x1414d23b8: mov r8, qword ptr [rbp - 0x48]
    r8 = v5647;

    // 0x1414d23bc: imul r9, r8
    r9 = v8060;

    // 0x1414d23d0: mov r10, qword ptr [rbp - 0x20]
    r10 = v5690;

    // 0x1414d23d8: sub r11, r14
    r11 = v8074;

    // 0x1414d23e8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6012;

    // 0x1414d23f0: or rcx, r10
    rcx = v8092;

    // 0x1414d23f3: or rcx, qword ptr [rbp - 0x90]
    rcx = v7268;

    // 0x1414d23fa: imul rdx, r8
    rdx = v8042;

    // 0x1414d23fe: mov r10, r8
    r10 = v8068;

    // 0x1414d2401: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5117;

    // 0x1414d2408: add r8, rdx
    r8 = v8136;

    // 0x1414d2415: or rcx, rsi
    rcx = v8007;

    // 0x1414d241c: add rax, r8
    rax = v8144;

    // 0x1414d2426: or rcx, r10
    rcx = v8140;

    // 0x1414d2433: imul rax, rcx
    rax = v8208;

    // 0x1414d2444: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v3639;

    // 0x1414d2455: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3127;

    // 0x1414d245c: sub rcx, rax
    rcx = v8241;

    // 0x1414d245f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7286;

    // 0x1414d2466: mov r8, qword ptr [rbp - 0x10]
    r8 = v7796;

    // 0x1414d246a: or rdx, r8
    rdx = v8253;

    // 0x1414d246d: imul rdx, rcx
    rdx = v8243;

    // 0x1414d2471: add rdx, rax
    rdx = v8262;

    // 0x1414d2485: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6202;

    // 0x1414d2492: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3665;

    // 0x1414d2499: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6046;

    // 0x1414d249d: sub rcx, rdx
    rcx = v8319;

    // 0x1414d24a5: imul rax, rcx
    rax = v8323;

    // 0x1414d24a9: add rax, rdx
    rax = v8345;

    // 0x1414d24bd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6220;

    // 0x1414d24c1: sub rax, rcx
    rax = t199;

    // 0x1414d24c4: add rcx, qword ptr [rbp - 0xc8]
    rcx = t200;

    // 0x1414d24cb: mov rdx, rcx
    rdx = v8380;

    // 0x1414d24d8: add rcx, rdx
    rcx = t201;

    // 0x1414d24df: add rcx, rax
    rcx = v8392;

    // 0x1414d24f7: sub r11, r12
    r11 = v8098;

    // 0x1414d250b: sub r11, rcx
    r11 = v8429;

    // 0x1414d251f: sub r11, rdx
    r11 = v8451;

    // 0x1414d2533: add rax, qword ptr [rbp - 0xa0]
    rax = v2918;

    // 0x1414d253d: add rax, r14
    rax = v8503;

    // 0x1414d2540: add rax, r12
    rax = v8511;

    // 0x1414d2543: add rax, rcx
    rax = v8519;

    // 0x1414d2546: add rax, rdx
    rax = v8527;

    // 0x1414d2549: add rax, rdi
    rax = v8535;

    // 0x1414d255d: mov r12, r15
    r12 = v7633;

    // 0x1414d2567: pop rbp
    rbp = v2057;

    // 0x140446b4e: mov rsp, r12
    rsp = v8569;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6920;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7659;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7672;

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
    r9 = v8013;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8182;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8224;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8266;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v8349;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140446b5e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee77 = t209;
    *(uint8_t*)0x7fff001fee76 = t210;
    *(uint8_t*)0x7fff001fee75 = t211;
    *(uint8_t*)0x7fff001fee74 = t212;
    *(uint8_t*)0x7fff001fee73 = t213;
    *(uint8_t*)0x7fff001fee72 = t214;
    *(uint8_t*)0x7fff001fee71 = t215;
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
    *(uint8_t*)0x7fff001fee97 = t216;
    *(uint8_t*)0x7fff001fee96 = t217;
    *(uint8_t*)0x7fff001fee95 = t218;
    *(uint8_t*)0x7fff001fee94 = t219;
    *(uint8_t*)0x7fff001fee93 = t220;
    *(uint8_t*)0x7fff001fee92 = t221;
    *(uint8_t*)0x7fff001fee91 = t222;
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
    *(uint8_t*)0x7fff001feecf = t223;
    *(uint8_t*)0x7fff001feece = t224;
    *(uint8_t*)0x7fff001feecd = t225;
    *(uint8_t*)0x7fff001feecc = t226;
    *(uint8_t*)0x7fff001feecb = t227;
    *(uint8_t*)0x7fff001feeca = t228;
    *(uint8_t*)0x7fff001feec9 = t229;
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
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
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
    *(uint8_t*)0x7fff001fef2f = t237;
    *(uint8_t*)0x7fff001fef2e = t238;
    *(uint8_t*)0x7fff001fef2d = t239;
    *(uint8_t*)0x7fff001fef2c = t240;
    *(uint8_t*)0x7fff001fef2b = t241;
    *(uint8_t*)0x7fff001fef2a = t242;
    *(uint8_t*)0x7fff001fef29 = t243;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t244;
    *(uint8_t*)0x7fff001fef3e = t245;
    *(uint8_t*)0x7fff001fef3d = t246;
    *(uint8_t*)0x7fff001fef3c = t247;
    *(uint8_t*)0x7fff001fef3b = t248;
    *(uint8_t*)0x7fff001fef3a = t249;
    *(uint8_t*)0x7fff001fef39 = t250;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t251;
    *(uint8_t*)0x7fff001fef46 = t252;
    *(uint8_t*)0x7fff001fef45 = t253;
    *(uint8_t*)0x7fff001fef44 = t254;
    *(uint8_t*)0x7fff001fef43 = t255;
    *(uint8_t*)0x7fff001fef42 = t256;
    *(uint8_t*)0x7fff001fef41 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef97 = t265;
    *(uint8_t*)0x7fff001fef96 = t266;
    *(uint8_t*)0x7fff001fef95 = t267;
    *(uint8_t*)0x7fff001fef94 = t268;
    *(uint8_t*)0x7fff001fef93 = t269;
    *(uint8_t*)0x7fff001fef92 = t270;
    *(uint8_t*)0x7fff001fef91 = t271;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t272;
    *(uint8_t*)0x7fff001fef9e = t273;
    *(uint8_t*)0x7fff001fef9d = t274;
    *(uint8_t*)0x7fff001fef9c = t275;
    *(uint8_t*)0x7fff001fef9b = t276;
    *(uint8_t*)0x7fff001fef9a = t277;
    *(uint8_t*)0x7fff001fef99 = t278;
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
    *(uint8_t*)0x7fff001fefb7 = t279;
    *(uint8_t*)0x7fff001fefb6 = t280;
    *(uint8_t*)0x7fff001fefb5 = t281;
    *(uint8_t*)0x7fff001fefb4 = t282;
    *(uint8_t*)0x7fff001fefb3 = t283;
    *(uint8_t*)0x7fff001fefb2 = t284;
    *(uint8_t*)0x7fff001fefb1 = t285;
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

    // 0x1403bd061: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ae1a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ae1b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414d136a: push rbp
    *(uint8_t*)0x7fff001fee37 = t258;
    *(uint8_t*)0x7fff001fee36 = t259;
    *(uint8_t*)0x7fff001fee35 = t260;
    *(uint8_t*)0x7fff001fee34 = t261;
    *(uint8_t*)0x7fff001fee33 = t262;
    *(uint8_t*)0x7fff001fee32 = t263;
    *(uint8_t*)0x7fff001fee31 = t264;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414d139f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1414d13a6: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2822;

    // 0x1414d13aa: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1414d13cb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9e5e469094a5af17;

    // 0x1414d13ce: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1414d13de: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9e5e469094a5af18;

    // 0x1414d13e7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2903;

    // 0x1414d13ff: cmp r9, rax
    *(bytes<0>*)<sym> = 0xea1f8178385df998;

    // 0x1414d1406: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2937;

    // 0x1414d1416: cmp r9, rax
    *(bytes<0>*)<sym> = 0xea1f8178385df997;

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
    *(bytes<0>*)<sym> = t286;

    // 0x1414d14ae: mov ecx, r11d
    *(bytes<0>*)<sym> = t286;

    // 0x1414d14b4: mov edi, ecx
    *(bytes<0>*)<sym> = t287;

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
    *(uint8_t*)0x7fff001fed27 = t288;
    *(uint8_t*)0x7fff001fed26 = t289;
    *(uint8_t*)0x7fff001fed25 = t290;
    *(uint8_t*)0x7fff001fed24 = t291;
    *(uint8_t*)0x7fff001fed23 = t292;
    *(uint8_t*)0x7fff001fed22 = t293;
    *(uint8_t*)0x7fff001fed21 = t294;
    *(uint64_t*)0x7fff001fed20 = v3127;

    // 0x1414d15b5: add qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2805;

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
    *(uint8_t*)0x7fff001fed57 = t295;
    *(uint8_t*)0x7fff001fed56 = t296;
    *(uint8_t*)0x7fff001fed55 = t297;
    *(uint8_t*)0x7fff001fed54 = t298;
    *(uint8_t*)0x7fff001fed53 = t299;
    *(uint8_t*)0x7fff001fed52 = t300;
    *(uint8_t*)0x7fff001fed51 = t301;
    *(uint64_t*)0x7fff001fed50 = v3548;

    // 0x1414d1605: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t302;
    *(uint8_t*)0x7fff001feda6 = t303;
    *(uint8_t*)0x7fff001feda5 = t304;
    *(uint8_t*)0x7fff001feda4 = t305;
    *(uint8_t*)0x7fff001feda3 = t306;
    *(uint8_t*)0x7fff001feda2 = t307;
    *(uint8_t*)0x7fff001feda1 = t308;
    *(uint64_t*)0x7fff001feda0 = v3561;

    // 0x1414d1610: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t309;
    *(uint8_t*)0x7fff001fed86 = t310;
    *(uint8_t*)0x7fff001fed85 = t311;
    *(uint8_t*)0x7fff001fed84 = t312;
    *(uint8_t*)0x7fff001fed83 = t313;
    *(uint8_t*)0x7fff001fed82 = t314;
    *(uint8_t*)0x7fff001fed81 = t315;
    *(uint64_t*)0x7fff001fed80 = v3574;

    // 0x1414d161e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t316;
    *(uint8_t*)0x7fff001fedb6 = t317;
    *(uint8_t*)0x7fff001fedb5 = t318;
    *(uint8_t*)0x7fff001fedb4 = t319;
    *(uint8_t*)0x7fff001fedb3 = t320;
    *(uint8_t*)0x7fff001fedb2 = t321;
    *(uint8_t*)0x7fff001fedb1 = t322;
    *(uint64_t*)0x7fff001fedb0 = v3587;

    // 0x1414d1629: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t323;
    *(uint8_t*)0x7fff001fed3e = t324;
    *(uint8_t*)0x7fff001fed3d = t325;
    *(uint8_t*)0x7fff001fed3c = t326;
    *(uint8_t*)0x7fff001fed3b = t327;
    *(uint8_t*)0x7fff001fed3a = t328;
    *(uint8_t*)0x7fff001fed39 = t329;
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
    *(uint8_t*)0x7fff001fed5f = t330;
    *(uint8_t*)0x7fff001fed5e = t331;
    *(uint8_t*)0x7fff001fed5d = t332;
    *(uint8_t*)0x7fff001fed5c = t333;
    *(uint8_t*)0x7fff001fed5b = t334;
    *(uint8_t*)0x7fff001fed5a = t335;
    *(uint8_t*)0x7fff001fed59 = t336;
    *(uint64_t*)0x7fff001fed58 = v3626;

    // 0x1414d1653: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t337;
    *(uint8_t*)0x7fff001fed76 = t338;
    *(uint8_t*)0x7fff001fed75 = t339;
    *(uint8_t*)0x7fff001fed74 = t340;
    *(uint8_t*)0x7fff001fed73 = t341;
    *(uint8_t*)0x7fff001fed72 = t342;
    *(uint8_t*)0x7fff001fed71 = t343;
    *(uint64_t*)0x7fff001fed70 = v3639;

    // 0x1414d1661: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t344;
    *(uint8_t*)0x7fff001fedc6 = t345;
    *(uint8_t*)0x7fff001fedc5 = t346;
    *(uint8_t*)0x7fff001fedc4 = t347;
    *(uint8_t*)0x7fff001fedc3 = t348;
    *(uint8_t*)0x7fff001fedc2 = t349;
    *(uint8_t*)0x7fff001fedc1 = t350;
    *(uint64_t*)0x7fff001fedc0 = v3652;

    // 0x1414d166c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t351;
    *(uint8_t*)0x7fff001fed2e = t352;
    *(uint8_t*)0x7fff001fed2d = t353;
    *(uint8_t*)0x7fff001fed2c = t354;
    *(uint8_t*)0x7fff001fed2b = t355;
    *(uint8_t*)0x7fff001fed2a = t356;
    *(uint8_t*)0x7fff001fed29 = t357;
    *(uint64_t*)0x7fff001fed28 = v3665;

    // 0x1414d1681: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3680;

    // 0x1414d16aa: movzx eax, r11b
    *(bytes<0>*)<sym> = t358;
    *(bytes<0>*)<sym> = t359;

    // 0x1414d16c4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3777;

    // 0x1414d16df: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3fb135b45d97f397;

    // 0x1414d16e2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1414d16f2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3fb135b45d97f398;

    // 0x1414d1716: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3834;

    // 0x1414d178a: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t360;
    *(uint8_t*)0x7fff001fed66 = t361;
    *(uint8_t*)0x7fff001fed65 = t362;
    *(uint8_t*)0x7fff001fed64 = t363;
    *(uint8_t*)0x7fff001fed63 = t364;
    *(uint8_t*)0x7fff001fed62 = t365;
    *(uint8_t*)0x7fff001fed61 = t366;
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
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4986;

    // 0x1414d1e57: cmp r10, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x1414d1e94: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t368;
    *(uint8_t*)0x7fff001fedc6 = t369;
    *(uint8_t*)0x7fff001fedc5 = t370;
    *(uint8_t*)0x7fff001fedc4 = t371;
    *(uint8_t*)0x7fff001fedc3 = t372;
    *(uint8_t*)0x7fff001fedc2 = t373;
    *(uint8_t*)0x7fff001fedc1 = t374;
    *(uint64_t*)0x7fff001fedc0 = v6220;

    // 0x1414d1fd4: movzx ecx, sil
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x1414d2015: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x83;
    *(uint8_t*)0x7fff001fee0e = 0xdc;
    *(uint8_t*)0x7fff001fee0d = 0xd9;
    *(uint8_t*)0x7fff001fee0c = 0x46;
    *(uint8_t*)0x7fff001fee0b = 0xc8;
    *(uint8_t*)0x7fff001fee0a = 0x3f;
    *(uint8_t*)0x7fff001fee09 = 0x18;
    *(uint64_t*)0x7fff001fee08 = v6669;

    // 0x1414d2031: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6700;

    // 0x1414d20da: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6966;

    // 0x1414d211f: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6202;

    // 0x1414d2130: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6570;

    // 0x1414d214b: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6914;

    // 0x1414d2156: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t377;
    *(uint8_t*)0x7fff001fedae = t378;
    *(uint8_t*)0x7fff001fedad = t379;
    *(uint8_t*)0x7fff001fedac = t380;
    *(uint8_t*)0x7fff001fedab = t381;
    *(uint8_t*)0x7fff001fedaa = t382;
    *(uint8_t*)0x7fff001feda9 = t383;
    *(uint64_t*)0x7fff001feda8 = v7171;

    // 0x1414d21b0: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7268;

    // 0x1414d21ba: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7286;

    // 0x1414d21c8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v7308;

    // 0x1414d21d6: or eax, r8d
    *(bytes<0>*)<sym> = t384;

    // 0x1414d21d9: lea r12d, [r11 + r8]
    *(bytes<0>*)<sym> = t384;

    // 0x1414d21ea: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7354;

    // 0x1414d21f3: mov ecx, r8d
    *(bytes<0>*)<sym> = t384;

    // 0x1414d21f6: and ecx, edx
    *(bytes<0>*)<sym> = t385;

    // 0x1414d21f8: and esi, edx
    *(bytes<0>*)<sym> = t386;

    // 0x1414d220b: mov ebx, eax
    *(bytes<0>*)<sym> = t387;

    // 0x1414d220d: and ebx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x1414d220f: lea edi, [r14 + rax]
    *(bytes<0>*)<sym> = t387;

    // 0x1414d2213: or eax, r14d
    *(bytes<0>*)<sym> = t387;

    // 0x1414d2219: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d2221: cmp r12d, esi
    *(bytes<0>*)<sym> = t389;

    // 0x1414d222c: and esi, edx
    *(bytes<0>*)<sym> = t390;

    // 0x1414d2230: sub edi, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x1414d2232: and edx, edi
    *(bytes<0>*)<sym> = t392;

    // 0x1414d2258: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x76;
    *(uint8_t*)0x7fff001fedde = 0xe4;
    *(uint8_t*)0x7fff001feddd = 0x99;
    *(uint8_t*)0x7fff001feddc = 0x45;
    *(uint8_t*)0x7fff001feddb = 0x18;
    *(uint8_t*)0x7fff001fedda = 0xeb;
    *(uint8_t*)0x7fff001fedd9 = 0xc;
    *(uint64_t*)0x7fff001fedd8 = v7565;

    // 0x1414d225c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d2264: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d2275: cmp edx, esi
    *(bytes<0>*)<sym> = t393;

    // 0x1414d2282: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = 0x83;
    *(uint8_t*)0x7fff001fee46 = 0xdc;
    *(uint8_t*)0x7fff001fee45 = 0xd9;
    *(uint8_t*)0x7fff001fee44 = 0x46;
    *(uint8_t*)0x7fff001fee43 = 0xc8;
    *(uint8_t*)0x7fff001fee42 = 0x3f;
    *(uint8_t*)0x7fff001fee41 = 0x18;
    *(uint64_t*)0x7fff001fee40 = v7635;

    // 0x1414d2285: mov qword ptr [r15 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v6920;

    // 0x1414d2290: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
    *(uint64_t*)0x7fff001fee70 = v7659;

    // 0x1414d2298: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7672;

    // 0x1414d229f: add eax, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x1414d22a1: neg eax
    *(bytes<0>*)<sym> = t409;

    // 0x1414d22a3: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t410;

    // 0x1414d22c5: mov eax, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x1414d22cd: movzx eax, dil
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x1414d22e3: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7796;

    // 0x1414d2331: or ebx, r14d
    *(bytes<0>*)<sym> = t414;

    // 0x1414d2334: cmp rsi, r8
    *(bytes<0>*)<sym> = t415;

    // 0x1414d2337: adc r11d, r14d
    *(bytes<0>*)<sym> = t416;

    // 0x1414d233d: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7871;

    // 0x1414d2340: sbb r11d, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x1414d2373: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t418;
    *(uint8_t*)0x7fff001fef2e = t419;
    *(uint8_t*)0x7fff001fef2d = t420;
    *(uint8_t*)0x7fff001fef2c = t421;
    *(uint8_t*)0x7fff001fef2b = t422;
    *(uint8_t*)0x7fff001fef2a = t423;
    *(uint8_t*)0x7fff001fef29 = t424;
    *(uint64_t*)0x7fff001fef28 = v8013;

    // 0x1414d241f: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v8182;

    // 0x1414d244c: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t425;
    *(uint8_t*)0x7fff001fef46 = t426;
    *(uint8_t*)0x7fff001fef45 = t427;
    *(uint8_t*)0x7fff001fef44 = t428;
    *(uint8_t*)0x7fff001fef43 = t429;
    *(uint8_t*)0x7fff001fef42 = t430;
    *(uint8_t*)0x7fff001fef41 = t431;
    *(uint64_t*)0x7fff001fef40 = v8224;

    // 0x1414d2474: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
    *(uint64_t*)0x7fff001fef60 = v8266;

    // 0x1414d24ac: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
    *(uint64_t*)0x7fff001fefb0 = v8349;

    // 0x1414d24e2: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t446;
    *(uint8_t*)0x7fff001fefde = t447;
    *(uint8_t*)0x7fff001fefdd = t448;
    *(uint8_t*)0x7fff001fefdc = t449;
    *(uint8_t*)0x7fff001fefdb = t450;
    *(uint8_t*)0x7fff001fefda = t451;
    *(uint8_t*)0x7fff001fefd9 = t452;
    *(uint64_t*)0x7fff001fefd8 = v8404;

    // 0x140446b51: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x140446b56;

    // 0x140446b5e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x140446b62;

    // 0xb473ee7ac7c8d07b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xaf;
```
