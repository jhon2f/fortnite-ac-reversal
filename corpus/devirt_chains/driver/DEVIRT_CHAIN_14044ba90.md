# Devirtualized pseudocode — chain driver_14044ba90

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044ba90` |
| seed | `0xf0c92db3d9f38c19` |
| insns_emulated | `3843` |
| expected_insns | `1186` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2989181089e893ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1099 |
| raw mem_writes | 6587 |
| stmts after lifting | 2580 |
| constant-only writes before fold | 1284 |
| constant-only writes after fold  | 1284 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 692 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x2989181089e87f88
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2989181089e893d0
```

## CSE common sub-expressions

```
    t1 = (v2947 - v2818)
    t2 = (v2957 - v2835)
    t3 = (v2967 + v2959)
    t4 = (v2835 + v2818)
    t5 = (v2999 + v2995)
    t6 = (v3158 + v3194)
    t7 = (v3243 * v3106)
    t8 = zext<?>(v3249)
    t9 = zext<?>(v3252)
   t10 = zext<?>(v3260)
   t11 = zext<?>(v3263)
   t12 = (v3289 >> 0x18)
   t13 = zext<?>(v3298)
   t14 = zext<?>(v3301)
   t15 = concat(0x0, (((~(v3320) & ~(v3324)) == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3328)
   t17 = (v3331 << 0x18)
   t18 = (v3264 | v3341)
   t19 = zext<?>(v3355)
   t20 = (v3381 >> 0x30)
   t21 = zext<?>(v3390)
   t22 = concat(0x0, (((~(v3408) & ~(v3412)) == 1) ? 0x1 : 0x0))
   t23 = concat(0x0, ((v3428 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3432)
   t25 = zext<?>(v3440)
   t26 = zext<?>(v3448)
   t27 = (v3449 << 0x30)
   t28 = (v3348 & v3464)
   t29 = (v3466 | v3457)
   t30 = (v3480 - v3473)
   t31 = (v2949 - v3502)
   t32 = (v3540 - v3536)
   t33 = (v3556 + v3548)
   t34 = (v3502 + v2818)
   t35 = (v3566 + v3536)
   t36 = (v3574 + v3582)
   t37 = zext<?>(v3598)
   t38 = zext<?>(v3603)
   t39 = concat(0x0, (((~(v3642) & ~(v3646)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3650)
   t41 = zext<?>(v3659)
   t42 = (v3660 << 0x18)
   t43 = (v3604 | v3670)
   t44 = zext<?>(v3691)
   t45 = zext<?>(v3700)
   t46 = concat(0x0, (((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, ((v3737 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3741)
   t49 = zext<?>(v3749)
   t50 = zext<?>(v3757)
   t51 = (v3677 & v3766)
   t52 = (v3758 << 0x30)
   t53 = (v3768 | v3775)
   t54 = (v3894 - v3782)
   t55 = (v4316 * v3106)
   t56 = (v4324 ^ v4322)
   t57 = (v4328 * v4322)
   t58 = (v4339 >> 0x3c)
   t59 = (v4348 >> 0x20)
   t60 = (v4350 >> (zext<64>(extract<7:0>(v4341)) & 0x3f))
   t61 = (v4357 ^ v4335)
   t62 = (v4373 ^ v4371)
   t63 = (v4377 * v4371)
   t64 = (v4388 >> 0x3c)
   t65 = (v4397 >> 0x20)
   t66 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
   t67 = (v4364 * v4322)
   t68 = (v4406 ^ v4384)
   t69 = (v4417 * v4371)
   t70 = (v4413 ^ v4424)
   t71 = (v4435 ^ v4428)
   t72 = concat(0x0, ((v4449 == 0) ? 0x1 : 0x0))
   t73 = (v4477 ^ v4464)
   t74 = (v4479 * v4464)
   t75 = (v4490 >> 0x3c)
   t76 = (v4499 >> 0x20)
   t77 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t78 = (v4508 ^ v4486)
   t79 = (v4524 * v4464)
   t80 = (v4531 ^ v4424)
   t81 = (v4553 ^ v4546)
   t82 = concat(0x0, ((v4567 == 0) ? 0x1 : 0x0))
   t83 = (v4562 | v4444)
   t84 = concat(0x0, ((v4594 == 1) ? 0x1 : 0x0))
   t85 = (v4600 ^ v4598)
   t86 = (v4602 * v4598)
   t87 = (v4613 >> 0x3c)
   t88 = (v4622 >> 0x20)
   t89 = (v4624 >> (zext<64>(extract<7:0>(v4615)) & 0x3f))
   t90 = (v4631 ^ v4609)
   t91 = (v4638 * v4598)
   t92 = (v4645 ^ v4424)
   t93 = concat(0x0, ((v4671 == 0) ? 0x1 : 0x0))
   t94 = concat(0x0, ((v4671 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4690)
   t96 = (v4709 + v4711)
   t97 = (v4713 + v4702)
   t98 = (v4308 * v4691)
   t99 = (v4758 - v4740)
  t100 = (v4740 + v4275)
  t101 = (v4823 - v4746)
  t102 = (v4825 + v4816)
  t103 = (v4841 + v4833)
  t104 = (v4882 * v4744)
  t105 = (v4750 - v4901)
  t106 = (v4711 - v4275)
  t107 = (v4926 + v4919)
  t108 = (v4934 - v4901)
  t109 = (v4901 + v4275)
  t110 = (v4950 + v4913)
  t111 = (v4942 - v4913)
  t112 = (v4979 + v4971)
  t113 = (v5019 * v4744)
  t114 = (v5060 + v5036)
  t115 = (v5089 - v5076)
  t116 = (v5105 + v5097)
  t117 = (v5123 - v5139)
  t118 = (v5143 - v5076)
  t119 = (v5131 + v5076)
  t120 = (v5159 + v5139)
  t121 = (v5688 - v5690)
  t122 = (v5690 + v3173)
  t123 = (v5708 + v5700)
  t124 = (v5692 + v5670)
  t125 = (v5710 + v5772)
  t126 = (v6182 ^ v6180)
  t127 = (v6184 * v6180)
  t128 = (v6195 >> 0x3c)
  t129 = (v6204 >> 0x20)
  t130 = (v6206 >> (zext<64>(extract<7:0>(v6197)) & 0x3f))
  t131 = (v6213 ^ v6191)
  t132 = (v6238 * v6180)
  t133 = (v6245 ^ v4424)
  t134 = zext<?>(v6260)
  t135 = (v6249 - v6321)
  t136 = (v6337 + v6329)
  t137 = (v6351 ^ v6347)
  t138 = (v6353 * v6347)
  t139 = (v6364 >> 0x3c)
  t140 = (v6373 >> 0x20)
  t141 = (v6375 >> (zext<64>(extract<7:0>(v6366)) & 0x3f))
  t142 = (v6339 * v6261)
  t143 = (v6389 + v6321)
  t144 = (v6382 ^ v6360)
  t145 = (v6401 * v6347)
  t146 = (v6414 ^ v6412)
  t147 = (v6416 * v6412)
  t148 = (v6427 >> 0x3c)
  t149 = (v6436 >> 0x20)
  t150 = (v6438 >> (zext<64>(extract<7:0>(v6429)) & 0x3f))
  t151 = (v6445 ^ v6423)
  t152 = (v6452 * v6412)
  t153 = (v6408 ^ v6459)
  t154 = (v6472 ^ v6470)
  t155 = (v6476 * v6470)
  t156 = (v6487 >> 0x3c)
  t157 = (v6496 >> 0x20)
  t158 = (v6498 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
  t159 = (v6512 ^ v6463)
  t160 = (v6505 ^ v6483)
  t161 = (v6521 * v6470)
  t162 = (v6528 ^ v6459)
  t163 = (v6539 ^ v6532)
  t164 = (v6559 - v6393)
  t165 = (v6541 | v6514)
  t166 = concat(0x7b6f05, ((v6591 == 1) ? 0x1 : 0x0))
  t167 = concat(0x7b6f05, (((v6591 == 1) ? 0x1 : 0x0) & 0x1))
  t168 = (v6604 ^ v6602)
  t169 = (v6606 * v6602)
  t170 = (v6617 >> 0x3c)
  t171 = (v6626 >> 0x20)
  t172 = (v6628 >> (zext<64>(extract<7:0>(v6619)) & 0x3f))
  t173 = (v6635 ^ v6613)
  t174 = (v6642 * v6602)
  t175 = (v6649 ^ v6459)
  t176 = concat(0x0, ((v6668 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6675)
  t178 = zext<?>(v6678)
  t179 = (v6699 ^ v6697)
  t180 = (v6701 * v6697)
  t181 = (v6712 >> 0x3c)
  t182 = (v6721 >> 0x20)
  t183 = (v6723 >> (zext<64>(extract<7:0>(v6714)) & 0x3f))
  t184 = (v6730 ^ v6708)
  t185 = (v6737 * v6697)
  t186 = (v6744 ^ v6459)
  t187 = (v6748 - v6393)
  t188 = (v6755 - v6582)
  t189 = (v6771 + v6763)
  t190 = (v6785 ^ v6781)
  t191 = (v6787 * v6781)
  t192 = (v6798 >> 0x3c)
  t193 = (v6807 >> 0x20)
  t194 = (v6809 >> (zext<64>(extract<7:0>(v6800)) & 0x3f))
  t195 = (v6816 ^ v6794)
  t196 = (v6832 ^ v6830)
  t197 = (v6836 * v6830)
  t198 = (v6847 >> 0x3c)
  t199 = (v6856 >> 0x20)
  t200 = (v6858 >> (zext<64>(extract<7:0>(v6849)) & 0x3f))
  t201 = (v6823 * v6781)
  t202 = (v6865 ^ v6843)
  t203 = (v6876 * v6830)
  t204 = (v6883 ^ v6872)
  t205 = (v6896 ^ v6894)
  t206 = (v6898 * v6894)
  t207 = (v6909 >> 0x3c)
  t208 = (v6918 >> 0x20)
  t209 = (v6920 >> (zext<64>(extract<7:0>(v6911)) & 0x3f))
  t210 = (v6934 ^ v6887)
  t211 = (v6927 ^ v6905)
  t212 = (v6943 * v6894)
  t213 = (v6950 ^ v6872)
  t214 = (v6961 ^ v6954)
  t215 = (v6963 | v6936)
  t216 = (v6979 ^ v6977)
  t217 = (v6981 * v6977)
  t218 = (v6992 >> 0x3c)
  t219 = (v7001 >> 0x20)
  t220 = (v7003 >> (zext<64>(extract<7:0>(v6994)) & 0x3f))
  t221 = (v7010 ^ v6988)
  t222 = (v7017 * v6977)
  t223 = (v7024 ^ v6872)
  t224 = (v7035 ^ v7028)
  t225 = (v6773 * v6679)
  t226 = (v6582 + v7044)
  t227 = (v7059 + v6393)
  t228 = (v7069 - v7061)
  t229 = (v7037 | v6970)
  t230 = concat(0x0, ((v7108 == 1) ? 0x1 : 0x0))
  t231 = (v7116 ^ v7114)
  t232 = (v7118 * v7114)
  t233 = (v7129 >> 0x3c)
  t234 = (v7138 >> 0x20)
  t235 = (v7140 >> (zext<64>(extract<7:0>(v7131)) & 0x3f))
  t236 = (v7147 ^ v7125)
  t237 = (v7161 * v7114)
  t238 = (v7168 ^ v6872)
  t239 = (v7179 - v6393)
  t240 = (v7181 - v6582)
  t241 = (v7189 - v7044)
  t242 = (v7213 + v7205)
  t243 = (v7061 + v7223)
  t244 = (v7233 + v7247)
  t245 = (v7330 - v7324)
  t246 = (v7340 * v7348)
  t247 = (v7354 - v7338)
  t248 = (v7338 + v7350)
  t249 = (v7356 - v7350)
  t250 = (v7350 + v7324)
  t251 = (v7320 - v7380)
  t252 = (v7364 + v7398)
  t253 = (v7388 - v7398)
  t254 = (v7442 | v4569)
  t255 = (v7640 - v7634)
  t256 = (v7648 * v7348)
  t257 = (v7656 + v7634)
  t258 = -(v7660)
  t259 = (v7691 + v5670)
  t260 = (v7172 + v7717)
  t261 = (v7789 - v7749)
  t262 = (v7813 + v7805)
  t263 = (v7874 * v7348)
  t264 = (v7864 - v7884)
  t265 = (v7907 + v7899)
  t266 = (v7899 - v7919)
  t267 = (v7942 + v7934)
  t268 = (v7944 * v7952)
  t269 = (v7934 - v7954)
  t270 = (v7977 + v7969)
  t271 = (v8010 + v8002)
  t272 = (v8070 | v8063)
  t273 = (v8079 | v7952)
  t274 = (v7681 - v8092)
  t275 = (v8125 * v8081)
  t276 = (v8133 | v8081)
  t277 = (v8153 | v7882)
  t278 = (v8160 | v8081)
  t279 = (v8183 * v8176)
  t280 = (v8185 + v7402)
  t281 = (v8223 + v8225)
  t282 = (v8227 + v8235)
  t283 = (v8245 - v8225)
  t284 = (v8247 - v8235)
  t285 = (v8265 + v8263)
  t286 = (v8275 | v8072)
  t287 = (v8267 * v8277)
  t288 = (v8284 + v8237)
  t289 = (v8296 - v8298)
  t290 = (v8300 * v8167)
  t291 = (v8312 - v8298)
  t292 = (v8314 - v8308)
  t293 = (v8330 + v8322)
  t294 = (v8340 + v8308)
  t295 = (v8298 + v8344)
  t296 = -(v8344)
  t297 = (v8360 * v8176)
  t298 = (v8368 + v8352)
  t299 = (v8402 - v8404)
  t300 = (v8414 + v8406)
  t301 = (v8416 * v8277)
  t302 = (v8430 + v8424)
  t303 = (v8457 + v8092)
  t304 = (v8459 + v8129)
  t305 = (v8117 - v8129)
  t306 = (v8510 + v8520)
  t307 = (v8530 - v8520)
  t308 = (v8532 + v8516)
  t309 = (v8540 * v8167)
  t310 = (v8522 + v8548)
  t311 = (v8516 - v8548)
  t312 = (v8560 * v8135)
  t313 = (v8568 + v8552)
  t314 = (v8169 | v5950)
  t315 = (v8600 | v8593)
  t316 = (v8614 * v8607)
  t317 = (v8620 + v8616)
  t318 = (v8622 * v3132)
  t319 = (v8645 - v8647)
  t320 = (v8649 + v7529)
  t321 = (v8667 + v8665)
  t322 = (v8669 * v8167)
  t323 = (v8681 - v8647)
  t324 = (v8683 - v8677)
  t325 = (v8701 + v8699)
  t326 = (v8711 + v8677)
  t327 = (v8647 + v8715)
  t328 = -(v8715)
  t329 = (v8731 * v8176)
  t330 = (v8739 + v8723)
  t331 = (v8904 + v7884)
  t332 = (v8912 + v7919)
  t333 = (v8920 + v7954)
  t334 = (v8952 + v8944)
  t335 = (v8954 + v7257)
  t336 = extract<63:56>(v2048)
  t337 = extract<55:48>(v2048)
  t338 = extract<47:40>(v2048)
  t339 = extract<39:32>(v2048)
  t340 = extract<31:24>(v2048)
  t341 = extract<23:16>(v2048)
  t342 = extract<15:8>(v2048)
  t343 = extract<63:56>(v2050)
  t344 = extract<55:48>(v2050)
  t345 = extract<47:40>(v2050)
  t346 = extract<39:32>(v2050)
  t347 = extract<31:24>(v2050)
  t348 = extract<23:16>(v2050)
  t349 = extract<15:8>(v2050)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2058)
  t358 = extract<55:48>(v2058)
  t359 = extract<47:40>(v2058)
  t360 = extract<39:32>(v2058)
  t361 = extract<31:24>(v2058)
  t362 = extract<23:16>(v2058)
  t363 = extract<15:8>(v2058)
  t364 = extract<63:56>(v2056)
  t365 = extract<55:48>(v2056)
  t366 = extract<47:40>(v2056)
  t367 = extract<39:32>(v2056)
  t368 = extract<31:24>(v2056)
  t369 = extract<23:16>(v2056)
  t370 = extract<15:8>(v2056)
  t371 = extract<63:56>(v2051)
  t372 = extract<55:48>(v2051)
  t373 = extract<47:40>(v2051)
  t374 = extract<39:32>(v2051)
  t375 = extract<31:24>(v2051)
  t376 = extract<23:16>(v2051)
  t377 = extract<15:8>(v2051)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2055)
  t386 = extract<55:48>(v2055)
  t387 = extract<47:40>(v2055)
  t388 = extract<39:32>(v2055)
  t389 = extract<31:24>(v2055)
  t390 = extract<23:16>(v2055)
  t391 = extract<15:8>(v2055)
  t392 = extract<63:56>(v2057)
  t393 = extract<55:48>(v2057)
  t394 = extract<47:40>(v2057)
  t395 = extract<39:32>(v2057)
  t396 = extract<31:24>(v2057)
  t397 = extract<23:16>(v2057)
  t398 = extract<15:8>(v2057)
  t399 = extract<63:56>(v2403)
  t400 = extract<55:48>(v2403)
  t401 = extract<47:40>(v2403)
  t402 = extract<39:32>(v2403)
  t403 = extract<31:24>(v2403)
  t404 = extract<23:16>(v2403)
  t405 = extract<15:8>(v2403)
  t406 = extract<63:56>(v2059)
  t407 = extract<55:48>(v2059)
  t408 = extract<47:40>(v2059)
  t409 = extract<39:32>(v2059)
  t410 = extract<31:24>(v2059)
  t411 = extract<23:16>(v2059)
  t412 = extract<15:8>(v2059)
  t413 = extract<63:56>(v2049)
  t414 = extract<55:48>(v2049)
  t415 = extract<47:40>(v2049)
  t416 = extract<39:32>(v2049)
  t417 = extract<31:24>(v2049)
  t418 = extract<23:16>(v2049)
  t419 = extract<15:8>(v2049)
  t420 = extract<63:56>(v2805)
  t421 = extract<55:48>(v2805)
  t422 = extract<47:40>(v2805)
  t423 = extract<39:32>(v2805)
  t424 = extract<31:24>(v2805)
  t425 = extract<23:16>(v2805)
  t426 = extract<15:8>(v2805)
  t427 = extract<63:56>(v2818)
  t428 = extract<55:48>(v2818)
  t429 = extract<47:40>(v2818)
  t430 = extract<39:32>(v2818)
  t431 = extract<31:24>(v2818)
  t432 = extract<23:16>(v2818)
  t433 = extract<15:8>(v2818)
  t434 = extract<63:56>(v3015)
  t435 = extract<55:48>(v3015)
  t436 = extract<47:40>(v3015)
  t437 = extract<39:32>(v3015)
  t438 = extract<31:24>(v3015)
  t439 = extract<23:16>(v3015)
  t440 = extract<15:8>(v3015)
  t441 = extract<63:56>(v3041)
  t442 = extract<55:48>(v3041)
  t443 = extract<47:40>(v3041)
  t444 = extract<39:32>(v3041)
  t445 = extract<31:24>(v3041)
  t446 = extract<23:16>(v3041)
  t447 = extract<15:8>(v3041)
  t448 = extract<63:56>(v3080)
  t449 = extract<55:48>(v3080)
  t450 = extract<47:40>(v3080)
  t451 = extract<39:32>(v3080)
  t452 = extract<31:24>(v3080)
  t453 = extract<23:16>(v3080)
  t454 = extract<15:8>(v3080)
  t455 = extract<63:56>(v3106)
  t456 = extract<55:48>(v3106)
  t457 = extract<47:40>(v3106)
  t458 = extract<39:32>(v3106)
  t459 = extract<31:24>(v3106)
  t460 = extract<23:16>(v3106)
  t461 = extract<15:8>(v3106)
  t462 = extract<63:56>(v3119)
  t463 = extract<55:48>(v3119)
  t464 = extract<47:40>(v3119)
  t465 = extract<39:32>(v3119)
  t466 = extract<31:24>(v3119)
  t467 = extract<23:16>(v3119)
  t468 = extract<15:8>(v3119)
  t469 = extract<63:56>(v3132)
  t470 = extract<55:48>(v3132)
  t471 = extract<47:40>(v3132)
  t472 = extract<39:32>(v3132)
  t473 = extract<31:24>(v3132)
  t474 = extract<23:16>(v3132)
  t475 = extract<15:8>(v3132)
  t476 = extract<63:56>(v3145)
  t477 = extract<55:48>(v3145)
  t478 = extract<47:40>(v3145)
  t479 = extract<39:32>(v3145)
  t480 = extract<31:24>(v3145)
  t481 = extract<23:16>(v3145)
  t482 = extract<15:8>(v3145)
  t483 = extract<63:56>(v3213)
  t484 = extract<55:48>(v3213)
  t485 = extract<47:40>(v3213)
  t486 = extract<39:32>(v3213)
  t487 = extract<31:24>(v3213)
  t488 = extract<23:16>(v3213)
  t489 = extract<15:8>(v3213)
  t490 = extract<31:0>(v3245)
  t491 = (v3249 & 0xfffffc)
  t492 = (v3260 & 0xffffff)
  t493 = extract<31:0>(v3291)
  t494 = (v3298 & 0xffffff)
  t495 = -(v3263)
  t496 = extract<31:0>((v3326 + v3291))
  t497 = (v3328 & 0xffffff)
  t498 = extract<31:0>(v3383)
  t499 = -(v3355)
  t500 = (extract<31:0>(v3430) & extract<31:0>(v3326))
  t501 = (v3432 | extract<31:0>(v3414))
  t502 = (v3440 + v3390)
  t503 = (v3598 & 0xffffff)
  t504 = (v3252 - v3603)
  t505 = extract<31:0>(v3648)
  t506 = (extract<31:0>(v3291) + v3650)
  t507 = (v3659 & 0xffffff)
  t508 = (v3301 - v3700)
  t509 = (v3650 & 0xffffff)
  t510 = (extract<31:0>(v3739) & extract<31:0>(v3648))
  t511 = (v3741 | extract<31:0>(v3723))
  t512 = (v3749 + v3691)
  t513 = extract<63:56>(v3904)
  t514 = extract<55:48>(v3904)
  t515 = extract<47:40>(v3904)
  t516 = extract<39:32>(v3904)
  t517 = extract<31:24>(v3904)
  t518 = extract<23:16>(v3904)
  t519 = extract<15:8>(v3904)
  t520 = extract<63:56>(v4375)
  t521 = extract<55:48>(v4375)
  t522 = extract<47:40>(v4375)
  t523 = extract<39:32>(v4375)
  t524 = extract<31:24>(v4375)
  t525 = extract<23:16>(v4375)
  t526 = extract<15:8>(v4375)
  t527 = extract<63:56>(v4424)
  t528 = extract<55:48>(v4424)
  t529 = extract<47:40>(v4424)
  t530 = extract<39:32>(v4424)
  t531 = extract<31:24>(v4424)
  t532 = extract<23:16>(v4424)
  t533 = extract<15:8>(v4424)
  t534 = (v4649 - v4656)
  t535 = (extract<31:0>(v4688) & extract<31:0>(v4596))
  t536 = extract<63:56>(v4721)
  t537 = extract<55:48>(v4721)
  t538 = extract<47:40>(v4721)
  t539 = extract<39:32>(v4721)
  t540 = extract<31:24>(v4721)
  t541 = extract<23:16>(v4721)
  t542 = extract<15:8>(v4721)
  t543 = extract<63:56>(v4744)
  t544 = extract<55:48>(v4744)
  t545 = extract<47:40>(v4744)
  t546 = extract<39:32>(v4744)
  t547 = extract<31:24>(v4690)
  t548 = extract<23:16>(v4690)
  t549 = extract<15:8>(v4690)
  t550 = extract<63:56>(v4952)
  t551 = extract<55:48>(v4952)
  t552 = extract<47:40>(v4952)
  t553 = extract<39:32>(v4952)
  t554 = extract<31:24>(v4952)
  t555 = extract<23:16>(v4952)
  t556 = extract<15:8>(v4952)
  t557 = extract<63:56>(v4981)
  t558 = extract<55:48>(v4981)
  t559 = extract<47:40>(v4981)
  t560 = extract<39:32>(v4981)
  t561 = extract<31:24>(v4981)
  t562 = extract<23:16>(v4981)
  t563 = extract<15:8>(v4981)
  t564 = extract<63:56>(v5179)
  t565 = extract<55:48>(v5179)
  t566 = extract<47:40>(v5179)
  t567 = extract<39:32>(v5179)
  t568 = extract<31:24>(v5179)
  t569 = extract<23:16>(v5179)
  t570 = extract<15:8>(v5179)
  t571 = extract<63:56>(v5421)
  t572 = extract<55:48>(v5421)
  t573 = extract<47:40>(v5421)
  t574 = extract<39:32>(v5421)
  t575 = extract<31:24>(v5421)
  t576 = extract<23:16>(v5421)
  t577 = extract<15:8>(v5421)
  t578 = extract<63:56>(v5776)
  t579 = extract<55:48>(v5776)
  t580 = extract<47:40>(v5776)
  t581 = extract<39:32>(v5776)
  t582 = extract<31:24>(v5776)
  t583 = extract<23:16>(v5776)
  t584 = extract<15:8>(v5776)
  t585 = (v4690 & 0x1)
  t586 = extract<63:56>(v6261)
  t587 = extract<55:48>(v6261)
  t588 = extract<47:40>(v6261)
  t589 = extract<39:32>(v6261)
  t590 = extract<31:24>(v6260)
  t591 = extract<23:16>(v6260)
  t592 = extract<15:8>(v6260)
  t593 = (v6653 - v6660)
  t594 = (((v6591 == 1) ? 0x1 : 0x0) & 0x1)
  t595 = zext<?>(v6674)
  t596 = (extract<31:0>(v6672) & v6675)
  t597 = extract<63:56>(v6679)
  t598 = extract<55:48>(v6679)
  t599 = extract<47:40>(v6679)
  t600 = extract<39:32>(v6679)
  t601 = extract<31:24>(v6678)
  t602 = extract<23:16>(v6678)
  t603 = extract<15:8>(v6678)
  t604 = extract<63:56>(v7257)
  t605 = extract<55:48>(v7257)
  t606 = extract<47:40>(v7257)
  t607 = extract<39:32>(v7257)
  t608 = extract<31:24>(v7257)
  t609 = extract<23:16>(v7257)
  t610 = extract<15:8>(v7257)
  t611 = extract<63:56>(v7402)
  t612 = extract<55:48>(v7402)
  t613 = extract<47:40>(v7402)
  t614 = extract<39:32>(v7402)
  t615 = extract<31:24>(v7402)
  t616 = extract<23:16>(v7402)
  t617 = extract<15:8>(v7402)
  t618 = extract<63:56>(v7421)
  t619 = extract<55:48>(v7421)
  t620 = extract<47:40>(v7421)
  t621 = extract<39:32>(v7421)
  t622 = extract<31:24>(v7421)
  t623 = extract<23:16>(v7421)
  t624 = extract<15:8>(v7421)
  t625 = extract<63:56>(v7449)
  t626 = extract<55:48>(v7449)
  t627 = extract<47:40>(v7449)
  t628 = extract<39:32>(v7449)
  t629 = extract<31:24>(v7449)
  t630 = extract<23:16>(v7449)
  t631 = extract<15:8>(v7449)
  t632 = extract<63:56>(v7668)
  t633 = extract<55:48>(v7668)
  t634 = extract<47:40>(v7668)
  t635 = extract<39:32>(v7668)
  t636 = extract<31:24>(v7668)
  t637 = extract<23:16>(v7668)
  t638 = extract<15:8>(v7668)
  t639 = extract<63:56>(v7884)
  t640 = extract<55:48>(v7884)
  t641 = extract<47:40>(v7884)
  t642 = extract<39:32>(v7884)
  t643 = extract<31:24>(v7884)
  t644 = extract<23:16>(v7884)
  t645 = extract<15:8>(v7884)
  t646 = extract<63:56>(v7919)
  t647 = extract<55:48>(v7919)
  t648 = extract<47:40>(v7919)
  t649 = extract<39:32>(v7919)
  t650 = extract<31:24>(v7919)
  t651 = extract<23:16>(v7919)
  t652 = extract<15:8>(v7919)
  t653 = extract<63:56>(v7954)
  t654 = extract<55:48>(v7954)
  t655 = extract<47:40>(v7954)
  t656 = extract<39:32>(v7954)
  t657 = extract<31:24>(v7954)
  t658 = extract<23:16>(v7954)
  t659 = extract<15:8>(v7954)
  t660 = extract<63:56>(v8092)
  t661 = extract<55:48>(v8092)
  t662 = extract<47:40>(v8092)
  t663 = extract<39:32>(v8092)
  t664 = extract<31:24>(v8092)
  t665 = extract<23:16>(v8092)
  t666 = extract<15:8>(v8092)
  t667 = extract<63:56>(v8135)
  t668 = extract<55:48>(v8135)
  t669 = extract<47:40>(v8135)
  t670 = extract<39:32>(v8135)
  t671 = extract<31:24>(v8135)
  t672 = extract<23:16>(v8135)
  t673 = extract<15:8>(v8135)
  t674 = extract<63:56>(v8199)
  t675 = extract<55:48>(v8199)
  t676 = extract<47:40>(v8199)
  t677 = extract<39:32>(v8199)
  t678 = extract<31:24>(v8199)
  t679 = extract<23:16>(v8199)
  t680 = extract<15:8>(v8199)
  t681 = extract<63:56>(v8189)
  t682 = extract<55:48>(v8189)
  t683 = extract<47:40>(v8189)
  t684 = extract<39:32>(v8189)
  t685 = extract<31:24>(v8189)
  t686 = extract<23:16>(v8189)
  t687 = extract<15:8>(v8189)
  t688 = extract<63:56>(v8372)
  t689 = extract<55:48>(v8372)
  t690 = extract<47:40>(v8372)
  t691 = extract<39:32>(v8372)
  t692 = extract<31:24>(v8372)
  t693 = extract<23:16>(v8372)
  t694 = extract<15:8>(v8372)
  t695 = extract<63:56>(v8288)
  t696 = extract<55:48>(v8288)
  t697 = extract<47:40>(v8288)
  t698 = extract<39:32>(v8288)
  t699 = extract<31:24>(v8288)
  t700 = extract<23:16>(v8288)
  t701 = extract<15:8>(v8288)
  t702 = extract<63:56>(v8438)
  t703 = extract<55:48>(v8438)
  t704 = extract<47:40>(v8438)
  t705 = extract<39:32>(v8438)
  t706 = extract<31:24>(v8438)
  t707 = extract<23:16>(v8438)
  t708 = extract<15:8>(v8438)
  t709 = extract<63:56>(v8487)
  t710 = extract<55:48>(v8487)
  t711 = extract<47:40>(v8487)
  t712 = extract<39:32>(v8487)
  t713 = extract<31:24>(v8487)
  t714 = extract<23:16>(v8487)
  t715 = extract<15:8>(v8487)
  t716 = extract<63:56>(v8572)
  t717 = extract<55:48>(v8572)
  t718 = extract<47:40>(v8572)
  t719 = extract<39:32>(v8572)
  t720 = extract<31:24>(v8572)
  t721 = extract<23:16>(v8572)
  t722 = extract<15:8>(v8572)
  t723 = extract<63:56>(v8630)
  t724 = extract<55:48>(v8630)
  t725 = extract<47:40>(v8630)
  t726 = extract<39:32>(v8630)
  t727 = extract<31:24>(v8630)
  t728 = extract<23:16>(v8630)
  t729 = extract<15:8>(v8630)
  t730 = extract<63:56>(v8743)
  t731 = extract<55:48>(v8743)
  t732 = extract<47:40>(v8743)
  t733 = extract<39:32>(v8743)
  t734 = extract<31:24>(v8743)
  t735 = extract<23:16>(v8743)
  t736 = extract<15:8>(v8743)
  t737 = extract<7:0>(v9030)
  t738 = (0x2 * extract<7:0>(v9030))
  t739 = (0x3 * extract<7:0>(v9030))
  t740 = (0x4 * extract<7:0>(v9030))
  t741 = (0x5 * extract<7:0>(v9030))
  t742 = (0x6 * extract<7:0>(v9030))
  t743 = (0x7 * extract<7:0>(v9030))
  t744 = (0x8 * extract<7:0>(v9030))
  t745 = (0x9 * extract<7:0>(v9030))
  t746 = (0xa * extract<7:0>(v9030))
  t747 = (0xb * extract<7:0>(v9030))
  t748 = (0xc * extract<7:0>(v9030))
  t749 = (0xd * extract<7:0>(v9030))
  t750 = (0xe * extract<7:0>(v9030))
  t751 = (0xf * extract<7:0>(v9030))
  t752 = (0x10 * extract<7:0>(v9030))
  t753 = (0x11 * extract<7:0>(v9030))
  t754 = (0x12 * extract<7:0>(v9030))
  t755 = (0x13 * extract<7:0>(v9030))
  t756 = (0x14 * extract<7:0>(v9030))
  t757 = (0x15 * extract<7:0>(v9030))
  t758 = (0x16 * extract<7:0>(v9030))
  t759 = (0x17 * extract<7:0>(v9030))
  t760 = (0x18 * extract<7:0>(v9030))
  t761 = (0x19 * extract<7:0>(v9030))
  t762 = (0x1a * extract<7:0>(v9030))
  t763 = (0x1b * extract<7:0>(v9030))
  t764 = (0x1c * extract<7:0>(v9030))
  t765 = (0x1d * extract<7:0>(v9030))
  t766 = (0x1e * extract<7:0>(v9030))
  t767 = (0x1f * extract<7:0>(v9030))
  t768 = (0x20 * extract<7:0>(v9030))
  t769 = (0x21 * extract<7:0>(v9030))
  t770 = (0x22 * extract<7:0>(v9030))
  t771 = (0x23 * extract<7:0>(v9030))
  t772 = (0x24 * extract<7:0>(v9030))
  t773 = (0x25 * extract<7:0>(v9030))
  t774 = (0x26 * extract<7:0>(v9030))
  t775 = (0x27 * extract<7:0>(v9030))
  t776 = (0x28 * extract<7:0>(v9030))
  t777 = (0x29 * extract<7:0>(v9030))
  t778 = (0x2a * extract<7:0>(v9030))
  t779 = (0x2b * extract<7:0>(v9030))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420d7fb7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cd87b6: mov rbp, rsp
    rbp = v2770;

    // 0x141cd87c0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141cd87cb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141cd87d7: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x141cd87e3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141cd880b: mov r8, rsi
    r8 = v2859;

    // 0x141cd8840: mov rdi, rsi
    rdi = v2932;

    // 0x141cd8851: sub rdx, r9
    rdx = t1;

    // 0x141cd8854: mov rcx, rdx
    rcx = v2949;

    // 0x141cd8857: sub rcx, rax
    rcx = t2;

    // 0x141cd8864: add rsi, rcx
    rsi = t3;

    // 0x141cd8867: or rdi, r8
    rdi = v2861;

    // 0x141cd886e: imul rsi, rdi
    rsi = v2969;

    // 0x141cd8872: add rax, r9
    rax = t4;

    // 0x141cd8875: add rax, rsi
    rax = t5;

    // 0x141cd8878: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141cd8890: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141cd889f: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141cd88ab: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141cd88ba: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141cd88c9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141cd88d5: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141cd88e4: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141cd88f3: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141cd8902: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141cd8911: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141cd8952: add r9, rax
    r9 = t6;

    // 0x141cd896e: imul r9, rdi
    r9 = t7;

    // 0x141cd8972: mov r14d, r9d
    r14 = t8;

    // 0x141cd8975: and r14d, 0xfffffc
    r14 = t9;

    // 0x141cd897c: lea esi, [rcx + r9]
    rsi = t10;

    // 0x141cd8980: and esi, r15d
    rsi = t11;

    // 0x141cd8983: mov r8, rcx
    r8 = v3162;

    // 0x141cd8990: mov r11, r9
    r11 = v3245;

    // 0x141cd8993: shr r11, 0x18
    r11 = t12;

    // 0x141cd8997: mov r13d, r11d
    r13 = t13;

    // 0x141cd899a: and r13d, r15d
    r13 = t14;

    // 0x141cd89a7: seta dil
    rdi = t15;

    // 0x141cd89ab: lea ebx, [rdi + r11]
    rbx = t16;

    // 0x141cd89af: add r8d, ebx
    r8 = t16;

    // 0x141cd89b2: mov r15d, r8d
    r15 = t16;

    // 0x141cd89b5: shl r8, 0x18
    r8 = t17;

    // 0x141cd89b9: or rsi, r8
    rsi = t18;

    // 0x141cd89bc: and r15d, r10d
    r15 = t19;

    // 0x141cd89ca: mov r12, r9
    r12 = v3245;

    // 0x141cd89cd: shr r12, 0x30
    r12 = t20;

    // 0x141cd89d1: add ecx, r12d
    rcx = t21;

    // 0x141cd89da: seta r8b
    r8 = t22;

    // 0x141cd89e6: sete al
    rax = t23;

    // 0x141cd89e9: and eax, edi
    rax = t24;

    // 0x141cd89eb: or eax, r8d
    rax = t25;

    // 0x141cd89ee: add eax, ecx
    rax = t26;

    // 0x141cd89f0: shl rax, 0x30
    rax = t27;

    // 0x141cd89fe: and rsi, rcx
    rsi = t28;

    // 0x141cd8a01: or rsi, rax
    rsi = t29;

    // 0x141cd8a0b: sub rax, rsi
    rax = t30;

    // 0x141cd8a0e: mov r8, qword ptr [rbp - 8]
    r8 = v2977;

    // 0x141cd8a12: imul rax, r8
    rax = v3482;

    // 0x141cd8a23: mov r15, qword ptr [rbp - 0x30]
    r15 = v2831;

    // 0x141cd8a47: imul rdi, qword ptr [rbp - 0x18]
    rdi = v3528;

    // 0x141cd8a4c: sub rdx, rax
    rdx = t31;

    // 0x141cd8a4f: sub rdx, rdi
    rdx = t32;

    // 0x141cd8a5c: add rsi, rdx
    rsi = t33;

    // 0x141cd8a5f: add rax, qword ptr [rbp - 0x58]
    rax = t34;

    // 0x141cd8a63: add rax, rdi
    rax = t35;

    // 0x141cd8a66: imul rsi, qword ptr [rbp - 0x20]
    rsi = v3558;

    // 0x141cd8a6b: add rax, rsi
    rax = t36;

    // 0x141cd8a7c: lea r10d, [rax + r9]
    r10 = t37;

    // 0x141cd8a85: and r10d, ebx
    r10 = t38;

    // 0x141cd8a88: mov rdx, rax
    rdx = v3596;

    // 0x141cd8a8b: mov rdi, rax
    rdi = v3596;

    // 0x141cd8a9b: seta al
    rax = t39;

    // 0x141cd8a9e: add edx, eax
    rdx = t40;

    // 0x141cd8aa0: add r11d, edx
    r11 = t41;

    // 0x141cd8aa3: mov esi, r11d
    rsi = t41;

    // 0x141cd8aa6: shl r11, 0x18
    r11 = t42;

    // 0x141cd8aaa: or r10, r11
    r10 = t43;

    // 0x141cd8ab1: add edi, r12d
    rdi = t44;

    // 0x141cd8ab4: and esi, ebx
    rsi = t45;

    // 0x141cd8abb: seta bl
    rbx = t46;

    // 0x141cd8ac6: sete sil
    rsi = t47;

    // 0x141cd8aca: and esi, eax
    rsi = t48;

    // 0x141cd8acc: or esi, ebx
    rsi = t49;

    // 0x141cd8ace: add esi, edi
    rsi = t50;

    // 0x141cd8ada: and r10, rax
    r10 = t51;

    // 0x141cd8add: shl rsi, 0x30
    rsi = t52;

    // 0x141cd8ae1: or r10, rsi
    r10 = t53;

    // 0x141cd8b33: sub rax, r10
    rax = t54;

    // 0x141cd8b36: imul rax, r8
    rax = v3896;

    // 0x141cd8c13: mov r14, qword ptr [rbp - 0x10]
    r14 = v3054;

    // 0x141cd8c24: mov r9, qword ptr [rbp - 0x30]
    r9 = v2831;

    // 0x141cd8c45: imul rax, qword ptr [rbp - 0xf8]
    rax = t55;

    // 0x141cd8c57: mov rsi, rax
    rsi = v4318;

    // 0x141cd8c5a: mov r8, rax
    r8 = v4318;

    // 0x141cd8c5d: xor rsi, rdx
    rsi = t56;

    // 0x141cd8c60: imul rsi, rdx
    rsi = t57;

    // 0x141cd8c64: mov rcx, rsi
    rcx = v4335;

    // 0x141cd8c67: shr rcx, 0x3c
    rcx = t58;

    // 0x141cd8c6b: mov rax, rsi
    rax = v4335;

    // 0x141cd8c6e: shr rax, 0x20
    rax = t59;

    // 0x141cd8c72: shr rax, cl
    rax = t60;

    // 0x141cd8c75: xor rax, rsi
    rax = t61;

    // 0x141cd8c82: mov rdi, r8
    rdi = v4326;

    // 0x141cd8c85: mov rbx, r8
    rbx = v4326;

    // 0x141cd8c88: xor rdi, rsi
    rdi = t62;

    // 0x141cd8c8b: imul rdi, rsi
    rdi = t63;

    // 0x141cd8c8f: mov rcx, rdi
    rcx = v4384;

    // 0x141cd8c92: shr rcx, 0x3c
    rcx = t64;

    // 0x141cd8c96: mov r8, rdi
    r8 = v4384;

    // 0x141cd8c99: shr r8, 0x20
    r8 = t65;

    // 0x141cd8c9d: shr r8, cl
    r8 = t66;

    // 0x141cd8ca0: imul rax, rdx
    rax = t67;

    // 0x141cd8ca4: xor r8, rdi
    r8 = t68;

    // 0x141cd8ca7: imul r8, rsi
    r8 = t69;

    // 0x141cd8cab: xor rax, r8
    rax = t70;

    // 0x141cd8cba: xor rdx, rax
    rdx = t71;

    // 0x141cd8cbd: setne cl
    rcx = t72;

    // 0x141cd8cd2: mov rsi, rbx
    rsi = v4375;

    // 0x141cd8cd5: xor rsi, rax
    rsi = t73;

    // 0x141cd8cd8: imul rsi, rax
    rsi = t74;

    // 0x141cd8cdc: mov rcx, rsi
    rcx = v4486;

    // 0x141cd8cdf: shr rcx, 0x3c
    rcx = t75;

    // 0x141cd8ce3: mov rdi, rsi
    rdi = v4486;

    // 0x141cd8ce6: shr rdi, 0x20
    rdi = t76;

    // 0x141cd8cea: shr rdi, cl
    rdi = t77;

    // 0x141cd8ced: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3904;

    // 0x141cd8cf5: xor rdi, rsi
    rdi = t78;

    // 0x141cd8cf8: imul rdi, rax
    rdi = t79;

    // 0x141cd8d00: xor rdi, r8
    rdi = t80;

    // 0x141cd8d0f: xor rcx, rdi
    rcx = t81;

    // 0x141cd8d12: setne al
    rax = t82;

    // 0x141cd8d1e: or rcx, rdx
    rcx = t83;

    // 0x141cd8d21: sete al
    rax = t84;

    // 0x141cd8d2e: mov rsi, rbx
    rsi = v4375;

    // 0x141cd8d31: xor rsi, rdx
    rsi = t85;

    // 0x141cd8d34: imul rsi, rdx
    rsi = t86;

    // 0x141cd8d38: mov rcx, rsi
    rcx = v4609;

    // 0x141cd8d3b: shr rcx, 0x3c
    rcx = t87;

    // 0x141cd8d3f: mov rdi, rsi
    rdi = v4609;

    // 0x141cd8d42: shr rdi, 0x20
    rdi = t88;

    // 0x141cd8d46: shr rdi, cl
    rdi = t89;

    // 0x141cd8d49: xor rdi, rsi
    rdi = t90;

    // 0x141cd8d4c: imul rdi, rdx
    rdi = t91;

    // 0x141cd8d50: xor rdi, r8
    rdi = t92;

    // 0x141cd8d62: setne dl
    rdx = t93;

    // 0x141cd8d71: sete cl
    rcx = t94;

    // 0x141cd8d74: and ecx, eax
    rcx = t95;

    // 0x141cd8d80: mov r15, r9
    r15 = v4289;

    // 0x141cd8d90: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2818;

    // 0x141cd8d94: add rdx, rsi
    rdx = t96;

    // 0x141cd8d97: add rdx, rax
    rdx = t97;

    // 0x141cd8da1: imul r13, rcx
    r13 = t98;

    // 0x141cd8da5: mov rbx, rcx
    rbx = v4691;

    // 0x141cd8daf: mov rax, r8
    rax = v4746;

    // 0x141cd8db5: mov rcx, rax
    rcx = v4750;

    // 0x141cd8db8: sub rcx, r13
    rcx = t99;

    // 0x141cd8dbb: add r13, r11
    r13 = t100;

    // 0x141cd8dbe: mov r10, qword ptr [rbp - 8]
    r10 = v2977;

    // 0x141cd8dc2: imul rcx, r10
    rcx = v4760;

    // 0x141cd8ddc: mov rdi, rdx
    rdi = v4810;

    // 0x141cd8dec: mov rdx, rsi
    rdx = v4711;

    // 0x141cd8def: sub rdx, r8
    rdx = t101;

    // 0x141cd8df2: add rdx, rcx
    rdx = t102;

    // 0x141cd8dff: add rcx, rdx
    rcx = t103;

    // 0x141cd8e06: mov r9, rdi
    r9 = v4812;

    // 0x141cd8e32: imul rdx, rbx
    rdx = t104;

    // 0x141cd8e36: sub rax, rdx
    rax = t105;

    // 0x141cd8e39: imul rax, r10
    rax = v4905;

    // 0x141cd8e4a: sub rsi, r11
    rsi = t106;

    // 0x141cd8e4d: add rsi, rcx
    rsi = t107;

    // 0x141cd8e50: sub rsi, rdx
    rsi = t108;

    // 0x141cd8e53: lea rcx, [rdx + r11]
    rcx = t109;

    // 0x141cd8e57: add rcx, rax
    rcx = t110;

    // 0x141cd8e5e: sub rsi, rax
    rsi = t111;

    // 0x141cd8e6b: add rax, rsi
    rax = t112;

    // 0x141cd8e9f: imul rcx, rbx
    rcx = t113;

    // 0x141cd8ead: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3054;

    // 0x141cd8eba: add r11, rcx
    r11 = t114;

    // 0x141cd8ebd: imul r11, qword ptr [rbp - 0x18]
    r11 = v5068;

    // 0x141cd8ed2: sub rcx, r11
    rcx = t115;

    // 0x141cd8edf: add rdx, rcx
    rdx = t116;

    // 0x141cd8eeb: imul rdx, qword ptr [rbp - 0x20]
    rdx = v5107;

    // 0x141cd8ef0: sub rax, rdx
    rax = t117;

    // 0x141cd8ef3: sub rax, r11
    rax = t118;

    // 0x141cd8ef6: add rdi, r11
    rdi = t119;

    // 0x141cd8ef9: add rdi, rdx
    rdi = t120;

    // 0x141cd8f00: add rdi, rax
    rdi = v5167;

    // 0x141cd8f0c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3093;

    // 0x141cd8f10: mov r8, rsi
    r8 = v5200;

    // 0x141cd8f24: mov rax, r11
    rax = v5225;

    // 0x141cd8f32: mov rbx, r13
    rbx = v5238;

    // 0x141cd8f44: add rbx, rcx
    rbx = v5251;

    // 0x141cd8f47: mov r14, rbx
    r14 = v5266;

    // 0x141cd8f4a: add rbx, rax
    rbx = v5231;

    // 0x141cd8f67: mov rdx, rbx
    rdx = v5276;

    // 0x141cd8f6d: mov r15, rbx
    r15 = v5276;

    // 0x141cd8f70: add rbx, rax
    rbx = v5300;

    // 0x141cd8f73: add rdx, rdx
    rdx = v5304;

    // 0x141cd8f76: mov r10, rbx
    r10 = v5313;

    // 0x141cd8f79: sub rbx, rdx
    rbx = v5313;

    // 0x141cd8f8f: mov rcx, r9
    rcx = v4855;

    // 0x141cd8f96: mov r9, qword ptr [rbp - 0x88]
    r9 = v4981;

    // 0x141cd8fa1: mov rax, qword ptr [rbp - 0x30]
    rax = v2831;

    // 0x141cd8fbc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3213;

    // 0x141cd8fc0: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5419;

    // 0x141cd8fe8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3093;

    // 0x141cd9000: mov rsi, r12
    rsi = v5293;

    // 0x141cd901d: mov rdi, qword ptr [rbp - 8]
    rdi = v4952;

    // 0x141cd9057: mov r8, qword ptr [rbp - 0x90]
    r8 = v3194;

    // 0x141cd905e: mov rax, qword ptr [rbp - 0x28]
    rax = v5421;

    // 0x141cd9062: sub r8, rax
    r8 = t121;

    // 0x141cd9065: add rax, qword ptr [rbp - 0xa0]
    rax = t122;

    // 0x141cd9076: add rdi, rax
    rdi = t123;

    // 0x141cd9079: add r8, rsi
    r8 = t124;

    // 0x141cd9086: mov r15, qword ptr [rbp - 0x50]
    r15 = v3596;

    // 0x141cd908a: mov rdx, r15
    rdx = v5728;

    // 0x141cd908d: xor rdx, rax
    rdx = v5726;

    // 0x141cd9094: mov rcx, rdx
    rcx = v5739;

    // 0x141cd909b: mov rsi, rdx
    rsi = v5739;

    // 0x141cd90a2: shr rsi, cl
    rsi = v5754;

    // 0x141cd90a5: mov r13, qword ptr [rbp - 0x20]
    r13 = v2859;

    // 0x141cd90a9: mov rcx, r8
    rcx = v5718;

    // 0x141cd90ac: imul rcx, r13
    rcx = v5770;

    // 0x141cd90b0: add rdi, rcx
    rdi = t125;

    // 0x141cd90ba: mov rbx, rsi
    rbx = v5791;

    // 0x141cd90c7: mov rdx, r15
    rdx = v5728;

    // 0x141cd90ca: xor rdx, rax
    rdx = v5797;

    // 0x141cd90d1: mov rcx, rdx
    rcx = v5808;

    // 0x141cd90d8: mov r8, rdx
    r8 = v5808;

    // 0x141cd90ec: mov r9, r15
    r9 = v5728;

    // 0x141cd90ef: xor r9, rsi
    r9 = v5837;

    // 0x141cd90f6: mov rcx, r9
    rcx = v5848;

    // 0x141cd90fd: mov r10, r9
    r10 = v5848;

    // 0x141cd9152: mov r9, r15
    r9 = v5728;

    // 0x141cd9155: xor r9, rax
    r9 = v5963;

    // 0x141cd915c: mov rcx, r9
    rcx = v5974;

    // 0x141cd9163: mov r10, r9
    r10 = v5974;

    // 0x141cd9177: mov r11, qword ptr [rbp - 0x10]
    r11 = v5179;

    // 0x141cd91b4: mov rdi, r15
    rdi = v5728;

    // 0x141cd91b7: xor rdi, rdx
    rdi = v6081;

    // 0x141cd91be: mov rcx, rdi
    rcx = v6092;

    // 0x141cd91c5: mov r9, rdi
    r9 = v6092;

    // 0x141cd91f5: mov r8, rdx
    r8 = v6176;

    // 0x141cd9202: mov r9, qword ptr [rbp - 0x60]
    r9 = v4375;

    // 0x141cd9206: xor r9, rdx
    r9 = t126;

    // 0x141cd9209: imul r9, rdx
    r9 = t127;

    // 0x141cd920d: mov rcx, r9
    rcx = v6191;

    // 0x141cd9210: shr rcx, 0x3c
    rcx = t128;

    // 0x141cd9214: mov rdi, r9
    rdi = v6191;

    // 0x141cd9217: shr rdi, 0x20
    rdi = t129;

    // 0x141cd921b: shr rdi, cl
    rdi = t130;

    // 0x141cd9225: xor rdi, r9
    rdi = t131;

    // 0x141cd9228: imul rdi, rdx
    rdi = t132;

    // 0x141cd922c: xor rdi, qword ptr [rbp - 0x68]
    rdi = t133;

    // 0x141cd9230: mov r10, qword ptr [rbp - 0x40]
    r10 = v4744;

    // 0x141cd9234: mov rax, qword ptr [rbp - 0x18]
    rax = v2891;

    // 0x141cd9238: and r10d, eax
    r10 = t134;

    // 0x141cd9245: mov r12, qword ptr [rbp - 0x30]
    r12 = v2831;

    // 0x141cd9256: sub rax, rsi
    rax = v6294;

    // 0x141cd9260: imul rax, rcx
    rax = v6296;

    // 0x141cd9264: add rax, rsi
    rax = v6317;

    // 0x141cd9267: sub rdi, rax
    rdi = t135;

    // 0x141cd9274: add r11, rdi
    r11 = t136;

    // 0x141cd9281: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3132;

    // 0x141cd9288: mov r8, r9
    r8 = v6349;

    // 0x141cd928b: xor r8, rdi
    r8 = t137;

    // 0x141cd928e: imul r8, rdi
    r8 = t138;

    // 0x141cd9292: mov rcx, r8
    rcx = v6360;

    // 0x141cd9295: shr rcx, 0x3c
    rcx = t139;

    // 0x141cd9299: mov rdx, r8
    rdx = v6360;

    // 0x141cd929c: shr rdx, 0x20
    rdx = t140;

    // 0x141cd92a0: shr rdx, cl
    rdx = t141;

    // 0x141cd92a3: imul r11, r10
    r11 = t142;

    // 0x141cd92a7: add r11, rax
    r11 = t143;

    // 0x141cd92aa: xor rdx, r8
    rdx = t144;

    // 0x141cd92ad: imul rdx, rdi
    rdx = t145;

    // 0x141cd92bb: mov r8, r9
    r8 = v6349;

    // 0x141cd92be: xor r8, rdi
    r8 = t146;

    // 0x141cd92c1: imul r8, rdi
    r8 = t147;

    // 0x141cd92c5: mov rcx, r8
    rcx = v6423;

    // 0x141cd92c8: shr rcx, 0x3c
    rcx = t148;

    // 0x141cd92cc: mov rax, r8
    rax = v6423;

    // 0x141cd92cf: shr rax, 0x20
    rax = t149;

    // 0x141cd92d3: shr rax, cl
    rax = t150;

    // 0x141cd92d6: xor rax, r8
    rax = t151;

    // 0x141cd92d9: imul rax, rdi
    rax = t152;

    // 0x141cd92dd: xor rdx, rax
    rdx = t153;

    // 0x141cd92ea: mov r8, r9
    r8 = v6349;

    // 0x141cd92ed: mov r10, r9
    r10 = v6349;

    // 0x141cd92f0: xor r8, rdi
    r8 = t154;

    // 0x141cd92f3: imul r8, rdi
    r8 = t155;

    // 0x141cd92f7: mov rcx, r8
    rcx = v6483;

    // 0x141cd92fa: shr rcx, 0x3c
    rcx = t156;

    // 0x141cd92fe: mov r9, r8
    r9 = v6483;

    // 0x141cd9301: shr r9, 0x20
    r9 = t157;

    // 0x141cd9305: shr r9, cl
    r9 = t158;

    // 0x141cd9312: xor rcx, rdx
    rcx = t159;

    // 0x141cd9315: xor r9, r8
    r9 = t160;

    // 0x141cd9318: imul r9, rdi
    r9 = t161;

    // 0x141cd931c: xor r9, rax
    r9 = t162;

    // 0x141cd9329: xor rdi, r9
    rdi = t163;

    // 0x141cd932f: mov r8, r13
    r8 = v5768;

    // 0x141cd933f: sub r15, r11
    r15 = t164;

    // 0x141cd9349: imul r15, rdx
    r15 = v6561;

    // 0x141cd934d: or rdi, rcx
    rdi = t165;

    // 0x141cd9350: sete bl
    rbx = t166;

    // 0x141cd9353: and bl, r8b
    rbx = t167;

    // 0x141cd9360: mov r8, r10
    r8 = v6474;

    // 0x141cd9363: xor r8, rdi
    r8 = t168;

    // 0x141cd9366: imul r8, rdi
    r8 = t169;

    // 0x141cd936a: mov rcx, r8
    rcx = v6613;

    // 0x141cd936d: shr rcx, 0x3c
    rcx = t170;

    // 0x141cd9371: mov r9, r8
    r9 = v6613;

    // 0x141cd9374: shr r9, 0x20
    r9 = t171;

    // 0x141cd9378: shr r9, cl
    r9 = t172;

    // 0x141cd937b: xor r9, r8
    r9 = t173;

    // 0x141cd937e: imul r9, rdi
    r9 = t174;

    // 0x141cd9382: xor r9, rax
    r9 = t175;

    // 0x141cd9397: sete dl
    rdx = t176;

    // 0x141cd939a: movzx ecx, bl
    rcx = t177;

    // 0x141cd939d: and edx, ecx
    rdx = t178;

    // 0x141cd93ad: mov r8, r10
    r8 = v6474;

    // 0x141cd93b0: xor r8, rdi
    r8 = t179;

    // 0x141cd93b3: imul r8, rdi
    r8 = t180;

    // 0x141cd93b7: mov rcx, r8
    rcx = v6708;

    // 0x141cd93ba: shr rcx, 0x3c
    rcx = t181;

    // 0x141cd93be: mov r9, r8
    r9 = v6708;

    // 0x141cd93c1: shr r9, 0x20
    r9 = t182;

    // 0x141cd93c5: shr r9, cl
    r9 = t183;

    // 0x141cd93c8: xor r9, r8
    r9 = t184;

    // 0x141cd93cb: imul r9, rdi
    r9 = t185;

    // 0x141cd93cf: xor r9, rax
    r9 = t186;

    // 0x141cd93d2: sub r9, r11
    r9 = t187;

    // 0x141cd93d5: sub r9, r15
    r9 = t188;

    // 0x141cd93e2: add rax, r9
    rax = t189;

    // 0x141cd93ef: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3041;

    // 0x141cd93f6: mov r9, r14
    r9 = v6783;

    // 0x141cd93f9: xor r9, r8
    r9 = t190;

    // 0x141cd93fc: imul r9, r8
    r9 = t191;

    // 0x141cd9400: mov rcx, r9
    rcx = v6794;

    // 0x141cd9403: shr rcx, 0x3c
    rcx = t192;

    // 0x141cd9407: mov rdi, r9
    rdi = v6794;

    // 0x141cd940a: shr rdi, 0x20
    rdi = t193;

    // 0x141cd940e: shr rdi, cl
    rdi = t194;

    // 0x141cd9411: xor rdi, r9
    rdi = t195;

    // 0x141cd941e: mov rbx, r14
    rbx = v6783;

    // 0x141cd9421: mov r13, r14
    r13 = v6783;

    // 0x141cd9424: xor rbx, r10
    rbx = t196;

    // 0x141cd9427: imul rbx, r10
    rbx = t197;

    // 0x141cd942b: mov rcx, rbx
    rcx = v6843;

    // 0x141cd942e: shr rcx, 0x3c
    rcx = t198;

    // 0x141cd9432: mov r9, rbx
    r9 = v6843;

    // 0x141cd9435: shr r9, 0x20
    r9 = t199;

    // 0x141cd9439: shr r9, cl
    r9 = t200;

    // 0x141cd943c: imul rdi, r8
    rdi = t201;

    // 0x141cd9440: xor r9, rbx
    r9 = t202;

    // 0x141cd9443: imul r9, r10
    r9 = t203;

    // 0x141cd9447: xor r9, rdi
    r9 = t204;

    // 0x141cd9454: mov r10, r14
    r10 = v6783;

    // 0x141cd9457: xor r10, r8
    r10 = t205;

    // 0x141cd945a: imul r10, r8
    r10 = t206;

    // 0x141cd945e: mov rcx, r10
    rcx = v6905;

    // 0x141cd9461: shr rcx, 0x3c
    rcx = t207;

    // 0x141cd9465: mov rbx, r10
    rbx = v6905;

    // 0x141cd9468: shr rbx, 0x20
    rbx = t208;

    // 0x141cd946c: shr rbx, cl
    rbx = t209;

    // 0x141cd9479: xor rcx, r9
    rcx = t210;

    // 0x141cd947c: xor rbx, r10
    rbx = t211;

    // 0x141cd947f: imul rbx, r8
    rbx = t212;

    // 0x141cd9483: xor rbx, rdi
    rbx = t213;

    // 0x141cd9490: xor r9, rbx
    r9 = t214;

    // 0x141cd9493: or r9, rcx
    r9 = t215;

    // 0x141cd94a0: mov r10, r14
    r10 = v6783;

    // 0x141cd94a3: xor r10, r8
    r10 = t216;

    // 0x141cd94a6: imul r10, r8
    r10 = t217;

    // 0x141cd94aa: mov rcx, r10
    rcx = v6988;

    // 0x141cd94ad: shr rcx, 0x3c
    rcx = t218;

    // 0x141cd94b1: mov rbx, r10
    rbx = v6988;

    // 0x141cd94b4: shr rbx, 0x20
    rbx = t219;

    // 0x141cd94b8: shr rbx, cl
    rbx = t220;

    // 0x141cd94bb: xor rbx, r10
    rbx = t221;

    // 0x141cd94be: imul rbx, r8
    rbx = t222;

    // 0x141cd94c2: xor rbx, rdi
    rbx = t223;

    // 0x141cd94cf: xor rcx, rbx
    rcx = t224;

    // 0x141cd94d2: imul rax, rdx
    rax = t225;

    // 0x141cd94d6: mov r14, qword ptr [rbp - 0x70]
    r14 = v4855;

    // 0x141cd94e0: lea rdx, [r15 + rax]
    rdx = t226;

    // 0x141cd94e4: add rdx, r11
    rdx = t227;

    // 0x141cd94f1: sub r8, rdx
    r8 = t228;

    // 0x141cd9502: or rcx, r9
    rcx = t229;

    // 0x141cd9505: sete sil
    rsi = t230;

    // 0x141cd9509: mov rbx, rsi
    rbx = v7110;

    // 0x141cd9516: mov r10, r13
    r10 = v6834;

    // 0x141cd9519: xor r10, r9
    r10 = t231;

    // 0x141cd951c: imul r10, r9
    r10 = t232;

    // 0x141cd9520: mov rcx, r10
    rcx = v7125;

    // 0x141cd9523: shr rcx, 0x3c
    rcx = t233;

    // 0x141cd9527: mov rsi, r10
    rsi = v7125;

    // 0x141cd952a: shr rsi, 0x20
    rsi = t234;

    // 0x141cd952e: shr rsi, cl
    rsi = t235;

    // 0x141cd9534: xor rsi, r10
    rsi = t236;

    // 0x141cd9537: imul rsi, r9
    rsi = t237;

    // 0x141cd953b: xor rsi, rdi
    rsi = t238;

    // 0x141cd953e: mov rcx, rsi
    rcx = v7172;

    // 0x141cd9541: sub rcx, r11
    rcx = t239;

    // 0x141cd9544: sub rcx, r15
    rcx = t240;

    // 0x141cd9547: sub rcx, rax
    rcx = t241;

    // 0x141cd954a: sub rcx, r8
    rcx = v7197;

    // 0x141cd9557: add rax, rcx
    rax = t242;

    // 0x141cd955a: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2792;

    // 0x141cd9561: add rdx, r14
    rdx = t243;

    // 0x141cd9564: add rdx, r8
    rdx = v7225;

    // 0x141cd956b: mov r15, rbx
    r15 = v7154;

    // 0x141cd9578: add rdx, rcx
    rdx = t244;

    // 0x141cd957b: add rdx, rax
    rdx = v7249;

    // 0x141cd95a3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2805;

    // 0x141cd95aa: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3596;

    // 0x141cd95ae: sub rcx, rdx
    rcx = v7306;

    // 0x141cd95b1: mov rax, rcx
    rax = v7310;

    // 0x141cd95b4: mov r9, rcx
    r9 = v7310;

    // 0x141cd95b7: mov r8, qword ptr [rbp - 8]
    r8 = v6304;

    // 0x141cd95bb: imul rax, r8
    rax = v7318;

    // 0x141cd95bf: mov rcx, rdi
    rcx = v7287;

    // 0x141cd95c2: sub rcx, rdx
    rcx = v7328;

    // 0x141cd95c5: lea rdi, [rax + rdx]
    rdi = v7324;

    // 0x141cd95c9: sub rcx, rax
    rcx = t245;

    // 0x141cd95cc: mov r10, qword ptr [rbp - 0x40]
    r10 = v6261;

    // 0x141cd95d0: imul rcx, r10
    rcx = t246;

    // 0x141cd95d4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3119;

    // 0x141cd95db: sub rdx, rdi
    rdx = t247;

    // 0x141cd95de: add rdi, rcx
    rdi = t248;

    // 0x141cd95e1: sub rdx, rcx
    rdx = t249;

    // 0x141cd95e4: add rcx, rax
    rcx = t250;

    // 0x141cd95e7: sub r9, rcx
    r9 = t251;

    // 0x141cd95ea: mov rax, rdx
    rax = v7372;

    // 0x141cd95ed: imul rax, qword ptr [rbp - 0x10]
    rax = v7396;

    // 0x141cd95f2: add rdi, rax
    rdi = t252;

    // 0x141cd95f9: sub r9, rax
    r9 = t253;

    // 0x141cd9603: mov rax, qword ptr [rbp - 0x48]
    rax = v4451;

    // 0x141cd9607: or rax, qword ptr [rbp - 0xd0]
    rax = v7440;

    // 0x141cd960e: or rax, qword ptr [rbp - 0x98]
    rax = t254;

    // 0x141cd9687: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3825;

    // 0x141cd96ab: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3093;

    // 0x141cd96af: sub rcx, rdx
    rcx = v7620;

    // 0x141cd96b2: imul rcx, r8
    rcx = v7626;

    // 0x141cd96b6: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4721;

    // 0x141cd96bd: sub r11, rdx
    r11 = v7638;

    // 0x141cd96c0: sub r11, rcx
    r11 = t255;

    // 0x141cd96c3: imul r11, r10
    r11 = t256;

    // 0x141cd96c7: add r11, rcx
    r11 = t257;

    // 0x141cd96ca: lea rcx, [r11 + rdx]
    rcx = v7660;

    // 0x141cd96d5: neg r11
    r11 = t258;

    // 0x141cd96d8: mov rcx, r11
    rcx = v7681;

    // 0x141cd96db: sub rcx, rdx
    rcx = v7689;

    // 0x141cd96de: add rcx, qword ptr [rbp - 0x78]
    rcx = t259;

    // 0x141cd96e2: mov r13, rcx
    r13 = v7699;

    // 0x141cd96fd: mov rcx, r14
    rcx = v7223;

    // 0x141cd9703: imul rdx, r8
    rdx = v7719;

    // 0x141cd9707: mov r14, r8
    r14 = v7322;

    // 0x141cd9714: mov rdi, rdx
    rdi = v7727;

    // 0x141cd9728: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7079;

    // 0x141cd9734: add rsi, rcx
    rsi = t260;

    // 0x141cd9737: sub rsi, rdi
    rsi = t261;

    // 0x141cd973a: sub rsi, rdx
    rsi = v7797;

    // 0x141cd9747: add rax, rsi
    rax = t262;

    // 0x141cd974a: mov rdi, rax
    rdi = v7815;

    // 0x141cd9766: add rcx, rax
    rcx = v7831;

    // 0x141cd9770: imul rcx, r8
    rcx = v7841;

    // 0x141cd978b: mov rcx, r10
    rcx = v7348;

    // 0x141cd978e: imul rdx, r10
    rdx = t263;

    // 0x141cd9796: sub rax, rdx
    rax = t264;

    // 0x141cd97a3: add r8, rax
    r8 = t265;

    // 0x141cd97a6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6569;

    // 0x141cd97aa: imul r8, rdx
    r8 = v7909;

    // 0x141cd97b5: sub rax, r8
    rax = t266;

    // 0x141cd97c2: add r8, rax
    r8 = t267;

    // 0x141cd97c5: mov r10, qword ptr [rbp - 0x68]
    r10 = v6679;

    // 0x141cd97c9: imul r8, r10
    r8 = t268;

    // 0x141cd97d4: sub rax, r8
    rax = t269;

    // 0x141cd97e1: add r8, rax
    r8 = t270;

    // 0x141cd97ef: sub rax, r8
    rax = v7969;

    // 0x141cd97fc: add r9, rax
    r9 = t271;

    // 0x141cd9815: mov r9, r15
    r9 = v7245;

    // 0x141cd9818: or r9, rbx
    r9 = v7772;

    // 0x141cd981b: mov rsi, r9
    rsi = v8052;

    // 0x141cd981e: mov rax, rdx
    rax = v7917;

    // 0x141cd9821: or rsi, rdx
    rsi = v7917;

    // 0x141cd9824: mov r8, qword ptr [rbp - 0x48]
    r8 = v7449;

    // 0x141cd9828: or r8, rsi
    r8 = t272;

    // 0x141cd982b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4673;

    // 0x141cd9832: mov rdx, r10
    rdx = v7952;

    // 0x141cd9835: or rdi, r10
    rdi = t273;

    // 0x141cd9838: mov r10, r13
    r10 = v7707;

    // 0x141cd983b: imul r10, rax
    r10 = v8090;

    // 0x141cd9846: mov r13, rax
    r13 = v8061;

    // 0x141cd9849: sub r11, r10
    r11 = t274;

    // 0x141cd984c: add r12, r11
    r12 = v8109;

    // 0x141cd984f: mov r10, r11
    r10 = v8109;

    // 0x141cd9852: mov r11, rdx
    r11 = v8081;

    // 0x141cd9855: imul r10, rdx
    r10 = t275;

    // 0x141cd9859: mov rax, rsi
    rax = v8063;

    // 0x141cd985c: or rax, rdx
    rax = t276;

    // 0x141cd9863: or rsi, r14
    rsi = v8063;

    // 0x141cd9866: or rsi, rcx
    rsi = t277;

    // 0x141cd9869: mov rbx, rcx
    rbx = v7882;

    // 0x141cd986c: or rsi, rdx
    rsi = t278;

    // 0x141cd986f: or r11, r9
    r11 = v8127;

    // 0x141cd9872: mov r14, qword ptr [rbp - 0xd8]
    r14 = v7421;

    // 0x141cd9879: imul r14, r11
    r14 = t279;

    // 0x141cd987d: add r14, qword ptr [rbp - 0x50]
    r14 = t280;

    // 0x141cd9881: mov r15, qword ptr [rbp - 0x130]
    r15 = v2673;

    // 0x141cd9888: mov rax, qword ptr [rbp - 0x18]
    rax = v7257;

    // 0x141cd989d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x141cd98a1: add rax, rcx
    rax = t281;

    // 0x141cd98a4: mov r14, qword ptr [rbp - 0x98]
    r14 = v7469;

    // 0x141cd98ab: add rax, r14
    rax = t282;

    // 0x141cd98ae: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3028;

    // 0x141cd98b5: sub rdx, rcx
    rdx = t283;

    // 0x141cd98b8: sub rdx, r14
    rdx = t284;

    // 0x141cd98bb: mov rcx, rdx
    rcx = v8255;

    // 0x141cd98c8: add rdx, rcx
    rdx = t285;

    // 0x141cd98cb: mov r14, rdi
    r14 = v8083;

    // 0x141cd98ce: or r14, r8
    r14 = t286;

    // 0x141cd98d1: imul rdx, r14
    rdx = t287;

    // 0x141cd98d5: add rdx, rax
    rdx = t288;

    // 0x141cd98d8: mov rcx, rax
    rcx = v8237;

    // 0x141cd98db: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3015;

    // 0x141cd98e2: sub rcx, rdi
    rcx = t289;

    // 0x141cd98e5: imul rcx, rbx
    rcx = t290;

    // 0x141cd98e9: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7489;

    // 0x141cd98f0: sub r8, rdi
    r8 = t291;

    // 0x141cd98f3: sub r8, rcx
    r8 = t292;

    // 0x141cd9900: add rax, r8
    rax = t293;

    // 0x141cd9903: imul rax, r13
    rax = v8332;

    // 0x141cd9907: add rax, rcx
    rax = t294;

    // 0x141cd990a: add rdi, rax
    rdi = t295;

    // 0x141cd990d: neg rax
    rax = t296;

    // 0x141cd9910: imul rax, r11
    rax = t297;

    // 0x141cd9914: add rax, rdi
    rax = t298;

    // 0x141cd991f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3080;

    // 0x141cd9926: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7509;

    // 0x141cd992d: sub rcx, rdx
    rcx = t299;

    // 0x141cd993a: add rax, rcx
    rax = t300;

    // 0x141cd993d: imul rax, r14
    rax = t301;

    // 0x141cd994e: add rcx, rax
    rcx = t302;

    // 0x141cd9958: mov rax, qword ptr [rbp - 0xa8]
    rax = v7668;

    // 0x141cd995f: add rax, qword ptr [rbp - 0xb8]
    rax = t303;

    // 0x141cd9966: add rax, r10
    rax = t304;

    // 0x141cd9969: sub r12, r10
    r12 = t305;

    // 0x141cd9970: add r12, rax
    r12 = v8467;

    // 0x141cd9984: mov rdx, qword ptr [rbp - 8]
    rdx = v6304;

    // 0x141cd9988: imul rax, rdx
    rax = v8506;

    // 0x141cd9996: imul rcx, rdx
    rcx = v8514;

    // 0x141cd999a: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3106;

    // 0x141cd99a1: add rax, rdx
    rax = t306;

    // 0x141cd99a4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7287;

    // 0x141cd99ab: sub r8, rdx
    r8 = t307;

    // 0x141cd99ae: add r8, rcx
    r8 = t308;

    // 0x141cd99b1: imul r8, rbx
    r8 = t309;

    // 0x141cd99b5: add rax, r8
    rax = t310;

    // 0x141cd99b8: sub rcx, r8
    rcx = t311;

    // 0x141cd99bb: imul rcx, qword ptr [rbp - 0x48]
    rcx = t312;

    // 0x141cd99c0: add rcx, rax
    rcx = t313;

    // 0x141cd99ca: mov rax, qword ptr [rbp - 0x88]
    rax = v6052;

    // 0x141cd99d5: or rsi, qword ptr [rbp - 0x90]
    rsi = t314;

    // 0x141cd99dc: or rsi, rax
    rsi = t315;

    // 0x141cd99e9: imul rax, rsi
    rax = t316;

    // 0x141cd99f7: add rcx, rax
    rcx = t317;

    // 0x141cd99fa: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t318;

    // 0x141cd9a09: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x141cd9a0d: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3145;

    // 0x141cd9a14: sub rax, rdx
    rax = t319;

    // 0x141cd9a17: add rax, qword ptr [rbp - 0x70]
    rax = t320;

    // 0x141cd9a1b: mov rcx, rax
    rcx = v8657;

    // 0x141cd9a28: add rax, rcx
    rax = t321;

    // 0x141cd9a2b: imul rax, rbx
    rax = t322;

    // 0x141cd9a2f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7549;

    // 0x141cd9a33: sub rcx, rdx
    rcx = t323;

    // 0x141cd9a36: sub rcx, rax
    rcx = t324;

    // 0x141cd9a39: mov rsi, rcx
    rsi = v8691;

    // 0x141cd9a46: add rcx, rsi
    rcx = t325;

    // 0x141cd9a49: imul rcx, r13
    rcx = v8703;

    // 0x141cd9a4d: add rcx, rax
    rcx = t326;

    // 0x141cd9a50: add rdx, rcx
    rdx = t327;

    // 0x141cd9a53: neg rcx
    rcx = t328;

    // 0x141cd9a56: imul rcx, r11
    rcx = t329;

    // 0x141cd9a5a: add rcx, rdx
    rcx = t330;

    // 0x141cd9a64: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7774;

    // 0x141cd9a68: add rcx, qword ptr [rbp - 0x38]
    rcx = v7727;

    // 0x141cd9a79: add rax, qword ptr [rbp - 0x108]
    rax = v8774;

    // 0x141cd9a87: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3067;

    // 0x141cd9a8e: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2792;

    // 0x141cd9ab4: add rax, rcx
    rax = v8827;

    // 0x141cd9af9: add rax, rdx
    rax = v8801;

    // 0x141cd9b03: add rax, qword ptr [rbp - 0x78]
    rax = t331;

    // 0x141cd9b07: add rax, qword ptr [rbp - 0x128]
    rax = t332;

    // 0x141cd9b0e: add rax, qword ptr [rbp - 0x120]
    rax = t333;

    // 0x141cd9b15: add rax, qword ptr [rbp - 0x118]
    rax = v8928;

    // 0x141cd9b1c: add rax, qword ptr [rbp - 0x110]
    rax = v8936;

    // 0x141cd9b2d: add rcx, rax
    rcx = t334;

    // 0x141cd9b30: add rcx, qword ptr [rbp - 0x18]
    rcx = t335;

    // 0x141cd9b34: mov r12, r15
    r12 = v8197;

    // 0x141cd9b3e: pop rbp
    rbp = v2057;

    // 0x140472a0e: mov rsp, r12
    rsp = v8970;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8189;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8372;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8288;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v8438;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8487;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8572;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v8630;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8743;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140472a1e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t336;
    *(uint8_t*)0x7fff001fee4e = t337;
    *(uint8_t*)0x7fff001fee4d = t338;
    *(uint8_t*)0x7fff001fee4c = t339;
    *(uint8_t*)0x7fff001fee4b = t340;
    *(uint8_t*)0x7fff001fee4a = t341;
    *(uint8_t*)0x7fff001fee49 = t342;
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
    *(uint8_t*)0x7fff001fee77 = t343;
    *(uint8_t*)0x7fff001fee76 = t344;
    *(uint8_t*)0x7fff001fee75 = t345;
    *(uint8_t*)0x7fff001fee74 = t346;
    *(uint8_t*)0x7fff001fee73 = t347;
    *(uint8_t*)0x7fff001fee72 = t348;
    *(uint8_t*)0x7fff001fee71 = t349;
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
    *(uint8_t*)0x7fff001fee97 = t350;
    *(uint8_t*)0x7fff001fee96 = t351;
    *(uint8_t*)0x7fff001fee95 = t352;
    *(uint8_t*)0x7fff001fee94 = t353;
    *(uint8_t*)0x7fff001fee93 = t354;
    *(uint8_t*)0x7fff001fee92 = t355;
    *(uint8_t*)0x7fff001fee91 = t356;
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
    *(uint8_t*)0x7fff001feecf = t357;
    *(uint8_t*)0x7fff001feece = t358;
    *(uint8_t*)0x7fff001feecd = t359;
    *(uint8_t*)0x7fff001feecc = t360;
    *(uint8_t*)0x7fff001feecb = t361;
    *(uint8_t*)0x7fff001feeca = t362;
    *(uint8_t*)0x7fff001feec9 = t363;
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
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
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
    *(uint8_t*)0x7fff001fef2f = t371;
    *(uint8_t*)0x7fff001fef2e = t372;
    *(uint8_t*)0x7fff001fef2d = t373;
    *(uint8_t*)0x7fff001fef2c = t374;
    *(uint8_t*)0x7fff001fef2b = t375;
    *(uint8_t*)0x7fff001fef2a = t376;
    *(uint8_t*)0x7fff001fef29 = t377;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t378;
    *(uint8_t*)0x7fff001fef3e = t379;
    *(uint8_t*)0x7fff001fef3d = t380;
    *(uint8_t*)0x7fff001fef3c = t381;
    *(uint8_t*)0x7fff001fef3b = t382;
    *(uint8_t*)0x7fff001fef3a = t383;
    *(uint8_t*)0x7fff001fef39 = t384;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t385;
    *(uint8_t*)0x7fff001fef46 = t386;
    *(uint8_t*)0x7fff001fef45 = t387;
    *(uint8_t*)0x7fff001fef44 = t388;
    *(uint8_t*)0x7fff001fef43 = t389;
    *(uint8_t*)0x7fff001fef42 = t390;
    *(uint8_t*)0x7fff001fef41 = t391;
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
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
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
    *(uint8_t*)0x7fff001fef97 = t399;
    *(uint8_t*)0x7fff001fef96 = t400;
    *(uint8_t*)0x7fff001fef95 = t401;
    *(uint8_t*)0x7fff001fef94 = t402;
    *(uint8_t*)0x7fff001fef93 = t403;
    *(uint8_t*)0x7fff001fef92 = t404;
    *(uint8_t*)0x7fff001fef91 = t405;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t406;
    *(uint8_t*)0x7fff001fef9e = t407;
    *(uint8_t*)0x7fff001fef9d = t408;
    *(uint8_t*)0x7fff001fef9c = t409;
    *(uint8_t*)0x7fff001fef9b = t410;
    *(uint8_t*)0x7fff001fef9a = t411;
    *(uint8_t*)0x7fff001fef99 = t412;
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
    *(uint8_t*)0x7fff001fefb7 = t413;
    *(uint8_t*)0x7fff001fefb6 = t414;
    *(uint8_t*)0x7fff001fefb5 = t415;
    *(uint8_t*)0x7fff001fefb4 = t416;
    *(uint8_t*)0x7fff001fefb3 = t417;
    *(uint8_t*)0x7fff001fefb2 = t418;
    *(uint8_t*)0x7fff001fefb1 = t419;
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

    // 0x14044baa7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420d7fc8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420d7fd9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cd87b5: push rbp
    *(uint8_t*)0x7fff001fee37 = t392;
    *(uint8_t*)0x7fff001fee36 = t393;
    *(uint8_t*)0x7fff001fee35 = t394;
    *(uint8_t*)0x7fff001fee34 = t395;
    *(uint8_t*)0x7fff001fee33 = t396;
    *(uint8_t*)0x7fff001fee32 = t397;
    *(uint8_t*)0x7fff001fee31 = t398;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cd87c4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x2d;
    *(uint8_t*)0x7fff001fed46 = 0x47;
    *(uint8_t*)0x7fff001fed45 = 0xc7;
    *(uint8_t*)0x7fff001fed44 = 0x6e;
    *(uint8_t*)0x7fff001fed43 = 0xe2;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0xf9;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x141cd87d0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t420;
    *(uint8_t*)0x7fff001fed5e = t421;
    *(uint8_t*)0x7fff001fed5d = t422;
    *(uint8_t*)0x7fff001fed5c = t423;
    *(uint8_t*)0x7fff001fed5b = t424;
    *(uint8_t*)0x7fff001fed5a = t425;
    *(uint8_t*)0x7fff001fed59 = t426;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x141cd87df: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t427;
    *(uint8_t*)0x7fff001fedde = t428;
    *(uint8_t*)0x7fff001feddd = t429;
    *(uint8_t*)0x7fff001feddc = t430;
    *(uint8_t*)0x7fff001feddb = t431;
    *(uint8_t*)0x7fff001fedda = t432;
    *(uint8_t*)0x7fff001fedd9 = t433;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x141cd8804: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2013730d5e8d52ca;

    // 0x141cd880e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2859;

    // 0x141cd881e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4802e59e814e64e4;

    // 0x141cd8825: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x141cd8835: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4802e59e814e64e3;

    // 0x141cd8838: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x141cd8843: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2932;

    // 0x141cd886a: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2977;

    // 0x141cd887d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t434;
    *(uint8_t*)0x7fff001fecf6 = t435;
    *(uint8_t*)0x7fff001fecf5 = t436;
    *(uint8_t*)0x7fff001fecf4 = t437;
    *(uint8_t*)0x7fff001fecf3 = t438;
    *(uint8_t*)0x7fff001fecf2 = t439;
    *(uint8_t*)0x7fff001fecf1 = t440;
    *(uint64_t*)0x7fff001fecf0 = v3015;

    // 0x141cd8889: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3028;

    // 0x141cd8898: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t441;
    *(uint8_t*)0x7fff001fed86 = t442;
    *(uint8_t*)0x7fff001fed85 = t443;
    *(uint8_t*)0x7fff001fed84 = t444;
    *(uint8_t*)0x7fff001fed83 = t445;
    *(uint8_t*)0x7fff001fed82 = t446;
    *(uint8_t*)0x7fff001fed81 = t447;
    *(uint64_t*)0x7fff001fed80 = v3041;

    // 0x141cd88a7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3054;

    // 0x141cd88b3: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3067;

    // 0x141cd88c2: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t448;
    *(uint8_t*)0x7fff001fecee = t449;
    *(uint8_t*)0x7fff001feced = t450;
    *(uint8_t*)0x7fff001fecec = t451;
    *(uint8_t*)0x7fff001feceb = t452;
    *(uint8_t*)0x7fff001fecea = t453;
    *(uint8_t*)0x7fff001fece9 = t454;
    *(uint64_t*)0x7fff001fece8 = v3080;

    // 0x141cd88d1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3093;

    // 0x141cd88dd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t455;
    *(uint8_t*)0x7fff001fed3e = t456;
    *(uint8_t*)0x7fff001fed3d = t457;
    *(uint8_t*)0x7fff001fed3c = t458;
    *(uint8_t*)0x7fff001fed3b = t459;
    *(uint8_t*)0x7fff001fed3a = t460;
    *(uint8_t*)0x7fff001fed39 = t461;
    *(uint64_t*)0x7fff001fed38 = v3106;

    // 0x141cd88ec: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t462;
    *(uint8_t*)0x7fff001fed6e = t463;
    *(uint8_t*)0x7fff001fed6d = t464;
    *(uint8_t*)0x7fff001fed6c = t465;
    *(uint8_t*)0x7fff001fed6b = t466;
    *(uint8_t*)0x7fff001fed6a = t467;
    *(uint8_t*)0x7fff001fed69 = t468;
    *(uint64_t*)0x7fff001fed68 = v3119;

    // 0x141cd88fb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t469;
    *(uint8_t*)0x7fff001fed4e = t470;
    *(uint8_t*)0x7fff001fed4d = t471;
    *(uint8_t*)0x7fff001fed4c = t472;
    *(uint8_t*)0x7fff001fed4b = t473;
    *(uint8_t*)0x7fff001fed4a = t474;
    *(uint8_t*)0x7fff001fed49 = t475;
    *(uint64_t*)0x7fff001fed48 = v3132;

    // 0x141cd890a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t476;
    *(uint8_t*)0x7fff001fece6 = t477;
    *(uint8_t*)0x7fff001fece5 = t478;
    *(uint8_t*)0x7fff001fece4 = t479;
    *(uint8_t*)0x7fff001fece3 = t480;
    *(uint8_t*)0x7fff001fece2 = t481;
    *(uint8_t*)0x7fff001fece1 = t482;
    *(uint64_t*)0x7fff001fece0 = v3145;

    // 0x141cd8937: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3173;

    // 0x141cd894b: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3194;

    // 0x141cd8955: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t483;
    *(uint8_t*)0x7fff001fee0e = t484;
    *(uint8_t*)0x7fff001fee0d = t485;
    *(uint8_t*)0x7fff001fee0c = t486;
    *(uint8_t*)0x7fff001fee0b = t487;
    *(uint8_t*)0x7fff001fee0a = t488;
    *(uint8_t*)0x7fff001fee09 = t489;
    *(uint64_t*)0x7fff001fee08 = v3213;

    // 0x141cd8972: mov r14d, r9d
    *(bytes<0>*)<sym> = t490;

    // 0x141cd8975: and r14d, 0xfffffc
    *(bytes<0>*)<sym> = t491;

    // 0x141cd897c: lea esi, [rcx + r9]
    *(bytes<0>*)<sym> = t490;

    // 0x141cd8980: and esi, r15d
    *(bytes<0>*)<sym> = t492;

    // 0x141cd8997: mov r13d, r11d
    *(bytes<0>*)<sym> = t493;

    // 0x141cd899a: and r13d, r15d
    *(bytes<0>*)<sym> = t494;

    // 0x141cd89a5: cmp ebx, esi
    *(bytes<0>*)<sym> = t495;

    // 0x141cd89ab: lea ebx, [rdi + r11]
    *(bytes<0>*)<sym> = t496;

    // 0x141cd89bc: and r15d, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x141cd89c3: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141cd89d1: add ecx, r12d
    *(bytes<0>*)<sym> = t498;

    // 0x141cd89d7: cmp eax, r15d
    *(bytes<0>*)<sym> = t499;

    // 0x141cd89e0: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t497;

    // 0x141cd89e9: and eax, edi
    *(bytes<0>*)<sym> = t500;

    // 0x141cd89eb: or eax, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x141cd89ee: add eax, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x141cd8a7c: lea r10d, [rax + r9]
    *(bytes<0>*)<sym> = t490;

    // 0x141cd8a85: and r10d, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x141cd8a8e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3596;

    // 0x141cd8a98: cmp r14d, r10d
    *(bytes<0>*)<sym> = t504;

    // 0x141cd8a9e: add edx, eax
    *(bytes<0>*)<sym> = t505;

    // 0x141cd8aa0: add r11d, edx
    *(bytes<0>*)<sym> = t506;

    // 0x141cd8ab1: add edi, r12d
    *(bytes<0>*)<sym> = t498;

    // 0x141cd8ab4: and esi, ebx
    *(bytes<0>*)<sym> = t507;

    // 0x141cd8ab8: cmp r13d, esi
    *(bytes<0>*)<sym> = t508;

    // 0x141cd8ac0: test edx, 0xffffff
    *(bytes<0>*)<sym> = t509;

    // 0x141cd8aca: and esi, eax
    *(bytes<0>*)<sym> = t510;

    // 0x141cd8acc: or esi, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x141cd8ace: add esi, edi
    *(bytes<0>*)<sym> = t512;

    // 0x141cd8b3a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t513;
    *(uint8_t*)0x7fff001fedf6 = t514;
    *(uint8_t*)0x7fff001fedf5 = t515;
    *(uint8_t*)0x7fff001fedf4 = t516;
    *(uint8_t*)0x7fff001fedf3 = t517;
    *(uint8_t*)0x7fff001fedf2 = t518;
    *(uint8_t*)0x7fff001fedf1 = t519;
    *(uint64_t*)0x7fff001fedf0 = v3904;

    // 0x141cd8b66: cmp ax, r13w
    *(bytes<0>*)<sym> = 0xf13f;

    // 0x141cd8b70: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd8b97: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3825;

    // 0x141cd8bb5: cmp r15w, r13w
    *(bytes<0>*)<sym> = 0xfb6f;

    // 0x141cd8bc0: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0x491;

    // 0x141cd8bd1: cmp r14w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd8bdd: test edx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd8cc0: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4451;

    // 0x141cd8cce: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t520;
    *(uint8_t*)0x7fff001fedd6 = t521;
    *(uint8_t*)0x7fff001fedd5 = t522;
    *(uint8_t*)0x7fff001fedd4 = t523;
    *(uint8_t*)0x7fff001fedd3 = t524;
    *(uint8_t*)0x7fff001fedd2 = t525;
    *(uint8_t*)0x7fff001fedd1 = t526;
    *(uint64_t*)0x7fff001fedd0 = v4375;

    // 0x141cd8cfc: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t527;
    *(uint8_t*)0x7fff001fedce = t528;
    *(uint8_t*)0x7fff001fedcd = t529;
    *(uint8_t*)0x7fff001fedcc = t530;
    *(uint8_t*)0x7fff001fedcb = t531;
    *(uint8_t*)0x7fff001fedca = t532;
    *(uint8_t*)0x7fff001fedc9 = t533;
    *(uint64_t*)0x7fff001fedc8 = v4424;

    // 0x141cd8d15: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4569;

    // 0x141cd8d5f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t534;

    // 0x141cd8d65: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4673;

    // 0x141cd8d74: and ecx, eax
    *(bytes<0>*)<sym> = t535;

    // 0x141cd8d9a: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t536;
    *(uint8_t*)0x7fff001fed8e = t537;
    *(uint8_t*)0x7fff001fed8d = t538;
    *(uint8_t*)0x7fff001fed8c = t539;
    *(uint8_t*)0x7fff001fed8b = t540;
    *(uint8_t*)0x7fff001fed8a = t541;
    *(uint8_t*)0x7fff001fed89 = t542;
    *(uint64_t*)0x7fff001fed88 = v4721;

    // 0x141cd8dc6: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x7fff001fed57 = t536;
    *(uint8_t*)0x7fff001fed56 = t537;
    *(uint8_t*)0x7fff001fed55 = t538;
    *(uint8_t*)0x7fff001fed54 = t539;
    *(uint8_t*)0x7fff001fed53 = t540;
    *(uint8_t*)0x7fff001fed52 = t541;
    *(uint8_t*)0x7fff001fed51 = t542;
    *(uint64_t*)0x7fff001fed50 = v4721;

    // 0x141cd8dd6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xff24975b6b741aa8;

    // 0x141cd8e2e: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t543;
    *(uint8_t*)0x7fff001fedf6 = t544;
    *(uint8_t*)0x7fff001fedf5 = t545;
    *(uint8_t*)0x7fff001fedf4 = t546;
    *(uint8_t*)0x7fff001fedf3 = t547;
    *(uint8_t*)0x7fff001fedf2 = t548;
    *(uint8_t*)0x7fff001fedf1 = t549;
    *(uint64_t*)0x7fff001fedf0 = v4744;

    // 0x141cd8e5a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t550;
    *(uint8_t*)0x7fff001fee2e = t551;
    *(uint8_t*)0x7fff001fee2d = t552;
    *(uint8_t*)0x7fff001fee2c = t553;
    *(uint8_t*)0x7fff001fee2b = t554;
    *(uint8_t*)0x7fff001fee2a = t555;
    *(uint8_t*)0x7fff001fee29 = t556;
    *(uint64_t*)0x7fff001fee28 = v4952;

    // 0x141cd8e6e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t557;
    *(uint8_t*)0x7fff001fedae = t558;
    *(uint8_t*)0x7fff001fedad = t559;
    *(uint8_t*)0x7fff001fedac = t560;
    *(uint8_t*)0x7fff001fedab = t561;
    *(uint8_t*)0x7fff001fedaa = t562;
    *(uint8_t*)0x7fff001feda9 = t563;
    *(uint64_t*)0x7fff001feda8 = v4981;

    // 0x141cd8f03: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t564;
    *(uint8_t*)0x7fff001fee26 = t565;
    *(uint8_t*)0x7fff001fee25 = t566;
    *(uint8_t*)0x7fff001fee24 = t567;
    *(uint8_t*)0x7fff001fee23 = t568;
    *(uint8_t*)0x7fff001fee22 = t569;
    *(uint8_t*)0x7fff001fee21 = t570;
    *(uint64_t*)0x7fff001fee20 = v5179;

    // 0x141cd8f40: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5251;

    // 0x141cd8f92: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4855;

    // 0x141cd8fc5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t571;
    *(uint8_t*)0x7fff001fee0e = t572;
    *(uint8_t*)0x7fff001fee0d = t573;
    *(uint8_t*)0x7fff001fee0c = t574;
    *(uint8_t*)0x7fff001fee0b = t575;
    *(uint8_t*)0x7fff001fee0a = t576;
    *(uint8_t*)0x7fff001fee09 = t577;
    *(uint64_t*)0x7fff001fee08 = v5421;

    // 0x141cd8fcb: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9009: cmp qword ptr [rbp - 0x80], r14
    *(bytes<0>*)<sym> = v5251;

    // 0x141cd9017: cmp r12, r14
    *(bytes<0>*)<sym> = v5293;

    // 0x141cd9021: mov dword ptr [r9 + rdi], eax
    *(uint8_t*)0x7fff001fed53 = 0xaa;
    *(uint8_t*)0x7fff001fed52 = 0x91;
    *(uint8_t*)0x7fff001fed51 = 0xf1;
    *(uint32_t*)0x7fff001fed50 = 0xaa91f162;

    // 0x141cd903e: cmp r10, r15
    *(bytes<0>*)<sym> = v5348;

    // 0x141cd9053: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5670;

    // 0x141cd9118: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x98;
    *(uint8_t*)0x7fff001fed96 = 0x4a;
    *(uint8_t*)0x7fff001fed95 = 0xcd;
    *(uint8_t*)0x7fff001fed94 = 0x5e;
    *(uint8_t*)0x7fff001fed93 = 0x2;
    *(uint8_t*)0x7fff001fed92 = 0x96;
    *(uint8_t*)0x7fff001fed91 = 0xbc;
    *(uint64_t*)0x7fff001fed90 = v5899;

    // 0x141cd9141: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5950;

    // 0x141cd917b: mov qword ptr [rcx + r11], rdi
    *(uint8_t*)0x7fff001ff00f = t578;
    *(uint8_t*)0x7fff001ff00e = t579;
    *(uint8_t*)0x7fff001ff00d = t580;
    *(uint8_t*)0x7fff001ff00c = t581;
    *(uint8_t*)0x7fff001ff00b = t582;
    *(uint8_t*)0x7fff001ff00a = t583;
    *(uint8_t*)0x7fff001ff009 = t584;
    *(uint64_t*)0x7fff001ff008 = v5776;

    // 0x141cd919b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6052;

    // 0x141cd91e7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x43d031d62feffb00;

    // 0x141cd91ee: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6163;

    // 0x141cd9221: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6220;

    // 0x141cd9238: and r10d, eax
    *(bytes<0>*)<sym> = t585;

    // 0x141cd923b: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t586;
    *(uint8_t*)0x7fff001fedf6 = t587;
    *(uint8_t*)0x7fff001fedf5 = t588;
    *(uint8_t*)0x7fff001fedf4 = t589;
    *(uint8_t*)0x7fff001fedf3 = t590;
    *(uint8_t*)0x7fff001fedf2 = t591;
    *(uint8_t*)0x7fff001fedf1 = t592;
    *(uint64_t*)0x7fff001fedf0 = v6261;

    // 0x141cd925c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6304;

    // 0x141cd9345: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6569;

    // 0x141cd938f: cmp r9, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x141cd939a: movzx ecx, bl
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x141cd939d: and edx, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x141cd939f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t597;
    *(uint8_t*)0x7fff001fedce = t598;
    *(uint8_t*)0x7fff001fedcd = t599;
    *(uint8_t*)0x7fff001fedcc = t600;
    *(uint8_t*)0x7fff001fedcb = t601;
    *(uint8_t*)0x7fff001fedca = t602;
    *(uint8_t*)0x7fff001fedc9 = t603;
    *(uint64_t*)0x7fff001fedc8 = v6679;

    // 0x141cd94f8: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7079;

    // 0x141cd957e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t604;
    *(uint8_t*)0x7fff001fee1e = t605;
    *(uint8_t*)0x7fff001fee1d = t606;
    *(uint8_t*)0x7fff001fee1c = t607;
    *(uint8_t*)0x7fff001fee1b = t608;
    *(uint8_t*)0x7fff001fee1a = t609;
    *(uint8_t*)0x7fff001fee19 = t610;
    *(uint64_t*)0x7fff001fee18 = v7257;

    // 0x141cd959c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x4a;
    *(uint8_t*)0x7fff001fed86 = 0xcd;
    *(uint8_t*)0x7fff001fed85 = 0x31;
    *(uint8_t*)0x7fff001fed84 = 0x8f;
    *(uint8_t*)0x7fff001fed83 = 0xa2;
    *(uint8_t*)0x7fff001fed82 = 0x95;
    *(uint8_t*)0x7fff001fed81 = 0xf2;
    *(uint64_t*)0x7fff001fed80 = v7287;

    // 0x141cd95f5: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t611;
    *(uint8_t*)0x7fff001fede6 = t612;
    *(uint8_t*)0x7fff001fede5 = t613;
    *(uint8_t*)0x7fff001fede4 = t614;
    *(uint8_t*)0x7fff001fede3 = t615;
    *(uint8_t*)0x7fff001fede2 = t616;
    *(uint8_t*)0x7fff001fede1 = t617;
    *(uint64_t*)0x7fff001fede0 = v7402;

    // 0x141cd95fc: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t618;
    *(uint8_t*)0x7fff001fed5e = t619;
    *(uint8_t*)0x7fff001fed5d = t620;
    *(uint8_t*)0x7fff001fed5c = t621;
    *(uint8_t*)0x7fff001fed5b = t622;
    *(uint8_t*)0x7fff001fed5a = t623;
    *(uint8_t*)0x7fff001fed59 = t624;
    *(uint64_t*)0x7fff001fed58 = v7421;

    // 0x141cd9615: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t625;
    *(uint8_t*)0x7fff001fedee = t626;
    *(uint8_t*)0x7fff001feded = t627;
    *(uint8_t*)0x7fff001fedec = t628;
    *(uint8_t*)0x7fff001fedeb = t629;
    *(uint8_t*)0x7fff001fedea = t630;
    *(uint8_t*)0x7fff001fede9 = t631;
    *(uint64_t*)0x7fff001fede8 = v7449;

    // 0x141cd9626: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xda;
    *(uint8_t*)0x7fff001fed9e = 0xf3;
    *(uint8_t*)0x7fff001fed9d = 0xf3;
    *(uint8_t*)0x7fff001fed9c = 0xb2;
    *(uint8_t*)0x7fff001fed9b = 0x36;
    *(uint8_t*)0x7fff001fed9a = 0xa8;
    *(uint8_t*)0x7fff001fed99 = 0xa8;
    *(uint64_t*)0x7fff001fed98 = v7469;

    // 0x141cd963a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x58;
    *(uint8_t*)0x7fff001fed66 = 0x88;
    *(uint8_t*)0x7fff001fed65 = 0xc5;
    *(uint8_t*)0x7fff001fed64 = 0x53;
    *(uint8_t*)0x7fff001fed63 = 0xda;
    *(uint8_t*)0x7fff001fed62 = 0xf0;
    *(uint8_t*)0x7fff001fed61 = 0xd;
    *(uint64_t*)0x7fff001fed60 = v7489;

    // 0x141cd964e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x57;
    *(uint8_t*)0x7fff001fed6e = 0x3;
    *(uint8_t*)0x7fff001fed6d = 0xf2;
    *(uint8_t*)0x7fff001fed6c = 0x97;
    *(uint8_t*)0x7fff001fed6b = 0x67;
    *(uint8_t*)0x7fff001fed6a = 0x54;
    *(uint8_t*)0x7fff001fed69 = 0x68;
    *(uint64_t*)0x7fff001fed68 = v7509;

    // 0x141cd9662: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xd8;
    *(uint8_t*)0x7fff001fedc6 = 0x66;
    *(uint8_t*)0x7fff001fedc5 = 0xec;
    *(uint8_t*)0x7fff001fedc4 = 0xf0;
    *(uint8_t*)0x7fff001fedc3 = 0x94;
    *(uint8_t*)0x7fff001fedc2 = 0xe0;
    *(uint8_t*)0x7fff001fedc1 = 0x75;
    *(uint64_t*)0x7fff001fedc0 = v7529;

    // 0x141cd9673: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa7;
    *(uint8_t*)0x7fff001fedd6 = 0x3a;
    *(uint8_t*)0x7fff001fedd5 = 0xb8;
    *(uint8_t*)0x7fff001fedd4 = 0x54;
    *(uint8_t*)0x7fff001fedd3 = 0x59;
    *(uint8_t*)0x7fff001fedd2 = 0x62;
    *(uint8_t*)0x7fff001fedd1 = 0x23;
    *(uint64_t*)0x7fff001fedd0 = v7549;

    // 0x141cd96ce: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t632;
    *(uint8_t*)0x7fff001fed8e = t633;
    *(uint8_t*)0x7fff001fed8d = t634;
    *(uint8_t*)0x7fff001fed8c = t635;
    *(uint8_t*)0x7fff001fed8b = t636;
    *(uint8_t*)0x7fff001fed8a = t637;
    *(uint8_t*)0x7fff001fed89 = t638;
    *(uint64_t*)0x7fff001fed88 = v7668;

    // 0x141cd9717: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x77;
    *(uint8_t*)0x7fff001fedfe = 0x27;
    *(uint8_t*)0x7fff001fedfd = 0x9b;
    *(uint8_t*)0x7fff001fedfc = 0xef;
    *(uint8_t*)0x7fff001fedfb = 0x7d;
    *(uint8_t*)0x7fff001fedfa = 0x52;
    *(uint8_t*)0x7fff001fedf9 = 0x2a;
    *(uint64_t*)0x7fff001fedf8 = v7727;

    // 0x141cd9730: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7774;

    // 0x141cd9774: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x7;
    *(uint8_t*)0x7fff001fed76 = 0x98;
    *(uint8_t*)0x7fff001fed75 = 0x4c;
    *(uint8_t*)0x7fff001fed74 = 0x84;
    *(uint8_t*)0x7fff001fed73 = 0x5e;
    *(uint8_t*)0x7fff001fed72 = 0xab;
    *(uint8_t*)0x7fff001fed71 = 0x22;
    *(uint64_t*)0x7fff001fed70 = v7849;

    // 0x141cd9792: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t639;
    *(uint8_t*)0x7fff001fedbe = t640;
    *(uint8_t*)0x7fff001fedbd = t641;
    *(uint8_t*)0x7fff001fedbc = t642;
    *(uint8_t*)0x7fff001fedbb = t643;
    *(uint8_t*)0x7fff001fedba = t644;
    *(uint8_t*)0x7fff001fedb9 = t645;
    *(uint64_t*)0x7fff001fedb8 = v7884;

    // 0x141cd97ae: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t646;
    *(uint8_t*)0x7fff001fed0e = t647;
    *(uint8_t*)0x7fff001fed0d = t648;
    *(uint8_t*)0x7fff001fed0c = t649;
    *(uint8_t*)0x7fff001fed0b = t650;
    *(uint8_t*)0x7fff001fed0a = t651;
    *(uint8_t*)0x7fff001fed09 = t652;
    *(uint64_t*)0x7fff001fed08 = v7919;

    // 0x141cd97cd: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t653;
    *(uint8_t*)0x7fff001fed16 = t654;
    *(uint8_t*)0x7fff001fed15 = t655;
    *(uint8_t*)0x7fff001fed14 = t656;
    *(uint8_t*)0x7fff001fed13 = t657;
    *(uint8_t*)0x7fff001fed12 = t658;
    *(uint8_t*)0x7fff001fed11 = t659;
    *(uint64_t*)0x7fff001fed10 = v7954;

    // 0x141cd97e8: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7987;

    // 0x141cd9803: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8020;

    // 0x141cd980e: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8035;

    // 0x141cd983f: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t660;
    *(uint8_t*)0x7fff001fed7e = t661;
    *(uint8_t*)0x7fff001fed7d = t662;
    *(uint8_t*)0x7fff001fed7c = t663;
    *(uint8_t*)0x7fff001fed7b = t664;
    *(uint8_t*)0x7fff001fed7a = t665;
    *(uint8_t*)0x7fff001fed79 = t666;
    *(uint64_t*)0x7fff001fed78 = v8092;

    // 0x141cd985f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t667;
    *(uint8_t*)0x7fff001fedee = t668;
    *(uint8_t*)0x7fff001feded = t669;
    *(uint8_t*)0x7fff001fedec = t670;
    *(uint8_t*)0x7fff001fedeb = t671;
    *(uint8_t*)0x7fff001fedea = t672;
    *(uint8_t*)0x7fff001fede9 = t673;
    *(uint64_t*)0x7fff001fede8 = v8135;

    // 0x141cd988c: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t674;
    *(uint8_t*)0x7fff001fee46 = t675;
    *(uint8_t*)0x7fff001fee45 = t676;
    *(uint8_t*)0x7fff001fee44 = t677;
    *(uint8_t*)0x7fff001fee43 = t678;
    *(uint8_t*)0x7fff001fee42 = t679;
    *(uint8_t*)0x7fff001fee41 = t680;
    *(uint64_t*)0x7fff001fee40 = v8199;

    // 0x141cd988f: mov qword ptr [r15 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t681;
    *(uint8_t*)0x7fff001fee4e = t682;
    *(uint8_t*)0x7fff001fee4d = t683;
    *(uint8_t*)0x7fff001fee4c = t684;
    *(uint8_t*)0x7fff001fee4b = t685;
    *(uint8_t*)0x7fff001fee4a = t686;
    *(uint8_t*)0x7fff001fee49 = t687;
    *(uint64_t*)0x7fff001fee48 = v8189;

    // 0x141cd9917: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t688;
    *(uint8_t*)0x7fff001fee76 = t689;
    *(uint8_t*)0x7fff001fee75 = t690;
    *(uint8_t*)0x7fff001fee74 = t691;
    *(uint8_t*)0x7fff001fee73 = t692;
    *(uint8_t*)0x7fff001fee72 = t693;
    *(uint8_t*)0x7fff001fee71 = t694;
    *(uint64_t*)0x7fff001fee70 = v8372;

    // 0x141cd991b: mov qword ptr [r15 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t695;
    *(uint8_t*)0x7fff001fee8e = t696;
    *(uint8_t*)0x7fff001fee8d = t697;
    *(uint8_t*)0x7fff001fee8c = t698;
    *(uint8_t*)0x7fff001fee8b = t699;
    *(uint8_t*)0x7fff001fee8a = t700;
    *(uint8_t*)0x7fff001fee89 = t701;
    *(uint64_t*)0x7fff001fee88 = v8288;

    // 0x141cd9951: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t702;
    *(uint8_t*)0x7fff001fef2e = t703;
    *(uint8_t*)0x7fff001fef2d = t704;
    *(uint8_t*)0x7fff001fef2c = t705;
    *(uint8_t*)0x7fff001fef2b = t706;
    *(uint8_t*)0x7fff001fef2a = t707;
    *(uint8_t*)0x7fff001fef29 = t708;
    *(uint64_t*)0x7fff001fef28 = v8438;

    // 0x141cd9973: mov qword ptr [r15 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t709;
    *(uint8_t*)0x7fff001fef36 = t710;
    *(uint8_t*)0x7fff001fef35 = t711;
    *(uint8_t*)0x7fff001fef34 = t712;
    *(uint8_t*)0x7fff001fef33 = t713;
    *(uint8_t*)0x7fff001fef32 = t714;
    *(uint8_t*)0x7fff001fef31 = t715;
    *(uint64_t*)0x7fff001fef30 = v8487;

    // 0x141cd99c3: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t716;
    *(uint8_t*)0x7fff001fef3e = t717;
    *(uint8_t*)0x7fff001fef3d = t718;
    *(uint8_t*)0x7fff001fef3c = t719;
    *(uint8_t*)0x7fff001fef3b = t720;
    *(uint8_t*)0x7fff001fef3a = t721;
    *(uint8_t*)0x7fff001fef39 = t722;
    *(uint64_t*)0x7fff001fef38 = v8572;

    // 0x141cd9a02: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t723;
    *(uint8_t*)0x7fff001fef9e = t724;
    *(uint8_t*)0x7fff001fef9d = t725;
    *(uint8_t*)0x7fff001fef9c = t726;
    *(uint8_t*)0x7fff001fef9b = t727;
    *(uint8_t*)0x7fff001fef9a = t728;
    *(uint8_t*)0x7fff001fef99 = t729;
    *(uint64_t*)0x7fff001fef98 = v8630;

    // 0x141cd9a5d: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t730;
    *(uint8_t*)0x7fff001fefb6 = t731;
    *(uint8_t*)0x7fff001fefb5 = t732;
    *(uint8_t*)0x7fff001fefb4 = t733;
    *(uint8_t*)0x7fff001fefb3 = t734;
    *(uint8_t*)0x7fff001fefb2 = t735;
    *(uint8_t*)0x7fff001fefb1 = t736;
    *(uint64_t*)0x7fff001fefb0 = v8743;

    // 0x141cd9a80: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0xa7;
    *(uint8_t*)0x7fff001fefdd = 0x3e;
    *(uint8_t*)0x7fff001fefdc = 0x7a;
    *(uint8_t*)0x7fff001fefdb = 0xd6;
    *(uint8_t*)0x7fff001fefda = 0xf9;
    *(uint8_t*)0x7fff001fefd9 = 0x16;
    *(uint64_t*)0x7fff001fefd8 = v8782;

    // 0x141cd9ab7: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x1e;
    *(uint8_t*)0x7fff001fefe6 = 0xfe;
    *(uint8_t*)0x7fff001fefe5 = 0x6b;
    *(uint8_t*)0x7fff001fefe4 = 0x43;
    *(uint8_t*)0x7fff001fefe3 = 0x38;
    *(uint8_t*)0x7fff001fefe2 = 0xad;
    *(uint8_t*)0x7fff001fefe1 = 0x7d;
    *(uint64_t*)0x7fff001fefe0 = v8829;

    // 0x141cd9ac8: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xe2;
    *(uint8_t*)0x7fff001fefee = 0xf6;
    *(uint8_t*)0x7fff001fefed = 0xe2;
    *(uint8_t*)0x7fff001fefec = 0xe6;
    *(uint8_t*)0x7fff001fefeb = 0x61;
    *(uint8_t*)0x7fff001fefea = 0x7;
    *(uint8_t*)0x7fff001fefe9 = 0x31;
    *(uint64_t*)0x7fff001fefe8 = v8848;

    // 0x141cd9ae3: mov qword ptr [r15 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xeb;
    *(uint8_t*)0x7fff001feff6 = 0x21;
    *(uint8_t*)0x7fff001feff5 = 0x50;
    *(uint8_t*)0x7fff001feff4 = 0x27;
    *(uint8_t*)0x7fff001feff3 = 0x54;
    *(uint8_t*)0x7fff001feff2 = 0xe4;
    *(uint8_t*)0x7fff001feff1 = 0x71;
    *(uint64_t*)0x7fff001feff0 = v8871;

    // 0x140472a11: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x140472a16;

    // 0x140472a1e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x140472a22;

    // 0x2989181089e87f88: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t737;
    *(uint8_t*)0x2989181089e87f88 = t737;

    // 0x2989181089e87f8a: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t738;
    *(uint8_t*)0x2989181089e87f88 = t738;

    // 0x2989181089e87f8c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t739;
    *(uint8_t*)0x2989181089e87f88 = t739;

    // 0x2989181089e87f8e: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t740;
    *(uint8_t*)0x2989181089e87f88 = t740;

    // 0x2989181089e87f90: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t741;
    *(uint8_t*)0x2989181089e87f88 = t741;

    // 0x2989181089e87f92: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t742;
    *(uint8_t*)0x2989181089e87f88 = t742;

    // 0x2989181089e87f94: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t743;
    *(uint8_t*)0x2989181089e87f88 = t743;

    // 0x2989181089e87f96: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t744;
    *(uint8_t*)0x2989181089e87f88 = t744;

    // 0x2989181089e87f98: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t745;
    *(uint8_t*)0x2989181089e87f88 = t745;

    // 0x2989181089e87f9a: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t746;
    *(uint8_t*)0x2989181089e87f88 = t746;

    // 0x2989181089e87f9c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t747;
    *(uint8_t*)0x2989181089e87f88 = t747;

    // 0x2989181089e87f9e: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t748;
    *(uint8_t*)0x2989181089e87f88 = t748;

    // 0x2989181089e87fa0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t749;
    *(uint8_t*)0x2989181089e87f88 = t749;

    // 0x2989181089e87fa2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t750;
    *(uint8_t*)0x2989181089e87f88 = t750;

    // 0x2989181089e87fa4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t751;
    *(uint8_t*)0x2989181089e87f88 = t751;

    // 0x2989181089e87fa6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t752;
    *(uint8_t*)0x2989181089e87f88 = t752;

    // 0x2989181089e87fa8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t753;
    *(uint8_t*)0x2989181089e87f88 = t753;

    // 0x2989181089e87faa: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t754;
    *(uint8_t*)0x2989181089e87f88 = t754;

    // 0x2989181089e87fac: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t755;
    *(uint8_t*)0x2989181089e87f88 = t755;

    // 0x2989181089e87fae: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t756;
    *(uint8_t*)0x2989181089e87f88 = t756;

    // 0x2989181089e87fb0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t757;
    *(uint8_t*)0x2989181089e87f88 = t757;

    // 0x2989181089e87fb2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t758;
    *(uint8_t*)0x2989181089e87f88 = t758;

    // 0x2989181089e87fb4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t759;
    *(uint8_t*)0x2989181089e87f88 = t759;

    // 0x2989181089e87fb6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t760;
    *(uint8_t*)0x2989181089e87f88 = t760;

    // 0x2989181089e87fb8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t761;
    *(uint8_t*)0x2989181089e87f88 = t761;

    // 0x2989181089e87fba: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t762;
    *(uint8_t*)0x2989181089e87f88 = t762;

    // 0x2989181089e87fbc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t763;
    *(uint8_t*)0x2989181089e87f88 = t763;

    // 0x2989181089e87fbe: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t764;
    *(uint8_t*)0x2989181089e87f88 = t764;

    // 0x2989181089e87fc0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t765;
    *(uint8_t*)0x2989181089e87f88 = t765;

    // 0x2989181089e87fc2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t766;
    *(uint8_t*)0x2989181089e87f88 = t766;

    // 0x2989181089e87fc4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t767;
    *(uint8_t*)0x2989181089e87f88 = t767;

    // 0x2989181089e87fc6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t768;
    *(uint8_t*)0x2989181089e87f88 = t768;

    // 0x2989181089e87fc8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t769;
    *(uint8_t*)0x2989181089e87f88 = t769;

    // 0x2989181089e87fca: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t770;
    *(uint8_t*)0x2989181089e87f88 = t770;

    // 0x2989181089e87fcc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t771;
    *(uint8_t*)0x2989181089e87f88 = t771;

    // 0x2989181089e87fce: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t772;
    *(uint8_t*)0x2989181089e87f88 = t772;

    // 0x2989181089e87fd0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t773;
    *(uint8_t*)0x2989181089e87f88 = t773;

    // 0x2989181089e87fd2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t774;
    *(uint8_t*)0x2989181089e87f88 = t774;

    // 0x2989181089e87fd4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t775;
    *(uint8_t*)0x2989181089e87f88 = t775;

    // 0x2989181089e87fd6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t776;
    *(uint8_t*)0x2989181089e87f88 = t776;

    // 0x2989181089e87fd8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t777;
    *(uint8_t*)0x2989181089e87f88 = t777;

    // 0x2989181089e87fda: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t778;
    *(uint8_t*)0x2989181089e87f88 = t778;

    // 0x2989181089e87fdc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t779;
    *(uint8_t*)0x2989181089e87f88 = t779;
```
