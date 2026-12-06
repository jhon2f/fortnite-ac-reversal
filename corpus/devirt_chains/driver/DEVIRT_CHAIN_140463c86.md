# Devirtualized pseudocode — chain driver_140463c86

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140463c86` |
| seed | `0x300c36a6e176eb80` |
| insns_emulated | `1248` |
| expected_insns | `1104` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1072 |
| raw mem_writes | 1802 |
| stmts after lifting | 2874 |
| constant-only writes before fold | 1649 |
| constant-only writes after fold  | 1649 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 934 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x4a8eb5997fc69a3d
   r13 = 0x0
   rsp = 0x7fff001fedf0
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2896 - v2857)
    t2 = (v2898 - v3163)
    t3 = (v3178 + v3170)
    t4 = (v3197 - v2857)
    t5 = (v3210 + v3190)
    t6 = (v3218 - v3163)
    t7 = (v3230 - v3226)
    t8 = (v3246 + v3238)
    t9 = (v3163 + v2857)
   t10 = (v3256 + v3226)
   t11 = (v3288 >> 0x23)
   t12 = (0x10 + v3018)
   t13 = (v3297 & v3299)
   t14 = zext<?>(v3316)
   t15 = (v3317 << 0x23)
   t16 = (v3325 | v3301)
   t17 = (v3339 - v3332)
   t18 = (v3383 - v3018)
   t19 = (v3436 - v3016)
   t20 = (v3438 - v3429)
   t21 = (v3454 + v3446)
   t22 = (v3429 + v3016)
   t23 = (v3537 + v3533)
   t24 = (v3016 - v2894)
   t25 = (v3760 + v3753)
   t26 = (v3776 + v3768)
   t27 = (v4322 ^ v4318)
   t28 = (v4324 * v4318)
   t29 = (v4335 >> 0x3c)
   t30 = (v4344 >> 0x20)
   t31 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t32 = (v4353 ^ v4331)
   t33 = (v4369 ^ v4367)
   t34 = (v4371 * v4367)
   t35 = (v4382 >> 0x3c)
   t36 = (v4391 >> 0x20)
   t37 = (v4393 >> (zext<64>(extract<7:0>(v4384)) & 0x3f))
   t38 = (v4360 * v4318)
   t39 = (v4400 ^ v4378)
   t40 = (v4411 * v4367)
   t41 = (v4426 ^ v4424)
   t42 = (v4428 * v4424)
   t43 = (v4439 >> 0x3c)
   t44 = (v4448 >> 0x20)
   t45 = (v4450 >> (zext<64>(extract<7:0>(v4441)) & 0x3f))
   t46 = (v4457 ^ v4435)
   t47 = (v4464 * v4424)
   t48 = (v4471 ^ v4407)
   t49 = (v4482 ^ v4475)
   t50 = (v4493 ^ v4491)
   t51 = (v4495 * v4491)
   t52 = (v4506 >> 0x3c)
   t53 = (v4515 >> 0x20)
   t54 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
   t55 = (v4524 ^ v4502)
   t56 = (v4531 * v4491)
   t57 = (v4538 ^ v4407)
   t58 = (v4549 ^ v4542)
   t59 = (v4422 ^ v4407)
   t60 = (v4591 + v4573)
   t61 = (v4551 | v4484)
   t62 = concat(0x0, ((v4613 == 1) ? 0x1 : 0x0))
   t63 = (v4619 ^ v4617)
   t64 = (v4621 * v4617)
   t65 = (v4632 >> 0x3c)
   t66 = (v4641 >> 0x20)
   t67 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t68 = (v4650 ^ v4628)
   t69 = (v4657 * v4617)
   t70 = (v4664 ^ v4407)
   t71 = concat(0x0, ((v4690 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4736)
   t73 = (v4593 * v4737)
   t74 = (v4843 - v4817)
   t75 = concat(extract<63:8>(v4737), 0x0)
   t76 = (v4853 + v4817)
   t77 = (v5109 - v5116)
   t78 = (v5132 + v5124)
   t79 = zext<?>(v5142)
   t80 = concat(extract<63:8>(v5143), 0x0)
   t81 = (v5185 ^ v5183)
   t82 = (v5187 * v5183)
   t83 = (v5198 >> 0x3c)
   t84 = (v5207 >> 0x20)
   t85 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
   t86 = (v5216 ^ v5194)
   t87 = (v5231 * v5183)
   t88 = (v5244 ^ v5242)
   t89 = (v5246 * v5242)
   t90 = (v5257 >> 0x3c)
   t91 = (v5266 >> 0x20)
   t92 = (v5268 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
   t93 = (v5275 ^ v5253)
   t94 = (v5282 * v5242)
   t95 = (v5238 ^ v5289)
   t96 = (v5300 ^ v5293)
   t97 = (v5311 ^ v5309)
   t98 = (v5313 * v5309)
   t99 = (v5324 >> 0x3c)
  t100 = (v5333 >> 0x20)
  t101 = (v5335 >> (zext<64>(extract<7:0>(v5326)) & 0x3f))
  t102 = (v5342 ^ v5320)
  t103 = (v5349 * v5309)
  t104 = (v5356 ^ v5289)
  t105 = (v5369 ^ v5367)
  t106 = (v5373 * v5367)
  t107 = (v5384 >> 0x3c)
  t108 = (v5393 >> 0x20)
  t109 = (v5395 >> (zext<64>(extract<7:0>(v5386)) & 0x3f))
  t110 = (v5409 ^ v5360)
  t111 = (v5411 | v5302)
  t112 = (v5402 ^ v5380)
  t113 = (v5425 * v5367)
  t114 = (v5432 ^ v5289)
  t115 = (v5443 ^ v5436)
  t116 = (v5463 - v5223)
  t117 = (v5445 | v5418)
  t118 = concat(0x0, ((v5502 == 1) ? 0x1 : 0x0))
  t119 = (v5508 ^ v5506)
  t120 = (v5510 * v5506)
  t121 = (v5521 >> 0x3c)
  t122 = (v5530 >> 0x20)
  t123 = (v5532 >> (zext<64>(extract<7:0>(v5523)) & 0x3f))
  t124 = (v5539 ^ v5517)
  t125 = (v5546 * v5506)
  t126 = (v5553 ^ v5289)
  t127 = (v5575 - v5223)
  t128 = (v5593 + v5585)
  t129 = (v5763 - v5755)
  t130 = (v6079 - v5223)
  t131 = (v6113 + v6105)
  t132 = (v5755 + v2792)
  t133 = (v6131 + v6177)
  t134 = (v6235 - v6233)
  t135 = (v6245 * v6237)
  t136 = (v6233 + v6247)
  t137 = (v6279 - v6271)
  t138 = (v6271 + v6289)
  t139 = (v6223 & v6301)
  t140 = (v6319 >> 0x25)
  t141 = zext<?>(v6339)
  t142 = zext<?>(v6355)
  t143 = zext<?>(v6379)
  t144 = (v6380 << 0x25)
  t145 = -(v6293)
  t146 = (v6395 + v6388)
  t147 = (v6289 + v6247)
  t148 = (v6419 - v6411)
  t149 = (v6536 - v6538)
  t150 = (v6538 + v6548)
  t151 = -(v6552)
  t152 = -(v6598)
  t153 = -(v6663)
  t154 = -(v6698)
  t155 = -(v6928)
  t156 = (v6210 - v2936)
  t157 = (v6961 - v6511)
  t158 = (v6977 + v6969)
  t159 = concat(extract<63:8>(v6928), 0x0)
  t160 = -(v7058)
  t161 = -(v7104)
  t162 = concat(extract<63:8>(v7118), 0x0)
  t163 = (v7190 | v7204)
  t164 = (v7298 & v7300)
  t165 = (v7302 + v7302)
  t166 = (v7317 + v7300)
  t167 = (v7319 - v7309)
  t168 = (v7337 & v7339)
  t169 = (v7327 & v7339)
  t170 = (v7355 >> 0x23)
  t171 = (v7364 >> 0x22)
  t172 = zext<?>(v7373)
  t173 = zext<?>(v7389)
  t174 = (v7329 & v7339)
  t175 = zext<?>(v7413)
  t176 = zext<?>(v7422)
  t177 = (v7423 << 0x23)
  t178 = (v7431 | v7398)
  t179 = (v7445 - v7438)
  t180 = (v7447 * v7204)
  t181 = (v7438 + v7466)
  t182 = zext<?>(v7491)
  t183 = zext<?>(v7494)
  t184 = zext<?>(v7502)
  t185 = zext<?>(v7505)
  t186 = zext<?>(v7513)
  t187 = zext<?>(v7522)
  t188 = zext<?>(v7525)
  t189 = zext<?>(v7533)
  t190 = zext<?>(v7542)
  t191 = zext<?>(v7545)
  t192 = zext<?>(v7554)
  t193 = (v7562 >> 0x16)
  t194 = zext<?>(v7571)
  t195 = zext<?>(v7574)
  t196 = (v7582 >> 0x15)
  t197 = zext<?>(v7591)
  t198 = concat(0x0, (((~(v7608) & ~(v7612)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v7624)
  t200 = zext<?>(v7635)
  t201 = zext<?>(v7644)
  t202 = (v7645 << 0x16)
  t203 = (v7555 | v7655)
  t204 = zext<?>(v7669)
  t205 = zext<?>(v7677)
  t206 = (v7685 >> 0x2c)
  t207 = (v7300 >> 0x2b)
  t208 = zext<?>(v7701)
  t209 = zext<?>(v7709)
  t210 = zext<?>(v7718)
  t211 = concat(0x0, ((v7739 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7743)
  t213 = concat(0x0, (((~(v7760) & ~(v7764)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v7768)
  t215 = zext<?>(v7776)
  t216 = zext<?>(v7983)
  t217 = zext<?>(v7992)
  t218 = (v8001 & v7662)
  t219 = zext<?>(v8010)
  t220 = (v8011 << 0x2c)
  t221 = (v8003 - v7481)
  t222 = (v8026 + v8019)
  t223 = (v8046 - v7481)
  t224 = (v7481 + v8042)
  t225 = (v8048 - v8042)
  t226 = (v8042 + v7466)
  t227 = (v8080 - v8072)
  t228 = (v8151 * v7234)
  t229 = (v8165 * v8139)
  t230 = extract<127:64>((zext<?>(v8165) * 0x874042814e479db4))
  t231 = (v8168 + v8163)
  t232 = (v8167 + v8137)
  t233 = (v8172 + zext<?>(v8182))
  t234 = (v8220 - v8218)
  t235 = (v8230 + v8222)
  t236 = (v8218 + v8246)
  t237 = -(v8256)
  t238 = (v8276 + v8266)
  t239 = (v8286 + v8274)
  t240 = (v8406 * v8414)
  t241 = (v8420 * v8414)
  t242 = (v8426 + v8422)
  t243 = (v8422 - v8436)
  t244 = (v8464 + v8454)
  t245 = (v8486 + v8478)
  t246 = (v8508 + v8500)
  t247 = (v8522 + v8365)
  t248 = (v8524 + v8436)
  t249 = (v8572 + v8564)
  t250 = (v8574 + v7794)
  t251 = zext<?>(v8674)
  t252 = (v8672 * v8888)
  t253 = (v8894 >> 0x20)
  t254 = (v8903 >> 0x3c)
  t255 = (v8896 >> (zext<64>(extract<7:0>(v8905)) & 0x3f))
  t256 = (v8912 ^ v8890)
  t257 = (v8921 * v8888)
  t258 = (v8928 ^ v8884)
  t259 = (v8939 * v8932)
  t260 = (v8945 ^ v8941)
  t261 = concat(extract<63:8>(v8947), 0x0)
  t262 = concat(extract<63:8>(v8947), 0x8)
  t263 = extract<63:56>(v2048)
  t264 = extract<55:48>(v2048)
  t265 = extract<47:40>(v2048)
  t266 = extract<39:32>(v2048)
  t267 = extract<31:24>(v2048)
  t268 = extract<23:16>(v2048)
  t269 = extract<15:8>(v2048)
  t270 = extract<63:56>(v2050)
  t271 = extract<55:48>(v2050)
  t272 = extract<47:40>(v2050)
  t273 = extract<39:32>(v2050)
  t274 = extract<31:24>(v2050)
  t275 = extract<23:16>(v2050)
  t276 = extract<15:8>(v2050)
  t277 = extract<63:56>(v2054)
  t278 = extract<55:48>(v2054)
  t279 = extract<47:40>(v2054)
  t280 = extract<39:32>(v2054)
  t281 = extract<31:24>(v2054)
  t282 = extract<23:16>(v2054)
  t283 = extract<15:8>(v2054)
  t284 = extract<63:56>(v2058)
  t285 = extract<55:48>(v2058)
  t286 = extract<47:40>(v2058)
  t287 = extract<39:32>(v2058)
  t288 = extract<31:24>(v2058)
  t289 = extract<23:16>(v2058)
  t290 = extract<15:8>(v2058)
  t291 = extract<63:56>(v2056)
  t292 = extract<55:48>(v2056)
  t293 = extract<47:40>(v2056)
  t294 = extract<39:32>(v2056)
  t295 = extract<31:24>(v2056)
  t296 = extract<23:16>(v2056)
  t297 = extract<15:8>(v2056)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2053)
  t306 = extract<55:48>(v2053)
  t307 = extract<47:40>(v2053)
  t308 = extract<39:32>(v2053)
  t309 = extract<31:24>(v2053)
  t310 = extract<23:16>(v2053)
  t311 = extract<15:8>(v2053)
  t312 = extract<63:56>(v2055)
  t313 = extract<55:48>(v2055)
  t314 = extract<47:40>(v2055)
  t315 = extract<39:32>(v2055)
  t316 = extract<31:24>(v2055)
  t317 = extract<23:16>(v2055)
  t318 = extract<15:8>(v2055)
  t319 = extract<63:56>(v2057)
  t320 = extract<55:48>(v2057)
  t321 = extract<47:40>(v2057)
  t322 = extract<39:32>(v2057)
  t323 = extract<31:24>(v2057)
  t324 = extract<23:16>(v2057)
  t325 = extract<15:8>(v2057)
  t326 = extract<63:56>(v2403)
  t327 = extract<55:48>(v2403)
  t328 = extract<47:40>(v2403)
  t329 = extract<39:32>(v2403)
  t330 = extract<31:24>(v2403)
  t331 = extract<23:16>(v2403)
  t332 = extract<15:8>(v2403)
  t333 = extract<63:56>(v2059)
  t334 = extract<55:48>(v2059)
  t335 = extract<47:40>(v2059)
  t336 = extract<39:32>(v2059)
  t337 = extract<31:24>(v2059)
  t338 = extract<23:16>(v2059)
  t339 = extract<15:8>(v2059)
  t340 = extract<63:56>(v2049)
  t341 = extract<55:48>(v2049)
  t342 = extract<47:40>(v2049)
  t343 = extract<39:32>(v2049)
  t344 = extract<31:24>(v2049)
  t345 = extract<23:16>(v2049)
  t346 = extract<15:8>(v2049)
  t347 = extract<63:56>(v2805)
  t348 = extract<55:48>(v2805)
  t349 = extract<47:40>(v2805)
  t350 = extract<39:32>(v2805)
  t351 = extract<31:24>(v2805)
  t352 = extract<23:16>(v2805)
  t353 = extract<15:8>(v2805)
  t354 = extract<63:56>(v2818)
  t355 = extract<55:48>(v2818)
  t356 = extract<47:40>(v2818)
  t357 = extract<39:32>(v2818)
  t358 = extract<31:24>(v2818)
  t359 = extract<23:16>(v2818)
  t360 = extract<15:8>(v2818)
  t361 = extract<63:56>(v2844)
  t362 = extract<55:48>(v2844)
  t363 = extract<47:40>(v2844)
  t364 = extract<39:32>(v2844)
  t365 = extract<31:24>(v2844)
  t366 = extract<23:16>(v2844)
  t367 = extract<15:8>(v2844)
  t368 = extract<63:56>(v2923)
  t369 = extract<55:48>(v2923)
  t370 = extract<47:40>(v2923)
  t371 = extract<39:32>(v2923)
  t372 = extract<31:24>(v2923)
  t373 = extract<23:16>(v2923)
  t374 = extract<15:8>(v2923)
  t375 = extract<63:56>(v2977)
  t376 = extract<55:48>(v2977)
  t377 = extract<47:40>(v2977)
  t378 = extract<39:32>(v2977)
  t379 = extract<31:24>(v2977)
  t380 = extract<23:16>(v2977)
  t381 = extract<15:8>(v2977)
  t382 = extract<63:56>(v3003)
  t383 = extract<55:48>(v3003)
  t384 = extract<47:40>(v3003)
  t385 = extract<39:32>(v3003)
  t386 = extract<31:24>(v3003)
  t387 = extract<23:16>(v3003)
  t388 = extract<15:8>(v3003)
  t389 = extract<63:56>(v3046)
  t390 = extract<55:48>(v3046)
  t391 = extract<47:40>(v3046)
  t392 = extract<39:32>(v3046)
  t393 = extract<31:24>(v3046)
  t394 = extract<23:16>(v3046)
  t395 = extract<15:8>(v3046)
  t396 = extract<63:56>(v2857)
  t397 = extract<55:48>(v2857)
  t398 = extract<47:40>(v2857)
  t399 = extract<39:32>(v2857)
  t400 = extract<31:24>(v2857)
  t401 = extract<23:16>(v2857)
  t402 = extract<15:8>(v2857)
  t403 = (v3301 - 0x10)
  t404 = (extract<31:0>(v3290) + zext<?>(v3310))
  t405 = extract<63:56>(v3018)
  t406 = extract<55:48>(v3018)
  t407 = extract<47:40>(v3018)
  t408 = extract<39:32>(v3018)
  t409 = extract<31:24>(v3018)
  t410 = extract<23:16>(v3018)
  t411 = extract<15:8>(v3018)
  t412 = extract<63:56>(v3016)
  t413 = extract<55:48>(v3016)
  t414 = extract<47:40>(v3016)
  t415 = extract<39:32>(v3016)
  t416 = extract<31:24>(v3016)
  t417 = extract<23:16>(v3016)
  t418 = extract<15:8>(v3016)
  t419 = extract<63:56>(v4573)
  t420 = extract<55:48>(v4573)
  t421 = extract<47:40>(v4573)
  t422 = extract<39:32>(v4573)
  t423 = extract<31:24>(v4573)
  t424 = extract<23:16>(v4573)
  t425 = extract<15:8>(v4573)
  t426 = (v4668 - v4675)
  t427 = (extract<31:0>(v4692) & extract<31:0>(v4615))
  t428 = extract<63:56>(v4737)
  t429 = extract<55:48>(v4737)
  t430 = extract<47:40>(v4737)
  t431 = extract<39:32>(v4737)
  t432 = extract<31:24>(v4736)
  t433 = extract<23:16>(v4736)
  t434 = extract<15:8>(v4736)
  t435 = extract<31:0>(v4968)
  t436 = extract<63:56>(v5557)
  t437 = extract<55:48>(v5557)
  t438 = extract<47:40>(v5557)
  t439 = extract<39:32>(v5557)
  t440 = extract<31:24>(v5557)
  t441 = extract<23:16>(v5557)
  t442 = extract<15:8>(v5557)
  t443 = extract<63:56>(v5944)
  t444 = extract<55:48>(v5944)
  t445 = extract<47:40>(v5944)
  t446 = extract<39:32>(v5944)
  t447 = extract<31:24>(v5944)
  t448 = extract<23:16>(v5944)
  t449 = extract<15:8>(v5944)
  t450 = extract<63:56>(v6187)
  t451 = extract<55:48>(v6187)
  t452 = extract<47:40>(v6187)
  t453 = extract<39:32>(v6187)
  t454 = extract<31:24>(v6187)
  t455 = extract<23:16>(v6187)
  t456 = extract<15:8>(v6187)
  t457 = extract<31:0>(v6321)
  t458 = (extract<31:0>(v6321) + zext<?>(v6349))
  t459 = (v6355 - (v6339 + zext<?>(v6373)))
  t460 = extract<63:56>(v6488)
  t461 = extract<55:48>(v6488)
  t462 = extract<47:40>(v6488)
  t463 = extract<39:32>(v6488)
  t464 = extract<31:24>(v6488)
  t465 = extract<23:16>(v6488)
  t466 = extract<15:8>(v6488)
  t467 = extract<63:56>(v6679)
  t468 = extract<55:48>(v6679)
  t469 = extract<47:40>(v6679)
  t470 = extract<39:32>(v6679)
  t471 = extract<31:24>(v6679)
  t472 = extract<23:16>(v6679)
  t473 = extract<15:8>(v6679)
  t474 = extract<63:56>(v6714)
  t475 = extract<55:48>(v6714)
  t476 = extract<47:40>(v6714)
  t477 = extract<39:32>(v6714)
  t478 = extract<31:24>(v6714)
  t479 = extract<23:16>(v6714)
  t480 = extract<15:8>(v6714)
  t481 = extract<63:56>(v6942)
  t482 = extract<55:48>(v6942)
  t483 = extract<47:40>(v6942)
  t484 = extract<39:32>(v6942)
  t485 = extract<31:24>(v6942)
  t486 = extract<23:16>(v6942)
  t487 = extract<15:8>(v6942)
  t488 = extract<63:56>(v7083)
  t489 = extract<55:48>(v7083)
  t490 = extract<47:40>(v7083)
  t491 = extract<39:32>(v7083)
  t492 = extract<31:24>(v7083)
  t493 = extract<23:16>(v7083)
  t494 = extract<15:8>(v7083)
  t495 = extract<63:56>(v7118)
  t496 = extract<55:48>(v7118)
  t497 = extract<47:40>(v7118)
  t498 = extract<39:32>(v7118)
  t499 = extract<31:24>(v7118)
  t500 = extract<23:16>(v7118)
  t501 = extract<15:8>(v7118)
  t502 = (extract<31:0>(v7366) & 0x5a6c49b)
  t503 = (v7348 - v7341)
  t504 = (extract<31:0>(v7357) + zext<?>(v7383))
  t505 = (v7348 - v7398)
  t506 = (v7389 - (v7373 + zext<?>(v7407)))
  t507 = (v7413 + 0x12d3624d)
  t508 = extract<63:56>(v7447)
  t509 = extract<55:48>(v7447)
  t510 = extract<47:40>(v7447)
  t511 = extract<39:32>(v7447)
  t512 = extract<31:24>(v7447)
  t513 = extract<23:16>(v7447)
  t514 = extract<15:8>(v7447)
  t515 = extract<63:56>(v7466)
  t516 = extract<55:48>(v7466)
  t517 = extract<47:40>(v7466)
  t518 = extract<39:32>(v7466)
  t519 = extract<31:24>(v7466)
  t520 = extract<23:16>(v7466)
  t521 = extract<15:8>(v7466)
  t522 = extract<31:0>(v7300)
  t523 = (v7491 & 0x3fffff)
  t524 = (v7502 & 0x18bda6)
  t525 = (v7505 + v7505)
  t526 = extract<31:0>((0x38bda6 + v7300))
  t527 = (v7522 & 0x3fffff)
  t528 = -(v7513)
  t529 = extract<31:0>((v7300 + v7534))
  t530 = (v7542 + 0x38bda6)
  t531 = (v7545 & 0x3fffff)
  t532 = extract<31:0>(v7564)
  t533 = (v7571 & 0x3fffff)
  t534 = (extract<31:0>(v7584) & 0x395647)
  t535 = (v7554 - v7525)
  t536 = (v7525 - v7494)
  t537 = ((extract<31:0>(v7564) + 0x1cab23) + zext<?>(v7618))
  t538 = (v7624 - v7591)
  t539 = (v7635 - extract<31:0>(v7614))
  t540 = (v7644 & 0x3fffff)
  t541 = (v7624 & 0x3fffff)
  t542 = (extract<31:0>(v7694) & 0x79b4)
  t543 = (v7591 + extract<31:0>(v7614))
  t544 = -(v7709)
  t545 = (v7718 & 0x3fffff)
  t546 = (extract<31:0>(v7741) & extract<31:0>(v7614))
  t547 = (v7669 - v7677)
  t548 = (extract<31:0>(v7766) | v7743)
  t549 = (v7768 | v7701)
  t550 = (v7677 - v7574)
  t551 = extract<63:56>(v7794)
  t552 = extract<55:48>(v7794)
  t553 = extract<47:40>(v7794)
  t554 = extract<39:32>(v7794)
  t555 = extract<31:24>(v7794)
  t556 = extract<23:16>(v7794)
  t557 = extract<15:8>(v7794)
  t558 = extract<63:56>(v7807)
  t559 = extract<55:48>(v7807)
  t560 = extract<47:40>(v7807)
  t561 = extract<39:32>(v7807)
  t562 = extract<31:24>(v7807)
  t563 = extract<23:16>(v7807)
  t564 = extract<15:8>(v7807)
  t565 = extract<63:56>(v6618)
  t566 = extract<55:48>(v6618)
  t567 = extract<47:40>(v6618)
  t568 = extract<39:32>(v6618)
  t569 = extract<31:24>(v6618)
  t570 = extract<23:16>(v6618)
  t571 = extract<15:8>(v6618)
  t572 = extract<63:56>(v7844)
  t573 = extract<55:48>(v7844)
  t574 = extract<47:40>(v7844)
  t575 = extract<39:32>(v7844)
  t576 = extract<31:24>(v7844)
  t577 = extract<23:16>(v7844)
  t578 = extract<15:8>(v7844)
  t579 = extract<63:56>(v7857)
  t580 = extract<55:48>(v7857)
  t581 = extract<47:40>(v7857)
  t582 = extract<39:32>(v7857)
  t583 = extract<31:24>(v7857)
  t584 = extract<23:16>(v7857)
  t585 = extract<15:8>(v7857)
  t586 = extract<63:56>(v6918)
  t587 = extract<55:48>(v6918)
  t588 = extract<47:40>(v6918)
  t589 = extract<39:32>(v6918)
  t590 = extract<31:24>(v6918)
  t591 = extract<23:16>(v6918)
  t592 = extract<15:8>(v6918)
  t593 = extract<63:56>(v7907)
  t594 = extract<55:48>(v7907)
  t595 = extract<47:40>(v7907)
  t596 = extract<39:32>(v7907)
  t597 = extract<31:24>(v7907)
  t598 = extract<23:16>(v7907)
  t599 = extract<15:8>(v7907)
  t600 = extract<63:56>(v7931)
  t601 = extract<55:48>(v7931)
  t602 = extract<47:40>(v7931)
  t603 = extract<39:32>(v7931)
  t604 = extract<31:24>(v7931)
  t605 = extract<23:16>(v7931)
  t606 = extract<15:8>(v7931)
  t607 = extract<63:56>(v7944)
  t608 = extract<55:48>(v7944)
  t609 = extract<47:40>(v7944)
  t610 = extract<39:32>(v7944)
  t611 = extract<31:24>(v7944)
  t612 = extract<23:16>(v7944)
  t613 = extract<15:8>(v7944)
  t614 = (extract<31:0>(v7687) + zext<?>(v7786))
  t615 = (v7983 - v7776)
  t616 = (v7992 + 0x83cda)
  t617 = extract<63:56>(v8116)
  t618 = extract<55:48>(v8116)
  t619 = extract<47:40>(v8116)
  t620 = extract<39:32>(v8116)
  t621 = extract<31:24>(v8116)
  t622 = extract<23:16>(v8116)
  t623 = extract<15:8>(v8116)
  t624 = extract<63:56>(v8180)
  t625 = extract<55:48>(v8180)
  t626 = extract<47:40>(v8180)
  t627 = extract<39:32>(v8180)
  t628 = extract<31:24>(v8180)
  t629 = extract<23:16>(v8180)
  t630 = extract<15:8>(v8180)
  t631 = extract<63:56>(v8188)
  t632 = extract<55:48>(v8188)
  t633 = extract<47:40>(v8188)
  t634 = extract<39:32>(v8188)
  t635 = extract<31:24>(v8188)
  t636 = extract<23:16>(v8188)
  t637 = extract<15:8>(v8188)
  t638 = extract<63:56>(v8302)
  t639 = extract<55:48>(v8302)
  t640 = extract<47:40>(v8302)
  t641 = extract<39:32>(v8302)
  t642 = extract<31:24>(v8302)
  t643 = extract<23:16>(v8302)
  t644 = extract<15:8>(v8302)
  t645 = concat(v8208, v8209, v8210, v8211, v8212, v8213, v8214, v8215, v8197, v8198, v8199, v8200, v8201, v8202, v8203, v8204)
  t646 = extract<63:56>(v8628)
  t647 = extract<55:48>(v8628)
  t648 = extract<47:40>(v8628)
  t649 = extract<39:32>(v8628)
  t650 = extract<31:24>(v8628)
  t651 = extract<23:16>(v8628)
  t652 = extract<15:8>(v8628)
  t653 = extract<63:56>(v8650)
  t654 = extract<55:48>(v8650)
  t655 = extract<47:40>(v8650)
  t656 = extract<39:32>(v8650)
  t657 = extract<31:24>(v8650)
  t658 = extract<23:16>(v8650)
  t659 = extract<15:8>(v8650)
  t660 = extract<63:56>(v8636)
  t661 = extract<55:48>(v8636)
  t662 = extract<47:40>(v8636)
  t663 = extract<39:32>(v8636)
  t664 = extract<31:24>(v8636)
  t665 = extract<23:16>(v8636)
  t666 = extract<15:8>(v8636)
  t667 = extract<63:56>(v8668)
  t668 = extract<55:48>(v8668)
  t669 = extract<47:40>(v8668)
  t670 = extract<39:32>(v8668)
  t671 = extract<31:24>(v8668)
  t672 = extract<23:16>(v8668)
  t673 = extract<15:8>(v8668)
  t674 = extract<63:56>(v8666)
  t675 = extract<55:48>(v8666)
  t676 = extract<47:40>(v8666)
  t677 = extract<39:32>(v8666)
  t678 = extract<31:24>(v8666)
  t679 = extract<23:16>(v8666)
  t680 = extract<15:8>(v8666)
  t681 = (v8947 - 0x40)
  t682 = (v8947 - 0x320)
  t683 = extract<63:56>(v8882)
  t684 = extract<55:48>(v8882)
  t685 = extract<47:40>(v8882)
  t686 = extract<39:32>(v8882)
  t687 = extract<31:24>(v8882)
  t688 = extract<23:16>(v8882)
  t689 = extract<15:8>(v8882)
  t690 = extract<63:56>(v8947)
  t691 = extract<55:48>(v8947)
  t692 = extract<47:40>(v8947)
  t693 = extract<39:32>(v8947)
  t694 = extract<31:24>(v8947)
  t695 = extract<23:16>(v8947)
  t696 = extract<15:8>(v8947)
  t697 = extract<63:56>(v8884)
  t698 = extract<55:48>(v8884)
  t699 = extract<47:40>(v8884)
  t700 = extract<39:32>(v8884)
  t701 = extract<31:24>(v8884)
  t702 = extract<23:16>(v8884)
  t703 = extract<15:8>(v8884)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140eb92b4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ab769c: mov rbp, rsp
    rbp = v2770;

    // 0x142ab76a6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142ab76b1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142ab76bd: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142ab76cf: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142ab76db: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x142ab76e3: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142ab7717: mov rax, rcx
    rax = v2894;

    // 0x142ab771a: sub rax, r11
    rax = t1;

    // 0x142ab771d: mov rsi, r9
    rsi = v2892;

    // 0x142ab7720: imul rsi, rax
    rsi = v2898;

    // 0x142ab772b: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x142ab773a: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142ab7742: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142ab776f: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142ab777e: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142ab778a: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x142ab7796: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x142ab779e: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142ab77c4: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142ab77fe: mov rsi, r8
    rsi = v2831;

    // 0x142ab7847: sub rax, rsi
    rax = t2;

    // 0x142ab7854: add rdi, rax
    rdi = t3;

    // 0x142ab7864: mov r8, r14
    r8 = v2936;

    // 0x142ab786b: sub r8, r11
    r8 = t4;

    // 0x142ab786e: add r8, rax
    r8 = t5;

    // 0x142ab7871: imul rdi, r9
    rdi = v3180;

    // 0x142ab7875: sub r8, rsi
    r8 = t6;

    // 0x142ab7878: sub r8, rdi
    r8 = t7;

    // 0x142ab7885: add rax, r8
    rax = t8;

    // 0x142ab7888: add rsi, r11
    rsi = t9;

    // 0x142ab788b: add rsi, rdi
    rsi = t10;

    // 0x142ab7892: add rsi, rax
    rsi = v3264;

    // 0x142ab78a4: mov rax, r10
    rax = v3018;

    // 0x142ab78a7: shr rax, 0x23
    rax = t11;

    // 0x142ab78ab: lea rsi, [r10 + 0x10]
    rsi = t12;

    // 0x142ab78b9: and rsi, rdi
    rsi = t13;

    // 0x142ab78c0: adc eax, 0
    rax = t14;

    // 0x142ab78c3: shl rax, 0x23
    rax = t15;

    // 0x142ab78c7: or rax, rsi
    rax = t16;

    // 0x142ab78ca: mov rsi, rcx
    rsi = v2894;

    // 0x142ab78cd: sub rsi, rax
    rsi = t17;

    // 0x142ab78d7: imul rsi, r9
    rsi = v3341;

    // 0x142ab78e0: mov rax, rcx
    rax = v2894;

    // 0x142ab78ea: sub rax, r10
    rax = t18;

    // 0x142ab78ed: imul rax, r9
    rax = v3396;

    // 0x142ab7904: mov rax, rcx
    rax = v2894;

    // 0x142ab7907: sub rax, r15
    rax = t19;

    // 0x142ab790a: sub rax, rsi
    rax = t20;

    // 0x142ab7917: add rdi, rax
    rdi = t21;

    // 0x142ab794d: mov rax, r8
    rax = v3511;

    // 0x142ab7950: or rax, r12
    rax = v3524;

    // 0x142ab7953: imul rdi, rax
    rdi = v3456;

    // 0x142ab7957: add rsi, r15
    rsi = t22;

    // 0x142ab7961: add rsi, rdi
    rsi = t23;

    // 0x142ab7986: mov r8, r14
    r8 = v2936;

    // 0x142ab7a3a: sub r15, rcx
    r15 = t24;

    // 0x142ab7a3d: add r15, rsi
    r15 = t25;

    // 0x142ab7a4a: add rsi, r15
    rsi = t26;

    // 0x142ab7a61: sub r15, rsi
    r15 = v3795;

    // 0x142ab7a64: mov r8, rsi
    r8 = v3803;

    // 0x142ab7a74: mov r15, rsi
    r15 = v3819;

    // 0x142ab7ad1: add r8, rcx
    r8 = v2894;

    // 0x142ab7ae5: mov r13, qword ptr [rbp - 0x20]
    r13 = v2936;

    // 0x142ab7aec: mov rdi, rcx
    rdi = v3961;

    // 0x142ab7aff: imul r8, rax
    r8 = v3981;

    // 0x142ab7b37: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2892;

    // 0x142ab7b3e: imul rax, r9
    rax = v4048;

    // 0x142ab7b62: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3481;

    // 0x142ab7b6d: sub rcx, r8
    rcx = v4103;

    // 0x142ab7b80: add rax, r8
    rax = v4129;

    // 0x142ab7b8b: add rax, rdi
    rax = v4137;

    // 0x142ab7bbc: imul r8, r9
    r8 = v4207;

    // 0x142ab7bc0: mov rax, r9
    rax = v4056;

    // 0x142ab7bd0: mov rbx, rdx
    rbx = v2859;

    // 0x142ab7c05: add rdx, r9
    rdx = v4287;

    // 0x142ab7c16: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2923;

    // 0x142ab7c1d: mov r9, rdx
    r9 = v4320;

    // 0x142ab7c20: xor r9, rdi
    r9 = t27;

    // 0x142ab7c23: imul r9, rdi
    r9 = t28;

    // 0x142ab7c27: mov rcx, r9
    rcx = v4331;

    // 0x142ab7c2a: shr rcx, 0x3c
    rcx = t29;

    // 0x142ab7c2e: mov r8, r9
    r8 = v4331;

    // 0x142ab7c31: shr r8, 0x20
    r8 = t30;

    // 0x142ab7c35: shr r8, cl
    r8 = t31;

    // 0x142ab7c38: xor r8, r9
    r8 = t32;

    // 0x142ab7c45: mov r10, rdx
    r10 = v4320;

    // 0x142ab7c48: xor r10, r9
    r10 = t33;

    // 0x142ab7c4b: imul r10, r9
    r10 = t34;

    // 0x142ab7c4f: mov rcx, r10
    rcx = v4378;

    // 0x142ab7c52: shr rcx, 0x3c
    rcx = t35;

    // 0x142ab7c56: mov r11, r10
    r11 = v4378;

    // 0x142ab7c59: shr r11, 0x20
    r11 = t36;

    // 0x142ab7c5d: shr r11, cl
    r11 = t37;

    // 0x142ab7c60: imul r8, rdi
    r8 = t38;

    // 0x142ab7c64: xor r11, r10
    r11 = t39;

    // 0x142ab7c67: imul r11, r9
    r11 = t40;

    // 0x142ab7c6b: mov r14, r11
    r14 = v4418;

    // 0x142ab7c78: mov r9, rdx
    r9 = v4320;

    // 0x142ab7c7b: xor r9, rdi
    r9 = t41;

    // 0x142ab7c7e: imul r9, rdi
    r9 = t42;

    // 0x142ab7c82: mov rcx, r9
    rcx = v4435;

    // 0x142ab7c85: shr rcx, 0x3c
    rcx = t43;

    // 0x142ab7c89: mov r10, r9
    r10 = v4435;

    // 0x142ab7c8c: shr r10, 0x20
    r10 = t44;

    // 0x142ab7c90: shr r10, cl
    r10 = t45;

    // 0x142ab7c93: xor r10, r9
    r10 = t46;

    // 0x142ab7c96: imul r10, rdi
    r10 = t47;

    // 0x142ab7c9a: xor r10, r8
    r10 = t48;

    // 0x142ab7ca7: xor r9, r10
    r9 = t49;

    // 0x142ab7cb4: mov r10, rdx
    r10 = v4320;

    // 0x142ab7cb7: xor r10, rdi
    r10 = t50;

    // 0x142ab7cba: imul r10, rdi
    r10 = t51;

    // 0x142ab7cbe: mov rcx, r10
    rcx = v4502;

    // 0x142ab7cc1: shr rcx, 0x3c
    rcx = t52;

    // 0x142ab7cc5: mov r11, r10
    r11 = v4502;

    // 0x142ab7cc8: shr r11, 0x20
    r11 = t53;

    // 0x142ab7ccc: shr r11, cl
    r11 = t54;

    // 0x142ab7ccf: xor r11, r10
    r11 = t55;

    // 0x142ab7cd2: imul r11, rdi
    r11 = t56;

    // 0x142ab7cd6: xor r11, r8
    r11 = t57;

    // 0x142ab7ce3: xor rcx, r11
    rcx = t58;

    // 0x142ab7cee: xor r14, r8
    r14 = t59;

    // 0x142ab7d02: add rdi, r14
    rdi = t60;

    // 0x142ab7d08: or rcx, r9
    rcx = t61;

    // 0x142ab7d0b: sete r10b
    r10 = t62;

    // 0x142ab7d19: mov r11, rdx
    r11 = v4320;

    // 0x142ab7d1c: xor r11, r9
    r11 = t63;

    // 0x142ab7d1f: imul r11, r9
    r11 = t64;

    // 0x142ab7d23: mov rcx, r11
    rcx = v4628;

    // 0x142ab7d26: shr rcx, 0x3c
    rcx = t65;

    // 0x142ab7d2a: mov r14, r11
    r14 = v4628;

    // 0x142ab7d2d: shr r14, 0x20
    r14 = t66;

    // 0x142ab7d31: shr r14, cl
    r14 = t67;

    // 0x142ab7d34: xor r14, r11
    r14 = t68;

    // 0x142ab7d37: imul r14, r9
    r14 = t69;

    // 0x142ab7d3b: xor r14, r8
    r14 = t70;

    // 0x142ab7d4d: sete sil
    rsi = t71;

    // 0x142ab7d5b: mov r12, qword ptr [rbp - 0x58]
    r12 = v2990;

    // 0x142ab7d5f: mov r11, r12
    r11 = v4696;

    // 0x142ab7d62: xor r11, r8
    r11 = v4694;

    // 0x142ab7d69: mov rcx, r11
    rcx = v4707;

    // 0x142ab7d70: mov r9, r11
    r9 = v4707;

    // 0x142ab7d7a: and esi, r10d
    rsi = t72;

    // 0x142ab7d95: mov r10, r12
    r10 = v4696;

    // 0x142ab7d98: xor r10, r8
    r10 = v4766;

    // 0x142ab7d9f: mov rcx, r10
    rcx = v4777;

    // 0x142ab7da6: mov r11, r10
    r11 = v4777;

    // 0x142ab7db7: imul rdi, rsi
    rdi = t73;

    // 0x142ab7dbd: mov r15, rax
    r15 = v4219;

    // 0x142ab7dd4: sub r8, rdi
    r8 = t74;

    // 0x142ab7dd7: imul r8, rcx
    r8 = v4845;

    // 0x142ab7e02: mov r11, r12
    r11 = v4696;

    // 0x142ab7e05: xor r11, r10
    r11 = v4890;

    // 0x142ab7e0c: mov rcx, r11
    rcx = v4901;

    // 0x142ab7e13: mov r14, r11
    r14 = v4901;

    // 0x142ab7e3b: sete sil
    rsi = t75;

    // 0x142ab7e4d: mov r11, r12
    r11 = v4696;

    // 0x142ab7e50: xor r11, r10
    r11 = v4974;

    // 0x142ab7e57: mov rcx, r11
    rcx = v4985;

    // 0x142ab7e5e: mov r14, r11
    r14 = v4985;

    // 0x142ab7e96: mov r11, r12
    r11 = v4696;

    // 0x142ab7e99: xor r11, r10
    r11 = v5058;

    // 0x142ab7ea0: mov rcx, r11
    rcx = v5069;

    // 0x142ab7ea7: mov r14, r11
    r14 = v5069;

    // 0x142ab7ebb: add r8, rdi
    r8 = t76;

    // 0x142ab7ebe: sub r14, r8
    r14 = t77;

    // 0x142ab7ecb: add r13, r14
    r13 = t78;

    // 0x142ab7ece: mov ecx, esi
    rcx = t79;

    // 0x142ab7ed0: and cl, bl
    rcx = t80;

    // 0x142ab7ed2: and cl, al
    rcx = t80;

    // 0x142ab7eef: mov r10, rdx
    r10 = v4320;

    // 0x142ab7ef2: xor r10, rdi
    r10 = t81;

    // 0x142ab7ef5: imul r10, rdi
    r10 = t82;

    // 0x142ab7ef9: mov rcx, r10
    rcx = v5194;

    // 0x142ab7efc: shr rcx, 0x3c
    rcx = t83;

    // 0x142ab7f00: mov r9, r10
    r9 = v5194;

    // 0x142ab7f03: shr r9, 0x20
    r9 = t84;

    // 0x142ab7f07: shr r9, cl
    r9 = t85;

    // 0x142ab7f0a: add r13, r8
    r13 = v5116;

    // 0x142ab7f0d: xor r9, r10
    r9 = t86;

    // 0x142ab7f10: imul r9, rdi
    r9 = t87;

    // 0x142ab7f1e: mov r10, rdx
    r10 = v4320;

    // 0x142ab7f21: xor r10, r8
    r10 = t88;

    // 0x142ab7f24: imul r10, r8
    r10 = t89;

    // 0x142ab7f28: mov rcx, r10
    rcx = v5253;

    // 0x142ab7f2b: shr rcx, 0x3c
    rcx = t90;

    // 0x142ab7f2f: mov rdi, r10
    rdi = v5253;

    // 0x142ab7f32: shr rdi, 0x20
    rdi = t91;

    // 0x142ab7f36: shr rdi, cl
    rdi = t92;

    // 0x142ab7f39: xor rdi, r10
    rdi = t93;

    // 0x142ab7f3c: imul rdi, r8
    rdi = t94;

    // 0x142ab7f40: xor r9, rdi
    r9 = t95;

    // 0x142ab7f4d: xor r8, r9
    r8 = t96;

    // 0x142ab7f5a: mov r11, rdx
    r11 = v4320;

    // 0x142ab7f5d: xor r11, r10
    r11 = t97;

    // 0x142ab7f60: imul r11, r10
    r11 = t98;

    // 0x142ab7f64: mov rcx, r11
    rcx = v5320;

    // 0x142ab7f67: shr rcx, 0x3c
    rcx = t99;

    // 0x142ab7f6b: mov r9, r11
    r9 = v5320;

    // 0x142ab7f6e: shr r9, 0x20
    r9 = t100;

    // 0x142ab7f72: shr r9, cl
    r9 = t101;

    // 0x142ab7f75: xor r9, r11
    r9 = t102;

    // 0x142ab7f78: imul r9, r10
    r9 = t103;

    // 0x142ab7f7c: xor r9, rdi
    r9 = t104;

    // 0x142ab7f89: mov r11, rdx
    r11 = v4320;

    // 0x142ab7f8c: mov rsi, rdx
    rsi = v4320;

    // 0x142ab7f8f: xor r11, r10
    r11 = t105;

    // 0x142ab7f92: imul r11, r10
    r11 = t106;

    // 0x142ab7f96: mov rcx, r11
    rcx = v5380;

    // 0x142ab7f99: shr rcx, 0x3c
    rcx = t107;

    // 0x142ab7f9d: mov r14, r11
    r14 = v5380;

    // 0x142ab7fa0: shr r14, 0x20
    r14 = t108;

    // 0x142ab7fa4: shr r14, cl
    r14 = t109;

    // 0x142ab7fb1: xor rcx, r9
    rcx = t110;

    // 0x142ab7fb4: or rcx, r8
    rcx = t111;

    // 0x142ab7fb7: xor r14, r11
    r14 = t112;

    // 0x142ab7fba: imul r14, r10
    r14 = t113;

    // 0x142ab7fbe: xor r14, rdi
    r14 = t114;

    // 0x142ab7fcb: xor r8, r14
    r8 = t115;

    // 0x142ab7fce: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3481;

    // 0x142ab7fe3: sub r9, r13
    r9 = t116;

    // 0x142ab7ff7: or r8, rcx
    r8 = t117;

    // 0x142ab7ffa: sete al
    rax = t118;

    // 0x142ab8007: mov r10, rsi
    r10 = v5371;

    // 0x142ab800a: xor r10, r8
    r10 = t119;

    // 0x142ab800d: imul r10, r8
    r10 = t120;

    // 0x142ab8011: mov rcx, r10
    rcx = v5517;

    // 0x142ab8014: shr rcx, 0x3c
    rcx = t121;

    // 0x142ab8018: mov rsi, r10
    rsi = v5517;

    // 0x142ab801b: shr rsi, 0x20
    rsi = t122;

    // 0x142ab801f: shr rsi, cl
    rsi = t123;

    // 0x142ab8022: xor rsi, r10
    rsi = t124;

    // 0x142ab8025: imul rsi, r8
    rsi = t125;

    // 0x142ab8029: xor rsi, rdi
    rsi = t126;

    // 0x142ab8033: mov rcx, rsi
    rcx = v5557;

    // 0x142ab8036: sub rcx, r13
    rcx = t127;

    // 0x142ab8039: sub rcx, r9
    rcx = v5577;

    // 0x142ab8046: add r10, rcx
    r10 = t128;

    // 0x142ab8053: mov rbx, r12
    rbx = v4696;

    // 0x142ab8056: mov r11, r12
    r11 = v4696;

    // 0x142ab8059: xor r11, r8
    r11 = v5603;

    // 0x142ab8060: mov rcx, r11
    rcx = v5616;

    // 0x142ab8067: mov rdi, r11
    rdi = v5616;

    // 0x142ab807b: xor r12, r15
    r12 = v5645;

    // 0x142ab8082: mov rcx, r12
    rcx = v5654;

    // 0x142ab8089: mov r14, r12
    r14 = v5654;

    // 0x142ab80ae: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2859;

    // 0x142ab80b9: mov rax, qword ptr [rbp - 0x10]
    rax = v3125;

    // 0x142ab80c5: add rsi, r13
    rsi = v5223;

    // 0x142ab80d2: sub r15, rsi
    r15 = t129;

    // 0x142ab80fe: mov r8, rbx
    r8 = v5605;

    // 0x142ab8101: xor r8, rdi
    r8 = v5811;

    // 0x142ab8108: mov rcx, r8
    rcx = v5822;

    // 0x142ab810f: mov r11, r8
    r11 = v5822;

    // 0x142ab8116: shr r11, cl
    r11 = v5837;

    // 0x142ab8130: mov rax, qword ptr [rbp - 0x40]
    rax = v3931;

    // 0x142ab8134: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4558;

    // 0x142ab8152: mov r8, rbx
    r8 = v5605;

    // 0x142ab8155: xor r8, rdi
    r8 = v5902;

    // 0x142ab815c: mov rcx, r8
    rcx = v5913;

    // 0x142ab8163: mov r11, r8
    r11 = v5913;

    // 0x142ab816a: shr r11, cl
    r11 = v5928;

    // 0x142ab8177: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3003;

    // 0x142ab817b: mov rax, qword ptr [rbp - 0x30]
    rax = v4001;

    // 0x142ab81ac: xor rbx, r8
    rbx = v5993;

    // 0x142ab81b3: mov rcx, rbx
    rcx = v6002;

    // 0x142ab81ba: mov r11, rbx
    r11 = v6002;

    // 0x142ab81bd: mov rdx, rbx
    rdx = v6002;

    // 0x142ab81d1: mov rax, qword ptr [rbp - 0x68]
    rax = v4160;

    // 0x142ab81d5: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4299;

    // 0x142ab81eb: mov rax, r11
    rax = v6061;

    // 0x142ab81ee: sub rax, r13
    rax = t130;

    // 0x142ab81f1: sub rax, r9
    rax = v6081;

    // 0x142ab81f4: sub rax, r10
    rax = v6089;

    // 0x142ab81f7: sub rax, r15
    rax = v6097;

    // 0x142ab8204: add rcx, rax
    rcx = t131;

    // 0x142ab8207: add rsi, qword ptr [rbp - 0x118]
    rsi = t132;

    // 0x142ab820e: add rsi, r15
    rsi = v6123;

    // 0x142ab8232: add rsi, rax
    rsi = t133;

    // 0x142ab8235: add rsi, rcx
    rsi = v6179;

    // 0x142ab823c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5883;

    // 0x142ab8240: mov rcx, rdx
    rcx = v6206;

    // 0x142ab8243: mov r12, qword ptr [rbp - 0x148]
    r12 = v2857;

    // 0x142ab824a: or rcx, r12
    rcx = v6210;

    // 0x142ab824d: lea rax, [rdx + r12]
    rax = v6210;

    // 0x142ab8251: mov r11, rdx
    r11 = v6206;

    // 0x142ab8254: mov r9, rax
    r9 = v6219;

    // 0x142ab825a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3016;

    // 0x142ab8261: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2805;

    // 0x142ab8268: sub rsi, rcx
    rsi = t134;

    // 0x142ab826b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4737;

    // 0x142ab8272: imul rdx, rsi
    rdx = t135;

    // 0x142ab8276: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5161;

    // 0x142ab827d: or rdi, qword ptr [rbp - 0x108]
    rdi = v4825;

    // 0x142ab8288: add rcx, rdx
    rcx = t136;

    // 0x142ab828b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2844;

    // 0x142ab8292: sub r8, rcx
    r8 = t137;

    // 0x142ab8295: imul r8, rdi
    r8 = v6281;

    // 0x142ab8299: add rcx, r8
    rcx = t138;

    // 0x142ab82a6: mov rdi, r11
    rdi = v6221;

    // 0x142ab82ac: and r9, r10
    r9 = t139;

    // 0x142ab82af: mov rbx, r12
    rbx = v6210;

    // 0x142ab82b2: shr rbx, 0x25
    rbx = t140;

    // 0x142ab82b6: mov r14, rdi
    r14 = v6303;

    // 0x142ab82c0: or r15d, ebx
    r15 = t141;

    // 0x142ab82c6: adc r14d, ebx
    r14 = t142;

    // 0x142ab82cf: sbb r14d, r15d
    r14 = t143;

    // 0x142ab82d2: shl r14, 0x25
    r14 = t144;

    // 0x142ab82d6: sub rax, rcx
    rax = t145;

    // 0x142ab82d9: add rax, r14
    rax = t146;

    // 0x142ab82dc: add r8, rdx
    r8 = t147;

    // 0x142ab82df: mov rdx, rsi
    rdx = v6237;

    // 0x142ab82e2: sub rdx, r8
    rdx = t148;

    // 0x142ab82e5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5473;

    // 0x142ab82f0: add rcx, rax
    rcx = v6293;

    // 0x142ab82f3: sub rdx, rax
    rdx = v6421;

    // 0x142ab82f6: mov r14, qword ptr [rbp - 0x80]
    r14 = v5773;

    // 0x142ab82fa: or r14, r13
    r14 = v6155;

    // 0x142ab82fd: mov r8, r14
    r8 = v6453;

    // 0x142ab8300: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5705;

    // 0x142ab8307: or r8, rbx
    r8 = v6462;

    // 0x142ab830e: mov r9, r8
    r9 = v6464;

    // 0x142ab8315: add rdx, rcx
    rdx = v6435;

    // 0x142ab8329: mov r15, qword ptr [rbp - 0x50]
    r15 = v2859;

    // 0x142ab8341: mov rdx, rax
    rdx = v6528;

    // 0x142ab8344: mov r8, qword ptr [rbp - 0x78]
    r8 = v2818;

    // 0x142ab8348: sub rdx, r8
    rdx = t149;

    // 0x142ab834b: imul rdx, qword ptr [rbp - 0x40]
    rdx = v6540;

    // 0x142ab8350: add r8, rdx
    r8 = t150;

    // 0x142ab8359: mov r11, rdi
    r11 = v6303;

    // 0x142ab835f: sub r11, r8
    r11 = t151;

    // 0x142ab8366: add r8, r11
    r8 = v6552;

    // 0x142ab8369: add r11, rdx
    r11 = v6548;

    // 0x142ab836c: neg r11
    r11 = t152;

    // 0x142ab8373: add r11, r8
    r11 = v6590;

    // 0x142ab8376: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3884;

    // 0x142ab837d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2831;

    // 0x142ab8388: add rcx, rdx
    rcx = v6628;

    // 0x142ab8397: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2844;

    // 0x142ab839e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3918;

    // 0x142ab83a5: sub rdx, rcx
    rdx = t153;

    // 0x142ab83ac: add rdx, rcx
    rdx = v6663;

    // 0x142ab83b6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2923;

    // 0x142ab83bd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3867;

    // 0x142ab83c4: sub rcx, rdx
    rcx = t154;

    // 0x142ab83cb: add rcx, rdx
    rcx = v6698;

    // 0x142ab83de: mov r9, qword ptr [rbp - 0x170]
    r9 = v2964;

    // 0x142ab83e5: sub rcx, r9
    rcx = v6733;

    // 0x142ab83e8: mov rsi, rcx
    rsi = v6748;

    // 0x142ab83f4: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2951;

    // 0x142ab83fb: sbb rdx, rcx
    rdx = v6758;

    // 0x142ab83fe: mov rdi, rdx
    rdi = v6773;

    // 0x142ab841f: add rsi, r9
    rsi = v6746;

    // 0x142ab8438: or r10, qword ptr [rbp - 0x158]
    r10 = v3511;

    // 0x142ab843f: mov rsi, qword ptr [rbp - 0x180]
    rsi = v2977;

    // 0x142ab8446: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3566;

    // 0x142ab844d: sub rsi, rdi
    rsi = v6886;

    // 0x142ab8450: mov r8, rbx
    r8 = v6462;

    // 0x142ab8453: or r10, rbx
    r10 = v6879;

    // 0x142ab8456: or r10, r14
    r10 = v6900;

    // 0x142ab8459: imul r10, rsi
    r10 = v6890;

    // 0x142ab845d: add r10, rdi
    r10 = v6914;

    // 0x142ab8460: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3901;

    // 0x142ab8467: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3003;

    // 0x142ab846b: sub rsi, rdi
    rsi = t155;

    // 0x142ab8472: add rsi, rdi
    rsi = v6928;

    // 0x142ab847c: sub r12, qword ptr [rbp - 0x20]
    r12 = t156;

    // 0x142ab8480: sub r12, r13
    r12 = t157;

    // 0x142ab848d: add rsi, r12
    rsi = t158;

    // 0x142ab8490: mov r9, qword ptr [rbp - 0x120]
    r9 = v5034;

    // 0x142ab849e: mov dil, byte ptr [rbp - 7]
    rdi = t159;

    // 0x142ab84b8: or r13, qword ptr [rbp - 0x90]
    r13 = v5473;

    // 0x142ab84bf: or r13, qword ptr [rbp - 0x30]
    r13 = v6464;

    // 0x142ab84c7: add r13, rax
    r13 = v6528;

    // 0x142ab84ca: mov rax, qword ptr [rbp - 0xc0]
    rax = v3833;

    // 0x142ab84d1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3016;

    // 0x142ab84d8: sub rax, rcx
    rax = t160;

    // 0x142ab84e3: add rax, rcx
    rax = v7058;

    // 0x142ab84ed: mov rax, qword ptr [rbp - 0xc8]
    rax = v3850;

    // 0x142ab84f4: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3018;

    // 0x142ab84fb: sub rax, rcx
    rax = t161;

    // 0x142ab8502: add rax, rcx
    rax = v7104;

    // 0x142ab8516: mov r9, qword ptr [rbp - 0x188]
    r9 = v3033;

    // 0x142ab851d: sub r9, rcx
    r9 = v7141;

    // 0x142ab8525: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3020;

    // 0x142ab852c: sbb rdi, rsi
    rdi = v7153;

    // 0x142ab852f: mov al, byte ptr [rbp - 4]
    rax = t162;

    // 0x142ab8532: and al, byte ptr [rbp - 5]
    rax = t162;

    // 0x142ab8535: and al, byte ptr [rbp - 6]
    rax = t162;

    // 0x142ab853c: mov rax, qword ptr [rbp - 0xf0]
    rax = v2892;

    // 0x142ab854d: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4737;

    // 0x142ab8554: or rax, rbx
    rax = t163;

    // 0x142ab8557: or rax, r15
    rax = v7206;

    // 0x142ab855a: or rax, rdx
    rax = v7213;

    // 0x142ab855d: or r14, r8
    r14 = v6898;

    // 0x142ab8560: or r14, rax
    r14 = v7220;

    // 0x142ab8567: mov rax, r14
    rax = v7234;

    // 0x142ab856d: add rdx, rdi
    rdx = v7241;

    // 0x142ab8570: add rax, rcx
    rax = v7139;

    // 0x142ab8588: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2923;

    // 0x142ab858f: and rcx, rdi
    rcx = t164;

    // 0x142ab8592: add rcx, rcx
    rcx = t165;

    // 0x142ab859f: add rax, rdi
    rax = t166;

    // 0x142ab85a2: mov rdx, rax
    rdx = v7319;

    // 0x142ab85a5: sub rax, rcx
    rax = t167;

    // 0x142ab85a8: mov rcx, rdi
    rcx = v7300;

    // 0x142ab85b5: and rcx, r8
    rcx = t168;

    // 0x142ab85b8: and rdx, r8
    rdx = t169;

    // 0x142ab85bb: mov r15, rdi
    r15 = v7300;

    // 0x142ab85be: shr r15, 0x23
    r15 = t170;

    // 0x142ab85c2: mov rsi, rdi
    rsi = v7300;

    // 0x142ab85c5: shr rsi, 0x22
    rsi = t171;

    // 0x142ab85c9: and esi, 0x5a6c49b
    rsi = t172;

    // 0x142ab85d2: adc r15d, 0
    r15 = t173;

    // 0x142ab85d6: and rax, r8
    rax = t174;

    // 0x142ab85dc: sbb r15d, esi
    r15 = t175;

    // 0x142ab85df: add r15d, 0x12d3624d
    r15 = t176;

    // 0x142ab85e6: shl r15, 0x23
    r15 = t177;

    // 0x142ab85ea: or r15, rax
    r15 = t178;

    // 0x142ab85ed: mov rax, qword ptr [rbp - 0xe0]
    rax = v3046;

    // 0x142ab85f4: sub rax, r15
    rax = t179;

    // 0x142ab85fe: imul rax, rbx
    rax = t180;

    // 0x142ab8606: add r15, rax
    r15 = t181;

    // 0x142ab860e: mov r8d, edi
    r8 = t182;

    // 0x142ab8611: and r8d, ebx
    r8 = t183;

    // 0x142ab8614: mov eax, edi
    rax = t184;

    // 0x142ab8616: and eax, 0x18bda6
    rax = t185;

    // 0x142ab861b: add eax, eax
    rax = t186;

    // 0x142ab861d: lea edx, [rdi + 0x38bda6]
    rdx = t187;

    // 0x142ab8623: and edx, ebx
    rdx = t188;

    // 0x142ab8625: neg eax
    rax = t189;

    // 0x142ab8627: lea r9d, [rdi + rax]
    r9 = t190;

    // 0x142ab862b: add r9d, 0x38bda6
    r9 = t191;

    // 0x142ab8632: and r9d, ebx
    r9 = t192;

    // 0x142ab8635: mov rcx, rdi
    rcx = v7300;

    // 0x142ab8638: shr rcx, 0x16
    rcx = t193;

    // 0x142ab863c: mov r12d, ecx
    r12 = t194;

    // 0x142ab863f: and r12d, ebx
    r12 = t195;

    // 0x142ab8642: mov rax, rdi
    rax = v7300;

    // 0x142ab8645: shr rax, 0x15
    rax = t196;

    // 0x142ab8649: and eax, 0x395647
    rax = t197;

    // 0x142ab8653: seta sil
    rsi = t198;

    // 0x142ab865a: adc ecx, 0x1cab23
    rcx = t199;

    // 0x142ab8660: mov edx, ecx
    rdx = t199;

    // 0x142ab8662: sub edx, eax
    rdx = t200;

    // 0x142ab8664: sub edx, esi
    rdx = t201;

    // 0x142ab8666: mov r8d, edx
    r8 = t201;

    // 0x142ab8669: shl rdx, 0x16
    rdx = t202;

    // 0x142ab866d: or r9, rdx
    r9 = t203;

    // 0x142ab8670: and r8d, ebx
    r8 = t204;

    // 0x142ab8673: and ecx, ebx
    rcx = t205;

    // 0x142ab8675: mov rdx, rdi
    rdx = v7300;

    // 0x142ab8678: shr rdx, 0x2c
    rdx = t206;

    // 0x142ab867c: shr rdi, 0x2b
    rdi = t207;

    // 0x142ab8680: and edi, 0x79b4
    rdi = t208;

    // 0x142ab8686: add eax, esi
    rax = t209;

    // 0x142ab8688: neg eax
    rax = t210;

    // 0x142ab8691: sete bl
    rbx = t211;

    // 0x142ab8694: and ebx, esi
    rbx = t212;

    // 0x142ab869b: seta al
    rax = t213;

    // 0x142ab869e: or eax, ebx
    rax = t214;

    // 0x142ab86a0: or eax, edi
    rax = t215;

    // 0x142ab86a5: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x142ab86ac: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6187;

    // 0x142ab86b4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6488;

    // 0x142ab86c5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6642;

    // 0x142ab86d1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6679;

    // 0x142ab86dd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6714;

    // 0x142ab86ec: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6849;

    // 0x142ab86f8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6830;

    // 0x142ab870c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6942;

    // 0x142ab8723: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7083;

    // 0x142ab8732: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7118;

    // 0x142ab8741: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7260;

    // 0x142ab874d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7279;

    // 0x142ab8759: adc edx, 0
    rdx = t216;

    // 0x142ab875c: sub edx, eax
    rdx = t217;

    // 0x142ab8768: and rax, r9
    rax = t218;

    // 0x142ab876b: add edx, 0x83cda
    rdx = t219;

    // 0x142ab8771: shl rdx, 0x2c
    rdx = t220;

    // 0x142ab8775: sub rax, r15
    rax = t221;

    // 0x142ab8778: add rax, rdx
    rax = t222;

    // 0x142ab877b: imul rax, qword ptr [rbp - 0x40]
    rax = v8034;

    // 0x142ab8780: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2844;

    // 0x142ab8787: sub rcx, r15
    rcx = t223;

    // 0x142ab878a: add r15, rax
    r15 = t224;

    // 0x142ab878d: sub rcx, rax
    rcx = t225;

    // 0x142ab8790: add rax, qword ptr [rbp - 0x48]
    rax = t226;

    // 0x142ab8794: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7447;

    // 0x142ab879b: sub rdx, rax
    rdx = t227;

    // 0x142ab879e: mov r11, qword ptr [rbp - 0x90]
    r11 = v5473;

    // 0x142ab87a9: add r15, rcx
    r15 = v8056;

    // 0x142ab87ac: sub rdx, rcx
    rdx = v8082;

    // 0x142ab87b4: add rdx, r15
    rdx = v8096;

    // 0x142ab87bf: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3072;

    // 0x142ab87c6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6733;

    // 0x142ab87cd: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3059;

    // 0x142ab87d4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6758;

    // 0x142ab87db: imul rax, r14
    rax = t228;

    // 0x142ab87df: mov rcx, rax
    rcx = v8159;

    // 0x142ab87e2: mov rax, r14
    rax = v7234;

    // 0x142ab87e5: mul rdx
    rax = t229;
    rdx = t230;

    // 0x142ab87e8: add rdx, rcx
    rdx = t231;

    // 0x142ab87eb: add rax, rsi
    rax = t232;

    // 0x142ab87ee: adc rdx, rdi
    rdx = t233;

    // 0x142ab8801: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4573;

    // 0x142ab8808: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5557;

    // 0x142ab880f: sub rdx, rcx
    rdx = t234;

    // 0x142ab881c: add rax, rdx
    rax = t235;

    // 0x142ab881f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5705;

    // 0x142ab882a: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2792;

    // 0x142ab8831: add rcx, rdx
    rcx = t236;

    // 0x142ab8834: add rcx, rax
    rcx = v8248;

    // 0x142ab8837: mov r8, qword ptr [rbp - 0x38]
    r8 = v5883;

    // 0x142ab883b: sub r8, rcx
    r8 = t237;

    // 0x142ab883e: mov rsi, rcx
    rsi = v8256;

    // 0x142ab884b: add rax, r8
    rax = t238;

    // 0x142ab8858: add rcx, rsi
    rcx = t239;

    // 0x142ab885b: mov r14, qword ptr [rbp - 0x80]
    r14 = v6453;

    // 0x142ab8863: add rcx, rax
    rcx = v8288;

    // 0x142ab88a4: mov r8, qword ptr [rbp - 0x110]
    r8 = v2938;

    // 0x142ab88bb: add rcx, rax
    rcx = v8377;

    // 0x142ab88d7: mov rax, qword ptr [rbp - 0x98]
    rax = v4737;

    // 0x142ab88de: imul r10, rax
    r10 = t240;

    // 0x142ab88ec: imul rcx, rax
    rcx = t241;

    // 0x142ab88fa: add rax, rcx
    rax = t242;

    // 0x142ab88fd: imul rax, qword ptr [rbp - 0x108]
    rax = v8428;

    // 0x142ab8905: sub rcx, rax
    rcx = t243;

    // 0x142ab8908: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5161;

    // 0x142ab8913: sub rcx, rdx
    rcx = v8440;

    // 0x142ab8916: mov r9, rdx
    r9 = v8450;

    // 0x142ab8923: add rdx, rcx
    rdx = t244;

    // 0x142ab892a: sub rcx, rdx
    rcx = v8454;

    // 0x142ab8937: add rsi, rcx
    rsi = t245;

    // 0x142ab893e: sub rcx, rsi
    rcx = v8478;

    // 0x142ab894b: add rdi, rcx
    rdi = t246;

    // 0x142ab8952: mov rcx, r10
    rcx = v8416;

    // 0x142ab8955: add rcx, r8
    rcx = t247;

    // 0x142ab8958: add rcx, rax
    rcx = t248;

    // 0x142ab895b: add rcx, r9
    rcx = v8532;

    // 0x142ab895e: add rcx, rdx
    rcx = v8540;

    // 0x142ab8961: add rcx, rsi
    rcx = v8548;

    // 0x142ab8964: add rcx, rdi
    rcx = v8556;

    // 0x142ab8971: add rax, rcx
    rax = t249;

    // 0x142ab8974: add rax, rbx
    rax = t250;

    // 0x142ab897e: pop rbp
    rbp = v2057;

    // 0x1404710a4: mov rsp, r12
    rsp = v7792;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7807;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6618;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7831;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7844;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7857;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6918;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7907;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7048;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7931;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7944;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8116;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = t251;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140173444: mov rdi, r8
    rdi = v8622;

    // 0x140173447: mov rbx, rdx
    rbx = v8672;

    // 0x14017344a: mov rsi, rcx
    rsi = v8616;

    // 0x140173457: imul rdx, rax
    rdx = t252;

    // 0x14017345b: mov r15, rdx
    r15 = v8890;

    // 0x14017345e: shr r15, 0x20
    r15 = t253;

    // 0x140173462: mov rcx, rdx
    rcx = v8890;

    // 0x140173465: shr rcx, 0x3c
    rcx = t254;

    // 0x140173469: shr r15, cl
    r15 = t255;

    // 0x14017346c: movabs r12, 0x4a8eb5997fc69a3d
    r12 = 0x4a8eb5997fc69a3d;

    // 0x140173476: xor r15, rdx
    r15 = t256;

    // 0x140173479: imul r15, rax
    r15 = t257;

    // 0x14017347d: xor r15, rbx
    r15 = t258;

    // 0x14017348a: imul rax, r15
    rax = t259;

    // 0x140173498: xor r8, rax
    r8 = t260;

    // 0x14017349b: xor r13d, r13d
    r13 = 0x0;

    // 0x14017349e: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feeb0;

    // 0x1401734a3: mov rcx, r14
    rcx = v8961;

    // 0x14027c200: mov rax, rcx
    rax = v8963;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fedf0;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t261;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t262;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t270;
    *(uint8_t*)0x7fff001fee76 = t271;
    *(uint8_t*)0x7fff001fee75 = t272;
    *(uint8_t*)0x7fff001fee74 = t273;
    *(uint8_t*)0x7fff001fee73 = t274;
    *(uint8_t*)0x7fff001fee72 = t275;
    *(uint8_t*)0x7fff001fee71 = t276;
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
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t277;
    *(uint8_t*)0x7fff001fee96 = t278;
    *(uint8_t*)0x7fff001fee95 = t279;
    *(uint8_t*)0x7fff001fee94 = t280;
    *(uint8_t*)0x7fff001fee93 = t281;
    *(uint8_t*)0x7fff001fee92 = t282;
    *(uint8_t*)0x7fff001fee91 = t283;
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
    *(uint8_t*)0x7fff001feecf = t284;
    *(uint8_t*)0x7fff001feece = t285;
    *(uint8_t*)0x7fff001feecd = t286;
    *(uint8_t*)0x7fff001feecc = t287;
    *(uint8_t*)0x7fff001feecb = t288;
    *(uint8_t*)0x7fff001feeca = t289;
    *(uint8_t*)0x7fff001feec9 = t290;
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
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t298;
    *(uint8_t*)0x7fff001fef2e = t299;
    *(uint8_t*)0x7fff001fef2d = t300;
    *(uint8_t*)0x7fff001fef2c = t301;
    *(uint8_t*)0x7fff001fef2b = t302;
    *(uint8_t*)0x7fff001fef2a = t303;
    *(uint8_t*)0x7fff001fef29 = t304;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t305;
    *(uint8_t*)0x7fff001fef3e = t306;
    *(uint8_t*)0x7fff001fef3d = t307;
    *(uint8_t*)0x7fff001fef3c = t308;
    *(uint8_t*)0x7fff001fef3b = t309;
    *(uint8_t*)0x7fff001fef3a = t310;
    *(uint8_t*)0x7fff001fef39 = t311;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t312;
    *(uint8_t*)0x7fff001fef46 = t313;
    *(uint8_t*)0x7fff001fef45 = t314;
    *(uint8_t*)0x7fff001fef44 = t315;
    *(uint8_t*)0x7fff001fef43 = t316;
    *(uint8_t*)0x7fff001fef42 = t317;
    *(uint8_t*)0x7fff001fef41 = t318;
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
    *(uint8_t*)0x7fff001fef67 = t319;
    *(uint8_t*)0x7fff001fef66 = t320;
    *(uint8_t*)0x7fff001fef65 = t321;
    *(uint8_t*)0x7fff001fef64 = t322;
    *(uint8_t*)0x7fff001fef63 = t323;
    *(uint8_t*)0x7fff001fef62 = t324;
    *(uint8_t*)0x7fff001fef61 = t325;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t326;
    *(uint8_t*)0x7fff001fef96 = t327;
    *(uint8_t*)0x7fff001fef95 = t328;
    *(uint8_t*)0x7fff001fef94 = t329;
    *(uint8_t*)0x7fff001fef93 = t330;
    *(uint8_t*)0x7fff001fef92 = t331;
    *(uint8_t*)0x7fff001fef91 = t332;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t333;
    *(uint8_t*)0x7fff001fef9e = t334;
    *(uint8_t*)0x7fff001fef9d = t335;
    *(uint8_t*)0x7fff001fef9c = t336;
    *(uint8_t*)0x7fff001fef9b = t337;
    *(uint8_t*)0x7fff001fef9a = t338;
    *(uint8_t*)0x7fff001fef99 = t339;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t340;
    *(uint8_t*)0x7fff001fefb6 = t341;
    *(uint8_t*)0x7fff001fefb5 = t342;
    *(uint8_t*)0x7fff001fefb4 = t343;
    *(uint8_t*)0x7fff001fefb3 = t344;
    *(uint8_t*)0x7fff001fefb2 = t345;
    *(uint8_t*)0x7fff001fefb1 = t346;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140463c9d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140eb92c5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140eb92d6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ab769b: push rbp
    *(uint8_t*)0x7fff001fee37 = t319;
    *(uint8_t*)0x7fff001fee36 = t320;
    *(uint8_t*)0x7fff001fee35 = t321;
    *(uint8_t*)0x7fff001fee34 = t322;
    *(uint8_t*)0x7fff001fee33 = t323;
    *(uint8_t*)0x7fff001fee32 = t324;
    *(uint8_t*)0x7fff001fee31 = t325;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ab76aa: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x56;
    *(uint8_t*)0x7fff001fed1e = 0x6c;
    *(uint8_t*)0x7fff001fed1d = 0x84;
    *(uint8_t*)0x7fff001fed1c = 0x51;
    *(uint8_t*)0x7fff001fed1b = 0x39;
    *(uint8_t*)0x7fff001fed1a = 0xfe;
    *(uint8_t*)0x7fff001fed19 = 0xb;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x142ab76b6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t347;
    *(uint8_t*)0x7fff001fed66 = t348;
    *(uint8_t*)0x7fff001fed65 = t349;
    *(uint8_t*)0x7fff001fed64 = t350;
    *(uint8_t*)0x7fff001fed63 = t351;
    *(uint8_t*)0x7fff001fed62 = t352;
    *(uint8_t*)0x7fff001fed61 = t353;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x142ab76c2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t354;
    *(uint8_t*)0x7fff001fedbe = t355;
    *(uint8_t*)0x7fff001fedbd = t356;
    *(uint8_t*)0x7fff001fedbc = t357;
    *(uint8_t*)0x7fff001fedbb = t358;
    *(uint8_t*)0x7fff001fedba = t359;
    *(uint8_t*)0x7fff001fedb9 = t360;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x142ab76cb: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x142ab76d4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t361;
    *(uint8_t*)0x7fff001fed5e = t362;
    *(uint8_t*)0x7fff001fed5d = t363;
    *(uint8_t*)0x7fff001fed5c = t364;
    *(uint8_t*)0x7fff001fed5b = t365;
    *(uint8_t*)0x7fff001fed5a = t366;
    *(uint8_t*)0x7fff001fed59 = t367;
    *(uint64_t*)0x7fff001fed58 = v2844;

    // 0x142ab76f5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9fad436463ad97d;

    // 0x142ab76f8: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x142ab7709: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9fad436463ad97e;

    // 0x142ab7724: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x142ab7733: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t368;
    *(uint8_t*)0x7fff001fedae = t369;
    *(uint8_t*)0x7fff001fedad = t370;
    *(uint8_t*)0x7fff001fedac = t371;
    *(uint8_t*)0x7fff001fedab = t372;
    *(uint8_t*)0x7fff001fedaa = t373;
    *(uint8_t*)0x7fff001feda9 = t374;
    *(uint64_t*)0x7fff001feda8 = v2923;

    // 0x142ab774a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v2938;

    // 0x142ab7759: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2951;

    // 0x142ab7768: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2964;

    // 0x142ab7777: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t375;
    *(uint8_t*)0x7fff001fecb6 = t376;
    *(uint8_t*)0x7fff001fecb5 = t377;
    *(uint8_t*)0x7fff001fecb4 = t378;
    *(uint8_t*)0x7fff001fecb3 = t379;
    *(uint8_t*)0x7fff001fecb2 = t380;
    *(uint8_t*)0x7fff001fecb1 = t381;
    *(uint64_t*)0x7fff001fecb0 = v2977;

    // 0x142ab7786: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2990;

    // 0x142ab7792: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t382;
    *(uint8_t*)0x7fff001fedee = t383;
    *(uint8_t*)0x7fff001feded = t384;
    *(uint8_t*)0x7fff001fedec = t385;
    *(uint8_t*)0x7fff001fedeb = t386;
    *(uint8_t*)0x7fff001fedea = t387;
    *(uint8_t*)0x7fff001fede9 = t388;
    *(uint64_t*)0x7fff001fede8 = v3003;

    // 0x142ab77ae: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3020;

    // 0x142ab77bd: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3033;

    // 0x142ab77cc: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t389;
    *(uint8_t*)0x7fff001fed56 = t390;
    *(uint8_t*)0x7fff001fed55 = t391;
    *(uint8_t*)0x7fff001fed54 = t392;
    *(uint8_t*)0x7fff001fed53 = t393;
    *(uint8_t*)0x7fff001fed52 = t394;
    *(uint8_t*)0x7fff001fed51 = t395;
    *(uint64_t*)0x7fff001fed50 = v3046;

    // 0x142ab77db: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3059;

    // 0x142ab77ea: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3072;

    // 0x142ab77f7: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t396;
    *(uint8_t*)0x7fff001fecee = t397;
    *(uint8_t*)0x7fff001feced = t398;
    *(uint8_t*)0x7fff001fecec = t399;
    *(uint8_t*)0x7fff001feceb = t400;
    *(uint8_t*)0x7fff001fecea = t401;
    *(uint8_t*)0x7fff001fece9 = t402;
    *(uint64_t*)0x7fff001fece8 = v2857;

    // 0x142ab7811: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xdda08524c5398eaa;

    // 0x142ab7836: mov qword ptr [rsi + rcx], r8
    *(uint64_t*)0x7fff001fec80 = v3138;

    // 0x142ab7867: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2936;

    // 0x142ab78bc: cmp rsi, 0x10
    *(bytes<0>*)<sym> = t403;

    // 0x142ab78c0: adc eax, 0
    *(bytes<0>*)<sym> = t404;

    // 0x142ab78d0: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2892;

    // 0x142ab78e3: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t405;
    *(uint8_t*)0x7fff001fecce = t406;
    *(uint8_t*)0x7fff001feccd = t407;
    *(uint8_t*)0x7fff001feccc = t408;
    *(uint8_t*)0x7fff001feccb = t409;
    *(uint8_t*)0x7fff001fecca = t410;
    *(uint8_t*)0x7fff001fecc9 = t411;
    *(uint64_t*)0x7fff001fecc8 = v3018;

    // 0x142ab78f1: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x142ab7927: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf9c61ead56bd400e;

    // 0x142ab792e: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3481;

    // 0x142ab793f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf9c61ead56bd400d;

    // 0x142ab7946: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3511;

    // 0x142ab795a: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t412;
    *(uint8_t*)0x7fff001fed3e = t413;
    *(uint8_t*)0x7fff001fed3d = t414;
    *(uint8_t*)0x7fff001fed3c = t415;
    *(uint8_t*)0x7fff001fed3b = t416;
    *(uint8_t*)0x7fff001fed3a = t417;
    *(uint8_t*)0x7fff001fed39 = t418;
    *(uint64_t*)0x7fff001fed38 = v3016;

    // 0x142ab7972: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3566;

    // 0x142ab7a7f: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3833;

    // 0x142ab7a8e: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3850;

    // 0x142ab7a9d: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3867;

    // 0x142ab7aac: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3884;

    // 0x142ab7abb: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3901;

    // 0x142ab7aca: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3918;

    // 0x142ab7ad4: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3931;

    // 0x142ab7b09: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4001;

    // 0x142ab7b87: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3125;

    // 0x142ab7b8e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4160;

    // 0x142ab7bd3: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x72;
    *(uint8_t*)0x7fff001fede6 = 0x53;
    *(uint8_t*)0x7fff001fede5 = 0x85;
    *(uint8_t*)0x7fff001fede4 = 0x5f;
    *(uint8_t*)0x7fff001fede3 = 0xec;
    *(uint8_t*)0x7fff001fede2 = 0xc0;
    *(uint8_t*)0x7fff001fede1 = 0x24;
    *(uint64_t*)0x7fff001fede0 = v2859;

    // 0x142ab7c08: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4299;

    // 0x142ab7cea: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4558;

    // 0x142ab7cf1: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t419;
    *(uint8_t*)0x7fff001fecd6 = t420;
    *(uint8_t*)0x7fff001fecd5 = t421;
    *(uint8_t*)0x7fff001fecd4 = t422;
    *(uint8_t*)0x7fff001fecd3 = t423;
    *(uint8_t*)0x7fff001fecd2 = t424;
    *(uint8_t*)0x7fff001fecd1 = t425;
    *(uint64_t*)0x7fff001fecd0 = v4573;

    // 0x142ab7d4a: cmp r14, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x142ab7d7a: and esi, r10d
    *(bytes<0>*)<sym> = t427;

    // 0x142ab7d7d: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t428;
    *(uint8_t*)0x7fff001fed9e = t429;
    *(uint8_t*)0x7fff001fed9d = t430;
    *(uint8_t*)0x7fff001fed9c = t431;
    *(uint8_t*)0x7fff001fed9b = t432;
    *(uint8_t*)0x7fff001fed9a = t433;
    *(uint8_t*)0x7fff001fed99 = t434;
    *(uint64_t*)0x7fff001fed98 = v4737;

    // 0x142ab7dc3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4825;

    // 0x142ab7deb: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xab;
    *(uint8_t*)0x7fff001fed06 = 0x6;
    *(uint8_t*)0x7fff001fed05 = 0xb4;
    *(uint8_t*)0x7fff001fed04 = 0xe4;
    *(uint8_t*)0x7fff001fed03 = 0x90;
    *(uint8_t*)0x7fff001fed02 = 0xaa;
    *(uint8_t*)0x7fff001fed01 = 0x4d;
    *(uint64_t*)0x7fff001fed00 = v4866;

    // 0x142ab7df5: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x142ab7e34: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xd6;
    *(uint8_t*)0x7fff001fed0e = 0x4b;
    *(uint8_t*)0x7fff001fed0d = 0xec;
    *(uint8_t*)0x7fff001fed0c = 0xe2;
    *(uint8_t*)0x7fff001fed0b = 0xf3;
    *(uint8_t*)0x7fff001fed0a = 0x7a;
    *(uint8_t*)0x7fff001fed09 = 0xfd;
    *(uint64_t*)0x7fff001fed08 = v4950;

    // 0x142ab7e3f: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x142ab7e7f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x7e;
    *(uint8_t*)0x7fff001fed16 = 0xb9;
    *(uint8_t*)0x7fff001fed15 = 0x1b;
    *(uint8_t*)0x7fff001fed14 = 0x90;
    *(uint8_t*)0x7fff001fed13 = 0xd6;
    *(uint8_t*)0x7fff001fed12 = 0x98;
    *(uint8_t*)0x7fff001fed11 = 0x15;
    *(uint64_t*)0x7fff001fed10 = v5034;

    // 0x142ab7e89: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142ab7ece: mov ecx, esi
    *(bytes<0>*)<sym> = t435;

    // 0x142ab7eda: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5161;

    // 0x142ab7fea: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5473;

    // 0x142ab802c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t436;
    *(uint8_t*)0x7fff001fecfe = t437;
    *(uint8_t*)0x7fff001fecfd = t438;
    *(uint8_t*)0x7fff001fecfc = t439;
    *(uint8_t*)0x7fff001fecfb = t440;
    *(uint8_t*)0x7fff001fecfa = t441;
    *(uint8_t*)0x7fff001fecf9 = t442;
    *(uint64_t*)0x7fff001fecf8 = v5557;

    // 0x142ab80a3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5705;

    // 0x142ab80b6: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x6a;

    // 0x142ab80d8: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5773;

    // 0x142ab80ed: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xdcd386da1403cbc1;

    // 0x142ab812d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x68c4bf541b9d956b;

    // 0x142ab813c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5883;

    // 0x142ab8144: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142ab817f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t443;
    *(uint8_t*)0x7fff001fec86 = t444;
    *(uint8_t*)0x7fff001fec85 = t445;
    *(uint8_t*)0x7fff001fec84 = t446;
    *(uint8_t*)0x7fff001fec83 = t447;
    *(uint8_t*)0x7fff001fec82 = t448;
    *(uint8_t*)0x7fff001fec81 = t449;
    *(uint64_t*)0x7fff001fec80 = v5944;

    // 0x142ab8197: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb7af9172c66f764b;

    // 0x142ab819e: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142ab81d9: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x17;
    *(uint8_t*)0x7fff001ff009 = 0x34;
    *(uint64_t*)0x7fff001ff008 = v6037;

    // 0x142ab81e7: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xfc;
    *(uint8_t*)0x7fff001fedce = 0x9d;
    *(uint8_t*)0x7fff001fedcd = 0x4e;
    *(uint8_t*)0x7fff001fedcc = 0x6a;
    *(uint8_t*)0x7fff001fedcb = 0xe3;
    *(uint8_t*)0x7fff001fedca = 0xb6;
    *(uint8_t*)0x7fff001fedc9 = 0x87;
    *(uint64_t*)0x7fff001fedc8 = v6061;

    // 0x142ab8224: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6155;

    // 0x142ab8238: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t450;
    *(uint8_t*)0x7fff001fedde = t451;
    *(uint8_t*)0x7fff001feddd = t452;
    *(uint8_t*)0x7fff001feddc = t453;
    *(uint8_t*)0x7fff001feddb = t454;
    *(uint8_t*)0x7fff001fedda = t455;
    *(uint8_t*)0x7fff001fedd9 = t456;
    *(uint64_t*)0x7fff001fedd8 = v6187;

    // 0x142ab8284: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6253;

    // 0x142ab82c0: or r15d, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x142ab82c3: cmp r9, r11
    *(bytes<0>*)<sym> = v6312;

    // 0x142ab82c6: adc r14d, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x142ab82cc: cmp r9, rax
    *(bytes<0>*)<sym> = v6312;

    // 0x142ab82cf: sbb r14d, r15d
    *(bytes<0>*)<sym> = t459;

    // 0x142ab8311: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6464;

    // 0x142ab8318: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t460;
    *(uint8_t*)0x7fff001fed66 = t461;
    *(uint8_t*)0x7fff001fed65 = t462;
    *(uint8_t*)0x7fff001fed64 = t463;
    *(uint8_t*)0x7fff001fed63 = t464;
    *(uint8_t*)0x7fff001fed62 = t465;
    *(uint8_t*)0x7fff001fed61 = t466;
    *(uint64_t*)0x7fff001fed60 = v6488;

    // 0x142ab838b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v6642;

    // 0x142ab83af: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t467;
    *(uint8_t*)0x7fff001fed8e = t468;
    *(uint8_t*)0x7fff001fed8d = t469;
    *(uint8_t*)0x7fff001fed8c = t470;
    *(uint8_t*)0x7fff001fed8b = t471;
    *(uint8_t*)0x7fff001fed8a = t472;
    *(uint8_t*)0x7fff001fed89 = t473;
    *(uint64_t*)0x7fff001fed88 = v6679;

    // 0x142ab83ce: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t474;
    *(uint8_t*)0x7fff001fed86 = t475;
    *(uint8_t*)0x7fff001fed85 = t476;
    *(uint8_t*)0x7fff001fed84 = t477;
    *(uint8_t*)0x7fff001fed83 = t478;
    *(uint8_t*)0x7fff001fed82 = t479;
    *(uint8_t*)0x7fff001fed81 = t480;
    *(uint64_t*)0x7fff001fed80 = v6714;

    // 0x142ab83da: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x78;
    *(uint8_t*)0x7fff001fedbe = 0xbf;
    *(uint8_t*)0x7fff001fedbd = 0xbd;
    *(uint8_t*)0x7fff001fedbc = 0x7e;
    *(uint8_t*)0x7fff001fedbb = 0xb1;
    *(uint8_t*)0x7fff001fedba = 0xb8;
    *(uint8_t*)0x7fff001fedb9 = 0x62;
    *(uint64_t*)0x7fff001fedb8 = v6733;

    // 0x142ab83f0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6758;

    // 0x142ab8422: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6830;

    // 0x142ab8429: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6849;

    // 0x142ab8475: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t481;
    *(uint8_t*)0x7fff001fed7e = t482;
    *(uint8_t*)0x7fff001fed7d = t483;
    *(uint8_t*)0x7fff001fed7c = t484;
    *(uint8_t*)0x7fff001fed7b = t485;
    *(uint8_t*)0x7fff001fed7a = t486;
    *(uint8_t*)0x7fff001fed79 = t487;
    *(uint64_t*)0x7fff001fed78 = v6942;

    // 0x142ab84db: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6453;

    // 0x142ab84e6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t488;
    *(uint8_t*)0x7fff001fed76 = t489;
    *(uint8_t*)0x7fff001fed75 = t490;
    *(uint8_t*)0x7fff001fed74 = t491;
    *(uint8_t*)0x7fff001fed73 = t492;
    *(uint8_t*)0x7fff001fed72 = t493;
    *(uint8_t*)0x7fff001fed71 = t494;
    *(uint64_t*)0x7fff001fed70 = v7083;

    // 0x142ab8505: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t495;
    *(uint8_t*)0x7fff001fed6e = t496;
    *(uint8_t*)0x7fff001fed6d = t497;
    *(uint8_t*)0x7fff001fed6c = t498;
    *(uint8_t*)0x7fff001fed6b = t499;
    *(uint8_t*)0x7fff001fed6a = t500;
    *(uint8_t*)0x7fff001fed69 = t501;
    *(uint64_t*)0x7fff001fed68 = v7118;

    // 0x142ab8573: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7260;

    // 0x142ab857a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7279;

    // 0x142ab85c9: and esi, 0x5a6c49b
    *(bytes<0>*)<sym> = t502;

    // 0x142ab85cf: cmp rdx, rcx
    *(bytes<0>*)<sym> = t503;

    // 0x142ab85d2: adc r15d, 0
    *(bytes<0>*)<sym> = t504;

    // 0x142ab85d9: cmp rdx, rax
    *(bytes<0>*)<sym> = t505;

    // 0x142ab85dc: sbb r15d, esi
    *(bytes<0>*)<sym> = t506;

    // 0x142ab85df: add r15d, 0x12d3624d
    *(bytes<0>*)<sym> = t507;

    // 0x142ab85f7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t508;
    *(uint8_t*)0x7fff001fed56 = t509;
    *(uint8_t*)0x7fff001fed55 = t510;
    *(uint8_t*)0x7fff001fed54 = t511;
    *(uint8_t*)0x7fff001fed53 = t512;
    *(uint8_t*)0x7fff001fed52 = t513;
    *(uint8_t*)0x7fff001fed51 = t514;
    *(uint64_t*)0x7fff001fed50 = v7447;

    // 0x142ab8602: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t515;
    *(uint8_t*)0x7fff001fedee = t516;
    *(uint8_t*)0x7fff001feded = t517;
    *(uint8_t*)0x7fff001fedec = t518;
    *(uint8_t*)0x7fff001fedeb = t519;
    *(uint8_t*)0x7fff001fedea = t520;
    *(uint8_t*)0x7fff001fede9 = t521;
    *(uint64_t*)0x7fff001fede8 = v7466;

    // 0x142ab860e: mov r8d, edi
    *(bytes<0>*)<sym> = t522;

    // 0x142ab8611: and r8d, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x142ab8614: mov eax, edi
    *(bytes<0>*)<sym> = t522;

    // 0x142ab8616: and eax, 0x18bda6
    *(bytes<0>*)<sym> = t524;

    // 0x142ab861b: add eax, eax
    *(bytes<0>*)<sym> = t525;

    // 0x142ab861d: lea edx, [rdi + 0x38bda6]
    *(bytes<0>*)<sym> = t526;

    // 0x142ab8623: and edx, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x142ab8625: neg eax
    *(bytes<0>*)<sym> = t528;

    // 0x142ab8627: lea r9d, [rdi + rax]
    *(bytes<0>*)<sym> = t529;

    // 0x142ab862b: add r9d, 0x38bda6
    *(bytes<0>*)<sym> = t530;

    // 0x142ab8632: and r9d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x142ab863c: mov r12d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x142ab863f: and r12d, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x142ab8649: and eax, 0x395647
    *(bytes<0>*)<sym> = t534;

    // 0x142ab8650: cmp r9d, edx
    *(bytes<0>*)<sym> = t535;

    // 0x142ab8657: cmp edx, r8d
    *(bytes<0>*)<sym> = t536;

    // 0x142ab865a: adc ecx, 0x1cab23
    *(bytes<0>*)<sym> = t537;

    // 0x142ab8662: sub edx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x142ab8664: sub edx, esi
    *(bytes<0>*)<sym> = t539;

    // 0x142ab8670: and r8d, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x142ab8673: and ecx, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x142ab8680: and edi, 0x79b4
    *(bytes<0>*)<sym> = t542;

    // 0x142ab8686: add eax, esi
    *(bytes<0>*)<sym> = t543;

    // 0x142ab8688: neg eax
    *(bytes<0>*)<sym> = t544;

    // 0x142ab868c: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t545;

    // 0x142ab8694: and ebx, esi
    *(bytes<0>*)<sym> = t546;

    // 0x142ab8698: cmp r8d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x142ab869e: or eax, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x142ab86a0: or eax, edi
    *(bytes<0>*)<sym> = t549;

    // 0x142ab86a2: cmp ecx, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x142ab86b0: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t551;
    *(uint8_t*)0x7fff001fee46 = t552;
    *(uint8_t*)0x7fff001fee45 = t553;
    *(uint8_t*)0x7fff001fee44 = t554;
    *(uint8_t*)0x7fff001fee43 = t555;
    *(uint8_t*)0x7fff001fee42 = t556;
    *(uint8_t*)0x7fff001fee41 = t557;
    *(uint64_t*)0x7fff001fee40 = v7794;

    // 0x142ab86bb: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t558;
    *(uint8_t*)0x7fff001fee4e = t559;
    *(uint8_t*)0x7fff001fee4d = t560;
    *(uint8_t*)0x7fff001fee4c = t561;
    *(uint8_t*)0x7fff001fee4b = t562;
    *(uint8_t*)0x7fff001fee4a = t563;
    *(uint8_t*)0x7fff001fee49 = t564;
    *(uint64_t*)0x7fff001fee48 = v7807;

    // 0x142ab86c0: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t565;
    *(uint8_t*)0x7fff001fee76 = t566;
    *(uint8_t*)0x7fff001fee75 = t567;
    *(uint8_t*)0x7fff001fee74 = t568;
    *(uint8_t*)0x7fff001fee73 = t569;
    *(uint8_t*)0x7fff001fee72 = t570;
    *(uint8_t*)0x7fff001fee71 = t571;
    *(uint64_t*)0x7fff001fee70 = v6618;

    // 0x142ab86cc: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7831;

    // 0x142ab86d8: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t572;
    *(uint8_t*)0x7fff001fee96 = t573;
    *(uint8_t*)0x7fff001fee95 = t574;
    *(uint8_t*)0x7fff001fee94 = t575;
    *(uint8_t*)0x7fff001fee93 = t576;
    *(uint8_t*)0x7fff001fee92 = t577;
    *(uint8_t*)0x7fff001fee91 = t578;
    *(uint64_t*)0x7fff001fee90 = v7844;

    // 0x142ab86e4: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t579;
    *(uint8_t*)0x7fff001feece = t580;
    *(uint8_t*)0x7fff001feecd = t581;
    *(uint8_t*)0x7fff001feecc = t582;
    *(uint8_t*)0x7fff001feecb = t583;
    *(uint8_t*)0x7fff001feeca = t584;
    *(uint8_t*)0x7fff001feec9 = t585;
    *(uint64_t*)0x7fff001feec8 = v7857;

    // 0x142ab86f0: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7870;

    // 0x142ab86fc: mov qword ptr [r12 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7883;

    // 0x142ab8704: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t586;
    *(uint8_t*)0x7fff001fef2e = t587;
    *(uint8_t*)0x7fff001fef2d = t588;
    *(uint8_t*)0x7fff001fef2c = t589;
    *(uint8_t*)0x7fff001fef2b = t590;
    *(uint8_t*)0x7fff001fef2a = t591;
    *(uint8_t*)0x7fff001fef29 = t592;
    *(uint64_t*)0x7fff001fef28 = v6918;

    // 0x142ab8713: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t593;
    *(uint8_t*)0x7fff001fef3e = t594;
    *(uint8_t*)0x7fff001fef3d = t595;
    *(uint8_t*)0x7fff001fef3c = t596;
    *(uint8_t*)0x7fff001fef3b = t597;
    *(uint8_t*)0x7fff001fef3a = t598;
    *(uint8_t*)0x7fff001fef39 = t599;
    *(uint64_t*)0x7fff001fef38 = v7907;

    // 0x142ab871b: mov qword ptr [r12 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v7048;

    // 0x142ab872a: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t600;
    *(uint8_t*)0x7fff001fef96 = t601;
    *(uint8_t*)0x7fff001fef95 = t602;
    *(uint8_t*)0x7fff001fef94 = t603;
    *(uint8_t*)0x7fff001fef93 = t604;
    *(uint8_t*)0x7fff001fef92 = t605;
    *(uint8_t*)0x7fff001fef91 = t606;
    *(uint64_t*)0x7fff001fef90 = v7931;

    // 0x142ab8739: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t607;
    *(uint8_t*)0x7fff001fef9e = t608;
    *(uint8_t*)0x7fff001fef9d = t609;
    *(uint8_t*)0x7fff001fef9c = t610;
    *(uint8_t*)0x7fff001fef9b = t611;
    *(uint8_t*)0x7fff001fef9a = t612;
    *(uint8_t*)0x7fff001fef99 = t613;
    *(uint64_t*)0x7fff001fef98 = v7944;

    // 0x142ab8745: mov qword ptr [r12 + 0x160], rcx
    *(uint64_t*)0x7fff001fefa0 = v7957;

    // 0x142ab8751: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v7970;

    // 0x142ab8759: adc edx, 0
    *(bytes<0>*)<sym> = t614;

    // 0x142ab875c: sub edx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x142ab876b: add edx, 0x83cda
    *(bytes<0>*)<sym> = t616;

    // 0x142ab87b7: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t617;
    *(uint8_t*)0x7fff001fefb6 = t618;
    *(uint8_t*)0x7fff001fefb5 = t619;
    *(uint8_t*)0x7fff001fefb4 = t620;
    *(uint8_t*)0x7fff001fefb3 = t621;
    *(uint8_t*)0x7fff001fefb2 = t622;
    *(uint8_t*)0x7fff001fefb1 = t623;
    *(uint64_t*)0x7fff001fefb0 = v8116;

    // 0x142ab87f1: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t624;
    *(uint8_t*)0x7fff001fefbe = t625;
    *(uint8_t*)0x7fff001fefbd = t626;
    *(uint8_t*)0x7fff001fefbc = t627;
    *(uint8_t*)0x7fff001fefbb = t628;
    *(uint8_t*)0x7fff001fefba = t629;
    *(uint8_t*)0x7fff001fefb9 = t630;
    *(uint64_t*)0x7fff001fefb8 = v8180;

    // 0x142ab87f9: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t631;
    *(uint8_t*)0x7fff001fefc6 = t632;
    *(uint8_t*)0x7fff001fefc5 = t633;
    *(uint8_t*)0x7fff001fefc4 = t634;
    *(uint8_t*)0x7fff001fefc3 = t635;
    *(uint8_t*)0x7fff001fefc2 = t636;
    *(uint8_t*)0x7fff001fefc1 = t637;
    *(uint64_t*)0x7fff001fefc0 = v8188;

    // 0x142ab8866: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t638;
    *(uint8_t*)0x7fff001fefde = t639;
    *(uint8_t*)0x7fff001fefdd = t640;
    *(uint8_t*)0x7fff001fefdc = t641;
    *(uint8_t*)0x7fff001fefdb = t642;
    *(uint8_t*)0x7fff001fefda = t643;
    *(uint8_t*)0x7fff001fefd9 = t644;
    *(uint64_t*)0x7fff001fefd8 = v8302;

    // 0x142ab8889: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8332;

    // 0x142ab88be: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8385;

    // 0x1404710a7: call 0x14038d18e
    *(uint64_t*)0x7fff001fee38 = 0x1404710ac;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    *(bytes<0>*)<sym> = t645;

    // 0x1404710b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1404710b8;

    // 0x140173402: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v8652;

    // 0x140173404: push r14
    *(uint8_t*)0x7fff001fefef = t646;
    *(uint8_t*)0x7fff001fefee = t647;
    *(uint8_t*)0x7fff001fefed = t648;
    *(uint8_t*)0x7fff001fefec = t649;
    *(uint8_t*)0x7fff001fefeb = t650;
    *(uint8_t*)0x7fff001fefea = t651;
    *(uint8_t*)0x7fff001fefe9 = t652;
    *(uint64_t*)0x7fff001fefe8 = v8628;

    // 0x140173406: push r13
    *(uint8_t*)0x7fff001fefe7 = t653;
    *(uint8_t*)0x7fff001fefe6 = t654;
    *(uint8_t*)0x7fff001fefe5 = t655;
    *(uint8_t*)0x7fff001fefe4 = t656;
    *(uint8_t*)0x7fff001fefe3 = t657;
    *(uint8_t*)0x7fff001fefe2 = t658;
    *(uint8_t*)0x7fff001fefe1 = t659;
    *(uint64_t*)0x7fff001fefe0 = v8650;

    // 0x140173408: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8626;

    // 0x14017340a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t660;
    *(uint8_t*)0x7fff001fefd6 = t661;
    *(uint8_t*)0x7fff001fefd5 = t662;
    *(uint8_t*)0x7fff001fefd4 = t663;
    *(uint8_t*)0x7fff001fefd3 = t664;
    *(uint8_t*)0x7fff001fefd2 = t665;
    *(uint8_t*)0x7fff001fefd1 = t666;
    *(uint64_t*)0x7fff001fefd0 = v8636;

    // 0x14017340b: push rdi
    *(uint8_t*)0x7fff001fefcf = t667;
    *(uint8_t*)0x7fff001fefce = t668;
    *(uint8_t*)0x7fff001fefcd = t669;
    *(uint8_t*)0x7fff001fefcc = t670;
    *(uint8_t*)0x7fff001fefcb = t671;
    *(uint8_t*)0x7fff001fefca = t672;
    *(uint8_t*)0x7fff001fefc9 = t673;
    *(uint64_t*)0x7fff001fefc8 = v8668;

    // 0x14017340c: push rbx
    *(uint8_t*)0x7fff001fefc7 = t674;
    *(uint8_t*)0x7fff001fefc6 = t675;
    *(uint8_t*)0x7fff001fefc5 = t676;
    *(uint8_t*)0x7fff001fefc4 = t677;
    *(uint8_t*)0x7fff001fefc3 = t678;
    *(uint8_t*)0x7fff001fefc2 = t679;
    *(uint8_t*)0x7fff001fefc1 = t680;
    *(uint64_t*)0x7fff001fefc0 = v8666;

    // 0x140173414: movdqa xmmword ptr [rsp + 0x130], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14017341e: movdqa xmmword ptr [rsp + 0x120], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x140173428: movdqa xmmword ptr [rsp + 0x110], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140173432: movdqa xmmword ptr [rsp + 0x100], xmm7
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

    // 0x14017343b: movdqa xmmword ptr [rsp + 0xf0], xmm6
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

    // 0x1401734a8: call 0x14027c200
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x17;
    *(uint8_t*)0x7fff001fee79 = 0x34;
    *(uint64_t*)0x7fff001fee78 = 0x1401734ad;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t681;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t682;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee77 = t683;
    *(uint8_t*)0x7fff001fee76 = t684;
    *(uint8_t*)0x7fff001fee75 = t685;
    *(uint8_t*)0x7fff001fee74 = t686;
    *(uint8_t*)0x7fff001fee73 = t687;
    *(uint8_t*)0x7fff001fee72 = t688;
    *(uint8_t*)0x7fff001fee71 = t689;
    *(uint64_t*)0x7fff001fee70 = v8882;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x1;
    *(uint8_t*)0x7fff001fee6b = 0x40;
    *(uint8_t*)0x7fff001fee6a = 0x27;
    *(uint8_t*)0x7fff001fee69 = 0xc3;
    *(uint64_t*)0x7fff001fee68 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee67 = 0x1;
    *(uint8_t*)0x7fff001fee66 = 0x1;
    *(uint8_t*)0x7fff001fee65 = 0x1;
    *(uint8_t*)0x7fff001fee64 = 0x1;
    *(uint8_t*)0x7fff001fee63 = 0x1;
    *(uint8_t*)0x7fff001fee62 = 0x1;
    *(uint8_t*)0x7fff001fee61 = 0x1;
    *(uint64_t*)0x7fff001fee60 = v8988;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee5f = t690;
    *(uint8_t*)0x7fff001fee5e = t691;
    *(uint8_t*)0x7fff001fee5d = t692;
    *(uint8_t*)0x7fff001fee5c = t693;
    *(uint8_t*)0x7fff001fee5b = t694;
    *(uint8_t*)0x7fff001fee5a = t695;
    *(uint8_t*)0x7fff001fee59 = t696;
    *(uint64_t*)0x7fff001fee58 = v8947;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8990;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xee;
    *(uint64_t*)0x7fff001fee48 = v8963;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xee;
    *(uint64_t*)0x7fff001fee40 = v8984;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x27;
    *(uint8_t*)0x7fff001fee09 = 0xc3;
    *(uint64_t*)0x7fff001fee08 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee07 = t697;
    *(uint8_t*)0x7fff001fee06 = t698;
    *(uint8_t*)0x7fff001fee05 = t699;
    *(uint8_t*)0x7fff001fee04 = t700;
    *(uint8_t*)0x7fff001fee03 = t701;
    *(uint8_t*)0x7fff001fee02 = t702;
    *(uint8_t*)0x7fff001fee01 = t703;
    *(uint64_t*)0x7fff001fee00 = v8884;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x3;
    *(uint8_t*)0x7fff001fedf1 = 0x6;
    *(uint32_t*)0x7fff001fedf0 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fedf7 = 0x2;
    *(uint8_t*)0x7fff001fedf6 = 0x10;
    *(uint8_t*)0x7fff001fedf5 = 0x8;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xba;
    *(uint8_t*)0x7fff001fedf9 = 0xe3;
    *(uint32_t*)0x7fff001fedf8 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fedff = 0xbf;
    *(uint8_t*)0x7fff001fedfe = 0xeb;
    *(uint8_t*)0x7fff001fedfd = 0xfb;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint32_t*)0x7fff001fedfc = 0xbfebfbff;
```
