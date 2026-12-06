# Devirtualized pseudocode — chain driver_1404144e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404144e6` |
| seed | `0x18ab5cbd84169d5c` |
| insns_emulated | `3686` |
| expected_insns | `1003` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3cbb7dadedc29f29` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 985 |
| raw mem_writes | 6398 |
| stmts after lifting | 2311 |
| constant-only writes before fold | 1278 |
| constant-only writes after fold  | 1278 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 692 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x3cbb7dadedc28b05
   rcx = 0x1e025392c96fe2c6
   rdx = 0x0
   r12 = 0xdb4620704e943fb8
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0x3cbb7dadedc29f2b
```

## CSE common sub-expressions

```
    t1 = (v2844 - v2818)
    t2 = (v2856 + v2846)
    t3 = (v2921 - v2818)
    t4 = (v2856 + v2923)
    t5 = (v2824 + v2818)
    t6 = (v3183 + v2846)
    t7 = (v3183 + v2923)
    t8 = (v3276 + v2818)
    t9 = (v2846 - v3379)
   t10 = (v3386 + v3394)
   t11 = zext<?>(v3481)
   t12 = zext<?>(v3484)
   t13 = zext<?>(v3492)
   t14 = (v2923 - v3408)
   t15 = (v3536 + v3394)
   t16 = (v3408 + v3319)
   t17 = (v4259 ^ v4255)
   t18 = (v4261 * v4255)
   t19 = (v4272 >> 0x3c)
   t20 = (v4281 >> 0x20)
   t21 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t22 = (v4290 ^ v4268)
   t23 = (v4316 * v4255)
   t24 = (v4329 ^ v4327)
   t25 = (v4331 * v4327)
   t26 = (v4342 >> 0x3c)
   t27 = (v4351 >> 0x20)
   t28 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t29 = (v4360 ^ v4338)
   t30 = (v4367 * v4327)
   t31 = (v4374 ^ v4323)
   t32 = (v4385 ^ v4378)
   t33 = (v4396 ^ v4394)
   t34 = (v4400 * v4394)
   t35 = (v4411 >> 0x3c)
   t36 = (v4420 >> 0x20)
   t37 = (v4422 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
   t38 = (v4429 ^ v4407)
   t39 = (v4436 * v4394)
   t40 = (v4443 ^ v4323)
   t41 = (v4454 ^ v4447)
   t42 = (v4456 | v4387)
   t43 = concat(0x0, ((v4475 == 1) ? 0x1 : 0x0))
   t44 = (v4481 ^ v4479)
   t45 = (v4483 * v4479)
   t46 = (v4494 >> 0x3c)
   t47 = (v4503 >> 0x20)
   t48 = (v4505 >> (zext<64>(extract<7:0>(v4496)) & 0x3f))
   t49 = (v4512 ^ v4490)
   t50 = (v4519 * v4479)
   t51 = (v4526 ^ v4323)
   t52 = concat(0x0, ((v4552 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4598)
   t54 = (v4847 * v4834)
   t55 = (v4903 * v4613)
   t56 = (v4909 + v4905)
   t57 = (v5057 ^ v5053)
   t58 = (v5059 * v5053)
   t59 = (v5070 >> 0x3c)
   t60 = (v5079 >> 0x20)
   t61 = (v5081 >> (zext<64>(extract<7:0>(v5072)) & 0x3f))
   t62 = (v5088 ^ v5066)
   t63 = (v5115 * v5053)
   t64 = (v5128 ^ v5126)
   t65 = (v5130 * v5126)
   t66 = (v5141 >> 0x3c)
   t67 = (v5150 >> 0x20)
   t68 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
   t69 = (v5159 ^ v5137)
   t70 = (v5166 * v5126)
   t71 = (v5173 ^ v5122)
   t72 = (v5184 ^ v5177)
   t73 = (v5195 ^ v5193)
   t74 = (v5197 * v5193)
   t75 = (v5208 >> 0x3c)
   t76 = (v5217 >> 0x20)
   t77 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t78 = (v5226 ^ v5204)
   t79 = (v5233 * v5193)
   t80 = (v5240 ^ v5122)
   t81 = (v5251 ^ v5244)
   t82 = (v5270 + v5260)
   t83 = (v5311 + v5303)
   t84 = (v5253 | v5186)
   t85 = concat(extract<63:8>(v5186), ((v5343 == 1) ? 0x1 : 0x0))
   t86 = concat(extract<63:8>(v5186), 0x0)
   t87 = (v5356 ^ v5354)
   t88 = (v5358 * v5354)
   t89 = (v5369 >> 0x3c)
   t90 = (v5378 >> 0x20)
   t91 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
   t92 = (v5387 ^ v5365)
   t93 = (v5394 * v5354)
   t94 = (v5401 ^ v5122)
   t95 = concat(0x0, ((v5427 == 1) ? 0x1 : 0x0))
   t96 = (v5435 ^ v5433)
   t97 = (v5437 * v5433)
   t98 = (v5448 >> 0x3c)
   t99 = (v5457 >> 0x20)
  t100 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
  t101 = (v5466 ^ v5444)
  t102 = (v5493 * v5433)
  t103 = (v5500 ^ v5122)
  t104 = (v5504 + v5303)
  t105 = (v5532 + v5524)
  t106 = (v5573 ^ v5569)
  t107 = (v5575 * v5569)
  t108 = (v5586 >> 0x3c)
  t109 = (v5595 >> 0x20)
  t110 = (v5597 >> (zext<64>(extract<7:0>(v5588)) & 0x3f))
  t111 = (v5611 + v5561)
  t112 = (v5604 ^ v5582)
  t113 = (v5621 * v5569)
  t114 = (v5634 ^ v5632)
  t115 = (v5636 * v5632)
  t116 = (v5647 >> 0x3c)
  t117 = (v5656 >> 0x20)
  t118 = (v5658 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
  t119 = (v5665 ^ v5643)
  t120 = (v5672 * v5632)
  t121 = (v5679 ^ v5628)
  t122 = (v5692 ^ v5690)
  t123 = (v5694 * v5690)
  t124 = (v5705 >> 0x3c)
  t125 = (v5714 >> 0x20)
  t126 = (v5716 >> (zext<64>(extract<7:0>(v5707)) & 0x3f))
  t127 = (v5730 ^ v5683)
  t128 = (v5723 ^ v5701)
  t129 = (v5739 * v5690)
  t130 = (v5746 ^ v5628)
  t131 = (v5757 ^ v5750)
  t132 = (v5759 | v5732)
  t133 = (v5775 ^ v5773)
  t134 = (v5777 * v5773)
  t135 = (v5788 >> 0x3c)
  t136 = (v5797 >> 0x20)
  t137 = (v5799 >> (zext<64>(extract<7:0>(v5790)) & 0x3f))
  t138 = (v5806 ^ v5784)
  t139 = (v5813 * v5773)
  t140 = (v5820 ^ v5628)
  t141 = (v5831 ^ v5824)
  t142 = (v5833 | v5766)
  t143 = concat(0x0, ((v5873 == 1) ? 0x1 : 0x0))
  t144 = (v5571 ^ v5888)
  t145 = (v5890 * v5888)
  t146 = (v5901 >> 0x3c)
  t147 = (v5910 >> 0x20)
  t148 = (v5912 >> (zext<64>(extract<7:0>(v5903)) & 0x3f))
  t149 = (v5919 ^ v5897)
  t150 = (v5926 * v5888)
  t151 = (v5933 ^ v5628)
  t152 = (v5937 + v5303)
  t153 = (v5976 + v5968)
  t154 = (v4849 + v2986)
  t155 = (v6026 + v6018)
  t156 = (v6108 * v6110)
  t157 = (v6124 * v6126)
  t158 = (v6134 - v6128)
  t159 = (v6116 - v6158)
  t160 = (v6112 - v6142)
  t161 = (v6281 * v6283)
  t162 = (v6299 * v6126)
  t163 = (v6305 - v6301)
  t164 = (v6291 - v6327)
  t165 = (v6285 - v6325)
  t166 = (v6998 * v7028)
  t167 = (v7034 + v7030)
  t168 = (v7069 + v7061)
  t169 = (v7102 + v7094)
  t170 = (v7134 - v6907)
  t171 = (v7146 * v7028)
  t172 = (v7148 + v7136)
  t173 = (v7154 - v7148)
  t174 = (v7138 - v7148)
  t175 = (v7254 * v7256)
  t176 = (v7256 - v7262)
  t177 = (v7258 - v7262)
  t178 = (v7377 - v7272)
  t179 = (v7397 + v7262)
  t180 = (v7424 * v7426)
  t181 = (v7455 * v7457)
  t182 = (v7490 + v2818)
  t183 = (v7505 - v7497)
  t184 = (v7507 + v7515)
  t185 = (v7525 * v7527)
  t186 = (v7533 - v7497)
  t187 = (v7535 - v7529)
  t188 = (v7543 + v7515)
  t189 = (v7517 - v7529)
  t190 = (v7529 + v7497)
  t191 = (v7599 + v7591)
  t192 = (v7707 - v7693)
  t193 = (v7725 + v7717)
  t194 = (v7794 * v7527)
  t195 = (v7808 + v7800)
  t196 = (v7830 + v7822)
  t197 = (v7796 + v7739)
  t198 = (v7892 + v7884)
  t199 = (v7894 + v6070)
  t200 = (v8126 * v8124)
  t201 = (v8132 >> 0x20)
  t202 = (v8141 >> 0x3c)
  t203 = (v8134 >> (zext<64>(extract<7:0>(v8143)) & 0x3f))
  t204 = (v8150 ^ v8128)
  t205 = (v8159 * v8124)
  t206 = (v8166 ^ v7966)
  t207 = (v8192 * v8170)
  t208 = (v8198 ^ v8194)
  t209 = (v8200 * v8122)
  t210 = (v8211 * v8170)
  t211 = (v8217 ^ v7966)
  t212 = (v8219 ^ v8213)
  t213 = (v8157 * v8170)
  t214 = (v8237 - v8233)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v2403)
  t279 = extract<55:48>(v2403)
  t280 = extract<47:40>(v2403)
  t281 = extract<39:32>(v2403)
  t282 = extract<31:24>(v2403)
  t283 = extract<23:16>(v2403)
  t284 = extract<15:8>(v2403)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v2999)
  t300 = extract<55:48>(v2999)
  t301 = extract<47:40>(v2999)
  t302 = extract<39:32>(v2999)
  t303 = extract<31:24>(v2999)
  t304 = extract<23:16>(v2999)
  t305 = extract<15:8>(v2999)
  t306 = extract<63:56>(v3012)
  t307 = extract<55:48>(v3012)
  t308 = extract<47:40>(v3012)
  t309 = extract<39:32>(v3012)
  t310 = extract<31:24>(v3012)
  t311 = extract<23:16>(v3012)
  t312 = extract<15:8>(v3012)
  t313 = extract<63:56>(v3038)
  t314 = extract<55:48>(v3038)
  t315 = extract<47:40>(v3038)
  t316 = extract<39:32>(v3038)
  t317 = extract<31:24>(v3038)
  t318 = extract<23:16>(v3038)
  t319 = extract<15:8>(v3038)
  t320 = extract<63:56>(v3051)
  t321 = extract<55:48>(v3051)
  t322 = extract<47:40>(v3051)
  t323 = extract<39:32>(v3051)
  t324 = extract<31:24>(v3051)
  t325 = extract<23:16>(v3051)
  t326 = extract<15:8>(v3051)
  t327 = extract<63:56>(v3090)
  t328 = extract<55:48>(v3090)
  t329 = extract<47:40>(v3090)
  t330 = extract<39:32>(v3090)
  t331 = extract<31:24>(v3090)
  t332 = extract<23:16>(v3090)
  t333 = extract<15:8>(v3090)
  t334 = extract<63:56>(v3103)
  t335 = extract<55:48>(v3103)
  t336 = extract<47:40>(v3103)
  t337 = extract<39:32>(v3103)
  t338 = extract<31:24>(v3103)
  t339 = extract<23:16>(v3103)
  t340 = extract<15:8>(v3103)
  t341 = extract<63:56>(v3116)
  t342 = extract<55:48>(v3116)
  t343 = extract<47:40>(v3116)
  t344 = extract<39:32>(v3116)
  t345 = extract<31:24>(v3116)
  t346 = extract<23:16>(v3116)
  t347 = extract<15:8>(v3116)
  t348 = extract<63:56>(v3131)
  t349 = extract<55:48>(v3131)
  t350 = extract<47:40>(v3131)
  t351 = extract<39:32>(v3131)
  t352 = extract<31:24>(v3131)
  t353 = extract<23:16>(v3131)
  t354 = extract<15:8>(v3131)
  t355 = extract<63:56>(v2818)
  t356 = extract<55:48>(v2818)
  t357 = extract<47:40>(v2818)
  t358 = extract<39:32>(v2818)
  t359 = extract<31:24>(v2818)
  t360 = extract<23:16>(v2818)
  t361 = extract<15:8>(v2818)
  t362 = extract<63:56>(v3129)
  t363 = extract<55:48>(v3129)
  t364 = extract<47:40>(v3129)
  t365 = extract<39:32>(v3129)
  t366 = extract<31:24>(v3129)
  t367 = extract<23:16>(v3129)
  t368 = extract<15:8>(v3129)
  t369 = extract<31:0>((v3129 + (v3129 * 0x2)))
  t370 = (v3481 << 0x3)
  t371 = (v3484 - extract<31:0>(v3129))
  t372 = (v4530 - v4537)
  t373 = (extract<31:0>(v4554) & extract<31:0>(v4477))
  t374 = extract<63:56>(v4613)
  t375 = extract<55:48>(v4613)
  t376 = extract<47:40>(v4613)
  t377 = extract<39:32>(v4613)
  t378 = extract<31:24>(v4598)
  t379 = extract<23:16>(v4598)
  t380 = extract<15:8>(v4598)
  t381 = (v5405 - v5412)
  t382 = extract<63:56>(v5504)
  t383 = extract<55:48>(v5504)
  t384 = extract<47:40>(v5504)
  t385 = extract<39:32>(v5504)
  t386 = extract<31:24>(v5504)
  t387 = extract<23:16>(v5504)
  t388 = extract<15:8>(v5504)
  t389 = extract<63:56>(v6070)
  t390 = extract<55:48>(v6070)
  t391 = extract<47:40>(v6070)
  t392 = extract<39:32>(v6070)
  t393 = extract<31:24>(v6070)
  t394 = extract<23:16>(v6070)
  t395 = extract<15:8>(v6070)
  t396 = extract<63:56>(v6803)
  t397 = extract<55:48>(v6803)
  t398 = extract<47:40>(v6803)
  t399 = extract<39:32>(v6803)
  t400 = extract<31:24>(v6803)
  t401 = extract<23:16>(v6803)
  t402 = extract<15:8>(v6803)
  t403 = extract<63:56>(v6273)
  t404 = extract<55:48>(v6273)
  t405 = extract<47:40>(v6273)
  t406 = extract<39:32>(v6273)
  t407 = extract<31:24>(v6273)
  t408 = extract<23:16>(v6273)
  t409 = extract<15:8>(v6273)
  t410 = extract<63:56>(v6396)
  t411 = extract<55:48>(v6396)
  t412 = extract<47:40>(v6396)
  t413 = extract<39:32>(v6396)
  t414 = extract<31:24>(v6396)
  t415 = extract<23:16>(v6396)
  t416 = extract<15:8>(v6396)
  t417 = extract<63:56>(v6485)
  t418 = extract<55:48>(v6485)
  t419 = extract<47:40>(v6485)
  t420 = extract<39:32>(v6485)
  t421 = extract<31:24>(v6485)
  t422 = extract<23:16>(v6485)
  t423 = extract<15:8>(v6485)
  t424 = extract<63:56>(v7204)
  t425 = extract<55:48>(v7204)
  t426 = extract<47:40>(v7204)
  t427 = extract<39:32>(v7204)
  t428 = extract<31:24>(v7204)
  t429 = extract<23:16>(v7204)
  t430 = extract<15:8>(v7204)
  t431 = extract<63:56>(v7405)
  t432 = extract<55:48>(v7405)
  t433 = extract<47:40>(v7405)
  t434 = extract<39:32>(v7405)
  t435 = extract<31:24>(v7405)
  t436 = extract<23:16>(v7405)
  t437 = extract<15:8>(v7405)
  t438 = extract<63:56>(v7436)
  t439 = extract<55:48>(v7436)
  t440 = extract<47:40>(v7436)
  t441 = extract<39:32>(v7436)
  t442 = extract<31:24>(v7436)
  t443 = extract<23:16>(v7436)
  t444 = extract<15:8>(v7436)
  t445 = extract<63:56>(v7467)
  t446 = extract<55:48>(v7467)
  t447 = extract<47:40>(v7467)
  t448 = extract<39:32>(v7467)
  t449 = extract<31:24>(v7467)
  t450 = extract<23:16>(v7467)
  t451 = extract<15:8>(v7467)
  t452 = extract<63:56>(v7609)
  t453 = extract<55:48>(v7609)
  t454 = extract<47:40>(v7609)
  t455 = extract<39:32>(v7609)
  t456 = extract<31:24>(v7609)
  t457 = extract<23:16>(v7609)
  t458 = extract<15:8>(v7609)
  t459 = extract<63:56>(v7972)
  t460 = extract<55:48>(v7972)
  t461 = extract<47:40>(v7972)
  t462 = extract<39:32>(v7972)
  t463 = extract<31:24>(v7972)
  t464 = extract<23:16>(v7972)
  t465 = extract<15:8>(v7972)
  t466 = extract<63:56>(v7948)
  t467 = extract<55:48>(v7948)
  t468 = extract<47:40>(v7948)
  t469 = extract<39:32>(v7948)
  t470 = extract<31:24>(v7948)
  t471 = extract<23:16>(v7948)
  t472 = extract<15:8>(v7948)
  t473 = extract<63:56>(v7970)
  t474 = extract<55:48>(v7970)
  t475 = extract<47:40>(v7970)
  t476 = extract<39:32>(v7970)
  t477 = extract<31:24>(v7970)
  t478 = extract<23:16>(v7970)
  t479 = extract<15:8>(v7970)
  t480 = extract<63:56>(v7956)
  t481 = extract<55:48>(v7956)
  t482 = extract<47:40>(v7956)
  t483 = extract<39:32>(v7956)
  t484 = extract<31:24>(v7956)
  t485 = extract<23:16>(v7956)
  t486 = extract<15:8>(v7956)
  t487 = extract<63:56>(v7988)
  t488 = extract<55:48>(v7988)
  t489 = extract<47:40>(v7988)
  t490 = extract<39:32>(v7988)
  t491 = extract<31:24>(v7988)
  t492 = extract<23:16>(v7988)
  t493 = extract<15:8>(v7988)
  t494 = extract<63:56>(v7978)
  t495 = extract<55:48>(v7978)
  t496 = extract<47:40>(v7978)
  t497 = extract<39:32>(v7978)
  t498 = extract<31:24>(v7978)
  t499 = extract<23:16>(v7978)
  t500 = extract<15:8>(v7978)
  t501 = extract<63:56>(v7986)
  t502 = extract<55:48>(v7986)
  t503 = extract<47:40>(v7986)
  t504 = extract<39:32>(v7986)
  t505 = extract<31:24>(v7986)
  t506 = extract<23:16>(v7986)
  t507 = extract<15:8>(v7986)
  t508 = extract<7:0>(v8239)
  t509 = (0x2 * extract<7:0>(v8239))
  t510 = (0x3 * extract<7:0>(v8239))
  t511 = (0x4 * extract<7:0>(v8239))
  t512 = (0x5 * extract<7:0>(v8239))
  t513 = (0x6 * extract<7:0>(v8239))
  t514 = (0x7 * extract<7:0>(v8239))
  t515 = (0x8 * extract<7:0>(v8239))
  t516 = (0x9 * extract<7:0>(v8239))
  t517 = (0xa * extract<7:0>(v8239))
  t518 = (0xb * extract<7:0>(v8239))
  t519 = (0xc * extract<7:0>(v8239))
  t520 = (0xd * extract<7:0>(v8239))
  t521 = (0xe * extract<7:0>(v8239))
  t522 = (0xf * extract<7:0>(v8239))
  t523 = (0x10 * extract<7:0>(v8239))
  t524 = (0x11 * extract<7:0>(v8239))
  t525 = (0x12 * extract<7:0>(v8239))
  t526 = (0x13 * extract<7:0>(v8239))
  t527 = (0x14 * extract<7:0>(v8239))
  t528 = (0x15 * extract<7:0>(v8239))
  t529 = (0x16 * extract<7:0>(v8239))
  t530 = (0x17 * extract<7:0>(v8239))
  t531 = (0x18 * extract<7:0>(v8239))
  t532 = (0x19 * extract<7:0>(v8239))
  t533 = (0x1a * extract<7:0>(v8239))
  t534 = (0x1b * extract<7:0>(v8239))
  t535 = (0x1c * extract<7:0>(v8239))
  t536 = (0x1d * extract<7:0>(v8239))
  t537 = (0x1e * extract<7:0>(v8239))
  t538 = (0x1f * extract<7:0>(v8239))
  t539 = (0x20 * extract<7:0>(v8239))
  t540 = (0x21 * extract<7:0>(v8239))
  t541 = (0x22 * extract<7:0>(v8239))
  t542 = (0x23 * extract<7:0>(v8239))
  t543 = (0x24 * extract<7:0>(v8239))
  t544 = (0x25 * extract<7:0>(v8239))
  t545 = (0x26 * extract<7:0>(v8239))
  t546 = (0x27 * extract<7:0>(v8239))
  t547 = (0x28 * extract<7:0>(v8239))
  t548 = (0x29 * extract<7:0>(v8239))
  t549 = (0x2a * extract<7:0>(v8239))
  t550 = (0x2b * extract<7:0>(v8239))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423c9630: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140facea6: mov rbp, rsp
    rbp = v2783;

    // 0x140faceb0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140facebf: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x140facec7: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x140facee8: mov rcx, r12
    rcx = v2673;

    // 0x140faceeb: mov r12, rax
    r12 = v2840;

    // 0x140faceee: sub r12, r14
    r12 = t1;

    // 0x140facefe: lea rax, [rdi + r12]
    rax = t2;

    // 0x140facf37: mov r8, r15
    r8 = v2919;

    // 0x140facf3a: sub r8, r14
    r8 = t3;

    // 0x140facf3d: add rdi, r8
    rdi = t4;

    // 0x140facf40: sub rdi, rax
    rdi = v2931;

    // 0x140facf43: add r9, r14
    r9 = t5;

    // 0x140facf46: add r9, rax
    r9 = v2947;

    // 0x140facf4d: add r9, rdi
    r9 = v2955;

    // 0x140facf57: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x140facf5e: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x140facf66: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x140facf7c: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x140facf84: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x140facf92: mov rax, qword ptr [rcx + 0xa8]
    rax = v2315;

    // 0x140facf9d: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x140facfab: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x140facfb9: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x140facfc7: mov rax, qword ptr [rcx + 0x100]
    rax = v2055;

    // 0x140facfd5: mov r13, qword ptr [rcx + 0x158]
    r13 = v2059;

    // 0x140facfdc: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x140facfea: mov rax, qword ptr [rcx + 0x198]
    rax = v2729;

    // 0x140fad022: lea r9, [r10 + r12]
    r9 = t6;

    // 0x140fad02e: add r10, r8
    r10 = t7;

    // 0x140fad031: sub r10, r9
    r10 = v3208;

    // 0x140fad038: mov rdi, rdx
    rdi = v2917;

    // 0x140fad062: mov rdx, rcx
    rdx = v3272;

    // 0x140fad065: add r9, r11
    r9 = v3174;

    // 0x140fad078: sub rax, r10
    rax = v3293;

    // 0x140fad088: mov rcx, r14
    rcx = v2818;

    // 0x140fad092: add r9, r14
    r9 = t8;

    // 0x140fad095: add r9, r10
    r9 = v3332;

    // 0x140fad09c: mov r14, rdx
    r14 = v3274;

    // 0x140fad09f: add r9, r11
    r9 = v3340;

    // 0x140fad0c4: sub r12, rax
    r12 = t9;

    // 0x140fad0d1: add r12, r10
    r12 = t10;

    // 0x140fad0d8: add r12, rax
    r12 = v3379;

    // 0x140fad0f8: mov rax, rdx
    rax = v3364;

    // 0x140fad0fe: mov rdx, r14
    rdx = v3352;

    // 0x140fad110: lea ebx, [r13 + r13*2]
    rbx = t11;

    // 0x140fad115: shl ebx, 3
    rbx = t12;

    // 0x140fad118: sub ebx, r13d
    rbx = t13;

    // 0x140fad137: sub r8, r12
    r8 = t14;

    // 0x140fad13a: sub r8, r9
    r8 = v3528;

    // 0x140fad13d: add r8, r10
    r8 = t15;

    // 0x140fad158: sub rax, r9
    rax = v3576;

    // 0x140fad15b: sub rax, r8
    rax = v3584;

    // 0x140fad16b: add r12, rcx
    r12 = t16;

    // 0x140fad16e: add r12, r9
    r12 = v3610;

    // 0x140fad171: add r12, r8
    r12 = v3618;

    // 0x140fad178: add r12, r10
    r12 = v3626;

    // 0x140fad188: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3064;

    // 0x140fad1a3: mov rax, qword ptr [rbp - 0x50]
    rax = v2887;

    // 0x140fad1a7: or rax, r14
    rax = v3694;

    // 0x140fad1aa: imul rax, r9
    rax = v3686;

    // 0x140fad1b9: mov r14, qword ptr [rbp - 0x58]
    r14 = v3144;

    // 0x140fad26b: or rax, r13
    rax = v4006;

    // 0x140fad29c: mov r15, qword ptr [rbp - 0x28]
    r15 = v2833;

    // 0x140fad2b4: sub rax, r10
    rax = v4090;

    // 0x140fad2cb: sub r9, r10
    r9 = v4116;

    // 0x140fad2ce: add rdx, r10
    rdx = v4124;

    // 0x140fad2d1: mov r10, qword ptr [rbp - 0x48]
    r10 = v2917;

    // 0x140fad2d9: sub r9, rcx
    r9 = v4132;

    // 0x140fad2dc: add rdx, rcx
    rdx = v4140;

    // 0x140fad2e4: add rdx, r9
    rdx = v4162;

    // 0x140fad308: mov r13, rsi
    r13 = v2820;

    // 0x140fad32f: mov r11, rcx
    r11 = v4241;

    // 0x140fad340: mov r9, qword ptr [rbp - 0x10]
    r9 = v3038;

    // 0x140fad344: mov rdi, r9
    rdi = v4257;

    // 0x140fad347: xor rdi, rax
    rdi = t17;

    // 0x140fad34a: imul rdi, rax
    rdi = t18;

    // 0x140fad34e: mov rcx, rdi
    rcx = v4268;

    // 0x140fad351: shr rcx, 0x3c
    rcx = t19;

    // 0x140fad355: mov rsi, rdi
    rsi = v4268;

    // 0x140fad358: shr rsi, 0x20
    rsi = t20;

    // 0x140fad35c: shr rsi, cl
    rsi = t21;

    // 0x140fad35f: add r11, rdx
    r11 = v4249;

    // 0x140fad369: xor rsi, rdi
    rsi = t22;

    // 0x140fad36c: imul rsi, rax
    rsi = t23;

    // 0x140fad37a: mov rdx, r9
    rdx = v4257;

    // 0x140fad37d: xor rdx, rax
    rdx = t24;

    // 0x140fad380: imul rdx, rax
    rdx = t25;

    // 0x140fad384: mov rcx, rdx
    rcx = v4338;

    // 0x140fad387: shr rcx, 0x3c
    rcx = t26;

    // 0x140fad38b: mov rdi, rdx
    rdi = v4338;

    // 0x140fad38e: shr rdi, 0x20
    rdi = t27;

    // 0x140fad392: shr rdi, cl
    rdi = t28;

    // 0x140fad395: xor rdi, rdx
    rdi = t29;

    // 0x140fad398: imul rdi, rax
    rdi = t30;

    // 0x140fad39c: xor rdi, rsi
    rdi = t31;

    // 0x140fad3a9: xor rax, rdi
    rax = t32;

    // 0x140fad3b6: mov rdi, r9
    rdi = v4257;

    // 0x140fad3b9: mov r11, r9
    r11 = v4257;

    // 0x140fad3bc: xor rdi, rdx
    rdi = t33;

    // 0x140fad3bf: imul rdi, rdx
    rdi = t34;

    // 0x140fad3c3: mov rcx, rdi
    rcx = v4407;

    // 0x140fad3c6: shr rcx, 0x3c
    rcx = t35;

    // 0x140fad3ca: mov r9, rdi
    r9 = v4407;

    // 0x140fad3cd: shr r9, 0x20
    r9 = t36;

    // 0x140fad3d1: shr r9, cl
    r9 = t37;

    // 0x140fad3d4: xor r9, rdi
    r9 = t38;

    // 0x140fad3d7: imul r9, rdx
    r9 = t39;

    // 0x140fad3db: xor r9, rsi
    r9 = t40;

    // 0x140fad3e8: xor rcx, r9
    rcx = t41;

    // 0x140fad3ed: or rcx, rax
    rcx = t42;

    // 0x140fad3f0: sete dil
    rdi = t43;

    // 0x140fad3fe: mov rdx, r11
    rdx = v4398;

    // 0x140fad401: xor rdx, rax
    rdx = t44;

    // 0x140fad404: imul rdx, rax
    rdx = t45;

    // 0x140fad408: mov rcx, rdx
    rcx = v4490;

    // 0x140fad40b: shr rcx, 0x3c
    rcx = t46;

    // 0x140fad40f: mov r9, rdx
    r9 = v4490;

    // 0x140fad412: shr r9, 0x20
    r9 = t47;

    // 0x140fad416: shr r9, cl
    r9 = t48;

    // 0x140fad419: xor r9, rdx
    r9 = t49;

    // 0x140fad41c: imul r9, rax
    r9 = t50;

    // 0x140fad420: xor r9, rsi
    r9 = t51;

    // 0x140fad432: sete sil
    rsi = t52;

    // 0x140fad440: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3025;

    // 0x140fad447: mov rdx, rbx
    rdx = v4558;

    // 0x140fad451: mov rcx, rdx
    rcx = v4569;

    // 0x140fad458: mov r9, rdx
    r9 = v4569;

    // 0x140fad462: and esi, edi
    rsi = t53;

    // 0x140fad464: or esi, r15d
    rsi = t53;

    // 0x140fad467: mov r11, rsi
    r11 = v4606;

    // 0x140fad47b: mov rdx, rbx
    rdx = v4558;

    // 0x140fad485: mov rcx, rdx
    rcx = v4637;

    // 0x140fad48c: mov rsi, rdx
    rsi = v4637;

    // 0x140fad4aa: mov rdx, rbx
    rdx = v4558;

    // 0x140fad4b4: mov rcx, rdx
    rcx = v4695;

    // 0x140fad4bb: mov rdi, rdx
    rdi = v4695;

    // 0x140fad4f6: mov rdi, rbx
    rdi = v4558;

    // 0x140fad500: mov rcx, rdi
    rcx = v4778;

    // 0x140fad507: mov r9, rdi
    r9 = v4778;

    // 0x140fad536: mov r15, r11
    r15 = v4613;

    // 0x140fad539: imul r15, rcx
    r15 = t54;

    // 0x140fad53d: mov rcx, r13
    rcx = v4211;

    // 0x140fad56b: imul r13, r11
    r13 = t55;

    // 0x140fad579: add r14, r13
    r14 = t56;

    // 0x140fad5a1: mov r9, rcx
    r9 = v4963;

    // 0x140fad5b5: mov rcx, rbx
    rcx = v4976;

    // 0x140fad5bc: mov rdi, rbx
    rdi = v4976;

    // 0x140fad5d0: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4020;

    // 0x140fad5de: mov r11, r9
    r11 = v5020;

    // 0x140fad5ec: mov r9, rdi
    r9 = v5047;

    // 0x140fad5f9: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3131;

    // 0x140fad600: mov r8, rdi
    r8 = v5055;

    // 0x140fad603: xor r8, rdx
    r8 = t57;

    // 0x140fad606: imul r8, rdx
    r8 = t58;

    // 0x140fad60a: mov rcx, r8
    rcx = v5066;

    // 0x140fad60d: shr rcx, 0x3c
    rcx = t59;

    // 0x140fad611: mov rax, r8
    rax = v5066;

    // 0x140fad614: shr rax, 0x20
    rax = t60;

    // 0x140fad618: shr rax, cl
    rax = t61;

    // 0x140fad61e: mov r10, r9
    r10 = v5095;

    // 0x140fad628: xor rax, r8
    rax = t62;

    // 0x140fad62b: imul rax, rdx
    rax = t63;

    // 0x140fad639: mov rsi, rdi
    rsi = v5055;

    // 0x140fad63c: xor rsi, rdx
    rsi = t64;

    // 0x140fad63f: imul rsi, rdx
    rsi = t65;

    // 0x140fad643: mov rcx, rsi
    rcx = v5137;

    // 0x140fad646: shr rcx, 0x3c
    rcx = t66;

    // 0x140fad64a: mov r8, rsi
    r8 = v5137;

    // 0x140fad64d: shr r8, 0x20
    r8 = t67;

    // 0x140fad651: shr r8, cl
    r8 = t68;

    // 0x140fad654: xor r8, rsi
    r8 = t69;

    // 0x140fad657: imul r8, rdx
    r8 = t70;

    // 0x140fad65b: xor r8, rax
    r8 = t71;

    // 0x140fad668: xor rdx, r8
    rdx = t72;

    // 0x140fad675: mov r8, rdi
    r8 = v5055;

    // 0x140fad678: xor r8, rsi
    r8 = t73;

    // 0x140fad67b: imul r8, rsi
    r8 = t74;

    // 0x140fad67f: mov rcx, r8
    rcx = v5204;

    // 0x140fad682: shr rcx, 0x3c
    rcx = t75;

    // 0x140fad686: mov r9, r8
    r9 = v5204;

    // 0x140fad689: shr r9, 0x20
    r9 = t76;

    // 0x140fad68d: shr r9, cl
    r9 = t77;

    // 0x140fad690: xor r9, r8
    r9 = t78;

    // 0x140fad693: imul r9, rsi
    r9 = t79;

    // 0x140fad697: xor r9, rax
    r9 = t80;

    // 0x140fad6a4: xor rcx, r9
    rcx = t81;

    // 0x140fad6a7: sub r13, r14
    r13 = v4905;

    // 0x140fad6b7: add r9, r13
    r9 = t82;

    // 0x140fad6be: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4211;

    // 0x140fad6c4: mov r8, qword ptr [rbp - 0x18]
    r8 = v3522;

    // 0x140fad6cb: sub r13, r9
    r13 = v5260;

    // 0x140fad6d8: add r12, r13
    r12 = t83;

    // 0x140fad6e7: or rcx, rdx
    rcx = t84;

    // 0x140fad6ea: sete dl
    rdx = t85;

    // 0x140fad6ed: and dl, r8b
    rdx = t86;

    // 0x140fad6fa: mov r10, rdi
    r10 = v5055;

    // 0x140fad6fd: xor r10, rsi
    r10 = t87;

    // 0x140fad700: imul r10, rsi
    r10 = t88;

    // 0x140fad704: mov rcx, r10
    rcx = v5365;

    // 0x140fad707: shr rcx, 0x3c
    rcx = t89;

    // 0x140fad70b: mov r11, r10
    r11 = v5365;

    // 0x140fad70e: shr r11, 0x20
    r11 = t90;

    // 0x140fad712: shr r11, cl
    r11 = t91;

    // 0x140fad715: xor r11, r10
    r11 = t92;

    // 0x140fad718: imul r11, rsi
    r11 = t93;

    // 0x140fad71c: xor r11, rax
    r11 = t94;

    // 0x140fad72e: sete sil
    rsi = t95;

    // 0x140fad732: mov r11, rsi
    r11 = v5429;

    // 0x140fad73f: mov r10, rdi
    r10 = v5055;

    // 0x140fad742: xor r10, rsi
    r10 = t96;

    // 0x140fad745: imul r10, rsi
    r10 = t97;

    // 0x140fad749: mov rcx, r10
    rcx = v5444;

    // 0x140fad74c: shr rcx, 0x3c
    rcx = t98;

    // 0x140fad750: mov rdi, r10
    rdi = v5444;

    // 0x140fad753: shr rdi, 0x20
    rdi = t99;

    // 0x140fad757: shr rdi, cl
    rdi = t100;

    // 0x140fad764: xor rdi, r10
    rdi = t101;

    // 0x140fad767: imul rdi, rsi
    rdi = t102;

    // 0x140fad76b: xor rdi, rax
    rdi = t103;

    // 0x140fad775: lea rax, [rdi + r13]
    rax = t104;

    // 0x140fad779: sub rax, r12
    rax = v5522;

    // 0x140fad786: add r8, rax
    r8 = t105;

    // 0x140fad798: mov r10, r13
    r10 = v5303;

    // 0x140fad79b: sub r10, rax
    r10 = v5559;

    // 0x140fad7a8: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3051;

    // 0x140fad7af: mov r14, rsi
    r14 = v5571;

    // 0x140fad7b2: xor r14, r11
    r14 = t106;

    // 0x140fad7b5: imul r14, r11
    r14 = t107;

    // 0x140fad7b9: mov rcx, r14
    rcx = v5582;

    // 0x140fad7bc: shr rcx, 0x3c
    rcx = t108;

    // 0x140fad7c0: mov rdx, r14
    rdx = v5582;

    // 0x140fad7c3: shr rdx, 0x20
    rdx = t109;

    // 0x140fad7c7: shr rdx, cl
    rdx = t110;

    // 0x140fad7d4: add rdi, r10
    rdi = t111;

    // 0x140fad7d7: xor rdx, r14
    rdx = t112;

    // 0x140fad7da: imul rdx, r11
    rdx = t113;

    // 0x140fad7e8: mov r14, rsi
    r14 = v5571;

    // 0x140fad7eb: xor r14, r11
    r14 = t114;

    // 0x140fad7ee: imul r14, r11
    r14 = t115;

    // 0x140fad7f2: mov rcx, r14
    rcx = v5643;

    // 0x140fad7f5: shr rcx, 0x3c
    rcx = t116;

    // 0x140fad7f9: mov r10, r14
    r10 = v5643;

    // 0x140fad7fc: shr r10, 0x20
    r10 = t117;

    // 0x140fad800: shr r10, cl
    r10 = t118;

    // 0x140fad803: xor r10, r14
    r10 = t119;

    // 0x140fad806: imul r10, r11
    r10 = t120;

    // 0x140fad80a: xor r10, rdx
    r10 = t121;

    // 0x140fad817: mov rax, rsi
    rax = v5571;

    // 0x140fad81a: xor rax, r11
    rax = t122;

    // 0x140fad81d: imul rax, r11
    rax = t123;

    // 0x140fad821: mov rcx, rax
    rcx = v5701;

    // 0x140fad824: shr rcx, 0x3c
    rcx = t124;

    // 0x140fad828: mov r14, rax
    r14 = v5701;

    // 0x140fad82b: shr r14, 0x20
    r14 = t125;

    // 0x140fad82f: shr r14, cl
    r14 = t126;

    // 0x140fad83c: xor rcx, r10
    rcx = t127;

    // 0x140fad83f: xor r14, rax
    r14 = t128;

    // 0x140fad842: imul r14, r11
    r14 = t129;

    // 0x140fad846: xor r14, rdx
    r14 = t130;

    // 0x140fad853: xor r10, r14
    r10 = t131;

    // 0x140fad856: or r10, rcx
    r10 = t132;

    // 0x140fad863: mov r11, rsi
    r11 = v5571;

    // 0x140fad866: xor r11, rax
    r11 = t133;

    // 0x140fad869: imul r11, rax
    r11 = t134;

    // 0x140fad86d: mov rcx, r11
    rcx = v5784;

    // 0x140fad870: shr rcx, 0x3c
    rcx = t135;

    // 0x140fad874: mov r14, r11
    r14 = v5784;

    // 0x140fad877: shr r14, 0x20
    r14 = t136;

    // 0x140fad87b: shr r14, cl
    r14 = t137;

    // 0x140fad87e: xor r14, r11
    r14 = t138;

    // 0x140fad881: imul r14, rax
    r14 = t139;

    // 0x140fad885: xor r14, rdx
    r14 = t140;

    // 0x140fad892: xor rax, r14
    rax = t141;

    // 0x140fad895: mov r11, qword ptr [rbp - 0x30]
    r11 = v3352;

    // 0x140fad8a9: or rax, r10
    rax = t142;

    // 0x140fad8b1: sete al
    rax = t143;

    // 0x140fad8b7: mov r14, rax
    r14 = v5879;

    // 0x140fad8c4: xor rsi, rax
    rsi = t144;

    // 0x140fad8c7: imul rsi, rax
    rsi = t145;

    // 0x140fad8cb: mov rcx, rsi
    rcx = v5897;

    // 0x140fad8ce: shr rcx, 0x3c
    rcx = t146;

    // 0x140fad8d2: mov r11, rsi
    r11 = v5897;

    // 0x140fad8d5: shr r11, 0x20
    r11 = t147;

    // 0x140fad8d9: shr r11, cl
    r11 = t148;

    // 0x140fad8dc: xor r11, rsi
    r11 = t149;

    // 0x140fad8df: imul r11, rax
    r11 = t150;

    // 0x140fad8e3: xor r11, rdx
    r11 = t151;

    // 0x140fad8e6: add r11, r13
    r11 = t152;

    // 0x140fad8e9: sub r11, r12
    r11 = v5944;

    // 0x140fad8ec: sub r11, r8
    r11 = v5952;

    // 0x140fad8ef: sub r11, rdi
    r11 = v5960;

    // 0x140fad8fc: add rax, r11
    rax = t153;

    // 0x140fad8ff: add r15, qword ptr [rbp - 0x78]
    r15 = t154;

    // 0x140fad903: add r15, qword ptr [rbp - 0x60]
    r15 = v5986;

    // 0x140fad907: add r15, r9
    r15 = v5994;

    // 0x140fad90a: add r15, qword ptr [rbp - 0xc8]
    r15 = v6002;

    // 0x140fad911: add r15, rdi
    r15 = v6010;

    // 0x140fad91e: add rcx, r15
    rcx = t155;

    // 0x140fad921: mov rdi, rcx
    rdi = v6028;

    // 0x140fad928: mov r9, r14
    r9 = v5886;

    // 0x140fad933: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3159;

    // 0x140fad939: add rdi, rax
    rdi = v6036;

    // 0x140fad964: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2999;

    // 0x140fad968: imul r14, rdi
    r14 = t156;

    // 0x140fad96c: sub rdi, rsi
    rdi = v6110;

    // 0x140fad96f: mov rcx, rdi
    rcx = v6116;

    // 0x140fad972: mov r10, qword ptr [rbp - 0x20]
    r10 = v4613;

    // 0x140fad976: imul rcx, r10
    rcx = t157;

    // 0x140fad97a: mov rdx, rax
    rdx = v6100;

    // 0x140fad97d: sub rdx, rsi
    rdx = v6132;

    // 0x140fad980: lea r8, [rcx + rsi]
    r8 = v6128;

    // 0x140fad984: sub rdx, rcx
    rdx = t158;

    // 0x140fad987: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4881;

    // 0x140fad98f: add rcx, rdx
    rcx = v6128;

    // 0x140fad992: sub rdi, rcx
    rdi = t159;

    // 0x140fad995: sub r14, r8
    r14 = t160;

    // 0x140fad998: add r8, rdx
    r8 = v6142;

    // 0x140fad99b: sub r14, rdx
    r14 = v6174;

    // 0x140fad99e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5475;

    // 0x140fad9a2: or rcx, qword ptr [rbp - 0x48]
    rcx = v5321;

    // 0x140fad9aa: or rcx, qword ptr [rbp - 0x40]
    rcx = v5020;

    // 0x140fad9b2: add r8, rdi
    r8 = v6182;

    // 0x140fad9b5: sub r14, rdi
    r14 = v6190;

    // 0x140fad9b8: mov rdx, r9
    rdx = v6042;

    // 0x140fad9bb: mov r15, r9
    r15 = v6042;

    // 0x140fad9c2: or rdx, qword ptr [rbp - 0x80]
    rdx = v5851;

    // 0x140fad9ca: mov r11, rdx
    r11 = v6260;

    // 0x140fad9cd: add r14, r8
    r14 = v6229;

    // 0x140fad9da: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3012;

    // 0x140fad9e1: imul r8, rdi
    r8 = t161;

    // 0x140fad9e5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3364;

    // 0x140fad9ec: sub rdi, rdx
    rdi = v6283;

    // 0x140fad9ef: mov r9, rdi
    r9 = v6291;

    // 0x140fad9f2: imul r9, r10
    r9 = t162;

    // 0x140fad9f6: sub rax, rdx
    rax = v6100;

    // 0x140fad9f9: sub rax, r9
    rax = t163;

    // 0x140fada00: lea r10, [r9 + rdx]
    r10 = v6301;

    // 0x140fada04: add r9, rax
    r9 = v6301;

    // 0x140fada07: sub rdi, r9
    rdi = t164;

    // 0x140fada0e: sub r8, r10
    r8 = t165;

    // 0x140fada11: lea rcx, [r10 + rax]
    rcx = v6325;

    // 0x140fada15: sub r8, rax
    r8 = v6347;

    // 0x140fada18: add rcx, rdi
    rcx = v6355;

    // 0x140fada1b: sub r8, rdi
    r8 = v6357;

    // 0x140fada26: add r8, rcx
    r8 = v6365;

    // 0x140fada33: mov rax, qword ptr [rbp - 0x88]
    rax = v3025;

    // 0x140fada42: add rdi, rax
    rdi = v6406;

    // 0x140fada4e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4950;

    // 0x140fada55: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3038;

    // 0x140fada59: sub rcx, rsi
    rcx = v6437;

    // 0x140fada64: or r9, r15
    r9 = v6449;

    // 0x140fada67: imul r9, rcx
    r9 = v6439;

    // 0x140fada72: add r9, rsi
    r9 = v6463;

    // 0x140fada9c: mov r15, rsi
    r15 = v6435;

    // 0x140fadaaf: mov r10, rsi
    r10 = v6435;

    // 0x140fadab2: mov rcx, rsi
    rcx = v6435;

    // 0x140fadadc: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4174;

    // 0x140fadae3: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4297;

    // 0x140fadb05: mov r11, rcx
    r11 = v6585;

    // 0x140fadb0c: mov rax, rcx
    rax = v6585;

    // 0x140fadb3b: mov rax, qword ptr [rbp - 0xb8]
    rax = v2842;

    // 0x140fadb42: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6070;

    // 0x140fadb7b: mov r11, rax
    r11 = v6900;

    // 0x140fadb7e: mov r12, qword ptr [rbp - 0x10]
    r12 = v6467;

    // 0x140fadb82: or r12, qword ptr [rbp - 0x50]
    r12 = v2887;

    // 0x140fadb86: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2986;

    // 0x140fadb8a: mov rax, qword ptr [rbp - 0x58]
    rax = v3144;

    // 0x140fadb9e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5020;

    // 0x140fadbb4: mov r9, qword ptr [rbp - 0x70]
    r9 = v4211;

    // 0x140fadbbe: sub rax, rdx
    rax = v6968;

    // 0x140fadbe0: mov rax, rcx
    rax = v6940;

    // 0x140fadbe3: or r12, rcx
    r12 = v6911;

    // 0x140fadbe6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6200;

    // 0x140fadbea: or r12, rdx
    r12 = v7008;

    // 0x140fadbf1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4613;

    // 0x140fadbf5: imul r14, rcx
    r14 = t166;

    // 0x140fadc03: add r10, r14
    r10 = t167;

    // 0x140fadc06: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4881;

    // 0x140fadc12: sub r14, r10
    r14 = v7030;

    // 0x140fadc1f: add r8, r14
    r8 = t168;

    // 0x140fadc2a: sub r14, r8
    r14 = v7061;

    // 0x140fadc37: add r15, r14
    r15 = t169;

    // 0x140fadc3e: mov r8, rdx
    r8 = v7015;

    // 0x140fadc41: mov r13, qword ptr [rbp - 0x60]
    r13 = v6271;

    // 0x140fadc45: or r8, r13
    r8 = v7118;

    // 0x140fadc48: or r8, rax
    r8 = v7006;

    // 0x140fadc4b: mov r10, qword ptr [rbp - 0x108]
    r10 = v3090;

    // 0x140fadc52: mov rdi, r11
    rdi = v6907;

    // 0x140fadc55: sub r10, r11
    r10 = t170;

    // 0x140fadc58: mov rax, r10
    rax = v7138;

    // 0x140fadc5b: imul rax, rcx
    rax = t171;

    // 0x140fadc5f: mov r11, qword ptr [rbp - 0x90]
    r11 = v4950;

    // 0x140fadc69: lea rcx, [rax + rdi]
    rcx = t172;

    // 0x140fadc6d: sub r11, rax
    r11 = t173;

    // 0x140fadc70: sub r10, rax
    r10 = t174;

    // 0x140fadc77: add rcx, r11
    rcx = v7162;

    // 0x140fadc7a: sub r10, r11
    r10 = v7172;

    // 0x140fadc81: add r10, rcx
    r10 = v7184;

    // 0x140fadc84: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2842;

    // 0x140fadc9f: mov r11, qword ptr [rbp - 0x120]
    r11 = v2805;

    // 0x140fadcc0: mov r10, qword ptr [rbp - 0x110]
    r10 = v3103;

    // 0x140fadcc7: imul r9, r10
    r9 = t175;

    // 0x140fadccb: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4020;

    // 0x140fadcd2: sub r10, rsi
    r10 = t176;

    // 0x140fadcd5: imul r10, r12
    r10 = v7264;

    // 0x140fadcd9: imul r12, r11
    r12 = v7246;

    // 0x140fadcdd: mov rax, qword ptr [rbp - 0xb0]
    rax = v3364;

    // 0x140fadced: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5851;

    // 0x140fadcf5: sub r11, rax
    r11 = v7246;

    // 0x140fadcfe: add r12, rax
    r12 = v7328;

    // 0x140fadd13: add rax, r11
    rax = v7354;

    // 0x140fadd1d: sub r9, rsi
    r9 = t177;

    // 0x140fadd20: sub r9, r10
    r9 = t178;

    // 0x140fadd27: add r9, r10
    r9 = v7272;

    // 0x140fadd2a: add r9, rsi
    r9 = t179;

    // 0x140fadd3e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3116;

    // 0x140fadd45: imul rax, rcx
    rax = t180;

    // 0x140fadd4d: add rax, rcx
    rax = v7426;

    // 0x140fadd61: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3129;

    // 0x140fadd68: imul rax, rcx
    rax = t181;

    // 0x140fadd70: add rax, rcx
    rax = v7457;

    // 0x140fadd7a: mov r12, rdi
    r12 = v7212;

    // 0x140fadd8b: add rax, qword ptr [rbp - 0xf8]
    rax = t182;

    // 0x140fadd92: mov r11, qword ptr [rbp - 0x98]
    r11 = v3131;

    // 0x140fadd99: sub r11, rax
    r11 = t183;

    // 0x140fadda6: add r11, rcx
    r11 = t184;

    // 0x140fadda9: mov r9, r11
    r9 = v7517;

    // 0x140faddac: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4613;

    // 0x140faddb0: imul r9, rdi
    r9 = t185;

    // 0x140faddb4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3051;

    // 0x140faddbb: sub r10, rax
    r10 = t186;

    // 0x140faddbe: sub r10, r9
    r10 = t187;

    // 0x140faddc1: add r10, rcx
    r10 = t188;

    // 0x140faddc9: sub r11, r9
    r11 = t189;

    // 0x140faddcc: sub r11, r10
    r11 = v7563;

    // 0x140faddd3: add r9, rax
    r9 = t190;

    // 0x140faddd6: add r9, r10
    r9 = v7583;

    // 0x140fadde3: add rax, r9
    rax = t191;

    // 0x140fadde6: add rax, r11
    rax = v7601;

    // 0x140faddf1: add rbx, qword ptr [rbp - 0x58]
    rbx = v6942;

    // 0x140faddff: sub rax, rbx
    rax = v7636;

    // 0x140fade02: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2986;

    // 0x140fade06: add rbx, rsi
    rbx = v7646;

    // 0x140fade16: mov r9, rdx
    r9 = v7306;

    // 0x140fade1d: add rcx, rax
    rcx = v7658;

    // 0x140fade32: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5095;

    // 0x140fade41: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5504;

    // 0x140fade48: sub rdx, r8
    rdx = t192;

    // 0x140fade4b: sub rdx, rax
    rdx = v7709;

    // 0x140fade58: add rcx, rdx
    rcx = t193;

    // 0x140fade60: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3077;

    // 0x140fade6d: add rsi, rax
    rsi = v7749;

    // 0x140fade7d: add rax, rcx
    rax = v7767;

    // 0x140fade92: imul rsi, rdi
    rsi = t194;

    // 0x140fade96: sub r14, r15
    r14 = v7094;

    // 0x140fadea3: add rax, r14
    rax = t195;

    // 0x140fadeaa: sub r14, rax
    r14 = v7800;

    // 0x140fadeb7: add rcx, r14
    rcx = t196;

    // 0x140fadebf: add rsi, rdx
    rsi = t197;

    // 0x140fadec2: add rsi, qword ptr [rbp - 0x50]
    rsi = v7844;

    // 0x140fadec6: add rsi, qword ptr [rbp - 0x10]
    rsi = v7852;

    // 0x140fadeca: add rsi, r15
    rsi = v7860;

    // 0x140fadecd: add rsi, rax
    rsi = v7868;

    // 0x140faded0: add rsi, rcx
    rsi = v7876;

    // 0x140fadedd: add rax, rsi
    rax = t198;

    // 0x140fadee0: add rax, qword ptr [rbp - 0x38]
    rax = t199;

    // 0x140fadeeb: pop rbp
    rbp = v2057;

    // 0x1404864a8: mov rsp, r12
    rsp = v7486;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6273;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6396;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6416;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6485;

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
    r9 = v7204;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7358;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7405;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7436;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7467;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7609;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003c5bf: mov r14, r8
    r14 = v7942;

    // 0x14003c5c2: mov rsi, rdx
    rsi = v7992;

    // 0x14003c5c5: mov r15, rcx
    r15 = v7936;

    // 0x14003c5d2: mov rdx, r9
    rdx = v7966;

    // 0x14003c5d5: imul rdx, rax
    rdx = t200;

    // 0x14003c5d9: mov rdi, rdx
    rdi = v8128;

    // 0x14003c5dc: shr rdi, 0x20
    rdi = t201;

    // 0x14003c5e0: mov rcx, rdx
    rcx = v8128;

    // 0x14003c5e3: shr rcx, 0x3c
    rcx = t202;

    // 0x14003c5e7: shr rdi, cl
    rdi = t203;

    // 0x14003c5f4: xor rdi, rdx
    rdi = t204;

    // 0x14003c5f7: imul rdi, rax
    rdi = t205;

    // 0x14003c5fb: xor rdi, r9
    rdi = t206;

    // 0x14003c60f: imul rax, rdi
    rax = t207;

    // 0x14003c61d: xor rdx, rax
    rdx = t208;

    // 0x14003c620: imul rdx, r15
    rdx = t209;

    // 0x14003c62e: imul rax, rdi
    rax = t210;

    // 0x14003c63c: xor rbp, r9
    rbp = t211;

    // 0x14003c63f: xor rbp, rax
    rbp = t212;

    // 0x14003c642: imul r12, rdi
    r12 = t213;

    // 0x14003c64d: sub rax, r12
    rax = t214;

    // 0x14003c650: mov rcx, rbp
    rcx = v8226;

    // 0x14003c653: mov r8, rsi
    r8 = v8120;

    // 0x14003c656: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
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
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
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
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001fef2f = t250;
    *(uint8_t*)0x7fff001fef2e = t251;
    *(uint8_t*)0x7fff001fef2d = t252;
    *(uint8_t*)0x7fff001fef2c = t253;
    *(uint8_t*)0x7fff001fef2b = t254;
    *(uint8_t*)0x7fff001fef2a = t255;
    *(uint8_t*)0x7fff001fef29 = t256;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t257;
    *(uint8_t*)0x7fff001fef3e = t258;
    *(uint8_t*)0x7fff001fef3d = t259;
    *(uint8_t*)0x7fff001fef3c = t260;
    *(uint8_t*)0x7fff001fef3b = t261;
    *(uint8_t*)0x7fff001fef3a = t262;
    *(uint8_t*)0x7fff001fef39 = t263;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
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
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404144fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423c9641: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423c964f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1423c9664: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140facea5: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140faceb8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x140facf13: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xed2191f2e771d7cf;

    // 0x140facf1a: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2887;

    // 0x140facf2a: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xed2191f2e771d7d0;

    // 0x140facf50: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2842;

    // 0x140facf5a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x9c;
    *(uint8_t*)0x7fff001fedbe = 0x79;
    *(uint8_t*)0x7fff001fedbd = 0x23;
    *(uint8_t*)0x7fff001fedbc = 0x3e;
    *(uint8_t*)0x7fff001fedbb = 0xa6;
    *(uint8_t*)0x7fff001fedba = 0xe3;
    *(uint8_t*)0x7fff001fedb9 = 0x47;
    *(uint64_t*)0x7fff001fedb8 = v2986;

    // 0x140facf62: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t299;
    *(uint8_t*)0x7fff001fedce = t300;
    *(uint8_t*)0x7fff001fedcd = t301;
    *(uint8_t*)0x7fff001fedcc = t302;
    *(uint8_t*)0x7fff001fedcb = t303;
    *(uint8_t*)0x7fff001fedca = t304;
    *(uint8_t*)0x7fff001fedc9 = t305;
    *(uint64_t*)0x7fff001fedc8 = v2999;

    // 0x140facf6a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t306;
    *(uint8_t*)0x7fff001fed46 = t307;
    *(uint8_t*)0x7fff001fed45 = t308;
    *(uint8_t*)0x7fff001fed44 = t309;
    *(uint8_t*)0x7fff001fed43 = t310;
    *(uint8_t*)0x7fff001fed42 = t311;
    *(uint8_t*)0x7fff001fed41 = t312;
    *(uint64_t*)0x7fff001fed40 = v3012;

    // 0x140facf75: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3025;

    // 0x140facf80: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
    *(uint64_t*)0x7fff001fee20 = v3038;

    // 0x140facf8b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t320;
    *(uint8_t*)0x7fff001fed96 = t321;
    *(uint8_t*)0x7fff001fed95 = t322;
    *(uint8_t*)0x7fff001fed94 = t323;
    *(uint8_t*)0x7fff001fed93 = t324;
    *(uint8_t*)0x7fff001fed92 = t325;
    *(uint8_t*)0x7fff001fed91 = t326;
    *(uint64_t*)0x7fff001fed90 = v3051;

    // 0x140facf99: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3064;

    // 0x140facfa4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3077;

    // 0x140facfb2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t327;
    *(uint8_t*)0x7fff001fed2e = t328;
    *(uint8_t*)0x7fff001fed2d = t329;
    *(uint8_t*)0x7fff001fed2c = t330;
    *(uint8_t*)0x7fff001fed2b = t331;
    *(uint8_t*)0x7fff001fed2a = t332;
    *(uint8_t*)0x7fff001fed29 = t333;
    *(uint64_t*)0x7fff001fed28 = v3090;

    // 0x140facfc0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t334;
    *(uint8_t*)0x7fff001fed26 = t335;
    *(uint8_t*)0x7fff001fed25 = t336;
    *(uint8_t*)0x7fff001fed24 = t337;
    *(uint8_t*)0x7fff001fed23 = t338;
    *(uint8_t*)0x7fff001fed22 = t339;
    *(uint8_t*)0x7fff001fed21 = t340;
    *(uint64_t*)0x7fff001fed20 = v3103;

    // 0x140facfce: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t341;
    *(uint8_t*)0x7fff001fed1e = t342;
    *(uint8_t*)0x7fff001fed1d = t343;
    *(uint8_t*)0x7fff001fed1c = t344;
    *(uint8_t*)0x7fff001fed1b = t345;
    *(uint8_t*)0x7fff001fed1a = t346;
    *(uint8_t*)0x7fff001fed19 = t347;
    *(uint64_t*)0x7fff001fed18 = v3116;

    // 0x140facfe3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t348;
    *(uint8_t*)0x7fff001fed9e = t349;
    *(uint8_t*)0x7fff001fed9d = t350;
    *(uint8_t*)0x7fff001fed9c = t351;
    *(uint8_t*)0x7fff001fed9b = t352;
    *(uint8_t*)0x7fff001fed9a = t353;
    *(uint8_t*)0x7fff001fed99 = t354;
    *(uint64_t*)0x7fff001fed98 = v3131;

    // 0x140facff1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3144;

    // 0x140fad004: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3159;

    // 0x140fad026: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x140fad03b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2917;

    // 0x140fad049: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7bbf5d249654ca6d;

    // 0x140fad04c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140fad05c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7bbf5d249654ca6e;

    // 0x140fad08b: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t355;
    *(uint8_t*)0x7fff001fed3e = t356;
    *(uint8_t*)0x7fff001fed3d = t357;
    *(uint8_t*)0x7fff001fed3c = t358;
    *(uint8_t*)0x7fff001fed3b = t359;
    *(uint8_t*)0x7fff001fed3a = t360;
    *(uint8_t*)0x7fff001fed39 = t361;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x140fad0b0: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3364;

    // 0x140fad101: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3352;

    // 0x140fad109: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t362;
    *(uint8_t*)0x7fff001fed36 = t363;
    *(uint8_t*)0x7fff001fed35 = t364;
    *(uint8_t*)0x7fff001fed34 = t365;
    *(uint8_t*)0x7fff001fed33 = t366;
    *(uint8_t*)0x7fff001fed32 = t367;
    *(uint8_t*)0x7fff001fed31 = t368;
    *(uint64_t*)0x7fff001fed30 = v3129;

    // 0x140fad110: lea ebx, [r13 + r13*2]
    *(bytes<0>*)<sym> = t369;

    // 0x140fad115: shl ebx, 3
    *(bytes<0>*)<sym> = t370;

    // 0x140fad118: sub ebx, r13d
    *(bytes<0>*)<sym> = t371;

    // 0x140fad12c: cmp rsi, r11
    *(bytes<0>*)<sym> = 0xcec94845fd727b36;

    // 0x140fad144: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3522;

    // 0x140fad18f: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3657;

    // 0x140fad1f1: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xff338c19;

    // 0x140fad1fb: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x3e7;

    // 0x140fad220: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x6ac1a9;

    // 0x140fad228: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x6ac1a9;

    // 0x140fad23b: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xff800000;

    // 0x140fad248: test r10d, 0x1800001
    *(bytes<0>*)<sym> = 0x1800000;

    // 0x140fad26e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0xd5;
    *(uint8_t*)0x7fff001fed8c = 0x83;
    *(uint8_t*)0x7fff001fed8b = 0x51;
    *(uint8_t*)0x7fff001fed8a = 0x33;
    *(uint8_t*)0x7fff001fed89 = 0x80;
    *(uint64_t*)0x7fff001fed88 = v4020;

    // 0x140fad2e7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x3d;
    *(uint8_t*)0x7fff001fed56 = 0x4f;
    *(uint8_t*)0x7fff001fed55 = 0x15;
    *(uint8_t*)0x7fff001fed54 = 0xd;
    *(uint8_t*)0x7fff001fed53 = 0x3a;
    *(uint8_t*)0x7fff001fed52 = 0xce;
    *(uint8_t*)0x7fff001fed51 = 0x8e;
    *(uint64_t*)0x7fff001fed50 = v4174;

    // 0x140fad362: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x3;
    *(uint8_t*)0x7fff001fed59 = 0xc5;
    *(uint64_t*)0x7fff001fed58 = v4297;

    // 0x140fad42f: cmp r9, rax
    *(bytes<0>*)<sym> = t372;

    // 0x140fad462: and esi, edi
    *(bytes<0>*)<sym> = t373;

    // 0x140fad532: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t374;
    *(uint8_t*)0x7fff001fee16 = t375;
    *(uint8_t*)0x7fff001fee15 = t376;
    *(uint8_t*)0x7fff001fee14 = t377;
    *(uint8_t*)0x7fff001fee13 = t378;
    *(uint8_t*)0x7fff001fee12 = t379;
    *(uint8_t*)0x7fff001fee11 = t380;
    *(uint64_t*)0x7fff001fee10 = v4613;

    // 0x140fad540: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xa;
    *(uint8_t*)0x7fff001fedc6 = 0x5a;
    *(uint8_t*)0x7fff001fedc5 = 0x1f;
    *(uint8_t*)0x7fff001fedc4 = 0x4e;
    *(uint8_t*)0x7fff001fedc3 = 0x58;
    *(uint8_t*)0x7fff001fedc2 = 0x87;
    *(uint8_t*)0x7fff001fedc1 = 0x2c;
    *(uint64_t*)0x7fff001fedc0 = v4211;

    // 0x140fad54a: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0xa0;

    // 0x140fad553: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4881;

    // 0x140fad580: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4919;

    // 0x140fad597: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4950;

    // 0x140fad5d7: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0xd5;
    *(uint8_t*)0x7fff001fed04 = 0x83;
    *(uint8_t*)0x7fff001fed03 = 0x51;
    *(uint8_t*)0x7fff001fed02 = 0x33;
    *(uint8_t*)0x7fff001fed01 = 0x80;
    *(uint64_t*)0x7fff001fed00 = v5007;

    // 0x140fad5e1: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5020;

    // 0x140fad621: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x29;
    *(uint8_t*)0x7fff001fed4e = 0xcf;
    *(uint8_t*)0x7fff001fed4d = 0x91;
    *(uint8_t*)0x7fff001fed4c = 0x42;
    *(uint8_t*)0x7fff001fed4b = 0xf9;
    *(uint8_t*)0x7fff001fed4a = 0x3e;
    *(uint8_t*)0x7fff001fed49 = 0xb9;
    *(uint64_t*)0x7fff001fed48 = v5095;

    // 0x140fad6df: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5321;

    // 0x140fad72b: cmp r11, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x140fad760: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5475;

    // 0x140fad76e: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t382;
    *(uint8_t*)0x7fff001fed66 = t383;
    *(uint8_t*)0x7fff001fed65 = t384;
    *(uint8_t*)0x7fff001fed64 = t385;
    *(uint8_t*)0x7fff001fed63 = t386;
    *(uint8_t*)0x7fff001fed62 = t387;
    *(uint8_t*)0x7fff001fed61 = t388;
    *(uint64_t*)0x7fff001fed60 = v5504;

    // 0x140fad791: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5546;

    // 0x140fad8a1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5851;

    // 0x140fad93c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t389;
    *(uint8_t*)0x7fff001fedfe = t390;
    *(uint8_t*)0x7fff001fedfd = t391;
    *(uint8_t*)0x7fff001fedfc = t392;
    *(uint8_t*)0x7fff001fedfb = t393;
    *(uint8_t*)0x7fff001fedfa = t394;
    *(uint8_t*)0x7fff001fedf9 = t395;
    *(uint64_t*)0x7fff001fedf8 = v6070;

    // 0x140fad9a6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6200;

    // 0x140fad9be: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6042;

    // 0x140fada1e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6271;

    // 0x140fada6e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6467;

    // 0x140fadac2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fadac8: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x39ccab;

    // 0x140fadaea: mov qword ptr [rax + rdx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v6638;

    // 0x140fadb1a: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fadb28: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fadb38: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x3d6ff5;

    // 0x140fadb46: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t396;
    *(uint8_t*)0x7fff001fee46 = t397;
    *(uint8_t*)0x7fff001fee45 = t398;
    *(uint8_t*)0x7fff001fee44 = t399;
    *(uint8_t*)0x7fff001fee43 = t400;
    *(uint8_t*)0x7fff001fee42 = t401;
    *(uint8_t*)0x7fff001fee41 = t402;
    *(uint64_t*)0x7fff001fee40 = v6803;

    // 0x140fadb49: mov qword ptr [rax + 8], r14
    *(uint8_t*)0x7fff001fee4f = t403;
    *(uint8_t*)0x7fff001fee4e = t404;
    *(uint8_t*)0x7fff001fee4d = t405;
    *(uint8_t*)0x7fff001fee4c = t406;
    *(uint8_t*)0x7fff001fee4b = t407;
    *(uint8_t*)0x7fff001fee4a = t408;
    *(uint8_t*)0x7fff001fee49 = t409;
    *(uint64_t*)0x7fff001fee48 = v6273;

    // 0x140fadb4d: mov qword ptr [rax + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t410;
    *(uint8_t*)0x7fff001fee76 = t411;
    *(uint8_t*)0x7fff001fee75 = t412;
    *(uint8_t*)0x7fff001fee74 = t413;
    *(uint8_t*)0x7fff001fee73 = t414;
    *(uint8_t*)0x7fff001fee72 = t415;
    *(uint8_t*)0x7fff001fee71 = t416;
    *(uint64_t*)0x7fff001fee70 = v6396;

    // 0x140fadb51: mov qword ptr [rax + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6416;

    // 0x140fadb55: mov qword ptr [rax + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
    *(uint64_t*)0x7fff001fee90 = v6485;

    // 0x140fadba6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6942;

    // 0x140fadc0e: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7046;

    // 0x140fadc26: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7079;

    // 0x140fadc8b: mov qword ptr [rdi + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t424;
    *(uint8_t*)0x7fff001fef2e = t425;
    *(uint8_t*)0x7fff001fef2d = t426;
    *(uint8_t*)0x7fff001fef2c = t427;
    *(uint8_t*)0x7fff001fef2b = t428;
    *(uint8_t*)0x7fff001fef2a = t429;
    *(uint8_t*)0x7fff001fef29 = t430;
    *(uint64_t*)0x7fff001fef28 = v7204;

    // 0x140fadd16: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7358;

    // 0x140fadd2d: mov qword ptr [rdi + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t431;
    *(uint8_t*)0x7fff001fef3e = t432;
    *(uint8_t*)0x7fff001fef3d = t433;
    *(uint8_t*)0x7fff001fef3c = t434;
    *(uint8_t*)0x7fff001fef3b = t435;
    *(uint8_t*)0x7fff001fef3a = t436;
    *(uint8_t*)0x7fff001fef39 = t437;
    *(uint64_t*)0x7fff001fef38 = v7405;

    // 0x140fadd50: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t438;
    *(uint8_t*)0x7fff001fef46 = t439;
    *(uint8_t*)0x7fff001fef45 = t440;
    *(uint8_t*)0x7fff001fef44 = t441;
    *(uint8_t*)0x7fff001fef43 = t442;
    *(uint8_t*)0x7fff001fef42 = t443;
    *(uint8_t*)0x7fff001fef41 = t444;
    *(uint64_t*)0x7fff001fef40 = v7436;

    // 0x140fadd73: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t445;
    *(uint8_t*)0x7fff001fef9e = t446;
    *(uint8_t*)0x7fff001fef9d = t447;
    *(uint8_t*)0x7fff001fef9c = t448;
    *(uint8_t*)0x7fff001fef9b = t449;
    *(uint8_t*)0x7fff001fef9a = t450;
    *(uint8_t*)0x7fff001fef99 = t451;
    *(uint64_t*)0x7fff001fef98 = v7467;

    // 0x140fadde9: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t452;
    *(uint8_t*)0x7fff001fefb6 = t453;
    *(uint8_t*)0x7fff001fefb5 = t454;
    *(uint8_t*)0x7fff001fefb4 = t455;
    *(uint8_t*)0x7fff001fefb3 = t456;
    *(uint8_t*)0x7fff001fefb2 = t457;
    *(uint8_t*)0x7fff001fefb1 = t458;
    *(uint64_t*)0x7fff001fefb0 = v7609;

    // 0x140fade20: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7672;

    // 0x140fade80: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7775;

    // 0x1404864ab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1404864b0;

    // 0x1404864b8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1404864bc;

    // 0x14003c5af: push r15
    *(uint8_t*)0x7fff001feff7 = t459;
    *(uint8_t*)0x7fff001feff6 = t460;
    *(uint8_t*)0x7fff001feff5 = t461;
    *(uint8_t*)0x7fff001feff4 = t462;
    *(uint8_t*)0x7fff001feff3 = t463;
    *(uint8_t*)0x7fff001feff2 = t464;
    *(uint8_t*)0x7fff001feff1 = t465;
    *(uint64_t*)0x7fff001feff0 = v7972;

    // 0x14003c5b1: push r14
    *(uint8_t*)0x7fff001fefef = t466;
    *(uint8_t*)0x7fff001fefee = t467;
    *(uint8_t*)0x7fff001fefed = t468;
    *(uint8_t*)0x7fff001fefec = t469;
    *(uint8_t*)0x7fff001fefeb = t470;
    *(uint8_t*)0x7fff001fefea = t471;
    *(uint8_t*)0x7fff001fefe9 = t472;
    *(uint64_t*)0x7fff001fefe8 = v7948;

    // 0x14003c5b3: push r13
    *(uint8_t*)0x7fff001fefe7 = t473;
    *(uint8_t*)0x7fff001fefe6 = t474;
    *(uint8_t*)0x7fff001fefe5 = t475;
    *(uint8_t*)0x7fff001fefe4 = t476;
    *(uint8_t*)0x7fff001fefe3 = t477;
    *(uint8_t*)0x7fff001fefe2 = t478;
    *(uint8_t*)0x7fff001fefe1 = t479;
    *(uint64_t*)0x7fff001fefe0 = v7970;

    // 0x14003c5b5: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7946;

    // 0x14003c5b7: push rsi
    *(uint8_t*)0x7fff001fefd7 = t480;
    *(uint8_t*)0x7fff001fefd6 = t481;
    *(uint8_t*)0x7fff001fefd5 = t482;
    *(uint8_t*)0x7fff001fefd4 = t483;
    *(uint8_t*)0x7fff001fefd3 = t484;
    *(uint8_t*)0x7fff001fefd2 = t485;
    *(uint8_t*)0x7fff001fefd1 = t486;
    *(uint64_t*)0x7fff001fefd0 = v7956;

    // 0x14003c5b8: push rdi
    *(uint8_t*)0x7fff001fefcf = t487;
    *(uint8_t*)0x7fff001fefce = t488;
    *(uint8_t*)0x7fff001fefcd = t489;
    *(uint8_t*)0x7fff001fefcc = t490;
    *(uint8_t*)0x7fff001fefcb = t491;
    *(uint8_t*)0x7fff001fefca = t492;
    *(uint8_t*)0x7fff001fefc9 = t493;
    *(uint64_t*)0x7fff001fefc8 = v7988;

    // 0x14003c5b9: push rbp
    *(uint8_t*)0x7fff001fefc7 = t494;
    *(uint8_t*)0x7fff001fefc6 = t495;
    *(uint8_t*)0x7fff001fefc5 = t496;
    *(uint8_t*)0x7fff001fefc4 = t497;
    *(uint8_t*)0x7fff001fefc3 = t498;
    *(uint8_t*)0x7fff001fefc2 = t499;
    *(uint8_t*)0x7fff001fefc1 = t500;
    *(uint64_t*)0x7fff001fefc0 = v7978;

    // 0x14003c5ba: push rbx
    *(uint8_t*)0x7fff001fefbf = t501;
    *(uint8_t*)0x7fff001fefbe = t502;
    *(uint8_t*)0x7fff001fefbd = t503;
    *(uint8_t*)0x7fff001fefbc = t504;
    *(uint8_t*)0x7fff001fefbb = t505;
    *(uint8_t*)0x7fff001fefba = t506;
    *(uint8_t*)0x7fff001fefb9 = t507;
    *(uint64_t*)0x7fff001fefb8 = v7986;

    // 0x14003c600: mov byte ptr [rsi], al
    *(uint8_t*)0x1b0 = 0x0;

    // 0x14003c602: mov byte ptr [rsi + 0x1f], al
    *(uint8_t*)0x1cf = 0x0;

    // 0x14003c656: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0xc6;
    *(uint64_t*)0x7fff001fef38 = 0x14003c658;

    // 0x3cbb7dadedc28b05: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t508;
    *(uint8_t*)0x3cbb7dadedc28b05 = t508;

    // 0x3cbb7dadedc28b07: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t509;
    *(uint8_t*)0x3cbb7dadedc28b05 = t509;

    // 0x3cbb7dadedc28b09: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t510;
    *(uint8_t*)0x3cbb7dadedc28b05 = t510;

    // 0x3cbb7dadedc28b0b: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t511;
    *(uint8_t*)0x3cbb7dadedc28b05 = t511;

    // 0x3cbb7dadedc28b0d: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t512;
    *(uint8_t*)0x3cbb7dadedc28b05 = t512;

    // 0x3cbb7dadedc28b0f: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t513;
    *(uint8_t*)0x3cbb7dadedc28b05 = t513;

    // 0x3cbb7dadedc28b11: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t514;
    *(uint8_t*)0x3cbb7dadedc28b05 = t514;

    // 0x3cbb7dadedc28b13: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t515;
    *(uint8_t*)0x3cbb7dadedc28b05 = t515;

    // 0x3cbb7dadedc28b15: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t516;
    *(uint8_t*)0x3cbb7dadedc28b05 = t516;

    // 0x3cbb7dadedc28b17: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t517;
    *(uint8_t*)0x3cbb7dadedc28b05 = t517;

    // 0x3cbb7dadedc28b19: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t518;
    *(uint8_t*)0x3cbb7dadedc28b05 = t518;

    // 0x3cbb7dadedc28b1b: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t519;
    *(uint8_t*)0x3cbb7dadedc28b05 = t519;

    // 0x3cbb7dadedc28b1d: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t520;
    *(uint8_t*)0x3cbb7dadedc28b05 = t520;

    // 0x3cbb7dadedc28b1f: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t521;
    *(uint8_t*)0x3cbb7dadedc28b05 = t521;

    // 0x3cbb7dadedc28b21: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t522;
    *(uint8_t*)0x3cbb7dadedc28b05 = t522;

    // 0x3cbb7dadedc28b23: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t523;
    *(uint8_t*)0x3cbb7dadedc28b05 = t523;

    // 0x3cbb7dadedc28b25: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t524;
    *(uint8_t*)0x3cbb7dadedc28b05 = t524;

    // 0x3cbb7dadedc28b27: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t525;
    *(uint8_t*)0x3cbb7dadedc28b05 = t525;

    // 0x3cbb7dadedc28b29: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t526;
    *(uint8_t*)0x3cbb7dadedc28b05 = t526;

    // 0x3cbb7dadedc28b2b: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t527;
    *(uint8_t*)0x3cbb7dadedc28b05 = t527;

    // 0x3cbb7dadedc28b2d: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t528;
    *(uint8_t*)0x3cbb7dadedc28b05 = t528;

    // 0x3cbb7dadedc28b2f: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t529;
    *(uint8_t*)0x3cbb7dadedc28b05 = t529;

    // 0x3cbb7dadedc28b31: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t530;
    *(uint8_t*)0x3cbb7dadedc28b05 = t530;

    // 0x3cbb7dadedc28b33: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t531;
    *(uint8_t*)0x3cbb7dadedc28b05 = t531;

    // 0x3cbb7dadedc28b35: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t532;
    *(uint8_t*)0x3cbb7dadedc28b05 = t532;

    // 0x3cbb7dadedc28b37: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t533;
    *(uint8_t*)0x3cbb7dadedc28b05 = t533;

    // 0x3cbb7dadedc28b39: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t534;
    *(uint8_t*)0x3cbb7dadedc28b05 = t534;

    // 0x3cbb7dadedc28b3b: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t535;
    *(uint8_t*)0x3cbb7dadedc28b05 = t535;

    // 0x3cbb7dadedc28b3d: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t536;
    *(uint8_t*)0x3cbb7dadedc28b05 = t536;

    // 0x3cbb7dadedc28b3f: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t537;
    *(uint8_t*)0x3cbb7dadedc28b05 = t537;

    // 0x3cbb7dadedc28b41: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t538;
    *(uint8_t*)0x3cbb7dadedc28b05 = t538;

    // 0x3cbb7dadedc28b43: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t539;
    *(uint8_t*)0x3cbb7dadedc28b05 = t539;

    // 0x3cbb7dadedc28b45: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t540;
    *(uint8_t*)0x3cbb7dadedc28b05 = t540;

    // 0x3cbb7dadedc28b47: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t541;
    *(uint8_t*)0x3cbb7dadedc28b05 = t541;

    // 0x3cbb7dadedc28b49: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t542;
    *(uint8_t*)0x3cbb7dadedc28b05 = t542;

    // 0x3cbb7dadedc28b4b: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t543;
    *(uint8_t*)0x3cbb7dadedc28b05 = t543;

    // 0x3cbb7dadedc28b4d: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t544;
    *(uint8_t*)0x3cbb7dadedc28b05 = t544;

    // 0x3cbb7dadedc28b4f: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t545;
    *(uint8_t*)0x3cbb7dadedc28b05 = t545;

    // 0x3cbb7dadedc28b51: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t546;
    *(uint8_t*)0x3cbb7dadedc28b05 = t546;

    // 0x3cbb7dadedc28b53: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t547;
    *(uint8_t*)0x3cbb7dadedc28b05 = t547;

    // 0x3cbb7dadedc28b55: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t548;
    *(uint8_t*)0x3cbb7dadedc28b05 = t548;

    // 0x3cbb7dadedc28b57: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t549;
    *(uint8_t*)0x3cbb7dadedc28b05 = t549;

    // 0x3cbb7dadedc28b59: add byte ptr [rax], al
    *(uint8_t*)0x3cbb7dadedc28b05 = t550;
    *(uint8_t*)0x3cbb7dadedc28b05 = t550;
```
