# Devirtualized pseudocode — chain bdll_1803ec595

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ec595` |
| seed | `0xc7badcb708a4373` |
| insns_emulated | `1160` |
| expected_insns | `951` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1030 |
| raw mem_writes | 1500 |
| stmts after lifting | 2530 |
| constant-only writes before fold | 1467 |
| constant-only writes after fold  | 1467 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 844 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xfcf5b5687199eb9c
   r13 = 0x18f2e14
   rsp = 0x7fff001fef80
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2985 ^ v2983)
    t2 = (v2987 * v2983)
    t3 = (v2998 >> 0x3c)
    t4 = (v3007 >> 0x20)
    t5 = (v3009 >> (zext<64>(extract<7:0>(v3000)) & 0x3f))
    t6 = (v3025 ^ v3023)
    t7 = (v3027 * v3023)
    t8 = (v3038 >> 0x3c)
    t9 = (v3047 >> 0x20)
   t10 = (v3049 >> (zext<64>(extract<7:0>(v3040)) & 0x3f))
   t11 = (v3016 ^ v2994)
   t12 = (v3063 * v2983)
   t13 = (v3056 ^ v3034)
   t14 = (v3074 * v3023)
   t15 = (v3081 ^ v3070)
   t16 = (v3092 ^ v3085)
   t17 = (v3114 ^ v3101)
   t18 = (v3116 * v3101)
   t19 = (v3127 >> 0x3c)
   t20 = (v3136 >> 0x20)
   t21 = (v3138 >> (zext<64>(extract<7:0>(v3129)) & 0x3f))
   t22 = (v3145 ^ v3123)
   t23 = (v3152 * v3101)
   t24 = (v3159 ^ v3070)
   t25 = (v3181 ^ v3174)
   t26 = (v3183 | v3094)
   t27 = concat(0x0, ((v3217 == 1) ? 0x1 : 0x0))
   t28 = (v3223 ^ v3221)
   t29 = (v3225 * v3221)
   t30 = (v3236 >> 0x3c)
   t31 = (v3245 >> 0x20)
   t32 = (v3247 >> (zext<64>(extract<7:0>(v3238)) & 0x3f))
   t33 = (v3254 ^ v3232)
   t34 = (v3261 * v3221)
   t35 = (v3268 ^ v3070)
   t36 = concat(0x0, ((v3287 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3293)
   t38 = (v4014 ^ v4012)
   t39 = (v4016 * v4012)
   t40 = (v4027 >> 0x3c)
   t41 = (v4036 >> 0x20)
   t42 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t43 = (v4045 ^ v4023)
   t44 = (v4052 * v4012)
   t45 = (v4065 ^ v4063)
   t46 = (v4067 * v4063)
   t47 = (v4078 >> 0x3c)
   t48 = (v4087 >> 0x20)
   t49 = (v4089 >> (zext<64>(extract<7:0>(v4080)) & 0x3f))
   t50 = (v4096 ^ v4074)
   t51 = (v4103 * v4063)
   t52 = (v4059 ^ v4110)
   t53 = concat(0x284f08045eec06, ((v4140 == 1) ? 0x1 : 0x0))
   t54 = (v4150 ^ v4148)
   t55 = (v4163 * v4148)
   t56 = (v4174 >> 0x3c)
   t57 = (v4183 >> 0x20)
   t58 = (v4185 >> (zext<64>(extract<7:0>(v4176)) & 0x3f))
   t59 = (v4192 ^ v4170)
   t60 = (v4199 * v4148)
   t61 = (v4206 ^ v4110)
   t62 = concat(0x0, ((v4225 == 1) ? 0x1 : 0x0))
   t63 = (v4010 ^ v4233)
   t64 = (v4235 * v4233)
   t65 = (v4246 >> 0x3c)
   t66 = (v4255 >> 0x20)
   t67 = (v4257 >> (zext<64>(extract<7:0>(v4248)) & 0x3f))
   t68 = (v4264 ^ v4242)
   t69 = (v4271 * v4233)
   t70 = (v4278 ^ v4110)
   t71 = concat(extract<63:8>(v4248), ((v4297 == 1) ? 0x1 : 0x0))
   t72 = concat(0x0, (((v4225 == 1) ? 0x1 : 0x0) & ((v4140 == 1) ? 0x1 : 0x0)))
   t73 = concat(0x0, ((((v4225 == 1) ? 0x1 : 0x0) & ((v4140 == 1) ? 0x1 : 0x0)) & ((v4297 == 1) ? 0x1 : 0x0)))
   t74 = zext<?>(v4376)
   t75 = (v2946 - v5310)
   t76 = (v5320 - v5301)
   t77 = (v5322 + v5332)
   t78 = (v5346 - v5310)
   t79 = (v5367 - v5330)
   t80 = (v5360 + v5369)
   t81 = (v5415 + v5407)
   t82 = (v5427 * v5425)
   t83 = (v5448 + v5356)
   t84 = (v5450 + v5330)
   t85 = (v5312 - v5620)
   t86 = (v5635 + v5627)
   t87 = (v5651 + v5348)
   t88 = (v5658 - v5620)
   t89 = (v5682 + v5674)
   t90 = (v5620 + v5458)
   t91 = (v5780 ^ v5778)
   t92 = (v5782 * v5778)
   t93 = (v5793 >> 0x3c)
   t94 = (v5802 >> 0x20)
   t95 = (v5804 >> (zext<64>(extract<7:0>(v5795)) & 0x3f))
   t96 = (v5811 ^ v5789)
   t97 = (v5831 * v5778)
   t98 = (v5838 ^ v3070)
   t99 = (v5920 + v5842)
  t100 = (v5922 * v5425)
  t101 = (v5956 - v5930)
  t102 = (v5966 + v5930)
  t103 = (v5978 - v5970)
  t104 = (v5988 + v5980)
  t105 = concat(extract<63:8>(v5980), 0x0)
  t106 = (v6113 - v6038)
  t107 = (v6127 - v6038)
  t108 = (v6147 ^ v6145)
  t109 = (v6149 * v6145)
  t110 = (v6160 >> 0x3c)
  t111 = (v6169 >> 0x20)
  t112 = (v6171 >> (zext<64>(extract<7:0>(v6162)) & 0x3f))
  t113 = (v6185 + v6137)
  t114 = (v6178 ^ v6156)
  t115 = (v6195 * v6145)
  t116 = (v6202 ^ v4110)
  t117 = (v6206 - v6038)
  t118 = (v6251 - v6219)
  t119 = (v6275 + v6267)
  t120 = (v6219 + v4503)
  t121 = (v6301 + v6293)
  t122 = (v6364 + v4593)
  t123 = (v6379 - v6371)
  t124 = (v6389 + v6381)
  t125 = (v6443 - v6371)
  t126 = (v6466 + v6458)
  t127 = (v6512 + v6504)
  t128 = (v6547 - v6554)
  t129 = (v6564 + v6556)
  t130 = (v6578 * v6554)
  t131 = (v6580 - v6574)
  t132 = (v6596 + v6554)
  t133 = -(v6596)
  t134 = (v6614 - v6554)
  t135 = (v6633 + v6616)
  t136 = (v6663 + v6655)
  t137 = concat(0xccb19b87be3779, ((v4297 == 1) ? 0x1 : 0x0))
  t138 = concat(0xccb19b87be3779, (((v4297 == 1) ? 0x1 : 0x0) & ((v4140 == 1) ? 0x1 : 0x0)))
  t139 = concat(0xccb19b87be3779, ((((v4297 == 1) ? 0x1 : 0x0) & ((v4140 == 1) ? 0x1 : 0x0)) & ((v4225 == 1) ? 0x1 : 0x0)))
  t140 = zext<?>(v6791)
  t141 = -(v6872)
  t142 = (v6874 - v5330)
  t143 = (v6882 + v6890)
  t144 = (v6900 + v5177)
  t145 = (v6924 + v6916)
  t146 = (v6872 - v7002)
  t147 = (v7018 + v7010)
  t148 = (v7043 + v7037)
  t149 = (v7085 * v7119)
  t150 = (v7065 - v7121)
  t151 = (v7075 - (v7133 + zext<?>(v7127)))
  t152 = (v7154 + v7125)
  t153 = ((v7164 + v7135) + zext<?>(v7158))
  t154 = (v7121 + v7061)
  t155 = (v7133 + zext<?>(v7192))
  t156 = (v7135 + zext<?>(v7208))
  t157 = (v7214 - zext<?>(v7224))
  t158 = (v7198 + zext<?>(v7250))
  t159 = (v7306 + v5842)
  t160 = (v7314 * v7119)
  t161 = (v7330 - v7338)
  t162 = (v7352 + v7344)
  t163 = (v7061 + v7338)
  t164 = (v7296 - v7338)
  t165 = (v7398 + v7378)
  t166 = (v7370 + v6095)
  t167 = (v7460 + v7452)
  t168 = (v7517 * v7342)
  t169 = (v7523 * v7342)
  t170 = (v7529 + v7525)
  t171 = (v7525 - v7539)
  t172 = (v7551 + v7543)
  t173 = (v7573 + v7565)
  t174 = (v7595 + v7587)
  t175 = (v7617 + v7609)
  t176 = (v7639 + v7631)
  t177 = (v7519 + v7288)
  t178 = (v7653 + v7539)
  t179 = (v7709 + v7701)
  t180 = (v7711 + v6317)
  t181 = (v7929 * v7927)
  t182 = (v7935 >> 0x20)
  t183 = (v7944 >> 0x3c)
  t184 = (v7937 >> (zext<64>(extract<7:0>(v7946)) & 0x3f))
  t185 = (v7953 ^ v7931)
  t186 = (v7960 * v7927)
  t187 = (v7967 ^ v7769)
  t188 = (v7995 * v7971)
  t189 = (v8001 ^ v7769)
  t190 = (v8003 ^ v7997)
  t191 = (v8017 * v7971)
  t192 = (v8023 ^ v8019)
  t193 = (v7971 * v7925)
  t194 = (v8062 - v8058)
  t195 = (v8204 * v8202)
  t196 = (v8210 >> 0x20)
  t197 = (v8219 >> 0x3c)
  t198 = zext<?>(v8230)
  t199 = (v8228 >> (zext<64>(extract<7:0>(v8221)) & 0x3f))
  t200 = (v8233 ^ v8206)
  t201 = (v8240 * v8202)
  t202 = (v8247 ^ v8200)
  t203 = zext<?>(v8273)
  t204 = (v8212 >> (zext<64>(extract<7:0>(v8221)) & 0x3f))
  t205 = (v8206 ^ v8276)
  t206 = (v8283 * v8202)
  t207 = (v8290 ^ v8200)
  t208 = (v8301 * v8251)
  t209 = -(v8303)
  t210 = (v8319 * v8251)
  t211 = -(v8321)
  t212 = (v8337 * v8251)
  t213 = -(v8339)
  t214 = (v8355 * v8251)
  t215 = -(v8357)
  t216 = (v8373 * v8294)
  t217 = (v8379 ^ v8200)
  t218 = (v8381 ^ v8375)
  t219 = (v8395 * v8251)
  t220 = (v8401 - v8397)
  t221 = (v8465 * v8463)
  t222 = (v8471 >> 0x20)
  t223 = (v8480 >> 0x3c)
  t224 = (v8473 >> (zext<64>(extract<7:0>(v8482)) & 0x3f))
  t225 = (v8489 ^ v8467)
  t226 = (v8496 * v8463)
  t227 = (v8503 ^ v8388)
  t228 = (v8514 * v8507)
  t229 = (v8520 ^ v8516)
  t230 = (v8529 * v8507)
  t231 = (v8535 ^ v8531)
  t232 = (v8544 * v8507)
  t233 = (v8550 ^ v8546)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2050)
  t242 = extract<55:48>(v2050)
  t243 = extract<47:40>(v2050)
  t244 = extract<39:32>(v2050)
  t245 = extract<31:24>(v2050)
  t246 = extract<23:16>(v2050)
  t247 = extract<15:8>(v2050)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2048)
  t256 = extract<55:48>(v2048)
  t257 = extract<47:40>(v2048)
  t258 = extract<39:32>(v2048)
  t259 = extract<31:24>(v2048)
  t260 = extract<23:16>(v2048)
  t261 = extract<15:8>(v2048)
  t262 = extract<63:56>(v2049)
  t263 = extract<55:48>(v2049)
  t264 = extract<47:40>(v2049)
  t265 = extract<39:32>(v2049)
  t266 = extract<31:24>(v2049)
  t267 = extract<23:16>(v2049)
  t268 = extract<15:8>(v2049)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2054)
  t277 = extract<55:48>(v2054)
  t278 = extract<47:40>(v2054)
  t279 = extract<39:32>(v2054)
  t280 = extract<31:24>(v2054)
  t281 = extract<23:16>(v2054)
  t282 = extract<15:8>(v2054)
  t283 = extract<63:56>(v2051)
  t284 = extract<55:48>(v2051)
  t285 = extract<47:40>(v2051)
  t286 = extract<39:32>(v2051)
  t287 = extract<31:24>(v2051)
  t288 = extract<23:16>(v2051)
  t289 = extract<15:8>(v2051)
  t290 = extract<63:56>(v2247)
  t291 = extract<55:48>(v2247)
  t292 = extract<47:40>(v2247)
  t293 = extract<39:32>(v2247)
  t294 = extract<31:24>(v2247)
  t295 = extract<23:16>(v2247)
  t296 = extract<15:8>(v2247)
  t297 = extract<63:56>(v2058)
  t298 = extract<55:48>(v2058)
  t299 = extract<47:40>(v2058)
  t300 = extract<39:32>(v2058)
  t301 = extract<31:24>(v2058)
  t302 = extract<23:16>(v2058)
  t303 = extract<15:8>(v2058)
  t304 = extract<63:56>(v2053)
  t305 = extract<55:48>(v2053)
  t306 = extract<47:40>(v2053)
  t307 = extract<39:32>(v2053)
  t308 = extract<31:24>(v2053)
  t309 = extract<23:16>(v2053)
  t310 = extract<15:8>(v2053)
  t311 = extract<63:56>(v2057)
  t312 = extract<55:48>(v2057)
  t313 = extract<47:40>(v2057)
  t314 = extract<39:32>(v2057)
  t315 = extract<31:24>(v2057)
  t316 = extract<23:16>(v2057)
  t317 = extract<15:8>(v2057)
  t318 = extract<63:56>(v2828)
  t319 = extract<55:48>(v2828)
  t320 = extract<47:40>(v2828)
  t321 = extract<39:32>(v2828)
  t322 = extract<31:24>(v2828)
  t323 = extract<23:16>(v2828)
  t324 = extract<15:8>(v2828)
  t325 = extract<63:56>(v3070)
  t326 = extract<55:48>(v3070)
  t327 = extract<47:40>(v3070)
  t328 = extract<39:32>(v3070)
  t329 = extract<31:24>(v3070)
  t330 = extract<23:16>(v3070)
  t331 = extract<15:8>(v3070)
  t332 = (v3272 - v3279)
  t333 = (extract<31:0>(v3291) & extract<31:0>(v3219))
  t334 = extract<63:56>(v3294)
  t335 = extract<55:48>(v3294)
  t336 = extract<47:40>(v3294)
  t337 = extract<39:32>(v3294)
  t338 = extract<31:24>(v3293)
  t339 = extract<23:16>(v3293)
  t340 = extract<15:8>(v3293)
  t341 = (v4125 - v4132)
  t342 = ((v4140 == 1) ? 0x1 : 0x0)
  t343 = extract<63:56>(v4010)
  t344 = extract<55:48>(v4010)
  t345 = extract<47:40>(v4010)
  t346 = extract<39:32>(v4010)
  t347 = extract<31:24>(v4010)
  t348 = extract<23:16>(v4010)
  t349 = extract<15:8>(v4010)
  t350 = (v4210 - v4217)
  t351 = ((v4225 == 1) ? 0x1 : 0x0)
  t352 = (v4282 - v4289)
  t353 = ((v4297 == 1) ? 0x1 : 0x0)
  t354 = ((((v4225 == 1) ? 0x1 : 0x0) & ((v4140 == 1) ? 0x1 : 0x0)) & ((v4297 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v4375)
  t356 = extract<63:56>(v4486)
  t357 = extract<55:48>(v4486)
  t358 = extract<47:40>(v4486)
  t359 = extract<39:32>(v4486)
  t360 = extract<31:24>(v4486)
  t361 = extract<23:16>(v4486)
  t362 = extract<15:8>(v4486)
  t363 = extract<63:56>(v4531)
  t364 = extract<55:48>(v4531)
  t365 = extract<47:40>(v4531)
  t366 = extract<39:32>(v4531)
  t367 = extract<31:24>(v4531)
  t368 = extract<23:16>(v4531)
  t369 = extract<15:8>(v4531)
  t370 = extract<63:56>(v4544)
  t371 = extract<55:48>(v4544)
  t372 = extract<47:40>(v4544)
  t373 = extract<39:32>(v4544)
  t374 = extract<31:24>(v4544)
  t375 = extract<23:16>(v4544)
  t376 = extract<15:8>(v4544)
  t377 = extract<63:56>(v4593)
  t378 = extract<55:48>(v4593)
  t379 = extract<47:40>(v4593)
  t380 = extract<39:32>(v4593)
  t381 = extract<31:24>(v4593)
  t382 = extract<23:16>(v4593)
  t383 = extract<15:8>(v4593)
  t384 = extract<63:56>(v4557)
  t385 = extract<55:48>(v4557)
  t386 = extract<47:40>(v4557)
  t387 = extract<39:32>(v4557)
  t388 = extract<31:24>(v4557)
  t389 = extract<23:16>(v4557)
  t390 = extract<15:8>(v4557)
  t391 = extract<63:56>(v4559)
  t392 = extract<55:48>(v4559)
  t393 = extract<47:40>(v4559)
  t394 = extract<39:32>(v4559)
  t395 = extract<31:24>(v4559)
  t396 = extract<23:16>(v4559)
  t397 = extract<15:8>(v4559)
  t398 = extract<63:56>(v4565)
  t399 = extract<55:48>(v4565)
  t400 = extract<47:40>(v4565)
  t401 = extract<39:32>(v4565)
  t402 = extract<31:24>(v4565)
  t403 = extract<23:16>(v4565)
  t404 = extract<15:8>(v4565)
  t405 = extract<63:56>(v4859)
  t406 = extract<55:48>(v4859)
  t407 = extract<47:40>(v4859)
  t408 = extract<39:32>(v4859)
  t409 = extract<31:24>(v4859)
  t410 = extract<23:16>(v4859)
  t411 = extract<15:8>(v4859)
  t412 = extract<63:56>(v4516)
  t413 = extract<55:48>(v4516)
  t414 = extract<47:40>(v4516)
  t415 = extract<39:32>(v4516)
  t416 = extract<31:24>(v4516)
  t417 = extract<23:16>(v4516)
  t418 = extract<15:8>(v4516)
  t419 = extract<63:56>(v4561)
  t420 = extract<55:48>(v4561)
  t421 = extract<47:40>(v4561)
  t422 = extract<39:32>(v4561)
  t423 = extract<31:24>(v4561)
  t424 = extract<23:16>(v4561)
  t425 = extract<15:8>(v4561)
  t426 = extract<63:56>(v5369)
  t427 = extract<55:48>(v5369)
  t428 = extract<47:40>(v5369)
  t429 = extract<39:32>(v5369)
  t430 = extract<31:24>(v5369)
  t431 = extract<23:16>(v5369)
  t432 = extract<15:8>(v5369)
  t433 = extract<63:56>(v5429)
  t434 = extract<55:48>(v5429)
  t435 = extract<47:40>(v5429)
  t436 = extract<39:32>(v5429)
  t437 = extract<31:24>(v5429)
  t438 = extract<23:16>(v5429)
  t439 = extract<15:8>(v5429)
  t440 = extract<63:56>(v5460)
  t441 = extract<55:48>(v5460)
  t442 = extract<47:40>(v5460)
  t443 = extract<39:32>(v5460)
  t444 = extract<31:24>(v5460)
  t445 = extract<23:16>(v5460)
  t446 = extract<15:8>(v5460)
  t447 = extract<63:56>(v5842)
  t448 = extract<55:48>(v5842)
  t449 = extract<47:40>(v5842)
  t450 = extract<39:32>(v5842)
  t451 = extract<31:24>(v5842)
  t452 = extract<23:16>(v5842)
  t453 = extract<15:8>(v5842)
  t454 = extract<63:56>(v6317)
  t455 = extract<55:48>(v6317)
  t456 = extract<47:40>(v6317)
  t457 = extract<39:32>(v6317)
  t458 = extract<31:24>(v6317)
  t459 = extract<23:16>(v6317)
  t460 = extract<15:8>(v6317)
  t461 = extract<63:56>(v6349)
  t462 = extract<55:48>(v6349)
  t463 = extract<47:40>(v6349)
  t464 = extract<39:32>(v6349)
  t465 = extract<31:24>(v6349)
  t466 = extract<23:16>(v6349)
  t467 = extract<15:8>(v6349)
  t468 = extract<63:56>(v6526)
  t469 = extract<55:48>(v6526)
  t470 = extract<47:40>(v6526)
  t471 = extract<39:32>(v6526)
  t472 = extract<31:24>(v6526)
  t473 = extract<23:16>(v6526)
  t474 = extract<15:8>(v6526)
  t475 = extract<63:56>(v6713)
  t476 = extract<55:48>(v6713)
  t477 = extract<47:40>(v6713)
  t478 = extract<39:32>(v6713)
  t479 = extract<31:24>(v6713)
  t480 = extract<23:16>(v6713)
  t481 = extract<15:8>(v6713)
  t482 = ((((v4297 == 1) ? 0x1 : 0x0) & ((v4140 == 1) ? 0x1 : 0x0)) & ((v4225 == 1) ? 0x1 : 0x0))
  t483 = zext<?>(v6790)
  t484 = extract<63:56>(v6974)
  t485 = extract<55:48>(v6974)
  t486 = extract<47:40>(v6974)
  t487 = extract<39:32>(v6974)
  t488 = extract<31:24>(v6974)
  t489 = extract<23:16>(v6974)
  t490 = extract<15:8>(v6974)
  t491 = extract<63:56>(v7051)
  t492 = extract<55:48>(v7051)
  t493 = extract<47:40>(v7051)
  t494 = extract<39:32>(v7051)
  t495 = extract<31:24>(v7051)
  t496 = extract<23:16>(v7051)
  t497 = extract<15:8>(v7051)
  t498 = extract<63:56>(v7256)
  t499 = extract<55:48>(v7256)
  t500 = extract<47:40>(v7256)
  t501 = extract<39:32>(v7256)
  t502 = extract<31:24>(v7256)
  t503 = extract<23:16>(v7256)
  t504 = extract<15:8>(v7256)
  t505 = extract<63:56>(v7248)
  t506 = extract<55:48>(v7248)
  t507 = extract<47:40>(v7248)
  t508 = extract<39:32>(v7248)
  t509 = extract<31:24>(v7248)
  t510 = extract<23:16>(v7248)
  t511 = extract<15:8>(v7248)
  t512 = extract<63:56>(v7476)
  t513 = extract<55:48>(v7476)
  t514 = extract<47:40>(v7476)
  t515 = extract<39:32>(v7476)
  t516 = extract<31:24>(v7476)
  t517 = extract<23:16>(v7476)
  t518 = extract<15:8>(v7476)
  t519 = extract<63:56>(v7775)
  t520 = extract<55:48>(v7775)
  t521 = extract<47:40>(v7775)
  t522 = extract<39:32>(v7775)
  t523 = extract<31:24>(v7775)
  t524 = extract<23:16>(v7775)
  t525 = extract<15:8>(v7775)
  t526 = extract<63:56>(v7779)
  t527 = extract<55:48>(v7779)
  t528 = extract<47:40>(v7779)
  t529 = extract<39:32>(v7779)
  t530 = extract<31:24>(v7779)
  t531 = extract<23:16>(v7779)
  t532 = extract<15:8>(v7779)
  t533 = extract<63:56>(v7799)
  t534 = extract<55:48>(v7799)
  t535 = extract<47:40>(v7799)
  t536 = extract<39:32>(v7799)
  t537 = extract<31:24>(v7799)
  t538 = extract<23:16>(v7799)
  t539 = extract<15:8>(v7799)
  t540 = extract<63:56>(v7795)
  t541 = extract<55:48>(v7795)
  t542 = extract<47:40>(v7795)
  t543 = extract<39:32>(v7795)
  t544 = extract<31:24>(v7795)
  t545 = extract<23:16>(v7795)
  t546 = extract<15:8>(v7795)
  t547 = extract<63:56>(v7753)
  t548 = extract<55:48>(v7753)
  t549 = extract<47:40>(v7753)
  t550 = extract<39:32>(v7753)
  t551 = extract<31:24>(v7753)
  t552 = extract<23:16>(v7753)
  t553 = extract<15:8>(v7753)
  t554 = extract<63:56>(v7787)
  t555 = extract<55:48>(v7787)
  t556 = extract<47:40>(v7787)
  t557 = extract<39:32>(v7787)
  t558 = extract<31:24>(v7787)
  t559 = extract<23:16>(v7787)
  t560 = extract<15:8>(v7787)
  t561 = extract<63:56>(v8102)
  t562 = extract<55:48>(v8102)
  t563 = extract<47:40>(v8102)
  t564 = extract<39:32>(v8102)
  t565 = extract<31:24>(v8102)
  t566 = extract<23:16>(v8102)
  t567 = extract<15:8>(v8102)
  t568 = extract<63:56>(v8099)
  t569 = extract<55:48>(v8099)
  t570 = extract<47:40>(v8099)
  t571 = extract<39:32>(v8099)
  t572 = extract<31:24>(v8099)
  t573 = extract<23:16>(v8099)
  t574 = extract<15:8>(v8099)
  t575 = extract<63:56>(v8096)
  t576 = extract<55:48>(v8096)
  t577 = extract<47:40>(v8096)
  t578 = extract<39:32>(v8096)
  t579 = extract<31:24>(v8096)
  t580 = extract<23:16>(v8096)
  t581 = extract<15:8>(v8096)
  t582 = extract<63:56>(v8090)
  t583 = extract<55:48>(v8090)
  t584 = extract<47:40>(v8090)
  t585 = extract<39:32>(v8090)
  t586 = extract<31:24>(v8090)
  t587 = extract<23:16>(v8090)
  t588 = extract<15:8>(v8090)
  t589 = extract<63:56>(v8087)
  t590 = extract<55:48>(v8087)
  t591 = extract<47:40>(v8087)
  t592 = extract<39:32>(v8087)
  t593 = extract<31:24>(v8087)
  t594 = extract<23:16>(v8087)
  t595 = extract<15:8>(v8087)
  t596 = extract<63:56>(v8084)
  t597 = extract<55:48>(v8084)
  t598 = extract<47:40>(v8084)
  t599 = extract<39:32>(v8084)
  t600 = extract<31:24>(v8084)
  t601 = extract<23:16>(v8084)
  t602 = extract<15:8>(v8084)
  t603 = extract<31:0>(v8221)
  t604 = extract<63:56>(v8200)
  t605 = extract<55:48>(v8200)
  t606 = extract<47:40>(v8200)
  t607 = extract<39:32>(v8200)
  t608 = extract<31:24>(v8200)
  t609 = extract<23:16>(v8200)
  t610 = extract<15:8>(v8200)
  t611 = (v8537 & v8522)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b5c52e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ffd042: mov rbp, rsp
    rbp = v2791;

    // 0x180ffd04c: mov r13, r12
    r13 = v2673;

    // 0x180ffd04f: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180ffd05b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180ffd063: mov r12, qword ptr [r12 + 0x1a8]
    r12 = v2752;

    // 0x180ffd101: mov rsi, rdx
    rsi = v2828;

    // 0x180ffd104: xor rsi, rax
    rsi = t1;

    // 0x180ffd107: imul rsi, rax
    rsi = t2;

    // 0x180ffd10b: mov rcx, rsi
    rcx = v2994;

    // 0x180ffd10e: shr rcx, 0x3c
    rcx = t3;

    // 0x180ffd112: mov rbx, rsi
    rbx = v2994;

    // 0x180ffd115: shr rbx, 0x20
    rbx = t4;

    // 0x180ffd119: shr rbx, cl
    rbx = t5;

    // 0x180ffd126: mov r9, rdx
    r9 = v2828;

    // 0x180ffd129: xor r9, r8
    r9 = t6;

    // 0x180ffd12c: imul r9, r8
    r9 = t7;

    // 0x180ffd130: mov rcx, r9
    rcx = v3034;

    // 0x180ffd133: shr rcx, 0x3c
    rcx = t8;

    // 0x180ffd137: mov r11, r9
    r11 = v3034;

    // 0x180ffd13a: shr r11, 0x20
    r11 = t9;

    // 0x180ffd13e: shr r11, cl
    r11 = t10;

    // 0x180ffd141: xor rbx, rsi
    rbx = t11;

    // 0x180ffd144: imul rbx, rax
    rbx = t12;

    // 0x180ffd148: xor r11, r9
    r11 = t13;

    // 0x180ffd14b: imul r11, r8
    r11 = t14;

    // 0x180ffd14f: xor r11, rbx
    r11 = t15;

    // 0x180ffd15c: xor rax, r11
    rax = t16;

    // 0x180ffd16d: mov r8, rdx
    r8 = v2828;

    // 0x180ffd170: xor r8, rsi
    r8 = t17;

    // 0x180ffd173: imul r8, rsi
    r8 = t18;

    // 0x180ffd177: mov rcx, r8
    rcx = v3123;

    // 0x180ffd17a: shr rcx, 0x3c
    rcx = t19;

    // 0x180ffd17e: mov r9, r8
    r9 = v3123;

    // 0x180ffd181: shr r9, 0x20
    r9 = t20;

    // 0x180ffd185: shr r9, cl
    r9 = t21;

    // 0x180ffd188: xor r9, r8
    r9 = t22;

    // 0x180ffd18b: imul r9, rsi
    r9 = t23;

    // 0x180ffd193: xor r9, rbx
    r9 = t24;

    // 0x180ffd1a0: xor rcx, r9
    rcx = t25;

    // 0x180ffd1ad: or rcx, rax
    rcx = t26;

    // 0x180ffd1b0: sete sil
    rsi = t27;

    // 0x180ffd1be: mov r8, rdx
    r8 = v2828;

    // 0x180ffd1c1: xor r8, rax
    r8 = t28;

    // 0x180ffd1c4: imul r8, rax
    r8 = t29;

    // 0x180ffd1c8: mov rcx, r8
    rcx = v3232;

    // 0x180ffd1cb: shr rcx, 0x3c
    rcx = t30;

    // 0x180ffd1cf: mov r9, r8
    r9 = v3232;

    // 0x180ffd1d2: shr r9, 0x20
    r9 = t31;

    // 0x180ffd1d6: shr r9, cl
    r9 = t32;

    // 0x180ffd1d9: xor r9, r8
    r9 = t33;

    // 0x180ffd1dc: imul r9, rax
    r9 = t34;

    // 0x180ffd1e0: xor r9, rbx
    r9 = t35;

    // 0x180ffd1f5: sete al
    rax = t36;

    // 0x180ffd1f8: and eax, esi
    rax = t37;

    // 0x180ffd201: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2411;

    // 0x180ffd219: mov rsi, rcx
    rsi = v3312;

    // 0x180ffd21c: mov rdx, rcx
    rdx = v3312;

    // 0x180ffd21f: xor rsi, rax
    rsi = v3325;

    // 0x180ffd226: mov rcx, rsi
    rcx = v3338;

    // 0x180ffd22d: mov r8, rsi
    r8 = v3338;

    // 0x180ffd244: mov r9, rdx
    r9 = v3329;

    // 0x180ffd247: xor r9, rsi
    r9 = v3374;

    // 0x180ffd24e: mov rcx, r9
    rcx = v3385;

    // 0x180ffd255: mov r11, r9
    r11 = v3385;

    // 0x180ffd26a: mov r15, r11
    r15 = v3425;

    // 0x180ffd277: mov rax, rdx
    rax = v3329;

    // 0x180ffd27a: xor rax, r9
    rax = v3431;

    // 0x180ffd281: mov rcx, rax
    rcx = v3442;

    // 0x180ffd288: mov rsi, rax
    rsi = v3442;

    // 0x180ffd29f: mov r11, rdx
    r11 = v3329;

    // 0x180ffd2a2: xor r11, rax
    r11 = v3478;

    // 0x180ffd2a9: mov rcx, r11
    rcx = v3489;

    // 0x180ffd2b0: mov rbx, r11
    rbx = v3489;

    // 0x180ffd337: mov r9, rdx
    r9 = v3329;

    // 0x180ffd33a: xor r9, rax
    r9 = v3684;

    // 0x180ffd341: mov rcx, r9
    rcx = v3695;

    // 0x180ffd348: mov r8, r9
    r8 = v3695;

    // 0x180ffd34f: shr r8, cl
    r8 = v3710;

    // 0x180ffd35f: mov r11, rdx
    r11 = v3329;

    // 0x180ffd362: xor r11, r9
    r11 = v3731;

    // 0x180ffd369: mov rcx, r11
    rcx = v3742;

    // 0x180ffd370: mov rbx, r11
    rbx = v3742;

    // 0x180ffd392: mov r9, rdx
    r9 = v3329;

    // 0x180ffd39c: xor r9, rax
    r9 = v3793;

    // 0x180ffd3a3: mov rcx, r9
    rcx = v3815;

    // 0x180ffd3aa: mov r11, r9
    r11 = v3815;

    // 0x180ffd3fe: mov r9, rdx
    r9 = v3329;

    // 0x180ffd401: xor r9, rax
    r9 = v3915;

    // 0x180ffd408: mov rcx, r9
    rcx = v3926;

    // 0x180ffd40f: mov r11, r9
    r11 = v3926;

    // 0x180ffd43c: mov rbx, qword ptr [r13 + 0xc8]
    rbx = v2051;

    // 0x180ffd44d: mov r11, rbx
    r11 = v4010;

    // 0x180ffd450: xor r11, r9
    r11 = t38;

    // 0x180ffd453: imul r11, r9
    r11 = t39;

    // 0x180ffd457: mov rcx, r11
    rcx = v4023;

    // 0x180ffd45a: shr rcx, 0x3c
    rcx = t40;

    // 0x180ffd45e: mov rax, r11
    rax = v4023;

    // 0x180ffd461: shr rax, 0x20
    rax = t41;

    // 0x180ffd465: shr rax, cl
    rax = t42;

    // 0x180ffd468: xor rax, r11
    rax = t43;

    // 0x180ffd46b: imul rax, r9
    rax = t44;

    // 0x180ffd479: mov r11, rbx
    r11 = v4010;

    // 0x180ffd47c: xor r11, r9
    r11 = t45;

    // 0x180ffd47f: imul r11, r9
    r11 = t46;

    // 0x180ffd483: mov rcx, r11
    rcx = v4074;

    // 0x180ffd486: shr rcx, 0x3c
    rcx = t47;

    // 0x180ffd48a: mov r13, r11
    r13 = v4074;

    // 0x180ffd48d: shr r13, 0x20
    r13 = t48;

    // 0x180ffd491: shr r13, cl
    r13 = t49;

    // 0x180ffd494: xor r13, r11
    r13 = t50;

    // 0x180ffd497: imul r13, r9
    r13 = t51;

    // 0x180ffd49b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2933;

    // 0x180ffd4a5: xor rax, r13
    rax = t52;

    // 0x180ffd4b5: sete r8b
    r8 = t53;

    // 0x180ffd4c7: mov rax, rbx
    rax = v4010;

    // 0x180ffd4d1: xor rax, rdx
    rax = t54;

    // 0x180ffd4d4: imul rax, rdx
    rax = t55;

    // 0x180ffd4d8: mov rcx, rax
    rcx = v4170;

    // 0x180ffd4db: shr rcx, 0x3c
    rcx = t56;

    // 0x180ffd4df: mov r11, rax
    r11 = v4170;

    // 0x180ffd4e2: shr r11, 0x20
    r11 = t57;

    // 0x180ffd4e6: shr r11, cl
    r11 = t58;

    // 0x180ffd4e9: xor r11, rax
    r11 = t59;

    // 0x180ffd4ec: imul r11, rdx
    r11 = t60;

    // 0x180ffd4f0: xor r11, r13
    r11 = t61;

    // 0x180ffd500: sete dil
    rdi = t62;

    // 0x180ffd512: xor rbx, rax
    rbx = t63;

    // 0x180ffd515: imul rbx, rax
    rbx = t64;

    // 0x180ffd519: mov rcx, rbx
    rcx = v4242;

    // 0x180ffd51c: shr rcx, 0x3c
    rcx = t65;

    // 0x180ffd520: mov r11, rbx
    r11 = v4242;

    // 0x180ffd523: shr r11, 0x20
    r11 = t66;

    // 0x180ffd527: shr r11, cl
    r11 = t67;

    // 0x180ffd52a: xor r11, rbx
    r11 = t68;

    // 0x180ffd52d: imul r11, rax
    r11 = t69;

    // 0x180ffd531: xor r11, r13
    r11 = t70;

    // 0x180ffd545: sete cl
    rcx = t71;

    // 0x180ffd54b: mov r15, qword ptr [rbp - 0x48]
    r15 = v3997;

    // 0x180ffd561: or rsi, rax
    rsi = v3678;

    // 0x180ffd568: or rsi, qword ptr [rbp - 0x28]
    rsi = v4347;

    // 0x180ffd56c: and dil, r8b
    rdi = t72;

    // 0x180ffd56f: and dil, cl
    rdi = t73;

    // 0x180ffd572: movzx eax, dil
    rax = t74;

    // 0x180ffd576: mov r8, qword ptr [rbp - 0x70]
    r8 = v2933;

    // 0x180ffd58c: or r15, rcx
    r15 = v4399;

    // 0x180ffd596: or r15, qword ptr [rbp - 0x10]
    r15 = v2903;

    // 0x180ffd5a1: or rsi, rax
    rsi = v4354;

    // 0x180ffd5a4: or rsi, r15
    rsi = v4448;

    // 0x180ffd5b1: imul rax, rsi
    rax = v4462;

    // 0x180ffd5c2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2813;

    // 0x180ffd5d8: imul rcx, qword ptr [rdi + 0x38]
    rcx = v2050;

    // 0x180ffd5eb: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x180ffd5f5: mov rsi, qword ptr [rdi + 8]
    rsi = v2059;

    // 0x180ffd5f9: mov rax, qword ptr [rdi + 0x50]
    rax = v2234;

    // 0x180ffd604: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180ffd60f: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180ffd61d: mov rax, qword ptr [rdi + 0xa0]
    rax = v2055;

    // 0x180ffd624: mov rbx, qword ptr [rdi + 0xb8]
    rbx = v2054;

    // 0x180ffd62b: mov r15, qword ptr [rdi + 0xf0]
    r15 = v2247;

    // 0x180ffd639: mov r9, qword ptr [rdi + 0x138]
    r9 = v2053;

    // 0x180ffd656: mov r11, qword ptr [rdi + 0x178]
    r11 = v2057;

    // 0x180ffd687: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3190;

    // 0x180ffd6fa: mov rbx, r8
    rbx = v4379;

    // 0x180ffd747: mov rax, qword ptr [rbp - 0x18]
    rax = v2828;

    // 0x180ffd881: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4518;

    // 0x180ffd89f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2815;

    // 0x180ffd8aa: mov rax, qword ptr [rbp - 0x10]
    rax = v2903;

    // 0x180ffd8c1: mov rax, qword ptr [rbp - 0x20]
    rax = v4593;

    // 0x180ffd8c5: sub r10, rax
    r10 = t75;

    // 0x180ffd8c8: mov rdx, r10
    rdx = v5312;

    // 0x180ffd8cb: sub rdx, rsi
    rdx = t76;

    // 0x180ffd8ce: mov r9, rsi
    r9 = v5301;

    // 0x180ffd8db: add rdx, rsi
    rdx = t77;

    // 0x180ffd8e2: mov rsi, rdi
    rsi = v5269;

    // 0x180ffd8e5: sub rsi, rax
    rsi = t78;

    // 0x180ffd8e8: mov rdi, rax
    rdi = v5310;

    // 0x180ffd8f8: mov r8, rsi
    r8 = v5348;

    // 0x180ffd8fb: sub r8, r9
    r8 = t79;

    // 0x180ffd90c: add rax, r8
    rax = t80;

    // 0x180ffd90f: sub rax, rdx
    rax = v5399;

    // 0x180ffd91c: add r8, rax
    r8 = t81;

    // 0x180ffd91f: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3294;

    // 0x180ffd926: mov rax, qword ptr [rbp - 0x28]
    rax = v4619;

    // 0x180ffd92a: imul rax, r14
    rax = t82;

    // 0x180ffd940: add rax, rdi
    rax = t83;

    // 0x180ffd943: mov r15, rdi
    r15 = v5356;

    // 0x180ffd946: add rax, r9
    rax = t84;

    // 0x180ffd94d: add rdx, rax
    rdx = v5460;

    // 0x180ffd989: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4567;

    // 0x180ffd98d: sub rax, rdi
    rax = v5509;

    // 0x180ffd990: mov r9, qword ptr [rbp - 0x80]
    r9 = v4580;

    // 0x180ffd994: sbb r11, r9
    r11 = v5530;

    // 0x180ffd99f: add rax, rdi
    rax = v5549;

    // 0x180ffd9c6: sub r10, rdx
    r10 = t85;

    // 0x180ffd9d3: add rax, r10
    rax = t86;

    // 0x180ffd9e7: add rcx, rsi
    rcx = t87;

    // 0x180ffd9ea: sub rcx, rdx
    rcx = t88;

    // 0x180ffd9ed: sub rcx, rax
    rcx = v5666;

    // 0x180ffd9fa: add rsi, rcx
    rsi = t89;

    // 0x180ffd9fd: add rdx, r15
    rdx = t90;

    // 0x180ffda00: add rdx, rax
    rdx = v5692;

    // 0x180ffda07: add rdx, rsi
    rdx = v5700;

    // 0x180ffda45: add r8, rsi
    r8 = v5766;

    // 0x180ffda52: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2828;

    // 0x180ffda56: xor rsi, rax
    rsi = t91;

    // 0x180ffda59: imul rsi, rax
    rsi = t92;

    // 0x180ffda5d: mov rcx, rsi
    rcx = v5789;

    // 0x180ffda60: shr rcx, 0x3c
    rcx = t93;

    // 0x180ffda64: mov rdi, rsi
    rdi = v5789;

    // 0x180ffda67: shr rdi, 0x20
    rdi = t94;

    // 0x180ffda6b: shr rdi, cl
    rdi = t95;

    // 0x180ffda7c: xor rdi, rsi
    rdi = t96;

    // 0x180ffda7f: imul rdi, rax
    rdi = t97;

    // 0x180ffda83: xor rdi, qword ptr [rbp - 0x60]
    rdi = t98;

    // 0x180ffda98: mov r10, qword ptr [rbp - 0x98]
    r10 = v3329;

    // 0x180ffda9f: mov rdx, r10
    rdx = v5862;

    // 0x180ffdaa2: xor rdx, rax
    rdx = v5860;

    // 0x180ffdaa9: mov rcx, rdx
    rcx = v5873;

    // 0x180ffdab0: mov r15, rdx
    r15 = v5873;

    // 0x180ffdacf: add rax, rdi
    rax = t99;

    // 0x180ffdad2: imul rax, r14
    rax = t100;

    // 0x180ffdaec: sub rcx, rax
    rcx = t101;

    // 0x180ffdaef: imul rcx, rdx
    rcx = v5958;

    // 0x180ffdaf3: add rcx, rax
    rcx = t102;

    // 0x180ffdaf6: mov rdx, r15
    rdx = v5913;

    // 0x180ffdaf9: sub rdx, rcx
    rdx = t103;

    // 0x180ffdb06: add rax, rdx
    rax = t104;

    // 0x180ffdb09: mov dl, byte ptr [rbp - 1]
    rdx = t105;

    // 0x180ffdb0c: and dl, byte ptr [rbp - 0xc0]
    rdx = t105;

    // 0x180ffdb12: and dl, dil
    rdx = t105;

    // 0x180ffdb23: add rax, rcx
    rax = v5970;

    // 0x180ffdb30: xor r10, rdx
    r10 = v6046;

    // 0x180ffdb37: mov rcx, r10
    rcx = v6055;

    // 0x180ffdb3e: mov rsi, r10
    rsi = v6055;

    // 0x180ffdb64: sub r14, rax
    r14 = t106;

    // 0x180ffdb6c: mov rdx, rsi
    rdx = v6095;

    // 0x180ffdb6f: sub rdx, rax
    rdx = t107;

    // 0x180ffdb72: sub rdx, r14
    rdx = v6129;

    // 0x180ffdb7f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4010;

    // 0x180ffdb86: xor rsi, r11
    rsi = t108;

    // 0x180ffdb89: imul rsi, r11
    rsi = t109;

    // 0x180ffdb8d: mov rcx, rsi
    rcx = v6156;

    // 0x180ffdb90: shr rcx, 0x3c
    rcx = t110;

    // 0x180ffdb94: mov r10, rsi
    r10 = v6156;

    // 0x180ffdb97: shr r10, 0x20
    r10 = t111;

    // 0x180ffdb9b: shr r10, cl
    r10 = t112;

    // 0x180ffdba8: add rcx, rdx
    rcx = t113;

    // 0x180ffdbab: xor r10, rsi
    r10 = t114;

    // 0x180ffdbae: imul r10, r11
    r10 = t115;

    // 0x180ffdbb2: xor r10, r13
    r10 = t116;

    // 0x180ffdbbe: add rdx, rax
    rdx = v6038;

    // 0x180ffdbc1: sub r10, rax
    r10 = t117;

    // 0x180ffdbc4: sub r10, r14
    r10 = v6227;

    // 0x180ffdbc7: sub r10, rcx
    r10 = v6235;

    // 0x180ffdbd4: sub rax, rdx
    rax = t118;

    // 0x180ffdbd7: mov r8, qword ptr [rbp - 0x90]
    r8 = v4327;

    // 0x180ffdbe2: sub r10, rax
    r10 = v6243;

    // 0x180ffdbef: add r11, r10
    r11 = t119;

    // 0x180ffdbf2: add rdx, qword ptr [rbp - 0xb8]
    rdx = t120;

    // 0x180ffdbf9: add rdx, rax
    rdx = v6285;

    // 0x180ffdc06: add rax, rdx
    rax = t121;

    // 0x180ffdc09: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4381;

    // 0x180ffdc14: add rax, r11
    rax = v6303;

    // 0x180ffdc1b: mov r9, qword ptr [rbp - 0x88]
    r9 = v2813;

    // 0x180ffdc25: mov rax, qword ptr [rbp - 0xf8]
    rax = v4486;

    // 0x180ffdc3d: add r13, qword ptr [rbp - 0x20]
    r13 = t122;

    // 0x180ffdc41: mov rax, qword ptr [rbp - 0x100]
    rax = v4531;

    // 0x180ffdc48: sub rax, r13
    rax = t123;

    // 0x180ffdc55: add rcx, rax
    rcx = t124;

    // 0x180ffdc69: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6016;

    // 0x180ffdc6d: or r11, rsi
    r11 = v6419;

    // 0x180ffdc70: or r11, qword ptr [rbp - 0x118]
    r11 = v4430;

    // 0x180ffdc77: mov rdx, r11
    rdx = v6428;

    // 0x180ffdc8b: sub r10, r13
    r10 = t125;

    // 0x180ffdc8e: sub r10, rdx
    r10 = v6450;

    // 0x180ffdc9b: add rax, r10
    rax = t126;

    // 0x180ffdc9e: sub rcx, rdx
    rcx = v6391;

    // 0x180ffdca1: add rdx, r13
    rdx = v6371;

    // 0x180ffdca8: sub rcx, rax
    rcx = v6476;

    // 0x180ffdcab: add rdx, rax
    rdx = v6484;

    // 0x180ffdcb8: add rax, rdx
    rax = t127;

    // 0x180ffdcbf: add rax, rcx
    rax = v6514;

    // 0x180ffdcd3: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4544;

    // 0x180ffdcda: sub rax, rdx
    rax = t128;

    // 0x180ffdce7: add rcx, rax
    rcx = t129;

    // 0x180ffdcea: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6566;

    // 0x180ffdcf9: imul rax, rdx
    rax = t130;

    // 0x180ffdcfd: sub rax, rcx
    rax = t131;

    // 0x180ffdd04: add rax, rcx
    rax = v6574;

    // 0x180ffdd07: lea r13, [rax + rdx]
    r13 = t132;

    // 0x180ffdd0b: neg rax
    rax = t133;

    // 0x180ffdd0e: mov rcx, rax
    rcx = v6606;

    // 0x180ffdd11: sub rcx, rdx
    rcx = t134;

    // 0x180ffdd25: add rdx, rcx
    rdx = t135;

    // 0x180ffdd28: mov rcx, rax
    rcx = v6606;

    // 0x180ffdd33: sub rdx, rcx
    rdx = v6641;

    // 0x180ffdd40: add r10, rdx
    r10 = t136;

    // 0x180ffdd43: add r13, rcx
    r13 = v6604;

    // 0x180ffdd46: sub rax, rcx
    rax = v6606;

    // 0x180ffdd4d: add r13, r10
    r13 = v6673;

    // 0x180ffdd50: sub rax, r10
    rax = v6681;

    // 0x180ffdd57: add rax, r13
    rax = v6693;

    // 0x180ffdd61: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4567;

    // 0x180ffdd76: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4580;

    // 0x180ffdd8d: mov r13, rdx
    r13 = v6764;

    // 0x180ffdd90: mov al, byte ptr [rbp - 2]
    rax = t137;

    // 0x180ffdd93: and al, byte ptr [rbp - 3]
    rax = t138;

    // 0x180ffdd96: and al, byte ptr [rbp - 4]
    rax = t139;

    // 0x180ffdd99: movzx edx, al
    rdx = t140;

    // 0x180ffdda9: or rdx, rax
    rdx = v6810;

    // 0x180ffddb0: imul rdx, rcx
    rdx = v6756;

    // 0x180ffddd0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3329;

    // 0x180ffddd7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4593;

    // 0x180ffdddb: sub rcx, rsi
    rcx = t141;

    // 0x180ffddde: sub rcx, qword ptr [rbp - 0xe8]
    rcx = t142;

    // 0x180ffddef: add rcx, rdx
    rcx = t143;

    // 0x180ffddf2: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5369;

    // 0x180ffddf9: add rbx, qword ptr [rbp - 0x50]
    rbx = t144;

    // 0x180ffde01: mov rdx, rcx
    rdx = v6892;

    // 0x180ffde04: sub rbx, r11
    rbx = v6902;

    // 0x180ffde11: add rcx, rbx
    rcx = t145;

    // 0x180ffde14: sub rdx, r11
    rdx = v6914;

    // 0x180ffde17: add r11, qword ptr [rbp - 0x38]
    r11 = v5460;

    // 0x180ffde1f: sub rdx, rcx
    rdx = v6934;

    // 0x180ffde22: add r11, rcx
    r11 = v6942;

    // 0x180ffde29: add r11, rdx
    r11 = v6962;

    // 0x180ffde44: sub rsi, rcx
    rsi = t146;

    // 0x180ffde51: add rdx, rsi
    rdx = t147;

    // 0x180ffde54: or rax, rdi
    rax = v6810;

    // 0x180ffde57: mov r14, rdi
    r14 = v6311;

    // 0x180ffde5a: imul rax, rdx
    rax = v7020;

    // 0x180ffde6b: add r10, rax
    r10 = t148;

    // 0x180ffde6e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4632;

    // 0x180ffde77: mov rdi, rax
    rdi = v7061;

    // 0x180ffde9e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3635;

    // 0x180ffdea7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3294;

    // 0x180ffdeae: imul rdx, r11
    rdx = t149;

    // 0x180ffdeb2: sub rdi, rdx
    rdi = t150;

    // 0x180ffdeb5: mov r13, qword ptr [rbp - 0x28]
    r13 = v5429;

    // 0x180ffdeb9: sbb rsi, r13
    rsi = t151;

    // 0x180ffdecd: add rcx, rdi
    rcx = t152;

    // 0x180ffdeda: adc r10, rsi
    r10 = t153;

    // 0x180ffdee5: add rdx, rax
    rdx = t154;

    // 0x180ffdee8: add rdx, rcx
    rdx = v7182;

    // 0x180ffdeeb: adc r13, r10
    r13 = t155;

    // 0x180ffdeee: add rdi, qword ptr [rbp - 0x138]
    rdi = v7125;

    // 0x180ffdef5: adc rsi, 0
    rsi = t156;

    // 0x180ffdef9: sub rdi, rcx
    rdi = v7206;

    // 0x180ffdefc: sbb rsi, r10
    rsi = t157;

    // 0x180ffdeff: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4412;

    // 0x180ffdf0e: add rdi, rdx
    rdi = v7190;

    // 0x180ffdf11: adc rsi, r13
    rsi = t158;

    // 0x180ffdf22: mov r12, r9
    r12 = v6336;

    // 0x180ffdf25: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4518;

    // 0x180ffdf2c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4503;

    // 0x180ffdf37: mov rdi, r9
    rdi = v7292;

    // 0x180ffdf4a: add rcx, qword ptr [rbp - 0xd0]
    rcx = t159;

    // 0x180ffdf57: imul rcx, r11
    rcx = t160;

    // 0x180ffdf5b: mov r10, r11
    r10 = v7119;

    // 0x180ffdf5e: sub rdx, rcx
    rdx = t161;

    // 0x180ffdf6b: add rsi, rdx
    rsi = t162;

    // 0x180ffdf6e: add rax, rcx
    rax = t163;

    // 0x180ffdf71: sub rdi, rcx
    rdi = t164;

    // 0x180ffdf89: mov r15, qword ptr [rbp - 0x10]
    r15 = v6016;

    // 0x180ffdf91: mov r9, rdi
    r9 = v7370;

    // 0x180ffdf94: sub r9, rsi
    r9 = v7396;

    // 0x180ffdf97: add r9, rcx
    r9 = t165;

    // 0x180ffdf9a: add rdi, qword ptr [rbp - 0x58]
    rdi = t166;

    // 0x180ffdf9e: add rax, rsi
    rax = v7362;

    // 0x180ffdfa1: sub rdi, rsi
    rdi = v7414;

    // 0x180ffdfa4: mov r11, qword ptr [rbp - 0x40]
    r11 = v4399;

    // 0x180ffdfac: add rax, r9
    rax = v7422;

    // 0x180ffdfaf: sub rdi, r9
    rdi = v7430;

    // 0x180ffdfbc: add rcx, rdi
    rcx = t167;

    // 0x180ffdfbf: mov r9, qword ptr [rbp - 0x48]
    r9 = v4309;

    // 0x180ffdfc7: add rcx, rax
    rcx = v7444;

    // 0x180ffdff0: imul rax, r10
    rax = t168;

    // 0x180ffdffe: imul rsi, r10
    rsi = t169;

    // 0x180ffe00c: add rdx, rsi
    rdx = t170;

    // 0x180ffe00f: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7531;

    // 0x180ffe014: sub rsi, rdx
    rsi = t171;

    // 0x180ffe021: add rdi, rsi
    rdi = t172;

    // 0x180ffe028: sub rsi, rdi
    rsi = v7543;

    // 0x180ffe035: add r8, rsi
    r8 = t173;

    // 0x180ffe03c: sub rsi, r8
    rsi = v7565;

    // 0x180ffe049: add rcx, rsi
    rcx = t174;

    // 0x180ffe050: sub rsi, rcx
    rsi = v7587;

    // 0x180ffe05d: add r9, rsi
    r9 = t175;

    // 0x180ffe068: sub rsi, r9
    rsi = v7609;

    // 0x180ffe075: add r10, rsi
    r10 = t176;

    // 0x180ffe07c: add rax, rbx
    rax = t177;

    // 0x180ffe07f: add rax, rdx
    rax = t178;

    // 0x180ffe082: add rax, rdi
    rax = v7661;

    // 0x180ffe085: add rax, r8
    rax = v7669;

    // 0x180ffe088: add rax, rcx
    rax = v7677;

    // 0x180ffe08b: add rax, r9
    rax = v7685;

    // 0x180ffe08e: add rax, r10
    rax = v7693;

    // 0x180ffe09b: add rcx, rax
    rcx = t179;

    // 0x180ffe09e: add rcx, qword ptr [rbp - 0x60]
    rcx = t180;

    // 0x180ffe0a9: pop rbp
    rbp = v2057;

    // 0x1803c1b47: mov rsp, r12
    rsp = v7286;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6349;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6526;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6713;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rax = v6974;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7051;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180142205: mov rsi, rcx
    rsi = v7767;

    // 0x18014221c: mov r8, rdx
    r8 = v7769;

    // 0x18014221f: imul r8, rax
    r8 = t181;

    // 0x180142223: mov r15, r8
    r15 = v7931;

    // 0x180142226: shr r15, 0x20
    r15 = t182;

    // 0x18014222a: mov rcx, r8
    rcx = v7931;

    // 0x18014222d: shr rcx, 0x3c
    rcx = t183;

    // 0x180142231: shr r15, cl
    r15 = t184;

    // 0x180142234: xor r15, r8
    r15 = t185;

    // 0x180142237: imul r15, rax
    r15 = t186;

    // 0x18014223b: xor r15, rdx
    r15 = t187;

    // 0x180142259: imul rax, r15
    rax = t188;

    // 0x180142267: xor rdi, rdx
    rdi = t189;

    // 0x18014226a: xor rdi, rax
    rdi = t190;

    // 0x180142277: imul rax, r15
    rax = t191;

    // 0x180142285: xor rbx, rax
    rbx = t192;

    // 0x1801422d0: imul r15, r14
    r15 = t193;

    // 0x1801422db: sub rax, r15
    rax = t194;

    // 0x1801422de: mov rcx, rdi
    rcx = v8010;

    // 0x1801422e1: mov rdx, rbx
    rdx = v8025;

    // 0x1801422e8: pop rbx
    rbx = v7787;

    // 0x1801422e9: pop rdi
    rdi = v7753;

    // 0x1801422ea: pop rsi
    rsi = v7795;

    // 0x1801422eb: pop r12
    r12 = v7789;

    // 0x1801422ed: pop r13
    r13 = v7799;

    // 0x1801422ef: pop r14
    r14 = v7779;

    // 0x1801422f1: pop r15
    r15 = v7775;

    // 0x180185f47: mov rsi, r9
    rsi = v8051;

    // 0x180185f4a: mov rdi, rcx
    rdi = v8072;

    // 0x180185f57: mov r15, rcx
    r15 = v8072;

    // 0x180185f5a: imul r15, r14
    r15 = t195;

    // 0x180185f5e: mov r13, r15
    r13 = v8206;

    // 0x180185f61: shr r13, 0x20
    r13 = t196;

    // 0x180185f65: mov rbx, r15
    rbx = v8206;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t197;

    // 0x180185f6c: mov r12, r13
    r12 = v8212;

    // 0x180185f6f: mov ecx, ebx
    rcx = t198;

    // 0x180185f71: shr r12, cl
    r12 = t199;

    // 0x180185f74: xor r12, r15
    r12 = t200;

    // 0x180185f77: imul r12, r14
    r12 = t201;

    // 0x180185f7b: xor r12, rdi
    r12 = t202;

    // 0x180185f82: or rsi, r8
    rsi = v8044;

    // 0x180185f97: mov ecx, ebx
    rcx = t203;

    // 0x180185f99: shr r13, cl
    r13 = t204;

    // 0x180185f9c: xor r15, r13
    r15 = t205;

    // 0x180185f9f: imul r15, r14
    r15 = t206;

    // 0x180185fa3: xor r15, rdi
    r15 = t207;

    // 0x180185fb0: imul rax, r12
    rax = t208;

    // 0x180185fbb: neg rax
    rax = t209;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t210;

    // 0x180185fd7: neg rax
    rax = t211;

    // 0x180185fe8: imul rax, r12
    rax = t212;

    // 0x180185ff3: neg rax
    rax = t213;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t214;

    // 0x18018600f: neg rax
    rax = t215;

    // 0x180186020: imul rax, r15
    rax = t216;

    // 0x18018602e: xor r8, rdi
    r8 = t217;

    // 0x180186031: xor r8, rax
    r8 = t218;

    // 0x18018603e: imul rax, r12
    rax = t219;

    // 0x180186049: sub r9, rax
    r9 = t220;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef80;

    // 0x18000fb79: mov r11, rdx
    r11 = v8371;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8335;

    // 0x18000fb89: mov rdx, r8
    rdx = v8388;

    // 0x18000fb8c: imul rdx, rax
    rdx = t221;

    // 0x18000fb90: mov r10, rdx
    r10 = v8467;

    // 0x18000fb93: shr r10, 0x20
    r10 = t222;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8467;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t223;

    // 0x18000fb9e: shr r10, cl
    r10 = t224;

    // 0x18000fba1: xor r10, rdx
    r10 = t225;

    // 0x18000fba4: imul r10, rax
    r10 = t226;

    // 0x18000fba8: xor r10, r8
    r10 = t227;

    // 0x18000fbb5: imul rax, r10
    rax = t228;

    // 0x18000fbc3: xor rcx, rax
    rcx = t229;

    // 0x18000fbd0: imul rax, r10
    rax = t230;

    // 0x18000fbde: xor r8, rax
    r8 = t231;

    // 0x18000fbeb: imul rax, r10
    rax = t232;

    // 0x18000fbf9: xor rsi, rax
    rsi = t233;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8522;

    // 0x18000fc04: mov rax, r10
    rax = v8559;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t234;
    *(uint8_t*)0x7fff001fee4e = t235;
    *(uint8_t*)0x7fff001fee4d = t236;
    *(uint8_t*)0x7fff001fee4c = t237;
    *(uint8_t*)0x7fff001fee4b = t238;
    *(uint8_t*)0x7fff001fee4a = t239;
    *(uint8_t*)0x7fff001fee49 = t240;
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
    *(uint8_t*)0x7fff001fee7f = t241;
    *(uint8_t*)0x7fff001fee7e = t242;
    *(uint8_t*)0x7fff001fee7d = t243;
    *(uint8_t*)0x7fff001fee7c = t244;
    *(uint8_t*)0x7fff001fee7b = t245;
    *(uint8_t*)0x7fff001fee7a = t246;
    *(uint8_t*)0x7fff001fee79 = t247;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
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
    *(uint8_t*)0x7fff001feebf = t255;
    *(uint8_t*)0x7fff001feebe = t256;
    *(uint8_t*)0x7fff001feebd = t257;
    *(uint8_t*)0x7fff001feebc = t258;
    *(uint8_t*)0x7fff001feebb = t259;
    *(uint8_t*)0x7fff001feeba = t260;
    *(uint8_t*)0x7fff001feeb9 = t261;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t262;
    *(uint8_t*)0x7fff001feec6 = t263;
    *(uint8_t*)0x7fff001feec5 = t264;
    *(uint8_t*)0x7fff001feec4 = t265;
    *(uint8_t*)0x7fff001feec3 = t266;
    *(uint8_t*)0x7fff001feec2 = t267;
    *(uint8_t*)0x7fff001feec1 = t268;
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
    *(uint8_t*)0x7fff001feee7 = t269;
    *(uint8_t*)0x7fff001feee6 = t270;
    *(uint8_t*)0x7fff001feee5 = t271;
    *(uint8_t*)0x7fff001feee4 = t272;
    *(uint8_t*)0x7fff001feee3 = t273;
    *(uint8_t*)0x7fff001feee2 = t274;
    *(uint8_t*)0x7fff001feee1 = t275;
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
    *(uint8_t*)0x7fff001feeff = t276;
    *(uint8_t*)0x7fff001feefe = t277;
    *(uint8_t*)0x7fff001feefd = t278;
    *(uint8_t*)0x7fff001feefc = t279;
    *(uint8_t*)0x7fff001feefb = t280;
    *(uint8_t*)0x7fff001feefa = t281;
    *(uint8_t*)0x7fff001feef9 = t282;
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
    *(uint8_t*)0x7fff001fef0f = t283;
    *(uint8_t*)0x7fff001fef0e = t284;
    *(uint8_t*)0x7fff001fef0d = t285;
    *(uint8_t*)0x7fff001fef0c = t286;
    *(uint8_t*)0x7fff001fef0b = t287;
    *(uint8_t*)0x7fff001fef0a = t288;
    *(uint8_t*)0x7fff001fef09 = t289;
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
    *(uint8_t*)0x7fff001fef37 = t290;
    *(uint8_t*)0x7fff001fef36 = t291;
    *(uint8_t*)0x7fff001fef35 = t292;
    *(uint8_t*)0x7fff001fef34 = t293;
    *(uint8_t*)0x7fff001fef33 = t294;
    *(uint8_t*)0x7fff001fef32 = t295;
    *(uint8_t*)0x7fff001fef31 = t296;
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
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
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
    *(uint8_t*)0x7fff001fef7f = t304;
    *(uint8_t*)0x7fff001fef7e = t305;
    *(uint8_t*)0x7fff001fef7d = t306;
    *(uint8_t*)0x7fff001fef7c = t307;
    *(uint8_t*)0x7fff001fef7b = t308;
    *(uint8_t*)0x7fff001fef7a = t309;
    *(uint8_t*)0x7fff001fef79 = t310;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t311;
    *(uint8_t*)0x7fff001fefbe = t312;
    *(uint8_t*)0x7fff001fefbd = t313;
    *(uint8_t*)0x7fff001fefbc = t314;
    *(uint8_t*)0x7fff001fefbb = t315;
    *(uint8_t*)0x7fff001fefba = t316;
    *(uint8_t*)0x7fff001fefb9 = t317;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ec5ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b5c53f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b5c54a: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xd147bbfe05ed9f2e81eea63610cee403;

    // 0x180b5c560: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180ffd041: push rbp
    *(uint8_t*)0x7fff001fee37 = t311;
    *(uint8_t*)0x7fff001fee36 = t312;
    *(uint8_t*)0x7fff001fee35 = t313;
    *(uint8_t*)0x7fff001fee34 = t314;
    *(uint8_t*)0x7fff001fee33 = t315;
    *(uint8_t*)0x7fff001fee32 = t316;
    *(uint8_t*)0x7fff001fee31 = t317;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ffd057: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2815;

    // 0x180ffd075: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7c1f11213d990a7d;

    // 0x180ffd078: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x180ffd088: cmp r12, rax
    *(bytes<0>*)<sym> = 0x35300742d71bb52;

    // 0x180ffd08e: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x180ffd09b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xeddc8462938bbfd6;

    // 0x180ffd0ae: cmp r12, rax
    *(bytes<0>*)<sym> = 0x35300742d71bb51;

    // 0x180ffd0b4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2903;

    // 0x180ffd0c5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7c1f11213d990a7e;

    // 0x180ffd0cc: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2933;

    // 0x180ffd169: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t318;
    *(uint8_t*)0x7fff001fee1e = t319;
    *(uint8_t*)0x7fff001fee1d = t320;
    *(uint8_t*)0x7fff001fee1c = t321;
    *(uint8_t*)0x7fff001fee1b = t322;
    *(uint8_t*)0x7fff001fee1a = t323;
    *(uint8_t*)0x7fff001fee19 = t324;
    *(uint64_t*)0x7fff001fee18 = v2828;

    // 0x180ffd18f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t325;
    *(uint8_t*)0x7fff001fedd6 = t326;
    *(uint8_t*)0x7fff001fedd5 = t327;
    *(uint8_t*)0x7fff001fedd4 = t328;
    *(uint8_t*)0x7fff001fedd3 = t329;
    *(uint8_t*)0x7fff001fedd2 = t330;
    *(uint8_t*)0x7fff001fedd1 = t331;
    *(uint64_t*)0x7fff001fedd0 = v3070;

    // 0x180ffd1a7: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3190;

    // 0x180ffd1ed: cmp r9, rax
    *(bytes<0>*)<sym> = t332;

    // 0x180ffd1f8: and eax, esi
    *(bytes<0>*)<sym> = t333;

    // 0x180ffd1fa: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t334;
    *(uint8_t*)0x7fff001fed96 = t335;
    *(uint8_t*)0x7fff001fed95 = t336;
    *(uint8_t*)0x7fff001fed94 = t337;
    *(uint8_t*)0x7fff001fed93 = t338;
    *(uint8_t*)0x7fff001fed92 = t339;
    *(uint8_t*)0x7fff001fed91 = t340;
    *(uint64_t*)0x7fff001fed90 = v3294;

    // 0x180ffd208: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2813;

    // 0x180ffd2c5: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3429;

    // 0x180ffd2e1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3a93345bd142e1bd;

    // 0x180ffd2e7: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180ffd2ee: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3598;

    // 0x180ffd301: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc73e425127d42332;

    // 0x180ffd307: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3635;

    // 0x180ffd312: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3648;

    // 0x180ffd322: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc2621d8155998803;

    // 0x180ffd329: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180ffd395: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3329;

    // 0x180ffd3c8: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0xc5;
    *(uint8_t*)0x7fff001fed0e = 0x23;
    *(uint8_t*)0x7fff001fed0d = 0x18;
    *(uint8_t*)0x7fff001fed0c = 0x64;
    *(uint8_t*)0x7fff001fed0b = 0x48;
    *(uint8_t*)0x7fff001fed0a = 0x87;
    *(uint8_t*)0x7fff001fed09 = 0xc7;
    *(uint64_t*)0x7fff001fed08 = v3782;

    // 0x180ffd432: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdfd13c3ae27cb70a;

    // 0x180ffd438: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3997;

    // 0x180ffd4b2: cmp rax, rcx
    *(bytes<0>*)<sym> = t341;

    // 0x180ffd4b9: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t342;
    *(uint8_t*)0x7fff001fee2d = t342;

    // 0x180ffd4ca: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t343;
    *(uint8_t*)0x7fff001fed26 = t344;
    *(uint8_t*)0x7fff001fed25 = t345;
    *(uint8_t*)0x7fff001fed24 = t346;
    *(uint8_t*)0x7fff001fed23 = t347;
    *(uint8_t*)0x7fff001fed22 = t348;
    *(uint8_t*)0x7fff001fed21 = t349;
    *(uint64_t*)0x7fff001fed20 = v4010;

    // 0x180ffd4fd: cmp r11, rax
    *(bytes<0>*)<sym> = t350;

    // 0x180ffd504: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = t351;
    *(uint8_t*)0x7fff001fee2c = t351;

    // 0x180ffd53e: cmp r11, rax
    *(bytes<0>*)<sym> = t352;

    // 0x180ffd548: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = t353;
    *(uint8_t*)0x7fff001fee2e = t353;

    // 0x180ffd552: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4309;

    // 0x180ffd55a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4327;

    // 0x180ffd572: movzx eax, dil
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x180ffd57d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4381;

    // 0x180ffd588: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4399;

    // 0x180ffd58f: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4412;

    // 0x180ffd59a: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4430;

    // 0x180ffd5dd: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t356;
    *(uint8_t*)0x7fff001fed3e = t357;
    *(uint8_t*)0x7fff001fed3d = t358;
    *(uint8_t*)0x7fff001fed3c = t359;
    *(uint8_t*)0x7fff001fed3b = t360;
    *(uint8_t*)0x7fff001fed3a = t361;
    *(uint8_t*)0x7fff001fed39 = t362;
    *(uint64_t*)0x7fff001fed38 = v4486;

    // 0x180ffd5ee: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x68;
    *(uint8_t*)0x7fff001fed7e = 0xee;
    *(uint8_t*)0x7fff001fed7d = 0xda;
    *(uint8_t*)0x7fff001fed7c = 0x10;
    *(uint8_t*)0x7fff001fed7b = 0x35;
    *(uint8_t*)0x7fff001fed7a = 0xae;
    *(uint8_t*)0x7fff001fed79 = 0x48;
    *(uint64_t*)0x7fff001fed78 = v4503;

    // 0x180ffd5fd: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v4518;

    // 0x180ffd608: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t363;
    *(uint8_t*)0x7fff001fed36 = t364;
    *(uint8_t*)0x7fff001fed35 = t365;
    *(uint8_t*)0x7fff001fed34 = t366;
    *(uint8_t*)0x7fff001fed33 = t367;
    *(uint8_t*)0x7fff001fed32 = t368;
    *(uint8_t*)0x7fff001fed31 = t369;
    *(uint64_t*)0x7fff001fed30 = v4531;

    // 0x180ffd616: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t370;
    *(uint8_t*)0x7fff001fed16 = t371;
    *(uint8_t*)0x7fff001fed15 = t372;
    *(uint8_t*)0x7fff001fed14 = t373;
    *(uint8_t*)0x7fff001fed13 = t374;
    *(uint8_t*)0x7fff001fed12 = t375;
    *(uint8_t*)0x7fff001fed11 = t376;
    *(uint64_t*)0x7fff001fed10 = v4544;

    // 0x180ffd647: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4567;

    // 0x180ffd652: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4580;

    // 0x180ffd65d: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t377;
    *(uint8_t*)0x7fff001fee16 = t378;
    *(uint8_t*)0x7fff001fee15 = t379;
    *(uint8_t*)0x7fff001fee14 = t380;
    *(uint8_t*)0x7fff001fee13 = t381;
    *(uint8_t*)0x7fff001fee12 = t382;
    *(uint8_t*)0x7fff001fee11 = t383;
    *(uint64_t*)0x7fff001fee10 = v4593;

    // 0x180ffd667: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4606;

    // 0x180ffd675: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4619;

    // 0x180ffd680: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x81;
    *(uint8_t*)0x7fff001fed06 = 0xee;
    *(uint8_t*)0x7fff001fed05 = 0xa6;
    *(uint8_t*)0x7fff001fed04 = 0x36;
    *(uint8_t*)0x7fff001fed03 = 0x10;
    *(uint8_t*)0x7fff001fed02 = 0xce;
    *(uint8_t*)0x7fff001fed01 = 0xe4;
    *(uint64_t*)0x7fff001fed00 = v4632;

    // 0x180ffd68b: mov qword ptr [rdx + r10], r11
    *(uint8_t*)0x7fff001fece7 = t377;
    *(uint8_t*)0x7fff001fece6 = t378;
    *(uint8_t*)0x7fff001fece5 = t379;
    *(uint8_t*)0x7fff001fece4 = t380;
    *(uint8_t*)0x7fff001fece3 = t381;
    *(uint8_t*)0x7fff001fece2 = t382;
    *(uint8_t*)0x7fff001fece1 = t383;
    *(uint64_t*)0x7fff001fece0 = v4593;

    // 0x180ffd6b0: mov qword ptr [r11 + r10], rax
    *(uint8_t*)0x7fff001fece7 = t384;
    *(uint8_t*)0x7fff001fece6 = t385;
    *(uint8_t*)0x7fff001fece5 = t386;
    *(uint8_t*)0x7fff001fece4 = t387;
    *(uint8_t*)0x7fff001fece3 = t388;
    *(uint8_t*)0x7fff001fece2 = t389;
    *(uint8_t*)0x7fff001fece1 = t390;
    *(uint64_t*)0x7fff001fece0 = v4557;

    // 0x180ffd6d5: mov qword ptr [rdx + r10], rbx
    *(uint8_t*)0x7fff001fece7 = t391;
    *(uint8_t*)0x7fff001fece6 = t392;
    *(uint8_t*)0x7fff001fece5 = t393;
    *(uint8_t*)0x7fff001fece4 = t394;
    *(uint8_t*)0x7fff001fece3 = t395;
    *(uint8_t*)0x7fff001fece2 = t396;
    *(uint8_t*)0x7fff001fece1 = t397;
    *(uint64_t*)0x7fff001fece0 = v4559;

    // 0x180ffd6fd: mov qword ptr [rdx + r10], r9
    *(uint8_t*)0x7fff001fece7 = t398;
    *(uint8_t*)0x7fff001fece6 = t399;
    *(uint8_t*)0x7fff001fece5 = t400;
    *(uint8_t*)0x7fff001fece4 = t401;
    *(uint8_t*)0x7fff001fece3 = t402;
    *(uint8_t*)0x7fff001fece2 = t403;
    *(uint8_t*)0x7fff001fece1 = t404;
    *(uint64_t*)0x7fff001fece0 = v4565;

    // 0x180ffd722: mov qword ptr [rdx + r10], rcx
    *(uint64_t*)0x7fff001fece0 = v4563;

    // 0x180ffd74b: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001fece7 = t405;
    *(uint8_t*)0x7fff001fece6 = t406;
    *(uint8_t*)0x7fff001fece5 = t407;
    *(uint8_t*)0x7fff001fece4 = t408;
    *(uint8_t*)0x7fff001fece3 = t409;
    *(uint8_t*)0x7fff001fece2 = t410;
    *(uint8_t*)0x7fff001fece1 = t411;
    *(uint64_t*)0x7fff001fece0 = v4859;

    // 0x180ffd770: mov qword ptr [rdx + r10], rsi
    *(uint8_t*)0x7fff001fece7 = t412;
    *(uint8_t*)0x7fff001fece6 = t413;
    *(uint8_t*)0x7fff001fece5 = t414;
    *(uint8_t*)0x7fff001fece4 = t415;
    *(uint8_t*)0x7fff001fece3 = t416;
    *(uint8_t*)0x7fff001fece2 = t417;
    *(uint8_t*)0x7fff001fece1 = t418;
    *(uint64_t*)0x7fff001fece0 = v4516;

    // 0x180ffd795: mov qword ptr [rdx + r10], r15
    *(uint8_t*)0x7fff001fece7 = t419;
    *(uint8_t*)0x7fff001fece6 = t420;
    *(uint8_t*)0x7fff001fece5 = t421;
    *(uint8_t*)0x7fff001fece4 = t422;
    *(uint8_t*)0x7fff001fece3 = t423;
    *(uint8_t*)0x7fff001fece2 = t424;
    *(uint8_t*)0x7fff001fece1 = t425;
    *(uint64_t*)0x7fff001fece0 = v4561;

    // 0x180ffd82c: movups xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x180ffd858: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x21;
    *(uint8_t*)0x7fff001fede6 = 0x9c;
    *(uint8_t*)0x7fff001fede5 = 0xdd;
    *(uint8_t*)0x7fff001fede4 = 0x63;
    *(uint8_t*)0x7fff001fede3 = 0x67;
    *(uint8_t*)0x7fff001fede2 = 0xdc;
    *(uint8_t*)0x7fff001fede1 = 0x9c;
    *(uint64_t*)0x7fff001fede0 = v5177;

    // 0x180ffd870: mov qword ptr [r14 + r10], rcx
    *(uint64_t*)0x7fff001fece0 = v5167;

    // 0x180ffd8a6: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001fece7 = 0x84;
    *(uint8_t*)0x7fff001fece6 = 0xb8;
    *(uint8_t*)0x7fff001fece5 = 0x12;
    *(uint8_t*)0x7fff001fece4 = 0x42;
    *(uint8_t*)0x7fff001fece3 = 0x29;
    *(uint8_t*)0x7fff001fece2 = 0x52;
    *(uint8_t*)0x7fff001fece1 = 0x7c;
    *(uint64_t*)0x7fff001fece0 = v5271;

    // 0x180ffd8fe: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t426;
    *(uint8_t*)0x7fff001fed46 = t427;
    *(uint8_t*)0x7fff001fed45 = t428;
    *(uint8_t*)0x7fff001fed44 = t429;
    *(uint8_t*)0x7fff001fed43 = t430;
    *(uint8_t*)0x7fff001fed42 = t431;
    *(uint8_t*)0x7fff001fed41 = t432;
    *(uint64_t*)0x7fff001fed40 = v5369;

    // 0x180ffd905: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x34;
    *(uint8_t*)0x7fff001fed4e = 0xb9;
    *(uint8_t*)0x7fff001fed4d = 0x78;
    *(uint8_t*)0x7fff001fed4c = 0x7c;
    *(uint8_t*)0x7fff001fed4b = 0x5c;
    *(uint8_t*)0x7fff001fed4a = 0xd4;
    *(uint8_t*)0x7fff001fed49 = 0xf6;
    *(uint64_t*)0x7fff001fed48 = v5330;

    // 0x180ffd92e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t433;
    *(uint8_t*)0x7fff001fee0e = t434;
    *(uint8_t*)0x7fff001fee0d = t435;
    *(uint8_t*)0x7fff001fee0c = t436;
    *(uint8_t*)0x7fff001fee0b = t437;
    *(uint8_t*)0x7fff001fee0a = t438;
    *(uint8_t*)0x7fff001fee09 = t439;
    *(uint64_t*)0x7fff001fee08 = v5429;

    // 0x180ffd949: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t440;
    *(uint8_t*)0x7fff001fedfe = t441;
    *(uint8_t*)0x7fff001fedfd = t442;
    *(uint8_t*)0x7fff001fedfc = t443;
    *(uint8_t*)0x7fff001fedfb = t444;
    *(uint8_t*)0x7fff001fedfa = t445;
    *(uint8_t*)0x7fff001fedf9 = t446;
    *(uint64_t*)0x7fff001fedf8 = v5460;

    // 0x180ffd95d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x26;
    *(uint8_t*)0x7fff001fed6e = 0x65;
    *(uint8_t*)0x7fff001fed6d = 0x9a;
    *(uint8_t*)0x7fff001fed6c = 0x19;
    *(uint8_t*)0x7fff001fed6b = 0x6c;
    *(uint8_t*)0x7fff001fed6a = 0xa8;
    *(uint8_t*)0x7fff001fed69 = 0x50;
    *(uint64_t*)0x7fff001fed68 = v5489;

    // 0x180ffd971: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x8b;
    *(uint8_t*)0x7fff001fed56 = 0x49;
    *(uint8_t*)0x7fff001fed55 = 0x8d;
    *(uint8_t*)0x7fff001fed54 = 0xbf;
    *(uint8_t*)0x7fff001fed53 = 0x36;
    *(uint8_t*)0x7fff001fed52 = 0xc9;
    *(uint8_t*)0x7fff001fed51 = 0x8d;
    *(uint64_t*)0x7fff001fed50 = v5509;

    // 0x180ffd982: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v5530;

    // 0x180ffd9b3: movdqu xmmword ptr [r8 + rdx], xmm1
    *(uint8_t*)0xc7 = 0x0;
    *(uint8_t*)0xc6 = 0x0;
    *(uint8_t*)0xc5 = 0x0;
    *(uint8_t*)0xc4 = 0x0;
    *(uint8_t*)0xc3 = 0x0;
    *(uint8_t*)0xc2 = 0x0;
    *(uint8_t*)0xc1 = 0x0;
    *(uint8_t*)0xc0 = 0x0;
    *(uint8_t*)0xbf = 0x0;
    *(uint8_t*)0xbe = 0x0;
    *(uint8_t*)0xbd = 0x0;
    *(uint8_t*)0xbc = 0x0;
    *(uint8_t*)0xbb = 0x0;
    *(uint8_t*)0xba = 0x0;
    *(uint8_t*)0xb9 = 0x0;
    *(uint128_t*)0xb8 = 0x0;

    // 0x180ffda78: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0xcf = 0x0;
    *(uint8_t*)0xce = 0x0;
    *(uint8_t*)0xcd = 0x0;
    *(uint8_t*)0xcc = 0x0;
    *(uint8_t*)0xcb = 0x0;
    *(uint8_t*)0xca = 0x0;
    *(uint8_t*)0xc9 = 0x0;
    *(uint64_t*)0xc8 = v5770;

    // 0x180ffda87: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t447;
    *(uint8_t*)0x7fff001fed66 = t448;
    *(uint8_t*)0x7fff001fed65 = t449;
    *(uint8_t*)0x7fff001fed64 = t450;
    *(uint8_t*)0x7fff001fed63 = t451;
    *(uint8_t*)0x7fff001fed62 = t452;
    *(uint8_t*)0x7fff001fed61 = t453;
    *(uint64_t*)0x7fff001fed60 = v5842;

    // 0x180ffdade: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5938;

    // 0x180ffdb1b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6016;

    // 0x180ffdb56: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x69;
    *(uint8_t*)0x7fff001fedde = 0xa5;
    *(uint8_t*)0x7fff001feddd = 0x20;
    *(uint8_t*)0x7fff001feddc = 0x35;
    *(uint8_t*)0x7fff001feddb = 0x3;
    *(uint8_t*)0x7fff001fedda = 0x78;
    *(uint8_t*)0x7fff001fedd9 = 0x59;
    *(uint64_t*)0x7fff001fedd8 = v6095;

    // 0x180ffdc17: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t454;
    *(uint8_t*)0x7fff001fedd6 = t455;
    *(uint8_t*)0x7fff001fedd5 = t456;
    *(uint8_t*)0x7fff001fedd4 = t457;
    *(uint8_t*)0x7fff001fedd3 = t458;
    *(uint8_t*)0x7fff001fedd2 = t459;
    *(uint8_t*)0x7fff001fedd1 = t460;
    *(uint64_t*)0x7fff001fedd0 = v6317;

    // 0x180ffdc22: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v6317;

    // 0x180ffdc2c: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t461;
    *(uint8_t*)0x7fff001fee7e = t462;
    *(uint8_t*)0x7fff001fee7d = t463;
    *(uint8_t*)0x7fff001fee7c = t464;
    *(uint8_t*)0x7fff001fee7b = t465;
    *(uint8_t*)0x7fff001fee7a = t466;
    *(uint8_t*)0x7fff001fee79 = t467;
    *(uint64_t*)0x7fff001fee78 = v6349;

    // 0x180ffdcc2: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t468;
    *(uint8_t*)0x7fff001feebe = t469;
    *(uint8_t*)0x7fff001feebd = t470;
    *(uint8_t*)0x7fff001feebc = t471;
    *(uint8_t*)0x7fff001feebb = t472;
    *(uint8_t*)0x7fff001feeba = t473;
    *(uint8_t*)0x7fff001feeb9 = t474;
    *(uint64_t*)0x7fff001feeb8 = v6526;

    // 0x180ffdd5a: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t475;
    *(uint8_t*)0x7fff001feec6 = t476;
    *(uint8_t*)0x7fff001feec5 = t477;
    *(uint8_t*)0x7fff001feec4 = t478;
    *(uint8_t*)0x7fff001feec3 = t479;
    *(uint8_t*)0x7fff001feec2 = t480;
    *(uint8_t*)0x7fff001feec1 = t481;
    *(uint64_t*)0x7fff001feec0 = v6713;

    // 0x180ffdd99: movzx edx, al
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x180ffddc2: mov qword ptr [r9 + 0x158], r13
    *(uint64_t*)0x7fff001fef98 = v6840;

    // 0x180ffddc9: mov qword ptr [r9 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v6832;

    // 0x180ffde2c: mov qword ptr [r9 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
    *(uint64_t*)0x7fff001fefb0 = v6974;

    // 0x180ffdebc: mov qword ptr [r9 + 0x178], r10
    *(uint8_t*)0x7fff001fefbf = t491;
    *(uint8_t*)0x7fff001fefbe = t492;
    *(uint8_t*)0x7fff001fefbd = t493;
    *(uint8_t*)0x7fff001fefbc = t494;
    *(uint8_t*)0x7fff001fefbb = t495;
    *(uint8_t*)0x7fff001fefba = t496;
    *(uint8_t*)0x7fff001fefb9 = t497;
    *(uint64_t*)0x7fff001fefb8 = v7051;

    // 0x180ffdf14: mov qword ptr [r9 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t498;
    *(uint8_t*)0x7fff001fefe6 = t499;
    *(uint8_t*)0x7fff001fefe5 = t500;
    *(uint8_t*)0x7fff001fefe4 = t501;
    *(uint8_t*)0x7fff001fefe3 = t502;
    *(uint8_t*)0x7fff001fefe2 = t503;
    *(uint8_t*)0x7fff001fefe1 = t504;
    *(uint64_t*)0x7fff001fefe0 = v7256;

    // 0x180ffdf1b: mov qword ptr [r9 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t505;
    *(uint8_t*)0x7fff001fefde = t506;
    *(uint8_t*)0x7fff001fefdd = t507;
    *(uint8_t*)0x7fff001fefdc = t508;
    *(uint8_t*)0x7fff001fefdb = t509;
    *(uint8_t*)0x7fff001fefda = t510;
    *(uint8_t*)0x7fff001fefd9 = t511;
    *(uint64_t*)0x7fff001fefd8 = v7248;

    // 0x180ffdfca: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t512;
    *(uint8_t*)0x7fff001fefee = t513;
    *(uint8_t*)0x7fff001fefed = t514;
    *(uint8_t*)0x7fff001fefec = t515;
    *(uint8_t*)0x7fff001fefeb = t516;
    *(uint8_t*)0x7fff001fefea = t517;
    *(uint8_t*)0x7fff001fefe9 = t518;
    *(uint64_t*)0x7fff001fefe8 = v7476;

    // 0x180ffdfde: mov qword ptr [r12 + 0x1b8], rdx
    *(uint64_t*)0x7fff001feff8 = v7382;

    // 0x1803c1b4a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x1803c1b4f;

    // 0x1803c1b57: call 0x1801421f6
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x1803c1b5c;

    // 0x1801421f6: push r15
    *(uint8_t*)0x7fff001feff7 = t519;
    *(uint8_t*)0x7fff001feff6 = t520;
    *(uint8_t*)0x7fff001feff5 = t521;
    *(uint8_t*)0x7fff001feff4 = t522;
    *(uint8_t*)0x7fff001feff3 = t523;
    *(uint8_t*)0x7fff001feff2 = t524;
    *(uint8_t*)0x7fff001feff1 = t525;
    *(uint64_t*)0x7fff001feff0 = v7775;

    // 0x1801421f8: push r14
    *(uint8_t*)0x7fff001fefef = t526;
    *(uint8_t*)0x7fff001fefee = t527;
    *(uint8_t*)0x7fff001fefed = t528;
    *(uint8_t*)0x7fff001fefec = t529;
    *(uint8_t*)0x7fff001fefeb = t530;
    *(uint8_t*)0x7fff001fefea = t531;
    *(uint8_t*)0x7fff001fefe9 = t532;
    *(uint64_t*)0x7fff001fefe8 = v7779;

    // 0x1801421fa: push r13
    *(uint8_t*)0x7fff001fefe7 = t533;
    *(uint8_t*)0x7fff001fefe6 = t534;
    *(uint8_t*)0x7fff001fefe5 = t535;
    *(uint8_t*)0x7fff001fefe4 = t536;
    *(uint8_t*)0x7fff001fefe3 = t537;
    *(uint8_t*)0x7fff001fefe2 = t538;
    *(uint8_t*)0x7fff001fefe1 = t539;
    *(uint64_t*)0x7fff001fefe0 = v7799;

    // 0x1801421fc: push r12
    *(uint64_t*)0x7fff001fefd8 = v7789;

    // 0x1801421fe: push rsi
    *(uint8_t*)0x7fff001fefd7 = t540;
    *(uint8_t*)0x7fff001fefd6 = t541;
    *(uint8_t*)0x7fff001fefd5 = t542;
    *(uint8_t*)0x7fff001fefd4 = t543;
    *(uint8_t*)0x7fff001fefd3 = t544;
    *(uint8_t*)0x7fff001fefd2 = t545;
    *(uint8_t*)0x7fff001fefd1 = t546;
    *(uint64_t*)0x7fff001fefd0 = v7795;

    // 0x1801421ff: push rdi
    *(uint8_t*)0x7fff001fefcf = t547;
    *(uint8_t*)0x7fff001fefce = t548;
    *(uint8_t*)0x7fff001fefcd = t549;
    *(uint8_t*)0x7fff001fefcc = t550;
    *(uint8_t*)0x7fff001fefcb = t551;
    *(uint8_t*)0x7fff001fefca = t552;
    *(uint8_t*)0x7fff001fefc9 = t553;
    *(uint64_t*)0x7fff001fefc8 = v7753;

    // 0x180142200: push rbx
    *(uint8_t*)0x7fff001fefc7 = t554;
    *(uint8_t*)0x7fff001fefc6 = t555;
    *(uint8_t*)0x7fff001fefc5 = t556;
    *(uint8_t*)0x7fff001fefc4 = t557;
    *(uint8_t*)0x7fff001fefc3 = t558;
    *(uint8_t*)0x7fff001fefc2 = t559;
    *(uint8_t*)0x7fff001fefc1 = t560;
    *(uint64_t*)0x7fff001fefc0 = v7787;

    // 0x180142245: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x180142288: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t561;
    *(uint8_t*)0x7fff001feff6 = t562;
    *(uint8_t*)0x7fff001feff5 = t563;
    *(uint8_t*)0x7fff001feff4 = t564;
    *(uint8_t*)0x7fff001feff3 = t565;
    *(uint8_t*)0x7fff001feff2 = t566;
    *(uint8_t*)0x7fff001feff1 = t567;
    *(uint64_t*)0x7fff001feff0 = v8102;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t568;
    *(uint8_t*)0x7fff001fefee = t569;
    *(uint8_t*)0x7fff001fefed = t570;
    *(uint8_t*)0x7fff001fefec = t571;
    *(uint8_t*)0x7fff001fefeb = t572;
    *(uint8_t*)0x7fff001fefea = t573;
    *(uint8_t*)0x7fff001fefe9 = t574;
    *(uint64_t*)0x7fff001fefe8 = v8099;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t575;
    *(uint8_t*)0x7fff001fefe6 = t576;
    *(uint8_t*)0x7fff001fefe5 = t577;
    *(uint8_t*)0x7fff001fefe4 = t578;
    *(uint8_t*)0x7fff001fefe3 = t579;
    *(uint8_t*)0x7fff001fefe2 = t580;
    *(uint8_t*)0x7fff001fefe1 = t581;
    *(uint64_t*)0x7fff001fefe0 = v8096;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8093;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t582;
    *(uint8_t*)0x7fff001fefd6 = t583;
    *(uint8_t*)0x7fff001fefd5 = t584;
    *(uint8_t*)0x7fff001fefd4 = t585;
    *(uint8_t*)0x7fff001fefd3 = t586;
    *(uint8_t*)0x7fff001fefd2 = t587;
    *(uint8_t*)0x7fff001fefd1 = t588;
    *(uint64_t*)0x7fff001fefd0 = v8090;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t589;
    *(uint8_t*)0x7fff001fefce = t590;
    *(uint8_t*)0x7fff001fefcd = t591;
    *(uint8_t*)0x7fff001fefcc = t592;
    *(uint8_t*)0x7fff001fefcb = t593;
    *(uint8_t*)0x7fff001fefca = t594;
    *(uint8_t*)0x7fff001fefc9 = t595;
    *(uint64_t*)0x7fff001fefc8 = v8087;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t596;
    *(uint8_t*)0x7fff001fefc6 = t597;
    *(uint8_t*)0x7fff001fefc5 = t598;
    *(uint8_t*)0x7fff001fefc4 = t599;
    *(uint8_t*)0x7fff001fefc3 = t600;
    *(uint8_t*)0x7fff001fefc2 = t601;
    *(uint8_t*)0x7fff001fefc1 = t602;
    *(uint64_t*)0x7fff001fefc0 = v8084;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8265;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef8f = t604;
    *(uint8_t*)0x7fff001fef8e = t605;
    *(uint8_t*)0x7fff001fef8d = t606;
    *(uint8_t*)0x7fff001fef8c = t607;
    *(uint8_t*)0x7fff001fef8b = t608;
    *(uint8_t*)0x7fff001fef8a = t609;
    *(uint8_t*)0x7fff001fef89 = t610;
    *(uint64_t*)0x7fff001fef88 = v8200;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8317;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t611;
```
