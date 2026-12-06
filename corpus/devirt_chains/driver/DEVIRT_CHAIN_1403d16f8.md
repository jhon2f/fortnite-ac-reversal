# Devirtualized pseudocode — chain driver_1403d16f8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d16f8` |
| seed | `0x24eab6d3e59ced74` |
| insns_emulated | `3658` |
| expected_insns | `1079` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x68b8593b3d2b67b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1043 |
| raw mem_writes | 6163 |
| stmts after lifting | 2310 |
| constant-only writes before fold | 1262 |
| constant-only writes after fold  | 1262 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 667 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x598286230c4c21a0
   rcx = 0xed06cddff31ffb24
   rdx = 0x68b8593b3d2b5440
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x68b8593b3d2b67b6
```

## CSE common sub-expressions

```
    t1 = (v3037 * v2966)
    t2 = (v3039 - v2919)
    t3 = (v3124 ^ v3122)
    t4 = (v3126 * v3122)
    t5 = (v3137 >> 0x3c)
    t6 = (v3146 >> 0x20)
    t7 = (v3148 >> (zext<64>(extract<7:0>(v3139)) & 0x3f))
    t8 = (v3155 ^ v3133)
    t9 = (v3162 * v3122)
   t10 = (v3175 ^ v3173)
   t11 = (v3177 * v3173)
   t12 = (v3188 >> 0x3c)
   t13 = (v3197 >> 0x20)
   t14 = (v3199 >> (zext<64>(extract<7:0>(v3190)) & 0x3f))
   t15 = (v3206 ^ v3184)
   t16 = (v3213 * v3173)
   t17 = (v3220 ^ v3169)
   t18 = (v3231 ^ v3224)
   t19 = (v3242 ^ v3240)
   t20 = (v3255 * v3240)
   t21 = (v3266 >> 0x3c)
   t22 = (v3277 >> 0x20)
   t23 = (v3279 >> (zext<64>(extract<7:0>(v3268)) & 0x3f))
   t24 = (v3286 ^ v3262)
   t25 = (v3293 * v3240)
   t26 = (v3300 ^ v3169)
   t27 = (v3322 ^ v3304)
   t28 = (v3324 | v3233)
   t29 = concat(0x0, ((v3343 == 1) ? 0x1 : 0x0))
   t30 = (v3349 ^ v3347)
   t31 = (v3351 * v3347)
   t32 = (v3362 >> 0x3c)
   t33 = (v3371 >> 0x20)
   t34 = (v3373 >> (zext<64>(extract<7:0>(v3364)) & 0x3f))
   t35 = (v3380 ^ v3358)
   t36 = (v3387 * v3347)
   t37 = (v3394 ^ v3169)
   t38 = concat(0x0, ((v3413 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3419)
   t40 = (v3868 + v3943)
   t41 = (v3951 + v3959)
   t42 = (v3982 | v3420)
   t43 = (v4000 * v3961)
   t44 = (v3943 - v4007)
   t45 = (v4022 + v3959)
   t46 = (v3870 + v4030)
   t47 = (v4729 ^ v4727)
   t48 = (v4731 * v4727)
   t49 = (v4742 >> 0x3c)
   t50 = (v4751 >> 0x20)
   t51 = (v4753 >> (zext<64>(extract<7:0>(v4744)) & 0x3f))
   t52 = (v4760 ^ v4738)
   t53 = (v4767 * v4727)
   t54 = (v4774 ^ v3169)
   t55 = (v4785 + v4778)
   t56 = (v4787 * v3420)
   t57 = (v4857 - v4853)
   t58 = (v4867 + v4853)
   t59 = (v4846 - v4871)
   t60 = (v4887 + v4879)
   t61 = (v5105 - v4941)
   t62 = (v5309 - v4941)
   t63 = (v5327 + v5319)
   t64 = (v5549 - v5541)
   t65 = (v5769 - v4941)
   t66 = (v5803 + v5795)
   t67 = (v5541 + v3790)
   t68 = (v5852 - v2966)
   t69 = (v5862 * v5854)
   t70 = zext<?>(v5872)
   t71 = zext<?>(v5875)
   t72 = zext<?>(v5883)
   t73 = zext<?>(v5886)
   t74 = zext<?>(v5894)
   t75 = zext<?>(v5903)
   t76 = zext<?>(v5906)
   t77 = zext<?>(v5914)
   t78 = zext<?>(v5923)
   t79 = zext<?>(v5926)
   t80 = zext<?>(v5935)
   t81 = (v5943 >> 0x15)
   t82 = zext<?>(v5952)
   t83 = zext<?>(v5955)
   t84 = (v5963 >> 0x14)
   t85 = zext<?>(v5972)
   t86 = concat(0x0, (((~(v5989) & ~(v5993)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v6005)
   t88 = zext<?>(v6016)
   t89 = zext<?>(v6025)
   t90 = (v6026 << 0x15)
   t91 = (v5936 | v6036)
   t92 = zext<?>(v6052)
   t93 = (v6060 >> 0x2a)
   t94 = zext<?>(v6069)
   t95 = zext<?>(v6072)
   t96 = (v6080 >> 0x29)
   t97 = zext<?>(v6089)
   t98 = zext<?>(v6097)
   t99 = zext<?>(v6105)
  t100 = zext<?>(v6114)
  t101 = concat(0x0, ((v6135 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6139)
  t103 = zext<?>(v6142)
  t104 = concat(0x0, (((~(v6159) & ~(v6163)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6167)
  t106 = zext<?>(v6183)
  t107 = (v6209 & v6043)
  t108 = zext<?>(v6220)
  t109 = zext<?>(v6229)
  t110 = (v6230 << 0x2a)
  t111 = (v6211 | v6240)
  t112 = (v6254 >> 0x3f)
  t113 = (v5870 >> 0x3e)
  t114 = zext<?>(v6270)
  t115 = zext<?>(v6280)
  t116 = zext<?>(v6288)
  t117 = concat(0x1fff, (((~(v6298) & ~(v6302)) == 1) ? 0x1 : 0x0))
  t118 = concat(0x1fff, ((((~(v6298) & ~(v6302)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6270)))
  t119 = concat(extract<63:8>(v6289), (((~(v6315) & ~(v6319)) == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, (((v6135 == 1) ? 0x1 : 0x0) & (((~(v5989) & ~(v5993)) == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, ((((~(v6159) & ~(v6163)) == 1) ? 0x1 : 0x0) | (((v6135 == 1) ? 0x1 : 0x0) & (((~(v5989) & ~(v5993)) == 1) ? 0x1 : 0x0))))
  t122 = zext<?>(v6337)
  t123 = zext<?>(v6345)
  t124 = concat(extract<63:8>(v6346), ((v6359 == 1) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v6346), (((v6359 == 1) ? 0x1 : 0x0) & ((((~(v6159) & ~(v6163)) == 1) ? 0x1 : 0x0) | (((v6135 == 1) ? 0x1 : 0x0) & (((~(v5989) & ~(v5993)) == 1) ? 0x1 : 0x0)))))
  t126 = concat(extract<63:8>(v6346), ((((v6359 == 1) ? 0x1 : 0x0) & ((((~(v6159) & ~(v6163)) == 1) ? 0x1 : 0x0) | (((v6135 == 1) ? 0x1 : 0x0) & (((~(v5989) & ~(v5993)) == 1) ? 0x1 : 0x0)))) | (((~(v6315) & ~(v6319)) == 1) ? 0x1 : 0x0)))
  t127 = concat(extract<63:8>(v6346), (((((v6359 == 1) ? 0x1 : 0x0) & ((((~(v6159) & ~(v6163)) == 1) ? 0x1 : 0x0) | (((v6135 == 1) ? 0x1 : 0x0) & (((~(v5989) & ~(v5993)) == 1) ? 0x1 : 0x0)))) | (((~(v6315) & ~(v6319)) == 1) ? 0x1 : 0x0)) ^ ((((~(v6298) & ~(v6302)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6270))))
  t128 = zext<?>(v6385)
  t129 = (v6386 << 0x3f)
  t130 = ((extract<0:0>((v6247 >> 0x3f)) == 0) ? v6247 : (v6247 & (v6247 - 0x8000000000000000)))
  t131 = (v6398 + v5864)
  t132 = (v6396 - v6400)
  t133 = (v6402 + v6388)
  t134 = (v5864 + v6418)
  t135 = (v5854 - v6422)
  t136 = -(v6474)
  t137 = (v6482 - v6418)
  t138 = (v6642 - v6474)
  t139 = (v6657 - v6418)
  t140 = (v6474 + v6418)
  t141 = (v6731 - v6733)
  t142 = (0x4292b + (v7110 + v7112))
  t143 = concat(extract<63:8>(v6717), 0x0)
  t144 = (v7222 + v6733)
  t145 = (v7254 + v7246)
  t146 = (v7432 & v7430)
  t147 = (v7420 & v7430)
  t148 = (v7409 >> 0x29)
  t149 = zext<?>(v7464)
  t150 = zext<?>(v7480)
  t151 = zext<?>(v7504)
  t152 = (v7505 << 0x29)
  t153 = (v7551 - v7527)
  t154 = (v7577 + v7527)
  t155 = (v7604 * v7623)
  t156 = (v7295 - v7629)
  t157 = (v7647 * v7623)
  t158 = (v7670 + v7655)
  t159 = (v7766 * v7764)
  t160 = (v7797 * v7799)
  t161 = (v7824 - v7820)
  t162 = (v7629 + v7641)
  t163 = (v7871 + v7625)
  t164 = (v7889 - v7881)
  t165 = -(v7907)
  t166 = (v7533 - v7909)
  t167 = (v7995 + v7987)
  t168 = (v8095 - v8097)
  t169 = (v8107 + v8099)
  t170 = (v8123 * v8121)
  t171 = (v8121 + v8129)
  t172 = (v8157 + v8149)
  t173 = (v8181 + v8171)
  t174 = (v8203 + v8195)
  t175 = (v8125 + v2856)
  t176 = (v8217 + v8097)
  t177 = (v8273 + v8265)
  t178 = (v8275 + v7114)
  t179 = (v8431 * v8429)
  t180 = (v8437 >> 0x20)
  t181 = (v8446 >> 0x3c)
  t182 = (v8439 >> (zext<64>(extract<7:0>(v8448)) & 0x3f))
  t183 = (v8455 ^ v8433)
  t184 = (v8462 * v8429)
  t185 = (v8469 ^ v8427)
  t186 = concat(extract<63:8>(v8367), vip_ctx_208)
  t187 = (v8484 * v8473)
  t188 = (v8490 ^ v8427)
  t189 = (v8492 ^ v8486)
  t190 = (v8506 * v8473)
  t191 = (v8512 - v8508)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2050)
  t200 = extract<55:48>(v2050)
  t201 = extract<47:40>(v2050)
  t202 = extract<39:32>(v2050)
  t203 = extract<31:24>(v2050)
  t204 = extract<23:16>(v2050)
  t205 = extract<15:8>(v2050)
  t206 = extract<63:56>(v2054)
  t207 = extract<55:48>(v2054)
  t208 = extract<47:40>(v2054)
  t209 = extract<39:32>(v2054)
  t210 = extract<31:24>(v2054)
  t211 = extract<23:16>(v2054)
  t212 = extract<15:8>(v2054)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2051)
  t228 = extract<55:48>(v2051)
  t229 = extract<47:40>(v2051)
  t230 = extract<39:32>(v2051)
  t231 = extract<31:24>(v2051)
  t232 = extract<23:16>(v2051)
  t233 = extract<15:8>(v2051)
  t234 = extract<63:56>(v2053)
  t235 = extract<55:48>(v2053)
  t236 = extract<47:40>(v2053)
  t237 = extract<39:32>(v2053)
  t238 = extract<31:24>(v2053)
  t239 = extract<23:16>(v2053)
  t240 = extract<15:8>(v2053)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v2403)
  t256 = extract<55:48>(v2403)
  t257 = extract<47:40>(v2403)
  t258 = extract<39:32>(v2403)
  t259 = extract<31:24>(v2403)
  t260 = extract<23:16>(v2403)
  t261 = extract<15:8>(v2403)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v2966)
  t277 = extract<55:48>(v2966)
  t278 = extract<47:40>(v2966)
  t279 = extract<39:32>(v2966)
  t280 = extract<31:24>(v2966)
  t281 = extract<23:16>(v2966)
  t282 = extract<15:8>(v2966)
  t283 = extract<63:56>(v3120)
  t284 = extract<55:48>(v3120)
  t285 = extract<47:40>(v3120)
  t286 = extract<39:32>(v3120)
  t287 = extract<31:24>(v3120)
  t288 = extract<23:16>(v3120)
  t289 = extract<15:8>(v3120)
  t290 = extract<63:56>(v3169)
  t291 = extract<55:48>(v3169)
  t292 = extract<47:40>(v3169)
  t293 = extract<39:32>(v3169)
  t294 = extract<31:24>(v3169)
  t295 = extract<23:16>(v3169)
  t296 = extract<15:8>(v3169)
  t297 = (v3398 - v3405)
  t298 = (extract<31:0>(v3417) & extract<31:0>(v3345))
  t299 = extract<63:56>(v3420)
  t300 = extract<55:48>(v3420)
  t301 = extract<47:40>(v3420)
  t302 = extract<39:32>(v3420)
  t303 = extract<31:24>(v3419)
  t304 = extract<23:16>(v3419)
  t305 = extract<15:8>(v3419)
  t306 = extract<63:56>(v3803)
  t307 = extract<55:48>(v3803)
  t308 = extract<47:40>(v3803)
  t309 = extract<39:32>(v3803)
  t310 = extract<31:24>(v3803)
  t311 = extract<23:16>(v3803)
  t312 = extract<15:8>(v3803)
  t313 = extract<63:56>(v3816)
  t314 = extract<55:48>(v3816)
  t315 = extract<47:40>(v3816)
  t316 = extract<39:32>(v3816)
  t317 = extract<31:24>(v3816)
  t318 = extract<23:16>(v3816)
  t319 = extract<15:8>(v3816)
  t320 = extract<63:56>(v3829)
  t321 = extract<55:48>(v3829)
  t322 = extract<47:40>(v3829)
  t323 = extract<39:32>(v3829)
  t324 = extract<31:24>(v3829)
  t325 = extract<23:16>(v3829)
  t326 = extract<15:8>(v3829)
  t327 = extract<63:56>(v3842)
  t328 = extract<55:48>(v3842)
  t329 = extract<47:40>(v3842)
  t330 = extract<39:32>(v3842)
  t331 = extract<31:24>(v3842)
  t332 = extract<23:16>(v3842)
  t333 = extract<15:8>(v3842)
  t334 = extract<63:56>(v3855)
  t335 = extract<55:48>(v3855)
  t336 = extract<47:40>(v3855)
  t337 = extract<39:32>(v3855)
  t338 = extract<31:24>(v3855)
  t339 = extract<23:16>(v3855)
  t340 = extract<15:8>(v3855)
  t341 = extract<63:56>(v3961)
  t342 = extract<55:48>(v3961)
  t343 = extract<47:40>(v3961)
  t344 = extract<39:32>(v3961)
  t345 = extract<31:24>(v3961)
  t346 = extract<23:16>(v3961)
  t347 = extract<15:8>(v3961)
  t348 = extract<63:56>(v4007)
  t349 = extract<55:48>(v4007)
  t350 = extract<47:40>(v4007)
  t351 = extract<39:32>(v4007)
  t352 = extract<31:24>(v4007)
  t353 = extract<23:16>(v4007)
  t354 = extract<15:8>(v4007)
  t355 = extract<63:56>(v4030)
  t356 = extract<55:48>(v4030)
  t357 = extract<47:40>(v4030)
  t358 = extract<39:32>(v4030)
  t359 = extract<31:24>(v4030)
  t360 = extract<23:16>(v4030)
  t361 = extract<15:8>(v4030)
  t362 = extract<63:56>(v4141)
  t363 = extract<55:48>(v4141)
  t364 = extract<47:40>(v4141)
  t365 = extract<39:32>(v4141)
  t366 = extract<31:24>(v4141)
  t367 = extract<23:16>(v4141)
  t368 = extract<15:8>(v4141)
  t369 = extract<63:56>(v5833)
  t370 = extract<55:48>(v5833)
  t371 = extract<47:40>(v5833)
  t372 = extract<39:32>(v5833)
  t373 = extract<31:24>(v5833)
  t374 = extract<23:16>(v5833)
  t375 = extract<15:8>(v5833)
  t376 = extract<31:0>(v5870)
  t377 = (v5872 & 0x1fffff)
  t378 = (v5883 & 0xd9c9d)
  t379 = (v5886 + v5886)
  t380 = extract<31:0>((0x1d9c9d + v5870))
  t381 = (v5903 & 0x1fffff)
  t382 = -(v5894)
  t383 = extract<31:0>((v5870 + v5915))
  t384 = (v5923 + 0x1d9c9d)
  t385 = (v5926 & 0x1fffff)
  t386 = extract<31:0>(v5945)
  t387 = (v5952 & 0x1fffff)
  t388 = (extract<31:0>(v5965) & 0x1cdad1)
  t389 = (v5935 - v5906)
  t390 = (v5906 - v5875)
  t391 = ((extract<31:0>(v5945) + 0xe6d68) + zext<?>(v5999))
  t392 = (v6005 - v5972)
  t393 = (v6016 - extract<31:0>(v5995))
  t394 = (v6025 & 0x1fffff)
  t395 = extract<31:0>(v6062)
  t396 = (v6069 & 0x1fffff)
  t397 = (extract<31:0>(v6082) & 0x1f95b2)
  t398 = (v6005 & 0x1fffff)
  t399 = (v5972 + extract<31:0>(v5995))
  t400 = -(v6105)
  t401 = (v6114 & 0x1fffff)
  t402 = extract<31:0>(v6137)
  t403 = (v6139 & extract<31:0>(v5995))
  t404 = (v6052 - v6097)
  t405 = (v6142 | extract<31:0>(v6165))
  t406 = (v6097 - v5955)
  t407 = ((extract<31:0>(v6062) + 0x1fcad9) + zext<?>(v6177))
  t408 = (v6183 - v6089)
  t409 = (v6220 - v6167)
  t410 = (extract<31:0>(v6263) ^ extract<31:0>(v6256))
  t411 = (v6229 & 0x1fffff)
  t412 = (v6183 & 0x1fffff)
  t413 = (v6072 - v6288)
  t414 = (v6280 - v6288)
  t415 = (v6167 | v6089)
  t416 = -(v6337)
  t417 = (v6345 & 0x1fffff)
  t418 = (((((v6359 == 1) ? 0x1 : 0x0) & ((((~(v6159) & ~(v6163)) == 1) ? 0x1 : 0x0) | (((v6135 == 1) ? 0x1 : 0x0) & (((~(v5989) & ~(v5993)) == 1) ? 0x1 : 0x0)))) | (((~(v6315) & ~(v6319)) == 1) ? 0x1 : 0x0)) ^ ((((~(v6298) & ~(v6302)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6270)))
  t419 = zext<?>(v6384)
  t420 = extract<63:56>(v7114)
  t421 = extract<55:48>(v7114)
  t422 = extract<47:40>(v7114)
  t423 = extract<39:32>(v7114)
  t424 = extract<31:24>(v7114)
  t425 = extract<23:16>(v7114)
  t426 = extract<15:8>(v7114)
  t427 = extract<63:56>(v6717)
  t428 = extract<55:48>(v6717)
  t429 = extract<47:40>(v6717)
  t430 = extract<39:32>(v6717)
  t431 = extract<31:24>(v6717)
  t432 = extract<23:16>(v6717)
  t433 = extract<15:8>(v6717)
  t434 = extract<63:56>(v7270)
  t435 = extract<55:48>(v7270)
  t436 = extract<47:40>(v7270)
  t437 = extract<39:32>(v7270)
  t438 = extract<31:24>(v7270)
  t439 = extract<23:16>(v7270)
  t440 = extract<15:8>(v7270)
  t441 = extract<31:0>(v7455)
  t442 = (v7441 - v7434)
  t443 = (extract<31:0>(v7455) + zext<?>(v7474))
  t444 = (v7480 - (v7464 + zext<?>(v7498)))
  t445 = extract<63:56>(v7581)
  t446 = extract<55:48>(v7581)
  t447 = extract<47:40>(v7581)
  t448 = extract<39:32>(v7581)
  t449 = extract<31:24>(v7581)
  t450 = extract<23:16>(v7581)
  t451 = extract<15:8>(v7581)
  t452 = extract<63:56>(v7604)
  t453 = extract<55:48>(v7604)
  t454 = extract<47:40>(v7604)
  t455 = extract<39:32>(v7604)
  t456 = extract<31:24>(v7604)
  t457 = extract<23:16>(v7604)
  t458 = extract<15:8>(v7604)
  t459 = extract<63:56>(v7655)
  t460 = extract<55:48>(v7655)
  t461 = extract<47:40>(v7655)
  t462 = extract<39:32>(v7655)
  t463 = extract<31:24>(v7655)
  t464 = extract<23:16>(v7655)
  t465 = extract<15:8>(v7655)
  t466 = extract<63:56>(v7680)
  t467 = extract<55:48>(v7680)
  t468 = extract<47:40>(v7680)
  t469 = extract<39:32>(v7680)
  t470 = extract<31:24>(v7680)
  t471 = extract<23:16>(v7680)
  t472 = extract<15:8>(v7680)
  t473 = extract<63:56>(v7776)
  t474 = extract<55:48>(v7776)
  t475 = extract<47:40>(v7776)
  t476 = extract<39:32>(v7776)
  t477 = extract<31:24>(v7776)
  t478 = extract<23:16>(v7776)
  t479 = extract<15:8>(v7776)
  t480 = extract<63:56>(v7852)
  t481 = extract<55:48>(v7852)
  t482 = extract<47:40>(v7852)
  t483 = extract<39:32>(v7852)
  t484 = extract<31:24>(v7852)
  t485 = extract<23:16>(v7852)
  t486 = extract<15:8>(v7852)
  t487 = extract<63:56>(v8009)
  t488 = extract<55:48>(v8009)
  t489 = extract<47:40>(v8009)
  t490 = extract<39:32>(v8009)
  t491 = extract<31:24>(v8009)
  t492 = extract<23:16>(v8009)
  t493 = extract<15:8>(v8009)
  t494 = extract<63:56>(v8337)
  t495 = extract<55:48>(v8337)
  t496 = extract<47:40>(v8337)
  t497 = extract<39:32>(v8337)
  t498 = extract<31:24>(v8337)
  t499 = extract<23:16>(v8337)
  t500 = extract<15:8>(v8337)
  t501 = extract<63:56>(v8367)
  t502 = extract<55:48>(v8367)
  t503 = extract<47:40>(v8367)
  t504 = extract<39:32>(v8367)
  t505 = extract<31:24>(v8367)
  t506 = extract<23:16>(v8367)
  t507 = extract<15:8>(v8367)
  t508 = extract<7:0>(v8508)
  t509 = (0x2 * extract<7:0>(v8508))
  t510 = (0x3 * extract<7:0>(v8508))
  t511 = (0x4 * extract<7:0>(v8508))
  t512 = (0x5 * extract<7:0>(v8508))
  t513 = (0x6 * extract<7:0>(v8508))
  t514 = (0x7 * extract<7:0>(v8508))
  t515 = (0x8 * extract<7:0>(v8508))
  t516 = (0x9 * extract<7:0>(v8508))
  t517 = (0xa * extract<7:0>(v8508))
  t518 = (0xb * extract<7:0>(v8508))
  t519 = (0xc * extract<7:0>(v8508))
  t520 = (0xd * extract<7:0>(v8508))
  t521 = (0xe * extract<7:0>(v8508))
  t522 = (0xf * extract<7:0>(v8508))
  t523 = (0x10 * extract<7:0>(v8508))
  t524 = (0x11 * extract<7:0>(v8508))
  t525 = (0x12 * extract<7:0>(v8508))
  t526 = (0x13 * extract<7:0>(v8508))
  t527 = (0x14 * extract<7:0>(v8508))
  t528 = (0x15 * extract<7:0>(v8508))
  t529 = (0x16 * extract<7:0>(v8508))
  t530 = (0x17 * extract<7:0>(v8508))
  t531 = (0x18 * extract<7:0>(v8508))
  t532 = (0x19 * extract<7:0>(v8508))
  t533 = (0x1a * extract<7:0>(v8508))
  t534 = (0x1b * extract<7:0>(v8508))
  t535 = (0x1c * extract<7:0>(v8508))
  t536 = (0x1d * extract<7:0>(v8508))
  t537 = (0x1e * extract<7:0>(v8508))
  t538 = (0x1f * extract<7:0>(v8508))
  t539 = (0x20 * extract<7:0>(v8508))
  t540 = (0x21 * extract<7:0>(v8508))
  t541 = (0x22 * extract<7:0>(v8508))
  t542 = (0x23 * extract<7:0>(v8508))
  t543 = (0x24 * extract<7:0>(v8508))
  t544 = (0x25 * extract<7:0>(v8508))
  t545 = (0x26 * extract<7:0>(v8508))
  t546 = (0x27 * extract<7:0>(v8508))
  t547 = (0x28 * extract<7:0>(v8508))
  t548 = (0x29 * extract<7:0>(v8508))
  t549 = (0x2a * extract<7:0>(v8508))
  t550 = (0x2b * extract<7:0>(v8508))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14185ac40: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14157777d: mov rbp, rsp
    rbp = v2770;

    // 0x141577787: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14157778f: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1415777c9: mov r8, rsi
    r8 = v2841;

    // 0x1415777d0: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1415777f4: mov r10, rdx
    r10 = v2822;

    // 0x141577802: mov rdx, rsi
    rdx = v2856;

    // 0x141577808: mov rsi, rax
    rsi = v2905;

    // 0x14157780b: mov rbx, rax
    rbx = v2905;

    // 0x14157780e: mov rax, rdi
    rax = v2792;

    // 0x14157782b: imul rdi, rcx
    rdi = v2952;

    // 0x14157782f: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14157784f: mov rdi, r11
    rdi = v2794;

    // 0x141577873: imul rdx, rsi
    rdx = t1;

    // 0x141577877: sub rdx, rbx
    rdx = t2;

    // 0x141577885: sub rdx, r11
    rdx = v3043;

    // 0x14157789b: mov r14, rdi
    r14 = v3008;

    // 0x1415778a5: mov rdi, rax
    rdi = v3116;

    // 0x1415778a8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1415778b7: mov rbx, rax
    rbx = v3120;

    // 0x1415778ba: xor rbx, r10
    rbx = t3;

    // 0x1415778bd: imul rbx, r10
    rbx = t4;

    // 0x1415778c1: mov rcx, rbx
    rcx = v3133;

    // 0x1415778c4: shr rcx, 0x3c
    rcx = t5;

    // 0x1415778c8: mov rsi, rbx
    rsi = v3133;

    // 0x1415778cb: shr rsi, 0x20
    rsi = t6;

    // 0x1415778cf: shr rsi, cl
    rsi = t7;

    // 0x1415778d2: xor rsi, rbx
    rsi = t8;

    // 0x1415778d5: imul rsi, r10
    rsi = t9;

    // 0x1415778e3: mov rbx, rax
    rbx = v3120;

    // 0x1415778e6: xor rbx, r10
    rbx = t10;

    // 0x1415778e9: imul rbx, r10
    rbx = t11;

    // 0x1415778ed: mov rcx, rbx
    rcx = v3184;

    // 0x1415778f0: shr rcx, 0x3c
    rcx = t12;

    // 0x1415778f4: mov r15, rbx
    r15 = v3184;

    // 0x1415778f7: shr r15, 0x20
    r15 = t13;

    // 0x1415778fb: shr r15, cl
    r15 = t14;

    // 0x1415778fe: xor r15, rbx
    r15 = t15;

    // 0x141577901: imul r15, r10
    r15 = t16;

    // 0x141577905: xor r15, rsi
    r15 = t17;

    // 0x141577912: xor r10, r15
    r10 = t18;

    // 0x14157791f: mov r15, rax
    r15 = v3120;

    // 0x141577926: xor r15, rbx
    r15 = t19;

    // 0x141577929: imul r15, rbx
    r15 = t20;

    // 0x14157792d: mov rcx, r15
    rcx = v3262;

    // 0x141577930: shr rcx, 0x3c
    rcx = t21;

    // 0x141577934: mov r8, r12
    r8 = v2673;

    // 0x141577937: mov r12, r15
    r12 = v3262;

    // 0x14157793a: shr r12, 0x20
    r12 = t22;

    // 0x14157793e: shr r12, cl
    r12 = t23;

    // 0x141577941: xor r12, r15
    r12 = t24;

    // 0x141577944: imul r12, rbx
    r12 = t25;

    // 0x141577948: xor r12, rsi
    r12 = t26;

    // 0x141577959: xor rcx, r12
    rcx = t27;

    // 0x14157795e: or rcx, r10
    rcx = t28;

    // 0x141577961: sete bl
    rbx = t29;

    // 0x14157796e: mov r15, rax
    r15 = v3120;

    // 0x141577971: xor r15, r10
    r15 = t30;

    // 0x141577974: imul r15, r10
    r15 = t31;

    // 0x141577978: mov rcx, r15
    rcx = v3358;

    // 0x14157797b: shr rcx, 0x3c
    rcx = t32;

    // 0x14157797f: mov r12, r15
    r12 = v3358;

    // 0x141577982: shr r12, 0x20
    r12 = t33;

    // 0x141577986: shr r12, cl
    r12 = t34;

    // 0x141577989: xor r12, r15
    r12 = t35;

    // 0x14157798c: imul r12, r10
    r12 = t36;

    // 0x141577990: xor r12, rsi
    r12 = t37;

    // 0x1415779a5: sete al
    rax = t38;

    // 0x1415779a8: and eax, ebx
    rax = t39;

    // 0x1415779ae: mov rax, qword ptr [r8 + 0xf0]
    rax = v2406;

    // 0x1415779bf: mov r10, rax
    r10 = v3438;

    // 0x1415779c2: xor r10, r15
    r10 = v3440;

    // 0x1415779c9: mov rcx, r10
    rcx = v3451;

    // 0x1415779d0: mov rbx, r10
    rbx = v3451;

    // 0x1415779e7: mov r13, rax
    r13 = v3438;

    // 0x1415779ea: xor r13, r12
    r13 = v3487;

    // 0x1415779f1: mov rcx, r13
    rcx = v3498;

    // 0x1415779f8: mov r10, r13
    r10 = v3498;

    // 0x141577a1a: mov r12, rax
    r12 = v3438;

    // 0x141577a24: xor r12, r15
    r12 = v3549;

    // 0x141577a2b: mov rcx, r12
    rcx = v3571;

    // 0x141577a32: mov r13, r12
    r13 = v3571;

    // 0x141577a7b: xor rax, r15
    rax = v3674;

    // 0x141577a82: mov rcx, rax
    rcx = v3683;

    // 0x141577a89: mov r13, rax
    r13 = v3683;

    // 0x141577ad7: mov rbx, qword ptr [r8]
    rbx = v2710;

    // 0x141577ae1: mov rbx, qword ptr [r8 + 0x50]
    rbx = v2054;

    // 0x141577aec: mov rbx, qword ptr [r8 + 0x88]
    rbx = v2058;

    // 0x141577afa: mov rbx, qword ptr [r8 + 0xe8]
    rbx = v2051;

    // 0x141577b08: mov rbx, qword ptr [r8 + 0x120]
    rbx = v2057;

    // 0x141577b16: mov rbx, qword ptr [r8 + 0x170]
    rbx = v2049;

    // 0x141577b21: mov r15, qword ptr [r8 + 0x30]
    r15 = v2050;

    // 0x141577b25: mov r13, qword ptr [r8 + 0x100]
    r13 = v2055;

    // 0x141577b36: add r12, qword ptr [rbx + r9]
    r12 = v3786;

    // 0x141577b48: lea r8, [r11 + rsi]
    r8 = v3893;

    // 0x141577b5f: mov r12, qword ptr [rbp - 0x10]
    r12 = v3008;

    // 0x141577b6d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3051;

    // 0x141577b71: mov r11, rsi
    r11 = v3939;

    // 0x141577b77: add r15, r11
    r15 = t40;

    // 0x141577b84: add r15, rcx
    r15 = t41;

    // 0x141577b8b: mov r9, rax
    r9 = v3899;

    // 0x141577b8e: or r9, r14
    r9 = v3647;

    // 0x141577b98: or r9, qword ptr [rbp - 0x30]
    r9 = t42;

    // 0x141577b9c: imul r9, r15
    r9 = t43;

    // 0x141577ba7: sub r11, r9
    r11 = t44;

    // 0x141577baa: add r11, rcx
    r11 = t45;

    // 0x141577bd2: mov rax, rsi
    rax = v3939;

    // 0x141577bd8: mov r12, qword ptr [rbp - 0x90]
    r12 = v2856;

    // 0x141577bf2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2923;

    // 0x141577bf9: mov r15, qword ptr [rbp - 0x60]
    r15 = v3118;

    // 0x141577bfd: imul rsi, r15
    rsi = v4109;

    // 0x141577c11: add r13, r11
    r13 = t46;

    // 0x141577c1b: mov r13, qword ptr [rbp - 0x38]
    r13 = v2841;

    // 0x141577c33: mov r14, rdi
    r14 = v4049;

    // 0x141577c5e: or r9, rbx
    r9 = v4179;

    // 0x141577c64: mov rax, rdi
    rax = v4049;

    // 0x141577c89: mov rax, qword ptr [rbp - 0x50]
    rax = v2921;

    // 0x141577c93: sub rdx, r8
    rdx = v4324;

    // 0x141577c9d: add rdx, r11
    rdx = v4340;

    // 0x141577ca3: mov r9, rax
    r9 = v4314;

    // 0x141577ca9: add rcx, r8
    rcx = v4373;

    // 0x141577cac: mov r8, qword ptr [rbp - 0x20]
    r8 = v2822;

    // 0x141577cb4: add rcx, rdx
    rcx = v4381;

    // 0x141577ccf: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3008;

    // 0x141577cf3: imul r14, r15
    r14 = v4437;

    // 0x141577d2b: sub rax, rcx
    rax = v4497;

    // 0x141577d3e: add r14, rcx
    r14 = v4523;

    // 0x141577d45: add r14, rdx
    r14 = v4531;

    // 0x141577d79: imul rax, r15
    rax = v4590;

    // 0x141577dae: mov r14, rdi
    r14 = v4409;

    // 0x141577db4: sub rcx, rdx
    rcx = v4652;

    // 0x141577dc7: add rax, rdx
    rax = v4678;

    // 0x141577ddb: add rcx, rdi
    rcx = v4696;

    // 0x141577def: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3120;

    // 0x141577df3: xor rdx, rax
    rdx = t47;

    // 0x141577df6: imul rdx, rax
    rdx = t48;

    // 0x141577dfa: mov rcx, rdx
    rcx = v4738;

    // 0x141577dfd: shr rcx, 0x3c
    rcx = t49;

    // 0x141577e01: mov rdi, rdx
    rdi = v4738;

    // 0x141577e04: shr rdi, 0x20
    rdi = t50;

    // 0x141577e08: shr rdi, cl
    rdi = t51;

    // 0x141577e0b: xor rdi, rdx
    rdi = t52;

    // 0x141577e0e: imul rdi, rax
    rdi = t53;

    // 0x141577e12: xor rdi, qword ptr [rbp - 0x48]
    rdi = t54;

    // 0x141577e20: add rax, rdi
    rax = t55;

    // 0x141577e2d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3438;

    // 0x141577e34: xor rsi, rdx
    rsi = v4795;

    // 0x141577e3b: mov rcx, rsi
    rcx = v4806;

    // 0x141577e42: mov r8, rsi
    r8 = v4806;

    // 0x141577e56: imul rax, qword ptr [rbp - 0x30]
    rax = t56;

    // 0x141577e65: sub rdx, rax
    rdx = t57;

    // 0x141577e68: imul rdx, qword ptr [rbp - 0x68]
    rdx = v4859;

    // 0x141577e6d: add rdx, rax
    rdx = t58;

    // 0x141577e70: sub r8, rdx
    r8 = t59;

    // 0x141577e7d: add r15, r8
    r15 = t60;

    // 0x141577e8f: mov r8, r11
    r8 = v4405;

    // 0x141577e92: xor r8, rsi
    r8 = v4901;

    // 0x141577e99: mov rcx, r8
    rcx = v4912;

    // 0x141577ea0: mov rax, r8
    rax = v4912;

    // 0x141577eaa: add r15, rdx
    r15 = v4871;

    // 0x141577ebe: mov rsi, r11
    rsi = v4405;

    // 0x141577ec1: xor rsi, rdx
    rsi = v4960;

    // 0x141577ec8: mov rcx, rsi
    rcx = v4971;

    // 0x141577ecf: mov r8, rsi
    r8 = v4971;

    // 0x141577efa: mov r8, r11
    r8 = v4405;

    // 0x141577efd: xor r8, rsi
    r8 = v5027;

    // 0x141577f04: mov rcx, r8
    rcx = v5038;

    // 0x141577f0b: mov r9, r8
    r9 = v5038;

    // 0x141577f2c: mov r8, r13
    r8 = v4160;

    // 0x141577f3f: sub r10, r15
    r10 = t61;

    // 0x141577f60: mov r8, r11
    r8 = v4405;

    // 0x141577f63: xor r8, rsi
    r8 = v5148;

    // 0x141577f6a: mov rcx, r8
    rcx = v5159;

    // 0x141577f71: mov r9, r8
    r9 = v5159;

    // 0x141577fb0: mov rsi, r11
    rsi = v4405;

    // 0x141577fb3: xor rsi, rdx
    rsi = v5240;

    // 0x141577fba: mov rcx, rsi
    rcx = v5251;

    // 0x141577fc1: mov r8, rsi
    r8 = v5251;

    // 0x141577fd9: mov rax, r8
    rax = v5291;

    // 0x141577fdc: sub rax, r15
    rax = t62;

    // 0x141577fdf: sub rax, r10
    rax = v5311;

    // 0x141577fec: add rdi, rax
    rdi = t63;

    // 0x141577ff9: mov rsi, r11
    rsi = v4405;

    // 0x141577ffc: mov r9, r11
    r9 = v4405;

    // 0x141577fff: xor r9, r8
    r9 = v5337;

    // 0x141578006: mov rcx, r9
    rcx = v5350;

    // 0x14157800d: mov rdx, r9
    rdx = v5350;

    // 0x141578021: mov rbx, rsi
    rbx = v5339;

    // 0x141578024: xor rbx, r11
    rbx = v5379;

    // 0x14157802b: mov rcx, rbx
    rcx = v5390;

    // 0x141578032: mov rax, rbx
    rax = v5390;

    // 0x141578064: mov r9, rsi
    r9 = v5339;

    // 0x141578067: xor r9, rdx
    r9 = v5457;

    // 0x14157806e: mov rcx, r9
    rcx = v5468;

    // 0x141578075: mov r11, r9
    r11 = v5468;

    // 0x14157807c: shr r11, cl
    r11 = v5483;

    // 0x14157809d: mov r9, qword ptr [rbp - 0x20]
    r9 = v2822;

    // 0x1415780a8: add r12, r15
    r12 = v4941;

    // 0x1415780b5: sub rdx, r12
    rdx = t64;

    // 0x1415780d7: mov r9, rsi
    r9 = v5339;

    // 0x1415780de: xor r9, r8
    r9 = v5592;

    // 0x1415780e5: mov rcx, r9
    rcx = v5614;

    // 0x1415780ec: mov r11, r9
    r11 = v5614;

    // 0x141578114: mov r11, r8
    r11 = v5678;

    // 0x141578121: xor rsi, r8
    rsi = v5682;

    // 0x141578128: mov rcx, rsi
    rcx = v5691;

    // 0x14157812f: mov r14, rsi
    r14 = v5691;

    // 0x141578154: mov rax, r14
    rax = v5751;

    // 0x141578157: sub rax, r15
    rax = t65;

    // 0x14157815a: sub rax, r10
    rax = v5771;

    // 0x14157815d: sub rax, rdi
    rax = v5779;

    // 0x141578160: sub rax, rdx
    rax = v5787;

    // 0x14157816d: add rcx, rax
    rcx = t66;

    // 0x141578170: add r12, qword ptr [rbp - 0x98]
    r12 = t67;

    // 0x141578177: add r12, rdx
    r12 = v5813;

    // 0x14157817e: add r12, rcx
    r12 = v5821;

    // 0x141578188: mov r12, qword ptr [rbp - 0x18]
    r12 = v3120;

    // 0x14157818c: sub r12, qword ptr [rbp - 0x78]
    r12 = t68;

    // 0x141578190: mov r13, qword ptr [rbp - 0x30]
    r13 = v3420;

    // 0x141578194: imul r13, r12
    r13 = t69;

    // 0x14157819d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3816;

    // 0x1415781a4: mov ecx, r10d
    rcx = t70;

    // 0x1415781a7: and ecx, edi
    rcx = t71;

    // 0x1415781a9: mov eax, r10d
    rax = t72;

    // 0x1415781ac: and eax, 0xd9c9d
    rax = t73;

    // 0x1415781b1: add eax, eax
    rax = t74;

    // 0x1415781b3: lea esi, [r10 + 0x1d9c9d]
    rsi = t75;

    // 0x1415781ba: and esi, edi
    rsi = t76;

    // 0x1415781bc: neg eax
    rax = t77;

    // 0x1415781be: lea r8d, [r10 + rax]
    r8 = t78;

    // 0x1415781c2: add r8d, 0x1d9c9d
    r8 = t79;

    // 0x1415781c9: and r8d, edi
    r8 = t80;

    // 0x1415781cc: mov rdx, r10
    rdx = v5870;

    // 0x1415781cf: shr rdx, 0x15
    rdx = t81;

    // 0x1415781d3: mov r14d, edx
    r14 = t82;

    // 0x1415781d6: and r14d, edi
    r14 = t83;

    // 0x1415781d9: mov rax, r10
    rax = v5870;

    // 0x1415781dc: shr rax, 0x14
    rax = t84;

    // 0x1415781e0: and eax, 0x1cdad1
    rax = t85;

    // 0x1415781eb: seta r11b
    r11 = t86;

    // 0x1415781f1: adc edx, 0xe6d68
    rdx = t87;

    // 0x1415781f7: mov ecx, edx
    rcx = t87;

    // 0x1415781f9: sub ecx, eax
    rcx = t88;

    // 0x1415781fb: sub ecx, r11d
    rcx = t89;

    // 0x1415781fe: mov edi, ecx
    rdi = t89;

    // 0x141578200: shl rcx, 0x15
    rcx = t90;

    // 0x141578204: or r8, rcx
    r8 = t91;

    // 0x14157820c: and edi, ecx
    rdi = t92;

    // 0x14157820e: mov rbx, r10
    rbx = v5870;

    // 0x141578211: shr rbx, 0x2a
    rbx = t93;

    // 0x141578215: mov r15d, ebx
    r15 = t94;

    // 0x141578218: and r15d, ecx
    r15 = t95;

    // 0x14157821b: mov r9, r10
    r9 = v5870;

    // 0x14157821e: shr r9, 0x29
    r9 = t96;

    // 0x141578222: and r9d, 0x1f95b2
    r9 = t97;

    // 0x141578229: and edx, ecx
    rdx = t98;

    // 0x14157822b: add eax, r11d
    rax = t99;

    // 0x14157822e: neg eax
    rax = t100;

    // 0x141578237: sete cl
    rcx = t101;

    // 0x14157823a: mov eax, ecx
    rax = t102;

    // 0x14157823c: and eax, r11d
    rax = t103;

    // 0x141578243: seta sil
    rsi = t104;

    // 0x141578247: or eax, esi
    rax = t105;

    // 0x14157824c: adc ebx, 0x1fcad9
    rbx = t106;

    // 0x14157825c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4543;

    // 0x141578263: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4708;

    // 0x141578278: and rdx, r8
    rdx = t107;

    // 0x14157827b: mov edi, ebx
    rdi = t106;

    // 0x14157827d: sub edi, r9d
    rdi = t108;

    // 0x141578280: sub edi, eax
    rdi = t109;

    // 0x141578282: mov r8d, edi
    r8 = t109;

    // 0x141578285: shl rdi, 0x2a
    rdi = t110;

    // 0x141578289: or rdx, rdi
    rdx = t111;

    // 0x14157828c: mov rdi, r10
    rdi = v5870;

    // 0x14157828f: shr rdi, 0x3f
    rdi = t112;

    // 0x141578293: shr r10, 0x3e
    r10 = t113;

    // 0x141578297: xor r10d, edi
    r10 = t114;

    // 0x14157829f: and r8d, edi
    r8 = t115;

    // 0x1415782a2: and ebx, edi
    rbx = t116;

    // 0x1415782a7: seta dil
    rdi = t117;

    // 0x1415782ab: xor dil, r10b
    rdi = t118;

    // 0x1415782b1: seta bl
    rbx = t119;

    // 0x1415782b4: and cl, r11b
    rcx = t120;

    // 0x1415782b7: or sil, cl
    rsi = t121;

    // 0x1415782ba: or eax, r9d
    rax = t122;

    // 0x1415782bd: neg eax
    rax = t123;

    // 0x1415782c4: sete al
    rax = t124;

    // 0x1415782c7: and al, sil
    rax = t125;

    // 0x1415782ca: or al, bl
    rax = t126;

    // 0x1415782cc: xor al, dil
    rax = t127;

    // 0x1415782cf: movzx eax, al
    rax = t128;

    // 0x1415782d2: shl rax, 0x3f
    rax = t129;

    // 0x1415782d6: btr rdx, 0x3f
    rdx = t130;

    // 0x1415782db: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2966;

    // 0x1415782df: lea rdi, [rcx + r13]
    rdi = t131;

    // 0x1415782e3: sub rdx, rdi
    rdx = t132;

    // 0x1415782e6: add rdx, rax
    rdx = t133;

    // 0x1415782e9: imul rdx, qword ptr [rbp - 0x68]
    rdx = v6410;

    // 0x1415782ee: add r13, rdx
    r13 = t134;

    // 0x1415782f1: sub r12, r13
    r12 = t135;

    // 0x1415782f4: mov rax, qword ptr [rbp - 0x10]
    rax = v3008;

    // 0x141578300: mov r8, qword ptr [rbp - 0x88]
    r8 = v4049;

    // 0x141578307: mov rsi, r8
    rsi = v6457;

    // 0x14157830d: mov rax, qword ptr [rbp - 0x70]
    rax = v3899;

    // 0x141578315: add rdi, rax
    rdi = v6400;

    // 0x141578318: sub rsi, rdi
    rsi = t136;

    // 0x14157831b: sub rsi, rdx
    rsi = t137;

    // 0x14157831e: mov r9, qword ptr [rbp - 0x40]
    r9 = v5115;

    // 0x141578326: add rax, rsi
    rax = v6500;

    // 0x141578329: sub r12, rax
    r12 = v6430;

    // 0x14157832c: mov r10, qword ptr [rbp - 0x38]
    r10 = v5222;

    // 0x141578334: mov rax, qword ptr [rbp - 0x20]
    rax = v5722;

    // 0x141578338: or rax, qword ptr [rbp - 0x48]
    rax = v5559;

    // 0x14157833c: mov r11, rax
    r11 = v6528;

    // 0x141578356: mov rax, qword ptr [rbp - 0xd0]
    rax = v4199;

    // 0x14157835f: mov r8, rax
    r8 = v6578;

    // 0x141578366: or rcx, r8
    rcx = v6552;

    // 0x141578390: sub rcx, rdi
    rcx = t138;

    // 0x141578393: add rcx, r8
    rcx = v6649;

    // 0x141578396: sub rcx, rdx
    rcx = t139;

    // 0x141578399: add rdi, rdx
    rdi = t140;

    // 0x14157839c: sub rcx, r12
    rcx = v6665;

    // 0x14157839f: sub rcx, rsi
    rcx = v6681;

    // 0x1415783a2: add rdi, rsi
    rdi = v6673;

    // 0x1415783a5: add rdi, r12
    rdi = v6697;

    // 0x1415783ac: add rdi, rcx
    rdi = v6705;

    // 0x1415783af: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4141;

    // 0x1415783ba: mov r15, qword ptr [rbp - 0x58]
    r15 = v3961;

    // 0x1415783be: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4007;

    // 0x1415783c5: sub r15, r13
    r15 = t141;

    // 0x1415783c8: sub r15, r14
    r15 = v6735;

    // 0x1415783cf: mov rax, qword ptr [rbp - 0x28]
    rax = v5339;

    // 0x1415783ee: mov rsi, rax
    rsi = v6755;

    // 0x1415783f1: mov r11, rax
    r11 = v6755;

    // 0x141578438: mov r8, r11
    r8 = v6790;

    // 0x14157846e: or rsi, r11
    rsi = v6997;

    // 0x1415784ab: mov rax, qword ptr [rbp - 0xa8]
    rax = v5833;

    // 0x1415784b2: lea rax, [rcx + rax + 0x4292b]
    rax = t142;

    // 0x1415784be: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3275;

    // 0x1415784ce: seta dil
    rdi = t143;

    // 0x1415784e8: mov rax, qword ptr [rbp - 0xf0]
    rax = v4030;

    // 0x1415784ef: sub rax, r14
    rax = v7179;

    // 0x1415784f2: sub rax, r15
    rax = v7181;

    // 0x1415784f5: add rax, rsi
    rax = v7189;

    // 0x1415784fc: add rax, r8
    rax = v7197;

    // 0x1415784ff: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3921;

    // 0x14157850a: add rcx, r13
    rcx = t144;

    // 0x14157850d: add rcx, r14
    rcx = v7230;

    // 0x141578510: add rcx, r15
    rcx = v7238;

    // 0x14157851d: add rsi, rcx
    rsi = t145;

    // 0x141578520: mov r10, qword ptr [rbp - 0x18]
    r10 = v6528;

    // 0x141578528: add rsi, rax
    rsi = v7256;

    // 0x14157852b: mov r14, r12
    r14 = v7127;

    // 0x141578541: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3769;

    // 0x14157854c: mov r9, qword ptr [rbp - 0x108]
    r9 = v3982;

    // 0x141578553: imul r9, rcx
    r9 = v7295;

    // 0x141578557: mov r8, r9
    r8 = v7303;

    // 0x14157856f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3874;

    // 0x141578580: mov r12, qword ptr [rbp - 0x40]
    r12 = v5115;

    // 0x141578588: add r8, rsi
    r8 = v7315;

    // 0x14157858b: sub rax, rsi
    rax = v7341;

    // 0x14157858e: mov rsi, r10
    rsi = v7264;

    // 0x141578591: mov r13, qword ptr [rbp - 0x38]
    r13 = v5222;

    // 0x141578595: or rsi, r13
    rsi = v7373;

    // 0x14157859c: add rax, r8
    rax = v7355;

    // 0x1415785a3: mov rax, qword ptr [rbp - 0x88]
    rax = v4049;

    // 0x1415785aa: mov rdi, rax
    rdi = v7405;

    // 0x1415785ad: mov r11, qword ptr [rbp - 0x120]
    r11 = v3803;

    // 0x1415785b4: or rdi, r11
    rdi = v7409;

    // 0x1415785b7: lea r8, [rax + r11]
    r8 = v7409;

    // 0x1415785bb: mov r9, r8
    r9 = v7418;

    // 0x1415785cb: mov r10, r11
    r10 = v7409;

    // 0x1415785ce: and r10, rdi
    r10 = t146;

    // 0x1415785d1: and r9, rdi
    r9 = t147;

    // 0x1415785d8: shr r11, 0x29
    r11 = t148;

    // 0x1415785de: or ebx, r11d
    rbx = t149;

    // 0x1415785e4: adc eax, r11d
    rax = t150;

    // 0x1415785ed: sbb eax, ebx
    rax = t151;

    // 0x1415785ef: shl rax, 0x29
    rax = t152;

    // 0x1415785f3: or rax, r8
    rax = v7513;

    // 0x1415785f6: mov r8, rax
    r8 = v7520;

    // 0x141578603: mov rax, qword ptr [rbp - 0x10]
    rax = v3008;

    // 0x141578611: mov rax, qword ptr [rbp - 0x128]
    rax = v3829;

    // 0x141578618: sub rax, r8
    rax = t153;

    // 0x141578623: or rsi, r9
    rsi = v7563;

    // 0x141578626: imul rsi, rax
    rsi = v7553;

    // 0x14157862a: add rsi, r8
    rsi = t154;

    // 0x141578634: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3855;

    // 0x141578638: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5339;

    // 0x14157863c: sub rbx, rdx
    rbx = v7600;

    // 0x141578643: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3420;

    // 0x141578647: imul rbx, rsi
    rbx = t155;

    // 0x14157864b: lea r8, [rbx + rdx]
    r8 = v7625;

    // 0x14157864f: sub rcx, r8
    rcx = t156;

    // 0x141578652: mov r10, qword ptr [rbp - 0x68]
    r10 = v3647;

    // 0x141578656: imul rcx, r10
    rcx = v7631;

    // 0x14157866a: imul rax, rsi
    rax = t157;

    // 0x14157867c: add rdx, rax
    rdx = t158;

    // 0x14157867f: imul rdx, r10
    rdx = v7672;

    // 0x141578687: or r10, r12
    r10 = v7639;

    // 0x14157868a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3899;

    // 0x14157868e: or r10, rsi
    r10 = v7695;

    // 0x141578691: mov rdx, r13
    rdx = v7373;

    // 0x141578694: or r10, r13
    r10 = v7704;

    // 0x141578697: mov r15, qword ptr [rbp - 0x18]
    r15 = v6528;

    // 0x14157869b: or r10, r15
    r10 = v7713;

    // 0x1415786a8: imul r11, r10
    r11 = v7729;

    // 0x1415786b9: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3438;

    // 0x1415786c4: mov rax, r14
    rax = v7278;

    // 0x1415786ce: mov r10, qword ptr [rbp - 0x78]
    r10 = v2966;

    // 0x1415786dc: imul r11, r10
    r11 = t159;

    // 0x1415786e4: add r11, r10
    r11 = v7764;

    // 0x1415786fb: mov r14, qword ptr [rbp - 0x130]
    r14 = v3842;

    // 0x141578702: imul r11, r14
    r11 = t160;

    // 0x141578706: sub r14, r10
    r14 = v7799;

    // 0x141578709: or r9, rdx
    r9 = v7563;

    // 0x14157870c: imul r9, r14
    r9 = v7805;

    // 0x141578710: sub r11, r10
    r11 = v7801;

    // 0x141578713: add r10, r9
    r10 = v7820;

    // 0x141578716: sub r11, r9
    r11 = t161;

    // 0x14157871d: add r11, r10
    r11 = v7832;

    // 0x141578727: mov r11, rcx
    r11 = v7641;

    // 0x14157872a: add r8, rcx
    r8 = t162;

    // 0x14157872d: add r11, rbx
    r11 = t163;

    // 0x141578730: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7604;

    // 0x141578734: sub rcx, r11
    rcx = t164;

    // 0x141578737: mov r9, rcx
    r9 = v7891;

    // 0x14157873e: mov r14, rsi
    r14 = v7702;

    // 0x141578741: lea r10, [r11 + r9]
    r10 = v7881;

    // 0x141578745: mov rbx, r11
    rbx = v7881;

    // 0x141578748: neg r10
    r10 = t165;

    // 0x14157874b: mov r13, r12
    r13 = v7349;

    // 0x141578756: add r8, r11
    r8 = v7873;

    // 0x141578759: sub rcx, r11
    rcx = v7891;

    // 0x14157875c: sub rdi, rbx
    rdi = t166;

    // 0x14157875f: sub rdi, qword ptr [rbp - 0x28]
    rdi = v7943;

    // 0x141578763: sub rdi, r9
    rdi = v7951;

    // 0x141578766: sub rdi, r10
    rdi = v7959;

    // 0x14157876d: add r8, rcx
    r8 = v7927;

    // 0x141578770: sub rdi, rcx
    rdi = v7967;

    // 0x14157877d: add r9, rdi
    r9 = t167;

    // 0x141578784: add r9, r8
    r9 = v7979;

    // 0x141578787: mov r12, rax
    r12 = v7751;

    // 0x141578791: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5291;

    // 0x141578795: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5751;

    // 0x1415787c0: mov r11, qword ptr [rbp - 0x20]
    r11 = v5722;

    // 0x1415787c8: add rdi, rax
    rdi = v8062;

    // 0x1415787d3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7655;

    // 0x1415787d7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7680;

    // 0x1415787db: sub rcx, rsi
    rcx = t168;

    // 0x1415787e8: add rdi, rcx
    rdi = t169;

    // 0x1415787f9: mov rax, qword ptr [rbp - 0x30]
    rax = v3420;

    // 0x1415787fd: imul rax, r8
    rax = t170;

    // 0x141578801: sub rcx, rdi
    rcx = v8099;

    // 0x141578804: add r8, rcx
    r8 = t171;

    // 0x14157880b: sub rcx, r8
    rcx = v8129;

    // 0x141578818: add r9, rcx
    r9 = t172;

    // 0x14157881f: sub rcx, r9
    rcx = v8149;

    // 0x141578822: mov rdx, r9
    rdx = v8167;

    // 0x14157882f: add r9, rcx
    r9 = t173;

    // 0x141578837: sub rcx, r9
    rcx = v8171;

    // 0x141578844: add r10, rcx
    r10 = t174;

    // 0x14157884b: add rax, qword ptr [rbp - 0x90]
    rax = t175;

    // 0x141578852: add rax, rsi
    rax = t176;

    // 0x141578855: add rax, rdi
    rax = v8225;

    // 0x141578858: add rax, r8
    rax = v8233;

    // 0x14157885b: add rax, rdx
    rax = v8241;

    // 0x14157885e: add rax, r9
    rax = v8249;

    // 0x141578861: add rax, r10
    rax = v8257;

    // 0x14157886e: add rdx, rax
    rdx = t177;

    // 0x141578871: add rdx, qword ptr [rbp - 0x58]
    rdx = t178;

    // 0x14157887c: pop rbp
    rbp = v2057;

    // 0x1403ca1c6: mov rsp, r12
    rsp = v8017;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6717;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7270;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7386;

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
    r9 = v7581;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7747;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7776;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7852;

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
    rdx = v8009;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8317;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8317;

    // 0x140016112: imul r9, r8
    r9 = t179;

    // 0x140016116: mov r10, r9
    r10 = v8433;

    // 0x140016119: shr r10, 0x20
    r10 = t180;

    // 0x14001611d: mov rcx, r9
    rcx = v8433;

    // 0x140016120: shr rcx, 0x3c
    rcx = t181;

    // 0x140016124: shr r10, cl
    r10 = t182;

    // 0x140016127: xor r10, r9
    r10 = t183;

    // 0x14001612a: imul r10, r8
    r10 = t184;

    // 0x14001612e: xor r10, rax
    r10 = t185;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t186;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t187;

    // 0x140016155: xor rcx, rax
    rcx = t188;

    // 0x140016158: xor rcx, rdx
    rcx = t189;

    // 0x140016165: imul rax, r10
    rax = t190;

    // 0x140016170: sub rdx, rax
    rdx = t191;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t192;
    *(uint8_t*)0x7fff001fee4e = t193;
    *(uint8_t*)0x7fff001fee4d = t194;
    *(uint8_t*)0x7fff001fee4c = t195;
    *(uint8_t*)0x7fff001fee4b = t196;
    *(uint8_t*)0x7fff001fee4a = t197;
    *(uint8_t*)0x7fff001fee49 = t198;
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
    *(uint8_t*)0x7fff001fee77 = t199;
    *(uint8_t*)0x7fff001fee76 = t200;
    *(uint8_t*)0x7fff001fee75 = t201;
    *(uint8_t*)0x7fff001fee74 = t202;
    *(uint8_t*)0x7fff001fee73 = t203;
    *(uint8_t*)0x7fff001fee72 = t204;
    *(uint8_t*)0x7fff001fee71 = t205;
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
    *(uint8_t*)0x7fff001fee97 = t206;
    *(uint8_t*)0x7fff001fee96 = t207;
    *(uint8_t*)0x7fff001fee95 = t208;
    *(uint8_t*)0x7fff001fee94 = t209;
    *(uint8_t*)0x7fff001fee93 = t210;
    *(uint8_t*)0x7fff001fee92 = t211;
    *(uint8_t*)0x7fff001fee91 = t212;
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
    *(uint8_t*)0x7fff001feecf = t213;
    *(uint8_t*)0x7fff001feece = t214;
    *(uint8_t*)0x7fff001feecd = t215;
    *(uint8_t*)0x7fff001feecc = t216;
    *(uint8_t*)0x7fff001feecb = t217;
    *(uint8_t*)0x7fff001feeca = t218;
    *(uint8_t*)0x7fff001feec9 = t219;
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
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001fef2f = t227;
    *(uint8_t*)0x7fff001fef2e = t228;
    *(uint8_t*)0x7fff001fef2d = t229;
    *(uint8_t*)0x7fff001fef2c = t230;
    *(uint8_t*)0x7fff001fef2b = t231;
    *(uint8_t*)0x7fff001fef2a = t232;
    *(uint8_t*)0x7fff001fef29 = t233;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t234;
    *(uint8_t*)0x7fff001fef3e = t235;
    *(uint8_t*)0x7fff001fef3d = t236;
    *(uint8_t*)0x7fff001fef3c = t237;
    *(uint8_t*)0x7fff001fef3b = t238;
    *(uint8_t*)0x7fff001fef3a = t239;
    *(uint8_t*)0x7fff001fef39 = t240;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t241;
    *(uint8_t*)0x7fff001fef46 = t242;
    *(uint8_t*)0x7fff001fef45 = t243;
    *(uint8_t*)0x7fff001fef44 = t244;
    *(uint8_t*)0x7fff001fef43 = t245;
    *(uint8_t*)0x7fff001fef42 = t246;
    *(uint8_t*)0x7fff001fef41 = t247;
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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef97 = t255;
    *(uint8_t*)0x7fff001fef96 = t256;
    *(uint8_t*)0x7fff001fef95 = t257;
    *(uint8_t*)0x7fff001fef94 = t258;
    *(uint8_t*)0x7fff001fef93 = t259;
    *(uint8_t*)0x7fff001fef92 = t260;
    *(uint8_t*)0x7fff001fef91 = t261;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t262;
    *(uint8_t*)0x7fff001fef9e = t263;
    *(uint8_t*)0x7fff001fef9d = t264;
    *(uint8_t*)0x7fff001fef9c = t265;
    *(uint8_t*)0x7fff001fef9b = t266;
    *(uint8_t*)0x7fff001fef9a = t267;
    *(uint8_t*)0x7fff001fef99 = t268;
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
    *(uint8_t*)0x7fff001fefb7 = t269;
    *(uint8_t*)0x7fff001fefb6 = t270;
    *(uint8_t*)0x7fff001fefb5 = t271;
    *(uint8_t*)0x7fff001fefb4 = t272;
    *(uint8_t*)0x7fff001fefb3 = t273;
    *(uint8_t*)0x7fff001fefb2 = t274;
    *(uint8_t*)0x7fff001fefb1 = t275;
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

    // 0x1403d170f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14185ac51: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14185ac62: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14157777c: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415777b0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x96ba93f3197bee7e;

    // 0x1415777c2: cmp r11, rax
    *(bytes<0>*)<sym> = 0xff886566541f088e;

    // 0x1415777cc: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2841;

    // 0x1415777d8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2856;

    // 0x1415777e9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xff886566541f088d;

    // 0x1415777ef: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1415777f7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x141577814: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2923;

    // 0x141577837: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t276;
    *(uint8_t*)0x7fff001fedbe = t277;
    *(uint8_t*)0x7fff001fedbd = t278;
    *(uint8_t*)0x7fff001fedbc = t279;
    *(uint8_t*)0x7fff001fedbb = t280;
    *(uint8_t*)0x7fff001fedba = t281;
    *(uint8_t*)0x7fff001fedb9 = t282;
    *(uint64_t*)0x7fff001fedb8 = v2966;

    // 0x14157783e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2921;

    // 0x14157787d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3051;

    // 0x141577898: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4c926ca858c8b60;

    // 0x14157789e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3008;

    // 0x141577922: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t283;
    *(uint8_t*)0x7fff001fee1e = t284;
    *(uint8_t*)0x7fff001fee1d = t285;
    *(uint8_t*)0x7fff001fee1c = t286;
    *(uint8_t*)0x7fff001fee1b = t287;
    *(uint8_t*)0x7fff001fee1a = t288;
    *(uint8_t*)0x7fff001fee19 = t289;
    *(uint64_t*)0x7fff001fee18 = v3120;

    // 0x14157794b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t290;
    *(uint8_t*)0x7fff001fedee = t291;
    *(uint8_t*)0x7fff001feded = t292;
    *(uint8_t*)0x7fff001fedec = t293;
    *(uint8_t*)0x7fff001fedeb = t294;
    *(uint8_t*)0x7fff001fedea = t295;
    *(uint8_t*)0x7fff001fede9 = t296;
    *(uint64_t*)0x7fff001fede8 = v3169;

    // 0x14157799d: cmp r12, rcx
    *(bytes<0>*)<sym> = t297;

    // 0x1415779a8: and eax, ebx
    *(bytes<0>*)<sym> = t298;

    // 0x1415779aa: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t299;
    *(uint8_t*)0x7fff001fee06 = t300;
    *(uint8_t*)0x7fff001fee05 = t301;
    *(uint8_t*)0x7fff001fee04 = t302;
    *(uint8_t*)0x7fff001fee03 = t303;
    *(uint8_t*)0x7fff001fee02 = t304;
    *(uint8_t*)0x7fff001fee01 = t305;
    *(uint64_t*)0x7fff001fee00 = v3420;

    // 0x141577a1d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3438;

    // 0x141577a60: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3118;

    // 0x141577a67: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3647;

    // 0x141577aad: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x943d1109c787d9ff;

    // 0x141577ab3: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v3275;

    // 0x141577abe: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3769;

    // 0x141577ada: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x50;
    *(uint8_t*)0x7fff001fed9e = 0xa;
    *(uint8_t*)0x7fff001fed9d = 0x4c;
    *(uint8_t*)0x7fff001fed9c = 0x7c;
    *(uint8_t*)0x7fff001fed9b = 0x9f;
    *(uint8_t*)0x7fff001fed9a = 0x3d;
    *(uint8_t*)0x7fff001fed99 = 0xa5;
    *(uint64_t*)0x7fff001fed98 = v3790;

    // 0x141577ae5: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t306;
    *(uint8_t*)0x7fff001fed16 = t307;
    *(uint8_t*)0x7fff001fed15 = t308;
    *(uint8_t*)0x7fff001fed14 = t309;
    *(uint8_t*)0x7fff001fed13 = t310;
    *(uint8_t*)0x7fff001fed12 = t311;
    *(uint8_t*)0x7fff001fed11 = t312;
    *(uint64_t*)0x7fff001fed10 = v3803;

    // 0x141577af3: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t313;
    *(uint8_t*)0x7fff001fed76 = t314;
    *(uint8_t*)0x7fff001fed75 = t315;
    *(uint8_t*)0x7fff001fed74 = t316;
    *(uint8_t*)0x7fff001fed73 = t317;
    *(uint8_t*)0x7fff001fed72 = t318;
    *(uint8_t*)0x7fff001fed71 = t319;
    *(uint64_t*)0x7fff001fed70 = v3816;

    // 0x141577b01: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t320;
    *(uint8_t*)0x7fff001fed0e = t321;
    *(uint8_t*)0x7fff001fed0d = t322;
    *(uint8_t*)0x7fff001fed0c = t323;
    *(uint8_t*)0x7fff001fed0b = t324;
    *(uint8_t*)0x7fff001fed0a = t325;
    *(uint8_t*)0x7fff001fed09 = t326;
    *(uint64_t*)0x7fff001fed08 = v3829;

    // 0x141577b0f: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t327;
    *(uint8_t*)0x7fff001fed06 = t328;
    *(uint8_t*)0x7fff001fed05 = t329;
    *(uint8_t*)0x7fff001fed04 = t330;
    *(uint8_t*)0x7fff001fed03 = t331;
    *(uint8_t*)0x7fff001fed02 = t332;
    *(uint8_t*)0x7fff001fed01 = t333;
    *(uint64_t*)0x7fff001fed00 = v3842;

    // 0x141577b1d: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t334;
    *(uint8_t*)0x7fff001fedb6 = t335;
    *(uint8_t*)0x7fff001fedb5 = t336;
    *(uint8_t*)0x7fff001fedb4 = t337;
    *(uint8_t*)0x7fff001fedb3 = t338;
    *(uint8_t*)0x7fff001fedb2 = t339;
    *(uint8_t*)0x7fff001fedb1 = t340;
    *(uint64_t*)0x7fff001fedb0 = v3855;

    // 0x141577b3a: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0xf6;
    *(uint8_t*)0x7fff001fed26 = 0x9;
    *(uint8_t*)0x7fff001fed25 = 0x66;
    *(uint8_t*)0x7fff001fed24 = 0x8f;
    *(uint8_t*)0x7fff001fed23 = 0xa1;
    *(uint8_t*)0x7fff001fed22 = 0x77;
    *(uint8_t*)0x7fff001fed21 = 0x8c;
    *(uint64_t*)0x7fff001fed20 = v3874;

    // 0x141577b51: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3899;

    // 0x141577b66: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xe3;
    *(uint8_t*)0x7fff001fed36 = 0x3d;
    *(uint8_t*)0x7fff001fed35 = 0xe9;
    *(uint8_t*)0x7fff001fed34 = 0x6a;
    *(uint8_t*)0x7fff001fed33 = 0x1b;
    *(uint8_t*)0x7fff001fed32 = 0x4;
    *(uint8_t*)0x7fff001fed31 = 0xf9;
    *(uint64_t*)0x7fff001fed30 = v3921;

    // 0x141577b87: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t341;
    *(uint8_t*)0x7fff001fedde = t342;
    *(uint8_t*)0x7fff001feddd = t343;
    *(uint8_t*)0x7fff001feddc = t344;
    *(uint8_t*)0x7fff001feddb = t345;
    *(uint8_t*)0x7fff001fedda = t346;
    *(uint8_t*)0x7fff001fedd9 = t347;
    *(uint64_t*)0x7fff001fedd8 = v3961;

    // 0x141577b91: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3982;

    // 0x141577ba0: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t348;
    *(uint8_t*)0x7fff001fed4e = t349;
    *(uint8_t*)0x7fff001fed4d = t350;
    *(uint8_t*)0x7fff001fed4c = t351;
    *(uint8_t*)0x7fff001fed4b = t352;
    *(uint8_t*)0x7fff001fed4a = t353;
    *(uint8_t*)0x7fff001fed49 = t354;
    *(uint64_t*)0x7fff001fed48 = v4007;

    // 0x141577bad: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t355;
    *(uint8_t*)0x7fff001fed46 = t356;
    *(uint8_t*)0x7fff001fed45 = t357;
    *(uint8_t*)0x7fff001fed44 = t358;
    *(uint8_t*)0x7fff001fed43 = t359;
    *(uint8_t*)0x7fff001fed42 = t360;
    *(uint8_t*)0x7fff001fed41 = t361;
    *(uint64_t*)0x7fff001fed40 = v4030;

    // 0x141577c14: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t362;
    *(uint8_t*)0x7fff001fed56 = t363;
    *(uint8_t*)0x7fff001fed55 = t364;
    *(uint8_t*)0x7fff001fed54 = t365;
    *(uint8_t*)0x7fff001fed53 = t366;
    *(uint8_t*)0x7fff001fed52 = t367;
    *(uint8_t*)0x7fff001fed51 = t368;
    *(uint64_t*)0x7fff001fed50 = v4141;

    // 0x141577c36: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4049;

    // 0x141577c41: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4199;

    // 0x141577c4e: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x141577c6b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4269;

    // 0x141577c72: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141577d48: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x6b;
    *(uint8_t*)0x7fff001fed7e = 0xf1;
    *(uint8_t*)0x7fff001fed7d = 0x7b;
    *(uint8_t*)0x7fff001fed7c = 0x8a;
    *(uint8_t*)0x7fff001fed7b = 0x22;
    *(uint8_t*)0x7fff001fed7a = 0xfd;
    *(uint8_t*)0x7fff001fed79 = 0x2b;
    *(uint64_t*)0x7fff001fed78 = v4543;

    // 0x141577dde: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x1;
    *(uint8_t*)0x7fff001fed81 = 0x60;
    *(uint64_t*)0x7fff001fed80 = v4708;

    // 0x141577f45: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5115;

    // 0x141577f8f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbb5a6854b8fe95a3;

    // 0x141577fa2: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5222;

    // 0x141577fd5: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xa5;
    *(uint8_t*)0x7fff001fedd6 = 0xcd;
    *(uint8_t*)0x7fff001fedd5 = 0x4f;
    *(uint8_t*)0x7fff001fedd4 = 0x9d;
    *(uint8_t*)0x7fff001fedd3 = 0xb5;
    *(uint8_t*)0x7fff001fedd2 = 0xa2;
    *(uint8_t*)0x7fff001fedd1 = 0xc1;
    *(uint64_t*)0x7fff001fedd0 = v5291;

    // 0x1415780bc: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5559;

    // 0x1415780da: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5339;

    // 0x14157810d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3944319c791db13f;

    // 0x14157813f: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5722;

    // 0x14157814d: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x43;
    *(uint8_t*)0x7fff001fed6e = 0xec;
    *(uint8_t*)0x7fff001fed6d = 0x4e;
    *(uint8_t*)0x7fff001fed6c = 0x80;
    *(uint8_t*)0x7fff001fed6b = 0x46;
    *(uint8_t*)0x7fff001fed6a = 0xc4;
    *(uint8_t*)0x7fff001fed69 = 0x42;
    *(uint64_t*)0x7fff001fed68 = v5751;

    // 0x141578181: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t369;
    *(uint8_t*)0x7fff001fed8e = t370;
    *(uint8_t*)0x7fff001fed8d = t371;
    *(uint8_t*)0x7fff001fed8c = t372;
    *(uint8_t*)0x7fff001fed8b = t373;
    *(uint8_t*)0x7fff001fed8a = t374;
    *(uint8_t*)0x7fff001fed89 = t375;
    *(uint64_t*)0x7fff001fed88 = v5833;

    // 0x1415781a4: mov ecx, r10d
    *(bytes<0>*)<sym> = t376;

    // 0x1415781a7: and ecx, edi
    *(bytes<0>*)<sym> = t377;

    // 0x1415781a9: mov eax, r10d
    *(bytes<0>*)<sym> = t376;

    // 0x1415781ac: and eax, 0xd9c9d
    *(bytes<0>*)<sym> = t378;

    // 0x1415781b1: add eax, eax
    *(bytes<0>*)<sym> = t379;

    // 0x1415781b3: lea esi, [r10 + 0x1d9c9d]
    *(bytes<0>*)<sym> = t380;

    // 0x1415781ba: and esi, edi
    *(bytes<0>*)<sym> = t381;

    // 0x1415781bc: neg eax
    *(bytes<0>*)<sym> = t382;

    // 0x1415781be: lea r8d, [r10 + rax]
    *(bytes<0>*)<sym> = t383;

    // 0x1415781c2: add r8d, 0x1d9c9d
    *(bytes<0>*)<sym> = t384;

    // 0x1415781c9: and r8d, edi
    *(bytes<0>*)<sym> = t385;

    // 0x1415781d3: mov r14d, edx
    *(bytes<0>*)<sym> = t386;

    // 0x1415781d6: and r14d, edi
    *(bytes<0>*)<sym> = t387;

    // 0x1415781e0: and eax, 0x1cdad1
    *(bytes<0>*)<sym> = t388;

    // 0x1415781e8: cmp r8d, esi
    *(bytes<0>*)<sym> = t389;

    // 0x1415781ef: cmp esi, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x1415781f1: adc edx, 0xe6d68
    *(bytes<0>*)<sym> = t391;

    // 0x1415781f9: sub ecx, eax
    *(bytes<0>*)<sym> = t392;

    // 0x1415781fb: sub ecx, r11d
    *(bytes<0>*)<sym> = t393;

    // 0x14157820c: and edi, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x141578215: mov r15d, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x141578218: and r15d, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x141578222: and r9d, 0x1f95b2
    *(bytes<0>*)<sym> = t397;

    // 0x141578229: and edx, ecx
    *(bytes<0>*)<sym> = t398;

    // 0x14157822b: add eax, r11d
    *(bytes<0>*)<sym> = t399;

    // 0x14157822e: neg eax
    *(bytes<0>*)<sym> = t400;

    // 0x141578232: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t401;

    // 0x14157823a: mov eax, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x14157823c: and eax, r11d
    *(bytes<0>*)<sym> = t403;

    // 0x141578241: cmp edi, edx
    *(bytes<0>*)<sym> = t404;

    // 0x141578247: or eax, esi
    *(bytes<0>*)<sym> = t405;

    // 0x141578249: cmp edx, r14d
    *(bytes<0>*)<sym> = t406;

    // 0x14157824c: adc ebx, 0x1fcad9
    *(bytes<0>*)<sym> = t407;

    // 0x14157826a: mov qword ptr [rdx + rdi], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6196;

    // 0x14157827d: sub edi, r9d
    *(bytes<0>*)<sym> = t408;

    // 0x141578280: sub edi, eax
    *(bytes<0>*)<sym> = t409;

    // 0x141578297: xor r10d, edi
    *(bytes<0>*)<sym> = t410;

    // 0x14157829f: and r8d, edi
    *(bytes<0>*)<sym> = t411;

    // 0x1415782a2: and ebx, edi
    *(bytes<0>*)<sym> = t412;

    // 0x1415782a4: cmp r15d, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x1415782ae: cmp r8d, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x1415782ba: or eax, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x1415782bd: neg eax
    *(bytes<0>*)<sym> = t416;

    // 0x1415782bf: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t417;

    // 0x1415782cf: movzx eax, al
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x14157833f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6528;

    // 0x141578350: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14157836c: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415783fd: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x3f;

    // 0x14157842b: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x7;

    // 0x14157843f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141578457: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x14157847a: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141578492: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14157849e: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1415784ba: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t420;
    *(uint8_t*)0x7fff001fedde = t421;
    *(uint8_t*)0x7fff001feddd = t422;
    *(uint8_t*)0x7fff001feddc = t423;
    *(uint8_t*)0x7fff001feddb = t424;
    *(uint8_t*)0x7fff001fedda = t425;
    *(uint8_t*)0x7fff001fedd9 = t426;
    *(uint64_t*)0x7fff001fedd8 = v7114;

    // 0x1415784c5: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t420;
    *(uint8_t*)0x7fff001fee46 = t421;
    *(uint8_t*)0x7fff001fee45 = t422;
    *(uint8_t*)0x7fff001fee44 = t423;
    *(uint8_t*)0x7fff001fee43 = t424;
    *(uint8_t*)0x7fff001fee42 = t425;
    *(uint8_t*)0x7fff001fee41 = t426;
    *(uint64_t*)0x7fff001fee40 = v7114;

    // 0x1415784c9: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v6717;

    // 0x14157852e: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t438;
    *(uint8_t*)0x7fff001fee72 = t439;
    *(uint8_t*)0x7fff001fee71 = t440;
    *(uint64_t*)0x7fff001fee70 = v7270;

    // 0x14157859f: mov qword ptr [r14 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7386;

    // 0x1415785de: or ebx, r11d
    *(bytes<0>*)<sym> = t441;

    // 0x1415785e1: cmp r9, r10
    *(bytes<0>*)<sym> = t442;

    // 0x1415785e4: adc eax, r11d
    *(bytes<0>*)<sym> = t443;

    // 0x1415785ea: cmp r9, r8
    *(bytes<0>*)<sym> = v7441;

    // 0x1415785ed: sbb eax, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x14157862d: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t445;
    *(uint8_t*)0x7fff001fef2e = t446;
    *(uint8_t*)0x7fff001fef2d = t447;
    *(uint8_t*)0x7fff001fef2c = t448;
    *(uint8_t*)0x7fff001fef2b = t449;
    *(uint8_t*)0x7fff001fef2a = t450;
    *(uint8_t*)0x7fff001fef29 = t451;
    *(uint64_t*)0x7fff001fef28 = v7581;

    // 0x14157863f: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t452;
    *(uint8_t*)0x7fff001fedb6 = t453;
    *(uint8_t*)0x7fff001fedb5 = t454;
    *(uint8_t*)0x7fff001fedb4 = t455;
    *(uint8_t*)0x7fff001fedb3 = t456;
    *(uint8_t*)0x7fff001fedb2 = t457;
    *(uint8_t*)0x7fff001fedb1 = t458;
    *(uint64_t*)0x7fff001fedb0 = v7604;

    // 0x14157866e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t459;
    *(uint8_t*)0x7fff001fee26 = t460;
    *(uint8_t*)0x7fff001fee25 = t461;
    *(uint8_t*)0x7fff001fee24 = t462;
    *(uint8_t*)0x7fff001fee23 = t463;
    *(uint8_t*)0x7fff001fee22 = t464;
    *(uint8_t*)0x7fff001fee21 = t465;
    *(uint64_t*)0x7fff001fee20 = v7655;

    // 0x141578683: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t466;
    *(uint8_t*)0x7fff001fede6 = t467;
    *(uint8_t*)0x7fff001fede5 = t468;
    *(uint8_t*)0x7fff001fede4 = t469;
    *(uint8_t*)0x7fff001fede3 = t470;
    *(uint8_t*)0x7fff001fede2 = t471;
    *(uint8_t*)0x7fff001fede1 = t472;
    *(uint64_t*)0x7fff001fede0 = v7680;

    // 0x1415786c7: mov qword ptr [r14 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7747;

    // 0x1415786e7: mov qword ptr [r14 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t473;
    *(uint8_t*)0x7fff001fef3e = t474;
    *(uint8_t*)0x7fff001fef3d = t475;
    *(uint8_t*)0x7fff001fef3c = t476;
    *(uint8_t*)0x7fff001fef3b = t477;
    *(uint8_t*)0x7fff001fef3a = t478;
    *(uint8_t*)0x7fff001fef39 = t479;
    *(uint64_t*)0x7fff001fef38 = v7776;

    // 0x141578720: mov qword ptr [rax + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t480;
    *(uint8_t*)0x7fff001fef66 = t481;
    *(uint8_t*)0x7fff001fef65 = t482;
    *(uint8_t*)0x7fff001fef64 = t483;
    *(uint8_t*)0x7fff001fef63 = t484;
    *(uint8_t*)0x7fff001fef62 = t485;
    *(uint8_t*)0x7fff001fef61 = t486;
    *(uint64_t*)0x7fff001fef60 = v7852;

    // 0x14157878a: mov qword ptr [rax + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v8009;

    // 0x1415787cb: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xf3;
    *(uint8_t*)0x7fff001fefde = 0x35;
    *(uint8_t*)0x7fff001fefdd = 0xe3;
    *(uint8_t*)0x7fff001fefdc = 0x16;
    *(uint8_t*)0x7fff001fefdb = 0x33;
    *(uint8_t*)0x7fff001fefda = 0xb8;
    *(uint8_t*)0x7fff001fefd9 = 0x23;
    *(uint64_t*)0x7fff001fefd8 = v8076;

    // 0x1403ca1c9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x1403ca1ce;

    // 0x1403ca1d6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x1403ca1da;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t494;
    *(uint8_t*)0x7fff001feff6 = t495;
    *(uint8_t*)0x7fff001feff5 = t496;
    *(uint8_t*)0x7fff001feff4 = t497;
    *(uint8_t*)0x7fff001feff3 = t498;
    *(uint8_t*)0x7fff001feff2 = t499;
    *(uint8_t*)0x7fff001feff1 = t500;
    *(uint64_t*)0x7fff001feff0 = v8337;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t501;
    *(uint8_t*)0x7fff001fefee = t502;
    *(uint8_t*)0x7fff001fefed = t503;
    *(uint8_t*)0x7fff001fefec = t504;
    *(uint8_t*)0x7fff001fefeb = t505;
    *(uint8_t*)0x7fff001fefea = t506;
    *(uint8_t*)0x7fff001fefe9 = t507;
    *(uint64_t*)0x7fff001fefe8 = v8367;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x68b8593b3d2b5440: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t508;
    *(uint8_t*)0x598286230c4c21a0 = t508;

    // 0x68b8593b3d2b5442: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t509;
    *(uint8_t*)0x598286230c4c21a0 = t509;

    // 0x68b8593b3d2b5444: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t510;
    *(uint8_t*)0x598286230c4c21a0 = t510;

    // 0x68b8593b3d2b5446: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t511;
    *(uint8_t*)0x598286230c4c21a0 = t511;

    // 0x68b8593b3d2b5448: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t512;
    *(uint8_t*)0x598286230c4c21a0 = t512;

    // 0x68b8593b3d2b544a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t513;
    *(uint8_t*)0x598286230c4c21a0 = t513;

    // 0x68b8593b3d2b544c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t514;
    *(uint8_t*)0x598286230c4c21a0 = t514;

    // 0x68b8593b3d2b544e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t515;
    *(uint8_t*)0x598286230c4c21a0 = t515;

    // 0x68b8593b3d2b5450: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t516;
    *(uint8_t*)0x598286230c4c21a0 = t516;

    // 0x68b8593b3d2b5452: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t517;
    *(uint8_t*)0x598286230c4c21a0 = t517;

    // 0x68b8593b3d2b5454: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t518;
    *(uint8_t*)0x598286230c4c21a0 = t518;

    // 0x68b8593b3d2b5456: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t519;
    *(uint8_t*)0x598286230c4c21a0 = t519;

    // 0x68b8593b3d2b5458: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t520;
    *(uint8_t*)0x598286230c4c21a0 = t520;

    // 0x68b8593b3d2b545a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t521;
    *(uint8_t*)0x598286230c4c21a0 = t521;

    // 0x68b8593b3d2b545c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t522;
    *(uint8_t*)0x598286230c4c21a0 = t522;

    // 0x68b8593b3d2b545e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t523;
    *(uint8_t*)0x598286230c4c21a0 = t523;

    // 0x68b8593b3d2b5460: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t524;
    *(uint8_t*)0x598286230c4c21a0 = t524;

    // 0x68b8593b3d2b5462: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t525;
    *(uint8_t*)0x598286230c4c21a0 = t525;

    // 0x68b8593b3d2b5464: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t526;
    *(uint8_t*)0x598286230c4c21a0 = t526;

    // 0x68b8593b3d2b5466: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t527;
    *(uint8_t*)0x598286230c4c21a0 = t527;

    // 0x68b8593b3d2b5468: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t528;
    *(uint8_t*)0x598286230c4c21a0 = t528;

    // 0x68b8593b3d2b546a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t529;
    *(uint8_t*)0x598286230c4c21a0 = t529;

    // 0x68b8593b3d2b546c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t530;
    *(uint8_t*)0x598286230c4c21a0 = t530;

    // 0x68b8593b3d2b546e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t531;
    *(uint8_t*)0x598286230c4c21a0 = t531;

    // 0x68b8593b3d2b5470: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t532;
    *(uint8_t*)0x598286230c4c21a0 = t532;

    // 0x68b8593b3d2b5472: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t533;
    *(uint8_t*)0x598286230c4c21a0 = t533;

    // 0x68b8593b3d2b5474: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t534;
    *(uint8_t*)0x598286230c4c21a0 = t534;

    // 0x68b8593b3d2b5476: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t535;
    *(uint8_t*)0x598286230c4c21a0 = t535;

    // 0x68b8593b3d2b5478: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t536;
    *(uint8_t*)0x598286230c4c21a0 = t536;

    // 0x68b8593b3d2b547a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t537;
    *(uint8_t*)0x598286230c4c21a0 = t537;

    // 0x68b8593b3d2b547c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t538;
    *(uint8_t*)0x598286230c4c21a0 = t538;

    // 0x68b8593b3d2b547e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t539;
    *(uint8_t*)0x598286230c4c21a0 = t539;

    // 0x68b8593b3d2b5480: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t540;
    *(uint8_t*)0x598286230c4c21a0 = t540;

    // 0x68b8593b3d2b5482: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t541;
    *(uint8_t*)0x598286230c4c21a0 = t541;

    // 0x68b8593b3d2b5484: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t542;
    *(uint8_t*)0x598286230c4c21a0 = t542;

    // 0x68b8593b3d2b5486: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t543;
    *(uint8_t*)0x598286230c4c21a0 = t543;

    // 0x68b8593b3d2b5488: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t544;
    *(uint8_t*)0x598286230c4c21a0 = t544;

    // 0x68b8593b3d2b548a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t545;
    *(uint8_t*)0x598286230c4c21a0 = t545;

    // 0x68b8593b3d2b548c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t546;
    *(uint8_t*)0x598286230c4c21a0 = t546;

    // 0x68b8593b3d2b548e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t547;
    *(uint8_t*)0x598286230c4c21a0 = t547;

    // 0x68b8593b3d2b5490: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t548;
    *(uint8_t*)0x598286230c4c21a0 = t548;

    // 0x68b8593b3d2b5492: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t549;
    *(uint8_t*)0x598286230c4c21a0 = t549;

    // 0x68b8593b3d2b5494: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t550;
    *(uint8_t*)0x598286230c4c21a0 = t550;
```
