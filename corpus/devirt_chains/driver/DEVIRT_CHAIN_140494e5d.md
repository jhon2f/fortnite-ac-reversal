# Devirtualized pseudocode — chain driver_140494e5d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140494e5d` |
| seed | `0x195e93b26a3c19b0` |
| insns_emulated | `3977` |
| expected_insns | `1077` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df87ab` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1012 |
| raw mem_writes | 6884 |
| stmts after lifting | 2304 |
| constant-only writes before fold | 1196 |
| constant-only writes after fold  | 1196 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 626 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.19 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x140331e30
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df87ad
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2805)
    t2 = (v2922 & v2805)
    t3 = (v2937 + v2937)
    t4 = (v2918 - v2944)
    t5 = (v2960 >> 0x27)
    t6 = (v2809 >> 0x27)
    t7 = zext<?>(v2989)
    t8 = (v2999 & v2997)
    t9 = (v2920 & v2997)
   t10 = (v2924 >> 0x28)
   t11 = (v2962 >> 0x28)
   t12 = zext<?>(v3037)
   t13 = (v2952 & v2997)
   t14 = zext<?>(v3061)
   t15 = (v3062 << 0x28)
   t16 = (v3083 | v3046)
   t17 = (v3203 + v3529)
   t18 = (v3595 - v3188)
   t19 = (v3608 - v3569)
   t20 = (v3624 + v3616)
   t21 = concat(extract<63:8>(v3616), 0x0)
   t22 = concat(extract<63:8>(v3616), 0x1)
   t23 = (v3569 + v3188)
   t24 = (v3662 + v3658)
   t25 = (v4847 ^ v4843)
   t26 = (v4849 * v4843)
   t27 = (v4860 >> 0x3c)
   t28 = (v4869 >> 0x20)
   t29 = (v4871 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
   t30 = (v4887 ^ v4885)
   t31 = (v4891 * v4885)
   t32 = (v4902 >> 0x3c)
   t33 = (v4911 >> 0x20)
   t34 = (v4913 >> (zext<64>(extract<7:0>(v4904)) & 0x3f))
   t35 = (v4878 ^ v4856)
   t36 = (v4927 * v4843)
   t37 = (v4920 ^ v4898)
   t38 = (v4938 * v4885)
   t39 = (v4951 ^ v4949)
   t40 = (v4953 * v4949)
   t41 = (v4964 >> 0x3c)
   t42 = (v4973 >> 0x20)
   t43 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t44 = (v4982 ^ v4960)
   t45 = (v4989 * v4949)
   t46 = (v4996 ^ v4934)
   t47 = (v5009 ^ v5007)
   t48 = (v5011 * v5007)
   t49 = (v5022 >> 0x3c)
   t50 = (v5031 >> 0x20)
   t51 = (v5033 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
   t52 = (v5047 ^ v5000)
   t53 = (v5040 ^ v5018)
   t54 = (v5056 * v5007)
   t55 = (v5063 ^ v4934)
   t56 = (v5074 ^ v5067)
   t57 = (v4945 ^ v4934)
   t58 = (v5101 + v5083)
   t59 = (v5076 | v5049)
   t60 = concat(0x0, ((v5123 == 1) ? 0x1 : 0x0))
   t61 = (v5129 ^ v5127)
   t62 = (v5131 * v5127)
   t63 = (v5142 >> 0x3c)
   t64 = (v5151 >> 0x20)
   t65 = (v5153 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
   t66 = (v5160 ^ v5138)
   t67 = (v5167 * v5127)
   t68 = (v5174 ^ v4934)
   t69 = concat(0x0, ((v5193 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v5199)
   t71 = (v5103 * v5207)
   t72 = (v5433 - v5405)
   t73 = (v5443 + v5405)
   t74 = (v5634 - v5641)
   t75 = (v5657 + v5649)
   t76 = (v5683 ^ v5679)
   t77 = (v5685 * v5679)
   t78 = (v5696 >> 0x3c)
   t79 = (v5705 >> 0x20)
   t80 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
   t81 = (v5714 ^ v5692)
   t82 = (v5730 ^ v5728)
   t83 = (v5732 * v5728)
   t84 = (v5743 >> 0x3c)
   t85 = (v5752 >> 0x20)
   t86 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
   t87 = (v5721 * v5679)
   t88 = (v5761 ^ v5739)
   t89 = (v5772 * v5728)
   t90 = (v5768 ^ v5779)
   t91 = (v5792 ^ v5790)
   t92 = (v5794 * v5790)
   t93 = (v5805 >> 0x3c)
   t94 = (v5814 >> 0x20)
   t95 = (v5816 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
   t96 = (v5830 ^ v5783)
   t97 = (v5823 ^ v5801)
   t98 = (v5839 * v5790)
   t99 = (v5846 ^ v5779)
  t100 = (v5857 ^ v5850)
  t101 = (v5859 | v5832)
  t102 = (v5875 ^ v5873)
  t103 = (v5877 * v5873)
  t104 = (v5888 >> 0x3c)
  t105 = (v5897 >> 0x20)
  t106 = (v5899 >> (zext<64>(extract<7:0>(v5890)) & 0x3f))
  t107 = (v5906 ^ v5884)
  t108 = (v5913 * v5873)
  t109 = (v5920 ^ v5779)
  t110 = (v5931 ^ v5924)
  t111 = (v5951 - v5671)
  t112 = (v5933 | v5866)
  t113 = concat(0x0, ((v5983 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5989)
  t115 = (v6012 ^ v6010)
  t116 = (v6014 * v6010)
  t117 = (v6025 >> 0x3c)
  t118 = (v6034 >> 0x20)
  t119 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
  t120 = (v6043 ^ v6021)
  t121 = (v6050 * v6010)
  t122 = (v6057 ^ v5779)
  t123 = (v6079 - v5671)
  t124 = (v6081 - v5974)
  t125 = (v6097 + v6089)
  t126 = (v6111 ^ v6107)
  t127 = (v6113 * v6107)
  t128 = (v6124 >> 0x3c)
  t129 = (v6133 >> 0x20)
  t130 = (v6135 >> (zext<64>(extract<7:0>(v6126)) & 0x3f))
  t131 = (v6142 ^ v6120)
  t132 = (v6158 ^ v6156)
  t133 = (v6160 * v6156)
  t134 = (v6171 >> 0x3c)
  t135 = (v6180 >> 0x20)
  t136 = (v6182 >> (zext<64>(extract<7:0>(v6173)) & 0x3f))
  t137 = (v6149 * v6107)
  t138 = (v6189 ^ v6167)
  t139 = (v6200 * v6156)
  t140 = (v6196 ^ v6207)
  t141 = (v6220 ^ v6218)
  t142 = (v6222 * v6218)
  t143 = (v6233 >> 0x3c)
  t144 = (v6242 >> 0x20)
  t145 = (v6244 >> (zext<64>(extract<7:0>(v6235)) & 0x3f))
  t146 = (v6258 ^ v6211)
  t147 = (v6251 ^ v6229)
  t148 = (v6267 * v6218)
  t149 = (v6274 ^ v6207)
  t150 = (v6285 ^ v6278)
  t151 = (v6287 | v6260)
  t152 = (v6303 ^ v6301)
  t153 = (v6305 * v6301)
  t154 = (v6316 >> 0x3c)
  t155 = (v6325 >> 0x20)
  t156 = (v6327 >> (zext<64>(extract<7:0>(v6318)) & 0x3f))
  t157 = (v6334 ^ v6312)
  t158 = (v6341 * v6301)
  t159 = (v6348 ^ v6207)
  t160 = (v6359 ^ v6352)
  t161 = (v6099 * v5997)
  t162 = (v5974 + v6368)
  t163 = (v6383 + v5671)
  t164 = (v6393 - v6385)
  t165 = (v6361 | v6294)
  t166 = concat(0x0, ((v6425 == 1) ? 0x1 : 0x0))
  t167 = (v6446 ^ v6444)
  t168 = (v6448 * v6444)
  t169 = (v6459 >> 0x3c)
  t170 = (v6468 >> 0x20)
  t171 = (v6470 >> (zext<64>(extract<7:0>(v6461)) & 0x3f))
  t172 = (v6477 ^ v6455)
  t173 = (v6484 * v6444)
  t174 = (v6491 ^ v6207)
  t175 = (v6513 - v5671)
  t176 = (v6515 - v5974)
  t177 = (v6523 - v6368)
  t178 = (v6547 + v6539)
  t179 = (v6385 + v3070)
  t180 = (v6573 + v6565)
  t181 = (v6619 - v6621)
  t182 = (v6623 + v6610)
  t183 = (v6660 - v6621)
  t184 = (v6631 - v6684)
  t185 = (v6707 + v6699)
  t186 = (v6719 + v6684)
  t187 = (v6621 + v6723)
  t188 = -(v6723)
  t189 = (v6768 * v6750)
  t190 = (v6776 + v6731)
  t191 = (v6811 + v6809)
  t192 = (v6799 + v6825)
  t193 = (v6827 - v6821)
  t194 = (v6835 + v6807)
  t195 = (v6851 * v6825)
  t196 = (v6853 + v6809)
  t197 = (v6857 - v6821)
  t198 = (v6873 + v6821)
  t199 = (v6739 | v6717)
  t200 = (v6907 * v6889)
  t201 = (v6865 - v6909)
  t202 = (v6843 - v6909)
  t203 = (v6881 + v6909)
  t204 = (v6957 + v6949)
  t205 = zext<?>(v6994)
  t206 = zext<?>(v7002)
  t207 = zext<?>(v7009)
  t208 = zext<?>(v7029)
  t209 = zext<?>(v7037)
  t210 = (v7045 >> 0x1e)
  t211 = zext<?>(v7074)
  t212 = zext<?>(v7077)
  t213 = concat(0x0, (((~(v7094) & ~(v7098)) == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, (((~(v7111) & ~(v7115)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v7119)
  t216 = zext<?>(v7130)
  t217 = zext<?>(v7138)
  t218 = zext<?>(v7147)
  t219 = zext<?>(v7156)
  t220 = (v7148 << 0x1e)
  t221 = (v7038 | v7164)
  t222 = (v7178 >> 0x3c)
  t223 = concat(0x0, extract<7:0>(v7180))
  t224 = concat(0x0, (((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v7213)
  t226 = concat(extract<63:8>(v7214), ((v7227 == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, ((((~(v7094) & ~(v7098)) == 1) ? 0x1 : 0x0) & ((v7227 == 1) ? 0x1 : 0x0)))
  t228 = concat(0x0, (((((~(v7094) & ~(v7098)) == 1) ? 0x1 : 0x0) & ((v7227 == 1) ? 0x1 : 0x0)) | (((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0)))
  t229 = concat(0x367266ba0b890a, (((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v7278)
  t231 = zext<?>(v7287)
  t232 = concat(0xdb630851878340, ((v7301 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (extract<7:0>(v7180) + (((((~(v7094) & ~(v7098)) == 1) ? 0x1 : 0x0) & ((v7227 == 1) ? 0x1 : 0x0)) | (((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0))))
  t234 = concat(0x0, ((((~(v7111) & ~(v7115)) == 1) ? 0x1 : 0x0) & ((v7301 == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, (((((~(v7111) & ~(v7115)) == 1) ? 0x1 : 0x0) & ((v7301 == 1) ? 0x1 : 0x0)) | (((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0)))
  t236 = concat(0x0, ((((((~(v7111) & ~(v7115)) == 1) ? 0x1 : 0x0) & ((v7301 == 1) ? 0x1 : 0x0)) | (((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7180)))
  t237 = concat(0x0, ((extract<7:0>(v7180) + (((((~(v7094) & ~(v7098)) == 1) ? 0x1 : 0x0) & ((v7227 == 1) ? 0x1 : 0x0)) | (((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0))) - ((((((~(v7111) & ~(v7115)) == 1) ? 0x1 : 0x0) & ((v7301 == 1) ? 0x1 : 0x0)) | (((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7180))))
  t238 = (v7351 & v7171)
  t239 = zext<?>(v7361)
  t240 = (v7362 << 0x3c)
  t241 = (v7353 | v7364)
  t242 = (v7378 + v7371)
  t243 = (v7394 - v7390)
  t244 = (v7390 + v3509)
  t245 = (v7412 + v7404)
  t246 = (v7462 * v7470)
  t247 = (v7396 * v7489)
  t248 = (v7414 + v7496)
  t249 = -(v7472)
  t250 = (v7584 - v7591)
  t251 = (v7601 + v7593)
  t252 = (v7615 - v7591)
  t253 = (v7617 - v7611)
  t254 = (v7625 * v7489)
  t255 = (v7633 + v7611)
  t256 = (v7637 + v7591)
  t257 = concat(extract<63:8>(v7591), 0x0)
  t258 = (v7803 - v7371)
  t259 = (v7805 * v7796)
  t260 = (v7813 + v7371)
  t261 = (v7257 - v7836)
  t262 = (v7846 + v7836)
  t263 = (v7858 * v7860)
  t264 = (v7860 - v7850)
  t265 = (v7866 * v7478)
  t266 = (v7862 - v7850)
  t267 = (v7878 - v7874)
  t268 = (v7874 + v7850)
  t269 = (v7927 * v7929)
  t270 = (v7935 + v7931)
  t271 = (v7947 + v7945)
  t272 = (v7949 + v7931)
  t273 = (v7979 + v7971)
  t274 = (v7989 * v7929)
  t275 = (v8003 + v7995)
  t276 = (v8040 + v6061)
  t277 = (v8048 * v7929)
  t278 = (v8038 - v8056)
  t279 = (v8078 + v8070)
  t280 = (v8088 + v8056)
  t281 = (v8062 + v5083)
  t282 = (v8153 * v8155)
  t283 = (v8161 * v8155)
  t284 = (v8167 + v8163)
  t285 = (v8163 - v8177)
  t286 = (v8189 + v8181)
  t287 = (v8211 + v8203)
  t288 = (v8203 - v8221)
  t289 = (v8233 + v8225)
  t290 = (v8235 * v7929)
  t291 = (v8225 - v8243)
  t292 = (v8255 + v8247)
  t293 = (v8277 + v8269)
  t294 = (v8157 + v3147)
  t295 = (v8291 + v8177)
  t296 = (v8307 + v8221)
  t297 = (v8315 + v8243)
  t298 = (v8347 + v8339)
  t299 = (v8349 + v7697)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2050)
  t308 = extract<55:48>(v2050)
  t309 = extract<47:40>(v2050)
  t310 = extract<39:32>(v2050)
  t311 = extract<31:24>(v2050)
  t312 = extract<23:16>(v2050)
  t313 = extract<15:8>(v2050)
  t314 = extract<63:56>(v2054)
  t315 = extract<55:48>(v2054)
  t316 = extract<47:40>(v2054)
  t317 = extract<39:32>(v2054)
  t318 = extract<31:24>(v2054)
  t319 = extract<23:16>(v2054)
  t320 = extract<15:8>(v2054)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2056)
  t329 = extract<55:48>(v2056)
  t330 = extract<47:40>(v2056)
  t331 = extract<39:32>(v2056)
  t332 = extract<31:24>(v2056)
  t333 = extract<23:16>(v2056)
  t334 = extract<15:8>(v2056)
  t335 = extract<63:56>(v2051)
  t336 = extract<55:48>(v2051)
  t337 = extract<47:40>(v2051)
  t338 = extract<39:32>(v2051)
  t339 = extract<31:24>(v2051)
  t340 = extract<23:16>(v2051)
  t341 = extract<15:8>(v2051)
  t342 = extract<63:56>(v2053)
  t343 = extract<55:48>(v2053)
  t344 = extract<47:40>(v2053)
  t345 = extract<39:32>(v2053)
  t346 = extract<31:24>(v2053)
  t347 = extract<23:16>(v2053)
  t348 = extract<15:8>(v2053)
  t349 = extract<63:56>(v2055)
  t350 = extract<55:48>(v2055)
  t351 = extract<47:40>(v2055)
  t352 = extract<39:32>(v2055)
  t353 = extract<31:24>(v2055)
  t354 = extract<23:16>(v2055)
  t355 = extract<15:8>(v2055)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = extract<63:56>(v2403)
  t364 = extract<55:48>(v2403)
  t365 = extract<47:40>(v2403)
  t366 = extract<39:32>(v2403)
  t367 = extract<31:24>(v2403)
  t368 = extract<23:16>(v2403)
  t369 = extract<15:8>(v2403)
  t370 = extract<63:56>(v2059)
  t371 = extract<55:48>(v2059)
  t372 = extract<47:40>(v2059)
  t373 = extract<39:32>(v2059)
  t374 = extract<31:24>(v2059)
  t375 = extract<23:16>(v2059)
  t376 = extract<15:8>(v2059)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = extract<63:56>(v2809)
  t385 = extract<55:48>(v2809)
  t386 = extract<47:40>(v2809)
  t387 = extract<39:32>(v2809)
  t388 = extract<31:24>(v2809)
  t389 = extract<23:16>(v2809)
  t390 = extract<15:8>(v2809)
  t391 = extract<63:56>(v2805)
  t392 = extract<55:48>(v2805)
  t393 = extract<47:40>(v2805)
  t394 = extract<39:32>(v2805)
  t395 = extract<31:24>(v2805)
  t396 = extract<23:16>(v2805)
  t397 = extract<15:8>(v2805)
  t398 = (extract<31:0>(v2982) & extract<31:0>(v2975))
  t399 = (v3008 - v3001)
  t400 = ((extract<31:0>(v3022) + extract<31:0>(v3015)) + zext<?>(v3031))
  t401 = (v3008 - v3046)
  t402 = (v3037 - (v2989 + zext<?>(v3055)))
  t403 = extract<63:56>(v3090)
  t404 = extract<55:48>(v3090)
  t405 = extract<47:40>(v3090)
  t406 = extract<39:32>(v3090)
  t407 = extract<31:24>(v3090)
  t408 = extract<23:16>(v3090)
  t409 = extract<15:8>(v3090)
  t410 = extract<63:56>(v3108)
  t411 = extract<55:48>(v3108)
  t412 = extract<47:40>(v3108)
  t413 = extract<39:32>(v3108)
  t414 = extract<31:24>(v3108)
  t415 = extract<23:16>(v3108)
  t416 = extract<15:8>(v3108)
  t417 = extract<63:56>(v3121)
  t418 = extract<55:48>(v3121)
  t419 = extract<47:40>(v3121)
  t420 = extract<39:32>(v3121)
  t421 = extract<31:24>(v3121)
  t422 = extract<23:16>(v3121)
  t423 = extract<15:8>(v3121)
  t424 = extract<63:56>(v3134)
  t425 = extract<55:48>(v3134)
  t426 = extract<47:40>(v3134)
  t427 = extract<39:32>(v3134)
  t428 = extract<31:24>(v3134)
  t429 = extract<23:16>(v3134)
  t430 = extract<15:8>(v3134)
  t431 = extract<63:56>(v3175)
  t432 = extract<55:48>(v3175)
  t433 = extract<47:40>(v3175)
  t434 = extract<39:32>(v3175)
  t435 = extract<31:24>(v3175)
  t436 = extract<23:16>(v3175)
  t437 = extract<15:8>(v3175)
  t438 = extract<63:56>(v3190)
  t439 = extract<55:48>(v3190)
  t440 = extract<47:40>(v3190)
  t441 = extract<39:32>(v3190)
  t442 = extract<31:24>(v3190)
  t443 = extract<23:16>(v3190)
  t444 = extract<15:8>(v3190)
  t445 = extract<63:56>(v3548)
  t446 = extract<55:48>(v3548)
  t447 = extract<47:40>(v3548)
  t448 = extract<39:32>(v3548)
  t449 = extract<31:24>(v3548)
  t450 = extract<23:16>(v3548)
  t451 = extract<15:8>(v3548)
  t452 = extract<63:56>(v3188)
  t453 = extract<55:48>(v3188)
  t454 = extract<47:40>(v3188)
  t455 = extract<39:32>(v3188)
  t456 = extract<31:24>(v3188)
  t457 = extract<23:16>(v3188)
  t458 = extract<15:8>(v3188)
  t459 = extract<63:56>(v5083)
  t460 = extract<55:48>(v5083)
  t461 = extract<47:40>(v5083)
  t462 = extract<39:32>(v5083)
  t463 = extract<31:24>(v5083)
  t464 = extract<23:16>(v5083)
  t465 = extract<15:8>(v5083)
  t466 = (v5178 - v5185)
  t467 = (extract<31:0>(v5197) & extract<31:0>(v5125))
  t468 = extract<63:56>(v5200)
  t469 = extract<55:48>(v5200)
  t470 = extract<47:40>(v5200)
  t471 = extract<39:32>(v5200)
  t472 = extract<31:24>(v5199)
  t473 = extract<23:16>(v5199)
  t474 = extract<15:8>(v5199)
  t475 = (extract<31:0>(v5987) & 0x1)
  t476 = extract<63:56>(v5990)
  t477 = extract<55:48>(v5990)
  t478 = extract<47:40>(v5990)
  t479 = extract<39:32>(v5990)
  t480 = extract<31:24>(v5989)
  t481 = extract<23:16>(v5989)
  t482 = extract<15:8>(v5989)
  t483 = extract<63:56>(v6061)
  t484 = extract<55:48>(v6061)
  t485 = extract<47:40>(v6061)
  t486 = extract<39:32>(v6061)
  t487 = extract<31:24>(v6061)
  t488 = extract<23:16>(v6061)
  t489 = extract<15:8>(v6061)
  t490 = extract<63:56>(v6495)
  t491 = extract<55:48>(v6495)
  t492 = extract<47:40>(v6495)
  t493 = extract<39:32>(v6495)
  t494 = extract<31:24>(v6495)
  t495 = extract<23:16>(v6495)
  t496 = extract<15:8>(v6495)
  t497 = extract<63:56>(v6587)
  t498 = extract<55:48>(v6587)
  t499 = extract<47:40>(v6587)
  t500 = extract<39:32>(v6587)
  t501 = extract<31:24>(v6587)
  t502 = extract<23:16>(v6587)
  t503 = extract<15:8>(v6587)
  t504 = extract<63:56>(v6889)
  t505 = extract<55:48>(v6889)
  t506 = extract<47:40>(v6889)
  t507 = extract<39:32>(v6889)
  t508 = extract<31:24>(v6889)
  t509 = extract<23:16>(v6889)
  t510 = extract<15:8>(v6889)
  t511 = extract<63:56>(v6971)
  t512 = extract<55:48>(v6971)
  t513 = extract<47:40>(v6971)
  t514 = extract<39:32>(v6971)
  t515 = extract<31:24>(v6971)
  t516 = extract<23:16>(v6971)
  t517 = extract<15:8>(v6971)
  t518 = (0xb91fb59 | extract<31:0>(v6992))
  t519 = extract<31:0>((v6431 + v6992))
  t520 = (v7002 - v6994)
  t521 = (v7002 & 0x3fffffff)
  t522 = (v7009 & 0x3fffffff)
  t523 = extract<31:0>(v7049)
  t524 = (0xb91fb59 - v7029)
  t525 = (v7037 - v7029)
  t526 = (v7074 + extract<31:0>(v7100))
  t527 = (v7119 & 0x3fffffff)
  t528 = (v7119 - v7077)
  t529 = (v7138 - extract<31:0>(v7117))
  t530 = (0x3fffffff & v7147)
  t531 = -(v7130)
  t532 = (extract<31:0>(v7049) + extract<31:0>(v7100))
  t533 = (v7213 & 0x3fffffff)
  t534 = (v7156 - v7130)
  t535 = (v7077 + extract<31:0>(v7117))
  t536 = -(v7278)
  t537 = (v7287 & 0x3fffffff)
  t538 = ((extract<7:0>(v7180) + (((((~(v7094) & ~(v7098)) == 1) ? 0x1 : 0x0) & ((v7227 == 1) ? 0x1 : 0x0)) | (((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0))) - ((((((~(v7111) & ~(v7115)) == 1) ? 0x1 : 0x0) & ((v7301 == 1) ? 0x1 : 0x0)) | (((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7180)))
  t539 = zext<?>(v7360)
  t540 = extract<63:56>(v7697)
  t541 = extract<55:48>(v7697)
  t542 = extract<47:40>(v7697)
  t543 = extract<39:32>(v7697)
  t544 = extract<31:24>(v7697)
  t545 = extract<23:16>(v7697)
  t546 = extract<15:8>(v7697)
  t547 = extract<63:56>(v6780)
  t548 = extract<55:48>(v6780)
  t549 = extract<47:40>(v6780)
  t550 = extract<39:32>(v6780)
  t551 = extract<31:24>(v6780)
  t552 = extract<23:16>(v6780)
  t553 = extract<15:8>(v6780)
  t554 = extract<63:56>(v7721)
  t555 = extract<55:48>(v7721)
  t556 = extract<47:40>(v7721)
  t557 = extract<39:32>(v7721)
  t558 = extract<31:24>(v7721)
  t559 = extract<23:16>(v7721)
  t560 = extract<15:8>(v7721)
  t561 = extract<63:56>(v7500)
  t562 = extract<55:48>(v7500)
  t563 = extract<47:40>(v7500)
  t564 = extract<39:32>(v7500)
  t565 = extract<31:24>(v7500)
  t566 = extract<23:16>(v7500)
  t567 = extract<15:8>(v7500)
  t568 = extract<63:56>(v7572)
  t569 = extract<55:48>(v7572)
  t570 = extract<47:40>(v7572)
  t571 = extract<39:32>(v7572)
  t572 = extract<31:24>(v7572)
  t573 = extract<23:16>(v7572)
  t574 = extract<15:8>(v7572)
  t575 = extract<63:56>(v7645)
  t576 = extract<55:48>(v7645)
  t577 = extract<47:40>(v7645)
  t578 = extract<39:32>(v7645)
  t579 = extract<31:24>(v7645)
  t580 = extract<23:16>(v7645)
  t581 = extract<15:8>(v7645)
  t582 = extract<63:56>(v7817)
  t583 = extract<55:48>(v7817)
  t584 = extract<47:40>(v7817)
  t585 = extract<39:32>(v7817)
  t586 = extract<31:24>(v7817)
  t587 = extract<23:16>(v7817)
  t588 = extract<15:8>(v7817)
  t589 = extract<63:56>(v7908)
  t590 = extract<55:48>(v7908)
  t591 = extract<47:40>(v7908)
  t592 = extract<39:32>(v7908)
  t593 = extract<31:24>(v7908)
  t594 = extract<23:16>(v7908)
  t595 = extract<15:8>(v7908)
  t596 = extract<63:56>(v8017)
  t597 = extract<55:48>(v8017)
  t598 = extract<47:40>(v8017)
  t599 = extract<39:32>(v8017)
  t600 = extract<31:24>(v8017)
  t601 = extract<23:16>(v8017)
  t602 = extract<15:8>(v8017)
  t603 = extract<63:56>(v8102)
  t604 = extract<55:48>(v8102)
  t605 = extract<47:40>(v8102)
  t606 = extract<39:32>(v8102)
  t607 = extract<31:24>(v8102)
  t608 = extract<23:16>(v8102)
  t609 = extract<15:8>(v8102)
  t610 = extract<63:56>(v8134)
  t611 = extract<55:48>(v8134)
  t612 = extract<47:40>(v8134)
  t613 = extract<39:32>(v8134)
  t614 = extract<31:24>(v8134)
  t615 = extract<23:16>(v8134)
  t616 = extract<15:8>(v8134)
  t617 = extract<7:0>(v8423)
  t618 = (0x2 * extract<7:0>(v8423))
  t619 = (0x3 * extract<7:0>(v8423))
  t620 = (0x4 * extract<7:0>(v8423))
  t621 = (0x5 * extract<7:0>(v8423))
  t622 = (0x6 * extract<7:0>(v8423))
  t623 = (0x7 * extract<7:0>(v8423))
  t624 = (0x8 * extract<7:0>(v8423))
  t625 = (0x9 * extract<7:0>(v8423))
  t626 = (0xa * extract<7:0>(v8423))
  t627 = (0xb * extract<7:0>(v8423))
  t628 = (0xc * extract<7:0>(v8423))
  t629 = (0xd * extract<7:0>(v8423))
  t630 = (0xe * extract<7:0>(v8423))
  t631 = (0xf * extract<7:0>(v8423))
  t632 = (0x10 * extract<7:0>(v8423))
  t633 = (0x11 * extract<7:0>(v8423))
  t634 = (0x12 * extract<7:0>(v8423))
  t635 = (0x13 * extract<7:0>(v8423))
  t636 = (0x14 * extract<7:0>(v8423))
  t637 = (0x15 * extract<7:0>(v8423))
  t638 = (0x16 * extract<7:0>(v8423))
  t639 = (0x17 * extract<7:0>(v8423))
  t640 = (0x18 * extract<7:0>(v8423))
  t641 = (0x19 * extract<7:0>(v8423))
  t642 = (0x1a * extract<7:0>(v8423))
  t643 = (0x1b * extract<7:0>(v8423))
  t644 = (0x1c * extract<7:0>(v8423))
  t645 = (0x1d * extract<7:0>(v8423))
  t646 = (0x1e * extract<7:0>(v8423))
  t647 = (0x1f * extract<7:0>(v8423))
  t648 = (0x20 * extract<7:0>(v8423))
  t649 = (0x21 * extract<7:0>(v8423))
  t650 = (0x22 * extract<7:0>(v8423))
  t651 = (0x23 * extract<7:0>(v8423))
  t652 = (0x24 * extract<7:0>(v8423))
  t653 = (0x25 * extract<7:0>(v8423))
  t654 = (0x26 * extract<7:0>(v8423))
  t655 = (0x27 * extract<7:0>(v8423))
  t656 = (0x28 * extract<7:0>(v8423))
  t657 = (0x29 * extract<7:0>(v8423))
  t658 = (0x2a * extract<7:0>(v8423))
  t659 = (0x2b * extract<7:0>(v8423))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425bf657: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409c0ab8: mov rbp, rsp
    rbp = v2783;

    // 0x1409c0ac2: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1409c0aca: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1409c0ad2: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1409c0ada: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1409c0b1b: mov r8, rsi
    r8 = v2855;

    // 0x1409c0b25: mov rcx, r8
    rcx = v2870;

    // 0x1409c0b38: imul rdi, r14
    rdi = v2890;

    // 0x1409c0b42: lea rcx, [r10 + rdx]
    rcx = t1;

    // 0x1409c0b46: mov rdi, rcx
    rdi = v2918;

    // 0x1409c0b49: mov r9, r10
    r9 = v2809;

    // 0x1409c0b4c: mov rbx, r10
    rbx = v2809;

    // 0x1409c0b56: and r9, rdx
    r9 = t2;

    // 0x1409c0b59: add r9, r9
    r9 = t3;

    // 0x1409c0b5c: sub rcx, r9
    rcx = t4;

    // 0x1409c0b5f: mov r9, rdx
    r9 = v2805;

    // 0x1409c0b62: mov r13, rdx
    r13 = v2805;

    // 0x1409c0b69: shr r9, 0x27
    r9 = t5;

    // 0x1409c0b6d: shr r10, 0x27
    r10 = t6;

    // 0x1409c0b71: and r10d, r9d
    r10 = t7;

    // 0x1409c0b7e: mov r11, rbx
    r11 = v2924;

    // 0x1409c0b81: and r11, r9
    r11 = t8;

    // 0x1409c0b84: and rdi, r9
    rdi = t9;

    // 0x1409c0b87: shr rbx, 0x28
    rbx = t10;

    // 0x1409c0b8b: shr r13, 0x28
    r13 = t11;

    // 0x1409c0b92: adc r13d, ebx
    r13 = t12;

    // 0x1409c0b95: and rcx, r9
    rcx = t13;

    // 0x1409c0b9b: sbb r13d, r10d
    r13 = t14;

    // 0x1409c0b9e: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1409c0ba9: shl r13, 0x28
    r13 = t15;

    // 0x1409c0bad: or r13, rcx
    r13 = t16;

    // 0x1409c0bb7: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1409c0bc3: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1409c0bcf: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1409c0bd8: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1409c0be0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1409c0bfb: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1409c0c0a: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1409c0c12: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1409c0c21: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1409c0c44: mov rax, r8
    rax = v2870;

    // 0x1409c0c74: imul r9, r14
    r9 = v3239;

    // 0x1409c0c78: mov r13, qword ptr [rbp - 0x18]
    r13 = v2807;

    // 0x1409c0c88: mov rbx, rax
    rbx = v3266;

    // 0x1409c0cb3: mov rdi, r8
    rdi = v2870;

    // 0x1409c0cc6: imul r9, r14
    r9 = v3367;

    // 0x1409c0cfc: mov rcx, r8
    rcx = v2870;

    // 0x1409c0d0f: imul rdi, r14
    rdi = v3453;

    // 0x1409c0d5d: add rdx, rcx
    rdx = t17;

    // 0x1409c0d86: mov rax, rsi
    rax = v2855;

    // 0x1409c0d8d: sub rax, r11
    rax = t18;

    // 0x1409c0d90: sub rax, rcx
    rax = t19;

    // 0x1409c0d9d: add rdi, rax
    rdi = t20;

    // 0x1409c0da0: mov al, byte ptr [rbp - 1]
    rax = t21;

    // 0x1409c0da3: or al, dl
    rax = t22;

    // 0x1409c0da5: mov r9, rdx
    r9 = v3593;

    // 0x1409c0daf: imul rdi, rax
    rdi = v3626;

    // 0x1409c0db3: add rcx, r11
    rcx = t23;

    // 0x1409c0db6: add rcx, rdi
    rcx = t24;

    // 0x1409c0ddf: mov rcx, rsi
    rcx = v3710;

    // 0x1409c0df2: imul rdi, rax
    rdi = v3730;

    // 0x1409c0e1d: imul rcx, rax
    rcx = v3788;

    // 0x1409c0e5c: mov rdi, r14
    rdi = v2853;

    // 0x1409c0e63: imul rdx, r14
    rdx = v3866;

    // 0x1409c0e87: mov rax, r10
    rax = v3147;

    // 0x1409c0e91: imul rcx, r9
    rcx = v3918;

    // 0x1409c0ec9: add rdx, rax
    rdx = v4015;

    // 0x1409c0f01: mov rdx, rcx
    rdx = v4085;

    // 0x1409c0f09: mov r8, qword ptr [rbp - 0x68]
    r8 = v3149;

    // 0x1409c0f0d: mov r14, r8
    r14 = v4097;

    // 0x1409c0f1a: imul rdx, rdi
    rdx = v4093;

    // 0x1409c0f34: mov r12, rax
    r12 = v4137;

    // 0x1409c0f46: add r12, rax
    r12 = v4172;

    // 0x1409c0f50: mov rdi, r10
    rdi = v4195;

    // 0x1409c0f57: add rdi, r12
    rdi = v4187;

    // 0x1409c0f96: mov rsi, rdx
    rsi = v4236;

    // 0x1409c1007: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4137;

    // 0x1409c100f: mov r14, qword ptr [rbp - 0x68]
    r14 = v3149;

    // 0x1409c1013: mov rax, r14
    rax = v4508;

    // 0x1409c1025: mov rcx, rdx
    rcx = v4236;

    // 0x1409c102f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4218;

    // 0x1409c109c: mov rdx, rax
    rdx = v4736;

    // 0x1409c10a6: mov rax, qword ptr [rbp - 0x50]
    rax = v3928;

    // 0x1409c10ad: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4122;

    // 0x1409c10d8: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4812;

    // 0x1409c10f1: mov r9, qword ptr [rbp - 0x80]
    r9 = v3188;

    // 0x1409c10f5: mov rsi, r9
    rsi = v4845;

    // 0x1409c10f8: xor rsi, rdx
    rsi = t25;

    // 0x1409c10fb: imul rsi, rdx
    rsi = t26;

    // 0x1409c10ff: mov rcx, rsi
    rcx = v4856;

    // 0x1409c1102: shr rcx, 0x3c
    rcx = t27;

    // 0x1409c1106: mov rax, rsi
    rax = v4856;

    // 0x1409c1109: shr rax, 0x20
    rax = t28;

    // 0x1409c110d: shr rax, cl
    rax = t29;

    // 0x1409c111a: mov r8, r9
    r8 = v4845;

    // 0x1409c111d: mov r10, r9
    r10 = v4845;

    // 0x1409c1120: xor r8, rdi
    r8 = t30;

    // 0x1409c1123: imul r8, rdi
    r8 = t31;

    // 0x1409c1127: mov rcx, r8
    rcx = v4898;

    // 0x1409c112a: shr rcx, 0x3c
    rcx = t32;

    // 0x1409c112e: mov r9, r8
    r9 = v4898;

    // 0x1409c1131: shr r9, 0x20
    r9 = t33;

    // 0x1409c1135: shr r9, cl
    r9 = t34;

    // 0x1409c1138: xor rax, rsi
    rax = t35;

    // 0x1409c113b: imul rax, rdx
    rax = t36;

    // 0x1409c113f: xor r9, r8
    r9 = t37;

    // 0x1409c1142: imul r9, rdi
    r9 = t38;

    // 0x1409c1150: mov rdi, r10
    rdi = v4889;

    // 0x1409c1153: xor rdi, rsi
    rdi = t39;

    // 0x1409c1156: imul rdi, rsi
    rdi = t40;

    // 0x1409c115a: mov rcx, rdi
    rcx = v4960;

    // 0x1409c115d: shr rcx, 0x3c
    rcx = t41;

    // 0x1409c1161: mov rdx, rdi
    rdx = v4960;

    // 0x1409c1164: shr rdx, 0x20
    rdx = t42;

    // 0x1409c1168: shr rdx, cl
    rdx = t43;

    // 0x1409c116b: xor rdx, rdi
    rdx = t44;

    // 0x1409c116e: imul rdx, rsi
    rdx = t45;

    // 0x1409c1172: xor rdx, rax
    rdx = t46;

    // 0x1409c117f: mov rdi, r10
    rdi = v4889;

    // 0x1409c1182: xor rdi, rsi
    rdi = t47;

    // 0x1409c1185: imul rdi, rsi
    rdi = t48;

    // 0x1409c1189: mov rcx, rdi
    rcx = v5018;

    // 0x1409c118c: shr rcx, 0x3c
    rcx = t49;

    // 0x1409c1190: mov r8, rdi
    r8 = v5018;

    // 0x1409c1193: shr r8, 0x20
    r8 = t50;

    // 0x1409c1197: shr r8, cl
    r8 = t51;

    // 0x1409c11a4: xor rcx, rdx
    rcx = t52;

    // 0x1409c11a7: xor r8, rdi
    r8 = t53;

    // 0x1409c11aa: imul r8, rsi
    r8 = t54;

    // 0x1409c11ae: xor r8, rax
    r8 = t55;

    // 0x1409c11bb: xor rdi, r8
    rdi = t56;

    // 0x1409c11be: xor r9, rax
    r9 = t57;

    // 0x1409c11cf: add rdx, r9
    rdx = t58;

    // 0x1409c11d4: or rdi, rcx
    rdi = t59;

    // 0x1409c11d7: sete sil
    rsi = t60;

    // 0x1409c11e5: mov r8, r10
    r8 = v4889;

    // 0x1409c11e8: xor r8, rdi
    r8 = t61;

    // 0x1409c11eb: imul r8, rdi
    r8 = t62;

    // 0x1409c11ef: mov rcx, r8
    rcx = v5138;

    // 0x1409c11f2: shr rcx, 0x3c
    rcx = t63;

    // 0x1409c11f6: mov r9, r8
    r9 = v5138;

    // 0x1409c11f9: shr r9, 0x20
    r9 = t64;

    // 0x1409c11fd: shr r9, cl
    r9 = t65;

    // 0x1409c1200: xor r9, r8
    r9 = t66;

    // 0x1409c1203: imul r9, rdi
    r9 = t67;

    // 0x1409c1207: xor r9, rax
    r9 = t68;

    // 0x1409c121c: sete al
    rax = t69;

    // 0x1409c121f: and eax, esi
    rax = t70;

    // 0x1409c1221: mov r11, rax
    r11 = v5200;

    // 0x1409c1235: mov r8, r14
    r8 = v4508;

    // 0x1409c1238: xor r8, rdi
    r8 = v5220;

    // 0x1409c123f: mov rcx, r8
    rcx = v5231;

    // 0x1409c1246: mov rsi, r8
    rsi = v5231;

    // 0x1409c125a: mov r10, r14
    r10 = v4508;

    // 0x1409c125d: xor r10, r9
    r10 = v5260;

    // 0x1409c1264: mov rcx, r10
    rcx = v5271;

    // 0x1409c126b: mov rax, r10
    rax = v5271;

    // 0x1409c129d: mov rdi, r14
    rdi = v4508;

    // 0x1409c12a0: xor rdi, rsi
    rdi = v5338;

    // 0x1409c12a7: mov rcx, rdi
    rcx = v5349;

    // 0x1409c12ae: mov r9, rdi
    r9 = v5349;

    // 0x1409c12cf: imul rdx, r11
    rdx = t71;

    // 0x1409c12d3: mov r13, qword ptr [rbp - 0x78]
    r13 = v2811;

    // 0x1409c12da: mov r11, qword ptr [rbp - 0x48]
    r11 = v2853;

    // 0x1409c12ef: sub rdi, rdx
    rdi = t72;

    // 0x1409c12f2: imul rdi, rcx
    rdi = v5435;

    // 0x1409c130d: mov r8, r14
    r8 = v4508;

    // 0x1409c1310: xor r8, rsi
    r8 = v5467;

    // 0x1409c1317: mov rcx, r8
    rcx = v5478;

    // 0x1409c131e: mov r9, r8
    r9 = v5478;

    // 0x1409c134e: mov r10, rcx
    r10 = v5559;

    // 0x1409c135b: mov r8, r14
    r8 = v4508;

    // 0x1409c135e: xor r8, rsi
    r8 = v5563;

    // 0x1409c1365: mov rcx, r8
    rcx = v5574;

    // 0x1409c136c: mov r9, r8
    r9 = v5574;

    // 0x1409c138b: add rdi, rdx
    rdi = t73;

    // 0x1409c138e: sub r9, rdi
    r9 = t74;

    // 0x1409c139b: add r12, r9
    r12 = t75;

    // 0x1409c13a2: add r12, rdi
    r12 = v5641;

    // 0x1409c13af: mov r15, qword ptr [rbp - 0x40]
    r15 = v3134;

    // 0x1409c13b3: mov rax, r15
    rax = v5681;

    // 0x1409c13b6: xor rax, rsi
    rax = t76;

    // 0x1409c13b9: imul rax, rsi
    rax = t77;

    // 0x1409c13bd: mov rcx, rax
    rcx = v5692;

    // 0x1409c13c0: shr rcx, 0x3c
    rcx = t78;

    // 0x1409c13c4: mov rdx, rax
    rdx = v5692;

    // 0x1409c13c7: shr rdx, 0x20
    rdx = t79;

    // 0x1409c13cb: shr rdx, cl
    rdx = t80;

    // 0x1409c13ce: xor rdx, rax
    rdx = t81;

    // 0x1409c13db: mov r8, r15
    r8 = v5681;

    // 0x1409c13de: xor r8, rdi
    r8 = t82;

    // 0x1409c13e1: imul r8, rdi
    r8 = t83;

    // 0x1409c13e5: mov rcx, r8
    rcx = v5739;

    // 0x1409c13e8: shr rcx, 0x3c
    rcx = t84;

    // 0x1409c13ec: mov rax, r8
    rax = v5739;

    // 0x1409c13ef: shr rax, 0x20
    rax = t85;

    // 0x1409c13f3: shr rax, cl
    rax = t86;

    // 0x1409c13f6: imul rdx, rsi
    rdx = t87;

    // 0x1409c13fa: xor rax, r8
    rax = t88;

    // 0x1409c13fd: imul rax, rdi
    rax = t89;

    // 0x1409c1401: xor rdx, rax
    rdx = t90;

    // 0x1409c140e: mov rdi, r15
    rdi = v5681;

    // 0x1409c1411: xor rdi, rsi
    rdi = t91;

    // 0x1409c1414: imul rdi, rsi
    rdi = t92;

    // 0x1409c1418: mov rcx, rdi
    rcx = v5801;

    // 0x1409c141b: shr rcx, 0x3c
    rcx = t93;

    // 0x1409c141f: mov r8, rdi
    r8 = v5801;

    // 0x1409c1422: shr r8, 0x20
    r8 = t94;

    // 0x1409c1426: shr r8, cl
    r8 = t95;

    // 0x1409c1433: xor rcx, rdx
    rcx = t96;

    // 0x1409c1436: xor r8, rdi
    r8 = t97;

    // 0x1409c1439: imul r8, rsi
    r8 = t98;

    // 0x1409c143d: xor r8, rax
    r8 = t99;

    // 0x1409c144a: xor rdx, r8
    rdx = t100;

    // 0x1409c144d: or rdx, rcx
    rdx = t101;

    // 0x1409c145a: mov rdi, r15
    rdi = v5681;

    // 0x1409c145d: xor rdi, rsi
    rdi = t102;

    // 0x1409c1460: imul rdi, rsi
    rdi = t103;

    // 0x1409c1464: mov rcx, rdi
    rcx = v5884;

    // 0x1409c1467: shr rcx, 0x3c
    rcx = t104;

    // 0x1409c146b: mov r8, rdi
    r8 = v5884;

    // 0x1409c146e: shr r8, 0x20
    r8 = t105;

    // 0x1409c1472: shr r8, cl
    r8 = t106;

    // 0x1409c1475: xor r8, rdi
    r8 = t107;

    // 0x1409c1478: imul r8, rsi
    r8 = t108;

    // 0x1409c147c: xor r8, rax
    r8 = t109;

    // 0x1409c1489: xor rcx, r8
    rcx = t110;

    // 0x1409c148f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3593;

    // 0x1409c14a0: sub r14, r12
    r14 = t111;

    // 0x1409c14aa: imul r14, rdi
    r14 = v5953;

    // 0x1409c14ae: or rcx, rdx
    rcx = t112;

    // 0x1409c14b6: sete cl
    rcx = t113;

    // 0x1409c14b9: and ecx, esi
    rcx = t114;

    // 0x1409c14bb: mov rbx, rcx
    rbx = v5990;

    // 0x1409c14cc: mov rsi, r15
    rsi = v5681;

    // 0x1409c14cf: xor rsi, rdx
    rsi = t115;

    // 0x1409c14d2: imul rsi, rdx
    rsi = t116;

    // 0x1409c14d6: mov rcx, rsi
    rcx = v6021;

    // 0x1409c14d9: shr rcx, 0x3c
    rcx = t117;

    // 0x1409c14dd: mov rdi, rsi
    rdi = v6021;

    // 0x1409c14e0: shr rdi, 0x20
    rdi = t118;

    // 0x1409c14e4: shr rdi, cl
    rdi = t119;

    // 0x1409c14e7: xor rdi, rsi
    rdi = t120;

    // 0x1409c14ea: imul rdi, rdx
    rdi = t121;

    // 0x1409c14ee: xor rdi, rax
    rdi = t122;

    // 0x1409c14f8: mov rcx, rdi
    rcx = v6061;

    // 0x1409c14fb: sub rcx, r12
    rcx = t123;

    // 0x1409c14fe: sub rcx, r14
    rcx = t124;

    // 0x1409c150b: add r8, rcx
    r8 = t125;

    // 0x1409c1518: mov r11, qword ptr [rbp - 0x20]
    r11 = v2805;

    // 0x1409c151c: mov rdi, r11
    rdi = v6109;

    // 0x1409c151f: xor rdi, rsi
    rdi = t126;

    // 0x1409c1522: imul rdi, rsi
    rdi = t127;

    // 0x1409c1526: mov rcx, rdi
    rcx = v6120;

    // 0x1409c1529: shr rcx, 0x3c
    rcx = t128;

    // 0x1409c152d: mov rdx, rdi
    rdx = v6120;

    // 0x1409c1530: shr rdx, 0x20
    rdx = t129;

    // 0x1409c1534: shr rdx, cl
    rdx = t130;

    // 0x1409c1537: xor rdx, rdi
    rdx = t131;

    // 0x1409c1544: mov r10, r11
    r10 = v6109;

    // 0x1409c1547: xor r10, rdi
    r10 = t132;

    // 0x1409c154a: imul r10, rdi
    r10 = t133;

    // 0x1409c154e: mov rcx, r10
    rcx = v6167;

    // 0x1409c1551: shr rcx, 0x3c
    rcx = t134;

    // 0x1409c1555: mov r9, r10
    r9 = v6167;

    // 0x1409c1558: shr r9, 0x20
    r9 = t135;

    // 0x1409c155c: shr r9, cl
    r9 = t136;

    // 0x1409c155f: imul rdx, rsi
    rdx = t137;

    // 0x1409c1563: xor r9, r10
    r9 = t138;

    // 0x1409c1566: imul r9, rdi
    r9 = t139;

    // 0x1409c156a: xor rdx, r9
    rdx = t140;

    // 0x1409c1577: mov rdi, r11
    rdi = v6109;

    // 0x1409c157a: xor rdi, rsi
    rdi = t141;

    // 0x1409c157d: imul rdi, rsi
    rdi = t142;

    // 0x1409c1581: mov rcx, rdi
    rcx = v6229;

    // 0x1409c1584: shr rcx, 0x3c
    rcx = t143;

    // 0x1409c1588: mov r10, rdi
    r10 = v6229;

    // 0x1409c158b: shr r10, 0x20
    r10 = t144;

    // 0x1409c158f: shr r10, cl
    r10 = t145;

    // 0x1409c159c: xor rcx, rdx
    rcx = t146;

    // 0x1409c159f: xor r10, rdi
    r10 = t147;

    // 0x1409c15a2: imul r10, rsi
    r10 = t148;

    // 0x1409c15a6: xor r10, r9
    r10 = t149;

    // 0x1409c15b3: xor rdx, r10
    rdx = t150;

    // 0x1409c15b6: or rdx, rcx
    rdx = t151;

    // 0x1409c15c3: mov rdi, r11
    rdi = v6109;

    // 0x1409c15c6: xor rdi, rsi
    rdi = t152;

    // 0x1409c15c9: imul rdi, rsi
    rdi = t153;

    // 0x1409c15cd: mov rcx, rdi
    rcx = v6312;

    // 0x1409c15d0: shr rcx, 0x3c
    rcx = t154;

    // 0x1409c15d4: mov r10, rdi
    r10 = v6312;

    // 0x1409c15d7: shr r10, 0x20
    r10 = t155;

    // 0x1409c15db: shr r10, cl
    r10 = t156;

    // 0x1409c15de: xor r10, rdi
    r10 = t157;

    // 0x1409c15e1: imul r10, rsi
    r10 = t158;

    // 0x1409c15e5: xor r10, r9
    r10 = t159;

    // 0x1409c15f2: xor rcx, r10
    rcx = t160;

    // 0x1409c15f5: imul r8, rbx
    r8 = t161;

    // 0x1409c15f9: mov rax, qword ptr [rbp - 0x58]
    rax = v3968;

    // 0x1409c1602: lea r10, [r14 + r8]
    r10 = t162;

    // 0x1409c1606: add r10, r12
    r10 = t163;

    // 0x1409c1613: sub rbx, r10
    rbx = t164;

    // 0x1409c1622: or rcx, rdx
    rcx = t165;

    // 0x1409c162f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3750;

    // 0x1409c163d: sete r15b
    r15 = t166;

    // 0x1409c164e: mov rsi, r11
    rsi = v6109;

    // 0x1409c1651: xor rsi, rdx
    rsi = t167;

    // 0x1409c1654: imul rsi, rdx
    rsi = t168;

    // 0x1409c1658: mov rcx, rsi
    rcx = v6455;

    // 0x1409c165b: shr rcx, 0x3c
    rcx = t169;

    // 0x1409c165f: mov rax, rsi
    rax = v6455;

    // 0x1409c1662: shr rax, 0x20
    rax = t170;

    // 0x1409c1666: shr rax, cl
    rax = t171;

    // 0x1409c1669: xor rax, rsi
    rax = t172;

    // 0x1409c166c: imul rax, rdx
    rax = t173;

    // 0x1409c1670: xor rax, r9
    rax = t174;

    // 0x1409c167a: mov rcx, rax
    rcx = v6495;

    // 0x1409c167d: sub rcx, r12
    rcx = t175;

    // 0x1409c1680: sub rcx, r14
    rcx = t176;

    // 0x1409c1683: sub rcx, r8
    rcx = t177;

    // 0x1409c1686: sub rcx, rbx
    rcx = v6531;

    // 0x1409c1693: add rax, rcx
    rax = t178;

    // 0x1409c1696: add r10, qword ptr [rbp - 0x90]
    r10 = t179;

    // 0x1409c169d: add r10, rbx
    r10 = v6557;

    // 0x1409c16aa: add rcx, r10
    rcx = t180;

    // 0x1409c16b1: add rcx, rax
    rcx = v6575;

    // 0x1409c16c2: mov r8, r13
    r8 = v5409;

    // 0x1409c16c8: mov r13, qword ptr [rbp - 0x70]
    r13 = v3147;

    // 0x1409c16cc: mov rdx, r13
    rdx = v6617;

    // 0x1409c16cf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3108;

    // 0x1409c16d6: sub rdx, r9
    rdx = t181;

    // 0x1409c16d9: add rdx, rax
    rdx = t182;

    // 0x1409c16df: mov r10, r8
    r10 = v6608;

    // 0x1409c16e8: mov rax, rdi
    rax = v6431;

    // 0x1409c16ee: sub rax, r9
    rax = t183;

    // 0x1409c16f1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5605;

    // 0x1409c16f5: or rsi, qword ptr [rbp - 0x18]
    rsi = v5415;

    // 0x1409c16f9: imul rax, rsi
    rax = v6667;

    // 0x1409c1701: sub rdx, rax
    rdx = t184;

    // 0x1409c170e: add r8, rdx
    r8 = t185;

    // 0x1409c1711: mov r14, qword ptr [rbp - 0x38]
    r14 = v5961;

    // 0x1409c1715: imul r8, r14
    r8 = v6709;

    // 0x1409c1719: add r8, rax
    r8 = t186;

    // 0x1409c171c: add r9, r8
    r9 = t187;

    // 0x1409c171f: mov r12, qword ptr [rbp - 0x30]
    r12 = v5990;

    // 0x1409c1723: mov rax, r12
    rax = v6739;

    // 0x1409c1726: or rax, qword ptr [rbp - 0x10]
    rax = v6741;

    // 0x1409c172a: or rax, r15
    rax = v6743;

    // 0x1409c1731: neg r8
    r8 = t188;

    // 0x1409c1734: imul r8, rax
    r8 = t189;

    // 0x1409c1738: add r8, r9
    r8 = t190;

    // 0x1409c1748: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3928;

    // 0x1409c175d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3134;

    // 0x1409c1761: add rdx, rcx
    rdx = t191;

    // 0x1409c1764: imul rdx, rsi
    rdx = v6813;

    // 0x1409c1768: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3121;

    // 0x1409c176f: add rbx, r10
    rbx = t192;

    // 0x1409c1772: sub rbx, rdx
    rbx = t193;

    // 0x1409c1775: add rbx, rax
    rbx = t194;

    // 0x1409c1782: imul rax, r10
    rax = t195;

    // 0x1409c1786: add rax, rcx
    rax = t196;

    // 0x1409c1789: sub rax, rdx
    rax = t197;

    // 0x1409c178f: add r9, rdx
    r9 = t198;

    // 0x1409c1792: or r12, r14
    r12 = t199;

    // 0x1409c1799: mov rcx, rbx
    rcx = v6843;

    // 0x1409c179c: imul rcx, r12
    rcx = t200;

    // 0x1409c17a0: sub rax, rcx
    rax = t201;

    // 0x1409c17a3: sub rbx, rcx
    rbx = t202;

    // 0x1409c17a6: add r9, rcx
    r9 = t203;

    // 0x1409c17ae: sub rbx, rax
    rbx = v6921;

    // 0x1409c17b1: add r9, rax
    r9 = v6929;

    // 0x1409c17be: add rax, r9
    rax = t204;

    // 0x1409c17c5: add rax, rbx
    rax = v6959;

    // 0x1409c17ce: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3175;

    // 0x1409c17d5: or eax, ecx
    rax = t205;

    // 0x1409c17d7: lea r10d, [rdi + rcx]
    r10 = t206;

    // 0x1409c17db: mov rsi, rcx
    rsi = v6992;

    // 0x1409c17de: mov ecx, r10d
    rcx = t206;

    // 0x1409c17e1: sub r10d, eax
    r10 = t207;

    // 0x1409c17ef: and ecx, r9d
    rcx = t208;

    // 0x1409c17f2: and r10d, r9d
    r10 = t209;

    // 0x1409c17f5: mov rax, rsi
    rax = v7005;

    // 0x1409c17f8: mov r15, rsi
    r15 = v7005;

    // 0x1409c17fb: shr rax, 0x1e
    rax = t210;

    // 0x1409c17ff: mov r13, rdi
    r13 = v6431;

    // 0x1409c180c: lea ebx, [rax + r13]
    rbx = t211;

    // 0x1409c1810: or r13d, eax
    r13 = t212;

    // 0x1409c1818: seta r14b
    r14 = t213;

    // 0x1409c1822: seta r12b
    r12 = t214;

    // 0x1409c1826: add ebx, r14d
    rbx = t215;

    // 0x1409c1829: mov ecx, ebx
    rcx = t215;

    // 0x1409c182b: and ecx, r9d
    rcx = t216;

    // 0x1409c182e: sub ebx, r13d
    rbx = t217;

    // 0x1409c1831: sub ebx, r12d
    rbx = t218;

    // 0x1409c1834: and r9d, ebx
    r9 = t219;

    // 0x1409c1837: shl rbx, 0x1e
    rbx = t220;

    // 0x1409c183b: or r10, rbx
    r10 = t221;

    // 0x1409c183e: mov rdx, r15
    rdx = v7047;

    // 0x1409c1841: shr rdx, 0x3c
    rdx = t222;

    // 0x1409c184b: or bl, dl
    rbx = t223;

    // 0x1409c184f: seta sil
    rsi = t224;

    // 0x1409c1853: add eax, r14d
    rax = t225;

    // 0x1409c185b: sete al
    rax = t226;

    // 0x1409c185e: and r14b, al
    r14 = t227;

    // 0x1409c1861: or r14b, sil
    r14 = t228;

    // 0x1409c1871: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3819;

    // 0x1409c187c: seta al
    rax = t229;

    // 0x1409c1889: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4027;

    // 0x1409c1890: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4824;

    // 0x1409c189b: add r13d, r12d
    r13 = t230;

    // 0x1409c189e: neg r13d
    r13 = t231;

    // 0x1409c18a8: sete cl
    rcx = t232;

    // 0x1409c18ab: add dil, dl
    rdi = t223;

    // 0x1409c18ae: add dil, r14b
    rdi = t233;

    // 0x1409c18b1: and r12b, cl
    r12 = t234;

    // 0x1409c18b4: or r12b, al
    r12 = t235;

    // 0x1409c18b7: add r12b, bl
    r12 = t236;

    // 0x1409c18ba: sub dil, r12b
    rdi = t237;

    // 0x1409c18c7: and r13, r10
    r13 = t238;

    // 0x1409c18ca: movzx eax, dil
    rax = t239;

    // 0x1409c18ce: shl rax, 0x3c
    rax = t240;

    // 0x1409c18d2: or r13, rax
    r13 = t241;

    // 0x1409c18d5: mov rax, qword ptr [rbp - 0xf8]
    rax = v3529;

    // 0x1409c18dc: add rax, r13
    rax = t242;

    // 0x1409c18df: mov r10, qword ptr [rbp - 0x20]
    r10 = v6677;

    // 0x1409c18e3: imul rax, r10
    rax = v7380;

    // 0x1409c18e7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3548;

    // 0x1409c18ee: sub rsi, rax
    rsi = t243;

    // 0x1409c18f1: add rax, qword ptr [rbp - 0x108]
    rax = t244;

    // 0x1409c1902: add r9, rax
    r9 = t245;

    // 0x1409c190f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3149;

    // 0x1409c1925: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3307;

    // 0x1409c192f: imul rdx, r10
    rdx = v7438;

    // 0x1409c1933: mov rax, r10
    rax = v7388;

    // 0x1409c1939: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4736;

    // 0x1409c1940: sub rdi, rdx
    rdi = v7460;

    // 0x1409c1943: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6889;

    // 0x1409c1947: imul rdi, rbx
    rdi = t246;

    // 0x1409c194b: mov r15, qword ptr [rbp - 0x10]
    r15 = v6403;

    // 0x1409c194f: or rbx, r15
    rbx = v7470;

    // 0x1409c1952: mov r12, qword ptr [rbp - 0x28]
    r12 = v6437;

    // 0x1409c1956: mov r10, r12
    r10 = v7485;

    // 0x1409c1959: or r10, rbx
    r10 = v7478;

    // 0x1409c195c: imul rsi, r10
    rsi = t247;

    // 0x1409c1960: add r9, rsi
    r9 = t248;

    // 0x1409c1963: sub rcx, rdx
    rcx = v7426;

    // 0x1409c1966: sub r14, rdx
    r14 = v7432;

    // 0x1409c1969: add rdx, rdi
    rdx = v7472;

    // 0x1409c196c: sub rcx, rdi
    rcx = t249;

    // 0x1409c196f: sub r14, rdi
    r14 = t249;

    // 0x1409c1976: add rdx, rcx
    rdx = v7524;

    // 0x1409c1979: sub r14, rcx
    r14 = v7540;

    // 0x1409c1980: add r14, rdx
    r14 = v7552;

    // 0x1409c198d: mov r15, qword ptr [rbp - 0x78]
    r15 = v2811;

    // 0x1409c1994: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3090;

    // 0x1409c199b: sub rcx, rdi
    rcx = t250;

    // 0x1409c19a8: add rdx, rcx
    rdx = t251;

    // 0x1409c19ab: imul rdx, rax
    rdx = v7603;

    // 0x1409c19af: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2809;

    // 0x1409c19b6: sub rsi, rdi
    rsi = t252;

    // 0x1409c19b9: sub rsi, rdx
    rsi = t253;

    // 0x1409c19bc: imul rsi, r10
    rsi = t254;

    // 0x1409c19c0: add rsi, rdx
    rsi = t255;

    // 0x1409c19c3: add rsi, rdi
    rsi = t256;

    // 0x1409c19d0: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3162;

    // 0x1409c19df: add rcx, rdx
    rcx = v7655;

    // 0x1409c19e7: mov dil, byte ptr [rbp - 1]
    rdi = t257;

    // 0x1409c19ee: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5541;

    // 0x1409c19fc: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x1409c1a03: mov r15, qword ptr [rbp - 0x58]
    r15 = v6587;

    // 0x1409c1a10: mov r8, qword ptr [rbp - 0x50]
    r8 = v6971;

    // 0x1409c1a44: or rax, r10
    rax = v7489;

    // 0x1409c1a47: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3175;

    // 0x1409c1a4e: sub rcx, r13
    rcx = t258;

    // 0x1409c1a51: imul rcx, rax
    rcx = t259;

    // 0x1409c1a55: add rcx, r13
    rcx = t260;

    // 0x1409c1a60: mov rax, qword ptr [rbp - 0x80]
    rax = v3188;

    // 0x1409c1a64: sub r11, rax
    r11 = t261;

    // 0x1409c1a67: imul r11, qword ptr [rbp - 0x20]
    r11 = v7838;

    // 0x1409c1a6c: add r11, rax
    r11 = t262;

    // 0x1409c1a79: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3190;

    // 0x1409c1a80: imul rax, rcx
    rax = t263;

    // 0x1409c1a84: sub rcx, r11
    rcx = t264;

    // 0x1409c1a87: imul rcx, rbx
    rcx = t265;

    // 0x1409c1a8b: sub rax, r11
    rax = t266;

    // 0x1409c1a8e: sub rax, rcx
    rax = t267;

    // 0x1409c1a91: add rcx, r11
    rcx = t268;

    // 0x1409c1a94: mov r11, qword ptr [rbp - 0x28]
    r11 = v6437;

    // 0x1409c1a9c: add rcx, rax
    rcx = v7894;

    // 0x1409c1ab1: mov r9, qword ptr [rbp - 0x30]
    r9 = v5990;

    // 0x1409c1ab5: imul rax, r9
    rax = t269;

    // 0x1409c1ac3: add rcx, rax
    rcx = t270;

    // 0x1409c1ac6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3070;

    // 0x1409c1acd: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6495;

    // 0x1409c1ad4: add rdx, rsi
    rdx = t271;

    // 0x1409c1ad7: add rdx, rax
    rdx = t272;

    // 0x1409c1ada: mov r10, qword ptr [rbp - 0x10]
    r10 = v6403;

    // 0x1409c1ae2: sub rdx, rcx
    rdx = v7957;

    // 0x1409c1aef: add rax, rdx
    rax = t273;

    // 0x1409c1afc: imul rdx, r9
    rdx = t274;

    // 0x1409c1b00: add rcx, rdx
    rcx = v7991;

    // 0x1409c1b0d: add rdx, rcx
    rdx = t275;

    // 0x1409c1b14: add rdx, rax
    rdx = v8005;

    // 0x1409c1b29: mov rdx, rsi
    rdx = v7945;

    // 0x1409c1b2f: add rax, qword ptr [rbp - 0xa0]
    rax = t276;

    // 0x1409c1b36: imul rax, r9
    rax = t277;

    // 0x1409c1b47: sub rdx, rax
    rdx = t278;

    // 0x1409c1b54: add rsi, rdx
    rsi = t279;

    // 0x1409c1b61: add rdx, rax
    rdx = t280;

    // 0x1409c1b68: add rdx, rsi
    rdx = v8090;

    // 0x1409c1b85: add rcx, qword ptr [rbp - 0x60]
    rcx = t281;

    // 0x1409c1b9b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5200;

    // 0x1409c1ba2: imul rax, rcx
    rax = t282;

    // 0x1409c1bb0: imul rdx, rcx
    rdx = t283;

    // 0x1409c1bbe: add rcx, rdx
    rcx = t284;

    // 0x1409c1bc1: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8169;

    // 0x1409c1bc6: sub rdx, rcx
    rdx = t285;

    // 0x1409c1bd3: add rsi, rdx
    rsi = t286;

    // 0x1409c1bdb: sub rdx, rsi
    rdx = v8181;

    // 0x1409c1be8: add rdi, rdx
    rdi = t287;

    // 0x1409c1beb: imul rdi, qword ptr [rbp - 0x38]
    rdi = v8213;

    // 0x1409c1bf0: sub rdx, rdi
    rdx = t288;

    // 0x1409c1bfd: add r8, rdx
    r8 = t289;

    // 0x1409c1c00: imul r8, r9
    r8 = t290;

    // 0x1409c1c04: sub rdx, r8
    rdx = t291;

    // 0x1409c1c11: add r9, rdx
    r9 = t292;

    // 0x1409c1c18: sub rdx, r9
    rdx = v8247;

    // 0x1409c1c25: add r10, rdx
    r10 = t293;

    // 0x1409c1c2c: add rax, qword ptr [rbp - 0x70]
    rax = t294;

    // 0x1409c1c30: add rax, rcx
    rax = t295;

    // 0x1409c1c33: add rax, rsi
    rax = v8299;

    // 0x1409c1c36: add rax, rdi
    rax = t296;

    // 0x1409c1c39: add rax, r8
    rax = t297;

    // 0x1409c1c3c: add rax, r9
    rax = v8323;

    // 0x1409c1c3f: add rax, r10
    rax = v8331;

    // 0x1409c1c4c: add rcx, rax
    rcx = t298;

    // 0x1409c1c4f: add rcx, r15
    rcx = t299;

    // 0x1409c1c59: pop rbp
    rbp = v2057;

    // 0x1403f3c93: mov rsp, r12
    rsp = v7695;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6780;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7721;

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
    r9 = v7500;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7572;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7645;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7665;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7817;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7908;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f3ca3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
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
    *(uint8_t*)0x7fff001fee77 = t307;
    *(uint8_t*)0x7fff001fee76 = t308;
    *(uint8_t*)0x7fff001fee75 = t309;
    *(uint8_t*)0x7fff001fee74 = t310;
    *(uint8_t*)0x7fff001fee73 = t311;
    *(uint8_t*)0x7fff001fee72 = t312;
    *(uint8_t*)0x7fff001fee71 = t313;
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
    *(uint8_t*)0x7fff001fee97 = t314;
    *(uint8_t*)0x7fff001fee96 = t315;
    *(uint8_t*)0x7fff001fee95 = t316;
    *(uint8_t*)0x7fff001fee94 = t317;
    *(uint8_t*)0x7fff001fee93 = t318;
    *(uint8_t*)0x7fff001fee92 = t319;
    *(uint8_t*)0x7fff001fee91 = t320;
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
    *(uint8_t*)0x7fff001feecf = t321;
    *(uint8_t*)0x7fff001feece = t322;
    *(uint8_t*)0x7fff001feecd = t323;
    *(uint8_t*)0x7fff001feecc = t324;
    *(uint8_t*)0x7fff001feecb = t325;
    *(uint8_t*)0x7fff001feeca = t326;
    *(uint8_t*)0x7fff001feec9 = t327;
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
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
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
    *(uint8_t*)0x7fff001fef2f = t335;
    *(uint8_t*)0x7fff001fef2e = t336;
    *(uint8_t*)0x7fff001fef2d = t337;
    *(uint8_t*)0x7fff001fef2c = t338;
    *(uint8_t*)0x7fff001fef2b = t339;
    *(uint8_t*)0x7fff001fef2a = t340;
    *(uint8_t*)0x7fff001fef29 = t341;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t342;
    *(uint8_t*)0x7fff001fef3e = t343;
    *(uint8_t*)0x7fff001fef3d = t344;
    *(uint8_t*)0x7fff001fef3c = t345;
    *(uint8_t*)0x7fff001fef3b = t346;
    *(uint8_t*)0x7fff001fef3a = t347;
    *(uint8_t*)0x7fff001fef39 = t348;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t349;
    *(uint8_t*)0x7fff001fef46 = t350;
    *(uint8_t*)0x7fff001fef45 = t351;
    *(uint8_t*)0x7fff001fef44 = t352;
    *(uint8_t*)0x7fff001fef43 = t353;
    *(uint8_t*)0x7fff001fef42 = t354;
    *(uint8_t*)0x7fff001fef41 = t355;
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
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t363;
    *(uint8_t*)0x7fff001fef96 = t364;
    *(uint8_t*)0x7fff001fef95 = t365;
    *(uint8_t*)0x7fff001fef94 = t366;
    *(uint8_t*)0x7fff001fef93 = t367;
    *(uint8_t*)0x7fff001fef92 = t368;
    *(uint8_t*)0x7fff001fef91 = t369;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t370;
    *(uint8_t*)0x7fff001fef9e = t371;
    *(uint8_t*)0x7fff001fef9d = t372;
    *(uint8_t*)0x7fff001fef9c = t373;
    *(uint8_t*)0x7fff001fef9b = t374;
    *(uint8_t*)0x7fff001fef9a = t375;
    *(uint8_t*)0x7fff001fef99 = t376;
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
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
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

    // 0x140494e74: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425bf668: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425bf676: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1425bf68b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1409c0ab7: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409c0af9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x37c9f77e97f65fdf;

    // 0x1409c0afc: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1409c0b0d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x37c9f77e97f65fe0;

    // 0x1409c0b1e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x1409c0b4f: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t384;
    *(uint8_t*)0x7fff001fed0e = t385;
    *(uint8_t*)0x7fff001fed0d = t386;
    *(uint8_t*)0x7fff001fed0c = t387;
    *(uint8_t*)0x7fff001fed0b = t388;
    *(uint8_t*)0x7fff001fed0a = t389;
    *(uint8_t*)0x7fff001fed09 = t390;
    *(uint64_t*)0x7fff001fed08 = v2809;

    // 0x1409c0b65: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t391;
    *(uint8_t*)0x7fff001fee16 = t392;
    *(uint8_t*)0x7fff001fee15 = t393;
    *(uint8_t*)0x7fff001fee14 = t394;
    *(uint8_t*)0x7fff001fee13 = t395;
    *(uint8_t*)0x7fff001fee12 = t396;
    *(uint8_t*)0x7fff001fee11 = t397;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1409c0b71: and r10d, r9d
    *(bytes<0>*)<sym> = t398;

    // 0x1409c0b8f: cmp rdi, r11
    *(bytes<0>*)<sym> = t399;

    // 0x1409c0b92: adc r13d, ebx
    *(bytes<0>*)<sym> = t400;

    // 0x1409c0b98: cmp rdi, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x1409c0b9b: sbb r13d, r10d
    *(bytes<0>*)<sym> = t402;

    // 0x1409c0ba2: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xd1;
    *(uint8_t*)0x7fff001feda6 = 0x38;
    *(uint8_t*)0x7fff001feda5 = 0x4c;
    *(uint8_t*)0x7fff001feda4 = 0x1e;
    *(uint8_t*)0x7fff001feda3 = 0xef;
    *(uint8_t*)0x7fff001feda2 = 0xb2;
    *(uint8_t*)0x7fff001feda1 = 0xcc;
    *(uint64_t*)0x7fff001feda0 = v3070;

    // 0x1409c0bb0: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t403;
    *(uint8_t*)0x7fff001fed1e = t404;
    *(uint8_t*)0x7fff001fed1d = t405;
    *(uint8_t*)0x7fff001fed1c = t406;
    *(uint8_t*)0x7fff001fed1b = t407;
    *(uint8_t*)0x7fff001fed1a = t408;
    *(uint8_t*)0x7fff001fed19 = t409;
    *(uint64_t*)0x7fff001fed18 = v3090;

    // 0x1409c0bbc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t410;
    *(uint8_t*)0x7fff001fed56 = t411;
    *(uint8_t*)0x7fff001fed55 = t412;
    *(uint8_t*)0x7fff001fed54 = t413;
    *(uint8_t*)0x7fff001fed53 = t414;
    *(uint8_t*)0x7fff001fed52 = t415;
    *(uint8_t*)0x7fff001fed51 = t416;
    *(uint64_t*)0x7fff001fed50 = v3108;

    // 0x1409c0bc8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t417;
    *(uint8_t*)0x7fff001fed4e = t418;
    *(uint8_t*)0x7fff001fed4d = t419;
    *(uint8_t*)0x7fff001fed4c = t420;
    *(uint8_t*)0x7fff001fed4b = t421;
    *(uint8_t*)0x7fff001fed4a = t422;
    *(uint8_t*)0x7fff001fed49 = t423;
    *(uint64_t*)0x7fff001fed48 = v3121;

    // 0x1409c0bd4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t424;
    *(uint8_t*)0x7fff001fedf6 = t425;
    *(uint8_t*)0x7fff001fedf5 = t426;
    *(uint8_t*)0x7fff001fedf4 = t427;
    *(uint8_t*)0x7fff001fedf3 = t428;
    *(uint8_t*)0x7fff001fedf2 = t429;
    *(uint8_t*)0x7fff001fedf1 = t430;
    *(uint64_t*)0x7fff001fedf0 = v3134;

    // 0x1409c0be8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3149;

    // 0x1409c0bf4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3162;

    // 0x1409c0c03: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t431;
    *(uint8_t*)0x7fff001fedae = t432;
    *(uint8_t*)0x7fff001fedad = t433;
    *(uint8_t*)0x7fff001fedac = t434;
    *(uint8_t*)0x7fff001fedab = t435;
    *(uint8_t*)0x7fff001fedaa = t436;
    *(uint8_t*)0x7fff001feda9 = t437;
    *(uint64_t*)0x7fff001feda8 = v3175;

    // 0x1409c0c1a: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t438;
    *(uint8_t*)0x7fff001fed06 = t439;
    *(uint8_t*)0x7fff001fed05 = t440;
    *(uint8_t*)0x7fff001fed04 = t441;
    *(uint8_t*)0x7fff001fed03 = t442;
    *(uint8_t*)0x7fff001fed02 = t443;
    *(uint8_t*)0x7fff001fed01 = t444;
    *(uint64_t*)0x7fff001fed00 = v3190;

    // 0x1409c0c33: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fecff = t403;
    *(uint8_t*)0x7fff001fecfe = t404;
    *(uint8_t*)0x7fff001fecfd = t405;
    *(uint8_t*)0x7fff001fecfc = t406;
    *(uint8_t*)0x7fff001fecfb = t407;
    *(uint8_t*)0x7fff001fecfa = t408;
    *(uint8_t*)0x7fff001fecf9 = t409;
    *(uint64_t*)0x7fff001fecf8 = v3090;

    // 0x1409c0c8e: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3307;

    // 0x1409c0ca2: mov qword ptr [rcx + rdi], rbx
    *(uint64_t*)0x7fff001fecf8 = v3307;

    // 0x1409c0ceb: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3412;

    // 0x1409c0d32: mov dword ptr [rdi + rax], ecx
    *(uint8_t*)0x7fff001fecfb = 0xb;
    *(uint8_t*)0x7fff001fecfa = 0x91;
    *(uint8_t*)0x7fff001fecf9 = 0xfb;
    *(uint32_t*)0x7fff001fecf8 = 0xb91fb6e;

    // 0x1409c0d42: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xea;
    *(uint8_t*)0x7fff001fed2e = 0xba;
    *(uint8_t*)0x7fff001fed2d = 0x42;
    *(uint8_t*)0x7fff001fed2c = 0x30;
    *(uint8_t*)0x7fff001fed2b = 0xd4;
    *(uint8_t*)0x7fff001fed2a = 0x1e;
    *(uint8_t*)0x7fff001fed29 = 0x55;
    *(uint64_t*)0x7fff001fed28 = v3509;

    // 0x1409c0d56: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc1;
    *(uint8_t*)0x7fff001fed3e = 0x1f;
    *(uint8_t*)0x7fff001fed3d = 0xa;
    *(uint8_t*)0x7fff001fed3c = 0xd7;
    *(uint8_t*)0x7fff001fed3b = 0x29;
    *(uint8_t*)0x7fff001fed3a = 0xea;
    *(uint8_t*)0x7fff001fed39 = 0xa3;
    *(uint64_t*)0x7fff001fed38 = v3529;

    // 0x1409c0d60: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t445;
    *(uint8_t*)0x7fff001fed36 = t446;
    *(uint8_t*)0x7fff001fed35 = t447;
    *(uint8_t*)0x7fff001fed34 = t448;
    *(uint8_t*)0x7fff001fed33 = t449;
    *(uint8_t*)0x7fff001fed32 = t450;
    *(uint8_t*)0x7fff001fed31 = t451;
    *(uint64_t*)0x7fff001fed30 = v3548;

    // 0x1409c0d80: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb04a14a71d2c312;

    // 0x1409c0d89: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t452;
    *(uint8_t*)0x7fff001fedb6 = t453;
    *(uint8_t*)0x7fff001fedb5 = t454;
    *(uint8_t*)0x7fff001fedb4 = t455;
    *(uint8_t*)0x7fff001fedb3 = t456;
    *(uint8_t*)0x7fff001fedb2 = t457;
    *(uint8_t*)0x7fff001fedb1 = t458;
    *(uint64_t*)0x7fff001fedb0 = v3188;

    // 0x1409c0da8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3593;

    // 0x1409c0dfc: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3750;

    // 0x1409c0e24: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3147;

    // 0x1409c0e2b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xc9;
    *(uint8_t*)0x7fff001fed5e = 0x8e;
    *(uint8_t*)0x7fff001fed5d = 0x19;
    *(uint8_t*)0x7fff001fed5c = 0x44;
    *(uint8_t*)0x7fff001fed5b = 0xf4;
    *(uint8_t*)0x7fff001fed5a = 0x96;
    *(uint8_t*)0x7fff001fed59 = 0xe2;
    *(uint64_t*)0x7fff001fed58 = v3819;

    // 0x1409c0e5f: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2853;

    // 0x1409c0e8d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3928;

    // 0x1409c0ea1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf45af498476a76a6;

    // 0x1409c0ea8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3968;

    // 0x1409c0ecc: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x24;
    *(uint8_t*)0x7fff001fed66 = 0x9d;
    *(uint8_t*)0x7fff001fed65 = 0x77;
    *(uint8_t*)0x7fff001fed64 = 0xad;
    *(uint8_t*)0x7fff001fed63 = 0x78;
    *(uint8_t*)0x7fff001fed62 = 0x9c;
    *(uint8_t*)0x7fff001fed61 = 0xaf;
    *(uint64_t*)0x7fff001fed60 = v4027;

    // 0x1409c0edd: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0xda;
    *(uint8_t*)0x7fff001fedbe = 0x4e;
    *(uint8_t*)0x7fff001fedbd = 0x6d;
    *(uint8_t*)0x7fff001fedbc = 0xce;
    *(uint8_t*)0x7fff001fedbb = 0x6d;
    *(uint8_t*)0x7fff001fedba = 0xfe;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v2811;

    // 0x1409c0f1e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4122;

    // 0x1409c0f29: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4137;

    // 0x1409c0f2d: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x1409c0f42: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4172;

    // 0x1409c0f67: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v4218;

    // 0x1409c0fa9: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c0fb2: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c0fd9: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c0feb: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c1033: cmp qword ptr [rbp - 0x38], rsi
    *(bytes<0>*)<sym> = v4172;

    // 0x1409c103b: cmp rdx, rsi
    *(bytes<0>*)<sym> = v4236;

    // 0x1409c105a: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c1068: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c109f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xfe;
    *(uint8_t*)0x7fff001fed6e = 0x35;
    *(uint8_t*)0x7fff001fed6d = 0x73;
    *(uint8_t*)0x7fff001fed6c = 0x3f;
    *(uint8_t*)0x7fff001fed6b = 0x51;
    *(uint8_t*)0x7fff001fed6a = 0xdf;
    *(uint8_t*)0x7fff001fed69 = 0x71;
    *(uint64_t*)0x7fff001fed68 = v4736;

    // 0x1409c10e0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xfe;
    *(uint8_t*)0x7fff001fed7e = 0x35;
    *(uint8_t*)0x7fff001fed7d = 0x73;
    *(uint8_t*)0x7fff001fed7c = 0x3f;
    *(uint8_t*)0x7fff001fed7b = 0x51;
    *(uint8_t*)0x7fff001fed7a = 0xdf;
    *(uint8_t*)0x7fff001fed79 = 0x71;
    *(uint64_t*)0x7fff001fed78 = v4824;

    // 0x1409c11c1: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t459;
    *(uint8_t*)0x7fff001fedd6 = t460;
    *(uint8_t*)0x7fff001fedd5 = t461;
    *(uint8_t*)0x7fff001fedd4 = t462;
    *(uint8_t*)0x7fff001fedd3 = t463;
    *(uint8_t*)0x7fff001fedd2 = t464;
    *(uint8_t*)0x7fff001fedd1 = t465;
    *(uint64_t*)0x7fff001fedd0 = v5083;

    // 0x1409c1214: cmp r9, rax
    *(bytes<0>*)<sym> = t466;

    // 0x1409c121f: and eax, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1409c1224: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t468;
    *(uint8_t*)0x7fff001fed76 = t469;
    *(uint8_t*)0x7fff001fed75 = t470;
    *(uint8_t*)0x7fff001fed74 = t471;
    *(uint8_t*)0x7fff001fed73 = t472;
    *(uint8_t*)0x7fff001fed72 = t473;
    *(uint8_t*)0x7fff001fed71 = t474;
    *(uint64_t*)0x7fff001fed70 = v5200;

    // 0x1409c12e1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5415;

    // 0x1409c12f9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xd7;
    *(uint8_t*)0x7fff001fed85 = 0xef;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x7d;
    *(uint8_t*)0x7fff001fed82 = 0xfc;
    *(uint8_t*)0x7fff001fed81 = 0x6f;
    *(uint64_t*)0x7fff001fed80 = v5447;

    // 0x1409c1344: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x65;
    *(uint8_t*)0x7fff001fed8e = 0x63;
    *(uint8_t*)0x7fff001fed8d = 0xea;
    *(uint8_t*)0x7fff001fed8c = 0xf0;
    *(uint8_t*)0x7fff001fed8b = 0x41;
    *(uint8_t*)0x7fff001fed8a = 0x9d;
    *(uint8_t*)0x7fff001fed89 = 0x41;
    *(uint64_t*)0x7fff001fed88 = v5541;

    // 0x1409c137d: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5605;

    // 0x1409c14a6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5961;

    // 0x1409c14b9: and ecx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x1409c14be: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t476;
    *(uint8_t*)0x7fff001fee06 = t477;
    *(uint8_t*)0x7fff001fee05 = t478;
    *(uint8_t*)0x7fff001fee04 = t479;
    *(uint8_t*)0x7fff001fee03 = t480;
    *(uint8_t*)0x7fff001fee02 = t481;
    *(uint8_t*)0x7fff001fee01 = t482;
    *(uint64_t*)0x7fff001fee00 = v5990;

    // 0x1409c14f1: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t483;
    *(uint8_t*)0x7fff001fed96 = t484;
    *(uint8_t*)0x7fff001fed95 = t485;
    *(uint8_t*)0x7fff001fed94 = t486;
    *(uint8_t*)0x7fff001fed93 = t487;
    *(uint8_t*)0x7fff001fed92 = t488;
    *(uint8_t*)0x7fff001fed91 = t489;
    *(uint64_t*)0x7fff001fed90 = v6061;

    // 0x1409c161a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6403;

    // 0x1409c1673: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t490;
    *(uint8_t*)0x7fff001fed9e = t491;
    *(uint8_t*)0x7fff001fed9d = t492;
    *(uint8_t*)0x7fff001fed9c = t493;
    *(uint8_t*)0x7fff001fed9b = t494;
    *(uint8_t*)0x7fff001fed9a = t495;
    *(uint8_t*)0x7fff001fed99 = t496;
    *(uint64_t*)0x7fff001fed98 = v6495;

    // 0x1409c16b4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t497;
    *(uint8_t*)0x7fff001fedde = t498;
    *(uint8_t*)0x7fff001feddd = t499;
    *(uint8_t*)0x7fff001feddc = t500;
    *(uint8_t*)0x7fff001feddb = t501;
    *(uint8_t*)0x7fff001fedda = t502;
    *(uint8_t*)0x7fff001fedd9 = t503;
    *(uint64_t*)0x7fff001fedd8 = v6587;

    // 0x1409c16fd: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6677;

    // 0x1409c172d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6437;

    // 0x1409c1795: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t504;
    *(uint8_t*)0x7fff001fedf6 = t505;
    *(uint8_t*)0x7fff001fedf5 = t506;
    *(uint8_t*)0x7fff001fedf4 = t507;
    *(uint8_t*)0x7fff001fedf3 = t508;
    *(uint8_t*)0x7fff001fedf2 = t509;
    *(uint8_t*)0x7fff001fedf1 = t510;
    *(uint64_t*)0x7fff001fedf0 = v6889;

    // 0x1409c17c8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t511;
    *(uint8_t*)0x7fff001fede6 = t512;
    *(uint8_t*)0x7fff001fede5 = t513;
    *(uint8_t*)0x7fff001fede4 = t514;
    *(uint8_t*)0x7fff001fede3 = t515;
    *(uint8_t*)0x7fff001fede2 = t516;
    *(uint8_t*)0x7fff001fede1 = t517;
    *(uint64_t*)0x7fff001fede0 = v6971;

    // 0x1409c17d5: or eax, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x1409c17d7: lea r10d, [rdi + rcx]
    *(bytes<0>*)<sym> = t519;

    // 0x1409c17e1: sub r10d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1409c17ef: and ecx, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x1409c17f2: and r10d, r9d
    *(bytes<0>*)<sym> = t522;

    // 0x1409c180c: lea ebx, [rax + r13]
    *(bytes<0>*)<sym> = t523;

    // 0x1409c1810: or r13d, eax
    *(bytes<0>*)<sym> = t523;

    // 0x1409c1816: cmp edx, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x1409c181f: cmp r10d, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x1409c1826: add ebx, r14d
    *(bytes<0>*)<sym> = t526;

    // 0x1409c182b: and ecx, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x1409c182e: sub ebx, r13d
    *(bytes<0>*)<sym> = t528;

    // 0x1409c1831: sub ebx, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x1409c1834: and r9d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x1409c184d: cmp esi, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x1409c1853: add eax, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x1409c1856: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t533;

    // 0x1409c1864: cmp r9d, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x1409c1897: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v7265;

    // 0x1409c189b: add r13d, r12d
    *(bytes<0>*)<sym> = t535;

    // 0x1409c189e: neg r13d
    *(bytes<0>*)<sym> = t536;

    // 0x1409c18a1: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t537;

    // 0x1409c18ca: movzx eax, dil
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x1409c1a07: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t540;
    *(uint8_t*)0x7fff001fee46 = t541;
    *(uint8_t*)0x7fff001fee45 = t542;
    *(uint8_t*)0x7fff001fee44 = t543;
    *(uint8_t*)0x7fff001fee43 = t544;
    *(uint8_t*)0x7fff001fee42 = t545;
    *(uint8_t*)0x7fff001fee41 = t546;
    *(uint64_t*)0x7fff001fee40 = v7697;

    // 0x1409c1a0b: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
    *(uint64_t*)0x7fff001fee48 = v6780;

    // 0x1409c1a14: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v7721;

    // 0x1409c1a19: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t561;
    *(uint8_t*)0x7fff001fef2e = t562;
    *(uint8_t*)0x7fff001fef2d = t563;
    *(uint8_t*)0x7fff001fef2c = t564;
    *(uint8_t*)0x7fff001fef2b = t565;
    *(uint8_t*)0x7fff001fef2a = t566;
    *(uint8_t*)0x7fff001fef29 = t567;
    *(uint64_t*)0x7fff001fef28 = v7500;

    // 0x1409c1a21: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t568;
    *(uint8_t*)0x7fff001fef36 = t569;
    *(uint8_t*)0x7fff001fef35 = t570;
    *(uint8_t*)0x7fff001fef34 = t571;
    *(uint8_t*)0x7fff001fef33 = t572;
    *(uint8_t*)0x7fff001fef32 = t573;
    *(uint8_t*)0x7fff001fef31 = t574;
    *(uint64_t*)0x7fff001fef30 = v7572;

    // 0x1409c1a29: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t575;
    *(uint8_t*)0x7fff001fef46 = t576;
    *(uint8_t*)0x7fff001fef45 = t577;
    *(uint8_t*)0x7fff001fef44 = t578;
    *(uint8_t*)0x7fff001fef43 = t579;
    *(uint8_t*)0x7fff001fef42 = t580;
    *(uint8_t*)0x7fff001fef41 = t581;
    *(uint64_t*)0x7fff001fef40 = v7645;

    // 0x1409c1a31: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7665;

    // 0x1409c1a58: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t582;
    *(uint8_t*)0x7fff001fef96 = t583;
    *(uint8_t*)0x7fff001fef95 = t584;
    *(uint8_t*)0x7fff001fef94 = t585;
    *(uint8_t*)0x7fff001fef93 = t586;
    *(uint8_t*)0x7fff001fef92 = t587;
    *(uint8_t*)0x7fff001fef91 = t588;
    *(uint64_t*)0x7fff001fef90 = v7817;

    // 0x1409c1a9f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v7908;

    // 0x1409c1b17: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t596;
    *(uint8_t*)0x7fff001fefde = t597;
    *(uint8_t*)0x7fff001fefdd = t598;
    *(uint8_t*)0x7fff001fefdc = t599;
    *(uint8_t*)0x7fff001fefdb = t600;
    *(uint8_t*)0x7fff001fefda = t601;
    *(uint8_t*)0x7fff001fefd9 = t602;
    *(uint64_t*)0x7fff001fefd8 = v8017;

    // 0x1409c1b6b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t603;
    *(uint8_t*)0x7fff001fefe6 = t604;
    *(uint8_t*)0x7fff001fefe5 = t605;
    *(uint8_t*)0x7fff001fefe4 = t606;
    *(uint8_t*)0x7fff001fefe3 = t607;
    *(uint8_t*)0x7fff001fefe2 = t608;
    *(uint8_t*)0x7fff001fefe1 = t609;
    *(uint64_t*)0x7fff001fefe0 = v8102;

    // 0x1409c1b7d: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xcd;
    *(uint8_t*)0x7fff001fefee = 0xb9;
    *(uint8_t*)0x7fff001fefed = 0x59;
    *(uint8_t*)0x7fff001fefec = 0x78;
    *(uint8_t*)0x7fff001fefeb = 0x21;
    *(uint8_t*)0x7fff001fefea = 0x8c;
    *(uint8_t*)0x7fff001fefe9 = 0x49;
    *(uint64_t*)0x7fff001fefe8 = v8121;

    // 0x1409c1b89: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t610;
    *(uint8_t*)0x7fff001feff6 = t611;
    *(uint8_t*)0x7fff001feff5 = t612;
    *(uint8_t*)0x7fff001feff4 = t613;
    *(uint8_t*)0x7fff001feff3 = t614;
    *(uint8_t*)0x7fff001feff2 = t615;
    *(uint8_t*)0x7fff001feff1 = t616;
    *(uint64_t*)0x7fff001feff0 = v8134;

    // 0x1403f3c96: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x1403f3c9b;

    // 0x1403f3ca3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x1403f3ca7;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t617;
    *(uint8_t*)0xfe35733f51df717f = t617;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t618;
    *(uint8_t*)0xfe35733f51df717f = t618;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t619;
    *(uint8_t*)0xfe35733f51df717f = t619;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t620;
    *(uint8_t*)0xfe35733f51df717f = t620;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t621;
    *(uint8_t*)0xfe35733f51df717f = t621;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t622;
    *(uint8_t*)0xfe35733f51df717f = t622;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t623;
    *(uint8_t*)0xfe35733f51df717f = t623;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t624;
    *(uint8_t*)0xfe35733f51df717f = t624;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t625;
    *(uint8_t*)0xfe35733f51df717f = t625;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t626;
    *(uint8_t*)0xfe35733f51df717f = t626;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t627;
    *(uint8_t*)0xfe35733f51df717f = t627;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t628;
    *(uint8_t*)0xfe35733f51df717f = t628;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t629;
    *(uint8_t*)0xfe35733f51df717f = t629;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t630;
    *(uint8_t*)0xfe35733f51df717f = t630;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t631;
    *(uint8_t*)0xfe35733f51df717f = t631;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t632;
    *(uint8_t*)0xfe35733f51df717f = t632;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t633;
    *(uint8_t*)0xfe35733f51df717f = t633;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t634;
    *(uint8_t*)0xfe35733f51df717f = t634;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t635;
    *(uint8_t*)0xfe35733f51df717f = t635;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t636;
    *(uint8_t*)0xfe35733f51df717f = t636;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t637;
    *(uint8_t*)0xfe35733f51df717f = t637;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t638;
    *(uint8_t*)0xfe35733f51df717f = t638;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t639;
    *(uint8_t*)0xfe35733f51df717f = t639;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t640;
    *(uint8_t*)0xfe35733f51df717f = t640;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t641;
    *(uint8_t*)0xfe35733f51df717f = t641;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t642;
    *(uint8_t*)0xfe35733f51df717f = t642;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t643;
    *(uint8_t*)0xfe35733f51df717f = t643;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t644;
    *(uint8_t*)0xfe35733f51df717f = t644;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t645;
    *(uint8_t*)0xfe35733f51df717f = t645;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t646;
    *(uint8_t*)0xfe35733f51df717f = t646;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t647;
    *(uint8_t*)0xfe35733f51df717f = t647;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t648;
    *(uint8_t*)0xfe35733f51df717f = t648;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t649;
    *(uint8_t*)0xfe35733f51df717f = t649;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t650;
    *(uint8_t*)0xfe35733f51df717f = t650;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t651;
    *(uint8_t*)0xfe35733f51df717f = t651;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t652;
    *(uint8_t*)0xfe35733f51df717f = t652;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t653;
    *(uint8_t*)0xfe35733f51df717f = t653;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t654;
    *(uint8_t*)0xfe35733f51df717f = t654;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t655;
    *(uint8_t*)0xfe35733f51df717f = t655;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t656;
    *(uint8_t*)0xfe35733f51df717f = t656;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t657;
    *(uint8_t*)0xfe35733f51df717f = t657;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t658;
    *(uint8_t*)0xfe35733f51df717f = t658;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t659;
    *(uint8_t*)0xfe35733f51df717f = t659;
```
