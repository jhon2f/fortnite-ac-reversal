# Devirtualized pseudocode — chain driver_140498d56

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140498d56` |
| seed | `0x3bfbe373eeb39448` |
| insns_emulated | `4000` |
| expected_insns | `1163` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1089 |
| raw mem_writes | 6830 |
| stmts after lifting | 7919 |
| constant-only writes before fold | 6756 |
| constant-only writes after fold  | 6756 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 6159 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15b0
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
   t21 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
   t22 = (v3960 & v3925)
   t23 = (v3995 >> 0x22)
   t24 = concat(extract<63:8>(v3341), 0x0)
   t25 = zext<?>(v4214)
   t26 = (v4489 & v4097)
   t27 = zext<?>(v4521)
   t28 = zext<?>(v4538)
   t29 = (v4547 << 0x23)
   t30 = (v4555 | v4504)
   t31 = (v4571 ^ v4569)
   t32 = (v4573 * v4569)
   t33 = (v4584 >> 0x3c)
   t34 = (v4593 >> 0x20)
   t35 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t36 = (v4602 ^ v4580)
   t37 = (v4618 ^ v4616)
   t38 = (v4620 * v4616)
   t39 = (v4631 >> 0x3c)
   t40 = (v4640 >> 0x20)
   t41 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
   t42 = (v4609 * v4569)
   t43 = (v4649 ^ v4627)
   t44 = (v4660 * v4616)
   t45 = (v4656 ^ v4667)
   t46 = concat(0x0, ((v4693 == 1) ? 0x1 : 0x0))
   t47 = (v4699 ^ v4697)
   t48 = (v4701 * v4697)
   t49 = (v4712 >> 0x3c)
   t50 = (v4721 >> 0x20)
   t51 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t52 = (v4730 ^ v4708)
   t53 = (v4737 * v4697)
   t54 = zext<?>(v4748)
   t55 = (v4744 ^ v4667)
   t56 = concat(0x0, ((v4778 == 1) ? 0x1 : 0x0))
   t57 = (v4784 ^ v4782)
   t58 = (v4797 * v4782)
   t59 = (v4808 >> 0x3c)
   t60 = (v4817 >> 0x20)
   t61 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
   t62 = (v4826 ^ v4804)
   t63 = (v4833 * v4782)
   t64 = (v4840 ^ v4667)
   t65 = concat(0x0, ((v4859 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4865)
   t67 = zext<?>(v4873)
   t68 = (v3894 * v4874)
   t69 = (v4912 + v4920)
   t70 = (v4994 - v4996)
   t71 = (v4986 + v4998)
   t72 = (v5045 + v5026)
   t73 = (v5063 + v5026)
   t74 = (v5098 + v5090)
   t75 = (v5135 ^ v5131)
   t76 = (v5137 * v5131)
   t77 = (v5148 >> 0x3c)
   t78 = (v5157 >> 0x20)
   t79 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t80 = (v5175 ^ v5173)
   t81 = (v5179 * v5173)
   t82 = (v5190 >> 0x3c)
   t83 = (v5199 >> 0x20)
   t84 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
   t85 = (v5166 ^ v5144)
   t86 = (v5215 * v5131)
   t87 = (v5208 ^ v5186)
   t88 = (v5226 * v5173)
   t89 = (v5222 ^ v5233)
   t90 = (v5244 + v5237)
   t91 = (v5256 ^ v5254)
   t92 = (v5258 * v5254)
   t93 = (v5269 >> 0x3c)
   t94 = (v5278 >> 0x20)
   t95 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t96 = (v5287 ^ v5265)
   t97 = (v5294 * v5254)
   t98 = (v5301 ^ v5233)
   t99 = (v5312 ^ v5305)
  t100 = (v5323 ^ v5321)
  t101 = (v5325 * v5321)
  t102 = (v5336 >> 0x3c)
  t103 = (v5345 >> 0x20)
  t104 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
  t105 = (v5354 ^ v5332)
  t106 = (v5361 * v5321)
  t107 = (v5368 ^ v5233)
  t108 = (v5379 ^ v5372)
  t109 = (v5381 | v5314)
  t110 = concat(0x0, ((v5400 == 1) ? 0x1 : 0x0))
  t111 = (v5406 ^ v5404)
  t112 = (v5408 * v5404)
  t113 = (v5419 >> 0x3c)
  t114 = (v5428 >> 0x20)
  t115 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
  t116 = (v5437 ^ v5415)
  t117 = (v5444 * v5404)
  t118 = (v5451 ^ v5233)
  t119 = concat(0x0, ((v5477 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v5481)
  t121 = (v5482 * v5246)
  t122 = (v5497 ^ v5493)
  t123 = (v5499 * v5493)
  t124 = (v5510 >> 0x3c)
  t125 = (v5519 >> 0x20)
  t126 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
  t127 = (v5528 ^ v5506)
  t128 = (v5544 ^ v5542)
  t129 = (v5546 * v5542)
  t130 = (v5557 >> 0x3c)
  t131 = (v5566 >> 0x20)
  t132 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
  t133 = (v5535 * v5493)
  t134 = (v5575 ^ v5553)
  t135 = (v5586 * v5542)
  t136 = (v5593 ^ v5582)
  t137 = (v5606 ^ v5604)
  t138 = (v5608 * v5604)
  t139 = (v5619 >> 0x3c)
  t140 = (v5628 >> 0x20)
  t141 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
  t142 = (v5644 ^ v5597)
  t143 = (v5637 ^ v5615)
  t144 = (v5653 * v5604)
  t145 = (v5660 ^ v5582)
  t146 = (v5671 ^ v5664)
  t147 = (v5673 | v5646)
  t148 = (v5689 ^ v5687)
  t149 = (v5693 * v5687)
  t150 = (v5704 >> 0x3c)
  t151 = (v5713 >> 0x20)
  t152 = (v5715 >> (zext<64>(extract<7:0>(v5706)) & 0x3f))
  t153 = (v5722 ^ v5700)
  t154 = (v5729 * v5687)
  t155 = (v5736 ^ v5582)
  t156 = (v5747 ^ v5740)
  t157 = (v5791 - v5489)
  t158 = (v5793 + 0xbbf2d)
  t159 = (v5749 | v5680)
  t160 = concat(0x0, ((v5818 == 1) ? 0x1 : 0x0))
  t161 = (v5850 ^ v5848)
  t162 = (v5852 * v5848)
  t163 = (v5863 >> 0x3c)
  t164 = (v5872 >> 0x20)
  t165 = (v5874 >> (zext<64>(extract<7:0>(v5865)) & 0x3f))
  t166 = (v5881 ^ v5859)
  t167 = (v5888 * v5848)
  t168 = (v5895 ^ v5582)
  t169 = (v5899 - v5906)
  t170 = (v5922 + v5914)
  t171 = (v5946 ^ v5944)
  t172 = (v5948 * v5944)
  t173 = (v5959 >> 0x3c)
  t174 = (v5968 >> 0x20)
  t175 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
  t176 = (v5986 ^ v5984)
  t177 = (v5988 * v5984)
  t178 = (v5999 >> 0x3c)
  t179 = (v6008 >> 0x20)
  t180 = (v6010 >> (zext<64>(extract<7:0>(v6001)) & 0x3f))
  t181 = (v5977 ^ v5955)
  t182 = (v6024 * v5944)
  t183 = (v6017 ^ v5995)
  t184 = (v6035 * v5984)
  t185 = (v6042 ^ v6031)
  t186 = (v6053 ^ v6046)
  t187 = (v6064 ^ v6062)
  t188 = (v6066 * v6062)
  t189 = (v6077 >> 0x3c)
  t190 = (v6086 >> 0x20)
  t191 = (v6088 >> (zext<64>(extract<7:0>(v6079)) & 0x3f))
  t192 = (v6095 ^ v6073)
  t193 = (v6102 * v6062)
  t194 = (v6109 ^ v6031)
  t195 = (v6120 ^ v6113)
  t196 = (v6131 ^ v6129)
  t197 = (v6133 * v6129)
  t198 = (v6144 >> 0x3c)
  t199 = (v6153 >> 0x20)
  t200 = (v6155 >> (zext<64>(extract<7:0>(v6146)) & 0x3f))
  t201 = (v6122 | v6055)
  t202 = (v6162 ^ v6140)
  t203 = (v6176 * v6129)
  t204 = (v6183 ^ v6031)
  t205 = (v6194 ^ v6187)
  t206 = (v6214 - v5936)
  t207 = (v6196 | v6169)
  t208 = concat(0x0, ((v6246 == 1) ? 0x1 : 0x0))
  t209 = (v6274 ^ v6272)
  t210 = (v6276 * v6272)
  t211 = (v6287 >> 0x3c)
  t212 = (v6296 >> 0x20)
  t213 = (v6298 >> (zext<64>(extract<7:0>(v6289)) & 0x3f))
  t214 = (v6305 ^ v6283)
  t215 = (v6312 * v6272)
  t216 = (v6319 ^ v6031)
  t217 = (v6341 - v5936)
  t218 = (v6359 + v6351)
  t219 = (v6371 ^ v6369)
  t220 = (v6373 * v6369)
  t221 = (v6384 >> 0x3c)
  t222 = (v6393 >> 0x20)
  t223 = (v6395 >> (zext<64>(extract<7:0>(v6386)) & 0x3f))
  t224 = (v6402 ^ v6380)
  t225 = (v6409 * v6369)
  t226 = (v6416 ^ v4667)
  t227 = (v6483 - v6475)
  t228 = (v6518 - v6510)
  t229 = (v6528 + v6520)
  t230 = (v5936 + v2792)
  t231 = (v6570 + v6562)
  t232 = (v6749 - v6972)
  t233 = (v6974 + v6965)
  t234 = (v7003 ^ v7036)
  t235 = (v7038 - v7028)
  t236 = (v7059 - v7028)
  t237 = (v7096 - v7028)
  t238 = (v7130 + v7154)
  t239 = (v7209 ^ v7036)
  t240 = zext<?>(v7224)
  t241 = (v7217 - v7225)
  t242 = (v7302 - v7239)
  t243 = (v7313 + v7309)
  t244 = (v7338 - v7239)
  t245 = (v7373 + v7365)
  t246 = (v7391 ^ v7387)
  t247 = (v7393 * v7387)
  t248 = (v7404 >> 0x3c)
  t249 = (v7413 >> 0x20)
  t250 = (v7415 >> (zext<64>(extract<7:0>(v7406)) & 0x3f))
  t251 = (v7389 ^ v7437)
  t252 = (v7439 * v7437)
  t253 = (v7450 >> 0x3c)
  t254 = (v7459 >> 0x20)
  t255 = (v7461 >> (zext<64>(extract<7:0>(v7452)) & 0x3f))
  t256 = zext<?>(v7475)
  t257 = zext<?>(v7483)
  t258 = zext<?>(v7490)
  t259 = zext<?>(v7498)
  t260 = zext<?>(v7503)
  t261 = concat(extract<63:8>(v7511), (extract<7:0>(v7503) ^ 0x14))
  t262 = concat(extract<63:8>(v7511), ((extract<7:0>(v7503) ^ 0x14) + 0x5))
  t263 = zext<?>(v7528)
  t264 = zext<?>(v7533)
  t265 = concat(extract<63:8>(v7534), 0x0)
  t266 = concat(extract<63:8>(v7529), (((extract<7:0>(v7503) ^ 0x14) + 0x5) & 0x1f))
  t267 = concat(extract<63:8>(v7543), (((extract<7:0>(v7503) ^ 0x14) + 0x5) & 0x1f))
  t268 = concat(0x0, -(zext<?>(v7586)))
  t269 = concat(0x0, (-(zext<?>(v7586)) << 0x5))
  t270 = concat(extract<63:8>(v7504), (extract<7:0>(v7503) ^ 0x33))
  t271 = concat(extract<63:8>(v7504), ((extract<7:0>(v7503) ^ 0x33) + 0xc3))
  t272 = zext<?>(v7640)
  t273 = -(v7429)
  t274 = concat(0x0, ((v5818 == 0) ? 0x1 : 0x0))
  t275 = concat(0x0, (((v5818 == 0) ? 0x1 : 0x0) | 0x1))
  t276 = concat(0x0, (0x1 & (((v5818 == 0) ? 0x1 : 0x0) | 0x1)))
  t277 = zext<?>(v7971)
  t278 = (v7974 * v7962)
  t279 = (v8003 - v7981)
  t280 = (v7981 + v8011)
  t281 = (v8011 - v8052)
  t282 = (v8074 - v8066)
  t283 = (v8096 - v8088)
  t284 = (v8131 - v6323)
  t285 = (v8141 + v8133)
  t286 = (v8309 * v8311)
  t287 = (v8311 - v8317)
  t288 = (v8313 - v8317)
  t289 = (v8393 * v8395)
  t290 = (v8433 * v8435)
  t291 = (v8435 - v8441)
  t292 = (v8437 - v8441)
  t293 = (v8587 * v8589)
  t294 = (v8710 + v2792)
  t295 = (v8720 + v8712)
  t296 = (v8787 + v6584)
  t297 = (v8805 + v8803)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2403)
  t362 = extract<55:48>(v2403)
  t363 = extract<47:40>(v2403)
  t364 = extract<39:32>(v2403)
  t365 = extract<31:24>(v2403)
  t366 = extract<23:16>(v2403)
  t367 = extract<15:8>(v2403)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<63:56>(v2805)
  t383 = extract<55:48>(v2805)
  t384 = extract<47:40>(v2805)
  t385 = extract<39:32>(v2805)
  t386 = extract<31:24>(v2805)
  t387 = extract<23:16>(v2805)
  t388 = extract<15:8>(v2805)
  t389 = extract<63:56>(v2818)
  t390 = extract<55:48>(v2818)
  t391 = extract<47:40>(v2818)
  t392 = extract<39:32>(v2818)
  t393 = extract<31:24>(v2818)
  t394 = extract<23:16>(v2818)
  t395 = extract<15:8>(v2818)
  t396 = extract<63:56>(v2844)
  t397 = extract<55:48>(v2844)
  t398 = extract<47:40>(v2844)
  t399 = extract<39:32>(v2844)
  t400 = extract<31:24>(v2844)
  t401 = extract<23:16>(v2844)
  t402 = extract<15:8>(v2844)
  t403 = extract<63:56>(v2857)
  t404 = extract<55:48>(v2857)
  t405 = extract<47:40>(v2857)
  t406 = extract<39:32>(v2857)
  t407 = extract<31:24>(v2857)
  t408 = extract<23:16>(v2857)
  t409 = extract<15:8>(v2857)
  t410 = extract<63:56>(v2957)
  t411 = extract<55:48>(v2957)
  t412 = extract<47:40>(v2957)
  t413 = extract<39:32>(v2957)
  t414 = extract<31:24>(v2957)
  t415 = extract<23:16>(v2957)
  t416 = extract<15:8>(v2957)
  t417 = extract<63:56>(v2985)
  t418 = extract<55:48>(v2985)
  t419 = extract<47:40>(v2985)
  t420 = extract<39:32>(v2985)
  t421 = extract<31:24>(v2985)
  t422 = extract<23:16>(v2985)
  t423 = extract<15:8>(v2985)
  t424 = extract<63:56>(v3011)
  t425 = extract<55:48>(v3011)
  t426 = extract<47:40>(v3011)
  t427 = extract<39:32>(v3011)
  t428 = extract<31:24>(v3011)
  t429 = extract<23:16>(v3011)
  t430 = extract<15:8>(v3011)
  t431 = extract<63:56>(v3037)
  t432 = extract<55:48>(v3037)
  t433 = extract<47:40>(v3037)
  t434 = extract<39:32>(v3037)
  t435 = extract<31:24>(v3037)
  t436 = extract<23:16>(v3037)
  t437 = extract<15:8>(v3037)
  t438 = extract<63:56>(v3050)
  t439 = extract<55:48>(v3050)
  t440 = extract<47:40>(v3050)
  t441 = extract<39:32>(v3050)
  t442 = extract<31:24>(v3050)
  t443 = extract<23:16>(v3050)
  t444 = extract<15:8>(v3050)
  t445 = extract<63:56>(v3063)
  t446 = extract<55:48>(v3063)
  t447 = extract<47:40>(v3063)
  t448 = extract<39:32>(v3063)
  t449 = extract<31:24>(v3063)
  t450 = extract<23:16>(v3063)
  t451 = extract<15:8>(v3063)
  t452 = extract<63:56>(v2940)
  t453 = extract<55:48>(v2940)
  t454 = extract<47:40>(v2940)
  t455 = extract<39:32>(v2940)
  t456 = extract<31:24>(v2940)
  t457 = extract<23:16>(v2940)
  t458 = extract<15:8>(v2940)
  t459 = extract<63:56>(v3292)
  t460 = extract<55:48>(v3292)
  t461 = extract<47:40>(v3292)
  t462 = extract<39:32>(v3292)
  t463 = extract<31:24>(v3292)
  t464 = extract<23:16>(v3292)
  t465 = extract<15:8>(v3292)
  t466 = (extract<31:0>(v3324) & extract<31:0>(v3313))
  t467 = (v3348 - v3341)
  t468 = ((extract<31:0>(v3362) + extract<31:0>(v3355)) + zext<?>(v3371))
  t469 = extract<63:56>(v3386)
  t470 = extract<55:48>(v3386)
  t471 = extract<47:40>(v3386)
  t472 = extract<39:32>(v3386)
  t473 = extract<31:24>(v3386)
  t474 = extract<23:16>(v3386)
  t475 = extract<15:8>(v3386)
  t476 = (v3348 - v3386)
  t477 = (v3377 - (v3331 + zext<?>(v3406)))
  t478 = extract<63:56>(v3413)
  t479 = extract<55:48>(v3413)
  t480 = extract<47:40>(v3413)
  t481 = extract<39:32>(v3413)
  t482 = extract<31:24>(v3412)
  t483 = extract<23:16>(v3412)
  t484 = extract<15:8>(v3412)
  t485 = extract<63:56>(v3441)
  t486 = extract<55:48>(v3441)
  t487 = extract<47:40>(v3441)
  t488 = extract<39:32>(v3441)
  t489 = extract<31:24>(v3441)
  t490 = extract<23:16>(v3441)
  t491 = extract<15:8>(v3441)
  t492 = extract<63:56>(v3473)
  t493 = extract<55:48>(v3473)
  t494 = extract<47:40>(v3473)
  t495 = extract<39:32>(v3473)
  t496 = extract<31:24>(v3473)
  t497 = extract<23:16>(v3473)
  t498 = extract<15:8>(v3473)
  t499 = extract<63:56>(v3621)
  t500 = extract<55:48>(v3621)
  t501 = extract<47:40>(v3621)
  t502 = extract<39:32>(v3621)
  t503 = extract<31:24>(v3621)
  t504 = extract<23:16>(v3621)
  t505 = extract<15:8>(v3621)
  t506 = extract<31:0>(v4181)
  t507 = (v4504 - v3386)
  t508 = (v3412 + zext<?>(v4513))
  t509 = ((v4521 + 0xffffffff) + 0x1)
  t510 = (v4671 - v4678)
  t511 = (extract<31:0>(v4695) & 0xa559fc00)
  t512 = (v4756 - v4763)
  t513 = extract<63:56>(v4562)
  t514 = extract<55:48>(v4562)
  t515 = extract<47:40>(v4562)
  t516 = extract<39:32>(v4562)
  t517 = extract<31:24>(v4562)
  t518 = extract<23:16>(v4562)
  t519 = extract<15:8>(v4562)
  t520 = (v4844 - v4851)
  t521 = (extract<31:0>(v4863) & extract<31:0>(v4780))
  t522 = (v4865 & v4748)
  t523 = extract<63:56>(v4874)
  t524 = extract<55:48>(v4874)
  t525 = extract<47:40>(v4874)
  t526 = extract<39:32>(v4874)
  t527 = extract<31:24>(v4873)
  t528 = extract<23:16>(v4873)
  t529 = extract<15:8>(v4873)
  t530 = (v5455 - v5462)
  t531 = (extract<31:0>(v5479) & extract<31:0>(v5402))
  t532 = ((v5818 == 0) ? 0x1 : 0x0)
  t533 = extract<63:56>(v6323)
  t534 = extract<55:48>(v6323)
  t535 = extract<47:40>(v6323)
  t536 = extract<39:32>(v6323)
  t537 = extract<31:24>(v6323)
  t538 = extract<23:16>(v6323)
  t539 = extract<15:8>(v6323)
  t540 = extract<63:56>(v6420)
  t541 = extract<55:48>(v6420)
  t542 = extract<47:40>(v6420)
  t543 = extract<39:32>(v6420)
  t544 = extract<31:24>(v6420)
  t545 = extract<23:16>(v6420)
  t546 = extract<15:8>(v6420)
  t547 = extract<63:56>(v6584)
  t548 = extract<55:48>(v6584)
  t549 = extract<47:40>(v6584)
  t550 = extract<39:32>(v6584)
  t551 = extract<31:24>(v6584)
  t552 = extract<23:16>(v6584)
  t553 = extract<15:8>(v6584)
  t554 = extract<31:0>(v3037)
  t555 = (extract<31:0>(v7400) ^ extract<31:0>(v7422))
  t556 = (v7475 * 0x96756b6b)
  t557 = (extract<31:0>(v7488) ^ extract<31:0>(v7468))
  t558 = (v7490 * 0x2d6e499b)
  t559 = (v7498 ^ v7483)
  t560 = extract<31:0>(v7520)
  t561 = (((extract<7:0>(v7503) ^ 0x14) + 0x5) & 0x1f)
  t562 = extract<31:0>(v7607)
  t563 = extract<63:56>(v7769)
  t564 = extract<55:48>(v7769)
  t565 = extract<47:40>(v7769)
  t566 = extract<39:32>(v7769)
  t567 = extract<31:24>(v7769)
  t568 = extract<23:16>(v7769)
  t569 = extract<15:8>(v7769)
  t570 = extract<63:56>(v7190)
  t571 = extract<55:48>(v7190)
  t572 = extract<47:40>(v7190)
  t573 = extract<39:32>(v7190)
  t574 = extract<31:24>(v7190)
  t575 = extract<23:16>(v7190)
  t576 = extract<15:8>(v7190)
  t577 = extract<63:56>(v7876)
  t578 = extract<55:48>(v7876)
  t579 = extract<47:40>(v7876)
  t580 = extract<39:32>(v7876)
  t581 = (0x1 & (((v5818 == 0) ? 0x1 : 0x0) | 0x1))
  t582 = zext<?>(v7970)
  t583 = extract<63:56>(v8112)
  t584 = extract<55:48>(v8112)
  t585 = extract<47:40>(v8112)
  t586 = extract<39:32>(v8112)
  t587 = extract<31:24>(v8112)
  t588 = extract<23:16>(v8112)
  t589 = extract<15:8>(v8112)
  t590 = extract<63:56>(v8372)
  t591 = extract<55:48>(v8372)
  t592 = extract<47:40>(v8372)
  t593 = extract<39:32>(v8372)
  t594 = extract<31:24>(v8372)
  t595 = extract<23:16>(v8372)
  t596 = extract<15:8>(v8372)
  t597 = extract<63:56>(v8405)
  t598 = extract<55:48>(v8405)
  t599 = extract<47:40>(v8405)
  t600 = extract<39:32>(v8405)
  t601 = extract<31:24>(v8405)
  t602 = extract<23:16>(v8405)
  t603 = extract<15:8>(v8405)
  t604 = extract<63:56>(v8485)
  t605 = extract<55:48>(v8485)
  t606 = extract<47:40>(v8485)
  t607 = extract<39:32>(v8485)
  t608 = extract<31:24>(v8485)
  t609 = extract<23:16>(v8485)
  t610 = extract<15:8>(v8485)
  t611 = extract<63:56>(v8599)
  t612 = extract<55:48>(v8599)
  t613 = extract<47:40>(v8599)
  t614 = extract<39:32>(v8599)
  t615 = extract<31:24>(v8599)
  t616 = extract<23:16>(v8599)
  t617 = extract<15:8>(v8599)
  t618 = extract<63:56>(v8664)
  t619 = extract<55:48>(v8664)
  t620 = extract<47:40>(v8664)
  t621 = extract<39:32>(v8664)
  t622 = extract<31:24>(v8664)
  t623 = extract<23:16>(v8664)
  t624 = extract<15:8>(v8664)
  t625 = extract<63:56>(v8691)
  t626 = extract<55:48>(v8691)
  t627 = extract<47:40>(v8691)
  t628 = extract<39:32>(v8691)
  t629 = extract<31:24>(v8691)
  t630 = extract<23:16>(v8691)
  t631 = extract<15:8>(v8691)
  t632 = extract<63:56>(v8730)
  t633 = extract<55:48>(v8730)
  t634 = extract<47:40>(v8730)
  t635 = extract<39:32>(v8730)
  t636 = extract<31:24>(v8730)
  t637 = extract<23:16>(v8730)
  t638 = extract<15:8>(v8730)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a33ef5: mov rax, qword ptr [r12]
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

    // 0x141ff2f1e: sub rsi, rdi
    rsi = v3211;

    // 0x141ff2f31: add rdx, rdi
    rdx = v3237;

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

    // 0x141ff3008: sub r8, rdx
    r8 = v3538;

    // 0x141ff3018: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2906;

    // 0x141ff301f: add rcx, rdx
    rcx = v3566;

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

    // 0x141ff3074: sub rdx, r13
    rdx = v3663;

    // 0x141ff3084: add r13, rsi
    r13 = v3653;

    // 0x141ff308b: mov r8, qword ptr [rcx + r13]
    r8 = t21;

    // 0x141ff30ec: add r14, rax
    r14 = v3719;

    // 0x141ff3120: mov r15, r10
    r15 = v3496;

    // 0x141ff3165: mov rcx, r12
    rcx = v3921;

    // 0x141ff3179: mov rdi, r8
    rdi = v3715;

    // 0x141ff317c: mov rax, r8
    rax = v3715;

    // 0x141ff317f: and rax, rdx
    rax = t22;

    // 0x141ff3185: mov r8, rax
    r8 = v3969;

    // 0x141ff3188: mov rcx, rdx
    rcx = v3970;

    // 0x141ff31a0: mov rax, rdi
    rax = v3958;

    // 0x141ff31a7: shr rax, 0x22
    rax = t23;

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
    rbx = t24;

    // 0x141ff320e: sbb bl, 0
    rbx = t24;

    // 0x141ff3211: shl bl, 5
    rbx = t24;

    // 0x141ff3214: or bl, cl
    rbx = t24;

    // 0x141ff321f: mov r8, r10
    r8 = v4119;

    // 0x141ff3225: mov ecx, ebx
    rcx = t25;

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
    rdi = t26;

    // 0x141ff32de: mov r15, qword ptr [rbp - 0x38]
    r15 = v3413;

    // 0x141ff32e2: adc r15d, 0
    r15 = t27;

    // 0x141ff32ea: adc r15d, -1
    r15 = t28;

    // 0x141ff32ee: sub r15d, eax
    r15 = t28;

    // 0x141ff32f1: shl r15, 0x23
    r15 = t29;

    // 0x141ff32f5: or r15, rdi
    r15 = t30;

    // 0x141ff3302: mov rdx, r15
    rdx = v4562;

    // 0x141ff3305: xor rdx, rax
    rdx = t31;

    // 0x141ff3308: imul rdx, rax
    rdx = t32;

    // 0x141ff330c: mov rcx, rdx
    rcx = v4580;

    // 0x141ff330f: shr rcx, 0x3c
    rcx = t33;

    // 0x141ff3313: mov rdi, rdx
    rdi = v4580;

    // 0x141ff3316: shr rdi, 0x20
    rdi = t34;

    // 0x141ff331a: shr rdi, cl
    rdi = t35;

    // 0x141ff331d: xor rdi, rdx
    rdi = t36;

    // 0x141ff332a: mov r9, r15
    r9 = v4562;

    // 0x141ff332d: xor r9, r8
    r9 = t37;

    // 0x141ff3330: imul r9, r8
    r9 = t38;

    // 0x141ff3334: mov rcx, r9
    rcx = v4627;

    // 0x141ff3337: shr rcx, 0x3c
    rcx = t39;

    // 0x141ff333b: mov rdx, r9
    rdx = v4627;

    // 0x141ff333e: shr rdx, 0x20
    rdx = t40;

    // 0x141ff3342: shr rdx, cl
    rdx = t41;

    // 0x141ff3345: imul rdi, rax
    rdi = t42;

    // 0x141ff3349: xor rdx, r9
    rdx = t43;

    // 0x141ff334c: imul rdx, r8
    rdx = t44;

    // 0x141ff3350: xor rdi, rdx
    rdi = t45;

    // 0x141ff3362: sete al
    rax = t46;

    // 0x141ff336f: mov r8, r15
    r8 = v4562;

    // 0x141ff3372: xor r8, rdi
    r8 = t47;

    // 0x141ff3375: imul r8, rdi
    r8 = t48;

    // 0x141ff3379: mov rcx, r8
    rcx = v4708;

    // 0x141ff337c: shr rcx, 0x3c
    rcx = t49;

    // 0x141ff3380: mov r9, r8
    r9 = v4708;

    // 0x141ff3383: shr r9, 0x20
    r9 = t50;

    // 0x141ff3387: shr r9, cl
    r9 = t51;

    // 0x141ff338a: xor r9, r8
    r9 = t52;

    // 0x141ff338d: imul r9, rdi
    r9 = t53;

    // 0x141ff3391: and eax, dword ptr [rbp - 0xa0]
    rax = t54;

    // 0x141ff3397: xor r9, rdx
    r9 = t55;

    // 0x141ff33a9: sete dil
    rdi = t56;

    // 0x141ff33b7: mov r9, r15
    r9 = v4562;

    // 0x141ff33be: xor r9, r8
    r9 = t57;

    // 0x141ff33c1: imul r9, r8
    r9 = t58;

    // 0x141ff33c5: mov rcx, r9
    rcx = v4804;

    // 0x141ff33c8: shr rcx, 0x3c
    rcx = t59;

    // 0x141ff33cc: mov r10, r9
    r10 = v4804;

    // 0x141ff33cf: shr r10, 0x20
    r10 = t60;

    // 0x141ff33d3: shr r10, cl
    r10 = t61;

    // 0x141ff33d6: xor r10, r9
    r10 = t62;

    // 0x141ff33d9: imul r10, r8
    r10 = t63;

    // 0x141ff33dd: xor r10, rdx
    r10 = t64;

    // 0x141ff33f2: sete cl
    rcx = t65;

    // 0x141ff33f5: and ecx, edi
    rcx = t66;

    // 0x141ff33f7: and ecx, eax
    rcx = t67;

    // 0x141ff3400: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3902;

    // 0x141ff3404: sub r11, rdi
    r11 = v4892;

    // 0x141ff3414: imul r13, rcx
    r13 = t68;

    // 0x141ff3418: add rax, r13
    rax = t69;

    // 0x141ff341f: add r14, rdi
    r14 = v4932;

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
    rax = t70;

    // 0x141ff3460: add rcx, rax
    rcx = t71;

    // 0x141ff3468: add rsi, rcx
    rsi = v4996;

    // 0x141ff346b: sub rax, rcx
    rax = v4998;

    // 0x141ff3488: add rdi, rax
    rdi = t72;

    // 0x141ff3498: add rcx, rax
    rcx = t73;

    // 0x141ff34a0: add rsi, rdi
    rsi = v5018;

    // 0x141ff34a3: sub rcx, rdi
    rcx = v5070;

    // 0x141ff34b0: add rax, rcx
    rax = t74;

    // 0x141ff34b7: add rax, rsi
    rax = v5082;

    // 0x141ff34cb: mov rax, qword ptr [rbp - 0x78]
    rax = v2857;

    // 0x141ff34cf: mov r9, rax
    r9 = v5133;

    // 0x141ff34d2: xor r9, rdi
    r9 = t75;

    // 0x141ff34d5: imul r9, rdi
    r9 = t76;

    // 0x141ff34d9: mov rcx, r9
    rcx = v5144;

    // 0x141ff34dc: shr rcx, 0x3c
    rcx = t77;

    // 0x141ff34e0: mov r8, r9
    r8 = v5144;

    // 0x141ff34e3: shr r8, 0x20
    r8 = t78;

    // 0x141ff34e7: shr r8, cl
    r8 = t79;

    // 0x141ff34f4: mov r11, rax
    r11 = v5133;

    // 0x141ff34f7: mov r14, rax
    r14 = v5133;

    // 0x141ff34fa: xor r11, r10
    r11 = t80;

    // 0x141ff34fd: imul r11, r10
    r11 = t81;

    // 0x141ff3501: mov rcx, r11
    rcx = v5186;

    // 0x141ff3504: shr rcx, 0x3c
    rcx = t82;

    // 0x141ff3508: mov rax, r11
    rax = v5186;

    // 0x141ff350b: shr rax, 0x20
    rax = t83;

    // 0x141ff350f: shr rax, cl
    rax = t84;

    // 0x141ff3512: xor r8, r9
    r8 = t85;

    // 0x141ff3515: imul r8, rdi
    r8 = t86;

    // 0x141ff3519: xor rax, r11
    rax = t87;

    // 0x141ff351c: imul rax, r10
    rax = t88;

    // 0x141ff3520: xor r8, rax
    r8 = t89;

    // 0x141ff352d: add rdi, r8
    rdi = t90;

    // 0x141ff353a: mov r9, r14
    r9 = v5177;

    // 0x141ff353d: xor r9, r8
    r9 = t91;

    // 0x141ff3540: imul r9, r8
    r9 = t92;

    // 0x141ff3544: mov rcx, r9
    rcx = v5265;

    // 0x141ff3547: shr rcx, 0x3c
    rcx = t93;

    // 0x141ff354b: mov r10, r9
    r10 = v5265;

    // 0x141ff354e: shr r10, 0x20
    r10 = t94;

    // 0x141ff3552: shr r10, cl
    r10 = t95;

    // 0x141ff3555: xor r10, r9
    r10 = t96;

    // 0x141ff3558: imul r10, r8
    r10 = t97;

    // 0x141ff355c: xor r10, rax
    r10 = t98;

    // 0x141ff3569: xor r8, r10
    r8 = t99;

    // 0x141ff3576: mov r10, r14
    r10 = v5177;

    // 0x141ff3579: xor r10, r9
    r10 = t100;

    // 0x141ff357c: imul r10, r9
    r10 = t101;

    // 0x141ff3580: mov rcx, r10
    rcx = v5332;

    // 0x141ff3583: shr rcx, 0x3c
    rcx = t102;

    // 0x141ff3587: mov r11, r10
    r11 = v5332;

    // 0x141ff358a: shr r11, 0x20
    r11 = t103;

    // 0x141ff358e: shr r11, cl
    r11 = t104;

    // 0x141ff3591: xor r11, r10
    r11 = t105;

    // 0x141ff3594: imul r11, r9
    r11 = t106;

    // 0x141ff3598: xor r11, rax
    r11 = t107;

    // 0x141ff35a5: xor rcx, r11
    rcx = t108;

    // 0x141ff35aa: or rcx, r8
    rcx = t109;

    // 0x141ff35ad: sete bl
    rbx = t110;

    // 0x141ff35ba: mov r9, r14
    r9 = v5177;

    // 0x141ff35bd: xor r9, r8
    r9 = t111;

    // 0x141ff35c0: imul r9, r8
    r9 = t112;

    // 0x141ff35c4: mov rcx, r9
    rcx = v5415;

    // 0x141ff35c7: shr rcx, 0x3c
    rcx = t113;

    // 0x141ff35cb: mov r10, r9
    r10 = v5415;

    // 0x141ff35ce: shr r10, 0x20
    r10 = t114;

    // 0x141ff35d2: shr r10, cl
    r10 = t115;

    // 0x141ff35d5: xor r10, r9
    r10 = t116;

    // 0x141ff35d8: imul r10, r8
    r10 = t117;

    // 0x141ff35dc: xor r10, rax
    r10 = t118;

    // 0x141ff35ee: sete al
    rax = t119;

    // 0x141ff35f1: and eax, ebx
    rax = t120;

    // 0x141ff35f3: imul rax, rdi
    rax = t121;

    // 0x141ff3601: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2844;

    // 0x141ff3608: mov r9, rsi
    r9 = v5495;

    // 0x141ff360b: xor r9, r8
    r9 = t122;

    // 0x141ff360e: imul r9, r8
    r9 = t123;

    // 0x141ff3612: mov rcx, r9
    rcx = v5506;

    // 0x141ff3615: shr rcx, 0x3c
    rcx = t124;

    // 0x141ff3619: mov rdi, r9
    rdi = v5506;

    // 0x141ff361c: shr rdi, 0x20
    rdi = t125;

    // 0x141ff3620: shr rdi, cl
    rdi = t126;

    // 0x141ff3623: xor rdi, r9
    rdi = t127;

    // 0x141ff3630: mov r11, rsi
    r11 = v5495;

    // 0x141ff3633: xor r11, r10
    r11 = t128;

    // 0x141ff3636: imul r11, r10
    r11 = t129;

    // 0x141ff363a: mov rcx, r11
    rcx = v5553;

    // 0x141ff363d: shr rcx, 0x3c
    rcx = t130;

    // 0x141ff3641: mov r9, r11
    r9 = v5553;

    // 0x141ff3644: shr r9, 0x20
    r9 = t131;

    // 0x141ff3648: shr r9, cl
    r9 = t132;

    // 0x141ff364b: imul rdi, r8
    rdi = t133;

    // 0x141ff364f: xor r9, r11
    r9 = t134;

    // 0x141ff3652: imul r9, r10
    r9 = t135;

    // 0x141ff3656: xor r9, rdi
    r9 = t136;

    // 0x141ff3663: mov r10, rsi
    r10 = v5495;

    // 0x141ff3666: xor r10, r8
    r10 = t137;

    // 0x141ff3669: imul r10, r8
    r10 = t138;

    // 0x141ff366d: mov rcx, r10
    rcx = v5615;

    // 0x141ff3670: shr rcx, 0x3c
    rcx = t139;

    // 0x141ff3674: mov r11, r10
    r11 = v5615;

    // 0x141ff3677: shr r11, 0x20
    r11 = t140;

    // 0x141ff367b: shr r11, cl
    r11 = t141;

    // 0x141ff3688: xor rcx, r9
    rcx = t142;

    // 0x141ff368b: xor r11, r10
    r11 = t143;

    // 0x141ff368e: imul r11, r8
    r11 = t144;

    // 0x141ff3692: xor r11, rdi
    r11 = t145;

    // 0x141ff369f: xor r9, r11
    r9 = t146;

    // 0x141ff36a2: or r9, rcx
    r9 = t147;

    // 0x141ff36af: mov r10, rsi
    r10 = v5495;

    // 0x141ff36b2: mov rbx, rsi
    rbx = v5495;

    // 0x141ff36b5: xor r10, r8
    r10 = t148;

    // 0x141ff36b8: imul r10, r8
    r10 = t149;

    // 0x141ff36bc: mov rcx, r10
    rcx = v5700;

    // 0x141ff36bf: shr rcx, 0x3c
    rcx = t150;

    // 0x141ff36c3: mov r11, r10
    r11 = v5700;

    // 0x141ff36c6: shr r11, 0x20
    r11 = t151;

    // 0x141ff36ca: shr r11, cl
    r11 = t152;

    // 0x141ff36cd: xor r11, r10
    r11 = t153;

    // 0x141ff36d0: imul r11, r8
    r11 = t154;

    // 0x141ff36d4: xor r11, rdi
    r11 = t155;

    // 0x141ff36e1: xor rcx, r11
    rcx = t156;

    // 0x141ff36f2: mov r10, qword ptr [rbp - 0x10]
    r10 = v3140;

    // 0x141ff3707: sub r8, rax
    r8 = t157;

    // 0x141ff370a: add r8, 0xbbf2d
    r8 = t158;

    // 0x141ff3715: or rcx, r9
    rcx = t159;

    // 0x141ff371d: sete cl
    rcx = t160;

    // 0x141ff3727: mov rsi, rcx
    rsi = v5828;

    // 0x141ff3738: mov r10, rbx
    r10 = v5691;

    // 0x141ff373b: xor r10, r9
    r10 = t161;

    // 0x141ff373e: imul r10, r9
    r10 = t162;

    // 0x141ff3742: mov rcx, r10
    rcx = v5859;

    // 0x141ff3745: shr rcx, 0x3c
    rcx = t163;

    // 0x141ff3749: mov r11, r10
    r11 = v5859;

    // 0x141ff374c: shr r11, 0x20
    r11 = t164;

    // 0x141ff3750: shr r11, cl
    r11 = t165;

    // 0x141ff3753: xor r11, r10
    r11 = t166;

    // 0x141ff3756: imul r11, r9
    r11 = t167;

    // 0x141ff375a: xor r11, rdi
    r11 = t168;

    // 0x141ff375d: add r8, rax
    r8 = v5489;

    // 0x141ff3760: sub r11, r8
    r11 = t169;

    // 0x141ff376d: add rax, r11
    rax = t170;

    // 0x141ff3774: add rax, r8
    rax = v5906;

    // 0x141ff3781: mov r9, r14
    r9 = v5177;

    // 0x141ff3784: xor r9, r8
    r9 = t171;

    // 0x141ff3787: imul r9, r8
    r9 = t172;

    // 0x141ff378b: mov rcx, r9
    rcx = v5955;

    // 0x141ff378e: shr rcx, 0x3c
    rcx = t173;

    // 0x141ff3792: mov rdi, r9
    rdi = v5955;

    // 0x141ff3795: shr rdi, 0x20
    rdi = t174;

    // 0x141ff3799: shr rdi, cl
    rdi = t175;

    // 0x141ff37a6: mov r11, r14
    r11 = v5177;

    // 0x141ff37a9: xor r11, r10
    r11 = t176;

    // 0x141ff37ac: imul r11, r10
    r11 = t177;

    // 0x141ff37b0: mov rcx, r11
    rcx = v5995;

    // 0x141ff37b3: shr rcx, 0x3c
    rcx = t178;

    // 0x141ff37b7: mov rbx, r11
    rbx = v5995;

    // 0x141ff37ba: shr rbx, 0x20
    rbx = t179;

    // 0x141ff37be: shr rbx, cl
    rbx = t180;

    // 0x141ff37c1: xor rdi, r9
    rdi = t181;

    // 0x141ff37c4: imul rdi, r8
    rdi = t182;

    // 0x141ff37c8: xor rbx, r11
    rbx = t183;

    // 0x141ff37cb: imul rbx, r10
    rbx = t184;

    // 0x141ff37cf: xor rbx, rdi
    rbx = t185;

    // 0x141ff37dc: xor r8, rbx
    r8 = t186;

    // 0x141ff37e9: mov r10, r14
    r10 = v5177;

    // 0x141ff37ec: xor r10, r9
    r10 = t187;

    // 0x141ff37ef: imul r10, r9
    r10 = t188;

    // 0x141ff37f3: mov rcx, r10
    rcx = v6073;

    // 0x141ff37f6: shr rcx, 0x3c
    rcx = t189;

    // 0x141ff37fa: mov r11, r10
    r11 = v6073;

    // 0x141ff37fd: shr r11, 0x20
    r11 = t190;

    // 0x141ff3801: shr r11, cl
    r11 = t191;

    // 0x141ff3804: xor r11, r10
    r11 = t192;

    // 0x141ff3807: imul r11, r9
    r11 = t193;

    // 0x141ff380b: xor r11, rdi
    r11 = t194;

    // 0x141ff3818: xor r9, r11
    r9 = t195;

    // 0x141ff3825: mov r11, r14
    r11 = v5177;

    // 0x141ff3828: xor r11, r10
    r11 = t196;

    // 0x141ff382b: imul r11, r10
    r11 = t197;

    // 0x141ff382f: mov rcx, r11
    rcx = v6140;

    // 0x141ff3832: shr rcx, 0x3c
    rcx = t198;

    // 0x141ff3836: mov rbx, r11
    rbx = v6140;

    // 0x141ff3839: shr rbx, 0x20
    rbx = t199;

    // 0x141ff383d: shr rbx, cl
    rbx = t200;

    // 0x141ff3840: or r9, r8
    r9 = t201;

    // 0x141ff3843: xor rbx, r11
    rbx = t202;

    // 0x141ff3846: imul rbx, r10
    rbx = t203;

    // 0x141ff384a: xor rbx, rdi
    rbx = t204;

    // 0x141ff3857: xor rcx, rbx
    rcx = t205;

    // 0x141ff385a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3804;

    // 0x141ff386e: sub rbx, rax
    rbx = t206;

    // 0x141ff3880: or rcx, r9
    rcx = t207;

    // 0x141ff3888: sete cl
    rcx = t208;

    // 0x141ff388d: mov r11, rcx
    r11 = v6252;

    // 0x141ff389e: mov r9, r14
    r9 = v5177;

    // 0x141ff38a1: xor r9, r8
    r9 = t209;

    // 0x141ff38a4: imul r9, r8
    r9 = t210;

    // 0x141ff38a8: mov rcx, r9
    rcx = v6283;

    // 0x141ff38ab: shr rcx, 0x3c
    rcx = t211;

    // 0x141ff38af: mov rsi, r9
    rsi = v6283;

    // 0x141ff38b2: shr rsi, 0x20
    rsi = t212;

    // 0x141ff38b6: shr rsi, cl
    rsi = t213;

    // 0x141ff38b9: xor rsi, r9
    rsi = t214;

    // 0x141ff38bc: imul rsi, r8
    rsi = t215;

    // 0x141ff38c0: xor rsi, rdi
    rsi = t216;

    // 0x141ff38c7: mov rcx, rsi
    rcx = v6323;

    // 0x141ff38ca: sub rcx, rax
    rcx = t217;

    // 0x141ff38cd: sub rcx, rbx
    rcx = v6343;

    // 0x141ff38da: add r8, rcx
    r8 = t218;

    // 0x141ff38e7: mov r10, r15
    r10 = v4562;

    // 0x141ff38ea: xor r10, r9
    r10 = t219;

    // 0x141ff38ed: imul r10, r9
    r10 = t220;

    // 0x141ff38f1: mov rcx, r10
    rcx = v6380;

    // 0x141ff38f4: shr rcx, 0x3c
    rcx = t221;

    // 0x141ff38f8: mov rsi, r10
    rsi = v6380;

    // 0x141ff38fb: shr rsi, 0x20
    rsi = t222;

    // 0x141ff38ff: shr rsi, cl
    rsi = t223;

    // 0x141ff3902: xor rsi, r10
    rsi = t224;

    // 0x141ff3905: imul rsi, r9
    rsi = t225;

    // 0x141ff3909: xor rsi, rdx
    rsi = t226;

    // 0x141ff390c: mov rdi, rsi
    rdi = v6420;

    // 0x141ff3916: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4874;

    // 0x141ff391a: mov rcx, r12
    rcx = v4948;

    // 0x141ff392a: lea rdx, [rax + rbx]
    rdx = v5936;

    // 0x141ff392e: add rdx, r8
    rdx = v6473;

    // 0x141ff393b: sub r9, rdx
    r9 = t227;

    // 0x141ff3949: add rdx, r9
    rdx = v6475;

    // 0x141ff394c: mov rcx, rdi
    rcx = v6427;

    // 0x141ff394f: sub rcx, rdx
    rcx = t228;

    // 0x141ff395c: add rdx, rcx
    rdx = t229;

    // 0x141ff395f: add rax, qword ptr [rbp - 0xc8]
    rax = t230;

    // 0x141ff3966: add rax, rbx
    rax = v6538;

    // 0x141ff3969: add rax, r8
    rax = v6546;

    // 0x141ff396c: add rax, r9
    rax = v6554;

    // 0x141ff3979: add rcx, rax
    rcx = t231;

    // 0x141ff3980: add rcx, rdx
    rcx = v6572;

    // 0x141ff398c: mov r8, qword ptr [rbp - 0x80]
    r8 = v2970;

    // 0x141ff3990: mov r9, r8
    r9 = v6605;

    // 0x141ff3996: mov r12, r8
    r12 = v6605;

    // 0x141ff39a7: mov r14, rcx
    r14 = v6632;

    // 0x141ff39b5: add r14, r15
    r14 = v6645;

    // 0x141ff39bf: mov r11, r13
    r11 = v6657;

    // 0x141ff39c6: add r11, r14
    r11 = v6649;

    // 0x141ff39e3: mov rax, r11
    rax = v6670;

    // 0x141ff39e9: mov rsi, r11
    rsi = v6670;

    // 0x141ff39ec: add r11, r10
    r11 = v6694;

    // 0x141ff39ef: add rax, rax
    rax = v6698;

    // 0x141ff39f2: mov rbx, r11
    rbx = v6707;

    // 0x141ff39f5: sub r11, rax
    r11 = v6707;

    // 0x141ff3a0b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5773;

    // 0x141ff3a0f: or rdi, qword ptr [rbp - 0x58]
    rdi = v5828;

    // 0x141ff3a4a: mov r9, rdx
    r9 = v6687;

    // 0x141ff3a88: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2985;

    // 0x141ff3a8f: sub r11, rcx
    r11 = t232;

    // 0x141ff3a92: add r11, r9
    r11 = t233;

    // 0x141ff3a9f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2872;

    // 0x141ff3ab3: mov r9, rdi
    r9 = v6758;

    // 0x141ff3abe: add r11, rcx
    r11 = v6972;

    // 0x141ff3ac1: mov r8, qword ptr [rbp - 0x128]
    r8 = v3011;

    // 0x141ff3ac8: xor r14, r8
    r14 = t234;

    // 0x141ff3acb: sub r14, r11
    r14 = t235;

    // 0x141ff3ace: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6224;

    // 0x141ff3ad9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2805;

    // 0x141ff3add: sub rsi, r11
    rsi = t236;

    // 0x141ff3ae0: sub rsi, r14
    rsi = v7061;

    // 0x141ff3af0: mov r15, qword ptr [rbp - 0x40]
    r15 = v2906;

    // 0x141ff3af7: mov rdx, rcx
    rdx = v7088;

    // 0x141ff3afa: sub rdx, r11
    rdx = t237;

    // 0x141ff3afd: sub rdx, r14
    rdx = v7098;

    // 0x141ff3b00: add r14, r11
    r14 = v7028;

    // 0x141ff3b03: mov rax, rsi
    rax = v7069;

    // 0x141ff3b06: mov r11, qword ptr [rbp - 0x10]
    r11 = v6252;

    // 0x141ff3b0e: sub rdx, rax
    rdx = v7106;

    // 0x141ff3b11: sub rsi, rax
    rsi = v7069;

    // 0x141ff3b14: add r14, rax
    r14 = v7114;

    // 0x141ff3b21: add rdx, r10
    rdx = t238;

    // 0x141ff3b24: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6493;

    // 0x141ff3b2c: sub rsi, rdx
    rsi = v7138;

    // 0x141ff3b2f: add r14, rdx
    r14 = v7146;

    // 0x141ff3b37: add r14, rsi
    r14 = v7178;

    // 0x141ff3b54: xor rax, r8
    rax = t239;

    // 0x141ff3b57: mov edx, dword ptr [rbp - 0xc0]
    rdx = t240;

    // 0x141ff3b5d: sub rax, rdx
    rax = t241;

    // 0x141ff3b64: add rax, rdx
    rax = v7225;

    // 0x141ff3b84: mov rdx, rbx
    rdx = v6992;

    // 0x141ff3ba9: sub rcx, rax
    rcx = t242;

    // 0x141ff3bac: add rcx, rsi
    rcx = t243;

    // 0x141ff3baf: mov rbx, r11
    rbx = v7124;

    // 0x141ff3bb2: or rbx, r13
    rbx = v7053;

    // 0x141ff3bb5: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2818;

    // 0x141ff3bbc: sub rdx, rax
    rdx = t244;

    // 0x141ff3bc7: lea rsi, [rax + rdx]
    rsi = v7239;

    // 0x141ff3bcb: sub rcx, rdx
    rcx = v7321;

    // 0x141ff3bd8: add r12, rcx
    r12 = t245;

    // 0x141ff3be9: mov r11, qword ptr [rbp - 0x38]
    r11 = v4562;

    // 0x141ff3bed: mov rax, r11
    rax = v7389;

    // 0x141ff3bf0: xor rax, rdx
    rax = t246;

    // 0x141ff3bf3: imul rax, rdx
    rax = t247;

    // 0x141ff3bf7: mov rcx, rax
    rcx = v7400;

    // 0x141ff3bfa: shr rcx, 0x3c
    rcx = t248;

    // 0x141ff3bfe: mov r8, rax
    r8 = v7400;

    // 0x141ff3c01: shr r8, 0x20
    r8 = t249;

    // 0x141ff3c05: shr r8, cl
    r8 = t250;

    // 0x141ff3c08: add r12, rsi
    r12 = v7363;

    // 0x141ff3c15: xor r11, rsi
    r11 = t251;

    // 0x141ff3c18: imul r11, rsi
    r11 = t252;

    // 0x141ff3c1c: mov rcx, r11
    rcx = v7446;

    // 0x141ff3c1f: shr rcx, 0x3c
    rcx = t253;

    // 0x141ff3c23: mov r9, r11
    r9 = v7446;

    // 0x141ff3c26: shr r9, 0x20
    r9 = t254;

    // 0x141ff3c2a: shr r9, cl
    r9 = t255;

    // 0x141ff3c2d: xor eax, r8d
    rax = t256;

    // 0x141ff3c30: imul eax, edx
    rax = t257;

    // 0x141ff3c33: mov rcx, r11
    rcx = v7446;

    // 0x141ff3c36: xor ecx, r9d
    rcx = t258;

    // 0x141ff3c39: imul ecx, esi
    rcx = t259;

    // 0x141ff3c3c: xor ecx, eax
    rcx = t260;

    // 0x141ff3c3e: mov eax, ecx
    rax = t260;

    // 0x141ff3c40: xor al, 0x14
    rax = t261;

    // 0x141ff3c42: add al, 5
    rax = t262;

    // 0x141ff3c44: mov r9d, eax
    r9 = t263;

    // 0x141ff3c47: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4121;

    // 0x141ff3c4e: lea esi, [rax + rdx]
    rsi = t264;

    // 0x141ff3c51: or al, dl
    rax = t262;

    // 0x141ff3c53: mov r8d, esi
    r8 = t264;

    // 0x141ff3c56: sub sil, al
    rsi = t265;

    // 0x141ff3c59: and r9b, 0x1f
    r9 = t266;

    // 0x141ff3c5d: and r8b, 0x1f
    r8 = t267;

    // 0x141ff3c67: and sil, 0x1f
    rsi = t265;

    // 0x141ff3c6e: sbb dl, 0
    rdx = t268;

    // 0x141ff3c71: shl dl, 5
    rdx = t269;

    // 0x141ff3c74: or dl, sil
    rdx = t269;

    // 0x141ff3c77: xor cl, 0x33
    rcx = t270;

    // 0x141ff3c7a: add cl, 0xc3
    rcx = t271;

    // 0x141ff3c7d: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4119;

    // 0x141ff3c84: mov r8, r11
    r8 = v7629;

    // 0x141ff3c8a: mov ecx, edx
    rcx = t272;

    // 0x141ff3c99: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4954;

    // 0x141ff3ca0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5112;

    // 0x141ff3cab: mov rax, r8
    rax = v7643;

    // 0x141ff3cb1: add rax, rax
    rax = v7669;

    // 0x141ff3cb8: mov rdx, rcx
    rdx = v7684;

    // 0x141ff3cbb: sub rcx, rax
    rcx = v7684;

    // 0x141ff3cbe: mov rax, r8
    rax = v7643;

    // 0x141ff3cf3: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x141ff3cfa: mov r8, qword ptr [rbp - 0x50]
    r8 = v6584;

    // 0x141ff3d09: or rax, rsi
    rax = v7744;

    // 0x141ff3d39: add rax, rdx
    rax = v7816;

    // 0x141ff3d4a: sub rcx, r12
    rcx = t273;

    // 0x141ff3d52: add rcx, r12
    rcx = v7429;

    // 0x141ff3d76: mov sil, byte ptr [rbp - 2]
    rsi = t274;

    // 0x141ff3d7a: or sil, dl
    rsi = t275;

    // 0x141ff3d82: and cl, sil
    rcx = t276;

    // 0x141ff3d92: mov r8, qword ptr [rbp - 0x60]
    r8 = v2831;

    // 0x141ff3d9d: movzx r14d, cl
    r14 = t277;

    // 0x141ff3da1: or r14, rbx
    r14 = v7972;

    // 0x141ff3da4: imul r14, rdx
    r14 = t278;

    // 0x141ff3dd4: sub r9, r14
    r9 = t279;

    // 0x141ff3dd7: add r14, r12
    r14 = t280;

    // 0x141ff3dda: mov rax, qword ptr [rbp - 0x90]
    rax = v2844;

    // 0x141ff3de1: sub r12, rax
    r12 = t281;

    // 0x141ff3de9: add r12, rax
    r12 = v8052;

    // 0x141ff3dec: mov rcx, r8
    rcx = v7958;

    // 0x141ff3def: sub rcx, r12
    rcx = t282;

    // 0x141ff3df6: add rcx, r12
    rcx = v8066;

    // 0x141ff3df9: mov rax, qword ptr [rbp - 0x68]
    rax = v3063;

    // 0x141ff3dfd: sub rax, rcx
    rax = t283;

    // 0x141ff3e00: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6252;

    // 0x141ff3e08: add rax, rcx
    rax = v8088;

    // 0x141ff3e0f: mov rax, qword ptr [rbp - 0xd8]
    rax = v6420;

    // 0x141ff3e16: sub rax, qword ptr [rbp - 0x30]
    rax = t284;

    // 0x141ff3e24: add r11, rax
    r11 = t285;

    // 0x141ff3e2a: or rdi, qword ptr [rbp - 0x58]
    rdi = v8151;

    // 0x141ff3e3c: imul rax, rdi
    rax = v8176;

    // 0x141ff3e51: sub rax, r15
    rax = v8178;

    // 0x141ff3e65: sub rax, r13
    rax = v8196;

    // 0x141ff3e75: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6493;

    // 0x141ff3e7d: sub rax, rbx
    rax = v8218;

    // 0x141ff3e8d: mov rax, qword ptr [rbp - 0x80]
    rax = v2970;

    // 0x141ff3e91: sub r10, rax
    r10 = v7293;

    // 0x141ff3e98: add r10, rax
    r10 = v8260;

    // 0x141ff3e9f: mov r8, qword ptr [rbp - 0x40]
    r8 = v8021;

    // 0x141ff3ea3: sub r8, r10
    r8 = v8293;

    // 0x141ff3ea6: mov rax, qword ptr [rbp - 0x18]
    rax = v6444;

    // 0x141ff3eb8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3441;

    // 0x141ff3ebf: imul rdi, rdx
    rdi = t286;

    // 0x141ff3ec3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8112;

    // 0x141ff3ec7: sub rdx, rcx
    rdx = t287;

    // 0x141ff3ece: sub rdi, rcx
    rdi = t288;

    // 0x141ff3ed1: sub rdi, rdx
    rdi = v8331;

    // 0x141ff3ee0: mov rcx, rax
    rcx = v8303;

    // 0x141ff3ee3: or rcx, rsi
    rcx = v8236;

    // 0x141ff3eea: add r14, r9
    r14 = v8044;

    // 0x141ff3eed: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2673;

    // 0x141ff3f02: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2857;

    // 0x141ff3f06: imul r9, rsi
    r9 = t289;

    // 0x141ff3f0e: add r9, rsi
    r9 = v8395;

    // 0x141ff3f18: mov rax, qword ptr [rbp - 0x70]
    rax = v7331;

    // 0x141ff3f1c: or rax, qword ptr [rbp - 0x28]
    rax = v6758;

    // 0x141ff3f2a: mov r14, qword ptr [rbp - 0x150]
    r14 = v2957;

    // 0x141ff3f31: imul r9, r14
    r9 = t290;

    // 0x141ff3f35: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3050;

    // 0x141ff3f3c: sub r14, rsi
    r14 = t291;

    // 0x141ff3f43: sub r9, rsi
    r9 = t292;

    // 0x141ff3f46: sub r9, rax
    r9 = v8455;

    // 0x141ff3f49: add rax, rsi
    rax = v8441;

    // 0x141ff3f4c: mov r14, rsi
    r14 = v8441;

    // 0x141ff3f53: add r9, rax
    r9 = v8471;

    // 0x141ff3f56: mov rsi, r10
    rsi = v8380;

    // 0x141ff3f60: add r8, qword ptr [rbp - 0x60]
    r8 = v8274;

    // 0x141ff3f6b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2998;

    // 0x141ff3f84: add r10, r9
    r10 = v8525;

    // 0x141ff3f98: mov r10, qword ptr [rbp - 0x158]
    r10 = v3024;

    // 0x141ff3fa7: add r9, r10
    r9 = v8558;

    // 0x141ff3fbb: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3037;

    // 0x141ff3fc2: imul r9, r10
    r9 = t293;

    // 0x141ff3fca: add r9, r10
    r9 = v8589;

    // 0x141ff3fd4: mov rax, qword ptr [rbp - 0x20]
    rax = v7906;

    // 0x141ff3fdb: mov r9, qword ptr [rbp - 0x140]
    r9 = v3774;

    // 0x141ff3fe2: or r9, rax
    r9 = v8627;

    // 0x141ff3fe5: or r9, qword ptr [rbp - 0x10]
    r9 = v8629;

    // 0x141ff3fe9: or r9, rcx
    r9 = v8636;

    // 0x141ff3fef: sub r14, rax
    r14 = v8479;

    // 0x141ff3ff2: imul r9, r14
    r9 = v8652;

    // 0x141ff3ff6: add r9, rax
    r9 = v8660;

    // 0x141ff4000: add rdx, qword ptr [rbp - 0x68]
    rdx = v8112;

    // 0x141ff4004: add rdx, rdi
    rdx = v8683;

    // 0x141ff400e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6323;

    // 0x141ff4012: add rcx, qword ptr [rbp - 0xc8]
    rcx = t294;

    // 0x141ff4023: add rax, rcx
    rax = t295;

    // 0x141ff4026: add rax, r11
    rax = v8722;

    // 0x141ff403a: imul rax, qword ptr [rbp - 0x38]
    rax = v8749;

    // 0x141ff4046: add rax, r15
    rax = v8755;

    // 0x141ff4049: add rax, r13
    rax = v8763;

    // 0x141ff404c: add rax, rbx
    rax = v8771;

    // 0x141ff404f: add rax, r12
    rax = v8779;

    // 0x141ff4052: add rax, qword ptr [rbp - 0x50]
    rax = t296;

    // 0x141ff4056: mov rcx, rax
    rcx = v8795;

    // 0x141ff4063: add rax, rcx
    rax = t297;

    // 0x141ff4066: mov r12, rsi
    r12 = v8493;

    // 0x141ff4070: pop rbp
    rbp = v2057;

    // 0x1403dce15: mov rsp, r12
    rsp = v8815;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7190;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7876;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8372;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8405;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8485;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8506;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8537;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8568;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8599;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8664;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8691;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dce25: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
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
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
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
    *(uint8_t*)0x7fff001feecf = t319;
    *(uint8_t*)0x7fff001feece = t320;
    *(uint8_t*)0x7fff001feecd = t321;
    *(uint8_t*)0x7fff001feecc = t322;
    *(uint8_t*)0x7fff001feecb = t323;
    *(uint8_t*)0x7fff001feeca = t324;
    *(uint8_t*)0x7fff001feec9 = t325;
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
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001fef2f = t333;
    *(uint8_t*)0x7fff001fef2e = t334;
    *(uint8_t*)0x7fff001fef2d = t335;
    *(uint8_t*)0x7fff001fef2c = t336;
    *(uint8_t*)0x7fff001fef2b = t337;
    *(uint8_t*)0x7fff001fef2a = t338;
    *(uint8_t*)0x7fff001fef29 = t339;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t340;
    *(uint8_t*)0x7fff001fef3e = t341;
    *(uint8_t*)0x7fff001fef3d = t342;
    *(uint8_t*)0x7fff001fef3c = t343;
    *(uint8_t*)0x7fff001fef3b = t344;
    *(uint8_t*)0x7fff001fef3a = t345;
    *(uint8_t*)0x7fff001fef39 = t346;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t347;
    *(uint8_t*)0x7fff001fef46 = t348;
    *(uint8_t*)0x7fff001fef45 = t349;
    *(uint8_t*)0x7fff001fef44 = t350;
    *(uint8_t*)0x7fff001fef43 = t351;
    *(uint8_t*)0x7fff001fef42 = t352;
    *(uint8_t*)0x7fff001fef41 = t353;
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
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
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
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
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
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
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

    // 0x140498d6d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a33f06: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a33f17: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ff2d5f: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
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
    *(uint8_t*)0x7fff001fedc7 = t382;
    *(uint8_t*)0x7fff001fedc6 = t383;
    *(uint8_t*)0x7fff001fedc5 = t384;
    *(uint8_t*)0x7fff001fedc4 = t385;
    *(uint8_t*)0x7fff001fedc3 = t386;
    *(uint8_t*)0x7fff001fedc2 = t387;
    *(uint8_t*)0x7fff001fedc1 = t388;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x141ff2d83: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t389;
    *(uint8_t*)0x7fff001fed06 = t390;
    *(uint8_t*)0x7fff001fed05 = t391;
    *(uint8_t*)0x7fff001fed04 = t392;
    *(uint8_t*)0x7fff001fed03 = t393;
    *(uint8_t*)0x7fff001fed02 = t394;
    *(uint8_t*)0x7fff001fed01 = t395;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x141ff2d8f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x141ff2d98: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t396;
    *(uint8_t*)0x7fff001feda6 = t397;
    *(uint8_t*)0x7fff001feda5 = t398;
    *(uint8_t*)0x7fff001feda4 = t399;
    *(uint8_t*)0x7fff001feda3 = t400;
    *(uint8_t*)0x7fff001feda2 = t401;
    *(uint8_t*)0x7fff001feda1 = t402;
    *(uint64_t*)0x7fff001feda0 = v2844;

    // 0x141ff2da7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t403;
    *(uint8_t*)0x7fff001fedbe = t404;
    *(uint8_t*)0x7fff001fedbd = t405;
    *(uint8_t*)0x7fff001fedbc = t406;
    *(uint8_t*)0x7fff001fedbb = t407;
    *(uint8_t*)0x7fff001fedba = t408;
    *(uint8_t*)0x7fff001fedb9 = t409;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x141ff2dc8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9a2305fbdac6a22a;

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
    *(uint8_t*)0x7fff001fece7 = t410;
    *(uint8_t*)0x7fff001fece6 = t411;
    *(uint8_t*)0x7fff001fece5 = t412;
    *(uint8_t*)0x7fff001fece4 = t413;
    *(uint8_t*)0x7fff001fece3 = t414;
    *(uint8_t*)0x7fff001fece2 = t415;
    *(uint8_t*)0x7fff001fece1 = t416;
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
    *(uint8_t*)0x7fff001fed17 = t417;
    *(uint8_t*)0x7fff001fed16 = t418;
    *(uint8_t*)0x7fff001fed15 = t419;
    *(uint8_t*)0x7fff001fed14 = t420;
    *(uint8_t*)0x7fff001fed13 = t421;
    *(uint8_t*)0x7fff001fed12 = t422;
    *(uint8_t*)0x7fff001fed11 = t423;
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
    *(uint8_t*)0x7fff001fed0f = t424;
    *(uint8_t*)0x7fff001fed0e = t425;
    *(uint8_t*)0x7fff001fed0d = t426;
    *(uint8_t*)0x7fff001fed0c = t427;
    *(uint8_t*)0x7fff001fed0b = t428;
    *(uint8_t*)0x7fff001fed0a = t429;
    *(uint8_t*)0x7fff001fed09 = t430;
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
    *(uint8_t*)0x7fff001fed77 = t431;
    *(uint8_t*)0x7fff001fed76 = t432;
    *(uint8_t*)0x7fff001fed75 = t433;
    *(uint8_t*)0x7fff001fed74 = t434;
    *(uint8_t*)0x7fff001fed73 = t435;
    *(uint8_t*)0x7fff001fed72 = t436;
    *(uint8_t*)0x7fff001fed71 = t437;
    *(uint64_t*)0x7fff001fed70 = v3037;

    // 0x141ff2e93: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t438;
    *(uint8_t*)0x7fff001fecee = t439;
    *(uint8_t*)0x7fff001feced = t440;
    *(uint8_t*)0x7fff001fecec = t441;
    *(uint8_t*)0x7fff001feceb = t442;
    *(uint8_t*)0x7fff001fecea = t443;
    *(uint8_t*)0x7fff001fece9 = t444;
    *(uint64_t*)0x7fff001fece8 = v3050;

    // 0x141ff2ea2: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t445;
    *(uint8_t*)0x7fff001fedce = t446;
    *(uint8_t*)0x7fff001fedcd = t447;
    *(uint8_t*)0x7fff001fedcc = t448;
    *(uint8_t*)0x7fff001fedcb = t449;
    *(uint8_t*)0x7fff001fedca = t450;
    *(uint8_t*)0x7fff001fedc9 = t451;
    *(uint64_t*)0x7fff001fedc8 = v3063;

    // 0x141ff2ea6: mov qword ptr [rsi + r13], r9
    *(uint8_t*)0x7fff001feccf = t452;
    *(uint8_t*)0x7fff001fecce = t453;
    *(uint8_t*)0x7fff001feccd = t454;
    *(uint8_t*)0x7fff001feccc = t455;
    *(uint8_t*)0x7fff001feccb = t456;
    *(uint8_t*)0x7fff001fecca = t457;
    *(uint8_t*)0x7fff001fecc9 = t458;
    *(uint64_t*)0x7fff001fecc8 = v2940;

    // 0x141ff2ec1: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xe5344b69eab53d81;

    // 0x141ff2ec4: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141ff2ed5: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xe5344b69eab53d82;

    // 0x141ff2edb: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2872;

    // 0x141ff2ee6: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3140;

    // 0x141ff2ef0: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2906;

    // 0x141ff2f5c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t459;
    *(uint8_t*)0x7fff001fee1e = t460;
    *(uint8_t*)0x7fff001fee1d = t461;
    *(uint8_t*)0x7fff001fee1c = t462;
    *(uint8_t*)0x7fff001fee1b = t463;
    *(uint8_t*)0x7fff001fee1a = t464;
    *(uint8_t*)0x7fff001fee19 = t465;
    *(uint64_t*)0x7fff001fee18 = v3292;

    // 0x141ff2f71: and r10d, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x141ff2f8c: cmp r11, rbx
    *(bytes<0>*)<sym> = t467;

    // 0x141ff2f8f: adc edi, r14d
    *(bytes<0>*)<sym> = t468;

    // 0x141ff2f95: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t469;
    *(uint8_t*)0x7fff001fedde = t470;
    *(uint8_t*)0x7fff001feddd = t471;
    *(uint8_t*)0x7fff001feddc = t472;
    *(uint8_t*)0x7fff001feddb = t473;
    *(uint8_t*)0x7fff001fedda = t474;
    *(uint8_t*)0x7fff001fedd9 = t475;
    *(uint64_t*)0x7fff001fedd8 = v3386;

    // 0x141ff2f99: cmp r11, rax
    *(bytes<0>*)<sym> = t476;

    // 0x141ff2f9c: sbb edi, r10d
    *(bytes<0>*)<sym> = t477;

    // 0x141ff2f9f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t478;
    *(uint8_t*)0x7fff001fedfe = t479;
    *(uint8_t*)0x7fff001fedfd = t480;
    *(uint8_t*)0x7fff001fedfc = t481;
    *(uint8_t*)0x7fff001fedfb = t482;
    *(uint8_t*)0x7fff001fedfa = t483;
    *(uint8_t*)0x7fff001fedf9 = t484;
    *(uint64_t*)0x7fff001fedf8 = v3413;

    // 0x141ff2fb0: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t485;
    *(uint8_t*)0x7fff001fecfe = t486;
    *(uint8_t*)0x7fff001fecfd = t487;
    *(uint8_t*)0x7fff001fecfc = t488;
    *(uint8_t*)0x7fff001fecfb = t489;
    *(uint8_t*)0x7fff001fecfa = t490;
    *(uint8_t*)0x7fff001fecf9 = t491;
    *(uint64_t*)0x7fff001fecf8 = v3441;

    // 0x141ff2fcb: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001ff02f = t492;
    *(uint8_t*)0x7fff001ff02e = t493;
    *(uint8_t*)0x7fff001ff02d = t494;
    *(uint8_t*)0x7fff001ff02c = t495;
    *(uint8_t*)0x7fff001ff02b = t496;
    *(uint8_t*)0x7fff001ff02a = t497;
    *(uint8_t*)0x7fff001ff029 = t498;
    *(uint64_t*)0x7fff001ff028 = v3473;

    // 0x141ff3037: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2891;

    // 0x141ff3048: mov qword ptr [r8 + rcx], rdx
    *(uint8_t*)0x7fff001ff027 = t499;
    *(uint8_t*)0x7fff001ff026 = t500;
    *(uint8_t*)0x7fff001ff025 = t501;
    *(uint8_t*)0x7fff001ff024 = t502;
    *(uint8_t*)0x7fff001ff023 = t503;
    *(uint8_t*)0x7fff001ff022 = t504;
    *(uint8_t*)0x7fff001ff021 = t505;
    *(uint64_t*)0x7fff001ff020 = v3621;

    // 0x141ff30c9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd15c61f1fad50cab;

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
    *(bytes<0>*)<sym> = 0xd15c61f1fad50cac;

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
    *(uint8_t*)0x7fff001fedef = v1039;
    *(uint8_t*)0x7fff001fedee = v1037;
    *(uint8_t*)0x7fff001feded = v1035;
    *(uint8_t*)0x7fff001fedec = v1033;
    *(uint8_t*)0x7fff001fedeb = v1031;
    *(uint8_t*)0x7fff001fedea = v1029;
    *(uint8_t*)0x7fff001fede9 = v1027;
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
    *(bytes<0>*)<sym> = t506;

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
    *(bytes<0>*)<sym> = t507;

    // 0x141ff32e2: adc r15d, 0
    *(bytes<0>*)<sym> = t508;

    // 0x141ff32e6: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141ff32ea: adc r15d, -1
    *(bytes<0>*)<sym> = t509;

    // 0x141ff335f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t510;

    // 0x141ff3391: and eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t511;

    // 0x141ff33a6: cmp r9, rcx
    *(bytes<0>*)<sym> = t512;

    // 0x141ff33ba: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t513;
    *(uint8_t*)0x7fff001fedfe = t514;
    *(uint8_t*)0x7fff001fedfd = t515;
    *(uint8_t*)0x7fff001fedfc = t516;
    *(uint8_t*)0x7fff001fedfb = t517;
    *(uint8_t*)0x7fff001fedfa = t518;
    *(uint8_t*)0x7fff001fedf9 = t519;
    *(uint64_t*)0x7fff001fedf8 = v4562;

    // 0x141ff33ea: cmp r10, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x141ff33f5: and ecx, edi
    *(bytes<0>*)<sym> = t521;

    // 0x141ff33f7: and ecx, eax
    *(bytes<0>*)<sym> = t522;

    // 0x141ff33f9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t523;
    *(uint8_t*)0x7fff001fee1e = t524;
    *(uint8_t*)0x7fff001fee1d = t525;
    *(uint8_t*)0x7fff001fee1c = t526;
    *(uint8_t*)0x7fff001fee1b = t527;
    *(uint8_t*)0x7fff001fee1a = t528;
    *(uint8_t*)0x7fff001fee19 = t529;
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
    *(uint8_t*)0x7fff001fed57 = v1039;
    *(uint8_t*)0x7fff001fed56 = v1037;
    *(uint8_t*)0x7fff001fed55 = v1035;
    *(uint8_t*)0x7fff001fed54 = v1033;
    *(uint8_t*)0x7fff001fed53 = v1031;
    *(uint8_t*)0x7fff001fed52 = v1029;
    *(uint8_t*)0x7fff001fed51 = v1027;
    *(uint64_t*)0x7fff001fed50 = v5112;

    // 0x141ff35eb: cmp r10, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x141ff35f1: and eax, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x141ff36eb: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141ff36f9: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5773;

    // 0x141ff3720: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t532;
    *(uint8_t*)0x7fff001fee2e = t532;

    // 0x141ff372a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5828;

    // 0x141ff3875: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6224;

    // 0x141ff3890: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6252;

    // 0x141ff38c3: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t533;
    *(uint8_t*)0x7fff001fee06 = t534;
    *(uint8_t*)0x7fff001fee05 = t535;
    *(uint8_t*)0x7fff001fee04 = t536;
    *(uint8_t*)0x7fff001fee03 = t537;
    *(uint8_t*)0x7fff001fee02 = t538;
    *(uint8_t*)0x7fff001fee01 = t539;
    *(uint64_t*)0x7fff001fee00 = v6323;

    // 0x141ff390f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t540;
    *(uint8_t*)0x7fff001fed5e = t541;
    *(uint8_t*)0x7fff001fed5d = t542;
    *(uint8_t*)0x7fff001fed5c = t543;
    *(uint8_t*)0x7fff001fed5b = t544;
    *(uint8_t*)0x7fff001fed5a = t545;
    *(uint8_t*)0x7fff001fed59 = t546;
    *(uint64_t*)0x7fff001fed58 = v6420;

    // 0x141ff391f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6444;

    // 0x141ff3941: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6493;

    // 0x141ff3983: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t547;
    *(uint8_t*)0x7fff001fede6 = t548;
    *(uint8_t*)0x7fff001fede5 = t549;
    *(uint8_t*)0x7fff001fede4 = t550;
    *(uint8_t*)0x7fff001fede3 = t551;
    *(uint8_t*)0x7fff001fede2 = t552;
    *(uint8_t*)0x7fff001fede1 = t553;
    *(uint64_t*)0x7fff001fede0 = v6584;

    // 0x141ff3a16: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff3a53: cmp r15, r14
    *(bytes<0>*)<sym> = v6645;

    // 0x141ff3a59: cmp rdx, r14
    *(bytes<0>*)<sym> = v6687;

    // 0x141ff3a74: cmp rbx, rsi
    *(bytes<0>*)<sym> = v6742;

    // 0x141ff3ab6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6758;

    // 0x141ff3b57: mov edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t554;

    // 0x141ff3bc3: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7331;

    // 0x141ff3c2d: xor eax, r8d
    *(bytes<0>*)<sym> = t555;

    // 0x141ff3c30: imul eax, edx
    *(bytes<0>*)<sym> = t556;

    // 0x141ff3c36: xor ecx, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x141ff3c39: imul ecx, esi
    *(bytes<0>*)<sym> = t558;

    // 0x141ff3c3c: xor ecx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141ff3c44: mov r9d, eax
    *(bytes<0>*)<sym> = t560;

    // 0x141ff3c4e: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t560;

    // 0x141ff3c61: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff3c6b: cmp r8b, sil
    *(bytes<0>*)<sym> = t561;

    // 0x141ff3c8a: mov ecx, edx
    *(bytes<0>*)<sym> = t562;

    // 0x141ff3ca7: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v7654;

    // 0x141ff3cdd: cmp rdx, qword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = v7714;

    // 0x141ff3ced: cmp rdx, rsi
    *(bytes<0>*)<sym> = v7714;

    // 0x141ff3cfe: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t563;
    *(uint8_t*)0x7fff001fee46 = t564;
    *(uint8_t*)0x7fff001fee45 = t565;
    *(uint8_t*)0x7fff001fee44 = t566;
    *(uint8_t*)0x7fff001fee43 = t567;
    *(uint8_t*)0x7fff001fee42 = t568;
    *(uint8_t*)0x7fff001fee41 = t569;
    *(uint64_t*)0x7fff001fee40 = v7769;

    // 0x141ff3d01: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t570;
    *(uint8_t*)0x7fff001fee4e = t571;
    *(uint8_t*)0x7fff001fee4d = t572;
    *(uint8_t*)0x7fff001fee4c = t573;
    *(uint8_t*)0x7fff001fee4b = t574;
    *(uint8_t*)0x7fff001fee4a = t575;
    *(uint8_t*)0x7fff001fee49 = t576;
    *(uint64_t*)0x7fff001fee48 = v7190;

    // 0x141ff3d55: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t577;
    *(uint8_t*)0x7fff001fee76 = t578;
    *(uint8_t*)0x7fff001fee75 = t579;
    *(uint8_t*)0x7fff001fee74 = t580;
    *(uint8_t*)0x7fff001fee73 = t435;
    *(uint8_t*)0x7fff001fee72 = t436;
    *(uint8_t*)0x7fff001fee71 = t437;
    *(uint64_t*)0x7fff001fee70 = v7876;

    // 0x141ff3d6d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7906;

    // 0x141ff3d9d: movzx r14d, cl
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x141ff3dd0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8021;

    // 0x141ff3e0b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t583;
    *(uint8_t*)0x7fff001fedce = t584;
    *(uint8_t*)0x7fff001fedcd = t585;
    *(uint8_t*)0x7fff001fedcc = t586;
    *(uint8_t*)0x7fff001fedcb = t587;
    *(uint8_t*)0x7fff001fedca = t588;
    *(uint8_t*)0x7fff001fedc9 = t589;
    *(uint64_t*)0x7fff001fedc8 = v8112;

    // 0x141ff3e2e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8158;

    // 0x141ff3e9b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8274;

    // 0x141ff3ef4: mov qword ptr [r10 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t590;
    *(uint8_t*)0x7fff001fee8e = t591;
    *(uint8_t*)0x7fff001fee8d = t592;
    *(uint8_t*)0x7fff001fee8c = t593;
    *(uint8_t*)0x7fff001fee8b = t594;
    *(uint8_t*)0x7fff001fee8a = t595;
    *(uint8_t*)0x7fff001fee89 = t596;
    *(uint64_t*)0x7fff001fee88 = v8372;

    // 0x141ff3f11: mov qword ptr [r10 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t597;
    *(uint8_t*)0x7fff001feece = t598;
    *(uint8_t*)0x7fff001feecd = t599;
    *(uint8_t*)0x7fff001feecc = t600;
    *(uint8_t*)0x7fff001feecb = t601;
    *(uint8_t*)0x7fff001feeca = t602;
    *(uint8_t*)0x7fff001feec9 = t603;
    *(uint64_t*)0x7fff001feec8 = v8405;

    // 0x141ff3f59: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t604;
    *(uint8_t*)0x7fff001fef2e = t605;
    *(uint8_t*)0x7fff001fef2d = t606;
    *(uint8_t*)0x7fff001fef2c = t607;
    *(uint8_t*)0x7fff001fef2b = t608;
    *(uint8_t*)0x7fff001fef2a = t609;
    *(uint8_t*)0x7fff001fef29 = t610;
    *(uint64_t*)0x7fff001fef28 = v8485;

    // 0x141ff3f64: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8506;

    // 0x141ff3f87: mov qword ptr [rsi + 0x108], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8537;

    // 0x141ff3faa: mov qword ptr [rsi + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8568;

    // 0x141ff3fcd: mov qword ptr [rsi + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t611;
    *(uint8_t*)0x7fff001fef96 = t612;
    *(uint8_t*)0x7fff001fef95 = t613;
    *(uint8_t*)0x7fff001fef94 = t614;
    *(uint8_t*)0x7fff001fef93 = t615;
    *(uint8_t*)0x7fff001fef92 = t616;
    *(uint8_t*)0x7fff001fef91 = t617;
    *(uint64_t*)0x7fff001fef90 = v8599;

    // 0x141ff3ff9: mov qword ptr [rsi + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t618;
    *(uint8_t*)0x7fff001fef9e = t619;
    *(uint8_t*)0x7fff001fef9d = t620;
    *(uint8_t*)0x7fff001fef9c = t621;
    *(uint8_t*)0x7fff001fef9b = t622;
    *(uint8_t*)0x7fff001fef9a = t623;
    *(uint8_t*)0x7fff001fef99 = t624;
    *(uint64_t*)0x7fff001fef98 = v8664;

    // 0x141ff4007: mov qword ptr [rsi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t625;
    *(uint8_t*)0x7fff001fefb6 = t626;
    *(uint8_t*)0x7fff001fefb5 = t627;
    *(uint8_t*)0x7fff001fefb4 = t628;
    *(uint8_t*)0x7fff001fefb3 = t629;
    *(uint8_t*)0x7fff001fefb2 = t630;
    *(uint8_t*)0x7fff001fefb1 = t631;
    *(uint64_t*)0x7fff001fefb0 = v8691;

    // 0x141ff4029: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t632;
    *(uint8_t*)0x7fff001fefde = t633;
    *(uint8_t*)0x7fff001fefdd = t634;
    *(uint8_t*)0x7fff001fefdc = t635;
    *(uint8_t*)0x7fff001fefdb = t636;
    *(uint8_t*)0x7fff001fefda = t637;
    *(uint8_t*)0x7fff001fefd9 = t638;
    *(uint64_t*)0x7fff001fefd8 = v8730;

    // 0x1403dce18: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x1403dce1d;

    // 0x1403dce25: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x1403dce29;

    // 0x15ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
