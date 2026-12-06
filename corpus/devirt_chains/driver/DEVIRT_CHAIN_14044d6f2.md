# Devirtualized pseudocode — chain driver_14044d6f2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044d6f2` |
| seed | `0x2a7729357981fa0c` |
| insns_emulated | `3773` |
| expected_insns | `1122` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb5cc581820178448` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1086 |
| raw mem_writes | 6447 |
| stmts after lifting | 2507 |
| constant-only writes before fold | 1202 |
| constant-only writes after fold  | 1202 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 616 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x7ec54abbef31b9a0
   rcx = 0x3a45aaee3e7d4310
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x7d048483cfd0be9d
   rsp = 0x7fff001fefa8
   rip = 0xb5cc58182017844a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2887)
    t2 = zext<?>(v2917)
    t3 = (v2925 >> 0x19)
    t4 = concat(0x0, (((~(v2976) & ~(v2980)) == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3008)
    t6 = zext<?>(v3019)
    t7 = (v3020 << 0x19)
    t8 = (v2918 | v3030)
    t9 = zext<?>(v3061)
   t10 = (v3069 >> 0x32)
   t11 = zext<?>(v3087)
   t12 = concat(0x0, ((v3108 == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3112)
   t14 = concat(0x0, (((~(v3129) & ~(v3133)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3137)
   t16 = zext<?>(v3192)
   t17 = (v3201 << 0x32)
   t18 = (v3037 & v3216)
   t19 = (v3218 | v3209)
   t20 = (v3234 ^ v3232)
   t21 = (v3236 * v3232)
   t22 = (v3247 >> 0x3c)
   t23 = (v3256 >> 0x20)
   t24 = (v3258 >> (zext<64>(extract<7:0>(v3249)) & 0x3f))
   t25 = (v3265 ^ v3243)
   t26 = (v3281 ^ v3279)
   t27 = (v3283 * v3279)
   t28 = (v3294 >> 0x3c)
   t29 = (v3303 >> 0x20)
   t30 = (v3305 >> (zext<64>(extract<7:0>(v3296)) & 0x3f))
   t31 = (v3272 * v3232)
   t32 = (v3312 ^ v3290)
   t33 = (v3323 * v3279)
   t34 = (v3319 ^ v3330)
   t35 = (v3341 ^ v3334)
   t36 = concat(0x0, ((v3355 == 0) ? 0x1 : 0x0))
   t37 = (v3372 ^ v3370)
   t38 = (v3385 * v3370)
   t39 = (v3396 >> 0x3c)
   t40 = (v3405 >> 0x20)
   t41 = (v3407 >> (zext<64>(extract<7:0>(v3398)) & 0x3f))
   t42 = (v3414 ^ v3392)
   t43 = (v3421 * v3370)
   t44 = (v3428 ^ v3330)
   t45 = (v3450 ^ v3432)
   t46 = concat(0x0, ((v3464 == 0) ? 0x1 : 0x0))
   t47 = (v3459 | v3350)
   t48 = concat(0x0, ((v3491 == 1) ? 0x1 : 0x0))
   t49 = (v3497 ^ v3495)
   t50 = (v3499 * v3495)
   t51 = (v3510 >> 0x3c)
   t52 = (v3519 >> 0x20)
   t53 = (v3521 >> (zext<64>(extract<7:0>(v3512)) & 0x3f))
   t54 = (v3528 ^ v3506)
   t55 = (v3535 * v3495)
   t56 = (v3542 ^ v3330)
   t57 = concat(0x0, ((v3568 == 0) ? 0x1 : 0x0))
   t58 = concat(0x0, ((v3568 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3587)
   t60 = (v2877 * v3588)
   t61 = (v3632 - v3595)
   t62 = (v3595 + v2873)
   t63 = (v3884 * v3847)
   t64 = (v3903 + v3911)
   t65 = (v3915 * v3599)
   t66 = (v3928 + v3819)
   t67 = (v3620 - v3932)
   t68 = (v3819 - v2873)
   t69 = (v3974 + v3967)
   t70 = (v3990 + v3982)
   t71 = (v3992 + v3911)
   t72 = (v4000 * v3599)
   t73 = (v4014 - v4008)
   t74 = (v4008 + v2873)
   t75 = (v4086 * v3599)
   t76 = (v4098 - v4094)
   t77 = (v4094 + v2873)
   t78 = (v4168 * v3599)
   t79 = (v4187 - v4170)
   t80 = (v4170 + v2873)
   t81 = (v4488 * v4174)
   t82 = (v2873 + v4496)
   t83 = (v4012 - v4496)
   t84 = (v4916 * v4924)
   t85 = (v4930 >> 0x32)
   t86 = (v4939 >> 0x19)
   t87 = zext<?>(v4948)
   t88 = zext<?>(v4953)
   t89 = zext<?>(v4961)
   t90 = zext<?>(v4964)
   t91 = zext<?>(v4974)
   t92 = zext<?>(v4992)
   t93 = zext<?>(v5027)
   t94 = zext<?>(v5038)
   t95 = zext<?>(v5093)
   t96 = concat(0x0, ((v5114 == 0) ? 0x1 : 0x0))
   t97 = zext<?>(v5118)
   t98 = concat(0x0, ((v5140 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, ((v5140 == 0) ? 0x1 : 0x0))
  t100 = zext<?>(v5146)
  t101 = zext<?>(v5154)
  t102 = (v5171 + v4924)
  t103 = (v5173 + v5164)
  t104 = (v5028 << 0x19)
  t105 = (v4993 | v5189)
  t106 = zext<?>(v5203)
  t107 = zext<?>(v5206)
  t108 = (v5094 << 0x32)
  t109 = (v5196 & v5221)
  t110 = (v5223 | v5214)
  t111 = zext<?>(v5237)
  t112 = zext<?>(v5245)
  t113 = (v5181 >> 0x3f)
  t114 = (v5262 ^ v5260)
  t115 = (v5264 * v5260)
  t116 = (v5275 >> 0x3c)
  t117 = (v5284 >> 0x20)
  t118 = (v5286 >> (zext<64>(extract<7:0>(v5277)) & 0x3f))
  t119 = zext<?>(v5300)
  t120 = concat(extract<63:8>(v5301), (extract<7:0>(v5253) & extract<7:0>(v5245)))
  t121 = concat(extract<63:8>(v5301), ((extract<7:0>(v5253) & extract<7:0>(v5245)) ^ extract<7:0>(v5245)))
  t122 = (v5293 ^ v5271)
  t123 = (v5317 * v5260)
  t124 = (v5330 ^ v5328)
  t125 = (v5332 * v5328)
  t126 = (v5343 >> 0x3c)
  t127 = (v5352 >> 0x20)
  t128 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
  t129 = (v5361 ^ v5339)
  t130 = (v5368 * v5328)
  t131 = (v5375 ^ v5324)
  t132 = (v5388 ^ v5386)
  t133 = (v5390 * v5386)
  t134 = (v5401 >> 0x3c)
  t135 = (v5410 >> 0x20)
  t136 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
  t137 = (v5426 ^ v5379)
  t138 = (v5419 ^ v5397)
  t139 = (v5435 * v5386)
  t140 = (v5442 ^ v5324)
  t141 = (v5230 ^ v5453)
  t142 = (v5455 * v5453)
  t143 = (v5466 >> 0x3c)
  t144 = (v5475 >> 0x20)
  t145 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
  t146 = (v5491 ^ v5446)
  t147 = (v5493 | v5428)
  t148 = (v5484 ^ v5462)
  t149 = (v5507 * v5453)
  t150 = (v5514 ^ v5324)
  t151 = (v5525 ^ v5518)
  t152 = (v5527 | v5500)
  t153 = concat(extract<63:8>(v5534), ((v5539 == 0) ? 0x1 : 0x0))
  t154 = (v5545 ^ v5543)
  t155 = (v5547 * v5543)
  t156 = (v5558 >> 0x3c)
  t157 = (v5567 >> 0x20)
  t158 = (v5569 >> (zext<64>(extract<7:0>(v5560)) & 0x3f))
  t159 = (v5576 ^ v5554)
  t160 = (v5598 * v5543)
  t161 = (v5605 ^ v3330)
  t162 = (v5658 + v5609)
  t163 = concat(extract<63:8>(v5301), ~(((extract<7:0>(v5253) & extract<7:0>(v5245)) ^ extract<7:0>(v5245))))
  t164 = concat(extract<63:8>(v5534), (((v5539 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5253) & extract<7:0>(v5245)) ^ extract<7:0>(v5245)))))
  t165 = concat(extract<63:8>(v5253), (extract<7:0>(v5253) & (((v5539 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5253) & extract<7:0>(v5245)) ^ extract<7:0>(v5245))))))
  t166 = concat(extract<63:8>(v5253), ((extract<7:0>(v5253) & (((v5539 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5253) & extract<7:0>(v5245)) ^ extract<7:0>(v5245))))) ^ (((v5539 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5253) & extract<7:0>(v5245)) ^ extract<7:0>(v5245))))))
  t167 = zext<?>(v5913)
  t168 = (v5951 * v5929)
  t169 = (v5929 * v5957)
  t170 = (v5660 + v5959)
  t171 = (v5963 * v3599)
  t172 = (v5959 - v5971)
  t173 = (v6130 + v5999)
  t174 = (v6153 + v6145)
  t175 = (v6209 + v6201)
  t176 = (v6223 ^ v6219)
  t177 = (v6225 * v6219)
  t178 = (v6236 >> 0x3c)
  t179 = (v6245 >> 0x20)
  t180 = (v6247 >> (zext<64>(extract<7:0>(v6238)) & 0x3f))
  t181 = (v6263 ^ v6261)
  t182 = (v6265 * v6261)
  t183 = (v6276 >> 0x3c)
  t184 = (v6285 >> 0x20)
  t185 = (v6287 >> (zext<64>(extract<7:0>(v6278)) & 0x3f))
  t186 = (v6254 ^ v6232)
  t187 = (v6301 * v6219)
  t188 = (v6294 ^ v6272)
  t189 = (v6312 * v6261)
  t190 = (v6308 ^ v6319)
  t191 = (v6330 ^ v6323)
  t192 = (v6341 ^ v6339)
  t193 = (v6343 * v6339)
  t194 = (v6354 >> 0x3c)
  t195 = (v6363 >> 0x20)
  t196 = (v6365 >> (zext<64>(extract<7:0>(v6356)) & 0x3f))
  t197 = (v6372 ^ v6350)
  t198 = (v6379 * v6339)
  t199 = (v6386 ^ v6319)
  t200 = (v6397 ^ v6390)
  t201 = (v6408 ^ v6406)
  t202 = (v6410 * v6406)
  t203 = (v6421 >> 0x3c)
  t204 = (v6430 >> 0x20)
  t205 = (v6432 >> (zext<64>(extract<7:0>(v6423)) & 0x3f))
  t206 = (v6399 | v6332)
  t207 = (v6439 ^ v6417)
  t208 = (v6453 * v6406)
  t209 = (v6460 ^ v6319)
  t210 = (v6471 ^ v6464)
  t211 = (v6473 | v6446)
  t212 = concat(0x0, ((v6518 == 1) ? 0x1 : 0x0))
  t213 = (v6221 ^ v6522)
  t214 = (v6524 * v6522)
  t215 = (v6535 >> 0x3c)
  t216 = (v6544 >> 0x20)
  t217 = (v6546 >> (zext<64>(extract<7:0>(v6537)) & 0x3f))
  t218 = (v6553 ^ v6531)
  t219 = (v6567 * v6522)
  t220 = (v6574 ^ v6319)
  t221 = (v6578 + v5999)
  t222 = (v6617 + v6609)
  t223 = (v5953 + v3702)
  t224 = (v6627 + v5971)
  t225 = (v6659 + v6651)
  t226 = zext<?>(v6694)
  t227 = zext<?>(v6699)
  t228 = zext<?>(v6707)
  t229 = zext<?>(v6710)
  t230 = zext<?>(v6718)
  t231 = zext<?>(v6727)
  t232 = zext<?>(v6730)
  t233 = zext<?>(v6738)
  t234 = zext<?>(v6747)
  t235 = zext<?>(v6750)
  t236 = zext<?>(v6759)
  t237 = (v6767 >> 0x19)
  t238 = zext<?>(v6776)
  t239 = zext<?>(v6779)
  t240 = (v6789 >> 0x18)
  t241 = zext<?>(v6798)
  t242 = concat(0x0, (((~(v6815) & ~(v6819)) == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v6831)
  t244 = zext<?>(v6842)
  t245 = zext<?>(v6851)
  t246 = (v6852 << 0x19)
  t247 = (v6760 | v6862)
  t248 = zext<?>(v6876)
  t249 = (v6884 >> 0x32)
  t250 = (v6692 >> 0x31)
  t251 = zext<?>(v6900)
  t252 = zext<?>(v6908)
  t253 = zext<?>(v6916)
  t254 = zext<?>(v6925)
  t255 = concat(0x0, ((v6946 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v6950)
  t257 = concat(0x0, (((~(v6967) & ~(v6971)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v6992)
  t259 = zext<?>(v7000)
  t260 = concat(extract<63:16>(v6886), (extract<15:0>(v6886) + zext<?>(v7010)))
  t261 = zext<?>(v7024)
  t262 = zext<?>(v7033)
  t263 = (v7034 << 0x32)
  t264 = (v6869 & v7049)
  t265 = (v7051 | v7042)
  t266 = (v7065 | v3357)
  t267 = (v7112 | v7067)
  t268 = (v7126 - v7058)
  t269 = (v7128 * v7119)
  t270 = (v7136 + v7058)
  t271 = (v7174 * v7119)
  t272 = (v7332 * v7323)
  t273 = (v7350 * v7334)
  t274 = (v7352 + v7346)
  t275 = (v7364 * v7334)
  t276 = (v7366 + v7340)
  t277 = (v7370 + v7205)
  t278 = (v7382 + v7370)
  t279 = (v7396 * v7380)
  t280 = (v7386 - v7398)
  t281 = (v7380 - v7398)
  t282 = (v7398 + v7356)
  t283 = (v7460 * v7462)
  t284 = (v7468 * v7462)
  t285 = (v7476 * v7474)
  t286 = (v7478 + v7464)
  t287 = (v7470 * v7458)
  t288 = (v7494 * v7462)
  t289 = (v7502 + v7490)
  t290 = (v7510 * v7394)
  t291 = (v7482 + v7518)
  t292 = (v7490 - v7518)
  t293 = (v7538 * v7474)
  t294 = (v7540 + v7530)
  t295 = (v7599 - v3650)
  t296 = (v7609 + v7601)
  t297 = (v7611 * v7119)
  t298 = (v7786 * v7782)
  t299 = (v7788 + v7782)
  t300 = (v7802 * v7800)
  t301 = (v7804 + v7058)
  t302 = (v7818 * v7784)
  t303 = (v7784 * v7829)
  t304 = (v7792 * v7330)
  t305 = (v7816 - v7835)
  t306 = (v7835 + v7831)
  t307 = (v7808 + v7839)
  t308 = (v7855 * v7394)
  t309 = (v7839 - v7865)
  t310 = (v7847 + v7865)
  t311 = (v7825 + v7869)
  t312 = (v7905 + v7829)
  t313 = (v7935 * v7939)
  t314 = (v7945 * v7941)
  t315 = (v7951 * v7941)
  t316 = (v7957 - v7939)
  t317 = (v7967 + v7959)
  t318 = (v7969 * v7863)
  t319 = (v7953 - v7977)
  t320 = (v7959 + v3834)
  t321 = (v7947 + v7939)
  t322 = (v8002 - v7977)
  t323 = (v8010 + v7977)
  t324 = (v8064 * v8066)
  t325 = (v8066 + v8072)
  t326 = (v8082 | v7863)
  t327 = (v8084 * v8074)
  t328 = (v8068 - v8091)
  t329 = (v8095 + v8072)
  t330 = (v8074 - v8091)
  t331 = (v8143 + v8135)
  t332 = (v8161 - v2833)
  t333 = (v8171 + v8163)
  t334 = (v8173 * v7119)
  t335 = (v8181 + v2854)
  t336 = concat(extract<63:8>(v8344), ~(v5912))
  t337 = zext<?>(v8349)
  t338 = zext<?>(v8352)
  t339 = (v8367 * v8360)
  t340 = (v8375 + v8369)
  t341 = (v8406 * v7937)
  t342 = (v7937 * v8418)
  t343 = (v8424 + v8420)
  t344 = (v8426 * v3599)
  t345 = (v8420 - v8434)
  t346 = (v8460 + v8450)
  t347 = (v8482 + v8474)
  t348 = (v8496 + v3780)
  t349 = (v8498 + v8434)
  t350 = (v8538 + v8530)
  t351 = (v8540 + v8211)
  t352 = (v8724 * v8722)
  t353 = (v8730 >> 0x20)
  t354 = (v8739 >> 0x3c)
  t355 = (v8732 >> (zext<64>(extract<7:0>(v8741)) & 0x3f))
  t356 = (v8748 ^ v8726)
  t357 = (v8757 * v8722)
  t358 = (v8764 ^ v8720)
  t359 = (v8789 * v8768)
  t360 = (v8795 ^ v8720)
  t361 = (v8797 ^ v8791)
  t362 = (v8811 * v8768)
  t363 = (v8817 - v8813)
  t364 = extract<63:56>(v2048)
  t365 = extract<55:48>(v2048)
  t366 = extract<47:40>(v2048)
  t367 = extract<39:32>(v2048)
  t368 = extract<31:24>(v2048)
  t369 = extract<23:16>(v2048)
  t370 = extract<15:8>(v2048)
  t371 = extract<63:56>(v2050)
  t372 = extract<55:48>(v2050)
  t373 = extract<47:40>(v2050)
  t374 = extract<39:32>(v2050)
  t375 = extract<31:24>(v2050)
  t376 = extract<23:16>(v2050)
  t377 = extract<15:8>(v2050)
  t378 = extract<63:56>(v2054)
  t379 = extract<55:48>(v2054)
  t380 = extract<47:40>(v2054)
  t381 = extract<39:32>(v2054)
  t382 = extract<31:24>(v2054)
  t383 = extract<23:16>(v2054)
  t384 = extract<15:8>(v2054)
  t385 = extract<63:56>(v2058)
  t386 = extract<55:48>(v2058)
  t387 = extract<47:40>(v2058)
  t388 = extract<39:32>(v2058)
  t389 = extract<31:24>(v2058)
  t390 = extract<23:16>(v2058)
  t391 = extract<15:8>(v2058)
  t392 = extract<63:56>(v2056)
  t393 = extract<55:48>(v2056)
  t394 = extract<47:40>(v2056)
  t395 = extract<39:32>(v2056)
  t396 = extract<31:24>(v2056)
  t397 = extract<23:16>(v2056)
  t398 = extract<15:8>(v2056)
  t399 = extract<63:56>(v2051)
  t400 = extract<55:48>(v2051)
  t401 = extract<47:40>(v2051)
  t402 = extract<39:32>(v2051)
  t403 = extract<31:24>(v2051)
  t404 = extract<23:16>(v2051)
  t405 = extract<15:8>(v2051)
  t406 = extract<63:56>(v2053)
  t407 = extract<55:48>(v2053)
  t408 = extract<47:40>(v2053)
  t409 = extract<39:32>(v2053)
  t410 = extract<31:24>(v2053)
  t411 = extract<23:16>(v2053)
  t412 = extract<15:8>(v2053)
  t413 = extract<63:56>(v2055)
  t414 = extract<55:48>(v2055)
  t415 = extract<47:40>(v2055)
  t416 = extract<39:32>(v2055)
  t417 = extract<31:24>(v2055)
  t418 = extract<23:16>(v2055)
  t419 = extract<15:8>(v2055)
  t420 = extract<63:56>(v2057)
  t421 = extract<55:48>(v2057)
  t422 = extract<47:40>(v2057)
  t423 = extract<39:32>(v2057)
  t424 = extract<31:24>(v2057)
  t425 = extract<23:16>(v2057)
  t426 = extract<15:8>(v2057)
  t427 = extract<63:56>(v2403)
  t428 = extract<55:48>(v2403)
  t429 = extract<47:40>(v2403)
  t430 = extract<39:32>(v2403)
  t431 = extract<31:24>(v2403)
  t432 = extract<23:16>(v2403)
  t433 = extract<15:8>(v2403)
  t434 = extract<63:56>(v2059)
  t435 = extract<55:48>(v2059)
  t436 = extract<47:40>(v2059)
  t437 = extract<39:32>(v2059)
  t438 = extract<31:24>(v2059)
  t439 = extract<23:16>(v2059)
  t440 = extract<15:8>(v2059)
  t441 = extract<63:56>(v2049)
  t442 = extract<55:48>(v2049)
  t443 = extract<47:40>(v2049)
  t444 = extract<39:32>(v2049)
  t445 = extract<31:24>(v2049)
  t446 = extract<23:16>(v2049)
  t447 = extract<15:8>(v2049)
  t448 = extract<31:0>(v2885)
  t449 = (v2887 & 0x1ffffff)
  t450 = extract<63:56>(v2820)
  t451 = extract<55:48>(v2820)
  t452 = extract<47:40>(v2820)
  t453 = extract<39:32>(v2820)
  t454 = extract<31:24>(v2820)
  t455 = extract<23:16>(v2820)
  t456 = extract<15:8>(v2820)
  t457 = -(v2917)
  t458 = extract<31:0>(v2938)
  t459 = (v3008 + extract<31:0>(v2982))
  t460 = (v3019 & 0x1ffffff)
  t461 = (extract<31:0>(v2938) + extract<31:0>(v2982))
  t462 = (v3087 & 0x1ffffff)
  t463 = (extract<31:0>(v3110) & extract<31:0>(v2982))
  t464 = -(v3061)
  t465 = (extract<31:0>(v3135) | v3112)
  t466 = (v3137 + extract<31:0>(v3071))
  t467 = extract<63:56>(v3225)
  t468 = extract<55:48>(v3225)
  t469 = extract<47:40>(v3225)
  t470 = extract<39:32>(v3225)
  t471 = extract<31:24>(v3225)
  t472 = extract<23:16>(v3225)
  t473 = extract<15:8>(v3225)
  t474 = extract<63:56>(v3330)
  t475 = extract<55:48>(v3330)
  t476 = extract<47:40>(v3330)
  t477 = extract<39:32>(v3330)
  t478 = extract<31:24>(v3330)
  t479 = extract<23:16>(v3330)
  t480 = extract<15:8>(v3330)
  t481 = (v3546 - v3553)
  t482 = (extract<31:0>(v3585) & extract<31:0>(v3493))
  t483 = extract<63:56>(v3715)
  t484 = extract<55:48>(v3715)
  t485 = extract<47:40>(v3715)
  t486 = extract<39:32>(v3715)
  t487 = extract<31:24>(v3715)
  t488 = extract<23:16>(v3715)
  t489 = extract<15:8>(v3715)
  t490 = extract<63:56>(v3728)
  t491 = extract<55:48>(v3728)
  t492 = extract<47:40>(v3728)
  t493 = extract<39:32>(v3728)
  t494 = extract<31:24>(v3728)
  t495 = extract<23:16>(v3728)
  t496 = extract<15:8>(v3728)
  t497 = extract<63:56>(v3754)
  t498 = extract<55:48>(v3754)
  t499 = extract<47:40>(v3754)
  t500 = extract<39:32>(v3754)
  t501 = extract<31:24>(v3754)
  t502 = extract<23:16>(v3754)
  t503 = extract<15:8>(v3754)
  t504 = extract<63:56>(v3767)
  t505 = extract<55:48>(v3767)
  t506 = extract<47:40>(v3767)
  t507 = extract<39:32>(v3767)
  t508 = extract<31:24>(v3767)
  t509 = extract<23:16>(v3767)
  t510 = extract<15:8>(v3767)
  t511 = extract<63:56>(v3793)
  t512 = extract<55:48>(v3793)
  t513 = extract<47:40>(v3793)
  t514 = extract<39:32>(v3793)
  t515 = extract<31:24>(v3793)
  t516 = extract<23:16>(v3793)
  t517 = extract<15:8>(v3793)
  t518 = extract<63:56>(v3806)
  t519 = extract<55:48>(v3806)
  t520 = extract<47:40>(v3806)
  t521 = extract<39:32>(v3806)
  t522 = extract<31:24>(v3806)
  t523 = extract<23:16>(v3806)
  t524 = extract<15:8>(v3806)
  t525 = extract<63:56>(v3821)
  t526 = extract<55:48>(v3821)
  t527 = extract<47:40>(v3821)
  t528 = extract<39:32>(v3821)
  t529 = extract<31:24>(v3821)
  t530 = extract<23:16>(v3821)
  t531 = extract<15:8>(v3821)
  t532 = extract<63:56>(v3847)
  t533 = extract<55:48>(v3847)
  t534 = extract<47:40>(v3847)
  t535 = extract<39:32>(v3847)
  t536 = extract<31:24>(v3847)
  t537 = extract<23:16>(v3847)
  t538 = extract<15:8>(v3847)
  t539 = extract<63:56>(v3911)
  t540 = extract<55:48>(v3911)
  t541 = extract<47:40>(v3911)
  t542 = extract<39:32>(v3911)
  t543 = extract<31:24>(v3911)
  t544 = extract<23:16>(v3911)
  t545 = extract<15:8>(v3911)
  t546 = extract<63:56>(v3599)
  t547 = extract<55:48>(v3599)
  t548 = extract<47:40>(v3599)
  t549 = extract<39:32>(v3599)
  t550 = extract<31:24>(v3587)
  t551 = extract<23:16>(v3587)
  t552 = extract<15:8>(v3587)
  t553 = extract<63:56>(v4197)
  t554 = extract<55:48>(v4197)
  t555 = extract<47:40>(v4197)
  t556 = extract<39:32>(v4197)
  t557 = extract<31:24>(v4197)
  t558 = extract<23:16>(v4197)
  t559 = extract<15:8>(v4197)
  t560 = extract<63:56>(v4500)
  t561 = extract<55:48>(v4500)
  t562 = extract<47:40>(v4500)
  t563 = extract<39:32>(v4500)
  t564 = extract<31:24>(v4500)
  t565 = extract<23:16>(v4500)
  t566 = extract<15:8>(v4500)
  t567 = extract<31:0>(v4941)
  t568 = (v4948 & 0x1ffffff)
  t569 = extract<31:0>(v4926)
  t570 = (v4961 & 0x1ffffff)
  t571 = (v4974 & 0x1ffffff)
  t572 = (v5027 & 0x1ffffff)
  t573 = extract<31:0>(v4932)
  t574 = extract<31:0>((v5116 + v5028))
  t575 = (v5118 & 0x1ffffff)
  t576 = (extract<31:0>(v5142) & extract<31:0>(v5116))
  t577 = (extract<31:0>(v5144) | v5146)
  t578 = extract<31:0>((v5155 + v5094))
  t579 = (v5203 - 0x1)
  t580 = (v5206 >> 0xd)
  t581 = (v5237 & 0x1)
  t582 = extract<31:0>(v5253)
  t583 = ((extract<7:0>(v5253) & (((v5539 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5253) & extract<7:0>(v5245)) ^ extract<7:0>(v5245))))) ^ (((v5539 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5253) & extract<7:0>(v5245)) ^ extract<7:0>(v5245)))))
  t584 = zext<?>(v5912)
  t585 = extract<63:56>(v5914)
  t586 = extract<55:48>(v5914)
  t587 = extract<47:40>(v5914)
  t588 = extract<39:32>(v5914)
  t589 = extract<31:24>(v5913)
  t590 = extract<23:16>(v5913)
  t591 = extract<15:8>(v5913)
  t592 = extract<63:56>(v5929)
  t593 = extract<55:48>(v5929)
  t594 = extract<47:40>(v5929)
  t595 = extract<39:32>(v5929)
  t596 = extract<63:56>(v5971)
  t597 = extract<55:48>(v5971)
  t598 = extract<47:40>(v5971)
  t599 = extract<39:32>(v5971)
  t600 = extract<31:24>(v5971)
  t601 = extract<23:16>(v5971)
  t602 = extract<15:8>(v5971)
  t603 = extract<63:56>(v6673)
  t604 = extract<55:48>(v6673)
  t605 = extract<47:40>(v6673)
  t606 = extract<39:32>(v6673)
  t607 = extract<31:24>(v6673)
  t608 = extract<23:16>(v6673)
  t609 = extract<15:8>(v6673)
  t610 = extract<31:0>(v6692)
  t611 = (v6694 & 0x1ffffff)
  t612 = (v6707 & 0xd0be9d)
  t613 = (v6710 + v6710)
  t614 = extract<31:0>((0x1d0be9d + v6692))
  t615 = (v6727 & 0x1ffffff)
  t616 = -(v6718)
  t617 = extract<31:0>((v6692 + v6739))
  t618 = (v6747 + 0x1d0be9d)
  t619 = (v6750 & 0x1ffffff)
  t620 = extract<31:0>(v6769)
  t621 = (v6776 & 0x1ffffff)
  t622 = (extract<31:0>(v6791) & 0x8483cf)
  t623 = (v6759 - v6730)
  t624 = (v6730 - v6699)
  t625 = ((extract<31:0>(v6769) + 0x4241e7) + zext<?>(v6825))
  t626 = (v6831 - v6798)
  t627 = (v6842 - extract<31:0>(v6821))
  t628 = (v6851 & 0x1ffffff)
  t629 = (extract<31:0>(v6893) & 0x3e82)
  t630 = (v6831 & 0x1ffffff)
  t631 = (v6798 + extract<31:0>(v6821))
  t632 = -(v6916)
  t633 = (v6925 & 0x1ffffff)
  t634 = (extract<31:0>(v6948) & extract<31:0>(v6821))
  t635 = (v6876 - v6908)
  t636 = (extract<31:0>(v6973) | v6950)
  t637 = (v6992 | v6900)
  t638 = (v6908 - v6779)
  t639 = (extract<31:0>(v7016) - v7000)
  t640 = (v7024 + 0x1f41)
  t641 = extract<63:56>(v7119)
  t642 = extract<55:48>(v7119)
  t643 = extract<47:40>(v7119)
  t644 = extract<39:32>(v7119)
  t645 = extract<31:24>(v7119)
  t646 = extract<23:16>(v7119)
  t647 = extract<15:8>(v7119)
  t648 = extract<63:56>(v7151)
  t649 = extract<55:48>(v7151)
  t650 = extract<47:40>(v7151)
  t651 = extract<39:32>(v7151)
  t652 = extract<31:24>(v7151)
  t653 = extract<23:16>(v7151)
  t654 = extract<15:8>(v7151)
  t655 = extract<63:56>(v7186)
  t656 = extract<55:48>(v7186)
  t657 = extract<47:40>(v7186)
  t658 = extract<39:32>(v7186)
  t659 = extract<31:24>(v7186)
  t660 = extract<23:16>(v7186)
  t661 = extract<15:8>(v7186)
  t662 = extract<63:56>(v7580)
  t663 = extract<55:48>(v7580)
  t664 = extract<47:40>(v7580)
  t665 = extract<39:32>(v7580)
  t666 = extract<31:24>(v7580)
  t667 = extract<23:16>(v7580)
  t668 = extract<15:8>(v7580)
  t669 = extract<63:56>(v8211)
  t670 = extract<55:48>(v8211)
  t671 = extract<47:40>(v8211)
  t672 = extract<39:32>(v8211)
  t673 = extract<31:24>(v8211)
  t674 = extract<23:16>(v8211)
  t675 = extract<15:8>(v8211)
  t676 = extract<63:56>(v8224)
  t677 = extract<55:48>(v8224)
  t678 = extract<47:40>(v8224)
  t679 = extract<39:32>(v8224)
  t680 = extract<31:24>(v8224)
  t681 = extract<23:16>(v8224)
  t682 = extract<15:8>(v8224)
  t683 = extract<63:56>(v8237)
  t684 = extract<55:48>(v8237)
  t685 = extract<47:40>(v8237)
  t686 = extract<39:32>(v8237)
  t687 = extract<31:24>(v8237)
  t688 = extract<23:16>(v8237)
  t689 = extract<15:8>(v8237)
  t690 = extract<63:56>(v7450)
  t691 = extract<55:48>(v7450)
  t692 = extract<47:40>(v7450)
  t693 = extract<39:32>(v7450)
  t694 = extract<31:24>(v7450)
  t695 = extract<23:16>(v7450)
  t696 = extract<15:8>(v7450)
  t697 = extract<63:56>(v8261)
  t698 = extract<55:48>(v8261)
  t699 = extract<47:40>(v8261)
  t700 = extract<39:32>(v8261)
  t701 = extract<31:24>(v8261)
  t702 = extract<23:16>(v8261)
  t703 = extract<15:8>(v8261)
  t704 = extract<63:56>(v7623)
  t705 = extract<55:48>(v7623)
  t706 = extract<47:40>(v7623)
  t707 = extract<39:32>(v7623)
  t708 = extract<31:24>(v7623)
  t709 = extract<23:16>(v7623)
  t710 = extract<15:8>(v7623)
  t711 = extract<63:56>(v7927)
  t712 = extract<55:48>(v7927)
  t713 = extract<47:40>(v7927)
  t714 = extract<39:32>(v7927)
  t715 = extract<31:24>(v7927)
  t716 = extract<23:16>(v7927)
  t717 = extract<15:8>(v7927)
  t718 = extract<63:56>(v8056)
  t719 = extract<55:48>(v8056)
  t720 = extract<47:40>(v8056)
  t721 = extract<39:32>(v8056)
  t722 = extract<31:24>(v8056)
  t723 = extract<23:16>(v8056)
  t724 = extract<15:8>(v8056)
  t725 = extract<63:56>(v8153)
  t726 = extract<55:48>(v8153)
  t727 = extract<47:40>(v8153)
  t728 = extract<39:32>(v8153)
  t729 = extract<31:24>(v8153)
  t730 = extract<23:16>(v8153)
  t731 = extract<15:8>(v8153)
  t732 = extract<63:56>(v8185)
  t733 = extract<55:48>(v8185)
  t734 = extract<47:40>(v8185)
  t735 = extract<39:32>(v8185)
  t736 = extract<31:24>(v8185)
  t737 = extract<23:16>(v8185)
  t738 = extract<15:8>(v8185)
  t739 = ~(v5912)
  t740 = zext<?>(v8348)
  t741 = (0x1 & v8349)
  t742 = extract<63:56>(v8383)
  t743 = extract<55:48>(v8383)
  t744 = extract<47:40>(v8383)
  t745 = extract<39:32>(v8383)
  t746 = extract<31:24>(v8383)
  t747 = extract<23:16>(v8383)
  t748 = extract<15:8>(v8383)
  t749 = extract<63:56>(v8594)
  t750 = extract<55:48>(v8594)
  t751 = extract<47:40>(v8594)
  t752 = extract<39:32>(v8594)
  t753 = extract<31:24>(v8594)
  t754 = extract<23:16>(v8594)
  t755 = extract<15:8>(v8594)
  t756 = extract<63:56>(v8602)
  t757 = extract<55:48>(v8602)
  t758 = extract<47:40>(v8602)
  t759 = extract<39:32>(v8602)
  t760 = extract<31:24>(v8602)
  t761 = extract<23:16>(v8602)
  t762 = extract<15:8>(v8602)
  t763 = extract<63:56>(v8634)
  t764 = extract<55:48>(v8634)
  t765 = extract<47:40>(v8634)
  t766 = extract<39:32>(v8634)
  t767 = extract<31:24>(v8634)
  t768 = extract<23:16>(v8634)
  t769 = extract<15:8>(v8634)
  t770 = extract<63:56>(v8632)
  t771 = extract<55:48>(v8632)
  t772 = extract<47:40>(v8632)
  t773 = extract<39:32>(v8632)
  t774 = extract<31:24>(v8632)
  t775 = extract<23:16>(v8632)
  t776 = extract<15:8>(v8632)
  t777 = extract<7:0>(v8813)
  t778 = (0x2 * extract<7:0>(v8813))
  t779 = (0x3 * extract<7:0>(v8813))
  t780 = (0x4 * extract<7:0>(v8813))
  t781 = (0x5 * extract<7:0>(v8813))
  t782 = (0x6 * extract<7:0>(v8813))
  t783 = (0x7 * extract<7:0>(v8813))
  t784 = (0x8 * extract<7:0>(v8813))
  t785 = (0x9 * extract<7:0>(v8813))
  t786 = (0xa * extract<7:0>(v8813))
  t787 = (0xb * extract<7:0>(v8813))
  t788 = (0xc * extract<7:0>(v8813))
  t789 = (0xd * extract<7:0>(v8813))
  t790 = (0xe * extract<7:0>(v8813))
  t791 = (0xf * extract<7:0>(v8813))
  t792 = (0x10 * extract<7:0>(v8813))
  t793 = (0x11 * extract<7:0>(v8813))
  t794 = (0x12 * extract<7:0>(v8813))
  t795 = (0x13 * extract<7:0>(v8813))
  t796 = (0x14 * extract<7:0>(v8813))
  t797 = (0x15 * extract<7:0>(v8813))
  t798 = (0x16 * extract<7:0>(v8813))
  t799 = (0x17 * extract<7:0>(v8813))
  t800 = (0x18 * extract<7:0>(v8813))
  t801 = (0x19 * extract<7:0>(v8813))
  t802 = (0x1a * extract<7:0>(v8813))
  t803 = (0x1b * extract<7:0>(v8813))
  t804 = (0x1c * extract<7:0>(v8813))
  t805 = (0x1d * extract<7:0>(v8813))
  t806 = (0x1e * extract<7:0>(v8813))
  t807 = (0x1f * extract<7:0>(v8813))
  t808 = (0x20 * extract<7:0>(v8813))
  t809 = (0x21 * extract<7:0>(v8813))
  t810 = (0x22 * extract<7:0>(v8813))
  t811 = (0x23 * extract<7:0>(v8813))
  t812 = (0x24 * extract<7:0>(v8813))
  t813 = (0x25 * extract<7:0>(v8813))
  t814 = (0x26 * extract<7:0>(v8813))
  t815 = (0x27 * extract<7:0>(v8813))
  t816 = (0x28 * extract<7:0>(v8813))
  t817 = (0x29 * extract<7:0>(v8813))
  t818 = (0x2a * extract<7:0>(v8813))
  t819 = (0x2b * extract<7:0>(v8813))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428c99a8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412d7bd6: mov rbp, rsp
    rbp = v2783;

    // 0x1412d7be0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1412d7bec: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1412d7bf4: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1412d7bfc: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1412d7c36: mov rdx, rcx
    rdx = v2854;

    // 0x1412d7c3c: mov rcx, rsi
    rcx = v2820;

    // 0x1412d7c3f: mov eax, ecx
    rax = t1;

    // 0x1412d7c41: sub eax, edi
    rax = t1;

    // 0x1412d7c51: and eax, ebx
    rax = t2;

    // 0x1412d7c53: mov r8, rsi
    r8 = v2820;

    // 0x1412d7c5d: shr r8, 0x19
    r8 = t3;

    // 0x1412d7c61: mov rcx, rdi
    rcx = v2818;

    // 0x1412d7c64: mov r14, rdi
    r14 = v2818;

    // 0x1412d7c77: seta bl
    rbx = t4;

    // 0x1412d7c85: mov r9d, r8d
    r9 = t5;

    // 0x1412d7c88: sub r9d, ecx
    r9 = t5;

    // 0x1412d7c8b: add r9d, ebx
    r9 = t6;

    // 0x1412d7c8e: mov r11d, r9d
    r11 = t6;

    // 0x1412d7c91: shl r9, 0x19
    r9 = t7;

    // 0x1412d7c95: or rax, r9
    rax = t8;

    // 0x1412d7ca3: and r11d, r9d
    r11 = t9;

    // 0x1412d7ca6: mov r9, rsi
    r9 = v2820;

    // 0x1412d7ca9: shr r9, 0x32
    r9 = t10;

    // 0x1412d7cad: mov r10, r14
    r10 = v2947;

    // 0x1412d7cb4: add r8d, ebx
    r8 = t11;

    // 0x1412d7cc1: sete r14b
    r14 = t12;

    // 0x1412d7cc5: and r14d, ebx
    r14 = t13;

    // 0x1412d7cce: seta r8b
    r8 = t14;

    // 0x1412d7cd2: or r8d, r14d
    r8 = t15;

    // 0x1412d7cec: add r8d, r9d
    r8 = t16;

    // 0x1412d7cef: sub r8d, r11d
    r8 = t16;

    // 0x1412d7cf2: shl r8, 0x32
    r8 = t17;

    // 0x1412d7d00: and rax, rcx
    rax = t18;

    // 0x1412d7d03: or rax, r8
    rax = t19;

    // 0x1412d7d10: mov r9, rax
    r9 = v3225;

    // 0x1412d7d13: xor r9, r8
    r9 = t20;

    // 0x1412d7d16: imul r9, r8
    r9 = t21;

    // 0x1412d7d1a: mov rcx, r9
    rcx = v3243;

    // 0x1412d7d1d: shr rcx, 0x3c
    rcx = t22;

    // 0x1412d7d21: mov rdi, r9
    rdi = v3243;

    // 0x1412d7d24: shr rdi, 0x20
    rdi = t23;

    // 0x1412d7d28: shr rdi, cl
    rdi = t24;

    // 0x1412d7d2b: xor rdi, r9
    rdi = t25;

    // 0x1412d7d38: mov r11, rax
    r11 = v3225;

    // 0x1412d7d3b: xor r11, r10
    r11 = t26;

    // 0x1412d7d3e: imul r11, r10
    r11 = t27;

    // 0x1412d7d42: mov rcx, r11
    rcx = v3290;

    // 0x1412d7d45: shr rcx, 0x3c
    rcx = t28;

    // 0x1412d7d49: mov rsi, r11
    rsi = v3290;

    // 0x1412d7d4c: shr rsi, 0x20
    rsi = t29;

    // 0x1412d7d50: shr rsi, cl
    rsi = t30;

    // 0x1412d7d53: imul rdi, r8
    rdi = t31;

    // 0x1412d7d57: xor rsi, r11
    rsi = t32;

    // 0x1412d7d5a: imul rsi, r10
    rsi = t33;

    // 0x1412d7d5e: xor rdi, rsi
    rdi = t34;

    // 0x1412d7d6d: xor r8, rdi
    r8 = t35;

    // 0x1412d7d70: setne cl
    rcx = t36;

    // 0x1412d7d81: mov r10, rax
    r10 = v3225;

    // 0x1412d7d88: xor r10, rdi
    r10 = t37;

    // 0x1412d7d8b: imul r10, rdi
    r10 = t38;

    // 0x1412d7d8f: mov rcx, r10
    rcx = v3392;

    // 0x1412d7d92: shr rcx, 0x3c
    rcx = t39;

    // 0x1412d7d96: mov r11, r10
    r11 = v3392;

    // 0x1412d7d99: shr r11, 0x20
    r11 = t40;

    // 0x1412d7d9d: shr r11, cl
    r11 = t41;

    // 0x1412d7da0: xor r11, r10
    r11 = t42;

    // 0x1412d7da3: imul r11, rdi
    r11 = t43;

    // 0x1412d7da7: xor r11, rsi
    r11 = t44;

    // 0x1412d7dba: xor rcx, r11
    rcx = t45;

    // 0x1412d7dbd: setne dil
    rdi = t46;

    // 0x1412d7dca: or rcx, r8
    rcx = t47;

    // 0x1412d7dcd: sete dil
    rdi = t48;

    // 0x1412d7ddb: mov r10, rax
    r10 = v3225;

    // 0x1412d7dde: xor r10, r8
    r10 = t49;

    // 0x1412d7de1: imul r10, r8
    r10 = t50;

    // 0x1412d7de5: mov rcx, r10
    rcx = v3506;

    // 0x1412d7de8: shr rcx, 0x3c
    rcx = t51;

    // 0x1412d7dec: mov r11, r10
    r11 = v3506;

    // 0x1412d7def: shr r11, 0x20
    r11 = t52;

    // 0x1412d7df3: shr r11, cl
    r11 = t53;

    // 0x1412d7df6: xor r11, r10
    r11 = t54;

    // 0x1412d7df9: imul r11, r8
    r11 = t55;

    // 0x1412d7dfd: xor r11, rsi
    r11 = t56;

    // 0x1412d7e10: setne r8b
    r8 = t57;

    // 0x1412d7e20: sete cl
    rcx = t58;

    // 0x1412d7e23: and ecx, edi
    rcx = t59;

    // 0x1412d7e25: imul rdx, rcx
    rdx = t60;

    // 0x1412d7e29: mov r10, rcx
    r10 = v3588;

    // 0x1412d7e46: mov rax, rcx
    rax = v3620;

    // 0x1412d7e4c: mov rdi, rax
    rdi = v3624;

    // 0x1412d7e4f: sub rdi, rdx
    rdi = t61;

    // 0x1412d7e52: lea r8, [rdx + r15]
    r8 = t62;

    // 0x1412d7e7b: mov rbx, rdx
    rbx = v3670;

    // 0x1412d7e8c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1412d7e97: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1412d7ea0: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1412d7eb2: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1412d7ebb: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1412d7eca: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1412d7ed9: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1412d7ee8: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1412d7ef7: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1412d7eff: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x1412d7f0e: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x1412d7f1d: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1412d7f37: mov r14, r13
    r14 = v2822;

    // 0x1412d7f64: imul r8, r9
    r8 = t63;

    // 0x1412d7f68: lea rdi, [r12 + r8]
    rdi = t64;

    // 0x1412d7f73: imul rdi, r10
    rdi = t65;

    // 0x1412d7f77: add rdi, rdx
    rdi = t66;

    // 0x1412d7f7a: sub rcx, rdi
    rcx = t67;

    // 0x1412d7f95: sub rdx, r15
    rdx = t68;

    // 0x1412d7f98: add rdx, rcx
    rdx = t69;

    // 0x1412d7fa5: add rcx, rdx
    rcx = t70;

    // 0x1412d7fa8: add rcx, r8
    rcx = t71;

    // 0x1412d7fab: imul rcx, r10
    rcx = t72;

    // 0x1412d7faf: mov r13, rax
    r13 = v3624;

    // 0x1412d7fb2: mov rdx, rax
    rdx = v3624;

    // 0x1412d7fb5: sub rdx, rcx
    rdx = t73;

    // 0x1412d7fb8: add rcx, r15
    rcx = t74;

    // 0x1412d7fc3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2805;

    // 0x1412d7fee: imul r12, r10
    r12 = t75;

    // 0x1412d7ff2: mov r11, rax
    r11 = v3624;

    // 0x1412d7ff5: sub r11, r12
    r11 = t76;

    // 0x1412d8001: mov rdi, rdx
    rdi = v4036;

    // 0x1412d800b: add r12, r15
    r12 = t77;

    // 0x1412d8016: mov rcx, r8
    rcx = v4078;

    // 0x1412d8019: imul rcx, r10
    rcx = t78;

    // 0x1412d801d: mov r8, r10
    r8 = v3599;

    // 0x1412d8024: mov rdi, rax
    rdi = v3624;

    // 0x1412d8027: sub rdi, rcx
    rdi = t79;

    // 0x1412d802a: add rcx, r15
    rcx = t80;

    // 0x1412d8077: mov r11, r10
    r11 = v4325;

    // 0x1412d807e: or rax, r11
    rax = v4335;

    // 0x1412d80bb: or rax, rcx
    rax = v4433;

    // 0x1412d80cf: mov r9, r14
    r9 = v3873;

    // 0x1412d80e6: imul rax, r8
    rax = t81;

    // 0x1412d80ea: add r15, rax
    r15 = t82;

    // 0x1412d80f4: sub r13, rax
    r13 = t83;

    // 0x1412d8129: mov r8, qword ptr [rbp - 0x58]
    r8 = v3741;

    // 0x1412d812d: mov rdi, r8
    rdi = v4567;

    // 0x1412d8137: mov rcx, rdi
    rcx = v4578;

    // 0x1412d813e: mov rax, rdi
    rax = v4578;

    // 0x1412d8155: mov r11, r8
    r11 = v4567;

    // 0x1412d815f: mov rcx, r11
    rcx = v4625;

    // 0x1412d8166: mov rdi, r11
    rdi = v4625;

    // 0x1412d8188: mov r10, r8
    r10 = v4567;

    // 0x1412d8192: mov rcx, r10
    rcx = v4687;

    // 0x1412d8199: mov r11, r10
    r11 = v4687;

    // 0x1412d81eb: mov r10, r8
    r10 = v4567;

    // 0x1412d81f5: mov rcx, r10
    rcx = v4805;

    // 0x1412d81fc: mov r11, r10
    r11 = v4805;

    // 0x1412d8250: mov r14, qword ptr [rbp - 0x80]
    r14 = v3847;

    // 0x1412d8254: imul rax, r14
    rax = t84;

    // 0x1412d8258: mov rdx, rax
    rdx = v4926;

    // 0x1412d825b: shr rdx, 0x32
    rdx = t85;

    // 0x1412d825f: mov rcx, rax
    rcx = v4926;

    // 0x1412d8262: shr rcx, 0x19
    rcx = t86;

    // 0x1412d8266: mov edi, ecx
    rdi = t87;

    // 0x1412d826e: and edi, r8d
    rdi = t88;

    // 0x1412d8271: mov ebx, eax
    rbx = t89;

    // 0x1412d8273: and ebx, r8d
    rbx = t90;

    // 0x1412d8276: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3952;

    // 0x1412d827a: add eax, esi
    rax = t91;

    // 0x1412d8283: and eax, r8d
    rax = t92;

    // 0x1412d8297: add ecx, r10d
    rcx = t93;

    // 0x1412d829a: mov ebx, ecx
    rbx = t93;

    // 0x1412d829c: and ebx, esi
    rbx = t94;

    // 0x1412d82b7: add r11d, edx
    r11 = t95;

    // 0x1412d82be: setne dl
    rdx = t96;

    // 0x1412d82c1: lea edi, [rdx + rcx]
    rdi = t97;

    // 0x1412d82cf: sete r10b
    r10 = t98;

    // 0x1412d82d3: setne bl
    rbx = t99;

    // 0x1412d82d6: and r10d, edx
    r10 = t100;

    // 0x1412d82d9: or ebx, r10d
    rbx = t101;

    // 0x1412d82f3: add r8, r14
    r8 = t102;

    // 0x1412d82f6: add r8, rdi
    r8 = t103;

    // 0x1412d82f9: shl rcx, 0x19
    rcx = t104;

    // 0x1412d82fd: or rax, rcx
    rax = t105;

    // 0x1412d8300: lea edi, [rbx + r11]
    rdi = t106;

    // 0x1412d8304: dec edi
    rdi = t107;

    // 0x1412d8306: shl r11, 0x32
    r11 = t108;

    // 0x1412d8314: and rax, rcx
    rax = t109;

    // 0x1412d8317: or rax, r11
    rax = t110;

    // 0x1412d831a: shr edi, 0xd
    rdi = t111;

    // 0x1412d831d: and edi, 1
    rdi = t112;

    // 0x1412d8320: shr r8, 0x3f
    r8 = t113;

    // 0x1412d832e: mov r15, rax
    r15 = v5230;

    // 0x1412d8331: xor r15, r10
    r15 = t114;

    // 0x1412d8334: imul r15, r10
    r15 = t115;

    // 0x1412d8338: mov rcx, r15
    rcx = v5271;

    // 0x1412d833b: shr rcx, 0x3c
    rcx = t116;

    // 0x1412d833f: mov r11, r15
    r11 = v5271;

    // 0x1412d8342: shr r11, 0x20
    r11 = t117;

    // 0x1412d8346: shr r11, cl
    r11 = t118;

    // 0x1412d8349: mov ebx, r8d
    rbx = t119;

    // 0x1412d834c: and bl, dil
    rbx = t120;

    // 0x1412d834f: xor bl, dil
    rbx = t121;

    // 0x1412d8352: xor r11, r15
    r11 = t122;

    // 0x1412d8355: imul r11, r10
    r11 = t123;

    // 0x1412d8363: mov r10, rax
    r10 = v5230;

    // 0x1412d8366: xor r10, rdi
    r10 = t124;

    // 0x1412d8369: imul r10, rdi
    r10 = t125;

    // 0x1412d836d: mov rcx, r10
    rcx = v5339;

    // 0x1412d8370: shr rcx, 0x3c
    rcx = t126;

    // 0x1412d8374: mov r15, r10
    r15 = v5339;

    // 0x1412d8377: shr r15, 0x20
    r15 = t127;

    // 0x1412d837b: shr r15, cl
    r15 = t128;

    // 0x1412d837e: xor r15, r10
    r15 = t129;

    // 0x1412d8381: imul r15, rdi
    r15 = t130;

    // 0x1412d8385: xor r15, r11
    r15 = t131;

    // 0x1412d8392: mov r13, rax
    r13 = v5230;

    // 0x1412d8395: xor r13, r10
    r13 = t132;

    // 0x1412d8398: imul r13, r10
    r13 = t133;

    // 0x1412d839c: mov rcx, r13
    rcx = v5397;

    // 0x1412d839f: shr rcx, 0x3c
    rcx = t134;

    // 0x1412d83a3: mov rdi, r13
    rdi = v5397;

    // 0x1412d83a6: shr rdi, 0x20
    rdi = t135;

    // 0x1412d83aa: shr rdi, cl
    rdi = t136;

    // 0x1412d83b7: xor rdx, r15
    rdx = t137;

    // 0x1412d83ba: xor rdi, r13
    rdi = t138;

    // 0x1412d83bd: imul rdi, r10
    rdi = t139;

    // 0x1412d83c1: xor rdi, r11
    rdi = t140;

    // 0x1412d83ce: xor rax, r10
    rax = t141;

    // 0x1412d83d1: imul rax, r10
    rax = t142;

    // 0x1412d83d5: mov rcx, rax
    rcx = v5462;

    // 0x1412d83d8: shr rcx, 0x3c
    rcx = t143;

    // 0x1412d83dc: mov r15, rax
    r15 = v5462;

    // 0x1412d83df: shr r15, 0x20
    r15 = t144;

    // 0x1412d83e3: shr r15, cl
    r15 = t145;

    // 0x1412d83f0: xor rcx, rdi
    rcx = t146;

    // 0x1412d83f3: or rcx, rdx
    rcx = t147;

    // 0x1412d83f6: xor r15, rax
    r15 = t148;

    // 0x1412d83f9: imul r15, r10
    r15 = t149;

    // 0x1412d83fd: xor r15, r11
    r15 = t150;

    // 0x1412d840a: xor rax, r15
    rax = t151;

    // 0x1412d840d: or rax, rcx
    rax = t152;

    // 0x1412d8410: setne al
    rax = t153;

    // 0x1412d841d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3225;

    // 0x1412d8421: xor rsi, rdx
    rsi = t154;

    // 0x1412d8424: imul rsi, rdx
    rsi = t155;

    // 0x1412d8428: mov rcx, rsi
    rcx = v5554;

    // 0x1412d842b: shr rcx, 0x3c
    rcx = t156;

    // 0x1412d842f: mov r11, rsi
    r11 = v5554;

    // 0x1412d8432: shr r11, 0x20
    r11 = t157;

    // 0x1412d8436: shr r11, cl
    r11 = t158;

    // 0x1412d8439: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4127;

    // 0x1412d843d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4153;

    // 0x1412d8445: xor r11, rsi
    r11 = t159;

    // 0x1412d8448: imul r11, rdx
    r11 = t160;

    // 0x1412d844c: xor r11, qword ptr [rbp - 0x38]
    r11 = t161;

    // 0x1412d845a: mov r10, qword ptr [rbp - 0x58]
    r10 = v3741;

    // 0x1412d845e: mov rsi, r10
    rsi = v5618;

    // 0x1412d8468: mov rcx, rsi
    rcx = v5629;

    // 0x1412d846f: mov r9, rsi
    r9 = v5629;

    // 0x1412d8476: shr r9, cl
    r9 = v5644;

    // 0x1412d8483: add r14, r11
    r14 = t162;

    // 0x1412d8497: mov rdi, r10
    rdi = v5618;

    // 0x1412d84a1: mov rcx, rdi
    rcx = v5690;

    // 0x1412d84a8: mov rsi, rdi
    rsi = v5690;

    // 0x1412d84c6: mov rdi, r10
    rdi = v5618;

    // 0x1412d84d0: mov rcx, rdi
    rcx = v5748;

    // 0x1412d84d7: mov r15, rdi
    r15 = v5748;

    // 0x1412d8512: mov rdi, r10
    rdi = v5618;

    // 0x1412d8515: mov r12, r10
    r12 = v5618;

    // 0x1412d851f: mov rcx, rdi
    rcx = v5833;

    // 0x1412d8526: mov r9, rdi
    r9 = v5833;

    // 0x1412d8547: not bl
    rbx = t163;

    // 0x1412d8549: and al, bl
    rax = t164;

    // 0x1412d854b: and r8b, al
    r8 = t165;

    // 0x1412d854e: xor r8b, al
    r8 = t166;

    // 0x1412d8551: movzx edx, r8b
    rdx = t167;

    // 0x1412d8559: mov r9, qword ptr [rbp - 0x10]
    r9 = v4876;

    // 0x1412d855d: or r9, rdx
    r9 = v5914;

    // 0x1412d8577: imul rbx, r9
    rbx = t168;

    // 0x1412d8585: imul r9, rdx
    r9 = t169;

    // 0x1412d8589: add r14, r9
    r14 = t170;

    // 0x1412d858c: imul r14, qword ptr [rbp - 0x68]
    r14 = t171;

    // 0x1412d8595: mov r15, qword ptr [rbp - 0x98]
    r15 = v3618;

    // 0x1412d859f: mov rdi, qword ptr [rbp - 8]
    rdi = v3873;

    // 0x1412d85a6: sub r9, r14
    r9 = t172;

    // 0x1412d85b0: mov r14, r9
    r14 = v5999;

    // 0x1412d85bf: mov r10, rax
    r10 = v6040;

    // 0x1412d85cc: mov rdx, r12
    rdx = v5824;

    // 0x1412d85d6: mov rcx, rdx
    rcx = v6055;

    // 0x1412d85dd: mov r8, rdx
    r8 = v6055;

    // 0x1412d85e7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4197;

    // 0x1412d85eb: mov r11, qword ptr [rbp - 0x18]
    r11 = v4216;

    // 0x1412d85ef: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4449;

    // 0x1412d860b: add r8, r9
    r8 = t173;

    // 0x1412d860e: sub r8, r14
    r8 = v6137;

    // 0x1412d861b: add r12, r8
    r12 = t174;

    // 0x1412d863e: mov rax, r9
    rax = v5999;

    // 0x1412d8641: sub rax, rcx
    rax = v6199;

    // 0x1412d864e: add r10, rax
    r10 = t175;

    // 0x1412d865b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3754;

    // 0x1412d865f: mov rax, rdi
    rax = v6221;

    // 0x1412d8662: xor rax, r11
    rax = t176;

    // 0x1412d8665: imul rax, r11
    rax = t177;

    // 0x1412d8669: mov rcx, rax
    rcx = v6232;

    // 0x1412d866c: shr rcx, 0x3c
    rcx = t178;

    // 0x1412d8670: mov r13, rax
    r13 = v6232;

    // 0x1412d8673: shr r13, 0x20
    r13 = t179;

    // 0x1412d8677: shr r13, cl
    r13 = t180;

    // 0x1412d8684: mov rdx, rdi
    rdx = v6221;

    // 0x1412d8687: xor rdx, r8
    rdx = t181;

    // 0x1412d868a: imul rdx, r8
    rdx = t182;

    // 0x1412d868e: mov rcx, rdx
    rcx = v6272;

    // 0x1412d8691: shr rcx, 0x3c
    rcx = t183;

    // 0x1412d8695: mov rsi, rdx
    rsi = v6272;

    // 0x1412d8698: shr rsi, 0x20
    rsi = t184;

    // 0x1412d869c: shr rsi, cl
    rsi = t185;

    // 0x1412d869f: xor r13, rax
    r13 = t186;

    // 0x1412d86a2: imul r13, r11
    r13 = t187;

    // 0x1412d86a6: xor rsi, rdx
    rsi = t188;

    // 0x1412d86a9: imul rsi, r8
    rsi = t189;

    // 0x1412d86ad: xor r13, rsi
    r13 = t190;

    // 0x1412d86ba: xor rax, r13
    rax = t191;

    // 0x1412d86c7: mov r8, rdi
    r8 = v6221;

    // 0x1412d86ca: xor r8, rdx
    r8 = t192;

    // 0x1412d86cd: imul r8, rdx
    r8 = t193;

    // 0x1412d86d1: mov rcx, r8
    rcx = v6350;

    // 0x1412d86d4: shr rcx, 0x3c
    rcx = t194;

    // 0x1412d86d8: mov r11, r8
    r11 = v6350;

    // 0x1412d86db: shr r11, 0x20
    r11 = t195;

    // 0x1412d86df: shr r11, cl
    r11 = t196;

    // 0x1412d86e2: xor r11, r8
    r11 = t197;

    // 0x1412d86e5: imul r11, rdx
    r11 = t198;

    // 0x1412d86e9: xor r11, rsi
    r11 = t199;

    // 0x1412d86f6: xor r13, r11
    r13 = t200;

    // 0x1412d8703: mov r8, rdi
    r8 = v6221;

    // 0x1412d8706: xor r8, rdx
    r8 = t201;

    // 0x1412d8709: imul r8, rdx
    r8 = t202;

    // 0x1412d870d: mov rcx, r8
    rcx = v6417;

    // 0x1412d8710: shr rcx, 0x3c
    rcx = t203;

    // 0x1412d8714: mov r11, r8
    r11 = v6417;

    // 0x1412d8717: shr r11, 0x20
    r11 = t204;

    // 0x1412d871b: shr r11, cl
    r11 = t205;

    // 0x1412d871e: or r13, rax
    r13 = t206;

    // 0x1412d8721: xor r11, r8
    r11 = t207;

    // 0x1412d8724: imul r11, rdx
    r11 = t208;

    // 0x1412d8728: xor r11, rsi
    r11 = t209;

    // 0x1412d8735: xor rax, r11
    rax = t210;

    // 0x1412d8738: mov rcx, qword ptr [rbp - 8]
    rcx = v3873;

    // 0x1412d874c: or rax, r13
    rax = t211;

    // 0x1412d874f: sete dl
    rdx = t212;

    // 0x1412d875c: xor rdi, rax
    rdi = t213;

    // 0x1412d875f: imul rdi, rax
    rdi = t214;

    // 0x1412d8763: mov rcx, rdi
    rcx = v6531;

    // 0x1412d8766: shr rcx, 0x3c
    rcx = t215;

    // 0x1412d876a: mov r11, rdi
    r11 = v6531;

    // 0x1412d876d: shr r11, 0x20
    r11 = t216;

    // 0x1412d8771: shr r11, cl
    r11 = t217;

    // 0x1412d8777: xor r11, rdi
    r11 = t218;

    // 0x1412d877a: imul r11, rax
    r11 = t219;

    // 0x1412d877e: xor r11, rsi
    r11 = t220;

    // 0x1412d8781: add r11, r9
    r11 = t221;

    // 0x1412d8784: sub r11, r14
    r11 = v6585;

    // 0x1412d8787: sub r11, r12
    r11 = v6593;

    // 0x1412d878a: sub r11, r10
    r11 = v6601;

    // 0x1412d8797: add rax, r11
    rax = t222;

    // 0x1412d879a: add rbx, qword ptr [rbp - 0x90]
    rbx = t223;

    // 0x1412d87a1: add rbx, qword ptr [rbp - 0x38]
    rbx = t224;

    // 0x1412d87a5: add rbx, qword ptr [rbp - 0x18]
    rbx = v6635;

    // 0x1412d87a9: add rbx, r10
    rbx = v6643;

    // 0x1412d87b6: add rcx, rbx
    rcx = t225;

    // 0x1412d87bd: add rcx, rax
    rcx = v6661;

    // 0x1412d87c4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3767;

    // 0x1412d87cb: mov esi, ecx
    rsi = t226;

    // 0x1412d87d2: and esi, edi
    rsi = t227;

    // 0x1412d87d4: mov eax, ecx
    rax = t228;

    // 0x1412d87d6: and eax, 0xd0be9d
    rax = t229;

    // 0x1412d87db: add eax, eax
    rax = t230;

    // 0x1412d87dd: lea r8d, [rcx + 0x1d0be9d]
    r8 = t231;

    // 0x1412d87e4: and r8d, edi
    r8 = t232;

    // 0x1412d87e7: neg eax
    rax = t233;

    // 0x1412d87e9: lea r11d, [rcx + rax]
    r11 = t234;

    // 0x1412d87ed: add r11d, 0x1d0be9d
    r11 = t235;

    // 0x1412d87f4: and r11d, edi
    r11 = t236;

    // 0x1412d87f7: mov rax, rcx
    rax = v6692;

    // 0x1412d87fa: shr rax, 0x19
    rax = t237;

    // 0x1412d87fe: mov edx, eax
    rdx = t238;

    // 0x1412d8800: and edx, edi
    rdx = t239;

    // 0x1412d8808: mov rdi, rcx
    rdi = v6692;

    // 0x1412d880b: shr rdi, 0x18
    rdi = t240;

    // 0x1412d880f: and edi, 0x8483cf
    rdi = t241;

    // 0x1412d881a: seta bl
    rbx = t242;

    // 0x1412d8820: adc eax, 0x4241e7
    rax = t243;

    // 0x1412d8825: mov esi, eax
    rsi = t243;

    // 0x1412d8827: sub esi, edi
    rsi = t244;

    // 0x1412d8829: sub esi, ebx
    rsi = t245;

    // 0x1412d882b: mov r8d, esi
    r8 = t245;

    // 0x1412d882e: shl rsi, 0x19
    rsi = t246;

    // 0x1412d8832: or r11, rsi
    r11 = t247;

    // 0x1412d8835: and r8d, r9d
    r8 = t248;

    // 0x1412d8838: mov rsi, rcx
    rsi = v6692;

    // 0x1412d883b: shr rsi, 0x32
    rsi = t249;

    // 0x1412d883f: shr rcx, 0x31
    rcx = t250;

    // 0x1412d8843: and ecx, 0x3e82
    rcx = t251;

    // 0x1412d8849: and eax, r9d
    rax = t252;

    // 0x1412d884c: add edi, ebx
    rdi = t253;

    // 0x1412d884e: neg edi
    rdi = t254;

    // 0x1412d8859: sete r9b
    r9 = t255;

    // 0x1412d885d: and r9d, ebx
    r9 = t256;

    // 0x1412d8865: seta dil
    rdi = t257;

    // 0x1412d8869: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4500;

    // 0x1412d8870: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4546;

    // 0x1412d8877: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4752;

    // 0x1412d8882: or edi, r9d
    rdi = t258;

    // 0x1412d8885: or edi, ecx
    rdi = t259;

    // 0x1412d8889: adc si, 0
    rsi = t260;

    // 0x1412d888d: sub esi, edi
    rsi = t261;

    // 0x1412d888f: add esi, 0x1f41
    rsi = t262;

    // 0x1412d8895: shl rsi, 0x32
    rsi = t263;

    // 0x1412d88a3: and r11, r8
    r11 = t264;

    // 0x1412d88a6: or r11, rsi
    r11 = t265;

    // 0x1412d88a9: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3466;

    // 0x1412d88b0: or rcx, qword ptr [rbp - 0x50]
    rcx = t266;

    // 0x1412d88b4: mov rax, r15
    rax = v6560;

    // 0x1412d88b7: or rax, qword ptr [rbp - 8]
    rax = v6489;

    // 0x1412d88bf: or rax, qword ptr [rbp - 0x20]
    rax = v6101;

    // 0x1412d88c3: mov rdx, rax
    rdx = v7094;

    // 0x1412d88c6: mov r12, qword ptr [rbp - 0x40]
    r12 = v6007;

    // 0x1412d88ca: or rdx, r12
    rdx = v7103;

    // 0x1412d88cd: or rdx, qword ptr [rbp - 0xc8]
    rdx = v3570;

    // 0x1412d88d4: or rdx, rcx
    rdx = t267;

    // 0x1412d88d7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3715;

    // 0x1412d88db: sub rcx, r11
    rcx = t268;

    // 0x1412d88de: imul rcx, rdx
    rcx = t269;

    // 0x1412d88e6: add rcx, r11
    rcx = t270;

    // 0x1412d88ed: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3728;

    // 0x1412d88f1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3952;

    // 0x1412d88f5: sub rcx, rsi
    rcx = v7170;

    // 0x1412d88f8: imul rcx, rdx
    rcx = t271;

    // 0x1412d88fc: add rcx, rsi
    rcx = v7182;

    // 0x1412d8903: mov r14, qword ptr [rbp - 0x58]
    r14 = v3741;

    // 0x1412d891a: mov rdi, r14
    rdi = v7205;

    // 0x1412d8933: mov rsi, r14
    rsi = v7205;

    // 0x1412d894a: or rdx, rsi
    rdx = v7307;

    // 0x1412d894d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5929;

    // 0x1412d8951: mov rsi, r15
    rsi = v7330;

    // 0x1412d8954: imul rsi, rdx
    rsi = t272;

    // 0x1412d897e: imul r10, rsi
    r10 = t273;

    // 0x1412d8982: add r10, rdx
    r10 = t274;

    // 0x1412d898f: imul rdx, rsi
    rdx = t275;

    // 0x1412d8993: add rdx, rdi
    rdx = t276;

    // 0x1412d8996: mov rcx, r14
    rcx = v7205;

    // 0x1412d8999: lea rsi, [rdx + r14]
    rsi = t277;

    // 0x1412d89a1: add rcx, rdx
    rcx = t278;

    // 0x1412d89a4: mov r9, qword ptr [rbp - 0x68]
    r9 = v3599;

    // 0x1412d89a8: mov r8, r9
    r8 = v7394;

    // 0x1412d89ab: imul r8, rsi
    r8 = t279;

    // 0x1412d89af: sub rcx, r8
    rcx = t280;

    // 0x1412d89b2: sub rsi, r8
    rsi = t281;

    // 0x1412d89b5: add r8, r10
    r8 = t282;

    // 0x1412d89bc: sub rsi, rcx
    rsi = v7410;

    // 0x1412d89bf: add r8, rcx
    r8 = v7418;

    // 0x1412d89c6: add r8, rsi
    r8 = v7438;

    // 0x1412d89d7: mov r13, qword ptr [rbp - 0x28]
    r13 = v3754;

    // 0x1412d89db: imul r10, r13
    r10 = t283;

    // 0x1412d89df: mov rsi, r15
    rsi = v7330;

    // 0x1412d89e2: imul rsi, r13
    rsi = t284;

    // 0x1412d89f0: mov rdx, rsi
    rdx = v7470;

    // 0x1412d89f3: imul rdx, rbx
    rdx = t285;

    // 0x1412d89f7: add rdx, r10
    rdx = t286;

    // 0x1412d89fa: imul rsi, rdi
    rsi = t287;

    // 0x1412d8a02: imul rdi, r13
    rdi = t288;

    // 0x1412d8a06: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3670;

    // 0x1412d8a0d: add rdi, r10
    rdi = v7496;

    // 0x1412d8a10: add rdi, rsi
    rdi = t289;

    // 0x1412d8a13: imul rdi, r9
    rdi = t290;

    // 0x1412d8a17: add rdx, rdi
    rdx = t291;

    // 0x1412d8a1a: sub rsi, rdi
    rsi = t292;

    // 0x1412d8a1d: mov rdi, r13
    rdi = v7462;

    // 0x1412d8a20: imul rdi, rbx
    rdi = t293;

    // 0x1412d8a24: add rdi, rsi
    rdi = t294;

    // 0x1412d8a27: mov rcx, r12
    rcx = v7103;

    // 0x1412d8a2e: add rdx, rsi
    rdx = v7522;

    // 0x1412d8a31: sub rdi, rsi
    rdi = v7544;

    // 0x1412d8a38: mov r12, rax
    r12 = v7094;

    // 0x1412d8a3b: add rdi, rdx
    rdi = v7558;

    // 0x1412d8a42: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3793;

    // 0x1412d8a49: sub rsi, qword ptr [rbp - 0xf8]
    rsi = t295;

    // 0x1412d8a5a: add rdx, rsi
    rdx = t296;

    // 0x1412d8a5d: imul rdx, qword ptr [rbp - 8]
    rdx = t297;

    // 0x1412d8a62: add rdx, r10
    rdx = v7619;

    // 0x1412d8a65: mov r10, r15
    r10 = v7330;

    // 0x1412d8a68: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3952;

    // 0x1412d8a9a: add rbx, rdi
    rbx = v7647;

    // 0x1412d8aab: add rdi, r14
    rdi = v7641;

    // 0x1412d8aae: mov rax, qword ptr [rbp - 0x30]
    rax = v4127;

    // 0x1412d8ab2: add rax, rdi
    rax = v7671;

    // 0x1412d8ab5: mov r10, qword ptr [rbp - 0x128]
    r10 = v2818;

    // 0x1412d8ac0: add rsi, rdi
    rsi = v7671;

    // 0x1412d8ac3: add rdi, r10
    rdi = v7689;

    // 0x1412d8aca: sub rsi, rax
    rsi = v7695;

    // 0x1412d8acd: sub rdi, rax
    rdi = v7703;

    // 0x1412d8ad0: add rax, rbx
    rax = v7657;

    // 0x1412d8ad7: sub rdi, rsi
    rdi = v7723;

    // 0x1412d8ada: add rax, rsi
    rax = v7739;

    // 0x1412d8ae1: add rax, rdi
    rax = v7759;

    // 0x1412d8af2: mov r10, qword ptr [rbp - 0x80]
    r10 = v3847;

    // 0x1412d8af6: mov rbx, r10
    rbx = v7784;

    // 0x1412d8af9: imul rbx, rsi
    rbx = t298;

    // 0x1412d8afd: add rbx, rsi
    rbx = t299;

    // 0x1412d8b0a: mov rdi, r10
    rdi = v7784;

    // 0x1412d8b0d: imul rdi, rsi
    rdi = t300;

    // 0x1412d8b11: add rdi, r11
    rdi = t301;

    // 0x1412d8b14: mov r11, rsi
    r11 = v7800;

    // 0x1412d8b1a: imul rsi, r10
    rsi = t302;

    // 0x1412d8b28: imul r10, r14
    r10 = t303;

    // 0x1412d8b2c: imul rbx, r15
    rbx = t304;

    // 0x1412d8b30: sub r11, rbx
    r11 = t305;

    // 0x1412d8b33: add rbx, r10
    rbx = t306;

    // 0x1412d8b36: add rdi, r11
    rdi = t307;

    // 0x1412d8b39: mov rax, r9
    rax = v7394;

    // 0x1412d8b3c: imul rdi, r9
    rdi = t308;

    // 0x1412d8b40: sub r11, rdi
    r11 = t309;

    // 0x1412d8b43: add rbx, rdi
    rbx = t310;

    // 0x1412d8b46: add rsi, r11
    rsi = t311;

    // 0x1412d8b4d: sub rsi, r11
    rsi = v7885;

    // 0x1412d8b50: add rbx, r11
    rbx = v7877;

    // 0x1412d8b53: add rbx, r14
    rbx = t312;

    // 0x1412d8b5a: mov r9, r12
    r9 = v7578;

    // 0x1412d8b5d: add rbx, rsi
    rbx = v7913;

    // 0x1412d8b60: mov r10, r15
    r10 = v7330;

    // 0x1412d8b63: mov r13, r15
    r13 = v7330;

    // 0x1412d8b66: mov r14, qword ptr [rbp - 0x108]
    r14 = v3806;

    // 0x1412d8b6d: imul r10, r14
    r10 = t313;

    // 0x1412d8b7b: imul rsi, r10
    rsi = t314;

    // 0x1412d8b89: imul rdi, r10
    rdi = t315;

    // 0x1412d8b8d: mov r11, rdi
    r11 = v7953;

    // 0x1412d8b90: sub r11, r14
    r11 = t316;

    // 0x1412d8b93: mov r12, qword ptr [rbp - 0x100]
    r12 = v3911;

    // 0x1412d8b9a: add r12, r11
    r12 = t317;

    // 0x1412d8b9d: imul r12, rax
    r12 = t318;

    // 0x1412d8ba1: mov r10, qword ptr [rbp - 0x20]
    r10 = v6101;

    // 0x1412d8ba5: or r10, rcx
    r10 = v7552;

    // 0x1412d8ba8: sub rdi, r12
    rdi = t319;

    // 0x1412d8baf: add r11, qword ptr [rbp - 0x110]
    r11 = t320;

    // 0x1412d8bb6: add rsi, r14
    rsi = t321;

    // 0x1412d8bb9: sub r11, r12
    r11 = t322;

    // 0x1412d8bbc: add rsi, r12
    rsi = t323;

    // 0x1412d8bbf: sub r11, rdi
    r11 = v8018;

    // 0x1412d8bc2: add rsi, rdi
    rsi = v8026;

    // 0x1412d8bc5: mov r15, qword ptr [rbp - 0x50]
    r15 = v7076;

    // 0x1412d8bcd: add rsi, r11
    rsi = v8042;

    // 0x1412d8bda: mov r11, qword ptr [rbp - 0x130]
    r11 = v2820;

    // 0x1412d8be1: imul rdi, r11
    rdi = t324;

    // 0x1412d8bef: add r11, r10
    r11 = t325;

    // 0x1412d8bf2: mov r14, r13
    r14 = v7937;

    // 0x1412d8bf5: or r14, rax
    r14 = t326;

    // 0x1412d8bf8: imul r14, r11
    r14 = t327;

    // 0x1412d8bfc: sub rdi, r14
    rdi = t328;

    // 0x1412d8bff: add rdi, r10
    rdi = t329;

    // 0x1412d8c06: sub r11, r14
    r11 = t330;

    // 0x1412d8c09: sub r11, rdi
    r11 = v8115;

    // 0x1412d8c10: add rdi, r14
    rdi = v8091;

    // 0x1412d8c1d: add rax, rdi
    rax = t331;

    // 0x1412d8c20: add rax, r11
    rax = v8145;

    // 0x1412d8c23: mov r10, qword ptr [rbp - 0x118]
    r10 = v3821;

    // 0x1412d8c2a: sub r10, qword ptr [rbp - 0x138]
    r10 = t332;

    // 0x1412d8c3b: add rdi, r10
    rdi = t333;

    // 0x1412d8c3e: imul rdi, qword ptr [rbp - 8]
    rdi = t334;

    // 0x1412d8c43: add rdi, qword ptr [rbp - 0x140]
    rdi = t335;

    // 0x1412d8c4d: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4854;

    // 0x1412d8c5b: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x1412d8c62: mov r10, qword ptr [rbp - 0x18]
    r10 = v6673;

    // 0x1412d8c6a: mov r11, qword ptr [rbp - 0x70]
    r11 = v7151;

    // 0x1412d8c73: mov r11, qword ptr [rbp - 0x78]
    r11 = v7186;

    // 0x1412d8c81: mov r8, qword ptr [rbp - 0x28]
    r8 = v7580;

    // 0x1412d8c92: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7763;

    // 0x1412d8cc2: mov rax, qword ptr [rbp - 0x48]
    rax = v5914;

    // 0x1412d8cc6: not al
    rax = t336;

    // 0x1412d8cc8: movzx eax, al
    rax = t337;

    // 0x1412d8ccb: and r9d, eax
    r9 = t338;

    // 0x1412d8cce: or r9, rcx
    r9 = v8353;

    // 0x1412d8cdb: imul rax, r9
    rax = t339;

    // 0x1412d8cf0: add rdx, rax
    rdx = t340;

    // 0x1412d8d0d: imul r8, r13
    r8 = t341;

    // 0x1412d8d1b: imul r13, rax
    r13 = t342;

    // 0x1412d8d29: add rax, r13
    rax = t343;

    // 0x1412d8d2c: imul rax, qword ptr [rbp - 0x68]
    rax = t344;

    // 0x1412d8d31: sub r13, rax
    r13 = t345;

    // 0x1412d8d38: sub r13, rcx
    r13 = v8438;

    // 0x1412d8d3b: mov rdi, rcx
    rdi = v8446;

    // 0x1412d8d48: add rdx, r13
    rdx = t346;

    // 0x1412d8d50: sub r13, rdx
    r13 = v8450;

    // 0x1412d8d5d: add rsi, r13
    rsi = t347;

    // 0x1412d8d64: mov rcx, r8
    rcx = v8414;

    // 0x1412d8d67: add rcx, qword ptr [rbp - 0x88]
    rcx = t348;

    // 0x1412d8d6e: add rcx, rax
    rcx = t349;

    // 0x1412d8d71: add rcx, rdi
    rcx = v8506;

    // 0x1412d8d74: add rcx, rdx
    rcx = v8514;

    // 0x1412d8d77: add rcx, rsi
    rcx = v8522;

    // 0x1412d8d84: add rax, rcx
    rax = t350;

    // 0x1412d8d87: add rax, r10
    rax = t351;

    // 0x1412d8d91: pop rbp
    rbp = v2057;

    // 0x140454e01: mov rsp, r12
    rsp = v8209;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8224;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8237;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7450;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8261;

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
    r9 = v7623;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8285;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7927;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8056;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8153;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8185;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140233e83: mov rdi, r9
    rdi = v8612;

    // 0x140233e86: mov rsi, rdx
    rsi = v8638;

    // 0x140233e89: mov rax, rcx
    rax = v8582;

    // 0x140233e96: mov r9, rcx
    r9 = v8582;

    // 0x140233e99: imul r9, rdx
    r9 = t352;

    // 0x140233e9d: mov r14, r9
    r14 = v8726;

    // 0x140233ea0: shr r14, 0x20
    r14 = t353;

    // 0x140233ea4: mov rcx, r9
    rcx = v8726;

    // 0x140233ea7: shr rcx, 0x3c
    rcx = t354;

    // 0x140233eab: shr r14, cl
    r14 = t355;

    // 0x140233eae: mov rbx, qword ptr [rsp + 0x70]
    rbx = v5583;

    // 0x140233eb3: xor r14, r9
    r14 = t356;

    // 0x140233eb6: imul r14, rdx
    r14 = t357;

    // 0x140233eba: xor r14, rax
    r14 = t358;

    // 0x140233ec1: or rbx, qword ptr [rsp + 0x78]
    rbx = v6088;

    // 0x140233ed0: imul rdx, r14
    rdx = t359;

    // 0x140233ede: xor rcx, rax
    rcx = t360;

    // 0x140233ee1: xor rcx, rdx
    rcx = t361;

    // 0x140233eee: imul rax, r14
    rax = t362;

    // 0x140233ef9: sub r9, rax
    r9 = t363;

    // 0x140233efc: mov rdx, r8
    rdx = v8588;

    // 0x140233eff: mov r8, rbx
    r8 = v8782;

    // 0x140233f02: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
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
    *(uint8_t*)0x7fff001fee77 = t371;
    *(uint8_t*)0x7fff001fee76 = t372;
    *(uint8_t*)0x7fff001fee75 = t373;
    *(uint8_t*)0x7fff001fee74 = t374;
    *(uint8_t*)0x7fff001fee73 = t375;
    *(uint8_t*)0x7fff001fee72 = t376;
    *(uint8_t*)0x7fff001fee71 = t377;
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
    *(uint8_t*)0x7fff001fee97 = t378;
    *(uint8_t*)0x7fff001fee96 = t379;
    *(uint8_t*)0x7fff001fee95 = t380;
    *(uint8_t*)0x7fff001fee94 = t381;
    *(uint8_t*)0x7fff001fee93 = t382;
    *(uint8_t*)0x7fff001fee92 = t383;
    *(uint8_t*)0x7fff001fee91 = t384;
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
    *(uint8_t*)0x7fff001feecf = t385;
    *(uint8_t*)0x7fff001feece = t386;
    *(uint8_t*)0x7fff001feecd = t387;
    *(uint8_t*)0x7fff001feecc = t388;
    *(uint8_t*)0x7fff001feecb = t389;
    *(uint8_t*)0x7fff001feeca = t390;
    *(uint8_t*)0x7fff001feec9 = t391;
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
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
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
    *(uint8_t*)0x7fff001fef2f = t399;
    *(uint8_t*)0x7fff001fef2e = t400;
    *(uint8_t*)0x7fff001fef2d = t401;
    *(uint8_t*)0x7fff001fef2c = t402;
    *(uint8_t*)0x7fff001fef2b = t403;
    *(uint8_t*)0x7fff001fef2a = t404;
    *(uint8_t*)0x7fff001fef29 = t405;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t406;
    *(uint8_t*)0x7fff001fef3e = t407;
    *(uint8_t*)0x7fff001fef3d = t408;
    *(uint8_t*)0x7fff001fef3c = t409;
    *(uint8_t*)0x7fff001fef3b = t410;
    *(uint8_t*)0x7fff001fef3a = t411;
    *(uint8_t*)0x7fff001fef39 = t412;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t413;
    *(uint8_t*)0x7fff001fef46 = t414;
    *(uint8_t*)0x7fff001fef45 = t415;
    *(uint8_t*)0x7fff001fef44 = t416;
    *(uint8_t*)0x7fff001fef43 = t417;
    *(uint8_t*)0x7fff001fef42 = t418;
    *(uint8_t*)0x7fff001fef41 = t419;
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
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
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
    *(uint8_t*)0x7fff001fef97 = t427;
    *(uint8_t*)0x7fff001fef96 = t428;
    *(uint8_t*)0x7fff001fef95 = t429;
    *(uint8_t*)0x7fff001fef94 = t430;
    *(uint8_t*)0x7fff001fef93 = t431;
    *(uint8_t*)0x7fff001fef92 = t432;
    *(uint8_t*)0x7fff001fef91 = t433;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t434;
    *(uint8_t*)0x7fff001fef9e = t435;
    *(uint8_t*)0x7fff001fef9d = t436;
    *(uint8_t*)0x7fff001fef9c = t437;
    *(uint8_t*)0x7fff001fef9b = t438;
    *(uint8_t*)0x7fff001fef9a = t439;
    *(uint8_t*)0x7fff001fef99 = t440;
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
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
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

    // 0x14044d709: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428c99b9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428c99c7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1428c99dc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1412d7bd5: push rbp
    *(uint8_t*)0x7fff001fee37 = t420;
    *(uint8_t*)0x7fff001fee36 = t421;
    *(uint8_t*)0x7fff001fee35 = t422;
    *(uint8_t*)0x7fff001fee34 = t423;
    *(uint8_t*)0x7fff001fee33 = t424;
    *(uint8_t*)0x7fff001fee32 = t425;
    *(uint8_t*)0x7fff001fee31 = t426;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412d7be8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x1412d7c14: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xf4;
    *(uint8_t*)0x7fff001fecfe = 0x90;
    *(uint8_t*)0x7fff001fecfd = 0x6f;
    *(uint8_t*)0x7fff001fecfc = 0xb2;
    *(uint8_t*)0x7fff001fecfb = 0xdf;
    *(uint8_t*)0x7fff001fecfa = 0xeb;
    *(uint8_t*)0x7fff001fecf9 = 0x87;
    *(uint64_t*)0x7fff001fecf8 = v2833;

    // 0x1412d7c28: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v2854;

    // 0x1412d7c3f: mov eax, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x1412d7c51: and eax, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x1412d7c56: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t450;
    *(uint8_t*)0x7fff001fed06 = t451;
    *(uint8_t*)0x7fff001fed05 = t452;
    *(uint8_t*)0x7fff001fed04 = t453;
    *(uint8_t*)0x7fff001fed03 = t454;
    *(uint8_t*)0x7fff001fed02 = t455;
    *(uint8_t*)0x7fff001fed01 = t456;
    *(uint64_t*)0x7fff001fed00 = v2820;

    // 0x1412d7c67: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2818;

    // 0x1412d7c74: cmp r9d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x1412d7c7c: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412d7c85: mov r9d, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x1412d7c8b: add r9d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x1412d7ca3: and r11d, r9d
    *(bytes<0>*)<sym> = t460;

    // 0x1412d7cb4: add r8d, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x1412d7cba: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t462;

    // 0x1412d7cc5: and r14d, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x1412d7ccb: cmp ecx, r11d
    *(bytes<0>*)<sym> = t464;

    // 0x1412d7cd2: or r8d, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x1412d7cda: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412d7cec: add r8d, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x1412d7d73: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3357;

    // 0x1412d7d84: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t467;
    *(uint8_t*)0x7fff001fedee = t468;
    *(uint8_t*)0x7fff001feded = t469;
    *(uint8_t*)0x7fff001fedec = t470;
    *(uint8_t*)0x7fff001fedeb = t471;
    *(uint8_t*)0x7fff001fedea = t472;
    *(uint8_t*)0x7fff001fede9 = t473;
    *(uint64_t*)0x7fff001fede8 = v3225;

    // 0x1412d7daa: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t474;
    *(uint8_t*)0x7fff001fedfe = t475;
    *(uint8_t*)0x7fff001fedfd = t476;
    *(uint8_t*)0x7fff001fedfc = t477;
    *(uint8_t*)0x7fff001fedfb = t478;
    *(uint8_t*)0x7fff001fedfa = t479;
    *(uint8_t*)0x7fff001fedf9 = t480;
    *(uint64_t*)0x7fff001fedf8 = v3330;

    // 0x1412d7dc1: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3466;

    // 0x1412d7e0d: cmp r11, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x1412d7e14: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3570;

    // 0x1412d7e23: and ecx, edi
    *(bytes<0>*)<sym> = t482;

    // 0x1412d7e38: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe3b26d6cb24be6b4;

    // 0x1412d7e67: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xd7;
    *(uint8_t*)0x7fff001fed3e = 0xd3;
    *(uint8_t*)0x7fff001fed3d = 0xd4;
    *(uint8_t*)0x7fff001fed3c = 0xeb;
    *(uint8_t*)0x7fff001fed3b = 0xc5;
    *(uint8_t*)0x7fff001fed3a = 0x8d;
    *(uint8_t*)0x7fff001fed39 = 0x2b;
    *(uint64_t*)0x7fff001fed38 = v3650;

    // 0x1412d7e7e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3670;

    // 0x1412d7e85: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x1412d7e90: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x9d;
    *(uint8_t*)0x7fff001feda6 = 0xd;
    *(uint8_t*)0x7fff001feda5 = 0xb3;
    *(uint8_t*)0x7fff001feda4 = 0xc8;
    *(uint8_t*)0x7fff001feda3 = 0xa7;
    *(uint8_t*)0x7fff001feda2 = 0x98;
    *(uint8_t*)0x7fff001feda1 = 0xde;
    *(uint64_t*)0x7fff001feda0 = v3702;

    // 0x1412d7e9c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t483;
    *(uint8_t*)0x7fff001fedc6 = t484;
    *(uint8_t*)0x7fff001fedc5 = t485;
    *(uint8_t*)0x7fff001fedc4 = t486;
    *(uint8_t*)0x7fff001fedc3 = t487;
    *(uint8_t*)0x7fff001fedc2 = t488;
    *(uint8_t*)0x7fff001fedc1 = t489;
    *(uint64_t*)0x7fff001fedc0 = v3715;

    // 0x1412d7ea5: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t490;
    *(uint8_t*)0x7fff001fedbe = t491;
    *(uint8_t*)0x7fff001fedbd = t492;
    *(uint8_t*)0x7fff001fedbc = t493;
    *(uint8_t*)0x7fff001fedbb = t494;
    *(uint8_t*)0x7fff001fedba = t495;
    *(uint8_t*)0x7fff001fedb9 = t496;
    *(uint64_t*)0x7fff001fedb8 = v3728;

    // 0x1412d7eae: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3741;

    // 0x1412d7eb7: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t497;
    *(uint8_t*)0x7fff001fee0e = t498;
    *(uint8_t*)0x7fff001fee0d = t499;
    *(uint8_t*)0x7fff001fee0c = t500;
    *(uint8_t*)0x7fff001fee0b = t501;
    *(uint8_t*)0x7fff001fee0a = t502;
    *(uint8_t*)0x7fff001fee09 = t503;
    *(uint64_t*)0x7fff001fee08 = v3754;

    // 0x1412d7ec3: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t504;
    *(uint8_t*)0x7fff001fed76 = t505;
    *(uint8_t*)0x7fff001fed75 = t506;
    *(uint8_t*)0x7fff001fed74 = t507;
    *(uint8_t*)0x7fff001fed73 = t508;
    *(uint8_t*)0x7fff001fed72 = t509;
    *(uint8_t*)0x7fff001fed71 = t510;
    *(uint64_t*)0x7fff001fed70 = v3767;

    // 0x1412d7ed2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3780;

    // 0x1412d7ee1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t511;
    *(uint8_t*)0x7fff001fed46 = t512;
    *(uint8_t*)0x7fff001fed45 = t513;
    *(uint8_t*)0x7fff001fed44 = t514;
    *(uint8_t*)0x7fff001fed43 = t515;
    *(uint8_t*)0x7fff001fed42 = t516;
    *(uint8_t*)0x7fff001fed41 = t517;
    *(uint64_t*)0x7fff001fed40 = v3793;

    // 0x1412d7ef0: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t518;
    *(uint8_t*)0x7fff001fed2e = t519;
    *(uint8_t*)0x7fff001fed2d = t520;
    *(uint8_t*)0x7fff001fed2c = t521;
    *(uint8_t*)0x7fff001fed2b = t522;
    *(uint8_t*)0x7fff001fed2a = t523;
    *(uint8_t*)0x7fff001fed29 = t524;
    *(uint64_t*)0x7fff001fed28 = v3806;

    // 0x1412d7f07: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t525;
    *(uint8_t*)0x7fff001fed1e = t526;
    *(uint8_t*)0x7fff001fed1d = t527;
    *(uint8_t*)0x7fff001fed1c = t528;
    *(uint8_t*)0x7fff001fed1b = t529;
    *(uint8_t*)0x7fff001fed1a = t530;
    *(uint8_t*)0x7fff001fed19 = t531;
    *(uint64_t*)0x7fff001fed18 = v3821;

    // 0x1412d7f16: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xdf;
    *(uint8_t*)0x7fff001fed26 = 0xa0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x2e;
    *(uint8_t*)0x7fff001fed23 = 0x8e;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0x7f;
    *(uint64_t*)0x7fff001fed20 = v3834;

    // 0x1412d7f25: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t532;
    *(uint8_t*)0x7fff001fedb6 = t533;
    *(uint8_t*)0x7fff001fedb5 = t534;
    *(uint8_t*)0x7fff001fedb4 = t535;
    *(uint8_t*)0x7fff001fedb3 = t536;
    *(uint8_t*)0x7fff001fedb2 = t537;
    *(uint8_t*)0x7fff001fedb1 = t538;
    *(uint64_t*)0x7fff001fedb0 = v3847;

    // 0x1412d7f29: mov qword ptr [rdi + r8], rbx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v3678;

    // 0x1412d7f6c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t539;
    *(uint8_t*)0x7fff001fed36 = t540;
    *(uint8_t*)0x7fff001fed35 = t541;
    *(uint8_t*)0x7fff001fed34 = t542;
    *(uint8_t*)0x7fff001fed33 = t543;
    *(uint8_t*)0x7fff001fed32 = t544;
    *(uint8_t*)0x7fff001fed31 = t545;
    *(uint64_t*)0x7fff001fed30 = v3911;

    // 0x1412d7f84: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3952;

    // 0x1412d7fca: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4040;

    // 0x1412d8007: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4127;

    // 0x1412d8012: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4153;

    // 0x1412d8020: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t546;
    *(uint8_t*)0x7fff001fedce = t547;
    *(uint8_t*)0x7fff001fedcd = t548;
    *(uint8_t*)0x7fff001fedcc = t549;
    *(uint8_t*)0x7fff001fedcb = t550;
    *(uint8_t*)0x7fff001fedca = t551;
    *(uint8_t*)0x7fff001fedc9 = t552;
    *(uint64_t*)0x7fff001fedc8 = v3599;

    // 0x1412d802d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t553;
    *(uint8_t*)0x7fff001fee16 = t554;
    *(uint8_t*)0x7fff001fee15 = t555;
    *(uint8_t*)0x7fff001fee14 = t556;
    *(uint8_t*)0x7fff001fee13 = t557;
    *(uint8_t*)0x7fff001fee12 = t558;
    *(uint8_t*)0x7fff001fee11 = t559;
    *(uint64_t*)0x7fff001fee10 = v4197;

    // 0x1412d8035: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4216;

    // 0x1412d8039: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3618;

    // 0x1412d8064: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412d806b: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1412d8092: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412d80be: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4449;

    // 0x1412d80ed: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t560;
    *(uint8_t*)0x7fff001fed7e = t561;
    *(uint8_t*)0x7fff001fed7d = t562;
    *(uint8_t*)0x7fff001fed7c = t563;
    *(uint8_t*)0x7fff001fed7b = t564;
    *(uint8_t*)0x7fff001fed7a = t565;
    *(uint8_t*)0x7fff001fed79 = t566;
    *(uint64_t*)0x7fff001fed78 = v4500;

    // 0x1412d8118: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x23;
    *(uint8_t*)0x7fff001fed81 = 0x3e;
    *(uint64_t*)0x7fff001fed80 = v4546;

    // 0x1412d81cb: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4752;

    // 0x1412d81d7: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xbf;
    *(uint8_t*)0x7fff001fed55 = 0xed;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xbe;
    *(uint8_t*)0x7fff001fed52 = 0xed;
    *(uint8_t*)0x7fff001fed51 = 0xdf;
    *(uint64_t*)0x7fff001fed50 = v4774;

    // 0x1412d821d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xb1;
    *(uint8_t*)0x7fff001fed5e = 0x7a;
    *(uint8_t*)0x7fff001fed5d = 0xaa;
    *(uint8_t*)0x7fff001fed5c = 0x36;
    *(uint8_t*)0x7fff001fed5b = 0xa9;
    *(uint8_t*)0x7fff001fed5a = 0xe7;
    *(uint8_t*)0x7fff001fed59 = 0x6b;
    *(uint64_t*)0x7fff001fed58 = v4854;

    // 0x1412d822e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4876;

    // 0x1412d823f: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3873;

    // 0x1412d8266: mov edi, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x1412d826e: and edi, r8d
    *(bytes<0>*)<sym> = t568;

    // 0x1412d8271: mov ebx, eax
    *(bytes<0>*)<sym> = t569;

    // 0x1412d8273: and ebx, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x1412d827a: add eax, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1412d8283: and eax, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x1412d828e: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412d8297: add ecx, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x1412d829c: and ebx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x1412d82a1: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412d82aa: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412d82b7: add r11d, edx
    *(bytes<0>*)<sym> = t573;

    // 0x1412d82bc: test eax, eax
    *(bytes<0>*)<sym> = v4992;

    // 0x1412d82c1: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t574;

    // 0x1412d82c9: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t575;

    // 0x1412d82d6: and r10d, edx
    *(bytes<0>*)<sym> = t576;

    // 0x1412d82d9: or ebx, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x1412d8300: lea edi, [rbx + r11]
    *(bytes<0>*)<sym> = t578;

    // 0x1412d8304: dec edi
    *(bytes<0>*)<sym> = t579;

    // 0x1412d831a: shr edi, 0xd
    *(bytes<0>*)<sym> = t580;

    // 0x1412d831d: and edi, 1
    *(bytes<0>*)<sym> = t581;

    // 0x1412d8349: mov ebx, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x1412d8441: mov qword ptr [rdi + r12], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5583;

    // 0x1412d8551: movzx edx, r8b
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x1412d8555: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t585;
    *(uint8_t*)0x7fff001fedee = t586;
    *(uint8_t*)0x7fff001feded = t587;
    *(uint8_t*)0x7fff001fedec = t588;
    *(uint8_t*)0x7fff001fedeb = t589;
    *(uint8_t*)0x7fff001fedea = t590;
    *(uint8_t*)0x7fff001fede9 = t591;
    *(uint64_t*)0x7fff001fede8 = v5914;

    // 0x1412d8560: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t592;
    *(uint8_t*)0x7fff001fee26 = t593;
    *(uint8_t*)0x7fff001fee25 = t594;
    *(uint8_t*)0x7fff001fee24 = t595;
    *(uint8_t*)0x7fff001fee23 = t589;
    *(uint8_t*)0x7fff001fee22 = t590;
    *(uint8_t*)0x7fff001fee21 = t591;
    *(uint64_t*)0x7fff001fee20 = v5929;

    // 0x1412d8591: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t596;
    *(uint8_t*)0x7fff001fedfe = t597;
    *(uint8_t*)0x7fff001fedfd = t598;
    *(uint8_t*)0x7fff001fedfc = t599;
    *(uint8_t*)0x7fff001fedfb = t600;
    *(uint8_t*)0x7fff001fedfa = t601;
    *(uint8_t*)0x7fff001fedf9 = t602;
    *(uint64_t*)0x7fff001fedf8 = v5971;

    // 0x1412d85ac: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6007;

    // 0x1412d85f6: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v6088;

    // 0x1412d85fd: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6101;

    // 0x1412d862f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6733a29af9685832;

    // 0x1412d863a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6186;

    // 0x1412d8742: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6489;

    // 0x1412d87c0: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t603;
    *(uint8_t*)0x7fff001fee1e = t604;
    *(uint8_t*)0x7fff001fee1d = t605;
    *(uint8_t*)0x7fff001fee1c = t606;
    *(uint8_t*)0x7fff001fee1b = t607;
    *(uint8_t*)0x7fff001fee1a = t608;
    *(uint8_t*)0x7fff001fee19 = t609;
    *(uint64_t*)0x7fff001fee18 = v6673;

    // 0x1412d87cb: mov esi, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x1412d87d2: and esi, edi
    *(bytes<0>*)<sym> = t611;

    // 0x1412d87d4: mov eax, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x1412d87d6: and eax, 0xd0be9d
    *(bytes<0>*)<sym> = t612;

    // 0x1412d87db: add eax, eax
    *(bytes<0>*)<sym> = t613;

    // 0x1412d87dd: lea r8d, [rcx + 0x1d0be9d]
    *(bytes<0>*)<sym> = t614;

    // 0x1412d87e4: and r8d, edi
    *(bytes<0>*)<sym> = t615;

    // 0x1412d87e7: neg eax
    *(bytes<0>*)<sym> = t616;

    // 0x1412d87e9: lea r11d, [rcx + rax]
    *(bytes<0>*)<sym> = t617;

    // 0x1412d87ed: add r11d, 0x1d0be9d
    *(bytes<0>*)<sym> = t618;

    // 0x1412d87f4: and r11d, edi
    *(bytes<0>*)<sym> = t619;

    // 0x1412d87fe: mov edx, eax
    *(bytes<0>*)<sym> = t620;

    // 0x1412d8800: and edx, edi
    *(bytes<0>*)<sym> = t621;

    // 0x1412d880f: and edi, 0x8483cf
    *(bytes<0>*)<sym> = t622;

    // 0x1412d8817: cmp r11d, r8d
    *(bytes<0>*)<sym> = t623;

    // 0x1412d881d: cmp r8d, esi
    *(bytes<0>*)<sym> = t624;

    // 0x1412d8820: adc eax, 0x4241e7
    *(bytes<0>*)<sym> = t625;

    // 0x1412d8827: sub esi, edi
    *(bytes<0>*)<sym> = t626;

    // 0x1412d8829: sub esi, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x1412d8835: and r8d, r9d
    *(bytes<0>*)<sym> = t628;

    // 0x1412d8843: and ecx, 0x3e82
    *(bytes<0>*)<sym> = t629;

    // 0x1412d8849: and eax, r9d
    *(bytes<0>*)<sym> = t630;

    // 0x1412d884c: add edi, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x1412d884e: neg edi
    *(bytes<0>*)<sym> = t632;

    // 0x1412d8853: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t633;

    // 0x1412d885d: and r9d, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x1412d8862: cmp r8d, eax
    *(bytes<0>*)<sym> = t635;

    // 0x1412d887e: mov qword ptr [rbx + r8], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x3e;
    *(uint64_t*)0x7fff001ff008 = v6977;

    // 0x1412d8882: or edi, r9d
    *(bytes<0>*)<sym> = t636;

    // 0x1412d8885: or edi, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x1412d8887: cmp eax, edx
    *(bytes<0>*)<sym> = t638;

    // 0x1412d888d: sub esi, edi
    *(bytes<0>*)<sym> = t639;

    // 0x1412d888f: add esi, 0x1f41
    *(bytes<0>*)<sym> = t640;

    // 0x1412d88bb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7076;

    // 0x1412d88e2: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t641;
    *(uint8_t*)0x7fff001fee2e = t642;
    *(uint8_t*)0x7fff001fee2d = t643;
    *(uint8_t*)0x7fff001fee2c = t644;
    *(uint8_t*)0x7fff001fee2b = t645;
    *(uint8_t*)0x7fff001fee2a = t646;
    *(uint8_t*)0x7fff001fee29 = t647;
    *(uint64_t*)0x7fff001fee28 = v7119;

    // 0x1412d88e9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t648;
    *(uint8_t*)0x7fff001fedc6 = t649;
    *(uint8_t*)0x7fff001fedc5 = t650;
    *(uint8_t*)0x7fff001fedc4 = t651;
    *(uint8_t*)0x7fff001fedc3 = t652;
    *(uint8_t*)0x7fff001fedc2 = t653;
    *(uint8_t*)0x7fff001fedc1 = t654;
    *(uint64_t*)0x7fff001fedc0 = v7151;

    // 0x1412d88ff: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t655;
    *(uint8_t*)0x7fff001fedbe = t656;
    *(uint8_t*)0x7fff001fedbd = t657;
    *(uint8_t*)0x7fff001fedbc = t658;
    *(uint8_t*)0x7fff001fedbb = t659;
    *(uint8_t*)0x7fff001fedba = t660;
    *(uint8_t*)0x7fff001fedb9 = t661;
    *(uint64_t*)0x7fff001fedb8 = v7186;

    // 0x1412d8925: cmp edx, esi
    *(bytes<0>*)<sym> = 0x128;

    // 0x1412d893a: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412d8a3e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t662;
    *(uint8_t*)0x7fff001fee0e = t663;
    *(uint8_t*)0x7fff001fee0d = t664;
    *(uint8_t*)0x7fff001fee0c = t665;
    *(uint8_t*)0x7fff001fee0b = t666;
    *(uint8_t*)0x7fff001fee0a = t667;
    *(uint8_t*)0x7fff001fee09 = t668;
    *(uint64_t*)0x7fff001fee08 = v7580;

    // 0x1412d8ae4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7763;

    // 0x1412d8c66: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t669;
    *(uint8_t*)0x7fff001fee46 = t670;
    *(uint8_t*)0x7fff001fee45 = t671;
    *(uint8_t*)0x7fff001fee44 = t672;
    *(uint8_t*)0x7fff001fee43 = t673;
    *(uint8_t*)0x7fff001fee42 = t674;
    *(uint8_t*)0x7fff001fee41 = t675;
    *(uint64_t*)0x7fff001fee40 = v8211;

    // 0x1412d8c6e: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t676;
    *(uint8_t*)0x7fff001fee4e = t677;
    *(uint8_t*)0x7fff001fee4d = t678;
    *(uint8_t*)0x7fff001fee4c = t679;
    *(uint8_t*)0x7fff001fee4b = t680;
    *(uint8_t*)0x7fff001fee4a = t681;
    *(uint8_t*)0x7fff001fee49 = t682;
    *(uint64_t*)0x7fff001fee48 = v8224;

    // 0x1412d8c77: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t683;
    *(uint8_t*)0x7fff001fee76 = t684;
    *(uint8_t*)0x7fff001fee75 = t685;
    *(uint8_t*)0x7fff001fee74 = t686;
    *(uint8_t*)0x7fff001fee73 = t687;
    *(uint8_t*)0x7fff001fee72 = t688;
    *(uint8_t*)0x7fff001fee71 = t689;
    *(uint64_t*)0x7fff001fee70 = v8237;

    // 0x1412d8c7c: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t690;
    *(uint8_t*)0x7fff001fee8e = t691;
    *(uint8_t*)0x7fff001fee8d = t692;
    *(uint8_t*)0x7fff001fee8c = t693;
    *(uint8_t*)0x7fff001fee8b = t694;
    *(uint8_t*)0x7fff001fee8a = t695;
    *(uint8_t*)0x7fff001fee89 = t696;
    *(uint64_t*)0x7fff001fee88 = v7450;

    // 0x1412d8c85: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t697;
    *(uint8_t*)0x7fff001fee96 = t698;
    *(uint8_t*)0x7fff001fee95 = t699;
    *(uint8_t*)0x7fff001fee94 = t700;
    *(uint8_t*)0x7fff001fee93 = t701;
    *(uint8_t*)0x7fff001fee92 = t702;
    *(uint8_t*)0x7fff001fee91 = t703;
    *(uint64_t*)0x7fff001fee90 = v8261;

    // 0x1412d8c8a: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t704;
    *(uint8_t*)0x7fff001fef2e = t705;
    *(uint8_t*)0x7fff001fef2d = t706;
    *(uint8_t*)0x7fff001fef2c = t707;
    *(uint8_t*)0x7fff001fef2b = t708;
    *(uint8_t*)0x7fff001fef2a = t709;
    *(uint8_t*)0x7fff001fef29 = t710;
    *(uint64_t*)0x7fff001fef28 = v7623;

    // 0x1412d8c96: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8285;

    // 0x1412d8c9e: mov qword ptr [r12 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t711;
    *(uint8_t*)0x7fff001fef3e = t712;
    *(uint8_t*)0x7fff001fef3d = t713;
    *(uint8_t*)0x7fff001fef3c = t714;
    *(uint8_t*)0x7fff001fef3b = t715;
    *(uint8_t*)0x7fff001fef3a = t716;
    *(uint8_t*)0x7fff001fef39 = t717;
    *(uint64_t*)0x7fff001fef38 = v7927;

    // 0x1412d8ca6: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t718;
    *(uint8_t*)0x7fff001fef46 = t719;
    *(uint8_t*)0x7fff001fef45 = t720;
    *(uint8_t*)0x7fff001fef44 = t721;
    *(uint8_t*)0x7fff001fef43 = t722;
    *(uint8_t*)0x7fff001fef42 = t723;
    *(uint8_t*)0x7fff001fef41 = t724;
    *(uint64_t*)0x7fff001fef40 = v8056;

    // 0x1412d8cae: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t725;
    *(uint8_t*)0x7fff001fef66 = t726;
    *(uint8_t*)0x7fff001fef65 = t727;
    *(uint8_t*)0x7fff001fef64 = t728;
    *(uint8_t*)0x7fff001fef63 = t729;
    *(uint8_t*)0x7fff001fef62 = t730;
    *(uint8_t*)0x7fff001fef61 = t731;
    *(uint64_t*)0x7fff001fef60 = v8153;

    // 0x1412d8cb6: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v8185;

    // 0x1412d8cc8: movzx eax, al
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x1412d8ccb: and r9d, eax
    *(bytes<0>*)<sym> = t741;

    // 0x1412d8cf3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t742;
    *(uint8_t*)0x7fff001fefde = t743;
    *(uint8_t*)0x7fff001fefdd = t744;
    *(uint8_t*)0x7fff001fefdc = t745;
    *(uint8_t*)0x7fff001fefdb = t746;
    *(uint8_t*)0x7fff001fefda = t747;
    *(uint8_t*)0x7fff001fefd9 = t748;
    *(uint64_t*)0x7fff001fefd8 = v8383;

    // 0x140454e04: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x140454e09;

    // 0x140454e11: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x140454e15;

    // 0x140233e7a: push r14
    *(uint8_t*)0x7fff001feff7 = t749;
    *(uint8_t*)0x7fff001feff6 = t750;
    *(uint8_t*)0x7fff001feff5 = t751;
    *(uint8_t*)0x7fff001feff4 = t752;
    *(uint8_t*)0x7fff001feff3 = t753;
    *(uint8_t*)0x7fff001feff2 = t754;
    *(uint8_t*)0x7fff001feff1 = t755;
    *(uint64_t*)0x7fff001feff0 = v8594;

    // 0x140233e7c: push rsi
    *(uint8_t*)0x7fff001fefef = t756;
    *(uint8_t*)0x7fff001fefee = t757;
    *(uint8_t*)0x7fff001fefed = t758;
    *(uint8_t*)0x7fff001fefec = t759;
    *(uint8_t*)0x7fff001fefeb = t760;
    *(uint8_t*)0x7fff001fefea = t761;
    *(uint8_t*)0x7fff001fefe9 = t762;
    *(uint64_t*)0x7fff001fefe8 = v8602;

    // 0x140233e7d: push rdi
    *(uint8_t*)0x7fff001fefe7 = t763;
    *(uint8_t*)0x7fff001fefe6 = t764;
    *(uint8_t*)0x7fff001fefe5 = t765;
    *(uint8_t*)0x7fff001fefe4 = t766;
    *(uint8_t*)0x7fff001fefe3 = t767;
    *(uint8_t*)0x7fff001fefe2 = t768;
    *(uint8_t*)0x7fff001fefe1 = t769;
    *(uint64_t*)0x7fff001fefe0 = v8634;

    // 0x140233e7e: push rbx
    *(uint8_t*)0x7fff001fefdf = t770;
    *(uint8_t*)0x7fff001fefde = t771;
    *(uint8_t*)0x7fff001fefdd = t772;
    *(uint8_t*)0x7fff001fefdc = t773;
    *(uint8_t*)0x7fff001fefdb = t774;
    *(uint8_t*)0x7fff001fefda = t775;
    *(uint8_t*)0x7fff001fefd9 = t776;
    *(uint64_t*)0x7fff001fefd8 = v8632;

    // 0x140233f02: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x23;
    *(uint8_t*)0x7fff001fefa9 = 0x3f;
    *(uint64_t*)0x7fff001fefa8 = 0x140233f05;

    // 0xb5cc581820177052: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t777;
    *(uint8_t*)0x7ec54abbef31b9a0 = t777;

    // 0xb5cc581820177054: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t778;
    *(uint8_t*)0x7ec54abbef31b9a0 = t778;

    // 0xb5cc581820177056: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t779;
    *(uint8_t*)0x7ec54abbef31b9a0 = t779;

    // 0xb5cc581820177058: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t780;
    *(uint8_t*)0x7ec54abbef31b9a0 = t780;

    // 0xb5cc58182017705a: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t781;
    *(uint8_t*)0x7ec54abbef31b9a0 = t781;

    // 0xb5cc58182017705c: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t782;
    *(uint8_t*)0x7ec54abbef31b9a0 = t782;

    // 0xb5cc58182017705e: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t783;
    *(uint8_t*)0x7ec54abbef31b9a0 = t783;

    // 0xb5cc581820177060: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t784;
    *(uint8_t*)0x7ec54abbef31b9a0 = t784;

    // 0xb5cc581820177062: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t785;
    *(uint8_t*)0x7ec54abbef31b9a0 = t785;

    // 0xb5cc581820177064: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t786;
    *(uint8_t*)0x7ec54abbef31b9a0 = t786;

    // 0xb5cc581820177066: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t787;
    *(uint8_t*)0x7ec54abbef31b9a0 = t787;

    // 0xb5cc581820177068: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t788;
    *(uint8_t*)0x7ec54abbef31b9a0 = t788;

    // 0xb5cc58182017706a: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t789;
    *(uint8_t*)0x7ec54abbef31b9a0 = t789;

    // 0xb5cc58182017706c: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t790;
    *(uint8_t*)0x7ec54abbef31b9a0 = t790;

    // 0xb5cc58182017706e: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t791;
    *(uint8_t*)0x7ec54abbef31b9a0 = t791;

    // 0xb5cc581820177070: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t792;
    *(uint8_t*)0x7ec54abbef31b9a0 = t792;

    // 0xb5cc581820177072: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t793;
    *(uint8_t*)0x7ec54abbef31b9a0 = t793;

    // 0xb5cc581820177074: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t794;
    *(uint8_t*)0x7ec54abbef31b9a0 = t794;

    // 0xb5cc581820177076: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t795;
    *(uint8_t*)0x7ec54abbef31b9a0 = t795;

    // 0xb5cc581820177078: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t796;
    *(uint8_t*)0x7ec54abbef31b9a0 = t796;

    // 0xb5cc58182017707a: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t797;
    *(uint8_t*)0x7ec54abbef31b9a0 = t797;

    // 0xb5cc58182017707c: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t798;
    *(uint8_t*)0x7ec54abbef31b9a0 = t798;

    // 0xb5cc58182017707e: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t799;
    *(uint8_t*)0x7ec54abbef31b9a0 = t799;

    // 0xb5cc581820177080: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t800;
    *(uint8_t*)0x7ec54abbef31b9a0 = t800;

    // 0xb5cc581820177082: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t801;
    *(uint8_t*)0x7ec54abbef31b9a0 = t801;

    // 0xb5cc581820177084: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t802;
    *(uint8_t*)0x7ec54abbef31b9a0 = t802;

    // 0xb5cc581820177086: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t803;
    *(uint8_t*)0x7ec54abbef31b9a0 = t803;

    // 0xb5cc581820177088: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t804;
    *(uint8_t*)0x7ec54abbef31b9a0 = t804;

    // 0xb5cc58182017708a: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t805;
    *(uint8_t*)0x7ec54abbef31b9a0 = t805;

    // 0xb5cc58182017708c: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t806;
    *(uint8_t*)0x7ec54abbef31b9a0 = t806;

    // 0xb5cc58182017708e: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t807;
    *(uint8_t*)0x7ec54abbef31b9a0 = t807;

    // 0xb5cc581820177090: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t808;
    *(uint8_t*)0x7ec54abbef31b9a0 = t808;

    // 0xb5cc581820177092: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t809;
    *(uint8_t*)0x7ec54abbef31b9a0 = t809;

    // 0xb5cc581820177094: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t810;
    *(uint8_t*)0x7ec54abbef31b9a0 = t810;

    // 0xb5cc581820177096: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t811;
    *(uint8_t*)0x7ec54abbef31b9a0 = t811;

    // 0xb5cc581820177098: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t812;
    *(uint8_t*)0x7ec54abbef31b9a0 = t812;

    // 0xb5cc58182017709a: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t813;
    *(uint8_t*)0x7ec54abbef31b9a0 = t813;

    // 0xb5cc58182017709c: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t814;
    *(uint8_t*)0x7ec54abbef31b9a0 = t814;

    // 0xb5cc58182017709e: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t815;
    *(uint8_t*)0x7ec54abbef31b9a0 = t815;

    // 0xb5cc5818201770a0: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t816;
    *(uint8_t*)0x7ec54abbef31b9a0 = t816;

    // 0xb5cc5818201770a2: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t817;
    *(uint8_t*)0x7ec54abbef31b9a0 = t817;

    // 0xb5cc5818201770a4: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t818;
    *(uint8_t*)0x7ec54abbef31b9a0 = t818;

    // 0xb5cc5818201770a6: add byte ptr [rax], al
    *(uint8_t*)0x7ec54abbef31b9a0 = t819;
    *(uint8_t*)0x7ec54abbef31b9a0 = t819;
```
