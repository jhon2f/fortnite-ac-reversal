# Devirtualized pseudocode — chain bdll_1803c83bc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c83bc` |
| seed | `0x4d52841acb095dfc` |
| insns_emulated | `4000` |
| expected_insns | `1045` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180c8cf92` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3532 |
| raw mem_writes | 3734 |
| stmts after lifting | 7266 |
| constant-only writes before fold | 4814 |
| constant-only writes after fold  | 4814 |
| byte-stores coalesced | 402 |
| stmts killed by DCE | 3840 |
| CSE duplicate RHS avoided | 40 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xcf
   rcx = 0x0
   rdx = 0x7643a5282b3adf2f
   r12 = 0x3e45598b60bb6f88
   r13 = 0x7121a73d2c4b7ab8
   rsp = 0x7fff001fec30
   rip = 0x180c8cf95
```

## CSE common sub-expressions

```
    t1 = (v3847 & v3845)
    t2 = (v3856 + v3832)
    t3 = (v3860 & v3845)
    t4 = (v3832 >> 0x2a)
    t5 = zext<?>(v3891)
    t6 = (v3892 << 0x2a)
    t7 = (v3900 | v3862)
    t8 = (v3916 ^ v3914)
    t9 = (v3918 * v3914)
   t10 = (v3929 >> 0x3c)
   t11 = (v3938 >> 0x20)
   t12 = (v3940 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
   t13 = (v3947 ^ v3925)
   t14 = (v3974 ^ v3961)
   t15 = (v3976 * v3961)
   t16 = (v3987 >> 0x3c)
   t17 = (v3996 >> 0x20)
   t18 = (v3998 >> (zext<64>(extract<7:0>(v3989)) & 0x3f))
   t19 = (v3954 * v3914)
   t20 = (v4005 ^ v3983)
   t21 = (v4016 * v3961)
   t22 = (v4023 ^ v4012)
   t23 = (v4036 ^ v4027)
   t24 = concat(0x0, ((v4050 == 1) ? 0x1 : 0x0))
   t25 = (v4080 ^ v4078)
   t26 = (v4082 * v4078)
   t27 = (v4093 >> 0x3c)
   t28 = (v4102 >> 0x20)
   t29 = (v4104 >> (zext<64>(extract<7:0>(v4095)) & 0x3f))
   t30 = (v4111 ^ v4089)
   t31 = (v4118 * v4078)
   t32 = (v4125 ^ v4034)
   t33 = (v4147 ^ v4129)
   t34 = concat(0x0, ((v4161 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4176)
   t36 = (v4188 ^ v4186)
   t37 = (v4190 * v4186)
   t38 = (v4201 >> 0x3c)
   t39 = (v4210 >> 0x20)
   t40 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t41 = (v4219 ^ v4197)
   t42 = (v4226 * v4186)
   t43 = zext<?>(v4237)
   t44 = concat(extract<63:8>(v4238), (((v4050 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)))
   t45 = concat(extract<63:8>(v4238), 0x0)
   t46 = (v4233 ^ v4034)
   t47 = (v4261 ^ v4254)
   t48 = concat(0x0, ((v4275 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4290)
   t50 = (v5146 - v4855)
   t51 = (v5159 - v5128)
   t52 = (v5177 + v5175)
   t53 = (v5128 + v4855)
   t54 = (v5867 ^ v5865)
   t55 = (v5869 * v5865)
   t56 = (v5880 >> 0x3c)
   t57 = (v5889 >> 0x20)
   t58 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
   t59 = (v5898 ^ v5876)
   t60 = (v5905 * v5865)
   t61 = (v5912 ^ v4034)
   t62 = (v5969 + v5961)
   t63 = (v6155 - v6157)
   t64 = (v6228 & 0xffffffffffffff00)
   t65 = (v6245 - v6237)
   t66 = (v6226 - v6261)
   t67 = (v6311 ^ v6309)
   t68 = (v6313 * v6309)
   t69 = (v6324 >> 0x3c)
   t70 = (v6333 >> 0x20)
   t71 = (v6335 >> (zext<64>(extract<7:0>(v6326)) & 0x3f))
   t72 = (v3907 ^ v6357)
   t73 = (v6359 * v6357)
   t74 = (v6370 >> 0x3c)
   t75 = (v6379 >> 0x20)
   t76 = (v6381 >> (zext<64>(extract<7:0>(v6372)) & 0x3f))
   t77 = (v6342 ^ v6320)
   t78 = (v6395 * v6309)
   t79 = (v6388 ^ v6366)
   t80 = (v6406 * v6357)
   t81 = (v6413 ^ v6402)
   t82 = (v6435 - v6349)
   t83 = (v6437 + v6445)
   t84 = (v6463 ^ v6417)
   t85 = (v6465 - v6349)
   t86 = (v6488 + v6480)
   t87 = (v6551 - v6544)
   t88 = (v6561 + v6553)
   t89 = (v6700 | v4045)
   t90 = (v6709 - v6711)
   t91 = (v6702 | v4270)
   t92 = concat(extract<63:8>(v6534), ((v6726 == 0) ? 0x1 : 0x0))
   t93 = concat(extract<63:8>(v6534), (((v6726 == 0) ? 0x1 : 0x0) | 0x1))
   t94 = zext<?>(v6786)
   t95 = (v6837 ^ v6417)
   t96 = (v6846 + v6839)
   t97 = (v6848 + v6856)
   t98 = (v6869 & v6860)
   t99 = (v6848 >> 0x2a)
  t100 = zext<?>(v6904)
  t101 = (v6905 << 0x2a)
  t102 = (v6922 + v6913)
  t103 = zext<?>(v7520)
  t104 = zext<?>(v7532)
  t105 = zext<?>(v8227)
  t106 = (v9271 ^ v9269)
  t107 = (v9273 * v9269)
  t108 = (v9284 >> 0x3c)
  t109 = (v9293 >> 0x20)
  t110 = (v9295 >> (zext<64>(extract<7:0>(v9286)) & 0x3f))
  t111 = (v9302 ^ v9280)
  t112 = (v9318 ^ v9316)
  t113 = (v9320 * v9316)
  t114 = (v9331 >> 0x3c)
  t115 = (v9340 >> 0x20)
  t116 = (v9342 >> (zext<64>(extract<7:0>(v9333)) & 0x3f))
  t117 = (v9309 * v9269)
  t118 = (v9349 ^ v9327)
  t119 = (v9360 * v9316)
  t120 = (v9386 + v8351)
  t121 = (v9356 ^ v9380)
  t122 = concat(0x7fff001ff0, ((v9458 == 1) ? 0x1 : 0x0))
  t123 = (v9468 ^ v9466)
  t124 = (v9481 * v9466)
  t125 = (v9492 >> 0x3c)
  t126 = (v9501 >> 0x20)
  t127 = (v9503 >> (zext<64>(extract<7:0>(v9494)) & 0x3f))
  t128 = (v9510 ^ v9488)
  t129 = (v9517 * v9466)
  t130 = (v9524 ^ v9448)
  t131 = concat(extract<63:8>(v8552), ((v9554 == 1) ? 0x1 : 0x0))
  t132 = (v9136 ^ v9562)
  t133 = (v9564 * v9562)
  t134 = (v9575 >> 0x3c)
  t135 = (v9584 >> 0x20)
  t136 = (v9586 >> (zext<64>(extract<7:0>(v9577)) & 0x3f))
  t137 = (v9593 ^ v9571)
  t138 = (v9600 * v9562)
  t139 = (v9607 ^ v9448)
  t140 = concat(0xeacaaad3aa7523, ((v9626 == 1) ? 0x1 : 0x0))
  t141 = concat(extract<63:8>(v8552), (((v9554 == 1) ? 0x1 : 0x0) & ((v9458 == 1) ? 0x1 : 0x0)))
  t142 = concat(extract<63:8>(v8552), ((((v9554 == 1) ? 0x1 : 0x0) & ((v9458 == 1) ? 0x1 : 0x0)) & ((v9626 == 1) ? 0x1 : 0x0)))
  t143 = zext<?>(v9673)
  t144 = (v10145 - v9404)
  t145 = concat(extract<63:8>(v8552), 0x1)
  t146 = (v10147 + v10359)
  t147 = (v10147 + v10363)
  t148 = (v10373 + v9404)
  t149 = (v10418 - v10414)
  t150 = (v10414 + v10375)
  t151 = (v10365 - v10857)
  t152 = (v10857 + v10375)
  t153 = (v12064 ^ v12060)
  t154 = (v12066 * v12060)
  t155 = (v12077 >> 0x3c)
  t156 = (v12086 >> 0x20)
  t157 = (v12088 >> (zext<64>(extract<7:0>(v12079)) & 0x3f))
  t158 = (v12095 ^ v12073)
  t159 = (v12114 * v12060)
  t160 = (v12127 ^ v12125)
  t161 = (v12129 * v12125)
  t162 = (v12140 >> 0x3c)
  t163 = (v12149 >> 0x20)
  t164 = (v12151 >> (zext<64>(extract<7:0>(v12142)) & 0x3f))
  t165 = (v12158 ^ v12136)
  t166 = (v12165 * v12125)
  t167 = (v12172 ^ v12121)
  t168 = concat(0xccf086e267fd77, ((v12229 == 1) ? 0x1 : 0x0))
  t169 = (v12239 ^ v12237)
  t170 = (v12241 * v12237)
  t171 = (v12252 >> 0x3c)
  t172 = (v12261 >> 0x20)
  t173 = (v12263 >> (zext<64>(extract<7:0>(v12254)) & 0x3f))
  t174 = (v12270 ^ v12248)
  t175 = (v12294 * v12237)
  t176 = (v12301 ^ v12121)
  t177 = concat(0x1802f3f, ((v12320 == 1) ? 0x1 : 0x0))
  t178 = (v12330 ^ v12328)
  t179 = (v12332 * v12328)
  t180 = (v12343 >> 0x3c)
  t181 = (v12352 >> 0x20)
  t182 = (v12354 >> (zext<64>(extract<7:0>(v12345)) & 0x3f))
  t183 = (v12361 ^ v12339)
  t184 = (v12383 * v12328)
  t185 = (v12390 ^ v12121)
  t186 = concat(0x7fff001ff0, ((v12409 == 1) ? 0x1 : 0x0))
  t187 = (v12062 ^ v12448)
  t188 = (v12450 * v12448)
  t189 = (v12461 >> 0x3c)
  t190 = (v12470 >> 0x20)
  t191 = (v12472 >> (zext<64>(extract<7:0>(v12463)) & 0x3f))
  t192 = (v12479 ^ v12457)
  t193 = (v12486 * v12448)
  t194 = (v12493 ^ v12121)
  t195 = (v12533 + v12525)
  t196 = (v12545 ^ v12543)
  t197 = (v12547 * v12543)
  t198 = (v12558 >> 0x3c)
  t199 = (v12567 >> 0x20)
  t200 = (v12569 >> (zext<64>(extract<7:0>(v12560)) & 0x3f))
  t201 = (v12576 ^ v12554)
  t202 = (v12583 * v12543)
  t203 = (v12590 ^ v9448)
  t204 = concat(0x1802f3f, (((v12320 == 1) ? 0x1 : 0x0) & ((v12229 == 1) ? 0x1 : 0x0)))
  t205 = concat(0x1802f3f, ((((v12320 == 1) ? 0x1 : 0x0) & ((v12229 == 1) ? 0x1 : 0x0)) & ((v12409 == 1) ? 0x1 : 0x0)))
  t206 = zext<?>(v12627)
  t207 = (v12701 + v12693)
  t208 = (v12764 * v12766)
  t209 = (v12766 + v12772)
  t210 = (v12768 - v12820)
  t211 = (v12824 + v12772)
  t212 = (v12774 - v12820)
  t213 = (v12868 + v12860)
  t214 = (v13451 * v13447)
  t215 = (v13453 + v13445)
  t216 = (v13465 * v13445)
  t217 = (v13471 * v13447)
  t218 = (v13467 + v13473)
  t219 = concat(0x0, ((v12229 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, (((v12229 == 1) ? 0x1 : 0x0) & ((v12409 == 1) ? 0x1 : 0x0)))
  t221 = concat(0x0, ((((v12229 == 1) ? 0x1 : 0x0) & ((v12409 == 1) ? 0x1 : 0x0)) & ((v12320 == 1) ? 0x1 : 0x0)))
  t222 = zext<?>(v13995)
  t223 = concat(0x0, ((v9458 == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, (((v9458 == 1) ? 0x1 : 0x0) & ((v9626 == 1) ? 0x1 : 0x0)))
  t225 = concat(0x0, ((((v9458 == 1) ? 0x1 : 0x0) & ((v9626 == 1) ? 0x1 : 0x0)) & ((v9554 == 1) ? 0x1 : 0x0)))
  t226 = zext<?>(v14031)
  t227 = concat(extract<63:8>(v13996), 0x0)
  t228 = concat(0x8e1e00, ((v12320 == 1) ? 0x1 : 0x0))
  t229 = concat(0x8e1e00, (((v12320 == 1) ? 0x1 : 0x0) & ((v12409 == 1) ? 0x1 : 0x0)))
  t230 = concat(0x8e1e00, ((((v12320 == 1) ? 0x1 : 0x0) & ((v12409 == 1) ? 0x1 : 0x0)) & ((v12229 == 1) ? 0x1 : 0x0)))
  t231 = zext<?>(v14436)
  t232 = concat(0xb1b87ccb1700, ((v9626 == 1) ? 0x1 : 0x0))
  t233 = concat(0xb1b87ccb1700, (((v9626 == 1) ? 0x1 : 0x0) & ((v9554 == 1) ? 0x1 : 0x0)))
  t234 = (v15225 - v15217)
  t235 = (v15235 + v15227)
  t236 = (v15249 - v15217)
  t237 = (v15269 + v15267)
  t238 = (v15776 * v13563)
  t239 = (v16252 - v16342)
  t240 = (v16532 + v16525)
  t241 = (v16548 + v16540)
  t242 = (v20306 - v20308)
  t243 = (v20367 + v20308)
  t244 = -(v20381)
  t245 = (v20533 + v20407)
  t246 = (v20569 + v20407)
  t247 = (v20547 + v20584)
  t248 = (v20620 + v20612)
  t249 = (v20666 + v20658)
  t250 = (v21365 + v16252)
  t251 = (v21367 + v21222)
  t252 = (v21375 >> 0x38)
  t253 = concat(extract<63:8>(v21628), (extract<7:0>(v21628) - 0xb6))
  t254 = zext<?>(v21653)
  t255 = concat(extract<63:16>(v21654), zext<16>((extract<7:0>(v21628) - 0xb6)))
  t256 = zext<?>(v21660)
  t257 = concat(extract<63:8>(v21661), ((extract<7:0>(v21628) - 0xb6) + 0xb6))
  t258 = -(v22050)
  t259 = (v22086 + v22076)
  t260 = (v22088 + v22084)
  t261 = (v22096 + v22104)
  t262 = (v22157 + v22147)
  t263 = (v22197 + v22187)
  t264 = (v22235 + v22227)
  t265 = (v22270 - v22272)
  t266 = (v22288 - v22284)
  t267 = (v22296 + v22304)
  t268 = (v22284 + v22272)
  t269 = (v22274 - v22284)
  t270 = (v22668 - v22670)
  t271 = (v22682 + v22670)
  t272 = (v22808 - v22810)
  t273 = (v22820 + v22810)
  t274 = (v23048 - v23008)
  t275 = (v23073 - v23008)
  t276 = (v23116 - v23088)
  t277 = (v23288 - v23143)
  t278 = (v23394 >> 0x30)
  t279 = (v23354 >> 0x20)
  t280 = concat(extract<63:8>(v23143), ((extract<7:0>(v21628) - 0xb6) + 0xb6))
  t281 = concat(0x0, (0x90 - ((extract<7:0>(v21628) - 0xb6) + 0xb6)))
  t282 = concat(0x0, ((extract<7:0>(v21628) - 0xb6) + 0xb6))
  t283 = concat(0x41b17d, (0x9e - ((extract<7:0>(v21628) - 0xb6) + 0xb6)))
  t284 = zext<?>(v23471)
  t285 = concat(extract<63:16>(v23472), 0x0)
  t286 = zext<?>(v23478)
  t287 = concat(0x0, (0xa4 - ((extract<7:0>(v21628) - 0xb6) + 0xb6)))
  t288 = zext<?>(v23636)
  t289 = concat(extract<63:16>(v23637), 0x0)
  t290 = zext<?>(v23645)
  t291 = zext<?>(v23656)
  t292 = concat(extract<63:16>(v23657), 0x0)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2050)
  t301 = extract<55:48>(v2050)
  t302 = extract<47:40>(v2050)
  t303 = extract<39:32>(v2050)
  t304 = extract<31:24>(v2050)
  t305 = extract<23:16>(v2050)
  t306 = extract<15:8>(v2050)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2054)
  t336 = extract<55:48>(v2054)
  t337 = extract<47:40>(v2054)
  t338 = extract<39:32>(v2054)
  t339 = extract<31:24>(v2054)
  t340 = extract<23:16>(v2054)
  t341 = extract<15:8>(v2054)
  t342 = extract<63:56>(v2051)
  t343 = extract<55:48>(v2051)
  t344 = extract<47:40>(v2051)
  t345 = extract<39:32>(v2051)
  t346 = extract<31:24>(v2051)
  t347 = extract<23:16>(v2051)
  t348 = extract<15:8>(v2051)
  t349 = extract<63:56>(v2247)
  t350 = extract<55:48>(v2247)
  t351 = extract<47:40>(v2247)
  t352 = extract<39:32>(v2247)
  t353 = extract<31:24>(v2247)
  t354 = extract<23:16>(v2247)
  t355 = extract<15:8>(v2247)
  t356 = extract<63:56>(v2058)
  t357 = extract<55:48>(v2058)
  t358 = extract<47:40>(v2058)
  t359 = extract<39:32>(v2058)
  t360 = extract<31:24>(v2058)
  t361 = extract<23:16>(v2058)
  t362 = extract<15:8>(v2058)
  t363 = extract<63:56>(v2053)
  t364 = extract<55:48>(v2053)
  t365 = extract<47:40>(v2053)
  t366 = extract<39:32>(v2053)
  t367 = extract<31:24>(v2053)
  t368 = extract<23:16>(v2053)
  t369 = extract<15:8>(v2053)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v3832)
  t378 = extract<55:48>(v3832)
  t379 = extract<47:40>(v3832)
  t380 = extract<39:32>(v3832)
  t381 = extract<31:24>(v3832)
  t382 = extract<23:16>(v3832)
  t383 = extract<15:8>(v3832)
  t384 = (v3862 - v3849)
  t385 = ((0x2cdc10 + extract<31:0>(v3869)) + zext<?>(v3885))
  t386 = extract<63:56>(v4045)
  t387 = extract<55:48>(v4045)
  t388 = extract<47:40>(v4045)
  t389 = extract<39:32>(v4045)
  t390 = extract<31:24>(v4045)
  t391 = extract<23:16>(v4045)
  t392 = extract<15:8>(v4045)
  t393 = extract<63:56>(v4034)
  t394 = extract<55:48>(v4034)
  t395 = extract<47:40>(v4034)
  t396 = extract<39:32>(v4034)
  t397 = extract<31:24>(v4034)
  t398 = extract<23:16>(v4034)
  t399 = extract<15:8>(v4034)
  t400 = extract<63:56>(v4156)
  t401 = extract<55:48>(v4156)
  t402 = extract<47:40>(v4156)
  t403 = extract<39:32>(v4156)
  t404 = extract<31:24>(v4156)
  t405 = extract<23:16>(v4156)
  t406 = extract<15:8>(v4156)
  t407 = extract<31:0>(v4174)
  t408 = ((v4161 == 1) ? 0x1 : 0x0)
  t409 = extract<31:0>(v4065)
  t410 = extract<63:56>(v4270)
  t411 = extract<55:48>(v4270)
  t412 = extract<47:40>(v4270)
  t413 = extract<39:32>(v4270)
  t414 = extract<31:24>(v4270)
  t415 = extract<23:16>(v4270)
  t416 = extract<15:8>(v4270)
  t417 = extract<31:0>(v4288)
  t418 = extract<63:56>(v4762)
  t419 = extract<55:48>(v4762)
  t420 = extract<47:40>(v4762)
  t421 = extract<39:32>(v4762)
  t422 = extract<31:24>(v4762)
  t423 = extract<23:16>(v4762)
  t424 = extract<15:8>(v4762)
  t425 = extract<63:56>(v4790)
  t426 = extract<55:48>(v4790)
  t427 = extract<47:40>(v4790)
  t428 = extract<39:32>(v4790)
  t429 = extract<31:24>(v4790)
  t430 = extract<23:16>(v4790)
  t431 = extract<15:8>(v4790)
  t432 = extract<63:56>(v4816)
  t433 = extract<55:48>(v4816)
  t434 = extract<47:40>(v4816)
  t435 = extract<39:32>(v4816)
  t436 = extract<31:24>(v4816)
  t437 = extract<23:16>(v4816)
  t438 = extract<15:8>(v4816)
  t439 = extract<63:56>(v4829)
  t440 = extract<55:48>(v4829)
  t441 = extract<47:40>(v4829)
  t442 = extract<39:32>(v4829)
  t443 = extract<31:24>(v4829)
  t444 = extract<23:16>(v4829)
  t445 = extract<15:8>(v4829)
  t446 = extract<63:56>(v4842)
  t447 = extract<55:48>(v4842)
  t448 = extract<47:40>(v4842)
  t449 = extract<39:32>(v4842)
  t450 = extract<31:24>(v4842)
  t451 = extract<23:16>(v4842)
  t452 = extract<15:8>(v4842)
  t453 = extract<63:56>(v4855)
  t454 = extract<55:48>(v4855)
  t455 = extract<47:40>(v4855)
  t456 = extract<39:32>(v4855)
  t457 = extract<31:24>(v4855)
  t458 = extract<23:16>(v4855)
  t459 = extract<15:8>(v4855)
  t460 = extract<63:56>(v6218)
  t461 = extract<55:48>(v6218)
  t462 = extract<47:40>(v6218)
  t463 = extract<39:32>(v6218)
  t464 = extract<31:24>(v6218)
  t465 = extract<23:16>(v6218)
  t466 = extract<15:8>(v6218)
  t467 = extract<63:56>(v6534)
  t468 = extract<55:48>(v6534)
  t469 = extract<47:40>(v6534)
  t470 = extract<39:32>(v6534)
  t471 = extract<31:24>(v6534)
  t472 = extract<23:16>(v6534)
  t473 = extract<15:8>(v6534)
  t474 = (((v6726 == 0) ? 0x1 : 0x0) | 0x1)
  t475 = zext<?>(v6785)
  t476 = (v6871 - v6862)
  t477 = ((extract<31:0>(v6889) + 0x1f) + zext<?>(v6898))
  t478 = extract<63:56>(v7024)
  t479 = extract<55:48>(v7024)
  t480 = extract<47:40>(v7024)
  t481 = extract<39:32>(v7024)
  t482 = extract<31:24>(v7024)
  t483 = extract<23:16>(v7024)
  t484 = extract<15:8>(v7024)
  t485 = extract<63:56>(v6809)
  t486 = extract<55:48>(v6809)
  t487 = extract<47:40>(v6809)
  t488 = extract<39:32>(v6809)
  t489 = extract<31:24>(v6809)
  t490 = extract<23:16>(v6809)
  t491 = extract<15:8>(v6809)
  t492 = (extract<31:0>(v7530) & extract<31:0>(v4174))
  t493 = extract<63:56>(v8089)
  t494 = extract<55:48>(v8089)
  t495 = extract<47:40>(v8089)
  t496 = extract<39:32>(v8089)
  t497 = extract<31:24>(v8089)
  t498 = extract<23:16>(v8089)
  t499 = extract<15:8>(v8089)
  t500 = extract<63:56>(v8093)
  t501 = extract<55:48>(v8093)
  t502 = extract<47:40>(v8093)
  t503 = extract<39:32>(v8093)
  t504 = extract<31:24>(v8093)
  t505 = extract<23:16>(v8093)
  t506 = extract<15:8>(v8093)
  t507 = extract<63:56>(v8109)
  t508 = extract<55:48>(v8109)
  t509 = extract<47:40>(v8109)
  t510 = extract<39:32>(v8109)
  t511 = extract<31:24>(v8109)
  t512 = extract<23:16>(v8109)
  t513 = extract<15:8>(v8109)
  t514 = extract<63:56>(v8067)
  t515 = extract<55:48>(v8067)
  t516 = extract<47:40>(v8067)
  t517 = extract<39:32>(v8067)
  t518 = extract<31:24>(v8067)
  t519 = extract<23:16>(v8067)
  t520 = extract<15:8>(v8067)
  t521 = extract<63:56>(v8101)
  t522 = extract<55:48>(v8101)
  t523 = extract<47:40>(v8101)
  t524 = extract<39:32>(v8101)
  t525 = extract<31:24>(v8101)
  t526 = extract<23:16>(v8101)
  t527 = extract<15:8>(v8101)
  t528 = extract<31:0>(v8081)
  t529 = extract<7:0>(v8081)
  t530 = extract<63:56>(v8348)
  t531 = extract<55:48>(v8348)
  t532 = extract<47:40>(v8348)
  t533 = extract<39:32>(v8348)
  t534 = extract<31:24>(v8348)
  t535 = extract<23:16>(v8348)
  t536 = extract<15:8>(v8348)
  t537 = extract<63:56>(v8073)
  t538 = extract<55:48>(v8073)
  t539 = extract<47:40>(v8073)
  t540 = extract<39:32>(v8073)
  t541 = extract<31:24>(v8073)
  t542 = extract<23:16>(v8073)
  t543 = extract<15:8>(v8073)
  t544 = extract<63:56>(v8345)
  t545 = extract<55:48>(v8345)
  t546 = extract<47:40>(v8345)
  t547 = extract<39:32>(v8345)
  t548 = extract<31:24>(v8345)
  t549 = extract<23:16>(v8345)
  t550 = extract<15:8>(v8345)
  t551 = extract<63:56>(v8360)
  t552 = extract<55:48>(v8360)
  t553 = extract<47:40>(v8360)
  t554 = extract<39:32>(v8360)
  t555 = extract<31:24>(v8360)
  t556 = extract<23:16>(v8360)
  t557 = extract<15:8>(v8360)
  t558 = extract<63:56>(v8357)
  t559 = extract<55:48>(v8357)
  t560 = extract<47:40>(v8357)
  t561 = extract<39:32>(v8357)
  t562 = extract<31:24>(v8357)
  t563 = extract<23:16>(v8357)
  t564 = extract<15:8>(v8357)
  t565 = extract<63:56>(v8095)
  t566 = extract<55:48>(v8095)
  t567 = extract<47:40>(v8095)
  t568 = extract<39:32>(v8095)
  t569 = extract<31:24>(v8095)
  t570 = extract<23:16>(v8095)
  t571 = extract<15:8>(v8095)
  t572 = extract<63:56>(v8552)
  t573 = extract<55:48>(v8552)
  t574 = extract<47:40>(v8552)
  t575 = extract<39:32>(v8552)
  t576 = extract<31:24>(v8552)
  t577 = extract<23:16>(v8552)
  t578 = extract<15:8>(v8552)
  t579 = extract<63:56>(v8351)
  t580 = extract<55:48>(v8351)
  t581 = extract<47:40>(v8351)
  t582 = extract<39:32>(v8351)
  t583 = extract<31:24>(v8351)
  t584 = extract<23:16>(v8351)
  t585 = extract<15:8>(v8351)
  t586 = extract<63:56>(v8113)
  t587 = extract<55:48>(v8113)
  t588 = extract<47:40>(v8113)
  t589 = extract<39:32>(v8113)
  t590 = extract<31:24>(v8113)
  t591 = extract<23:16>(v8113)
  t592 = extract<15:8>(v8113)
  t593 = extract<63:56>(v8123)
  t594 = extract<55:48>(v8123)
  t595 = extract<47:40>(v8123)
  t596 = extract<39:32>(v8123)
  t597 = extract<31:24>(v8123)
  t598 = extract<23:16>(v8123)
  t599 = extract<15:8>(v8123)
  t600 = (v9441 - v9450)
  t601 = ((v9458 == 1) ? 0x1 : 0x0)
  t602 = extract<63:56>(v9136)
  t603 = extract<55:48>(v9136)
  t604 = extract<47:40>(v9136)
  t605 = extract<39:32>(v9136)
  t606 = extract<31:24>(v9136)
  t607 = extract<23:16>(v9136)
  t608 = extract<15:8>(v9136)
  t609 = extract<63:56>(v9448)
  t610 = extract<55:48>(v9448)
  t611 = extract<47:40>(v9448)
  t612 = extract<39:32>(v9448)
  t613 = extract<31:24>(v9448)
  t614 = extract<23:16>(v9448)
  t615 = extract<15:8>(v9448)
  t616 = (v9528 - v9546)
  t617 = ((v9554 == 1) ? 0x1 : 0x0)
  t618 = (v9611 - v9618)
  t619 = ((v9626 == 1) ? 0x1 : 0x0)
  t620 = ((((v9554 == 1) ? 0x1 : 0x0) & ((v9458 == 1) ? 0x1 : 0x0)) & ((v9626 == 1) ? 0x1 : 0x0))
  t621 = zext<?>(v9672)
  t622 = extract<31:24>(v9673)
  t623 = extract<23:16>(v9673)
  t624 = extract<15:8>(v9673)
  t625 = extract<63:56>(v9823)
  t626 = extract<55:48>(v9823)
  t627 = extract<47:40>(v9823)
  t628 = extract<39:32>(v9823)
  t629 = extract<31:24>(v9823)
  t630 = extract<23:16>(v9823)
  t631 = extract<15:8>(v9823)
  t632 = extract<63:56>(v9849)
  t633 = extract<55:48>(v9849)
  t634 = extract<47:40>(v9849)
  t635 = extract<39:32>(v9849)
  t636 = extract<31:24>(v9849)
  t637 = extract<23:16>(v9849)
  t638 = extract<15:8>(v9849)
  t639 = extract<63:56>(v9862)
  t640 = extract<55:48>(v9862)
  t641 = extract<47:40>(v9862)
  t642 = extract<39:32>(v9862)
  t643 = extract<31:24>(v9862)
  t644 = extract<23:16>(v9862)
  t645 = extract<15:8>(v9862)
  t646 = extract<63:56>(v9875)
  t647 = extract<55:48>(v9875)
  t648 = extract<47:40>(v9875)
  t649 = extract<39:32>(v9875)
  t650 = extract<31:24>(v9875)
  t651 = extract<23:16>(v9875)
  t652 = extract<15:8>(v9875)
  t653 = (v12214 - v12221)
  t654 = ((v12229 == 1) ? 0x1 : 0x0)
  t655 = (v12305 - v12312)
  t656 = ((v12320 == 1) ? 0x1 : 0x0)
  t657 = (v12394 - v12401)
  t658 = extract<63:56>(v12433)
  t659 = extract<55:48>(v12433)
  t660 = extract<47:40>(v12433)
  t661 = extract<39:32>(v12433)
  t662 = extract<31:24>(v12433)
  t663 = extract<23:16>(v12433)
  t664 = extract<15:8>(v12433)
  t665 = extract<63:56>(v12497)
  t666 = extract<55:48>(v12497)
  t667 = extract<47:40>(v12497)
  t668 = extract<39:32>(v12497)
  t669 = extract<31:24>(v12497)
  t670 = extract<23:16>(v12497)
  t671 = extract<15:8>(v12497)
  t672 = extract<63:56>(v12594)
  t673 = extract<55:48>(v12594)
  t674 = extract<47:40>(v12594)
  t675 = extract<39:32>(v12594)
  t676 = extract<31:24>(v12594)
  t677 = extract<23:16>(v12594)
  t678 = extract<15:8>(v12594)
  t679 = ((((v12320 == 1) ? 0x1 : 0x0) & ((v12229 == 1) ? 0x1 : 0x0)) & ((v12409 == 1) ? 0x1 : 0x0))
  t680 = zext<?>(v12626)
  t681 = extract<63:56>(v12884)
  t682 = extract<55:48>(v12884)
  t683 = extract<47:40>(v12884)
  t684 = extract<39:32>(v12884)
  t685 = extract<31:24>(v12884)
  t686 = extract<23:16>(v12884)
  t687 = extract<15:8>(v12884)
  t688 = extract<63:56>(v13392)
  t689 = extract<55:48>(v13392)
  t690 = extract<47:40>(v13392)
  t691 = extract<39:32>(v13392)
  t692 = extract<31:24>(v13392)
  t693 = extract<23:16>(v13392)
  t694 = extract<15:8>(v13392)
  t695 = extract<63:56>(v13563)
  t696 = extract<55:48>(v13563)
  t697 = extract<47:40>(v13563)
  t698 = extract<39:32>(v13563)
  t699 = extract<31:24>(v13563)
  t700 = extract<23:16>(v13563)
  t701 = extract<15:8>(v13563)
  t702 = extract<63:56>(v13582)
  t703 = extract<55:48>(v13582)
  t704 = extract<47:40>(v13582)
  t705 = extract<39:32>(v13582)
  t706 = extract<31:24>(v13582)
  t707 = extract<23:16>(v13582)
  t708 = extract<15:8>(v13582)
  t709 = ((((v12229 == 1) ? 0x1 : 0x0) & ((v12409 == 1) ? 0x1 : 0x0)) & ((v12320 == 1) ? 0x1 : 0x0))
  t710 = zext<?>(v13994)
  t711 = ((((v9458 == 1) ? 0x1 : 0x0) & ((v9626 == 1) ? 0x1 : 0x0)) & ((v9554 == 1) ? 0x1 : 0x0))
  t712 = zext<?>(v14030)
  t713 = ((((v12320 == 1) ? 0x1 : 0x0) & ((v12409 == 1) ? 0x1 : 0x0)) & ((v12229 == 1) ? 0x1 : 0x0))
  t714 = zext<?>(v14435)
  t715 = extract<63:56>(v15480)
  t716 = extract<55:48>(v15480)
  t717 = extract<47:40>(v15480)
  t718 = extract<39:32>(v15480)
  t719 = extract<31:24>(v15480)
  t720 = extract<23:16>(v15480)
  t721 = extract<15:8>(v15480)
  t722 = extract<63:56>(v15778)
  t723 = extract<55:48>(v15778)
  t724 = extract<47:40>(v15778)
  t725 = extract<39:32>(v15778)
  t726 = extract<31:24>(v15778)
  t727 = extract<23:16>(v15778)
  t728 = extract<15:8>(v15778)
  t729 = extract<63:56>(v16161)
  t730 = extract<55:48>(v16161)
  t731 = extract<47:40>(v16161)
  t732 = extract<39:32>(v16161)
  t733 = extract<31:24>(v16161)
  t734 = extract<23:16>(v16161)
  t735 = extract<15:8>(v16161)
  t736 = extract<63:56>(v16174)
  t737 = extract<55:48>(v16174)
  t738 = extract<47:40>(v16174)
  t739 = extract<39:32>(v16174)
  t740 = extract<31:24>(v16174)
  t741 = extract<23:16>(v16174)
  t742 = extract<15:8>(v16174)
  t743 = extract<63:56>(v16226)
  t744 = extract<55:48>(v16226)
  t745 = extract<47:40>(v16226)
  t746 = extract<39:32>(v16226)
  t747 = extract<31:24>(v16226)
  t748 = extract<23:16>(v16226)
  t749 = extract<15:8>(v16226)
  t750 = extract<63:56>(v16239)
  t751 = extract<55:48>(v16239)
  t752 = extract<47:40>(v16239)
  t753 = extract<39:32>(v16239)
  t754 = extract<31:24>(v16239)
  t755 = extract<23:16>(v16239)
  t756 = extract<15:8>(v16239)
  t757 = extract<63:56>(v16252)
  t758 = extract<55:48>(v16252)
  t759 = extract<47:40>(v16252)
  t760 = extract<39:32>(v16252)
  t761 = extract<31:24>(v16252)
  t762 = extract<23:16>(v16252)
  t763 = extract<15:8>(v16252)
  t764 = extract<63:56>(v16278)
  t765 = extract<55:48>(v16278)
  t766 = extract<47:40>(v16278)
  t767 = extract<39:32>(v16278)
  t768 = extract<31:24>(v16278)
  t769 = extract<23:16>(v16278)
  t770 = extract<15:8>(v16278)
  t771 = extract<63:56>(v20371)
  t772 = extract<55:48>(v20371)
  t773 = extract<47:40>(v20371)
  t774 = extract<39:32>(v20371)
  t775 = extract<31:24>(v20371)
  t776 = extract<23:16>(v20371)
  t777 = extract<15:8>(v20371)
  t778 = extract<63:56>(v20680)
  t779 = extract<55:48>(v20680)
  t780 = extract<47:40>(v20680)
  t781 = extract<39:32>(v20680)
  t782 = extract<31:24>(v20680)
  t783 = extract<23:16>(v20680)
  t784 = extract<15:8>(v20680)
  t785 = extract<63:56>(v20765)
  t786 = extract<55:48>(v20765)
  t787 = extract<47:40>(v20765)
  t788 = extract<39:32>(v20765)
  t789 = extract<31:24>(v20765)
  t790 = extract<23:16>(v20765)
  t791 = extract<15:8>(v20765)
  t792 = extract<31:0>(v21635)
  t793 = extract<31:0>(v21656)
  t794 = extract<63:56>(v21769)
  t795 = extract<55:48>(v21769)
  t796 = extract<47:40>(v21769)
  t797 = extract<39:32>(v21769)
  t798 = extract<31:24>(v21769)
  t799 = extract<23:16>(v21769)
  t800 = extract<15:8>(v21769)
  t801 = ((extract<7:0>(v21628) - 0xb6) + 0xb6)
  t802 = extract<63:56>(v22249)
  t803 = extract<55:48>(v22249)
  t804 = extract<47:40>(v22249)
  t805 = extract<39:32>(v22249)
  t806 = extract<31:24>(v22249)
  t807 = extract<23:16>(v22249)
  t808 = extract<15:8>(v22249)
  t809 = extract<63:56>(v22340)
  t810 = extract<55:48>(v22340)
  t811 = extract<47:40>(v22340)
  t812 = extract<39:32>(v22340)
  t813 = extract<31:24>(v22340)
  t814 = extract<23:16>(v22340)
  t815 = extract<15:8>(v22340)
  t816 = extract<63:56>(v22647)
  t817 = extract<55:48>(v22647)
  t818 = extract<47:40>(v22647)
  t819 = extract<39:32>(v22647)
  t820 = extract<31:24>(v22647)
  t821 = extract<23:16>(v22647)
  t822 = extract<15:8>(v22647)
  t823 = extract<63:56>(v22686)
  t824 = extract<55:48>(v22686)
  t825 = extract<47:40>(v22686)
  t826 = extract<39:32>(v22686)
  t827 = extract<31:24>(v22686)
  t828 = extract<23:16>(v22686)
  t829 = extract<15:8>(v22686)
  t830 = extract<63:56>(v22824)
  t831 = extract<55:48>(v22824)
  t832 = extract<47:40>(v22824)
  t833 = extract<39:32>(v22824)
  t834 = extract<31:24>(v22824)
  t835 = extract<23:16>(v22824)
  t836 = extract<15:8>(v22824)
  t837 = extract<7:0>(v23396)
  t838 = extract<31:24>(v23354)
  t839 = extract<23:16>(v23354)
  t840 = extract<15:8>(v23354)
  t841 = extract<7:0>(v23354)
  t842 = extract<31:0>(v23354)
  t843 = extract<15:8>(v23414)
  t844 = extract<7:0>(v23414)
  t845 = extract<15:0>(v23414)
  t846 = extract<31:0>(v23463)
  t847 = extract<31:0>(v23474)
  t848 = extract<31:0>(v23597)
  t849 = extract<31:0>(v23641)
  t850 = extract<31:0>(v23648)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b93bd9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180991d9c: mov rbp, rsp
    rbp = v2770;

    // 0x180991da6: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180991dae: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180991dd1: mov rcx, rdx
    rcx = v2807;

    // 0x180991de4: mov r8, rdx
    r8 = v2838;

    // 0x180991e24: mov r14, rdi
    r14 = v2909;

    // 0x180991e45: mov rcx, rdi
    rcx = v2941;

    // 0x180991e48: or rcx, rdx
    rcx = v2954;

    // 0x180991e4f: imul r8, rcx
    r8 = v2846;

    // 0x180991e64: mov r13, rsi
    r13 = v2792;

    // 0x180991ea3: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180991eb5: mov rdi, r11
    rdi = v3082;

    // 0x180991eb8: xor rdi, rax
    rdi = v3084;

    // 0x180991ebf: mov rcx, rdi
    rcx = v3095;

    // 0x180991ec6: mov rdx, rdi
    rdx = v3095;

    // 0x180991ee1: mov r8, r11
    r8 = v3082;

    // 0x180991ee4: xor r8, rdi
    r8 = v3135;

    // 0x180991eeb: mov rcx, r8
    rcx = v3146;

    // 0x180991ef2: mov rsi, r8
    rsi = v3146;

    // 0x180991f06: mov r10, r11
    r10 = v3082;

    // 0x180991f09: xor r10, r9
    r10 = v3175;

    // 0x180991f10: mov rcx, r10
    rcx = v3186;

    // 0x180991f17: mov rax, r10
    rax = v3186;

    // 0x180991f39: mov r8, r11
    r8 = v3082;

    // 0x180991f3c: xor r8, rdi
    r8 = v3237;

    // 0x180991f43: mov rcx, r8
    rcx = v3248;

    // 0x180991f4a: mov r9, r8
    r9 = v3248;

    // 0x180991fcc: mov r8, r11
    r8 = v3082;

    // 0x180991fcf: xor r8, rdi
    r8 = v3440;

    // 0x180991fd6: mov rcx, r8
    rcx = v3451;

    // 0x180991fdd: mov rdx, r8
    rdx = v3451;

    // 0x180991ff4: mov r9, r11
    r9 = v3082;

    // 0x180991ff7: xor r9, r8
    r9 = v3487;

    // 0x180991ffe: mov rcx, r9
    rcx = v3498;

    // 0x180992005: mov rax, r9
    rax = v3498;

    // 0x180992043: mov rdi, r11
    rdi = v3082;

    // 0x180992046: xor rdi, rdx
    rdi = v3577;

    // 0x18099204d: mov rcx, rdi
    rcx = v3588;

    // 0x180992054: mov r8, rdi
    r8 = v3588;

    // 0x18099207e: mov r10, rdx
    r10 = v3663;

    // 0x180992092: mov rdi, r11
    rdi = v3082;

    // 0x180992095: xor rdi, rdx
    rdi = v3678;

    // 0x18099209c: mov rcx, rdi
    rcx = v3689;

    // 0x1809920a3: mov r8, rdi
    r8 = v3689;

    // 0x1809920ff: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2879;

    // 0x18099210d: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x180992123: mov rcx, r9
    rcx = v3832;

    // 0x180992126: and rcx, rax
    rcx = t1;

    // 0x18099212d: lea rdx, [r8 + r9]
    rdx = t2;

    // 0x180992131: and rdx, rax
    rdx = t3;

    // 0x180992134: shr r9, 0x2a
    r9 = t4;

    // 0x18099213f: adc r8d, r9d
    r8 = t5;

    // 0x180992142: shl r8, 0x2a
    r8 = t6;

    // 0x180992146: or r8, rdx
    r8 = t7;

    // 0x180992153: mov r14, r8
    r14 = v3907;

    // 0x180992156: xor r14, r9
    r14 = t8;

    // 0x180992159: imul r14, r9
    r14 = t9;

    // 0x18099215d: mov rcx, r14
    rcx = v3925;

    // 0x180992160: shr rcx, 0x3c
    rcx = t10;

    // 0x180992164: mov rax, r14
    rax = v3925;

    // 0x180992167: shr rax, 0x20
    rax = t11;

    // 0x18099216b: shr rax, cl
    rax = t12;

    // 0x18099216e: xor rax, r14
    rax = t13;

    // 0x18099217f: mov r12, r8
    r12 = v3907;

    // 0x180992182: xor r12, r14
    r12 = t14;

    // 0x180992185: imul r12, r14
    r12 = t15;

    // 0x180992189: mov rcx, r12
    rcx = v3983;

    // 0x18099218c: shr rcx, 0x3c
    rcx = t16;

    // 0x180992190: mov r13, r12
    r13 = v3983;

    // 0x180992193: shr r13, 0x20
    r13 = t17;

    // 0x180992197: shr r13, cl
    r13 = t18;

    // 0x18099219a: imul rax, r9
    rax = t19;

    // 0x18099219e: xor r13, r12
    r13 = t20;

    // 0x1809921a1: imul r13, r14
    r13 = t21;

    // 0x1809921a5: xor r13, rax
    r13 = t22;

    // 0x1809921a8: mov rdx, rax
    rdx = v4012;

    // 0x1809921b7: xor rax, r13
    rax = t23;

    // 0x1809921c1: sete cl
    rcx = t24;

    // 0x1809921c4: mov r10, rcx
    r10 = v4063;

    // 0x1809921d8: mov r14, r8
    r14 = v3907;

    // 0x1809921db: xor r14, r9
    r14 = t25;

    // 0x1809921de: imul r14, r9
    r14 = t26;

    // 0x1809921e2: mov rcx, r14
    rcx = v4089;

    // 0x1809921e5: shr rcx, 0x3c
    rcx = t27;

    // 0x1809921e9: mov r12, r14
    r12 = v4089;

    // 0x1809921ec: shr r12, 0x20
    r12 = t28;

    // 0x1809921f0: shr r12, cl
    r12 = t29;

    // 0x1809921f3: xor r12, r14
    r12 = t30;

    // 0x1809921f6: imul r12, r9
    r12 = t31;

    // 0x1809921fa: xor r12, rdx
    r12 = t32;

    // 0x18099220d: xor rax, r12
    rax = t33;

    // 0x180992217: sete cl
    rcx = t34;

    // 0x18099221a: mov r13d, ecx
    r13 = t35;

    // 0x18099222d: mov r14, r8
    r14 = v3907;

    // 0x180992230: xor r14, r9
    r14 = t36;

    // 0x180992233: imul r14, r9
    r14 = t37;

    // 0x180992237: mov rcx, r14
    rcx = v4197;

    // 0x18099223a: shr rcx, 0x3c
    rcx = t38;

    // 0x18099223e: mov r12, r14
    r12 = v4197;

    // 0x180992241: shr r12, 0x20
    r12 = t39;

    // 0x180992245: shr r12, cl
    r12 = t40;

    // 0x180992248: xor r12, r14
    r12 = t41;

    // 0x18099224b: imul r12, r9
    r12 = t42;

    // 0x18099224f: mov r14d, r10d
    r14 = t43;

    // 0x180992252: and r14b, r13b
    r14 = t44;

    // 0x180992255: and r14b, dil
    r14 = t45;

    // 0x180992258: xor r12, rdx
    r12 = t46;

    // 0x180992267: xor rax, r12
    rax = t47;

    // 0x180992271: sete cl
    rcx = t48;

    // 0x180992274: mov eax, ecx
    rax = t49;

    // 0x180992286: mov r13, r11
    r13 = v3082;

    // 0x180992289: xor r13, r9
    r13 = v4300;

    // 0x180992290: mov rcx, r13
    rcx = v4311;

    // 0x180992297: mov r12, r13
    r12 = v4311;

    // 0x1809922b2: mov r9, r11
    r9 = v3082;

    // 0x1809922b5: xor r9, r13
    r9 = v4351;

    // 0x1809922bc: mov rcx, r9
    rcx = v4362;

    // 0x1809922c3: mov r10, r9
    r10 = v4362;

    // 0x180992303: mov r14, r11
    r14 = v3082;

    // 0x180992306: xor r14, r9
    r14 = v4455;

    // 0x18099230d: mov rcx, r14
    rcx = v4466;

    // 0x180992314: mov r12, r14
    r12 = v4466;

    // 0x18099231b: shr r12, cl
    r12 = v4481;

    // 0x180992350: mov r14, r11
    r14 = v3082;

    // 0x180992353: xor r14, r9
    r14 = v4541;

    // 0x18099235a: mov rcx, r14
    rcx = v4552;

    // 0x180992361: mov r12, r14
    r12 = v4552;

    // 0x180992377: mov r14, qword ptr [rbp - 0x98]
    r14 = v2879;

    // 0x18099239c: or rsi, qword ptr [rbp - 0x18]
    rsi = v2941;

    // 0x1809923a0: or rsi, r15
    rsi = v4643;

    // 0x1809923a3: or rsi, qword ptr [rbp - 0x38]
    rsi = v4650;

    // 0x1809923bb: mov rax, rcx
    rax = v4666;

    // 0x1809923be: or rax, rdx
    rax = v4684;

    // 0x1809923c5: or rsi, qword ptr [rbp - 0x90]
    rsi = v4657;

    // 0x1809923cc: or rsi, rax
    rsi = v4717;

    // 0x1809923cf: or rsi, rdi
    rsi = v4724;

    // 0x1809923dc: imul rcx, rsi
    rcx = v4738;

    // 0x1809923fa: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x1809923fe: imul rsi, qword ptr [rax + 0xa0]
    rsi = v2055;

    // 0x18099240d: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180992414: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x18099241f: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x18099242a: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180992435: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180992443: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x180992451: mov r15, qword ptr [rax + 0x120]
    r15 = v2058;

    // 0x180992474: mov rax, qword ptr [rbp - 0xd8]
    rax = v3012;

    // 0x18099247b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2974;

    // 0x180992490: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2807;

    // 0x180992494: mov rcx, rdx
    rcx = v4915;

    // 0x1809924a7: imul rdi, qword ptr [rbp - 0x78]
    rdi = v4929;

    // 0x1809924ac: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2792;

    // 0x1809924fe: mov r13, qword ptr [rbp - 0x88]
    r13 = v2909;

    // 0x18099250c: sub rdx, rdi
    rdx = v5027;

    // 0x18099251f: add rcx, rdi
    rcx = v5053;

    // 0x180992526: add rcx, rax
    rcx = v5061;

    // 0x180992532: mov rdi, r13
    rdi = v5021;

    // 0x18099256a: sub rcx, r15
    rcx = t50;

    // 0x18099256d: sub rcx, rax
    rcx = t51;

    // 0x180992570: mov rsi, rcx
    rsi = v5167;

    // 0x18099257d: add rcx, rsi
    rcx = t52;

    // 0x180992584: mov r9, r13
    r9 = v5021;

    // 0x180992587: add rax, r15
    rax = t53;

    // 0x18099258a: add rax, rcx
    rax = v5193;

    // 0x1809925a5: mov rdi, rcx
    rdi = v5211;

    // 0x1809925a8: mov rdx, rcx
    rdx = v5211;

    // 0x1809925ab: xor rdi, rax
    rdi = v5213;

    // 0x1809925b2: mov rcx, rdi
    rcx = v5226;

    // 0x1809925b9: mov rsi, rdi
    rsi = v5226;

    // 0x1809925d0: mov r13, rdx
    r13 = v5217;

    // 0x1809925d3: xor r13, rdi
    r13 = v5262;

    // 0x1809925da: mov rcx, r13
    rcx = v5273;

    // 0x1809925e1: mov r12, r13
    r12 = v5273;

    // 0x180992603: mov r14, rdx
    r14 = v5217;

    // 0x180992606: xor r14, rax
    r14 = v5324;

    // 0x18099260d: mov rcx, r14
    rcx = v5335;

    // 0x180992614: mov r13, r14
    r13 = v5335;

    // 0x18099264c: mov r12, rdx
    r12 = v5217;

    // 0x180992656: xor r12, rax
    r12 = v5401;

    // 0x18099265d: mov rcx, r12
    rcx = v5423;

    // 0x180992664: mov r13, r12
    r13 = v5423;

    // 0x180992697: mov r12, rdx
    r12 = v5217;

    // 0x18099269a: xor r12, r14
    r12 = v5495;

    // 0x1809926a1: mov rcx, r12
    rcx = v5506;

    // 0x1809926a8: mov r13, r12
    r13 = v5506;

    // 0x1809926d3: mov rsi, rcx
    rsi = v5567;

    // 0x1809926e4: mov rdx, r11
    rdx = v3082;

    // 0x1809926e7: mov r14, r11
    r14 = v3082;

    // 0x1809926ea: xor r14, rax
    r14 = v5587;

    // 0x1809926f1: mov rcx, r14
    rcx = v5600;

    // 0x1809926f8: mov r11, r14
    r11 = v5600;

    // 0x18099270d: mov r14, r11
    r14 = v5640;

    // 0x18099271a: mov rbx, r9
    rbx = v5191;

    // 0x18099272d: sub rax, rdi
    rax = v5686;

    // 0x180992734: add rax, rdi
    rax = v5660;

    // 0x180992737: sub r14, rax
    r14 = v5647;

    // 0x180992744: mov r13, rdx
    r13 = v5589;

    // 0x180992747: mov r9, rdx
    r9 = v5589;

    // 0x180992751: xor r13, r12
    r13 = v5716;

    // 0x180992758: mov rcx, r13
    rcx = v5740;

    // 0x18099275f: mov rsi, r13
    rsi = v5740;

    // 0x180992799: add r15, rax
    r15 = v5700;

    // 0x18099279c: mov rax, rsi
    rax = v5790;

    // 0x18099279f: sub rax, r15
    rax = v5845;

    // 0x1809927b9: mov r14, r8
    r14 = v3907;

    // 0x1809927bc: xor r14, rax
    r14 = t54;

    // 0x1809927bf: imul r14, rax
    r14 = t55;

    // 0x1809927c3: mov rcx, r14
    rcx = v5876;

    // 0x1809927c6: shr rcx, 0x3c
    rcx = t56;

    // 0x1809927ca: mov r12, r14
    r12 = v5876;

    // 0x1809927cd: shr r12, 0x20
    r12 = t57;

    // 0x1809927d1: shr r12, cl
    r12 = t58;

    // 0x1809927d4: xor r12, r14
    r12 = t59;

    // 0x1809927d7: imul r12, rax
    r12 = t60;

    // 0x1809927db: xor r12, qword ptr [rbp - 0x60]
    r12 = t61;

    // 0x1809927df: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3799;

    // 0x1809927f8: sub r13, rax
    r13 = v5931;

    // 0x180992800: sub r12, r15
    r12 = v5916;

    // 0x180992803: sub r12, rbx
    r12 = v5945;

    // 0x180992806: sub r12, r13
    r12 = v5953;

    // 0x180992813: add rdx, r12
    rdx = t62;

    // 0x180992820: xor r9, r14
    r9 = v5979;

    // 0x180992827: mov rcx, r9
    rcx = v5988;

    // 0x18099282e: mov rsi, r9
    rsi = v5988;

    // 0x180992846: mov rcx, rsi
    rcx = v6028;

    // 0x180992849: sub rcx, r15
    rcx = v6046;

    // 0x18099284c: sub rcx, rbx
    rcx = v6048;

    // 0x18099284f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4404;

    // 0x180992857: sub rcx, r13
    rcx = v6056;

    // 0x18099285a: sub rcx, rdx
    rcx = v6070;

    // 0x18099286a: add rax, qword ptr [rbp - 0x30]
    rax = v4777;

    // 0x18099286e: add rax, r13
    rax = v6096;

    // 0x180992871: add rax, rdx
    rax = v6104;

    // 0x180992881: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4666;

    // 0x18099288c: add rcx, r10
    rcx = v6122;

    // 0x180992893: mov rax, qword ptr [rbp - 0x100]
    rax = v4790;

    // 0x18099289a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4855;

    // 0x1809928a1: sub rax, rcx
    rax = t63;

    // 0x1809928a4: mov r9, qword ptr [rbp - 0x10]
    r9 = v5668;

    // 0x1809928a8: mov r15, r9
    r15 = v6167;

    // 0x1809928b2: or r15, r11
    r15 = v5826;

    // 0x1809928b5: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4699;

    // 0x1809928b9: or rbx, r15
    rbx = v6182;

    // 0x1809928bc: mov r12, rdi
    r12 = v5923;

    // 0x1809928bf: or rbx, rdi
    rbx = v5923;

    // 0x1809928c2: or rbx, rsi
    rbx = v6064;

    // 0x1809928c9: add rbx, rcx
    rbx = v6157;

    // 0x1809928cc: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4816;

    // 0x1809928d3: mov rax, rdi
    rax = v6226;

    // 0x1809928d6: and rax, 0xffffffffffffff00
    rax = t64;

    // 0x1809928dc: add rax, qword ptr [rbp - 0xe0]
    rax = v6230;

    // 0x1809928e3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3012;

    // 0x1809928ea: sub rsi, rax
    rsi = t65;

    // 0x1809928ed: mov rcx, rsi
    rcx = v6247;

    // 0x1809928f4: add rax, rcx
    rax = v6237;

    // 0x1809928f7: sub rdi, rax
    rdi = t66;

    // 0x1809928fe: add rax, rdi
    rax = v6261;

    // 0x180992901: add rdi, rcx
    rdi = v6257;

    // 0x180992904: sub rsi, rdi
    rsi = v6247;

    // 0x180992915: mov r10, r8
    r10 = v3907;

    // 0x180992918: xor r10, rdx
    r10 = t67;

    // 0x18099291b: imul r10, rdx
    r10 = t68;

    // 0x18099291f: mov rcx, r10
    rcx = v6320;

    // 0x180992922: shr rcx, 0x3c
    rcx = t69;

    // 0x180992926: mov r9, r10
    r9 = v6320;

    // 0x180992929: shr r9, 0x20
    r9 = t70;

    // 0x18099292d: shr r9, cl
    r9 = t71;

    // 0x180992930: add rsi, rax
    rsi = v6281;

    // 0x18099293d: xor r8, r14
    r8 = t72;

    // 0x180992940: imul r8, r14
    r8 = t73;

    // 0x180992944: mov rcx, r8
    rcx = v6366;

    // 0x180992947: shr rcx, 0x3c
    rcx = t74;

    // 0x18099294b: mov rax, r8
    rax = v6366;

    // 0x18099294e: shr rax, 0x20
    rax = t75;

    // 0x180992952: shr rax, cl
    rax = t76;

    // 0x180992955: xor r9, r10
    r9 = t77;

    // 0x180992958: imul r9, rdx
    r9 = t78;

    // 0x18099295c: xor rax, r8
    rax = t79;

    // 0x18099295f: imul rax, r14
    rax = t80;

    // 0x180992963: xor rax, r9
    rax = t81;

    // 0x180992970: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2794;

    // 0x18099297a: mov rdx, r8
    rdx = v6428;

    // 0x18099297d: sub rdx, rsi
    rdx = t82;

    // 0x18099298a: add rdx, rcx
    rdx = t83;

    // 0x18099298d: mov r9, rdx
    r9 = v6447;

    // 0x180992990: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4684;

    // 0x1809929a2: xor r10, rax
    r10 = t84;

    // 0x1809929a5: sub r10, rsi
    r10 = t85;

    // 0x1809929a8: sub r10, r9
    r10 = v6472;

    // 0x1809929b5: add r14, r10
    r14 = t86;

    // 0x1809929b8: lea r10, [rsi + r9]
    r10 = v6349;

    // 0x1809929bc: sub rdx, r9
    rdx = v6447;

    // 0x1809929bf: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4404;

    // 0x1809929c7: add r10, r14
    r10 = v6498;

    // 0x1809929ca: sub rdx, r14
    rdx = v6500;

    // 0x1809929d1: add rdx, r10
    rdx = v6514;

    // 0x1809929e1: mov r11, qword ptr [rbp - 0x108]
    r11 = v4829;

    // 0x1809929e8: sub r11, r10
    r11 = t87;

    // 0x1809929f5: add r9, r11
    r9 = t88;

    // 0x1809929f8: or r15, r12
    r15 = v6198;

    // 0x1809929ff: mov r12, r8
    r12 = v6428;

    // 0x180992a05: sub r12, r15
    r12 = v6584;

    // 0x180992a15: sub r9, r15
    r9 = v6563;

    // 0x180992a18: add r15, r10
    r15 = v6544;

    // 0x180992a1b: mov r10, r14
    r10 = v6602;

    // 0x180992a22: sub r9, r10
    r9 = v6610;

    // 0x180992a25: sub r14, r10
    r14 = v6602;

    // 0x180992a28: add r15, r10
    r15 = v6618;

    // 0x180992a2f: mov r12, rcx
    r12 = v6508;

    // 0x180992a32: sub r14, r9
    r14 = v6640;

    // 0x180992a35: add r15, r9
    r15 = v6648;

    // 0x180992a49: add r9, r14
    r9 = v6680;

    // 0x180992a4c: mov r10, qword ptr [rbp - 0x140]
    r10 = v4156;

    // 0x180992a53: or r10, qword ptr [rbp - 0x148]
    r10 = t89;

    // 0x180992a5a: mov r15, qword ptr [rbp - 0x150]
    r15 = v3832;

    // 0x180992a61: mov r11, qword ptr [rbp - 0x118]
    r11 = v4842;

    // 0x180992a68: sub r15, r11
    r15 = t90;

    // 0x180992a6b: or r10, qword ptr [rbp - 0x138]
    r10 = t91;

    // 0x180992a72: mov r10, qword ptr [rbp - 0x40]
    r10 = v2673;

    // 0x180992a76: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6136;

    // 0x180992a8c: setne dl
    rdx = t92;

    // 0x180992a8f: or dl, byte ptr [rbp - 1]
    rdx = t93;

    // 0x180992a92: movzx r10d, dl
    r10 = t94;

    // 0x180992a96: mov r9, rdi
    r9 = v6457;

    // 0x180992aa3: add r10, r11
    r10 = v6711;

    // 0x180992aa6: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5589;

    // 0x180992aad: sub r8, rdi
    r8 = v6428;

    // 0x180992ac7: xor rcx, rax
    rcx = t95;

    // 0x180992ad4: add rdx, rcx
    rdx = t96;

    // 0x180992ad7: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2792;

    // 0x180992ade: mov rcx, rbx
    rcx = v6856;

    // 0x180992aee: lea rax, [rdx + rbx]
    rax = t97;

    // 0x180992af2: and rax, rsi
    rax = t98;

    // 0x180992afd: shr rdx, 0x2a
    rdx = t99;

    // 0x180992b04: adc edx, ebx
    rdx = t100;

    // 0x180992b06: shl rdx, 0x2a
    rdx = t101;

    // 0x180992b0e: sub rax, rcx
    rax = v6871;

    // 0x180992b11: add rax, rdx
    rax = t102;

    // 0x180992b14: sub r8, r9
    r8 = v6829;

    // 0x180992b1b: add rcx, rax
    rcx = v6946;

    // 0x180992b1e: sub r8, rax
    r8 = v6938;

    // 0x180992b25: add r8, rcx
    r8 = v6950;

    // 0x180992b28: mov r15, qword ptr [rbp - 0x58]
    r15 = v3042;

    // 0x180992b2c: mov r12, qword ptr [rbp - 0x120]
    r12 = v4870;

    // 0x180992b33: sub r15, r12
    r15 = v6978;

    // 0x180992b3a: mov r14, qword ptr [rbp - 0x50]
    r14 = v3063;

    // 0x180992b3e: mov r11, qword ptr [rbp - 0x128]
    r11 = v4857;

    // 0x180992b45: sbb r14, r11
    r14 = v7001;

    // 0x180992b4c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4762;

    // 0x180992b53: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2673;

    // 0x180992b5e: mov rax, qword ptr [rbp - 0x10]
    rax = v5668;

    // 0x180992b6a: add r12, r15
    r12 = v7045;

    // 0x180992b70: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3379;

    // 0x180992b86: mov rbx, r15
    rbx = v7045;

    // 0x180992b92: sbb r13, r14
    r13 = v7111;

    // 0x180992b9f: mov rdx, rdi
    rdx = v6817;

    // 0x180992ba2: xor rdx, rax
    rdx = v7121;

    // 0x180992ba9: mov rcx, rdx
    rcx = v7132;

    // 0x180992bb0: mov r9, rdx
    r9 = v7132;

    // 0x180992bcb: xor rdi, rsi
    rdi = v7172;

    // 0x180992bd2: mov rcx, rdi
    rcx = v7181;

    // 0x180992bd9: mov rdx, rdi
    rdx = v7181;

    // 0x180992c25: sub rax, r12
    rax = v7245;

    // 0x180992c28: sbb r9, r11
    r9 = v7260;

    // 0x180992c45: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2673;

    // 0x180992c50: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7083;

    // 0x180992c5c: add r12, rcx
    r12 = v7323;

    // 0x180992c6e: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3663;

    // 0x180992c7d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6982;

    // 0x180992c81: sub rdx, r15
    rdx = v7368;

    // 0x180992c84: mov r10, qword ptr [rbp - 0x50]
    r10 = v7005;

    // 0x180992c88: sbb r10, r14
    r10 = v7378;

    // 0x180992c8b: sub rdx, rcx
    rdx = v7370;

    // 0x180992c8e: sbb r10, rax
    r10 = v7380;

    // 0x180992c99: add r12, rdx
    r12 = v7408;

    // 0x180992ca6: mov r14, rdi
    r14 = v7304;

    // 0x180992ca9: sub rbx, rcx
    rbx = v7103;

    // 0x180992cac: sbb r13, rax
    r13 = v7113;

    // 0x180992caf: sub rbx, rdx
    rbx = v7441;

    // 0x180992cb2: sbb r13, r10
    r13 = v7449;

    // 0x180992cc1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2879;

    // 0x180992cd2: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2794;

    // 0x180992ce2: mov esi, dword ptr [rbp - 0xa8]
    rsi = t103;

    // 0x180992cea: mov rax, qword ptr [rbp - 0x160]
    rax = v4063;

    // 0x180992cf1: and eax, dword ptr [rbp - 0xac]
    rax = t104;

    // 0x180992d03: add rbx, r12
    rbx = v7412;

    // 0x180992d09: mov r12, r14
    r12 = v7439;

    // 0x180992d27: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4777;

    // 0x180992d2b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5640;

    // 0x180992d32: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4803;

    // 0x180992d39: mov rcx, rsi
    rcx = v7623;

    // 0x180992d4f: mov r8, rdx
    r8 = v7615;

    // 0x180992d52: mov r10, qword ptr [rbp - 0x90]
    r10 = v3799;

    // 0x180992d5d: sub rcx, rax
    rcx = v7635;

    // 0x180992d72: add rax, r8
    rax = v7653;

    // 0x180992d82: add rcx, rdx
    rcx = v7693;

    // 0x180992d96: mov r8, qword ptr [rbp - 0x70]
    r8 = v5567;

    // 0x180992d9e: mov rcx, rsi
    rcx = v7623;

    // 0x180992da1: add rax, rsi
    rax = v7623;

    // 0x180992da4: mov r9, qword ptr [rbp - 0x78]
    r9 = v5790;

    // 0x180992dbc: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4684;

    // 0x180992dc4: sub rcx, rdx
    rcx = v7758;

    // 0x180992dd4: mov rcx, r9
    rcx = v7738;

    // 0x180992dda: add rcx, rdx
    rcx = v7792;

    // 0x180992ddd: mov rdx, rcx
    rdx = v7800;

    // 0x180992ded: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4666;

    // 0x180992df8: add rcx, rsi
    rcx = v7812;

    // 0x180992e1a: add rdx, rcx
    rdx = v7851;

    // 0x180992e22: sub rcx, rdx
    rcx = v7847;

    // 0x180992e2f: add rsi, rcx
    rsi = v7873;

    // 0x180992e3a: sub rcx, rsi
    rcx = v7865;

    // 0x180992e47: add rdi, rcx
    rdi = v7895;

    // 0x180992e4e: sub rcx, rdi
    rcx = v7887;

    // 0x180992e5b: add r8, rcx
    r8 = v7917;

    // 0x180992e62: sub rcx, r8
    rcx = v7909;

    // 0x180992e6f: add r9, rcx
    r9 = v7939;

    // 0x180992e77: sub rcx, r9
    rcx = v7931;

    // 0x180992e84: add r10, rcx
    r10 = v7961;

    // 0x180992e8b: add rax, rdx
    rax = v7730;

    // 0x180992e8e: add rax, rsi
    rax = v7975;

    // 0x180992e91: add rax, rdi
    rax = v7983;

    // 0x180992e94: add rax, r8
    rax = v7991;

    // 0x180992e97: add rax, r9
    rax = v7999;

    // 0x180992e9a: add rax, r10
    rax = v8007;

    // 0x180992eb5: pop rbp
    rbp = v2057;

    // 0x1803ccaad: mov rsp, r12
    rsp = v7578;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6218;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6534;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6692;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7024;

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
    rbx = v6809;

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

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6970;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18021bd4b: mov rdi, rdx
    rdi = v8083;

    // 0x18021bd4e: mov ebx, ecx
    rbx = t105;

    // 0x18021bd5a: mov r14, rdx
    r14 = v8083;

    // 0x18021bd61: mov r12, r14
    r12 = v8234;

    // 0x18021bd68: mov rcx, r14
    rcx = v8234;

    // 0x18021bd72: mov rsi, r8
    rsi = v8073;

    // 0x18021beb3: pop rbx
    rbx = v8101;

    // 0x18021beb4: pop rdi
    rdi = v8067;

    // 0x18021beb5: pop rsi
    rsi = v8109;

    // 0x18021beb6: pop r12
    r12 = v8103;

    // 0x18021beb8: pop r14
    r14 = v8093;

    // 0x18021beba: pop r15
    r15 = v8089;

    // 0x180390143: pop rax
    rax = v8121;

    // 0x18039025e: pop rbx
    rbx = v8345;

    // 0x18039025f: pop rax
    rax = v8428;

    // 0x1803901b4: pop rax
    rax = v8555;

    // 0x18134d923: mov rax, qword ptr [r12]
    rax = v8982;

    // 0x180e74c1d: mov rbp, rsp
    rbp = v9114;

    // 0x180e74c27: mov r14, qword ptr [r12 + 8]
    r14 = v8348;

    // 0x180e74c2c: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v9075;

    // 0x180e74c64: mov rdi, rdx
    rdi = v9180;

    // 0x180e74c67: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v8703;

    // 0x180e74c98: mov rax, rdi
    rax = v9182;

    // 0x180e74ca5: add r11, rsi
    r11 = v9253;

    // 0x180e74cb2: mov rdi, r14
    rdi = v9136;

    // 0x180e74cb5: xor rdi, rsi
    rdi = t106;

    // 0x180e74cb8: imul rdi, rsi
    rdi = t107;

    // 0x180e74cbc: mov rcx, rdi
    rcx = v9280;

    // 0x180e74cbf: shr rcx, 0x3c
    rcx = t108;

    // 0x180e74cc3: mov r8, rdi
    r8 = v9280;

    // 0x180e74cc6: shr r8, 0x20
    r8 = t109;

    // 0x180e74cca: shr r8, cl
    r8 = t110;

    // 0x180e74ccd: xor r8, rdi
    r8 = t111;

    // 0x180e74cda: mov r9, r14
    r9 = v9136;

    // 0x180e74cdd: xor r9, rdi
    r9 = t112;

    // 0x180e74ce0: imul r9, rdi
    r9 = t113;

    // 0x180e74ce4: mov rcx, r9
    rcx = v9327;

    // 0x180e74ce7: shr rcx, 0x3c
    rcx = t114;

    // 0x180e74ceb: mov r10, r9
    r10 = v9327;

    // 0x180e74cee: shr r10, 0x20
    r10 = t115;

    // 0x180e74cf2: shr r10, cl
    r10 = t116;

    // 0x180e74cf5: imul r8, rsi
    r8 = t117;

    // 0x180e74cf9: xor r10, r9
    r10 = t118;

    // 0x180e74cfc: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v9060;

    // 0x180e74d0b: imul r10, rdi
    r10 = t119;

    // 0x180e74d23: add rsi, qword ptr [r12 + 0x120]
    rsi = t120;

    // 0x180e74d30: mov r15, rcx
    r15 = v9412;

    // 0x180e74d3a: xor r8, r10
    r8 = t121;

    // 0x180e74d3d: mov rax, r10
    rax = v9380;

    // 0x180e74d4d: sete dl
    rdx = t122;

    // 0x180e74d5d: mov r9, r14
    r9 = v9136;

    // 0x180e74d64: xor r9, r8
    r9 = t123;

    // 0x180e74d67: imul r9, r8
    r9 = t124;

    // 0x180e74d6b: mov rcx, r9
    rcx = v9488;

    // 0x180e74d6e: shr rcx, 0x3c
    rcx = t125;

    // 0x180e74d72: mov r10, r9
    r10 = v9488;

    // 0x180e74d75: shr r10, 0x20
    r10 = t126;

    // 0x180e74d79: shr r10, cl
    r10 = t127;

    // 0x180e74d7c: xor r10, r9
    r10 = t128;

    // 0x180e74d7f: imul r10, r8
    r10 = t129;

    // 0x180e74d83: xor r10, rax
    r10 = t130;

    // 0x180e74d97: sete bl
    rbx = t131;

    // 0x180e74da7: xor r14, r8
    r14 = t132;

    // 0x180e74daa: imul r14, r8
    r14 = t133;

    // 0x180e74dae: mov rcx, r14
    rcx = v9571;

    // 0x180e74db1: shr rcx, 0x3c
    rcx = t134;

    // 0x180e74db5: mov r10, r14
    r10 = v9571;

    // 0x180e74db8: shr r10, 0x20
    r10 = t135;

    // 0x180e74dbc: shr r10, cl
    r10 = t136;

    // 0x180e74dbf: xor r10, r14
    r10 = t137;

    // 0x180e74dc2: imul r10, r8
    r10 = t138;

    // 0x180e74dc6: xor r10, rax
    r10 = t139;

    // 0x180e74ddb: sete r8b
    r8 = t140;

    // 0x180e74de6: and bl, dl
    rbx = t141;

    // 0x180e74de8: and bl, r8b
    rbx = t142;

    // 0x180e74df3: movzx edi, bl
    rdi = t143;

    // 0x180e74dfc: mov edx, edi
    rdx = t143;

    // 0x180e74e0d: or rax, rdx
    rax = v9705;

    // 0x180e74e1e: imul rcx, rax
    rcx = v9730;

    // 0x180e74e36: mov rcx, qword ptr [r12 + 0x50]
    rcx = v8539;

    // 0x180e74e50: add rax, qword ptr [r12 + 0x78]
    rax = v9772;

    // 0x180e74e69: mov rcx, qword ptr [r12]
    rcx = v9015;

    // 0x180e74e74: mov rax, qword ptr [r12 + 0x38]
    rax = v8073;

    // 0x180e74e80: mov rax, qword ptr [r12 + 0x80]
    rax = v8083;

    // 0x180e74e8f: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v8360;

    // 0x180e74e9e: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v8357;

    // 0x180e74ead: mov rax, qword ptr [r12 + 0xc8]
    rax = v8095;

    // 0x180e74eb9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8716;

    // 0x180e74ee6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v9034;

    // 0x180e74ef5: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9047;

    // 0x180e74f24: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9199;

    // 0x180e74f38: mov r13, qword ptr [rbp - 0x90]
    r13 = v9182;

    // 0x180e74f4a: add rax, rdi
    rax = v10003;

    // 0x180e74f61: or rax, rdx
    rax = v9955;

    // 0x180e74f6e: mov r8, rax
    r8 = v10032;

    // 0x180e74f71: mov rdx, rax
    rdx = v10032;

    // 0x180e74f74: xor r8, rdi
    r8 = v10039;

    // 0x180e74f7b: mov rcx, r8
    rcx = v10052;

    // 0x180e74f82: mov rax, r8
    rax = v10052;

    // 0x180e74f9d: mov r8, rdx
    r8 = v10043;

    // 0x180e74fa0: mov r9, rdx
    r9 = v10043;

    // 0x180e74fa3: xor r8, rdi
    r8 = v10092;

    // 0x180e74faa: mov rcx, r8
    rcx = v10105;

    // 0x180e74fb1: mov rdx, r8
    rdx = v10105;

    // 0x180e74fcc: sub r8, rsi
    r8 = t144;

    // 0x180e74fd2: mov r11, rdx
    r11 = v10141;

    // 0x180e74fef: mov rdx, r9
    rdx = v10096;

    // 0x180e74ff6: xor r9, rdi
    r9 = v10176;

    // 0x180e74ffd: mov rcx, r9
    rcx = v10198;

    // 0x180e75004: mov r10, r9
    r10 = v10198;

    // 0x180e75029: sete bl
    rbx = t145;

    // 0x180e75036: mov r9, rdx
    r9 = v10178;

    // 0x180e75039: xor r9, rdi
    r9 = v10268;

    // 0x180e75040: mov rcx, r9
    rcx = v10279;

    // 0x180e75047: mov r10, r9
    r10 = v10279;

    // 0x180e75058: and bl, al
    rbx = t145;

    // 0x180e7507c: lea rdi, [r8 + r15]
    rdi = t146;

    // 0x180e75087: add r8, rax
    r8 = t147;

    // 0x180e75094: add rdx, rsi
    rdx = t148;

    // 0x180e750a6: mov rcx, r12
    rcx = v10394;

    // 0x180e750b0: imul rcx, rdi
    rcx = v10361;

    // 0x180e750b4: mov rsi, r8
    rsi = v10365;

    // 0x180e750b7: sub rsi, rcx
    rsi = t149;

    // 0x180e750be: add rcx, rdx
    rcx = t150;

    // 0x180e750cf: mov r9, rcx
    r9 = v10440;

    // 0x180e750d2: mov r10, rcx
    r10 = v10440;

    // 0x180e750d5: xor r9, rsi
    r9 = v10442;

    // 0x180e750dc: mov rcx, r9
    rcx = v10455;

    // 0x180e750e3: mov rax, r9
    rax = v10455;

    // 0x180e750fe: mov r9, r10
    r9 = v10446;

    // 0x180e75101: mov r14, r10
    r14 = v10446;

    // 0x180e75104: xor r9, rsi
    r9 = v10495;

    // 0x180e7510b: mov rcx, r9
    rcx = v10508;

    // 0x180e75112: mov r11, r9
    r11 = v10508;

    // 0x180e75126: mov rbx, rax
    rbx = v10491;

    // 0x180e75146: mov r10, r9
    r10 = v10590;

    // 0x180e7515a: mov r9, r14
    r9 = v10499;

    // 0x180e7515d: mov rax, r14
    rax = v10499;

    // 0x180e75164: xor r9, rsi
    r9 = v10605;

    // 0x180e7516b: mov rcx, r9
    rcx = v10629;

    // 0x180e75172: mov r11, r9
    r11 = v10629;

    // 0x180e751a0: mov r14, rsi
    r14 = v10704;

    // 0x180e751b8: xor rax, rsi
    rax = v10723;

    // 0x180e751bf: mov rcx, rax
    rcx = v10732;

    // 0x180e751c6: mov r11, rax
    r11 = v10732;

    // 0x180e7520c: or r9, rsi
    r9 = v10800;

    // 0x180e75216: mov rcx, r12
    rcx = v10394;

    // 0x180e75219: or rcx, r9
    rcx = v10848;

    // 0x180e7521c: imul rdi, rcx
    rdi = v10361;

    // 0x180e75220: sub r8, rdi
    r8 = t151;

    // 0x180e75223: add rdi, rdx
    rdi = t152;

    // 0x180e75226: mov r9, r13
    r9 = v9997;

    // 0x180e7522d: mov r13, qword ptr [rbp - 0x98]
    r13 = v9138;

    // 0x180e7524e: mov r10, qword ptr [rbp - 0xa8]
    r10 = v9184;

    // 0x180e75269: imul rsi, rcx
    rsi = v10935;

    // 0x180e7526d: mov r12, qword ptr [rbp - 0x10]
    r12 = v9199;

    // 0x180e75281: add r11, rdx
    r11 = v10967;

    // 0x180e75305: imul rsi, rcx
    rsi = v11121;

    // 0x180e75319: add rax, rdx
    rax = v11151;

    // 0x180e7534c: imul rbx, rcx
    rbx = v11220;

    // 0x180e7536d: imul r15, rcx
    r15 = v11245;

    // 0x180e7538a: mov r8, qword ptr [rbp - 0x40]
    r8 = v9955;

    // 0x180e7538e: mov rsi, r8
    rsi = v11299;

    // 0x180e75391: xor rsi, rax
    rsi = v11297;

    // 0x180e75398: mov rcx, rsi
    rcx = v11310;

    // 0x180e7539f: mov r15, rsi
    r15 = v11310;

    // 0x180e753ad: add r14, rdx
    r14 = v11289;

    // 0x180e753c1: mov rax, r8
    rax = v11299;

    // 0x180e753c4: xor rax, r10
    rax = v11362;

    // 0x180e753cb: mov rcx, rax
    rcx = v11373;

    // 0x180e753d2: mov rdx, rax
    rdx = v11373;

    // 0x180e753d9: shr rdx, cl
    rdx = v11388;

    // 0x180e753e6: mov r13, r8
    r13 = v11299;

    // 0x180e753e9: xor r13, rsi
    r13 = v11402;

    // 0x180e753f0: mov rcx, r13
    rcx = v11413;

    // 0x180e753f7: mov r12, r13
    r12 = v11413;

    // 0x180e75457: mov r12, r8
    r12 = v11299;

    // 0x180e7545a: xor r12, r10
    r12 = v11548;

    // 0x180e75461: mov rcx, r12
    rcx = v11559;

    // 0x180e75468: mov r13, r12
    r13 = v11559;

    // 0x180e754b5: xor r8, rax
    r8 = v11660;

    // 0x180e754bc: mov rcx, r8
    rcx = v11669;

    // 0x180e754c3: mov r10, r8
    r10 = v11669;

    // 0x180e754f0: movsd xmm1, qword ptr [rbp - 0xf0]
    zmm1 = 0x0;

    // 0x180e754f8: movlhps xmm0, xmm1
    zmm0 = 0x0;

    // 0x180e75518: mov r8, qword ptr [rbp - 0x60]
    r8 = v10499;

    // 0x180e7551c: xor r8, rax
    r8 = v11770;

    // 0x180e75523: mov rcx, r8
    rcx = v11781;

    // 0x180e7552a: mov rdx, r8
    rdx = v11781;

    // 0x180e7556a: mov rcx, rdx
    rcx = v11861;

    // 0x180e7556d: sub rcx, rsi
    rcx = v11903;

    // 0x180e75587: mov r8, qword ptr [rbp - 0x38]
    r8 = v10096;

    // 0x180e7558b: xor r8, rdx
    r8 = v11923;

    // 0x180e75592: mov rcx, r8
    rcx = v11934;

    // 0x180e75599: mov rdi, r8
    rdi = v11934;

    // 0x180e755a0: shr rdi, cl
    rdi = v11949;

    // 0x180e755c8: imul rax, rcx
    rax = v11915;

    // 0x180e755cc: add rax, rsi
    rax = v12028;

    // 0x180e755cf: mov rcx, rdi
    rcx = v11974;

    // 0x180e755ec: mov r9, qword ptr [rbp - 0x58]
    r9 = v9875;

    // 0x180e755f0: mov r8, r9
    r8 = v12062;

    // 0x180e755f3: xor r8, rdi
    r8 = t153;

    // 0x180e755f6: imul r8, rdi
    r8 = t154;

    // 0x180e755fa: mov rcx, r8
    rcx = v12073;

    // 0x180e755fd: shr rcx, 0x3c
    rcx = t155;

    // 0x180e75601: mov rsi, r8
    rsi = v12073;

    // 0x180e75604: shr rsi, 0x20
    rsi = t156;

    // 0x180e75608: shr rsi, cl
    rsi = t157;

    // 0x180e7560b: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v12052;

    // 0x180e75616: xor rsi, r8
    rsi = t158;

    // 0x180e75619: imul rsi, rdi
    rsi = t159;

    // 0x180e75627: mov rdi, r9
    rdi = v12062;

    // 0x180e7562a: xor rdi, rax
    rdi = t160;

    // 0x180e7562d: imul rdi, rax
    rdi = t161;

    // 0x180e75631: mov rcx, rdi
    rcx = v12136;

    // 0x180e75634: shr rcx, 0x3c
    rcx = t162;

    // 0x180e75638: mov r8, rdi
    r8 = v12136;

    // 0x180e7563b: shr r8, 0x20
    r8 = t163;

    // 0x180e7563f: shr r8, cl
    r8 = t164;

    // 0x180e75642: xor r8, rdi
    r8 = t165;

    // 0x180e75645: imul r8, rax
    r8 = t166;

    // 0x180e75649: mov r12, qword ptr [rbp - 0x98]
    r12 = v9138;

    // 0x180e75653: mov r15, qword ptr [rbp - 0x90]
    r15 = v9182;

    // 0x180e7566b: sub rax, rdx
    rax = v12200;

    // 0x180e75672: xor r8, rsi
    r8 = t167;

    // 0x180e75682: sete r13b
    r13 = t168;

    // 0x180e75694: mov r8, r9
    r8 = v12062;

    // 0x180e75697: xor r8, rdi
    r8 = t169;

    // 0x180e7569a: imul r8, rdi
    r8 = t170;

    // 0x180e7569e: mov rcx, r8
    rcx = v12248;

    // 0x180e756a1: shr rcx, 0x3c
    rcx = t171;

    // 0x180e756a5: mov r10, r8
    r10 = v12248;

    // 0x180e756a8: shr r10, 0x20
    r10 = t172;

    // 0x180e756ac: shr r10, cl
    r10 = t173;

    // 0x180e756b9: mov r11, qword ptr [rbp - 0x50]
    r11 = v11163;

    // 0x180e756bd: mov rbx, qword ptr [rbp - 0x108]
    rbx = v11201;

    // 0x180e756c8: xor r10, r8
    r10 = t174;

    // 0x180e756cb: imul r10, rdi
    r10 = t175;

    // 0x180e756cf: xor r10, rsi
    r10 = t176;

    // 0x180e756df: sete bl
    rbx = t177;

    // 0x180e756ef: mov r8, r9
    r8 = v12062;

    // 0x180e756f2: xor r8, rdi
    r8 = t178;

    // 0x180e756f5: imul r8, rdi
    r8 = t179;

    // 0x180e756f9: mov rcx, r8
    rcx = v12339;

    // 0x180e756fc: shr rcx, 0x3c
    rcx = t180;

    // 0x180e75700: mov r10, r8
    r10 = v12339;

    // 0x180e75703: shr r10, 0x20
    r10 = t181;

    // 0x180e75707: shr r10, cl
    r10 = t182;

    // 0x180e75714: mov r11, qword ptr [rbp - 0x20]
    r11 = v11083;

    // 0x180e7571c: xor r10, r8
    r10 = t183;

    // 0x180e7571f: imul r10, rdi
    r10 = t184;

    // 0x180e75723: xor r10, rsi
    r10 = t185;

    // 0x180e75733: sete r11b
    r11 = t186;

    // 0x180e75745: imul rcx, qword ptr [rbp - 0x68]
    rcx = v12417;

    // 0x180e75757: imul rdi, r9
    rdi = v12062;

    // 0x180e75769: xor r9, r10
    r9 = t187;

    // 0x180e7576c: imul r9, r10
    r9 = t188;

    // 0x180e75770: mov rcx, r9
    rcx = v12457;

    // 0x180e75773: shr rcx, 0x3c
    rcx = t189;

    // 0x180e75777: mov rdi, r9
    rdi = v12457;

    // 0x180e7577a: shr rdi, 0x20
    rdi = t190;

    // 0x180e7577e: shr rdi, cl
    rdi = t191;

    // 0x180e75781: xor rdi, r9
    rdi = t192;

    // 0x180e75784: imul rdi, r10
    rdi = t193;

    // 0x180e75788: xor rdi, rsi
    rdi = t194;

    // 0x180e7578f: mov rcx, rdi
    rcx = v12497;

    // 0x180e75792: sub rcx, rdx
    rcx = v12515;

    // 0x180e75795: sub rcx, rax
    rcx = v12517;

    // 0x180e757a2: add rsi, rcx
    rsi = t195;

    // 0x180e757af: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9136;

    // 0x180e757b3: xor rdi, r10
    rdi = t196;

    // 0x180e757b6: imul rdi, r10
    rdi = t197;

    // 0x180e757ba: mov rcx, rdi
    rcx = v12554;

    // 0x180e757bd: shr rcx, 0x3c
    rcx = t198;

    // 0x180e757c1: mov r8, rdi
    r8 = v12554;

    // 0x180e757c4: shr r8, 0x20
    r8 = t199;

    // 0x180e757c8: shr r8, cl
    r8 = t200;

    // 0x180e757cb: xor r8, rdi
    r8 = t201;

    // 0x180e757ce: imul r8, r10
    r8 = t202;

    // 0x180e757d2: xor r8, qword ptr [rbp - 0x70]
    r8 = t203;

    // 0x180e757da: and bl, r13b
    rbx = t204;

    // 0x180e757dd: and bl, r11b
    rbx = t205;

    // 0x180e757e0: movzx ebx, bl
    rbx = t206;

    // 0x180e757ee: add rcx, rdx
    rcx = v12106;

    // 0x180e757f1: mov r11, r8
    r11 = v12594;

    // 0x180e757f4: sub r11, rdx
    r11 = v12651;

    // 0x180e757f7: sub r11, rax
    r11 = v12653;

    // 0x180e757fa: sub r11, rsi
    r11 = v12661;

    // 0x180e75807: sub rax, rcx
    rax = v12677;

    // 0x180e7580a: mov r10, qword ptr [rbp - 0x18]
    r10 = v9659;

    // 0x180e75812: sub r11, rax
    r11 = v12669;

    // 0x180e7581f: add rdx, r11
    rdx = t207;

    // 0x180e75822: add rcx, qword ptr [rbp - 0xc0]
    rcx = v9810;

    // 0x180e75829: add rcx, rax
    rcx = v12711;

    // 0x180e75839: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9685;

    // 0x180e75844: add rax, rdx
    rax = v12729;

    // 0x180e75847: mov r15, rax
    r15 = v12743;

    // 0x180e75858: mov rdx, qword ptr [rbp - 0x140]
    rdx = v9823;

    // 0x180e7585f: imul rax, rdx
    rax = t208;

    // 0x180e7586d: add rdx, rcx
    rdx = t209;

    // 0x180e75870: mov r8, qword ptr [rbp - 0x30]
    r8 = v12182;

    // 0x180e75874: mov rsi, r8
    rsi = v12782;

    // 0x180e75877: or rsi, rbx
    rsi = v12630;

    // 0x180e7587a: mov r9, qword ptr [rbp - 0xe8]
    r9 = v10800;

    // 0x180e75881: or rsi, r9
    rsi = v12793;

    // 0x180e75884: mov r14, qword ptr [rbp - 0x120]
    r14 = v10813;

    // 0x180e7588b: or rsi, r14
    rsi = v12802;

    // 0x180e7588e: mov r11, qword ptr [rbp - 0xa0]
    r11 = v10394;

    // 0x180e75895: or rsi, r11
    rsi = v12811;

    // 0x180e75898: imul rsi, rdx
    rsi = v12774;

    // 0x180e7589c: sub rax, rsi
    rax = t210;

    // 0x180e7589f: add rax, rcx
    rax = t211;

    // 0x180e758a6: sub rdx, rsi
    rdx = t212;

    // 0x180e758a9: sub rdx, rax
    rdx = v12844;

    // 0x180e758ac: add rax, rsi
    rax = v12820;

    // 0x180e758b9: add rcx, rax
    rcx = t213;

    // 0x180e758bc: mov rsi, rdi
    rsi = v12737;

    // 0x180e758c3: add rcx, rdx
    rcx = v12870;

    // 0x180e758c6: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8978;

    // 0x180e758e2: mov rdx, r10
    rdx = v12687;

    // 0x180e758e5: or rdx, r8
    rdx = v12782;

    // 0x180e758e8: mov r10, r8
    r10 = v12782;

    // 0x180e758eb: or rdx, rbx
    rdx = v12630;

    // 0x180e758ee: or rdx, rsi
    rdx = v12878;

    // 0x180e758f1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11746;

    // 0x180e758f5: or rcx, rdx
    rcx = v12951;

    // 0x180e758f8: or rdx, r9
    rdx = v12793;

    // 0x180e758fb: or rdx, r14
    rdx = v12802;

    // 0x180e758fe: or rdx, r11
    rdx = v12811;

    // 0x180e75901: mov r9, r11
    r9 = v12811;

    // 0x180e75904: imul rdx, rax
    rdx = v12918;

    // 0x180e7592e: mov rax, qword ptr [rbp - 0x10]
    rax = v11881;

    // 0x180e75932: mov r13, qword ptr [rbp - 0x150]
    r13 = v9836;

    // 0x180e75973: mov rax, qword ptr [rbp - 0x48]
    rax = v9412;

    // 0x180e7597a: mov r8, rax
    r8 = v13063;

    // 0x180e75981: add rdx, r13
    rdx = v13024;

    // 0x180e75984: mov r14, rsi
    r14 = v13038;

    // 0x180e7598a: add r11, r14
    r11 = v13093;

    // 0x180e7598d: mov rax, qword ptr [rbp - 0x38]
    rax = v12010;

    // 0x180e75991: imul r11, rax
    r11 = v13101;

    // 0x180e75998: mov r15, rsi
    r15 = v13115;

    // 0x180e7599b: imul r15, r9
    r15 = v13123;

    // 0x180e7599f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v9940;

    // 0x180e759a9: imul r13, r8
    r13 = v13131;

    // 0x180e759be: mov rdi, r13
    rdi = v13143;

    // 0x180e759ca: mov r13, r12
    r13 = v13175;

    // 0x180e759d1: mov r8, r10
    r8 = v12935;

    // 0x180e759d7: sub rsi, r13
    rsi = v13191;

    // 0x180e759f1: add rdx, r15
    rdx = v13125;

    // 0x180e759fb: sub r10, r13
    r10 = v13245;

    // 0x180e75a02: sub r10, rsi
    r10 = v13257;

    // 0x180e75a05: add rdx, r11
    rdx = v13237;

    // 0x180e75a08: sub r12, r11
    r12 = v13175;

    // 0x180e75a0b: mov r15, qword ptr [rbp - 0x18]
    r15 = v9659;

    // 0x180e75a13: add rdx, r10
    rdx = v13275;

    // 0x180e75a16: sub r12, r10
    r12 = v13283;

    // 0x180e75a19: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9685;

    // 0x180e75a24: add r12, rdx
    r12 = v13297;

    // 0x180e75a27: mov r14, qword ptr [rbp - 0xb0]
    r14 = v8978;

    // 0x180e75a35: mov r11, qword ptr [rbp - 0x110]
    r11 = v11622;

    // 0x180e75a3f: mov r10, qword ptr [rbp - 0x118]
    r10 = v11535;

    // 0x180e75a49: mov rsi, r9
    rsi = v12981;

    // 0x180e75a52: mov r12, rax
    r12 = v13109;

    // 0x180e75a5f: imul rdx, rcx
    rdx = v13376;

    // 0x180e75a70: imul rcx, qword ptr [rbp - 0x160]
    rcx = v9849;

    // 0x180e75a7f: mov r9, r14
    r9 = v13327;

    // 0x180e75a82: mov rcx, r11
    rcx = v13340;

    // 0x180e75a88: mov rax, r10
    rax = v13349;

    // 0x180e75a98: mov r13, rsi
    r13 = v13358;

    // 0x180e75a9b: mov rax, qword ptr [rbp - 0x168]
    rax = v9862;

    // 0x180e75aa2: imul rcx, rax
    rcx = v13445;

    // 0x180e75ab0: imul rdx, rcx
    rdx = t214;

    // 0x180e75ab4: add rdx, rax
    rdx = t215;

    // 0x180e75ac1: imul rsi, rax
    rsi = t216;

    // 0x180e75acf: imul r10, rcx
    r10 = t217;

    // 0x180e75ad3: add rsi, r10
    rsi = t218;

    // 0x180e75ad6: mov rcx, rsi
    rcx = v13477;

    // 0x180e75add: mov r11, rbx
    r11 = v12630;

    // 0x180e75ae0: mov r14, rbx
    r14 = v12630;

    // 0x180e75ae7: or r11, r15
    r11 = v13291;

    // 0x180e75aea: sub r10, rcx
    r10 = v13473;

    // 0x180e75af1: add rdx, rcx
    rdx = v13457;

    // 0x180e75af4: sub rsi, rcx
    rsi = v13477;

    // 0x180e75af7: add rdx, r10
    rdx = v13525;

    // 0x180e75afa: sub rsi, r10
    rsi = v13533;

    // 0x180e75b01: mov r15, rdi
    r15 = v13313;

    // 0x180e75b04: add rsi, rdx
    rsi = v13541;

    // 0x180e75b0e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12433;

    // 0x180e75b23: mov rdi, qword ptr [rbp - 0x170]
    rdi = v9888;

    // 0x180e75b2e: mov r10, qword ptr [rbp - 0x10]
    r10 = v11881;

    // 0x180e75b44: add rcx, rdx
    rcx = v13599;

    // 0x180e75b71: mov r11, rdi
    r11 = v13597;

    // 0x180e75b78: add rbx, r11
    rbx = v13625;

    // 0x180e75b88: add r10, rsi
    r10 = v13653;

    // 0x180e75b8b: imul r10, r12
    r10 = v13661;

    // 0x180e75b8f: add rcx, r10
    rcx = v13669;

    // 0x180e75b9c: mov r10, rdi
    r10 = v13597;

    // 0x180e75b9f: mov r12, qword ptr [rbp - 0x178]
    r12 = v9927;

    // 0x180e75ba9: imul r10, qword ptr [rbp - 0x78]
    r10 = v13704;

    // 0x180e75bcd: add r11, rsi
    r11 = v13681;

    // 0x180e75bd0: add rax, r11
    rax = v13736;

    // 0x180e75bd3: add rbx, r11
    rbx = v13736;

    // 0x180e75bd6: add rdx, rsi
    rdx = v13681;

    // 0x180e75bd9: imul rsi, r13
    rsi = v13681;

    // 0x180e75be9: mov rsi, rax
    rsi = v13780;

    // 0x180e75bf0: sub rdx, rsi
    rdx = v13788;

    // 0x180e75bf7: sub rbx, rsi
    rbx = v13796;

    // 0x180e75bfa: add rsi, rdx
    rsi = v13818;

    // 0x180e75bfd: sub rbx, rdx
    rbx = v13822;

    // 0x180e75c00: add rcx, rsi
    rcx = v13830;

    // 0x180e75c03: sub rax, rsi
    rax = v13780;

    // 0x180e75c0b: add rcx, rbx
    rcx = v13862;

    // 0x180e75c0e: sub rax, rbx
    rax = v13854;

    // 0x180e75c15: add rax, rcx
    rax = v13866;

    // 0x180e75c1f: mov rdx, qword ptr [rbp - 0x180]
    rdx = v9914;

    // 0x180e75c37: mov r10, qword ptr [rbp - 0x188]
    r10 = v9901;

    // 0x180e75c51: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9412;

    // 0x180e75c55: mov r11, qword ptr [rbp - 0x90]
    r11 = v9182;

    // 0x180e75c5f: mov rax, rdx
    rax = v13949;

    // 0x180e75c62: mov rsi, rdx
    rsi = v13949;

    // 0x180e75c69: or rax, r8
    rax = v13189;

    // 0x180e75c6c: mov dl, byte ptr [rbp - 1]
    rdx = t219;

    // 0x180e75c6f: and dl, byte ptr [rbp - 0x20]
    rdx = t220;

    // 0x180e75c72: and dl, byte ptr [rbp - 2]
    rdx = t221;

    // 0x180e75c75: movzx r8d, dl
    r8 = t222;

    // 0x180e75c79: mov edx, r8d
    rdx = t222;

    // 0x180e75c7f: or rdx, rax
    rdx = v13971;

    // 0x180e75c82: mov al, byte ptr [rbp - 4]
    rax = t223;

    // 0x180e75c85: and al, byte ptr [rbp - 3]
    rax = t224;

    // 0x180e75c88: and al, byte ptr [rbp - 5]
    rax = t225;

    // 0x180e75c8b: movzx edi, al
    rdi = t226;

    // 0x180e75c90: or rdi, rdx
    rdi = v14007;

    // 0x180e75c93: or rdi, qword ptr [rbp - 0x148]
    rdi = v10590;

    // 0x180e75c9a: mov rax, qword ptr [rbp - 0x158]
    rax = v10704;

    // 0x180e75ca1: or rax, qword ptr [rbp - 0xe8]
    rax = v10800;

    // 0x180e75ca8: or rax, rdi
    rax = v14048;

    // 0x180e75cab: or rax, r13
    rax = v13443;

    // 0x180e75cb5: add rdx, r10
    rdx = v14078;

    // 0x180e75cb8: add rax, qword ptr [rbp - 0xf8]
    rax = v11016;

    // 0x180e75cd4: mov rax, qword ptr [rbp - 0x190]
    rax = v9795;

    // 0x180e75cec: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9810;

    // 0x180e75d6c: mov rdx, r11
    rdx = v13947;

    // 0x180e75d6f: mov rax, qword ptr [rbp - 0x98]
    rax = v9138;

    // 0x180e75d89: and r8b, dl
    r8 = t227;

    // 0x180e75da6: add r14, r15
    r14 = v14385;

    // 0x180e75da9: mov al, byte ptr [rbp - 2]
    rax = t228;

    // 0x180e75dac: and al, byte ptr [rbp - 0x20]
    rax = t229;

    // 0x180e75daf: and al, byte ptr [rbp - 1]
    rax = t230;

    // 0x180e75db2: movzx r15d, al
    r15 = t231;

    // 0x180e75dc6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12010;

    // 0x180e75dca: imul r11, rdi
    r11 = v14448;

    // 0x180e75dec: mov rbx, rdx
    rbx = v14502;

    // 0x180e75dfc: mov r14, qword ptr [rbp - 0xa0]
    r14 = v10394;

    // 0x180e75e03: imul r13, r14
    r13 = v14477;

    // 0x180e75e1d: mov r10, r11
    r10 = v14570;

    // 0x180e75e24: sub r12, r10
    r12 = v14552;

    // 0x180e75e2b: sub rbx, r10
    rbx = v14560;

    // 0x180e75e2e: sub rbx, r12
    rbx = v14596;

    // 0x180e75e31: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13949;

    // 0x180e75e3f: add rax, r10
    rax = v14544;

    // 0x180e75e42: sub r11, r10
    r11 = v14570;

    // 0x180e75e45: add rax, r12
    rax = v14625;

    // 0x180e75e48: sub r11, r12
    r11 = v14633;

    // 0x180e75e4b: add rax, rbx
    rax = v14641;

    // 0x180e75e4e: sub r11, rbx
    r11 = v14649;

    // 0x180e75e55: add r11, rax
    r11 = v14657;

    // 0x180e75e5c: mov r12, qword ptr [rbp - 0x18]
    r12 = v9659;

    // 0x180e75e67: mov al, byte ptr [rbp - 3]
    rax = t232;

    // 0x180e75e6a: and al, byte ptr [rbp - 5]
    rax = t233;

    // 0x180e75e6d: mov r10b, byte ptr [rbp - 4]
    r10 = t223;

    // 0x180e75e74: mov r13, r12
    r13 = v14695;

    // 0x180e75e83: mov r12, qword ptr [rbp - 0xb0]
    r12 = v8978;

    // 0x180e75e92: mov rax, r11
    rax = v14677;

    // 0x180e75ecd: mov r11, qword ptr [rbp - 0x100]
    r11 = v9940;

    // 0x180e75f06: mov rcx, r11
    rcx = v14837;

    // 0x180e75f28: add rax, rcx
    rax = v14950;

    // 0x180e75f3d: sub rcx, rax
    rcx = v14960;

    // 0x180e75f40: add rcx, rdx
    rcx = v14976;

    // 0x180e75f47: add rax, r9
    rax = v14978;

    // 0x180e75f54: add rdx, rax
    rdx = v15010;

    // 0x180e75f57: add rdx, rcx
    rdx = v15012;

    // 0x180e75f5a: mov rax, rdx
    rax = v15020;

    // 0x180e75f99: mov r13, qword ptr [rbp - 0x10]
    r13 = v11881;

    // 0x180e75fab: lea rdx, [rcx + r9]
    rdx = v15078;

    // 0x180e75faf: imul rdx, rdi
    rdx = v15080;

    // 0x180e75fb6: mov rsi, rcx
    rsi = v15086;

    // 0x180e75fb9: imul rsi, r14
    rsi = v15094;

    // 0x180e75fc7: mov r14, qword ptr [rbp - 0x30]
    r14 = v12182;

    // 0x180e75fd9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v11861;

    // 0x180e75fea: lea r11, [rcx + r9]
    r11 = v15078;

    // 0x180e76000: add rax, r10
    rax = v15062;

    // 0x180e76003: mov r8, qword ptr [rbp - 0x58]
    r8 = v12630;

    // 0x180e7600b: sub r10, rax
    r10 = v15104;

    // 0x180e7600e: add r10, r15
    r10 = v15138;

    // 0x180e76011: add rax, r14
    rax = v15140;

    // 0x180e7601e: add r14, rax
    r14 = v15182;

    // 0x180e76021: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9685;

    // 0x180e7602c: add r14, r10
    r14 = v15184;

    // 0x180e76037: add rbx, rdi
    rbx = v15110;

    // 0x180e7603a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v12497;

    // 0x180e7603e: sub rdi, rbx
    rdi = t234;

    // 0x180e7604b: add rax, rdi
    rax = t235;

    // 0x180e76052: mov rdi, qword ptr [rbp - 0x70]
    rdi = v12594;

    // 0x180e76056: sub rdi, rbx
    rdi = t236;

    // 0x180e76059: sub rdi, rax
    rdi = v15251;

    // 0x180e7605c: mov r10, rdi
    r10 = v15259;

    // 0x180e76069: add rdi, r10
    rdi = t237;

    // 0x180e76073: add rbx, rax
    rbx = v15279;

    // 0x180e76087: add rax, rdi
    rax = v15297;

    // 0x180e760a0: sub rcx, r11
    rcx = v15124;

    // 0x180e760ad: add rdi, rcx
    rdi = v15342;

    // 0x180e760b4: sub rcx, rdi
    rcx = v15334;

    // 0x180e760c1: add r8, rcx
    r8 = v15364;

    // 0x180e760c9: sub rcx, r8
    rcx = v15356;

    // 0x180e760cc: add rcx, r9
    rcx = v15078;

    // 0x180e760d3: add rax, qword ptr [rbp - 0xc8]
    rax = v9757;

    // 0x180e760e0: add rax, r11
    rax = v15414;

    // 0x180e760e3: add rax, rdi
    rax = v15422;

    // 0x180e760e6: add rax, r8
    rax = v15430;

    // 0x180e760e9: add rax, rcx
    rax = v15438;

    // 0x180e76104: pop rbp
    rbp = v8123;

    // 0x180c8b56a: mov rbp, rsp
    rbp = v15485;

    // 0x180c8b56d: sub rsp, 0x200
    rsp = 0x7fff001fec30;

    // 0x180c8b574: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v8703;

    // 0x180c8b5b3: mov rcx, rsi
    rcx = v15535;

    // 0x180c8b5b6: mov r8, rsi
    r8 = v15535;

    // 0x180c8b5ce: mov r10, rcx
    r10 = v15565;

    // 0x180c8b5df: mov rcx, r8
    rcx = v15563;

    // 0x180c8b5e2: mov r9, r8
    r9 = v15563;

    // 0x180c8b5f5: mov r11, rcx
    r11 = v15639;

    // 0x180c8b654: imul r8, rdi
    r8 = v15762;

    // 0x180c8b658: mov r13, rdi
    r13 = v15728;

    // 0x180c8b665: imul rax, qword ptr [r12 + 0xb8]
    rax = t238;

    // 0x180c8b675: mov rax, r9
    rax = v15637;

    // 0x180c8b689: mov rcx, r10
    rcx = v15602;

    // 0x180c8b6cd: mov r9, r12
    r9 = v15894;

    // 0x180c8b6d3: imul r9, r13
    r9 = v15898;

    // 0x180c8b703: mov r15, rbx
    r15 = v15962;

    // 0x180c8b72e: mov rbx, r12
    rbx = v15894;

    // 0x180c8b731: mov rdi, r12
    rdi = v15894;

    // 0x180c8b737: imul rbx, r13
    rbx = v16053;

    // 0x180c8b742: mov r13, rax
    r13 = v15793;

    // 0x180c8b76f: mov rax, qword ptr [rbp - 0xd0]
    rax = v14760;

    // 0x180c8b776: mov r11, qword ptr [rax]
    r11 = v12751;

    // 0x180c8b780: mov r11, qword ptr [rax + 8]
    r11 = v8348;

    // 0x180c8b78b: mov r11, qword ptr [rax + 0x38]
    r11 = v12884;

    // 0x180c8b796: mov rcx, qword ptr [rax + 0x50]
    rcx = v8539;

    // 0x180c8b79e: mov r11, qword ptr [rax + 0x78]
    r11 = v13003;

    // 0x180c8b7a9: mov r11, qword ptr [rax + 0x80]
    r11 = v13319;

    // 0x180c8b7b7: mov r11, qword ptr [rax + 0xc8]
    r11 = v13582;

    // 0x180c8b7c5: mov r11, qword ptr [rax + 0xf0]
    r11 = v8552;

    // 0x180c8b7d3: mov r11, qword ptr [rax + 0x120]
    r11 = v8351;

    // 0x180c8b7e1: mov r12, qword ptr [rax + 0x170]
    r12 = v13886;

    // 0x180c8b7ef: mov r12, qword ptr [rax + 0x178]
    r12 = v8123;

    // 0x180c8b7fd: mov r12, qword ptr [rax + 0x190]
    r12 = v14133;

    // 0x180c8b80b: mov rax, qword ptr [rbp - 0x88]
    rax = v15741;

    // 0x180c8b82e: mov r12, rdi
    r12 = v16051;

    // 0x180c8b834: mov r9, qword ptr [rbp - 0x50]
    r9 = v15774;

    // 0x180c8b838: imul rdi, r9
    rdi = v16344;

    // 0x180c8b84d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15814;

    // 0x180c8b865: mov rax, qword ptr [rbp - 0x80]
    rax = v15906;

    // 0x180c8b869: mov rax, qword ptr [rax + rsi]
    rax = v16304;

    // 0x180c8b874: mov rax, qword ptr [rbx + r10]
    rax = v16304;

    // 0x180c8b87f: mov r13, qword ptr [rbp - 0x48]
    r13 = v15665;

    // 0x180c8b888: mov rcx, qword ptr [rdi + r14]
    rcx = v16304;

    // 0x180c8b8a0: mov rax, r12
    rax = v16342;

    // 0x180c8b8a6: imul rax, r9
    rax = v16496;

    // 0x180c8b8aa: mov rax, qword ptr [rax + rdx]
    rax = v16304;

    // 0x180c8b8bf: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15520;

    // 0x180c8b8c6: sub r11, r12
    r11 = t239;

    // 0x180c8b8c9: add r11, rax
    r11 = t240;

    // 0x180c8b8d6: add rax, r11
    rax = t241;

    // 0x180c8b8d9: imul rax, r9
    rax = v16550;

    // 0x180c8b8e2: mov r14, r12
    r14 = v16342;

    // 0x180c8b8ec: mov rbx, qword ptr [rbp - 0x58]
    rbx = v16187;

    // 0x180c8b90d: mov rdi, rax
    rdi = v16562;

    // 0x180c8b910: mov r10, rax
    r10 = v16562;

    // 0x180c8b913: xor rdi, rsi
    rdi = v16595;

    // 0x180c8b91a: mov rcx, rdi
    rcx = v16608;

    // 0x180c8b921: mov r9, rdi
    r9 = v16608;

    // 0x180c8b949: mov rsi, r10
    rsi = v16599;

    // 0x180c8b94c: mov r11, r10
    r11 = v16599;

    // 0x180c8b94f: xor rsi, rdx
    rsi = v16658;

    // 0x180c8b956: mov rcx, rsi
    rcx = v16671;

    // 0x180c8b95d: mov rdi, rsi
    rdi = v16671;

    // 0x180c8b96e: mov r8, r12
    r8 = v16566;

    // 0x180c8b97b: mov r10, r9
    r10 = v16654;

    // 0x180c8b9a7: mov rsi, r11
    rsi = v16662;

    // 0x180c8b9aa: mov r14, r11
    r14 = v16662;

    // 0x180c8b9b1: xor rsi, rdx
    rsi = v16767;

    // 0x180c8b9b8: mov rcx, rsi
    rcx = v16791;

    // 0x180c8b9bf: mov rdi, rsi
    rdi = v16791;

    // 0x180c8b9f9: mov rsi, r14
    rsi = v16771;

    // 0x180c8b9fc: xor rsi, rdx
    rsi = v16864;

    // 0x180c8ba03: mov rcx, rsi
    rcx = v16875;

    // 0x180c8ba0a: mov rdi, rsi
    rdi = v16875;

    // 0x180c8ba52: mov r9, rcx
    r9 = v16971;

    // 0x180c8ba59: add rax, r8
    rax = v16713;

    // 0x180c8ba5c: mov r10, qword ptr [rbp - 0x50]
    r10 = v15774;

    // 0x180c8ba60: imul rax, r10
    rax = v16995;

    // 0x180c8ba69: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15793;

    // 0x180c8ba7e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v15814;

    // 0x180c8ba84: mov rdi, rdx
    rdi = v17049;

    // 0x180c8bab5: mov rdx, r12
    rdx = v16566;

    // 0x180c8bac5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15520;

    // 0x180c8bae0: add rbx, rdx
    rbx = v17124;

    // 0x180c8baf3: imul rbx, r10
    rbx = v17165;

    // 0x180c8bb05: mov rcx, rax
    rcx = v17185;

    // 0x180c8bb12: mov rsi, rax
    rsi = v17185;

    // 0x180c8bb15: mov r11, rax
    r11 = v17185;

    // 0x180c8bb26: or rsi, rdx
    rsi = v17200;

    // 0x180c8bb47: xor rax, rdi
    rax = v17273;

    // 0x180c8bb4e: mov rcx, rax
    rcx = v17282;

    // 0x180c8bb55: mov r9, rax
    r9 = v17282;

    // 0x180c8bb5c: shr r9, cl
    r9 = v17297;

    // 0x180c8bb7d: mov rdi, r11
    rdi = v17209;

    // 0x180c8bb80: mov r13, r11
    r13 = v17209;

    // 0x180c8bb83: xor rdi, rax
    rdi = v17332;

    // 0x180c8bb8a: mov rcx, rdi
    rcx = v17345;

    // 0x180c8bb91: mov rbx, rdi
    rbx = v17345;

    // 0x180c8bbba: mov r11, rcx
    r11 = v17417;

    // 0x180c8bbcb: mov rdi, r13
    rdi = v17336;

    // 0x180c8bbce: mov rax, r13
    rax = v17336;

    // 0x180c8bbd5: xor rdi, r10
    rdi = v17432;

    // 0x180c8bbdc: mov rcx, rdi
    rcx = v17456;

    // 0x180c8bbe3: mov rbx, rdi
    rbx = v17456;

    // 0x180c8bbf7: mov r10, r9
    r10 = v17328;

    // 0x180c8bc26: xor rax, r9
    rax = v17544;

    // 0x180c8bc2d: mov rcx, rax
    rcx = v17553;

    // 0x180c8bc34: mov rbx, rax
    rbx = v17553;

    // 0x180c8bc71: imul rdx, rcx
    rdx = v17313;

    // 0x180c8bc7d: add rdx, qword ptr [rbp - 0x130]
    rdx = v16713;

    // 0x180c8bc89: mov rax, qword ptr [rbp - 0x28]
    rax = v15793;

    // 0x180c8bc96: mov r10, qword ptr [rbp - 0x50]
    r10 = v15774;

    // 0x180c8bc9a: imul rdx, r10
    rdx = v17664;

    // 0x180c8bca6: mov r9, qword ptr [rbp - 0x18]
    r9 = v15814;

    // 0x180c8bcad: mov rsi, r9
    rsi = v17718;

    // 0x180c8bce0: mov r11, qword ptr [rbp - 0x58]
    r11 = v16187;

    // 0x180c8bd21: or rdi, rcx
    rdi = v17858;

    // 0x180c8bd24: imul r9, rdi
    r9 = v17821;

    // 0x180c8bd31: mov r9, r10
    r9 = v17693;

    // 0x180c8bd34: imul r8, r10
    r8 = v17887;

    // 0x180c8bd3c: mov rax, rsi
    rax = v17901;

    // 0x180c8bd53: mov rdx, rsi
    rdx = v17901;

    // 0x180c8bd56: mov r8, rsi
    r8 = v17901;

    // 0x180c8bd6d: or rsi, rcx
    rsi = v17916;

    // 0x180c8bd70: mov rax, r12
    rax = v16566;

    // 0x180c8bd79: imul rax, rdi
    rax = v17979;

    // 0x180c8bd80: imul rax, r9
    rax = v17999;

    // 0x180c8bd84: mov r14, r9
    r14 = v17895;

    // 0x180c8bd99: or rdx, rcx
    rdx = v18015;

    // 0x180c8bd9f: imul r12, rdi
    r12 = v18052;

    // 0x180c8bdc2: mov rdi, rcx
    rdi = v18074;

    // 0x180c8bdc5: mov r9, rcx
    r9 = v18074;

    // 0x180c8bdc8: xor rdi, rsi
    rdi = v18078;

    // 0x180c8bdcf: mov rcx, rdi
    rcx = v18091;

    // 0x180c8bdd6: mov r8, rdi
    r8 = v18091;

    // 0x180c8bdea: mov r10, r8
    r10 = v18135;

    // 0x180c8bdf7: mov rdi, r9
    rdi = v18082;

    // 0x180c8bdfa: xor rdi, rdx
    rdi = v18141;

    // 0x180c8be01: mov rcx, rdi
    rcx = v18152;

    // 0x180c8be08: mov rsi, rdi
    rsi = v18152;

    // 0x180c8be1f: mov r8, r9
    r8 = v18082;

    // 0x180c8be22: mov r11, r9
    r11 = v18082;

    // 0x180c8be25: xor r8, rdi
    r8 = v18188;

    // 0x180c8be2c: mov rcx, r8
    rcx = v18201;

    // 0x180c8be33: mov r9, r8
    r9 = v18201;

    // 0x180c8be48: imul r12, r14
    r12 = v18120;

    // 0x180c8be79: mov r10, rdi
    r10 = v18301;

    // 0x180c8be8d: mov r8, r11
    r8 = v18192;

    // 0x180c8be97: xor r8, rdi
    r8 = v18316;

    // 0x180c8be9e: mov rcx, r8
    rcx = v18338;

    // 0x180c8bea5: mov r9, r8
    r9 = v18338;

    // 0x180c8bed6: mov r8, r11
    r8 = v18192;

    // 0x180c8bed9: xor r8, rdi
    r8 = v18401;

    // 0x180c8bee0: mov rcx, r8
    rcx = v18412;

    // 0x180c8bee7: mov r9, r8
    r9 = v18412;

    // 0x180c8bf35: mov rdi, r13
    rdi = v18469;

    // 0x180c8bf38: xor rdi, rsi
    rdi = v18507;

    // 0x180c8bf3f: mov rcx, rdi
    rcx = v18518;

    // 0x180c8bf46: mov r8, rdi
    r8 = v18518;

    // 0x180c8bf65: mov rsi, r13
    rsi = v18469;

    // 0x180c8bf68: xor rsi, rdx
    rsi = v18562;

    // 0x180c8bf6f: mov rcx, rsi
    rcx = v18573;

    // 0x180c8bf76: mov rdi, rsi
    rdi = v18573;

    // 0x180c8bf91: sub r11, rax
    r11 = v18613;

    // 0x180c8bf9b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15520;

    // 0x180c8bfa6: imul r11, rcx
    r11 = v18623;

    // 0x180c8bfca: mov r8, r13
    r8 = v18469;

    // 0x180c8bfcd: xor r8, rdx
    r8 = v18678;

    // 0x180c8bfd4: mov rcx, r8
    rcx = v18689;

    // 0x180c8bfdb: mov r9, r8
    r9 = v18689;

    // 0x180c8c001: mov rsi, rdx
    rsi = v18753;

    // 0x180c8c015: mov r8, r13
    r8 = v18469;

    // 0x180c8c018: xor r8, rdx
    r8 = v18768;

    // 0x180c8c01f: mov rcx, r8
    rcx = v18779;

    // 0x180c8c026: mov r9, r8
    r9 = v18779;

    // 0x180c8c068: mov r10, r13
    r10 = v18469;

    // 0x180c8c06b: xor r10, rdx
    r10 = v18874;

    // 0x180c8c072: mov rcx, r10
    rcx = v18885;

    // 0x180c8c079: mov rsi, r10
    rsi = v18885;

    // 0x180c8c099: add r11, rax
    r11 = v18651;

    // 0x180c8c09c: mov rax, rsi
    rax = v18927;

    // 0x180c8c0b9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v16662;

    // 0x180c8c0bd: xor rsi, rax
    rsi = v18973;

    // 0x180c8c0c4: mov rcx, rsi
    rcx = v18984;

    // 0x180c8c0cb: mov rdx, rsi
    rdx = v18984;

    // 0x180c8c0fc: mov rax, qword ptr [rbp - 0x10]
    rax = v16971;

    // 0x180c8c107: mov r8, rdx
    r8 = v19024;

    // 0x180c8c10d: sub r8, rdi
    r8 = v19099;

    // 0x180c8c121: mov rax, r8
    rax = v19107;

    // 0x180c8c124: sub rax, r15
    rax = v19129;

    // 0x180c8c15d: mov rax, r13
    rax = v18469;

    // 0x180c8c164: sub rax, r13
    rax = v19221;

    // 0x180c8c16e: add rdi, rax
    rdi = v19228;

    // 0x180c8c171: mov r9, rax
    r9 = v19228;

    // 0x180c8c178: add r9, rdi
    r9 = v19240;

    // 0x180c8c186: add rax, r12
    rax = v19272;

    // 0x180c8c1af: add rbx, rsi
    rbx = v19299;

    // 0x180c8c1cb: xor rdx, r9
    rdx = v19335;

    // 0x180c8c1d2: or r13, r14
    r13 = v19286;

    // 0x180c8c1d8: mov r9, rcx
    r9 = v19212;

    // 0x180c8c1e8: mov r14, r9
    r14 = v19378;

    // 0x180c8c1ee: sub r13, rcx
    r13 = v19362;

    // 0x180c8c207: add r13, r9
    r13 = v19444;

    // 0x180c8c24e: or rdx, r12
    rdx = v19405;

    // 0x180c8c25b: mov r13, rdx
    r13 = v19547;

    // 0x180c8c25e: xor r13, r10
    r13 = v19554;

    // 0x180c8c265: mov rcx, r13
    rcx = v19565;

    // 0x180c8c26c: mov r12, r13
    r12 = v19565;

    // 0x180c8c287: mov r10, rdx
    r10 = v19547;

    // 0x180c8c28a: xor r10, rax
    r10 = v19605;

    // 0x180c8c291: mov rcx, r10
    rcx = v19616;

    // 0x180c8c298: mov r13, r10
    r13 = v19616;

    // 0x180c8c2c3: mov rax, rdx
    rax = v19547;

    // 0x180c8c2c6: xor rax, rsi
    rax = v19672;

    // 0x180c8c2cd: mov rcx, rax
    rcx = v19683;

    // 0x180c8c2d4: mov r13, rax
    r13 = v19683;

    // 0x180c8c2ff: xor rdx, rsi
    rdx = v19739;

    // 0x180c8c306: mov rcx, rdx
    rcx = v19748;

    // 0x180c8c30d: mov r13, rdx
    r13 = v19748;

    // 0x180c8c347: imul rbx, rax
    rbx = v19301;

    // 0x180c8c3ab: mov r10, qword ptr [rbp - 0x10]
    r10 = v19079;

    // 0x180c8c3cc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v17336;

    // 0x180c8c3d0: xor rsi, rdx
    rsi = v20030;

    // 0x180c8c3d7: mov rcx, rsi
    rcx = v20041;

    // 0x180c8c3de: mov rdi, rsi
    rdi = v20041;

    // 0x180c8c40c: mov r14, qword ptr [rbp - 0x20]
    r14 = v15520;

    // 0x180c8c42c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v19141;

    // 0x180c8c43a: sub r8, r15
    r8 = v20173;

    // 0x180c8c43d: sub r8, rcx
    r8 = v20181;

    // 0x180c8c440: mov rsi, rcx
    rsi = v20169;

    // 0x180c8c454: sub r8, rax
    r8 = v20189;

    // 0x180c8c46b: add r11, qword ptr [rbp - 0x108]
    r11 = v20231;

    // 0x180c8c472: add r11, r15
    r11 = v20239;

    // 0x180c8c475: add r11, rsi
    r11 = v20247;

    // 0x180c8c478: add r11, rax
    r11 = v20255;

    // 0x180c8c48c: add rax, rcx
    rax = v20273;

    // 0x180c8c48f: mov r15, rax
    r15 = v20285;

    // 0x180c8c499: mov r12, qword ptr [rbp - 0xb0]
    r12 = v16161;

    // 0x180c8c4a0: mov rax, qword ptr [rbp - 0xf8]
    rax = v16458;

    // 0x180c8c4a7: sub r12, rax
    r12 = t242;

    // 0x180c8c4aa: mov rcx, qword ptr [rbp - 0x60]
    rcx = v19044;

    // 0x180c8c4ae: mov rdi, rcx
    rdi = v20318;

    // 0x180c8c4b1: or rdi, qword ptr [rbp - 0x18]
    rdi = v18633;

    // 0x180c8c4bc: mov rsi, r9
    rsi = v20070;

    // 0x180c8c4bf: or rsi, r10
    rsi = v20008;

    // 0x180c8c4c2: or rsi, rdi
    rsi = v20322;

    // 0x180c8c4cc: imul r12, rsi
    r12 = v20310;

    // 0x180c8c4d0: add r12, rax
    r12 = t243;

    // 0x180c8c4d3: mov rax, rcx
    rax = v20318;

    // 0x180c8c4d6: mov rsi, qword ptr [rbp - 0x100]
    rsi = v16174;

    // 0x180c8c4fd: add rax, rsi
    rax = v20381;

    // 0x180c8c500: sub rdx, rsi
    rdx = t244;

    // 0x180c8c50a: mov r8, rsi
    r8 = v20415;

    // 0x180c8c52d: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v14760;

    // 0x180c8c550: or r8, r11
    r8 = v20519;

    // 0x180c8c55a: lea rsi, [r8 + rdx]
    rsi = t245;

    // 0x180c8c562: add rax, rsi
    rax = v20399;

    // 0x180c8c56f: mov r15, r14
    r15 = v20124;

    // 0x180c8c575: add rdi, rdx
    rdi = t246;

    // 0x180c8c578: sub rdx, rsi
    rdx = v20407;

    // 0x180c8c57b: sub rdi, rsi
    rdi = v20576;

    // 0x180c8c57e: add rcx, rdx
    rcx = t247;

    // 0x180c8c585: sub rdi, rcx
    rdi = v20592;

    // 0x180c8c592: add rsi, rdi
    rsi = t248;

    // 0x180c8c595: add rax, rcx
    rax = v20557;

    // 0x180c8c598: sub rdx, rcx
    rdx = v20584;

    // 0x180c8c59f: add rax, rsi
    rax = v20630;

    // 0x180c8c5a2: sub rdx, rsi
    rdx = v20638;

    // 0x180c8c5af: add rcx, rdx
    rcx = t249;

    // 0x180c8c5b6: add rcx, rax
    rcx = v20650;

    // 0x180c8c5ca: mov rax, rdi
    rax = v20701;

    // 0x180c8c5d4: mov rsi, qword ptr [rbp - 0x110]
    rsi = v16200;

    // 0x180c8c5db: sub rax, rsi
    rax = v20708;

    // 0x180c8c5eb: mov rcx, r10
    rcx = v20008;

    // 0x180c8c5f2: mov r8, qword ptr [rbp - 0x120]
    r8 = v15778;

    // 0x180c8c5f9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v17336;

    // 0x180c8c5fd: sub r8, rdx
    r8 = v20747;

    // 0x180c8c600: mov r14, qword ptr [rbp - 0xb0]
    r14 = v20349;

    // 0x180c8c607: imul r8, r14
    r8 = v20751;

    // 0x180c8c60b: add r8, rdx
    r8 = v20761;

    // 0x180c8c60e: sub rdx, rsi
    rdx = v20749;

    // 0x180c8c611: sub rdx, rcx
    rdx = v20773;

    // 0x180c8c61f: sub rax, rcx
    rax = v20733;

    // 0x180c8c622: sub rax, rdx
    rax = v20804;

    // 0x180c8c625: add rdx, rcx
    rdx = v20743;

    // 0x180c8c62c: add rdx, rax
    rdx = v20828;

    // 0x180c8c62f: mov rax, rsi
    rax = v20721;

    // 0x180c8c632: add rax, rdx
    rax = v20832;

    // 0x180c8c63c: add rdx, rax
    rdx = v20842;

    // 0x180c8c643: mov rax, qword ptr [rbp - 0x60]
    rax = v19044;

    // 0x180c8c647: mov r11, qword ptr [rbp - 0x118]
    r11 = v16213;

    // 0x180c8c66e: add rax, r11
    rax = v20883;

    // 0x180c8c685: add rdi, rcx
    rdi = v20923;

    // 0x180c8c688: add r11, rcx
    r11 = v20917;

    // 0x180c8c68b: mov rcx, rdi
    rcx = v20931;

    // 0x180c8c692: add rax, rcx
    rax = v20901;

    // 0x180c8c695: sub r11, rcx
    r11 = v20939;

    // 0x180c8c698: sub rdi, rcx
    rdi = v20931;

    // 0x180c8c69f: add rax, r13
    rax = v20953;

    // 0x180c8c6a2: sub rdi, r13
    rdi = v20969;

    // 0x180c8c6a5: sub r11, r13
    r11 = v20961;

    // 0x180c8c6b0: add rax, rdi
    rax = v20981;

    // 0x180c8c6b3: sub r11, rdi
    r11 = v20997;

    // 0x180c8c6ba: add r11, rax
    r11 = v21020;

    // 0x180c8c6dd: imul rax, r14
    rax = v21072;

    // 0x180c8c700: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v19496;

    // 0x180c8c717: mov rax, qword ptr [rbp - 0xe8]
    rax = v19521;

    // 0x180c8c722: add rdx, rax
    rdx = v21131;

    // 0x180c8c725: imul rdx, qword ptr [rbp - 0xd8]
    rdx = v21148;

    // 0x180c8c78b: mov r15, qword ptr [rbp - 0x48]
    r15 = v17901;

    // 0x180c8c794: mov r9, qword ptr [rbp - 0x50]
    r9 = v15774;

    // 0x180c8c7cf: mov r8, qword ptr [rbp - 0x58]
    r8 = v16187;

    // 0x180c8c7d9: mov rbx, rdi
    rbx = v21344;

    // 0x180c8c7ed: add rdi, qword ptr [rbp - 0x160]
    rdi = t250;

    // 0x180c8c7f4: add rdi, rcx
    rdi = t251;

    // 0x180c8c804: mov rcx, r9
    rcx = v21267;

    // 0x180c8c856: mov rax, qword ptr [rbp - 0xb8]
    rax = v20111;

    // 0x180c8c868: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17417;

    // 0x180c8c89b: mov rsi, rdi
    rsi = v21375;

    // 0x180c8c89e: shr rdi, 0x38
    rdi = t252;

    // 0x180c8c8a2: sub dil, r14b
    rdi = t253;

    // 0x180c8c8ad: mov eax, edi
    rax = t254;

    // 0x180c8c8af: mul r12b
    rax = t255;

    // 0x180c8c8b2: mov ebx, eax
    rbx = t256;

    // 0x180c8c8b4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v19044;

    // 0x180c8c8b8: mov rdi, rdx
    rdi = v21663;

    // 0x180c8c8bb: mov rax, qword ptr [rbp - 0x158]
    rax = v16291;

    // 0x180c8c8db: sub rcx, rax
    rcx = v21686;

    // 0x180c8c8e5: mov rax, r15
    rax = v21249;

    // 0x180c8c8e8: add rcx, r15
    rcx = v21249;

    // 0x180c8c8fe: sub rsi, rax
    rsi = v21626;

    // 0x180c8c901: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18633;

    // 0x180c8c905: imul rsi, rcx
    rsi = v21759;

    // 0x180c8c91a: mov rax, qword ptr [rbp - 0xc8]
    rax = v16148;

    // 0x180c8c94d: add bl, r14b
    rbx = t257;

    // 0x180c8c956: mov rsi, rax
    rsi = v21861;

    // 0x180c8c982: imul rax, rcx
    rax = v21921;

    // 0x180c8c98a: mov rax, rcx
    rax = v21767;

    // 0x180c8c997: imul r13, rcx
    r13 = v21946;

    // 0x180c8c99b: mov r8, rcx
    r8 = v21767;

    // 0x180c8c9a8: imul rax, rcx
    rax = v21954;

    // 0x180c8c9ac: mov rdi, rax
    rdi = v21956;

    // 0x180c8c9bd: mov rax, qword ptr [rbp - 0x90]
    rax = v16265;

    // 0x180c8c9c8: mov r14, qword ptr [rbp - 0x100]
    r14 = v20701;

    // 0x180c8c9cf: mov r9, r14
    r9 = v21981;

    // 0x180c8c9df: add r14, rbx
    r14 = v21977;

    // 0x180c8c9f4: sub rsi, r8
    rsi = v22009;

    // 0x180c8ca13: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v16226;

    // 0x180c8ca3a: add rdx, r10
    rdx = v22050;

    // 0x180c8ca3d: sub rcx, r10
    rcx = t258;

    // 0x180c8ca40: mov r15, qword ptr [rbp - 0x128]
    r15 = v21101;

    // 0x180c8ca51: add rax, rcx
    rax = t259;

    // 0x180c8ca54: add rax, r15
    rax = t260;

    // 0x180c8ca57: mov r10, qword ptr [rbp - 0xe8]
    r10 = v21156;

    // 0x180c8ca5e: add rax, r10
    rax = t261;

    // 0x180c8ca6b: mov r10, qword ptr [rbp - 0x10]
    r10 = v19079;

    // 0x180c8ca73: add rdx, rax
    rdx = v22068;

    // 0x180c8ca76: sub rcx, rax
    rcx = v22076;

    // 0x180c8ca86: add rax, rcx
    rax = t262;

    // 0x180c8ca89: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v20160;

    // 0x180c8ca94: add rdx, rax
    rdx = v22139;

    // 0x180c8ca97: sub rcx, rax
    rcx = v22147;

    // 0x180c8caab: add rax, rcx
    rax = t263;

    // 0x180c8caae: mov rdi, qword ptr [rbp - 0x68]
    rdi = v20070;

    // 0x180c8cab6: add rdx, rax
    rdx = v22179;

    // 0x180c8cab9: sub rcx, rax
    rcx = v22187;

    // 0x180c8cac6: add rax, rcx
    rax = t264;

    // 0x180c8cacd: add rax, rdx
    rax = v22219;

    // 0x180c8cad0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v14760;

    // 0x180c8cade: mov rdi, qword ptr [rbp - 0x138]
    rdi = v16239;

    // 0x180c8cae5: mov rax, qword ptr [rbp - 0x1d8]
    rax = v16420;

    // 0x180c8caec: sub rdi, rax
    rdi = t265;

    // 0x180c8caef: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v20322;

    // 0x180c8caf6: imul rcx, rdi
    rcx = v22274;

    // 0x180c8cafd: sub r9, rcx
    r9 = t266;

    // 0x180c8cb0a: add r9, rdx
    r9 = t267;

    // 0x180c8cb0d: lea r11, [rcx + rax]
    r11 = t268;

    // 0x180c8cb11: sub rdi, rcx
    rdi = t269;

    // 0x180c8cb14: mov rax, r9
    rax = v22306;

    // 0x180c8cb1b: mov rdx, r10
    rdx = v22133;

    // 0x180c8cb1e: add r11, rax
    r11 = v22314;

    // 0x180c8cb21: sub rdi, rax
    rdi = v22316;

    // 0x180c8cb2b: sub r9, rax
    r9 = v22306;

    // 0x180c8cb35: add r8, rsi
    r8 = v22021;

    // 0x180c8cb38: sub r14, r8
    r14 = v21995;

    // 0x180c8cb3b: sub rbx, r8
    rbx = v21977;

    // 0x180c8cb5d: mov rax, qword ptr [rbp - 0x1b0]
    rax = v19297;

    // 0x180c8cb64: add rax, rcx
    rax = v22416;

    // 0x180c8cb79: mov rdi, qword ptr [rbp - 0x38]
    rdi = v21711;

    // 0x180c8cb85: mov rax, qword ptr [rbp - 0x18]
    rax = v21956;

    // 0x180c8cb89: sub rax, qword ptr [rbp - 0xa0]
    rax = v22464;

    // 0x180c8cbad: sub rbx, rdx
    rbx = v22400;

    // 0x180c8cbb0: add rcx, rbx
    rcx = v22443;

    // 0x180c8cbb3: mov r10, r12
    r10 = v22173;

    // 0x180c8cbc4: mov r12, qword ptr [rbp - 0x170]
    r12 = v21249;

    // 0x180c8cbcf: add r12, qword ptr [rbp - 0xa8]
    r12 = v21690;

    // 0x180c8cbd6: sub r12, rdi
    r12 = v22527;

    // 0x180c8cbdd: sub rax, r15
    rax = v22466;

    // 0x180c8cbf9: mov rax, qword ptr [rbp - 0x138]
    rax = v22340;

    // 0x180c8cc04: add r11, r10
    r11 = v22332;

    // 0x180c8cc07: sub r9, r10
    r9 = v22359;

    // 0x180c8cc0a: sub rax, r10
    rax = v22591;

    // 0x180c8cc0d: mov r15, qword ptr [rbp - 0x68]
    r15 = v20070;

    // 0x180c8cc15: add r11, r9
    r11 = v22597;

    // 0x180c8cc18: sub rax, r9
    rax = v22613;

    // 0x180c8cc1f: add rax, r11
    rax = v22627;

    // 0x180c8cc22: mov r10, qword ptr [rbp - 0xd0]
    r10 = v14760;

    // 0x180c8cc30: mov rdi, qword ptr [rbp - 0x160]
    rdi = v16252;

    // 0x180c8cc37: mov rax, qword ptr [rbp - 0x1e8]
    rax = v16508;

    // 0x180c8cc3e: sub rdi, rax
    rdi = t270;

    // 0x180c8cc41: mov r9, qword ptr [rbp - 0xb0]
    r9 = v20349;

    // 0x180c8cc48: imul rdi, r9
    rdi = v22672;

    // 0x180c8cc4c: add rdi, rax
    rdi = t271;

    // 0x180c8cc56: sub r14, rdx
    r14 = v22392;

    // 0x180c8cc59: sub r14, rcx
    r14 = v22705;

    // 0x180c8cc60: sub rbx, rcx
    rbx = v22497;

    // 0x180c8cc63: sub rbx, r14
    rbx = v22725;

    // 0x180c8cc70: add rdi, rbx
    rdi = v22741;

    // 0x180c8cc73: add rsi, qword ptr [rbp - 0xc0]
    rsi = v22003;

    // 0x180c8cc7a: add rsi, rdx
    rsi = v22493;

    // 0x180c8cc7d: add rsi, rcx
    rsi = v22515;

    // 0x180c8cc80: add rsi, r14
    rsi = v22721;

    // 0x180c8cc87: add rsi, rdi
    rsi = v22783;

    // 0x180c8cc8a: mov r11, r10
    r11 = v22655;

    // 0x180c8cc94: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v16278;

    // 0x180c8cc9b: mov rax, qword ptr [rbp - 0x1f0]
    rax = v16433;

    // 0x180c8cca2: sub rcx, rax
    rcx = t272;

    // 0x180c8cca5: imul rcx, r9
    rcx = v22812;

    // 0x180c8cca9: add rcx, rax
    rcx = t273;

    // 0x180c8ccbf: mov r9, qword ptr [rbp - 0x58]
    r9 = v16187;

    // 0x180c8ccc3: mov rax, qword ptr [rbp - 0x118]
    rax = v21193;

    // 0x180c8cccd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v21690;

    // 0x180c8ccd4: add rax, rdi
    rax = v22853;

    // 0x180c8ccd7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v22449;

    // 0x180c8ccdb: sub rax, rsi
    rax = v22863;

    // 0x180c8ccde: sub rax, r12
    rax = v22873;

    // 0x180c8ccf2: add r8, rdi
    r8 = v22899;

    // 0x180c8ccf9: sub r8, rsi
    r8 = v22903;

    // 0x180c8ccfc: mov rax, rsi
    rax = v22871;

    // 0x180c8ccff: sub r8, r12
    r8 = v22915;

    // 0x180c8cd02: sub r8, rdx
    r8 = v22925;

    // 0x180c8cd12: add rcx, qword ptr [rbp - 0x158]
    rcx = v16291;

    // 0x180c8cd19: add rcx, rax
    rcx = v22923;

    // 0x180c8cd1c: add rcx, r12
    rcx = v22543;

    // 0x180c8cd1f: add rcx, rdx
    rcx = v22911;

    // 0x180c8cd26: add rcx, rsi
    rcx = v22983;

    // 0x180c8cd30: mov r8, qword ptr [rbp - 0x188]
    r8 = v21769;

    // 0x180c8cd37: add r8, qword ptr [rbp - 0x48]
    r8 = v23006;

    // 0x180c8cd3b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v21788;

    // 0x180c8cd4e: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v18753;

    // 0x180c8cd57: mov rax, rdx
    rax = v23018;

    // 0x180c8cd5a: sub rax, r8
    rax = t274;

    // 0x180c8cd61: mov rdx, qword ptr [rbp - 0x50]
    rdx = v21420;

    // 0x180c8cd6b: mov rsi, qword ptr [rbp - 0x180]
    rsi = v21344;

    // 0x180c8cd76: sub rsi, r8
    rsi = t275;

    // 0x180c8cd79: add r8, rcx
    r8 = v23008;

    // 0x180c8cd7c: sub rsi, rcx
    rsi = v23080;

    // 0x180c8cd7f: mov rax, rsi
    rax = v23096;

    // 0x180c8cd82: mov r14, rsi
    r14 = v23096;

    // 0x180c8cd89: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v19024;

    // 0x180c8cd90: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21809;

    // 0x180c8cd9b: sub rcx, r8
    rcx = t276;

    // 0x180c8cd9e: mov rbx, r8
    rbx = v23088;

    // 0x180c8cda1: sub rcx, rax
    rcx = v23135;

    // 0x180c8cda4: mov r9, qword ptr [rbp - 0xb8]
    r9 = v20111;

    // 0x180c8cdae: mov rsi, rdx
    rsi = v23064;

    // 0x180c8cdb1: imul r9, rcx
    r9 = 0x0;

    // 0x180c8cdb5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v21929;

    // 0x180c8cdce: mov r12, qword ptr [rbp - 0xc8]
    r12 = v21861;

    // 0x180c8cddb: mov r8, rdi
    r8 = v23112;

    // 0x180c8cdf4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v21537;

    // 0x180c8cdfa: sub r14, rax
    r14 = v23106;

    // 0x180c8cdfd: sub r14, r9
    r14 = v23250;

    // 0x180c8ce00: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v20143;

    // 0x180c8ce0a: mov r10, qword ptr [rbp - 0x190]
    r10 = v21830;

    // 0x180c8ce14: mov r8, rcx
    r8 = v23268;

    // 0x180c8ce17: mov rcx, r10
    rcx = v23278;

    // 0x180c8ce1a: sub rcx, rbx
    rcx = t277;

    // 0x180c8ce1d: lea rsi, [rbx + rax]
    rsi = v23143;

    // 0x180c8ce21: sub rcx, rax
    rcx = v23290;

    // 0x180c8ce24: mov rax, rdi
    rax = v23243;

    // 0x180c8ce27: imul r14, rdi
    r14 = 0x0;

    // 0x180c8ce2b: sub rcx, r14
    rcx = v23300;

    // 0x180c8ce2e: mov rdi, r9
    rdi = v23164;

    // 0x180c8ce31: sub rcx, r9
    rcx = v23314;

    // 0x180c8ce34: add rdi, rsi
    rdi = v23298;

    // 0x180c8ce37: add rdi, r14
    rdi = v23332;

    // 0x180c8ce3e: mov rsi, rax
    rsi = v23308;

    // 0x180c8ce41: add rdi, rcx
    rdi = v23340;

    // 0x180c8ce62: mov rax, rdi
    rax = v23354;

    // 0x180c8ce65: shr rax, 0x30
    rax = t278;

    // 0x180c8ce77: shr rdi, 0x20
    rdi = t279;

    // 0x180c8ce83: mov rax, qword ptr [rbp - 0x28]
    rax = v23018;

    // 0x180c8ce8b: mov bl, byte ptr [rbp - 2]
    rbx = t280;

    // 0x180c8ce8e: sub al, bl
    rax = t281;

    // 0x180c8ce90: mov rcx, rax
    rcx = v23437;

    // 0x180c8ce9a: add cl, bl
    rcx = t282;

    // 0x180c8ce9c: sub r15b, cl
    r15 = t283;

    // 0x180c8ce9f: mov eax, r15d
    rax = t284;

    // 0x180c8cea2: mul byte ptr [rbp - 0x88]
    rax = t285;

    // 0x180c8cea8: mov ebx, eax
    rbx = t286;

    // 0x180c8cec1: mov rax, qword ptr [rbp - 0x40]
    rax = v23170;

    // 0x180c8cec8: add rax, rdx
    rax = v23508;

    // 0x180c8cecb: sub rdi, rdx
    rdi = v23510;

    // 0x180c8ced2: add rdi, rax
    rdi = v23518;

    // 0x180c8ced5: mov rax, qword ptr [rbp - 0x20]
    rax = v23116;

    // 0x180c8cedd: sub al, cl
    rax = t287;

    // 0x180c8cedf: sub al, bl
    rax = t287;

    // 0x180c8cee1: mov rdx, rax
    rdx = v23563;

    // 0x180c8ceeb: sub r8b, cl
    r8 = t283;

    // 0x180c8ceee: sub r8b, bl
    r8 = t283;

    // 0x180c8cef1: sub r8b, al
    r8 = t283;

    // 0x180c8cef8: sub r10b, cl
    r10 = t287;

    // 0x180c8cefb: sub r10b, bl
    r10 = t287;

    // 0x180c8cefe: sub r10b, al
    r10 = t287;

    // 0x180c8cf01: mov eax, r8d
    rax = t288;

    // 0x180c8cf07: mul dl
    rax = t289;

    // 0x180c8cf09: mov r8d, eax
    r8 = t290;

    // 0x180c8cf0c: sub r10b, al
    r10 = t287;

    // 0x180c8cf0f: mov eax, r10d
    rax = t291;

    // 0x180c8cf12: mul dl
    rax = t292;

    // 0x180c8cf14: add cl, bl
    rcx = t282;

    // 0x180c8cf16: add cl, sil
    rcx = t282;

    // 0x180c8cf19: add cl, r8b
    rcx = t282;

    // 0x180c8cf1c: add cl, al
    rcx = t282;

    // 0x180c8cf25: mov rax, rdi
    rax = v23538;

    // 0x180c8cf54: add rsi, 0x479ef
    rsi = 0x1803fce31;

    // 0x180c8cf68: add rdx, qword ptr [rbp - 0x130]
    rdx = 0x7643a5282b3adf2f;

    // 0x180c8cf74: mov edi, dword ptr [rbp - 0x144]
    rdi = 0x0;

    // 0x180c8cf85: mov ecx, eax
    rcx = 0x0;

    // 0x180c8cf87: mov rax, qword ptr [rbp - 0x198]
    rax = v21902;

    // 0x180c8cf92: sub al, sil
    rax = 0xcf;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t293;
    *(uint8_t*)0x7fff001fee4e = t294;
    *(uint8_t*)0x7fff001fee4d = t295;
    *(uint8_t*)0x7fff001fee4c = t296;
    *(uint8_t*)0x7fff001fee4b = t297;
    *(uint8_t*)0x7fff001fee4a = t298;
    *(uint8_t*)0x7fff001fee49 = t299;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t300;
    *(uint8_t*)0x7fff001fee7e = t301;
    *(uint8_t*)0x7fff001fee7d = t302;
    *(uint8_t*)0x7fff001fee7c = t303;
    *(uint8_t*)0x7fff001fee7b = t304;
    *(uint8_t*)0x7fff001fee7a = t305;
    *(uint8_t*)0x7fff001fee79 = t306;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t314;
    *(uint8_t*)0x7fff001feebe = t315;
    *(uint8_t*)0x7fff001feebd = t316;
    *(uint8_t*)0x7fff001feebc = t317;
    *(uint8_t*)0x7fff001feebb = t318;
    *(uint8_t*)0x7fff001feeba = t319;
    *(uint8_t*)0x7fff001feeb9 = t320;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t321;
    *(uint8_t*)0x7fff001feec6 = t322;
    *(uint8_t*)0x7fff001feec5 = t323;
    *(uint8_t*)0x7fff001feec4 = t324;
    *(uint8_t*)0x7fff001feec3 = t325;
    *(uint8_t*)0x7fff001feec2 = t326;
    *(uint8_t*)0x7fff001feec1 = t327;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t328;
    *(uint8_t*)0x7fff001feee6 = t329;
    *(uint8_t*)0x7fff001feee5 = t330;
    *(uint8_t*)0x7fff001feee4 = t331;
    *(uint8_t*)0x7fff001feee3 = t332;
    *(uint8_t*)0x7fff001feee2 = t333;
    *(uint8_t*)0x7fff001feee1 = t334;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t335;
    *(uint8_t*)0x7fff001feefe = t336;
    *(uint8_t*)0x7fff001feefd = t337;
    *(uint8_t*)0x7fff001feefc = t338;
    *(uint8_t*)0x7fff001feefb = t339;
    *(uint8_t*)0x7fff001feefa = t340;
    *(uint8_t*)0x7fff001feef9 = t341;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t342;
    *(uint8_t*)0x7fff001fef0e = t343;
    *(uint8_t*)0x7fff001fef0d = t344;
    *(uint8_t*)0x7fff001fef0c = t345;
    *(uint8_t*)0x7fff001fef0b = t346;
    *(uint8_t*)0x7fff001fef0a = t347;
    *(uint8_t*)0x7fff001fef09 = t348;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t349;
    *(uint8_t*)0x7fff001fef36 = t350;
    *(uint8_t*)0x7fff001fef35 = t351;
    *(uint8_t*)0x7fff001fef34 = t352;
    *(uint8_t*)0x7fff001fef33 = t353;
    *(uint8_t*)0x7fff001fef32 = t354;
    *(uint8_t*)0x7fff001fef31 = t355;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t363;
    *(uint8_t*)0x7fff001fef7e = t364;
    *(uint8_t*)0x7fff001fef7d = t365;
    *(uint8_t*)0x7fff001fef7c = t366;
    *(uint8_t*)0x7fff001fef7b = t367;
    *(uint8_t*)0x7fff001fef7a = t368;
    *(uint8_t*)0x7fff001fef79 = t369;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t370;
    *(uint8_t*)0x7fff001fefbe = t371;
    *(uint8_t*)0x7fff001fefbd = t372;
    *(uint8_t*)0x7fff001fefbc = t373;
    *(uint8_t*)0x7fff001fefbb = t374;
    *(uint8_t*)0x7fff001fefba = t375;
    *(uint8_t*)0x7fff001fefb9 = t376;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c83d3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b93bea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b93bfb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180991d9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180991dcd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x180991df1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa4bc536cd544e0cd;

    // 0x180991e04: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa4bc536cd544e0ce;

    // 0x180991e0a: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2879;

    // 0x180991e1d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf552de7ae0919704;

    // 0x180991e27: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2909;

    // 0x180991e3a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf552de7ae0919703;

    // 0x180991e41: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2941;

    // 0x180991e4b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2956;

    // 0x180991e53: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2974;

    // 0x180991e67: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x180991e71: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3012;

    // 0x180991e92: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3042;

    // 0x180991e9f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3063;

    // 0x180991f5b: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3222;

    // 0x180991f77: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180991f7e: mov dword ptr [rbp - 0x1c], esi
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x180991f93: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180991f9a: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3379;

    // 0x180991fa2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3392;

    // 0x180991fb4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180991fbb: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x180992029: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7348786c015e5adb;

    // 0x180992033: mov dword ptr [rbp - 0xb4], edi
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180992068: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3538;

    // 0x180992078: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa05bccb4a3d242e9;

    // 0x180992081: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v3663;

    // 0x1809920cc: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xa156007dac4344e6;

    // 0x1809920d3: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1809920f8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3799;

    // 0x180992112: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t377;
    *(uint8_t*)0x7fff001fece6 = t378;
    *(uint8_t*)0x7fff001fece5 = t379;
    *(uint8_t*)0x7fff001fece4 = t380;
    *(uint8_t*)0x7fff001fece3 = t381;
    *(uint8_t*)0x7fff001fece2 = t382;
    *(uint8_t*)0x7fff001fece1 = t383;
    *(uint64_t*)0x7fff001fece0 = v3832;

    // 0x18099213c: cmp rdx, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x18099213f: adc r8d, r9d
    *(bytes<0>*)<sym> = t385;

    // 0x18099217b: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x1809921ba: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t386;
    *(uint8_t*)0x7fff001fecee = t387;
    *(uint8_t*)0x7fff001feced = t388;
    *(uint8_t*)0x7fff001fecec = t389;
    *(uint8_t*)0x7fff001feceb = t390;
    *(uint8_t*)0x7fff001fecea = t391;
    *(uint8_t*)0x7fff001fece9 = t392;
    *(uint64_t*)0x7fff001fece8 = v4045;

    // 0x1809921c7: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v4063;

    // 0x1809921fd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t393;
    *(uint8_t*)0x7fff001fedd6 = t394;
    *(uint8_t*)0x7fff001fedd5 = t395;
    *(uint8_t*)0x7fff001fedd4 = t396;
    *(uint8_t*)0x7fff001fedd3 = t397;
    *(uint8_t*)0x7fff001fedd2 = t398;
    *(uint8_t*)0x7fff001fedd1 = t399;
    *(uint64_t*)0x7fff001fedd0 = v4034;

    // 0x180992210: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t400;
    *(uint8_t*)0x7fff001fecf6 = t401;
    *(uint8_t*)0x7fff001fecf5 = t402;
    *(uint8_t*)0x7fff001fecf4 = t403;
    *(uint8_t*)0x7fff001fecf3 = t404;
    *(uint8_t*)0x7fff001fecf2 = t405;
    *(uint8_t*)0x7fff001fecf1 = t406;
    *(uint64_t*)0x7fff001fecf0 = v4156;

    // 0x18099221a: mov r13d, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x18099221d: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed84 = t408;
    *(uint32_t*)0x7fff001fed84 = t407;

    // 0x18099224f: mov r14d, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x18099226a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t410;
    *(uint8_t*)0x7fff001fecfe = t411;
    *(uint8_t*)0x7fff001fecfd = t412;
    *(uint8_t*)0x7fff001fecfc = t413;
    *(uint8_t*)0x7fff001fecfb = t414;
    *(uint8_t*)0x7fff001fecfa = t415;
    *(uint8_t*)0x7fff001fecf9 = t416;
    *(uint64_t*)0x7fff001fecf8 = v4270;

    // 0x180992274: mov eax, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x180992276: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = t417;

    // 0x1809922da: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4404;

    // 0x1809922ed: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb91760714714b2d4;

    // 0x180992335: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa50f0ac2dd8ade15;

    // 0x18099233f: mov dword ptr [rbp - 0xa4], r9d
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x180992390: cmp r12, r9
    *(bytes<0>*)<sym> = 0x17e97ee9c16819f5;

    // 0x180992396: mov dword ptr [rbp - 0x9c], eax
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1809923ac: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4666;

    // 0x1809923b7: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4684;

    // 0x1809923c1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4699;

    // 0x180992406: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t418;
    *(uint8_t*)0x7fff001fed06 = t419;
    *(uint8_t*)0x7fff001fed05 = t420;
    *(uint8_t*)0x7fff001fed04 = t421;
    *(uint8_t*)0x7fff001fed03 = t422;
    *(uint8_t*)0x7fff001fed02 = t423;
    *(uint8_t*)0x7fff001fed01 = t424;
    *(uint64_t*)0x7fff001fed00 = v4762;

    // 0x180992410: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4777;

    // 0x180992418: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t425;
    *(uint8_t*)0x7fff001fed36 = t426;
    *(uint8_t*)0x7fff001fed35 = t427;
    *(uint8_t*)0x7fff001fed34 = t428;
    *(uint8_t*)0x7fff001fed33 = t429;
    *(uint8_t*)0x7fff001fed32 = t430;
    *(uint8_t*)0x7fff001fed31 = t431;
    *(uint64_t*)0x7fff001fed30 = v4790;

    // 0x180992423: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v4803;

    // 0x18099242e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t432;
    *(uint8_t*)0x7fff001fed3e = t433;
    *(uint8_t*)0x7fff001fed3d = t434;
    *(uint8_t*)0x7fff001fed3c = t435;
    *(uint8_t*)0x7fff001fed3b = t436;
    *(uint8_t*)0x7fff001fed3a = t437;
    *(uint8_t*)0x7fff001fed39 = t438;
    *(uint64_t*)0x7fff001fed38 = v4816;

    // 0x18099243c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t439;
    *(uint8_t*)0x7fff001fed2e = t440;
    *(uint8_t*)0x7fff001fed2d = t441;
    *(uint8_t*)0x7fff001fed2c = t442;
    *(uint8_t*)0x7fff001fed2b = t443;
    *(uint8_t*)0x7fff001fed2a = t444;
    *(uint8_t*)0x7fff001fed29 = t445;
    *(uint64_t*)0x7fff001fed28 = v4829;

    // 0x18099244a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t446;
    *(uint8_t*)0x7fff001fed1e = t447;
    *(uint8_t*)0x7fff001fed1d = t448;
    *(uint8_t*)0x7fff001fed1c = t449;
    *(uint8_t*)0x7fff001fed1b = t450;
    *(uint8_t*)0x7fff001fed1a = t451;
    *(uint8_t*)0x7fff001fed19 = t452;
    *(uint64_t*)0x7fff001fed18 = v4842;

    // 0x18099245f: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4857;

    // 0x18099246d: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4870;

    // 0x18099247f: movups xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fecb0 = 0x70179ea0fb6281b0;

    // 0x1809924d1: mov dword ptr [rdi + rax], ecx
    *(uint32_t*)0x7fff001fecb0 = 0xfb6f81b0;

    // 0x180992545: mov byte ptr [rsi + rcx], al
    *(uint8_t*)0x7fff001ff036 = 0x0;

    // 0x180992555: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x180992563: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t453;
    *(uint8_t*)0x7fff001fed46 = t454;
    *(uint8_t*)0x7fff001fed45 = t455;
    *(uint8_t*)0x7fff001fed44 = t456;
    *(uint8_t*)0x7fff001fed43 = t457;
    *(uint8_t*)0x7fff001fed42 = t458;
    *(uint8_t*)0x7fff001fed41 = t459;
    *(uint64_t*)0x7fff001fed40 = v4855;

    // 0x18099264f: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5217;

    // 0x1809926c6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4bee558f73216c9a;

    // 0x1809926d6: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5567;

    // 0x180992710: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v5640;

    // 0x18099271f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5668;

    // 0x18099274a: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5589;

    // 0x180992781: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5790;

    // 0x180992842: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6028;

    // 0x18099288f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6136;

    // 0x1809928ab: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v5826;

    // 0x180992a7a: mov qword ptr [r10], rcx
    *(uint64_t*)0x7fff001fee40 = v6730;

    // 0x180992a7d: mov qword ptr [r10 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t460;
    *(uint8_t*)0x7fff001fee7e = t461;
    *(uint8_t*)0x7fff001fee7d = t462;
    *(uint8_t*)0x7fff001fee7c = t463;
    *(uint8_t*)0x7fff001fee7b = t464;
    *(uint8_t*)0x7fff001fee7a = t465;
    *(uint8_t*)0x7fff001fee79 = t466;
    *(uint64_t*)0x7fff001fee78 = v6218;

    // 0x180992a81: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t467;
    *(uint8_t*)0x7fff001feebe = t468;
    *(uint8_t*)0x7fff001feebd = t469;
    *(uint8_t*)0x7fff001feebc = t470;
    *(uint8_t*)0x7fff001feebb = t471;
    *(uint8_t*)0x7fff001feeba = t472;
    *(uint8_t*)0x7fff001feeb9 = t473;
    *(uint64_t*)0x7fff001feeb8 = v6534;

    // 0x180992a85: mov qword ptr [r10 + 0x80], r9
    *(uint64_t*)0x7fff001feec0 = v6692;

    // 0x180992a92: movzx r10d, dl
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x180992b01: cmp rax, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x180992b04: adc edx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x180992b36: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v6982;

    // 0x180992b48: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v7005;

    // 0x180992b57: mov qword ptr [rdx + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t478;
    *(uint8_t*)0x7fff001feee6 = t479;
    *(uint8_t*)0x7fff001feee5 = t480;
    *(uint8_t*)0x7fff001feee4 = t481;
    *(uint8_t*)0x7fff001feee3 = t482;
    *(uint8_t*)0x7fff001feee2 = t483;
    *(uint8_t*)0x7fff001feee1 = t484;
    *(uint64_t*)0x7fff001feee0 = v7024;

    // 0x180992b82: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7083;

    // 0x180992c49: mov qword ptr [rdi + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t485;
    *(uint8_t*)0x7fff001fef36 = t486;
    *(uint8_t*)0x7fff001fef35 = t487;
    *(uint8_t*)0x7fff001fef34 = t488;
    *(uint8_t*)0x7fff001fef33 = t489;
    *(uint8_t*)0x7fff001fef32 = t490;
    *(uint8_t*)0x7fff001fef31 = t491;
    *(uint64_t*)0x7fff001fef30 = v6809;

    // 0x180992c9f: mov qword ptr [rdi + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v6970;

    // 0x180992ce2: mov esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t417;

    // 0x180992cf1: and eax, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t492;

    // 0x180992d0c: mov qword ptr [r14 + 0x188], r13
    *(uint64_t*)0x7fff001fefc8 = v7570;

    // 0x180992d13: mov qword ptr [r14 + 0x180], rbx
    *(uint64_t*)0x7fff001fefc0 = v7562;

    // 0x180992d85: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7701;

    // 0x180992dfb: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7826;

    // 0x1803ccabd: call 0x18021bd3e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x1803ccac2;

    // 0x18021bd3e: push r15
    *(uint8_t*)0x7fff001feff7 = t493;
    *(uint8_t*)0x7fff001feff6 = t494;
    *(uint8_t*)0x7fff001feff5 = t495;
    *(uint8_t*)0x7fff001feff4 = t496;
    *(uint8_t*)0x7fff001feff3 = t497;
    *(uint8_t*)0x7fff001feff2 = t498;
    *(uint8_t*)0x7fff001feff1 = t499;
    *(uint64_t*)0x7fff001feff0 = v8089;

    // 0x18021bd40: push r14
    *(uint8_t*)0x7fff001fefef = t500;
    *(uint8_t*)0x7fff001fefee = t501;
    *(uint8_t*)0x7fff001fefed = t502;
    *(uint8_t*)0x7fff001fefec = t503;
    *(uint8_t*)0x7fff001fefeb = t504;
    *(uint8_t*)0x7fff001fefea = t505;
    *(uint8_t*)0x7fff001fefe9 = t506;
    *(uint64_t*)0x7fff001fefe8 = v8093;

    // 0x18021bd42: push r12
    *(uint64_t*)0x7fff001fefe0 = v8103;

    // 0x18021bd44: push rsi
    *(uint8_t*)0x7fff001fefdf = t507;
    *(uint8_t*)0x7fff001fefde = t508;
    *(uint8_t*)0x7fff001fefdd = t509;
    *(uint8_t*)0x7fff001fefdc = t510;
    *(uint8_t*)0x7fff001fefdb = t511;
    *(uint8_t*)0x7fff001fefda = t512;
    *(uint8_t*)0x7fff001fefd9 = t513;
    *(uint64_t*)0x7fff001fefd8 = v8109;

    // 0x18021bd45: push rdi
    *(uint8_t*)0x7fff001fefd7 = t514;
    *(uint8_t*)0x7fff001fefd6 = t515;
    *(uint8_t*)0x7fff001fefd5 = t516;
    *(uint8_t*)0x7fff001fefd4 = t517;
    *(uint8_t*)0x7fff001fefd3 = t518;
    *(uint8_t*)0x7fff001fefd2 = t519;
    *(uint8_t*)0x7fff001fefd1 = t520;
    *(uint64_t*)0x7fff001fefd0 = v8067;

    // 0x18021bd46: push rbx
    *(uint8_t*)0x7fff001fefcf = t521;
    *(uint8_t*)0x7fff001fefce = t522;
    *(uint8_t*)0x7fff001fefcd = t523;
    *(uint8_t*)0x7fff001fefcc = t524;
    *(uint8_t*)0x7fff001fefcb = t525;
    *(uint8_t*)0x7fff001fefca = t526;
    *(uint8_t*)0x7fff001fefc9 = t527;
    *(uint64_t*)0x7fff001fefc8 = v8101;

    // 0x18021bd4e: mov ebx, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x18021bd79: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18021bd90: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18021bdb1: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18021bdc8: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18021bddf: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18021bdf6: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18021be09: test bl, bl
    *(bytes<0>*)<sym> = t529;

    // 0x18021beac: mov byte ptr [rsi], 0
    *(uint8_t*)0x0 = 0x0;

    // 0x1803ccaca: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1803ccacf;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t530;
    *(uint8_t*)0x7fff001fee4e = t531;
    *(uint8_t*)0x7fff001fee4d = t532;
    *(uint8_t*)0x7fff001fee4c = t533;
    *(uint8_t*)0x7fff001fee4b = t534;
    *(uint8_t*)0x7fff001fee4a = t535;
    *(uint8_t*)0x7fff001fee49 = t536;
    *(uint64_t*)0x7fff001fee48 = v8348;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8121;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8414;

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
    *(uint8_t*)0x7fff001fee7f = t537;
    *(uint8_t*)0x7fff001fee7e = t538;
    *(uint8_t*)0x7fff001fee7d = t539;
    *(uint8_t*)0x7fff001fee7c = t540;
    *(uint8_t*)0x7fff001fee7b = t541;
    *(uint8_t*)0x7fff001fee7a = t542;
    *(uint8_t*)0x7fff001fee79 = t543;
    *(uint64_t*)0x7fff001fee78 = v8073;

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
    *(uint64_t*)0x7fff001fee28 = v8428;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t544;
    *(uint8_t*)0x7fff001fee26 = t545;
    *(uint8_t*)0x7fff001fee25 = t546;
    *(uint8_t*)0x7fff001fee24 = t547;
    *(uint8_t*)0x7fff001fee23 = t548;
    *(uint8_t*)0x7fff001fee22 = t549;
    *(uint8_t*)0x7fff001fee21 = t550;
    *(uint64_t*)0x7fff001fee20 = v8345;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8539;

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
    *(uint64_t*)0x7fff001feeb8 = v8315;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8083;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8085;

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
    *(uint8_t*)0x7fff001feee7 = t551;
    *(uint8_t*)0x7fff001feee6 = t552;
    *(uint8_t*)0x7fff001feee5 = t553;
    *(uint8_t*)0x7fff001feee4 = t554;
    *(uint8_t*)0x7fff001feee3 = t555;
    *(uint8_t*)0x7fff001feee2 = t556;
    *(uint8_t*)0x7fff001feee1 = t557;
    *(uint64_t*)0x7fff001feee0 = v8360;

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
    *(uint8_t*)0x7fff001feeff = t558;
    *(uint8_t*)0x7fff001feefe = t559;
    *(uint8_t*)0x7fff001feefd = t560;
    *(uint8_t*)0x7fff001feefc = t561;
    *(uint8_t*)0x7fff001feefb = t562;
    *(uint8_t*)0x7fff001feefa = t563;
    *(uint8_t*)0x7fff001feef9 = t564;
    *(uint64_t*)0x7fff001feef8 = v8357;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8555;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8703;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t565;
    *(uint8_t*)0x7fff001fef0e = t566;
    *(uint8_t*)0x7fff001fef0d = t567;
    *(uint8_t*)0x7fff001fef0c = t568;
    *(uint8_t*)0x7fff001fef0b = t569;
    *(uint8_t*)0x7fff001fef0a = t570;
    *(uint8_t*)0x7fff001fef09 = t571;
    *(uint64_t*)0x7fff001fef08 = v8095;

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
    *(uint8_t*)0x7fff001fef37 = t572;
    *(uint8_t*)0x7fff001fef36 = t573;
    *(uint8_t*)0x7fff001fef35 = t574;
    *(uint8_t*)0x7fff001fef34 = t575;
    *(uint8_t*)0x7fff001fef33 = t576;
    *(uint8_t*)0x7fff001fef32 = t577;
    *(uint8_t*)0x7fff001fef31 = t578;
    *(uint64_t*)0x7fff001fef30 = v8552;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8354;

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
    *(uint8_t*)0x7fff001fef67 = t579;
    *(uint8_t*)0x7fff001fef66 = t580;
    *(uint8_t*)0x7fff001fef65 = t581;
    *(uint8_t*)0x7fff001fef64 = t582;
    *(uint8_t*)0x7fff001fef63 = t583;
    *(uint8_t*)0x7fff001fef62 = t584;
    *(uint8_t*)0x7fff001fef61 = t585;
    *(uint64_t*)0x7fff001fef60 = v8351;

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
    *(uint8_t*)0x7fff001fef7f = t586;
    *(uint8_t*)0x7fff001fef7e = t587;
    *(uint8_t*)0x7fff001fef7d = t588;
    *(uint8_t*)0x7fff001fef7c = t589;
    *(uint8_t*)0x7fff001fef7b = t590;
    *(uint8_t*)0x7fff001fef7a = t591;
    *(uint8_t*)0x7fff001fef79 = t592;
    *(uint64_t*)0x7fff001fef78 = v8113;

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
    *(uint64_t*)0x7fff001fefb0 = v8716;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t593;
    *(uint8_t*)0x7fff001fefbe = t594;
    *(uint8_t*)0x7fff001fefbd = t595;
    *(uint8_t*)0x7fff001fefbc = t596;
    *(uint8_t*)0x7fff001fefbb = t597;
    *(uint8_t*)0x7fff001fefba = t598;
    *(uint8_t*)0x7fff001fefb9 = t599;
    *(uint64_t*)0x7fff001fefb8 = v8123;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8127;

    // 0x1803ccad9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8982;

    // 0x18134d934: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9015;

    // 0x18134d942: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9034;

    // 0x18134d954: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9047;

    // 0x18134d966: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9060;

    // 0x18134d97b: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v9075;

    // 0x180e74c1c: push rbp
    *(uint8_t*)0x7fff001fee37 = t593;
    *(uint8_t*)0x7fff001fee36 = t594;
    *(uint8_t*)0x7fff001fee35 = t595;
    *(uint8_t*)0x7fff001fee34 = t596;
    *(uint8_t*)0x7fff001fee33 = t597;
    *(uint8_t*)0x7fff001fee32 = t598;
    *(uint8_t*)0x7fff001fee31 = t599;
    *(uint64_t*)0x7fff001fee30 = v8123;

    // 0x180e74c4b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x97db90109ae3d267;

    // 0x180e74c5e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x97db90109ae3d268;

    // 0x180e74c6f: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v9184;

    // 0x180e74c80: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9199;

    // 0x180e74c9b: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v9182;

    // 0x180e74d04: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v9367;

    // 0x180e74d1c: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9b = 0x60;
    *(uint8_t*)0x7fff001fed9a = 0x71;
    *(uint8_t*)0x7fff001fed99 = 0x19;
    *(uint64_t*)0x7fff001fed98 = v9138;

    // 0x180e74d33: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9412;

    // 0x180e74d4a: cmp r8, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x180e74d50: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = t601;
    *(uint8_t*)0x7fff001fee2c = t601;

    // 0x180e74d60: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t602;
    *(uint8_t*)0x7fff001fedb6 = t603;
    *(uint8_t*)0x7fff001fedb5 = t604;
    *(uint8_t*)0x7fff001fedb4 = t605;
    *(uint8_t*)0x7fff001fedb3 = t606;
    *(uint8_t*)0x7fff001fedb2 = t607;
    *(uint8_t*)0x7fff001fedb1 = t608;
    *(uint64_t*)0x7fff001fedb0 = v9136;

    // 0x180e74d86: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t609;
    *(uint8_t*)0x7fff001fedc6 = t610;
    *(uint8_t*)0x7fff001fedc5 = t611;
    *(uint8_t*)0x7fff001fedc4 = t612;
    *(uint8_t*)0x7fff001fedc3 = t613;
    *(uint8_t*)0x7fff001fedc2 = t614;
    *(uint8_t*)0x7fff001fedc1 = t615;
    *(uint64_t*)0x7fff001fedc0 = v9448;

    // 0x180e74d94: cmp r10, rcx
    *(bytes<0>*)<sym> = t616;

    // 0x180e74d9a: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t617;
    *(uint8_t*)0x7fff001fee2b = t617;

    // 0x180e74dd3: cmp r10, rcx
    *(bytes<0>*)<sym> = t618;

    // 0x180e74ddf: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t619;
    *(uint8_t*)0x7fff001fee2d = t619;

    // 0x180e74def: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9659;

    // 0x180e74df3: movzx edi, bl
    *(bytes<0>*)<sym> = t620;
    *(bytes<0>*)<sym> = t621;

    // 0x180e74df6: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = t622;
    *(uint8_t*)0x7fff001fed52 = t623;
    *(uint8_t*)0x7fff001fed51 = t624;
    *(uint32_t*)0x7fff001fed50 = v9673;

    // 0x180e74e00: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v9685;

    // 0x180e74e10: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9712;

    // 0x180e74e2f: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v8978;

    // 0x180e74e3b: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v9757;

    // 0x180e74e55: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9776;

    // 0x180e74e62: mov qword ptr [rbp - 0x190], rdi
    *(uint64_t*)0x7fff001feca0 = v9795;

    // 0x180e74e6d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v9810;

    // 0x180e74e79: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t625;
    *(uint8_t*)0x7fff001fecf6 = t626;
    *(uint8_t*)0x7fff001fecf5 = t627;
    *(uint8_t*)0x7fff001fecf4 = t628;
    *(uint8_t*)0x7fff001fecf3 = t629;
    *(uint8_t*)0x7fff001fecf2 = t630;
    *(uint8_t*)0x7fff001fecf1 = t631;
    *(uint64_t*)0x7fff001fecf0 = v9823;

    // 0x180e74e88: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece3 = 0x99;
    *(uint8_t*)0x7fff001fece2 = 0xb4;
    *(uint8_t*)0x7fff001fece1 = 0x60;
    *(uint64_t*)0x7fff001fece0 = v9836;

    // 0x180e74e97: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t632;
    *(uint8_t*)0x7fff001fecd6 = t633;
    *(uint8_t*)0x7fff001fecd5 = t634;
    *(uint8_t*)0x7fff001fecd4 = t635;
    *(uint8_t*)0x7fff001fecd3 = t636;
    *(uint8_t*)0x7fff001fecd2 = t637;
    *(uint8_t*)0x7fff001fecd1 = t638;
    *(uint64_t*)0x7fff001fecd0 = v9849;

    // 0x180e74ea6: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t639;
    *(uint8_t*)0x7fff001fecce = t640;
    *(uint8_t*)0x7fff001feccd = t641;
    *(uint8_t*)0x7fff001feccc = t642;
    *(uint8_t*)0x7fff001feccb = t643;
    *(uint8_t*)0x7fff001fecca = t644;
    *(uint8_t*)0x7fff001fecc9 = t645;
    *(uint64_t*)0x7fff001fecc8 = v9862;

    // 0x180e74eb5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t646;
    *(uint8_t*)0x7fff001fedde = t647;
    *(uint8_t*)0x7fff001feddd = t648;
    *(uint8_t*)0x7fff001feddc = t649;
    *(uint8_t*)0x7fff001feddb = t650;
    *(uint8_t*)0x7fff001fedda = t651;
    *(uint8_t*)0x7fff001fedd9 = t652;
    *(uint64_t*)0x7fff001fedd8 = v9875;

    // 0x180e74ec1: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v9888;

    // 0x180e74ed0: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v9901;

    // 0x180e74edf: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v9914;

    // 0x180e74eee: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v9927;

    // 0x180e74efd: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v9940;

    // 0x180e74f13: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9955;

    // 0x180e74fdf: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e74ff2: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v10096;

    // 0x180e75018: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v10162;

    // 0x180e75026: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e75069: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e7506f: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x180e7509a: mov dword ptr [rbp - 0xdc], esi
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x180e750a9: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v10394;

    // 0x180e75138: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e7513f: mov dword ptr [rbp - 0x24], esi
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x180e75149: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v10590;

    // 0x180e75160: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v10499;

    // 0x180e75186: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v10555;

    // 0x180e75199: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e751a3: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v10704;

    // 0x180e751ea: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e751f6: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v10800;

    // 0x180e75201: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v10813;

    // 0x180e7520f: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v10830;

    // 0x180e75291: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v10989;

    // 0x180e752a7: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v11016;

    // 0x180e752b2: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v11035;

    // 0x180e752e3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11083;

    // 0x180e7531c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11163;

    // 0x180e75341: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v11201;

    // 0x180e7541d: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v11484;

    // 0x180e75446: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v11535;

    // 0x180e75490: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v11622;

    // 0x180e754a4: mov dword ptr [rbp - 0xd4], r10d
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180e754e5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf0cc73c6f4ccc4d6;

    // 0x180e754fe: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v11746;

    // 0x180e75508: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180e75543: movups xmmword ptr [rdi + rbx], xmm0
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x180e75555: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v11861;

    // 0x180e75562: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11881;

    // 0x180e755ae: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v11974;

    // 0x180e755bb: mov dword ptr [rbp - 0xcc], ecx
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x180e755c4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12010;

    // 0x180e7565d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12182;

    // 0x180e7567f: cmp r8, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x180e75686: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t654;
    *(uint8_t*)0x7fff001fee2f = t654;

    // 0x180e756c4: mov qword ptr [rcx + r11], rbx
    *(uint64_t*)0x7fff001fec70 = v12281;

    // 0x180e756dc: cmp r10, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x180e756e2: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t656;
    *(uint8_t*)0x7fff001fee2e = t656;

    // 0x180e75718: mov qword ptr [rcx + r14], r11
    *(uint64_t*)0x7fff001fec70 = v12370;

    // 0x180e75730: cmp r10, rcx
    *(bytes<0>*)<sym> = t657;

    // 0x180e7575b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t658;
    *(uint8_t*)0x7fff001fede6 = t659;
    *(uint8_t*)0x7fff001fede5 = t660;
    *(uint8_t*)0x7fff001fede4 = t661;
    *(uint8_t*)0x7fff001fede3 = t662;
    *(uint8_t*)0x7fff001fede2 = t663;
    *(uint8_t*)0x7fff001fede1 = t664;
    *(uint64_t*)0x7fff001fede0 = v12433;

    // 0x180e7578b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t665;
    *(uint8_t*)0x7fff001fedce = t666;
    *(uint8_t*)0x7fff001fedcd = t667;
    *(uint8_t*)0x7fff001fedcc = t668;
    *(uint8_t*)0x7fff001fedcb = t669;
    *(uint8_t*)0x7fff001fedca = t670;
    *(uint8_t*)0x7fff001fedc9 = t671;
    *(uint64_t*)0x7fff001fedc8 = v12497;

    // 0x180e757d6: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t672;
    *(uint8_t*)0x7fff001fedc6 = t673;
    *(uint8_t*)0x7fff001fedc5 = t674;
    *(uint8_t*)0x7fff001fedc4 = t675;
    *(uint8_t*)0x7fff001fedc3 = t676;
    *(uint8_t*)0x7fff001fedc2 = t677;
    *(uint8_t*)0x7fff001fedc1 = t678;
    *(uint64_t*)0x7fff001fedc0 = v12594;

    // 0x180e757e0: movzx ebx, bl
    *(bytes<0>*)<sym> = t679;
    *(bytes<0>*)<sym> = t680;

    // 0x180e7584a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v12743;

    // 0x180e758cd: mov qword ptr [rdi], r15
    *(uint64_t*)0x7fff001fee40 = v12751;

    // 0x180e758d0: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t681;
    *(uint8_t*)0x7fff001fee7e = t682;
    *(uint8_t*)0x7fff001fee7d = t683;
    *(uint8_t*)0x7fff001fee7c = t684;
    *(uint8_t*)0x7fff001fee7b = t685;
    *(uint8_t*)0x7fff001fee7a = t686;
    *(uint8_t*)0x7fff001fee79 = t687;
    *(uint64_t*)0x7fff001fee78 = v12884;

    // 0x180e7592a: mov qword ptr [rdi + 0x78], rsi
    *(uint64_t*)0x7fff001feeb8 = v13003;

    // 0x180e7597d: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v13063;

    // 0x180e75a2e: mov qword ptr [r14 + 0x80], r12
    *(uint64_t*)0x7fff001feec0 = v13319;

    // 0x180e75a78: mov qword ptr [r14 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t688;
    *(uint8_t*)0x7fff001feee6 = t689;
    *(uint8_t*)0x7fff001feee5 = t690;
    *(uint8_t*)0x7fff001feee4 = t691;
    *(uint8_t*)0x7fff001feee3 = t692;
    *(uint8_t*)0x7fff001feee2 = t693;
    *(uint8_t*)0x7fff001feee1 = t694;
    *(uint64_t*)0x7fff001feee0 = v13392;

    // 0x180e75ae3: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v12630;

    // 0x180e75b07: mov qword ptr [r9 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t695;
    *(uint8_t*)0x7fff001feefe = t696;
    *(uint8_t*)0x7fff001feefd = t697;
    *(uint8_t*)0x7fff001feefc = t698;
    *(uint8_t*)0x7fff001feefb = t699;
    *(uint8_t*)0x7fff001feefa = t700;
    *(uint8_t*)0x7fff001feef9 = t701;
    *(uint64_t*)0x7fff001feef8 = v13563;

    // 0x180e75b12: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t702;
    *(uint8_t*)0x7fff001fef0e = t703;
    *(uint8_t*)0x7fff001fef0d = t704;
    *(uint8_t*)0x7fff001fef0c = t705;
    *(uint8_t*)0x7fff001fef0b = t706;
    *(uint8_t*)0x7fff001fef0a = t707;
    *(uint8_t*)0x7fff001fef09 = t708;
    *(uint64_t*)0x7fff001fef08 = v13582;

    // 0x180e75c18: mov qword ptr [r9 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v13886;

    // 0x180e75c65: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v13949;

    // 0x180e75c75: movzx r8d, dl
    *(bytes<0>*)<sym> = t709;
    *(bytes<0>*)<sym> = t710;

    // 0x180e75c8b: movzx edi, al
    *(bytes<0>*)<sym> = t711;
    *(bytes<0>*)<sym> = t712;

    // 0x180e75cc6: mov qword ptr [r9 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v14103;

    // 0x180e75ccd: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14095;

    // 0x180e75cdb: mov qword ptr [r9 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v14133;

    // 0x180e75db2: movzx r15d, al
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x180e7602f: mov qword ptr [r12 + 0x1a8], r14
    *(uint8_t*)0x7fff001fefef = 0x84;
    *(uint8_t*)0x7fff001fefee = 0x37;
    *(uint8_t*)0x7fff001fefed = 0x53;
    *(uint8_t*)0x7fff001fefec = 0x5c;
    *(uint8_t*)0x7fff001fefeb = 0x79;
    *(uint8_t*)0x7fff001fefea = 0x60;
    *(uint8_t*)0x7fff001fefe9 = 0x7e;
    *(uint64_t*)0x7fff001fefe8 = v15198;

    // 0x180e7608a: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x23;
    *(uint8_t*)0x7fff001feff6 = 0xa0;
    *(uint8_t*)0x7fff001feff5 = 0xfc;
    *(uint8_t*)0x7fff001feff4 = 0xad;
    *(uint8_t*)0x7fff001feff3 = 0x86;
    *(uint8_t*)0x7fff001feff2 = 0x2;
    *(uint8_t*)0x7fff001feff1 = 0xc4;
    *(uint64_t*)0x7fff001feff0 = v15309;

    // 0x180c8b569: push rbp
    *(uint8_t*)0x7fff001fee37 = t715;
    *(uint8_t*)0x7fff001fee36 = t716;
    *(uint8_t*)0x7fff001fee35 = t717;
    *(uint8_t*)0x7fff001fee34 = t718;
    *(uint8_t*)0x7fff001fee33 = t719;
    *(uint8_t*)0x7fff001fee32 = t720;
    *(uint8_t*)0x7fff001fee31 = t721;
    *(uint64_t*)0x7fff001fee30 = v15480;

    // 0x180c8b57c: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v15507;

    // 0x180c8b58b: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v14760;

    // 0x180c8b5c4: cmp edx, edi
    *(bytes<0>*)<sym> = 0x88;

    // 0x180c8b5c9: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x11a21000;

    // 0x180c8b5e9: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8b5ef: mov dword ptr [rbp - 0x30], r11d
    *(uint32_t*)0x7fff001fee00 = 0x12dd1df0;

    // 0x180c8b61e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15520;

    // 0x180c8b622: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x3f316bf726339e34;

    // 0x180c8b643: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x25;
    *(uint8_t*)0x7fff001fedae = 0x83;
    *(uint8_t*)0x7fff001fedad = 0xdb;
    *(uint8_t*)0x7fff001fedac = 0xb4;
    *(uint8_t*)0x7fff001fedab = 0x2;
    *(uint8_t*)0x7fff001fedaa = 0x86;
    *(uint8_t*)0x7fff001feda9 = 0xc8;
    *(uint64_t*)0x7fff001feda8 = v15741;

    // 0x180c8b66e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t722;
    *(uint8_t*)0x7fff001fed16 = t723;
    *(uint8_t*)0x7fff001fed15 = t724;
    *(uint8_t*)0x7fff001fed14 = t725;
    *(uint8_t*)0x7fff001fed13 = t726;
    *(uint8_t*)0x7fff001fed12 = t727;
    *(uint8_t*)0x7fff001fed11 = t728;
    *(uint64_t*)0x7fff001fed10 = v15778;

    // 0x180c8b686: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x298;

    // 0x180c8b6a5: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8b6d7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x61;
    *(uint8_t*)0x7fff001fedb6 = 0xa4;
    *(uint8_t*)0x7fff001fedb5 = 0xdc;
    *(uint8_t*)0x7fff001fedb4 = 0x40;
    *(uint64_t*)0x7fff001fedb0 = v15906;

    // 0x180c8b6db: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v15774;

    // 0x180c8b6f4: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x11a21000;

    // 0x180c8b6ff: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v15814;

    // 0x180c8b70d: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x12dd1df0;

    // 0x180c8b71c: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v15665;

    // 0x180c8b745: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15793;

    // 0x180c8b74c: cmp r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x2a8;

    // 0x180c8b764: cmp r12d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8b779: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v16148;

    // 0x180c8b784: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t729;
    *(uint8_t*)0x7fff001fed86 = t730;
    *(uint8_t*)0x7fff001fed85 = t731;
    *(uint8_t*)0x7fff001fed84 = t732;
    *(uint8_t*)0x7fff001fed83 = t733;
    *(uint8_t*)0x7fff001fed82 = t734;
    *(uint8_t*)0x7fff001fed81 = t735;
    *(uint64_t*)0x7fff001fed80 = v16161;

    // 0x180c8b78f: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t736;
    *(uint8_t*)0x7fff001fed36 = t737;
    *(uint8_t*)0x7fff001fed35 = t738;
    *(uint8_t*)0x7fff001fed34 = t739;
    *(uint8_t*)0x7fff001fed33 = t740;
    *(uint8_t*)0x7fff001fed32 = t741;
    *(uint8_t*)0x7fff001fed31 = t742;
    *(uint64_t*)0x7fff001fed30 = v16174;

    // 0x180c8b79a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x7f;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v16187;

    // 0x180c8b7a2: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v16200;

    // 0x180c8b7b0: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v16213;

    // 0x180c8b7be: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = t743;
    *(uint8_t*)0x7fff001fec56 = t744;
    *(uint8_t*)0x7fff001fec55 = t745;
    *(uint8_t*)0x7fff001fec54 = t746;
    *(uint8_t*)0x7fff001fec53 = t747;
    *(uint8_t*)0x7fff001fec52 = t748;
    *(uint8_t*)0x7fff001fec51 = t749;
    *(uint64_t*)0x7fff001fec50 = v16226;

    // 0x180c8b7cc: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t750;
    *(uint8_t*)0x7fff001fecfe = t751;
    *(uint8_t*)0x7fff001fecfd = t752;
    *(uint8_t*)0x7fff001fecfc = t753;
    *(uint8_t*)0x7fff001fecfb = t754;
    *(uint8_t*)0x7fff001fecfa = t755;
    *(uint8_t*)0x7fff001fecf9 = t756;
    *(uint64_t*)0x7fff001fecf8 = v16239;

    // 0x180c8b7da: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t757;
    *(uint8_t*)0x7fff001fecd6 = t758;
    *(uint8_t*)0x7fff001fecd5 = t759;
    *(uint8_t*)0x7fff001fecd4 = t760;
    *(uint8_t*)0x7fff001fecd3 = t761;
    *(uint8_t*)0x7fff001fecd2 = t762;
    *(uint8_t*)0x7fff001fecd1 = t763;
    *(uint64_t*)0x7fff001fecd0 = v16252;

    // 0x180c8b7e8: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v16265;

    // 0x180c8b7f6: mov qword ptr [rbp - 0x1f8], r12
    *(uint8_t*)0x7fff001fec3f = t764;
    *(uint8_t*)0x7fff001fec3e = t765;
    *(uint8_t*)0x7fff001fec3d = t766;
    *(uint8_t*)0x7fff001fec3c = t767;
    *(uint8_t*)0x7fff001fec3b = t768;
    *(uint8_t*)0x7fff001fec3a = t769;
    *(uint8_t*)0x7fff001fec39 = t770;
    *(uint64_t*)0x7fff001fec38 = v16278;

    // 0x180c8b804: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v16291;

    // 0x180c8b812: mov qword ptr [r8 + rdx], rax
    *(uint8_t*)0x7fff001fecf7 = 0x25;
    *(uint8_t*)0x7fff001fecf6 = 0x83;
    *(uint8_t*)0x7fff001fecf5 = 0xdb;
    *(uint8_t*)0x7fff001fecf4 = 0xb4;
    *(uint8_t*)0x7fff001fecf3 = 0x2;
    *(uint8_t*)0x7fff001fecf2 = 0x86;
    *(uint8_t*)0x7fff001fecf1 = 0xc8;
    *(uint64_t*)0x7fff001fecf0 = v16304;

    // 0x180c8b84a: cmp edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x2b0;

    // 0x180c8b861: cmp r8d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8b86d: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x25;
    *(uint8_t*)0x7fff001fec5e = 0x83;
    *(uint8_t*)0x7fff001fec5d = 0xdb;
    *(uint8_t*)0x7fff001fec5c = 0xb4;
    *(uint8_t*)0x7fff001fec5b = 0x2;
    *(uint8_t*)0x7fff001fec5a = 0x86;
    *(uint8_t*)0x7fff001fec59 = 0xc8;
    *(uint64_t*)0x7fff001fec58 = v16420;

    // 0x180c8b878: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x25;
    *(uint8_t*)0x7fff001fec46 = 0x83;
    *(uint8_t*)0x7fff001fec45 = 0xdb;
    *(uint8_t*)0x7fff001fec44 = 0xb4;
    *(uint8_t*)0x7fff001fec43 = 0x2;
    *(uint8_t*)0x7fff001fec42 = 0x86;
    *(uint8_t*)0x7fff001fec41 = 0xc8;
    *(uint64_t*)0x7fff001fec40 = v16433;

    // 0x180c8b88c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x25;
    *(uint8_t*)0x7fff001fed3e = 0x83;
    *(uint8_t*)0x7fff001fed3d = 0xdb;
    *(uint8_t*)0x7fff001fed3c = 0xb4;
    *(uint8_t*)0x7fff001fed3b = 0x2;
    *(uint8_t*)0x7fff001fed3a = 0x86;
    *(uint8_t*)0x7fff001fed39 = 0xc8;
    *(uint64_t*)0x7fff001fed38 = v16458;

    // 0x180c8b8ae: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x25;
    *(uint8_t*)0x7fff001fec4e = 0x83;
    *(uint8_t*)0x7fff001fec4d = 0xdb;
    *(uint8_t*)0x7fff001fec4c = 0xb4;
    *(uint8_t*)0x7fff001fec4b = 0x2;
    *(uint8_t*)0x7fff001fec4a = 0x86;
    *(uint8_t*)0x7fff001fec49 = 0xc8;
    *(uint64_t*)0x7fff001fec48 = v16508;

    // 0x180c8b974: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v16713;

    // 0x180c8b98e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xb5;
    *(uint8_t*)0x7fff001fedbe = 0x1f;
    *(uint8_t*)0x7fff001fedbd = 0x28;
    *(uint8_t*)0x7fff001fedbc = 0x3b;
    *(uint8_t*)0x7fff001fedbb = 0x30;
    *(uint8_t*)0x7fff001fedba = 0xb8;
    *(uint8_t*)0x7fff001fedb9 = 0xf3;
    *(uint64_t*)0x7fff001fedb8 = v16743;

    // 0x180c8b9ad: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v16662;

    // 0x180c8b9d3: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v16732;

    // 0x180c8ba31: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xf7;
    *(uint8_t*)0x7fff001fedc6 = 0x97;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x73;
    *(uint64_t*)0x7fff001fedc0 = v16933;

    // 0x180c8ba3d: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180c8ba46: mov dword ptr [rbp - 0x14c], ecx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x180c8ba55: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v16971;

    // 0x180c8ba78: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x11a21000;

    // 0x180c8ba8e: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x12dd1df0;

    // 0x180c8bb1c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v17200;

    // 0x180c8bbb4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8bbbd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v17417;

    // 0x180c8bbd1: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v17336;

    // 0x180c8bbfa: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v17328;

    // 0x180c8bc0d: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8bc16: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x180c8bc58: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8bc64: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x180c8bca0: cmp eax, esi
    *(bytes<0>*)<sym> = 0x11a21000;

    // 0x180c8bcb7: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x12dd1df0;

    // 0x180c8bd19: mov byte ptr [rdx + r15], bl
    *(uint8_t*)0x7fff001fec30 = 0x0;

    // 0x180c8bd59: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v17901;

    // 0x180c8bd61: cmp rcx, rax
    *(bytes<0>*)<sym> = v17916;

    // 0x180c8bd8e: cmp rcx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8be4f: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0xae;
    *(uint8_t*)0x7fff001fed06 = 0x37;
    *(uint8_t*)0x7fff001fed05 = 0x4f;
    *(uint8_t*)0x7fff001fed04 = 0x32;
    *(uint8_t*)0x7fff001fed03 = 0xd1;
    *(uint8_t*)0x7fff001fed02 = 0x82;
    *(uint8_t*)0x7fff001fed01 = 0x11;
    *(uint64_t*)0x7fff001fed00 = v18249;

    // 0x180c8be72: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x102c903c0e9eb083;

    // 0x180c8be7c: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v18301;

    // 0x180c8be90: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v18192;

    // 0x180c8bec3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf5444888a4548154;

    // 0x180c8bec9: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180c8bf05: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfc1ffc7dd8f04b87;

    // 0x180c8bf15: mov dword ptr [rbp - 0x144], ecx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x180c8bf23: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x180c8bfa2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v18633;

    // 0x180c8bfb7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc7b1f6d63a303166;

    // 0x180c8bffb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x208ceb1e94ad6214;

    // 0x180c8c004: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v18753;

    // 0x180c8c053: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x38a1f4e13baa2659;

    // 0x180c8c092: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x8c;
    *(uint8_t*)0x7fff001fec76 = 0x40;
    *(uint8_t*)0x7fff001fec75 = 0x1b;
    *(uint8_t*)0x7fff001fec74 = 0x35;
    *(uint8_t*)0x7fff001fec73 = 0xe5;
    *(uint8_t*)0x7fff001fec72 = 0xf2;
    *(uint8_t*)0x7fff001fec71 = 0xf;
    *(uint64_t*)0x7fff001fec70 = v18927;

    // 0x180c8c0e0: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x9b;
    *(uint8_t*)0x7fff001fec7e = 0x84;
    *(uint8_t*)0x7fff001fec7d = 0xd0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x30;
    *(uint8_t*)0x7fff001fec7a = 0xa0;
    *(uint8_t*)0x7fff001fec79 = 0xb0;
    *(uint64_t*)0x7fff001fec78 = v19024;

    // 0x180c8c0ed: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19044;

    // 0x180c8c0f5: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v19062;

    // 0x180c8c103: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v19079;

    // 0x180c8c134: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v19141;

    // 0x180c8c153: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8c1b2: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v19297;

    // 0x180c8c1bb: cmp r12, r14
    *(bytes<0>*)<sym> = v19272;

    // 0x180c8c1f4: cmp r12, r14
    *(bytes<0>*)<sym> = v19405;

    // 0x180c8c1fa: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c8c217: cmp r13, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8c225: cmp rcx, rsi
    *(bytes<0>*)<sym> = v19212;

    // 0x180c8c22d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19496;

    // 0x180c8c23c: cmp rcx, 0xd
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8c243: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v19521;

    // 0x180c8c340: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19829;

    // 0x180c8c384: cmp r13d, edi
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x180c8c390: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffff0010;

    // 0x180c8c396: cmp esi, r12d
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x180c8c39d: cmp ecx, 0x201
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x180c8c405: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20111;

    // 0x180c8c41f: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x8b;
    *(uint8_t*)0x7fff001fec8e = 0xcd;
    *(uint8_t*)0x7fff001fec8d = 0xe2;
    *(uint8_t*)0x7fff001fec8c = 0x41;
    *(uint8_t*)0x7fff001fec8b = 0xd;
    *(uint8_t*)0x7fff001fec8a = 0x7b;
    *(uint8_t*)0x7fff001fec89 = 0x8a;
    *(uint64_t*)0x7fff001fec88 = v20143;

    // 0x180c8c492: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0x2c;
    *(uint8_t*)0x7fff001fed2d = 0xb7;
    *(uint8_t*)0x7fff001fed2c = 0x1f;
    *(uint8_t*)0x7fff001fed2b = 0x57;
    *(uint8_t*)0x7fff001fed2a = 0xdc;
    *(uint8_t*)0x7fff001fed29 = 0xe9;
    *(uint64_t*)0x7fff001fed28 = v20285;

    // 0x180c8c4b5: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v20322;

    // 0x180c8c4c5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20349;

    // 0x180c8c523: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xffffffffffff0040;

    // 0x180c8c52a: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x180c8c534: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = 0x9e;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0xb7;
    *(uint8_t*)0x7fff001fee44 = 0x1f;
    *(uint8_t*)0x7fff001fee43 = 0x57;
    *(uint8_t*)0x7fff001fee42 = 0xdc;
    *(uint8_t*)0x7fff001fee41 = 0xe9;
    *(uint64_t*)0x7fff001fee40 = v20293;

    // 0x180c8c53b: mov qword ptr [rbx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t771;
    *(uint8_t*)0x7fff001fee4e = t772;
    *(uint8_t*)0x7fff001fee4d = t773;
    *(uint8_t*)0x7fff001fee4c = t774;
    *(uint8_t*)0x7fff001fee4b = t775;
    *(uint8_t*)0x7fff001fee4a = t776;
    *(uint8_t*)0x7fff001fee49 = t777;
    *(uint64_t*)0x7fff001fee48 = v20371;

    // 0x180c8c5b9: mov qword ptr [rbx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t778;
    *(uint8_t*)0x7fff001fee7e = t779;
    *(uint8_t*)0x7fff001fee7d = t780;
    *(uint8_t*)0x7fff001fee7c = t781;
    *(uint8_t*)0x7fff001fee7b = t782;
    *(uint8_t*)0x7fff001fee7a = t783;
    *(uint8_t*)0x7fff001fee79 = t784;
    *(uint64_t*)0x7fff001fee78 = v20680;

    // 0x180c8c5cd: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x4d;
    *(uint8_t*)0x7fff001fed36 = 0xec;
    *(uint8_t*)0x7fff001fed35 = 0xb7;
    *(uint8_t*)0x7fff001fed34 = 0x83;
    *(uint8_t*)0x7fff001fed33 = 0x5c;
    *(uint8_t*)0x7fff001fed32 = 0x9e;
    *(uint8_t*)0x7fff001fed31 = 0xbb;
    *(uint64_t*)0x7fff001fed30 = v20701;

    // 0x180c8c614: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v20160;

    // 0x180c8c63f: mov qword ptr [rbx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v20862;

    // 0x180c8c6a8: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20070;

    // 0x180c8c6bd: mov qword ptr [rbx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x20;
    *(uint8_t*)0x7fff001feec6 = 0x71;
    *(uint8_t*)0x7fff001feec5 = 0xf2;
    *(uint8_t*)0x7fff001feec4 = 0x5a;
    *(uint8_t*)0x7fff001feec3 = 0x99;
    *(uint8_t*)0x7fff001feec2 = 0xb4;
    *(uint8_t*)0x7fff001feec1 = 0x60;
    *(uint64_t*)0x7fff001feec0 = v21040;

    // 0x180c8c6c4: mov qword ptr [rbx + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t785;
    *(uint8_t*)0x7fff001feefe = t786;
    *(uint8_t*)0x7fff001feefd = t787;
    *(uint8_t*)0x7fff001feefc = t788;
    *(uint8_t*)0x7fff001feefb = t789;
    *(uint8_t*)0x7fff001feefa = t790;
    *(uint8_t*)0x7fff001feef9 = t791;
    *(uint64_t*)0x7fff001feef8 = v20765;

    // 0x180c8c6e5: mov qword ptr [rbx + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v21080;

    // 0x180c8c6f9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x9c;
    *(uint8_t*)0x7fff001fed0e = 0x2b;
    *(uint8_t*)0x7fff001fed0d = 0x54;
    *(uint8_t*)0x7fff001fed0c = 0xb2;
    *(uint8_t*)0x7fff001fed0b = 0xc6;
    *(uint8_t*)0x7fff001fed0a = 0x29;
    *(uint8_t*)0x7fff001fed09 = 0x2c;
    *(uint64_t*)0x7fff001fed08 = v21101;

    // 0x180c8c72d: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0x80;
    *(uint64_t*)0x7fff001fed48 = v21156;

    // 0x180c8c741: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x85;
    *(uint8_t*)0x7fff001fed16 = 0x23;
    *(uint8_t*)0x7fff001fed15 = 0xfd;
    *(uint8_t*)0x7fff001fed14 = 0x35;
    *(uint8_t*)0x7fff001fed13 = 0x47;
    *(uint8_t*)0x7fff001fed12 = 0x77;
    *(uint8_t*)0x7fff001fed11 = 0x96;
    *(uint64_t*)0x7fff001fed10 = v21173;

    // 0x180c8c755: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x17;
    *(uint8_t*)0x7fff001fed1e = 0xd0;
    *(uint8_t*)0x7fff001fed1d = 0x58;
    *(uint8_t*)0x7fff001fed1c = 0x1b;
    *(uint8_t*)0x7fff001fed1b = 0x70;
    *(uint8_t*)0x7fff001fed1a = 0x7a;
    *(uint8_t*)0x7fff001fed19 = 0x3b;
    *(uint64_t*)0x7fff001fed18 = v21193;

    // 0x180c8c7dc: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x80;
    *(uint8_t*)0x7fff001fecb2 = 0x34;
    *(uint8_t*)0x7fff001fecb1 = 0xf;
    *(uint64_t*)0x7fff001fecb0 = v21344;

    // 0x180c8c812: mov dword ptr [rbp - 0x70], r11d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180c8c81e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21420;

    // 0x180c8c85f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180c8c86e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21537;

    // 0x180c8c88f: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180c8c8aa: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180c8c8ad: mov eax, edi
    *(bytes<0>*)<sym> = t792;

    // 0x180c8c8b2: mov ebx, eax
    *(bytes<0>*)<sym> = t793;

    // 0x180c8c8c6: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v21669;

    // 0x180c8c8de: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21690;

    // 0x180c8c8eb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v21711;

    // 0x180c8c8ef: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21249;

    // 0x180c8c8fa: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21741;

    // 0x180c8c909: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t794;
    *(uint8_t*)0x7fff001fecae = t795;
    *(uint8_t*)0x7fff001fecad = t796;
    *(uint8_t*)0x7fff001fecac = t797;
    *(uint8_t*)0x7fff001fecab = t798;
    *(uint8_t*)0x7fff001fecaa = t799;
    *(uint8_t*)0x7fff001feca9 = t800;
    *(uint64_t*)0x7fff001feca8 = v21769;

    // 0x180c8c924: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v21788;

    // 0x180c8c935: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v21809;

    // 0x180c8c946: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x7d;
    *(uint8_t*)0x7fff001feca6 = 0x36;
    *(uint8_t*)0x7fff001feca5 = 0x94;
    *(uint8_t*)0x7fff001feca4 = 0x9f;
    *(uint8_t*)0x7fff001feca3 = 0x99;
    *(uint8_t*)0x7fff001feca2 = 0xd1;
    *(uint8_t*)0x7fff001feca1 = 0xf9;
    *(uint64_t*)0x7fff001feca0 = v21830;

    // 0x180c8c950: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t801;
    *(uint8_t*)0x7fff001fee2e = t801;

    // 0x180c8c959: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x3e;
    *(uint8_t*)0x7fff001fed6e = 0x45;
    *(uint8_t*)0x7fff001fed6d = 0x59;
    *(uint8_t*)0x7fff001fed6c = 0x8b;
    *(uint8_t*)0x7fff001fed6b = 0x60;
    *(uint8_t*)0x7fff001fed6a = 0xbb;
    *(uint8_t*)0x7fff001fed69 = 0x6f;
    *(uint64_t*)0x7fff001fed68 = v21861;

    // 0x180c8c964: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x5a;
    *(uint8_t*)0x7fff001feccd = 0x7c;
    *(uint8_t*)0x7fff001feccc = 0x1c;
    *(uint8_t*)0x7fff001feccb = 0x3b;
    *(uint8_t*)0x7fff001fecca = 0xfc;
    *(uint8_t*)0x7fff001fecc9 = 0x7b;
    *(uint64_t*)0x7fff001fecc8 = v21882;

    // 0x180c8c978: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x80;
    *(uint8_t*)0x7fff001fec9a = 0x3b;
    *(uint8_t*)0x7fff001fec99 = 0x54;
    *(uint64_t*)0x7fff001fec98 = v21902;

    // 0x180c8c986: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v21929;

    // 0x180c8c9af: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v21956;

    // 0x180c8ca0c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v22035;

    // 0x180c8cad7: mov qword ptr [rcx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t802;
    *(uint8_t*)0x7fff001fef0e = t803;
    *(uint8_t*)0x7fff001fef0d = t804;
    *(uint8_t*)0x7fff001fef0c = t805;
    *(uint8_t*)0x7fff001fef0b = t806;
    *(uint8_t*)0x7fff001fef0a = t807;
    *(uint8_t*)0x7fff001fef09 = t808;
    *(uint64_t*)0x7fff001fef08 = v22249;

    // 0x180c8cb24: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t809;
    *(uint8_t*)0x7fff001fecfe = t810;
    *(uint8_t*)0x7fff001fecfd = t811;
    *(uint8_t*)0x7fff001fecfc = t812;
    *(uint8_t*)0x7fff001fecfb = t813;
    *(uint8_t*)0x7fff001fecfa = t814;
    *(uint8_t*)0x7fff001fecf9 = t815;
    *(uint64_t*)0x7fff001fecf8 = v22340;

    // 0x180c8cb2e: add qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22003;

    // 0x180c8cb81: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22449;

    // 0x180c8cba2: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22478;

    // 0x180c8cbe0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x8e;
    *(uint8_t*)0x7fff001fee1e = 0xde;
    *(uint8_t*)0x7fff001fee1d = 0x58;
    *(uint8_t*)0x7fff001fee1c = 0xc2;
    *(uint8_t*)0x7fff001fee1b = 0xd3;
    *(uint8_t*)0x7fff001fee1a = 0xb4;
    *(uint8_t*)0x7fff001fee19 = 0x85;
    *(uint64_t*)0x7fff001fee18 = v22547;

    // 0x180c8cbf5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22576;

    // 0x180c8cc29: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t816;
    *(uint8_t*)0x7fff001fef36 = t817;
    *(uint8_t*)0x7fff001fef35 = t818;
    *(uint8_t*)0x7fff001fef34 = t819;
    *(uint8_t*)0x7fff001fef33 = t820;
    *(uint8_t*)0x7fff001fef32 = t821;
    *(uint8_t*)0x7fff001fef31 = t822;
    *(uint64_t*)0x7fff001fef30 = v22647;

    // 0x180c8cc4f: mov qword ptr [r10 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t823;
    *(uint8_t*)0x7fff001fef66 = t824;
    *(uint8_t*)0x7fff001fef65 = t825;
    *(uint8_t*)0x7fff001fef64 = t826;
    *(uint8_t*)0x7fff001fef63 = t827;
    *(uint8_t*)0x7fff001fef62 = t828;
    *(uint8_t*)0x7fff001fef61 = t829;
    *(uint64_t*)0x7fff001fef60 = v22686;

    // 0x180c8cc8d: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v22787;

    // 0x180c8ccac: mov qword ptr [r10 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t830;
    *(uint8_t*)0x7fff001fefbe = t831;
    *(uint8_t*)0x7fff001fefbd = t832;
    *(uint8_t*)0x7fff001fefbc = t833;
    *(uint8_t*)0x7fff001fefbb = t834;
    *(uint8_t*)0x7fff001fefba = t835;
    *(uint8_t*)0x7fff001fefb9 = t836;
    *(uint64_t*)0x7fff001fefb8 = v22824;

    // 0x180c8cd29: mov qword ptr [r10 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v22987;

    // 0x180c8cd46: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x90;
    *(uint8_t*)0x7fff001fee0e = 0x88;
    *(uint8_t*)0x7fff001fee0d = 0x4f;
    *(uint8_t*)0x7fff001fee0c = 0xf7;
    *(uint8_t*)0x7fff001fee0b = 0x27;
    *(uint8_t*)0x7fff001fee0a = 0x82;
    *(uint8_t*)0x7fff001fee09 = 0x1b;
    *(uint64_t*)0x7fff001fee08 = v23018;

    // 0x180c8cd97: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xa4;
    *(uint8_t*)0x7fff001fee16 = 0x89;
    *(uint8_t*)0x7fff001fee15 = 0x46;
    *(uint8_t*)0x7fff001fee14 = 0xe0;
    *(uint8_t*)0x7fff001fee13 = 0xd7;
    *(uint8_t*)0x7fff001fee12 = 0xee;
    *(uint8_t*)0x7fff001fee11 = 0x34;
    *(uint64_t*)0x7fff001fee10 = v23116;

    // 0x180c8cdc0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0x3b;
    *(uint8_t*)0x7fff001fedf1 = 0x54;
    *(uint64_t*)0x7fff001fedf0 = v23170;

    // 0x180c8ce69: mov byte ptr [r11 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t837;
    *(uint8_t*)0x7fff001fefdf = t837;

    // 0x180c8ce70: mov dword ptr [r11 + 0x199], edi
    *(uint8_t*)0x7fff001fefdc = t838;
    *(uint8_t*)0x7fff001fefdb = t839;
    *(uint8_t*)0x7fff001fefda = t840;
    *(uint8_t*)0x7fff001fefd9 = t841;
    *(uint32_t*)0x7fff001fefd9 = t842;

    // 0x180c8ce7b: mov word ptr [r11 + 0x19d], di
    *(uint8_t*)0x7fff001fefde = t843;
    *(uint8_t*)0x7fff001fefdd = t844;
    *(uint16_t*)0x7fff001fefdd = t845;

    // 0x180c8ce9f: mov eax, r15d
    *(bytes<0>*)<sym> = t846;

    // 0x180c8cea8: mov ebx, eax
    *(bytes<0>*)<sym> = t847;

    // 0x180c8cf01: mov eax, r8d
    *(bytes<0>*)<sym> = t848;

    // 0x180c8cf09: mov r8d, eax
    *(bytes<0>*)<sym> = t849;

    // 0x180c8cf0f: mov eax, r10d
    *(bytes<0>*)<sym> = t850;

    // 0x180c8cf2c: mov byte ptr [r11 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = 0x0;

    // 0x180c8cf33: mov dword ptr [r11 + 0x1a1], edi
    *(uint8_t*)0x7fff001fefe4 = 0x80;
    *(uint8_t*)0x7fff001fefe3 = 0x3b;
    *(uint8_t*)0x7fff001fefe2 = 0x54;
    *(uint8_t*)0x7fff001fefe1 = 0x42;
    *(uint32_t*)0x7fff001fefe1 = 0x803b5442;

    // 0x180c8cf3e: mov word ptr [r11 + 0x1a5], di
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint16_t*)0x7fff001fefe5 = 0x1;
```
