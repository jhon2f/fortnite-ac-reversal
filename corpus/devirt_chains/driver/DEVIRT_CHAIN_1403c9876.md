# Devirtualized pseudocode — chain driver_1403c9876

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c9876` |
| seed | `0xec380562ac2ccf09` |
| insns_emulated | `3584` |
| expected_insns | `1050` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc0e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1027 |
| raw mem_writes | 6156 |
| stmts after lifting | 2397 |
| constant-only writes before fold | 1323 |
| constant-only writes after fold  | 1323 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 642 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc0e8
```

## CSE common sub-expressions

```
    t1 = (v2857 - v2900)
    t2 = (v2902 + v2893)
    t3 = (v2918 + v2910)
    t4 = (v4176 ^ v4172)
    t5 = (v4178 * v4172)
    t6 = (v4189 >> 0x3c)
    t7 = (v4198 >> 0x20)
    t8 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
    t9 = (v4216 ^ v4214)
   t10 = (v4218 * v4214)
   t11 = (v4229 >> 0x3c)
   t12 = (v4238 >> 0x20)
   t13 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t14 = (v4207 ^ v4185)
   t15 = (v4254 * v4172)
   t16 = (v4247 ^ v4225)
   t17 = (v4265 * v4214)
   t18 = (v4272 ^ v4261)
   t19 = (v4283 ^ v4276)
   t20 = (v4294 ^ v4292)
   t21 = (v4296 * v4292)
   t22 = (v4307 >> 0x3c)
   t23 = (v4316 >> 0x20)
   t24 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
   t25 = (v4325 ^ v4303)
   t26 = (v4332 * v4292)
   t27 = (v4339 ^ v4261)
   t28 = (v4350 ^ v4343)
   t29 = (v4361 ^ v4359)
   t30 = (v4363 * v4359)
   t31 = (v4374 >> 0x3c)
   t32 = (v4383 >> 0x20)
   t33 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t34 = (v4352 | v4285)
   t35 = (v4392 ^ v4370)
   t36 = (v4406 * v4359)
   t37 = (v4413 ^ v4261)
   t38 = (v4424 ^ v4417)
   t39 = (v4426 | v4399)
   t40 = concat(0x0, ((v4487 == 1) ? 0x1 : 0x0))
   t41 = (v4495 ^ v4493)
   t42 = (v4497 * v4493)
   t43 = (v4508 >> 0x3c)
   t44 = (v4517 >> 0x20)
   t45 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
   t46 = (v4526 ^ v4504)
   t47 = (v4551 * v4493)
   t48 = (v4558 ^ v4261)
   t49 = (v4598 + v4590)
   t50 = (v4974 * v2857)
   t51 = (v4982 + v3007)
   t52 = (v4996 ^ v4994)
   t53 = (v4998 * v4994)
   t54 = (v5009 >> 0x3c)
   t55 = (v5018 >> 0x20)
   t56 = (v5020 >> (zext<64>(extract<7:0>(v5011)) & 0x3f))
   t57 = (v5027 ^ v5005)
   t58 = (v5034 * v4994)
   t59 = (v5047 ^ v5045)
   t60 = (v5049 * v5045)
   t61 = (v5060 >> 0x3c)
   t62 = (v5069 >> 0x20)
   t63 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t64 = (v5078 ^ v5056)
   t65 = (v5085 * v5045)
   t66 = (v5041 ^ v5092)
   t67 = (v5105 ^ v5103)
   t68 = (v5107 * v5103)
   t69 = (v5118 >> 0x3c)
   t70 = (v5127 >> 0x20)
   t71 = (v5129 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
   t72 = (v5143 ^ v5096)
   t73 = (v5136 ^ v5114)
   t74 = (v5152 * v5103)
   t75 = (v5159 ^ v5092)
   t76 = (v5170 ^ v5163)
   t77 = (v5172 | v5145)
   t78 = (v5188 ^ v5186)
   t79 = (v5201 * v5186)
   t80 = (v5212 >> 0x3c)
   t81 = (v5221 >> 0x20)
   t82 = (v5223 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
   t83 = (v5230 ^ v5208)
   t84 = (v5237 * v5186)
   t85 = (v5244 ^ v5092)
   t86 = (v5255 ^ v5248)
   t87 = (v5257 | v5179)
   t88 = concat(extract<63:8>(v5179), ((v5269 == 1) ? 0x1 : 0x0))
   t89 = (v5282 ^ v5280)
   t90 = (v5284 * v5280)
   t91 = (v5295 >> 0x3c)
   t92 = (v5304 >> 0x20)
   t93 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
   t94 = zext<?>(v5321)
   t95 = (v5313 ^ v5291)
   t96 = (v5342 * v5280)
   t97 = (v5349 ^ v5092)
   t98 = (v5389 + v5381)
   t99 = (v5417 ^ v5413)
  t100 = (v5419 * v5413)
  t101 = (v5430 >> 0x3c)
  t102 = (v5439 >> 0x20)
  t103 = (v5441 >> (zext<64>(extract<7:0>(v5432)) & 0x3f))
  t104 = (v5448 ^ v5426)
  t105 = (v5465 * v5413)
  t106 = (v5478 ^ v5476)
  t107 = (v5480 * v5476)
  t108 = (v5491 >> 0x3c)
  t109 = (v5500 >> 0x20)
  t110 = (v5502 >> (zext<64>(extract<7:0>(v5493)) & 0x3f))
  t111 = (v5509 ^ v5487)
  t112 = (v5516 * v5476)
  t113 = (v5523 ^ v5472)
  t114 = (v5536 ^ v5534)
  t115 = (v5538 * v5534)
  t116 = (v5549 >> 0x3c)
  t117 = (v5558 >> 0x20)
  t118 = (v5560 >> (zext<64>(extract<7:0>(v5551)) & 0x3f))
  t119 = (v5574 ^ v5527)
  t120 = (v5567 ^ v5545)
  t121 = (v5583 * v5534)
  t122 = (v5590 ^ v5472)
  t123 = (v5601 ^ v5594)
  t124 = (v5603 | v5576)
  t125 = concat(extract<63:8>(v5638), ((v5643 == 1) ? 0x1 : 0x0))
  t126 = (v5649 ^ v5647)
  t127 = (v5651 * v5647)
  t128 = (v5662 >> 0x3c)
  t129 = (v5671 >> 0x20)
  t130 = (v5673 >> (zext<64>(extract<7:0>(v5664)) & 0x3f))
  t131 = concat(extract<63:8>(v5638), 0x0)
  t132 = (v5680 ^ v5658)
  t133 = (v5694 * v5647)
  t134 = (v5701 ^ v5472)
  t135 = concat(0x0, ((v5720 == 1) ? 0x1 : 0x0))
  t136 = (v5415 ^ v5756)
  t137 = (v5758 * v5756)
  t138 = (v5769 >> 0x3c)
  t139 = (v5778 >> 0x20)
  t140 = (v5780 >> (zext<64>(extract<7:0>(v5771)) & 0x3f))
  t141 = (v5787 ^ v5765)
  t142 = (v5794 * v5756)
  t143 = (v5801 ^ v5472)
  t144 = (v5857 + v5849)
  t145 = (v6003 * v6005)
  t146 = (v6164 - v6162)
  t147 = (v6329 - v6327)
  t148 = zext<?>(v6379)
  t149 = zext<?>(v6387)
  t150 = zext<?>(v6411)
  t151 = (v6377 >> 0x1f)
  t152 = zext<?>(v6449)
  t153 = zext<?>(v6452)
  t154 = concat(0x0, (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, (((~(v6486) & ~(v6490)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6511)
  t157 = zext<?>(v6522)
  t158 = zext<?>(v6530)
  t159 = zext<?>(v6539)
  t160 = zext<?>(v6548)
  t161 = (v6540 << 0x1f)
  t162 = (v6579 >> 0x3e)
  t163 = concat(0x0, extract<7:0>(v6581))
  t164 = concat(0x0, (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v6607)
  t166 = concat(extract<63:8>(v6608), ((v6621 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, ((((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)))
  t168 = concat(0x0, (((((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)) | (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0)))
  t169 = concat(0x7fff001fee, (((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v6727)
  t171 = zext<?>(v6736)
  t172 = concat(0x6000000004, ((v6750 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (extract<7:0>(v6581) + (((((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)) | (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0))))
  t174 = concat(0x0, ((((~(v6486) & ~(v6490)) == 1) ? 0x1 : 0x0) & ((v6750 == 1) ? 0x1 : 0x0)))
  t175 = concat(0x0, (((((~(v6486) & ~(v6490)) == 1) ? 0x1 : 0x0) & ((v6750 == 1) ? 0x1 : 0x0)) | (((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, ((((((~(v6486) & ~(v6490)) == 1) ? 0x1 : 0x0) & ((v6750 == 1) ? 0x1 : 0x0)) | (((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6581)))
  t177 = concat(0x0, ((extract<7:0>(v6581) + (((((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)) | (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0))) - ((((((~(v6486) & ~(v6490)) == 1) ? 0x1 : 0x0) & ((v6750 == 1) ? 0x1 : 0x0)) | (((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6581))))
  t178 = (v6800 & v6563)
  t179 = zext<?>(v6810)
  t180 = (v6811 << 0x3e)
  t181 = (v6802 | v6813)
  t182 = (v6827 * v6829)
  t183 = (v6829 - v6820)
  t184 = (v6831 - v6820)
  t185 = (v6905 ^ v6901)
  t186 = (v6907 * v6901)
  t187 = (v6918 >> 0x3c)
  t188 = (v6927 >> 0x20)
  t189 = (v6929 >> (zext<64>(extract<7:0>(v6920)) & 0x3f))
  t190 = (v6936 ^ v6914)
  t191 = (v6962 * v6901)
  t192 = (v6975 ^ v6973)
  t193 = (v6977 * v6973)
  t194 = (v6988 >> 0x3c)
  t195 = (v6997 >> 0x20)
  t196 = (v6999 >> (zext<64>(extract<7:0>(v6990)) & 0x3f))
  t197 = (v7006 ^ v6984)
  t198 = (v7013 * v6973)
  t199 = (v7020 ^ v6969)
  t200 = (v7031 ^ v7024)
  t201 = (v7033 + v2857)
  t202 = (v7048 * v7040)
  t203 = (v7084 + v7076)
  t204 = (v7151 - v7153)
  t205 = -(v7186)
  t206 = (v7270 - v7186)
  t207 = (v7300 - v7186)
  t208 = (v7186 + v7296)
  t209 = (v7302 - v7296)
  t210 = (v7351 - v7349)
  t211 = (v7551 + v4562)
  t212 = (v7597 - v4036)
  t213 = (v7607 + v7599)
  t214 = (v7934 + v5805)
  t215 = (v7990 + v7982)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2403)
  t280 = extract<55:48>(v2403)
  t281 = extract<47:40>(v2403)
  t282 = extract<39:32>(v2403)
  t283 = extract<31:24>(v2403)
  t284 = extract<23:16>(v2403)
  t285 = extract<15:8>(v2403)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v2805)
  t301 = extract<55:48>(v2805)
  t302 = extract<47:40>(v2805)
  t303 = extract<39:32>(v2805)
  t304 = extract<31:24>(v2805)
  t305 = extract<23:16>(v2805)
  t306 = extract<15:8>(v2805)
  t307 = extract<63:56>(v2818)
  t308 = extract<55:48>(v2818)
  t309 = extract<47:40>(v2818)
  t310 = extract<39:32>(v2818)
  t311 = extract<31:24>(v2818)
  t312 = extract<23:16>(v2818)
  t313 = extract<15:8>(v2818)
  t314 = extract<63:56>(v2844)
  t315 = extract<55:48>(v2844)
  t316 = extract<47:40>(v2844)
  t317 = extract<39:32>(v2844)
  t318 = extract<31:24>(v2844)
  t319 = extract<23:16>(v2844)
  t320 = extract<15:8>(v2844)
  t321 = extract<63:56>(v2857)
  t322 = extract<55:48>(v2857)
  t323 = extract<47:40>(v2857)
  t324 = extract<39:32>(v2857)
  t325 = extract<31:24>(v2857)
  t326 = extract<23:16>(v2857)
  t327 = extract<15:8>(v2857)
  t328 = extract<63:56>(v2947)
  t329 = extract<55:48>(v2947)
  t330 = extract<47:40>(v2947)
  t331 = extract<39:32>(v2947)
  t332 = extract<31:24>(v2947)
  t333 = extract<23:16>(v2947)
  t334 = extract<15:8>(v2947)
  t335 = extract<63:56>(v2968)
  t336 = extract<55:48>(v2968)
  t337 = extract<47:40>(v2968)
  t338 = extract<39:32>(v2968)
  t339 = extract<31:24>(v2968)
  t340 = extract<23:16>(v2968)
  t341 = extract<15:8>(v2968)
  t342 = extract<63:56>(v2994)
  t343 = extract<55:48>(v2994)
  t344 = extract<47:40>(v2994)
  t345 = extract<39:32>(v2994)
  t346 = extract<31:24>(v2994)
  t347 = extract<23:16>(v2994)
  t348 = extract<15:8>(v2994)
  t349 = extract<63:56>(v3007)
  t350 = extract<55:48>(v3007)
  t351 = extract<47:40>(v3007)
  t352 = extract<39:32>(v3007)
  t353 = extract<31:24>(v3007)
  t354 = extract<23:16>(v3007)
  t355 = extract<15:8>(v3007)
  t356 = extract<63:56>(v3020)
  t357 = extract<55:48>(v3020)
  t358 = extract<47:40>(v3020)
  t359 = extract<39:32>(v3020)
  t360 = extract<31:24>(v3020)
  t361 = extract<23:16>(v3020)
  t362 = extract<15:8>(v3020)
  t363 = extract<63:56>(v3033)
  t364 = extract<55:48>(v3033)
  t365 = extract<47:40>(v3033)
  t366 = extract<39:32>(v3033)
  t367 = extract<31:24>(v3033)
  t368 = extract<23:16>(v3033)
  t369 = extract<15:8>(v3033)
  t370 = extract<63:56>(v3046)
  t371 = extract<55:48>(v3046)
  t372 = extract<47:40>(v3046)
  t373 = extract<39:32>(v3046)
  t374 = extract<31:24>(v3046)
  t375 = extract<23:16>(v3046)
  t376 = extract<15:8>(v3046)
  t377 = extract<63:56>(v4562)
  t378 = extract<55:48>(v4562)
  t379 = extract<47:40>(v4562)
  t380 = extract<39:32>(v4562)
  t381 = extract<31:24>(v4562)
  t382 = extract<23:16>(v4562)
  t383 = extract<15:8>(v4562)
  t384 = extract<63:56>(v4986)
  t385 = extract<55:48>(v4986)
  t386 = extract<47:40>(v4986)
  t387 = extract<39:32>(v4986)
  t388 = extract<31:24>(v4986)
  t389 = extract<23:16>(v4986)
  t390 = extract<15:8>(v4986)
  t391 = ((v5269 == 1) ? 0x1 : 0x0)
  t392 = zext<?>(v5320)
  t393 = extract<63:56>(v5353)
  t394 = extract<55:48>(v5353)
  t395 = extract<47:40>(v5353)
  t396 = extract<39:32>(v5353)
  t397 = extract<31:24>(v5353)
  t398 = extract<23:16>(v5353)
  t399 = extract<15:8>(v5353)
  t400 = (v5705 - v5712)
  t401 = extract<63:56>(v5805)
  t402 = extract<55:48>(v5805)
  t403 = extract<47:40>(v5805)
  t404 = extract<39:32>(v5805)
  t405 = extract<31:24>(v5805)
  t406 = extract<23:16>(v5805)
  t407 = extract<15:8>(v5805)
  t408 = extract<63:56>(v6343)
  t409 = extract<55:48>(v6343)
  t410 = extract<47:40>(v6343)
  t411 = extract<39:32>(v6343)
  t412 = extract<31:24>(v6343)
  t413 = extract<23:16>(v6343)
  t414 = extract<15:8>(v6343)
  t415 = extract<31:0>(v6377)
  t416 = (v6387 & 0x7fffffff)
  t417 = extract<31:0>(v6442)
  t418 = -(v6411)
  t419 = (v6449 + extract<31:0>(v6475))
  t420 = (v6511 & 0x7fffffff)
  t421 = (v6511 - v6452)
  t422 = (v6530 - extract<31:0>(v6492))
  t423 = (0x7fffffff & v6539)
  t424 = -(v6522)
  t425 = (extract<31:0>(v6442) + extract<31:0>(v6475))
  t426 = (v6607 & 0x7fffffff)
  t427 = (v6548 - v6522)
  t428 = extract<63:56>(v6710)
  t429 = extract<55:48>(v6710)
  t430 = extract<47:40>(v6710)
  t431 = extract<39:32>(v6710)
  t432 = extract<31:24>(v6710)
  t433 = extract<23:16>(v6710)
  t434 = extract<15:8>(v6710)
  t435 = (v6452 + extract<31:0>(v6492))
  t436 = -(v6727)
  t437 = (v6736 & 0x7fffffff)
  t438 = ((extract<7:0>(v6581) + (((((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)) | (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0))) - ((((((~(v6486) & ~(v6490)) == 1) ? 0x1 : 0x0) & ((v6750 == 1) ? 0x1 : 0x0)) | (((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6581)))
  t439 = zext<?>(v6809)
  t440 = extract<63:56>(v6943)
  t441 = extract<55:48>(v6943)
  t442 = extract<47:40>(v6943)
  t443 = extract<39:32>(v6943)
  t444 = extract<31:24>(v6943)
  t445 = extract<23:16>(v6943)
  t446 = extract<15:8>(v6943)
  t447 = extract<63:56>(v7167)
  t448 = extract<55:48>(v7167)
  t449 = extract<47:40>(v7167)
  t450 = extract<39:32>(v7167)
  t451 = extract<31:24>(v7167)
  t452 = extract<23:16>(v7167)
  t453 = extract<15:8>(v7167)
  t454 = extract<63:56>(v7202)
  t455 = extract<55:48>(v7202)
  t456 = extract<47:40>(v7202)
  t457 = extract<39:32>(v7202)
  t458 = extract<31:24>(v7202)
  t459 = extract<23:16>(v7202)
  t460 = extract<15:8>(v7202)
  t461 = extract<63:56>(v7330)
  t462 = extract<55:48>(v7330)
  t463 = extract<47:40>(v7330)
  t464 = extract<39:32>(v7330)
  t465 = extract<31:24>(v7330)
  t466 = extract<23:16>(v7330)
  t467 = extract<15:8>(v7330)
  t468 = extract<63:56>(v7365)
  t469 = extract<55:48>(v7365)
  t470 = extract<47:40>(v7365)
  t471 = extract<39:32>(v7365)
  t472 = extract<31:24>(v7365)
  t473 = extract<23:16>(v7365)
  t474 = extract<15:8>(v7365)
  t475 = extract<63:56>(v8177)
  t476 = extract<55:48>(v8177)
  t477 = extract<47:40>(v8177)
  t478 = extract<39:32>(v8177)
  t479 = extract<31:24>(v8177)
  t480 = extract<23:16>(v8177)
  t481 = extract<15:8>(v8177)
  t482 = extract<63:56>(v8209)
  t483 = extract<55:48>(v8209)
  t484 = extract<47:40>(v8209)
  t485 = extract<39:32>(v8209)
  t486 = extract<31:24>(v8209)
  t487 = extract<23:16>(v8209)
  t488 = extract<15:8>(v8209)
  t489 = extract<63:56>(v8207)
  t490 = extract<55:48>(v8207)
  t491 = extract<47:40>(v8207)
  t492 = extract<39:32>(v8207)
  t493 = extract<31:24>(v8207)
  t494 = extract<23:16>(v8207)
  t495 = extract<15:8>(v8207)
  t496 = extract<7:0>(v8355)
  t497 = (0x2 * extract<7:0>(v8355))
  t498 = (0x3 * extract<7:0>(v8355))
  t499 = (0x4 * extract<7:0>(v8355))
  t500 = (0x5 * extract<7:0>(v8355))
  t501 = (0x6 * extract<7:0>(v8355))
  t502 = (0x7 * extract<7:0>(v8355))
  t503 = (0x8 * extract<7:0>(v8355))
  t504 = (0x9 * extract<7:0>(v8355))
  t505 = (0xa * extract<7:0>(v8355))
  t506 = (0xb * extract<7:0>(v8355))
  t507 = (0xc * extract<7:0>(v8355))
  t508 = (0xd * extract<7:0>(v8355))
  t509 = (0xe * extract<7:0>(v8355))
  t510 = (0xf * extract<7:0>(v8355))
  t511 = (0x10 * extract<7:0>(v8355))
  t512 = (0x11 * extract<7:0>(v8355))
  t513 = (0x12 * extract<7:0>(v8355))
  t514 = (0x13 * extract<7:0>(v8355))
  t515 = (0x14 * extract<7:0>(v8355))
  t516 = (0x15 * extract<7:0>(v8355))
  t517 = (0x16 * extract<7:0>(v8355))
  t518 = (0x17 * extract<7:0>(v8355))
  t519 = (0x18 * extract<7:0>(v8355))
  t520 = (0x19 * extract<7:0>(v8355))
  t521 = (0x1a * extract<7:0>(v8355))
  t522 = (0x1b * extract<7:0>(v8355))
  t523 = (0x1c * extract<7:0>(v8355))
  t524 = (0x1d * extract<7:0>(v8355))
  t525 = (0x1e * extract<7:0>(v8355))
  t526 = (0x1f * extract<7:0>(v8355))
  t527 = (0x20 * extract<7:0>(v8355))
  t528 = (0x21 * extract<7:0>(v8355))
  t529 = (0x22 * extract<7:0>(v8355))
  t530 = (0x23 * extract<7:0>(v8355))
  t531 = (0x24 * extract<7:0>(v8355))
  t532 = (0x25 * extract<7:0>(v8355))
  t533 = (0x26 * extract<7:0>(v8355))
  t534 = (0x27 * extract<7:0>(v8355))
  t535 = (0x28 * extract<7:0>(v8355))
  t536 = (0x29 * extract<7:0>(v8355))
  t537 = (0x2a * extract<7:0>(v8355))
  t538 = (0x2b * extract<7:0>(v8355))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e91074: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142c15964: mov rbp, rsp
    rbp = v2770;

    // 0x142c1596e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142c15976: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142c1597f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142c15997: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142c159a3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142c159b2: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142c159e2: sub rdx, r8
    rdx = t1;

    // 0x142c159e5: add rdx, rax
    rdx = t2;

    // 0x142c159f2: add rax, rdx
    rax = t3;

    // 0x142c15a0f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142c15a22: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142c15a2a: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x142c15a32: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142c15a41: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142c15a4d: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142c15a59: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x142c15a68: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142c15a77: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142c15a86: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142c15aa6: mov rax, r9
    rax = v2964;

    // 0x142c15b7f: mov rsi, r14
    rsi = v2870;

    // 0x142c15b9b: mov rbx, r8
    rbx = v2900;

    // 0x142c15ba1: mov rax, rbx
    rax = v3353;

    // 0x142c15bdc: mov r12, r9
    r12 = v2964;

    // 0x142c15be8: sub rax, r14
    rax = v3440;

    // 0x142c15bfb: add rdx, r14
    rdx = v3466;

    // 0x142c15bfe: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2889;

    // 0x142c15c06: add rdx, r9
    rdx = v3474;

    // 0x142c15c3e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3338;

    // 0x142c15c49: sub rbx, rax
    rbx = v3568;

    // 0x142c15c63: add r9, rax
    r9 = v3605;

    // 0x142c15c6a: add r9, r14
    r9 = v3613;

    // 0x142c15c6d: mov rax, qword ptr [rbp - 0x18]
    rax = v3253;

    // 0x142c15c71: mov rax, qword ptr [rax + r8]
    rax = v2939;

    // 0x142c15c7c: mov rax, qword ptr [rbp - 0x10]
    rax = v3268;

    // 0x142c15c80: mov rax, qword ptr [rax + r8]
    rax = v2939;

    // 0x142c15c8b: mov rax, qword ptr [rbp - 0x30]
    rax = v3283;

    // 0x142c15c8f: mov rax, qword ptr [rax + r8]
    rax = v2939;

    // 0x142c15c97: mov rax, qword ptr [r10 + r8]
    rax = v2939;

    // 0x142c15c9f: mov rax, qword ptr [r11 + r8]
    rax = v2939;

    // 0x142c15caa: mov rax, qword ptr [rdi + r8]
    rax = v2939;

    // 0x142c15cc6: mov r14, rdx
    r14 = v3562;

    // 0x142c15cc9: add rax, r15
    rax = v3403;

    // 0x142c15d01: mov r15, qword ptr [rbp - 0x88]
    r15 = v2831;

    // 0x142c15d08: mov rsi, r15
    rsi = v3800;

    // 0x142c15d12: mov rcx, rsi
    rcx = v3811;

    // 0x142c15d19: mov r10, rsi
    r10 = v3811;

    // 0x142c15d2d: mov r8, r15
    r8 = v3800;

    // 0x142c15d37: mov rcx, r8
    rcx = v3851;

    // 0x142c15d3e: mov rax, r8
    rax = v3851;

    // 0x142c15d45: shr rax, cl
    rax = v3866;

    // 0x142c15d60: mov rdi, r15
    rdi = v3800;

    // 0x142c15d6a: mov rcx, rdi
    rcx = v3913;

    // 0x142c15d71: mov rdx, rdi
    rdx = v3913;

    // 0x142c15d8f: mov rdi, r15
    rdi = v3800;

    // 0x142c15d99: mov rcx, rdi
    rcx = v3971;

    // 0x142c15da0: mov r8, rdi
    r8 = v3971;

    // 0x142c15df7: mov r8, r15
    r8 = v3800;

    // 0x142c15e01: mov rcx, r8
    rcx = v4091;

    // 0x142c15e08: mov r10, r8
    r10 = v4091;

    // 0x142c15e33: mov rbx, rax
    rbx = v4152;

    // 0x142c15e47: mov r12, qword ptr [rbp - 0x20]
    r12 = v2805;

    // 0x142c15e4b: mov rdi, r12
    rdi = v4174;

    // 0x142c15e4e: xor rdi, rdx
    rdi = t4;

    // 0x142c15e51: imul rdi, rdx
    rdi = t5;

    // 0x142c15e55: mov rcx, rdi
    rcx = v4185;

    // 0x142c15e58: shr rcx, 0x3c
    rcx = t6;

    // 0x142c15e5c: mov rax, rdi
    rax = v4185;

    // 0x142c15e5f: shr rax, 0x20
    rax = t7;

    // 0x142c15e63: shr rax, cl
    rax = t8;

    // 0x142c15e70: mov r10, r12
    r10 = v4174;

    // 0x142c15e73: xor r10, r8
    r10 = t9;

    // 0x142c15e76: imul r10, r8
    r10 = t10;

    // 0x142c15e7a: mov rcx, r10
    rcx = v4225;

    // 0x142c15e7d: shr rcx, 0x3c
    rcx = t11;

    // 0x142c15e81: mov r11, r10
    r11 = v4225;

    // 0x142c15e84: shr r11, 0x20
    r11 = t12;

    // 0x142c15e88: shr r11, cl
    r11 = t13;

    // 0x142c15e8b: xor rax, rdi
    rax = t14;

    // 0x142c15e8e: imul rax, rdx
    rax = t15;

    // 0x142c15e92: xor r11, r10
    r11 = t16;

    // 0x142c15e95: imul r11, r8
    r11 = t17;

    // 0x142c15e99: xor r11, rax
    r11 = t18;

    // 0x142c15ea6: xor rdx, r11
    rdx = t19;

    // 0x142c15eb3: mov r8, r12
    r8 = v4174;

    // 0x142c15eb6: xor r8, rdi
    r8 = t20;

    // 0x142c15eb9: imul r8, rdi
    r8 = t21;

    // 0x142c15ebd: mov rcx, r8
    rcx = v4303;

    // 0x142c15ec0: shr rcx, 0x3c
    rcx = t22;

    // 0x142c15ec4: mov r10, r8
    r10 = v4303;

    // 0x142c15ec7: shr r10, 0x20
    r10 = t23;

    // 0x142c15ecb: shr r10, cl
    r10 = t24;

    // 0x142c15ece: xor r10, r8
    r10 = t25;

    // 0x142c15ed1: imul r10, rdi
    r10 = t26;

    // 0x142c15ed5: xor r10, rax
    r10 = t27;

    // 0x142c15ee2: xor r8, r10
    r8 = t28;

    // 0x142c15eef: mov r10, r12
    r10 = v4174;

    // 0x142c15ef2: xor r10, rdi
    r10 = t29;

    // 0x142c15ef5: imul r10, rdi
    r10 = t30;

    // 0x142c15ef9: mov rcx, r10
    rcx = v4370;

    // 0x142c15efc: shr rcx, 0x3c
    rcx = t31;

    // 0x142c15f00: mov r11, r10
    r11 = v4370;

    // 0x142c15f03: shr r11, 0x20
    r11 = t32;

    // 0x142c15f07: shr r11, cl
    r11 = t33;

    // 0x142c15f0a: or r8, rdx
    r8 = t34;

    // 0x142c15f0d: xor r11, r10
    r11 = t35;

    // 0x142c15f10: imul r11, rdi
    r11 = t36;

    // 0x142c15f14: xor r11, rax
    r11 = t37;

    // 0x142c15f21: xor rcx, r11
    rcx = t38;

    // 0x142c15f2b: mov r15, qword ptr [rbp - 0x78]
    r15 = v3312;

    // 0x142c15f3c: sub rdi, rsi
    rdi = v4448;

    // 0x142c15f4f: or rcx, r8
    rcx = t39;

    // 0x142c15f52: sete dl
    rdx = t40;

    // 0x142c15f55: mov r10, rdx
    r10 = v4489;

    // 0x142c15f62: mov r8, r12
    r8 = v4174;

    // 0x142c15f65: xor r8, rdx
    r8 = t41;

    // 0x142c15f68: imul r8, rdx
    r8 = t42;

    // 0x142c15f6c: mov rcx, r8
    rcx = v4504;

    // 0x142c15f6f: shr rcx, 0x3c
    rcx = t43;

    // 0x142c15f73: mov r11, r8
    r11 = v4504;

    // 0x142c15f76: shr r11, 0x20
    r11 = t44;

    // 0x142c15f7a: shr r11, cl
    r11 = t45;

    // 0x142c15f84: xor r11, r8
    r11 = t46;

    // 0x142c15f87: imul r11, rdx
    r11 = t47;

    // 0x142c15f8b: xor r11, rax
    r11 = t48;

    // 0x142c15f95: add rdi, rsi
    rdi = v4433;

    // 0x142c15f98: mov rax, r11
    rax = v4562;

    // 0x142c15f9b: sub rax, rdi
    rax = v4588;

    // 0x142c15fa8: add rbx, rax
    rbx = t49;

    // 0x142c15fd3: mov r14, rsi
    r14 = v4643;

    // 0x142c15fd6: add rbx, rdi
    rbx = v4580;

    // 0x142c15fe3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2981;

    // 0x142c15fe7: mov r8, r13
    r8 = v4657;

    // 0x142c15fea: xor r8, rsi
    r8 = v4655;

    // 0x142c15ff1: mov rcx, r8
    rcx = v4668;

    // 0x142c15ff8: mov rdi, r8
    rdi = v4668;

    // 0x142c1600c: mov r11, r13
    r11 = v4657;

    // 0x142c1600f: xor r11, r10
    r11 = v4697;

    // 0x142c16016: mov rcx, r11
    rcx = v4708;

    // 0x142c1601d: mov rax, r11
    rax = v4708;

    // 0x142c1604f: mov r8, r13
    r8 = v4657;

    // 0x142c16052: xor r8, rdi
    r8 = v4775;

    // 0x142c16059: mov rcx, r8
    rcx = v4786;

    // 0x142c16060: mov r10, r8
    r10 = v4786;

    // 0x142c1608b: mov r10, r13
    r10 = v4657;

    // 0x142c1608e: xor r10, r8
    r10 = v4842;

    // 0x142c16095: mov rcx, r10
    rcx = v4853;

    // 0x142c1609c: mov r11, r10
    r11 = v4853;

    // 0x142c160c0: mov r13, r15
    r13 = v4439;

    // 0x142c160d3: sub r12, rbx
    r12 = v4927;

    // 0x142c16101: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t50;

    // 0x142c16109: add rdx, qword ptr [rbp - 0xc0]
    rdx = t51;

    // 0x142c1611a: mov r8, rdx
    r8 = v4986;

    // 0x142c1611d: xor r8, rsi
    r8 = t52;

    // 0x142c16120: imul r8, rsi
    r8 = t53;

    // 0x142c16124: mov rcx, r8
    rcx = v5005;

    // 0x142c16127: shr rcx, 0x3c
    rcx = t54;

    // 0x142c1612b: mov rdi, r8
    rdi = v5005;

    // 0x142c1612e: shr rdi, 0x20
    rdi = t55;

    // 0x142c16132: shr rdi, cl
    rdi = t56;

    // 0x142c16135: xor rdi, r8
    rdi = t57;

    // 0x142c16138: imul rdi, rsi
    rdi = t58;

    // 0x142c16146: mov r10, rdx
    r10 = v4986;

    // 0x142c16149: xor r10, r8
    r10 = t59;

    // 0x142c1614c: imul r10, r8
    r10 = t60;

    // 0x142c16150: mov rcx, r10
    rcx = v5056;

    // 0x142c16153: shr rcx, 0x3c
    rcx = t61;

    // 0x142c16157: mov rsi, r10
    rsi = v5056;

    // 0x142c1615a: shr rsi, 0x20
    rsi = t62;

    // 0x142c1615e: shr rsi, cl
    rsi = t63;

    // 0x142c16161: xor rsi, r10
    rsi = t64;

    // 0x142c16164: imul rsi, r8
    rsi = t65;

    // 0x142c16168: xor rdi, rsi
    rdi = t66;

    // 0x142c16175: mov r10, rdx
    r10 = v4986;

    // 0x142c16178: xor r10, r8
    r10 = t67;

    // 0x142c1617b: imul r10, r8
    r10 = t68;

    // 0x142c1617f: mov rcx, r10
    rcx = v5114;

    // 0x142c16182: shr rcx, 0x3c
    rcx = t69;

    // 0x142c16186: mov r11, r10
    r11 = v5114;

    // 0x142c16189: shr r11, 0x20
    r11 = t70;

    // 0x142c1618d: shr r11, cl
    r11 = t71;

    // 0x142c1619a: xor rcx, rdi
    rcx = t72;

    // 0x142c1619d: xor r11, r10
    r11 = t73;

    // 0x142c161a0: imul r11, r8
    r11 = t74;

    // 0x142c161a4: xor r11, rsi
    r11 = t75;

    // 0x142c161b1: xor rdi, r11
    rdi = t76;

    // 0x142c161b4: or rdi, rcx
    rdi = t77;

    // 0x142c161c1: mov r10, rdx
    r10 = v4986;

    // 0x142c161cb: xor r10, r8
    r10 = t78;

    // 0x142c161ce: imul r10, r8
    r10 = t79;

    // 0x142c161d2: mov rcx, r10
    rcx = v5208;

    // 0x142c161d5: shr rcx, 0x3c
    rcx = t80;

    // 0x142c161d9: mov r11, r10
    r11 = v5208;

    // 0x142c161dc: shr r11, 0x20
    r11 = t81;

    // 0x142c161e0: shr r11, cl
    r11 = t82;

    // 0x142c161e3: xor r11, r10
    r11 = t83;

    // 0x142c161e6: imul r11, r8
    r11 = t84;

    // 0x142c161ea: xor r11, rsi
    r11 = t85;

    // 0x142c161f7: xor rcx, r11
    rcx = t86;

    // 0x142c161fa: or rcx, rdi
    rcx = t87;

    // 0x142c161fd: sete dil
    rdi = t88;

    // 0x142c16201: or dil, al
    rdi = t88;

    // 0x142c1620e: mov r8, rdx
    r8 = v4986;

    // 0x142c16211: xor r8, rax
    r8 = t89;

    // 0x142c16214: imul r8, rax
    r8 = t90;

    // 0x142c16218: mov rcx, r8
    rcx = v5291;

    // 0x142c1621b: shr rcx, 0x3c
    rcx = t91;

    // 0x142c1621f: mov r10, r8
    r10 = v5291;

    // 0x142c16222: shr r10, 0x20
    r10 = t92;

    // 0x142c16226: shr r10, cl
    r10 = t93;

    // 0x142c16229: movzx ecx, dil
    rcx = t94;

    // 0x142c16234: xor r10, r8
    r10 = t95;

    // 0x142c16237: imul r10, rax
    r10 = t96;

    // 0x142c1623b: xor r10, rsi
    r10 = t97;

    // 0x142c16245: mov rax, r10
    rax = v5353;

    // 0x142c16248: sub rax, rbx
    rax = v5371;

    // 0x142c1624b: sub rax, r12
    rax = v5373;

    // 0x142c16258: add r15, rax
    r15 = t98;

    // 0x142c16263: add r8, rbx
    r8 = v4647;

    // 0x142c16270: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3046;

    // 0x142c16277: mov r11, rsi
    r11 = v5415;

    // 0x142c1627a: xor r11, r10
    r11 = t99;

    // 0x142c1627d: imul r11, r10
    r11 = t100;

    // 0x142c16281: mov rcx, r11
    rcx = v5426;

    // 0x142c16284: shr rcx, 0x3c
    rcx = t101;

    // 0x142c16288: mov rax, r11
    rax = v5426;

    // 0x142c1628b: shr rax, 0x20
    rax = t102;

    // 0x142c1628f: shr rax, cl
    rax = t103;

    // 0x142c1629c: sub rdi, r8
    rdi = v5455;

    // 0x142c1629f: xor rax, r11
    rax = t104;

    // 0x142c162a2: imul rax, r10
    rax = t105;

    // 0x142c162b0: mov r11, rsi
    r11 = v5415;

    // 0x142c162b3: xor r11, r10
    r11 = t106;

    // 0x142c162b6: imul r11, r10
    r11 = t107;

    // 0x142c162ba: mov rcx, r11
    rcx = v5487;

    // 0x142c162bd: shr rcx, 0x3c
    rcx = t108;

    // 0x142c162c1: mov r8, r11
    r8 = v5487;

    // 0x142c162c4: shr r8, 0x20
    r8 = t109;

    // 0x142c162c8: shr r8, cl
    r8 = t110;

    // 0x142c162cb: xor r8, r11
    r8 = t111;

    // 0x142c162ce: imul r8, r10
    r8 = t112;

    // 0x142c162d2: xor r8, rax
    r8 = t113;

    // 0x142c162df: mov r11, rsi
    r11 = v5415;

    // 0x142c162e2: xor r11, r10
    r11 = t114;

    // 0x142c162e5: imul r11, r10
    r11 = t115;

    // 0x142c162e9: mov rcx, r11
    rcx = v5545;

    // 0x142c162ec: shr rcx, 0x3c
    rcx = t116;

    // 0x142c162f0: mov r14, r11
    r14 = v5545;

    // 0x142c162f3: shr r14, 0x20
    r14 = t117;

    // 0x142c162f7: shr r14, cl
    r14 = t118;

    // 0x142c16304: xor rcx, r8
    rcx = t119;

    // 0x142c16307: xor r14, r11
    r14 = t120;

    // 0x142c1630a: imul r14, r10
    r14 = t121;

    // 0x142c1630e: xor r14, rax
    r14 = t122;

    // 0x142c1631b: xor r8, r14
    r8 = t123;

    // 0x142c16321: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2889;

    // 0x142c16334: or r8, rcx
    r8 = t124;

    // 0x142c16337: sete r8b
    r8 = t125;

    // 0x142c16345: mov r11, rsi
    r11 = v5415;

    // 0x142c16348: xor r11, r10
    r11 = t126;

    // 0x142c1634b: imul r11, r10
    r11 = t127;

    // 0x142c1634f: mov rcx, r11
    rcx = v5658;

    // 0x142c16352: shr rcx, 0x3c
    rcx = t128;

    // 0x142c16356: mov r14, r11
    r14 = v5658;

    // 0x142c16359: shr r14, 0x20
    r14 = t129;

    // 0x142c1635d: shr r14, cl
    r14 = t130;

    // 0x142c16360: and r8b, dl
    r8 = t131;

    // 0x142c16363: xor r14, r11
    r14 = t132;

    // 0x142c16366: imul r14, r10
    r14 = t133;

    // 0x142c1636a: xor r14, rax
    r14 = t134;

    // 0x142c16384: mov r10, qword ptr [rbp - 0x40]
    r10 = v3488;

    // 0x142c163a4: sete r9b
    r9 = t135;

    // 0x142c163b9: xor rsi, r8
    rsi = t136;

    // 0x142c163bc: imul rsi, r8
    rsi = t137;

    // 0x142c163c0: mov rcx, rsi
    rcx = v5765;

    // 0x142c163c3: shr rcx, 0x3c
    rcx = t138;

    // 0x142c163c7: mov r11, rsi
    r11 = v5765;

    // 0x142c163ca: shr r11, 0x20
    r11 = t139;

    // 0x142c163ce: shr r11, cl
    r11 = t140;

    // 0x142c163d1: xor r11, rsi
    r11 = t141;

    // 0x142c163d4: imul r11, r8
    r11 = t142;

    // 0x142c163d8: xor r11, rax
    r11 = t143;

    // 0x142c163e2: mov rax, r11
    rax = v5805;

    // 0x142c163e5: sub rax, rbx
    rax = v5823;

    // 0x142c163e8: sub rax, r12
    rax = v5825;

    // 0x142c163eb: sub rax, rdi
    rax = v5833;

    // 0x142c163ee: sub rax, r15
    rax = v5841;

    // 0x142c163fb: add r8, rax
    r8 = t144;

    // 0x142c163fe: add rbx, qword ptr [rbp - 0x58]
    rbx = v2792;

    // 0x142c16402: add rbx, r12
    rbx = v5867;

    // 0x142c16405: add rbx, r15
    rbx = v5875;

    // 0x142c16408: add rbx, rdi
    rbx = v5883;

    // 0x142c16418: mov rdx, rax
    rdx = v5901;

    // 0x142c1642f: mov rax, r14
    rax = v5726;

    // 0x142c16435: add rdx, r8
    rdx = v5909;

    // 0x142c16456: mov rdi, rdx
    rdi = v5982;

    // 0x142c1646a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x142c1646e: imul r11, rcx
    r11 = t145;

    // 0x142c16472: sub rcx, rax
    rcx = v6005;

    // 0x142c16475: mov r12, qword ptr [rbp - 0x48]
    r12 = v4533;

    // 0x142c16479: or r12, qword ptr [rbp - 0xa0]
    r12 = v4458;

    // 0x142c16480: mov rdx, rcx
    rdx = v6011;

    // 0x142c1648e: mov rsi, rdi
    rsi = v5990;

    // 0x142c16491: sub rsi, rax
    rsi = v6045;

    // 0x142c16494: add rax, rdx
    rax = v6030;

    // 0x142c16497: sub rsi, rdx
    rsi = v6047;

    // 0x142c1649a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4937;

    // 0x142c164a2: add rdx, rsi
    rdx = v6073;

    // 0x142c164a5: sub rcx, rdx
    rcx = v6011;

    // 0x142c164a8: sub r11, rax
    r11 = v6007;

    // 0x142c164ab: add rax, rsi
    rax = v6073;

    // 0x142c164ae: sub r11, rsi
    r11 = v6093;

    // 0x142c164b1: mov r15, qword ptr [rbp - 0x68]
    r15 = v5324;

    // 0x142c164b9: add rax, rcx
    rax = v6119;

    // 0x142c164bc: sub r11, rcx
    r11 = v6109;

    // 0x142c164bf: mov rcx, r9
    rcx = v5749;

    // 0x142c164c2: or rcx, qword ptr [rbp - 0x80]
    rcx = v5621;

    // 0x142c164ca: mov rsi, rcx
    rsi = v6141;

    // 0x142c164cd: add r11, rax
    r11 = v6123;

    // 0x142c164d0: mov rax, qword ptr [rbp - 0x88]
    rax = v2831;

    // 0x142c164d7: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2818;

    // 0x142c164de: sub rcx, rax
    rcx = t146;

    // 0x142c164e1: or r12, rdi
    r12 = v6071;

    // 0x142c164e4: mov rbx, r12
    rbx = v6174;

    // 0x142c164e7: or rbx, rsi
    rbx = v6152;

    // 0x142c164ea: or rbx, r15
    rbx = v6117;

    // 0x142c164f1: add rbx, rax
    rbx = v6162;

    // 0x142c164f4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3678;

    // 0x142c164ff: add rcx, rax
    rcx = v6162;

    // 0x142c16506: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2981;

    // 0x142c1650a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2844;

    // 0x142c16511: sub rdx, rcx
    rdx = v6244;

    // 0x142c16514: mov rax, r15
    rax = v6117;

    // 0x142c16517: or rax, r12
    rax = v6174;

    // 0x142c1651e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3704;

    // 0x142c16522: sub rdx, rcx
    rdx = v6267;

    // 0x142c16525: sub rdx, rax
    rdx = v6269;

    // 0x142c16528: add rax, rcx
    rax = v6242;

    // 0x142c16533: add rdx, rax
    rdx = v6285;

    // 0x142c1653a: mov rax, qword ptr [rbp - 0x118]
    rax = v2947;

    // 0x142c16541: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3665;

    // 0x142c16545: sub rcx, rax
    rcx = t147;

    // 0x142c1654c: add rcx, rax
    rcx = v6327;

    // 0x142c16553: mov r13, r14
    r13 = v5726;

    // 0x142c1655d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2994;

    // 0x142c16561: or eax, ecx
    rax = t148;

    // 0x142c16563: lea r10d, [r14 + rcx]
    r10 = t149;

    // 0x142c16567: mov edi, r10d
    rdi = t149;

    // 0x142c16577: and edi, esi
    rdi = t150;

    // 0x142c16586: shr rcx, 0x1f
    rcx = t151;

    // 0x142c1658a: lea r8d, [rcx + r13]
    r8 = t152;

    // 0x142c1658e: or r13d, ecx
    r13 = t153;

    // 0x142c16595: seta dl
    rdx = t154;

    // 0x142c1659d: seta al
    rax = t155;

    // 0x142c165aa: mov r9, qword ptr [rbp - 0x108]
    r9 = v3741;

    // 0x142c165b1: mov r14, qword ptr [rbp - 0x100]
    r14 = v3779;

    // 0x142c165bc: add r8d, edx
    r8 = t156;

    // 0x142c165bf: mov edi, r8d
    rdi = t156;

    // 0x142c165c2: and edi, esi
    rdi = t157;

    // 0x142c165c4: sub r8d, r13d
    r8 = t158;

    // 0x142c165c7: sub r8d, eax
    r8 = t159;

    // 0x142c165ca: and esi, r8d
    rsi = t160;

    // 0x142c165cd: shl r8, 0x1f
    r8 = t161;

    // 0x142c165d1: or r10, r8
    r10 = v6556;

    // 0x142c165d4: mov r9, qword ptr [rbp - 0x60]
    r9 = v5726;

    // 0x142c165dc: mov r8, qword ptr [rbp - 0x38]
    r8 = v2994;

    // 0x142c165e0: shr r8, 0x3e
    r8 = t162;

    // 0x142c165e7: or r14b, r8b
    r14 = t163;

    // 0x142c165ed: seta r15b
    r15 = t164;

    // 0x142c165f1: add ecx, edx
    rcx = t165;

    // 0x142c165f9: sete cl
    rcx = t166;

    // 0x142c165fc: and dl, cl
    rdx = t167;

    // 0x142c165fe: or dl, r15b
    rdx = t168;

    // 0x142c16603: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x142c1660a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5952;

    // 0x142c16619: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6223;

    // 0x142c16621: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6308;

    // 0x142c16629: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6343;

    // 0x142c16634: mov r11, rcx
    r11 = v6647;

    // 0x142c16637: seta cl
    rcx = t169;

    // 0x142c1663a: add r13d, eax
    r13 = t170;

    // 0x142c1663d: neg r13d
    r13 = t171;

    // 0x142c16647: sete bl
    rbx = t172;

    // 0x142c1664a: add r9b, r8b
    r9 = t163;

    // 0x142c1664d: add r9b, dl
    r9 = t173;

    // 0x142c16650: and al, bl
    rax = t174;

    // 0x142c16652: or al, cl
    rax = t175;

    // 0x142c16654: add al, r14b
    rax = t176;

    // 0x142c16657: sub r9b, al
    r9 = t177;

    // 0x142c16664: and rcx, r10
    rcx = t178;

    // 0x142c16667: movzx eax, r9b
    rax = t179;

    // 0x142c1666b: shl rax, 0x3e
    rax = t180;

    // 0x142c1666f: or rcx, rax
    rcx = t181;

    // 0x142c1667c: mov rax, qword ptr [rbp - 0x138]
    rax = v2968;

    // 0x142c16683: imul rsi, rax
    rsi = t182;

    // 0x142c16687: sub rax, rcx
    rax = t183;

    // 0x142c1668e: sub rsi, rcx
    rsi = t184;

    // 0x142c16691: lea rdx, [r12 + rcx]
    rdx = v6820;

    // 0x142c16695: sub rsi, r12
    rsi = v6847;

    // 0x142c16698: sub rax, r12
    rax = v6835;

    // 0x142c1669b: mov r13, qword ptr [rbp - 0x68]
    r13 = v5324;

    // 0x142c166a3: add rdx, rsi
    rdx = v6855;

    // 0x142c166a6: sub rax, rsi
    rax = v6865;

    // 0x142c166a9: mov r10, qword ptr [rbp - 0x20]
    r10 = v6152;

    // 0x142c166bb: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4986;

    // 0x142c166c2: mov r8, r9
    r8 = v6903;

    // 0x142c166c5: xor r8, rdi
    r8 = t185;

    // 0x142c166c8: imul r8, rdi
    r8 = t186;

    // 0x142c166cc: mov rcx, r8
    rcx = v6914;

    // 0x142c166cf: shr rcx, 0x3c
    rcx = t187;

    // 0x142c166d3: mov rsi, r8
    rsi = v6914;

    // 0x142c166d6: shr rsi, 0x20
    rsi = t188;

    // 0x142c166da: shr rsi, cl
    rsi = t189;

    // 0x142c166dd: add rax, rdx
    rax = v6879;

    // 0x142c166e7: xor rsi, r8
    rsi = t190;

    // 0x142c166ea: imul rsi, rdi
    rsi = t191;

    // 0x142c166f8: mov rdi, r9
    rdi = v6903;

    // 0x142c166fb: xor rdi, rax
    rdi = t192;

    // 0x142c166fe: imul rdi, rax
    rdi = t193;

    // 0x142c16702: mov rcx, rdi
    rcx = v6984;

    // 0x142c16705: shr rcx, 0x3c
    rcx = t194;

    // 0x142c16709: mov rdx, rdi
    rdx = v6984;

    // 0x142c1670c: shr rdx, 0x20
    rdx = t195;

    // 0x142c16710: shr rdx, cl
    rdx = t196;

    // 0x142c16713: xor rdx, rdi
    rdx = t197;

    // 0x142c16716: imul rdx, rax
    rdx = t198;

    // 0x142c1671a: xor rdx, rsi
    rdx = t199;

    // 0x142c16727: xor rax, rdx
    rax = t200;

    // 0x142c1672a: add rax, qword ptr [rbp - 0xb8]
    rax = t201;

    // 0x142c1673b: imul rcx, rax
    rcx = t202;

    // 0x142c1673f: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5982;

    // 0x142c16746: mov rax, r9
    rax = v7054;

    // 0x142c16749: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2981;

    // 0x142c1674d: sub rax, rdi
    rax = v7056;

    // 0x142c16750: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4937;

    // 0x142c1675c: sub rcx, rdx
    rcx = v7050;

    // 0x142c16769: add rsi, rcx
    rsi = t203;

    // 0x142c1677a: sub rcx, rax
    rcx = v7096;

    // 0x142c16781: add rdx, rsi
    rdx = v7108;

    // 0x142c16784: sub rcx, rsi
    rcx = v7100;

    // 0x142c1678b: add rcx, rdx
    rcx = v7112;

    // 0x142c16795: mov rax, qword ptr [rbp - 0x130]
    rax = v3691;

    // 0x142c1679c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2994;

    // 0x142c167a0: sub rax, rcx
    rax = t204;

    // 0x142c167a7: add rax, rcx
    rax = v7153;

    // 0x142c167b1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3007;

    // 0x142c167b8: mov rax, qword ptr [rbp - 0x60]
    rax = v5726;

    // 0x142c167bc: sub rax, rsi
    rax = t205;

    // 0x142c167c3: add rax, rsi
    rax = v7186;

    // 0x142c167d7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3312;

    // 0x142c16801: mov r8, qword ptr [rbp - 0x150]
    r8 = v3020;

    // 0x142c16808: sub r8, rsi
    r8 = t206;

    // 0x142c16811: or rdx, r13
    rdx = v7282;

    // 0x142c16814: imul rdx, r8
    rdx = v7272;

    // 0x142c16818: mov r8, qword ptr [rbp - 0x140]
    r8 = v3635;

    // 0x142c1681f: sub r8, rsi
    r8 = t207;

    // 0x142c16822: add rsi, rdx
    rsi = t208;

    // 0x142c16825: sub r8, rdx
    r8 = t209;

    // 0x142c1682c: add r8, rsi
    r8 = v7310;

    // 0x142c16836: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3033;

    // 0x142c1683d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3650;

    // 0x142c16844: sub rsi, rdx
    rsi = t210;

    // 0x142c1684b: add rsi, rdx
    rsi = v7349;

    // 0x142c16855: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3046;

    // 0x142c1685c: mov rax, qword ptr [rbp - 0x40]
    rax = v5730;

    // 0x142c16860: sub rsi, rax
    rsi = v7384;

    // 0x142c16863: mov rdx, rsi
    rdx = v7388;

    // 0x142c16866: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6021;

    // 0x142c16871: sub r9, rax
    r9 = v7054;

    // 0x142c16874: sub r9, rdx
    r9 = v7404;

    // 0x142c16877: sub rsi, rdx
    rsi = v7388;

    // 0x142c1687a: add rax, rdx
    rax = v7400;

    // 0x142c1687d: mov r11, rbx
    r11 = v7068;

    // 0x142c16884: add rax, r9
    rax = v7438;

    // 0x142c1688b: sub rsi, r9
    rsi = v7420;

    // 0x142c1689f: mov rax, qword ptr [rbp - 0xb0]
    rax = v2966;

    // 0x142c168a9: sub rdi, r8
    rdi = v7485;

    // 0x142c168bd: add rdx, r8
    rdx = v7479;

    // 0x142c168c0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2792;

    // 0x142c168dd: sub rcx, r9
    rcx = v7525;

    // 0x142c168ed: add rdi, qword ptr [rbp - 0x110]
    rdi = t211;

    // 0x142c168f9: sub rcx, rdi
    rcx = v7541;

    // 0x142c16906: add rdi, r9
    rdi = v7537;

    // 0x142c16909: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5353;

    // 0x142c16910: sub r9, qword ptr [rbp - 0xc8]
    r9 = t212;

    // 0x142c16921: add r14, r9
    r14 = t213;

    // 0x142c16940: add r9, r15
    r9 = v7623;

    // 0x142c1694f: sub r15, r9
    r15 = v7619;

    // 0x142c1695c: add rbx, r15
    rbx = v7660;

    // 0x142c1696d: sub r12, rdx
    r12 = v7674;

    // 0x142c16982: sub r11, r8
    r11 = v7690;

    // 0x142c1698d: sub r15, rbx
    r15 = v7652;

    // 0x142c1699a: add r10, r15
    r10 = v7716;

    // 0x142c169a1: mov rax, qword ptr [rbp - 0x20]
    rax = v6152;

    // 0x142c169a5: or r13, rax
    r13 = v7730;

    // 0x142c169ac: add rsi, qword ptr [rbp - 0x18]
    rsi = v7442;

    // 0x142c169b0: mov r13, qword ptr [rbp - 0x98]
    r13 = v2673;

    // 0x142c169be: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5730;

    // 0x142c169c2: sub rcx, rdx
    rcx = v7764;

    // 0x142c169c5: sub rcx, r12
    rcx = v7766;

    // 0x142c169d2: add rsi, rcx
    rsi = v7782;

    // 0x142c169d5: add r12, rdx
    r12 = v7515;

    // 0x142c169e2: add rdx, r12
    rdx = v7800;

    // 0x142c169e9: mov rcx, rax
    rcx = v7730;

    // 0x142c169ec: add rdx, rsi
    rdx = v7802;

    // 0x142c169f6: mov r12, r13
    r12 = v7751;

    // 0x142c169f9: mov rax, qword ptr [rbp - 0x38]
    rax = v7243;

    // 0x142c169fd: sub rax, rdi
    rax = v7837;

    // 0x142c16a00: sub rax, qword ptr [rbp - 0x10]
    rax = v7839;

    // 0x142c16a04: sub rax, r11
    rax = v7847;

    // 0x142c16a14: add r11, r8
    r11 = v7688;

    // 0x142c16a21: add rax, r11
    rax = v7881;

    // 0x142c16a28: mov r11, rcx
    r11 = v7814;

    // 0x142c16a2b: add rax, rdx
    rax = v7883;

    // 0x142c16a47: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2966;

    // 0x142c16a4e: add rax, rdx
    rax = v7922;

    // 0x142c16a51: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4036;

    // 0x142c16a5b: mov rsi, rdx
    rsi = v7934;

    // 0x142c16a5e: sub rsi, r14
    rsi = v7942;

    // 0x142c16a73: add rdx, qword ptr [rbp - 0xf0]
    rdx = t214;

    // 0x142c16a7a: sub rdx, r14
    rdx = v7966;

    // 0x142c16a7d: sub rdx, rdi
    rdx = v7974;

    // 0x142c16a8a: add rsi, rdx
    rsi = t215;

    // 0x142c16a95: mov rdx, r8
    rdx = v7932;

    // 0x142c16a9c: add rdx, r14
    rdx = v8006;

    // 0x142c16a9f: add rdx, rdi
    rdx = v8014;

    // 0x142c16aaf: add rcx, rsi
    rcx = v8032;

    // 0x142c16ab9: sub r15, r10
    r15 = v7708;

    // 0x142c16ac6: add rcx, r15
    rcx = v8067;

    // 0x142c16acd: add rax, r9
    rax = v7924;

    // 0x142c16ad0: add rax, rbx
    rax = v8081;

    // 0x142c16ad3: add rax, r10
    rax = v8089;

    // 0x142c16ad6: add rax, rcx
    rax = v8097;

    // 0x142c16af1: pop rbp
    rbp = v2057;

    // 0x140424755: mov rsp, r12
    rsp = v7835;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6154;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6201;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6684;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6697;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6710;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6943;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7132;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7167;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7202;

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
    rbx = v7330;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7365;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7743;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8163;

    // 0x14014ff7b: mov rax, rcx
    rax = v8157;

    // 0x14014ff88: mov r10, rsi
    r10 = v8291;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x5b8c3fb556333400;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8299;

    // 0x14014ff96: mov rcx, r10
    rcx = v8299;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8213;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x31d37f35acaf3399;

    // 0x14014ffb1: or rax, r9
    rax = v8187;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffeb: xor rcx, rdx
    rcx = 0x4fac64a9e4cd8f1c;

    // 0x140150003: sub r9, rdx
    r9 = 0x108bda169a4bade0;

    // 0x140150006: mov rdx, rax
    rdx = v8355;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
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
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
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
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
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
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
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
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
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
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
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
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t286;
    *(uint8_t*)0x7fff001fef9e = t287;
    *(uint8_t*)0x7fff001fef9d = t288;
    *(uint8_t*)0x7fff001fef9c = t289;
    *(uint8_t*)0x7fff001fef9b = t290;
    *(uint8_t*)0x7fff001fef9a = t291;
    *(uint8_t*)0x7fff001fef99 = t292;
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
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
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

    // 0x1403c988d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e91085: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e91096: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142c15963: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142c15972: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xc9;
    *(uint8_t*)0x7fff001fedde = 0x43;
    *(uint8_t*)0x7fff001feddd = 0x48;
    *(uint8_t*)0x7fff001feddc = 0x51;
    *(uint8_t*)0x7fff001feddb = 0xa0;
    *(uint8_t*)0x7fff001fedda = 0xab;
    *(uint8_t*)0x7fff001fedd9 = 0x2f;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x142c1597b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t300;
    *(uint8_t*)0x7fff001fee16 = t301;
    *(uint8_t*)0x7fff001fee15 = t302;
    *(uint8_t*)0x7fff001fee14 = t303;
    *(uint8_t*)0x7fff001fee13 = t304;
    *(uint8_t*)0x7fff001fee12 = t305;
    *(uint8_t*)0x7fff001fee11 = t306;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x142c15984: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t307;
    *(uint8_t*)0x7fff001fed16 = t308;
    *(uint8_t*)0x7fff001fed15 = t309;
    *(uint8_t*)0x7fff001fed14 = t310;
    *(uint8_t*)0x7fff001fed13 = t311;
    *(uint8_t*)0x7fff001fed12 = t312;
    *(uint8_t*)0x7fff001fed11 = t313;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x142c15990: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x142c1599c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t314;
    *(uint8_t*)0x7fff001fed0e = t315;
    *(uint8_t*)0x7fff001fed0d = t316;
    *(uint8_t*)0x7fff001fed0c = t317;
    *(uint8_t*)0x7fff001fed0b = t318;
    *(uint8_t*)0x7fff001fed0a = t319;
    *(uint8_t*)0x7fff001fed09 = t320;
    *(uint64_t*)0x7fff001fed08 = v2844;

    // 0x142c159ab: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t321;
    *(uint8_t*)0x7fff001fed7e = t322;
    *(uint8_t*)0x7fff001fed7d = t323;
    *(uint8_t*)0x7fff001fed7c = t324;
    *(uint8_t*)0x7fff001fed7b = t325;
    *(uint8_t*)0x7fff001fed7a = t326;
    *(uint8_t*)0x7fff001fed79 = t327;
    *(uint64_t*)0x7fff001fed78 = v2857;

    // 0x142c159c7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9cbb95eba8cac950;

    // 0x142c15a17: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t328;
    *(uint8_t*)0x7fff001fed1e = t329;
    *(uint8_t*)0x7fff001fed1d = t330;
    *(uint8_t*)0x7fff001fed1c = t331;
    *(uint8_t*)0x7fff001fed1b = t332;
    *(uint8_t*)0x7fff001fed1a = t333;
    *(uint8_t*)0x7fff001fed19 = t334;
    *(uint64_t*)0x7fff001fed18 = v2947;

    // 0x142c15a3a: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t335;
    *(uint8_t*)0x7fff001fecfe = t336;
    *(uint8_t*)0x7fff001fecfd = t337;
    *(uint8_t*)0x7fff001fecfc = t338;
    *(uint8_t*)0x7fff001fecfb = t339;
    *(uint8_t*)0x7fff001fecfa = t340;
    *(uint8_t*)0x7fff001fecf9 = t341;
    *(uint64_t*)0x7fff001fecf8 = v2968;

    // 0x142c15a49: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2981;

    // 0x142c15a55: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t342;
    *(uint8_t*)0x7fff001fedfe = t343;
    *(uint8_t*)0x7fff001fedfd = t344;
    *(uint8_t*)0x7fff001fedfc = t345;
    *(uint8_t*)0x7fff001fedfb = t346;
    *(uint8_t*)0x7fff001fedfa = t347;
    *(uint8_t*)0x7fff001fedf9 = t348;
    *(uint64_t*)0x7fff001fedf8 = v2994;

    // 0x142c15a61: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t349;
    *(uint8_t*)0x7fff001fed76 = t350;
    *(uint8_t*)0x7fff001fed75 = t351;
    *(uint8_t*)0x7fff001fed74 = t352;
    *(uint8_t*)0x7fff001fed73 = t353;
    *(uint8_t*)0x7fff001fed72 = t354;
    *(uint8_t*)0x7fff001fed71 = t355;
    *(uint64_t*)0x7fff001fed70 = v3007;

    // 0x142c15a70: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t356;
    *(uint8_t*)0x7fff001fece6 = t357;
    *(uint8_t*)0x7fff001fece5 = t358;
    *(uint8_t*)0x7fff001fece4 = t359;
    *(uint8_t*)0x7fff001fece3 = t360;
    *(uint8_t*)0x7fff001fece2 = t361;
    *(uint8_t*)0x7fff001fece1 = t362;
    *(uint64_t*)0x7fff001fece0 = v3020;

    // 0x142c15a7f: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t363;
    *(uint8_t*)0x7fff001fecde = t364;
    *(uint8_t*)0x7fff001fecdd = t365;
    *(uint8_t*)0x7fff001fecdc = t366;
    *(uint8_t*)0x7fff001fecdb = t367;
    *(uint8_t*)0x7fff001fecda = t368;
    *(uint8_t*)0x7fff001fecd9 = t369;
    *(uint64_t*)0x7fff001fecd8 = v3033;

    // 0x142c15a8e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t370;
    *(uint8_t*)0x7fff001feda6 = t371;
    *(uint8_t*)0x7fff001feda5 = t372;
    *(uint8_t*)0x7fff001feda4 = t373;
    *(uint8_t*)0x7fff001feda3 = t374;
    *(uint8_t*)0x7fff001feda2 = t375;
    *(uint8_t*)0x7fff001feda1 = t376;
    *(uint64_t*)0x7fff001feda0 = v3046;

    // 0x142c15a95: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x81;
    *(uint8_t*)0x7fff001fecd6 = 0x25;
    *(uint8_t*)0x7fff001fecd5 = 0x26;
    *(uint8_t*)0x7fff001fecd4 = 0x76;
    *(uint8_t*)0x7fff001fecd3 = 0xd0;
    *(uint8_t*)0x7fff001fecd2 = 0xe2;
    *(uint8_t*)0x7fff001fecd1 = 0x52;
    *(uint64_t*)0x7fff001fecd0 = v2939;

    // 0x142c15b4d: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2889;

    // 0x142c15b55: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3253;

    // 0x142c15b5d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3268;

    // 0x142c15b65: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3283;

    // 0x142c15b91: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf25d3f59002d5686;

    // 0x142c15b97: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3338;

    // 0x142c15bd5: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x142c15c09: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3488;

    // 0x142c15c37: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x4c;
    *(uint8_t*)0x7fff001fedbe = 0x52;
    *(uint8_t*)0x7fff001fedbd = 0xc2;
    *(uint8_t*)0x7fff001fedbc = 0xd0;
    *(uint8_t*)0x7fff001fedbb = 0x39;
    *(uint8_t*)0x7fff001fedba = 0x32;
    *(uint8_t*)0x7fff001fedb9 = 0x7b;
    *(uint64_t*)0x7fff001fedb8 = v3312;

    // 0x142c15c59: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2966;

    // 0x142c15c75: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x81;
    *(uint8_t*)0x7fff001fecf6 = 0x25;
    *(uint8_t*)0x7fff001fecf5 = 0x26;
    *(uint8_t*)0x7fff001fecf4 = 0x76;
    *(uint8_t*)0x7fff001fecf3 = 0xd0;
    *(uint8_t*)0x7fff001fecf2 = 0xe2;
    *(uint8_t*)0x7fff001fecf1 = 0x52;
    *(uint64_t*)0x7fff001fecf0 = v3635;

    // 0x142c15c84: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x81;
    *(uint8_t*)0x7fff001fecee = 0x25;
    *(uint8_t*)0x7fff001feced = 0x26;
    *(uint8_t*)0x7fff001fecec = 0x76;
    *(uint8_t*)0x7fff001feceb = 0xd0;
    *(uint8_t*)0x7fff001fecea = 0xe2;
    *(uint8_t*)0x7fff001fece9 = 0x52;
    *(uint64_t*)0x7fff001fece8 = v3650;

    // 0x142c15c93: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3665;

    // 0x142c15c9b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3678;

    // 0x142c15ca3: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x81;
    *(uint8_t*)0x7fff001fed06 = 0x25;
    *(uint8_t*)0x7fff001fed05 = 0x26;
    *(uint8_t*)0x7fff001fed04 = 0x76;
    *(uint8_t*)0x7fff001fed03 = 0xd0;
    *(uint8_t*)0x7fff001fed02 = 0xe2;
    *(uint8_t*)0x7fff001fed01 = 0x52;
    *(uint64_t*)0x7fff001fed00 = v3691;

    // 0x142c15cae: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3704;

    // 0x142c15ccc: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x62;
    *(uint8_t*)0x7fff001fed2e = 0x42;
    *(uint8_t*)0x7fff001fed2d = 0xa6;
    *(uint8_t*)0x7fff001fed2c = 0x4d;
    *(uint8_t*)0x7fff001fed2b = 0xbe;
    *(uint8_t*)0x7fff001fed2a = 0x7a;
    *(uint8_t*)0x7fff001fed29 = 0xc4;
    *(uint64_t*)0x7fff001fed28 = v3741;

    // 0x142c15cf0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v3779;

    // 0x142c15dd1: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x18;
    *(uint8_t*)0x7fff001fed6e = 0xa;
    *(uint8_t*)0x7fff001fed6d = 0x9c;
    *(uint8_t*)0x7fff001fed6c = 0xfd;
    *(uint8_t*)0x7fff001fed6b = 0xab;
    *(uint8_t*)0x7fff001fed6a = 0x11;
    *(uint8_t*)0x7fff001fed69 = 0x81;
    *(uint64_t*)0x7fff001fed68 = v4036;

    // 0x142c15e26: cmp r10, rax
    *(bytes<0>*)<sym> = 0xed0af8071d90d121;

    // 0x142c15e36: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4152;

    // 0x142c15f42: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4458;

    // 0x142c15f80: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4533;

    // 0x142c15f8e: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t377;
    *(uint8_t*)0x7fff001fed26 = t378;
    *(uint8_t*)0x7fff001fed25 = t379;
    *(uint8_t*)0x7fff001fed24 = t380;
    *(uint8_t*)0x7fff001fed23 = t381;
    *(uint8_t*)0x7fff001fed22 = t382;
    *(uint8_t*)0x7fff001fed21 = t383;
    *(uint64_t*)0x7fff001fed20 = v4562;

    // 0x142c15fb9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbdb3c15a34b8cf63;

    // 0x142c15fbc: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142c15fcc: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbdb3c15a34b8cf64;

    // 0x142c160d9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4937;

    // 0x142c161c4: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t384;
    *(uint8_t*)0x7fff001fed56 = t385;
    *(uint8_t*)0x7fff001fed55 = t386;
    *(uint8_t*)0x7fff001fed54 = t387;
    *(uint8_t*)0x7fff001fed53 = t388;
    *(uint8_t*)0x7fff001fed52 = t389;
    *(uint8_t*)0x7fff001fed51 = t390;
    *(uint64_t*)0x7fff001fed50 = v4986;

    // 0x142c16229: movzx ecx, dil
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x142c16230: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5324;

    // 0x142c1623e: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t393;
    *(uint8_t*)0x7fff001fed3e = t394;
    *(uint8_t*)0x7fff001fed3d = t395;
    *(uint8_t*)0x7fff001fed3c = t396;
    *(uint8_t*)0x7fff001fed3b = t397;
    *(uint8_t*)0x7fff001fed3a = t398;
    *(uint8_t*)0x7fff001fed39 = t399;
    *(uint64_t*)0x7fff001fed38 = v5353;

    // 0x142c1632c: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5621;

    // 0x142c16377: cmp r14, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x142c1639a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5730;

    // 0x142c163db: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t401;
    *(uint8_t*)0x7fff001fed46 = t402;
    *(uint8_t*)0x7fff001fed45 = t403;
    *(uint8_t*)0x7fff001fed44 = t404;
    *(uint8_t*)0x7fff001fed43 = t405;
    *(uint8_t*)0x7fff001fed42 = t406;
    *(uint8_t*)0x7fff001fed41 = t407;
    *(uint64_t*)0x7fff001fed40 = v5805;

    // 0x142c1641f: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5749;

    // 0x142c16438: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x93;
    *(uint8_t*)0x7fff001fee0e = 0xd1;
    *(uint8_t*)0x7fff001fee0d = 0xeb;
    *(uint8_t*)0x7fff001fee0c = 0xbf;
    *(uint8_t*)0x7fff001fee0b = 0x1;
    *(uint8_t*)0x7fff001fee0a = 0xb9;
    *(uint8_t*)0x7fff001fee09 = 0x6d;
    *(uint64_t*)0x7fff001fee08 = v5952;

    // 0x142c16459: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x57;
    *(uint8_t*)0x7fff001fed66 = 0xde;
    *(uint8_t*)0x7fff001fed65 = 0x21;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x2d;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0x2d;
    *(uint64_t*)0x7fff001fed60 = v5982;

    // 0x142c16487: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6021;

    // 0x142c16502: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v6223;

    // 0x142c1652b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6152;

    // 0x142c16536: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6308;

    // 0x142c1654f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t408;
    *(uint8_t*)0x7fff001fee1e = t409;
    *(uint8_t*)0x7fff001fee1d = t410;
    *(uint8_t*)0x7fff001fee1c = t411;
    *(uint8_t*)0x7fff001fee1b = t412;
    *(uint8_t*)0x7fff001fee1a = t413;
    *(uint8_t*)0x7fff001fee19 = t414;
    *(uint64_t*)0x7fff001fee18 = v6343;

    // 0x142c16556: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5726;

    // 0x142c16561: or eax, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x142c16563: lea r10d, [r14 + rcx]
    *(bytes<0>*)<sym> = t415;

    // 0x142c16577: and edi, esi
    *(bytes<0>*)<sym> = t416;

    // 0x142c1658a: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t417;

    // 0x142c1658e: or r13d, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x142c16593: cmp eax, edi
    *(bytes<0>*)<sym> = t418;

    // 0x142c1659a: cmp r10d, edi
    *(bytes<0>*)<sym> = t418;

    // 0x142c165b8: mov qword ptr [rdi + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6498;

    // 0x142c165bc: add r8d, edx
    *(bytes<0>*)<sym> = t419;

    // 0x142c165c2: and edi, esi
    *(bytes<0>*)<sym> = t420;

    // 0x142c165c4: sub r8d, r13d
    *(bytes<0>*)<sym> = t421;

    // 0x142c165c7: sub r8d, eax
    *(bytes<0>*)<sym> = t422;

    // 0x142c165ca: and esi, r8d
    *(bytes<0>*)<sym> = t423;

    // 0x142c165ea: cmp r15d, edi
    *(bytes<0>*)<sym> = t424;

    // 0x142c165f1: add ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x142c165f3: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t426;

    // 0x142c16601: cmp esi, edi
    *(bytes<0>*)<sym> = t427;

    // 0x142c1660e: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = 0x93;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0xeb;
    *(uint8_t*)0x7fff001fee44 = 0xbf;
    *(uint8_t*)0x7fff001fee43 = 0x1;
    *(uint8_t*)0x7fff001fee42 = 0xb9;
    *(uint8_t*)0x7fff001fee41 = 0x6d;
    *(uint64_t*)0x7fff001fee40 = v6649;

    // 0x142c16611: mov qword ptr [rcx + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6154;

    // 0x142c16615: mov qword ptr [rcx + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6201;

    // 0x142c1661d: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6684;

    // 0x142c16625: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v6697;

    // 0x142c1662d: mov qword ptr [rcx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t428;
    *(uint8_t*)0x7fff001feece = t429;
    *(uint8_t*)0x7fff001feecd = t430;
    *(uint8_t*)0x7fff001feecc = t431;
    *(uint8_t*)0x7fff001feecb = t432;
    *(uint8_t*)0x7fff001feeca = t433;
    *(uint8_t*)0x7fff001feec9 = t434;
    *(uint64_t*)0x7fff001feec8 = v6710;

    // 0x142c1663a: add r13d, eax
    *(bytes<0>*)<sym> = t435;

    // 0x142c1663d: neg r13d
    *(bytes<0>*)<sym> = t436;

    // 0x142c16640: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t437;

    // 0x142c16667: movzx eax, r9b
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x142c166e0: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t440;
    *(uint8_t*)0x7fff001fef2e = t441;
    *(uint8_t*)0x7fff001fef2d = t442;
    *(uint8_t*)0x7fff001fef2c = t443;
    *(uint8_t*)0x7fff001fef2b = t444;
    *(uint8_t*)0x7fff001fef2a = t445;
    *(uint8_t*)0x7fff001fef29 = t446;
    *(uint64_t*)0x7fff001fef28 = v6943;

    // 0x142c1678e: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7132;

    // 0x142c167aa: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t447;
    *(uint8_t*)0x7fff001fef3e = t448;
    *(uint8_t*)0x7fff001fef3d = t449;
    *(uint8_t*)0x7fff001fef3c = t450;
    *(uint8_t*)0x7fff001fef3b = t451;
    *(uint8_t*)0x7fff001fef3a = t452;
    *(uint8_t*)0x7fff001fef39 = t453;
    *(uint64_t*)0x7fff001fef38 = v7167;

    // 0x142c167c6: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t454;
    *(uint8_t*)0x7fff001fef46 = t455;
    *(uint8_t*)0x7fff001fef45 = t456;
    *(uint8_t*)0x7fff001fef44 = t457;
    *(uint8_t*)0x7fff001fef43 = t458;
    *(uint8_t*)0x7fff001fef42 = t459;
    *(uint8_t*)0x7fff001fef41 = t460;
    *(uint64_t*)0x7fff001fef40 = v7202;

    // 0x142c167f8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xad;
    *(uint8_t*)0x7fff001fedfe = 0x1a;
    *(uint8_t*)0x7fff001fedfd = 0xe5;
    *(uint8_t*)0x7fff001fedfc = 0x3c;
    *(uint8_t*)0x7fff001fedfb = 0x42;
    *(uint8_t*)0x7fff001fedfa = 0xe6;
    *(uint8_t*)0x7fff001fedf9 = 0x79;
    *(uint64_t*)0x7fff001fedf8 = v7243;

    // 0x142c1682f: mov qword ptr [r11 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t461;
    *(uint8_t*)0x7fff001fef96 = t462;
    *(uint8_t*)0x7fff001fef95 = t463;
    *(uint8_t*)0x7fff001fef94 = t464;
    *(uint8_t*)0x7fff001fef93 = t465;
    *(uint8_t*)0x7fff001fef92 = t466;
    *(uint8_t*)0x7fff001fef91 = t467;
    *(uint64_t*)0x7fff001fef90 = v7330;

    // 0x142c1684e: mov qword ptr [r11 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t468;
    *(uint8_t*)0x7fff001fef9e = t469;
    *(uint8_t*)0x7fff001fef9d = t470;
    *(uint8_t*)0x7fff001fef9c = t471;
    *(uint8_t*)0x7fff001fef9b = t472;
    *(uint8_t*)0x7fff001fef9a = t473;
    *(uint8_t*)0x7fff001fef99 = t474;
    *(uint64_t*)0x7fff001fef98 = v7365;

    // 0x142c16887: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7442;

    // 0x142c1694b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7637;

    // 0x142c169b7: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7743;

    // 0x142c169ef: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7816;

    // 0x142c16a2e: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7897;

    // 0x142c16ab2: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8040;

    // 0x140424758: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x14042475d;

    // 0x140424765: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x140424769;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8169;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t475;
    *(uint8_t*)0x7fff001fefee = t476;
    *(uint8_t*)0x7fff001fefed = t477;
    *(uint8_t*)0x7fff001fefec = t478;
    *(uint8_t*)0x7fff001fefeb = t479;
    *(uint8_t*)0x7fff001fefea = t480;
    *(uint8_t*)0x7fff001fefe9 = t481;
    *(uint64_t*)0x7fff001fefe8 = v8177;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t482;
    *(uint8_t*)0x7fff001fefe6 = t483;
    *(uint8_t*)0x7fff001fefe5 = t484;
    *(uint8_t*)0x7fff001fefe4 = t485;
    *(uint8_t*)0x7fff001fefe3 = t486;
    *(uint8_t*)0x7fff001fefe2 = t487;
    *(uint8_t*)0x7fff001fefe1 = t488;
    *(uint64_t*)0x7fff001fefe0 = v8209;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t489;
    *(uint8_t*)0x7fff001fefde = t490;
    *(uint8_t*)0x7fff001fefdd = t491;
    *(uint8_t*)0x7fff001fefdc = t492;
    *(uint8_t*)0x7fff001fefdb = t493;
    *(uint8_t*)0x7fff001fefda = t494;
    *(uint8_t*)0x7fff001fefd9 = t495;
    *(uint64_t*)0x7fff001fefd8 = v8207;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x108bda169a4bae32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x108bda169a4bae34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;
```
