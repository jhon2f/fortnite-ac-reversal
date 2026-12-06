# Devirtualized pseudocode — chain driver_140462722

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140462722` |
| seed | `0x19111430efa508bf` |
| insns_emulated | `3362` |
| expected_insns | `699` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1452` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 669 |
| raw mem_writes | 6184 |
| stmts after lifting | 1735 |
| constant-only writes before fold | 920 |
| constant-only writes after fold  | 920 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 416 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xe8
   rcx = 0x11
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1454
```

## CSE common sub-expressions

```
    t1 = (v2891 + v2807)
    t2 = (v2932 * v2050)
    t3 = (v2930 + v2898)
    t4 = (v2970 * v2051)
    t5 = (v2792 & v2987)
    t6 = (v2998 >> 0x23)
    t7 = (v2989 + v3007)
    t8 = (v3009 & v2987)
    t9 = zext<?>(v3039)
   t10 = zext<?>(v3042)
   t11 = (v3043 << 0x23)
   t12 = (v3024 - v2839)
   t13 = (v3201 + v3194)
   t14 = (0x20 + v3011)
   t15 = (v3235 & v2987)
   t16 = zext<?>(v3254)
   t17 = (v3255 << 0x23)
   t18 = (v3237 - v3225)
   t19 = (v3270 + v3263)
   t20 = (v3605 * v2917)
   t21 = (v3612 - v3616)
   t22 = (v3595 + v3618)
   t23 = (v3997 - v4007)
   t24 = (v4207 ^ v4203)
   t25 = (v4209 * v4203)
   t26 = (v4220 >> 0x3c)
   t27 = (v4229 >> 0x20)
   t28 = (v4231 >> (zext<64>(extract<7:0>(v4222)) & 0x3f))
   t29 = (v4247 ^ v4245)
   t30 = (v4251 * v4245)
   t31 = (v4262 >> 0x3c)
   t32 = (v4271 >> 0x20)
   t33 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
   t34 = (v4238 ^ v4216)
   t35 = (v4287 * v4203)
   t36 = (v4280 ^ v4258)
   t37 = (v4298 * v4245)
   t38 = (v4294 ^ v4305)
   t39 = (v4316 + v4309)
   t40 = (v4328 ^ v4326)
   t41 = (v4330 * v4326)
   t42 = (v4341 >> 0x3c)
   t43 = (v4350 >> 0x20)
   t44 = (v4352 >> (zext<64>(extract<7:0>(v4343)) & 0x3f))
   t45 = (v4359 ^ v4337)
   t46 = (v4366 * v4326)
   t47 = (v4373 ^ v4305)
   t48 = (v4384 ^ v4377)
   t49 = (v4395 ^ v4393)
   t50 = (v4397 * v4393)
   t51 = (v4408 >> 0x3c)
   t52 = (v4417 >> 0x20)
   t53 = (v4419 >> (zext<64>(extract<7:0>(v4410)) & 0x3f))
   t54 = (v4426 ^ v4404)
   t55 = (v4433 * v4393)
   t56 = (v4440 ^ v4305)
   t57 = (v4451 ^ v4444)
   t58 = (v4453 | v4386)
   t59 = concat(0x0, ((v4472 == 1) ? 0x1 : 0x0))
   t60 = (v4478 ^ v4476)
   t61 = (v4480 * v4476)
   t62 = (v4491 >> 0x3c)
   t63 = (v4500 >> 0x20)
   t64 = (v4502 >> (zext<64>(extract<7:0>(v4493)) & 0x3f))
   t65 = (v4509 ^ v4487)
   t66 = (v4516 * v4476)
   t67 = (v4523 ^ v4305)
   t68 = concat(0x0, ((v4542 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4548)
   t70 = (v4573 ^ v4569)
   t71 = (v4575 * v4569)
   t72 = (v4586 >> 0x3c)
   t73 = (v4595 >> 0x20)
   t74 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
   t75 = (v4613 ^ v4611)
   t76 = (v4615 * v4611)
   t77 = (v4626 >> 0x3c)
   t78 = (v4635 >> 0x20)
   t79 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
   t80 = (v4604 ^ v4582)
   t81 = (v4651 * v4569)
   t82 = (v4644 ^ v4622)
   t83 = (v4662 * v4611)
   t84 = (v4669 ^ v4658)
   t85 = (v4680 ^ v4673)
   t86 = (v4691 ^ v4689)
   t87 = (v4693 * v4689)
   t88 = (v4704 >> 0x3c)
   t89 = (v4713 >> 0x20)
   t90 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t91 = (v4722 ^ v4700)
   t92 = (v4729 * v4689)
   t93 = (v4736 ^ v4658)
   t94 = (v4747 ^ v4740)
   t95 = (v4758 ^ v4756)
   t96 = (v4760 * v4756)
   t97 = (v4771 >> 0x3c)
   t98 = (v4780 >> 0x20)
   t99 = (v4782 >> (zext<64>(extract<7:0>(v4773)) & 0x3f))
  t100 = (v4749 | v4682)
  t101 = (v4789 ^ v4767)
  t102 = (v4803 * v4756)
  t103 = (v4810 ^ v4658)
  t104 = (v4821 ^ v4814)
  t105 = (v4318 * v4556)
  t106 = (v4845 - v4830)
  t107 = (v4823 | v4796)
  t108 = concat(0x0, ((v4873 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v4877)
  t110 = (v4943 - v4830)
  t111 = (v4966 + v4958)
  t112 = (v4830 + v3051)
  t113 = (v4992 + v4984)
  t114 = (v5038 * v2989)
  t115 = (v5040 + v5046)
  t116 = (v5160 & v4571)
  t117 = (v5164 + v5164)
  t118 = (v4571 + v5179)
  t119 = (v5181 - v5171)
  t120 = (v5212 + v5204)
  t121 = (v5183 & v5226)
  t122 = (v5235 >> 0x23)
  t123 = (v5162 >> 0x22)
  t124 = zext<?>(v5251)
  t125 = zext<?>(v5267)
  t126 = (v5185 & v5226)
  t127 = zext<?>(v5291)
  t128 = zext<?>(v5300)
  t129 = (v5301 << 0x23)
  t130 = (v5309 | v5276)
  t131 = (v5323 + v5316)
  t132 = (v5419 - v5417)
  t133 = (v5452 - v5454)
  t134 = -(v5554)
  t135 = (v5564 - v5552)
  t136 = -(v5731)
  t137 = (v5743 + v5735)
  t138 = (v5755 - v5731)
  t139 = (v5782 + v5774)
  t140 = (v5316 - v5823)
  t141 = (v5865 - v5552)
  t142 = (v5883 * v5885)
  t143 = (v5891 + v5887)
  t144 = (v5905 * v5925)
  t145 = (v5867 - v5970)
  t146 = (v6005 - v6012)
  t147 = (v6022 + v6014)
  t148 = (v6162 * v5885)
  t149 = (v6176 + v6168)
  t150 = (v6164 + v3103)
  t151 = (v6206 + v5006)
  t152 = (v6222 + v6214)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2898)
  t238 = extract<55:48>(v2898)
  t239 = extract<47:40>(v2898)
  t240 = extract<39:32>(v2898)
  t241 = extract<31:24>(v2898)
  t242 = extract<23:16>(v2898)
  t243 = extract<15:8>(v2898)
  t244 = extract<63:56>(v2807)
  t245 = extract<55:48>(v2807)
  t246 = extract<47:40>(v2807)
  t247 = extract<39:32>(v2807)
  t248 = extract<31:24>(v2807)
  t249 = extract<23:16>(v2807)
  t250 = extract<15:8>(v2807)
  t251 = extract<63:56>(v2934)
  t252 = extract<55:48>(v2934)
  t253 = extract<47:40>(v2934)
  t254 = extract<39:32>(v2934)
  t255 = extract<31:24>(v2934)
  t256 = extract<23:16>(v2934)
  t257 = extract<15:8>(v2934)
  t258 = extract<63:56>(v2949)
  t259 = extract<55:48>(v2949)
  t260 = extract<47:40>(v2949)
  t261 = extract<39:32>(v2949)
  t262 = extract<31:24>(v2949)
  t263 = extract<23:16>(v2949)
  t264 = extract<15:8>(v2949)
  t265 = extract<63:56>(v2972)
  t266 = extract<55:48>(v2972)
  t267 = extract<47:40>(v2972)
  t268 = extract<39:32>(v2972)
  t269 = extract<31:24>(v2972)
  t270 = extract<23:16>(v2972)
  t271 = extract<15:8>(v2972)
  t272 = extract<63:56>(v2989)
  t273 = extract<55:48>(v2989)
  t274 = extract<47:40>(v2989)
  t275 = extract<39:32>(v2989)
  t276 = extract<31:24>(v2989)
  t277 = extract<23:16>(v2989)
  t278 = extract<15:8>(v2989)
  t279 = (v3024 - v3007)
  t280 = extract<31:0>(v3000)
  t281 = (v3039 + zext<?>(v3033))
  t282 = extract<63:56>(v3077)
  t283 = extract<55:48>(v3077)
  t284 = extract<47:40>(v3077)
  t285 = extract<39:32>(v3077)
  t286 = extract<31:24>(v3077)
  t287 = extract<23:16>(v3077)
  t288 = extract<15:8>(v3077)
  t289 = extract<63:56>(v3090)
  t290 = extract<55:48>(v3090)
  t291 = extract<47:40>(v3090)
  t292 = extract<39:32>(v3090)
  t293 = extract<31:24>(v3090)
  t294 = extract<23:16>(v3090)
  t295 = extract<15:8>(v3090)
  t296 = extract<63:56>(v3129)
  t297 = extract<55:48>(v3129)
  t298 = extract<47:40>(v3129)
  t299 = extract<39:32>(v3129)
  t300 = extract<31:24>(v3129)
  t301 = extract<23:16>(v3129)
  t302 = extract<15:8>(v3129)
  t303 = extract<63:56>(v3142)
  t304 = extract<55:48>(v3142)
  t305 = extract<47:40>(v3142)
  t306 = extract<39:32>(v3142)
  t307 = extract<31:24>(v3142)
  t308 = extract<23:16>(v3142)
  t309 = extract<15:8>(v3142)
  t310 = extract<63:56>(v3155)
  t311 = extract<55:48>(v3155)
  t312 = extract<47:40>(v3155)
  t313 = extract<39:32>(v3155)
  t314 = extract<31:24>(v3155)
  t315 = extract<23:16>(v3155)
  t316 = extract<15:8>(v3155)
  t317 = extract<63:56>(v3168)
  t318 = extract<55:48>(v3168)
  t319 = extract<47:40>(v3168)
  t320 = extract<39:32>(v3168)
  t321 = extract<31:24>(v3168)
  t322 = extract<23:16>(v3168)
  t323 = extract<15:8>(v3168)
  t324 = extract<63:56>(v2957)
  t325 = extract<55:48>(v2957)
  t326 = extract<47:40>(v2957)
  t327 = extract<39:32>(v2957)
  t328 = extract<31:24>(v2957)
  t329 = extract<23:16>(v2957)
  t330 = extract<15:8>(v2957)
  t331 = (v3237 - v2991)
  t332 = (extract<31:0>(v3000) + zext<?>(v3246))
  t333 = (v4527 - v4534)
  t334 = (extract<31:0>(v4546) & extract<31:0>(v4474))
  t335 = extract<63:56>(v4549)
  t336 = extract<55:48>(v4549)
  t337 = extract<47:40>(v4549)
  t338 = extract<39:32>(v4549)
  t339 = extract<31:24>(v4548)
  t340 = extract<23:16>(v4548)
  t341 = extract<15:8>(v4548)
  t342 = extract<31:0>(v4875)
  t343 = extract<63:56>(v5006)
  t344 = extract<55:48>(v5006)
  t345 = extract<47:40>(v5006)
  t346 = extract<39:32>(v5006)
  t347 = extract<31:24>(v5006)
  t348 = extract<23:16>(v5006)
  t349 = extract<15:8>(v5006)
  t350 = extract<63:56>(v5014)
  t351 = extract<55:48>(v5014)
  t352 = extract<47:40>(v5014)
  t353 = extract<39:32>(v5014)
  t354 = extract<31:24>(v5014)
  t355 = extract<23:16>(v5014)
  t356 = extract<15:8>(v5014)
  t357 = (extract<31:0>(v5244) & 0x18271253)
  t358 = (v5228 - v5179)
  t359 = (extract<31:0>(v5237) + zext<?>(v5261))
  t360 = (v5228 - v5276)
  t361 = (v5267 - (v5251 + zext<?>(v5285)))
  t362 = (v5291 + 0xc138929)
  t363 = extract<63:56>(v5433)
  t364 = extract<55:48>(v5433)
  t365 = extract<47:40>(v5433)
  t366 = extract<39:32>(v5433)
  t367 = extract<31:24>(v5433)
  t368 = extract<23:16>(v5433)
  t369 = extract<15:8>(v5433)
  t370 = extract<63:56>(v5468)
  t371 = extract<55:48>(v5468)
  t372 = extract<47:40>(v5468)
  t373 = extract<39:32>(v5468)
  t374 = extract<31:24>(v5468)
  t375 = extract<23:16>(v5468)
  t376 = extract<15:8>(v5468)
  t377 = extract<63:56>(v5712)
  t378 = extract<55:48>(v5712)
  t379 = extract<47:40>(v5712)
  t380 = extract<39:32>(v5712)
  t381 = extract<31:24>(v5712)
  t382 = extract<23:16>(v5712)
  t383 = extract<15:8>(v5712)
  t384 = extract<63:56>(v5804)
  t385 = extract<55:48>(v5804)
  t386 = extract<47:40>(v5804)
  t387 = extract<39:32>(v5804)
  t388 = extract<31:24>(v5804)
  t389 = extract<23:16>(v5804)
  t390 = extract<15:8>(v5804)
  t391 = extract<63:56>(v5837)
  t392 = extract<55:48>(v5837)
  t393 = extract<47:40>(v5837)
  t394 = extract<39:32>(v5837)
  t395 = extract<31:24>(v5837)
  t396 = extract<23:16>(v5837)
  t397 = extract<15:8>(v5837)
  t398 = extract<63:56>(v5951)
  t399 = extract<55:48>(v5951)
  t400 = extract<47:40>(v5951)
  t401 = extract<39:32>(v5951)
  t402 = extract<31:24>(v5951)
  t403 = extract<23:16>(v5951)
  t404 = extract<15:8>(v5951)
  t405 = extract<63:56>(v5984)
  t406 = extract<55:48>(v5984)
  t407 = extract<47:40>(v5984)
  t408 = extract<39:32>(v5984)
  t409 = extract<31:24>(v5984)
  t410 = extract<23:16>(v5984)
  t411 = extract<15:8>(v5984)
  t412 = extract<63:56>(v6036)
  t413 = extract<55:48>(v6036)
  t414 = extract<47:40>(v6036)
  t415 = extract<39:32>(v6036)
  t416 = extract<31:24>(v6036)
  t417 = extract<23:16>(v6036)
  t418 = extract<15:8>(v6036)
  t419 = extract<63:56>(v6083)
  t420 = extract<55:48>(v6083)
  t421 = extract<47:40>(v6083)
  t422 = extract<39:32>(v6083)
  t423 = extract<31:24>(v6083)
  t424 = extract<23:16>(v6083)
  t425 = extract<15:8>(v6083)
  t426 = extract<7:0>(v6292)
  t427 = (0x2 * extract<7:0>(v6292))
  t428 = (0x3 * extract<7:0>(v6292))
  t429 = (0x4 * extract<7:0>(v6292))
  t430 = (0x5 * extract<7:0>(v6292))
  t431 = (0x6 * extract<7:0>(v6292))
  t432 = (0x7 * extract<7:0>(v6292))
  t433 = (0x8 * extract<7:0>(v6292))
  t434 = (0x9 * extract<7:0>(v6292))
  t435 = (0xa * extract<7:0>(v6292))
  t436 = (0xb * extract<7:0>(v6292))
  t437 = (0xc * extract<7:0>(v6292))
  t438 = (0xd * extract<7:0>(v6292))
  t439 = (0xe * extract<7:0>(v6292))
  t440 = (0xf * extract<7:0>(v6292))
  t441 = (0x10 * extract<7:0>(v6292))
  t442 = (0x11 * extract<7:0>(v6292))
  t443 = (0x12 * extract<7:0>(v6292))
  t444 = (0x13 * extract<7:0>(v6292))
  t445 = (0x14 * extract<7:0>(v6292))
  t446 = (0x15 * extract<7:0>(v6292))
  t447 = (0x16 * extract<7:0>(v6292))
  t448 = (0x17 * extract<7:0>(v6292))
  t449 = (0x18 * extract<7:0>(v6292))
  t450 = (0x19 * extract<7:0>(v6292))
  t451 = (0x1a * extract<7:0>(v6292))
  t452 = (0x1b * extract<7:0>(v6292))
  t453 = (0x1c * extract<7:0>(v6292))
  t454 = (0x1d * extract<7:0>(v6292))
  t455 = (0x1e * extract<7:0>(v6292))
  t456 = (0x1f * extract<7:0>(v6292))
  t457 = (0x20 * extract<7:0>(v6292))
  t458 = (0x21 * extract<7:0>(v6292))
  t459 = (0x22 * extract<7:0>(v6292))
  t460 = (0x23 * extract<7:0>(v6292))
  t461 = (0x24 * extract<7:0>(v6292))
  t462 = (0x25 * extract<7:0>(v6292))
  t463 = (0x26 * extract<7:0>(v6292))
  t464 = (0x27 * extract<7:0>(v6292))
  t465 = (0x28 * extract<7:0>(v6292))
  t466 = (0x29 * extract<7:0>(v6292))
  t467 = (0x2a * extract<7:0>(v6292))
  t468 = (0x2b * extract<7:0>(v6292))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142750db5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141299a0a: mov rbp, rsp
    rbp = v2770;

    // 0x141299a14: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x141299a19: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141299a25: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141299a2d: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141299a5d: mov rdx, r15
    rdx = v2839;

    // 0x141299a7a: add rcx, rsi
    rcx = v2873;

    // 0x141299a8a: add rsi, rdi
    rsi = t1;

    // 0x141299a94: mov rax, rdi
    rax = v2807;

    // 0x141299ab2: imul rdi, qword ptr [r12 + 0x30]
    rdi = t2;

    // 0x141299abc: add rdx, rsi
    rdx = t3;

    // 0x141299abf: mov r11, rdx
    r11 = v2949;

    // 0x141299ad3: imul rdx, qword ptr [r12 + 0xe8]
    rdx = t4;

    // 0x141299aed: mov rsi, r8
    rsi = v2792;

    // 0x141299af0: and r8, rbx
    r8 = t5;

    // 0x141299af3: mov rdi, rsi
    rdi = v2989;

    // 0x141299af6: shr rdi, 0x23
    rdi = t6;

    // 0x141299aff: lea r9, [rsi + rdx]
    r9 = t7;

    // 0x141299b03: mov r14, rsi
    r14 = v2989;

    // 0x141299b0a: and r9, rbx
    r9 = t8;

    // 0x141299b10: mov edx, edi
    rdx = t9;

    // 0x141299b12: adc edx, 0
    rdx = t10;

    // 0x141299b15: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141299b29: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141299b32: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141299b41: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141299b4d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141299b5c: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141299b6b: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141299b7a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141299b86: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141299ba0: shl rdx, 0x23
    rdx = t11;

    // 0x141299ba4: sub r9, r15
    r9 = t12;

    // 0x141299ba7: add r9, rdx
    r9 = t13;

    // 0x141299bb2: mov rdx, rcx
    rdx = v3221;

    // 0x141299bb5: mov r11, rcx
    r11 = v3221;

    // 0x141299bbb: lea rsi, [r14 + 0x20]
    rsi = t14;

    // 0x141299bbf: and rsi, rbx
    rsi = t15;

    // 0x141299bc9: adc edi, 0
    rdi = t16;

    // 0x141299bcc: shl rdi, 0x23
    rdi = t17;

    // 0x141299bd0: sub rsi, r11
    rsi = t18;

    // 0x141299bdd: mov r11, rcx
    r11 = v3252;

    // 0x141299be0: mov rbx, rcx
    rbx = v3252;

    // 0x141299be3: xor r11, r9
    r11 = v3278;

    // 0x141299bea: mov rcx, r11
    rcx = v3291;

    // 0x141299bf1: mov r8, r11
    r8 = v3291;

    // 0x141299bfb: add rsi, rdi
    rsi = t19;

    // 0x141299c0f: mov r9, rbx
    r9 = v3282;

    // 0x141299c12: xor r9, rdi
    r9 = v3339;

    // 0x141299c19: mov rcx, r9
    rcx = v3350;

    // 0x141299c20: mov r14, r9
    r14 = v3350;

    // 0x141299c27: shr r14, cl
    r14 = v3365;

    // 0x141299c4b: mov r8, rbx
    r8 = v3282;

    // 0x141299c52: xor r8, rdi
    r8 = v3406;

    // 0x141299c59: mov rcx, r8
    rcx = v3428;

    // 0x141299c60: mov r15, r8
    r15 = v3428;

    // 0x141299c94: mov r9, rbx
    r9 = v3282;

    // 0x141299c97: xor r9, r8
    r9 = v3500;

    // 0x141299c9e: mov rcx, r9
    rcx = v3511;

    // 0x141299ca5: mov r15, r9
    r15 = v3511;

    // 0x141299cf4: imul rcx, rax
    rcx = t20;

    // 0x141299cfc: sub rcx, r11
    rcx = t21;

    // 0x141299cff: add rdi, rcx
    rdi = t22;

    // 0x141299d0f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2794;

    // 0x141299d16: mov r9, r11
    r9 = v3645;

    // 0x141299d2d: add rax, rdi
    rax = v3665;

    // 0x141299d37: add r15, rax
    r15 = v3689;

    // 0x141299d45: mov r9, r10
    r9 = v2809;

    // 0x141299d65: add rsi, rdx
    rsi = v3227;

    // 0x141299d81: lea rdi, [rcx + rsi]
    rdi = v3781;

    // 0x141299db8: mov r8, qword ptr [rbp - 0x40]
    r8 = v3103;

    // 0x141299dbc: mov rsi, r8
    rsi = v3851;

    // 0x141299de3: mov rax, rcx
    rax = v3833;

    // 0x141299ded: add rax, rdx
    rax = v3227;

    // 0x141299df4: add rdi, rdx
    rdi = v3227;

    // 0x141299e3a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2794;

    // 0x141299e42: mov r10, r15
    r10 = v3855;

    // 0x141299e48: mov r15, qword ptr [rbp - 0x30]
    r15 = v3077;

    // 0x141299e4c: sub r10, r15
    r10 = t23;

    // 0x141299e53: add rax, r10
    rax = v4009;

    // 0x141299e98: add rsi, rdi
    rsi = v4086;

    // 0x141299ea2: add rdx, rsi
    rdx = v4110;

    // 0x141299ec1: sub rax, rsi
    rax = v4152;

    // 0x141299ed5: add rcx, rsi
    rcx = v4130;

    // 0x141299ef0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3155;

    // 0x141299ef4: mov rdi, rsi
    rdi = v4205;

    // 0x141299ef7: xor rdi, r8
    rdi = t24;

    // 0x141299efa: imul rdi, r8
    rdi = t25;

    // 0x141299efe: mov rcx, rdi
    rcx = v4216;

    // 0x141299f01: shr rcx, 0x3c
    rcx = t26;

    // 0x141299f05: mov rdx, rdi
    rdx = v4216;

    // 0x141299f08: shr rdx, 0x20
    rdx = t27;

    // 0x141299f0c: shr rdx, cl
    rdx = t28;

    // 0x141299f19: mov rax, rsi
    rax = v4205;

    // 0x141299f1c: mov r9, rsi
    r9 = v4205;

    // 0x141299f1f: xor rax, r10
    rax = t29;

    // 0x141299f22: imul rax, r10
    rax = t30;

    // 0x141299f26: mov rcx, rax
    rcx = v4258;

    // 0x141299f29: shr rcx, 0x3c
    rcx = t31;

    // 0x141299f2d: mov rsi, rax
    rsi = v4258;

    // 0x141299f30: shr rsi, 0x20
    rsi = t32;

    // 0x141299f34: shr rsi, cl
    rsi = t33;

    // 0x141299f37: xor rdx, rdi
    rdx = t34;

    // 0x141299f3a: imul rdx, r8
    rdx = t35;

    // 0x141299f3e: xor rsi, rax
    rsi = t36;

    // 0x141299f41: imul rsi, r10
    rsi = t37;

    // 0x141299f45: xor rdx, rsi
    rdx = t38;

    // 0x141299f52: add r8, rdx
    r8 = t39;

    // 0x141299f5f: mov rdx, r9
    rdx = v4249;

    // 0x141299f62: xor rdx, rax
    rdx = t40;

    // 0x141299f65: imul rdx, rax
    rdx = t41;

    // 0x141299f69: mov rcx, rdx
    rcx = v4337;

    // 0x141299f6c: shr rcx, 0x3c
    rcx = t42;

    // 0x141299f70: mov rdi, rdx
    rdi = v4337;

    // 0x141299f73: shr rdi, 0x20
    rdi = t43;

    // 0x141299f77: shr rdi, cl
    rdi = t44;

    // 0x141299f7a: xor rdi, rdx
    rdi = t45;

    // 0x141299f7d: imul rdi, rax
    rdi = t46;

    // 0x141299f81: xor rdi, rsi
    rdi = t47;

    // 0x141299f8e: xor rax, rdi
    rax = t48;

    // 0x141299f9b: mov rdi, r9
    rdi = v4249;

    // 0x141299f9e: xor rdi, rdx
    rdi = t49;

    // 0x141299fa1: imul rdi, rdx
    rdi = t50;

    // 0x141299fa5: mov rcx, rdi
    rcx = v4404;

    // 0x141299fa8: shr rcx, 0x3c
    rcx = t51;

    // 0x141299fac: mov r10, rdi
    r10 = v4404;

    // 0x141299faf: shr r10, 0x20
    r10 = t52;

    // 0x141299fb3: shr r10, cl
    r10 = t53;

    // 0x141299fb6: xor r10, rdi
    r10 = t54;

    // 0x141299fb9: imul r10, rdx
    r10 = t55;

    // 0x141299fbd: xor r10, rsi
    r10 = t56;

    // 0x141299fca: xor rcx, r10
    rcx = t57;

    // 0x141299fcf: or rcx, rax
    rcx = t58;

    // 0x141299fd2: sete dl
    rdx = t59;

    // 0x141299fdf: mov rdi, r9
    rdi = v4249;

    // 0x141299fe2: xor rdi, rax
    rdi = t60;

    // 0x141299fe5: imul rdi, rax
    rdi = t61;

    // 0x141299fe9: mov rcx, rdi
    rcx = v4487;

    // 0x141299fec: shr rcx, 0x3c
    rcx = t62;

    // 0x141299ff0: mov r10, rdi
    r10 = v4487;

    // 0x141299ff3: shr r10, 0x20
    r10 = t63;

    // 0x141299ff7: shr r10, cl
    r10 = t64;

    // 0x141299ffa: xor r10, rdi
    r10 = t65;

    // 0x141299ffd: imul r10, rax
    r10 = t66;

    // 0x14129a001: xor r10, rsi
    r10 = t67;

    // 0x14129a016: sete al
    rax = t68;

    // 0x14129a019: and eax, edx
    rax = t69;

    // 0x14129a01b: mov r11, rax
    r11 = v4549;

    // 0x14129a02c: mov r15, qword ptr [rbp - 0x38]
    r15 = v3168;

    // 0x14129a030: mov rdi, r15
    rdi = v4571;

    // 0x14129a033: xor rdi, r9
    rdi = t70;

    // 0x14129a036: imul rdi, r9
    rdi = t71;

    // 0x14129a03a: mov rcx, rdi
    rcx = v4582;

    // 0x14129a03d: shr rcx, 0x3c
    rcx = t72;

    // 0x14129a041: mov rdx, rdi
    rdx = v4582;

    // 0x14129a044: shr rdx, 0x20
    rdx = t73;

    // 0x14129a048: shr rdx, cl
    rdx = t74;

    // 0x14129a055: mov rax, r15
    rax = v4571;

    // 0x14129a058: xor rax, rsi
    rax = t75;

    // 0x14129a05b: imul rax, rsi
    rax = t76;

    // 0x14129a05f: mov rcx, rax
    rcx = v4622;

    // 0x14129a062: shr rcx, 0x3c
    rcx = t77;

    // 0x14129a066: mov r10, rax
    r10 = v4622;

    // 0x14129a069: shr r10, 0x20
    r10 = t78;

    // 0x14129a06d: shr r10, cl
    r10 = t79;

    // 0x14129a070: xor rdx, rdi
    rdx = t80;

    // 0x14129a073: imul rdx, r9
    rdx = t81;

    // 0x14129a077: xor r10, rax
    r10 = t82;

    // 0x14129a07a: imul r10, rsi
    r10 = t83;

    // 0x14129a07e: xor r10, rdx
    r10 = t84;

    // 0x14129a08b: xor rdi, r10
    rdi = t85;

    // 0x14129a098: mov rsi, r15
    rsi = v4571;

    // 0x14129a09b: xor rsi, rax
    rsi = t86;

    // 0x14129a09e: imul rsi, rax
    rsi = t87;

    // 0x14129a0a2: mov rcx, rsi
    rcx = v4700;

    // 0x14129a0a5: shr rcx, 0x3c
    rcx = t88;

    // 0x14129a0a9: mov r9, rsi
    r9 = v4700;

    // 0x14129a0ac: shr r9, 0x20
    r9 = t89;

    // 0x14129a0b0: shr r9, cl
    r9 = t90;

    // 0x14129a0b3: xor r9, rsi
    r9 = t91;

    // 0x14129a0b6: imul r9, rax
    r9 = t92;

    // 0x14129a0ba: xor r9, rdx
    r9 = t93;

    // 0x14129a0c7: xor rsi, r9
    rsi = t94;

    // 0x14129a0d4: mov r9, r15
    r9 = v4571;

    // 0x14129a0d7: xor r9, rax
    r9 = t95;

    // 0x14129a0da: imul r9, rax
    r9 = t96;

    // 0x14129a0de: mov rcx, r9
    rcx = v4767;

    // 0x14129a0e1: shr rcx, 0x3c
    rcx = t97;

    // 0x14129a0e5: mov r10, r9
    r10 = v4767;

    // 0x14129a0e8: shr r10, 0x20
    r10 = t98;

    // 0x14129a0ec: shr r10, cl
    r10 = t99;

    // 0x14129a0ef: or rsi, rdi
    rsi = t100;

    // 0x14129a0f2: xor r10, r9
    r10 = t101;

    // 0x14129a0f5: imul r10, rax
    r10 = t102;

    // 0x14129a0f9: xor r10, rdx
    r10 = t103;

    // 0x14129a106: xor rcx, r10
    rcx = t104;

    // 0x14129a109: imul r8, r11
    r8 = t105;

    // 0x14129a10d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3716;

    // 0x14129a121: sub rax, r8
    rax = t106;

    // 0x14129a128: mov r11, r12
    r11 = v2673;

    // 0x14129a12e: or rcx, rsi
    rcx = t107;

    // 0x14129a131: sete r12b
    r12 = t108;

    // 0x14129a135: or r12d, ebx
    r12 = t109;

    // 0x14129a145: mov r9, qword ptr [rbp - 8]
    r9 = v3282;

    // 0x14129a149: xor r9, rdx
    r9 = v4892;

    // 0x14129a150: mov rcx, r9
    rcx = v4903;

    // 0x14129a157: mov rsi, r9
    rsi = v4903;

    // 0x14129a16b: sub rsi, r8
    rsi = t110;

    // 0x14129a16e: sub rsi, rax
    rsi = v4950;

    // 0x14129a17b: add rcx, rsi
    rcx = t111;

    // 0x14129a17e: add r8, qword ptr [rbp - 0x50]
    r8 = t112;

    // 0x14129a182: add r8, rax
    r8 = v4976;

    // 0x14129a18f: add rax, r8
    rax = t113;

    // 0x14129a196: add rax, rcx
    rax = v4994;

    // 0x14129a199: mov rbx, rax
    rbx = v5006;

    // 0x14129a1aa: mov rax, rdi
    rax = v4834;

    // 0x14129a1ba: imul rsi, qword ptr [rbp - 0x48]
    rsi = t114;

    // 0x14129a1cc: add rsi, r8
    rsi = t115;

    // 0x14129a1d7: mov r9, qword ptr [rbp - 0x28]
    r9 = v3947;

    // 0x14129a1e2: sub r8, rsi
    r8 = v5046;

    // 0x14129a1e5: add r8, r9
    r8 = v5092;

    // 0x14129a1e8: add rsi, rdx
    rsi = v5031;

    // 0x14129a1fc: add rcx, r8
    rcx = v5118;

    // 0x14129a210: mov r14, r15
    r14 = v4571;

    // 0x14129a213: and rcx, r15
    rcx = t116;

    // 0x14129a216: add rcx, rcx
    rcx = t117;

    // 0x14129a223: lea rsi, [r15 + r9]
    rsi = t118;

    // 0x14129a227: mov rbx, rsi
    rbx = v5181;

    // 0x14129a22a: sub rsi, rcx
    rsi = t119;

    // 0x14129a247: mov r13, qword ptr [rbp - 0x80]
    r13 = v2934;

    // 0x14129a24b: add r13, rcx
    r13 = t120;

    // 0x14129a25c: and rbx, rax
    rbx = t121;

    // 0x14129a25f: mov rdi, r15
    rdi = v4571;

    // 0x14129a262: shr rdi, 0x23
    rdi = t122;

    // 0x14129a266: shr r14, 0x22
    r14 = t123;

    // 0x14129a26a: and r14d, 0x18271253
    r14 = t124;

    // 0x14129a274: adc edi, 0
    rdi = t125;

    // 0x14129a277: and rsi, rax
    rsi = t126;

    // 0x14129a27d: sbb edi, r14d
    rdi = t127;

    // 0x14129a280: add edi, 0xc138929
    rdi = t128;

    // 0x14129a286: shl rdi, 0x23
    rdi = t129;

    // 0x14129a28a: or rdi, rsi
    rdi = t130;

    // 0x14129a28d: sub rcx, r13
    rcx = v5204;

    // 0x14129a290: add r13, r8
    r13 = v5195;

    // 0x14129a2a0: add rcx, rdi
    rcx = t131;

    // 0x14129a2a7: add rsi, rcx
    rsi = v5341;

    // 0x14129a2aa: mov r13, r11
    r13 = v4859;

    // 0x14129a2b1: mov rax, qword ptr [rbp - 0x88]
    rax = v3064;

    // 0x14129a2b8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3930;

    // 0x14129a2c3: add rcx, rax
    rcx = v5382;

    // 0x14129a2ca: mov rax, qword ptr [rbp - 0x30]
    rax = v3077;

    // 0x14129a2ce: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3833;

    // 0x14129a2d2: sub rcx, rax
    rcx = t132;

    // 0x14129a2d9: add rcx, rax
    rcx = v5417;

    // 0x14129a2e0: mov rax, qword ptr [rbp - 0x48]
    rax = v2989;

    // 0x14129a2e4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3090;

    // 0x14129a2eb: sub rax, rcx
    rax = t133;

    // 0x14129a2f2: add rax, rcx
    rax = v5454;

    // 0x14129a2fc: mov rcx, r10
    rcx = v4838;

    // 0x14129a2ff: mov rax, qword ptr [rbp - 0x20]
    rax = v2794;

    // 0x14129a315: add rsi, rax
    rsi = v5489;

    // 0x14129a334: add r8, rax
    r8 = v5511;

    // 0x14129a33b: add r8, rsi
    r8 = v5501;

    // 0x14129a345: mov r15, qword ptr [rbp - 0x18]
    r15 = v3155;

    // 0x14129a349: mov rcx, r15
    rcx = v5552;

    // 0x14129a34c: neg rcx
    rcx = t134;

    // 0x14129a34f: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2972;

    // 0x14129a356: sub r14, r15
    r14 = t135;

    // 0x14129a35d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3947;

    // 0x14129a361: mov rsi, rdx
    rsi = v5578;

    // 0x14129a381: and r9, rax
    r9 = v5602;

    // 0x14129a39d: mov rsi, rcx
    rsi = v5556;

    // 0x14129a3a0: sub rsi, r14
    rsi = v5667;

    // 0x14129a3a3: add rsi, rdx
    rsi = v5669;

    // 0x14129a3aa: add rsi, r11
    rsi = v5677;

    // 0x14129a3b1: add rsi, r14
    rsi = v5574;

    // 0x14129a3b4: add rsi, r15
    rsi = v5552;

    // 0x14129a3be: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2898;

    // 0x14129a3c5: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3116;

    // 0x14129a3cc: sub r8, r9
    r8 = t136;

    // 0x14129a3d9: add rsi, r8
    rsi = t137;

    // 0x14129a3ea: sub r8, r9
    r8 = t138;

    // 0x14129a3f1: sub r8, rsi
    r8 = v5762;

    // 0x14129a3fe: add r9, r8
    r9 = t139;

    // 0x14129a401: add rsi, qword ptr [rbp - 0xb0]
    rsi = v2949;

    // 0x14129a40c: add rsi, r9
    rsi = v5792;

    // 0x14129a416: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3129;

    // 0x14129a41d: sub rdi, rsi
    rdi = t140;

    // 0x14129a424: add rdi, rsi
    rdi = v5823;

    // 0x14129a42e: mov rdx, r12
    rdx = v4885;

    // 0x14129a431: or rdx, r10
    rdx = v4838;

    // 0x14129a434: mov r8, qword ptr [rbp - 0x38]
    r8 = v3168;

    // 0x14129a438: mov rsi, r8
    rsi = v5865;

    // 0x14129a43b: sub r8, r15
    r8 = t141;

    // 0x14129a442: mov r15, r8
    r15 = v5877;

    // 0x14129a44f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4549;

    // 0x14129a453: imul r9, rdi
    r9 = t142;

    // 0x14129a461: add r8, r9
    r8 = t143;

    // 0x14129a468: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2807;

    // 0x14129a481: add r11, rbx
    r11 = v5905;

    // 0x14129a48e: imul rbx, rax
    rbx = t144;

    // 0x14129a492: mov r14, rbx
    r14 = v5927;

    // 0x14129a4a3: add rbx, r14
    rbx = v5931;

    // 0x14129a4aa: add rbx, r11
    rbx = v5917;

    // 0x14129a4b4: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3142;

    // 0x14129a4bb: sub rsi, r10
    rsi = t145;

    // 0x14129a4c2: add rsi, r10
    rsi = v5970;

    // 0x14129a4da: mov r11, qword ptr [rbp - 0x18]
    r11 = v3155;

    // 0x14129a4de: sub rsi, r11
    rsi = t146;

    // 0x14129a4eb: add r10, rsi
    r10 = t147;

    // 0x14129a4f2: add rdx, r11
    rdx = v6012;

    // 0x14129a4fc: add r11, r15
    r11 = v6012;

    // 0x14129a4ff: sub rcx, r15
    rcx = v5556;

    // 0x14129a502: add rcx, qword ptr [rbp - 0x78]
    rcx = v6063;

    // 0x14129a50a: add rcx, r11
    rcx = v6055;

    // 0x14129a566: imul rcx, rdi
    rcx = t148;

    // 0x14129a56a: sub r9, r8
    r9 = v5887;

    // 0x14129a577: add rdx, r9
    rdx = t149;

    // 0x14129a57e: add rcx, qword ptr [rbp - 0x40]
    rcx = t150;

    // 0x14129a582: add rcx, r8
    rcx = v6190;

    // 0x14129a585: add rcx, rdx
    rcx = v6198;

    // 0x14129a588: add rcx, qword ptr [rbp - 8]
    rcx = t151;

    // 0x14129a596: add rax, rcx
    rax = t152;

    // 0x14129a599: mov r12, r13
    r12 = v5369;

    // 0x14129a5a3: pop rbp
    rbp = v2057;

    // 0x1403fa74d: mov rsp, r12
    rsp = v6232;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5130;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5361;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5398;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5433;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5468;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5712;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5804;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5837;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5951;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5984;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6036;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6083;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fa75d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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

    // 0x140462739: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142750dc6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142750dd7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141299a09: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141299a21: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x141299a4f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdd53b95e8187a0ea;

    // 0x141299a8d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t237;
    *(uint8_t*)0x7fff001fed76 = t238;
    *(uint8_t*)0x7fff001fed75 = t239;
    *(uint8_t*)0x7fff001fed74 = t240;
    *(uint8_t*)0x7fff001fed73 = t241;
    *(uint8_t*)0x7fff001fed72 = t242;
    *(uint8_t*)0x7fff001fed71 = t243;
    *(uint64_t*)0x7fff001fed70 = v2898;

    // 0x141299a97: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t244;
    *(uint8_t*)0x7fff001fed9e = t245;
    *(uint8_t*)0x7fff001fed9d = t246;
    *(uint8_t*)0x7fff001fed9c = t247;
    *(uint8_t*)0x7fff001fed9b = t248;
    *(uint8_t*)0x7fff001fed9a = t249;
    *(uint8_t*)0x7fff001fed99 = t250;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x141299ab8: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t251;
    *(uint8_t*)0x7fff001fedb6 = t252;
    *(uint8_t*)0x7fff001fedb5 = t253;
    *(uint8_t*)0x7fff001fedb4 = t254;
    *(uint8_t*)0x7fff001fedb3 = t255;
    *(uint8_t*)0x7fff001fedb2 = t256;
    *(uint8_t*)0x7fff001fedb1 = t257;
    *(uint64_t*)0x7fff001fedb0 = v2934;

    // 0x141299ac2: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t258;
    *(uint8_t*)0x7fff001fed86 = t259;
    *(uint8_t*)0x7fff001fed85 = t260;
    *(uint8_t*)0x7fff001fed84 = t261;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v2949;

    // 0x141299adc: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t265;
    *(uint8_t*)0x7fff001fed96 = t266;
    *(uint8_t*)0x7fff001fed95 = t267;
    *(uint8_t*)0x7fff001fed94 = t268;
    *(uint8_t*)0x7fff001fed93 = t269;
    *(uint8_t*)0x7fff001fed92 = t270;
    *(uint8_t*)0x7fff001fed91 = t271;
    *(uint64_t*)0x7fff001fed90 = v2972;

    // 0x141299b06: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t272;
    *(uint8_t*)0x7fff001fedee = t273;
    *(uint8_t*)0x7fff001feded = t274;
    *(uint8_t*)0x7fff001fedec = t275;
    *(uint8_t*)0x7fff001fedeb = t276;
    *(uint8_t*)0x7fff001fedea = t277;
    *(uint8_t*)0x7fff001fede9 = t278;
    *(uint64_t*)0x7fff001fede8 = v2989;

    // 0x141299b0d: cmp r9, rdx
    *(bytes<0>*)<sym> = t279;

    // 0x141299b10: mov edx, edi
    *(bytes<0>*)<sym> = t280;

    // 0x141299b12: adc edx, 0
    *(bytes<0>*)<sym> = t281;

    // 0x141299b19: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xcf;
    *(uint8_t*)0x7fff001fede6 = 0x50;
    *(uint8_t*)0x7fff001fede5 = 0xf5;
    *(uint8_t*)0x7fff001fede4 = 0x6d;
    *(uint8_t*)0x7fff001fede3 = 0x8a;
    *(uint8_t*)0x7fff001fede2 = 0x6a;
    *(uint8_t*)0x7fff001fede1 = 0x8c;
    *(uint64_t*)0x7fff001fede0 = v3051;

    // 0x141299b22: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3064;

    // 0x141299b2e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t282;
    *(uint8_t*)0x7fff001fee06 = t283;
    *(uint8_t*)0x7fff001fee05 = t284;
    *(uint8_t*)0x7fff001fee04 = t285;
    *(uint8_t*)0x7fff001fee03 = t286;
    *(uint8_t*)0x7fff001fee02 = t287;
    *(uint8_t*)0x7fff001fee01 = t288;
    *(uint64_t*)0x7fff001fee00 = v3077;

    // 0x141299b3a: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t289;
    *(uint8_t*)0x7fff001feda6 = t290;
    *(uint8_t*)0x7fff001feda5 = t291;
    *(uint8_t*)0x7fff001feda4 = t292;
    *(uint8_t*)0x7fff001feda3 = t293;
    *(uint8_t*)0x7fff001feda2 = t294;
    *(uint8_t*)0x7fff001feda1 = t295;
    *(uint64_t*)0x7fff001feda0 = v3090;

    // 0x141299b49: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v3103;

    // 0x141299b55: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3116;

    // 0x141299b64: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t296;
    *(uint8_t*)0x7fff001fed7e = t297;
    *(uint8_t*)0x7fff001fed7d = t298;
    *(uint8_t*)0x7fff001fed7c = t299;
    *(uint8_t*)0x7fff001fed7b = t300;
    *(uint8_t*)0x7fff001fed7a = t301;
    *(uint8_t*)0x7fff001fed79 = t302;
    *(uint64_t*)0x7fff001fed78 = v3129;

    // 0x141299b73: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t303;
    *(uint8_t*)0x7fff001fed6e = t304;
    *(uint8_t*)0x7fff001fed6d = t305;
    *(uint8_t*)0x7fff001fed6c = t306;
    *(uint8_t*)0x7fff001fed6b = t307;
    *(uint8_t*)0x7fff001fed6a = t308;
    *(uint8_t*)0x7fff001fed69 = t309;
    *(uint64_t*)0x7fff001fed68 = v3142;

    // 0x141299b82: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t310;
    *(uint8_t*)0x7fff001fee1e = t311;
    *(uint8_t*)0x7fff001fee1d = t312;
    *(uint8_t*)0x7fff001fee1c = t313;
    *(uint8_t*)0x7fff001fee1b = t314;
    *(uint8_t*)0x7fff001fee1a = t315;
    *(uint8_t*)0x7fff001fee19 = t316;
    *(uint64_t*)0x7fff001fee18 = v3155;

    // 0x141299b8e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t317;
    *(uint8_t*)0x7fff001fedfe = t318;
    *(uint8_t*)0x7fff001fedfd = t319;
    *(uint8_t*)0x7fff001fedfc = t320;
    *(uint8_t*)0x7fff001fedfb = t321;
    *(uint8_t*)0x7fff001fedfa = t322;
    *(uint8_t*)0x7fff001fedf9 = t323;
    *(uint64_t*)0x7fff001fedf8 = v3168;

    // 0x141299b9c: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001ff02f = t324;
    *(uint8_t*)0x7fff001ff02e = t325;
    *(uint8_t*)0x7fff001ff02d = t326;
    *(uint8_t*)0x7fff001ff02c = t327;
    *(uint8_t*)0x7fff001ff02b = t328;
    *(uint8_t*)0x7fff001ff02a = t329;
    *(uint8_t*)0x7fff001ff029 = t330;
    *(uint64_t*)0x7fff001ff028 = v2957;

    // 0x141299bc2: cmp rsi, r8
    *(bytes<0>*)<sym> = t331;

    // 0x141299bc9: adc edi, 0
    *(bytes<0>*)<sym> = t332;

    // 0x141299c4e: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v3282;

    // 0x141299cc5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x555cb6b97f1c67bd;

    // 0x141299d96: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141299da9: mov dword ptr [rsi + r15], eax
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x48;
    *(uint32_t*)0x7fff001ff020 = 0x48;

    // 0x141299db4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x43;
    *(uint8_t*)0x7fff001fedc6 = 0xf7;
    *(uint8_t*)0x7fff001fedc5 = 0xb5;
    *(uint8_t*)0x7fff001fedc4 = 0x79;
    *(uint8_t*)0x7fff001fedc3 = 0xa2;
    *(uint8_t*)0x7fff001fedc2 = 0x67;
    *(uint8_t*)0x7fff001fedc1 = 0x94;
    *(uint64_t*)0x7fff001fedc0 = v3833;

    // 0x141299dff: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3930;

    // 0x141299e0b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3947;

    // 0x141299e80: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0xb0;
    *(uint8_t*)0x7fff001fee26 = 0xdc;
    *(uint8_t*)0x7fff001fee25 = 0x18;
    *(uint8_t*)0x7fff001fee24 = 0x18;
    *(uint8_t*)0x7fff001fee23 = 0xa8;
    *(uint8_t*)0x7fff001fee22 = 0x2;
    *(uint8_t*)0x7fff001fee21 = 0xfa;
    *(uint64_t*)0x7fff001fee20 = v3716;

    // 0x141299ead: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4130;

    // 0x141299ee2: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4182;

    // 0x14129a00e: cmp r10, rax
    *(bytes<0>*)<sym> = t333;

    // 0x14129a019: and eax, edx
    *(bytes<0>*)<sym> = t334;

    // 0x14129a01e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t335;
    *(uint8_t*)0x7fff001fedd6 = t336;
    *(uint8_t*)0x7fff001fedd5 = t337;
    *(uint8_t*)0x7fff001fedd4 = t338;
    *(uint8_t*)0x7fff001fedd3 = t339;
    *(uint8_t*)0x7fff001fedd2 = t340;
    *(uint8_t*)0x7fff001fedd1 = t341;
    *(uint64_t*)0x7fff001fedd0 = v4549;

    // 0x14129a135: or r12d, ebx
    *(bytes<0>*)<sym> = t342;

    // 0x14129a19c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t343;
    *(uint8_t*)0x7fff001fee2e = t344;
    *(uint8_t*)0x7fff001fee2d = t345;
    *(uint8_t*)0x7fff001fee2c = t346;
    *(uint8_t*)0x7fff001fee2b = t347;
    *(uint8_t*)0x7fff001fee2a = t348;
    *(uint8_t*)0x7fff001fee29 = t349;
    *(uint64_t*)0x7fff001fee28 = v5006;

    // 0x14129a1ff: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = t350;
    *(uint8_t*)0x7fff001fee46 = t351;
    *(uint8_t*)0x7fff001fee45 = t352;
    *(uint8_t*)0x7fff001fee44 = t353;
    *(uint8_t*)0x7fff001fee43 = t354;
    *(uint8_t*)0x7fff001fee42 = t355;
    *(uint8_t*)0x7fff001fee41 = t356;
    *(uint64_t*)0x7fff001fee40 = v5014;

    // 0x14129a202: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5130;

    // 0x14129a26a: and r14d, 0x18271253
    *(bytes<0>*)<sym> = t357;

    // 0x14129a271: cmp rbx, r9
    *(bytes<0>*)<sym> = t358;

    // 0x14129a274: adc edi, 0
    *(bytes<0>*)<sym> = t359;

    // 0x14129a27a: cmp rbx, rsi
    *(bytes<0>*)<sym> = t360;

    // 0x14129a27d: sbb edi, r14d
    *(bytes<0>*)<sym> = t361;

    // 0x14129a280: add edi, 0xc138929
    *(bytes<0>*)<sym> = t362;

    // 0x14129a2ad: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v5361;

    // 0x14129a2c6: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5398;

    // 0x14129a2dc: mov qword ptr [r11 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t363;
    *(uint8_t*)0x7fff001fee96 = t364;
    *(uint8_t*)0x7fff001fee95 = t365;
    *(uint8_t*)0x7fff001fee94 = t366;
    *(uint8_t*)0x7fff001fee93 = t367;
    *(uint8_t*)0x7fff001fee92 = t368;
    *(uint8_t*)0x7fff001fee91 = t369;
    *(uint64_t*)0x7fff001fee90 = v5433;

    // 0x14129a2f5: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t370;
    *(uint8_t*)0x7fff001feece = t371;
    *(uint8_t*)0x7fff001feecd = t372;
    *(uint8_t*)0x7fff001feecc = t373;
    *(uint8_t*)0x7fff001feecb = t374;
    *(uint8_t*)0x7fff001feeca = t375;
    *(uint8_t*)0x7fff001feec9 = t376;
    *(uint64_t*)0x7fff001feec8 = v5468;

    // 0x14129a33e: mov qword ptr [r11 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5533;

    // 0x14129a387: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129a394: cmp r9, rdx
    *(bytes<0>*)<sym> = v5604;

    // 0x14129a3b7: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t377;
    *(uint8_t*)0x7fff001fef2e = t378;
    *(uint8_t*)0x7fff001fef2d = t379;
    *(uint8_t*)0x7fff001fef2c = t380;
    *(uint8_t*)0x7fff001fef2b = t381;
    *(uint8_t*)0x7fff001fef2a = t382;
    *(uint8_t*)0x7fff001fef29 = t383;
    *(uint64_t*)0x7fff001fef28 = v5712;

    // 0x14129a40f: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t384;
    *(uint8_t*)0x7fff001fef36 = t385;
    *(uint8_t*)0x7fff001fef35 = t386;
    *(uint8_t*)0x7fff001fef34 = t387;
    *(uint8_t*)0x7fff001fef33 = t388;
    *(uint8_t*)0x7fff001fef32 = t389;
    *(uint8_t*)0x7fff001fef31 = t390;
    *(uint64_t*)0x7fff001fef30 = v5804;

    // 0x14129a427: mov qword ptr [r13 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t391;
    *(uint8_t*)0x7fff001fef46 = t392;
    *(uint8_t*)0x7fff001fef45 = t393;
    *(uint8_t*)0x7fff001fef44 = t394;
    *(uint8_t*)0x7fff001fef43 = t395;
    *(uint8_t*)0x7fff001fef42 = t396;
    *(uint8_t*)0x7fff001fef41 = t397;
    *(uint64_t*)0x7fff001fef40 = v5837;

    // 0x14129a4ad: mov qword ptr [r13 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t398;
    *(uint8_t*)0x7fff001fef66 = t399;
    *(uint8_t*)0x7fff001fef65 = t400;
    *(uint8_t*)0x7fff001fef64 = t401;
    *(uint8_t*)0x7fff001fef63 = t402;
    *(uint8_t*)0x7fff001fef62 = t403;
    *(uint8_t*)0x7fff001fef61 = t404;
    *(uint64_t*)0x7fff001fef60 = v5951;

    // 0x14129a4c5: mov qword ptr [r13 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t405;
    *(uint8_t*)0x7fff001fef96 = t406;
    *(uint8_t*)0x7fff001fef95 = t407;
    *(uint8_t*)0x7fff001fef94 = t408;
    *(uint8_t*)0x7fff001fef93 = t409;
    *(uint8_t*)0x7fff001fef92 = t410;
    *(uint8_t*)0x7fff001fef91 = t411;
    *(uint64_t*)0x7fff001fef90 = v5984;

    // 0x14129a4f5: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t412;
    *(uint8_t*)0x7fff001fef9e = t413;
    *(uint8_t*)0x7fff001fef9d = t414;
    *(uint8_t*)0x7fff001fef9c = t415;
    *(uint8_t*)0x7fff001fef9b = t416;
    *(uint8_t*)0x7fff001fef9a = t417;
    *(uint8_t*)0x7fff001fef99 = t418;
    *(uint64_t*)0x7fff001fef98 = v6036;

    // 0x14129a50d: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v6083;

    // 0x14129a51e: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x2e;
    *(uint8_t*)0x7fff001fefde = 0x31;
    *(uint8_t*)0x7fff001fefdd = 0x34;
    *(uint8_t*)0x7fff001fefdc = 0x12;
    *(uint8_t*)0x7fff001fefdb = 0x30;
    *(uint8_t*)0x7fff001fefda = 0xfa;
    *(uint8_t*)0x7fff001fefd9 = 0xee;
    *(uint64_t*)0x7fff001fefd8 = v6102;

    // 0x14129a52f: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xac;
    *(uint8_t*)0x7fff001fefe6 = 0x5e;
    *(uint8_t*)0x7fff001fefe5 = 0x58;
    *(uint8_t*)0x7fff001fefe4 = 0x20;
    *(uint8_t*)0x7fff001fefe3 = 0x4e;
    *(uint8_t*)0x7fff001fefe2 = 0x7b;
    *(uint8_t*)0x7fff001fefe1 = 0x26;
    *(uint64_t*)0x7fff001fefe0 = v6115;

    // 0x14129a540: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x96;
    *(uint8_t*)0x7fff001fefee = 0x4b;
    *(uint8_t*)0x7fff001fefed = 0xe9;
    *(uint8_t*)0x7fff001fefec = 0xe5;
    *(uint8_t*)0x7fff001fefeb = 0xd3;
    *(uint8_t*)0x7fff001fefea = 0xfd;
    *(uint8_t*)0x7fff001fefe9 = 0x18;
    *(uint64_t*)0x7fff001fefe8 = v6128;

    // 0x14129a555: mov qword ptr [r13 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x98;
    *(uint8_t*)0x7fff001feff6 = 0xd2;
    *(uint8_t*)0x7fff001feff5 = 0xe1;
    *(uint8_t*)0x7fff001feff4 = 0x4c;
    *(uint8_t*)0x7fff001feff3 = 0x1a;
    *(uint8_t*)0x7fff001feff2 = 0xff;
    *(uint8_t*)0x7fff001feff1 = 0xb4;
    *(uint64_t*)0x7fff001feff0 = v6143;

    // 0x1403fa750: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1403fa755;

    // 0x1403fa75d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x1403fa761;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t426;
    *(uint8_t*)0xe8 = t426;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t427;
    *(uint8_t*)0xe8 = t427;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t428;
    *(uint8_t*)0xe8 = t428;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t429;
    *(uint8_t*)0xe8 = t429;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t430;
    *(uint8_t*)0xe8 = t430;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t431;
    *(uint8_t*)0xe8 = t431;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t432;
    *(uint8_t*)0xe8 = t432;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t433;
    *(uint8_t*)0xe8 = t433;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t434;
    *(uint8_t*)0xe8 = t434;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t435;
    *(uint8_t*)0xe8 = t435;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t436;
    *(uint8_t*)0xe8 = t436;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t437;
    *(uint8_t*)0xe8 = t437;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t438;
    *(uint8_t*)0xe8 = t438;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t439;
    *(uint8_t*)0xe8 = t439;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t440;
    *(uint8_t*)0xe8 = t440;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t441;
    *(uint8_t*)0xe8 = t441;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t442;
    *(uint8_t*)0xe8 = t442;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t443;
    *(uint8_t*)0xe8 = t443;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t444;
    *(uint8_t*)0xe8 = t444;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t445;
    *(uint8_t*)0xe8 = t445;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t446;
    *(uint8_t*)0xe8 = t446;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t447;
    *(uint8_t*)0xe8 = t447;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t448;
    *(uint8_t*)0xe8 = t448;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t449;
    *(uint8_t*)0xe8 = t449;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t450;
    *(uint8_t*)0xe8 = t450;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t451;
    *(uint8_t*)0xe8 = t451;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t452;
    *(uint8_t*)0xe8 = t452;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t453;
    *(uint8_t*)0xe8 = t453;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t454;
    *(uint8_t*)0xe8 = t454;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t455;
    *(uint8_t*)0xe8 = t455;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t456;
    *(uint8_t*)0xe8 = t456;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t457;
    *(uint8_t*)0xe8 = t457;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t458;
    *(uint8_t*)0xe8 = t458;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t459;
    *(uint8_t*)0xe8 = t459;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t460;
    *(uint8_t*)0xe8 = t460;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t461;
    *(uint8_t*)0xe8 = t461;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t462;
    *(uint8_t*)0xe8 = t462;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t463;
    *(uint8_t*)0xe8 = t463;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t464;
    *(uint8_t*)0xe8 = t464;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t465;
    *(uint8_t*)0xe8 = t465;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t466;
    *(uint8_t*)0xe8 = t466;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t467;
    *(uint8_t*)0xe8 = t467;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0xe8 = t468;
    *(uint8_t*)0xe8 = t468;
```
