# Devirtualized pseudocode — chain driver_14042a960

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042a960` |
| seed | `0x4a6688d44715d236` |
| insns_emulated | `4000` |
| expected_insns | `1499` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4749e42421f6c60` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1364 |
| raw mem_writes | 6436 |
| stmts after lifting | 7800 |
| constant-only writes before fold | 6581 |
| constant-only writes after fold  | 6581 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 5881 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x4749e42421f5952
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4749e42421f6c62
```

## CSE common sub-expressions

```
    t1 = (v3061 ^ v3059)
    t2 = (v3063 * v3059)
    t3 = (v3074 >> 0x3c)
    t4 = (v3083 >> 0x20)
    t5 = (v3085 >> (zext<64>(extract<7:0>(v3076)) & 0x3f))
    t6 = (v3092 ^ v3070)
    t7 = (v3110 ^ v3108)
    t8 = (v3112 * v3108)
    t9 = (v3123 >> 0x3c)
   t10 = (v3132 >> 0x20)
   t11 = (v3134 >> (zext<64>(extract<7:0>(v3125)) & 0x3f))
   t12 = (v3106 * v3059)
   t13 = (v3141 ^ v3119)
   t14 = (v3152 * v3108)
   t15 = (v3159 ^ v3148)
   t16 = (v3170 ^ v3163)
   t17 = concat(0x0, ((v3184 == 0) ? 0x1 : 0x0))
   t18 = (v3212 ^ v3199)
   t19 = (v3214 * v3199)
   t20 = (v3225 >> 0x3c)
   t21 = (v3234 >> 0x20)
   t22 = (v3236 >> (zext<64>(extract<7:0>(v3227)) & 0x3f))
   t23 = (v3243 ^ v3221)
   t24 = (v3250 * v3199)
   t25 = (v3257 ^ v3148)
   t26 = (v3279 ^ v3261)
   t27 = concat(0x0, ((v3293 == 0) ? 0x1 : 0x0))
   t28 = (v3310 ^ v3308)
   t29 = (v3312 * v3308)
   t30 = (v3323 >> 0x3c)
   t31 = (v3332 >> 0x20)
   t32 = (v3334 >> (zext<64>(extract<7:0>(v3325)) & 0x3f))
   t33 = (v3341 ^ v3319)
   t34 = (v3348 * v3308)
   t35 = (v3355 ^ v3148)
   t36 = (v3366 ^ v3359)
   t37 = concat(0x0, ((v3380 == 0) ? 0x1 : 0x0))
   t38 = (v3306 | v3393)
   t39 = (v3197 | v3748)
   t40 = (v3755 | v3057)
   t41 = (v3820 * v3802)
   t42 = (v3826 + v3822)
   t43 = (v3828 * 0x600000000400)
   t44 = (v3866 * v3864)
   t45 = (v3924 * v3864)
   t46 = (v3926 + v2867)
   t47 = (v3930 - v3857)
   t48 = (v3946 + v3938)
   t49 = (v4745 ^ v4741)
   t50 = (v4747 * v4741)
   t51 = (v4758 >> 0x3c)
   t52 = (v4767 >> 0x20)
   t53 = (v4769 >> (zext<64>(extract<7:0>(v4760)) & 0x3f))
   t54 = (v4776 ^ v4754)
   t55 = (v4792 ^ v4790)
   t56 = (v4794 * v4790)
   t57 = (v4805 >> 0x3c)
   t58 = (v4814 >> 0x20)
   t59 = (v4816 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
   t60 = (v4783 * v4741)
   t61 = (v4823 ^ v4801)
   t62 = (v4834 * v4790)
   t63 = (v4841 ^ v4830)
   t64 = (v4854 ^ v4845)
   t65 = concat(0x0, ((v4868 == 0) ? 0x1 : 0x0))
   t66 = (v4885 ^ v4883)
   t67 = (v4887 * v4883)
   t68 = (v4898 >> 0x3c)
   t69 = (v4907 >> 0x20)
   t70 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t71 = (v4916 ^ v4894)
   t72 = (v4923 * v4883)
   t73 = (v4930 ^ v4852)
   t74 = (v4952 ^ v4934)
   t75 = concat(0x0, ((v4966 == 0) ? 0x1 : 0x0))
   t76 = (v4961 | v4863)
   t77 = concat(0x0, ((v4993 == 1) ? 0x1 : 0x0))
   t78 = (v5111 ^ v5107)
   t79 = (v5113 * v5107)
   t80 = (v5124 >> 0x3c)
   t81 = (v5133 >> 0x20)
   t82 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
   t83 = (v5149 + v4743)
   t84 = (v5142 ^ v5120)
   t85 = (v5165 * v5107)
   t86 = (v5172 ^ v4852)
   t87 = concat(0x0, ((v5198 == 0) ? 0x1 : 0x0))
   t88 = concat(0x0, ((v5198 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5217)
   t90 = (v4681 * v5218)
   t91 = (v5244 - v5236)
   t92 = (v5281 ^ v5277)
   t93 = (v5283 * v5277)
   t94 = (v5294 >> 0x3c)
   t95 = (v5303 >> 0x20)
   t96 = (v5305 >> (zext<64>(extract<7:0>(v5296)) & 0x3f))
   t97 = (v5279 ^ v5319)
   t98 = (v5321 * v5319)
   t99 = (v5332 >> 0x3c)
  t100 = (v5341 >> 0x20)
  t101 = (v5343 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
  t102 = (v5312 ^ v5290)
  t103 = (v5357 * v5277)
  t104 = (v5350 ^ v5328)
  t105 = (v5368 * v5319)
  t106 = zext<?>(v5379)
  t107 = zext<?>(v5382)
  t108 = (v5375 ^ v5364)
  t109 = (v5397 ^ v5390)
  t110 = (v5406 + v5399)
  t111 = (v5236 + v5242)
  t112 = zext<?>(v5435)
  t113 = zext<?>(v5445)
  t114 = zext<?>(v5455)
  t115 = zext<?>(v5506)
  t116 = zext<?>(v5546)
  t117 = zext<?>(v5557)
  t118 = zext<?>(v5560)
  t119 = zext<?>(v5568)
  t120 = zext<?>(v5579)
  t121 = zext<?>(v5588)
  t122 = zext<?>(v5608)
  t123 = zext<?>(v5634)
  t124 = zext<?>(v5649)
  t125 = zext<?>(v5657)
  t126 = zext<?>(v5674)
  t127 = zext<?>(v5697)
  t128 = concat(0x0, (((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0))
  t129 = (v5408 >> 0x1a)
  t130 = zext<?>(v5895)
  t131 = zext<?>(v5908)
  t132 = concat(0x0, (((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5944)
  t134 = zext<?>(v5971)
  t135 = zext<?>(v5985)
  t136 = zext<?>(v5993)
  t137 = zext<?>(v6002)
  t138 = zext<?>(v6011)
  t139 = zext<?>(v6026)
  t140 = zext<?>(v6034)
  t141 = zext<?>(v6053)
  t142 = zext<?>(v6068)
  t143 = concat(extract<63:8>(v5650), ((v6082 == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, ((((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0) & ((v6082 == 1) ? 0x1 : 0x0)))
  t145 = concat(extract<63:8>(v6069), (((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0))
  t146 = concat(extract<63:8>(v6069), ((((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0) | ((((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0) & ((v6082 == 1) ? 0x1 : 0x0))))
  t147 = concat(extract<63:8>(v5650), 0x0)
  t148 = concat(0x0, extract<7:0>(v6053))
  t149 = zext<?>(v6159)
  t150 = zext<?>(v6167)
  t151 = zext<?>(v6181)
  t152 = concat(extract<63:8>(v6160), (extract<7:0>(v6159) | extract<7:0>(v6181)))
  t153 = concat(extract<63:8>(v6160), 0x0)
  t154 = concat(extract<63:8>(v6182), (((~(v6213) & ~(v6217)) == 1) ? 0x1 : 0x0))
  t155 = concat(extract<63:8>(v5994), ((v6226 == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, ((((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0) & ((v6226 == 1) ? 0x1 : 0x0)))
  t157 = concat(0x0, (((((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0) & ((v6226 == 1) ? 0x1 : 0x0)) | (((~(v6213) & ~(v6217)) == 1) ? 0x1 : 0x0)))
  t158 = concat(0x0, (extract<7:0>(v6053) + ((((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0) | ((((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0) & ((v6082 == 1) ? 0x1 : 0x0)))))
  t159 = concat(0x0, ((extract<7:0>(v6053) + ((((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0) | ((((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0) & ((v6082 == 1) ? 0x1 : 0x0)))) - (((((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0) & ((v6226 == 1) ? 0x1 : 0x0)) | (((~(v6213) & ~(v6217)) == 1) ? 0x1 : 0x0))))
  t160 = zext<?>(v6285)
  t161 = zext<?>(v6288)
  t162 = zext<?>(v6298)
  t163 = zext<?>(v6306)
  t164 = (v6342 * v5218)
  t165 = (v6385 + v6359)
  t166 = (v8169 ^ v8167)
  t167 = (v8171 * v8167)
  t168 = (v8182 >> 0x3c)
  t169 = (v8191 >> 0x20)
  t170 = (v8193 >> (zext<64>(extract<7:0>(v8184)) & 0x3f))
  t171 = (v8200 ^ v8178)
  t172 = (v8238 * v8167)
  t173 = (v8245 ^ v4852)
  t174 = (v8314 + v8306)
  t175 = (v8356 | v3179)
  t176 = (v8358 | v3375)
  t177 = concat(0x0, ((v8410 == 1) ? 0x1 : 0x0))
  t178 = (v8427 ^ v8425)
  t179 = (v8429 * v8425)
  t180 = (v8440 >> 0x3c)
  t181 = (v8449 >> 0x20)
  t182 = (v8451 >> (zext<64>(extract<7:0>(v8442)) & 0x3f))
  t183 = (v8458 ^ v8436)
  t184 = (v8465 * v8425)
  t185 = (v8472 ^ v3148)
  t186 = (v8512 + v8504)
  t187 = (v8725 * v8727)
  t188 = zext<?>(v8904)
  t189 = zext<?>(v8909)
  t190 = zext<?>(v8917)
  t191 = zext<?>(v8920)
  t192 = zext<?>(v8928)
  t193 = zext<?>(v8937)
  t194 = zext<?>(v8940)
  t195 = zext<?>(v8948)
  t196 = zext<?>(v8957)
  t197 = zext<?>(v8960)
  t198 = zext<?>(v8969)
  t199 = (v8977 >> 0x1a)
  t200 = zext<?>(v8986)
  t201 = zext<?>(v8989)
  t202 = (v8999 >> 0x19)
  t203 = zext<?>(v9008)
  t204 = concat(0x0, (((~(v9025) & ~(v9029)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v9058)
  t206 = zext<?>(v9069)
  t207 = zext<?>(v9078)
  t208 = (v9079 << 0x1a)
  t209 = (v8970 | v9089)
  t210 = zext<?>(v9103)
  t211 = zext<?>(v9111)
  t212 = (v9119 >> 0x34)
  t213 = (v8902 >> 0x33)
  t214 = zext<?>(v9135)
  t215 = zext<?>(v9143)
  t216 = zext<?>(v9152)
  t217 = concat(0x0, ((v9173 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v9177)
  t219 = concat(0x0, (((~(v9194) & ~(v9198)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v9202)
  t221 = zext<?>(v9210)
  t222 = concat(extract<63:16>(v9121), (extract<15:0>(v9121) + zext<?>(v9220)))
  t223 = zext<?>(v9260)
  t224 = (v9096 & v9269)
  t225 = zext<?>(v9278)
  t226 = (v9279 << 0x34)
  t227 = (v9271 | v9287)
  t228 = (v9312 | v4968)
  t229 = (v9385 * v9387)
  t230 = (v9387 - v9365)
  t231 = (v9393 + v9401)
  t232 = (v9359 | v4870)
  t233 = (v9422 | v9314)
  t234 = (v9429 * v9403)
  t235 = (v9389 - v9436)
  t236 = (v9451 - v9372)
  t237 = (v9459 + v9401)
  t238 = zext<?>(v9494)
  t239 = zext<?>(v9502)
  t240 = zext<?>(v9513)
  t241 = zext<?>(v9521)
  t242 = zext<?>(v9524)
  t243 = zext<?>(v9532)
  t244 = (v9533 + v9602)
  t245 = (v9673 + v8476)
  t246 = (v9793 - v9791)
  t247 = (v10014 * v9791)
  t248 = zext<?>(v10040)
  t249 = zext<?>(v10043)
  t250 = (v9681 >> 0x20)
  t251 = zext<?>(v10063)
  t252 = (v10111 | v9341)
  t253 = (v10118 | v9314)
  t254 = (v10132 - v10134)
  t255 = (v10136 * v10125)
  t256 = (v10144 + v10134)
  t257 = (v10182 * v3802)
  t258 = (v10188 + v10184)
  t259 = (v10190 * v5036)
  t260 = (v10217 - v10225)
  t261 = (v10225 + v9365)
  t262 = (v10253 + v10251)
  t263 = extract<63:56>(v2048)
  t264 = extract<55:48>(v2048)
  t265 = extract<47:40>(v2048)
  t266 = extract<39:32>(v2048)
  t267 = extract<31:24>(v2048)
  t268 = extract<23:16>(v2048)
  t269 = extract<15:8>(v2048)
  t270 = extract<63:56>(v2050)
  t271 = extract<55:48>(v2050)
  t272 = extract<47:40>(v2050)
  t273 = extract<39:32>(v2050)
  t274 = extract<31:24>(v2050)
  t275 = extract<23:16>(v2050)
  t276 = extract<15:8>(v2050)
  t277 = extract<63:56>(v2054)
  t278 = extract<55:48>(v2054)
  t279 = extract<47:40>(v2054)
  t280 = extract<39:32>(v2054)
  t281 = extract<31:24>(v2054)
  t282 = extract<23:16>(v2054)
  t283 = extract<15:8>(v2054)
  t284 = extract<63:56>(v2058)
  t285 = extract<55:48>(v2058)
  t286 = extract<47:40>(v2058)
  t287 = extract<39:32>(v2058)
  t288 = extract<31:24>(v2058)
  t289 = extract<23:16>(v2058)
  t290 = extract<15:8>(v2058)
  t291 = extract<63:56>(v2056)
  t292 = extract<55:48>(v2056)
  t293 = extract<47:40>(v2056)
  t294 = extract<39:32>(v2056)
  t295 = extract<31:24>(v2056)
  t296 = extract<23:16>(v2056)
  t297 = extract<15:8>(v2056)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2053)
  t306 = extract<55:48>(v2053)
  t307 = extract<47:40>(v2053)
  t308 = extract<39:32>(v2053)
  t309 = extract<31:24>(v2053)
  t310 = extract<23:16>(v2053)
  t311 = extract<15:8>(v2053)
  t312 = extract<63:56>(v2055)
  t313 = extract<55:48>(v2055)
  t314 = extract<47:40>(v2055)
  t315 = extract<39:32>(v2055)
  t316 = extract<31:24>(v2055)
  t317 = extract<23:16>(v2055)
  t318 = extract<15:8>(v2055)
  t319 = extract<63:56>(v2057)
  t320 = extract<55:48>(v2057)
  t321 = extract<47:40>(v2057)
  t322 = extract<39:32>(v2057)
  t323 = extract<31:24>(v2057)
  t324 = extract<23:16>(v2057)
  t325 = extract<15:8>(v2057)
  t326 = extract<63:56>(v2403)
  t327 = extract<55:48>(v2403)
  t328 = extract<47:40>(v2403)
  t329 = extract<39:32>(v2403)
  t330 = extract<31:24>(v2403)
  t331 = extract<23:16>(v2403)
  t332 = extract<15:8>(v2403)
  t333 = extract<63:56>(v2059)
  t334 = extract<55:48>(v2059)
  t335 = extract<47:40>(v2059)
  t336 = extract<39:32>(v2059)
  t337 = extract<31:24>(v2059)
  t338 = extract<23:16>(v2059)
  t339 = extract<15:8>(v2059)
  t340 = extract<63:56>(v2049)
  t341 = extract<55:48>(v2049)
  t342 = extract<47:40>(v2049)
  t343 = extract<39:32>(v2049)
  t344 = extract<31:24>(v2049)
  t345 = extract<23:16>(v2049)
  t346 = extract<15:8>(v2049)
  t347 = extract<63:56>(v3179)
  t348 = extract<55:48>(v3179)
  t349 = extract<47:40>(v3179)
  t350 = extract<39:32>(v3179)
  t351 = extract<31:24>(v3179)
  t352 = extract<23:16>(v3179)
  t353 = extract<15:8>(v3179)
  t354 = extract<63:56>(v2940)
  t355 = extract<55:48>(v2940)
  t356 = extract<47:40>(v2940)
  t357 = extract<39:32>(v2940)
  t358 = extract<31:24>(v2940)
  t359 = extract<23:16>(v2940)
  t360 = extract<15:8>(v2940)
  t361 = extract<63:56>(v3148)
  t362 = extract<55:48>(v3148)
  t363 = extract<47:40>(v3148)
  t364 = extract<39:32>(v3148)
  t365 = extract<31:24>(v3148)
  t366 = extract<23:16>(v3148)
  t367 = extract<15:8>(v3148)
  t368 = extract<63:56>(v3288)
  t369 = extract<55:48>(v3288)
  t370 = extract<47:40>(v3288)
  t371 = extract<39:32>(v3288)
  t372 = extract<31:24>(v3288)
  t373 = extract<23:16>(v3288)
  t374 = extract<15:8>(v3288)
  t375 = extract<63:56>(v3375)
  t376 = extract<55:48>(v3375)
  t377 = extract<47:40>(v3375)
  t378 = extract<39:32>(v3375)
  t379 = extract<31:24>(v3375)
  t380 = extract<23:16>(v3375)
  t381 = extract<15:8>(v3375)
  t382 = extract<63:56>(v3802)
  t383 = extract<55:48>(v3802)
  t384 = extract<47:40>(v3802)
  t385 = extract<39:32>(v3802)
  t386 = extract<31:24>(v3802)
  t387 = extract<23:16>(v3802)
  t388 = extract<15:8>(v3802)
  t389 = extract<63:56>(v3838)
  t390 = extract<55:48>(v3838)
  t391 = extract<47:40>(v3838)
  t392 = extract<39:32>(v3838)
  t393 = extract<31:24>(v3838)
  t394 = extract<23:16>(v3838)
  t395 = extract<15:8>(v3838)
  t396 = extract<63:56>(v3868)
  t397 = extract<55:48>(v3868)
  t398 = extract<47:40>(v3868)
  t399 = extract<39:32>(v3868)
  t400 = extract<31:24>(v3868)
  t401 = extract<23:16>(v3868)
  t402 = extract<15:8>(v3868)
  t403 = extract<63:56>(v3864)
  t404 = extract<55:48>(v3864)
  t405 = extract<47:40>(v3864)
  t406 = extract<39:32>(v3864)
  t407 = extract<31:24>(v3864)
  t408 = extract<23:16>(v3864)
  t409 = extract<15:8>(v3864)
  t410 = extract<63:56>(v4108)
  t411 = extract<55:48>(v4108)
  t412 = extract<47:40>(v4108)
  t413 = extract<39:32>(v4108)
  t414 = extract<31:24>(v4108)
  t415 = extract<23:16>(v4108)
  t416 = extract<15:8>(v4108)
  t417 = extract<63:56>(v4852)
  t418 = extract<55:48>(v4852)
  t419 = extract<47:40>(v4852)
  t420 = extract<39:32>(v4852)
  t421 = extract<31:24>(v4852)
  t422 = extract<23:16>(v4852)
  t423 = extract<15:8>(v4852)
  t424 = extract<63:56>(v5010)
  t425 = extract<55:48>(v5010)
  t426 = extract<47:40>(v5010)
  t427 = extract<39:32>(v5010)
  t428 = extract<31:24>(v5010)
  t429 = extract<23:16>(v5010)
  t430 = extract<15:8>(v5010)
  t431 = extract<63:56>(v5023)
  t432 = extract<55:48>(v5023)
  t433 = extract<47:40>(v5023)
  t434 = extract<39:32>(v5023)
  t435 = extract<31:24>(v5023)
  t436 = extract<23:16>(v5023)
  t437 = extract<15:8>(v5023)
  t438 = extract<63:56>(v5036)
  t439 = extract<55:48>(v5036)
  t440 = extract<47:40>(v5036)
  t441 = extract<39:32>(v5036)
  t442 = extract<31:24>(v5036)
  t443 = extract<23:16>(v5036)
  t444 = extract<15:8>(v5036)
  t445 = extract<63:56>(v5062)
  t446 = extract<55:48>(v5062)
  t447 = extract<47:40>(v5062)
  t448 = extract<39:32>(v5062)
  t449 = extract<31:24>(v5062)
  t450 = extract<23:16>(v5062)
  t451 = extract<15:8>(v5062)
  t452 = extract<63:56>(v5075)
  t453 = extract<55:48>(v5075)
  t454 = extract<47:40>(v5075)
  t455 = extract<39:32>(v5075)
  t456 = extract<31:24>(v5075)
  t457 = extract<23:16>(v5075)
  t458 = extract<15:8>(v5075)
  t459 = (v5176 - v5183)
  t460 = (extract<31:0>(v5215) & extract<31:0>(v5105))
  t461 = extract<63:56>(v5218)
  t462 = extract<55:48>(v5218)
  t463 = extract<47:40>(v5218)
  t464 = extract<39:32>(v5218)
  t465 = extract<31:24>(v5217)
  t466 = extract<23:16>(v5217)
  t467 = extract<15:8>(v5217)
  t468 = extract<63:56>(v5260)
  t469 = extract<55:48>(v5260)
  t470 = extract<47:40>(v5260)
  t471 = extract<39:32>(v5260)
  t472 = extract<31:24>(v5260)
  t473 = extract<23:16>(v5260)
  t474 = extract<15:8>(v5260)
  t475 = extract<31:0>(v5375)
  t476 = (v5379 ^ extract<31:0>(v5364))
  t477 = extract<63:56>(v5416)
  t478 = extract<55:48>(v5416)
  t479 = extract<47:40>(v5416)
  t480 = extract<39:32>(v5416)
  t481 = extract<31:24>(v5416)
  t482 = extract<23:16>(v5416)
  t483 = extract<15:8>(v5416)
  t484 = (v5382 ^ 0xa8572c38)
  t485 = (0x3ffe000 & extract<31:0>(v5408))
  t486 = (0x1fff & extract<31:0>(v5408))
  t487 = extract<31:24>(v5455)
  t488 = extract<23:16>(v5455)
  t489 = extract<15:8>(v5455)
  t490 = extract<7:0>(v5455)
  t491 = (v5445 >> 0xd)
  t492 = extract<31:24>(v5506)
  t493 = extract<23:16>(v5506)
  t494 = extract<15:8>(v5506)
  t495 = extract<7:0>(v5506)
  t496 = (v5435 + 0xe5028c1d)
  t497 = extract<31:0>((v5547 + v5542))
  t498 = (v5546 & 0x91)
  t499 = (v5560 + v5560)
  t500 = (v5557 - v5568)
  t501 = extract<31:24>(v5588)
  t502 = extract<23:16>(v5588)
  t503 = extract<15:8>(v5588)
  t504 = (v5588 & 0x7fff)
  t505 = (v5546 & 0x7fff)
  t506 = extract<31:24>(v5634)
  t507 = extract<23:16>(v5634)
  t508 = extract<15:8>(v5634)
  t509 = (v5557 & 0x7fff)
  t510 = (v5579 & 0x7fff)
  t511 = (v5588 >> 0xf)
  t512 = extract<63:56>(v5675)
  t513 = extract<55:48>(v5675)
  t514 = extract<47:40>(v5675)
  t515 = extract<39:32>(v5675)
  t516 = extract<31:24>(v5674)
  t517 = extract<23:16>(v5674)
  t518 = extract<15:8>(v5674)
  t519 = (v5674 & 0x7fff)
  t520 = extract<31:24>(v5697)
  t521 = extract<23:16>(v5697)
  t522 = extract<15:8>(v5697)
  t523 = (extract<15:0>(v5634) - extract<15:0>(v5649))
  t524 = (v5674 + extract<31:0>(v5744))
  t525 = (v5895 & 0x7fff)
  t526 = (extract<15:0>(v5657) - extract<15:0>(v5649))
  t527 = (v5634 >> 0xe)
  t528 = extract<63:56>(v5952)
  t529 = extract<55:48>(v5952)
  t530 = extract<47:40>(v5952)
  t531 = extract<39:32>(v5952)
  t532 = extract<31:0>((v5945 + (v5952 * 0x2)))
  t533 = extract<31:0>(v5931)
  t534 = (v5895 - v5993)
  t535 = (0x7fff & v6002)
  t536 = extract<31:24>(v6011)
  t537 = extract<23:16>(v6011)
  t538 = extract<15:8>(v6011)
  t539 = (v6002 << 0xf)
  t540 = (v6026 | v5657)
  t541 = (v5588 >> 0x1e)
  t542 = extract<31:0>(v5744)
  t543 = (v6068 & 0x7fff)
  t544 = (extract<15:0>(v5985) - extract<15:0>(v5908))
  t545 = (v5985 >> 0xe)
  t546 = extract<31:0>(v6137)
  t547 = extract<63:56>(v6168)
  t548 = extract<55:48>(v6168)
  t549 = extract<47:40>(v6168)
  t550 = extract<39:32>(v6168)
  t551 = (v6167 + v6167)
  t552 = (extract<15:0>(v6011) - extract<15:0>(v5908))
  t553 = (v5993 & 0x7fff)
  t554 = ((extract<7:0>(v6053) + ((((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0) | ((((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0) & ((v6082 == 1) ? 0x1 : 0x0)))) - (((((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0) & ((v6226 == 1) ? 0x1 : 0x0)) | (((~(v6213) & ~(v6217)) == 1) ? 0x1 : 0x0)))
  t555 = zext<?>(v6284)
  t556 = (v6285 << 0x1e)
  t557 = (v6034 & 0x3fffffff)
  t558 = (v6298 | v6288)
  t559 = extract<31:24>(v6306)
  t560 = extract<23:16>(v6306)
  t561 = extract<15:8>(v6306)
  t562 = extract<7:0>(v6306)
  t563 = extract<63:56>(v8476)
  t564 = extract<55:48>(v8476)
  t565 = extract<47:40>(v8476)
  t566 = extract<39:32>(v8476)
  t567 = extract<31:24>(v8476)
  t568 = extract<23:16>(v8476)
  t569 = extract<15:8>(v8476)
  t570 = extract<31:0>(v8902)
  t571 = (v8904 & 0x3ffffff)
  t572 = (v8917 & 0xa30d61)
  t573 = (v8920 + v8920)
  t574 = extract<31:0>((0x2a30d61 + v8902))
  t575 = (v8937 & 0x3ffffff)
  t576 = -(v8928)
  t577 = extract<31:0>((v8902 + v8949))
  t578 = (v8957 + 0x2a30d61)
  t579 = (v8960 & 0x3ffffff)
  t580 = extract<31:0>(v8979)
  t581 = (v8986 & 0x3ffffff)
  t582 = (extract<31:0>(v9001) & 0x1704eb7)
  t583 = (v8969 - v8940)
  t584 = (v8940 - v8909)
  t585 = ((extract<31:0>(v8979) + 0xb8275b) + zext<?>(v9052))
  t586 = (v9058 - v9008)
  t587 = (v9069 - extract<31:0>(v9031))
  t588 = (v9078 & 0x3ffffff)
  t589 = (v9058 & 0x3ffffff)
  t590 = (extract<31:0>(v9128) & 0xcac)
  t591 = (v9008 + extract<31:0>(v9031))
  t592 = -(v9143)
  t593 = (v9152 & 0x3ffffff)
  t594 = (extract<31:0>(v9175) & extract<31:0>(v9031))
  t595 = (v9103 - v9111)
  t596 = (extract<31:0>(v9200) | v9177)
  t597 = (v9202 | v9135)
  t598 = (v9111 - v8989)
  t599 = (extract<31:0>(v9252) - v9210)
  t600 = (v9260 + 0x656)
  t601 = extract<63:56>(v9294)
  t602 = extract<55:48>(v9294)
  t603 = extract<47:40>(v9294)
  t604 = extract<39:32>(v9294)
  t605 = extract<31:24>(v9294)
  t606 = extract<23:16>(v9294)
  t607 = extract<15:8>(v9294)
  t608 = extract<63:56>(v9314)
  t609 = extract<55:48>(v9314)
  t610 = extract<47:40>(v9314)
  t611 = extract<39:32>(v9314)
  t612 = extract<31:24>(v9314)
  t613 = extract<23:16>(v9314)
  t614 = extract<15:8>(v9314)
  t615 = extract<63:56>(v9403)
  t616 = extract<55:48>(v9403)
  t617 = extract<47:40>(v9403)
  t618 = extract<39:32>(v9403)
  t619 = extract<31:24>(v9403)
  t620 = extract<23:16>(v9403)
  t621 = extract<15:8>(v9403)
  t622 = extract<63:56>(v9436)
  t623 = extract<55:48>(v9436)
  t624 = extract<47:40>(v9436)
  t625 = extract<39:32>(v9436)
  t626 = extract<31:24>(v9436)
  t627 = extract<23:16>(v9436)
  t628 = extract<15:8>(v9436)
  t629 = extract<63:56>(v9467)
  t630 = extract<55:48>(v9467)
  t631 = extract<47:40>(v9467)
  t632 = extract<39:32>(v9467)
  t633 = extract<31:24>(v9467)
  t634 = extract<23:16>(v9467)
  t635 = extract<15:8>(v9467)
  t636 = (v5674 << 0xf)
  t637 = (v9494 + v5634)
  t638 = (v9502 & 0x3fffffff)
  t639 = zext<?>(v6178)
  t640 = (v9521 << 0x1e)
  t641 = (v9513 | v9524)
  t642 = extract<31:0>(v9681)
  t643 = (v10040 - 0x22fa6538)
  t644 = (extract<31:0>(v10056) - 0x596407ea)
  t645 = extract<63:56>(v10148)
  t646 = extract<55:48>(v10148)
  t647 = extract<47:40>(v10148)
  t648 = extract<39:32>(v10148)
  t649 = extract<31:24>(v10148)
  t650 = extract<23:16>(v10148)
  t651 = extract<15:8>(v10148)
  t652 = extract<63:56>(v10169)
  t653 = extract<55:48>(v10169)
  t654 = extract<47:40>(v10169)
  t655 = extract<39:32>(v10169)
  t656 = extract<31:24>(v10169)
  t657 = extract<23:16>(v10169)
  t658 = extract<15:8>(v10169)
  t659 = extract<63:56>(v10198)
  t660 = extract<55:48>(v10198)
  t661 = extract<47:40>(v10198)
  t662 = extract<39:32>(v10198)
  t663 = extract<31:24>(v10198)
  t664 = extract<23:16>(v10198)
  t665 = extract<15:8>(v10198)
  t666 = extract<63:56>(v10269)
  t667 = extract<55:48>(v10269)
  t668 = extract<47:40>(v10269)
  t669 = extract<39:32>(v10269)
  t670 = extract<31:24>(v10269)
  t671 = extract<23:16>(v10269)
  t672 = extract<15:8>(v10269)
  t673 = extract<63:56>(v10461)
  t674 = extract<55:48>(v10461)
  t675 = extract<47:40>(v10461)
  t676 = extract<39:32>(v10461)
  t677 = extract<31:24>(v10461)
  t678 = extract<23:16>(v10461)
  t679 = extract<15:8>(v10461)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400dfee8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a50933: mov rbp, rsp
    rbp = v2770;

    // 0x141a5093d: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141a50945: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141a509c3: mov rdi, rsi
    rdi = v2936;

    // 0x141a509c6: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x141a509e2: sub rcx, rdx
    rcx = v2962;

    // 0x141a509f6: mov r15, rdi
    r15 = v2938;

    // 0x141a509fc: add r9, rdx
    r9 = v2994;

    // 0x141a509ff: add r9, rsi
    r9 = v3002;

    // 0x141a50a26: mov rdi, r10
    rdi = v2940;

    // 0x141a50a29: xor rdi, rsi
    rdi = t1;

    // 0x141a50a2c: imul rdi, rsi
    rdi = t2;

    // 0x141a50a30: mov rcx, rdi
    rcx = v3070;

    // 0x141a50a33: shr rcx, 0x3c
    rcx = t3;

    // 0x141a50a37: mov r8, rdi
    r8 = v3070;

    // 0x141a50a3a: shr r8, 0x20
    r8 = t4;

    // 0x141a50a3e: shr r8, cl
    r8 = t5;

    // 0x141a50a41: xor r8, rdi
    r8 = t6;

    // 0x141a50a44: mov rax, r8
    rax = v3099;

    // 0x141a50a51: mov r8, r10
    r8 = v2940;

    // 0x141a50a54: xor r8, rdi
    r8 = t7;

    // 0x141a50a57: imul r8, rdi
    r8 = t8;

    // 0x141a50a5b: mov rcx, r8
    rcx = v3119;

    // 0x141a50a5e: shr rcx, 0x3c
    rcx = t9;

    // 0x141a50a62: mov r9, r8
    r9 = v3119;

    // 0x141a50a65: shr r9, 0x20
    r9 = t10;

    // 0x141a50a69: shr r9, cl
    r9 = t11;

    // 0x141a50a6c: imul rax, rsi
    rax = t12;

    // 0x141a50a70: xor r9, r8
    r9 = t13;

    // 0x141a50a73: imul r9, rdi
    r9 = t14;

    // 0x141a50a77: xor r9, rax
    r9 = t15;

    // 0x141a50a87: xor rcx, r9
    rcx = t16;

    // 0x141a50a91: setne r13b
    r13 = t17;

    // 0x141a50aa3: mov rdi, r10
    rdi = v2940;

    // 0x141a50aa6: xor rdi, rsi
    rdi = t18;

    // 0x141a50aa9: imul rdi, rsi
    rdi = t19;

    // 0x141a50aad: mov rcx, rdi
    rcx = v3221;

    // 0x141a50ab0: shr rcx, 0x3c
    rcx = t20;

    // 0x141a50ab4: mov r8, rdi
    r8 = v3221;

    // 0x141a50ab7: shr r8, 0x20
    r8 = t21;

    // 0x141a50abb: shr r8, cl
    r8 = t22;

    // 0x141a50abe: xor r8, rdi
    r8 = t23;

    // 0x141a50ac1: imul r8, rsi
    r8 = t24;

    // 0x141a50ac5: xor r8, rax
    r8 = t25;

    // 0x141a50adb: xor rcx, r8
    rcx = t26;

    // 0x141a50ae5: setne sil
    rsi = t27;

    // 0x141a50af3: mov r8, r10
    r8 = v2940;

    // 0x141a50af6: xor r8, rdi
    r8 = t28;

    // 0x141a50af9: imul r8, rdi
    r8 = t29;

    // 0x141a50afd: mov rcx, r8
    rcx = v3319;

    // 0x141a50b00: shr rcx, 0x3c
    rcx = t30;

    // 0x141a50b04: mov r9, r8
    r9 = v3319;

    // 0x141a50b07: shr r9, 0x20
    r9 = t31;

    // 0x141a50b0b: shr r9, cl
    r9 = t32;

    // 0x141a50b0e: xor r9, r8
    r9 = t33;

    // 0x141a50b11: imul r9, rdi
    r9 = t34;

    // 0x141a50b15: xor r9, rax
    r9 = t35;

    // 0x141a50b24: xor rax, r9
    rax = t36;

    // 0x141a50b2e: setne dil
    rdi = t37;

    // 0x141a50b32: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141a50b44: mov r10, r12
    r10 = v3395;

    // 0x141a50b47: xor r10, r8
    r10 = v3397;

    // 0x141a50b4e: mov rcx, r10
    rcx = v3408;

    // 0x141a50b55: mov r9, r10
    r9 = v3408;

    // 0x141a50b70: mov r10, r12
    r10 = v3395;

    // 0x141a50b73: xor r10, r8
    r10 = v3448;

    // 0x141a50b7a: mov rcx, r10
    rcx = v3459;

    // 0x141a50b81: mov rax, r10
    rax = v3459;

    // 0x141a50bc0: mov r10, r12
    r10 = v3395;

    // 0x141a50bc3: xor r10, r9
    r10 = v3545;

    // 0x141a50bca: mov rcx, r10
    rcx = v3556;

    // 0x141a50bd1: mov r11, r10
    r11 = v3556;

    // 0x141a50c0a: mov r11, r12
    r11 = v3395;

    // 0x141a50c11: xor r11, r10
    r11 = v3633;

    // 0x141a50c18: mov rcx, r11
    rcx = v3655;

    // 0x141a50c1f: mov r14, r11
    r14 = v3655;

    // 0x141a50c58: or rsi, rdi
    rsi = t38;

    // 0x141a50c5b: or r13, rsi
    r13 = t39;

    // 0x141a50c5e: or r13, rdx
    r13 = t40;

    // 0x141a50c6b: mov rax, rcx
    rax = v3730;

    // 0x141a50c6e: or rax, rdx
    rax = v3769;

    // 0x141a50c78: or r13, rax
    r13 = v3762;

    // 0x141a50c8c: imul rcx, r13
    rcx = t41;

    // 0x141a50c9a: add rdx, rcx
    rdx = t42;

    // 0x141a50c9d: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x141a50ca4: imul rdx, qword ptr [rax + 0x48]
    rdx = t43;

    // 0x141a50cba: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2794;

    // 0x141a50cc1: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x141a50cd2: imul rax, rsi
    rax = t44;

    // 0x141a50d01: imul rdx, rsi
    rdx = t45;

    // 0x141a50d05: add rdx, qword ptr [rbp - 0x68]
    rdx = t46;

    // 0x141a50d09: sub rdx, rcx
    rdx = t47;

    // 0x141a50d16: add rsi, rdx
    rsi = t48;

    // 0x141a50d19: mov r11, rsi
    r11 = v3948;

    // 0x141a50d26: mov r13, qword ptr [rbp - 0x38]
    r13 = v2792;

    // 0x141a50d88: mov r9, qword ptr [rbp - 0x98]
    r9 = v2822;

    // 0x141a50d8f: or r9, rax
    r9 = v4088;

    // 0x141a50d96: imul r11, r9
    r11 = v3956;

    // 0x141a50f3b: mov r9, qword ptr [rbp - 0x60]
    r9 = v3868;

    // 0x141a50f3f: mov r8, r9
    r8 = v4743;

    // 0x141a50f42: xor r8, rsi
    r8 = t49;

    // 0x141a50f45: imul r8, rsi
    r8 = t50;

    // 0x141a50f49: mov rcx, r8
    rcx = v4754;

    // 0x141a50f4c: shr rcx, 0x3c
    rcx = t51;

    // 0x141a50f50: mov rax, r8
    rax = v4754;

    // 0x141a50f53: shr rax, 0x20
    rax = t52;

    // 0x141a50f57: shr rax, cl
    rax = t53;

    // 0x141a50f5a: xor rax, r8
    rax = t54;

    // 0x141a50f67: mov r10, r9
    r10 = v4743;

    // 0x141a50f6a: xor r10, r8
    r10 = t55;

    // 0x141a50f6d: imul r10, r8
    r10 = t56;

    // 0x141a50f71: mov rcx, r10
    rcx = v4801;

    // 0x141a50f74: shr rcx, 0x3c
    rcx = t57;

    // 0x141a50f78: mov rbx, r10
    rbx = v4801;

    // 0x141a50f7b: shr rbx, 0x20
    rbx = t58;

    // 0x141a50f7f: shr rbx, cl
    rbx = t59;

    // 0x141a50f82: imul rax, rsi
    rax = t60;

    // 0x141a50f86: xor rbx, r10
    rbx = t61;

    // 0x141a50f89: imul rbx, r8
    rbx = t62;

    // 0x141a50f8d: xor rbx, rax
    rbx = t63;

    // 0x141a50f90: mov r14, rax
    r14 = v4830;

    // 0x141a50f9f: xor r8, rbx
    r8 = t64;

    // 0x141a50fa2: setne al
    rax = t65;

    // 0x141a50fb6: mov r10, r9
    r10 = v4743;

    // 0x141a50fb9: xor r10, rsi
    r10 = t66;

    // 0x141a50fbc: imul r10, rsi
    r10 = t67;

    // 0x141a50fc0: mov rcx, r10
    rcx = v4894;

    // 0x141a50fc3: shr rcx, 0x3c
    rcx = t68;

    // 0x141a50fc7: mov rbx, r10
    rbx = v4894;

    // 0x141a50fca: shr rbx, 0x20
    rbx = t69;

    // 0x141a50fce: shr rbx, cl
    rbx = t70;

    // 0x141a50fd1: xor rbx, r10
    rbx = t71;

    // 0x141a50fd4: imul rbx, rsi
    rbx = t72;

    // 0x141a50fd8: xor rbx, r14
    rbx = t73;

    // 0x141a50fee: xor rcx, rbx
    rcx = t74;

    // 0x141a50ff1: setne al
    rax = t75;

    // 0x141a50ffd: or rcx, r8
    rcx = t76;

    // 0x141a51000: mov r13, qword ptr [rbp - 0x88]
    r13 = v2673;

    // 0x141a51007: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x141a51012: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x141a5101d: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x141a51028: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x141a51036: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x141a51044: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x141a51052: mov rax, qword ptr [r13 + 0x120]
    rax = v2057;

    // 0x141a5106a: mov rax, qword ptr [rbp - 0x18]
    rax = v3010;

    // 0x141a51076: sete sil
    rsi = t77;

    // 0x141a51084: mov rbx, r9
    rbx = v4743;

    // 0x141a51087: mov r8, r9
    r8 = v4743;

    // 0x141a5108a: xor r8, rax
    r8 = t78;

    // 0x141a5108d: imul r8, rax
    r8 = t79;

    // 0x141a51091: mov rcx, r8
    rcx = v5120;

    // 0x141a51094: shr rcx, 0x3c
    rcx = t80;

    // 0x141a51098: mov r10, r8
    r10 = v5120;

    // 0x141a5109b: shr r10, 0x20
    r10 = t81;

    // 0x141a5109f: shr r10, cl
    r10 = t82;

    // 0x141a510a2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3970;

    // 0x141a510a9: add rcx, r9
    rcx = t83;

    // 0x141a510ac: mov r9, qword ptr [rbp - 0x10]
    r9 = v4108;

    // 0x141a510b4: xor r10, r8
    r10 = t84;

    // 0x141a510b7: imul r10, rax
    r10 = t85;

    // 0x141a510bb: xor r10, r14
    r10 = t86;

    // 0x141a510cd: setne cl
    rcx = t87;

    // 0x141a510dc: sete al
    rax = t88;

    // 0x141a510df: and eax, esi
    rax = t89;

    // 0x141a510e5: imul rdx, rax
    rdx = t90;

    // 0x141a510f0: mov r14, rdi
    r14 = v4641;

    // 0x141a510f6: sub rax, rdx
    rax = t91;

    // 0x141a510f9: imul rax, qword ptr [rbp - 0x40]
    rax = v5252;

    // 0x141a510fe: mov r10, rax
    r10 = v5260;

    // 0x141a51112: mov r8, rbx
    r8 = v5109;

    // 0x141a51115: mov rdi, rbx
    rdi = v5109;

    // 0x141a51118: xor rdi, rsi
    rdi = t92;

    // 0x141a5111b: imul rdi, rsi
    rdi = t93;

    // 0x141a5111f: mov rcx, rdi
    rcx = v5290;

    // 0x141a51122: shr rcx, 0x3c
    rcx = t94;

    // 0x141a51126: mov rax, rdi
    rax = v5290;

    // 0x141a51129: shr rax, 0x20
    rax = t95;

    // 0x141a5112d: shr rax, cl
    rax = t96;

    // 0x141a5113a: xor r8, r11
    r8 = t97;

    // 0x141a5113d: imul r8, r11
    r8 = t98;

    // 0x141a51141: mov rcx, r8
    rcx = v5328;

    // 0x141a51144: shr rcx, 0x3c
    rcx = t99;

    // 0x141a51148: mov r9, r8
    r9 = v5328;

    // 0x141a5114b: shr r9, 0x20
    r9 = t100;

    // 0x141a5114f: shr r9, cl
    r9 = t101;

    // 0x141a51152: xor rax, rdi
    rax = t102;

    // 0x141a51155: imul rax, rsi
    rax = t103;

    // 0x141a51159: xor r9, r8
    r9 = t104;

    // 0x141a5115c: imul r9, r11
    r9 = t105;

    // 0x141a51160: mov edi, r9d
    rdi = t106;

    // 0x141a51163: xor edi, eax
    rdi = t107;

    // 0x141a51165: xor r9, rax
    r9 = t108;

    // 0x141a51172: xor rcx, r9
    rcx = t109;

    // 0x141a5117f: add rax, rcx
    rax = t110;

    // 0x141a51182: add rdx, r14
    rdx = t111;

    // 0x141a5118c: xor edi, 0xa8572c38
    rdi = t112;

    // 0x141a51197: and esi, eax
    rsi = t113;

    // 0x141a5119e: and ecx, eax
    rcx = t114;

    // 0x141a511a6: mov ebx, ecx
    rbx = t114;

    // 0x141a511c4: shr esi, 0xd
    rsi = t115;

    // 0x141a511df: lea r11d, [rdi + r8]
    r11 = t112;

    // 0x141a511e3: add r11d, 0xe5028c1d
    r11 = t116;

    // 0x141a511ea: mov edx, r11d
    rdx = t116;

    // 0x141a511ed: lea r13d, [r11 + r12]
    r13 = t117;

    // 0x141a511f1: and r11d, r12d
    r11 = t118;

    // 0x141a511f4: add r11d, r11d
    r11 = t119;

    // 0x141a511f7: mov r10d, r13d
    r10 = t117;

    // 0x141a511fa: sub r13d, r11d
    r13 = t120;

    // 0x141a511fd: add edi, 0xe5028c1d
    rdi = t121;

    // 0x141a51203: mov r15d, edi
    r15 = t121;

    // 0x141a5120f: and r15d, r14d
    r15 = t122;

    // 0x141a51221: and edx, r14d
    rdx = t123;

    // 0x141a51227: and r10d, r14d
    r10 = t124;

    // 0x141a5122a: and r13d, r14d
    r13 = t125;

    // 0x141a51234: shr edi, 0xf
    rdi = t126;

    // 0x141a5123b: mov r14d, edi
    r14 = t126;

    // 0x141a51243: and r14d, edi
    r14 = t127;

    // 0x141a5125c: seta r15b
    r15 = t128;

    // 0x141a51260: mov edi, dword ptr [rbp - 0x10c]
    rdi = t115;

    // 0x141a5126a: mov edx, dword ptr [rbp - 0x110]
    rdx = t114;

    // 0x141a51277: shr rax, 0x1a
    rax = t129;

    // 0x141a512aa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5675;

    // 0x141a512ae: add ecx, r8d
    rcx = t126;

    // 0x141a512b1: lea r9d, [rcx + r11]
    r9 = t126;

    // 0x141a512b5: mov rdi, rcx
    rdi = v5875;

    // 0x141a512b8: add r9d, eax
    r9 = t126;

    // 0x141a512bb: add r9d, r15d
    r9 = t130;

    // 0x141a512be: mov r14d, r9d
    r14 = t130;

    // 0x141a512c6: and r14d, ecx
    r14 = t131;

    // 0x141a512cf: seta bl
    rbx = t132;

    // 0x141a512d8: mov esi, dword ptr [rbp - 0x40]
    rsi = t123;

    // 0x141a512db: shr esi, 0xe
    rsi = t133;

    // 0x141a512de: add edi, eax
    rdi = t126;

    // 0x141a512e4: lea esi, [rsi + rdi*2]
    rsi = t134;

    // 0x141a512e9: mov ecx, edi
    rcx = t126;

    // 0x141a512f0: and ecx, edi
    rcx = t135;

    // 0x141a512f2: add esi, ebx
    rsi = t136;

    // 0x141a512f4: sub r9d, esi
    r9 = t137;

    // 0x141a512f7: and edi, r9d
    rdi = t138;

    // 0x141a512fd: shl r9d, 0xf
    r9 = t139;

    // 0x141a51301: or r9d, r13d
    r9 = t140;

    // 0x141a5130a: mov r13d, dword ptr [rbp - 0x50]
    r13 = t121;

    // 0x141a5130e: shr r13d, 0x1e
    r13 = t141;

    // 0x141a51315: add r11d, r15d
    r11 = t142;

    // 0x141a5131f: sete r10b
    r10 = t143;

    // 0x141a51323: and r15b, r10b
    r15 = t144;

    // 0x141a5132a: seta r11b
    r11 = t145;

    // 0x141a5132e: or r11b, r15b
    r11 = t146;

    // 0x141a51335: seta r10b
    r10 = t147;

    // 0x141a51344: add dl, r13b
    rdx = t148;

    // 0x141a5134d: shr ecx, 0xe
    rcx = t149;

    // 0x141a51350: lea eax, [rdx + r8]
    rax = t150;

    // 0x141a5135b: add eax, eax
    rax = t151;

    // 0x141a5135d: or cl, al
    rcx = t152;

    // 0x141a51363: and cl, r12b
    rcx = t153;

    // 0x141a5136b: seta al
    rax = t154;

    // 0x141a51374: sete sil
    rsi = t155;

    // 0x141a51378: and bl, sil
    rbx = t156;

    // 0x141a5137b: or bl, al
    rbx = t157;

    // 0x141a5137d: add bl, cl
    rbx = t157;

    // 0x141a5137f: add dl, dil
    rdx = t148;

    // 0x141a51382: add dl, r8b
    rdx = t148;

    // 0x141a51385: add dl, r11b
    rdx = t158;

    // 0x141a51388: sub dl, bl
    rdx = t159;

    // 0x141a5138a: movzx eax, dl
    rax = t160;

    // 0x141a5138d: shl eax, 0x1e
    rax = t161;

    // 0x141a51395: and r9d, ecx
    r9 = t162;

    // 0x141a51398: or r9d, eax
    r9 = t163;

    // 0x141a513a9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2794;

    // 0x141a513d1: imul rcx, qword ptr [rbp - 0x10]
    rcx = t164;

    // 0x141a513ed: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2792;

    // 0x141a513f4: add r8, rcx
    r8 = t165;

    // 0x141a513f7: mov r13, qword ptr [rbp - 0x70]
    r13 = v2852;

    // 0x141a5140f: sub rcx, r8
    rcx = v6416;

    // 0x141a5142b: sub rax, rdx
    rax = v6442;

    // 0x141a5142e: sub rax, r8
    rax = v6462;

    // 0x141a51431: add rdi, r8
    rdi = v6450;

    // 0x141a51434: add rdi, rdx
    rdi = v6478;

    // 0x141a5143f: add rdi, rax
    rdi = v6486;

    // 0x141a5144e: mov r12, qword ptr [rbp - 0x78]
    r12 = v3395;

    // 0x141a51452: mov rcx, r12
    rcx = v6519;

    // 0x141a51458: mov r11, r12
    r11 = v6519;

    // 0x141a51470: mov rcx, r9
    rcx = v6550;

    // 0x141a5147e: mov rax, rdx
    rax = v6563;

    // 0x141a51485: add rax, rsi
    rax = v6546;

    // 0x141a51488: mov rdi, rax
    rdi = v6576;

    // 0x141a5148b: add rax, rcx
    rax = v6556;

    // 0x141a51498: mov r10, rax
    r10 = v6586;

    // 0x141a5149e: add r10, r10
    r10 = v6598;

    // 0x141a514a1: add rcx, rax
    rcx = v6594;

    // 0x141a514a4: mov r8, rcx
    r8 = v6613;

    // 0x141a514a7: sub rcx, r10
    rcx = v6613;

    // 0x141a514b4: mov r10, rax
    r10 = v6586;

    // 0x141a514ed: mov r11, r12
    r11 = v6519;

    // 0x141a51508: mov r11, r14
    r11 = v6665;

    // 0x141a51573: mov rax, r12
    rax = v6519;

    // 0x141a51576: mov rsi, r12
    rsi = v6519;

    // 0x141a5158a: mov rcx, r8
    rcx = v6945;

    // 0x141a51598: mov r9, rdx
    r9 = v6958;

    // 0x141a515aa: add r9, r10
    r9 = v6971;

    // 0x141a515ad: mov r12, r9
    r12 = v6986;

    // 0x141a515b0: add r9, rcx
    r9 = v6951;

    // 0x141a515b7: add rdi, r11
    rdi = v6865;

    // 0x141a515cb: mov r11, r9
    r11 = v6996;

    // 0x141a515fb: mov r15, r11
    r15 = v7038;

    // 0x141a5168d: mov rax, qword ptr [rbp - 0x78]
    rax = v3395;

    // 0x141a516a3: mov rdx, r11
    rdx = v7038;

    // 0x141a51789: mov rdi, rsi
    rdi = v7578;

    // 0x141a5178c: btr rdi, 0x3f
    rdi = v7748;

    // 0x141a51798: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7008;

    // 0x141a5179f: mov r14, qword ptr [rbp - 0x48]
    r14 = v3911;

    // 0x141a517b1: mov r15, qword ptr [rbp - 0x80]
    r15 = v5092;

    // 0x141a517b5: mov r8, r15
    r8 = v7789;

    // 0x141a517b8: xor r8, rdx
    r8 = v7787;

    // 0x141a517bf: mov rcx, r8
    rcx = v7800;

    // 0x141a517c6: mov rax, r8
    rax = v7800;

    // 0x141a517d0: add rdi, rsi
    rdi = v7771;

    // 0x141a517eb: mov r8, r15
    r8 = v7789;

    // 0x141a517ee: xor r8, rdx
    r8 = v7859;

    // 0x141a517f5: mov rcx, r8
    rcx = v7870;

    // 0x141a517fc: mov rsi, r8
    rsi = v7870;

    // 0x141a51809: mov rdi, rsi
    rdi = v7899;

    // 0x141a51816: mov r11, r15
    r11 = v7789;

    // 0x141a51819: xor r11, r9
    r11 = v7908;

    // 0x141a51820: mov rcx, r11
    rcx = v7919;

    // 0x141a51827: mov r8, r11
    r8 = v7919;

    // 0x141a5183f: mov rdx, r15
    rdx = v7789;

    // 0x141a5184c: xor rdx, rsi
    rdx = v7972;

    // 0x141a51853: mov rcx, rdx
    rcx = v7981;

    // 0x141a5185a: mov r9, rdx
    r9 = v7981;

    // 0x141a518ae: mov r9, r15
    r9 = v7789;

    // 0x141a518b1: xor r9, r8
    r9 = v8090;

    // 0x141a518b8: mov rcx, r9
    rcx = v8101;

    // 0x141a518bf: mov r11, r9
    r11 = v8101;

    // 0x141a518f0: mov r9, qword ptr [rbp - 0x60]
    r9 = v3868;

    // 0x141a518f4: xor r9, rax
    r9 = t166;

    // 0x141a518f7: imul r9, rax
    r9 = t167;

    // 0x141a518fb: mov rcx, r9
    rcx = v8178;

    // 0x141a518fe: shr rcx, 0x3c
    rcx = t168;

    // 0x141a51902: mov r8, r9
    r8 = v8178;

    // 0x141a51905: shr r8, 0x20
    r8 = t169;

    // 0x141a51909: shr r8, cl
    r8 = t170;

    // 0x141a5190c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5260;

    // 0x141a51913: mov r11, qword ptr [rbp - 0x148]
    r11 = v5416;

    // 0x141a5191a: mov edi, dword ptr [rbp - 8]
    rdi = t163;

    // 0x141a51927: xor r8, r9
    r8 = t171;

    // 0x141a5192a: imul r8, rax
    r8 = t172;

    // 0x141a5192e: xor r8, qword ptr [rbp - 0x158]
    r8 = t173;

    // 0x141a51939: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2794;

    // 0x141a51940: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2852;

    // 0x141a51951: sub rcx, rdx
    rcx = v8273;

    // 0x141a5195c: add rcx, rdx
    rcx = v8256;

    // 0x141a5195f: sub r8, rcx
    r8 = v8249;

    // 0x141a5196c: add rax, r8
    rax = t174;

    // 0x141a5196f: mov r10, qword ptr [rbp - 0x10]
    r10 = v5218;

    // 0x141a5197e: add rax, rcx
    rax = v8298;

    // 0x141a51981: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3288;

    // 0x141a51988: or r8, qword ptr [rbp - 0xf0]
    r8 = t175;

    // 0x141a5198f: mov r11, r14
    r11 = v7781;

    // 0x141a519a2: sub rdx, rax
    rdx = v8376;

    // 0x141a519ac: mov r13, rcx
    r13 = v8386;

    // 0x141a519b3: or r8, qword ptr [rbp - 0xd8]
    r8 = t176;

    // 0x141a519bf: sete cl
    rcx = t177;

    // 0x141a519c5: mov rbx, rcx
    rbx = v8416;

    // 0x141a519d2: mov r11, qword ptr [rbp - 0x58]
    r11 = v2940;

    // 0x141a519d6: xor r11, r9
    r11 = t178;

    // 0x141a519d9: imul r11, r9
    r11 = t179;

    // 0x141a519dd: mov rcx, r11
    rcx = v8436;

    // 0x141a519e0: shr rcx, 0x3c
    rcx = t180;

    // 0x141a519e4: mov rsi, r11
    rsi = v8436;

    // 0x141a519e7: shr rsi, 0x20
    rsi = t181;

    // 0x141a519eb: shr rsi, cl
    rsi = t182;

    // 0x141a519ee: xor rsi, r11
    rsi = t183;

    // 0x141a519f1: imul rsi, r9
    rsi = t184;

    // 0x141a519f5: xor rsi, qword ptr [rbp - 0xe8]
    rsi = t185;

    // 0x141a51a00: mov rcx, rsi
    rcx = v8476;

    // 0x141a51a03: sub rcx, rax
    rcx = v8494;

    // 0x141a51a06: sub rcx, rdx
    rcx = v8496;

    // 0x141a51a13: add r9, rcx
    r9 = t186;

    // 0x141a51a1a: mov rsi, rbx
    rsi = v8423;

    // 0x141a51a28: add r14, rax
    r14 = v8348;

    // 0x141a51a35: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3395;

    // 0x141a51a39: xor rbx, r11
    rbx = v8549;

    // 0x141a51a40: mov rcx, rbx
    rcx = v8560;

    // 0x141a51a47: mov r12, rbx
    r12 = v8560;

    // 0x141a51a5b: sub rcx, r14
    rcx = v8589;

    // 0x141a51a7b: mov r11, r12
    r11 = v8614;

    // 0x141a51a7e: sub r11, rax
    r11 = v8632;

    // 0x141a51a81: sub r11, rdx
    r11 = v8634;

    // 0x141a51a84: sub r11, r9
    r11 = v8642;

    // 0x141a51a87: sub r11, rcx
    r11 = v8650;

    // 0x141a51a97: add r14, qword ptr [rbp - 0xf8]
    r14 = v4997;

    // 0x141a51a9e: add r14, rcx
    r14 = v8676;

    // 0x141a51ab6: add r14, rax
    r14 = v8698;

    // 0x141a51ac7: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5010;

    // 0x141a51ace: imul rcx, rdx
    rcx = t187;

    // 0x141a51ad2: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5092;

    // 0x141a51ad6: sub rdx, rbx
    rdx = v8727;

    // 0x141a51add: add rbx, rdx
    rbx = v8743;

    // 0x141a51aed: sub r9, rbx
    r9 = v8757;

    // 0x141a51b01: mov r11, qword ptr [rbp - 0x168]
    r11 = v5075;

    // 0x141a51b08: sub r11, rbx
    r11 = v8786;

    // 0x141a51b0b: sub rcx, rbx
    rcx = v8729;

    // 0x141a51b12: sub r11, rax
    r11 = v8788;

    // 0x141a51b15: sub rcx, rax
    rcx = v8796;

    // 0x141a51b18: add rax, rdx
    rax = v8743;

    // 0x141a51b1b: mov rdx, r11
    rdx = v8806;

    // 0x141a51b22: add r9, rdx
    r9 = v8832;

    // 0x141a51b25: sub rcx, rdx
    rcx = v8814;

    // 0x141a51b28: add rax, rdx
    rax = v8832;

    // 0x141a51b2f: add r9, rcx
    r9 = v8860;

    // 0x141a51b32: add rax, rcx
    rax = v8860;

    // 0x141a51b38: mov r13, qword ptr [rbp - 0x108]
    r13 = v3784;

    // 0x141a51b43: add rax, r9
    rax = v8864;

    // 0x141a51b46: mov r8, qword ptr [rbp - 0x118]
    r8 = v5036;

    // 0x141a51b4d: mov r11d, r8d
    r11 = t188;

    // 0x141a51b55: and r11d, edi
    r11 = t189;

    // 0x141a51b58: mov ecx, r8d
    rcx = t190;

    // 0x141a51b5b: and ecx, 0xa30d61
    rcx = t191;

    // 0x141a51b61: add ecx, ecx
    rcx = t192;

    // 0x141a51b63: lea r14d, [r8 + 0x2a30d61]
    r14 = t193;

    // 0x141a51b6a: and r14d, edi
    r14 = t194;

    // 0x141a51b6d: neg ecx
    rcx = t195;

    // 0x141a51b6f: lea esi, [r8 + rcx]
    rsi = t196;

    // 0x141a51b73: add esi, 0x2a30d61
    rsi = t197;

    // 0x141a51b79: and esi, edi
    rsi = t198;

    // 0x141a51b7b: mov rcx, r8
    rcx = v8902;

    // 0x141a51b7e: shr rcx, 0x1a
    rcx = t199;

    // 0x141a51b82: mov edx, ecx
    rdx = t200;

    // 0x141a51b84: and edx, edi
    rdx = t201;

    // 0x141a51b8c: mov r9, r8
    r9 = v8902;

    // 0x141a51b8f: shr r9, 0x19
    r9 = t202;

    // 0x141a51b93: and r9d, 0x1704eb7
    r9 = t203;

    // 0x141a51b9f: seta bl
    rbx = t204;

    // 0x141a51bac: mov r12, qword ptr [rbp - 0xa8]
    r12 = v6498;

    // 0x141a51bb3: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7829;

    // 0x141a51bc1: adc ecx, 0xb8275b
    rcx = t205;

    // 0x141a51bc7: mov edi, ecx
    rdi = t205;

    // 0x141a51bc9: sub edi, r9d
    rdi = t206;

    // 0x141a51bcc: sub edi, ebx
    rdi = t207;

    // 0x141a51bce: mov r11d, edi
    r11 = t207;

    // 0x141a51bd1: shl rdi, 0x1a
    rdi = t208;

    // 0x141a51bd5: or rsi, rdi
    rsi = t209;

    // 0x141a51bd8: and r11d, r10d
    r11 = t210;

    // 0x141a51bdb: and ecx, r10d
    rcx = t211;

    // 0x141a51bde: mov rdi, r8
    rdi = v8902;

    // 0x141a51be1: shr rdi, 0x34
    rdi = t212;

    // 0x141a51be5: shr r8, 0x33
    r8 = t213;

    // 0x141a51be9: and r8d, 0xcac
    r8 = t214;

    // 0x141a51bf0: add r9d, ebx
    r9 = t215;

    // 0x141a51bf3: neg r9d
    r9 = t216;

    // 0x141a51c00: sete r15b
    r15 = t217;

    // 0x141a51c04: and r15d, ebx
    r15 = t218;

    // 0x141a51c0c: seta bl
    rbx = t219;

    // 0x141a51c0f: or ebx, r15d
    rbx = t220;

    // 0x141a51c12: or ebx, r8d
    rbx = t221;

    // 0x141a51c17: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x141a51c1e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8706;

    // 0x141a51c29: adc di, 0
    rdi = t222;

    // 0x141a51c2d: sub edi, ebx
    rdi = t223;

    // 0x141a51c39: and rsi, rax
    rsi = t224;

    // 0x141a51c3c: add edi, 0x656
    rdi = t225;

    // 0x141a51c42: shl rdi, 0x34
    rdi = t226;

    // 0x141a51c46: or rsi, rdi
    rsi = t227;

    // 0x141a51c4d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5200;

    // 0x141a51c54: or rcx, qword ptr [rbp - 0x170]
    rcx = t228;

    // 0x141a51c62: mov rax, qword ptr [rbp - 0x98]
    rax = v2822;

    // 0x141a51c69: or rax, qword ptr [rbp - 8]
    rax = v9332;

    // 0x141a51c6d: or r13, rax
    r13 = v9334;

    // 0x141a51c77: mov rdx, rax
    rdx = v9334;

    // 0x141a51c84: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2794;

    // 0x141a51c8b: mov rsi, rax
    rsi = v9365;

    // 0x141a51c9f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5062;

    // 0x141a51ca6: imul r10, r9
    r10 = t229;

    // 0x141a51caa: sub r9, rax
    r9 = t230;

    // 0x141a51cb7: add r9, rax
    r9 = t231;

    // 0x141a51cc1: or rdx, qword ptr [rbp - 0x120]
    rdx = t232;

    // 0x141a51cc8: or rdx, rcx
    rdx = t233;

    // 0x141a51ccb: imul rdx, r9
    rdx = t234;

    // 0x141a51cd6: sub r10, rdx
    r10 = t235;

    // 0x141a51cd9: sub r10, rsi
    r10 = t236;

    // 0x141a51cdc: add r10, rax
    r10 = t237;

    // 0x141a51cf5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5952;

    // 0x141a51cf9: shl ecx, 0xf
    rcx = t238;

    // 0x141a51cfc: add ecx, dword ptr [rbp - 0x40]
    rcx = t239;

    // 0x141a51d04: and ecx, eax
    rcx = t240;

    // 0x141a51d06: movzx eax, byte ptr [rbp - 0xb0]
    rax = t241;

    // 0x141a51d0d: shl eax, 0x1e
    rax = t242;

    // 0x141a51d10: or ecx, eax
    rcx = t243;

    // 0x141a51d12: mov rax, qword ptr [rbp - 0x68]
    rax = v6865;

    // 0x141a51d16: mov rsi, rax
    rsi = v9540;

    // 0x141a51d19: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8220;

    // 0x141a51d3c: mov r11, qword ptr [rbp - 0x30]
    r11 = v8266;

    // 0x141a51d48: mov r12, r15
    r12 = v9567;

    // 0x141a51d4b: sub r12, rdx
    r12 = v9600;

    // 0x141a51d4e: add rcx, r12
    rcx = t244;

    // 0x141a51d51: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8326;

    // 0x141a51d5d: sub r12, rcx
    r12 = v9602;

    // 0x141a51d6e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4997;

    // 0x141a51d89: add r8, qword ptr [rbp - 0x58]
    r8 = t245;

    // 0x141a51d93: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2852;

    // 0x141a51dda: mov rax, qword ptr [rbp - 0x130]
    rax = v3864;

    // 0x141a51de1: mov r9, qword ptr [rbp - 0x90]
    r9 = v3970;

    // 0x141a51de8: sub r9, rax
    r9 = t246;

    // 0x141a51deb: add r9, rdi
    r9 = v9795;

    // 0x141a51e11: add rcx, r10
    rcx = v9832;

    // 0x141a51e23: sub r10, rcx
    r10 = v9828;

    // 0x141a51e30: add rbx, r10
    rbx = v9873;

    // 0x141a51e3b: mov rcx, qword ptr [rbp - 8]
    rcx = v8386;

    // 0x141a51e3f: mov rsi, r12
    rsi = v9643;

    // 0x141a51e46: sub rdi, r9
    rdi = v9787;

    // 0x141a51e49: mov r12, rdi
    r12 = v9906;

    // 0x141a51e50: sub r10, rbx
    r10 = v9865;

    // 0x141a51e5d: add r9, r10
    r9 = v9928;

    // 0x141a51e68: mov r11, qword ptr [rbp - 0xe0]
    r11 = v8423;

    // 0x141a51e6f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9467;

    // 0x141a51e8a: add rcx, r15
    rcx = v9567;

    // 0x141a51e8d: sub rcx, qword ptr [rbp - 0x40]
    rcx = v9978;

    // 0x141a51e91: sub rcx, rsi
    rcx = v9986;

    // 0x141a51e94: sub rcx, qword ptr [rbp - 0x18]
    rcx = v9994;

    // 0x141a51ea6: imul rdx, rax
    rdx = t247;

    // 0x141a51eaa: add rdx, rdi
    rdx = v10016;

    // 0x141a51ead: sub rdx, r12
    rdx = v10020;

    // 0x141a51eb4: mov ebx, r8d
    rbx = t248;

    // 0x141a51eb7: sub ebx, r13d
    rbx = t249;

    // 0x141a51ebe: shr r8, 0x20
    r8 = t250;

    // 0x141a51ec2: sub r8d, r14d
    r8 = t251;

    // 0x141a51ed0: mov rax, r11
    rax = v9953;

    // 0x141a51ed3: sub r10, r9
    r10 = v9920;

    // 0x141a51ee0: add r11, r10
    r11 = v10097;

    // 0x141a51ee7: or rax, qword ptr [rbp - 0x120]
    rax = v4870;

    // 0x141a51eee: or rax, qword ptr [rbp - 0xc8]
    rax = t252;

    // 0x141a51ef5: or rax, qword ptr [rbp - 0x100]
    rax = t253;

    // 0x141a51efc: mov r13, qword ptr [rbp - 0x178]
    r13 = v5023;

    // 0x141a51f03: mov r8, qword ptr [rbp - 0x80]
    r8 = v9294;

    // 0x141a51f07: sub r13, r8
    r13 = t254;

    // 0x141a51f0a: imul r13, rax
    r13 = t255;

    // 0x141a51f0e: add r13, r8
    r13 = t256;

    // 0x141a51f11: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x141a51f1c: mov rax, qword ptr [rbp - 0x180]
    rax = v3838;

    // 0x141a51f31: imul rax, qword ptr [rbp - 0x188]
    rax = t257;

    // 0x141a51f43: add r13, rax
    r13 = t258;

    // 0x141a51f46: imul r13, qword ptr [rbp - 0x118]
    r13 = t259;

    // 0x141a51f55: mov r13, qword ptr [rbp - 0xe8]
    r13 = v9403;

    // 0x141a51f5c: mov r8, qword ptr [rbp - 0x48]
    r8 = v9957;

    // 0x141a51f60: sub r13, r8
    r13 = v10213;

    // 0x141a51f63: mov rax, qword ptr [rbp - 0x98]
    rax = v9436;

    // 0x141a51f6a: sub r13, rax
    r13 = t260;

    // 0x141a51f6d: add rax, qword ptr [rbp - 0xd8]
    rax = t261;

    // 0x141a51f74: add rax, r8
    rax = v10235;

    // 0x141a51f77: mov r8, rax
    r8 = v10243;

    // 0x141a51f84: add rax, r8
    rax = t262;

    // 0x141a51f87: mov r8, qword ptr [rbp - 0x108]
    r8 = v3784;

    // 0x141a51f92: add rax, r13
    rax = v10255;

    // 0x141a51fae: add rax, qword ptr [rbp - 0x68]
    rax = v6865;

    // 0x141a51fb2: add r15, qword ptr [rbp - 0x78]
    r15 = v9567;

    // 0x141a51fb6: mov r13, qword ptr [rbp - 0x40]
    r13 = v9585;

    // 0x141a51fba: add rax, r13
    rax = v10294;

    // 0x141a51fbd: sub r15, r13
    r15 = v10302;

    // 0x141a51fc0: sub r15, rsi
    r15 = v10320;

    // 0x141a51fc3: mov r13, qword ptr [rbp - 0x18]
    r13 = v9620;

    // 0x141a51fc7: sub r15, r13
    r15 = v10328;

    // 0x141a51fca: add r13, rax
    r13 = v10312;

    // 0x141a51fcd: add r13, rsi
    r13 = v10346;

    // 0x141a51fd0: sub r15, rcx
    r15 = v10338;

    // 0x141a51fd3: add r13, rcx
    r13 = v10354;

    // 0x141a51fd6: mov rax, r13
    rax = v10370;

    // 0x141a51fdd: add rax, r15
    rax = v10378;

    // 0x141a51ff6: add rax, qword ptr [rbp - 0x130]
    rax = v3864;

    // 0x141a51ffd: add rax, qword ptr [rbp - 0x90]
    rax = v10409;

    // 0x141a52004: add rax, r12
    rax = v10417;

    // 0x141a52007: sub rdi, r12
    rdi = v9906;

    // 0x141a5200a: add rax, rdx
    rax = v10425;

    // 0x141a5200d: sub rdi, rdx
    rdi = v10433;

    // 0x141a52014: add rdi, rax
    rdi = v10441;

    // 0x141a5201e: mov r12, r9
    r12 = v10156;

    // 0x141a5202a: mov r13, qword ptr [rbp - 0x128]
    r13 = v5049;

    // 0x141a52031: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4997;

    // 0x141a52048: mov rdx, rcx
    rdx = v10495;

    // 0x141a52064: mov r9, qword ptr [rbp - 0xc0]
    r9 = v10072;

    // 0x141a5207c: mov rsi, r9
    rsi = v10543;

    // 0x141a52081: mov r9, qword ptr [rbp - 0x138]
    r9 = v3730;

    // 0x141a5209d: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x141a520f7: sub r10, r11
    r10 = v10089;

    // 0x141a52104: add rcx, r10
    rcx = v10742;

    // 0x141a5210f: add rax, r13
    rax = v10491;

    // 0x141a52112: add rax, qword ptr [rbp - 0x70]
    rax = v10756;

    // 0x141a52116: add rax, qword ptr [rbp - 0x10]
    rax = v10764;

    // 0x141a5211a: add rax, qword ptr [rbp - 8]
    rax = v10772;

    // 0x141a5211e: add rax, r11
    rax = v10780;

    // 0x141a52121: add rax, rcx
    rax = v10788;

    // 0x141a5213c: pop rbp
    rbp = v2057;

    // 0x1403c0d50: mov rsp, r12
    rsp = v10480;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8894;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10148;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10169;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10198;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10269;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10384;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10461;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c0d60: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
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
    *(uint8_t*)0x7fff001fee77 = t270;
    *(uint8_t*)0x7fff001fee76 = t271;
    *(uint8_t*)0x7fff001fee75 = t272;
    *(uint8_t*)0x7fff001fee74 = t273;
    *(uint8_t*)0x7fff001fee73 = t274;
    *(uint8_t*)0x7fff001fee72 = t275;
    *(uint8_t*)0x7fff001fee71 = t276;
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
    *(uint8_t*)0x7fff001fee97 = t277;
    *(uint8_t*)0x7fff001fee96 = t278;
    *(uint8_t*)0x7fff001fee95 = t279;
    *(uint8_t*)0x7fff001fee94 = t280;
    *(uint8_t*)0x7fff001fee93 = t281;
    *(uint8_t*)0x7fff001fee92 = t282;
    *(uint8_t*)0x7fff001fee91 = t283;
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
    *(uint8_t*)0x7fff001feecf = t284;
    *(uint8_t*)0x7fff001feece = t285;
    *(uint8_t*)0x7fff001feecd = t286;
    *(uint8_t*)0x7fff001feecc = t287;
    *(uint8_t*)0x7fff001feecb = t288;
    *(uint8_t*)0x7fff001feeca = t289;
    *(uint8_t*)0x7fff001feec9 = t290;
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
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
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
    *(uint8_t*)0x7fff001fef2f = t298;
    *(uint8_t*)0x7fff001fef2e = t299;
    *(uint8_t*)0x7fff001fef2d = t300;
    *(uint8_t*)0x7fff001fef2c = t301;
    *(uint8_t*)0x7fff001fef2b = t302;
    *(uint8_t*)0x7fff001fef2a = t303;
    *(uint8_t*)0x7fff001fef29 = t304;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t305;
    *(uint8_t*)0x7fff001fef3e = t306;
    *(uint8_t*)0x7fff001fef3d = t307;
    *(uint8_t*)0x7fff001fef3c = t308;
    *(uint8_t*)0x7fff001fef3b = t309;
    *(uint8_t*)0x7fff001fef3a = t310;
    *(uint8_t*)0x7fff001fef39 = t311;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t312;
    *(uint8_t*)0x7fff001fef46 = t313;
    *(uint8_t*)0x7fff001fef45 = t314;
    *(uint8_t*)0x7fff001fef44 = t315;
    *(uint8_t*)0x7fff001fef43 = t316;
    *(uint8_t*)0x7fff001fef42 = t317;
    *(uint8_t*)0x7fff001fef41 = t318;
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
    *(uint8_t*)0x7fff001fef67 = t319;
    *(uint8_t*)0x7fff001fef66 = t320;
    *(uint8_t*)0x7fff001fef65 = t321;
    *(uint8_t*)0x7fff001fef64 = t322;
    *(uint8_t*)0x7fff001fef63 = t323;
    *(uint8_t*)0x7fff001fef62 = t324;
    *(uint8_t*)0x7fff001fef61 = t325;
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
    *(uint8_t*)0x7fff001fef97 = t326;
    *(uint8_t*)0x7fff001fef96 = t327;
    *(uint8_t*)0x7fff001fef95 = t328;
    *(uint8_t*)0x7fff001fef94 = t329;
    *(uint8_t*)0x7fff001fef93 = t330;
    *(uint8_t*)0x7fff001fef92 = t331;
    *(uint8_t*)0x7fff001fef91 = t332;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t333;
    *(uint8_t*)0x7fff001fef9e = t334;
    *(uint8_t*)0x7fff001fef9d = t335;
    *(uint8_t*)0x7fff001fef9c = t336;
    *(uint8_t*)0x7fff001fef9b = t337;
    *(uint8_t*)0x7fff001fef9a = t338;
    *(uint8_t*)0x7fff001fef99 = t339;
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
    *(uint8_t*)0x7fff001fefb7 = t340;
    *(uint8_t*)0x7fff001fefb6 = t341;
    *(uint8_t*)0x7fff001fefb5 = t342;
    *(uint8_t*)0x7fff001fefb4 = t343;
    *(uint8_t*)0x7fff001fefb3 = t344;
    *(uint8_t*)0x7fff001fefb2 = t345;
    *(uint8_t*)0x7fff001fefb1 = t346;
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

    // 0x14042a977: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400dfef9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400dff0a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a50932: push rbp
    *(uint8_t*)0x7fff001fee37 = t319;
    *(uint8_t*)0x7fff001fee36 = t320;
    *(uint8_t*)0x7fff001fee35 = t321;
    *(uint8_t*)0x7fff001fee34 = t322;
    *(uint8_t*)0x7fff001fee33 = t323;
    *(uint8_t*)0x7fff001fee32 = t324;
    *(uint8_t*)0x7fff001fee31 = t325;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a50966: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfc8d5ff4158f2f3b;

    // 0x141a5096d: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v2822;

    // 0x141a50980: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfc8d5ff4158f2f3c;

    // 0x141a50986: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2852;

    // 0x141a50994: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2867;

    // 0x141a50998: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x141a509bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x93e31aaf621fda3e;

    // 0x141a509cb: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141a50a02: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3010;

    // 0x141a50a12: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc5502ed8f75f927f;

    // 0x141a50a15: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x3a;
    *(uint8_t*)0x7fff001fee16 = 0xbe;
    *(uint8_t*)0x7fff001fee15 = 0x4d;
    *(uint8_t*)0x7fff001fee14 = 0x9c;
    *(uint8_t*)0x7fff001fee13 = 0x36;
    *(uint8_t*)0x7fff001fee12 = 0x64;
    *(uint8_t*)0x7fff001fee11 = 0x5f;
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x141a50a8a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t347;
    *(uint8_t*)0x7fff001fed46 = t348;
    *(uint8_t*)0x7fff001fed45 = t349;
    *(uint8_t*)0x7fff001fed44 = t350;
    *(uint8_t*)0x7fff001fed43 = t351;
    *(uint8_t*)0x7fff001fed42 = t352;
    *(uint8_t*)0x7fff001fed41 = t353;
    *(uint64_t*)0x7fff001fed40 = v3179;

    // 0x141a50a9f: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t354;
    *(uint8_t*)0x7fff001fedde = t355;
    *(uint8_t*)0x7fff001feddd = t356;
    *(uint8_t*)0x7fff001feddc = t357;
    *(uint8_t*)0x7fff001feddb = t358;
    *(uint8_t*)0x7fff001fedda = t359;
    *(uint8_t*)0x7fff001fedd9 = t360;
    *(uint64_t*)0x7fff001fedd8 = v2940;

    // 0x141a50ac8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t361;
    *(uint8_t*)0x7fff001fed4e = t362;
    *(uint8_t*)0x7fff001fed4d = t363;
    *(uint8_t*)0x7fff001fed4c = t364;
    *(uint8_t*)0x7fff001fed4b = t365;
    *(uint8_t*)0x7fff001fed4a = t366;
    *(uint8_t*)0x7fff001fed49 = t367;
    *(uint64_t*)0x7fff001fed48 = v3148;

    // 0x141a50ade: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t368;
    *(uint8_t*)0x7fff001fed56 = t369;
    *(uint8_t*)0x7fff001fed55 = t370;
    *(uint8_t*)0x7fff001fed54 = t371;
    *(uint8_t*)0x7fff001fed53 = t372;
    *(uint8_t*)0x7fff001fed52 = t373;
    *(uint8_t*)0x7fff001fed51 = t374;
    *(uint64_t*)0x7fff001fed50 = v3288;

    // 0x141a50b27: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t375;
    *(uint8_t*)0x7fff001fed5e = t376;
    *(uint8_t*)0x7fff001fed5d = t377;
    *(uint8_t*)0x7fff001fed5c = t378;
    *(uint8_t*)0x7fff001fed5b = t379;
    *(uint8_t*)0x7fff001fed5a = t380;
    *(uint8_t*)0x7fff001fed59 = t381;
    *(uint64_t*)0x7fff001fed58 = v3375;

    // 0x141a50b92: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2992;

    // 0x141a50baf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdf36c51e523e6345;

    // 0x141a50be5: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3495;

    // 0x141a50bf9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbdf72cd42ac92991;

    // 0x141a50c0d: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3395;

    // 0x141a50c40: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4254b870f10ce0b2;

    // 0x141a50c51: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3730;

    // 0x141a50c64: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3769;

    // 0x141a50c71: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3784;

    // 0x141a50c7b: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = t382;
    *(uint8_t*)0x7fff001fecae = t383;
    *(uint8_t*)0x7fff001fecad = t384;
    *(uint8_t*)0x7fff001fecac = t385;
    *(uint8_t*)0x7fff001fecab = t386;
    *(uint8_t*)0x7fff001fecaa = t387;
    *(uint8_t*)0x7fff001feca9 = t388;
    *(uint64_t*)0x7fff001feca8 = v3802;

    // 0x141a50ca9: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t389;
    *(uint8_t*)0x7fff001fecb6 = t390;
    *(uint8_t*)0x7fff001fecb5 = t391;
    *(uint8_t*)0x7fff001fecb4 = t392;
    *(uint8_t*)0x7fff001fecb3 = t393;
    *(uint8_t*)0x7fff001fecb2 = t394;
    *(uint8_t*)0x7fff001fecb1 = t395;
    *(uint64_t*)0x7fff001fecb0 = v3838;

    // 0x141a50cd6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t396;
    *(uint8_t*)0x7fff001fedd6 = t397;
    *(uint8_t*)0x7fff001fedd5 = t398;
    *(uint8_t*)0x7fff001fedd4 = t399;
    *(uint8_t*)0x7fff001fedd3 = t400;
    *(uint8_t*)0x7fff001fedd2 = t401;
    *(uint8_t*)0x7fff001fedd1 = t402;
    *(uint64_t*)0x7fff001fedd0 = v3868;

    // 0x141a50cda: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t403;
    *(uint8_t*)0x7fff001fed06 = t404;
    *(uint8_t*)0x7fff001fed05 = t405;
    *(uint8_t*)0x7fff001fed04 = t406;
    *(uint8_t*)0x7fff001fed03 = t407;
    *(uint8_t*)0x7fff001fed02 = t408;
    *(uint8_t*)0x7fff001fed01 = t409;
    *(uint64_t*)0x7fff001fed00 = v3864;

    // 0x141a50ced: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xc5502ed8f75f9280;

    // 0x141a50cf3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3911;

    // 0x141a50d30: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3970;

    // 0x141a50d92: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4090;

    // 0x141a50d9a: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
    *(uint64_t*)0x7fff001fee20 = v4108;

    // 0x141a50dc0: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a50de2: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141a50e02: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a50e08: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a50e31: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a50e36: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a50e76: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141a50e7d: cmp r10b, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141a50e83: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141a50ea5: cmp r15b, 3
    *(bytes<0>*)<sym> = 0x3;

    // 0x141a50ead: test sil, sil
    *(bytes<0>*)<sym> = 0x3;

    // 0x141a50eba: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141a50ec1: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x141a50ee2: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4623;

    // 0x141a50ef3: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v4643;

    // 0x141a50fa5: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4870;

    // 0x141a50fdb: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = t417;
    *(uint8_t*)0x7fff001fecde = t418;
    *(uint8_t*)0x7fff001fecdd = t419;
    *(uint8_t*)0x7fff001fecdc = t420;
    *(uint8_t*)0x7fff001fecdb = t421;
    *(uint8_t*)0x7fff001fecda = t422;
    *(uint8_t*)0x7fff001fecd9 = t423;
    *(uint64_t*)0x7fff001fecd8 = v4852;

    // 0x141a50ff4: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4968;

    // 0x141a5100b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xf5;
    *(uint8_t*)0x7fff001fed3e = 0x9f;
    *(uint8_t*)0x7fff001fed3d = 0xb7;
    *(uint8_t*)0x7fff001fed3c = 0x30;
    *(uint8_t*)0x7fff001fed3b = 0x72;
    *(uint8_t*)0x7fff001fed3a = 0xd5;
    *(uint8_t*)0x7fff001fed39 = 0x8d;
    *(uint64_t*)0x7fff001fed38 = v4997;

    // 0x141a51016: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t424;
    *(uint8_t*)0x7fff001fecd6 = t425;
    *(uint8_t*)0x7fff001fecd5 = t426;
    *(uint8_t*)0x7fff001fecd4 = t427;
    *(uint8_t*)0x7fff001fecd3 = t428;
    *(uint8_t*)0x7fff001fecd2 = t429;
    *(uint8_t*)0x7fff001fecd1 = t430;
    *(uint64_t*)0x7fff001fecd0 = v5010;

    // 0x141a51021: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t431;
    *(uint8_t*)0x7fff001fecbe = t432;
    *(uint8_t*)0x7fff001fecbd = t433;
    *(uint8_t*)0x7fff001fecbc = t434;
    *(uint8_t*)0x7fff001fecbb = t435;
    *(uint8_t*)0x7fff001fecba = t436;
    *(uint8_t*)0x7fff001fecb9 = t437;
    *(uint64_t*)0x7fff001fecb8 = v5023;

    // 0x141a5102f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t438;
    *(uint8_t*)0x7fff001fed1e = t439;
    *(uint8_t*)0x7fff001fed1d = t440;
    *(uint8_t*)0x7fff001fed1c = t441;
    *(uint8_t*)0x7fff001fed1b = t442;
    *(uint8_t*)0x7fff001fed1a = t443;
    *(uint8_t*)0x7fff001fed19 = t444;
    *(uint64_t*)0x7fff001fed18 = v5036;

    // 0x141a5103d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v5049;

    // 0x141a5104b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t445;
    *(uint8_t*)0x7fff001fed7e = t446;
    *(uint8_t*)0x7fff001fed7d = t447;
    *(uint8_t*)0x7fff001fed7c = t448;
    *(uint8_t*)0x7fff001fed7b = t449;
    *(uint8_t*)0x7fff001fed7a = t450;
    *(uint8_t*)0x7fff001fed79 = t451;
    *(uint64_t*)0x7fff001fed78 = v5062;

    // 0x141a51059: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t452;
    *(uint8_t*)0x7fff001fecce = t453;
    *(uint8_t*)0x7fff001feccd = t454;
    *(uint8_t*)0x7fff001feccc = t455;
    *(uint8_t*)0x7fff001feccb = t456;
    *(uint8_t*)0x7fff001fecca = t457;
    *(uint8_t*)0x7fff001fecc9 = t458;
    *(uint64_t*)0x7fff001fecc8 = v5075;

    // 0x141a51072: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5092;

    // 0x141a510ca: cmp r10, rax
    *(bytes<0>*)<sym> = t459;

    // 0x141a510d0: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5200;

    // 0x141a510df: and eax, esi
    *(bytes<0>*)<sym> = t460;

    // 0x141a510e1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
    *(uint64_t*)0x7fff001fee20 = v5218;

    // 0x141a51101: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t468;
    *(uint8_t*)0x7fff001fece6 = t469;
    *(uint8_t*)0x7fff001fece5 = t470;
    *(uint8_t*)0x7fff001fece4 = t471;
    *(uint8_t*)0x7fff001fece3 = t472;
    *(uint8_t*)0x7fff001fece2 = t473;
    *(uint8_t*)0x7fff001fece1 = t474;
    *(uint64_t*)0x7fff001fece0 = v5260;

    // 0x141a51160: mov edi, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x141a51163: xor edi, eax
    *(bytes<0>*)<sym> = t476;

    // 0x141a51185: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t477;
    *(uint8_t*)0x7fff001fecee = t478;
    *(uint8_t*)0x7fff001feced = t479;
    *(uint8_t*)0x7fff001fecec = t480;
    *(uint8_t*)0x7fff001feceb = t481;
    *(uint8_t*)0x7fff001fecea = t482;
    *(uint8_t*)0x7fff001fece9 = t483;
    *(uint64_t*)0x7fff001fece8 = v5416;

    // 0x141a5118c: xor edi, 0xa8572c38
    *(bytes<0>*)<sym> = t484;

    // 0x141a51197: and esi, eax
    *(bytes<0>*)<sym> = t485;

    // 0x141a5119e: and ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x141a511a0: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = t487;
    *(uint8_t*)0x7fff001fed22 = t488;
    *(uint8_t*)0x7fff001fed21 = t489;
    *(uint8_t*)0x7fff001fed20 = t490;
    *(uint32_t*)0x7fff001fed20 = v5455;

    // 0x141a511b0: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141a511c4: shr esi, 0xd
    *(bytes<0>*)<sym> = t491;

    // 0x141a511c7: mov dword ptr [rbp - 0x10c], esi
    *(uint8_t*)0x7fff001fed27 = t492;
    *(uint8_t*)0x7fff001fed26 = t493;
    *(uint8_t*)0x7fff001fed25 = t494;
    *(uint8_t*)0x7fff001fed24 = t495;
    *(uint32_t*)0x7fff001fed24 = v5506;

    // 0x141a511e3: add r11d, 0xe5028c1d
    *(bytes<0>*)<sym> = t496;

    // 0x141a511ed: lea r13d, [r11 + r12]
    *(bytes<0>*)<sym> = t497;

    // 0x141a511f1: and r11d, r12d
    *(bytes<0>*)<sym> = t498;

    // 0x141a511f4: add r11d, r11d
    *(bytes<0>*)<sym> = t499;

    // 0x141a511fa: sub r13d, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x141a511fd: add edi, 0xe5028c1d
    *(bytes<0>*)<sym> = t496;

    // 0x141a51206: mov dword ptr [rbp - 0x50], edi
    *(uint8_t*)0x7fff001fede3 = t501;
    *(uint8_t*)0x7fff001fede2 = t502;
    *(uint8_t*)0x7fff001fede1 = t503;
    *(uint32_t*)0x7fff001fede0 = v5588;

    // 0x141a5120f: and r15d, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x141a51221: and edx, r14d
    *(bytes<0>*)<sym> = t505;

    // 0x141a51224: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = t506;
    *(uint8_t*)0x7fff001fedf2 = t507;
    *(uint8_t*)0x7fff001fedf1 = t508;
    *(uint32_t*)0x7fff001fedf0 = v5634;

    // 0x141a51227: and r10d, r14d
    *(bytes<0>*)<sym> = t509;

    // 0x141a5122a: and r13d, r14d
    *(bytes<0>*)<sym> = t510;

    // 0x141a51234: shr edi, 0xf
    *(bytes<0>*)<sym> = t511;

    // 0x141a51237: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t512;
    *(uint8_t*)0x7fff001fee1e = t513;
    *(uint8_t*)0x7fff001fee1d = t514;
    *(uint8_t*)0x7fff001fee1c = t515;
    *(uint8_t*)0x7fff001fee1b = t516;
    *(uint8_t*)0x7fff001fee1a = t517;
    *(uint8_t*)0x7fff001fee19 = t518;
    *(uint64_t*)0x7fff001fee18 = v5675;

    // 0x141a51243: and r14d, edi
    *(bytes<0>*)<sym> = t519;

    // 0x141a51246: mov dword ptr [rbp - 0x28], r14d
    *(uint8_t*)0x7fff001fee0b = t520;
    *(uint8_t*)0x7fff001fee0a = t521;
    *(uint8_t*)0x7fff001fee09 = t522;
    *(uint32_t*)0x7fff001fee08 = v5697;

    // 0x141a5124d: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51258: cmp dx, r10w
    *(bytes<0>*)<sym> = t523;

    // 0x141a51294: cmp dword ptr [rbp - 0xa0], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a5129e: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a512bb: add r9d, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x141a512c6: and r14d, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x141a512cb: cmp r13w, r10w
    *(bytes<0>*)<sym> = t526;

    // 0x141a512db: shr esi, 0xe
    *(bytes<0>*)<sym> = t527;

    // 0x141a512e0: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t528;
    *(uint8_t*)0x7fff001fee1e = t529;
    *(uint8_t*)0x7fff001fee1d = t530;
    *(uint8_t*)0x7fff001fee1c = t531;
    *(uint8_t*)0x7fff001fee1b = t516;
    *(uint8_t*)0x7fff001fee1a = t517;
    *(uint8_t*)0x7fff001fee19 = t518;
    *(uint64_t*)0x7fff001fee18 = v5952;

    // 0x141a512e4: lea esi, [rsi + rdi*2]
    *(bytes<0>*)<sym> = t532;

    // 0x141a512f0: and ecx, edi
    *(bytes<0>*)<sym> = t519;

    // 0x141a512f2: add esi, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x141a512f4: sub r9d, esi
    *(bytes<0>*)<sym> = t534;

    // 0x141a512f7: and edi, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x141a512fa: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = t536;
    *(uint8_t*)0x7fff001fee2a = t537;
    *(uint8_t*)0x7fff001fee29 = t538;
    *(uint32_t*)0x7fff001fee28 = v6011;

    // 0x141a512fd: shl r9d, 0xf
    *(bytes<0>*)<sym> = t539;

    // 0x141a51301: or r9d, r13d
    *(bytes<0>*)<sym> = t540;

    // 0x141a5130e: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t541;

    // 0x141a51315: add r11d, r15d
    *(bytes<0>*)<sym> = t542;

    // 0x141a51318: test r11d, 0x7fff
    *(bytes<0>*)<sym> = t543;

    // 0x141a51326: cmp cx, r14w
    *(bytes<0>*)<sym> = t544;

    // 0x141a51331: cmp word ptr [rbp - 0x28], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a5133c: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a5134d: shr ecx, 0xe
    *(bytes<0>*)<sym> = t545;

    // 0x141a51350: lea eax, [rdx + r8]
    *(bytes<0>*)<sym> = t546;

    // 0x141a51354: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t547;
    *(uint8_t*)0x7fff001fed86 = t548;
    *(uint8_t*)0x7fff001fed85 = t549;
    *(uint8_t*)0x7fff001fed84 = t550;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6168;

    // 0x141a5135b: add eax, eax
    *(bytes<0>*)<sym> = t551;

    // 0x141a51366: cmp word ptr [rbp - 8], r14w
    *(bytes<0>*)<sym> = t552;

    // 0x141a5136e: test esi, 0x7fff
    *(bytes<0>*)<sym> = t553;

    // 0x141a5138a: movzx eax, dl
    *(bytes<0>*)<sym> = t554;
    *(bytes<0>*)<sym> = t555;

    // 0x141a5138d: shl eax, 0x1e
    *(bytes<0>*)<sym> = t556;

    // 0x141a51395: and r9d, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x141a51398: or r9d, eax
    *(bytes<0>*)<sym> = t558;

    // 0x141a5139b: mov dword ptr [rbp - 8], r9d
    *(uint8_t*)0x7fff001fee2b = t559;
    *(uint8_t*)0x7fff001fee2a = t560;
    *(uint8_t*)0x7fff001fee29 = t561;
    *(uint32_t*)0x7fff001fee28 = v6306;

    // 0x141a51442: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x9e;
    *(uint8_t*)0x7fff001fed8e = 0x9d;
    *(uint8_t*)0x7fff001fed8d = 0x6f;
    *(uint8_t*)0x7fff001fed8c = 0xb4;
    *(uint8_t*)0x7fff001fed8b = 0x32;
    *(uint8_t*)0x7fff001fed8a = 0xe1;
    *(uint8_t*)0x7fff001fed89 = 0x2b;
    *(uint64_t*)0x7fff001fed88 = v6498;

    // 0x141a514d2: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51512: cmp rsi, rdi
    *(bytes<0>*)<sym> = v6546;

    // 0x141a51519: cmp r14, rdi
    *(bytes<0>*)<sym> = v6665;

    // 0x141a5152e: cmp r8, r10
    *(bytes<0>*)<sym> = v6642;

    // 0x141a5155d: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x4;
    *(uint8_t*)0x7fff001fedce = 0x74;
    *(uint8_t*)0x7fff001fedcd = 0x9e;
    *(uint8_t*)0x7fff001fedcc = 0x42;
    *(uint8_t*)0x7fff001fedcb = 0x42;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0x59;
    *(uint64_t*)0x7fff001fedc8 = v6865;

    // 0x141a515a6: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6971;

    // 0x141a515ba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7008;

    // 0x141a51610: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51618: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51621: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141a5162a: mov dword ptr [rbp - 0x30], r10d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141a51656: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a5166f: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a516ac: cmp qword ptr [rbp - 0x28], r12
    *(bytes<0>*)<sym> = v6971;

    // 0x141a516b3: cmp r11, r12
    *(bytes<0>*)<sym> = v7038;

    // 0x141a516d8: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a516ea: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51728: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x15b407;

    // 0x141a51743: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51750: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a5176b: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51777: cmp dword ptr [rbp - 0x28], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51794: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xd6;
    *(uint8_t*)0x7fff001fee0e = 0xd0;
    *(uint8_t*)0x7fff001fee0d = 0x1f;
    *(uint8_t*)0x7fff001fee0c = 0xfc;
    *(uint8_t*)0x7fff001fee0b = 0x67;
    *(uint8_t*)0x7fff001fee0a = 0xa;
    *(uint8_t*)0x7fff001fee09 = 0xca;
    *(uint64_t*)0x7fff001fee08 = v7753;

    // 0x141a517d3: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x4;
    *(uint8_t*)0x7fff001fed96 = 0x74;
    *(uint8_t*)0x7fff001fed95 = 0x9e;
    *(uint8_t*)0x7fff001fed94 = 0x42;
    *(uint8_t*)0x7fff001fed93 = 0x42;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0x59;
    *(uint64_t*)0x7fff001fed90 = v7829;

    // 0x141a5188b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x80;
    *(uint8_t*)0x7fff001fede6 = 0xe8;
    *(uint8_t*)0x7fff001fede5 = 0x24;
    *(uint8_t*)0x7fff001fede4 = 0x5;
    *(uint8_t*)0x7fff001fede3 = 0x42;
    *(uint8_t*)0x7fff001fede2 = 0x6d;
    *(uint8_t*)0x7fff001fede1 = 0xad;
    *(uint64_t*)0x7fff001fede0 = v8046;

    // 0x141a518df: cmp r11, rax
    *(bytes<0>*)<sym> = 0x38cc45cc7f73c528;

    // 0x141a5191d: mov dword ptr [rcx + r11], edi
    *(uint8_t*)0x7fff001fec9b = t559;
    *(uint8_t*)0x7fff001fec9a = t560;
    *(uint8_t*)0x7fff001fec99 = t561;
    *(uint8_t*)0x7fff001fec98 = t562;
    *(uint32_t*)0x7fff001fec98 = v6306;

    // 0x141a51923: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8220;

    // 0x141a51958: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8266;

    // 0x141a5197a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v8326;

    // 0x141a519af: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8386;

    // 0x141a519fc: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t563;
    *(uint8_t*)0x7fff001fedde = t564;
    *(uint8_t*)0x7fff001feddd = t565;
    *(uint8_t*)0x7fff001feddc = t566;
    *(uint8_t*)0x7fff001feddb = t567;
    *(uint8_t*)0x7fff001fedda = t568;
    *(uint8_t*)0x7fff001fedd9 = t569;
    *(uint64_t*)0x7fff001fedd8 = v8476;

    // 0x141a51a1d: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8423;

    // 0x141a51a74: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xf4;
    *(uint8_t*)0x7fff001fed46 = 0xad;
    *(uint8_t*)0x7fff001fed45 = 0x2d;
    *(uint8_t*)0x7fff001fed44 = 0xb1;
    *(uint8_t*)0x7fff001fed43 = 0xa7;
    *(uint8_t*)0x7fff001fed42 = 0xe9;
    *(uint8_t*)0x7fff001fed41 = 0x2d;
    *(uint64_t*)0x7fff001fed40 = v8614;

    // 0x141a51ab9: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x14;
    *(uint8_t*)0x7fff001fedd6 = 0x1e;
    *(uint8_t*)0x7fff001fedd5 = 0x65;
    *(uint8_t*)0x7fff001fedd4 = 0x7;
    *(uint8_t*)0x7fff001fedd3 = 0xbf;
    *(uint8_t*)0x7fff001fedd2 = 0xc8;
    *(uint8_t*)0x7fff001fedd1 = 0xfe;
    *(uint64_t*)0x7fff001fedd0 = v8706;

    // 0x141a51b4d: mov r11d, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x141a51b55: and r11d, edi
    *(bytes<0>*)<sym> = t571;

    // 0x141a51b58: mov ecx, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x141a51b5b: and ecx, 0xa30d61
    *(bytes<0>*)<sym> = t572;

    // 0x141a51b61: add ecx, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x141a51b63: lea r14d, [r8 + 0x2a30d61]
    *(bytes<0>*)<sym> = t574;

    // 0x141a51b6a: and r14d, edi
    *(bytes<0>*)<sym> = t575;

    // 0x141a51b6d: neg ecx
    *(bytes<0>*)<sym> = t576;

    // 0x141a51b6f: lea esi, [r8 + rcx]
    *(bytes<0>*)<sym> = t577;

    // 0x141a51b73: add esi, 0x2a30d61
    *(bytes<0>*)<sym> = t578;

    // 0x141a51b79: and esi, edi
    *(bytes<0>*)<sym> = t579;

    // 0x141a51b82: mov edx, ecx
    *(bytes<0>*)<sym> = t580;

    // 0x141a51b84: and edx, edi
    *(bytes<0>*)<sym> = t581;

    // 0x141a51b93: and r9d, 0x1704eb7
    *(bytes<0>*)<sym> = t582;

    // 0x141a51b9c: cmp esi, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x141a51bba: mov qword ptr [r15 + r12], rdi
    *(uint8_t*)0x7fff001ff00f = 0x4;
    *(uint8_t*)0x7fff001ff00e = 0x74;
    *(uint8_t*)0x7fff001ff00d = 0x9e;
    *(uint8_t*)0x7fff001ff00c = 0x42;
    *(uint8_t*)0x7fff001ff00b = 0x42;
    *(uint8_t*)0x7fff001ff00a = 0x1f;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v9037;

    // 0x141a51bbe: cmp r14d, r11d
    *(bytes<0>*)<sym> = t584;

    // 0x141a51bc1: adc ecx, 0xb8275b
    *(bytes<0>*)<sym> = t585;

    // 0x141a51bc9: sub edi, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x141a51bcc: sub edi, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x141a51bd8: and r11d, r10d
    *(bytes<0>*)<sym> = t588;

    // 0x141a51bdb: and ecx, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x141a51be9: and r8d, 0xcac
    *(bytes<0>*)<sym> = t590;

    // 0x141a51bf0: add r9d, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x141a51bf3: neg r9d
    *(bytes<0>*)<sym> = t592;

    // 0x141a51bf9: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t593;

    // 0x141a51c04: and r15d, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x141a51c09: cmp r11d, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x141a51c0f: or ebx, r15d
    *(bytes<0>*)<sym> = t596;

    // 0x141a51c12: or ebx, r8d
    *(bytes<0>*)<sym> = t597;

    // 0x141a51c15: cmp ecx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x141a51c22: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0x14;
    *(uint8_t*)0x7fff001fee46 = 0x1e;
    *(uint8_t*)0x7fff001fee45 = 0x65;
    *(uint8_t*)0x7fff001fee44 = 0x7;
    *(uint8_t*)0x7fff001fee43 = 0xbf;
    *(uint8_t*)0x7fff001fee42 = 0xc8;
    *(uint8_t*)0x7fff001fee41 = 0xfe;
    *(uint64_t*)0x7fff001fee40 = v9228;

    // 0x141a51c25: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8894;

    // 0x141a51c2d: sub edi, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x141a51c3c: add edi, 0x656
    *(bytes<0>*)<sym> = t600;

    // 0x141a51c49: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t601;
    *(uint8_t*)0x7fff001fedb6 = t602;
    *(uint8_t*)0x7fff001fedb5 = t603;
    *(uint8_t*)0x7fff001fedb4 = t604;
    *(uint8_t*)0x7fff001fedb3 = t605;
    *(uint8_t*)0x7fff001fedb2 = t606;
    *(uint8_t*)0x7fff001fedb1 = t607;
    *(uint64_t*)0x7fff001fedb0 = v9294;

    // 0x141a51c5b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t608;
    *(uint8_t*)0x7fff001fed36 = t609;
    *(uint8_t*)0x7fff001fed35 = t610;
    *(uint8_t*)0x7fff001fed34 = t611;
    *(uint8_t*)0x7fff001fed33 = t612;
    *(uint8_t*)0x7fff001fed32 = t613;
    *(uint8_t*)0x7fff001fed31 = t614;
    *(uint64_t*)0x7fff001fed30 = v9314;

    // 0x141a51c70: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9341;

    // 0x141a51c8e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xc6;
    *(uint8_t*)0x7fff001fed5e = 0x39;
    *(uint8_t*)0x7fff001fed5d = 0xed;
    *(uint8_t*)0x7fff001fed5c = 0x9c;
    *(uint8_t*)0x7fff001fed5b = 0x5d;
    *(uint8_t*)0x7fff001fed5a = 0x2b;
    *(uint8_t*)0x7fff001fed59 = 0x58;
    *(uint64_t*)0x7fff001fed58 = v9365;

    // 0x141a51cba: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t615;
    *(uint8_t*)0x7fff001fed4e = t616;
    *(uint8_t*)0x7fff001fed4d = t617;
    *(uint8_t*)0x7fff001fed4c = t618;
    *(uint8_t*)0x7fff001fed4b = t619;
    *(uint8_t*)0x7fff001fed4a = t620;
    *(uint8_t*)0x7fff001fed49 = t621;
    *(uint64_t*)0x7fff001fed48 = v9403;

    // 0x141a51ccf: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t622;
    *(uint8_t*)0x7fff001fed9e = t623;
    *(uint8_t*)0x7fff001fed9d = t624;
    *(uint8_t*)0x7fff001fed9c = t625;
    *(uint8_t*)0x7fff001fed9b = t626;
    *(uint8_t*)0x7fff001fed9a = t627;
    *(uint8_t*)0x7fff001fed99 = t628;
    *(uint64_t*)0x7fff001fed98 = v9436;

    // 0x141a51cdf: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t629;
    *(uint8_t*)0x7fff001fedee = t630;
    *(uint8_t*)0x7fff001feded = t631;
    *(uint8_t*)0x7fff001fedec = t632;
    *(uint8_t*)0x7fff001fedeb = t633;
    *(uint8_t*)0x7fff001fedea = t634;
    *(uint8_t*)0x7fff001fede9 = t635;
    *(uint64_t*)0x7fff001fede8 = v9467;

    // 0x141a51cf9: shl ecx, 0xf
    *(bytes<0>*)<sym> = t636;

    // 0x141a51cfc: add ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t637;

    // 0x141a51d04: and ecx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x141a51d06: movzx eax, byte ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t639;

    // 0x141a51d0d: shl eax, 0x1e
    *(bytes<0>*)<sym> = t640;

    // 0x141a51d10: or ecx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x141a51d21: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9546;

    // 0x141a51d44: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9585;

    // 0x141a51d59: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9620;

    // 0x141a51d90: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x141a51db3: mov dword ptr [rbp - 0xb8], r13d
    *(uint8_t*)0x7fff001fed7b = 0x22;
    *(uint8_t*)0x7fff001fed7a = 0xfa;
    *(uint8_t*)0x7fff001fed79 = 0x65;
    *(uint32_t*)0x7fff001fed78 = 0x22fa6538;

    // 0x141a51df2: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9811;

    // 0x141a51e1f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9850;

    // 0x141a51e37: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9883;

    // 0x141a51e64: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9938;

    // 0x141a51e77: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9957;

    // 0x141a51eb4: mov ebx, r8d
    *(bytes<0>*)<sym> = t642;

    // 0x141a51eb7: sub ebx, r13d
    *(bytes<0>*)<sym> = t643;

    // 0x141a51ec2: sub r8d, r14d
    *(bytes<0>*)<sym> = t644;

    // 0x141a51ec9: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10072;

    // 0x141a51f18: mov qword ptr [r9 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t645;
    *(uint8_t*)0x7fff001fee76 = t646;
    *(uint8_t*)0x7fff001fee75 = t647;
    *(uint8_t*)0x7fff001fee74 = t648;
    *(uint8_t*)0x7fff001fee73 = t649;
    *(uint8_t*)0x7fff001fee72 = t650;
    *(uint8_t*)0x7fff001fee71 = t651;
    *(uint64_t*)0x7fff001fee70 = v10148;

    // 0x141a51f23: mov qword ptr [r9 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t652;
    *(uint8_t*)0x7fff001fee8e = t653;
    *(uint8_t*)0x7fff001fee8d = t654;
    *(uint8_t*)0x7fff001fee8c = t655;
    *(uint8_t*)0x7fff001fee8b = t656;
    *(uint8_t*)0x7fff001fee8a = t657;
    *(uint8_t*)0x7fff001fee89 = t658;
    *(uint64_t*)0x7fff001fee88 = v10169;

    // 0x141a51f4e: mov qword ptr [r9 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t659;
    *(uint8_t*)0x7fff001feece = t660;
    *(uint8_t*)0x7fff001feecd = t661;
    *(uint8_t*)0x7fff001feecc = t662;
    *(uint8_t*)0x7fff001feecb = t663;
    *(uint8_t*)0x7fff001feeca = t664;
    *(uint8_t*)0x7fff001feec9 = t665;
    *(uint64_t*)0x7fff001feec8 = v10198;

    // 0x141a51f95: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t666;
    *(uint8_t*)0x7fff001fef2e = t667;
    *(uint8_t*)0x7fff001fef2d = t668;
    *(uint8_t*)0x7fff001fef2c = t669;
    *(uint8_t*)0x7fff001fef2b = t670;
    *(uint8_t*)0x7fff001fef2a = t671;
    *(uint8_t*)0x7fff001fef29 = t672;
    *(uint64_t*)0x7fff001fef28 = v10269;

    // 0x141a51fe0: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x4;
    *(uint8_t*)0x7fff001fef36 = 0x74;
    *(uint8_t*)0x7fff001fef35 = 0x9e;
    *(uint8_t*)0x7fff001fef34 = 0x42;
    *(uint8_t*)0x7fff001fef33 = 0x42;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0x59;
    *(uint64_t*)0x7fff001fef30 = v10384;

    // 0x141a52017: mov qword ptr [r9 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v10461;

    // 0x141a520c6: mov dword ptr [r12 + 0x198], r15d
    *(uint8_t*)0x7fff001fefdb = 0x22;
    *(uint8_t*)0x7fff001fefda = 0xfa;
    *(uint8_t*)0x7fff001fefd9 = 0x65;
    *(uint32_t*)0x7fff001fefd8 = 0x22fa6538;

    // 0x141a520d6: mov dword ptr [r12 + 0x19c], edi
    *(uint8_t*)0x7fff001fefdf = 0x59;
    *(uint8_t*)0x7fff001fefde = 0x64;
    *(uint8_t*)0x7fff001fefdd = 0x7;
    *(uint8_t*)0x7fff001fefdc = 0xea;
    *(uint32_t*)0x7fff001fefdc = 0x596407ea;

    // 0x141a520e0: mov dword ptr [r12 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefe0 = 0x1;
    *(uint32_t*)0x7fff001fefe0 = 0x1;

    // 0x1403c0d53: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x1403c0d58;

    // 0x1403c0d60: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x1403c0d64;

    // 0x4749e42421f6c60: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = 0x90;
```
