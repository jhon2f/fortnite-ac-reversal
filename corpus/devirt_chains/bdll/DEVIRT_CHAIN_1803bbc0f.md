# Devirtualized pseudocode — chain bdll_1803bbc0f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bbc0f` |
| seed | `0xe262c79a355b1e6` |
| insns_emulated | `4000` |
| expected_insns | `1201` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1562` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1088 |
| raw mem_writes | 7010 |
| stmts after lifting | 8098 |
| constant-only writes before fold | 6894 |
| constant-only writes after fold  | 6894 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 6167 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1564
```

## CSE common sub-expressions

```
    t1 = (v3053 - v3051)
    t2 = (v3063 - v3044)
    t3 = (v3073 + v3065)
    t4 = (v3044 + v3051)
    t5 = (v3087 + v3083)
    t6 = (v3123 - v3116)
    t7 = (v3133 + v3125)
    t8 = (v3116 + v3051)
    t9 = (v3147 + v3143)
   t10 = (v3294 - v3292)
   t11 = (v3304 - v3285)
   t12 = (v3314 + v3306)
   t13 = (v3285 + v3292)
   t14 = (v3328 + v3324)
   t15 = (v3364 - v3357)
   t16 = (v3374 + v3366)
   t17 = (v3357 + v3051)
   t18 = (v3388 + v3384)
   t19 = (v3435 - v3428)
   t20 = (v3445 + v3437)
   t21 = (v3428 + v3292)
   t22 = (v3459 + v3455)
   t23 = (v3055 - v3488)
   t24 = (v3503 + v3495)
   t25 = (v3488 + v3051)
   t26 = (v3517 + v3513)
   t27 = (v3296 - v3546)
   t28 = (v3561 + v3553)
   t29 = (v3546 + v3292)
   t30 = (v3588 + v3571)
   t31 = (v3575 - v2798)
   t32 = (v3736 + v3729)
   t33 = (v3744 - v3752)
   t34 = (v3764 + v3756)
   t35 = (v3820 ^ v3818)
   t36 = (v3822 * v3818)
   t37 = (v3833 >> 0x3c)
   t38 = (v3842 >> 0x20)
   t39 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t40 = (v3851 ^ v3829)
   t41 = (v3868 * v3818)
   t42 = (v3881 ^ v3879)
   t43 = (v3883 * v3879)
   t44 = (v3894 >> 0x3c)
   t45 = (v3903 >> 0x20)
   t46 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t47 = (v3921 ^ v3919)
   t48 = (v3923 * v3919)
   t49 = (v3934 >> 0x3c)
   t50 = (v3943 >> 0x20)
   t51 = (v3945 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
   t52 = (v3912 ^ v3890)
   t53 = (v3959 * v3879)
   t54 = (v3952 ^ v3930)
   t55 = (v3970 * v3919)
   t56 = (v4057 - v4061)
   t57 = -(v4113)
   t58 = (v4157 ^ v3875)
   t59 = (v4177 + v4159)
   t60 = (v3977 ^ v3875)
   t61 = (v4194 ^ v4187)
   t62 = concat(0x0, ((v4208 == 0) ? 0x1 : 0x0))
   t63 = (v4225 ^ v4223)
   t64 = (v4227 * v4223)
   t65 = (v4238 >> 0x3c)
   t66 = (v4247 >> 0x20)
   t67 = (v4249 >> (zext<64>(extract<7:0>(v4240)) & 0x3f))
   t68 = (v4256 ^ v4234)
   t69 = (v4263 * v4223)
   t70 = (v4270 ^ v3875)
   t71 = (v4281 ^ v4274)
   t72 = concat(0x0, ((v4295 == 0) ? 0x1 : 0x0))
   t73 = (v4290 | v4203)
   t74 = concat(0x0, ((v4322 == 1) ? 0x1 : 0x0))
   t75 = (v3816 ^ v4326)
   t76 = (v4328 * v4326)
   t77 = (v4339 >> 0x3c)
   t78 = (v4348 >> 0x20)
   t79 = (v4350 >> (zext<64>(extract<7:0>(v4341)) & 0x3f))
   t80 = (v4357 ^ v4335)
   t81 = (v4364 * v4326)
   t82 = (v4371 ^ v3875)
   t83 = concat(0x0, ((v4404 == 0) ? 0x1 : 0x0))
   t84 = concat(0x0, ((v4404 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4463)
   t86 = (v4179 * v4464)
   t87 = (v4666 - v4627)
   t88 = (v4676 + v4627)
   t89 = (v4872 - v4864)
   t90 = (v4882 + v4874)
   t91 = (v5137 - v4896)
   t92 = (v5353 - v4896)
   t93 = (v5371 + v5363)
   t94 = (v5385 ^ v5381)
   t95 = (v5387 * v5381)
   t96 = (v5398 >> 0x3c)
   t97 = (v5407 >> 0x20)
   t98 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
   t99 = (v5416 ^ v5394)
  t100 = (v5432 ^ v5430)
  t101 = (v5434 * v5430)
  t102 = (v5445 >> 0x3c)
  t103 = (v5454 >> 0x20)
  t104 = (v5456 >> (zext<64>(extract<7:0>(v5447)) & 0x3f))
  t105 = (v5423 * v5381)
  t106 = (v5463 ^ v5441)
  t107 = (v5474 * v5430)
  t108 = (v5508 - v5500)
  t109 = (v5470 ^ v5481)
  t110 = (v5558 ^ v5556)
  t111 = (v5560 * v5556)
  t112 = (v5571 >> 0x3c)
  t113 = (v5580 >> 0x20)
  t114 = (v5582 >> (zext<64>(extract<7:0>(v5573)) & 0x3f))
  t115 = (v5589 ^ v5567)
  t116 = (v5786 * v5556)
  t117 = (v5793 ^ v5481)
  t118 = (v5820 ^ v5818)
  t119 = (v5822 * v5818)
  t120 = (v5833 >> 0x3c)
  t121 = (v5842 >> 0x20)
  t122 = (v5844 >> (zext<64>(extract<7:0>(v5835)) & 0x3f))
  t123 = (v5851 ^ v5829)
  t124 = (v5873 * v5818)
  t125 = (v5880 ^ v5481)
  t126 = concat(0x0, ((v5899 == 1) ? 0x1 : 0x0))
  t127 = (v5920 ^ v5907)
  t128 = (v5922 * v5907)
  t129 = (v5933 >> 0x3c)
  t130 = (v5942 >> 0x20)
  t131 = (v5944 >> (zext<64>(extract<7:0>(v5935)) & 0x3f))
  t132 = (v5951 ^ v5929)
  t133 = (v5973 * v5907)
  t134 = (v5980 ^ v5481)
  t135 = (v6002 - v4896)
  t136 = (v6036 + v6028)
  t137 = (v5500 + v5598)
  t138 = (v6062 + v6054)
  t139 = concat(extract<63:8>(v6028), ((v5812 == 1) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v6028), (((v5812 == 1) ? 0x1 : 0x0) & ((v5550 == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v6028), ((((v5812 == 1) ? 0x1 : 0x0) & ((v5550 == 1) ? 0x1 : 0x0)) & ((v5899 == 1) ? 0x1 : 0x0)))
  t142 = zext<?>(v6089)
  t143 = (v6146 ^ v4113)
  t144 = (v6172 - v6154)
  t145 = concat(extract<63:8>(v6054), 0x1)
  t146 = concat(extract<63:8>(v6226), 0x1)
  t147 = (v6295 * v6170)
  t148 = (v6297 - v6154)
  t149 = (v6154 + v6291)
  t150 = (v6301 - v6291)
  t151 = (v6350 * v5650)
  t152 = zext<?>(v6356)
  t153 = zext<?>(v6359)
  t154 = zext<?>(v6367)
  t155 = zext<?>(v6370)
  t156 = zext<?>(v6379)
  t157 = zext<?>(v6384)
  t158 = zext<?>(v6393)
  t159 = zext<?>(v6398)
  t160 = zext<?>(v6406)
  t161 = zext<?>(v6416)
  t162 = (v6425 - v5637)
  t163 = zext<?>(v6472)
  t164 = zext<?>(v6475)
  t165 = zext<?>(v6483)
  t166 = zext<?>(v6491)
  t167 = zext<?>(v6499)
  t168 = zext<?>(v6507)
  t169 = zext<?>(v6515)
  t170 = (v6170 >> 0x1b)
  t171 = (v6530 >> 0x1b)
  t172 = zext<?>(v6539)
  t173 = zext<?>(v6542)
  t174 = zext<?>(v6557)
  t175 = zext<?>(v6560)
  t176 = concat(0x0, (((~(v6577) & ~(v6581)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, (((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6621)
  t179 = zext<?>(v6624)
  t180 = zext<?>(v6635)
  t181 = zext<?>(v6650)
  t182 = zext<?>(v6659)
  t183 = zext<?>(v6670)
  t184 = concat(0x0, (((~(v6694) & ~(v6698)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6702)
  t186 = zext<?>(v6711)
  t187 = concat(0x0, (((~(v6728) & ~(v6732)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v6736)
  t189 = zext<?>(v6750)
  t190 = zext<?>(v6761)
  t191 = zext<?>(v6776)
  t192 = concat(0x0, (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6825)
  t194 = zext<?>(v6834)
  t195 = zext<?>(v6843)
  t196 = (v6835 << 0x1b)
  t197 = (v6516 | v6851)
  t198 = (v6865 >> 0x36)
  t199 = (v6352 >> 0x36)
  t200 = zext<?>(v6892)
  t201 = zext<?>(v6895)
  t202 = concat(0x0, (((~(v6914) & ~(v6918)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6922)
  t204 = concat(0x0, ((v6943 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6947)
  t206 = zext<?>(v6955)
  t207 = concat(0x0, (((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, ((v6994 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v6998)
  t210 = zext<?>(v7006)
  t211 = concat(0x0, (((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7052)
  t213 = zext<?>(v7055)
  t214 = zext<?>(v7064)
  t215 = concat(0x0, ((v7085 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v7089)
  t217 = zext<?>(v7097)
  t218 = concat(0x0, (((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, ((v7146 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7150)
  t221 = zext<?>(v7158)
  t222 = zext<?>(v7166)
  t223 = zext<?>(v7175)
  t224 = zext<?>(v7184)
  t225 = zext<?>(v7193)
  t226 = zext<?>(v7202)
  t227 = zext<?>(v7211)
  t228 = (v7220 & v6858)
  t229 = (v7212 << 0x36)
  t230 = (v7222 - v7236)
  t231 = (v7238 + v7229)
  t232 = (v7656 - v7663)
  t233 = (v7679 * v7663)
  t234 = (v7685 * v7663)
  t235 = (v7796 | v4648)
  t236 = (v7798 | v4406)
  t237 = (v7805 | v4210)
  t238 = (v7821 * v7823)
  t239 = (v7836 * v7823)
  t240 = (v7849 * v7843)
  t241 = (v7851 + v7825)
  t242 = (v7847 * v7823)
  t243 = (v7863 + v5383)
  t244 = (v7843 * v7819)
  t245 = (v7879 * v7823)
  t246 = (v7867 + v7875)
  t247 = (v7881 + v7875)
  t248 = (v8418 * v8420)
  t249 = concat(0xd70b4c5665e22d, ((v5550 == 1) ? 0x1 : 0x0))
  t250 = concat(0xd70b4c5665e22d, (((v5550 == 1) ? 0x1 : 0x0) & ((v5899 == 1) ? 0x1 : 0x0)))
  t251 = concat(0xd70b4c5665e22d, ((((v5550 == 1) ? 0x1 : 0x0) & ((v5899 == 1) ? 0x1 : 0x0)) & ((v5812 == 1) ? 0x1 : 0x0)))
  t252 = zext<?>(v8508)
  t253 = zext<?>(v8513)
  t254 = (v8614 + v4159)
  t255 = (v8616 * v8624)
  t256 = (v8630 - v8626)
  t257 = (v8640 + v8632)
  t258 = (v8656 - v8654)
  t259 = (v8666 + v8658)
  t260 = (v8626 + v8685)
  t261 = (v8654 + v8685)
  t262 = (v8707 * v8624)
  t263 = (v8624 * v8713)
  t264 = (v8715 + v8697)
  t265 = (v8697 - v8695)
  t266 = (v8727 + v8678)
  t267 = (v8757 + v8749)
  t268 = (v8767 - v8654)
  t269 = (v8799 + v8791)
  t270 = (v8833 + v8825)
  t271 = (v8887 + v8709)
  t272 = (v8709 - v8897)
  t273 = (v8909 + v8901)
  t274 = (v8931 + v8923)
  t275 = (v8953 + v8945)
  t276 = (v8975 + v8967)
  t277 = (v8989 + v8713)
  t278 = (v8719 + v8897)
  t279 = (v9057 + v9049)
  t280 = (v9059 + v6116)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2050)
  t289 = extract<55:48>(v2050)
  t290 = extract<47:40>(v2050)
  t291 = extract<39:32>(v2050)
  t292 = extract<31:24>(v2050)
  t293 = extract<23:16>(v2050)
  t294 = extract<15:8>(v2050)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2048)
  t303 = extract<55:48>(v2048)
  t304 = extract<47:40>(v2048)
  t305 = extract<39:32>(v2048)
  t306 = extract<31:24>(v2048)
  t307 = extract<23:16>(v2048)
  t308 = extract<15:8>(v2048)
  t309 = extract<63:56>(v2049)
  t310 = extract<55:48>(v2049)
  t311 = extract<47:40>(v2049)
  t312 = extract<39:32>(v2049)
  t313 = extract<31:24>(v2049)
  t314 = extract<23:16>(v2049)
  t315 = extract<15:8>(v2049)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2054)
  t324 = extract<55:48>(v2054)
  t325 = extract<47:40>(v2054)
  t326 = extract<39:32>(v2054)
  t327 = extract<31:24>(v2054)
  t328 = extract<23:16>(v2054)
  t329 = extract<15:8>(v2054)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2247)
  t338 = extract<55:48>(v2247)
  t339 = extract<47:40>(v2247)
  t340 = extract<39:32>(v2247)
  t341 = extract<31:24>(v2247)
  t342 = extract<23:16>(v2247)
  t343 = extract<15:8>(v2247)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2053)
  t352 = extract<55:48>(v2053)
  t353 = extract<47:40>(v2053)
  t354 = extract<39:32>(v2053)
  t355 = extract<31:24>(v2053)
  t356 = extract<23:16>(v2053)
  t357 = extract<15:8>(v2053)
  t358 = extract<63:56>(v2057)
  t359 = extract<55:48>(v2057)
  t360 = extract<47:40>(v2057)
  t361 = extract<39:32>(v2057)
  t362 = extract<31:24>(v2057)
  t363 = extract<23:16>(v2057)
  t364 = extract<15:8>(v2057)
  t365 = extract<63:56>(v3095)
  t366 = extract<55:48>(v3095)
  t367 = extract<47:40>(v3095)
  t368 = extract<39:32>(v3095)
  t369 = extract<31:24>(v3095)
  t370 = extract<23:16>(v3095)
  t371 = extract<15:8>(v3095)
  t372 = extract<63:56>(v3155)
  t373 = extract<55:48>(v3155)
  t374 = extract<47:40>(v3155)
  t375 = extract<39:32>(v3155)
  t376 = extract<31:24>(v3155)
  t377 = extract<23:16>(v3155)
  t378 = extract<15:8>(v3155)
  t379 = extract<63:56>(v3201)
  t380 = extract<55:48>(v3201)
  t381 = extract<47:40>(v3201)
  t382 = extract<39:32>(v3201)
  t383 = extract<31:24>(v3201)
  t384 = extract<23:16>(v3201)
  t385 = extract<15:8>(v3201)
  t386 = extract<63:56>(v3336)
  t387 = extract<55:48>(v3336)
  t388 = extract<47:40>(v3336)
  t389 = extract<39:32>(v3336)
  t390 = extract<31:24>(v3336)
  t391 = extract<23:16>(v3336)
  t392 = extract<15:8>(v3336)
  t393 = extract<63:56>(v3051)
  t394 = extract<55:48>(v3051)
  t395 = extract<47:40>(v3051)
  t396 = extract<39:32>(v3051)
  t397 = extract<31:24>(v3051)
  t398 = extract<23:16>(v3051)
  t399 = extract<15:8>(v3051)
  t400 = extract<63:56>(v3407)
  t401 = extract<55:48>(v3407)
  t402 = extract<47:40>(v3407)
  t403 = extract<39:32>(v3407)
  t404 = extract<31:24>(v3407)
  t405 = extract<23:16>(v3407)
  t406 = extract<15:8>(v3407)
  t407 = extract<63:56>(v3467)
  t408 = extract<55:48>(v3467)
  t409 = extract<47:40>(v3467)
  t410 = extract<39:32>(v3467)
  t411 = extract<31:24>(v3467)
  t412 = extract<23:16>(v3467)
  t413 = extract<15:8>(v3467)
  t414 = extract<63:56>(v3525)
  t415 = extract<55:48>(v3525)
  t416 = extract<47:40>(v3525)
  t417 = extract<39:32>(v3525)
  t418 = extract<31:24>(v3525)
  t419 = extract<23:16>(v3525)
  t420 = extract<15:8>(v3525)
  t421 = extract<63:56>(v3292)
  t422 = extract<55:48>(v3292)
  t423 = extract<47:40>(v3292)
  t424 = extract<39:32>(v3292)
  t425 = extract<31:24>(v3292)
  t426 = extract<23:16>(v3292)
  t427 = extract<15:8>(v3292)
  t428 = extract<63:56>(v3596)
  t429 = extract<55:48>(v3596)
  t430 = extract<47:40>(v3596)
  t431 = extract<39:32>(v3596)
  t432 = extract<31:24>(v3596)
  t433 = extract<23:16>(v3596)
  t434 = extract<15:8>(v3596)
  t435 = extract<63:56>(v4113)
  t436 = extract<55:48>(v4113)
  t437 = extract<47:40>(v4113)
  t438 = extract<39:32>(v4113)
  t439 = extract<31:24>(v4113)
  t440 = extract<23:16>(v4113)
  t441 = extract<15:8>(v4113)
  t442 = extract<63:56>(v4138)
  t443 = extract<55:48>(v4138)
  t444 = extract<47:40>(v4138)
  t445 = extract<39:32>(v4138)
  t446 = extract<31:24>(v4138)
  t447 = extract<23:16>(v4138)
  t448 = extract<15:8>(v4138)
  t449 = extract<63:56>(v4159)
  t450 = extract<55:48>(v4159)
  t451 = extract<47:40>(v4159)
  t452 = extract<39:32>(v4159)
  t453 = extract<31:24>(v4159)
  t454 = extract<23:16>(v4159)
  t455 = extract<15:8>(v4159)
  t456 = (v4375 - v4382)
  t457 = (extract<31:0>(v4421) & extract<31:0>(v4324))
  t458 = extract<63:56>(v4464)
  t459 = extract<55:48>(v4464)
  t460 = extract<47:40>(v4464)
  t461 = extract<39:32>(v4464)
  t462 = extract<31:24>(v4463)
  t463 = extract<23:16>(v4463)
  t464 = extract<15:8>(v4463)
  t465 = (v5535 - v5542)
  t466 = ((v5550 == 1) ? 0x1 : 0x0)
  t467 = extract<63:56>(v5611)
  t468 = extract<55:48>(v5611)
  t469 = extract<47:40>(v5611)
  t470 = extract<39:32>(v5611)
  t471 = extract<31:24>(v5611)
  t472 = extract<23:16>(v5611)
  t473 = extract<15:8>(v5611)
  t474 = extract<63:56>(v5637)
  t475 = extract<55:48>(v5637)
  t476 = extract<47:40>(v5637)
  t477 = extract<39:32>(v5637)
  t478 = extract<31:24>(v5637)
  t479 = extract<23:16>(v5637)
  t480 = extract<15:8>(v5637)
  t481 = extract<63:56>(v5650)
  t482 = extract<55:48>(v5650)
  t483 = extract<47:40>(v5650)
  t484 = extract<39:32>(v5650)
  t485 = extract<31:24>(v5650)
  t486 = extract<23:16>(v5650)
  t487 = extract<15:8>(v5650)
  t488 = extract<63:56>(v5676)
  t489 = extract<55:48>(v5676)
  t490 = extract<47:40>(v5676)
  t491 = extract<39:32>(v5676)
  t492 = extract<31:24>(v5676)
  t493 = extract<23:16>(v5676)
  t494 = extract<15:8>(v5676)
  t495 = extract<63:56>(v5702)
  t496 = extract<55:48>(v5702)
  t497 = extract<47:40>(v5702)
  t498 = extract<39:32>(v5702)
  t499 = extract<31:24>(v5702)
  t500 = extract<23:16>(v5702)
  t501 = extract<15:8>(v5702)
  t502 = (v5797 - v5804)
  t503 = (v5884 - v5891)
  t504 = extract<63:56>(v5383)
  t505 = extract<55:48>(v5383)
  t506 = extract<47:40>(v5383)
  t507 = extract<39:32>(v5383)
  t508 = extract<31:24>(v5383)
  t509 = extract<23:16>(v5383)
  t510 = extract<15:8>(v5383)
  t511 = extract<63:56>(v5984)
  t512 = extract<55:48>(v5984)
  t513 = extract<47:40>(v5984)
  t514 = extract<39:32>(v5984)
  t515 = extract<31:24>(v5984)
  t516 = extract<23:16>(v5984)
  t517 = extract<15:8>(v5984)
  t518 = ((((v5812 == 1) ? 0x1 : 0x0) & ((v5550 == 1) ? 0x1 : 0x0)) & ((v5899 == 1) ? 0x1 : 0x0))
  t519 = zext<?>(v6088)
  t520 = extract<63:56>(v6116)
  t521 = extract<55:48>(v6116)
  t522 = extract<47:40>(v6116)
  t523 = extract<39:32>(v6116)
  t524 = extract<31:24>(v6116)
  t525 = extract<23:16>(v6116)
  t526 = extract<15:8>(v6116)
  t527 = extract<63:56>(v6329)
  t528 = extract<55:48>(v6329)
  t529 = extract<47:40>(v6329)
  t530 = extract<39:32>(v6329)
  t531 = extract<31:24>(v6329)
  t532 = extract<23:16>(v6329)
  t533 = extract<15:8>(v6329)
  t534 = extract<31:0>(v6352)
  t535 = (v6356 | extract<31:0>(v6170))
  t536 = extract<31:0>((v6170 + (v6352 * 0x2)))
  t537 = (v6367 - v6359)
  t538 = extract<31:0>((v6352 + v6170))
  t539 = (v6379 - v6359)
  t540 = extract<31:0>((0x1 + v6352))
  t541 = (v6384 & v6393)
  t542 = (v6370 + 0x1)
  t543 = (v6406 - v6398)
  t544 = (v6472 & 0x7ffffff)
  t545 = (v6379 & 0x7ffffff)
  t546 = (v6384 & 0x7ffffff)
  t547 = (v6393 & 0x7ffffff)
  t548 = (v6406 & 0x7ffffff)
  t549 = (v6416 & 0x7ffffff)
  t550 = extract<31:0>(v6532)
  t551 = (v6539 & 0x7ffffff)
  t552 = extract<31:24>(v6542)
  t553 = extract<23:16>(v6542)
  t554 = extract<15:8>(v6542)
  t555 = extract<7:0>(v6542)
  t556 = (v6557 | extract<31:0>(v6523))
  t557 = (v6475 - v6483)
  t558 = (v6491 - v6483)
  t559 = extract<31:0>(v6612)
  t560 = extract<31:0>((v6532 + v6523))
  t561 = (v6621 + extract<31:0>(v6583))
  t562 = (v6624 & 0x7ffffff)
  t563 = extract<31:24>(v6635)
  t564 = extract<23:16>(v6635)
  t565 = extract<15:8>(v6635)
  t566 = extract<7:0>(v6635)
  t567 = (v6624 - v6560)
  t568 = (v6650 - extract<31:0>(v6612))
  t569 = (v6659 & 0x7ffffff)
  t570 = extract<31:24>(v6670)
  t571 = extract<23:16>(v6670)
  t572 = extract<15:8>(v6670)
  t573 = (v6475 - v6499)
  t574 = (extract<31:0>(v6700) + extract<31:0>(v6532))
  t575 = (v6702 & 0x1f)
  t576 = (v6499 - v6507)
  t577 = extract<31:0>((v6660 + v6734))
  t578 = extract<63:56>(v6737)
  t579 = extract<55:48>(v6737)
  t580 = extract<47:40>(v6737)
  t581 = extract<39:32>(v6737)
  t582 = extract<31:24>((v6660 + v6734))
  t583 = extract<23:16>((v6660 + v6734))
  t584 = extract<15:8>((v6660 + v6734))
  t585 = (v6736 + v6711)
  t586 = (v6750 & 0x7ffffff)
  t587 = extract<31:24>(v6761)
  t588 = extract<23:16>(v6761)
  t589 = extract<15:8>(v6761)
  t590 = extract<7:0>(v6761)
  t591 = (v6659 & v6711)
  t592 = (v6515 - v6507)
  t593 = extract<31:0>(v6799)
  t594 = (v6776 + extract<31:0>(v6799))
  t595 = (v6750 - v6825)
  t596 = (0x7ffffff & v6834)
  t597 = extract<63:56>(v6867)
  t598 = extract<55:48>(v6867)
  t599 = extract<47:40>(v6867)
  t600 = extract<39:32>(v6867)
  t601 = extract<31:24>(v6867)
  t602 = extract<23:16>(v6867)
  t603 = extract<15:8>(v6867)
  t604 = extract<31:0>(v6885)
  t605 = (v6892 | extract<31:0>(v6867))
  t606 = (v6542 - v6635)
  t607 = (extract<31:0>(v6523) + extract<31:0>(v6583))
  t608 = (v6922 & 0x7ffffff)
  t609 = (extract<31:0>(v6945) & extract<31:0>(v6583))
  t610 = (v6947 | extract<31:0>(v6920))
  t611 = (v6711 - v6761)
  t612 = (extract<31:0>((v6660 + v6734)) & 0x7ffffff)
  t613 = (extract<31:0>(v6996) & extract<31:0>(v6734))
  t614 = (v6998 | extract<31:0>(v6980))
  t615 = (v6670 - v6635)
  t616 = (v6560 + v7052)
  t617 = -(v7055)
  t618 = (v7064 & 0x7ffffff)
  t619 = (extract<31:0>(v7087) & v7052)
  t620 = (v7089 | extract<31:0>(v7035))
  t621 = (v6843 - v6761)
  t622 = (extract<31:0>(v7148) & extract<31:0>(v6799))
  t623 = (v7150 | extract<31:0>(v7132))
  t624 = (v7097 + v6895)
  t625 = (v7166 + v7158)
  t626 = (extract<31:0>(v6885) + extract<31:0>(v6867))
  t627 = (v7184 + v6955)
  t628 = (v7193 + v7006)
  t629 = (v7202 - v7175)
  t630 = extract<63:56>(v8065)
  t631 = extract<55:48>(v8065)
  t632 = extract<47:40>(v8065)
  t633 = extract<39:32>(v8065)
  t634 = extract<31:24>(v8065)
  t635 = extract<23:16>(v8065)
  t636 = extract<15:8>(v8065)
  t637 = extract<63:56>(v8167)
  t638 = extract<55:48>(v8167)
  t639 = extract<47:40>(v8167)
  t640 = extract<39:32>(v8167)
  t641 = extract<31:24>(v8167)
  t642 = extract<23:16>(v8167)
  t643 = extract<15:8>(v8167)
  t644 = extract<63:56>(v8180)
  t645 = extract<55:48>(v8180)
  t646 = extract<47:40>(v8180)
  t647 = extract<39:32>(v8180)
  t648 = extract<31:24>(v8180)
  t649 = extract<23:16>(v8180)
  t650 = extract<15:8>(v8180)
  t651 = extract<63:56>(v7298)
  t652 = extract<55:48>(v7298)
  t653 = extract<47:40>(v7298)
  t654 = extract<39:32>(v7298)
  t655 = extract<31:24>(v7298)
  t656 = extract<23:16>(v7298)
  t657 = extract<15:8>(v7298)
  t658 = extract<63:56>(v7743)
  t659 = extract<55:48>(v7743)
  t660 = extract<47:40>(v7743)
  t661 = extract<39:32>(v7743)
  t662 = extract<31:24>(v7743)
  t663 = extract<23:16>(v7743)
  t664 = extract<15:8>(v7743)
  t665 = extract<63:56>(v8021)
  t666 = extract<55:48>(v8021)
  t667 = extract<47:40>(v8021)
  t668 = extract<39:32>(v8021)
  t669 = extract<31:24>(v8021)
  t670 = extract<23:16>(v8021)
  t671 = extract<15:8>(v8021)
  t672 = extract<63:56>(v7925)
  t673 = extract<55:48>(v7925)
  t674 = extract<47:40>(v7925)
  t675 = extract<39:32>(v7925)
  t676 = extract<31:24>(v7925)
  t677 = extract<23:16>(v7925)
  t678 = extract<15:8>(v7925)
  t679 = extract<63:56>(v8430)
  t680 = extract<55:48>(v8430)
  t681 = extract<47:40>(v8430)
  t682 = extract<39:32>(v8430)
  t683 = extract<31:24>(v8430)
  t684 = extract<23:16>(v8430)
  t685 = extract<15:8>(v8430)
  t686 = ((((v5550 == 1) ? 0x1 : 0x0) & ((v5899 == 1) ? 0x1 : 0x0)) & ((v5812 == 1) ? 0x1 : 0x0))
  t687 = zext<?>(v8507)
  t688 = (v8508 | 0x51ff4bc3)
  t689 = extract<63:56>(v8847)
  t690 = extract<55:48>(v8847)
  t691 = extract<47:40>(v8847)
  t692 = extract<39:32>(v8847)
  t693 = extract<31:24>(v8847)
  t694 = extract<23:16>(v8847)
  t695 = extract<15:8>(v8847)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180076bfe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180726526: mov rbp, rsp
    rbp = v2770;

    // 0x180726530: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18072653f: mov rdx, rax
    rdx = v2794;

    // 0x180726542: mov r8, rax
    r8 = v2794;

    // 0x180726545: sub rdx, rcx
    rdx = v2796;

    // 0x180726548: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180726577: mov rbx, rsi
    rbx = v2846;

    // 0x180726593: imul rdx, rax
    rdx = v2800;

    // 0x18072659b: mov rdx, rcx
    rdx = v2792;

    // 0x1807265aa: mov rcx, rdx
    rcx = v2890;

    // 0x1807265ad: mov rdi, rdx
    rdi = v2890;

    // 0x1807265c3: mov rsi, rcx
    rsi = v2942;

    // 0x1807265ca: or r9, rsi
    r9 = v2896;

    // 0x1807265cd: mov rsi, rdi
    rsi = v2905;

    // 0x1807265f5: or r9, rdi
    r9 = v3015;

    // 0x1807265f8: mov r10, r9
    r10 = v3022;

    // 0x18072660c: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180726611: mov rcx, r8
    rcx = v2798;

    // 0x180726614: sub rcx, r11
    rcx = t1;

    // 0x180726617: mov rdx, rcx
    rdx = v3055;

    // 0x18072661a: sub rdx, r9
    rdx = t2;

    // 0x180726627: add rsi, rdx
    rsi = t3;

    // 0x18072662a: imul rsi, rax
    rsi = v3075;

    // 0x18072662e: add r9, r11
    r9 = t4;

    // 0x180726631: add r9, rsi
    r9 = t5;

    // 0x180726645: mov rdx, rcx
    rdx = v3055;

    // 0x180726648: sub rdx, r9
    rdx = t6;

    // 0x180726655: add rsi, rdx
    rsi = t7;

    // 0x180726658: imul rsi, rax
    rsi = v3135;

    // 0x18072665c: add r9, r11
    r9 = t8;

    // 0x18072665f: add r9, rsi
    r9 = t9;

    // 0x180726666: mov rdx, r8
    rdx = v2798;

    // 0x18072666c: imul rdx, rax
    rdx = v3176;

    // 0x180726674: mov rdx, rax
    rdx = v2873;

    // 0x180726677: imul rdx, rcx
    rdx = v3055;

    // 0x1807266c1: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x1807266c9: mov rdx, r8
    rdx = v2798;

    // 0x1807266cc: sub rdx, r9
    rdx = t10;

    // 0x1807266cf: mov rsi, rdx
    rsi = v3296;

    // 0x1807266d2: sub rsi, r10
    rsi = t11;

    // 0x1807266df: add rdi, rsi
    rdi = t12;

    // 0x1807266e2: imul rdi, rax
    rdi = v3316;

    // 0x1807266e6: add r10, r9
    r10 = t13;

    // 0x1807266e9: add r10, rdi
    r10 = t14;

    // 0x180726700: mov rsi, rcx
    rsi = v3055;

    // 0x180726703: sub rsi, r10
    rsi = t15;

    // 0x180726710: add rdi, rsi
    rdi = t16;

    // 0x180726713: imul rdi, rax
    rdi = v3376;

    // 0x180726717: add r10, r11
    r10 = t17;

    // 0x180726721: add r10, rdi
    r10 = t18;

    // 0x180726738: mov rsi, rdx
    rsi = v3296;

    // 0x18072673b: sub rsi, r10
    rsi = t19;

    // 0x180726748: add rdi, rsi
    rdi = t20;

    // 0x18072674b: imul rdi, rax
    rdi = v3447;

    // 0x18072674f: add r10, r9
    r10 = t21;

    // 0x180726752: add r10, rdi
    r10 = t22;

    // 0x180726769: sub rcx, rdi
    rcx = t23;

    // 0x180726776: add rsi, rcx
    rsi = t24;

    // 0x180726779: imul rsi, rax
    rsi = v3505;

    // 0x18072677d: add rdi, r11
    rdi = t25;

    // 0x180726780: add rdi, rsi
    rdi = t26;

    // 0x180726797: sub rdx, rsi
    rdx = t27;

    // 0x1807267a4: add rcx, rdx
    rcx = t28;

    // 0x1807267a7: imul rcx, rax
    rcx = v3563;

    // 0x1807267ab: mov rdi, r9
    rdi = v3292;

    // 0x1807267b5: add rsi, r9
    rsi = t29;

    // 0x1807267b8: add rsi, rcx
    rsi = t30;

    // 0x1807267ed: mov rsi, rcx
    rsi = v3662;

    // 0x1807267f4: mov r9, r12
    r9 = v2673;

    // 0x1807267fe: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180726833: sub rdi, r8
    rdi = t31;

    // 0x180726836: add rdi, rcx
    rdi = t32;

    // 0x180726839: imul rdx, rsi
    rdx = v3719;

    // 0x18072683d: sub rdi, rdx
    rdi = t33;

    // 0x18072684a: add rsi, rdi
    rsi = t34;

    // 0x180726851: mov r12, rbx
    r12 = v2848;

    // 0x180726858: add rsi, rdx
    rsi = v3752;

    // 0x18072686b: mov rdx, qword ptr [r9 + 0x120]
    rdx = v2058;

    // 0x18072687c: mov r8, rdx
    r8 = v3816;

    // 0x18072687f: xor r8, rax
    r8 = t35;

    // 0x180726882: imul r8, rax
    r8 = t36;

    // 0x180726886: mov rcx, r8
    rcx = v3829;

    // 0x180726889: shr rcx, 0x3c
    rcx = t37;

    // 0x18072688d: mov r9, r8
    r9 = v3829;

    // 0x180726890: shr r9, 0x20
    r9 = t38;

    // 0x180726894: shr r9, cl
    r9 = t39;

    // 0x1807268a4: xor r9, r8
    r9 = t40;

    // 0x1807268a7: imul r9, rax
    r9 = t41;

    // 0x1807268b5: mov r8, rdx
    r8 = v3816;

    // 0x1807268b8: xor r8, rbx
    r8 = t42;

    // 0x1807268bb: imul r8, rbx
    r8 = t43;

    // 0x1807268bf: mov rcx, r8
    rcx = v3890;

    // 0x1807268c2: shr rcx, 0x3c
    rcx = t44;

    // 0x1807268c6: mov rax, r8
    rax = v3890;

    // 0x1807268c9: shr rax, 0x20
    rax = t45;

    // 0x1807268cd: shr rax, cl
    rax = t46;

    // 0x1807268da: mov r14, rdx
    r14 = v3816;

    // 0x1807268dd: xor r14, r11
    r14 = t47;

    // 0x1807268e0: imul r14, r11
    r14 = t48;

    // 0x1807268e4: mov rcx, r14
    rcx = v3930;

    // 0x1807268e7: shr rcx, 0x3c
    rcx = t49;

    // 0x1807268eb: mov rdi, r14
    rdi = v3930;

    // 0x1807268ee: shr rdi, 0x20
    rdi = t50;

    // 0x1807268f2: shr rdi, cl
    rdi = t51;

    // 0x1807268f5: xor rax, r8
    rax = t52;

    // 0x1807268f8: imul rax, rbx
    rax = t53;

    // 0x1807268fc: xor rdi, r14
    rdi = t54;

    // 0x1807268ff: imul rdi, r11
    rdi = t55;

    // 0x18072692a: mov r8, r10
    r8 = v3860;

    // 0x180726938: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x18072693f: mov rsi, qword ptr [r10 + 0xb8]
    rsi = v2054;

    // 0x180726946: mov rcx, rsi
    rcx = v4055;

    // 0x180726949: mov r12, rsi
    r12 = v4055;

    // 0x180726953: sub rcx, rsi
    rcx = t56;

    // 0x180726956: sub rcx, r8
    rcx = v4063;

    // 0x18072696e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2890;

    // 0x18072697d: mov rsi, qword ptr [r10 + 0xa0]
    rsi = v2055;

    // 0x180726988: sub rcx, rsi
    rcx = t57;

    // 0x18072698f: add rcx, rsi
    rcx = v4113;

    // 0x180726999: mov rcx, rax
    rcx = v3966;

    // 0x18072699c: xor rcx, r9
    rcx = t58;

    // 0x1807269b0: add rax, rcx
    rax = t59;

    // 0x1807269b3: xor rdi, r9
    rdi = t60;

    // 0x1807269c2: xor r8, rdi
    r8 = t61;

    // 0x1807269c5: setne cl
    rcx = t62;

    // 0x1807269d9: mov r11, rdx
    r11 = v3816;

    // 0x1807269dc: xor r11, rdi
    r11 = t63;

    // 0x1807269df: imul r11, rdi
    r11 = t64;

    // 0x1807269e3: mov rcx, r11
    rcx = v4234;

    // 0x1807269e6: shr rcx, 0x3c
    rcx = t65;

    // 0x1807269ea: mov r14, r11
    r14 = v4234;

    // 0x1807269ed: shr r14, 0x20
    r14 = t66;

    // 0x1807269f1: shr r14, cl
    r14 = t67;

    // 0x1807269f4: xor r14, r11
    r14 = t68;

    // 0x1807269f7: imul r14, rdi
    r14 = t69;

    // 0x1807269fb: xor r14, r9
    r14 = t70;

    // 0x180726a0a: xor rcx, r14
    rcx = t71;

    // 0x180726a0d: setne sil
    rsi = t72;

    // 0x180726a1a: or rcx, r8
    rcx = t73;

    // 0x180726a1d: sete dil
    rdi = t74;

    // 0x180726a2b: xor rdx, r8
    rdx = t75;

    // 0x180726a2e: imul rdx, r8
    rdx = t76;

    // 0x180726a32: mov rcx, rdx
    rcx = v4335;

    // 0x180726a35: shr rcx, 0x3c
    rcx = t77;

    // 0x180726a39: mov r11, rdx
    r11 = v4335;

    // 0x180726a3c: shr r11, 0x20
    r11 = t78;

    // 0x180726a40: shr r11, cl
    r11 = t79;

    // 0x180726a43: xor r11, rdx
    r11 = t80;

    // 0x180726a46: imul r11, r8
    r11 = t81;

    // 0x180726a4a: xor r11, r9
    r11 = t82;

    // 0x180726a5e: setne sil
    rsi = t83;

    // 0x180726a69: sete dl
    rdx = t84;

    // 0x180726a6c: mov rsi, rdx
    rsi = v4419;

    // 0x180726a79: mov r9, rbx
    r9 = v4096;

    // 0x180726a7c: xor r9, rdx
    r9 = v4423;

    // 0x180726a83: mov rcx, r9
    rcx = v4434;

    // 0x180726a8a: mov r8, r9
    r8 = v4434;

    // 0x180726a94: and esi, edi
    rsi = t85;

    // 0x180726aae: mov r9, rbx
    r9 = v4096;

    // 0x180726ab1: xor r9, rdi
    r9 = v4493;

    // 0x180726ab8: mov rcx, r9
    rcx = v4504;

    // 0x180726abf: mov rdx, r9
    rdx = v4504;

    // 0x180726aea: mov r9, rbx
    r9 = v4096;

    // 0x180726aed: xor r9, r8
    r9 = v4560;

    // 0x180726af4: mov rcx, r9
    rcx = v4571;

    // 0x180726afb: mov r11, r9
    r11 = v4571;

    // 0x180726b1c: imul rax, rsi
    rax = t86;

    // 0x180726b2e: mov r10, qword ptr [rbp - 0x10]
    r10 = v3662;

    // 0x180726b46: sub r8, rax
    r8 = t87;

    // 0x180726b49: imul r8, rsi
    r8 = v4668;

    // 0x180726b5e: mov r11, rbx
    r11 = v4096;

    // 0x180726b61: xor r11, r9
    r11 = v4689;

    // 0x180726b68: mov rcx, r11
    rcx = v4700;

    // 0x180726b6f: mov r14, r11
    r14 = v4700;

    // 0x180726b99: mov r11, rsi
    r11 = v4771;

    // 0x180726baa: mov r9, rbx
    r9 = v4096;

    // 0x180726bad: xor r9, rdi
    r9 = v4777;

    // 0x180726bb4: mov rcx, r9
    rcx = v4788;

    // 0x180726bbb: mov r10, r9
    r10 = v4788;

    // 0x180726be0: add r8, rax
    r8 = t88;

    // 0x180726be3: mov rax, r10
    rax = v4846;

    // 0x180726be6: sub rax, r8
    rax = t89;

    // 0x180726bf3: add r14, rax
    r14 = t90;

    // 0x180726bfa: add r14, r8
    r14 = v4864;

    // 0x180726c07: mov rax, rbx
    rax = v4096;

    // 0x180726c0a: xor rax, rsi
    rax = v4904;

    // 0x180726c11: mov rcx, rax
    rcx = v4915;

    // 0x180726c18: mov rdx, rax
    rdx = v4915;

    // 0x180726c2f: mov r9, rbx
    r9 = v4096;

    // 0x180726c32: xor r9, r8
    r9 = v4951;

    // 0x180726c39: mov rcx, r9
    rcx = v4962;

    // 0x180726c40: mov rax, r9
    rax = v4962;

    // 0x180726c62: mov r8, rbx
    r8 = v4096;

    // 0x180726c65: xor r8, rsi
    r8 = v5013;

    // 0x180726c6c: mov rcx, r8
    rcx = v5024;

    // 0x180726c73: mov r9, r8
    r9 = v5024;

    // 0x180726c8a: mov rdx, rcx
    rdx = v5055;

    // 0x180726cac: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2848;

    // 0x180726cb2: mov r10, r15
    r10 = v2808;

    // 0x180726cc9: sub r13, r14
    r13 = t91;

    // 0x180726cda: mov rcx, rdx
    rcx = v5062;

    // 0x180726ced: mov r9, rbx
    r9 = v4096;

    // 0x180726cf0: xor r9, rsi
    r9 = v5175;

    // 0x180726cf7: mov rcx, r9
    rcx = v5186;

    // 0x180726cfe: mov r11, r9
    r11 = v5186;

    // 0x180726d47: mov rsi, rbx
    rsi = v4096;

    // 0x180726d4a: xor rsi, rdx
    rsi = v5284;

    // 0x180726d51: mov rcx, rsi
    rcx = v5295;

    // 0x180726d58: mov r11, rsi
    r11 = v5295;

    // 0x180726d73: mov rax, r11
    rax = v5335;

    // 0x180726d76: sub rax, r14
    rax = t92;

    // 0x180726d79: sub rax, r13
    rax = v5355;

    // 0x180726d86: add rdi, rax
    rdi = t93;

    // 0x180726d93: mov r8, r12
    r8 = v4059;

    // 0x180726d96: mov rax, r12
    rax = v4059;

    // 0x180726d99: xor rax, rdx
    rax = t94;

    // 0x180726d9c: imul rax, rdx
    rax = t95;

    // 0x180726da0: mov rcx, rax
    rcx = v5394;

    // 0x180726da3: shr rcx, 0x3c
    rcx = t96;

    // 0x180726da7: mov r11, rax
    r11 = v5394;

    // 0x180726daa: shr r11, 0x20
    r11 = t97;

    // 0x180726dae: shr r11, cl
    r11 = t98;

    // 0x180726db1: xor r11, rax
    r11 = t99;

    // 0x180726dbe: mov r15, r12
    r15 = v4059;

    // 0x180726dc1: xor r15, rbx
    r15 = t100;

    // 0x180726dc4: imul r15, rbx
    r15 = t101;

    // 0x180726dc8: mov rcx, r15
    rcx = v5441;

    // 0x180726dcb: shr rcx, 0x3c
    rcx = t102;

    // 0x180726dcf: mov rax, r15
    rax = v5441;

    // 0x180726dd2: shr rax, 0x20
    rax = t103;

    // 0x180726dd6: shr rax, cl
    rax = t104;

    // 0x180726dd9: imul r11, rdx
    r11 = t105;

    // 0x180726ddd: xor rax, r15
    rax = t106;

    // 0x180726de0: imul rax, rbx
    rax = t107;

    // 0x180726df5: add rbx, r14
    rbx = v4896;

    // 0x180726e02: sub rdx, rbx
    rdx = t108;

    // 0x180726e10: xor r11, rax
    r11 = t109;

    // 0x180726e2e: mov r15, r12
    r15 = v4059;

    // 0x180726e31: xor r15, r11
    r15 = t110;

    // 0x180726e34: imul r15, r11
    r15 = t111;

    // 0x180726e38: mov rcx, r15
    rcx = v5567;

    // 0x180726e3b: shr rcx, 0x3c
    rcx = t112;

    // 0x180726e3f: mov r12, r15
    r12 = v5567;

    // 0x180726e42: shr r12, 0x20
    r12 = t113;

    // 0x180726e46: shr r12, cl
    r12 = t114;

    // 0x180726e49: mov r9, qword ptr [rbp - 0x90]
    r9 = v2673;

    // 0x180726e50: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x180726e5a: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x180726e62: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x180726e6d: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x180726e78: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x180726e94: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x180726eb0: mov rcx, qword ptr [r9 + 0x178]
    rcx = v2057;

    // 0x180726ee8: mov r10, qword ptr [rbp - 0x40]
    r10 = v2890;

    // 0x180726eec: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2875;

    // 0x180726ef4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3022;

    // 0x180726ef8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3184;

    // 0x180726f00: mov rsi, r10
    rsi = v5754;

    // 0x180726f03: xor r12, r15
    r12 = t115;

    // 0x180726f06: imul r12, r11
    r12 = t116;

    // 0x180726f0a: xor r12, rax
    r12 = t117;

    // 0x180726f28: mov r11, r8
    r11 = v5383;

    // 0x180726f2b: xor r11, r10
    r11 = t118;

    // 0x180726f2e: imul r11, r10
    r11 = t119;

    // 0x180726f32: mov rcx, r11
    rcx = v5829;

    // 0x180726f35: shr rcx, 0x3c
    rcx = t120;

    // 0x180726f39: mov r15, r11
    r15 = v5829;

    // 0x180726f3c: shr r15, 0x20
    r15 = t121;

    // 0x180726f40: shr r15, cl
    r15 = t122;

    // 0x180726f4d: mov r9, qword ptr [rbp - 0x80]
    r9 = v3095;

    // 0x180726f55: xor r15, r11
    r15 = t123;

    // 0x180726f58: imul r15, r10
    r15 = t124;

    // 0x180726f5c: xor r15, rax
    r15 = t125;

    // 0x180726f6c: sete sil
    rsi = t126;

    // 0x180726f85: mov r11, r8
    r11 = v5383;

    // 0x180726f88: xor r11, r10
    r11 = t127;

    // 0x180726f8b: imul r11, r10
    r11 = t128;

    // 0x180726f8f: mov rcx, r11
    rcx = v5929;

    // 0x180726f92: shr rcx, 0x3c
    rcx = t129;

    // 0x180726f96: mov r9, r11
    r9 = v5929;

    // 0x180726f99: shr r9, 0x20
    r9 = t130;

    // 0x180726f9d: shr r9, cl
    r9 = t131;

    // 0x180726faa: mov r12, qword ptr [rbp - 0x38]
    r12 = v3155;

    // 0x180726fb2: xor r9, r11
    r9 = t132;

    // 0x180726fb5: imul r9, r10
    r9 = t133;

    // 0x180726fb9: xor r9, rax
    r9 = t134;

    // 0x180726fc0: mov rax, r9
    rax = v5984;

    // 0x180726fc3: sub rax, r14
    rax = t135;

    // 0x180726fc6: sub rax, r13
    rax = v6004;

    // 0x180726fc9: sub rax, rdi
    rax = v6012;

    // 0x180726fcc: sub rax, rdx
    rax = v6020;

    // 0x180726fd9: add rcx, rax
    rcx = t136;

    // 0x180726fdc: add rbx, qword ptr [rbp - 0xd8]
    rbx = t137;

    // 0x180726fe3: add rbx, rdx
    rbx = v6046;

    // 0x180726ff0: add rdx, rbx
    rdx = t138;

    // 0x180726ff3: mov al, byte ptr [rbp - 0x30]
    rax = t139;

    // 0x180726ff6: and al, byte ptr [rbp - 1]
    rax = t140;

    // 0x180726ff9: and al, sil
    rax = t141;

    // 0x180726ffc: movzx eax, al
    rax = t142;

    // 0x180727009: mov rdi, rax
    rdi = v6092;

    // 0x180727010: add rdx, rcx
    rdx = v6064;

    // 0x180727035: xor rax, qword ptr [rbp - 0x68]
    rax = t143;

    // 0x180727039: mov r8, qword ptr [rbp - 0x48]
    r8 = v5242;

    // 0x180727041: mov r9, qword ptr [rbp - 0x10]
    r9 = v5611;

    // 0x180727045: mov rcx, r9
    rcx = v6170;

    // 0x180727048: sub rcx, rax
    rcx = t144;

    // 0x180727058: mov bl, byte ptr [rbp - 0x28]
    rbx = t145;

    // 0x180727074: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3201;

    // 0x180727078: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3051;

    // 0x180727084: setne sil
    rsi = t146;

    // 0x180727088: or sil, bl
    rsi = t146;

    // 0x18072708b: and sil, dl
    rsi = t146;

    // 0x180727092: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5518;

    // 0x1807270a0: imul rcx, rdx
    rcx = v6174;

    // 0x1807270ae: imul rdx, r9
    rdx = t147;

    // 0x1807270b2: sub rdx, rax
    rdx = t148;

    // 0x1807270b5: add rax, rcx
    rax = t149;

    // 0x1807270b8: sub rdx, rcx
    rdx = t150;

    // 0x1807270bf: add rdx, rax
    rdx = v6309;

    // 0x1807270d4: imul rdi, qword ptr [rbp - 0xd0]
    rdi = t151;

    // 0x1807270dc: mov edx, edi
    rdx = t152;

    // 0x1807270de: or edx, r9d
    rdx = t153;

    // 0x1807270e1: lea r14d, [r9 + rdi*2]
    r14 = t154;

    // 0x1807270e5: sub r14d, edx
    r14 = t155;

    // 0x1807270e8: lea esi, [rdi + r9]
    rsi = t156;

    // 0x1807270ec: mov eax, esi
    rax = t156;

    // 0x1807270ee: sub esi, edx
    rsi = t157;

    // 0x1807270f0: lea r11d, [rdi + 1]
    r11 = t158;

    // 0x1807270f4: mov edx, esi
    rdx = t157;

    // 0x1807270f6: and esi, r11d
    rsi = t159;

    // 0x1807270f9: inc r14d
    r14 = t160;

    // 0x1807270fc: mov r10d, r14d
    r10 = t160;

    // 0x1807270ff: sub r14d, esi
    r14 = t161;

    // 0x180727102: mov rcx, r8
    rcx = v6228;

    // 0x180727105: sub rcx, qword ptr [rbp - 0xc8]
    rcx = t162;

    // 0x18072710c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5266;

    // 0x180727113: or rsi, qword ptr [rbp - 0xf0]
    rsi = v5147;

    // 0x18072712e: mov r8d, edi
    r8 = t163;

    // 0x180727131: and r8d, esi
    r8 = t164;

    // 0x180727134: and eax, esi
    rax = t165;

    // 0x180727136: and edx, esi
    rdx = t166;

    // 0x180727138: and r11d, esi
    r11 = t167;

    // 0x18072713b: and r10d, esi
    r10 = t168;

    // 0x18072713e: and r14d, esi
    r14 = t169;

    // 0x180727141: shr r9, 0x1b
    r9 = t170;

    // 0x180727145: mov r12, rdi
    r12 = v6352;

    // 0x180727148: shr r12, 0x1b
    r12 = t171;

    // 0x18072714c: mov ecx, r12d
    rcx = t172;

    // 0x18072714f: and ecx, esi
    rcx = t173;

    // 0x180727157: mov ebx, r12d
    rbx = t174;

    // 0x18072715a: or ebx, r9d
    rbx = t175;

    // 0x180727163: seta r13b
    r13 = t176;

    // 0x180727173: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3336;

    // 0x18072718a: seta al
    rax = t177;

    // 0x180727193: lea edx, [r12 + r9]
    rdx = t178;

    // 0x180727197: add edx, r13d
    rdx = t179;

    // 0x18072719a: mov ecx, edx
    rcx = t179;

    // 0x18072719c: and ecx, esi
    rcx = t180;

    // 0x1807271a4: sub edx, ebx
    rdx = t181;

    // 0x1807271a6: sub edx, eax
    rdx = t182;

    // 0x1807271a8: mov eax, edx
    rax = t182;

    // 0x1807271aa: and eax, esi
    rax = t183;

    // 0x1807271b4: seta cl
    rcx = t184;

    // 0x1807271b7: add ecx, r12d
    rcx = t185;

    // 0x1807271ba: and ecx, 0x1f
    rcx = t186;

    // 0x1807271c3: seta r12b
    r12 = t187;

    // 0x1807271c7: lea eax, [rdx + r12]
    rax = t188;

    // 0x1807271d2: add eax, ecx
    rax = t189;

    // 0x1807271d4: mov r8d, eax
    r8 = t189;

    // 0x1807271d7: and r8d, esi
    r8 = t190;

    // 0x1807271e1: and edx, ecx
    rdx = t191;

    // 0x1807271e9: seta r8b
    r8 = t192;

    // 0x1807271fb: mov r15, qword ptr [rbp - 0x190]
    r15 = v3407;

    // 0x180727202: mov r11, qword ptr [rbp - 0x118]
    r11 = v6597;

    // 0x18072720d: add edx, r8d
    rdx = t193;

    // 0x180727210: sub eax, edx
    rax = t194;

    // 0x180727212: and esi, eax
    rsi = t195;

    // 0x180727214: shl rax, 0x1b
    rax = t196;

    // 0x180727218: or r14, rax
    r14 = t197;

    // 0x18072721b: mov rax, qword ptr [rbp - 0x10]
    rax = v5611;

    // 0x18072721f: shr rax, 0x36
    rax = t198;

    // 0x180727227: shr rdi, 0x36
    rdi = t199;

    // 0x18072722b: mov r10d, edi
    r10 = t200;

    // 0x18072722e: or r10d, eax
    r10 = t201;

    // 0x180727233: mov r8d, dword ptr [rbp - 0xb8]
    r8 = t180;

    // 0x180727241: seta al
    rax = t202;

    // 0x180727244: add r9d, r13d
    r9 = t203;

    // 0x180727251: sete r15b
    r15 = t204;

    // 0x180727255: and r15d, r13d
    r15 = t205;

    // 0x180727258: or r15d, eax
    r15 = t206;

    // 0x18072725d: mov r11d, dword ptr [rbp - 0xb4]
    r11 = t190;

    // 0x180727267: seta al
    rax = t207;

    // 0x180727277: sete r9b
    r9 = t208;

    // 0x18072727b: and r9d, r12d
    r9 = t209;

    // 0x18072727e: or r9d, eax
    r9 = t210;

    // 0x180727291: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3467;

    // 0x180727298: mov rcx, qword ptr [rcx + r8]
    rcx = v6812;

    // 0x18072729c: seta al
    rax = t211;

    // 0x1807272a9: mov r13, qword ptr [rbp - 0x198]
    r13 = v3525;

    // 0x1807272b4: mov ecx, dword ptr [rbp - 0x88]
    rcx = t212;

    // 0x1807272ba: add ebx, ecx
    rbx = t213;

    // 0x1807272bc: neg ebx
    rbx = t214;

    // 0x1807272c7: sete r8b
    r8 = t215;

    // 0x1807272cb: and r8d, ecx
    r8 = t216;

    // 0x1807272ce: or r8d, eax
    r8 = t217;

    // 0x1807272e0: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3596;

    // 0x1807272e7: mov rsi, qword ptr [rax + rsi]
    rsi = v7033;

    // 0x1807272eb: mov rax, qword ptr [rbp - 0x170]
    rax = v3983;

    // 0x1807272f2: mov r11, qword ptr [rbp - 0x168]
    r11 = v4021;

    // 0x1807272fd: seta cl
    rcx = t218;

    // 0x180727304: sete bl
    rbx = t219;

    // 0x180727307: and ebx, dword ptr [rbp - 0x50]
    rbx = t220;

    // 0x18072730a: or ebx, ecx
    rbx = t221;

    // 0x18072730c: add r8d, r10d
    r8 = t222;

    // 0x18072730f: add r8d, ebx
    r8 = t223;

    // 0x180727312: add edi, dword ptr [rbp - 0x10]
    rdi = t224;

    // 0x180727315: add edi, r15d
    rdi = t225;

    // 0x180727318: add edi, r9d
    rdi = t226;

    // 0x18072731b: sub edi, r8d
    rdi = t227;

    // 0x180727328: and rdx, r14
    rdx = t228;

    // 0x18072732b: shl rdi, 0x36
    rdi = t229;

    // 0x18072732f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5637;

    // 0x180727336: sub rdx, rcx
    rdx = t230;

    // 0x180727339: add rdx, rdi
    rdx = t231;

    // 0x18072733c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6455;

    // 0x180727343: sub rdx, rdi
    rdx = v7246;

    // 0x180727346: mov r13, qword ptr [rbp - 0x18]
    r13 = v5518;

    // 0x18072734e: add rdx, rdi
    rdx = v7254;

    // 0x180727351: add rcx, rdx
    rcx = v7236;

    // 0x18072735c: add rdx, rcx
    rdx = v7278;

    // 0x18072735f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2808;

    // 0x180727386: mov r9, rsi
    r9 = v7124;

    // 0x18072738d: mov r8, rax
    r8 = v7130;

    // 0x1807273cc: mov r15, rax
    r15 = v7130;

    // 0x1807273e4: mov r14, qword ptr [rbp - 0x188]
    r14 = v4038;

    // 0x1807273eb: add r11, r14
    r11 = v7517;

    // 0x18072743d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5650;

    // 0x180727444: sub rdi, rsi
    rdi = t232;

    // 0x180727447: mov r10, qword ptr [rbp - 0x28]
    r10 = v6437;

    // 0x180727459: imul r8, rsi
    r8 = t233;

    // 0x180727467: imul rcx, rsi
    rcx = t234;

    // 0x18072746b: add rsi, rdi
    rsi = v7663;

    // 0x18072746e: sub r8, rdi
    r8 = v7681;

    // 0x180727471: sub rcx, rdi
    rcx = v7687;

    // 0x180727474: mov r14, r13
    r14 = v7264;

    // 0x18072747b: add rsi, r8
    rsi = v7691;

    // 0x18072747e: sub rcx, r8
    rcx = v7707;

    // 0x180727481: mov r15, qword ptr [rbp - 0x20]
    r15 = v6092;

    // 0x180727489: add rcx, rsi
    rcx = v7721;

    // 0x180727496: mov r8, qword ptr [rbp - 0x130]
    r8 = v5663;

    // 0x1807274a5: add r13, r8
    r13 = v7753;

    // 0x1807274a8: mov r12, qword ptr [rbp - 0x40]
    r12 = v2890;

    // 0x1807274ac: mov r8, qword ptr [rbp - 0x138]
    r8 = v5676;

    // 0x1807274b3: sub r8, r12
    r8 = v7773;

    // 0x1807274b6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6278;

    // 0x1807274ba: or rsi, r15
    rsi = v7783;

    // 0x1807274bd: imul rsi, r8
    rsi = v7775;

    // 0x1807274c1: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v4297;

    // 0x1807274c8: or rbx, qword ptr [rbp - 0xe0]
    rbx = t235;

    // 0x1807274cf: or rbx, qword ptr [rbp - 0x1a8]
    rbx = t236;

    // 0x1807274d6: or rbx, qword ptr [rbp - 0x1c0]
    rbx = t237;

    // 0x1807274eb: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v3292;

    // 0x1807274f2: imul r9, r11
    r9 = t238;

    // 0x1807274f6: or rbx, qword ptr [rbp - 0xb0]
    rbx = v7812;

    // 0x1807274fd: or rbx, r10
    rbx = v7829;

    // 0x180727500: imul rbx, r11
    rbx = t239;

    // 0x180727512: imul r8, rbx
    r8 = t240;

    // 0x180727516: add r8, r9
    r8 = t241;

    // 0x180727519: imul r10, r11
    r10 = t242;

    // 0x18072751d: add r10, qword ptr [rbp - 0x128]
    r10 = t243;

    // 0x180727524: imul rbx, rdi
    rbx = t244;

    // 0x180727532: imul rdi, r11
    rdi = t245;

    // 0x180727536: add r10, rbx
    r10 = t246;

    // 0x180727539: add rdi, rbx
    rdi = t247;

    // 0x180727540: add r8, r10
    r8 = v7855;

    // 0x180727543: sub rdi, r10
    rdi = v7893;

    // 0x18072754a: add rdi, r8
    rdi = v7905;

    // 0x180727557: mov r9, qword ptr [rbp - 0x140]
    r9 = v5689;

    // 0x180727566: add r8, r9
    r8 = v7935;

    // 0x180727596: add rsi, r12
    rsi = v7792;

    // 0x1807275ab: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v4079;

    // 0x1807275b2: mov r15, qword ptr [rbp - 0x1d8]
    r15 = v4138;

    // 0x1807275b9: mov r14, qword ptr [rbp - 0x10]
    r14 = v7521;

    // 0x1807275c7: mov r14, r11
    r14 = v8082;

    // 0x1807275ce: or r9, r14
    r9 = v8092;

    // 0x1807275f1: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1807275f8: mov rax, qword ptr [rbp - 0x38]
    rax = v6116;

    // 0x180727600: mov rax, qword ptr [rbp - 0x60]
    rax = v6329;

    // 0x18072764f: or rax, rcx
    rax = v8286;

    // 0x180727652: mov rcx, qword ptr [rbp - 0x200]
    rcx = v3632;

    // 0x180727659: or rcx, qword ptr [rbp - 0x68]
    rcx = v6186;

    // 0x18072765d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4817;

    // 0x180727664: or rcx, r9
    rcx = v8309;

    // 0x180727667: or rcx, qword ptr [rbp - 0x28]
    rcx = v6437;

    // 0x18072766b: mov rsi, rcx
    rsi = v8318;

    // 0x180727678: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2890;

    // 0x180727680: sub rdx, rax
    rdx = v8329;

    // 0x180727687: add rdx, rax
    rdx = v8293;

    // 0x18072768a: mov rax, qword ptr [rbp - 0x1f0]
    rax = v4098;

    // 0x180727691: sub rax, rdx
    rax = v8355;

    // 0x180727699: sub rcx, rdx
    rcx = v8331;

    // 0x18072769c: add rdx, rax
    rdx = v8365;

    // 0x18072769f: sub rcx, rax
    rcx = v8369;

    // 0x1807276a2: mov r13, qword ptr [rbp - 0x20]
    r13 = v6092;

    // 0x1807276aa: add rcx, rdx
    rcx = v8377;

    // 0x1807276bf: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5702;

    // 0x1807276c6: imul rax, rcx
    rax = t248;

    // 0x1807276ce: add rax, rcx
    rax = v8420;

    // 0x1807276d9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5728;

    // 0x1807276f1: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5715;

    // 0x18072770b: mov rsi, rdx
    rsi = v8481;

    // 0x18072770e: mov al, byte ptr [rbp - 1]
    rax = t249;

    // 0x180727711: and al, byte ptr [rbp - 0x70]
    rax = t250;

    // 0x180727714: and al, byte ptr [rbp - 0x30]
    rax = t251;

    // 0x180727717: movzx eax, al
    rax = t252;

    // 0x18072771a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2808;

    // 0x180727721: or eax, edi
    rax = t253;

    // 0x180727733: imul rcx, rdx
    rcx = v8473;

    // 0x18072775f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5741;

    // 0x18072776e: add rax, rcx
    rax = v8585;

    // 0x180727783: add r10, qword ptr [rbp - 0x1f8]
    r10 = t254;

    // 0x18072778a: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v4464;

    // 0x180727791: imul r10, r8
    r10 = t255;

    // 0x180727795: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v4846;

    // 0x18072779c: sub rdx, r10
    rdx = t256;

    // 0x1807277a9: add rcx, rdx
    rcx = t257;

    // 0x1807277b0: lea rsi, [r10 + rcx]
    rsi = v8626;

    // 0x1807277b4: mov r9, qword ptr [rbp - 0x180]
    r9 = v5335;

    // 0x1807277bb: sub r9, rsi
    r9 = t258;

    // 0x1807277c8: add rdx, r9
    rdx = t259;

    // 0x1807277d8: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5598;

    // 0x1807277df: add r10, r15
    r10 = t260;

    // 0x1807277e2: lea r11, [rsi + r15]
    r11 = t261;

    // 0x1807277e6: mov rbx, qword ptr [rbp - 0x178]
    rbx = v5624;

    // 0x1807277fa: imul rdi, r8
    rdi = t262;

    // 0x180727808: imul r8, r14
    r8 = t263;

    // 0x18072780c: add r8, rbx
    r8 = t264;

    // 0x18072780f: sub rbx, r11
    rbx = t265;

    // 0x180727812: add rbx, r9
    rbx = t266;

    // 0x180727815: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5266;

    // 0x180727820: sub rbx, rdx
    rbx = v8735;

    // 0x18072782d: add r9, rbx
    r9 = t267;

    // 0x180727830: mov rax, qword ptr [rbp - 0x80]
    rax = v5984;

    // 0x180727834: sub rax, rsi
    rax = t268;

    // 0x180727837: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5518;

    // 0x18072783f: sub rax, rdx
    rax = v8769;

    // 0x180727842: sub rax, r9
    rax = v8783;

    // 0x18072784f: add rsi, rax
    rsi = t269;

    // 0x180727852: add r10, rcx
    r10 = v8687;

    // 0x180727855: add r10, rdx
    r10 = v8809;

    // 0x180727858: add r10, r9
    r10 = v8817;

    // 0x180727865: add rcx, r10
    rcx = t270;

    // 0x18072786c: add rcx, rsi
    rcx = v8835;

    // 0x180727896: add rax, rdi
    rax = t271;

    // 0x180727899: imul rax, qword ptr [rbp - 0xe0]
    rax = v8889;

    // 0x1807278a1: sub rdi, rax
    rdi = t272;

    // 0x1807278ae: add rcx, rdi
    rcx = t273;

    // 0x1807278b9: sub rdi, rcx
    rdi = v8901;

    // 0x1807278c6: add rdx, rdi
    rdx = t274;

    // 0x1807278d1: sub rdi, rdx
    rdi = v8923;

    // 0x1807278de: add rsi, rdi
    rsi = t275;

    // 0x1807278e5: sub rdi, rsi
    rdi = v8945;

    // 0x1807278f2: add r9, rdi
    r9 = t276;

    // 0x1807278f9: sub rdi, r9
    rdi = v8967;

    // 0x1807278fc: add rdi, r14
    rdi = t277;

    // 0x180727903: add r8, rax
    r8 = t278;

    // 0x180727906: add r8, rcx
    r8 = v9009;

    // 0x180727909: add r8, rdx
    r8 = v9017;

    // 0x18072790c: add r8, rsi
    r8 = v9025;

    // 0x18072790f: add r8, r9
    r8 = v9033;

    // 0x180727912: add r8, rdi
    r8 = v9041;

    // 0x18072791f: add rax, r8
    rax = t279;

    // 0x180727922: add rax, qword ptr [rbp - 0x38]
    rax = t280;

    // 0x18072792d: pop rbp
    rbp = v2057;

    // 0x18039c097: mov rsp, r12
    rsp = v8165;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8180;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7298;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7743;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7763;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8021;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7925;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7945;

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
    rax = v8399;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8430;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8595;

    // 0x18039c0a7: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t281;
    *(uint8_t*)0x7fff001fee4e = t282;
    *(uint8_t*)0x7fff001fee4d = t283;
    *(uint8_t*)0x7fff001fee4c = t284;
    *(uint8_t*)0x7fff001fee4b = t285;
    *(uint8_t*)0x7fff001fee4a = t286;
    *(uint8_t*)0x7fff001fee49 = t287;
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
    *(uint8_t*)0x7fff001fee7f = t288;
    *(uint8_t*)0x7fff001fee7e = t289;
    *(uint8_t*)0x7fff001fee7d = t290;
    *(uint8_t*)0x7fff001fee7c = t291;
    *(uint8_t*)0x7fff001fee7b = t292;
    *(uint8_t*)0x7fff001fee7a = t293;
    *(uint8_t*)0x7fff001fee79 = t294;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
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
    *(uint8_t*)0x7fff001feebf = t302;
    *(uint8_t*)0x7fff001feebe = t303;
    *(uint8_t*)0x7fff001feebd = t304;
    *(uint8_t*)0x7fff001feebc = t305;
    *(uint8_t*)0x7fff001feebb = t306;
    *(uint8_t*)0x7fff001feeba = t307;
    *(uint8_t*)0x7fff001feeb9 = t308;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t309;
    *(uint8_t*)0x7fff001feec6 = t310;
    *(uint8_t*)0x7fff001feec5 = t311;
    *(uint8_t*)0x7fff001feec4 = t312;
    *(uint8_t*)0x7fff001feec3 = t313;
    *(uint8_t*)0x7fff001feec2 = t314;
    *(uint8_t*)0x7fff001feec1 = t315;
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
    *(uint8_t*)0x7fff001feee7 = t316;
    *(uint8_t*)0x7fff001feee6 = t317;
    *(uint8_t*)0x7fff001feee5 = t318;
    *(uint8_t*)0x7fff001feee4 = t319;
    *(uint8_t*)0x7fff001feee3 = t320;
    *(uint8_t*)0x7fff001feee2 = t321;
    *(uint8_t*)0x7fff001feee1 = t322;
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
    *(uint8_t*)0x7fff001feeff = t323;
    *(uint8_t*)0x7fff001feefe = t324;
    *(uint8_t*)0x7fff001feefd = t325;
    *(uint8_t*)0x7fff001feefc = t326;
    *(uint8_t*)0x7fff001feefb = t327;
    *(uint8_t*)0x7fff001feefa = t328;
    *(uint8_t*)0x7fff001feef9 = t329;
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
    *(uint8_t*)0x7fff001fef0f = t330;
    *(uint8_t*)0x7fff001fef0e = t331;
    *(uint8_t*)0x7fff001fef0d = t332;
    *(uint8_t*)0x7fff001fef0c = t333;
    *(uint8_t*)0x7fff001fef0b = t334;
    *(uint8_t*)0x7fff001fef0a = t335;
    *(uint8_t*)0x7fff001fef09 = t336;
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
    *(uint8_t*)0x7fff001fef37 = t337;
    *(uint8_t*)0x7fff001fef36 = t338;
    *(uint8_t*)0x7fff001fef35 = t339;
    *(uint8_t*)0x7fff001fef34 = t340;
    *(uint8_t*)0x7fff001fef33 = t341;
    *(uint8_t*)0x7fff001fef32 = t342;
    *(uint8_t*)0x7fff001fef31 = t343;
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
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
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
    *(uint8_t*)0x7fff001fef7f = t351;
    *(uint8_t*)0x7fff001fef7e = t352;
    *(uint8_t*)0x7fff001fef7d = t353;
    *(uint8_t*)0x7fff001fef7c = t354;
    *(uint8_t*)0x7fff001fef7b = t355;
    *(uint8_t*)0x7fff001fef7a = t356;
    *(uint8_t*)0x7fff001fef79 = t357;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t358;
    *(uint8_t*)0x7fff001fefbe = t359;
    *(uint8_t*)0x7fff001fefbd = t360;
    *(uint8_t*)0x7fff001fefbc = t361;
    *(uint8_t*)0x7fff001fefbb = t362;
    *(uint8_t*)0x7fff001fefba = t363;
    *(uint8_t*)0x7fff001fefb9 = t364;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bbc26: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180076c0f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180076c20: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180726525: push rbp
    *(uint8_t*)0x7fff001fee37 = t358;
    *(uint8_t*)0x7fff001fee36 = t359;
    *(uint8_t*)0x7fff001fee35 = t360;
    *(uint8_t*)0x7fff001fee34 = t361;
    *(uint8_t*)0x7fff001fee33 = t362;
    *(uint8_t*)0x7fff001fee32 = t363;
    *(uint8_t*)0x7fff001fee31 = t364;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18072655d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa4f71abb0728d888;

    // 0x180726570: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd542332880cae0c6;

    // 0x180726584: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd542332880cae0c5;

    // 0x180726597: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2875;

    // 0x1807265b0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2890;

    // 0x1807265ba: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807265d6: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807265fb: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3022;

    // 0x180726634: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t365;
    *(uint8_t*)0x7fff001fedb6 = t366;
    *(uint8_t*)0x7fff001fedb5 = t367;
    *(uint8_t*)0x7fff001fedb4 = t368;
    *(uint8_t*)0x7fff001fedb3 = t369;
    *(uint8_t*)0x7fff001fedb2 = t370;
    *(uint8_t*)0x7fff001fedb1 = t371;
    *(uint64_t*)0x7fff001fedb0 = v3095;

    // 0x180726662: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t372;
    *(uint8_t*)0x7fff001fedfe = t373;
    *(uint8_t*)0x7fff001fedfd = t374;
    *(uint8_t*)0x7fff001fedfc = t375;
    *(uint8_t*)0x7fff001fedfb = t376;
    *(uint8_t*)0x7fff001fedfa = t377;
    *(uint8_t*)0x7fff001fedf9 = t378;
    *(uint64_t*)0x7fff001fedf8 = v3155;

    // 0x180726670: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xed;
    *(uint64_t*)0x7fff001fedc0 = v3184;

    // 0x18072667b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t379;
    *(uint8_t*)0x7fff001fedbe = t380;
    *(uint8_t*)0x7fff001fedbd = t381;
    *(uint8_t*)0x7fff001fedbc = t382;
    *(uint8_t*)0x7fff001fedbb = t383;
    *(uint8_t*)0x7fff001fedba = t384;
    *(uint8_t*)0x7fff001fedb9 = t385;
    *(uint64_t*)0x7fff001fedb8 = v3201;

    // 0x18072668c: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x6e;
    *(uint8_t*)0x7fff001fec2e = 0x72;
    *(uint8_t*)0x7fff001fec2d = 0x37;
    *(uint8_t*)0x7fff001fec2c = 0x66;
    *(uint8_t*)0x7fff001fec2b = 0xfa;
    *(uint8_t*)0x7fff001fec2a = 0xe2;
    *(uint8_t*)0x7fff001fec29 = 0x28;
    *(uint64_t*)0x7fff001fec28 = v3218;

    // 0x1807266a2: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xc8;
    *(uint8_t*)0x7fff001fed36 = 0x56;
    *(uint8_t*)0x7fff001fed35 = 0x1e;
    *(uint8_t*)0x7fff001fed34 = 0x66;
    *(uint8_t*)0x7fff001fed33 = 0xb1;
    *(uint8_t*)0x7fff001fed32 = 0x22;
    *(uint8_t*)0x7fff001fed31 = 0x57;
    *(uint64_t*)0x7fff001fed30 = v3245;

    // 0x1807266ad: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v3264;

    // 0x1807266ec: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t386;
    *(uint8_t*)0x7fff001fedae = t387;
    *(uint8_t*)0x7fff001fedad = t388;
    *(uint8_t*)0x7fff001fedac = t389;
    *(uint8_t*)0x7fff001fedab = t390;
    *(uint8_t*)0x7fff001fedaa = t391;
    *(uint8_t*)0x7fff001feda9 = t392;
    *(uint64_t*)0x7fff001feda8 = v3336;

    // 0x18072671a: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t393;
    *(uint8_t*)0x7fff001fed96 = t394;
    *(uint8_t*)0x7fff001fed95 = t395;
    *(uint8_t*)0x7fff001fed94 = t396;
    *(uint8_t*)0x7fff001fed93 = t397;
    *(uint8_t*)0x7fff001fed92 = t398;
    *(uint8_t*)0x7fff001fed91 = t399;
    *(uint64_t*)0x7fff001fed90 = v3051;

    // 0x180726724: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t400;
    *(uint8_t*)0x7fff001feca6 = t401;
    *(uint8_t*)0x7fff001feca5 = t402;
    *(uint8_t*)0x7fff001feca4 = t403;
    *(uint8_t*)0x7fff001feca3 = t404;
    *(uint8_t*)0x7fff001feca2 = t405;
    *(uint8_t*)0x7fff001feca1 = t406;
    *(uint64_t*)0x7fff001feca0 = v3407;

    // 0x180726755: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = t407;
    *(uint8_t*)0x7fff001fec86 = t408;
    *(uint8_t*)0x7fff001fec85 = t409;
    *(uint8_t*)0x7fff001fec84 = t410;
    *(uint8_t*)0x7fff001fec83 = t411;
    *(uint8_t*)0x7fff001fec82 = t412;
    *(uint8_t*)0x7fff001fec81 = t413;
    *(uint64_t*)0x7fff001fec80 = v3467;

    // 0x180726783: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t414;
    *(uint8_t*)0x7fff001fec9e = t415;
    *(uint8_t*)0x7fff001fec9d = t416;
    *(uint8_t*)0x7fff001fec9c = t417;
    *(uint8_t*)0x7fff001fec9b = t418;
    *(uint8_t*)0x7fff001fec9a = t419;
    *(uint8_t*)0x7fff001fec99 = t420;
    *(uint64_t*)0x7fff001fec98 = v3525;

    // 0x1807267ae: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t421;
    *(uint8_t*)0x7fff001fec4e = t422;
    *(uint8_t*)0x7fff001fec4d = t423;
    *(uint8_t*)0x7fff001fec4c = t424;
    *(uint8_t*)0x7fff001fec4b = t425;
    *(uint8_t*)0x7fff001fec4a = t426;
    *(uint8_t*)0x7fff001fec49 = t427;
    *(uint64_t*)0x7fff001fec48 = v3292;

    // 0x1807267bb: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t428;
    *(uint8_t*)0x7fff001fec96 = t429;
    *(uint8_t*)0x7fff001fec95 = t430;
    *(uint8_t*)0x7fff001fec94 = t431;
    *(uint8_t*)0x7fff001fec93 = t432;
    *(uint8_t*)0x7fff001fec92 = t433;
    *(uint8_t*)0x7fff001fec91 = t434;
    *(uint64_t*)0x7fff001fec90 = v3596;

    // 0x1807267ce: cmp r15, rax
    *(bytes<0>*)<sym> = 0x33f14d1ac83f6fbb;

    // 0x1807267d4: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3632;

    // 0x1807267e7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x33f14d1ac83f6fbc;

    // 0x1807267f0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3662;

    // 0x1807267f7: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x180726854: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2848;

    // 0x18072690e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v3983;

    // 0x180726918: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2827;

    // 0x180726923: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4021;

    // 0x180726931: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4038;

    // 0x18072695d: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4079;

    // 0x180726976: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4098;

    // 0x180726984: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t435;
    *(uint8_t*)0x7fff001fedce = t436;
    *(uint8_t*)0x7fff001fedcd = t437;
    *(uint8_t*)0x7fff001fedcc = t438;
    *(uint8_t*)0x7fff001fedcb = t439;
    *(uint8_t*)0x7fff001fedca = t440;
    *(uint8_t*)0x7fff001fedc9 = t441;
    *(uint64_t*)0x7fff001fedc8 = v4113;

    // 0x180726992: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t442;
    *(uint8_t*)0x7fff001fec5e = t443;
    *(uint8_t*)0x7fff001fec5d = t444;
    *(uint8_t*)0x7fff001fec5c = t445;
    *(uint8_t*)0x7fff001fec5b = t446;
    *(uint8_t*)0x7fff001fec5a = t447;
    *(uint8_t*)0x7fff001fec59 = t448;
    *(uint64_t*)0x7fff001fec58 = v4138;

    // 0x18072699f: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t449;
    *(uint8_t*)0x7fff001fec3e = t450;
    *(uint8_t*)0x7fff001fec3d = t451;
    *(uint8_t*)0x7fff001fec3c = t452;
    *(uint8_t*)0x7fff001fec3b = t453;
    *(uint8_t*)0x7fff001fec3a = t454;
    *(uint8_t*)0x7fff001fec39 = t455;
    *(uint64_t*)0x7fff001fec38 = v4159;

    // 0x1807269c8: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4210;

    // 0x180726a11: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4297;

    // 0x180726a5b: cmp r11, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x180726a62: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4406;

    // 0x180726a94: and esi, edi
    *(bytes<0>*)<sym> = t457;

    // 0x180726a96: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t458;
    *(uint8_t*)0x7fff001fec66 = t459;
    *(uint8_t*)0x7fff001fec65 = t460;
    *(uint8_t*)0x7fff001fec64 = t461;
    *(uint8_t*)0x7fff001fec63 = t462;
    *(uint8_t*)0x7fff001fec62 = t463;
    *(uint8_t*)0x7fff001fec61 = t464;
    *(uint64_t*)0x7fff001fec60 = v4464;

    // 0x180726b35: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4648;

    // 0x180726b92: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa2745cf4b798e666;

    // 0x180726bc8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4817;

    // 0x180726bd9: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x79;
    *(uint8_t*)0x7fff001fec6e = 0x6c;
    *(uint8_t*)0x7fff001fec6d = 0xfa;
    *(uint8_t*)0x7fff001fec6c = 0xe1;
    *(uint8_t*)0x7fff001fec6b = 0x82;
    *(uint8_t*)0x7fff001fec6a = 0xd7;
    *(uint8_t*)0x7fff001fec69 = 0xb4;
    *(uint64_t*)0x7fff001fec68 = v4846;

    // 0x180726c8d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5055;

    // 0x180726ca8: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xda;
    *(uint8_t*)0x7fff001fede6 = 0xe6;
    *(uint8_t*)0x7fff001fede5 = 0x47;
    *(uint8_t*)0x7fff001fede4 = 0xa7;
    *(uint64_t*)0x7fff001fede0 = v5095;

    // 0x180726cb5: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x48;
    *(uint8_t*)0x7fff001fed8e = 0x6d;
    *(uint8_t*)0x7fff001fed8d = 0xdd;
    *(uint8_t*)0x7fff001fed8c = 0xe4;
    *(uint8_t*)0x7fff001fed8b = 0x51;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0x4b;
    *(uint64_t*)0x7fff001fed88 = v2808;

    // 0x180726ccf: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5147;

    // 0x180726d22: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xdf;
    *(uint8_t*)0x7fff001fedee = 0x9b;
    *(uint8_t*)0x7fff001feded = 0xdc;
    *(uint8_t*)0x7fff001fedec = 0xa5;
    *(uint64_t*)0x7fff001fede8 = v5242;

    // 0x180726d36: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5266;

    // 0x180726d6c: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x89;
    *(uint8_t*)0x7fff001fecb6 = 0x98;
    *(uint8_t*)0x7fff001fecb5 = 0x8d;
    *(uint8_t*)0x7fff001fecb4 = 0x1d;
    *(uint8_t*)0x7fff001fecb3 = 0xd6;
    *(uint8_t*)0x7fff001fecb2 = 0x9c;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5335;

    // 0x180726e08: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5518;

    // 0x180726e1d: cmp r11, rcx
    *(bytes<0>*)<sym> = t465;

    // 0x180726e20: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t466;
    *(uint8_t*)0x7fff001fee2f = t466;

    // 0x180726e53: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x22;
    *(uint8_t*)0x7fff001fed5e = 0xd5;
    *(uint8_t*)0x7fff001fed5d = 0x8f;
    *(uint8_t*)0x7fff001fed5c = 0xc6;
    *(uint8_t*)0x7fff001fed5b = 0xd9;
    *(uint8_t*)0x7fff001fed5a = 0xa5;
    *(uint8_t*)0x7fff001fed59 = 0xd7;
    *(uint64_t*)0x7fff001fed58 = v5598;

    // 0x180726e5e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint64_t*)0x7fff001fee20 = v5611;

    // 0x180726e66: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v5624;

    // 0x180726e71: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t474;
    *(uint8_t*)0x7fff001fed6e = t475;
    *(uint8_t*)0x7fff001fed6d = t476;
    *(uint8_t*)0x7fff001fed6c = t477;
    *(uint8_t*)0x7fff001fed6b = t478;
    *(uint8_t*)0x7fff001fed6a = t479;
    *(uint8_t*)0x7fff001fed69 = t480;
    *(uint64_t*)0x7fff001fed68 = v5637;

    // 0x180726e7f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t481;
    *(uint8_t*)0x7fff001fed66 = t482;
    *(uint8_t*)0x7fff001fed65 = t483;
    *(uint8_t*)0x7fff001fed64 = t484;
    *(uint8_t*)0x7fff001fed63 = t485;
    *(uint8_t*)0x7fff001fed62 = t486;
    *(uint8_t*)0x7fff001fed61 = t487;
    *(uint64_t*)0x7fff001fed60 = v5650;

    // 0x180726e8d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5663;

    // 0x180726e9b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t488;
    *(uint8_t*)0x7fff001fecfe = t489;
    *(uint8_t*)0x7fff001fecfd = t490;
    *(uint8_t*)0x7fff001fecfc = t491;
    *(uint8_t*)0x7fff001fecfb = t492;
    *(uint8_t*)0x7fff001fecfa = t493;
    *(uint8_t*)0x7fff001fecf9 = t494;
    *(uint64_t*)0x7fff001fecf8 = v5676;

    // 0x180726ea9: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v5689;

    // 0x180726eb7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t495;
    *(uint8_t*)0x7fff001fecee = t496;
    *(uint8_t*)0x7fff001feced = t497;
    *(uint8_t*)0x7fff001fecec = t498;
    *(uint8_t*)0x7fff001feceb = t499;
    *(uint8_t*)0x7fff001fecea = t500;
    *(uint8_t*)0x7fff001fece9 = t501;
    *(uint64_t*)0x7fff001fece8 = v5702;

    // 0x180726ec5: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5715;

    // 0x180726ed3: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5728;

    // 0x180726ee1: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5741;

    // 0x180726ef0: mov qword ptr [rcx + r10], r10
    *(uint64_t*)0x7fff001fed20 = v5754;

    // 0x180726efc: mov qword ptr [rsi + rcx], r10
    *(uint64_t*)0x7fff001fed20 = v5754;

    // 0x180726f17: cmp r12, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x180726f51: mov qword ptr [rcx + r9], rsi
    *(uint64_t*)0x7fff001fed20 = v5784;

    // 0x180726f69: cmp r15, rcx
    *(bytes<0>*)<sym> = t503;

    // 0x180726f7e: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t504;
    *(uint8_t*)0x7fff001fed0e = t505;
    *(uint8_t*)0x7fff001fed0d = t506;
    *(uint8_t*)0x7fff001fed0c = t507;
    *(uint8_t*)0x7fff001fed0b = t508;
    *(uint8_t*)0x7fff001fed0a = t509;
    *(uint8_t*)0x7fff001fed09 = t510;
    *(uint64_t*)0x7fff001fed08 = v5383;

    // 0x180726fae: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001fed27 = t504;
    *(uint8_t*)0x7fff001fed26 = t505;
    *(uint8_t*)0x7fff001fed25 = t506;
    *(uint8_t*)0x7fff001fed24 = t507;
    *(uint8_t*)0x7fff001fed23 = t508;
    *(uint8_t*)0x7fff001fed22 = t509;
    *(uint8_t*)0x7fff001fed21 = t510;
    *(uint64_t*)0x7fff001fed20 = v5383;

    // 0x180726fbc: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t511;
    *(uint8_t*)0x7fff001fedb6 = t512;
    *(uint8_t*)0x7fff001fedb5 = t513;
    *(uint8_t*)0x7fff001fedb4 = t514;
    *(uint8_t*)0x7fff001fedb3 = t515;
    *(uint8_t*)0x7fff001fedb2 = t516;
    *(uint8_t*)0x7fff001fedb1 = t517;
    *(uint64_t*)0x7fff001fedb0 = v5984;

    // 0x180726ffc: movzx eax, al
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x18072700c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6092;

    // 0x180727013: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t520;
    *(uint8_t*)0x7fff001fedfe = t521;
    *(uint8_t*)0x7fff001fedfd = t522;
    *(uint8_t*)0x7fff001fedfc = t523;
    *(uint8_t*)0x7fff001fedfb = t524;
    *(uint8_t*)0x7fff001fedfa = t525;
    *(uint8_t*)0x7fff001fedf9 = t526;
    *(uint64_t*)0x7fff001fedf8 = v6116;

    // 0x180727054: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6186;

    // 0x18072707f: movups xmmword ptr [rsi + r8], xmm0
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint8_t*)0x7fff001fed28 = 0xff;
    *(uint128_t*)0x7fff001fed20 = 0xffffffffffffffffc8561e66b12257da;

    // 0x18072709c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6278;

    // 0x1807270c2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t527;
    *(uint8_t*)0x7fff001fedd6 = t528;
    *(uint8_t*)0x7fff001fedd5 = t529;
    *(uint8_t*)0x7fff001fedd4 = t530;
    *(uint8_t*)0x7fff001fedd3 = t531;
    *(uint8_t*)0x7fff001fedd2 = t532;
    *(uint8_t*)0x7fff001fedd1 = t533;
    *(uint64_t*)0x7fff001fedd0 = v6329;

    // 0x1807270dc: mov edx, edi
    *(bytes<0>*)<sym> = t534;

    // 0x1807270de: or edx, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x1807270e1: lea r14d, [r9 + rdi*2]
    *(bytes<0>*)<sym> = t536;

    // 0x1807270e5: sub r14d, edx
    *(bytes<0>*)<sym> = t537;

    // 0x1807270e8: lea esi, [rdi + r9]
    *(bytes<0>*)<sym> = t538;

    // 0x1807270ee: sub esi, edx
    *(bytes<0>*)<sym> = t539;

    // 0x1807270f0: lea r11d, [rdi + 1]
    *(bytes<0>*)<sym> = t540;

    // 0x1807270f6: and esi, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x1807270f9: inc r14d
    *(bytes<0>*)<sym> = t542;

    // 0x1807270ff: sub r14d, esi
    *(bytes<0>*)<sym> = t543;

    // 0x18072711a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6437;

    // 0x180727122: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6455;

    // 0x18072712e: mov r8d, edi
    *(bytes<0>*)<sym> = t534;

    // 0x180727131: and r8d, esi
    *(bytes<0>*)<sym> = t544;

    // 0x180727134: and eax, esi
    *(bytes<0>*)<sym> = t545;

    // 0x180727136: and edx, esi
    *(bytes<0>*)<sym> = t546;

    // 0x180727138: and r11d, esi
    *(bytes<0>*)<sym> = t547;

    // 0x18072713b: and r10d, esi
    *(bytes<0>*)<sym> = t548;

    // 0x18072713e: and r14d, esi
    *(bytes<0>*)<sym> = t549;

    // 0x18072714c: mov ecx, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x18072714f: and ecx, esi
    *(bytes<0>*)<sym> = t551;

    // 0x180727151: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = t552;
    *(uint8_t*)0x7fff001fed76 = t553;
    *(uint8_t*)0x7fff001fed75 = t554;
    *(uint8_t*)0x7fff001fed74 = t555;
    *(uint32_t*)0x7fff001fed74 = v6542;

    // 0x180727157: mov ebx, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x18072715a: or ebx, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x180727160: cmp r8d, eax
    *(bytes<0>*)<sym> = t557;

    // 0x180727167: cmp edx, eax
    *(bytes<0>*)<sym> = t558;

    // 0x18072717e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xc8;
    *(uint8_t*)0x7fff001fed1e = 0x56;
    *(uint8_t*)0x7fff001fed1d = 0x1e;
    *(uint8_t*)0x7fff001fed1c = 0x66;
    *(uint8_t*)0x7fff001fed1b = 0xb1;
    *(uint8_t*)0x7fff001fed1a = 0x22;
    *(uint8_t*)0x7fff001fed19 = 0x57;
    *(uint64_t*)0x7fff001fed18 = v6597;

    // 0x18072718d: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = t559;

    // 0x180727193: lea edx, [r12 + r9]
    *(bytes<0>*)<sym> = t560;

    // 0x180727197: add edx, r13d
    *(bytes<0>*)<sym> = t561;

    // 0x18072719c: and ecx, esi
    *(bytes<0>*)<sym> = t562;

    // 0x18072719e: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = t563;
    *(uint8_t*)0x7fff001fed7a = t564;
    *(uint8_t*)0x7fff001fed79 = t565;
    *(uint8_t*)0x7fff001fed78 = t566;
    *(uint32_t*)0x7fff001fed78 = v6635;

    // 0x1807271a4: sub edx, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x1807271a6: sub edx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1807271aa: and eax, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1807271ac: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t570;
    *(uint8_t*)0x7fff001fedea = t571;
    *(uint8_t*)0x7fff001fede9 = t572;
    *(uint32_t*)0x7fff001fede8 = v6670;

    // 0x1807271b1: cmp r8d, r11d
    *(bytes<0>*)<sym> = t573;

    // 0x1807271b7: add ecx, r12d
    *(bytes<0>*)<sym> = t574;

    // 0x1807271ba: and ecx, 0x1f
    *(bytes<0>*)<sym> = t575;

    // 0x1807271c0: cmp r11d, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x1807271c7: lea eax, [rdx + r12]
    *(bytes<0>*)<sym> = t577;

    // 0x1807271cb: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t578;
    *(uint8_t*)0x7fff001fed16 = t579;
    *(uint8_t*)0x7fff001fed15 = t580;
    *(uint8_t*)0x7fff001fed14 = t581;
    *(uint8_t*)0x7fff001fed13 = t582;
    *(uint8_t*)0x7fff001fed12 = t583;
    *(uint8_t*)0x7fff001fed11 = t584;
    *(uint64_t*)0x7fff001fed10 = v6737;

    // 0x1807271d2: add eax, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x1807271d7: and r8d, esi
    *(bytes<0>*)<sym> = t586;

    // 0x1807271da: mov dword ptr [rbp - 0xb4], r8d
    *(uint8_t*)0x7fff001fed7f = t587;
    *(uint8_t*)0x7fff001fed7e = t588;
    *(uint8_t*)0x7fff001fed7d = t589;
    *(uint8_t*)0x7fff001fed7c = t590;
    *(uint32_t*)0x7fff001fed7c = v6761;

    // 0x1807271e1: and edx, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1807271e6: cmp r14d, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x1807271ed: mov dword ptr [rbp - 0x50], r8d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = t593;

    // 0x180727209: mov qword ptr [r10 + r15], r11
    *(uint64_t*)0x7fff001fed20 = v6812;

    // 0x18072720d: add edx, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x180727210: sub eax, edx
    *(bytes<0>*)<sym> = t595;

    // 0x180727212: and esi, eax
    *(bytes<0>*)<sym> = t596;

    // 0x180727223: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t597;
    *(uint8_t*)0x7fff001fee26 = t598;
    *(uint8_t*)0x7fff001fee25 = t599;
    *(uint8_t*)0x7fff001fee24 = t600;
    *(uint8_t*)0x7fff001fee23 = t601;
    *(uint8_t*)0x7fff001fee22 = t602;
    *(uint8_t*)0x7fff001fee21 = t603;
    *(uint64_t*)0x7fff001fee20 = v6867;

    // 0x18072722b: mov r10d, edi
    *(bytes<0>*)<sym> = t604;

    // 0x18072722e: or r10d, eax
    *(bytes<0>*)<sym> = t605;

    // 0x18072723a: cmp dword ptr [rbp - 0xbc], r8d
    *(bytes<0>*)<sym> = t606;

    // 0x180727244: add r9d, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x18072724a: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t608;

    // 0x180727255: and r15d, r13d
    *(bytes<0>*)<sym> = t609;

    // 0x180727258: or r15d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x180727264: cmp ecx, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x18072726d: test dword ptr [rbp - 0x120], 0x7ffffff
    *(bytes<0>*)<sym> = t612;

    // 0x18072727b: and r9d, r12d
    *(bytes<0>*)<sym> = t613;

    // 0x18072727e: or r9d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x180727283: cmp dword ptr [rbp - 0x48], r8d
    *(bytes<0>*)<sym> = t615;

    // 0x1807272b0: mov qword ptr [r8 + r13], rcx
    *(uint64_t*)0x7fff001fed20 = v7033;

    // 0x1807272b4: mov ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t559;

    // 0x1807272ba: add ebx, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x1807272bc: neg ebx
    *(bytes<0>*)<sym> = t617;

    // 0x1807272c1: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t618;

    // 0x1807272cb: and r8d, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x1807272ce: or r8d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x1807272d3: cmp esi, r11d
    *(bytes<0>*)<sym> = t621;

    // 0x180727302: test edx, edx
    *(bytes<0>*)<sym> = v6825;

    // 0x180727307: and ebx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t622;

    // 0x18072730a: or ebx, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x18072730c: add r8d, r10d
    *(bytes<0>*)<sym> = t624;

    // 0x18072730f: add r8d, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x180727312: add edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t626;

    // 0x180727315: add edi, r15d
    *(bytes<0>*)<sym> = t627;

    // 0x180727318: add edi, r9d
    *(bytes<0>*)<sym> = t628;

    // 0x18072731b: sub edi, r8d
    *(bytes<0>*)<sym> = t629;

    // 0x180727397: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xfedda826;

    // 0x1807273a0: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807273d6: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xfef0cca8;

    // 0x1807273ee: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xed;
    *(uint64_t*)0x7fff001fee20 = v7521;

    // 0x1807273f5: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x10f3358;

    // 0x18072740c: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072759c: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1807275a5: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1807275bd: mov qword ptr [r11 + r14], r15
    *(uint8_t*)0x7fff001fed27 = t630;
    *(uint8_t*)0x7fff001fed26 = t631;
    *(uint8_t*)0x7fff001fed25 = t632;
    *(uint8_t*)0x7fff001fed24 = t633;
    *(uint8_t*)0x7fff001fed23 = t634;
    *(uint8_t*)0x7fff001fed22 = t635;
    *(uint8_t*)0x7fff001fed21 = t636;
    *(uint64_t*)0x7fff001fed20 = v8065;

    // 0x1807275d7: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807275ee: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807275fc: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t637;
    *(uint8_t*)0x7fff001fee46 = t638;
    *(uint8_t*)0x7fff001fee45 = t639;
    *(uint8_t*)0x7fff001fee44 = t640;
    *(uint8_t*)0x7fff001fee43 = t641;
    *(uint8_t*)0x7fff001fee42 = t642;
    *(uint8_t*)0x7fff001fee41 = t643;
    *(uint64_t*)0x7fff001fee40 = v8167;

    // 0x180727604: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t644;
    *(uint8_t*)0x7fff001fee7e = t645;
    *(uint8_t*)0x7fff001fee7d = t646;
    *(uint8_t*)0x7fff001fee7c = t647;
    *(uint8_t*)0x7fff001fee7b = t648;
    *(uint8_t*)0x7fff001fee7a = t649;
    *(uint8_t*)0x7fff001fee79 = t650;
    *(uint64_t*)0x7fff001fee78 = v8180;

    // 0x180727609: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t651;
    *(uint8_t*)0x7fff001feebe = t652;
    *(uint8_t*)0x7fff001feebd = t653;
    *(uint8_t*)0x7fff001feebc = t654;
    *(uint8_t*)0x7fff001feebb = t655;
    *(uint8_t*)0x7fff001feeba = t656;
    *(uint8_t*)0x7fff001feeb9 = t657;
    *(uint64_t*)0x7fff001feeb8 = v7298;

    // 0x18072760e: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t658;
    *(uint8_t*)0x7fff001feec6 = t659;
    *(uint8_t*)0x7fff001feec5 = t660;
    *(uint8_t*)0x7fff001feec4 = t661;
    *(uint8_t*)0x7fff001feec3 = t662;
    *(uint8_t*)0x7fff001feec2 = t663;
    *(uint8_t*)0x7fff001feec1 = t664;
    *(uint64_t*)0x7fff001feec0 = v7743;

    // 0x180727616: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7763;

    // 0x18072761e: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t665;
    *(uint8_t*)0x7fff001fef0e = t666;
    *(uint8_t*)0x7fff001fef0d = t667;
    *(uint8_t*)0x7fff001fef0c = t668;
    *(uint8_t*)0x7fff001fef0b = t669;
    *(uint8_t*)0x7fff001fef0a = t670;
    *(uint8_t*)0x7fff001fef09 = t671;
    *(uint64_t*)0x7fff001fef08 = v8021;

    // 0x180727626: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t672;
    *(uint8_t*)0x7fff001fef36 = t673;
    *(uint8_t*)0x7fff001fef35 = t674;
    *(uint8_t*)0x7fff001fef34 = t675;
    *(uint8_t*)0x7fff001fef33 = t676;
    *(uint8_t*)0x7fff001fef32 = t677;
    *(uint8_t*)0x7fff001fef31 = t678;
    *(uint64_t*)0x7fff001fef30 = v7925;

    // 0x18072762e: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7945;

    // 0x1807276ad: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8399;

    // 0x1807276d1: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t679;
    *(uint8_t*)0x7fff001fefbe = t680;
    *(uint8_t*)0x7fff001fefbd = t681;
    *(uint8_t*)0x7fff001fefbc = t682;
    *(uint8_t*)0x7fff001fefbb = t683;
    *(uint8_t*)0x7fff001fefba = t684;
    *(uint8_t*)0x7fff001fefb9 = t685;
    *(uint64_t*)0x7fff001fefb8 = v8430;

    // 0x180727717: movzx eax, al
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x180727721: or eax, edi
    *(bytes<0>*)<sym> = t688;

    // 0x180727745: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8553;

    // 0x18072774d: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8545;

    // 0x180727771: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8595;

    // 0x18072786f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t689;
    *(uint8_t*)0x7fff001fefde = t690;
    *(uint8_t*)0x7fff001fefdd = t691;
    *(uint8_t*)0x7fff001fefdc = t692;
    *(uint8_t*)0x7fff001fefdb = t693;
    *(uint8_t*)0x7fff001fefda = t694;
    *(uint8_t*)0x7fff001fefd9 = t695;
    *(uint64_t*)0x7fff001fefd8 = v8847;

    // 0x180727884: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0x36;
    *(uint64_t*)0x7fff001fefe0 = v8868;

    // 0x18039c09a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc0;
    *(uint64_t*)0x7fff001fee38 = 0x18039c09f;

    // 0x18039c0a7: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc0;
    *(uint64_t*)0x7fff001feff8 = 0x18039c0a9;

    // 0x1562: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
