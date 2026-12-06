# Devirtualized pseudocode — chain driver_140391fcf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140391fcf` |
| seed | `0x9be2efb66e0f0ef7` |
| insns_emulated | `3662` |
| expected_insns | `1186` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa4813dcc7e21121b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1128 |
| raw mem_writes | 6223 |
| stmts after lifting | 2661 |
| constant-only writes before fold | 1372 |
| constant-only writes after fold  | 1372 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 731 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x96448286a978de4d
   rcx = 0xeb952087acab7b1
   rdx = 0xa4813dcc7e20ff75
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xa4813dcc7e21121d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3145)
    t2 = zext<?>(v3600)
    t3 = zext<?>(v3603)
    t4 = zext<?>(v3611)
    t5 = concat(extract<63:8>(v3619), (extract<7:0>(v3611) ^ extract<7:0>(v3603)))
    t6 = zext<?>(v3628)
    t7 = (v3644 ^ v3642)
    t8 = (v3646 * v3642)
    t9 = (v3657 >> 0x3c)
   t10 = (v3666 >> 0x20)
   t11 = (v3668 >> (zext<64>(extract<7:0>(v3659)) & 0x3f))
   t12 = concat(extract<63:8>(v3619), ((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)))
   t13 = concat(extract<63:8>(v3619), (((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603)))
   t14 = (v3675 ^ v3653)
   t15 = (v3696 * v3642)
   t16 = (v3709 ^ v3707)
   t17 = (v3711 * v3707)
   t18 = (v3722 >> 0x3c)
   t19 = (v3731 >> 0x20)
   t20 = (v3733 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t21 = (v3740 ^ v3718)
   t22 = (v3747 * v3707)
   t23 = (v3754 ^ v3703)
   t24 = (v3767 ^ v3765)
   t25 = (v3769 * v3765)
   t26 = (v3780 >> 0x3c)
   t27 = (v3789 >> 0x20)
   t28 = (v3791 >> (zext<64>(extract<7:0>(v3782)) & 0x3f))
   t29 = (v3805 ^ v3758)
   t30 = (v3798 ^ v3776)
   t31 = (v3814 * v3765)
   t32 = (v3821 ^ v3703)
   t33 = (v3629 ^ v3832)
   t34 = (v3834 * v3832)
   t35 = (v3845 >> 0x3c)
   t36 = (v3854 >> 0x20)
   t37 = (v3856 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
   t38 = (v3870 ^ v3825)
   t39 = (v3872 | v3807)
   t40 = (v3863 ^ v3841)
   t41 = (v3886 * v3832)
   t42 = (v3893 ^ v3703)
   t43 = (v3904 ^ v3897)
   t44 = zext<?>(v4037)
   t45 = (v3906 | v3879)
   t46 = concat(extract<63:8>(v3619), ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603))))
   t47 = concat(extract<63:8>(v4052), ((v4057 == 0) ? 0x1 : 0x0))
   t48 = concat(extract<63:8>(v4052), (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603)))))
   t49 = concat(extract<63:8>(v4070), (extract<7:0>(v3611) ^ (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603))))))
   t50 = concat(extract<63:8>(v4070), ((extract<7:0>(v3611) ^ (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603))))) & extract<7:0>(v3611)))
   t51 = concat(extract<63:8>(v4070), (((extract<7:0>(v3611) ^ (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603))))) & extract<7:0>(v3611)) ^ (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603))))))
   t52 = zext<?>(v4097)
   t53 = concat(extract<63:8>(v4098), ((((extract<7:0>(v3611) ^ (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603))))) & extract<7:0>(v3611)) ^ (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603))))) | extract<7:0>(v4037)))
   t54 = zext<?>(v4108)
   t55 = (v4113 * v4109)
   t56 = (v4170 - v4115)
   t57 = (v4186 + v4115)
   t58 = concat(extract<63:8>(v4115), 0x0)
   t59 = concat(extract<63:8>(v4115), 0x1)
   t60 = (v4194 + v4213)
   t61 = (v4261 * v4109)
   t62 = (v4269 - v4265)
   t63 = (v4285 + v4265)
   t64 = (v4293 + v4301)
   t65 = (v4343 * v4263)
   t66 = (v4351 - v4345)
   t67 = (v4371 + v4345)
   t68 = (v4381 + v4367)
   t69 = (v4429 * v4349)
   t70 = (v4484 + v4492)
   t71 = (v4514 - v4522)
   t72 = (v4534 + v4522)
   t73 = (v4542 + v4552)
   t74 = (v4596 * v4496)
   t75 = (v4669 + v4688)
   t76 = (v4708 - v4718)
   t77 = (v4730 + v4718)
   t78 = (v4738 + v4746)
   t79 = (v4888 * v4496)
   t80 = (v4922 + v4930)
   t81 = (v4957 - v4942)
   t82 = (v4973 + v4965)
   t83 = (v4983 + v4942)
   t84 = (v4991 + v4999)
   t85 = (v5697 ^ v5693)
   t86 = (v5699 * v5693)
   t87 = (v5710 >> 0x3c)
   t88 = (v5719 >> 0x20)
   t89 = (v5721 >> (zext<64>(extract<7:0>(v5712)) & 0x3f))
   t90 = (v5737 ^ v5735)
   t91 = (v5741 * v5735)
   t92 = (v5752 >> 0x3c)
   t93 = (v5761 >> 0x20)
   t94 = (v5763 >> (zext<64>(extract<7:0>(v5754)) & 0x3f))
   t95 = (v5728 ^ v5706)
   t96 = (v5777 * v5693)
   t97 = (v5770 ^ v5748)
   t98 = (v5788 * v5735)
   t99 = concat(extract<63:8>(v5846), (v4107 & 0x1))
  t100 = zext<?>(v5856)
  t101 = (v5874 * v5857)
  t102 = (v5795 ^ v5784)
  t103 = (v5912 ^ v5905)
  t104 = concat(0x0, ((v5919 == 1) ? 0x1 : 0x0))
  t105 = (v5940 ^ v5938)
  t106 = (v5942 * v5938)
  t107 = (v5953 >> 0x3c)
  t108 = (v5962 >> 0x20)
  t109 = (v5964 >> (zext<64>(extract<7:0>(v5955)) & 0x3f))
  t110 = (v5971 ^ v5949)
  t111 = (v5978 * v5938)
  t112 = (v5985 ^ v5784)
  t113 = (v5996 ^ v5989)
  t114 = concat(extract<63:8>(v5890), ((v6003 == 1) ? 0x1 : 0x0))
  t115 = (v6024 ^ v6022)
  t116 = (v6028 * v6022)
  t117 = (v6039 >> 0x3c)
  t118 = (v6048 >> 0x20)
  t119 = (v6050 >> (zext<64>(extract<7:0>(v6041)) & 0x3f))
  t120 = (v6057 ^ v6035)
  t121 = (v6070 * v6022)
  t122 = (v6077 ^ v5784)
  t123 = (v6088 ^ v6081)
  t124 = concat(extract<63:8>(v6081), ((v6095 == 1) ? 0x1 : 0x0))
  t125 = (v6026 ^ v6114)
  t126 = (v6116 * v6114)
  t127 = (v6127 >> 0x3c)
  t128 = (v6136 >> 0x20)
  t129 = (v6138 >> (zext<64>(extract<7:0>(v6129)) & 0x3f))
  t130 = (v6145 ^ v6123)
  t131 = (v6167 * v6114)
  t132 = (v6174 ^ v5784)
  t133 = (v6185 - v5842)
  t134 = (v6193 - v6201)
  t135 = (v6211 + v6203)
  t136 = concat(extract<63:8>(v5890), (((v6003 == 1) ? 0x1 : 0x0) & ((v5919 == 1) ? 0x1 : 0x0)))
  t137 = concat(extract<63:8>(v5890), ((((v6003 == 1) ? 0x1 : 0x0) & ((v5919 == 1) ? 0x1 : 0x0)) & ((v6095 == 1) ? 0x1 : 0x0)))
  t138 = zext<?>(v6236)
  t139 = zext<?>(v6239)
  t140 = (v6213 * v6240)
  t141 = (v6201 + v6258)
  t142 = (v5882 - v6262)
  t143 = (v6283 + v6275)
  t144 = (v6711 - v5890)
  t145 = (v6719 - v6258)
  t146 = (v6727 - v6423)
  t147 = (v6743 + v6735)
  t148 = (v6761 + v6262)
  t149 = (v6769 + v6423)
  t150 = (v6785 + v6777)
  t151 = (v6935 & v6931)
  t152 = zext<?>(v6944)
  t153 = zext<?>(v6947)
  t154 = (v6948 + v6948)
  t155 = (0x3b745dbb + v6933)
  t156 = (v6963 & v6931)
  t157 = -(v6955)
  t158 = (v6933 + v6972)
  t159 = (v6980 + 0x3b745dbb)
  t160 = (v6990 >> 0x21)
  t161 = (v6999 >> 0x20)
  t162 = zext<?>(v7008)
  t163 = (v6982 & v6931)
  t164 = concat(0x0, (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7040)
  t166 = zext<?>(v7056)
  t167 = zext<?>(v7065)
  t168 = zext<?>(v7074)
  t169 = (v7075 << 0x21)
  t170 = (v7016 + v3937)
  t171 = (v7090 + v7083)
  t172 = (v7106 - v6927)
  t173 = (v7125 * v5857)
  t174 = -(v7133)
  t175 = (v7145 * v6240)
  t176 = zext<?>(v7159)
  t177 = zext<?>(v7162)
  t178 = zext<?>(v7170)
  t179 = zext<?>(v7179)
  t180 = zext<?>(v7184)
  t181 = zext<?>(v7192)
  t182 = zext<?>(v7201)
  t183 = zext<?>(v7204)
  t184 = zext<?>(v7213)
  t185 = (v7221 >> 0x18)
  t186 = (v7230 >> 0x17)
  t187 = zext<?>(v7239)
  t188 = concat(0x0, ((v7256 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((~(v7273) & ~(v7277)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v7281)
  t191 = zext<?>(v7292)
  t192 = zext<?>(v7297)
  t193 = zext<?>(v7305)
  t194 = zext<?>(v7314)
  t195 = zext<?>(v7323)
  t196 = (v7315 << 0x18)
  t197 = (v7214 | v7331)
  t198 = (v7345 >> 0x30)
  t199 = (v6933 >> 0x2f)
  t200 = zext<?>(v7361)
  t201 = concat(0x0, ((v7378 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, ((v7398 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v7402)
  t204 = zext<?>(v7410)
  t205 = zext<?>(v7418)
  t206 = zext<?>(v7426)
  t207 = concat(0x0, ((v7447 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v7451)
  t209 = concat(0x0, (((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7493)
  t211 = zext<?>(v7501)
  t212 = zext<?>(v7509)
  t213 = zext<?>(v7518)
  t214 = (v7527 & v7338)
  t215 = (v7529 + v3937)
  t216 = zext<?>(v7544)
  t217 = (v7545 << 0x30)
  t218 = (v7536 + v7553)
  t219 = (v3194 + v3937)
  t220 = (v7568 - v7594)
  t221 = (v7578 - v7594)
  t222 = (v7596 - v7153)
  t223 = (v7620 - v7133)
  t224 = (v7604 - v7153)
  t225 = (v7636 - v7133)
  t226 = (v7612 + v7133)
  t227 = (v7652 + v7153)
  t228 = (v7644 - v7670)
  t229 = (v7660 + v7670)
  t230 = (v7799 | v5914)
  t231 = (v7808 - v7792)
  t232 = (v7801 | v5998)
  t233 = concat(0x0, ((v7832 == 0) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v7886), (v5855 | 0xee))
  t235 = zext<?>(v7896)
  t236 = zext<?>(v7900)
  t237 = zext<?>(v7903)
  t238 = (v7904 | v7820)
  t239 = (v7918 * v7911)
  t240 = (v7920 + v7792)
  t241 = (v7943 * v7945)
  t242 = (v7985 - v7987)
  t243 = (v7989 - v7978)
  t244 = (v8007 + v8005)
  t245 = (v8009 * v7911)
  t246 = (v8031 + v8017)
  t247 = (v8127 * v7884)
  t248 = -(v8159)
  t249 = (v8165 * v8173)
  t250 = (v8151 - v8159)
  t251 = (v8179 - v8175)
  t252 = (v8159 + v8115)
  t253 = (v8199 + v8175)
  t254 = (v8215 + v8207)
  t255 = (v8217 + v8195)
  t256 = (v8244 * v8246)
  t257 = (v8275 * v8277)
  t258 = -(v8308)
  t259 = (v8322 * v8308)
  t260 = (v8308 + v8318)
  t261 = (v8324 - v8318)
  t262 = concat(0x0, (((v5919 == 1) ? 0x1 : 0x0) & ((v6095 == 1) ? 0x1 : 0x0)))
  t263 = concat(0x0, ((((v5919 == 1) ? 0x1 : 0x0) & ((v6095 == 1) ? 0x1 : 0x0)) & ((v6003 == 1) ? 0x1 : 0x0)))
  t264 = zext<?>(v8519)
  t265 = zext<?>(v8522)
  t266 = zext<?>(v8537)
  t267 = zext<?>(v8546)
  t268 = zext<?>(v8549)
  t269 = zext<?>(v8557)
  t270 = zext<?>(v8565)
  t271 = (v8566 * v8391)
  t272 = extract<127:64>((zext<?>(v8566) * 0x80d9546b13baf432))
  t273 = (v8577 + v2982)
  t274 = ((v8582 + v3001) + zext<?>(v8592))
  t275 = (v8628 | v8163)
  t276 = (v8695 * v8630)
  t277 = (v8630 | v8679)
  t278 = (v8714 - v8716)
  t279 = (v8707 * v8718)
  t280 = (v8730 - v8716)
  t281 = (v8732 - v8726)
  t282 = (v8748 + v8726)
  t283 = (v8716 + v8752)
  t284 = -(v8752)
  t285 = (v8685 - v8703)
  t286 = (v8911 + v8903)
  t287 = (v8903 - v8921)
  t288 = (v8933 + v8925)
  t289 = (v8963 + v8703)
  t290 = (v8971 + v8921)
  t291 = (v8995 + v8987)
  t292 = (v8997 + v6835)
  t293 = zext<?>(v9093)
  t294 = (v9154 * v9152)
  t295 = (v9160 >> 0x20)
  t296 = (v9169 >> 0x3c)
  t297 = (v9162 >> (zext<64>(extract<7:0>(v9171)) & 0x3f))
  t298 = (v9178 ^ v9156)
  t299 = (v9185 * v9152)
  t300 = (v9192 ^ v9150)
  t301 = concat(extract<63:8>(v9089), 0x0)
  t302 = (v9207 * v9196)
  t303 = (v9213 ^ v9150)
  t304 = (v9215 ^ v9209)
  t305 = (v9229 * v9196)
  t306 = (v9235 - v9231)
  t307 = extract<63:56>(v2048)
  t308 = extract<55:48>(v2048)
  t309 = extract<47:40>(v2048)
  t310 = extract<39:32>(v2048)
  t311 = extract<31:24>(v2048)
  t312 = extract<23:16>(v2048)
  t313 = extract<15:8>(v2048)
  t314 = extract<63:56>(v2050)
  t315 = extract<55:48>(v2050)
  t316 = extract<47:40>(v2050)
  t317 = extract<39:32>(v2050)
  t318 = extract<31:24>(v2050)
  t319 = extract<23:16>(v2050)
  t320 = extract<15:8>(v2050)
  t321 = extract<63:56>(v2054)
  t322 = extract<55:48>(v2054)
  t323 = extract<47:40>(v2054)
  t324 = extract<39:32>(v2054)
  t325 = extract<31:24>(v2054)
  t326 = extract<23:16>(v2054)
  t327 = extract<15:8>(v2054)
  t328 = extract<63:56>(v2058)
  t329 = extract<55:48>(v2058)
  t330 = extract<47:40>(v2058)
  t331 = extract<39:32>(v2058)
  t332 = extract<31:24>(v2058)
  t333 = extract<23:16>(v2058)
  t334 = extract<15:8>(v2058)
  t335 = extract<63:56>(v2056)
  t336 = extract<55:48>(v2056)
  t337 = extract<47:40>(v2056)
  t338 = extract<39:32>(v2056)
  t339 = extract<31:24>(v2056)
  t340 = extract<23:16>(v2056)
  t341 = extract<15:8>(v2056)
  t342 = extract<63:56>(v2051)
  t343 = extract<55:48>(v2051)
  t344 = extract<47:40>(v2051)
  t345 = extract<39:32>(v2051)
  t346 = extract<31:24>(v2051)
  t347 = extract<23:16>(v2051)
  t348 = extract<15:8>(v2051)
  t349 = extract<63:56>(v2053)
  t350 = extract<55:48>(v2053)
  t351 = extract<47:40>(v2053)
  t352 = extract<39:32>(v2053)
  t353 = extract<31:24>(v2053)
  t354 = extract<23:16>(v2053)
  t355 = extract<15:8>(v2053)
  t356 = extract<63:56>(v2055)
  t357 = extract<55:48>(v2055)
  t358 = extract<47:40>(v2055)
  t359 = extract<39:32>(v2055)
  t360 = extract<31:24>(v2055)
  t361 = extract<23:16>(v2055)
  t362 = extract<15:8>(v2055)
  t363 = extract<63:56>(v2057)
  t364 = extract<55:48>(v2057)
  t365 = extract<47:40>(v2057)
  t366 = extract<39:32>(v2057)
  t367 = extract<31:24>(v2057)
  t368 = extract<23:16>(v2057)
  t369 = extract<15:8>(v2057)
  t370 = extract<63:56>(v2403)
  t371 = extract<55:48>(v2403)
  t372 = extract<47:40>(v2403)
  t373 = extract<39:32>(v2403)
  t374 = extract<31:24>(v2403)
  t375 = extract<23:16>(v2403)
  t376 = extract<15:8>(v2403)
  t377 = extract<63:56>(v2059)
  t378 = extract<55:48>(v2059)
  t379 = extract<47:40>(v2059)
  t380 = extract<39:32>(v2059)
  t381 = extract<31:24>(v2059)
  t382 = extract<23:16>(v2059)
  t383 = extract<15:8>(v2059)
  t384 = extract<63:56>(v2049)
  t385 = extract<55:48>(v2049)
  t386 = extract<47:40>(v2049)
  t387 = extract<39:32>(v2049)
  t388 = extract<31:24>(v2049)
  t389 = extract<23:16>(v2049)
  t390 = extract<15:8>(v2049)
  t391 = extract<63:56>(v3039)
  t392 = extract<55:48>(v3039)
  t393 = extract<47:40>(v3039)
  t394 = extract<39:32>(v3039)
  t395 = extract<31:24>(v3039)
  t396 = extract<23:16>(v3039)
  t397 = extract<15:8>(v3039)
  t398 = extract<63:56>(v3065)
  t399 = extract<55:48>(v3065)
  t400 = extract<47:40>(v3065)
  t401 = extract<39:32>(v3065)
  t402 = extract<31:24>(v3065)
  t403 = extract<23:16>(v3065)
  t404 = extract<15:8>(v3065)
  t405 = extract<63:56>(v3078)
  t406 = extract<55:48>(v3078)
  t407 = extract<47:40>(v3078)
  t408 = extract<39:32>(v3078)
  t409 = extract<31:24>(v3078)
  t410 = extract<23:16>(v3078)
  t411 = extract<15:8>(v3078)
  t412 = extract<63:56>(v3104)
  t413 = extract<55:48>(v3104)
  t414 = extract<47:40>(v3104)
  t415 = extract<39:32>(v3104)
  t416 = extract<31:24>(v3104)
  t417 = extract<23:16>(v3104)
  t418 = extract<15:8>(v3104)
  t419 = extract<63:56>(v3119)
  t420 = extract<55:48>(v3119)
  t421 = extract<47:40>(v3119)
  t422 = extract<39:32>(v3119)
  t423 = extract<31:24>(v3119)
  t424 = extract<23:16>(v3119)
  t425 = extract<15:8>(v3119)
  t426 = extract<63:56>(v3132)
  t427 = extract<55:48>(v3132)
  t428 = extract<47:40>(v3132)
  t429 = extract<39:32>(v3132)
  t430 = extract<31:24>(v3132)
  t431 = extract<23:16>(v3132)
  t432 = extract<15:8>(v3132)
  t433 = extract<31:0>(v2059)
  t434 = extract<7:0>(v2059)
  t435 = extract<63:56>(v3181)
  t436 = extract<55:48>(v3181)
  t437 = extract<47:40>(v3181)
  t438 = extract<39:32>(v3181)
  t439 = extract<31:24>(v3181)
  t440 = extract<23:16>(v3181)
  t441 = extract<15:8>(v3181)
  t442 = extract<63:56>(v3194)
  t443 = extract<55:48>(v3194)
  t444 = extract<47:40>(v3194)
  t445 = extract<39:32>(v3194)
  t446 = extract<31:24>(v3194)
  t447 = extract<23:16>(v3194)
  t448 = extract<15:8>(v3194)
  t449 = extract<63:56>(v3117)
  t450 = extract<55:48>(v3117)
  t451 = extract<47:40>(v3117)
  t452 = extract<39:32>(v3117)
  t453 = extract<31:24>(v3117)
  t454 = extract<23:16>(v3117)
  t455 = extract<15:8>(v3117)
  t456 = extract<31:0>((0xfffffffffffffff7 + v3117))
  t457 = (v3600 >> 0x1f)
  t458 = (extract<31:0>(v3117) >> 0x1f)
  t459 = extract<31:0>(v3587)
  t460 = extract<63:56>((v3194 + v3937))
  t461 = extract<55:48>((v3194 + v3937))
  t462 = extract<47:40>((v3194 + v3937))
  t463 = extract<39:32>((v3194 + v3937))
  t464 = extract<31:24>((v3194 + v3937))
  t465 = extract<23:16>((v3194 + v3937))
  t466 = extract<15:8>((v3194 + v3937))
  t467 = (v3145 >> 0x1f)
  t468 = extract<31:24>(v4037)
  t469 = extract<23:16>(v4037)
  t470 = extract<15:8>(v4037)
  t471 = extract<7:0>(v4037)
  t472 = (((extract<7:0>(v3611) ^ (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603))))) & extract<7:0>(v3611)) ^ (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603)))))
  t473 = extract<31:0>(v4086)
  t474 = ((((extract<7:0>(v3611) ^ (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603))))) & extract<7:0>(v3611)) ^ (((v4057 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3611) ^ extract<7:0>(v3603)) & extract<7:0>(v3611)) ^ extract<7:0>(v3603))))) | extract<7:0>(v4037))
  t475 = zext<?>(v4107)
  t476 = extract<63:56>(v4305)
  t477 = extract<55:48>(v4305)
  t478 = extract<47:40>(v4305)
  t479 = extract<39:32>(v4305)
  t480 = extract<31:24>(v4305)
  t481 = extract<23:16>(v4305)
  t482 = extract<15:8>(v4305)
  t483 = extract<63:56>(v4389)
  t484 = extract<55:48>(v4389)
  t485 = extract<47:40>(v4389)
  t486 = extract<39:32>(v4389)
  t487 = extract<31:24>(v4389)
  t488 = extract<23:16>(v4389)
  t489 = extract<15:8>(v4389)
  t490 = extract<63:56>(v4556)
  t491 = extract<55:48>(v4556)
  t492 = extract<47:40>(v4556)
  t493 = extract<39:32>(v4556)
  t494 = extract<31:24>(v4556)
  t495 = extract<23:16>(v4556)
  t496 = extract<15:8>(v4556)
  t497 = extract<63:56>(v4496)
  t498 = extract<55:48>(v4496)
  t499 = extract<47:40>(v4496)
  t500 = extract<39:32>(v4496)
  t501 = extract<31:24>(v4108)
  t502 = extract<23:16>(v4108)
  t503 = extract<15:8>(v4108)
  t504 = extract<63:56>(v4750)
  t505 = extract<55:48>(v4750)
  t506 = extract<47:40>(v4750)
  t507 = extract<39:32>(v4750)
  t508 = extract<31:24>(v4750)
  t509 = extract<23:16>(v4750)
  t510 = extract<15:8>(v4750)
  t511 = extract<63:56>(v5005)
  t512 = extract<55:48>(v5005)
  t513 = extract<47:40>(v5005)
  t514 = extract<39:32>(v5005)
  t515 = extract<31:24>(v5005)
  t516 = extract<23:16>(v5005)
  t517 = extract<15:8>(v5005)
  t518 = (v4107 & 0x1)
  t519 = zext<?>(v5855)
  t520 = extract<63:56>(v5857)
  t521 = extract<55:48>(v5857)
  t522 = extract<47:40>(v5857)
  t523 = extract<39:32>(v5857)
  t524 = extract<31:24>(v5856)
  t525 = extract<23:16>(v5856)
  t526 = extract<15:8>(v5856)
  t527 = extract<63:56>(v5890)
  t528 = extract<55:48>(v5890)
  t529 = extract<47:40>(v5890)
  t530 = extract<39:32>(v5890)
  t531 = extract<31:24>(v5890)
  t532 = extract<23:16>(v5890)
  t533 = extract<15:8>(v5890)
  t534 = extract<63:56>(v5914)
  t535 = extract<55:48>(v5914)
  t536 = extract<47:40>(v5914)
  t537 = extract<39:32>(v5914)
  t538 = extract<31:24>(v5914)
  t539 = extract<23:16>(v5914)
  t540 = extract<15:8>(v5914)
  t541 = ((v5919 == 1) ? 0x1 : 0x0)
  t542 = extract<63:56>(v5998)
  t543 = extract<55:48>(v5998)
  t544 = extract<47:40>(v5998)
  t545 = extract<39:32>(v5998)
  t546 = extract<31:24>(v5998)
  t547 = extract<23:16>(v5998)
  t548 = extract<15:8>(v5998)
  t549 = ((v6003 == 1) ? 0x1 : 0x0)
  t550 = extract<63:56>(v6090)
  t551 = extract<55:48>(v6090)
  t552 = extract<47:40>(v6090)
  t553 = extract<39:32>(v6090)
  t554 = extract<31:24>(v6090)
  t555 = extract<23:16>(v6090)
  t556 = extract<15:8>(v6090)
  t557 = ((v6095 == 1) ? 0x1 : 0x0)
  t558 = ((((v6003 == 1) ? 0x1 : 0x0) & ((v5919 == 1) ? 0x1 : 0x0)) & ((v6095 == 1) ? 0x1 : 0x0))
  t559 = zext<?>(v6235)
  t560 = (v6236 & 0x1)
  t561 = extract<63:56>(v6240)
  t562 = extract<55:48>(v6240)
  t563 = extract<47:40>(v6240)
  t564 = extract<39:32>(v6240)
  t565 = extract<31:24>(v6239)
  t566 = extract<23:16>(v6239)
  t567 = extract<15:8>(v6239)
  t568 = extract<63:56>(v6262)
  t569 = extract<55:48>(v6262)
  t570 = extract<47:40>(v6262)
  t571 = extract<39:32>(v6262)
  t572 = extract<31:24>(v6262)
  t573 = extract<23:16>(v6262)
  t574 = extract<15:8>(v6262)
  t575 = extract<63:56>(v6835)
  t576 = extract<55:48>(v6835)
  t577 = extract<47:40>(v6835)
  t578 = extract<39:32>(v6835)
  t579 = extract<31:24>(v6835)
  t580 = extract<23:16>(v6835)
  t581 = extract<15:8>(v6835)
  t582 = extract<31:0>(v6933)
  t583 = (v6944 & 0x3b745dbb)
  t584 = (extract<31:0>(v7001) & 0x7fd0b1b2)
  t585 = (v7016 - v6965)
  t586 = (extract<31:0>(v7038) | v7008)
  t587 = (v6965 - v6937)
  t588 = (extract<31:0>(v6992) + zext<?>(v7050))
  t589 = (v7056 - v7040)
  t590 = (v7065 + 0x3fe858d9)
  t591 = (v7159 & 0x345d13)
  t592 = (v7162 + v7162)
  t593 = extract<31:0>((v6933 + v7157))
  t594 = (v7179 & 0xffffff)
  t595 = -(v7170)
  t596 = extract<31:0>((v6933 + v7193))
  t597 = (v7201 + 0x345d13)
  t598 = (v7204 & 0xffffff)
  t599 = (extract<31:0>(v7232) & 0xffaf19c2)
  t600 = (v7184 - 0x345d13)
  t601 = (v7213 - v7184)
  t602 = (extract<31:0>(v7223) + extract<31:0>(v7262))
  t603 = extract<31:0>((v7282 + v7290))
  t604 = (v7292 & 0xffffff)
  t605 = (v7292 - v7239)
  t606 = (v7305 - extract<31:0>(v7279))
  t607 = (0xffffff & v7314)
  t608 = (extract<31:0>(v7354) & 0x69f2)
  t609 = (v7297 - 0x578ce1)
  t610 = (v7281 & 0xffffff)
  t611 = (extract<31:0>(v7400) & extract<31:0>(v7262))
  t612 = (v7402 | extract<31:0>(v7384))
  t613 = (v7239 | extract<31:0>(v7279))
  t614 = -(v7418)
  t615 = (v7426 & 0xffffff)
  t616 = (extract<31:0>(v7449) & extract<31:0>(v7279))
  t617 = (v7323 - v7297)
  t618 = (extract<31:0>(v7474) | v7451)
  t619 = (v7493 | v7361)
  t620 = (v7410 + extract<31:0>(v7347))
  t621 = (v7509 - v7501)
  t622 = (v7518 + 0xffffb4f9)
  t623 = extract<63:56>(v7836)
  t624 = extract<55:48>(v7836)
  t625 = extract<47:40>(v7836)
  t626 = extract<39:32>(v7836)
  t627 = extract<31:24>(v7836)
  t628 = extract<23:16>(v7836)
  t629 = extract<15:8>(v7836)
  t630 = extract<63:56>(v7696)
  t631 = extract<55:48>(v7696)
  t632 = extract<47:40>(v7696)
  t633 = extract<39:32>(v7696)
  t634 = extract<31:24>(v7696)
  t635 = extract<23:16>(v7696)
  t636 = extract<15:8>(v7696)
  t637 = (v5855 | 0xee)
  t638 = zext<?>(v7895)
  t639 = ((v7832 == 0) ? 0x1 : 0x0)
  t640 = zext<?>(v7899)
  t641 = (v7900 & v7896)
  t642 = extract<63:56>(v7924)
  t643 = extract<55:48>(v7924)
  t644 = extract<47:40>(v7924)
  t645 = extract<39:32>(v7924)
  t646 = extract<31:24>(v7924)
  t647 = extract<23:16>(v7924)
  t648 = extract<15:8>(v7924)
  t649 = extract<63:56>(v7957)
  t650 = extract<55:48>(v7957)
  t651 = extract<47:40>(v7957)
  t652 = extract<39:32>(v7957)
  t653 = extract<31:24>(v7957)
  t654 = extract<23:16>(v7957)
  t655 = extract<15:8>(v7957)
  t656 = extract<63:56>(v8039)
  t657 = extract<55:48>(v8039)
  t658 = extract<47:40>(v8039)
  t659 = extract<39:32>(v8039)
  t660 = extract<31:24>(v8039)
  t661 = extract<23:16>(v8039)
  t662 = extract<15:8>(v8039)
  t663 = extract<63:56>(v8225)
  t664 = extract<55:48>(v8225)
  t665 = extract<47:40>(v8225)
  t666 = extract<39:32>(v8225)
  t667 = extract<31:24>(v8225)
  t668 = extract<23:16>(v8225)
  t669 = extract<15:8>(v8225)
  t670 = extract<63:56>(v8256)
  t671 = extract<55:48>(v8256)
  t672 = extract<47:40>(v8256)
  t673 = extract<39:32>(v8256)
  t674 = extract<31:24>(v8256)
  t675 = extract<23:16>(v8256)
  t676 = extract<15:8>(v8256)
  t677 = extract<63:56>(v8287)
  t678 = extract<55:48>(v8287)
  t679 = extract<47:40>(v8287)
  t680 = extract<39:32>(v8287)
  t681 = extract<31:24>(v8287)
  t682 = extract<23:16>(v8287)
  t683 = extract<15:8>(v8287)
  t684 = extract<63:56>(v8348)
  t685 = extract<55:48>(v8348)
  t686 = extract<47:40>(v8348)
  t687 = extract<39:32>(v8348)
  t688 = extract<31:24>(v8348)
  t689 = extract<23:16>(v8348)
  t690 = extract<15:8>(v8348)
  t691 = ((((v5919 == 1) ? 0x1 : 0x0) & ((v6095 == 1) ? 0x1 : 0x0)) & ((v6003 == 1) ? 0x1 : 0x0))
  t692 = zext<?>(v8518)
  t693 = (v8519 & 0x1)
  t694 = (v8522 | 0x1)
  t695 = zext<?>(v8545)
  t696 = (v8546 | v4037)
  t697 = (v8549 & 0x1)
  t698 = (v8557 | v8537)
  t699 = extract<63:56>(v8598)
  t700 = extract<55:48>(v8598)
  t701 = extract<47:40>(v8598)
  t702 = extract<39:32>(v8598)
  t703 = extract<31:24>(v8598)
  t704 = extract<23:16>(v8598)
  t705 = extract<15:8>(v8598)
  t706 = extract<63:56>(v8590)
  t707 = extract<55:48>(v8590)
  t708 = extract<47:40>(v8590)
  t709 = extract<39:32>(v8590)
  t710 = extract<31:24>(v8590)
  t711 = extract<23:16>(v8590)
  t712 = extract<15:8>(v8590)
  t713 = extract<63:56>(v8780)
  t714 = extract<55:48>(v8780)
  t715 = extract<47:40>(v8780)
  t716 = extract<39:32>(v8780)
  t717 = extract<31:24>(v8780)
  t718 = extract<23:16>(v8780)
  t719 = extract<15:8>(v8780)
  t720 = concat(v8607, v8608, v8609, v8610, v8611, v8612, v8613, v8614, v8618, v8619, v8620, v8621, v8622, v8623, v8624, v8625)
  t721 = extract<63:56>(v9059)
  t722 = extract<55:48>(v9059)
  t723 = extract<47:40>(v9059)
  t724 = extract<39:32>(v9059)
  t725 = extract<31:24>(v9059)
  t726 = extract<23:16>(v9059)
  t727 = extract<15:8>(v9059)
  t728 = extract<63:56>(v9089)
  t729 = extract<55:48>(v9089)
  t730 = extract<47:40>(v9089)
  t731 = extract<39:32>(v9089)
  t732 = extract<31:24>(v9089)
  t733 = extract<23:16>(v9089)
  t734 = extract<15:8>(v9089)
  t735 = extract<7:0>(v9231)
  t736 = (0x2 * extract<7:0>(v9231))
  t737 = (0x3 * extract<7:0>(v9231))
  t738 = (0x4 * extract<7:0>(v9231))
  t739 = (0x5 * extract<7:0>(v9231))
  t740 = (0x6 * extract<7:0>(v9231))
  t741 = (0x7 * extract<7:0>(v9231))
  t742 = (0x8 * extract<7:0>(v9231))
  t743 = (0x9 * extract<7:0>(v9231))
  t744 = (0xa * extract<7:0>(v9231))
  t745 = (0xb * extract<7:0>(v9231))
  t746 = (0xc * extract<7:0>(v9231))
  t747 = (0xd * extract<7:0>(v9231))
  t748 = (0xe * extract<7:0>(v9231))
  t749 = (0xf * extract<7:0>(v9231))
  t750 = (0x10 * extract<7:0>(v9231))
  t751 = (0x11 * extract<7:0>(v9231))
  t752 = (0x12 * extract<7:0>(v9231))
  t753 = (0x13 * extract<7:0>(v9231))
  t754 = (0x14 * extract<7:0>(v9231))
  t755 = (0x15 * extract<7:0>(v9231))
  t756 = (0x16 * extract<7:0>(v9231))
  t757 = (0x17 * extract<7:0>(v9231))
  t758 = (0x18 * extract<7:0>(v9231))
  t759 = (0x19 * extract<7:0>(v9231))
  t760 = (0x1a * extract<7:0>(v9231))
  t761 = (0x1b * extract<7:0>(v9231))
  t762 = (0x1c * extract<7:0>(v9231))
  t763 = (0x1d * extract<7:0>(v9231))
  t764 = (0x1e * extract<7:0>(v9231))
  t765 = (0x1f * extract<7:0>(v9231))
  t766 = (0x20 * extract<7:0>(v9231))
  t767 = (0x21 * extract<7:0>(v9231))
  t768 = (0x22 * extract<7:0>(v9231))
  t769 = (0x23 * extract<7:0>(v9231))
  t770 = (0x24 * extract<7:0>(v9231))
  t771 = (0x25 * extract<7:0>(v9231))
  t772 = (0x26 * extract<7:0>(v9231))
  t773 = (0x27 * extract<7:0>(v9231))
  t774 = (0x28 * extract<7:0>(v9231))
  t775 = (0x29 * extract<7:0>(v9231))
  t776 = (0x2a * extract<7:0>(v9231))
  t777 = (0x2b * extract<7:0>(v9231))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400deb68: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142729c3e: mov rbp, rsp
    rbp = v2770;

    // 0x142729c48: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142729c50: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142729c5f: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x142729ccc: mov rbx, rdx
    rbx = v2897;

    // 0x142729ccf: sub rsi, r8
    rsi = v2905;

    // 0x142729cd2: imul rsi, r9
    rsi = v2915;

    // 0x142729cd6: mov r11, r9
    r11 = v2893;

    // 0x142729cdc: add rcx, r8
    rcx = v2929;

    // 0x142729d25: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x142729d30: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142729d48: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142729d54: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142729d63: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142729d72: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142729d81: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x142729d89: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x142729d98: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142729da7: mov edx, dword ptr [r12 + 0x158]
    rdx = t1;

    // 0x142729dd0: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142729ddf: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142729e28: mov rsi, rbx
    rsi = v2913;

    // 0x142729e2e: sub rsi, r8
    rsi = v3270;

    // 0x142729e48: add rcx, r8
    rcx = v3307;

    // 0x142729e4f: imul r9, r11
    r9 = v3288;

    // 0x142729e9a: mov rsi, rbx
    rsi = v2913;

    // 0x142729ea4: sub rsi, r8
    rsi = v3431;

    // 0x142729eb7: add rcx, r8
    rcx = v3457;

    // 0x142729eba: imul r9, r11
    r9 = v3449;

    // 0x142729efe: mov rcx, rbx
    rcx = v2913;

    // 0x142729f04: mov r8, rdx
    r8 = v3508;

    // 0x142729f0b: sub rcx, rsi
    rcx = v3548;

    // 0x142729f1b: mov rax, r10
    rax = v3117;

    // 0x142729f25: lea ebx, [r10 - 9]
    rbx = t2;

    // 0x142729f29: shr ebx, 0x1f
    rbx = t3;

    // 0x142729f2c: shr r10d, 0x1f
    r10 = t4;

    // 0x142729f30: mov r11d, r10d
    r11 = t4;

    // 0x142729f33: xor r11b, bl
    r11 = t5;

    // 0x142729f36: mov eax, eax
    rax = t6;

    // 0x142729f49: mov r13, rax
    r13 = v3629;

    // 0x142729f4c: xor r13, r12
    r13 = t7;

    // 0x142729f4f: imul r13, r12
    r13 = t8;

    // 0x142729f53: mov rcx, r13
    rcx = v3653;

    // 0x142729f56: shr rcx, 0x3c
    rcx = t9;

    // 0x142729f5a: mov r15, r13
    r15 = v3653;

    // 0x142729f5d: shr r15, 0x20
    r15 = t10;

    // 0x142729f61: shr r15, cl
    r15 = t11;

    // 0x142729f64: and r11b, r10b
    r11 = t12;

    // 0x142729f67: xor r11b, bl
    r11 = t13;

    // 0x142729f6a: xor r15, r13
    r15 = t14;

    // 0x142729f6d: imul r15, r12
    r15 = t15;

    // 0x142729f7b: mov r13, rax
    r13 = v3629;

    // 0x142729f7e: xor r13, rbx
    r13 = t16;

    // 0x142729f81: imul r13, rbx
    r13 = t17;

    // 0x142729f85: mov rcx, r13
    rcx = v3718;

    // 0x142729f88: shr rcx, 0x3c
    rcx = t18;

    // 0x142729f8c: mov r12, r13
    r12 = v3718;

    // 0x142729f8f: shr r12, 0x20
    r12 = t19;

    // 0x142729f93: shr r12, cl
    r12 = t20;

    // 0x142729f96: xor r12, r13
    r12 = t21;

    // 0x142729f99: imul r12, rbx
    r12 = t22;

    // 0x142729f9d: xor r12, r15
    r12 = t23;

    // 0x142729faa: mov r14, rax
    r14 = v3629;

    // 0x142729fad: xor r14, r13
    r14 = t24;

    // 0x142729fb0: imul r14, r13
    r14 = t25;

    // 0x142729fb4: mov rcx, r14
    rcx = v3776;

    // 0x142729fb7: shr rcx, 0x3c
    rcx = t26;

    // 0x142729fbb: mov rbx, r14
    rbx = v3776;

    // 0x142729fbe: shr rbx, 0x20
    rbx = t27;

    // 0x142729fc2: shr rbx, cl
    rbx = t28;

    // 0x142729fcf: xor rdx, r12
    rdx = t29;

    // 0x142729fd2: xor rbx, r14
    rbx = t30;

    // 0x142729fd5: imul rbx, r13
    rbx = t31;

    // 0x142729fd9: xor rbx, r15
    rbx = t32;

    // 0x142729fe6: xor rax, r14
    rax = t33;

    // 0x142729fe9: imul rax, r14
    rax = t34;

    // 0x142729fed: mov rcx, rax
    rcx = v3841;

    // 0x142729ff0: shr rcx, 0x3c
    rcx = t35;

    // 0x142729ff4: mov r12, rax
    r12 = v3841;

    // 0x142729ff7: shr r12, 0x20
    r12 = t36;

    // 0x142729ffb: shr r12, cl
    r12 = t37;

    // 0x14272a008: xor r13, rbx
    r13 = t38;

    // 0x14272a00b: or r13, rdx
    r13 = t39;

    // 0x14272a00e: xor r12, rax
    r12 = t40;

    // 0x14272a011: imul r12, r14
    r12 = t41;

    // 0x14272a015: xor r12, r15
    r12 = t42;

    // 0x14272a022: xor rax, r12
    rax = t43;

    // 0x14272a02f: mov r12, rdi
    r12 = v2807;

    // 0x14272a054: imul r9, qword ptr [rbp - 0x50]
    r9 = v3579;

    // 0x14272a063: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2792;

    // 0x14272a074: add rsi, rcx
    rsi = v3989;

    // 0x14272a091: mov edx, dword ptr [rbp - 0x14]
    rdx = t1;

    // 0x14272a094: shr edx, 0x1f
    rdx = t44;

    // 0x14272a09a: or rax, r13
    rax = t45;

    // 0x14272a09d: not r11b
    r11 = t46;

    // 0x14272a0a0: setne al
    rax = t47;

    // 0x14272a0a3: and al, r11b
    rax = t48;

    // 0x14272a0a6: mov ebx, r10d
    rbx = t4;

    // 0x14272a0a9: xor bl, al
    rbx = t49;

    // 0x14272a0ab: and bl, r10b
    rbx = t50;

    // 0x14272a0ae: xor bl, al
    rbx = t51;

    // 0x14272a0b3: mov eax, ebx
    rax = t52;

    // 0x14272a0b5: or al, dl
    rax = t53;

    // 0x14272a0b7: movzx ecx, al
    rcx = t54;

    // 0x14272a0ba: mov r8, qword ptr [rbp - 0x10]
    r8 = v2827;

    // 0x14272a0c2: imul rax, rcx
    rax = t55;

    // 0x14272a0e7: mov r13, qword ptr [rbp - 0x80]
    r13 = v2913;

    // 0x14272a0ee: sub r15, rax
    r15 = t56;

    // 0x14272a0f4: add r14, rax
    r14 = t57;

    // 0x14272a0f7: mov al, byte ptr [rbp - 1]
    rax = t58;

    // 0x14272a0fa: or al, r10b
    rax = t59;

    // 0x14272a100: imul r15, rsi
    r15 = v4178;

    // 0x14272a104: add r14, r15
    r14 = t60;

    // 0x14272a136: mov r10, r8
    r10 = v4111;

    // 0x14272a13d: mov r8, rcx
    r8 = v4109;

    // 0x14272a140: imul rdx, rcx
    rdx = t61;

    // 0x14272a147: sub rax, rdx
    rax = t62;

    // 0x14272a14d: add r11, rdx
    r11 = t63;

    // 0x14272a150: imul rax, rsi
    rax = v4277;

    // 0x14272a154: add r11, rax
    r11 = t64;

    // 0x14272a179: imul rdx, r8
    rdx = t65;

    // 0x14272a17d: mov rbx, r8
    rbx = v4263;

    // 0x14272a183: sub rax, rdx
    rax = t66;

    // 0x14272a186: imul rax, rsi
    rax = v4359;

    // 0x14272a18d: mov r8, rdi
    r8 = v3979;

    // 0x14272a190: add rcx, rdx
    rcx = t67;

    // 0x14272a193: add rcx, rax
    rcx = t68;

    // 0x14272a1a7: mov rdx, r10
    rdx = v4259;

    // 0x14272a1c7: mov rdi, r12
    rdi = v3915;

    // 0x14272a1db: mov r15, qword ptr [rbp - 0x98]
    r15 = v2818;

    // 0x14272a1e6: add rcx, rdx
    rcx = v4439;

    // 0x14272a1f9: imul r9, rbx
    r9 = t69;

    // 0x14272a1fd: mov r12, rbx
    r12 = v4349;

    // 0x14272a200: add r11, r9
    r11 = t70;

    // 0x14272a206: sub rsi, rdx
    rsi = v4506;

    // 0x14272a209: imul r11, qword ptr [rbp - 0x50]
    r11 = v4498;

    // 0x14272a20e: sub rsi, r11
    rsi = t71;

    // 0x14272a214: add rcx, r11
    rcx = t72;

    // 0x14272a217: mov r14, qword ptr [rbp - 0x90]
    r14 = v4136;

    // 0x14272a21e: imul rsi, r14
    rsi = v4526;

    // 0x14272a222: add rcx, rsi
    rcx = t73;

    // 0x14272a236: mov rax, r10
    rax = v4259;

    // 0x14272a249: mov rbx, r8
    rbx = v4379;

    // 0x14272a274: mov r9, r15
    r9 = v4460;

    // 0x14272a27b: add rcx, rdx
    rcx = v4618;

    // 0x14272a295: imul r11, r12
    r11 = t74;

    // 0x14272a299: add r15, r11
    r15 = t75;

    // 0x14272a29f: sub rax, rdx
    rax = v4700;

    // 0x14272a2a2: mov r13, qword ptr [rbp - 0x50]
    r13 = v2927;

    // 0x14272a2a6: imul r15, r13
    r15 = v4692;

    // 0x14272a2aa: sub rax, r15
    rax = t76;

    // 0x14272a2b0: add rcx, r15
    rcx = t77;

    // 0x14272a2b3: imul rax, r14
    rax = v4722;

    // 0x14272a2b7: add rcx, rax
    rcx = t78;

    // 0x14272a2e8: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3091;

    // 0x14272a2ff: imul rsi, r13
    rsi = v4797;

    // 0x14272a324: mov rsi, rdi
    rsi = v4446;

    // 0x14272a344: mov rdi, r9
    rdi = v4637;

    // 0x14272a34b: add rcx, rax
    rcx = v4850;

    // 0x14272a351: mov r9, rcx
    r9 = v4902;

    // 0x14272a361: imul rdx, r12
    rdx = t79;

    // 0x14272a365: add rax, rdx
    rax = t80;

    // 0x14272a368: imul rax, r13
    rax = v4934;

    // 0x14272a379: mov rcx, rsi
    rcx = v4866;

    // 0x14272a37f: sub rdx, rax
    rdx = t81;

    // 0x14272a38c: add rsi, rdx
    rsi = t82;

    // 0x14272a392: add r9, rax
    r9 = t83;

    // 0x14272a395: imul rsi, r14
    rsi = v4975;

    // 0x14272a399: mov r12, r14
    r12 = v4550;

    // 0x14272a39c: add r9, rsi
    r9 = t84;

    // 0x14272a3a6: mov r15, qword ptr [rbp - 0x28]
    r15 = v3917;

    // 0x14272a3aa: mov rax, r15
    rax = v5024;

    // 0x14272a3b0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3508;

    // 0x14272a3c4: mov rax, r11
    rax = v4805;

    // 0x14272a3d1: mov rbx, rdi
    rbx = v4896;

    // 0x14272a3e4: sub rdx, r9
    rdx = v5089;

    // 0x14272a404: imul rsi, r13
    rsi = v5107;

    // 0x14272a408: sub rdx, r9
    rdx = v5124;

    // 0x14272a41b: add r9, qword ptr [rbp - 0x20]
    r9 = v3989;

    // 0x14272a422: mov r10, r9
    r10 = v5170;

    // 0x14272a425: mov r14, rcx
    r14 = v4955;

    // 0x14272a42e: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4227;

    // 0x14272a43f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2794;

    // 0x14272a446: mov rdx, r8
    rdx = v5217;

    // 0x14272a453: xor rdx, rdi
    rdx = v5221;

    // 0x14272a45a: mov rcx, rdx
    rcx = v5230;

    // 0x14272a461: mov rsi, rdx
    rsi = v5230;

    // 0x14272a46b: imul rax, r12
    rax = v5154;

    // 0x14272a480: mov rdx, r8
    rdx = v5217;

    // 0x14272a48d: xor rdx, rdi
    rdx = v5295;

    // 0x14272a494: mov rcx, rdx
    rcx = v5304;

    // 0x14272a49b: mov rax, rdx
    rax = v5304;

    // 0x14272a4af: mov rdi, r8
    rdi = v5217;

    // 0x14272a4b2: mov r12, r8
    r12 = v5217;

    // 0x14272a4bf: xor rdi, r8
    rdi = v5355;

    // 0x14272a4c6: mov rcx, rdi
    rcx = v5364;

    // 0x14272a4cd: mov r11, rdi
    r11 = v5364;

    // 0x14272a4eb: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3937;

    // 0x14272a4f6: imul rsi, r13
    rsi = v5416;

    // 0x14272a52d: mov rsi, r12
    rsi = v5353;

    // 0x14272a53a: xor rsi, rdi
    rsi = v5487;

    // 0x14272a541: mov rcx, rsi
    rcx = v5496;

    // 0x14272a548: mov r8, rsi
    r8 = v5496;

    // 0x14272a571: mov rsi, r12
    rsi = v5353;

    // 0x14272a57e: xor rsi, rdi
    rsi = v5561;

    // 0x14272a585: mov rcx, rsi
    rcx = v5570;

    // 0x14272a58c: mov r8, rsi
    r8 = v5570;

    // 0x14272a5d8: sub rdi, rdx
    rdi = v5671;

    // 0x14272a5df: add rdi, rdx
    rdi = v5667;

    // 0x14272a5ec: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3078;

    // 0x14272a5f3: mov rsi, rbx
    rsi = v5695;

    // 0x14272a5f6: xor rsi, rdx
    rsi = t85;

    // 0x14272a5f9: imul rsi, rdx
    rsi = t86;

    // 0x14272a5fd: mov rcx, rsi
    rcx = v5706;

    // 0x14272a600: shr rcx, 0x3c
    rcx = t87;

    // 0x14272a604: mov rax, rsi
    rax = v5706;

    // 0x14272a607: shr rax, 0x20
    rax = t88;

    // 0x14272a60b: shr rax, cl
    rax = t89;

    // 0x14272a618: mov r11, rbx
    r11 = v5695;

    // 0x14272a61b: mov r10, rbx
    r10 = v5695;

    // 0x14272a61e: xor r11, r8
    r11 = t90;

    // 0x14272a621: imul r11, r8
    r11 = t91;

    // 0x14272a625: mov rcx, r11
    rcx = v5748;

    // 0x14272a628: shr rcx, 0x3c
    rcx = t92;

    // 0x14272a62c: mov rbx, r11
    rbx = v5748;

    // 0x14272a62f: shr rbx, 0x20
    rbx = t93;

    // 0x14272a633: shr rbx, cl
    rbx = t94;

    // 0x14272a636: xor rax, rsi
    rax = t95;

    // 0x14272a639: imul rax, rdx
    rax = t96;

    // 0x14272a63d: xor rbx, r11
    rbx = t97;

    // 0x14272a640: imul rbx, r8
    rbx = t98;

    // 0x14272a644: mov rdx, r14
    rdx = v5180;

    // 0x14272a64e: mov r9, r13
    r9 = v4716;

    // 0x14272a662: sub r8, rdi
    r8 = v5832;

    // 0x14272a665: imul r8, rdx
    r8 = v5834;

    // 0x14272a669: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4496;

    // 0x14272a66d: and dl, r9b
    rdx = t99;

    // 0x14272a670: movzx ecx, dl
    rcx = t100;

    // 0x14272a677: lea rdx, [rdi + r8]
    rdx = v5842;

    // 0x14272a68b: imul rsi, rcx
    rsi = t101;

    // 0x14272a693: xor rbx, rax
    rbx = t102;

    // 0x14272a6a0: xor rcx, rbx
    rcx = t103;

    // 0x14272a6aa: sete r13b
    r13 = t104;

    // 0x14272a6bc: mov rbx, r10
    rbx = v5739;

    // 0x14272a6bf: xor rbx, r11
    rbx = t105;

    // 0x14272a6c2: imul rbx, r11
    rbx = t106;

    // 0x14272a6c6: mov rcx, rbx
    rcx = v5949;

    // 0x14272a6c9: shr rcx, 0x3c
    rcx = t107;

    // 0x14272a6cd: mov r15, rbx
    r15 = v5949;

    // 0x14272a6d0: shr r15, 0x20
    r15 = t108;

    // 0x14272a6d4: shr r15, cl
    r15 = t109;

    // 0x14272a6d7: xor r15, rbx
    r15 = t110;

    // 0x14272a6da: imul r15, r11
    r15 = t111;

    // 0x14272a6de: xor r15, rax
    r15 = t112;

    // 0x14272a6eb: xor rcx, r15
    rcx = t113;

    // 0x14272a6f5: sete sil
    rsi = t114;

    // 0x14272a707: mov r15, r10
    r15 = v5739;

    // 0x14272a70a: mov r14, r10
    r14 = v5739;

    // 0x14272a70d: xor r15, rbx
    r15 = t115;

    // 0x14272a710: imul r15, rbx
    r15 = t116;

    // 0x14272a714: mov rcx, r15
    rcx = v6035;

    // 0x14272a717: shr rcx, 0x3c
    rcx = t117;

    // 0x14272a71b: mov r12, r15
    r12 = v6035;

    // 0x14272a71e: shr r12, 0x20
    r12 = t118;

    // 0x14272a722: shr r12, cl
    r12 = t119;

    // 0x14272a72f: mov r11, qword ptr [rbp - 0x30]
    r11 = v4305;

    // 0x14272a737: xor r12, r15
    r12 = t120;

    // 0x14272a73a: imul r12, rbx
    r12 = t121;

    // 0x14272a73e: xor r12, rax
    r12 = t122;

    // 0x14272a74b: xor rcx, r12
    rcx = t123;

    // 0x14272a755: sete r12b
    r12 = t124;

    // 0x14272a767: xor r14, rbx
    r14 = t125;

    // 0x14272a76a: imul r14, rbx
    r14 = t126;

    // 0x14272a76e: mov rcx, r14
    rcx = v6123;

    // 0x14272a771: shr rcx, 0x3c
    rcx = t127;

    // 0x14272a775: mov r15, r14
    r15 = v6123;

    // 0x14272a778: shr r15, 0x20
    r15 = t128;

    // 0x14272a77c: shr r15, cl
    r15 = t129;

    // 0x14272a789: mov r10, qword ptr [rbp - 0x38]
    r10 = v4389;

    // 0x14272a791: xor r15, r14
    r15 = t130;

    // 0x14272a794: imul r15, rbx
    r15 = t131;

    // 0x14272a798: xor r15, rax
    r15 = t132;

    // 0x14272a79b: sub r15, rdi
    r15 = v6178;

    // 0x14272a79e: sub r15, r8
    r15 = t133;

    // 0x14272a7a1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5890;

    // 0x14272a7a5: sub r15, rcx
    r15 = t134;

    // 0x14272a7b2: add r14, r15
    r14 = t135;

    // 0x14272a7b5: and sil, r13b
    rsi = t136;

    // 0x14272a7b8: and sil, r12b
    rsi = t137;

    // 0x14272a7bb: movzx eax, sil
    rax = t138;

    // 0x14272a7bf: and eax, r9d
    rax = t139;

    // 0x14272a7c6: imul r14, rax
    r14 = t140;

    // 0x14272a7ca: lea rax, [rcx + r14]
    rax = t141;

    // 0x14272a7d2: sub rdx, rax
    rdx = t142;

    // 0x14272a7df: add rax, rdx
    rax = t143;

    // 0x14272a7ec: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3052;

    // 0x14272a7f3: mov rbx, r13
    rbx = v6295;

    // 0x14272a7fd: mov rcx, rbx
    rcx = v6306;

    // 0x14272a804: mov rdx, rbx
    rdx = v6306;

    // 0x14272a818: mov r12, r13
    r12 = v6295;

    // 0x14272a81b: mov r9, r13
    r9 = v6295;

    // 0x14272a825: mov rcx, r12
    rcx = v6348;

    // 0x14272a82c: mov r13, r12
    r13 = v6348;

    // 0x14272a844: mov r12, qword ptr [rbp - 0x90]
    r12 = v4136;

    // 0x14272a85e: imul rax, rcx
    rax = v6285;

    // 0x14272a880: mov rbx, r9
    rbx = v6339;

    // 0x14272a88a: mov rcx, rbx
    rcx = v6459;

    // 0x14272a891: mov r15, rbx
    r15 = v6459;

    // 0x14272a8a5: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4556;

    // 0x14272a8a9: mov r10, qword ptr [rbp - 0x60]
    r10 = v5443;

    // 0x14272a8da: mov r11, r9
    r11 = v6339;

    // 0x14272a8dd: mov rsi, r9
    rsi = v6339;

    // 0x14272a8e7: mov rcx, r11
    rcx = v6552;

    // 0x14272a8ee: mov rbx, r11
    rbx = v6552;

    // 0x14272a902: mov r9, qword ptr [rbp - 0x70]
    r9 = v4750;

    // 0x14272a906: mov r13, qword ptr [rbp - 0x68]
    r13 = v4829;

    // 0x14272a935: mov r10, rsi
    r10 = v6543;

    // 0x14272a93f: mov rcx, r10
    rcx = v6643;

    // 0x14272a946: mov rsi, r10
    rsi = v6643;

    // 0x14272a95e: mov rcx, rsi
    rcx = v6683;

    // 0x14272a961: sub rcx, rdi
    rcx = v6701;

    // 0x14272a967: sub rcx, qword ptr [rbp - 0x10]
    rcx = t144;

    // 0x14272a96b: sub rcx, r14
    rcx = t145;

    // 0x14272a96e: sub rcx, rax
    rcx = t146;

    // 0x14272a97b: add rdx, rcx
    rdx = t147;

    // 0x14272a97e: add rdi, qword ptr [rbp - 0xf0]
    rdi = v3026;

    // 0x14272a988: add rdi, qword ptr [rbp - 0x58]
    rdi = t148;

    // 0x14272a98c: add rdi, rax
    rdi = t149;

    // 0x14272a999: add rcx, rdi
    rcx = t150;

    // 0x14272a9b2: add rcx, rdx
    rcx = v6787;

    // 0x14272a9b9: mov r14, qword ptr [rbp - 0x48]
    r14 = v5649;

    // 0x14272a9bd: or r14, qword ptr [rbp - 0x98]
    r14 = v2818;

    // 0x14272a9d0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3917;

    // 0x14272a9d4: add rcx, r14
    rcx = v6878;

    // 0x14272a9d7: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x14272aa02: mov r10, r12
    r10 = v6917;

    // 0x14272aa05: imul r10, qword ptr [rbp - 0x20]
    r10 = v6925;

    // 0x14272aa14: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3078;

    // 0x14272aa1b: mov rax, r9
    rax = v6933;

    // 0x14272aa1e: and rax, rdx
    rax = t151;

    // 0x14272aa21: mov ecx, r9d
    rcx = t152;

    // 0x14272aa24: and ecx, 0x3b745dbb
    rcx = t153;

    // 0x14272aa2a: add rcx, rcx
    rcx = t154;

    // 0x14272aa2d: lea rsi, [r9 + 0x3b745dbb]
    rsi = t155;

    // 0x14272aa34: and rsi, rdx
    rsi = t156;

    // 0x14272aa37: neg rcx
    rcx = t157;

    // 0x14272aa3a: lea r8, [r9 + rcx]
    r8 = t158;

    // 0x14272aa3e: add r8, 0x3b745dbb
    r8 = t159;

    // 0x14272aa45: mov rcx, r9
    rcx = v6933;

    // 0x14272aa48: shr rcx, 0x21
    rcx = t160;

    // 0x14272aa4c: mov rdi, r9
    rdi = v6933;

    // 0x14272aa4f: shr rdi, 0x20
    rdi = t161;

    // 0x14272aa53: and edi, 0x7fd0b1b2
    rdi = t162;

    // 0x14272aa59: and r8, rdx
    r8 = t163;

    // 0x14272aa61: seta bl
    rbx = t164;

    // 0x14272aa64: or ebx, edi
    rbx = t165;

    // 0x14272aa69: adc ecx, 0
    rcx = t166;

    // 0x14272aa6c: sub ecx, ebx
    rcx = t167;

    // 0x14272aa6e: add ecx, 0x3fe858d9
    rcx = t168;

    // 0x14272aa74: shl rcx, 0x21
    rcx = t169;

    // 0x14272aa78: add r8, qword ptr [rbp - 0xa8]
    r8 = t170;

    // 0x14272aa7f: add r8, rcx
    r8 = t171;

    // 0x14272aa82: sub r8, r14
    r8 = v7098;

    // 0x14272aa89: sub r8, r10
    r8 = t172;

    // 0x14272aa8c: imul r8, qword ptr [rbp - 0x40]
    r8 = t173;

    // 0x14272aa94: sub r12, r8
    r12 = t174;

    // 0x14272aa97: imul r12, qword ptr [rbp - 0x38]
    r12 = t175;

    // 0x14272aaa1: mov ecx, r9d
    rcx = t176;

    // 0x14272aaa4: and ecx, eax
    rcx = t177;

    // 0x14272aaa6: add ecx, ecx
    rcx = t178;

    // 0x14272aaa8: lea edi, [r9 + rax]
    rdi = t179;

    // 0x14272aab2: and edi, r11d
    rdi = t180;

    // 0x14272aab5: neg ecx
    rcx = t181;

    // 0x14272aab7: lea r15d, [r9 + rcx]
    r15 = t182;

    // 0x14272aabb: add r15d, 0x345d13
    r15 = t183;

    // 0x14272aac2: and r15d, r11d
    r15 = t184;

    // 0x14272aac5: mov rdx, r9
    rdx = v6933;

    // 0x14272aac8: shr rdx, 0x18
    rdx = t185;

    // 0x14272aacc: mov r13, r9
    r13 = v6933;

    // 0x14272aacf: shr r13, 0x17
    r13 = t186;

    // 0x14272aad3: and r13d, 0xffaf19c2
    r13 = t187;

    // 0x14272aade: setb bl
    rbx = t188;

    // 0x14272aae6: seta sil
    rsi = t189;

    // 0x14272aaea: add edx, ebx
    rdx = t190;

    // 0x14272aaf1: lea r10d, [rdx + rax]
    r10 = t191;

    // 0x14272aaf5: mov edi, r10d
    rdi = t191;

    // 0x14272aaf8: and edi, r11d
    rdi = t192;

    // 0x14272aafb: sub r10d, r13d
    r10 = t193;

    // 0x14272aafe: sub r10d, esi
    r10 = t194;

    // 0x14272ab01: and r11d, r10d
    r11 = t195;

    // 0x14272ab04: shl r10, 0x18
    r10 = t196;

    // 0x14272ab08: or r15, r10
    r15 = t197;

    // 0x14272ab0b: mov r10, r9
    r10 = v6933;

    // 0x14272ab0e: shr r10, 0x30
    r10 = t198;

    // 0x14272ab12: shr r9, 0x2f
    r9 = t199;

    // 0x14272ab16: and r9d, 0x69f2
    r9 = t200;

    // 0x14272ab21: setb cl
    rcx = t201;

    // 0x14272ab2c: sete al
    rax = t202;

    // 0x14272ab2f: and eax, ebx
    rax = t203;

    // 0x14272ab31: or eax, ecx
    rax = t204;

    // 0x14272ab33: or r13d, esi
    r13 = t205;

    // 0x14272ab36: neg r13d
    r13 = t206;

    // 0x14272ab42: sete cl
    rcx = t207;

    // 0x14272ab45: and ecx, esi
    rcx = t208;

    // 0x14272ab4c: seta dl
    rdx = t209;

    // 0x14272ab59: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5005;

    // 0x14272ab60: mov r11, qword ptr [rbp - 0x120]
    r11 = v5263;

    // 0x14272ab6b: or edx, ecx
    rdx = t210;

    // 0x14272ab6d: or edx, r9d
    rdx = t211;

    // 0x14272ab70: add eax, r10d
    rax = t212;

    // 0x14272ab73: sub eax, edx
    rax = t213;

    // 0x14272ab7f: and rcx, r15
    rcx = t214;

    // 0x14272ab82: add rcx, qword ptr [rbp - 0xa8]
    rcx = t215;

    // 0x14272ab89: add eax, 0xffffb4f9
    rax = t216;

    // 0x14272ab8e: shl rax, 0x30
    rax = t217;

    // 0x14272ab92: add rcx, rax
    rcx = t218;

    // 0x14272ab95: sub rcx, r14
    rcx = v7560;

    // 0x14272ab98: mov rax, qword ptr [rbp - 0xb0]
    rax = t219;

    // 0x14272ab9f: sub rax, r14
    rax = v7576;

    // 0x14272aba2: add r14, qword ptr [rbp - 0x118]
    r14 = v5424;

    // 0x14272aba9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6927;

    // 0x14272abad: sub rcx, rdx
    rcx = t220;

    // 0x14272abb0: sub rax, rdx
    rax = t221;

    // 0x14272abb6: sub rcx, r12
    rcx = t222;

    // 0x14272abb9: sub rcx, r8
    rcx = t223;

    // 0x14272abbc: sub rax, r12
    rax = t224;

    // 0x14272abbf: sub rax, r8
    rax = t225;

    // 0x14272abc2: add r14, r8
    r14 = t226;

    // 0x14272abc5: add r14, r12
    r14 = t227;

    // 0x14272abc8: mov r13, qword ptr [rbp - 0xf8]
    r13 = v6410;

    // 0x14272abcf: imul rcx, r13
    rcx = v7628;

    // 0x14272abd3: sub rax, rcx
    rax = t228;

    // 0x14272abd6: add r14, rcx
    r14 = t229;

    // 0x14272abd9: mov r8, qword ptr [rbp - 0x58]
    r8 = v6813;

    // 0x14272abe1: add r14, rax
    r14 = v7682;

    // 0x14272abef: mov rcx, rax
    rcx = v7704;

    // 0x14272ac25: or rcx, rsi
    rcx = v7762;

    // 0x14272ac28: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6090;

    // 0x14272ac2f: or rdx, qword ptr [rbp - 0x110]
    rdx = t230;

    // 0x14272ac36: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3039;

    // 0x14272ac3d: sub rdi, rcx
    rdi = t231;

    // 0x14272ac40: mov rax, r8
    rax = v7690;

    // 0x14272ac43: or rax, r13
    rax = v7668;

    // 0x14272ac46: or rdx, qword ptr [rbp - 0x108]
    rdx = t232;

    // 0x14272ac4d: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x14272ac54: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6835;

    // 0x14272ac61: mov r9, qword ptr [rbp - 0x88]
    r9 = v5180;

    // 0x14272ac6d: setne bl
    rbx = t233;

    // 0x14272ac74: or bl, sil
    rbx = t233;

    // 0x14272ac7a: mov r15, qword ptr [rbp - 0x40]
    r15 = v5857;

    // 0x14272ac7e: mov esi, r15d
    rsi = t100;

    // 0x14272ac81: or sil, dl
    rsi = t234;

    // 0x14272ac84: movzx esi, sil
    rsi = t235;

    // 0x14272ac88: movzx edx, bl
    rdx = t236;

    // 0x14272ac8b: and edx, esi
    rdx = t237;

    // 0x14272ac8d: or rdx, rax
    rdx = t238;

    // 0x14272ac90: mov rsi, rdi
    rsi = v7810;

    // 0x14272ac93: imul rsi, rdx
    rsi = t239;

    // 0x14272ac97: add rsi, rcx
    rsi = t240;

    // 0x14272aca9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3065;

    // 0x14272acb0: imul rcx, rsi
    rcx = t241;

    // 0x14272acb8: mov r14, r8
    r14 = v7690;

    // 0x14272acbb: add rcx, rsi
    rcx = v7945;

    // 0x14272acd0: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3104;

    // 0x14272acd7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2792;

    // 0x14272acde: sub rsi, r8
    rsi = t242;

    // 0x14272ace1: sub rsi, rcx
    rsi = t243;

    // 0x14272ace4: mov rdi, rsi
    rdi = v7997;

    // 0x14272acf1: add rsi, rdi
    rsi = t244;

    // 0x14272acf4: imul rsi, rdx
    rsi = t245;

    // 0x14272ad08: add rdx, rsi
    rdx = t246;

    // 0x14272ad13: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2794;

    // 0x14272ad1a: mov rcx, r11
    rcx = v8058;

    // 0x14272ad27: add rcx, rdx
    rcx = v8062;

    // 0x14272ad2a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6856;

    // 0x14272ad32: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5199;

    // 0x14272ad39: sub rsi, rdi
    rsi = v8078;

    // 0x14272ad3c: mov rbx, rdi
    rbx = v8074;

    // 0x14272ad42: mov rdi, rsi
    rdi = v8090;

    // 0x14272ad45: mov r10, rsi
    r10 = v8090;

    // 0x14272ad48: imul rdi, qword ptr [rbp - 0x20]
    rdi = v8098;

    // 0x14272ad5a: lea rsi, [rbx + rdi]
    rsi = v8102;

    // 0x14272ad6e: sub rcx, rbx
    rcx = v8064;

    // 0x14272ad77: imul rdx, r15
    rdx = t247;

    // 0x14272ad7b: mov rbx, r15
    rbx = v7884;

    // 0x14272ad7e: sub r10, rdx
    r10 = t248;

    // 0x14272ad81: mov r15, qword ptr [rbp - 0x38]
    r15 = v6240;

    // 0x14272ad85: imul r10, r15
    r10 = t249;

    // 0x14272ad89: sub rcx, rdx
    rcx = t250;

    // 0x14272ad8c: sub rcx, r10
    rcx = t251;

    // 0x14272ad8f: imul rcx, rax
    rcx = v8187;

    // 0x14272ad93: add rdx, rsi
    rdx = t252;

    // 0x14272ad96: add rdx, r10
    rdx = t253;

    // 0x14272ada3: add rax, rdx
    rax = t254;

    // 0x14272ada6: add rax, rcx
    rax = t255;

    // 0x14272adbb: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3117;

    // 0x14272adc2: imul rax, rcx
    rax = t256;

    // 0x14272adca: add rax, rcx
    rax = v8246;

    // 0x14272addf: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3119;

    // 0x14272ade6: imul rax, rcx
    rax = t257;

    // 0x14272adee: add rax, rcx
    rax = v8277;

    // 0x14272adfc: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3132;

    // 0x14272ae03: sub rax, rdx
    rax = t258;

    // 0x14272ae06: imul rax, r13
    rax = v8310;

    // 0x14272ae14: imul rcx, rdx
    rcx = t259;

    // 0x14272ae18: add rdx, rax
    rdx = t260;

    // 0x14272ae1b: sub rcx, rax
    rcx = t261;

    // 0x14272ae22: add rcx, rdx
    rcx = v8328;

    // 0x14272ae2d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3168;

    // 0x14272ae45: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3155;

    // 0x14272ae68: mov rsi, r9
    rsi = v7860;

    // 0x14272ae71: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4136;

    // 0x14272ae7c: mov r9, qword ptr [rbp - 0x50]
    r9 = v2927;

    // 0x14272ae87: mov r8, qword ptr [rbp - 0x98]
    r8 = v2818;

    // 0x14272aea2: mov sil, byte ptr [rbp - 3]
    rsi = t104;

    // 0x14272aea6: and sil, byte ptr [rbp - 2]
    rsi = t262;

    // 0x14272aeaa: and sil, byte ptr [rbp - 4]
    rsi = t263;

    // 0x14272aeae: movzx esi, sil
    rsi = t264;

    // 0x14272aeb2: and esi, r9d
    rsi = t265;

    // 0x14272aeb5: or esi, edx
    rsi = t265;

    // 0x14272aeb7: or esi, eax
    rsi = t266;

    // 0x14272aeb9: movzx eax, byte ptr [rbp - 6]
    rax = t267;

    // 0x14272aebd: or eax, dword ptr [rbp - 0x14]
    rax = t268;

    // 0x14272aec0: and eax, r9d
    rax = t269;

    // 0x14272aec3: or eax, esi
    rax = t270;

    // 0x14272aec9: mul rcx
    rax = t271;
    rdx = t272;

    // 0x14272aecc: add rdx, rdi
    rdx = v8578;

    // 0x14272aecf: add rax, qword ptr [rbp - 0x180]
    rax = t273;

    // 0x14272aed6: adc rdx, qword ptr [rbp - 0x188]
    rdx = t274;

    // 0x14272aeed: mov rdi, r15
    rdi = v8173;

    // 0x14272aef0: or rdi, rbx
    rdi = t275;

    // 0x14272aefd: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5649;

    // 0x14272af0f: add rax, rcx
    rax = v8645;

    // 0x14272af16: mov r11, r8
    r11 = v8473;

    // 0x14272af19: sub rcx, rax
    rcx = v8641;

    // 0x14272af26: add rdx, rcx
    rdx = v8669;

    // 0x14272af29: mov r8, qword ptr [rbp - 0x20]
    r8 = v5814;

    // 0x14272af2d: imul rdx, r8
    rdx = v8671;

    // 0x14272af41: imul rsi, rdi
    rsi = t276;

    // 0x14272af45: or rdi, r8
    rdi = t277;

    // 0x14272af48: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3052;

    // 0x14272af4f: mov r9, qword ptr [rbp - 0x190]
    r9 = v3181;

    // 0x14272af56: sub r8, r9
    r8 = t278;

    // 0x14272af59: imul rdi, r8
    rdi = t279;

    // 0x14272af5d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3119;

    // 0x14272af64: sub r8, r9
    r8 = t280;

    // 0x14272af67: sub r8, rdi
    r8 = t281;

    // 0x14272af6a: imul r8, r13
    r8 = v8740;

    // 0x14272af6e: add r8, rdi
    r8 = t282;

    // 0x14272af71: add r9, r8
    r9 = t283;

    // 0x14272af74: neg r8
    r8 = t284;

    // 0x14272af7b: add r8, r9
    r8 = v8760;

    // 0x14272af90: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3026;

    // 0x14272af9e: mov r9, qword ptr [rbp - 0x78]
    r9 = v6683;

    // 0x14272afa5: sub r9, rdi
    r9 = v8817;

    // 0x14272afbf: add r9, rdi
    r9 = v8843;

    // 0x14272afc6: add r9, r8
    r9 = v8845;

    // 0x14272aff4: sub rcx, rsi
    rcx = t285;

    // 0x14272b001: add r8, rcx
    r8 = t286;

    // 0x14272b004: imul r8, r13
    r8 = v8913;

    // 0x14272b008: sub rcx, r8
    rcx = t287;

    // 0x14272b015: add r9, rcx
    r9 = t288;

    // 0x14272b01c: add rdi, qword ptr [rbp - 0xe0]
    rdi = v3091;

    // 0x14272b023: add rdi, rax
    rdi = v8947;

    // 0x14272b029: add rdi, rsi
    rdi = t289;

    // 0x14272b02c: add rdi, r8
    rdi = t290;

    // 0x14272b02f: add rdi, r9
    rdi = v8979;

    // 0x14272b03c: add rax, rdi
    rax = t291;

    // 0x14272b03f: add rax, qword ptr [rbp - 0x10]
    rax = t292;

    // 0x14272b04a: pop rbp
    rbp = v2057;

    // 0x140412a7b: mov rsp, r12
    rsp = v7834;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7696;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7924;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7957;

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
    r9 = v8039;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8225;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8256;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8287;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8348;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t293;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8780;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fb5e: mov rax, rcx
    rax = v9039;

    // 0x14008fb61: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fb6b: mov r9, rcx
    r9 = v9039;

    // 0x14008fb6e: imul r9, r8
    r9 = t294;

    // 0x14008fb72: mov r10, r9
    r10 = v9156;

    // 0x14008fb75: shr r10, 0x20
    r10 = t295;

    // 0x14008fb79: mov rcx, r9
    rcx = v9156;

    // 0x14008fb7c: shr rcx, 0x3c
    rcx = t296;

    // 0x14008fb80: shr r10, cl
    r10 = t297;

    // 0x14008fb83: xor r10, r9
    r10 = t298;

    // 0x14008fb86: imul r10, r8
    r10 = t299;

    // 0x14008fb8a: xor r10, rax
    r10 = t300;

    // 0x14008fb8d: mov bl, byte ptr [rdx + 8]
    rbx = t301;

    // 0x14008fb90: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fba3: imul rdx, r10
    rdx = t302;

    // 0x14008fbb1: xor rcx, rax
    rcx = t303;

    // 0x14008fbb4: xor rcx, rdx
    rcx = t304;

    // 0x14008fbc1: imul rax, r10
    rax = t305;

    // 0x14008fbcc: sub rdx, rax
    rdx = t306;

    // 0x14008fbcf: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t307;
    *(uint8_t*)0x7fff001fee4e = t308;
    *(uint8_t*)0x7fff001fee4d = t309;
    *(uint8_t*)0x7fff001fee4c = t310;
    *(uint8_t*)0x7fff001fee4b = t311;
    *(uint8_t*)0x7fff001fee4a = t312;
    *(uint8_t*)0x7fff001fee49 = t313;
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
    *(uint8_t*)0x7fff001fee77 = t314;
    *(uint8_t*)0x7fff001fee76 = t315;
    *(uint8_t*)0x7fff001fee75 = t316;
    *(uint8_t*)0x7fff001fee74 = t317;
    *(uint8_t*)0x7fff001fee73 = t318;
    *(uint8_t*)0x7fff001fee72 = t319;
    *(uint8_t*)0x7fff001fee71 = t320;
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
    *(uint8_t*)0x7fff001fee97 = t321;
    *(uint8_t*)0x7fff001fee96 = t322;
    *(uint8_t*)0x7fff001fee95 = t323;
    *(uint8_t*)0x7fff001fee94 = t324;
    *(uint8_t*)0x7fff001fee93 = t325;
    *(uint8_t*)0x7fff001fee92 = t326;
    *(uint8_t*)0x7fff001fee91 = t327;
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
    *(uint8_t*)0x7fff001feecf = t328;
    *(uint8_t*)0x7fff001feece = t329;
    *(uint8_t*)0x7fff001feecd = t330;
    *(uint8_t*)0x7fff001feecc = t331;
    *(uint8_t*)0x7fff001feecb = t332;
    *(uint8_t*)0x7fff001feeca = t333;
    *(uint8_t*)0x7fff001feec9 = t334;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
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
    *(uint8_t*)0x7fff001fef2f = t342;
    *(uint8_t*)0x7fff001fef2e = t343;
    *(uint8_t*)0x7fff001fef2d = t344;
    *(uint8_t*)0x7fff001fef2c = t345;
    *(uint8_t*)0x7fff001fef2b = t346;
    *(uint8_t*)0x7fff001fef2a = t347;
    *(uint8_t*)0x7fff001fef29 = t348;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t349;
    *(uint8_t*)0x7fff001fef3e = t350;
    *(uint8_t*)0x7fff001fef3d = t351;
    *(uint8_t*)0x7fff001fef3c = t352;
    *(uint8_t*)0x7fff001fef3b = t353;
    *(uint8_t*)0x7fff001fef3a = t354;
    *(uint8_t*)0x7fff001fef39 = t355;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t356;
    *(uint8_t*)0x7fff001fef46 = t357;
    *(uint8_t*)0x7fff001fef45 = t358;
    *(uint8_t*)0x7fff001fef44 = t359;
    *(uint8_t*)0x7fff001fef43 = t360;
    *(uint8_t*)0x7fff001fef42 = t361;
    *(uint8_t*)0x7fff001fef41 = t362;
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
    *(uint8_t*)0x7fff001fef67 = t363;
    *(uint8_t*)0x7fff001fef66 = t364;
    *(uint8_t*)0x7fff001fef65 = t365;
    *(uint8_t*)0x7fff001fef64 = t366;
    *(uint8_t*)0x7fff001fef63 = t367;
    *(uint8_t*)0x7fff001fef62 = t368;
    *(uint8_t*)0x7fff001fef61 = t369;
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
    *(uint8_t*)0x7fff001fef97 = t370;
    *(uint8_t*)0x7fff001fef96 = t371;
    *(uint8_t*)0x7fff001fef95 = t372;
    *(uint8_t*)0x7fff001fef94 = t373;
    *(uint8_t*)0x7fff001fef93 = t374;
    *(uint8_t*)0x7fff001fef92 = t375;
    *(uint8_t*)0x7fff001fef91 = t376;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t377;
    *(uint8_t*)0x7fff001fef9e = t378;
    *(uint8_t*)0x7fff001fef9d = t379;
    *(uint8_t*)0x7fff001fef9c = t380;
    *(uint8_t*)0x7fff001fef9b = t381;
    *(uint8_t*)0x7fff001fef9a = t382;
    *(uint8_t*)0x7fff001fef99 = t383;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t384;
    *(uint8_t*)0x7fff001fefb6 = t385;
    *(uint8_t*)0x7fff001fefb5 = t386;
    *(uint8_t*)0x7fff001fefb4 = t387;
    *(uint8_t*)0x7fff001fefb3 = t388;
    *(uint8_t*)0x7fff001fefb2 = t389;
    *(uint8_t*)0x7fff001fefb1 = t390;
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

    // 0x140391fe6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400deb79: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400deb8a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142729c3d: push rbp
    *(uint8_t*)0x7fff001fee37 = t363;
    *(uint8_t*)0x7fff001fee36 = t364;
    *(uint8_t*)0x7fff001fee35 = t365;
    *(uint8_t*)0x7fff001fee34 = t366;
    *(uint8_t*)0x7fff001fee33 = t367;
    *(uint8_t*)0x7fff001fee32 = t368;
    *(uint8_t*)0x7fff001fee31 = t369;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142729c58: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x142729c81: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2827;

    // 0x142729ca4: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x619bff61c61ec99d;

    // 0x142729ca7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142729cb8: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x619bff61c61ec99e;

    // 0x142729cef: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x5;
    *(uint8_t*)0x7fff001fecbe = 0xd5;
    *(uint8_t*)0x7fff001fecbd = 0x15;
    *(uint8_t*)0x7fff001fecbc = 0x7e;
    *(uint8_t*)0x7fff001fecbb = 0x94;
    *(uint8_t*)0x7fff001fecba = 0x8d;
    *(uint8_t*)0x7fff001fecb9 = 0xad;
    *(uint64_t*)0x7fff001fecb8 = v2955;

    // 0x142729d05: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x7f;
    *(uint8_t*)0x7fff001fecb6 = 0x26;
    *(uint8_t*)0x7fff001fecb5 = 0xab;
    *(uint8_t*)0x7fff001fecb4 = 0x94;
    *(uint8_t*)0x7fff001fecb3 = 0xec;
    *(uint8_t*)0x7fff001fecb2 = 0x45;
    *(uint8_t*)0x7fff001fecb1 = 0xb;
    *(uint64_t*)0x7fff001fecb0 = v2982;

    // 0x142729d10: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint64_t*)0x7fff001feca8 = v3001;

    // 0x142729d29: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xf6;
    *(uint8_t*)0x7fff001fed46 = 0x65;
    *(uint8_t*)0x7fff001fed45 = 0xb5;
    *(uint8_t*)0x7fff001fed44 = 0x46;
    *(uint8_t*)0x7fff001fed43 = 0xba;
    *(uint8_t*)0x7fff001fed42 = 0xc1;
    *(uint8_t*)0x7fff001fed41 = 0x14;
    *(uint64_t*)0x7fff001fed40 = v3026;

    // 0x142729d35: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t391;
    *(uint8_t*)0x7fff001fecee = t392;
    *(uint8_t*)0x7fff001feced = t393;
    *(uint8_t*)0x7fff001fecec = t394;
    *(uint8_t*)0x7fff001feceb = t395;
    *(uint8_t*)0x7fff001fecea = t396;
    *(uint8_t*)0x7fff001fece9 = t397;
    *(uint64_t*)0x7fff001fece8 = v3039;

    // 0x142729d41: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3052;

    // 0x142729d4d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t398;
    *(uint8_t*)0x7fff001fece6 = t399;
    *(uint8_t*)0x7fff001fece5 = t400;
    *(uint8_t*)0x7fff001fece4 = t401;
    *(uint8_t*)0x7fff001fece3 = t402;
    *(uint8_t*)0x7fff001fece2 = t403;
    *(uint8_t*)0x7fff001fece1 = t404;
    *(uint64_t*)0x7fff001fece0 = v3065;

    // 0x142729d5c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t405;
    *(uint8_t*)0x7fff001fed6e = t406;
    *(uint8_t*)0x7fff001fed6d = t407;
    *(uint8_t*)0x7fff001fed6c = t408;
    *(uint8_t*)0x7fff001fed6b = t409;
    *(uint8_t*)0x7fff001fed6a = t410;
    *(uint8_t*)0x7fff001fed69 = t411;
    *(uint64_t*)0x7fff001fed68 = v3078;

    // 0x142729d6b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3091;

    // 0x142729d7a: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t412;
    *(uint8_t*)0x7fff001fecde = t413;
    *(uint8_t*)0x7fff001fecdd = t414;
    *(uint8_t*)0x7fff001fecdc = t415;
    *(uint8_t*)0x7fff001fecdb = t416;
    *(uint8_t*)0x7fff001fecda = t417;
    *(uint8_t*)0x7fff001fecd9 = t418;
    *(uint64_t*)0x7fff001fecd8 = v3104;

    // 0x142729d91: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t419;
    *(uint8_t*)0x7fff001fed4e = t420;
    *(uint8_t*)0x7fff001fed4d = t421;
    *(uint8_t*)0x7fff001fed4c = t422;
    *(uint8_t*)0x7fff001fed4b = t423;
    *(uint8_t*)0x7fff001fed4a = t424;
    *(uint8_t*)0x7fff001fed49 = t425;
    *(uint64_t*)0x7fff001fed48 = v3119;

    // 0x142729da0: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t426;
    *(uint8_t*)0x7fff001fecd6 = t427;
    *(uint8_t*)0x7fff001fecd5 = t428;
    *(uint8_t*)0x7fff001fecd4 = t429;
    *(uint8_t*)0x7fff001fecd3 = t430;
    *(uint8_t*)0x7fff001fecd2 = t431;
    *(uint8_t*)0x7fff001fecd1 = t432;
    *(uint64_t*)0x7fff001fecd0 = v3132;

    // 0x142729da7: mov edx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t433;

    // 0x142729daf: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = t381;
    *(uint8_t*)0x7fff001fee1e = t382;
    *(uint8_t*)0x7fff001fee1d = t383;
    *(uint8_t*)0x7fff001fee1c = t434;
    *(uint32_t*)0x7fff001fee1c = v3145;

    // 0x142729dba: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3155;

    // 0x142729dc9: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3168;

    // 0x142729dd8: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t435;
    *(uint8_t*)0x7fff001feca6 = t436;
    *(uint8_t*)0x7fff001feca5 = t437;
    *(uint8_t*)0x7fff001feca4 = t438;
    *(uint8_t*)0x7fff001feca3 = t439;
    *(uint8_t*)0x7fff001feca2 = t440;
    *(uint8_t*)0x7fff001feca1 = t441;
    *(uint64_t*)0x7fff001feca0 = v3181;

    // 0x142729de4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t442;
    *(uint8_t*)0x7fff001fed86 = t443;
    *(uint8_t*)0x7fff001fed85 = t444;
    *(uint8_t*)0x7fff001fed84 = t445;
    *(uint8_t*)0x7fff001fed83 = t446;
    *(uint8_t*)0x7fff001fed82 = t447;
    *(uint8_t*)0x7fff001fed81 = t448;
    *(uint64_t*)0x7fff001fed80 = v3194;

    // 0x142729e3e: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x142729e4b: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2927;

    // 0x142729e93: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x142729e9d: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xfc;
    *(uint64_t*)0x7fff001fedb0 = v2913;

    // 0x142729f07: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3508;

    // 0x142729f1e: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t449;
    *(uint8_t*)0x7fff001fecf6 = t450;
    *(uint8_t*)0x7fff001fecf5 = t451;
    *(uint8_t*)0x7fff001fecf4 = t452;
    *(uint8_t*)0x7fff001fecf3 = t453;
    *(uint8_t*)0x7fff001fecf2 = t454;
    *(uint8_t*)0x7fff001fecf1 = t455;
    *(uint64_t*)0x7fff001fecf0 = v3117;

    // 0x142729f25: lea ebx, [r10 - 9]
    *(bytes<0>*)<sym> = t456;

    // 0x142729f29: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t457;

    // 0x142729f2c: shr r10d, 0x1f
    *(bytes<0>*)<sym> = t458;

    // 0x142729f36: mov eax, eax
    *(bytes<0>*)<sym> = t459;

    // 0x142729f38: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x14272a035: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3917;

    // 0x14272a046: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7f;
    *(uint8_t*)0x7fff001fed8e = 0x4b;
    *(uint8_t*)0x7fff001fed8d = 0x14;
    *(uint8_t*)0x7fff001fed8c = 0x74;
    *(uint8_t*)0x7fff001fed8b = 0xe4;
    *(uint8_t*)0x7fff001fed8a = 0x43;
    *(uint8_t*)0x7fff001fed89 = 0x3;
    *(uint64_t*)0x7fff001fed88 = v3937;

    // 0x14272a04d: add qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t460;
    *(uint8_t*)0x7fff001fed86 = t461;
    *(uint8_t*)0x7fff001fed85 = t462;
    *(uint8_t*)0x7fff001fed84 = t463;
    *(uint8_t*)0x7fff001fed83 = t464;
    *(uint8_t*)0x7fff001fed82 = t465;
    *(uint8_t*)0x7fff001fed81 = t466;
    *(uint64_t*)0x7fff001fed80 = t219;

    // 0x14272a070: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3989;

    // 0x14272a094: shr edx, 0x1f
    *(bytes<0>*)<sym> = t467;

    // 0x14272a097: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = t468;
    *(uint8_t*)0x7fff001fee1e = t469;
    *(uint8_t*)0x7fff001fee1d = t470;
    *(uint8_t*)0x7fff001fee1c = t471;
    *(uint32_t*)0x7fff001fee1c = v4037;

    // 0x14272a0b0: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t472;
    *(uint8_t*)0x7fff001fee2a = t472;

    // 0x14272a0b3: mov eax, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x14272a0b7: movzx ecx, al
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x14272a0d3: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x1534168ba82eb8b0;

    // 0x14272a0da: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4136;

    // 0x14272a0e1: movdqu xmmword ptr [r9 + rsi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffff7f26ab94ec450bce;

    // 0x14272a115: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x7f;
    *(uint8_t*)0x7fff001fed66 = 0x26;
    *(uint8_t*)0x7fff001fed65 = 0xab;
    *(uint8_t*)0x7fff001fed64 = 0x94;
    *(uint8_t*)0x7fff001fed63 = 0xec;
    *(uint8_t*)0x7fff001fed62 = 0x45;
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint64_t*)0x7fff001fed60 = v4227;

    // 0x14272a157: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t476;
    *(uint8_t*)0x7fff001fee06 = t477;
    *(uint8_t*)0x7fff001fee05 = t478;
    *(uint8_t*)0x7fff001fee04 = t479;
    *(uint8_t*)0x7fff001fee03 = t480;
    *(uint8_t*)0x7fff001fee02 = t481;
    *(uint8_t*)0x7fff001fee01 = t482;
    *(uint64_t*)0x7fff001fee00 = v4305;

    // 0x14272a196: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t483;
    *(uint8_t*)0x7fff001fedfe = t484;
    *(uint8_t*)0x7fff001fedfd = t485;
    *(uint8_t*)0x7fff001fedfc = t486;
    *(uint8_t*)0x7fff001fedfb = t487;
    *(uint8_t*)0x7fff001fedfa = t488;
    *(uint8_t*)0x7fff001fedf9 = t489;
    *(uint64_t*)0x7fff001fedf8 = v4389;

    // 0x14272a225: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t490;
    *(uint8_t*)0x7fff001fedbe = t491;
    *(uint8_t*)0x7fff001fedbd = t492;
    *(uint8_t*)0x7fff001fedbc = t493;
    *(uint8_t*)0x7fff001fedbb = t494;
    *(uint8_t*)0x7fff001fedba = t495;
    *(uint8_t*)0x7fff001fedb9 = t496;
    *(uint64_t*)0x7fff001fedb8 = v4556;

    // 0x14272a291: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t497;
    *(uint8_t*)0x7fff001fedf6 = t498;
    *(uint8_t*)0x7fff001fedf5 = t499;
    *(uint8_t*)0x7fff001fedf4 = t500;
    *(uint8_t*)0x7fff001fedf3 = t501;
    *(uint8_t*)0x7fff001fedf2 = t502;
    *(uint8_t*)0x7fff001fedf1 = t503;
    *(uint64_t*)0x7fff001fedf0 = v4496;

    // 0x14272a2ba: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t504;
    *(uint8_t*)0x7fff001fedc6 = t505;
    *(uint8_t*)0x7fff001fedc5 = t506;
    *(uint8_t*)0x7fff001fedc4 = t507;
    *(uint8_t*)0x7fff001fedc3 = t508;
    *(uint8_t*)0x7fff001fedc2 = t509;
    *(uint8_t*)0x7fff001fedc1 = t510;
    *(uint64_t*)0x7fff001fedc0 = v4750;

    // 0x14272a306: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4829;

    // 0x14272a39f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t511;
    *(uint8_t*)0x7fff001fed0e = t512;
    *(uint8_t*)0x7fff001fed0d = t513;
    *(uint8_t*)0x7fff001fed0c = t514;
    *(uint8_t*)0x7fff001fed0b = t515;
    *(uint8_t*)0x7fff001fed0a = t516;
    *(uint8_t*)0x7fff001fed09 = t517;
    *(uint64_t*)0x7fff001fed08 = v5005;

    // 0x14272a438: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0xf;
    *(uint64_t*)0x7fff001fed00 = v5199;

    // 0x14272a472: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x8;
    *(uint8_t*)0x7fff001fed11 = 0xfb;
    *(uint64_t*)0x7fff001fed10 = v5263;

    // 0x14272a507: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x80;
    *(uint8_t*)0x7fff001fed1e = 0xb4;
    *(uint8_t*)0x7fff001fed1d = 0xeb;
    *(uint8_t*)0x7fff001fed1c = 0x8b;
    *(uint8_t*)0x7fff001fed1b = 0x1b;
    *(uint8_t*)0x7fff001fed1a = 0xbc;
    *(uint8_t*)0x7fff001fed19 = 0xfc;
    *(uint64_t*)0x7fff001fed18 = v5424;

    // 0x14272a511: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0xf;
    *(uint64_t*)0x7fff001fedd0 = v5443;

    // 0x14272a522: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfc389748d80e86c4;

    // 0x14272a529: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14272a566: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa95bfd1a6f7366aa;

    // 0x14272a5b0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x17e1f99ebfedb38e;

    // 0x14272a5bb: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x14272a5c6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5649;

    // 0x14272a647: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xce;
    *(uint8_t*)0x7fff001fedae = 0x1;
    *(uint8_t*)0x7fff001fedad = 0x2e;
    *(uint8_t*)0x7fff001fedac = 0xd7;
    *(uint8_t*)0x7fff001fedab = 0x2a;
    *(uint8_t*)0x7fff001fedaa = 0x9a;
    *(uint8_t*)0x7fff001feda9 = 0xec;
    *(uint64_t*)0x7fff001feda8 = v5180;

    // 0x14272a654: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5814;

    // 0x14272a670: movzx ecx, dl
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x14272a673: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t520;
    *(uint8_t*)0x7fff001fedf6 = t521;
    *(uint8_t*)0x7fff001fedf5 = t522;
    *(uint8_t*)0x7fff001fedf4 = t523;
    *(uint8_t*)0x7fff001fedf3 = t524;
    *(uint8_t*)0x7fff001fedf2 = t525;
    *(uint8_t*)0x7fff001fedf1 = t526;
    *(uint64_t*)0x7fff001fedf0 = v5857;

    // 0x14272a68f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t527;
    *(uint8_t*)0x7fff001fee26 = t528;
    *(uint8_t*)0x7fff001fee25 = t529;
    *(uint8_t*)0x7fff001fee24 = t530;
    *(uint8_t*)0x7fff001fee23 = t531;
    *(uint8_t*)0x7fff001fee22 = t532;
    *(uint8_t*)0x7fff001fee21 = t533;
    *(uint64_t*)0x7fff001fee20 = v5890;

    // 0x14272a6a3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t534;
    *(uint8_t*)0x7fff001fed26 = t535;
    *(uint8_t*)0x7fff001fed25 = t536;
    *(uint8_t*)0x7fff001fed24 = t537;
    *(uint8_t*)0x7fff001fed23 = t538;
    *(uint8_t*)0x7fff001fed22 = t539;
    *(uint8_t*)0x7fff001fed21 = t540;
    *(uint64_t*)0x7fff001fed20 = v5914;

    // 0x14272a6ae: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t541;
    *(uint8_t*)0x7fff001fee2d = t541;

    // 0x14272a6ee: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t542;
    *(uint8_t*)0x7fff001fed2e = t543;
    *(uint8_t*)0x7fff001fed2d = t544;
    *(uint8_t*)0x7fff001fed2c = t545;
    *(uint8_t*)0x7fff001fed2b = t546;
    *(uint8_t*)0x7fff001fed2a = t547;
    *(uint8_t*)0x7fff001fed29 = t548;
    *(uint64_t*)0x7fff001fed28 = v5998;

    // 0x14272a6f9: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = t549;
    *(uint8_t*)0x7fff001fee2c = t549;

    // 0x14272a74e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t550;
    *(uint8_t*)0x7fff001fed36 = t551;
    *(uint8_t*)0x7fff001fed35 = t552;
    *(uint8_t*)0x7fff001fed34 = t553;
    *(uint8_t*)0x7fff001fed33 = t554;
    *(uint8_t*)0x7fff001fed32 = t555;
    *(uint8_t*)0x7fff001fed31 = t556;
    *(uint64_t*)0x7fff001fed30 = v6090;

    // 0x14272a759: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t557;
    *(uint8_t*)0x7fff001fee2e = t557;

    // 0x14272a78d: mov qword ptr [rcx + r10], r11
    *(uint64_t*)0x7fff001fec80 = v6068;

    // 0x14272a7bb: movzx eax, sil
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x14272a7bf: and eax, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x14272a7c2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t561;
    *(uint8_t*)0x7fff001fedfe = t562;
    *(uint8_t*)0x7fff001fedfd = t563;
    *(uint8_t*)0x7fff001fedfc = t564;
    *(uint8_t*)0x7fff001fedfb = t565;
    *(uint8_t*)0x7fff001fedfa = t566;
    *(uint8_t*)0x7fff001fedf9 = t567;
    *(uint64_t*)0x7fff001fedf8 = v6240;

    // 0x14272a7ce: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t568;
    *(uint8_t*)0x7fff001fedde = t569;
    *(uint8_t*)0x7fff001feddd = t570;
    *(uint8_t*)0x7fff001feddc = t571;
    *(uint8_t*)0x7fff001feddb = t572;
    *(uint8_t*)0x7fff001fedda = t573;
    *(uint8_t*)0x7fff001fedd9 = t574;
    *(uint64_t*)0x7fff001fedd8 = v6262;

    // 0x14272a857: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6410;

    // 0x14272a86f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc75a155781251c9e;

    // 0x14272a8ad: mov qword ptr [rcx + rsi], r10
    *(uint64_t*)0x7fff001fec80 = v6492;

    // 0x14272a8c5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5f4d6344ca1ed6d0;

    // 0x14272a90a: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x7fff001fec87 = 0xaf;
    *(uint8_t*)0x7fff001fec86 = 0xa7;
    *(uint8_t*)0x7fff001fec85 = 0x7e;
    *(uint8_t*)0x7fff001fec84 = 0x50;
    *(uint8_t*)0x7fff001fec83 = 0x24;
    *(uint8_t*)0x7fff001fec82 = 0x4e;
    *(uint8_t*)0x7fff001fec81 = 0x20;
    *(uint64_t*)0x7fff001fec80 = v6585;

    // 0x14272a922: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1d589f3a4d4b3f09;

    // 0x14272a95a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xd7;
    *(uint8_t*)0x7fff001fedbe = 0x2c;
    *(uint8_t*)0x7fff001fedbd = 0xfb;
    *(uint8_t*)0x7fff001fedbc = 0x39;
    *(uint8_t*)0x7fff001fedbb = 0xe6;
    *(uint8_t*)0x7fff001fedba = 0xc6;
    *(uint8_t*)0x7fff001fedb9 = 0xd9;
    *(uint64_t*)0x7fff001fedb8 = v6683;

    // 0x14272a9aa: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6813;

    // 0x14272a9b5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t575;
    *(uint8_t*)0x7fff001fee26 = t576;
    *(uint8_t*)0x7fff001fee25 = t577;
    *(uint8_t*)0x7fff001fee24 = t578;
    *(uint8_t*)0x7fff001fee23 = t579;
    *(uint8_t*)0x7fff001fee22 = t580;
    *(uint8_t*)0x7fff001fee21 = t581;
    *(uint64_t*)0x7fff001fee20 = v6835;

    // 0x14272a9c4: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6856;

    // 0x14272aa21: mov ecx, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x14272aa24: and ecx, 0x3b745dbb
    *(bytes<0>*)<sym> = t583;

    // 0x14272aa53: and edi, 0x7fd0b1b2
    *(bytes<0>*)<sym> = t584;

    // 0x14272aa5e: cmp r8, rsi
    *(bytes<0>*)<sym> = t585;

    // 0x14272aa64: or ebx, edi
    *(bytes<0>*)<sym> = t586;

    // 0x14272aa66: cmp rsi, rax
    *(bytes<0>*)<sym> = t587;

    // 0x14272aa69: adc ecx, 0
    *(bytes<0>*)<sym> = t588;

    // 0x14272aa6c: sub ecx, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x14272aa6e: add ecx, 0x3fe858d9
    *(bytes<0>*)<sym> = t590;

    // 0x14272aa85: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xd2;
    *(uint8_t*)0x7fff001fee0e = 0xa3;
    *(uint8_t*)0x7fff001fee0d = 0x16;
    *(uint8_t*)0x7fff001fee0c = 0xba;
    *(uint8_t*)0x7fff001fee0b = 0xf7;
    *(uint8_t*)0x7fff001fee0a = 0x27;
    *(uint8_t*)0x7fff001fee09 = 0x60;
    *(uint64_t*)0x7fff001fee08 = v6927;

    // 0x14272aaa1: mov ecx, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x14272aaa4: and ecx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x14272aaa6: add ecx, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x14272aaa8: lea edi, [r9 + rax]
    *(bytes<0>*)<sym> = t593;

    // 0x14272aab2: and edi, r11d
    *(bytes<0>*)<sym> = t594;

    // 0x14272aab5: neg ecx
    *(bytes<0>*)<sym> = t595;

    // 0x14272aab7: lea r15d, [r9 + rcx]
    *(bytes<0>*)<sym> = t596;

    // 0x14272aabb: add r15d, 0x345d13
    *(bytes<0>*)<sym> = t597;

    // 0x14272aac2: and r15d, r11d
    *(bytes<0>*)<sym> = t598;

    // 0x14272aad3: and r13d, 0xffaf19c2
    *(bytes<0>*)<sym> = t599;

    // 0x14272aadc: cmp edi, eax
    *(bytes<0>*)<sym> = t600;

    // 0x14272aae3: cmp r15d, edi
    *(bytes<0>*)<sym> = t601;

    // 0x14272aaea: add edx, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x14272aaf1: lea r10d, [rdx + rax]
    *(bytes<0>*)<sym> = t603;

    // 0x14272aaf8: and edi, r11d
    *(bytes<0>*)<sym> = t604;

    // 0x14272aafb: sub r10d, r13d
    *(bytes<0>*)<sym> = t605;

    // 0x14272aafe: sub r10d, esi
    *(bytes<0>*)<sym> = t606;

    // 0x14272ab01: and r11d, r10d
    *(bytes<0>*)<sym> = t607;

    // 0x14272ab16: and r9d, 0x69f2
    *(bytes<0>*)<sym> = t608;

    // 0x14272ab1f: cmp edi, eax
    *(bytes<0>*)<sym> = t609;

    // 0x14272ab26: test edx, 0xffffff
    *(bytes<0>*)<sym> = t610;

    // 0x14272ab2f: and eax, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x14272ab31: or eax, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x14272ab33: or r13d, esi
    *(bytes<0>*)<sym> = t613;

    // 0x14272ab36: neg r13d
    *(bytes<0>*)<sym> = t614;

    // 0x14272ab3b: test r13d, 0xffffff
    *(bytes<0>*)<sym> = t615;

    // 0x14272ab45: and ecx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x14272ab49: cmp r11d, edi
    *(bytes<0>*)<sym> = t617;

    // 0x14272ab67: mov qword ptr [rsi + rdi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v7480;

    // 0x14272ab6b: or edx, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x14272ab6d: or edx, r9d
    *(bytes<0>*)<sym> = t619;

    // 0x14272ab70: add eax, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x14272ab73: sub eax, edx
    *(bytes<0>*)<sym> = t621;

    // 0x14272ab89: add eax, 0xffffb4f9
    *(bytes<0>*)<sym> = t622;

    // 0x14272ac08: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfffffffffff80001;

    // 0x14272ac1b: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xec47ffff;

    // 0x14272ac58: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t623;
    *(uint8_t*)0x7fff001fee46 = t624;
    *(uint8_t*)0x7fff001fee45 = t625;
    *(uint8_t*)0x7fff001fee44 = t626;
    *(uint8_t*)0x7fff001fee43 = t627;
    *(uint8_t*)0x7fff001fee42 = t628;
    *(uint8_t*)0x7fff001fee41 = t629;
    *(uint64_t*)0x7fff001fee40 = v7836;

    // 0x14272ac5c: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t630;
    *(uint8_t*)0x7fff001fee4e = t631;
    *(uint8_t*)0x7fff001fee4d = t632;
    *(uint8_t*)0x7fff001fee4c = t633;
    *(uint8_t*)0x7fff001fee4b = t634;
    *(uint8_t*)0x7fff001fee4a = t635;
    *(uint8_t*)0x7fff001fee49 = t636;
    *(uint64_t*)0x7fff001fee48 = v7696;

    // 0x14272ac84: movzx esi, sil
    *(bytes<0>*)<sym> = t637;
    *(bytes<0>*)<sym> = t638;

    // 0x14272ac88: movzx edx, bl
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t640;

    // 0x14272ac8b: and edx, esi
    *(bytes<0>*)<sym> = t641;

    // 0x14272ac9a: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t642;
    *(uint8_t*)0x7fff001fee76 = t643;
    *(uint8_t*)0x7fff001fee75 = t644;
    *(uint8_t*)0x7fff001fee74 = t645;
    *(uint8_t*)0x7fff001fee73 = t646;
    *(uint8_t*)0x7fff001fee72 = t647;
    *(uint8_t*)0x7fff001fee71 = t648;
    *(uint64_t*)0x7fff001fee70 = v7924;

    // 0x14272acbe: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t649;
    *(uint8_t*)0x7fff001fee96 = t650;
    *(uint8_t*)0x7fff001fee95 = t651;
    *(uint8_t*)0x7fff001fee94 = t652;
    *(uint8_t*)0x7fff001fee93 = t653;
    *(uint8_t*)0x7fff001fee92 = t654;
    *(uint8_t*)0x7fff001fee91 = t655;
    *(uint64_t*)0x7fff001fee90 = v7957;

    // 0x14272ad0b: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t656;
    *(uint8_t*)0x7fff001fef2e = t657;
    *(uint8_t*)0x7fff001fef2d = t658;
    *(uint8_t*)0x7fff001fef2c = t659;
    *(uint8_t*)0x7fff001fef2b = t660;
    *(uint8_t*)0x7fff001fef2a = t661;
    *(uint8_t*)0x7fff001fef29 = t662;
    *(uint64_t*)0x7fff001fef28 = v8039;

    // 0x14272ada9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t663;
    *(uint8_t*)0x7fff001fef36 = t664;
    *(uint8_t*)0x7fff001fef35 = t665;
    *(uint8_t*)0x7fff001fef34 = t666;
    *(uint8_t*)0x7fff001fef33 = t667;
    *(uint8_t*)0x7fff001fef32 = t668;
    *(uint8_t*)0x7fff001fef31 = t669;
    *(uint64_t*)0x7fff001fef30 = v8225;

    // 0x14272adcd: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t670;
    *(uint8_t*)0x7fff001fef3e = t671;
    *(uint8_t*)0x7fff001fef3d = t672;
    *(uint8_t*)0x7fff001fef3c = t673;
    *(uint8_t*)0x7fff001fef3b = t674;
    *(uint8_t*)0x7fff001fef3a = t675;
    *(uint8_t*)0x7fff001fef39 = t676;
    *(uint64_t*)0x7fff001fef38 = v8256;

    // 0x14272adf1: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t677;
    *(uint8_t*)0x7fff001fef46 = t678;
    *(uint8_t*)0x7fff001fef45 = t679;
    *(uint8_t*)0x7fff001fef44 = t680;
    *(uint8_t*)0x7fff001fef43 = t681;
    *(uint8_t*)0x7fff001fef42 = t682;
    *(uint8_t*)0x7fff001fef41 = t683;
    *(uint64_t*)0x7fff001fef40 = v8287;

    // 0x14272ae25: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t684;
    *(uint8_t*)0x7fff001fef66 = t685;
    *(uint8_t*)0x7fff001fef65 = t686;
    *(uint8_t*)0x7fff001fef64 = t687;
    *(uint8_t*)0x7fff001fef63 = t688;
    *(uint8_t*)0x7fff001fef62 = t689;
    *(uint8_t*)0x7fff001fef61 = t690;
    *(uint64_t*)0x7fff001fef60 = v8348;

    // 0x14272aeae: movzx esi, sil
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x14272aeb2: and esi, r9d
    *(bytes<0>*)<sym> = t693;

    // 0x14272aeb7: or esi, eax
    *(bytes<0>*)<sym> = t694;

    // 0x14272aeb9: movzx eax, byte ptr [rbp - 6]
    *(bytes<0>*)<sym> = t472;
    *(bytes<0>*)<sym> = t695;

    // 0x14272aebd: or eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t696;

    // 0x14272aec0: and eax, r9d
    *(bytes<0>*)<sym> = t697;

    // 0x14272aec3: or eax, esi
    *(bytes<0>*)<sym> = t698;

    // 0x14272aedd: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t699;
    *(uint8_t*)0x7fff001fefae = t700;
    *(uint8_t*)0x7fff001fefad = t701;
    *(uint8_t*)0x7fff001fefac = t702;
    *(uint8_t*)0x7fff001fefab = t703;
    *(uint8_t*)0x7fff001fefaa = t704;
    *(uint8_t*)0x7fff001fefa9 = t705;
    *(uint64_t*)0x7fff001fefa8 = v8598;

    // 0x14272aee5: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t706;
    *(uint8_t*)0x7fff001fefa6 = t707;
    *(uint8_t*)0x7fff001fefa5 = t708;
    *(uint8_t*)0x7fff001fefa4 = t709;
    *(uint8_t*)0x7fff001fefa3 = t710;
    *(uint8_t*)0x7fff001fefa2 = t711;
    *(uint8_t*)0x7fff001fefa1 = t712;
    *(uint64_t*)0x7fff001fefa0 = v8590;

    // 0x14272af7e: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t713;
    *(uint8_t*)0x7fff001fefb6 = t714;
    *(uint8_t*)0x7fff001fefb5 = t715;
    *(uint8_t*)0x7fff001fefb4 = t716;
    *(uint8_t*)0x7fff001fefb3 = t717;
    *(uint8_t*)0x7fff001fefb2 = t718;
    *(uint8_t*)0x7fff001fefb1 = t719;
    *(uint64_t*)0x7fff001fefb0 = v8780;

    // 0x14272afc9: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x45;
    *(uint8_t*)0x7fff001fefde = 0x3b;
    *(uint8_t*)0x7fff001fefdd = 0xf4;
    *(uint8_t*)0x7fff001fefdc = 0xfa;
    *(uint8_t*)0x7fff001fefdb = 0x32;
    *(uint8_t*)0x7fff001fefda = 0xc7;
    *(uint8_t*)0x7fff001fefd9 = 0xb;
    *(uint64_t*)0x7fff001fefd8 = v8857;

    // 0x14272afde: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x60;
    *(uint8_t*)0x7fff001fefe6 = 0x8b;
    *(uint8_t*)0x7fff001fefe5 = 0xc1;
    *(uint8_t*)0x7fff001fefe4 = 0x79;
    *(uint8_t*)0x7fff001fefe3 = 0xe7;
    *(uint8_t*)0x7fff001fefe2 = 0x55;
    *(uint8_t*)0x7fff001fefe1 = 0x66;
    *(uint64_t*)0x7fff001fefe0 = v8878;

    // 0x140412a7e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x140412a83;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t720;

    // 0x140412a8b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x140412a8f;

    // 0x14008fb58: push rsi
    *(uint8_t*)0x7fff001feff7 = t721;
    *(uint8_t*)0x7fff001feff6 = t722;
    *(uint8_t*)0x7fff001feff5 = t723;
    *(uint8_t*)0x7fff001feff4 = t724;
    *(uint8_t*)0x7fff001feff3 = t725;
    *(uint8_t*)0x7fff001feff2 = t726;
    *(uint8_t*)0x7fff001feff1 = t727;
    *(uint64_t*)0x7fff001feff0 = v9059;

    // 0x14008fb59: push rbx
    *(uint8_t*)0x7fff001fefef = t728;
    *(uint8_t*)0x7fff001fefee = t729;
    *(uint8_t*)0x7fff001fefed = t730;
    *(uint8_t*)0x7fff001fefec = t731;
    *(uint8_t*)0x7fff001fefeb = t732;
    *(uint8_t*)0x7fff001fefea = t733;
    *(uint8_t*)0x7fff001fefe9 = t734;
    *(uint64_t*)0x7fff001fefe8 = v9089;

    // 0x14008fbcf: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fbd1;

    // 0xa4813dcc7e20ff75: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t735;
    *(uint8_t*)0x96448286a978de4d = t735;

    // 0xa4813dcc7e20ff77: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t736;
    *(uint8_t*)0x96448286a978de4d = t736;

    // 0xa4813dcc7e20ff79: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t737;
    *(uint8_t*)0x96448286a978de4d = t737;

    // 0xa4813dcc7e20ff7b: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t738;
    *(uint8_t*)0x96448286a978de4d = t738;

    // 0xa4813dcc7e20ff7d: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t739;
    *(uint8_t*)0x96448286a978de4d = t739;

    // 0xa4813dcc7e20ff7f: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t740;
    *(uint8_t*)0x96448286a978de4d = t740;

    // 0xa4813dcc7e20ff81: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t741;
    *(uint8_t*)0x96448286a978de4d = t741;

    // 0xa4813dcc7e20ff83: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t742;
    *(uint8_t*)0x96448286a978de4d = t742;

    // 0xa4813dcc7e20ff85: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t743;
    *(uint8_t*)0x96448286a978de4d = t743;

    // 0xa4813dcc7e20ff87: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t744;
    *(uint8_t*)0x96448286a978de4d = t744;

    // 0xa4813dcc7e20ff89: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t745;
    *(uint8_t*)0x96448286a978de4d = t745;

    // 0xa4813dcc7e20ff8b: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t746;
    *(uint8_t*)0x96448286a978de4d = t746;

    // 0xa4813dcc7e20ff8d: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t747;
    *(uint8_t*)0x96448286a978de4d = t747;

    // 0xa4813dcc7e20ff8f: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t748;
    *(uint8_t*)0x96448286a978de4d = t748;

    // 0xa4813dcc7e20ff91: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t749;
    *(uint8_t*)0x96448286a978de4d = t749;

    // 0xa4813dcc7e20ff93: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t750;
    *(uint8_t*)0x96448286a978de4d = t750;

    // 0xa4813dcc7e20ff95: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t751;
    *(uint8_t*)0x96448286a978de4d = t751;

    // 0xa4813dcc7e20ff97: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t752;
    *(uint8_t*)0x96448286a978de4d = t752;

    // 0xa4813dcc7e20ff99: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t753;
    *(uint8_t*)0x96448286a978de4d = t753;

    // 0xa4813dcc7e20ff9b: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t754;
    *(uint8_t*)0x96448286a978de4d = t754;

    // 0xa4813dcc7e20ff9d: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t755;
    *(uint8_t*)0x96448286a978de4d = t755;

    // 0xa4813dcc7e20ff9f: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t756;
    *(uint8_t*)0x96448286a978de4d = t756;

    // 0xa4813dcc7e20ffa1: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t757;
    *(uint8_t*)0x96448286a978de4d = t757;

    // 0xa4813dcc7e20ffa3: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t758;
    *(uint8_t*)0x96448286a978de4d = t758;

    // 0xa4813dcc7e20ffa5: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t759;
    *(uint8_t*)0x96448286a978de4d = t759;

    // 0xa4813dcc7e20ffa7: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t760;
    *(uint8_t*)0x96448286a978de4d = t760;

    // 0xa4813dcc7e20ffa9: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t761;
    *(uint8_t*)0x96448286a978de4d = t761;

    // 0xa4813dcc7e20ffab: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t762;
    *(uint8_t*)0x96448286a978de4d = t762;

    // 0xa4813dcc7e20ffad: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t763;
    *(uint8_t*)0x96448286a978de4d = t763;

    // 0xa4813dcc7e20ffaf: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t764;
    *(uint8_t*)0x96448286a978de4d = t764;

    // 0xa4813dcc7e20ffb1: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t765;
    *(uint8_t*)0x96448286a978de4d = t765;

    // 0xa4813dcc7e20ffb3: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t766;
    *(uint8_t*)0x96448286a978de4d = t766;

    // 0xa4813dcc7e20ffb5: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t767;
    *(uint8_t*)0x96448286a978de4d = t767;

    // 0xa4813dcc7e20ffb7: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t768;
    *(uint8_t*)0x96448286a978de4d = t768;

    // 0xa4813dcc7e20ffb9: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t769;
    *(uint8_t*)0x96448286a978de4d = t769;

    // 0xa4813dcc7e20ffbb: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t770;
    *(uint8_t*)0x96448286a978de4d = t770;

    // 0xa4813dcc7e20ffbd: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t771;
    *(uint8_t*)0x96448286a978de4d = t771;

    // 0xa4813dcc7e20ffbf: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t772;
    *(uint8_t*)0x96448286a978de4d = t772;

    // 0xa4813dcc7e20ffc1: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t773;
    *(uint8_t*)0x96448286a978de4d = t773;

    // 0xa4813dcc7e20ffc3: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t774;
    *(uint8_t*)0x96448286a978de4d = t774;

    // 0xa4813dcc7e20ffc5: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t775;
    *(uint8_t*)0x96448286a978de4d = t775;

    // 0xa4813dcc7e20ffc7: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t776;
    *(uint8_t*)0x96448286a978de4d = t776;

    // 0xa4813dcc7e20ffc9: add byte ptr [rax], al
    *(uint8_t*)0x96448286a978de4d = t777;
    *(uint8_t*)0x96448286a978de4d = t777;
```
