# Devirtualized pseudocode — chain bdll_1803ccb32

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ccb32` |
| seed | `0xf8c88896b8e6c0e` |
| insns_emulated | `3798` |
| expected_insns | `1134` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1454` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1051 |
| raw mem_writes | 6481 |
| stmts after lifting | 2412 |
| constant-only writes before fold | 1091 |
| constant-only writes after fold  | 1091 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1456
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2864)
    t2 = zext<?>(v2867)
    t3 = zext<?>(v2875)
    t4 = zext<?>(v2878)
    t5 = (v2886 >> 0x1e)
    t6 = zext<?>(v2895)
    t7 = zext<?>(v2898)
    t8 = zext<?>(v2914)
    t9 = zext<?>(v2925)
   t10 = (v2915 << 0x1e)
   t11 = (v2879 | v2933)
   t12 = (v2947 >> 0x3c)
   t13 = concat(extract<63:8>(v2949), (extract<7:0>(v2949) + zext<?>(v2958)))
   t14 = zext<?>(v2973)
   t15 = (v2974 << 0x3c)
   t16 = (v2940 & v2983)
   t17 = (v2985 - v2839)
   t18 = (v2992 + v2976)
   t19 = (v3008 + v2839)
   t20 = (v3060 - v3008)
   t21 = (v3062 + v2792)
   t22 = (v3127 >> 0x21)
   t23 = (0x8 + v2792)
   t24 = (v3136 & v3140)
   t25 = zext<?>(v3157)
   t26 = (v3158 << 0x21)
   t27 = (v3166 + v3142)
   t28 = (v3173 + v3062)
   t29 = (v3212 ^ v3210)
   t30 = (v3216 * v3210)
   t31 = (v3227 >> 0x3c)
   t32 = (v3236 >> 0x20)
   t33 = (v3238 >> (zext<64>(extract<7:0>(v3229)) & 0x3f))
   t34 = (v3254 ^ v3252)
   t35 = (v3256 * v3252)
   t36 = (v3267 >> 0x3c)
   t37 = (v3276 >> 0x20)
   t38 = (v3278 >> (zext<64>(extract<7:0>(v3269)) & 0x3f))
   t39 = (v3245 ^ v3223)
   t40 = (v3292 * v3210)
   t41 = (v3285 ^ v3263)
   t42 = (v3303 * v3252)
   t43 = (v3310 ^ v3299)
   t44 = (v3321 ^ v3314)
   t45 = (v3343 ^ v3330)
   t46 = (v3345 * v3330)
   t47 = (v3356 >> 0x3c)
   t48 = (v3365 >> 0x20)
   t49 = (v3367 >> (zext<64>(extract<7:0>(v3358)) & 0x3f))
   t50 = (v3374 ^ v3352)
   t51 = (v3381 * v3330)
   t52 = (v3388 ^ v3299)
   t53 = (v3410 ^ v3403)
   t54 = (v3412 | v3323)
   t55 = concat(0x0, ((v3435 == 1) ? 0x1 : 0x0))
   t56 = (v3441 ^ v3439)
   t57 = (v3443 * v3439)
   t58 = (v3454 >> 0x3c)
   t59 = (v3463 >> 0x20)
   t60 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
   t61 = (v3472 ^ v3450)
   t62 = (v3479 * v3439)
   t63 = (v3486 ^ v3299)
   t64 = concat(0x0, ((v3512 == 1) ? 0x1 : 0x0))
   t65 = (v3520 ^ v3518)
   t66 = (v3522 * v3518)
   t67 = (v3533 >> 0x3c)
   t68 = (v3542 >> 0x20)
   t69 = (v3544 >> (zext<64>(extract<7:0>(v3535)) & 0x3f))
   t70 = zext<?>(v3558)
   t71 = (v3551 ^ v3529)
   t72 = (v3577 * v3518)
   t73 = (v3590 ^ v3588)
   t74 = (v3592 * v3588)
   t75 = (v3603 >> 0x3c)
   t76 = (v3612 >> 0x20)
   t77 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t78 = (v3621 ^ v3599)
   t79 = (v3628 * v3588)
   t80 = (v3635 ^ v3584)
   t81 = (v3648 ^ v3646)
   t82 = (v3661 * v3646)
   t83 = (v3672 >> 0x3c)
   t84 = (v3681 >> 0x20)
   t85 = (v3683 >> (zext<64>(extract<7:0>(v3674)) & 0x3f))
   t86 = (v3697 ^ v3639)
   t87 = (v3690 ^ v3668)
   t88 = (v3706 * v3646)
   t89 = (v3713 ^ v3584)
   t90 = (v3735 ^ v3717)
   t91 = (v3737 | v3699)
   t92 = (v3753 ^ v3751)
   t93 = (v3755 * v3751)
   t94 = (v3766 >> 0x3c)
   t95 = (v3775 >> 0x20)
   t96 = (v3777 >> (zext<64>(extract<7:0>(v3768)) & 0x3f))
   t97 = (v3784 ^ v3762)
   t98 = (v3791 * v3751)
   t99 = (v3798 ^ v3584)
  t100 = (v3809 ^ v3802)
  t101 = (v3811 | v3744)
  t102 = concat(0x0, ((v3863 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v4082)
  t104 = concat(extract<63:8>(v4083), 0x0)
  t105 = (v4234 ^ v4232)
  t106 = (v4238 * v4232)
  t107 = (v4249 >> 0x3c)
  t108 = (v4258 >> 0x20)
  t109 = (v4260 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
  t110 = (v4267 ^ v4245)
  t111 = (v4294 * v4232)
  t112 = (v4307 ^ v4305)
  t113 = (v4309 * v4305)
  t114 = (v4320 >> 0x3c)
  t115 = (v4329 >> 0x20)
  t116 = (v4331 >> (zext<64>(extract<7:0>(v4322)) & 0x3f))
  t117 = (v4338 ^ v4316)
  t118 = (v4345 * v4305)
  t119 = (v4301 ^ v4352)
  t120 = (v4365 ^ v4363)
  t121 = (v4378 * v4363)
  t122 = (v4389 >> 0x3c)
  t123 = (v4398 >> 0x20)
  t124 = (v4400 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
  t125 = (v4414 ^ v4356)
  t126 = (v4407 ^ v4385)
  t127 = (v4423 * v4363)
  t128 = (v4430 ^ v4352)
  t129 = (v4441 ^ v4434)
  t130 = (v4443 | v4416)
  t131 = (v4459 ^ v4457)
  t132 = (v4461 * v4457)
  t133 = (v4472 >> 0x3c)
  t134 = (v4481 >> 0x20)
  t135 = (v4483 >> (zext<64>(extract<7:0>(v4474)) & 0x3f))
  t136 = (v4490 ^ v4468)
  t137 = (v4497 * v4457)
  t138 = (v4504 ^ v4352)
  t139 = (v4515 ^ v4508)
  t140 = (v4517 | v4450)
  t141 = concat(0x0, ((v4540 == 1) ? 0x1 : 0x0))
  t142 = (v4619 | v4621)
  t143 = (v4643 | v4083)
  t144 = (v4675 * v4657)
  t145 = (v4681 + v4677)
  t146 = concat(extract<63:8>(v4677), 0xc6)
  t147 = concat(extract<63:8>(v4677), 0xc7)
  t148 = (v4683 * 0x600000000400)
  t149 = (v4818 * v4621)
  t150 = (v4820 + v2234)
  t151 = (v5277 ^ v5275)
  t152 = (v5279 * v5275)
  t153 = (v5290 >> 0x3c)
  t154 = (v5299 >> 0x20)
  t155 = (v5301 >> (zext<64>(extract<7:0>(v5292)) & 0x3f))
  t156 = (v5308 ^ v5286)
  t157 = (v5328 * v5275)
  t158 = (v5335 ^ v3299)
  t159 = (v5359 ^ v5357)
  t160 = (v5361 * v5357)
  t161 = (v5372 >> 0x3c)
  t162 = (v5381 >> 0x20)
  t163 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
  t164 = (v5390 ^ v5368)
  t165 = (v5397 * v5357)
  t166 = (v5404 ^ v3584)
  t167 = (v5426 + v5339)
  t168 = (v5428 * v4824)
  t169 = (v5440 - v5436)
  t170 = (v5450 + v5436)
  t171 = (v5462 - v5454)
  t172 = (v5472 + v5464)
  t173 = (v5474 * v5482)
  t174 = (v5484 + v5454)
  t175 = (v5554 - v5488)
  t176 = (v5547 - v5488)
  t177 = (v5588 ^ v5584)
  t178 = (v5590 * v5584)
  t179 = (v5601 >> 0x3c)
  t180 = (v5610 >> 0x20)
  t181 = (v5612 >> (zext<64>(extract<7:0>(v5603)) & 0x3f))
  t182 = (v5626 + v5576)
  t183 = (v5619 ^ v5597)
  t184 = (v5636 * v5584)
  t185 = (v5643 ^ v4352)
  t186 = (v5647 - v5488)
  t187 = (v5694 - v5662)
  t188 = (v5716 + v5708)
  t189 = (v5662 + v4845)
  t190 = (v5742 + v5734)
  t191 = (v5786 - v5779)
  t192 = (v5796 + v5788)
  t193 = concat(extract<63:8>(v5788), 0x0)
  t194 = concat(extract<63:8>(v5576), 0xc6)
  t195 = concat(extract<63:8>(v5597), ((v3863 == 0) ? 0x1 : 0x0))
  t196 = concat(0x0, (0xc6 & ((v3863 == 0) ? 0x1 : 0x0)))
  t197 = zext<?>(v5838)
  t198 = zext<?>(v5841)
  t199 = (v5798 * v5856)
  t200 = (v5876 + v5884)
  t201 = (v5907 - v5586)
  t202 = (v5917 * v5909)
  t203 = (v6016 - v5586)
  t204 = (v6018 - v5924)
  t205 = (v6038 + v5586)
  t206 = (v6067 - v6065)
  t207 = (v6097 * v6069)
  t208 = (v6104 + v6065)
  t209 = (v6485 - v6108)
  t210 = (v6523 + v6516)
  t211 = (v6595 * v4657)
  t212 = (v6601 + v6597)
  t213 = (v6613 - v6615)
  t214 = (v6617 * v5856)
  t215 = (v6625 + v6615)
  t216 = zext<?>(v6669)
  t217 = (v6691 >> 0x1d)
  t218 = (v6707 - v6652)
  t219 = (v6611 * v6740)
  t220 = (v6740 & v6757)
  t221 = zext<?>(v6766)
  t222 = zext<?>(v6771)
  t223 = zext<?>(v6779)
  t224 = zext<?>(v6787)
  t225 = (v6795 >> 0x1e)
  t226 = zext<?>(v6815)
  t227 = zext<?>(v6818)
  t228 = (v6878 << 0x1e)
  t229 = (v6788 | v6888)
  t230 = (v6652 >> 0x3b)
  t231 = zext<?>(v6929)
  t232 = zext<?>(v6937)
  t233 = (v6911 >> 0x3c)
  t234 = concat(extract<63:8>(v6819), (((~(v6963) & ~(v6967)) == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((~(v6963) & ~(v6967)) == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, extract<7:0>(v6945))
  t237 = concat(0x0, (extract<7:0>(v6945) + (((~(v6963) & ~(v6967)) == 1) ? 0x1 : 0x0)))
  t238 = zext<?>(v7084)
  t239 = (v7085 << 0x3c)
  t240 = (v6895 & v7094)
  t241 = (v7096 | v7087)
  t242 = (v7110 & v7112)
  t243 = (v7121 >> 0x1f)
  t244 = (v7123 & v7112)
  t245 = (v7103 >> 0x1f)
  t246 = (v7137 & v7112)
  t247 = (v7151 * v6759)
  t248 = (v7181 * v7130)
  t249 = (v7187 << 0x1f)
  t250 = (v7196 * v7153)
  t251 = (v7202 << 0x1f)
  t252 = (v7204 + v7166)
  t253 = (v7211 + v7189)
  t254 = concat(0x0, ((extract<7:0>(v6945) + (((~(v6963) & ~(v6967)) == 1) ? 0x1 : 0x0)) & 0xc))
  t255 = (v7219 & v7236)
  t256 = (v7256 & v7236)
  t257 = zext<?>(v7276)
  t258 = zext<?>(v7281)
  t259 = zext<?>(v7291)
  t260 = zext<?>(v7294)
  t261 = (v7302 >> 0x1e)
  t262 = (v7221 >> 0x1e)
  t263 = zext<?>(v7318)
  t264 = zext<?>(v7321)
  t265 = concat(0x0, (((~(v7340) & ~(v7344)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7348)
  t267 = zext<?>(v7357)
  t268 = zext<?>(v7366)
  t269 = (v7358 << 0x1e)
  t270 = (v7295 | v7374)
  t271 = (v7289 >> 0x3c)
  t272 = concat(extract<63:8>(v7367), (((~(v7397) & ~(v7401)) == 1) ? 0x1 : 0x0))
  t273 = concat(extract<63:8>(v7374), ((v7410 == 1) ? 0x1 : 0x0))
  t274 = concat(0x0, (((extract<7:0>(v6945) + (((~(v6963) & ~(v6967)) == 1) ? 0x1 : 0x0)) & 0xc) >> 0x2))
  t275 = zext<?>(v7422)
  t276 = zext<?>(v7427)
  t277 = zext<?>(v7432)
  t278 = (v7437 >> 0x3e)
  t279 = zext<?>(v7446)
  t280 = zext<?>(v7451)
  t281 = zext<?>(v7460)
  t282 = (v7183 >> 0x1f)
  t283 = zext<?>(v7476)
  t284 = (v7198 >> 0x1f)
  t285 = zext<?>(v7492)
  t286 = concat(0x0, ((((~(v7340) & ~(v7344)) == 1) ? 0x1 : 0x0) & ((v7410 == 1) ? 0x1 : 0x0)))
  t287 = concat(0x0, (((((~(v7340) & ~(v7344)) == 1) ? 0x1 : 0x0) & ((v7410 == 1) ? 0x1 : 0x0)) | (((~(v7397) & ~(v7401)) == 1) ? 0x1 : 0x0)))
  t288 = (v7517 >> 0x3c)
  t289 = concat(0x0, (((~(v7537) & ~(v7541)) == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v7545)
  t291 = concat(0x0, (((~(v7563) & ~(v7567)) == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v7571)
  t293 = concat(extract<63:8>(v7519), (extract<7:0>(v7519) + extract<7:0>(v7388)))
  t294 = concat(extract<63:8>(v7572), (extract<7:0>(v7571) << 0x2))
  t295 = concat(extract<63:8>(v7519), ((extract<7:0>(v7519) + extract<7:0>(v7388)) + (extract<7:0>(v7571) << 0x2)))
  t296 = concat(extract<63:8>(v7519), (((extract<7:0>(v7519) + extract<7:0>(v7388)) + (extract<7:0>(v7571) << 0x2)) + (((((~(v7340) & ~(v7344)) == 1) ? 0x1 : 0x0) & ((v7410 == 1) ? 0x1 : 0x0)) | (((~(v7397) & ~(v7401)) == 1) ? 0x1 : 0x0))))
  t297 = (v7381 & v7611)
  t298 = zext<?>(v7621)
  t299 = (v7622 << 0x3c)
  t300 = (v7613 | v7624)
  t301 = -(v7631)
  t302 = (v7689 * v7681)
  t303 = (v7631 + v7691)
  t304 = (v8223 - v7714)
  t305 = (v8254 + v8247)
  t306 = (v7681 - v8276)
  t307 = (v8303 - v7714)
  t308 = (v8305 + v8296)
  t309 = (v8383 + v5339)
  t310 = (v8385 * v8393)
  t311 = (v8399 - v8395)
  t312 = (v8409 + v8401)
  t313 = (v8395 + v4845)
  t314 = (v8427 + v8419)
  t315 = (v8411 * v8437)
  t316 = (v8429 + v8439)
  t317 = (v8462 * v8393)
  t318 = (v8468 + v8464)
  t319 = (v8464 - v8478)
  t320 = (v8490 + v8482)
  t321 = (v8492 * v8437)
  t322 = (v8482 - v8500)
  t323 = (v8512 + v8504)
  t324 = (v8534 + v8526)
  t325 = (v8556 + v8548)
  t326 = (v8478 + v4826)
  t327 = (v8570 + v8500)
  t328 = (v8610 + v8602)
  t329 = (v8612 + v8094)
  t330 = extract<63:56>(v2059)
  t331 = extract<55:48>(v2059)
  t332 = extract<47:40>(v2059)
  t333 = extract<39:32>(v2059)
  t334 = extract<31:24>(v2059)
  t335 = extract<23:16>(v2059)
  t336 = extract<15:8>(v2059)
  t337 = extract<63:56>(v2050)
  t338 = extract<55:48>(v2050)
  t339 = extract<47:40>(v2050)
  t340 = extract<39:32>(v2050)
  t341 = extract<31:24>(v2050)
  t342 = extract<23:16>(v2050)
  t343 = extract<15:8>(v2050)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2048)
  t352 = extract<55:48>(v2048)
  t353 = extract<47:40>(v2048)
  t354 = extract<39:32>(v2048)
  t355 = extract<31:24>(v2048)
  t356 = extract<23:16>(v2048)
  t357 = extract<15:8>(v2048)
  t358 = extract<63:56>(v2049)
  t359 = extract<55:48>(v2049)
  t360 = extract<47:40>(v2049)
  t361 = extract<39:32>(v2049)
  t362 = extract<31:24>(v2049)
  t363 = extract<23:16>(v2049)
  t364 = extract<15:8>(v2049)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2054)
  t373 = extract<55:48>(v2054)
  t374 = extract<47:40>(v2054)
  t375 = extract<39:32>(v2054)
  t376 = extract<31:24>(v2054)
  t377 = extract<23:16>(v2054)
  t378 = extract<15:8>(v2054)
  t379 = extract<63:56>(v2051)
  t380 = extract<55:48>(v2051)
  t381 = extract<47:40>(v2051)
  t382 = extract<39:32>(v2051)
  t383 = extract<31:24>(v2051)
  t384 = extract<23:16>(v2051)
  t385 = extract<15:8>(v2051)
  t386 = extract<63:56>(v2247)
  t387 = extract<55:48>(v2247)
  t388 = extract<47:40>(v2247)
  t389 = extract<39:32>(v2247)
  t390 = extract<31:24>(v2247)
  t391 = extract<23:16>(v2247)
  t392 = extract<15:8>(v2247)
  t393 = extract<63:56>(v2058)
  t394 = extract<55:48>(v2058)
  t395 = extract<47:40>(v2058)
  t396 = extract<39:32>(v2058)
  t397 = extract<31:24>(v2058)
  t398 = extract<23:16>(v2058)
  t399 = extract<15:8>(v2058)
  t400 = extract<63:56>(v2053)
  t401 = extract<55:48>(v2053)
  t402 = extract<47:40>(v2053)
  t403 = extract<39:32>(v2053)
  t404 = extract<31:24>(v2053)
  t405 = extract<23:16>(v2053)
  t406 = extract<15:8>(v2053)
  t407 = extract<63:56>(v2057)
  t408 = extract<55:48>(v2057)
  t409 = extract<47:40>(v2057)
  t410 = extract<39:32>(v2057)
  t411 = extract<31:24>(v2057)
  t412 = extract<23:16>(v2057)
  t413 = extract<15:8>(v2057)
  t414 = extract<31:0>(v2792)
  t415 = (v2864 & 0x3fffffff)
  t416 = extract<31:0>((0x8 + v2792))
  t417 = (v2875 & 0x3fffffff)
  t418 = extract<31:0>(v2888)
  t419 = (v2895 & 0x3fffffff)
  t420 = (v2878 - v2867)
  t421 = (extract<31:0>(v2888) + zext<?>(v2908))
  t422 = (v2914 & 0x3fffffff)
  t423 = (v2925 - v2898)
  t424 = (extract<7:0>(v2949) + zext<?>(v2958))
  t425 = zext<?>(v2972)
  t426 = extract<63:56>(v3076)
  t427 = extract<55:48>(v3076)
  t428 = extract<47:40>(v3076)
  t429 = extract<39:32>(v3076)
  t430 = extract<31:24>(v3076)
  t431 = extract<23:16>(v3076)
  t432 = extract<15:8>(v3076)
  t433 = (v3142 - 0x8)
  t434 = (extract<31:0>(v3129) + zext<?>(v3151))
  t435 = extract<63:56>(v3214)
  t436 = extract<55:48>(v3214)
  t437 = extract<47:40>(v3214)
  t438 = extract<39:32>(v3214)
  t439 = extract<31:24>(v3214)
  t440 = extract<23:16>(v3214)
  t441 = extract<15:8>(v3214)
  t442 = extract<63:56>(v3299)
  t443 = extract<55:48>(v3299)
  t444 = extract<47:40>(v3299)
  t445 = extract<39:32>(v3299)
  t446 = extract<31:24>(v3299)
  t447 = extract<23:16>(v3299)
  t448 = extract<15:8>(v3299)
  t449 = (v3490 - v3497)
  t450 = (extract<31:0>(v3516) & extract<31:0>(v3437))
  t451 = extract<63:56>(v3559)
  t452 = extract<55:48>(v3559)
  t453 = extract<47:40>(v3559)
  t454 = extract<39:32>(v3559)
  t455 = extract<31:24>(v3558)
  t456 = extract<23:16>(v3558)
  t457 = extract<15:8>(v3558)
  t458 = extract<63:56>(v3138)
  t459 = extract<55:48>(v3138)
  t460 = extract<47:40>(v3138)
  t461 = extract<39:32>(v3138)
  t462 = extract<31:24>(v3138)
  t463 = extract<23:16>(v3138)
  t464 = extract<15:8>(v3138)
  t465 = extract<63:56>(v3584)
  t466 = extract<55:48>(v3584)
  t467 = extract<47:40>(v3584)
  t468 = extract<39:32>(v3584)
  t469 = extract<31:24>(v3584)
  t470 = extract<23:16>(v3584)
  t471 = extract<15:8>(v3584)
  t472 = (extract<31:0>(v3867) & 0x1)
  t473 = extract<63:56>(v4083)
  t474 = extract<55:48>(v4083)
  t475 = extract<47:40>(v4083)
  t476 = extract<39:32>(v4083)
  t477 = extract<31:24>(v4082)
  t478 = extract<23:16>(v4082)
  t479 = extract<15:8>(v4082)
  t480 = extract<63:56>(v4236)
  t481 = extract<55:48>(v4236)
  t482 = extract<47:40>(v4236)
  t483 = extract<39:32>(v4236)
  t484 = extract<31:24>(v4236)
  t485 = extract<23:16>(v4236)
  t486 = extract<15:8>(v4236)
  t487 = extract<63:56>(v4657)
  t488 = extract<55:48>(v4657)
  t489 = extract<47:40>(v4657)
  t490 = extract<39:32>(v4657)
  t491 = extract<31:24>(v4657)
  t492 = extract<23:16>(v4657)
  t493 = extract<15:8>(v4657)
  t494 = extract<63:56>(v4731)
  t495 = extract<55:48>(v4731)
  t496 = extract<47:40>(v4731)
  t497 = extract<39:32>(v4731)
  t498 = extract<31:24>(v4731)
  t499 = extract<23:16>(v4731)
  t500 = extract<15:8>(v4731)
  t501 = extract<63:56>(v4803)
  t502 = extract<55:48>(v4803)
  t503 = extract<47:40>(v4803)
  t504 = extract<39:32>(v4803)
  t505 = extract<31:24>(v4803)
  t506 = extract<23:16>(v4803)
  t507 = extract<15:8>(v4803)
  t508 = extract<63:56>(v4826)
  t509 = extract<55:48>(v4826)
  t510 = extract<47:40>(v4826)
  t511 = extract<39:32>(v4826)
  t512 = extract<31:24>(v4826)
  t513 = extract<23:16>(v4826)
  t514 = extract<15:8>(v4826)
  t515 = extract<63:56>(v4858)
  t516 = extract<55:48>(v4858)
  t517 = extract<47:40>(v4858)
  t518 = extract<39:32>(v4858)
  t519 = extract<31:24>(v4858)
  t520 = extract<23:16>(v4858)
  t521 = extract<15:8>(v4858)
  t522 = extract<63:56>(v4871)
  t523 = extract<55:48>(v4871)
  t524 = extract<47:40>(v4871)
  t525 = extract<39:32>(v4871)
  t526 = extract<31:24>(v4871)
  t527 = extract<23:16>(v4871)
  t528 = extract<15:8>(v4871)
  t529 = extract<63:56>(v4884)
  t530 = extract<55:48>(v4884)
  t531 = extract<47:40>(v4884)
  t532 = extract<39:32>(v4884)
  t533 = extract<31:24>(v4884)
  t534 = extract<23:16>(v4884)
  t535 = extract<15:8>(v4884)
  t536 = extract<63:56>(v4910)
  t537 = extract<55:48>(v4910)
  t538 = extract<47:40>(v4910)
  t539 = extract<39:32>(v4910)
  t540 = extract<31:24>(v4910)
  t541 = extract<23:16>(v4910)
  t542 = extract<15:8>(v4910)
  t543 = extract<63:56>(v4923)
  t544 = extract<55:48>(v4923)
  t545 = extract<47:40>(v4923)
  t546 = extract<39:32>(v4923)
  t547 = extract<31:24>(v4923)
  t548 = extract<23:16>(v4923)
  t549 = extract<15:8>(v4923)
  t550 = extract<63:56>(v4936)
  t551 = extract<55:48>(v4936)
  t552 = extract<47:40>(v4936)
  t553 = extract<39:32>(v4936)
  t554 = extract<31:24>(v4936)
  t555 = extract<23:16>(v4936)
  t556 = extract<15:8>(v4936)
  t557 = extract<63:56>(v5339)
  t558 = extract<55:48>(v5339)
  t559 = extract<47:40>(v5339)
  t560 = extract<39:32>(v5339)
  t561 = extract<31:24>(v5339)
  t562 = extract<23:16>(v5339)
  t563 = extract<15:8>(v5339)
  t564 = extract<63:56>(v5408)
  t565 = extract<55:48>(v5408)
  t566 = extract<47:40>(v5408)
  t567 = extract<39:32>(v5408)
  t568 = extract<31:24>(v5408)
  t569 = extract<23:16>(v5408)
  t570 = extract<15:8>(v5408)
  t571 = extract<63:56>(v5758)
  t572 = extract<55:48>(v5758)
  t573 = extract<47:40>(v5758)
  t574 = extract<39:32>(v5758)
  t575 = extract<31:24>(v5758)
  t576 = extract<23:16>(v5758)
  t577 = extract<15:8>(v5758)
  t578 = (0xc6 & ((v3863 == 0) ? 0x1 : 0x0))
  t579 = zext<?>(v5837)
  t580 = (0x1 & v5838)
  t581 = extract<63:56>(v5856)
  t582 = extract<55:48>(v5856)
  t583 = extract<47:40>(v5856)
  t584 = extract<39:32>(v5856)
  t585 = extract<31:24>(v5838)
  t586 = extract<23:16>(v5838)
  t587 = extract<15:8>(v5838)
  t588 = extract<63:56>(v5888)
  t589 = extract<55:48>(v5888)
  t590 = extract<47:40>(v5888)
  t591 = extract<39:32>(v5888)
  t592 = extract<31:24>(v5888)
  t593 = extract<23:16>(v5888)
  t594 = extract<15:8>(v5888)
  t595 = extract<63:56>(v6046)
  t596 = extract<55:48>(v6046)
  t597 = extract<47:40>(v6046)
  t598 = extract<39:32>(v6046)
  t599 = extract<31:24>(v6046)
  t600 = extract<23:16>(v6046)
  t601 = extract<15:8>(v6046)
  t602 = extract<63:56>(v6077)
  t603 = extract<55:48>(v6077)
  t604 = extract<47:40>(v6077)
  t605 = extract<39:32>(v6077)
  t606 = extract<63:56>(v6545)
  t607 = extract<55:48>(v6545)
  t608 = extract<47:40>(v6545)
  t609 = extract<39:32>(v6545)
  t610 = extract<31:24>(v6545)
  t611 = extract<23:16>(v6545)
  t612 = extract<15:8>(v6545)
  t613 = extract<63:56>(v6629)
  t614 = extract<55:48>(v6629)
  t615 = extract<47:40>(v6629)
  t616 = extract<39:32>(v6629)
  t617 = extract<31:24>(v6629)
  t618 = extract<23:16>(v6629)
  t619 = extract<15:8>(v6629)
  t620 = extract<31:0>(v6652)
  t621 = extract<63:56>(v6721)
  t622 = extract<55:48>(v6721)
  t623 = extract<47:40>(v6721)
  t624 = extract<39:32>(v6721)
  t625 = extract<31:24>(v6721)
  t626 = extract<23:16>(v6721)
  t627 = extract<15:8>(v6721)
  t628 = extract<63:56>(v6742)
  t629 = extract<55:48>(v6742)
  t630 = extract<47:40>(v6742)
  t631 = extract<39:32>(v6742)
  t632 = extract<31:24>(v6742)
  t633 = extract<23:16>(v6742)
  t634 = extract<15:8>(v6742)
  t635 = (v6766 & 0x3fffffff)
  t636 = (v6669 & 0x3fffffff)
  t637 = extract<31:0>(v6797)
  t638 = (extract<31:0>(v6797) & 0x3fffffff)
  t639 = (v6815 & 0x3fffffff)
  t640 = (v6818 - v6929)
  t641 = (extract<7:0>(v6945) + (((~(v6963) & ~(v6967)) == 1) ? 0x1 : 0x0))
  t642 = zext<?>(v7083)
  t643 = extract<63:56>(v6759)
  t644 = extract<55:48>(v6759)
  t645 = extract<47:40>(v6759)
  t646 = extract<39:32>(v6759)
  t647 = extract<31:24>(v6759)
  t648 = extract<23:16>(v6759)
  t649 = extract<15:8>(v6759)
  t650 = extract<63:56>(v7166)
  t651 = extract<55:48>(v7166)
  t652 = extract<47:40>(v7166)
  t653 = extract<39:32>(v7166)
  t654 = extract<31:24>(v7166)
  t655 = extract<23:16>(v7166)
  t656 = extract<15:8>(v7166)
  t657 = extract<63:56>(v7238)
  t658 = extract<55:48>(v7238)
  t659 = extract<47:40>(v7238)
  t660 = extract<39:32>(v7238)
  t661 = extract<31:24>(v7238)
  t662 = extract<23:16>(v7238)
  t663 = extract<15:8>(v7238)
  t664 = extract<63:56>(v7258)
  t665 = extract<55:48>(v7258)
  t666 = extract<47:40>(v7258)
  t667 = extract<39:32>(v7258)
  t668 = extract<31:24>(v7258)
  t669 = extract<23:16>(v7258)
  t670 = extract<15:8>(v7258)
  t671 = extract<31:0>(v7221)
  t672 = (v7276 & 0x3fffffff)
  t673 = extract<31:0>((v7289 + v7221))
  t674 = (v7291 & 0x3fffffff)
  t675 = extract<31:0>(v7311)
  t676 = (v7318 & 0x3fffffff)
  t677 = (v7281 - v7294)
  t678 = (extract<31:0>(v7304) + extract<31:0>(v7346))
  t679 = (extract<31:0>(v7311) + v7348)
  t680 = (0x3fffffff & v7357)
  t681 = (v7321 - v7366)
  t682 = (v7348 & 0x3fffffff)
  t683 = (((extract<7:0>(v6945) + (((~(v6963) & ~(v6967)) == 1) ? 0x1 : 0x0)) & 0xc) >> 0x2)
  t684 = zext<?>(v7421)
  t685 = (extract<31:0>(v7425) * v7422)
  t686 = (extract<31:0>(v7130) * extract<31:0>(v7144))
  t687 = (extract<31:0>(v7439) * extract<31:0>(v7114))
  t688 = (v7446 + v7427)
  t689 = (v7451 + v7432)
  t690 = (extract<31:0>(v7469) + v7460)
  t691 = (extract<31:0>(v7485) + v7476)
  t692 = (v7166 - v7533)
  t693 = (extract<31:0>(v7543) + v7492)
  t694 = (v7533 - v7515)
  t695 = (extract<31:0>(v7569) + v7545)
  t696 = (((extract<7:0>(v7519) + extract<7:0>(v7388)) + (extract<7:0>(v7571) << 0x2)) + (((((~(v7340) & ~(v7344)) == 1) ? 0x1 : 0x0) & ((v7410 == 1) ? 0x1 : 0x0)) | (((~(v7397) & ~(v7401)) == 1) ? 0x1 : 0x0)))
  t697 = zext<?>(v7620)
  t698 = extract<63:56>(v7691)
  t699 = extract<55:48>(v7691)
  t700 = extract<47:40>(v7691)
  t701 = extract<39:32>(v7691)
  t702 = extract<31:24>(v7691)
  t703 = extract<23:16>(v7691)
  t704 = extract<15:8>(v7691)
  t705 = extract<63:56>(v8094)
  t706 = extract<55:48>(v8094)
  t707 = extract<47:40>(v8094)
  t708 = extract<39:32>(v8094)
  t709 = extract<31:24>(v8094)
  t710 = extract<23:16>(v8094)
  t711 = extract<15:8>(v8094)
  t712 = extract<63:56>(v8107)
  t713 = extract<55:48>(v8107)
  t714 = extract<47:40>(v8107)
  t715 = extract<39:32>(v8107)
  t716 = extract<31:24>(v8107)
  t717 = extract<23:16>(v8107)
  t718 = extract<15:8>(v8107)
  t719 = extract<63:56>(v8120)
  t720 = extract<55:48>(v8120)
  t721 = extract<47:40>(v8120)
  t722 = extract<39:32>(v8120)
  t723 = extract<31:24>(v8120)
  t724 = extract<23:16>(v8120)
  t725 = extract<15:8>(v8120)
  t726 = extract<63:56>(v8133)
  t727 = extract<55:48>(v8133)
  t728 = extract<47:40>(v8133)
  t729 = extract<39:32>(v8133)
  t730 = extract<31:24>(v8133)
  t731 = extract<23:16>(v8133)
  t732 = extract<15:8>(v8133)
  t733 = extract<63:56>(v8159)
  t734 = extract<55:48>(v8159)
  t735 = extract<47:40>(v8159)
  t736 = extract<39:32>(v8159)
  t737 = extract<31:24>(v8159)
  t738 = extract<23:16>(v8159)
  t739 = extract<15:8>(v8159)
  t740 = extract<63:56>(v8172)
  t741 = extract<55:48>(v8172)
  t742 = extract<47:40>(v8172)
  t743 = extract<39:32>(v8172)
  t744 = extract<31:24>(v8172)
  t745 = extract<23:16>(v8172)
  t746 = extract<15:8>(v8172)
  t747 = extract<63:56>(v8185)
  t748 = extract<55:48>(v8185)
  t749 = extract<47:40>(v8185)
  t750 = extract<39:32>(v8185)
  t751 = extract<31:24>(v8185)
  t752 = extract<23:16>(v8185)
  t753 = extract<15:8>(v8185)
  t754 = extract<63:56>(v8198)
  t755 = extract<55:48>(v8198)
  t756 = extract<47:40>(v8198)
  t757 = extract<39:32>(v8198)
  t758 = extract<31:24>(v8198)
  t759 = extract<23:16>(v8198)
  t760 = extract<15:8>(v8198)
  t761 = extract<63:56>(v8351)
  t762 = extract<55:48>(v8351)
  t763 = extract<47:40>(v8351)
  t764 = extract<39:32>(v8351)
  t765 = extract<31:24>(v8351)
  t766 = extract<23:16>(v8351)
  t767 = extract<15:8>(v8351)
  t768 = extract<63:56>(v8370)
  t769 = extract<55:48>(v8370)
  t770 = extract<47:40>(v8370)
  t771 = extract<39:32>(v8370)
  t772 = extract<31:24>(v8370)
  t773 = extract<23:16>(v8370)
  t774 = extract<15:8>(v8370)
  t775 = extract<63:56>(v8443)
  t776 = extract<55:48>(v8443)
  t777 = extract<47:40>(v8443)
  t778 = extract<39:32>(v8443)
  t779 = extract<31:24>(v8443)
  t780 = extract<23:16>(v8443)
  t781 = extract<15:8>(v8443)
  t782 = extract<7:0>(v8710)
  t783 = (0x2 * extract<7:0>(v8710))
  t784 = (0x3 * extract<7:0>(v8710))
  t785 = (0x4 * extract<7:0>(v8710))
  t786 = (0x5 * extract<7:0>(v8710))
  t787 = (0x6 * extract<7:0>(v8710))
  t788 = (0x7 * extract<7:0>(v8710))
  t789 = (0x8 * extract<7:0>(v8710))
  t790 = (0x9 * extract<7:0>(v8710))
  t791 = (0xa * extract<7:0>(v8710))
  t792 = (0xb * extract<7:0>(v8710))
  t793 = (0xc * extract<7:0>(v8710))
  t794 = (0xd * extract<7:0>(v8710))
  t795 = (0xe * extract<7:0>(v8710))
  t796 = (0xf * extract<7:0>(v8710))
  t797 = (0x10 * extract<7:0>(v8710))
  t798 = (0x11 * extract<7:0>(v8710))
  t799 = (0x12 * extract<7:0>(v8710))
  t800 = (0x13 * extract<7:0>(v8710))
  t801 = (0x14 * extract<7:0>(v8710))
  t802 = (0x15 * extract<7:0>(v8710))
  t803 = (0x16 * extract<7:0>(v8710))
  t804 = (0x17 * extract<7:0>(v8710))
  t805 = (0x18 * extract<7:0>(v8710))
  t806 = (0x19 * extract<7:0>(v8710))
  t807 = (0x1a * extract<7:0>(v8710))
  t808 = (0x1b * extract<7:0>(v8710))
  t809 = (0x1c * extract<7:0>(v8710))
  t810 = (0x1d * extract<7:0>(v8710))
  t811 = (0x1e * extract<7:0>(v8710))
  t812 = (0x1f * extract<7:0>(v8710))
  t813 = (0x20 * extract<7:0>(v8710))
  t814 = (0x21 * extract<7:0>(v8710))
  t815 = (0x22 * extract<7:0>(v8710))
  t816 = (0x23 * extract<7:0>(v8710))
  t817 = (0x24 * extract<7:0>(v8710))
  t818 = (0x25 * extract<7:0>(v8710))
  t819 = (0x26 * extract<7:0>(v8710))
  t820 = (0x27 * extract<7:0>(v8710))
  t821 = (0x28 * extract<7:0>(v8710))
  t822 = (0x29 * extract<7:0>(v8710))
  t823 = (0x2a * extract<7:0>(v8710))
  t824 = (0x2b * extract<7:0>(v8710))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181200120: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180fa2bbc: mov rbp, rsp
    rbp = v2770;

    // 0x180fa2bc6: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180fa2bcb: mov rax, r12
    rax = v2673;

    // 0x180fa2bce: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180fa2bd6: mov r13, rax
    r13 = v2794;

    // 0x180fa2bff: mov r8, rcx
    r8 = v2831;

    // 0x180fa2c09: mov rax, rcx
    rax = v2835;

    // 0x180fa2c0c: mov r9, rcx
    r9 = v2835;

    // 0x180fa2c12: mov rdi, rax
    rdi = v2841;

    // 0x180fa2c22: mov ecx, r11d
    rcx = t1;

    // 0x180fa2c25: and ecx, r10d
    rcx = t2;

    // 0x180fa2c28: lea eax, [r11 + 8]
    rax = t3;

    // 0x180fa2c2c: and eax, r10d
    rax = t4;

    // 0x180fa2c2f: mov rdx, r11
    rdx = v2792;

    // 0x180fa2c32: shr rdx, 0x1e
    rdx = t5;

    // 0x180fa2c36: mov esi, edx
    rsi = t6;

    // 0x180fa2c38: and esi, r10d
    rsi = t7;

    // 0x180fa2c3d: adc edx, 0
    rdx = t8;

    // 0x180fa2c40: mov ecx, edx
    rcx = t8;

    // 0x180fa2c42: and ecx, r10d
    rcx = t9;

    // 0x180fa2c45: shl rdx, 0x1e
    rdx = t10;

    // 0x180fa2c49: or rax, rdx
    rax = t11;

    // 0x180fa2c4c: mov rdx, r11
    rdx = v2792;

    // 0x180fa2c4f: shr rdx, 0x3c
    rdx = t12;

    // 0x180fa2c55: adc dl, 0
    rdx = t13;

    // 0x180fa2c58: movzx ecx, dl
    rcx = t14;

    // 0x180fa2c5b: shl rcx, 0x3c
    rcx = t15;

    // 0x180fa2c69: and rax, rdx
    rax = t16;

    // 0x180fa2c6c: sub rax, r9
    rax = t17;

    // 0x180fa2c6f: add rax, rcx
    rax = t18;

    // 0x180fa2c72: imul rax, r8
    rax = v3000;

    // 0x180fa2c76: mov r14, r8
    r14 = v2833;

    // 0x180fa2ca0: lea rsi, [rax + r9]
    rsi = t19;

    // 0x180fa2ca4: mov rcx, rdi
    rcx = v2849;

    // 0x180fa2ca7: sub rcx, rax
    rcx = t20;

    // 0x180fa2caa: lea rax, [rcx + r11]
    rax = t21;

    // 0x180fa2cb2: add rsi, rax
    rsi = v3058;

    // 0x180fa2ccc: mov r15, rsi
    r15 = v3112;

    // 0x180fa2cd3: mov rbx, r11
    rbx = v2792;

    // 0x180fa2cd6: shr rbx, 0x21
    rbx = t22;

    // 0x180fa2cda: lea rdx, [r11 + 8]
    rdx = t23;

    // 0x180fa2cde: mov r8, r11
    r8 = v2792;

    // 0x180fa2ceb: and rdx, rsi
    rdx = t24;

    // 0x180fa2cf2: adc ebx, 0
    rbx = t25;

    // 0x180fa2cf5: shl rbx, 0x21
    rbx = t26;

    // 0x180fa2cf9: add rbx, rdx
    rbx = t27;

    // 0x180fa2cfc: add rbx, rcx
    rbx = t28;

    // 0x180fa2cff: sub rbx, rax
    rbx = v3181;

    // 0x180fa2d02: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x180fa2d1a: mov rdx, rcx
    rdx = v3197;

    // 0x180fa2d1d: mov r9, rcx
    r9 = v3197;

    // 0x180fa2d20: xor rdx, rax
    rdx = t29;

    // 0x180fa2d23: imul rdx, rax
    rdx = t30;

    // 0x180fa2d27: mov rcx, rdx
    rcx = v3223;

    // 0x180fa2d2a: shr rcx, 0x3c
    rcx = t31;

    // 0x180fa2d2e: mov r10, rdx
    r10 = v3223;

    // 0x180fa2d31: shr r10, 0x20
    r10 = t32;

    // 0x180fa2d35: shr r10, cl
    r10 = t33;

    // 0x180fa2d42: mov rdi, r9
    rdi = v3214;

    // 0x180fa2d45: xor rdi, rsi
    rdi = t34;

    // 0x180fa2d48: imul rdi, rsi
    rdi = t35;

    // 0x180fa2d4c: mov rcx, rdi
    rcx = v3263;

    // 0x180fa2d4f: shr rcx, 0x3c
    rcx = t36;

    // 0x180fa2d53: mov r11, rdi
    r11 = v3263;

    // 0x180fa2d56: shr r11, 0x20
    r11 = t37;

    // 0x180fa2d5a: shr r11, cl
    r11 = t38;

    // 0x180fa2d5d: xor r10, rdx
    r10 = t39;

    // 0x180fa2d60: imul r10, rax
    r10 = t40;

    // 0x180fa2d64: xor r11, rdi
    r11 = t41;

    // 0x180fa2d67: imul r11, rsi
    r11 = t42;

    // 0x180fa2d6b: xor r11, r10
    r11 = t43;

    // 0x180fa2d78: xor rdx, r11
    rdx = t44;

    // 0x180fa2d89: mov rsi, r9
    rsi = v3214;

    // 0x180fa2d8c: xor rsi, rax
    rsi = t45;

    // 0x180fa2d8f: imul rsi, rax
    rsi = t46;

    // 0x180fa2d93: mov rcx, rsi
    rcx = v3352;

    // 0x180fa2d96: shr rcx, 0x3c
    rcx = t47;

    // 0x180fa2d9a: mov rdi, rsi
    rdi = v3352;

    // 0x180fa2d9d: shr rdi, 0x20
    rdi = t48;

    // 0x180fa2da1: shr rdi, cl
    rdi = t49;

    // 0x180fa2da4: xor rdi, rsi
    rdi = t50;

    // 0x180fa2da7: imul rdi, rax
    rdi = t51;

    // 0x180fa2db2: xor rdi, r10
    rdi = t52;

    // 0x180fa2dbf: xor rcx, rdi
    rcx = t53;

    // 0x180fa2dc8: or rcx, rdx
    rcx = t54;

    // 0x180fa2dcb: sete al
    rax = t55;

    // 0x180fa2dd8: mov rsi, r9
    rsi = v3214;

    // 0x180fa2ddb: xor rsi, rdx
    rsi = t56;

    // 0x180fa2dde: imul rsi, rdx
    rsi = t57;

    // 0x180fa2de2: mov rcx, rsi
    rcx = v3450;

    // 0x180fa2de5: shr rcx, 0x3c
    rcx = t58;

    // 0x180fa2de9: mov rdi, rsi
    rdi = v3450;

    // 0x180fa2dec: shr rdi, 0x20
    rdi = t59;

    // 0x180fa2df0: shr rdi, cl
    rdi = t60;

    // 0x180fa2df3: xor rdi, rsi
    rdi = t61;

    // 0x180fa2df6: imul rdi, rdx
    rdi = t62;

    // 0x180fa2dfa: xor rdi, r10
    rdi = t63;

    // 0x180fa2e0c: sete dl
    rdx = t64;

    // 0x180fa2e0f: mov rdi, rdx
    rdi = v3514;

    // 0x180fa2e1c: mov rsi, r8
    rsi = v3138;

    // 0x180fa2e1f: xor rsi, rdx
    rsi = t65;

    // 0x180fa2e22: imul rsi, rdx
    rsi = t66;

    // 0x180fa2e26: mov rcx, rsi
    rcx = v3529;

    // 0x180fa2e29: shr rcx, 0x3c
    rcx = t67;

    // 0x180fa2e2d: mov r9, rsi
    r9 = v3529;

    // 0x180fa2e30: shr r9, 0x20
    r9 = t68;

    // 0x180fa2e34: shr r9, cl
    r9 = t69;

    // 0x180fa2e37: and edi, eax
    rdi = t70;

    // 0x180fa2e40: xor r9, rsi
    r9 = t71;

    // 0x180fa2e43: imul r9, rdx
    r9 = t72;

    // 0x180fa2e51: mov rsi, r8
    rsi = v3138;

    // 0x180fa2e54: xor rsi, rdx
    rsi = t73;

    // 0x180fa2e57: imul rsi, rdx
    rsi = t74;

    // 0x180fa2e5b: mov rcx, rsi
    rcx = v3599;

    // 0x180fa2e5e: shr rcx, 0x3c
    rcx = t75;

    // 0x180fa2e62: mov rax, rsi
    rax = v3599;

    // 0x180fa2e65: shr rax, 0x20
    rax = t76;

    // 0x180fa2e69: shr rax, cl
    rax = t77;

    // 0x180fa2e6c: xor rax, rsi
    rax = t78;

    // 0x180fa2e6f: imul rax, rdx
    rax = t79;

    // 0x180fa2e73: xor rax, r9
    rax = t80;

    // 0x180fa2e80: mov rsi, r8
    rsi = v3138;

    // 0x180fa2e87: xor rsi, rdx
    rsi = t81;

    // 0x180fa2e8a: imul rsi, rdx
    rsi = t82;

    // 0x180fa2e8e: mov rcx, rsi
    rcx = v3668;

    // 0x180fa2e91: shr rcx, 0x3c
    rcx = t83;

    // 0x180fa2e95: mov r11, rsi
    r11 = v3668;

    // 0x180fa2e98: shr r11, 0x20
    r11 = t84;

    // 0x180fa2e9c: shr r11, cl
    r11 = t85;

    // 0x180fa2ea9: xor rcx, rax
    rcx = t86;

    // 0x180fa2eac: xor r11, rsi
    r11 = t87;

    // 0x180fa2eaf: imul r11, rdx
    r11 = t88;

    // 0x180fa2eb3: xor r11, r9
    r11 = t89;

    // 0x180fa2ec4: xor rax, r11
    rax = t90;

    // 0x180fa2ec7: or rax, rcx
    rax = t91;

    // 0x180fa2ed4: mov rsi, r8
    rsi = v3138;

    // 0x180fa2ed7: xor rsi, rdx
    rsi = t92;

    // 0x180fa2eda: imul rsi, rdx
    rsi = t93;

    // 0x180fa2ede: mov rcx, rsi
    rcx = v3762;

    // 0x180fa2ee1: shr rcx, 0x3c
    rcx = t94;

    // 0x180fa2ee5: mov r11, rsi
    r11 = v3762;

    // 0x180fa2ee8: shr r11, 0x20
    r11 = t95;

    // 0x180fa2eec: shr r11, cl
    r11 = t96;

    // 0x180fa2eef: xor r11, rsi
    r11 = t97;

    // 0x180fa2ef2: imul r11, rdx
    r11 = t98;

    // 0x180fa2ef6: xor r11, r9
    r11 = t99;

    // 0x180fa2f03: xor rcx, r11
    rcx = t100;

    // 0x180fa2f09: mov r8, r14
    r8 = v3012;

    // 0x180fa2f1f: or rcx, rax
    rcx = t101;

    // 0x180fa2f22: sete dl
    rdx = t102;

    // 0x180fa2f25: mov r10, rdx
    r10 = v3865;

    // 0x180fa2f2f: mov r15, qword ptr [r13 + 0x170]
    r15 = v2411;

    // 0x180fa2f40: mov rsi, r15
    rsi = v3873;

    // 0x180fa2f43: xor rsi, rdx
    rsi = v3875;

    // 0x180fa2f4a: mov rcx, rsi
    rcx = v3886;

    // 0x180fa2f51: mov rax, rsi
    rax = v3886;

    // 0x180fa2f68: mov r11, r15
    r11 = v3873;

    // 0x180fa2f6b: xor r11, rsi
    r11 = v3922;

    // 0x180fa2f72: mov rcx, r11
    rcx = v3933;

    // 0x180fa2f79: mov r13, r11
    r13 = v3933;

    // 0x180fa2f80: shr r13, cl
    r13 = v3948;

    // 0x180fa2f9b: mov rsi, r15
    rsi = v3873;

    // 0x180fa2fa5: xor rsi, rdx
    rsi = v3984;

    // 0x180fa2fac: mov rcx, rsi
    rcx = v4006;

    // 0x180fa2fb3: mov r14, rsi
    r14 = v4006;

    // 0x180fa2fba: shr r14, cl
    r14 = v4021;

    // 0x180fa2fe5: and r10d, r8d
    r10 = t103;

    // 0x180fa2ffe: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3045;

    // 0x180fa3005: mov rax, rcx
    rax = v4037;

    // 0x180fa300b: sete r10b
    r10 = t104;

    // 0x180fa3019: xor r15, rax
    r15 = v4147;

    // 0x180fa3020: mov rcx, r15
    rcx = v4156;

    // 0x180fa3027: mov r12, r15
    r12 = v4156;

    // 0x180fa3038: and r10b, dl
    r10 = t104;

    // 0x180fa3052: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2798;

    // 0x180fa3059: mov rcx, qword ptr [rcx + 0xa0]
    rcx = v2055;

    // 0x180fa306a: mov r15, rcx
    r15 = v4230;

    // 0x180fa306d: mov rdi, rcx
    rdi = v4230;

    // 0x180fa3070: xor r15, r12
    r15 = t105;

    // 0x180fa3073: imul r15, r12
    r15 = t106;

    // 0x180fa3077: mov rcx, r15
    rcx = v4245;

    // 0x180fa307a: shr rcx, 0x3c
    rcx = t107;

    // 0x180fa307e: mov rdx, r15
    rdx = v4245;

    // 0x180fa3081: shr rdx, 0x20
    rdx = t108;

    // 0x180fa3085: shr rdx, cl
    rdx = t109;

    // 0x180fa3096: xor rdx, r15
    rdx = t110;

    // 0x180fa3099: imul rdx, r12
    rdx = t111;

    // 0x180fa30a7: mov r12, rdi
    r12 = v4236;

    // 0x180fa30aa: xor r12, r15
    r12 = t112;

    // 0x180fa30ad: imul r12, r15
    r12 = t113;

    // 0x180fa30b1: mov rcx, r12
    rcx = v4316;

    // 0x180fa30b4: shr rcx, 0x3c
    rcx = t114;

    // 0x180fa30b8: mov r11, r12
    r11 = v4316;

    // 0x180fa30bb: shr r11, 0x20
    r11 = t115;

    // 0x180fa30bf: shr r11, cl
    r11 = t116;

    // 0x180fa30c2: xor r11, r12
    r11 = t117;

    // 0x180fa30c5: imul r11, r15
    r11 = t118;

    // 0x180fa30c9: xor rdx, r11
    rdx = t119;

    // 0x180fa30d6: mov rax, rdi
    rax = v4236;

    // 0x180fa30dd: xor rax, r15
    rax = t120;

    // 0x180fa30e0: imul rax, r15
    rax = t121;

    // 0x180fa30e4: mov rcx, rax
    rcx = v4385;

    // 0x180fa30e7: shr rcx, 0x3c
    rcx = t122;

    // 0x180fa30eb: mov r12, rax
    r12 = v4385;

    // 0x180fa30ee: shr r12, 0x20
    r12 = t123;

    // 0x180fa30f2: shr r12, cl
    r12 = t124;

    // 0x180fa30ff: xor rcx, rdx
    rcx = t125;

    // 0x180fa3102: xor r12, rax
    r12 = t126;

    // 0x180fa3105: imul r12, r15
    r12 = t127;

    // 0x180fa3109: xor r12, r11
    r12 = t128;

    // 0x180fa3116: xor r15, r12
    r15 = t129;

    // 0x180fa3119: or r15, rcx
    r15 = t130;

    // 0x180fa3126: mov rdx, rdi
    rdx = v4236;

    // 0x180fa3129: xor rdx, rax
    rdx = t131;

    // 0x180fa312c: imul rdx, rax
    rdx = t132;

    // 0x180fa3130: mov rcx, rdx
    rcx = v4468;

    // 0x180fa3133: shr rcx, 0x3c
    rcx = t133;

    // 0x180fa3137: mov r12, rdx
    r12 = v4468;

    // 0x180fa313a: shr r12, 0x20
    r12 = t134;

    // 0x180fa313e: shr r12, cl
    r12 = t135;

    // 0x180fa3141: xor r12, rdx
    r12 = t136;

    // 0x180fa3144: imul r12, rax
    r12 = t137;

    // 0x180fa3148: xor r12, r11
    r12 = t138;

    // 0x180fa3155: xor rax, r12
    rax = t139;

    // 0x180fa3158: mov rdx, qword ptr [rbp - 8]
    rdx = v3112;

    // 0x180fa3161: or rax, r15
    rax = t140;

    // 0x180fa3169: sete al
    rax = t141;

    // 0x180fa3179: or r8, rdi
    r8 = v4553;

    // 0x180fa3186: or r8, rcx
    r8 = v4584;

    // 0x180fa318d: mov rdx, rcx
    rdx = v4584;

    // 0x180fa3197: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3833;

    // 0x180fa319e: mov rdi, r12
    rdi = v4617;

    // 0x180fa31a1: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3559;

    // 0x180fa31a8: or rdi, r14
    rdi = t142;

    // 0x180fa31ab: mov rcx, rax
    rcx = v4546;

    // 0x180fa31b5: or rdi, rax
    rdi = v4623;

    // 0x180fa31b8: or rdi, qword ptr [rbp - 0xb8]
    rdi = t143;

    // 0x180fa31bf: or rdi, r8
    rdi = v4650;

    // 0x180fa31d3: imul rax, rdi
    rax = t144;

    // 0x180fa31e1: add rdi, rax
    rdi = t145;

    // 0x180fa31e7: mov al, byte ptr [rbp - 0x18]
    rax = t146;

    // 0x180fa31ee: or al, r9b
    rax = t147;

    // 0x180fa31f1: mov r8, rcx
    r8 = v4630;

    // 0x180fa31f4: or r8, rdx
    r8 = v4604;

    // 0x180fa31fe: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2798;

    // 0x180fa3205: imul rdi, qword ptr [r10 + 0xf8]
    rdi = t148;

    // 0x180fa322c: or rcx, r8
    rcx = v4773;

    // 0x180fa3239: imul rdx, rcx
    rdx = v4787;

    // 0x180fa324a: imul rsi, qword ptr [r10 + 0x178]
    rsi = v2057;

    // 0x180fa3263: imul rdx, r14
    rdx = t149;

    // 0x180fa3267: mov r9, r14
    r9 = v4621;

    // 0x180fa326a: add rdx, qword ptr [r10 + 0x50]
    rdx = t150;

    // 0x180fa3275: mov rdx, qword ptr [r10]
    rdx = v2710;

    // 0x180fa327c: mov rax, qword ptr [r10 + 0x38]
    rax = v2050;

    // 0x180fa3287: mov rax, qword ptr [r10 + 0x78]
    rax = v2048;

    // 0x180fa328f: mov rax, qword ptr [r10 + 0x80]
    rax = v2049;

    // 0x180fa329a: mov rax, qword ptr [r10 + 0xc0]
    rax = v2398;

    // 0x180fa32a5: mov rax, qword ptr [r10 + 0xf0]
    rax = v2247;

    // 0x180fa32b0: mov rax, qword ptr [r10 + 0x120]
    rax = v2058;

    // 0x180fa32bb: mov rcx, qword ptr [r10 + 0x138]
    rcx = v2053;

    // 0x180fa32c9: mov rax, qword ptr [rbp - 0x78]
    rax = v3076;

    // 0x180fa32e3: mov rsi, rcx
    rsi = v4951;

    // 0x180fa32fb: or rsi, rdi
    rsi = v4968;

    // 0x180fa3300: mov rdi, rcx
    rdi = v4951;

    // 0x180fa332d: add rsi, rdx
    rsi = v5077;

    // 0x180fa3330: imul rsi, qword ptr [rbp - 0x110]
    rsi = v5085;

    // 0x180fa3343: mov rdx, rcx
    rdx = v4951;

    // 0x180fa3356: mov r14, rdx
    r14 = v5140;

    // 0x180fa335d: or r14, r8
    r14 = v5107;

    // 0x180fa3360: mov r8, rcx
    r8 = v4951;

    // 0x180fa338b: add r14, rdx
    r14 = v5208;

    // 0x180fa338e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2841;

    // 0x180fa33a0: add rdx, rcx
    rdx = v5225;

    // 0x180fa33a3: add rax, r14
    rax = v5097;

    // 0x180fa33a6: sub rdx, r14
    rdx = v5245;

    // 0x180fa33ae: mov r8, rdx
    r8 = v5269;

    // 0x180fa33bb: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3214;

    // 0x180fa33bf: xor rsi, rdx
    rsi = t151;

    // 0x180fa33c2: imul rsi, rdx
    rsi = t152;

    // 0x180fa33c6: mov rcx, rsi
    rcx = v5286;

    // 0x180fa33c9: shr rcx, 0x3c
    rcx = t153;

    // 0x180fa33cd: mov rdi, rsi
    rdi = v5286;

    // 0x180fa33d0: shr rdi, 0x20
    rdi = t154;

    // 0x180fa33d4: shr rdi, cl
    rdi = t155;

    // 0x180fa33df: xor rdi, rsi
    rdi = t156;

    // 0x180fa33e2: imul rdi, rdx
    rdi = t157;

    // 0x180fa33e6: xor rdi, qword ptr [rbp - 0x98]
    rdi = t158;

    // 0x180fa33fb: mov rax, qword ptr [rbp - 0x70]
    rax = v3138;

    // 0x180fa33ff: xor rax, rdx
    rax = t159;

    // 0x180fa3402: imul rax, rdx
    rax = t160;

    // 0x180fa3406: mov rcx, rax
    rcx = v5368;

    // 0x180fa3409: shr rcx, 0x3c
    rcx = t161;

    // 0x180fa340d: mov rsi, rax
    rsi = v5368;

    // 0x180fa3410: shr rsi, 0x20
    rsi = t162;

    // 0x180fa3414: shr rsi, cl
    rsi = t163;

    // 0x180fa3417: xor rsi, rax
    rsi = t164;

    // 0x180fa341a: imul rsi, rdx
    rsi = t165;

    // 0x180fa341e: xor rsi, qword ptr [rbp - 0x68]
    rsi = t166;

    // 0x180fa3433: add rcx, rdi
    rcx = t167;

    // 0x180fa3436: imul rcx, r9
    rcx = t168;

    // 0x180fa3444: sub rdx, rcx
    rdx = t169;

    // 0x180fa3447: imul rdx, r12
    rdx = v5442;

    // 0x180fa344b: add rdx, rcx
    rdx = t170;

    // 0x180fa344e: mov rcx, rsi
    rcx = v5408;

    // 0x180fa3451: sub rcx, rdx
    rcx = t171;

    // 0x180fa345e: add rsi, rcx
    rsi = t172;

    // 0x180fa3461: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4083;

    // 0x180fa3468: imul rsi, r14
    rsi = t173;

    // 0x180fa346c: add rsi, rdx
    rsi = t174;

    // 0x180fa3479: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3873;

    // 0x180fa3480: xor rdi, rdx
    rdi = v5496;

    // 0x180fa3487: mov rcx, rdi
    rcx = v5507;

    // 0x180fa348e: mov r8, rdi
    r8 = v5507;

    // 0x180fa34ac: sub rdi, rsi
    rdi = t175;

    // 0x180fa34b7: sub r8, rsi
    r8 = t176;

    // 0x180fa34ba: sub r8, rdi
    r8 = v5568;

    // 0x180fa34c7: mov r10, qword ptr [rbp - 0x30]
    r10 = v4236;

    // 0x180fa34cb: mov rbx, r10
    rbx = v5586;

    // 0x180fa34ce: xor rbx, rdx
    rbx = t177;

    // 0x180fa34d1: imul rbx, rdx
    rbx = t178;

    // 0x180fa34d5: mov rcx, rbx
    rcx = v5597;

    // 0x180fa34d8: shr rcx, 0x3c
    rcx = t179;

    // 0x180fa34dc: mov r9, rbx
    r9 = v5597;

    // 0x180fa34df: shr r9, 0x20
    r9 = t180;

    // 0x180fa34e3: shr r9, cl
    r9 = t181;

    // 0x180fa34f0: add rcx, r8
    rcx = t182;

    // 0x180fa34f3: xor r9, rbx
    r9 = t183;

    // 0x180fa34f6: imul r9, rdx
    r9 = t184;

    // 0x180fa34fa: xor r9, r11
    r9 = t185;

    // 0x180fa34fd: mov rax, qword ptr [rbp - 0xc8]
    rax = v4276;

    // 0x180fa350c: add rdx, rsi
    rdx = v5488;

    // 0x180fa350f: sub r9, rsi
    r9 = t186;

    // 0x180fa3512: sub r9, rdi
    r9 = v5670;

    // 0x180fa3515: sub r9, rcx
    r9 = v5678;

    // 0x180fa3522: sub rcx, rdx
    rcx = t187;

    // 0x180fa352d: sub r9, rcx
    r9 = v5686;

    // 0x180fa353a: add rsi, r9
    rsi = t188;

    // 0x180fa353d: add rdx, qword ptr [rbp - 0x50]
    rdx = t189;

    // 0x180fa3541: add rdx, rcx
    rdx = v5726;

    // 0x180fa354e: add rcx, rdx
    rcx = t190;

    // 0x180fa3551: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4546;

    // 0x180fa355c: add rcx, rsi
    rcx = v5744;

    // 0x180fa3574: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4858;

    // 0x180fa357b: sub rcx, rdx
    rcx = t191;

    // 0x180fa3588: add rsi, rcx
    rsi = t192;

    // 0x180fa358b: mov cl, byte ptr [rbp - 0xa0]
    rcx = t193;

    // 0x180fa3591: mov r8b, byte ptr [rbp - 0x18]
    r8 = t194;

    // 0x180fa3595: or r8b, cl
    r8 = t194;

    // 0x180fa3598: mov bl, byte ptr [rbp - 0x90]
    rbx = t195;

    // 0x180fa359e: or bl, cl
    rbx = t195;

    // 0x180fa35a7: and cl, bl
    rcx = t196;

    // 0x180fa35a9: movzx ecx, cl
    rcx = t197;

    // 0x180fa35ac: and r15d, ecx
    r15 = t198;

    // 0x180fa35af: or rcx, rdi
    rcx = v5839;

    // 0x180fa35b2: or rcx, qword ptr [rbp - 0x20]
    rcx = v5849;

    // 0x180fa35c7: imul rsi, rcx
    rsi = t199;

    // 0x180fa35cb: add rdi, rsi
    rdi = t200;

    // 0x180fa35d5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4871;

    // 0x180fa35d9: sub rdx, r10
    rdx = t201;

    // 0x180fa35dc: or r15d, eax
    r15 = t198;

    // 0x180fa35df: imul r15, rdx
    r15 = t202;

    // 0x180fa35f9: mov rdx, rax
    rdx = v5944;

    // 0x180fa3628: mov rdx, rax
    rdx = v5998;

    // 0x180fa362b: sub rdx, r10
    rdx = t203;

    // 0x180fa362e: sub rdx, r15
    rdx = t204;

    // 0x180fa3639: add rdx, r15
    rdx = v5924;

    // 0x180fa363c: add rdx, r10
    rdx = t205;

    // 0x180fa3646: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3214;

    // 0x180fa364a: mov rax, qword ptr [rbp - 0x60]
    rax = v4884;

    // 0x180fa364e: sub rax, rdx
    rax = t206;

    // 0x180fa3651: or r8, r14
    r8 = v5482;

    // 0x180fa3658: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4566;

    // 0x180fa365f: or rcx, r8
    rcx = v6077;

    // 0x180fa3662: imul rcx, rax
    rcx = t207;

    // 0x180fa3666: add rcx, rdx
    rcx = t208;

    // 0x180fa366e: mov r14, qword ptr [rbp - 8]
    r14 = v5315;

    // 0x180fa3672: mov r9, r14
    r9 = v6118;

    // 0x180fa3686: mov rdi, r8
    rdi = v6143;

    // 0x180fa3694: add rdi, r13
    rdi = v6156;

    // 0x180fa369e: mov rsi, rbx
    rsi = v6168;

    // 0x180fa36a5: add rsi, rdi
    rsi = v6160;

    // 0x180fa36c2: add rax, rsi
    rax = v6205;

    // 0x180fa36cf: lea r12, [rsi + rdx]
    r12 = v6215;

    // 0x180fa36d3: mov r11, r12
    r11 = v6217;

    // 0x180fa36e0: mov r15, rax
    r15 = v6207;

    // 0x180fa371b: mov r14, qword ptr [rbp - 8]
    r14 = v5315;

    // 0x180fa371f: mov r9, r14
    r9 = v6317;

    // 0x180fa3733: mov rdx, r10
    rdx = v6198;

    // 0x180fa374b: mov r9, rdx
    r9 = v6350;

    // 0x180fa3755: mov rdx, r11
    rdx = v6248;

    // 0x180fa3791: sub rax, rcx
    rax = t209;

    // 0x180fa3794: add rax, rdi
    rax = t210;

    // 0x180fa3797: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4711;

    // 0x180fa37a2: add rax, rcx
    rax = v6108;

    // 0x180fa37b3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4897;

    // 0x180fa37bf: add rax, rcx
    rax = v6566;

    // 0x180fa37d0: imul rax, qword ptr [rbp - 0x88]
    rax = t211;

    // 0x180fa37e2: add rcx, rax
    rcx = t212;

    // 0x180fa37e5: mov r8, rcx
    r8 = v6603;

    // 0x180fa37e8: mov rax, qword ptr [rbp - 0xd0]
    rax = v4936;

    // 0x180fa37ef: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4236;

    // 0x180fa37f3: sub rax, rcx
    rax = t213;

    // 0x180fa37f6: imul rax, qword ptr [rbp - 0x20]
    rax = t214;

    // 0x180fa37fb: add rax, rcx
    rax = t215;

    // 0x180fa3802: mov rcx, r14
    rcx = v6317;

    // 0x180fa3807: mov r11, qword ptr [rbp - 0x80]
    r11 = v4910;

    // 0x180fa3810: lea r15d, [r14 + r11]
    r15 = t216;

    // 0x180fa3814: mov edx, r15d
    rdx = t216;

    // 0x180fa3817: sub r15d, eax
    r15 = t216;

    // 0x180fa381a: mov rax, r14
    rax = v6317;

    // 0x180fa3821: mov rsi, r11
    rsi = v6652;

    // 0x180fa3824: shr rsi, 0x1d
    rsi = t217;

    // 0x180fa382a: mov rax, qword ptr [rbp - 0x10]
    rax = v5998;

    // 0x180fa382e: sub rax, r11
    rax = t218;

    // 0x180fa3835: add rax, r11
    rax = v6652;

    // 0x180fa383c: mov rax, qword ptr [rbp - 0x28]
    rax = v4923;

    // 0x180fa3840: imul r8, rax
    r8 = t219;

    // 0x180fa3850: and rax, rcx
    rax = t220;

    // 0x180fa3853: mov ebx, r11d
    rbx = t221;

    // 0x180fa385b: and ebx, ecx
    rbx = t222;

    // 0x180fa385d: and edx, ecx
    rdx = t223;

    // 0x180fa385f: and r15d, ecx
    r15 = t224;

    // 0x180fa3862: mov r9, r11
    r9 = v6652;

    // 0x180fa3865: shr r9, 0x1e
    r9 = t225;

    // 0x180fa3869: mov r8, r14
    r8 = v6317;

    // 0x180fa386c: mov r12, r14
    r12 = v6317;

    // 0x180fa3873: lea r14d, [r8 + r9]
    r14 = t226;

    // 0x180fa3877: and r9d, ecx
    r9 = t227;

    // 0x180fa388a: add r14d, edi
    r14 = t226;

    // 0x180fa388d: mov r10d, r14d
    r10 = t226;

    // 0x180fa3890: sub r14d, esi
    r14 = t226;

    // 0x180fa3893: sub r14d, ebx
    r14 = t226;

    // 0x180fa3896: mov ecx, r14d
    rcx = t226;

    // 0x180fa3899: shl r14, 0x1e
    r14 = t228;

    // 0x180fa389d: or r15, r14
    r15 = t229;

    // 0x180fa38a0: mov rdx, r12
    rdx = v6806;

    // 0x180fa38a7: mov r14, r11
    r14 = v6652;

    // 0x180fa38aa: shr r11, 0x3b
    r11 = t230;

    // 0x180fa38b6: and r10d, edx
    r10 = t231;

    // 0x180fa38b9: and ecx, edx
    rcx = t232;

    // 0x180fa38bb: shr r14, 0x3c
    r14 = t233;

    // 0x180fa38bf: mov rdx, r12
    rdx = v6806;

    // 0x180fa38c9: seta r9b
    r9 = t234;

    // 0x180fa38de: or dil, r9b
    rdi = t235;

    // 0x180fa38ff: add dl, r14b
    rdx = t236;

    // 0x180fa3902: add dl, dil
    rdx = t237;

    // 0x180fa3905: sub dl, bl
    rdx = t237;

    // 0x180fa3907: movzx esi, dl
    rsi = t238;

    // 0x180fa390a: shl rsi, 0x3c
    rsi = t239;

    // 0x180fa3918: and r15, rcx
    r15 = t240;

    // 0x180fa391b: or r15, rsi
    r15 = t241;

    // 0x180fa391e: mov r13, r15
    r13 = v7103;

    // 0x180fa3926: and r13, rcx
    r13 = t242;

    // 0x180fa3929: mov r10, qword ptr [rbp - 0x28]
    r10 = v4923;

    // 0x180fa392d: shr r10, 0x1f
    r10 = t243;

    // 0x180fa3931: and r10, rcx
    r10 = t244;

    // 0x180fa3934: shr r15, 0x1f
    r15 = t245;

    // 0x180fa3938: and r15, rcx
    r15 = t246;

    // 0x180fa393b: mov rsi, r13
    rsi = v7114;

    // 0x180fa393e: mov rcx, rax
    rcx = v6759;

    // 0x180fa3945: imul rsi, rax
    rsi = t247;

    // 0x180fa394d: mov r12, r13
    r12 = v7114;

    // 0x180fa3950: imul r12, r10
    r12 = t248;

    // 0x180fa3954: mov rax, r12
    rax = v7183;

    // 0x180fa3957: shl rax, 0x1f
    rax = t249;

    // 0x180fa395b: mov r11, r15
    r11 = v7144;

    // 0x180fa395e: imul r11, rcx
    r11 = t250;

    // 0x180fa3962: mov rbx, r11
    rbx = v7198;

    // 0x180fa3965: shl rbx, 0x1f
    rbx = t251;

    // 0x180fa3969: add rbx, rsi
    rbx = t252;

    // 0x180fa396c: mov rcx, rbx
    rcx = v7211;

    // 0x180fa396f: add rbx, rax
    rbx = t253;

    // 0x180fa3972: and dl, 0xc
    rdx = t254;

    // 0x180fa397f: and rcx, rax
    rcx = t255;

    // 0x180fa3986: mov rcx, rbx
    rcx = v7221;

    // 0x180fa3989: and rcx, rax
    rcx = t256;

    // 0x180fa3990: mov ecx, ebx
    rcx = t257;

    // 0x180fa3998: and ecx, r9d
    rcx = t258;

    // 0x180fa399b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4936;

    // 0x180fa39a2: lea r14d, [r8 + rbx]
    r14 = t259;

    // 0x180fa39a6: and r14d, r9d
    r14 = t260;

    // 0x180fa39a9: mov rax, r8
    rax = v7289;

    // 0x180fa39ac: shr rax, 0x1e
    rax = t261;

    // 0x180fa39b0: shr rbx, 0x1e
    rbx = t262;

    // 0x180fa39b4: mov edi, ebx
    rdi = t263;

    // 0x180fa39b6: and edi, r9d
    rdi = t264;

    // 0x180fa39c4: seta r9b
    r9 = t265;

    // 0x180fa39c8: add eax, r9d
    rax = t266;

    // 0x180fa39cb: add ebx, eax
    rbx = t267;

    // 0x180fa39cd: and esi, ebx
    rsi = t268;

    // 0x180fa39cf: shl rbx, 0x1e
    rbx = t269;

    // 0x180fa39d3: or r14, rbx
    r14 = t270;

    // 0x180fa39d6: shr r8, 0x3c
    r8 = t271;

    // 0x180fa39dc: seta sil
    rsi = t272;

    // 0x180fa39e5: sete bl
    rbx = t273;

    // 0x180fa39e8: shr dl, 2
    rdx = t274;

    // 0x180fa39eb: movzx eax, dl
    rax = t275;

    // 0x180fa39ee: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6759;

    // 0x180fa39f2: imul ecx, eax
    rcx = t276;

    // 0x180fa39f5: imul r10d, r15d
    r10 = t277;

    // 0x180fa39f9: mov rax, qword ptr [rbp - 0x28]
    rax = v4923;

    // 0x180fa39fd: shr rax, 0x3e
    rax = t278;

    // 0x180fa3a01: imul eax, r13d
    rax = t279;

    // 0x180fa3a05: add eax, ecx
    rax = t280;

    // 0x180fa3a07: add eax, r10d
    rax = t281;

    // 0x180fa3a0a: shr r12, 0x1f
    r12 = t282;

    // 0x180fa3a0e: add r12d, eax
    r12 = t283;

    // 0x180fa3a11: shr r11, 0x1f
    r11 = t284;

    // 0x180fa3a15: add r11d, r12d
    r11 = t285;

    // 0x180fa3a18: and r9b, bl
    r9 = t286;

    // 0x180fa3a1b: or r9b, sil
    r9 = t287;

    // 0x180fa3a1e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7258;

    // 0x180fa3a22: mov rax, rdi
    rax = v7515;

    // 0x180fa3a25: shr rax, 0x3c
    rax = t288;

    // 0x180fa3a2b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7238;

    // 0x180fa3a33: seta cl
    rcx = t289;

    // 0x180fa3a36: add ecx, r11d
    rcx = t290;

    // 0x180fa3a3e: seta dl
    rdx = t291;

    // 0x180fa3a41: add edx, ecx
    rdx = t292;

    // 0x180fa3a43: add al, r8b
    rax = t293;

    // 0x180fa3a46: shl dl, 2
    rdx = t294;

    // 0x180fa3a49: add al, dl
    rax = t295;

    // 0x180fa3a4b: add al, r9b
    rax = t296;

    // 0x180fa3a58: and r14, rcx
    r14 = t297;

    // 0x180fa3a5b: movzx eax, al
    rax = t298;

    // 0x180fa3a5e: shl rax, 0x3c
    rax = t299;

    // 0x180fa3a62: or r14, rax
    r14 = t300;

    // 0x180fa3a6f: mov rax, qword ptr [rbp - 8]
    rax = v5315;

    // 0x180fa3a84: mov rsi, rax
    rsi = v7649;

    // 0x180fa3a8a: mov rdi, rax
    rdi = v7660;

    // 0x180fa3a91: add rsi, rdx
    rsi = v7661;

    // 0x180fa3a94: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3873;

    // 0x180fa3a9b: sub r12, r14
    r12 = t301;

    // 0x180fa3a9e: mov rax, qword ptr [rbp - 0x18]
    rax = v6077;

    // 0x180fa3aa2: imul rax, r12
    rax = t302;

    // 0x180fa3aaa: add r14, rax
    r14 = t303;

    // 0x180fa3aad: mov r11, r14
    r11 = v7706;

    // 0x180fa3aba: mov rax, rcx
    rax = v7642;

    // 0x180fa3ac0: add rax, rdi
    rax = v7665;

    // 0x180fa3afc: mov r15, rax
    r15 = v7725;

    // 0x180fa3ba6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6277;

    // 0x180fa3baa: mov r8, qword ptr [rbp - 0x70]
    r8 = v6399;

    // 0x180fa3bb6: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2798;

    // 0x180fa3bbd: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5758;

    // 0x180fa3bc7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5888;

    // 0x180fa3bd2: mov r8, qword ptr [rbp - 0x90]
    r8 = v6046;

    // 0x180fa3bdd: mov r8, qword ptr [rbp - 0x68]
    r8 = v6545;

    // 0x180fa3be8: mov r8, qword ptr [rbp - 0x40]
    r8 = v6576;

    // 0x180fa3bf3: mov r8, qword ptr [rbp - 0x10]
    r8 = v6721;

    // 0x180fa3bfe: mov r8, qword ptr [rbp - 0x120]
    r8 = v4731;

    // 0x180fa3c0c: mov r8, qword ptr [rbp - 0x88]
    r8 = v6742;

    // 0x180fa3c1a: mov r8, qword ptr [rbp - 0x30]
    r8 = v6629;

    // 0x180fa3c46: sub rcx, r11
    rcx = t304;

    // 0x180fa3c49: add rcx, rax
    rcx = t305;

    // 0x180fa3c54: mov rax, qword ptr [rbp - 0x18]
    rax = v7691;

    // 0x180fa3c58: add rax, rcx
    rax = v8274;

    // 0x180fa3c5b: sub r12, rax
    r12 = t306;

    // 0x180fa3c6a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6248;

    // 0x180fa3c6e: sub rdx, r11
    rdx = t307;

    // 0x180fa3c71: add rdx, rdi
    rdx = t308;

    // 0x180fa3c74: lea rax, [r11 + rcx]
    rax = v7714;

    // 0x180fa3c78: sub rdx, rcx
    rdx = v8313;

    // 0x180fa3c7b: add rax, r12
    rax = v8321;

    // 0x180fa3c7e: sub rdx, r12
    rdx = v8323;

    // 0x180fa3c89: add rdx, rax
    rdx = v8331;

    // 0x180fa3c93: mov rax, qword ptr [rbp - 0x128]
    rax = v4803;

    // 0x180fa3cab: add rax, qword ptr [rbp - 0x38]
    rax = t309;

    // 0x180fa3caf: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3559;

    // 0x180fa3cb6: imul rax, rsi
    rax = t310;

    // 0x180fa3cba: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5408;

    // 0x180fa3cc1: sub rdx, rax
    rdx = t311;

    // 0x180fa3cce: add rcx, rdx
    rcx = t312;

    // 0x180fa3cd1: add rax, qword ptr [rbp - 0x50]
    rax = t313;

    // 0x180fa3cdf: add rdx, rax
    rdx = t314;

    // 0x180fa3ce2: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4083;

    // 0x180fa3ce9: imul rcx, rdi
    rcx = t315;

    // 0x180fa3ced: add rdx, rcx
    rdx = t316;

    // 0x180fa3d01: imul rcx, rsi
    rcx = t317;

    // 0x180fa3d0f: add rax, rcx
    rax = t318;

    // 0x180fa3d12: imul rax, qword ptr [rbp - 0xf0]
    rax = v8470;

    // 0x180fa3d1a: sub rcx, rax
    rcx = t319;

    // 0x180fa3d27: add rdx, rcx
    rdx = t320;

    // 0x180fa3d2a: imul rdx, rdi
    rdx = t321;

    // 0x180fa3d2e: sub rcx, rdx
    rcx = t322;

    // 0x180fa3d3b: add rsi, rcx
    rsi = t323;

    // 0x180fa3d46: sub rcx, rsi
    rcx = v8504;

    // 0x180fa3d53: add rdi, rcx
    rdi = t324;

    // 0x180fa3d5e: sub rcx, rdi
    rcx = v8526;

    // 0x180fa3d6b: add r8, rcx
    r8 = t325;

    // 0x180fa3d76: add rax, qword ptr [rbp - 0x130]
    rax = t326;

    // 0x180fa3d7d: add rax, rdx
    rax = t327;

    // 0x180fa3d80: add rax, rsi
    rax = v8578;

    // 0x180fa3d83: add rax, rdi
    rax = v8586;

    // 0x180fa3d86: add rax, r8
    rax = v8594;

    // 0x180fa3d93: add rcx, rax
    rcx = t328;

    // 0x180fa3d96: add rcx, rbx
    rcx = t329;

    // 0x180fa3d99: mov r12, r10
    r12 = v8092;

    // 0x180fa3da3: pop rbp
    rbp = v2057;

    // 0x180408a03: mov rsp, r12
    rsp = v8628;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8107;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8120;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8133;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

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
    rbx = v8159;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8172;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8185;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8198;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8351;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8370;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180408a13: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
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
    *(uint8_t*)0x7fff001fee7f = t337;
    *(uint8_t*)0x7fff001fee7e = t338;
    *(uint8_t*)0x7fff001fee7d = t339;
    *(uint8_t*)0x7fff001fee7c = t340;
    *(uint8_t*)0x7fff001fee7b = t341;
    *(uint8_t*)0x7fff001fee7a = t342;
    *(uint8_t*)0x7fff001fee79 = t343;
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
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint8_t*)0x7fff001feebf = t351;
    *(uint8_t*)0x7fff001feebe = t352;
    *(uint8_t*)0x7fff001feebd = t353;
    *(uint8_t*)0x7fff001feebc = t354;
    *(uint8_t*)0x7fff001feebb = t355;
    *(uint8_t*)0x7fff001feeba = t356;
    *(uint8_t*)0x7fff001feeb9 = t357;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t358;
    *(uint8_t*)0x7fff001feec6 = t359;
    *(uint8_t*)0x7fff001feec5 = t360;
    *(uint8_t*)0x7fff001feec4 = t361;
    *(uint8_t*)0x7fff001feec3 = t362;
    *(uint8_t*)0x7fff001feec2 = t363;
    *(uint8_t*)0x7fff001feec1 = t364;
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
    *(uint8_t*)0x7fff001feee7 = t365;
    *(uint8_t*)0x7fff001feee6 = t366;
    *(uint8_t*)0x7fff001feee5 = t367;
    *(uint8_t*)0x7fff001feee4 = t368;
    *(uint8_t*)0x7fff001feee3 = t369;
    *(uint8_t*)0x7fff001feee2 = t370;
    *(uint8_t*)0x7fff001feee1 = t371;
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
    *(uint8_t*)0x7fff001feeff = t372;
    *(uint8_t*)0x7fff001feefe = t373;
    *(uint8_t*)0x7fff001feefd = t374;
    *(uint8_t*)0x7fff001feefc = t375;
    *(uint8_t*)0x7fff001feefb = t376;
    *(uint8_t*)0x7fff001feefa = t377;
    *(uint8_t*)0x7fff001feef9 = t378;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t379;
    *(uint8_t*)0x7fff001fef0e = t380;
    *(uint8_t*)0x7fff001fef0d = t381;
    *(uint8_t*)0x7fff001fef0c = t382;
    *(uint8_t*)0x7fff001fef0b = t383;
    *(uint8_t*)0x7fff001fef0a = t384;
    *(uint8_t*)0x7fff001fef09 = t385;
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
    *(uint8_t*)0x7fff001fef37 = t386;
    *(uint8_t*)0x7fff001fef36 = t387;
    *(uint8_t*)0x7fff001fef35 = t388;
    *(uint8_t*)0x7fff001fef34 = t389;
    *(uint8_t*)0x7fff001fef33 = t390;
    *(uint8_t*)0x7fff001fef32 = t391;
    *(uint8_t*)0x7fff001fef31 = t392;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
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
    *(uint8_t*)0x7fff001fef7f = t400;
    *(uint8_t*)0x7fff001fef7e = t401;
    *(uint8_t*)0x7fff001fef7d = t402;
    *(uint8_t*)0x7fff001fef7c = t403;
    *(uint8_t*)0x7fff001fef7b = t404;
    *(uint8_t*)0x7fff001fef7a = t405;
    *(uint8_t*)0x7fff001fef79 = t406;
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
    *(uint8_t*)0x7fff001fefbf = t407;
    *(uint8_t*)0x7fff001fefbe = t408;
    *(uint8_t*)0x7fff001fefbd = t409;
    *(uint8_t*)0x7fff001fefbc = t410;
    *(uint8_t*)0x7fff001fefbb = t411;
    *(uint8_t*)0x7fff001fefba = t412;
    *(uint8_t*)0x7fff001fefb9 = t413;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ccb49: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181200131: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181200142: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180fa2bbb: push rbp
    *(uint8_t*)0x7fff001fee37 = t407;
    *(uint8_t*)0x7fff001fee36 = t408;
    *(uint8_t*)0x7fff001fee35 = t409;
    *(uint8_t*)0x7fff001fee34 = t410;
    *(uint8_t*)0x7fff001fee33 = t411;
    *(uint8_t*)0x7fff001fee32 = t412;
    *(uint8_t*)0x7fff001fee31 = t413;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180fa2be3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2518090f1c3e2c25;

    // 0x180fa2bf9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2518090f1c3e2c26;

    // 0x180fa2c15: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2841;

    // 0x180fa2c22: mov ecx, r11d
    *(bytes<0>*)<sym> = t414;

    // 0x180fa2c25: and ecx, r10d
    *(bytes<0>*)<sym> = t415;

    // 0x180fa2c28: lea eax, [r11 + 8]
    *(bytes<0>*)<sym> = t416;

    // 0x180fa2c2c: and eax, r10d
    *(bytes<0>*)<sym> = t417;

    // 0x180fa2c36: mov esi, edx
    *(bytes<0>*)<sym> = t418;

    // 0x180fa2c38: and esi, r10d
    *(bytes<0>*)<sym> = t419;

    // 0x180fa2c3b: cmp eax, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x180fa2c3d: adc edx, 0
    *(bytes<0>*)<sym> = t421;

    // 0x180fa2c42: and ecx, r10d
    *(bytes<0>*)<sym> = t422;

    // 0x180fa2c53: cmp ecx, esi
    *(bytes<0>*)<sym> = t423;

    // 0x180fa2c58: movzx ecx, dl
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x180fa2c83: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc800ba18ab655005;

    // 0x180fa2c96: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc800ba18ab655006;

    // 0x180fa2c9c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3045;

    // 0x180fa2cb5: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t426;
    *(uint8_t*)0x7fff001fedbe = t427;
    *(uint8_t*)0x7fff001fedbd = t428;
    *(uint8_t*)0x7fff001fedbc = t429;
    *(uint8_t*)0x7fff001fedbb = t430;
    *(uint8_t*)0x7fff001fedba = t431;
    *(uint8_t*)0x7fff001fedb9 = t432;
    *(uint64_t*)0x7fff001fedb8 = v3076;

    // 0x180fa2cc5: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x98393591af446328;

    // 0x180fa2ccf: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3112;

    // 0x180fa2cee: cmp rdx, 8
    *(bytes<0>*)<sym> = t433;

    // 0x180fa2cf2: adc ebx, 0
    *(bytes<0>*)<sym> = t434;

    // 0x180fa2d09: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2798;

    // 0x180fa2d85: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t435;
    *(uint8_t*)0x7fff001fedee = t436;
    *(uint8_t*)0x7fff001feded = t437;
    *(uint8_t*)0x7fff001fedec = t438;
    *(uint8_t*)0x7fff001fedeb = t439;
    *(uint8_t*)0x7fff001fedea = t440;
    *(uint8_t*)0x7fff001fede9 = t441;
    *(uint64_t*)0x7fff001fede8 = v3214;

    // 0x180fa2dab: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t442;
    *(uint8_t*)0x7fff001fed9e = t443;
    *(uint8_t*)0x7fff001fed9d = t444;
    *(uint8_t*)0x7fff001fed9c = t445;
    *(uint8_t*)0x7fff001fed9b = t446;
    *(uint8_t*)0x7fff001fed9a = t447;
    *(uint8_t*)0x7fff001fed99 = t448;
    *(uint64_t*)0x7fff001fed98 = v3299;

    // 0x180fa2e09: cmp rdi, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x180fa2e37: and edi, eax
    *(bytes<0>*)<sym> = t450;

    // 0x180fa2e39: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t451;
    *(uint8_t*)0x7fff001fed4e = t452;
    *(uint8_t*)0x7fff001fed4d = t453;
    *(uint8_t*)0x7fff001fed4c = t454;
    *(uint8_t*)0x7fff001fed4b = t455;
    *(uint8_t*)0x7fff001fed4a = t456;
    *(uint8_t*)0x7fff001fed49 = t457;
    *(uint64_t*)0x7fff001fed48 = v3559;

    // 0x180fa2e83: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t458;
    *(uint8_t*)0x7fff001fedc6 = t459;
    *(uint8_t*)0x7fff001fedc5 = t460;
    *(uint8_t*)0x7fff001fedc4 = t461;
    *(uint8_t*)0x7fff001fedc3 = t462;
    *(uint8_t*)0x7fff001fedc2 = t463;
    *(uint8_t*)0x7fff001fedc1 = t464;
    *(uint64_t*)0x7fff001fedc0 = v3138;

    // 0x180fa2eb6: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t465;
    *(uint8_t*)0x7fff001fedce = t466;
    *(uint8_t*)0x7fff001fedcd = t467;
    *(uint8_t*)0x7fff001fedcc = t468;
    *(uint8_t*)0x7fff001fedcb = t469;
    *(uint8_t*)0x7fff001fedca = t470;
    *(uint8_t*)0x7fff001fedc9 = t471;
    *(uint64_t*)0x7fff001fedc8 = v3584;

    // 0x180fa2f0c: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3012;

    // 0x180fa2f16: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3833;

    // 0x180fa2f9e: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3873;

    // 0x180fa2fca: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4037;

    // 0x180fa2fe5: and r10d, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x180fa2fe8: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t473;
    *(uint8_t*)0x7fff001fed7e = t474;
    *(uint8_t*)0x7fff001fed7d = t475;
    *(uint8_t*)0x7fff001fed7c = t476;
    *(uint8_t*)0x7fff001fed7b = t477;
    *(uint8_t*)0x7fff001fed7a = t478;
    *(uint8_t*)0x7fff001fed79 = t479;
    *(uint64_t*)0x7fff001fed78 = v4083;

    // 0x180fa2fef: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x180fa308f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4276;

    // 0x180fa30d9: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t480;
    *(uint8_t*)0x7fff001fee06 = t481;
    *(uint8_t*)0x7fff001fee05 = t482;
    *(uint8_t*)0x7fff001fee04 = t483;
    *(uint8_t*)0x7fff001fee03 = t484;
    *(uint8_t*)0x7fff001fee02 = t485;
    *(uint8_t*)0x7fff001fee01 = t486;
    *(uint64_t*)0x7fff001fee00 = v4236;

    // 0x180fa3172: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4553;

    // 0x180fa317c: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4566;

    // 0x180fa3189: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4586;

    // 0x180fa3190: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4584;

    // 0x180fa31ae: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4546;

    // 0x180fa31c2: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t487;
    *(uint8_t*)0x7fff001fedae = t488;
    *(uint8_t*)0x7fff001fedad = t489;
    *(uint8_t*)0x7fff001fedac = t490;
    *(uint8_t*)0x7fff001fedab = t491;
    *(uint8_t*)0x7fff001fedaa = t492;
    *(uint8_t*)0x7fff001feda9 = t493;
    *(uint64_t*)0x7fff001feda8 = v4657;

    // 0x180fa31f7: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4711;

    // 0x180fa320d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t494;
    *(uint8_t*)0x7fff001fed16 = t495;
    *(uint8_t*)0x7fff001fed15 = t496;
    *(uint8_t*)0x7fff001fed14 = t497;
    *(uint8_t*)0x7fff001fed13 = t498;
    *(uint8_t*)0x7fff001fed12 = t499;
    *(uint8_t*)0x7fff001fed11 = t500;
    *(uint64_t*)0x7fff001fed10 = v4731;

    // 0x180fa3252: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t501;
    *(uint8_t*)0x7fff001fed0e = t502;
    *(uint8_t*)0x7fff001fed0d = t503;
    *(uint8_t*)0x7fff001fed0c = t504;
    *(uint8_t*)0x7fff001fed0b = t505;
    *(uint8_t*)0x7fff001fed0a = t506;
    *(uint8_t*)0x7fff001fed09 = t507;
    *(uint64_t*)0x7fff001fed08 = v4803;

    // 0x180fa326e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t508;
    *(uint8_t*)0x7fff001fed06 = t509;
    *(uint8_t*)0x7fff001fed05 = t510;
    *(uint8_t*)0x7fff001fed04 = t511;
    *(uint8_t*)0x7fff001fed03 = t512;
    *(uint8_t*)0x7fff001fed02 = t513;
    *(uint8_t*)0x7fff001fed01 = t514;
    *(uint64_t*)0x7fff001fed00 = v4826;

    // 0x180fa3278: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x50;
    *(uint8_t*)0x7fff001fede6 = 0x2d;
    *(uint8_t*)0x7fff001fede5 = 0x7b;
    *(uint8_t*)0x7fff001fede4 = 0xdb;
    *(uint8_t*)0x7fff001fede3 = 0x95;
    *(uint8_t*)0x7fff001fede2 = 0xd8;
    *(uint8_t*)0x7fff001fede1 = 0x55;
    *(uint64_t*)0x7fff001fede0 = v4845;

    // 0x180fa3280: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t515;
    *(uint8_t*)0x7fff001fed1e = t516;
    *(uint8_t*)0x7fff001fed1d = t517;
    *(uint8_t*)0x7fff001fed1c = t518;
    *(uint8_t*)0x7fff001fed1b = t519;
    *(uint8_t*)0x7fff001fed1a = t520;
    *(uint8_t*)0x7fff001fed19 = t521;
    *(uint64_t*)0x7fff001fed18 = v4858;

    // 0x180fa328b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t522;
    *(uint8_t*)0x7fff001fedde = t523;
    *(uint8_t*)0x7fff001feddd = t524;
    *(uint8_t*)0x7fff001feddc = t525;
    *(uint8_t*)0x7fff001feddb = t526;
    *(uint8_t*)0x7fff001fedda = t527;
    *(uint8_t*)0x7fff001fedd9 = t528;
    *(uint64_t*)0x7fff001fedd8 = v4871;

    // 0x180fa3296: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t529;
    *(uint8_t*)0x7fff001fedd6 = t530;
    *(uint8_t*)0x7fff001fedd5 = t531;
    *(uint8_t*)0x7fff001fedd4 = t532;
    *(uint8_t*)0x7fff001fedd3 = t533;
    *(uint8_t*)0x7fff001fedd2 = t534;
    *(uint8_t*)0x7fff001fedd1 = t535;
    *(uint64_t*)0x7fff001fedd0 = v4884;

    // 0x180fa32a1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4897;

    // 0x180fa32ac: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t536;
    *(uint8_t*)0x7fff001fedb6 = t537;
    *(uint8_t*)0x7fff001fedb5 = t538;
    *(uint8_t*)0x7fff001fedb4 = t539;
    *(uint8_t*)0x7fff001fedb3 = t540;
    *(uint8_t*)0x7fff001fedb2 = t541;
    *(uint8_t*)0x7fff001fedb1 = t542;
    *(uint64_t*)0x7fff001fedb0 = v4910;

    // 0x180fa32b7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t543;
    *(uint8_t*)0x7fff001fee0e = t544;
    *(uint8_t*)0x7fff001fee0d = t545;
    *(uint8_t*)0x7fff001fee0c = t546;
    *(uint8_t*)0x7fff001fee0b = t547;
    *(uint8_t*)0x7fff001fee0a = t548;
    *(uint8_t*)0x7fff001fee09 = t549;
    *(uint64_t*)0x7fff001fee08 = v4923;

    // 0x180fa32c2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t550;
    *(uint8_t*)0x7fff001fed66 = t551;
    *(uint8_t*)0x7fff001fed65 = t552;
    *(uint8_t*)0x7fff001fed64 = t553;
    *(uint8_t*)0x7fff001fed63 = t554;
    *(uint8_t*)0x7fff001fed62 = t555;
    *(uint8_t*)0x7fff001fed61 = t556;
    *(uint64_t*)0x7fff001fed60 = v4936;

    // 0x180fa32f0: cmp edi, edx
    *(bytes<0>*)<sym> = 0x18;

    // 0x180fa3307: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa334c: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa3367: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa33db: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5315;

    // 0x180fa33ed: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t557;
    *(uint8_t*)0x7fff001fedfe = t558;
    *(uint8_t*)0x7fff001fedfd = t559;
    *(uint8_t*)0x7fff001fedfc = t560;
    *(uint8_t*)0x7fff001fedfb = t561;
    *(uint8_t*)0x7fff001fedfa = t562;
    *(uint8_t*)0x7fff001fedf9 = t563;
    *(uint64_t*)0x7fff001fedf8 = v5339;

    // 0x180fa3422: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t564;
    *(uint8_t*)0x7fff001fed8e = t565;
    *(uint8_t*)0x7fff001fed8d = t566;
    *(uint8_t*)0x7fff001fed8c = t567;
    *(uint8_t*)0x7fff001fed8b = t568;
    *(uint8_t*)0x7fff001fed8a = t569;
    *(uint8_t*)0x7fff001fed89 = t570;
    *(uint64_t*)0x7fff001fed88 = v5408;

    // 0x180fa355f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t571;
    *(uint8_t*)0x7fff001fed9e = t572;
    *(uint8_t*)0x7fff001fed9d = t573;
    *(uint8_t*)0x7fff001fed9c = t574;
    *(uint8_t*)0x7fff001fed9b = t575;
    *(uint8_t*)0x7fff001fed9a = t576;
    *(uint8_t*)0x7fff001fed99 = t577;
    *(uint64_t*)0x7fff001fed98 = v5758;

    // 0x180fa35a9: movzx ecx, cl
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x180fa35ac: and r15d, ecx
    *(bytes<0>*)<sym> = t580;

    // 0x180fa35b6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t581;
    *(uint8_t*)0x7fff001fee16 = t582;
    *(uint8_t*)0x7fff001fee15 = t583;
    *(uint8_t*)0x7fff001fee14 = t584;
    *(uint8_t*)0x7fff001fee13 = t585;
    *(uint8_t*)0x7fff001fee12 = t586;
    *(uint8_t*)0x7fff001fee11 = t587;
    *(uint64_t*)0x7fff001fee10 = v5856;

    // 0x180fa35ce: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t588;
    *(uint8_t*)0x7fff001fed96 = t589;
    *(uint8_t*)0x7fff001fed95 = t590;
    *(uint8_t*)0x7fff001fed94 = t591;
    *(uint8_t*)0x7fff001fed93 = t592;
    *(uint8_t*)0x7fff001fed92 = t593;
    *(uint8_t*)0x7fff001fed91 = t594;
    *(uint64_t*)0x7fff001fed90 = v5888;

    // 0x180fa3617: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf0;

    // 0x180fa3624: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5998;

    // 0x180fa363f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t595;
    *(uint8_t*)0x7fff001feda6 = t596;
    *(uint8_t*)0x7fff001feda5 = t597;
    *(uint8_t*)0x7fff001feda4 = t598;
    *(uint8_t*)0x7fff001feda3 = t599;
    *(uint8_t*)0x7fff001feda2 = t600;
    *(uint8_t*)0x7fff001feda1 = t601;
    *(uint64_t*)0x7fff001feda0 = v6046;

    // 0x180fa3654: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t602;
    *(uint8_t*)0x7fff001fee1e = t603;
    *(uint8_t*)0x7fff001fee1d = t604;
    *(uint8_t*)0x7fff001fee1c = t605;
    *(uint8_t*)0x7fff001fee1b = t477;
    *(uint8_t*)0x7fff001fee1a = t478;
    *(uint8_t*)0x7fff001fee19 = t479;
    *(uint64_t*)0x7fff001fee18 = v6077;

    // 0x180fa36f8: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa373c: cmp r13, rdi
    *(bytes<0>*)<sym> = v6156;

    // 0x180fa3742: cmp r10, rdi
    *(bytes<0>*)<sym> = v6198;

    // 0x180fa3751: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0xaa;
    *(uint8_t*)0x7fff001fedea = 0x18;
    *(uint8_t*)0x7fff001fede9 = 0xfa;
    *(uint64_t*)0x7fff001fede8 = v6248;

    // 0x180fa375c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6277;

    // 0x180fa3764: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6399;

    // 0x180fa3777: cmp r15, r11
    *(bytes<0>*)<sym> = 0xffffffffe2bc353e;

    // 0x180fa3782: cmp r15, rax
    *(bytes<0>*)<sym> = 0x14430603c;

    // 0x180fa37a5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t606;
    *(uint8_t*)0x7fff001fedce = t607;
    *(uint8_t*)0x7fff001fedcd = t608;
    *(uint8_t*)0x7fff001fedcc = t609;
    *(uint8_t*)0x7fff001fedcb = t610;
    *(uint8_t*)0x7fff001fedca = t611;
    *(uint8_t*)0x7fff001fedc9 = t612;
    *(uint64_t*)0x7fff001fedc8 = v6545;

    // 0x180fa37c2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v6576;

    // 0x180fa37fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t613;
    *(uint8_t*)0x7fff001fee06 = t614;
    *(uint8_t*)0x7fff001fee05 = t615;
    *(uint8_t*)0x7fff001fee04 = t616;
    *(uint8_t*)0x7fff001fee03 = t617;
    *(uint8_t*)0x7fff001fee02 = t618;
    *(uint8_t*)0x7fff001fee01 = t619;
    *(uint64_t*)0x7fff001fee00 = v6629;

    // 0x180fa3810: lea r15d, [r14 + r11]
    *(bytes<0>*)<sym> = t620;

    // 0x180fa3838: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
    *(uint64_t*)0x7fff001fee20 = v6721;

    // 0x180fa3844: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t628;
    *(uint8_t*)0x7fff001fedae = t629;
    *(uint8_t*)0x7fff001fedad = t630;
    *(uint8_t*)0x7fff001fedac = t631;
    *(uint8_t*)0x7fff001fedab = t632;
    *(uint8_t*)0x7fff001fedaa = t633;
    *(uint8_t*)0x7fff001feda9 = t634;
    *(uint64_t*)0x7fff001feda8 = v6742;

    // 0x180fa3853: mov ebx, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x180fa385b: and ebx, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x180fa385d: and edx, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x180fa385f: and r15d, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x180fa3873: lea r14d, [r8 + r9]
    *(bytes<0>*)<sym> = t637;

    // 0x180fa3877: and r9d, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x180fa387c: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa3884: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa38b6: and r10d, edx
    *(bytes<0>*)<sym> = t639;

    // 0x180fa38b9: and ecx, edx
    *(bytes<0>*)<sym> = t639;

    // 0x180fa38c6: cmp r9d, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x180fa38d0: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa38e1: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa38ec: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa3907: movzx esi, dl
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x180fa3941: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t643;
    *(uint8_t*)0x7fff001fedde = t644;
    *(uint8_t*)0x7fff001feddd = t645;
    *(uint8_t*)0x7fff001feddc = t646;
    *(uint8_t*)0x7fff001feddb = t647;
    *(uint8_t*)0x7fff001fedda = t648;
    *(uint8_t*)0x7fff001fedd9 = t649;
    *(uint64_t*)0x7fff001fedd8 = v6759;

    // 0x180fa3949: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t650;
    *(uint8_t*)0x7fff001fedb6 = t651;
    *(uint8_t*)0x7fff001fedb5 = t652;
    *(uint8_t*)0x7fff001fedb4 = t653;
    *(uint8_t*)0x7fff001fedb3 = t654;
    *(uint8_t*)0x7fff001fedb2 = t655;
    *(uint8_t*)0x7fff001fedb1 = t656;
    *(uint64_t*)0x7fff001fedb0 = v7166;

    // 0x180fa3982: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t657;
    *(uint8_t*)0x7fff001fee16 = t658;
    *(uint8_t*)0x7fff001fee15 = t659;
    *(uint8_t*)0x7fff001fee14 = t660;
    *(uint8_t*)0x7fff001fee13 = t661;
    *(uint8_t*)0x7fff001fee12 = t662;
    *(uint8_t*)0x7fff001fee11 = t663;
    *(uint64_t*)0x7fff001fee10 = v7238;

    // 0x180fa398c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t664;
    *(uint8_t*)0x7fff001fedd6 = t665;
    *(uint8_t*)0x7fff001fedd5 = t666;
    *(uint8_t*)0x7fff001fedd4 = t667;
    *(uint8_t*)0x7fff001fedd3 = t668;
    *(uint8_t*)0x7fff001fedd2 = t669;
    *(uint8_t*)0x7fff001fedd1 = t670;
    *(uint64_t*)0x7fff001fedd0 = v7258;

    // 0x180fa3990: mov ecx, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x180fa3998: and ecx, r9d
    *(bytes<0>*)<sym> = t672;

    // 0x180fa39a2: lea r14d, [r8 + rbx]
    *(bytes<0>*)<sym> = t673;

    // 0x180fa39a6: and r14d, r9d
    *(bytes<0>*)<sym> = t674;

    // 0x180fa39b4: mov edi, ebx
    *(bytes<0>*)<sym> = t675;

    // 0x180fa39b6: and edi, r9d
    *(bytes<0>*)<sym> = t676;

    // 0x180fa39c1: cmp ecx, r14d
    *(bytes<0>*)<sym> = t677;

    // 0x180fa39c8: add eax, r9d
    *(bytes<0>*)<sym> = t678;

    // 0x180fa39cb: add ebx, eax
    *(bytes<0>*)<sym> = t679;

    // 0x180fa39cd: and esi, ebx
    *(bytes<0>*)<sym> = t680;

    // 0x180fa39da: cmp edi, esi
    *(bytes<0>*)<sym> = t681;

    // 0x180fa39e0: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t682;

    // 0x180fa39eb: movzx eax, dl
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x180fa39f2: imul ecx, eax
    *(bytes<0>*)<sym> = t685;

    // 0x180fa39f5: imul r10d, r15d
    *(bytes<0>*)<sym> = t686;

    // 0x180fa3a01: imul eax, r13d
    *(bytes<0>*)<sym> = t687;

    // 0x180fa3a05: add eax, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x180fa3a07: add eax, r10d
    *(bytes<0>*)<sym> = t689;

    // 0x180fa3a0e: add r12d, eax
    *(bytes<0>*)<sym> = t690;

    // 0x180fa3a15: add r11d, r12d
    *(bytes<0>*)<sym> = t691;

    // 0x180fa3a2f: cmp qword ptr [rbp - 0x80], rsi
    *(bytes<0>*)<sym> = t692;

    // 0x180fa3a36: add ecx, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x180fa3a3b: cmp rsi, rdi
    *(bytes<0>*)<sym> = t694;

    // 0x180fa3a41: add edx, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x180fa3a5b: movzx eax, al
    *(bytes<0>*)<sym> = t696;
    *(bytes<0>*)<sym> = t697;

    // 0x180fa3aa6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t698;
    *(uint8_t*)0x7fff001fee1e = t699;
    *(uint8_t*)0x7fff001fee1d = t700;
    *(uint8_t*)0x7fff001fee1c = t701;
    *(uint8_t*)0x7fff001fee1b = t702;
    *(uint8_t*)0x7fff001fee1a = t703;
    *(uint8_t*)0x7fff001fee19 = t704;
    *(uint64_t*)0x7fff001fee18 = v7691;

    // 0x180fa3b10: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x507842bf;

    // 0x180fa3b17: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x507842bf;

    // 0x180fa3b3f: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xdfff7e8e;

    // 0x180fa3b6a: cmp r14d, 0x40a34fbb
    *(bytes<0>*)<sym> = 0xc970fbd3;

    // 0x180fa3b75: cmp r10d, 0x368f042d
    *(bytes<0>*)<sym> = 0xc970fbd3;

    // 0x180fa3b97: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0xffbf68da;

    // 0x180fa3ba4: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x4970fbd3;

    // 0x180fa3bc4: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t705;
    *(uint8_t*)0x7fff001fee46 = t706;
    *(uint8_t*)0x7fff001fee45 = t707;
    *(uint8_t*)0x7fff001fee44 = t708;
    *(uint8_t*)0x7fff001fee43 = t709;
    *(uint8_t*)0x7fff001fee42 = t710;
    *(uint8_t*)0x7fff001fee41 = t711;
    *(uint64_t*)0x7fff001fee40 = v8094;

    // 0x180fa3bce: mov qword ptr [r10 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t712;
    *(uint8_t*)0x7fff001fee7e = t713;
    *(uint8_t*)0x7fff001fee7d = t714;
    *(uint8_t*)0x7fff001fee7c = t715;
    *(uint8_t*)0x7fff001fee7b = t716;
    *(uint8_t*)0x7fff001fee7a = t717;
    *(uint8_t*)0x7fff001fee79 = t718;
    *(uint64_t*)0x7fff001fee78 = v8107;

    // 0x180fa3bd9: mov qword ptr [r10 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t719;
    *(uint8_t*)0x7fff001feebe = t720;
    *(uint8_t*)0x7fff001feebd = t721;
    *(uint8_t*)0x7fff001feebc = t722;
    *(uint8_t*)0x7fff001feebb = t723;
    *(uint8_t*)0x7fff001feeba = t724;
    *(uint8_t*)0x7fff001feeb9 = t725;
    *(uint64_t*)0x7fff001feeb8 = v8120;

    // 0x180fa3be1: mov qword ptr [r10 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t726;
    *(uint8_t*)0x7fff001feec6 = t727;
    *(uint8_t*)0x7fff001feec5 = t728;
    *(uint8_t*)0x7fff001feec4 = t729;
    *(uint8_t*)0x7fff001feec3 = t730;
    *(uint8_t*)0x7fff001feec2 = t731;
    *(uint8_t*)0x7fff001feec1 = t732;
    *(uint64_t*)0x7fff001feec0 = v8133;

    // 0x180fa3bec: mov qword ptr [r10 + 0xc0], r8
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8146;

    // 0x180fa3bf7: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t733;
    *(uint8_t*)0x7fff001fef36 = t734;
    *(uint8_t*)0x7fff001fef35 = t735;
    *(uint8_t*)0x7fff001fef34 = t736;
    *(uint8_t*)0x7fff001fef33 = t737;
    *(uint8_t*)0x7fff001fef32 = t738;
    *(uint8_t*)0x7fff001fef31 = t739;
    *(uint64_t*)0x7fff001fef30 = v8159;

    // 0x180fa3c05: mov qword ptr [r10 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t740;
    *(uint8_t*)0x7fff001fef3e = t741;
    *(uint8_t*)0x7fff001fef3d = t742;
    *(uint8_t*)0x7fff001fef3c = t743;
    *(uint8_t*)0x7fff001fef3b = t744;
    *(uint8_t*)0x7fff001fef3a = t745;
    *(uint8_t*)0x7fff001fef39 = t746;
    *(uint64_t*)0x7fff001fef38 = v8172;

    // 0x180fa3c13: mov qword ptr [r10 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t747;
    *(uint8_t*)0x7fff001fef66 = t748;
    *(uint8_t*)0x7fff001fef65 = t749;
    *(uint8_t*)0x7fff001fef64 = t750;
    *(uint8_t*)0x7fff001fef63 = t751;
    *(uint8_t*)0x7fff001fef62 = t752;
    *(uint8_t*)0x7fff001fef61 = t753;
    *(uint64_t*)0x7fff001fef60 = v8185;

    // 0x180fa3c1e: mov qword ptr [r10 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t754;
    *(uint8_t*)0x7fff001fef7e = t755;
    *(uint8_t*)0x7fff001fef7d = t756;
    *(uint8_t*)0x7fff001fef7c = t757;
    *(uint8_t*)0x7fff001fef7b = t758;
    *(uint8_t*)0x7fff001fef7a = t759;
    *(uint8_t*)0x7fff001fef79 = t760;
    *(uint64_t*)0x7fff001fef78 = v8198;

    // 0x180fa3c8c: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t761;
    *(uint8_t*)0x7fff001fefb6 = t762;
    *(uint8_t*)0x7fff001fefb5 = t763;
    *(uint8_t*)0x7fff001fefb4 = t764;
    *(uint8_t*)0x7fff001fefb3 = t765;
    *(uint8_t*)0x7fff001fefb2 = t766;
    *(uint8_t*)0x7fff001fefb1 = t767;
    *(uint64_t*)0x7fff001fefb0 = v8351;

    // 0x180fa3c9a: mov qword ptr [r10 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t768;
    *(uint8_t*)0x7fff001fefbe = t769;
    *(uint8_t*)0x7fff001fefbd = t770;
    *(uint8_t*)0x7fff001fefbc = t771;
    *(uint8_t*)0x7fff001fefbb = t772;
    *(uint8_t*)0x7fff001fefba = t773;
    *(uint8_t*)0x7fff001fefb9 = t774;
    *(uint64_t*)0x7fff001fefb8 = v8370;

    // 0x180fa3cf0: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t775;
    *(uint8_t*)0x7fff001fefde = t776;
    *(uint8_t*)0x7fff001fefdd = t777;
    *(uint8_t*)0x7fff001fefdc = t778;
    *(uint8_t*)0x7fff001fefdb = t779;
    *(uint8_t*)0x7fff001fefda = t780;
    *(uint8_t*)0x7fff001fefd9 = t781;
    *(uint64_t*)0x7fff001fefd8 = v8443;

    // 0x180408a06: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x8a;
    *(uint64_t*)0x7fff001fee38 = 0x180408a0b;

    // 0x180408a13: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x8a;
    *(uint64_t*)0x7fff001feff8 = 0x180408a15;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;
```
