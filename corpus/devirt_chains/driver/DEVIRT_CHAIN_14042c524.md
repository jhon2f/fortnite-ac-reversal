# Devirtualized pseudocode — chain driver_14042c524

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042c524` |
| seed | `0x135482f00117315b` |
| insns_emulated | `1147` |
| expected_insns | `1002` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 995 |
| raw mem_writes | 1662 |
| stmts after lifting | 2657 |
| constant-only writes before fold | 1463 |
| constant-only writes after fold  | 1463 |
| byte-stores coalesced | 174 |
| stmts killed by DCE | 793 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3182 ^ v3180)
    t2 = (v3186 * v3180)
    t3 = (v3197 >> 0x3c)
    t4 = (v3206 >> 0x20)
    t5 = (v3208 >> (zext<64>(extract<7:0>(v3199)) & 0x3f))
    t6 = (v3224 ^ v3222)
    t7 = (v3226 * v3222)
    t8 = (v3237 >> 0x3c)
    t9 = (v3246 >> 0x20)
   t10 = (v3248 >> (zext<64>(extract<7:0>(v3239)) & 0x3f))
   t11 = (v3215 ^ v3193)
   t12 = (v3262 * v3180)
   t13 = (v3255 ^ v3233)
   t14 = (v3273 * v3222)
   t15 = (v3269 ^ v3280)
   t16 = (v3291 ^ v3284)
   t17 = (v3328 ^ v3315)
   t18 = (v3330 * v3315)
   t19 = (v3341 >> 0x3c)
   t20 = (v3350 >> 0x20)
   t21 = (v3352 >> (zext<64>(extract<7:0>(v3343)) & 0x3f))
   t22 = (v3359 ^ v3337)
   t23 = (v3366 * v3315)
   t24 = (v3373 ^ v3280)
   t25 = (v3395 ^ v3377)
   t26 = (v3421 ^ v3419)
   t27 = (v3423 * v3419)
   t28 = (v3434 >> 0x3c)
   t29 = (v3443 >> 0x20)
   t30 = (v3445 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
   t31 = (v3452 ^ v3430)
   t32 = (v3459 * v3419)
   t33 = (v3466 ^ v3280)
   t34 = concat(0x0, ((v3492 == 1) ? 0x1 : 0x0))
   t35 = (v3515 ^ v3513)
   t36 = (v3519 * v3513)
   t37 = (v3530 >> 0x3c)
   t38 = (v3539 >> 0x20)
   t39 = (v3541 >> (zext<64>(extract<7:0>(v3532)) & 0x3f))
   t40 = (v3548 ^ v3526)
   t41 = (v3564 ^ v3562)
   t42 = (v3566 * v3562)
   t43 = (v3577 >> 0x3c)
   t44 = (v3586 >> 0x20)
   t45 = (v3588 >> (zext<64>(extract<7:0>(v3579)) & 0x3f))
   t46 = (v3555 * v3513)
   t47 = (v3595 ^ v3573)
   t48 = (v3606 * v3562)
   t49 = (v3602 ^ v3613)
   t50 = (v3626 ^ v3624)
   t51 = (v3639 * v3624)
   t52 = (v3650 >> 0x3c)
   t53 = (v3659 >> 0x20)
   t54 = (v3661 >> (zext<64>(extract<7:0>(v3652)) & 0x3f))
   t55 = (v3675 ^ v3617)
   t56 = (v3668 ^ v3646)
   t57 = (v3697 * v3624)
   t58 = (v3704 ^ v3613)
   t59 = (v3726 ^ v3708)
   t60 = (v3750 ^ v3748)
   t61 = (v3752 * v3748)
   t62 = (v3763 >> 0x3c)
   t63 = (v3772 >> 0x20)
   t64 = (v3774 >> (zext<64>(extract<7:0>(v3765)) & 0x3f))
   t65 = (v3781 ^ v3759)
   t66 = (v3788 * v3748)
   t67 = (v3795 ^ v3613)
   t68 = (v3806 ^ v3799)
   t69 = (v3837 | v3684)
   t70 = (v3839 | v3808)
   t71 = concat(0x0, ((v3858 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v3977)
   t73 = concat(extract<63:8>(v3978), 0x0)
   t74 = zext<?>(v4178)
   t75 = concat(extract<63:8>(v4179), 0x0)
   t76 = concat(0x0, ((v3402 == 0) ? 0x1 : 0x0))
   t77 = concat(0x0, (((v3402 == 0) ? 0x1 : 0x0) | ((v3298 == 0) ? 0x1 : 0x0)))
   t78 = concat(0x0, ((v3492 == 0) ? 0x1 : 0x0))
   t79 = concat(0x0, (((v3492 == 0) ? 0x1 : 0x0) | (((v3402 == 0) ? 0x1 : 0x0) | ((v3298 == 0) ? 0x1 : 0x0))))
   t80 = zext<?>(v4376)
   t81 = (v4388 | v3978)
   t82 = (v4406 | v4293)
   t83 = (v4429 * v4427)
   t84 = extract<127:64>((zext<?>(v4429) * 0xa53044e3c799d88))
   t85 = (v4440 * v4420)
   t86 = (v4438 + v4442)
   t87 = (v4454 * v4420)
   t88 = (v4462 * v4460)
   t89 = extract<127:64>((zext<?>(v4462) * 0x45173db81aa951ba))
   t90 = (v4465 + v4456)
   t91 = (v4464 + v4477)
   t92 = ((v4498 + v4469) + zext<?>(v4481))
   t93 = (v4519 + v4436)
   t94 = ((v4542 + v4446) + zext<?>(v4523))
   t95 = (v3808 | v3677)
   t96 = (v4563 | v3728)
   t97 = concat(0x0, ((v4634 == 0) ? 0x1 : 0x0))
   t98 = concat(0x0, (((v4634 == 0) ? 0x1 : 0x0) & 0x58))
   t99 = zext<?>(v4655)
  t100 = (v4656 | v4600)
  t101 = (v4665 * v4658)
  t102 = (v4671 + v4667)
  t103 = (v4683 * v4658)
  t104 = (v4689 + v4685)
  t105 = (v4681 * v2054)
  t106 = (v4714 * v4658)
  t107 = (v4691 * v2051)
  t108 = (v4735 + v4716)
  t109 = (v5137 - v5135)
  t110 = (v5139 - v5168)
  t111 = (v5183 + v5175)
  t112 = (v5199 ^ v5197)
  t113 = (v5201 * v5197)
  t114 = (v5212 >> 0x3c)
  t115 = (v5221 >> 0x20)
  t116 = (v5223 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
  t117 = (v5168 + v5135)
  t118 = (v5237 + v5193)
  t119 = (v5230 ^ v5208)
  t120 = (v5253 * v5197)
  t121 = (v5266 ^ v5264)
  t122 = (v5270 * v5264)
  t123 = (v5281 >> 0x3c)
  t124 = (v5290 >> 0x20)
  t125 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
  t126 = (v5299 ^ v5277)
  t127 = (v5306 * v5264)
  t128 = (v5313 ^ v5260)
  t129 = (v5326 ^ v5324)
  t130 = (v5328 * v5324)
  t131 = (v5339 >> 0x3c)
  t132 = (v5348 >> 0x20)
  t133 = (v5350 >> (zext<64>(extract<7:0>(v5341)) & 0x3f))
  t134 = (v5364 + v5317)
  t135 = (v5357 ^ v5335)
  t136 = (v5374 * v5324)
  t137 = (v5381 ^ v5260)
  t138 = (v5394 ^ v5392)
  t139 = (v5407 * v5392)
  t140 = (v5418 >> 0x3c)
  t141 = (v5427 >> 0x20)
  t142 = (v5429 >> (zext<64>(extract<7:0>(v5420)) & 0x3f))
  t143 = (v5443 ^ v5385)
  t144 = (v5436 ^ v5414)
  t145 = (v5452 * v5392)
  t146 = (v5459 ^ v5260)
  t147 = (v5470 ^ v5463)
  t148 = (v5472 | v5445)
  t149 = concat(0x0, ((v5508 == 1) ? 0x1 : 0x0))
  t150 = (v5514 ^ v5512)
  t151 = (v5516 * v5512)
  t152 = (v5527 >> 0x3c)
  t153 = (v5536 >> 0x20)
  t154 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
  t155 = (v5545 ^ v5523)
  t156 = (v5552 * v5512)
  t157 = (v5559 ^ v5260)
  t158 = concat(0x0, ((v5578 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v5584)
  t160 = (v5585 * v5366)
  t161 = -(v5633)
  t162 = (v5654 - v5592)
  t163 = (v5656 + 0x126)
  t164 = (v5676 | v3293)
  t165 = concat(0x0, ((v5683 == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, (0x1 & ((v5683 == 1) ? 0x1 : 0x0)))
  t167 = zext<?>(v5776)
  t168 = (v5745 ^ v5779)
  t169 = (v5781 * v5779)
  t170 = (v5792 >> 0x3c)
  t171 = (v5801 >> 0x20)
  t172 = (v5803 >> (zext<64>(extract<7:0>(v5794)) & 0x3f))
  t173 = zext<?>(v5819)
  t174 = (v5810 ^ v5788)
  t175 = (v5838 * v5779)
  t176 = (v5845 ^ v3280)
  t177 = (v5869 ^ v5867)
  t178 = (v5871 * v5867)
  t179 = (v5882 >> 0x3c)
  t180 = (v5891 >> 0x20)
  t181 = (v5893 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
  t182 = (v5900 ^ v5878)
  t183 = (v5907 * v5867)
  t184 = (v5914 ^ v3613)
  t185 = (v5938 - v5672)
  t186 = (v5948 + v5849)
  t187 = (v5950 + v5940)
  t188 = (v5958 * v5820)
  t189 = (v5940 - v5966)
  t190 = (v5989 + v5981)
  t191 = (v5981 + v5925)
  t192 = (v6016 - v5999)
  t193 = (v6026 + v6018)
  t194 = (v6028 * v6094)
  t195 = (v6087 + v5981)
  t196 = (v5999 + v6096)
  t197 = (v5981 - v6108)
  t198 = (v6118 + v6110)
  t199 = (v6100 - v5999)
  t200 = (v6128 - v6096)
  t201 = (v6136 - v6146)
  t202 = (v6158 + v6150)
  t203 = (v6168 + v6170)
  t204 = (v5672 + v6172)
  t205 = (v6180 + v5966)
  t206 = (v6188 + v6108)
  t207 = (v6196 + v6146)
  t208 = (v6212 + v6204)
  t209 = concat(extract<63:8>(v6150), 0x0)
  t210 = concat(extract<63:8>(v6150), 0x58)
  t211 = concat(extract<63:8>(v5966), ((v3402 == 0) ? 0x1 : 0x0))
  t212 = concat(extract<63:8>(v5966), (((v3402 == 0) ? 0x1 : 0x0) | ((v3492 == 0) ? 0x1 : 0x0)))
  t213 = concat(0x0, ((v3298 == 0) ? 0x1 : 0x0))
  t214 = concat(0x0, (((v3298 == 0) ? 0x1 : 0x0) | (((v3402 == 0) ? 0x1 : 0x0) | ((v3492 == 0) ? 0x1 : 0x0))))
  t215 = concat(0x0, ((((v3298 == 0) ? 0x1 : 0x0) | (((v3402 == 0) ? 0x1 : 0x0) | ((v3492 == 0) ? 0x1 : 0x0))) & 0x58))
  t216 = zext<?>(v6297)
  t217 = (v6302 * v6304)
  t218 = (v6310 | v6003)
  t219 = zext<?>(v6320)
  t220 = (v6334 | v4600)
  t221 = (v6336 | v6321)
  t222 = (v6321 | v6312)
  t223 = (v6357 * v6304)
  t224 = (v6365 * v6363)
  t225 = (v6367 + v6306)
  t226 = (v6398 * v6304)
  t227 = (v6390 ^ v3184)
  t228 = (v6404 + v6400)
  t229 = (v6359 * v6300)
  t230 = (v6423 * v6363)
  t231 = (v6411 + v6419)
  t232 = (v6425 + v6419)
  t233 = (v6371 + v6445)
  t234 = (v6437 - v6445)
  t235 = (v6556 - v6554)
  t236 = (v6675 * v6343)
  t237 = (v6719 | v5820)
  t238 = (v6818 * v6826)
  t239 = (v6802 + v6828)
  t240 = (v6810 - v6828)
  t241 = (v6848 + v6832)
  t242 = (v6886 * v6343)
  t243 = (v6350 * v6921)
  t244 = (v6964 - v6929)
  t245 = (v6921 - v6929)
  t246 = (v6984 + v6980)
  t247 = (v6992 - v6980)
  t248 = (v7065 | v4286)
  t249 = (v7134 - v6944)
  t250 = (v7136 - v6935)
  t251 = (v7152 + v7144)
  t252 = (v7462 * v6721)
  t253 = (v7478 - v7470)
  t254 = (v7494 + v7486)
  t255 = (v7486 + v5918)
  t256 = (v7508 - v7504)
  t257 = (v7524 + v7516)
  t258 = (v7526 * v7349)
  t259 = (v7470 + v7443)
  t260 = (v7538 + v7504)
  t261 = (v7554 + v7546)
  t262 = (v7556 + v7534)
  t263 = (v7614 - v7606)
  t264 = (v7594 + v7616)
  t265 = (v7626 * v6721)
  t266 = (v7648 + v7636)
  t267 = (v7650 + v7644)
  t268 = (v7677 + v5849)
  t269 = (v7679 * v5820)
  t270 = (v7636 + v7687)
  t271 = (v7691 + 0x22dcb)
  t272 = (v7718 * v6721)
  t273 = (v6721 * v7724)
  t274 = (v7730 + v7726)
  t275 = (v7732 * v6312)
  t276 = (v7726 - v7740)
  t277 = (v7752 + v7744)
  t278 = (v7720 + v7602)
  t279 = (v7766 + v7740)
  t280 = (v7774 + v7762)
  t281 = (v7790 + v7782)
  t282 = (v7792 + v6228)
  t283 = (v8107 * v8105)
  t284 = (v8113 >> 0x20)
  t285 = (v8122 >> 0x3c)
  t286 = (v8115 >> (zext<64>(extract<7:0>(v8124)) & 0x3f))
  t287 = (v8131 ^ v8109)
  t288 = (v8140 * v8105)
  t289 = (v8147 ^ v8103)
  t290 = (v8158 * v8151)
  t291 = (v8164 ^ v8160)
  t292 = concat(extract<63:8>(v8166), 0x0)
  t293 = concat(extract<63:8>(v8166), 0x8)
  t294 = extract<63:56>(v2048)
  t295 = extract<55:48>(v2048)
  t296 = extract<47:40>(v2048)
  t297 = extract<39:32>(v2048)
  t298 = extract<31:24>(v2048)
  t299 = extract<23:16>(v2048)
  t300 = extract<15:8>(v2048)
  t301 = extract<63:56>(v2050)
  t302 = extract<55:48>(v2050)
  t303 = extract<47:40>(v2050)
  t304 = extract<39:32>(v2050)
  t305 = extract<31:24>(v2050)
  t306 = extract<23:16>(v2050)
  t307 = extract<15:8>(v2050)
  t308 = extract<63:56>(v2054)
  t309 = extract<55:48>(v2054)
  t310 = extract<47:40>(v2054)
  t311 = extract<39:32>(v2054)
  t312 = extract<31:24>(v2054)
  t313 = extract<23:16>(v2054)
  t314 = extract<15:8>(v2054)
  t315 = extract<63:56>(v2058)
  t316 = extract<55:48>(v2058)
  t317 = extract<47:40>(v2058)
  t318 = extract<39:32>(v2058)
  t319 = extract<31:24>(v2058)
  t320 = extract<23:16>(v2058)
  t321 = extract<15:8>(v2058)
  t322 = extract<63:56>(v2056)
  t323 = extract<55:48>(v2056)
  t324 = extract<47:40>(v2056)
  t325 = extract<39:32>(v2056)
  t326 = extract<31:24>(v2056)
  t327 = extract<23:16>(v2056)
  t328 = extract<15:8>(v2056)
  t329 = extract<63:56>(v2051)
  t330 = extract<55:48>(v2051)
  t331 = extract<47:40>(v2051)
  t332 = extract<39:32>(v2051)
  t333 = extract<31:24>(v2051)
  t334 = extract<23:16>(v2051)
  t335 = extract<15:8>(v2051)
  t336 = extract<63:56>(v2053)
  t337 = extract<55:48>(v2053)
  t338 = extract<47:40>(v2053)
  t339 = extract<39:32>(v2053)
  t340 = extract<31:24>(v2053)
  t341 = extract<23:16>(v2053)
  t342 = extract<15:8>(v2053)
  t343 = extract<63:56>(v2055)
  t344 = extract<55:48>(v2055)
  t345 = extract<47:40>(v2055)
  t346 = extract<39:32>(v2055)
  t347 = extract<31:24>(v2055)
  t348 = extract<23:16>(v2055)
  t349 = extract<15:8>(v2055)
  t350 = extract<63:56>(v2057)
  t351 = extract<55:48>(v2057)
  t352 = extract<47:40>(v2057)
  t353 = extract<39:32>(v2057)
  t354 = extract<31:24>(v2057)
  t355 = extract<23:16>(v2057)
  t356 = extract<15:8>(v2057)
  t357 = extract<63:56>(v2403)
  t358 = extract<55:48>(v2403)
  t359 = extract<47:40>(v2403)
  t360 = extract<39:32>(v2403)
  t361 = extract<31:24>(v2403)
  t362 = extract<23:16>(v2403)
  t363 = extract<15:8>(v2403)
  t364 = extract<63:56>(v2059)
  t365 = extract<55:48>(v2059)
  t366 = extract<47:40>(v2059)
  t367 = extract<39:32>(v2059)
  t368 = extract<31:24>(v2059)
  t369 = extract<23:16>(v2059)
  t370 = extract<15:8>(v2059)
  t371 = extract<63:56>(v2049)
  t372 = extract<55:48>(v2049)
  t373 = extract<47:40>(v2049)
  t374 = extract<39:32>(v2049)
  t375 = extract<31:24>(v2049)
  t376 = extract<23:16>(v2049)
  t377 = extract<15:8>(v2049)
  t378 = extract<63:56>(v3293)
  t379 = extract<55:48>(v3293)
  t380 = extract<47:40>(v3293)
  t381 = extract<39:32>(v3293)
  t382 = extract<31:24>(v3293)
  t383 = extract<23:16>(v3293)
  t384 = extract<15:8>(v3293)
  t385 = extract<63:56>(v3184)
  t386 = extract<55:48>(v3184)
  t387 = extract<47:40>(v3184)
  t388 = extract<39:32>(v3184)
  t389 = extract<31:24>(v3184)
  t390 = extract<23:16>(v3184)
  t391 = extract<15:8>(v3184)
  t392 = extract<63:56>(v3280)
  t393 = extract<55:48>(v3280)
  t394 = extract<47:40>(v3280)
  t395 = extract<39:32>(v3280)
  t396 = extract<31:24>(v3280)
  t397 = extract<23:16>(v3280)
  t398 = extract<15:8>(v3280)
  t399 = extract<63:56>(v3397)
  t400 = extract<55:48>(v3397)
  t401 = extract<47:40>(v3397)
  t402 = extract<39:32>(v3397)
  t403 = extract<31:24>(v3397)
  t404 = extract<23:16>(v3397)
  t405 = extract<15:8>(v3397)
  t406 = ((v3402 == 0) ? 0x1 : 0x0)
  t407 = (v3470 - v3477)
  t408 = ((v3492 == 0) ? 0x1 : 0x0)
  t409 = extract<63:56>(v3517)
  t410 = extract<55:48>(v3517)
  t411 = extract<47:40>(v3517)
  t412 = extract<39:32>(v3517)
  t413 = extract<31:24>(v3517)
  t414 = extract<23:16>(v3517)
  t415 = extract<15:8>(v3517)
  t416 = extract<63:56>(v3677)
  t417 = extract<55:48>(v3677)
  t418 = extract<47:40>(v3677)
  t419 = extract<39:32>(v3677)
  t420 = extract<31:24>(v3677)
  t421 = extract<23:16>(v3677)
  t422 = extract<15:8>(v3677)
  t423 = extract<63:56>(v3613)
  t424 = extract<55:48>(v3613)
  t425 = extract<47:40>(v3613)
  t426 = extract<39:32>(v3613)
  t427 = extract<31:24>(v3613)
  t428 = extract<23:16>(v3613)
  t429 = extract<15:8>(v3613)
  t430 = extract<63:56>(v3728)
  t431 = extract<55:48>(v3728)
  t432 = extract<47:40>(v3728)
  t433 = extract<39:32>(v3728)
  t434 = extract<31:24>(v3728)
  t435 = extract<23:16>(v3728)
  t436 = extract<15:8>(v3728)
  t437 = (extract<31:0>(v3862) & 0x1)
  t438 = extract<63:56>(v3978)
  t439 = extract<55:48>(v3978)
  t440 = extract<47:40>(v3978)
  t441 = extract<39:32>(v3978)
  t442 = extract<31:24>(v3977)
  t443 = extract<23:16>(v3977)
  t444 = extract<15:8>(v3977)
  t445 = extract<31:0>(v4026)
  t446 = (((v3492 == 0) ? 0x1 : 0x0) | (((v3402 == 0) ? 0x1 : 0x0) | ((v3298 == 0) ? 0x1 : 0x0)))
  t447 = zext<?>(v4375)
  t448 = extract<63:56>(v4479)
  t449 = extract<55:48>(v4479)
  t450 = extract<47:40>(v4479)
  t451 = extract<39:32>(v4479)
  t452 = extract<31:24>(v4479)
  t453 = extract<23:16>(v4479)
  t454 = extract<15:8>(v4479)
  t455 = extract<63:56>(v4500)
  t456 = extract<55:48>(v4500)
  t457 = extract<47:40>(v4500)
  t458 = extract<39:32>(v4500)
  t459 = extract<31:24>(v4500)
  t460 = extract<23:16>(v4500)
  t461 = extract<15:8>(v4500)
  t462 = extract<63:56>(v4521)
  t463 = extract<55:48>(v4521)
  t464 = extract<47:40>(v4521)
  t465 = extract<39:32>(v4521)
  t466 = extract<31:24>(v4521)
  t467 = extract<23:16>(v4521)
  t468 = extract<15:8>(v4521)
  t469 = extract<63:56>(v4544)
  t470 = extract<55:48>(v4544)
  t471 = extract<47:40>(v4544)
  t472 = extract<39:32>(v4544)
  t473 = extract<31:24>(v4544)
  t474 = extract<23:16>(v4544)
  t475 = extract<15:8>(v4544)
  t476 = (((v4634 == 0) ? 0x1 : 0x0) & 0x58)
  t477 = zext<?>(v4654)
  t478 = extract<63:56>(v4699)
  t479 = extract<55:48>(v4699)
  t480 = extract<47:40>(v4699)
  t481 = extract<39:32>(v4699)
  t482 = extract<31:24>(v4699)
  t483 = extract<23:16>(v4699)
  t484 = extract<15:8>(v4699)
  t485 = extract<63:56>(v4720)
  t486 = extract<55:48>(v4720)
  t487 = extract<47:40>(v4720)
  t488 = extract<39:32>(v4720)
  t489 = extract<31:24>(v4720)
  t490 = extract<23:16>(v4720)
  t491 = extract<15:8>(v4720)
  t492 = extract<63:56>(v4773)
  t493 = extract<55:48>(v4773)
  t494 = extract<47:40>(v4773)
  t495 = extract<39:32>(v4773)
  t496 = extract<31:24>(v4773)
  t497 = extract<23:16>(v4773)
  t498 = extract<15:8>(v4773)
  t499 = extract<63:56>(v4814)
  t500 = extract<55:48>(v4814)
  t501 = extract<47:40>(v4814)
  t502 = extract<39:32>(v4814)
  t503 = extract<31:24>(v4814)
  t504 = extract<23:16>(v4814)
  t505 = extract<15:8>(v4814)
  t506 = extract<63:56>(v4853)
  t507 = extract<55:48>(v4853)
  t508 = extract<47:40>(v4853)
  t509 = extract<39:32>(v4853)
  t510 = extract<31:24>(v4853)
  t511 = extract<23:16>(v4853)
  t512 = extract<15:8>(v4853)
  t513 = extract<63:56>(v5151)
  t514 = extract<55:48>(v5151)
  t515 = extract<47:40>(v5151)
  t516 = extract<39:32>(v5151)
  t517 = extract<31:24>(v5151)
  t518 = extract<23:16>(v5151)
  t519 = extract<15:8>(v5151)
  t520 = extract<63:56>(v5268)
  t521 = extract<55:48>(v5268)
  t522 = extract<47:40>(v5268)
  t523 = extract<39:32>(v5268)
  t524 = extract<31:24>(v5268)
  t525 = extract<23:16>(v5268)
  t526 = extract<15:8>(v5268)
  t527 = (v5563 - v5570)
  t528 = (extract<31:0>(v5582) & extract<31:0>(v5510))
  t529 = extract<63:56>(v5592)
  t530 = extract<55:48>(v5592)
  t531 = extract<47:40>(v5592)
  t532 = extract<39:32>(v5592)
  t533 = extract<31:24>(v5592)
  t534 = extract<23:16>(v5592)
  t535 = extract<15:8>(v5592)
  t536 = extract<63:56>(v5635)
  t537 = extract<55:48>(v5635)
  t538 = extract<47:40>(v5635)
  t539 = extract<39:32>(v5635)
  t540 = extract<31:24>(v5635)
  t541 = extract<23:16>(v5635)
  t542 = extract<15:8>(v5635)
  t543 = (0x1 & ((v5683 == 1) ? 0x1 : 0x0))
  t544 = zext<?>(v5775)
  t545 = (extract<31:0>(v5817) & v5776)
  t546 = extract<63:56>(v5820)
  t547 = extract<55:48>(v5820)
  t548 = extract<47:40>(v5820)
  t549 = extract<39:32>(v5820)
  t550 = extract<31:24>(v5819)
  t551 = extract<23:16>(v5819)
  t552 = extract<15:8>(v5819)
  t553 = extract<63:56>(v5849)
  t554 = extract<55:48>(v5849)
  t555 = extract<47:40>(v5849)
  t556 = extract<39:32>(v5849)
  t557 = extract<31:24>(v5849)
  t558 = extract<23:16>(v5849)
  t559 = extract<15:8>(v5849)
  t560 = extract<63:56>(v5918)
  t561 = extract<55:48>(v5918)
  t562 = extract<47:40>(v5918)
  t563 = extract<39:32>(v5918)
  t564 = extract<31:24>(v5918)
  t565 = extract<23:16>(v5918)
  t566 = extract<15:8>(v5918)
  t567 = extract<63:56>(v6228)
  t568 = extract<55:48>(v6228)
  t569 = extract<47:40>(v6228)
  t570 = extract<39:32>(v6228)
  t571 = extract<31:24>(v6228)
  t572 = extract<23:16>(v6228)
  t573 = extract<15:8>(v6228)
  t574 = extract<31:0>(v6290)
  t575 = ((((v3298 == 0) ? 0x1 : 0x0) | (((v3402 == 0) ? 0x1 : 0x0) | ((v3492 == 0) ? 0x1 : 0x0))) & 0x58)
  t576 = zext<?>(v6319)
  t577 = extract<63:56>(v6312)
  t578 = extract<55:48>(v6312)
  t579 = extract<47:40>(v6312)
  t580 = extract<39:32>(v6312)
  t581 = extract<31:24>(v6312)
  t582 = extract<23:16>(v6312)
  t583 = extract<15:8>(v6312)
  t584 = extract<63:56>(v6477)
  t585 = extract<55:48>(v6477)
  t586 = extract<47:40>(v6477)
  t587 = extract<39:32>(v6477)
  t588 = extract<31:24>(v6477)
  t589 = extract<23:16>(v6477)
  t590 = extract<15:8>(v6477)
  t591 = extract<63:56>(v6469)
  t592 = extract<55:48>(v6469)
  t593 = extract<47:40>(v6469)
  t594 = extract<39:32>(v6469)
  t595 = extract<31:24>(v6469)
  t596 = extract<23:16>(v6469)
  t597 = extract<15:8>(v6469)
  t598 = extract<63:56>(v6586)
  t599 = extract<55:48>(v6586)
  t600 = extract<47:40>(v6586)
  t601 = extract<39:32>(v6586)
  t602 = extract<31:24>(v6586)
  t603 = extract<23:16>(v6586)
  t604 = extract<15:8>(v6586)
  t605 = extract<63:56>(v6605)
  t606 = extract<55:48>(v6605)
  t607 = extract<47:40>(v6605)
  t608 = extract<39:32>(v6605)
  t609 = extract<31:24>(v6605)
  t610 = extract<23:16>(v6605)
  t611 = extract<15:8>(v6605)
  t612 = extract<63:56>(v6687)
  t613 = extract<55:48>(v6687)
  t614 = extract<47:40>(v6687)
  t615 = extract<39:32>(v6687)
  t616 = extract<31:24>(v6687)
  t617 = extract<23:16>(v6687)
  t618 = extract<15:8>(v6687)
  t619 = extract<63:56>(v6706)
  t620 = extract<55:48>(v6706)
  t621 = extract<47:40>(v6706)
  t622 = extract<39:32>(v6706)
  t623 = extract<31:24>(v6706)
  t624 = extract<23:16>(v6706)
  t625 = extract<15:8>(v6706)
  t626 = extract<63:56>(v6852)
  t627 = extract<55:48>(v6852)
  t628 = extract<47:40>(v6852)
  t629 = extract<39:32>(v6852)
  t630 = extract<31:24>(v6852)
  t631 = extract<23:16>(v6852)
  t632 = extract<15:8>(v6852)
  t633 = extract<63:56>(v6898)
  t634 = extract<55:48>(v6898)
  t635 = extract<47:40>(v6898)
  t636 = extract<39:32>(v6898)
  t637 = extract<31:24>(v6898)
  t638 = extract<23:16>(v6898)
  t639 = extract<15:8>(v6898)
  t640 = extract<63:56>(v7028)
  t641 = extract<55:48>(v7028)
  t642 = extract<47:40>(v7028)
  t643 = extract<39:32>(v7028)
  t644 = extract<31:24>(v7028)
  t645 = extract<23:16>(v7028)
  t646 = extract<15:8>(v7028)
  t647 = extract<63:56>(v7564)
  t648 = extract<55:48>(v7564)
  t649 = extract<47:40>(v7564)
  t650 = extract<39:32>(v7564)
  t651 = extract<31:24>(v7564)
  t652 = extract<23:16>(v7564)
  t653 = extract<15:8>(v7564)
  t654 = extract<63:56>(v7658)
  t655 = extract<55:48>(v7658)
  t656 = extract<47:40>(v7658)
  t657 = extract<39:32>(v7658)
  t658 = extract<31:24>(v7658)
  t659 = extract<23:16>(v7658)
  t660 = extract<15:8>(v7658)
  t661 = extract<63:56>(v7699)
  t662 = extract<55:48>(v7699)
  t663 = extract<47:40>(v7699)
  t664 = extract<39:32>(v7699)
  t665 = extract<31:24>(v7699)
  t666 = extract<23:16>(v7699)
  t667 = extract<15:8>(v7699)
  t668 = extract<63:56>(v7870)
  t669 = extract<55:48>(v7870)
  t670 = extract<47:40>(v7870)
  t671 = extract<39:32>(v7870)
  t672 = extract<31:24>(v7870)
  t673 = extract<23:16>(v7870)
  t674 = extract<15:8>(v7870)
  t675 = extract<63:56>(v7846)
  t676 = extract<55:48>(v7846)
  t677 = extract<47:40>(v7846)
  t678 = extract<39:32>(v7846)
  t679 = extract<31:24>(v7846)
  t680 = extract<23:16>(v7846)
  t681 = extract<15:8>(v7846)
  t682 = extract<63:56>(v7868)
  t683 = extract<55:48>(v7868)
  t684 = extract<47:40>(v7868)
  t685 = extract<39:32>(v7868)
  t686 = extract<31:24>(v7868)
  t687 = extract<23:16>(v7868)
  t688 = extract<15:8>(v7868)
  t689 = extract<63:56>(v7854)
  t690 = extract<55:48>(v7854)
  t691 = extract<47:40>(v7854)
  t692 = extract<39:32>(v7854)
  t693 = extract<31:24>(v7854)
  t694 = extract<23:16>(v7854)
  t695 = extract<15:8>(v7854)
  t696 = extract<63:56>(v7886)
  t697 = extract<55:48>(v7886)
  t698 = extract<47:40>(v7886)
  t699 = extract<39:32>(v7886)
  t700 = extract<31:24>(v7886)
  t701 = extract<23:16>(v7886)
  t702 = extract<15:8>(v7886)
  t703 = extract<63:56>(v7884)
  t704 = extract<55:48>(v7884)
  t705 = extract<47:40>(v7884)
  t706 = extract<39:32>(v7884)
  t707 = extract<31:24>(v7884)
  t708 = extract<23:16>(v7884)
  t709 = extract<15:8>(v7884)
  t710 = (v8166 - 0x40)
  t711 = (v8166 - 0x320)
  t712 = extract<63:56>(v8166)
  t713 = extract<55:48>(v8166)
  t714 = extract<47:40>(v8166)
  t715 = extract<39:32>(v8166)
  t716 = extract<31:24>(v8166)
  t717 = extract<23:16>(v8166)
  t718 = extract<15:8>(v8166)
  t719 = extract<63:56>(v8103)
  t720 = extract<55:48>(v8103)
  t721 = extract<47:40>(v8103)
  t722 = extract<39:32>(v8103)
  t723 = extract<31:24>(v8103)
  t724 = extract<23:16>(v8103)
  t725 = extract<15:8>(v8103)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427da310: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ad12e2: mov rbp, rsp
    rbp = v2770;

    // 0x140ad12ec: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140ad1342: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140ad1357: mov rsi, rcx
    rsi = v2792;

    // 0x140ad1399: imul rax, rdx
    rax = v2967;

    // 0x140ad13e8: imul rdx, r13
    rdx = v3039;

    // 0x140ad140d: mov rbx, rsi
    rbx = v2890;

    // 0x140ad1410: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140ad143f: imul rdx, r13
    rdx = v3137;

    // 0x140ad144a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140ad145c: mov rsi, rax
    rsi = v3178;

    // 0x140ad145f: mov r10, rax
    r10 = v3178;

    // 0x140ad1462: xor rsi, rdx
    rsi = t1;

    // 0x140ad1465: imul rsi, rdx
    rsi = t2;

    // 0x140ad1469: mov rcx, rsi
    rcx = v3193;

    // 0x140ad146c: shr rcx, 0x3c
    rcx = t3;

    // 0x140ad1470: mov rax, rsi
    rax = v3193;

    // 0x140ad1473: shr rax, 0x20
    rax = t4;

    // 0x140ad1477: shr rax, cl
    rax = t5;

    // 0x140ad1484: mov r9, r10
    r9 = v3184;

    // 0x140ad1487: xor r9, rdi
    r9 = t6;

    // 0x140ad148a: imul r9, rdi
    r9 = t7;

    // 0x140ad148e: mov rcx, r9
    rcx = v3233;

    // 0x140ad1491: shr rcx, 0x3c
    rcx = t8;

    // 0x140ad1495: mov r8, r9
    r8 = v3233;

    // 0x140ad1498: shr r8, 0x20
    r8 = t9;

    // 0x140ad149c: shr r8, cl
    r8 = t10;

    // 0x140ad149f: xor rax, rsi
    rax = t11;

    // 0x140ad14a2: imul rax, rdx
    rax = t12;

    // 0x140ad14a6: xor r8, r9
    r8 = t13;

    // 0x140ad14a9: imul r8, rdi
    r8 = t14;

    // 0x140ad14ad: xor rax, r8
    rax = t15;

    // 0x140ad14ba: xor rcx, rax
    rcx = t16;

    // 0x140ad14d3: mov rdx, r10
    rdx = v3184;

    // 0x140ad14d6: xor rdx, rax
    rdx = t17;

    // 0x140ad14d9: imul rdx, rax
    rdx = t18;

    // 0x140ad14dd: mov rcx, rdx
    rcx = v3337;

    // 0x140ad14e0: shr rcx, 0x3c
    rcx = t19;

    // 0x140ad14e4: mov rsi, rdx
    rsi = v3337;

    // 0x140ad14e7: shr rsi, 0x20
    rsi = t20;

    // 0x140ad14eb: shr rsi, cl
    rsi = t21;

    // 0x140ad14ee: xor rsi, rdx
    rsi = t22;

    // 0x140ad14f1: imul rsi, rax
    rsi = t23;

    // 0x140ad14f5: xor rsi, r8
    rsi = t24;

    // 0x140ad1509: xor rax, rsi
    rax = t25;

    // 0x140ad1521: mov rdx, r10
    rdx = v3184;

    // 0x140ad1524: xor rdx, rax
    rdx = t26;

    // 0x140ad1527: imul rdx, rax
    rdx = t27;

    // 0x140ad152b: mov rcx, rdx
    rcx = v3430;

    // 0x140ad152e: shr rcx, 0x3c
    rcx = t28;

    // 0x140ad1532: mov rsi, rdx
    rsi = v3430;

    // 0x140ad1535: shr rsi, 0x20
    rsi = t29;

    // 0x140ad1539: shr rsi, cl
    rsi = t30;

    // 0x140ad153c: xor rsi, rdx
    rsi = t31;

    // 0x140ad153f: imul rsi, rax
    rsi = t32;

    // 0x140ad1543: xor rsi, r8
    rsi = t33;

    // 0x140ad1555: sete cl
    rcx = t34;

    // 0x140ad1560: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140ad1572: mov rsi, rax
    rsi = v3511;

    // 0x140ad1575: mov r9, rax
    r9 = v3511;

    // 0x140ad1578: xor rsi, rdx
    rsi = t35;

    // 0x140ad157b: imul rsi, rdx
    rsi = t36;

    // 0x140ad157f: mov rcx, rsi
    rcx = v3526;

    // 0x140ad1582: shr rcx, 0x3c
    rcx = t37;

    // 0x140ad1586: mov rax, rsi
    rax = v3526;

    // 0x140ad1589: shr rax, 0x20
    rax = t38;

    // 0x140ad158d: shr rax, cl
    rax = t39;

    // 0x140ad1590: xor rax, rsi
    rax = t40;

    // 0x140ad159d: mov rdi, r9
    rdi = v3517;

    // 0x140ad15a0: xor rdi, rsi
    rdi = t41;

    // 0x140ad15a3: imul rdi, rsi
    rdi = t42;

    // 0x140ad15a7: mov rcx, rdi
    rcx = v3573;

    // 0x140ad15aa: shr rcx, 0x3c
    rcx = t43;

    // 0x140ad15ae: mov r8, rdi
    r8 = v3573;

    // 0x140ad15b1: shr r8, 0x20
    r8 = t44;

    // 0x140ad15b5: shr r8, cl
    r8 = t45;

    // 0x140ad15b8: imul rax, rdx
    rax = t46;

    // 0x140ad15bc: xor r8, rdi
    r8 = t47;

    // 0x140ad15bf: imul r8, rsi
    r8 = t48;

    // 0x140ad15c3: xor rax, r8
    rax = t49;

    // 0x140ad15d0: mov rsi, r9
    rsi = v3517;

    // 0x140ad15da: xor rsi, rdx
    rsi = t50;

    // 0x140ad15dd: imul rsi, rdx
    rsi = t51;

    // 0x140ad15e1: mov rcx, rsi
    rcx = v3646;

    // 0x140ad15e4: shr rcx, 0x3c
    rcx = t52;

    // 0x140ad15e8: mov rdi, rsi
    rdi = v3646;

    // 0x140ad15eb: shr rdi, 0x20
    rdi = t53;

    // 0x140ad15ef: shr rdi, cl
    rdi = t54;

    // 0x140ad15fc: xor rcx, rax
    rcx = t55;

    // 0x140ad15ff: mov r14, rcx
    r14 = v3677;

    // 0x140ad1606: xor rdi, rsi
    rdi = t56;

    // 0x140ad1609: imul rdi, rdx
    rdi = t57;

    // 0x140ad160d: xor rdi, r8
    rdi = t58;

    // 0x140ad1621: xor rax, rdi
    rax = t59;

    // 0x140ad1624: mov rdi, rax
    rdi = v3728;

    // 0x140ad1635: mov rdx, r9
    rdx = v3517;

    // 0x140ad1638: xor rdx, rax
    rdx = t60;

    // 0x140ad163b: imul rdx, rax
    rdx = t61;

    // 0x140ad163f: mov rcx, rdx
    rcx = v3759;

    // 0x140ad1642: shr rcx, 0x3c
    rcx = t62;

    // 0x140ad1646: mov rsi, rdx
    rsi = v3759;

    // 0x140ad1649: shr rsi, 0x20
    rsi = t63;

    // 0x140ad164d: shr rsi, cl
    rsi = t64;

    // 0x140ad1650: xor rsi, rdx
    rsi = t65;

    // 0x140ad1653: imul rsi, rax
    rsi = t66;

    // 0x140ad1657: xor rsi, r8
    rsi = t67;

    // 0x140ad1664: xor r10, rsi
    r10 = t68;

    // 0x140ad1667: mov r9, rbx
    r9 = v3104;

    // 0x140ad1675: mov rcx, rdi
    rcx = v3735;

    // 0x140ad1678: or rcx, r14
    rcx = t69;

    // 0x140ad167d: or rcx, r10
    rcx = t70;

    // 0x140ad1680: sete dl
    rdx = t71;

    // 0x140ad1683: mov r8, rdx
    r8 = v3860;

    // 0x140ad1686: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140ad1698: mov rsi, rax
    rsi = v3864;

    // 0x140ad169b: xor rsi, rdx
    rsi = v3866;

    // 0x140ad16a2: mov rcx, rsi
    rcx = v3877;

    // 0x140ad16a9: mov rbx, rsi
    rbx = v3877;

    // 0x140ad16c4: mov rsi, rax
    rsi = v3864;

    // 0x140ad16c7: xor rsi, rdx
    rsi = v3917;

    // 0x140ad16ce: mov rcx, rsi
    rcx = v3928;

    // 0x140ad16d5: mov rdi, rsi
    rdi = v3928;

    // 0x140ad16f0: and r8d, r11d
    r8 = t72;

    // 0x140ad1710: sete r8b
    r8 = t73;

    // 0x140ad171e: mov rdi, rax
    rdi = v3864;

    // 0x140ad1721: mov rdx, rax
    rdx = v3864;

    // 0x140ad172b: xor rdi, rsi
    rdi = v4028;

    // 0x140ad1732: mov rcx, rdi
    rcx = v4052;

    // 0x140ad1739: mov r11, rdi
    r11 = v4052;

    // 0x140ad1770: xor rdx, rsi
    rdx = v4129;

    // 0x140ad1777: mov rcx, rdx
    rcx = v4138;

    // 0x140ad177e: mov r11, rdx
    r11 = v4138;

    // 0x140ad178f: mov ecx, r8d
    rcx = t74;

    // 0x140ad1792: and cl, al
    rcx = t75;

    // 0x140ad1794: and cl, r13b
    rcx = t75;

    // 0x140ad17ce: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3104;

    // 0x140ad17d6: mov r11, rax
    r11 = v4286;

    // 0x140ad17e0: mov cl, byte ptr [rbp - 2]
    rcx = t76;

    // 0x140ad17e3: or cl, byte ptr [rbp - 0x58]
    rcx = t77;

    // 0x140ad17eb: or dl, byte ptr [rbp - 1]
    rdx = t78;

    // 0x140ad17ee: or dl, cl
    rdx = t79;

    // 0x140ad17f6: mov r8, rcx
    r8 = v4333;

    // 0x140ad180c: movzx ecx, dl
    rcx = t80;

    // 0x140ad181d: or rdi, qword ptr [rbp - 0x68]
    rdi = t81;

    // 0x140ad1821: or rdi, r11
    rdi = t82;

    // 0x140ad1824: or rdi, rcx
    rdi = v4413;

    // 0x140ad1831: mov rax, rdi
    rax = v4420;

    // 0x140ad1834: mul rcx
    rax = t83;
    rdx = t84;

    // 0x140ad1837: mov rsi, rax
    rsi = v4431;

    // 0x140ad183a: mov rcx, rdx
    rcx = v4432;

    // 0x140ad1847: imul rax, rdi
    rax = t85;

    // 0x140ad184b: add rcx, rax
    rcx = t86;

    // 0x140ad1858: imul r11, rdi
    r11 = t87;

    // 0x140ad1866: mov rax, rdi
    rax = v4420;

    // 0x140ad1869: mul rdx
    rax = t88;
    rdx = t89;

    // 0x140ad186c: add rdx, r11
    rdx = t90;

    // 0x140ad1879: add rax, rdi
    rax = t91;

    // 0x140ad188d: adc rax, rdx
    rax = t92;

    // 0x140ad18a1: add rax, rsi
    rax = t93;

    // 0x140ad18a4: mov rdx, rax
    rdx = v4521;

    // 0x140ad18b8: adc rax, rcx
    rax = t94;

    // 0x140ad18c2: or r10, qword ptr [rbp - 0x18]
    r10 = t95;

    // 0x140ad18e1: or r9, rcx
    r9 = v4587;

    // 0x140ad18eb: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2820;

    // 0x140ad18f5: or r10, qword ptr [rbp - 0x20]
    r10 = t96;

    // 0x140ad18f9: setne cl
    rcx = t97;

    // 0x140ad18fc: or cl, r14b
    rcx = t97;

    // 0x140ad18ff: mov rsi, r14
    rsi = v4620;

    // 0x140ad1902: and cl, al
    rcx = t98;

    // 0x140ad1904: movzx eax, cl
    rax = t99;

    // 0x140ad1907: or rax, r9
    rax = t100;

    // 0x140ad1914: imul rcx, rax
    rcx = t101;

    // 0x140ad1922: add rdx, rcx
    rdx = t102;

    // 0x140ad1925: mov rdi, rdx
    rdi = v4673;

    // 0x140ad1932: imul rcx, rax
    rcx = t103;

    // 0x140ad1940: add rdx, rcx
    rdx = t104;

    // 0x140ad1943: imul rdi, qword ptr [r12 + 0x50]
    rdi = t105;

    // 0x140ad195a: imul rcx, rax
    rcx = t106;

    // 0x140ad195e: imul rdx, qword ptr [r12 + 0xe8]
    rdx = t107;

    // 0x140ad1978: add rax, rcx
    rax = t108;

    // 0x140ad198b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ad1993: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ad19ab: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140ad19bc: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140ad19e9: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140ad1a29: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3067;

    // 0x140ad1a2d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3159;

    // 0x140ad1a42: mov r9, qword ptr [rbp - 0x48]
    r9 = v2927;

    // 0x140ad1a46: mov rax, r9
    rax = v4931;

    // 0x140ad1a59: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2912;

    // 0x140ad1a60: imul rcx, rdi
    rcx = v4945;

    // 0x140ad1a64: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2878;

    // 0x140ad1a7e: mov rdx, rbx
    rdx = v4277;

    // 0x140ad1a81: mov rax, r9
    rax = v4931;

    // 0x140ad1a94: imul rcx, rdi
    rcx = v5000;

    // 0x140ad1aab: mov rax, r9
    rax = v4931;

    // 0x140ad1abe: imul rcx, rdi
    rcx = v5049;

    // 0x140ad1ad5: mov rcx, r9
    rcx = v4931;

    // 0x140ad1ae8: imul rax, rdi
    rax = v5098;

    // 0x140ad1af7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3184;

    // 0x140ad1b02: sub rcx, rsi
    rcx = t109;

    // 0x140ad1b08: mov rdi, rax
    rdi = v5147;

    // 0x140ad1b0b: imul rdi, rcx
    rdi = v5139;

    // 0x140ad1b20: sub rcx, r9
    rcx = t110;

    // 0x140ad1b2d: add rdx, rcx
    rdx = t111;

    // 0x140ad1b30: imul rdx, rax
    rdx = v5185;

    // 0x140ad1b3e: mov rax, r8
    rax = v4799;

    // 0x140ad1b41: xor rax, r10
    rax = t112;

    // 0x140ad1b44: imul rax, r10
    rax = t113;

    // 0x140ad1b48: mov rcx, rax
    rcx = v5208;

    // 0x140ad1b4b: shr rcx, 0x3c
    rcx = t114;

    // 0x140ad1b4f: mov rdi, rax
    rdi = v5208;

    // 0x140ad1b52: shr rdi, 0x20
    rdi = t115;

    // 0x140ad1b56: shr rdi, cl
    rdi = t116;

    // 0x140ad1b59: add r9, rsi
    r9 = t117;

    // 0x140ad1b5c: add r9, rdx
    r9 = t118;

    // 0x140ad1b5f: xor rdi, rax
    rdi = t119;

    // 0x140ad1b62: imul rdi, r10
    rdi = t120;

    // 0x140ad1b70: mov r10, r8
    r10 = v4799;

    // 0x140ad1b73: mov r13, r8
    r13 = v4799;

    // 0x140ad1b76: xor r10, rax
    r10 = t121;

    // 0x140ad1b79: imul r10, rax
    r10 = t122;

    // 0x140ad1b7d: mov rcx, r10
    rcx = v5277;

    // 0x140ad1b80: shr rcx, 0x3c
    rcx = t123;

    // 0x140ad1b84: mov rdx, r10
    rdx = v5277;

    // 0x140ad1b87: shr rdx, 0x20
    rdx = t124;

    // 0x140ad1b8b: shr rdx, cl
    rdx = t125;

    // 0x140ad1b8e: xor rdx, r10
    rdx = t126;

    // 0x140ad1b91: imul rdx, rax
    rdx = t127;

    // 0x140ad1b95: xor rdx, rdi
    rdx = t128;

    // 0x140ad1ba2: mov rsi, r13
    rsi = v5268;

    // 0x140ad1ba5: xor rsi, r8
    rsi = t129;

    // 0x140ad1ba8: imul rsi, r8
    rsi = t130;

    // 0x140ad1bac: mov rcx, rsi
    rcx = v5335;

    // 0x140ad1baf: shr rcx, 0x3c
    rcx = t131;

    // 0x140ad1bb3: mov rax, rsi
    rax = v5335;

    // 0x140ad1bb6: shr rax, 0x20
    rax = t132;

    // 0x140ad1bba: shr rax, cl
    rax = t133;

    // 0x140ad1bc7: add r10, rdx
    r10 = t134;

    // 0x140ad1bca: xor rax, rsi
    rax = t135;

    // 0x140ad1bcd: imul rax, r8
    rax = t136;

    // 0x140ad1bd1: xor rax, rdi
    rax = t137;

    // 0x140ad1bde: mov rsi, r13
    rsi = v5268;

    // 0x140ad1be8: xor rsi, rdx
    rsi = t138;

    // 0x140ad1beb: imul rsi, rdx
    rsi = t139;

    // 0x140ad1bef: mov rcx, rsi
    rcx = v5414;

    // 0x140ad1bf2: shr rcx, 0x3c
    rcx = t140;

    // 0x140ad1bf6: mov r8, rsi
    r8 = v5414;

    // 0x140ad1bf9: shr r8, 0x20
    r8 = t141;

    // 0x140ad1bfd: shr r8, cl
    r8 = t142;

    // 0x140ad1c0a: xor rcx, rax
    rcx = t143;

    // 0x140ad1c0d: xor r8, rsi
    r8 = t144;

    // 0x140ad1c10: imul r8, rdx
    r8 = t145;

    // 0x140ad1c14: xor r8, rdi
    r8 = t146;

    // 0x140ad1c21: xor rax, r8
    rax = t147;

    // 0x140ad1c24: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4892;

    // 0x140ad1c36: or rax, rcx
    rax = t148;

    // 0x140ad1c39: sete dl
    rdx = t149;

    // 0x140ad1c46: mov rsi, r13
    rsi = v5268;

    // 0x140ad1c49: xor rsi, rax
    rsi = t150;

    // 0x140ad1c4c: imul rsi, rax
    rsi = t151;

    // 0x140ad1c50: mov rcx, rsi
    rcx = v5523;

    // 0x140ad1c53: shr rcx, 0x3c
    rcx = t152;

    // 0x140ad1c57: mov r8, rsi
    r8 = v5523;

    // 0x140ad1c5a: shr r8, 0x20
    r8 = t153;

    // 0x140ad1c5e: shr r8, cl
    r8 = t154;

    // 0x140ad1c61: xor r8, rsi
    r8 = t155;

    // 0x140ad1c64: imul r8, rax
    r8 = t156;

    // 0x140ad1c68: xor r8, rdi
    r8 = t157;

    // 0x140ad1c7d: sete cl
    rcx = t158;

    // 0x140ad1c80: and ecx, edx
    rcx = t159;

    // 0x140ad1c82: imul rcx, r10
    rcx = t160;

    // 0x140ad1c8a: mov r10, qword ptr [rbp - 0x28]
    r10 = v3104;

    // 0x140ad1c96: mov rsi, rax
    rsi = v5613;

    // 0x140ad1ca0: mov r13, rcx
    r13 = v5592;

    // 0x140ad1ca3: neg r13
    r13 = t161;

    // 0x140ad1cb7: sub rax, rcx
    rax = t162;

    // 0x140ad1cba: add rax, 0x126
    rax = t163;

    // 0x140ad1cc0: imul rax, rsi
    rax = v5664;

    // 0x140ad1cc4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3397;

    // 0x140ad1ccb: or rcx, qword ptr [rbp - 0x38]
    rcx = t164;

    // 0x140ad1d1d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3184;

    // 0x140ad1d21: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5151;

    // 0x140ad1d3c: sete cl
    rcx = t165;

    // 0x140ad1d3f: and dl, cl
    rdx = t166;

    // 0x140ad1d41: movzx edx, dl
    rdx = t167;

    // 0x140ad1d4e: xor rdi, rsi
    rdi = t168;

    // 0x140ad1d51: imul rdi, rsi
    rdi = t169;

    // 0x140ad1d55: mov rcx, rdi
    rcx = v5788;

    // 0x140ad1d58: shr rcx, 0x3c
    rcx = t170;

    // 0x140ad1d5c: mov r8, rdi
    r8 = v5788;

    // 0x140ad1d5f: shr r8, 0x20
    r8 = t171;

    // 0x140ad1d63: shr r8, cl
    r8 = t172;

    // 0x140ad1d66: mov r9, qword ptr [rbp - 0x70]
    r9 = v3494;

    // 0x140ad1d6a: and r9d, edx
    r9 = t173;

    // 0x140ad1d71: xor r8, rdi
    r8 = t174;

    // 0x140ad1d74: imul r8, rsi
    r8 = t175;

    // 0x140ad1d78: xor r8, qword ptr [rbp - 0xa0]
    r8 = t176;

    // 0x140ad1d90: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3517;

    // 0x140ad1d97: xor rsi, rdx
    rsi = t177;

    // 0x140ad1d9a: imul rsi, rdx
    rsi = t178;

    // 0x140ad1d9e: mov rcx, rsi
    rcx = v5878;

    // 0x140ad1da1: shr rcx, 0x3c
    rcx = t179;

    // 0x140ad1da5: mov rdi, rsi
    rdi = v5878;

    // 0x140ad1da8: shr rdi, 0x20
    rdi = t180;

    // 0x140ad1dac: shr rdi, cl
    rdi = t181;

    // 0x140ad1daf: xor rdi, rsi
    rdi = t182;

    // 0x140ad1db2: imul rdi, rdx
    rdi = t183;

    // 0x140ad1db6: xor rdi, qword ptr [rbp - 0x90]
    rdi = t184;

    // 0x140ad1dbd: mov r11, rdi
    r11 = v5918;

    // 0x140ad1dc7: mov rsi, r13
    rsi = v5635;

    // 0x140ad1dca: sub rsi, rax
    rsi = t185;

    // 0x140ad1dd7: add rdx, r8
    rdx = t186;

    // 0x140ad1dda: add rdx, rsi
    rdx = t187;

    // 0x140ad1ddd: imul rdx, r9
    rdx = t188;

    // 0x140ad1ded: sub rsi, rdx
    rsi = t189;

    // 0x140ad1dfa: add rdi, rsi
    rdi = t190;

    // 0x140ad1dfd: imul rdi, rcx
    rdi = v5991;

    // 0x140ad1e01: mov r13, rcx
    r13 = v5979;

    // 0x140ad1e08: lea rcx, [rsi + r11]
    rcx = t191;

    // 0x140ad1e0c: sub rcx, rdi
    rcx = t192;

    // 0x140ad1e19: add r14, rcx
    r14 = t193;

    // 0x140ad1e26: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3864;

    // 0x140ad1e2d: xor r11, r9
    r11 = v6036;

    // 0x140ad1e34: mov rcx, r11
    rcx = v6047;

    // 0x140ad1e3b: mov rbx, r11
    rbx = v6047;

    // 0x140ad1e53: mov r11, qword ptr [rbp - 0x68]
    r11 = v3978;

    // 0x140ad1e57: imul r14, r11
    r14 = t194;

    // 0x140ad1e5b: add rbx, rsi
    rbx = t195;

    // 0x140ad1e5e: lea rcx, [rdi + r14]
    rcx = t196;

    // 0x140ad1e62: sub rsi, rcx
    rsi = t197;

    // 0x140ad1e6f: add r9, rsi
    r9 = t198;

    // 0x140ad1e72: sub rbx, rdi
    rbx = t199;

    // 0x140ad1e75: sub rbx, r14
    rbx = t200;

    // 0x140ad1e78: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4587;

    // 0x140ad1e7f: imul r9, r10
    r9 = v6120;

    // 0x140ad1e83: sub rbx, r9
    rbx = t201;

    // 0x140ad1e90: add rsi, rbx
    rsi = t202;

    // 0x140ad1e93: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4760;

    // 0x140ad1e97: mov r8, qword ptr [rbp - 0x48]
    r8 = v5592;

    // 0x140ad1e9b: add rdi, r8
    rdi = t203;

    // 0x140ad1e9e: add rax, rdi
    rax = t204;

    // 0x140ad1ea1: add rax, rdx
    rax = t205;

    // 0x140ad1ea4: add rax, rcx
    rax = t206;

    // 0x140ad1ea7: add rax, r9
    rax = t207;

    // 0x140ad1eb4: add rcx, rax
    rcx = t208;

    // 0x140ad1eb7: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4223;

    // 0x140ad1ec2: add rcx, rsi
    rcx = v6214;

    // 0x140ad1ec9: mov bl, byte ptr [rbp - 3]
    rbx = t209;

    // 0x140ad1ecc: mov rax, qword ptr [rbp - 0x118]
    rax = v4333;

    // 0x140ad1ed3: or bl, al
    rbx = t210;

    // 0x140ad1ed5: mov dl, byte ptr [rbp - 2]
    rdx = t211;

    // 0x140ad1ed8: or dl, byte ptr [rbp - 1]
    rdx = t212;

    // 0x140ad1ee0: or cl, byte ptr [rbp - 0x58]
    rcx = t213;

    // 0x140ad1ee3: or cl, dl
    rcx = t214;

    // 0x140ad1ee5: and cl, al
    rcx = t215;

    // 0x140ad1ee7: mov edx, ecx
    rdx = t216;

    // 0x140ad1ef7: mov r15, qword ptr [rbp - 0x110]
    r15 = v4773;

    // 0x140ad1efe: imul rcx, r15
    rcx = t217;

    // 0x140ad1f02: mov rsi, r11
    rsi = v6094;

    // 0x140ad1f05: or rsi, r13
    rsi = t218;

    // 0x140ad1f08: movzx edi, dl
    rdi = t219;

    // 0x140ad1f0f: mov r13, rsi
    r13 = v6312;

    // 0x140ad1f12: or r13, qword ptr [rbp - 0x18]
    r13 = t220;

    // 0x140ad1f16: or r13, rdi
    r13 = t221;

    // 0x140ad1f19: or rdi, rsi
    rdi = t222;

    // 0x140ad1f1c: mov rdx, rdi
    rdx = v6350;

    // 0x140ad1f1f: imul rdx, r15
    rdx = t223;

    // 0x140ad1f2d: mov r9, rdx
    r9 = v6359;

    // 0x140ad1f30: imul r9, rsi
    r9 = t224;

    // 0x140ad1f34: add r9, rcx
    r9 = t225;

    // 0x140ad1f56: imul rcx, r15
    rcx = t226;

    // 0x140ad1f5a: xor r11, qword ptr [rbp - 0x60]
    r11 = t227;

    // 0x140ad1f5e: add r11, rcx
    r11 = t228;

    // 0x140ad1f61: imul rdx, rax
    rdx = t229;

    // 0x140ad1f65: mov rax, r15
    rax = v6304;

    // 0x140ad1f68: imul rax, rsi
    rax = t230;

    // 0x140ad1f6c: add r11, rdx
    r11 = t231;

    // 0x140ad1f6f: add rax, rdx
    rax = t232;

    // 0x140ad1f72: imul r11, r10
    r11 = v6429;

    // 0x140ad1f76: add r9, r11
    r9 = t233;

    // 0x140ad1f79: sub rax, r11
    rax = t234;

    // 0x140ad1f80: add rax, r9
    rax = v6449;

    // 0x140ad1f83: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6228;

    // 0x140ad1f90: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4544;

    // 0x140ad1f97: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4786;

    // 0x140ad1fa2: mov rax, qword ptr [rbp - 0x150]
    rax = v4521;

    // 0x140ad1fac: add rdx, rcx
    rdx = v6505;

    // 0x140ad1faf: add rdx, qword ptr [rbp - 0x158]
    rdx = v4572;

    // 0x140ad1fc0: mov r10, qword ptr [rbp - 0x130]
    r10 = v4814;

    // 0x140ad1fc7: mov rax, qword ptr [rbp - 0x108]
    rax = v5268;

    // 0x140ad1fce: sub rax, r10
    rax = t235;

    // 0x140ad1fd9: or r8, r14
    r8 = v6222;

    // 0x140ad1fe0: add rax, r10
    rax = v6554;

    // 0x140ad1fe8: mov rax, qword ptr [rbp - 0x140]
    rax = v4699;

    // 0x140ad1ff4: mov rax, qword ptr [rbp - 0xd0]
    rax = v4479;

    // 0x140ad1ffb: mov r9, qword ptr [rbp - 0x138]
    r9 = v4801;

    // 0x140ad2005: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4500;

    // 0x140ad2010: add rdx, rsi
    rdx = v6629;

    // 0x140ad2013: add rdx, qword ptr [rbp - 0x20]
    rdx = v5481;

    // 0x140ad2021: mov rax, qword ptr [rbp - 0xe8]
    rax = v3517;

    // 0x140ad2028: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5717;

    // 0x140ad202f: sub rax, rdx
    rax = v6671;

    // 0x140ad2032: imul rax, r13
    rax = t236;

    // 0x140ad2036: add rax, rdx
    rax = v6683;

    // 0x140ad2041: mov rax, qword ptr [rbp - 0x148]
    rax = v4720;

    // 0x140ad2050: mov r15, qword ptr [rbp - 0x100]
    r15 = v5613;

    // 0x140ad2057: or r15, qword ptr [rbp - 0x70]
    r15 = t237;

    // 0x140ad205b: mov rsi, r15
    rsi = v6721;

    // 0x140ad205e: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3864;

    // 0x140ad209b: sub r9, rbx
    r9 = v6752;

    // 0x140ad20ab: mov r9, rbx
    r9 = v6730;

    // 0x140ad20ae: add rax, rbx
    rax = v6730;

    // 0x140ad20b5: mov rsi, r9
    rsi = v6784;

    // 0x140ad20b8: add r11, rdx
    r11 = v6766;

    // 0x140ad20bb: imul r11, qword ptr [rbp - 0x38]
    r11 = v6790;

    // 0x140ad20c0: add rax, r11
    rax = v6798;

    // 0x140ad20c6: add rsi, rdx
    rsi = v6810;

    // 0x140ad20c9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3978;

    // 0x140ad20cd: imul rsi, rcx
    rsi = t238;

    // 0x140ad20d1: add rax, rsi
    rax = t239;

    // 0x140ad20d4: sub rdx, rsi
    rdx = t240;

    // 0x140ad20d7: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6840;

    // 0x140ad20dc: add rdx, rax
    rdx = t241;

    // 0x140ad20e7: mov rax, qword ptr [rbp - 0x170]
    rax = v4745;

    // 0x140ad20f6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5687;

    // 0x140ad20fa: sub r10, rdx
    r10 = v6554;

    // 0x140ad20fd: imul r10, r13
    r10 = t242;

    // 0x140ad2101: add r10, rdx
    r10 = v6894;

    // 0x140ad210c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3184;

    // 0x140ad2110: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5702;

    // 0x140ad2114: sub rsi, rdx
    rsi = v6917;

    // 0x140ad2117: imul rdi, rsi
    rdi = t243;

    // 0x140ad2133: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2878;

    // 0x140ad2140: mov rax, r9
    rax = v6954;

    // 0x140ad2143: sub rax, rdx
    rax = v6962;

    // 0x140ad2146: sub rax, rdi
    rax = t244;

    // 0x140ad2149: imul rax, qword ptr [rbp - 0xb0]
    rax = v6972;

    // 0x140ad2151: add rdx, rdi
    rdx = v6929;

    // 0x140ad2154: sub rsi, rdi
    rsi = t245;

    // 0x140ad2157: add rdx, rax
    rdx = t246;

    // 0x140ad215a: sub rsi, rax
    rsi = t247;

    // 0x140ad2165: add rsi, rdx
    rsi = v7000;

    // 0x140ad2168: mov r13, rsi
    r13 = v7020;

    // 0x140ad2175: mov rax, qword ptr [rbp - 0x178]
    rax = v4840;

    // 0x140ad217c: sub rax, rsi
    rax = v7034;

    // 0x140ad2184: mov r10, qword ptr [rbp - 0x180]
    r10 = v4827;

    // 0x140ad218b: sbb r10, rdi
    r10 = v7046;

    // 0x140ad218e: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2820;

    // 0x140ad2195: or r11, qword ptr [rbp - 0x1a0]
    r11 = v4350;

    // 0x140ad219c: or r11, rcx
    r11 = v6826;

    // 0x140ad219f: or r11, qword ptr [rbp - 0xe0]
    r11 = t248;

    // 0x140ad21b5: add r11, rdx
    r11 = v7080;

    // 0x140ad21b8: add rax, rsi
    rax = v7032;

    // 0x140ad21c6: mov rax, qword ptr [rbp - 0x188]
    rax = v4853;

    // 0x140ad21cd: sub rax, r14
    rax = t249;

    // 0x140ad21d0: sub rax, rbx
    rax = t250;

    // 0x140ad21dd: add rsi, rax
    rsi = t251;

    // 0x140ad21e4: add rsi, r9
    rsi = v6954;

    // 0x140ad21f1: mov rax, qword ptr [rbp - 0x10]
    rax = v5753;

    // 0x140ad21f5: mov r9, rax
    r9 = v7176;

    // 0x140ad2209: mov rdi, rax
    rdi = v7186;

    // 0x140ad220c: mov rcx, rdx
    rcx = v7187;

    // 0x140ad220f: add rcx, r9
    rcx = v7180;

    // 0x140ad2212: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4879;

    // 0x140ad2219: sub rdi, rdx
    rdi = v7191;

    // 0x140ad221c: mov r14, qword ptr [rbp - 0x198]
    r14 = v4866;

    // 0x140ad2223: sbb rcx, r14
    rcx = v7195;

    // 0x140ad222e: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4388;

    // 0x140ad223d: mov r9, rdi
    r9 = v7240;

    // 0x140ad2240: mov rax, rdx
    rax = v7203;

    // 0x140ad2243: add r9, rdx
    r9 = v7203;

    // 0x140ad2246: mov rbx, rcx
    rbx = v7236;

    // 0x140ad2265: add rdx, r13
    rdx = v7277;

    // 0x140ad226c: add r14, rdx
    r14 = v7288;

    // 0x140ad2271: mov rsi, rdi
    rsi = v7240;

    // 0x140ad2277: sbb rdx, rcx
    rdx = v7308;

    // 0x140ad227a: sub rax, rdi
    rax = v7283;

    // 0x140ad227d: sbb r14, rcx
    r14 = v7300;

    // 0x140ad2280: mov r11, qword ptr [rbp - 0x68]
    r11 = v3978;

    // 0x140ad228c: add r9, rax
    r9 = v7355;

    // 0x140ad2292: sub rsi, rax
    rsi = v7317;

    // 0x140ad2295: sbb rdx, r14
    rdx = v7325;

    // 0x140ad2298: mov rax, qword ptr [rbp - 0xe0]
    rax = v4286;

    // 0x140ad22a7: add rsi, r9
    rsi = v7359;

    // 0x140ad22c7: mov r9, qword ptr [rbp - 0x28]
    r9 = v3104;

    // 0x140ad22ce: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5732;

    // 0x140ad22e5: imul rcx, r15
    rcx = t252;

    // 0x140ad22e9: mov r8, qword ptr [rbp - 0x50]
    r8 = v4760;

    // 0x140ad22ed: mov rdx, r8
    rdx = v7474;

    // 0x140ad22f3: sub rdx, rcx
    rdx = t253;

    // 0x140ad2300: add rsi, rdx
    rsi = t254;

    // 0x140ad2303: imul rsi, qword ptr [rbp - 0x38]
    rsi = v7496;

    // 0x140ad2308: add rdx, qword ptr [rbp - 0x90]
    rdx = t255;

    // 0x140ad230f: sub rdx, rsi
    rdx = t256;

    // 0x140ad231c: add rdi, rdx
    rdi = t257;

    // 0x140ad231f: imul rdi, r11
    rdi = t258;

    // 0x140ad2323: add rcx, rax
    rcx = t259;

    // 0x140ad2326: add rcx, rsi
    rcx = t260;

    // 0x140ad2333: add rax, rcx
    rax = t261;

    // 0x140ad2336: add rax, rdi
    rax = t262;

    // 0x140ad235b: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3106;

    // 0x140ad2362: mov rax, r8
    rax = v7474;

    // 0x140ad2368: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5635;

    // 0x140ad236f: sub rdi, rax
    rdi = t263;

    // 0x140ad2372: mov rdx, rax
    rdx = v7606;

    // 0x140ad2375: add rcx, rdi
    rcx = t264;

    // 0x140ad2385: imul rcx, r15
    rcx = t265;

    // 0x140ad2389: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5592;

    // 0x140ad238d: add rdx, rax
    rdx = t266;

    // 0x140ad2390: add rdx, rcx
    rdx = t267;

    // 0x140ad23a5: add rcx, qword ptr [rbp - 0xa0]
    rcx = t268;

    // 0x140ad23ac: imul rcx, qword ptr [rbp - 0x70]
    rcx = t269;

    // 0x140ad23b1: add rax, rcx
    rax = t270;

    // 0x140ad23b4: add rax, 0x22dcb
    rax = t271;

    // 0x140ad23cc: imul rax, r15
    rax = t272;

    // 0x140ad23da: imul r15, rcx
    r15 = t273;

    // 0x140ad23e8: add rcx, r15
    rcx = t274;

    // 0x140ad23eb: imul rcx, qword ptr [rbp - 0x58]
    rcx = t275;

    // 0x140ad23f0: sub r15, rcx
    r15 = t276;

    // 0x140ad23fd: add rdx, r15
    rdx = t277;

    // 0x140ad2400: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7754;

    // 0x140ad2405: add rax, rsi
    rax = t278;

    // 0x140ad2408: add rax, rcx
    rax = t279;

    // 0x140ad240b: add rax, rdx
    rax = t280;

    // 0x140ad2418: add rcx, rax
    rcx = t281;

    // 0x140ad241b: add rcx, qword ptr [rbp - 0x40]
    rcx = t282;

    // 0x140ad2426: pop rbp
    rbp = v2057;

    // 0x1403ea01f: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6469;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6586;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6605;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6687;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6706;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6852;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6871;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6898;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7028;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7166;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v7840;

    // 0x140043b5b: mov rdi, rdx
    rdi = v7890;

    // 0x140043b5e: mov rbx, rcx
    rbx = v7834;

    // 0x140043b6b: mov rdx, rcx
    rdx = v7834;

    // 0x140043b6e: imul rdx, rax
    rdx = t283;

    // 0x140043b72: mov r15, rdx
    r15 = v8109;

    // 0x140043b75: shr r15, 0x20
    r15 = t284;

    // 0x140043b79: mov rcx, rdx
    rcx = v8109;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t285;

    // 0x140043b80: shr r15, cl
    r15 = t286;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t287;

    // 0x140043b90: imul r15, rax
    r15 = t288;

    // 0x140043b94: xor r15, rbx
    r15 = t289;

    // 0x140043ba1: imul rax, r15
    rax = t290;

    // 0x140043baf: xor r8, rax
    r8 = t291;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v8180;

    // 0x14027c200: mov rax, rcx
    rax = v8182;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t292;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t293;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t294;
    *(uint8_t*)0x7fff001fee4e = t295;
    *(uint8_t*)0x7fff001fee4d = t296;
    *(uint8_t*)0x7fff001fee4c = t297;
    *(uint8_t*)0x7fff001fee4b = t298;
    *(uint8_t*)0x7fff001fee4a = t299;
    *(uint8_t*)0x7fff001fee49 = t300;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t301;
    *(uint8_t*)0x7fff001fee76 = t302;
    *(uint8_t*)0x7fff001fee75 = t303;
    *(uint8_t*)0x7fff001fee74 = t304;
    *(uint8_t*)0x7fff001fee73 = t305;
    *(uint8_t*)0x7fff001fee72 = t306;
    *(uint8_t*)0x7fff001fee71 = t307;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t308;
    *(uint8_t*)0x7fff001fee96 = t309;
    *(uint8_t*)0x7fff001fee95 = t310;
    *(uint8_t*)0x7fff001fee94 = t311;
    *(uint8_t*)0x7fff001fee93 = t312;
    *(uint8_t*)0x7fff001fee92 = t313;
    *(uint8_t*)0x7fff001fee91 = t314;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t315;
    *(uint8_t*)0x7fff001feece = t316;
    *(uint8_t*)0x7fff001feecd = t317;
    *(uint8_t*)0x7fff001feecc = t318;
    *(uint8_t*)0x7fff001feecb = t319;
    *(uint8_t*)0x7fff001feeca = t320;
    *(uint8_t*)0x7fff001feec9 = t321;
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
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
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
    *(uint8_t*)0x7fff001fef2f = t329;
    *(uint8_t*)0x7fff001fef2e = t330;
    *(uint8_t*)0x7fff001fef2d = t331;
    *(uint8_t*)0x7fff001fef2c = t332;
    *(uint8_t*)0x7fff001fef2b = t333;
    *(uint8_t*)0x7fff001fef2a = t334;
    *(uint8_t*)0x7fff001fef29 = t335;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t336;
    *(uint8_t*)0x7fff001fef3e = t337;
    *(uint8_t*)0x7fff001fef3d = t338;
    *(uint8_t*)0x7fff001fef3c = t339;
    *(uint8_t*)0x7fff001fef3b = t340;
    *(uint8_t*)0x7fff001fef3a = t341;
    *(uint8_t*)0x7fff001fef39 = t342;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t343;
    *(uint8_t*)0x7fff001fef46 = t344;
    *(uint8_t*)0x7fff001fef45 = t345;
    *(uint8_t*)0x7fff001fef44 = t346;
    *(uint8_t*)0x7fff001fef43 = t347;
    *(uint8_t*)0x7fff001fef42 = t348;
    *(uint8_t*)0x7fff001fef41 = t349;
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
    *(uint8_t*)0x7fff001fef67 = t350;
    *(uint8_t*)0x7fff001fef66 = t351;
    *(uint8_t*)0x7fff001fef65 = t352;
    *(uint8_t*)0x7fff001fef64 = t353;
    *(uint8_t*)0x7fff001fef63 = t354;
    *(uint8_t*)0x7fff001fef62 = t355;
    *(uint8_t*)0x7fff001fef61 = t356;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t357;
    *(uint8_t*)0x7fff001fef96 = t358;
    *(uint8_t*)0x7fff001fef95 = t359;
    *(uint8_t*)0x7fff001fef94 = t360;
    *(uint8_t*)0x7fff001fef93 = t361;
    *(uint8_t*)0x7fff001fef92 = t362;
    *(uint8_t*)0x7fff001fef91 = t363;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t364;
    *(uint8_t*)0x7fff001fef9e = t365;
    *(uint8_t*)0x7fff001fef9d = t366;
    *(uint8_t*)0x7fff001fef9c = t367;
    *(uint8_t*)0x7fff001fef9b = t368;
    *(uint8_t*)0x7fff001fef9a = t369;
    *(uint8_t*)0x7fff001fef99 = t370;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042c53b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427da321: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427da332: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ad12e1: push rbp
    *(uint8_t*)0x7fff001fee37 = t350;
    *(uint8_t*)0x7fff001fee36 = t351;
    *(uint8_t*)0x7fff001fee35 = t352;
    *(uint8_t*)0x7fff001fee34 = t353;
    *(uint8_t*)0x7fff001fee33 = t354;
    *(uint8_t*)0x7fff001fee32 = t355;
    *(uint8_t*)0x7fff001fee31 = t356;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ad130d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9b74aceb12b2c1db;

    // 0x140ad1313: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2820;

    // 0x140ad1326: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9b74aceb12b2c1dc;

    // 0x140ad1338: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xcf7a6009c1573eea;

    // 0x140ad133f: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x140ad1354: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xcf7a6009c1573ee9;

    // 0x140ad136d: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2912;

    // 0x140ad137e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2927;

    // 0x140ad1382: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2878;

    // 0x140ad13a7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6740cbad25e6419;

    // 0x140ad13aa: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140ad13bb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6740cbad25e641a;

    // 0x140ad13ef: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3067;

    // 0x140ad1418: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3106;

    // 0x140ad1446: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3159;

    // 0x140ad14bd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t378;
    *(uint8_t*)0x7fff001fedfe = t379;
    *(uint8_t*)0x7fff001fedfd = t380;
    *(uint8_t*)0x7fff001fedfc = t381;
    *(uint8_t*)0x7fff001fedfb = t382;
    *(uint8_t*)0x7fff001fedfa = t383;
    *(uint8_t*)0x7fff001fedf9 = t384;
    *(uint64_t*)0x7fff001fedf8 = v3293;

    // 0x140ad14cf: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t385;
    *(uint8_t*)0x7fff001fedd6 = t386;
    *(uint8_t*)0x7fff001fedd5 = t387;
    *(uint8_t*)0x7fff001fedd4 = t388;
    *(uint8_t*)0x7fff001fedd3 = t389;
    *(uint8_t*)0x7fff001fedd2 = t390;
    *(uint8_t*)0x7fff001fedd1 = t391;
    *(uint64_t*)0x7fff001fedd0 = v3184;

    // 0x140ad14f8: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t392;
    *(uint8_t*)0x7fff001fed96 = t393;
    *(uint8_t*)0x7fff001fed95 = t394;
    *(uint8_t*)0x7fff001fed94 = t395;
    *(uint8_t*)0x7fff001fed93 = t396;
    *(uint8_t*)0x7fff001fed92 = t397;
    *(uint8_t*)0x7fff001fed91 = t398;
    *(uint64_t*)0x7fff001fed90 = v3280;

    // 0x140ad150c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t399;
    *(uint8_t*)0x7fff001fed9e = t400;
    *(uint8_t*)0x7fff001fed9d = t401;
    *(uint8_t*)0x7fff001fed9c = t402;
    *(uint8_t*)0x7fff001fed9b = t403;
    *(uint8_t*)0x7fff001fed9a = t404;
    *(uint8_t*)0x7fff001fed99 = t405;
    *(uint64_t*)0x7fff001fed98 = v3397;

    // 0x140ad1513: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t406;
    *(uint8_t*)0x7fff001fee2e = t406;

    // 0x140ad1552: cmp rsi, rax
    *(bytes<0>*)<sym> = t407;

    // 0x140ad1558: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3494;

    // 0x140ad155c: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t408;
    *(uint8_t*)0x7fff001fee2f = t408;

    // 0x140ad15d3: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t409;
    *(uint8_t*)0x7fff001fed4e = t410;
    *(uint8_t*)0x7fff001fed4d = t411;
    *(uint8_t*)0x7fff001fed4c = t412;
    *(uint8_t*)0x7fff001fed4b = t413;
    *(uint8_t*)0x7fff001fed4a = t414;
    *(uint8_t*)0x7fff001fed49 = t415;
    *(uint64_t*)0x7fff001fed48 = v3517;

    // 0x140ad1602: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t416;
    *(uint8_t*)0x7fff001fee1e = t417;
    *(uint8_t*)0x7fff001fee1d = t418;
    *(uint8_t*)0x7fff001fee1c = t419;
    *(uint8_t*)0x7fff001fee1b = t420;
    *(uint8_t*)0x7fff001fee1a = t421;
    *(uint8_t*)0x7fff001fee19 = t422;
    *(uint64_t*)0x7fff001fee18 = v3677;

    // 0x140ad1610: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t423;
    *(uint8_t*)0x7fff001feda6 = t424;
    *(uint8_t*)0x7fff001feda5 = t425;
    *(uint8_t*)0x7fff001feda4 = t426;
    *(uint8_t*)0x7fff001feda3 = t427;
    *(uint8_t*)0x7fff001feda2 = t428;
    *(uint8_t*)0x7fff001feda1 = t429;
    *(uint64_t*)0x7fff001feda0 = v3613;

    // 0x140ad1627: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t430;
    *(uint8_t*)0x7fff001fee16 = t431;
    *(uint8_t*)0x7fff001fee15 = t432;
    *(uint8_t*)0x7fff001fee14 = t433;
    *(uint8_t*)0x7fff001fee13 = t434;
    *(uint8_t*)0x7fff001fee12 = t435;
    *(uint8_t*)0x7fff001fee11 = t436;
    *(uint64_t*)0x7fff001fee10 = v3728;

    // 0x140ad166a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3104;

    // 0x140ad16e9: mov dword ptr [rbp - 0xa4], r11d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x140ad16f0: and r8d, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x140ad16f3: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t438;
    *(uint8_t*)0x7fff001fedce = t439;
    *(uint8_t*)0x7fff001fedcd = t440;
    *(uint8_t*)0x7fff001fedcc = t441;
    *(uint8_t*)0x7fff001fedcb = t442;
    *(uint8_t*)0x7fff001fedca = t443;
    *(uint8_t*)0x7fff001fedc9 = t444;
    *(uint64_t*)0x7fff001fedc8 = v3978;

    // 0x140ad170d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcae56c592b8c25b7;

    // 0x140ad1724: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3864;

    // 0x140ad174d: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x1;
    *(uint8_t*)0x7fff001fed16 = 0xed;
    *(uint8_t*)0x7fff001fed15 = 0x72;
    *(uint8_t*)0x7fff001fed14 = 0x9c;
    *(uint8_t*)0x7fff001fed13 = 0x6f;
    *(uint8_t*)0x7fff001fed12 = 0x3b;
    *(uint8_t*)0x7fff001fed11 = 0xfa;
    *(uint64_t*)0x7fff001fed10 = v3913;

    // 0x140ad1760: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x93da1a002410288b;

    // 0x140ad178f: mov ecx, r8d
    *(bytes<0>*)<sym> = t445;

    // 0x140ad17a6: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xa12683d95cf6efc6;

    // 0x140ad17b4: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4223;

    // 0x140ad17be: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3010;

    // 0x140ad17d9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4286;

    // 0x140ad17f9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4333;

    // 0x140ad1803: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4350;

    // 0x140ad180c: movzx ecx, dl
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x140ad1816: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4388;

    // 0x140ad187c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t448;
    *(uint8_t*)0x7fff001fed66 = t449;
    *(uint8_t*)0x7fff001fed65 = t450;
    *(uint8_t*)0x7fff001fed64 = t451;
    *(uint8_t*)0x7fff001fed63 = t452;
    *(uint8_t*)0x7fff001fed62 = t453;
    *(uint8_t*)0x7fff001fed61 = t454;
    *(uint64_t*)0x7fff001fed60 = v4479;

    // 0x140ad1890: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t455;
    *(uint8_t*)0x7fff001fecce = t456;
    *(uint8_t*)0x7fff001feccd = t457;
    *(uint8_t*)0x7fff001feccc = t458;
    *(uint8_t*)0x7fff001feccb = t459;
    *(uint8_t*)0x7fff001fecca = t460;
    *(uint8_t*)0x7fff001fecc9 = t461;
    *(uint64_t*)0x7fff001fecc8 = v4500;

    // 0x140ad18a7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t462;
    *(uint8_t*)0x7fff001fece6 = t463;
    *(uint8_t*)0x7fff001fece5 = t464;
    *(uint8_t*)0x7fff001fece4 = t465;
    *(uint8_t*)0x7fff001fece3 = t466;
    *(uint8_t*)0x7fff001fece2 = t467;
    *(uint8_t*)0x7fff001fece1 = t468;
    *(uint64_t*)0x7fff001fece0 = v4521;

    // 0x140ad18bb: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t469;
    *(uint8_t*)0x7fff001fecd6 = t470;
    *(uint8_t*)0x7fff001fecd5 = t471;
    *(uint8_t*)0x7fff001fecd4 = t472;
    *(uint8_t*)0x7fff001fecd3 = t473;
    *(uint8_t*)0x7fff001fecd2 = t474;
    *(uint8_t*)0x7fff001fecd1 = t475;
    *(uint64_t*)0x7fff001fecd0 = v4544;

    // 0x140ad18cf: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4572;

    // 0x140ad18da: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4587;

    // 0x140ad18e4: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4600;

    // 0x140ad1904: movzx eax, cl
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x140ad1949: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t478;
    *(uint8_t*)0x7fff001fecf6 = t479;
    *(uint8_t*)0x7fff001fecf5 = t480;
    *(uint8_t*)0x7fff001fecf4 = t481;
    *(uint8_t*)0x7fff001fecf3 = t482;
    *(uint8_t*)0x7fff001fecf2 = t483;
    *(uint8_t*)0x7fff001fecf1 = t484;
    *(uint64_t*)0x7fff001fecf0 = v4699;

    // 0x140ad1967: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t485;
    *(uint8_t*)0x7fff001fecee = t486;
    *(uint8_t*)0x7fff001feced = t487;
    *(uint8_t*)0x7fff001fecec = t488;
    *(uint8_t*)0x7fff001feceb = t489;
    *(uint8_t*)0x7fff001fecea = t490;
    *(uint8_t*)0x7fff001fece9 = t491;
    *(uint64_t*)0x7fff001fece8 = v4720;

    // 0x140ad1984: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4745;

    // 0x140ad198f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x94;
    *(uint8_t*)0x7fff001fede6 = 0x8;
    *(uint8_t*)0x7fff001fede5 = 0x9c;
    *(uint8_t*)0x7fff001fede4 = 0x45;
    *(uint8_t*)0x7fff001fede3 = 0x88;
    *(uint8_t*)0x7fff001fede2 = 0xe;
    *(uint8_t*)0x7fff001fede1 = 0x4a;
    *(uint64_t*)0x7fff001fede0 = v4760;

    // 0x140ad1998: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t492;
    *(uint8_t*)0x7fff001fed26 = t493;
    *(uint8_t*)0x7fff001fed25 = t494;
    *(uint8_t*)0x7fff001fed24 = t495;
    *(uint8_t*)0x7fff001fed23 = t496;
    *(uint8_t*)0x7fff001fed22 = t497;
    *(uint8_t*)0x7fff001fed21 = t498;
    *(uint64_t*)0x7fff001fed20 = v4773;

    // 0x140ad19a4: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4786;

    // 0x140ad19b5: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4801;

    // 0x140ad19c4: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t499;
    *(uint8_t*)0x7fff001fed06 = t500;
    *(uint8_t*)0x7fff001fed05 = t501;
    *(uint8_t*)0x7fff001fed04 = t502;
    *(uint8_t*)0x7fff001fed03 = t503;
    *(uint8_t*)0x7fff001fed02 = t504;
    *(uint8_t*)0x7fff001fed01 = t505;
    *(uint64_t*)0x7fff001fed00 = v4814;

    // 0x140ad19d3: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4827;

    // 0x140ad19e2: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4840;

    // 0x140ad19f1: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t506;
    *(uint8_t*)0x7fff001fecae = t507;
    *(uint8_t*)0x7fff001fecad = t508;
    *(uint8_t*)0x7fff001fecac = t509;
    *(uint8_t*)0x7fff001fecab = t510;
    *(uint8_t*)0x7fff001fecaa = t511;
    *(uint8_t*)0x7fff001feca9 = t512;
    *(uint64_t*)0x7fff001feca8 = v4853;

    // 0x140ad1a00: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4866;

    // 0x140ad1a0f: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4879;

    // 0x140ad1a1b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4892;

    // 0x140ad1a31: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v4909;

    // 0x140ad1b0f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t513;
    *(uint8_t*)0x7fff001fee26 = t514;
    *(uint8_t*)0x7fff001fee25 = t515;
    *(uint8_t*)0x7fff001fee24 = t516;
    *(uint8_t*)0x7fff001fee23 = t517;
    *(uint8_t*)0x7fff001fee22 = t518;
    *(uint8_t*)0x7fff001fee21 = t519;
    *(uint64_t*)0x7fff001fee20 = v5151;

    // 0x140ad1be1: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t520;
    *(uint8_t*)0x7fff001fed2e = t521;
    *(uint8_t*)0x7fff001fed2d = t522;
    *(uint8_t*)0x7fff001fed2c = t523;
    *(uint8_t*)0x7fff001fed2b = t524;
    *(uint8_t*)0x7fff001fed2a = t525;
    *(uint8_t*)0x7fff001fed29 = t526;
    *(uint64_t*)0x7fff001fed28 = v5268;

    // 0x140ad1c30: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5481;

    // 0x140ad1c75: cmp r8, rax
    *(bytes<0>*)<sym> = t527;

    // 0x140ad1c80: and ecx, edx
    *(bytes<0>*)<sym> = t528;

    // 0x140ad1c86: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t529;
    *(uint8_t*)0x7fff001fedee = t530;
    *(uint8_t*)0x7fff001feded = t531;
    *(uint8_t*)0x7fff001fedec = t532;
    *(uint8_t*)0x7fff001fedeb = t533;
    *(uint8_t*)0x7fff001fedea = t534;
    *(uint8_t*)0x7fff001fede9 = t535;
    *(uint64_t*)0x7fff001fede8 = v5592;

    // 0x140ad1c99: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5613;

    // 0x140ad1ca6: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t536;
    *(uint8_t*)0x7fff001fedae = t537;
    *(uint8_t*)0x7fff001fedad = t538;
    *(uint8_t*)0x7fff001fedac = t539;
    *(uint8_t*)0x7fff001fedab = t540;
    *(uint8_t*)0x7fff001fedaa = t541;
    *(uint8_t*)0x7fff001feda9 = t542;
    *(uint64_t*)0x7fff001feda8 = v5635;

    // 0x140ad1cdd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5687;

    // 0x140ad1cef: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5702;

    // 0x140ad1d01: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5717;

    // 0x140ad1d16: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5732;

    // 0x140ad1d38: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5753;

    // 0x140ad1d41: movzx edx, dl
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x140ad1d6a: and r9d, edx
    *(bytes<0>*)<sym> = t545;

    // 0x140ad1d6d: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t546;
    *(uint8_t*)0x7fff001fedc6 = t547;
    *(uint8_t*)0x7fff001fedc5 = t548;
    *(uint8_t*)0x7fff001fedc4 = t549;
    *(uint8_t*)0x7fff001fedc3 = t550;
    *(uint8_t*)0x7fff001fedc2 = t551;
    *(uint8_t*)0x7fff001fedc1 = t552;
    *(uint64_t*)0x7fff001fedc0 = v5820;

    // 0x140ad1d7f: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t553;
    *(uint8_t*)0x7fff001fed96 = t554;
    *(uint8_t*)0x7fff001fed95 = t555;
    *(uint8_t*)0x7fff001fed94 = t556;
    *(uint8_t*)0x7fff001fed93 = t557;
    *(uint8_t*)0x7fff001fed92 = t558;
    *(uint8_t*)0x7fff001fed91 = t559;
    *(uint64_t*)0x7fff001fed90 = v5849;

    // 0x140ad1dc0: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t560;
    *(uint8_t*)0x7fff001feda6 = t561;
    *(uint8_t*)0x7fff001feda5 = t562;
    *(uint8_t*)0x7fff001feda4 = t563;
    *(uint8_t*)0x7fff001feda3 = t564;
    *(uint8_t*)0x7fff001feda2 = t565;
    *(uint8_t*)0x7fff001feda1 = t566;
    *(uint64_t*)0x7fff001feda0 = v5918;

    // 0x140ad1e04: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5979;

    // 0x140ad1ec5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t567;
    *(uint8_t*)0x7fff001fedf6 = t568;
    *(uint8_t*)0x7fff001fedf5 = t569;
    *(uint8_t*)0x7fff001fedf4 = t570;
    *(uint8_t*)0x7fff001fedf3 = t571;
    *(uint8_t*)0x7fff001fedf2 = t572;
    *(uint8_t*)0x7fff001fedf1 = t573;
    *(uint64_t*)0x7fff001fedf0 = v6228;

    // 0x140ad1ee7: mov edx, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x140ad1f08: movzx edi, dl
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x140ad1f0b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t577;
    *(uint8_t*)0x7fff001fedde = t578;
    *(uint8_t*)0x7fff001feddd = t579;
    *(uint8_t*)0x7fff001feddc = t580;
    *(uint8_t*)0x7fff001feddb = t581;
    *(uint8_t*)0x7fff001fedda = t582;
    *(uint8_t*)0x7fff001fedd9 = t583;
    *(uint64_t*)0x7fff001fedd8 = v6312;

    // 0x140ad1f87: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t584;
    *(uint8_t*)0x7fff001fee46 = t585;
    *(uint8_t*)0x7fff001fee45 = t586;
    *(uint8_t*)0x7fff001fee44 = t587;
    *(uint8_t*)0x7fff001fee43 = t588;
    *(uint8_t*)0x7fff001fee42 = t589;
    *(uint8_t*)0x7fff001fee41 = t590;
    *(uint64_t*)0x7fff001fee40 = v6477;

    // 0x140ad1f8b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v6469;

    // 0x140ad1fb6: mov qword ptr [r12 + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v6511;

    // 0x140ad1fbb: mov qword ptr [r12 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v6524;

    // 0x140ad1fe3: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
    *(uint64_t*)0x7fff001fee70 = v6586;

    // 0x140ad1fef: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t605;
    *(uint8_t*)0x7fff001fee96 = t606;
    *(uint8_t*)0x7fff001fee95 = t607;
    *(uint8_t*)0x7fff001fee94 = t608;
    *(uint8_t*)0x7fff001fee93 = t609;
    *(uint8_t*)0x7fff001fee92 = t610;
    *(uint8_t*)0x7fff001fee91 = t611;
    *(uint64_t*)0x7fff001fee90 = v6605;

    // 0x140ad2017: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v6641;

    // 0x140ad201c: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v6622;

    // 0x140ad2039: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t612;
    *(uint8_t*)0x7fff001feece = t613;
    *(uint8_t*)0x7fff001feecd = t614;
    *(uint8_t*)0x7fff001feecc = t615;
    *(uint8_t*)0x7fff001feecb = t616;
    *(uint8_t*)0x7fff001feeca = t617;
    *(uint8_t*)0x7fff001feec9 = t618;
    *(uint64_t*)0x7fff001feec8 = v6687;

    // 0x140ad2048: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t619;
    *(uint8_t*)0x7fff001fef2e = t620;
    *(uint8_t*)0x7fff001fef2d = t621;
    *(uint8_t*)0x7fff001fef2c = t622;
    *(uint8_t*)0x7fff001fef2b = t623;
    *(uint8_t*)0x7fff001fef2a = t624;
    *(uint8_t*)0x7fff001fef29 = t625;
    *(uint64_t*)0x7fff001fef28 = v6706;

    // 0x140ad20df: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t626;
    *(uint8_t*)0x7fff001fef36 = t627;
    *(uint8_t*)0x7fff001fef35 = t628;
    *(uint8_t*)0x7fff001fef34 = t629;
    *(uint8_t*)0x7fff001fef33 = t630;
    *(uint8_t*)0x7fff001fef32 = t631;
    *(uint8_t*)0x7fff001fef31 = t632;
    *(uint64_t*)0x7fff001fef30 = v6852;

    // 0x140ad20ee: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6871;

    // 0x140ad2104: mov qword ptr [r12 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t633;
    *(uint8_t*)0x7fff001fef96 = t634;
    *(uint8_t*)0x7fff001fef95 = t635;
    *(uint8_t*)0x7fff001fef94 = t636;
    *(uint8_t*)0x7fff001fef93 = t637;
    *(uint8_t*)0x7fff001fef92 = t638;
    *(uint8_t*)0x7fff001fef91 = t639;
    *(uint64_t*)0x7fff001fef90 = v6898;

    // 0x140ad21a9: mov qword ptr [r12 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t640;
    *(uint8_t*)0x7fff001fef9e = t641;
    *(uint8_t*)0x7fff001fef9d = t642;
    *(uint8_t*)0x7fff001fef9c = t643;
    *(uint8_t*)0x7fff001fef9b = t644;
    *(uint8_t*)0x7fff001fef9a = t645;
    *(uint8_t*)0x7fff001fef99 = t646;
    *(uint64_t*)0x7fff001fef98 = v7028;

    // 0x140ad21be: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7107;

    // 0x140ad2226: mov qword ptr [r12 + 0x168], r11
    *(uint64_t*)0x7fff001fefa8 = v7115;

    // 0x140ad224c: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v7166;

    // 0x140ad22ad: mov qword ptr [r12 + 0x178], rsi
    *(uint64_t*)0x7fff001fefb8 = v7401;

    // 0x140ad22b5: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v7409;

    // 0x140ad2339: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t647;
    *(uint8_t*)0x7fff001fefde = t648;
    *(uint8_t*)0x7fff001fefdd = t649;
    *(uint8_t*)0x7fff001fefdc = t650;
    *(uint8_t*)0x7fff001fefdb = t651;
    *(uint8_t*)0x7fff001fefda = t652;
    *(uint8_t*)0x7fff001fefd9 = t653;
    *(uint64_t*)0x7fff001fefd8 = v7564;

    // 0x140ad2393: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t654;
    *(uint8_t*)0x7fff001fefe6 = t655;
    *(uint8_t*)0x7fff001fefe5 = t656;
    *(uint8_t*)0x7fff001fefe4 = t657;
    *(uint8_t*)0x7fff001fefe3 = t658;
    *(uint8_t*)0x7fff001fefe2 = t659;
    *(uint8_t*)0x7fff001fefe1 = t660;
    *(uint64_t*)0x7fff001fefe0 = v7658;

    // 0x140ad23ba: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t661;
    *(uint8_t*)0x7fff001fefee = t662;
    *(uint8_t*)0x7fff001fefed = t663;
    *(uint8_t*)0x7fff001fefec = t664;
    *(uint8_t*)0x7fff001fefeb = t665;
    *(uint8_t*)0x7fff001fefea = t666;
    *(uint8_t*)0x7fff001fefe9 = t667;
    *(uint64_t*)0x7fff001fefe8 = v7699;

    // 0x1403ea022: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x1403ea027;

    // 0x1403ea02f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x1403ea033;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t668;
    *(uint8_t*)0x7fff001feff6 = t669;
    *(uint8_t*)0x7fff001feff5 = t670;
    *(uint8_t*)0x7fff001feff4 = t671;
    *(uint8_t*)0x7fff001feff3 = t672;
    *(uint8_t*)0x7fff001feff2 = t673;
    *(uint8_t*)0x7fff001feff1 = t674;
    *(uint64_t*)0x7fff001feff0 = v7870;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t675;
    *(uint8_t*)0x7fff001fefee = t676;
    *(uint8_t*)0x7fff001fefed = t677;
    *(uint8_t*)0x7fff001fefec = t678;
    *(uint8_t*)0x7fff001fefeb = t679;
    *(uint8_t*)0x7fff001fefea = t680;
    *(uint8_t*)0x7fff001fefe9 = t681;
    *(uint64_t*)0x7fff001fefe8 = v7846;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t682;
    *(uint8_t*)0x7fff001fefe6 = t683;
    *(uint8_t*)0x7fff001fefe5 = t684;
    *(uint8_t*)0x7fff001fefe4 = t685;
    *(uint8_t*)0x7fff001fefe3 = t686;
    *(uint8_t*)0x7fff001fefe2 = t687;
    *(uint8_t*)0x7fff001fefe1 = t688;
    *(uint64_t*)0x7fff001fefe0 = v7868;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7844;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t689;
    *(uint8_t*)0x7fff001fefd6 = t690;
    *(uint8_t*)0x7fff001fefd5 = t691;
    *(uint8_t*)0x7fff001fefd4 = t692;
    *(uint8_t*)0x7fff001fefd3 = t693;
    *(uint8_t*)0x7fff001fefd2 = t694;
    *(uint8_t*)0x7fff001fefd1 = t695;
    *(uint64_t*)0x7fff001fefd0 = v7854;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t696;
    *(uint8_t*)0x7fff001fefce = t697;
    *(uint8_t*)0x7fff001fefcd = t698;
    *(uint8_t*)0x7fff001fefcc = t699;
    *(uint8_t*)0x7fff001fefcb = t700;
    *(uint8_t*)0x7fff001fefca = t701;
    *(uint8_t*)0x7fff001fefc9 = t702;
    *(uint64_t*)0x7fff001fefc8 = v7886;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t703;
    *(uint8_t*)0x7fff001fefc6 = t704;
    *(uint8_t*)0x7fff001fefc5 = t705;
    *(uint8_t*)0x7fff001fefc4 = t706;
    *(uint8_t*)0x7fff001fefc3 = t707;
    *(uint8_t*)0x7fff001fefc2 = t708;
    *(uint8_t*)0x7fff001fefc1 = t709;
    *(uint64_t*)0x7fff001fefc0 = v7884;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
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

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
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

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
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

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t710;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t711;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xf0;
    *(uint64_t*)0x7fff001fee80 = v8101;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v8207;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t712;
    *(uint8_t*)0x7fff001fee6e = t713;
    *(uint8_t*)0x7fff001fee6d = t714;
    *(uint8_t*)0x7fff001fee6c = t715;
    *(uint8_t*)0x7fff001fee6b = t716;
    *(uint8_t*)0x7fff001fee6a = t717;
    *(uint8_t*)0x7fff001fee69 = t718;
    *(uint64_t*)0x7fff001fee68 = v8166;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v8209;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v8182;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v8203;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t719;
    *(uint8_t*)0x7fff001fee16 = t720;
    *(uint8_t*)0x7fff001fee15 = t721;
    *(uint8_t*)0x7fff001fee14 = t722;
    *(uint8_t*)0x7fff001fee13 = t723;
    *(uint8_t*)0x7fff001fee12 = t724;
    *(uint8_t*)0x7fff001fee11 = t725;
    *(uint64_t*)0x7fff001fee10 = v8103;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint8_t*)0x7fff001fee00 = 0xa9;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
