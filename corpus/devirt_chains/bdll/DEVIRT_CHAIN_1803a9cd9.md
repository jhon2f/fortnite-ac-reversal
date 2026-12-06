# Devirtualized pseudocode — chain bdll_1803a9cd9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a9cd9` |
| seed | `0x4929d3a984fbd21d` |
| insns_emulated | `10000` |
| expected_insns | `1410` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a580b8ec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1373 |
| raw mem_writes | 18539 |
| stmts after lifting | 19912 |
| constant-only writes before fold | 18549 |
| constant-only writes after fold  | 18549 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 17963 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a580b8ee
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2895)
    t2 = (v3021 - v2895)
    t3 = (v3066 ^ v3064)
    t4 = (v3068 * v3064)
    t5 = (v3079 >> 0x3c)
    t6 = (v3088 >> 0x20)
    t7 = (v3090 >> (zext<64>(extract<7:0>(v3081)) & 0x3f))
    t8 = (v3106 ^ v3104)
    t9 = (v3108 * v3104)
   t10 = (v3119 >> 0x3c)
   t11 = (v3128 >> 0x20)
   t12 = (v3130 >> (zext<64>(extract<7:0>(v3121)) & 0x3f))
   t13 = (v3097 ^ v3075)
   t14 = (v3144 * v3064)
   t15 = (v3137 ^ v3115)
   t16 = (v3155 * v3104)
   t17 = (v3168 ^ v3166)
   t18 = (v3170 * v3166)
   t19 = (v3181 >> 0x3c)
   t20 = (v3190 >> 0x20)
   t21 = (v3192 >> (zext<64>(extract<7:0>(v3183)) & 0x3f))
   t22 = (v3199 ^ v3177)
   t23 = (v3206 * v3166)
   t24 = (v3151 ^ v3162)
   t25 = (v3239 + v3221)
   t26 = (v3213 ^ v3162)
   t27 = (v3256 ^ v3249)
   t28 = concat(0x0, ((v3270 == 0) ? 0x1 : 0x0))
   t29 = (v3287 ^ v3285)
   t30 = (v3289 * v3285)
   t31 = (v3300 >> 0x3c)
   t32 = (v3309 >> 0x20)
   t33 = (v3311 >> (zext<64>(extract<7:0>(v3302)) & 0x3f))
   t34 = (v3318 ^ v3296)
   t35 = (v3325 * v3285)
   t36 = (v3332 ^ v3162)
   t37 = (v3343 ^ v3336)
   t38 = concat(0x0, ((v3357 == 0) ? 0x1 : 0x0))
   t39 = (v3352 | v3265)
   t40 = concat(0x0, ((v3384 == 1) ? 0x1 : 0x0))
   t41 = (v3062 ^ v3388)
   t42 = (v3390 * v3388)
   t43 = (v3401 >> 0x3c)
   t44 = (v3410 >> 0x20)
   t45 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
   t46 = (v3419 ^ v3397)
   t47 = (v3426 * v3388)
   t48 = (v3433 ^ v3162)
   t49 = concat(0x0, ((v3459 == 0) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v3459 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3478)
   t52 = (v3241 * v3479)
   t53 = (v3521 - v3497)
   t54 = (v3739 - v3535)
   t55 = (v3945 - v3535)
   t56 = (v3989 ^ v3987)
   t57 = (v3991 * v3987)
   t58 = (v4002 >> 0x3c)
   t59 = (v4011 >> 0x20)
   t60 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t61 = (v4027 + v3977)
   t62 = (v4020 ^ v3998)
   t63 = (v4037 * v3987)
   t64 = (v4050 ^ v4048)
   t65 = (v4052 * v4048)
   t66 = (v4063 >> 0x3c)
   t67 = (v4072 >> 0x20)
   t68 = (v4074 >> (zext<64>(extract<7:0>(v4065)) & 0x3f))
   t69 = (v4081 ^ v4059)
   t70 = (v4088 * v4048)
   t71 = (v4044 ^ v4095)
   t72 = (v4106 ^ v4099)
   t73 = (v4117 ^ v4115)
   t74 = (v4119 * v4115)
   t75 = (v4130 >> 0x3c)
   t76 = (v4139 >> 0x20)
   t77 = (v4141 >> (zext<64>(extract<7:0>(v4132)) & 0x3f))
   t78 = (v4148 ^ v4126)
   t79 = (v4155 * v4115)
   t80 = (v4162 ^ v4095)
   t81 = (v4184 ^ v4166)
   t82 = (v4247 - v4234)
   t83 = (v4186 | v4108)
   t84 = concat(extract<63:8>(v4108), ((v4290 == 1) ? 0x1 : 0x0))
   t85 = (v4296 ^ v4294)
   t86 = (v4300 * v4294)
   t87 = (v4311 >> 0x3c)
   t88 = (v4320 >> 0x20)
   t89 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t90 = (v4329 ^ v4307)
   t91 = (v4336 * v4294)
   t92 = concat(extract<63:8>(v4108), 0x0)
   t93 = (v4343 ^ v4095)
   t94 = concat(0x0, ((v4371 == 1) ? 0x1 : 0x0))
   t95 = (v4463 | v3272)
   t96 = (v4465 | v4503)
   t97 = (v4526 * v4519)
   t98 = (v4532 + v4528)
   t99 = (v4534 * v2050)
  t100 = (v4758 + v3221)
  t101 = (v4766 * v4792)
  t102 = (v4798 - v4794)
  t103 = (v4837 * v4792)
  t104 = (v4843 + v4839)
  t105 = (v4891 ^ v4889)
  t106 = (v4893 * v4889)
  t107 = (v4904 >> 0x3c)
  t108 = (v4913 >> 0x20)
  t109 = (v4915 >> (zext<64>(extract<7:0>(v4906)) & 0x3f))
  t110 = (v4947 - v4870)
  t111 = (v4975 + v4967)
  t112 = (v5000 + v5008)
  t113 = (v5010 + 0x3c391)
  t114 = (v4922 ^ v4900)
  t115 = (v5035 * v4889)
  t116 = (v5042 ^ v4095)
  t117 = (v5053 + v5046)
  t118 = (v5046 - v5080)
  t119 = (v5116 + v5108)
  t120 = (v5148 - v5140)
  t121 = (v5080 + v4643)
  t122 = (v5182 + v5008)
  t123 = (v5269 - v5267)
  t124 = (v5301 - v5267)
  t125 = (v5303 - v5297)
  t126 = (v5297 + v5267)
  t127 = (v5350 | v4465)
  t128 = (v5372 * v5374)
  t129 = (v5352 * v5374)
  t130 = (v5386 * v5384)
  t131 = (v5388 + v5376)
  t132 = (v5380 * v5370)
  t133 = (v5414 * v5374)
  t134 = (v5374 * v5384)
  t135 = (v5416 + v5400)
  t136 = (v5406 + v5424)
  t137 = (v5444 + v5420)
  t138 = (v5460 + v5424)
  t139 = (v5501 + v5493)
  t140 = (v5550 * v5267)
  t141 = (v5556 * v5558)
  t142 = (v5558 * v5267)
  t143 = (v5568 * v5564)
  t144 = (v5570 + v5552)
  t145 = (v5582 * v5267)
  t146 = (v5588 * v5564)
  t147 = (v5590 + v5584)
  t148 = (v5778 - v5790)
  t149 = (v5808 + v5800)
  t150 = (v5824 - v5790)
  t151 = (v5852 + v5850)
  t152 = (v5878 + v5870)
  t153 = (v5923 + v5915)
  t154 = (v5986 + v5978)
  t155 = (v6008 + v6000)
  t156 = (v6030 + v6022)
  t157 = (v5560 + v4645)
  t158 = (v6100 + v6092)
  t159 = (v6102 + v5204)
  t160 = zext<?>(v6258)
  t161 = zext<?>(v6275)
  t162 = (v6285 - v6283)
  t163 = (v6287 * v6276)
  t164 = (v6317 + v6295)
  t165 = (v7362 ^ v7360)
  t166 = (v7364 * v7360)
  t167 = (v7375 >> 0x3c)
  t168 = (v7384 >> 0x20)
  t169 = (v7386 >> (zext<64>(extract<7:0>(v7377)) & 0x3f))
  t170 = (v7393 ^ v7371)
  t171 = (v7422 * v7360)
  t172 = (v7433 ^ v7435)
  t173 = (v7437 * v7435)
  t174 = (v7448 >> 0x3c)
  t175 = (v7457 >> 0x20)
  t176 = (v7459 >> (zext<64>(extract<7:0>(v7450)) & 0x3f))
  t177 = (v7466 ^ v7444)
  t178 = (v7473 * v7435)
  t179 = (v7480 ^ v7429)
  t180 = (v7491 ^ v7493)
  t181 = (v7495 * v7493)
  t182 = (v7506 >> 0x3c)
  t183 = (v7515 >> 0x20)
  t184 = (v7517 >> (zext<64>(extract<7:0>(v7508)) & 0x3f))
  t185 = (v7531 ^ v7484)
  t186 = (v7524 ^ v7502)
  t187 = (v7540 * v7493)
  t188 = (v7547 ^ v7429)
  t189 = (v7558 ^ v7551)
  t190 = (v7560 | v7533)
  t191 = (v7574 ^ v7576)
  t192 = (v7578 * v7576)
  t193 = (v7589 >> 0x3c)
  t194 = (v7598 >> 0x20)
  t195 = (v7600 >> (zext<64>(extract<7:0>(v7591)) & 0x3f))
  t196 = (v7607 ^ v7585)
  t197 = (v7614 * v7576)
  t198 = (v7621 ^ v7429)
  t199 = (v7632 ^ v7625)
  t200 = (v7634 | v7567)
  t201 = concat(0x0, ((v7646 == 1) ? 0x1 : 0x0))
  t202 = (v7782 * v5615)
  t203 = (v8254 ^ v8256)
  t204 = (v8258 * v8256)
  t205 = (v8269 >> 0x3c)
  t206 = (v8278 >> 0x20)
  t207 = (v8280 >> (zext<64>(extract<7:0>(v8271)) & 0x3f))
  t208 = (v8287 ^ v8265)
  t209 = (v8294 * v8256)
  t210 = (v8301 ^ v7429)
  t211 = (v8361 + v8353)
  t212 = (v8403 + v8395)
  t213 = (v8468 >> 0x9)
  t214 = (v8488 - v8470)
  t215 = zext<?>(v8543)
  t216 = (v8548 | v8546)
  t217 = -(v8550)
  t218 = (v8557 + v8544)
  t219 = (v8565 + 0x1ff)
  t220 = (v8544 + v8546)
  t221 = concat(0x0, ((v8598 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v8614)
  t223 = (v8623 & v8573)
  t224 = (v8615 << 0x26)
  t225 = (v8625 | v8632)
  t226 = (v8646 + v6232)
  t227 = (v7847 - v8639)
  t228 = (v8777 - v8639)
  t229 = (v8800 + v8792)
  t230 = concat(extract<63:8>(v8906), ~(extract<7:0>(v6258)))
  t231 = zext<?>(v8911)
  t232 = zext<?>(v8914)
  t233 = (v8915 | v6198)
  t234 = -(v8946)
  t235 = (v9163 - v9156)
  t236 = (v9173 + v9165)
  t237 = (v9372 - v9374)
  t238 = (v9738 + v9736)
  t239 = (v9760 + v9758)
  t240 = (v9837 + v9829)
  t241 = (v9855 + v9847)
  t242 = (v9982 + v8417)
  t243 = (v10196 << 0x9)
  t244 = (v10255 | v10032)
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2247)
  t302 = extract<55:48>(v2247)
  t303 = extract<47:40>(v2247)
  t304 = extract<39:32>(v2247)
  t305 = extract<31:24>(v2247)
  t306 = extract<23:16>(v2247)
  t307 = extract<15:8>(v2247)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2805)
  t330 = extract<55:48>(v2805)
  t331 = extract<47:40>(v2805)
  t332 = extract<39:32>(v2805)
  t333 = extract<31:24>(v2805)
  t334 = extract<23:16>(v2805)
  t335 = extract<15:8>(v2805)
  t336 = extract<63:56>(v3021)
  t337 = extract<55:48>(v3021)
  t338 = extract<47:40>(v3021)
  t339 = extract<39:32>(v3021)
  t340 = extract<31:24>(v3021)
  t341 = extract<23:16>(v3021)
  t342 = extract<15:8>(v3021)
  t343 = extract<63:56>(v3221)
  t344 = extract<55:48>(v3221)
  t345 = extract<47:40>(v3221)
  t346 = extract<39:32>(v3221)
  t347 = extract<31:24>(v3221)
  t348 = extract<23:16>(v3221)
  t349 = extract<15:8>(v3221)
  t350 = (v3437 - v3444)
  t351 = (extract<31:0>(v3476) & extract<31:0>(v3386))
  t352 = extract<63:56>(v3479)
  t353 = extract<55:48>(v3479)
  t354 = extract<47:40>(v3479)
  t355 = extract<39:32>(v3479)
  t356 = extract<31:24>(v3478)
  t357 = extract<23:16>(v3478)
  t358 = extract<15:8>(v3478)
  t359 = extract<63:56>(v3535)
  t360 = extract<55:48>(v3535)
  t361 = extract<47:40>(v3535)
  t362 = extract<39:32>(v3535)
  t363 = extract<31:24>(v3535)
  t364 = extract<23:16>(v3535)
  t365 = extract<15:8>(v3535)
  t366 = extract<63:56>(v4095)
  t367 = extract<55:48>(v4095)
  t368 = extract<47:40>(v4095)
  t369 = extract<39:32>(v4095)
  t370 = extract<31:24>(v4095)
  t371 = extract<23:16>(v4095)
  t372 = extract<15:8>(v4095)
  t373 = extract<63:56>(v4234)
  t374 = extract<55:48>(v4234)
  t375 = extract<47:40>(v4234)
  t376 = extract<39:32>(v4234)
  t377 = extract<31:24>(v4234)
  t378 = extract<23:16>(v4234)
  t379 = extract<15:8>(v4234)
  t380 = (v4356 - v4363)
  t381 = extract<63:56>(v4465)
  t382 = extract<55:48>(v4465)
  t383 = extract<47:40>(v4465)
  t384 = extract<39:32>(v4465)
  t385 = extract<31:24>(v4465)
  t386 = extract<23:16>(v4465)
  t387 = extract<15:8>(v4465)
  t388 = extract<63:56>(v4628)
  t389 = extract<55:48>(v4628)
  t390 = extract<47:40>(v4628)
  t391 = extract<39:32>(v4628)
  t392 = extract<31:24>(v4628)
  t393 = extract<23:16>(v4628)
  t394 = extract<15:8>(v4628)
  t395 = extract<63:56>(v4658)
  t396 = extract<55:48>(v4658)
  t397 = extract<47:40>(v4658)
  t398 = extract<39:32>(v4658)
  t399 = extract<31:24>(v4658)
  t400 = extract<23:16>(v4658)
  t401 = extract<15:8>(v4658)
  t402 = extract<63:56>(v4671)
  t403 = extract<55:48>(v4671)
  t404 = extract<47:40>(v4671)
  t405 = extract<39:32>(v4671)
  t406 = extract<31:24>(v4671)
  t407 = extract<23:16>(v4671)
  t408 = extract<15:8>(v4671)
  t409 = extract<63:56>(v4870)
  t410 = extract<55:48>(v4870)
  t411 = extract<47:40>(v4870)
  t412 = extract<39:32>(v4870)
  t413 = extract<31:24>(v4870)
  t414 = extract<23:16>(v4870)
  t415 = extract<15:8>(v4870)
  t416 = extract<63:56>(v5061)
  t417 = extract<55:48>(v5061)
  t418 = extract<47:40>(v5061)
  t419 = extract<39:32>(v5061)
  t420 = extract<31:24>(v5061)
  t421 = extract<23:16>(v5061)
  t422 = extract<15:8>(v5061)
  t423 = extract<63:56>(v5204)
  t424 = extract<55:48>(v5204)
  t425 = extract<47:40>(v5204)
  t426 = extract<39:32>(v5204)
  t427 = extract<31:24>(v5204)
  t428 = extract<23:16>(v5204)
  t429 = extract<15:8>(v5204)
  t430 = extract<63:56>(v4598)
  t431 = extract<55:48>(v4598)
  t432 = extract<47:40>(v4598)
  t433 = extract<39:32>(v4598)
  t434 = extract<31:24>(v4598)
  t435 = extract<23:16>(v4598)
  t436 = extract<15:8>(v4598)
  t437 = extract<63:56>(v5331)
  t438 = extract<55:48>(v5331)
  t439 = extract<47:40>(v5331)
  t440 = extract<39:32>(v5331)
  t441 = extract<31:24>(v5331)
  t442 = extract<23:16>(v5331)
  t443 = extract<15:8>(v5331)
  t444 = extract<63:56>(v5352)
  t445 = extract<55:48>(v5352)
  t446 = extract<47:40>(v5352)
  t447 = extract<39:32>(v5352)
  t448 = extract<31:24>(v5352)
  t449 = extract<23:16>(v5352)
  t450 = extract<15:8>(v5352)
  t451 = extract<63:56>(v5531)
  t452 = extract<55:48>(v5531)
  t453 = extract<47:40>(v5531)
  t454 = extract<39:32>(v5531)
  t455 = extract<31:24>(v5531)
  t456 = extract<23:16>(v5531)
  t457 = extract<15:8>(v5531)
  t458 = extract<63:56>(v5615)
  t459 = extract<55:48>(v5615)
  t460 = extract<47:40>(v5615)
  t461 = extract<39:32>(v5615)
  t462 = extract<31:24>(v5615)
  t463 = extract<23:16>(v5615)
  t464 = extract<15:8>(v5615)
  t465 = extract<63:56>(v5765)
  t466 = extract<55:48>(v5765)
  t467 = extract<47:40>(v5765)
  t468 = extract<39:32>(v5765)
  t469 = extract<31:24>(v5765)
  t470 = extract<23:16>(v5765)
  t471 = extract<15:8>(v5765)
  t472 = extract<63:56>(v5894)
  t473 = extract<55:48>(v5894)
  t474 = extract<47:40>(v5894)
  t475 = extract<39:32>(v5894)
  t476 = extract<31:24>(v5894)
  t477 = extract<23:16>(v5894)
  t478 = extract<15:8>(v5894)
  t479 = extract<63:56>(v6128)
  t480 = extract<55:48>(v6128)
  t481 = extract<47:40>(v6128)
  t482 = extract<39:32>(v6128)
  t483 = extract<31:24>(v6128)
  t484 = extract<23:16>(v6128)
  t485 = extract<15:8>(v6128)
  t486 = extract<63:56>(v6157)
  t487 = extract<55:48>(v6157)
  t488 = extract<47:40>(v6157)
  t489 = extract<39:32>(v6157)
  t490 = extract<31:24>(v6157)
  t491 = extract<23:16>(v6157)
  t492 = extract<15:8>(v6157)
  t493 = extract<63:56>(v6232)
  t494 = extract<55:48>(v6232)
  t495 = extract<47:40>(v6232)
  t496 = extract<39:32>(v6232)
  t497 = extract<31:24>(v6232)
  t498 = extract<23:16>(v6232)
  t499 = extract<15:8>(v6232)
  t500 = (extract<31:0>(v6232) >> 0x6)
  t501 = extract<31:24>(v6258)
  t502 = extract<23:16>(v6258)
  t503 = extract<15:8>(v6258)
  t504 = (v6258 & 0x1)
  t505 = extract<63:56>(v7792)
  t506 = extract<55:48>(v7792)
  t507 = extract<47:40>(v7792)
  t508 = extract<39:32>(v7792)
  t509 = extract<31:24>(v7792)
  t510 = extract<23:16>(v7792)
  t511 = extract<15:8>(v7792)
  t512 = extract<63:56>(v7834)
  t513 = extract<55:48>(v7834)
  t514 = extract<47:40>(v7834)
  t515 = extract<39:32>(v7834)
  t516 = extract<31:24>(v7834)
  t517 = extract<23:16>(v7834)
  t518 = extract<15:8>(v7834)
  t519 = extract<63:56>(v7849)
  t520 = extract<55:48>(v7849)
  t521 = extract<47:40>(v7849)
  t522 = extract<39:32>(v7849)
  t523 = extract<31:24>(v7849)
  t524 = extract<23:16>(v7849)
  t525 = extract<15:8>(v7849)
  t526 = extract<63:56>(v7862)
  t527 = extract<55:48>(v7862)
  t528 = extract<47:40>(v7862)
  t529 = extract<39:32>(v7862)
  t530 = extract<31:24>(v7862)
  t531 = extract<23:16>(v7862)
  t532 = extract<15:8>(v7862)
  t533 = extract<63:56>(v7875)
  t534 = extract<55:48>(v7875)
  t535 = extract<47:40>(v7875)
  t536 = extract<39:32>(v7875)
  t537 = extract<31:24>(v7875)
  t538 = extract<23:16>(v7875)
  t539 = extract<15:8>(v7875)
  t540 = extract<63:56>(v8305)
  t541 = extract<55:48>(v8305)
  t542 = extract<47:40>(v8305)
  t543 = extract<39:32>(v8305)
  t544 = extract<31:24>(v8305)
  t545 = extract<23:16>(v8305)
  t546 = extract<15:8>(v8305)
  t547 = extract<63:56>(v8417)
  t548 = extract<55:48>(v8417)
  t549 = extract<47:40>(v8417)
  t550 = extract<39:32>(v8417)
  t551 = extract<31:24>(v8417)
  t552 = extract<23:16>(v8417)
  t553 = extract<15:8>(v8417)
  t554 = extract<63:56>(v8470)
  t555 = extract<55:48>(v8470)
  t556 = extract<47:40>(v8470)
  t557 = extract<39:32>(v8470)
  t558 = extract<31:24>(v8470)
  t559 = extract<23:16>(v8470)
  t560 = extract<15:8>(v8470)
  t561 = extract<63:56>(v8524)
  t562 = extract<55:48>(v8524)
  t563 = extract<47:40>(v8524)
  t564 = extract<39:32>(v8524)
  t565 = extract<31:24>(v8524)
  t566 = extract<23:16>(v8524)
  t567 = extract<15:8>(v8524)
  t568 = extract<31:0>(v7358)
  t569 = (v8581 - v8546)
  t570 = (v8581 - v8573)
  t571 = (extract<31:0>(v8604) - zext<?>(v8608))
  t572 = extract<63:56>(v8880)
  t573 = extract<55:48>(v8880)
  t574 = extract<47:40>(v8880)
  t575 = extract<39:32>(v8880)
  t576 = extract<31:24>(v8880)
  t577 = extract<23:16>(v8880)
  t578 = extract<15:8>(v8880)
  t579 = ~(extract<7:0>(v6258))
  t580 = zext<?>(v8910)
  t581 = (v8911 & 0x1)
  t582 = extract<63:56>(v9388)
  t583 = extract<55:48>(v9388)
  t584 = extract<47:40>(v9388)
  t585 = extract<39:32>(v9388)
  t586 = extract<31:24>(v9388)
  t587 = extract<23:16>(v9388)
  t588 = extract<15:8>(v9388)
  t589 = extract<63:56>(v9001)
  t590 = extract<55:48>(v9001)
  t591 = extract<47:40>(v9001)
  t592 = extract<39:32>(v9001)
  t593 = extract<31:24>(v9001)
  t594 = extract<23:16>(v9001)
  t595 = extract<15:8>(v9001)
  t596 = extract<63:56>(v9704)
  t597 = extract<55:48>(v9704)
  t598 = extract<47:40>(v9704)
  t599 = extract<39:32>(v9704)
  t600 = extract<31:24>(v9704)
  t601 = extract<23:16>(v9704)
  t602 = extract<15:8>(v9704)
  t603 = extract<63:56>(v9869)
  t604 = extract<55:48>(v9869)
  t605 = extract<47:40>(v9869)
  t606 = extract<39:32>(v9869)
  t607 = extract<31:24>(v9869)
  t608 = extract<23:16>(v9869)
  t609 = extract<15:8>(v9869)
  t610 = extract<63:56>(v10048)
  t611 = extract<55:48>(v10048)
  t612 = extract<47:40>(v10048)
  t613 = extract<39:32>(v10048)
  t614 = extract<31:24>(v10048)
  t615 = extract<23:16>(v10048)
  t616 = extract<15:8>(v10048)
  t617 = extract<63:56>(v10052)
  t618 = extract<55:48>(v10052)
  t619 = extract<47:40>(v10052)
  t620 = extract<39:32>(v10052)
  t621 = extract<31:24>(v10052)
  t622 = extract<23:16>(v10052)
  t623 = extract<15:8>(v10052)
  t624 = extract<63:56>(v10072)
  t625 = extract<55:48>(v10072)
  t626 = extract<47:40>(v10072)
  t627 = extract<39:32>(v10072)
  t628 = extract<31:24>(v10072)
  t629 = extract<23:16>(v10072)
  t630 = extract<15:8>(v10072)
  t631 = extract<63:56>(v10068)
  t632 = extract<55:48>(v10068)
  t633 = extract<47:40>(v10068)
  t634 = extract<39:32>(v10068)
  t635 = extract<31:24>(v10068)
  t636 = extract<23:16>(v10068)
  t637 = extract<15:8>(v10068)
  t638 = extract<63:56>(v10026)
  t639 = extract<55:48>(v10026)
  t640 = extract<47:40>(v10026)
  t641 = extract<39:32>(v10026)
  t642 = extract<31:24>(v10026)
  t643 = extract<23:16>(v10026)
  t644 = extract<15:8>(v10026)
  t645 = extract<63:56>(v10060)
  t646 = extract<55:48>(v10060)
  t647 = extract<47:40>(v10060)
  t648 = extract<39:32>(v10060)
  t649 = extract<31:24>(v10060)
  t650 = extract<23:16>(v10060)
  t651 = extract<15:8>(v10060)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18141e74e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f896b1: mov rbp, rsp
    rbp = v2783;

    // 0x180f896bb: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180f896ca: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x180f896d9: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x180f8971e: mov rcx, rsi
    rcx = v2895;

    // 0x180f89731: sub r9, rsi
    r9 = t1;

    // 0x180f89738: add r9, rcx
    r9 = v2899;

    // 0x180f8973f: add r8, r9
    r8 = v2893;

    // 0x180f89769: mov r15, rax
    r15 = v3006;

    // 0x180f89770: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x180f8977f: sub r13, rsi
    r13 = t2;

    // 0x180f89786: add r13, rcx
    r13 = v2899;

    // 0x180f89789: sub r13, r9
    r13 = v3046;

    // 0x180f8978c: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180f8979b: mov r10, rsi
    r10 = v3062;

    // 0x180f8979e: xor r10, r9
    r10 = t3;

    // 0x180f897a1: imul r10, r9
    r10 = t4;

    // 0x180f897a5: mov rcx, r10
    rcx = v3075;

    // 0x180f897a8: shr rcx, 0x3c
    rcx = t5;

    // 0x180f897ac: mov rax, r10
    rax = v3075;

    // 0x180f897af: shr rax, 0x20
    rax = t6;

    // 0x180f897b3: shr rax, cl
    rax = t7;

    // 0x180f897c0: mov rbx, rsi
    rbx = v3062;

    // 0x180f897c3: xor rbx, r11
    rbx = t8;

    // 0x180f897c6: imul rbx, r11
    rbx = t9;

    // 0x180f897ca: mov rcx, rbx
    rcx = v3115;

    // 0x180f897cd: shr rcx, 0x3c
    rcx = t10;

    // 0x180f897d1: mov rdi, rbx
    rdi = v3115;

    // 0x180f897d4: shr rdi, 0x20
    rdi = t11;

    // 0x180f897d8: shr rdi, cl
    rdi = t12;

    // 0x180f897db: xor rax, r10
    rax = t13;

    // 0x180f897de: imul rax, r9
    rax = t14;

    // 0x180f897e2: xor rdi, rbx
    rdi = t15;

    // 0x180f897e5: imul rdi, r11
    rdi = t16;

    // 0x180f897f3: mov r10, rsi
    r10 = v3062;

    // 0x180f897f6: xor r10, r9
    r10 = t17;

    // 0x180f897f9: imul r10, r9
    r10 = t18;

    // 0x180f897fd: mov rcx, r10
    rcx = v3177;

    // 0x180f89800: shr rcx, 0x3c
    rcx = t19;

    // 0x180f89804: mov r14, r10
    r14 = v3177;

    // 0x180f89807: shr r14, 0x20
    r14 = t20;

    // 0x180f8980b: shr r14, cl
    r14 = t21;

    // 0x180f8980e: xor r14, r10
    r14 = t22;

    // 0x180f89811: imul r14, r9
    r14 = t23;

    // 0x180f89819: xor rax, rdi
    rax = t24;

    // 0x180f8982a: add r9, rax
    r9 = t25;

    // 0x180f8982d: xor r14, rdi
    r14 = t26;

    // 0x180f8983c: xor r11, r14
    r11 = t27;

    // 0x180f8983f: setne al
    rax = t28;

    // 0x180f89850: mov r14, rsi
    r14 = v3062;

    // 0x180f89853: xor r14, r10
    r14 = t29;

    // 0x180f89856: imul r14, r10
    r14 = t30;

    // 0x180f8985a: mov rcx, r14
    rcx = v3296;

    // 0x180f8985d: shr rcx, 0x3c
    rcx = t31;

    // 0x180f89861: mov r15, r14
    r15 = v3296;

    // 0x180f89864: shr r15, 0x20
    r15 = t32;

    // 0x180f89868: shr r15, cl
    r15 = t33;

    // 0x180f8986b: xor r15, r14
    r15 = t34;

    // 0x180f8986e: imul r15, r10
    r15 = t35;

    // 0x180f89872: xor r15, rdi
    r15 = t36;

    // 0x180f89881: xor rcx, r15
    rcx = t37;

    // 0x180f89884: setne al
    rax = t38;

    // 0x180f8988e: or rcx, r11
    rcx = t39;

    // 0x180f89891: sete r10b
    r10 = t40;

    // 0x180f8989f: xor rsi, r11
    rsi = t41;

    // 0x180f898a2: imul rsi, r11
    rsi = t42;

    // 0x180f898a6: mov rcx, rsi
    rcx = v3397;

    // 0x180f898a9: shr rcx, 0x3c
    rcx = t43;

    // 0x180f898ad: mov r14, rsi
    r14 = v3397;

    // 0x180f898b0: shr r14, 0x20
    r14 = t44;

    // 0x180f898b4: shr r14, cl
    r14 = t45;

    // 0x180f898b7: xor r14, rsi
    r14 = t46;

    // 0x180f898ba: imul r14, r11
    r14 = t47;

    // 0x180f898be: xor r14, rdi
    r14 = t48;

    // 0x180f898d0: setne al
    rax = t49;

    // 0x180f898dc: sete al
    rax = t50;

    // 0x180f898df: and eax, r10d
    rax = t51;

    // 0x180f898e9: imul r9, rax
    r9 = t52;

    // 0x180f898ed: mov rax, qword ptr [rbp - 0x10]
    rax = v2831;

    // 0x180f89901: sub r15, r9
    r15 = t53;

    // 0x180f89908: add r15, r9
    r15 = v3497;

    // 0x180f8991d: mov r10, rsi
    r10 = v3543;

    // 0x180f89927: mov rcx, r10
    rcx = v3556;

    // 0x180f8992e: mov rdi, r10
    rdi = v3556;

    // 0x180f89945: mov r14, rsi
    r14 = v3543;

    // 0x180f8994f: mov rcx, r14
    rcx = v3603;

    // 0x180f89956: mov r10, r14
    r10 = v3603;

    // 0x180f89978: mov r11, rsi
    r11 = v3543;

    // 0x180f89982: mov rcx, r11
    rcx = v3665;

    // 0x180f89989: mov r14, r11
    r14 = v3665;

    // 0x180f899c8: sub r14, r15
    r14 = t54;

    // 0x180f899eb: mov r10, rsi
    r10 = v3543;

    // 0x180f899f5: mov rcx, r10
    rcx = v3793;

    // 0x180f899fc: mov r11, r10
    r11 = v3793;

    // 0x180f89a2b: mov r9, rdx
    r9 = v3856;

    // 0x180f89a43: mov rcx, rsi
    rcx = v3885;

    // 0x180f89a4a: mov r10, r12
    r10 = v2673;

    // 0x180f89a51: mov r12, rsi
    r12 = v3885;

    // 0x180f89a65: mov rdx, r12
    rdx = v3938;

    // 0x180f89a6c: sub rdx, r15
    rdx = t55;

    // 0x180f89a76: sub rdx, r14
    rdx = v3958;

    // 0x180f89a79: mov rbx, qword ptr [r10 + 0xb8]
    rbx = v2054;

    // 0x180f89a8a: mov r10, rbx
    r10 = v3985;

    // 0x180f89a8d: xor r10, rdi
    r10 = t56;

    // 0x180f89a90: imul r10, rdi
    r10 = t57;

    // 0x180f89a94: mov rcx, r10
    rcx = v3998;

    // 0x180f89a97: shr rcx, 0x3c
    rcx = t58;

    // 0x180f89a9b: mov rsi, r10
    rsi = v3998;

    // 0x180f89a9e: shr rsi, 0x20
    rsi = t59;

    // 0x180f89aa2: shr rsi, cl
    rsi = t60;

    // 0x180f89aaf: add r8, rdx
    r8 = t61;

    // 0x180f89ab2: xor rsi, r10
    rsi = t62;

    // 0x180f89ab5: imul rsi, rdi
    rsi = t63;

    // 0x180f89ac3: mov rdi, rbx
    rdi = v3985;

    // 0x180f89ac6: xor rdi, rdx
    rdi = t64;

    // 0x180f89ac9: imul rdi, rdx
    rdi = t65;

    // 0x180f89acd: mov rcx, rdi
    rcx = v4059;

    // 0x180f89ad0: shr rcx, 0x3c
    rcx = t66;

    // 0x180f89ad4: mov r11, rdi
    r11 = v4059;

    // 0x180f89ad7: shr r11, 0x20
    r11 = t67;

    // 0x180f89adb: shr r11, cl
    r11 = t68;

    // 0x180f89ade: xor r11, rdi
    r11 = t69;

    // 0x180f89ae1: imul r11, rdx
    r11 = t70;

    // 0x180f89ae5: xor rsi, r11
    rsi = t71;

    // 0x180f89af2: xor rdx, rsi
    rdx = t72;

    // 0x180f89aff: mov rdi, rbx
    rdi = v3985;

    // 0x180f89b02: xor rdi, rsi
    rdi = t73;

    // 0x180f89b05: imul rdi, rsi
    rdi = t74;

    // 0x180f89b09: mov rcx, rdi
    rcx = v4126;

    // 0x180f89b0c: shr rcx, 0x3c
    rcx = t75;

    // 0x180f89b10: mov r10, rdi
    r10 = v4126;

    // 0x180f89b13: shr r10, 0x20
    r10 = t76;

    // 0x180f89b17: shr r10, cl
    r10 = t77;

    // 0x180f89b1a: xor r10, rdi
    r10 = t78;

    // 0x180f89b1d: imul r10, rsi
    r10 = t79;

    // 0x180f89b21: xor r10, r11
    r10 = t80;

    // 0x180f89b32: xor rcx, r10
    rcx = t81;

    // 0x180f89b40: mov rax, qword ptr [rbp - 0x10]
    rax = v2831;

    // 0x180f89b46: mov r9, qword ptr [rbp - 0x40]
    r9 = v3006;

    // 0x180f89b58: lea rax, [r15 + rdi]
    rax = v3535;

    // 0x180f89b6d: sub rdi, rax
    rdi = t82;

    // 0x180f89b83: or rcx, rdx
    rcx = t83;

    // 0x180f89b86: sete dl
    rdx = t84;

    // 0x180f89b93: mov rdi, rbx
    rdi = v3985;

    // 0x180f89b96: mov r14, rbx
    r14 = v3985;

    // 0x180f89b99: xor rdi, rsi
    rdi = t85;

    // 0x180f89b9c: imul rdi, rsi
    rdi = t86;

    // 0x180f89ba0: mov rcx, rdi
    rcx = v4307;

    // 0x180f89ba3: shr rcx, 0x3c
    rcx = t87;

    // 0x180f89ba7: mov r10, rdi
    r10 = v4307;

    // 0x180f89baa: shr r10, 0x20
    r10 = t88;

    // 0x180f89bae: shr r10, cl
    r10 = t89;

    // 0x180f89bb1: xor r10, rdi
    r10 = t90;

    // 0x180f89bb4: imul r10, rsi
    r10 = t91;

    // 0x180f89bb8: and dl, r9b
    rdx = t92;

    // 0x180f89bbb: mov rsi, r9
    rsi = v4212;

    // 0x180f89bbe: xor r10, r11
    r10 = t93;

    // 0x180f89bd3: sete al
    rax = t94;

    // 0x180f89bdb: mov r9, rax
    r9 = v4379;

    // 0x180f89be5: mov rax, rsi
    rax = v4354;

    // 0x180f89bee: mov rax, qword ptr [rbp - 0x28]
    rax = v3749;

    // 0x180f89bf2: or rax, rcx
    rax = v4408;

    // 0x180f89bf5: mov rdi, rcx
    rdi = v4408;

    // 0x180f89bff: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3503;

    // 0x180f89c03: mov rcx, rbx
    rcx = v4432;

    // 0x180f89c06: or rcx, r8
    rcx = v4257;

    // 0x180f89c09: or rcx, rax
    rcx = v4412;

    // 0x180f89c0c: mov rdx, rcx
    rdx = v4443;

    // 0x180f89c13: mov rax, qword ptr [rbp - 0x68]
    rax = v3359;

    // 0x180f89c17: or rax, qword ptr [rbp - 0x38]
    rax = t95;

    // 0x180f89c1f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3856;

    // 0x180f89c23: or rcx, r9
    rcx = v4386;

    // 0x180f89c2d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3461;

    // 0x180f89c31: or rax, rsi
    rax = t96;

    // 0x180f89c34: or rax, rdx
    rax = v4505;

    // 0x180f89c37: or rax, rcx
    rax = v4512;

    // 0x180f89c44: imul rcx, rax
    rcx = t97;

    // 0x180f89c52: add r10, rcx
    r10 = t98;

    // 0x180f89c55: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2831;

    // 0x180f89c6a: or rax, r9
    rax = v4566;

    // 0x180f89c77: imul rcx, rax
    rcx = v4580;

    // 0x180f89c88: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2673;

    // 0x180f89c8c: imul r10, qword ptr [rdi + 0x38]
    r10 = t99;

    // 0x180f89c91: mov r8, qword ptr [rdi + 0x170]
    r8 = v2411;

    // 0x180f89cad: imul rax, qword ptr [rdi + 0x178]
    rax = v2057;

    // 0x180f89cb9: mov r9, qword ptr [rdi]
    r9 = v2710;

    // 0x180f89cbc: mov r11, qword ptr [rdi + 0x50]
    r11 = v2234;

    // 0x180f89cc7: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180f89cd2: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180f89ce0: mov rax, qword ptr [rbp - 0x58]
    rax = v2956;

    // 0x180f89d26: add rcx, qword ptr [rbp - 0x60]
    rcx = t100;

    // 0x180f89d2a: or rsi, rbx
    rsi = v4503;

    // 0x180f89d31: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3479;

    // 0x180f89d38: imul rcx, rsi
    rcx = t101;

    // 0x180f89d46: sub rdx, rcx
    rdx = t102;

    // 0x180f89d4d: mov r8, rdx
    r8 = v4808;

    // 0x180f89d7a: imul rdx, rsi
    rdx = t103;

    // 0x180f89d88: add rsi, rdx
    rsi = t104;

    // 0x180f89d93: mov rbx, r8
    rbx = v4812;

    // 0x180f89d96: add rbx, rcx
    rbx = v4794;

    // 0x180f89daa: mov rdi, r14
    rdi = v4298;

    // 0x180f89dad: xor rdi, r8
    rdi = t105;

    // 0x180f89db0: imul rdi, r8
    rdi = t106;

    // 0x180f89db4: mov rcx, rdi
    rcx = v4900;

    // 0x180f89db7: shr rcx, 0x3c
    rcx = t107;

    // 0x180f89dbb: mov r14, rdi
    r14 = v4900;

    // 0x180f89dbe: shr r14, 0x20
    r14 = t108;

    // 0x180f89dc2: shr r14, cl
    r14 = t109;

    // 0x180f89dcf: add r13, r15
    r13 = v4929;

    // 0x180f89ddf: sub rcx, rbx
    rcx = t110;

    // 0x180f89de2: mov rax, qword ptr [rbp - 0x20]
    rax = v3856;

    // 0x180f89dee: sub rdx, rsi
    rdx = v4839;

    // 0x180f89dfb: add rsi, rdx
    rsi = t111;

    // 0x180f89e0a: sub rdx, rsi
    rdx = v4967;

    // 0x180f89e17: lea rsi, [rdx + r12]
    rsi = t112;

    // 0x180f89e1b: add rsi, 0x3c391
    rsi = t113;

    // 0x180f89e2a: xor r14, rdi
    r14 = t114;

    // 0x180f89e2d: imul r14, r8
    r14 = t115;

    // 0x180f89e31: xor r14, qword ptr [rbp - 0x48]
    r14 = t116;

    // 0x180f89e35: add r15, r11
    r15 = v4645;

    // 0x180f89e38: add r15, r14
    r15 = t117;

    // 0x180f89e3f: mov rax, qword ptr [rbp - 0x70]
    rax = v3535;

    // 0x180f89e43: sub r14, rax
    r14 = t118;

    // 0x180f89e46: sub r14, qword ptr [rbp - 0xe8]
    r14 = v5082;

    // 0x180f89e4d: sub r14, qword ptr [rbp - 0xf0]
    r14 = v5090;

    // 0x180f89e54: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4259;

    // 0x180f89e5b: sub r14, r11
    r14 = v5098;

    // 0x180f89e68: add r8, r14
    r8 = t119;

    // 0x180f89e73: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4234;

    // 0x180f89e7a: add rsi, r11
    rsi = v5130;

    // 0x180f89e7d: add rsi, r8
    rsi = v5132;

    // 0x180f89e8a: sub r14, rsi
    r14 = t120;

    // 0x180f89e8d: add rax, r9
    rax = t121;

    // 0x180f89e90: add rax, qword ptr [rbp - 0x100]
    rax = v5158;

    // 0x180f89e97: add rax, r11
    rax = v5166;

    // 0x180f89e9a: add rax, r8
    rax = v5174;

    // 0x180f89e9d: add rax, r12
    rax = t122;

    // 0x180f89ea0: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4408;

    // 0x180f89eab: add rax, r14
    rax = v5190;

    // 0x180f89eb2: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x180f89eca: or r8, qword ptr [rbp - 0x118]
    r8 = v5253;

    // 0x180f89ed1: mov r11, qword ptr [rbp - 0x110]
    r11 = v2805;

    // 0x180f89ed8: mov rax, qword ptr [rbp - 0xc0]
    rax = v4658;

    // 0x180f89edf: sub rax, r11
    rax = t123;

    // 0x180f89ee2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4257;

    // 0x180f89ee6: or r8, rsi
    r8 = v5260;

    // 0x180f89ee9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4485;

    // 0x180f89ef0: or r8, r10
    r8 = v5281;

    // 0x180f89ef3: imul r8, rax
    r8 = v5271;

    // 0x180f89ef7: mov rax, qword ptr [rbp - 0x108]
    rax = v3021;

    // 0x180f89efe: sub rax, r11
    rax = t124;

    // 0x180f89f01: sub rax, r8
    rax = t125;

    // 0x180f89f04: add r8, r11
    r8 = t126;

    // 0x180f89f0b: add rax, r8
    rax = v5319;

    // 0x180f89f12: mov r12, qword ptr [rbp - 0x18]
    r12 = v4774;

    // 0x180f89f16: or r12, qword ptr [rbp - 0x68]
    r12 = t127;

    // 0x180f89f2c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4671;

    // 0x180f89f33: imul r14, rdi
    r14 = t128;

    // 0x180f89f37: imul r12, rdi
    r12 = t129;

    // 0x180f89f45: mov rax, r12
    rax = v5380;

    // 0x180f89f48: imul rax, r9
    rax = t130;

    // 0x180f89f4c: add rax, r14
    rax = t131;

    // 0x180f89f4f: imul r12, r8
    r12 = t132;

    // 0x180f89f68: imul r14, rdi
    r14 = t133;

    // 0x180f89f6c: imul rdi, r9
    rdi = t134;

    // 0x180f89f70: add r14, r12
    r14 = t135;

    // 0x180f89f73: add r8, r14
    r8 = t136;

    // 0x180f89f7b: sub r12, r8
    r12 = v5400;

    // 0x180f89f7e: add r12, rdi
    r12 = t137;

    // 0x180f89f81: mov r9, qword ptr [rbp - 0x10]
    r9 = v4727;

    // 0x180f89f85: add r9, r14
    r9 = t138;

    // 0x180f89f88: mov rdi, r10
    rdi = v5288;

    // 0x180f89f8b: mov r14, r10
    r14 = v5288;

    // 0x180f89f8e: or r14, rsi
    r14 = v5279;

    // 0x180f89f95: sub r9, r8
    r9 = v5462;

    // 0x180f89f98: sub r9, r12
    r9 = v5485;

    // 0x180f89fa5: add rsi, r9
    rsi = t139;

    // 0x180f89fa8: add r8, rax
    r8 = v5392;

    // 0x180f89fab: add r8, r12
    r8 = v5511;

    // 0x180f89fb2: add r8, rsi
    r8 = v5519;

    // 0x180f89fc6: imul rax, r11
    rax = t140;

    // 0x180f89fd4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3479;

    // 0x180f89fdb: imul r10, rsi
    r10 = t141;

    // 0x180f89fdf: imul rsi, r11
    rsi = t142;

    // 0x180f89fed: imul r8, rsi
    r8 = t143;

    // 0x180f89ff1: add r8, rax
    r8 = t144;

    // 0x180f89ffe: imul rax, r11
    rax = t145;

    // 0x180f8a00c: imul r12, rsi
    r12 = t146;

    // 0x180f8a010: add r12, rax
    r12 = t147;

    // 0x180f8a013: mov rax, rdi
    rax = v5470;

    // 0x180f8a016: or rax, qword ptr [rbp - 0x40]
    rax = v4443;

    // 0x180f8a01e: add rax, r8
    rax = v5574;

    // 0x180f8a036: mov r9, qword ptr [rbp - 0x38]
    r9 = v4602;

    // 0x180f8a03e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5352;

    // 0x180f8a046: mov r8, rdi
    r8 = v5646;

    // 0x180f8a057: add r8, rsi
    r8 = v5640;

    // 0x180f8a05e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4686;

    // 0x180f8a062: add rsi, rdi
    rsi = v5666;

    // 0x180f8a065: mov rax, rsi
    rax = v5672;

    // 0x180f8a071: add r9, rdi
    r9 = v5666;

    // 0x180f8a074: sub r9, rax
    r9 = v5690;

    // 0x180f8a07b: add r8, rax
    r8 = v5682;

    // 0x180f8a07e: sub rsi, rax
    rsi = v5672;

    // 0x180f8a081: add r8, r9
    r8 = v5706;

    // 0x180f8a084: sub rsi, r9
    rsi = v5718;

    // 0x180f8a08b: add rsi, r8
    rsi = v5726;

    // 0x180f8a095: mov rax, qword ptr [rbp - 0x50]
    rax = v4628;

    // 0x180f8a0a0: mov rax, qword ptr [rbp - 0x98]
    rax = v4643;

    // 0x180f8a0a7: mov r11, qword ptr [rbp - 0x60]
    r11 = v4816;

    // 0x180f8a0ab: add r11, rax
    r11 = v5778;

    // 0x180f8a0ae: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4870;

    // 0x180f8a0b5: sub rax, r9
    rax = t148;

    // 0x180f8a0b8: sub rax, rcx
    rax = v5792;

    // 0x180f8a0c5: add rsi, rax
    rsi = t149;

    // 0x180f8a0c8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4257;

    // 0x180f8a0d0: mov rax, qword ptr [rbp - 0x120]
    rax = v2818;

    // 0x180f8a0d7: sub rax, r9
    rax = t150;

    // 0x180f8a0da: sub rax, rcx
    rax = v5826;

    // 0x180f8a0dd: sub rax, rsi
    rax = v5834;

    // 0x180f8a0e0: mov r8, rax
    r8 = v5842;

    // 0x180f8a0ed: add rax, r8
    rax = t151;

    // 0x180f8a0f0: add rcx, r9
    rcx = v5790;

    // 0x180f8a0f3: add rcx, rsi
    rcx = v5862;

    // 0x180f8a100: add rsi, rcx
    rsi = t152;

    // 0x180f8a103: mov r8, qword ptr [rbp - 0x88]
    r8 = v4379;

    // 0x180f8a10e: add rsi, rax
    rsi = v5880;

    // 0x180f8a118: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5061;

    // 0x180f8a11c: sub rcx, r13
    rcx = v5913;

    // 0x180f8a129: add rax, rcx
    rax = t153;

    // 0x180f8a12c: mov rsi, r11
    rsi = v5782;

    // 0x180f8a12f: add rsi, r13
    rsi = v5933;

    // 0x180f8a143: add rcx, rax
    rcx = v5945;

    // 0x180f8a14d: mov r9, qword ptr [rbp - 0x20]
    r9 = v5020;

    // 0x180f8a151: sub rdx, r9
    rdx = v5000;

    // 0x180f8a15e: add rax, rdx
    rax = t154;

    // 0x180f8a165: sub rdx, rax
    rdx = v5978;

    // 0x180f8a172: add rcx, rdx
    rcx = t155;

    // 0x180f8a179: sub rdx, rcx
    rdx = v6000;

    // 0x180f8a186: add rsi, rdx
    rsi = t156;

    // 0x180f8a18d: add r10, qword ptr [rbp - 0xa8]
    r10 = t157;

    // 0x180f8a194: add r10, qword ptr [rbp - 0x30]
    r10 = v6044;

    // 0x180f8a198: add r10, qword ptr [rbp - 0xb0]
    r10 = v6052;

    // 0x180f8a19f: add r10, r9
    r10 = v6060;

    // 0x180f8a1a2: add r10, rax
    r10 = v6068;

    // 0x180f8a1a5: add r10, rcx
    r10 = v6076;

    // 0x180f8a1a8: add r10, rsi
    r10 = v6084;

    // 0x180f8a1b5: add rax, r10
    rax = t158;

    // 0x180f8a1b8: add rax, qword ptr [rbp - 0x70]
    rax = t159;

    // 0x180f8a1bc: mov r12, r15
    r12 = v5223;

    // 0x180f8a1c6: pop rbp
    rbp = v2057;

    // 0x1806004c1: mov rbp, rsp
    rbp = v6133;

    // 0x1806004cb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1806004d3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1806004e2: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v5957;

    // 0x18060051b: mov rdi, r12
    rdi = v6118;

    // 0x180600528: mov rcx, qword ptr [rdi + 0x198]
    rcx = v5894;

    // 0x18060052f: mov r11, rdi
    r11 = v6213;

    // 0x18060053a: shr ecx, 6
    rcx = t160;

    // 0x180600540: mov edx, ecx
    rdx = t160;

    // 0x180600542: and edx, 1
    rdx = t161;

    // 0x18060054c: mov rdi, rsi
    rdi = v6157;

    // 0x18060054f: sub rdi, rcx
    rdi = t162;

    // 0x180600552: imul rdi, rdx
    rdi = t163;

    // 0x180600569: add rcx, rdi
    rcx = t164;

    // 0x18060058e: mov rdx, qword ptr [r11 + 0x170]
    rdx = v5746;

    // 0x180600598: sub rsi, rcx
    rsi = v6368;

    // 0x1806005a2: add r9, rcx
    r9 = v6388;

    // 0x1806005af: mov rdi, rdx
    rdi = v6366;

    // 0x1806005b2: xor rdi, rax
    rdi = v6404;

    // 0x1806005b9: mov rcx, rdi
    rcx = v6415;

    // 0x1806005c0: mov r10, rdi
    r10 = v6415;

    // 0x1806005ca: add r9, rsi
    r9 = v6396;

    // 0x1806005de: mov rsi, rdx
    rsi = v6366;

    // 0x1806005e1: xor rsi, rax
    rsi = v6463;

    // 0x1806005e8: mov rcx, rsi
    rcx = v6474;

    // 0x1806005ef: mov rdi, rsi
    rdi = v6474;

    // 0x18060061a: mov rdi, rdx
    rdi = v6366;

    // 0x18060061d: xor rdi, rax
    rdi = v6530;

    // 0x180600624: mov rcx, rdi
    rcx = v6541;

    // 0x18060062b: mov r11, rdi
    r11 = v6541;

    // 0x180600662: mov rdi, rdx
    rdi = v6366;

    // 0x180600665: xor rdi, rsi
    rdi = v6624;

    // 0x18060066c: mov rcx, rdi
    rcx = v6635;

    // 0x180600673: mov r11, rdi
    r11 = v6635;

    // 0x1806006ac: mov rdi, rdx
    rdi = v6366;

    // 0x1806006af: xor rdi, rsi
    rdi = v6714;

    // 0x1806006b6: mov rcx, rdi
    rcx = v6725;

    // 0x1806006bd: mov rax, rdi
    rax = v6725;

    // 0x1806006d1: mov rbx, rdx
    rbx = v6366;

    // 0x1806006d4: xor rbx, r11
    rbx = v6754;

    // 0x1806006db: mov rcx, rbx
    rcx = v6765;

    // 0x1806006e2: mov r14, rbx
    r14 = v6765;

    // 0x180600714: mov rdi, rdx
    rdi = v6366;

    // 0x180600717: xor rdi, rax
    rdi = v6832;

    // 0x18060071e: mov rcx, rdi
    rcx = v6843;

    // 0x180600725: mov r11, rdi
    r11 = v6843;

    // 0x180600749: mov r10, r8
    r10 = v6170;

    // 0x180600767: mov rdi, rdx
    rdi = v6366;

    // 0x18060076a: xor rdi, rsi
    rdi = v6941;

    // 0x180600771: mov rcx, rdi
    rcx = v6952;

    // 0x180600778: mov r11, rdi
    r11 = v6952;

    // 0x1806007a2: mov r8, rsi
    r8 = v7023;

    // 0x1806007af: mov r11, rdx
    r11 = v6366;

    // 0x1806007b2: xor r11, rdi
    r11 = v7027;

    // 0x1806007b9: mov rcx, r11
    rcx = v7038;

    // 0x1806007c0: mov rsi, r11
    rsi = v7038;

    // 0x1806007e8: mov r11, rdx
    r11 = v6366;

    // 0x1806007eb: xor r11, rax
    r11 = v7098;

    // 0x1806007f2: mov rcx, r11
    rcx = v7109;

    // 0x1806007f9: mov rdi, r11
    rdi = v7109;

    // 0x180600800: shr rdi, cl
    rdi = v7124;

    // 0x180600817: mov r11, rdx
    r11 = v6366;

    // 0x18060081a: xor r11, rax
    r11 = v7156;

    // 0x180600821: mov rcx, r11
    rcx = v7167;

    // 0x180600828: mov rbx, r11
    rbx = v7167;

    // 0x18060085d: mov r10, r15
    r10 = v6354;

    // 0x180600867: or rax, rcx
    rax = v7198;

    // 0x180600878: mov rsi, rdx
    rsi = v6366;

    // 0x18060087b: xor rsi, rax
    rsi = v7270;

    // 0x180600882: mov rcx, rsi
    rcx = v7281;

    // 0x180600889: mov r15, rsi
    r15 = v7281;

    // 0x1806008b2: mov rsi, rcx
    rsi = v7352;

    // 0x1806008b5: mov rax, qword ptr [rbp - 0x10]
    rax = v6213;

    // 0x1806008b9: mov rbx, qword ptr [rax + 8]
    rbx = v2059;

    // 0x1806008c7: mov r13, rbx
    r13 = v7358;

    // 0x1806008ca: xor r13, r15
    r13 = t165;

    // 0x1806008cd: imul r13, r15
    r13 = t166;

    // 0x1806008d1: mov rcx, r13
    rcx = v7371;

    // 0x1806008d4: shr rcx, 0x3c
    rcx = t167;

    // 0x1806008d8: mov rax, r13
    rax = v7371;

    // 0x1806008db: shr rax, 0x20
    rax = t168;

    // 0x1806008df: shr rax, cl
    rax = t169;

    // 0x1806008e8: mov r10, rsi
    r10 = v7402;

    // 0x1806008ef: xor rax, r13
    rax = t170;

    // 0x1806008f2: imul rax, r15
    rax = t171;

    // 0x1806008f6: mov r15, rbx
    r15 = v7358;

    // 0x180600903: xor r15, r13
    r15 = t172;

    // 0x180600906: imul r15, r13
    r15 = t173;

    // 0x18060090a: mov rcx, r15
    rcx = v7444;

    // 0x18060090d: shr rcx, 0x3c
    rcx = t174;

    // 0x180600911: mov r11, r15
    r11 = v7444;

    // 0x180600914: shr r11, 0x20
    r11 = t175;

    // 0x180600918: shr r11, cl
    r11 = t176;

    // 0x18060091b: xor r11, r15
    r11 = t177;

    // 0x18060091e: imul r11, r13
    r11 = t178;

    // 0x180600922: xor r11, rax
    r11 = t179;

    // 0x180600925: mov rsi, rbx
    rsi = v7358;

    // 0x180600932: xor rsi, r13
    rsi = t180;

    // 0x180600935: imul rsi, r13
    rsi = t181;

    // 0x180600939: mov rcx, rsi
    rcx = v7502;

    // 0x18060093c: shr rcx, 0x3c
    rcx = t182;

    // 0x180600940: mov r15, rsi
    r15 = v7502;

    // 0x180600943: shr r15, 0x20
    r15 = t183;

    // 0x180600947: shr r15, cl
    r15 = t184;

    // 0x180600954: xor rcx, r11
    rcx = t185;

    // 0x180600957: xor r15, rsi
    r15 = t186;

    // 0x18060095a: imul r15, r13
    r15 = t187;

    // 0x18060095e: xor r15, rax
    r15 = t188;

    // 0x18060096b: xor r11, r15
    r11 = t189;

    // 0x18060096e: or r11, rcx
    r11 = t190;

    // 0x180600971: mov rsi, rbx
    rsi = v7358;

    // 0x18060097e: xor rsi, r15
    rsi = t191;

    // 0x180600981: imul rsi, r15
    rsi = t192;

    // 0x180600985: mov rcx, rsi
    rcx = v7585;

    // 0x180600988: shr rcx, 0x3c
    rcx = t193;

    // 0x18060098c: mov r13, rsi
    r13 = v7585;

    // 0x18060098f: shr r13, 0x20
    r13 = t194;

    // 0x180600993: shr r13, cl
    r13 = t195;

    // 0x180600996: xor r13, rsi
    r13 = t196;

    // 0x180600999: imul r13, r15
    r13 = t197;

    // 0x18060099d: xor r13, rax
    r13 = t198;

    // 0x1806009aa: xor rcx, r13
    rcx = t199;

    // 0x1806009ad: or rcx, r11
    rcx = t200;

    // 0x1806009b5: sete cl
    rcx = t201;

    // 0x1806009c7: mov r12, qword ptr [rbp - 0x60]
    r12 = v6914;

    // 0x1806009cb: mov r11, r12
    r11 = v7683;

    // 0x1806009ce: or r11, rsi
    r11 = v7670;

    // 0x1806009e0: mov r8, r11
    r8 = v7687;

    // 0x1806009e3: or r8, rsi
    r8 = v7705;

    // 0x1806009e6: mov rsi, r10
    rsi = v7409;

    // 0x1806009e9: or rsi, rcx
    rsi = v7652;

    // 0x1806009f3: mov r10, qword ptr [rbp - 0x88]
    r10 = v7069;

    // 0x1806009fa: or r8, r10
    r8 = v7747;

    // 0x1806009fd: or r8, rsi
    r8 = v7729;

    // 0x180600a1c: add rsi, rcx
    rsi = v7780;

    // 0x180600a1f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6213;

    // 0x180600a23: imul rsi, qword ptr [rcx + 0x138]
    rsi = t202;

    // 0x180600a3c: mov r15, qword ptr [rbp - 0x58]
    r15 = v6696;

    // 0x180600a44: add rsi, qword ptr [rcx + 0x50]
    rsi = v2234;

    // 0x180600a4f: mov rsi, qword ptr [rcx]
    rsi = v5204;

    // 0x180600a56: mov r13, qword ptr [rcx + 0x38]
    r13 = v4598;

    // 0x180600a5a: mov rsi, qword ptr [rcx + 0x78]
    rsi = v5331;

    // 0x180600a65: mov rsi, qword ptr [rcx + 0x80]
    rsi = v5531;

    // 0x180600a73: mov rsi, qword ptr [rcx + 0xc8]
    rsi = v2051;

    // 0x180600aab: mov r11, rdx
    r11 = v6366;

    // 0x180600aae: mov r8, rdx
    r8 = v6366;

    // 0x180600ab1: xor r8, rsi
    r8 = v7916;

    // 0x180600ab8: mov rcx, r8
    rcx = v7929;

    // 0x180600abf: mov r9, r8
    r9 = v7929;

    // 0x180600ade: mov rsi, r11
    rsi = v7918;

    // 0x180600ae8: xor rsi, rdx
    rsi = v7976;

    // 0x180600aef: mov rcx, rsi
    rcx = v7998;

    // 0x180600af6: mov r8, rsi
    r8 = v7998;

    // 0x180600b25: sub rsi, rcx
    rsi = v8059;

    // 0x180600b2c: add rsi, rcx
    rsi = v8055;

    // 0x180600b2f: mov rcx, r8
    rcx = v8048;

    // 0x180600b32: sub rcx, rsi
    rcx = v8081;

    // 0x180600b46: add rdx, rsi
    rdx = v8073;

    // 0x180600b53: mov r15, r11
    r15 = v7918;

    // 0x180600b56: xor r15, rsi
    r15 = v8113;

    // 0x180600b5d: mov rcx, r15
    rcx = v8124;

    // 0x180600b64: mov r12, r15
    r12 = v8124;

    // 0x180600b78: sub r11, rdx
    r11 = v8153;

    // 0x180600b8a: sub r14, rdx
    r14 = v8167;

    // 0x180600b8d: sub r14, r11
    r14 = v8169;

    // 0x180600ba3: mov rcx, r12
    rcx = v8196;

    // 0x180600ba6: sub rcx, rdx
    rcx = v8218;

    // 0x180600ba9: sub rcx, r11
    rcx = v8220;

    // 0x180600bac: sub rcx, r14
    rcx = v8228;

    // 0x180600bbc: mov rsi, rbx
    rsi = v7358;

    // 0x180600bc9: xor rsi, r15
    rsi = t203;

    // 0x180600bcc: imul rsi, r15
    rsi = t204;

    // 0x180600bd0: mov rcx, rsi
    rcx = v8265;

    // 0x180600bd3: shr rcx, 0x3c
    rcx = t205;

    // 0x180600bd7: mov r9, rsi
    r9 = v8265;

    // 0x180600bda: shr r9, 0x20
    r9 = t206;

    // 0x180600bde: shr r9, cl
    r9 = t207;

    // 0x180600be1: xor r9, rsi
    r9 = t208;

    // 0x180600be4: imul r9, r15
    r9 = t209;

    // 0x180600be8: xor r9, rax
    r9 = t210;

    // 0x180600bf7: mov rax, r9
    rax = v8305;

    // 0x180600bfa: sub rax, rdx
    rax = v8327;

    // 0x180600bfd: sub rax, r11
    rax = v8329;

    // 0x180600c00: sub rax, r14
    rax = v8337;

    // 0x180600c03: sub rax, rdi
    rax = v8345;

    // 0x180600c10: add rcx, rax
    rcx = t211;

    // 0x180600c13: add rdx, qword ptr [rbp - 0x70]
    rdx = v7834;

    // 0x180600c17: add rdx, r11
    rdx = v8371;

    // 0x180600c1a: add rdx, r14
    rdx = v8379;

    // 0x180600c1d: add rdx, rdi
    rdx = v8387;

    // 0x180600c2a: add rax, rdx
    rax = t212;

    // 0x180600c32: add rax, rcx
    rax = v8405;

    // 0x180600c3c: mov r9, qword ptr [rbp - 0x10]
    r9 = v6213;

    // 0x180600c43: mov r14, qword ptr [rbp - 0x50]
    r14 = v6170;

    // 0x180600c50: mov rsi, rbx
    rsi = v7358;

    // 0x180600c53: shr rsi, cl
    rsi = t213;

    // 0x180600c5d: mov rax, rbx
    rax = v7358;

    // 0x180600c60: sub rax, rsi
    rax = t214;

    // 0x180600c63: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7756;

    // 0x180600c67: mov r15, qword ptr [rbp - 0x58]
    r15 = v6696;

    // 0x180600c6b: or rcx, r15
    rcx = v8500;

    // 0x180600c76: add rax, rsi
    rax = v8470;

    // 0x180600c7d: mov eax, ebx
    rax = t215;

    // 0x180600c84: mov rdx, rax
    rdx = v8544;

    // 0x180600c87: or rdx, rcx
    rdx = t216;

    // 0x180600c8a: neg rdx
    rdx = t217;

    // 0x180600c8d: add rdx, rax
    rdx = t218;

    // 0x180600c90: add rdx, 0x1ff
    rdx = t219;

    // 0x180600c97: add rax, rcx
    rax = t220;

    // 0x180600c9f: setb sil
    rsi = t221;

    // 0x180600ca6: sbb esi, 0
    rsi = t222;

    // 0x180600cb3: and r11, rdx
    r11 = t223;

    // 0x180600cb6: shl rsi, 0x26
    rsi = t224;

    // 0x180600cba: or r11, rsi
    r11 = t225;

    // 0x180600cc7: add rax, qword ptr [rbp - 0x30]
    rax = t226;

    // 0x180600d00: lea r12, [r8 + rcx]
    r12 = v8702;

    // 0x180600d04: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6914;

    // 0x180600d0c: sub r8, r12
    r8 = v8698;

    // 0x180600d19: add rdx, r8
    rdx = v8720;

    // 0x180600d24: mov rdi, r10
    rdi = v7747;

    // 0x180600d27: or rdi, r15
    rdi = v8500;

    // 0x180600d2a: mov rax, qword ptr [rbp - 0xa0]
    rax = v7687;

    // 0x180600d31: or rax, rdi
    rax = v8747;

    // 0x180600d34: sub r13, r11
    r13 = t227;

    // 0x180600d48: sub r10, r11
    r10 = t228;

    // 0x180600d4b: sub r10, rax
    r10 = v8784;

    // 0x180600d58: add r15, r10
    r15 = t229;

    // 0x180600d5b: lea r10, [rax + r11]
    r10 = v8639;

    // 0x180600d5f: sub r13, rax
    r13 = v8763;

    // 0x180600d62: mov r11, r15
    r11 = v8802;

    // 0x180600d65: mov rdx, qword ptr [rbp - 8]
    rdx = v7705;

    // 0x180600d6d: add r10, r11
    r10 = v8810;

    // 0x180600d70: sub r13, r11
    r13 = v8812;

    // 0x180600d73: sub r15, r11
    r15 = v8802;

    // 0x180600d76: mov r14, qword ptr [rbp - 0x40]
    r14 = v7402;

    // 0x180600d7e: add r10, r13
    r10 = v8828;

    // 0x180600d81: sub r15, r13
    r15 = v8844;

    // 0x180600d84: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7652;

    // 0x180600d8c: add r15, r10
    r15 = v8858;

    // 0x180600d93: or rdi, rcx
    rdi = v8706;

    // 0x180600d96: mov eax, dword ptr [rbp - 0x18]
    rax = t160;

    // 0x180600d99: not al
    rax = t230;

    // 0x180600d9b: movzx ebx, al
    rbx = t231;

    // 0x180600d9e: and ebx, 1
    rbx = t232;

    // 0x180600da1: or rbx, qword ptr [rbp - 0xf8]
    rbx = t233;

    // 0x180600da8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7918;

    // 0x180600daf: mov r10, rcx
    r10 = v8929;

    // 0x180600db2: mov r15, rcx
    r15 = v8929;

    // 0x180600db9: mov rax, qword ptr [rbp - 0xf0]
    rax = v6157;

    // 0x180600dc0: sub rcx, rax
    rcx = t234;

    // 0x180600dc3: or rbx, rdx
    rbx = v8922;

    // 0x180600dc6: mov r13, qword ptr [rbp - 0xb8]
    r13 = v7729;

    // 0x180600dcd: or rbx, r13
    rbx = v8956;

    // 0x180600dd0: or r13, rdx
    r13 = v8822;

    // 0x180600dd7: mov r9, qword ptr [rbp - 0x68]
    r9 = v7903;

    // 0x180600ddb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7849;

    // 0x180600de2: sub rdx, r9
    rdx = v8985;

    // 0x180600de5: mov rcx, rdi
    rcx = v8899;

    // 0x180600dec: add r13, rax
    r13 = v8946;

    // 0x180600def: sub rax, r9
    rax = v8946;

    // 0x180600df2: sub rax, rcx
    rax = v9009;

    // 0x180600df5: mov r11, qword ptr [rbp - 0x48]
    r11 = v7670;

    // 0x180600dfd: add rax, rcx
    rax = v8997;

    // 0x180600e00: sub r10, r9
    r10 = v8931;

    // 0x180600e07: sub r10, rax
    r10 = v9039;

    // 0x180600e0a: sub rdx, rax
    rdx = v8987;

    // 0x180600e0d: add rax, r9
    rax = v8983;

    // 0x180600e10: mov rcx, r10
    rcx = v9051;

    // 0x180600e13: mov r9, qword ptr [rbp - 8]
    r9 = v7705;

    // 0x180600e1b: add rax, rcx
    rax = v9079;

    // 0x180600e1e: sub rdx, rcx
    rdx = v9059;

    // 0x180600e21: sub r10, rcx
    r10 = v9051;

    // 0x180600e28: add rax, rdx
    rax = v9107;

    // 0x180600e2b: sub r10, rdx
    r10 = v9099;

    // 0x180600e32: add r10, rax
    r10 = v9111;

    // 0x180600e35: mov rax, qword ptr [rbp - 0x10]
    rax = v6213;

    // 0x180600e47: mov r14, qword ptr [rbp - 0x50]
    r14 = v6170;

    // 0x180600e4e: mov rax, qword ptr [rbp - 0xc8]
    rax = v7862;

    // 0x180600e55: sub rax, rsi
    rax = t235;

    // 0x180600e62: add rcx, rax
    rcx = t236;

    // 0x180600e76: add rsi, rdi
    rsi = v9156;

    // 0x180600e9d: sub r10, rax
    r10 = v9235;

    // 0x180600ead: sub rcx, rax
    rcx = v9175;

    // 0x180600eb0: sub rcx, rdi
    rcx = v9261;

    // 0x180600eb3: add rax, rsi
    rax = v9196;

    // 0x180600eb6: mov rsi, rdx
    rsi = v9253;

    // 0x180600ebd: sub rcx, rsi
    rcx = v9269;

    // 0x180600ec0: sub rdx, rsi
    rdx = v9253;

    // 0x180600ec3: add rax, rsi
    rax = v9277;

    // 0x180600ec6: mov r9, qword ptr [rbp - 0x40]
    r9 = v7402;

    // 0x180600ece: sub rdx, rcx
    rdx = v9299;

    // 0x180600ed1: add rax, rcx
    rax = v9307;

    // 0x180600ee6: add rcx, rdx
    rcx = v9339;

    // 0x180600ee9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6213;

    // 0x180600ef4: mov rax, qword ptr [rbp - 0xd0]
    rax = v7875;

    // 0x180600efb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8470;

    // 0x180600f02: sub rax, rcx
    rax = t237;

    // 0x180600f0a: add rax, rcx
    rax = v9374;

    // 0x180600f21: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7888;

    // 0x180600f42: xor r15, rax
    r15 = v9436;

    // 0x180600f49: mov rcx, r15
    rcx = v9445;

    // 0x180600f50: mov rdx, r15
    rdx = v9445;

    // 0x180600f67: mov r11, qword ptr [rbp - 0x18]
    r11 = v8929;

    // 0x180600f6b: xor r11, rsi
    r11 = v9481;

    // 0x180600f72: mov rcx, r11
    rcx = v9492;

    // 0x180600f79: mov rdi, r11
    rdi = v9492;

    // 0x180600fac: mov r15, qword ptr [rbp - 0x78]
    r15 = v8730;

    // 0x180600fb0: sub r8, r15
    r8 = v8712;

    // 0x180600fbd: add rcx, r8
    rcx = v9568;

    // 0x180600fc5: sub r8, rcx
    r8 = v9560;

    // 0x180600fd2: add r11, r8
    r11 = v9590;

    // 0x180600fd5: mov rax, qword ptr [rbp - 8]
    rax = v7705;

    // 0x180600fe1: add r10, rax
    r10 = v9416;

    // 0x180600ff4: sub r14, rax
    r14 = v9428;

    // 0x180600ff7: mov rdx, r9
    rdx = v9315;

    // 0x180600ffe: add r10, rsi
    r10 = v9610;

    // 0x180601001: sub r14, rsi
    r14 = v9636;

    // 0x180601004: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7652;

    // 0x18060100c: add r14, r10
    r14 = v9650;

    // 0x18060100f: mov r10, qword ptr [rbp - 0x10]
    r10 = v6213;

    // 0x180601021: mov rax, qword ptr [rbp - 0xe0]
    rax = v7792;

    // 0x18060102f: add rbx, qword ptr [rbp - 0x68]
    rbx = v7903;

    // 0x18060103a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7834;

    // 0x18060103e: mov rax, qword ptr [rbp - 0x28]
    rax = v8196;

    // 0x180601042: add rax, rbx
    rax = t238;

    // 0x180601045: mov r9, qword ptr [rbp - 0x80]
    r9 = v8666;

    // 0x180601049: sub rax, r9
    rax = v9740;

    // 0x18060104c: mov rsi, rax
    rsi = v9750;

    // 0x180601059: add rax, rsi
    rax = t239;

    // 0x180601060: mov rsi, rdx
    rsi = v9644;

    // 0x180601063: add rax, r9
    rax = v9748;

    // 0x180601070: add rdx, rax
    rdx = v9784;

    // 0x18060107a: add rdx, rax
    rdx = v9786;

    // 0x180601084: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8305;

    // 0x18060108b: mov r9, qword ptr [rbp - 0x30]
    r9 = v8681;

    // 0x18060108f: sub rdx, r9
    rdx = v9825;

    // 0x18060109c: add rax, rdx
    rax = t240;

    // 0x18060109f: add r9, rbx
    r9 = v9736;

    // 0x1806010ac: add rdx, r9
    rdx = t241;

    // 0x1806010b3: add rdx, rax
    rdx = v9857;

    // 0x1806010bd: sub r8, r11
    r8 = v9582;

    // 0x1806010ca: add rax, r8
    rax = v9896;

    // 0x1806010d1: sub r8, rax
    r8 = v9888;

    // 0x1806010de: add r8, rdx
    r8 = v9918;

    // 0x1806010e5: add r12, qword ptr [rbp - 0xe8]
    r12 = v7815;

    // 0x1806010ec: add r12, r15
    r12 = v9932;

    // 0x1806010ef: add r12, rcx
    r12 = v9940;

    // 0x1806010f2: add r12, r11
    r12 = v9948;

    // 0x1806010f5: add r12, rax
    r12 = v9956;

    // 0x1806010f8: add r12, r8
    r12 = v9964;

    // 0x180601108: add rax, qword ptr [rbp - 0xc0]
    rax = t242;

    // 0x18060110f: mov r12, r10
    r12 = v9680;

    // 0x180601119: pop rbp
    rbp = v6128;

    // 0x1803f181c: mov rsp, r12
    rsp = v9998;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8524;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8880;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9131;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9351;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9388;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9672;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9001;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9704;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9717;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5765;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v10054;

    // 0x180185f4a: mov rdi, rcx
    rdi = v10040;

    // 0x180185f57: mov r15, rcx
    r15 = v10040;

    // 0x180185f5e: mov r13, r15
    r13 = v10204;

    // 0x180185f65: mov rbx, r15
    rbx = v10204;

    // 0x180185f6c: mov r12, r13
    r12 = v10210;

    // 0x180185f74: xor r12, r15
    r12 = v10230;

    // 0x180185f7b: xor r12, rdi
    r12 = v10244;

    // 0x180185f7e: shl rsi, 9
    rsi = t243;

    // 0x180185f82: or rsi, r8
    rsi = t244;

    // 0x180185f99: shr r13, cl
    r13 = 0x0;

    // 0x180185f9c: xor r15, r13
    r15 = v10204;

    // 0x180185fa3: xor r15, rdi
    r15 = v10286;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18018602e: xor r8, rdi
    r8 = v10375;

    // 0x180186031: xor r8, rax
    r8 = v10377;

    // 0x18018603e: imul rax, r12
    rax = 0x0;

    // 0x180186049: sub r9, rax
    r9 = v10397;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee7f = t252;
    *(uint8_t*)0x7fff001fee7e = t253;
    *(uint8_t*)0x7fff001fee7d = t254;
    *(uint8_t*)0x7fff001fee7c = t255;
    *(uint8_t*)0x7fff001fee7b = t256;
    *(uint8_t*)0x7fff001fee7a = t257;
    *(uint8_t*)0x7fff001fee79 = t258;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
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
    *(uint8_t*)0x7fff001feebf = t266;
    *(uint8_t*)0x7fff001feebe = t267;
    *(uint8_t*)0x7fff001feebd = t268;
    *(uint8_t*)0x7fff001feebc = t269;
    *(uint8_t*)0x7fff001feebb = t270;
    *(uint8_t*)0x7fff001feeba = t271;
    *(uint8_t*)0x7fff001feeb9 = t272;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t273;
    *(uint8_t*)0x7fff001feec6 = t274;
    *(uint8_t*)0x7fff001feec5 = t275;
    *(uint8_t*)0x7fff001feec4 = t276;
    *(uint8_t*)0x7fff001feec3 = t277;
    *(uint8_t*)0x7fff001feec2 = t278;
    *(uint8_t*)0x7fff001feec1 = t279;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t280;
    *(uint8_t*)0x7fff001feee6 = t281;
    *(uint8_t*)0x7fff001feee5 = t282;
    *(uint8_t*)0x7fff001feee4 = t283;
    *(uint8_t*)0x7fff001feee3 = t284;
    *(uint8_t*)0x7fff001feee2 = t285;
    *(uint8_t*)0x7fff001feee1 = t286;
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
    *(uint8_t*)0x7fff001feeff = t287;
    *(uint8_t*)0x7fff001feefe = t288;
    *(uint8_t*)0x7fff001feefd = t289;
    *(uint8_t*)0x7fff001feefc = t290;
    *(uint8_t*)0x7fff001feefb = t291;
    *(uint8_t*)0x7fff001feefa = t292;
    *(uint8_t*)0x7fff001feef9 = t293;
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
    *(uint8_t*)0x7fff001fef0f = t294;
    *(uint8_t*)0x7fff001fef0e = t295;
    *(uint8_t*)0x7fff001fef0d = t296;
    *(uint8_t*)0x7fff001fef0c = t297;
    *(uint8_t*)0x7fff001fef0b = t298;
    *(uint8_t*)0x7fff001fef0a = t299;
    *(uint8_t*)0x7fff001fef09 = t300;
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
    *(uint8_t*)0x7fff001fef37 = t301;
    *(uint8_t*)0x7fff001fef36 = t302;
    *(uint8_t*)0x7fff001fef35 = t303;
    *(uint8_t*)0x7fff001fef34 = t304;
    *(uint8_t*)0x7fff001fef33 = t305;
    *(uint8_t*)0x7fff001fef32 = t306;
    *(uint8_t*)0x7fff001fef31 = t307;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef7f = t315;
    *(uint8_t*)0x7fff001fef7e = t316;
    *(uint8_t*)0x7fff001fef7d = t317;
    *(uint8_t*)0x7fff001fef7c = t318;
    *(uint8_t*)0x7fff001fef7b = t319;
    *(uint8_t*)0x7fff001fef7a = t320;
    *(uint8_t*)0x7fff001fef79 = t321;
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
    *(uint8_t*)0x7fff001fefbf = t322;
    *(uint8_t*)0x7fff001fefbe = t323;
    *(uint8_t*)0x7fff001fefbd = t324;
    *(uint8_t*)0x7fff001fefbc = t325;
    *(uint8_t*)0x7fff001fefbb = t326;
    *(uint8_t*)0x7fff001fefba = t327;
    *(uint8_t*)0x7fff001fefb9 = t328;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a9cf0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18141e75f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18141e76d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18141e782: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180f896b0: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f896c3: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t329;
    *(uint8_t*)0x7fff001fed26 = t330;
    *(uint8_t*)0x7fff001fed25 = t331;
    *(uint8_t*)0x7fff001fed24 = t332;
    *(uint8_t*)0x7fff001fed23 = t333;
    *(uint8_t*)0x7fff001fed22 = t334;
    *(uint8_t*)0x7fff001fed21 = t335;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x180f896d2: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x43;
    *(uint8_t*)0x7fff001fed16 = 0xb2;
    *(uint8_t*)0x7fff001fed15 = 0x39;
    *(uint8_t*)0x7fff001fed14 = 0x82;
    *(uint8_t*)0x7fff001fed13 = 0xea;
    *(uint8_t*)0x7fff001fed12 = 0xdb;
    *(uint8_t*)0x7fff001fed11 = 0x76;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x180f896ed: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf87395b6958e424d;

    // 0x180f896f3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2850;

    // 0x180f89706: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf87395b6958e424e;

    // 0x180f89709: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x180f89729: mov dword ptr [rbp - 4], eax
    *(uint32_t*)0x7fff001fee2c = 0x3ab6dda;

    // 0x180f89742: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2956;

    // 0x180f89750: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd916f3f03d28f57b;

    // 0x180f89763: cmp r10, r8
    *(bytes<0>*)<sym> = 0xd916f3f03d28f57c;

    // 0x180f8976c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3006;

    // 0x180f89778: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t336;
    *(uint8_t*)0x7fff001fed2e = t337;
    *(uint8_t*)0x7fff001fed2d = t338;
    *(uint8_t*)0x7fff001fed2c = t339;
    *(uint8_t*)0x7fff001fed2b = t340;
    *(uint8_t*)0x7fff001fed2a = t341;
    *(uint8_t*)0x7fff001fed29 = t342;
    *(uint64_t*)0x7fff001fed28 = v3021;

    // 0x180f8981c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t343;
    *(uint8_t*)0x7fff001fedd6 = t344;
    *(uint8_t*)0x7fff001fedd5 = t345;
    *(uint8_t*)0x7fff001fedd4 = t346;
    *(uint8_t*)0x7fff001fedd3 = t347;
    *(uint8_t*)0x7fff001fedd2 = t348;
    *(uint8_t*)0x7fff001fedd1 = t349;
    *(uint64_t*)0x7fff001fedd0 = v3221;

    // 0x180f89842: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3272;

    // 0x180f89887: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3359;

    // 0x180f898cd: cmp r14, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x180f898d3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3461;

    // 0x180f898df: and eax, r10d
    *(bytes<0>*)<sym> = t351;

    // 0x180f898e2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t352;
    *(uint8_t*)0x7fff001feda6 = t353;
    *(uint8_t*)0x7fff001feda5 = t354;
    *(uint8_t*)0x7fff001feda4 = t355;
    *(uint8_t*)0x7fff001feda3 = t356;
    *(uint8_t*)0x7fff001feda2 = t357;
    *(uint8_t*)0x7fff001feda1 = t358;
    *(uint64_t*)0x7fff001feda0 = v3479;

    // 0x180f898f3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3503;

    // 0x180f899cf: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3749;

    // 0x180f89a1a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x97162e6d3cf4fb2c;

    // 0x180f89a2e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3856;

    // 0x180f89a4d: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x180f89a68: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t359;
    *(uint8_t*)0x7fff001fedc6 = t360;
    *(uint8_t*)0x7fff001fedc5 = t361;
    *(uint8_t*)0x7fff001fedc4 = t362;
    *(uint8_t*)0x7fff001fedc3 = t363;
    *(uint8_t*)0x7fff001fedc2 = t364;
    *(uint8_t*)0x7fff001fedc1 = t365;
    *(uint64_t*)0x7fff001fedc0 = v3535;

    // 0x180f89a6f: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v3762;

    // 0x180f89b24: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t366;
    *(uint8_t*)0x7fff001fedee = t367;
    *(uint8_t*)0x7fff001feded = t368;
    *(uint8_t*)0x7fff001fedec = t369;
    *(uint8_t*)0x7fff001fedeb = t370;
    *(uint8_t*)0x7fff001fedea = t371;
    *(uint8_t*)0x7fff001fede9 = t372;
    *(uint64_t*)0x7fff001fede8 = v4095;

    // 0x180f89b39: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v4193;

    // 0x180f89b51: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4221;

    // 0x180f89b5c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t373;
    *(uint8_t*)0x7fff001fed3e = t374;
    *(uint8_t*)0x7fff001fed3d = t375;
    *(uint8_t*)0x7fff001fed3c = t376;
    *(uint8_t*)0x7fff001fed3b = t377;
    *(uint8_t*)0x7fff001fed3a = t378;
    *(uint8_t*)0x7fff001fed39 = t379;
    *(uint64_t*)0x7fff001fed38 = v4234;

    // 0x180f89b78: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v4259;

    // 0x180f89b7f: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4257;

    // 0x180f89bcb: cmp r10, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x180f89bde: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4379;

    // 0x180f89bf8: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4408;

    // 0x180f89c0f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4443;

    // 0x180f89c1b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t381;
    *(uint8_t*)0x7fff001fedce = t382;
    *(uint8_t*)0x7fff001fedcd = t383;
    *(uint8_t*)0x7fff001fedcc = t384;
    *(uint8_t*)0x7fff001fedcb = t385;
    *(uint8_t*)0x7fff001fedca = t386;
    *(uint8_t*)0x7fff001fedc9 = t387;
    *(uint64_t*)0x7fff001fedc8 = v4465;

    // 0x180f89c26: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4485;

    // 0x180f89c98: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4602;

    // 0x180f89cb5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t388;
    *(uint8_t*)0x7fff001fede6 = t389;
    *(uint8_t*)0x7fff001fede5 = t390;
    *(uint8_t*)0x7fff001fede4 = t391;
    *(uint8_t*)0x7fff001fede3 = t392;
    *(uint8_t*)0x7fff001fede2 = t393;
    *(uint8_t*)0x7fff001fede1 = t394;
    *(uint64_t*)0x7fff001fede0 = v4628;

    // 0x180f89cc0: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v4645;

    // 0x180f89ccb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t395;
    *(uint8_t*)0x7fff001fed76 = t396;
    *(uint8_t*)0x7fff001fed75 = t397;
    *(uint8_t*)0x7fff001fed74 = t398;
    *(uint8_t*)0x7fff001fed73 = t399;
    *(uint8_t*)0x7fff001fed72 = t400;
    *(uint8_t*)0x7fff001fed71 = t401;
    *(uint64_t*)0x7fff001fed70 = v4658;

    // 0x180f89cd9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t402;
    *(uint8_t*)0x7fff001fed6e = t403;
    *(uint8_t*)0x7fff001fed6d = t404;
    *(uint8_t*)0x7fff001fed6c = t405;
    *(uint8_t*)0x7fff001fed6b = t406;
    *(uint8_t*)0x7fff001fed6a = t407;
    *(uint8_t*)0x7fff001fed69 = t408;
    *(uint64_t*)0x7fff001fed68 = v4671;

    // 0x180f89ce9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4686;

    // 0x180f89cfa: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4707;

    // 0x180f89d0e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4727;

    // 0x180f89d1c: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4643;

    // 0x180f89d2d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4774;

    // 0x180f89d5e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4816;

    // 0x180f89d8f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4853;

    // 0x180f89d99: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t409;
    *(uint8_t*)0x7fff001fed96 = t410;
    *(uint8_t*)0x7fff001fed95 = t411;
    *(uint8_t*)0x7fff001fed94 = t412;
    *(uint8_t*)0x7fff001fed93 = t413;
    *(uint8_t*)0x7fff001fed92 = t414;
    *(uint8_t*)0x7fff001fed91 = t415;
    *(uint64_t*)0x7fff001fed90 = v4870;

    // 0x180f89e03: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4985;

    // 0x180f89e26: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5020;

    // 0x180f89e3b: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t416;
    *(uint8_t*)0x7fff001fedee = t417;
    *(uint8_t*)0x7fff001feded = t418;
    *(uint8_t*)0x7fff001fedec = t419;
    *(uint8_t*)0x7fff001fedeb = t420;
    *(uint8_t*)0x7fff001fedea = t421;
    *(uint8_t*)0x7fff001fede9 = t422;
    *(uint64_t*)0x7fff001fede8 = v5061;

    // 0x180f89eae: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t423;
    *(uint8_t*)0x7fff001fedc6 = t424;
    *(uint8_t*)0x7fff001fedc5 = t425;
    *(uint8_t*)0x7fff001fedc4 = t426;
    *(uint8_t*)0x7fff001fedc3 = t427;
    *(uint8_t*)0x7fff001fedc2 = t428;
    *(uint8_t*)0x7fff001fedc1 = t429;
    *(uint64_t*)0x7fff001fedc0 = v5204;

    // 0x180f89eb6: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t423;
    *(uint8_t*)0x7fff001fee46 = t424;
    *(uint8_t*)0x7fff001fee45 = t425;
    *(uint8_t*)0x7fff001fee44 = t426;
    *(uint8_t*)0x7fff001fee43 = t427;
    *(uint8_t*)0x7fff001fee42 = t428;
    *(uint8_t*)0x7fff001fee41 = t429;
    *(uint64_t*)0x7fff001fee40 = v5204;

    // 0x180f89eb9: mov qword ptr [r15 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t430;
    *(uint8_t*)0x7fff001fee7e = t431;
    *(uint8_t*)0x7fff001fee7d = t432;
    *(uint8_t*)0x7fff001fee7c = t433;
    *(uint8_t*)0x7fff001fee7b = t434;
    *(uint8_t*)0x7fff001fee7a = t435;
    *(uint8_t*)0x7fff001fee79 = t436;
    *(uint64_t*)0x7fff001fee78 = v4598;

    // 0x180f89f0e: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t437;
    *(uint8_t*)0x7fff001feebe = t438;
    *(uint8_t*)0x7fff001feebd = t439;
    *(uint8_t*)0x7fff001feebc = t440;
    *(uint8_t*)0x7fff001feebb = t441;
    *(uint8_t*)0x7fff001feeba = t442;
    *(uint8_t*)0x7fff001feeb9 = t443;
    *(uint64_t*)0x7fff001feeb8 = v5331;

    // 0x180f89f1a: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t444;
    *(uint8_t*)0x7fff001fee1e = t445;
    *(uint8_t*)0x7fff001fee1d = t446;
    *(uint8_t*)0x7fff001fee1c = t447;
    *(uint8_t*)0x7fff001fee1b = t448;
    *(uint8_t*)0x7fff001fee1a = t449;
    *(uint8_t*)0x7fff001fee19 = t450;
    *(uint64_t*)0x7fff001fee18 = v5352;

    // 0x180f89fb5: mov qword ptr [r15 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t451;
    *(uint8_t*)0x7fff001feec6 = t452;
    *(uint8_t*)0x7fff001feec5 = t453;
    *(uint8_t*)0x7fff001feec4 = t454;
    *(uint8_t*)0x7fff001feec3 = t455;
    *(uint8_t*)0x7fff001feec2 = t456;
    *(uint8_t*)0x7fff001feec1 = t457;
    *(uint64_t*)0x7fff001feec0 = v5531;

    // 0x180f8a021: mov qword ptr [r15 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t458;
    *(uint8_t*)0x7fff001fef7e = t459;
    *(uint8_t*)0x7fff001fef7d = t460;
    *(uint8_t*)0x7fff001fef7c = t461;
    *(uint8_t*)0x7fff001fef7b = t462;
    *(uint8_t*)0x7fff001fef7a = t463;
    *(uint8_t*)0x7fff001fef79 = t464;
    *(uint64_t*)0x7fff001fef78 = v5615;

    // 0x180f8a08e: mov qword ptr [r15 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v5746;

    // 0x180f8a099: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t465;
    *(uint8_t*)0x7fff001fefbe = t466;
    *(uint8_t*)0x7fff001fefbd = t467;
    *(uint8_t*)0x7fff001fefbc = t468;
    *(uint8_t*)0x7fff001fefbb = t469;
    *(uint8_t*)0x7fff001fefba = t470;
    *(uint8_t*)0x7fff001fefb9 = t471;
    *(uint64_t*)0x7fff001fefb8 = v5765;

    // 0x180f8a111: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t472;
    *(uint8_t*)0x7fff001fefde = t473;
    *(uint8_t*)0x7fff001fefdd = t474;
    *(uint8_t*)0x7fff001fefdc = t475;
    *(uint8_t*)0x7fff001fefdb = t476;
    *(uint8_t*)0x7fff001fefda = t477;
    *(uint8_t*)0x7fff001fefd9 = t478;
    *(uint64_t*)0x7fff001fefd8 = v5894;

    // 0x180f8a146: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5957;

    // 0x1806004c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v6128;

    // 0x1806004db: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t486;
    *(uint8_t*)0x7fff001fed46 = t487;
    *(uint8_t*)0x7fff001fed45 = t488;
    *(uint8_t*)0x7fff001fed44 = t489;
    *(uint8_t*)0x7fff001fed43 = t490;
    *(uint8_t*)0x7fff001fed42 = t491;
    *(uint8_t*)0x7fff001fed41 = t492;
    *(uint64_t*)0x7fff001fed40 = v6157;

    // 0x180600503: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xde2f32765d9ac6d5;

    // 0x18060050a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6198;

    // 0x180600521: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xde2f32765d9ac6d6;

    // 0x180600532: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v6213;

    // 0x180600536: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t493;
    *(uint8_t*)0x7fff001fee06 = t494;
    *(uint8_t*)0x7fff001fee05 = t495;
    *(uint8_t*)0x7fff001fee04 = t496;
    *(uint8_t*)0x7fff001fee03 = t497;
    *(uint8_t*)0x7fff001fee02 = t498;
    *(uint8_t*)0x7fff001fee01 = t499;
    *(uint64_t*)0x7fff001fee00 = v6232;

    // 0x18060053a: shr ecx, 6
    *(bytes<0>*)<sym> = t500;

    // 0x18060053d: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t501;
    *(uint8_t*)0x7fff001fee1a = t502;
    *(uint8_t*)0x7fff001fee19 = t503;
    *(uint32_t*)0x7fff001fee18 = v6258;

    // 0x180600542: and edx, 1
    *(bytes<0>*)<sym> = t504;

    // 0x18060057d: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x7c4806bb95a8a648;

    // 0x18060063f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6459;

    // 0x180600691: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfe9e5c0207c470bd;

    // 0x18060069e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6696;

    // 0x18060074c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x19;
    *(uint8_t*)0x7fff001fede6 = 0xee;
    *(uint8_t*)0x7fff001fede5 = 0xca;
    *(uint8_t*)0x7fff001fede4 = 0x53;
    *(uint8_t*)0x7fff001fede3 = 0x5d;
    *(uint8_t*)0x7fff001fede2 = 0xe7;
    *(uint8_t*)0x7fff001fede1 = 0x4f;
    *(uint64_t*)0x7fff001fede0 = v6170;

    // 0x180600753: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6914;

    // 0x18060079b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x897df2f880f53d2e;

    // 0x1806007d0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7069;

    // 0x180600860: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v6354;

    // 0x1806008ac: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806008eb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7402;

    // 0x1806009bb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7652;

    // 0x1806009c3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7670;

    // 0x1806009d1: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7687;

    // 0x1806009dc: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7705;

    // 0x1806009ec: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7729;

    // 0x180600a00: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v7756;

    // 0x180600a2b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t505;
    *(uint8_t*)0x7fff001fed56 = t506;
    *(uint8_t*)0x7fff001fed55 = t507;
    *(uint8_t*)0x7fff001fed54 = t508;
    *(uint8_t*)0x7fff001fed53 = t509;
    *(uint8_t*)0x7fff001fed52 = t510;
    *(uint8_t*)0x7fff001fed51 = t511;
    *(uint64_t*)0x7fff001fed50 = v7792;

    // 0x180600a48: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v7815;

    // 0x180600a52: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t512;
    *(uint8_t*)0x7fff001fedc6 = t513;
    *(uint8_t*)0x7fff001fedc5 = t514;
    *(uint8_t*)0x7fff001fedc4 = t515;
    *(uint8_t*)0x7fff001fedc3 = t516;
    *(uint8_t*)0x7fff001fedc2 = t517;
    *(uint8_t*)0x7fff001fedc1 = t518;
    *(uint64_t*)0x7fff001fedc0 = v7834;

    // 0x180600a5e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t519;
    *(uint8_t*)0x7fff001fed8e = t520;
    *(uint8_t*)0x7fff001fed8d = t521;
    *(uint8_t*)0x7fff001fed8c = t522;
    *(uint8_t*)0x7fff001fed8b = t523;
    *(uint8_t*)0x7fff001fed8a = t524;
    *(uint8_t*)0x7fff001fed89 = t525;
    *(uint64_t*)0x7fff001fed88 = v7849;

    // 0x180600a6c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t526;
    *(uint8_t*)0x7fff001fed6e = t527;
    *(uint8_t*)0x7fff001fed6d = t528;
    *(uint8_t*)0x7fff001fed6c = t529;
    *(uint8_t*)0x7fff001fed6b = t530;
    *(uint8_t*)0x7fff001fed6a = t531;
    *(uint8_t*)0x7fff001fed69 = t532;
    *(uint64_t*)0x7fff001fed68 = v7862;

    // 0x180600a7a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t533;
    *(uint8_t*)0x7fff001fed66 = t534;
    *(uint8_t*)0x7fff001fed65 = t535;
    *(uint8_t*)0x7fff001fed64 = t536;
    *(uint8_t*)0x7fff001fed63 = t537;
    *(uint8_t*)0x7fff001fed62 = t538;
    *(uint8_t*)0x7fff001fed61 = t539;
    *(uint64_t*)0x7fff001fed60 = v7875;

    // 0x180600a88: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v7888;

    // 0x180600a9d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7903;

    // 0x180600ae1: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7918;

    // 0x180600b9a: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x8e;
    *(uint8_t*)0x7fff001fee0e = 0xe7;
    *(uint8_t*)0x7fff001fee0d = 0x66;
    *(uint8_t*)0x7fff001fee0c = 0x27;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x4f;
    *(uint8_t*)0x7fff001fee09 = 0x32;
    *(uint64_t*)0x7fff001fee08 = v8196;

    // 0x180600beb: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t540;
    *(uint8_t*)0x7fff001fed86 = t541;
    *(uint8_t*)0x7fff001fed85 = t542;
    *(uint8_t*)0x7fff001fed84 = t543;
    *(uint8_t*)0x7fff001fed83 = t544;
    *(uint8_t*)0x7fff001fed82 = t545;
    *(uint8_t*)0x7fff001fed81 = t546;
    *(uint64_t*)0x7fff001fed80 = v8305;

    // 0x180600c35: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t547;
    *(uint8_t*)0x7fff001fed76 = t548;
    *(uint8_t*)0x7fff001fed75 = t549;
    *(uint8_t*)0x7fff001fed74 = t550;
    *(uint8_t*)0x7fff001fed73 = t551;
    *(uint8_t*)0x7fff001fed72 = t552;
    *(uint8_t*)0x7fff001fed71 = t553;
    *(uint64_t*)0x7fff001fed70 = v8417;

    // 0x180600c40: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t547;
    *(uint8_t*)0x7fff001fee46 = t548;
    *(uint8_t*)0x7fff001fee45 = t549;
    *(uint8_t*)0x7fff001fee44 = t550;
    *(uint8_t*)0x7fff001fee43 = t551;
    *(uint8_t*)0x7fff001fee42 = t552;
    *(uint8_t*)0x7fff001fee41 = t553;
    *(uint64_t*)0x7fff001fee40 = v8417;

    // 0x180600c56: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t554;
    *(uint8_t*)0x7fff001feda6 = t555;
    *(uint8_t*)0x7fff001feda5 = t556;
    *(uint8_t*)0x7fff001feda4 = t557;
    *(uint8_t*)0x7fff001feda3 = t558;
    *(uint8_t*)0x7fff001feda2 = t559;
    *(uint8_t*)0x7fff001feda1 = t560;
    *(uint64_t*)0x7fff001feda0 = v8470;

    // 0x180600c6e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8502;

    // 0x180600c79: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t561;
    *(uint8_t*)0x7fff001fee4e = t562;
    *(uint8_t*)0x7fff001fee4d = t563;
    *(uint8_t*)0x7fff001fee4c = t564;
    *(uint8_t*)0x7fff001fee4b = t565;
    *(uint8_t*)0x7fff001fee4a = t566;
    *(uint8_t*)0x7fff001fee49 = t567;
    *(uint64_t*)0x7fff001fee48 = v8524;

    // 0x180600c7d: mov eax, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x180600c9c: cmp rax, rcx
    *(bytes<0>*)<sym> = t569;

    // 0x180600ca3: cmp rax, rdx
    *(bytes<0>*)<sym> = t570;

    // 0x180600ca6: sbb esi, 0
    *(bytes<0>*)<sym> = t571;

    // 0x180600cdc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8666;

    // 0x180600ce4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8681;

    // 0x180600d20: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8730;

    // 0x180600d8f: mov qword ptr [r9 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t572;
    *(uint8_t*)0x7fff001fee7e = t573;
    *(uint8_t*)0x7fff001fee7d = t574;
    *(uint8_t*)0x7fff001fee7c = t575;
    *(uint8_t*)0x7fff001fee7b = t576;
    *(uint8_t*)0x7fff001fee7a = t577;
    *(uint8_t*)0x7fff001fee79 = t578;
    *(uint64_t*)0x7fff001fee78 = v8880;

    // 0x180600d9b: movzx ebx, al
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x180600d9e: and ebx, 1
    *(bytes<0>*)<sym> = t581;

    // 0x180600db5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8929;

    // 0x180600e39: mov qword ptr [rax + 0x78], r10
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9131;

    // 0x180600eed: mov qword ptr [rdx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x6;
    *(uint8_t*)0x7fff001feec1 = 0x51;
    *(uint64_t*)0x7fff001feec0 = v9351;

    // 0x180600f0d: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t582;
    *(uint8_t*)0x7fff001fef0e = t583;
    *(uint8_t*)0x7fff001fef0d = t584;
    *(uint8_t*)0x7fff001fef0c = t585;
    *(uint8_t*)0x7fff001fef0b = t586;
    *(uint8_t*)0x7fff001fef0a = t587;
    *(uint8_t*)0x7fff001fef09 = t588;
    *(uint64_t*)0x7fff001fef08 = v9388;

    // 0x180601013: mov qword ptr [r10 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9672;

    // 0x18060101a: mov qword ptr [r10 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t589;
    *(uint8_t*)0x7fff001fef66 = t590;
    *(uint8_t*)0x7fff001fef65 = t591;
    *(uint8_t*)0x7fff001fef64 = t592;
    *(uint8_t*)0x7fff001fef63 = t593;
    *(uint8_t*)0x7fff001fef62 = t594;
    *(uint8_t*)0x7fff001fef61 = t595;
    *(uint64_t*)0x7fff001fef60 = v9001;

    // 0x180601028: mov qword ptr [r10 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t596;
    *(uint8_t*)0x7fff001fef7e = t597;
    *(uint8_t*)0x7fff001fef7d = t598;
    *(uint8_t*)0x7fff001fef7c = t599;
    *(uint8_t*)0x7fff001fef7b = t600;
    *(uint8_t*)0x7fff001fef7a = t601;
    *(uint8_t*)0x7fff001fef79 = t602;
    *(uint64_t*)0x7fff001fef78 = v9704;

    // 0x180601033: mov qword ptr [r10 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9717;

    // 0x18060107d: mov qword ptr [r10 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9806;

    // 0x1806010b6: mov qword ptr [r10 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t603;
    *(uint8_t*)0x7fff001fefe6 = t604;
    *(uint8_t*)0x7fff001fefe5 = t605;
    *(uint8_t*)0x7fff001fefe4 = t606;
    *(uint8_t*)0x7fff001fefe3 = t607;
    *(uint8_t*)0x7fff001fefe2 = t608;
    *(uint8_t*)0x7fff001fefe1 = t609;
    *(uint64_t*)0x7fff001fefe0 = v9869;

    // 0x1803f181f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1803f1824;

    // 0x1803f182c: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1803f1831;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t610;
    *(uint8_t*)0x7fff001feff6 = t611;
    *(uint8_t*)0x7fff001feff5 = t612;
    *(uint8_t*)0x7fff001feff4 = t613;
    *(uint8_t*)0x7fff001feff3 = t614;
    *(uint8_t*)0x7fff001feff2 = t615;
    *(uint8_t*)0x7fff001feff1 = t616;
    *(uint64_t*)0x7fff001feff0 = v10048;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t617;
    *(uint8_t*)0x7fff001fefee = t618;
    *(uint8_t*)0x7fff001fefed = t619;
    *(uint8_t*)0x7fff001fefec = t620;
    *(uint8_t*)0x7fff001fefeb = t621;
    *(uint8_t*)0x7fff001fefea = t622;
    *(uint8_t*)0x7fff001fefe9 = t623;
    *(uint64_t*)0x7fff001fefe8 = v10052;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t624;
    *(uint8_t*)0x7fff001fefe6 = t625;
    *(uint8_t*)0x7fff001fefe5 = t626;
    *(uint8_t*)0x7fff001fefe4 = t627;
    *(uint8_t*)0x7fff001fefe3 = t628;
    *(uint8_t*)0x7fff001fefe2 = t629;
    *(uint8_t*)0x7fff001fefe1 = t630;
    *(uint64_t*)0x7fff001fefe0 = v10072;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10062;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t631;
    *(uint8_t*)0x7fff001fefd6 = t632;
    *(uint8_t*)0x7fff001fefd5 = t633;
    *(uint8_t*)0x7fff001fefd4 = t634;
    *(uint8_t*)0x7fff001fefd3 = t635;
    *(uint8_t*)0x7fff001fefd2 = t636;
    *(uint8_t*)0x7fff001fefd1 = t637;
    *(uint64_t*)0x7fff001fefd0 = v10068;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t638;
    *(uint8_t*)0x7fff001fefce = t639;
    *(uint8_t*)0x7fff001fefcd = t640;
    *(uint8_t*)0x7fff001fefcc = t641;
    *(uint8_t*)0x7fff001fefcb = t642;
    *(uint8_t*)0x7fff001fefca = t643;
    *(uint8_t*)0x7fff001fefc9 = t644;
    *(uint64_t*)0x7fff001fefc8 = v10026;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t645;
    *(uint8_t*)0x7fff001fefc6 = t646;
    *(uint8_t*)0x7fff001fefc5 = t647;
    *(uint8_t*)0x7fff001fefc4 = t648;
    *(uint8_t*)0x7fff001fefc3 = t649;
    *(uint8_t*)0x7fff001fefc2 = t650;
    *(uint8_t*)0x7fff001fefc1 = t651;
    *(uint64_t*)0x7fff001fefc0 = v10060;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a580b8ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
