# Devirtualized pseudocode — chain driver_1404048f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404048f3` |
| seed | `0xa9888e7171bd2ab6` |
| insns_emulated | `1270` |
| expected_insns | `1126` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1125 |
| raw mem_writes | 1546 |
| stmts after lifting | 2671 |
| constant-only writes before fold | 1526 |
| constant-only writes after fold  | 1526 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 846 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3217)
    t2 = zext<?>(v3223)
    t3 = (v3228 ^ v3226)
    t4 = (v3232 * v3226)
    t5 = (v3243 >> 0x3c)
    t6 = (v3252 >> 0x20)
    t7 = (v3254 >> (zext<64>(extract<7:0>(v3245)) & 0x3f))
    t8 = (v3270 ^ v3268)
    t9 = (v3272 * v3268)
   t10 = (v3283 >> 0x3c)
   t11 = (v3292 >> 0x20)
   t12 = (v3294 >> (zext<64>(extract<7:0>(v3285)) & 0x3f))
   t13 = (v3261 ^ v3239)
   t14 = (v3308 * v3226)
   t15 = (v3301 ^ v3279)
   t16 = (v3319 * v3268)
   t17 = (v3326 ^ v3315)
   t18 = (v3337 ^ v3330)
   t19 = (v3359 ^ v3346)
   t20 = (v3361 * v3346)
   t21 = (v3372 >> 0x3c)
   t22 = (v3381 >> 0x20)
   t23 = (v3383 >> (zext<64>(extract<7:0>(v3374)) & 0x3f))
   t24 = (v3390 ^ v3368)
   t25 = (v3397 * v3346)
   t26 = (v3404 ^ v3315)
   t27 = (v3426 ^ v3408)
   t28 = (v3437 ^ v3435)
   t29 = (v3439 * v3435)
   t30 = (v3450 >> 0x3c)
   t31 = (v3459 >> 0x20)
   t32 = (v3461 >> (zext<64>(extract<7:0>(v3452)) & 0x3f))
   t33 = (v3428 | v3339)
   t34 = (v3468 ^ v3446)
   t35 = (v3482 * v3435)
   t36 = (v3489 ^ v3315)
   t37 = (v3500 ^ v3493)
   t38 = (v3502 | v3475)
   t39 = concat(0x0, ((v3544 == 1) ? 0x1 : 0x0))
   t40 = (v3572 ^ v3570)
   t41 = (v3576 * v3570)
   t42 = (v3587 >> 0x3c)
   t43 = (v3596 >> 0x20)
   t44 = (v3598 >> (zext<64>(extract<7:0>(v3589)) & 0x3f))
   t45 = (v3614 ^ v3612)
   t46 = (v3616 * v3612)
   t47 = (v3627 >> 0x3c)
   t48 = (v3636 >> 0x20)
   t49 = (v3638 >> (zext<64>(extract<7:0>(v3629)) & 0x3f))
   t50 = (v3605 ^ v3583)
   t51 = (v3652 * v3570)
   t52 = (v3645 ^ v3623)
   t53 = (v3663 * v3612)
   t54 = (v3670 ^ v3659)
   t55 = concat(extract<63:8>(v3315), ((v3689 == 0) ? 0x1 : 0x0))
   t56 = (v3710 ^ v3697)
   t57 = (v3712 * v3697)
   t58 = (v3723 >> 0x3c)
   t59 = (v3732 >> 0x20)
   t60 = (v3734 >> (zext<64>(extract<7:0>(v3725)) & 0x3f))
   t61 = (v3741 ^ v3719)
   t62 = (v3748 * v3697)
   t63 = (v3755 ^ v3659)
   t64 = concat(extract<63:8>(v3623), ((v3774 == 0) ? 0x1 : 0x0))
   t65 = (v3784 ^ v3782)
   t66 = (v3786 * v3782)
   t67 = (v3797 >> 0x3c)
   t68 = (v3806 >> 0x20)
   t69 = (v3808 >> (zext<64>(extract<7:0>(v3799)) & 0x3f))
   t70 = (v3815 ^ v3793)
   t71 = (v3822 * v3782)
   t72 = (v3829 ^ v3659)
   t73 = zext<?>(v3840)
   t74 = concat(extract<63:8>(v3841), (((v3774 == 0) ? 0x1 : 0x0) | ((v3689 == 0) ? 0x1 : 0x0)))
   t75 = concat(0x19cb9bb125d8a3, ((v3858 == 0) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v3841), ((((v3774 == 0) ? 0x1 : 0x0) | ((v3689 == 0) ? 0x1 : 0x0)) | ((v3858 == 0) ? 0x1 : 0x0)))
   t77 = zext<?>(v3978)
   t78 = zext<?>(v3981)
   t79 = (v4324 ^ v4322)
   t80 = (v4328 * v4322)
   t81 = (v4339 >> 0x3c)
   t82 = (v4348 >> 0x20)
   t83 = (v4350 >> (zext<64>(extract<7:0>(v4341)) & 0x3f))
   t84 = (v4366 ^ v4364)
   t85 = (v4370 * v4364)
   t86 = (v4381 >> 0x3c)
   t87 = (v4390 >> 0x20)
   t88 = (v4392 >> (zext<64>(extract<7:0>(v4383)) & 0x3f))
   t89 = (v4357 ^ v4335)
   t90 = (v4406 * v4322)
   t91 = (v4399 ^ v4377)
   t92 = (v4417 * v4364)
   t93 = (v4413 ^ v4424)
   t94 = concat(0x0, ((v4478 == 1) ? 0x1 : 0x0))
   t95 = (v4501 ^ v4486)
   t96 = (v4503 * v4486)
   t97 = (v4514 >> 0x3c)
   t98 = (v4523 >> 0x20)
   t99 = (v4525 >> (zext<64>(extract<7:0>(v4516)) & 0x3f))
  t100 = (v4532 ^ v4510)
  t101 = (v4539 * v4486)
  t102 = (v4546 ^ v4424)
  t103 = concat(extract<63:8>(v4368), ((v4576 == 1) ? 0x1 : 0x0))
  t104 = (v4586 ^ v4584)
  t105 = (v4588 * v4584)
  t106 = (v4599 >> 0x3c)
  t107 = (v4608 >> 0x20)
  t108 = (v4610 >> (zext<64>(extract<7:0>(v4601)) & 0x3f))
  t109 = (v4617 ^ v4595)
  t110 = (v4624 * v4584)
  t111 = (v4631 ^ v4424)
  t112 = concat(extract<63:8>(v4488), ((v4650 == 1) ? 0x1 : 0x0))
  t113 = concat(extract<63:8>(v4368), (((v4576 == 1) ? 0x1 : 0x0) & ((v4478 == 1) ? 0x1 : 0x0)))
  t114 = concat(extract<63:8>(v4368), ((((v4576 == 1) ? 0x1 : 0x0) & ((v4478 == 1) ? 0x1 : 0x0)) & ((v4650 == 1) ? 0x1 : 0x0)))
  t115 = zext<?>(v4779)
  t116 = zext<?>(v4782)
  t117 = (v5082 | v5069)
  t118 = (v5109 * v5100)
  t119 = (v5115 + v5111)
  t120 = (v5152 | v5107)
  t121 = (v5208 * v5201)
  t122 = (v5214 + v5210)
  t123 = (v5226 | v5150)
  t124 = (v5228 | v5235)
  t125 = (v5244 | v5251)
  t126 = (v5253 | v4430)
  t127 = (v5267 * v5260)
  t128 = (v5273 + v5269)
  t129 = (v5125 * v2051)
  t130 = (v5275 * v2059)
  t131 = (v5607 ^ v5605)
  t132 = (v5609 * v5605)
  t133 = (v5620 >> 0x3c)
  t134 = (v5629 >> 0x20)
  t135 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
  t136 = (v5638 ^ v5616)
  t137 = (v5666 * v5605)
  t138 = (v5673 ^ v3315)
  t139 = (v5766 + v5719)
  t140 = (v5768 * v5251)
  t141 = (v5782 - v5776)
  t142 = (v5792 + v5776)
  t143 = (v5804 - v5796)
  t144 = (v5814 + v5806)
  t145 = (v5824 * v5100)
  t146 = (v5830 + v5826)
  t147 = (v5832 * v5840)
  t148 = (v5840 ^ v5857)
  t149 = (v5859 * v5857)
  t150 = (v5870 >> 0x3c)
  t151 = (v5879 >> 0x20)
  t152 = (v5881 >> (zext<64>(extract<7:0>(v5872)) & 0x3f))
  t153 = (v5897 + v5796)
  t154 = (v5888 ^ v5866)
  t155 = (v5909 * v5857)
  t156 = (v5916 ^ v4424)
  t157 = (v5927 - v5901)
  t158 = (v5920 - v5901)
  t159 = (v5941 - v5937)
  t160 = (v5957 + v5949)
  t161 = (v5959 * v6105)
  t162 = (v5937 + v6107)
  t163 = (v6111 + v5901)
  t164 = (v6121 - v5901)
  t165 = (v6123 - v5937)
  t166 = (v6131 - v6107)
  t167 = (v6147 - v6113)
  t168 = (v6139 - v6157)
  t169 = (v6169 + v6161)
  t170 = (v6113 + v5330)
  t171 = (v6179 + v6157)
  t172 = (v6195 + v6187)
  t173 = (v6228 * v6230)
  t174 = (v6236 * v6230)
  t175 = (v6242 * v6238)
  t176 = (v6244 + v6232)
  t177 = (v6256 * v6238)
  t178 = (v6273 * v6230)
  t179 = (v6275 + v6258)
  t180 = (v6293 * v6230)
  t181 = (v6258 - v6289)
  t182 = (v6295 + v6299)
  t183 = (v6279 - v6289)
  t184 = (v6319 - v6315)
  t185 = (v6230 * v6271)
  t186 = (v6335 + v2830)
  t187 = (v6339 + v6349)
  t188 = (v6356 + v6299)
  t189 = (v6372 * v6105)
  t190 = (v6364 - v6315)
  t191 = (v6378 - v6374)
  t192 = (v6394 + v6386)
  t193 = (v6289 + v6248)
  t194 = (v6404 + v6315)
  t195 = (v6327 - v6374)
  t196 = (v6412 + v6374)
  t197 = (v6420 - v6438)
  t198 = (v6428 + v6438)
  t199 = (v6498 - v6500)
  t200 = (v6514 * v6500)
  t201 = (v6500 + v6510)
  t202 = (v6516 - v6510)
  t203 = (v6574 * v6496)
  t204 = (v6264 | v3982)
  t205 = (v6582 * v6496)
  t206 = (v6595 * v6593)
  t207 = (v6597 + v6578)
  t208 = (v6589 * v6572)
  t209 = (v6613 * v6576)
  t210 = (v6576 * v6593)
  t211 = (v6615 + v6609)
  t212 = (v6619 + v6609)
  t213 = (v6601 + v6641)
  t214 = (v6631 - v6641)
  t215 = (v6653 * v6779)
  t216 = (v6786 + v6645)
  t217 = concat(0x0, ((v3858 == 0) ? 0x1 : 0x0))
  t218 = concat(0x0, (((v3858 == 0) ? 0x1 : 0x0) | ((v3774 == 0) ? 0x1 : 0x0)))
  t219 = concat(0x0, ((((v3858 == 0) ? 0x1 : 0x0) | ((v3774 == 0) ? 0x1 : 0x0)) | ((v3689 == 0) ? 0x1 : 0x0)))
  t220 = zext<?>(v7071)
  t221 = zext<?>(v7074)
  t222 = concat(0x0, (((v4478 == 1) ? 0x1 : 0x0) & ((v4650 == 1) ? 0x1 : 0x0)))
  t223 = concat(0x0, ((((v4478 == 1) ? 0x1 : 0x0) & ((v4650 == 1) ? 0x1 : 0x0)) & ((v4576 == 1) ? 0x1 : 0x0)))
  t224 = zext<?>(v7185)
  t225 = zext<?>(v7190)
  t226 = zext<?>(v7284)
  t227 = zext<?>(v7292)
  t228 = (v7497 | v4783)
  t229 = (v7504 * v7515)
  t230 = (v7521 * v7511)
  t231 = -(v7517)
  t232 = (v7527 - v7517)
  t233 = (v7517 + v7470)
  t234 = (v7545 - v7561)
  t235 = (v7553 + v7561)
  t236 = (v7581 + v7573)
  t237 = (v7869 + v5719)
  t238 = (v7871 * v7879)
  t239 = (v7885 - v7881)
  t240 = (v7897 + v7881)
  t241 = (v7909 - v7901)
  t242 = (v7919 + v7911)
  t243 = (v7935 - v7901)
  t244 = (v7937 - v7931)
  t245 = (v7959 - v7901)
  t246 = (v7961 - v7931)
  t247 = (v7969 - v7955)
  t248 = (v7987 + v7985)
  t249 = (v7901 + v5330)
  t250 = (v7997 + v7931)
  t251 = (v8005 + v7955)
  t252 = (v8021 + v8013)
  t253 = (v8056 * v7879)
  t254 = (v8062 * v7879)
  t255 = (v8068 + v8064)
  t256 = (v8064 - v8078)
  t257 = (v8090 + v8082)
  t258 = (v8082 - v8100)
  t259 = (v8112 + v8104)
  t260 = (v8104 - v8122)
  t261 = (v8134 + v8126)
  t262 = (v8136 * v4783)
  t263 = (v8126 - v8144)
  t264 = (v8156 + v8148)
  t265 = (v8148 - v8166)
  t266 = (v8178 + v8170)
  t267 = (v8058 + v3118)
  t268 = (v8192 + v8078)
  t269 = (v8200 + v8100)
  t270 = (v8208 + v8122)
  t271 = (v8216 + v8144)
  t272 = (v8224 + v8166)
  t273 = (v8248 + v8240)
  t274 = (v8250 + v6209)
  t275 = (v8350 * v8565)
  t276 = (v8571 >> 0x20)
  t277 = (v8580 >> 0x3c)
  t278 = (v8573 >> (zext<64>(extract<7:0>(v8582)) & 0x3f))
  t279 = (v8589 ^ v8567)
  t280 = (v8598 * v8565)
  t281 = (v8605 ^ v8561)
  t282 = (v8616 * v8609)
  t283 = (v8622 ^ v8618)
  t284 = concat(extract<63:8>(v8624), 0x0)
  t285 = concat(extract<63:8>(v8624), 0x8)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2056)
  t315 = extract<55:48>(v2056)
  t316 = extract<47:40>(v2056)
  t317 = extract<39:32>(v2056)
  t318 = extract<31:24>(v2056)
  t319 = extract<23:16>(v2056)
  t320 = extract<15:8>(v2056)
  t321 = extract<63:56>(v2051)
  t322 = extract<55:48>(v2051)
  t323 = extract<47:40>(v2051)
  t324 = extract<39:32>(v2051)
  t325 = extract<31:24>(v2051)
  t326 = extract<23:16>(v2051)
  t327 = extract<15:8>(v2051)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2055)
  t336 = extract<55:48>(v2055)
  t337 = extract<47:40>(v2055)
  t338 = extract<39:32>(v2055)
  t339 = extract<31:24>(v2055)
  t340 = extract<23:16>(v2055)
  t341 = extract<15:8>(v2055)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v2403)
  t350 = extract<55:48>(v2403)
  t351 = extract<47:40>(v2403)
  t352 = extract<39:32>(v2403)
  t353 = extract<31:24>(v2403)
  t354 = extract<23:16>(v2403)
  t355 = extract<15:8>(v2403)
  t356 = extract<63:56>(v2059)
  t357 = extract<55:48>(v2059)
  t358 = extract<47:40>(v2059)
  t359 = extract<39:32>(v2059)
  t360 = extract<31:24>(v2059)
  t361 = extract<23:16>(v2059)
  t362 = extract<15:8>(v2059)
  t363 = extract<63:56>(v2049)
  t364 = extract<55:48>(v2049)
  t365 = extract<47:40>(v2049)
  t366 = extract<39:32>(v2049)
  t367 = extract<31:24>(v2049)
  t368 = extract<23:16>(v2049)
  t369 = extract<15:8>(v2049)
  t370 = extract<63:56>(v3204)
  t371 = extract<55:48>(v3204)
  t372 = extract<47:40>(v3204)
  t373 = extract<39:32>(v3204)
  t374 = extract<31:24>(v3204)
  t375 = extract<23:16>(v3204)
  t376 = extract<15:8>(v3204)
  t377 = (extract<31:0>(v3204) * 0xcb020783)
  t378 = extract<7:0>(v3217)
  t379 = zext<?>(v3222)
  t380 = extract<63:56>(v3230)
  t381 = extract<55:48>(v3230)
  t382 = extract<47:40>(v3230)
  t383 = extract<39:32>(v3230)
  t384 = extract<31:24>(v3223)
  t385 = extract<23:16>(v3223)
  t386 = extract<15:8>(v3223)
  t387 = extract<63:56>(v3315)
  t388 = extract<55:48>(v3315)
  t389 = extract<47:40>(v3315)
  t390 = extract<39:32>(v3315)
  t391 = extract<31:24>(v3315)
  t392 = extract<23:16>(v3315)
  t393 = extract<15:8>(v3315)
  t394 = ((v3544 == 1) ? 0x1 : 0x0)
  t395 = extract<31:0>(v3546)
  t396 = (v3674 - v3681)
  t397 = ((v3689 == 0) ? 0x1 : 0x0)
  t398 = extract<63:56>(v3574)
  t399 = extract<55:48>(v3574)
  t400 = extract<47:40>(v3574)
  t401 = extract<39:32>(v3574)
  t402 = extract<31:24>(v3574)
  t403 = extract<23:16>(v3574)
  t404 = extract<15:8>(v3574)
  t405 = (v3759 - v3766)
  t406 = ((v3774 == 0) ? 0x1 : 0x0)
  t407 = extract<31:0>(v3776)
  t408 = (v3833 - v3850)
  t409 = ((v3858 == 0) ? 0x1 : 0x0)
  t410 = ((((v3774 == 0) ? 0x1 : 0x0) | ((v3689 == 0) ? 0x1 : 0x0)) | ((v3858 == 0) ? 0x1 : 0x0))
  t411 = zext<?>(v3977)
  t412 = (v3978 & extract<31:0>(v3546))
  t413 = extract<63:56>(v3982)
  t414 = extract<55:48>(v3982)
  t415 = extract<47:40>(v3982)
  t416 = extract<39:32>(v3982)
  t417 = extract<31:24>(v3981)
  t418 = extract<23:16>(v3981)
  t419 = extract<15:8>(v3981)
  t420 = (v4463 - v4470)
  t421 = ((v4478 == 1) ? 0x1 : 0x0)
  t422 = extract<63:56>(v4368)
  t423 = extract<55:48>(v4368)
  t424 = extract<47:40>(v4368)
  t425 = extract<39:32>(v4368)
  t426 = extract<31:24>(v4368)
  t427 = extract<23:16>(v4368)
  t428 = extract<15:8>(v4368)
  t429 = extract<63:56>(v4424)
  t430 = extract<55:48>(v4424)
  t431 = extract<47:40>(v4424)
  t432 = extract<39:32>(v4424)
  t433 = extract<31:24>(v4424)
  t434 = extract<23:16>(v4424)
  t435 = extract<15:8>(v4424)
  t436 = (v4550 - v4568)
  t437 = ((v4576 == 1) ? 0x1 : 0x0)
  t438 = (v4635 - v4642)
  t439 = ((v4650 == 1) ? 0x1 : 0x0)
  t440 = ((((v4576 == 1) ? 0x1 : 0x0) & ((v4478 == 1) ? 0x1 : 0x0)) & ((v4650 == 1) ? 0x1 : 0x0))
  t441 = zext<?>(v4778)
  t442 = (v4779 & 0x1)
  t443 = extract<63:56>(v4783)
  t444 = extract<55:48>(v4783)
  t445 = extract<47:40>(v4783)
  t446 = extract<39:32>(v4783)
  t447 = extract<31:24>(v4782)
  t448 = extract<23:16>(v4782)
  t449 = extract<15:8>(v4782)
  t450 = extract<63:56>(v5107)
  t451 = extract<55:48>(v5107)
  t452 = extract<47:40>(v5107)
  t453 = extract<39:32>(v5107)
  t454 = extract<31:24>(v5107)
  t455 = extract<23:16>(v5107)
  t456 = extract<15:8>(v5107)
  t457 = extract<63:56>(v5285)
  t458 = extract<55:48>(v5285)
  t459 = extract<47:40>(v5285)
  t460 = extract<39:32>(v5285)
  t461 = extract<31:24>(v5285)
  t462 = extract<23:16>(v5285)
  t463 = extract<15:8>(v5285)
  t464 = extract<63:56>(v5315)
  t465 = extract<55:48>(v5315)
  t466 = extract<47:40>(v5315)
  t467 = extract<39:32>(v5315)
  t468 = extract<31:24>(v5315)
  t469 = extract<23:16>(v5315)
  t470 = extract<15:8>(v5315)
  t471 = extract<63:56>(v5343)
  t472 = extract<55:48>(v5343)
  t473 = extract<47:40>(v5343)
  t474 = extract<39:32>(v5343)
  t475 = extract<31:24>(v5343)
  t476 = extract<23:16>(v5343)
  t477 = extract<15:8>(v5343)
  t478 = extract<63:56>(v5395)
  t479 = extract<55:48>(v5395)
  t480 = extract<47:40>(v5395)
  t481 = extract<39:32>(v5395)
  t482 = extract<31:24>(v5395)
  t483 = extract<23:16>(v5395)
  t484 = extract<15:8>(v5395)
  t485 = extract<63:56>(v5719)
  t486 = extract<55:48>(v5719)
  t487 = extract<47:40>(v5719)
  t488 = extract<39:32>(v5719)
  t489 = extract<31:24>(v5719)
  t490 = extract<23:16>(v5719)
  t491 = extract<15:8>(v5719)
  t492 = extract<63:56>(v5842)
  t493 = extract<55:48>(v5842)
  t494 = extract<47:40>(v5842)
  t495 = extract<39:32>(v5842)
  t496 = extract<31:24>(v5842)
  t497 = extract<23:16>(v5842)
  t498 = extract<15:8>(v5842)
  t499 = extract<63:56>(v6209)
  t500 = extract<55:48>(v6209)
  t501 = extract<47:40>(v6209)
  t502 = extract<39:32>(v6209)
  t503 = extract<31:24>(v6209)
  t504 = extract<23:16>(v6209)
  t505 = extract<15:8>(v6209)
  t506 = extract<63:56>(v6464)
  t507 = extract<55:48>(v6464)
  t508 = extract<47:40>(v6464)
  t509 = extract<39:32>(v6464)
  t510 = extract<31:24>(v6464)
  t511 = extract<23:16>(v6464)
  t512 = extract<15:8>(v6464)
  t513 = extract<63:56>(v6540)
  t514 = extract<55:48>(v6540)
  t515 = extract<47:40>(v6540)
  t516 = extract<39:32>(v6540)
  t517 = extract<31:24>(v6540)
  t518 = extract<23:16>(v6540)
  t519 = extract<15:8>(v6540)
  t520 = extract<63:56>(v6559)
  t521 = extract<55:48>(v6559)
  t522 = extract<47:40>(v6559)
  t523 = extract<39:32>(v6559)
  t524 = extract<31:24>(v6559)
  t525 = extract<23:16>(v6559)
  t526 = extract<15:8>(v6559)
  t527 = extract<63:56>(v6790)
  t528 = extract<55:48>(v6790)
  t529 = extract<47:40>(v6790)
  t530 = extract<39:32>(v6790)
  t531 = extract<31:24>(v6790)
  t532 = extract<23:16>(v6790)
  t533 = extract<15:8>(v6790)
  t534 = extract<63:56>(v6809)
  t535 = extract<55:48>(v6809)
  t536 = extract<47:40>(v6809)
  t537 = extract<39:32>(v6809)
  t538 = extract<31:24>(v6809)
  t539 = extract<23:16>(v6809)
  t540 = extract<15:8>(v6809)
  t541 = ((((v3858 == 0) ? 0x1 : 0x0) | ((v3774 == 0) ? 0x1 : 0x0)) | ((v3689 == 0) ? 0x1 : 0x0))
  t542 = zext<?>(v7070)
  t543 = (v7071 & extract<31:0>(v3546))
  t544 = ((((v4478 == 1) ? 0x1 : 0x0) & ((v4650 == 1) ? 0x1 : 0x0)) & ((v4576 == 1) ? 0x1 : 0x0))
  t545 = zext<?>(v7184)
  t546 = (v7185 & 0x1)
  t547 = (0x1 | v7190)
  t548 = (v7284 | 0x1)
  t549 = extract<63:56>(v7394)
  t550 = extract<55:48>(v7394)
  t551 = extract<47:40>(v7394)
  t552 = extract<39:32>(v7394)
  t553 = extract<31:24>(v7394)
  t554 = extract<23:16>(v7394)
  t555 = extract<15:8>(v7394)
  t556 = extract<63:56>(v7595)
  t557 = extract<55:48>(v7595)
  t558 = extract<47:40>(v7595)
  t559 = extract<39:32>(v7595)
  t560 = extract<31:24>(v7595)
  t561 = extract<23:16>(v7595)
  t562 = extract<15:8>(v7595)
  t563 = extract<63:56>(v8037)
  t564 = extract<55:48>(v8037)
  t565 = extract<47:40>(v8037)
  t566 = extract<39:32>(v8037)
  t567 = extract<31:24>(v8037)
  t568 = extract<23:16>(v8037)
  t569 = extract<15:8>(v8037)
  t570 = extract<63:56>(v8330)
  t571 = extract<55:48>(v8330)
  t572 = extract<47:40>(v8330)
  t573 = extract<39:32>(v8330)
  t574 = extract<31:24>(v8330)
  t575 = extract<23:16>(v8330)
  t576 = extract<15:8>(v8330)
  t577 = extract<63:56>(v8306)
  t578 = extract<55:48>(v8306)
  t579 = extract<47:40>(v8306)
  t580 = extract<39:32>(v8306)
  t581 = extract<31:24>(v8306)
  t582 = extract<23:16>(v8306)
  t583 = extract<15:8>(v8306)
  t584 = extract<63:56>(v8328)
  t585 = extract<55:48>(v8328)
  t586 = extract<47:40>(v8328)
  t587 = extract<39:32>(v8328)
  t588 = extract<31:24>(v8328)
  t589 = extract<23:16>(v8328)
  t590 = extract<15:8>(v8328)
  t591 = extract<63:56>(v8314)
  t592 = extract<55:48>(v8314)
  t593 = extract<47:40>(v8314)
  t594 = extract<39:32>(v8314)
  t595 = extract<31:24>(v8314)
  t596 = extract<23:16>(v8314)
  t597 = extract<15:8>(v8314)
  t598 = extract<63:56>(v8346)
  t599 = extract<55:48>(v8346)
  t600 = extract<47:40>(v8346)
  t601 = extract<39:32>(v8346)
  t602 = extract<31:24>(v8346)
  t603 = extract<23:16>(v8346)
  t604 = extract<15:8>(v8346)
  t605 = extract<63:56>(v8344)
  t606 = extract<55:48>(v8344)
  t607 = extract<47:40>(v8344)
  t608 = extract<39:32>(v8344)
  t609 = extract<31:24>(v8344)
  t610 = extract<23:16>(v8344)
  t611 = extract<15:8>(v8344)
  t612 = (v8624 - 0x40)
  t613 = (v8624 - 0x320)
  t614 = extract<63:56>(v8563)
  t615 = extract<55:48>(v8563)
  t616 = extract<47:40>(v8563)
  t617 = extract<39:32>(v8563)
  t618 = extract<31:24>(v8563)
  t619 = extract<23:16>(v8563)
  t620 = extract<15:8>(v8563)
  t621 = extract<63:56>(v8624)
  t622 = extract<55:48>(v8624)
  t623 = extract<47:40>(v8624)
  t624 = extract<39:32>(v8624)
  t625 = extract<31:24>(v8624)
  t626 = extract<23:16>(v8624)
  t627 = extract<15:8>(v8624)
  t628 = extract<63:56>(v8561)
  t629 = extract<55:48>(v8561)
  t630 = extract<47:40>(v8561)
  t631 = extract<39:32>(v8561)
  t632 = extract<31:24>(v8561)
  t633 = extract<23:16>(v8561)
  t634 = extract<15:8>(v8561)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140236b32: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14260d7a6: mov rbp, rsp
    rbp = v2770;

    // 0x14260d7b0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14260d7b8: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14260d7d2: mov rsi, rcx
    rsi = v2813;

    // 0x14260d7e9: mov rcx, rdi
    rcx = v2792;

    // 0x14260d7ec: mov r8, rdi
    r8 = v2792;

    // 0x14260d802: imul rax, rsi
    rax = v2850;

    // 0x14260d80a: mov r11, rsi
    r11 = v2815;

    // 0x14260d86b: mov rdi, rdx
    rdi = v2794;

    // 0x14260d871: mov rdx, rcx
    rdx = v2987;

    // 0x14260d87b: mov rax, r9
    rax = v2826;

    // 0x14260d8a0: imul rcx, rax
    rcx = v3033;

    // 0x14260d8d1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14260d8e0: imul rdx, r11
    rdx = v3094;

    // 0x14260d8e4: mov rbx, r11
    rbx = v2873;

    // 0x14260d902: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14260d90a: sub rcx, r10
    rcx = v3118;

    // 0x14260d91d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14260d929: imul eax, eax, 0xcb020783
    rax = t1;

    // 0x14260d92f: movzx ecx, al
    rcx = t2;

    // 0x14260d93c: mov rdx, rcx
    rdx = v3224;

    // 0x14260d93f: mov r8, rcx
    r8 = v3224;

    // 0x14260d942: xor rdx, rax
    rdx = t3;

    // 0x14260d945: imul rdx, rax
    rdx = t4;

    // 0x14260d949: mov rcx, rdx
    rcx = v3239;

    // 0x14260d94c: shr rcx, 0x3c
    rcx = t5;

    // 0x14260d950: mov rdi, rdx
    rdi = v3239;

    // 0x14260d953: shr rdi, 0x20
    rdi = t6;

    // 0x14260d957: shr rdi, cl
    rdi = t7;

    // 0x14260d964: mov r11, r8
    r11 = v3230;

    // 0x14260d967: xor r11, rsi
    r11 = t8;

    // 0x14260d96a: imul r11, rsi
    r11 = t9;

    // 0x14260d96e: mov rcx, r11
    rcx = v3279;

    // 0x14260d971: shr rcx, 0x3c
    rcx = t10;

    // 0x14260d975: mov r14, r11
    r14 = v3279;

    // 0x14260d978: shr r14, 0x20
    r14 = t11;

    // 0x14260d97c: shr r14, cl
    r14 = t12;

    // 0x14260d97f: xor rdi, rdx
    rdi = t13;

    // 0x14260d982: imul rdi, rax
    rdi = t14;

    // 0x14260d986: xor r14, r11
    r14 = t15;

    // 0x14260d989: imul r14, rsi
    r14 = t16;

    // 0x14260d98d: xor r14, rdi
    r14 = t17;

    // 0x14260d99a: xor rax, r14
    rax = t18;

    // 0x14260d9ab: mov rsi, r8
    rsi = v3230;

    // 0x14260d9ae: xor rsi, rdx
    rsi = t19;

    // 0x14260d9b1: imul rsi, rdx
    rsi = t20;

    // 0x14260d9b5: mov rcx, rsi
    rcx = v3368;

    // 0x14260d9b8: shr rcx, 0x3c
    rcx = t21;

    // 0x14260d9bc: mov r11, rsi
    r11 = v3368;

    // 0x14260d9bf: shr r11, 0x20
    r11 = t22;

    // 0x14260d9c3: shr r11, cl
    r11 = t23;

    // 0x14260d9c6: xor r11, rsi
    r11 = t24;

    // 0x14260d9c9: imul r11, rdx
    r11 = t25;

    // 0x14260d9cd: xor r11, rdi
    r11 = t26;

    // 0x14260d9e1: xor rdx, r11
    rdx = t27;

    // 0x14260d9ee: mov r11, r8
    r11 = v3230;

    // 0x14260d9f1: xor r11, rsi
    r11 = t28;

    // 0x14260d9f4: imul r11, rsi
    r11 = t29;

    // 0x14260d9f8: mov rcx, r11
    rcx = v3446;

    // 0x14260d9fb: shr rcx, 0x3c
    rcx = t30;

    // 0x14260d9ff: mov r14, r11
    r14 = v3446;

    // 0x14260da02: shr r14, 0x20
    r14 = t31;

    // 0x14260da06: shr r14, cl
    r14 = t32;

    // 0x14260da09: or rdx, rax
    rdx = t33;

    // 0x14260da0c: xor r14, r11
    r14 = t34;

    // 0x14260da0f: imul r14, rsi
    r14 = t35;

    // 0x14260da13: xor r14, rdi
    r14 = t36;

    // 0x14260da20: xor rax, r14
    rax = t37;

    // 0x14260da23: imul r9, rbx
    r9 = v3196;

    // 0x14260da27: add r9, r10
    r9 = v3509;

    // 0x14260da30: or rax, rdx
    rax = t38;

    // 0x14260da33: sete bl
    rbx = t39;

    // 0x14260da3c: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14260da44: mov r8, r12
    r8 = v2673;

    // 0x14260da58: mov rsi, rax
    rsi = v3555;

    // 0x14260da5b: mov r13, rax
    r13 = v3555;

    // 0x14260da5e: xor rsi, rdx
    rsi = t40;

    // 0x14260da61: imul rsi, rdx
    rsi = t41;

    // 0x14260da65: mov rcx, rsi
    rcx = v3583;

    // 0x14260da68: shr rcx, 0x3c
    rcx = t42;

    // 0x14260da6c: mov rax, rsi
    rax = v3583;

    // 0x14260da6f: shr rax, 0x20
    rax = t43;

    // 0x14260da73: shr rax, cl
    rax = t44;

    // 0x14260da80: mov r14, r13
    r14 = v3574;

    // 0x14260da83: xor r14, r11
    r14 = t45;

    // 0x14260da86: imul r14, r11
    r14 = t46;

    // 0x14260da8a: mov rcx, r14
    rcx = v3623;

    // 0x14260da8d: shr rcx, 0x3c
    rcx = t47;

    // 0x14260da91: mov r15, r14
    r15 = v3623;

    // 0x14260da94: shr r15, 0x20
    r15 = t48;

    // 0x14260da98: shr r15, cl
    r15 = t49;

    // 0x14260da9b: xor rax, rsi
    rax = t50;

    // 0x14260da9e: imul rax, rdx
    rax = t51;

    // 0x14260daa2: xor r15, r14
    r15 = t52;

    // 0x14260daa5: imul r15, r11
    r15 = t53;

    // 0x14260daa9: xor r15, rax
    r15 = t54;

    // 0x14260dab9: setne dil
    rdi = t55;

    // 0x14260dad2: mov rsi, r13
    rsi = v3574;

    // 0x14260dad5: xor rsi, rdx
    rsi = t56;

    // 0x14260dad8: imul rsi, rdx
    rsi = t57;

    // 0x14260dadc: mov rcx, rsi
    rcx = v3719;

    // 0x14260dadf: shr rcx, 0x3c
    rcx = t58;

    // 0x14260dae3: mov r11, rsi
    r11 = v3719;

    // 0x14260dae6: shr r11, 0x20
    r11 = t59;

    // 0x14260daea: shr r11, cl
    r11 = t60;

    // 0x14260daed: xor r11, rsi
    r11 = t61;

    // 0x14260daf0: imul r11, rdx
    r11 = t62;

    // 0x14260daf4: xor r11, rax
    r11 = t63;

    // 0x14260db04: setne r14b
    r14 = t64;

    // 0x14260db16: mov rsi, r13
    rsi = v3574;

    // 0x14260db19: xor rsi, rdx
    rsi = t65;

    // 0x14260db1c: imul rsi, rdx
    rsi = t66;

    // 0x14260db20: mov rcx, rsi
    rcx = v3793;

    // 0x14260db23: shr rcx, 0x3c
    rcx = t67;

    // 0x14260db27: mov r11, rsi
    r11 = v3793;

    // 0x14260db2a: shr r11, 0x20
    r11 = t68;

    // 0x14260db2e: shr r11, cl
    r11 = t69;

    // 0x14260db31: xor r11, rsi
    r11 = t70;

    // 0x14260db34: imul r11, rdx
    r11 = t71;

    // 0x14260db38: xor r11, rax
    r11 = t72;

    // 0x14260db3b: mov eax, r14d
    rax = t73;

    // 0x14260db3e: or al, dil
    rax = t74;

    // 0x14260db4e: setne dl
    rdx = t75;

    // 0x14260db5e: mov r14, r10
    r14 = v3176;

    // 0x14260db61: xor r14, r11
    r14 = v3866;

    // 0x14260db68: mov rcx, r14
    rcx = v3877;

    // 0x14260db6f: mov rsi, r14
    rsi = v3877;

    // 0x14260db83: mov r13, r10
    r13 = v3176;

    // 0x14260db86: mov r12, r10
    r12 = v3176;

    // 0x14260db89: xor r13, r15
    r13 = v3906;

    // 0x14260db90: mov rcx, r13
    rcx = v3919;

    // 0x14260db97: mov rdi, r13
    rdi = v3919;

    // 0x14260dbaf: or al, dl
    rax = t76;

    // 0x14260dbb1: movzx eax, al
    rax = t77;

    // 0x14260dbb4: and eax, ebx
    rax = t78;

    // 0x14260dbbd: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2985;

    // 0x14260dc02: mov rsi, r10
    rsi = v3176;

    // 0x14260dc05: xor rsi, rax
    rsi = v4081;

    // 0x14260dc0c: mov rcx, rsi
    rcx = v4092;

    // 0x14260dc13: mov r11, rsi
    r11 = v4092;

    // 0x14260dc5d: mov rsi, r10
    rsi = v3176;

    // 0x14260dc60: xor rsi, rax
    rsi = v4198;

    // 0x14260dc67: mov rcx, rsi
    rcx = v4209;

    // 0x14260dc6e: mov r11, rsi
    r11 = v4209;

    // 0x14260dcb0: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2054;

    // 0x14260dcbe: mov r15, rcx
    r15 = v4320;

    // 0x14260dcc1: mov rdi, rcx
    rdi = v4320;

    // 0x14260dcc4: xor r15, r14
    r15 = t79;

    // 0x14260dcc7: imul r15, r14
    r15 = t80;

    // 0x14260dccb: mov rcx, r15
    rcx = v4335;

    // 0x14260dcce: shr rcx, 0x3c
    rcx = t81;

    // 0x14260dcd2: mov r11, r15
    r11 = v4335;

    // 0x14260dcd5: shr r11, 0x20
    r11 = t82;

    // 0x14260dcd9: shr r11, cl
    r11 = t83;

    // 0x14260dce6: mov rsi, rdi
    rsi = v4326;

    // 0x14260dce9: mov r8, rdi
    r8 = v4326;

    // 0x14260dcec: xor rsi, r13
    rsi = t84;

    // 0x14260dcef: imul rsi, r13
    rsi = t85;

    // 0x14260dcf3: mov rcx, rsi
    rcx = v4377;

    // 0x14260dcf6: shr rcx, 0x3c
    rcx = t86;

    // 0x14260dcfa: mov rdi, rsi
    rdi = v4377;

    // 0x14260dcfd: shr rdi, 0x20
    rdi = t87;

    // 0x14260dd01: shr rdi, cl
    rdi = t88;

    // 0x14260dd04: xor r11, r15
    r11 = t89;

    // 0x14260dd07: imul r11, r14
    r11 = t90;

    // 0x14260dd0b: xor rdi, rsi
    rdi = t91;

    // 0x14260dd0e: imul rdi, r13
    rdi = t92;

    // 0x14260dd28: xor r11, rdi
    r11 = t93;

    // 0x14260dd38: sete r10b
    r10 = t94;

    // 0x14260dd4a: mov rdx, r8
    rdx = v4368;

    // 0x14260dd51: mov rsi, r8
    rsi = v4368;

    // 0x14260dd54: xor rsi, rax
    rsi = t95;

    // 0x14260dd57: imul rsi, rax
    rsi = t96;

    // 0x14260dd5b: mov rcx, rsi
    rcx = v4510;

    // 0x14260dd5e: shr rcx, 0x3c
    rcx = t97;

    // 0x14260dd62: mov r11, rsi
    r11 = v4510;

    // 0x14260dd65: shr r11, 0x20
    r11 = t98;

    // 0x14260dd69: shr r11, cl
    r11 = t99;

    // 0x14260dd6c: xor r11, rsi
    r11 = t100;

    // 0x14260dd6f: imul r11, rax
    r11 = t101;

    // 0x14260dd73: xor r11, rdi
    r11 = t102;

    // 0x14260dd87: sete r8b
    r8 = t103;

    // 0x14260dd99: mov rsi, rdx
    rsi = v4488;

    // 0x14260dd9c: xor rsi, rax
    rsi = t104;

    // 0x14260dd9f: imul rsi, rax
    rsi = t105;

    // 0x14260dda3: mov rcx, rsi
    rcx = v4595;

    // 0x14260dda6: shr rcx, 0x3c
    rcx = t106;

    // 0x14260ddaa: mov r11, rsi
    r11 = v4595;

    // 0x14260ddad: shr r11, 0x20
    r11 = t107;

    // 0x14260ddb1: shr r11, cl
    r11 = t108;

    // 0x14260ddb4: xor r11, rsi
    r11 = t109;

    // 0x14260ddb7: imul r11, rax
    r11 = t110;

    // 0x14260ddbb: xor r11, rdi
    r11 = t111;

    // 0x14260ddcb: sete dl
    rdx = t112;

    // 0x14260dddb: mov r15, r12
    r15 = v3910;

    // 0x14260ddde: mov r11, r12
    r11 = v3910;

    // 0x14260dde1: xor r11, rdi
    r11 = v4658;

    // 0x14260dde8: mov rcx, r11
    rcx = v4671;

    // 0x14260ddef: mov rax, r11
    rax = v4671;

    // 0x14260de03: mov rbx, r12
    rbx = v3910;

    // 0x14260de06: xor rbx, rsi
    rbx = v4700;

    // 0x14260de0d: mov rcx, rbx
    rcx = v4711;

    // 0x14260de14: mov r13, rbx
    r13 = v4711;

    // 0x14260de25: mov rcx, rax
    rcx = v4747;

    // 0x14260de2f: and r8b, r10b
    r8 = t113;

    // 0x14260de32: and r8b, dl
    r8 = t114;

    // 0x14260de35: movzx eax, r8b
    rax = t115;

    // 0x14260de39: and eax, r14d
    rax = t116;

    // 0x14260de3c: mov r10, rax
    r10 = v4783;

    // 0x14260de49: mov r8, r9
    r8 = v4000;

    // 0x14260de4c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2873;

    // 0x14260de59: mov rdi, rcx
    rdi = v4751;

    // 0x14260de80: mov rsi, r12
    rsi = v3910;

    // 0x14260de83: xor rsi, rax
    rsi = v4853;

    // 0x14260de8a: mov rcx, rsi
    rcx = v4864;

    // 0x14260de91: mov rbx, rsi
    rbx = v4864;

    // 0x14260dea2: mov r14, rdi
    r14 = v4823;

    // 0x14260decb: mov rsi, r12
    rsi = v3910;

    // 0x14260dece: xor rsi, rax
    rsi = v4940;

    // 0x14260ded5: mov rcx, rsi
    rcx = v4951;

    // 0x14260dedc: mov rbx, rsi
    rbx = v4951;

    // 0x14260df1d: or r12, qword ptr [rbp - 0x10]
    r12 = v2901;

    // 0x14260df2e: mov rax, r10
    rax = v4790;

    // 0x14260df31: or rax, rdx
    rax = t117;

    // 0x14260df34: or r12, rcx
    r12 = v5062;

    // 0x14260df37: mov rdi, rcx
    rdi = v5062;

    // 0x14260df3a: or r12, rax
    r12 = v5084;

    // 0x14260df3d: mov rsi, rax
    rsi = v5084;

    // 0x14260df4a: imul rcx, r12
    rcx = t118;

    // 0x14260df58: add rax, rcx
    rax = t119;

    // 0x14260df5b: mov r8, rax
    r8 = v5117;

    // 0x14260df5e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2987;

    // 0x14260df65: or rcx, qword ptr [rbp - 0xd8]
    rcx = v4174;

    // 0x14260df6c: or rcx, qword ptr [rbp - 0xe0]
    rcx = v4055;

    // 0x14260df73: or rcx, qword ptr [rbp - 0xd0]
    rcx = v4296;

    // 0x14260df7e: or rcx, rdx
    rcx = v5150;

    // 0x14260df85: mov rax, rsi
    rax = v5107;

    // 0x14260df8f: or rcx, rsi
    rcx = t120;

    // 0x14260df96: or rcx, rdi
    rcx = v5183;

    // 0x14260dfa3: imul rsi, rcx
    rsi = t121;

    // 0x14260dfb1: add rcx, rsi
    rcx = t122;

    // 0x14260dfb4: mov r9, rcx
    r9 = v5216;

    // 0x14260dfb7: mov rcx, rax
    rcx = v5170;

    // 0x14260dfba: or rcx, rdx
    rcx = t123;

    // 0x14260dfbd: mov r14, qword ptr [rbp - 0x40]
    r14 = v4006;

    // 0x14260dfc1: or rcx, r14
    rcx = t124;

    // 0x14260dfc4: or rcx, rdi
    rcx = v5237;

    // 0x14260dfc7: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3982;

    // 0x14260dfce: or rcx, rdx
    rcx = t125;

    // 0x14260dfd1: or rcx, qword ptr [rbp - 0x58]
    rcx = t126;

    // 0x14260dfdf: imul rsi, rcx
    rsi = t127;

    // 0x14260dfed: add rcx, rsi
    rcx = t128;

    // 0x14260dff0: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x14260dff7: imul r8, qword ptr [rax + 0xe8]
    r8 = t129;

    // 0x14260e015: imul rcx, qword ptr [rax + 0x158]
    rcx = t130;

    // 0x14260e024: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14260e02b: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14260e060: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14260e08a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2858;

    // 0x14260e0a7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3148;

    // 0x14260e0ab: mov r8, qword ptr [rbp - 0x80]
    r8 = v3513;

    // 0x14260e0bd: mov rax, r15
    rax = v4660;

    // 0x14260e0c0: mov r10, r15
    r10 = v4660;

    // 0x14260e0c3: xor r10, rsi
    r10 = v5468;

    // 0x14260e0ca: mov rcx, r10
    rcx = v5481;

    // 0x14260e0d1: mov r11, r10
    r11 = v5481;

    // 0x14260e0db: mov rbx, r15
    rbx = v4660;

    // 0x14260e0e8: xor rbx, r15
    rbx = v5512;

    // 0x14260e0ef: mov rcx, rbx
    rcx = v5521;

    // 0x14260e0f6: mov r13, rbx
    r13 = v5521;

    // 0x14260e13a: mov r9, qword ptr [rbp - 0x28]
    r9 = v3230;

    // 0x14260e13e: xor r9, r10
    r9 = t131;

    // 0x14260e141: imul r9, r10
    r9 = t132;

    // 0x14260e145: mov rcx, r9
    rcx = v5616;

    // 0x14260e148: shr rcx, 0x3c
    rcx = t133;

    // 0x14260e14c: mov r8, r9
    r8 = v5616;

    // 0x14260e14f: shr r8, 0x20
    r8 = t134;

    // 0x14260e153: shr r8, cl
    r8 = t135;

    // 0x14260e167: xor r8, r9
    r8 = t136;

    // 0x14260e16a: imul r8, r10
    r8 = t137;

    // 0x14260e16e: mov rsi, rax
    rsi = v5470;

    // 0x14260e171: mov rbx, rax
    rbx = v5470;

    // 0x14260e17e: xor rsi, r9
    rsi = v5681;

    // 0x14260e185: mov rcx, rsi
    rcx = v5690;

    // 0x14260e18c: mov r10, rsi
    r10 = v5690;

    // 0x14260e196: xor r8, qword ptr [rbp - 0x88]
    r8 = t138;

    // 0x14260e1bd: add rcx, r8
    rcx = t139;

    // 0x14260e1c0: imul rcx, rdx
    rcx = t140;

    // 0x14260e1c4: mov rsi, rdx
    rsi = v5251;

    // 0x14260e1d1: sub r8, rcx
    r8 = t141;

    // 0x14260e1d4: imul r8, r14
    r8 = v5784;

    // 0x14260e1d8: add r8, rcx
    r8 = t142;

    // 0x14260e1db: mov rcx, r10
    rcx = v5748;

    // 0x14260e1de: sub rcx, r8
    rcx = t143;

    // 0x14260e1eb: add r9, rcx
    r9 = t144;

    // 0x14260e1f8: imul rcx, r12
    rcx = t145;

    // 0x14260e206: add rdx, rcx
    rdx = t146;

    // 0x14260e209: mov rax, qword ptr [rbp - 0x70]
    rax = v4368;

    // 0x14260e20d: imul rdx, rax
    rdx = t147;

    // 0x14260e21f: xor rax, rdx
    rax = t148;

    // 0x14260e222: imul rax, rdx
    rax = t149;

    // 0x14260e226: mov rcx, rax
    rcx = v5866;

    // 0x14260e229: shr rcx, 0x3c
    rcx = t150;

    // 0x14260e22d: mov r11, rax
    r11 = v5866;

    // 0x14260e230: shr r11, 0x20
    r11 = t151;

    // 0x14260e234: shr r11, cl
    r11 = t152;

    // 0x14260e237: mov r13, qword ptr [rbp - 0x58]
    r13 = v4430;

    // 0x14260e23b: imul r9, r13
    r9 = v5816;

    // 0x14260e23f: add r9, r8
    r9 = t153;

    // 0x14260e242: xor r11, rax
    r11 = t154;

    // 0x14260e245: imul r11, rdx
    r11 = t155;

    // 0x14260e249: xor r11, qword ptr [rbp - 0x68]
    r11 = t156;

    // 0x14260e257: sub rdi, r9
    rdi = t157;

    // 0x14260e25a: imul rdi, qword ptr [rbp - 0x10]
    rdi = v5929;

    // 0x14260e25f: sub r11, r9
    r11 = t158;

    // 0x14260e262: sub r11, rdi
    r11 = t159;

    // 0x14260e26f: add r8, r11
    r8 = t160;

    // 0x14260e284: mov rax, rsi
    rax = v5780;

    // 0x14260e287: mov rcx, rsi
    rcx = v5780;

    // 0x14260e2d8: xor rbx, rsi
    rbx = v6038;

    // 0x14260e2df: mov rcx, rbx
    rcx = v6047;

    // 0x14260e2e6: mov rdx, rbx
    rdx = v6047;

    // 0x14260e2ff: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4783;

    // 0x14260e306: imul r8, r14
    r8 = t161;

    // 0x14260e30a: lea rcx, [rdi + r8]
    rcx = t162;

    // 0x14260e30e: add rcx, r9
    rcx = t163;

    // 0x14260e311: mov rsi, rdx
    rsi = v6087;

    // 0x14260e314: sub rsi, r9
    rsi = t164;

    // 0x14260e317: sub rsi, rdi
    rsi = t165;

    // 0x14260e31a: sub rsi, r8
    rsi = t166;

    // 0x14260e327: sub rdi, rcx
    rdi = t167;

    // 0x14260e32a: imul rdi, qword ptr [rbp - 0x50]
    rdi = v6149;

    // 0x14260e32f: sub rsi, rdi
    rsi = t168;

    // 0x14260e33c: add r8, rsi
    r8 = t169;

    // 0x14260e33f: add rcx, qword ptr [rbp - 0x38]
    rcx = t170;

    // 0x14260e343: add rcx, rdi
    rcx = t171;

    // 0x14260e350: add r12, rcx
    r12 = t172;

    // 0x14260e358: add r12, r8
    r12 = v6197;

    // 0x14260e369: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3204;

    // 0x14260e370: imul rcx, rdx
    rcx = t173;

    // 0x14260e374: mov rdi, rax
    rdi = v5984;

    // 0x14260e377: imul rdi, rdx
    rdi = t174;

    // 0x14260e385: imul rsi, rdi
    rsi = t175;

    // 0x14260e389: add rsi, rcx
    rsi = t176;

    // 0x14260e396: imul r8, rdi
    r8 = t177;

    // 0x14260e39a: mov rcx, r13
    rcx = v5895;

    // 0x14260e3af: imul rdi, rdx
    rdi = t178;

    // 0x14260e3b3: add rdi, r8
    rdi = t179;

    // 0x14260e3b6: mov r9, rcx
    r9 = v6264;

    // 0x14260e3b9: imul r9, rdi
    r9 = v6279;

    // 0x14260e3c7: imul rax, rdx
    rax = t180;

    // 0x14260e3cb: sub r8, r9
    r8 = t181;

    // 0x14260e3ce: add rax, r8
    rax = t182;

    // 0x14260e3d1: imul rax, qword ptr [rbp - 0x10]
    rax = v6307;

    // 0x14260e3d6: sub rdi, r9
    rdi = t183;

    // 0x14260e3d9: sub rdi, rax
    rdi = t184;

    // 0x14260e3dc: imul rdx, rbx
    rdx = t185;

    // 0x14260e3e0: add rdx, qword ptr [rbp - 0x170]
    rdx = t186;

    // 0x14260e3f8: add rdx, rbx
    rdx = t187;

    // 0x14260e3fb: add rdx, r8
    rdx = t188;

    // 0x14260e3fe: mov r8, rdi
    r8 = v6327;

    // 0x14260e401: imul r8, r14
    r8 = t189;

    // 0x14260e405: sub rdx, rax
    rdx = t190;

    // 0x14260e408: sub rdx, r8
    rdx = t191;

    // 0x14260e415: add rbx, rdx
    rbx = t192;

    // 0x14260e418: add r9, rsi
    r9 = t193;

    // 0x14260e41b: add r9, rax
    r9 = t194;

    // 0x14260e41e: sub rdi, r8
    rdi = t195;

    // 0x14260e421: add r9, r8
    r9 = t196;

    // 0x14260e424: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5069;

    // 0x14260e428: imul rbx, rdx
    rbx = v6396;

    // 0x14260e42c: sub rdi, rbx
    rdi = t197;

    // 0x14260e42f: add r9, rbx
    r9 = t198;

    // 0x14260e432: mov r14, qword ptr [rbp - 0x48]
    r14 = v5098;

    // 0x14260e43a: add r9, rdi
    r9 = v6450;

    // 0x14260e43d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2673;

    // 0x14260e44b: mov r8, qword ptr [rbp - 0x158]
    r8 = v3574;

    // 0x14260e452: mov rax, r8
    rax = v6496;

    // 0x14260e455: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5343;

    // 0x14260e45c: sub rax, rdi
    rax = t199;

    // 0x14260e45f: imul rax, rdx
    rax = v6502;

    // 0x14260e46d: imul rsi, rdi
    rsi = t200;

    // 0x14260e471: add rdi, rax
    rdi = t201;

    // 0x14260e474: sub rsi, rax
    rsi = t202;

    // 0x14260e47b: add rsi, rdi
    rsi = v6520;

    // 0x14260e482: mov rax, qword ptr [rbp - 0x60]
    rax = v5842;

    // 0x14260e498: mov rdx, r8
    rdx = v6496;

    // 0x14260e49b: imul rdi, r8
    rdi = t203;

    // 0x14260e49f: or rcx, qword ptr [rbp - 0x98]
    rcx = t204;

    // 0x14260e4a6: imul rcx, r8
    rcx = t205;

    // 0x14260e4b4: mov rsi, rcx
    rsi = v6589;

    // 0x14260e4b7: imul rsi, r8
    rsi = t206;

    // 0x14260e4bb: add rsi, rdi
    rsi = t207;

    // 0x14260e4be: imul rcx, rax
    rcx = t208;

    // 0x14260e4cc: imul rax, rdx
    rax = t209;

    // 0x14260e4d0: imul rdx, r8
    rdx = t210;

    // 0x14260e4d4: add rax, rcx
    rax = t211;

    // 0x14260e4d7: add rdx, rcx
    rdx = t212;

    // 0x14260e4da: mov r13, qword ptr [rbp - 0x10]
    r13 = v5150;

    // 0x14260e4de: imul rax, r13
    rax = v6623;

    // 0x14260e4e2: add rsi, rax
    rsi = t213;

    // 0x14260e4e5: sub rdx, rax
    rdx = t214;

    // 0x14260e4f7: add rax, qword ptr [rbp - 0xf0]
    rax = v6663;

    // 0x14260e515: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5988;

    // 0x14260e520: add r15, rax
    r15 = v6689;

    // 0x14260e523: mov r8, r15
    r8 = v6693;

    // 0x14260e52b: sub rax, r8
    rax = v6689;

    // 0x14260e52e: add rdi, rax
    rdi = v6707;

    // 0x14260e531: mov r9, qword ptr [rbp - 0x58]
    r9 = v4430;

    // 0x14260e539: add r8, rdi
    r8 = v6725;

    // 0x14260e53c: add r11, rax
    r11 = v6707;

    // 0x14260e53f: sub r11, rdi
    r11 = v6737;

    // 0x14260e546: sub r15, r8
    r15 = v6693;

    // 0x14260e549: sub r15, r11
    r15 = v6757;

    // 0x14260e54c: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5107;

    // 0x14260e557: or rcx, r14
    rcx = v6773;

    // 0x14260e55a: imul rdx, rcx
    rdx = t215;

    // 0x14260e55e: add rdx, rsi
    rdx = t216;

    // 0x14260e568: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5285;

    // 0x14260e584: add rsi, qword ptr [rbp - 0x68]
    rsi = v5969;

    // 0x14260e588: add rsi, r8
    rsi = v6729;

    // 0x14260e58b: add r10, rax
    r10 = v6707;

    // 0x14260e58e: sub r10, rdi
    r10 = v6844;

    // 0x14260e591: add rsi, r11
    rsi = v6753;

    // 0x14260e594: sub r10, r11
    r10 = v6852;

    // 0x14260e597: add rsi, r15
    rsi = v6775;

    // 0x14260e59a: sub r10, r15
    r10 = v6868;

    // 0x14260e5a1: add r10, rsi
    r10 = v6876;

    // 0x14260e5ab: mov rax, qword ptr [rbp - 0x120]
    rax = v5300;

    // 0x14260e5b9: mov rax, r9
    rax = v6723;

    // 0x14260e5bc: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5356;

    // 0x14260e5d5: add rdx, rdi
    rdx = v6930;

    // 0x14260e5f4: add rsi, rdi
    rsi = v6958;

    // 0x14260e5fb: add rdx, rsi
    rdx = v6970;

    // 0x14260e5fe: sub rdi, rsi
    rdi = v6958;

    // 0x14260e605: add rdi, rdx
    rdi = v6974;

    // 0x14260e619: mov r9, qword ptr [rbp - 0x128]
    r9 = v5382;

    // 0x14260e62e: mov rax, r9
    rax = v7015;

    // 0x14260e634: mov r11, rax
    r11 = v7025;

    // 0x14260e637: add rdx, rcx
    rdx = v7017;

    // 0x14260e63a: mov r15, qword ptr [rbp - 0x130]
    r15 = v5369;

    // 0x14260e645: add r8, rdx
    r8 = v7032;

    // 0x14260e648: mov al, byte ptr [rbp - 5]
    rax = t217;

    // 0x14260e64b: or al, byte ptr [rbp - 6]
    rax = t218;

    // 0x14260e64e: or al, byte ptr [rbp - 7]
    rax = t219;

    // 0x14260e651: movzx r14d, al
    r14 = t220;

    // 0x14260e655: and r14d, dword ptr [rbp - 0xb8]
    r14 = t221;

    // 0x14260e65c: mov r10, r14
    r10 = v7075;

    // 0x14260e66d: mov rax, r10
    rax = v7084;

    // 0x14260e673: mov r13, rax
    r13 = v7092;

    // 0x14260e684: add rdx, rax
    rdx = v7101;

    // 0x14260e687: mov rsi, r14
    rsi = v7075;

    // 0x14260e692: add rdi, rdx
    rdi = v7105;

    // 0x14260e695: mov rax, qword ptr [rbp - 0x18]
    rax = v5438;

    // 0x14260e699: add rax, qword ptr [rbp - 0x28]
    rax = v5647;

    // 0x14260e6a1: add r13, r11
    r13 = v7030;

    // 0x14260e6a7: mov al, byte ptr [rbp - 3]
    rax = t94;

    // 0x14260e6aa: and al, byte ptr [rbp - 2]
    rax = t222;

    // 0x14260e6ad: and al, byte ptr [rbp - 4]
    rax = t223;

    // 0x14260e6b0: movzx eax, al
    rax = t224;

    // 0x14260e6b6: and eax, edx
    rax = t225;

    // 0x14260e6bf: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2873;

    // 0x14260e6f7: mov r12, qword ptr [rbp - 0x160]
    r12 = v4068;

    // 0x14260e708: or r12d, eax
    r12 = t226;

    // 0x14260e70b: or r12d, r8d
    r12 = t227;

    // 0x14260e718: mov rax, r9
    rax = v7015;

    // 0x14260e71e: mov r11, rax
    r11 = v7304;

    // 0x14260e72f: add rdx, rax
    rdx = v7313;

    // 0x14260e732: mov rax, r15
    rax = v7040;

    // 0x14260e739: add rax, rdx
    rax = v7317;

    // 0x14260e73c: mov rcx, rax
    rcx = v7331;

    // 0x14260e757: mov rax, r10
    rax = v7084;

    // 0x14260e75d: mov r8, rax
    r8 = v7351;

    // 0x14260e760: add rdx, rbx
    rdx = v7343;

    // 0x14260e767: add rsi, rdx
    rsi = v7358;

    // 0x14260e76a: add r8, r11
    r8 = v7309;

    // 0x14260e770: mov rax, qword ptr [rbp - 0x138]
    rax = v5315;

    // 0x14260e777: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x14260e785: mov rax, r12
    rax = v7293;

    // 0x14260e78f: add rsi, rdx
    rsi = v7412;

    // 0x14260e792: add rax, r13
    rax = v7152;

    // 0x14260e798: mov r13, rcx
    r13 = v7396;

    // 0x14260e7b8: mov rax, qword ptr [rbp - 0x10]
    rax = v5150;

    // 0x14260e7bc: or rax, qword ptr [rbp - 0xe8]
    rax = v7474;

    // 0x14260e7c3: or rax, qword ptr [rbp - 0xd8]
    rax = v7476;

    // 0x14260e7ca: or rax, qword ptr [rbp - 0xe0]
    rax = v7483;

    // 0x14260e7d1: or rax, qword ptr [rbp - 0xd0]
    rax = v7490;

    // 0x14260e7d8: or rax, qword ptr [rbp - 0xa0]
    rax = t228;

    // 0x14260e7df: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5395;

    // 0x14260e7e6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5647;

    // 0x14260e7ea: lea rsi, [rdi + rcx]
    rsi = v7511;

    // 0x14260e7ee: imul rax, rsi
    rax = t229;

    // 0x14260e7fc: imul rsi, rcx
    rsi = t230;

    // 0x14260e800: add rsi, rdi
    rsi = v7523;

    // 0x14260e803: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7133;

    // 0x14260e807: sub rcx, rax
    rcx = t231;

    // 0x14260e80a: sub rsi, rax
    rsi = t232;

    // 0x14260e80d: add rax, rdx
    rax = t233;

    // 0x14260e810: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7537;

    // 0x14260e815: sub rsi, rcx
    rsi = t234;

    // 0x14260e818: add rax, rcx
    rax = t235;

    // 0x14260e825: add rdi, rax
    rdi = t236;

    // 0x14260e82d: add rdi, rsi
    rdi = v7583;

    // 0x14260e83a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5421;

    // 0x14260e84f: mov rax, rcx
    rax = v7605;

    // 0x14260e855: mov r9, rax
    r9 = v7615;

    // 0x14260e858: add rdx, rsi
    rdx = v7607;

    // 0x14260e85b: mov r15, qword ptr [rbp - 0x150]
    r15 = v5408;

    // 0x14260e866: add r11, rdx
    r11 = v7622;

    // 0x14260e869: mov rsi, r14
    rsi = v7075;

    // 0x14260e888: mov rax, r14
    rax = v7646;

    // 0x14260e88e: mov r8, rax
    r8 = v7660;

    // 0x14260e891: add rdx, rbx
    rdx = v7652;

    // 0x14260e89c: add r10, rdx
    r10 = v7667;

    // 0x14260e89f: add r8, r9
    r8 = v7620;

    // 0x14260e8c4: mov rax, rcx
    rax = v7605;

    // 0x14260e8ca: mov rdi, rax
    rdi = v7728;

    // 0x14260e8cd: add rdx, r9
    rdx = v7720;

    // 0x14260e8d0: mov rax, r15
    rax = v7630;

    // 0x14260e8d7: add rax, rdx
    rax = v7735;

    // 0x14260e8da: mov rbx, rax
    rbx = v7749;

    // 0x14260e8f5: mov rax, r14
    rax = v7646;

    // 0x14260e8fb: mov rcx, rax
    rcx = v7769;

    // 0x14260e8fe: add rdx, r9
    rdx = v7761;

    // 0x14260e905: add rsi, rdx
    rsi = v7776;

    // 0x14260e908: add rcx, rdi
    rcx = v7733;

    // 0x14260e912: mov rax, r12
    rax = v7293;

    // 0x14260e918: add rsi, rdx
    rsi = v7819;

    // 0x14260e91b: add rax, r8
    rax = v7691;

    // 0x14260e939: add rcx, qword ptr [rbp - 0x80]
    rcx = t237;

    // 0x14260e93d: mov r8, qword ptr [rbp - 0x98]
    r8 = v3982;

    // 0x14260e944: imul rcx, r8
    rcx = t238;

    // 0x14260e952: sub rax, rcx
    rax = t239;

    // 0x14260e955: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4006;

    // 0x14260e959: imul rax, rdi
    rax = v7887;

    // 0x14260e95d: add rax, rcx
    rax = t240;

    // 0x14260e960: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5748;

    // 0x14260e967: sub rdx, rax
    rdx = t241;

    // 0x14260e974: add rcx, rdx
    rcx = t242;

    // 0x14260e977: mov r10, qword ptr [rbp - 0x58]
    r10 = v4430;

    // 0x14260e97b: imul rcx, r10
    rcx = v7921;

    // 0x14260e989: sub rsi, rax
    rsi = t243;

    // 0x14260e98c: sub rsi, rcx
    rsi = t244;

    // 0x14260e98f: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5150;

    // 0x14260e993: imul rsi, rbx
    rsi = v7945;

    // 0x14260e997: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6087;

    // 0x14260e99b: sub rdx, rax
    rdx = t245;

    // 0x14260e99e: sub rdx, rcx
    rdx = t246;

    // 0x14260e9a1: sub rdx, rsi
    rdx = t247;

    // 0x14260e9a4: mov r9, rdx
    r9 = v7977;

    // 0x14260e9b1: add rdx, r9
    rdx = t248;

    // 0x14260e9b4: add rax, qword ptr [rbp - 0x38]
    rax = t249;

    // 0x14260e9b8: add rax, rcx
    rax = t250;

    // 0x14260e9bb: add rax, rsi
    rax = t251;

    // 0x14260e9c8: add rcx, rax
    rcx = t252;

    // 0x14260e9cb: mov r11, qword ptr [rbp - 0x48]
    r11 = v5098;

    // 0x14260e9d3: add rcx, rdx
    rcx = v8023;

    // 0x14260e9e7: imul rax, r8
    rax = t253;

    // 0x14260e9f5: imul rdx, r8
    rdx = t254;

    // 0x14260ea03: add rcx, rdx
    rcx = t255;

    // 0x14260ea06: imul rcx, rdi
    rcx = v8070;

    // 0x14260ea0a: sub rdx, rcx
    rdx = t256;

    // 0x14260ea17: add rsi, rdx
    rsi = t257;

    // 0x14260ea1a: imul rsi, r10
    rsi = v8092;

    // 0x14260ea1e: sub rdx, rsi
    rdx = t258;

    // 0x14260ea2b: add rdi, rdx
    rdi = t259;

    // 0x14260ea2e: imul rdi, rbx
    rdi = v8114;

    // 0x14260ea32: sub rdx, rdi
    rdx = t260;

    // 0x14260ea3f: add r8, rdx
    r8 = t261;

    // 0x14260ea42: imul r8, qword ptr [rbp - 0xa0]
    r8 = t262;

    // 0x14260ea4a: sub rdx, r8
    rdx = t263;

    // 0x14260ea57: add r9, rdx
    r9 = t264;

    // 0x14260ea5a: imul r9, qword ptr [rbp - 0x50]
    r9 = v8158;

    // 0x14260ea5f: sub rdx, r9
    rdx = t265;

    // 0x14260ea6c: add r10, rdx
    r10 = t266;

    // 0x14260ea73: add rax, qword ptr [rbp - 0x178]
    rax = t267;

    // 0x14260ea7a: add rax, rcx
    rax = t268;

    // 0x14260ea7d: add rax, rsi
    rax = t269;

    // 0x14260ea80: add rax, rdi
    rax = t270;

    // 0x14260ea83: add rax, r8
    rax = t271;

    // 0x14260ea86: add rax, r9
    rax = t272;

    // 0x14260ea89: add rax, r10
    rax = v8232;

    // 0x14260ea96: add rcx, rax
    rcx = t273;

    // 0x14260ea99: add rcx, qword ptr [rbp - 0x78]
    rcx = t274;

    // 0x14260ea9d: mov r12, r13
    r12 = v7444;

    // 0x14260eaa7: pop rbp
    rbp = v2057;

    // 0x140416f59: mov rsp, r12
    rsp = v8266;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6464;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6540;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6559;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6790;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6809;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6896;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6915;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6994;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7394;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7595;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v8300;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v8350;

    // 0x14001ac30: mov rdi, rcx
    rdi = v8294;

    // 0x14001ac3d: imul rdx, rax
    rdx = t275;

    // 0x14001ac41: mov r15, rdx
    r15 = v8567;

    // 0x14001ac44: shr r15, 0x20
    r15 = t276;

    // 0x14001ac48: mov rcx, rdx
    rcx = v8567;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t277;

    // 0x14001ac4f: shr r15, cl
    r15 = t278;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t279;

    // 0x14001ac5f: imul r15, rax
    r15 = t280;

    // 0x14001ac63: xor r15, rbx
    r15 = t281;

    // 0x14001ac70: imul rax, r15
    rax = t282;

    // 0x14001ac7e: xor r8, rax
    r8 = t283;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v8638;

    // 0x14027c200: mov rax, rcx
    rax = v8640;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t284;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t285;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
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
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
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
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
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
    *(uint8_t*)0x7fff001fef2f = t321;
    *(uint8_t*)0x7fff001fef2e = t322;
    *(uint8_t*)0x7fff001fef2d = t323;
    *(uint8_t*)0x7fff001fef2c = t324;
    *(uint8_t*)0x7fff001fef2b = t325;
    *(uint8_t*)0x7fff001fef2a = t326;
    *(uint8_t*)0x7fff001fef29 = t327;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t328;
    *(uint8_t*)0x7fff001fef3e = t329;
    *(uint8_t*)0x7fff001fef3d = t330;
    *(uint8_t*)0x7fff001fef3c = t331;
    *(uint8_t*)0x7fff001fef3b = t332;
    *(uint8_t*)0x7fff001fef3a = t333;
    *(uint8_t*)0x7fff001fef39 = t334;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t335;
    *(uint8_t*)0x7fff001fef46 = t336;
    *(uint8_t*)0x7fff001fef45 = t337;
    *(uint8_t*)0x7fff001fef44 = t338;
    *(uint8_t*)0x7fff001fef43 = t339;
    *(uint8_t*)0x7fff001fef42 = t340;
    *(uint8_t*)0x7fff001fef41 = t341;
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
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t349;
    *(uint8_t*)0x7fff001fef96 = t350;
    *(uint8_t*)0x7fff001fef95 = t351;
    *(uint8_t*)0x7fff001fef94 = t352;
    *(uint8_t*)0x7fff001fef93 = t353;
    *(uint8_t*)0x7fff001fef92 = t354;
    *(uint8_t*)0x7fff001fef91 = t355;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t356;
    *(uint8_t*)0x7fff001fef9e = t357;
    *(uint8_t*)0x7fff001fef9d = t358;
    *(uint8_t*)0x7fff001fef9c = t359;
    *(uint8_t*)0x7fff001fef9b = t360;
    *(uint8_t*)0x7fff001fef9a = t361;
    *(uint8_t*)0x7fff001fef99 = t362;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040490a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140236b43: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140236b54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14260d7a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14260d7cc: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1bad7a3c52a2230c;

    // 0x14260d806: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2858;

    // 0x14260d826: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3a861af8ae21b2b9;

    // 0x14260d82c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2901;

    // 0x14260d83c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3a861af8ae21b2ba;

    // 0x14260d853: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8c54e44d0ca6caaa;

    // 0x14260d868: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8c54e44d0ca6caa9;

    // 0x14260d874: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2987;

    // 0x14260d881: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v2830;

    // 0x14260d8ae: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xfd;
    *(uint8_t*)0x7fff001fed8e = 0x29;
    *(uint8_t*)0x7fff001fed8d = 0x31;
    *(uint8_t*)0x7fff001fed8c = 0x36;
    *(uint8_t*)0x7fff001fed8b = 0xd3;
    *(uint8_t*)0x7fff001fed8a = 0x7b;
    *(uint8_t*)0x7fff001fed89 = 0xd5;
    *(uint64_t*)0x7fff001fed88 = v2985;

    // 0x14260d8d9: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v3118;

    // 0x14260d8e7: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2873;

    // 0x14260d8f1: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3148;

    // 0x14260d922: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t370;
    *(uint8_t*)0x7fff001fecce = t371;
    *(uint8_t*)0x7fff001feccd = t372;
    *(uint8_t*)0x7fff001feccc = t373;
    *(uint8_t*)0x7fff001feccb = t374;
    *(uint8_t*)0x7fff001fecca = t375;
    *(uint8_t*)0x7fff001fecc9 = t376;
    *(uint64_t*)0x7fff001fecc8 = v3204;

    // 0x14260d929: imul eax, eax, 0xcb020783
    *(bytes<0>*)<sym> = t377;

    // 0x14260d92f: movzx ecx, al
    *(bytes<0>*)<sym> = t378;
    *(bytes<0>*)<sym> = t379;

    // 0x14260d9a7: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t380;
    *(uint8_t*)0x7fff001fee0e = t381;
    *(uint8_t*)0x7fff001fee0d = t382;
    *(uint8_t*)0x7fff001fee0c = t383;
    *(uint8_t*)0x7fff001fee0b = t384;
    *(uint8_t*)0x7fff001fee0a = t385;
    *(uint8_t*)0x7fff001fee09 = t386;
    *(uint64_t*)0x7fff001fee08 = v3230;

    // 0x14260d9d0: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t387;
    *(uint8_t*)0x7fff001fedae = t388;
    *(uint8_t*)0x7fff001fedad = t389;
    *(uint8_t*)0x7fff001fedac = t390;
    *(uint8_t*)0x7fff001fedab = t391;
    *(uint8_t*)0x7fff001fedaa = t392;
    *(uint8_t*)0x7fff001feda9 = t393;
    *(uint64_t*)0x7fff001feda8 = v3315;

    // 0x14260da2a: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3513;

    // 0x14260da36: mov dword ptr [rbp - 0xb8], ebx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t394;
    *(uint32_t*)0x7fff001fed78 = t395;

    // 0x14260da47: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x14260dab6: cmp r15, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x14260dabd: mov byte ptr [rbp - 7], dil
    *(uint8_t*)0x7fff001fee29 = t397;
    *(uint8_t*)0x7fff001fee29 = t397;

    // 0x14260dacb: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = t398;
    *(uint8_t*)0x7fff001fecde = t399;
    *(uint8_t*)0x7fff001fecdd = t400;
    *(uint8_t*)0x7fff001fecdc = t401;
    *(uint8_t*)0x7fff001fecdb = t402;
    *(uint8_t*)0x7fff001fecda = t403;
    *(uint8_t*)0x7fff001fecd9 = t404;
    *(uint64_t*)0x7fff001fecd8 = v3574;

    // 0x14260db01: cmp r11, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x14260db08: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = t406;
    *(uint8_t*)0x7fff001fee2a = t406;

    // 0x14260db3b: mov eax, r14d
    *(bytes<0>*)<sym> = t407;

    // 0x14260db4b: cmp r11, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x14260db51: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = t409;
    *(uint8_t*)0x7fff001fee2b = t409;

    // 0x14260dbb1: movzx eax, al
    *(bytes<0>*)<sym> = t410;
    *(bytes<0>*)<sym> = t411;

    // 0x14260dbb4: and eax, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x14260dbb6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t413;
    *(uint8_t*)0x7fff001fed9e = t414;
    *(uint8_t*)0x7fff001fed9d = t415;
    *(uint8_t*)0x7fff001fed9c = t416;
    *(uint8_t*)0x7fff001fed9b = t417;
    *(uint8_t*)0x7fff001fed9a = t418;
    *(uint8_t*)0x7fff001fed99 = t419;
    *(uint64_t*)0x7fff001fed98 = v3982;

    // 0x14260dbcc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4006;

    // 0x14260dbe1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14260dbe7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4055;

    // 0x14260dbf1: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4068;

    // 0x14260dc27: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3966;

    // 0x14260dc39: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14260dc3f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4174;

    // 0x14260dc4d: mov dword ptr [rbp - 0xbc], esi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x14260dc97: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14260dc9d: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4296;

    // 0x14260dcaa: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x14260dd17: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4430;

    // 0x14260dd35: cmp r11, rax
    *(bytes<0>*)<sym> = t420;

    // 0x14260dd3c: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t421;
    *(uint8_t*)0x7fff001fee2d = t421;

    // 0x14260dd4d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t422;
    *(uint8_t*)0x7fff001fedc6 = t423;
    *(uint8_t*)0x7fff001fedc5 = t424;
    *(uint8_t*)0x7fff001fedc4 = t425;
    *(uint8_t*)0x7fff001fedc3 = t426;
    *(uint8_t*)0x7fff001fedc2 = t427;
    *(uint8_t*)0x7fff001fedc1 = t428;
    *(uint64_t*)0x7fff001fedc0 = v4368;

    // 0x14260dd76: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t429;
    *(uint8_t*)0x7fff001fedce = t430;
    *(uint8_t*)0x7fff001fedcd = t431;
    *(uint8_t*)0x7fff001fedcc = t432;
    *(uint8_t*)0x7fff001fedcb = t433;
    *(uint8_t*)0x7fff001fedca = t434;
    *(uint8_t*)0x7fff001fedc9 = t435;
    *(uint64_t*)0x7fff001fedc8 = v4424;

    // 0x14260dd84: cmp r11, rax
    *(bytes<0>*)<sym> = t436;

    // 0x14260dd8b: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = t437;
    *(uint8_t*)0x7fff001fee2c = t437;

    // 0x14260ddc8: cmp r11, rax
    *(bytes<0>*)<sym> = t438;

    // 0x14260ddce: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t439;
    *(uint8_t*)0x7fff001fee2e = t439;

    // 0x14260de35: movzx eax, r8b
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x14260de39: and eax, r14d
    *(bytes<0>*)<sym> = t442;

    // 0x14260de3f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t443;
    *(uint8_t*)0x7fff001fed96 = t444;
    *(uint8_t*)0x7fff001fed95 = t445;
    *(uint8_t*)0x7fff001fed94 = t446;
    *(uint8_t*)0x7fff001fed93 = t447;
    *(uint8_t*)0x7fff001fed92 = t448;
    *(uint8_t*)0x7fff001fed91 = t449;
    *(uint64_t*)0x7fff001fed90 = v4783;

    // 0x14260de68: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfd314664edfe3c7b;

    // 0x14260de70: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14260dea5: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4823;

    // 0x14260deb6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa901265b5717b76a;

    // 0x14260df04: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x52045f2daae32f66;

    // 0x14260df0f: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x14260df2a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5069;

    // 0x14260df81: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5150;

    // 0x14260df88: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t450;
    *(uint8_t*)0x7fff001fed26 = t451;
    *(uint8_t*)0x7fff001fed25 = t452;
    *(uint8_t*)0x7fff001fed24 = t453;
    *(uint8_t*)0x7fff001fed23 = t454;
    *(uint8_t*)0x7fff001fed22 = t455;
    *(uint8_t*)0x7fff001fed21 = t456;
    *(uint64_t*)0x7fff001fed20 = v5107;

    // 0x14260df92: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5098;

    // 0x14260dfff: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t457;
    *(uint8_t*)0x7fff001fed2e = t458;
    *(uint8_t*)0x7fff001fed2d = t459;
    *(uint8_t*)0x7fff001fed2c = t460;
    *(uint8_t*)0x7fff001fed2b = t461;
    *(uint8_t*)0x7fff001fed2a = t462;
    *(uint8_t*)0x7fff001fed29 = t463;
    *(uint64_t*)0x7fff001fed28 = v5285;

    // 0x14260e00e: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5300;

    // 0x14260e01d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t464;
    *(uint8_t*)0x7fff001fecfe = t465;
    *(uint8_t*)0x7fff001fecfd = t466;
    *(uint8_t*)0x7fff001fecfc = t467;
    *(uint8_t*)0x7fff001fecfb = t468;
    *(uint8_t*)0x7fff001fecfa = t469;
    *(uint8_t*)0x7fff001fecf9 = t470;
    *(uint64_t*)0x7fff001fecf8 = v5315;

    // 0x14260e027: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x5e;
    *(uint8_t*)0x7fff001fedfe = 0xbd;
    *(uint8_t*)0x7fff001fedfd = 0x86;
    *(uint8_t*)0x7fff001fedfc = 0xf7;
    *(uint8_t*)0x7fff001fedfb = 0x87;
    *(uint8_t*)0x7fff001fedfa = 0x21;
    *(uint8_t*)0x7fff001fedf9 = 0xb2;
    *(uint64_t*)0x7fff001fedf8 = v5330;

    // 0x14260e02f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t471;
    *(uint8_t*)0x7fff001fed36 = t472;
    *(uint8_t*)0x7fff001fed35 = t473;
    *(uint8_t*)0x7fff001fed34 = t474;
    *(uint8_t*)0x7fff001fed33 = t475;
    *(uint8_t*)0x7fff001fed32 = t476;
    *(uint8_t*)0x7fff001fed31 = t477;
    *(uint64_t*)0x7fff001fed30 = v5343;

    // 0x14260e03d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5356;

    // 0x14260e04b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5369;

    // 0x14260e059: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5382;

    // 0x14260e067: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t478;
    *(uint8_t*)0x7fff001fecf6 = t479;
    *(uint8_t*)0x7fff001fecf5 = t480;
    *(uint8_t*)0x7fff001fecf4 = t481;
    *(uint8_t*)0x7fff001fecf3 = t482;
    *(uint8_t*)0x7fff001fecf2 = t483;
    *(uint8_t*)0x7fff001fecf1 = t484;
    *(uint64_t*)0x7fff001fecf0 = v5395;

    // 0x14260e075: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5408;

    // 0x14260e083: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5421;

    // 0x14260e099: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5438;

    // 0x14260e0af: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v5455;

    // 0x14260e11e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xb9;
    *(uint8_t*)0x7fff001fee06 = 0xa1;
    *(uint8_t*)0x7fff001fee05 = 0xa1;
    *(uint8_t*)0x7fff001fee04 = 0xa6;
    *(uint8_t*)0x7fff001fee03 = 0xd9;
    *(uint8_t*)0x7fff001fee02 = 0x18;
    *(uint8_t*)0x7fff001fee01 = 0x55;
    *(uint64_t*)0x7fff001fee00 = v5581;

    // 0x14260e163: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5647;

    // 0x14260e19d: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t485;
    *(uint8_t*)0x7fff001fedb6 = t486;
    *(uint8_t*)0x7fff001fedb5 = t487;
    *(uint8_t*)0x7fff001fedb4 = t488;
    *(uint8_t*)0x7fff001fedb3 = t489;
    *(uint8_t*)0x7fff001fedb2 = t490;
    *(uint8_t*)0x7fff001fedb1 = t491;
    *(uint64_t*)0x7fff001fedb0 = v5719;

    // 0x14260e1ac: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x2d;
    *(uint8_t*)0x7fff001fedae = 0xd5;
    *(uint8_t*)0x7fff001fedad = 0x86;
    *(uint8_t*)0x7fff001fedac = 0x75;
    *(uint8_t*)0x7fff001fedab = 0x7a;
    *(uint8_t*)0x7fff001fedaa = 0x73;
    *(uint8_t*)0x7fff001feda9 = 0x2b;
    *(uint64_t*)0x7fff001feda8 = v5748;

    // 0x14260e211: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t492;
    *(uint8_t*)0x7fff001fedd6 = t493;
    *(uint8_t*)0x7fff001fedd5 = t494;
    *(uint8_t*)0x7fff001fedd4 = t495;
    *(uint8_t*)0x7fff001fedd3 = t496;
    *(uint8_t*)0x7fff001fedd2 = t497;
    *(uint8_t*)0x7fff001fedd1 = t498;
    *(uint64_t*)0x7fff001fedd0 = v5842;

    // 0x14260e280: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5969;

    // 0x14260e28e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5988;

    // 0x14260e2ab: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6011;

    // 0x14260e2fb: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xe;
    *(uint8_t*)0x7fff001fedc6 = 0x90;
    *(uint8_t*)0x7fff001fedc5 = 0xd1;
    *(uint8_t*)0x7fff001fedc4 = 0x6e;
    *(uint8_t*)0x7fff001fedc3 = 0x8b;
    *(uint8_t*)0x7fff001fedc2 = 0xb0;
    *(uint8_t*)0x7fff001fedc1 = 0xc8;
    *(uint64_t*)0x7fff001fedc0 = v6087;

    // 0x14260e35b: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t499;
    *(uint8_t*)0x7fff001fedbe = t500;
    *(uint8_t*)0x7fff001fedbd = t501;
    *(uint8_t*)0x7fff001fedbc = t502;
    *(uint8_t*)0x7fff001fedbb = t503;
    *(uint8_t*)0x7fff001fedba = t504;
    *(uint8_t*)0x7fff001fedb9 = t505;
    *(uint64_t*)0x7fff001fedb8 = v6209;

    // 0x14260e444: mov qword ptr [rbx], r12
    *(uint8_t*)0x7fff001fee47 = t499;
    *(uint8_t*)0x7fff001fee46 = t500;
    *(uint8_t*)0x7fff001fee45 = t501;
    *(uint8_t*)0x7fff001fee44 = t502;
    *(uint8_t*)0x7fff001fee43 = t503;
    *(uint8_t*)0x7fff001fee42 = t504;
    *(uint8_t*)0x7fff001fee41 = t505;
    *(uint64_t*)0x7fff001fee40 = v6209;

    // 0x14260e447: mov qword ptr [rbx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t506;
    *(uint8_t*)0x7fff001fee4e = t507;
    *(uint8_t*)0x7fff001fee4d = t508;
    *(uint8_t*)0x7fff001fee4c = t509;
    *(uint8_t*)0x7fff001fee4b = t510;
    *(uint8_t*)0x7fff001fee4a = t511;
    *(uint8_t*)0x7fff001fee49 = t512;
    *(uint64_t*)0x7fff001fee48 = v6464;

    // 0x14260e47e: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t513;
    *(uint8_t*)0x7fff001fee76 = t514;
    *(uint8_t*)0x7fff001fee75 = t515;
    *(uint8_t*)0x7fff001fee74 = t516;
    *(uint8_t*)0x7fff001fee73 = t517;
    *(uint8_t*)0x7fff001fee72 = t518;
    *(uint8_t*)0x7fff001fee71 = t519;
    *(uint64_t*)0x7fff001fee70 = v6540;

    // 0x14260e486: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t520;
    *(uint8_t*)0x7fff001fee96 = t521;
    *(uint8_t*)0x7fff001fee95 = t522;
    *(uint8_t*)0x7fff001fee94 = t523;
    *(uint8_t*)0x7fff001fee93 = t524;
    *(uint8_t*)0x7fff001fee92 = t525;
    *(uint8_t*)0x7fff001fee91 = t526;
    *(uint64_t*)0x7fff001fee90 = v6559;

    // 0x14260e561: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t527;
    *(uint8_t*)0x7fff001feece = t528;
    *(uint8_t*)0x7fff001feecd = t529;
    *(uint8_t*)0x7fff001feecc = t530;
    *(uint8_t*)0x7fff001feecb = t531;
    *(uint8_t*)0x7fff001feeca = t532;
    *(uint8_t*)0x7fff001feec9 = t533;
    *(uint64_t*)0x7fff001feec8 = v6790;

    // 0x14260e56f: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t534;
    *(uint8_t*)0x7fff001fef2e = t535;
    *(uint8_t*)0x7fff001fef2d = t536;
    *(uint8_t*)0x7fff001fef2c = t537;
    *(uint8_t*)0x7fff001fef2b = t538;
    *(uint8_t*)0x7fff001fef2a = t539;
    *(uint8_t*)0x7fff001fef29 = t540;
    *(uint64_t*)0x7fff001fef28 = v6809;

    // 0x14260e5a4: mov qword ptr [rbx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6896;

    // 0x14260e5b2: mov qword ptr [rbx + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6915;

    // 0x14260e608: mov qword ptr [rbx + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6994;

    // 0x14260e651: movzx r14d, al
    *(bytes<0>*)<sym> = t541;
    *(bytes<0>*)<sym> = t542;

    // 0x14260e655: and r14d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t543;

    // 0x14260e69d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7133;

    // 0x14260e6b0: movzx eax, al
    *(bytes<0>*)<sym> = t544;
    *(bytes<0>*)<sym> = t545;

    // 0x14260e6b6: and eax, edx
    *(bytes<0>*)<sym> = t546;

    // 0x14260e708: or r12d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x14260e70b: or r12d, r8d
    *(bytes<0>*)<sym> = t548;

    // 0x14260e77e: mov qword ptr [rcx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t549;
    *(uint8_t*)0x7fff001fef9e = t550;
    *(uint8_t*)0x7fff001fef9d = t551;
    *(uint8_t*)0x7fff001fef9c = t552;
    *(uint8_t*)0x7fff001fef9b = t553;
    *(uint8_t*)0x7fff001fef9a = t554;
    *(uint8_t*)0x7fff001fef99 = t555;
    *(uint64_t*)0x7fff001fef98 = v7394;

    // 0x14260e79b: mov qword ptr [rcx + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v7436;

    // 0x14260e7a2: mov qword ptr [rcx + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7428;

    // 0x14260e8a5: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t556;
    *(uint8_t*)0x7fff001fefb6 = t557;
    *(uint8_t*)0x7fff001fefb5 = t558;
    *(uint8_t*)0x7fff001fefb4 = t559;
    *(uint8_t*)0x7fff001fefb3 = t560;
    *(uint8_t*)0x7fff001fefb2 = t561;
    *(uint8_t*)0x7fff001fefb1 = t562;
    *(uint64_t*)0x7fff001fefb0 = v7595;

    // 0x14260e921: mov qword ptr [r13 + 0x180], rsi
    *(uint64_t*)0x7fff001fefc0 = v7839;

    // 0x14260e928: mov qword ptr [r13 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7831;

    // 0x14260e9d6: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t563;
    *(uint8_t*)0x7fff001fefde = t564;
    *(uint8_t*)0x7fff001fefdd = t565;
    *(uint8_t*)0x7fff001fefdc = t566;
    *(uint8_t*)0x7fff001fefdb = t567;
    *(uint8_t*)0x7fff001fefda = t568;
    *(uint8_t*)0x7fff001fefd9 = t569;
    *(uint64_t*)0x7fff001fefd8 = v8037;

    // 0x140416f5c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x140416f61;

    // 0x140416f69: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x140416f6d;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t570;
    *(uint8_t*)0x7fff001feff6 = t571;
    *(uint8_t*)0x7fff001feff5 = t572;
    *(uint8_t*)0x7fff001feff4 = t573;
    *(uint8_t*)0x7fff001feff3 = t574;
    *(uint8_t*)0x7fff001feff2 = t575;
    *(uint8_t*)0x7fff001feff1 = t576;
    *(uint64_t*)0x7fff001feff0 = v8330;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t577;
    *(uint8_t*)0x7fff001fefee = t578;
    *(uint8_t*)0x7fff001fefed = t579;
    *(uint8_t*)0x7fff001fefec = t580;
    *(uint8_t*)0x7fff001fefeb = t581;
    *(uint8_t*)0x7fff001fefea = t582;
    *(uint8_t*)0x7fff001fefe9 = t583;
    *(uint64_t*)0x7fff001fefe8 = v8306;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t584;
    *(uint8_t*)0x7fff001fefe6 = t585;
    *(uint8_t*)0x7fff001fefe5 = t586;
    *(uint8_t*)0x7fff001fefe4 = t587;
    *(uint8_t*)0x7fff001fefe3 = t588;
    *(uint8_t*)0x7fff001fefe2 = t589;
    *(uint8_t*)0x7fff001fefe1 = t590;
    *(uint64_t*)0x7fff001fefe0 = v8328;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8304;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t591;
    *(uint8_t*)0x7fff001fefd6 = t592;
    *(uint8_t*)0x7fff001fefd5 = t593;
    *(uint8_t*)0x7fff001fefd4 = t594;
    *(uint8_t*)0x7fff001fefd3 = t595;
    *(uint8_t*)0x7fff001fefd2 = t596;
    *(uint8_t*)0x7fff001fefd1 = t597;
    *(uint64_t*)0x7fff001fefd0 = v8314;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t598;
    *(uint8_t*)0x7fff001fefce = t599;
    *(uint8_t*)0x7fff001fefcd = t600;
    *(uint8_t*)0x7fff001fefcc = t601;
    *(uint8_t*)0x7fff001fefcb = t602;
    *(uint8_t*)0x7fff001fefca = t603;
    *(uint8_t*)0x7fff001fefc9 = t604;
    *(uint64_t*)0x7fff001fefc8 = v8346;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t605;
    *(uint8_t*)0x7fff001fefc6 = t606;
    *(uint8_t*)0x7fff001fefc5 = t607;
    *(uint8_t*)0x7fff001fefc4 = t608;
    *(uint8_t*)0x7fff001fefc3 = t609;
    *(uint8_t*)0x7fff001fefc2 = t610;
    *(uint8_t*)0x7fff001fefc1 = t611;
    *(uint64_t*)0x7fff001fefc0 = v8344;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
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

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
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

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t612;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t613;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t614;
    *(uint8_t*)0x7fff001fee96 = t615;
    *(uint8_t*)0x7fff001fee95 = t616;
    *(uint8_t*)0x7fff001fee94 = t617;
    *(uint8_t*)0x7fff001fee93 = t618;
    *(uint8_t*)0x7fff001fee92 = t619;
    *(uint8_t*)0x7fff001fee91 = t620;
    *(uint64_t*)0x7fff001fee90 = v8563;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v8665;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t621;
    *(uint8_t*)0x7fff001fee7e = t622;
    *(uint8_t*)0x7fff001fee7d = t623;
    *(uint8_t*)0x7fff001fee7c = t624;
    *(uint8_t*)0x7fff001fee7b = t625;
    *(uint8_t*)0x7fff001fee7a = t626;
    *(uint8_t*)0x7fff001fee79 = t627;
    *(uint64_t*)0x7fff001fee78 = v8624;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8667;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v8640;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v8661;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t628;
    *(uint8_t*)0x7fff001fee26 = t629;
    *(uint8_t*)0x7fff001fee25 = t630;
    *(uint8_t*)0x7fff001fee24 = t631;
    *(uint8_t*)0x7fff001fee23 = t632;
    *(uint8_t*)0x7fff001fee22 = t633;
    *(uint8_t*)0x7fff001fee21 = t634;
    *(uint64_t*)0x7fff001fee20 = v8561;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint8_t*)0x7fff001fee10 = 0xa9;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
