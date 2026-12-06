# Devirtualized pseudocode — chain driver_14048f4c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048f4c5` |
| seed | `0x7f2cecc7c2fccd38` |
| insns_emulated | `3927` |
| expected_insns | `1069` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15d8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 978 |
| raw mem_writes | 6991 |
| stmts after lifting | 2461 |
| constant-only writes before fold | 1313 |
| constant-only writes after fold  | 1313 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.98 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15da
```

## CSE common sub-expressions

```
    t1 = (v3124 & v3091)
    t2 = (v3050 >> 0x1c)
    t3 = (v3169 & v3091)
    t4 = zext<?>(v3287)
    t5 = (v3327 >> 0x17)
    t6 = zext<?>(v3383)
    t7 = zext<?>(v3391)
    t8 = (v3399 >> 0x18)
    t9 = zext<?>(v3435)
   t10 = concat(0x0, (((~(v3453) & ~(v3457)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3485)
   t12 = zext<?>(v3496)
   t13 = zext<?>(v3527)
   t14 = (v3519 << 0x18)
   t15 = (v3392 | v3535)
   t16 = (v3549 >> 0x30)
   t17 = concat(0x0, (((~(v3567) & ~(v3571)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3575)
   t19 = concat(0x0, ((v3596 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3600)
   t21 = zext<?>(v3608)
   t22 = (v3660 >> 0x38)
   t23 = (v3763 >> 0x2f)
   t24 = zext<?>(v3859)
   t25 = zext<?>(v3876)
   t26 = (v3893 & v3542)
   t27 = (v3885 << 0x30)
   t28 = (v3895 | v3902)
   t29 = (v3909 - v3927)
   t30 = (v3937 + v3929)
   t31 = (v3985 - v3947)
   t32 = (v4001 + v3993)
   t33 = (v3947 + v3927)
   t34 = (v4019 + v4011)
   t35 = (v4987 ^ v4985)
   t36 = (v4991 * v4985)
   t37 = (v5002 >> 0x3c)
   t38 = (v5011 >> 0x20)
   t39 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
   t40 = (v5020 ^ v4998)
   t41 = (v5036 ^ v5034)
   t42 = (v5038 * v5034)
   t43 = (v5049 >> 0x3c)
   t44 = (v5058 >> 0x20)
   t45 = (v5060 >> (zext<64>(extract<7:0>(v5051)) & 0x3f))
   t46 = (v5027 * v4985)
   t47 = (v5067 ^ v5045)
   t48 = (v5078 * v5034)
   t49 = (v5074 ^ v5085)
   t50 = concat(0x0, ((v5166 == 1) ? 0x1 : 0x0))
   t51 = (v5179 ^ v5177)
   t52 = (v5181 * v5177)
   t53 = (v5192 >> 0x3c)
   t54 = (v5201 >> 0x20)
   t55 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
   t56 = (v5210 ^ v5188)
   t57 = (v5217 * v5177)
   t58 = (v5224 ^ v5085)
   t59 = concat(0xb25d5329564b13, ((v5243 == 1) ? 0x1 : 0x0))
   t60 = (v5253 ^ v5251)
   t61 = (v5266 * v5251)
   t62 = (v5277 >> 0x3c)
   t63 = (v5286 >> 0x20)
   t64 = (v5288 >> (zext<64>(extract<7:0>(v5279)) & 0x3f))
   t65 = (v5295 ^ v5273)
   t66 = (v5302 * v5251)
   t67 = concat(0x0, (((v5166 == 1) ? 0x1 : 0x0) & ((v5243 == 1) ? 0x1 : 0x0)))
   t68 = concat(0x0, ((((v5166 == 1) ? 0x1 : 0x0) & ((v5243 == 1) ? 0x1 : 0x0)) & 0x1))
   t69 = (v5309 ^ v5085)
   t70 = concat(0x0, ((v5349 == 1) ? 0x1 : 0x0))
   t71 = (v5362 ^ v5360)
   t72 = (v5364 * v5360)
   t73 = (v5375 >> 0x3c)
   t74 = (v5384 >> 0x20)
   t75 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
   t76 = (v5393 ^ v5371)
   t77 = (v5400 * v5360)
   t78 = (v5407 ^ v5085)
   t79 = (v5469 - v5461)
   t80 = (v5521 + v5471)
   t81 = zext<?>(v5594)
   t82 = zext<?>(v5597)
   t83 = (v5616 * v5598)
   t84 = (v5461 + v5618)
   t85 = (v5654 - v5646)
   t86 = concat(extract<63:8>(v5646), 0x0)
   t87 = (v5943 - v5664)
   t88 = (v5961 - v5683)
   t89 = (v5988 + v5980)
   t90 = (v6022 + v5664)
   t91 = (v6043 - v6035)
   t92 = (v6059 ^ v6057)
   t93 = (v6061 * v6057)
   t94 = (v6072 >> 0x3c)
   t95 = (v6081 >> 0x20)
   t96 = (v6083 >> (zext<64>(extract<7:0>(v6074)) & 0x3f))
   t97 = (v6090 ^ v6068)
   t98 = (v6106 ^ v6104)
   t99 = (v6108 * v6104)
  t100 = (v6119 >> 0x3c)
  t101 = (v6128 >> 0x20)
  t102 = (v6130 >> (zext<64>(extract<7:0>(v6121)) & 0x3f))
  t103 = (v6097 * v6057)
  t104 = (v6137 ^ v6115)
  t105 = (v6148 * v6104)
  t106 = (v6155 ^ v6144)
  t107 = (v6210 ^ v6208)
  t108 = (v6212 * v6208)
  t109 = (v6223 >> 0x3c)
  t110 = (v6232 >> 0x20)
  t111 = (v6234 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
  t112 = (v6241 ^ v6219)
  t113 = (v6360 * v6208)
  t114 = (v6367 ^ v6144)
  t115 = concat(extract<63:8>(v6347), ((v6386 == 1) ? 0x1 : 0x0))
  t116 = (v6409 ^ v6394)
  t117 = (v6411 * v6394)
  t118 = (v6422 >> 0x3c)
  t119 = (v6431 >> 0x20)
  t120 = (v6433 >> (zext<64>(extract<7:0>(v6424)) & 0x3f))
  t121 = (v6440 ^ v6418)
  t122 = (v6453 * v6394)
  t123 = (v6460 ^ v6144)
  t124 = concat(extract<63:8>(v6055), ((v6479 == 1) ? 0x1 : 0x0))
  t125 = (v6625 ^ v6623)
  t126 = (v6627 * v6623)
  t127 = (v6638 >> 0x3c)
  t128 = (v6647 >> 0x20)
  t129 = (v6649 >> (zext<64>(extract<7:0>(v6640)) & 0x3f))
  t130 = (v6656 ^ v6634)
  t131 = (v6663 * v6623)
  t132 = (v6670 ^ v6144)
  t133 = (v6674 - v5664)
  t134 = (v6681 - v5683)
  t135 = (v6713 + v6705)
  t136 = (v6725 + v5618)
  t137 = (v6733 + v6022)
  t138 = (v6757 + v6749)
  t139 = zext<?>(v6767)
  t140 = concat(extract<63:8>(v6768), (((v6386 == 1) ? 0x1 : 0x0) & ((v6202 == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v6768), ((((v6386 == 1) ? 0x1 : 0x0) & ((v6202 == 1) ? 0x1 : 0x0)) & ((v6479 == 1) ? 0x1 : 0x0)))
  t142 = zext<?>(v6785)
  t143 = (v6820 * v6248)
  t144 = (v6826 | v6828)
  t145 = (v6837 * v6248)
  t146 = (v6845 * v6843)
  t147 = (v6847 + v6822)
  t148 = (v6839 * v6818)
  t149 = (v6863 * v6248)
  t150 = (v6248 * v6843)
  t151 = (v6865 + v6873)
  t152 = (v6875 + v6859)
  t153 = (v6865 + v6902)
  t154 = (v6910 - v6885)
  t155 = (v6918 + v6859)
  t156 = (v6859 - v6885)
  t157 = (v6934 + v6869)
  t158 = (v6885 + v6851)
  t159 = (v7050 - v6893)
  t160 = (v7060 + v7052)
  t161 = (v7099 + v6902)
  t162 = (v7188 | v5598)
  t163 = (v7142 * v7197)
  t164 = (v7231 * v7197)
  t165 = (v7266 * v7197)
  t166 = zext<?>(v7404)
  t167 = concat(extract<63:8>(v7405), (((v5349 == 1) ? 0x1 : 0x0) & ((v5243 == 1) ? 0x1 : 0x0)))
  t168 = concat(extract<63:8>(v7405), ((((v5349 == 1) ? 0x1 : 0x0) & ((v5243 == 1) ? 0x1 : 0x0)) & 0x1))
  t169 = zext<?>(v7422)
  t170 = zext<?>(v7425)
  t171 = zext<?>(v7428)
  t172 = concat(extract<63:8>(v7423), ((v6479 == 1) ? 0x1 : 0x0))
  t173 = concat(extract<63:8>(v7423), (((v6479 == 1) ? 0x1 : 0x0) & ((v6202 == 1) ? 0x1 : 0x0)))
  t174 = concat(extract<63:8>(v7423), ((((v6479 == 1) ? 0x1 : 0x0) & ((v6202 == 1) ? 0x1 : 0x0)) & ((v6386 == 1) ? 0x1 : 0x0)))
  t175 = zext<?>(v7460)
  t176 = zext<?>(v7477)
  t177 = (v7544 * v7546)
  t178 = -(v7637)
  t179 = (v7684 * v7197)
  t180 = (v7719 * v7197)
  t181 = (v7752 + v5411)
  t182 = (v7770 - v7780)
  t183 = (v7792 + v7784)
  t184 = (v7802 * v7804)
  t185 = (v7838 * v7846)
  t186 = (v7832 - v7848)
  t187 = (v7871 + v7852)
  t188 = (v7885 | v7846)
  t189 = (v7794 * v7846)
  t190 = (v7900 | v7152)
  t191 = (v7914 * v7916)
  t192 = (v7907 * v7924)
  t193 = (v7936 - v7932)
  t194 = (v7981 - v7820)
  t195 = (v7997 * v7989)
  t196 = (v8004 + v7820)
  t197 = (v8035 * v8037)
  t198 = (v7894 + v8070)
  t199 = (v8158 - v7881)
  t200 = (v8168 + v8160)
  t201 = (v8192 + v8190)
  t202 = (v8206 + v7848)
  t203 = (v8214 + v7881)
  t204 = (v8246 + v8238)
  t205 = (v8248 + v6799)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<63:56>(v3050)
  t291 = extract<55:48>(v3050)
  t292 = extract<47:40>(v3050)
  t293 = extract<39:32>(v3050)
  t294 = extract<31:24>(v3050)
  t295 = extract<23:16>(v3050)
  t296 = extract<15:8>(v3050)
  t297 = extract<63:56>(v3176)
  t298 = extract<55:48>(v3176)
  t299 = extract<47:40>(v3176)
  t300 = extract<39:32>(v3176)
  t301 = extract<31:24>(v3176)
  t302 = extract<23:16>(v3176)
  t303 = extract<15:8>(v3176)
  t304 = extract<63:56>(v3126)
  t305 = extract<55:48>(v3126)
  t306 = extract<47:40>(v3126)
  t307 = extract<39:32>(v3126)
  t308 = extract<31:24>(v3126)
  t309 = extract<23:16>(v3126)
  t310 = extract<15:8>(v3126)
  t311 = extract<31:0>(v3268)
  t312 = (v3287 & 0xffffff)
  t313 = extract<63:56>(v3268)
  t314 = extract<55:48>(v3268)
  t315 = extract<47:40>(v3268)
  t316 = extract<39:32>(v3268)
  t317 = extract<31:24>(v3268)
  t318 = extract<23:16>(v3268)
  t319 = extract<15:8>(v3268)
  t320 = extract<31:0>(v3412)
  t321 = -(v3383)
  t322 = (v3435 + extract<31:0>(v3459))
  t323 = (v3485 & 0xffffff)
  t324 = extract<31:24>(v3496)
  t325 = extract<23:16>(v3496)
  t326 = extract<15:8>(v3496)
  t327 = (0xffffff & v3485)
  t328 = -(v3496)
  t329 = (extract<31:0>(v3412) + extract<31:0>(v3459))
  t330 = (v3575 & 0xffffff)
  t331 = (extract<31:0>(v3598) & extract<31:0>(v3459))
  t332 = (v3600 | extract<31:0>(v3573))
  t333 = extract<31:0>(v3551)
  t334 = (v3859 + v3608)
  t335 = extract<63:56>(v3909)
  t336 = extract<55:48>(v3909)
  t337 = extract<47:40>(v3909)
  t338 = extract<39:32>(v3909)
  t339 = extract<31:24>(v3909)
  t340 = extract<23:16>(v3909)
  t341 = extract<15:8>(v3909)
  t342 = extract<63:56>(v4033)
  t343 = extract<55:48>(v4033)
  t344 = extract<47:40>(v4033)
  t345 = extract<39:32>(v4033)
  t346 = extract<31:24>(v4033)
  t347 = extract<23:16>(v4033)
  t348 = extract<15:8>(v4033)
  t349 = (v5144 - v5151)
  t350 = ((v5166 == 1) ? 0x1 : 0x0)
  t351 = extract<31:0>(v5168)
  t352 = (v5228 - v5235)
  t353 = ((v5243 == 1) ? 0x1 : 0x0)
  t354 = extract<63:56>(v4989)
  t355 = extract<55:48>(v4989)
  t356 = extract<47:40>(v4989)
  t357 = extract<39:32>(v4989)
  t358 = extract<31:24>(v4989)
  t359 = extract<23:16>(v4989)
  t360 = extract<15:8>(v4989)
  t361 = (v5327 - v5334)
  t362 = ((v5349 == 1) ? 0x1 : 0x0)
  t363 = extract<31:0>(v5351)
  t364 = extract<63:56>(v5411)
  t365 = extract<55:48>(v5411)
  t366 = extract<47:40>(v5411)
  t367 = extract<39:32>(v5411)
  t368 = extract<31:24>(v5411)
  t369 = extract<23:16>(v5411)
  t370 = extract<15:8>(v5411)
  t371 = ((((v5166 == 1) ? 0x1 : 0x0) & ((v5243 == 1) ? 0x1 : 0x0)) & 0x1)
  t372 = zext<?>(v5593)
  t373 = (v5594 & extract<31:0>(v5351))
  t374 = extract<63:56>(v5598)
  t375 = extract<55:48>(v5598)
  t376 = extract<47:40>(v5598)
  t377 = extract<39:32>(v5598)
  t378 = extract<31:24>(v5597)
  t379 = extract<23:16>(v5597)
  t380 = extract<15:8>(v5597)
  t381 = extract<63:56>(v5618)
  t382 = extract<55:48>(v5618)
  t383 = extract<47:40>(v5618)
  t384 = extract<39:32>(v5618)
  t385 = extract<31:24>(v5618)
  t386 = extract<23:16>(v5618)
  t387 = extract<15:8>(v5618)
  t388 = extract<63:56>(v5664)
  t389 = extract<55:48>(v5664)
  t390 = extract<47:40>(v5664)
  t391 = extract<39:32>(v5664)
  t392 = extract<31:24>(v5664)
  t393 = extract<23:16>(v5664)
  t394 = extract<15:8>(v5664)
  t395 = extract<63:56>(v5683)
  t396 = extract<55:48>(v5683)
  t397 = extract<47:40>(v5683)
  t398 = extract<39:32>(v5683)
  t399 = extract<31:24>(v5683)
  t400 = extract<23:16>(v5683)
  t401 = extract<15:8>(v5683)
  t402 = extract<63:56>(v6022)
  t403 = extract<55:48>(v6022)
  t404 = extract<47:40>(v6022)
  t405 = extract<39:32>(v6022)
  t406 = extract<31:24>(v6022)
  t407 = extract<23:16>(v6022)
  t408 = extract<15:8>(v6022)
  t409 = (v6187 - v6194)
  t410 = extract<63:56>(v6250)
  t411 = extract<55:48>(v6250)
  t412 = extract<47:40>(v6250)
  t413 = extract<39:32>(v6250)
  t414 = extract<31:24>(v6250)
  t415 = extract<23:16>(v6250)
  t416 = extract<15:8>(v6250)
  t417 = extract<63:56>(v6265)
  t418 = extract<55:48>(v6265)
  t419 = extract<47:40>(v6265)
  t420 = extract<39:32>(v6265)
  t421 = extract<31:24>(v6265)
  t422 = extract<23:16>(v6265)
  t423 = extract<15:8>(v6265)
  t424 = extract<63:56>(v6304)
  t425 = extract<55:48>(v6304)
  t426 = extract<47:40>(v6304)
  t427 = extract<39:32>(v6304)
  t428 = extract<31:24>(v6304)
  t429 = extract<23:16>(v6304)
  t430 = extract<15:8>(v6304)
  t431 = extract<63:56>(v6317)
  t432 = extract<55:48>(v6317)
  t433 = extract<47:40>(v6317)
  t434 = extract<39:32>(v6317)
  t435 = extract<31:24>(v6317)
  t436 = extract<23:16>(v6317)
  t437 = extract<15:8>(v6317)
  t438 = extract<63:56>(v6330)
  t439 = extract<55:48>(v6330)
  t440 = extract<47:40>(v6330)
  t441 = extract<39:32>(v6330)
  t442 = extract<31:24>(v6330)
  t443 = extract<23:16>(v6330)
  t444 = extract<15:8>(v6330)
  t445 = extract<63:56>(v6347)
  t446 = extract<55:48>(v6347)
  t447 = extract<47:40>(v6347)
  t448 = extract<39:32>(v6347)
  t449 = extract<31:24>(v6347)
  t450 = extract<23:16>(v6347)
  t451 = extract<15:8>(v6347)
  t452 = (v6371 - v6378)
  t453 = ((v6386 == 1) ? 0x1 : 0x0)
  t454 = extract<63:56>(v6055)
  t455 = extract<55:48>(v6055)
  t456 = extract<47:40>(v6055)
  t457 = extract<39:32>(v6055)
  t458 = extract<31:24>(v6055)
  t459 = extract<23:16>(v6055)
  t460 = extract<15:8>(v6055)
  t461 = (v6464 - v6471)
  t462 = extract<31:0>(v6388)
  t463 = ((((v6386 == 1) ? 0x1 : 0x0) & ((v6202 == 1) ? 0x1 : 0x0)) & ((v6479 == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v6784)
  t465 = extract<63:56>(v6799)
  t466 = extract<55:48>(v6799)
  t467 = extract<47:40>(v6799)
  t468 = extract<39:32>(v6799)
  t469 = extract<31:24>(v6799)
  t470 = extract<23:16>(v6799)
  t471 = extract<15:8>(v6799)
  t472 = extract<63:56>(v7016)
  t473 = extract<55:48>(v7016)
  t474 = extract<47:40>(v7016)
  t475 = extract<39:32>(v7016)
  t476 = extract<31:24>(v7016)
  t477 = extract<23:16>(v7016)
  t478 = extract<15:8>(v7016)
  t479 = extract<63:56>(v7103)
  t480 = extract<55:48>(v7103)
  t481 = extract<47:40>(v7103)
  t482 = extract<39:32>(v7103)
  t483 = extract<31:24>(v7103)
  t484 = extract<23:16>(v7103)
  t485 = extract<15:8>(v7103)
  t486 = extract<63:56>(v7208)
  t487 = extract<55:48>(v7208)
  t488 = extract<47:40>(v7208)
  t489 = extract<39:32>(v7208)
  t490 = extract<31:24>(v7208)
  t491 = extract<23:16>(v7208)
  t492 = extract<15:8>(v7208)
  t493 = extract<63:56>(v7243)
  t494 = extract<55:48>(v7243)
  t495 = extract<47:40>(v7243)
  t496 = extract<39:32>(v7243)
  t497 = extract<31:24>(v7243)
  t498 = extract<23:16>(v7243)
  t499 = extract<15:8>(v7243)
  t500 = extract<63:56>(v7278)
  t501 = extract<55:48>(v7278)
  t502 = extract<47:40>(v7278)
  t503 = extract<39:32>(v7278)
  t504 = extract<31:24>(v7278)
  t505 = extract<23:16>(v7278)
  t506 = extract<15:8>(v7278)
  t507 = ((((v5349 == 1) ? 0x1 : 0x0) & ((v5243 == 1) ? 0x1 : 0x0)) & 0x1)
  t508 = zext<?>(v7421)
  t509 = (v7425 & v7422)
  t510 = ((((v6479 == 1) ? 0x1 : 0x0) & ((v6202 == 1) ? 0x1 : 0x0)) & ((v6386 == 1) ? 0x1 : 0x0))
  t511 = zext<?>(v7459)
  t512 = (0x1 | v7428)
  t513 = extract<63:56>(v7556)
  t514 = extract<55:48>(v7556)
  t515 = extract<47:40>(v7556)
  t516 = extract<39:32>(v7556)
  t517 = extract<31:24>(v7556)
  t518 = extract<23:16>(v7556)
  t519 = extract<15:8>(v7556)
  t520 = extract<63:56>(v7661)
  t521 = extract<55:48>(v7661)
  t522 = extract<47:40>(v7661)
  t523 = extract<39:32>(v7661)
  t524 = extract<31:24>(v7661)
  t525 = extract<23:16>(v7661)
  t526 = extract<15:8>(v7661)
  t527 = extract<63:56>(v7696)
  t528 = extract<55:48>(v7696)
  t529 = extract<47:40>(v7696)
  t530 = extract<39:32>(v7696)
  t531 = extract<31:24>(v7696)
  t532 = extract<23:16>(v7696)
  t533 = extract<15:8>(v7696)
  t534 = extract<63:56>(v7731)
  t535 = extract<55:48>(v7731)
  t536 = extract<47:40>(v7731)
  t537 = extract<39:32>(v7731)
  t538 = extract<31:24>(v7731)
  t539 = extract<23:16>(v7731)
  t540 = extract<15:8>(v7731)
  t541 = extract<63:56>(v7852)
  t542 = extract<55:48>(v7852)
  t543 = extract<47:40>(v7852)
  t544 = extract<39:32>(v7852)
  t545 = extract<31:24>(v7852)
  t546 = extract<23:16>(v7852)
  t547 = extract<15:8>(v7852)
  t548 = extract<63:56>(v7960)
  t549 = extract<55:48>(v7960)
  t550 = extract<47:40>(v7960)
  t551 = extract<39:32>(v7960)
  t552 = extract<31:24>(v7960)
  t553 = extract<23:16>(v7960)
  t554 = extract<15:8>(v7960)
  t555 = extract<63:56>(v8016)
  t556 = extract<55:48>(v8016)
  t557 = extract<47:40>(v8016)
  t558 = extract<39:32>(v8016)
  t559 = extract<31:24>(v8016)
  t560 = extract<23:16>(v8016)
  t561 = extract<15:8>(v8016)
  t562 = extract<63:56>(v8049)
  t563 = extract<55:48>(v8049)
  t564 = extract<47:40>(v8049)
  t565 = extract<39:32>(v8049)
  t566 = extract<31:24>(v8049)
  t567 = extract<23:16>(v8049)
  t568 = extract<15:8>(v8049)
  t569 = extract<63:56>(v8078)
  t570 = extract<55:48>(v8078)
  t571 = extract<47:40>(v8078)
  t572 = extract<39:32>(v8078)
  t573 = extract<31:24>(v8078)
  t574 = extract<23:16>(v8078)
  t575 = extract<15:8>(v8078)
  t576 = extract<7:0>(v8324)
  t577 = (0x2 * extract<7:0>(v8324))
  t578 = (0x3 * extract<7:0>(v8324))
  t579 = (0x4 * extract<7:0>(v8324))
  t580 = (0x5 * extract<7:0>(v8324))
  t581 = (0x6 * extract<7:0>(v8324))
  t582 = (0x7 * extract<7:0>(v8324))
  t583 = (0x8 * extract<7:0>(v8324))
  t584 = (0x9 * extract<7:0>(v8324))
  t585 = (0xa * extract<7:0>(v8324))
  t586 = (0xb * extract<7:0>(v8324))
  t587 = (0xc * extract<7:0>(v8324))
  t588 = (0xd * extract<7:0>(v8324))
  t589 = (0xe * extract<7:0>(v8324))
  t590 = (0xf * extract<7:0>(v8324))
  t591 = (0x10 * extract<7:0>(v8324))
  t592 = (0x11 * extract<7:0>(v8324))
  t593 = (0x12 * extract<7:0>(v8324))
  t594 = (0x13 * extract<7:0>(v8324))
  t595 = (0x14 * extract<7:0>(v8324))
  t596 = (0x15 * extract<7:0>(v8324))
  t597 = (0x16 * extract<7:0>(v8324))
  t598 = (0x17 * extract<7:0>(v8324))
  t599 = (0x18 * extract<7:0>(v8324))
  t600 = (0x19 * extract<7:0>(v8324))
  t601 = (0x1a * extract<7:0>(v8324))
  t602 = (0x1b * extract<7:0>(v8324))
  t603 = (0x1c * extract<7:0>(v8324))
  t604 = (0x1d * extract<7:0>(v8324))
  t605 = (0x1e * extract<7:0>(v8324))
  t606 = (0x1f * extract<7:0>(v8324))
  t607 = (0x20 * extract<7:0>(v8324))
  t608 = (0x21 * extract<7:0>(v8324))
  t609 = (0x22 * extract<7:0>(v8324))
  t610 = (0x23 * extract<7:0>(v8324))
  t611 = (0x24 * extract<7:0>(v8324))
  t612 = (0x25 * extract<7:0>(v8324))
  t613 = (0x26 * extract<7:0>(v8324))
  t614 = (0x27 * extract<7:0>(v8324))
  t615 = (0x28 * extract<7:0>(v8324))
  t616 = (0x29 * extract<7:0>(v8324))
  t617 = (0x2a * extract<7:0>(v8324))
  t618 = (0x2b * extract<7:0>(v8324))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424c63da: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416ff079: mov rbp, rsp
    rbp = v2770;

    // 0x1416ff083: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1416ff08b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1416ff093: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1416ff0e4: imul r9, rdi
    r9 = v2879;

    // 0x1416ff122: imul rax, rdi
    rax = v2948;

    // 0x1416ff175: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x1416ff187: add r9, rdx
    r9 = v3064;

    // 0x1416ff19a: mov r8, rsi
    r8 = v2794;

    // 0x1416ff1a7: mov r15, r11
    r15 = v3050;

    // 0x1416ff1aa: and r15, rax
    r15 = t1;

    // 0x1416ff1bf: shr r11, 0x1c
    r11 = t2;

    // 0x1416ff1c3: and r11, rax
    r11 = t3;

    // 0x1416ff1d1: mov rax, r15
    rax = v3126;

    // 0x1416ff1d8: mov rcx, rax
    rcx = v3207;

    // 0x1416ff1e3: mov rax, r15
    rax = v3224;

    // 0x1416ff1ee: mov rdx, r8
    rdx = v3237;

    // 0x1416ff1f5: add rdx, rcx
    rdx = v3211;

    // 0x1416ff1f8: mov rsi, rdx
    rsi = v3250;

    // 0x1416ff1fb: add rdx, rax
    rdx = v3230;

    // 0x1416ff1fe: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x1416ff20d: lea r12d, [rdx + r11]
    r12 = t4;

    // 0x1416ff211: mov edi, r12d
    rdi = t4;

    // 0x1416ff214: sub r12d, eax
    r12 = t4;

    // 0x1416ff22b: mov rax, r11
    rax = v3268;

    // 0x1416ff22e: shr rax, 0x17
    rax = t5;

    // 0x1416ff234: mov r14, rdx
    r14 = v3260;

    // 0x1416ff257: and edi, r13d
    rdi = t6;

    // 0x1416ff25a: and r12d, r13d
    r12 = t7;

    // 0x1416ff25d: mov rax, r11
    rax = v3268;

    // 0x1416ff267: shr rax, 0x18
    rax = t8;

    // 0x1416ff275: add r14d, eax
    r14 = t9;

    // 0x1416ff27c: seta cl
    rcx = t10;

    // 0x1416ff28b: add r14d, ecx
    r14 = t11;

    // 0x1416ff28e: mov ebx, r14d
    rbx = t11;

    // 0x1416ff291: and ebx, r13d
    rbx = t12;

    // 0x1416ff29a: sub r14d, edx
    r14 = t11;

    // 0x1416ff29d: sub r14d, esi
    r14 = t11;

    // 0x1416ff2a0: and r13d, r14d
    r13 = t13;

    // 0x1416ff2a3: shl r14, 0x18
    r14 = t14;

    // 0x1416ff2a7: or r12, r14
    r12 = t15;

    // 0x1416ff2aa: mov r14, r11
    r14 = v3268;

    // 0x1416ff2ad: shr r14, 0x30
    r14 = t16;

    // 0x1416ff2b6: seta dil
    rdi = t17;

    // 0x1416ff2ba: add eax, ecx
    rax = t18;

    // 0x1416ff2c4: sete r10b
    r10 = t19;

    // 0x1416ff2c8: and r10d, ecx
    r10 = t20;

    // 0x1416ff2cb: or r10d, edi
    r10 = t21;

    // 0x1416ff2ce: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3176;

    // 0x1416ff2da: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2794;

    // 0x1416ff2e1: mov rax, rcx
    rax = v3622;

    // 0x1416ff2ec: mov rbx, r9
    rbx = v3320;

    // 0x1416ff2fb: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3050;

    // 0x1416ff302: shr rdi, 0x38
    rdi = t22;

    // 0x1416ff30b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3302;

    // 0x1416ff334: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3268;

    // 0x1416ff33b: shr rcx, 0x2f
    rcx = t23;

    // 0x1416ff36b: add ebx, r14d
    rbx = t24;

    // 0x1416ff36e: add ebx, eax
    rbx = t24;

    // 0x1416ff370: add ebx, r10d
    rbx = t25;

    // 0x1416ff373: sub ebx, edi
    rbx = t25;

    // 0x1416ff37f: and rax, r12
    rax = t26;

    // 0x1416ff382: shl rbx, 0x30
    rbx = t27;

    // 0x1416ff386: or rax, rbx
    rax = t28;

    // 0x1416ff390: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3356;

    // 0x1416ff394: sub rax, rsi
    rax = t29;

    // 0x1416ff3a1: add rcx, rax
    rcx = t30;

    // 0x1416ff3a4: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v3939;

    // 0x1416ff3b6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2796;

    // 0x1416ff3c0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1416ff3c7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1416ff3dc: sub rax, rcx
    rax = t31;

    // 0x1416ff3e9: add rdx, rax
    rdx = t32;

    // 0x1416ff3ec: add rcx, rsi
    rcx = t33;

    // 0x1416ff3f9: add rax, rcx
    rax = t34;

    // 0x1416ff401: add rax, rdx
    rax = v4021;

    // 0x1416ff418: mov r9, qword ptr [rbp - 0x18]
    r9 = v2839;

    // 0x1416ff41c: mov rax, r9
    rax = v4061;

    // 0x1416ff42f: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2824;

    // 0x1416ff436: imul rcx, r14
    rcx = v4075;

    // 0x1416ff43a: mov r8, qword ptr [rbp - 0x20]
    r8 = v2792;

    // 0x1416ff455: mov rax, r9
    rax = v4061;

    // 0x1416ff468: imul rcx, r14
    rcx = v4139;

    // 0x1416ff486: mov rax, r9
    rax = v4061;

    // 0x1416ff499: imul rcx, r14
    rcx = v4199;

    // 0x1416ff4b4: mov rax, r9
    rax = v4061;

    // 0x1416ff4c7: imul rcx, r14
    rcx = v4259;

    // 0x1416ff4e2: mov rax, r9
    rax = v4061;

    // 0x1416ff4f5: imul rcx, r14
    rcx = v4319;

    // 0x1416ff510: mov rax, r9
    rax = v4061;

    // 0x1416ff523: imul rcx, r14
    rcx = v4379;

    // 0x1416ff53e: mov rax, r9
    rax = v4061;

    // 0x1416ff551: imul rcx, r14
    rcx = v4439;

    // 0x1416ff56c: mov rax, r9
    rax = v4061;

    // 0x1416ff57f: imul rcx, r14
    rcx = v4499;

    // 0x1416ff59d: mov rdx, r9
    rdx = v4061;

    // 0x1416ff5b3: imul rax, r14
    rax = v4559;

    // 0x1416ff5ce: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2794;

    // 0x1416ff5e3: mov rdi, rax
    rdi = v4609;

    // 0x1416ff5e6: mov r10, rax
    r10 = v4609;

    // 0x1416ff5e9: xor rdi, rdx
    rdi = v4613;

    // 0x1416ff5f0: mov rcx, rdi
    rcx = v4626;

    // 0x1416ff5f7: mov rsi, rdi
    rsi = v4626;

    // 0x1416ff60b: mov r9, rax
    r9 = v4609;

    // 0x1416ff60e: xor r9, r8
    r9 = v4655;

    // 0x1416ff615: mov rcx, r9
    rcx = v4666;

    // 0x1416ff61c: mov rax, r9
    rax = v4666;

    // 0x1416ff64e: mov rdi, r10
    rdi = v4617;

    // 0x1416ff651: xor rdi, rsi
    rdi = v4734;

    // 0x1416ff658: mov rcx, rdi
    rcx = v4745;

    // 0x1416ff65f: mov r8, rdi
    r8 = v4745;

    // 0x1416ff68a: mov r8, r10
    r8 = v4617;

    // 0x1416ff694: xor r8, rdi
    r8 = v4801;

    // 0x1416ff69b: mov rcx, r8
    rcx = v4823;

    // 0x1416ff6a2: mov r9, r8
    r9 = v4823;

    // 0x1416ff6d6: mov r8, r10
    r8 = v4617;

    // 0x1416ff6d9: xor r8, rsi
    r8 = v4895;

    // 0x1416ff6e0: mov rcx, r8
    rcx = v4906;

    // 0x1416ff6e7: mov r9, r8
    r9 = v4906;

    // 0x1416ff714: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1416ff726: mov rax, rcx
    rax = v4983;

    // 0x1416ff729: mov r10, rcx
    r10 = v4983;

    // 0x1416ff72c: xor rax, rdx
    rax = t35;

    // 0x1416ff72f: imul rax, rdx
    rax = t36;

    // 0x1416ff733: mov rcx, rax
    rcx = v4998;

    // 0x1416ff736: shr rcx, 0x3c
    rcx = t37;

    // 0x1416ff73a: mov rdi, rax
    rdi = v4998;

    // 0x1416ff73d: shr rdi, 0x20
    rdi = t38;

    // 0x1416ff741: shr rdi, cl
    rdi = t39;

    // 0x1416ff744: xor rdi, rax
    rdi = t40;

    // 0x1416ff751: mov r9, r10
    r9 = v4989;

    // 0x1416ff754: xor r9, r8
    r9 = t41;

    // 0x1416ff757: imul r9, r8
    r9 = t42;

    // 0x1416ff75b: mov rcx, r9
    rcx = v5045;

    // 0x1416ff75e: shr rcx, 0x3c
    rcx = t43;

    // 0x1416ff762: mov rax, r9
    rax = v5045;

    // 0x1416ff765: shr rax, 0x20
    rax = t44;

    // 0x1416ff769: shr rax, cl
    rax = t45;

    // 0x1416ff76c: imul rdi, rdx
    rdi = t46;

    // 0x1416ff770: xor rax, r9
    rax = t47;

    // 0x1416ff773: imul rax, r8
    rax = t48;

    // 0x1416ff787: sub r11, rsi
    r11 = v5098;

    // 0x1416ff798: imul r11, rcx
    r11 = v5108;

    // 0x1416ff7a3: xor rdi, rax
    rdi = t49;

    // 0x1416ff7b5: sete bl
    rbx = t50;

    // 0x1416ff7c8: mov r8, r10
    r8 = v4989;

    // 0x1416ff7cb: xor r8, rdi
    r8 = t51;

    // 0x1416ff7ce: imul r8, rdi
    r8 = t52;

    // 0x1416ff7d2: mov rcx, r8
    rcx = v5188;

    // 0x1416ff7d5: shr rcx, 0x3c
    rcx = t53;

    // 0x1416ff7d9: mov r9, r8
    r9 = v5188;

    // 0x1416ff7dc: shr r9, 0x20
    r9 = t54;

    // 0x1416ff7e0: shr r9, cl
    r9 = t55;

    // 0x1416ff7e3: xor r9, r8
    r9 = t56;

    // 0x1416ff7e6: imul r9, rdi
    r9 = t57;

    // 0x1416ff7ea: xor r9, rax
    r9 = t58;

    // 0x1416ff7fa: sete dl
    rdx = t59;

    // 0x1416ff80a: mov r8, r10
    r8 = v4989;

    // 0x1416ff814: xor r8, rdi
    r8 = t60;

    // 0x1416ff817: imul r8, rdi
    r8 = t61;

    // 0x1416ff81b: mov rcx, r8
    rcx = v5273;

    // 0x1416ff81e: shr rcx, 0x3c
    rcx = t62;

    // 0x1416ff822: mov r9, r8
    r9 = v5273;

    // 0x1416ff825: shr r9, 0x20
    r9 = t63;

    // 0x1416ff829: shr r9, cl
    r9 = t64;

    // 0x1416ff82c: xor r9, r8
    r9 = t65;

    // 0x1416ff82f: imul r9, rdi
    r9 = t66;

    // 0x1416ff833: and bl, dl
    rbx = t67;

    // 0x1416ff835: and bl, r14b
    rbx = t68;

    // 0x1416ff838: xor r9, rax
    r9 = t69;

    // 0x1416ff84a: sete dl
    rdx = t70;

    // 0x1416ff85d: mov r8, r10
    r8 = v4989;

    // 0x1416ff860: xor r8, rdi
    r8 = t71;

    // 0x1416ff863: imul r8, rdi
    r8 = t72;

    // 0x1416ff867: mov rcx, r8
    rcx = v5371;

    // 0x1416ff86a: shr rcx, 0x3c
    rcx = t73;

    // 0x1416ff86e: mov r9, r8
    r9 = v5371;

    // 0x1416ff871: shr r9, 0x20
    r9 = t74;

    // 0x1416ff875: shr r9, cl
    r9 = t75;

    // 0x1416ff878: xor r9, r8
    r9 = t76;

    // 0x1416ff87b: imul r9, rdi
    r9 = t77;

    // 0x1416ff87f: xor r9, rax
    r9 = t78;

    // 0x1416ff889: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1416ff894: add rax, rsi
    rax = v5429;

    // 0x1416ff89b: add rsi, r11
    rsi = v5129;

    // 0x1416ff89e: mov rdi, r9
    rdi = v5411;

    // 0x1416ff8a1: sub rdi, rsi
    rdi = t79;

    // 0x1416ff8ae: mov r10, r13
    r10 = v4607;

    // 0x1416ff8b1: mov r9, r13
    r9 = v4607;

    // 0x1416ff8b4: xor r9, r8
    r9 = v5479;

    // 0x1416ff8bb: mov rcx, r9
    rcx = v5492;

    // 0x1416ff8c2: mov rax, r9
    rax = v5492;

    // 0x1416ff8d6: add r11, rdi
    r11 = t80;

    // 0x1416ff8ea: mov r8, r13
    r8 = v4607;

    // 0x1416ff8ed: xor r8, rdi
    r8 = v5542;

    // 0x1416ff8f4: mov rcx, r8
    rcx = v5553;

    // 0x1416ff8fb: mov r9, r8
    r9 = v5553;

    // 0x1416ff90c: movzx ecx, bl
    rcx = t81;

    // 0x1416ff90f: and ecx, edx
    rcx = t82;

    // 0x1416ff915: mov rdx, r11
    rdx = v5523;

    // 0x1416ff918: imul rdx, rcx
    rdx = t83;

    // 0x1416ff923: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2908;

    // 0x1416ff92d: mov r14, r15
    r14 = v3953;

    // 0x1416ff933: add rsi, rdx
    rsi = t84;

    // 0x1416ff940: sub rdx, rsi
    rdx = t85;

    // 0x1416ff943: mov r15, rsi
    r15 = v5646;

    // 0x1416ff94d: imul rdx, rcx
    rdx = v5656;

    // 0x1416ff951: mov r13, rdx
    r13 = v5679;

    // 0x1416ff979: mov r8, r10
    r8 = v5481;

    // 0x1416ff97c: xor r8, rdi
    r8 = v5718;

    // 0x1416ff983: mov rcx, r8
    rcx = v5729;

    // 0x1416ff98a: mov r9, r8
    r9 = v5729;

    // 0x1416ff9ab: sete sil
    rsi = t86;

    // 0x1416ff9bd: mov r8, r10
    r8 = v5481;

    // 0x1416ff9c0: xor r8, rdi
    r8 = v5792;

    // 0x1416ff9c7: mov rcx, r8
    rcx = v5803;

    // 0x1416ff9ce: mov r9, r8
    r9 = v5803;

    // 0x1416ffa0c: mov r8, r10
    r8 = v5481;

    // 0x1416ffa0f: xor r8, rdi
    r8 = v5892;

    // 0x1416ffa16: mov rcx, r8
    rcx = v5903;

    // 0x1416ffa1d: mov r11, r8
    r11 = v5903;

    // 0x1416ffa38: sub r11, r15
    r11 = t87;

    // 0x1416ffa42: sub r11, r13
    r11 = t88;

    // 0x1416ffa4f: add r9, r11
    r9 = t89;

    // 0x1416ffa5f: lea rax, [r9 + r13]
    rax = v5683;

    // 0x1416ffa6a: add rax, r15
    rax = t90;

    // 0x1416ffa77: sub rdi, rax
    rdi = t91;

    // 0x1416ffa7a: mov rdx, r12
    rdx = v3962;

    // 0x1416ffa7d: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1416ffa8f: mov r11, rsi
    r11 = v6055;

    // 0x1416ffa92: xor r11, rax
    r11 = t92;

    // 0x1416ffa95: imul r11, rax
    r11 = t93;

    // 0x1416ffa99: mov rcx, r11
    rcx = v6068;

    // 0x1416ffa9c: shr rcx, 0x3c
    rcx = t94;

    // 0x1416ffaa0: mov r13, r11
    r13 = v6068;

    // 0x1416ffaa3: shr r13, 0x20
    r13 = t95;

    // 0x1416ffaa7: shr r13, cl
    r13 = t96;

    // 0x1416ffaaa: xor r13, r11
    r13 = t97;

    // 0x1416ffab7: mov rbx, rsi
    rbx = v6055;

    // 0x1416ffaba: xor rbx, r11
    rbx = t98;

    // 0x1416ffabd: imul rbx, r11
    rbx = t99;

    // 0x1416ffac1: mov rcx, rbx
    rcx = v6115;

    // 0x1416ffac4: shr rcx, 0x3c
    rcx = t100;

    // 0x1416ffac8: mov r15, rbx
    r15 = v6115;

    // 0x1416ffacb: shr r15, 0x20
    r15 = t101;

    // 0x1416ffacf: shr r15, cl
    r15 = t102;

    // 0x1416ffad2: imul r13, rax
    r13 = t103;

    // 0x1416ffad6: xor r15, rbx
    r15 = t104;

    // 0x1416ffad9: imul r15, r11
    r15 = t105;

    // 0x1416ffadd: mov rax, qword ptr [rbp - 0x58]
    rax = v2991;

    // 0x1416ffaf4: xor r15, r13
    r15 = t106;

    // 0x1416ffb12: mov r8, rsi
    r8 = v6055;

    // 0x1416ffb15: xor r8, r12
    r8 = t107;

    // 0x1416ffb18: imul r8, r12
    r8 = t108;

    // 0x1416ffb1c: mov rcx, r8
    rcx = v6219;

    // 0x1416ffb1f: shr rcx, 0x3c
    rcx = t109;

    // 0x1416ffb23: mov rax, r8
    rax = v6219;

    // 0x1416ffb26: shr rax, 0x20
    rax = t110;

    // 0x1416ffb2a: shr rax, cl
    rax = t111;

    // 0x1416ffb2d: mov r11, qword ptr [rdx + 8]
    r11 = v2048;

    // 0x1416ffb31: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x1416ffb40: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x1416ffb67: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x1416ffb75: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x1416ffb80: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1416ffb98: mov r14, qword ptr [rbp - 0x40]
    r14 = v3072;

    // 0x1416ffb9c: mov r10, qword ptr [rbp - 0x90]
    r10 = v4033;

    // 0x1416ffba7: xor rax, r8
    rax = t112;

    // 0x1416ffbaa: imul rax, r12
    rax = t113;

    // 0x1416ffbae: xor rax, r13
    rax = t114;

    // 0x1416ffbbe: sete r10b
    r10 = t115;

    // 0x1416ffbd0: mov rdx, rsi
    rdx = v6055;

    // 0x1416ffbda: mov r8, rsi
    r8 = v6055;

    // 0x1416ffbdd: xor r8, rax
    r8 = t116;

    // 0x1416ffbe0: imul r8, rax
    r8 = t117;

    // 0x1416ffbe4: mov rcx, r8
    rcx = v6418;

    // 0x1416ffbe7: shr rcx, 0x3c
    rcx = t118;

    // 0x1416ffbeb: mov r12, r8
    r12 = v6418;

    // 0x1416ffbee: shr r12, 0x20
    r12 = t119;

    // 0x1416ffbf2: shr r12, cl
    r12 = t120;

    // 0x1416ffbff: mov r14, qword ptr [rbp - 0x10]
    r14 = v4099;

    // 0x1416ffc09: xor r12, r8
    r12 = t121;

    // 0x1416ffc0c: imul r12, rax
    r12 = t122;

    // 0x1416ffc10: xor r12, r13
    r12 = t123;

    // 0x1416ffc2a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4159;

    // 0x1416ffc46: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4219;

    // 0x1416ffc5f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4279;

    // 0x1416ffc78: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4339;

    // 0x1416ffc91: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4399;

    // 0x1416ffcaa: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4459;

    // 0x1416ffcc0: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4519;

    // 0x1416ffcd9: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4579;

    // 0x1416ffce8: sete sil
    rsi = t124;

    // 0x1416ffcfa: mov r14, rdx
    r14 = v6396;

    // 0x1416ffcfd: xor r14, r8
    r14 = t125;

    // 0x1416ffd00: imul r14, r8
    r14 = t126;

    // 0x1416ffd04: mov rcx, r14
    rcx = v6634;

    // 0x1416ffd07: shr rcx, 0x3c
    rcx = t127;

    // 0x1416ffd0b: mov r12, r14
    r12 = v6634;

    // 0x1416ffd0e: shr r12, 0x20
    r12 = t128;

    // 0x1416ffd12: shr r12, cl
    r12 = t129;

    // 0x1416ffd15: xor r12, r14
    r12 = t130;

    // 0x1416ffd18: imul r12, r8
    r12 = t131;

    // 0x1416ffd1c: xor r12, r13
    r12 = t132;

    // 0x1416ffd1f: sub r12, qword ptr [rbp - 0xf0]
    r12 = t133;

    // 0x1416ffd26: sub r12, qword ptr [rbp - 0xf8]
    r12 = t134;

    // 0x1416ffd2d: sub r12, r9
    r12 = v6689;

    // 0x1416ffd30: sub r12, rdi
    r12 = v6697;

    // 0x1416ffd3d: add rcx, r12
    rcx = t135;

    // 0x1416ffd40: mov rax, qword ptr [rbp - 0x158]
    rax = v5129;

    // 0x1416ffd4b: add rax, qword ptr [rbp - 0x148]
    rax = t136;

    // 0x1416ffd52: add rax, qword ptr [rbp - 0x100]
    rax = t137;

    // 0x1416ffd59: add rax, rdi
    rax = v6741;

    // 0x1416ffd66: add r12, rax
    r12 = t138;

    // 0x1416ffd69: mov edx, r10d
    rdx = t139;

    // 0x1416ffd6c: and dl, byte ptr [rbp - 8]
    rdx = t140;

    // 0x1416ffd6f: and dl, sil
    rdx = t141;

    // 0x1416ffd72: movzx r15d, dl
    r15 = t142;

    // 0x1416ffd7e: add r12, rcx
    r12 = v6759;

    // 0x1416ffd93: imul rdx, r11
    rdx = t143;

    // 0x1416ffd97: mov r10, qword ptr [rbp - 0x20]
    r10 = v5598;

    // 0x1416ffd9b: mov r8, qword ptr [rbp - 0x18]
    r8 = v5116;

    // 0x1416ffd9f: or r10, r8
    r10 = t144;

    // 0x1416ffda2: mov r13, r10
    r13 = v6830;

    // 0x1416ffda5: imul r13, r11
    r13 = t145;

    // 0x1416ffdb3: mov rsi, r13
    rsi = v6839;

    // 0x1416ffdb6: imul rsi, rdi
    rsi = t146;

    // 0x1416ffdba: add rsi, rdx
    rsi = t147;

    // 0x1416ffdbd: imul r13, rcx
    r13 = t148;

    // 0x1416ffdc5: imul rdx, r11
    rdx = t149;

    // 0x1416ffdc9: imul r11, rdi
    r11 = t150;

    // 0x1416ffdcd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6317;

    // 0x1416ffdd1: lea rdi, [rdx + rcx]
    rdi = t151;

    // 0x1416ffdd5: add rdi, r13
    rdi = t152;

    // 0x1416ffdd8: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6877;

    // 0x1416ffde7: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2796;

    // 0x1416ffdfe: add rdx, rcx
    rdx = t153;

    // 0x1416ffe01: sub rdx, rdi
    rdx = t154;

    // 0x1416ffe04: add rdx, r13
    rdx = t155;

    // 0x1416ffe07: sub r13, rdi
    r13 = t156;

    // 0x1416ffe0a: add r13, r11
    r13 = t157;

    // 0x1416ffe0d: add rdi, rsi
    rdi = t158;

    // 0x1416ffe10: mov rsi, r13
    rsi = v6942;

    // 0x1416ffe13: mov r11, qword ptr [rbp - 0x28]
    r11 = v6000;

    // 0x1416ffe1b: sub rdx, rsi
    rdx = v6926;

    // 0x1416ffe1e: sub r13, rsi
    r13 = v6942;

    // 0x1416ffe21: add rdi, rsi
    rdi = v6950;

    // 0x1416ffe24: mov rax, qword ptr [rbp - 0x128]
    rax = v6170;

    // 0x1416ffe2f: sub r13, rdx
    r13 = v6974;

    // 0x1416ffe32: add rdi, rdx
    rdi = v6982;

    // 0x1416ffe39: add rdi, r13
    rdi = v7004;

    // 0x1416ffe3c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x1416ffe4a: mov r12, rdx
    r12 = v7024;

    // 0x1416ffe4d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6250;

    // 0x1416ffe54: sub rsi, r9
    rsi = t159;

    // 0x1416ffe61: add rdx, rsi
    rdx = t160;

    // 0x1416ffe67: mov r13, r14
    r13 = v6891;

    // 0x1416ffe78: or rsi, r15
    rsi = v7085;

    // 0x1416ffe7b: imul rsi, rdx
    rsi = v7062;

    // 0x1416ffe7f: add rsi, rcx
    rsi = t161;

    // 0x1416ffe87: or r15, rax
    r15 = v6990;

    // 0x1416ffe8e: mov rax, qword ptr [rbp - 0x108]
    rax = v6553;

    // 0x1416ffe95: sub rbx, rax
    rbx = v6263;

    // 0x1416ffe98: mov r14, qword ptr [rbp - 0x38]
    r14 = v5666;

    // 0x1416ffe9c: or r8, r14
    r8 = v6828;

    // 0x1416ffea3: or r15, r11
    r15 = v6960;

    // 0x1416ffeaa: mov rdi, r8
    rdi = v7152;

    // 0x1416ffead: or rdi, qword ptr [rbp - 0x20]
    rdi = t162;

    // 0x1416ffeb1: or rdi, r15
    rdi = v7190;

    // 0x1416ffeb4: imul rbx, rdi
    rbx = t163;

    // 0x1416ffeb8: add rbx, rax
    rbx = v7204;

    // 0x1416ffec0: mov rax, qword ptr [rbp - 0x130]
    rax = v6265;

    // 0x1416ffec7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6587;

    // 0x1416ffecb: sub rax, rcx
    rax = v7227;

    // 0x1416ffece: imul rax, rdi
    rax = t164;

    // 0x1416ffed2: add rax, rcx
    rax = v7239;

    // 0x1416ffeda: mov rax, qword ptr [rbp - 0x110]
    rax = v6055;

    // 0x1416ffee1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6536;

    // 0x1416ffee8: sub rax, rcx
    rax = v7262;

    // 0x1416ffeeb: imul rax, rdi
    rax = t165;

    // 0x1416ffeef: add rax, rcx
    rax = v7274;

    // 0x1416ffefc: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6291;

    // 0x1416fff03: sub rsi, r11
    rsi = v7290;

    // 0x1416fff0b: mov r15, qword ptr [rbp - 0x140]
    r15 = v6278;

    // 0x1416fff12: sbb r15, r9
    r15 = v7302;

    // 0x1416fff26: mov r8, r13
    r8 = v7072;

    // 0x1416fff2f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2908;

    // 0x1416fff3a: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2824;

    // 0x1416fff48: mov r8, qword ptr [rbp - 0x58]
    r8 = v2991;

    // 0x1416fff5e: mov eax, dword ptr [rbp - 0xcc]
    rax = t166;

    // 0x1416fff64: and al, byte ptr [rbp - 3]
    rax = t167;

    // 0x1416fff67: and al, bl
    rax = t168;

    // 0x1416fff69: movzx ecx, al
    rcx = t169;

    // 0x1416fff6c: mov eax, dword ptr [rbp - 0xd0]
    rax = t170;

    // 0x1416fff72: and eax, ecx
    rax = t171;

    // 0x1416fff74: or eax, r13d
    rax = t171;

    // 0x1416fff77: mov cl, byte ptr [rbp - 0x68]
    rcx = t172;

    // 0x1416fff7a: and cl, byte ptr [rbp - 8]
    rcx = t173;

    // 0x1416fff7d: and cl, byte ptr [rbp - 1]
    rcx = t174;

    // 0x1416fff80: movzx ecx, cl
    rcx = t175;

    // 0x1416fff88: or ecx, eax
    rcx = t176;

    // 0x1416fff8a: mov rax, rcx
    rax = v7478;

    // 0x1416fff90: mov r8, r15
    r8 = v7304;

    // 0x1416fff97: add r8, rdx
    r8 = v7488;

    // 0x1416fff9a: add rax, r11
    rax = v7288;

    // 0x1416fffba: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6304;

    // 0x1416fffc1: imul rax, rcx
    rax = t177;

    // 0x1416fffca: add rax, rcx
    rax = v7546;

    // 0x1416fffd5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2794;

    // 0x1416fffea: mov rax, r10
    rax = v7577;

    // 0x1416ffff1: add rax, qword ptr [rbp - 0x198]
    rax = v4617;

    // 0x14170000e: add rdx, r10
    rdx = v7599;

    // 0x141700011: add rdx, qword ptr [rbp - 0x98]
    rdx = v3909;

    // 0x14170001c: add r8, r10
    r8 = v7599;

    // 0x14170001f: imul rdx, r14
    rdx = v7617;

    // 0x141700023: add rax, rdx
    rax = v7637;

    // 0x141700026: sub r8, rdx
    r8 = t178;

    // 0x14170002e: add r8, rax
    r8 = v7641;

    // 0x141700039: mov rax, qword ptr [rbp - 0xe8]
    rax = v3050;

    // 0x141700040: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6570;

    // 0x141700044: sub rax, rcx
    rax = v7680;

    // 0x141700047: imul rax, rdi
    rax = t179;

    // 0x14170004b: add rax, rcx
    rax = v7692;

    // 0x141700056: mov rax, qword ptr [rbp - 0xe0]
    rax = v3268;

    // 0x14170005d: mov rcx, qword ptr [rbp - 0x160]
    rcx = v6502;

    // 0x141700064: sub rax, rcx
    rax = v7715;

    // 0x141700067: imul rax, rdi
    rax = t180;

    // 0x14170006b: add rax, rcx
    rax = v7727;

    // 0x141700076: mov rax, qword ptr [rbp - 0x180]
    rax = v5429;

    // 0x14170007d: sub rax, qword ptr [rbp - 0x40]
    rax = v7750;

    // 0x14170008e: add rax, qword ptr [rbp - 0x188]
    rax = t181;

    // 0x141700095: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5116;

    // 0x141700099: imul r15, rcx
    r15 = v7762;

    // 0x14170009d: sub rax, r15
    rax = t182;

    // 0x1417000aa: add rdx, rax
    rdx = t183;

    // 0x1417000b7: mov r13, qword ptr [rbp - 0x190]
    r13 = v4989;

    // 0x1417000be: imul r9, r13
    r9 = t184;

    // 0x1417000c2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6519;

    // 0x1417000c9: sub r9, rsi
    r9 = v7806;

    // 0x1417000cc: imul r9, rcx
    r9 = v7812;

    // 0x1417000da: imul rax, rcx
    rax = v7824;

    // 0x1417000e8: imul rcx, rdi
    rcx = v7830;

    // 0x1417000f9: mov r11, qword ptr [rbp - 0x20]
    r11 = v5598;

    // 0x1417000fd: imul rdi, r11
    rdi = t185;

    // 0x141700101: sub rcx, rdi
    rcx = t186;

    // 0x141700112: add r8, rcx
    r8 = t187;

    // 0x141700115: imul r8, r14
    r8 = v7873;

    // 0x141700119: mov r10, r14
    r10 = v7150;

    // 0x14170011c: or r10, r11
    r10 = t188;

    // 0x14170011f: imul rdx, r11
    rdx = t189;

    // 0x141700123: mov r12, qword ptr [rbp - 0x28]
    r12 = v6000;

    // 0x141700127: or r11, r12
    r11 = v7846;

    // 0x14170012a: or r11, qword ptr [rbp - 0x70]
    r11 = t190;

    // 0x141700138: mov r14, qword ptr [rbp - 0x48]
    r14 = v6317;

    // 0x14170013c: imul rbx, r14
    rbx = t191;

    // 0x141700140: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6485;

    // 0x141700147: sub r14, rcx
    r14 = v7916;

    // 0x14170014a: imul r11, r14
    r11 = t192;

    // 0x14170014e: sub rbx, rcx
    rbx = v7918;

    // 0x141700151: lea r14, [r11 + rcx]
    r14 = v7932;

    // 0x141700155: sub rbx, r11
    rbx = t193;

    // 0x141700158: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7122;

    // 0x141700160: add rbx, r14
    rbx = v7944;

    // 0x141700163: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2673;

    // 0x141700171: sub r13, rsi
    r13 = v7804;

    // 0x141700174: sub r13, r9
    r13 = t194;

    // 0x141700177: or r10, qword ptr [rbp - 0x30]
    r10 = v7887;

    // 0x14170017b: imul r10, r13
    r10 = t195;

    // 0x14170017f: add r10, r9
    r10 = t196;

    // 0x141700182: add r10, rsi
    r10 = v8008;

    // 0x141700196: mov r9, qword ptr [rbp - 0x168]
    r9 = v6330;

    // 0x14170019d: imul rsi, r9
    rsi = t197;

    // 0x1417001a5: mov r11, rcx
    r11 = v7954;

    // 0x1417001a8: add rsi, r9
    rsi = v8037;

    // 0x1417001b2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6604;

    // 0x1417001b6: add rsi, r15
    rsi = v7780;

    // 0x1417001b9: add rdx, rsi
    rdx = t198;

    // 0x1417001f2: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3964;

    // 0x141700207: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7852;

    // 0x14170020b: sub rdx, r8
    rdx = t199;

    // 0x141700218: add rcx, rdx
    rcx = t200;

    // 0x14170021f: sub rdx, rcx
    rdx = v8160;

    // 0x141700222: mov r9, rdx
    r9 = v8182;

    // 0x14170022f: add rdx, r9
    rdx = t201;

    // 0x141700239: add rax, rdi
    rax = t202;

    // 0x14170023c: add rax, r8
    rax = t203;

    // 0x14170023f: add rax, rcx
    rax = v8222;

    // 0x141700242: add rax, rdx
    rax = v8230;

    // 0x14170024f: add rcx, rax
    rcx = t204;

    // 0x141700252: add rcx, qword ptr [rbp - 0x80]
    rcx = t205;

    // 0x141700256: mov r12, r14
    r12 = v7968;

    // 0x141700260: pop rbp
    rbp = v2057;

    // 0x140481101: mov rsp, r12
    rsp = v8264;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7016;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7103;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7208;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7243;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7278;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7556;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7661;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7696;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7731;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7960;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8016;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140481111: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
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
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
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
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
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

    // 0x14048f4dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424c63eb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424c63fc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416ff078: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416ff0b4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2933f474fb0e0350;

    // 0x1416ff0bb: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2824;

    // 0x1416ff0cc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2839;

    // 0x1416ff0d0: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x1416ff0f4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1a22d8f5cdb4aaa8;

    // 0x1416ff0fb: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2908;

    // 0x1416ff130: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe5171d51f6062b75;

    // 0x1416ff143: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe5171d51f6062b76;

    // 0x1416ff14a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2991;

    // 0x1416ff15b: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x92;
    *(uint8_t*)0x7fff001fed86 = 0x12;
    *(uint8_t*)0x7fff001fed85 = 0xab;
    *(uint8_t*)0x7fff001fed84 = 0xd5;
    *(uint8_t*)0x7fff001fed83 = 0xfd;
    *(uint8_t*)0x7fff001fed82 = 0xb;
    *(uint8_t*)0x7fff001fed81 = 0xdc;
    *(uint64_t*)0x7fff001fed80 = v2796;

    // 0x1416ff18a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3072;

    // 0x1416ff193: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x1416ff1a0: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t290;
    *(uint8_t*)0x7fff001fed4e = t291;
    *(uint8_t*)0x7fff001fed4d = t292;
    *(uint8_t*)0x7fff001fed4c = t293;
    *(uint8_t*)0x7fff001fed4b = t294;
    *(uint8_t*)0x7fff001fed4a = t295;
    *(uint8_t*)0x7fff001fed49 = t296;
    *(uint64_t*)0x7fff001fed48 = v3050;

    // 0x1416ff1ad: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1416ff1bb: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3151;

    // 0x1416ff1c6: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t297;
    *(uint8_t*)0x7fff001fed96 = t298;
    *(uint8_t*)0x7fff001fed95 = t299;
    *(uint8_t*)0x7fff001fed94 = t300;
    *(uint8_t*)0x7fff001fed93 = t301;
    *(uint8_t*)0x7fff001fed92 = t302;
    *(uint8_t*)0x7fff001fed91 = t303;
    *(uint64_t*)0x7fff001fed90 = v3176;

    // 0x1416ff1cd: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t304;
    *(uint8_t*)0x7fff001fedfe = t305;
    *(uint8_t*)0x7fff001fedfd = t306;
    *(uint8_t*)0x7fff001fedfc = t307;
    *(uint8_t*)0x7fff001fedfb = t308;
    *(uint8_t*)0x7fff001fedfa = t309;
    *(uint8_t*)0x7fff001fedf9 = t310;
    *(uint64_t*)0x7fff001fedf8 = v3126;

    // 0x1416ff1db: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3207;

    // 0x1416ff20d: lea r12d, [rdx + r11]
    *(bytes<0>*)<sym> = t311;

    // 0x1416ff224: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3302;

    // 0x1416ff24a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3356;

    // 0x1416ff257: and edi, r13d
    *(bytes<0>*)<sym> = t312;

    // 0x1416ff25a: and r12d, r13d
    *(bytes<0>*)<sym> = t312;

    // 0x1416ff260: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t313;
    *(uint8_t*)0x7fff001fed56 = t314;
    *(uint8_t*)0x7fff001fed55 = t315;
    *(uint8_t*)0x7fff001fed54 = t316;
    *(uint8_t*)0x7fff001fed53 = t317;
    *(uint8_t*)0x7fff001fed52 = t318;
    *(uint8_t*)0x7fff001fed51 = t319;
    *(uint64_t*)0x7fff001fed50 = v3268;

    // 0x1416ff275: add r14d, eax
    *(bytes<0>*)<sym> = t320;

    // 0x1416ff27a: cmp esi, edi
    *(bytes<0>*)<sym> = t321;

    // 0x1416ff281: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ff288: mov dword ptr [rbp - 8], esi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1416ff28b: add r14d, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x1416ff291: and ebx, r13d
    *(bytes<0>*)<sym> = t323;

    // 0x1416ff294: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = t324;
    *(uint8_t*)0x7fff001fed9a = t325;
    *(uint8_t*)0x7fff001fed99 = t326;
    *(uint32_t*)0x7fff001fed98 = v3496;

    // 0x1416ff2a0: and r13d, r14d
    *(bytes<0>*)<sym> = t327;

    // 0x1416ff2b3: cmp r10d, ebx
    *(bytes<0>*)<sym> = t328;

    // 0x1416ff2ba: add eax, ecx
    *(bytes<0>*)<sym> = t329;

    // 0x1416ff2bf: test eax, 0xffffff
    *(bytes<0>*)<sym> = t330;

    // 0x1416ff2c8: and r10d, ecx
    *(bytes<0>*)<sym> = t331;

    // 0x1416ff2cb: or r10d, edi
    *(bytes<0>*)<sym> = t332;

    // 0x1416ff30f: cmp qword ptr [rbp - 0x48], rsi
    *(bytes<0>*)<sym> = v3207;

    // 0x1416ff322: cmp r9, rsi
    *(bytes<0>*)<sym> = v3320;

    // 0x1416ff347: cmp r13d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ff35a: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ff36b: add ebx, r14d
    *(bytes<0>*)<sym> = t333;

    // 0x1416ff370: add ebx, r10d
    *(bytes<0>*)<sym> = t334;

    // 0x1416ff389: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t335;
    *(uint8_t*)0x7fff001fed9e = t336;
    *(uint8_t*)0x7fff001fed9d = t337;
    *(uint8_t*)0x7fff001fed9c = t338;
    *(uint8_t*)0x7fff001fed9b = t339;
    *(uint8_t*)0x7fff001fed9a = t340;
    *(uint8_t*)0x7fff001fed99 = t341;
    *(uint64_t*)0x7fff001fed98 = v3909;

    // 0x1416ff3cf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3964;

    // 0x1416ff404: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t342;
    *(uint8_t*)0x7fff001feda6 = t343;
    *(uint8_t*)0x7fff001feda5 = t344;
    *(uint8_t*)0x7fff001feda4 = t345;
    *(uint8_t*)0x7fff001feda3 = t346;
    *(uint8_t*)0x7fff001feda2 = t347;
    *(uint8_t*)0x7fff001feda1 = t348;
    *(uint64_t*)0x7fff001feda0 = v4033;

    // 0x1416ff444: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4099;

    // 0x1416ff472: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4159;

    // 0x1416ff4a3: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4219;

    // 0x1416ff4d1: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4279;

    // 0x1416ff4ff: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4339;

    // 0x1416ff52d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xd9;
    *(uint8_t*)0x7fff001fedce = 0x47;
    *(uint8_t*)0x7fff001fedcd = 0x6;
    *(uint8_t*)0x7fff001fedcc = 0xbc;
    *(uint8_t*)0x7fff001fedcb = 0x23;
    *(uint8_t*)0x7fff001fedca = 0x34;
    *(uint8_t*)0x7fff001fedc9 = 0x8e;
    *(uint64_t*)0x7fff001fedc8 = v4399;

    // 0x1416ff55b: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4459;

    // 0x1416ff589: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x34;
    *(uint8_t*)0x7fff001fecbe = 0xa8;
    *(uint8_t*)0x7fff001fecbd = 0x43;
    *(uint8_t*)0x7fff001fecbc = 0xab;
    *(uint8_t*)0x7fff001fecbb = 0xe5;
    *(uint8_t*)0x7fff001fecba = 0xf7;
    *(uint8_t*)0x7fff001fecb9 = 0xe3;
    *(uint64_t*)0x7fff001fecb8 = v4519;

    // 0x1416ff5ba: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x39;
    *(uint8_t*)0x7fff001fecc6 = 0xd2;
    *(uint8_t*)0x7fff001fecc5 = 0x1c;
    *(uint8_t*)0x7fff001fecc4 = 0xa1;
    *(uint8_t*)0x7fff001fecc3 = 0x72;
    *(uint8_t*)0x7fff001fecc2 = 0x83;
    *(uint8_t*)0x7fff001fecc1 = 0x38;
    *(uint64_t*)0x7fff001fecc0 = v4579;

    // 0x1416ff68d: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4617;

    // 0x1416ff707: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfe309a0b5d66c9f4;

    // 0x1416ff794: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5116;

    // 0x1416ff79c: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0xeb;
    *(uint8_t*)0x7fff001fecde = 0x18;
    *(uint8_t*)0x7fff001fecdd = 0x26;
    *(uint8_t*)0x7fff001fecdc = 0xe;
    *(uint8_t*)0x7fff001fecdb = 0x75;
    *(uint8_t*)0x7fff001fecda = 0xe9;
    *(uint8_t*)0x7fff001fecd9 = 0xf7;
    *(uint64_t*)0x7fff001fecd8 = v5129;

    // 0x1416ff7b2: cmp rdi, rcx
    *(bytes<0>*)<sym> = t349;

    // 0x1416ff7b8: mov dword ptr [rbp - 0xd0], ebx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = t350;
    *(uint32_t*)0x7fff001fed60 = t351;

    // 0x1416ff7f7: cmp r9, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x1416ff7fd: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = t353;
    *(uint8_t*)0x7fff001fee2d = t353;

    // 0x1416ff80d: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t354;
    *(uint8_t*)0x7fff001feca6 = t355;
    *(uint8_t*)0x7fff001feca5 = t356;
    *(uint8_t*)0x7fff001feca4 = t357;
    *(uint8_t*)0x7fff001feca3 = t358;
    *(uint8_t*)0x7fff001feca2 = t359;
    *(uint8_t*)0x7fff001feca1 = t360;
    *(uint64_t*)0x7fff001feca0 = v4989;

    // 0x1416ff847: cmp r9, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x1416ff84d: mov dword ptr [rbp - 0xcc], edx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t362;
    *(uint32_t*)0x7fff001fed64 = t363;

    // 0x1416ff882: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t364;
    *(uint8_t*)0x7fff001fecae = t365;
    *(uint8_t*)0x7fff001fecad = t366;
    *(uint8_t*)0x7fff001fecac = t367;
    *(uint8_t*)0x7fff001fecab = t368;
    *(uint8_t*)0x7fff001fecaa = t369;
    *(uint8_t*)0x7fff001feca9 = t370;
    *(uint64_t*)0x7fff001feca8 = v5411;

    // 0x1416ff88d: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x85;
    *(uint8_t*)0x7fff001fecb6 = 0xe3;
    *(uint8_t*)0x7fff001fecb5 = 0xa7;
    *(uint8_t*)0x7fff001fecb4 = 0x59;
    *(uint8_t*)0x7fff001fecb3 = 0xbc;
    *(uint8_t*)0x7fff001fecb2 = 0x7a;
    *(uint8_t*)0x7fff001fecb1 = 0xe9;
    *(uint64_t*)0x7fff001fecb0 = v5429;

    // 0x1416ff897: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x85;
    *(uint8_t*)0x7fff001fede6 = 0xe3;
    *(uint8_t*)0x7fff001fede5 = 0xa7;
    *(uint8_t*)0x7fff001fede4 = 0x59;
    *(uint8_t*)0x7fff001fede3 = 0xbc;
    *(uint8_t*)0x7fff001fede2 = 0x7a;
    *(uint8_t*)0x7fff001fede1 = 0xe9;
    *(uint64_t*)0x7fff001fede0 = v5442;

    // 0x1416ff90c: movzx ecx, bl
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x1416ff90f: and ecx, edx
    *(bytes<0>*)<sym> = t373;

    // 0x1416ff911: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t374;
    *(uint8_t*)0x7fff001fee16 = t375;
    *(uint8_t*)0x7fff001fee15 = t376;
    *(uint8_t*)0x7fff001fee14 = t377;
    *(uint8_t*)0x7fff001fee13 = t378;
    *(uint8_t*)0x7fff001fee12 = t379;
    *(uint8_t*)0x7fff001fee11 = t380;
    *(uint64_t*)0x7fff001fee10 = v5598;

    // 0x1416ff91c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t381;
    *(uint8_t*)0x7fff001fecee = t382;
    *(uint8_t*)0x7fff001feced = t383;
    *(uint8_t*)0x7fff001fecec = t384;
    *(uint8_t*)0x7fff001feceb = t385;
    *(uint8_t*)0x7fff001fecea = t386;
    *(uint8_t*)0x7fff001fece9 = t387;
    *(uint64_t*)0x7fff001fece8 = v5618;

    // 0x1416ff949: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5666;

    // 0x1416ff963: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xedd6c4345dc1f1cb;

    // 0x1416ff969: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1416ff9a8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6857116d0a922a8d;

    // 0x1416ff9af: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1416ff9f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc288e9d28208f2c7;

    // 0x1416ff9fc: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1416ffa31: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t388;
    *(uint8_t*)0x7fff001fed46 = t389;
    *(uint8_t*)0x7fff001fed45 = t390;
    *(uint8_t*)0x7fff001fed44 = t391;
    *(uint8_t*)0x7fff001fed43 = t392;
    *(uint8_t*)0x7fff001fed42 = t393;
    *(uint8_t*)0x7fff001fed41 = t394;
    *(uint64_t*)0x7fff001fed40 = v5664;

    // 0x1416ffa3b: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t395;
    *(uint8_t*)0x7fff001fed3e = t396;
    *(uint8_t*)0x7fff001fed3d = t397;
    *(uint8_t*)0x7fff001fed3c = t398;
    *(uint8_t*)0x7fff001fed3b = t399;
    *(uint8_t*)0x7fff001fed3a = t400;
    *(uint8_t*)0x7fff001fed39 = t401;
    *(uint64_t*)0x7fff001fed38 = v5683;

    // 0x1416ffa57: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6000;

    // 0x1416ffa63: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t402;
    *(uint8_t*)0x7fff001fed36 = t403;
    *(uint8_t*)0x7fff001fed35 = t404;
    *(uint8_t*)0x7fff001fed34 = t405;
    *(uint8_t*)0x7fff001fed33 = t406;
    *(uint8_t*)0x7fff001fed32 = t407;
    *(uint8_t*)0x7fff001fed31 = t408;
    *(uint64_t*)0x7fff001fed30 = v6022;

    // 0x1416ffae9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6170;

    // 0x1416ffb01: cmp r15, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x1416ffb35: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t410;
    *(uint8_t*)0x7fff001fed1e = t411;
    *(uint8_t*)0x7fff001fed1d = t412;
    *(uint8_t*)0x7fff001fed1c = t413;
    *(uint8_t*)0x7fff001fed1b = t414;
    *(uint8_t*)0x7fff001fed1a = t415;
    *(uint8_t*)0x7fff001fed19 = t416;
    *(uint64_t*)0x7fff001fed18 = v6250;

    // 0x1416ffb44: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t417;
    *(uint8_t*)0x7fff001fed06 = t418;
    *(uint8_t*)0x7fff001fed05 = t419;
    *(uint8_t*)0x7fff001fed04 = t420;
    *(uint8_t*)0x7fff001fed03 = t421;
    *(uint8_t*)0x7fff001fed02 = t422;
    *(uint8_t*)0x7fff001fed01 = t423;
    *(uint64_t*)0x7fff001fed00 = v6265;

    // 0x1416ffb52: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6278;

    // 0x1416ffb60: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6291;

    // 0x1416ffb6e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t424;
    *(uint8_t*)0x7fff001fece6 = t425;
    *(uint8_t*)0x7fff001fece5 = t426;
    *(uint8_t*)0x7fff001fece4 = t427;
    *(uint8_t*)0x7fff001fece3 = t428;
    *(uint8_t*)0x7fff001fece2 = t429;
    *(uint8_t*)0x7fff001fece1 = t430;
    *(uint64_t*)0x7fff001fece0 = v6304;

    // 0x1416ffb7c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t431;
    *(uint8_t*)0x7fff001fedee = t432;
    *(uint8_t*)0x7fff001feded = t433;
    *(uint8_t*)0x7fff001fedec = t434;
    *(uint8_t*)0x7fff001fedeb = t435;
    *(uint8_t*)0x7fff001fedea = t436;
    *(uint8_t*)0x7fff001fede9 = t437;
    *(uint64_t*)0x7fff001fede8 = v6317;

    // 0x1416ffb87: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t438;
    *(uint8_t*)0x7fff001fecce = t439;
    *(uint8_t*)0x7fff001feccd = t440;
    *(uint8_t*)0x7fff001feccc = t441;
    *(uint8_t*)0x7fff001feccb = t442;
    *(uint8_t*)0x7fff001fecca = t443;
    *(uint8_t*)0x7fff001fecc9 = t444;
    *(uint64_t*)0x7fff001fecc8 = v6330;

    // 0x1416ffba3: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff00f = t445;
    *(uint8_t*)0x7fff001ff00e = t446;
    *(uint8_t*)0x7fff001ff00d = t447;
    *(uint8_t*)0x7fff001ff00c = t448;
    *(uint8_t*)0x7fff001ff00b = t449;
    *(uint8_t*)0x7fff001ff00a = t450;
    *(uint8_t*)0x7fff001ff009 = t451;
    *(uint64_t*)0x7fff001ff008 = v6347;

    // 0x1416ffbbb: cmp rax, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x1416ffbc2: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t453;
    *(uint8_t*)0x7fff001fee2f = t453;

    // 0x1416ffbd3: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t454;
    *(uint8_t*)0x7fff001fed26 = t455;
    *(uint8_t*)0x7fff001fed25 = t456;
    *(uint8_t*)0x7fff001fed24 = t457;
    *(uint8_t*)0x7fff001fed23 = t458;
    *(uint8_t*)0x7fff001fed22 = t459;
    *(uint8_t*)0x7fff001fed21 = t460;
    *(uint64_t*)0x7fff001fed20 = v6055;

    // 0x1416ffc1d: cmp r12, rax
    *(bytes<0>*)<sym> = t461;

    // 0x1416ffc35: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6485;

    // 0x1416ffc4e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6502;

    // 0x1416ffc67: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6519;

    // 0x1416ffc80: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6536;

    // 0x1416ffc99: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6553;

    // 0x1416ffcb2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6570;

    // 0x1416ffccb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6587;

    // 0x1416ffce4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6604;

    // 0x1416ffd69: mov edx, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x1416ffd72: movzx r15d, dl
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x1416ffd81: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t465;
    *(uint8_t*)0x7fff001fedb6 = t466;
    *(uint8_t*)0x7fff001fedb5 = t467;
    *(uint8_t*)0x7fff001fedb4 = t468;
    *(uint8_t*)0x7fff001fedb3 = t469;
    *(uint8_t*)0x7fff001fedb2 = t470;
    *(uint8_t*)0x7fff001fedb1 = t471;
    *(uint64_t*)0x7fff001fedb0 = v6799;

    // 0x1416ffe43: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001fee47 = t465;
    *(uint8_t*)0x7fff001fee46 = t466;
    *(uint8_t*)0x7fff001fee45 = t467;
    *(uint8_t*)0x7fff001fee44 = t468;
    *(uint8_t*)0x7fff001fee43 = t469;
    *(uint8_t*)0x7fff001fee42 = t470;
    *(uint8_t*)0x7fff001fee41 = t471;
    *(uint64_t*)0x7fff001fee40 = v6799;

    // 0x1416ffe46: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v7016;

    // 0x1416ffe82: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
    *(uint64_t*)0x7fff001fee70 = v7103;

    // 0x1416ffe8a: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7122;

    // 0x1416ffe9f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7152;

    // 0x1416ffea6: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7170;

    // 0x1416ffebb: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t486;
    *(uint8_t*)0x7fff001fee8e = t487;
    *(uint8_t*)0x7fff001fee8d = t488;
    *(uint8_t*)0x7fff001fee8c = t489;
    *(uint8_t*)0x7fff001fee8b = t490;
    *(uint8_t*)0x7fff001fee8a = t491;
    *(uint8_t*)0x7fff001fee89 = t492;
    *(uint64_t*)0x7fff001fee88 = v7208;

    // 0x1416ffed5: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t493;
    *(uint8_t*)0x7fff001fee96 = t494;
    *(uint8_t*)0x7fff001fee95 = t495;
    *(uint8_t*)0x7fff001fee94 = t496;
    *(uint8_t*)0x7fff001fee93 = t497;
    *(uint8_t*)0x7fff001fee92 = t498;
    *(uint8_t*)0x7fff001fee91 = t499;
    *(uint64_t*)0x7fff001fee90 = v7243;

    // 0x1416fff15: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t500;
    *(uint8_t*)0x7fff001feece = t501;
    *(uint8_t*)0x7fff001feecd = t502;
    *(uint8_t*)0x7fff001feecc = t503;
    *(uint8_t*)0x7fff001feecb = t504;
    *(uint8_t*)0x7fff001feeca = t505;
    *(uint8_t*)0x7fff001feec9 = t506;
    *(uint64_t*)0x7fff001feec8 = v7278;

    // 0x1416fff5e: mov eax, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t363;

    // 0x1416fff69: movzx ecx, al
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x1416fff6c: mov eax, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t351;

    // 0x1416fff72: and eax, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x1416fff80: movzx ecx, cl
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x1416fff88: or ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1416fffa0: mov qword ptr [r12 + 0xe0], r8
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7514;

    // 0x1416fffa8: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7506;

    // 0x1416fffcd: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t513;
    *(uint8_t*)0x7fff001fef2e = t514;
    *(uint8_t*)0x7fff001fef2d = t515;
    *(uint8_t*)0x7fff001fef2c = t516;
    *(uint8_t*)0x7fff001fef2b = t517;
    *(uint8_t*)0x7fff001fef2a = t518;
    *(uint8_t*)0x7fff001fef29 = t519;
    *(uint64_t*)0x7fff001fef28 = v7556;

    // 0x141700031: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t520;
    *(uint8_t*)0x7fff001fef36 = t521;
    *(uint8_t*)0x7fff001fef35 = t522;
    *(uint8_t*)0x7fff001fef34 = t523;
    *(uint8_t*)0x7fff001fef33 = t524;
    *(uint8_t*)0x7fff001fef32 = t525;
    *(uint8_t*)0x7fff001fef31 = t526;
    *(uint64_t*)0x7fff001fef30 = v7661;

    // 0x14170004e: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t527;
    *(uint8_t*)0x7fff001fef3e = t528;
    *(uint8_t*)0x7fff001fef3d = t529;
    *(uint8_t*)0x7fff001fef3c = t530;
    *(uint8_t*)0x7fff001fef3b = t531;
    *(uint8_t*)0x7fff001fef3a = t532;
    *(uint8_t*)0x7fff001fef39 = t533;
    *(uint64_t*)0x7fff001fef38 = v7696;

    // 0x14170006e: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t534;
    *(uint8_t*)0x7fff001fef66 = t535;
    *(uint8_t*)0x7fff001fef65 = t536;
    *(uint8_t*)0x7fff001fef64 = t537;
    *(uint8_t*)0x7fff001fef63 = t538;
    *(uint8_t*)0x7fff001fef62 = t539;
    *(uint8_t*)0x7fff001fef61 = t540;
    *(uint64_t*)0x7fff001fef60 = v7731;

    // 0x141700104: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t541;
    *(uint8_t*)0x7fff001fee1e = t542;
    *(uint8_t*)0x7fff001fee1d = t543;
    *(uint8_t*)0x7fff001fee1c = t544;
    *(uint8_t*)0x7fff001fee1b = t545;
    *(uint8_t*)0x7fff001fee1a = t546;
    *(uint8_t*)0x7fff001fee19 = t547;
    *(uint64_t*)0x7fff001fee18 = v7852;

    // 0x14170016a: mov qword ptr [r14 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t548;
    *(uint8_t*)0x7fff001fef96 = t549;
    *(uint8_t*)0x7fff001fef95 = t550;
    *(uint8_t*)0x7fff001fef94 = t551;
    *(uint8_t*)0x7fff001fef93 = t552;
    *(uint8_t*)0x7fff001fef92 = t553;
    *(uint8_t*)0x7fff001fef91 = t554;
    *(uint64_t*)0x7fff001fef90 = v7960;

    // 0x141700185: mov qword ptr [r14 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t555;
    *(uint8_t*)0x7fff001fef9e = t556;
    *(uint8_t*)0x7fff001fef9d = t557;
    *(uint8_t*)0x7fff001fef9c = t558;
    *(uint8_t*)0x7fff001fef9b = t559;
    *(uint8_t*)0x7fff001fef9a = t560;
    *(uint8_t*)0x7fff001fef99 = t561;
    *(uint64_t*)0x7fff001fef98 = v8016;

    // 0x1417001ab: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t562;
    *(uint8_t*)0x7fff001fefb6 = t563;
    *(uint8_t*)0x7fff001fefb5 = t564;
    *(uint8_t*)0x7fff001fefb4 = t565;
    *(uint8_t*)0x7fff001fefb3 = t566;
    *(uint8_t*)0x7fff001fefb2 = t567;
    *(uint8_t*)0x7fff001fefb1 = t568;
    *(uint64_t*)0x7fff001fefb0 = v8049;

    // 0x1417001bc: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t569;
    *(uint8_t*)0x7fff001fefde = t570;
    *(uint8_t*)0x7fff001fefdd = t571;
    *(uint8_t*)0x7fff001fefdc = t572;
    *(uint8_t*)0x7fff001fefdb = t573;
    *(uint8_t*)0x7fff001fefda = t574;
    *(uint8_t*)0x7fff001fefd9 = t575;
    *(uint64_t*)0x7fff001fefd8 = v8078;

    // 0x1417001e1: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x50;
    *(uint8_t*)0x7fff001fefe6 = 0x7e;
    *(uint8_t*)0x7fff001fefe5 = 0xc1;
    *(uint8_t*)0x7fff001fefe4 = 0x14;
    *(uint8_t*)0x7fff001fefe3 = 0xbc;
    *(uint8_t*)0x7fff001fefe2 = 0x5b;
    *(uint8_t*)0x7fff001fefe1 = 0x5c;
    *(uint64_t*)0x7fff001fefe0 = v8108;

    // 0x141700200: mov qword ptr [r14 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3f;
    *(uint8_t*)0x7fff001fefe9 = 0x16;
    *(uint64_t*)0x7fff001fefe8 = v8139;

    // 0x140481104: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x140481109;

    // 0x140481111: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x140481115;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;
```
