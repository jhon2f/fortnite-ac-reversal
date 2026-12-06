# Devirtualized pseudocode — chain bdll_1803c997c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c997c` |
| seed | `0x31528cb165e13c11` |
| insns_emulated | `3790` |
| expected_insns | `1062` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b20` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1040 |
| raw mem_writes | 6605 |
| stmts after lifting | 2519 |
| constant-only writes before fold | 1295 |
| constant-only writes after fold  | 1295 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 691 |
| CSE duplicate RHS avoided | 85 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b22
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2901)
    t2 = (v2903 + v2883)
    t3 = (v2919 + v2911)
    t4 = (v2967 ^ v2965)
    t5 = (v2969 * v2965)
    t6 = (v2980 >> 0x3c)
    t7 = (v2989 >> 0x20)
    t8 = (v2991 >> (zext<64>(extract<7:0>(v2982)) & 0x3f))
    t9 = (v2998 ^ v2976)
   t10 = (v3005 * v2965)
   t11 = (v3018 ^ v3016)
   t12 = (v3020 * v3016)
   t13 = (v3031 >> 0x3c)
   t14 = (v3040 >> 0x20)
   t15 = (v3042 >> (zext<64>(extract<7:0>(v3033)) & 0x3f))
   t16 = (v3049 ^ v3027)
   t17 = (v3056 * v3016)
   t18 = (v3012 ^ v3085)
   t19 = concat(0x0, ((v3111 == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v3111 == 0) ? 0x1 : 0x0))
   t21 = (v3130 ^ v3128)
   t22 = (v3145 * v3128)
   t23 = (v3156 >> 0x3c)
   t24 = (v3165 >> 0x20)
   t25 = (v3167 >> (zext<64>(extract<7:0>(v3158)) & 0x3f))
   t26 = (v3174 ^ v3152)
   t27 = (v3181 * v3128)
   t28 = (v3188 ^ v3085)
   t29 = concat(0x0, ((v3214 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((v3214 == 0) ? 0x1 : 0x0))
   t31 = (v3132 ^ v3231)
   t32 = (v3233 * v3231)
   t33 = (v3244 >> 0x3c)
   t34 = (v3253 >> 0x20)
   t35 = (v3255 >> (zext<64>(extract<7:0>(v3246)) & 0x3f))
   t36 = (v3262 ^ v3240)
   t37 = (v3269 * v3231)
   t38 = (v3276 ^ v3085)
   t39 = concat(0x0, (((v3214 == 0) ? 0x1 : 0x0) | ((v3111 == 0) ? 0x1 : 0x0)))
   t40 = concat(0x0, ((v3309 == 1) ? 0x1 : 0x0))
   t41 = concat(0x94b76594ceaacb, ((v3309 == 0) ? 0x1 : 0x0))
   t42 = concat(0x0, ((((v3214 == 0) ? 0x1 : 0x0) | ((v3111 == 0) ? 0x1 : 0x0)) | ((v3309 == 0) ? 0x1 : 0x0)))
   t43 = zext<?>(v3622)
   t44 = zext<?>(v3632)
   t45 = (v3642 * v3640)
   t46 = (v4093 * v3633)
   t47 = (v4099 + v4095)
   t48 = (v4101 + v3972)
   t49 = (v4162 + v4154)
   t50 = (v4154 + v4472)
   t51 = (v4490 - v4172)
   t52 = (v4540 + v4492)
   t53 = (v4154 + v4901)
   t54 = (v4919 - v4172)
   t55 = (v4950 + v4942)
   t56 = (v4998 - v4996)
   t57 = (v5016 + v5008)
   t58 = (v5030 ^ v5026)
   t59 = (v5032 * v5026)
   t60 = (v5043 >> 0x3c)
   t61 = (v5063 >> 0x20)
   t62 = (v5065 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
   t63 = (v5081 ^ v5079)
   t64 = (v5083 * v5079)
   t65 = (v5094 >> 0x3c)
   t66 = (v5103 >> 0x20)
   t67 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
   t68 = (v5072 ^ v5039)
   t69 = (v5119 * v5026)
   t70 = (v5112 ^ v5090)
   t71 = (v5130 * v5079)
   t72 = (v5126 ^ v5137)
   t73 = (v5148 ^ v5141)
   t74 = (v5159 ^ v5157)
   t75 = (v5161 * v5157)
   t76 = (v5172 >> 0x3c)
   t77 = (v5181 >> 0x20)
   t78 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t79 = (v5190 ^ v5168)
   t80 = (v5197 * v5157)
   t81 = (v5204 ^ v5137)
   t82 = (v5215 ^ v5208)
   t83 = (v5226 ^ v5224)
   t84 = (v5228 * v5224)
   t85 = (v5239 >> 0x3c)
   t86 = (v5248 >> 0x20)
   t87 = (v5250 >> (zext<64>(extract<7:0>(v5241)) & 0x3f))
   t88 = (v5217 | v5150)
   t89 = (v5257 ^ v5235)
   t90 = (v5271 * v5224)
   t91 = (v5278 ^ v5137)
   t92 = (v5289 ^ v5282)
   t93 = (v5291 | v5264)
   t94 = concat(0x0, ((v5338 == 1) ? 0x1 : 0x0))
   t95 = (v5028 ^ v5342)
   t96 = (v5344 * v5342)
   t97 = (v5355 >> 0x3c)
   t98 = (v5364 >> 0x20)
   t99 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
  t100 = zext<?>(v5380)
  t101 = (v5373 ^ v5351)
  t102 = (v5388 * v5342)
  t103 = (v5395 ^ v5137)
  t104 = (v5399 + v4154)
  t105 = (v5406 - v4172)
  t106 = (v5430 - v5322)
  t107 = (v5446 + v5438)
  t108 = (v5456 + v3313)
  t109 = (v5466 + v4996)
  t110 = (v5482 + v5322)
  t111 = (v5500 + v5498)
  t112 = (v5448 * v5381)
  t113 = (v5502 + v5510)
  t114 = (v5546 * v5548)
  t115 = zext<?>(v5609)
  t116 = zext<?>(v5612)
  t117 = zext<?>(v5620)
  t118 = (v5602 | v5621)
  t119 = (v5671 * v5548)
  t120 = (v5679 * v5673)
  t121 = (v5681 + v5550)
  t122 = (v5548 * v5677)
  t123 = zext<?>(v5716)
  t124 = (v5717 + v5693)
  t125 = (v5673 * v5544)
  t126 = (v5732 + v5724)
  t127 = (v5381 | v5309)
  t128 = (v5736 * v5744)
  t129 = (v5762 + v5685)
  t130 = (v5785 - v5787)
  t131 = (v5789 * v5744)
  t132 = (v5797 + v5787)
  t133 = (v5822 - v5824)
  t134 = zext<?>(v5887)
  t135 = (v5820 + v5852)
  t136 = (v5914 | v5907)
  t137 = (v5927 * v5895)
  t138 = (v5947 - v5934)
  t139 = (v5963 + v5955)
  t140 = (v5983 + v5934)
  t141 = (v5965 * v5995)
  t142 = (v5987 + v5997)
  t143 = (v6020 | v5995)
  t144 = (v6027 | v5888)
  t145 = (v6043 * v6036)
  t146 = (v6049 + v6045)
  t147 = (v6074 | v6034)
  t148 = (v6102 * v6095)
  t149 = (v6108 + v6104)
  t150 = (v6110 * v3391)
  t151 = (v6168 * v6170)
  t152 = (v5664 * v6170)
  t153 = (v6182 * v6176)
  t154 = (v6203 >> 0x9)
  t155 = (v6184 + v6172)
  t156 = (v6170 * v6180)
  t157 = (v6205 + v6220)
  t158 = (v6176 * v6166)
  t159 = (v6232 + v6224)
  t160 = (v6236 * v6034)
  t161 = (v6244 + v6212)
  t162 = (v5916 * v6319)
  t163 = (v6311 - v6321)
  t164 = (v6319 - v6321)
  t165 = (v6345 * v6034)
  t166 = (v6367 + v6321)
  t167 = (v6379 + v6353)
  t168 = (v6395 * v6095)
  t169 = (v6401 + v6397)
  t170 = zext<?>(v6426)
  t171 = zext<?>(v6429)
  t172 = zext<?>(v6437)
  t173 = zext<?>(v6454)
  t174 = zext<?>(v6666)
  t175 = zext<?>(v6671)
  t176 = zext<?>(v6680)
  t177 = zext<?>(v6702)
  t178 = zext<?>(v6705)
  t179 = zext<?>(v6714)
  t180 = zext<?>(v6723)
  t181 = zext<?>(v6732)
  t182 = zext<?>(v6737)
  t183 = zext<?>(v6766)
  t184 = zext<?>(v6795)
  t185 = zext<?>(v7009)
  t186 = zext<?>(v7042)
  t187 = zext<?>(v7047)
  t188 = zext<?>(v7050)
  t189 = zext<?>(v7059)
  t190 = zext<?>(v7081)
  t191 = zext<?>(v7084)
  t192 = zext<?>(v7093)
  t193 = zext<?>(v7102)
  t194 = zext<?>(v7111)
  t195 = zext<?>(v7142)
  t196 = zext<?>(v7165)
  t197 = zext<?>(v7203)
  t198 = zext<?>(v7208)
  t199 = zext<?>(v7211)
  t200 = zext<?>(v7228)
  t201 = zext<?>(v7231)
  t202 = zext<?>(v7240)
  t203 = zext<?>(v7249)
  t204 = zext<?>(v7258)
  t205 = zext<?>(v7263)
  t206 = zext<?>(v7292)
  t207 = zext<?>(v7313)
  t208 = zext<?>(v7336)
  t209 = zext<?>(v7341)
  t210 = zext<?>(v7350)
  t211 = zext<?>(v7372)
  t212 = zext<?>(v7381)
  t213 = zext<?>(v7390)
  t214 = zext<?>(v7399)
  t215 = zext<?>(v7408)
  t216 = zext<?>(v7413)
  t217 = zext<?>(v7442)
  t218 = zext<?>(v7463)
  t219 = zext<?>(v7479)
  t220 = zext<?>(v7484)
  t221 = zext<?>(v7491)
  t222 = zext<?>(v7494)
  t223 = zext<?>(v7523)
  t224 = zext<?>(v7540)
  t225 = concat(extract<63:8>(v7541), ((v3309 == 0) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v7541), (((v3309 == 0) ? 0x1 : 0x0) | ((v3111 == 0) ? 0x1 : 0x0)))
  t227 = concat(extract<63:8>(v7541), ((((v3309 == 0) ? 0x1 : 0x0) | ((v3111 == 0) ? 0x1 : 0x0)) | ((v3214 == 0) ? 0x1 : 0x0)))
  t228 = concat(extract<63:8>(v7541), (((((v3309 == 0) ? 0x1 : 0x0) | ((v3111 == 0) ? 0x1 : 0x0)) | ((v3214 == 0) ? 0x1 : 0x0)) & v3629))
  t229 = zext<?>(v7579)
  t230 = zext<?>(v7621)
  t231 = zext<?>(v7624)
  t232 = zext<?>(v7629)
  t233 = zext<?>(v7640)
  t234 = zext<?>(v7672)
  t235 = zext<?>(v7695)
  t236 = zext<?>(v7712)
  t237 = zext<?>(v7767)
  t238 = zext<?>(v7772)
  t239 = zext<?>(v7788)
  t240 = zext<?>(v7839)
  t241 = zext<?>(v7850)
  t242 = (v7998 | v5580)
  t243 = (v8018 * v8007)
  t244 = (v8007 * v8030)
  t245 = (v8036 + v8032)
  t246 = (v8032 - v8046)
  t247 = (v8058 + v8050)
  t248 = (v8080 + v8072)
  t249 = (v8102 + v8094)
  t250 = (v8094 - v8112)
  t251 = (v8126 + v8124)
  t252 = (v8128 * v5381)
  t253 = (v8026 + v7181)
  t254 = (v8140 + v8046)
  t255 = (v8172 + v8112)
  t256 = (v8174 + v8136)
  t257 = (v8182 + v5525)
  t258 = (v8200 + v8198)
  t259 = (v8414 * v8412)
  t260 = (v8420 >> 0x20)
  t261 = (v8429 >> 0x3c)
  t262 = zext<?>(v8440)
  t263 = (v8438 >> (zext<64>(extract<7:0>(v8431)) & 0x3f))
  t264 = (v8443 ^ v8416)
  t265 = (v8450 * v8412)
  t266 = (v8457 ^ v8410)
  t267 = (v8408 << 0x9)
  t268 = (v8468 | v8244)
  t269 = zext<?>(v8483)
  t270 = (v8422 >> (zext<64>(extract<7:0>(v8431)) & 0x3f))
  t271 = (v8416 ^ v8486)
  t272 = (v8493 * v8412)
  t273 = (v8500 ^ v8410)
  t274 = (v8511 * v8461)
  t275 = -(v8513)
  t276 = (v8529 * v8461)
  t277 = -(v8531)
  t278 = (v8547 * v8461)
  t279 = -(v8549)
  t280 = (v8565 * v8461)
  t281 = -(v8567)
  t282 = (v8583 * v8504)
  t283 = (v8589 ^ v8410)
  t284 = (v8591 ^ v8585)
  t285 = (v8605 * v8461)
  t286 = (v8611 - v8607)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2051)
  t337 = extract<55:48>(v2051)
  t338 = extract<47:40>(v2051)
  t339 = extract<39:32>(v2051)
  t340 = extract<31:24>(v2051)
  t341 = extract<23:16>(v2051)
  t342 = extract<15:8>(v2051)
  t343 = extract<63:56>(v2247)
  t344 = extract<55:48>(v2247)
  t345 = extract<47:40>(v2247)
  t346 = extract<39:32>(v2247)
  t347 = extract<31:24>(v2247)
  t348 = extract<23:16>(v2247)
  t349 = extract<15:8>(v2247)
  t350 = extract<63:56>(v2058)
  t351 = extract<55:48>(v2058)
  t352 = extract<47:40>(v2058)
  t353 = extract<39:32>(v2058)
  t354 = extract<31:24>(v2058)
  t355 = extract<23:16>(v2058)
  t356 = extract<15:8>(v2058)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = (v3089 - v3096)
  t372 = extract<31:0>(v3113)
  t373 = ((v3111 == 0) ? 0x1 : 0x0)
  t374 = extract<63:56>(v2831)
  t375 = extract<55:48>(v2831)
  t376 = extract<47:40>(v2831)
  t377 = extract<39:32>(v2831)
  t378 = extract<31:24>(v2831)
  t379 = extract<23:16>(v2831)
  t380 = extract<15:8>(v2831)
  t381 = (v3192 - v3199)
  t382 = ((v3214 == 1) ? 0x1 : 0x0)
  t383 = extract<31:0>(v3216)
  t384 = ((v3214 == 0) ? 0x1 : 0x0)
  t385 = (v3280 - v3294)
  t386 = extract<63:56>(v3326)
  t387 = extract<55:48>(v3326)
  t388 = extract<47:40>(v3326)
  t389 = extract<39:32>(v3326)
  t390 = extract<31:24>(v3326)
  t391 = extract<23:16>(v3326)
  t392 = extract<15:8>(v3326)
  t393 = extract<63:56>(v3352)
  t394 = extract<55:48>(v3352)
  t395 = extract<47:40>(v3352)
  t396 = extract<39:32>(v3352)
  t397 = extract<31:24>(v3352)
  t398 = extract<23:16>(v3352)
  t399 = extract<15:8>(v3352)
  t400 = extract<63:56>(v3365)
  t401 = extract<55:48>(v3365)
  t402 = extract<47:40>(v3365)
  t403 = extract<39:32>(v3365)
  t404 = extract<31:24>(v3365)
  t405 = extract<23:16>(v3365)
  t406 = extract<15:8>(v3365)
  t407 = extract<63:56>(v3391)
  t408 = extract<55:48>(v3391)
  t409 = extract<47:40>(v3391)
  t410 = extract<39:32>(v3391)
  t411 = extract<31:24>(v3391)
  t412 = extract<23:16>(v3391)
  t413 = extract<15:8>(v3391)
  t414 = extract<63:56>(v3404)
  t415 = extract<55:48>(v3404)
  t416 = extract<47:40>(v3404)
  t417 = extract<39:32>(v3404)
  t418 = extract<31:24>(v3404)
  t419 = extract<23:16>(v3404)
  t420 = extract<15:8>(v3404)
  t421 = extract<63:56>(v3417)
  t422 = extract<55:48>(v3417)
  t423 = extract<47:40>(v3417)
  t424 = extract<39:32>(v3417)
  t425 = extract<31:24>(v3417)
  t426 = extract<23:16>(v3417)
  t427 = extract<15:8>(v3417)
  t428 = extract<63:56>(v3430)
  t429 = extract<55:48>(v3430)
  t430 = extract<47:40>(v3430)
  t431 = extract<39:32>(v3430)
  t432 = extract<31:24>(v3430)
  t433 = extract<23:16>(v3430)
  t434 = extract<15:8>(v3430)
  t435 = extract<31:0>(v3497)
  t436 = ((v3309 == 0) ? 0x1 : 0x0)
  t437 = ((((v3214 == 0) ? 0x1 : 0x0) | ((v3111 == 0) ? 0x1 : 0x0)) | ((v3309 == 0) ? 0x1 : 0x0))
  t438 = zext<?>(v3621)
  t439 = (v3622 & 0x20c597e)
  t440 = extract<63:56>(v3633)
  t441 = extract<55:48>(v3633)
  t442 = extract<47:40>(v3633)
  t443 = extract<39:32>(v3633)
  t444 = extract<31:24>(v3632)
  t445 = extract<23:16>(v3632)
  t446 = extract<15:8>(v3632)
  t447 = extract<63:56>(v3655)
  t448 = extract<55:48>(v3655)
  t449 = extract<47:40>(v3655)
  t450 = extract<39:32>(v3655)
  t451 = extract<31:24>(v3655)
  t452 = extract<23:16>(v3655)
  t453 = extract<15:8>(v3655)
  t454 = extract<63:56>(v4172)
  t455 = extract<55:48>(v4172)
  t456 = extract<47:40>(v4172)
  t457 = extract<39:32>(v4172)
  t458 = extract<31:24>(v4172)
  t459 = extract<23:16>(v4172)
  t460 = extract<15:8>(v4172)
  t461 = (0x1 & extract<31:0>(v5340))
  t462 = extract<63:56>(v5381)
  t463 = extract<55:48>(v5381)
  t464 = extract<47:40>(v5381)
  t465 = extract<39:32>(v5381)
  t466 = extract<31:24>(v5380)
  t467 = extract<23:16>(v5380)
  t468 = extract<15:8>(v5380)
  t469 = extract<63:56>(v5525)
  t470 = extract<55:48>(v5525)
  t471 = extract<47:40>(v5525)
  t472 = extract<39:32>(v5525)
  t473 = extract<31:24>(v5525)
  t474 = extract<23:16>(v5525)
  t475 = extract<15:8>(v5525)
  t476 = (v5609 & extract<31:0>(v3113))
  t477 = (v5612 & extract<31:0>(v3497))
  t478 = extract<63:56>(v5621)
  t479 = extract<55:48>(v5621)
  t480 = extract<47:40>(v5621)
  t481 = extract<39:32>(v5621)
  t482 = extract<31:24>(v5620)
  t483 = extract<23:16>(v5620)
  t484 = extract<15:8>(v5620)
  t485 = (0x1ff & extract<31:0>(v3430))
  t486 = extract<63:56>(v5744)
  t487 = extract<55:48>(v5744)
  t488 = extract<47:40>(v5744)
  t489 = extract<39:32>(v5744)
  t490 = extract<31:24>(v5744)
  t491 = extract<23:16>(v5744)
  t492 = extract<15:8>(v5744)
  t493 = extract<63:56>(v5766)
  t494 = extract<55:48>(v5766)
  t495 = extract<47:40>(v5766)
  t496 = extract<39:32>(v5766)
  t497 = extract<31:24>(v5766)
  t498 = extract<23:16>(v5766)
  t499 = extract<15:8>(v5766)
  t500 = extract<63:56>(v5801)
  t501 = extract<55:48>(v5801)
  t502 = extract<47:40>(v5801)
  t503 = extract<39:32>(v5801)
  t504 = extract<31:24>(v5801)
  t505 = extract<23:16>(v5801)
  t506 = extract<15:8>(v5801)
  t507 = (0x7f & v3632)
  t508 = extract<63:56>(v6001)
  t509 = extract<55:48>(v6001)
  t510 = extract<47:40>(v6001)
  t511 = extract<39:32>(v6001)
  t512 = extract<31:24>(v6001)
  t513 = extract<23:16>(v6001)
  t514 = extract<15:8>(v6001)
  t515 = extract<63:56>(v6118)
  t516 = extract<55:48>(v6118)
  t517 = extract<47:40>(v6118)
  t518 = extract<39:32>(v6118)
  t519 = extract<31:24>(v6118)
  t520 = extract<23:16>(v6118)
  t521 = extract<15:8>(v6118)
  t522 = extract<63:56>(v6248)
  t523 = extract<55:48>(v6248)
  t524 = extract<47:40>(v6248)
  t525 = extract<39:32>(v6248)
  t526 = extract<31:24>(v6248)
  t527 = extract<23:16>(v6248)
  t528 = extract<15:8>(v6248)
  t529 = (v6426 & extract<31:0>(v3497))
  t530 = (v6429 & extract<31:0>(v3216))
  t531 = (v6437 | 0x1)
  t532 = (v6454 * 0xa69c606c)
  t533 = (0xe90ec6 + v6666)
  t534 = (v6671 + 0x4e4e43d8)
  t535 = extract<31:0>((v6667 + v6271))
  t536 = (v6702 + 0x4e4e43d8)
  t537 = (v6705 - v6680)
  t538 = (v6666 - v6680)
  t539 = (v6454 * 0x59639f94)
  t540 = (v6680 + v6732)
  t541 = (v6723 + 0xff50f95)
  t542 = (v6454 * 0x14eef25)
  t543 = extract<31:24>(v6795)
  t544 = extract<23:16>(v6795)
  t545 = extract<15:8>(v6795)
  t546 = extract<7:0>(v6795)
  t547 = extract<63:56>(v6894)
  t548 = extract<55:48>(v6894)
  t549 = extract<47:40>(v6894)
  t550 = extract<39:32>(v6894)
  t551 = extract<31:24>(v6894)
  t552 = extract<23:16>(v6894)
  t553 = extract<15:8>(v6894)
  t554 = extract<63:56>(v6907)
  t555 = extract<55:48>(v6907)
  t556 = extract<47:40>(v6907)
  t557 = extract<39:32>(v6907)
  t558 = extract<31:24>(v6907)
  t559 = extract<23:16>(v6907)
  t560 = extract<15:8>(v6907)
  t561 = extract<63:56>(v6920)
  t562 = extract<55:48>(v6920)
  t563 = extract<47:40>(v6920)
  t564 = extract<39:32>(v6920)
  t565 = extract<31:24>(v6920)
  t566 = extract<23:16>(v6920)
  t567 = extract<15:8>(v6920)
  t568 = extract<63:56>(v6933)
  t569 = extract<55:48>(v6933)
  t570 = extract<47:40>(v6933)
  t571 = extract<39:32>(v6933)
  t572 = extract<31:24>(v6933)
  t573 = extract<23:16>(v6933)
  t574 = extract<15:8>(v6933)
  t575 = extract<63:56>(v6959)
  t576 = extract<55:48>(v6959)
  t577 = extract<47:40>(v6959)
  t578 = extract<39:32>(v6959)
  t579 = extract<31:24>(v6959)
  t580 = extract<23:16>(v6959)
  t581 = extract<15:8>(v6959)
  t582 = extract<63:56>(v6972)
  t583 = extract<55:48>(v6972)
  t584 = extract<47:40>(v6972)
  t585 = extract<39:32>(v6972)
  t586 = extract<31:24>(v6972)
  t587 = extract<23:16>(v6972)
  t588 = extract<15:8>(v6972)
  t589 = extract<63:56>(v6387)
  t590 = extract<55:48>(v6387)
  t591 = extract<47:40>(v6387)
  t592 = extract<39:32>(v6387)
  t593 = extract<31:24>(v6387)
  t594 = extract<23:16>(v6387)
  t595 = extract<15:8>(v6387)
  t596 = extract<31:0>((0xffffffffb1b1bc28 + v6758))
  t597 = extract<31:24>((0xffffffffb1b1bc28 + v6758))
  t598 = extract<23:16>((0xffffffffb1b1bc28 + v6758))
  t599 = extract<15:8>((0xffffffffb1b1bc28 + v6758))
  t600 = (v6454 * 0xfeb110db)
  t601 = extract<31:0>((v7043 + v6781))
  t602 = (v7047 + 0x93e93d1d)
  t603 = (v7050 + 0xa70d3780)
  t604 = extract<31:0>((v7043 + v7074))
  t605 = (v7081 + 0x93e93d1d)
  t606 = (v7084 - v7059)
  t607 = (v7042 - v7059)
  t608 = (v7059 + v6795)
  t609 = (v7102 + 0x29a1e5f3)
  t610 = (v7111 + 0x6c16c2e3)
  t611 = extract<31:24>(v7165)
  t612 = extract<23:16>(v7165)
  t613 = extract<15:8>(v7165)
  t614 = extract<7:0>(v7165)
  t615 = (v6454 * 0x6487555a)
  t616 = extract<31:0>((v7204 + v7195))
  t617 = (v7208 + 0xec985cb0)
  t618 = extract<31:0>((v7204 + v7226))
  t619 = (v7228 + 0xec985cb0)
  t620 = (v7231 - v7211)
  t621 = (v7203 - v7211)
  t622 = (v6454 * 0x9b78aaa6)
  t623 = (v7211 + v7258)
  t624 = (v7249 + 0xd7c7af6c)
  t625 = (v7263 + 0x1367a350)
  t626 = extract<31:24>(v7313)
  t627 = extract<23:16>(v7313)
  t628 = extract<15:8>(v7313)
  t629 = (v6454 * 0x321e7773)
  t630 = (0x1 + v7336)
  t631 = (v7341 + 0xe223272b)
  t632 = (0xd3f3badc + v7336)
  t633 = (v7372 + 0xe223272b)
  t634 = (v7381 - v7350)
  t635 = (v7336 - v7350)
  t636 = (v6454 * 0xcde1888d)
  t637 = (v7350 + v7408)
  t638 = (v7399 + 0x559fe936)
  t639 = (v7413 + 0x1ddcd8d5)
  t640 = extract<31:24>(v7463)
  t641 = extract<23:16>(v7463)
  t642 = extract<15:8>(v7463)
  t643 = extract<7:0>(v7463)
  t644 = (v6454 * 0xbc8d7daa)
  t645 = (v6454 * 0x43728256)
  t646 = extract<31:0>((v7489 + v7485))
  t647 = (v7491 + 0xf4397b50)
  t648 = (v7484 + 0x2f09270e)
  t649 = (v7479 + 0xbc684b0)
  t650 = extract<31:24>(v7540)
  t651 = extract<23:16>(v7540)
  t652 = extract<15:8>(v7540)
  t653 = extract<31:0>(v7572)
  t654 = (((((v3309 == 0) ? 0x1 : 0x0) | ((v3111 == 0) ? 0x1 : 0x0)) | ((v3214 == 0) ? 0x1 : 0x0)) & v3629)
  t655 = zext<?>(v7620)
  t656 = (0x613d7829 * v7621)
  t657 = (v7624 + 0xa6ca364b)
  t658 = (0xa6ca364b - v7629)
  t659 = (0x1372d8ce - v7629)
  t660 = -(v7629)
  t661 = (v7695 + 0x76545699)
  t662 = extract<31:24>(v7629)
  t663 = extract<23:16>(v7629)
  t664 = extract<15:8>(v7629)
  t665 = extract<7:0>(v7629)
  t666 = (0x3de3c28c * v7621)
  t667 = (v7767 + 0x154da9f9)
  t668 = (0x154da9f9 - v7772)
  t669 = (0x27f6d321 - v7772)
  t670 = (0xfeea8fdf - v7772)
  t671 = extract<31:24>(v7772)
  t672 = extract<23:16>(v7772)
  t673 = extract<15:8>(v7772)
  t674 = extract<63:56>(v8260)
  t675 = extract<55:48>(v8260)
  t676 = extract<47:40>(v8260)
  t677 = extract<39:32>(v8260)
  t678 = extract<31:24>(v8260)
  t679 = extract<23:16>(v8260)
  t680 = extract<15:8>(v8260)
  t681 = extract<63:56>(v8264)
  t682 = extract<55:48>(v8264)
  t683 = extract<47:40>(v8264)
  t684 = extract<39:32>(v8264)
  t685 = extract<31:24>(v8264)
  t686 = extract<23:16>(v8264)
  t687 = extract<15:8>(v8264)
  t688 = extract<63:56>(v8284)
  t689 = extract<55:48>(v8284)
  t690 = extract<47:40>(v8284)
  t691 = extract<39:32>(v8284)
  t692 = extract<31:24>(v8284)
  t693 = extract<23:16>(v8284)
  t694 = extract<15:8>(v8284)
  t695 = extract<63:56>(v8280)
  t696 = extract<55:48>(v8280)
  t697 = extract<47:40>(v8280)
  t698 = extract<39:32>(v8280)
  t699 = extract<31:24>(v8280)
  t700 = extract<23:16>(v8280)
  t701 = extract<15:8>(v8280)
  t702 = extract<63:56>(v8238)
  t703 = extract<55:48>(v8238)
  t704 = extract<47:40>(v8238)
  t705 = extract<39:32>(v8238)
  t706 = extract<31:24>(v8238)
  t707 = extract<23:16>(v8238)
  t708 = extract<15:8>(v8238)
  t709 = extract<63:56>(v8272)
  t710 = extract<55:48>(v8272)
  t711 = extract<47:40>(v8272)
  t712 = extract<39:32>(v8272)
  t713 = extract<31:24>(v8272)
  t714 = extract<23:16>(v8272)
  t715 = extract<15:8>(v8272)
  t716 = extract<31:0>(v8431)
  t717 = extract<7:0>(v8607)
  t718 = (0x2 * extract<7:0>(v8607))
  t719 = (0x3 * extract<7:0>(v8607))
  t720 = (0x4 * extract<7:0>(v8607))
  t721 = (0x5 * extract<7:0>(v8607))
  t722 = (0x6 * extract<7:0>(v8607))
  t723 = (0x7 * extract<7:0>(v8607))
  t724 = (0x8 * extract<7:0>(v8607))
  t725 = (0x9 * extract<7:0>(v8607))
  t726 = (0xa * extract<7:0>(v8607))
  t727 = (0xb * extract<7:0>(v8607))
  t728 = (0xc * extract<7:0>(v8607))
  t729 = (0xd * extract<7:0>(v8607))
  t730 = (0xe * extract<7:0>(v8607))
  t731 = (0xf * extract<7:0>(v8607))
  t732 = (0x10 * extract<7:0>(v8607))
  t733 = (0x11 * extract<7:0>(v8607))
  t734 = (0x12 * extract<7:0>(v8607))
  t735 = (0x13 * extract<7:0>(v8607))
  t736 = (0x14 * extract<7:0>(v8607))
  t737 = (0x15 * extract<7:0>(v8607))
  t738 = (0x16 * extract<7:0>(v8607))
  t739 = (0x17 * extract<7:0>(v8607))
  t740 = (0x18 * extract<7:0>(v8607))
  t741 = (0x19 * extract<7:0>(v8607))
  t742 = (0x1a * extract<7:0>(v8607))
  t743 = (0x1b * extract<7:0>(v8607))
  t744 = (0x1c * extract<7:0>(v8607))
  t745 = (0x1d * extract<7:0>(v8607))
  t746 = (0x1e * extract<7:0>(v8607))
  t747 = (0x1f * extract<7:0>(v8607))
  t748 = (0x20 * extract<7:0>(v8607))
  t749 = (0x21 * extract<7:0>(v8607))
  t750 = (0x22 * extract<7:0>(v8607))
  t751 = (0x23 * extract<7:0>(v8607))
  t752 = (0x24 * extract<7:0>(v8607))
  t753 = (0x25 * extract<7:0>(v8607))
  t754 = (0x26 * extract<7:0>(v8607))
  t755 = (0x27 * extract<7:0>(v8607))
  t756 = (0x28 * extract<7:0>(v8607))
  t757 = (0x29 * extract<7:0>(v8607))
  t758 = (0x2a * extract<7:0>(v8607))
  t759 = (0x2b * extract<7:0>(v8607))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b0ec02: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18153dbe2: mov rbp, rsp
    rbp = v2809;

    // 0x18153dbec: mov r10, qword ptr [r12 + 0x38]
    r10 = v2050;

    // 0x18153dbf1: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18153dbf9: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x18153dc08: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x18153dc3c: sub rcx, r14
    rcx = t1;

    // 0x18153dc3f: add rcx, rdx
    rcx = t2;

    // 0x18153dc4c: add rdx, rcx
    rdx = t3;

    // 0x18153dc66: mov rax, rsi
    rax = v2950;

    // 0x18153dc7a: mov rdi, r10
    rdi = v2831;

    // 0x18153dc7d: xor rdi, rsi
    rdi = t4;

    // 0x18153dc80: imul rdi, rsi
    rdi = t5;

    // 0x18153dc84: mov rcx, rdi
    rcx = v2976;

    // 0x18153dc87: shr rcx, 0x3c
    rcx = t6;

    // 0x18153dc8b: mov r8, rdi
    r8 = v2976;

    // 0x18153dc8e: shr r8, 0x20
    r8 = t7;

    // 0x18153dc92: shr r8, cl
    r8 = t8;

    // 0x18153dc95: xor r8, rdi
    r8 = t9;

    // 0x18153dc98: imul r8, rsi
    r8 = t10;

    // 0x18153dca6: mov rsi, r10
    rsi = v2831;

    // 0x18153dca9: xor rsi, r9
    rsi = t11;

    // 0x18153dcac: imul rsi, r9
    rsi = t12;

    // 0x18153dcb0: mov rcx, rsi
    rcx = v3027;

    // 0x18153dcb3: shr rcx, 0x3c
    rcx = t13;

    // 0x18153dcb7: mov rdi, rsi
    rdi = v3027;

    // 0x18153dcba: shr rdi, 0x20
    rdi = t14;

    // 0x18153dcbe: shr rdi, cl
    rdi = t15;

    // 0x18153dcc1: xor rdi, rsi
    rdi = t16;

    // 0x18153dcce: sub rsi, rdx
    rsi = v3065;

    // 0x18153dcd1: imul rsi, rax
    rsi = v3073;

    // 0x18153dcd5: imul rdi, r9
    rdi = t17;

    // 0x18153dcd9: xor r8, rdi
    r8 = t18;

    // 0x18153dceb: sete bl
    rbx = t19;

    // 0x18153dcf1: setne r11b
    r11 = t20;

    // 0x18153dd03: mov r9, r10
    r9 = v2831;

    // 0x18153dd06: mov rax, r10
    rax = v2831;

    // 0x18153dd0d: xor r9, r8
    r9 = t21;

    // 0x18153dd10: imul r9, r8
    r9 = t22;

    // 0x18153dd14: mov rcx, r9
    rcx = v3152;

    // 0x18153dd17: shr rcx, 0x3c
    rcx = t23;

    // 0x18153dd1b: mov r10, r9
    r10 = v3152;

    // 0x18153dd1e: shr r10, 0x20
    r10 = t24;

    // 0x18153dd22: shr r10, cl
    r10 = t25;

    // 0x18153dd25: xor r10, r9
    r10 = t26;

    // 0x18153dd28: imul r10, r8
    r10 = t27;

    // 0x18153dd2c: xor r10, rdi
    r10 = t28;

    // 0x18153dd3e: sete bl
    rbx = t29;

    // 0x18153dd44: setne bl
    rbx = t30;

    // 0x18153dd54: xor rax, r8
    rax = t31;

    // 0x18153dd57: imul rax, r8
    rax = t32;

    // 0x18153dd5b: mov rcx, rax
    rcx = v3240;

    // 0x18153dd5e: shr rcx, 0x3c
    rcx = t33;

    // 0x18153dd62: mov r10, rax
    r10 = v3240;

    // 0x18153dd65: shr r10, 0x20
    r10 = t34;

    // 0x18153dd69: shr r10, cl
    r10 = t35;

    // 0x18153dd6c: xor r10, rax
    r10 = t36;

    // 0x18153dd6f: imul r10, r8
    r10 = t37;

    // 0x18153dd73: xor r10, rdi
    r10 = t38;

    // 0x18153dd76: or bl, r11b
    rbx = t39;

    // 0x18153dd88: lea rax, [rdx + r14]
    rax = v2901;

    // 0x18153dd8c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18153dd97: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18153dda0: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18153ddac: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18153ddb8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18153ddd0: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18153dddc: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18153ddeb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18153ddfa: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18153de06: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18153de24: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x18153de33: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x18153de46: sete dil
    rdi = t40;

    // 0x18153de4d: setne r8b
    r8 = t41;

    // 0x18153de5f: mov r9, rax
    r9 = v3495;

    // 0x18153de62: xor r9, rdx
    r9 = v3512;

    // 0x18153de69: mov rcx, r9
    rcx = v3523;

    // 0x18153de70: mov rdi, r9
    rdi = v3523;

    // 0x18153de84: mov r11, rax
    r11 = v3495;

    // 0x18153de87: xor r11, r10
    r11 = v3552;

    // 0x18153de8e: mov rcx, r11
    rcx = v3563;

    // 0x18153de95: mov rsi, r11
    rsi = v3563;

    // 0x18153dead: or bl, r8b
    rbx = t42;

    // 0x18153deb0: movzx r13d, bl
    r13 = t43;

    // 0x18153deb8: and r13d, r15d
    r13 = t44;

    // 0x18153dec5: mov r8, r13
    r8 = v3633;

    // 0x18153decf: imul r8, rcx
    r8 = t45;

    // 0x18153defd: mov r9, rax
    r9 = v3495;

    // 0x18153df00: xor r9, rdi
    r9 = v3707;

    // 0x18153df07: mov rcx, r9
    rcx = v3718;

    // 0x18153df0e: mov r10, r9
    r10 = v3718;

    // 0x18153df4d: mov r10, rax
    r10 = v3495;

    // 0x18153df50: xor r10, r9
    r10 = v3804;

    // 0x18153df57: mov rcx, r10
    rcx = v3815;

    // 0x18153df5e: mov r11, r10
    r11 = v3815;

    // 0x18153df95: mov rdx, rcx
    rdx = v3889;

    // 0x18153dfa2: xor rax, r9
    rax = v3898;

    // 0x18153dfa9: mov rcx, rax
    rcx = v3907;

    // 0x18153dfb0: mov r10, rax
    r10 = v3907;

    // 0x18153dfcd: mov rbx, r10
    rbx = v3965;

    // 0x18153dfe1: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2835;

    // 0x18153dfe8: mov rsi, r14
    rsi = v3987;

    // 0x18153dff2: mov rcx, rsi
    rcx = v3998;

    // 0x18153dff9: mov r10, rsi
    r10 = v3998;

    // 0x18153e00d: mov r11, r14
    r11 = v3987;

    // 0x18153e017: mov rcx, r11
    rcx = v4038;

    // 0x18153e01e: mov r9, r11
    r9 = v4038;

    // 0x18153e049: imul r8, r13
    r8 = t46;

    // 0x18153e057: add rcx, r8
    rcx = t47;

    // 0x18153e05a: add rcx, rbx
    rcx = t48;

    // 0x18153e065: mov rax, qword ptr [rbp - 0x28]
    rax = v2848;

    // 0x18153e069: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2950;

    // 0x18153e07a: sub r8, rcx
    r8 = v4095;

    // 0x18153e087: add rdi, r8
    rdi = t49;

    // 0x18153e08a: imul rdi, rax
    rdi = v4164;

    // 0x18153e0b5: mov rax, r14
    rax = v3987;

    // 0x18153e0b8: mov r11, r14
    r11 = v3987;

    // 0x18153e0c2: mov rcx, r11
    rcx = v4224;

    // 0x18153e0c9: mov r14, r11
    r14 = v4224;

    // 0x18153e104: mov r11, rax
    r11 = v4213;

    // 0x18153e107: mov r15, rax
    r15 = v4213;

    // 0x18153e111: mov rcx, r11
    rcx = v4319;

    // 0x18153e118: mov r14, r11
    r14 = v4319;

    // 0x18153e14e: mov r11, r15
    r11 = v4310;

    // 0x18153e158: mov rcx, r11
    rcx = v4405;

    // 0x18153e15f: mov rdx, r11
    rdx = v4405;

    // 0x18153e188: lea r10, [r8 + rdx]
    r10 = t50;

    // 0x18153e18c: sub r10, rdi
    r10 = t51;

    // 0x18153e199: mov r14, r15
    r14 = v4310;

    // 0x18153e1a3: mov rcx, r14
    rcx = v4511;

    // 0x18153e1aa: mov r11, r14
    r11 = v4511;

    // 0x18153e1be: add r9, r10
    r9 = t52;

    // 0x18153e1d2: mov r14, r15
    r14 = v4310;

    // 0x18153e1dc: mov rcx, r14
    rcx = v4572;

    // 0x18153e1e3: mov r10, r14
    r10 = v4572;

    // 0x18153e21a: mov rbx, r15
    rbx = v4310;

    // 0x18153e224: mov rcx, rbx
    rcx = v4660;

    // 0x18153e22b: mov r14, rbx
    r14 = v4660;

    // 0x18153e266: mov r14, r15
    r14 = v4310;

    // 0x18153e269: mov rdx, r15
    rdx = v4310;

    // 0x18153e273: mov rcx, r14
    rcx = v4755;

    // 0x18153e27a: mov r15, r14
    r15 = v4755;

    // 0x18153e2ad: mov rsi, rax
    rsi = v4830;

    // 0x18153e2be: mov rbx, rdx
    rbx = v4746;

    // 0x18153e2c8: mov rcx, rbx
    rcx = v4861;

    // 0x18153e2cf: mov rax, rbx
    rax = v4861;

    // 0x18153e2ea: lea rcx, [r8 + rax]
    rcx = t53;

    // 0x18153e2ee: mov rdx, rdi
    rdx = v4172;

    // 0x18153e2f5: sub rcx, rdi
    rcx = t54;

    // 0x18153e2f8: sub rcx, r9
    rcx = v4934;

    // 0x18153e305: add r10, rcx
    r10 = t55;

    // 0x18153e318: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2848;

    // 0x18153e329: lea r11, [rdx + r9]
    r11 = v4921;

    // 0x18153e32d: mov rcx, r8
    rcx = v4154;

    // 0x18153e330: sub rcx, r11
    rcx = t56;

    // 0x18153e333: sub rcx, r10
    rcx = v5000;

    // 0x18153e340: add rbx, rcx
    rbx = t57;

    // 0x18153e34d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3326;

    // 0x18153e351: mov r13, rsi
    r13 = v5028;

    // 0x18153e354: xor r13, r14
    r13 = t58;

    // 0x18153e357: imul r13, r14
    r13 = t59;

    // 0x18153e35b: mov rcx, r13
    rcx = v5039;

    // 0x18153e35e: shr rcx, 0x3c
    rcx = t60;

    // 0x18153e369: mov r12, r13
    r12 = v5039;

    // 0x18153e36c: shr r12, 0x20
    r12 = t61;

    // 0x18153e370: shr r12, cl
    r12 = t62;

    // 0x18153e37d: mov r15, rsi
    r15 = v5028;

    // 0x18153e380: xor r15, rdx
    r15 = t63;

    // 0x18153e383: imul r15, rdx
    r15 = t64;

    // 0x18153e387: mov rcx, r15
    rcx = v5090;

    // 0x18153e38a: shr rcx, 0x3c
    rcx = t65;

    // 0x18153e38e: mov rax, r15
    rax = v5090;

    // 0x18153e391: shr rax, 0x20
    rax = t66;

    // 0x18153e395: shr rax, cl
    rax = t67;

    // 0x18153e398: xor r12, r13
    r12 = t68;

    // 0x18153e39b: imul r12, r14
    r12 = t69;

    // 0x18153e39f: xor rax, r15
    rax = t70;

    // 0x18153e3a2: imul rax, rdx
    rax = t71;

    // 0x18153e3a6: xor r12, rax
    r12 = t72;

    // 0x18153e3b3: xor r14, r12
    r14 = t73;

    // 0x18153e3c0: mov r15, rsi
    r15 = v5028;

    // 0x18153e3c3: xor r15, rdx
    r15 = t74;

    // 0x18153e3c6: imul r15, rdx
    r15 = t75;

    // 0x18153e3ca: mov rcx, r15
    rcx = v5168;

    // 0x18153e3cd: shr rcx, 0x3c
    rcx = t76;

    // 0x18153e3d1: mov r13, r15
    r13 = v5168;

    // 0x18153e3d4: shr r13, 0x20
    r13 = t77;

    // 0x18153e3d8: shr r13, cl
    r13 = t78;

    // 0x18153e3db: xor r13, r15
    r13 = t79;

    // 0x18153e3de: imul r13, rdx
    r13 = t80;

    // 0x18153e3e2: xor r13, rax
    r13 = t81;

    // 0x18153e3ef: xor r12, r13
    r12 = t82;

    // 0x18153e3fc: mov r15, rsi
    r15 = v5028;

    // 0x18153e3ff: xor r15, rdx
    r15 = t83;

    // 0x18153e402: imul r15, rdx
    r15 = t84;

    // 0x18153e406: mov rcx, r15
    rcx = v5235;

    // 0x18153e409: shr rcx, 0x3c
    rcx = t85;

    // 0x18153e40d: mov r13, r15
    r13 = v5235;

    // 0x18153e410: shr r13, 0x20
    r13 = t86;

    // 0x18153e414: shr r13, cl
    r13 = t87;

    // 0x18153e417: or r12, r14
    r12 = t88;

    // 0x18153e41a: xor r13, r15
    r13 = t89;

    // 0x18153e41d: imul r13, rdx
    r13 = t90;

    // 0x18153e421: xor r13, rax
    r13 = t91;

    // 0x18153e42e: xor rcx, r13
    rcx = t92;

    // 0x18153e433: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4983;

    // 0x18153e447: imul rbx, rdx
    rbx = v5018;

    // 0x18153e44d: or rcx, r12
    rcx = t93;

    // 0x18153e450: sete dl
    rdx = t94;

    // 0x18153e45d: xor rsi, r14
    rsi = t95;

    // 0x18153e460: imul rsi, r14
    rsi = t96;

    // 0x18153e464: mov rcx, rsi
    rcx = v5351;

    // 0x18153e467: shr rcx, 0x3c
    rcx = t97;

    // 0x18153e46b: mov r15, rsi
    r15 = v5351;

    // 0x18153e46e: shr r15, 0x20
    r15 = t98;

    // 0x18153e472: shr r15, cl
    r15 = t99;

    // 0x18153e475: and r13d, edx
    r13 = t100;

    // 0x18153e478: xor r15, rsi
    r15 = t101;

    // 0x18153e47b: imul r15, r14
    r15 = t102;

    // 0x18153e47f: xor r15, rax
    r15 = t103;

    // 0x18153e482: add r15, r8
    r15 = t104;

    // 0x18153e485: sub r15, qword ptr [rbp - 0x50]
    r15 = t105;

    // 0x18153e489: sub r15, r9
    r15 = v5414;

    // 0x18153e48c: sub r15, r10
    r15 = v5422;

    // 0x18153e48f: sub r15, rbx
    r15 = t106;

    // 0x18153e49c: add rax, r15
    rax = t107;

    // 0x18153e49f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3655;

    // 0x18153e4a3: add rcx, qword ptr [rbp - 0xf0]
    rcx = t108;

    // 0x18153e4aa: add rcx, qword ptr [rbp - 0x68]
    rcx = v5458;

    // 0x18153e4ae: add rcx, r11
    rcx = t109;

    // 0x18153e4b1: add rcx, r10
    rcx = v5474;

    // 0x18153e4b4: add rcx, rbx
    rcx = t110;

    // 0x18153e4b7: mov rdx, rcx
    rdx = v5490;

    // 0x18153e4c4: add rcx, rdx
    rcx = t111;

    // 0x18153e4c7: imul rax, r13
    rax = t112;

    // 0x18153e4d2: add rcx, rax
    rcx = t113;

    // 0x18153e4e7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2831;

    // 0x18153e4eb: imul rcx, rdi
    rcx = t114;

    // 0x18153e4fa: mov rbx, rsi
    rbx = v5563;

    // 0x18153e508: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4136;

    // 0x18153e50f: mov r8, r10
    r8 = v5598;

    // 0x18153e515: mov edx, dword ptr [rbp - 0xc]
    rdx = t115;

    // 0x18153e518: and edx, dword ptr [rbp - 0x10]
    rdx = t116;

    // 0x18153e51b: and edx, dword ptr [rbp - 0x40]
    rdx = t117;

    // 0x18153e522: mov r14, qword ptr [rbp - 0x48]
    r14 = v4830;

    // 0x18153e526: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4443;

    // 0x18153e52d: or r14, r11
    r14 = v5641;

    // 0x18153e530: or r8, rdx
    r8 = t118;

    // 0x18153e533: or r14, r8
    r14 = v5650;

    // 0x18153e536: or r14, qword ptr [rbp - 0x88]
    r14 = v5657;

    // 0x18153e53d: mov r9, r14
    r9 = v5664;

    // 0x18153e540: imul r9, rdi
    r9 = t119;

    // 0x18153e552: imul rsi, r9
    rsi = t120;

    // 0x18153e556: add rsi, rcx
    rsi = t121;

    // 0x18153e559: imul rdi, rdx
    rdi = t122;

    // 0x18153e55d: mov r12, qword ptr [rbp - 0x28]
    r12 = v2848;

    // 0x18153e570: and ecx, dword ptr [rbp - 0x38]
    rcx = t123;

    // 0x18153e573: add rcx, rdi
    rcx = t124;

    // 0x18153e576: imul r9, rax
    r9 = t125;

    // 0x18153e57a: add r9, rcx
    r9 = t126;

    // 0x18153e57d: or r13, qword ptr [rbp - 0xe8]
    r13 = t127;

    // 0x18153e58b: imul r9, r13
    r9 = t128;

    // 0x18153e58f: add r9, rsi
    r9 = t129;

    // 0x18153e596: mov rax, qword ptr [rbp - 0x90]
    rax = v3417;

    // 0x18153e59d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3352;

    // 0x18153e5a4: sub rax, rcx
    rax = t130;

    // 0x18153e5a7: imul rax, r13
    rax = t131;

    // 0x18153e5ab: add rax, rcx
    rax = t132;

    // 0x18153e5b5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3365;

    // 0x18153e5b9: mov rax, rsi
    rax = v5820;

    // 0x18153e5bc: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3482;

    // 0x18153e5c3: sub rax, rdx
    rax = t133;

    // 0x18153e5d8: mov rcx, rdx
    rcx = v5824;

    // 0x18153e5db: mov r13, rdx
    r13 = v5824;

    // 0x18153e5e6: add r9, rcx
    r9 = v5844;

    // 0x18153e5f9: and ecx, dword ptr [rbp - 0x100]
    rcx = t134;

    // 0x18153e5ff: add rsi, r9
    rsi = t135;

    // 0x18153e602: mov rdx, r11
    rdx = v5641;

    // 0x18153e605: mov rbx, r11
    rbx = v5641;

    // 0x18153e608: or rdx, r10
    rdx = v5598;

    // 0x18153e60b: mov r15, rcx
    r15 = v5888;

    // 0x18153e60e: or r15, rdx
    r15 = t136;

    // 0x18153e611: mov r10, r15
    r10 = v5916;

    // 0x18153e614: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4830;

    // 0x18153e618: or r10, rdi
    r10 = v5923;

    // 0x18153e61b: imul r10, rsi
    r10 = t137;

    // 0x18153e62f: sub r11, r10
    r11 = t138;

    // 0x18153e63c: add r9, r11
    r9 = t139;

    // 0x18153e63f: add rax, r13
    rax = v5842;

    // 0x18153e650: add rsi, r10
    rsi = t140;

    // 0x18153e653: mov rax, qword ptr [rbp - 0xf8]
    rax = v5744;

    // 0x18153e65a: imul r9, rax
    r9 = t141;

    // 0x18153e65e: add rsi, r9
    rsi = t142;

    // 0x18153e665: or rdx, rdi
    rdx = v5907;

    // 0x18153e668: or rdx, rax
    rdx = t143;

    // 0x18153e66b: mov rsi, rax
    rsi = v5995;

    // 0x18153e66e: or rdx, rcx
    rdx = t144;

    // 0x18153e67b: imul rax, rdx
    rax = t145;

    // 0x18153e689: add rcx, rax
    rcx = t146;

    // 0x18153e695: or r8, rbx
    r8 = v5650;

    // 0x18153e698: or r8, rsi
    r8 = t147;

    // 0x18153e69b: or r8, rdi
    r8 = v6081;

    // 0x18153e69e: or r8, qword ptr [rbp - 0x88]
    r8 = v6088;

    // 0x18153e6af: imul rax, r8
    rax = t148;

    // 0x18153e6bd: add rcx, rax
    rcx = t149;

    // 0x18153e6c0: imul rcx, qword ptr [rbp - 0x80]
    rcx = t150;

    // 0x18153e6c9: mov rax, qword ptr [rbp - 0xc0]
    rax = v2950;

    // 0x18153e6e3: mov rax, r12
    rax = v5697;

    // 0x18153e6f9: mov r11, qword ptr [rbp - 0x120]
    r11 = v3404;

    // 0x18153e700: imul rdx, r11
    rdx = t151;

    // 0x18153e704: imul r14, r11
    r14 = t152;

    // 0x18153e716: imul r10, r14
    r10 = t153;

    // 0x18153e720: mov r12, qword ptr [rbp - 0x38]
    r12 = v3430;

    // 0x18153e724: shr r12, cl
    r12 = t154;

    // 0x18153e727: add r10, rdx
    r10 = t155;

    // 0x18153e72a: imul r11, r9
    r11 = t156;

    // 0x18153e72e: add r12, r11
    r12 = t157;

    // 0x18153e731: imul r14, rax
    r14 = t158;

    // 0x18153e735: add r14, r12
    r14 = t159;

    // 0x18153e738: imul r14, rsi
    r14 = t160;

    // 0x18153e73c: add r14, r10
    r14 = t161;

    // 0x18153e743: mov r14, qword ptr [rbp - 0x130]
    r14 = v3443;

    // 0x18153e74a: mov rax, r14
    rax = v6267;

    // 0x18153e74d: mov r12, qword ptr [rbp - 0x128]
    r12 = v3469;

    // 0x18153e769: mov rdx, r12
    rdx = v6271;

    // 0x18153e774: add rcx, rdx
    rcx = v6289;

    // 0x18153e78c: lea r9, [rcx + r14]
    r9 = v6297;

    // 0x18153e790: imul r15, r9
    r15 = t162;

    // 0x18153e794: sub rdx, r15
    rdx = t163;

    // 0x18153e79c: sub r9, r15
    r9 = t164;

    // 0x18153e79f: sub r9, rdx
    r9 = v6337;

    // 0x18153e7a2: imul r9, rsi
    r9 = t165;

    // 0x18153e7a6: add rax, r12
    rax = v6271;

    // 0x18153e7b7: add rcx, r15
    rcx = t166;

    // 0x18153e7ba: add rcx, rdx
    rcx = v6371;

    // 0x18153e7bd: add rcx, r9
    rcx = t167;

    // 0x18153e7ca: imul rax, r8
    rax = t168;

    // 0x18153e7d8: add rdx, rax
    rdx = t169;

    // 0x18153e7e7: mov r11d, dword ptr [rbp - 0x10]
    r11 = t170;

    // 0x18153e7eb: and r11d, dword ptr [rbp - 0x40]
    r11 = t171;

    // 0x18153e7ef: and r11d, dword ptr [rbp - 0xc]
    r11 = t172;

    // 0x18153e7f3: mov rax, qword ptr [rbp - 0x50]
    rax = v5563;

    // 0x18153e7fa: or r11d, eax
    r11 = t173;

    // 0x18153e81c: mov rdx, r12
    rdx = v6271;

    // 0x18153e822: mov rsi, r12
    rsi = v6271;

    // 0x18153e84a: or r11d, r8d
    r11 = t173;

    // 0x18153e859: mov rax, rsi
    rax = v6593;

    // 0x18153e87d: lea r10, [rax + r14]
    r10 = v6606;

    // 0x18153e88e: add rax, r14
    rax = v6606;

    // 0x18153e898: imul r15d, r11d, 0xa69c606c
    r15 = t174;

    // 0x18153e89f: add eax, r15d
    rax = t175;

    // 0x18153e8a2: add eax, 0x4e4e43d8
    rax = t176;

    // 0x18153e8ae: imul eax, edi
    rax = t176;

    // 0x18153e8b1: lea edi, [r15 + r12]
    rdi = t177;

    // 0x18153e8b5: add edi, 0x4e4e43d8
    rdi = t178;

    // 0x18153e8bb: sub edi, eax
    rdi = t179;

    // 0x18153e8bd: sub r15d, eax
    r15 = t180;

    // 0x18153e8c0: imul r13d, r11d, 0x59639f94
    r13 = t181;

    // 0x18153e8c7: add eax, r13d
    rax = t182;

    // 0x18153e8cd: sub r15d, edi
    r15 = t180;

    // 0x18153e8d0: add eax, edi
    rax = t182;

    // 0x18153e8d2: add r15d, 0xff50f95
    r15 = t183;

    // 0x18153e8de: mov r13, rdx
    r13 = v6659;

    // 0x18153e8e9: imul edi, r11d, 0x14eef25
    rdi = t184;

    // 0x18153e8fc: mov r8, r9
    r8 = v6616;

    // 0x18153e907: mov rbx, r12
    rbx = v6271;

    // 0x18153e920: mov r14, qword ptr [rbp - 0x108]
    r14 = v2673;

    // 0x18153e927: mov r9, qword ptr [rbp - 0x30]
    r9 = v5525;

    // 0x18153e92e: mov r9, qword ptr [rbp - 0x58]
    r9 = v5766;

    // 0x18153e936: mov r9, qword ptr [rbp - 0x90]
    r9 = v5801;

    // 0x18153e941: mov r9, qword ptr [rbp - 0x60]
    r9 = v6001;

    // 0x18153e94c: mov r9, qword ptr [rbp - 0x78]
    r9 = v6059;

    // 0x18153e957: mov r9, qword ptr [rbp - 0x80]
    r9 = v6118;

    // 0x18153e962: mov r9, qword ptr [rbp - 0x28]
    r9 = v6248;

    // 0x18153e974: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6411;

    // 0x18153e97f: lea eax, [r15 + rax - 0x4e4e43d8]
    rax = t185;

    // 0x18153e998: imul eax, r11d, 0xfeb110db
    rax = t186;

    // 0x18153e99f: lea ecx, [rax + r13]
    rcx = t187;

    // 0x18153e9a3: add ecx, 0x93e93d1d
    rcx = t188;

    // 0x18153e9a9: add ecx, r8d
    rcx = t189;

    // 0x18153e9af: imul ecx, esi
    rcx = t189;

    // 0x18153e9b6: lea edx, [rax + r12]
    rdx = t190;

    // 0x18153e9ba: add edx, 0x93e93d1d
    rdx = t191;

    // 0x18153e9c0: sub edx, ecx
    rdx = t192;

    // 0x18153e9c2: sub eax, ecx
    rax = t193;

    // 0x18153e9c4: add ecx, dword ptr [rbp - 0xc]
    rcx = t194;

    // 0x18153e9cf: sub eax, edx
    rax = t193;

    // 0x18153e9d1: add ecx, edx
    rcx = t194;

    // 0x18153e9d3: add eax, 0x29a1e5f3
    rax = t195;

    // 0x18153e9de: add eax, ecx
    rax = t194;

    // 0x18153e9e0: add eax, 0x6c16c2e3
    rax = t196;

    // 0x18153e9ec: mov r9, qword ptr [rbp - 0x150]
    r9 = v3339;

    // 0x18153e9f3: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3313;

    // 0x18153ea0a: imul ecx, r11d, 0x6487555a
    rcx = t197;

    // 0x18153ea11: lea edx, [rcx + rax]
    rdx = t198;

    // 0x18153ea14: add edx, 0xec985cb0
    rdx = t199;

    // 0x18153ea1a: imul edx, esi
    rdx = t199;

    // 0x18153ea20: mov r8, qword ptr [rbp - 0x98]
    r8 = v3482;

    // 0x18153ea27: lea esi, [rcx + r8]
    rsi = t200;

    // 0x18153ea2b: add esi, 0xec985cb0
    rsi = t201;

    // 0x18153ea31: sub esi, edx
    rsi = t202;

    // 0x18153ea33: sub ecx, edx
    rcx = t203;

    // 0x18153ea35: imul edi, r11d, 0x9b78aaa6
    rdi = t204;

    // 0x18153ea3c: add edx, edi
    rdx = t205;

    // 0x18153ea42: sub ecx, esi
    rcx = t203;

    // 0x18153ea44: add edx, esi
    rdx = t205;

    // 0x18153ea46: add ecx, 0xd7c7af6c
    rcx = t206;

    // 0x18153ea4f: add ecx, edx
    rcx = t205;

    // 0x18153ea51: add ecx, 0x1367a350
    rcx = t207;

    // 0x18153ea62: imul ecx, r11d, 0x321e7773
    rcx = t208;

    // 0x18153ea69: add eax, ecx
    rax = t209;

    // 0x18153ea6b: add eax, 0xe223272b
    rax = t210;

    // 0x18153ea70: imul eax, r12d
    rax = t210;

    // 0x18153ea74: mov rdx, r8
    rdx = v7226;

    // 0x18153ea7b: add edx, ecx
    rdx = t211;

    // 0x18153ea7d: add edx, 0xe223272b
    rdx = t212;

    // 0x18153ea83: sub edx, eax
    rdx = t213;

    // 0x18153ea85: sub ecx, eax
    rcx = t214;

    // 0x18153ea87: imul esi, r11d, 0xcde1888d
    rsi = t215;

    // 0x18153ea8e: add eax, esi
    rax = t216;

    // 0x18153ea94: sub ecx, edx
    rcx = t214;

    // 0x18153ea96: add eax, edx
    rax = t216;

    // 0x18153ea98: add ecx, 0x559fe936
    rcx = t217;

    // 0x18153eaa1: add eax, ecx
    rax = t216;

    // 0x18153eaa3: add eax, 0x1ddcd8d5
    rax = t218;

    // 0x18153eaaf: imul eax, r11d, 0xbc8d7daa
    rax = t219;

    // 0x18153eab6: imul ecx, r11d, 0x43728256
    rcx = t220;

    // 0x18153eabd: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2835;

    // 0x18153eac4: lea edx, [r8 + rcx]
    rdx = t221;

    // 0x18153eac8: add edx, 0xf4397b50
    rdx = t222;

    // 0x18153ead2: sub ecx, edx
    rcx = t220;

    // 0x18153ead4: add edx, eax
    rdx = t219;

    // 0x18153ead6: add ecx, 0x2f09270e
    rcx = t223;

    // 0x18153eae2: lea eax, [rcx + rdx]
    rax = t219;

    // 0x18153eae5: add eax, 0xbc684b0
    rax = t224;

    // 0x18153eaf1: mov al, byte ptr [rbp - 4]
    rax = t225;

    // 0x18153eaf4: or al, byte ptr [rbp - 5]
    rax = t226;

    // 0x18153eaf7: or al, byte ptr [rbp - 6]
    rax = t227;

    // 0x18153eafa: and al, byte ptr [rbp - 0x18]
    rax = t228;

    // 0x18153eafd: mov ebx, eax
    rbx = t229;

    // 0x18153eb27: movzx esi, bl
    rsi = t230;

    // 0x18153eb2a: imul ecx, esi
    rcx = t231;

    // 0x18153eb2d: add ecx, edx
    rcx = t232;

    // 0x18153eb31: sub edi, ecx
    rdi = t233;

    // 0x18153eb39: add edi, ecx
    rdi = t232;

    // 0x18153eb3b: mov rcx, r8
    rcx = v7489;

    // 0x18153eb42: sub ecx, edi
    rcx = t234;

    // 0x18153eb48: mov r8, rcx
    r8 = v7681;

    // 0x18153eb4b: add ecx, edi
    rcx = t232;

    // 0x18153eb4d: neg edi
    rdi = t235;

    // 0x18153eb4f: sub edi, r8d
    rdi = t235;

    // 0x18153eb52: add edi, 0x76545699
    rdi = t236;

    // 0x18153eb5c: add edi, ecx
    rdi = t232;

    // 0x18153eb7a: imul edi, esi
    rdi = t237;

    // 0x18153eb7d: add edi, edx
    rdi = t238;

    // 0x18153eb83: sub eax, edi
    rax = t239;

    // 0x18153ebb2: sub ebx, edi
    rbx = t240;

    // 0x18153ebb7: sub r8d, edi
    r8 = t241;

    // 0x18153ebba: add edi, eax
    rdi = t238;

    // 0x18153ebbc: sub ebx, eax
    rbx = t240;

    // 0x18153ebbe: sub r8d, eax
    r8 = t241;

    // 0x18153ebc5: add edi, ebx
    rdi = t238;

    // 0x18153ebc7: sub r8d, ebx
    r8 = t241;

    // 0x18153ebce: add r8d, edi
    r8 = t238;

    // 0x18153ebfd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5621;

    // 0x18153ec01: or rdi, qword ptr [rbp - 0x70]
    rdi = t242;

    // 0x18153ec05: or rdi, qword ptr [rbp - 0x88]
    rdi = v8000;

    // 0x18153ec1e: imul r8, rdi
    r8 = t243;

    // 0x18153ec2c: imul rdi, rax
    rdi = t244;

    // 0x18153ec3a: add rax, rdi
    rax = t245;

    // 0x18153ec3d: imul rax, qword ptr [rbp - 0xd0]
    rax = v8038;

    // 0x18153ec45: sub rdi, rax
    rdi = t246;

    // 0x18153ec52: add rcx, rdi
    rcx = t247;

    // 0x18153ec5d: sub rdi, rcx
    rdi = v8050;

    // 0x18153ec6a: add rdx, rdi
    rdx = t248;

    // 0x18153ec72: sub rdi, rdx
    rdi = v8072;

    // 0x18153ec7f: add rsi, rdi
    rsi = t249;

    // 0x18153ec82: imul rsi, qword ptr [rbp - 0xe8]
    rsi = v8104;

    // 0x18153ec8a: sub rdi, rsi
    rdi = t250;

    // 0x18153ec8d: mov r10, rdi
    r10 = v8116;

    // 0x18153ec9a: add rdi, r10
    rdi = t251;

    // 0x18153ec9d: imul rdi, qword ptr [rbp - 0xa0]
    rdi = t252;

    // 0x18153eca5: add r8, r9
    r8 = t253;

    // 0x18153eca8: add r8, rax
    r8 = t254;

    // 0x18153ecab: add r8, rcx
    r8 = v8148;

    // 0x18153ecae: add r8, rdx
    r8 = v8156;

    // 0x18153ecb1: mov rax, r8
    rax = v8164;

    // 0x18153ecb4: add rax, rsi
    rax = t255;

    // 0x18153ecb7: add rax, rdi
    rax = t256;

    // 0x18153ecba: add rax, qword ptr [rbp - 0x30]
    rax = t257;

    // 0x18153ecbe: mov rcx, rax
    rcx = v8190;

    // 0x18153eccb: add rax, rcx
    rax = t258;

    // 0x18153ecce: mov r12, r14
    r12 = v6892;

    // 0x18153ecd8: pop rbp
    rbp = v2057;

    // 0x1803cf899: mov rsp, r12
    rsp = v8210;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6907;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6920;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6933;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6946;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6959;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6972;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6387;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6996;

    // 0x180185f47: mov rsi, r9
    rsi = v8266;

    // 0x180185f4a: mov rdi, rcx
    rdi = v8252;

    // 0x180185f57: mov r15, rcx
    r15 = v8252;

    // 0x180185f5a: imul r15, r14
    r15 = t259;

    // 0x180185f5e: mov r13, r15
    r13 = v8416;

    // 0x180185f61: shr r13, 0x20
    r13 = t260;

    // 0x180185f65: mov rbx, r15
    rbx = v8416;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t261;

    // 0x180185f6c: mov r12, r13
    r12 = v8422;

    // 0x180185f6f: mov ecx, ebx
    rcx = t262;

    // 0x180185f71: shr r12, cl
    r12 = t263;

    // 0x180185f74: xor r12, r15
    r12 = t264;

    // 0x180185f77: imul r12, r14
    r12 = t265;

    // 0x180185f7b: xor r12, rdi
    r12 = t266;

    // 0x180185f7e: shl rsi, 9
    rsi = t267;

    // 0x180185f82: or rsi, r8
    rsi = t268;

    // 0x180185f97: mov ecx, ebx
    rcx = t269;

    // 0x180185f99: shr r13, cl
    r13 = t270;

    // 0x180185f9c: xor r15, r13
    r15 = t271;

    // 0x180185f9f: imul r15, r14
    r15 = t272;

    // 0x180185fa3: xor r15, rdi
    r15 = t273;

    // 0x180185fb0: imul rax, r12
    rax = t274;

    // 0x180185fbb: neg rax
    rax = t275;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t276;

    // 0x180185fd7: neg rax
    rax = t277;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t278;

    // 0x180185ff3: neg rax
    rax = t279;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t280;

    // 0x18018600f: neg rax
    rax = t281;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t282;

    // 0x18018602e: xor r8, rdi
    r8 = t283;

    // 0x180186031: xor r8, rax
    r8 = t284;

    // 0x18018603e: imul rax, r12
    rax = t285;

    // 0x180186049: sub r9, rax
    r9 = t286;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t294;
    *(uint8_t*)0x7fff001fee7e = t295;
    *(uint8_t*)0x7fff001fee7d = t296;
    *(uint8_t*)0x7fff001fee7c = t297;
    *(uint8_t*)0x7fff001fee7b = t298;
    *(uint8_t*)0x7fff001fee7a = t299;
    *(uint8_t*)0x7fff001fee79 = t300;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t308;
    *(uint8_t*)0x7fff001feebe = t309;
    *(uint8_t*)0x7fff001feebd = t310;
    *(uint8_t*)0x7fff001feebc = t311;
    *(uint8_t*)0x7fff001feebb = t312;
    *(uint8_t*)0x7fff001feeba = t313;
    *(uint8_t*)0x7fff001feeb9 = t314;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t315;
    *(uint8_t*)0x7fff001feec6 = t316;
    *(uint8_t*)0x7fff001feec5 = t317;
    *(uint8_t*)0x7fff001feec4 = t318;
    *(uint8_t*)0x7fff001feec3 = t319;
    *(uint8_t*)0x7fff001feec2 = t320;
    *(uint8_t*)0x7fff001feec1 = t321;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t322;
    *(uint8_t*)0x7fff001feee6 = t323;
    *(uint8_t*)0x7fff001feee5 = t324;
    *(uint8_t*)0x7fff001feee4 = t325;
    *(uint8_t*)0x7fff001feee3 = t326;
    *(uint8_t*)0x7fff001feee2 = t327;
    *(uint8_t*)0x7fff001feee1 = t328;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t329;
    *(uint8_t*)0x7fff001feefe = t330;
    *(uint8_t*)0x7fff001feefd = t331;
    *(uint8_t*)0x7fff001feefc = t332;
    *(uint8_t*)0x7fff001feefb = t333;
    *(uint8_t*)0x7fff001feefa = t334;
    *(uint8_t*)0x7fff001feef9 = t335;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t336;
    *(uint8_t*)0x7fff001fef0e = t337;
    *(uint8_t*)0x7fff001fef0d = t338;
    *(uint8_t*)0x7fff001fef0c = t339;
    *(uint8_t*)0x7fff001fef0b = t340;
    *(uint8_t*)0x7fff001fef0a = t341;
    *(uint8_t*)0x7fff001fef09 = t342;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t343;
    *(uint8_t*)0x7fff001fef36 = t344;
    *(uint8_t*)0x7fff001fef35 = t345;
    *(uint8_t*)0x7fff001fef34 = t346;
    *(uint8_t*)0x7fff001fef33 = t347;
    *(uint8_t*)0x7fff001fef32 = t348;
    *(uint8_t*)0x7fff001fef31 = t349;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t350;
    *(uint8_t*)0x7fff001fef66 = t351;
    *(uint8_t*)0x7fff001fef65 = t352;
    *(uint8_t*)0x7fff001fef64 = t353;
    *(uint8_t*)0x7fff001fef63 = t354;
    *(uint8_t*)0x7fff001fef62 = t355;
    *(uint8_t*)0x7fff001fef61 = t356;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t357;
    *(uint8_t*)0x7fff001fef7e = t358;
    *(uint8_t*)0x7fff001fef7d = t359;
    *(uint8_t*)0x7fff001fef7c = t360;
    *(uint8_t*)0x7fff001fef7b = t361;
    *(uint8_t*)0x7fff001fef7a = t362;
    *(uint8_t*)0x7fff001fef79 = t363;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t364;
    *(uint8_t*)0x7fff001fefbe = t365;
    *(uint8_t*)0x7fff001fefbd = t366;
    *(uint8_t*)0x7fff001fefbc = t367;
    *(uint8_t*)0x7fff001fefbb = t368;
    *(uint8_t*)0x7fff001fefba = t369;
    *(uint8_t*)0x7fff001fefb9 = t370;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c9993: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b0ec13: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b0ec21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180b0ec33: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180b0ec45: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180b0ec5a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18153dbe1: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18153dc01: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x13;
    *(uint8_t*)0x7fff001fed5e = 0x72;
    *(uint8_t*)0x7fff001fed5d = 0xd8;
    *(uint8_t*)0x7fff001fed5c = 0xce;
    *(uint8_t*)0x7fff001fed5b = 0x83;
    *(uint8_t*)0x7fff001fed5a = 0x16;
    *(uint8_t*)0x7fff001fed59 = 0x5f;
    *(uint64_t*)0x7fff001fed58 = v2835;

    // 0x18153dc1d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2863;

    // 0x18153dc31: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x18153dc5f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x93f0b69cf5306cde;

    // 0x18153dc69: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2950;

    // 0x18153dce8: cmp r8, rcx
    *(bytes<0>*)<sym> = t371;

    // 0x18153dcee: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = t372;

    // 0x18153dcf5: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = t373;
    *(uint8_t*)0x7fff001fee2b = t373;

    // 0x18153dd09: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t374;
    *(uint8_t*)0x7fff001fedde = t375;
    *(uint8_t*)0x7fff001feddd = t376;
    *(uint8_t*)0x7fff001feddc = t377;
    *(uint8_t*)0x7fff001feddb = t378;
    *(uint8_t*)0x7fff001fedda = t379;
    *(uint8_t*)0x7fff001fedd9 = t380;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x18153dd3b: cmp r10, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x18153dd41: mov dword ptr [rbp - 0xc], ebx
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint32_t*)0x7fff001fee24 = t383;

    // 0x18153dd47: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t384;
    *(uint8_t*)0x7fff001fee2a = t384;

    // 0x18153dd85: cmp r10, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x18153dd90: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x4d;
    *(uint8_t*)0x7fff001fed46 = 0x8e;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x20;
    *(uint8_t*)0x7fff001fed43 = 0xa8;
    *(uint8_t*)0x7fff001fed42 = 0x2e;
    *(uint8_t*)0x7fff001fed41 = 0x80;
    *(uint64_t*)0x7fff001fed40 = v3313;

    // 0x18153dd9c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t386;
    *(uint8_t*)0x7fff001fedc6 = t387;
    *(uint8_t*)0x7fff001fedc5 = t388;
    *(uint8_t*)0x7fff001fedc4 = t389;
    *(uint8_t*)0x7fff001fedc3 = t390;
    *(uint8_t*)0x7fff001fedc2 = t391;
    *(uint8_t*)0x7fff001fedc1 = t392;
    *(uint64_t*)0x7fff001fedc0 = v3326;

    // 0x18153dda5: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v3339;

    // 0x18153ddb1: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t393;
    *(uint8_t*)0x7fff001fed26 = t394;
    *(uint8_t*)0x7fff001fed25 = t395;
    *(uint8_t*)0x7fff001fed24 = t396;
    *(uint8_t*)0x7fff001fed23 = t397;
    *(uint8_t*)0x7fff001fed22 = t398;
    *(uint8_t*)0x7fff001fed21 = t399;
    *(uint64_t*)0x7fff001fed20 = v3352;

    // 0x18153ddc0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t400;
    *(uint8_t*)0x7fff001fedd6 = t401;
    *(uint8_t*)0x7fff001fedd5 = t402;
    *(uint8_t*)0x7fff001fedd4 = t403;
    *(uint8_t*)0x7fff001fedd3 = t404;
    *(uint8_t*)0x7fff001fedd2 = t405;
    *(uint8_t*)0x7fff001fedd1 = t406;
    *(uint64_t*)0x7fff001fedd0 = v3365;

    // 0x18153ddcc: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3378;

    // 0x18153ddd8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t407;
    *(uint8_t*)0x7fff001fedb6 = t408;
    *(uint8_t*)0x7fff001fedb5 = t409;
    *(uint8_t*)0x7fff001fedb4 = t410;
    *(uint8_t*)0x7fff001fedb3 = t411;
    *(uint8_t*)0x7fff001fedb2 = t412;
    *(uint8_t*)0x7fff001fedb1 = t413;
    *(uint64_t*)0x7fff001fedb0 = v3391;

    // 0x18153dde4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t414;
    *(uint8_t*)0x7fff001fed16 = t415;
    *(uint8_t*)0x7fff001fed15 = t416;
    *(uint8_t*)0x7fff001fed14 = t417;
    *(uint8_t*)0x7fff001fed13 = t418;
    *(uint8_t*)0x7fff001fed12 = t419;
    *(uint8_t*)0x7fff001fed11 = t420;
    *(uint64_t*)0x7fff001fed10 = v3404;

    // 0x18153ddf3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t421;
    *(uint8_t*)0x7fff001feda6 = t422;
    *(uint8_t*)0x7fff001feda5 = t423;
    *(uint8_t*)0x7fff001feda4 = t424;
    *(uint8_t*)0x7fff001feda3 = t425;
    *(uint8_t*)0x7fff001feda2 = t426;
    *(uint8_t*)0x7fff001feda1 = t427;
    *(uint64_t*)0x7fff001feda0 = v3417;

    // 0x18153de02: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t428;
    *(uint8_t*)0x7fff001fedfe = t429;
    *(uint8_t*)0x7fff001fedfd = t430;
    *(uint8_t*)0x7fff001fedfc = t431;
    *(uint8_t*)0x7fff001fedfb = t432;
    *(uint8_t*)0x7fff001fedfa = t433;
    *(uint8_t*)0x7fff001fedf9 = t434;
    *(uint64_t*)0x7fff001fedf8 = v3430;

    // 0x18153de0e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3443;

    // 0x18153de1d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3456;

    // 0x18153de2c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x90;
    *(uint8_t*)0x7fff001fed0e = 0xb2;
    *(uint8_t*)0x7fff001fed0d = 0x85;
    *(uint8_t*)0x7fff001fed0c = 0x90;
    *(uint8_t*)0x7fff001fed0b = 0x1b;
    *(uint8_t*)0x7fff001fed0a = 0x71;
    *(uint8_t*)0x7fff001fed09 = 0xe0;
    *(uint64_t*)0x7fff001fed08 = v3469;

    // 0x18153de3b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xd3;
    *(uint8_t*)0x7fff001fed9e = 0xf3;
    *(uint8_t*)0x7fff001fed9d = 0xba;
    *(uint8_t*)0x7fff001fed9c = 0xdc;
    *(uint8_t*)0x7fff001fed9b = 0xc;
    *(uint8_t*)0x7fff001fed9a = 0xf8;
    *(uint8_t*)0x7fff001fed99 = 0x6f;
    *(uint64_t*)0x7fff001fed98 = v3482;

    // 0x18153de4a: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedf0 = t435;

    // 0x18153de51: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = t436;
    *(uint8_t*)0x7fff001fee2c = t436;

    // 0x18153deb0: movzx r13d, bl
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x18153deb4: mov dword ptr [rbp - 0x18], r15d
    *(uint8_t*)0x7fff001fee1b = 0x2;
    *(uint8_t*)0x7fff001fee1a = 0xc;
    *(uint8_t*)0x7fff001fee19 = 0x59;
    *(uint8_t*)0x7fff001fee18 = 0x7e;
    *(uint32_t*)0x7fff001fee18 = 0x20c597e;

    // 0x18153deb8: and r13d, r15d
    *(bytes<0>*)<sym> = t439;

    // 0x18153dec8: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t440;
    *(uint8_t*)0x7fff001fed36 = t441;
    *(uint8_t*)0x7fff001fed35 = t442;
    *(uint8_t*)0x7fff001fed34 = t443;
    *(uint8_t*)0x7fff001fed33 = t444;
    *(uint8_t*)0x7fff001fed32 = t445;
    *(uint8_t*)0x7fff001fed31 = t446;
    *(uint64_t*)0x7fff001fed30 = v3633;

    // 0x18153ded3: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t447;
    *(uint8_t*)0x7fff001fee06 = t448;
    *(uint8_t*)0x7fff001fee05 = t449;
    *(uint8_t*)0x7fff001fee04 = t450;
    *(uint8_t*)0x7fff001fee03 = t451;
    *(uint8_t*)0x7fff001fee02 = t452;
    *(uint8_t*)0x7fff001fee01 = t453;
    *(uint64_t*)0x7fff001fee00 = v3655;

    // 0x18153dee6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153deef: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18153df33: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153df39: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x18153df3f: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18153df7c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153df87: mov dword ptr [rbp - 0xb8], ebx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x1;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x18153df8d: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18153dfbc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3936;

    // 0x18153dfd0: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0xdd;
    *(uint8_t*)0x7fff001fecee = 0x7a;
    *(uint8_t*)0x7fff001feced = 0x88;
    *(uint8_t*)0x7fff001fecec = 0x82;
    *(uint8_t*)0x7fff001feceb = 0x78;
    *(uint8_t*)0x7fff001fecea = 0x1c;
    *(uint8_t*)0x7fff001fece9 = 0xce;
    *(uint64_t*)0x7fff001fece8 = v3965;

    // 0x18153e061: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4117;

    // 0x18153e073: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4136;

    // 0x18153e09d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3d96c12de53f1a07;

    // 0x18153e0a5: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18153e0ec: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6219f0e738a02bb0;

    // 0x18153e0f4: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x18153e138: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2f117ef563d6c226;

    // 0x18153e170: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4443;

    // 0x18153e181: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xf4;
    *(uint8_t*)0x7fff001fecf6 = 0xca;
    *(uint8_t*)0x7fff001fecf5 = 0x53;
    *(uint8_t*)0x7fff001fecf4 = 0x14;
    *(uint8_t*)0x7fff001fecf3 = 0x9d;
    *(uint8_t*)0x7fff001fecf2 = 0xb5;
    *(uint8_t*)0x7fff001fecf1 = 0x2d;
    *(uint64_t*)0x7fff001fecf0 = v4472;

    // 0x18153e207: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x652c379e8fb88a9a;

    // 0x18153e250: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfc617761a223af42;

    // 0x18153e256: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18153e298: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcf8e1832fbdbe03c;

    // 0x18153e2a3: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x18153e2b0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4830;

    // 0x18153e2e3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xad;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xa4;
    *(uint8_t*)0x7fff001fed1c = 0x7f;
    *(uint8_t*)0x7fff001fed1b = 0x39;
    *(uint8_t*)0x7fff001fed1a = 0xdc;
    *(uint8_t*)0x7fff001fed19 = 0xc2;
    *(uint64_t*)0x7fff001fed18 = v4901;

    // 0x18153e2f1: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t454;
    *(uint8_t*)0x7fff001fede6 = t455;
    *(uint8_t*)0x7fff001fede5 = t456;
    *(uint8_t*)0x7fff001fede4 = t457;
    *(uint8_t*)0x7fff001fede3 = t458;
    *(uint8_t*)0x7fff001fede2 = t459;
    *(uint8_t*)0x7fff001fede1 = t460;
    *(uint64_t*)0x7fff001fede0 = v4172;

    // 0x18153e31c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x237fd46ae0f333ee;

    // 0x18153e322: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4983;

    // 0x18153e362: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x18153e440: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5309;

    // 0x18153e475: and r13d, edx
    *(bytes<0>*)<sym> = t461;

    // 0x18153e4cb: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t462;
    *(uint8_t*)0x7fff001fed96 = t463;
    *(uint8_t*)0x7fff001fed95 = t464;
    *(uint8_t*)0x7fff001fed94 = t465;
    *(uint8_t*)0x7fff001fed93 = t466;
    *(uint8_t*)0x7fff001fed92 = t467;
    *(uint8_t*)0x7fff001fed91 = t468;
    *(uint64_t*)0x7fff001fed90 = v5381;

    // 0x18153e4d5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t469;
    *(uint8_t*)0x7fff001fee06 = t470;
    *(uint8_t*)0x7fff001fee05 = t471;
    *(uint8_t*)0x7fff001fee04 = t472;
    *(uint8_t*)0x7fff001fee03 = t473;
    *(uint8_t*)0x7fff001fee02 = t474;
    *(uint8_t*)0x7fff001fee01 = t475;
    *(uint64_t*)0x7fff001fee00 = v5525;

    // 0x18153e4fd: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5563;

    // 0x18153e504: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5580;

    // 0x18153e515: mov edx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t383;

    // 0x18153e518: and edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t476;

    // 0x18153e51b: and edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t477;

    // 0x18153e51e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t478;
    *(uint8_t*)0x7fff001fedce = t479;
    *(uint8_t*)0x7fff001fedcd = t480;
    *(uint8_t*)0x7fff001fedcc = t481;
    *(uint8_t*)0x7fff001fedcb = t482;
    *(uint8_t*)0x7fff001fedca = t483;
    *(uint8_t*)0x7fff001fedc9 = t484;
    *(uint64_t*)0x7fff001fedc8 = v5621;

    // 0x18153e570: and ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t485;

    // 0x18153e584: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t486;
    *(uint8_t*)0x7fff001fed3e = t487;
    *(uint8_t*)0x7fff001fed3d = t488;
    *(uint8_t*)0x7fff001fed3c = t489;
    *(uint8_t*)0x7fff001fed3b = t490;
    *(uint8_t*)0x7fff001fed3a = t491;
    *(uint8_t*)0x7fff001fed39 = t492;
    *(uint64_t*)0x7fff001fed38 = v5744;

    // 0x18153e592: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t493;
    *(uint8_t*)0x7fff001fedde = t494;
    *(uint8_t*)0x7fff001feddd = t495;
    *(uint8_t*)0x7fff001feddc = t496;
    *(uint8_t*)0x7fff001feddb = t497;
    *(uint8_t*)0x7fff001fedda = t498;
    *(uint8_t*)0x7fff001fedd9 = t499;
    *(uint64_t*)0x7fff001fedd8 = v5766;

    // 0x18153e5ae: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t500;
    *(uint8_t*)0x7fff001feda6 = t501;
    *(uint8_t*)0x7fff001feda5 = t502;
    *(uint8_t*)0x7fff001feda4 = t503;
    *(uint8_t*)0x7fff001feda3 = t504;
    *(uint8_t*)0x7fff001feda2 = t505;
    *(uint8_t*)0x7fff001feda1 = t506;
    *(uint64_t*)0x7fff001feda0 = v5801;

    // 0x18153e5f9: and ecx, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t507;

    // 0x18153e661: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t508;
    *(uint8_t*)0x7fff001fedd6 = t509;
    *(uint8_t*)0x7fff001fedd5 = t510;
    *(uint8_t*)0x7fff001fedd4 = t511;
    *(uint8_t*)0x7fff001fedd3 = t512;
    *(uint8_t*)0x7fff001fedd2 = t513;
    *(uint8_t*)0x7fff001fedd1 = t514;
    *(uint64_t*)0x7fff001fedd0 = v6001;

    // 0x18153e691: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6059;

    // 0x18153e6c5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t515;
    *(uint8_t*)0x7fff001fedb6 = t516;
    *(uint8_t*)0x7fff001fedb5 = t517;
    *(uint8_t*)0x7fff001fedb4 = t518;
    *(uint8_t*)0x7fff001fedb3 = t519;
    *(uint8_t*)0x7fff001fedb2 = t520;
    *(uint8_t*)0x7fff001fedb1 = t521;
    *(uint64_t*)0x7fff001fedb0 = v6118;

    // 0x18153e73f: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t522;
    *(uint8_t*)0x7fff001fee0e = t523;
    *(uint8_t*)0x7fff001fee0d = t524;
    *(uint8_t*)0x7fff001fee0c = t525;
    *(uint8_t*)0x7fff001fee0b = t526;
    *(uint8_t*)0x7fff001fee0a = t527;
    *(uint8_t*)0x7fff001fee09 = t528;
    *(uint64_t*)0x7fff001fee08 = v6248;

    // 0x18153e7e3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6411;

    // 0x18153e7e7: mov r11d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t372;

    // 0x18153e7eb: and r11d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t529;

    // 0x18153e7ef: and r11d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t530;

    // 0x18153e7fa: or r11d, eax
    *(bytes<0>*)<sym> = t531;

    // 0x18153e814: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18153e839: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x18153e847: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x18153e851: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0xc0;
    *(uint8_t*)0x7fff001fedf2 = 0xe9;
    *(uint8_t*)0x7fff001fedf1 = 0xe;
    *(uint64_t*)0x7fff001fedf0 = v6578;

    // 0x18153e898: imul r15d, r11d, 0xa69c606c
    *(bytes<0>*)<sym> = t532;

    // 0x18153e89f: add eax, r15d
    *(bytes<0>*)<sym> = t533;

    // 0x18153e8a2: add eax, 0x4e4e43d8
    *(bytes<0>*)<sym> = t534;

    // 0x18153e8ab: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x18153e8b1: lea edi, [r15 + r12]
    *(bytes<0>*)<sym> = t535;

    // 0x18153e8b5: add edi, 0x4e4e43d8
    *(bytes<0>*)<sym> = t536;

    // 0x18153e8bb: sub edi, eax
    *(bytes<0>*)<sym> = t537;

    // 0x18153e8bd: sub r15d, eax
    *(bytes<0>*)<sym> = t538;

    // 0x18153e8c0: imul r13d, r11d, 0x59639f94
    *(bytes<0>*)<sym> = t539;

    // 0x18153e8c7: add eax, r13d
    *(bytes<0>*)<sym> = t540;

    // 0x18153e8d2: add r15d, 0xff50f95
    *(bytes<0>*)<sym> = t541;

    // 0x18153e8e9: imul edi, r11d, 0x14eef25
    *(bytes<0>*)<sym> = t542;

    // 0x18153e8f0: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = t543;
    *(uint8_t*)0x7fff001fee26 = t544;
    *(uint8_t*)0x7fff001fee25 = t545;
    *(uint8_t*)0x7fff001fee24 = t546;
    *(uint32_t*)0x7fff001fee24 = v6795;

    // 0x18153e8f5: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153e911: cmp r9, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0xd378540000000;

    // 0x18153e91d: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x1e;

    // 0x18153e92b: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = t547;
    *(uint8_t*)0x7fff001fee46 = t548;
    *(uint8_t*)0x7fff001fee45 = t549;
    *(uint8_t*)0x7fff001fee44 = t550;
    *(uint8_t*)0x7fff001fee43 = t551;
    *(uint8_t*)0x7fff001fee42 = t552;
    *(uint8_t*)0x7fff001fee41 = t553;
    *(uint64_t*)0x7fff001fee40 = v6894;

    // 0x18153e932: mov qword ptr [r14 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t554;
    *(uint8_t*)0x7fff001fee7e = t555;
    *(uint8_t*)0x7fff001fee7d = t556;
    *(uint8_t*)0x7fff001fee7c = t557;
    *(uint8_t*)0x7fff001fee7b = t558;
    *(uint8_t*)0x7fff001fee7a = t559;
    *(uint8_t*)0x7fff001fee79 = t560;
    *(uint64_t*)0x7fff001fee78 = v6907;

    // 0x18153e93d: mov qword ptr [r14 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t561;
    *(uint8_t*)0x7fff001feebe = t562;
    *(uint8_t*)0x7fff001feebd = t563;
    *(uint8_t*)0x7fff001feebc = t564;
    *(uint8_t*)0x7fff001feebb = t565;
    *(uint8_t*)0x7fff001feeba = t566;
    *(uint8_t*)0x7fff001feeb9 = t567;
    *(uint64_t*)0x7fff001feeb8 = v6920;

    // 0x18153e945: mov qword ptr [r14 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t568;
    *(uint8_t*)0x7fff001feec6 = t569;
    *(uint8_t*)0x7fff001feec5 = t570;
    *(uint8_t*)0x7fff001feec4 = t571;
    *(uint8_t*)0x7fff001feec3 = t572;
    *(uint8_t*)0x7fff001feec2 = t573;
    *(uint8_t*)0x7fff001feec1 = t574;
    *(uint64_t*)0x7fff001feec0 = v6933;

    // 0x18153e950: mov qword ptr [r14 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6946;

    // 0x18153e95b: mov qword ptr [r14 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t575;
    *(uint8_t*)0x7fff001feefe = t576;
    *(uint8_t*)0x7fff001feefd = t577;
    *(uint8_t*)0x7fff001feefc = t578;
    *(uint8_t*)0x7fff001feefb = t579;
    *(uint8_t*)0x7fff001feefa = t580;
    *(uint8_t*)0x7fff001feef9 = t581;
    *(uint64_t*)0x7fff001feef8 = v6959;

    // 0x18153e966: mov qword ptr [r14 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t582;
    *(uint8_t*)0x7fff001fef0e = t583;
    *(uint8_t*)0x7fff001fef0d = t584;
    *(uint8_t*)0x7fff001fef0c = t585;
    *(uint8_t*)0x7fff001fef0b = t586;
    *(uint8_t*)0x7fff001fef0a = t587;
    *(uint8_t*)0x7fff001fef09 = t588;
    *(uint64_t*)0x7fff001fef08 = v6972;

    // 0x18153e96d: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v6387;

    // 0x18153e978: mov qword ptr [r14 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v6996;

    // 0x18153e97f: lea eax, [r15 + rax - 0x4e4e43d8]
    *(bytes<0>*)<sym> = t596;

    // 0x18153e987: mov dword ptr [r14 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t597;
    *(uint8_t*)0x7fff001fefda = t598;
    *(uint8_t*)0x7fff001fefd9 = t599;
    *(uint32_t*)0x7fff001fefd8 = v7009;

    // 0x18153e998: imul eax, r11d, 0xfeb110db
    *(bytes<0>*)<sym> = t600;

    // 0x18153e99f: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t601;

    // 0x18153e9a3: add ecx, 0x93e93d1d
    *(bytes<0>*)<sym> = t602;

    // 0x18153e9a9: add ecx, r8d
    *(bytes<0>*)<sym> = t603;

    // 0x18153e9b6: lea edx, [rax + r12]
    *(bytes<0>*)<sym> = t604;

    // 0x18153e9ba: add edx, 0x93e93d1d
    *(bytes<0>*)<sym> = t605;

    // 0x18153e9c0: sub edx, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x18153e9c2: sub eax, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x18153e9c4: add ecx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t608;

    // 0x18153e9d3: add eax, 0x29a1e5f3
    *(bytes<0>*)<sym> = t609;

    // 0x18153e9e0: add eax, 0x6c16c2e3
    *(bytes<0>*)<sym> = t610;

    // 0x18153e9e5: mov dword ptr [r14 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t611;
    *(uint8_t*)0x7fff001fefde = t612;
    *(uint8_t*)0x7fff001fefdd = t613;
    *(uint8_t*)0x7fff001fefdc = t614;
    *(uint32_t*)0x7fff001fefdc = v7165;

    // 0x18153ea0a: imul ecx, r11d, 0x6487555a
    *(bytes<0>*)<sym> = t615;

    // 0x18153ea11: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t616;

    // 0x18153ea14: add edx, 0xec985cb0
    *(bytes<0>*)<sym> = t617;

    // 0x18153ea27: lea esi, [rcx + r8]
    *(bytes<0>*)<sym> = t618;

    // 0x18153ea2b: add esi, 0xec985cb0
    *(bytes<0>*)<sym> = t619;

    // 0x18153ea31: sub esi, edx
    *(bytes<0>*)<sym> = t620;

    // 0x18153ea33: sub ecx, edx
    *(bytes<0>*)<sym> = t621;

    // 0x18153ea35: imul edi, r11d, 0x9b78aaa6
    *(bytes<0>*)<sym> = t622;

    // 0x18153ea3c: add edx, edi
    *(bytes<0>*)<sym> = t623;

    // 0x18153ea46: add ecx, 0xd7c7af6c
    *(bytes<0>*)<sym> = t624;

    // 0x18153ea51: add ecx, 0x1367a350
    *(bytes<0>*)<sym> = t625;

    // 0x18153ea57: mov dword ptr [r14 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = t626;
    *(uint8_t*)0x7fff001fefe2 = t627;
    *(uint8_t*)0x7fff001fefe1 = t628;
    *(uint32_t*)0x7fff001fefe0 = v7313;

    // 0x18153ea62: imul ecx, r11d, 0x321e7773
    *(bytes<0>*)<sym> = t629;

    // 0x18153ea69: add eax, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x18153ea6b: add eax, 0xe223272b
    *(bytes<0>*)<sym> = t631;

    // 0x18153ea7b: add edx, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x18153ea7d: add edx, 0xe223272b
    *(bytes<0>*)<sym> = t633;

    // 0x18153ea83: sub edx, eax
    *(bytes<0>*)<sym> = t634;

    // 0x18153ea85: sub ecx, eax
    *(bytes<0>*)<sym> = t635;

    // 0x18153ea87: imul esi, r11d, 0xcde1888d
    *(bytes<0>*)<sym> = t636;

    // 0x18153ea8e: add eax, esi
    *(bytes<0>*)<sym> = t637;

    // 0x18153ea98: add ecx, 0x559fe936
    *(bytes<0>*)<sym> = t638;

    // 0x18153eaa3: add eax, 0x1ddcd8d5
    *(bytes<0>*)<sym> = t639;

    // 0x18153eaa8: mov dword ptr [r14 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = t640;
    *(uint8_t*)0x7fff001fefe6 = t641;
    *(uint8_t*)0x7fff001fefe5 = t642;
    *(uint8_t*)0x7fff001fefe4 = t643;
    *(uint32_t*)0x7fff001fefe4 = v7463;

    // 0x18153eaaf: imul eax, r11d, 0xbc8d7daa
    *(bytes<0>*)<sym> = t644;

    // 0x18153eab6: imul ecx, r11d, 0x43728256
    *(bytes<0>*)<sym> = t645;

    // 0x18153eac4: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t646;

    // 0x18153eac8: add edx, 0xf4397b50
    *(bytes<0>*)<sym> = t647;

    // 0x18153ead6: add ecx, 0x2f09270e
    *(bytes<0>*)<sym> = t648;

    // 0x18153eae5: add eax, 0xbc684b0
    *(bytes<0>*)<sym> = t649;

    // 0x18153eaea: mov dword ptr [r14 + 0x1a8], eax
    *(uint8_t*)0x7fff001fefeb = t650;
    *(uint8_t*)0x7fff001fefea = t651;
    *(uint8_t*)0x7fff001fefe9 = t652;
    *(uint32_t*)0x7fff001fefe8 = v7540;

    // 0x18153eafd: mov ebx, eax
    *(bytes<0>*)<sym> = t653;

    // 0x18153eb27: movzx esi, bl
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t655;

    // 0x18153eb2a: imul ecx, esi
    *(bytes<0>*)<sym> = t656;

    // 0x18153eb2d: add ecx, edx
    *(bytes<0>*)<sym> = t657;

    // 0x18153eb31: sub edi, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x18153eb42: sub ecx, edi
    *(bytes<0>*)<sym> = t659;

    // 0x18153eb4d: neg edi
    *(bytes<0>*)<sym> = t660;

    // 0x18153eb52: add edi, 0x76545699
    *(bytes<0>*)<sym> = t661;

    // 0x18153eb5e: mov dword ptr [r14 + 0x1ac], edi
    *(uint8_t*)0x7fff001fefef = t662;
    *(uint8_t*)0x7fff001fefee = t663;
    *(uint8_t*)0x7fff001fefed = t664;
    *(uint8_t*)0x7fff001fefec = t665;
    *(uint32_t*)0x7fff001fefec = v7629;

    // 0x18153eb7a: imul edi, esi
    *(bytes<0>*)<sym> = t666;

    // 0x18153eb7d: add edi, edx
    *(bytes<0>*)<sym> = t667;

    // 0x18153eb83: sub eax, edi
    *(bytes<0>*)<sym> = t668;

    // 0x18153ebb2: sub ebx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x18153ebb7: sub r8d, edi
    *(bytes<0>*)<sym> = t670;

    // 0x18153ebd1: mov dword ptr [r14 + 0x1b0], r8d
    *(uint8_t*)0x7fff001feff3 = t671;
    *(uint8_t*)0x7fff001feff2 = t672;
    *(uint8_t*)0x7fff001feff1 = t673;
    *(uint32_t*)0x7fff001feff0 = v7772;

    // 0x18153ebf6: mov dword ptr [r14 + 0x1b4], esi
    *(uint32_t*)0x7fff001feff4 = 0xf17fc31;

    // 0x1803cf89c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x1803cf8a1;

    // 0x1803cf8a9: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x1803cf8ae;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t674;
    *(uint8_t*)0x7fff001feff6 = t675;
    *(uint8_t*)0x7fff001feff5 = t676;
    *(uint8_t*)0x7fff001feff4 = t677;
    *(uint8_t*)0x7fff001feff3 = t678;
    *(uint8_t*)0x7fff001feff2 = t679;
    *(uint8_t*)0x7fff001feff1 = t680;
    *(uint64_t*)0x7fff001feff0 = v8260;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t681;
    *(uint8_t*)0x7fff001fefee = t682;
    *(uint8_t*)0x7fff001fefed = t683;
    *(uint8_t*)0x7fff001fefec = t684;
    *(uint8_t*)0x7fff001fefeb = t685;
    *(uint8_t*)0x7fff001fefea = t686;
    *(uint8_t*)0x7fff001fefe9 = t687;
    *(uint64_t*)0x7fff001fefe8 = v8264;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t688;
    *(uint8_t*)0x7fff001fefe6 = t689;
    *(uint8_t*)0x7fff001fefe5 = t690;
    *(uint8_t*)0x7fff001fefe4 = t691;
    *(uint8_t*)0x7fff001fefe3 = t692;
    *(uint8_t*)0x7fff001fefe2 = t693;
    *(uint8_t*)0x7fff001fefe1 = t694;
    *(uint64_t*)0x7fff001fefe0 = v8284;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8274;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t695;
    *(uint8_t*)0x7fff001fefd6 = t696;
    *(uint8_t*)0x7fff001fefd5 = t697;
    *(uint8_t*)0x7fff001fefd4 = t698;
    *(uint8_t*)0x7fff001fefd3 = t699;
    *(uint8_t*)0x7fff001fefd2 = t700;
    *(uint8_t*)0x7fff001fefd1 = t701;
    *(uint64_t*)0x7fff001fefd0 = v8280;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t702;
    *(uint8_t*)0x7fff001fefce = t703;
    *(uint8_t*)0x7fff001fefcd = t704;
    *(uint8_t*)0x7fff001fefcc = t705;
    *(uint8_t*)0x7fff001fefcb = t706;
    *(uint8_t*)0x7fff001fefca = t707;
    *(uint8_t*)0x7fff001fefc9 = t708;
    *(uint64_t*)0x7fff001fefc8 = v8238;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t709;
    *(uint8_t*)0x7fff001fefc6 = t710;
    *(uint8_t*)0x7fff001fefc5 = t711;
    *(uint8_t*)0x7fff001fefc4 = t712;
    *(uint8_t*)0x7fff001fefc3 = t713;
    *(uint8_t*)0x7fff001fefc2 = t714;
    *(uint8_t*)0x7fff001fefc1 = t715;
    *(uint64_t*)0x7fff001fefc0 = v8272;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t716;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t716;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;
```
