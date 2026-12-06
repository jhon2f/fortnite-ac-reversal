# Devirtualized pseudocode — chain bdll_1803b6b63

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b6b63` |
| seed | `0x90ba2427a7f6c855` |
| insns_emulated | `978` |
| expected_insns | `5787` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x18040662d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18040662d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 845 |
| raw mem_writes | 1308 |
| stmts after lifting | 2153 |
| constant-only writes before fold | 1293 |
| constant-only writes after fold  | 1293 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 687 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x165fd8b82be8fadf
   rcx = 0x18040661c
   rdx = 0x92cf1a8880cfe080
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x18040662d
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
   t81 = (v5399 - v5342)
   t82 = (v5415 + v5407)
   t83 = (v5427 * v5425)
   t84 = (v5448 + v5356)
   t85 = (v5450 + v5330)
   t86 = (v5342 + v5460)
   t87 = (v5312 - v5620)
   t88 = (v5635 + v5627)
   t89 = (v5651 + v5348)
   t90 = (v5658 - v5620)
   t91 = (v5666 - v5645)
   t92 = (v5682 + v5674)
   t93 = (v5620 + v5458)
   t94 = (v5692 + v5645)
   t95 = (v5780 ^ v5778)
   t96 = (v5782 * v5778)
   t97 = (v5793 >> 0x3c)
   t98 = (v5802 >> 0x20)
   t99 = (v5804 >> (zext<64>(extract<7:0>(v5795)) & 0x3f))
  t100 = (v5811 ^ v5789)
  t101 = (v5831 * v5778)
  t102 = (v5838 ^ v3070)
  t103 = (v5920 + v5842)
  t104 = (v5922 * v5425)
  t105 = (v5956 - v5930)
  t106 = (v5966 + v5930)
  t107 = (v5978 - v5970)
  t108 = (v5988 + v5980)
  t109 = concat(extract<63:8>(v5980), 0x0)
  t110 = (v6113 - v6038)
  t111 = (v6127 - v6038)
  t112 = (v6129 - v6123)
  t113 = (v6147 ^ v6145)
  t114 = (v6149 * v6145)
  t115 = (v6160 >> 0x3c)
  t116 = (v6169 >> 0x20)
  t117 = (v6171 >> (zext<64>(extract<7:0>(v6162)) & 0x3f))
  t118 = (v6185 + v6137)
  t119 = (v6178 ^ v6156)
  t120 = (v6195 * v6145)
  t121 = (v6202 ^ v4110)
  t122 = (v6217 + v6038)
  t123 = (v6206 - v6038)
  t124 = (v6227 - v6123)
  t125 = (v6251 - v6219)
  t126 = (v6275 + v6267)
  t127 = (v6219 + v4503)
  t128 = (v6301 + v6293)
  t129 = (v6364 + v4593)
  t130 = (v6379 - v6371)
  t131 = (v6389 + v6381)
  t132 = (v6443 - v6371)
  t133 = (v6450 - v6437)
  t134 = (v6466 + v6458)
  t135 = (v6391 - v6437)
  t136 = (v6437 + v6371)
  t137 = (v6512 + v6504)
  t138 = (v6547 - v6554)
  t139 = (v6564 + v6556)
  t140 = (v6578 * v6554)
  t141 = (v6580 - v6574)
  t142 = (v6596 + v6554)
  t143 = -(v6596)
  t144 = (v6614 - v6554)
  t145 = (v6633 + v6616)
  t146 = (v6641 - v6651)
  t147 = (v6663 + v6655)
  t148 = (v6604 + v6651)
  t149 = (v6606 - v6651)
  t150 = concat(0xccb19b87be3779, ((v4297 == 1) ? 0x1 : 0x0))
  t151 = concat(0xccb19b87be3779, (((v4297 == 1) ? 0x1 : 0x0) & ((v4140 == 1) ? 0x1 : 0x0)))
  t152 = concat(0xccb19b87be3779, ((((v4297 == 1) ? 0x1 : 0x0) & ((v4140 == 1) ? 0x1 : 0x0)) & ((v4225 == 1) ? 0x1 : 0x0)))
  t153 = zext<?>(v6791)
  t154 = -(v6872)
  t155 = (v6874 - v5330)
  t156 = (v6882 + v6890)
  t157 = (v6900 + v5177)
  t158 = (v6902 - v6910)
  t159 = (v6924 + v6916)
  t160 = (v6910 + v5460)
  t161 = (v6872 - v7002)
  t162 = (v7018 + v7010)
  t163 = (v7043 + v7037)
  t164 = (v7085 * v7119)
  t165 = (v7065 - v7121)
  t166 = (v7075 - (v7133 + zext<?>(v7127)))
  t167 = (v7154 + v7125)
  t168 = ((v7164 + v7135) + zext<?>(v7158))
  t169 = (v7121 + v7061)
  t170 = (v7133 + zext<?>(v7192))
  t171 = (v7135 + zext<?>(v7208))
  t172 = (v7214 - zext<?>(v7224))
  t173 = (v7244 + v7190)
  t174 = ((v7240 + v7198) + zext<?>(v7250))
  t175 = (v7306 + v5842)
  t176 = (v7314 * v7119)
  t177 = (v7330 - v7338)
  t178 = (v7352 + v7344)
  t179 = (v7061 + v7338)
  t180 = (v7296 - v7338)
  t181 = (v7398 + v7378)
  t182 = (v7370 + v6095)
  t183 = (v7422 + v7440)
  t184 = (v7430 - v7440)
  t185 = (v7460 + v7452)
  t186 = (v7517 * v7342)
  t187 = (v7523 * v7342)
  t188 = (v7529 + v7525)
  t189 = (v7525 - v7539)
  t190 = (v7551 + v7543)
  t191 = (v7573 + v7565)
  t192 = (v7565 - v7583)
  t193 = (v7595 + v7587)
  t194 = (v7617 + v7609)
  t195 = (v7639 + v7631)
  t196 = (v7519 + v7288)
  t197 = (v7653 + v7539)
  t198 = (v7669 + v7583)
  t199 = (v7709 + v7701)
  t200 = (v7711 + v6317)
  t201 = zext<?>(v7741)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2247)
  t259 = extract<55:48>(v2247)
  t260 = extract<47:40>(v2247)
  t261 = extract<39:32>(v2247)
  t262 = extract<31:24>(v2247)
  t263 = extract<23:16>(v2247)
  t264 = extract<15:8>(v2247)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2828)
  t287 = extract<55:48>(v2828)
  t288 = extract<47:40>(v2828)
  t289 = extract<39:32>(v2828)
  t290 = extract<31:24>(v2828)
  t291 = extract<23:16>(v2828)
  t292 = extract<15:8>(v2828)
  t293 = extract<63:56>(v3070)
  t294 = extract<55:48>(v3070)
  t295 = extract<47:40>(v3070)
  t296 = extract<39:32>(v3070)
  t297 = extract<31:24>(v3070)
  t298 = extract<23:16>(v3070)
  t299 = extract<15:8>(v3070)
  t300 = (v3272 - v3279)
  t301 = (extract<31:0>(v3291) & extract<31:0>(v3219))
  t302 = extract<63:56>(v3294)
  t303 = extract<55:48>(v3294)
  t304 = extract<47:40>(v3294)
  t305 = extract<39:32>(v3294)
  t306 = extract<31:24>(v3293)
  t307 = extract<23:16>(v3293)
  t308 = extract<15:8>(v3293)
  t309 = (v4125 - v4132)
  t310 = ((v4140 == 1) ? 0x1 : 0x0)
  t311 = extract<63:56>(v4010)
  t312 = extract<55:48>(v4010)
  t313 = extract<47:40>(v4010)
  t314 = extract<39:32>(v4010)
  t315 = extract<31:24>(v4010)
  t316 = extract<23:16>(v4010)
  t317 = extract<15:8>(v4010)
  t318 = (v4210 - v4217)
  t319 = ((v4225 == 1) ? 0x1 : 0x0)
  t320 = (v4282 - v4289)
  t321 = ((v4297 == 1) ? 0x1 : 0x0)
  t322 = ((((v4225 == 1) ? 0x1 : 0x0) & ((v4140 == 1) ? 0x1 : 0x0)) & ((v4297 == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v4375)
  t324 = extract<63:56>(v4486)
  t325 = extract<55:48>(v4486)
  t326 = extract<47:40>(v4486)
  t327 = extract<39:32>(v4486)
  t328 = extract<31:24>(v4486)
  t329 = extract<23:16>(v4486)
  t330 = extract<15:8>(v4486)
  t331 = extract<63:56>(v4531)
  t332 = extract<55:48>(v4531)
  t333 = extract<47:40>(v4531)
  t334 = extract<39:32>(v4531)
  t335 = extract<31:24>(v4531)
  t336 = extract<23:16>(v4531)
  t337 = extract<15:8>(v4531)
  t338 = extract<63:56>(v4544)
  t339 = extract<55:48>(v4544)
  t340 = extract<47:40>(v4544)
  t341 = extract<39:32>(v4544)
  t342 = extract<31:24>(v4544)
  t343 = extract<23:16>(v4544)
  t344 = extract<15:8>(v4544)
  t345 = extract<63:56>(v4593)
  t346 = extract<55:48>(v4593)
  t347 = extract<47:40>(v4593)
  t348 = extract<39:32>(v4593)
  t349 = extract<31:24>(v4593)
  t350 = extract<23:16>(v4593)
  t351 = extract<15:8>(v4593)
  t352 = extract<63:56>(v4557)
  t353 = extract<55:48>(v4557)
  t354 = extract<47:40>(v4557)
  t355 = extract<39:32>(v4557)
  t356 = extract<31:24>(v4557)
  t357 = extract<23:16>(v4557)
  t358 = extract<15:8>(v4557)
  t359 = extract<63:56>(v4559)
  t360 = extract<55:48>(v4559)
  t361 = extract<47:40>(v4559)
  t362 = extract<39:32>(v4559)
  t363 = extract<31:24>(v4559)
  t364 = extract<23:16>(v4559)
  t365 = extract<15:8>(v4559)
  t366 = extract<63:56>(v4565)
  t367 = extract<55:48>(v4565)
  t368 = extract<47:40>(v4565)
  t369 = extract<39:32>(v4565)
  t370 = extract<31:24>(v4565)
  t371 = extract<23:16>(v4565)
  t372 = extract<15:8>(v4565)
  t373 = extract<63:56>(v4859)
  t374 = extract<55:48>(v4859)
  t375 = extract<47:40>(v4859)
  t376 = extract<39:32>(v4859)
  t377 = extract<31:24>(v4859)
  t378 = extract<23:16>(v4859)
  t379 = extract<15:8>(v4859)
  t380 = extract<63:56>(v4516)
  t381 = extract<55:48>(v4516)
  t382 = extract<47:40>(v4516)
  t383 = extract<39:32>(v4516)
  t384 = extract<31:24>(v4516)
  t385 = extract<23:16>(v4516)
  t386 = extract<15:8>(v4516)
  t387 = extract<63:56>(v4561)
  t388 = extract<55:48>(v4561)
  t389 = extract<47:40>(v4561)
  t390 = extract<39:32>(v4561)
  t391 = extract<31:24>(v4561)
  t392 = extract<23:16>(v4561)
  t393 = extract<15:8>(v4561)
  t394 = extract<63:56>(v5369)
  t395 = extract<55:48>(v5369)
  t396 = extract<47:40>(v5369)
  t397 = extract<39:32>(v5369)
  t398 = extract<31:24>(v5369)
  t399 = extract<23:16>(v5369)
  t400 = extract<15:8>(v5369)
  t401 = extract<63:56>(v5429)
  t402 = extract<55:48>(v5429)
  t403 = extract<47:40>(v5429)
  t404 = extract<39:32>(v5429)
  t405 = extract<31:24>(v5429)
  t406 = extract<23:16>(v5429)
  t407 = extract<15:8>(v5429)
  t408 = extract<63:56>(v5460)
  t409 = extract<55:48>(v5460)
  t410 = extract<47:40>(v5460)
  t411 = extract<39:32>(v5460)
  t412 = extract<31:24>(v5460)
  t413 = extract<23:16>(v5460)
  t414 = extract<15:8>(v5460)
  t415 = extract<63:56>(v5842)
  t416 = extract<55:48>(v5842)
  t417 = extract<47:40>(v5842)
  t418 = extract<39:32>(v5842)
  t419 = extract<31:24>(v5842)
  t420 = extract<23:16>(v5842)
  t421 = extract<15:8>(v5842)
  t422 = extract<63:56>(v6317)
  t423 = extract<55:48>(v6317)
  t424 = extract<47:40>(v6317)
  t425 = extract<39:32>(v6317)
  t426 = extract<31:24>(v6317)
  t427 = extract<23:16>(v6317)
  t428 = extract<15:8>(v6317)
  t429 = extract<63:56>(v6349)
  t430 = extract<55:48>(v6349)
  t431 = extract<47:40>(v6349)
  t432 = extract<39:32>(v6349)
  t433 = extract<31:24>(v6349)
  t434 = extract<23:16>(v6349)
  t435 = extract<15:8>(v6349)
  t436 = extract<63:56>(v6526)
  t437 = extract<55:48>(v6526)
  t438 = extract<47:40>(v6526)
  t439 = extract<39:32>(v6526)
  t440 = extract<31:24>(v6526)
  t441 = extract<23:16>(v6526)
  t442 = extract<15:8>(v6526)
  t443 = extract<63:56>(v6713)
  t444 = extract<55:48>(v6713)
  t445 = extract<47:40>(v6713)
  t446 = extract<39:32>(v6713)
  t447 = extract<31:24>(v6713)
  t448 = extract<23:16>(v6713)
  t449 = extract<15:8>(v6713)
  t450 = ((((v4297 == 1) ? 0x1 : 0x0) & ((v4140 == 1) ? 0x1 : 0x0)) & ((v4225 == 1) ? 0x1 : 0x0))
  t451 = zext<?>(v6790)
  t452 = extract<63:56>(v6974)
  t453 = extract<55:48>(v6974)
  t454 = extract<47:40>(v6974)
  t455 = extract<39:32>(v6974)
  t456 = extract<31:24>(v6974)
  t457 = extract<23:16>(v6974)
  t458 = extract<15:8>(v6974)
  t459 = extract<63:56>(v7051)
  t460 = extract<55:48>(v7051)
  t461 = extract<47:40>(v7051)
  t462 = extract<39:32>(v7051)
  t463 = extract<31:24>(v7051)
  t464 = extract<23:16>(v7051)
  t465 = extract<15:8>(v7051)
  t466 = extract<63:56>(v7256)
  t467 = extract<55:48>(v7256)
  t468 = extract<47:40>(v7256)
  t469 = extract<39:32>(v7256)
  t470 = extract<31:24>(v7256)
  t471 = extract<23:16>(v7256)
  t472 = extract<15:8>(v7256)
  t473 = extract<63:56>(v7248)
  t474 = extract<55:48>(v7248)
  t475 = extract<47:40>(v7248)
  t476 = extract<39:32>(v7248)
  t477 = extract<31:24>(v7248)
  t478 = extract<23:16>(v7248)
  t479 = extract<15:8>(v7248)
  t480 = extract<63:56>(v7476)
  t481 = extract<55:48>(v7476)
  t482 = extract<47:40>(v7476)
  t483 = extract<39:32>(v7476)
  t484 = extract<31:24>(v7476)
  t485 = extract<23:16>(v7476)
  t486 = extract<15:8>(v7476)
  t487 = concat(v7265, v7266, v7267, v7268, v7269, v7270, v7271, v7272, v7276, v7277, v7278, v7279, v7280, v7281, v7282, v7283)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18157c3ed: mov rax, qword ptr [r12]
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
    r15 = v4412;

    // 0x180ffd5a1: or rsi, rax
    rsi = v4354;

    // 0x180ffd5a4: or rsi, r15
    rsi = v4448;

    // 0x180ffd5b1: imul rax, rsi
    rax = v4462;

    // 0x180ffd5c2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2813;

    // 0x180ffd5c9: movups xmm2, xmmword ptr [rdi + 0x58]
    zmm2 = 0x0;

    // 0x180ffd5d1: movups xmm3, xmmword ptr [rdi + 0x128]
    zmm3 = 0x0;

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

    // 0x180ffd8de: imul rdx, rcx
    rdx = v5334;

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
    rax = t81;

    // 0x180ffd91c: add r8, rax
    r8 = t82;

    // 0x180ffd91f: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3294;

    // 0x180ffd926: mov rax, qword ptr [rbp - 0x28]
    rax = v4619;

    // 0x180ffd92a: imul rax, r14
    rax = t83;

    // 0x180ffd940: add rax, rdi
    rax = t84;

    // 0x180ffd943: mov r15, rdi
    r15 = v5356;

    // 0x180ffd946: add rax, r9
    rax = t85;

    // 0x180ffd94d: add rdx, rax
    rdx = t86;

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

    // 0x180ffd9af: punpcklqdq xmm1, xmm0
    zmm1 = 0x0;

    // 0x180ffd9c6: sub r10, rdx
    r10 = t87;

    // 0x180ffd9d3: add rax, r10
    rax = t88;

    // 0x180ffd9d6: imul rax, rcx
    rax = v5637;

    // 0x180ffd9e7: add rcx, rsi
    rcx = t89;

    // 0x180ffd9ea: sub rcx, rdx
    rcx = t90;

    // 0x180ffd9ed: sub rcx, rax
    rcx = t91;

    // 0x180ffd9fa: add rsi, rcx
    rsi = t92;

    // 0x180ffd9fd: add rdx, r15
    rdx = t93;

    // 0x180ffda00: add rdx, rax
    rdx = t94;

    // 0x180ffda07: add rdx, rsi
    rdx = v5700;

    // 0x180ffda45: add r8, rsi
    r8 = v5758;

    // 0x180ffda52: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2828;

    // 0x180ffda56: xor rsi, rax
    rsi = t95;

    // 0x180ffda59: imul rsi, rax
    rsi = t96;

    // 0x180ffda5d: mov rcx, rsi
    rcx = v5789;

    // 0x180ffda60: shr rcx, 0x3c
    rcx = t97;

    // 0x180ffda64: mov rdi, rsi
    rdi = v5789;

    // 0x180ffda67: shr rdi, 0x20
    rdi = t98;

    // 0x180ffda6b: shr rdi, cl
    rdi = t99;

    // 0x180ffda7c: xor rdi, rsi
    rdi = t100;

    // 0x180ffda7f: imul rdi, rax
    rdi = t101;

    // 0x180ffda83: xor rdi, qword ptr [rbp - 0x60]
    rdi = t102;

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
    rax = t103;

    // 0x180ffdad2: imul rax, r14
    rax = t104;

    // 0x180ffdaec: sub rcx, rax
    rcx = t105;

    // 0x180ffdaef: imul rcx, rdx
    rcx = v5958;

    // 0x180ffdaf3: add rcx, rax
    rcx = t106;

    // 0x180ffdaf6: mov rdx, r15
    rdx = v5913;

    // 0x180ffdaf9: sub rdx, rcx
    rdx = t107;

    // 0x180ffdb06: add rax, rdx
    rax = t108;

    // 0x180ffdb09: mov dl, byte ptr [rbp - 1]
    rdx = t109;

    // 0x180ffdb0c: and dl, byte ptr [rbp - 0xc0]
    rdx = t109;

    // 0x180ffdb12: and dl, dil
    rdx = t109;

    // 0x180ffdb23: add rax, rcx
    rax = v5970;

    // 0x180ffdb30: xor r10, rdx
    r10 = v6046;

    // 0x180ffdb37: mov rcx, r10
    rcx = v6055;

    // 0x180ffdb3e: mov rsi, r10
    rsi = v6055;

    // 0x180ffdb64: sub r14, rax
    r14 = t110;

    // 0x180ffdb67: imul r14, qword ptr [rbp - 0x40]
    r14 = v6115;

    // 0x180ffdb6c: mov rdx, rsi
    rdx = v6095;

    // 0x180ffdb6f: sub rdx, rax
    rdx = t111;

    // 0x180ffdb72: sub rdx, r14
    rdx = t112;

    // 0x180ffdb7f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4010;

    // 0x180ffdb86: xor rsi, r11
    rsi = t113;

    // 0x180ffdb89: imul rsi, r11
    rsi = t114;

    // 0x180ffdb8d: mov rcx, rsi
    rcx = v6156;

    // 0x180ffdb90: shr rcx, 0x3c
    rcx = t115;

    // 0x180ffdb94: mov r10, rsi
    r10 = v6156;

    // 0x180ffdb97: shr r10, 0x20
    r10 = t116;

    // 0x180ffdb9b: shr r10, cl
    r10 = t117;

    // 0x180ffdba8: add rcx, rdx
    rcx = t118;

    // 0x180ffdbab: xor r10, rsi
    r10 = t119;

    // 0x180ffdbae: imul r10, r11
    r10 = t120;

    // 0x180ffdbb2: xor r10, r13
    r10 = t121;

    // 0x180ffdbba: lea rdx, [r14 + rcx]
    rdx = v6123;

    // 0x180ffdbbe: add rdx, rax
    rdx = t122;

    // 0x180ffdbc1: sub r10, rax
    r10 = t123;

    // 0x180ffdbc4: sub r10, r14
    r10 = t124;

    // 0x180ffdbc7: sub r10, rcx
    r10 = v6235;

    // 0x180ffdbd4: sub rax, rdx
    rax = t125;

    // 0x180ffdbd7: mov r8, qword ptr [rbp - 0x90]
    r8 = v4327;

    // 0x180ffdbe2: sub r10, rax
    r10 = v6243;

    // 0x180ffdbef: add r11, r10
    r11 = t126;

    // 0x180ffdbf2: add rdx, qword ptr [rbp - 0xb8]
    rdx = t127;

    // 0x180ffdbf9: add rdx, rax
    rdx = v6285;

    // 0x180ffdc06: add rax, rdx
    rax = t128;

    // 0x180ffdc09: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4381;

    // 0x180ffdc14: add rax, r11
    rax = v6303;

    // 0x180ffdc1b: mov r9, qword ptr [rbp - 0x88]
    r9 = v2813;

    // 0x180ffdc25: mov rax, qword ptr [rbp - 0xf8]
    rax = v4486;

    // 0x180ffdc3d: add r13, qword ptr [rbp - 0x20]
    r13 = t129;

    // 0x180ffdc41: mov rax, qword ptr [rbp - 0x100]
    rax = v4531;

    // 0x180ffdc48: sub rax, r13
    rax = t130;

    // 0x180ffdc55: add rcx, rax
    rcx = t131;

    // 0x180ffdc69: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6016;

    // 0x180ffdc6d: or r11, rsi
    r11 = v6419;

    // 0x180ffdc70: or r11, qword ptr [rbp - 0x118]
    r11 = v4430;

    // 0x180ffdc77: mov rdx, r11
    rdx = v6428;

    // 0x180ffdc7a: imul rdx, rcx
    rdx = v6391;

    // 0x180ffdc8b: sub r10, r13
    r10 = t132;

    // 0x180ffdc8e: sub r10, rdx
    r10 = t133;

    // 0x180ffdc9b: add rax, r10
    rax = t134;

    // 0x180ffdc9e: sub rcx, rdx
    rcx = t135;

    // 0x180ffdca1: add rdx, r13
    rdx = t136;

    // 0x180ffdca8: sub rcx, rax
    rcx = v6476;

    // 0x180ffdcab: add rdx, rax
    rdx = v6484;

    // 0x180ffdcb8: add rax, rdx
    rax = t137;

    // 0x180ffdcbf: add rax, rcx
    rax = v6514;

    // 0x180ffdcd3: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4544;

    // 0x180ffdcda: sub rax, rdx
    rax = t138;

    // 0x180ffdce7: add rcx, rax
    rcx = t139;

    // 0x180ffdcea: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6566;

    // 0x180ffdcf9: imul rax, rdx
    rax = t140;

    // 0x180ffdcfd: sub rax, rcx
    rax = t141;

    // 0x180ffdd04: add rax, rcx
    rax = v6574;

    // 0x180ffdd07: lea r13, [rax + rdx]
    r13 = t142;

    // 0x180ffdd0b: neg rax
    rax = t143;

    // 0x180ffdd0e: mov rcx, rax
    rcx = v6606;

    // 0x180ffdd11: sub rcx, rdx
    rcx = t144;

    // 0x180ffdd25: add rdx, rcx
    rdx = t145;

    // 0x180ffdd28: mov rcx, rax
    rcx = v6606;

    // 0x180ffdd2b: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v6649;

    // 0x180ffdd33: sub rdx, rcx
    rdx = t146;

    // 0x180ffdd40: add r10, rdx
    r10 = t147;

    // 0x180ffdd43: add r13, rcx
    r13 = t148;

    // 0x180ffdd46: sub rax, rcx
    rax = t149;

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
    rax = t150;

    // 0x180ffdd93: and al, byte ptr [rbp - 3]
    rax = t151;

    // 0x180ffdd96: and al, byte ptr [rbp - 4]
    rax = t152;

    // 0x180ffdd99: movzx edx, al
    rdx = t153;

    // 0x180ffdda9: or rdx, rax
    rdx = v6810;

    // 0x180ffddac: imul r13, rdx
    r13 = v6772;

    // 0x180ffddb0: imul rdx, rcx
    rdx = v6756;

    // 0x180ffddd0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3329;

    // 0x180ffddd7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4593;

    // 0x180ffdddb: sub rcx, rsi
    rcx = t154;

    // 0x180ffddde: sub rcx, qword ptr [rbp - 0xe8]
    rcx = t155;

    // 0x180ffddef: add rcx, rdx
    rcx = t156;

    // 0x180ffddf2: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5369;

    // 0x180ffddf9: add rbx, qword ptr [rbp - 0x50]
    rbx = t157;

    // 0x180ffddfd: imul r11, rcx
    r11 = v6892;

    // 0x180ffde01: mov rdx, rcx
    rdx = v6892;

    // 0x180ffde04: sub rbx, r11
    rbx = t158;

    // 0x180ffde11: add rcx, rbx
    rcx = t159;

    // 0x180ffde17: add r11, qword ptr [rbp - 0x38]
    r11 = t160;

    // 0x180ffde1f: sub rdx, rcx
    rdx = v6934;

    // 0x180ffde22: add r11, rcx
    r11 = v6942;

    // 0x180ffde29: add r11, rdx
    r11 = v6962;

    // 0x180ffde44: sub rsi, rcx
    rsi = t161;

    // 0x180ffde51: add rdx, rsi
    rdx = t162;

    // 0x180ffde54: or rax, rdi
    rax = v6810;

    // 0x180ffde57: mov r14, rdi
    r14 = v6311;

    // 0x180ffde5a: imul rax, rdx
    rax = v7020;

    // 0x180ffde6b: add r10, rax
    r10 = t163;

    // 0x180ffde6e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4632;

    // 0x180ffde77: mov rdi, rax
    rdi = v7061;

    // 0x180ffde9e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3635;

    // 0x180ffdea7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3294;

    // 0x180ffdeae: imul rdx, r11
    rdx = t164;

    // 0x180ffdeb2: sub rdi, rdx
    rdi = t165;

    // 0x180ffdeb5: mov r13, qword ptr [rbp - 0x28]
    r13 = v5429;

    // 0x180ffdeb9: sbb rsi, r13
    rsi = t166;

    // 0x180ffdecd: add rcx, rdi
    rcx = t167;

    // 0x180ffdeda: adc r10, rsi
    r10 = t168;

    // 0x180ffdee5: add rdx, rax
    rdx = t169;

    // 0x180ffdee8: add rdx, rcx
    rdx = v7182;

    // 0x180ffdeeb: adc r13, r10
    r13 = t170;

    // 0x180ffdeee: add rdi, qword ptr [rbp - 0x138]
    rdi = v7125;

    // 0x180ffdef5: adc rsi, 0
    rsi = t171;

    // 0x180ffdef9: sub rdi, rcx
    rdi = v7206;

    // 0x180ffdefc: sbb rsi, r10
    rsi = t172;

    // 0x180ffdeff: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4412;

    // 0x180ffdf06: imul rsi, rcx
    rsi = v7230;

    // 0x180ffdf0a: imul rdi, rcx
    rdi = v7222;

    // 0x180ffdf0e: add rdi, rdx
    rdi = t173;

    // 0x180ffdf11: adc rsi, r13
    rsi = t174;

    // 0x180ffdf22: mov r12, r9
    r12 = v6336;

    // 0x180ffdf25: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4518;

    // 0x180ffdf2c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4503;

    // 0x180ffdf37: mov rdi, r9
    rdi = v7292;

    // 0x180ffdf4a: add rcx, qword ptr [rbp - 0xd0]
    rcx = t175;

    // 0x180ffdf57: imul rcx, r11
    rcx = t176;

    // 0x180ffdf5b: mov r10, r11
    r10 = v7119;

    // 0x180ffdf5e: sub rdx, rcx
    rdx = t177;

    // 0x180ffdf6b: add rsi, rdx
    rsi = t178;

    // 0x180ffdf6e: add rax, rcx
    rax = t179;

    // 0x180ffdf71: sub rdi, rcx
    rdi = t180;

    // 0x180ffdf89: mov r15, qword ptr [rbp - 0x10]
    r15 = v6016;

    // 0x180ffdf91: mov r9, rdi
    r9 = v7370;

    // 0x180ffdf94: sub r9, rsi
    r9 = v7396;

    // 0x180ffdf97: add r9, rcx
    r9 = t181;

    // 0x180ffdf9a: add rdi, qword ptr [rbp - 0x58]
    rdi = t182;

    // 0x180ffdf9e: add rax, rsi
    rax = v7362;

    // 0x180ffdfa1: sub rdi, rsi
    rdi = v7414;

    // 0x180ffdfa4: mov r11, qword ptr [rbp - 0x40]
    r11 = v4399;

    // 0x180ffdfa8: imul r9, r11
    r9 = v7406;

    // 0x180ffdfac: add rax, r9
    rax = t183;

    // 0x180ffdfaf: sub rdi, r9
    rdi = t184;

    // 0x180ffdfbc: add rcx, rdi
    rcx = t185;

    // 0x180ffdfbf: mov r9, qword ptr [rbp - 0x48]
    r9 = v4309;

    // 0x180ffdfc7: add rcx, rax
    rcx = v7444;

    // 0x180ffdff0: imul rax, r10
    rax = t186;

    // 0x180ffdffe: imul rsi, r10
    rsi = t187;

    // 0x180ffe00c: add rdx, rsi
    rdx = t188;

    // 0x180ffe00f: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7531;

    // 0x180ffe014: sub rsi, rdx
    rsi = t189;

    // 0x180ffe021: add rdi, rsi
    rdi = t190;

    // 0x180ffe024: imul rdi, r15
    rdi = 0x0;

    // 0x180ffe028: sub rsi, rdi
    rsi = v7543;

    // 0x180ffe035: add r8, rsi
    r8 = t191;

    // 0x180ffe038: imul r8, r11
    r8 = v7575;

    // 0x180ffe03c: sub rsi, r8
    rsi = t192;

    // 0x180ffe049: add rcx, rsi
    rcx = t193;

    // 0x180ffe050: sub rsi, rcx
    rsi = v7587;

    // 0x180ffe05d: add r9, rsi
    r9 = t194;

    // 0x180ffe060: imul r9, qword ptr [rbp - 0x90]
    r9 = 0x0;

    // 0x180ffe068: sub rsi, r9
    rsi = v7609;

    // 0x180ffe075: add r10, rsi
    r10 = t195;

    // 0x180ffe078: imul r10, r14
    r10 = 0x0;

    // 0x180ffe07c: add rax, rbx
    rax = t196;

    // 0x180ffe07f: add rax, rdx
    rax = t197;

    // 0x180ffe082: add rax, rdi
    rax = v7661;

    // 0x180ffe085: add rax, r8
    rax = t198;

    // 0x180ffe088: add rax, rcx
    rax = v7677;

    // 0x180ffe08b: add rax, r9
    rax = v7685;

    // 0x180ffe08e: add rax, r10
    rax = v7693;

    // 0x180ffe09b: add rcx, rax
    rcx = t199;

    // 0x180ffe09e: add rcx, qword ptr [rbp - 0x60]
    rcx = t200;

    // 0x180ffe0a9: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x18040661c: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v7476;

    // 0x180406624: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t201;

    // 0x1803b6b6b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x1803b6b70;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee7f = t209;
    *(uint8_t*)0x7fff001fee7e = t210;
    *(uint8_t*)0x7fff001fee7d = t211;
    *(uint8_t*)0x7fff001fee7c = t212;
    *(uint8_t*)0x7fff001fee7b = t213;
    *(uint8_t*)0x7fff001fee7a = t214;
    *(uint8_t*)0x7fff001fee79 = t215;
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
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001feebf = t223;
    *(uint8_t*)0x7fff001feebe = t224;
    *(uint8_t*)0x7fff001feebd = t225;
    *(uint8_t*)0x7fff001feebc = t226;
    *(uint8_t*)0x7fff001feebb = t227;
    *(uint8_t*)0x7fff001feeba = t228;
    *(uint8_t*)0x7fff001feeb9 = t229;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t230;
    *(uint8_t*)0x7fff001feec6 = t231;
    *(uint8_t*)0x7fff001feec5 = t232;
    *(uint8_t*)0x7fff001feec4 = t233;
    *(uint8_t*)0x7fff001feec3 = t234;
    *(uint8_t*)0x7fff001feec2 = t235;
    *(uint8_t*)0x7fff001feec1 = t236;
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
    *(uint8_t*)0x7fff001feee7 = t237;
    *(uint8_t*)0x7fff001feee6 = t238;
    *(uint8_t*)0x7fff001feee5 = t239;
    *(uint8_t*)0x7fff001feee4 = t240;
    *(uint8_t*)0x7fff001feee3 = t241;
    *(uint8_t*)0x7fff001feee2 = t242;
    *(uint8_t*)0x7fff001feee1 = t243;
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
    *(uint8_t*)0x7fff001feeff = t244;
    *(uint8_t*)0x7fff001feefe = t245;
    *(uint8_t*)0x7fff001feefd = t246;
    *(uint8_t*)0x7fff001feefc = t247;
    *(uint8_t*)0x7fff001feefb = t248;
    *(uint8_t*)0x7fff001feefa = t249;
    *(uint8_t*)0x7fff001feef9 = t250;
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
    *(uint8_t*)0x7fff001fef0f = t251;
    *(uint8_t*)0x7fff001fef0e = t252;
    *(uint8_t*)0x7fff001fef0d = t253;
    *(uint8_t*)0x7fff001fef0c = t254;
    *(uint8_t*)0x7fff001fef0b = t255;
    *(uint8_t*)0x7fff001fef0a = t256;
    *(uint8_t*)0x7fff001fef09 = t257;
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
    *(uint8_t*)0x7fff001fef37 = t258;
    *(uint8_t*)0x7fff001fef36 = t259;
    *(uint8_t*)0x7fff001fef35 = t260;
    *(uint8_t*)0x7fff001fef34 = t261;
    *(uint8_t*)0x7fff001fef33 = t262;
    *(uint8_t*)0x7fff001fef32 = t263;
    *(uint8_t*)0x7fff001fef31 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef7f = t272;
    *(uint8_t*)0x7fff001fef7e = t273;
    *(uint8_t*)0x7fff001fef7d = t274;
    *(uint8_t*)0x7fff001fef7c = t275;
    *(uint8_t*)0x7fff001fef7b = t276;
    *(uint8_t*)0x7fff001fef7a = t277;
    *(uint8_t*)0x7fff001fef79 = t278;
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
    *(uint8_t*)0x7fff001fefbf = t279;
    *(uint8_t*)0x7fff001fefbe = t280;
    *(uint8_t*)0x7fff001fefbd = t281;
    *(uint8_t*)0x7fff001fefbc = t282;
    *(uint8_t*)0x7fff001fefbb = t283;
    *(uint8_t*)0x7fff001fefba = t284;
    *(uint8_t*)0x7fff001fefb9 = t285;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b6b7a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18157c3fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18157c409: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xf1f4ab348e841133364b87753f735078;

    // 0x18157c41f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180ffd041: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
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
    *(bytes<0>*)<sym> = 0xfa108f0539a3b55b;

    // 0x180ffd078: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x180ffd088: cmp r12, rax
    *(bytes<0>*)<sym> = 0x81447e58297c6630;

    // 0x180ffd08e: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x180ffd09b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6bce02468f966ab4;

    // 0x180ffd0ae: cmp r12, rax
    *(bytes<0>*)<sym> = 0x81447e58297c662f;

    // 0x180ffd0b4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2903;

    // 0x180ffd0c5: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfa108f0539a3b55c;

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
    *(uint8_t*)0x7fff001fee1f = t286;
    *(uint8_t*)0x7fff001fee1e = t287;
    *(uint8_t*)0x7fff001fee1d = t288;
    *(uint8_t*)0x7fff001fee1c = t289;
    *(uint8_t*)0x7fff001fee1b = t290;
    *(uint8_t*)0x7fff001fee1a = t291;
    *(uint8_t*)0x7fff001fee19 = t292;
    *(uint64_t*)0x7fff001fee18 = v2828;

    // 0x180ffd18f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t293;
    *(uint8_t*)0x7fff001fedd6 = t294;
    *(uint8_t*)0x7fff001fedd5 = t295;
    *(uint8_t*)0x7fff001fedd4 = t296;
    *(uint8_t*)0x7fff001fedd3 = t297;
    *(uint8_t*)0x7fff001fedd2 = t298;
    *(uint8_t*)0x7fff001fedd1 = t299;
    *(uint64_t*)0x7fff001fedd0 = v3070;

    // 0x180ffd1a7: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3190;

    // 0x180ffd1ed: cmp r9, rax
    *(bytes<0>*)<sym> = t300;

    // 0x180ffd1f8: and eax, esi
    *(bytes<0>*)<sym> = t301;

    // 0x180ffd1fa: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t302;
    *(uint8_t*)0x7fff001fed96 = t303;
    *(uint8_t*)0x7fff001fed95 = t304;
    *(uint8_t*)0x7fff001fed94 = t305;
    *(uint8_t*)0x7fff001fed93 = t306;
    *(uint8_t*)0x7fff001fed92 = t307;
    *(uint8_t*)0x7fff001fed91 = t308;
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
    *(bytes<0>*)<sym> = t309;

    // 0x180ffd4b9: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t310;
    *(uint8_t*)0x7fff001fee2d = t310;

    // 0x180ffd4ca: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t311;
    *(uint8_t*)0x7fff001fed26 = t312;
    *(uint8_t*)0x7fff001fed25 = t313;
    *(uint8_t*)0x7fff001fed24 = t314;
    *(uint8_t*)0x7fff001fed23 = t315;
    *(uint8_t*)0x7fff001fed22 = t316;
    *(uint8_t*)0x7fff001fed21 = t317;
    *(uint64_t*)0x7fff001fed20 = v4010;

    // 0x180ffd4fd: cmp r11, rax
    *(bytes<0>*)<sym> = t318;

    // 0x180ffd504: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = t319;
    *(uint8_t*)0x7fff001fee2c = t319;

    // 0x180ffd53e: cmp r11, rax
    *(bytes<0>*)<sym> = t320;

    // 0x180ffd548: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = t321;
    *(uint8_t*)0x7fff001fee2e = t321;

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
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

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
    *(uint8_t*)0x7fff001fed3f = t324;
    *(uint8_t*)0x7fff001fed3e = t325;
    *(uint8_t*)0x7fff001fed3d = t326;
    *(uint8_t*)0x7fff001fed3c = t327;
    *(uint8_t*)0x7fff001fed3b = t328;
    *(uint8_t*)0x7fff001fed3a = t329;
    *(uint8_t*)0x7fff001fed39 = t330;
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
    *(uint8_t*)0x7fff001fed37 = t331;
    *(uint8_t*)0x7fff001fed36 = t332;
    *(uint8_t*)0x7fff001fed35 = t333;
    *(uint8_t*)0x7fff001fed34 = t334;
    *(uint8_t*)0x7fff001fed33 = t335;
    *(uint8_t*)0x7fff001fed32 = t336;
    *(uint8_t*)0x7fff001fed31 = t337;
    *(uint64_t*)0x7fff001fed30 = v4531;

    // 0x180ffd616: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t338;
    *(uint8_t*)0x7fff001fed16 = t339;
    *(uint8_t*)0x7fff001fed15 = t340;
    *(uint8_t*)0x7fff001fed14 = t341;
    *(uint8_t*)0x7fff001fed13 = t342;
    *(uint8_t*)0x7fff001fed12 = t343;
    *(uint8_t*)0x7fff001fed11 = t344;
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
    *(uint8_t*)0x7fff001fee17 = t345;
    *(uint8_t*)0x7fff001fee16 = t346;
    *(uint8_t*)0x7fff001fee15 = t347;
    *(uint8_t*)0x7fff001fee14 = t348;
    *(uint8_t*)0x7fff001fee13 = t349;
    *(uint8_t*)0x7fff001fee12 = t350;
    *(uint8_t*)0x7fff001fee11 = t351;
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
    *(uint8_t*)0x7fff001fed07 = 0x36;
    *(uint8_t*)0x7fff001fed06 = 0x4b;
    *(uint8_t*)0x7fff001fed05 = 0x87;
    *(uint8_t*)0x7fff001fed04 = 0x75;
    *(uint8_t*)0x7fff001fed03 = 0x3f;
    *(uint8_t*)0x7fff001fed02 = 0x73;
    *(uint8_t*)0x7fff001fed01 = 0x50;
    *(uint64_t*)0x7fff001fed00 = v4632;

    // 0x180ffd68b: mov qword ptr [rdx + r10], r11
    *(uint8_t*)0x7fff001fece7 = t345;
    *(uint8_t*)0x7fff001fece6 = t346;
    *(uint8_t*)0x7fff001fece5 = t347;
    *(uint8_t*)0x7fff001fece4 = t348;
    *(uint8_t*)0x7fff001fece3 = t349;
    *(uint8_t*)0x7fff001fece2 = t350;
    *(uint8_t*)0x7fff001fece1 = t351;
    *(uint64_t*)0x7fff001fece0 = v4593;

    // 0x180ffd6b0: mov qword ptr [r11 + r10], rax
    *(uint8_t*)0x7fff001fece7 = t352;
    *(uint8_t*)0x7fff001fece6 = t353;
    *(uint8_t*)0x7fff001fece5 = t354;
    *(uint8_t*)0x7fff001fece4 = t355;
    *(uint8_t*)0x7fff001fece3 = t356;
    *(uint8_t*)0x7fff001fece2 = t357;
    *(uint8_t*)0x7fff001fece1 = t358;
    *(uint64_t*)0x7fff001fece0 = v4557;

    // 0x180ffd6d5: mov qword ptr [rdx + r10], rbx
    *(uint8_t*)0x7fff001fece7 = t359;
    *(uint8_t*)0x7fff001fece6 = t360;
    *(uint8_t*)0x7fff001fece5 = t361;
    *(uint8_t*)0x7fff001fece4 = t362;
    *(uint8_t*)0x7fff001fece3 = t363;
    *(uint8_t*)0x7fff001fece2 = t364;
    *(uint8_t*)0x7fff001fece1 = t365;
    *(uint64_t*)0x7fff001fece0 = v4559;

    // 0x180ffd6fd: mov qword ptr [rdx + r10], r9
    *(uint8_t*)0x7fff001fece7 = t366;
    *(uint8_t*)0x7fff001fece6 = t367;
    *(uint8_t*)0x7fff001fece5 = t368;
    *(uint8_t*)0x7fff001fece4 = t369;
    *(uint8_t*)0x7fff001fece3 = t370;
    *(uint8_t*)0x7fff001fece2 = t371;
    *(uint8_t*)0x7fff001fece1 = t372;
    *(uint64_t*)0x7fff001fece0 = v4565;

    // 0x180ffd722: mov qword ptr [rdx + r10], rcx
    *(uint64_t*)0x7fff001fece0 = v4563;

    // 0x180ffd74b: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001fece7 = t373;
    *(uint8_t*)0x7fff001fece6 = t374;
    *(uint8_t*)0x7fff001fece5 = t375;
    *(uint8_t*)0x7fff001fece4 = t376;
    *(uint8_t*)0x7fff001fece3 = t377;
    *(uint8_t*)0x7fff001fece2 = t378;
    *(uint8_t*)0x7fff001fece1 = t379;
    *(uint64_t*)0x7fff001fece0 = v4859;

    // 0x180ffd770: mov qword ptr [rdx + r10], rsi
    *(uint8_t*)0x7fff001fece7 = t380;
    *(uint8_t*)0x7fff001fece6 = t381;
    *(uint8_t*)0x7fff001fece5 = t382;
    *(uint8_t*)0x7fff001fece4 = t383;
    *(uint8_t*)0x7fff001fece3 = t384;
    *(uint8_t*)0x7fff001fece2 = t385;
    *(uint8_t*)0x7fff001fece1 = t386;
    *(uint64_t*)0x7fff001fece0 = v4516;

    // 0x180ffd795: mov qword ptr [rdx + r10], r15
    *(uint8_t*)0x7fff001fece7 = t387;
    *(uint8_t*)0x7fff001fece6 = t388;
    *(uint8_t*)0x7fff001fece5 = t389;
    *(uint8_t*)0x7fff001fece4 = t390;
    *(uint8_t*)0x7fff001fece3 = t391;
    *(uint8_t*)0x7fff001fece2 = t392;
    *(uint8_t*)0x7fff001fece1 = t393;
    *(uint64_t*)0x7fff001fece0 = v4561;

    // 0x180ffd858: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xbf;
    *(uint8_t*)0x7fff001fede6 = 0x8e;
    *(uint8_t*)0x7fff001fede5 = 0x5b;
    *(uint8_t*)0x7fff001fede4 = 0x5f;
    *(uint8_t*)0x7fff001fede3 = 0x5b;
    *(uint8_t*)0x7fff001fede2 = 0xc7;
    *(uint8_t*)0x7fff001fede1 = 0xf1;
    *(uint64_t*)0x7fff001fede0 = v5177;

    // 0x180ffd870: mov qword ptr [r14 + r10], rcx
    *(uint64_t*)0x7fff001fece0 = v5167;

    // 0x180ffd8a6: mov qword ptr [rcx + r10], rax
    *(uint64_t*)0x7fff001fece0 = v5271;

    // 0x180ffd8fe: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t394;
    *(uint8_t*)0x7fff001fed46 = t395;
    *(uint8_t*)0x7fff001fed45 = t396;
    *(uint8_t*)0x7fff001fed44 = t397;
    *(uint8_t*)0x7fff001fed43 = t398;
    *(uint8_t*)0x7fff001fed42 = t399;
    *(uint8_t*)0x7fff001fed41 = t400;
    *(uint64_t*)0x7fff001fed40 = v5369;

    // 0x180ffd905: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xaa;
    *(uint8_t*)0x7fff001fed4e = 0xab;
    *(uint8_t*)0x7fff001fed4d = 0xfe;
    *(uint8_t*)0x7fff001fed4c = 0x40;
    *(uint8_t*)0x7fff001fed4b = 0x60;
    *(uint8_t*)0x7fff001fed4a = 0xcf;
    *(uint8_t*)0x7fff001fed49 = 0x9b;
    *(uint64_t*)0x7fff001fed48 = v5330;

    // 0x180ffd92e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t401;
    *(uint8_t*)0x7fff001fee0e = t402;
    *(uint8_t*)0x7fff001fee0d = t403;
    *(uint8_t*)0x7fff001fee0c = t404;
    *(uint8_t*)0x7fff001fee0b = t405;
    *(uint8_t*)0x7fff001fee0a = t406;
    *(uint8_t*)0x7fff001fee09 = t407;
    *(uint64_t*)0x7fff001fee08 = v5429;

    // 0x180ffd949: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t408;
    *(uint8_t*)0x7fff001fedfe = t409;
    *(uint8_t*)0x7fff001fedfd = t410;
    *(uint8_t*)0x7fff001fedfc = t411;
    *(uint8_t*)0x7fff001fedfb = t412;
    *(uint8_t*)0x7fff001fedfa = t413;
    *(uint8_t*)0x7fff001fedf9 = t414;
    *(uint64_t*)0x7fff001fedf8 = v5460;

    // 0x180ffd95d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xb8;
    *(uint8_t*)0x7fff001fed6e = 0x77;
    *(uint8_t*)0x7fff001fed6d = 0x1c;
    *(uint8_t*)0x7fff001fed6c = 0x25;
    *(uint8_t*)0x7fff001fed6b = 0x50;
    *(uint8_t*)0x7fff001fed6a = 0xb3;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v5489;

    // 0x180ffd971: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x1d;
    *(uint8_t*)0x7fff001fed56 = 0x5b;
    *(uint8_t*)0x7fff001fed55 = 0xf;
    *(uint8_t*)0x7fff001fed54 = 0xcb;
    *(uint8_t*)0x7fff001fed53 = 0x1a;
    *(uint8_t*)0x7fff001fed52 = 0xd4;
    *(uint8_t*)0x7fff001fed51 = 0x7a;
    *(uint64_t*)0x7fff001fed50 = v5509;

    // 0x180ffd982: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5530;

    // 0x180ffd9b3: movdqu xmmword ptr [r8 + rdx], xmm1
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x180ffda78: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fece7 = 0x79;
    *(uint8_t*)0x7fff001fece6 = 0xf2;
    *(uint8_t*)0x7fff001fece5 = 0x82;
    *(uint8_t*)0x7fff001fece4 = 0x4;
    *(uint8_t*)0x7fff001fece3 = 0x14;
    *(uint8_t*)0x7fff001fece2 = 0x18;
    *(uint8_t*)0x7fff001fece1 = 0xab;
    *(uint64_t*)0x7fff001fece0 = v5770;

    // 0x180ffda87: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t415;
    *(uint8_t*)0x7fff001fed66 = t416;
    *(uint8_t*)0x7fff001fed65 = t417;
    *(uint8_t*)0x7fff001fed64 = t418;
    *(uint8_t*)0x7fff001fed63 = t419;
    *(uint8_t*)0x7fff001fed62 = t420;
    *(uint8_t*)0x7fff001fed61 = t421;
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
    *(uint8_t*)0x7fff001fedd7 = t422;
    *(uint8_t*)0x7fff001fedd6 = t423;
    *(uint8_t*)0x7fff001fedd5 = t424;
    *(uint8_t*)0x7fff001fedd4 = t425;
    *(uint8_t*)0x7fff001fedd3 = t426;
    *(uint8_t*)0x7fff001fedd2 = t427;
    *(uint8_t*)0x7fff001fedd1 = t428;
    *(uint64_t*)0x7fff001fedd0 = v6317;

    // 0x180ffdc22: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v6317;

    // 0x180ffdc2c: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t429;
    *(uint8_t*)0x7fff001fee7e = t430;
    *(uint8_t*)0x7fff001fee7d = t431;
    *(uint8_t*)0x7fff001fee7c = t432;
    *(uint8_t*)0x7fff001fee7b = t433;
    *(uint8_t*)0x7fff001fee7a = t434;
    *(uint8_t*)0x7fff001fee79 = t435;
    *(uint64_t*)0x7fff001fee78 = v6349;

    // 0x180ffdcc2: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t436;
    *(uint8_t*)0x7fff001feebe = t437;
    *(uint8_t*)0x7fff001feebd = t438;
    *(uint8_t*)0x7fff001feebc = t439;
    *(uint8_t*)0x7fff001feebb = t440;
    *(uint8_t*)0x7fff001feeba = t441;
    *(uint8_t*)0x7fff001feeb9 = t442;
    *(uint64_t*)0x7fff001feeb8 = v6526;

    // 0x180ffdd5a: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t443;
    *(uint8_t*)0x7fff001feec6 = t444;
    *(uint8_t*)0x7fff001feec5 = t445;
    *(uint8_t*)0x7fff001feec4 = t446;
    *(uint8_t*)0x7fff001feec3 = t447;
    *(uint8_t*)0x7fff001feec2 = t448;
    *(uint8_t*)0x7fff001feec1 = t449;
    *(uint64_t*)0x7fff001feec0 = v6713;

    // 0x180ffdd99: movzx edx, al
    *(bytes<0>*)<sym> = t450;
    *(bytes<0>*)<sym> = t451;

    // 0x180ffddc2: mov qword ptr [r9 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6840;

    // 0x180ffddc9: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v6832;

    // 0x180ffde2c: mov qword ptr [r9 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t452;
    *(uint8_t*)0x7fff001fefb6 = t453;
    *(uint8_t*)0x7fff001fefb5 = t454;
    *(uint8_t*)0x7fff001fefb4 = t455;
    *(uint8_t*)0x7fff001fefb3 = t456;
    *(uint8_t*)0x7fff001fefb2 = t457;
    *(uint8_t*)0x7fff001fefb1 = t458;
    *(uint64_t*)0x7fff001fefb0 = v6974;

    // 0x180ffdebc: mov qword ptr [r9 + 0x178], r10
    *(uint8_t*)0x7fff001fefbf = t459;
    *(uint8_t*)0x7fff001fefbe = t460;
    *(uint8_t*)0x7fff001fefbd = t461;
    *(uint8_t*)0x7fff001fefbc = t462;
    *(uint8_t*)0x7fff001fefbb = t463;
    *(uint8_t*)0x7fff001fefba = t464;
    *(uint8_t*)0x7fff001fefb9 = t465;
    *(uint64_t*)0x7fff001fefb8 = v7051;

    // 0x180ffdf14: mov qword ptr [r9 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t466;
    *(uint8_t*)0x7fff001fefe6 = t467;
    *(uint8_t*)0x7fff001fefe5 = t468;
    *(uint8_t*)0x7fff001fefe4 = t469;
    *(uint8_t*)0x7fff001fefe3 = t470;
    *(uint8_t*)0x7fff001fefe2 = t471;
    *(uint8_t*)0x7fff001fefe1 = t472;
    *(uint64_t*)0x7fff001fefe0 = v7256;

    // 0x180ffdf1b: mov qword ptr [r9 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t473;
    *(uint8_t*)0x7fff001fefde = t474;
    *(uint8_t*)0x7fff001fefdd = t475;
    *(uint8_t*)0x7fff001fefdc = t476;
    *(uint8_t*)0x7fff001fefdb = t477;
    *(uint8_t*)0x7fff001fefda = t478;
    *(uint8_t*)0x7fff001fefd9 = t479;
    *(uint64_t*)0x7fff001fefd8 = v7248;

    // 0x180ffdfca: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t480;
    *(uint8_t*)0x7fff001fefee = t481;
    *(uint8_t*)0x7fff001fefed = t482;
    *(uint8_t*)0x7fff001fefec = t483;
    *(uint8_t*)0x7fff001fefeb = t484;
    *(uint8_t*)0x7fff001fefea = t485;
    *(uint8_t*)0x7fff001fefe9 = t486;
    *(uint64_t*)0x7fff001fefe8 = v7476;

    // 0x180ffdfd2: mov qword ptr [r12 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x180ffdfde: mov qword ptr [r12 + 0x1b8], rdx
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = v7382;

    // 0x180406624: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t487;
```
