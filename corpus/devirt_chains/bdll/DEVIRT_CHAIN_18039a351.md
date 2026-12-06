# Devirtualized pseudocode — chain bdll_18039a351

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039a351` |
| seed | `0xe301e9251ee5ca51` |
| insns_emulated | `1176` |
| expected_insns | `3639` |
| halt_reason | `cpu_fault=3 (disasm='ucomiss xmm0, xmm1' va=0x1803b51f1)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803b51f1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1044 |
| raw mem_writes | 1275 |
| stmts after lifting | 2319 |
| constant-only writes before fold | 1270 |
| constant-only writes after fold  | 1270 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 625 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x17fffb669
   rcx = 0x1803b51d7
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803b51f1
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2247)
    t2 = (v2859 - v2851)
    t3 = (v2869 * v2792)
    t4 = (v2896 ^ v2894)
    t5 = (v2898 * v2894)
    t6 = (v2909 >> 0x2c)
    t7 = (v2939 >> 0x30)
    t8 = zext<?>(v2954)
    t9 = (v2947 >> (zext<64>(extract<7:0>(v2917)) & 0x3f))
   t10 = (v2964 + v2861)
   t11 = (v2957 ^ v2905)
   t12 = (v2985 ^ v2983)
   t13 = (v2987 * v2983)
   t14 = (v2998 >> 0x2c)
   t15 = (v3009 >> 0x30)
   t16 = zext<?>(v3020)
   t17 = (v3013 >> (zext<64>(extract<7:0>(v3002)) & 0x3f))
   t18 = (v3030 * v2894)
   t19 = (v3023 ^ v2994)
   t20 = (v3047 * v2983)
   t21 = (v3032 ^ v3054)
   t22 = (v3076 ^ v3069)
   t23 = (v3085 + v3078)
   t24 = (v3087 ^ v2057)
   t25 = (v3496 & v3485)
   t26 = (v3505 & v3485)
   t27 = (v3514 + 0xc)
   t28 = (v3516 & v3485)
   t29 = (v3549 >> 0x27)
   t30 = zext<?>(v3558)
   t31 = concat(0x0, (((~(v3576) & ~(v3580)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v3592)
   t33 = (v3593 << 0x27)
   t34 = (v3601 | v3535)
   t35 = (v3617 - v3608)
   t36 = concat(extract<63:8>(v3535), 0x0)
   t37 = (v3976 * v3274)
   t38 = zext<?>(v4049)
   t39 = (v4060 & v4062)
   t40 = concat(0x0, (((~(v4080) & ~(v4084)) == 1) ? 0x1 : 0x0))
   t41 = (v4088 + 0xc)
   t42 = (v4090 & v4062)
   t43 = zext<?>(v4113)
   t44 = (v4114 << 0x27)
   t45 = (v4122 | v4098)
   t46 = (v4147 - v4129)
   t47 = zext<?>(v4189)
   t48 = concat(extract<63:8>(v4190), 0x0)
   t49 = zext<?>(v4199)
   t50 = zext<?>(v4204)
   t51 = concat(extract<63:8>(v4200), -(extract<7:0>((v4192 + v4192))))
   t52 = concat(extract<63:8>(v4202), 0x0)
   t53 = concat(extract<63:8>(v4200), (-(extract<7:0>((v4192 + v4192))) & 0x1f))
   t54 = concat(0x0, -(zext<?>(v4279)))
   t55 = concat(0x0, (-(zext<?>(v4279)) << 0x5))
   t56 = concat(0x0, ((-(zext<?>(v4279)) << 0x5) | (-(extract<7:0>((v4192 + v4192))) & 0x1f)))
   t57 = (v4315 ^ v4311)
   t58 = (v4317 * v4311)
   t59 = (v4350 >> 0x3c)
   t60 = (v4380 >> 0x20)
   t61 = zext<?>(v4391)
   t62 = (v4384 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t63 = (v4394 ^ v4324)
   t64 = (v4401 * v4311)
   t65 = (v4416 ^ v4414)
   t66 = (v4418 * v4414)
   t67 = (v4429 >> 0x3c)
   t68 = (v4440 >> 0x20)
   t69 = zext<?>(v4451)
   t70 = (v4444 >> (zext<64>(extract<7:0>(v4433)) & 0x3f))
   t71 = (v4454 ^ v4425)
   t72 = (v4461 * v4414)
   t73 = (v4474 ^ v4472)
   t74 = (v4478 * v4472)
   t75 = (v4489 >> 0x3c)
   t76 = (v4500 >> 0x20)
   t77 = zext<?>(v4511)
   t78 = (v4504 >> (zext<64>(extract<7:0>(v4493)) & 0x3f))
   t79 = (v4514 ^ v4485)
   t80 = (v4521 * v4472)
   t81 = (v4528 ^ v4468)
   t82 = (v4541 ^ v4539)
   t83 = (v4543 * v4539)
   t84 = (v4554 >> 0x3c)
   t85 = (v4565 ^ v4532)
   t86 = (v4574 >> 0x20)
   t87 = zext<?>(v4585)
   t88 = (v4578 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t89 = (v4588 ^ v4550)
   t90 = (v4595 * v4539)
   t91 = (v4602 ^ v4468)
   t92 = (v4613 ^ v4606)
   t93 = (v4412 ^ v4468)
   t94 = (v4640 + v4622)
   t95 = (v4615 | v4567)
   t96 = concat(0x0, ((v4673 == 1) ? 0x1 : 0x0))
   t97 = (v4679 ^ v4677)
   t98 = (v4681 * v4677)
   t99 = (v4692 >> 0x3c)
  t100 = (v4703 >> 0x20)
  t101 = zext<?>(v4714)
  t102 = (v4707 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
  t103 = (v4717 ^ v4688)
  t104 = (v4724 * v4677)
  t105 = (v4731 ^ v4468)
  t106 = concat(0x0, ((v4757 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v4845)
  t108 = (v4642 * v4846)
  t109 = (v5071 - v5045)
  t110 = (v5275 - v5282)
  t111 = (v5298 + v5290)
  t112 = (v5318 ^ v5314)
  t113 = (v5320 * v5314)
  t114 = (v5331 >> 0x2c)
  t115 = (v5344 >> 0x30)
  t116 = zext<?>(v5357)
  t117 = (v5350 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
  t118 = (v5360 ^ v5327)
  t119 = (v5386 ^ v5384)
  t120 = (v5388 * v5384)
  t121 = (v5399 >> 0x2c)
  t122 = (v5410 >> 0x30)
  t123 = zext<?>(v5421)
  t124 = (v5414 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
  t125 = (v5377 * v5314)
  t126 = (v5424 ^ v5395)
  t127 = (v5435 * v5384)
  t128 = (v5442 ^ v5431)
  t129 = (v5453 ^ v5446)
  t130 = (v5464 ^ v5462)
  t131 = (v5466 * v5462)
  t132 = (v5477 >> 0x2c)
  t133 = (v5488 >> 0x30)
  t134 = zext<?>(v5499)
  t135 = (v5492 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
  t136 = (v5502 ^ v5473)
  t137 = (v5509 * v5462)
  t138 = (v5516 ^ v5431)
  t139 = (v5527 ^ v5520)
  t140 = (v5549 - v5375)
  t141 = (v5529 | v5455)
  t142 = concat(extract<63:8>(v5455), ((v5596 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v5455), 0x0)
  t144 = (v5609 ^ v5607)
  t145 = (v5611 * v5607)
  t146 = (v5622 >> 0x2c)
  t147 = (v5633 >> 0x30)
  t148 = zext<?>(v5644)
  t149 = (v5637 >> (zext<64>(extract<7:0>(v5626)) & 0x3f))
  t150 = (v5647 ^ v5618)
  t151 = (v5654 * v5607)
  t152 = (v5661 ^ v5431)
  t153 = concat(0x0, ((v5687 == 1) ? 0x1 : 0x0))
  t154 = (v5695 ^ v5693)
  t155 = (v5697 * v5693)
  t156 = (v5708 >> 0x2c)
  t157 = concat(0x2e042d7ab3207c, ((-(zext<?>(v4279)) << 0x5) | (-(extract<7:0>((v4192 + v4192))) & 0x1f)))
  t158 = (v5748 >> 0x30)
  t159 = zext<?>(v5759)
  t160 = (v5752 >> (zext<64>(extract<7:0>(v5714)) & 0x3f))
  t161 = (v5762 ^ v5710)
  t162 = (v5791 * v5693)
  t163 = (v5798 ^ v5431)
  t164 = (v5802 - v5559)
  t165 = (v5882 + v5817)
  t166 = (v6115 - v6107)
  t167 = (v6323 - v5375)
  t168 = (v6357 + v6349)
  t169 = (v6107 + v3170)
  t170 = (v6375 + v6389)
  t171 = (v6431 * v6433)
  t172 = (v6468 - v6475)
  t173 = (v6485 + v6477)
  t174 = (v6501 * v6475)
  t175 = -(v6475)
  t176 = -(v6643)
  t177 = (v6728 + v6703)
  t178 = (v6720 + v6703)
  t179 = (v6758 + v6750)
  t180 = (v6833 * v6835)
  t181 = concat(extract<63:8>(v6750), 0x1)
  t182 = concat(extract<63:8>(v6615), 0x1)
  t183 = (v6940 * v6934)
  t184 = (v6942 + v6837)
  t185 = (v6934 * v6831)
  t186 = (v6938 * v6835)
  t187 = (v6958 + v6954)
  t188 = zext<?>(v6988)
  t189 = (v6979 + v6989)
  t190 = (v6971 + v3983)
  t191 = (v7007 * v6835)
  t192 = (v7035 + v7009)
  t193 = (v7096 * v7098)
  t194 = (v7140 * v7138)
  t195 = (v7199 * v7173)
  t196 = (v7235 * v7173)
  t197 = (v7241 * v7173)
  t198 = (v7380 * v7360)
  t199 = (v7465 + v4622)
  t200 = (v7467 + v7477)
  t201 = (v7485 * v7493)
  t202 = (v7477 - v7495)
  t203 = (v7507 + v7499)
  t204 = (v7533 + v7525)
  t205 = (v7622 * v7493)
  t206 = (v7628 + v7624)
  t207 = (v7661 + v7653)
  t208 = (v7694 + v7686)
  t209 = (v7696 + 0x3d47d)
  t210 = (v7770 * v7772)
  t211 = zext<?>(v7809)
  t212 = concat(extract<63:8>(v7810), (extract<7:0>(v7809) ^ 0x2d))
  t213 = concat(extract<63:8>(v7810), ((extract<7:0>(v7809) ^ 0x2d) + 0x97))
  t214 = (v7499 + v6305)
  t215 = (v8077 + v8069)
  t216 = (v8189 * v4846)
  t217 = (v8205 + v8197)
  t218 = (v8227 + v8219)
  t219 = (v8249 + v8241)
  t220 = (v8191 + v8154)
  t221 = (v8319 + v8311)
  t222 = (v8321 + v6399)
  t223 = zext<?>(v8351)
  t224 = extract<63:56>(v2059)
  t225 = extract<55:48>(v2059)
  t226 = extract<47:40>(v2059)
  t227 = extract<39:32>(v2059)
  t228 = extract<31:24>(v2059)
  t229 = extract<23:16>(v2059)
  t230 = extract<15:8>(v2059)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2247)
  t281 = extract<55:48>(v2247)
  t282 = extract<47:40>(v2247)
  t283 = extract<39:32>(v2247)
  t284 = extract<31:24>(v2247)
  t285 = extract<23:16>(v2247)
  t286 = extract<15:8>(v2247)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2792)
  t309 = extract<55:48>(v2792)
  t310 = extract<47:40>(v2792)
  t311 = extract<39:32>(v2792)
  t312 = extract<31:24>(v2792)
  t313 = extract<23:16>(v2792)
  t314 = extract<15:8>(v2792)
  t315 = extract<31:0>(v2917)
  t316 = extract<31:0>(v3002)
  t317 = extract<63:56>(v3032)
  t318 = extract<55:48>(v3032)
  t319 = extract<47:40>(v3032)
  t320 = extract<39:32>(v3032)
  t321 = extract<31:24>(v3032)
  t322 = extract<23:16>(v3032)
  t323 = extract<15:8>(v3032)
  t324 = extract<63:56>(v3054)
  t325 = extract<55:48>(v3054)
  t326 = extract<47:40>(v3054)
  t327 = extract<39:32>(v3054)
  t328 = extract<31:24>(v3054)
  t329 = extract<23:16>(v3054)
  t330 = extract<15:8>(v3054)
  t331 = extract<63:56>(v3112)
  t332 = extract<55:48>(v3112)
  t333 = extract<47:40>(v3112)
  t334 = extract<39:32>(v3112)
  t335 = extract<31:24>(v3112)
  t336 = extract<23:16>(v3112)
  t337 = extract<15:8>(v3112)
  t338 = extract<63:56>(v3183)
  t339 = extract<55:48>(v3183)
  t340 = extract<47:40>(v3183)
  t341 = extract<39:32>(v3183)
  t342 = extract<31:24>(v3183)
  t343 = extract<23:16>(v3183)
  t344 = extract<15:8>(v3183)
  t345 = extract<63:56>(v3209)
  t346 = extract<55:48>(v3209)
  t347 = extract<47:40>(v3209)
  t348 = extract<39:32>(v3209)
  t349 = extract<31:24>(v3209)
  t350 = extract<23:16>(v3209)
  t351 = extract<15:8>(v3209)
  t352 = extract<63:56>(v3248)
  t353 = extract<55:48>(v3248)
  t354 = extract<47:40>(v3248)
  t355 = extract<39:32>(v3248)
  t356 = extract<31:24>(v3248)
  t357 = extract<23:16>(v3248)
  t358 = extract<15:8>(v3248)
  t359 = extract<63:56>(v3261)
  t360 = extract<55:48>(v3261)
  t361 = extract<47:40>(v3261)
  t362 = extract<39:32>(v3261)
  t363 = extract<31:24>(v3261)
  t364 = extract<23:16>(v3261)
  t365 = extract<15:8>(v3261)
  t366 = extract<63:56>(v3274)
  t367 = extract<55:48>(v3274)
  t368 = extract<47:40>(v3274)
  t369 = extract<39:32>(v3274)
  t370 = extract<31:24>(v3274)
  t371 = extract<23:16>(v3274)
  t372 = extract<15:8>(v3274)
  t373 = extract<63:56>(v3289)
  t374 = extract<55:48>(v3289)
  t375 = extract<47:40>(v3289)
  t376 = extract<39:32>(v3289)
  t377 = extract<31:24>(v3289)
  t378 = extract<23:16>(v3289)
  t379 = extract<15:8>(v3289)
  t380 = extract<63:56>(v3302)
  t381 = extract<55:48>(v3302)
  t382 = extract<47:40>(v3302)
  t383 = extract<39:32>(v3302)
  t384 = extract<31:24>(v3302)
  t385 = extract<23:16>(v3302)
  t386 = extract<15:8>(v3302)
  t387 = extract<63:56>(v3315)
  t388 = extract<55:48>(v3315)
  t389 = extract<47:40>(v3315)
  t390 = extract<39:32>(v3315)
  t391 = extract<31:24>(v3315)
  t392 = extract<23:16>(v3315)
  t393 = extract<15:8>(v3315)
  t394 = extract<63:56>(v2871)
  t395 = extract<55:48>(v2871)
  t396 = extract<47:40>(v2871)
  t397 = extract<39:32>(v2871)
  t398 = extract<31:24>(v2871)
  t399 = extract<23:16>(v2871)
  t400 = extract<15:8>(v2871)
  t401 = extract<31:0>(v3551)
  t402 = -(v3507)
  t403 = (v3535 - v3507)
  t404 = ((extract<31:0>(v3582) + v3558) + zext<?>(v3586))
  t405 = extract<63:56>(v3983)
  t406 = extract<55:48>(v3983)
  t407 = extract<47:40>(v3983)
  t408 = extract<39:32>(v3983)
  t409 = extract<31:24>(v3983)
  t410 = extract<23:16>(v3983)
  t411 = extract<15:8>(v3983)
  t412 = (v3498 - v4064)
  t413 = (v4098 - 0xc)
  t414 = ((extract<31:0>(v4086) + v4049) + zext<?>(v4107))
  t415 = extract<63:56>(v4129)
  t416 = extract<55:48>(v4129)
  t417 = extract<47:40>(v4129)
  t418 = extract<39:32>(v4129)
  t419 = extract<31:24>(v4129)
  t420 = extract<23:16>(v4129)
  t421 = extract<15:8>(v4129)
  t422 = extract<63:56>(v4157)
  t423 = extract<55:48>(v4157)
  t424 = extract<47:40>(v4157)
  t425 = extract<39:32>(v4157)
  t426 = extract<31:24>(v4157)
  t427 = extract<23:16>(v4157)
  t428 = extract<15:8>(v4157)
  t429 = extract<31:0>(v3631)
  t430 = extract<31:0>((v4192 + v4192))
  t431 = -((-(extract<7:0>((v4192 + v4192))) & 0x1f))
  t432 = extract<31:0>(v4354)
  t433 = extract<31:0>(v4433)
  t434 = extract<31:0>(v4493)
  t435 = extract<31:0>(v4558)
  t436 = extract<63:56>(v4622)
  t437 = extract<55:48>(v4622)
  t438 = extract<47:40>(v4622)
  t439 = extract<39:32>(v4622)
  t440 = extract<31:24>(v4622)
  t441 = extract<23:16>(v4622)
  t442 = extract<15:8>(v4622)
  t443 = extract<31:0>(v4696)
  t444 = (v4735 - v4742)
  t445 = (extract<31:0>(v4759) & extract<31:0>(v4675))
  t446 = extract<63:56>(v4846)
  t447 = extract<55:48>(v4846)
  t448 = extract<47:40>(v4846)
  t449 = extract<39:32>(v4846)
  t450 = extract<31:24>(v4845)
  t451 = extract<23:16>(v4845)
  t452 = extract<15:8>(v4845)
  t453 = extract<31:0>(v5337)
  t454 = extract<31:0>(v5403)
  t455 = extract<31:0>(v5481)
  t456 = extract<63:56>(v5375)
  t457 = extract<55:48>(v5375)
  t458 = extract<47:40>(v5375)
  t459 = extract<39:32>(v5375)
  t460 = extract<31:24>(v5375)
  t461 = extract<23:16>(v5375)
  t462 = extract<15:8>(v5375)
  t463 = extract<31:0>(v5626)
  t464 = (v5665 - v5672)
  t465 = extract<31:0>(v5714)
  t466 = extract<63:56>(v6399)
  t467 = extract<55:48>(v6399)
  t468 = extract<47:40>(v6399)
  t469 = extract<39:32>(v6399)
  t470 = extract<31:24>(v6399)
  t471 = extract<23:16>(v6399)
  t472 = extract<15:8>(v6399)
  t473 = extract<63:56>(v6407)
  t474 = extract<55:48>(v6407)
  t475 = extract<47:40>(v6407)
  t476 = extract<39:32>(v6407)
  t477 = extract<31:24>(v6407)
  t478 = extract<23:16>(v6407)
  t479 = extract<15:8>(v6407)
  t480 = extract<63:56>(v6456)
  t481 = extract<55:48>(v6456)
  t482 = extract<47:40>(v6456)
  t483 = extract<39:32>(v6456)
  t484 = extract<31:24>(v6456)
  t485 = extract<23:16>(v6456)
  t486 = extract<15:8>(v6456)
  t487 = extract<63:56>(v6615)
  t488 = extract<55:48>(v6615)
  t489 = extract<47:40>(v6615)
  t490 = extract<39:32>(v6615)
  t491 = extract<31:24>(v6615)
  t492 = extract<23:16>(v6615)
  t493 = extract<15:8>(v6615)
  t494 = extract<63:56>(v6810)
  t495 = extract<55:48>(v6810)
  t496 = extract<47:40>(v6810)
  t497 = extract<39:32>(v6810)
  t498 = extract<31:24>(v6810)
  t499 = extract<23:16>(v6810)
  t500 = extract<15:8>(v6810)
  t501 = ((-(zext<?>(v4279)) << 0x5) | (-(extract<7:0>((v4192 + v4192))) & 0x1f))
  t502 = zext<?>(v6987)
  t503 = extract<63:56>(v7077)
  t504 = extract<55:48>(v7077)
  t505 = extract<47:40>(v7077)
  t506 = extract<39:32>(v7077)
  t507 = extract<31:24>(v7077)
  t508 = extract<23:16>(v7077)
  t509 = extract<15:8>(v7077)
  t510 = extract<63:56>(v7119)
  t511 = extract<55:48>(v7119)
  t512 = extract<47:40>(v7119)
  t513 = extract<39:32>(v7119)
  t514 = extract<31:24>(v7119)
  t515 = extract<23:16>(v7119)
  t516 = extract<15:8>(v7119)
  t517 = extract<63:56>(v7150)
  t518 = extract<55:48>(v7150)
  t519 = extract<47:40>(v7150)
  t520 = extract<39:32>(v7150)
  t521 = extract<31:24>(v7150)
  t522 = extract<23:16>(v7150)
  t523 = extract<15:8>(v7150)
  t524 = extract<63:56>(v7339)
  t525 = extract<55:48>(v7339)
  t526 = extract<47:40>(v7339)
  t527 = extract<39:32>(v7339)
  t528 = extract<31:24>(v7339)
  t529 = extract<23:16>(v7339)
  t530 = extract<15:8>(v7339)
  t531 = extract<63:56>(v7406)
  t532 = extract<55:48>(v7406)
  t533 = extract<47:40>(v7406)
  t534 = extract<39:32>(v7406)
  t535 = extract<31:24>(v7406)
  t536 = extract<23:16>(v7406)
  t537 = extract<15:8>(v7406)
  t538 = extract<63:56>(v7749)
  t539 = extract<55:48>(v7749)
  t540 = extract<47:40>(v7749)
  t541 = extract<39:32>(v7749)
  t542 = extract<31:24>(v7749)
  t543 = extract<23:16>(v7749)
  t544 = extract<15:8>(v7749)
  t545 = extract<63:56>(v7782)
  t546 = extract<55:48>(v7782)
  t547 = extract<47:40>(v7782)
  t548 = extract<39:32>(v7782)
  t549 = extract<31:24>(v7782)
  t550 = extract<23:16>(v7782)
  t551 = extract<15:8>(v7782)
  t552 = (extract<31:0>(v7807) ^ extract<31:0>(v3032))
  t553 = extract<63:56>(v8093)
  t554 = extract<55:48>(v8093)
  t555 = extract<47:40>(v8093)
  t556 = extract<39:32>(v8093)
  t557 = extract<31:24>(v8093)
  t558 = extract<23:16>(v8093)
  t559 = extract<15:8>(v8093)
  t560 = concat(v8120, v8121, v8122, v8123, v8124, v8125, v8126, v8127, v8102, v8103, v8104, v8105, v8106, v8107, v8108, v8109)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18150b39e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18134b9bd: mov rbp, rsp
    rbp = v2770;

    // 0x18134b9c7: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18134b9d3: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18134ba0c: mov r13, rdi
    r13 = v2847;

    // 0x18134ba0f: add rsi, qword ptr [r12 + 0xf0]
    rsi = t1;

    // 0x18134ba1b: sub rdi, rsi
    rdi = t2;

    // 0x18134ba28: imul r15, rdx
    r15 = t3;

    // 0x18134ba44: mov r8, r15
    r8 = v2871;

    // 0x18134ba47: xor r8, rdx
    r8 = t4;

    // 0x18134ba4a: imul r8, rdx
    r8 = t5;

    // 0x18134ba4e: mov rax, r8
    rax = v2905;

    // 0x18134ba58: shr rax, cl
    rax = t6;

    // 0x18134ba61: mov r9, r8
    r9 = v2905;

    // 0x18134ba69: shr r9, cl
    r9 = t7;

    // 0x18134ba6c: mov ecx, eax
    rcx = t8;

    // 0x18134ba6e: shr r9, cl
    r9 = t9;

    // 0x18134ba7b: add rax, rdi
    rax = t10;

    // 0x18134ba7e: xor r9, r8
    r9 = t11;

    // 0x18134ba81: mov r10, r9
    r10 = v2974;

    // 0x18134ba8e: mov r9, r15
    r9 = v2871;

    // 0x18134ba91: xor r9, r8
    r9 = t12;

    // 0x18134ba94: imul r9, r8
    r9 = t13;

    // 0x18134ba98: mov rdi, r9
    rdi = v2994;

    // 0x18134ba9e: shr rdi, cl
    rdi = t14;

    // 0x18134baa1: mov r11, r9
    r11 = v2994;

    // 0x18134baa6: shr r11, cl
    r11 = t15;

    // 0x18134baa9: mov ecx, edi
    rcx = t16;

    // 0x18134baab: shr r11, cl
    r11 = t17;

    // 0x18134baae: mov rcx, r10
    rcx = v2981;

    // 0x18134bab1: imul rcx, rdx
    rcx = t18;

    // 0x18134babc: xor r11, r9
    r11 = t19;

    // 0x18134babf: imul r11, r8
    r11 = t20;

    // 0x18134baca: xor rcx, r11
    rcx = t21;

    // 0x18134bad7: xor rdx, rcx
    rdx = t22;

    // 0x18134bae4: add rcx, rdx
    rcx = t23;

    // 0x18134baeb: mov r11, r13
    r11 = v2849;

    // 0x18134baf2: xor rcx, qword ptr [r12 + 0x178]
    rcx = t24;

    // 0x18134bb01: add rax, rsi
    rax = v2851;

    // 0x18134bb0e: mov r13, r14
    r13 = v2805;

    // 0x18134bb26: mov rbx, rdx
    rbx = v3166;

    // 0x18134bb29: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18134bb34: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18134bb40: mov rcx, qword ptr [r12 + 0x10]
    rcx = v2109;

    // 0x18134bb49: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18134bb55: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18134bb6d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18134bb7c: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18134bb88: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18134bb94: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18134bb9c: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18134bba8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18134bbb4: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18134bbc3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18134bc22: mov rdx, rax
    rdx = v3413;

    // 0x18134bc3a: imul rdi, rcx
    rdi = v3433;

    // 0x18134bc63: mov rdx, r14
    rdx = v3472;

    // 0x18134bc69: mov r9, r15
    r9 = v2871;

    // 0x18134bc6c: and r9, r10
    r9 = t25;

    // 0x18134bc6f: lea rsi, [r14 + r15]
    rsi = v2871;

    // 0x18134bc73: and rsi, r10
    rsi = t26;

    // 0x18134bc76: lea rdi, [r14 + r15]
    rdi = v2871;

    // 0x18134bc7a: add rdi, 0xc
    rdi = t27;

    // 0x18134bc82: and rdi, r10
    rdi = t28;

    // 0x18134bc89: mov r10, r15
    r10 = v2871;

    // 0x18134bc8c: shr r10, 0x27
    r10 = t29;

    // 0x18134bc90: add r14d, r10d
    r14 = t30;

    // 0x18134bc99: seta r15b
    r15 = t31;

    // 0x18134bca0: adc r15d, r14d
    r15 = t32;

    // 0x18134bca3: shl r15, 0x27
    r15 = t33;

    // 0x18134bca7: or r15, rdi
    r15 = t34;

    // 0x18134bcae: mov rdx, r14
    rdx = v3615;

    // 0x18134bcb1: sub rdx, r15
    rdx = t35;

    // 0x18134bcb4: imul rdx, rcx
    rdx = v3619;

    // 0x18134bcb8: mov dil, byte ptr [rdx + r15]
    rdi = t36;

    // 0x18134bcd0: mov rsi, r8
    rsi = v3287;

    // 0x18134bcfa: sub rdx, r14
    rdx = v3690;

    // 0x18134bd0a: mov r11, qword ptr [rbp - 0x10]
    r11 = v3386;

    // 0x18134bd12: add rsi, r14
    rsi = v3698;

    // 0x18134bd15: lea rdx, [rsi + rbp]
    rdx = v2782;

    // 0x18134bd4e: imul rdx, rax
    rdx = v3777;

    // 0x18134bd80: add r14, rsi
    r14 = v3843;

    // 0x18134bd91: mov r11, qword ptr [rbp - 0x88]
    r11 = v3328;

    // 0x18134bd9c: mov rdx, rax
    rdx = v3889;

    // 0x18134bdb0: add rdx, r15
    rdx = v3756;

    // 0x18134bdc0: mov rdx, r15
    rdx = v3756;

    // 0x18134bdd4: or rax, r14
    rax = v3921;

    // 0x18134bde4: imul rdx, qword ptr [rbp - 0x48]
    rdx = t37;

    // 0x18134bdf0: sub rdx, rax
    rdx = v3983;

    // 0x18134bdf7: add rdx, rax
    rdx = v3967;

    // 0x18134be08: mov rax, r15
    rax = v3756;

    // 0x18134be0f: add eax, r10d
    rax = t38;

    // 0x18134be12: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2871;

    // 0x18134be16: lea rdx, [r15 + rsi]
    rdx = v4058;

    // 0x18134be24: and rdx, r10
    rdx = t39;

    // 0x18134be2d: seta r8b
    r8 = t40;

    // 0x18134be31: lea rdx, [r15 + rsi]
    rdx = v4058;

    // 0x18134be35: add rdx, 0xc
    rdx = t41;

    // 0x18134be39: and rdx, r10
    rdx = t42;

    // 0x18134be40: adc r8d, eax
    r8 = t43;

    // 0x18134be43: shl r8, 0x27
    r8 = t44;

    // 0x18134be47: or r8, rdx
    r8 = t45;

    // 0x18134be55: sub rax, r8
    rax = t46;

    // 0x18134be58: imul rax, rcx
    rax = v4149;

    // 0x18134be78: mov eax, edi
    rax = t47;

    // 0x18134be7a: and al, r8b
    rax = t48;

    // 0x18134be7d: lea ecx, [rdi + r8]
    rcx = t49;

    // 0x18134be81: mov edx, ecx
    rdx = t49;

    // 0x18134be83: lea esi, [rax + rax]
    rsi = t50;

    // 0x18134be86: sub cl, sil
    rcx = t51;

    // 0x18134be90: and dl, 0x1f
    rdx = t52;

    // 0x18134be93: shr dil, 5
    rdi = t36;

    // 0x18134be9d: shr al, 4
    rax = t48;

    // 0x18134bea6: and cl, 0x1f
    rcx = t53;

    // 0x18134beab: sbb bl, al
    rbx = t54;

    // 0x18134bead: shl bl, 5
    rbx = t55;

    // 0x18134beb0: or bl, cl
    rbx = t56;

    // 0x18134bebf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3302;

    // 0x18134bec3: mov rdx, rdi
    rdx = v4313;

    // 0x18134bec6: xor rdx, rax
    rdx = t57;

    // 0x18134bec9: imul rdx, rax
    rdx = t58;

    // 0x18134bede: mov r10, rdx
    r10 = v4324;

    // 0x18134bee4: shr r10, cl
    r10 = t59;

    // 0x18134beea: mov r14, r13
    r14 = v3140;

    // 0x18134bef5: mov rsi, rdx
    rsi = v4324;

    // 0x18134befb: shr rsi, cl
    rsi = t60;

    // 0x18134befe: mov ecx, r10d
    rcx = t61;

    // 0x18134bf01: shr rsi, cl
    rsi = t62;

    // 0x18134bf04: xor rsi, rdx
    rsi = t63;

    // 0x18134bf07: imul rsi, rax
    rsi = t64;

    // 0x18134bf0b: mov r11, rsi
    r11 = v4408;

    // 0x18134bf18: mov rsi, rdi
    rsi = v4313;

    // 0x18134bf1b: xor rsi, rdx
    rsi = t65;

    // 0x18134bf1e: imul rsi, rdx
    rsi = t66;

    // 0x18134bf22: mov r10, rsi
    r10 = v4425;

    // 0x18134bf28: shr r10, cl
    r10 = t67;

    // 0x18134bf2b: mov rax, rsi
    rax = v4425;

    // 0x18134bf31: shr rax, cl
    rax = t68;

    // 0x18134bf34: mov ecx, r10d
    rcx = t69;

    // 0x18134bf37: shr rax, cl
    rax = t70;

    // 0x18134bf3a: xor rax, rsi
    rax = t71;

    // 0x18134bf3d: imul rax, rdx
    rax = t72;

    // 0x18134bf4b: mov rsi, rdi
    rsi = v4313;

    // 0x18134bf4e: mov rbx, rdi
    rbx = v4313;

    // 0x18134bf51: xor rsi, rdx
    rsi = t73;

    // 0x18134bf54: imul rsi, rdx
    rsi = t74;

    // 0x18134bf58: mov r10, rsi
    r10 = v4485;

    // 0x18134bf5e: shr r10, cl
    r10 = t75;

    // 0x18134bf61: mov rdi, rsi
    rdi = v4485;

    // 0x18134bf67: shr rdi, cl
    rdi = t76;

    // 0x18134bf6a: mov ecx, r10d
    rcx = t77;

    // 0x18134bf6d: shr rdi, cl
    rdi = t78;

    // 0x18134bf70: xor rdi, rsi
    rdi = t79;

    // 0x18134bf73: imul rdi, rdx
    rdi = t80;

    // 0x18134bf77: xor rdi, rax
    rdi = t81;

    // 0x18134bf84: mov rsi, rbx
    rsi = v4476;

    // 0x18134bf87: xor rsi, rdx
    rsi = t82;

    // 0x18134bf8a: imul rsi, rdx
    rsi = t83;

    // 0x18134bf8e: mov r10, rsi
    r10 = v4550;

    // 0x18134bf94: shr r10, cl
    r10 = t84;

    // 0x18134bfa1: xor r15, rdi
    r15 = t85;

    // 0x18134bfa4: mov rdi, rsi
    rdi = v4550;

    // 0x18134bfaa: shr rdi, cl
    rdi = t86;

    // 0x18134bfad: mov ecx, r10d
    rcx = t87;

    // 0x18134bfb0: shr rdi, cl
    rdi = t88;

    // 0x18134bfb3: xor rdi, rsi
    rdi = t89;

    // 0x18134bfb6: imul rdi, rdx
    rdi = t90;

    // 0x18134bfba: xor rdi, rax
    rdi = t91;

    // 0x18134bfc7: xor rcx, rdi
    rcx = t92;

    // 0x18134bfca: xor r11, rax
    r11 = t93;

    // 0x18134bfde: add rdx, r11
    rdx = t94;

    // 0x18134bfeb: or rcx, r15
    rcx = t95;

    // 0x18134bfee: sete r12b
    r12 = t96;

    // 0x18134bffc: mov rdi, rbx
    rdi = v4476;

    // 0x18134bfff: xor rdi, rsi
    rdi = t97;

    // 0x18134c002: imul rdi, rsi
    rdi = t98;

    // 0x18134c006: mov r10, rdi
    r10 = v4688;

    // 0x18134c00c: shr r10, cl
    r10 = t99;

    // 0x18134c00f: mov r8, rdi
    r8 = v4688;

    // 0x18134c015: shr r8, cl
    r8 = t100;

    // 0x18134c018: mov ecx, r10d
    rcx = t101;

    // 0x18134c01b: shr r8, cl
    r8 = t102;

    // 0x18134c01e: xor r8, rdi
    r8 = t103;

    // 0x18134c021: imul r8, rsi
    r8 = t104;

    // 0x18134c025: xor r8, rax
    r8 = t105;

    // 0x18134c038: sete r11b
    r11 = t106;

    // 0x18134c046: mov r13, qword ptr [rbp - 0x20]
    r13 = v3196;

    // 0x18134c04a: mov rdi, r13
    rdi = v4763;

    // 0x18134c054: mov rax, r14
    rax = v4363;

    // 0x18134c062: mov r10, rdi
    r10 = v4774;

    // 0x18134c076: mov r15, rdi
    r15 = v4774;

    // 0x18134c085: and r11d, r12d
    r11 = t107;

    // 0x18134c099: mov r10, r13
    r10 = v4763;

    // 0x18134c0a3: mov rsi, r10
    rsi = v4875;

    // 0x18134c0ac: mov r12, r10
    r12 = v4875;

    // 0x18134c0ce: mov rdi, r13
    rdi = v4763;

    // 0x18134c0d8: mov r10, rdi
    r10 = v4939;

    // 0x18134c0e8: mov rax, rdi
    rax = v4939;

    // 0x18134c104: mov r10, rcx
    r10 = v4987;

    // 0x18134c12c: imul rdx, r11
    rdx = t108;

    // 0x18134c133: mov rbx, qword ptr [rbp - 8]
    rbx = v2849;

    // 0x18134c147: sub rax, rdx
    rax = t109;

    // 0x18134c14e: mov rcx, r10
    rcx = v4994;

    // 0x18134c162: mov r11, r13
    r11 = v4763;

    // 0x18134c16c: mov r10, r11
    r10 = v5107;

    // 0x18134c175: mov r12, r11
    r12 = v5107;

    // 0x18134c1aa: mov r11, rcx
    r11 = v5194;

    // 0x18134c1b7: mov r12, r13
    r12 = v4763;

    // 0x18134c1c1: mov r10, r12
    r10 = v5209;

    // 0x18134c1ca: mov rdi, r12
    rdi = v5209;

    // 0x18134c1ed: add rax, rdx
    rax = v5045;

    // 0x18134c1f0: sub rdi, rax
    rdi = t110;

    // 0x18134c1fd: add rcx, rdi
    rcx = t111;

    // 0x18134c204: mov r9, rcx
    r9 = v5308;

    // 0x18134c211: mov r10, qword ptr [rbp - 0x18]
    r10 = v2871;

    // 0x18134c215: mov rsi, r10
    rsi = v5316;

    // 0x18134c218: xor rsi, rdx
    rsi = t112;

    // 0x18134c21b: imul rsi, rdx
    rsi = t113;

    // 0x18134c21f: mov r8, rsi
    r8 = v5327;

    // 0x18134c229: shr r8, cl
    r8 = t114;

    // 0x18134c22c: mov rdi, rsi
    rdi = v5327;

    // 0x18134c234: shr rdi, cl
    rdi = t115;

    // 0x18134c237: mov ecx, r8d
    rcx = t116;

    // 0x18134c23a: shr rdi, cl
    rdi = t117;

    // 0x18134c23d: add r9, rax
    r9 = v5282;

    // 0x18134c240: mov r11, r9
    r11 = v5367;

    // 0x18134c243: xor rdi, rsi
    rdi = t118;

    // 0x18134c250: mov rsi, r10
    rsi = v5316;

    // 0x18134c253: xor rsi, rax
    rsi = t119;

    // 0x18134c256: imul rsi, rax
    rsi = t120;

    // 0x18134c25a: mov r8, rsi
    r8 = v5395;

    // 0x18134c260: shr r8, cl
    r8 = t121;

    // 0x18134c263: mov r9, rsi
    r9 = v5395;

    // 0x18134c268: shr r9, cl
    r9 = t122;

    // 0x18134c26b: mov ecx, r8d
    rcx = t123;

    // 0x18134c26e: shr r9, cl
    r9 = t124;

    // 0x18134c271: imul rdi, rdx
    rdi = t125;

    // 0x18134c275: xor r9, rsi
    r9 = t126;

    // 0x18134c278: imul r9, rax
    r9 = t127;

    // 0x18134c27c: xor r9, rdi
    r9 = t128;

    // 0x18134c289: xor rax, r9
    rax = t129;

    // 0x18134c296: mov rsi, r10
    rsi = v5316;

    // 0x18134c299: xor rsi, rdx
    rsi = t130;

    // 0x18134c29c: imul rsi, rdx
    rsi = t131;

    // 0x18134c2a0: mov r8, rsi
    r8 = v5473;

    // 0x18134c2a6: shr r8, cl
    r8 = t132;

    // 0x18134c2a9: mov r9, rsi
    r9 = v5473;

    // 0x18134c2ae: shr r9, cl
    r9 = t133;

    // 0x18134c2b1: mov ecx, r8d
    rcx = t134;

    // 0x18134c2b4: shr r9, cl
    r9 = t135;

    // 0x18134c2b7: xor r9, rsi
    r9 = t136;

    // 0x18134c2ba: imul r9, rdx
    r9 = t137;

    // 0x18134c2be: xor r9, rdi
    r9 = t138;

    // 0x18134c2cb: xor rcx, r9
    rcx = t139;

    // 0x18134c2ce: mov r12, r14
    r12 = v4363;

    // 0x18134c2d4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3386;

    // 0x18134c2e5: sub r8, r11
    r8 = t140;

    // 0x18134c2e8: mov r14, r11
    r14 = v5375;

    // 0x18134c2fd: mov r13, r8
    r13 = v5585;

    // 0x18134c300: or rcx, rax
    rcx = t141;

    // 0x18134c303: sete al
    rax = t142;

    // 0x18134c306: and al, sil
    rax = t143;

    // 0x18134c313: mov rsi, r10
    rsi = v5316;

    // 0x18134c316: xor rsi, rdx
    rsi = t144;

    // 0x18134c319: imul rsi, rdx
    rsi = t145;

    // 0x18134c31d: mov r8, rsi
    r8 = v5618;

    // 0x18134c323: shr r8, cl
    r8 = t146;

    // 0x18134c326: mov r9, rsi
    r9 = v5618;

    // 0x18134c32b: shr r9, cl
    r9 = t147;

    // 0x18134c32e: mov ecx, r8d
    rcx = t148;

    // 0x18134c331: shr r9, cl
    r9 = t149;

    // 0x18134c334: xor r9, rsi
    r9 = t150;

    // 0x18134c337: imul r9, rdx
    r9 = t151;

    // 0x18134c33b: xor r9, rdi
    r9 = t152;

    // 0x18134c34d: sete dl
    rdx = t153;

    // 0x18134c350: mov r11, rdx
    r11 = v5689;

    // 0x18134c35d: mov rcx, r10
    rcx = v5316;

    // 0x18134c360: xor rcx, rdx
    rcx = t154;

    // 0x18134c363: imul rcx, rdx
    rcx = t155;

    // 0x18134c367: mov r8, rcx
    r8 = v5704;

    // 0x18134c36a: mov r9, rcx
    r9 = v5704;

    // 0x18134c370: shr r8, cl
    r8 = t156;

    // 0x18134c37d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3866;

    // 0x18134c381: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4010;

    // 0x18134c38c: mov cl, byte ptr [rbp - 0x40]
    rcx = t157;

    // 0x18134c38f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4157;

    // 0x18134c396: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4129;

    // 0x18134c3a1: mov rsi, r9
    rsi = v5710;

    // 0x18134c3a6: shr rsi, cl
    rsi = t158;

    // 0x18134c3a9: mov ecx, r8d
    rcx = t159;

    // 0x18134c3ac: shr rsi, cl
    rsi = t160;

    // 0x18134c3b5: mov rbx, r11
    rbx = v5771;

    // 0x18134c3bc: xor rsi, r9
    rsi = t161;

    // 0x18134c3bf: imul rsi, rdx
    rsi = t162;

    // 0x18134c3c3: xor rsi, rdi
    rsi = t163;

    // 0x18134c3c6: sub rsi, r14
    rsi = t164;

    // 0x18134c3c9: sub rsi, r13
    rsi = v5809;

    // 0x18134c3cc: mov r10, r13
    r10 = v5589;

    // 0x18134c3f6: mov rdx, r15
    rdx = v5842;

    // 0x18134c3f9: xor rdx, rax
    rdx = v5846;

    // 0x18134c400: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4330;

    // 0x18134c40b: mov r8, rdx
    r8 = v5857;

    // 0x18134c41e: add r14, rsi
    r14 = t165;

    // 0x18134c421: mov rsi, r12
    rsi = v5536;

    // 0x18134c42f: mov rdi, rdx
    rdi = v5857;

    // 0x18134c448: mov r11, r15
    r11 = v5842;

    // 0x18134c44b: xor r11, r9
    r11 = v5933;

    // 0x18134c452: mov r8, r11
    r8 = v5944;

    // 0x18134c462: mov rax, r11
    rax = v5944;

    // 0x18134c471: xor rax, r11
    rax = v5944;

    // 0x18134c485: mov r9, r15
    r9 = v5842;

    // 0x18134c488: xor r9, rdx
    r9 = v6008;

    // 0x18134c48f: mov r8, r9
    r8 = v6019;

    // 0x18134c498: mov r11, r9
    r11 = v6019;

    // 0x18134c4b4: xor r11, r9
    r11 = v6019;

    // 0x18134c4d1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3168;

    // 0x18134c4dc: add r9, qword ptr [rbp - 8]
    r9 = v5375;

    // 0x18134c4ea: sub rdi, r9
    rdi = t166;

    // 0x18134c509: mov r11, r15
    r11 = v5842;

    // 0x18134c50c: xor r11, r10
    r11 = v6151;

    // 0x18134c513: mov r8, r11
    r8 = v6162;

    // 0x18134c51c: mov rbx, r11
    rbx = v6162;

    // 0x18134c52e: xor rbx, r11
    rbx = v6162;

    // 0x18134c556: xor r15, rsi
    r15 = v6241;

    // 0x18134c55d: mov r8, r15
    r8 = v6250;

    // 0x18134c56c: mov rdx, r15
    rdx = v6250;

    // 0x18134c57b: xor rdx, r15
    rdx = v6250;

    // 0x18134c589: mov rax, rdx
    rax = v6305;

    // 0x18134c58c: sub rax, qword ptr [rbp - 8]
    rax = t167;

    // 0x18134c590: sub rax, qword ptr [rbp - 0xc0]
    rax = v6325;

    // 0x18134c597: sub rax, r14
    rax = v6333;

    // 0x18134c59a: sub rax, rdi
    rax = v6341;

    // 0x18134c5a7: add rcx, rax
    rcx = t168;

    // 0x18134c5aa: add r9, qword ptr [rbp - 0x90]
    r9 = t169;

    // 0x18134c5b1: add r9, rdi
    r9 = v6367;

    // 0x18134c5b4: mov r13, r10
    r13 = v6267;

    // 0x18134c5c5: add r9, rax
    r9 = t170;

    // 0x18134c5c8: add r9, rcx
    r9 = v6391;

    // 0x18134c5cb: mov r15, r9
    r15 = v6399;

    // 0x18134c5d2: mov rdx, r10
    rdx = v6267;

    // 0x18134c5d5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6125;

    // 0x18134c5d9: or rdx, rbx
    rdx = v6422;

    // 0x18134c5e6: mov rax, qword ptr [rbp - 0x120]
    rax = v3183;

    // 0x18134c5ed: imul rcx, rax
    rcx = t171;

    // 0x18134c5f5: mov r9, rdx
    r9 = v6424;

    // 0x18134c5fc: add rcx, rax
    rcx = v6433;

    // 0x18134c609: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5536;

    // 0x18134c613: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3209;

    // 0x18134c61a: sub rax, rdi
    rax = t172;

    // 0x18134c627: add rdx, rax
    rdx = t173;

    // 0x18134c62a: mov r8, qword ptr [rbp - 0x80]
    r8 = v5053;

    // 0x18134c63c: imul rax, rdi
    rax = t174;

    // 0x18134c640: sub rax, rdx
    rax = v6503;

    // 0x18134c643: mov r12, qword ptr [rbp - 0x20]
    r12 = v5246;

    // 0x18134c64b: add rax, rdx
    rax = v6497;

    // 0x18134c64e: lea rdx, [rax + rdi]
    rdx = v6475;

    // 0x18134c655: mov rsi, rax
    rsi = v6531;

    // 0x18134c658: sub rsi, rdi
    rsi = t175;

    // 0x18134c65b: add rsi, qword ptr [rbp - 0x108]
    rsi = v6541;

    // 0x18134c662: mov rdi, rax
    rdi = v6531;

    // 0x18134c665: mov r10, qword ptr [rbp - 0x98]
    r10 = v5572;

    // 0x18134c670: add rdx, rdi
    rdx = v6529;

    // 0x18134c673: sub rsi, rdi
    rsi = v6549;

    // 0x18134c676: sub rax, rdi
    rax = v6531;

    // 0x18134c679: mov r11, qword ptr [rbp - 0x10]
    r11 = v5771;

    // 0x18134c681: add rdx, rsi
    rdx = v6565;

    // 0x18134c684: sub rax, rsi
    rax = v6581;

    // 0x18134c68b: add rax, rdx
    rax = v6595;

    // 0x18134c68e: mov rdx, r12
    rdx = v6515;

    // 0x18134c691: or rdx, r8
    rdx = v6495;

    // 0x18134c698: mov r8, qword ptr [rbp - 0x150]
    r8 = v2792;

    // 0x18134c6bf: add rdi, r8
    rdi = v6643;

    // 0x18134c6cc: add rdx, rsi
    rdx = v6669;

    // 0x18134c6d3: mov r9, r10
    r9 = v6559;

    // 0x18134c6d6: add rdi, rdx
    rdi = v6661;

    // 0x18134c6d9: sub rsi, rdx
    rsi = v6657;

    // 0x18134c6dc: mov rdx, rsi
    rdx = v6693;

    // 0x18134c6df: sub rdx, r8
    rdx = t176;

    // 0x18134c6f6: mov r10, qword ptr [rbp - 0x138]
    r10 = v3112;

    // 0x18134c6fd: add r10, rdx
    r10 = t177;

    // 0x18134c700: add r8, rdx
    r8 = t178;

    // 0x18134c707: sub r8, r10
    r8 = v6738;

    // 0x18134c714: add rdx, r8
    rdx = t179;

    // 0x18134c717: add rdi, r10
    rdi = v6685;

    // 0x18134c71a: sub rsi, r10
    rsi = v6693;

    // 0x18134c721: mov r12, rbx
    r12 = v6422;

    // 0x18134c724: add rdi, rdx
    rdi = v6768;

    // 0x18134c727: sub rsi, rdx
    rsi = v6776;

    // 0x18134c72e: add rsi, rdi
    rsi = v6790;

    // 0x18134c731: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5176;

    // 0x18134c752: mov r11, qword ptr [rbp - 0x148]
    r11 = v3248;

    // 0x18134c759: imul rdi, r11
    rdi = t180;

    // 0x18134c75d: mov r8b, byte ptr [rbp - 0x50]
    r8 = t181;

    // 0x18134c76b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x18134c781: mov r15, r10
    r15 = v6857;

    // 0x18134c784: setne al
    rax = t182;

    // 0x18134c787: or al, r8b
    rax = t182;

    // 0x18134c78a: and al, bl
    rax = t182;

    // 0x18134c78c: mov rbx, r9
    rbx = v6683;

    // 0x18134c796: imul rax, r11
    rax = v6835;

    // 0x18134c7a8: imul rcx, rax
    rcx = t183;

    // 0x18134c7ac: add rcx, rdi
    rcx = t184;

    // 0x18134c7af: imul rax, rdx
    rax = t185;

    // 0x18134c7b3: imul rsi, r11
    rsi = t186;

    // 0x18134c7b7: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3472;

    // 0x18134c7c5: add rsi, rax
    rsi = t187;

    // 0x18134c7c8: add rdi, rsi
    rdi = v6971;

    // 0x18134c7cb: movzx edx, byte ptr [rbp - 0x40]
    rdx = t188;

    // 0x18134c7cf: add rdi, rdx
    rdi = t189;

    // 0x18134c7d2: add rsi, qword ptr [rbp - 0x118]
    rsi = t190;

    // 0x18134c7e3: imul rdx, r11
    rdx = t191;

    // 0x18134c7e7: mov r8, qword ptr [rbp - 0x10]
    r8 = v5771;

    // 0x18134c7ef: add rcx, rdi
    rcx = v6946;

    // 0x18134c7f2: sub rsi, rdi
    rsi = v6999;

    // 0x18134c7f5: sub rax, rdi
    rax = v6954;

    // 0x18134c7f8: add rax, rdx
    rax = t192;

    // 0x18134c7fb: mov r10, r12
    r10 = v6788;

    // 0x18134c802: add rcx, rsi
    rcx = v7019;

    // 0x18134c805: sub rax, rsi
    rax = v7043;

    // 0x18134c80c: add rax, rcx
    rax = v7057;

    // 0x18134c820: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3261;

    // 0x18134c824: imul rax, rcx
    rax = t193;

    // 0x18134c830: add rax, rcx
    rax = v7098;

    // 0x18134c83a: mov rax, qword ptr [rbp - 0x48]
    rax = v3274;

    // 0x18134c848: imul rcx, rax
    rcx = t194;

    // 0x18134c851: add rcx, rax
    rcx = v7138;

    // 0x18134c85b: mov r12, qword ptr [rbp - 0x80]
    r12 = v5053;

    // 0x18134c85f: mov rdx, r12
    rdx = v7169;

    // 0x18134c862: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3289;

    // 0x18134c886: add rax, rdi
    rax = v7173;

    // 0x18134c893: imul rdx, rdi
    rdx = t195;

    // 0x18134c897: add rdx, rcx
    rdx = v7201;

    // 0x18134c89a: mov r9, qword ptr [rbp - 0x20]
    r9 = v5246;

    // 0x18134c8a2: add rax, rdx
    rax = v7191;

    // 0x18134c8a5: sub rcx, rdx
    rcx = v7187;

    // 0x18134c8b2: imul rdx, rdi
    rdx = t196;

    // 0x18134c8c0: imul rsi, rdi
    rsi = t197;

    // 0x18134c8c4: mov rdi, rcx
    rdi = v7227;

    // 0x18134c8cb: add rdx, rcx
    rdx = v7237;

    // 0x18134c8ce: add rsi, rcx
    rsi = v7243;

    // 0x18134c8d1: sub rdx, rdi
    rdx = v7253;

    // 0x18134c8dc: add rax, r8
    rax = v7219;

    // 0x18134c8df: sub rcx, r8
    rcx = v7227;

    // 0x18134c8e2: sub rsi, rdi
    rsi = v7261;

    // 0x18134c8e5: sub rsi, rdx
    rsi = v7299;

    // 0x18134c8ec: add rax, rcx
    rax = v7283;

    // 0x18134c8ef: sub rsi, rcx
    rsi = v7307;

    // 0x18134c8f6: add rsi, rax
    rsi = v7319;

    // 0x18134c900: mov rax, r12
    rax = v7169;

    // 0x18134c903: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3302;

    // 0x18134c919: add rsi, rdx
    rsi = v7360;

    // 0x18134c926: imul rcx, rdx
    rcx = t198;

    // 0x18134c938: add rcx, r15
    rcx = v7382;

    // 0x18134c93f: mov r8, r9
    r8 = v7213;

    // 0x18134c942: add rsi, rcx
    rsi = v7372;

    // 0x18134c949: sub r15, rcx
    r15 = v7388;

    // 0x18134c94c: mov rcx, r14
    rcx = v6466;

    // 0x18134c955: mov rax, qword ptr [rbp - 0xb0]
    rax = v4174;

    // 0x18134c976: add r13, qword ptr [rbp - 0x130]
    r13 = t199;

    // 0x18134c97d: mov r14, qword ptr [rbp - 0x90]
    r14 = v3170;

    // 0x18134c984: sub r14, qword ptr [rbp - 0xb8]
    r14 = v7475;

    // 0x18134c98b: add r13, r14
    r13 = t200;

    // 0x18134c98e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4846;

    // 0x18134c995: imul r13, rax
    r13 = t201;

    // 0x18134c999: sub r14, r13
    r14 = t202;

    // 0x18134c9a6: add r10, r14
    r10 = t203;

    // 0x18134c9ad: mov rsi, r12
    rsi = v7169;

    // 0x18134c9b0: mov rcx, r14
    rcx = v7499;

    // 0x18134c9b3: sub rcx, r10
    rcx = v7523;

    // 0x18134c9c0: add rdx, rcx
    rdx = t204;

    // 0x18134c9c3: mov r9, rdx
    r9 = v7535;

    // 0x18134c9c6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3328;

    // 0x18134c9cd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6625;

    // 0x18134c9e7: mov rbx, r11
    rbx = v7566;

    // 0x18134c9ea: sub rbx, rcx
    rbx = v7570;

    // 0x18134c9ed: mov rdx, rcx
    rdx = v7545;

    // 0x18134c9f0: add rdi, rbx
    rdi = v7572;

    // 0x18134c9f3: mov r12, qword ptr [rbp - 0x98]
    r12 = v5572;

    // 0x18134ca14: imul rdi, rax
    rdi = t205;

    // 0x18134ca22: add rax, rdi
    rax = t206;

    // 0x18134ca2d: sub rdi, rax
    rdi = v7624;

    // 0x18134ca3a: add rax, rdi
    rax = t207;

    // 0x18134ca45: sub rdi, rax
    rdi = v7653;

    // 0x18134ca52: add rax, rdi
    rax = t208;

    // 0x18134ca55: add rax, 0x3d47d
    rax = t209;

    // 0x18134ca63: mov r8, qword ptr [rbp - 0x10]
    r8 = v5771;

    // 0x18134ca67: or r12, r8
    r12 = v7727;

    // 0x18134ca6a: mov r9, qword ptr [rbp - 8]
    r9 = v6424;

    // 0x18134ca6e: or r12, r9
    r12 = v7736;

    // 0x18134ca75: add r15, qword ptr [rbp - 0x40]
    r15 = v7406;

    // 0x18134ca79: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2673;

    // 0x18134ca91: mov r15, qword ptr [rbp - 0x158]
    r15 = v3315;

    // 0x18134ca98: imul rcx, r15
    rcx = t210;

    // 0x18134caa1: add rcx, r15
    rcx = v7772;

    // 0x18134caba: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3054;

    // 0x18134cac1: xor ecx, dword ptr [rbp - 0x170]
    rcx = t211;

    // 0x18134cac7: xor cl, 0x2d
    rcx = t212;

    // 0x18134caca: add cl, 0x97
    rcx = t213;

    // 0x18134cacd: mov rax, qword ptr [rbp - 0xb0]
    rax = v4174;

    // 0x18134cad6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7592;

    // 0x18134cada: sub rbx, rcx
    rbx = v7572;

    // 0x18134cadd: add rbx, rax
    rbx = v7834;

    // 0x18134caee: sub r11, rcx
    r11 = v7566;

    // 0x18134caf1: add r11, rax
    r11 = v7861;

    // 0x18134caf8: sub r11, rbx
    r11 = v7873;

    // 0x18134caff: add r15, rdx
    r15 = v7580;

    // 0x18134cb02: add r15, rcx
    r15 = v7841;

    // 0x18134cb05: add r15, rbx
    r15 = v7881;

    // 0x18134cb08: add r15, r11
    r15 = v7893;

    // 0x18134cb12: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5053;

    // 0x18134cb16: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3341;

    // 0x18134cb2f: add rdx, rbx
    rdx = v7942;

    // 0x18134cb4e: add r11, rbx
    r11 = v7970;

    // 0x18134cb56: add rdx, r11
    rdx = v7982;

    // 0x18134cb59: sub rbx, r11
    rbx = v7970;

    // 0x18134cb60: add rbx, rdx
    rbx = v7986;

    // 0x18134cb6a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3356;

    // 0x18134cb71: add rcx, r13
    rcx = v7495;

    // 0x18134cb74: add r14, qword ptr [rbp - 0x68]
    r14 = t214;

    // 0x18134cb78: add rcx, r10
    rcx = v8027;

    // 0x18134cb7b: sub r14, r10
    r14 = v8035;

    // 0x18134cb7e: mov rax, qword ptr [rbp - 0x38]
    rax = v7607;

    // 0x18134cb82: add rcx, rax
    rcx = v8043;

    // 0x18134cb85: sub r14, rax
    r14 = v8051;

    // 0x18134cb92: add rax, r14
    rax = t215;

    // 0x18134cb95: mov r8, qword ptr [rbp - 0x28]
    r8 = v6383;

    // 0x18134cb9d: add rax, rcx
    rax = v8061;

    // 0x18134cbb7: mov rax, qword ptr [rbp - 0x178]
    rax = v3235;

    // 0x18134cbc5: mov r11, qword ptr [rbp - 0x180]
    r11 = v3222;

    // 0x18134cbcc: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3170;

    // 0x18134cbea: mov r12, rsi
    r12 = v7757;

    // 0x18134cbf7: imul rax, qword ptr [rbp - 0xa8]
    rax = t216;

    // 0x18134cbff: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7712;

    // 0x18134cc03: sub rdi, rsi
    rdi = v7686;

    // 0x18134cc10: add rcx, rdi
    rcx = t217;

    // 0x18134cc18: sub rdi, rcx
    rdi = v8197;

    // 0x18134cc25: add rdx, rdi
    rdx = t218;

    // 0x18134cc28: imul rdx, qword ptr [rbp - 0x30]
    rdx = 0x0;

    // 0x18134cc2d: sub rdi, rdx
    rdi = v8219;

    // 0x18134cc3a: add r10, rdi
    r10 = t219;

    // 0x18134cc3d: imul r10, r8
    r10 = 0x0;

    // 0x18134cc41: add rax, r11
    rax = t220;

    // 0x18134cc44: add rax, qword ptr [rbp - 0x50]
    rax = v8263;

    // 0x18134cc48: add rax, qword ptr [rbp - 0x48]
    rax = v8271;

    // 0x18134cc4c: add rax, rsi
    rax = v8279;

    // 0x18134cc4f: add rax, rcx
    rax = v8287;

    // 0x18134cc52: add rax, rdx
    rax = v8295;

    // 0x18134cc55: add rax, r10
    rax = v8303;

    // 0x18134cc62: add rcx, rax
    rcx = t221;

    // 0x18134cc65: add rcx, qword ptr [rbp - 0x60]
    rcx = t222;

    // 0x18134cc70: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803b51d7: mov rbp, qword ptr [r12 + 0x1b8]
    rbp = v8168;

    // 0x1803b51df: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t223;

    // 0x1803b51e8: movups xmm1, xmmword ptr [r12 + 0x1a8]
    zmm1 = 0x0;

    // 0x18039a359: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x18039a35e;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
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
    *(uint8_t*)0x7fff001fee7f = t231;
    *(uint8_t*)0x7fff001fee7e = t232;
    *(uint8_t*)0x7fff001fee7d = t233;
    *(uint8_t*)0x7fff001fee7c = t234;
    *(uint8_t*)0x7fff001fee7b = t235;
    *(uint8_t*)0x7fff001fee7a = t236;
    *(uint8_t*)0x7fff001fee79 = t237;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001feebf = t245;
    *(uint8_t*)0x7fff001feebe = t246;
    *(uint8_t*)0x7fff001feebd = t247;
    *(uint8_t*)0x7fff001feebc = t248;
    *(uint8_t*)0x7fff001feebb = t249;
    *(uint8_t*)0x7fff001feeba = t250;
    *(uint8_t*)0x7fff001feeb9 = t251;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t252;
    *(uint8_t*)0x7fff001feec6 = t253;
    *(uint8_t*)0x7fff001feec5 = t254;
    *(uint8_t*)0x7fff001feec4 = t255;
    *(uint8_t*)0x7fff001feec3 = t256;
    *(uint8_t*)0x7fff001feec2 = t257;
    *(uint8_t*)0x7fff001feec1 = t258;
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
    *(uint8_t*)0x7fff001feee7 = t259;
    *(uint8_t*)0x7fff001feee6 = t260;
    *(uint8_t*)0x7fff001feee5 = t261;
    *(uint8_t*)0x7fff001feee4 = t262;
    *(uint8_t*)0x7fff001feee3 = t263;
    *(uint8_t*)0x7fff001feee2 = t264;
    *(uint8_t*)0x7fff001feee1 = t265;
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
    *(uint8_t*)0x7fff001feeff = t266;
    *(uint8_t*)0x7fff001feefe = t267;
    *(uint8_t*)0x7fff001feefd = t268;
    *(uint8_t*)0x7fff001feefc = t269;
    *(uint8_t*)0x7fff001feefb = t270;
    *(uint8_t*)0x7fff001feefa = t271;
    *(uint8_t*)0x7fff001feef9 = t272;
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
    *(uint8_t*)0x7fff001fef0f = t273;
    *(uint8_t*)0x7fff001fef0e = t274;
    *(uint8_t*)0x7fff001fef0d = t275;
    *(uint8_t*)0x7fff001fef0c = t276;
    *(uint8_t*)0x7fff001fef0b = t277;
    *(uint8_t*)0x7fff001fef0a = t278;
    *(uint8_t*)0x7fff001fef09 = t279;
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
    *(uint8_t*)0x7fff001fef37 = t280;
    *(uint8_t*)0x7fff001fef36 = t281;
    *(uint8_t*)0x7fff001fef35 = t282;
    *(uint8_t*)0x7fff001fef34 = t283;
    *(uint8_t*)0x7fff001fef33 = t284;
    *(uint8_t*)0x7fff001fef32 = t285;
    *(uint8_t*)0x7fff001fef31 = t286;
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
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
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
    *(uint8_t*)0x7fff001fef7f = t294;
    *(uint8_t*)0x7fff001fef7e = t295;
    *(uint8_t*)0x7fff001fef7d = t296;
    *(uint8_t*)0x7fff001fef7c = t297;
    *(uint8_t*)0x7fff001fef7b = t298;
    *(uint8_t*)0x7fff001fef7a = t299;
    *(uint8_t*)0x7fff001fef79 = t300;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t301;
    *(uint8_t*)0x7fff001fefbe = t302;
    *(uint8_t*)0x7fff001fefbd = t303;
    *(uint8_t*)0x7fff001fefbc = t304;
    *(uint8_t*)0x7fff001fefbb = t305;
    *(uint8_t*)0x7fff001fefba = t306;
    *(uint8_t*)0x7fff001fefb9 = t307;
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

    // 0x18039a368: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18150b3af: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18150b3c0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18134b9bc: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18134b9cc: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t308;
    *(uint8_t*)0x7fff001fece6 = t309;
    *(uint8_t*)0x7fff001fece5 = t310;
    *(uint8_t*)0x7fff001fece4 = t311;
    *(uint8_t*)0x7fff001fece3 = t312;
    *(uint8_t*)0x7fff001fece2 = t313;
    *(uint8_t*)0x7fff001fece1 = t314;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x18134b9f2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfd4507a7c8c14639;

    // 0x18134ba05: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfd4507a7c8c1463a;

    // 0x18134ba6c: mov ecx, eax
    *(bytes<0>*)<sym> = t315;

    // 0x18134baa9: mov ecx, edi
    *(bytes<0>*)<sym> = t316;

    // 0x18134bab5: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t317;
    *(uint8_t*)0x7fff001fecc6 = t318;
    *(uint8_t*)0x7fff001fecc5 = t319;
    *(uint8_t*)0x7fff001fecc4 = t320;
    *(uint8_t*)0x7fff001fecc3 = t321;
    *(uint8_t*)0x7fff001fecc2 = t322;
    *(uint8_t*)0x7fff001fecc1 = t323;
    *(uint64_t*)0x7fff001fecc0 = v3032;

    // 0x18134bac3: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t324;
    *(uint8_t*)0x7fff001fecce = t325;
    *(uint8_t*)0x7fff001feccd = t326;
    *(uint8_t*)0x7fff001feccc = t327;
    *(uint8_t*)0x7fff001feccb = t328;
    *(uint8_t*)0x7fff001fecca = t329;
    *(uint8_t*)0x7fff001fecc9 = t330;
    *(uint64_t*)0x7fff001fecc8 = v3054;

    // 0x18134baee: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2849;

    // 0x18134bafa: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t331;
    *(uint8_t*)0x7fff001fecfe = t332;
    *(uint8_t*)0x7fff001fecfd = t333;
    *(uint8_t*)0x7fff001fecfc = t334;
    *(uint8_t*)0x7fff001fecfb = t335;
    *(uint8_t*)0x7fff001fecfa = t336;
    *(uint8_t*)0x7fff001fecf9 = t337;
    *(uint64_t*)0x7fff001fecf8 = v3112;

    // 0x18134bb20: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x42f4386689304812;

    // 0x18134bb2d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x87;
    *(uint8_t*)0x7fff001feda6 = 0xe9;
    *(uint8_t*)0x7fff001feda5 = 0xdd;
    *(uint8_t*)0x7fff001feda4 = 0xc;
    *(uint8_t*)0x7fff001feda3 = 0x45;
    *(uint8_t*)0x7fff001feda2 = 0x95;
    *(uint8_t*)0x7fff001feda1 = 0x39;
    *(uint64_t*)0x7fff001feda0 = v3170;

    // 0x18134bb39: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t338;
    *(uint8_t*)0x7fff001fed16 = t339;
    *(uint8_t*)0x7fff001fed15 = t340;
    *(uint8_t*)0x7fff001fed14 = t341;
    *(uint8_t*)0x7fff001fed13 = t342;
    *(uint8_t*)0x7fff001fed12 = t343;
    *(uint8_t*)0x7fff001fed11 = t344;
    *(uint64_t*)0x7fff001fed10 = v3183;

    // 0x18134bb45: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3196;

    // 0x18134bb4e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t345;
    *(uint8_t*)0x7fff001fed0e = t346;
    *(uint8_t*)0x7fff001fed0d = t347;
    *(uint8_t*)0x7fff001fed0c = t348;
    *(uint8_t*)0x7fff001fed0b = t349;
    *(uint8_t*)0x7fff001fed0a = t350;
    *(uint8_t*)0x7fff001fed09 = t351;
    *(uint64_t*)0x7fff001fed08 = v3209;

    // 0x18134bb5a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v3222;

    // 0x18134bb66: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3235;

    // 0x18134bb75: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t352;
    *(uint8_t*)0x7fff001fecee = t353;
    *(uint8_t*)0x7fff001feced = t354;
    *(uint8_t*)0x7fff001fecec = t355;
    *(uint8_t*)0x7fff001feceb = t356;
    *(uint8_t*)0x7fff001fecea = t357;
    *(uint8_t*)0x7fff001fece9 = t358;
    *(uint64_t*)0x7fff001fece8 = v3248;

    // 0x18134bb84: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t359;
    *(uint8_t*)0x7fff001fedc6 = t360;
    *(uint8_t*)0x7fff001fedc5 = t361;
    *(uint8_t*)0x7fff001fedc4 = t362;
    *(uint8_t*)0x7fff001fedc3 = t363;
    *(uint8_t*)0x7fff001fedc2 = t364;
    *(uint8_t*)0x7fff001fedc1 = t365;
    *(uint64_t*)0x7fff001fedc0 = v3261;

    // 0x18134bb90: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t366;
    *(uint8_t*)0x7fff001fedee = t367;
    *(uint8_t*)0x7fff001feded = t368;
    *(uint8_t*)0x7fff001fedec = t369;
    *(uint8_t*)0x7fff001fedeb = t370;
    *(uint8_t*)0x7fff001fedea = t371;
    *(uint8_t*)0x7fff001fede9 = t372;
    *(uint64_t*)0x7fff001fede8 = v3274;

    // 0x18134bba4: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t373;
    *(uint8_t*)0x7fff001fedbe = t374;
    *(uint8_t*)0x7fff001fedbd = t375;
    *(uint8_t*)0x7fff001fedbc = t376;
    *(uint8_t*)0x7fff001fedbb = t377;
    *(uint8_t*)0x7fff001fedba = t378;
    *(uint8_t*)0x7fff001fedb9 = t379;
    *(uint64_t*)0x7fff001fedb8 = v3289;

    // 0x18134bbb0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t380;
    *(uint8_t*)0x7fff001fedfe = t381;
    *(uint8_t*)0x7fff001fedfd = t382;
    *(uint8_t*)0x7fff001fedfc = t383;
    *(uint8_t*)0x7fff001fedfb = t384;
    *(uint8_t*)0x7fff001fedfa = t385;
    *(uint8_t*)0x7fff001fedf9 = t386;
    *(uint64_t*)0x7fff001fedf8 = v3302;

    // 0x18134bbbc: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t387;
    *(uint8_t*)0x7fff001fecde = t388;
    *(uint8_t*)0x7fff001fecdd = t389;
    *(uint8_t*)0x7fff001fecdc = t390;
    *(uint8_t*)0x7fff001fecdb = t391;
    *(uint8_t*)0x7fff001fecda = t392;
    *(uint8_t*)0x7fff001fecd9 = t393;
    *(uint64_t*)0x7fff001fecd8 = v3315;

    // 0x18134bbcb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3328;

    // 0x18134bbda: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3341;

    // 0x18134bbee: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3356;

    // 0x18134bc01: cmp r14, rax
    *(bytes<0>*)<sym> = 0x66991a8db0f6c748;

    // 0x18134bc07: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3386;

    // 0x18134bc15: cmp r14, rax
    *(bytes<0>*)<sym> = 0x66991a8db0f6c747;

    // 0x18134bc52: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3472;

    // 0x18134bc7e: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t394;
    *(uint8_t*)0x7fff001fee1e = t395;
    *(uint8_t*)0x7fff001fee1d = t396;
    *(uint8_t*)0x7fff001fee1c = t397;
    *(uint8_t*)0x7fff001fee1b = t398;
    *(uint8_t*)0x7fff001fee1a = t399;
    *(uint8_t*)0x7fff001fee19 = t400;
    *(uint64_t*)0x7fff001fee18 = v2871;

    // 0x18134bc90: add r14d, r10d
    *(bytes<0>*)<sym> = t401;

    // 0x18134bc96: cmp rdx, rsi
    *(bytes<0>*)<sym> = t402;

    // 0x18134bc9d: cmp rdi, rsi
    *(bytes<0>*)<sym> = t403;

    // 0x18134bca0: adc r15d, r14d
    *(bytes<0>*)<sym> = t404;

    // 0x18134bcc9: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v3287;

    // 0x18134bd7c: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3168;

    // 0x18134bd83: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3866;

    // 0x18134bdcb: cmp r14, rsi
    *(bytes<0>*)<sym> = v3921;

    // 0x18134bde9: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t405;
    *(uint8_t*)0x7fff001fed1e = t406;
    *(uint8_t*)0x7fff001fed1d = t407;
    *(uint8_t*)0x7fff001fed1c = t408;
    *(uint8_t*)0x7fff001fed1b = t409;
    *(uint8_t*)0x7fff001fed1a = t410;
    *(uint8_t*)0x7fff001fed19 = t411;
    *(uint64_t*)0x7fff001fed18 = v3983;

    // 0x18134bdfa: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4010;

    // 0x18134be01: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3756;

    // 0x18134be0f: add eax, r10d
    *(bytes<0>*)<sym> = t401;

    // 0x18134be2a: cmp r9, rdx
    *(bytes<0>*)<sym> = t412;

    // 0x18134be3c: cmp rdx, 0xc
    *(bytes<0>*)<sym> = t413;

    // 0x18134be40: adc r8d, eax
    *(bytes<0>*)<sym> = t414;

    // 0x18134be4a: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t415;
    *(uint8_t*)0x7fff001fed66 = t416;
    *(uint8_t*)0x7fff001fed65 = t417;
    *(uint8_t*)0x7fff001fed64 = t418;
    *(uint8_t*)0x7fff001fed63 = t419;
    *(uint8_t*)0x7fff001fed62 = t420;
    *(uint8_t*)0x7fff001fed61 = t421;
    *(uint64_t*)0x7fff001fed60 = v4129;

    // 0x18134be5c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t422;
    *(uint8_t*)0x7fff001fed56 = t423;
    *(uint8_t*)0x7fff001fed55 = t424;
    *(uint8_t*)0x7fff001fed54 = t425;
    *(uint8_t*)0x7fff001fed53 = t426;
    *(uint8_t*)0x7fff001fed52 = t427;
    *(uint8_t*)0x7fff001fed51 = t428;
    *(uint64_t*)0x7fff001fed50 = v4157;

    // 0x18134be71: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4174;

    // 0x18134be78: mov eax, edi
    *(bytes<0>*)<sym> = t429;

    // 0x18134be7d: lea ecx, [rdi + r8]
    *(bytes<0>*)<sym> = t429;

    // 0x18134be83: lea esi, [rax + rax]
    *(bytes<0>*)<sym> = t430;

    // 0x18134bea0: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18134bea9: cmp dl, cl
    *(bytes<0>*)<sym> = t431;

    // 0x18134bed3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xb7;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0x68;
    *(uint64_t*)0x7fff001fed58 = v4330;

    // 0x18134befe: mov ecx, r10d
    *(bytes<0>*)<sym> = t432;

    // 0x18134bf34: mov ecx, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x18134bf6a: mov ecx, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x18134bfad: mov ecx, r10d
    *(bytes<0>*)<sym> = t435;

    // 0x18134bfcd: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t436;
    *(uint8_t*)0x7fff001fed06 = t437;
    *(uint8_t*)0x7fff001fed05 = t438;
    *(uint8_t*)0x7fff001fed04 = t439;
    *(uint8_t*)0x7fff001fed03 = t440;
    *(uint8_t*)0x7fff001fed02 = t441;
    *(uint8_t*)0x7fff001fed01 = t442;
    *(uint64_t*)0x7fff001fed00 = v4622;

    // 0x18134bfe1: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x18134c018: mov ecx, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x18134c035: cmp r8, rax
    *(bytes<0>*)<sym> = t444;

    // 0x18134c085: and r11d, r12d
    *(bytes<0>*)<sym> = t445;

    // 0x18134c088: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t446;
    *(uint8_t*)0x7fff001fed8e = t447;
    *(uint8_t*)0x7fff001fed8d = t448;
    *(uint8_t*)0x7fff001fed8c = t449;
    *(uint8_t*)0x7fff001fed8b = t450;
    *(uint8_t*)0x7fff001fed8a = t451;
    *(uint8_t*)0x7fff001fed89 = t452;
    *(uint64_t*)0x7fff001fed88 = v4846;

    // 0x18134c107: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x39;
    *(uint8_t*)0x7fff001fed3e = 0x46;
    *(uint8_t*)0x7fff001fed3d = 0x1e;
    *(uint8_t*)0x7fff001fed3c = 0xac;
    *(uint8_t*)0x7fff001fed3b = 0x48;
    *(uint8_t*)0x7fff001fed3a = 0x26;
    *(uint8_t*)0x7fff001fed39 = 0x15;
    *(uint64_t*)0x7fff001fed38 = v4987;

    // 0x18134c125: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xb5;
    *(uint8_t*)0x7fff001fed36 = 0x6c;
    *(uint8_t*)0x7fff001fed35 = 0xa5;
    *(uint8_t*)0x7fff001fed34 = 0xeb;
    *(uint8_t*)0x7fff001fed33 = 0x20;
    *(uint8_t*)0x7fff001fed32 = 0xf5;
    *(uint8_t*)0x7fff001fed31 = 0x65;
    *(uint64_t*)0x7fff001fed30 = v5027;

    // 0x18134c139: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5053;

    // 0x18134c1a0: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x3f;
    *(uint8_t*)0x7fff001fed4e = 0x2f;
    *(uint8_t*)0x7fff001fed4d = 0x9;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0xc8;
    *(uint8_t*)0x7fff001fed4a = 0x8e;
    *(uint8_t*)0x7fff001fed49 = 0x52;
    *(uint64_t*)0x7fff001fed48 = v5176;

    // 0x18134c1df: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5246;

    // 0x18134c237: mov ecx, r8d
    *(bytes<0>*)<sym> = t453;

    // 0x18134c26b: mov ecx, r8d
    *(bytes<0>*)<sym> = t454;

    // 0x18134c2b1: mov ecx, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x18134c2eb: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t456;
    *(uint8_t*)0x7fff001fee2e = t457;
    *(uint8_t*)0x7fff001fee2d = t458;
    *(uint8_t*)0x7fff001fee2c = t459;
    *(uint8_t*)0x7fff001fee2b = t460;
    *(uint8_t*)0x7fff001fee2a = t461;
    *(uint8_t*)0x7fff001fee29 = t462;
    *(uint64_t*)0x7fff001fee28 = v5375;

    // 0x18134c2f2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5572;

    // 0x18134c32e: mov ecx, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x18134c34a: cmp r9, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x18134c388: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5725;

    // 0x18134c3a9: mov ecx, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x18134c3b8: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5771;

    // 0x18134c3cf: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5589;

    // 0x18134c424: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x39;
    *(uint8_t*)0x7fff001fed6e = 0x4d;
    *(uint8_t*)0x7fff001fed6d = 0x7a;
    *(uint8_t*)0x7fff001fed6c = 0xea;
    *(uint8_t*)0x7fff001fed6b = 0xb7;
    *(uint8_t*)0x7fff001fed6a = 0x90;
    *(uint8_t*)0x7fff001fed69 = 0x68;
    *(uint64_t*)0x7fff001fed68 = v5536;

    // 0x18134c4f1: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6125;

    // 0x18134c545: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfc88057a0f005985;

    // 0x18134c585: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x57;
    *(uint8_t*)0x7fff001fedce = 0xfe;
    *(uint8_t*)0x7fff001fedcd = 0xb9;
    *(uint8_t*)0x7fff001fedcc = 0x9f;
    *(uint8_t*)0x7fff001fedcb = 0xfc;
    *(uint8_t*)0x7fff001fedca = 0xbf;
    *(uint8_t*)0x7fff001fedc9 = 0x8e;
    *(uint64_t*)0x7fff001fedc8 = v6305;

    // 0x18134c5ce: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t466;
    *(uint8_t*)0x7fff001fedd6 = t467;
    *(uint8_t*)0x7fff001fedd5 = t468;
    *(uint8_t*)0x7fff001fedd4 = t469;
    *(uint8_t*)0x7fff001fedd3 = t470;
    *(uint8_t*)0x7fff001fedd2 = t471;
    *(uint8_t*)0x7fff001fedd1 = t472;
    *(uint64_t*)0x7fff001fedd0 = v6399;

    // 0x18134c5f8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6424;

    // 0x18134c694: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6625;

    // 0x18134c772: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t473;
    *(uint8_t*)0x7fff001fee46 = t474;
    *(uint8_t*)0x7fff001fee45 = t475;
    *(uint8_t*)0x7fff001fee44 = t476;
    *(uint8_t*)0x7fff001fee43 = t477;
    *(uint8_t*)0x7fff001fee42 = t478;
    *(uint8_t*)0x7fff001fee41 = t479;
    *(uint64_t*)0x7fff001fee40 = v6407;

    // 0x18134c775: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v6456;

    // 0x18134c779: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t487;
    *(uint8_t*)0x7fff001fee7e = t488;
    *(uint8_t*)0x7fff001fee7d = t489;
    *(uint8_t*)0x7fff001fee7c = t490;
    *(uint8_t*)0x7fff001fee7b = t491;
    *(uint8_t*)0x7fff001fee7a = t492;
    *(uint8_t*)0x7fff001fee79 = t493;
    *(uint64_t*)0x7fff001fee78 = v6615;

    // 0x18134c77d: mov qword ptr [r10 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t494;
    *(uint8_t*)0x7fff001feebe = t495;
    *(uint8_t*)0x7fff001feebd = t496;
    *(uint8_t*)0x7fff001feebc = t497;
    *(uint8_t*)0x7fff001feebb = t498;
    *(uint8_t*)0x7fff001feeba = t499;
    *(uint8_t*)0x7fff001feeb9 = t500;
    *(uint64_t*)0x7fff001feeb8 = v6810;

    // 0x18134c7cb: movzx edx, byte ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x18134c80f: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t503;
    *(uint8_t*)0x7fff001feec6 = t504;
    *(uint8_t*)0x7fff001feec5 = t505;
    *(uint8_t*)0x7fff001feec4 = t506;
    *(uint8_t*)0x7fff001feec3 = t507;
    *(uint8_t*)0x7fff001feec2 = t508;
    *(uint8_t*)0x7fff001feec1 = t509;
    *(uint64_t*)0x7fff001feec0 = v7077;

    // 0x18134c82c: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6383;

    // 0x18134c833: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t510;
    *(uint8_t*)0x7fff001feee6 = t511;
    *(uint8_t*)0x7fff001feee5 = t512;
    *(uint8_t*)0x7fff001feee4 = t513;
    *(uint8_t*)0x7fff001feee3 = t514;
    *(uint8_t*)0x7fff001feee2 = t515;
    *(uint8_t*)0x7fff001feee1 = t516;
    *(uint64_t*)0x7fff001feee0 = v7119;

    // 0x18134c854: mov qword ptr [r15 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t517;
    *(uint8_t*)0x7fff001feefe = t518;
    *(uint8_t*)0x7fff001feefd = t519;
    *(uint8_t*)0x7fff001feefc = t520;
    *(uint8_t*)0x7fff001feefb = t521;
    *(uint8_t*)0x7fff001feefa = t522;
    *(uint8_t*)0x7fff001feef9 = t523;
    *(uint64_t*)0x7fff001feef8 = v7150;

    // 0x18134c8f9: mov qword ptr [r15 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t524;
    *(uint8_t*)0x7fff001fef0e = t525;
    *(uint8_t*)0x7fff001fef0d = t526;
    *(uint8_t*)0x7fff001fef0c = t527;
    *(uint8_t*)0x7fff001fef0b = t528;
    *(uint8_t*)0x7fff001fef0a = t529;
    *(uint8_t*)0x7fff001fef09 = t530;
    *(uint64_t*)0x7fff001fef08 = v7339;

    // 0x18134c945: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t531;
    *(uint8_t*)0x7fff001fedf6 = t532;
    *(uint8_t*)0x7fff001fedf5 = t533;
    *(uint8_t*)0x7fff001fedf4 = t534;
    *(uint8_t*)0x7fff001fedf3 = t535;
    *(uint8_t*)0x7fff001fedf2 = t536;
    *(uint8_t*)0x7fff001fedf1 = t537;
    *(uint64_t*)0x7fff001fedf0 = v7406;

    // 0x18134c9d5: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7549;

    // 0x18134c9fe: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7592;

    // 0x18134ca06: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7607;

    // 0x18134ca29: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7638;

    // 0x18134ca41: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7671;

    // 0x18134ca5f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7712;

    // 0x18134ca80: mov qword ptr [rsi + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t538;
    *(uint8_t*)0x7fff001fef66 = t539;
    *(uint8_t*)0x7fff001fef65 = t540;
    *(uint8_t*)0x7fff001fef64 = t541;
    *(uint8_t*)0x7fff001fef63 = t542;
    *(uint8_t*)0x7fff001fef62 = t543;
    *(uint8_t*)0x7fff001fef61 = t544;
    *(uint64_t*)0x7fff001fef60 = v7749;

    // 0x18134caa4: mov qword ptr [rsi + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t545;
    *(uint8_t*)0x7fff001fef7e = t546;
    *(uint8_t*)0x7fff001fef7d = t547;
    *(uint8_t*)0x7fff001fef7c = t548;
    *(uint8_t*)0x7fff001fef7b = t549;
    *(uint8_t*)0x7fff001fef7a = t550;
    *(uint8_t*)0x7fff001fef79 = t551;
    *(uint64_t*)0x7fff001fef78 = v7782;

    // 0x18134cac1: xor ecx, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = t552;

    // 0x18134cb0b: mov qword ptr [rsi + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7921;

    // 0x18134cb63: mov qword ptr [rsi + 0x190], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8006;

    // 0x18134cba0: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t553;
    *(uint8_t*)0x7fff001fefde = t554;
    *(uint8_t*)0x7fff001fefdd = t555;
    *(uint8_t*)0x7fff001fefdc = t556;
    *(uint8_t*)0x7fff001fefdb = t557;
    *(uint8_t*)0x7fff001fefda = t558;
    *(uint8_t*)0x7fff001fefd9 = t559;
    *(uint64_t*)0x7fff001fefd8 = v8093;

    // 0x18134cba9: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v8112;

    // 0x18134cbb0: mov qword ptr [rsi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8112;

    // 0x18134cbbe: mov qword ptr [rsi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8141;

    // 0x18134cbe3: mov qword ptr [rsi + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = v8168;

    // 0x1803b51df: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t560;
```
