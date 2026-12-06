# Devirtualized pseudocode — chain driver_1403dda42

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dda42` |
| seed | `0x206a3a865878cdf0` |
| insns_emulated | `4000` |
| expected_insns | `1006` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25cb0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 998 |
| raw mem_writes | 6889 |
| stmts after lifting | 7887 |
| constant-only writes before fold | 7045 |
| constant-only writes after fold  | 7045 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 6467 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25cb2
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2831)
    t2 = (v2863 + v2856)
    t3 = (v2890 + v2882)
    t4 = (v2938 - v2831)
    t5 = zext<?>(v3050)
    t6 = zext<?>(v3053)
    t7 = zext<?>(v3061)
    t8 = zext<?>(v3064)
    t9 = (v3072 >> 0x16)
   t10 = zext<?>(v3081)
   t11 = zext<?>(v3084)
   t12 = zext<?>(v3100)
   t13 = zext<?>(v3109)
   t14 = (v3101 << 0x16)
   t15 = (v3065 | v3117)
   t16 = (v3131 >> 0x2c)
   t17 = zext<?>(v3148)
   t18 = (v3157 & v3124)
   t19 = (v3180 + v3159)
   t20 = (v3149 << 0x2c)
   t21 = (v3188 + v3196)
   t22 = (v4256 ^ v4254)
   t23 = (v4260 * v4254)
   t24 = (v4271 >> 0x3c)
   t25 = (v4280 >> 0x20)
   t26 = (v4282 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
   t27 = (v4298 ^ v4296)
   t28 = (v4300 * v4296)
   t29 = (v4311 >> 0x3c)
   t30 = (v4320 >> 0x20)
   t31 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t32 = (v4289 ^ v4267)
   t33 = (v4336 * v4254)
   t34 = (v4329 ^ v4307)
   t35 = (v4347 * v4296)
   t36 = (v4360 ^ v4358)
   t37 = (v4362 * v4358)
   t38 = (v4373 >> 0x3c)
   t39 = (v4382 >> 0x20)
   t40 = (v4384 >> (zext<64>(extract<7:0>(v4375)) & 0x3f))
   t41 = (v4391 ^ v4369)
   t42 = (v4398 * v4358)
   t43 = (v4405 ^ v4343)
   t44 = (v4418 ^ v4416)
   t45 = (v4420 * v4416)
   t46 = (v4431 >> 0x3c)
   t47 = (v4440 >> 0x20)
   t48 = (v4442 >> (zext<64>(extract<7:0>(v4433)) & 0x3f))
   t49 = (v4456 ^ v4409)
   t50 = (v4449 ^ v4427)
   t51 = (v4465 * v4416)
   t52 = (v4472 ^ v4343)
   t53 = (v4483 ^ v4476)
   t54 = (v4354 ^ v4343)
   t55 = (v4510 + v4492)
   t56 = (v4485 | v4458)
   t57 = concat(0x0, ((v4532 == 1) ? 0x1 : 0x0))
   t58 = (v4538 ^ v4536)
   t59 = (v4540 * v4536)
   t60 = (v4551 >> 0x3c)
   t61 = (v4560 >> 0x20)
   t62 = (v4562 >> (zext<64>(extract<7:0>(v4553)) & 0x3f))
   t63 = (v4569 ^ v4547)
   t64 = (v4576 * v4536)
   t65 = (v4583 ^ v4343)
   t66 = concat(0x0, ((v4609 == 1) ? 0x1 : 0x0))
   t67 = (v4617 ^ v4615)
   t68 = (v4619 * v4615)
   t69 = (v4630 >> 0x3c)
   t70 = (v4639 >> 0x20)
   t71 = (v4641 >> (zext<64>(extract<7:0>(v4632)) & 0x3f))
   t72 = zext<?>(v4768)
   t73 = (v4648 ^ v4626)
   t74 = (v4787 * v4615)
   t75 = (v4800 ^ v4798)
   t76 = (v4802 * v4798)
   t77 = (v4813 >> 0x3c)
   t78 = (v4822 >> 0x20)
   t79 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t80 = (v4831 ^ v4809)
   t81 = (v4838 * v4798)
   t82 = (v4845 ^ v4794)
   t83 = (v4858 ^ v4856)
   t84 = (v4860 * v4856)
   t85 = (v4871 >> 0x3c)
   t86 = (v4880 >> 0x20)
   t87 = (v4882 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
   t88 = (v4896 ^ v4849)
   t89 = (v4889 ^ v4867)
   t90 = (v4905 * v4856)
   t91 = (v4912 ^ v4794)
   t92 = (v4923 ^ v4916)
   t93 = (v4512 * v4769)
   t94 = (v4960 - v4932)
   t95 = (v4925 | v4898)
   t96 = concat(extract<63:8>(v4974), ((v4979 == 1) ? 0x1 : 0x0))
   t97 = concat(extract<63:8>(v4974), 0x0)
   t98 = (v4992 ^ v4990)
   t99 = (v4994 * v4990)
  t100 = (v5005 >> 0x3c)
  t101 = (v5014 >> 0x20)
  t102 = (v5016 >> (zext<64>(extract<7:0>(v5007)) & 0x3f))
  t103 = (v5023 ^ v5001)
  t104 = (v5030 * v4990)
  t105 = (v5037 ^ v4794)
  t106 = concat(0x0, ((v5056 == 1) ? 0x1 : 0x0))
  t107 = (v3046 ^ v5084)
  t108 = (v5086 * v5084)
  t109 = (v5097 >> 0x3c)
  t110 = (v5106 >> 0x20)
  t111 = (v5108 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
  t112 = (v5115 ^ v5093)
  t113 = (v5122 * v5084)
  t114 = (v5129 ^ v4794)
  t115 = (v5133 - v5140)
  t116 = (v5156 + v5148)
  t117 = (v5180 ^ v5178)
  t118 = (v5182 * v5178)
  t119 = (v5193 >> 0x3c)
  t120 = (v5202 >> 0x20)
  t121 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
  t122 = (v5220 ^ v5218)
  t123 = (v5222 * v5218)
  t124 = (v5233 >> 0x3c)
  t125 = (v5242 >> 0x20)
  t126 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
  t127 = (v5211 ^ v5189)
  t128 = (v5258 * v5178)
  t129 = (v5251 ^ v5229)
  t130 = (v5269 * v5218)
  t131 = (v5276 ^ v5265)
  t132 = (v5287 ^ v5280)
  t133 = (v5298 ^ v5296)
  t134 = (v5300 * v5296)
  t135 = (v5311 >> 0x3c)
  t136 = (v5320 >> 0x20)
  t137 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
  t138 = (v5329 ^ v5307)
  t139 = (v5336 * v5296)
  t140 = (v5343 ^ v5265)
  t141 = (v5354 ^ v5347)
  t142 = (v5365 ^ v5363)
  t143 = (v5378 * v5363)
  t144 = (v5389 >> 0x3c)
  t145 = (v5398 >> 0x20)
  t146 = (v5400 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
  t147 = (v5356 | v5289)
  t148 = (v5407 ^ v5385)
  t149 = (v5421 * v5363)
  t150 = (v5428 ^ v5265)
  t151 = (v5439 ^ v5432)
  t152 = (v5459 - v5170)
  t153 = (v5441 | v5414)
  t154 = concat(0x0, ((v5491 == 1) ? 0x1 : 0x0))
  t155 = (v5519 ^ v5517)
  t156 = (v5521 * v5517)
  t157 = (v5532 >> 0x3c)
  t158 = (v5541 >> 0x20)
  t159 = (v5543 >> (zext<64>(extract<7:0>(v5534)) & 0x3f))
  t160 = (v5550 ^ v5528)
  t161 = (v5557 * v5517)
  t162 = (v5564 ^ v5265)
  t163 = (v5586 - v5170)
  t164 = (v5604 + v5596)
  t165 = (v5828 - v5820)
  t166 = (v6040 - v5170)
  t167 = (v6074 + v6066)
  t168 = (v5820 + v4669)
  t169 = (v6092 + v6148)
  t170 = (v6325 - v6327)
  t171 = (v6329 + v6104)
  t172 = (v6347 + v6345)
  t173 = (v6375 - v6327)
  t174 = (v7492 + v7490)
  t175 = (v7496 - v7494)
  t176 = (v6582 - v7494)
  t177 = (v7526 + v7518)
  t178 = (v6033 - v7536)
  t179 = (v7564 + v7556)
  t180 = (v7590 + v7582)
  t181 = (v7629 + v5568)
  t182 = (v7678 * v7680)
  t183 = (v7686 * v7680)
  t184 = (v7692 + v7688)
  t185 = (v7714 + v7706)
  t186 = (v7736 + v7728)
  t187 = (v7738 + 0x11bfc)
  t188 = (v7766 + v7758)
  t189 = (v7788 + v7780)
  t190 = (v7810 + v7802)
  t191 = (v7682 + v7627)
  t192 = (v7880 + v7872)
  t193 = (v7882 + v7178)
  t194 = (v8066 * v8064)
  t195 = (v8072 >> 0x20)
  t196 = (v8081 >> 0x3c)
  t197 = (v8074 >> (zext<64>(extract<7:0>(v8083)) & 0x3f))
  t198 = (v8090 ^ v8068)
  t199 = (v8099 * v8064)
  t200 = (v8106 ^ v8060)
  t201 = (v8131 * v8110)
  t202 = -(v8133)
  t203 = (v8149 * v8110)
  t204 = (v8155 ^ v8060)
  t205 = (v8157 ^ v8151)
  t206 = (v8171 * v8110)
  t207 = (v8177 - v8173)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2403)
  t272 = extract<55:48>(v2403)
  t273 = extract<47:40>(v2403)
  t274 = extract<39:32>(v2403)
  t275 = extract<31:24>(v2403)
  t276 = extract<23:16>(v2403)
  t277 = extract<15:8>(v2403)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2049)
  t286 = extract<55:48>(v2049)
  t287 = extract<47:40>(v2049)
  t288 = extract<39:32>(v2049)
  t289 = extract<31:24>(v2049)
  t290 = extract<23:16>(v2049)
  t291 = extract<15:8>(v2049)
  t292 = extract<63:56>(v2831)
  t293 = extract<55:48>(v2831)
  t294 = extract<47:40>(v2831)
  t295 = extract<39:32>(v2831)
  t296 = extract<31:24>(v2831)
  t297 = extract<23:16>(v2831)
  t298 = extract<15:8>(v2831)
  t299 = extract<31:0>(v3046)
  t300 = (v3050 & 0x3fffff)
  t301 = extract<31:0>((0x598 + v3046))
  t302 = (v3061 & 0x3fffff)
  t303 = extract<31:0>(v3074)
  t304 = (v3081 & 0x3fffff)
  t305 = (v3064 - v3053)
  t306 = (extract<31:0>(v3074) + zext<?>(v3094))
  t307 = (0x3fffff & v3100)
  t308 = (v3109 - v3084)
  t309 = (extract<31:0>(v3133) + zext<?>(v3142))
  t310 = extract<63:56>(v4492)
  t311 = extract<55:48>(v4492)
  t312 = extract<47:40>(v4492)
  t313 = extract<39:32>(v4492)
  t314 = extract<31:24>(v4492)
  t315 = extract<23:16>(v4492)
  t316 = extract<15:8>(v4492)
  t317 = (v4587 - v4594)
  t318 = extract<63:56>(v4682)
  t319 = extract<55:48>(v4682)
  t320 = extract<47:40>(v4682)
  t321 = extract<39:32>(v4682)
  t322 = extract<31:24>(v4682)
  t323 = extract<23:16>(v4682)
  t324 = extract<15:8>(v4682)
  t325 = extract<63:56>(v4695)
  t326 = extract<55:48>(v4695)
  t327 = extract<47:40>(v4695)
  t328 = extract<39:32>(v4695)
  t329 = extract<31:24>(v4695)
  t330 = extract<23:16>(v4695)
  t331 = extract<15:8>(v4695)
  t332 = extract<63:56>(v4708)
  t333 = extract<55:48>(v4708)
  t334 = extract<47:40>(v4708)
  t335 = extract<39:32>(v4708)
  t336 = extract<31:24>(v4708)
  t337 = extract<23:16>(v4708)
  t338 = extract<15:8>(v4708)
  t339 = extract<63:56>(v4721)
  t340 = extract<55:48>(v4721)
  t341 = extract<47:40>(v4721)
  t342 = extract<39:32>(v4721)
  t343 = extract<31:24>(v4721)
  t344 = extract<23:16>(v4721)
  t345 = extract<15:8>(v4721)
  t346 = extract<63:56>(v4734)
  t347 = extract<55:48>(v4734)
  t348 = extract<47:40>(v4734)
  t349 = extract<39:32>(v4734)
  t350 = extract<31:24>(v4734)
  t351 = extract<23:16>(v4734)
  t352 = extract<15:8>(v4734)
  t353 = (extract<31:0>(v4613) & extract<31:0>(v4534))
  t354 = extract<63:56>(v4769)
  t355 = extract<55:48>(v4769)
  t356 = extract<47:40>(v4769)
  t357 = extract<39:32>(v4769)
  t358 = extract<31:24>(v4768)
  t359 = extract<23:16>(v4768)
  t360 = extract<15:8>(v4768)
  t361 = (v5041 - v5048)
  t362 = extract<63:56>(v4258)
  t363 = extract<55:48>(v4258)
  t364 = extract<47:40>(v4258)
  t365 = extract<39:32>(v4258)
  t366 = extract<31:24>(v4258)
  t367 = extract<23:16>(v4258)
  t368 = extract<15:8>(v4258)
  t369 = extract<63:56>(v5568)
  t370 = extract<55:48>(v5568)
  t371 = extract<47:40>(v5568)
  t372 = extract<39:32>(v5568)
  t373 = extract<31:24>(v5568)
  t374 = extract<23:16>(v5568)
  t375 = extract<15:8>(v5568)
  t376 = extract<63:56>(v6182)
  t377 = extract<55:48>(v6182)
  t378 = extract<47:40>(v6182)
  t379 = extract<39:32>(v6182)
  t380 = extract<31:24>(v6182)
  t381 = extract<23:16>(v6182)
  t382 = extract<15:8>(v6182)
  t383 = extract<63:56>(v6416)
  t384 = extract<55:48>(v6416)
  t385 = extract<47:40>(v6416)
  t386 = extract<39:32>(v6416)
  t387 = extract<31:24>(v6416)
  t388 = extract<23:16>(v6416)
  t389 = extract<15:8>(v6416)
  t390 = extract<63:56>(v7178)
  t391 = extract<55:48>(v7178)
  t392 = extract<47:40>(v7178)
  t393 = extract<39:32>(v7178)
  t394 = extract<31:24>(v7178)
  t395 = extract<23:16>(v7178)
  t396 = extract<15:8>(v7178)
  t397 = extract<63:56>(v7202)
  t398 = extract<55:48>(v7202)
  t399 = extract<47:40>(v7202)
  t400 = extract<39:32>(v7202)
  t401 = extract<31:24>(v7202)
  t402 = extract<23:16>(v7202)
  t403 = extract<15:8>(v7202)
  t404 = extract<63:56>(v7606)
  t405 = extract<55:48>(v7606)
  t406 = extract<47:40>(v7606)
  t407 = extract<39:32>(v7606)
  t408 = extract<31:24>(v7606)
  t409 = extract<23:16>(v7606)
  t410 = extract<15:8>(v7606)
  t411 = extract<63:56>(v7938)
  t412 = extract<55:48>(v7938)
  t413 = extract<47:40>(v7938)
  t414 = extract<39:32>(v7938)
  t415 = extract<31:24>(v7938)
  t416 = extract<23:16>(v7938)
  t417 = extract<15:8>(v7938)
  t418 = extract<63:56>(v7946)
  t419 = extract<55:48>(v7946)
  t420 = extract<47:40>(v7946)
  t421 = extract<39:32>(v7946)
  t422 = extract<31:24>(v7946)
  t423 = extract<23:16>(v7946)
  t424 = extract<15:8>(v7946)
  t425 = extract<63:56>(v7978)
  t426 = extract<55:48>(v7978)
  t427 = extract<47:40>(v7978)
  t428 = extract<39:32>(v7978)
  t429 = extract<31:24>(v7978)
  t430 = extract<23:16>(v7978)
  t431 = extract<15:8>(v7978)
  t432 = extract<63:56>(v7976)
  t433 = extract<55:48>(v7976)
  t434 = extract<47:40>(v7976)
  t435 = extract<39:32>(v7976)
  t436 = extract<31:24>(v7976)
  t437 = extract<23:16>(v7976)
  t438 = extract<15:8>(v7976)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142974401: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a8befd: mov rbp, rsp
    rbp = v2783;

    // 0x141a8bf07: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141a8bf13: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141a8bf1f: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141a8bf27: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141a8bf50: sub rcx, rsi
    rcx = t1;

    // 0x141a8bf57: add rcx, rax
    rcx = t2;

    // 0x141a8bf64: add rax, rcx
    rax = t3;

    // 0x141a8bf6b: mov rdi, rax
    rdi = v2900;

    // 0x141a8bf8d: mov rax, rcx
    rax = v2936;

    // 0x141a8bf90: sub rax, rsi
    rax = t4;

    // 0x141a8bf93: sub rax, rdi
    rax = v2940;

    // 0x141a8bfd1: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x141a8bfde: mov esi, r13d
    rsi = t5;

    // 0x141a8bfe1: and esi, edx
    rsi = t6;

    // 0x141a8bfe3: lea eax, [r13 + 0x598]
    rax = t7;

    // 0x141a8bfea: and eax, edx
    rax = t8;

    // 0x141a8bfec: mov rdi, r13
    rdi = v3046;

    // 0x141a8bfef: shr rdi, 0x16
    rdi = t9;

    // 0x141a8bff3: mov ebx, edi
    rbx = t10;

    // 0x141a8bff5: and ebx, edx
    rbx = t11;

    // 0x141a8bff9: adc edi, 0
    rdi = t12;

    // 0x141a8bffc: and edx, edi
    rdx = t13;

    // 0x141a8bffe: shl rdi, 0x16
    rdi = t14;

    // 0x141a8c002: or rax, rdi
    rax = t15;

    // 0x141a8c005: mov rsi, r13
    rsi = v3046;

    // 0x141a8c008: shr rsi, 0x2c
    rsi = t16;

    // 0x141a8c00e: adc esi, 0
    rsi = t17;

    // 0x141a8c01b: and rdx, rax
    rdx = t18;

    // 0x141a8c02b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141a8c033: mov r8, rdi
    r8 = v3168;

    // 0x141a8c039: add r8, rdx
    r8 = t19;

    // 0x141a8c03c: shl rsi, 0x2c
    rsi = t20;

    // 0x141a8c040: add r8, rsi
    r8 = t21;

    // 0x141a8c043: mov rbx, r10
    rbx = v2852;

    // 0x141a8c04a: mov rax, rcx
    rax = v2936;

    // 0x141a8c053: sub rdi, r8
    rdi = v3227;

    // 0x141a8c059: add r15, r8
    r15 = v3243;

    // 0x141a8c05c: mov r10, r11
    r10 = v2934;

    // 0x141a8c063: add r15, rdi
    r15 = v3251;

    // 0x141a8c084: mov r15, qword ptr [rbp - 0x48]
    r15 = v2805;

    // 0x141a8c088: mov rdi, r15
    rdi = v3302;

    // 0x141a8c0b9: mov r11, rbx
    r11 = v3211;

    // 0x141a8c0bf: sub rsi, r8
    rsi = v3374;

    // 0x141a8c0e9: add r8, rdx
    r8 = v3286;

    // 0x141a8c0ef: sub rax, rdi
    rax = v3442;

    // 0x141a8c102: add r8, rdi
    r8 = v3468;

    // 0x141a8c10d: add r8, rdx
    r8 = v3476;

    // 0x141a8c13e: mov r8, r11
    r8 = v3372;

    // 0x141a8c149: add rsi, rax
    rsi = v3520;

    // 0x141a8c173: sub rcx, rax
    rcx = v3618;

    // 0x141a8c186: add rsi, rax
    rsi = v3644;

    // 0x141a8c18d: add rsi, rdx
    rsi = v3652;

    // 0x141a8c1c5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2818;

    // 0x141a8c1c9: mov rcx, rdi
    rcx = v3730;

    // 0x141a8c1da: mov rax, rcx
    rax = v3734;

    // 0x141a8c1e0: mov rsi, rax
    rsi = v3745;

    // 0x141a8c205: mov r9, rdx
    r9 = v3776;

    // 0x141a8c20c: add rax, rsi
    rax = v3750;

    // 0x141a8c23d: mov rdx, rax
    rdx = v3786;

    // 0x141a8c244: mov r14, rax
    r14 = v3786;

    // 0x141a8c287: mov r8, rax
    r8 = v3786;

    // 0x141a8c2fb: add r11, r15
    r11 = v4181;

    // 0x141a8c2fe: mov rax, rcx
    rax = v4163;

    // 0x141a8c323: add rax, rcx
    rax = v4219;

    // 0x141a8c32d: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x141a8c331: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x141a8c33f: mov rsi, rcx
    rsi = v4252;

    // 0x141a8c342: mov r14, rcx
    r14 = v4252;

    // 0x141a8c345: xor rsi, rax
    rsi = t22;

    // 0x141a8c348: imul rsi, rax
    rsi = t23;

    // 0x141a8c34c: mov rcx, rsi
    rcx = v4267;

    // 0x141a8c34f: shr rcx, 0x3c
    rcx = t24;

    // 0x141a8c353: mov rdx, rsi
    rdx = v4267;

    // 0x141a8c356: shr rdx, 0x20
    rdx = t25;

    // 0x141a8c35a: shr rdx, cl
    rdx = t26;

    // 0x141a8c367: mov r8, r14
    r8 = v4258;

    // 0x141a8c36a: xor r8, rdi
    r8 = t27;

    // 0x141a8c36d: imul r8, rdi
    r8 = t28;

    // 0x141a8c371: mov rcx, r8
    rcx = v4307;

    // 0x141a8c374: shr rcx, 0x3c
    rcx = t29;

    // 0x141a8c378: mov r9, r8
    r9 = v4307;

    // 0x141a8c37b: shr r9, 0x20
    r9 = t30;

    // 0x141a8c37f: shr r9, cl
    r9 = t31;

    // 0x141a8c382: xor rdx, rsi
    rdx = t32;

    // 0x141a8c385: imul rdx, rax
    rdx = t33;

    // 0x141a8c389: xor r9, r8
    r9 = t34;

    // 0x141a8c38c: imul r9, rdi
    r9 = t35;

    // 0x141a8c39a: mov rdi, r14
    rdi = v4258;

    // 0x141a8c39d: xor rdi, rsi
    rdi = t36;

    // 0x141a8c3a0: imul rdi, rsi
    rdi = t37;

    // 0x141a8c3a4: mov rcx, rdi
    rcx = v4369;

    // 0x141a8c3a7: shr rcx, 0x3c
    rcx = t38;

    // 0x141a8c3ab: mov rax, rdi
    rax = v4369;

    // 0x141a8c3ae: shr rax, 0x20
    rax = t39;

    // 0x141a8c3b2: shr rax, cl
    rax = t40;

    // 0x141a8c3b5: xor rax, rdi
    rax = t41;

    // 0x141a8c3b8: imul rax, rsi
    rax = t42;

    // 0x141a8c3bc: xor rax, rdx
    rax = t43;

    // 0x141a8c3c9: mov rdi, r14
    rdi = v4258;

    // 0x141a8c3cc: xor rdi, rsi
    rdi = t44;

    // 0x141a8c3cf: imul rdi, rsi
    rdi = t45;

    // 0x141a8c3d3: mov rcx, rdi
    rcx = v4427;

    // 0x141a8c3d6: shr rcx, 0x3c
    rcx = t46;

    // 0x141a8c3da: mov r8, rdi
    r8 = v4427;

    // 0x141a8c3dd: shr r8, 0x20
    r8 = t47;

    // 0x141a8c3e1: shr r8, cl
    r8 = t48;

    // 0x141a8c3ee: xor rcx, rax
    rcx = t49;

    // 0x141a8c3f1: xor r8, rdi
    r8 = t50;

    // 0x141a8c3f4: imul r8, rsi
    r8 = t51;

    // 0x141a8c3f8: xor r8, rdx
    r8 = t52;

    // 0x141a8c405: xor rdi, r8
    rdi = t53;

    // 0x141a8c408: xor r9, rdx
    r9 = t54;

    // 0x141a8c41c: add rax, r9
    rax = t55;

    // 0x141a8c421: or rdi, rcx
    rdi = t56;

    // 0x141a8c424: sete sil
    rsi = t57;

    // 0x141a8c432: mov r8, r14
    r8 = v4258;

    // 0x141a8c435: xor r8, rdi
    r8 = t58;

    // 0x141a8c438: imul r8, rdi
    r8 = t59;

    // 0x141a8c43c: mov rcx, r8
    rcx = v4547;

    // 0x141a8c43f: shr rcx, 0x3c
    rcx = t60;

    // 0x141a8c443: mov r9, r8
    r9 = v4547;

    // 0x141a8c446: shr r9, 0x20
    r9 = t61;

    // 0x141a8c44a: shr r9, cl
    r9 = t62;

    // 0x141a8c44d: xor r9, r8
    r9 = t63;

    // 0x141a8c450: imul r9, rdi
    r9 = t64;

    // 0x141a8c454: xor r9, rdx
    r9 = t65;

    // 0x141a8c466: sete dl
    rdx = t66;

    // 0x141a8c469: mov r10, rdx
    r10 = v4611;

    // 0x141a8c476: mov r8, r13
    r8 = v3046;

    // 0x141a8c479: xor r8, rdi
    r8 = t67;

    // 0x141a8c47c: imul r8, rdi
    r8 = t68;

    // 0x141a8c480: mov rcx, r8
    rcx = v4626;

    // 0x141a8c483: shr rcx, 0x3c
    rcx = t69;

    // 0x141a8c487: mov rdx, r8
    rdx = v4626;

    // 0x141a8c48a: shr rdx, 0x20
    rdx = t70;

    // 0x141a8c48e: shr rdx, cl
    rdx = t71;

    // 0x141a8c491: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2831;

    // 0x141a8c495: mov r9, qword ptr [rbp - 0x38]
    r9 = v2900;

    // 0x141a8c499: add rcx, r9
    rcx = v4655;

    // 0x141a8c49c: mov r9, r11
    r9 = v4250;

    // 0x141a8c49f: mov r11, qword ptr [r11]
    r11 = v2710;

    // 0x141a8c4a6: mov r11, qword ptr [r9 + 8]
    r11 = v2048;

    // 0x141a8c4b1: mov r11, qword ptr [r9 + 0x30]
    r11 = v2050;

    // 0x141a8c4b9: mov r11, qword ptr [r9 + 0x88]
    r11 = v2058;

    // 0x141a8c4c7: mov r11, qword ptr [r9 + 0xe8]
    r11 = v2051;

    // 0x141a8c4d5: mov r11, qword ptr [r9 + 0x170]
    r11 = v2049;

    // 0x141a8c4e3: mov r9, qword ptr [r9 + 0x198]
    r9 = v2729;

    // 0x141a8c4f1: mov r9, qword ptr [rbp - 0x40]
    r9 = v2956;

    // 0x141a8c4fc: and r10d, esi
    r10 = t72;

    // 0x141a8c506: xor rdx, r8
    rdx = t73;

    // 0x141a8c509: imul rdx, rdi
    rdx = t74;

    // 0x141a8c517: mov r8, r13
    r8 = v3046;

    // 0x141a8c51a: xor r8, rdi
    r8 = t75;

    // 0x141a8c51d: imul r8, rdi
    r8 = t76;

    // 0x141a8c521: mov rcx, r8
    rcx = v4809;

    // 0x141a8c524: shr rcx, 0x3c
    rcx = t77;

    // 0x141a8c528: mov rsi, r8
    rsi = v4809;

    // 0x141a8c52b: shr rsi, 0x20
    rsi = t78;

    // 0x141a8c52f: shr rsi, cl
    rsi = t79;

    // 0x141a8c532: xor rsi, r8
    rsi = t80;

    // 0x141a8c535: imul rsi, rdi
    rsi = t81;

    // 0x141a8c539: xor rsi, rdx
    rsi = t82;

    // 0x141a8c546: mov r8, r13
    r8 = v3046;

    // 0x141a8c549: xor r8, rdi
    r8 = t83;

    // 0x141a8c54c: imul r8, rdi
    r8 = t84;

    // 0x141a8c550: mov rcx, r8
    rcx = v4867;

    // 0x141a8c553: shr rcx, 0x3c
    rcx = t85;

    // 0x141a8c557: mov r9, r8
    r9 = v4867;

    // 0x141a8c55a: shr r9, 0x20
    r9 = t86;

    // 0x141a8c55e: shr r9, cl
    r9 = t87;

    // 0x141a8c56b: xor rcx, rsi
    rcx = t88;

    // 0x141a8c56e: xor r9, r8
    r9 = t89;

    // 0x141a8c571: imul r9, rdi
    r9 = t90;

    // 0x141a8c575: xor r9, rdx
    r9 = t91;

    // 0x141a8c582: xor rdi, r9
    rdi = t92;

    // 0x141a8c585: imul rax, r10
    rax = t93;

    // 0x141a8c589: mov r9, qword ptr [rbp - 0x28]
    r9 = v3372;

    // 0x141a8c590: mov r15, qword ptr [rbp - 0x18]
    r15 = v2833;

    // 0x141a8c5a5: sub rsi, rax
    rsi = t94;

    // 0x141a8c5ac: or rdi, rcx
    rdi = t95;

    // 0x141a8c5af: sete dil
    rdi = t96;

    // 0x141a8c5b3: and dil, r9b
    rdi = t97;

    // 0x141a8c5c0: mov r9, r13
    r9 = v3046;

    // 0x141a8c5c3: xor r9, r8
    r9 = t98;

    // 0x141a8c5c6: imul r9, r8
    r9 = t99;

    // 0x141a8c5ca: mov rcx, r9
    rcx = v5001;

    // 0x141a8c5cd: shr rcx, 0x3c
    rcx = t100;

    // 0x141a8c5d1: mov r10, r9
    r10 = v5001;

    // 0x141a8c5d4: shr r10, 0x20
    r10 = t101;

    // 0x141a8c5d8: shr r10, cl
    r10 = t102;

    // 0x141a8c5db: xor r10, r9
    r10 = t103;

    // 0x141a8c5de: imul r10, r8
    r10 = t104;

    // 0x141a8c5e2: xor r10, rdx
    r10 = t105;

    // 0x141a8c5f8: sete r8b
    r8 = t106;

    // 0x141a8c603: mov r9, r8
    r9 = v5064;

    // 0x141a8c614: xor r13, rdi
    r13 = t107;

    // 0x141a8c617: imul r13, rdi
    r13 = t108;

    // 0x141a8c61b: mov rcx, r13
    rcx = v5093;

    // 0x141a8c61e: shr rcx, 0x3c
    rcx = t109;

    // 0x141a8c622: mov r8, r13
    r8 = v5093;

    // 0x141a8c625: shr r8, 0x20
    r8 = t110;

    // 0x141a8c629: shr r8, cl
    r8 = t111;

    // 0x141a8c62c: xor r8, r13
    r8 = t112;

    // 0x141a8c62f: imul r8, rdi
    r8 = t113;

    // 0x141a8c633: xor r8, rdx
    r8 = t114;

    // 0x141a8c636: add rsi, rax
    rsi = v4932;

    // 0x141a8c639: sub r8, rsi
    r8 = t115;

    // 0x141a8c646: add rdi, r8
    rdi = t116;

    // 0x141a8c64d: add rdi, rsi
    rdi = v5140;

    // 0x141a8c65a: mov rsi, r14
    rsi = v4258;

    // 0x141a8c65d: xor rsi, rdx
    rsi = t117;

    // 0x141a8c660: imul rsi, rdx
    rsi = t118;

    // 0x141a8c664: mov rcx, rsi
    rcx = v5189;

    // 0x141a8c667: shr rcx, 0x3c
    rcx = t119;

    // 0x141a8c66b: mov rax, rsi
    rax = v5189;

    // 0x141a8c66e: shr rax, 0x20
    rax = t120;

    // 0x141a8c672: shr rax, cl
    rax = t121;

    // 0x141a8c67f: mov r9, r14
    r9 = v4258;

    // 0x141a8c682: xor r9, r8
    r9 = t122;

    // 0x141a8c685: imul r9, r8
    r9 = t123;

    // 0x141a8c689: mov rcx, r9
    rcx = v5229;

    // 0x141a8c68c: shr rcx, 0x3c
    rcx = t124;

    // 0x141a8c690: mov r10, r9
    r10 = v5229;

    // 0x141a8c693: shr r10, 0x20
    r10 = t125;

    // 0x141a8c697: shr r10, cl
    r10 = t126;

    // 0x141a8c69a: xor rax, rsi
    rax = t127;

    // 0x141a8c69d: imul rax, rdx
    rax = t128;

    // 0x141a8c6a1: xor r10, r9
    r10 = t129;

    // 0x141a8c6a4: imul r10, r8
    r10 = t130;

    // 0x141a8c6a8: xor r10, rax
    r10 = t131;

    // 0x141a8c6b5: xor rdx, r10
    rdx = t132;

    // 0x141a8c6c2: mov r8, r14
    r8 = v4258;

    // 0x141a8c6c5: xor r8, rsi
    r8 = t133;

    // 0x141a8c6c8: imul r8, rsi
    r8 = t134;

    // 0x141a8c6cc: mov rcx, r8
    rcx = v5307;

    // 0x141a8c6cf: shr rcx, 0x3c
    rcx = t135;

    // 0x141a8c6d3: mov r9, r8
    r9 = v5307;

    // 0x141a8c6d6: shr r9, 0x20
    r9 = t136;

    // 0x141a8c6da: shr r9, cl
    r9 = t137;

    // 0x141a8c6dd: xor r9, r8
    r9 = t138;

    // 0x141a8c6e0: imul r9, rsi
    r9 = t139;

    // 0x141a8c6e4: xor r9, rax
    r9 = t140;

    // 0x141a8c6f1: xor r8, r9
    r8 = t141;

    // 0x141a8c6fe: mov r9, r14
    r9 = v4258;

    // 0x141a8c708: xor r9, rsi
    r9 = t142;

    // 0x141a8c70b: imul r9, rsi
    r9 = t143;

    // 0x141a8c70f: mov rcx, r9
    rcx = v5385;

    // 0x141a8c712: shr rcx, 0x3c
    rcx = t144;

    // 0x141a8c716: mov r10, r9
    r10 = v5385;

    // 0x141a8c719: shr r10, 0x20
    r10 = t145;

    // 0x141a8c71d: shr r10, cl
    r10 = t146;

    // 0x141a8c720: or r8, rdx
    r8 = t147;

    // 0x141a8c723: xor r10, r9
    r10 = t148;

    // 0x141a8c726: imul r10, rsi
    r10 = t149;

    // 0x141a8c72a: xor r10, rax
    r10 = t150;

    // 0x141a8c737: xor rcx, r10
    rcx = t151;

    // 0x141a8c73a: mov r9, qword ptr [rbp - 0x20]
    r9 = v3259;

    // 0x141a8c74e: sub rsi, rdi
    rsi = t152;

    // 0x141a8c75c: or rcx, r8
    rcx = t153;

    // 0x141a8c764: sete cl
    rcx = t154;

    // 0x141a8c76a: mov rbx, rcx
    rbx = v5497;

    // 0x141a8c77b: mov r8, r14
    r8 = v4258;

    // 0x141a8c77e: xor r8, rdx
    r8 = t155;

    // 0x141a8c781: imul r8, rdx
    r8 = t156;

    // 0x141a8c785: mov rcx, r8
    rcx = v5528;

    // 0x141a8c788: shr rcx, 0x3c
    rcx = t157;

    // 0x141a8c78c: mov r9, r8
    r9 = v5528;

    // 0x141a8c78f: shr r9, 0x20
    r9 = t158;

    // 0x141a8c793: shr r9, cl
    r9 = t159;

    // 0x141a8c796: xor r9, r8
    r9 = t160;

    // 0x141a8c799: imul r9, rdx
    r9 = t161;

    // 0x141a8c79d: xor r9, rax
    r9 = t162;

    // 0x141a8c7a7: mov rax, r9
    rax = v5568;

    // 0x141a8c7aa: sub rax, rdi
    rax = t163;

    // 0x141a8c7ad: sub rax, rsi
    rax = v5588;

    // 0x141a8c7ba: add r12, rax
    r12 = t164;

    // 0x141a8c7c7: mov r11, qword ptr [rbp - 0x60]
    r11 = v2818;

    // 0x141a8c7cb: mov r8, r11
    r8 = v5616;

    // 0x141a8c7ce: xor r8, rdx
    r8 = v5614;

    // 0x141a8c7d5: mov rcx, r8
    rcx = v5627;

    // 0x141a8c7dc: mov rax, r8
    rax = v5627;

    // 0x141a8c7e3: shr rax, cl
    rax = v5642;

    // 0x141a8c7f0: mov r10, r11
    r10 = v5616;

    // 0x141a8c7f3: mov r14, r11
    r14 = v5616;

    // 0x141a8c7f6: xor r10, r9
    r10 = v5656;

    // 0x141a8c7fd: mov rcx, r10
    rcx = v5669;

    // 0x141a8c804: mov r11, r10
    r11 = v5669;

    // 0x141a8c836: mov r9, r14
    r9 = v5660;

    // 0x141a8c839: xor r9, rdx
    r9 = v5736;

    // 0x141a8c840: mov rcx, r9
    rcx = v5747;

    // 0x141a8c847: mov r10, r9
    r10 = v5747;

    // 0x141a8c86f: mov r10, qword ptr [rbp - 8]
    r10 = v3432;

    // 0x141a8c87a: add rbx, rdi
    rbx = v5170;

    // 0x141a8c887: sub rdx, rbx
    rdx = t165;

    // 0x141a8c8aa: mov r9, r14
    r9 = v5660;

    // 0x141a8c8ad: xor r9, r8
    r9 = v5871;

    // 0x141a8c8b4: mov rcx, r9
    rcx = v5882;

    // 0x141a8c8bb: mov r10, r9
    r10 = v5882;

    // 0x141a8c8c2: shr r10, cl
    r10 = v5897;

    // 0x141a8c8e9: mov r8, qword ptr [rbp - 0x58]
    r8 = v3265;

    // 0x141a8c8fb: mov r8, qword ptr [rbp - 0x50]
    r8 = v3499;

    // 0x141a8c90b: mov r10, r9
    r10 = v5969;

    // 0x141a8c918: mov r9, r14
    r9 = v5660;

    // 0x141a8c91b: xor r9, r8
    r9 = v5973;

    // 0x141a8c922: mov rcx, r9
    rcx = v5984;

    // 0x141a8c929: mov r14, r9
    r14 = v5984;

    // 0x141a8c944: mov rcx, r14
    rcx = v6033;

    // 0x141a8c947: sub rcx, rdi
    rcx = t166;

    // 0x141a8c94a: sub rcx, rsi
    rcx = v6042;

    // 0x141a8c94d: sub rcx, r12
    rcx = v6050;

    // 0x141a8c950: sub rcx, rdx
    rcx = v6058;

    // 0x141a8c95d: add rax, rcx
    rax = t167;

    // 0x141a8c960: add rbx, qword ptr [rbp - 0x38]
    rbx = t168;

    // 0x141a8c964: add rbx, rdx
    rbx = v6084;

    // 0x141a8c971: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2833;

    // 0x141a8c985: mov r9, rdx
    r9 = v6113;

    // 0x141a8c9a1: add rbx, rdx
    rbx = t169;

    // 0x141a8c9aa: mov rdx, r13
    rdx = v5950;

    // 0x141a8c9b0: add rbx, rax
    rbx = v6150;

    // 0x141a8c9b7: sub r15, rdx
    r15 = v5956;

    // 0x141a8c9ba: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5064;

    // 0x141a8c9be: or rcx, qword ptr [rbp - 0x40]
    rcx = v4942;

    // 0x141a8c9c6: mov r8, rcx
    r8 = v6211;

    // 0x141a8c9c9: add r15, rdx
    r15 = v6175;

    // 0x141a8c9cc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5497;

    // 0x141a8c9d0: or rcx, qword ptr [rbp - 0x28]
    rcx = v5469;

    // 0x141a8c9d4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4682;

    // 0x141a8c9db: sub rdx, r15
    rdx = v6241;

    // 0x141a8c9de: mov r11, rdx
    r11 = v6243;

    // 0x141a8c9e5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4708;

    // 0x141a8c9ec: sub rdi, r15
    rdi = v6257;

    // 0x141a8c9ef: sub rdi, r11
    rdi = v6259;

    // 0x141a8c9f2: sub rdx, r11
    rdx = v6243;

    // 0x141a8c9f5: add r11, r15
    r11 = v6224;

    // 0x141a8c9f8: mov r15, qword ptr [rbp - 0x70]
    r15 = v5838;

    // 0x141a8ca00: sub rdx, rdi
    rdx = v6275;

    // 0x141a8ca03: add r11, rdi
    r11 = v6293;

    // 0x141a8ca0a: add r11, rdx
    r11 = v6313;

    // 0x141a8ca0d: mov rax, qword ptr [rbp - 0x48]
    rax = v2805;

    // 0x141a8ca11: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4258;

    // 0x141a8ca18: sub rax, rdi
    rax = t170;

    // 0x141a8ca1b: add rax, rsi
    rax = t171;

    // 0x141a8ca1e: mov rdx, rax
    rdx = v6337;

    // 0x141a8ca2b: add rax, rdx
    rax = t172;

    // 0x141a8ca2e: or r15, r10
    r15 = v6015;

    // 0x141a8ca31: or r15, rcx
    r15 = v6234;

    // 0x141a8ca38: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4695;

    // 0x141a8ca3c: sub rdx, rdi
    rdx = t173;

    // 0x141a8ca3f: sub rdx, rax
    rdx = v6377;

    // 0x141a8ca4a: add rdx, rax
    rdx = v6371;

    // 0x141a8ca4d: add rdx, rdi
    rdx = v6327;

    // 0x141a8ca5b: mov rax, r13
    rax = v5950;

    // 0x141a8ca80: or rcx, rax
    rcx = v6482;

    // 0x141a8ca83: mov rax, qword ptr [rbp - 0xb0]
    rax = v4721;

    // 0x141a8ca8a: sub rax, rcx
    rax = v6505;

    // 0x141a8ca91: or r15, r8
    r15 = v6222;

    // 0x141a8ca98: add r15, rcx
    r15 = v6498;

    // 0x141a8ca9b: mov rax, qword ptr [rbp - 0x68]
    rax = v2982;

    // 0x141a8cabc: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4747;

    // 0x141a8cacb: mov rcx, qword ptr [rbp - 8]
    rcx = v5956;

    // 0x141a8cadb: mov rsi, r12
    rsi = v6582;

    // 0x141a8cae8: mov rdi, rcx
    rdi = v6595;

    // 0x141a8cb19: mov r8, r12
    r8 = v6582;

    // 0x141a8cb20: mov rsi, rcx
    rsi = v6595;

    // 0x141a8cb78: mov rsi, rbx
    rsi = v6881;

    // 0x141a8cb82: mov rcx, rsi
    rcx = v6899;

    // 0x141a8cb89: mov rdx, rsi
    rdx = v6899;

    // 0x141a8cb9d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3664;

    // 0x141a8cba4: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4231;

    // 0x141a8cbc0: mov rsi, rbx
    rsi = v6881;

    // 0x141a8cbca: mov rcx, rsi
    rcx = v6967;

    // 0x141a8cbd1: mov rdi, rsi
    rdi = v6967;

    // 0x141a8cbfc: mov rsi, rbx
    rsi = v6881;

    // 0x141a8cc06: mov rcx, rsi
    rcx = v7034;

    // 0x141a8cc0d: mov r8, rsi
    r8 = v7034;

    // 0x141a8cc14: shr r8, cl
    r8 = v7049;

    // 0x141a8cc3f: mov rcx, rbx
    rcx = v7099;

    // 0x141a8cc46: mov r8, rbx
    r8 = v7099;

    // 0x141a8cc6f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x141a8cc73: mov r13, qword ptr [rbp - 0x50]
    r13 = v6182;

    // 0x141a8cc7e: mov rax, qword ptr [rbp - 0x10]
    rax = v6416;

    // 0x141a8cc90: mov rax, r12
    rax = v6582;

    // 0x141a8cc99: or rcx, rax
    rcx = v7230;

    // 0x141a8ccaa: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6565;

    // 0x141a8ccae: add rdx, qword ptr [rbp - 0x88]
    rdx = v6113;

    // 0x141a8ccbf: mov rcx, rdi
    rcx = v7260;

    // 0x141a8ccc8: mov r8, qword ptr [rbp - 0x28]
    r8 = v5469;

    // 0x141a8ccd0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2818;

    // 0x141a8ccd7: sub rsi, rax
    rsi = v7288;

    // 0x141a8cce4: sub rcx, rax
    rcx = v7312;

    // 0x141a8cce7: add rax, rdx
    rax = v7252;

    // 0x141a8ccea: mov rdx, rsi
    rdx = v7304;

    // 0x141a8cced: mov r9, qword ptr [rbp - 0x20]
    r9 = v5497;

    // 0x141a8ccf5: sub rcx, rdx
    rcx = v7320;

    // 0x141a8ccf8: sub rsi, rdx
    rsi = v7304;

    // 0x141a8ccfb: add rax, rdx
    rax = v7328;

    // 0x141a8ccfe: mov r15, qword ptr [rbp - 0x70]
    r15 = v5838;

    // 0x141a8cd06: sub rsi, rcx
    rsi = v7352;

    // 0x141a8cd09: add rax, rcx
    rax = v7360;

    // 0x141a8cd19: mov r10, qword ptr [rbp - 0x58]
    r10 = v6015;

    // 0x141a8cd21: add rcx, rsi
    rcx = v7392;

    // 0x141a8cd2b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5950;

    // 0x141a8cd32: mov rax, qword ptr [rbp - 8]
    rax = v5956;

    // 0x141a8cd36: sub rdx, rax
    rdx = v7425;

    // 0x141a8cd3e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4734;

    // 0x141a8cd45: sub rcx, rax
    rcx = v7441;

    // 0x141a8cd48: add rax, rdx
    rax = v7437;

    // 0x141a8cd4b: sub rcx, rdx
    rcx = v7443;

    // 0x141a8cd53: add rcx, rax
    rcx = v7451;

    // 0x141a8cd5d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4492;

    // 0x141a8cd64: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4669;

    // 0x141a8cd68: lea rcx, [rdi + rsi]
    rcx = t174;

    // 0x141a8cd76: sub rax, rcx
    rax = t175;

    // 0x141a8cd7d: sub r12, rcx
    r12 = t176;

    // 0x141a8cd80: sub r12, rax
    r12 = v7510;

    // 0x141a8cd8d: add rdx, r12
    rdx = t177;

    // 0x141a8cd90: add rsi, rax
    rsi = v7490;

    // 0x141a8cd93: sub r14, rsi
    r14 = t178;

    // 0x141a8cd9a: sub r14, rdx
    r14 = v7544;

    // 0x141a8cda7: add rsi, r14
    rsi = t179;

    // 0x141a8cdaa: add rax, rcx
    rax = v7494;

    // 0x141a8cdad: add rax, rdx
    rax = v7574;

    // 0x141a8cdba: add rcx, rax
    rcx = t180;

    // 0x141a8cdc1: mov r14, r10
    r14 = v7400;

    // 0x141a8cdc4: add rcx, rsi
    rcx = v7592;

    // 0x141a8cdd8: mov r11, qword ptr [rbp - 0x80]
    r11 = v3176;

    // 0x141a8cddf: add rax, qword ptr [rbp - 0xc0]
    rax = t181;

    // 0x141a8cdf7: add rcx, rax
    rcx = v7647;

    // 0x141a8ce0b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4769;

    // 0x141a8ce12: imul rax, rcx
    rax = t182;

    // 0x141a8ce20: imul rdx, rcx
    rdx = t183;

    // 0x141a8ce2e: add rcx, rdx
    rcx = t184;

    // 0x141a8ce36: sub rdx, rcx
    rdx = v7688;

    // 0x141a8ce43: add rsi, rdx
    rsi = t185;

    // 0x141a8ce4b: sub rdx, rsi
    rdx = v7706;

    // 0x141a8ce58: add rdi, rdx
    rdi = t186;

    // 0x141a8ce5b: add rdi, 0x11bfc
    rdi = t187;

    // 0x141a8ce66: sub rdx, rdi
    rdx = v7728;

    // 0x141a8ce73: add r8, rdx
    r8 = t188;

    // 0x141a8ce7a: sub rdx, r8
    rdx = v7758;

    // 0x141a8ce87: add r9, rdx
    r9 = t189;

    // 0x141a8ce8e: sub rdx, r9
    rdx = v7780;

    // 0x141a8ce9b: add r10, rdx
    r10 = t190;

    // 0x141a8cea2: add rax, r11
    rax = t191;

    // 0x141a8cea5: add rax, rcx
    rax = v7824;

    // 0x141a8cea8: add rax, rsi
    rax = v7832;

    // 0x141a8ceab: add rax, rdi
    rax = v7840;

    // 0x141a8ceae: add rax, r8
    rax = v7848;

    // 0x141a8ceb1: add rax, r9
    rax = v7856;

    // 0x141a8ceb4: add rax, r10
    rax = v7864;

    // 0x141a8cec1: add rcx, rax
    rcx = t192;

    // 0x141a8cec4: add rcx, r13
    rcx = t193;

    // 0x141a8cec7: mov r12, rbx
    r12 = v7176;

    // 0x141a8ced1: pop rbp
    rbp = v2057;

    // 0x14041b8c0: mov rsp, r12
    rsp = v7898;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6317;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7202;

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
    r9 = v6537;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7406;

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
    rdx = v7471;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7932;

    // 0x14014ff7b: mov rax, rcx
    rax = v7926;

    // 0x14014ff88: mov r10, rsi
    r10 = v8060;

    // 0x14014ff8b: imul r10, r8
    r10 = t194;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8068;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t195;

    // 0x14014ff96: mov rcx, r10
    rcx = v8068;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t196;

    // 0x14014ff9d: shr rbx, cl
    rbx = t197;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7982;

    // 0x14014ffa3: xor rbx, r10
    rbx = t198;

    // 0x14014ffa6: imul rbx, r8
    rbx = t199;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t200;

    // 0x14014ffb1: or rax, r9
    rax = v7956;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t201;

    // 0x14014ffc9: neg rcx
    rcx = t202;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t203;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t204;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t205;

    // 0x14014fff8: imul rdx, rbx
    rdx = t206;

    // 0x140150003: sub r9, rdx
    r9 = t207;

    // 0x140150006: mov rdx, rax
    rdx = v8124;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee77 = t215;
    *(uint8_t*)0x7fff001fee76 = t216;
    *(uint8_t*)0x7fff001fee75 = t217;
    *(uint8_t*)0x7fff001fee74 = t218;
    *(uint8_t*)0x7fff001fee73 = t219;
    *(uint8_t*)0x7fff001fee72 = t220;
    *(uint8_t*)0x7fff001fee71 = t221;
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
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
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
    *(uint8_t*)0x7fff001feecf = t229;
    *(uint8_t*)0x7fff001feece = t230;
    *(uint8_t*)0x7fff001feecd = t231;
    *(uint8_t*)0x7fff001feecc = t232;
    *(uint8_t*)0x7fff001feecb = t233;
    *(uint8_t*)0x7fff001feeca = t234;
    *(uint8_t*)0x7fff001feec9 = t235;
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
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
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
    *(uint8_t*)0x7fff001fef2f = t243;
    *(uint8_t*)0x7fff001fef2e = t244;
    *(uint8_t*)0x7fff001fef2d = t245;
    *(uint8_t*)0x7fff001fef2c = t246;
    *(uint8_t*)0x7fff001fef2b = t247;
    *(uint8_t*)0x7fff001fef2a = t248;
    *(uint8_t*)0x7fff001fef29 = t249;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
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
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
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
    *(uint8_t*)0x7fff001fef97 = t271;
    *(uint8_t*)0x7fff001fef96 = t272;
    *(uint8_t*)0x7fff001fef95 = t273;
    *(uint8_t*)0x7fff001fef94 = t274;
    *(uint8_t*)0x7fff001fef93 = t275;
    *(uint8_t*)0x7fff001fef92 = t276;
    *(uint8_t*)0x7fff001fef91 = t277;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t278;
    *(uint8_t*)0x7fff001fef9e = t279;
    *(uint8_t*)0x7fff001fef9d = t280;
    *(uint8_t*)0x7fff001fef9c = t281;
    *(uint8_t*)0x7fff001fef9b = t282;
    *(uint8_t*)0x7fff001fef9a = t283;
    *(uint8_t*)0x7fff001fef99 = t284;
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
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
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

    // 0x1403dda59: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142974412: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142974420: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142974435: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141a8befc: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a8bf0f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x141a8bf1b: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x141a8bf3c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfb49a5a067bd18ec;

    // 0x141a8bf53: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x141a8bf6e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2900;

    // 0x141a8bf7f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xce560ebee97f0b2e;

    // 0x141a8bf9a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2956;

    // 0x141a8bfb2: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2982;

    // 0x141a8bfde: mov esi, r13d
    *(bytes<0>*)<sym> = t299;

    // 0x141a8bfe1: and esi, edx
    *(bytes<0>*)<sym> = t300;

    // 0x141a8bfe3: lea eax, [r13 + 0x598]
    *(bytes<0>*)<sym> = t301;

    // 0x141a8bfea: and eax, edx
    *(bytes<0>*)<sym> = t302;

    // 0x141a8bff3: mov ebx, edi
    *(bytes<0>*)<sym> = t303;

    // 0x141a8bff5: and ebx, edx
    *(bytes<0>*)<sym> = t304;

    // 0x141a8bff7: cmp eax, esi
    *(bytes<0>*)<sym> = t305;

    // 0x141a8bff9: adc edi, 0
    *(bytes<0>*)<sym> = t306;

    // 0x141a8bffc: and edx, edi
    *(bytes<0>*)<sym> = t307;

    // 0x141a8c00c: cmp edx, ebx
    *(bytes<0>*)<sym> = t308;

    // 0x141a8c00e: adc esi, 0
    *(bytes<0>*)<sym> = t309;

    // 0x141a8c066: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3265;

    // 0x141a8c08e: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3176;

    // 0x141a8c0d3: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3259;

    // 0x141a8c0e3: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x87ccf9cc1ca4b18c;

    // 0x141a8c109: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v3432;

    // 0x141a8c110: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3499;

    // 0x141a8c141: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3372;

    // 0x141a8c190: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x5d;
    *(uint8_t*)0x7fff001fed46 = 0xe0;
    *(uint8_t*)0x7fff001fed45 = 0x17;
    *(uint8_t*)0x7fff001fed44 = 0x6a;
    *(uint8_t*)0x7fff001fed43 = 0x30;
    *(uint8_t*)0x7fff001fed42 = 0x98;
    *(uint8_t*)0x7fff001fed41 = 0x7b;
    *(uint64_t*)0x7fff001fed40 = v3664;

    // 0x141a8c1a1: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x141a8c252: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141a8c259: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c261: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c29b: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c2ac: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c2b4: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c2bf: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c2f0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x49;
    *(uint8_t*)0x7fff001fed4e = 0x42;
    *(uint8_t*)0x7fff001fed4d = 0xc9;
    *(uint8_t*)0x7fff001fed4c = 0xeb;
    *(uint8_t*)0x7fff001fed4b = 0xb2;
    *(uint8_t*)0x7fff001fed4a = 0xaf;
    *(uint8_t*)0x7fff001fed49 = 0x30;
    *(uint64_t*)0x7fff001fed48 = v4163;

    // 0x141a8c326: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v4231;

    // 0x141a8c40b: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t310;
    *(uint8_t*)0x7fff001fed56 = t311;
    *(uint8_t*)0x7fff001fed55 = t312;
    *(uint8_t*)0x7fff001fed54 = t313;
    *(uint8_t*)0x7fff001fed53 = t314;
    *(uint8_t*)0x7fff001fed52 = t315;
    *(uint8_t*)0x7fff001fed51 = t316;
    *(uint64_t*)0x7fff001fed50 = v4492;

    // 0x141a8c463: cmp r9, rcx
    *(bytes<0>*)<sym> = t317;

    // 0x141a8c4a2: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x98;
    *(uint8_t*)0x7fff001fedfe = 0xf9;
    *(uint8_t*)0x7fff001fedfd = 0x90;
    *(uint8_t*)0x7fff001fedfc = 0xea;
    *(uint8_t*)0x7fff001fedfb = 0x48;
    *(uint8_t*)0x7fff001fedfa = 0xf3;
    *(uint8_t*)0x7fff001fedf9 = 0xe9;
    *(uint64_t*)0x7fff001fedf8 = v4669;

    // 0x141a8c4aa: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t318;
    *(uint8_t*)0x7fff001fed96 = t319;
    *(uint8_t*)0x7fff001fed95 = t320;
    *(uint8_t*)0x7fff001fed94 = t321;
    *(uint8_t*)0x7fff001fed93 = t322;
    *(uint8_t*)0x7fff001fed92 = t323;
    *(uint8_t*)0x7fff001fed91 = t324;
    *(uint64_t*)0x7fff001fed90 = v4682;

    // 0x141a8c4b5: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
    *(uint64_t*)0x7fff001fee20 = v4695;

    // 0x141a8c4c0: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t332;
    *(uint8_t*)0x7fff001fed8e = t333;
    *(uint8_t*)0x7fff001fed8d = t334;
    *(uint8_t*)0x7fff001fed8c = t335;
    *(uint8_t*)0x7fff001fed8b = t336;
    *(uint8_t*)0x7fff001fed8a = t337;
    *(uint8_t*)0x7fff001fed89 = t338;
    *(uint64_t*)0x7fff001fed88 = v4708;

    // 0x141a8c4ce: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t339;
    *(uint8_t*)0x7fff001fed86 = t340;
    *(uint8_t*)0x7fff001fed85 = t341;
    *(uint8_t*)0x7fff001fed84 = t342;
    *(uint8_t*)0x7fff001fed83 = t343;
    *(uint8_t*)0x7fff001fed82 = t344;
    *(uint8_t*)0x7fff001fed81 = t345;
    *(uint64_t*)0x7fff001fed80 = v4721;

    // 0x141a8c4dc: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t346;
    *(uint8_t*)0x7fff001fed6e = t347;
    *(uint8_t*)0x7fff001fed6d = t348;
    *(uint8_t*)0x7fff001fed6c = t349;
    *(uint8_t*)0x7fff001fed6b = t350;
    *(uint8_t*)0x7fff001fed6a = t351;
    *(uint8_t*)0x7fff001fed69 = t352;
    *(uint64_t*)0x7fff001fed68 = v4734;

    // 0x141a8c4ea: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xfb;
    *(uint8_t*)0x7fff001fed7e = 0xe2;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xb9;
    *(uint8_t*)0x7fff001fed7b = 0xb;
    *(uint8_t*)0x7fff001fed7a = 0x89;
    *(uint8_t*)0x7fff001fed79 = 0x6d;
    *(uint64_t*)0x7fff001fed78 = v4747;

    // 0x141a8c4fc: and r10d, esi
    *(bytes<0>*)<sym> = t353;

    // 0x141a8c4ff: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t354;
    *(uint8_t*)0x7fff001fed66 = t355;
    *(uint8_t*)0x7fff001fed65 = t356;
    *(uint8_t*)0x7fff001fed64 = t357;
    *(uint8_t*)0x7fff001fed63 = t358;
    *(uint8_t*)0x7fff001fed62 = t359;
    *(uint8_t*)0x7fff001fed61 = t360;
    *(uint64_t*)0x7fff001fed60 = v4769;

    // 0x141a8c597: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4942;

    // 0x141a8c5ef: cmp r10, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x141a8c606: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5064;

    // 0x141a8c701: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t362;
    *(uint8_t*)0x7fff001fed9e = t363;
    *(uint8_t*)0x7fff001fed9d = t364;
    *(uint8_t*)0x7fff001fed9c = t365;
    *(uint8_t*)0x7fff001fed9b = t366;
    *(uint8_t*)0x7fff001fed9a = t367;
    *(uint8_t*)0x7fff001fed99 = t368;
    *(uint64_t*)0x7fff001fed98 = v4258;

    // 0x141a8c754: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5469;

    // 0x141a8c76d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5497;

    // 0x141a8c7a0: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t369;
    *(uint8_t*)0x7fff001fed76 = t370;
    *(uint8_t*)0x7fff001fed75 = t371;
    *(uint8_t*)0x7fff001fed74 = t372;
    *(uint8_t*)0x7fff001fed73 = t373;
    *(uint8_t*)0x7fff001fed72 = t374;
    *(uint8_t*)0x7fff001fed71 = t375;
    *(uint64_t*)0x7fff001fed70 = v5568;

    // 0x141a8c88e: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5838;

    // 0x141a8c8dc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfe9c165396ec23ac;

    // 0x141a8c903: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5956;

    // 0x141a8c988: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xf7;
    *(uint8_t*)0x7fff001fedae = 0xb5;
    *(uint8_t*)0x7fff001fedad = 0xb1;
    *(uint8_t*)0x7fff001fedac = 0x66;
    *(uint8_t*)0x7fff001fedab = 0xac;
    *(uint8_t*)0x7fff001fedaa = 0x34;
    *(uint8_t*)0x7fff001feda9 = 0x1a;
    *(uint64_t*)0x7fff001feda8 = v6113;

    // 0x141a8c98f: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6015;

    // 0x141a8c9b3: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t376;
    *(uint8_t*)0x7fff001fede6 = t377;
    *(uint8_t*)0x7fff001fede5 = t378;
    *(uint8_t*)0x7fff001fede4 = t379;
    *(uint8_t*)0x7fff001fede3 = t380;
    *(uint8_t*)0x7fff001fede2 = t381;
    *(uint8_t*)0x7fff001fede1 = t382;
    *(uint64_t*)0x7fff001fede0 = v6182;

    // 0x141a8ca46: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6364;

    // 0x141a8ca50: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
    *(uint64_t*)0x7fff001fee20 = v6416;

    // 0x141a8ca54: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5950;

    // 0x141a8ca8d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6222;

    // 0x141a8cab3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6565;

    // 0x141a8caf2: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8cafb: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8cb29: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8cb31: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8cb43: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8cbab: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6932;

    // 0x141a8cc77: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = t390;
    *(uint8_t*)0x7fff001fee46 = t391;
    *(uint8_t*)0x7fff001fee45 = t392;
    *(uint8_t*)0x7fff001fee44 = t393;
    *(uint8_t*)0x7fff001fee43 = t394;
    *(uint8_t*)0x7fff001fee42 = t395;
    *(uint8_t*)0x7fff001fee41 = t396;
    *(uint64_t*)0x7fff001fee40 = v7178;

    // 0x141a8cc7a: mov qword ptr [rbx + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6317;

    // 0x141a8cc82: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t397;
    *(uint8_t*)0x7fff001fee76 = t398;
    *(uint8_t*)0x7fff001fee75 = t399;
    *(uint8_t*)0x7fff001fee74 = t400;
    *(uint8_t*)0x7fff001fee73 = t401;
    *(uint8_t*)0x7fff001fee72 = t402;
    *(uint8_t*)0x7fff001fee71 = t403;
    *(uint64_t*)0x7fff001fee70 = v7202;

    // 0x141a8cc86: mov qword ptr [rbx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6537;

    // 0x141a8cd24: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7406;

    // 0x141a8cd56: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7471;

    // 0x141a8cdc7: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t404;
    *(uint8_t*)0x7fff001fefde = t405;
    *(uint8_t*)0x7fff001fefdd = t406;
    *(uint8_t*)0x7fff001fefdc = t407;
    *(uint8_t*)0x7fff001fefdb = t408;
    *(uint8_t*)0x7fff001fefda = t409;
    *(uint8_t*)0x7fff001fefd9 = t410;
    *(uint64_t*)0x7fff001fefd8 = v7606;

    // 0x141a8cdfa: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7659;

    // 0x14041b8c3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xb8;
    *(uint64_t*)0x7fff001fee38 = 0x14041b8c8;

    // 0x14041b8d0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xb8;
    *(uint64_t*)0x7fff001feff8 = 0x14041b8d4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t411;
    *(uint8_t*)0x7fff001feff6 = t412;
    *(uint8_t*)0x7fff001feff5 = t413;
    *(uint8_t*)0x7fff001feff4 = t414;
    *(uint8_t*)0x7fff001feff3 = t415;
    *(uint8_t*)0x7fff001feff2 = t416;
    *(uint8_t*)0x7fff001feff1 = t417;
    *(uint64_t*)0x7fff001feff0 = v7938;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t418;
    *(uint8_t*)0x7fff001fefee = t419;
    *(uint8_t*)0x7fff001fefed = t420;
    *(uint8_t*)0x7fff001fefec = t421;
    *(uint8_t*)0x7fff001fefeb = t422;
    *(uint8_t*)0x7fff001fefea = t423;
    *(uint8_t*)0x7fff001fefe9 = t424;
    *(uint64_t*)0x7fff001fefe8 = v7946;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t425;
    *(uint8_t*)0x7fff001fefe6 = t426;
    *(uint8_t*)0x7fff001fefe5 = t427;
    *(uint8_t*)0x7fff001fefe4 = t428;
    *(uint8_t*)0x7fff001fefe3 = t429;
    *(uint8_t*)0x7fff001fefe2 = t430;
    *(uint8_t*)0x7fff001fefe1 = t431;
    *(uint64_t*)0x7fff001fefe0 = v7978;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t432;
    *(uint8_t*)0x7fff001fefde = t433;
    *(uint8_t*)0x7fff001fefdd = t434;
    *(uint8_t*)0x7fff001fefdc = t435;
    *(uint8_t*)0x7fff001fefdb = t436;
    *(uint8_t*)0x7fff001fefda = t437;
    *(uint8_t*)0x7fff001fefd9 = t438;
    *(uint64_t*)0x7fff001fefd8 = v7976;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25cb0: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x4;
```
