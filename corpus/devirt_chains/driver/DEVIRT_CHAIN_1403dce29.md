# Devirtualized pseudocode — chain driver_1403dce29

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dce29` |
| seed | `0xd64639ccd236879b` |
| insns_emulated | `3769` |
| expected_insns | `1163` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xabb62931f5bc678a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1116 |
| raw mem_writes | 6343 |
| stmts after lifting | 2509 |
| constant-only writes before fold | 1163 |
| constant-only writes after fold  | 1163 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x220bf95ae773a680
   rcx = 0x742683aaec27a396
   rdx = 0xabb62931f5bc53e0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xabb62931f5bc678c
```

## CSE common sub-expressions

```
    t1 = (v2938 * v2818)
    t2 = (v3265 * v3063)
    t3 = (v3271 & v2940)
    t4 = (v3273 + v3273)
    t5 = (v3267 + v2940)
    t6 = (v3288 - v3280)
    t7 = (v2940 >> 0x22)
    t8 = (v3267 >> 0x22)
    t9 = zext<?>(v3331)
   t10 = (v3320 & v3339)
   t11 = (v3290 & v3339)
   t12 = (v3322 >> 0x23)
   t13 = (v3311 >> 0x23)
   t14 = zext<?>(v3377)
   t15 = (v3292 & v3339)
   t16 = zext<?>(v3412)
   t17 = (v3432 << 0x23)
   t18 = (v3434 | v3386)
   t19 = (v3448 - v2983)
   t20 = (v3594 - v3596)
   t21 = (v3960 & v3925)
   t22 = (v3995 >> 0x22)
   t23 = concat(extract<63:8>(v3341), 0x0)
   t24 = zext<?>(v4214)
   t25 = (v4489 & v4097)
   t26 = zext<?>(v4521)
   t27 = zext<?>(v4538)
   t28 = (v4547 << 0x23)
   t29 = (v4555 | v4504)
   t30 = (v4571 ^ v4569)
   t31 = (v4573 * v4569)
   t32 = (v4584 >> 0x3c)
   t33 = (v4593 >> 0x20)
   t34 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t35 = (v4602 ^ v4580)
   t36 = (v4618 ^ v4616)
   t37 = (v4620 * v4616)
   t38 = (v4631 >> 0x3c)
   t39 = (v4640 >> 0x20)
   t40 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
   t41 = (v4609 * v4569)
   t42 = (v4649 ^ v4627)
   t43 = (v4660 * v4616)
   t44 = (v4656 ^ v4667)
   t45 = concat(0x0, ((v4693 == 1) ? 0x1 : 0x0))
   t46 = (v4699 ^ v4697)
   t47 = (v4701 * v4697)
   t48 = (v4712 >> 0x3c)
   t49 = (v4721 >> 0x20)
   t50 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t51 = (v4730 ^ v4708)
   t52 = (v4737 * v4697)
   t53 = zext<?>(v4748)
   t54 = (v4744 ^ v4667)
   t55 = concat(0x0, ((v4778 == 1) ? 0x1 : 0x0))
   t56 = (v4784 ^ v4782)
   t57 = (v4797 * v4782)
   t58 = (v4808 >> 0x3c)
   t59 = (v4817 >> 0x20)
   t60 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
   t61 = (v4826 ^ v4804)
   t62 = (v4833 * v4782)
   t63 = (v4840 ^ v4667)
   t64 = concat(0x0, ((v4859 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4865)
   t66 = zext<?>(v4873)
   t67 = (v3894 * v4874)
   t68 = (v4912 + v4920)
   t69 = (v4994 - v4996)
   t70 = (v4986 + v4998)
   t71 = (v4996 + v5014)
   t72 = (v4998 - v5014)
   t73 = (v5045 + v5026)
   t74 = (v5063 + v5026)
   t75 = (v5018 + v5078)
   t76 = (v5070 - v5078)
   t77 = (v5098 + v5090)
   t78 = (v5135 ^ v5131)
   t79 = (v5137 * v5131)
   t80 = (v5148 >> 0x3c)
   t81 = (v5157 >> 0x20)
   t82 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t83 = (v5175 ^ v5173)
   t84 = (v5179 * v5173)
   t85 = (v5190 >> 0x3c)
   t86 = (v5199 >> 0x20)
   t87 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
   t88 = (v5166 ^ v5144)
   t89 = (v5215 * v5131)
   t90 = (v5208 ^ v5186)
   t91 = (v5226 * v5173)
   t92 = (v5222 ^ v5233)
   t93 = (v5244 + v5237)
   t94 = (v5256 ^ v5254)
   t95 = (v5258 * v5254)
   t96 = (v5269 >> 0x3c)
   t97 = (v5278 >> 0x20)
   t98 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t99 = (v5287 ^ v5265)
  t100 = (v5294 * v5254)
  t101 = (v5301 ^ v5233)
  t102 = (v5312 ^ v5305)
  t103 = (v5323 ^ v5321)
  t104 = (v5325 * v5321)
  t105 = (v5336 >> 0x3c)
  t106 = (v5345 >> 0x20)
  t107 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
  t108 = (v5354 ^ v5332)
  t109 = (v5361 * v5321)
  t110 = (v5368 ^ v5233)
  t111 = (v5379 ^ v5372)
  t112 = (v5381 | v5314)
  t113 = concat(0x0, ((v5400 == 1) ? 0x1 : 0x0))
  t114 = (v5406 ^ v5404)
  t115 = (v5408 * v5404)
  t116 = (v5419 >> 0x3c)
  t117 = (v5428 >> 0x20)
  t118 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
  t119 = (v5437 ^ v5415)
  t120 = (v5444 * v5404)
  t121 = (v5451 ^ v5233)
  t122 = concat(0x0, ((v5477 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5481)
  t124 = (v5482 * v5246)
  t125 = (v5497 ^ v5493)
  t126 = (v5499 * v5493)
  t127 = (v5510 >> 0x3c)
  t128 = (v5519 >> 0x20)
  t129 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
  t130 = (v5528 ^ v5506)
  t131 = (v5544 ^ v5542)
  t132 = (v5546 * v5542)
  t133 = (v5557 >> 0x3c)
  t134 = (v5566 >> 0x20)
  t135 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
  t136 = (v5535 * v5493)
  t137 = (v5575 ^ v5553)
  t138 = (v5586 * v5542)
  t139 = (v5593 ^ v5582)
  t140 = (v5606 ^ v5604)
  t141 = (v5608 * v5604)
  t142 = (v5619 >> 0x3c)
  t143 = (v5628 >> 0x20)
  t144 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
  t145 = (v5644 ^ v5597)
  t146 = (v5637 ^ v5615)
  t147 = (v5653 * v5604)
  t148 = (v5660 ^ v5582)
  t149 = (v5671 ^ v5664)
  t150 = (v5673 | v5646)
  t151 = (v5689 ^ v5687)
  t152 = (v5693 * v5687)
  t153 = (v5704 >> 0x3c)
  t154 = (v5713 >> 0x20)
  t155 = (v5715 >> (zext<64>(extract<7:0>(v5706)) & 0x3f))
  t156 = (v5722 ^ v5700)
  t157 = (v5729 * v5687)
  t158 = (v5736 ^ v5582)
  t159 = (v5747 ^ v5740)
  t160 = (v5791 - v5489)
  t161 = (v5793 + 0xbbf2d)
  t162 = (v5749 | v5680)
  t163 = concat(0x0, ((v5818 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v5828)
  t165 = (v5851 ^ v5849)
  t166 = (v5853 * v5849)
  t167 = (v5864 >> 0x3c)
  t168 = (v5873 >> 0x20)
  t169 = (v5875 >> (zext<64>(extract<7:0>(v5866)) & 0x3f))
  t170 = (v5882 ^ v5860)
  t171 = (v5889 * v5849)
  t172 = (v5896 ^ v5582)
  t173 = (v5809 + v5489)
  t174 = (v5900 - v5907)
  t175 = (v5923 + v5915)
  t176 = (v5925 * v5836)
  t177 = (v5933 + v5907)
  t178 = (v5947 ^ v5945)
  t179 = (v5949 * v5945)
  t180 = (v5960 >> 0x3c)
  t181 = (v5969 >> 0x20)
  t182 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
  t183 = (v5987 ^ v5985)
  t184 = (v5989 * v5985)
  t185 = (v6000 >> 0x3c)
  t186 = (v6009 >> 0x20)
  t187 = (v6011 >> (zext<64>(extract<7:0>(v6002)) & 0x3f))
  t188 = (v5978 ^ v5956)
  t189 = (v6025 * v5945)
  t190 = (v6018 ^ v5996)
  t191 = (v6036 * v5985)
  t192 = (v6043 ^ v6032)
  t193 = (v6054 ^ v6047)
  t194 = (v6065 ^ v6063)
  t195 = (v6067 * v6063)
  t196 = (v6078 >> 0x3c)
  t197 = (v6087 >> 0x20)
  t198 = (v6089 >> (zext<64>(extract<7:0>(v6080)) & 0x3f))
  t199 = (v6096 ^ v6074)
  t200 = (v6103 * v6063)
  t201 = (v6110 ^ v6032)
  t202 = (v6121 ^ v6114)
  t203 = (v6132 ^ v6130)
  t204 = (v6134 * v6130)
  t205 = (v6145 >> 0x3c)
  t206 = (v6154 >> 0x20)
  t207 = (v6156 >> (zext<64>(extract<7:0>(v6147)) & 0x3f))
  t208 = (v6123 | v6056)
  t209 = (v6163 ^ v6141)
  t210 = (v6177 * v6130)
  t211 = (v6184 ^ v6032)
  t212 = (v6195 ^ v6188)
  t213 = (v6215 - v5937)
  t214 = (v6197 | v6170)
  t215 = concat(0x0, ((v6247 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v6253)
  t217 = (v6276 ^ v6274)
  t218 = (v6278 * v6274)
  t219 = (v6289 >> 0x3c)
  t220 = (v6298 >> 0x20)
  t221 = (v6300 >> (zext<64>(extract<7:0>(v6291)) & 0x3f))
  t222 = (v6307 ^ v6285)
  t223 = (v6314 * v6274)
  t224 = (v6321 ^ v6032)
  t225 = (v6343 - v5937)
  t226 = (v6345 - v6238)
  t227 = (v6361 + v6353)
  t228 = (v6373 ^ v6371)
  t229 = (v6375 * v6371)
  t230 = (v6386 >> 0x3c)
  t231 = (v6395 >> 0x20)
  t232 = (v6397 >> (zext<64>(extract<7:0>(v6388)) & 0x3f))
  t233 = (v6404 ^ v6382)
  t234 = (v6411 * v6371)
  t235 = (v6418 ^ v4667)
  t236 = (v6363 * v6261)
  t237 = (v5937 + v6238)
  t238 = (v6475 + v6464)
  t239 = (v6485 - v6477)
  t240 = (v6520 - v6512)
  t241 = (v6530 + v6522)
  t242 = (v5937 + v2792)
  t243 = (v6540 + v6238)
  t244 = (v6548 + v6464)
  t245 = (v6572 + v6564)
  t246 = (v6758 | v5829)
  t247 = (v6751 - v6974)
  t248 = (v6976 + v6967)
  t249 = (v6984 * v6760)
  t250 = (v7026 + v6974)
  t251 = (v7005 ^ v7038)
  t252 = (v7040 - v7030)
  t253 = (v7061 - v7030)
  t254 = (v7063 - v7057)
  t255 = (v7098 - v7030)
  t256 = (v7100 - v7057)
  t257 = (v7057 + v7030)
  t258 = (v7124 * v7126)
  t259 = (v7108 - v7128)
  t260 = (v7071 - v7128)
  t261 = (v7116 + v7128)
  t262 = (v7132 + v7156)
  t263 = (v7211 ^ v7038)
  t264 = zext<?>(v7226)
  t265 = (v7219 - v7227)
  t266 = (v7229 * v7013)
  t267 = (v7237 + v7227)
  t268 = (v7304 - v7241)
  t269 = (v7315 + v7311)
  t270 = (v7331 | v7055)
  t271 = (v7340 - v7241)
  t272 = (v7342 * v7333)
  t273 = (v7241 + v7350)
  t274 = (v7323 - v7350)
  t275 = (v7375 + v7367)
  t276 = (v7393 ^ v7389)
  t277 = (v7395 * v7389)
  t278 = (v7406 >> 0x3c)
  t279 = (v7415 >> 0x20)
  t280 = (v7417 >> (zext<64>(extract<7:0>(v7408)) & 0x3f))
  t281 = (v7391 ^ v7439)
  t282 = (v7441 * v7439)
  t283 = (v7452 >> 0x3c)
  t284 = (v7461 >> 0x20)
  t285 = (v7463 >> (zext<64>(extract<7:0>(v7454)) & 0x3f))
  t286 = zext<?>(v7477)
  t287 = zext<?>(v7485)
  t288 = zext<?>(v7492)
  t289 = zext<?>(v7500)
  t290 = zext<?>(v7505)
  t291 = concat(extract<63:8>(v7513), (extract<7:0>(v7505) ^ 0x14))
  t292 = concat(extract<63:8>(v7513), ((extract<7:0>(v7505) ^ 0x14) + 0x5))
  t293 = zext<?>(v7530)
  t294 = zext<?>(v7535)
  t295 = concat(extract<63:8>(v7536), 0x0)
  t296 = concat(extract<63:8>(v7531), (((extract<7:0>(v7505) ^ 0x14) + 0x5) & 0x1f))
  t297 = concat(extract<63:8>(v7545), (((extract<7:0>(v7505) ^ 0x14) + 0x5) & 0x1f))
  t298 = concat(0x0, -(zext<?>(v7588)))
  t299 = concat(0x0, (-(zext<?>(v7588)) << 0x5))
  t300 = concat(extract<63:8>(v7506), (extract<7:0>(v7505) ^ 0x33))
  t301 = concat(extract<63:8>(v7506), ((extract<7:0>(v7505) ^ 0x33) + 0xc3))
  t302 = zext<?>(v7642)
  t303 = -(v7431)
  t304 = concat(0x0, ((v5818 == 0) ? 0x1 : 0x0))
  t305 = concat(0x0, (0x9e & ((v5818 == 0) ? 0x1 : 0x0)))
  t306 = zext<?>(v7973)
  t307 = (v7974 | v7333)
  t308 = (v7976 * v7964)
  t309 = (v8005 - v7983)
  t310 = (v7983 + v8013)
  t311 = (v8013 - v8054)
  t312 = (v8056 * v6760)
  t313 = (v8064 + v8054)
  t314 = (v8076 - v8068)
  t315 = (v8086 + v8068)
  t316 = (v8098 - v8090)
  t317 = (v8100 * v8108)
  t318 = (v8110 + v8090)
  t319 = (v8133 - v6325)
  t320 = (v8143 + v8135)
  t321 = (v8178 * v8160)
  t322 = (v8184 + v8180)
  t323 = (v8180 - v8194)
  t324 = (v8206 + v8198)
  t325 = (v8208 * v8108)
  t326 = (v8198 - v8216)
  t327 = (v8228 + v8220)
  t328 = (v8252 + v8244)
  t329 = (v8311 * v8313)
  t330 = (v8313 - v8319)
  t331 = (v8315 - v8319)
  t332 = (v8395 * v8397)
  t333 = (v8426 | v6760)
  t334 = (v8435 * v8437)
  t335 = (v8437 - v8443)
  t336 = (v8428 * v8445)
  t337 = (v8439 - v8443)
  t338 = (v8457 - v8453)
  t339 = (v8453 + v8443)
  t340 = (v8589 * v8591)
  t341 = (v8645 * v8654)
  t342 = (v8712 + v2792)
  t343 = (v8722 + v8714)
  t344 = (v8751 * v8160)
  t345 = (v8753 + v2944)
  t346 = (v8757 + v8194)
  t347 = (v8765 + v8216)
  t348 = (v8789 + v6586)
  t349 = (v8807 + v8805)
  t350 = (v8959 * v8957)
  t351 = (v8965 >> 0x20)
  t352 = (v8974 >> 0x3c)
  t353 = (v8967 >> (zext<64>(extract<7:0>(v8976)) & 0x3f))
  t354 = (v8983 ^ v8961)
  t355 = (v8990 * v8957)
  t356 = (v8997 ^ v8955)
  t357 = concat(extract<63:8>(v8895), vip_ctx_208)
  t358 = (v9012 * v9001)
  t359 = (v9018 ^ v8955)
  t360 = (v9020 ^ v9014)
  t361 = (v9034 * v9001)
  t362 = (v9040 - v9036)
  t363 = extract<63:56>(v2048)
  t364 = extract<55:48>(v2048)
  t365 = extract<47:40>(v2048)
  t366 = extract<39:32>(v2048)
  t367 = extract<31:24>(v2048)
  t368 = extract<23:16>(v2048)
  t369 = extract<15:8>(v2048)
  t370 = extract<63:56>(v2050)
  t371 = extract<55:48>(v2050)
  t372 = extract<47:40>(v2050)
  t373 = extract<39:32>(v2050)
  t374 = extract<31:24>(v2050)
  t375 = extract<23:16>(v2050)
  t376 = extract<15:8>(v2050)
  t377 = extract<63:56>(v2054)
  t378 = extract<55:48>(v2054)
  t379 = extract<47:40>(v2054)
  t380 = extract<39:32>(v2054)
  t381 = extract<31:24>(v2054)
  t382 = extract<23:16>(v2054)
  t383 = extract<15:8>(v2054)
  t384 = extract<63:56>(v2058)
  t385 = extract<55:48>(v2058)
  t386 = extract<47:40>(v2058)
  t387 = extract<39:32>(v2058)
  t388 = extract<31:24>(v2058)
  t389 = extract<23:16>(v2058)
  t390 = extract<15:8>(v2058)
  t391 = extract<63:56>(v2056)
  t392 = extract<55:48>(v2056)
  t393 = extract<47:40>(v2056)
  t394 = extract<39:32>(v2056)
  t395 = extract<31:24>(v2056)
  t396 = extract<23:16>(v2056)
  t397 = extract<15:8>(v2056)
  t398 = extract<63:56>(v2051)
  t399 = extract<55:48>(v2051)
  t400 = extract<47:40>(v2051)
  t401 = extract<39:32>(v2051)
  t402 = extract<31:24>(v2051)
  t403 = extract<23:16>(v2051)
  t404 = extract<15:8>(v2051)
  t405 = extract<63:56>(v2053)
  t406 = extract<55:48>(v2053)
  t407 = extract<47:40>(v2053)
  t408 = extract<39:32>(v2053)
  t409 = extract<31:24>(v2053)
  t410 = extract<23:16>(v2053)
  t411 = extract<15:8>(v2053)
  t412 = extract<63:56>(v2055)
  t413 = extract<55:48>(v2055)
  t414 = extract<47:40>(v2055)
  t415 = extract<39:32>(v2055)
  t416 = extract<31:24>(v2055)
  t417 = extract<23:16>(v2055)
  t418 = extract<15:8>(v2055)
  t419 = extract<63:56>(v2057)
  t420 = extract<55:48>(v2057)
  t421 = extract<47:40>(v2057)
  t422 = extract<39:32>(v2057)
  t423 = extract<31:24>(v2057)
  t424 = extract<23:16>(v2057)
  t425 = extract<15:8>(v2057)
  t426 = extract<63:56>(v2403)
  t427 = extract<55:48>(v2403)
  t428 = extract<47:40>(v2403)
  t429 = extract<39:32>(v2403)
  t430 = extract<31:24>(v2403)
  t431 = extract<23:16>(v2403)
  t432 = extract<15:8>(v2403)
  t433 = extract<63:56>(v2059)
  t434 = extract<55:48>(v2059)
  t435 = extract<47:40>(v2059)
  t436 = extract<39:32>(v2059)
  t437 = extract<31:24>(v2059)
  t438 = extract<23:16>(v2059)
  t439 = extract<15:8>(v2059)
  t440 = extract<63:56>(v2049)
  t441 = extract<55:48>(v2049)
  t442 = extract<47:40>(v2049)
  t443 = extract<39:32>(v2049)
  t444 = extract<31:24>(v2049)
  t445 = extract<23:16>(v2049)
  t446 = extract<15:8>(v2049)
  t447 = extract<63:56>(v2805)
  t448 = extract<55:48>(v2805)
  t449 = extract<47:40>(v2805)
  t450 = extract<39:32>(v2805)
  t451 = extract<31:24>(v2805)
  t452 = extract<23:16>(v2805)
  t453 = extract<15:8>(v2805)
  t454 = extract<63:56>(v2818)
  t455 = extract<55:48>(v2818)
  t456 = extract<47:40>(v2818)
  t457 = extract<39:32>(v2818)
  t458 = extract<31:24>(v2818)
  t459 = extract<23:16>(v2818)
  t460 = extract<15:8>(v2818)
  t461 = extract<63:56>(v2844)
  t462 = extract<55:48>(v2844)
  t463 = extract<47:40>(v2844)
  t464 = extract<39:32>(v2844)
  t465 = extract<31:24>(v2844)
  t466 = extract<23:16>(v2844)
  t467 = extract<15:8>(v2844)
  t468 = extract<63:56>(v2857)
  t469 = extract<55:48>(v2857)
  t470 = extract<47:40>(v2857)
  t471 = extract<39:32>(v2857)
  t472 = extract<31:24>(v2857)
  t473 = extract<23:16>(v2857)
  t474 = extract<15:8>(v2857)
  t475 = extract<63:56>(v2957)
  t476 = extract<55:48>(v2957)
  t477 = extract<47:40>(v2957)
  t478 = extract<39:32>(v2957)
  t479 = extract<31:24>(v2957)
  t480 = extract<23:16>(v2957)
  t481 = extract<15:8>(v2957)
  t482 = extract<63:56>(v2985)
  t483 = extract<55:48>(v2985)
  t484 = extract<47:40>(v2985)
  t485 = extract<39:32>(v2985)
  t486 = extract<31:24>(v2985)
  t487 = extract<23:16>(v2985)
  t488 = extract<15:8>(v2985)
  t489 = extract<63:56>(v3011)
  t490 = extract<55:48>(v3011)
  t491 = extract<47:40>(v3011)
  t492 = extract<39:32>(v3011)
  t493 = extract<31:24>(v3011)
  t494 = extract<23:16>(v3011)
  t495 = extract<15:8>(v3011)
  t496 = extract<63:56>(v3037)
  t497 = extract<55:48>(v3037)
  t498 = extract<47:40>(v3037)
  t499 = extract<39:32>(v3037)
  t500 = extract<31:24>(v3037)
  t501 = extract<23:16>(v3037)
  t502 = extract<15:8>(v3037)
  t503 = extract<63:56>(v3050)
  t504 = extract<55:48>(v3050)
  t505 = extract<47:40>(v3050)
  t506 = extract<39:32>(v3050)
  t507 = extract<31:24>(v3050)
  t508 = extract<23:16>(v3050)
  t509 = extract<15:8>(v3050)
  t510 = extract<63:56>(v3063)
  t511 = extract<55:48>(v3063)
  t512 = extract<47:40>(v3063)
  t513 = extract<39:32>(v3063)
  t514 = extract<31:24>(v3063)
  t515 = extract<23:16>(v3063)
  t516 = extract<15:8>(v3063)
  t517 = extract<63:56>(v2940)
  t518 = extract<55:48>(v2940)
  t519 = extract<47:40>(v2940)
  t520 = extract<39:32>(v2940)
  t521 = extract<31:24>(v2940)
  t522 = extract<23:16>(v2940)
  t523 = extract<15:8>(v2940)
  t524 = extract<63:56>(v3292)
  t525 = extract<55:48>(v3292)
  t526 = extract<47:40>(v3292)
  t527 = extract<39:32>(v3292)
  t528 = extract<31:24>(v3292)
  t529 = extract<23:16>(v3292)
  t530 = extract<15:8>(v3292)
  t531 = (extract<31:0>(v3324) & extract<31:0>(v3313))
  t532 = (v3348 - v3341)
  t533 = ((extract<31:0>(v3362) + extract<31:0>(v3355)) + zext<?>(v3371))
  t534 = extract<63:56>(v3386)
  t535 = extract<55:48>(v3386)
  t536 = extract<47:40>(v3386)
  t537 = extract<39:32>(v3386)
  t538 = extract<31:24>(v3386)
  t539 = extract<23:16>(v3386)
  t540 = extract<15:8>(v3386)
  t541 = (v3348 - v3386)
  t542 = (v3377 - (v3331 + zext<?>(v3406)))
  t543 = extract<63:56>(v3413)
  t544 = extract<55:48>(v3413)
  t545 = extract<47:40>(v3413)
  t546 = extract<39:32>(v3413)
  t547 = extract<31:24>(v3412)
  t548 = extract<23:16>(v3412)
  t549 = extract<15:8>(v3412)
  t550 = extract<63:56>(v3441)
  t551 = extract<55:48>(v3441)
  t552 = extract<47:40>(v3441)
  t553 = extract<39:32>(v3441)
  t554 = extract<31:24>(v3441)
  t555 = extract<23:16>(v3441)
  t556 = extract<15:8>(v3441)
  t557 = extract<63:56>(v3473)
  t558 = extract<55:48>(v3473)
  t559 = extract<47:40>(v3473)
  t560 = extract<39:32>(v3473)
  t561 = extract<31:24>(v3473)
  t562 = extract<23:16>(v3473)
  t563 = extract<15:8>(v3473)
  t564 = extract<63:56>(v3621)
  t565 = extract<55:48>(v3621)
  t566 = extract<47:40>(v3621)
  t567 = extract<39:32>(v3621)
  t568 = extract<31:24>(v3621)
  t569 = extract<23:16>(v3621)
  t570 = extract<15:8>(v3621)
  t571 = extract<63:56>(v3958)
  t572 = extract<55:48>(v3958)
  t573 = extract<47:40>(v3958)
  t574 = extract<39:32>(v3958)
  t575 = extract<31:24>(v3958)
  t576 = extract<23:16>(v3958)
  t577 = extract<15:8>(v3958)
  t578 = extract<31:0>(v4181)
  t579 = (v4504 - v3386)
  t580 = (v3412 + zext<?>(v4513))
  t581 = ((v4521 + 0xffffffff) + 0x1)
  t582 = (v4671 - v4678)
  t583 = (extract<31:0>(v4695) & 0xa559fc00)
  t584 = (v4756 - v4763)
  t585 = extract<63:56>(v4562)
  t586 = extract<55:48>(v4562)
  t587 = extract<47:40>(v4562)
  t588 = extract<39:32>(v4562)
  t589 = extract<31:24>(v4562)
  t590 = extract<23:16>(v4562)
  t591 = extract<15:8>(v4562)
  t592 = (v4844 - v4851)
  t593 = (extract<31:0>(v4863) & extract<31:0>(v4780))
  t594 = (v4865 & v4748)
  t595 = extract<63:56>(v4874)
  t596 = extract<55:48>(v4874)
  t597 = extract<47:40>(v4874)
  t598 = extract<39:32>(v4874)
  t599 = extract<31:24>(v4873)
  t600 = extract<23:16>(v4873)
  t601 = extract<15:8>(v4873)
  t602 = extract<63:56>(v5112)
  t603 = extract<55:48>(v5112)
  t604 = extract<47:40>(v5112)
  t605 = extract<39:32>(v5112)
  t606 = extract<31:24>(v5112)
  t607 = extract<23:16>(v5112)
  t608 = extract<15:8>(v5112)
  t609 = (v5455 - v5462)
  t610 = (extract<31:0>(v5479) & extract<31:0>(v5402))
  t611 = ((v5818 == 0) ? 0x1 : 0x0)
  t612 = (extract<31:0>(v5822) & 0x1)
  t613 = extract<63:56>(v5829)
  t614 = extract<55:48>(v5829)
  t615 = extract<47:40>(v5829)
  t616 = extract<39:32>(v5829)
  t617 = extract<31:24>(v5828)
  t618 = extract<23:16>(v5828)
  t619 = extract<15:8>(v5828)
  t620 = (extract<31:0>(v6251) & 0x1)
  t621 = extract<63:56>(v6254)
  t622 = extract<55:48>(v6254)
  t623 = extract<47:40>(v6254)
  t624 = extract<39:32>(v6254)
  t625 = extract<31:24>(v6253)
  t626 = extract<23:16>(v6253)
  t627 = extract<15:8>(v6253)
  t628 = extract<63:56>(v6325)
  t629 = extract<55:48>(v6325)
  t630 = extract<47:40>(v6325)
  t631 = extract<39:32>(v6325)
  t632 = extract<31:24>(v6325)
  t633 = extract<23:16>(v6325)
  t634 = extract<15:8>(v6325)
  t635 = extract<63:56>(v6422)
  t636 = extract<55:48>(v6422)
  t637 = extract<47:40>(v6422)
  t638 = extract<39:32>(v6422)
  t639 = extract<31:24>(v6422)
  t640 = extract<23:16>(v6422)
  t641 = extract<15:8>(v6422)
  t642 = extract<63:56>(v6586)
  t643 = extract<55:48>(v6586)
  t644 = extract<47:40>(v6586)
  t645 = extract<39:32>(v6586)
  t646 = extract<31:24>(v6586)
  t647 = extract<23:16>(v6586)
  t648 = extract<15:8>(v6586)
  t649 = extract<63:56>(v6760)
  t650 = extract<55:48>(v6760)
  t651 = extract<47:40>(v6760)
  t652 = extract<39:32>(v6760)
  t653 = extract<31:24>(v6760)
  t654 = extract<23:16>(v6760)
  t655 = extract<15:8>(v6760)
  t656 = extract<31:0>(v3037)
  t657 = extract<63:56>(v7333)
  t658 = extract<55:48>(v7333)
  t659 = extract<47:40>(v7333)
  t660 = extract<39:32>(v7333)
  t661 = extract<31:24>(v7333)
  t662 = extract<23:16>(v7333)
  t663 = extract<15:8>(v7333)
  t664 = (extract<31:0>(v7402) ^ extract<31:0>(v7424))
  t665 = (v7477 * 0x96756b6b)
  t666 = (extract<31:0>(v7490) ^ extract<31:0>(v7470))
  t667 = (v7492 * 0x2d6e499b)
  t668 = (v7500 ^ v7485)
  t669 = extract<31:0>(v7522)
  t670 = (((extract<7:0>(v7505) ^ 0x14) + 0x5) & 0x1f)
  t671 = extract<31:0>(v7609)
  t672 = extract<63:56>(v7656)
  t673 = extract<55:48>(v7656)
  t674 = extract<47:40>(v7656)
  t675 = extract<39:32>(v7656)
  t676 = extract<31:24>(v7656)
  t677 = extract<23:16>(v7656)
  t678 = extract<15:8>(v7656)
  t679 = extract<63:56>(v7771)
  t680 = extract<55:48>(v7771)
  t681 = extract<47:40>(v7771)
  t682 = extract<39:32>(v7771)
  t683 = extract<31:24>(v7771)
  t684 = extract<23:16>(v7771)
  t685 = extract<15:8>(v7771)
  t686 = extract<63:56>(v7192)
  t687 = extract<55:48>(v7192)
  t688 = extract<47:40>(v7192)
  t689 = extract<39:32>(v7192)
  t690 = extract<31:24>(v7192)
  t691 = extract<23:16>(v7192)
  t692 = extract<15:8>(v7192)
  t693 = extract<63:56>(v7878)
  t694 = extract<55:48>(v7878)
  t695 = extract<47:40>(v7878)
  t696 = extract<39:32>(v7878)
  t697 = extract<31:24>(v7878)
  t698 = extract<23:16>(v7878)
  t699 = extract<15:8>(v7878)
  t700 = (0x9e & ((v5818 == 0) ? 0x1 : 0x0))
  t701 = zext<?>(v7972)
  t702 = extract<63:56>(v8114)
  t703 = extract<55:48>(v8114)
  t704 = extract<47:40>(v8114)
  t705 = extract<39:32>(v8114)
  t706 = extract<31:24>(v8114)
  t707 = extract<23:16>(v8114)
  t708 = extract<15:8>(v8114)
  t709 = extract<63:56>(v8160)
  t710 = extract<55:48>(v8160)
  t711 = extract<47:40>(v8160)
  t712 = extract<39:32>(v8160)
  t713 = extract<63:56>(v8374)
  t714 = extract<55:48>(v8374)
  t715 = extract<47:40>(v8374)
  t716 = extract<39:32>(v8374)
  t717 = extract<31:24>(v8374)
  t718 = extract<23:16>(v8374)
  t719 = extract<15:8>(v8374)
  t720 = extract<63:56>(v8407)
  t721 = extract<55:48>(v8407)
  t722 = extract<47:40>(v8407)
  t723 = extract<39:32>(v8407)
  t724 = extract<31:24>(v8407)
  t725 = extract<23:16>(v8407)
  t726 = extract<15:8>(v8407)
  t727 = extract<63:56>(v8487)
  t728 = extract<55:48>(v8487)
  t729 = extract<47:40>(v8487)
  t730 = extract<39:32>(v8487)
  t731 = extract<31:24>(v8487)
  t732 = extract<23:16>(v8487)
  t733 = extract<15:8>(v8487)
  t734 = extract<63:56>(v8601)
  t735 = extract<55:48>(v8601)
  t736 = extract<47:40>(v8601)
  t737 = extract<39:32>(v8601)
  t738 = extract<31:24>(v8601)
  t739 = extract<23:16>(v8601)
  t740 = extract<15:8>(v8601)
  t741 = extract<63:56>(v8666)
  t742 = extract<55:48>(v8666)
  t743 = extract<47:40>(v8666)
  t744 = extract<39:32>(v8666)
  t745 = extract<31:24>(v8666)
  t746 = extract<23:16>(v8666)
  t747 = extract<15:8>(v8666)
  t748 = extract<63:56>(v8693)
  t749 = extract<55:48>(v8693)
  t750 = extract<47:40>(v8693)
  t751 = extract<39:32>(v8693)
  t752 = extract<31:24>(v8693)
  t753 = extract<23:16>(v8693)
  t754 = extract<15:8>(v8693)
  t755 = extract<63:56>(v8732)
  t756 = extract<55:48>(v8732)
  t757 = extract<47:40>(v8732)
  t758 = extract<39:32>(v8732)
  t759 = extract<31:24>(v8732)
  t760 = extract<23:16>(v8732)
  t761 = extract<15:8>(v8732)
  t762 = extract<63:56>(v8865)
  t763 = extract<55:48>(v8865)
  t764 = extract<47:40>(v8865)
  t765 = extract<39:32>(v8865)
  t766 = extract<31:24>(v8865)
  t767 = extract<23:16>(v8865)
  t768 = extract<15:8>(v8865)
  t769 = extract<63:56>(v8895)
  t770 = extract<55:48>(v8895)
  t771 = extract<47:40>(v8895)
  t772 = extract<39:32>(v8895)
  t773 = extract<31:24>(v8895)
  t774 = extract<23:16>(v8895)
  t775 = extract<15:8>(v8895)
  t776 = extract<7:0>(v9036)
  t777 = (0x2 * extract<7:0>(v9036))
  t778 = (0x3 * extract<7:0>(v9036))
  t779 = (0x4 * extract<7:0>(v9036))
  t780 = (0x5 * extract<7:0>(v9036))
  t781 = (0x6 * extract<7:0>(v9036))
  t782 = (0x7 * extract<7:0>(v9036))
  t783 = (0x8 * extract<7:0>(v9036))
  t784 = (0x9 * extract<7:0>(v9036))
  t785 = (0xa * extract<7:0>(v9036))
  t786 = (0xb * extract<7:0>(v9036))
  t787 = (0xc * extract<7:0>(v9036))
  t788 = (0xd * extract<7:0>(v9036))
  t789 = (0xe * extract<7:0>(v9036))
  t790 = (0xf * extract<7:0>(v9036))
  t791 = (0x10 * extract<7:0>(v9036))
  t792 = (0x11 * extract<7:0>(v9036))
  t793 = (0x12 * extract<7:0>(v9036))
  t794 = (0x13 * extract<7:0>(v9036))
  t795 = (0x14 * extract<7:0>(v9036))
  t796 = (0x15 * extract<7:0>(v9036))
  t797 = (0x16 * extract<7:0>(v9036))
  t798 = (0x17 * extract<7:0>(v9036))
  t799 = (0x18 * extract<7:0>(v9036))
  t800 = (0x19 * extract<7:0>(v9036))
  t801 = (0x1a * extract<7:0>(v9036))
  t802 = (0x1b * extract<7:0>(v9036))
  t803 = (0x1c * extract<7:0>(v9036))
  t804 = (0x1d * extract<7:0>(v9036))
  t805 = (0x1e * extract<7:0>(v9036))
  t806 = (0x1f * extract<7:0>(v9036))
  t807 = (0x20 * extract<7:0>(v9036))
  t808 = (0x21 * extract<7:0>(v9036))
  t809 = (0x22 * extract<7:0>(v9036))
  t810 = (0x23 * extract<7:0>(v9036))
  t811 = (0x24 * extract<7:0>(v9036))
  t812 = (0x25 * extract<7:0>(v9036))
  t813 = (0x26 * extract<7:0>(v9036))
  t814 = (0x27 * extract<7:0>(v9036))
  t815 = (0x28 * extract<7:0>(v9036))
  t816 = (0x29 * extract<7:0>(v9036))
  t817 = (0x2a * extract<7:0>(v9036))
  t818 = (0x2b * extract<7:0>(v9036))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14214038b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ff2d60: mov rbp, rsp
    rbp = v2770;

    // 0x141ff2d6a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ff2d75: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ff2d7e: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141ff2d93: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141ff2d9f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141ff2dab: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141ff2db3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141ff2de3: mov rdx, rsi
    rdx = v2870;

    // 0x141ff2de6: mov rdi, rsi
    rdi = v2870;

    // 0x141ff2e0a: imul r9, r8
    r9 = t1;

    // 0x141ff2e0e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141ff2e1d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141ff2e2c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141ff2e38: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141ff2e40: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141ff2e5e: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141ff2e7c: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141ff2e8b: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141ff2e9a: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x141ff2ed8: mov rax, r10
    rax = v2872;

    // 0x141ff2ee3: mov r10, r8
    r10 = v3140;

    // 0x141ff2eea: mov r8, r13
    r8 = v2902;

    // 0x141ff2eed: mov rbx, rdi
    rbx = v2906;

    // 0x141ff2ef7: mov rsi, r8
    rsi = v3170;

    // 0x141ff2f0a: imul rdi, r10
    rdi = v3190;

    // 0x141ff2f38: add rdx, r10
    rdx = v3245;

    // 0x141ff2f45: imul r10, r11
    r10 = t2;

    // 0x141ff2f49: mov rsi, r10
    rsi = v3267;

    // 0x141ff2f4c: and rsi, r9
    rsi = t3;

    // 0x141ff2f4f: add rsi, rsi
    rsi = t4;

    // 0x141ff2f52: lea rax, [r10 + r9]
    rax = t5;

    // 0x141ff2f56: mov r11, rax
    r11 = v3288;

    // 0x141ff2f59: sub rax, rsi
    rax = t6;

    // 0x141ff2f60: mov rdi, r9
    rdi = v2940;

    // 0x141ff2f63: shr r9, 0x22
    r9 = t7;

    // 0x141ff2f67: mov rbx, r10
    rbx = v3267;

    // 0x141ff2f6a: mov r14, r10
    r14 = v3267;

    // 0x141ff2f6d: shr r10, 0x22
    r10 = t8;

    // 0x141ff2f71: and r10d, r9d
    r10 = t9;

    // 0x141ff2f7e: and rbx, rsi
    rbx = t10;

    // 0x141ff2f81: and r11, rsi
    r11 = t11;

    // 0x141ff2f84: shr r14, 0x23
    r14 = t12;

    // 0x141ff2f88: shr rdi, 0x23
    rdi = t13;

    // 0x141ff2f8f: adc edi, r14d
    rdi = t14;

    // 0x141ff2f92: and rax, rsi
    rax = t15;

    // 0x141ff2f9c: sbb edi, r10d
    rdi = t16;

    // 0x141ff2fa3: mov rsi, rdi
    rsi = v3413;

    // 0x141ff2fa6: shl rsi, 0x23
    rsi = t17;

    // 0x141ff2faa: or rsi, rax
    rsi = t18;

    // 0x141ff2fad: mov r9, rsi
    r9 = v3441;

    // 0x141ff2fb7: sub r9, rcx
    r9 = t19;

    // 0x141ff2fbe: add r9, rcx
    r9 = v2983;

    // 0x141ff2fd9: mov r10, qword ptr [rbp - 0x20]
    r10 = v2872;

    // 0x141ff2ff0: mov rax, qword ptr [rbp - 0x10]
    rax = v3140;

    // 0x141ff2ff4: imul rdx, rax
    rdx = v3515;

    // 0x141ff3018: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2906;

    // 0x141ff3026: add rcx, r9
    rcx = v3574;

    // 0x141ff3029: mov rdx, rsi
    rdx = v3441;

    // 0x141ff302c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2857;

    // 0x141ff3030: sub rdx, rsi
    rdx = t20;

    // 0x141ff303b: add rdx, rsi
    rdx = v3596;

    // 0x141ff3059: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2944;

    // 0x141ff3060: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2831;

    // 0x141ff306d: mov r9, rax
    r9 = v3523;

    // 0x141ff3070: imul r13, rax
    r13 = v3671;

    // 0x141ff308b: mov r8, qword ptr [rcx + r13]
    r8 = v3621;

    // 0x141ff30b9: imul r14, r9
    r14 = v3745;

    // 0x141ff3120: mov r15, r10
    r15 = v3496;

    // 0x141ff313d: imul rcx, rdx
    rcx = v3855;

    // 0x141ff3165: mov rcx, r12
    rcx = v3921;

    // 0x141ff3179: mov rdi, r8
    rdi = v3715;

    // 0x141ff317c: mov rax, r8
    rax = v3715;

    // 0x141ff317f: and rax, rdx
    rax = t21;

    // 0x141ff3185: mov r8, rax
    r8 = v3969;

    // 0x141ff3188: mov rcx, rdx
    rcx = v3970;

    // 0x141ff31a0: mov rax, rdi
    rax = v3958;

    // 0x141ff31a7: shr rax, 0x22
    rax = t22;

    // 0x141ff31ae: mov r9, rax
    r9 = v4015;

    // 0x141ff31b1: mov r10, rdx
    r10 = v4016;

    // 0x141ff31b8: mov rax, rdi
    rax = v3958;

    // 0x141ff31c5: add rax, r9
    rax = v4020;

    // 0x141ff31d4: add rax, r8
    rax = v3974;

    // 0x141ff31da: mov rdi, rax
    rdi = v4079;

    // 0x141ff31f1: mov rcx, rax
    rcx = v4079;

    // 0x141ff31f4: mov r10, rax
    r10 = v4079;

    // 0x141ff3209: setne bl
    rbx = t23;

    // 0x141ff320e: sbb bl, 0
    rbx = t23;

    // 0x141ff3211: shl bl, 5
    rbx = t23;

    // 0x141ff3214: or bl, cl
    rbx = t23;

    // 0x141ff321f: mov r8, r10
    r8 = v4119;

    // 0x141ff3225: mov ecx, ebx
    rcx = t24;

    // 0x141ff322a: mov rax, r8
    rax = v4217;

    // 0x141ff3230: add rax, rax
    rax = v4226;

    // 0x141ff3237: mov r9, rcx
    r9 = v4241;

    // 0x141ff323a: sub rcx, rax
    rcx = v4241;

    // 0x141ff3242: mov rbx, r10
    rbx = v4119;

    // 0x141ff326d: mov rax, r8
    rax = v4217;

    // 0x141ff3280: mov rdx, rcx
    rdx = v4245;

    // 0x141ff3290: or rax, rdx
    rax = v4380;

    // 0x141ff3297: mov rdx, rax
    rdx = v4410;

    // 0x141ff32c0: add rax, rdx
    rax = v4451;

    // 0x141ff32c3: mov rcx, rax
    rcx = v4462;

    // 0x141ff32cc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3292;

    // 0x141ff32d0: sub rdi, rax
    rdi = v4487;

    // 0x141ff32d7: and rdi, rsi
    rdi = t25;

    // 0x141ff32de: mov r15, qword ptr [rbp - 0x38]
    r15 = v3413;

    // 0x141ff32e2: adc r15d, 0
    r15 = t26;

    // 0x141ff32ea: adc r15d, -1
    r15 = t27;

    // 0x141ff32ee: sub r15d, eax
    r15 = t27;

    // 0x141ff32f1: shl r15, 0x23
    r15 = t28;

    // 0x141ff32f5: or r15, rdi
    r15 = t29;

    // 0x141ff3302: mov rdx, r15
    rdx = v4562;

    // 0x141ff3305: xor rdx, rax
    rdx = t30;

    // 0x141ff3308: imul rdx, rax
    rdx = t31;

    // 0x141ff330c: mov rcx, rdx
    rcx = v4580;

    // 0x141ff330f: shr rcx, 0x3c
    rcx = t32;

    // 0x141ff3313: mov rdi, rdx
    rdi = v4580;

    // 0x141ff3316: shr rdi, 0x20
    rdi = t33;

    // 0x141ff331a: shr rdi, cl
    rdi = t34;

    // 0x141ff331d: xor rdi, rdx
    rdi = t35;

    // 0x141ff332a: mov r9, r15
    r9 = v4562;

    // 0x141ff332d: xor r9, r8
    r9 = t36;

    // 0x141ff3330: imul r9, r8
    r9 = t37;

    // 0x141ff3334: mov rcx, r9
    rcx = v4627;

    // 0x141ff3337: shr rcx, 0x3c
    rcx = t38;

    // 0x141ff333b: mov rdx, r9
    rdx = v4627;

    // 0x141ff333e: shr rdx, 0x20
    rdx = t39;

    // 0x141ff3342: shr rdx, cl
    rdx = t40;

    // 0x141ff3345: imul rdi, rax
    rdi = t41;

    // 0x141ff3349: xor rdx, r9
    rdx = t42;

    // 0x141ff334c: imul rdx, r8
    rdx = t43;

    // 0x141ff3350: xor rdi, rdx
    rdi = t44;

    // 0x141ff3362: sete al
    rax = t45;

    // 0x141ff336f: mov r8, r15
    r8 = v4562;

    // 0x141ff3372: xor r8, rdi
    r8 = t46;

    // 0x141ff3375: imul r8, rdi
    r8 = t47;

    // 0x141ff3379: mov rcx, r8
    rcx = v4708;

    // 0x141ff337c: shr rcx, 0x3c
    rcx = t48;

    // 0x141ff3380: mov r9, r8
    r9 = v4708;

    // 0x141ff3383: shr r9, 0x20
    r9 = t49;

    // 0x141ff3387: shr r9, cl
    r9 = t50;

    // 0x141ff338a: xor r9, r8
    r9 = t51;

    // 0x141ff338d: imul r9, rdi
    r9 = t52;

    // 0x141ff3391: and eax, dword ptr [rbp - 0xa0]
    rax = t53;

    // 0x141ff3397: xor r9, rdx
    r9 = t54;

    // 0x141ff33a9: sete dil
    rdi = t55;

    // 0x141ff33b7: mov r9, r15
    r9 = v4562;

    // 0x141ff33be: xor r9, r8
    r9 = t56;

    // 0x141ff33c1: imul r9, r8
    r9 = t57;

    // 0x141ff33c5: mov rcx, r9
    rcx = v4804;

    // 0x141ff33c8: shr rcx, 0x3c
    rcx = t58;

    // 0x141ff33cc: mov r10, r9
    r10 = v4804;

    // 0x141ff33cf: shr r10, 0x20
    r10 = t59;

    // 0x141ff33d3: shr r10, cl
    r10 = t60;

    // 0x141ff33d6: xor r10, r9
    r10 = t61;

    // 0x141ff33d9: imul r10, r8
    r10 = t62;

    // 0x141ff33dd: xor r10, rdx
    r10 = t63;

    // 0x141ff33f2: sete cl
    rcx = t64;

    // 0x141ff33f5: and ecx, edi
    rcx = t65;

    // 0x141ff33f7: and ecx, eax
    rcx = t66;

    // 0x141ff3400: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3902;

    // 0x141ff3414: imul r13, rcx
    r13 = t67;

    // 0x141ff3418: add rax, r13
    rax = t68;

    // 0x141ff3422: mov r12, qword ptr [rbp - 0x50]
    r12 = v2891;

    // 0x141ff342a: add r14, rax
    r14 = v4940;

    // 0x141ff343e: mov r13, qword ptr [rbp - 0x20]
    r13 = v2872;

    // 0x141ff3452: mov rax, qword ptr [rbp - 0x88]
    rax = v2944;

    // 0x141ff3459: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3958;

    // 0x141ff345d: sub rax, rsi
    rax = t69;

    // 0x141ff3460: add rcx, rax
    rcx = t70;

    // 0x141ff3463: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5006;

    // 0x141ff3468: add rsi, rcx
    rsi = t71;

    // 0x141ff346b: sub rax, rcx
    rax = t72;

    // 0x141ff3488: add rdi, rax
    rdi = t73;

    // 0x141ff3498: add rcx, rax
    rcx = t74;

    // 0x141ff349b: imul rdi, qword ptr [rbp - 0x30]
    rdi = v5053;

    // 0x141ff34a0: add rsi, rdi
    rsi = t75;

    // 0x141ff34a3: sub rcx, rdi
    rcx = t76;

    // 0x141ff34b0: add rax, rcx
    rax = t77;

    // 0x141ff34b7: add rax, rsi
    rax = v5082;

    // 0x141ff34cb: mov rax, qword ptr [rbp - 0x78]
    rax = v2857;

    // 0x141ff34cf: mov r9, rax
    r9 = v5133;

    // 0x141ff34d2: xor r9, rdi
    r9 = t78;

    // 0x141ff34d5: imul r9, rdi
    r9 = t79;

    // 0x141ff34d9: mov rcx, r9
    rcx = v5144;

    // 0x141ff34dc: shr rcx, 0x3c
    rcx = t80;

    // 0x141ff34e0: mov r8, r9
    r8 = v5144;

    // 0x141ff34e3: shr r8, 0x20
    r8 = t81;

    // 0x141ff34e7: shr r8, cl
    r8 = t82;

    // 0x141ff34f4: mov r11, rax
    r11 = v5133;

    // 0x141ff34f7: mov r14, rax
    r14 = v5133;

    // 0x141ff34fa: xor r11, r10
    r11 = t83;

    // 0x141ff34fd: imul r11, r10
    r11 = t84;

    // 0x141ff3501: mov rcx, r11
    rcx = v5186;

    // 0x141ff3504: shr rcx, 0x3c
    rcx = t85;

    // 0x141ff3508: mov rax, r11
    rax = v5186;

    // 0x141ff350b: shr rax, 0x20
    rax = t86;

    // 0x141ff350f: shr rax, cl
    rax = t87;

    // 0x141ff3512: xor r8, r9
    r8 = t88;

    // 0x141ff3515: imul r8, rdi
    r8 = t89;

    // 0x141ff3519: xor rax, r11
    rax = t90;

    // 0x141ff351c: imul rax, r10
    rax = t91;

    // 0x141ff3520: xor r8, rax
    r8 = t92;

    // 0x141ff352d: add rdi, r8
    rdi = t93;

    // 0x141ff353a: mov r9, r14
    r9 = v5177;

    // 0x141ff353d: xor r9, r8
    r9 = t94;

    // 0x141ff3540: imul r9, r8
    r9 = t95;

    // 0x141ff3544: mov rcx, r9
    rcx = v5265;

    // 0x141ff3547: shr rcx, 0x3c
    rcx = t96;

    // 0x141ff354b: mov r10, r9
    r10 = v5265;

    // 0x141ff354e: shr r10, 0x20
    r10 = t97;

    // 0x141ff3552: shr r10, cl
    r10 = t98;

    // 0x141ff3555: xor r10, r9
    r10 = t99;

    // 0x141ff3558: imul r10, r8
    r10 = t100;

    // 0x141ff355c: xor r10, rax
    r10 = t101;

    // 0x141ff3569: xor r8, r10
    r8 = t102;

    // 0x141ff3576: mov r10, r14
    r10 = v5177;

    // 0x141ff3579: xor r10, r9
    r10 = t103;

    // 0x141ff357c: imul r10, r9
    r10 = t104;

    // 0x141ff3580: mov rcx, r10
    rcx = v5332;

    // 0x141ff3583: shr rcx, 0x3c
    rcx = t105;

    // 0x141ff3587: mov r11, r10
    r11 = v5332;

    // 0x141ff358a: shr r11, 0x20
    r11 = t106;

    // 0x141ff358e: shr r11, cl
    r11 = t107;

    // 0x141ff3591: xor r11, r10
    r11 = t108;

    // 0x141ff3594: imul r11, r9
    r11 = t109;

    // 0x141ff3598: xor r11, rax
    r11 = t110;

    // 0x141ff35a5: xor rcx, r11
    rcx = t111;

    // 0x141ff35aa: or rcx, r8
    rcx = t112;

    // 0x141ff35ad: sete bl
    rbx = t113;

    // 0x141ff35ba: mov r9, r14
    r9 = v5177;

    // 0x141ff35bd: xor r9, r8
    r9 = t114;

    // 0x141ff35c0: imul r9, r8
    r9 = t115;

    // 0x141ff35c4: mov rcx, r9
    rcx = v5415;

    // 0x141ff35c7: shr rcx, 0x3c
    rcx = t116;

    // 0x141ff35cb: mov r10, r9
    r10 = v5415;

    // 0x141ff35ce: shr r10, 0x20
    r10 = t117;

    // 0x141ff35d2: shr r10, cl
    r10 = t118;

    // 0x141ff35d5: xor r10, r9
    r10 = t119;

    // 0x141ff35d8: imul r10, r8
    r10 = t120;

    // 0x141ff35dc: xor r10, rax
    r10 = t121;

    // 0x141ff35ee: sete al
    rax = t122;

    // 0x141ff35f1: and eax, ebx
    rax = t123;

    // 0x141ff35f3: imul rax, rdi
    rax = t124;

    // 0x141ff3601: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2844;

    // 0x141ff3608: mov r9, rsi
    r9 = v5495;

    // 0x141ff360b: xor r9, r8
    r9 = t125;

    // 0x141ff360e: imul r9, r8
    r9 = t126;

    // 0x141ff3612: mov rcx, r9
    rcx = v5506;

    // 0x141ff3615: shr rcx, 0x3c
    rcx = t127;

    // 0x141ff3619: mov rdi, r9
    rdi = v5506;

    // 0x141ff361c: shr rdi, 0x20
    rdi = t128;

    // 0x141ff3620: shr rdi, cl
    rdi = t129;

    // 0x141ff3623: xor rdi, r9
    rdi = t130;

    // 0x141ff3630: mov r11, rsi
    r11 = v5495;

    // 0x141ff3633: xor r11, r10
    r11 = t131;

    // 0x141ff3636: imul r11, r10
    r11 = t132;

    // 0x141ff363a: mov rcx, r11
    rcx = v5553;

    // 0x141ff363d: shr rcx, 0x3c
    rcx = t133;

    // 0x141ff3641: mov r9, r11
    r9 = v5553;

    // 0x141ff3644: shr r9, 0x20
    r9 = t134;

    // 0x141ff3648: shr r9, cl
    r9 = t135;

    // 0x141ff364b: imul rdi, r8
    rdi = t136;

    // 0x141ff364f: xor r9, r11
    r9 = t137;

    // 0x141ff3652: imul r9, r10
    r9 = t138;

    // 0x141ff3656: xor r9, rdi
    r9 = t139;

    // 0x141ff3663: mov r10, rsi
    r10 = v5495;

    // 0x141ff3666: xor r10, r8
    r10 = t140;

    // 0x141ff3669: imul r10, r8
    r10 = t141;

    // 0x141ff366d: mov rcx, r10
    rcx = v5615;

    // 0x141ff3670: shr rcx, 0x3c
    rcx = t142;

    // 0x141ff3674: mov r11, r10
    r11 = v5615;

    // 0x141ff3677: shr r11, 0x20
    r11 = t143;

    // 0x141ff367b: shr r11, cl
    r11 = t144;

    // 0x141ff3688: xor rcx, r9
    rcx = t145;

    // 0x141ff368b: xor r11, r10
    r11 = t146;

    // 0x141ff368e: imul r11, r8
    r11 = t147;

    // 0x141ff3692: xor r11, rdi
    r11 = t148;

    // 0x141ff369f: xor r9, r11
    r9 = t149;

    // 0x141ff36a2: or r9, rcx
    r9 = t150;

    // 0x141ff36af: mov r10, rsi
    r10 = v5495;

    // 0x141ff36b2: mov rbx, rsi
    rbx = v5495;

    // 0x141ff36b5: xor r10, r8
    r10 = t151;

    // 0x141ff36b8: imul r10, r8
    r10 = t152;

    // 0x141ff36bc: mov rcx, r10
    rcx = v5700;

    // 0x141ff36bf: shr rcx, 0x3c
    rcx = t153;

    // 0x141ff36c3: mov r11, r10
    r11 = v5700;

    // 0x141ff36c6: shr r11, 0x20
    r11 = t154;

    // 0x141ff36ca: shr r11, cl
    r11 = t155;

    // 0x141ff36cd: xor r11, r10
    r11 = t156;

    // 0x141ff36d0: imul r11, r8
    r11 = t157;

    // 0x141ff36d4: xor r11, rdi
    r11 = t158;

    // 0x141ff36e1: xor rcx, r11
    rcx = t159;

    // 0x141ff36f2: mov r10, qword ptr [rbp - 0x10]
    r10 = v3140;

    // 0x141ff3707: sub r8, rax
    r8 = t160;

    // 0x141ff370a: add r8, 0xbbf2d
    r8 = t161;

    // 0x141ff3711: imul r8, rsi
    r8 = v5801;

    // 0x141ff3715: or rcx, r9
    rcx = t162;

    // 0x141ff371d: sete cl
    rcx = t163;

    // 0x141ff3724: and ecx, r10d
    rcx = t164;

    // 0x141ff3727: mov rsi, rcx
    rsi = v5829;

    // 0x141ff3738: mov r10, rbx
    r10 = v5691;

    // 0x141ff373b: xor r10, r9
    r10 = t165;

    // 0x141ff373e: imul r10, r9
    r10 = t166;

    // 0x141ff3742: mov rcx, r10
    rcx = v5860;

    // 0x141ff3745: shr rcx, 0x3c
    rcx = t167;

    // 0x141ff3749: mov r11, r10
    r11 = v5860;

    // 0x141ff374c: shr r11, 0x20
    r11 = t168;

    // 0x141ff3750: shr r11, cl
    r11 = t169;

    // 0x141ff3753: xor r11, r10
    r11 = t170;

    // 0x141ff3756: imul r11, r9
    r11 = t171;

    // 0x141ff375a: xor r11, rdi
    r11 = t172;

    // 0x141ff375d: add r8, rax
    r8 = t173;

    // 0x141ff3760: sub r11, r8
    r11 = t174;

    // 0x141ff376d: add rax, r11
    rax = t175;

    // 0x141ff3770: imul rax, rsi
    rax = t176;

    // 0x141ff3774: add rax, r8
    rax = t177;

    // 0x141ff3781: mov r9, r14
    r9 = v5177;

    // 0x141ff3784: xor r9, r8
    r9 = t178;

    // 0x141ff3787: imul r9, r8
    r9 = t179;

    // 0x141ff378b: mov rcx, r9
    rcx = v5956;

    // 0x141ff378e: shr rcx, 0x3c
    rcx = t180;

    // 0x141ff3792: mov rdi, r9
    rdi = v5956;

    // 0x141ff3795: shr rdi, 0x20
    rdi = t181;

    // 0x141ff3799: shr rdi, cl
    rdi = t182;

    // 0x141ff37a6: mov r11, r14
    r11 = v5177;

    // 0x141ff37a9: xor r11, r10
    r11 = t183;

    // 0x141ff37ac: imul r11, r10
    r11 = t184;

    // 0x141ff37b0: mov rcx, r11
    rcx = v5996;

    // 0x141ff37b3: shr rcx, 0x3c
    rcx = t185;

    // 0x141ff37b7: mov rbx, r11
    rbx = v5996;

    // 0x141ff37ba: shr rbx, 0x20
    rbx = t186;

    // 0x141ff37be: shr rbx, cl
    rbx = t187;

    // 0x141ff37c1: xor rdi, r9
    rdi = t188;

    // 0x141ff37c4: imul rdi, r8
    rdi = t189;

    // 0x141ff37c8: xor rbx, r11
    rbx = t190;

    // 0x141ff37cb: imul rbx, r10
    rbx = t191;

    // 0x141ff37cf: xor rbx, rdi
    rbx = t192;

    // 0x141ff37dc: xor r8, rbx
    r8 = t193;

    // 0x141ff37e9: mov r10, r14
    r10 = v5177;

    // 0x141ff37ec: xor r10, r9
    r10 = t194;

    // 0x141ff37ef: imul r10, r9
    r10 = t195;

    // 0x141ff37f3: mov rcx, r10
    rcx = v6074;

    // 0x141ff37f6: shr rcx, 0x3c
    rcx = t196;

    // 0x141ff37fa: mov r11, r10
    r11 = v6074;

    // 0x141ff37fd: shr r11, 0x20
    r11 = t197;

    // 0x141ff3801: shr r11, cl
    r11 = t198;

    // 0x141ff3804: xor r11, r10
    r11 = t199;

    // 0x141ff3807: imul r11, r9
    r11 = t200;

    // 0x141ff380b: xor r11, rdi
    r11 = t201;

    // 0x141ff3818: xor r9, r11
    r9 = t202;

    // 0x141ff3825: mov r11, r14
    r11 = v5177;

    // 0x141ff3828: xor r11, r10
    r11 = t203;

    // 0x141ff382b: imul r11, r10
    r11 = t204;

    // 0x141ff382f: mov rcx, r11
    rcx = v6141;

    // 0x141ff3832: shr rcx, 0x3c
    rcx = t205;

    // 0x141ff3836: mov rbx, r11
    rbx = v6141;

    // 0x141ff3839: shr rbx, 0x20
    rbx = t206;

    // 0x141ff383d: shr rbx, cl
    rbx = t207;

    // 0x141ff3840: or r9, r8
    r9 = t208;

    // 0x141ff3843: xor rbx, r11
    rbx = t209;

    // 0x141ff3846: imul rbx, r10
    rbx = t210;

    // 0x141ff384a: xor rbx, rdi
    rbx = t211;

    // 0x141ff3857: xor rcx, rbx
    rcx = t212;

    // 0x141ff385a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3804;

    // 0x141ff386e: sub rbx, rax
    rbx = t213;

    // 0x141ff387c: imul rbx, r8
    rbx = v6217;

    // 0x141ff3880: or rcx, r9
    rcx = t214;

    // 0x141ff3888: sete cl
    rcx = t215;

    // 0x141ff388b: and ecx, esi
    rcx = t216;

    // 0x141ff388d: mov r11, rcx
    r11 = v6254;

    // 0x141ff389e: mov r9, r14
    r9 = v5177;

    // 0x141ff38a1: xor r9, r8
    r9 = t217;

    // 0x141ff38a4: imul r9, r8
    r9 = t218;

    // 0x141ff38a8: mov rcx, r9
    rcx = v6285;

    // 0x141ff38ab: shr rcx, 0x3c
    rcx = t219;

    // 0x141ff38af: mov rsi, r9
    rsi = v6285;

    // 0x141ff38b2: shr rsi, 0x20
    rsi = t220;

    // 0x141ff38b6: shr rsi, cl
    rsi = t221;

    // 0x141ff38b9: xor rsi, r9
    rsi = t222;

    // 0x141ff38bc: imul rsi, r8
    rsi = t223;

    // 0x141ff38c0: xor rsi, rdi
    rsi = t224;

    // 0x141ff38c7: mov rcx, rsi
    rcx = v6325;

    // 0x141ff38ca: sub rcx, rax
    rcx = t225;

    // 0x141ff38cd: sub rcx, rbx
    rcx = t226;

    // 0x141ff38da: add r8, rcx
    r8 = t227;

    // 0x141ff38e7: mov r10, r15
    r10 = v4562;

    // 0x141ff38ea: xor r10, r9
    r10 = t228;

    // 0x141ff38ed: imul r10, r9
    r10 = t229;

    // 0x141ff38f1: mov rcx, r10
    rcx = v6382;

    // 0x141ff38f4: shr rcx, 0x3c
    rcx = t230;

    // 0x141ff38f8: mov rsi, r10
    rsi = v6382;

    // 0x141ff38fb: shr rsi, 0x20
    rsi = t231;

    // 0x141ff38ff: shr rsi, cl
    rsi = t232;

    // 0x141ff3902: xor rsi, r10
    rsi = t233;

    // 0x141ff3905: imul rsi, r9
    rsi = t234;

    // 0x141ff3909: xor rsi, rdx
    rsi = t235;

    // 0x141ff390c: mov rdi, rsi
    rdi = v6422;

    // 0x141ff3916: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4874;

    // 0x141ff391a: mov rcx, r12
    rcx = v4948;

    // 0x141ff3923: imul r8, r11
    r8 = t236;

    // 0x141ff392a: lea rdx, [rax + rbx]
    rdx = t237;

    // 0x141ff392e: add rdx, r8
    rdx = t238;

    // 0x141ff393b: sub r9, rdx
    r9 = t239;

    // 0x141ff3949: add rdx, r9
    rdx = v6477;

    // 0x141ff394c: mov rcx, rdi
    rcx = v6429;

    // 0x141ff394f: sub rcx, rdx
    rcx = t240;

    // 0x141ff395c: add rdx, rcx
    rdx = t241;

    // 0x141ff395f: add rax, qword ptr [rbp - 0xc8]
    rax = t242;

    // 0x141ff3966: add rax, rbx
    rax = t243;

    // 0x141ff3969: add rax, r8
    rax = t244;

    // 0x141ff396c: add rax, r9
    rax = v6556;

    // 0x141ff3979: add rcx, rax
    rcx = t245;

    // 0x141ff3980: add rcx, rdx
    rcx = v6574;

    // 0x141ff398c: mov r8, qword ptr [rbp - 0x80]
    r8 = v2970;

    // 0x141ff3990: mov r9, r8
    r9 = v6607;

    // 0x141ff3996: mov r12, r8
    r12 = v6607;

    // 0x141ff39a7: mov r14, rcx
    r14 = v6634;

    // 0x141ff39b5: add r14, r15
    r14 = v6647;

    // 0x141ff39bf: mov r11, r13
    r11 = v6659;

    // 0x141ff39c6: add r11, r14
    r11 = v6651;

    // 0x141ff39e3: mov rax, r11
    rax = v6672;

    // 0x141ff39e9: mov rsi, r11
    rsi = v6672;

    // 0x141ff39ec: add r11, r10
    r11 = v6696;

    // 0x141ff39ef: add rax, rax
    rax = v6700;

    // 0x141ff39f2: mov rbx, r11
    rbx = v6709;

    // 0x141ff39f5: sub r11, rax
    r11 = v6709;

    // 0x141ff3a0b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5773;

    // 0x141ff3a0f: or rdi, qword ptr [rbp - 0x58]
    rdi = t246;

    // 0x141ff3a4a: mov r9, rdx
    r9 = v6689;

    // 0x141ff3a88: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2985;

    // 0x141ff3a8f: sub r11, rcx
    r11 = t247;

    // 0x141ff3a92: add r11, r9
    r11 = t248;

    // 0x141ff3a9f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2872;

    // 0x141ff3ab3: mov r9, rdi
    r9 = v6760;

    // 0x141ff3aba: imul r11, rdi
    r11 = t249;

    // 0x141ff3abe: add r11, rcx
    r11 = t250;

    // 0x141ff3ac1: mov r8, qword ptr [rbp - 0x128]
    r8 = v3011;

    // 0x141ff3ac8: xor r14, r8
    r14 = t251;

    // 0x141ff3acb: sub r14, r11
    r14 = t252;

    // 0x141ff3ace: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6225;

    // 0x141ff3ad5: imul r14, r13
    r14 = v7047;

    // 0x141ff3ad9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2805;

    // 0x141ff3add: sub rsi, r11
    rsi = t253;

    // 0x141ff3ae0: sub rsi, r14
    rsi = t254;

    // 0x141ff3af0: mov r15, qword ptr [rbp - 0x40]
    r15 = v2906;

    // 0x141ff3af7: mov rdx, rcx
    rdx = v7090;

    // 0x141ff3afa: sub rdx, r11
    rdx = t255;

    // 0x141ff3afd: sub rdx, r14
    rdx = t256;

    // 0x141ff3b00: add r14, r11
    r14 = t257;

    // 0x141ff3b03: mov rax, rsi
    rax = v7071;

    // 0x141ff3b06: mov r11, qword ptr [rbp - 0x10]
    r11 = v6254;

    // 0x141ff3b0a: imul rax, r11
    rax = t258;

    // 0x141ff3b0e: sub rdx, rax
    rdx = t259;

    // 0x141ff3b11: sub rsi, rax
    rsi = t260;

    // 0x141ff3b14: add r14, rax
    r14 = t261;

    // 0x141ff3b21: add rdx, r10
    rdx = t262;

    // 0x141ff3b24: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6495;

    // 0x141ff3b2c: sub rsi, rdx
    rsi = v7140;

    // 0x141ff3b2f: add r14, rdx
    r14 = v7148;

    // 0x141ff3b37: add r14, rsi
    r14 = v7180;

    // 0x141ff3b54: xor rax, r8
    rax = t263;

    // 0x141ff3b57: mov edx, dword ptr [rbp - 0xc0]
    rdx = t264;

    // 0x141ff3b5d: sub rax, rdx
    rax = t265;

    // 0x141ff3b60: imul rax, r9
    rax = t266;

    // 0x141ff3b64: add rax, rdx
    rax = t267;

    // 0x141ff3b84: mov rdx, rbx
    rdx = v6994;

    // 0x141ff3ba9: sub rcx, rax
    rcx = t268;

    // 0x141ff3bac: add rcx, rsi
    rcx = t269;

    // 0x141ff3baf: mov rbx, r11
    rbx = v7126;

    // 0x141ff3bb2: or rbx, r13
    rbx = t270;

    // 0x141ff3bb5: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2818;

    // 0x141ff3bbc: sub rdx, rax
    rdx = t271;

    // 0x141ff3bbf: imul rdx, rbx
    rdx = t272;

    // 0x141ff3bc7: lea rsi, [rax + rdx]
    rsi = t273;

    // 0x141ff3bcb: sub rcx, rdx
    rcx = t274;

    // 0x141ff3bd8: add r12, rcx
    r12 = t275;

    // 0x141ff3be9: mov r11, qword ptr [rbp - 0x38]
    r11 = v4562;

    // 0x141ff3bed: mov rax, r11
    rax = v7391;

    // 0x141ff3bf0: xor rax, rdx
    rax = t276;

    // 0x141ff3bf3: imul rax, rdx
    rax = t277;

    // 0x141ff3bf7: mov rcx, rax
    rcx = v7402;

    // 0x141ff3bfa: shr rcx, 0x3c
    rcx = t278;

    // 0x141ff3bfe: mov r8, rax
    r8 = v7402;

    // 0x141ff3c01: shr r8, 0x20
    r8 = t279;

    // 0x141ff3c05: shr r8, cl
    r8 = t280;

    // 0x141ff3c08: add r12, rsi
    r12 = v7365;

    // 0x141ff3c15: xor r11, rsi
    r11 = t281;

    // 0x141ff3c18: imul r11, rsi
    r11 = t282;

    // 0x141ff3c1c: mov rcx, r11
    rcx = v7448;

    // 0x141ff3c1f: shr rcx, 0x3c
    rcx = t283;

    // 0x141ff3c23: mov r9, r11
    r9 = v7448;

    // 0x141ff3c26: shr r9, 0x20
    r9 = t284;

    // 0x141ff3c2a: shr r9, cl
    r9 = t285;

    // 0x141ff3c2d: xor eax, r8d
    rax = t286;

    // 0x141ff3c30: imul eax, edx
    rax = t287;

    // 0x141ff3c33: mov rcx, r11
    rcx = v7448;

    // 0x141ff3c36: xor ecx, r9d
    rcx = t288;

    // 0x141ff3c39: imul ecx, esi
    rcx = t289;

    // 0x141ff3c3c: xor ecx, eax
    rcx = t290;

    // 0x141ff3c3e: mov eax, ecx
    rax = t290;

    // 0x141ff3c40: xor al, 0x14
    rax = t291;

    // 0x141ff3c42: add al, 5
    rax = t292;

    // 0x141ff3c44: mov r9d, eax
    r9 = t293;

    // 0x141ff3c47: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4121;

    // 0x141ff3c4e: lea esi, [rax + rdx]
    rsi = t294;

    // 0x141ff3c51: or al, dl
    rax = t292;

    // 0x141ff3c53: mov r8d, esi
    r8 = t294;

    // 0x141ff3c56: sub sil, al
    rsi = t295;

    // 0x141ff3c59: and r9b, 0x1f
    r9 = t296;

    // 0x141ff3c5d: and r8b, 0x1f
    r8 = t297;

    // 0x141ff3c67: and sil, 0x1f
    rsi = t295;

    // 0x141ff3c6e: sbb dl, 0
    rdx = t298;

    // 0x141ff3c71: shl dl, 5
    rdx = t299;

    // 0x141ff3c74: or dl, sil
    rdx = t299;

    // 0x141ff3c77: xor cl, 0x33
    rcx = t300;

    // 0x141ff3c7a: add cl, 0xc3
    rcx = t301;

    // 0x141ff3c7d: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4119;

    // 0x141ff3c84: mov r8, r11
    r8 = v7631;

    // 0x141ff3c8a: mov ecx, edx
    rcx = t302;

    // 0x141ff3c99: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4954;

    // 0x141ff3ca0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5112;

    // 0x141ff3cab: mov rax, r8
    rax = v7645;

    // 0x141ff3cb1: add rax, rax
    rax = v7671;

    // 0x141ff3cb8: mov rdx, rcx
    rdx = v7686;

    // 0x141ff3cbb: sub rcx, rax
    rcx = v7686;

    // 0x141ff3cbe: mov rax, r8
    rax = v7645;

    // 0x141ff3cf3: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x141ff3cfa: mov r8, qword ptr [rbp - 0x50]
    r8 = v6586;

    // 0x141ff3d09: or rax, rsi
    rax = v7746;

    // 0x141ff3d39: add rax, rdx
    rax = v7818;

    // 0x141ff3d4a: sub rcx, r12
    rcx = t303;

    // 0x141ff3d52: add rcx, r12
    rcx = v7431;

    // 0x141ff3d76: mov sil, byte ptr [rbp - 2]
    rsi = t304;

    // 0x141ff3d7a: or sil, dl
    rsi = t304;

    // 0x141ff3d82: and cl, sil
    rcx = t305;

    // 0x141ff3d92: mov r8, qword ptr [rbp - 0x60]
    r8 = v2831;

    // 0x141ff3d9d: movzx r14d, cl
    r14 = t306;

    // 0x141ff3da1: or r14, rbx
    r14 = t307;

    // 0x141ff3da4: imul r14, rdx
    r14 = t308;

    // 0x141ff3dd4: sub r9, r14
    r9 = t309;

    // 0x141ff3dd7: add r14, r12
    r14 = t310;

    // 0x141ff3dda: mov rax, qword ptr [rbp - 0x90]
    rax = v2844;

    // 0x141ff3de1: sub r12, rax
    r12 = t311;

    // 0x141ff3de4: imul r12, qword ptr [rbp - 0x28]
    r12 = t312;

    // 0x141ff3de9: add r12, rax
    r12 = t313;

    // 0x141ff3dec: mov rcx, r8
    rcx = v7960;

    // 0x141ff3def: sub rcx, r12
    rcx = t314;

    // 0x141ff3df2: imul rcx, r13
    rcx = v8078;

    // 0x141ff3df6: add rcx, r12
    rcx = t315;

    // 0x141ff3df9: mov rax, qword ptr [rbp - 0x68]
    rax = v3063;

    // 0x141ff3dfd: sub rax, rcx
    rax = t316;

    // 0x141ff3e00: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6254;

    // 0x141ff3e04: imul rax, rdx
    rax = t317;

    // 0x141ff3e08: add rax, rcx
    rax = t318;

    // 0x141ff3e0f: mov rax, qword ptr [rbp - 0xd8]
    rax = v6422;

    // 0x141ff3e16: sub rax, qword ptr [rbp - 0x30]
    rax = t319;

    // 0x141ff3e24: add r11, rax
    r11 = t320;

    // 0x141ff3e2a: or rdi, qword ptr [rbp - 0x58]
    rdi = v5829;

    // 0x141ff3e3c: imul rax, rdi
    rax = t321;

    // 0x141ff3e4a: add r15, rax
    r15 = t322;

    // 0x141ff3e4d: imul r15, r13
    r15 = v8186;

    // 0x141ff3e51: sub rax, r15
    rax = t323;

    // 0x141ff3e5e: add r13, rax
    r13 = t324;

    // 0x141ff3e61: imul r13, rdx
    r13 = t325;

    // 0x141ff3e65: sub rax, r13
    rax = t326;

    // 0x141ff3e72: add rbx, rax
    rbx = t327;

    // 0x141ff3e75: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6495;

    // 0x141ff3e7d: sub rax, rbx
    rax = v8220;

    // 0x141ff3e8a: add r12, rax
    r12 = t328;

    // 0x141ff3e8d: mov rax, qword ptr [rbp - 0x80]
    rax = v2970;

    // 0x141ff3e91: sub r10, rax
    r10 = v7295;

    // 0x141ff3e98: add r10, rax
    r10 = v8262;

    // 0x141ff3e9f: mov r8, qword ptr [rbp - 0x40]
    r8 = v8023;

    // 0x141ff3ea3: sub r8, r10
    r8 = v8295;

    // 0x141ff3ea6: mov rax, qword ptr [rbp - 0x18]
    rax = v6446;

    // 0x141ff3eb8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3441;

    // 0x141ff3ebf: imul rdi, rdx
    rdi = t329;

    // 0x141ff3ec3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8114;

    // 0x141ff3ec7: sub rdx, rcx
    rdx = t330;

    // 0x141ff3ece: sub rdi, rcx
    rdi = t331;

    // 0x141ff3ed1: sub rdi, rdx
    rdi = v8333;

    // 0x141ff3ee0: mov rcx, rax
    rcx = v8305;

    // 0x141ff3ee3: or rcx, rsi
    rcx = v8238;

    // 0x141ff3eea: add r14, r9
    r14 = v8046;

    // 0x141ff3eed: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2673;

    // 0x141ff3f02: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2857;

    // 0x141ff3f06: imul r9, rsi
    r9 = t332;

    // 0x141ff3f0e: add r9, rsi
    r9 = v8397;

    // 0x141ff3f18: mov rax, qword ptr [rbp - 0x70]
    rax = v7333;

    // 0x141ff3f1c: or rax, qword ptr [rbp - 0x28]
    rax = t333;

    // 0x141ff3f2a: mov r14, qword ptr [rbp - 0x150]
    r14 = v2957;

    // 0x141ff3f31: imul r9, r14
    r9 = t334;

    // 0x141ff3f35: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3050;

    // 0x141ff3f3c: sub r14, rsi
    r14 = t335;

    // 0x141ff3f3f: imul rax, r14
    rax = t336;

    // 0x141ff3f43: sub r9, rsi
    r9 = t337;

    // 0x141ff3f46: sub r9, rax
    r9 = t338;

    // 0x141ff3f49: add rax, rsi
    rax = t339;

    // 0x141ff3f4c: mov r14, rsi
    r14 = v8443;

    // 0x141ff3f53: add r9, rax
    r9 = v8473;

    // 0x141ff3f56: mov rsi, r10
    rsi = v8382;

    // 0x141ff3f60: add r8, qword ptr [rbp - 0x60]
    r8 = v8276;

    // 0x141ff3f6b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2998;

    // 0x141ff3f84: add r10, r9
    r10 = v8527;

    // 0x141ff3f98: mov r10, qword ptr [rbp - 0x158]
    r10 = v3024;

    // 0x141ff3fa7: add r9, r10
    r9 = v8560;

    // 0x141ff3fbb: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3037;

    // 0x141ff3fc2: imul r9, r10
    r9 = t340;

    // 0x141ff3fca: add r9, r10
    r9 = v8591;

    // 0x141ff3fd4: mov rax, qword ptr [rbp - 0x20]
    rax = v7908;

    // 0x141ff3fdb: mov r9, qword ptr [rbp - 0x140]
    r9 = v3774;

    // 0x141ff3fe2: or r9, rax
    r9 = v8622;

    // 0x141ff3fe5: or r9, qword ptr [rbp - 0x10]
    r9 = v6254;

    // 0x141ff3fe9: or r9, rcx
    r9 = v8638;

    // 0x141ff3fef: sub r14, rax
    r14 = v8481;

    // 0x141ff3ff2: imul r9, r14
    r9 = t341;

    // 0x141ff3ff6: add r9, rax
    r9 = v8662;

    // 0x141ff4000: add rdx, qword ptr [rbp - 0x68]
    rdx = v8114;

    // 0x141ff4004: add rdx, rdi
    rdx = v8685;

    // 0x141ff400e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6325;

    // 0x141ff4012: add rcx, qword ptr [rbp - 0xc8]
    rcx = t342;

    // 0x141ff4023: add rax, rcx
    rax = t343;

    // 0x141ff4026: add rax, r11
    rax = v8724;

    // 0x141ff403a: imul rax, qword ptr [rbp - 0x38]
    rax = t344;

    // 0x141ff403f: add rax, qword ptr [rbp - 0x88]
    rax = t345;

    // 0x141ff4046: add rax, r15
    rax = t346;

    // 0x141ff4049: add rax, r13
    rax = t347;

    // 0x141ff404c: add rax, rbx
    rax = v8773;

    // 0x141ff404f: add rax, r12
    rax = v8781;

    // 0x141ff4052: add rax, qword ptr [rbp - 0x50]
    rax = t348;

    // 0x141ff4056: mov rcx, rax
    rcx = v8797;

    // 0x141ff4063: add rax, rcx
    rax = t349;

    // 0x141ff4066: mov r12, rsi
    r12 = v8495;

    // 0x141ff4070: pop rbp
    rbp = v2057;

    // 0x14046b287: mov rsp, r12
    rsp = v8817;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7192;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7878;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8374;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8407;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8487;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8508;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8539;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8570;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8601;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8666;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8693;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400558f4: mov rax, rcx
    rax = v8845;

    // 0x1400558f7: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140055901: mov r9, rcx
    r9 = v8845;

    // 0x140055904: imul r9, r8
    r9 = t350;

    // 0x140055908: mov r10, r9
    r10 = v8961;

    // 0x14005590b: shr r10, 0x20
    r10 = t351;

    // 0x14005590f: mov rcx, r9
    rcx = v8961;

    // 0x140055912: shr rcx, 0x3c
    rcx = t352;

    // 0x140055916: shr r10, cl
    r10 = t353;

    // 0x140055919: xor r10, r9
    r10 = t354;

    // 0x14005591c: imul r10, r8
    r10 = t355;

    // 0x140055920: xor r10, rax
    r10 = t356;

    // 0x140055923: mov bl, byte ptr [rdx + 8]
    rbx = t357;

    // 0x140055926: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140055939: imul rdx, r10
    rdx = t358;

    // 0x140055947: xor rcx, rax
    rcx = t359;

    // 0x14005594a: xor rcx, rdx
    rcx = t360;

    // 0x140055957: imul rax, r10
    rax = t361;

    // 0x140055962: sub rdx, rax
    rdx = t362;

    // 0x140055965: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t363;
    *(uint8_t*)0x7fff001fee4e = t364;
    *(uint8_t*)0x7fff001fee4d = t365;
    *(uint8_t*)0x7fff001fee4c = t366;
    *(uint8_t*)0x7fff001fee4b = t367;
    *(uint8_t*)0x7fff001fee4a = t368;
    *(uint8_t*)0x7fff001fee49 = t369;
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
    *(uint8_t*)0x7fff001fee77 = t370;
    *(uint8_t*)0x7fff001fee76 = t371;
    *(uint8_t*)0x7fff001fee75 = t372;
    *(uint8_t*)0x7fff001fee74 = t373;
    *(uint8_t*)0x7fff001fee73 = t374;
    *(uint8_t*)0x7fff001fee72 = t375;
    *(uint8_t*)0x7fff001fee71 = t376;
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
    *(uint8_t*)0x7fff001fee97 = t377;
    *(uint8_t*)0x7fff001fee96 = t378;
    *(uint8_t*)0x7fff001fee95 = t379;
    *(uint8_t*)0x7fff001fee94 = t380;
    *(uint8_t*)0x7fff001fee93 = t381;
    *(uint8_t*)0x7fff001fee92 = t382;
    *(uint8_t*)0x7fff001fee91 = t383;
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
    *(uint8_t*)0x7fff001feecf = t384;
    *(uint8_t*)0x7fff001feece = t385;
    *(uint8_t*)0x7fff001feecd = t386;
    *(uint8_t*)0x7fff001feecc = t387;
    *(uint8_t*)0x7fff001feecb = t388;
    *(uint8_t*)0x7fff001feeca = t389;
    *(uint8_t*)0x7fff001feec9 = t390;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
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
    *(uint8_t*)0x7fff001fef2f = t398;
    *(uint8_t*)0x7fff001fef2e = t399;
    *(uint8_t*)0x7fff001fef2d = t400;
    *(uint8_t*)0x7fff001fef2c = t401;
    *(uint8_t*)0x7fff001fef2b = t402;
    *(uint8_t*)0x7fff001fef2a = t403;
    *(uint8_t*)0x7fff001fef29 = t404;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t405;
    *(uint8_t*)0x7fff001fef3e = t406;
    *(uint8_t*)0x7fff001fef3d = t407;
    *(uint8_t*)0x7fff001fef3c = t408;
    *(uint8_t*)0x7fff001fef3b = t409;
    *(uint8_t*)0x7fff001fef3a = t410;
    *(uint8_t*)0x7fff001fef39 = t411;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t412;
    *(uint8_t*)0x7fff001fef46 = t413;
    *(uint8_t*)0x7fff001fef45 = t414;
    *(uint8_t*)0x7fff001fef44 = t415;
    *(uint8_t*)0x7fff001fef43 = t416;
    *(uint8_t*)0x7fff001fef42 = t417;
    *(uint8_t*)0x7fff001fef41 = t418;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t419;
    *(uint8_t*)0x7fff001fef66 = t420;
    *(uint8_t*)0x7fff001fef65 = t421;
    *(uint8_t*)0x7fff001fef64 = t422;
    *(uint8_t*)0x7fff001fef63 = t423;
    *(uint8_t*)0x7fff001fef62 = t424;
    *(uint8_t*)0x7fff001fef61 = t425;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t426;
    *(uint8_t*)0x7fff001fef96 = t427;
    *(uint8_t*)0x7fff001fef95 = t428;
    *(uint8_t*)0x7fff001fef94 = t429;
    *(uint8_t*)0x7fff001fef93 = t430;
    *(uint8_t*)0x7fff001fef92 = t431;
    *(uint8_t*)0x7fff001fef91 = t432;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t433;
    *(uint8_t*)0x7fff001fef9e = t434;
    *(uint8_t*)0x7fff001fef9d = t435;
    *(uint8_t*)0x7fff001fef9c = t436;
    *(uint8_t*)0x7fff001fef9b = t437;
    *(uint8_t*)0x7fff001fef9a = t438;
    *(uint8_t*)0x7fff001fef99 = t439;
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
    *(uint8_t*)0x7fff001fefb7 = t440;
    *(uint8_t*)0x7fff001fefb6 = t441;
    *(uint8_t*)0x7fff001fefb5 = t442;
    *(uint8_t*)0x7fff001fefb4 = t443;
    *(uint8_t*)0x7fff001fefb3 = t444;
    *(uint8_t*)0x7fff001fefb2 = t445;
    *(uint8_t*)0x7fff001fefb1 = t446;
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

    // 0x1403dce40: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14214039c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421403ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ff2d5f: push rbp
    *(uint8_t*)0x7fff001fee37 = t419;
    *(uint8_t*)0x7fff001fee36 = t420;
    *(uint8_t*)0x7fff001fee35 = t421;
    *(uint8_t*)0x7fff001fee34 = t422;
    *(uint8_t*)0x7fff001fee33 = t423;
    *(uint8_t*)0x7fff001fee32 = t424;
    *(uint8_t*)0x7fff001fee31 = t425;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ff2d6e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x83;
    *(uint8_t*)0x7fff001fed6e = 0x21;
    *(uint8_t*)0x7fff001fed6d = 0xf5;
    *(uint8_t*)0x7fff001fed6c = 0xf0;
    *(uint8_t*)0x7fff001fed6b = 0xa3;
    *(uint8_t*)0x7fff001fed6a = 0xcc;
    *(uint8_t*)0x7fff001fed69 = 0x42;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141ff2d7a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t447;
    *(uint8_t*)0x7fff001fedc6 = t448;
    *(uint8_t*)0x7fff001fedc5 = t449;
    *(uint8_t*)0x7fff001fedc4 = t450;
    *(uint8_t*)0x7fff001fedc3 = t451;
    *(uint8_t*)0x7fff001fedc2 = t452;
    *(uint8_t*)0x7fff001fedc1 = t453;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x141ff2d83: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t454;
    *(uint8_t*)0x7fff001fed06 = t455;
    *(uint8_t*)0x7fff001fed05 = t456;
    *(uint8_t*)0x7fff001fed04 = t457;
    *(uint8_t*)0x7fff001fed03 = t458;
    *(uint8_t*)0x7fff001fed02 = t459;
    *(uint8_t*)0x7fff001fed01 = t460;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x141ff2d8f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x141ff2d98: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t461;
    *(uint8_t*)0x7fff001feda6 = t462;
    *(uint8_t*)0x7fff001feda5 = t463;
    *(uint8_t*)0x7fff001feda4 = t464;
    *(uint8_t*)0x7fff001feda3 = t465;
    *(uint8_t*)0x7fff001feda2 = t466;
    *(uint8_t*)0x7fff001feda1 = t467;
    *(uint64_t*)0x7fff001feda0 = v2844;

    // 0x141ff2da7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t468;
    *(uint8_t*)0x7fff001fedbe = t469;
    *(uint8_t*)0x7fff001fedbd = t470;
    *(uint8_t*)0x7fff001fedbc = t471;
    *(uint8_t*)0x7fff001fedbb = t472;
    *(uint8_t*)0x7fff001fedba = t473;
    *(uint8_t*)0x7fff001fedb9 = t474;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x141ff2dc8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd714e1170b49c8c8;

    // 0x141ff2e16: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2944;

    // 0x141ff2e25: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t475;
    *(uint8_t*)0x7fff001fece6 = t476;
    *(uint8_t*)0x7fff001fece5 = t477;
    *(uint8_t*)0x7fff001fece4 = t478;
    *(uint8_t*)0x7fff001fece3 = t479;
    *(uint8_t*)0x7fff001fece2 = t480;
    *(uint8_t*)0x7fff001fece1 = t481;
    *(uint64_t*)0x7fff001fece0 = v2957;

    // 0x141ff2e34: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2970;

    // 0x141ff2e48: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t482;
    *(uint8_t*)0x7fff001fed16 = t483;
    *(uint8_t*)0x7fff001fed15 = t484;
    *(uint8_t*)0x7fff001fed14 = t485;
    *(uint8_t*)0x7fff001fed13 = t486;
    *(uint8_t*)0x7fff001fed12 = t487;
    *(uint8_t*)0x7fff001fed11 = t488;
    *(uint64_t*)0x7fff001fed10 = v2985;

    // 0x141ff2e57: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2998;

    // 0x141ff2e66: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t489;
    *(uint8_t*)0x7fff001fed0e = t490;
    *(uint8_t*)0x7fff001fed0d = t491;
    *(uint8_t*)0x7fff001fed0c = t492;
    *(uint8_t*)0x7fff001fed0b = t493;
    *(uint8_t*)0x7fff001fed0a = t494;
    *(uint8_t*)0x7fff001fed09 = t495;
    *(uint64_t*)0x7fff001fed08 = v3011;

    // 0x141ff2e75: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3024;

    // 0x141ff2e84: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t496;
    *(uint8_t*)0x7fff001fed76 = t497;
    *(uint8_t*)0x7fff001fed75 = t498;
    *(uint8_t*)0x7fff001fed74 = t499;
    *(uint8_t*)0x7fff001fed73 = t500;
    *(uint8_t*)0x7fff001fed72 = t501;
    *(uint8_t*)0x7fff001fed71 = t502;
    *(uint64_t*)0x7fff001fed70 = v3037;

    // 0x141ff2e93: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t503;
    *(uint8_t*)0x7fff001fecee = t504;
    *(uint8_t*)0x7fff001feced = t505;
    *(uint8_t*)0x7fff001fecec = t506;
    *(uint8_t*)0x7fff001feceb = t507;
    *(uint8_t*)0x7fff001fecea = t508;
    *(uint8_t*)0x7fff001fece9 = t509;
    *(uint64_t*)0x7fff001fece8 = v3050;

    // 0x141ff2ea2: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t510;
    *(uint8_t*)0x7fff001fedce = t511;
    *(uint8_t*)0x7fff001fedcd = t512;
    *(uint8_t*)0x7fff001fedcc = t513;
    *(uint8_t*)0x7fff001fedcb = t514;
    *(uint8_t*)0x7fff001fedca = t515;
    *(uint8_t*)0x7fff001fedc9 = t516;
    *(uint64_t*)0x7fff001fedc8 = v3063;

    // 0x141ff2ea6: mov qword ptr [rsi + r13], r9
    *(uint8_t*)0x7fff001feccf = t517;
    *(uint8_t*)0x7fff001fecce = t518;
    *(uint8_t*)0x7fff001feccd = t519;
    *(uint8_t*)0x7fff001feccc = t520;
    *(uint8_t*)0x7fff001feccb = t521;
    *(uint8_t*)0x7fff001fecca = t522;
    *(uint8_t*)0x7fff001fecc9 = t523;
    *(uint64_t*)0x7fff001fecc8 = v2940;

    // 0x141ff2ec1: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x222626851b38641f;

    // 0x141ff2ec4: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141ff2ed5: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x222626851b386420;

    // 0x141ff2edb: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2872;

    // 0x141ff2ee6: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3140;

    // 0x141ff2ef0: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2906;

    // 0x141ff2f5c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t524;
    *(uint8_t*)0x7fff001fee1e = t525;
    *(uint8_t*)0x7fff001fee1d = t526;
    *(uint8_t*)0x7fff001fee1c = t527;
    *(uint8_t*)0x7fff001fee1b = t528;
    *(uint8_t*)0x7fff001fee1a = t529;
    *(uint8_t*)0x7fff001fee19 = t530;
    *(uint64_t*)0x7fff001fee18 = v3292;

    // 0x141ff2f71: and r10d, r9d
    *(bytes<0>*)<sym> = t531;

    // 0x141ff2f8c: cmp r11, rbx
    *(bytes<0>*)<sym> = t532;

    // 0x141ff2f8f: adc edi, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x141ff2f95: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t534;
    *(uint8_t*)0x7fff001fedde = t535;
    *(uint8_t*)0x7fff001feddd = t536;
    *(uint8_t*)0x7fff001feddc = t537;
    *(uint8_t*)0x7fff001feddb = t538;
    *(uint8_t*)0x7fff001fedda = t539;
    *(uint8_t*)0x7fff001fedd9 = t540;
    *(uint64_t*)0x7fff001fedd8 = v3386;

    // 0x141ff2f99: cmp r11, rax
    *(bytes<0>*)<sym> = t541;

    // 0x141ff2f9c: sbb edi, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x141ff2f9f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t543;
    *(uint8_t*)0x7fff001fedfe = t544;
    *(uint8_t*)0x7fff001fedfd = t545;
    *(uint8_t*)0x7fff001fedfc = t546;
    *(uint8_t*)0x7fff001fedfb = t547;
    *(uint8_t*)0x7fff001fedfa = t548;
    *(uint8_t*)0x7fff001fedf9 = t549;
    *(uint64_t*)0x7fff001fedf8 = v3413;

    // 0x141ff2fb0: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t550;
    *(uint8_t*)0x7fff001fecfe = t551;
    *(uint8_t*)0x7fff001fecfd = t552;
    *(uint8_t*)0x7fff001fecfc = t553;
    *(uint8_t*)0x7fff001fecfb = t554;
    *(uint8_t*)0x7fff001fecfa = t555;
    *(uint8_t*)0x7fff001fecf9 = t556;
    *(uint64_t*)0x7fff001fecf8 = v3441;

    // 0x141ff2fcb: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001feccf = t557;
    *(uint8_t*)0x7fff001fecce = t558;
    *(uint8_t*)0x7fff001feccd = t559;
    *(uint8_t*)0x7fff001feccc = t560;
    *(uint8_t*)0x7fff001feccb = t561;
    *(uint8_t*)0x7fff001fecca = t562;
    *(uint8_t*)0x7fff001fecc9 = t563;
    *(uint64_t*)0x7fff001fecc8 = v3473;

    // 0x141ff3037: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2891;

    // 0x141ff3048: mov qword ptr [r8 + rcx], rdx
    *(uint8_t*)0x7fff001feccf = t564;
    *(uint8_t*)0x7fff001fecce = t565;
    *(uint8_t*)0x7fff001feccd = t566;
    *(uint8_t*)0x7fff001feccc = t567;
    *(uint8_t*)0x7fff001feccb = t568;
    *(uint8_t*)0x7fff001fecca = t569;
    *(uint8_t*)0x7fff001fecc9 = t570;
    *(uint64_t*)0x7fff001fecc8 = v3621;

    // 0x141ff30c9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe4e3d0d2b583349;

    // 0x141ff30cf: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3774;

    // 0x141ff30e2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe4e3d0d2b58334a;

    // 0x141ff30e8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3804;

    // 0x141ff30ff: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141ff3141: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3902;

    // 0x141ff3168: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3921;

    // 0x141ff3172: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3940;

    // 0x141ff3199: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x84;
    *(uint8_t*)0x7fff001fed96 = 0x7;
    *(uint8_t*)0x7fff001fed95 = 0x11;
    *(uint8_t*)0x7fff001fed94 = 0x7d;
    *(uint8_t*)0x7fff001fed93 = 0xa5;
    *(uint8_t*)0x7fff001fed92 = 0x59;
    *(uint8_t*)0x7fff001fed91 = 0xfc;
    *(uint64_t*)0x7fff001fed90 = v3980;

    // 0x141ff31a3: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t571;
    *(uint8_t*)0x7fff001fedee = t572;
    *(uint8_t*)0x7fff001feded = t573;
    *(uint8_t*)0x7fff001fedec = t574;
    *(uint8_t*)0x7fff001fedeb = t575;
    *(uint8_t*)0x7fff001fedea = t576;
    *(uint8_t*)0x7fff001fede9 = t577;
    *(uint64_t*)0x7fff001fede8 = v3958;

    // 0x141ff31be: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4024;

    // 0x141ff31ea: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4099;

    // 0x141ff31fb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4121;

    // 0x141ff3207: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff320c: cmp al, cl
    *(bytes<0>*)<sym> = 0x1f;

    // 0x141ff3225: mov ecx, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x141ff3245: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4119;

    // 0x141ff3252: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4282;

    // 0x141ff3263: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4314;

    // 0x141ff327b: cmp r9, rdi
    *(bytes<0>*)<sym> = v4332;

    // 0x141ff3286: cmp r9, rdx
    *(bytes<0>*)<sym> = v4332;

    // 0x141ff32da: cmp rdi, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t579;

    // 0x141ff32e2: adc r15d, 0
    *(bytes<0>*)<sym> = t580;

    // 0x141ff32e6: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141ff32ea: adc r15d, -1
    *(bytes<0>*)<sym> = t581;

    // 0x141ff335f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x141ff3391: and eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t583;

    // 0x141ff33a6: cmp r9, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x141ff33ba: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t585;
    *(uint8_t*)0x7fff001fedfe = t586;
    *(uint8_t*)0x7fff001fedfd = t587;
    *(uint8_t*)0x7fff001fedfc = t588;
    *(uint8_t*)0x7fff001fedfb = t589;
    *(uint8_t*)0x7fff001fedfa = t590;
    *(uint8_t*)0x7fff001fedf9 = t591;
    *(uint64_t*)0x7fff001fedf8 = v4562;

    // 0x141ff33ea: cmp r10, rcx
    *(bytes<0>*)<sym> = t592;

    // 0x141ff33f5: and ecx, edi
    *(bytes<0>*)<sym> = t593;

    // 0x141ff33f7: and ecx, eax
    *(bytes<0>*)<sym> = t594;

    // 0x141ff33f9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t595;
    *(uint8_t*)0x7fff001fee1e = t596;
    *(uint8_t*)0x7fff001fee1d = t597;
    *(uint8_t*)0x7fff001fee1c = t598;
    *(uint8_t*)0x7fff001fee1b = t599;
    *(uint8_t*)0x7fff001fee1a = t600;
    *(uint8_t*)0x7fff001fee19 = t601;
    *(uint64_t*)0x7fff001fee18 = v4874;

    // 0x141ff342d: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x8;
    *(uint8_t*)0x7fff001fed4e = 0x9e;
    *(uint8_t*)0x7fff001fed4d = 0x38;
    *(uint8_t*)0x7fff001fed4c = 0xf3;
    *(uint8_t*)0x7fff001fed4b = 0x84;
    *(uint8_t*)0x7fff001fed4a = 0x13;
    *(uint8_t*)0x7fff001fed49 = 0x46;
    *(uint64_t*)0x7fff001fed48 = v4954;

    // 0x141ff34ba: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t602;
    *(uint8_t*)0x7fff001fed56 = t603;
    *(uint8_t*)0x7fff001fed55 = t604;
    *(uint8_t*)0x7fff001fed54 = t605;
    *(uint8_t*)0x7fff001fed53 = t606;
    *(uint8_t*)0x7fff001fed52 = t607;
    *(uint8_t*)0x7fff001fed51 = t608;
    *(uint64_t*)0x7fff001fed50 = v5112;

    // 0x141ff35eb: cmp r10, rcx
    *(bytes<0>*)<sym> = t609;

    // 0x141ff35f1: and eax, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x141ff36eb: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x9e;

    // 0x141ff36f9: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5773;

    // 0x141ff3720: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t611;
    *(uint8_t*)0x7fff001fee2e = t611;

    // 0x141ff3724: and ecx, r10d
    *(bytes<0>*)<sym> = t612;

    // 0x141ff372a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t613;
    *(uint8_t*)0x7fff001fedde = t614;
    *(uint8_t*)0x7fff001feddd = t615;
    *(uint8_t*)0x7fff001feddc = t616;
    *(uint8_t*)0x7fff001feddb = t617;
    *(uint8_t*)0x7fff001fedda = t618;
    *(uint8_t*)0x7fff001fedd9 = t619;
    *(uint64_t*)0x7fff001fedd8 = v5829;

    // 0x141ff3875: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6225;

    // 0x141ff388b: and ecx, esi
    *(bytes<0>*)<sym> = t620;

    // 0x141ff3890: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
    *(uint64_t*)0x7fff001fee20 = v6254;

    // 0x141ff38c3: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t628;
    *(uint8_t*)0x7fff001fee06 = t629;
    *(uint8_t*)0x7fff001fee05 = t630;
    *(uint8_t*)0x7fff001fee04 = t631;
    *(uint8_t*)0x7fff001fee03 = t632;
    *(uint8_t*)0x7fff001fee02 = t633;
    *(uint8_t*)0x7fff001fee01 = t634;
    *(uint64_t*)0x7fff001fee00 = v6325;

    // 0x141ff390f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t635;
    *(uint8_t*)0x7fff001fed5e = t636;
    *(uint8_t*)0x7fff001fed5d = t637;
    *(uint8_t*)0x7fff001fed5c = t638;
    *(uint8_t*)0x7fff001fed5b = t639;
    *(uint8_t*)0x7fff001fed5a = t640;
    *(uint8_t*)0x7fff001fed59 = t641;
    *(uint64_t*)0x7fff001fed58 = v6422;

    // 0x141ff391f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6446;

    // 0x141ff3941: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6495;

    // 0x141ff3983: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t642;
    *(uint8_t*)0x7fff001fede6 = t643;
    *(uint8_t*)0x7fff001fede5 = t644;
    *(uint8_t*)0x7fff001fede4 = t645;
    *(uint8_t*)0x7fff001fede3 = t646;
    *(uint8_t*)0x7fff001fede2 = t647;
    *(uint8_t*)0x7fff001fede1 = t648;
    *(uint64_t*)0x7fff001fede0 = v6586;

    // 0x141ff3a16: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff3a53: cmp r15, r14
    *(bytes<0>*)<sym> = v6647;

    // 0x141ff3a59: cmp rdx, r14
    *(bytes<0>*)<sym> = v6689;

    // 0x141ff3a74: cmp rbx, rsi
    *(bytes<0>*)<sym> = v6744;

    // 0x141ff3ab6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t649;
    *(uint8_t*)0x7fff001fee0e = t650;
    *(uint8_t*)0x7fff001fee0d = t651;
    *(uint8_t*)0x7fff001fee0c = t652;
    *(uint8_t*)0x7fff001fee0b = t653;
    *(uint8_t*)0x7fff001fee0a = t654;
    *(uint8_t*)0x7fff001fee09 = t655;
    *(uint64_t*)0x7fff001fee08 = v6760;

    // 0x141ff3b57: mov edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t656;

    // 0x141ff3bc3: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t657;
    *(uint8_t*)0x7fff001fedc6 = t658;
    *(uint8_t*)0x7fff001fedc5 = t659;
    *(uint8_t*)0x7fff001fedc4 = t660;
    *(uint8_t*)0x7fff001fedc3 = t661;
    *(uint8_t*)0x7fff001fedc2 = t662;
    *(uint8_t*)0x7fff001fedc1 = t663;
    *(uint64_t*)0x7fff001fedc0 = v7333;

    // 0x141ff3c2d: xor eax, r8d
    *(bytes<0>*)<sym> = t664;

    // 0x141ff3c30: imul eax, edx
    *(bytes<0>*)<sym> = t665;

    // 0x141ff3c36: xor ecx, r9d
    *(bytes<0>*)<sym> = t666;

    // 0x141ff3c39: imul ecx, esi
    *(bytes<0>*)<sym> = t667;

    // 0x141ff3c3c: xor ecx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x141ff3c44: mov r9d, eax
    *(bytes<0>*)<sym> = t669;

    // 0x141ff3c4e: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t669;

    // 0x141ff3c61: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff3c6b: cmp r8b, sil
    *(bytes<0>*)<sym> = t670;

    // 0x141ff3c8a: mov ecx, edx
    *(bytes<0>*)<sym> = t671;

    // 0x141ff3ca7: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = t672;
    *(uint8_t*)0x7fff001ff00e = t673;
    *(uint8_t*)0x7fff001ff00d = t674;
    *(uint8_t*)0x7fff001ff00c = t675;
    *(uint8_t*)0x7fff001ff00b = t676;
    *(uint8_t*)0x7fff001ff00a = t677;
    *(uint8_t*)0x7fff001ff009 = t678;
    *(uint64_t*)0x7fff001ff008 = v7656;

    // 0x141ff3cdd: cmp rdx, qword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = v7716;

    // 0x141ff3ced: cmp rdx, rsi
    *(bytes<0>*)<sym> = v7716;

    // 0x141ff3cfe: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t679;
    *(uint8_t*)0x7fff001fee46 = t680;
    *(uint8_t*)0x7fff001fee45 = t681;
    *(uint8_t*)0x7fff001fee44 = t682;
    *(uint8_t*)0x7fff001fee43 = t683;
    *(uint8_t*)0x7fff001fee42 = t684;
    *(uint8_t*)0x7fff001fee41 = t685;
    *(uint64_t*)0x7fff001fee40 = v7771;

    // 0x141ff3d01: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t686;
    *(uint8_t*)0x7fff001fee4e = t687;
    *(uint8_t*)0x7fff001fee4d = t688;
    *(uint8_t*)0x7fff001fee4c = t689;
    *(uint8_t*)0x7fff001fee4b = t690;
    *(uint8_t*)0x7fff001fee4a = t691;
    *(uint8_t*)0x7fff001fee49 = t692;
    *(uint64_t*)0x7fff001fee48 = v7192;

    // 0x141ff3d55: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t693;
    *(uint8_t*)0x7fff001fee76 = t694;
    *(uint8_t*)0x7fff001fee75 = t695;
    *(uint8_t*)0x7fff001fee74 = t696;
    *(uint8_t*)0x7fff001fee73 = t697;
    *(uint8_t*)0x7fff001fee72 = t698;
    *(uint8_t*)0x7fff001fee71 = t699;
    *(uint64_t*)0x7fff001fee70 = v7878;

    // 0x141ff3d6d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7908;

    // 0x141ff3d9d: movzx r14d, cl
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x141ff3dd0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8023;

    // 0x141ff3e0b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t702;
    *(uint8_t*)0x7fff001fedce = t703;
    *(uint8_t*)0x7fff001fedcd = t704;
    *(uint8_t*)0x7fff001fedcc = t705;
    *(uint8_t*)0x7fff001fedcb = t706;
    *(uint8_t*)0x7fff001fedca = t707;
    *(uint8_t*)0x7fff001fedc9 = t708;
    *(uint64_t*)0x7fff001fedc8 = v8114;

    // 0x141ff3e2e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t709;
    *(uint8_t*)0x7fff001fedfe = t710;
    *(uint8_t*)0x7fff001fedfd = t711;
    *(uint8_t*)0x7fff001fedfc = t712;
    *(uint8_t*)0x7fff001fedfb = t617;
    *(uint8_t*)0x7fff001fedfa = t618;
    *(uint8_t*)0x7fff001fedf9 = t619;
    *(uint64_t*)0x7fff001fedf8 = v8160;

    // 0x141ff3e9b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8276;

    // 0x141ff3ef4: mov qword ptr [r10 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t713;
    *(uint8_t*)0x7fff001fee8e = t714;
    *(uint8_t*)0x7fff001fee8d = t715;
    *(uint8_t*)0x7fff001fee8c = t716;
    *(uint8_t*)0x7fff001fee8b = t717;
    *(uint8_t*)0x7fff001fee8a = t718;
    *(uint8_t*)0x7fff001fee89 = t719;
    *(uint64_t*)0x7fff001fee88 = v8374;

    // 0x141ff3f11: mov qword ptr [r10 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t720;
    *(uint8_t*)0x7fff001feece = t721;
    *(uint8_t*)0x7fff001feecd = t722;
    *(uint8_t*)0x7fff001feecc = t723;
    *(uint8_t*)0x7fff001feecb = t724;
    *(uint8_t*)0x7fff001feeca = t725;
    *(uint8_t*)0x7fff001feec9 = t726;
    *(uint64_t*)0x7fff001feec8 = v8407;

    // 0x141ff3f59: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t727;
    *(uint8_t*)0x7fff001fef2e = t728;
    *(uint8_t*)0x7fff001fef2d = t729;
    *(uint8_t*)0x7fff001fef2c = t730;
    *(uint8_t*)0x7fff001fef2b = t731;
    *(uint8_t*)0x7fff001fef2a = t732;
    *(uint8_t*)0x7fff001fef29 = t733;
    *(uint64_t*)0x7fff001fef28 = v8487;

    // 0x141ff3f64: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8508;

    // 0x141ff3f87: mov qword ptr [rsi + 0x108], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8539;

    // 0x141ff3faa: mov qword ptr [rsi + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8570;

    // 0x141ff3fcd: mov qword ptr [rsi + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t734;
    *(uint8_t*)0x7fff001fef96 = t735;
    *(uint8_t*)0x7fff001fef95 = t736;
    *(uint8_t*)0x7fff001fef94 = t737;
    *(uint8_t*)0x7fff001fef93 = t738;
    *(uint8_t*)0x7fff001fef92 = t739;
    *(uint8_t*)0x7fff001fef91 = t740;
    *(uint64_t*)0x7fff001fef90 = v8601;

    // 0x141ff3ff9: mov qword ptr [rsi + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t741;
    *(uint8_t*)0x7fff001fef9e = t742;
    *(uint8_t*)0x7fff001fef9d = t743;
    *(uint8_t*)0x7fff001fef9c = t744;
    *(uint8_t*)0x7fff001fef9b = t745;
    *(uint8_t*)0x7fff001fef9a = t746;
    *(uint8_t*)0x7fff001fef99 = t747;
    *(uint64_t*)0x7fff001fef98 = v8666;

    // 0x141ff4007: mov qword ptr [rsi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t748;
    *(uint8_t*)0x7fff001fefb6 = t749;
    *(uint8_t*)0x7fff001fefb5 = t750;
    *(uint8_t*)0x7fff001fefb4 = t751;
    *(uint8_t*)0x7fff001fefb3 = t752;
    *(uint8_t*)0x7fff001fefb2 = t753;
    *(uint8_t*)0x7fff001fefb1 = t754;
    *(uint64_t*)0x7fff001fefb0 = v8693;

    // 0x141ff4029: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t755;
    *(uint8_t*)0x7fff001fefde = t756;
    *(uint8_t*)0x7fff001fefdd = t757;
    *(uint8_t*)0x7fff001fefdc = t758;
    *(uint8_t*)0x7fff001fefdb = t759;
    *(uint8_t*)0x7fff001fefda = t760;
    *(uint8_t*)0x7fff001fefd9 = t761;
    *(uint64_t*)0x7fff001fefd8 = v8732;

    // 0x14046b28a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x14046b28f;

    // 0x14046b297: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x14046b29b;

    // 0x1400558ee: push rsi
    *(uint8_t*)0x7fff001feff7 = t762;
    *(uint8_t*)0x7fff001feff6 = t763;
    *(uint8_t*)0x7fff001feff5 = t764;
    *(uint8_t*)0x7fff001feff4 = t765;
    *(uint8_t*)0x7fff001feff3 = t766;
    *(uint8_t*)0x7fff001feff2 = t767;
    *(uint8_t*)0x7fff001feff1 = t768;
    *(uint64_t*)0x7fff001feff0 = v8865;

    // 0x1400558ef: push rbx
    *(uint8_t*)0x7fff001fefef = t769;
    *(uint8_t*)0x7fff001fefee = t770;
    *(uint8_t*)0x7fff001fefed = t771;
    *(uint8_t*)0x7fff001fefec = t772;
    *(uint8_t*)0x7fff001fefeb = t773;
    *(uint8_t*)0x7fff001fefea = t774;
    *(uint8_t*)0x7fff001fefe9 = t775;
    *(uint64_t*)0x7fff001fefe8 = v8895;

    // 0x140055965: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x5;
    *(uint8_t*)0x7fff001fefb9 = 0x59;
    *(uint64_t*)0x7fff001fefb8 = 0x140055967;

    // 0xabb62931f5bc53e0: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t776;
    *(uint8_t*)0x220bf95ae773a680 = t776;

    // 0xabb62931f5bc53e2: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t777;
    *(uint8_t*)0x220bf95ae773a680 = t777;

    // 0xabb62931f5bc53e4: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t778;
    *(uint8_t*)0x220bf95ae773a680 = t778;

    // 0xabb62931f5bc53e6: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t779;
    *(uint8_t*)0x220bf95ae773a680 = t779;

    // 0xabb62931f5bc53e8: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t780;
    *(uint8_t*)0x220bf95ae773a680 = t780;

    // 0xabb62931f5bc53ea: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t781;
    *(uint8_t*)0x220bf95ae773a680 = t781;

    // 0xabb62931f5bc53ec: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t782;
    *(uint8_t*)0x220bf95ae773a680 = t782;

    // 0xabb62931f5bc53ee: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t783;
    *(uint8_t*)0x220bf95ae773a680 = t783;

    // 0xabb62931f5bc53f0: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t784;
    *(uint8_t*)0x220bf95ae773a680 = t784;

    // 0xabb62931f5bc53f2: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t785;
    *(uint8_t*)0x220bf95ae773a680 = t785;

    // 0xabb62931f5bc53f4: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t786;
    *(uint8_t*)0x220bf95ae773a680 = t786;

    // 0xabb62931f5bc53f6: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t787;
    *(uint8_t*)0x220bf95ae773a680 = t787;

    // 0xabb62931f5bc53f8: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t788;
    *(uint8_t*)0x220bf95ae773a680 = t788;

    // 0xabb62931f5bc53fa: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t789;
    *(uint8_t*)0x220bf95ae773a680 = t789;

    // 0xabb62931f5bc53fc: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t790;
    *(uint8_t*)0x220bf95ae773a680 = t790;

    // 0xabb62931f5bc53fe: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t791;
    *(uint8_t*)0x220bf95ae773a680 = t791;

    // 0xabb62931f5bc5400: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t792;
    *(uint8_t*)0x220bf95ae773a680 = t792;

    // 0xabb62931f5bc5402: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t793;
    *(uint8_t*)0x220bf95ae773a680 = t793;

    // 0xabb62931f5bc5404: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t794;
    *(uint8_t*)0x220bf95ae773a680 = t794;

    // 0xabb62931f5bc5406: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t795;
    *(uint8_t*)0x220bf95ae773a680 = t795;

    // 0xabb62931f5bc5408: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t796;
    *(uint8_t*)0x220bf95ae773a680 = t796;

    // 0xabb62931f5bc540a: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t797;
    *(uint8_t*)0x220bf95ae773a680 = t797;

    // 0xabb62931f5bc540c: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t798;
    *(uint8_t*)0x220bf95ae773a680 = t798;

    // 0xabb62931f5bc540e: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t799;
    *(uint8_t*)0x220bf95ae773a680 = t799;

    // 0xabb62931f5bc5410: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t800;
    *(uint8_t*)0x220bf95ae773a680 = t800;

    // 0xabb62931f5bc5412: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t801;
    *(uint8_t*)0x220bf95ae773a680 = t801;

    // 0xabb62931f5bc5414: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t802;
    *(uint8_t*)0x220bf95ae773a680 = t802;

    // 0xabb62931f5bc5416: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t803;
    *(uint8_t*)0x220bf95ae773a680 = t803;

    // 0xabb62931f5bc5418: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t804;
    *(uint8_t*)0x220bf95ae773a680 = t804;

    // 0xabb62931f5bc541a: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t805;
    *(uint8_t*)0x220bf95ae773a680 = t805;

    // 0xabb62931f5bc541c: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t806;
    *(uint8_t*)0x220bf95ae773a680 = t806;

    // 0xabb62931f5bc541e: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t807;
    *(uint8_t*)0x220bf95ae773a680 = t807;

    // 0xabb62931f5bc5420: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t808;
    *(uint8_t*)0x220bf95ae773a680 = t808;

    // 0xabb62931f5bc5422: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t809;
    *(uint8_t*)0x220bf95ae773a680 = t809;

    // 0xabb62931f5bc5424: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t810;
    *(uint8_t*)0x220bf95ae773a680 = t810;

    // 0xabb62931f5bc5426: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t811;
    *(uint8_t*)0x220bf95ae773a680 = t811;

    // 0xabb62931f5bc5428: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t812;
    *(uint8_t*)0x220bf95ae773a680 = t812;

    // 0xabb62931f5bc542a: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t813;
    *(uint8_t*)0x220bf95ae773a680 = t813;

    // 0xabb62931f5bc542c: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t814;
    *(uint8_t*)0x220bf95ae773a680 = t814;

    // 0xabb62931f5bc542e: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t815;
    *(uint8_t*)0x220bf95ae773a680 = t815;

    // 0xabb62931f5bc5430: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t816;
    *(uint8_t*)0x220bf95ae773a680 = t816;

    // 0xabb62931f5bc5432: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t817;
    *(uint8_t*)0x220bf95ae773a680 = t817;

    // 0xabb62931f5bc5434: add byte ptr [rax], al
    *(uint8_t*)0x220bf95ae773a680 = t818;
    *(uint8_t*)0x220bf95ae773a680 = t818;
```
