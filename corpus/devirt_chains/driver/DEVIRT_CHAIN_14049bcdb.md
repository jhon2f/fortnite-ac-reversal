# Devirtualized pseudocode — chain driver_14049bcdb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049bcdb` |
| seed | `0xa2392bc928e5efd2` |
| insns_emulated | `4000` |
| expected_insns | `1308` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a54` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1248 |
| raw mem_writes | 6670 |
| stmts after lifting | 2816 |
| constant-only writes before fold | 1555 |
| constant-only writes after fold  | 1555 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 958 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.91 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a56
```

## CSE common sub-expressions

```
    t1 = (v2929 & v2914)
    t2 = (v2976 >> 0x16)
    t3 = (v2978 & v2914)
    t4 = (v3115 >> 0x2c)
    t5 = (v3101 & v3156)
    t6 = (v3172 >> 0x22)
    t7 = (v3069 >> 0x21)
    t8 = zext<?>(v3321)
    t9 = (v3103 & v3338)
   t10 = (v3359 << 0x22)
   t11 = (v3407 | v3340)
   t12 = (v3763 - v3349)
   t13 = (v4224 + v3349)
   t14 = zext<?>(v4396)
   t15 = (v3765 - v4397)
   t16 = (v4407 + v4397)
   t17 = (v4438 - v4430)
   t18 = (v4448 + v4440)
   t19 = (v4460 + v4468)
   t20 = (v4626 * v4394)
   t21 = (v4651 - v4649)
   t22 = (v4661 + v4649)
   t23 = (v4997 ^ v4993)
   t24 = (v4999 * v4993)
   t25 = (v5010 >> 0x3c)
   t26 = (v5019 >> 0x20)
   t27 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t28 = (v5037 ^ v5035)
   t29 = (v5041 * v5035)
   t30 = (v5052 >> 0x3c)
   t31 = (v5061 >> 0x20)
   t32 = (v5063 >> (zext<64>(extract<7:0>(v5054)) & 0x3f))
   t33 = (v5028 ^ v5006)
   t34 = (v5077 * v4993)
   t35 = (v5070 ^ v5048)
   t36 = (v5088 * v5035)
   t37 = (v5084 ^ v5095)
   t38 = (v5106 + v5099)
   t39 = (v5118 ^ v5116)
   t40 = (v5120 * v5116)
   t41 = (v5131 >> 0x3c)
   t42 = (v5140 >> 0x20)
   t43 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
   t44 = (v5149 ^ v5127)
   t45 = (v5156 * v5116)
   t46 = (v5163 ^ v5095)
   t47 = (v5174 ^ v5167)
   t48 = (v5185 ^ v5183)
   t49 = (v5198 * v5183)
   t50 = (v5209 >> 0x3c)
   t51 = (v5218 >> 0x20)
   t52 = (v5220 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
   t53 = (v5227 ^ v5205)
   t54 = (v5234 * v5183)
   t55 = (v5241 ^ v5095)
   t56 = (v5252 ^ v5245)
   t57 = (v5254 | v5176)
   t58 = concat(0x0, ((v5273 == 1) ? 0x1 : 0x0))
   t59 = (v5279 ^ v5277)
   t60 = (v5281 * v5277)
   t61 = (v5292 >> 0x3c)
   t62 = (v5301 >> 0x20)
   t63 = (v5303 >> (zext<64>(extract<7:0>(v5294)) & 0x3f))
   t64 = (v5310 ^ v5288)
   t65 = (v5317 * v5277)
   t66 = (v5324 ^ v5095)
   t67 = concat(0x0, ((v5343 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v5349)
   t69 = (v5350 * v5108)
   t70 = (v5686 + v5361)
   t71 = (v6117 ^ v6115)
   t72 = (v6119 * v6115)
   t73 = (v6130 >> 0x3c)
   t74 = (v6139 >> 0x20)
   t75 = (v6141 >> (zext<64>(extract<7:0>(v6132)) & 0x3f))
   t76 = (v6148 ^ v6126)
   t77 = (v6164 ^ v6162)
   t78 = (v6166 * v6162)
   t79 = (v6177 >> 0x3c)
   t80 = (v6186 >> 0x20)
   t81 = (v6188 >> (zext<64>(extract<7:0>(v6179)) & 0x3f))
   t82 = (v6155 * v6115)
   t83 = (v6195 ^ v6173)
   t84 = (v6206 * v6162)
   t85 = (v6213 ^ v6202)
   t86 = (v6226 ^ v6224)
   t87 = (v6239 * v6224)
   t88 = (v6250 >> 0x3c)
   t89 = (v6259 >> 0x20)
   t90 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
   t91 = (v6275 ^ v6217)
   t92 = (v6268 ^ v6246)
   t93 = (v6284 * v6224)
   t94 = (v6291 ^ v6202)
   t95 = (v6313 ^ v6295)
   t96 = (v6315 | v6277)
   t97 = concat(extract<63:8>(v6246), ((v6340 == 1) ? 0x1 : 0x0))
   t98 = (v6113 ^ v6344)
   t99 = (v6346 * v6344)
  t100 = (v6357 >> 0x3c)
  t101 = (v6366 >> 0x20)
  t102 = (v6368 >> (zext<64>(extract<7:0>(v6359)) & 0x3f))
  t103 = (v6375 ^ v6353)
  t104 = (v6382 * v6344)
  t105 = concat(extract<63:8>(v6246), 0x0)
  t106 = (v6389 ^ v6202)
  t107 = concat(0x0, ((v6415 == 1) ? 0x1 : 0x0))
  t108 = concat(extract<63:8>(v6353), 0x1)
  t109 = concat(extract<63:8>(v6353), 0x0)
  t110 = concat(extract<63:8>(v6202), 0x1)
  t111 = (v6676 * v4634)
  t112 = (v7624 - v7626)
  t113 = (v7628 + 0xa11f1)
  t114 = (v7626 + v7646)
  t115 = (v7742 - v7749)
  t116 = (v7805 + v7757)
  t117 = (v7856 - v7848)
  t118 = (v7826 - v7848)
  t119 = (v7886 + v7878)
  t120 = (v7902 - v7848)
  t121 = (v7922 ^ v7920)
  t122 = (v7924 * v7920)
  t123 = (v7935 >> 0x3c)
  t124 = (v7944 >> 0x20)
  t125 = (v7946 >> (zext<64>(extract<7:0>(v7937)) & 0x3f))
  t126 = (v7953 ^ v7931)
  t127 = (v7960 * v7920)
  t128 = (v7967 ^ v6202)
  t129 = (v7971 - v7848)
  t130 = (v8014 + v8006)
  t131 = (v7646 + v5688)
  t132 = (v8056 + v8048)
  t133 = (v8091 & v8093)
  t134 = (v8095 + v8095)
  t135 = (v8110 + v8093)
  t136 = (v8112 - v8102)
  t137 = -(v8160)
  t138 = (v8196 & v8194)
  t139 = (v8120 & v8194)
  t140 = (v8212 >> 0x23)
  t141 = (v8221 >> 0x22)
  t142 = zext<?>(v8232)
  t143 = zext<?>(v8248)
  t144 = (v8122 & v8194)
  t145 = zext<?>(v8272)
  t146 = zext<?>(v8298)
  t147 = (v8299 << 0x23)
  t148 = (v8307 | v8257)
  t149 = (v8321 + v8177)
  t150 = (v8331 - v8323)
  t151 = (v8357 - v8341)
  t152 = -(v8349)
  t153 = (v8453 - v8455)
  t154 = -(v8223)
  t155 = (v8314 - v8223)
  t156 = (v8502 - v8498)
  t157 = (v8223 + v8522)
  t158 = -(v8522)
  t159 = zext<?>(v8564)
  t160 = zext<?>(v8572)
  t161 = zext<?>(v8587)
  t162 = zext<?>(v8590)
  t163 = zext<?>(v8598)
  t164 = (v8613 >> 0x1d)
  t165 = zext<?>(v8622)
  t166 = zext<?>(v8625)
  t167 = zext<?>(v8642)
  t168 = zext<?>(v8645)
  t169 = concat(0x0, (((~(v8679) & ~(v8683)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v8697)
  t171 = zext<?>(v8713)
  t172 = zext<?>(v8722)
  t173 = (v8714 << 0x1d)
  t174 = (v8562 >> 0x3a)
  t175 = concat(0x0, extract<7:0>(v8751))
  t176 = concat(extract<63:8>(v8626), 0x0)
  t177 = concat(0x6000000004, (((~(v8810) & ~(v8814)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v8881)
  t179 = zext<?>(v8890)
  t180 = concat(extract<63:8>(v8891), ((v8904 == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, ((((~(v8679) & ~(v8683)) == 1) ? 0x1 : 0x0) & ((v8904 == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, (((((~(v8679) & ~(v8683)) == 1) ? 0x1 : 0x0) & ((v8904 == 1) ? 0x1 : 0x0)) | (((~(v8810) & ~(v8814)) == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, ((((((~(v8679) & ~(v8683)) == 1) ? 0x1 : 0x0) & ((v8904 == 1) ? 0x1 : 0x0)) | (((~(v8810) & ~(v8814)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8751)))
  t184 = concat(0x0, (extract<7:0>(v8751) - ((((((~(v8679) & ~(v8683)) == 1) ? 0x1 : 0x0) & ((v8904 == 1) ? 0x1 : 0x0)) | (((~(v8810) & ~(v8814)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8751))))
  t185 = (v8954 & v8737)
  t186 = zext<?>(v8964)
  t187 = (v8965 << 0x3a)
  t188 = (v8956 | v8967)
  t189 = (v8981 - v8974)
  t190 = -(v9016)
  t191 = (v9235 - v8974)
  t192 = (v9268 - v9016)
  t193 = (v9272 - v9030)
  t194 = (v9270 + v9292)
  t195 = -(v9292)
  t196 = (v9373 + v5688)
  t197 = (v9528 + v8072)
  t198 = (v9710 * v9708)
  t199 = (v9716 >> 0x20)
  t200 = (v9725 >> 0x3c)
  t201 = (v9718 >> (zext<64>(extract<7:0>(v9727)) & 0x3f))
  t202 = (v9734 ^ v9712)
  t203 = (v9743 * v9708)
  t204 = (v9750 ^ v9704)
  t205 = (v9706 << 0x30)
  t206 = (v9761 | v9600)
  t207 = (v9775 * v9754)
  t208 = -(v9777)
  t209 = (v9793 * v9754)
  t210 = (v9799 ^ v9704)
  t211 = (v9801 ^ v9795)
  t212 = (v9815 * v9754)
  t213 = (v9821 - v9817)
  t214 = extract<63:56>(v2048)
  t215 = extract<55:48>(v2048)
  t216 = extract<47:40>(v2048)
  t217 = extract<39:32>(v2048)
  t218 = extract<31:24>(v2048)
  t219 = extract<23:16>(v2048)
  t220 = extract<15:8>(v2048)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2403)
  t278 = extract<55:48>(v2403)
  t279 = extract<47:40>(v2403)
  t280 = extract<39:32>(v2403)
  t281 = extract<31:24>(v2403)
  t282 = extract<23:16>(v2403)
  t283 = extract<15:8>(v2403)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2807)
  t299 = extract<55:48>(v2807)
  t300 = extract<47:40>(v2807)
  t301 = extract<39:32>(v2807)
  t302 = extract<31:24>(v2807)
  t303 = extract<23:16>(v2807)
  t304 = extract<15:8>(v2807)
  t305 = (extract<31:0>(v3174) + zext<?>(v3315))
  t306 = extract<63:56>(v3414)
  t307 = extract<55:48>(v3414)
  t308 = extract<47:40>(v3414)
  t309 = extract<39:32>(v3414)
  t310 = extract<31:24>(v3414)
  t311 = extract<23:16>(v3414)
  t312 = extract<15:8>(v3414)
  t313 = extract<63:56>(v3767)
  t314 = extract<55:48>(v3767)
  t315 = extract<47:40>(v3767)
  t316 = extract<39:32>(v3767)
  t317 = extract<31:24>(v3767)
  t318 = extract<23:16>(v3767)
  t319 = extract<15:8>(v3767)
  t320 = extract<63:56>(v3780)
  t321 = extract<55:48>(v3780)
  t322 = extract<47:40>(v3780)
  t323 = extract<39:32>(v3780)
  t324 = extract<31:24>(v3780)
  t325 = extract<23:16>(v3780)
  t326 = extract<15:8>(v3780)
  t327 = extract<63:56>(v3793)
  t328 = extract<55:48>(v3793)
  t329 = extract<47:40>(v3793)
  t330 = extract<39:32>(v3793)
  t331 = extract<31:24>(v3793)
  t332 = extract<23:16>(v3793)
  t333 = extract<15:8>(v3793)
  t334 = extract<63:56>(v3806)
  t335 = extract<55:48>(v3806)
  t336 = extract<47:40>(v3806)
  t337 = extract<39:32>(v3806)
  t338 = extract<31:24>(v3806)
  t339 = extract<23:16>(v3806)
  t340 = extract<15:8>(v3806)
  t341 = extract<63:56>(v3421)
  t342 = extract<55:48>(v3421)
  t343 = extract<47:40>(v3421)
  t344 = extract<39:32>(v3421)
  t345 = extract<31:24>(v3421)
  t346 = extract<23:16>(v3421)
  t347 = extract<15:8>(v3421)
  t348 = extract<63:56>(v4228)
  t349 = extract<55:48>(v4228)
  t350 = extract<47:40>(v4228)
  t351 = extract<39:32>(v4228)
  t352 = extract<31:24>(v4228)
  t353 = extract<23:16>(v4228)
  t354 = extract<15:8>(v4228)
  t355 = extract<31:0>(v4394)
  t356 = extract<63:56>(v4411)
  t357 = extract<55:48>(v4411)
  t358 = extract<47:40>(v4411)
  t359 = extract<39:32>(v4411)
  t360 = extract<31:24>(v4411)
  t361 = extract<23:16>(v4411)
  t362 = extract<15:8>(v4411)
  t363 = extract<63:56>(v4472)
  t364 = extract<55:48>(v4472)
  t365 = extract<47:40>(v4472)
  t366 = extract<39:32>(v4472)
  t367 = extract<31:24>(v4472)
  t368 = extract<23:16>(v4472)
  t369 = extract<15:8>(v4472)
  t370 = extract<63:56>(v4634)
  t371 = extract<55:48>(v4634)
  t372 = extract<47:40>(v4634)
  t373 = extract<39:32>(v4634)
  t374 = extract<31:24>(v4634)
  t375 = extract<23:16>(v4634)
  t376 = extract<15:8>(v4634)
  t377 = extract<63:56>(v4665)
  t378 = extract<55:48>(v4665)
  t379 = extract<47:40>(v4665)
  t380 = extract<39:32>(v4665)
  t381 = extract<31:24>(v4665)
  t382 = extract<23:16>(v4665)
  t383 = extract<15:8>(v4665)
  t384 = extract<63:56>(v4758)
  t385 = extract<55:48>(v4758)
  t386 = extract<47:40>(v4758)
  t387 = extract<39:32>(v4758)
  t388 = extract<31:24>(v4758)
  t389 = extract<23:16>(v4758)
  t390 = extract<15:8>(v4758)
  t391 = extract<63:56>(v5039)
  t392 = extract<55:48>(v5039)
  t393 = extract<47:40>(v5039)
  t394 = extract<39:32>(v5039)
  t395 = extract<31:24>(v5039)
  t396 = extract<23:16>(v5039)
  t397 = extract<15:8>(v5039)
  t398 = (v5328 - v5335)
  t399 = (extract<31:0>(v5347) & extract<31:0>(v5275))
  t400 = extract<63:56>(v5357)
  t401 = extract<55:48>(v5357)
  t402 = extract<47:40>(v5357)
  t403 = extract<39:32>(v5357)
  t404 = extract<31:24>(v5357)
  t405 = extract<23:16>(v5357)
  t406 = extract<15:8>(v5357)
  t407 = extract<63:56>(v5688)
  t408 = extract<55:48>(v5688)
  t409 = extract<47:40>(v5688)
  t410 = extract<39:32>(v5688)
  t411 = extract<31:24>(v5688)
  t412 = extract<23:16>(v5688)
  t413 = extract<15:8>(v5688)
  t414 = extract<63:56>(v6113)
  t415 = extract<55:48>(v6113)
  t416 = extract<47:40>(v6113)
  t417 = extract<39:32>(v6113)
  t418 = extract<31:24>(v6113)
  t419 = extract<23:16>(v6113)
  t420 = extract<15:8>(v6113)
  t421 = extract<63:56>(v6202)
  t422 = extract<55:48>(v6202)
  t423 = extract<47:40>(v6202)
  t424 = extract<39:32>(v6202)
  t425 = extract<31:24>(v6202)
  t426 = extract<23:16>(v6202)
  t427 = extract<15:8>(v6202)
  t428 = (v6400 - v6407)
  t429 = extract<63:56>(v6701)
  t430 = extract<55:48>(v6701)
  t431 = extract<47:40>(v6701)
  t432 = extract<39:32>(v6701)
  t433 = extract<31:24>(v6701)
  t434 = extract<23:16>(v6701)
  t435 = extract<15:8>(v6701)
  t436 = extract<63:56>(v6716)
  t437 = extract<55:48>(v6716)
  t438 = extract<47:40>(v6716)
  t439 = extract<39:32>(v6716)
  t440 = extract<31:24>(v6716)
  t441 = extract<23:16>(v6716)
  t442 = extract<15:8>(v6716)
  t443 = extract<63:56>(v6729)
  t444 = extract<55:48>(v6729)
  t445 = extract<47:40>(v6729)
  t446 = extract<39:32>(v6729)
  t447 = extract<31:24>(v6729)
  t448 = extract<23:16>(v6729)
  t449 = extract<15:8>(v6729)
  t450 = extract<63:56>(v6742)
  t451 = extract<55:48>(v6742)
  t452 = extract<47:40>(v6742)
  t453 = extract<39:32>(v6742)
  t454 = extract<31:24>(v6742)
  t455 = extract<23:16>(v6742)
  t456 = extract<15:8>(v6742)
  t457 = extract<63:56>(v6757)
  t458 = extract<55:48>(v6757)
  t459 = extract<47:40>(v6757)
  t460 = extract<39:32>(v6757)
  t461 = extract<31:24>(v6757)
  t462 = extract<23:16>(v6757)
  t463 = extract<15:8>(v6757)
  t464 = extract<63:56>(v6770)
  t465 = extract<55:48>(v6770)
  t466 = extract<47:40>(v6770)
  t467 = extract<39:32>(v6770)
  t468 = extract<31:24>(v6770)
  t469 = extract<23:16>(v6770)
  t470 = extract<15:8>(v6770)
  t471 = extract<63:56>(v6783)
  t472 = extract<55:48>(v6783)
  t473 = extract<47:40>(v6783)
  t474 = extract<39:32>(v6783)
  t475 = extract<31:24>(v6783)
  t476 = extract<23:16>(v6783)
  t477 = extract<15:8>(v6783)
  t478 = extract<63:56>(v8072)
  t479 = extract<55:48>(v8072)
  t480 = extract<47:40>(v8072)
  t481 = extract<39:32>(v8072)
  t482 = extract<31:24>(v8072)
  t483 = extract<23:16>(v8072)
  t484 = extract<15:8>(v8072)
  t485 = (extract<31:0>(v8225) & 0x1c1548c9)
  t486 = (v8205 - v8198)
  t487 = (extract<31:0>(v8214) + zext<?>(v8242))
  t488 = (v8205 - v8257)
  t489 = (v8248 - (v8232 + zext<?>(v8266)))
  t490 = (v8272 + 0xe0aa464)
  t491 = extract<63:56>(v8469)
  t492 = extract<55:48>(v8469)
  t493 = extract<47:40>(v8469)
  t494 = extract<39:32>(v8469)
  t495 = extract<31:24>(v8469)
  t496 = extract<23:16>(v8469)
  t497 = extract<15:8>(v8469)
  t498 = extract<31:0>(v8562)
  t499 = (v8587 & 0x1fffffff)
  t500 = (v8572 & 0x1fffffff)
  t501 = extract<31:0>(v8615)
  t502 = (v8622 & 0x1fffffff)
  t503 = -(v8598)
  t504 = (v8642 & 0x1fffffff)
  t505 = -(extract<31:0>(v8685))
  t506 = (0x1fffffff & v8713)
  t507 = (v8722 - v8697)
  t508 = extract<63:56>(v8818)
  t509 = extract<55:48>(v8818)
  t510 = extract<47:40>(v8818)
  t511 = extract<39:32>(v8818)
  t512 = extract<31:24>(v8818)
  t513 = extract<23:16>(v8818)
  t514 = extract<15:8>(v8818)
  t515 = extract<63:56>(v8445)
  t516 = extract<55:48>(v8445)
  t517 = extract<47:40>(v8445)
  t518 = extract<39:32>(v8445)
  t519 = extract<31:24>(v8445)
  t520 = extract<23:16>(v8445)
  t521 = extract<15:8>(v8445)
  t522 = extract<63:56>(v8842)
  t523 = extract<55:48>(v8842)
  t524 = extract<47:40>(v8842)
  t525 = extract<39:32>(v8842)
  t526 = extract<31:24>(v8842)
  t527 = extract<23:16>(v8842)
  t528 = extract<15:8>(v8842)
  t529 = extract<63:56>(v8550)
  t530 = extract<55:48>(v8550)
  t531 = extract<47:40>(v8550)
  t532 = extract<39:32>(v8550)
  t533 = extract<31:24>(v8550)
  t534 = extract<23:16>(v8550)
  t535 = extract<15:8>(v8550)
  t536 = (v8645 + extract<31:0>(v8685))
  t537 = -(v8881)
  t538 = (v8890 & 0x1fffffff)
  t539 = (extract<7:0>(v8751) - ((((((~(v8679) & ~(v8683)) == 1) ? 0x1 : 0x0) & ((v8904 == 1) ? 0x1 : 0x0)) | (((~(v8810) & ~(v8814)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8751)))
  t540 = zext<?>(v8963)
  t541 = extract<63:56>(v8997)
  t542 = extract<55:48>(v8997)
  t543 = extract<47:40>(v8997)
  t544 = extract<39:32>(v8997)
  t545 = extract<31:24>(v8997)
  t546 = extract<23:16>(v8997)
  t547 = extract<15:8>(v8997)
  t548 = extract<63:56>(v9222)
  t549 = extract<55:48>(v9222)
  t550 = extract<47:40>(v9222)
  t551 = extract<39:32>(v9222)
  t552 = extract<31:24>(v9222)
  t553 = extract<23:16>(v9222)
  t554 = extract<15:8>(v9222)
  t555 = extract<63:56>(v9249)
  t556 = extract<55:48>(v9249)
  t557 = extract<47:40>(v9249)
  t558 = extract<39:32>(v9249)
  t559 = extract<31:24>(v9249)
  t560 = extract<23:16>(v9249)
  t561 = extract<15:8>(v9249)
  t562 = extract<63:56>(v9320)
  t563 = extract<55:48>(v9320)
  t564 = extract<47:40>(v9320)
  t565 = extract<39:32>(v9320)
  t566 = extract<31:24>(v9320)
  t567 = extract<23:16>(v9320)
  t568 = extract<15:8>(v9320)
  t569 = extract<63:56>(v9381)
  t570 = extract<55:48>(v9381)
  t571 = extract<47:40>(v9381)
  t572 = extract<39:32>(v9381)
  t573 = extract<31:24>(v9381)
  t574 = extract<23:16>(v9381)
  t575 = extract<15:8>(v9381)
  t576 = extract<63:56>(v9582)
  t577 = extract<55:48>(v9582)
  t578 = extract<47:40>(v9582)
  t579 = extract<39:32>(v9582)
  t580 = extract<31:24>(v9582)
  t581 = extract<23:16>(v9582)
  t582 = extract<15:8>(v9582)
  t583 = extract<63:56>(v9590)
  t584 = extract<55:48>(v9590)
  t585 = extract<47:40>(v9590)
  t586 = extract<39:32>(v9590)
  t587 = extract<31:24>(v9590)
  t588 = extract<23:16>(v9590)
  t589 = extract<15:8>(v9590)
  t590 = extract<63:56>(v9622)
  t591 = extract<55:48>(v9622)
  t592 = extract<47:40>(v9622)
  t593 = extract<39:32>(v9622)
  t594 = extract<31:24>(v9622)
  t595 = extract<23:16>(v9622)
  t596 = extract<15:8>(v9622)
  t597 = extract<63:56>(v9620)
  t598 = extract<55:48>(v9620)
  t599 = extract<47:40>(v9620)
  t600 = extract<39:32>(v9620)
  t601 = extract<31:24>(v9620)
  t602 = extract<23:16>(v9620)
  t603 = extract<15:8>(v9620)
  t604 = extract<7:0>(v9768)
  t605 = (0x2 * extract<7:0>(v9768))
  t606 = (0x3 * extract<7:0>(v9768))
  t607 = (0x4 * extract<7:0>(v9768))
  t608 = (0x5 * extract<7:0>(v9768))
  t609 = (0x6 * extract<7:0>(v9768))
  t610 = (0x7 * extract<7:0>(v9768))
  t611 = (0x8 * extract<7:0>(v9768))
  t612 = (0x9 * extract<7:0>(v9768))
  t613 = (0xa * extract<7:0>(v9768))
  t614 = (0xb * extract<7:0>(v9768))
  t615 = (0xc * extract<7:0>(v9768))
  t616 = (0xd * extract<7:0>(v9768))
  t617 = (0xe * extract<7:0>(v9768))
  t618 = (0xf * extract<7:0>(v9768))
  t619 = (0x10 * extract<7:0>(v9768))
  t620 = (0x11 * extract<7:0>(v9768))
  t621 = (0x12 * extract<7:0>(v9768))
  t622 = (0x13 * extract<7:0>(v9768))
  t623 = (0x14 * extract<7:0>(v9768))
  t624 = (0x15 * extract<7:0>(v9768))
  t625 = (0x16 * extract<7:0>(v9768))
  t626 = (0x17 * extract<7:0>(v9768))
  t627 = (0x18 * extract<7:0>(v9768))
  t628 = (0x19 * extract<7:0>(v9768))
  t629 = (0x1a * extract<7:0>(v9768))
  t630 = (0x1b * extract<7:0>(v9768))
  t631 = (0x1c * extract<7:0>(v9768))
  t632 = (0x1d * extract<7:0>(v9768))
  t633 = (0x1e * extract<7:0>(v9768))
  t634 = (0x1f * extract<7:0>(v9768))
  t635 = (0x20 * extract<7:0>(v9768))
  t636 = (0x21 * extract<7:0>(v9768))
  t637 = (0x22 * extract<7:0>(v9768))
  t638 = (0x23 * extract<7:0>(v9768))
  t639 = (0x24 * extract<7:0>(v9768))
  t640 = (0x25 * extract<7:0>(v9768))
  t641 = (0x26 * extract<7:0>(v9768))
  t642 = (0x27 * extract<7:0>(v9768))
  t643 = (0x28 * extract<7:0>(v9768))
  t644 = (0x29 * extract<7:0>(v9768))
  t645 = (0x2a * extract<7:0>(v9768))
  t646 = (0x2b * extract<7:0>(v9768))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418ccdf1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141faf628: mov rbp, rsp
    rbp = v2770;

    // 0x141faf632: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141faf63e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141faf646: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141faf64e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141faf6af: mov rdi, r8
    rdi = v2807;

    // 0x141faf6b6: mov rdx, r8
    rdx = v2807;

    // 0x141faf6b9: and rdx, rcx
    rdx = t1;

    // 0x141faf6bc: mov rax, rsi
    rax = v2805;

    // 0x141faf6c2: mov r8, rsi
    r8 = v2805;

    // 0x141faf6c5: mov r15, rsi
    r15 = v2805;

    // 0x141faf6d3: mov rsi, rdi
    rsi = v2916;

    // 0x141faf6d6: shr rsi, 0x16
    rsi = t2;

    // 0x141faf6da: and rsi, rcx
    rsi = t3;

    // 0x141faf6e5: mov r13, rdx
    r13 = v2931;

    // 0x141faf6f0: mov rcx, r13
    rcx = v3009;

    // 0x141faf6f7: add rcx, rdx
    rcx = v3005;

    // 0x141faf6fa: mov rdi, rsi
    rdi = v2985;

    // 0x141faf701: mov rbx, rdi
    rbx = v3032;

    // 0x141faf708: add rbx, rcx
    rbx = v3022;

    // 0x141faf71b: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141faf727: mov r12, rbx
    r12 = v3045;

    // 0x141faf72a: lea r10, [rbx + r14]
    r10 = v3069;

    // 0x141faf731: add rbx, rbx
    rbx = v3086;

    // 0x141faf734: mov r11, r10
    r11 = v3084;

    // 0x141faf737: sub r10, rbx
    r10 = v3084;

    // 0x141faf73e: mov r8, qword ptr [rbp - 0x10]
    r8 = v2807;

    // 0x141faf742: shr r8, 0x2c
    r8 = t4;

    // 0x141faf74e: mov rax, qword ptr [rbp - 0x20]
    rax = v2895;

    // 0x141faf768: and r11, rax
    r11 = t5;

    // 0x141faf76b: mov r8, r14
    r8 = v3069;

    // 0x141faf76e: shr r8, 0x22
    r8 = t6;

    // 0x141faf772: mov rbx, r9
    rbx = v3062;

    // 0x141faf7a6: shr r14, 0x21
    r14 = t7;

    // 0x141faf7b3: adc ebx, r8d
    rbx = t8;

    // 0x141faf7b6: add ebx, ecx
    rbx = t8;

    // 0x141faf7c2: and r10, rax
    r10 = t9;

    // 0x141faf7c5: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x141faf7d1: sbb ebx, r9d
    rbx = t8;

    // 0x141faf7de: mov rdx, r13
    rdx = v3349;

    // 0x141faf7e8: mov rcx, rdx
    rcx = v3378;

    // 0x141faf7ef: mov rdi, rdx
    rdi = v3378;

    // 0x141faf7f9: shl rbx, 0x22
    rbx = t10;

    // 0x141faf7fd: or rbx, r10
    rbx = t11;

    // 0x141faf800: mov r10, rbx
    r10 = v3414;

    // 0x141faf818: mov rsi, r13
    rsi = v3349;

    // 0x141faf822: mov rcx, rsi
    rcx = v3456;

    // 0x141faf829: mov rax, rsi
    rax = v3456;

    // 0x141faf847: mov r9, r13
    r9 = v3349;

    // 0x141faf851: mov rcx, r9
    rcx = v3514;

    // 0x141faf858: mov rsi, r9
    rsi = v3514;

    // 0x141faf883: mov r8, r13
    r8 = v3349;

    // 0x141faf88d: mov rcx, r8
    rcx = v3582;

    // 0x141faf894: mov r9, r8
    r9 = v3582;

    // 0x141faf8b2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2809;

    // 0x141faf8cd: add rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141faf8fc: mov r8, r13
    r8 = v3349;

    // 0x141faf906: mov rcx, r8
    rcx = v3721;

    // 0x141faf90d: mov r9, r8
    r9 = v3721;

    // 0x141faf917: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141faf91f: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x141faf924: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x141faf929: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141faf932: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141faf93e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141faf94a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141faf95a: mov r11, qword ptr [rbp - 0x20]
    r11 = v3141;

    // 0x141faf98a: mov r8, r13
    r8 = v3349;

    // 0x141faf994: mov rcx, r8
    rcx = v3882;

    // 0x141faf99b: mov rax, r8
    rax = v3882;

    // 0x141faf9bd: mov rdi, r13
    rdi = v3349;

    // 0x141faf9c7: mov rcx, rdi
    rcx = v3944;

    // 0x141faf9ce: mov rdx, rdi
    rdx = v3944;

    // 0x141faf9ec: mov rdi, r13
    rdi = v3349;

    // 0x141faf9f6: mov rcx, rdi
    rcx = v4002;

    // 0x141faf9fd: mov r8, rdi
    r8 = v4002;

    // 0x141fafa38: mov rdi, r13
    rdi = v3349;

    // 0x141fafa42: mov rcx, rdi
    rcx = v4085;

    // 0x141fafa49: mov r8, rdi
    r8 = v4085;

    // 0x141fafa74: mov r9, r11
    r9 = v4141;

    // 0x141fafa77: sub r9, r10
    r9 = v4143;

    // 0x141fafa94: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2809;

    // 0x141fafaa0: sub r14, r13
    r14 = t12;

    // 0x141fafaa9: or rdx, rdi
    rdx = v4210;

    // 0x141fafaac: imul r14, rdx
    r14 = v4200;

    // 0x141fafab0: add r14, r13
    r14 = t13;

    // 0x141fafab3: mov r8, r13
    r8 = v3349;

    // 0x141fafac7: mov rcx, r8
    rcx = v4247;

    // 0x141faface: mov r13, r8
    r13 = v4247;

    // 0x141fafaec: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3750;

    // 0x141fafaf3: lea r8, [r10 + rcx]
    r8 = v4296;

    // 0x141fafafa: sub r13, r10
    r13 = v4287;

    // 0x141fafafd: sub r13, r9
    r13 = v4316;

    // 0x141fafb0d: add r9, r8
    r9 = v4306;

    // 0x141fafb21: add rcx, r10
    rcx = v4352;

    // 0x141fafb2d: mov r14, qword ptr [rbp - 0x48]
    r14 = v3793;

    // 0x141fafb31: mov r9d, r14d
    r9 = t14;

    // 0x141fafb34: sub r15, r9
    r15 = t15;

    // 0x141fafb37: imul r15, rdx
    r15 = v4399;

    // 0x141fafb3b: add r15, r9
    r15 = t16;

    // 0x141fafb47: mov r10, qword ptr [rbp - 0x50]
    r10 = v3780;

    // 0x141fafb4b: sub r10, rsi
    r10 = t17;

    // 0x141fafb58: add r9, r10
    r9 = t18;

    // 0x141fafb68: imul r9, rdx
    r9 = v4450;

    // 0x141fafb6c: add r10, r9
    r10 = t19;

    // 0x141fafb81: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2805;

    // 0x141fafb85: mov r9, rbx
    r9 = v4493;

    // 0x141fafb8c: add r9, qword ptr [rbp - 0x58]
    r9 = v3414;

    // 0x141fafba5: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3635;

    // 0x141fafbad: add r10, r9
    r10 = v4528;

    // 0x141fafbb0: sub rsi, r9
    rsi = v4522;

    // 0x141fafbb7: add rsi, r10
    rsi = v4532;

    // 0x141fafbd7: add rsi, r11
    rsi = v4583;

    // 0x141fafbef: or rdi, rbx
    rdi = v4526;

    // 0x141fafc0a: add rdi, r10
    rdi = v4624;

    // 0x141fafc0d: imul rdi, r14
    rdi = t20;

    // 0x141fafc19: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3767;

    // 0x141fafc1d: mov r10, qword ptr [rbp - 0x60]
    r10 = v3806;

    // 0x141fafc21: sub r10, rdi
    r10 = t21;

    // 0x141fafc24: imul r10, rdx
    r10 = v4653;

    // 0x141fafc28: add r10, rdi
    r10 = t22;

    // 0x141fafc40: add rdx, r9
    rdx = v4686;

    // 0x141fafc53: add rsi, qword ptr [rbp - 0x10]
    rsi = v3659;

    // 0x141fafc6e: pop rbp
    rbp = v2057;

    // 0x1422cdbbc: mov rbp, rsp
    rbp = v4763;

    // 0x1422cdbc6: mov rsi, qword ptr [r12 + 8]
    rsi = v4228;

    // 0x1422cdbcb: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422cdbd7: mov r13, qword ptr [r12 + 0x198]
    r13 = v4694;

    // 0x1422cdc2a: mov rbx, rdi
    rbx = v4870;

    // 0x1422cdc64: add r8, rax
    r8 = v4811;

    // 0x1422cdc8b: mov rax, rsi
    rax = v4785;

    // 0x1422cdc8e: mov rdi, rsi
    rdi = v4785;

    // 0x1422cdc91: xor rdi, rdx
    rdi = t23;

    // 0x1422cdc94: imul rdi, rdx
    rdi = t24;

    // 0x1422cdc98: mov rcx, rdi
    rcx = v5006;

    // 0x1422cdc9b: shr rcx, 0x3c
    rcx = t25;

    // 0x1422cdc9f: mov rsi, rdi
    rsi = v5006;

    // 0x1422cdca2: shr rsi, 0x20
    rsi = t26;

    // 0x1422cdca6: shr rsi, cl
    rsi = t27;

    // 0x1422cdcb3: mov r9, rax
    r9 = v4995;

    // 0x1422cdcb6: mov r10, rax
    r10 = v4995;

    // 0x1422cdcb9: xor r9, r8
    r9 = t28;

    // 0x1422cdcbc: imul r9, r8
    r9 = t29;

    // 0x1422cdcc0: mov rcx, r9
    rcx = v5048;

    // 0x1422cdcc3: shr rcx, 0x3c
    rcx = t30;

    // 0x1422cdcc7: mov rax, r9
    rax = v5048;

    // 0x1422cdcca: shr rax, 0x20
    rax = t31;

    // 0x1422cdcce: shr rax, cl
    rax = t32;

    // 0x1422cdcd1: xor rsi, rdi
    rsi = t33;

    // 0x1422cdcd4: imul rsi, rdx
    rsi = t34;

    // 0x1422cdcd8: xor rax, r9
    rax = t35;

    // 0x1422cdcdb: imul rax, r8
    rax = t36;

    // 0x1422cdcdf: xor rsi, rax
    rsi = t37;

    // 0x1422cdcec: add rdx, rsi
    rdx = t38;

    // 0x1422cdcf9: mov rdi, r10
    rdi = v5039;

    // 0x1422cdcfc: xor rdi, rsi
    rdi = t39;

    // 0x1422cdcff: imul rdi, rsi
    rdi = t40;

    // 0x1422cdd03: mov rcx, rdi
    rcx = v5127;

    // 0x1422cdd06: shr rcx, 0x3c
    rcx = t41;

    // 0x1422cdd0a: mov r8, rdi
    r8 = v5127;

    // 0x1422cdd0d: shr r8, 0x20
    r8 = t42;

    // 0x1422cdd11: shr r8, cl
    r8 = t43;

    // 0x1422cdd14: xor r8, rdi
    r8 = t44;

    // 0x1422cdd17: imul r8, rsi
    r8 = t45;

    // 0x1422cdd1b: xor r8, rax
    r8 = t46;

    // 0x1422cdd28: xor rdi, r8
    rdi = t47;

    // 0x1422cdd35: mov r8, r10
    r8 = v5039;

    // 0x1422cdd3f: xor r8, rsi
    r8 = t48;

    // 0x1422cdd42: imul r8, rsi
    r8 = t49;

    // 0x1422cdd46: mov rcx, r8
    rcx = v5205;

    // 0x1422cdd49: shr rcx, 0x3c
    rcx = t50;

    // 0x1422cdd4d: mov r9, r8
    r9 = v5205;

    // 0x1422cdd50: shr r9, 0x20
    r9 = t51;

    // 0x1422cdd54: shr r9, cl
    r9 = t52;

    // 0x1422cdd57: xor r9, r8
    r9 = t53;

    // 0x1422cdd5a: imul r9, rsi
    r9 = t54;

    // 0x1422cdd5e: xor r9, rax
    r9 = t55;

    // 0x1422cdd6b: xor rcx, r9
    rcx = t56;

    // 0x1422cdd70: or rcx, rdi
    rcx = t57;

    // 0x1422cdd73: sete sil
    rsi = t58;

    // 0x1422cdd81: mov r8, r10
    r8 = v5039;

    // 0x1422cdd84: xor r8, rdi
    r8 = t59;

    // 0x1422cdd87: imul r8, rdi
    r8 = t60;

    // 0x1422cdd8b: mov rcx, r8
    rcx = v5288;

    // 0x1422cdd8e: shr rcx, 0x3c
    rcx = t61;

    // 0x1422cdd92: mov r9, r8
    r9 = v5288;

    // 0x1422cdd95: shr r9, 0x20
    r9 = t62;

    // 0x1422cdd99: shr r9, cl
    r9 = t63;

    // 0x1422cdd9c: xor r9, r8
    r9 = t64;

    // 0x1422cdd9f: imul r9, rdi
    r9 = t65;

    // 0x1422cdda3: xor r9, rax
    r9 = t66;

    // 0x1422cddb8: sete al
    rax = t67;

    // 0x1422cddbb: and eax, esi
    rax = t68;

    // 0x1422cddbd: imul rax, rdx
    rax = t69;

    // 0x1422cddc1: mov r9, rax
    r9 = v5357;

    // 0x1422cddcb: mov r15, qword ptr [r12 + 0xf0]
    r15 = v4552;

    // 0x1422cddf5: mov rsi, rax
    rsi = v5385;

    // 0x1422cddf8: mov r8, rax
    r8 = v5385;

    // 0x1422cddfb: xor rsi, rdx
    rsi = v5400;

    // 0x1422cde02: mov rcx, rsi
    rcx = v5413;

    // 0x1422cde09: mov rax, rsi
    rax = v5413;

    // 0x1422cde20: mov rdi, r8
    rdi = v5404;

    // 0x1422cde23: mov r10, r8
    r10 = v5404;

    // 0x1422cde26: xor rdi, rsi
    rdi = v5449;

    // 0x1422cde2d: mov rcx, rdi
    rcx = v5462;

    // 0x1422cde34: mov r8, rdi
    r8 = v5462;

    // 0x1422cde5a: mov rsi, r10
    rsi = v5453;

    // 0x1422cde5d: xor rsi, rdx
    rsi = v5513;

    // 0x1422cde64: mov rcx, rsi
    rcx = v5535;

    // 0x1422cde6b: mov rdi, rsi
    rdi = v5535;

    // 0x1422cdeae: mov rdx, r10
    rdx = v5453;

    // 0x1422cdeb1: xor rdx, rax
    rdx = v5622;

    // 0x1422cdeb8: mov rcx, rdx
    rcx = v5633;

    // 0x1422cdebf: mov rdi, rdx
    rdi = v5633;

    // 0x1422cded0: mov rsi, r12
    rsi = v3347;

    // 0x1422cdeda: mov rax, qword ptr [r12]
    rax = v4364;

    // 0x1422cdede: add rax, r9
    rax = t70;

    // 0x1422cdf20: mov rdi, rax
    rdi = v5763;

    // 0x1422cdf23: mov r9, rax
    r9 = v5763;

    // 0x1422cdf26: xor rdi, rdx
    rdi = v5767;

    // 0x1422cdf2d: mov rcx, rdi
    rcx = v5780;

    // 0x1422cdf34: mov rax, rdi
    rax = v5780;

    // 0x1422cdf3b: shr rax, cl
    rax = v5795;

    // 0x1422cdf4b: mov r8, r9
    r8 = v5771;

    // 0x1422cdf4e: mov r10, r9
    r10 = v5771;

    // 0x1422cdf51: xor r8, rdi
    r8 = v5816;

    // 0x1422cdf58: mov rcx, r8
    rcx = v5829;

    // 0x1422cdf5f: mov r9, r8
    r9 = v5829;

    // 0x1422cdf81: mov rdi, r10
    rdi = v5820;

    // 0x1422cdf8b: xor rdi, rdx
    rdi = v5880;

    // 0x1422cdf92: mov rcx, rdi
    rcx = v5902;

    // 0x1422cdf99: mov r8, rdi
    r8 = v5902;

    // 0x1422cdfa0: shr r8, cl
    r8 = v5917;

    // 0x1422cdfd1: mov rdx, rbx
    rdx = v4872;

    // 0x1422cdfdd: mov rax, r12
    rax = v5933;

    // 0x1422cdff0: mov rdi, r10
    rdi = v5820;

    // 0x1422cdff3: xor rdi, rax
    rdi = v6015;

    // 0x1422cdffa: mov rcx, rdi
    rcx = v6026;

    // 0x1422ce001: mov r10, rdi
    r10 = v6026;

    // 0x1422ce035: mov rsi, qword ptr [rsi + 0x158]
    rsi = v2059;

    // 0x1422ce046: mov r10, rsi
    r10 = v6113;

    // 0x1422ce049: xor r10, rdi
    r10 = t71;

    // 0x1422ce04c: imul r10, rdi
    r10 = t72;

    // 0x1422ce050: mov rcx, r10
    rcx = v6126;

    // 0x1422ce053: shr rcx, 0x3c
    rcx = t73;

    // 0x1422ce057: mov rdx, r10
    rdx = v6126;

    // 0x1422ce05a: shr rdx, 0x20
    rdx = t74;

    // 0x1422ce05e: shr rdx, cl
    rdx = t75;

    // 0x1422ce061: xor rdx, r10
    rdx = t76;

    // 0x1422ce06e: mov r15, rsi
    r15 = v6113;

    // 0x1422ce071: xor r15, rbx
    r15 = t77;

    // 0x1422ce074: imul r15, rbx
    r15 = t78;

    // 0x1422ce078: mov rcx, r15
    rcx = v6173;

    // 0x1422ce07b: shr rcx, 0x3c
    rcx = t79;

    // 0x1422ce07f: mov r10, r15
    r10 = v6173;

    // 0x1422ce082: shr r10, 0x20
    r10 = t80;

    // 0x1422ce086: shr r10, cl
    r10 = t81;

    // 0x1422ce089: imul rdx, rdi
    rdx = t82;

    // 0x1422ce08d: xor r10, r15
    r10 = t83;

    // 0x1422ce090: imul r10, rbx
    r10 = t84;

    // 0x1422ce094: xor r10, rdx
    r10 = t85;

    // 0x1422ce0a1: mov rbx, rsi
    rbx = v6113;

    // 0x1422ce0a8: xor rbx, rdi
    rbx = t86;

    // 0x1422ce0ab: imul rbx, rdi
    rbx = t87;

    // 0x1422ce0af: mov rcx, rbx
    rcx = v6246;

    // 0x1422ce0b2: shr rcx, 0x3c
    rcx = t88;

    // 0x1422ce0b6: mov r15, rbx
    r15 = v6246;

    // 0x1422ce0b9: shr r15, 0x20
    r15 = t89;

    // 0x1422ce0bd: shr r15, cl
    r15 = t90;

    // 0x1422ce0ca: xor rcx, r10
    rcx = t91;

    // 0x1422ce0cd: xor r15, rbx
    r15 = t92;

    // 0x1422ce0d0: imul r15, rdi
    r15 = t93;

    // 0x1422ce0d4: xor r15, rdx
    r15 = t94;

    // 0x1422ce0e8: xor r10, r15
    r10 = t95;

    // 0x1422ce0eb: mov rax, qword ptr [rbp - 0x28]
    rax = v4980;

    // 0x1422ce0f1: mov r8, r13
    r8 = v4800;

    // 0x1422ce0f7: or r10, rcx
    r10 = t96;

    // 0x1422ce0fa: sete bl
    rbx = t97;

    // 0x1422ce107: xor rsi, r10
    rsi = t98;

    // 0x1422ce10a: imul rsi, r10
    rsi = t99;

    // 0x1422ce10e: mov rcx, rsi
    rcx = v6353;

    // 0x1422ce111: shr rcx, 0x3c
    rcx = t100;

    // 0x1422ce115: mov r13, rsi
    r13 = v6353;

    // 0x1422ce118: shr r13, 0x20
    r13 = t101;

    // 0x1422ce11c: shr r13, cl
    r13 = t102;

    // 0x1422ce11f: xor r13, rsi
    r13 = t103;

    // 0x1422ce122: imul r13, r10
    r13 = t104;

    // 0x1422ce126: and bl, al
    rbx = t105;

    // 0x1422ce128: xor r13, rdx
    r13 = t106;

    // 0x1422ce13e: sete r10b
    r10 = t107;

    // 0x1422ce16b: setne sil
    rsi = t108;

    // 0x1422ce16f: or sil, al
    rsi = t108;

    // 0x1422ce172: and sil, bl
    rsi = t109;

    // 0x1422ce17d: mov rdi, r10
    rdi = v6423;

    // 0x1422ce180: or rdi, rbx
    rdi = v6511;

    // 0x1422ce183: mov r10, rdi
    r10 = v6526;

    // 0x1422ce18d: or r10, qword ptr [rbp - 0x40]
    r10 = v6095;

    // 0x1422ce19d: or r10, rax
    r10 = v6564;

    // 0x1422ce1a4: or r10, rsi
    r10 = v6584;

    // 0x1422ce1b1: mov dl, byte ptr [rbp - 0x18]
    rdx = t110;

    // 0x1422ce1c3: or rax, rdi
    rax = v6643;

    // 0x1422ce1d0: imul rcx, rax
    rcx = v6652;

    // 0x1422ce1f9: add rcx, rax
    rcx = v6674;

    // 0x1422ce1fc: mov rax, qword ptr [rbp - 0x98]
    rax = v3347;

    // 0x1422ce20f: imul rcx, qword ptr [rax + 0x100]
    rcx = t111;

    // 0x1422ce21e: mov rcx, qword ptr [rax + 0x30]
    rcx = v4411;

    // 0x1422ce226: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1422ce231: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x1422ce23f: mov rdi, qword ptr [rax + 0xc0]
    rdi = v2390;

    // 0x1422ce246: mov rcx, qword ptr [rax + 0xe8]
    rcx = v4472;

    // 0x1422ce254: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1422ce262: mov rcx, qword ptr [rax + 0x170]
    rcx = v4665;

    // 0x1422ce27a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4944;

    // 0x1422ce290: mov r14, r8
    r14 = v6326;

    // 0x1422ce29d: mov rcx, r8
    rcx = v6824;

    // 0x1422ce2a3: mov rdx, rcx
    rdx = v6828;

    // 0x1422ce2b6: mov r9, qword ptr [rbp - 0x68]
    r9 = v4927;

    // 0x1422ce2c5: add rax, rsi
    rax = v6862;

    // 0x1422ce2ea: mov r11, r14
    r11 = v6815;

    // 0x1422ce304: add rax, rdx
    rax = v6937;

    // 0x1422ce319: mov rdx, r8
    rdx = v6824;

    // 0x1422ce31c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4787;

    // 0x1422ce333: mov rsi, rcx
    rsi = v6972;

    // 0x1422ce343: imul rcx, qword ptr [rbp - 8]
    rcx = v7001;

    // 0x1422ce37b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4872;

    // 0x1422ce383: add rdx, rcx
    rdx = v7013;

    // 0x1422ce38d: sub rax, rcx
    rax = v7065;

    // 0x1422ce3d4: mov r10, qword ptr [rbp - 0x90]
    r10 = v5374;

    // 0x1422ce3db: mov rcx, r10
    rcx = v7169;

    // 0x1422ce3e1: mov rax, r10
    rax = v7169;

    // 0x1422ce3f2: mov rdi, r8
    rdi = v7196;

    // 0x1422ce400: add rdi, r12
    rdi = v7209;

    // 0x1422ce40a: mov r13, rsi
    r13 = v7221;

    // 0x1422ce411: add r13, rdi
    r13 = v7213;

    // 0x1422ce421: add r15, r15
    r15 = v7244;

    // 0x1422ce42e: add rdx, r13
    rdx = v7259;

    // 0x1422ce431: mov r11, rdx
    r11 = v7261;

    // 0x1422ce434: sub rdx, r15
    rdx = v7261;

    // 0x1422ce45f: mov r15, qword ptr [rbp - 0x28]
    r15 = v4980;

    // 0x1422ce48b: mov r10, r8
    r10 = v7370;

    // 0x1422ce4d9: add r9, rbx
    r9 = v7544;

    // 0x1422ce4dc: mov rax, r10
    rax = v7526;

    // 0x1422ce500: add rax, rcx
    rax = v7586;

    // 0x1422ce507: mov rsi, qword ptr [rbp - 8]
    rsi = v4891;

    // 0x1422ce51a: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5357;

    // 0x1422ce521: sub rax, rdx
    rax = t112;

    // 0x1422ce524: add rax, 0xa11f1
    rax = t113;

    // 0x1422ce52d: imul rax, rcx
    rax = v7636;

    // 0x1422ce531: mov r15, rcx
    r15 = v7644;

    // 0x1422ce54c: mov r11, qword ptr [rbp - 0x78]
    r11 = v5741;

    // 0x1422ce55d: mov r8, qword ptr [rbp - 0x58]
    r8 = v5453;

    // 0x1422ce561: xor r8, rdi
    r8 = v7691;

    // 0x1422ce568: mov rcx, r8
    rcx = v7702;

    // 0x1422ce56f: mov rsi, r8
    rsi = v7702;

    // 0x1422ce587: add rdx, rax
    rdx = t114;

    // 0x1422ce58a: sub rsi, rdx
    rsi = t115;

    // 0x1422ce597: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5820;

    // 0x1422ce59e: xor r10, rdi
    r10 = v7765;

    // 0x1422ce5a5: mov rcx, r10
    rcx = v7776;

    // 0x1422ce5ac: mov r8, r10
    r8 = v7776;

    // 0x1422ce5c0: add r12, rsi
    r12 = t116;

    // 0x1422ce5d9: add rdx, r12
    rdx = v7749;

    // 0x1422ce5e6: sub r9, rdx
    r9 = t117;

    // 0x1422ce5ee: sub r8, rdx
    r8 = t118;

    // 0x1422ce5f1: sub r8, r9
    r8 = v7870;

    // 0x1422ce5fe: add r10, r8
    r10 = t119;

    // 0x1422ce614: sub r8, rdx
    r8 = t120;

    // 0x1422ce617: sub r8, rsi
    r8 = v7904;

    // 0x1422ce624: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6113;

    // 0x1422ce628: xor rbx, rdi
    rbx = t121;

    // 0x1422ce62b: imul rbx, rdi
    rbx = t122;

    // 0x1422ce62f: mov rcx, rbx
    rcx = v7931;

    // 0x1422ce632: shr rcx, 0x3c
    rcx = t123;

    // 0x1422ce636: mov r13, rbx
    r13 = v7931;

    // 0x1422ce639: shr r13, 0x20
    r13 = t124;

    // 0x1422ce63d: shr r13, cl
    r13 = t125;

    // 0x1422ce640: xor r13, rbx
    r13 = t126;

    // 0x1422ce643: imul r13, rdi
    r13 = t127;

    // 0x1422ce647: xor r13, qword ptr [rbp - 0xd8]
    r13 = t128;

    // 0x1422ce64e: sub r13, rdx
    r13 = t129;

    // 0x1422ce651: sub r13, r9
    r13 = v7978;

    // 0x1422ce654: sub r13, r10
    r13 = v7986;

    // 0x1422ce65c: sub r13, r8
    r13 = v7994;

    // 0x1422ce669: add rcx, r13
    rcx = t130;

    // 0x1422ce66c: add rax, qword ptr [rbp - 0xa8]
    rax = t131;

    // 0x1422ce673: add rax, r12
    rax = v8024;

    // 0x1422ce676: add rax, rsi
    rax = v8032;

    // 0x1422ce679: add rax, r8
    rax = v8040;

    // 0x1422ce686: add rdx, rax
    rdx = t132;

    // 0x1422ce689: mov r14, qword ptr [rbp - 0x88]
    r14 = v6423;

    // 0x1422ce694: add rdx, rcx
    rdx = v8058;

    // 0x1422ce6a5: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6742;

    // 0x1422ce6ac: and rax, rdx
    rax = t133;

    // 0x1422ce6af: add rax, rax
    rax = t134;

    // 0x1422ce6bc: add r9, rdx
    r9 = t135;

    // 0x1422ce6bf: mov rsi, r9
    rsi = v8112;

    // 0x1422ce6c2: sub r9, rax
    r9 = t136;

    // 0x1422ce6c5: mov rax, qword ptr [rbp - 0x70]
    rax = v6913;

    // 0x1422ce6d1: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6891;

    // 0x1422ce6d8: mov rax, r12
    rax = v8149;

    // 0x1422ce6de: mov rbx, qword ptr [rbp - 0x138]
    rbx = v5039;

    // 0x1422ce6e5: sub rax, rbx
    rax = t137;

    // 0x1422ce6e8: or r11, r15
    r11 = v7650;

    // 0x1422ce6eb: imul rax, r11
    rax = v8162;

    // 0x1422ce6ef: mov r13, r11
    r13 = v8170;

    // 0x1422ce700: mov rdi, rdx
    rdi = v8093;

    // 0x1422ce703: and rdi, rcx
    rdi = t138;

    // 0x1422ce706: and rsi, rcx
    rsi = t139;

    // 0x1422ce709: mov r8, rdx
    r8 = v8093;

    // 0x1422ce70c: shr r8, 0x23
    r8 = t140;

    // 0x1422ce710: mov r10, rdx
    r10 = v8093;

    // 0x1422ce713: mov r11, rdx
    r11 = v8093;

    // 0x1422ce716: shr r10, 0x22
    r10 = t141;

    // 0x1422ce71a: and r10d, 0x1c1548c9
    r10 = t142;

    // 0x1422ce724: adc r8d, 0
    r8 = t143;

    // 0x1422ce728: and r9, rcx
    r9 = t144;

    // 0x1422ce72e: sbb r8d, r10d
    r8 = t145;

    // 0x1422ce731: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7079;

    // 0x1422ce738: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7346;

    // 0x1422ce73c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7594;

    // 0x1422ce744: add r8d, 0xe0aa464
    r8 = t146;

    // 0x1422ce74b: shl r8, 0x23
    r8 = t147;

    // 0x1422ce74f: or r8, r9
    r8 = t148;

    // 0x1422ce752: mov rcx, rbx
    rcx = v8160;

    // 0x1422ce755: add rcx, rax
    rcx = t149;

    // 0x1422ce758: mov rdx, r8
    rdx = v8314;

    // 0x1422ce75b: sub rdx, rcx
    rdx = t150;

    // 0x1422ce75e: mov rsi, rcx
    rsi = v8323;

    // 0x1422ce761: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6564;

    // 0x1422ce769: add rax, rdx
    rax = v8177;

    // 0x1422ce76c: mov rcx, r11
    rcx = v8223;

    // 0x1422ce76f: sub rcx, rsi
    rcx = t151;

    // 0x1422ce772: sub rcx, rdx
    rcx = v8359;

    // 0x1422ce775: add rdx, rsi
    rdx = v8341;

    // 0x1422ce778: neg rax
    rax = t152;

    // 0x1422ce77b: mov rsi, rax
    rsi = v8383;

    // 0x1422ce783: sub rcx, rsi
    rcx = v8367;

    // 0x1422ce786: sub rax, rsi
    rax = v8383;

    // 0x1422ce789: add rdx, rsi
    rdx = v8375;

    // 0x1422ce791: sub rax, rcx
    rax = v8405;

    // 0x1422ce794: add rdx, rcx
    rdx = v8413;

    // 0x1422ce79b: add rdx, rax
    rdx = v8433;

    // 0x1422ce79e: mov rax, qword ptr [rbp - 0x18]
    rax = v6716;

    // 0x1422ce7a2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6770;

    // 0x1422ce7a9: sub rax, rcx
    rax = t153;

    // 0x1422ce7b4: add rax, rcx
    rax = v8455;

    // 0x1422ce7bb: mov rax, qword ptr [rbp - 0x50]
    rax = v6800;

    // 0x1422ce7bf: sub rax, r11
    rax = t154;

    // 0x1422ce7c2: imul rax, r13
    rax = v8490;

    // 0x1422ce7c6: sub r8, r11
    r8 = t155;

    // 0x1422ce7c9: sub r8, rax
    r8 = t156;

    // 0x1422ce7d0: add r8, rax
    r8 = v8498;

    // 0x1422ce7d3: add r11, r8
    r11 = t157;

    // 0x1422ce7d6: neg r8
    r8 = t158;

    // 0x1422ce7de: add r8, r11
    r8 = v8530;

    // 0x1422ce7e1: mov r11, r12
    r11 = v8149;

    // 0x1422ce7e7: mov r15, qword ptr [rbp - 0x80]
    r15 = v6113;

    // 0x1422ce7eb: or eax, r15d
    rax = t159;

    // 0x1422ce7ee: lea r10d, [r12 + r15]
    r10 = t160;

    // 0x1422ce7f2: mov ecx, r10d
    rcx = t160;

    // 0x1422ce7fe: mov esi, r15d
    rsi = t161;

    // 0x1422ce801: and esi, r12d
    rsi = t162;

    // 0x1422ce804: and ecx, r12d
    rcx = t163;

    // 0x1422ce80a: mov rax, r15
    rax = v8562;

    // 0x1422ce80d: shr rax, 0x1d
    rax = t164;

    // 0x1422ce811: mov r13d, eax
    r13 = t165;

    // 0x1422ce814: and r13d, r12d
    r13 = t166;

    // 0x1422ce817: mov r9, r11
    r9 = v8558;

    // 0x1422ce81e: lea edi, [r9 + rax]
    rdi = t167;

    // 0x1422ce822: or eax, r9d
    rax = t168;

    // 0x1422ce832: seta r14b
    r14 = t169;

    // 0x1422ce836: add edi, ebx
    rdi = t167;

    // 0x1422ce838: mov ecx, edi
    rcx = t167;

    // 0x1422ce83a: and ecx, r12d
    rcx = t170;

    // 0x1422ce83f: sub edi, r14d
    rdi = t171;

    // 0x1422ce842: and r12d, edi
    r12 = t172;

    // 0x1422ce845: shl rdi, 0x1d
    rdi = t173;

    // 0x1422ce849: or r10, rdi
    r10 = v8730;

    // 0x1422ce850: shr r15, 0x3a
    r15 = t174;

    // 0x1422ce857: or dil, r15b
    rdi = t175;

    // 0x1422ce85d: seta r13b
    r13 = t176;

    // 0x1422ce878: mov r12, qword ptr [rbp - 0x98]
    r12 = v3347;

    // 0x1422ce87f: mov rcx, qword ptr [rbp - 8]
    rcx = v8072;

    // 0x1422ce88c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8469;

    // 0x1422ce895: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6686;

    // 0x1422ce8a9: seta cl
    rcx = t177;

    // 0x1422ce8ac: add eax, r14d
    rax = t178;

    // 0x1422ce8af: neg eax
    rax = t179;

    // 0x1422ce8b6: sete al
    rax = t180;

    // 0x1422ce8b9: add r11b, r15b
    r11 = t175;

    // 0x1422ce8bc: add r11b, bl
    r11 = t175;

    // 0x1422ce8bf: and r14b, al
    r14 = t181;

    // 0x1422ce8c2: or r14b, cl
    r14 = t182;

    // 0x1422ce8c5: add r14b, dil
    r14 = t183;

    // 0x1422ce8c8: sub r11b, r14b
    r11 = t184;

    // 0x1422ce8d5: and rax, r10
    rax = t185;

    // 0x1422ce8d8: movzx ecx, r11b
    rcx = t186;

    // 0x1422ce8dc: shl rcx, 0x3a
    rcx = t187;

    // 0x1422ce8e0: or rax, rcx
    rax = t188;

    // 0x1422ce8e3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6757;

    // 0x1422ce8ea: sub rcx, rax
    rcx = t189;

    // 0x1422ce8ed: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6586;

    // 0x1422ce8f8: add rcx, rax
    rcx = v8974;

    // 0x1422ce903: mov r13, qword ptr [rbp - 0x118]
    r13 = v6783;

    // 0x1422ce90a: mov r10, qword ptr [rbp - 0x68]
    r10 = v6955;

    // 0x1422ce90e: sub r10, r13
    r10 = t190;

    // 0x1422ce911: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8170;

    // 0x1422ce915: imul r10, rcx
    r10 = v9020;

    // 0x1422ce919: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5374;

    // 0x1422ce94a: mov r11, qword ptr [rbp - 0x70]
    r11 = v6913;

    // 0x1422ce95e: mov rcx, rdx
    rcx = v9048;

    // 0x1422ce961: sub rcx, rdi
    rcx = v9073;

    // 0x1422ce964: add rsi, rcx
    rsi = v9065;

    // 0x1422ce967: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6564;

    // 0x1422ce97d: sub rdx, rsi
    rdx = v9048;

    // 0x1422ce980: add rcx, rdx
    rcx = v9103;

    // 0x1422ce983: mov r14, qword ptr [rbp - 0x40]
    r14 = v6095;

    // 0x1422ce98b: sub rdx, rcx
    rdx = v9103;

    // 0x1422ce98e: mov r9, rcx
    r9 = v9121;

    // 0x1422ce991: mov rcx, rdx
    rcx = v9125;

    // 0x1422ce994: sub rcx, rdi
    rcx = v9135;

    // 0x1422ce997: add rcx, qword ptr [rbp - 0x60]
    rcx = v7526;

    // 0x1422ce9a0: sub rdx, rcx
    rdx = v9125;

    // 0x1422ce9ab: add r8, rdi
    r8 = v9034;

    // 0x1422ce9ae: add r8, rsi
    r8 = v9093;

    // 0x1422ce9b1: mov rsi, r8
    rsi = v9177;

    // 0x1422ce9b4: add rsi, r9
    rsi = v9133;

    // 0x1422ce9b7: add rsi, rcx
    rsi = v9153;

    // 0x1422ce9ba: add rsi, rdx
    rsi = v9165;

    // 0x1422ce9c5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6701;

    // 0x1422ce9d4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6113;

    // 0x1422ce9d8: sub rcx, rax
    rcx = t191;

    // 0x1422ce9df: add rcx, rax
    rcx = v8974;

    // 0x1422ce9ea: mov rax, qword ptr [rbp - 0x128]
    rax = v6729;

    // 0x1422ce9f1: mov rcx, r13
    rcx = v9016;

    // 0x1422ce9f4: sub rax, r13
    rax = t192;

    // 0x1422ce9f7: sub rax, r10
    rax = t193;

    // 0x1422ce9fe: add rax, r10
    rax = v9030;

    // 0x1422cea01: add rcx, rax
    rcx = t194;

    // 0x1422cea04: neg rax
    rax = t195;

    // 0x1422cea0c: add rax, rcx
    rax = v9300;

    // 0x1422cea43: mov r8, qword ptr [rbp - 0x30]
    r8 = v6755;

    // 0x1422cea4a: add rax, qword ptr [rbp - 0xa8]
    rax = t196;

    // 0x1422cea59: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7644;

    // 0x1422cea60: mov rax, r9
    rax = v9400;

    // 0x1422cea6d: imul r9, rcx
    r9 = v9404;

    // 0x1422cea84: sub r9, rdx
    r9 = v9406;

    // 0x1422ceaa2: imul rax, rdi
    rax = v9440;

    // 0x1422ceaa6: sub r9, rsi
    r9 = v9418;

    // 0x1422ceab0: sub r9, rdi
    r9 = v9446;

    // 0x1422ceac1: add rax, rdx
    rax = v9486;

    // 0x1422ceac4: add rax, rsi
    rax = v9494;

    // 0x1422ceac7: add rax, rdi
    rax = v9502;

    // 0x1422ceaca: add rax, r9
    rax = v9510;

    // 0x1422ceada: add rcx, qword ptr [rbp - 8]
    rcx = t197;

    // 0x1422ceae5: pop rbp
    rbp = v4758;

    // 0x14042e70e: mov rsp, r12
    rsp = v8816;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8445;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8842;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8855;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8550;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8997;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9203;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9222;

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
    rdi = v9249;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9320;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9576;

    // 0x14014ff7b: mov rax, rcx
    rax = v9570;

    // 0x14014ff88: mov r10, rsi
    r10 = v9704;

    // 0x14014ff8b: imul r10, r8
    r10 = t198;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9712;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t199;

    // 0x14014ff96: mov rcx, r10
    rcx = v9712;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t200;

    // 0x14014ff9d: shr rbx, cl
    rbx = t201;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9626;

    // 0x14014ffa3: xor rbx, r10
    rbx = t202;

    // 0x14014ffa6: imul rbx, r8
    rbx = t203;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t204;

    // 0x14014ffad: shl rax, 0x30
    rax = t205;

    // 0x14014ffb1: or rax, r9
    rax = t206;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t207;

    // 0x14014ffc9: neg rcx
    rcx = t208;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t209;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t210;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t211;

    // 0x14014fff8: imul rdx, rbx
    rdx = t212;

    // 0x140150003: sub r9, rdx
    r9 = t213;

    // 0x140150006: mov rdx, rax
    rdx = v9768;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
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
    *(uint8_t*)0x7fff001fee77 = t221;
    *(uint8_t*)0x7fff001fee76 = t222;
    *(uint8_t*)0x7fff001fee75 = t223;
    *(uint8_t*)0x7fff001fee74 = t224;
    *(uint8_t*)0x7fff001fee73 = t225;
    *(uint8_t*)0x7fff001fee72 = t226;
    *(uint8_t*)0x7fff001fee71 = t227;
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
    *(uint8_t*)0x7fff001fee97 = t228;
    *(uint8_t*)0x7fff001fee96 = t229;
    *(uint8_t*)0x7fff001fee95 = t230;
    *(uint8_t*)0x7fff001fee94 = t231;
    *(uint8_t*)0x7fff001fee93 = t232;
    *(uint8_t*)0x7fff001fee92 = t233;
    *(uint8_t*)0x7fff001fee91 = t234;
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
    *(uint8_t*)0x7fff001feecf = t235;
    *(uint8_t*)0x7fff001feece = t236;
    *(uint8_t*)0x7fff001feecd = t237;
    *(uint8_t*)0x7fff001feecc = t238;
    *(uint8_t*)0x7fff001feecb = t239;
    *(uint8_t*)0x7fff001feeca = t240;
    *(uint8_t*)0x7fff001feec9 = t241;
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
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t256;
    *(uint8_t*)0x7fff001fef3e = t257;
    *(uint8_t*)0x7fff001fef3d = t258;
    *(uint8_t*)0x7fff001fef3c = t259;
    *(uint8_t*)0x7fff001fef3b = t260;
    *(uint8_t*)0x7fff001fef3a = t261;
    *(uint8_t*)0x7fff001fef39 = t262;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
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
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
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
    *(uint8_t*)0x7fff001fef97 = t277;
    *(uint8_t*)0x7fff001fef96 = t278;
    *(uint8_t*)0x7fff001fef95 = t279;
    *(uint8_t*)0x7fff001fef94 = t280;
    *(uint8_t*)0x7fff001fef93 = t281;
    *(uint8_t*)0x7fff001fef92 = t282;
    *(uint8_t*)0x7fff001fef91 = t283;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t284;
    *(uint8_t*)0x7fff001fef9e = t285;
    *(uint8_t*)0x7fff001fef9d = t286;
    *(uint8_t*)0x7fff001fef9c = t287;
    *(uint8_t*)0x7fff001fef9b = t288;
    *(uint8_t*)0x7fff001fef9a = t289;
    *(uint8_t*)0x7fff001fef99 = t290;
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
    *(uint8_t*)0x7fff001fefb7 = t291;
    *(uint8_t*)0x7fff001fefb6 = t292;
    *(uint8_t*)0x7fff001fefb5 = t293;
    *(uint8_t*)0x7fff001fefb4 = t294;
    *(uint8_t*)0x7fff001fefb3 = t295;
    *(uint8_t*)0x7fff001fefb2 = t296;
    *(uint8_t*)0x7fff001fefb1 = t297;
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

    // 0x14049bcf2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418cce02: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418cce13: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141faf627: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141faf63a: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141faf656: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x141faf664: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb8d5c27558ce50e7;

    // 0x141faf677: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb8d5c27558ce50e8;

    // 0x141faf67e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2853;

    // 0x141faf6a6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2895;

    // 0x141faf6b2: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x141faf6c8: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x141faf723: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x141faf74a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3124;

    // 0x141faf757: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3141;

    // 0x141faf783: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3005;

    // 0x141faf795: cmp r9, rcx
    *(bytes<0>*)<sym> = v3062;

    // 0x141faf7b0: cmp r11, r12
    *(bytes<0>*)<sym> = v3165;

    // 0x141faf7b3: adc ebx, r8d
    *(bytes<0>*)<sym> = t305;

    // 0x141faf7ce: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faf803: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t306;
    *(uint8_t*)0x7fff001fedde = t307;
    *(uint8_t*)0x7fff001feddd = t308;
    *(uint8_t*)0x7fff001feddc = t309;
    *(uint8_t*)0x7fff001feddb = t310;
    *(uint8_t*)0x7fff001fedda = t311;
    *(uint8_t*)0x7fff001fedd9 = t312;
    *(uint64_t*)0x7fff001fedd8 = v3414;

    // 0x141faf8c9: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3635;

    // 0x141faf8d5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3659;

    // 0x141faf91b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3750;

    // 0x141faf92e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t313;
    *(uint8_t*)0x7fff001fedce = t314;
    *(uint8_t*)0x7fff001fedcd = t315;
    *(uint8_t*)0x7fff001fedcc = t316;
    *(uint8_t*)0x7fff001fedcb = t317;
    *(uint8_t*)0x7fff001fedca = t318;
    *(uint8_t*)0x7fff001fedc9 = t319;
    *(uint64_t*)0x7fff001fedc8 = v3767;

    // 0x141faf93a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t320;
    *(uint8_t*)0x7fff001fede6 = t321;
    *(uint8_t*)0x7fff001fede5 = t322;
    *(uint8_t*)0x7fff001fede4 = t323;
    *(uint8_t*)0x7fff001fede3 = t324;
    *(uint8_t*)0x7fff001fede2 = t325;
    *(uint8_t*)0x7fff001fede1 = t326;
    *(uint64_t*)0x7fff001fede0 = v3780;

    // 0x141faf946: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t327;
    *(uint8_t*)0x7fff001fedee = t328;
    *(uint8_t*)0x7fff001feded = t329;
    *(uint8_t*)0x7fff001fedec = t330;
    *(uint8_t*)0x7fff001fedeb = t331;
    *(uint8_t*)0x7fff001fedea = t332;
    *(uint8_t*)0x7fff001fede9 = t333;
    *(uint64_t*)0x7fff001fede8 = v3793;

    // 0x141faf952: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t334;
    *(uint8_t*)0x7fff001fedd6 = t335;
    *(uint8_t*)0x7fff001fedd5 = t336;
    *(uint8_t*)0x7fff001fedd4 = t337;
    *(uint8_t*)0x7fff001fedd3 = t338;
    *(uint8_t*)0x7fff001fedd2 = t339;
    *(uint8_t*)0x7fff001fedd1 = t340;
    *(uint64_t*)0x7fff001fedd0 = v3806;

    // 0x141faf95e: mov qword ptr [r11 + rcx], r10
    *(uint8_t*)0x7fff001fedb7 = t341;
    *(uint8_t*)0x7fff001fedb6 = t342;
    *(uint8_t*)0x7fff001fedb5 = t343;
    *(uint8_t*)0x7fff001fedb4 = t344;
    *(uint8_t*)0x7fff001fedb3 = t345;
    *(uint8_t*)0x7fff001fedb2 = t346;
    *(uint8_t*)0x7fff001fedb1 = t347;
    *(uint64_t*)0x7fff001fedb0 = v3421;

    // 0x141faf979: cmp r9, rax
    *(bytes<0>*)<sym> = 0x27e434ebefab28ea;

    // 0x141fafb24: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v4364;

    // 0x141fafb28: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t348;
    *(uint8_t*)0x7fff001fee4e = t349;
    *(uint8_t*)0x7fff001fee4d = t350;
    *(uint8_t*)0x7fff001fee4c = t351;
    *(uint8_t*)0x7fff001fee4b = t352;
    *(uint8_t*)0x7fff001fee4a = t353;
    *(uint8_t*)0x7fff001fee49 = t354;
    *(uint64_t*)0x7fff001fee48 = v4228;

    // 0x141fafb31: mov r9d, r14d
    *(bytes<0>*)<sym> = t355;

    // 0x141fafb3e: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t356;
    *(uint8_t*)0x7fff001fee76 = t357;
    *(uint8_t*)0x7fff001fee75 = t358;
    *(uint8_t*)0x7fff001fee74 = t359;
    *(uint8_t*)0x7fff001fee73 = t360;
    *(uint8_t*)0x7fff001fee72 = t361;
    *(uint8_t*)0x7fff001fee71 = t362;
    *(uint64_t*)0x7fff001fee70 = v4411;

    // 0x141fafb6f: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v4472;

    // 0x141fafbba: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v4552;

    // 0x141fafc11: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t370;
    *(uint8_t*)0x7fff001fef46 = t371;
    *(uint8_t*)0x7fff001fef45 = t372;
    *(uint8_t*)0x7fff001fef44 = t373;
    *(uint8_t*)0x7fff001fef43 = t374;
    *(uint8_t*)0x7fff001fef42 = t375;
    *(uint8_t*)0x7fff001fef41 = t376;
    *(uint64_t*)0x7fff001fef40 = v4634;

    // 0x141fafc2b: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
    *(uint64_t*)0x7fff001fefb0 = v4665;

    // 0x141fafc43: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v4694;

    // 0x141fafc4b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v4308;

    // 0x1422cdbbb: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v4758;

    // 0x1422cdbd3: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4787;

    // 0x1422cdc10: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf5bc34fe4dff879d;

    // 0x1422cdc23: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf5bc34fe4dff879e;

    // 0x1422cdc39: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x291993c119290168;

    // 0x1422cdc40: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4891;

    // 0x1422cdc4e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x291993c119290167;

    // 0x1422cdc5c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4927;

    // 0x1422cdc67: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4944;

    // 0x1422cdc77: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc4079b327d6f3190;

    // 0x1422cdc7d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4980;

    // 0x1422cdd38: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t391;
    *(uint8_t*)0x7fff001fecfe = t392;
    *(uint8_t*)0x7fff001fecfd = t393;
    *(uint8_t*)0x7fff001fecfc = t394;
    *(uint8_t*)0x7fff001fecfb = t395;
    *(uint8_t*)0x7fff001fecfa = t396;
    *(uint8_t*)0x7fff001fecf9 = t397;
    *(uint64_t*)0x7fff001fecf8 = v5039;

    // 0x1422cddb0: cmp r9, rax
    *(bytes<0>*)<sym> = t398;

    // 0x1422cddbb: and eax, esi
    *(bytes<0>*)<sym> = t399;

    // 0x1422cddc4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t400;
    *(uint8_t*)0x7fff001fed3e = t401;
    *(uint8_t*)0x7fff001fed3d = t402;
    *(uint8_t*)0x7fff001fed3c = t403;
    *(uint8_t*)0x7fff001fed3b = t404;
    *(uint8_t*)0x7fff001fed3a = t405;
    *(uint8_t*)0x7fff001fed39 = t406;
    *(uint64_t*)0x7fff001fed38 = v5357;

    // 0x1422cdde4: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5374;

    // 0x1422cde56: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v5453;

    // 0x1422cde82: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5566;

    // 0x1422cde8d: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x72;
    *(uint8_t*)0x7fff001fed36 = 0x4a;
    *(uint8_t*)0x7fff001fed35 = 0x8b;
    *(uint8_t*)0x7fff001fed34 = 0x5a;
    *(uint8_t*)0x7fff001fed33 = 0x87;
    *(uint8_t*)0x7fff001fed32 = 0xb4;
    *(uint8_t*)0x7fff001fed31 = 0x4f;
    *(uint64_t*)0x7fff001fed30 = v5502;

    // 0x1422cded3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3347;

    // 0x1422cdee1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t407;
    *(uint8_t*)0x7fff001fed8e = t408;
    *(uint8_t*)0x7fff001fed8d = t409;
    *(uint8_t*)0x7fff001fed8c = t410;
    *(uint8_t*)0x7fff001fed8b = t411;
    *(uint8_t*)0x7fff001fed8a = t412;
    *(uint8_t*)0x7fff001fed89 = t413;
    *(uint64_t*)0x7fff001fed88 = v5688;

    // 0x1422cdefa: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5723;

    // 0x1422cdf01: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5741;

    // 0x1422cdf84: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5820;

    // 0x1422cdfba: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xbd;
    *(uint8_t*)0x7fff001fed46 = 0x10;
    *(uint8_t*)0x7fff001fed45 = 0xc6;
    *(uint8_t*)0x7fff001fed44 = 0x5d;
    *(uint8_t*)0x7fff001fed43 = 0x5c;
    *(uint8_t*)0x7fff001fed42 = 0x36;
    *(uint8_t*)0x7fff001fed41 = 0x38;
    *(uint64_t*)0x7fff001fed40 = v5869;

    // 0x1422cdfd4: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v4872;

    // 0x1422ce031: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6095;

    // 0x1422ce0a4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t414;
    *(uint8_t*)0x7fff001fedb6 = t415;
    *(uint8_t*)0x7fff001fedb5 = t416;
    *(uint8_t*)0x7fff001fedb4 = t417;
    *(uint8_t*)0x7fff001fedb3 = t418;
    *(uint8_t*)0x7fff001fedb2 = t419;
    *(uint8_t*)0x7fff001fedb1 = t420;
    *(uint64_t*)0x7fff001fedb0 = v6113;

    // 0x1422ce0d7: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t421;
    *(uint8_t*)0x7fff001fed5e = t422;
    *(uint8_t*)0x7fff001fed5d = t423;
    *(uint8_t*)0x7fff001fed5c = t424;
    *(uint8_t*)0x7fff001fed5b = t425;
    *(uint8_t*)0x7fff001fed5a = t426;
    *(uint8_t*)0x7fff001fed59 = t427;
    *(uint64_t*)0x7fff001fed58 = v6202;

    // 0x1422ce135: cmp r13, rcx
    *(bytes<0>*)<sym> = t428;

    // 0x1422ce148: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6423;

    // 0x1422ce153: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xf;
    *(uint8_t*)0x7fff001fed7e = 0xbf;
    *(uint8_t*)0x7fff001fed7d = 0xf7;
    *(uint8_t*)0x7fff001fed7c = 0xfe;
    *(uint8_t*)0x7fff001fed7b = 0x3d;
    *(uint8_t*)0x7fff001fed7a = 0xdd;
    *(uint8_t*)0x7fff001fed79 = 0xbf;
    *(uint64_t*)0x7fff001fed78 = v6441;

    // 0x1422ce179: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6511;

    // 0x1422ce186: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6526;

    // 0x1422ce191: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6546;

    // 0x1422ce199: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6564;

    // 0x1422ce1a7: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6586;

    // 0x1422ce208: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v6686;

    // 0x1422ce217: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t429;
    *(uint8_t*)0x7fff001fed16 = t430;
    *(uint8_t*)0x7fff001fed15 = t431;
    *(uint8_t*)0x7fff001fed14 = t432;
    *(uint8_t*)0x7fff001fed13 = t433;
    *(uint8_t*)0x7fff001fed12 = t434;
    *(uint8_t*)0x7fff001fed11 = t435;
    *(uint64_t*)0x7fff001fed10 = v6701;

    // 0x1422ce222: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t436;
    *(uint8_t*)0x7fff001fee1e = t437;
    *(uint8_t*)0x7fff001fee1d = t438;
    *(uint8_t*)0x7fff001fee1c = t439;
    *(uint8_t*)0x7fff001fee1b = t440;
    *(uint8_t*)0x7fff001fee1a = t441;
    *(uint8_t*)0x7fff001fee19 = t442;
    *(uint64_t*)0x7fff001fee18 = v6716;

    // 0x1422ce22a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t443;
    *(uint8_t*)0x7fff001fed0e = t444;
    *(uint8_t*)0x7fff001fed0d = t445;
    *(uint8_t*)0x7fff001fed0c = t446;
    *(uint8_t*)0x7fff001fed0b = t447;
    *(uint8_t*)0x7fff001fed0a = t448;
    *(uint8_t*)0x7fff001fed09 = t449;
    *(uint64_t*)0x7fff001fed08 = v6729;

    // 0x1422ce238: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t450;
    *(uint8_t*)0x7fff001fed66 = t451;
    *(uint8_t*)0x7fff001fed65 = t452;
    *(uint8_t*)0x7fff001fed64 = t453;
    *(uint8_t*)0x7fff001fed63 = t454;
    *(uint8_t*)0x7fff001fed62 = t455;
    *(uint8_t*)0x7fff001fed61 = t456;
    *(uint64_t*)0x7fff001fed60 = v6742;

    // 0x1422ce24d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t457;
    *(uint8_t*)0x7fff001fed26 = t458;
    *(uint8_t*)0x7fff001fed25 = t459;
    *(uint8_t*)0x7fff001fed24 = t460;
    *(uint8_t*)0x7fff001fed23 = t461;
    *(uint8_t*)0x7fff001fed22 = t462;
    *(uint8_t*)0x7fff001fed21 = t463;
    *(uint64_t*)0x7fff001fed20 = v6757;

    // 0x1422ce25b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t464;
    *(uint8_t*)0x7fff001fed56 = t465;
    *(uint8_t*)0x7fff001fed55 = t466;
    *(uint8_t*)0x7fff001fed54 = t467;
    *(uint8_t*)0x7fff001fed53 = t468;
    *(uint8_t*)0x7fff001fed52 = t469;
    *(uint8_t*)0x7fff001fed51 = t470;
    *(uint64_t*)0x7fff001fed50 = v6770;

    // 0x1422ce269: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t471;
    *(uint8_t*)0x7fff001fed1e = t472;
    *(uint8_t*)0x7fff001fed1d = t473;
    *(uint8_t*)0x7fff001fed1c = t474;
    *(uint8_t*)0x7fff001fed1b = t475;
    *(uint8_t*)0x7fff001fed1a = t476;
    *(uint8_t*)0x7fff001fed19 = t477;
    *(uint64_t*)0x7fff001fed18 = v6783;

    // 0x1422ce282: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6800;

    // 0x1422ce2c1: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v6755;

    // 0x1422ce2d6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6891;

    // 0x1422ce315: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6955;

    // 0x1422ce386: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v7079;

    // 0x1422ce3a7: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x83;
    *(uint8_t*)0x7fff001fedc6 = 0x7;
    *(uint8_t*)0x7fff001fedc5 = 0xfa;
    *(uint8_t*)0x7fff001fedc4 = 0x63;
    *(uint8_t*)0x7fff001fedc3 = 0x67;
    *(uint8_t*)0x7fff001fedc2 = 0x66;
    *(uint8_t*)0x7fff001fedc1 = 0x2e;
    *(uint64_t*)0x7fff001fedc0 = v6913;

    // 0x1422ce467: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7346;

    // 0x1422ce494: cmp r12, rdi
    *(bytes<0>*)<sym> = v7209;

    // 0x1422ce49a: cmp r8, rdi
    *(bytes<0>*)<sym> = v7370;

    // 0x1422ce4b4: cmp r11, r13
    *(bytes<0>*)<sym> = v7386;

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
    *(uint64_t*)0x7fff001fedd0 = v7526;

    // 0x1422ce503: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x14;
    *(uint8_t*)0x7fff001fee09 = 0xff;
    *(uint64_t*)0x7fff001fee08 = v7594;

    // 0x1422ce534: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7644;

    // 0x1422ce53b: cmp qword ptr [rbp - 0xb8], 0
    *(bytes<0>*)<sym> = v6441;

    // 0x1422ce5d5: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7684;

    // 0x1422ce697: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t478;
    *(uint8_t*)0x7fff001fee2e = t479;
    *(uint8_t*)0x7fff001fee2d = t480;
    *(uint8_t*)0x7fff001fee2c = t481;
    *(uint8_t*)0x7fff001fee2b = t482;
    *(uint8_t*)0x7fff001fee2a = t483;
    *(uint8_t*)0x7fff001fee29 = t484;
    *(uint64_t*)0x7fff001fee28 = v8072;

    // 0x1422ce6f2: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8170;

    // 0x1422ce71a: and r10d, 0x1c1548c9
    *(bytes<0>*)<sym> = t485;

    // 0x1422ce721: cmp rsi, rdi
    *(bytes<0>*)<sym> = t486;

    // 0x1422ce724: adc r8d, 0
    *(bytes<0>*)<sym> = t487;

    // 0x1422ce72b: cmp rsi, r9
    *(bytes<0>*)<sym> = t488;

    // 0x1422ce72e: sbb r8d, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x1422ce740: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8285;

    // 0x1422ce744: add r8d, 0xe0aa464
    *(bytes<0>*)<sym> = t490;

    // 0x1422ce7b7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t491;
    *(uint8_t*)0x7fff001fee1e = t492;
    *(uint8_t*)0x7fff001fee1d = t493;
    *(uint8_t*)0x7fff001fee1c = t494;
    *(uint8_t*)0x7fff001fee1b = t495;
    *(uint8_t*)0x7fff001fee1a = t496;
    *(uint8_t*)0x7fff001fee19 = t497;
    *(uint64_t*)0x7fff001fee18 = v8469;

    // 0x1422ce7eb: or eax, r15d
    *(bytes<0>*)<sym> = t498;

    // 0x1422ce7ee: lea r10d, [r12 + r15]
    *(bytes<0>*)<sym> = t498;

    // 0x1422ce7fe: mov esi, r15d
    *(bytes<0>*)<sym> = t498;

    // 0x1422ce801: and esi, r12d
    *(bytes<0>*)<sym> = t499;

    // 0x1422ce804: and ecx, r12d
    *(bytes<0>*)<sym> = t500;

    // 0x1422ce811: mov r13d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x1422ce814: and r13d, r12d
    *(bytes<0>*)<sym> = t502;

    // 0x1422ce81e: lea edi, [r9 + rax]
    *(bytes<0>*)<sym> = t501;

    // 0x1422ce822: or eax, r9d
    *(bytes<0>*)<sym> = t501;

    // 0x1422ce827: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ce82f: cmp r10d, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x1422ce83a: and ecx, r12d
    *(bytes<0>*)<sym> = t504;

    // 0x1422ce83f: sub edi, r14d
    *(bytes<0>*)<sym> = t505;

    // 0x1422ce842: and r12d, edi
    *(bytes<0>*)<sym> = t506;

    // 0x1422ce85a: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ce864: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ce875: cmp r12d, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x1422ce883: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t508;
    *(uint8_t*)0x7fff001fee46 = t509;
    *(uint8_t*)0x7fff001fee45 = t510;
    *(uint8_t*)0x7fff001fee44 = t511;
    *(uint8_t*)0x7fff001fee43 = t512;
    *(uint8_t*)0x7fff001fee42 = t513;
    *(uint8_t*)0x7fff001fee41 = t514;
    *(uint64_t*)0x7fff001fee40 = v8818;

    // 0x1422ce887: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t515;
    *(uint8_t*)0x7fff001fee4e = t516;
    *(uint8_t*)0x7fff001fee4d = t517;
    *(uint8_t*)0x7fff001fee4c = t518;
    *(uint8_t*)0x7fff001fee4b = t519;
    *(uint8_t*)0x7fff001fee4a = t520;
    *(uint8_t*)0x7fff001fee49 = t521;
    *(uint64_t*)0x7fff001fee48 = v8445;

    // 0x1422ce890: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t522;
    *(uint8_t*)0x7fff001fee76 = t523;
    *(uint8_t*)0x7fff001fee75 = t524;
    *(uint8_t*)0x7fff001fee74 = t525;
    *(uint8_t*)0x7fff001fee73 = t526;
    *(uint8_t*)0x7fff001fee72 = t527;
    *(uint8_t*)0x7fff001fee71 = t528;
    *(uint64_t*)0x7fff001fee70 = v8842;

    // 0x1422ce89c: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8855;

    // 0x1422ce8a1: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t529;
    *(uint8_t*)0x7fff001feece = t530;
    *(uint8_t*)0x7fff001feecd = t531;
    *(uint8_t*)0x7fff001feecc = t532;
    *(uint8_t*)0x7fff001feecb = t533;
    *(uint8_t*)0x7fff001feeca = t534;
    *(uint8_t*)0x7fff001feec9 = t535;
    *(uint64_t*)0x7fff001feec8 = v8550;

    // 0x1422ce8ac: add eax, r14d
    *(bytes<0>*)<sym> = t536;

    // 0x1422ce8af: neg eax
    *(bytes<0>*)<sym> = t537;

    // 0x1422ce8b1: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t538;

    // 0x1422ce8d8: movzx ecx, r11b
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x1422ce8fb: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t541;
    *(uint8_t*)0x7fff001fef2e = t542;
    *(uint8_t*)0x7fff001fef2d = t543;
    *(uint8_t*)0x7fff001fef2c = t544;
    *(uint8_t*)0x7fff001fef2b = t545;
    *(uint8_t*)0x7fff001fef2a = t546;
    *(uint8_t*)0x7fff001fef29 = t547;
    *(uint64_t*)0x7fff001fef28 = v8997;

    // 0x1422ce9bd: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9203;

    // 0x1422ce9cc: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t548;
    *(uint8_t*)0x7fff001fef46 = t549;
    *(uint8_t*)0x7fff001fef45 = t550;
    *(uint8_t*)0x7fff001fef44 = t551;
    *(uint8_t*)0x7fff001fef43 = t552;
    *(uint8_t*)0x7fff001fef42 = t553;
    *(uint8_t*)0x7fff001fef41 = t554;
    *(uint64_t*)0x7fff001fef40 = v9222;

    // 0x1422ce9e2: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t555;
    *(uint8_t*)0x7fff001fef9e = t556;
    *(uint8_t*)0x7fff001fef9d = t557;
    *(uint8_t*)0x7fff001fef9c = t558;
    *(uint8_t*)0x7fff001fef9b = t559;
    *(uint8_t*)0x7fff001fef9a = t560;
    *(uint8_t*)0x7fff001fef99 = t561;
    *(uint64_t*)0x7fff001fef98 = v9249;

    // 0x1422cea0f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t562;
    *(uint8_t*)0x7fff001fefb6 = t563;
    *(uint8_t*)0x7fff001fefb5 = t564;
    *(uint8_t*)0x7fff001fefb4 = t565;
    *(uint8_t*)0x7fff001fefb3 = t566;
    *(uint8_t*)0x7fff001fefb2 = t567;
    *(uint8_t*)0x7fff001fefb1 = t568;
    *(uint64_t*)0x7fff001fefb0 = v9320;

    // 0x1422cea31: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9350;

    // 0x1422cea51: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t569;
    *(uint8_t*)0x7fff001fefe6 = t570;
    *(uint8_t*)0x7fff001fefe5 = t571;
    *(uint8_t*)0x7fff001fefe4 = t572;
    *(uint8_t*)0x7fff001fefe3 = t573;
    *(uint8_t*)0x7fff001fefe2 = t574;
    *(uint8_t*)0x7fff001fefe1 = t575;
    *(uint64_t*)0x7fff001fefe0 = v9381;

    // 0x14042e711: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x14042e716;

    // 0x14042e71e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xe7;
    *(uint64_t*)0x7fff001feff8 = 0x14042e722;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t576;
    *(uint8_t*)0x7fff001feff6 = t577;
    *(uint8_t*)0x7fff001feff5 = t578;
    *(uint8_t*)0x7fff001feff4 = t579;
    *(uint8_t*)0x7fff001feff3 = t580;
    *(uint8_t*)0x7fff001feff2 = t581;
    *(uint8_t*)0x7fff001feff1 = t582;
    *(uint64_t*)0x7fff001feff0 = v9582;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t583;
    *(uint8_t*)0x7fff001fefee = t584;
    *(uint8_t*)0x7fff001fefed = t585;
    *(uint8_t*)0x7fff001fefec = t586;
    *(uint8_t*)0x7fff001fefeb = t587;
    *(uint8_t*)0x7fff001fefea = t588;
    *(uint8_t*)0x7fff001fefe9 = t589;
    *(uint64_t*)0x7fff001fefe8 = v9590;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t590;
    *(uint8_t*)0x7fff001fefe6 = t591;
    *(uint8_t*)0x7fff001fefe5 = t592;
    *(uint8_t*)0x7fff001fefe4 = t593;
    *(uint8_t*)0x7fff001fefe3 = t594;
    *(uint8_t*)0x7fff001fefe2 = t595;
    *(uint8_t*)0x7fff001fefe1 = t596;
    *(uint64_t*)0x7fff001fefe0 = v9622;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint8_t*)0x7fff001fefdb = t601;
    *(uint8_t*)0x7fff001fefda = t602;
    *(uint8_t*)0x7fff001fefd9 = t603;
    *(uint64_t*)0x7fff001fefd8 = v9620;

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
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;
```
