# Devirtualized pseudocode — chain driver_14041dcb8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041dcb8` |
| seed | `0x11af0a9afbf93ed` |
| insns_emulated | `4000` |
| expected_insns | `1349` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14080df08` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3422 |
| raw mem_writes | 4559 |
| stmts after lifting | 7981 |
| constant-only writes before fold | 5900 |
| constant-only writes after fold  | 5900 |
| byte-stores coalesced | 464 |
| stmts killed by DCE | 3728 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x456e6a7bc7e75c4e
   rcx = 0xd674b588b9d4ab69
   rdx = 0x0
   r12 = 0x9665a9fa1aad7111
   r13 = 0x0
   rsp = 0x7fff001fe780
   rip = 0x14080df12
```

## CSE common sub-expressions

```
    t1 = (v2850 + v2055)
    t2 = (v2867 - v2857)
    t3 = (v2877 + v2869)
    t4 = (v2981 + v2857)
    t5 = (v3432 & v3364)
    t6 = (v3117 + 0x100)
    t7 = (v3441 & v3364)
    t8 = (v3456 >> 0x24)
    t9 = zext<?>(v3484)
   t10 = zext<?>(v3487)
   t11 = (v3488 << 0x24)
   t12 = (v3449 - v2865)
   t13 = (v3503 + v3496)
   t14 = (v4641 - v4643)
   t15 = (v4634 + v4645)
   t16 = (v4661 + v4653)
   t17 = (v4673 + v4645)
   t18 = (v4692 - v4643)
   t19 = (v4694 - v4688)
   t20 = (v4680 - v4688)
   t21 = (v4688 + v4643)
   t22 = (v4742 + v4734)
   t23 = (v5124 ^ v5120)
   t24 = (v5126 * v5120)
   t25 = (v5137 >> 0x3c)
   t26 = (v5146 >> 0x20)
   t27 = (v5148 >> (zext<64>(extract<7:0>(v5139)) & 0x3f))
   t28 = (v5155 ^ v5133)
   t29 = (v5173 ^ v5171)
   t30 = (v5175 * v5171)
   t31 = (v5186 >> 0x3c)
   t32 = (v5195 >> 0x20)
   t33 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
   t34 = (v5169 * v5120)
   t35 = (v5204 ^ v5182)
   t36 = (v5215 * v5171)
   t37 = (v5228 ^ v5226)
   t38 = (v5232 * v5226)
   t39 = (v5243 >> 0x3c)
   t40 = (v5252 >> 0x20)
   t41 = (v5254 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
   t42 = (v5261 ^ v5239)
   t43 = (v5268 * v5226)
   t44 = (v5275 ^ v5222)
   t45 = (v5286 ^ v5279)
   t46 = (v5297 ^ v5295)
   t47 = (v5299 * v5295)
   t48 = (v5310 >> 0x3c)
   t49 = (v5319 >> 0x20)
   t50 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
   t51 = (v5328 ^ v5306)
   t52 = (v5335 * v5295)
   t53 = (v5342 ^ v5222)
   t54 = (v5353 ^ v5346)
   t55 = (v5211 ^ v5222)
   t56 = (v5384 + v5366)
   t57 = (v5355 | v5288)
   t58 = concat(0x0, ((v5406 == 1) ? 0x1 : 0x0))
   t59 = (v5412 ^ v5410)
   t60 = (v5414 * v5410)
   t61 = (v5425 >> 0x3c)
   t62 = (v5434 >> 0x20)
   t63 = (v5436 >> (zext<64>(extract<7:0>(v5427)) & 0x3f))
   t64 = (v5443 ^ v5421)
   t65 = (v5450 * v5410)
   t66 = (v5457 ^ v5222)
   t67 = concat(0x0, ((v5476 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v5484)
   t69 = (v5386 * v5492)
   t70 = (v5703 - v5690)
   t71 = (v5726 + v5690)
   t72 = (v5922 - v5914)
   t73 = (v5932 + v5924)
   t74 = (v6165 - v5954)
   t75 = (v6373 - v5954)
   t76 = (v6415 + v6407)
   t77 = (v6563 - v6555)
   t78 = (v6860 - v5954)
   t79 = (v6910 + v6902)
   t80 = (v6555 + v2794)
   t81 = (v6936 + v6928)
   t82 = -(v6989)
   t83 = (v6999 + v6989)
   t84 = (v7011 - v7003)
   t85 = (v7029 - v7003)
   t86 = -(v7662)
   t87 = zext<?>(v7868)
   t88 = (v7871 * v7869)
   t89 = (v7873 + v7839)
   t90 = (v7877 - v7862)
   t91 = -(v7936)
   t92 = -(v8034)
   t93 = -(v8121)
   t94 = -(v8154)
   t95 = (v8156 & v8164)
   t96 = -(v7866)
   t97 = (v8194 >> 0x25)
   t98 = zext<?>(v8211)
   t99 = zext<?>(v8220)
  t100 = (v8177 & v8164)
  t101 = zext<?>(v8244)
  t102 = (v8245 << 0x25)
  t103 = (v8270 | v8229)
  t104 = (v8286 ^ v8284)
  t105 = (v8288 * v8284)
  t106 = (v8299 >> 0x3c)
  t107 = (v8308 >> 0x20)
  t108 = (v8310 >> (zext<64>(extract<7:0>(v8301)) & 0x3f))
  t109 = (v8317 ^ v8295)
  t110 = (v8333 ^ v8331)
  t111 = (v8335 * v8331)
  t112 = (v8346 >> 0x3c)
  t113 = (v8355 >> 0x20)
  t114 = (v8357 >> (zext<64>(extract<7:0>(v8348)) & 0x3f))
  t115 = (v8324 * v8284)
  t116 = (v8364 ^ v8342)
  t117 = (v8375 * v8331)
  t118 = (v8382 ^ v8371)
  t119 = (v8395 ^ v8393)
  t120 = (v8397 * v8393)
  t121 = (v8408 >> 0x3c)
  t122 = (v8417 >> 0x20)
  t123 = (v8419 >> (zext<64>(extract<7:0>(v8410)) & 0x3f))
  t124 = (v8433 ^ v8386)
  t125 = (v8426 ^ v8404)
  t126 = (v8442 * v8393)
  t127 = (v8449 ^ v8371)
  t128 = (v8460 ^ v8453)
  t129 = (v8462 | v8435)
  t130 = (v8277 ^ v8476)
  t131 = (v8478 * v8476)
  t132 = (v8489 >> 0x3c)
  t133 = (v8498 >> 0x20)
  t134 = (v8500 >> (zext<64>(extract<7:0>(v8491)) & 0x3f))
  t135 = (v8507 ^ v8485)
  t136 = (v8514 * v8476)
  t137 = (v8521 ^ v8371)
  t138 = (v8532 ^ v8525)
  t139 = (v8534 | v8469)
  t140 = concat(0x0, ((v8553 == 0) ? 0x1 : 0x0))
  t141 = (v8859 & 0xffffffffffffff00)
  t142 = (v8855 | v8861)
  t143 = (v8857 - v8868)
  t144 = -(v8868)
  t145 = (v8868 + v8903)
  t146 = (v8909 - v8903)
  t147 = (v8947 & v8949)
  t148 = (v8951 + v8951)
  t149 = (v8966 + v8949)
  t150 = (v8968 - v8958)
  t151 = (v8986 & v8988)
  t152 = (v8976 & v8988)
  t153 = (v9004 >> 0x25)
  t154 = zext<?>(v9015)
  t155 = zext<?>(v9031)
  t156 = (v8978 & v8988)
  t157 = zext<?>(v9055)
  t158 = zext<?>(v9077)
  t159 = (v9078 << 0x25)
  t160 = (v9086 | v9040)
  t161 = (v9100 - v9093)
  t162 = (v9110 + v9093)
  t163 = (v9137 - v9122)
  t164 = (v9130 - v9122)
  t165 = (v9393 + v5366)
  t166 = (v9549 * v9551)
  t167 = (v9557 * v9551)
  t168 = (v9563 + v9559)
  t169 = (v9559 - v9573)
  t170 = (v9585 + v9577)
  t171 = (v9607 + v9599)
  t172 = (v9629 + v9621)
  t173 = (v9651 + v9643)
  t174 = (v9553 + v3158)
  t175 = (v9665 + v9573)
  t176 = (v9705 + v8555)
  t177 = (v9721 + v9713)
  t178 = (v9907 * v9905)
  t179 = (v9913 >> 0x20)
  t180 = (v9922 >> 0x3c)
  t181 = (v9931 >> (zext<64>(extract<7:0>(v9924)) & 0x3f))
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2050)
  t190 = extract<55:48>(v2050)
  t191 = extract<47:40>(v2050)
  t192 = extract<39:32>(v2050)
  t193 = extract<31:24>(v2050)
  t194 = extract<23:16>(v2050)
  t195 = extract<15:8>(v2050)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2056)
  t211 = extract<55:48>(v2056)
  t212 = extract<47:40>(v2056)
  t213 = extract<39:32>(v2056)
  t214 = extract<31:24>(v2056)
  t215 = extract<23:16>(v2056)
  t216 = extract<15:8>(v2056)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2055)
  t232 = extract<55:48>(v2055)
  t233 = extract<47:40>(v2055)
  t234 = extract<39:32>(v2055)
  t235 = extract<31:24>(v2055)
  t236 = extract<23:16>(v2055)
  t237 = extract<15:8>(v2055)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2403)
  t246 = extract<55:48>(v2403)
  t247 = extract<47:40>(v2403)
  t248 = extract<39:32>(v2403)
  t249 = extract<31:24>(v2403)
  t250 = extract<23:16>(v2403)
  t251 = extract<15:8>(v2403)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v2807)
  t267 = extract<55:48>(v2807)
  t268 = extract<47:40>(v2807)
  t269 = extract<39:32>(v2807)
  t270 = extract<31:24>(v2807)
  t271 = extract<23:16>(v2807)
  t272 = extract<15:8>(v2807)
  t273 = extract<63:56>(v2983)
  t274 = extract<55:48>(v2983)
  t275 = extract<47:40>(v2983)
  t276 = extract<39:32>(v2983)
  t277 = extract<31:24>(v2983)
  t278 = extract<23:16>(v2983)
  t279 = extract<15:8>(v2983)
  t280 = extract<63:56>(v3026)
  t281 = extract<55:48>(v3026)
  t282 = extract<47:40>(v3026)
  t283 = extract<39:32>(v3026)
  t284 = extract<31:24>(v3026)
  t285 = extract<23:16>(v3026)
  t286 = extract<15:8>(v3026)
  t287 = extract<63:56>(v3078)
  t288 = extract<55:48>(v3078)
  t289 = extract<47:40>(v3078)
  t290 = extract<39:32>(v3078)
  t291 = extract<31:24>(v3078)
  t292 = extract<23:16>(v3078)
  t293 = extract<15:8>(v3078)
  t294 = extract<63:56>(v3210)
  t295 = extract<55:48>(v3210)
  t296 = extract<47:40>(v3210)
  t297 = extract<39:32>(v3210)
  t298 = extract<31:24>(v3210)
  t299 = extract<23:16>(v3210)
  t300 = extract<15:8>(v3210)
  t301 = extract<63:56>(v3249)
  t302 = extract<55:48>(v3249)
  t303 = extract<47:40>(v3249)
  t304 = extract<39:32>(v3249)
  t305 = extract<31:24>(v3249)
  t306 = extract<23:16>(v3249)
  t307 = extract<15:8>(v3249)
  t308 = extract<63:56>(v3288)
  t309 = extract<55:48>(v3288)
  t310 = extract<47:40>(v3288)
  t311 = extract<39:32>(v3288)
  t312 = extract<31:24>(v3288)
  t313 = extract<23:16>(v3288)
  t314 = extract<15:8>(v3288)
  t315 = extract<63:56>(v3301)
  t316 = extract<55:48>(v3301)
  t317 = extract<47:40>(v3301)
  t318 = extract<39:32>(v3301)
  t319 = extract<31:24>(v3301)
  t320 = extract<23:16>(v3301)
  t321 = extract<15:8>(v3301)
  t322 = extract<63:56>(v3314)
  t323 = extract<55:48>(v3314)
  t324 = extract<47:40>(v3314)
  t325 = extract<39:32>(v3314)
  t326 = extract<31:24>(v3314)
  t327 = extract<23:16>(v3314)
  t328 = extract<15:8>(v3314)
  t329 = extract<63:56>(v3117)
  t330 = extract<55:48>(v3117)
  t331 = extract<47:40>(v3117)
  t332 = extract<39:32>(v3117)
  t333 = extract<31:24>(v3117)
  t334 = extract<23:16>(v3117)
  t335 = extract<15:8>(v3117)
  t336 = extract<63:56>(v3458)
  t337 = extract<55:48>(v3458)
  t338 = extract<47:40>(v3458)
  t339 = extract<39:32>(v3458)
  t340 = extract<31:24>(v3458)
  t341 = extract<23:16>(v3458)
  t342 = extract<15:8>(v3458)
  t343 = (v3449 - v3434)
  t344 = extract<31:0>(v3458)
  t345 = (v3484 + zext<?>(v3478))
  t346 = extract<63:56>(v5366)
  t347 = extract<55:48>(v5366)
  t348 = extract<47:40>(v5366)
  t349 = extract<39:32>(v5366)
  t350 = extract<31:24>(v5366)
  t351 = extract<23:16>(v5366)
  t352 = extract<15:8>(v5366)
  t353 = (v5461 - v5468)
  t354 = (extract<31:0>(v5482) & extract<31:0>(v5408))
  t355 = extract<63:56>(v5485)
  t356 = extract<55:48>(v5485)
  t357 = extract<47:40>(v5485)
  t358 = extract<39:32>(v5485)
  t359 = extract<31:24>(v5484)
  t360 = extract<23:16>(v5484)
  t361 = extract<15:8>(v5484)
  t362 = extract<63:56>(v5954)
  t363 = extract<55:48>(v5954)
  t364 = extract<47:40>(v5954)
  t365 = extract<39:32>(v5954)
  t366 = extract<31:24>(v5954)
  t367 = extract<23:16>(v5954)
  t368 = extract<15:8>(v5954)
  t369 = extract<63:56>(v6970)
  t370 = extract<55:48>(v6970)
  t371 = extract<47:40>(v6970)
  t372 = extract<39:32>(v6970)
  t373 = extract<31:24>(v6970)
  t374 = extract<23:16>(v6970)
  t375 = extract<15:8>(v6970)
  t376 = extract<63:56>(v7133)
  t377 = extract<55:48>(v7133)
  t378 = extract<47:40>(v7133)
  t379 = extract<39:32>(v7133)
  t380 = extract<31:24>(v7133)
  t381 = extract<23:16>(v7133)
  t382 = extract<15:8>(v7133)
  t383 = extract<63:56>(v7320)
  t384 = extract<55:48>(v7320)
  t385 = extract<47:40>(v7320)
  t386 = extract<39:32>(v7320)
  t387 = extract<31:24>(v7320)
  t388 = extract<23:16>(v7320)
  t389 = extract<15:8>(v7320)
  t390 = extract<63:56>(v7678)
  t391 = extract<55:48>(v7678)
  t392 = extract<47:40>(v7678)
  t393 = extract<39:32>(v7678)
  t394 = extract<31:24>(v7678)
  t395 = extract<23:16>(v7678)
  t396 = extract<15:8>(v7678)
  t397 = extract<31:0>(v7866)
  t398 = extract<63:56>(v7952)
  t399 = extract<55:48>(v7952)
  t400 = extract<47:40>(v7952)
  t401 = extract<39:32>(v7952)
  t402 = extract<31:24>(v7952)
  t403 = extract<23:16>(v7952)
  t404 = extract<15:8>(v7952)
  t405 = extract<63:56>(v8050)
  t406 = extract<55:48>(v8050)
  t407 = extract<47:40>(v8050)
  t408 = extract<39:32>(v8050)
  t409 = extract<31:24>(v8050)
  t410 = extract<23:16>(v8050)
  t411 = extract<15:8>(v8050)
  t412 = extract<63:56>(v8135)
  t413 = extract<55:48>(v8135)
  t414 = extract<47:40>(v8135)
  t415 = extract<39:32>(v8135)
  t416 = extract<31:24>(v8135)
  t417 = extract<23:16>(v8135)
  t418 = extract<15:8>(v8135)
  t419 = (v8166 - 0x1)
  t420 = (0xffffffff + zext<?>(v8205))
  t421 = (v8211 - extract<31:0>(v8196))
  t422 = (v8229 - v8166)
  t423 = (v8220 + zext<?>(v8238))
  t424 = extract<63:56>(v8555)
  t425 = extract<55:48>(v8555)
  t426 = extract<47:40>(v8555)
  t427 = extract<39:32>(v8555)
  t428 = extract<31:24>(v8555)
  t429 = extract<23:16>(v8555)
  t430 = extract<15:8>(v8555)
  t431 = extract<63:56>(v8568)
  t432 = extract<55:48>(v8568)
  t433 = extract<47:40>(v8568)
  t434 = extract<39:32>(v8568)
  t435 = extract<31:24>(v8568)
  t436 = extract<23:16>(v8568)
  t437 = extract<15:8>(v8568)
  t438 = extract<63:56>(v8607)
  t439 = extract<55:48>(v8607)
  t440 = extract<47:40>(v8607)
  t441 = extract<39:32>(v8607)
  t442 = extract<31:24>(v8607)
  t443 = extract<23:16>(v8607)
  t444 = extract<15:8>(v8607)
  t445 = extract<63:56>(v8696)
  t446 = extract<55:48>(v8696)
  t447 = extract<47:40>(v8696)
  t448 = extract<39:32>(v8696)
  t449 = extract<31:24>(v8696)
  t450 = extract<23:16>(v8696)
  t451 = extract<15:8>(v8696)
  t452 = extract<63:56>(v8785)
  t453 = extract<55:48>(v8785)
  t454 = extract<47:40>(v8785)
  t455 = extract<39:32>(v8785)
  t456 = extract<31:24>(v8785)
  t457 = extract<23:16>(v8785)
  t458 = extract<15:8>(v8785)
  t459 = extract<63:56>(v8820)
  t460 = extract<55:48>(v8820)
  t461 = extract<47:40>(v8820)
  t462 = extract<39:32>(v8820)
  t463 = extract<31:24>(v8820)
  t464 = extract<23:16>(v8820)
  t465 = extract<15:8>(v8820)
  t466 = (extract<31:0>(v9013) & 0x7ba602d)
  t467 = (v8997 - v8990)
  t468 = (extract<31:0>(v9006) + zext<?>(v9025))
  t469 = (v8997 - v9040)
  t470 = (v9031 - (v9015 + zext<?>(v9049)))
  t471 = extract<63:56>(v9064)
  t472 = extract<55:48>(v9064)
  t473 = extract<47:40>(v9064)
  t474 = extract<39:32>(v9064)
  t475 = extract<31:24>(v9064)
  t476 = extract<23:16>(v9064)
  t477 = extract<15:8>(v9064)
  t478 = (v9055 + 0x7dd3016)
  t479 = extract<63:56>(v8939)
  t480 = extract<55:48>(v8939)
  t481 = extract<47:40>(v8939)
  t482 = extract<39:32>(v8939)
  t483 = extract<31:24>(v8939)
  t484 = extract<23:16>(v8939)
  t485 = extract<15:8>(v8939)
  t486 = extract<63:56>(v9262)
  t487 = extract<55:48>(v9262)
  t488 = extract<47:40>(v9262)
  t489 = extract<39:32>(v9262)
  t490 = extract<31:24>(v9262)
  t491 = extract<23:16>(v9262)
  t492 = extract<15:8>(v9262)
  t493 = extract<63:56>(v9530)
  t494 = extract<55:48>(v9530)
  t495 = extract<47:40>(v9530)
  t496 = extract<39:32>(v9530)
  t497 = extract<31:24>(v9530)
  t498 = extract<23:16>(v9530)
  t499 = extract<15:8>(v9530)
  t500 = extract<63:56>(v9793)
  t501 = extract<55:48>(v9793)
  t502 = extract<47:40>(v9793)
  t503 = extract<39:32>(v9793)
  t504 = extract<31:24>(v9793)
  t505 = extract<23:16>(v9793)
  t506 = extract<15:8>(v9793)
  t507 = extract<63:56>(v9777)
  t508 = extract<55:48>(v9777)
  t509 = extract<47:40>(v9777)
  t510 = extract<39:32>(v9777)
  t511 = extract<31:24>(v9777)
  t512 = extract<23:16>(v9777)
  t513 = extract<15:8>(v9777)
  t514 = extract<63:56>(v9809)
  t515 = extract<55:48>(v9809)
  t516 = extract<47:40>(v9809)
  t517 = extract<39:32>(v9809)
  t518 = extract<31:24>(v9809)
  t519 = extract<23:16>(v9809)
  t520 = extract<15:8>(v9809)
  t521 = extract<63:56>(v9807)
  t522 = extract<55:48>(v9807)
  t523 = extract<47:40>(v9807)
  t524 = extract<39:32>(v9807)
  t525 = extract<31:24>(v9807)
  t526 = extract<23:16>(v9807)
  t527 = extract<15:8>(v9807)
  t528 = extract<63:56>(v9924)
  t529 = extract<55:48>(v9924)
  t530 = extract<47:40>(v9924)
  t531 = extract<39:32>(v9924)
  t532 = extract<31:24>(v9924)
  t533 = extract<23:16>(v9924)
  t534 = extract<15:8>(v9924)
  t535 = extract<63:56>(v9909)
  t536 = extract<55:48>(v9909)
  t537 = extract<47:40>(v9909)
  t538 = extract<39:32>(v9909)
  t539 = extract<31:24>(v9909)
  t540 = extract<23:16>(v9909)
  t541 = extract<15:8>(v9909)
  t542 = extract<63:56>(v9963)
  t543 = extract<55:48>(v9963)
  t544 = extract<47:40>(v9963)
  t545 = extract<39:32>(v9963)
  t546 = extract<31:24>(v9963)
  t547 = extract<23:16>(v9963)
  t548 = extract<15:8>(v9963)
  t549 = extract<63:56>(v9957)
  t550 = extract<55:48>(v9957)
  t551 = extract<47:40>(v9957)
  t552 = extract<39:32>(v9957)
  t553 = extract<31:24>(v9957)
  t554 = extract<23:16>(v9957)
  t555 = extract<15:8>(v9957)
  t556 = extract<63:56>(v9787)
  t557 = extract<55:48>(v9787)
  t558 = extract<47:40>(v9787)
  t559 = extract<39:32>(v9787)
  t560 = extract<31:24>(v9787)
  t561 = extract<23:16>(v9787)
  t562 = extract<15:8>(v9787)
  t563 = extract<63:56>(v9791)
  t564 = extract<55:48>(v9791)
  t565 = extract<47:40>(v9791)
  t566 = extract<39:32>(v9791)
  t567 = extract<31:24>(v9791)
  t568 = extract<23:16>(v9791)
  t569 = extract<15:8>(v9791)
  t570 = extract<63:56>(v9969)
  t571 = extract<55:48>(v9969)
  t572 = extract<47:40>(v9969)
  t573 = extract<39:32>(v9969)
  t574 = extract<31:24>(v9969)
  t575 = extract<23:16>(v9969)
  t576 = extract<15:8>(v9969)
  t577 = extract<63:56>(v9799)
  t578 = extract<55:48>(v9799)
  t579 = extract<47:40>(v9799)
  t580 = extract<39:32>(v9799)
  t581 = extract<31:24>(v9799)
  t582 = extract<23:16>(v9799)
  t583 = extract<15:8>(v9799)
  t584 = extract<63:56>(v10317)
  t585 = extract<55:48>(v10317)
  t586 = extract<47:40>(v10317)
  t587 = extract<39:32>(v10317)
  t588 = extract<31:24>(v10317)
  t589 = extract<23:16>(v10317)
  t590 = extract<15:8>(v10317)
  t591 = extract<63:56>(v9960)
  t592 = extract<55:48>(v9960)
  t593 = extract<47:40>(v9960)
  t594 = extract<39:32>(v9960)
  t595 = extract<31:24>(v9960)
  t596 = extract<23:16>(v9960)
  t597 = extract<15:8>(v9960)
  t598 = extract<63:56>(v9813)
  t599 = extract<55:48>(v9813)
  t600 = extract<47:40>(v9813)
  t601 = extract<39:32>(v9813)
  t602 = extract<31:24>(v9813)
  t603 = extract<23:16>(v9813)
  t604 = extract<15:8>(v9813)
  t605 = extract<63:56>(v11704)
  t606 = extract<55:48>(v11704)
  t607 = extract<47:40>(v11704)
  t608 = extract<39:32>(v11704)
  t609 = extract<31:24>(v11704)
  t610 = extract<23:16>(v11704)
  t611 = extract<15:8>(v11704)
  t612 = extract<63:56>(v11743)
  t613 = extract<55:48>(v11743)
  t614 = extract<47:40>(v11743)
  t615 = extract<39:32>(v11743)
  t616 = extract<31:24>(v11743)
  t617 = extract<23:16>(v11743)
  t618 = extract<15:8>(v11743)
  t619 = extract<63:56>(v11769)
  t620 = extract<55:48>(v11769)
  t621 = extract<47:40>(v11769)
  t622 = extract<39:32>(v11769)
  t623 = extract<31:24>(v11769)
  t624 = extract<23:16>(v11769)
  t625 = extract<15:8>(v11769)
  t626 = extract<63:56>(v11795)
  t627 = extract<55:48>(v11795)
  t628 = extract<47:40>(v11795)
  t629 = extract<39:32>(v11795)
  t630 = extract<31:24>(v11795)
  t631 = extract<23:16>(v11795)
  t632 = extract<15:8>(v11795)
  t633 = extract<63:56>(v11821)
  t634 = extract<55:48>(v11821)
  t635 = extract<47:40>(v11821)
  t636 = extract<39:32>(v11821)
  t637 = extract<31:24>(v11821)
  t638 = extract<23:16>(v11821)
  t639 = extract<15:8>(v11821)
  t640 = extract<63:56>(v11860)
  t641 = extract<55:48>(v11860)
  t642 = extract<47:40>(v11860)
  t643 = extract<39:32>(v11860)
  t644 = extract<31:24>(v11860)
  t645 = extract<23:16>(v11860)
  t646 = extract<15:8>(v11860)
  t647 = extract<63:56>(v11888)
  t648 = extract<55:48>(v11888)
  t649 = extract<47:40>(v11888)
  t650 = extract<39:32>(v11888)
  t651 = extract<31:24>(v11888)
  t652 = extract<23:16>(v11888)
  t653 = extract<15:8>(v11888)
  t654 = extract<63:56>(v11927)
  t655 = extract<55:48>(v11927)
  t656 = extract<47:40>(v11927)
  t657 = extract<39:32>(v11927)
  t658 = extract<31:24>(v11927)
  t659 = extract<23:16>(v11927)
  t660 = extract<15:8>(v11927)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005f238: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420b51b5: mov rbp, rsp
    rbp = v2770;

    // 0x1420b51bf: mov rdi, r12
    rdi = v2673;

    // 0x1420b51c2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1420b51cd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1420b51eb: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1420b5200: add rcx, qword ptr [r12 + 0x100]
    rcx = t1;

    // 0x1420b520f: mov rsi, r12
    rsi = v2865;

    // 0x1420b5212: sub rsi, rcx
    rsi = t2;

    // 0x1420b521f: add rax, rsi
    rax = t3;

    // 0x1420b5234: mov r8, rdx
    r8 = v2904;

    // 0x1420b524d: mov r11, rdx
    r11 = v2936;

    // 0x1420b5277: add rsi, rcx
    rsi = t4;

    // 0x1420b527e: mov rcx, rdx
    rcx = v2968;

    // 0x1420b5281: or rcx, r8
    rcx = v3002;

    // 0x1420b5284: imul rax, rcx
    rax = v2879;

    // 0x1420b528f: mov rdx, qword ptr [rdi + 0x30]
    rdx = v2050;

    // 0x1420b52b8: mov rdx, qword ptr [rdi + 0x50]
    rdx = v2054;

    // 0x1420b52d3: mov r8, qword ptr [rdi + 0x88]
    r8 = v2058;

    // 0x1420b52da: mov r9, qword ptr [rdi + 0xa8]
    r9 = v2315;

    // 0x1420b5301: mov rdx, qword ptr [rdi + 0xc0]
    rdx = v2390;

    // 0x1420b532b: mov rdx, qword ptr [rdi + 0xf0]
    rdx = v2406;

    // 0x1420b5339: mov rdx, qword ptr [rdi + 0xf8]
    rdx = v2053;

    // 0x1420b5363: mov rdx, qword ptr [rdi + 0x120]
    rdx = v2057;

    // 0x1420b538d: mov rdx, qword ptr [rdi + 0x150]
    rdx = v2403;

    // 0x1420b539b: mov rdx, qword ptr [rdi + 0x158]
    rdx = v2059;

    // 0x1420b53a9: mov rdx, qword ptr [rdi + 0x170]
    rdx = v2049;

    // 0x1420b53f7: or rax, rdi
    rax = v3366;

    // 0x1420b53fa: mov rdi, r12
    rdi = v2865;

    // 0x1420b5400: imul rdi, rcx
    rdi = v3405;

    // 0x1420b5408: mov rcx, r8
    rcx = v3117;

    // 0x1420b540f: mov rax, r8
    rax = v3117;

    // 0x1420b5412: and rax, rdx
    rax = t5;

    // 0x1420b5415: add r8, 0x100
    r8 = t6;

    // 0x1420b541c: and r8, rdx
    r8 = t7;

    // 0x1420b541f: mov rdx, rcx
    rdx = v3419;

    // 0x1420b5422: shr rdx, 0x24
    rdx = t8;

    // 0x1420b5430: mov eax, edx
    rax = t9;

    // 0x1420b5432: adc eax, 0
    rax = t10;

    // 0x1420b5435: shl rax, 0x24
    rax = t11;

    // 0x1420b5439: sub r8, r12
    r8 = t12;

    // 0x1420b543c: add r8, rax
    r8 = t13;

    // 0x1420b5450: mov rdx, r9
    rdx = v3119;

    // 0x1420b5459: sub r11, r8
    r11 = v3542;

    // 0x1420b5466: mov r15, rdi
    r15 = v3417;

    // 0x1420b5469: xor r15, r14
    r15 = v3558;

    // 0x1420b5470: mov rcx, r15
    rcx = v3569;

    // 0x1420b5477: mov r9, r15
    r9 = v3569;

    // 0x1420b549f: mov r15, rdi
    r15 = v3417;

    // 0x1420b54a2: xor r15, r14
    r15 = v3619;

    // 0x1420b54a9: mov rcx, r15
    rcx = v3630;

    // 0x1420b54b0: mov r11, r15
    r11 = v3630;

    // 0x1420b54ce: mov r15, rdi
    r15 = v3417;

    // 0x1420b54d1: xor r15, r14
    r15 = v3677;

    // 0x1420b54d8: mov rcx, r15
    rcx = v3688;

    // 0x1420b54df: mov r13, r15
    r13 = v3688;

    // 0x1420b551a: mov r15, rdi
    r15 = v3417;

    // 0x1420b551d: xor r15, r11
    r15 = v3760;

    // 0x1420b5524: mov rcx, r15
    rcx = v3771;

    // 0x1420b552b: mov r13, r15
    r13 = v3771;

    // 0x1420b5532: shr r13, cl
    r13 = v3786;

    // 0x1420b554c: add r8, r12
    r8 = v2865;

    // 0x1420b554f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2904;

    // 0x1420b55fe: sub rax, rdi
    rax = v4059;

    // 0x1420b560e: mov r11, rsi
    r11 = v3835;

    // 0x1420b5615: add rcx, rdi
    rcx = v4038;

    // 0x1420b5784: mov rdi, rsi
    rdi = v4413;

    // 0x1420b5861: mov r9, qword ptr [rbp - 0x20]
    r9 = v3119;

    // 0x1420b5865: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3301;

    // 0x1420b586c: sub r9, r8
    r9 = t14;

    // 0x1420b586f: add rdx, r9
    rdx = t15;

    // 0x1420b587c: add r11, rdx
    r11 = t16;

    // 0x1420b588c: add rdx, r9
    rdx = t17;

    // 0x1420b588f: imul r11, r13
    r11 = v4663;

    // 0x1420b5893: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2983;

    // 0x1420b5897: sub rdi, r8
    rdi = t18;

    // 0x1420b589a: sub rdi, r11
    rdi = t19;

    // 0x1420b589d: sub rdx, r11
    rdx = t20;

    // 0x1420b58a0: lea r9, [r11 + r8]
    r9 = t21;

    // 0x1420b58a4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2936;

    // 0x1420b58ac: add r9, rdi
    r9 = v4718;

    // 0x1420b58af: sub rdx, rdi
    rdx = v4710;

    // 0x1420b58bc: add r8, rdx
    r8 = t22;

    // 0x1420b58c9: mov rdi, r10
    rdi = v2846;

    // 0x1420b58ec: imul r10, r13
    r10 = v4782;

    // 0x1420b5910: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4535;

    // 0x1420b5914: mov rcx, qword ptr [rcx + r12]
    rcx = v4090;

    // 0x1420b591c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4550;

    // 0x1420b5920: mov rcx, qword ptr [rcx + r12]
    rcx = v4090;

    // 0x1420b5928: mov rcx, qword ptr [r14 + r12]
    rcx = v4090;

    // 0x1420b5933: mov rcx, qword ptr [r15 + r12]
    rcx = v4090;

    // 0x1420b593e: mov rcx, qword ptr [rsi + r12]
    rcx = v4090;

    // 0x1420b5949: mov rax, qword ptr [rax + r12]
    rax = v4090;

    // 0x1420b5955: mov r14, rbx
    r14 = v4720;

    // 0x1420b595b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3119;

    // 0x1420b595f: sub r12, r11
    r12 = v4917;

    // 0x1420b5975: add r10, r11
    r10 = v4953;

    // 0x1420b5978: mov r15, qword ptr [rbp - 0x10]
    r15 = v2904;

    // 0x1420b5980: add r10, rax
    r10 = v4961;

    // 0x1420b59b4: imul rdx, r13
    rdx = v5022;

    // 0x1420b59c5: mov r12, rdi
    r12 = v4754;

    // 0x1420b59f6: add rcx, rdi
    rcx = v5089;

    // 0x1420b5a0a: mov r11, qword ptr [rbp - 0x48]
    r11 = v3117;

    // 0x1420b5a0e: mov rax, r11
    rax = v5122;

    // 0x1420b5a11: xor rax, rdx
    rax = t23;

    // 0x1420b5a14: imul rax, rdx
    rax = t24;

    // 0x1420b5a18: mov rcx, rax
    rcx = v5133;

    // 0x1420b5a1b: shr rcx, 0x3c
    rcx = t25;

    // 0x1420b5a1f: mov rdi, rax
    rdi = v5133;

    // 0x1420b5a22: shr rdi, 0x20
    rdi = t26;

    // 0x1420b5a26: shr rdi, cl
    rdi = t27;

    // 0x1420b5a29: xor rdi, rax
    rdi = t28;

    // 0x1420b5a2c: mov rbx, rdi
    rbx = v5162;

    // 0x1420b5a39: mov r10, r11
    r10 = v5122;

    // 0x1420b5a3c: xor r10, rdi
    r10 = t29;

    // 0x1420b5a3f: imul r10, rdi
    r10 = t30;

    // 0x1420b5a43: mov rcx, r10
    rcx = v5182;

    // 0x1420b5a46: shr rcx, 0x3c
    rcx = t31;

    // 0x1420b5a4a: mov rax, r10
    rax = v5182;

    // 0x1420b5a4d: shr rax, 0x20
    rax = t32;

    // 0x1420b5a51: shr rax, cl
    rax = t33;

    // 0x1420b5a54: imul rbx, rdx
    rbx = t34;

    // 0x1420b5a58: xor rax, r10
    rax = t35;

    // 0x1420b5a5b: imul rax, rdi
    rax = t36;

    // 0x1420b5a69: mov rdi, r11
    rdi = v5122;

    // 0x1420b5a6c: mov rsi, r11
    rsi = v5122;

    // 0x1420b5a6f: xor rdi, rdx
    rdi = t37;

    // 0x1420b5a72: imul rdi, rdx
    rdi = t38;

    // 0x1420b5a76: mov rcx, rdi
    rcx = v5239;

    // 0x1420b5a79: shr rcx, 0x3c
    rcx = t39;

    // 0x1420b5a7d: mov r10, rdi
    r10 = v5239;

    // 0x1420b5a80: shr r10, 0x20
    r10 = t40;

    // 0x1420b5a84: shr r10, cl
    r10 = t41;

    // 0x1420b5a87: xor r10, rdi
    r10 = t42;

    // 0x1420b5a8a: imul r10, rdx
    r10 = t43;

    // 0x1420b5a8e: xor r10, rax
    r10 = t44;

    // 0x1420b5a9b: xor r11, r10
    r11 = t45;

    // 0x1420b5aa8: mov rdi, rsi
    rdi = v5230;

    // 0x1420b5aab: xor rdi, rdx
    rdi = t46;

    // 0x1420b5aae: imul rdi, rdx
    rdi = t47;

    // 0x1420b5ab2: mov rcx, rdi
    rcx = v5306;

    // 0x1420b5ab5: shr rcx, 0x3c
    rcx = t48;

    // 0x1420b5ab9: mov r10, rdi
    r10 = v5306;

    // 0x1420b5abc: shr r10, 0x20
    r10 = t49;

    // 0x1420b5ac0: shr r10, cl
    r10 = t50;

    // 0x1420b5ac3: xor r10, rdi
    r10 = t51;

    // 0x1420b5ac6: imul r10, rdx
    r10 = t52;

    // 0x1420b5aca: xor r10, rax
    r10 = t53;

    // 0x1420b5ad7: xor rcx, r10
    rcx = t54;

    // 0x1420b5ade: xor rbx, rax
    rbx = t55;

    // 0x1420b5af2: add rdx, rbx
    rdx = t56;

    // 0x1420b5af7: or rcx, r11
    rcx = t57;

    // 0x1420b5afa: sete dil
    rdi = t58;

    // 0x1420b5b08: mov r11, rsi
    r11 = v5230;

    // 0x1420b5b0b: xor r11, r10
    r11 = t59;

    // 0x1420b5b0e: imul r11, r10
    r11 = t60;

    // 0x1420b5b12: mov rcx, r11
    rcx = v5421;

    // 0x1420b5b15: shr rcx, 0x3c
    rcx = t61;

    // 0x1420b5b19: mov rbx, r11
    rbx = v5421;

    // 0x1420b5b1c: shr rbx, 0x20
    rbx = t62;

    // 0x1420b5b20: shr rbx, cl
    rbx = t63;

    // 0x1420b5b23: xor rbx, r11
    rbx = t64;

    // 0x1420b5b26: imul rbx, r10
    rbx = t65;

    // 0x1420b5b2a: xor rbx, rax
    rbx = t66;

    // 0x1420b5b43: sete al
    rax = t67;

    // 0x1420b5b46: and eax, edi
    rax = t68;

    // 0x1420b5b48: mov r11, rax
    r11 = v5485;

    // 0x1420b5b5c: mov rsi, r15
    rsi = v5478;

    // 0x1420b5b5f: xor rsi, rdi
    rsi = v5505;

    // 0x1420b5b66: mov rcx, rsi
    rcx = v5516;

    // 0x1420b5b6d: mov rax, rsi
    rax = v5516;

    // 0x1420b5b84: mov r10, r15
    r10 = v5478;

    // 0x1420b5b87: xor r10, r9
    r10 = v5552;

    // 0x1420b5b8e: mov rcx, r10
    rcx = v5563;

    // 0x1420b5b95: mov rsi, r10
    rsi = v5563;

    // 0x1420b5bb7: mov r9, r15
    r9 = v5478;

    // 0x1420b5bba: xor r9, rdi
    r9 = v5614;

    // 0x1420b5bc1: mov rcx, r9
    rcx = v5625;

    // 0x1420b5bc8: mov r10, r9
    r10 = v5625;

    // 0x1420b5bf6: imul rdx, r11
    rdx = t69;

    // 0x1420b5c0a: sub rax, rdx
    rax = t70;

    // 0x1420b5c18: imul rax, r8
    rax = v5705;

    // 0x1420b5c2d: mov r10, r15
    r10 = v5478;

    // 0x1420b5c30: xor r10, r9
    r10 = v5739;

    // 0x1420b5c37: mov rcx, r10
    rcx = v5750;

    // 0x1420b5c3e: mov r11, r10
    r11 = v5750;

    // 0x1420b5c69: mov r10, r8
    r10 = v5821;

    // 0x1420b5c76: mov r9, r15
    r9 = v5478;

    // 0x1420b5c79: xor r9, r8
    r9 = v5825;

    // 0x1420b5c80: mov rcx, r9
    rcx = v5836;

    // 0x1420b5c87: mov r11, r9
    r11 = v5836;

    // 0x1420b5cb0: add rax, rdx
    rax = t71;

    // 0x1420b5cb3: mov rcx, r11
    rcx = v5896;

    // 0x1420b5cb6: sub rcx, rax
    rcx = t72;

    // 0x1420b5cc3: add rdx, rcx
    rdx = t73;

    // 0x1420b5cca: add rdx, rax
    rdx = v5914;

    // 0x1420b5ccd: mov rbx, rdx
    rbx = v5946;

    // 0x1420b5cda: mov r8, r15
    r8 = v5478;

    // 0x1420b5cdd: xor r8, rdx
    r8 = v5956;

    // 0x1420b5ce4: mov rcx, r8
    rcx = v5967;

    // 0x1420b5ceb: mov rax, r8
    rax = v5967;

    // 0x1420b5cf2: shr rax, cl
    rax = v5982;

    // 0x1420b5cff: mov r10, r15
    r10 = v5478;

    // 0x1420b5d02: xor r10, r9
    r10 = v5996;

    // 0x1420b5d09: mov rcx, r10
    rcx = v6007;

    // 0x1420b5d10: mov rdi, r10
    rdi = v6007;

    // 0x1420b5d42: mov rsi, r15
    rsi = v5478;

    // 0x1420b5d45: mov rdx, r15
    rdx = v5478;

    // 0x1420b5d48: xor rdx, rax
    rdx = v6074;

    // 0x1420b5d4f: mov rcx, rdx
    rcx = v6087;

    // 0x1420b5d56: mov r9, rdx
    r9 = v6087;

    // 0x1420b5d81: mov r11, r14
    r11 = v4915;

    // 0x1420b5d91: sub rdx, rbx
    rdx = t74;

    // 0x1420b5da2: mov r14, rdx
    r14 = v6188;

    // 0x1420b5db5: mov r9, r15
    r9 = v5478;

    // 0x1420b5db8: xor r9, r8
    r9 = v6203;

    // 0x1420b5dbf: mov rcx, r9
    rcx = v6214;

    // 0x1420b5dc6: mov r10, r9
    r10 = v6214;

    // 0x1420b5df7: mov rdx, rcx
    rdx = v6284;

    // 0x1420b5e0b: mov r8, r15
    r8 = v5478;

    // 0x1420b5e0e: xor r8, rax
    r8 = v6304;

    // 0x1420b5e15: mov rcx, r8
    rcx = v6315;

    // 0x1420b5e1c: mov r9, r8
    r9 = v6315;

    // 0x1420b5e37: mov rax, r9
    rax = v6355;

    // 0x1420b5e3a: sub rax, rbx
    rax = t75;

    // 0x1420b5e41: mov r11, r14
    r11 = v6192;

    // 0x1420b5e48: sub rax, r14
    rax = v6375;

    // 0x1420b5e55: add r9, rax
    r9 = t76;

    // 0x1420b5e62: mov r8, r15
    r8 = v5478;

    // 0x1420b5e65: xor r8, rdi
    r8 = v6425;

    // 0x1420b5e6c: mov rcx, r8
    rcx = v6436;

    // 0x1420b5e73: mov rax, r8
    rax = v6436;

    // 0x1420b5e8a: mov r10, r15
    r10 = v5478;

    // 0x1420b5e8d: xor r10, r8
    r10 = v6472;

    // 0x1420b5e94: mov rcx, r10
    rcx = v6483;

    // 0x1420b5e9b: mov r13, r10
    r13 = v6483;

    // 0x1420b5ebb: mov r14, qword ptr [rbp - 0x10]
    r14 = v2904;

    // 0x1420b5ec6: add r10, rbx
    r10 = v5954;

    // 0x1420b5ed3: sub r15, r10
    r15 = t77;

    // 0x1420b5f07: mov r8, rsi
    r8 = v6076;

    // 0x1420b5f0a: xor r8, rax
    r8 = v6613;

    // 0x1420b5f11: mov rcx, r8
    rcx = v6624;

    // 0x1420b5f18: mov rbx, r8
    rbx = v6624;

    // 0x1420b5f36: mov r12, qword ptr [rbp - 0x170]
    r12 = v2792;

    // 0x1420b5f45: mov rax, rcx
    rax = v6690;

    // 0x1420b5f56: mov r8, rsi
    r8 = v6076;

    // 0x1420b5f59: xor r8, rdi
    r8 = v6705;

    // 0x1420b5f60: mov rcx, r8
    rcx = v6716;

    // 0x1420b5f67: mov rbx, r8
    rbx = v6716;

    // 0x1420b5f9f: mov rax, rsi
    rax = v6076;

    // 0x1420b5fa2: mov rdi, rsi
    rdi = v6076;

    // 0x1420b5fac: xor rax, r8
    rax = v6796;

    // 0x1420b5fb3: mov rcx, rax
    rcx = v6820;

    // 0x1420b5fba: mov rbx, rax
    rbx = v6820;

    // 0x1420b5fd5: sub rbx, qword ptr [rbp - 0x50]
    rbx = t78;

    // 0x1420b5fd9: sub rbx, qword ptr [rbp - 0x58]
    rbx = v6878;

    // 0x1420b5fdd: sub rbx, qword ptr [rbp - 0x40]
    rbx = v6886;

    // 0x1420b5fe1: sub rbx, r15
    rbx = v6894;

    // 0x1420b5fee: add rdx, rbx
    rdx = t79;

    // 0x1420b5ff1: add r10, qword ptr [rbp - 0x108]
    r10 = t80;

    // 0x1420b5ff8: add r10, r15
    r10 = v6920;

    // 0x1420b6005: add rcx, r10
    rcx = t81;

    // 0x1420b6017: add rcx, rdx
    rcx = v6938;

    // 0x1420b6021: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3288;

    // 0x1420b6028: sub rdi, rcx
    rdi = t82;

    // 0x1420b602b: imul rdi, qword ptr [rbp - 0xf8]
    rdi = v6991;

    // 0x1420b6033: add rdi, rcx
    rdi = t83;

    // 0x1420b6036: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2807;

    // 0x1420b603d: sub rsi, rdi
    rsi = t84;

    // 0x1420b6040: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5867;

    // 0x1420b6047: mov rcx, r15
    rcx = v7021;

    // 0x1420b604e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3117;

    // 0x1420b6052: sub rdx, rdi
    rdx = t85;

    // 0x1420b6055: add rdi, rcx
    rdi = v7003;

    // 0x1420b6058: sub rdx, rcx
    rdx = v7031;

    // 0x1420b605b: sub rsi, rcx
    rsi = v7013;

    // 0x1420b605e: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6175;

    // 0x1420b6069: add rdi, rdx
    rdi = v7039;

    // 0x1420b606c: sub rsi, rdx
    rsi = v7055;

    // 0x1420b606f: mov rcx, rax
    rcx = v6948;

    // 0x1420b6072: or rcx, r11
    rcx = v6573;

    // 0x1420b6079: mov rdx, rcx
    rdx = v7087;

    // 0x1420b607c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v6284;

    // 0x1420b6083: or rdx, r11
    rdx = v7107;

    // 0x1420b608a: mov r13, rdx
    r13 = v7109;

    // 0x1420b6091: add rsi, rdi
    rsi = v7069;

    // 0x1420b60a6: mov r10, qword ptr [rbp - 0x68]
    r10 = v2833;

    // 0x1420b60aa: sub r8, r10
    r8 = v7154;

    // 0x1420b60b2: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2820;

    // 0x1420b60b6: sbb rcx, rdx
    rcx = v7166;

    // 0x1420b60bd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2904;

    // 0x1420b60c8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6690;

    // 0x1420b60d0: mov r9, qword ptr [rbp - 0x118]
    r9 = v5043;

    // 0x1420b60e0: mov rax, r8
    rax = v7158;

    // 0x1420b60e7: mov r8, rdi
    r8 = v7216;

    // 0x1420b60ea: add rax, r10
    rax = v7156;

    // 0x1420b6103: mov rdi, qword ptr [rbp - 0x188]
    rdi = v2968;

    // 0x1420b610a: or rdi, rax
    rdi = v7286;

    // 0x1420b610d: mov rcx, r13
    rcx = v7120;

    // 0x1420b6110: or rcx, rdi
    rcx = v7288;

    // 0x1420b6113: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3026;

    // 0x1420b611a: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4038;

    // 0x1420b6121: sub rdx, rsi
    rdx = v7304;

    // 0x1420b6124: imul rdx, rcx
    rdx = v7308;

    // 0x1420b6128: add rdx, rsi
    rdx = v7316;

    // 0x1420b613c: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3052;

    // 0x1420b6143: sub rsi, rdx
    rsi = v7341;

    // 0x1420b614b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3039;

    // 0x1420b614f: sbb r10, rcx
    r10 = v7353;

    // 0x1420b615a: add rsi, rdx
    rsi = v7343;

    // 0x1420b6168: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3065;

    // 0x1420b616f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4885;

    // 0x1420b6179: mov r10, qword ptr [rbp - 0x40]
    r10 = v7087;

    // 0x1420b6181: add rdx, rcx
    rdx = v7411;

    // 0x1420b618b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4598;

    // 0x1420b6192: or rcx, rax
    rcx = v7279;

    // 0x1420b6195: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3197;

    // 0x1420b619c: mov rax, qword ptr [rbp - 0x78]
    rax = v3078;

    // 0x1420b61a0: sub rax, rdx
    rax = v7459;

    // 0x1420b61a3: mov rsi, r11
    rsi = v7107;

    // 0x1420b61a6: or rsi, rbx
    rsi = v7063;

    // 0x1420b61ad: or rcx, r15
    rcx = v7021;

    // 0x1420b61b0: or rcx, rsi
    rcx = v7471;

    // 0x1420b61b7: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6076;

    // 0x1420b61be: sub r14, rdx
    r14 = v7507;

    // 0x1420b61c1: sub r14, rcx
    r14 = v7509;

    // 0x1420b61c4: add rcx, rdx
    rcx = v7457;

    // 0x1420b61cb: mov rbx, r10
    rbx = v7423;

    // 0x1420b61ce: add r14, rcx
    r14 = v7525;

    // 0x1420b61db: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3104;

    // 0x1420b61df: sub rsi, rcx
    rsi = v7549;

    // 0x1420b61e7: mov rax, qword ptr [rbp - 0x88]
    rax = v3091;

    // 0x1420b61ee: sbb r10, rax
    r10 = v7561;

    // 0x1420b61f9: add rsi, rcx
    rsi = v7551;

    // 0x1420b6214: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3119;

    // 0x1420b622d: add rsi, rcx
    rsi = v7621;

    // 0x1420b6239: mov rax, qword ptr [rbp - 0x48]
    rax = v3117;

    // 0x1420b623d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4872;

    // 0x1420b6244: sub rcx, rax
    rcx = t86;

    // 0x1420b624b: add rcx, rax
    rcx = v7662;

    // 0x1420b625a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3145;

    // 0x1420b6261: sub rsi, rcx
    rsi = v7697;

    // 0x1420b6269: mov rax, qword ptr [rbp - 0x98]
    rax = v3132;

    // 0x1420b6270: sbb r10, rax
    r10 = v7709;

    // 0x1420b627b: add rsi, rcx
    rsi = v7699;

    // 0x1420b6299: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3184;

    // 0x1420b62a0: sub rsi, rcx
    rsi = v7769;

    // 0x1420b62a8: mov rax, qword ptr [rbp - 0xa8]
    rax = v3171;

    // 0x1420b62af: sbb r15, rax
    r15 = v7781;

    // 0x1420b62ba: add rsi, rcx
    rsi = v7771;

    // 0x1420b62e1: add rdx, rcx
    rdx = v7839;

    // 0x1420b62e4: or rdi, r11
    rdi = v7288;

    // 0x1420b62e7: imul rdi, rdx
    rdi = v7847;

    // 0x1420b62eb: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3301;

    // 0x1420b62f2: mov edx, r13d
    rdx = t87;

    // 0x1420b62ff: imul rsi, rdx
    rsi = t88;

    // 0x1420b6303: add rsi, rcx
    rsi = t89;

    // 0x1420b6306: sub rsi, rdi
    rsi = t90;

    // 0x1420b6319: mov r10, rbx
    r10 = v7537;

    // 0x1420b6320: add rax, rsi
    rax = v7913;

    // 0x1420b632a: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3210;

    // 0x1420b6331: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4898;

    // 0x1420b6335: sub rcx, rax
    rcx = t91;

    // 0x1420b633c: add rcx, rax
    rcx = v7936;

    // 0x1420b634d: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3236;

    // 0x1420b6354: sub rbx, rcx
    rbx = v7973;

    // 0x1420b635c: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3223;

    // 0x1420b6363: sbb r11, rax
    r11 = v7985;

    // 0x1420b636e: mov rdx, r8
    rdx = v7233;

    // 0x1420b6375: add rbx, rcx
    rbx = v7975;

    // 0x1420b637b: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3249;

    // 0x1420b6382: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4846;

    // 0x1420b6386: sub rcx, rax
    rcx = t92;

    // 0x1420b638d: add rcx, rax
    rcx = v8034;

    // 0x1420b639e: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3275;

    // 0x1420b63a5: sub r9, rcx
    r9 = v8071;

    // 0x1420b63ad: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3262;

    // 0x1420b63b4: sbb r8, rax
    r8 = v8083;

    // 0x1420b63bf: add r9, rcx
    r9 = v8073;

    // 0x1420b63c5: mov rax, qword ptr [rbp - 0x38]
    rax = v4831;

    // 0x1420b63c9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3288;

    // 0x1420b63d0: sub rax, rcx
    rax = t93;

    // 0x1420b63d7: add rax, rcx
    rax = v8121;

    // 0x1420b63de: mov rax, r13
    rax = v7866;

    // 0x1420b63e1: neg rax
    rax = t94;

    // 0x1420b63ee: and rax, rdi
    rax = t95;

    // 0x1420b63f1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6076;

    // 0x1420b63f8: mov rcx, rsi
    rcx = v8173;

    // 0x1420b63fb: sub rcx, r13
    rcx = t96;

    // 0x1420b63fe: mov rdx, rsi
    rdx = v8173;

    // 0x1420b6405: mov rsi, r13
    rsi = v7866;

    // 0x1420b6408: shr rsi, 0x25
    rsi = t97;

    // 0x1420b6410: adc edx, -1
    rdx = t98;

    // 0x1420b6413: sub edx, esi
    rdx = t99;

    // 0x1420b6415: and rcx, rdi
    rcx = t100;

    // 0x1420b641b: adc edx, 0
    rdx = t101;

    // 0x1420b6428: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4975;

    // 0x1420b642f: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5101;

    // 0x1420b643a: shl rdx, 0x25
    rdx = t102;

    // 0x1420b643e: or rdx, rcx
    rdx = t103;

    // 0x1420b644b: mov rax, rdx
    rax = v8277;

    // 0x1420b644e: xor rax, r10
    rax = t104;

    // 0x1420b6451: imul rax, r10
    rax = t105;

    // 0x1420b6455: mov rcx, rax
    rcx = v8295;

    // 0x1420b6458: shr rcx, 0x3c
    rcx = t106;

    // 0x1420b645c: mov rsi, rax
    rsi = v8295;

    // 0x1420b645f: shr rsi, 0x20
    rsi = t107;

    // 0x1420b6463: shr rsi, cl
    rsi = t108;

    // 0x1420b6466: xor rsi, rax
    rsi = t109;

    // 0x1420b6473: mov r13, rdx
    r13 = v8277;

    // 0x1420b6476: xor r13, rdi
    r13 = t110;

    // 0x1420b6479: imul r13, rdi
    r13 = t111;

    // 0x1420b647d: mov rcx, r13
    rcx = v8342;

    // 0x1420b6480: shr rcx, 0x3c
    rcx = t112;

    // 0x1420b6484: mov rax, r13
    rax = v8342;

    // 0x1420b6487: shr rax, 0x20
    rax = t113;

    // 0x1420b648b: shr rax, cl
    rax = t114;

    // 0x1420b648e: imul rsi, r10
    rsi = t115;

    // 0x1420b6492: xor rax, r13
    rax = t116;

    // 0x1420b6495: imul rax, rdi
    rax = t117;

    // 0x1420b6499: xor rax, rsi
    rax = t118;

    // 0x1420b64a6: mov r10, rdx
    r10 = v8277;

    // 0x1420b64a9: xor r10, rdi
    r10 = t119;

    // 0x1420b64ac: imul r10, rdi
    r10 = t120;

    // 0x1420b64b0: mov rcx, r10
    rcx = v8404;

    // 0x1420b64b3: shr rcx, 0x3c
    rcx = t121;

    // 0x1420b64b7: mov r13, r10
    r13 = v8404;

    // 0x1420b64ba: shr r13, 0x20
    r13 = t122;

    // 0x1420b64be: shr r13, cl
    r13 = t123;

    // 0x1420b64cb: xor rcx, rax
    rcx = t124;

    // 0x1420b64ce: xor r13, r10
    r13 = t125;

    // 0x1420b64d1: imul r13, rdi
    r13 = t126;

    // 0x1420b64d5: xor r13, rsi
    r13 = t127;

    // 0x1420b64e2: xor r10, r13
    r10 = t128;

    // 0x1420b64e5: or r10, rcx
    r10 = t129;

    // 0x1420b64f2: xor rdx, rax
    rdx = t130;

    // 0x1420b64f5: imul rdx, rax
    rdx = t131;

    // 0x1420b64f9: mov rcx, rdx
    rcx = v8485;

    // 0x1420b64fc: shr rcx, 0x3c
    rcx = t132;

    // 0x1420b6500: mov rdi, rdx
    rdi = v8485;

    // 0x1420b6503: shr rdi, 0x20
    rdi = t133;

    // 0x1420b6507: shr rdi, cl
    rdi = t134;

    // 0x1420b650a: xor rdi, rdx
    rdi = t135;

    // 0x1420b650d: imul rdi, rax
    rdi = t136;

    // 0x1420b6511: xor rdi, rsi
    rdi = t137;

    // 0x1420b651e: xor rcx, rdi
    rcx = t138;

    // 0x1420b6523: or rcx, r10
    rcx = t139;

    // 0x1420b6526: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6970;

    // 0x1420b6531: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7133;

    // 0x1420b653d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7235;

    // 0x1420b6546: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7254;

    // 0x1420b654f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7320;

    // 0x1420b655b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7373;

    // 0x1420b6564: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7392;

    // 0x1420b656d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7429;

    // 0x1420b657e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7581;

    // 0x1420b6587: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7600;

    // 0x1420b6593: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7678;

    // 0x1420b65a2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7641;

    // 0x1420b65ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7729;

    // 0x1420b65bd: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7748;

    // 0x1420b65cc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7801;

    // 0x1420b65e3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7917;

    // 0x1420b65f2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7952;

    // 0x1420b660e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8050;

    // 0x1420b662a: setne al
    rax = t140;

    // 0x1420b662d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3301;

    // 0x1420b6634: mov rcx, rdx
    rcx = v8857;

    // 0x1420b6637: and rcx, 0xffffffffffffff00
    rcx = t141;

    // 0x1420b663e: or rax, rcx
    rax = t142;

    // 0x1420b6641: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5713;

    // 0x1420b6648: mov rcx, r10
    rcx = v8875;

    // 0x1420b664b: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5867;

    // 0x1420b6652: or rcx, r11
    rcx = v8877;

    // 0x1420b6655: or rcx, qword ptr [rbp - 0x78]
    rcx = v8881;

    // 0x1420b6659: sub rdx, rax
    rdx = t143;

    // 0x1420b665c: imul rdx, rcx
    rdx = v8895;

    // 0x1420b6660: mov r9, qword ptr [rbp - 0x178]
    r9 = v4859;

    // 0x1420b6667: sub r9, rax
    r9 = t144;

    // 0x1420b666a: add rax, rdx
    rax = t145;

    // 0x1420b666d: sub r9, rdx
    r9 = t146;

    // 0x1420b6670: mov r14, qword ptr [rbp - 0x40]
    r14 = v7087;

    // 0x1420b6678: add r9, rax
    r9 = v8917;

    // 0x1420b6685: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3117;

    // 0x1420b6689: and rcx, rdi
    rcx = t147;

    // 0x1420b668c: add rcx, rcx
    rcx = t148;

    // 0x1420b6699: add rax, rdi
    rax = t149;

    // 0x1420b669c: mov rdx, rax
    rdx = v8968;

    // 0x1420b669f: sub rax, rcx
    rax = t150;

    // 0x1420b66a2: mov rcx, rdi
    rcx = v8949;

    // 0x1420b66af: and rcx, rbx
    rcx = t151;

    // 0x1420b66b2: and rdx, rbx
    rdx = t152;

    // 0x1420b66b5: mov rsi, rdi
    rsi = v8949;

    // 0x1420b66b8: shr rsi, 0x25
    rsi = t153;

    // 0x1420b66bc: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v3458;

    // 0x1420b66c3: and r8d, 0x7ba602d
    r8 = t154;

    // 0x1420b66cd: adc esi, 0
    rsi = t155;

    // 0x1420b66d0: and rax, rbx
    rax = t156;

    // 0x1420b66d6: sbb esi, r8d
    rsi = t157;

    // 0x1420b66d9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8135;

    // 0x1420b66e5: add esi, 0x7dd3016
    rsi = t158;

    // 0x1420b66eb: shl rsi, 0x25
    rsi = t159;

    // 0x1420b66ef: or rsi, rax
    rsi = t160;

    // 0x1420b66f2: mov rax, rdi
    rax = v8949;

    // 0x1420b66f5: sub rax, rsi
    rax = t161;

    // 0x1420b66f8: imul rax, r10
    rax = v9102;

    // 0x1420b66fc: add rax, rsi
    rax = t162;

    // 0x1420b66ff: mov rdx, rax
    rdx = v9114;

    // 0x1420b6702: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6076;

    // 0x1420b671a: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v3314;

    // 0x1420b6721: sub rsi, rdx
    rsi = t163;

    // 0x1420b6724: mov rcx, r11
    rcx = v8879;

    // 0x1420b6742: sub rax, rdx
    rax = t164;

    // 0x1420b6745: add rax, rdi
    rax = v9194;

    // 0x1420b6748: add rdx, rcx
    rdx = v9122;

    // 0x1420b674b: sub rax, rcx
    rax = v9202;

    // 0x1420b674e: sub rsi, rcx
    rsi = v9139;

    // 0x1420b6751: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6175;

    // 0x1420b675c: add rdx, rax
    rdx = v9210;

    // 0x1420b675f: mov rcx, rsi
    rcx = v9226;

    // 0x1420b6762: sub rcx, rax
    rcx = v9248;

    // 0x1420b676a: add rcx, rdx
    rcx = v9240;

    // 0x1420b677f: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v3340;

    // 0x1420b6786: sub rax, rsi
    rax = v9283;

    // 0x1420b678e: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3327;

    // 0x1420b6795: sbb rcx, rdx
    rcx = v9295;

    // 0x1420b6798: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7233;

    // 0x1420b67a4: add rax, rsi
    rax = v9285;

    // 0x1420b67c4: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2794;

    // 0x1420b67ea: mov r9, r11
    r9 = v8879;

    // 0x1420b67fa: sub rsi, rax
    rsi = v9357;

    // 0x1420b6800: mov r11, qword ptr [rbp - 0xe8]
    r11 = v6284;

    // 0x1420b680b: mov rdi, rsi
    rdi = v9401;

    // 0x1420b680e: sub rdi, rcx
    rdi = v9423;

    // 0x1420b682d: sub rsi, rcx
    rsi = v9447;

    // 0x1420b6830: sub rsi, r8
    rsi = v9455;

    // 0x1420b6845: add rcx, rax
    rcx = v9385;

    // 0x1420b6848: add rcx, r8
    rcx = v9443;

    // 0x1420b6855: add rax, rcx
    rax = v9501;

    // 0x1420b6858: add rax, rdi
    rax = v9503;

    // 0x1420b6863: add rdx, qword ptr [rbp - 0x180]
    rdx = t165;

    // 0x1420b687c: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5485;

    // 0x1420b6883: imul rax, rcx
    rax = t166;

    // 0x1420b6891: imul rdx, rcx
    rdx = t167;

    // 0x1420b689f: add rcx, rdx
    rcx = t168;

    // 0x1420b68a2: imul rcx, r10
    rcx = v9565;

    // 0x1420b68a6: sub rdx, rcx
    rdx = t169;

    // 0x1420b68b3: add rsi, rdx
    rsi = t170;

    // 0x1420b68ba: sub rdx, rsi
    rdx = v9577;

    // 0x1420b68c7: add rdi, rdx
    rdi = t171;

    // 0x1420b68ce: sub rdx, rdi
    rdx = v9599;

    // 0x1420b68db: add r8, rdx
    r8 = t172;

    // 0x1420b68e2: sub rdx, r8
    rdx = v9621;

    // 0x1420b68ef: add r9, rdx
    r9 = t173;

    // 0x1420b68f6: add rax, qword ptr [rbp - 0x110]
    rax = t174;

    // 0x1420b68fd: add rax, rcx
    rax = t175;

    // 0x1420b6900: add rax, rsi
    rax = v9673;

    // 0x1420b6903: add rax, rdi
    rax = v9681;

    // 0x1420b6906: add rax, r8
    rax = v9689;

    // 0x1420b6909: add rax, r9
    rax = v9697;

    // 0x1420b690c: add rax, qword ptr [r12]
    rax = t176;

    // 0x1420b691a: add rcx, rax
    rcx = t177;

    // 0x1420b6924: pop rbp
    rbp = v2057;

    // 0x14042ccf6: mov rsp, r12
    rsp = v6673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8568;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8607;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8646;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7539;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8696;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8772;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8785;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8820;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9064;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8939;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9262;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v9757;

    // 0x1401b0df3: mov r8, rcx
    r8 = v9757;

    // 0x1401b0df6: imul r8, rax
    r8 = t178;

    // 0x1401b0dfa: mov r14, r8
    r14 = v9909;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t179;

    // 0x1401b0e01: mov rcx, r8
    rcx = v9909;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t180;

    // 0x1401b0e08: mov r15, r14
    r15 = v9915;

    // 0x1401b0e0b: shr r15, cl
    r15 = t181;

    // 0x1401b0fb1: pop rbx
    rbx = v9807;

    // 0x1401b0fb2: pop rdi
    rdi = v9809;

    // 0x1401b0fb3: pop rsi
    rsi = v9777;

    // 0x1401b0fb4: pop r14
    r14 = v9769;

    // 0x1401b0fb6: pop r15
    r15 = v9793;

    // 0x14038d0ae: pop rax
    rax = v9905;

    // 0x14038d0c9: pop rax
    rax = v10195;

    // 0x14038d18b: pop rbx
    rbx = v9957;

    // 0x14038d18c: pop rax
    rax = v10242;

    // 0x14016d5a5: mov rax, qword ptr [r12]
    rax = v10591;

    // 0x14080b69d: mov rbp, rsp
    rbp = v10684;

    // 0x14080b6a0: sub rsp, 0x6b0
    rsp = 0x7fff001fe780;

    // 0x14080b6ac: mov r15, qword ptr [r12 + 0xa8]
    r15 = v10229;

    // 0x14080b6b4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v10645;

    // 0x14080b737: mov rax, r14
    rax = v10706;

    // 0x14080b74d: mov rdx, r10
    rdx = v10916;

    // 0x14080b76a: mov rcx, r10
    rcx = v10916;

    // 0x14080b784: mov rcx, r10
    rcx = v10916;

    // 0x14080b79f: mov rcx, r14
    rcx = v10706;

    // 0x14080b7b1: or rax, rcx
    rax = v11067;

    // 0x14080b7ce: or rax, rcx
    rax = v11083;

    // 0x14080b7d1: mov rcx, r10
    rcx = v10916;

    // 0x14080b7df: mov rdx, rcx
    rdx = v11108;

    // 0x14080b7e6: or rdx, rax
    rdx = v11099;

    // 0x14080b7e9: mov rcx, r10
    rcx = v10916;

    // 0x14080b7f0: mov rax, rcx
    rax = v11144;

    // 0x14080b7f3: mov r8, rcx
    r8 = v11144;

    // 0x14080b80e: or rdx, rax
    rdx = v11166;

    // 0x14080b81b: mov rsi, rdx
    rsi = v11182;

    // 0x14080b81e: mov r9, rdx
    r9 = v11182;

    // 0x14080b821: xor rsi, rax
    rsi = v11189;

    // 0x14080b828: mov rcx, rsi
    rcx = v11202;

    // 0x14080b82f: mov rdx, rsi
    rdx = v11202;

    // 0x14080b846: mov rdi, r9
    rdi = v11193;

    // 0x14080b849: mov r13, r9
    r13 = v11193;

    // 0x14080b853: xor rdi, rsi
    rdi = v11238;

    // 0x14080b85a: mov rcx, rdi
    rcx = v11262;

    // 0x14080b861: mov r9, rdi
    r9 = v11262;

    // 0x14080b876: mov rax, r11
    rax = v10851;

    // 0x14080b880: imul rax, rbx
    rax = v11306;

    // 0x14080b899: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10753;

    // 0x14080b8b1: imul rdi, rbx
    rdi = v11355;

    // 0x14080b8c5: mov rbx, rcx
    rbx = v11388;

    // 0x14080b8cf: mov rcx, r14
    rcx = v10706;

    // 0x14080b8dd: mov rcx, r10
    rcx = v10916;

    // 0x14080b8f0: mov rsi, r8
    rsi = v11153;

    // 0x14080b926: mov rsi, r13
    rsi = v11242;

    // 0x14080b929: xor rsi, rdx
    rsi = v11506;

    // 0x14080b930: mov rcx, rsi
    rcx = v11517;

    // 0x14080b937: mov r8, rsi
    r8 = v11517;

    // 0x14080b94b: mov r15, r9
    r15 = v11302;

    // 0x14080b97a: mov rsi, r13
    rsi = v11242;

    // 0x14080b97d: xor rsi, rdx
    rsi = v11605;

    // 0x14080b984: mov rcx, rsi
    rcx = v11616;

    // 0x14080b98b: mov r9, rsi
    r9 = v11616;

    // 0x14080b9b4: movups xmm0, xmmword ptr [r12 + 0xd8]
    zmm0 = 0x0;

    // 0x14080b9bd: mov rcx, qword ptr [r12]
    rcx = v10624;

    // 0x14080b9c8: mov rcx, qword ptr [r12 + 8]
    rcx = v9924;

    // 0x14080b9e9: mov rcx, qword ptr [r12 + 0x30]
    rcx = v9909;

    // 0x14080b9f5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v9966;

    // 0x14080ba01: mov rcx, qword ptr [r12 + 0x88]
    rcx = v9963;

    // 0x14080ba10: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v10304;

    // 0x14080ba1f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v9787;

    // 0x14080ba2e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v10320;

    // 0x14080ba3d: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v9791;

    // 0x14080ba67: mov rcx, qword ptr [r12 + 0x120]
    rcx = v9799;

    // 0x14080ba8d: mov rcx, qword ptr [r12 + 0x158]
    rcx = v9960;

    // 0x14080baba: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9813;

    // 0x14080bae7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10790;

    // 0x14080bb00: mov rax, r14
    rax = v10706;

    // 0x14080bb11: mov rdx, r10
    rdx = v10916;

    // 0x14080bb25: mov rcx, r10
    rcx = v10916;

    // 0x14080bb46: mov rcx, r10
    rcx = v10916;

    // 0x14080bb5e: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x14080bb67: mov rcx, r8
    rcx = v11886;

    // 0x14080bb73: mov rax, rsi
    rax = v12149;

    // 0x14080bb81: mov rcx, rdx
    rcx = v12170;

    // 0x14080bb8f: or r11, rcx
    r11 = v12185;

    // 0x14080bba1: mov r10, rsi
    r10 = v12149;

    // 0x14080bbda: or r11, rax
    r11 = v12308;

    // 0x14080bbe6: mov rax, rcx
    rax = v12341;

    // 0x14080bbe9: mov rdx, rcx
    rdx = v12341;

    // 0x14080bbfd: or r11, rax
    r11 = v12347;

    // 0x14080bc57: or r11, rax
    r11 = v12496;

    // 0x14080bc60: mov rax, qword ptr [rbp - 0x30]
    rax = v10710;

    // 0x14080bc96: or r11, rcx
    r11 = v12585;

    // 0x14080bcd3: or r11, rax
    r11 = v12676;

    // 0x14080bcd6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v11873;

    // 0x14080bd00: mov rcx, rdi
    rcx = v12735;

    // 0x14080bd14: or r11, rcx
    r11 = v12752;

    // 0x14080bd33: mov rdi, rsi
    rdi = v12149;

    // 0x14080bd3e: mov rdi, rdx
    rdi = v12716;

    // 0x14080bd69: or r11, rax
    r11 = v12883;

    // 0x14080bd76: mov r10, r11
    r10 = v12899;

    // 0x14080bd79: mov r15, r11
    r15 = v12899;

    // 0x14080bd7c: xor r10, rdi
    r10 = v12906;

    // 0x14080bd83: mov rcx, r10
    rcx = v12919;

    // 0x14080bd8a: mov rax, r10
    rax = v12919;

    // 0x14080bda1: mov r14, r11
    r14 = v12899;

    // 0x14080bda4: xor r14, r10
    r14 = v12955;

    // 0x14080bdab: mov rcx, r14
    rcx = v12966;

    // 0x14080bdb2: mov r9, r14
    r9 = v12966;

    // 0x14080bdca: mov r11, r9
    r11 = v13006;

    // 0x14080bdfa: mov rdi, r15
    rdi = v12910;

    // 0x14080bdfd: xor rdi, rax
    rdi = v13047;

    // 0x14080be04: mov rcx, rdi
    rcx = v13069;

    // 0x14080be0b: mov r10, rdi
    r10 = v13069;

    // 0x14080be4e: mov rdi, r15
    rdi = v12910;

    // 0x14080be51: xor rdi, rax
    rdi = v13162;

    // 0x14080be58: mov rcx, rdi
    rcx = v13173;

    // 0x14080be5f: mov r10, rdi
    r10 = v13173;

    // 0x14080be99: mov r13, r8
    r13 = v12699;

    // 0x14080be9c: mov rax, r8
    rax = v12699;

    // 0x14080beaa: mov r10, rsi
    r10 = v12149;

    // 0x14080beb1: mov rcx, rdx
    rcx = v12716;

    // 0x14080beca: mov rdi, rsi
    rdi = v12149;

    // 0x14080bed8: mov rdi, rdx
    rdi = v12716;

    // 0x14080bf03: mov rcx, r13
    rcx = v13261;

    // 0x14080bf17: mov r9, rsi
    r9 = v12149;

    // 0x14080bf1e: mov rdi, rdx
    rdi = v12716;

    // 0x14080bf47: mov r11, rsi
    r11 = v12149;

    // 0x14080bf55: mov r12, rdx
    r12 = v12716;

    // 0x14080bf92: mov r14, qword ptr [rbp - 0x40]
    r14 = v11886;

    // 0x14080bfe9: mov rax, r14
    rax = v13645;

    // 0x14080c011: mov rax, r14
    rax = v13645;

    // 0x14080c054: mov rcx, r8
    rcx = v13962;

    // 0x14080c062: or rbx, rcx
    rbx = v13977;

    // 0x14080c0ae: or rbx, rax
    rbx = v14097;

    // 0x14080c0b1: mov rcx, r13
    rcx = v13261;

    // 0x14080c0b8: mov rax, rdx
    rax = v12716;

    // 0x14080c0c4: mov rcx, rdi
    rcx = v14146;

    // 0x14080c0c7: mov r8, rdi
    r8 = v14146;

    // 0x14080c0e2: or rbx, rcx
    rbx = v14163;

    // 0x14080c0e5: mov r12, rsi
    r12 = v12149;

    // 0x14080c0f0: mov rcx, r14
    rcx = v13645;

    // 0x14080c0f8: mov r9, rdx
    r9 = v12716;

    // 0x14080c0ff: mov rdi, rsi
    rdi = v12149;

    // 0x14080c13d: or rbx, rax
    rbx = v14305;

    // 0x14080c148: mov rax, rcx
    rax = v14338;

    // 0x14080c14b: mov r8, rcx
    r8 = v14338;

    // 0x14080c166: or rbx, rax
    rbx = v14355;

    // 0x14080c1b8: or rbx, rax
    rbx = v14486;

    // 0x14080c1cc: mov rcx, r8
    rcx = v14535;

    // 0x14080c1e7: or rbx, rcx
    rbx = v14550;

    // 0x14080c21e: mov rcx, rbx
    rcx = v14566;

    // 0x14080c22e: or rcx, rax
    rcx = v14670;

    // 0x14080c23b: mov r8, rcx
    r8 = v14688;

    // 0x14080c23e: mov rbx, rcx
    rbx = v14688;

    // 0x14080c241: xor r8, r9
    r8 = v14695;

    // 0x14080c248: mov rcx, r8
    rcx = v14708;

    // 0x14080c24f: mov rax, r8
    rax = v14708;

    // 0x14080c266: mov r15, rbx
    r15 = v14699;

    // 0x14080c269: xor r15, r8
    r15 = v14744;

    // 0x14080c270: mov rcx, r15
    rcx = v14755;

    // 0x14080c277: mov rsi, r15
    rsi = v14755;

    // 0x14080c2bb: mov r8, rbx
    r8 = v14699;

    // 0x14080c2be: xor r8, rax
    r8 = v14836;

    // 0x14080c2c5: mov rcx, r8
    rcx = v14858;

    // 0x14080c2cc: mov r9, r8
    r9 = v14858;

    // 0x14080c309: mov r8, rbx
    r8 = v14699;

    // 0x14080c30c: xor r8, rax
    r8 = v14942;

    // 0x14080c313: mov rcx, r8
    rcx = v14953;

    // 0x14080c31a: mov r9, r8
    r9 = v14953;

    // 0x14080c349: mov rcx, r14
    rcx = v13645;

    // 0x14080c38a: mov rcx, r14
    rcx = v13645;

    // 0x14080c3c0: mov rdi, r13
    rdi = v13261;

    // 0x14080c3f8: mov rcx, rdx
    rcx = v12716;

    // 0x14080c40a: mov r8, rcx
    r8 = v15293;

    // 0x14080c42d: mov rdi, rdx
    rdi = v12716;

    // 0x14080c4ab: mov r12, qword ptr [rbp - 0xd8]
    r12 = v10706;

    // 0x14080c4b8: mov r8, qword ptr [rbp - 0x178]
    r8 = v11968;

    // 0x14080c4ca: mov rcx, rsi
    rcx = v15594;

    // 0x14080c4d8: or r10, rcx
    r10 = v15609;

    // 0x14080c4e8: mov rbx, r8
    rbx = v15575;

    // 0x14080c518: or r10, rax
    r10 = v15724;

    // 0x14080c545: or r10, rsi
    r10 = v15773;

    // 0x14080c57b: or r10, rax
    r10 = v15860;

    // 0x14080c590: mov rcx, rsi
    rcx = v15911;

    // 0x14080c5ab: or r10, rcx
    r10 = v15926;

    // 0x14080c5c9: mov rdx, r12
    rdx = v15971;

    // 0x14080c5f1: or r10, rax
    r10 = v16053;

    // 0x14080c5fe: mov rsi, qword ptr [rbp - 0x88]
    rsi = v12777;

    // 0x14080c623: or r10, rcx
    r10 = v16106;

    // 0x14080c64a: mov rcx, r10
    rcx = v16122;

    // 0x14080c65a: or rcx, rax
    rcx = v16186;

    // 0x14080c667: mov rdx, rcx
    rdx = v16204;

    // 0x14080c66a: mov rdi, rcx
    rdi = v16204;

    // 0x14080c66d: xor rdx, rax
    rdx = v16211;

    // 0x14080c674: mov rcx, rdx
    rcx = v16224;

    // 0x14080c67b: mov rsi, rdx
    rsi = v16224;

    // 0x14080c688: mov r10, rsi
    r10 = v16253;

    // 0x14080c695: mov rsi, rdi
    rsi = v16215;

    // 0x14080c698: mov rbx, rdi
    rbx = v16215;

    // 0x14080c69b: xor rsi, rdx
    rsi = v16262;

    // 0x14080c6a2: mov rcx, rsi
    rcx = v16275;

    // 0x14080c6a9: mov rdi, rsi
    rdi = v16275;

    // 0x14080c6e5: mov rdx, rbx
    rdx = v16266;

    // 0x14080c6e8: mov r13, rbx
    r13 = v16266;

    // 0x14080c6f2: xor rdx, rax
    rdx = v16354;

    // 0x14080c6f9: mov rcx, rdx
    rcx = v16378;

    // 0x14080c700: mov rsi, rdx
    rsi = v16378;

    // 0x14080c73f: mov rdx, r13
    rdx = v16358;

    // 0x14080c742: xor rdx, rax
    rdx = v16464;

    // 0x14080c749: mov rcx, rdx
    rcx = v16475;

    // 0x14080c750: mov rsi, rdx
    rsi = v16475;

    // 0x14080c79d: mov r13, qword ptr [rbp - 0xf0]
    r13 = v10870;

    // 0x14080c7a4: imul r13, rax
    r13 = v16591;

    // 0x14080c7a8: mov rcx, rax
    rcx = v16584;

    // 0x14080c7af: mov r11, qword ptr [rbp - 0x78]
    r11 = v10851;

    // 0x14080c7ba: mov rax, qword ptr [rbp - 8]
    rax = v10811;

    // 0x14080c7d2: imul rax, rcx
    rax = v16640;

    // 0x14080c7d6: mov r10, qword ptr [rbp - 0x80]
    r10 = v11355;

    // 0x14080c7e4: mov r12, qword ptr [rbp - 0x18]
    r12 = v11847;

    // 0x14080c7e8: mov rcx, r12
    rcx = v16670;

    // 0x14080c7f6: mov rdx, r12
    rdx = v16670;

    // 0x14080c806: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v11834;

    // 0x14080c80d: mov rdx, rbx
    rdx = v16726;

    // 0x14080c827: mov rsi, r12
    rsi = v16670;

    // 0x14080c840: mov r14, r12
    r14 = v16670;

    // 0x14080c847: or r14, rcx
    r14 = v16805;

    // 0x14080c84a: mov rcx, r12
    rcx = v16670;

    // 0x14080c869: or r14, rcx
    r14 = v16848;

    // 0x14080c86c: mov rcx, rbx
    rcx = v16726;

    // 0x14080c881: or r14, rcx
    r14 = v16891;

    // 0x14080c884: mov rdx, r12
    rdx = v16670;

    // 0x14080c88b: mov rcx, rdx
    rcx = v16914;

    // 0x14080c88e: mov r9, rdx
    r9 = v16914;

    // 0x14080c89f: or r14, rcx
    r14 = v16936;

    // 0x14080c8ac: mov rdi, r14
    rdi = v16950;

    // 0x14080c8af: xor rdi, rsi
    rdi = v16957;

    // 0x14080c8b6: mov rcx, rdi
    rcx = v16968;

    // 0x14080c8bd: mov rdx, rdi
    rdx = v16968;

    // 0x14080c8d4: mov rdi, r14
    rdi = v16950;

    // 0x14080c8d7: mov r15, r14
    r15 = v16950;

    // 0x14080c8da: xor rdi, r8
    rdi = v17004;

    // 0x14080c8e1: mov rcx, rdi
    rcx = v17017;

    // 0x14080c8e8: mov r14, rdi
    r14 = v17017;

    // 0x14080c8f9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10749;

    // 0x14080c900: imul r11, rcx
    r11 = v16612;

    // 0x14080c904: imul r10, rcx
    r10 = v16654;

    // 0x14080c92e: mov rcx, r12
    rcx = v16670;

    // 0x14080c93d: mov rcx, r9
    rcx = v16923;

    // 0x14080c971: mov r9, rsi
    r9 = v17191;

    // 0x14080c98c: mov rsi, r15
    rsi = v17008;

    // 0x14080c98f: xor rsi, rdx
    rsi = v17206;

    // 0x14080c996: mov rcx, rsi
    rcx = v17228;

    // 0x14080c99d: mov r8, rsi
    r8 = v17228;

    // 0x14080c9a4: shr r8, cl
    r8 = v17243;

    // 0x14080c9d0: mov rsi, rcx
    rsi = v17305;

    // 0x14080c9e4: mov rax, r15
    rax = v17008;

    // 0x14080c9e7: xor rax, r8
    rax = v17320;

    // 0x14080c9ee: mov rcx, rax
    rcx = v17331;

    // 0x14080c9f5: mov rdx, rax
    rdx = v17331;

    // 0x14080ca02: or rsi, r9
    rsi = v17193;

    // 0x14080ca05: mov rdi, rsi
    rdi = v17367;

    // 0x14080ca28: mov rdx, rcx
    rdx = v17415;

    // 0x14080ca32: mov rcx, rbx
    rcx = v16726;

    // 0x14080ca40: mov rax, rbx
    rax = v16726;

    // 0x14080ca43: mov r11, rbx
    r11 = v16726;

    // 0x14080ca65: mov rax, r12
    rax = v16670;

    // 0x14080ca99: mov r9, rsi
    r9 = v17583;

    // 0x14080ca9c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11730;

    // 0x14080caa3: mov rcx, r8
    rcx = v17592;

    // 0x14080cabb: mov rcx, r12
    rcx = v17611;

    // 0x14080cacf: mov rsi, rcx
    rsi = v17622;

    // 0x14080cad2: mov rcx, r10
    rcx = v17630;

    // 0x14080cad9: or r9, rcx
    r9 = v17647;

    // 0x14080cadc: pshufd xmm1, xmm1, 0xee
    zmm1 = 0x0;

    // 0x14080cae1: or rdi, rdx
    rdi = v17417;

    // 0x14080cae4: mov r15, rdi
    r15 = v17663;

    // 0x14080caec: mov rcx, r14
    rcx = v17672;

    // 0x14080cb0a: mov rdx, r14
    rdx = v17672;

    // 0x14080cb15: mov rdx, r12
    rdx = v17611;

    // 0x14080cb3f: or r9, rax
    r9 = v17786;

    // 0x14080cb64: mov rdx, rsi
    rdx = v17843;

    // 0x14080cb78: or r9, rdx
    r9 = v17860;

    // 0x14080cbc2: or r9, rax
    r9 = v17974;

    // 0x14080cbc5: mov rsi, r11
    rsi = v17452;

    // 0x14080cbcd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17178;

    // 0x14080cbde: mov rcx, r10
    rcx = v18029;

    // 0x14080cbe1: mov r11, r10
    r11 = v18029;

    // 0x14080cbfc: or r9, rcx
    r9 = v18046;

    // 0x14080cc06: mov rcx, rsi
    rcx = v17997;

    // 0x14080cc4b: or r9, rax
    r9 = v18175;

    // 0x14080cc4e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11717;

    // 0x14080cc52: mov rcx, rsi
    rcx = v18198;

    // 0x14080cc5e: mov r10, r14
    r10 = v17672;

    // 0x14080cc76: mov r11, r10
    r11 = v18226;

    // 0x14080cc79: mov r10, rbx
    r10 = v18234;

    // 0x14080cc8d: or r9, r10
    r9 = v18251;

    // 0x14080cc9e: mov r10, r14
    r10 = v17672;

    // 0x14080cca1: mov r13, r14
    r13 = v17672;

    // 0x14080cccc: or r9, rax
    r9 = v18346;

    // 0x14080ccd9: mov r10, r9
    r10 = v18362;

    // 0x14080ccdc: xor r10, rax
    r10 = v18369;

    // 0x14080cce3: mov rcx, r10
    rcx = v18380;

    // 0x14080ccea: mov rdi, r10
    rdi = v18380;

    // 0x14080cd01: mov r10, r9
    r10 = v18362;

    // 0x14080cd04: xor r10, rbx
    r10 = v18416;

    // 0x14080cd0b: mov rcx, r10
    rcx = v18427;

    // 0x14080cd12: mov r11, r10
    r11 = v18427;

    // 0x14080cd3c: mov rbx, rcx
    rbx = v18495;

    // 0x14080cd57: mov r10, r9
    r10 = v18362;

    // 0x14080cd5a: xor r10, rax
    r10 = v18510;

    // 0x14080cd61: mov rcx, r10
    rcx = v18532;

    // 0x14080cd68: mov r11, r10
    r11 = v18532;

    // 0x14080cd79: or r15, rbx
    r15 = v18497;

    // 0x14080cda2: mov r11, r9
    r11 = v18362;

    // 0x14080cda5: xor r11, r10
    r11 = v18616;

    // 0x14080cdac: mov rcx, r11
    rcx = v18627;

    // 0x14080cdb3: mov rbx, r11
    rbx = v18627;

    // 0x14080cddc: or rcx, rax
    rcx = v18614;

    // 0x14080cde6: or r15, rcx
    r15 = v18688;

    // 0x14080ce2b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v11730;

    // 0x14080ce45: mov r9, rsi
    r9 = v18878;

    // 0x14080ce52: mov r10, rcx
    r10 = v18895;

    // 0x14080ceb7: mov rcx, r15
    rcx = v18849;

    // 0x14080cebe: mov rax, r12
    rax = v17611;

    // 0x14080cecc: mov r11, rdx
    r11 = v19086;

    // 0x14080cee4: mov rcx, r13
    rcx = v18301;

    // 0x14080ceef: mov rsi, r15
    rsi = v18849;

    // 0x14080cef6: mov rdx, r13
    rdx = v18301;

    // 0x14080cef9: mov r8, r13
    r8 = v18301;

    // 0x14080cf00: mov r10, r12
    r10 = v17611;

    // 0x14080cf35: mov r9, qword ptr [rbp - 0x68]
    r9 = v11717;

    // 0x14080cf39: mov rsi, r9
    rsi = v19268;

    // 0x14080cf40: mov rax, r13
    rax = v18301;

    // 0x14080cf51: mov r11, r10
    r11 = v19296;

    // 0x14080cf6d: mov rsi, r9
    rsi = v19268;

    // 0x14080cf70: mov rdi, r9
    rdi = v19268;

    // 0x14080cf77: mov r10, r13
    r10 = v18301;

    // 0x14080cfaf: mov rsi, r15
    rsi = v18849;

    // 0x14080cfc3: mov rsi, r12
    rsi = v17611;

    // 0x14080cfe1: mov r10, rsi
    r10 = v19516;

    // 0x14080cff6: or r14, r11
    r14 = v19536;

    // 0x14080cff9: mov rsi, r12
    rsi = v17611;

    // 0x14080d02b: or r14, rax
    r14 = v19606;

    // 0x14080d03c: mov r13, qword ptr [rbp - 0x58]
    r13 = v17178;

    // 0x14080d06d: or r14, r11
    r14 = v19677;

    // 0x14080d0a1: or r14, rax
    r14 = v19756;

    // 0x14080d0a4: mov r10, rdi
    r10 = v19353;

    // 0x14080d0a7: mov rax, rdi
    rax = v19353;

    // 0x14080d0b3: mov rax, rsi
    rax = v19809;

    // 0x14080d0ce: or r14, rax
    r14 = v19824;

    // 0x14080d0d6: mov rax, r10
    rax = v19790;

    // 0x14080d10b: or r14, rax
    r14 = v19937;

    // 0x14080d10e: mov rcx, r15
    rcx = v18849;

    // 0x14080d11a: mov rdx, r12
    rdx = v17611;

    // 0x14080d130: mov rsi, rdx
    rsi = v19986;

    // 0x14080d133: mov rdx, r10
    rdx = v19994;

    // 0x14080d147: or r14, rdx
    r14 = v20011;

    // 0x14080d158: mov rdx, r8
    rdx = v19161;

    // 0x14080d176: mov rcx, r14
    rcx = v20027;

    // 0x14080d186: or rcx, rax
    rcx = v20104;

    // 0x14080d193: mov rdx, rcx
    rdx = v20122;

    // 0x14080d196: mov rbx, rcx
    rbx = v20122;

    // 0x14080d199: xor rdx, rax
    rdx = v20129;

    // 0x14080d1a0: mov rcx, rdx
    rcx = v20142;

    // 0x14080d1a7: mov rsi, rdx
    rsi = v20142;

    // 0x14080d1b4: mov r11, rsi
    r11 = v20171;

    // 0x14080d1c1: mov rsi, rbx
    rsi = v20133;

    // 0x14080d1c4: xor rsi, rdx
    rsi = v20180;

    // 0x14080d1cb: mov rcx, rsi
    rcx = v20191;

    // 0x14080d1d2: mov r10, rsi
    r10 = v20191;

    // 0x14080d214: mov rdx, rbx
    rdx = v20133;

    // 0x14080d217: xor rdx, rax
    rdx = v20272;

    // 0x14080d21e: mov rcx, rdx
    rcx = v20294;

    // 0x14080d225: mov rsi, rdx
    rsi = v20294;

    // 0x14080d260: mov rdx, rbx
    rdx = v20133;

    // 0x14080d263: xor rdx, rax
    rdx = v20382;

    // 0x14080d26a: mov rcx, rdx
    rcx = v20393;

    // 0x14080d271: mov rsi, rdx
    rsi = v20393;

    // 0x14080d2ed: mov r11, qword ptr [rbp - 0xd0]
    r11 = v11834;

    // 0x14080d379: mov rsi, r8
    rsi = v19161;

    // 0x14080d3c2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11717;

    // 0x14080d3c6: mov rax, rbx
    rax = v20952;

    // 0x14080d3cd: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v17676;

    // 0x14080d3f2: mov rax, rdx
    rax = v20963;

    // 0x14080d3f9: mov rdx, rax
    rdx = v21021;

    // 0x14080d3fc: mov rax, rbx
    rax = v20952;

    // 0x14080d3ff: mov r15, rbx
    r15 = v20952;

    // 0x14080d44e: or rcx, r8
    rcx = v21166;

    // 0x14080d482: or rcx, rax
    rcx = v21239;

    // 0x14080d491: mov rax, rsi
    rax = v21279;

    // 0x14080d4ac: or rcx, rax
    rcx = v21294;

    // 0x14080d4ed: or rcx, rax
    rcx = v21407;

    // 0x14080d532: or rcx, rsi
    rcx = v21496;

    // 0x14080d551: mov rsi, rdx
    rsi = v21560;

    // 0x14080d56c: or rcx, rsi
    rcx = v21581;

    // 0x14080d56f: mov r12, qword ptr [rbp - 0x70]
    r12 = v19161;

    // 0x14080d57d: mov rdx, r9
    rdx = v21627;

    // 0x14080d598: or rcx, rdx
    rcx = v21642;

    // 0x14080d5b6: mov rax, rdx
    rax = v21713;

    // 0x14080d5b9: mov r10, rdx
    r10 = v21713;

    // 0x14080d5d4: or rcx, rax
    rcx = v21730;

    // 0x14080d5e1: mov rsi, rcx
    rsi = v21746;

    // 0x14080d5e4: mov r14, rcx
    r14 = v21746;

    // 0x14080d5e7: xor rsi, rdx
    rsi = v21753;

    // 0x14080d5ee: mov rcx, rsi
    rcx = v21766;

    // 0x14080d5f5: mov rax, rsi
    rax = v21766;

    // 0x14080d609: mov r8, r14
    r8 = v21757;

    // 0x14080d60c: mov r15, r14
    r15 = v21757;

    // 0x14080d60f: xor r8, rdi
    r8 = v21795;

    // 0x14080d616: mov rcx, r8
    rcx = v21808;

    // 0x14080d61d: mov r14, r8
    r14 = v21808;

    // 0x14080d638: mov r8, r14
    r8 = v21855;

    // 0x14080d64d: mov rdi, rdx
    rdi = v21885;

    // 0x14080d661: mov r14, r15
    r14 = v21799;

    // 0x14080d66b: mov rdx, r15
    rdx = v21799;

    // 0x14080d66e: xor rdx, rax
    rdx = v21900;

    // 0x14080d675: mov rcx, rdx
    rcx = v21924;

    // 0x14080d67c: mov rsi, rdx
    rsi = v21924;

    // 0x14080d690: mov r15, r8
    r15 = v21866;

    // 0x14080d6ac: mov r8, rcx
    r8 = v22001;

    // 0x14080d6c0: mov rdx, r14
    rdx = v21902;

    // 0x14080d6c3: xor rdx, rax
    rdx = v22016;

    // 0x14080d6ca: mov rcx, rdx
    rcx = v22027;

    // 0x14080d6d1: mov rsi, rdx
    rsi = v22027;

    // 0x14080d701: mov rcx, qword ptr [rbp - 0x60]
    rcx = v18706;

    // 0x14080d705: or rcx, rdi
    rcx = v21887;

    // 0x14080d708: or r8, rax
    r8 = v22086;

    // 0x14080d70f: or rcx, r8
    rcx = v22108;

    // 0x14080d712: or rcx, qword ptr [rbp - 0x138]
    rcx = v20259;

    // 0x14080d719: mov rax, qword ptr [rbp - 0x48]
    rax = v20369;

    // 0x14080d71d: or rax, qword ptr [rbp - 0x3a8]
    rax = v20457;

    // 0x14080d728: or rcx, rax
    rcx = v22142;

    // 0x14080d72f: mov rax, rcx
    rax = v22160;

    // 0x14080d732: or rax, qword ptr [rbp - 0x50]
    rax = v16584;

    // 0x14080d736: mov rdx, qword ptr [rbp - 0x168]
    rdx = v17089;

    // 0x14080d73d: mov rcx, qword ptr [rbp - 8]
    rcx = v10811;

    // 0x14080d744: imul rax, rcx
    rax = v22191;

    // 0x14080d74f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v17069;

    // 0x14080d75d: imul rdx, qword ptr [rbp - 0x98]
    rdx = v22211;

    // 0x14080d786: mov rax, qword ptr [rbp - 0x190]
    rax = v17547;

    // 0x14080d790: mov rcx, qword ptr [rbp - 0x108]
    rcx = v16914;

    // 0x14080d7af: mov rax, qword ptr [rbp - 0x130]
    rax = v17454;

    // 0x14080d7ba: or rcx, rax
    rcx = v22336;

    // 0x14080d7bd: mov rax, qword ptr [rbp - 0x198]
    rax = v16701;

    // 0x14080d7d5: or rcx, rax
    rcx = v22352;

    // 0x14080d7d8: mov r11, qword ptr [rbp - 0x40]
    r11 = v16674;

    // 0x14080d7e0: or r11, rcx
    r11 = v22368;

    // 0x14080d7e3: mov rax, qword ptr [rbp - 0x170]
    rax = v17110;

    // 0x14080d7f5: mov rdx, rbx
    rdx = v21649;

    // 0x14080d7fb: or r11, rax
    r11 = v22404;

    // 0x14080d808: mov rbx, r11
    rbx = v22420;

    // 0x14080d80b: xor rbx, rax
    rbx = v22427;

    // 0x14080d819: mov rcx, rbx
    rcx = v22438;

    // 0x14080d838: mov rbx, r11
    rbx = v22420;

    // 0x14080d83b: xor rbx, rax
    rbx = v22487;

    // 0x14080d849: mov rcx, rbx
    rcx = v22498;

    // 0x14080d868: mov rbx, r11
    rbx = v22420;

    // 0x14080d86b: xor rbx, rax
    rbx = v22547;

    // 0x14080d879: mov rcx, rbx
    rcx = v22558;

    // 0x14080d898: xor r11, rax
    r11 = v22607;

    // 0x14080d8a6: mov rcx, r11
    rcx = v22616;

    // 0x14080d8bb: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11847;

    // 0x14080d8c2: mov rax, qword ptr [rbp - 0x208]
    rax = v16873;

    // 0x14080d8da: mov rax, qword ptr [rbp - 0xa0]
    rax = v16830;

    // 0x14080d8ef: mov rax, qword ptr [rbp - 0x200]
    rax = v17432;

    // 0x14080d903: add rbx, qword ptr [rbp - 0x290]
    rbx = v19536;

    // 0x14080d917: add rbx, qword ptr [rbp - 0x278]
    rbx = v19606;

    // 0x14080d925: mov rdi, rsi
    rdi = v22359;

    // 0x14080d928: or rbx, r9
    rbx = v22776;

    // 0x14080d92b: mov rax, r10
    rax = v21717;

    // 0x14080d93f: or rbx, rax
    rbx = v22801;

    // 0x14080d942: mov rax, qword ptr [rbp - 0x378]
    rax = v21279;

    // 0x14080d95a: or rbx, rax
    rbx = v22826;

    // 0x14080d95d: mov rax, qword ptr [rbp - 0xd8]
    rax = v21394;

    // 0x14080d975: or rbx, rax
    rbx = v22851;

    // 0x14080d978: mov rax, qword ptr [rbp - 0x1d8]
    rax = v19809;

    // 0x14080d986: or rbx, rax
    rbx = v22876;

    // 0x14080d989: mov rax, qword ptr [rbp - 0xe8]
    rax = v19924;

    // 0x14080d994: mov r14, r12
    r14 = v21737;

    // 0x14080d99a: or rbx, rax
    rbx = v22899;

    // 0x14080d9a7: mov r15, rbx
    r15 = v22915;

    // 0x14080d9aa: xor r15, rax
    r15 = v22922;

    // 0x14080d9b8: mov rcx, r15
    rcx = v22933;

    // 0x14080d9d7: mov r15, rbx
    r15 = v22915;

    // 0x14080d9da: xor r15, rax
    r15 = v22982;

    // 0x14080d9e8: mov rcx, r15
    rcx = v22993;

    // 0x14080da07: mov r15, rbx
    r15 = v22915;

    // 0x14080da0a: xor r15, rax
    r15 = v23042;

    // 0x14080da18: mov rcx, r15
    rcx = v23053;

    // 0x14080da37: xor rbx, rax
    rbx = v23102;

    // 0x14080da3e: mov rcx, rbx
    rcx = v23111;

    // 0x14080da45: mov rax, rbx
    rax = v23111;

    // 0x14080da56: mov rax, qword ptr [rbp - 0x388]
    rax = v18162;

    // 0x14080da70: mov r15, qword ptr [rbp - 0x180]
    r15 = v17843;

    // 0x14080da82: mov rax, qword ptr [rbp - 0x3e8]
    rax = v17961;

    // 0x14080daa5: mov rcx, qword ptr [rbp - 0x380]
    rcx = v19994;

    // 0x14080dab4: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v20091;

    // 0x14080dac9: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v18234;

    // 0x14080dad8: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v18333;

    // 0x14080daff: or rax, rcx
    rax = v23346;

    // 0x14080db17: or rax, rcx
    rax = v23373;

    // 0x14080db1d: add rax, qword ptr [rbp - 0x270]
    rax = v19677;

    // 0x14080db27: add rax, qword ptr [rbp - 0x268]
    rax = v19756;

    // 0x14080db31: add rax, qword ptr [rbp - 0x4c8]
    rax = v21496;

    // 0x14080db3b: add rax, qword ptr [rbp - 0x4c0]
    rax = v21581;

    // 0x14080db42: mov rcx, qword ptr [rbp - 0x148]
    rcx = v18878;

    // 0x14080db50: or rax, rcx
    rax = v23456;

    // 0x14080db53: mov rcx, qword ptr [rbp - 0x3c8]
    rcx = v19002;

    // 0x14080db61: or rax, rcx
    rax = v23479;

    // 0x14080db6e: mov r11, rax
    r11 = v23493;

    // 0x14080db71: xor r11, rcx
    r11 = v23500;

    // 0x14080db7f: mov rcx, r11
    rcx = v23511;

    // 0x14080db97: mov r10, rax
    r10 = v23493;

    // 0x14080db9a: xor r10, rcx
    r10 = v23549;

    // 0x14080dba8: mov rcx, r10
    rcx = v23560;

    // 0x14080dbc0: mov r12, rax
    r12 = v23493;

    // 0x14080dbc3: xor r12, rcx
    r12 = v23598;

    // 0x14080dbc6: imul r12, rcx
    r12 = 0x9665a9fa1aad7111;

    // 0x14080dbca: mov rcx, r12
    rcx = v23609;

    // 0x14080dbd1: mov r14, r12
    r14 = v23609;

    // 0x14080dbe5: xor rax, rcx
    rax = v23638;

    // 0x14080dbec: mov rcx, rax
    rcx = v23647;

    // 0x14080dbf3: mov r8, rax
    r8 = v23647;

    // 0x14080dc07: mov rdx, qword ptr [rbp - 0x38]
    rdx = v22241;

    // 0x14080dc19: mov r9, qword ptr [rbp - 0x30]
    r9 = v10710;

    // 0x14080dc20: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10708;

    // 0x14080dc27: mov rcx, r15
    rcx = v23710;

    // 0x14080dc55: mov rcx, qword ptr [rbp - 8]
    rcx = v10811;

    // 0x14080dc7f: lea rsi, [rdi + rcx]
    rsi = v23755;

    // 0x14080dc93: imul rcx, qword ptr [rbp - 0x50]
    rcx = v23818;

    // 0x14080dc98: mov r13, qword ptr [rbp - 0x10]
    r13 = v10753;

    // 0x14080dcbf: imul r13, qword ptr [rbp - 0x98]
    r13 = v23850;

    // 0x14080dcdd: add rdi, qword ptr [rbp - 8]
    rdi = v23905;

    // 0x14080dce7: mov r13, qword ptr [rbp - 0xd0]
    r13 = v22277;

    // 0x14080dcf2: add rdi, rsi
    rdi = v23929;

    // 0x14080dd2b: mov rcx, qword ptr [rbp - 0x168]
    rcx = v22469;

    // 0x14080dd47: mov rsi, qword ptr [rbp - 0x4b0]
    rsi = v22529;

    // 0x14080dd66: mov rdx, rcx
    rdx = v24051;

    // 0x14080dd76: mov rdx, qword ptr [rbp - 0x4a0]
    rdx = v22589;

    // 0x14080dd95: mov rdi, rdx
    rdi = v24084;

    // 0x14080dda5: or rdx, rcx
    rdx = v24062;

    // 0x14080dda8: mov rcx, qword ptr [rbp - 0x490]
    rcx = v22647;

    // 0x14080ddc7: mov rsi, rcx
    rsi = v24124;

    // 0x14080ddd7: or rcx, rdx
    rcx = v24102;

    // 0x14080ddda: mov rdx, qword ptr [rbp - 0x480]
    rdx = v22964;

    // 0x14080ddf6: mov rdi, qword ptr [rbp - 0x470]
    rdi = v23024;

    // 0x14080de0e: imul rdi, rsi
    rdi = 0xb6192adc618454ad;

    // 0x14080de15: mov rsi, rdx
    rsi = v24179;

    // 0x14080de25: or rdx, rcx
    rdx = v24142;

    // 0x14080de28: mov rcx, qword ptr [rbp - 0x460]
    rcx = v23084;

    // 0x14080de47: mov rsi, rcx
    rsi = v24219;

    // 0x14080de57: mov rsi, qword ptr [rbp - 0x458]
    rsi = v23133;

    // 0x14080de6f: xor rsi, rdi
    rsi = 0x4a82508c0be9e1ff;

    // 0x14080de7f: or rbx, rcx
    rbx = v24230;

    // 0x14080de82: or rbx, rdx
    rbx = v24197;

    // 0x14080de96: imul r11, rcx
    r11 = 0xe5043390fcb7fa7d;

    // 0x14080deaf: xor r10, r11
    r10 = 0x2c37d822453f9fbb;

    // 0x14080debc: xor r9, r10
    r9 = 0x0;

    // 0x14080dec2: movabs rcx, 0xd674b588b9d4ab69
    rcx = 0xd674b588b9d4ab69;

    // 0x14080dedd: xor r15, r14
    r15 = 0x0;

    // 0x14080def1: xor r8, r11
    r8 = 0x456e6a7bc7e75c4e;

    // 0x14080def4: mov r14, qword ptr [rbp - 0x38]
    r14 = v23734;

    // 0x14080def8: imul r14, r13
    r14 = 0x0;

    // 0x14080df08: movabs rax, 0x456e6a7bc7e75c4e
    rax = 0x456e6a7bc7e75c4e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t196;
    *(uint8_t*)0x7fff001fee96 = t197;
    *(uint8_t*)0x7fff001fee95 = t198;
    *(uint8_t*)0x7fff001fee94 = t199;
    *(uint8_t*)0x7fff001fee93 = t200;
    *(uint8_t*)0x7fff001fee92 = t201;
    *(uint8_t*)0x7fff001fee91 = t202;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t203;
    *(uint8_t*)0x7fff001feece = t204;
    *(uint8_t*)0x7fff001feecd = t205;
    *(uint8_t*)0x7fff001feecc = t206;
    *(uint8_t*)0x7fff001feecb = t207;
    *(uint8_t*)0x7fff001feeca = t208;
    *(uint8_t*)0x7fff001feec9 = t209;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t217;
    *(uint8_t*)0x7fff001fef2e = t218;
    *(uint8_t*)0x7fff001fef2d = t219;
    *(uint8_t*)0x7fff001fef2c = t220;
    *(uint8_t*)0x7fff001fef2b = t221;
    *(uint8_t*)0x7fff001fef2a = t222;
    *(uint8_t*)0x7fff001fef29 = t223;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t224;
    *(uint8_t*)0x7fff001fef3e = t225;
    *(uint8_t*)0x7fff001fef3d = t226;
    *(uint8_t*)0x7fff001fef3c = t227;
    *(uint8_t*)0x7fff001fef3b = t228;
    *(uint8_t*)0x7fff001fef3a = t229;
    *(uint8_t*)0x7fff001fef39 = t230;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t231;
    *(uint8_t*)0x7fff001fef46 = t232;
    *(uint8_t*)0x7fff001fef45 = t233;
    *(uint8_t*)0x7fff001fef44 = t234;
    *(uint8_t*)0x7fff001fef43 = t235;
    *(uint8_t*)0x7fff001fef42 = t236;
    *(uint8_t*)0x7fff001fef41 = t237;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t245;
    *(uint8_t*)0x7fff001fef96 = t246;
    *(uint8_t*)0x7fff001fef95 = t247;
    *(uint8_t*)0x7fff001fef94 = t248;
    *(uint8_t*)0x7fff001fef93 = t249;
    *(uint8_t*)0x7fff001fef92 = t250;
    *(uint8_t*)0x7fff001fef91 = t251;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t252;
    *(uint8_t*)0x7fff001fef9e = t253;
    *(uint8_t*)0x7fff001fef9d = t254;
    *(uint8_t*)0x7fff001fef9c = t255;
    *(uint8_t*)0x7fff001fef9b = t256;
    *(uint8_t*)0x7fff001fef9a = t257;
    *(uint8_t*)0x7fff001fef99 = t258;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t259;
    *(uint8_t*)0x7fff001fefb6 = t260;
    *(uint8_t*)0x7fff001fefb5 = t261;
    *(uint8_t*)0x7fff001fefb4 = t262;
    *(uint8_t*)0x7fff001fefb3 = t263;
    *(uint8_t*)0x7fff001fefb2 = t264;
    *(uint8_t*)0x7fff001fefb1 = t265;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14041dccf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005f249: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005f25a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420b51b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420b51c6: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x1420b51d2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t266;
    *(uint8_t*)0x7fff001fed66 = t267;
    *(uint8_t*)0x7fff001fed65 = t268;
    *(uint8_t*)0x7fff001fed64 = t269;
    *(uint8_t*)0x7fff001fed63 = t270;
    *(uint8_t*)0x7fff001fed62 = t271;
    *(uint8_t*)0x7fff001fed61 = t272;
    *(uint64_t*)0x7fff001fed60 = v2807;

    // 0x1420b51de: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x1420b51e7: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x1420b522e: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xbe11a09c0e43e064;

    // 0x1420b5237: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x1420b5247: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xd4d34b60eff0bed0;

    // 0x1420b5250: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2936;

    // 0x1420b5260: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xd4d34b60eff0becf;

    // 0x1420b5266: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v2968;

    // 0x1420b527a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t273;
    *(uint8_t*)0x7fff001fedfe = t274;
    *(uint8_t*)0x7fff001fedfd = t275;
    *(uint8_t*)0x7fff001fedfc = t276;
    *(uint8_t*)0x7fff001fedfb = t277;
    *(uint8_t*)0x7fff001fedfa = t278;
    *(uint8_t*)0x7fff001fedf9 = t279;
    *(uint64_t*)0x7fff001fedf8 = v2983;

    // 0x1420b5288: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v2792;

    // 0x1420b5293: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t280;
    *(uint8_t*)0x7fff001fed5e = t281;
    *(uint8_t*)0x7fff001fed5d = t282;
    *(uint8_t*)0x7fff001fed5c = t283;
    *(uint8_t*)0x7fff001fed5b = t284;
    *(uint8_t*)0x7fff001fed5a = t285;
    *(uint8_t*)0x7fff001fed59 = t286;
    *(uint64_t*)0x7fff001fed58 = v3026;

    // 0x1420b529e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3039;

    // 0x1420b52a6: mov qword ptr [rbp - 0x190], rdx
    *(uint64_t*)0x7fff001feca0 = v3052;

    // 0x1420b52b1: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v3065;

    // 0x1420b52bc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t287;
    *(uint8_t*)0x7fff001fedbe = t288;
    *(uint8_t*)0x7fff001fedbd = t289;
    *(uint8_t*)0x7fff001fedbc = t290;
    *(uint8_t*)0x7fff001fedbb = t291;
    *(uint8_t*)0x7fff001fedba = t292;
    *(uint8_t*)0x7fff001fedb9 = t293;
    *(uint64_t*)0x7fff001fedb8 = v3078;

    // 0x1420b52c4: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3091;

    // 0x1420b52cf: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3104;

    // 0x1420b52e1: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3119;

    // 0x1420b52ec: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3132;

    // 0x1420b52fa: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3145;

    // 0x1420b5308: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3158;

    // 0x1420b5316: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3171;

    // 0x1420b5324: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3184;

    // 0x1420b5332: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v3197;

    // 0x1420b5340: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t294;
    *(uint8_t*)0x7fff001fec8e = t295;
    *(uint8_t*)0x7fff001fec8d = t296;
    *(uint8_t*)0x7fff001fec8c = t297;
    *(uint8_t*)0x7fff001fec8b = t298;
    *(uint8_t*)0x7fff001fec8a = t299;
    *(uint8_t*)0x7fff001fec89 = t300;
    *(uint64_t*)0x7fff001fec88 = v3210;

    // 0x1420b534e: mov qword ptr [rbp - 0x1b8], rdx
    *(uint64_t*)0x7fff001fec78 = v3223;

    // 0x1420b535c: mov qword ptr [rbp - 0x1b0], rdx
    *(uint64_t*)0x7fff001fec80 = v3236;

    // 0x1420b536a: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t301;
    *(uint8_t*)0x7fff001fec76 = t302;
    *(uint8_t*)0x7fff001fec75 = t303;
    *(uint8_t*)0x7fff001fec74 = t304;
    *(uint8_t*)0x7fff001fec73 = t305;
    *(uint8_t*)0x7fff001fec72 = t306;
    *(uint8_t*)0x7fff001fec71 = t307;
    *(uint64_t*)0x7fff001fec70 = v3249;

    // 0x1420b5378: mov qword ptr [rbp - 0x1d0], rdx
    *(uint64_t*)0x7fff001fec60 = v3262;

    // 0x1420b5386: mov qword ptr [rbp - 0x1c8], rdx
    *(uint64_t*)0x7fff001fec68 = v3275;

    // 0x1420b5394: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t308;
    *(uint8_t*)0x7fff001fed36 = t309;
    *(uint8_t*)0x7fff001fed35 = t310;
    *(uint8_t*)0x7fff001fed34 = t311;
    *(uint8_t*)0x7fff001fed33 = t312;
    *(uint8_t*)0x7fff001fed32 = t313;
    *(uint8_t*)0x7fff001fed31 = t314;
    *(uint64_t*)0x7fff001fed30 = v3288;

    // 0x1420b53a2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t315;
    *(uint8_t*)0x7fff001fed6e = t316;
    *(uint8_t*)0x7fff001fed6d = t317;
    *(uint8_t*)0x7fff001fed6c = t318;
    *(uint8_t*)0x7fff001fed6b = t319;
    *(uint8_t*)0x7fff001fed6a = t320;
    *(uint8_t*)0x7fff001fed69 = t321;
    *(uint64_t*)0x7fff001fed68 = v3301;

    // 0x1420b53b0: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t322;
    *(uint8_t*)0x7fff001fec56 = t323;
    *(uint8_t*)0x7fff001fec55 = t324;
    *(uint8_t*)0x7fff001fec54 = t325;
    *(uint8_t*)0x7fff001fec53 = t326;
    *(uint8_t*)0x7fff001fec52 = t327;
    *(uint8_t*)0x7fff001fec51 = t328;
    *(uint64_t*)0x7fff001fec50 = v3314;

    // 0x1420b53be: mov qword ptr [rbp - 0x1f0], rdx
    *(uint64_t*)0x7fff001fec40 = v3327;

    // 0x1420b53cc: mov qword ptr [rbp - 0x1e8], rdx
    *(uint64_t*)0x7fff001fec48 = v3340;

    // 0x1420b53ec: cmp rdi, 0x46
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b540b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t329;
    *(uint8_t*)0x7fff001fedee = t330;
    *(uint8_t*)0x7fff001feded = t331;
    *(uint8_t*)0x7fff001fedec = t332;
    *(uint8_t*)0x7fff001fedeb = t333;
    *(uint8_t*)0x7fff001fedea = t334;
    *(uint8_t*)0x7fff001fede9 = t335;
    *(uint64_t*)0x7fff001fede8 = v3117;

    // 0x1420b5426: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t336;
    *(uint8_t*)0x7fff001fec5e = t337;
    *(uint8_t*)0x7fff001fec5d = t338;
    *(uint8_t*)0x7fff001fec5c = t339;
    *(uint8_t*)0x7fff001fec5b = t340;
    *(uint8_t*)0x7fff001fec5a = t341;
    *(uint8_t*)0x7fff001fec59 = t342;
    *(uint64_t*)0x7fff001fec58 = v3458;

    // 0x1420b542d: cmp r8, rax
    *(bytes<0>*)<sym> = t343;

    // 0x1420b5430: mov eax, edx
    *(bytes<0>*)<sym> = t344;

    // 0x1420b5432: adc eax, 0
    *(bytes<0>*)<sym> = t345;

    // 0x1420b5587: test r13d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b55ac: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b55b2: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b55ea: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v4038;

    // 0x1420b5618: mov qword ptr [rbx + r8], rcx
    *(uint64_t*)0x7fff001fec30 = v4090;

    // 0x1420b5803: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4535;

    // 0x1420b580b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4550;

    // 0x1420b582c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xa6c91b732847845;

    // 0x1420b5833: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4598;

    // 0x1420b5847: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xa6c91b732847846;

    // 0x1420b5918: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4831;

    // 0x1420b5924: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4846;

    // 0x1420b592c: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v4859;

    // 0x1420b5937: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4872;

    // 0x1420b5942: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4885;

    // 0x1420b594d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4898;

    // 0x1420b5983: mov qword ptr [rbp - 0x158], r10
    *(uint64_t*)0x7fff001fecd8 = v4975;

    // 0x1420b59f9: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v5101;

    // 0x1420b5ae1: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t346;
    *(uint8_t*)0x7fff001fecb6 = t347;
    *(uint8_t*)0x7fff001fecb5 = t348;
    *(uint8_t*)0x7fff001fecb4 = t349;
    *(uint8_t*)0x7fff001fecb3 = t350;
    *(uint8_t*)0x7fff001fecb2 = t351;
    *(uint8_t*)0x7fff001fecb1 = t352;
    *(uint64_t*)0x7fff001fecb0 = v5366;

    // 0x1420b5b37: cmp rbx, rax
    *(bytes<0>*)<sym> = t353;

    // 0x1420b5b46: and eax, edi
    *(bytes<0>*)<sym> = t354;

    // 0x1420b5b4b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t355;
    *(uint8_t*)0x7fff001fecce = t356;
    *(uint8_t*)0x7fff001feccd = t357;
    *(uint8_t*)0x7fff001feccc = t358;
    *(uint8_t*)0x7fff001feccb = t359;
    *(uint8_t*)0x7fff001fecca = t360;
    *(uint8_t*)0x7fff001fecc9 = t361;
    *(uint64_t*)0x7fff001fecc8 = v5485;

    // 0x1420b5c11: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5713;

    // 0x1420b5c62: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xaaddf94c6457cdbc;

    // 0x1420b5c98: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v5867;

    // 0x1420b5ca9: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v5896;

    // 0x1420b5d77: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v5043;

    // 0x1420b5d97: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6175;

    // 0x1420b5de7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfe62e96bbdcb2e2e;

    // 0x1420b5dfa: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v6284;

    // 0x1420b5e30: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v6355;

    // 0x1420b5e3d: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t362;
    *(uint8_t*)0x7fff001fede6 = t363;
    *(uint8_t*)0x7fff001fede5 = t364;
    *(uint8_t*)0x7fff001fede4 = t365;
    *(uint8_t*)0x7fff001fede3 = t366;
    *(uint8_t*)0x7fff001fede2 = t367;
    *(uint8_t*)0x7fff001fede1 = t368;
    *(uint64_t*)0x7fff001fede0 = v5954;

    // 0x1420b5e44: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v6192;

    // 0x1420b5eb4: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6527;

    // 0x1420b5ede: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v6573;

    // 0x1420b5ef2: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdf3892e4fc8e78d3;

    // 0x1420b5f3f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x634032695987c9aa;

    // 0x1420b5f48: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6690;

    // 0x1420b5f8e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa8d23c0d4abb5ae3;

    // 0x1420b5fa5: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v6076;

    // 0x1420b5fce: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v6860;

    // 0x1420b6013: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6948;

    // 0x1420b601a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t369;
    *(uint8_t*)0x7fff001fed16 = t370;
    *(uint8_t*)0x7fff001fed15 = t371;
    *(uint8_t*)0x7fff001fed14 = t372;
    *(uint8_t*)0x7fff001fed13 = t373;
    *(uint8_t*)0x7fff001fed12 = t374;
    *(uint8_t*)0x7fff001fed11 = t375;
    *(uint64_t*)0x7fff001fed10 = v6970;

    // 0x1420b6075: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7087;

    // 0x1420b608d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7109;

    // 0x1420b6094: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t376;
    *(uint8_t*)0x7fff001fed66 = t377;
    *(uint8_t*)0x7fff001fed65 = t378;
    *(uint8_t*)0x7fff001fed64 = t379;
    *(uint8_t*)0x7fff001fed63 = t380;
    *(uint8_t*)0x7fff001fed62 = t381;
    *(uint8_t*)0x7fff001fed61 = t382;
    *(uint64_t*)0x7fff001fed60 = v7133;

    // 0x1420b60ed: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7235;

    // 0x1420b60f4: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7254;

    // 0x1420b612b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t383;
    *(uint8_t*)0x7fff001fed5e = t384;
    *(uint8_t*)0x7fff001fed5d = t385;
    *(uint8_t*)0x7fff001fed5c = t386;
    *(uint8_t*)0x7fff001fed5b = t387;
    *(uint8_t*)0x7fff001fed5a = t388;
    *(uint8_t*)0x7fff001fed59 = t389;
    *(uint64_t*)0x7fff001fed58 = v7320;

    // 0x1420b615d: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7373;

    // 0x1420b6164: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v7392;

    // 0x1420b6184: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v7429;

    // 0x1420b61a9: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7471;

    // 0x1420b61fc: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7581;

    // 0x1420b6203: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v7600;

    // 0x1420b6230: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7641;

    // 0x1420b624e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t390;
    *(uint8_t*)0x7fff001fed76 = t391;
    *(uint8_t*)0x7fff001fed75 = t392;
    *(uint8_t*)0x7fff001fed74 = t393;
    *(uint8_t*)0x7fff001fed73 = t394;
    *(uint8_t*)0x7fff001fed72 = t395;
    *(uint8_t*)0x7fff001fed71 = t396;
    *(uint64_t*)0x7fff001fed70 = v7678;

    // 0x1420b627e: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v7729;

    // 0x1420b6288: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v7748;

    // 0x1420b62bd: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7801;

    // 0x1420b62f2: mov edx, r13d
    *(bytes<0>*)<sym> = t397;

    // 0x1420b6323: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7917;

    // 0x1420b633f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t398;
    *(uint8_t*)0x7fff001fee0e = t399;
    *(uint8_t*)0x7fff001fee0d = t400;
    *(uint8_t*)0x7fff001fee0c = t401;
    *(uint8_t*)0x7fff001fee0b = t402;
    *(uint8_t*)0x7fff001fee0a = t403;
    *(uint8_t*)0x7fff001fee09 = t404;
    *(uint64_t*)0x7fff001fee08 = v7952;

    // 0x1420b6371: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7233;

    // 0x1420b6390: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t405;
    *(uint8_t*)0x7fff001fee06 = t406;
    *(uint8_t*)0x7fff001fee05 = t407;
    *(uint8_t*)0x7fff001fee04 = t408;
    *(uint8_t*)0x7fff001fee03 = t409;
    *(uint8_t*)0x7fff001fee02 = t410;
    *(uint8_t*)0x7fff001fee01 = t411;
    *(uint64_t*)0x7fff001fee00 = v8050;

    // 0x1420b63da: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t412;
    *(uint8_t*)0x7fff001fedfe = t413;
    *(uint8_t*)0x7fff001fedfd = t414;
    *(uint8_t*)0x7fff001fedfc = t415;
    *(uint8_t*)0x7fff001fedfb = t416;
    *(uint8_t*)0x7fff001fedfa = t417;
    *(uint8_t*)0x7fff001fedf9 = t418;
    *(uint64_t*)0x7fff001fedf8 = v8135;

    // 0x1420b640c: cmp rax, 1
    *(bytes<0>*)<sym> = t419;

    // 0x1420b6410: adc edx, -1
    *(bytes<0>*)<sym> = t420;

    // 0x1420b6413: sub edx, esi
    *(bytes<0>*)<sym> = t421;

    // 0x1420b6418: cmp rcx, rax
    *(bytes<0>*)<sym> = t422;

    // 0x1420b641b: adc edx, 0
    *(bytes<0>*)<sym> = t423;

    // 0x1420b6436: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v8257;

    // 0x1420b652d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t424;
    *(uint8_t*)0x7fff001fee46 = t425;
    *(uint8_t*)0x7fff001fee45 = t426;
    *(uint8_t*)0x7fff001fee44 = t427;
    *(uint8_t*)0x7fff001fee43 = t428;
    *(uint8_t*)0x7fff001fee42 = t429;
    *(uint8_t*)0x7fff001fee41 = t430;
    *(uint64_t*)0x7fff001fee40 = v8555;

    // 0x1420b6538: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v8568;

    // 0x1420b6541: mov qword ptr [r12 + 0x20], rcx
    *(uint64_t*)0x7fff001fee60 = v8581;

    // 0x1420b654a: mov qword ptr [r12 + 0x28], rcx
    *(uint64_t*)0x7fff001fee68 = v8594;

    // 0x1420b6556: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t438;
    *(uint8_t*)0x7fff001fee76 = t439;
    *(uint8_t*)0x7fff001fee75 = t440;
    *(uint8_t*)0x7fff001fee74 = t441;
    *(uint8_t*)0x7fff001fee73 = t442;
    *(uint8_t*)0x7fff001fee72 = t443;
    *(uint8_t*)0x7fff001fee71 = t444;
    *(uint64_t*)0x7fff001fee70 = v8607;

    // 0x1420b655f: mov qword ptr [r12 + 0x38], rcx
    *(uint64_t*)0x7fff001fee78 = v8620;

    // 0x1420b6568: mov qword ptr [r12 + 0x40], rcx
    *(uint64_t*)0x7fff001fee80 = v8633;

    // 0x1420b6574: mov qword ptr [r12 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v8646;

    // 0x1420b6579: mov qword ptr [r12 + 0x50], r14
    *(uint64_t*)0x7fff001fee90 = v7539;

    // 0x1420b6582: mov qword ptr [r12 + 0x68], rcx
    *(uint64_t*)0x7fff001feea8 = v8670;

    // 0x1420b658e: mov qword ptr [r12 + 0x70], rcx
    *(uint64_t*)0x7fff001feeb0 = v8683;

    // 0x1420b659a: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t445;
    *(uint8_t*)0x7fff001feece = t446;
    *(uint8_t*)0x7fff001feecd = t447;
    *(uint8_t*)0x7fff001feecc = t448;
    *(uint8_t*)0x7fff001feecb = t449;
    *(uint8_t*)0x7fff001feeca = t450;
    *(uint8_t*)0x7fff001feec9 = t451;
    *(uint64_t*)0x7fff001feec8 = v8696;

    // 0x1420b65a6: mov qword ptr [r12 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v8709;

    // 0x1420b65b5: mov qword ptr [r12 + 0xb0], rcx
    *(uint64_t*)0x7fff001feef0 = v8722;

    // 0x1420b65c4: mov qword ptr [r12 + 0xb8], rcx
    *(uint64_t*)0x7fff001feef8 = v8735;

    // 0x1420b65d3: mov qword ptr [r12 + 0xd8], rcx
    *(uint64_t*)0x7fff001fef18 = v8748;

    // 0x1420b65db: mov qword ptr [r12 + 0xe0], r15
    *(uint64_t*)0x7fff001fef20 = v7820;

    // 0x1420b65ea: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v8772;

    // 0x1420b65f6: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t452;
    *(uint8_t*)0x7fff001fef3e = t453;
    *(uint8_t*)0x7fff001fef3d = t454;
    *(uint8_t*)0x7fff001fef3c = t455;
    *(uint8_t*)0x7fff001fef3b = t456;
    *(uint8_t*)0x7fff001fef3a = t457;
    *(uint8_t*)0x7fff001fef39 = t458;
    *(uint64_t*)0x7fff001fef38 = v8785;

    // 0x1420b65fe: mov qword ptr [r12 + 0x110], rbx
    *(uint64_t*)0x7fff001fef50 = v8018;

    // 0x1420b6606: mov qword ptr [r12 + 0x118], r11
    *(uint64_t*)0x7fff001fef58 = v8026;

    // 0x1420b6612: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t459;
    *(uint8_t*)0x7fff001fef66 = t460;
    *(uint8_t*)0x7fff001fef65 = t461;
    *(uint8_t*)0x7fff001fef64 = t462;
    *(uint8_t*)0x7fff001fef63 = t463;
    *(uint8_t*)0x7fff001fef62 = t464;
    *(uint8_t*)0x7fff001fef61 = t465;
    *(uint64_t*)0x7fff001fef60 = v8820;

    // 0x1420b661a: mov qword ptr [r12 + 0x140], r9
    *(uint64_t*)0x7fff001fef80 = v8103;

    // 0x1420b6622: mov qword ptr [r12 + 0x148], r8
    *(uint64_t*)0x7fff001fef88 = v8111;

    // 0x1420b66c3: and r8d, 0x7ba602d
    *(bytes<0>*)<sym> = t466;

    // 0x1420b66ca: cmp rdx, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x1420b66cd: adc esi, 0
    *(bytes<0>*)<sym> = t468;

    // 0x1420b66d3: cmp rdx, rax
    *(bytes<0>*)<sym> = t469;

    // 0x1420b66d6: sbb esi, r8d
    *(bytes<0>*)<sym> = t470;

    // 0x1420b66dd: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t471;
    *(uint8_t*)0x7fff001fef96 = t472;
    *(uint8_t*)0x7fff001fef95 = t473;
    *(uint8_t*)0x7fff001fef94 = t474;
    *(uint8_t*)0x7fff001fef93 = t475;
    *(uint8_t*)0x7fff001fef92 = t476;
    *(uint8_t*)0x7fff001fef91 = t477;
    *(uint64_t*)0x7fff001fef90 = v9064;

    // 0x1420b66e5: add esi, 0x7dd3016
    *(bytes<0>*)<sym> = t478;

    // 0x1420b672f: cmp rax, 0x4a
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b6736: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t479;
    *(uint8_t*)0x7fff001fef9e = t480;
    *(uint8_t*)0x7fff001fef9d = t481;
    *(uint8_t*)0x7fff001fef9c = t482;
    *(uint8_t*)0x7fff001fef9b = t483;
    *(uint8_t*)0x7fff001fef9a = t484;
    *(uint8_t*)0x7fff001fef99 = t485;
    *(uint64_t*)0x7fff001fef98 = v8939;

    // 0x1420b676d: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
    *(uint64_t*)0x7fff001fefb0 = v9262;

    // 0x1420b67aa: mov qword ptr [r12 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v9317;

    // 0x1420b67b2: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v9325;

    // 0x1420b685b: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9511;

    // 0x1420b686a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t493;
    *(uint8_t*)0x7fff001fefe6 = t494;
    *(uint8_t*)0x7fff001fefe5 = t495;
    *(uint8_t*)0x7fff001fefe4 = t496;
    *(uint8_t*)0x7fff001fefe3 = t497;
    *(uint8_t*)0x7fff001fefe2 = t498;
    *(uint8_t*)0x7fff001fefe1 = t499;
    *(uint64_t*)0x7fff001fefe0 = v9530;

    // 0x14042cd06: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x14042cd0a;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t500;
    *(uint8_t*)0x7fff001feff6 = t501;
    *(uint8_t*)0x7fff001feff5 = t502;
    *(uint8_t*)0x7fff001feff4 = t503;
    *(uint8_t*)0x7fff001feff3 = t504;
    *(uint8_t*)0x7fff001feff2 = t505;
    *(uint8_t*)0x7fff001feff1 = t506;
    *(uint64_t*)0x7fff001feff0 = v9793;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v9769;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t507;
    *(uint8_t*)0x7fff001fefe6 = t508;
    *(uint8_t*)0x7fff001fefe5 = t509;
    *(uint8_t*)0x7fff001fefe4 = t510;
    *(uint8_t*)0x7fff001fefe3 = t511;
    *(uint8_t*)0x7fff001fefe2 = t512;
    *(uint8_t*)0x7fff001fefe1 = t513;
    *(uint64_t*)0x7fff001fefe0 = v9777;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t514;
    *(uint8_t*)0x7fff001fefde = t515;
    *(uint8_t*)0x7fff001fefdd = t516;
    *(uint8_t*)0x7fff001fefdc = t517;
    *(uint8_t*)0x7fff001fefdb = t518;
    *(uint8_t*)0x7fff001fefda = t519;
    *(uint8_t*)0x7fff001fefd9 = t520;
    *(uint64_t*)0x7fff001fefd8 = v9809;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t521;
    *(uint8_t*)0x7fff001fefd6 = t522;
    *(uint8_t*)0x7fff001fefd5 = t523;
    *(uint8_t*)0x7fff001fefd4 = t524;
    *(uint8_t*)0x7fff001fefd3 = t525;
    *(uint8_t*)0x7fff001fefd2 = t526;
    *(uint8_t*)0x7fff001fefd1 = t527;
    *(uint64_t*)0x7fff001fefd0 = v9807;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v9813;

    // 0x14042cd12: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x14042cd17;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t528;
    *(uint8_t*)0x7fff001fee4e = t529;
    *(uint8_t*)0x7fff001fee4d = t530;
    *(uint8_t*)0x7fff001fee4c = t531;
    *(uint8_t*)0x7fff001fee4b = t532;
    *(uint8_t*)0x7fff001fee4a = t533;
    *(uint8_t*)0x7fff001fee49 = t534;
    *(uint64_t*)0x7fff001fee48 = v9924;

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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t535;
    *(uint8_t*)0x7fff001fee76 = t536;
    *(uint8_t*)0x7fff001fee75 = t537;
    *(uint8_t*)0x7fff001fee74 = t538;
    *(uint8_t*)0x7fff001fee73 = t539;
    *(uint8_t*)0x7fff001fee72 = t540;
    *(uint8_t*)0x7fff001fee71 = t541;
    *(uint64_t*)0x7fff001fee70 = v9909;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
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
    *(uint64_t*)0x7fff001fee88 = v9767;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v9966;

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
    *(uint8_t*)0x7fff001feecf = t542;
    *(uint8_t*)0x7fff001feece = t543;
    *(uint8_t*)0x7fff001feecd = t544;
    *(uint8_t*)0x7fff001feecc = t545;
    *(uint8_t*)0x7fff001feecb = t546;
    *(uint8_t*)0x7fff001feeca = t547;
    *(uint8_t*)0x7fff001feec9 = t548;
    *(uint64_t*)0x7fff001feec8 = v9963;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9905;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10181;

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
    *(uint64_t*)0x7fff001fee30 = v10195;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10229;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v10242;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t549;
    *(uint8_t*)0x7fff001fee26 = t550;
    *(uint8_t*)0x7fff001fee25 = t551;
    *(uint8_t*)0x7fff001fee24 = t552;
    *(uint8_t*)0x7fff001fee23 = t553;
    *(uint8_t*)0x7fff001fee22 = t554;
    *(uint8_t*)0x7fff001fee21 = t555;
    *(uint64_t*)0x7fff001fee20 = v9957;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v10304;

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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t556;
    *(uint8_t*)0x7fff001fef2e = t557;
    *(uint8_t*)0x7fff001fef2d = t558;
    *(uint8_t*)0x7fff001fef2c = t559;
    *(uint8_t*)0x7fff001fef2b = t560;
    *(uint8_t*)0x7fff001fef2a = t561;
    *(uint8_t*)0x7fff001fef29 = t562;
    *(uint64_t*)0x7fff001fef28 = v9787;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0xff;
    *(uint8_t*)0x7fff001fef36 = 0x51;
    *(uint8_t*)0x7fff001fef35 = 0xaf;
    *(uint8_t*)0x7fff001fef34 = 0xd7;
    *(uint8_t*)0x7fff001fef33 = 0xed;
    *(uint8_t*)0x7fff001fef32 = 0x55;
    *(uint8_t*)0x7fff001fef31 = 0x8c;
    *(uint64_t*)0x7fff001fef30 = v10320;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t563;
    *(uint8_t*)0x7fff001fef3e = t564;
    *(uint8_t*)0x7fff001fef3d = t565;
    *(uint8_t*)0x7fff001fef3c = t566;
    *(uint8_t*)0x7fff001fef3b = t567;
    *(uint8_t*)0x7fff001fef3a = t568;
    *(uint8_t*)0x7fff001fef39 = t569;
    *(uint64_t*)0x7fff001fef38 = v9791;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t570;
    *(uint8_t*)0x7fff001fef46 = t571;
    *(uint8_t*)0x7fff001fef45 = t572;
    *(uint8_t*)0x7fff001fef44 = t573;
    *(uint8_t*)0x7fff001fef43 = t574;
    *(uint8_t*)0x7fff001fef42 = t575;
    *(uint8_t*)0x7fff001fef41 = t576;
    *(uint64_t*)0x7fff001fef40 = v9969;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9795;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t577;
    *(uint8_t*)0x7fff001fef66 = t578;
    *(uint8_t*)0x7fff001fef65 = t579;
    *(uint8_t*)0x7fff001fef64 = t580;
    *(uint8_t*)0x7fff001fef63 = t581;
    *(uint8_t*)0x7fff001fef62 = t582;
    *(uint8_t*)0x7fff001fef61 = t583;
    *(uint64_t*)0x7fff001fef60 = v9799;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9801;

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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t584;
    *(uint8_t*)0x7fff001fef96 = t585;
    *(uint8_t*)0x7fff001fef95 = t586;
    *(uint8_t*)0x7fff001fef94 = t587;
    *(uint8_t*)0x7fff001fef93 = t588;
    *(uint8_t*)0x7fff001fef92 = t589;
    *(uint8_t*)0x7fff001fef91 = t590;
    *(uint64_t*)0x7fff001fef90 = v10317;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t591;
    *(uint8_t*)0x7fff001fef9e = t592;
    *(uint8_t*)0x7fff001fef9d = t593;
    *(uint8_t*)0x7fff001fef9c = t594;
    *(uint8_t*)0x7fff001fef9b = t595;
    *(uint8_t*)0x7fff001fef9a = t596;
    *(uint8_t*)0x7fff001fef99 = t597;
    *(uint64_t*)0x7fff001fef98 = v9960;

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
    *(uint8_t*)0x7fff001fefb7 = t598;
    *(uint8_t*)0x7fff001fefb6 = t599;
    *(uint8_t*)0x7fff001fefb5 = t600;
    *(uint8_t*)0x7fff001fefb4 = t601;
    *(uint8_t*)0x7fff001fefb3 = t602;
    *(uint8_t*)0x7fff001fefb2 = t603;
    *(uint8_t*)0x7fff001fefb1 = t604;
    *(uint64_t*)0x7fff001fefb0 = v9813;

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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042cd21: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10591;

    // 0x14016d5b6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2e;
    *(uint8_t*)0x7fff001fee46 = 0x85;
    *(uint8_t*)0x7fff001fee45 = 0x8d;
    *(uint8_t*)0x7fff001fee44 = 0x79;
    *(uint8_t*)0x7fff001fee43 = 0x35;
    *(uint8_t*)0x7fff001fee42 = 0xba;
    *(uint8_t*)0x7fff001fee41 = 0x79;
    *(uint64_t*)0x7fff001fee40 = v10624;

    // 0x14016d5c7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9d;
    *(uint8_t*)0x7fff001fefde = 0x54;
    *(uint8_t*)0x7fff001fefdd = 0xd6;
    *(uint8_t*)0x7fff001fefdc = 0xd7;
    *(uint8_t*)0x7fff001fefdb = 0xcc;
    *(uint8_t*)0x7fff001fefda = 0x48;
    *(uint8_t*)0x7fff001fefd9 = 0x52;
    *(uint64_t*)0x7fff001fefd8 = v10645;

    // 0x14080b69c: push rbp
    *(uint8_t*)0x7fff001fee37 = t577;
    *(uint8_t*)0x7fff001fee36 = t578;
    *(uint8_t*)0x7fff001fee35 = t579;
    *(uint8_t*)0x7fff001fee34 = t580;
    *(uint8_t*)0x7fff001fee33 = t581;
    *(uint8_t*)0x7fff001fee32 = t582;
    *(uint8_t*)0x7fff001fee31 = t583;
    *(uint64_t*)0x7fff001fee30 = v9799;

    // 0x14080b6bc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x9d;
    *(uint8_t*)0x7fff001fee06 = 0x54;
    *(uint8_t*)0x7fff001fee05 = 0xd6;
    *(uint8_t*)0x7fff001fee04 = 0xd7;
    *(uint8_t*)0x7fff001fee03 = 0xcc;
    *(uint8_t*)0x7fff001fee02 = 0x48;
    *(uint8_t*)0x7fff001fee01 = 0x52;
    *(uint64_t*)0x7fff001fee00 = v10710;

    // 0x14080b6d9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x907281fad5e273e;

    // 0x14080b6e9: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10753;

    // 0x14080b700: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10790;

    // 0x14080b70e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v10811;

    // 0x14080b712: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v10708;

    // 0x14080b729: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v10851;

    // 0x14080b730: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v10870;

    // 0x14080b73e: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v10891;

    // 0x14080b754: mov qword ptr [rbp - 0x620], rdx
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint64_t*)0x7fff001fe810 = v10920;

    // 0x14080b762: mov dword ptr [rbp - 0x32c], edx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x14080b771: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10963;

    // 0x14080b78c: mov qword ptr [rbp - 0x608], rcx
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint64_t*)0x7fff001fe828 = v11006;

    // 0x14080b7a6: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v11049;

    // 0x14080b7d8: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v11108;

    // 0x14080b7f6: mov qword ptr [rbp - 0x5c0], rcx
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x0;
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint64_t*)0x7fff001fe870 = v11144;

    // 0x14080b84c: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11193;

    // 0x14080b879: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10749;

    // 0x14080b892: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v11325;

    // 0x14080b8ad: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v11355;

    // 0x14080b8c8: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v11388;

    // 0x14080b8d6: mov qword ptr [rbp - 0x598], rcx
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint64_t*)0x7fff001fe898 = v11411;

    // 0x14080b8e4: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v11431;

    // 0x14080b8f6: mov qword ptr [rbp - 0x628], rsi
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v11453;

    // 0x14080b90c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080b916: mov dword ptr [rbp - 0x350], esi
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x1;
    *(uint32_t*)0x7fff001feae0 = 0x1;

    // 0x14080b94e: mov qword ptr [rbp - 0x2d8], r9
    *(uint8_t*)0x7fff001feb5f = 0x98;
    *(uint8_t*)0x7fff001feb5e = 0x35;
    *(uint8_t*)0x7fff001feb5d = 0xb1;
    *(uint8_t*)0x7fff001feb5c = 0x46;
    *(uint8_t*)0x7fff001feb5b = 0xc5;
    *(uint8_t*)0x7fff001feb5a = 0x86;
    *(uint8_t*)0x7fff001feb59 = 0x2d;
    *(uint64_t*)0x7fff001feb58 = v11302;

    // 0x14080b961: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080b96a: mov dword ptr [rbp - 0x354], edx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x1;
    *(uint32_t*)0x7fff001feadc = 0x1;

    // 0x14080b9b1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080b9c1: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x2e;
    *(uint8_t*)0x7fff001fe9ee = 0x85;
    *(uint8_t*)0x7fff001fe9ed = 0x8d;
    *(uint8_t*)0x7fff001fe9ec = 0x79;
    *(uint8_t*)0x7fff001fe9eb = 0x35;
    *(uint8_t*)0x7fff001fe9ea = 0xba;
    *(uint8_t*)0x7fff001fe9e9 = 0x79;
    *(uint64_t*)0x7fff001fe9e8 = v11691;

    // 0x14080b9cd: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t605;
    *(uint8_t*)0x7fff001feb76 = t606;
    *(uint8_t*)0x7fff001feb75 = t607;
    *(uint8_t*)0x7fff001feb74 = t608;
    *(uint8_t*)0x7fff001feb73 = t609;
    *(uint8_t*)0x7fff001feb72 = t610;
    *(uint8_t*)0x7fff001feb71 = t611;
    *(uint64_t*)0x7fff001feb70 = v11704;

    // 0x14080b9d9: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v11717;

    // 0x14080b9e2: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v11730;

    // 0x14080b9ee: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = t612;
    *(uint8_t*)0x7fff001feb7e = t613;
    *(uint8_t*)0x7fff001feb7d = t614;
    *(uint8_t*)0x7fff001feb7c = t615;
    *(uint8_t*)0x7fff001feb7b = t616;
    *(uint8_t*)0x7fff001feb7a = t617;
    *(uint8_t*)0x7fff001feb79 = t618;
    *(uint64_t*)0x7fff001feb78 = v11743;

    // 0x14080b9fa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11756;

    // 0x14080ba09: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = t619;
    *(uint8_t*)0x7fff001fea96 = t620;
    *(uint8_t*)0x7fff001fea95 = t621;
    *(uint8_t*)0x7fff001fea94 = t622;
    *(uint8_t*)0x7fff001fea93 = t623;
    *(uint8_t*)0x7fff001fea92 = t624;
    *(uint8_t*)0x7fff001fea91 = t625;
    *(uint64_t*)0x7fff001fea90 = v11769;

    // 0x14080ba18: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x1;
    *(uint8_t*)0x7fff001fe9e3 = 0x40;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x3d;
    *(uint64_t*)0x7fff001fe9e0 = v11782;

    // 0x14080ba27: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t626;
    *(uint8_t*)0x7fff001fec86 = t627;
    *(uint8_t*)0x7fff001fec85 = t628;
    *(uint8_t*)0x7fff001fec84 = t629;
    *(uint8_t*)0x7fff001fec83 = t630;
    *(uint8_t*)0x7fff001fec82 = t631;
    *(uint8_t*)0x7fff001fec81 = t632;
    *(uint64_t*)0x7fff001fec80 = v11795;

    // 0x14080ba36: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0xff;
    *(uint8_t*)0x7fff001fec56 = 0x51;
    *(uint8_t*)0x7fff001fec55 = 0xaf;
    *(uint8_t*)0x7fff001fec54 = 0xd7;
    *(uint8_t*)0x7fff001fec53 = 0xed;
    *(uint8_t*)0x7fff001fec52 = 0x55;
    *(uint8_t*)0x7fff001fec51 = 0x8c;
    *(uint64_t*)0x7fff001fec50 = v11808;

    // 0x14080ba45: mov qword ptr [rbp - 0x5d0], rcx
    *(uint8_t*)0x7fff001fe867 = t633;
    *(uint8_t*)0x7fff001fe866 = t634;
    *(uint8_t*)0x7fff001fe865 = t635;
    *(uint8_t*)0x7fff001fe864 = t636;
    *(uint8_t*)0x7fff001fe863 = t637;
    *(uint8_t*)0x7fff001fe862 = t638;
    *(uint8_t*)0x7fff001fe861 = t639;
    *(uint64_t*)0x7fff001fe860 = v11821;

    // 0x14080ba54: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v11834;

    // 0x14080ba63: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11847;

    // 0x14080ba6f: mov qword ptr [rbp - 0x5d8], rcx
    *(uint8_t*)0x7fff001fe85f = t640;
    *(uint8_t*)0x7fff001fe85e = t641;
    *(uint8_t*)0x7fff001fe85d = t642;
    *(uint8_t*)0x7fff001fe85c = t643;
    *(uint8_t*)0x7fff001fe85b = t644;
    *(uint8_t*)0x7fff001fe85a = t645;
    *(uint8_t*)0x7fff001fe859 = t646;
    *(uint64_t*)0x7fff001fe858 = v11860;

    // 0x14080ba7e: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v11873;

    // 0x14080ba95: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t647;
    *(uint8_t*)0x7fff001fed36 = t648;
    *(uint8_t*)0x7fff001fed35 = t649;
    *(uint8_t*)0x7fff001fed34 = t650;
    *(uint8_t*)0x7fff001fed33 = t651;
    *(uint8_t*)0x7fff001fed32 = t652;
    *(uint8_t*)0x7fff001fed31 = t653;
    *(uint64_t*)0x7fff001fed30 = v11888;

    // 0x14080baa4: mov qword ptr [rbp - 0x638], rcx
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x0;
    *(uint8_t*)0x7fff001fe7fb = 0x0;
    *(uint8_t*)0x7fff001fe7fa = 0x0;
    *(uint8_t*)0x7fff001fe7f9 = 0x0;
    *(uint64_t*)0x7fff001fe7f8 = v11901;

    // 0x14080bab3: mov qword ptr [rbp - 0x630], rcx
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint64_t*)0x7fff001fe800 = v11914;

    // 0x14080bac2: mov qword ptr [rbp - 0x640], rcx
    *(uint8_t*)0x7fff001fe7f7 = t654;
    *(uint8_t*)0x7fff001fe7f6 = t655;
    *(uint8_t*)0x7fff001fe7f5 = t656;
    *(uint8_t*)0x7fff001fe7f4 = t657;
    *(uint8_t*)0x7fff001fe7f3 = t658;
    *(uint8_t*)0x7fff001fe7f2 = t659;
    *(uint8_t*)0x7fff001fe7f1 = t660;
    *(uint64_t*)0x7fff001fe7f0 = v11927;

    // 0x14080bad1: mov qword ptr [rbp - 0x688], rcx
    *(uint8_t*)0x7fff001fe7af = 0x0;
    *(uint8_t*)0x7fff001fe7ae = 0x0;
    *(uint8_t*)0x7fff001fe7ad = 0x0;
    *(uint8_t*)0x7fff001fe7ac = 0x0;
    *(uint8_t*)0x7fff001fe7ab = 0x0;
    *(uint8_t*)0x7fff001fe7aa = 0x0;
    *(uint8_t*)0x7fff001fe7a9 = 0x0;
    *(uint64_t*)0x7fff001fe7a8 = v11940;

    // 0x14080bae0: mov qword ptr [rbp - 0x680], rcx
    *(uint8_t*)0x7fff001fe7b7 = 0x0;
    *(uint8_t*)0x7fff001fe7b6 = 0x0;
    *(uint8_t*)0x7fff001fe7b5 = 0x0;
    *(uint8_t*)0x7fff001fe7b4 = 0x0;
    *(uint8_t*)0x7fff001fe7b3 = 0x0;
    *(uint8_t*)0x7fff001fe7b2 = 0x0;
    *(uint8_t*)0x7fff001fe7b1 = 0x0;
    *(uint64_t*)0x7fff001fe7b0 = v11953;

    // 0x14080bafa: mov dword ptr [rbp - 0x34c], edx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x1;
    *(uint32_t*)0x7fff001feae4 = 0x1;

    // 0x14080bb07: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v11985;

    // 0x14080bb1d: mov dword ptr [rbp - 0x320], ecx
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint8_t*)0x7fff001feb10 = 0x0;
    *(uint32_t*)0x7fff001feb10 = 0x0;

    // 0x14080bb28: mov qword ptr [rbp - 0x600], r10
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v10916;

    // 0x14080bb33: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12050;

    // 0x14080bb4d: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v12093;

    // 0x14080bb63: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v11886;

    // 0x14080bb84: mov qword ptr [rbp - 0x5a8], rdx
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint64_t*)0x7fff001fe888 = v12170;

    // 0x14080bbab: mov byte ptr [rbp - 0x27], dl
    *(uint8_t*)0x7fff001fee09 = 0x0;

    // 0x14080bbae: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bbb5: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080bbc2: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v12295;

    // 0x14080bc10: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v10706;

    // 0x14080bc24: mov qword ptr [rbp - 0x538], rdx
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v12425;

    // 0x14080bc2b: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bc31: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080bc3f: mov qword ptr [rbp - 0x530], rax
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v12483;

    // 0x14080bc70: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v11968;

    // 0x14080bca2: mov dword ptr [rbp - 0x314], r9d
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x14080bcb2: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bcbb: mov qword ptr [rbp - 0x548], rax
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v12663;

    // 0x14080bcf6: mov qword ptr [rbp - 0x540], rdi
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v12735;

    // 0x14080bd1c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v12777;

    // 0x14080bd2c: mov dword ptr [rbp - 0x360], r9d
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x14080bd3a: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v12820;

    // 0x14080bd48: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bd51: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v12870;

    // 0x14080bdd9: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bde3: mov dword ptr [rbp - 0x348], edi
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x1;
    *(uint32_t*)0x7fff001feae8 = 0x1;

    // 0x14080bdf3: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12910;

    // 0x14080be22: mov qword ptr [rbp - 0x2d0], r11
    *(uint8_t*)0x7fff001feb67 = 0x1f;
    *(uint8_t*)0x7fff001feb66 = 0xa8;
    *(uint8_t*)0x7fff001feb65 = 0xd;
    *(uint8_t*)0x7fff001feb64 = 0xe;
    *(uint8_t*)0x7fff001feb63 = 0x13;
    *(uint8_t*)0x7fff001feb62 = 0x93;
    *(uint8_t*)0x7fff001feb61 = 0x16;
    *(uint64_t*)0x7fff001feb60 = v13017;

    // 0x14080be35: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080be3e: mov dword ptr [rbp - 0x344], ecx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x1;
    *(uint32_t*)0x7fff001feaec = 0x1;

    // 0x14080be7d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080be88: mov dword ptr [rbp - 0x340], eax
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x1;
    *(uint32_t*)0x7fff001feaf0 = 0x1;

    // 0x14080beba: mov qword ptr [rbp - 0x570], rax
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v13299;

    // 0x14080bed1: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v13342;

    // 0x14080bee1: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bee8: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080bef2: mov qword ptr [rbp - 0x568], r8
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v13408;

    // 0x14080bf35: mov qword ptr [rbp - 0x658], rdi
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint64_t*)0x7fff001fe7d8 = v13501;

    // 0x14080bf40: mov qword ptr [rbp - 0x550], r8
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v13519;

    // 0x14080bf4e: mov qword ptr [rbp - 0x678], r12
    *(uint8_t*)0x7fff001fe7bf = 0x0;
    *(uint8_t*)0x7fff001fe7be = 0x0;
    *(uint8_t*)0x7fff001fe7bd = 0x7f;
    *(uint8_t*)0x7fff001fe7bc = 0xff;
    *(uint8_t*)0x7fff001fe7bb = 0x0;
    *(uint8_t*)0x7fff001fe7ba = 0x1f;
    *(uint8_t*)0x7fff001fe7b9 = 0xee;
    *(uint64_t*)0x7fff001fe7b8 = v10587;

    // 0x14080bf5f: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bf68: mov dword ptr [rbp - 0x364], ecx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x14080bf71: mov dword ptr [rbp - 0x318], ecx
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x14080bf7b: mov qword ptr [rbp - 0x660], rax
    *(uint8_t*)0x7fff001fe7d7 = 0x0;
    *(uint8_t*)0x7fff001fe7d6 = 0x0;
    *(uint8_t*)0x7fff001fe7d5 = 0x0;
    *(uint8_t*)0x7fff001fe7d4 = 0x0;
    *(uint8_t*)0x7fff001fe7d3 = 0x0;
    *(uint8_t*)0x7fff001fe7d2 = 0x0;
    *(uint8_t*)0x7fff001fe7d1 = 0x0;
    *(uint64_t*)0x7fff001fe7d0 = v13612;

    // 0x14080bfa1: mov qword ptr [rbp - 0x580], rcx
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v13653;

    // 0x14080bfbd: mov dword ptr [rbp - 0x36c], r12d
    *(uint8_t*)0x7fff001feac7 = 0xcc;
    *(uint8_t*)0x7fff001feac6 = 0x48;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint32_t*)0x7fff001feac4 = 0xcc480000;

    // 0x14080bfce: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bfd7: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x14080bff8: mov dword ptr [rbp - 0x328], ecx
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint8_t*)0x7fff001feb08 = 0x0;
    *(uint32_t*)0x7fff001feb08 = 0x0;

    // 0x14080c01b: mov byte ptr [rbp - 0x26], cl
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x14080c01e: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c023: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c02f: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14080c057: mov qword ptr [rbp - 0x588], r8
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v13962;

    // 0x14080c081: mov byte ptr [rbp - 0x25], r15b
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x14080c085: cmp r15b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c08b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c096: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v14084;

    // 0x14080c0ca: mov qword ptr [rbp - 0x560], rdi
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint64_t*)0x7fff001fe8d0 = v14146;

    // 0x14080c10d: mov byte ptr [rbp - 0x23], r15b
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x14080c111: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c117: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c125: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v14292;

    // 0x14080c14e: mov qword ptr [rbp - 0x528], rcx
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v14338;

    // 0x14080c187: mov byte ptr [rbp - 0x22], r8b
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x14080c18b: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c192: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c1a0: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v14473;

    // 0x14080c1cf: mov qword ptr [rbp - 0x578], r8
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint64_t*)0x7fff001fe8b8 = v14535;

    // 0x14080c1fe: mov byte ptr [rbp - 0x24], r9b
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x14080c202: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c208: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c213: mov qword ptr [rbp - 0x430], rax
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v14657;

    // 0x14080c29c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c2a3: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v14823;

    // 0x14080c2b4: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14699;

    // 0x14080c2e0: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = 0xb;
    *(uint8_t*)0x7fff001feb6e = 0xe9;
    *(uint8_t*)0x7fff001feb6d = 0x34;
    *(uint8_t*)0x7fff001feb6c = 0x37;
    *(uint8_t*)0x7fff001feb6b = 0xdf;
    *(uint8_t*)0x7fff001feb6a = 0x8;
    *(uint8_t*)0x7fff001feb69 = 0x67;
    *(uint64_t*)0x7fff001feb68 = v14795;

    // 0x14080c2f3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c2f9: mov dword ptr [rbp - 0x238], ecx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x1;
    *(uint32_t*)0x7fff001febf8 = 0x1;

    // 0x14080c33b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c342: mov dword ptr [rbp - 0x330], r15d
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x1;
    *(uint32_t*)0x7fff001feb00 = 0x1;

    // 0x14080c360: mov dword ptr [rbp - 0x31c], ecx
    *(uint8_t*)0x7fff001feb17 = 0xe6;
    *(uint8_t*)0x7fff001feb16 = 0x31;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint32_t*)0x7fff001feb14 = 0xe6310000;

    // 0x14080c370: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c379: mov qword ptr [rbp - 0x590], rax
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0xe6;
    *(uint8_t*)0x7fff001fe8a2 = 0x31;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint64_t*)0x7fff001fe8a0 = v15081;

    // 0x14080c3a5: mov qword ptr [rbp - 0x670], r12
    *(uint8_t*)0x7fff001fe7c7 = 0x0;
    *(uint8_t*)0x7fff001fe7c6 = 0x0;
    *(uint8_t*)0x7fff001fe7c5 = 0x0;
    *(uint8_t*)0x7fff001fe7c4 = 0x0;
    *(uint8_t*)0x7fff001fe7c3 = 0x0;
    *(uint8_t*)0x7fff001fe7c2 = 0x0;
    *(uint8_t*)0x7fff001fe7c1 = 0x0;
    *(uint64_t*)0x7fff001fe7c0 = v15150;

    // 0x14080c3b0: mov qword ptr [rbp - 0x5a0], r10
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint64_t*)0x7fff001fe890 = v15168;

    // 0x14080c3ba: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c3d0: mov dword ptr [rbp - 0x370], edi
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x14080c3d9: mov dword ptr [rbp - 0x324], edi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint32_t*)0x7fff001feb0c = 0x0;

    // 0x14080c3e3: mov qword ptr [rbp - 0x668], rcx
    *(uint8_t*)0x7fff001fe7cf = 0x0;
    *(uint8_t*)0x7fff001fe7ce = 0x0;
    *(uint8_t*)0x7fff001fe7cd = 0x0;
    *(uint8_t*)0x7fff001fe7cc = 0x0;
    *(uint8_t*)0x7fff001fe7cb = 0x0;
    *(uint8_t*)0x7fff001fe7ca = 0x0;
    *(uint8_t*)0x7fff001fe7c9 = 0x0;
    *(uint64_t*)0x7fff001fe7c8 = v15247;

    // 0x14080c404: mov dword ptr [rbp - 0x30c], esi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x14080c426: mov qword ptr [rbp - 0x650], r8
    *(uint8_t*)0x7fff001fe7e7 = 0x0;
    *(uint8_t*)0x7fff001fe7e6 = 0x0;
    *(uint8_t*)0x7fff001fe7e5 = 0x0;
    *(uint8_t*)0x7fff001fe7e4 = 0x0;
    *(uint8_t*)0x7fff001fe7e3 = 0x0;
    *(uint8_t*)0x7fff001fe7e2 = 0x0;
    *(uint8_t*)0x7fff001fe7e1 = 0x0;
    *(uint64_t*)0x7fff001fe7e0 = v15346;

    // 0x14080c437: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c440: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14080c480: mov dword ptr [rbp - 0x304], esi
    *(uint8_t*)0x7fff001feb2f = 0xe6;
    *(uint8_t*)0x7fff001feb2e = 0x31;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint32_t*)0x7fff001feb2c = 0xe6310000;

    // 0x14080c48e: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c497: mov dword ptr [rbp - 0x300], eax
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x0;
    *(uint32_t*)0x7fff001feb30 = 0x0;

    // 0x14080c4cd: mov qword ptr [rbp - 0x510], rsi
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v15594;

    // 0x14080c4f5: mov byte ptr [rbp - 0x1a], r8b
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x14080c4f9: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c4ff: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c50a: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v15711;

    // 0x14080c54f: mov dword ptr [rbp - 0x308], edi
    *(uint8_t*)0x7fff001feb2b = 0xe6;
    *(uint8_t*)0x7fff001feb2a = 0x31;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0xe6310000;

    // 0x14080c55b: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c563: mov qword ptr [rbp - 0x520], rax
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v15847;

    // 0x14080c593: mov qword ptr [rbp - 0x518], rsi
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v15911;

    // 0x14080c5c2: mov byte ptr [rbp - 0x1b], sil
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x14080c5c6: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c5cf: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c5d9: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v16040;

    // 0x14080c60b: mov qword ptr [rbp - 0x558], rcx
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v16093;

    // 0x14080c62d: mov dword ptr [rbp - 0x368], edx
    *(uint8_t*)0x7fff001feacb = 0xe6;
    *(uint8_t*)0x7fff001feaca = 0x31;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint32_t*)0x7fff001feac8 = 0xe6310000;

    // 0x14080c636: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c63f: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v16173;

    // 0x14080c6cd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c6d5: mov dword ptr [rbp - 0x33c], ecx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x1;
    *(uint32_t*)0x7fff001feaf4 = 0x1;

    // 0x14080c6eb: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16266;

    // 0x14080c714: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0xda;
    *(uint8_t*)0x7fff001fecd6 = 0xea;
    *(uint8_t*)0x7fff001fecd5 = 0x73;
    *(uint8_t*)0x7fff001fecd4 = 0x26;
    *(uint8_t*)0x7fff001fecd3 = 0x23;
    *(uint8_t*)0x7fff001fecd2 = 0x31;
    *(uint8_t*)0x7fff001fecd1 = 0xa4;
    *(uint64_t*)0x7fff001fecd0 = v16304;

    // 0x14080c727: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c72f: mov dword ptr [rbp - 0x338], ecx
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x1;
    *(uint32_t*)0x7fff001feaf8 = 0x1;

    // 0x14080c76e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c779: mov dword ptr [rbp - 0x334], ecx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x1;
    *(uint32_t*)0x7fff001feafc = 0x1;

    // 0x14080c7ab: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16584;

    // 0x14080c7ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16674;

    // 0x14080c7fd: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v16701;

    // 0x14080c814: mov qword ptr [rbp - 0x508], rdx
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v16730;

    // 0x14080c82e: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v16773;

    // 0x14080c838: mov dword ptr [rbp - 0x118], esi
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14080c851: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v16830;

    // 0x14080c873: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v16873;

    // 0x14080c891: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v16914;

    // 0x14080c916: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v17069;

    // 0x14080c927: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v17089;

    // 0x14080c936: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v17110;

    // 0x14080c948: mov qword ptr [rbp - 0x5c8], rcx
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v17132;

    // 0x14080c962: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c969: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v17178;

    // 0x14080c974: mov qword ptr [rbp - 0x5e0], rsi
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint64_t*)0x7fff001fe850 = v17191;

    // 0x14080c985: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v17008;

    // 0x14080c9b7: mov qword ptr [rbp - 0x2e0], r14
    *(uint8_t*)0x7fff001feb57 = 0x8b;
    *(uint8_t*)0x7fff001feb56 = 0xbc;
    *(uint8_t*)0x7fff001feb55 = 0xa6;
    *(uint8_t*)0x7fff001feb54 = 0x1b;
    *(uint8_t*)0x7fff001feb53 = 0xeb;
    *(uint8_t*)0x7fff001feb52 = 0x4c;
    *(uint8_t*)0x7fff001feb51 = 0x5d;
    *(uint64_t*)0x7fff001feb50 = v17150;

    // 0x14080c9ca: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c9d3: mov qword ptr [rbp - 0x5e8], rcx
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v17305;

    // 0x14080ca08: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17367;

    // 0x14080ca22: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ca2b: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v17415;

    // 0x14080ca39: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v17432;

    // 0x14080ca4a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17454;

    // 0x14080ca5d: mov dword ptr [rbp - 0x2fc], ecx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x14080ca6c: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v17506;

    // 0x14080ca83: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v17547;

    // 0x14080cac8: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v17630;

    // 0x14080caf3: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v17676;

    // 0x14080cb03: mov qword ptr [rbp - 0x610], rsi
    *(uint8_t*)0x7fff001fe827 = 0x0;
    *(uint8_t*)0x7fff001fe826 = 0x0;
    *(uint8_t*)0x7fff001fe825 = 0x0;
    *(uint8_t*)0x7fff001fe824 = 0x0;
    *(uint8_t*)0x7fff001fe823 = 0x0;
    *(uint8_t*)0x7fff001fe822 = 0x0;
    *(uint8_t*)0x7fff001fe821 = 0x0;
    *(uint64_t*)0x7fff001fe820 = v17703;

    // 0x14080cb11: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v17723;

    // 0x14080cb1f: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cb27: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v17773;

    // 0x14080cb5a: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v17843;

    // 0x14080cb89: mov dword ptr [rbp - 0x358], r10d
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x14080cb96: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14080cba2: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cbaa: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v17961;

    // 0x14080cbe4: mov qword ptr [rbp - 0x500], r10
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v18029;

    // 0x14080cc22: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cc28: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080cc33: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v18162;

    // 0x14080cc6f: mov qword ptr [rbp - 0x1e8], rbx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v18234;

    // 0x14080cc97: mov qword ptr [rbp - 0x648], r11
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v18281;

    // 0x14080ccab: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ccb4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18333;

    // 0x14080cd36: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cd3f: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v18495;

    // 0x14080cd50: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v18362;

    // 0x14080cd7f: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = 0x3d;
    *(uint8_t*)0x7fff001feb86 = 0x4f;
    *(uint8_t*)0x7fff001feb85 = 0x39;
    *(uint8_t*)0x7fff001feb84 = 0x8;
    *(uint8_t*)0x7fff001feb83 = 0xce;
    *(uint8_t*)0x7fff001feb82 = 0xd5;
    *(uint8_t*)0x7fff001feb81 = 0xfc;
    *(uint64_t*)0x7fff001feb80 = v18456;

    // 0x14080cd92: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cdd1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cddf: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v18688;

    // 0x14080cde9: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v18706;

    // 0x14080cdf9: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x14080ce0c: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ce12: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080ce1e: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x14080ce48: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v18878;

    // 0x14080ce55: mov qword ptr [rbp - 0x4f0], rcx
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v18895;

    // 0x14080ce68: mov dword ptr [rbp - 0x120], esi
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x14080ce7a: mov byte ptr [rbp - 0x1c], bl
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x14080ce7d: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ce82: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080ce8e: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v19002;

    // 0x14080ce98: mov dword ptr [rbp - 0x2f8], ecx
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x14080cea1: mov qword ptr [rbp - 0x618], rax
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x0;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x0;
    *(uint8_t*)0x7fff001fe819 = 0x0;
    *(uint64_t*)0x7fff001fe818 = v19029;

    // 0x14080cecf: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v19086;

    // 0x14080cf0d: mov byte ptr [rbp - 0x1e], bl
    *(uint8_t*)0x7fff001fee12 = 0x0;

    // 0x14080cf10: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cf16: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080cf23: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19232;

    // 0x14080cf54: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v19296;

    // 0x14080cf87: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cf8d: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080cf9a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19424;

    // 0x14080cfd6: mov qword ptr [rbp - 0x4f8], r11
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v19503;

    // 0x14080cfe4: mov qword ptr [rbp - 0x5f0], rsi
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint64_t*)0x7fff001fe840 = v19516;

    // 0x14080cfef: mov qword ptr [rbp - 0x290], r11
    *(uint64_t*)0x7fff001feba0 = v19536;

    // 0x14080d003: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d00c: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v19593;

    // 0x14080d017: mov qword ptr [rbp - 0x278], rax
    *(uint64_t*)0x7fff001febb8 = v19606;

    // 0x14080d04f: mov dword ptr [rbp - 0x280], esi
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x14080d059: mov qword ptr [rbp - 0x270], r11
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v19677;

    // 0x14080d079: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d082: mov qword ptr [rbp - 0x4d8], rax
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v19743;

    // 0x14080d08d: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v19756;

    // 0x14080d0b6: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v19809;

    // 0x14080d0e2: mov byte ptr [rbp - 0x21], bl
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x14080d0e5: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d0e9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d0f3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19924;

    // 0x14080d129: mov qword ptr [rbp - 0x380], r10
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v19994;

    // 0x14080d151: mov qword ptr [rbp - 0x5f8], rsi
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v20041;

    // 0x14080d163: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d16b: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v20091;

    // 0x14080d1f6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d1fc: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20259;

    // 0x14080d20d: mov qword ptr [rbp - 0x298], rbx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v20133;

    // 0x14080d236: mov qword ptr [rbp - 0x2a0], r11
    *(uint8_t*)0x7fff001feb97 = 0xfb;
    *(uint8_t*)0x7fff001feb96 = 0xb0;
    *(uint8_t*)0x7fff001feb95 = 0xd6;
    *(uint8_t*)0x7fff001feb94 = 0x70;
    *(uint8_t*)0x7fff001feb93 = 0xf0;
    *(uint8_t*)0x7fff001feb92 = 0x8c;
    *(uint8_t*)0x7fff001feb91 = 0x99;
    *(uint64_t*)0x7fff001feb90 = v20220;

    // 0x14080d24c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d252: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20369;

    // 0x14080d291: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d297: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v20457;

    // 0x14080d2c0: mov dword ptr [rbp - 0x140], esi
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x14080d2db: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d2e0: mov byte ptr [rbp - 0x288], al
    *(uint8_t*)0x7fff001feba8 = 0x0;

    // 0x14080d2fe: mov qword ptr [rbp - 0x3c0], r10
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v20610;

    // 0x14080d323: mov dword ptr [rbp - 0x2ec], esi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint32_t*)0x7fff001feb44 = 0x0;

    // 0x14080d338: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d340: mov dword ptr [rbp - 0x2e8], eax
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x14080d367: mov dword ptr [rbp - 0x2e4], ebx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x14080d37c: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v19161;

    // 0x14080d39a: mov byte ptr [rbp - 0x19], bl
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x14080d39d: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d3a3: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d3b0: mov dword ptr [rbp - 0x1b4], eax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x14080d3dd: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v20973;

    // 0x14080d40c: mov byte ptr [rbp - 0x1f], bl
    *(uint8_t*)0x7fff001fee11 = 0x0;

    // 0x14080d40f: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d413: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d41e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21094;

    // 0x14080d443: mov qword ptr [rbp - 0x398], r8
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v21153;

    // 0x14080d45a: mov dword ptr [rbp - 0x35c], r10d
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x14080d464: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d46d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21226;

    // 0x14080d494: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v21279;

    // 0x14080d4c1: mov byte ptr [rbp - 0x1d], bl
    *(uint8_t*)0x7fff001fee13 = 0x0;

    // 0x14080d4c4: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d4c9: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d4d5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21394;

    // 0x14080d50a: mov qword ptr [rbp - 0x4d0], rsi
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v21469;

    // 0x14080d514: mov dword ptr [rbp - 0x310], edx
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint8_t*)0x7fff001feb20 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x14080d51e: mov qword ptr [rbp - 0x4c8], rsi
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v21496;

    // 0x14080d53c: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d544: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v21560;

    // 0x14080d558: mov qword ptr [rbp - 0x4c0], rsi
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v21581;

    // 0x14080d580: mov qword ptr [rbp - 0x4e0], r9
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v21627;

    // 0x14080d5a3: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21672;

    // 0x14080d5aa: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d5bc: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v21713;

    // 0x14080d647: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d650: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v21885;

    // 0x14080d664: mov qword ptr [rbp - 0x260], r15
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v21799;

    // 0x14080d693: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x6;
    *(uint8_t*)0x7fff001febde = 0x3e;
    *(uint8_t*)0x7fff001febdd = 0x3d;
    *(uint8_t*)0x7fff001febdc = 0x2c;
    *(uint8_t*)0x7fff001febdb = 0xfd;
    *(uint8_t*)0x7fff001febda = 0x32;
    *(uint8_t*)0x7fff001febd9 = 0xf1;
    *(uint64_t*)0x7fff001febd8 = v21866;

    // 0x14080d6a6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d6af: mov qword ptr [rbp - 0x5b8], rcx
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v22001;

    // 0x14080d6ef: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d6fa: mov qword ptr [rbp - 0x5b0], rax
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint64_t*)0x7fff001fe880 = v22086;

    // 0x14080d70b: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v22108;

    // 0x14080d724: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22142;

    // 0x14080d72b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22160;

    // 0x14080d768: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v22241;

    // 0x14080d778: cmp qword ptr [rbp - 0x30], rax
    *(bytes<0>*)<sym> = 0xdd37a664830b9d08;

    // 0x14080d77f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22277;

    // 0x14080d7ea: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v22391;

    // 0x14080d812: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x55;
    *(uint8_t*)0x7fff001fecc6 = 0xc7;
    *(uint8_t*)0x7fff001fecc5 = 0xea;
    *(uint8_t*)0x7fff001fecc4 = 0x5;
    *(uint8_t*)0x7fff001fecc3 = 0xe9;
    *(uint8_t*)0x7fff001fecc2 = 0xc5;
    *(uint8_t*)0x7fff001fecc1 = 0x50;
    *(uint64_t*)0x7fff001fecc0 = v22438;

    // 0x14080d827: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x2;
    *(uint8_t*)0x7fff001fecca = 0xae;
    *(uint8_t*)0x7fff001fecc9 = 0x3f;
    *(uint64_t*)0x7fff001fecc8 = v22469;

    // 0x14080d842: mov qword ptr [rbp - 0x4b8], rbx
    *(uint8_t*)0x7fff001fe97f = 0xee;
    *(uint8_t*)0x7fff001fe97e = 0x82;
    *(uint8_t*)0x7fff001fe97d = 0x6;
    *(uint8_t*)0x7fff001fe97c = 0xa5;
    *(uint8_t*)0x7fff001fe97b = 0xe6;
    *(uint8_t*)0x7fff001fe97a = 0xc1;
    *(uint8_t*)0x7fff001fe979 = 0x5f;
    *(uint64_t*)0x7fff001fe978 = v22498;

    // 0x14080d857: mov qword ptr [rbp - 0x4b0], rbx
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x3;
    *(uint8_t*)0x7fff001fe981 = 0xba;
    *(uint64_t*)0x7fff001fe980 = v22529;

    // 0x14080d872: mov qword ptr [rbp - 0x4a8], rbx
    *(uint8_t*)0x7fff001fe98f = 0x6b;
    *(uint8_t*)0x7fff001fe98e = 0xba;
    *(uint8_t*)0x7fff001fe98d = 0x1a;
    *(uint8_t*)0x7fff001fe98c = 0x4c;
    *(uint8_t*)0x7fff001fe98b = 0x1;
    *(uint8_t*)0x7fff001fe98a = 0x91;
    *(uint8_t*)0x7fff001fe989 = 0x89;
    *(uint64_t*)0x7fff001fe988 = v22558;

    // 0x14080d887: mov qword ptr [rbp - 0x4a0], rbx
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x1;
    *(uint8_t*)0x7fff001fe992 = 0xae;
    *(uint8_t*)0x7fff001fe991 = 0xe8;
    *(uint64_t*)0x7fff001fe990 = v22589;

    // 0x14080d89f: mov qword ptr [rbp - 0x498], r11
    *(uint8_t*)0x7fff001fe99f = 0x71;
    *(uint8_t*)0x7fff001fe99e = 0x52;
    *(uint8_t*)0x7fff001fe99d = 0xc5;
    *(uint8_t*)0x7fff001fe99c = 0xf1;
    *(uint8_t*)0x7fff001fe99b = 0x3;
    *(uint8_t*)0x7fff001fe99a = 0x91;
    *(uint8_t*)0x7fff001fe999 = 0xaf;
    *(uint64_t*)0x7fff001fe998 = v22616;

    // 0x14080d8b4: mov qword ptr [rbp - 0x490], r11
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0xe2;
    *(uint8_t*)0x7fff001fe9a1 = 0xa5;
    *(uint64_t*)0x7fff001fe9a0 = v22647;

    // 0x14080d8d2: mov dword ptr [rbp - 0x2f4], ecx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x14080d9b1: mov qword ptr [rbp - 0x488], r15
    *(uint8_t*)0x7fff001fe9af = 0x14;
    *(uint8_t*)0x7fff001fe9ae = 0x8;
    *(uint8_t*)0x7fff001fe9ad = 0xc2;
    *(uint8_t*)0x7fff001fe9ac = 0xae;
    *(uint8_t*)0x7fff001fe9ab = 0xd4;
    *(uint8_t*)0x7fff001fe9aa = 0x4f;
    *(uint8_t*)0x7fff001fe9a9 = 0x70;
    *(uint64_t*)0x7fff001fe9a8 = v22933;

    // 0x14080d9c6: mov qword ptr [rbp - 0x480], r15
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0xa;
    *(uint8_t*)0x7fff001fe9b2 = 0x4;
    *(uint8_t*)0x7fff001fe9b1 = 0x61;
    *(uint64_t*)0x7fff001fe9b0 = v22964;

    // 0x14080d9e1: mov qword ptr [rbp - 0x478], r15
    *(uint8_t*)0x7fff001fe9bf = 0x45;
    *(uint8_t*)0x7fff001fe9be = 0xfb;
    *(uint8_t*)0x7fff001fe9bd = 0xc1;
    *(uint8_t*)0x7fff001fe9bc = 0xe3;
    *(uint8_t*)0x7fff001fe9bb = 0x44;
    *(uint8_t*)0x7fff001fe9ba = 0x9e;
    *(uint8_t*)0x7fff001fe9b9 = 0xf9;
    *(uint64_t*)0x7fff001fe9b8 = v22993;

    // 0x14080d9f6: mov qword ptr [rbp - 0x470], r15
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x4;
    *(uint8_t*)0x7fff001fe9c2 = 0x5f;
    *(uint8_t*)0x7fff001fe9c1 = 0xbc;
    *(uint64_t*)0x7fff001fe9c0 = v23024;

    // 0x14080da11: mov qword ptr [rbp - 0x468], r15
    *(uint8_t*)0x7fff001fe9cf = 0x16;
    *(uint8_t*)0x7fff001fe9ce = 0x9d;
    *(uint8_t*)0x7fff001fe9cd = 0x65;
    *(uint8_t*)0x7fff001fe9cc = 0xe2;
    *(uint8_t*)0x7fff001fe9cb = 0xad;
    *(uint8_t*)0x7fff001fe9ca = 0x84;
    *(uint8_t*)0x7fff001fe9c9 = 0x4;
    *(uint64_t*)0x7fff001fe9c8 = v23053;

    // 0x14080da26: mov qword ptr [rbp - 0x460], r15
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0xb;
    *(uint8_t*)0x7fff001fe9d2 = 0x4e;
    *(uint8_t*)0x7fff001fe9d1 = 0xb2;
    *(uint64_t*)0x7fff001fe9d0 = v23084;

    // 0x14080da4f: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x2;
    *(uint8_t*)0x7fff001fe9da = 0x98;
    *(uint8_t*)0x7fff001fe9d9 = 0x5;
    *(uint64_t*)0x7fff001fe9d8 = v23133;

    // 0x14080da69: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v23168;

    // 0x14080da7b: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v23183;

    // 0x14080da90: mov dword ptr [rbp - 0x2f0], r12d
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x14080daf4: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v23333;

    // 0x14080db09: mov qword ptr [rbp - 0x4e8], rcx
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v23360;

    // 0x14080db78: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xa0;
    *(uint8_t*)0x7fff001fed26 = 0x18;
    *(uint8_t*)0x7fff001fed25 = 0x10;
    *(uint8_t*)0x7fff001fed24 = 0x66;
    *(uint8_t*)0x7fff001fed23 = 0xfd;
    *(uint8_t*)0x7fff001fed22 = 0x12;
    *(uint8_t*)0x7fff001fed21 = 0xad;
    *(uint64_t*)0x7fff001fed20 = v23511;

    // 0x14080dba1: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xa9;
    *(uint8_t*)0x7fff001fece6 = 0x68;
    *(uint8_t*)0x7fff001fece5 = 0xec;
    *(uint8_t*)0x7fff001fece4 = 0x92;
    *(uint8_t*)0x7fff001fece3 = 0x49;
    *(uint8_t*)0x7fff001fece2 = 0x7b;
    *(uint8_t*)0x7fff001fece1 = 0xf5;
    *(uint64_t*)0x7fff001fece0 = v23560;

    // 0x14080dc0b: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fe78f = 0x0;
    *(uint8_t*)0x7fff001fe78e = 0x0;
    *(uint8_t*)0x7fff001fe78d = 0x0;
    *(uint8_t*)0x7fff001fe78c = 0x0;
    *(uint8_t*)0x7fff001fe78b = 0x0;
    *(uint8_t*)0x7fff001fe78a = 0x0;
    *(uint8_t*)0x7fff001fe789 = 0x0;
    *(uint8_t*)0x7fff001fe788 = 0x0;
    *(uint8_t*)0x7fff001fe787 = 0x0;
    *(uint8_t*)0x7fff001fe786 = 0x0;
    *(uint8_t*)0x7fff001fe785 = 0x0;
    *(uint8_t*)0x7fff001fe784 = 0x0;
    *(uint8_t*)0x7fff001fe783 = 0x0;
    *(uint8_t*)0x7fff001fe782 = 0x0;
    *(uint8_t*)0x7fff001fe781 = 0x0;
    *(uint128_t*)0x7fff001fe780 = 0x0;

    // 0x14080dc44: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x46;
    *(uint8_t*)0x7fff001fedfe = 0xc7;
    *(uint8_t*)0x7fff001fedfd = 0xf8;
    *(uint8_t*)0x7fff001fedfc = 0xaa;
    *(uint8_t*)0x7fff001fedfb = 0xca;
    *(uint8_t*)0x7fff001fedfa = 0xef;
    *(uint8_t*)0x7fff001fedf9 = 0xb1;
    *(uint64_t*)0x7fff001fedf8 = v23734;

    // 0x14080dc6e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v23782;

    // 0x14080dcf5: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x1c;
    *(uint8_t*)0x7fff001fecee = 0xcf;
    *(uint8_t*)0x7fff001feced = 0x76;
    *(uint8_t*)0x7fff001fecec = 0x89;
    *(uint8_t*)0x7fff001feceb = 0x18;
    *(uint8_t*)0x7fff001fecea = 0xb4;
    *(uint8_t*)0x7fff001fece9 = 0xd1;
    *(uint64_t*)0x7fff001fece8 = v23943;

    // 0x14080dd06: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x8;
    *(uint64_t*)0x7fff001fee28 = v23964;

    // 0x14080dd27: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x5d;
    *(uint8_t*)0x7fff001fee26 = 0x2d;
    *(uint8_t*)0x7fff001fee25 = 0xf2;
    *(uint8_t*)0x7fff001fee24 = 0x27;
    *(uint8_t*)0x7fff001fee23 = 0x54;
    *(uint8_t*)0x7fff001fee22 = 0x65;
    *(uint8_t*)0x7fff001fee21 = 0x6;
    *(uint64_t*)0x7fff001fee20 = v24002;

    // 0x14080df01: and qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = 0x0;
```
