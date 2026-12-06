# Devirtualized pseudocode — chain driver_14043ed85

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043ed85` |
| seed | `0x3edf074a7bbb9bd` |
| insns_emulated | `4000` |
| expected_insns | `1643` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257b6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1557 |
| raw mem_writes | 6275 |
| stmts after lifting | 3396 |
| constant-only writes before fold | 2034 |
| constant-only writes after fold  | 2034 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1379 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257b8
```

## CSE common sub-expressions

```
    t1 = (v5934 * v5936)
    t2 = (v5936 - v5942)
    t3 = (v5938 - v5942)
    t4 = (v6012 - v5986)
    t5 = (v5986 + v5942)
    t6 = (v5151 - v6059)
    t7 = (v6061 - v6052)
    t8 = (v6077 + v6069)
    t9 = (v6097 + v6119)
   t10 = (v6157 - v6159)
   t11 = (v6181 - v6183)
   t12 = (v6227 - v6225)
   t13 = (v6229 - v6218)
   t14 = (v6247 + v6245)
   t15 = (v6285 + v6257)
   t16 = (v6426 - v5270)
   t17 = concat(extract<63:8>(v6293), 0x1)
   t18 = concat(extract<63:8>(v6293), 0x0)
   t19 = (v6637 + v5270)
   t20 = (v6662 - v6660)
   t21 = (v6697 - v6695)
   t22 = (v6730 - v6732)
   t23 = (v6780 + v6788)
   t24 = (v6790 - v6769)
   t25 = (v6804 * v6788)
   t26 = (v6806 + v6780)
   t27 = (v6810 - v6769)
   t28 = (v6818 - v6800)
   t29 = (v6834 + v6800)
   t30 = (v6850 + v6842)
   t31 = (v7873 ^ v7871)
   t32 = (v7877 * v7871)
   t33 = (v7888 >> 0x3c)
   t34 = (v7897 >> 0x20)
   t35 = (v7899 >> (zext<64>(extract<7:0>(v7890)) & 0x3f))
   t36 = (v7906 ^ v7884)
   t37 = (v7923 * v7871)
   t38 = (v7936 ^ v7934)
   t39 = (v7940 * v7934)
   t40 = (v7951 >> 0x3c)
   t41 = (v7960 >> 0x20)
   t42 = (v7962 >> (zext<64>(extract<7:0>(v7953)) & 0x3f))
   t43 = (v7969 ^ v7947)
   t44 = (v7976 * v7934)
   t45 = (v7983 ^ v7930)
   t46 = (v7996 ^ v7994)
   t47 = (v7998 * v7994)
   t48 = (v8009 >> 0x3c)
   t49 = (v8018 >> 0x20)
   t50 = (v8020 >> (zext<64>(extract<7:0>(v8011)) & 0x3f))
   t51 = (v8034 + v7987)
   t52 = (v8027 ^ v8005)
   t53 = (v8044 * v7994)
   t54 = (v8051 ^ v7930)
   t55 = (v8064 ^ v8062)
   t56 = (v8077 * v8062)
   t57 = (v8088 >> 0x3c)
   t58 = (v8097 >> 0x20)
   t59 = (v8099 >> (zext<64>(extract<7:0>(v8090)) & 0x3f))
   t60 = (v8113 ^ v8055)
   t61 = (v8106 ^ v8084)
   t62 = (v8122 * v8062)
   t63 = (v8129 ^ v7930)
   t64 = (v8140 ^ v8133)
   t65 = (v8142 | v8115)
   t66 = concat(0x0, ((v8184 == 1) ? 0x1 : 0x0))
   t67 = (v8190 ^ v8188)
   t68 = (v8192 * v8188)
   t69 = (v8203 >> 0x3c)
   t70 = (v8212 >> 0x20)
   t71 = (v8214 >> (zext<64>(extract<7:0>(v8205)) & 0x3f))
   t72 = (v8221 ^ v8199)
   t73 = (v8228 * v8188)
   t74 = (v8235 ^ v7930)
   t75 = concat(0x0, ((v8261 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v8362)
   t77 = (v8363 * v8036)
   t78 = (v8603 - v8410)
   t79 = (v8605 + 0x92ef5)
   t80 = (v8621 + v8410)
   t81 = (v8842 - v8834)
   t82 = (v8852 + v8844)
   t83 = (v8876 ^ v8874)
   t84 = (v8878 * v8874)
   t85 = (v8889 >> 0x3c)
   t86 = (v8898 >> 0x20)
   t87 = (v8900 >> (zext<64>(extract<7:0>(v8891)) & 0x3f))
   t88 = (v8907 ^ v8885)
   t89 = (v8923 ^ v8921)
   t90 = (v8925 * v8921)
   t91 = (v8936 >> 0x3c)
   t92 = (v8945 >> 0x20)
   t93 = (v8947 >> (zext<64>(extract<7:0>(v8938)) & 0x3f))
   t94 = (v8914 * v8874)
   t95 = (v8954 ^ v8932)
   t96 = (v8965 * v8921)
   t97 = (v8961 ^ v8972)
   t98 = (v8985 ^ v8983)
   t99 = (v8987 * v8983)
  t100 = (v8998 >> 0x3c)
  t101 = (v9007 >> 0x20)
  t102 = (v9009 >> (zext<64>(extract<7:0>(v9000)) & 0x3f))
  t103 = (v9023 ^ v8976)
  t104 = (v9016 ^ v8994)
  t105 = (v9032 * v8983)
  t106 = (v9039 ^ v8972)
  t107 = (v9050 ^ v9043)
  t108 = (v9052 | v9025)
  t109 = (v9068 ^ v9066)
  t110 = (v9081 * v9066)
  t111 = (v9092 >> 0x3c)
  t112 = (v9101 >> 0x20)
  t113 = (v9103 >> (zext<64>(extract<7:0>(v9094)) & 0x3f))
  t114 = (v9110 ^ v9088)
  t115 = (v9117 * v9066)
  t116 = (v9124 ^ v8972)
  t117 = (v9135 ^ v9128)
  t118 = (v9164 - v8866)
  t119 = (v9137 | v9059)
  t120 = concat(0x0, ((v9203 == 1) ? 0x1 : 0x0))
  t121 = (v9211 ^ v9209)
  t122 = (v9213 * v9209)
  t123 = (v9224 >> 0x3c)
  t124 = (v9233 >> 0x20)
  t125 = (v9235 >> (zext<64>(extract<7:0>(v9226)) & 0x3f))
  t126 = (v9242 ^ v9220)
  t127 = (v9267 * v9209)
  t128 = (v9274 ^ v8972)
  t129 = (v9296 - v8866)
  t130 = (v9314 + v9306)
  t131 = (v9636 - v9628)
  t132 = (v9753 - v8866)
  t133 = (v9787 + v9779)
  t134 = (v9628 + v8274)
  t135 = (v9805 + v9830)
  t136 = -(v9887)
  t137 = (v9917 + v9887)
  t138 = (v9938 * v9940)
  t139 = (v9940 - v9921)
  t140 = (v9942 - v9921)
  t141 = (v10040 - v10038)
  t142 = zext<?>(v10201)
  t143 = zext<?>(v10209)
  t144 = zext<?>(v10235)
  t145 = (v10268 >> 0x1e)
  t146 = zext<?>(v10279)
  t147 = zext<?>(v10282)
  t148 = concat(0x0, (((~(v10299) & ~(v10303)) == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((~(v10316) & ~(v10320)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v10324)
  t151 = zext<?>(v10335)
  t152 = zext<?>(v10343)
  t153 = zext<?>(v10352)
  t154 = zext<?>(v10361)
  t155 = (v10353 << 0x1e)
  t156 = (v10383 >> 0x3c)
  t157 = concat(0x0, extract<7:0>(v10385))
  t158 = zext<?>(v10437)
  t159 = concat(extract<63:8>(v10438), ((v10451 == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, ((((~(v10299) & ~(v10303)) == 1) ? 0x1 : 0x0) & ((v10451 == 1) ? 0x1 : 0x0)))
  t161 = concat(0x0, (((((~(v10299) & ~(v10303)) == 1) ? 0x1 : 0x0) & ((v10451 == 1) ? 0x1 : 0x0)) | (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0)))
  t162 = concat(extract<63:8>(v10503), (((~(v10471) & ~(v10475)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v10518)
  t164 = zext<?>(v10527)
  t165 = concat(extract<63:8>(v10362), ((v10541 == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, (extract<7:0>(v10385) + (((((~(v10299) & ~(v10303)) == 1) ? 0x1 : 0x0) & ((v10451 == 1) ? 0x1 : 0x0)) | (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0))))
  t167 = concat(0x0, ((((~(v10316) & ~(v10320)) == 1) ? 0x1 : 0x0) & ((v10541 == 1) ? 0x1 : 0x0)))
  t168 = concat(0x0, (((((~(v10316) & ~(v10320)) == 1) ? 0x1 : 0x0) & ((v10541 == 1) ? 0x1 : 0x0)) | (((~(v10471) & ~(v10475)) == 1) ? 0x1 : 0x0)))
  t169 = concat(0x0, ((((((~(v10316) & ~(v10320)) == 1) ? 0x1 : 0x0) & ((v10541 == 1) ? 0x1 : 0x0)) | (((~(v10471) & ~(v10475)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10385)))
  t170 = concat(0x0, ((extract<7:0>(v10385) + (((((~(v10299) & ~(v10303)) == 1) ? 0x1 : 0x0) & ((v10451 == 1) ? 0x1 : 0x0)) | (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0))) - ((((((~(v10316) & ~(v10320)) == 1) ? 0x1 : 0x0) & ((v10541 == 1) ? 0x1 : 0x0)) | (((~(v10471) & ~(v10475)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10385))))
  t171 = (v10591 & v10376)
  t172 = zext<?>(v10601)
  t173 = (v10602 << 0x3c)
  t174 = (v10593 | v10604)
  t175 = (v10638 - v10611)
  t176 = (v10704 - v10611)
  t177 = (v10834 * v10836)
  t178 = (v11008 + v9278)
  t179 = (v11241 + v10477)
  t180 = (v11423 * v11421)
  t181 = (v11429 >> 0x20)
  t182 = (v11438 >> 0x3c)
  t183 = (v11431 >> (zext<64>(extract<7:0>(v11440)) & 0x3f))
  t184 = (v11447 ^ v11425)
  t185 = (v11456 * v11421)
  t186 = (v11463 ^ v11417)
  t187 = (v11419 << 0x30)
  t188 = (v11474 | v11313)
  t189 = (v11488 * v11467)
  t190 = -(v11490)
  t191 = (v11506 * v11467)
  t192 = (v11512 ^ v11417)
  t193 = (v11514 ^ v11508)
  t194 = (v11528 * v11467)
  t195 = (v11534 - v11530)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v5138)
  t281 = extract<55:48>(v5138)
  t282 = extract<47:40>(v5138)
  t283 = extract<39:32>(v5138)
  t284 = extract<31:24>(v5138)
  t285 = extract<23:16>(v5138)
  t286 = extract<15:8>(v5138)
  t287 = extract<63:56>(v5153)
  t288 = extract<55:48>(v5153)
  t289 = extract<47:40>(v5153)
  t290 = extract<39:32>(v5153)
  t291 = extract<31:24>(v5153)
  t292 = extract<23:16>(v5153)
  t293 = extract<15:8>(v5153)
  t294 = extract<63:56>(v5166)
  t295 = extract<55:48>(v5166)
  t296 = extract<47:40>(v5166)
  t297 = extract<39:32>(v5166)
  t298 = extract<31:24>(v5166)
  t299 = extract<23:16>(v5166)
  t300 = extract<15:8>(v5166)
  t301 = extract<63:56>(v5192)
  t302 = extract<55:48>(v5192)
  t303 = extract<47:40>(v5192)
  t304 = extract<39:32>(v5192)
  t305 = extract<31:24>(v5192)
  t306 = extract<23:16>(v5192)
  t307 = extract<15:8>(v5192)
  t308 = extract<63:56>(v5205)
  t309 = extract<55:48>(v5205)
  t310 = extract<47:40>(v5205)
  t311 = extract<39:32>(v5205)
  t312 = extract<31:24>(v5205)
  t313 = extract<23:16>(v5205)
  t314 = extract<15:8>(v5205)
  t315 = extract<63:56>(v5218)
  t316 = extract<55:48>(v5218)
  t317 = extract<47:40>(v5218)
  t318 = extract<39:32>(v5218)
  t319 = extract<31:24>(v5218)
  t320 = extract<23:16>(v5218)
  t321 = extract<15:8>(v5218)
  t322 = extract<63:56>(v5231)
  t323 = extract<55:48>(v5231)
  t324 = extract<47:40>(v5231)
  t325 = extract<39:32>(v5231)
  t326 = extract<31:24>(v5231)
  t327 = extract<23:16>(v5231)
  t328 = extract<15:8>(v5231)
  t329 = extract<63:56>(v5244)
  t330 = extract<55:48>(v5244)
  t331 = extract<47:40>(v5244)
  t332 = extract<39:32>(v5244)
  t333 = extract<31:24>(v5244)
  t334 = extract<23:16>(v5244)
  t335 = extract<15:8>(v5244)
  t336 = extract<63:56>(v5257)
  t337 = extract<55:48>(v5257)
  t338 = extract<47:40>(v5257)
  t339 = extract<39:32>(v5257)
  t340 = extract<31:24>(v5257)
  t341 = extract<23:16>(v5257)
  t342 = extract<15:8>(v5257)
  t343 = extract<63:56>(v6197)
  t344 = extract<55:48>(v6197)
  t345 = extract<47:40>(v6197)
  t346 = extract<39:32>(v6197)
  t347 = extract<31:24>(v6197)
  t348 = extract<23:16>(v6197)
  t349 = extract<15:8>(v6197)
  t350 = extract<63:56>(v6428)
  t351 = extract<55:48>(v6428)
  t352 = extract<47:40>(v6428)
  t353 = extract<39:32>(v6428)
  t354 = extract<31:24>(v6428)
  t355 = extract<23:16>(v6428)
  t356 = extract<15:8>(v6428)
  t357 = extract<63:56>(v6040)
  t358 = extract<55:48>(v6040)
  t359 = extract<47:40>(v6040)
  t360 = extract<39:32>(v6040)
  t361 = extract<31:24>(v6040)
  t362 = extract<23:16>(v6040)
  t363 = extract<15:8>(v6040)
  t364 = extract<63:56>(v6123)
  t365 = extract<55:48>(v6123)
  t366 = extract<47:40>(v6123)
  t367 = extract<39:32>(v6123)
  t368 = extract<31:24>(v6123)
  t369 = extract<23:16>(v6123)
  t370 = extract<15:8>(v6123)
  t371 = extract<63:56>(v6173)
  t372 = extract<55:48>(v6173)
  t373 = extract<47:40>(v6173)
  t374 = extract<39:32>(v6173)
  t375 = extract<31:24>(v6173)
  t376 = extract<23:16>(v6173)
  t377 = extract<15:8>(v6173)
  t378 = extract<63:56>(v6530)
  t379 = extract<55:48>(v6530)
  t380 = extract<47:40>(v6530)
  t381 = extract<39:32>(v6530)
  t382 = extract<31:24>(v6530)
  t383 = extract<23:16>(v6530)
  t384 = extract<15:8>(v6530)
  t385 = extract<63:56>(v6293)
  t386 = extract<55:48>(v6293)
  t387 = extract<47:40>(v6293)
  t388 = extract<39:32>(v6293)
  t389 = extract<31:24>(v6293)
  t390 = extract<23:16>(v6293)
  t391 = extract<15:8>(v6293)
  t392 = extract<63:56>(v6641)
  t393 = extract<55:48>(v6641)
  t394 = extract<47:40>(v6641)
  t395 = extract<39:32>(v6641)
  t396 = extract<31:24>(v6641)
  t397 = extract<23:16>(v6641)
  t398 = extract<15:8>(v6641)
  t399 = extract<63:56>(v6676)
  t400 = extract<55:48>(v6676)
  t401 = extract<47:40>(v6676)
  t402 = extract<39:32>(v6676)
  t403 = extract<31:24>(v6676)
  t404 = extract<23:16>(v6676)
  t405 = extract<15:8>(v6676)
  t406 = extract<63:56>(v6711)
  t407 = extract<55:48>(v6711)
  t408 = extract<47:40>(v6711)
  t409 = extract<39:32>(v6711)
  t410 = extract<31:24>(v6711)
  t411 = extract<23:16>(v6711)
  t412 = extract<15:8>(v6711)
  t413 = extract<63:56>(v6746)
  t414 = extract<55:48>(v6746)
  t415 = extract<47:40>(v6746)
  t416 = extract<39:32>(v6746)
  t417 = extract<31:24>(v6746)
  t418 = extract<23:16>(v6746)
  t419 = extract<15:8>(v6746)
  t420 = extract<63:56>(v6864)
  t421 = extract<55:48>(v6864)
  t422 = extract<47:40>(v6864)
  t423 = extract<39:32>(v6864)
  t424 = extract<31:24>(v6864)
  t425 = extract<23:16>(v6864)
  t426 = extract<15:8>(v6864)
  t427 = extract<63:56>(v7226)
  t428 = extract<55:48>(v7226)
  t429 = extract<47:40>(v7226)
  t430 = extract<39:32>(v7226)
  t431 = extract<31:24>(v7226)
  t432 = extract<23:16>(v7226)
  t433 = extract<15:8>(v7226)
  t434 = extract<63:56>(v7938)
  t435 = extract<55:48>(v7938)
  t436 = extract<47:40>(v7938)
  t437 = extract<39:32>(v7938)
  t438 = extract<31:24>(v7938)
  t439 = extract<23:16>(v7938)
  t440 = extract<15:8>(v7938)
  t441 = (v8239 - v8246)
  t442 = extract<63:56>(v8289)
  t443 = extract<55:48>(v8289)
  t444 = extract<47:40>(v8289)
  t445 = extract<39:32>(v8289)
  t446 = extract<31:24>(v8289)
  t447 = extract<23:16>(v8289)
  t448 = extract<15:8>(v8289)
  t449 = extract<63:56>(v8304)
  t450 = extract<55:48>(v8304)
  t451 = extract<47:40>(v8304)
  t452 = extract<39:32>(v8304)
  t453 = extract<31:24>(v8304)
  t454 = extract<23:16>(v8304)
  t455 = extract<15:8>(v8304)
  t456 = extract<63:56>(v8317)
  t457 = extract<55:48>(v8317)
  t458 = extract<47:40>(v8317)
  t459 = extract<39:32>(v8317)
  t460 = extract<31:24>(v8317)
  t461 = extract<23:16>(v8317)
  t462 = extract<15:8>(v8317)
  t463 = extract<63:56>(v8330)
  t464 = extract<55:48>(v8330)
  t465 = extract<47:40>(v8330)
  t466 = extract<39:32>(v8330)
  t467 = extract<31:24>(v8330)
  t468 = extract<23:16>(v8330)
  t469 = extract<15:8>(v8330)
  t470 = extract<63:56>(v8343)
  t471 = extract<55:48>(v8343)
  t472 = extract<47:40>(v8343)
  t473 = extract<39:32>(v8343)
  t474 = extract<31:24>(v8343)
  t475 = extract<23:16>(v8343)
  t476 = extract<15:8>(v8343)
  t477 = (extract<31:0>(v8360) & extract<31:0>(v8186))
  t478 = extract<63:56>(v8287)
  t479 = extract<55:48>(v8287)
  t480 = extract<47:40>(v8287)
  t481 = extract<39:32>(v8287)
  t482 = extract<31:24>(v8287)
  t483 = extract<23:16>(v8287)
  t484 = extract<15:8>(v8287)
  t485 = extract<63:56>(v9278)
  t486 = extract<55:48>(v9278)
  t487 = extract<47:40>(v9278)
  t488 = extract<39:32>(v9278)
  t489 = extract<31:24>(v9278)
  t490 = extract<23:16>(v9278)
  t491 = extract<15:8>(v9278)
  t492 = extract<63:56>(v9840)
  t493 = extract<55:48>(v9840)
  t494 = extract<47:40>(v9840)
  t495 = extract<39:32>(v9840)
  t496 = extract<31:24>(v9840)
  t497 = extract<23:16>(v9840)
  t498 = extract<15:8>(v9840)
  t499 = extract<63:56>(v10178)
  t500 = extract<55:48>(v10178)
  t501 = extract<47:40>(v10178)
  t502 = extract<39:32>(v10178)
  t503 = extract<31:24>(v10178)
  t504 = extract<23:16>(v10178)
  t505 = extract<15:8>(v10178)
  t506 = extract<31:0>(v10199)
  t507 = (v10209 & 0x3fffffff)
  t508 = extract<31:0>(v10272)
  t509 = -(v10235)
  t510 = (v10279 + extract<31:0>(v10305))
  t511 = (v10324 & 0x3fffffff)
  t512 = (v10324 - v10282)
  t513 = (v10343 - extract<31:0>(v10322))
  t514 = (0x3fffffff & v10352)
  t515 = -(v10335)
  t516 = (extract<31:0>(v10272) + extract<31:0>(v10305))
  t517 = (v10437 & 0x3fffffff)
  t518 = (v10361 - v10335)
  t519 = extract<63:56>(v10477)
  t520 = extract<55:48>(v10477)
  t521 = extract<47:40>(v10477)
  t522 = extract<39:32>(v10477)
  t523 = extract<31:24>(v10477)
  t524 = extract<23:16>(v10477)
  t525 = extract<15:8>(v10477)
  t526 = extract<63:56>(v10021)
  t527 = extract<55:48>(v10021)
  t528 = extract<47:40>(v10021)
  t529 = extract<39:32>(v10021)
  t530 = extract<31:24>(v10021)
  t531 = extract<23:16>(v10021)
  t532 = extract<15:8>(v10021)
  t533 = extract<63:56>(v10503)
  t534 = extract<55:48>(v10503)
  t535 = extract<47:40>(v10503)
  t536 = extract<39:32>(v10503)
  t537 = extract<31:24>(v10503)
  t538 = extract<23:16>(v10503)
  t539 = extract<15:8>(v10503)
  t540 = (v10282 + extract<31:0>(v10322))
  t541 = -(v10518)
  t542 = (v10527 & 0x3fffffff)
  t543 = ((extract<7:0>(v10385) + (((((~(v10299) & ~(v10303)) == 1) ? 0x1 : 0x0) & ((v10451 == 1) ? 0x1 : 0x0)) | (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0))) - ((((((~(v10316) & ~(v10320)) == 1) ? 0x1 : 0x0) & ((v10541 == 1) ? 0x1 : 0x0)) | (((~(v10471) & ~(v10475)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10385)))
  t544 = zext<?>(v10600)
  t545 = extract<63:56>(v10652)
  t546 = extract<55:48>(v10652)
  t547 = extract<47:40>(v10652)
  t548 = extract<39:32>(v10652)
  t549 = extract<31:24>(v10652)
  t550 = extract<23:16>(v10652)
  t551 = extract<15:8>(v10652)
  t552 = extract<63:56>(v10718)
  t553 = extract<55:48>(v10718)
  t554 = extract<47:40>(v10718)
  t555 = extract<39:32>(v10718)
  t556 = extract<31:24>(v10718)
  t557 = extract<23:16>(v10718)
  t558 = extract<15:8>(v10718)
  t559 = extract<63:56>(v11295)
  t560 = extract<55:48>(v11295)
  t561 = extract<47:40>(v11295)
  t562 = extract<39:32>(v11295)
  t563 = extract<31:24>(v11295)
  t564 = extract<23:16>(v11295)
  t565 = extract<15:8>(v11295)
  t566 = extract<63:56>(v11303)
  t567 = extract<55:48>(v11303)
  t568 = extract<47:40>(v11303)
  t569 = extract<39:32>(v11303)
  t570 = extract<31:24>(v11303)
  t571 = extract<23:16>(v11303)
  t572 = extract<15:8>(v11303)
  t573 = extract<63:56>(v11335)
  t574 = extract<55:48>(v11335)
  t575 = extract<47:40>(v11335)
  t576 = extract<39:32>(v11335)
  t577 = extract<31:24>(v11335)
  t578 = extract<23:16>(v11335)
  t579 = extract<15:8>(v11335)
  t580 = extract<63:56>(v11333)
  t581 = extract<55:48>(v11333)
  t582 = extract<47:40>(v11333)
  t583 = extract<39:32>(v11333)
  t584 = extract<31:24>(v11333)
  t585 = extract<23:16>(v11333)
  t586 = extract<15:8>(v11333)
  t587 = extract<7:0>(v11481)
  t588 = (0x2 * extract<7:0>(v11481))
  t589 = (0x3 * extract<7:0>(v11481))
  t590 = (0x4 * extract<7:0>(v11481))
  t591 = (0x5 * extract<7:0>(v11481))
  t592 = (0x6 * extract<7:0>(v11481))
  t593 = (0x7 * extract<7:0>(v11481))
  t594 = (0x8 * extract<7:0>(v11481))
  t595 = (0x9 * extract<7:0>(v11481))
  t596 = (0xa * extract<7:0>(v11481))
  t597 = (0xb * extract<7:0>(v11481))
  t598 = (0xc * extract<7:0>(v11481))
  t599 = (0xd * extract<7:0>(v11481))
  t600 = (0xe * extract<7:0>(v11481))
  t601 = (0xf * extract<7:0>(v11481))
  t602 = (0x10 * extract<7:0>(v11481))
  t603 = (0x11 * extract<7:0>(v11481))
  t604 = (0x12 * extract<7:0>(v11481))
  t605 = (0x13 * extract<7:0>(v11481))
  t606 = (0x14 * extract<7:0>(v11481))
  t607 = (0x15 * extract<7:0>(v11481))
  t608 = (0x16 * extract<7:0>(v11481))
  t609 = (0x17 * extract<7:0>(v11481))
  t610 = (0x18 * extract<7:0>(v11481))
  t611 = (0x19 * extract<7:0>(v11481))
  t612 = (0x1a * extract<7:0>(v11481))
  t613 = (0x1b * extract<7:0>(v11481))
  t614 = (0x1c * extract<7:0>(v11481))
  t615 = (0x1d * extract<7:0>(v11481))
  t616 = (0x1e * extract<7:0>(v11481))
  t617 = (0x1f * extract<7:0>(v11481))
  t618 = (0x20 * extract<7:0>(v11481))
  t619 = (0x21 * extract<7:0>(v11481))
  t620 = (0x22 * extract<7:0>(v11481))
  t621 = (0x23 * extract<7:0>(v11481))
  t622 = (0x24 * extract<7:0>(v11481))
  t623 = (0x25 * extract<7:0>(v11481))
  t624 = (0x26 * extract<7:0>(v11481))
  t625 = (0x27 * extract<7:0>(v11481))
  t626 = (0x28 * extract<7:0>(v11481))
  t627 = (0x29 * extract<7:0>(v11481))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142668921: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409d15e7: mov rbp, rsp
    rbp = v2783;

    // 0x1409d15f1: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1409d1600: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1409d1653: imul rax, rdx
    rax = v2893;

    // 0x1409d1669: mov r11, rdx
    r11 = v2922;

    // 0x1409d1687: mov rdx, rsi
    rdx = v2805;

    // 0x1409d16ab: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1409d16c1: mov rsi, r9
    rsi = v2999;

    // 0x1409d16d2: mov rax, rsi
    rax = v3034;

    // 0x1409d16d8: mov rcx, rax
    rcx = v3045;

    // 0x1409d16db: add r10, rdi
    r10 = v3024;

    // 0x1409d1716: add rax, rcx
    rax = v3050;

    // 0x1409d1749: mov rsi, rax
    rsi = v3135;

    // 0x1409d1754: mov r10, rax
    r10 = v3135;

    // 0x1409d178b: mov rcx, rax
    rcx = v3135;

    // 0x1409d17ca: or rdx, rax
    rdx = v3408;

    // 0x1409d180f: mov rdx, rcx
    rdx = v3491;

    // 0x1409d182c: mov rsi, rcx
    rsi = v3512;

    // 0x1409d1849: mov r10, rcx
    r10 = v3533;

    // 0x1409d1866: mov r11, rcx
    r11 = v3554;

    // 0x1409d189d: mov r9, rcx
    r9 = v3594;

    // 0x1409d18ba: mov rdi, rcx
    rdi = v3615;

    // 0x1409d18d2: mov r15, rdx
    r15 = v3646;

    // 0x1409d18fc: mov rdx, r10
    rdx = v3721;

    // 0x1409d1906: mov rcx, rdx
    rcx = v3734;

    // 0x1409d190d: mov rsi, rdx
    rsi = v3734;

    // 0x1409d191a: mov r11, r9
    r11 = v3763;

    // 0x1409d1920: mov r14, rdi
    r14 = v3773;

    // 0x1409d1938: mov rsi, r10
    rsi = v3721;

    // 0x1409d1942: mov rcx, rsi
    rcx = v3816;

    // 0x1409d1949: mov rdx, rsi
    rdx = v3816;

    // 0x1409d195d: mov r8, r10
    r8 = v3721;

    // 0x1409d1967: mov rcx, r8
    rcx = v3856;

    // 0x1409d196e: mov r9, r8
    r9 = v3856;

    // 0x1409d19a0: mov r9, r10
    r9 = v3721;

    // 0x1409d19a3: mov rdi, r10
    rdi = v3721;

    // 0x1409d19ad: mov rcx, rdi
    rcx = v3936;

    // 0x1409d19b4: mov r8, rdi
    r8 = v3936;

    // 0x1409d19d5: mov rax, qword ptr [rbp - 0x40]
    rax = v2922;

    // 0x1409d19dd: add rbx, qword ptr [rbp - 0xa0]
    rbx = v3424;

    // 0x1409d19f0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3656;

    // 0x1409d19fc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3675;

    // 0x1409d1a08: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3694;

    // 0x1409d1a35: mov r10, qword ptr [rbp - 0x68]
    r10 = v3790;

    // 0x1409d1a5f: mov rdi, r9
    rdi = v3925;

    // 0x1409d1a62: mov r13, r9
    r13 = v3925;

    // 0x1409d1a6c: mov rcx, rdi
    rcx = v4187;

    // 0x1409d1a73: mov r8, rdi
    r8 = v4187;

    // 0x1409d1a9e: mov rbx, rcx
    rbx = v4248;

    // 0x1409d1ab2: mov r10, qword ptr [rbp - 0x90]
    r10 = v2999;

    // 0x1409d1ab9: mov rdx, r10
    rdx = v4270;

    // 0x1409d1abc: xor rdx, r8
    rdx = v4268;

    // 0x1409d1ac3: mov rcx, rdx
    rcx = v4281;

    // 0x1409d1aca: mov rsi, rdx
    rsi = v4281;

    // 0x1409d1ae1: mov r9, r10
    r9 = v4270;

    // 0x1409d1ae4: xor r9, rdi
    r9 = v4317;

    // 0x1409d1aeb: mov rcx, r9
    rcx = v4328;

    // 0x1409d1af2: mov rdx, r9
    rdx = v4328;

    // 0x1409d1b14: mov r8, r10
    r8 = v4270;

    // 0x1409d1b17: xor r8, rdi
    r8 = v4379;

    // 0x1409d1b1e: mov rcx, r8
    rcx = v4390;

    // 0x1409d1b25: mov r9, r8
    r9 = v4390;

    // 0x1409d1b57: mov rax, qword ptr [rbp - 0x28]
    rax = v2860;

    // 0x1409d1b5d: mov r11, qword ptr [rbp - 0x38]
    r11 = v2818;

    // 0x1409d1b6e: sub r8, r15
    r8 = v4472;

    // 0x1409d1b78: imul r8, rsi
    r8 = v4474;

    // 0x1409d1b93: mov rdi, r10
    rdi = v4270;

    // 0x1409d1b96: mov r14, r10
    r14 = v4270;

    // 0x1409d1b99: xor rdi, rsi
    rdi = v4519;

    // 0x1409d1ba0: mov rcx, rdi
    rcx = v4532;

    // 0x1409d1ba7: mov r9, rdi
    r9 = v4532;

    // 0x1409d1bdf: mov r10, rsi
    r10 = v4612;

    // 0x1409d1bf3: mov rdi, r14
    rdi = v4523;

    // 0x1409d1bf6: xor rdi, rsi
    rdi = v4632;

    // 0x1409d1bfd: mov rcx, rdi
    rcx = v4643;

    // 0x1409d1c04: mov r9, rdi
    r9 = v4643;

    // 0x1409d1c18: add r8, r15
    r8 = v4495;

    // 0x1409d1c3e: mov r10, r11
    r10 = v4463;

    // 0x1409d1c44: mov r11, rcx
    r11 = v4739;

    // 0x1409d1c51: mov rsi, r13
    rsi = v4178;

    // 0x1409d1c5b: mov rcx, rsi
    rcx = v4754;

    // 0x1409d1c62: mov rax, rsi
    rax = v4754;

    // 0x1409d1c6c: add rdi, r8
    rdi = v4690;

    // 0x1409d1c80: mov r8, r13
    r8 = v4178;

    // 0x1409d1c8a: mov rcx, r8
    rcx = v4813;

    // 0x1409d1c91: mov rdx, r8
    rdx = v4813;

    // 0x1409d1caf: mov r8, r13
    r8 = v4178;

    // 0x1409d1cb9: mov rcx, r8
    rcx = v4871;

    // 0x1409d1cc0: mov r9, r8
    r9 = v4871;

    // 0x1409d1cfb: mov rsi, r13
    rsi = v4178;

    // 0x1409d1d0c: mov rcx, rsi
    rcx = v4965;

    // 0x1409d1d13: mov r9, rsi
    r9 = v4965;

    // 0x1409d1d3a: mov r10, rdi
    r10 = v4783;

    // 0x1409d1d54: imul r9, rdx
    r9 = v5042;

    // 0x1409d1d6a: mov rsi, r13
    rsi = v4178;

    // 0x1409d1d74: mov rcx, rsi
    rcx = v5094;

    // 0x1409d1d7b: mov r14, rsi
    r14 = v5094;

    // 0x1409d1d85: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x1409d1d89: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x1409d1d93: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x1409d1d9e: mov r13, qword ptr [rbx + 0x30]
    r13 = v2050;

    // 0x1409d1da2: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x1409d1dad: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x1409d1dbb: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x1409d1dc9: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x1409d1dd7: mov rcx, qword ptr [rbx + 0x100]
    rcx = v2055;

    // 0x1409d1de2: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2057;

    // 0x1409d1df0: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x1409d1dfe: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x1409d1e09: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x1409d1e17: mov rcx, qword ptr [rbx + 0x198]
    rcx = v2729;

    // 0x1409d1e2f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3052;

    // 0x1409d1e33: mov r15, qword ptr [rbp - 0x58]
    r15 = v3998;

    // 0x1409d1e50: mov r15, r10
    r15 = v5032;

    // 0x1409d1e6a: add r9, rsi
    r9 = v5063;

    // 0x1409d1e81: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4017;

    // 0x1409d1e85: mov rcx, qword ptr [rcx + rax]
    rcx = v5287;

    // 0x1409d1e90: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4034;

    // 0x1409d1e94: mov rcx, qword ptr [rcx + rax]
    rcx = v5287;

    // 0x1409d1e9f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4051;

    // 0x1409d1ea3: mov rcx, qword ptr [rcx + rax]
    rcx = v5287;

    // 0x1409d1eab: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4068;

    // 0x1409d1eaf: mov rcx, qword ptr [rcx + rax]
    rcx = v5287;

    // 0x1409d1eb7: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4083;

    // 0x1409d1ebe: mov r14, qword ptr [rcx + rax]
    r14 = v5287;

    // 0x1409d1ecc: mov r10, r14
    r10 = v5469;

    // 0x1409d1ed6: mov rcx, r10
    rcx = v5482;

    // 0x1409d1edd: mov rax, r10
    rax = v5482;

    // 0x1409d1ef1: mov rbx, r14
    rbx = v5469;

    // 0x1409d1efb: mov rcx, rbx
    rcx = v5522;

    // 0x1409d1f02: mov r11, rbx
    r11 = v5522;

    // 0x1409d1f34: mov r11, r14
    r11 = v5469;

    // 0x1409d1f3e: mov rcx, r11
    rcx = v5600;

    // 0x1409d1f45: mov rbx, r11
    rbx = v5600;

    // 0x1409d1f66: mov r10, qword ptr [rbp - 0x38]
    r10 = v2818;

    // 0x1409d1f6d: mov r11, qword ptr [rbp - 0x40]
    r11 = v2922;

    // 0x1409d1f8f: mov rbx, r14
    rbx = v5469;

    // 0x1409d1f99: mov rcx, rbx
    rcx = v5702;

    // 0x1409d1fa0: mov r12, rbx
    r12 = v5702;

    // 0x1409d1fdb: mov rbx, r14
    rbx = v5469;

    // 0x1409d1fe5: mov rcx, rbx
    rcx = v5783;

    // 0x1409d1fec: mov r12, rbx
    r12 = v5783;

    // 0x1409d2007: sub r15, rsi
    r15 = v5841;

    // 0x1409d200a: sub r15, r8
    r15 = v5849;

    // 0x1409d2024: add rdi, r8
    rdi = v5883;

    // 0x1409d2034: mov rdi, r11
    rdi = v5765;

    // 0x1409d203b: add rcx, rax
    rcx = v5901;

    // 0x1409d204c: mov rax, qword ptr [rbp - 0xc0]
    rax = v5138;

    // 0x1409d2053: imul r9, rax
    r9 = t1;

    // 0x1409d2057: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5244;

    // 0x1409d205b: sub rax, rsi
    rax = t2;

    // 0x1409d205e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5050;

    // 0x1409d2062: mov r11, qword ptr [rbp - 0x80]
    r11 = v4482;

    // 0x1409d2066: or rcx, r11
    rcx = v5952;

    // 0x1409d2069: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4612;

    // 0x1409d2070: or rdx, qword ptr [rbp - 0xb0]
    rdx = v4248;

    // 0x1409d2077: or rcx, qword ptr [rbp - 0x30]
    rcx = v5956;

    // 0x1409d207b: or rcx, rdx
    rcx = v5972;

    // 0x1409d207e: imul rax, rcx
    rax = v5944;

    // 0x1409d2082: mov r15, rdi
    r15 = v5909;

    // 0x1409d2085: mov r8, rdi
    r8 = v5909;

    // 0x1409d208c: or r15, r10
    r15 = v5669;

    // 0x1409d208f: sub r9, rsi
    r9 = t3;

    // 0x1409d2092: sub r9, rax
    r9 = t4;

    // 0x1409d2095: add rax, rsi
    rax = t5;

    // 0x1409d209c: add r9, rax
    r9 = v6028;

    // 0x1409d20a9: mov r12, qword ptr [rbp - 0x38]
    r12 = v2818;

    // 0x1409d20b0: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2805;

    // 0x1409d20b7: sub r13, rbx
    r13 = t6;

    // 0x1409d20ba: sub r13, rax
    r13 = t7;

    // 0x1409d20c7: add rdi, r13
    rdi = t8;

    // 0x1409d20da: or r10, rcx
    r10 = v5979;

    // 0x1409d20dd: or r10, r8
    r10 = v6105;

    // 0x1409d20e0: imul rdi, r10
    rdi = v6079;

    // 0x1409d20e4: add rsi, rdi
    rsi = t9;

    // 0x1409d20e7: mov rax, qword ptr [rbp - 0xd8]
    rax = v4178;

    // 0x1409d20f5: add r14, rax
    r14 = v6131;

    // 0x1409d20f8: mov rax, qword ptr [rbp - 0x130]
    rax = v4098;

    // 0x1409d2103: mov r8, qword ptr [rax + rdi]
    r8 = v5287;

    // 0x1409d2107: mov rax, qword ptr [rbp - 0xc8]
    rax = v5153;

    // 0x1409d210e: sub r8, rax
    r8 = t10;

    // 0x1409d2115: add r8, rax
    r8 = v6159;

    // 0x1409d2118: mov rax, qword ptr [rbp - 0x10]
    rax = v5454;

    // 0x1409d211c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5166;

    // 0x1409d2123: sub rax, rdi
    rax = t11;

    // 0x1409d212a: add rax, rdi
    rax = v6183;

    // 0x1409d213e: mov rdi, rbx
    rdi = v6059;

    // 0x1409d2141: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5192;

    // 0x1409d2148: sub rbx, rdi
    rbx = t12;

    // 0x1409d214b: sub rbx, rax
    rbx = t13;

    // 0x1409d214e: mov r12, rbx
    r12 = v6237;

    // 0x1409d215b: add rbx, r12
    rbx = t14;

    // 0x1409d215e: imul rbx, r10
    rbx = v6249;

    // 0x1409d2162: mov r12, qword ptr [rbp - 0x140]
    r12 = v2950;

    // 0x1409d216d: add r12, rdi
    r12 = v6225;

    // 0x1409d2180: add rdi, rbx
    rdi = t15;

    // 0x1409d2183: or rdx, r11
    rdx = v5954;

    // 0x1409d2190: mov r10, qword ptr [rbp - 0x90]
    r10 = v2999;

    // 0x1409d21a9: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3424;

    // 0x1409d21b3: imul rdx, r10
    rdx = v6324;

    // 0x1409d21ba: sub rax, rbx
    rax = v6312;

    // 0x1409d21c2: add rdx, rax
    rdx = v6332;

    // 0x1409d21c8: sub r13, rbx
    r13 = v6318;

    // 0x1409d21cf: sub r13, rax
    r13 = v6372;

    // 0x1409d21d7: add rdx, r10
    rdx = v6390;

    // 0x1409d21da: sub r13, r10
    r13 = v6382;

    // 0x1409d21e1: add r13, rdx
    r13 = v6394;

    // 0x1409d21e4: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x1409d21ea: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5205;

    // 0x1409d21ee: sub rdx, qword ptr [rbp - 0x88]
    rdx = t16;

    // 0x1409d21fe: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4588;

    // 0x1409d220c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4113;

    // 0x1409d2217: mov rdx, qword ptr [rdx + r10]
    rdx = v5287;

    // 0x1409d221b: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x1409d221f: mov r11, qword ptr [rbp - 0x18]
    r11 = v5915;

    // 0x1409d2236: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6197;

    // 0x1409d2256: mov r12, r10
    r12 = v6471;

    // 0x1409d2259: setne dil
    rdi = t17;

    // 0x1409d225d: or dil, bl
    rdi = t17;

    // 0x1409d2260: and dil, al
    rdi = t18;

    // 0x1409d226d: mov r10, qword ptr [rbp - 0x68]
    r10 = v4130;

    // 0x1409d2274: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5050;

    // 0x1409d2278: imul r8, rsi
    r8 = v6598;

    // 0x1409d227c: mov r14, qword ptr [rbp - 0x30]
    r14 = v5300;

    // 0x1409d2280: or rsi, r14
    rsi = v6606;

    // 0x1409d2287: or rax, rsi
    rax = v6614;

    // 0x1409d228a: or rax, r15
    rax = v6623;

    // 0x1409d228d: imul rax, qword ptr [rbp - 0x28]
    rax = v6428;

    // 0x1409d2292: add rax, qword ptr [rbp - 0x88]
    rax = t19;

    // 0x1409d22a1: mov rax, qword ptr [rbp - 0x100]
    rax = v5218;

    // 0x1409d22a8: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5424;

    // 0x1409d22af: sub rdi, rax
    rdi = t20;

    // 0x1409d22b6: add rdi, rax
    rdi = v6660;

    // 0x1409d22c1: mov rax, qword ptr [rbp - 0x108]
    rax = v5231;

    // 0x1409d22c8: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5409;

    // 0x1409d22cf: sub rdi, rax
    rdi = t21;

    // 0x1409d22d6: add rdi, rax
    rdi = v6695;

    // 0x1409d22e1: mov rax, qword ptr [rbp - 0x50]
    rax = v5439;

    // 0x1409d22e5: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5244;

    // 0x1409d22e9: sub rax, rdi
    rax = t22;

    // 0x1409d22f0: add rax, rdi
    rax = v6732;

    // 0x1409d2305: mov r13, qword ptr [rbp - 0x38]
    r13 = v2818;

    // 0x1409d2316: mov r11, qword ptr [rbp - 0x118]
    r11 = v5179;

    // 0x1409d2320: mov rbx, qword ptr [rbp - 0x110]
    rbx = v5257;

    // 0x1409d2327: lea r9, [rdi + rbx]
    r9 = t23;

    // 0x1409d232b: sub r9, rax
    r9 = t24;

    // 0x1409d232e: imul r9, rcx
    r9 = v6792;

    // 0x1409d233c: imul rcx, rbx
    rcx = t25;

    // 0x1409d2340: add rcx, rdi
    rcx = t26;

    // 0x1409d2343: sub rcx, rax
    rcx = t27;

    // 0x1409d2346: sub rcx, r9
    rcx = t28;

    // 0x1409d234c: add rax, r9
    rax = t29;

    // 0x1409d2359: add rdi, rax
    rdi = t30;

    // 0x1409d2360: add rdi, rcx
    rdi = v6852;

    // 0x1409d236e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5329;

    // 0x1409d2389: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5125;

    // 0x1409d2390: sub rdx, rax
    rdx = v6915;

    // 0x1409d23a6: add r8, rax
    r8 = v6951;

    // 0x1409d23ba: add rax, rcx
    rax = v6969;

    // 0x1409d240a: add rcx, rax
    rcx = v7054;

    // 0x1409d2415: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4612;

    // 0x1409d241c: or rcx, qword ptr [rbp - 0x80]
    rcx = v4482;

    // 0x1409d2431: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4248;

    // 0x1409d2446: add rax, rdi
    rax = v7106;

    // 0x1409d2449: imul rax, rcx
    rax = v7108;

    // 0x1409d2461: imul rcx, rsi
    rcx = v7134;

    // 0x1409d2479: add rdx, r11
    rdx = v6778;

    // 0x1409d2482: add rdx, rsi
    rdx = v7184;

    // 0x1409d249d: pop rbp
    rbp = v2057;

    // 0x141b2fac9: mov rbp, rsp
    rbp = v7231;

    // 0x141b2fad3: mov r11, qword ptr [r12 + 0xa8]
    r11 = v6267;

    // 0x141b2fadb: mov r14, qword ptr [r12 + 0x198]
    r14 = v6981;

    // 0x141b2fb03: mov rdi, rsi
    rdi = v7283;

    // 0x141b2fb06: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141b2fb37: mov rbx, rdi
    rbx = v7285;

    // 0x141b2fb48: mov rdi, rcx
    rdi = v7346;

    // 0x141b2fb4e: mov r8, rdi
    r8 = v7350;

    // 0x141b2fb68: add rax, r9
    rax = v7382;

    // 0x141b2fb96: add r9, r8
    r9 = v7429;

    // 0x141b2fbc7: imul r8, rsi
    r8 = v7495;

    // 0x141b2fbe8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6414;

    // 0x141b2fbf6: mov r11, r9
    r11 = v7562;

    // 0x141b2fc1d: add r11, rdi
    r11 = v7570;

    // 0x141b2fc37: add r9, r8
    r9 = v7656;

    // 0x141b2fc3a: add rdx, r9
    rdx = v7660;

    // 0x141b2fc47: mov r8, rdx
    r8 = v7668;

    // 0x141b2fc4d: add r8, r8
    r8 = v7680;

    // 0x141b2fc50: add rcx, rdx
    rcx = v7676;

    // 0x141b2fc53: mov rdi, rcx
    rdi = v7695;

    // 0x141b2fc56: sub rcx, r8
    rcx = v7695;

    // 0x141b2fc63: mov r9, rdx
    r9 = v7668;

    // 0x141b2fc6f: mov r8, rdx
    r8 = v7668;

    // 0x141b2fcb5: mov rbx, r8
    rbx = v7824;

    // 0x141b2fcbf: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6173;

    // 0x141b2fcce: mov r9, rcx
    r9 = v7869;

    // 0x141b2fcd1: mov r10, rcx
    r10 = v7869;

    // 0x141b2fcd4: xor r9, r8
    r9 = t31;

    // 0x141b2fcd7: imul r9, r8
    r9 = t32;

    // 0x141b2fcdb: mov rcx, r9
    rcx = v7884;

    // 0x141b2fcde: shr rcx, 0x3c
    rcx = t33;

    // 0x141b2fce2: mov rdx, r9
    rdx = v7884;

    // 0x141b2fce5: shr rdx, 0x20
    rdx = t34;

    // 0x141b2fce9: shr rdx, cl
    rdx = t35;

    // 0x141b2fcf9: xor rdx, r9
    rdx = t36;

    // 0x141b2fcfc: imul rdx, r8
    rdx = t37;

    // 0x141b2fd0a: mov r8, r10
    r8 = v7875;

    // 0x141b2fd0d: mov r15, r10
    r15 = v7875;

    // 0x141b2fd10: xor r8, rdi
    r8 = t38;

    // 0x141b2fd13: imul r8, rdi
    r8 = t39;

    // 0x141b2fd17: mov rcx, r8
    rcx = v7947;

    // 0x141b2fd1a: shr rcx, 0x3c
    rcx = t40;

    // 0x141b2fd1e: mov r9, r8
    r9 = v7947;

    // 0x141b2fd21: shr r9, 0x20
    r9 = t41;

    // 0x141b2fd25: shr r9, cl
    r9 = t42;

    // 0x141b2fd28: xor r9, r8
    r9 = t43;

    // 0x141b2fd2b: imul r9, rdi
    r9 = t44;

    // 0x141b2fd2f: xor r9, rdx
    r9 = t45;

    // 0x141b2fd3c: mov r11, r15
    r11 = v7938;

    // 0x141b2fd3f: xor r11, r10
    r11 = t46;

    // 0x141b2fd42: imul r11, r10
    r11 = t47;

    // 0x141b2fd46: mov rcx, r11
    rcx = v8005;

    // 0x141b2fd49: shr rcx, 0x3c
    rcx = t48;

    // 0x141b2fd4d: mov r8, r11
    r8 = v8005;

    // 0x141b2fd50: shr r8, 0x20
    r8 = t49;

    // 0x141b2fd54: shr r8, cl
    r8 = t50;

    // 0x141b2fd61: add rdi, r9
    rdi = t51;

    // 0x141b2fd64: xor r8, r11
    r8 = t52;

    // 0x141b2fd67: imul r8, r10
    r8 = t53;

    // 0x141b2fd6b: xor r8, rdx
    r8 = t54;

    // 0x141b2fd78: mov r10, r15
    r10 = v7938;

    // 0x141b2fd7f: xor r10, r9
    r10 = t55;

    // 0x141b2fd82: imul r10, r9
    r10 = t56;

    // 0x141b2fd86: mov rcx, r10
    rcx = v8084;

    // 0x141b2fd89: shr rcx, 0x3c
    rcx = t57;

    // 0x141b2fd8d: mov r11, r10
    r11 = v8084;

    // 0x141b2fd90: shr r11, 0x20
    r11 = t58;

    // 0x141b2fd94: shr r11, cl
    r11 = t59;

    // 0x141b2fda1: xor rcx, r8
    rcx = t60;

    // 0x141b2fda4: xor r11, r10
    r11 = t61;

    // 0x141b2fda7: imul r11, r9
    r11 = t62;

    // 0x141b2fdab: xor r11, rdx
    r11 = t63;

    // 0x141b2fdb8: xor r8, r11
    r8 = t64;

    // 0x141b2fdbb: imul r13, rsi
    r13 = v7915;

    // 0x141b2fdcb: or r8, rcx
    r8 = t65;

    // 0x141b2fdce: sete bl
    rbx = t66;

    // 0x141b2fddb: mov r8, r15
    r8 = v7938;

    // 0x141b2fdde: xor r8, r13
    r8 = t67;

    // 0x141b2fde1: imul r8, r13
    r8 = t68;

    // 0x141b2fde5: mov rcx, r8
    rcx = v8199;

    // 0x141b2fde8: shr rcx, 0x3c
    rcx = t69;

    // 0x141b2fdec: mov r9, r8
    r9 = v8199;

    // 0x141b2fdef: shr r9, 0x20
    r9 = t70;

    // 0x141b2fdf3: shr r9, cl
    r9 = t71;

    // 0x141b2fdf6: xor r9, r8
    r9 = t72;

    // 0x141b2fdf9: imul r9, r13
    r9 = t73;

    // 0x141b2fdfd: xor r9, rdx
    r9 = t74;

    // 0x141b2fe16: mov rcx, qword ptr [r12]
    rcx = v6473;

    // 0x141b2fe1e: mov r15, qword ptr [r12 + 8]
    r15 = v6040;

    // 0x141b2fe23: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6123;

    // 0x141b2fe2c: mov r8, qword ptr [r12 + 0x48]
    r8 = v6145;

    // 0x141b2fe31: mov rcx, qword ptr [r12 + 0x88]
    rcx = v6530;

    // 0x141b2fe3d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v6293;

    // 0x141b2fe4c: mov rcx, qword ptr [r12 + 0x150]
    rcx = v6711;

    // 0x141b2fe58: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6864;

    // 0x141b2fe75: sete dl
    rdx = t75;

    // 0x141b2fe78: and edx, ebx
    rdx = t76;

    // 0x141b2fe84: mov r10, r11
    r10 = v8358;

    // 0x141b2fe87: xor r10, rax
    r10 = v8370;

    // 0x141b2fe8e: mov rcx, r10
    rcx = v8381;

    // 0x141b2fe95: mov r9, r10
    r9 = v8381;

    // 0x141b2fe9f: imul rdx, rdi
    rdx = t77;

    // 0x141b2feb4: mov r10, r11
    r10 = v8358;

    // 0x141b2feb7: xor r10, rdi
    r10 = v8425;

    // 0x141b2febe: mov rcx, r10
    rcx = v8436;

    // 0x141b2fec5: mov rax, r10
    rax = v8436;

    // 0x141b2fee6: mov rbx, rcx
    rbx = v8485;

    // 0x141b2fef7: mov r9, r11
    r9 = v8358;

    // 0x141b2fefa: xor r9, rdi
    r9 = v8505;

    // 0x141b2ff01: mov rcx, r9
    rcx = v8516;

    // 0x141b2ff08: mov r10, r9
    r10 = v8516;

    // 0x141b2ff40: sub r9, rdx
    r9 = t78;

    // 0x141b2ff43: add r9, 0x92ef5
    r9 = t79;

    // 0x141b2ff4a: imul r9, rcx
    r9 = v8613;

    // 0x141b2ff4e: mov rcx, rbx
    rcx = v8492;

    // 0x141b2ff61: mov r10, r11
    r10 = v8358;

    // 0x141b2ff64: mov r12, r11
    r12 = v8358;

    // 0x141b2ff6e: xor r10, rdi
    r10 = v8636;

    // 0x141b2ff75: mov rcx, r10
    rcx = v8660;

    // 0x141b2ff7c: mov r11, r10
    r11 = v8660;

    // 0x141b2ffac: mov r11, rcx
    r11 = v8741;

    // 0x141b2ffbd: mov r10, r12
    r10 = v8640;

    // 0x141b2ffc0: xor r10, rdi
    r10 = v8747;

    // 0x141b2ffc7: mov rcx, r10
    rcx = v8758;

    // 0x141b2ffce: mov rbx, r10
    rbx = v8758;

    // 0x141b2fff0: add r9, rdx
    r9 = t80;

    // 0x141b2fff3: mov rax, rbx
    rax = v8816;

    // 0x141b2fff6: sub rax, r9
    rax = t81;

    // 0x141b30003: add rsi, rax
    rsi = t82;

    // 0x141b3000a: add rsi, r9
    rsi = v8834;

    // 0x141b30017: mov rax, r15
    rax = v8287;

    // 0x141b3001a: xor rax, rdi
    rax = t83;

    // 0x141b3001d: imul rax, rdi
    rax = t84;

    // 0x141b30021: mov rcx, rax
    rcx = v8885;

    // 0x141b30024: shr rcx, 0x3c
    rcx = t85;

    // 0x141b30028: mov rdx, rax
    rdx = v8885;

    // 0x141b3002b: shr rdx, 0x20
    rdx = t86;

    // 0x141b3002f: shr rdx, cl
    rdx = t87;

    // 0x141b30032: xor rdx, rax
    rdx = t88;

    // 0x141b3003f: mov r10, r15
    r10 = v8287;

    // 0x141b30042: xor r10, r9
    r10 = t89;

    // 0x141b30045: imul r10, r9
    r10 = t90;

    // 0x141b30049: mov rcx, r10
    rcx = v8932;

    // 0x141b3004c: shr rcx, 0x3c
    rcx = t91;

    // 0x141b30050: mov rax, r10
    rax = v8932;

    // 0x141b30053: shr rax, 0x20
    rax = t92;

    // 0x141b30057: shr rax, cl
    rax = t93;

    // 0x141b3005a: imul rdx, rdi
    rdx = t94;

    // 0x141b3005e: xor rax, r10
    rax = t95;

    // 0x141b30061: imul rax, r9
    rax = t96;

    // 0x141b30065: xor rdx, rax
    rdx = t97;

    // 0x141b30072: mov r9, r15
    r9 = v8287;

    // 0x141b30075: xor r9, rdi
    r9 = t98;

    // 0x141b30078: imul r9, rdi
    r9 = t99;

    // 0x141b3007c: mov rcx, r9
    rcx = v8994;

    // 0x141b3007f: shr rcx, 0x3c
    rcx = t100;

    // 0x141b30083: mov r10, r9
    r10 = v8994;

    // 0x141b30086: shr r10, 0x20
    r10 = t101;

    // 0x141b3008a: shr r10, cl
    r10 = t102;

    // 0x141b30097: xor rcx, rdx
    rcx = t103;

    // 0x141b3009a: xor r10, r9
    r10 = t104;

    // 0x141b3009d: imul r10, rdi
    r10 = t105;

    // 0x141b300a1: xor r10, rax
    r10 = t106;

    // 0x141b300ae: xor rdi, r10
    rdi = t107;

    // 0x141b300b1: or rdi, rcx
    rdi = t108;

    // 0x141b300be: mov r9, r15
    r9 = v8287;

    // 0x141b300c5: xor r9, rdx
    r9 = t109;

    // 0x141b300c8: imul r9, rdx
    r9 = t110;

    // 0x141b300cc: mov rcx, r9
    rcx = v9088;

    // 0x141b300cf: shr rcx, 0x3c
    rcx = t111;

    // 0x141b300d3: mov r10, r9
    r10 = v9088;

    // 0x141b300d6: shr r10, 0x20
    r10 = t112;

    // 0x141b300da: shr r10, cl
    r10 = t113;

    // 0x141b300dd: xor r10, r9
    r10 = t114;

    // 0x141b300e0: imul r10, rdx
    r10 = t115;

    // 0x141b300e4: xor r10, rax
    r10 = t116;

    // 0x141b300f1: xor rcx, r10
    rcx = t117;

    // 0x141b300fe: mov r10, qword ptr [rbp - 8]
    r10 = v7285;

    // 0x141b3010f: sub rdx, rsi
    rdx = t118;

    // 0x141b30121: or rcx, rdi
    rcx = t119;

    // 0x141b30124: sete r9b
    r9 = t120;

    // 0x141b30128: mov r11, r9
    r11 = v9205;

    // 0x141b30135: mov r9, r15
    r9 = v8287;

    // 0x141b30138: xor r9, rdi
    r9 = t121;

    // 0x141b3013b: imul r9, rdi
    r9 = t122;

    // 0x141b3013f: mov rcx, r9
    rcx = v9220;

    // 0x141b30142: shr rcx, 0x3c
    rcx = t123;

    // 0x141b30146: mov rbx, r9
    rbx = v9220;

    // 0x141b30149: shr rbx, 0x20
    rbx = t124;

    // 0x141b3014d: shr rbx, cl
    rbx = t125;

    // 0x141b30157: xor rbx, r9
    rbx = t126;

    // 0x141b3015a: imul rbx, rdi
    rbx = t127;

    // 0x141b3015e: xor rbx, rax
    rbx = t128;

    // 0x141b30168: mov rcx, rbx
    rcx = v9278;

    // 0x141b3016b: sub rcx, rsi
    rcx = t129;

    // 0x141b3016e: sub rcx, rdx
    rcx = v9298;

    // 0x141b3017b: add rax, rcx
    rax = t130;

    // 0x141b30194: mov rdi, r8
    rdi = v8302;

    // 0x141b3019e: mov r11, r13
    r11 = v8188;

    // 0x141b301a1: mov rcx, rdi
    rcx = v9356;

    // 0x141b301a8: mov r13, rdi
    r13 = v9356;

    // 0x141b301af: shr r13, cl
    r13 = v9373;

    // 0x141b301bf: mov r10, r8
    r10 = v8302;

    // 0x141b301c9: mov rcx, r10
    rcx = v9405;

    // 0x141b301d0: mov rdi, r10
    rdi = v9405;

    // 0x141b301f2: mov r10, r8
    r10 = v8302;

    // 0x141b301fc: mov rcx, r10
    rcx = v9467;

    // 0x141b30203: mov r11, r10
    r11 = v9467;

    // 0x141b3023e: mov r10, r8
    r10 = v8302;

    // 0x141b30248: mov rcx, r10
    rcx = v9550;

    // 0x141b3024f: mov r11, r10
    r11 = v9550;

    // 0x141b30281: add r11, rsi
    r11 = v8866;

    // 0x141b3028e: sub rdi, r11
    rdi = t131;

    // 0x141b302be: mov rcx, r8
    rcx = v9695;

    // 0x141b302c5: mov r10, r8
    r10 = v9695;

    // 0x141b302e0: mov rcx, r10
    rcx = v9735;

    // 0x141b302e3: sub rcx, rsi
    rcx = t132;

    // 0x141b302e6: sub rcx, rdx
    rcx = v9755;

    // 0x141b302e9: sub rcx, rax
    rcx = v9763;

    // 0x141b302ec: sub rcx, rdi
    rcx = v9771;

    // 0x141b302f9: add rax, rcx
    rax = t133;

    // 0x141b302fc: add r11, qword ptr [rbp - 0x70]
    r11 = t134;

    // 0x141b30300: add r11, rdi
    r11 = v9797;

    // 0x141b30303: mov rsi, rbx
    rsi = v9679;

    // 0x141b3031b: add r11, rcx
    r11 = t135;

    // 0x141b3031e: add r11, rax
    r11 = v9832;

    // 0x141b3032e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8358;

    // 0x141b30335: mov rax, r9
    rax = v9876;

    // 0x141b3033b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8330;

    // 0x141b3033f: sub rax, rcx
    rax = t136;

    // 0x141b30342: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8787;

    // 0x141b30346: or rdx, qword ptr [rbp - 0x68]
    rdx = v8585;

    // 0x141b3034e: imul rax, rdx
    rax = v9889;

    // 0x141b30352: add rax, rcx
    rax = t137;

    // 0x141b30355: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9174;

    // 0x141b30359: or rdx, qword ptr [rbp - 8]
    rdx = v9249;

    // 0x141b30367: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8287;

    // 0x141b3036b: imul rcx, rbx
    rcx = t138;

    // 0x141b3036f: sub rbx, rax
    rbx = t139;

    // 0x141b30376: mov r10, rdx
    r10 = v9931;

    // 0x141b3037d: sub rcx, rax
    rcx = t140;

    // 0x141b30380: sub rcx, rbx
    rcx = v9971;

    // 0x141b30383: add rbx, rax
    rbx = v9921;

    // 0x141b30386: mov rax, rsi
    rax = v9813;

    // 0x141b30389: or rax, r15
    rax = v9646;

    // 0x141b30390: mov r11, rax
    r11 = v9997;

    // 0x141b30397: add rbx, rcx
    rbx = v9987;

    // 0x141b3039a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8723;

    // 0x141b303a5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8304;

    // 0x141b303a9: mov r8, qword ptr [rbp - 0x50]
    r8 = v8289;

    // 0x141b303ad: sub r8, rdi
    r8 = t141;

    // 0x141b303d1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7448;

    // 0x141b303eb: or r11, r10
    r11 = v9958;

    // 0x141b303f2: mov rcx, r11
    rcx = v10134;

    // 0x141b303f5: or rcx, rax
    rcx = v10121;

    // 0x141b303fc: mov rax, r8
    rax = v10042;

    // 0x141b30403: add rax, rdi
    rax = v10038;

    // 0x141b3040d: mov r15, qword ptr [rbp - 0x60]
    r15 = v7938;

    // 0x141b30411: or eax, r15d
    rax = t142;

    // 0x141b30414: lea r11d, [r9 + r15]
    r11 = t143;

    // 0x141b30418: mov rdx, r15
    rdx = v10199;

    // 0x141b3041b: mov edi, r11d
    rdi = t143;

    // 0x141b3042b: and edi, esi
    rdi = t144;

    // 0x141b30430: mov r8, r9
    r8 = v9876;

    // 0x141b3043d: mov rcx, rdx
    rcx = v10212;

    // 0x141b30440: mov r14, rdx
    r14 = v10212;

    // 0x141b30443: shr rcx, 0x1e
    rcx = t145;

    // 0x141b30447: lea r10d, [r8 + rcx]
    r10 = t146;

    // 0x141b3044b: or r8d, ecx
    r8 = t147;

    // 0x141b30452: seta dl
    rdx = t148;

    // 0x141b3045a: seta al
    rax = t149;

    // 0x141b3045d: add r10d, edx
    r10 = t150;

    // 0x141b30460: mov edi, r10d
    rdi = t150;

    // 0x141b30463: and edi, esi
    rdi = t151;

    // 0x141b30465: sub r10d, r8d
    r10 = t152;

    // 0x141b30468: sub r10d, eax
    r10 = t153;

    // 0x141b3046b: and esi, r10d
    rsi = t154;

    // 0x141b3046e: shl r10, 0x1e
    r10 = t155;

    // 0x141b30472: or r11, r10
    r11 = v10369;

    // 0x141b30475: mov r10, r14
    r10 = v10270;

    // 0x141b30478: shr r10, 0x3c
    r10 = t156;

    // 0x141b30483: or r14b, r10b
    r14 = t157;

    // 0x141b30497: mov r15, qword ptr [rbp - 0xf0]
    r15 = v7624;

    // 0x141b3049e: mov r13, qword ptr [rbp - 0xd0]
    r13 = v8153;

    // 0x141b304a9: add ecx, edx
    rcx = t158;

    // 0x141b304b1: sete cl
    rcx = t159;

    // 0x141b304b4: and dl, cl
    rdx = t160;

    // 0x141b304b6: or dl, byte ptr [rbp - 0x30]
    rdx = t161;

    // 0x141b304bb: mov r15, qword ptr [rbp - 0x78]
    r15 = v9840;

    // 0x141b304bf: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6576;

    // 0x141b304cf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10178;

    // 0x141b304d8: seta cl
    rcx = t162;

    // 0x141b304db: add r8d, eax
    r8 = t163;

    // 0x141b304de: neg r8d
    r8 = t164;

    // 0x141b304e8: sete sil
    rsi = t165;

    // 0x141b304ec: add r9b, r10b
    r9 = t157;

    // 0x141b304ef: add r9b, dl
    r9 = t166;

    // 0x141b304f2: and al, sil
    rax = t167;

    // 0x141b304f5: or al, cl
    rax = t168;

    // 0x141b304f7: add al, r14b
    rax = t169;

    // 0x141b304fa: sub r9b, al
    r9 = t170;

    // 0x141b30507: and rax, r11
    rax = t171;

    // 0x141b3050a: movzx ecx, r9b
    rcx = t172;

    // 0x141b3050e: shl rcx, 0x3c
    rcx = t173;

    // 0x141b30512: or rax, rcx
    rax = t174;

    // 0x141b30515: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10134;

    // 0x141b30519: or rcx, qword ptr [rbp - 0x18]
    rcx = v10063;

    // 0x141b3051d: mov r8, qword ptr [rbp - 0x58]
    r8 = v8787;

    // 0x141b30521: or rcx, r8
    rcx = v10627;

    // 0x141b30524: mov rdx, rcx
    rdx = v10629;

    // 0x141b30527: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7938;

    // 0x141b3052b: sub rcx, rax
    rcx = t175;

    // 0x141b30532: add rcx, rax
    rcx = v10611;

    // 0x141b30544: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7253;

    // 0x141b3054f: mov r11, qword ptr [rbp - 0x10]
    r11 = v9997;

    // 0x141b30557: add rcx, rdx
    rcx = v10673;

    // 0x141b30562: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8317;

    // 0x141b30569: sub rcx, rax
    rcx = t176;

    // 0x141b30571: add rcx, rax
    rcx = v10611;

    // 0x141b30586: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7552;

    // 0x141b30591: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7824;

    // 0x141b3059b: imul rax, qword ptr [rbp - 0x80]
    rax = v10747;

    // 0x141b305b1: sub rdx, rax
    rdx = v10739;

    // 0x141b305b4: mov r10, qword ptr [rbp - 0x48]
    r10 = v9931;

    // 0x141b305bc: sub rcx, rax
    rcx = v10769;

    // 0x141b305bf: add rax, rdx
    rax = v10783;

    // 0x141b305c2: sub rcx, rdx
    rcx = v10787;

    // 0x141b305c9: add rcx, rax
    rcx = v10795;

    // 0x141b305de: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8343;

    // 0x141b305e5: imul rax, rcx
    rax = t177;

    // 0x141b305e9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10092;

    // 0x141b305ed: sub rcx, rdx
    rcx = v10836;

    // 0x141b305f0: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10121;

    // 0x141b305f4: or rsi, r10
    rsi = v10781;

    // 0x141b305fb: sub rax, rdx
    rax = v10838;

    // 0x141b305fe: sub rax, rsi
    rax = v10865;

    // 0x141b30605: add rax, rsi
    rax = v10861;

    // 0x141b30608: add rax, rdx
    rax = v10842;

    // 0x141b30624: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8274;

    // 0x141b30628: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8816;

    // 0x141b30635: mov rdx, rcx
    rdx = v10925;

    // 0x141b30649: add rcx, rdx
    rcx = v10941;

    // 0x141b3066a: add rdx, rax
    rdx = v10977;

    // 0x141b3067f: add rax, qword ptr [rbp - 0xc0]
    rax = t178;

    // 0x141b3068b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7287;

    // 0x141b30692: add rax, rdi
    rax = v11022;

    // 0x141b306aa: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9735;

    // 0x141b306b4: sub rdx, rcx
    rdx = v11048;

    // 0x141b306b7: mov r9, rdx
    r9 = v11056;

    // 0x141b306d2: add rax, rcx
    rax = v11080;

    // 0x141b306e2: add rcx, rdx
    rcx = v11098;

    // 0x141b306f7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8585;

    // 0x141b306fb: imul rax, rsi
    rax = v11125;

    // 0x141b30709: imul rsi, rcx
    rsi = v11133;

    // 0x141b30725: sub rsi, rcx
    rsi = v11135;

    // 0x141b30739: sub rsi, rdx
    rsi = v11161;

    // 0x141b3073c: mov r8, rsi
    r8 = v11183;

    // 0x141b30753: add rax, rcx
    rax = v11207;

    // 0x141b30756: add rax, rdx
    rax = v11215;

    // 0x141b30759: add rax, rsi
    rax = v11223;

    // 0x141b30769: add rcx, r15
    rcx = t179;

    // 0x141b30773: pop rbp
    rbp = v7226;

    // 0x140482233: mov rsp, r12
    rsp = v10479;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10021;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10503;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6145;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10652;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6530;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10718;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10815;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6641;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6676;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6711;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6746;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10893;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11289;

    // 0x14014ff7b: mov rax, rcx
    rax = v11283;

    // 0x14014ff88: mov r10, rsi
    r10 = v11417;

    // 0x14014ff8b: imul r10, r8
    r10 = t180;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11425;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t181;

    // 0x14014ff96: mov rcx, r10
    rcx = v11425;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t182;

    // 0x14014ff9d: shr rbx, cl
    rbx = t183;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11339;

    // 0x14014ffa3: xor rbx, r10
    rbx = t184;

    // 0x14014ffa6: imul rbx, r8
    rbx = t185;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t186;

    // 0x14014ffad: shl rax, 0x30
    rax = t187;

    // 0x14014ffb1: or rax, r9
    rax = t188;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t189;

    // 0x14014ffc9: neg rcx
    rcx = t190;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t191;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t192;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t193;

    // 0x14014fff8: imul rdx, rbx
    rdx = t194;

    // 0x140150003: sub r9, rdx
    r9 = t195;

    // 0x140150006: mov rdx, rax
    rdx = v11481;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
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
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x14043ed9c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142668932: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142668940: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142668955: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1409d15e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409d15f9: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x1409d161f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x99b69639b647591d;

    // 0x1409d1632: cmp r14, rax
    *(bytes<0>*)<sym> = 0x99b69639b647591e;

    // 0x1409d1638: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2860;

    // 0x1409d1663: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf677cda0a48da910;

    // 0x1409d166c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2922;

    // 0x1409d168e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x62;
    *(uint8_t*)0x7fff001fecf6 = 0xa7;
    *(uint8_t*)0x7fff001fecf5 = 0xc8;
    *(uint8_t*)0x7fff001fecf4 = 0xa9;
    *(uint8_t*)0x7fff001fecf3 = 0xf3;
    *(uint8_t*)0x7fff001fecf2 = 0x97;
    *(uint8_t*)0x7fff001fecf1 = 0xe0;
    *(uint64_t*)0x7fff001fecf0 = v2950;

    // 0x1409d16b3: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1409d16de: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3052;

    // 0x1409d16f4: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v2999;

    // 0x1409d1764: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d176a: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x20212223;

    // 0x1409d179c: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d17a6: cmp esi, edi
    *(bytes<0>*)<sym> = 0x484a0e78;

    // 0x1409d17cd: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3424;

    // 0x1409d17fe: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x1409d18d8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3656;

    // 0x1409d18df: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3675;

    // 0x1409d18e6: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3694;

    // 0x1409d192a: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3790;

    // 0x1409d19e4: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3998;

    // 0x1409d19ec: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4017;

    // 0x1409d19f8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4034;

    // 0x1409d1a04: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4051;

    // 0x1409d1a10: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4068;

    // 0x1409d1a18: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v4083;

    // 0x1409d1a23: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4098;

    // 0x1409d1a2e: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4113;

    // 0x1409d1a3c: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4130;

    // 0x1409d1a91: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x985800af46ec20a7;

    // 0x1409d1aa1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4248;

    // 0x1409d1b74: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4482;

    // 0x1409d1b7f: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x5b;
    *(uint8_t*)0x7fff001fed0e = 0xbe;
    *(uint8_t*)0x7fff001fed0d = 0x6b;
    *(uint8_t*)0x7fff001fed0c = 0xf5;
    *(uint8_t*)0x7fff001fed0b = 0x73;
    *(uint8_t*)0x7fff001fed0a = 0x7e;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v4499;

    // 0x1409d1bca: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xe4;
    *(uint8_t*)0x7fff001fed16 = 0x5f;
    *(uint8_t*)0x7fff001fed15 = 0x5c;
    *(uint8_t*)0x7fff001fed14 = 0x3;
    *(uint8_t*)0x7fff001fed13 = 0x75;
    *(uint8_t*)0x7fff001fed12 = 0xd8;
    *(uint8_t*)0x7fff001fed11 = 0xea;
    *(uint64_t*)0x7fff001fed10 = v4588;

    // 0x1409d1be2: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4612;

    // 0x1409d1c3b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x27a42a21a2dd9052;

    // 0x1409d1cfe: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v4178;

    // 0x1409d1d50: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5050;

    // 0x1409d1d8c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5125;

    // 0x1409d1d97: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t280;
    *(uint8_t*)0x7fff001fed76 = t281;
    *(uint8_t*)0x7fff001fed75 = t282;
    *(uint8_t*)0x7fff001fed74 = t283;
    *(uint8_t*)0x7fff001fed73 = t284;
    *(uint8_t*)0x7fff001fed72 = t285;
    *(uint8_t*)0x7fff001fed71 = t286;
    *(uint64_t*)0x7fff001fed70 = v5138;

    // 0x1409d1da6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t287;
    *(uint8_t*)0x7fff001fed6e = t288;
    *(uint8_t*)0x7fff001fed6d = t289;
    *(uint8_t*)0x7fff001fed6c = t290;
    *(uint8_t*)0x7fff001fed6b = t291;
    *(uint8_t*)0x7fff001fed6a = t292;
    *(uint8_t*)0x7fff001fed69 = t293;
    *(uint64_t*)0x7fff001fed68 = v5153;

    // 0x1409d1db4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t294;
    *(uint8_t*)0x7fff001fed66 = t295;
    *(uint8_t*)0x7fff001fed65 = t296;
    *(uint8_t*)0x7fff001fed64 = t297;
    *(uint8_t*)0x7fff001fed63 = t298;
    *(uint8_t*)0x7fff001fed62 = t299;
    *(uint8_t*)0x7fff001fed61 = t300;
    *(uint64_t*)0x7fff001fed60 = v5166;

    // 0x1409d1dc2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v5179;

    // 0x1409d1dd0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t301;
    *(uint8_t*)0x7fff001fed56 = t302;
    *(uint8_t*)0x7fff001fed55 = t303;
    *(uint8_t*)0x7fff001fed54 = t304;
    *(uint8_t*)0x7fff001fed53 = t305;
    *(uint8_t*)0x7fff001fed52 = t306;
    *(uint8_t*)0x7fff001fed51 = t307;
    *(uint64_t*)0x7fff001fed50 = v5192;

    // 0x1409d1dde: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t308;
    *(uint8_t*)0x7fff001fee0e = t309;
    *(uint8_t*)0x7fff001fee0d = t310;
    *(uint8_t*)0x7fff001fee0c = t311;
    *(uint8_t*)0x7fff001fee0b = t312;
    *(uint8_t*)0x7fff001fee0a = t313;
    *(uint8_t*)0x7fff001fee09 = t314;
    *(uint64_t*)0x7fff001fee08 = v5205;

    // 0x1409d1de9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t315;
    *(uint8_t*)0x7fff001fed36 = t316;
    *(uint8_t*)0x7fff001fed35 = t317;
    *(uint8_t*)0x7fff001fed34 = t318;
    *(uint8_t*)0x7fff001fed33 = t319;
    *(uint8_t*)0x7fff001fed32 = t320;
    *(uint8_t*)0x7fff001fed31 = t321;
    *(uint64_t*)0x7fff001fed30 = v5218;

    // 0x1409d1df7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t322;
    *(uint8_t*)0x7fff001fed2e = t323;
    *(uint8_t*)0x7fff001fed2d = t324;
    *(uint8_t*)0x7fff001fed2c = t325;
    *(uint8_t*)0x7fff001fed2b = t326;
    *(uint8_t*)0x7fff001fed2a = t327;
    *(uint8_t*)0x7fff001fed29 = t328;
    *(uint64_t*)0x7fff001fed28 = v5231;

    // 0x1409d1e05: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t329;
    *(uint8_t*)0x7fff001fedc6 = t330;
    *(uint8_t*)0x7fff001fedc5 = t331;
    *(uint8_t*)0x7fff001fedc4 = t332;
    *(uint8_t*)0x7fff001fedc3 = t333;
    *(uint8_t*)0x7fff001fedc2 = t334;
    *(uint8_t*)0x7fff001fedc1 = t335;
    *(uint64_t*)0x7fff001fedc0 = v5244;

    // 0x1409d1e10: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t336;
    *(uint8_t*)0x7fff001fed26 = t337;
    *(uint8_t*)0x7fff001fed25 = t338;
    *(uint8_t*)0x7fff001fed24 = t339;
    *(uint8_t*)0x7fff001fed23 = t340;
    *(uint8_t*)0x7fff001fed22 = t341;
    *(uint8_t*)0x7fff001fed21 = t342;
    *(uint64_t*)0x7fff001fed20 = v5257;

    // 0x1409d1e1e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5270;

    // 0x1409d1e37: mov qword ptr [rcx + rbx], r15
    *(uint64_t*)0x7fff001fede8 = v5287;

    // 0x1409d1e3e: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5300;

    // 0x1409d1e4c: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v5329;

    // 0x1409d1e89: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5409;

    // 0x1409d1e98: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5424;

    // 0x1409d1ea7: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5439;

    // 0x1409d1eb3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5454;

    // 0x1409d1fbe: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5b2037c1c70b3849;

    // 0x1409d2000: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5823;

    // 0x1409d203e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5915;

    // 0x1409d2088: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5909;

    // 0x1409d212d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v6197;

    // 0x1409d21f5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t350;
    *(uint8_t*)0x7fff001fee0e = t351;
    *(uint8_t*)0x7fff001fee0d = t352;
    *(uint8_t*)0x7fff001fee0c = t353;
    *(uint8_t*)0x7fff001fee0b = t354;
    *(uint8_t*)0x7fff001fee0a = t355;
    *(uint8_t*)0x7fff001fee09 = t356;
    *(uint64_t*)0x7fff001fee08 = v6428;

    // 0x1409d2223: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fee40 = v6473;

    // 0x1409d2226: mov qword ptr [r10 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t357;
    *(uint8_t*)0x7fff001fee4e = t358;
    *(uint8_t*)0x7fff001fee4d = t359;
    *(uint8_t*)0x7fff001fee4c = t360;
    *(uint8_t*)0x7fff001fee4b = t361;
    *(uint8_t*)0x7fff001fee4a = t362;
    *(uint8_t*)0x7fff001fee49 = t363;
    *(uint64_t*)0x7fff001fee48 = v6040;

    // 0x1409d222a: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
    *(uint64_t*)0x7fff001fee70 = v6123;

    // 0x1409d222e: mov qword ptr [r10 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6145;

    // 0x1409d2232: mov qword ptr [r10 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t371;
    *(uint8_t*)0x7fff001fee96 = t372;
    *(uint8_t*)0x7fff001fee95 = t373;
    *(uint8_t*)0x7fff001fee94 = t374;
    *(uint8_t*)0x7fff001fee93 = t375;
    *(uint8_t*)0x7fff001fee92 = t376;
    *(uint8_t*)0x7fff001fee91 = t377;
    *(uint64_t*)0x7fff001fee90 = v6173;

    // 0x1409d223a: mov qword ptr [r10 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t378;
    *(uint8_t*)0x7fff001feece = t379;
    *(uint8_t*)0x7fff001feecd = t380;
    *(uint8_t*)0x7fff001feecc = t381;
    *(uint8_t*)0x7fff001feecb = t382;
    *(uint8_t*)0x7fff001feeca = t383;
    *(uint8_t*)0x7fff001feec9 = t384;
    *(uint64_t*)0x7fff001feec8 = v6530;

    // 0x1409d2241: mov qword ptr [r10 + 0xa8], r12
    *(uint64_t*)0x7fff001feee8 = v6267;

    // 0x1409d2248: mov qword ptr [r10 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t385;
    *(uint8_t*)0x7fff001fef2e = t386;
    *(uint8_t*)0x7fff001fef2d = t387;
    *(uint8_t*)0x7fff001fef2c = t388;
    *(uint8_t*)0x7fff001fef2b = t389;
    *(uint8_t*)0x7fff001fef2a = t390;
    *(uint8_t*)0x7fff001fef29 = t391;
    *(uint64_t*)0x7fff001fef28 = v6293;

    // 0x1409d224f: mov qword ptr [r10 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v6414;

    // 0x1409d2299: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
    *(uint64_t*)0x7fff001fef40 = v6641;

    // 0x1409d22b9: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
    *(uint64_t*)0x7fff001fef60 = v6676;

    // 0x1409d22d9: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v6711;

    // 0x1409d22f3: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
    *(uint64_t*)0x7fff001fef98 = v6746;

    // 0x1409d2363: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
    *(uint64_t*)0x7fff001fefb0 = v6864;

    // 0x1409d23bd: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6981;

    // 0x1409d23df: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7011;

    // 0x1409d240d: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7062;

    // 0x141b2fac8: push rbp
    *(uint8_t*)0x7fff001fee37 = t427;
    *(uint8_t*)0x7fff001fee36 = t428;
    *(uint8_t*)0x7fff001fee35 = t429;
    *(uint8_t*)0x7fff001fee34 = t430;
    *(uint8_t*)0x7fff001fee33 = t431;
    *(uint8_t*)0x7fff001fee32 = t432;
    *(uint8_t*)0x7fff001fee31 = t433;
    *(uint64_t*)0x7fff001fee30 = v7226;

    // 0x141b2fafc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf1fe438ec48a958;

    // 0x141b2fb1a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x24b68015a0092e44;

    // 0x141b2fb2b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x24b68015a0092e43;

    // 0x141b2fb3a: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v7285;

    // 0x141b2fb8f: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v7287;

    // 0x141b2fb99: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v7448;

    // 0x141b2fbcb: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v7253;

    // 0x141b2fbf9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7552;

    // 0x141b2fc20: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x6c;
    *(uint8_t*)0x7fff001fed46 = 0x48;
    *(uint8_t*)0x7fff001fed45 = 0x55;
    *(uint8_t*)0x7fff001fed44 = 0xe0;
    *(uint8_t*)0x7fff001fed43 = 0xcc;
    *(uint8_t*)0x7fff001fed42 = 0x28;
    *(uint8_t*)0x7fff001fed41 = 0xf1;
    *(uint64_t*)0x7fff001fed40 = v7624;

    // 0x141b2fc82: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b2fc8a: cmp rdi, r9
    *(bytes<0>*)<sym> = v7724;

    // 0x141b2fcb8: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x1;
    *(uint8_t*)0x7fff001fed56 = 0xbc;
    *(uint8_t*)0x7fff001fed55 = 0x30;
    *(uint8_t*)0x7fff001fed54 = 0x19;
    *(uint8_t*)0x7fff001fed53 = 0x6e;
    *(uint8_t*)0x7fff001fed52 = 0x38;
    *(uint8_t*)0x7fff001fed51 = 0xc9;
    *(uint64_t*)0x7fff001fed50 = v7824;

    // 0x141b2fd7b: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t434;
    *(uint8_t*)0x7fff001fedd6 = t435;
    *(uint8_t*)0x7fff001fedd5 = t436;
    *(uint8_t*)0x7fff001fedd4 = t437;
    *(uint8_t*)0x7fff001fedd3 = t438;
    *(uint8_t*)0x7fff001fedd2 = t439;
    *(uint8_t*)0x7fff001fedd1 = t440;
    *(uint64_t*)0x7fff001fedd0 = v7938;

    // 0x141b2fdc2: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v8153;

    // 0x141b2fe0c: cmp r9, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x141b2fe0f: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v6576;

    // 0x141b2fe1a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xc3;
    *(uint8_t*)0x7fff001fedc6 = 0x2f;
    *(uint8_t*)0x7fff001fedc5 = 0x2a;
    *(uint8_t*)0x7fff001fedc4 = 0xfb;
    *(uint8_t*)0x7fff001fedc3 = 0xc3;
    *(uint8_t*)0x7fff001fedc2 = 0x75;
    *(uint8_t*)0x7fff001fedc1 = 0x33;
    *(uint64_t*)0x7fff001fedc0 = v8274;

    // 0x141b2fe28: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t442;
    *(uint8_t*)0x7fff001fede6 = t443;
    *(uint8_t*)0x7fff001fede5 = t444;
    *(uint8_t*)0x7fff001fede4 = t445;
    *(uint8_t*)0x7fff001fede3 = t446;
    *(uint8_t*)0x7fff001fede2 = t447;
    *(uint8_t*)0x7fff001fede1 = t448;
    *(uint64_t*)0x7fff001fede0 = v8289;

    // 0x141b2fe39: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t449;
    *(uint8_t*)0x7fff001fee06 = t450;
    *(uint8_t*)0x7fff001fee05 = t451;
    *(uint8_t*)0x7fff001fee04 = t452;
    *(uint8_t*)0x7fff001fee03 = t453;
    *(uint8_t*)0x7fff001fee02 = t454;
    *(uint8_t*)0x7fff001fee01 = t455;
    *(uint64_t*)0x7fff001fee00 = v8304;

    // 0x141b2fe45: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t456;
    *(uint8_t*)0x7fff001fed5e = t457;
    *(uint8_t*)0x7fff001fed5d = t458;
    *(uint8_t*)0x7fff001fed5c = t459;
    *(uint8_t*)0x7fff001fed5b = t460;
    *(uint8_t*)0x7fff001fed5a = t461;
    *(uint8_t*)0x7fff001fed59 = t462;
    *(uint64_t*)0x7fff001fed58 = v8317;

    // 0x141b2fe54: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t463;
    *(uint8_t*)0x7fff001fee0e = t464;
    *(uint8_t*)0x7fff001fee0d = t465;
    *(uint8_t*)0x7fff001fee0c = t466;
    *(uint8_t*)0x7fff001fee0b = t467;
    *(uint8_t*)0x7fff001fee0a = t468;
    *(uint8_t*)0x7fff001fee09 = t469;
    *(uint64_t*)0x7fff001fee08 = v8330;

    // 0x141b2fe60: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t470;
    *(uint8_t*)0x7fff001fed4e = t471;
    *(uint8_t*)0x7fff001fed4d = t472;
    *(uint8_t*)0x7fff001fed4c = t473;
    *(uint8_t*)0x7fff001fed4b = t474;
    *(uint8_t*)0x7fff001fed4a = t475;
    *(uint8_t*)0x7fff001fed49 = t476;
    *(uint64_t*)0x7fff001fed48 = v8343;

    // 0x141b2fe78: and edx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x141b2fee9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8485;

    // 0x141b2ff29: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8565;

    // 0x141b2ff32: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8585;

    // 0x141b2ff67: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8358;

    // 0x141b2ffa2: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xed;
    *(uint8_t*)0x7fff001fed7e = 0xe;
    *(uint8_t*)0x7fff001fed7d = 0x24;
    *(uint8_t*)0x7fff001fed7c = 0x68;
    *(uint8_t*)0x7fff001fed7b = 0x66;
    *(uint8_t*)0x7fff001fed7a = 0x55;
    *(uint8_t*)0x7fff001fed79 = 0x77;
    *(uint64_t*)0x7fff001fed78 = v8723;

    // 0x141b2ffdb: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8787;

    // 0x141b2ffe9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x7;
    *(uint8_t*)0x7fff001fed6e = 0x65;
    *(uint8_t*)0x7fff001fed6d = 0x45;
    *(uint8_t*)0x7fff001fed6c = 0xd7;
    *(uint8_t*)0x7fff001fed6b = 0x6a;
    *(uint8_t*)0x7fff001fed6a = 0x12;
    *(uint8_t*)0x7fff001fed69 = 0xe9;
    *(uint64_t*)0x7fff001fed68 = v8816;

    // 0x141b300c1: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
    *(uint64_t*)0x7fff001fee20 = v8287;

    // 0x141b30116: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v9174;

    // 0x141b30153: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9249;

    // 0x141b30161: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t485;
    *(uint8_t*)0x7fff001fed76 = t486;
    *(uint8_t*)0x7fff001fed75 = t487;
    *(uint8_t*)0x7fff001fed74 = t488;
    *(uint8_t*)0x7fff001fed73 = t489;
    *(uint8_t*)0x7fff001fed72 = t490;
    *(uint8_t*)0x7fff001fed71 = t491;
    *(uint64_t*)0x7fff001fed70 = v9278;

    // 0x141b3018e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa4e906d65f7e4fba;

    // 0x141b30270: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x72;
    *(uint8_t*)0x7fff001feda6 = 0xb;
    *(uint8_t*)0x7fff001feda5 = 0x56;
    *(uint8_t*)0x7fff001feda4 = 0x6b;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xa;
    *(uint8_t*)0x7fff001feda1 = 0xd0;
    *(uint64_t*)0x7fff001feda0 = v7255;

    // 0x141b30299: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9646;

    // 0x141b302d9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x2a;
    *(uint8_t*)0x7fff001fed8e = 0x21;
    *(uint8_t*)0x7fff001fed8d = 0x3a;
    *(uint8_t*)0x7fff001fed8c = 0x6a;
    *(uint8_t*)0x7fff001fed8b = 0x87;
    *(uint8_t*)0x7fff001fed8a = 0x3f;
    *(uint8_t*)0x7fff001fed89 = 0x79;
    *(uint64_t*)0x7fff001fed88 = v9735;

    // 0x141b30306: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9679;

    // 0x141b30321: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t492;
    *(uint8_t*)0x7fff001fedbe = t493;
    *(uint8_t*)0x7fff001fedbd = t494;
    *(uint8_t*)0x7fff001fedbc = t495;
    *(uint8_t*)0x7fff001fedbb = t496;
    *(uint8_t*)0x7fff001fedba = t497;
    *(uint8_t*)0x7fff001fedb9 = t498;
    *(uint64_t*)0x7fff001fedb8 = v9840;

    // 0x141b3034a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9899;

    // 0x141b30379: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9931;

    // 0x141b30393: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9997;

    // 0x141b303bf: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10063;

    // 0x141b303d9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10092;

    // 0x141b303e7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10121;

    // 0x141b303ee: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10134;

    // 0x141b303f8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10154;

    // 0x141b30406: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t499;
    *(uint8_t*)0x7fff001fede6 = t500;
    *(uint8_t*)0x7fff001fede5 = t501;
    *(uint8_t*)0x7fff001fede4 = t502;
    *(uint8_t*)0x7fff001fede3 = t503;
    *(uint8_t*)0x7fff001fede2 = t504;
    *(uint8_t*)0x7fff001fede1 = t505;
    *(uint64_t*)0x7fff001fede0 = v10178;

    // 0x141b30411: or eax, r15d
    *(bytes<0>*)<sym> = t506;

    // 0x141b30414: lea r11d, [r9 + r15]
    *(bytes<0>*)<sym> = t506;

    // 0x141b3042b: and edi, esi
    *(bytes<0>*)<sym> = t507;

    // 0x141b30447: lea r10d, [r8 + rcx]
    *(bytes<0>*)<sym> = t508;

    // 0x141b3044b: or r8d, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x141b30450: cmp eax, edi
    *(bytes<0>*)<sym> = t509;

    // 0x141b30457: cmp r11d, edi
    *(bytes<0>*)<sym> = t509;

    // 0x141b3045d: add r10d, edx
    *(bytes<0>*)<sym> = t510;

    // 0x141b30463: and edi, esi
    *(bytes<0>*)<sym> = t511;

    // 0x141b30465: sub r10d, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x141b30468: sub r10d, eax
    *(bytes<0>*)<sym> = t513;

    // 0x141b3046b: and esi, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x141b30486: cmp r15d, edi
    *(bytes<0>*)<sym> = t515;

    // 0x141b304a5: mov qword ptr [r12 + r15], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10424;

    // 0x141b304a9: add ecx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x141b304ab: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t517;

    // 0x141b304b9: cmp esi, edi
    *(bytes<0>*)<sym> = t518;

    // 0x141b304c6: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t519;
    *(uint8_t*)0x7fff001fee46 = t520;
    *(uint8_t*)0x7fff001fee45 = t521;
    *(uint8_t*)0x7fff001fee44 = t522;
    *(uint8_t*)0x7fff001fee43 = t523;
    *(uint8_t*)0x7fff001fee42 = t524;
    *(uint8_t*)0x7fff001fee41 = t525;
    *(uint64_t*)0x7fff001fee40 = v10477;

    // 0x141b304ca: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t526;
    *(uint8_t*)0x7fff001fee4e = t527;
    *(uint8_t*)0x7fff001fee4d = t528;
    *(uint8_t*)0x7fff001fee4c = t529;
    *(uint8_t*)0x7fff001fee4b = t530;
    *(uint8_t*)0x7fff001fee4a = t531;
    *(uint8_t*)0x7fff001fee49 = t532;
    *(uint64_t*)0x7fff001fee48 = v10021;

    // 0x141b304d3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t533;
    *(uint8_t*)0x7fff001fee76 = t534;
    *(uint8_t*)0x7fff001fee75 = t535;
    *(uint8_t*)0x7fff001fee74 = t536;
    *(uint8_t*)0x7fff001fee73 = t537;
    *(uint8_t*)0x7fff001fee72 = t538;
    *(uint8_t*)0x7fff001fee71 = t539;
    *(uint64_t*)0x7fff001fee70 = v10503;

    // 0x141b304db: add r8d, eax
    *(bytes<0>*)<sym> = t540;

    // 0x141b304de: neg r8d
    *(bytes<0>*)<sym> = t541;

    // 0x141b304e1: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t542;

    // 0x141b3050a: movzx ecx, r9b
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x141b30535: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t545;
    *(uint8_t*)0x7fff001fee96 = t546;
    *(uint8_t*)0x7fff001fee95 = t547;
    *(uint8_t*)0x7fff001fee94 = t548;
    *(uint8_t*)0x7fff001fee93 = t549;
    *(uint8_t*)0x7fff001fee92 = t550;
    *(uint8_t*)0x7fff001fee91 = t551;
    *(uint64_t*)0x7fff001fee90 = v10652;

    // 0x141b3055a: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10685;

    // 0x141b30574: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t552;
    *(uint8_t*)0x7fff001fef2e = t553;
    *(uint8_t*)0x7fff001fef2d = t554;
    *(uint8_t*)0x7fff001fef2c = t555;
    *(uint8_t*)0x7fff001fef2b = t556;
    *(uint8_t*)0x7fff001fef2a = t557;
    *(uint8_t*)0x7fff001fef29 = t558;
    *(uint64_t*)0x7fff001fef28 = v10718;

    // 0x141b305cc: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10815;

    // 0x141b3060b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10893;

    // 0x141b3066d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10989;

    // 0x141b306e5: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11106;

    // 0x140482236: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x14048223b;

    // 0x140482243: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x140482247;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t559;
    *(uint8_t*)0x7fff001feff6 = t560;
    *(uint8_t*)0x7fff001feff5 = t561;
    *(uint8_t*)0x7fff001feff4 = t562;
    *(uint8_t*)0x7fff001feff3 = t563;
    *(uint8_t*)0x7fff001feff2 = t564;
    *(uint8_t*)0x7fff001feff1 = t565;
    *(uint64_t*)0x7fff001feff0 = v11295;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t566;
    *(uint8_t*)0x7fff001fefee = t567;
    *(uint8_t*)0x7fff001fefed = t568;
    *(uint8_t*)0x7fff001fefec = t569;
    *(uint8_t*)0x7fff001fefeb = t570;
    *(uint8_t*)0x7fff001fefea = t571;
    *(uint8_t*)0x7fff001fefe9 = t572;
    *(uint64_t*)0x7fff001fefe8 = v11303;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t573;
    *(uint8_t*)0x7fff001fefe6 = t574;
    *(uint8_t*)0x7fff001fefe5 = t575;
    *(uint8_t*)0x7fff001fefe4 = t576;
    *(uint8_t*)0x7fff001fefe3 = t577;
    *(uint8_t*)0x7fff001fefe2 = t578;
    *(uint8_t*)0x7fff001fefe1 = t579;
    *(uint64_t*)0x7fff001fefe0 = v11335;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t580;
    *(uint8_t*)0x7fff001fefde = t581;
    *(uint8_t*)0x7fff001fefdd = t582;
    *(uint8_t*)0x7fff001fefdc = t583;
    *(uint8_t*)0x7fff001fefdb = t584;
    *(uint8_t*)0x7fff001fefda = t585;
    *(uint8_t*)0x7fff001fefd9 = t586;
    *(uint64_t*)0x7fff001fefd8 = v11333;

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
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;
```
