# Devirtualized pseudocode — chain bdll_1803a9f2b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a9f2b` |
| seed | `0xdb76dcf3cfc69874` |
| insns_emulated | `10000` |
| expected_insns | `1083` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a9189` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2132 |
| raw mem_writes | 17747 |
| stmts after lifting | 19879 |
| constant-only writes before fold | 18287 |
| constant-only writes after fold  | 18287 |
| byte-stores coalesced | 266 |
| stmts killed by DCE | 17579 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a918b
```

## CSE common sub-expressions

```
    t1 = (v3826 ^ v3824)
    t2 = (v3828 * v3824)
    t3 = (v3869 >> 0x10)
    t4 = (v3880 >> 0x20)
    t5 = zext<?>(v3889)
    t6 = (v3882 >> (zext<64>(extract<7:0>(v3873)) & 0x3f))
    t7 = (v3901 ^ v3899)
    t8 = (v3903 * v3899)
    t9 = (v3914 >> 0x10)
   t10 = (v3945 >> 0x20)
   t11 = zext<?>(v3954)
   t12 = (v3947 >> (zext<64>(extract<7:0>(v3918)) & 0x3f))
   t13 = (v3892 ^ v3835)
   t14 = (v3964 * v3824)
   t15 = (v3957 ^ v3910)
   t16 = (v3995 ^ v3982)
   t17 = (v3997 * v3982)
   t18 = (v4008 >> 0x10)
   t19 = (v3975 * v3899)
   t20 = (v3971 ^ v4023)
   t21 = (v4034 >> 0x20)
   t22 = zext<?>(v4043)
   t23 = (v4036 >> (zext<64>(extract<7:0>(v4016)) & 0x3f))
   t24 = (v4053 ^ v4027)
   t25 = (v4046 ^ v4004)
   t26 = (v4062 * v3982)
   t27 = (v4069 ^ v4023)
   t28 = (v4091 ^ v4073)
   t29 = (v4093 | v4055)
   t30 = concat(extract<63:8>(v4027), ((v4116 == 1) ? 0x1 : 0x0))
   t31 = (v4122 ^ v4120)
   t32 = (v4124 * v4120)
   t33 = (v4135 >> 0x10)
   t34 = (v4146 >> 0x20)
   t35 = zext<?>(v4155)
   t36 = (v4148 >> (zext<64>(extract<7:0>(v4139)) & 0x3f))
   t37 = (v4158 ^ v4131)
   t38 = (v4165 * v4120)
   t39 = concat(extract<63:8>(v4027), 0x0)
   t40 = (v4172 ^ v4023)
   t41 = concat(0x0, ((v4198 == 1) ? 0x1 : 0x0))
   t42 = (v4895 - v5155)
   t43 = (v5133 + v5157)
   t44 = (v5266 - v5044)
   t45 = (v5268 + v5259)
   t46 = (v5284 + v5276)
   t47 = (v6207 ^ v6205)
   t48 = (v6209 * v6205)
   t49 = (v6220 >> 0x10)
   t50 = (v6241 >> 0x20)
   t51 = zext<?>(v6250)
   t52 = (v6243 >> (zext<64>(extract<7:0>(v6224)) & 0x3f))
   t53 = (v6253 ^ v6216)
   t54 = (v6260 * v6205)
   t55 = (v6267 ^ v4023)
   t56 = (v6305 - v6136)
   t57 = (v6355 + v6347)
   t58 = (v6549 ^ v6573)
   t59 = (v6804 - v6813)
   t60 = (v6844 - v6813)
   t61 = (v6848 - v6825)
   t62 = (v6864 + v6856)
   t63 = (v6952 - v6942)
   t64 = (v7143 - v7141)
   t65 = (v7145 + v7153)
   t66 = (v7187 + v7171)
   t67 = (v7179 - v7197)
   t68 = (v7209 + v7201)
   t69 = (v7145 - v7223)
   t70 = (v7239 + v7247)
   t71 = (v7257 + v6575)
   t72 = (v7265 - v7197)
   t73 = (v7223 + v7141)
   t74 = (v7359 + v7351)
   t75 = (v7404 - v7396)
   t76 = (v7414 - v6998)
   t77 = (v7416 - v7010)
   t78 = (v7432 - v6998)
   t79 = (v7434 - v7010)
   t80 = (v7669 - v7662)
   t81 = (v7707 - v7715)
   t82 = (v7863 + v7855)
   t83 = -(v7855)
   t84 = (v7965 - v7937)
   t85 = (v7985 + v7983)
   t86 = zext<?>(v9363)
   t87 = (v9381 ^ v9379)
   t88 = (v9385 * v9379)
   t89 = (v9426 >> 0x1c)
   t90 = (v9441 >> 0x20)
   t91 = zext<?>(v9450)
   t92 = (v9443 >> (zext<64>(extract<7:0>(v9430)) & 0x3f))
   t93 = (v9453 ^ v9392)
   t94 = (v9478 ^ v9476)
   t95 = (v9480 * v9476)
   t96 = (v9491 >> 0x1c)
   t97 = (v9469 * v9379)
   t98 = (v9508 >> 0x20)
   t99 = zext<?>(v9517)
  t100 = (v9510 >> (zext<64>(extract<7:0>(v9497)) & 0x3f))
  t101 = (v9520 ^ v9487)
  t102 = (v9527 * v9476)
  t103 = (v9504 ^ v9534)
  t104 = (v9383 ^ v9549)
  t105 = (v9564 * v9549)
  t106 = (v9575 >> 0x1c)
  t107 = (v9547 ^ v9538)
  t108 = (v9597 >> 0x20)
  t109 = zext<?>(v9606)
  t110 = (v9599 >> (zext<64>(extract<7:0>(v9583)) & 0x3f))
  t111 = (v9467 - v9437)
  t112 = (v9609 ^ v9571)
  t113 = (v9635 * v9549)
  t114 = (v9652 ^ v9545)
  t115 = (v9676 ^ v9656)
  t116 = (v9678 | v9590)
  t117 = concat(0x0, ((v9697 == 1) ? 0x1 : 0x0))
  t118 = (v9551 ^ v9701)
  t119 = (v9703 * v9701)
  t120 = (v9714 >> 0x1c)
  t121 = (v9725 >> 0x20)
  t122 = zext<?>(v9734)
  t123 = (v9727 >> (zext<64>(extract<7:0>(v9718)) & 0x3f))
  t124 = (v9737 ^ v9710)
  t125 = (v9744 * v9701)
  t126 = (v9751 ^ v9663)
  t127 = (v9644 + v9616)
  t128 = concat(0x0, ((v9770 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v9778)
  t130 = (v9772 * v9779)
  t131 = concat(extract<63:8>(v9663), 0x1)
  t132 = (v9891 - v9437)
  t133 = (v9644 + v9904)
  t134 = (v9923 - v9797)
  t135 = (v9460 + v9437)
  t136 = (v9939 + v9797)
  t137 = (v9947 + v10044)
  t138 = (v10526 * v10561)
  t139 = (v10553 + v10563)
  t140 = concat(extract<63:8>(v10048), 0x5c)
  t141 = zext<?>(v10655)
  t142 = zext<?>(v10708)
  t143 = zext<?>(v10805)
  t144 = zext<?>(v10897)
  t145 = (v10978 + v10970)
  t146 = (v11002 | v10561)
  t147 = (v11004 * v10980)
  t148 = (v10970 + v9904)
  t149 = (v11015 - v11011)
  t150 = (v10961 + v9437)
  t151 = (v11035 + v11011)
  t152 = (v11043 + v11031)
  t153 = (v11653 ^ v11651)
  t154 = (v11655 * v11651)
  t155 = (v11666 >> 0x1c)
  t156 = (v11697 >> 0x20)
  t157 = zext<?>(v11706)
  t158 = (v11699 >> (zext<64>(extract<7:0>(v11672)) & 0x3f))
  t159 = (v11709 ^ v11662)
  t160 = (v11716 * v11651)
  t161 = (v11723 ^ v9545)
  t162 = (v11857 + v11831)
  t163 = (v13585 >> 0x27)
  t164 = (v13594 - v13587)
  t165 = (v13841 & v13583)
  t166 = (v13926 - v13919)
  t167 = (v13959 * v13583)
  t168 = (v14056 - v14048)
  t169 = (v14066 + v14058)
  t170 = (v14742 << 0x27)
  t171 = (v14762 | v14575)
  t172 = extract<63:56>(v2059)
  t173 = extract<55:48>(v2059)
  t174 = extract<47:40>(v2059)
  t175 = extract<39:32>(v2059)
  t176 = extract<31:24>(v2059)
  t177 = extract<23:16>(v2059)
  t178 = extract<15:8>(v2059)
  t179 = extract<63:56>(v2050)
  t180 = extract<55:48>(v2050)
  t181 = extract<47:40>(v2050)
  t182 = extract<39:32>(v2050)
  t183 = extract<31:24>(v2050)
  t184 = extract<23:16>(v2050)
  t185 = extract<15:8>(v2050)
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2049)
  t201 = extract<55:48>(v2049)
  t202 = extract<47:40>(v2049)
  t203 = extract<39:32>(v2049)
  t204 = extract<31:24>(v2049)
  t205 = extract<23:16>(v2049)
  t206 = extract<15:8>(v2049)
  t207 = extract<63:56>(v2055)
  t208 = extract<55:48>(v2055)
  t209 = extract<47:40>(v2055)
  t210 = extract<39:32>(v2055)
  t211 = extract<31:24>(v2055)
  t212 = extract<23:16>(v2055)
  t213 = extract<15:8>(v2055)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2051)
  t222 = extract<55:48>(v2051)
  t223 = extract<47:40>(v2051)
  t224 = extract<39:32>(v2051)
  t225 = extract<31:24>(v2051)
  t226 = extract<23:16>(v2051)
  t227 = extract<15:8>(v2051)
  t228 = extract<63:56>(v2247)
  t229 = extract<55:48>(v2247)
  t230 = extract<47:40>(v2247)
  t231 = extract<39:32>(v2247)
  t232 = extract<31:24>(v2247)
  t233 = extract<23:16>(v2247)
  t234 = extract<15:8>(v2247)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<31:0>(v3873)
  t257 = extract<31:0>(v3918)
  t258 = extract<63:56>(v3822)
  t259 = extract<55:48>(v3822)
  t260 = extract<47:40>(v3822)
  t261 = extract<39:32>(v3822)
  t262 = extract<31:24>(v3822)
  t263 = extract<23:16>(v3822)
  t264 = extract<15:8>(v3822)
  t265 = extract<31:0>(v4016)
  t266 = extract<63:56>(v4023)
  t267 = extract<55:48>(v4023)
  t268 = extract<47:40>(v4023)
  t269 = extract<39:32>(v4023)
  t270 = extract<31:24>(v4023)
  t271 = extract<23:16>(v4023)
  t272 = extract<15:8>(v4023)
  t273 = extract<31:0>(v4139)
  t274 = (v4183 - v4190)
  t275 = extract<63:56>(v4895)
  t276 = extract<55:48>(v4895)
  t277 = extract<47:40>(v4895)
  t278 = extract<39:32>(v4895)
  t279 = extract<31:24>(v4895)
  t280 = extract<23:16>(v4895)
  t281 = extract<15:8>(v4895)
  t282 = extract<63:56>(v4923)
  t283 = extract<55:48>(v4923)
  t284 = extract<47:40>(v4923)
  t285 = extract<39:32>(v4923)
  t286 = extract<31:24>(v4923)
  t287 = extract<23:16>(v4923)
  t288 = extract<15:8>(v4923)
  t289 = extract<63:56>(v4936)
  t290 = extract<55:48>(v4936)
  t291 = extract<47:40>(v4936)
  t292 = extract<39:32>(v4936)
  t293 = extract<31:24>(v4936)
  t294 = extract<23:16>(v4936)
  t295 = extract<15:8>(v4936)
  t296 = extract<63:56>(v4949)
  t297 = extract<55:48>(v4949)
  t298 = extract<47:40>(v4949)
  t299 = extract<39:32>(v4949)
  t300 = extract<31:24>(v4949)
  t301 = extract<23:16>(v4949)
  t302 = extract<15:8>(v4949)
  t303 = extract<63:56>(v4962)
  t304 = extract<55:48>(v4962)
  t305 = extract<47:40>(v4962)
  t306 = extract<39:32>(v4962)
  t307 = extract<31:24>(v4962)
  t308 = extract<23:16>(v4962)
  t309 = extract<15:8>(v4962)
  t310 = extract<63:56>(v4975)
  t311 = extract<55:48>(v4975)
  t312 = extract<47:40>(v4975)
  t313 = extract<39:32>(v4975)
  t314 = extract<31:24>(v4975)
  t315 = extract<23:16>(v4975)
  t316 = extract<15:8>(v4975)
  t317 = extract<63:56>(v5157)
  t318 = extract<55:48>(v5157)
  t319 = extract<47:40>(v5157)
  t320 = extract<39:32>(v5157)
  t321 = extract<31:24>(v5157)
  t322 = extract<23:16>(v5157)
  t323 = extract<15:8>(v5157)
  t324 = extract<31:0>(v6224)
  t325 = extract<63:56>(v6271)
  t326 = extract<55:48>(v6271)
  t327 = extract<47:40>(v6271)
  t328 = extract<39:32>(v6271)
  t329 = extract<31:24>(v6271)
  t330 = extract<23:16>(v6271)
  t331 = extract<15:8>(v6271)
  t332 = extract<63:56>(v6575)
  t333 = extract<55:48>(v6575)
  t334 = extract<47:40>(v6575)
  t335 = extract<39:32>(v6575)
  t336 = extract<31:24>(v6575)
  t337 = extract<23:16>(v6575)
  t338 = extract<15:8>(v6575)
  t339 = extract<63:56>(v6825)
  t340 = extract<55:48>(v6825)
  t341 = extract<47:40>(v6825)
  t342 = extract<39:32>(v6825)
  t343 = extract<31:24>(v6825)
  t344 = extract<23:16>(v6825)
  t345 = extract<15:8>(v6825)
  t346 = extract<63:56>(v6965)
  t347 = extract<55:48>(v6965)
  t348 = extract<47:40>(v6965)
  t349 = extract<39:32>(v6965)
  t350 = extract<31:24>(v6965)
  t351 = extract<23:16>(v6965)
  t352 = extract<15:8>(v6965)
  t353 = extract<63:56>(v7375)
  t354 = extract<55:48>(v7375)
  t355 = extract<47:40>(v7375)
  t356 = extract<39:32>(v7375)
  t357 = extract<31:24>(v7375)
  t358 = extract<23:16>(v7375)
  t359 = extract<15:8>(v7375)
  t360 = extract<63:56>(v7894)
  t361 = extract<55:48>(v7894)
  t362 = extract<47:40>(v7894)
  t363 = extract<39:32>(v7894)
  t364 = extract<31:24>(v7894)
  t365 = extract<23:16>(v7894)
  t366 = extract<15:8>(v7894)
  t367 = extract<63:56>(v8258)
  t368 = extract<55:48>(v8258)
  t369 = extract<47:40>(v8258)
  t370 = extract<39:32>(v8258)
  t371 = extract<31:24>(v8258)
  t372 = extract<23:16>(v8258)
  t373 = extract<15:8>(v8258)
  t374 = extract<63:56>(v8262)
  t375 = extract<55:48>(v8262)
  t376 = extract<47:40>(v8262)
  t377 = extract<39:32>(v8262)
  t378 = extract<31:24>(v8262)
  t379 = extract<23:16>(v8262)
  t380 = extract<15:8>(v8262)
  t381 = extract<63:56>(v8278)
  t382 = extract<55:48>(v8278)
  t383 = extract<47:40>(v8278)
  t384 = extract<39:32>(v8278)
  t385 = extract<31:24>(v8278)
  t386 = extract<23:16>(v8278)
  t387 = extract<15:8>(v8278)
  t388 = extract<63:56>(v8236)
  t389 = extract<55:48>(v8236)
  t390 = extract<47:40>(v8236)
  t391 = extract<39:32>(v8236)
  t392 = extract<31:24>(v8236)
  t393 = extract<23:16>(v8236)
  t394 = extract<15:8>(v8236)
  t395 = extract<63:56>(v8270)
  t396 = extract<55:48>(v8270)
  t397 = extract<47:40>(v8270)
  t398 = extract<39:32>(v8270)
  t399 = extract<31:24>(v8270)
  t400 = extract<23:16>(v8270)
  t401 = extract<15:8>(v8270)
  t402 = extract<63:56>(v8614)
  t403 = extract<55:48>(v8614)
  t404 = extract<47:40>(v8614)
  t405 = extract<39:32>(v8614)
  t406 = extract<31:24>(v8614)
  t407 = extract<23:16>(v8614)
  t408 = extract<15:8>(v8614)
  t409 = extract<63:56>(v8611)
  t410 = extract<55:48>(v8611)
  t411 = extract<47:40>(v8611)
  t412 = extract<39:32>(v8611)
  t413 = extract<31:24>(v8611)
  t414 = extract<23:16>(v8611)
  t415 = extract<15:8>(v8611)
  t416 = extract<63:56>(v8556)
  t417 = extract<55:48>(v8556)
  t418 = extract<47:40>(v8556)
  t419 = extract<39:32>(v8556)
  t420 = extract<31:24>(v8556)
  t421 = extract<23:16>(v8556)
  t422 = extract<15:8>(v8556)
  t423 = extract<63:56>(v8626)
  t424 = extract<55:48>(v8626)
  t425 = extract<47:40>(v8626)
  t426 = extract<39:32>(v8626)
  t427 = extract<31:24>(v8626)
  t428 = extract<23:16>(v8626)
  t429 = extract<15:8>(v8626)
  t430 = extract<63:56>(v8623)
  t431 = extract<55:48>(v8623)
  t432 = extract<47:40>(v8623)
  t433 = extract<39:32>(v8623)
  t434 = extract<31:24>(v8623)
  t435 = extract<23:16>(v8623)
  t436 = extract<15:8>(v8623)
  t437 = extract<63:56>(v8818)
  t438 = extract<55:48>(v8818)
  t439 = extract<47:40>(v8818)
  t440 = extract<39:32>(v8818)
  t441 = extract<31:24>(v8818)
  t442 = extract<23:16>(v8818)
  t443 = extract<15:8>(v8818)
  t444 = extract<63:56>(v8617)
  t445 = extract<55:48>(v8617)
  t446 = extract<47:40>(v8617)
  t447 = extract<39:32>(v8617)
  t448 = extract<31:24>(v8617)
  t449 = extract<23:16>(v8617)
  t450 = extract<15:8>(v8617)
  t451 = extract<63:56>(v8282)
  t452 = extract<55:48>(v8282)
  t453 = extract<47:40>(v8282)
  t454 = extract<39:32>(v8282)
  t455 = extract<31:24>(v8282)
  t456 = extract<23:16>(v8282)
  t457 = extract<15:8>(v8282)
  t458 = extract<63:56>(v8292)
  t459 = extract<55:48>(v8292)
  t460 = extract<47:40>(v8292)
  t461 = extract<39:32>(v8292)
  t462 = extract<31:24>(v8292)
  t463 = extract<23:16>(v8292)
  t464 = extract<15:8>(v8292)
  t465 = zext<?>(v8653)
  t466 = extract<31:0>(v9430)
  t467 = extract<31:0>(v9497)
  t468 = extract<63:56>(v9383)
  t469 = extract<55:48>(v9383)
  t470 = extract<47:40>(v9383)
  t471 = extract<39:32>(v9383)
  t472 = extract<31:24>(v9363)
  t473 = extract<23:16>(v9363)
  t474 = extract<15:8>(v9363)
  t475 = extract<31:0>(v9583)
  t476 = extract<63:56>(v9616)
  t477 = extract<55:48>(v9616)
  t478 = extract<47:40>(v9616)
  t479 = extract<39:32>(v9616)
  t480 = extract<31:24>(v9616)
  t481 = extract<23:16>(v9616)
  t482 = extract<15:8>(v9616)
  t483 = extract<63:56>(v9545)
  t484 = extract<55:48>(v9545)
  t485 = extract<47:40>(v9545)
  t486 = extract<39:32>(v9545)
  t487 = extract<31:24>(v9545)
  t488 = extract<23:16>(v9545)
  t489 = extract<15:8>(v9545)
  t490 = extract<31:0>(v9718)
  t491 = (v9755 - v9762)
  t492 = (extract<31:0>(v9776) & extract<31:0>(v9699))
  t493 = extract<63:56>(v9779)
  t494 = extract<55:48>(v9779)
  t495 = extract<47:40>(v9779)
  t496 = extract<39:32>(v9779)
  t497 = extract<31:24>(v9778)
  t498 = extract<23:16>(v9778)
  t499 = extract<15:8>(v9778)
  t500 = extract<63:56>(v9437)
  t501 = extract<55:48>(v9437)
  t502 = extract<47:40>(v9437)
  t503 = extract<39:32>(v9437)
  t504 = extract<31:24>(v9437)
  t505 = extract<23:16>(v9437)
  t506 = extract<15:8>(v9437)
  t507 = extract<63:56>(v9904)
  t508 = extract<55:48>(v9904)
  t509 = extract<47:40>(v9904)
  t510 = extract<39:32>(v9904)
  t511 = extract<31:24>(v9904)
  t512 = extract<23:16>(v9904)
  t513 = extract<15:8>(v9904)
  t514 = extract<63:56>(v10439)
  t515 = extract<55:48>(v10439)
  t516 = extract<47:40>(v10439)
  t517 = extract<39:32>(v10439)
  t518 = extract<31:24>(v10439)
  t519 = extract<23:16>(v10439)
  t520 = extract<15:8>(v10439)
  t521 = extract<63:56>(v10480)
  t522 = extract<55:48>(v10480)
  t523 = extract<47:40>(v10480)
  t524 = extract<39:32>(v10480)
  t525 = extract<31:24>(v10480)
  t526 = extract<23:16>(v10480)
  t527 = extract<15:8>(v10480)
  t528 = extract<31:0>(v10653)
  t529 = extract<63:56>(v11051)
  t530 = extract<55:48>(v11051)
  t531 = extract<47:40>(v11051)
  t532 = extract<39:32>(v11051)
  t533 = extract<31:24>(v11051)
  t534 = extract<23:16>(v11051)
  t535 = extract<15:8>(v11051)
  t536 = extract<31:0>(v11672)
  t537 = extract<63:56>(v11727)
  t538 = extract<55:48>(v11727)
  t539 = extract<47:40>(v11727)
  t540 = extract<39:32>(v11727)
  t541 = extract<31:24>(v11727)
  t542 = extract<23:16>(v11727)
  t543 = extract<15:8>(v11727)
  t544 = extract<63:56>(v13654)
  t545 = extract<55:48>(v13654)
  t546 = extract<47:40>(v13654)
  t547 = extract<39:32>(v13654)
  t548 = extract<31:24>(v13654)
  t549 = extract<23:16>(v13654)
  t550 = extract<15:8>(v13654)
  t551 = extract<63:56>(v13940)
  t552 = extract<55:48>(v13940)
  t553 = extract<47:40>(v13940)
  t554 = extract<39:32>(v13940)
  t555 = extract<31:24>(v13940)
  t556 = extract<23:16>(v13940)
  t557 = extract<15:8>(v13940)
  t558 = extract<63:56>(v13980)
  t559 = extract<55:48>(v13980)
  t560 = extract<47:40>(v13980)
  t561 = extract<39:32>(v13980)
  t562 = extract<31:24>(v13980)
  t563 = extract<23:16>(v13980)
  t564 = extract<15:8>(v13980)
  t565 = extract<63:56>(v14569)
  t566 = extract<55:48>(v14569)
  t567 = extract<47:40>(v14569)
  t568 = extract<39:32>(v14569)
  t569 = extract<31:24>(v14569)
  t570 = extract<23:16>(v14569)
  t571 = extract<15:8>(v14569)
  t572 = extract<63:56>(v14573)
  t573 = extract<55:48>(v14573)
  t574 = extract<47:40>(v14573)
  t575 = extract<39:32>(v14573)
  t576 = extract<31:24>(v14573)
  t577 = extract<23:16>(v14573)
  t578 = extract<15:8>(v14573)
  t579 = extract<63:56>(v14589)
  t580 = extract<55:48>(v14589)
  t581 = extract<47:40>(v14589)
  t582 = extract<39:32>(v14589)
  t583 = extract<31:24>(v14589)
  t584 = extract<23:16>(v14589)
  t585 = extract<15:8>(v14589)
  t586 = extract<63:56>(v14547)
  t587 = extract<55:48>(v14547)
  t588 = extract<47:40>(v14547)
  t589 = extract<39:32>(v14547)
  t590 = extract<31:24>(v14547)
  t591 = extract<23:16>(v14547)
  t592 = extract<15:8>(v14547)
  t593 = extract<63:56>(v14603)
  t594 = extract<55:48>(v14603)
  t595 = extract<47:40>(v14603)
  t596 = extract<39:32>(v14603)
  t597 = extract<31:24>(v14603)
  t598 = extract<23:16>(v14603)
  t599 = extract<15:8>(v14603)
  t600 = extract<63:56>(v14581)
  t601 = extract<55:48>(v14581)
  t602 = extract<47:40>(v14581)
  t603 = extract<39:32>(v14581)
  t604 = extract<31:24>(v14581)
  t605 = extract<23:16>(v14581)
  t606 = extract<15:8>(v14581)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bed5d1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18108a94a: mov rbp, rsp
    rbp = v2770;

    // 0x18108a954: mov rax, r12
    rax = v2673;

    // 0x18108a957: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18108a95f: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x18108a967: mov rsi, qword ptr [rax + 0x198]
    rsi = v2731;

    // 0x18108a96e: mov r13, rax
    r13 = v2792;

    // 0x18108a9ce: imul rcx, rdx
    rcx = v2901;

    // 0x18108a9e4: mov r8, rdx
    r8 = v2930;

    // 0x18108aa10: mov rbx, r8
    rbx = v2932;

    // 0x18108aa19: add r9, rdx
    r9 = v3006;

    // 0x18108aa2c: mov rdx, rsi
    rdx = v2798;

    // 0x18108aa43: mov rsi, r12
    rsi = v2796;

    // 0x18108aa46: xor rsi, rax
    rsi = v3065;

    // 0x18108aa50: mov r15, rdx
    r15 = v3042;

    // 0x18108aa5b: mov rdx, rsi
    rdx = v3076;

    // 0x18108aa64: mov r9, rsi
    r9 = v3076;

    // 0x18108aa7a: mov r8, r12
    r8 = v2796;

    // 0x18108aa7d: xor r8, rdi
    r8 = v3128;

    // 0x18108aa84: mov rdx, r8
    rdx = v3139;

    // 0x18108aa94: mov rax, r8
    rax = v3139;

    // 0x18108aacf: mov rsi, r12
    rsi = v2796;

    // 0x18108aad2: xor rsi, rax
    rsi = v3230;

    // 0x18108aad9: mov rdx, rsi
    rdx = v3241;

    // 0x18108aae9: mov rdi, rsi
    rdi = v3241;

    // 0x18108ab2d: mov rsi, r12
    rsi = v2796;

    // 0x18108ab30: xor rsi, rax
    rsi = v3347;

    // 0x18108ab37: mov rdx, rsi
    rdx = v3358;

    // 0x18108ab40: mov rdi, rsi
    rdi = v3358;

    // 0x18108ab7f: mov rdi, r12
    rdi = v2796;

    // 0x18108ab82: xor rdi, rax
    rdi = v3459;

    // 0x18108ab94: mov rsi, rdi
    rsi = v3470;

    // 0x18108ab9d: mov rdx, rdi
    rdx = v3470;

    // 0x18108abb3: mov r14, r12
    r14 = v2796;

    // 0x18108abb6: xor r14, r10
    r14 = v3520;

    // 0x18108abbd: mov rsi, r14
    rsi = v3531;

    // 0x18108abc6: mov r11, r14
    r11 = v3531;

    // 0x18108abd9: xor r11, r14
    r11 = v3531;

    // 0x18108abed: mov rdi, r12
    rdi = v2796;

    // 0x18108abf0: xor rdi, rax
    rdi = v3582;

    // 0x18108abf7: mov rsi, rdi
    rsi = v3604;

    // 0x18108ac0b: mov r10, rdi
    r10 = v3604;

    // 0x18108ac24: xor r10, rdi
    r10 = v3604;

    // 0x18108ac48: mov r10, r15
    r10 = v3082;

    // 0x18108ac62: mov r11, r12
    r11 = v2796;

    // 0x18108ac65: xor r11, rdi
    r11 = v3734;

    // 0x18108ac6c: mov rsi, r11
    rsi = v3745;

    // 0x18108ac75: mov r14, r11
    r14 = v3745;

    // 0x18108ac81: xor r14, r11
    r14 = v3745;

    // 0x18108ac9f: mov r15, qword ptr [r13 + 0x120]
    r15 = v2058;

    // 0x18108acb0: mov r14, r15
    r14 = v3822;

    // 0x18108acb3: xor r14, r11
    r14 = t1;

    // 0x18108acb6: imul r14, r11
    r14 = t2;

    // 0x18108acbd: mov r12, r10
    r12 = v3712;

    // 0x18108acca: mov rsi, r14
    rsi = v3835;

    // 0x18108accf: shr rsi, cl
    rsi = t3;

    // 0x18108acd2: mov rdi, r14
    rdi = v3835;

    // 0x18108acd5: shr rdi, 0x20
    rdi = t4;

    // 0x18108acd9: mov ecx, esi
    rcx = t5;

    // 0x18108acdb: shr rdi, cl
    rdi = t6;

    // 0x18108ace8: mov r13, r15
    r13 = v3822;

    // 0x18108aceb: xor r13, r10
    r13 = t7;

    // 0x18108acee: imul r13, r10
    r13 = t8;

    // 0x18108acf2: mov rsi, r13
    rsi = v3910;

    // 0x18108acf7: shr rsi, cl
    rsi = t9;

    // 0x18108ad06: mov r9, r13
    r9 = v3910;

    // 0x18108ad09: shr r9, 0x20
    r9 = t10;

    // 0x18108ad0d: mov ecx, esi
    rcx = t11;

    // 0x18108ad0f: shr r9, cl
    r9 = t12;

    // 0x18108ad12: xor rdi, r14
    rdi = t13;

    // 0x18108ad15: imul rdi, r11
    rdi = t14;

    // 0x18108ad19: xor r9, r13
    r9 = t15;

    // 0x18108ad2d: mov r11, r15
    r11 = v3822;

    // 0x18108ad30: xor r11, rax
    r11 = t16;

    // 0x18108ad33: imul r11, rax
    r11 = t17;

    // 0x18108ad37: mov rsi, r11
    rsi = v4004;

    // 0x18108ad3f: shr rsi, cl
    rsi = t18;

    // 0x18108ad42: imul r9, r10
    r9 = t19;

    // 0x18108ad46: xor rdi, r9
    rdi = t20;

    // 0x18108ad49: mov r14, r11
    r14 = v4004;

    // 0x18108ad4c: shr r14, 0x20
    r14 = t21;

    // 0x18108ad50: mov ecx, esi
    rcx = t22;

    // 0x18108ad52: shr r14, cl
    r14 = t23;

    // 0x18108ad5f: xor rcx, rdi
    rcx = t24;

    // 0x18108ad62: xor r14, r11
    r14 = t25;

    // 0x18108ad65: imul r14, rax
    r14 = t26;

    // 0x18108ad69: xor r14, r9
    r14 = t27;

    // 0x18108ad7a: xor rsi, r14
    rsi = t28;

    // 0x18108ad80: mov r10, qword ptr [rbp - 0x20]
    r10 = v3052;

    // 0x18108ad87: or rsi, rcx
    rsi = t29;

    // 0x18108ad8a: sete dil
    rdi = t30;

    // 0x18108ad98: mov r14, r15
    r14 = v3822;

    // 0x18108ad9b: xor r14, r11
    r14 = t31;

    // 0x18108ad9e: imul r14, r11
    r14 = t32;

    // 0x18108ada2: mov rsi, r14
    rsi = v4131;

    // 0x18108ada7: shr rsi, cl
    rsi = t33;

    // 0x18108adaa: mov r15, r14
    r15 = v4131;

    // 0x18108adad: shr r15, 0x20
    r15 = t34;

    // 0x18108adb1: mov ecx, esi
    rcx = t35;

    // 0x18108adb3: shr r15, cl
    r15 = t36;

    // 0x18108adb6: xor r15, r14
    r15 = t37;

    // 0x18108adb9: imul r15, r11
    r15 = t38;

    // 0x18108adbd: and dil, r10b
    rdi = t39;

    // 0x18108adc0: xor r15, r9
    r15 = t40;

    // 0x18108add5: sete sil
    rsi = t41;

    // 0x18108ade6: or r8, qword ptr [rbp - 0x10]
    r8 = v3228;

    // 0x18108adee: or r8, qword ptr [rbp - 8]
    r8 = v4231;

    // 0x18108adfa: or rdx, rcx
    rdx = v4245;

    // 0x18108ae0b: or rdx, rax
    rdx = v4276;

    // 0x18108ae15: or r8, rsi
    r8 = v4238;

    // 0x18108ae18: or r8, rdx
    r8 = v4307;

    // 0x18108ae25: imul rax, r8
    rax = v4321;

    // 0x18108ae36: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x18108ae49: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2796;

    // 0x18108ae50: mov r8, r12
    r8 = v4354;

    // 0x18108ae5e: mov r9, r10
    r9 = v4102;

    // 0x18108ae72: mov rdx, r12
    rdx = v4354;

    // 0x18108ae94: mov rsi, r15
    rsi = v4438;

    // 0x18108ae9b: or rsi, rcx
    rsi = v4387;

    // 0x18108ae9e: mov r10, r12
    r10 = v4354;

    // 0x18108aed7: or rsi, rcx
    rsi = v4530;

    // 0x18108aeda: mov rdi, r12
    rdi = v4354;

    // 0x18108aefa: btr rsi, 0x3f
    rsi = v4537;

    // 0x18108af02: add rsi, r14
    rsi = v4588;

    // 0x18108af20: mov r14, rcx
    r14 = v4634;

    // 0x18108af27: or r14, r13
    r14 = v4610;

    // 0x18108af53: or r14, r13
    r14 = v4701;

    // 0x18108af6c: btr r14, 0x3f
    r14 = v4708;

    // 0x18108af78: add r14, rax
    r14 = v4752;

    // 0x18108af98: or rdx, rax
    rdx = v4776;

    // 0x18108afb4: mov r15, r11
    r15 = v4699;

    // 0x18108afb7: or rdx, r10
    rdx = v4849;

    // 0x18108afbf: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x18108afc3: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x18108afca: mov r10, qword ptr [rax + 8]
    r10 = v2059;

    // 0x18108afd5: mov r13, qword ptr [rax + 0x38]
    r13 = v2050;

    // 0x18108afd9: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x18108afe4: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x18108afef: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x18108affa: mov r11, qword ptr [rax + 0xa0]
    r11 = v2055;

    // 0x18108b008: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x18108b016: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x18108b03c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3014;

    // 0x18108b044: mov r9, r12
    r9 = v4354;

    // 0x18108b057: mov r8, rax
    r8 = v5009;

    // 0x18108b067: btr rdx, 0x3f
    rdx = v4858;

    // 0x18108b06f: add rdx, rax
    rdx = v5067;

    // 0x18108b072: mov r14, qword ptr [rbp - 0x20]
    r14 = v3052;

    // 0x18108b07a: mov r12, qword ptr [rbp - 0x30]
    r12 = v3712;

    // 0x18108b090: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2839;

    // 0x18108b094: or rsi, qword ptr [rbp - 0xe8]
    rsi = v2996;

    // 0x18108b0b5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2947;

    // 0x18108b0c3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2794;

    // 0x18108b0c7: sub r10, rdx
    r10 = t42;

    // 0x18108b0d1: add rcx, r10
    rcx = t43;

    // 0x18108b0d4: sub rcx, rsi
    rcx = v5176;

    // 0x18108b0da: add rax, rsi
    rax = v5192;

    // 0x18108b0e1: add rax, rcx
    rax = v5200;

    // 0x18108b0e4: mov rcx, r9
    rcx = v5007;

    // 0x18108b0e7: mov r9, rbx
    r9 = v5005;

    // 0x18108b0ea: sub rcx, rbx
    rcx = v5220;

    // 0x18108b0f1: add rcx, rbx
    rcx = v5005;

    // 0x18108b10f: mov rcx, r11
    rcx = v4949;

    // 0x18108b112: sub rcx, r8
    rcx = t44;

    // 0x18108b115: add rcx, rax
    rcx = t45;

    // 0x18108b122: add rax, rcx
    rax = t46;

    // 0x18108b12d: mov r11, r8
    r11 = v5044;

    // 0x18108b13e: mov rdx, rax
    rdx = v5298;

    // 0x18108b15a: or rdx, rsi
    rdx = v5315;

    // 0x18108b160: mov rsi, rax
    rsi = v5298;

    // 0x18108b17d: or rdx, rsi
    rdx = v5424;

    // 0x18108b19d: mov r8, r9
    r8 = v5222;

    // 0x18108b1a0: xor r8, rax
    r8 = v5478;

    // 0x18108b1aa: mov r15, r12
    r15 = v5089;

    // 0x18108b1b5: mov rdi, r8
    rdi = v5489;

    // 0x18108b1bd: btr rdx, 0x3f
    rdx = v5438;

    // 0x18108b1c5: mov r11, r8
    r11 = v5489;

    // 0x18108b1d1: add rdx, r10
    rdx = v5526;

    // 0x18108b1e5: mov rbx, r9
    rbx = v5222;

    // 0x18108b1e8: xor rbx, r8
    rbx = v5571;

    // 0x18108b1ef: mov rdi, rbx
    rdi = v5582;

    // 0x18108b1fb: mov r10, rbx
    r10 = v5582;

    // 0x18108b207: xor r10, rbx
    r10 = v5582;

    // 0x18108b21b: mov rbx, r9
    rbx = v5222;

    // 0x18108b21e: xor rbx, r8
    rbx = v5637;

    // 0x18108b225: mov rdi, rbx
    rdi = v5648;

    // 0x18108b23a: mov r11, rbx
    r11 = v5648;

    // 0x18108b25a: mov rbx, r9
    rbx = v5222;

    // 0x18108b25d: xor rbx, r8
    rbx = v5709;

    // 0x18108b264: mov rdi, rbx
    rdi = v5720;

    // 0x18108b279: mov r11, rbx
    r11 = v5720;

    // 0x18108b2ae: mov r11, r9
    r11 = v5222;

    // 0x18108b2b1: xor r11, r8
    r11 = v5805;

    // 0x18108b2b8: mov rdi, r11
    rdi = v5816;

    // 0x18108b2c0: mov rsi, r11
    rsi = v5816;

    // 0x18108b2fb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2869;

    // 0x18108b313: sub rdi, rax
    rdi = v5925;

    // 0x18108b316: imul rdi, rcx
    rdi = v5927;

    // 0x18108b31a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3316;

    // 0x18108b33d: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2796;

    // 0x18108b344: mov r10, r14
    r10 = v5956;

    // 0x18108b347: xor r10, r8
    r10 = v5954;

    // 0x18108b34e: mov rsi, r10
    rsi = v5967;

    // 0x18108b35a: mov rcx, r11
    rcx = v5905;

    // 0x18108b362: mov r11, r10
    r11 = v5967;

    // 0x18108b36e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3433;

    // 0x18108b38d: add rdi, rax
    rdi = v5935;

    // 0x18108b390: mov r8, r11
    r8 = v6042;

    // 0x18108b3a0: mov r11, r14
    r11 = v5956;

    // 0x18108b3a3: xor r11, r10
    r11 = v6078;

    // 0x18108b3aa: mov rax, r11
    rax = v6089;

    // 0x18108b3c0: mov r8, r11
    r8 = v6089;

    // 0x18108b3d0: add rsi, rdi
    rsi = v6060;

    // 0x18108b3f2: mov r14, qword ptr [rbp - 0x18]
    r14 = v4245;

    // 0x18108b3fd: sub r8, rdi
    r8 = v6189;

    // 0x18108b40a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3822;

    // 0x18108b411: xor r11, r10
    r11 = t47;

    // 0x18108b414: imul r11, r10
    r11 = t48;

    // 0x18108b418: mov rax, r11
    rax = v6216;

    // 0x18108b41e: shr rax, cl
    rax = t49;

    // 0x18108b42e: mov r8, r11
    r8 = v6216;

    // 0x18108b431: shr r8, 0x20
    r8 = t50;

    // 0x18108b435: mov ecx, eax
    rcx = t51;

    // 0x18108b437: shr r8, cl
    r8 = t52;

    // 0x18108b43a: xor r8, r11
    r8 = t53;

    // 0x18108b43d: imul r8, r10
    r8 = t54;

    // 0x18108b441: xor r8, qword ptr [rbp - 0x70]
    r8 = t55;

    // 0x18108b44c: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3927;

    // 0x18108b45b: add rax, rsi
    rax = v6136;

    // 0x18108b45e: mov rcx, r8
    rcx = v6271;

    // 0x18108b461: sub rcx, rsi
    rcx = t56;

    // 0x18108b464: sub rcx, rdi
    rcx = v6307;

    // 0x18108b467: sub rcx, rbx
    rcx = v6315;

    // 0x18108b477: mov r10, qword ptr [rbp - 0x28]
    r10 = v4276;

    // 0x18108b47f: sub rcx, rsi
    rcx = v6323;

    // 0x18108b48c: add rdi, rcx
    rdi = t57;

    // 0x18108b493: add rax, rsi
    rax = v6365;

    // 0x18108b4a3: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4206;

    // 0x18108b4ae: add rbx, rdi
    rbx = v6383;

    // 0x18108b4c2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3712;

    // 0x18108b4de: sub r13, r9
    r13 = v4908;

    // 0x18108b4ec: mov rsi, r12
    rsi = v5881;

    // 0x18108b4f3: add r9, rsi
    r9 = v6490;

    // 0x18108b504: sub rdx, r9
    rdx = v6481;

    // 0x18108b507: mov r12, qword ptr [rbp - 0x60]
    r12 = v5907;

    // 0x18108b50f: add rsi, rdx
    rsi = v6518;

    // 0x18108b512: sub r13, rsi
    r13 = v6456;

    // 0x18108b52f: sub rcx, r9
    rcx = v6504;

    // 0x18108b532: sub rcx, rdx
    rcx = v6557;

    // 0x18108b535: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4962;

    // 0x18108b53c: xor rax, rsi
    rax = t58;

    // 0x18108b546: sub rsi, r9
    rsi = v6573;

    // 0x18108b549: sub rsi, rdx
    rsi = v6593;

    // 0x18108b54c: sub r15, r9
    r15 = v5950;

    // 0x18108b54f: sub r15, rdx
    r15 = v6609;

    // 0x18108b552: add rdx, r9
    rdx = v6494;

    // 0x18108b55a: sub rsi, rcx
    rsi = v6601;

    // 0x18108b55d: sub r13, rcx
    r13 = v6530;

    // 0x18108b560: sub r15, rcx
    r15 = v6617;

    // 0x18108b563: add rdx, rcx
    rdx = v6633;

    // 0x18108b56a: sub r13, rsi
    r13 = v6645;

    // 0x18108b56d: sub r15, rsi
    r15 = v6653;

    // 0x18108b570: add rdx, rsi
    rdx = v6669;

    // 0x18108b573: mov rcx, r13
    rcx = v6673;

    // 0x18108b57a: sub r15, rcx
    r15 = v6681;

    // 0x18108b57d: sub r13, rcx
    r13 = v6673;

    // 0x18108b580: add rdx, rcx
    rdx = v6699;

    // 0x18108b587: sub r13, r15
    r13 = v6711;

    // 0x18108b58a: add rdx, r15
    rdx = v6727;

    // 0x18108b591: mov r9, r8
    r9 = v6391;

    // 0x18108b594: add rdx, r13
    rdx = v6747;

    // 0x18108b597: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x18108b5bc: mov r8, qword ptr [rbp - 0x10]
    r8 = v6437;

    // 0x18108b5c3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3822;

    // 0x18108b5ca: sub r8, rcx
    r8 = t59;

    // 0x18108b5cd: mov rsi, r12
    rsi = v6516;

    // 0x18108b5d0: imul r8, r12
    r8 = v6815;

    // 0x18108b5e2: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2794;

    // 0x18108b5ea: sub rax, rcx
    rax = t60;

    // 0x18108b5ed: sub rax, r8
    rax = t61;

    // 0x18108b5fa: add rcx, rax
    rcx = t62;

    // 0x18108b5fd: mov r14, rcx
    r14 = v6866;

    // 0x18108b60a: mov rax, rdi
    rax = v6418;

    // 0x18108b636: mov rax, qword ptr [rbp - 0xd8]
    rax = v4988;

    // 0x18108b640: mov r8, rax
    r8 = v6935;

    // 0x18108b64d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5881;

    // 0x18108b655: mov rax, qword ptr [rbp - 8]
    rax = v4936;

    // 0x18108b65d: sub rax, r8
    rax = t63;

    // 0x18108b664: mov r10, rcx
    r10 = v6946;

    // 0x18108b667: mov r13, rcx
    r13 = v6946;

    // 0x18108b67c: lea r11, [r8 + r10]
    r11 = v6942;

    // 0x18108b683: mov rax, rsi
    rax = v6823;

    // 0x18108b686: imul rdx, rsi
    rdx = v7000;

    // 0x18108b690: mov r8, qword ptr [rbp - 0x50]
    r8 = v6013;

    // 0x18108b698: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4289;

    // 0x18108b69f: or rsi, rax
    rsi = v7008;

    // 0x18108b6a2: or rsi, r9
    rsi = v7038;

    // 0x18108b6a5: or rsi, r8
    rsi = v7045;

    // 0x18108b6be: add rsi, rdi
    rsi = v7085;

    // 0x18108b6c1: imul rsi, rax
    rsi = v7087;

    // 0x18108b6dd: mov r9, r8
    r9 = v7030;

    // 0x18108b6e0: or r9, rax
    r9 = v7008;

    // 0x18108b6e7: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4923;

    // 0x18108b6ee: sub rbx, r14
    rbx = t64;

    // 0x18108b6fb: lea rax, [rbx + r8]
    rax = t65;

    // 0x18108b703: add r15, rax
    r15 = v6880;

    // 0x18108b706: mov r13, r8
    r13 = v7153;

    // 0x18108b70f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5157;

    // 0x18108b716: add r8, r13
    r8 = t66;

    // 0x18108b719: imul r8, r9
    r8 = v7189;

    // 0x18108b71d: sub r12, r8
    r12 = t67;

    // 0x18108b72a: add r15, r12
    r15 = t68;

    // 0x18108b732: add rax, r8
    rax = v7197;

    // 0x18108b735: sub rbx, rax
    rbx = t69;

    // 0x18108b738: sub rbx, r15
    rbx = v7231;

    // 0x18108b745: add rbx, r12
    rbx = t70;

    // 0x18108b74c: add r13, qword ptr [rbp - 0x88]
    r13 = t71;

    // 0x18108b753: sub r13, r8
    r13 = t72;

    // 0x18108b756: add rax, r14
    rax = t73;

    // 0x18108b759: sub r13, r15
    r13 = v7273;

    // 0x18108b75c: add rax, r15
    rax = v7281;

    // 0x18108b75f: mov r14, rbx
    r14 = v7249;

    // 0x18108b762: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3927;

    // 0x18108b76d: sub r13, r14
    r13 = v7289;

    // 0x18108b770: sub rbx, r14
    rbx = v7249;

    // 0x18108b773: add rax, r14
    rax = v7297;

    // 0x18108b776: mov r12, qword ptr [rbp - 0x28]
    r12 = v4276;

    // 0x18108b77e: sub rbx, r13
    rbx = v7321;

    // 0x18108b781: add rax, r13
    rax = v7329;

    // 0x18108b78e: add r14, rax
    r14 = t74;

    // 0x18108b791: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4206;

    // 0x18108b79c: add r14, rbx
    r14 = v7361;

    // 0x18108b79f: mov r8, qword ptr [rbp - 0x40]
    r8 = v2792;

    // 0x18108b7a7: add r10, rdx
    r10 = v7010;

    // 0x18108b7aa: mov rbx, qword ptr [rbp - 8]
    rbx = v6965;

    // 0x18108b7ae: sub rbx, r10
    rbx = t75;

    // 0x18108b7b1: mov rax, qword ptr [rbp - 0xf8]
    rax = v4949;

    // 0x18108b7b8: sub rax, r11
    rax = t76;

    // 0x18108b7bb: sub rax, rdx
    rax = t77;

    // 0x18108b7be: mov r10, qword ptr [rbp - 0x100]
    r10 = v4895;

    // 0x18108b7c5: sub r10, r11
    r10 = t78;

    // 0x18108b7c8: sub r10, rdx
    r10 = t79;

    // 0x18108b7ce: sub rax, rcx
    rax = v7424;

    // 0x18108b7d1: sub rbx, rcx
    rbx = v7406;

    // 0x18108b7d4: sub r10, rcx
    r10 = v7442;

    // 0x18108b7d7: add rdx, rcx
    rdx = v7450;

    // 0x18108b7df: sub rbx, rax
    rbx = v7466;

    // 0x18108b7e2: sub r10, rax
    r10 = v7474;

    // 0x18108b7e5: add rdx, rax
    rdx = v7482;

    // 0x18108b7e8: mov rax, rbx
    rax = v7494;

    // 0x18108b7ef: sub r10, rax
    r10 = v7502;

    // 0x18108b7f2: sub rbx, rax
    rbx = v7494;

    // 0x18108b7f5: add rdx, rax
    rdx = v7510;

    // 0x18108b7fc: sub rbx, r10
    rbx = v7532;

    // 0x18108b7ff: add rdx, r10
    rdx = v7540;

    // 0x18108b802: mov r12, r13
    r12 = v7369;

    // 0x18108b809: add rdx, rbx
    rdx = v7560;

    // 0x18108b813: mov r15, r8
    r15 = v7383;

    // 0x18108b820: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6898;

    // 0x18108b827: mov rax, qword ptr [rbp - 0xc0]
    rax = v2796;

    // 0x18108b82e: mov r10, rax
    r10 = v7607;

    // 0x18108b834: mov rdx, rax
    rdx = v7611;

    // 0x18108b844: mov r11, qword ptr [rbp - 0x20]
    r11 = v5881;

    // 0x18108b848: mov r14, qword ptr [rbp - 0x68]
    r14 = v7052;

    // 0x18108b84c: or r14, r11
    r14 = v7633;

    // 0x18108b85d: imul rax, r14
    rax = v7623;

    // 0x18108b864: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4988;

    // 0x18108b86e: mov r13, qword ptr [rbp - 0x110]
    r13 = v4975;

    // 0x18108b875: sub r13, rcx
    r13 = t80;

    // 0x18108b87f: add rcx, r11
    rcx = v7662;

    // 0x18108b882: sub r10, r11
    r10 = v7683;

    // 0x18108b885: sub r13, r11
    r13 = v7671;

    // 0x18108b888: imul r9, r10
    r9 = v7699;

    // 0x18108b88f: sub r13, r9
    r13 = t81;

    // 0x18108b895: mov r8, qword ptr [rbp - 0x120]
    r8 = v4258;

    // 0x18108b8a0: add rcx, r8
    rcx = v7745;

    // 0x18108b8a3: sub r10, r8
    r10 = v7735;

    // 0x18108b8a6: sub r13, r8
    r13 = v7727;

    // 0x18108b8a9: mov r9, qword ptr [rbp - 0x28]
    r9 = v4276;

    // 0x18108b8b1: add rcx, r10
    rcx = v7775;

    // 0x18108b8b4: sub r13, r10
    r13 = v7765;

    // 0x18108b8bb: add r13, rcx
    r13 = v7779;

    // 0x18108b8c5: mov rcx, rdx
    rcx = v7660;

    // 0x18108b8c8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6942;

    // 0x18108b8cf: imul rcx, r14
    rcx = v7822;

    // 0x18108b8dd: mov r8, qword ptr [rbp - 0x70]
    r8 = v7070;

    // 0x18108b8e1: add r8, qword ptr [rbp - 0x10]
    r8 = v6825;

    // 0x18108b8e5: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3822;

    // 0x18108b8ec: add rdx, r8
    rdx = t82;

    // 0x18108b8ef: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4289;

    // 0x18108b8f6: or rcx, r12
    rcx = v7568;

    // 0x18108b8f9: neg r8
    r8 = t83;

    // 0x18108b900: add r8, rdx
    r8 = v7865;

    // 0x18108b911: mov rax, qword ptr [rbp - 0x128]
    rax = v4339;

    // 0x18108b91f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6042;

    // 0x18108b926: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6155;

    // 0x18108b93d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3927;

    // 0x18108b948: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6271;

    // 0x18108b94f: sub rcx, rdx
    rcx = t84;

    // 0x18108b952: sub rcx, rax
    rcx = v7967;

    // 0x18108b955: mov r8, rcx
    r8 = v7975;

    // 0x18108b962: add rcx, r8
    rcx = t85;

    // 0x18108b969: add rdx, rax
    rdx = v7995;

    // 0x18108b97d: add rax, rcx
    rax = v8013;

    // 0x18108b987: add rbx, qword ptr [rbp - 0x118]
    rbx = v4910;

    // 0x18108b98e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7117;

    // 0x18108b992: sub rdi, rdx
    rdi = v7099;

    // 0x18108b9a7: sub rdi, rax
    rdi = v8054;

    // 0x18108b9bb: sub rdi, rcx
    rdi = v8076;

    // 0x18108b9cf: sub rdi, r8
    rdi = v8098;

    // 0x18108b9e6: add rsi, rdx
    rsi = v8142;

    // 0x18108b9e9: add rsi, rax
    rsi = v8150;

    // 0x18108b9ec: add rsi, rcx
    rsi = v8158;

    // 0x18108b9ef: add rsi, r8
    rsi = v8166;

    // 0x18108b9f2: add rsi, r9
    rsi = v8174;

    // 0x18108ba09: mov r12, r15
    r12 = v7593;

    // 0x18108ba13: pop rbp
    rbp = v2057;

    // 0x18040c6d7: mov rsp, r12
    rsp = v8208;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6753;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7375;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7574;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7799;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7834;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7894;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7652;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7924;

    // 0x1800117ed: mov rsi, r9
    rsi = v8264;

    // 0x1800117f0: mov rbx, r8
    rbx = v8242;

    // 0x1800117f3: mov rdi, rcx
    rdi = v8250;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v5236;

    // 0x18001181c: mov r15, rax
    r15 = v8400;

    // 0x180011823: mov r8, r15
    r8 = v8410;

    // 0x18001182a: mov rcx, r15
    rcx = v8410;

    // 0x180011848: xor r8, r15
    r8 = v8432;

    // 0x18001184f: xor r8, rax
    r8 = v8450;

    // 0x180011856: or rbx, rdx
    rbx = v8252;

    // 0x180011871: xor r11, rdx
    r11 = v8481;

    // 0x180011881: xor rcx, r10
    rcx = v8402;

    // 0x18001188f: mov r8, rsi
    r8 = v8394;

    // 0x180011898: mov rcx, rbx
    rcx = v8468;

    // 0x18001189b: mov rdx, rdi
    rdx = v8398;

    // 0x180291f30: mov rax, rcx
    rax = v8554;

    // 0x180011976: pop rbx
    rbx = v8270;

    // 0x180011977: pop rdi
    rdi = v8236;

    // 0x180011978: pop rsi
    rsi = v8278;

    // 0x180011979: pop r12
    r12 = v8272;

    // 0x18001197b: pop r14
    r14 = v8262;

    // 0x18001197d: pop r15
    r15 = v8258;

    // 0x180390143: pop rax
    rax = v8570;

    // 0x18039025e: pop rbx
    rbx = v8611;

    // 0x18039025f: pop rax
    rax = v8694;

    // 0x1803901b4: pop rax
    rax = v8821;

    // 0x18010f685: mov rax, qword ptr [r12]
    rax = v9248;

    // 0x180a65b69: mov rbp, rsp
    rbp = v9341;

    // 0x180a65b73: movzx eax, byte ptr [r12 + 8]
    rax = t86;

    // 0x180a65b79: mov rdx, qword ptr [r12 + 0x198]
    rdx = v9302;

    // 0x180a65b92: mov rsi, rax
    rsi = v9364;

    // 0x180a65b95: mov r10, rax
    r10 = v9364;

    // 0x180a65b98: xor rsi, rdi
    rsi = t87;

    // 0x180a65b9b: imul rsi, rdi
    rsi = t88;

    // 0x180a65ba2: mov r9, rdx
    r9 = v9366;

    // 0x180a65bb1: mov rdx, rsi
    rdx = v9392;

    // 0x180a65bb7: shr rdx, cl
    rdx = t89;

    // 0x180a65bba: mov r13, qword ptr [r12 + 0xa0]
    r13 = v8626;

    // 0x180a65bcc: mov rax, rsi
    rax = v9392;

    // 0x180a65bcf: shr rax, 0x20
    rax = t90;

    // 0x180a65bd3: mov ecx, edx
    rcx = t91;

    // 0x180a65bd5: shr rax, cl
    rax = t92;

    // 0x180a65be2: xor rax, rsi
    rax = t93;

    // 0x180a65bef: mov r8, r10
    r8 = v9383;

    // 0x180a65bf2: xor r8, rsi
    r8 = t94;

    // 0x180a65bf5: imul r8, rsi
    r8 = t95;

    // 0x180a65bf9: mov rdx, r8
    rdx = v9487;

    // 0x180a65c02: shr rdx, cl
    rdx = t96;

    // 0x180a65c05: imul rax, rdi
    rax = t97;

    // 0x180a65c09: mov rdi, r8
    rdi = v9487;

    // 0x180a65c0c: shr rdi, 0x20
    rdi = t98;

    // 0x180a65c10: mov ecx, edx
    rcx = t99;

    // 0x180a65c12: shr rdi, cl
    rdi = t100;

    // 0x180a65c15: xor rdi, r8
    rdi = t101;

    // 0x180a65c18: imul rdi, rsi
    rdi = t102;

    // 0x180a65c1c: xor rax, rdi
    rax = t103;

    // 0x180a65c1f: mov rsi, rdi
    rsi = v9534;

    // 0x180a65c36: mov r8, r10
    r8 = v9383;

    // 0x180a65c3d: xor r10, rbx
    r10 = t104;

    // 0x180a65c40: imul r10, rbx
    r10 = t105;

    // 0x180a65c44: mov rdx, r10
    rdx = v9571;

    // 0x180a65c4e: shr rdx, cl
    rdx = t106;

    // 0x180a65c51: xor rdi, rax
    rdi = t107;

    // 0x180a65c54: mov rax, r10
    rax = v9571;

    // 0x180a65c57: shr rax, 0x20
    rax = t108;

    // 0x180a65c5b: mov ecx, edx
    rcx = t109;

    // 0x180a65c5d: shr rax, cl
    rax = t110;

    // 0x180a65c60: sub r15, r13
    r15 = t111;

    // 0x180a65c6a: xor rax, r10
    rax = t112;

    // 0x180a65c7a: imul rax, rbx
    rax = t113;

    // 0x180a65c7e: xor rax, rsi
    rax = t114;

    // 0x180a65c81: mov r14, rsi
    r14 = v9545;

    // 0x180a65c92: xor rcx, rax
    rcx = t115;

    // 0x180a65c97: or rcx, rdi
    rcx = t116;

    // 0x180a65c9a: sete sil
    rsi = t117;

    // 0x180a65ca8: xor r8, rax
    r8 = t118;

    // 0x180a65cab: imul r8, rax
    r8 = t119;

    // 0x180a65caf: mov rdx, r8
    rdx = v9710;

    // 0x180a65cb5: shr rdx, cl
    rdx = t120;

    // 0x180a65cb8: mov r10, r8
    r10 = v9710;

    // 0x180a65cbb: shr r10, 0x20
    r10 = t121;

    // 0x180a65cbf: mov ecx, edx
    rcx = t122;

    // 0x180a65cc1: shr r10, cl
    r10 = t123;

    // 0x180a65cc4: xor r10, r8
    r10 = t124;

    // 0x180a65cc7: imul r10, rax
    r10 = t125;

    // 0x180a65ccb: xor r10, r14
    r10 = t126;

    // 0x180a65cdb: lea rax, [r11 + r15]
    rax = t127;

    // 0x180a65ce4: sete cl
    rcx = t128;

    // 0x180a65ce7: and ecx, esi
    rcx = t129;

    // 0x180a65ced: imul rax, rcx
    rax = t130;

    // 0x180a65cfb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v9366;

    // 0x180a65d18: mov rdi, rdx
    rdi = v9834;

    // 0x180a65d44: setb r14b
    r14 = t131;

    // 0x180a65d53: sub rdx, r13
    rdx = t132;

    // 0x180a65d5d: add r11, rdx
    r11 = t133;

    // 0x180a65d60: sub r11, rax
    r11 = t134;

    // 0x180a65d63: add r12, r13
    r12 = t135;

    // 0x180a65d66: add r12, rax
    r12 = t136;

    // 0x180a65d6f: mov r9, qword ptr [rbp - 0xc8]
    r9 = v9244;

    // 0x180a65d76: mov rcx, qword ptr [r9 + 0x170]
    rcx = v8982;

    // 0x180a65d87: mov rsi, rcx
    rsi = v9974;

    // 0x180a65d8a: mov r10, rcx
    r10 = v9974;

    // 0x180a65d94: mov rdx, rsi
    rdx = v9989;

    // 0x180a65d9c: or r14b, dil
    r14 = t131;

    // 0x180a65d9f: mov rdi, r9
    rdi = v9972;

    // 0x180a65da2: mov r9, rsi
    r9 = v9989;

    // 0x180a65db9: imul r11, rcx
    r11 = v9931;

    // 0x180a65dbd: add r12, r11
    r12 = t137;

    // 0x180a65dcd: mov r11, r10
    r11 = v9980;

    // 0x180a65dd7: mov rdx, r10
    rdx = v10074;

    // 0x180a65de6: mov rax, r10
    rax = v10074;

    // 0x180a65e06: mov r10, r11
    r10 = v10065;

    // 0x180a65e09: mov r8, r11
    r8 = v10065;

    // 0x180a65e1a: mov rdx, r10
    rdx = v10155;

    // 0x180a65e34: mov rax, r10
    rax = v10155;

    // 0x180a65e70: mov r10, r8
    r10 = v10135;

    // 0x180a65e7a: mov rdx, r10
    rdx = v10266;

    // 0x180a65e83: mov r11, r10
    r11 = v10266;

    // 0x180a65e8c: shr r11, cl
    r11 = v10283;

    // 0x180a65ec2: add rax, qword ptr [rdi + 0x50]
    rax = v8805;

    // 0x180a65ed8: mov rax, qword ptr [rdi]
    rax = v9281;

    // 0x180a65eed: mov rax, qword ptr [rdi + 0x38]
    rax = v8547;

    // 0x180a65ef8: mov rax, qword ptr [rdi + 0x78]
    rax = v8554;

    // 0x180a65f03: mov rax, qword ptr [rdi + 0x80]
    rax = v8556;

    // 0x180a65f11: mov rax, qword ptr [rdi + 0x88]
    rax = v8483;

    // 0x180a65f1f: mov r10, qword ptr [rdi + 0xc0]
    r10 = v8969;

    // 0x180a65f26: mov rax, qword ptr [rdi + 0xc8]
    rax = v8586;

    // 0x180a65f34: mov rax, qword ptr [rdi + 0x120]
    rax = v8617;

    // 0x180a65f95: mov r13, qword ptr [rbp - 0x30]
    r13 = v9779;

    // 0x180a65f99: imul rdx, r13
    rdx = t138;

    // 0x180a65f9d: add r9, rdx
    r9 = t139;

    // 0x180a65fb5: sub rax, r9
    rax = v10600;

    // 0x180a65fc8: mov r8, rcx
    r8 = v10626;

    // 0x180a65fd5: mov rdx, r11
    rdx = v10495;

    // 0x180a65fdf: mov rsi, rdx
    rsi = v10647;

    // 0x180a65fe2: mov r12b, byte ptr [rbp - 0x20]
    r12 = t140;

    // 0x180a65fe6: mov ecx, r12d
    rcx = t141;

    // 0x180a65fec: add r8, r9
    r8 = v10634;

    // 0x180a65fef: mov r9, rdx
    r9 = v10647;

    // 0x180a66005: mov r10, r11
    r10 = v10495;

    // 0x180a6600f: mov r15, r10
    r15 = v10702;

    // 0x180a66012: mov ecx, r12d
    rcx = t142;

    // 0x180a6601d: add r8, r14
    r8 = v10665;

    // 0x180a66024: mov r14, r10
    r14 = v10702;

    // 0x180a66038: xor r14, r10
    r14 = v10702;

    // 0x180a66049: mov r10, r11
    r10 = v10495;

    // 0x180a66053: mov rdx, r10
    rdx = v10799;

    // 0x180a66056: mov ecx, r12d
    rcx = t143;

    // 0x180a66063: mov rsi, r10
    rsi = v10799;

    // 0x180a6606c: shr rsi, cl
    rsi = v10828;

    // 0x180a6609d: mov r10, r11
    r10 = v10495;

    // 0x180a660a7: mov rdx, r10
    rdx = v10891;

    // 0x180a660aa: mov ecx, r12d
    rcx = t144;

    // 0x180a660b3: mov r14, r10
    r14 = v10891;

    // 0x180a660f0: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v9616;

    // 0x180a660f7: add rdi, rdx
    rdi = t145;

    // 0x180a66103: or rsi, r13
    rsi = t146;

    // 0x180a66106: imul rsi, rdi
    rsi = t147;

    // 0x180a6610a: add rdx, qword ptr [rbp - 0x98]
    rdx = t148;

    // 0x180a66111: sub rdx, rsi
    rdx = t149;

    // 0x180a66114: imul rdx, qword ptr [rbp - 0x88]
    rdx = v11023;

    // 0x180a6611c: add r8, qword ptr [rbp - 0xa0]
    r8 = t150;

    // 0x180a66123: add r8, rsi
    r8 = t151;

    // 0x180a66126: add r8, rdx
    r8 = t152;

    // 0x180a66137: mov r13, rbx
    r13 = v9803;

    // 0x180a6613d: mov r14, qword ptr [rbp - 0xc0]
    r14 = v10465;

    // 0x180a66144: mov rcx, r14
    rcx = v11081;

    // 0x180a66168: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10065;

    // 0x180a6616f: mov r10, rdx
    r10 = v11115;

    // 0x180a6617f: mov rsi, r10
    rsi = v11126;

    // 0x180a66194: mov rdi, r10
    rdi = v11126;

    // 0x180a661b7: mov rsi, rdx
    rsi = v11115;

    // 0x180a661ba: mov rax, rdx
    rax = v11115;

    // 0x180a661c4: mov rdx, rsi
    rdx = v11214;

    // 0x180a661dc: mov r10, rsi
    r10 = v11214;

    // 0x180a661ec: mov r11, rdi
    r11 = v11264;

    // 0x180a661ef: xor r10, rsi
    r10 = v11214;

    // 0x180a66200: mov rdi, rax
    rdi = v11205;

    // 0x180a6620a: mov rsi, rdi
    rsi = v11292;

    // 0x180a66218: mov r14, rdi
    r14 = v11292;

    // 0x180a66231: mov rsi, rcx
    rsi = v11338;

    // 0x180a6623b: xor r14, rdi
    r14 = v11292;

    // 0x180a6628e: mov r14, rax
    r14 = v11205;

    // 0x180a66298: mov rsi, r14
    rsi = v11480;

    // 0x180a662a0: mov r15, r14
    r15 = v11480;

    // 0x180a662d0: mov r9, rsi
    r9 = v11558;

    // 0x180a662dd: mov r14, rax
    r14 = v11205;

    // 0x180a662e7: mov rsi, r14
    rsi = v11573;

    // 0x180a662f7: mov rdx, r14
    rdx = v11573;

    // 0x180a66307: add r12, r8
    r12 = v11445;

    // 0x180a6630a: mov rax, r12
    rax = v11628;

    // 0x180a66314: mov rdi, rdx
    rdi = v11645;

    // 0x180a66321: mov r14, qword ptr [rbp - 0x38]
    r14 = v9383;

    // 0x180a66325: xor r14, rdx
    r14 = t153;

    // 0x180a66328: imul r14, rdx
    r14 = t154;

    // 0x180a6632c: mov rsi, r14
    rsi = v11662;

    // 0x180a66336: shr rsi, cl
    rsi = t155;

    // 0x180a66347: mov r15, r14
    r15 = v11662;

    // 0x180a6634a: shr r15, 0x20
    r15 = t156;

    // 0x180a6634e: mov ecx, esi
    rcx = t157;

    // 0x180a66350: shr r15, cl
    r15 = t158;

    // 0x180a66353: xor r15, r14
    r15 = t159;

    // 0x180a66356: imul r15, rdx
    r15 = t160;

    // 0x180a6635a: xor r15, qword ptr [rbp - 0x40]
    r15 = t161;

    // 0x180a6637a: mov r10, qword ptr [rbp - 0x18]
    r10 = v9866;

    // 0x180a6638f: sub r13, rcx
    r13 = v11781;

    // 0x180a66396: add r13, rcx
    r13 = v11755;

    // 0x180a663a3: mov r11, qword ptr [rbp - 0x70]
    r11 = v10495;

    // 0x180a663a7: mov r14, r11
    r14 = v11805;

    // 0x180a663b1: mov rsi, r14
    rsi = v11816;

    // 0x180a663ba: sub r15, r13
    r15 = v11727;

    // 0x180a663bd: mov rdx, r14
    rdx = v11816;

    // 0x180a663d3: add rcx, r15
    rcx = t162;

    // 0x180a663d6: mov r9, rcx
    r9 = v11859;

    // 0x180a663e6: mov r15, r11
    r15 = v11805;

    // 0x180a663f0: mov rsi, r15
    rsi = v11887;

    // 0x180a663fd: mov r12, r15
    r12 = v11887;

    // 0x180a66409: xor r12, r15
    r12 = v11887;

    // 0x180a6641d: mov r14, r11
    r14 = v11805;

    // 0x180a66427: mov rsi, r14
    rsi = v11953;

    // 0x180a6643d: mov rdx, r14
    rdx = v11953;

    // 0x180a66449: xor rdx, r14
    rdx = v11953;

    // 0x180a66465: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9779;

    // 0x180a66474: mov r14, r9
    r14 = v12046;

    // 0x180a66484: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10722;

    // 0x180a664a0: mov rbx, r11
    rbx = v11805;

    // 0x180a664aa: mov rsi, rbx
    rsi = v12089;

    // 0x180a664bd: mov r9, qword ptr [rbp - 0x78]
    r9 = v11051;

    // 0x180a664c9: mov r9, rbx
    r9 = v12089;

    // 0x180a664d2: shr r9, cl
    r9 = v12116;

    // 0x180a664f4: mov r9, rdx
    r9 = v12174;

    // 0x180a66508: mov rsi, r11
    rsi = v12187;

    // 0x180a66511: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v10065;

    // 0x180a6651c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v11428;

    // 0x180a6652b: mov r8, r11
    r8 = v12187;

    // 0x180a66542: xor r8, r11
    r8 = v12187;

    // 0x180a66550: add r14, r13
    r14 = v11795;

    // 0x180a6655d: mov rsi, rdi
    rsi = v12202;

    // 0x180a66567: mov rax, rsi
    rax = v12307;

    // 0x180a66574: mov rdi, r8
    rdi = v12270;

    // 0x180a66577: sub rdi, r14
    rdi = v12324;

    // 0x180a6657a: mov r8, rsi
    r8 = v12307;

    // 0x180a66593: xor r8, rsi
    r8 = v12307;

    // 0x180a6659e: mov rdx, r8
    rdx = v12373;

    // 0x180a665a9: mov rax, qword ptr [rbp - 0x48]
    rax = v9366;

    // 0x180a665ad: mov r12, qword ptr [rbp - 0x10]
    r12 = v9834;

    // 0x180a665c6: sub rbx, r10
    rbx = v12421;

    // 0x180a665d4: sub rdx, r14
    rdx = v12380;

    // 0x180a665d7: sub rdx, r13
    rdx = v12448;

    // 0x180a665e4: mov rdi, r15
    rdi = v12219;

    // 0x180a665e7: mov r8, r15
    r8 = v12219;

    // 0x180a665f1: mov rax, r8
    rax = v12477;

    // 0x180a665fa: sub rdx, rbx
    rdx = v12456;

    // 0x180a665fd: mov rsi, r8
    rsi = v12477;

    // 0x180a6661a: mov rax, r15
    rax = v12527;

    // 0x180a66630: mov rdx, r15
    rdx = v12527;

    // 0x180a6663c: xor rsi, r8
    rsi = v12477;

    // 0x180a6664d: xor rdx, r15
    rdx = v12527;

    // 0x180a66654: mov r15, r12
    r15 = v12399;

    // 0x180a66657: mov rax, qword ptr [rbp - 0x28]
    rax = v11588;

    // 0x180a6668a: mov r12, rdi
    r12 = v12466;

    // 0x180a66694: mov rax, rdi
    rax = v12666;

    // 0x180a6669d: mov r8, rdi
    r8 = v12666;

    // 0x180a666a9: xor r8, rdi
    r8 = v12666;

    // 0x180a666d7: mov rdi, r12
    rdi = v12657;

    // 0x180a666e5: mov rax, rdi
    rax = v12767;

    // 0x180a666ee: mov r8, rdi
    r8 = v12767;

    // 0x180a66721: mov rax, r12
    rax = v12657;

    // 0x180a6672b: mov r12, rax
    r12 = v12848;

    // 0x180a66734: mov r11, rax
    r11 = v12848;

    // 0x180a66749: mov rsi, rcx
    rsi = v12890;

    // 0x180a6674c: xor r11, rax
    r11 = v12848;

    // 0x180a66756: mov rax, r11
    rax = v12910;

    // 0x180a66759: sub rax, qword ptr [rbp - 0x18]
    rax = v12917;

    // 0x180a6675d: sub rax, r13
    rax = v12919;

    // 0x180a66760: sub rax, rbx
    rax = v12927;

    // 0x180a66763: sub rax, r9
    rax = v12935;

    // 0x180a66773: add r10, qword ptr [rbp - 0xd0]
    r10 = v10387;

    // 0x180a6677a: add r10, rbx
    r10 = v12961;

    // 0x180a6677d: add r10, r9
    r10 = v12969;

    // 0x180a66791: mov r13, rsi
    r13 = v12897;

    // 0x180a66794: add rax, rcx
    rax = v12987;

    // 0x180a667a9: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10400;

    // 0x180a667b0: mov rax, r9
    rax = v13043;

    // 0x180a667d2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v10374;

    // 0x180a667e1: add r10, rdx
    r10 = v13060;

    // 0x180a667e4: add r10, rdi
    r10 = v13053;

    // 0x180a667e7: add rax, r9
    rax = v13043;

    // 0x180a667f1: mov r15, qword ptr [rbp - 0xb8]
    r15 = v10413;

    // 0x180a667f8: mov rax, qword ptr [rbp - 0xe8]
    rax = v12063;

    // 0x180a667ff: sub r15, rax
    r15 = v13117;

    // 0x180a66802: mov r14, qword ptr [rbp - 0x50]
    r14 = v10331;

    // 0x180a66806: mov rdx, r14
    rdx = v13129;

    // 0x180a6681b: sub rcx, rdx
    rcx = v13139;

    // 0x180a6681e: mov r12, qword ptr [rbp - 0x40]
    r12 = v11763;

    // 0x180a66826: add rcx, rdx
    rcx = v13133;

    // 0x180a66829: sub r15, rcx
    r15 = v13121;

    // 0x180a66833: mov rdi, r15
    rdi = v13165;

    // 0x180a66836: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12028;

    // 0x180a6683e: mov r8, rcx
    r8 = v13175;

    // 0x180a66841: sub r8, rdi
    r8 = v13191;

    // 0x180a6684d: add rdx, rbx
    rdx = v13205;

    // 0x180a66850: sub r15, rbx
    r15 = v13165;

    // 0x180a66862: sub rcx, rax
    rcx = v13175;

    // 0x180a66865: add rcx, rbx
    rcx = v13225;

    // 0x180a66868: sub rcx, rdi
    rcx = v13237;

    // 0x180a6686b: sub rcx, r8
    rcx = v13245;

    // 0x180a6686e: mov rdi, r15
    rdi = v13215;

    // 0x180a66876: add rdx, rdi
    rdx = v13263;

    // 0x180a66879: sub rcx, rdi
    rcx = v13253;

    // 0x180a6687c: sub r15, rdi
    r15 = v13215;

    // 0x180a6687f: mov rax, qword ptr [rbp - 0x28]
    rax = v12598;

    // 0x180a66887: add rdx, rcx
    rdx = v13293;

    // 0x180a6688a: mov rdi, r15
    rdi = v13283;

    // 0x180a6688d: sub rdi, rcx
    rdi = v13305;

    // 0x180a66890: mov r15, r13
    r15 = v12999;

    // 0x180a66897: add rdi, rdx
    rdi = v13297;

    // 0x180a668ab: mov r9, qword ptr [rbp - 0x48]
    r9 = v9366;

    // 0x180a668b9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v10426;

    // 0x180a668d0: mov rbx, r14
    rbx = v13129;

    // 0x180a668d7: lea rdi, [r8 + rbx]
    rdi = v13351;

    // 0x180a668ec: sub rcx, rbx
    rcx = v13371;

    // 0x180a668ef: sub rcx, rdx
    rcx = v13401;

    // 0x180a66902: sub r14, rbx
    r14 = v13426;

    // 0x180a66905: mov r8, rcx
    r8 = v13409;

    // 0x180a66908: mov r9, rsi
    r9 = v13185;

    // 0x180a6690f: sub r14, rdx
    r14 = v13434;

    // 0x180a66912: sub r14, r8
    r14 = v13450;

    // 0x180a66922: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12241;

    // 0x180a6692a: mov r14, rax
    r14 = v13291;

    // 0x180a6692d: mov r12, rax
    r12 = v13291;

    // 0x180a66930: mov rax, qword ptr [rbp - 0x38]
    rax = v12431;

    // 0x180a66934: or r14, rax
    r14 = v13486;

    // 0x180a66937: or r14, r13
    r14 = v12999;

    // 0x180a6693a: sub rcx, r8
    rcx = v13409;

    // 0x180a6693d: sub rcx, rbx
    rcx = v13502;

    // 0x180a66944: add rdx, rdi
    rdx = v13385;

    // 0x180a66947: add rdx, r8
    rdx = v13522;

    // 0x180a6694a: add rdx, rbx
    rdx = v13530;

    // 0x180a6695a: add rdi, rcx
    rdi = v13548;

    // 0x180a6695d: mov r14, qword ptr [rbp - 0x48]
    r14 = v9366;

    // 0x180a6696a: mov r13, qword ptr [rbp - 0x108]
    r13 = v10480;

    // 0x180a66971: mov r8, r13
    r8 = v13583;

    // 0x180a66974: shr r8, cl
    r8 = t163;

    // 0x180a66977: mov rbx, qword ptr [rbp - 0x110]
    rbx = v10439;

    // 0x180a6697e: sub rbx, r8
    rbx = t164;

    // 0x180a66981: mov rdx, rax
    rdx = v13486;

    // 0x180a66984: or rdx, qword ptr [rbp - 0x40]
    rdx = v11763;

    // 0x180a66988: or rdx, qword ptr [rbp - 0x50]
    rdx = v10331;

    // 0x180a6698c: or rdx, r9
    rdx = v13444;

    // 0x180a6698f: or rdx, rsi
    rdx = v13476;

    // 0x180a66992: mov rcx, r12
    rcx = v13484;

    // 0x180a66995: or rcx, r15
    rcx = v13315;

    // 0x180a66998: or rcx, rdx
    rcx = v13627;

    // 0x180a6699f: add rbx, r8
    rbx = v13587;

    // 0x180a669a2: mov r8, qword ptr [rbp - 0x88]
    r8 = v11540;

    // 0x180a669b7: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9244;

    // 0x180a669be: mov rax, qword ptr [rbp - 0x18]
    rax = v13001;

    // 0x180a669c6: mov rax, qword ptr [rbp - 0x10]
    rax = v13090;

    // 0x180a669d4: mov rax, qword ptr [rbp - 0xb8]
    rax = v13321;

    // 0x180a669f6: or rax, r15
    rax = v13761;

    // 0x180a669f9: mov rsi, r15
    rsi = v13315;

    // 0x180a66a06: imul rdi, rax
    rdi = v13772;

    // 0x180a66a17: imul rax, qword ptr [rbp - 0x118]
    rax = v10452;

    // 0x180a66a41: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10065;

    // 0x180a66a6a: add rdi, rax
    rdi = v13805;

    // 0x180a66a8e: mov r15, qword ptr [rbp - 0x28]
    r15 = v12598;

    // 0x180a66a96: sub rdi, rdx
    rdi = v13881;

    // 0x180a66a99: sub rdi, rax
    rdi = v13895;

    // 0x180a66a9c: add rax, rbx
    rax = v13841;

    // 0x180a66a9f: and rbx, r13
    rbx = t165;

    // 0x180a66aa2: mov r10, qword ptr [rbp - 0x120]
    r10 = v10467;

    // 0x180a66aa9: sub r10, rbx
    r10 = t166;

    // 0x180a66ab0: add r10, rbx
    r10 = v13919;

    // 0x180a66ac5: imul rcx, r13
    rcx = t167;

    // 0x180a66ad1: add rcx, r13
    rcx = v13583;

    // 0x180a66adc: add rax, rdx
    rax = v13911;

    // 0x180a66ae3: add rax, rdi
    rax = v13999;

    // 0x180a66af8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11679;

    // 0x180a66b02: mov r14, qword ptr [rbp - 0x40]
    r14 = v11763;

    // 0x180a66b0a: add rax, rcx
    rax = v14032;

    // 0x180a66b0d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11727;

    // 0x180a66b14: sub rdx, rax
    rdx = t168;

    // 0x180a66b21: add rcx, rdx
    rcx = t169;

    // 0x180a66b29: mov rdx, qword ptr [rbp - 0x80]
    rdx = v12270;

    // 0x180a66b30: sub rdx, rcx
    rdx = v14082;

    // 0x180a66b40: mov r9, qword ptr [rbp - 0x20]
    r9 = v12241;

    // 0x180a66b48: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v10387;

    // 0x180a66b53: add rdx, rcx
    rdx = v14116;

    // 0x180a66b56: add rdx, r10
    rdx = v14118;

    // 0x180a66b66: mov r13, qword ptr [rbp - 0x38]
    r13 = v12431;

    // 0x180a66b6e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12373;

    // 0x180a66b75: sub rsi, rcx
    rsi = v14152;

    // 0x180a66b78: sub rsi, r10
    rsi = v14160;

    // 0x180a66b7b: sub rsi, rdi
    rsi = v14168;

    // 0x180a66b8e: sub r11, rcx
    r11 = v14194;

    // 0x180a66b91: sub r11, r10
    r11 = v14202;

    // 0x180a66b98: sub r11, rdi
    r11 = v14210;

    // 0x180a66b9b: sub r11, r8
    r11 = v14222;

    // 0x180a66bab: add rdi, rdx
    rdi = v14126;

    // 0x180a66bae: add rdi, r8
    rdi = v14248;

    // 0x180a66bbe: mov r11, qword ptr [rbp - 0x60]
    r11 = v13770;

    // 0x180a66bc6: add rcx, rax
    rcx = v14266;

    // 0x180a66c11: lea rax, [rcx + rdx]
    rax = v14339;

    // 0x180a66c19: sub rcx, rax
    rcx = v14335;

    // 0x180a66c26: add rsi, rcx
    rsi = v14355;

    // 0x180a66c2e: sub rcx, rsi
    rcx = v14347;

    // 0x180a66c3b: add rdi, rcx
    rdi = v14377;

    // 0x180a66c42: sub rcx, rdi
    rcx = v14369;

    // 0x180a66c4f: add r8, rcx
    r8 = v14399;

    // 0x180a66c56: sub rcx, r8
    rcx = v14391;

    // 0x180a66c63: add r10, rcx
    r10 = v14421;

    // 0x180a66c6a: sub rcx, r10
    rcx = v14413;

    // 0x180a66c6d: add rcx, rdx
    rcx = v14339;

    // 0x180a66c74: add rax, qword ptr [rbp - 0x128]
    rax = v10355;

    // 0x180a66c7b: add rax, rsi
    rax = v14455;

    // 0x180a66c7e: add rax, rdi
    rax = v14463;

    // 0x180a66c81: add rax, r8
    rax = v14471;

    // 0x180a66c84: add rax, r10
    rax = v14479;

    // 0x180a66c87: add rax, rcx
    rax = v14487;

    // 0x180a66ca2: pop rbp
    rbp = v8292;

    // 0x1803b97d3: mov rsp, r12
    rsp = v13678;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8614;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13717;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13556;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13654;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v13788;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8626;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8623;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13940;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8818;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8620;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13980;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8282;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14011;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8292;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8572;

    // 0x18012540a: mov rdi, r8
    rdi = v14553;

    // 0x18012540d: mov rsi, rcx
    rsi = v14561;

    // 0x18012541a: mov r10, r8
    r10 = v14553;

    // 0x18012541d: imul r10, rax
    r10 = 0x0;

    // 0x180125421: mov rbx, r10
    rbx = v14713;

    // 0x180125428: mov rcx, r10
    rcx = v14713;

    // 0x180125432: mov r8, rdx
    r8 = v14563;

    // 0x180125435: xor rbx, r10
    rbx = v14735;

    // 0x18012543c: xor rbx, rdi
    rbx = v14751;

    // 0x18012543f: shl r8, 0x27
    r8 = t170;

    // 0x180125443: or r8, r9
    r8 = t171;

    // 0x18012545e: xor rcx, rdi
    rcx = v14782;

    // 0x180125461: xor rcx, rax
    rcx = v14784;

    // 0x18012546e: imul rax, rbx
    rax = 0x0;

    // 0x180125479: sub r9, rax
    r9 = v14804;

    // 0x18012547c: mov rdx, rsi
    rdx = v14707;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t172;
    *(uint8_t*)0x7fff001fee4e = t173;
    *(uint8_t*)0x7fff001fee4d = t174;
    *(uint8_t*)0x7fff001fee4c = t175;
    *(uint8_t*)0x7fff001fee4b = t176;
    *(uint8_t*)0x7fff001fee4a = t177;
    *(uint8_t*)0x7fff001fee49 = t178;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t179;
    *(uint8_t*)0x7fff001fee7e = t180;
    *(uint8_t*)0x7fff001fee7d = t181;
    *(uint8_t*)0x7fff001fee7c = t182;
    *(uint8_t*)0x7fff001fee7b = t183;
    *(uint8_t*)0x7fff001fee7a = t184;
    *(uint8_t*)0x7fff001fee79 = t185;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t193;
    *(uint8_t*)0x7fff001feebe = t194;
    *(uint8_t*)0x7fff001feebd = t195;
    *(uint8_t*)0x7fff001feebc = t196;
    *(uint8_t*)0x7fff001feebb = t197;
    *(uint8_t*)0x7fff001feeba = t198;
    *(uint8_t*)0x7fff001feeb9 = t199;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t200;
    *(uint8_t*)0x7fff001feec6 = t201;
    *(uint8_t*)0x7fff001feec5 = t202;
    *(uint8_t*)0x7fff001feec4 = t203;
    *(uint8_t*)0x7fff001feec3 = t204;
    *(uint8_t*)0x7fff001feec2 = t205;
    *(uint8_t*)0x7fff001feec1 = t206;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t207;
    *(uint8_t*)0x7fff001feee6 = t208;
    *(uint8_t*)0x7fff001feee5 = t209;
    *(uint8_t*)0x7fff001feee4 = t210;
    *(uint8_t*)0x7fff001feee3 = t211;
    *(uint8_t*)0x7fff001feee2 = t212;
    *(uint8_t*)0x7fff001feee1 = t213;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t214;
    *(uint8_t*)0x7fff001feefe = t215;
    *(uint8_t*)0x7fff001feefd = t216;
    *(uint8_t*)0x7fff001feefc = t217;
    *(uint8_t*)0x7fff001feefb = t218;
    *(uint8_t*)0x7fff001feefa = t219;
    *(uint8_t*)0x7fff001feef9 = t220;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t221;
    *(uint8_t*)0x7fff001fef0e = t222;
    *(uint8_t*)0x7fff001fef0d = t223;
    *(uint8_t*)0x7fff001fef0c = t224;
    *(uint8_t*)0x7fff001fef0b = t225;
    *(uint8_t*)0x7fff001fef0a = t226;
    *(uint8_t*)0x7fff001fef09 = t227;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t228;
    *(uint8_t*)0x7fff001fef36 = t229;
    *(uint8_t*)0x7fff001fef35 = t230;
    *(uint8_t*)0x7fff001fef34 = t231;
    *(uint8_t*)0x7fff001fef33 = t232;
    *(uint8_t*)0x7fff001fef32 = t233;
    *(uint8_t*)0x7fff001fef31 = t234;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t242;
    *(uint8_t*)0x7fff001fef7e = t243;
    *(uint8_t*)0x7fff001fef7d = t244;
    *(uint8_t*)0x7fff001fef7c = t245;
    *(uint8_t*)0x7fff001fef7b = t246;
    *(uint8_t*)0x7fff001fef7a = t247;
    *(uint8_t*)0x7fff001fef79 = t248;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t249;
    *(uint8_t*)0x7fff001fefbe = t250;
    *(uint8_t*)0x7fff001fefbd = t251;
    *(uint8_t*)0x7fff001fefbc = t252;
    *(uint8_t*)0x7fff001fefbb = t253;
    *(uint8_t*)0x7fff001fefba = t254;
    *(uint8_t*)0x7fff001fefb9 = t255;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803a9f42: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bed5e2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bed5f3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18108a949: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18108a971: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x18108a98e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf7904284aa54cd1;

    // 0x18108a994: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2839;

    // 0x18108a9a4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf7904284aa54cd2;

    // 0x18108a9aa: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2869;

    // 0x18108a9de: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb3b13b143cb99d9c;

    // 0x18108a9eb: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x18108a9f2: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2947;

    // 0x18108aa1c: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3014;

    // 0x18108aa2f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6ad4465421d56310;

    // 0x18108aa35: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3052;

    // 0x18108aaba: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3210;

    // 0x18108aaff: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3161;

    // 0x18108ab15: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3316;

    // 0x18108ab1f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3334;

    // 0x18108ab64: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc3d0a7d3cb959f0b;

    // 0x18108ab6a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3433;

    // 0x18108ab71: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3446;

    // 0x18108abe6: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2796;

    // 0x18108ac2e: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3571;

    // 0x18108ac3f: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v2996;

    // 0x18108ac99: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x71aa223e0415a684;

    // 0x18108acc0: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3712;

    // 0x18108acd9: mov ecx, esi
    *(bytes<0>*)<sym> = t256;

    // 0x18108acff: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3927;

    // 0x18108ad0d: mov ecx, esi
    *(bytes<0>*)<sym> = t257;

    // 0x18108ad26: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t258;
    *(uint8_t*)0x7fff001fed6e = t259;
    *(uint8_t*)0x7fff001fed6d = t260;
    *(uint8_t*)0x7fff001fed6c = t261;
    *(uint8_t*)0x7fff001fed6b = t262;
    *(uint8_t*)0x7fff001fed6a = t263;
    *(uint8_t*)0x7fff001fed69 = t264;
    *(uint64_t*)0x7fff001fed68 = v3822;

    // 0x18108ad50: mov ecx, esi
    *(bytes<0>*)<sym> = t265;

    // 0x18108ad6c: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t266;
    *(uint8_t*)0x7fff001fedc6 = t267;
    *(uint8_t*)0x7fff001fedc5 = t268;
    *(uint8_t*)0x7fff001fedc4 = t269;
    *(uint8_t*)0x7fff001fedc3 = t270;
    *(uint8_t*)0x7fff001fedc2 = t271;
    *(uint8_t*)0x7fff001fedc1 = t272;
    *(uint64_t*)0x7fff001fedc0 = v4023;

    // 0x18108adb1: mov ecx, esi
    *(bytes<0>*)<sym> = t273;

    // 0x18108adcd: cmp r15, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x18108addf: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4206;

    // 0x18108adf6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4245;

    // 0x18108adfd: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v4258;

    // 0x18108ae07: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4276;

    // 0x18108ae0e: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v4289;

    // 0x18108ae42: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4339;

    // 0x18108ae7d: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18108ae89: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108aeab: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18108aeb0: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108aee1: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108af14: cmp r13d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108af2d: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108af56: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108af8d: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x18108afa3: cmp ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108afbc: cmp dword ptr [rbp - 0x38], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108afc6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4882;

    // 0x18108afce: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t275;
    *(uint8_t*)0x7fff001fed36 = t276;
    *(uint8_t*)0x7fff001fed35 = t277;
    *(uint8_t*)0x7fff001fed34 = t278;
    *(uint8_t*)0x7fff001fed33 = t279;
    *(uint8_t*)0x7fff001fed32 = t280;
    *(uint8_t*)0x7fff001fed31 = t281;
    *(uint64_t*)0x7fff001fed30 = v4895;

    // 0x18108afdd: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4910;

    // 0x18108afe8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t282;
    *(uint8_t*)0x7fff001fed2e = t283;
    *(uint8_t*)0x7fff001fed2d = t284;
    *(uint8_t*)0x7fff001fed2c = t285;
    *(uint8_t*)0x7fff001fed2b = t286;
    *(uint8_t*)0x7fff001fed2a = t287;
    *(uint8_t*)0x7fff001fed29 = t288;
    *(uint64_t*)0x7fff001fed28 = v4923;

    // 0x18108aff6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t289;
    *(uint8_t*)0x7fff001fee2e = t290;
    *(uint8_t*)0x7fff001fee2d = t291;
    *(uint8_t*)0x7fff001fee2c = t292;
    *(uint8_t*)0x7fff001fee2b = t293;
    *(uint8_t*)0x7fff001fee2a = t294;
    *(uint8_t*)0x7fff001fee29 = t295;
    *(uint64_t*)0x7fff001fee28 = v4936;

    // 0x18108b001: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t296;
    *(uint8_t*)0x7fff001fed3e = t297;
    *(uint8_t*)0x7fff001fed3d = t298;
    *(uint8_t*)0x7fff001fed3c = t299;
    *(uint8_t*)0x7fff001fed3b = t300;
    *(uint8_t*)0x7fff001fed3a = t301;
    *(uint8_t*)0x7fff001fed39 = t302;
    *(uint64_t*)0x7fff001fed38 = v4949;

    // 0x18108b00f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t303;
    *(uint8_t*)0x7fff001fed46 = t304;
    *(uint8_t*)0x7fff001fed45 = t305;
    *(uint8_t*)0x7fff001fed44 = t306;
    *(uint8_t*)0x7fff001fed43 = t307;
    *(uint8_t*)0x7fff001fed42 = t308;
    *(uint8_t*)0x7fff001fed41 = t309;
    *(uint64_t*)0x7fff001fed40 = v4962;

    // 0x18108b01d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t310;
    *(uint8_t*)0x7fff001fed26 = t311;
    *(uint8_t*)0x7fff001fed25 = t312;
    *(uint8_t*)0x7fff001fed24 = t313;
    *(uint8_t*)0x7fff001fed23 = t314;
    *(uint8_t*)0x7fff001fed22 = t315;
    *(uint8_t*)0x7fff001fed21 = t316;
    *(uint64_t*)0x7fff001fed20 = v4975;

    // 0x18108b02b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v4988;

    // 0x18108b04b: mov qword ptr [r8 + rax], r12
    *(uint64_t*)0x7fff001fedd8 = v4354;

    // 0x18108b04f: mov qword ptr [rsi + rax], r12
    *(uint64_t*)0x7fff001fedd8 = v4354;

    // 0x18108b053: mov qword ptr [r14 + rax], r12
    *(uint64_t*)0x7fff001fedd8 = v4354;

    // 0x18108b08b: mov word ptr [rdx + r8], ax
    *(uint16_t*)0x7fff001fedd8 = 0xcead;

    // 0x18108b0ca: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t317;
    *(uint8_t*)0x7fff001fed8e = t318;
    *(uint8_t*)0x7fff001fed8d = t319;
    *(uint8_t*)0x7fff001fed8c = t320;
    *(uint8_t*)0x7fff001fed8b = t321;
    *(uint8_t*)0x7fff001fed8a = t322;
    *(uint8_t*)0x7fff001fed89 = t323;
    *(uint64_t*)0x7fff001fed88 = v5157;

    // 0x18108b0fe: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5236;

    // 0x18108b14f: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18108b16c: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108b184: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108b2e0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x28250f61a0a4fb2d;

    // 0x18108b2f4: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5881;

    // 0x18108b305: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5907;

    // 0x18108b374: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6013;

    // 0x18108b386: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v6042;

    // 0x18108b3de: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v6155;

    // 0x18108b435: mov ecx, eax
    *(bytes<0>*)<sym> = t324;

    // 0x18108b445: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t325;
    *(uint8_t*)0x7fff001fed9e = t326;
    *(uint8_t*)0x7fff001fed9d = t327;
    *(uint8_t*)0x7fff001fed9c = t328;
    *(uint8_t*)0x7fff001fed9b = t329;
    *(uint8_t*)0x7fff001fed9a = t330;
    *(uint8_t*)0x7fff001fed99 = t331;
    *(uint64_t*)0x7fff001fed98 = v6271;

    // 0x18108b4b1: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v6397;

    // 0x18108b4da: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6437;

    // 0x18108b53f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t332;
    *(uint8_t*)0x7fff001fedae = t333;
    *(uint8_t*)0x7fff001fedad = t334;
    *(uint8_t*)0x7fff001fedac = t335;
    *(uint8_t*)0x7fff001fedab = t336;
    *(uint8_t*)0x7fff001fedaa = t337;
    *(uint8_t*)0x7fff001feda9 = t338;
    *(uint64_t*)0x7fff001feda8 = v6575;

    // 0x18108b59b: mov qword ptr [rax], rbx
    *(uint64_t*)0x7fff001fee40 = v6397;

    // 0x18108b59e: mov qword ptr [rax + 0x38], rdx
    *(uint64_t*)0x7fff001fee78 = v6753;

    // 0x18108b5d4: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
    *(uint64_t*)0x7fff001fee20 = v6825;

    // 0x18108b62a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6898;

    // 0x18108b659: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v6942;

    // 0x18108b660: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t346;
    *(uint8_t*)0x7fff001fee2e = t347;
    *(uint8_t*)0x7fff001fee2d = t348;
    *(uint8_t*)0x7fff001fee2c = t349;
    *(uint8_t*)0x7fff001fee2b = t350;
    *(uint8_t*)0x7fff001fee2a = t351;
    *(uint8_t*)0x7fff001fee29 = t352;
    *(uint64_t*)0x7fff001fee28 = v6965;

    // 0x18108b6a8: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7052;

    // 0x18108b6b0: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v7070;

    // 0x18108b6d9: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v7117;

    // 0x18108b7a3: mov qword ptr [r8 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t353;
    *(uint8_t*)0x7fff001feebe = t354;
    *(uint8_t*)0x7fff001feebd = t355;
    *(uint8_t*)0x7fff001feebc = t356;
    *(uint8_t*)0x7fff001feebb = t357;
    *(uint8_t*)0x7fff001feeba = t358;
    *(uint8_t*)0x7fff001feeb9 = t359;
    *(uint64_t*)0x7fff001feeb8 = v7375;

    // 0x18108b80c: mov qword ptr [r8 + 0x80], rdx
    *(uint64_t*)0x7fff001feec0 = v7574;

    // 0x18108b8be: mov qword ptr [r15 + 0xc8], r13
    *(uint64_t*)0x7fff001fef08 = v7799;

    // 0x18108b8d6: mov qword ptr [r15 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v7834;

    // 0x18108b903: mov qword ptr [r15 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
    *(uint64_t*)0x7fff001fef60 = v7894;

    // 0x18108b90a: mov qword ptr [r15 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7652;

    // 0x18108b918: mov qword ptr [r15 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7924;

    // 0x18108b980: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8025;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t367;
    *(uint8_t*)0x7fff001feff6 = t368;
    *(uint8_t*)0x7fff001feff5 = t369;
    *(uint8_t*)0x7fff001feff4 = t370;
    *(uint8_t*)0x7fff001feff3 = t371;
    *(uint8_t*)0x7fff001feff2 = t372;
    *(uint8_t*)0x7fff001feff1 = t373;
    *(uint64_t*)0x7fff001feff0 = v8258;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t374;
    *(uint8_t*)0x7fff001fefee = t375;
    *(uint8_t*)0x7fff001fefed = t376;
    *(uint8_t*)0x7fff001fefec = t377;
    *(uint8_t*)0x7fff001fefeb = t378;
    *(uint8_t*)0x7fff001fefea = t379;
    *(uint8_t*)0x7fff001fefe9 = t380;
    *(uint64_t*)0x7fff001fefe8 = v8262;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v8272;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t381;
    *(uint8_t*)0x7fff001fefde = t382;
    *(uint8_t*)0x7fff001fefdd = t383;
    *(uint8_t*)0x7fff001fefdc = t384;
    *(uint8_t*)0x7fff001fefdb = t385;
    *(uint8_t*)0x7fff001fefda = t386;
    *(uint8_t*)0x7fff001fefd9 = t387;
    *(uint64_t*)0x7fff001fefd8 = v8278;

    // 0x1800117e7: push rdi
    *(uint8_t*)0x7fff001fefd7 = t388;
    *(uint8_t*)0x7fff001fefd6 = t389;
    *(uint8_t*)0x7fff001fefd5 = t390;
    *(uint8_t*)0x7fff001fefd4 = t391;
    *(uint8_t*)0x7fff001fefd3 = t392;
    *(uint8_t*)0x7fff001fefd2 = t393;
    *(uint8_t*)0x7fff001fefd1 = t394;
    *(uint64_t*)0x7fff001fefd0 = v8236;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t395;
    *(uint8_t*)0x7fff001fefce = t396;
    *(uint8_t*)0x7fff001fefcd = t397;
    *(uint8_t*)0x7fff001fefcc = t398;
    *(uint8_t*)0x7fff001fefcb = t399;
    *(uint8_t*)0x7fff001fefca = t400;
    *(uint8_t*)0x7fff001fefc9 = t401;
    *(uint64_t*)0x7fff001fefc8 = v8270;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x2e48bbe28f5e03db;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v8394;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001ff18f = 0xf5;
    *(uint8_t*)0x7fff001ff18e = 0xfc;
    *(uint8_t*)0x7fff001ff18d = 0xf7;
    *(uint8_t*)0x7fff001ff18c = 0x3d;
    *(uint8_t*)0x7fff001ff18b = 0xcf;
    *(uint8_t*)0x7fff001ff18a = 0x12;
    *(uint8_t*)0x7fff001ff189 = 0xff;
    *(uint64_t*)0x7fff001ff188 = v8514;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint16_t*)0x7fff001ff170 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t402;
    *(uint8_t*)0x7fff001fee4e = t403;
    *(uint8_t*)0x7fff001fee4d = t404;
    *(uint8_t*)0x7fff001fee4c = t405;
    *(uint8_t*)0x7fff001fee4b = t406;
    *(uint8_t*)0x7fff001fee4a = t407;
    *(uint8_t*)0x7fff001fee49 = t408;
    *(uint64_t*)0x7fff001fee48 = v8614;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8570;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8680;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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
    *(uint64_t*)0x7fff001fee78 = v8547;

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
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf1;
    *(uint64_t*)0x7fff001fee28 = v8694;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
    *(uint64_t*)0x7fff001fee20 = v8611;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8805;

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
    *(uint64_t*)0x7fff001feeb8 = v8554;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t416;
    *(uint8_t*)0x7fff001feec6 = t417;
    *(uint8_t*)0x7fff001feec5 = t418;
    *(uint8_t*)0x7fff001feec4 = t419;
    *(uint8_t*)0x7fff001feec3 = t420;
    *(uint8_t*)0x7fff001feec2 = t421;
    *(uint8_t*)0x7fff001feec1 = t422;
    *(uint64_t*)0x7fff001feec0 = v8556;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v8483;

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
    *(uint8_t*)0x7fff001feee7 = t423;
    *(uint8_t*)0x7fff001feee6 = t424;
    *(uint8_t*)0x7fff001feee5 = t425;
    *(uint8_t*)0x7fff001feee4 = t426;
    *(uint8_t*)0x7fff001feee3 = t427;
    *(uint8_t*)0x7fff001feee2 = t428;
    *(uint8_t*)0x7fff001feee1 = t429;
    *(uint64_t*)0x7fff001feee0 = v8626;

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
    *(uint8_t*)0x7fff001feeff = t430;
    *(uint8_t*)0x7fff001feefe = t431;
    *(uint8_t*)0x7fff001feefd = t432;
    *(uint8_t*)0x7fff001feefc = t433;
    *(uint8_t*)0x7fff001feefb = t434;
    *(uint8_t*)0x7fff001feefa = t435;
    *(uint8_t*)0x7fff001feef9 = t436;
    *(uint64_t*)0x7fff001feef8 = v8623;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8821;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8969;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v8586;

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
    *(uint8_t*)0x7fff001fef37 = t437;
    *(uint8_t*)0x7fff001fef36 = t438;
    *(uint8_t*)0x7fff001fef35 = t439;
    *(uint8_t*)0x7fff001fef34 = t440;
    *(uint8_t*)0x7fff001fef33 = t441;
    *(uint8_t*)0x7fff001fef32 = t442;
    *(uint8_t*)0x7fff001fef31 = t443;
    *(uint64_t*)0x7fff001fef30 = v8818;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8620;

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
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
    *(uint64_t*)0x7fff001fef60 = v8617;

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
    *(uint8_t*)0x7fff001fef7f = t451;
    *(uint8_t*)0x7fff001fef7e = t452;
    *(uint8_t*)0x7fff001fef7d = t453;
    *(uint8_t*)0x7fff001fef7c = t454;
    *(uint8_t*)0x7fff001fef7b = t455;
    *(uint8_t*)0x7fff001fef7a = t456;
    *(uint8_t*)0x7fff001fef79 = t457;
    *(uint64_t*)0x7fff001fef78 = v8282;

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
    *(uint64_t*)0x7fff001fefb0 = v8982;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t458;
    *(uint8_t*)0x7fff001fefbe = t459;
    *(uint8_t*)0x7fff001fefbd = t460;
    *(uint8_t*)0x7fff001fefbc = t461;
    *(uint8_t*)0x7fff001fefbb = t462;
    *(uint8_t*)0x7fff001fefba = t463;
    *(uint8_t*)0x7fff001fefb9 = t464;
    *(uint64_t*)0x7fff001fefb8 = v8292;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8572;

    // 0x18040c703: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9248;

    // 0x18010f696: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9281;

    // 0x18010f6a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9302;

    // 0x180a65b68: push rbp
    *(uint8_t*)0x7fff001fee37 = t458;
    *(uint8_t*)0x7fff001fee36 = t459;
    *(uint8_t*)0x7fff001fee35 = t460;
    *(uint8_t*)0x7fff001fee34 = t461;
    *(uint8_t*)0x7fff001fee33 = t462;
    *(uint8_t*)0x7fff001fee32 = t463;
    *(uint8_t*)0x7fff001fee31 = t464;
    *(uint64_t*)0x7fff001fee30 = v8292;

    // 0x180a65b73: movzx eax, byte ptr [r12 + 8]
    *(bytes<0>*)<sym> = t465;

    // 0x180a65b81: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v9244;

    // 0x180a65ba5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x35;
    *(uint8_t*)0x7fff001fedee = 0xc9;
    *(uint8_t*)0x7fff001feded = 0xcb;
    *(uint8_t*)0x7fff001fedec = 0xcf;
    *(uint8_t*)0x7fff001fedeb = 0x9a;
    *(uint8_t*)0x7fff001fedea = 0x54;
    *(uint8_t*)0x7fff001fede9 = 0x75;
    *(uint64_t*)0x7fff001fede8 = v9366;

    // 0x180a65bd3: mov ecx, edx
    *(bytes<0>*)<sym> = t466;

    // 0x180a65c10: mov ecx, edx
    *(bytes<0>*)<sym> = t467;

    // 0x180a65c39: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t468;
    *(uint8_t*)0x7fff001fedfe = t469;
    *(uint8_t*)0x7fff001fedfd = t470;
    *(uint8_t*)0x7fff001fedfc = t471;
    *(uint8_t*)0x7fff001fedfb = t472;
    *(uint8_t*)0x7fff001fedfa = t473;
    *(uint8_t*)0x7fff001fedf9 = t474;
    *(uint64_t*)0x7fff001fedf8 = v9383;

    // 0x180a65c5b: mov ecx, edx
    *(bytes<0>*)<sym> = t475;

    // 0x180a65c63: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t476;
    *(uint8_t*)0x7fff001fed8e = t477;
    *(uint8_t*)0x7fff001fed8d = t478;
    *(uint8_t*)0x7fff001fed8c = t479;
    *(uint8_t*)0x7fff001fed8b = t480;
    *(uint8_t*)0x7fff001fed8a = t481;
    *(uint8_t*)0x7fff001fed89 = t482;
    *(uint64_t*)0x7fff001fed88 = v9616;

    // 0x180a65c84: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t483;
    *(uint8_t*)0x7fff001fedf6 = t484;
    *(uint8_t*)0x7fff001fedf5 = t485;
    *(uint8_t*)0x7fff001fedf4 = t486;
    *(uint8_t*)0x7fff001fedf3 = t487;
    *(uint8_t*)0x7fff001fedf2 = t488;
    *(uint8_t*)0x7fff001fedf1 = t489;
    *(uint64_t*)0x7fff001fedf0 = v9545;

    // 0x180a65cbf: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x180a65cd8: cmp r10, rax
    *(bytes<0>*)<sym> = t491;

    // 0x180a65ce7: and ecx, esi
    *(bytes<0>*)<sym> = t492;

    // 0x180a65ce9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t493;
    *(uint8_t*)0x7fff001fee06 = t494;
    *(uint8_t*)0x7fff001fee05 = t495;
    *(uint8_t*)0x7fff001fee04 = t496;
    *(uint8_t*)0x7fff001fee03 = t497;
    *(uint8_t*)0x7fff001fee02 = t498;
    *(uint8_t*)0x7fff001fee01 = t499;
    *(uint64_t*)0x7fff001fee00 = v9779;

    // 0x180a65cff: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbef7de9c8c73c3b3;

    // 0x180a65d02: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180a65d12: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbef7de9c8c73c3b4;

    // 0x180a65d1b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9834;

    // 0x180a65d2c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcc8349204b016d70;

    // 0x180a65d33: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v9866;

    // 0x180a65d41: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcc8349204b016d6f;

    // 0x180a65d4c: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t500;
    *(uint8_t*)0x7fff001fed96 = t501;
    *(uint8_t*)0x7fff001fed95 = t502;
    *(uint8_t*)0x7fff001fed94 = t503;
    *(uint8_t*)0x7fff001fed93 = t504;
    *(uint8_t*)0x7fff001fed92 = t505;
    *(uint8_t*)0x7fff001fed91 = t506;
    *(uint64_t*)0x7fff001fed90 = v9437;

    // 0x180a65d56: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t507;
    *(uint8_t*)0x7fff001fed9e = t508;
    *(uint8_t*)0x7fff001fed9d = t509;
    *(uint8_t*)0x7fff001fed9c = t510;
    *(uint8_t*)0x7fff001fed9b = t511;
    *(uint8_t*)0x7fff001fed9a = t512;
    *(uint8_t*)0x7fff001fed99 = t513;
    *(uint64_t*)0x7fff001fed98 = v9904;

    // 0x180a65db2: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10031;

    // 0x180a65e0c: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf1;
    *(uint64_t*)0x7fff001fed80 = v10065;

    // 0x180a65e4a: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v10091;

    // 0x180a65ea3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6636a1940690e908;

    // 0x180a65eb0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10331;

    // 0x180a65ec6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v10355;

    // 0x180a65ed1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10374;

    // 0x180a65edb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x95;
    *(uint8_t*)0x7fff001fed66 = 0x3a;
    *(uint8_t*)0x7fff001fed65 = 0x28;
    *(uint8_t*)0x7fff001fed64 = 0x1e;
    *(uint8_t*)0x7fff001fed63 = 0xac;
    *(uint8_t*)0x7fff001fed62 = 0xfa;
    *(uint8_t*)0x7fff001fed61 = 0xbb;
    *(uint64_t*)0x7fff001fed60 = v10387;

    // 0x180a65ee6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10400;

    // 0x180a65ef1: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v10413;

    // 0x180a65efc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf1;
    *(uint64_t*)0x7fff001fed30 = v10426;

    // 0x180a65f0a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t514;
    *(uint8_t*)0x7fff001fed26 = t515;
    *(uint8_t*)0x7fff001fed25 = t516;
    *(uint8_t*)0x7fff001fed24 = t517;
    *(uint8_t*)0x7fff001fed23 = t518;
    *(uint8_t*)0x7fff001fed22 = t519;
    *(uint8_t*)0x7fff001fed21 = t520;
    *(uint64_t*)0x7fff001fed20 = v10439;

    // 0x180a65f18: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xd1;
    *(uint8_t*)0x7fff001fed1e = 0xb7;
    *(uint8_t*)0x7fff001fed1d = 0x44;
    *(uint8_t*)0x7fff001fed1c = 0x1d;
    *(uint8_t*)0x7fff001fed1b = 0x70;
    *(uint8_t*)0x7fff001fed1a = 0xa1;
    *(uint8_t*)0x7fff001fed19 = 0xfc;
    *(uint64_t*)0x7fff001fed18 = v10452;

    // 0x180a65f2d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x80;
    *(uint8_t*)0x7fff001fed12 = 0x29;
    *(uint8_t*)0x7fff001fed11 = 0x1f;
    *(uint64_t*)0x7fff001fed10 = v10467;

    // 0x180a65f3b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t521;
    *(uint8_t*)0x7fff001fed2e = t522;
    *(uint8_t*)0x7fff001fed2d = t523;
    *(uint8_t*)0x7fff001fed2c = t524;
    *(uint8_t*)0x7fff001fed2b = t525;
    *(uint8_t*)0x7fff001fed2a = t526;
    *(uint8_t*)0x7fff001fed29 = t527;
    *(uint64_t*)0x7fff001fed28 = v10480;

    // 0x180a65fa8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v10465;

    // 0x180a65fe6: mov ecx, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x180a66012: mov ecx, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x180a66020: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v10722;

    // 0x180a66045: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v10495;

    // 0x180a66056: mov ecx, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x180a660aa: mov ecx, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x180a66129: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t529;
    *(uint8_t*)0x7fff001fedbe = t530;
    *(uint8_t*)0x7fff001fedbd = t531;
    *(uint8_t*)0x7fff001fedbc = t532;
    *(uint8_t*)0x7fff001fedbb = t533;
    *(uint8_t*)0x7fff001fedba = t534;
    *(uint8_t*)0x7fff001fedb9 = t535;
    *(uint64_t*)0x7fff001fedb8 = v11051;

    // 0x180a66234: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xd0;
    *(uint8_t*)0x7fff001fed96 = 0x6a;
    *(uint8_t*)0x7fff001fed95 = 0x7d;
    *(uint8_t*)0x7fff001fed94 = 0x85;
    *(uint8_t*)0x7fff001fed93 = 0x70;
    *(uint8_t*)0x7fff001fed92 = 0x84;
    *(uint8_t*)0x7fff001fed91 = 0x10;
    *(uint64_t*)0x7fff001fed90 = v11338;

    // 0x180a66245: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x53;
    *(uint8_t*)0x7fff001fedce = 0x8f;
    *(uint8_t*)0x7fff001fedcd = 0x29;
    *(uint8_t*)0x7fff001fedcc = 0x19;
    *(uint64_t*)0x7fff001fedc8 = v11268;

    // 0x180a66256: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xc9;
    *(uint8_t*)0x7fff001fed8e = 0x90;
    *(uint8_t*)0x7fff001fed8d = 0x2c;
    *(uint8_t*)0x7fff001fed8c = 0x94;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x2d;
    *(uint8_t*)0x7fff001fed89 = 0xf9;
    *(uint64_t*)0x7fff001fed88 = v11389;

    // 0x180a66266: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x180a6626e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11428;

    // 0x180a662c5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x45;
    *(uint8_t*)0x7fff001fedae = 0x28;
    *(uint8_t*)0x7fff001fedad = 0x51;
    *(uint8_t*)0x7fff001fedac = 0x24;
    *(uint8_t*)0x7fff001fedab = 0xbb;
    *(uint8_t*)0x7fff001fedaa = 0x55;
    *(uint8_t*)0x7fff001feda9 = 0x81;
    *(uint64_t*)0x7fff001feda8 = v11540;

    // 0x180a662f3: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v11588;

    // 0x180a66340: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x85;
    *(uint8_t*)0x7fff001fed9e = 0x3a;
    *(uint8_t*)0x7fff001fed9d = 0x77;
    *(uint8_t*)0x7fff001fed9c = 0xdd;
    *(uint8_t*)0x7fff001fed9b = 0x41;
    *(uint8_t*)0x7fff001fed9a = 0x9;
    *(uint8_t*)0x7fff001fed99 = 0xf2;
    *(uint64_t*)0x7fff001fed98 = v11679;

    // 0x180a6634e: mov ecx, esi
    *(bytes<0>*)<sym> = t536;

    // 0x180a6635e: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t537;
    *(uint8_t*)0x7fff001feda6 = t538;
    *(uint8_t*)0x7fff001feda5 = t539;
    *(uint8_t*)0x7fff001feda4 = t540;
    *(uint8_t*)0x7fff001feda3 = t541;
    *(uint8_t*)0x7fff001feda2 = t542;
    *(uint8_t*)0x7fff001feda1 = t543;
    *(uint64_t*)0x7fff001feda0 = v11727;

    // 0x180a66381: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11763;

    // 0x180a6646c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12028;

    // 0x180a6648c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12063;

    // 0x180a664ee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x16a1af1b34651174;

    // 0x180a66523: mov qword ptr [r8 + rcx], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf1;
    *(uint64_t*)0x7fff001fedd8 = v12202;

    // 0x180a6653e: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12241;

    // 0x180a6654c: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xd5;
    *(uint8_t*)0x7fff001fedb6 = 0x2;
    *(uint8_t*)0x7fff001fedb5 = 0x95;
    *(uint8_t*)0x7fff001fedb4 = 0xc3;
    *(uint8_t*)0x7fff001fedb3 = 0x63;
    *(uint8_t*)0x7fff001fedb2 = 0x97;
    *(uint8_t*)0x7fff001fedb1 = 0xcb;
    *(uint64_t*)0x7fff001fedb0 = v12270;

    // 0x180a665a1: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xbc;
    *(uint8_t*)0x7fff001fedbe = 0xd5;
    *(uint8_t*)0x7fff001fedbd = 0x21;
    *(uint8_t*)0x7fff001fedbc = 0x63;
    *(uint8_t*)0x7fff001fedbb = 0x93;
    *(uint8_t*)0x7fff001fedba = 0xb4;
    *(uint8_t*)0x7fff001fedb9 = 0x6c;
    *(uint64_t*)0x7fff001fedb8 = v12373;

    // 0x180a665b4: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v12288;

    // 0x180a665cc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12431;

    // 0x180a6665e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12598;

    // 0x180a66675: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x837912146e958a3f;

    // 0x180a6667d: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180a666c6: cmp r8, rax
    *(bytes<0>*)<sym> = 0x19ac8266acf3b437;

    // 0x180a666da: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf1;
    *(uint64_t*)0x7fff001fedc0 = v12657;

    // 0x180a66710: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1e562cbdeb4de948;

    // 0x180a66797: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x8b;
    *(uint8_t*)0x7fff001fee1e = 0x65;
    *(uint8_t*)0x7fff001fee1d = 0xa2;
    *(uint8_t*)0x7fff001fee1c = 0x44;
    *(uint8_t*)0x7fff001fee1b = 0x2;
    *(uint8_t*)0x7fff001fee1a = 0xb5;
    *(uint8_t*)0x7fff001fee19 = 0xfb;
    *(uint64_t*)0x7fff001fee18 = v13001;

    // 0x180a667ea: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13090;

    // 0x180a6689a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13321;

    // 0x180a669c2: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x8b;
    *(uint8_t*)0x7fff001fee46 = 0x65;
    *(uint8_t*)0x7fff001fee45 = 0xa2;
    *(uint8_t*)0x7fff001fee44 = 0x44;
    *(uint8_t*)0x7fff001fee43 = 0x2;
    *(uint8_t*)0x7fff001fee42 = 0xb5;
    *(uint8_t*)0x7fff001fee41 = 0xfb;
    *(uint64_t*)0x7fff001fee40 = v13680;

    // 0x180a669ca: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v13693;

    // 0x180a669cf: mov qword ptr [r12 + 0x20], r10
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v13109;

    // 0x180a669db: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v13717;

    // 0x180a669e0: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v13556;

    // 0x180a669e5: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t544;
    *(uint8_t*)0x7fff001feec6 = t545;
    *(uint8_t*)0x7fff001feec5 = t546;
    *(uint8_t*)0x7fff001feec4 = t547;
    *(uint8_t*)0x7fff001feec3 = t548;
    *(uint8_t*)0x7fff001feec2 = t549;
    *(uint8_t*)0x7fff001feec1 = t550;
    *(uint64_t*)0x7fff001feec0 = v13654;

    // 0x180a66a1f: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0xd1;
    *(uint8_t*)0x7fff001feece = 0xb7;
    *(uint8_t*)0x7fff001feecd = 0x44;
    *(uint8_t*)0x7fff001feecc = 0x1d;
    *(uint8_t*)0x7fff001feecb = 0x70;
    *(uint8_t*)0x7fff001feeca = 0xa1;
    *(uint8_t*)0x7fff001feec9 = 0xfc;
    *(uint64_t*)0x7fff001feec8 = v13788;

    // 0x180a66ab3: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t551;
    *(uint8_t*)0x7fff001fef0e = t552;
    *(uint8_t*)0x7fff001fef0d = t553;
    *(uint8_t*)0x7fff001fef0c = t554;
    *(uint8_t*)0x7fff001fef0b = t555;
    *(uint8_t*)0x7fff001fef0a = t556;
    *(uint8_t*)0x7fff001fef09 = t557;
    *(uint64_t*)0x7fff001fef08 = v13940;

    // 0x180a66ac9: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13770;

    // 0x180a66ad4: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t558;
    *(uint8_t*)0x7fff001fef66 = t559;
    *(uint8_t*)0x7fff001fef65 = t560;
    *(uint8_t*)0x7fff001fef64 = t561;
    *(uint8_t*)0x7fff001fef63 = t562;
    *(uint8_t*)0x7fff001fef62 = t563;
    *(uint8_t*)0x7fff001fef61 = t564;
    *(uint64_t*)0x7fff001fef60 = v13980;

    // 0x180a66ae6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v14011;

    // 0x180a66bc9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14280;

    // 0x180a66bdb: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14299;

    // 0x180a66bf0: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14314;

    // 0x1803b97d6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1803b97db;

    // 0x1803b97e3: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1803b97e8;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t565;
    *(uint8_t*)0x7fff001feff6 = t566;
    *(uint8_t*)0x7fff001feff5 = t567;
    *(uint8_t*)0x7fff001feff4 = t568;
    *(uint8_t*)0x7fff001feff3 = t569;
    *(uint8_t*)0x7fff001feff2 = t570;
    *(uint8_t*)0x7fff001feff1 = t571;
    *(uint64_t*)0x7fff001feff0 = v14569;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t572;
    *(uint8_t*)0x7fff001fefee = t573;
    *(uint8_t*)0x7fff001fefed = t574;
    *(uint8_t*)0x7fff001fefec = t575;
    *(uint8_t*)0x7fff001fefeb = t576;
    *(uint8_t*)0x7fff001fefea = t577;
    *(uint8_t*)0x7fff001fefe9 = t578;
    *(uint64_t*)0x7fff001fefe8 = v14573;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t579;
    *(uint8_t*)0x7fff001fefe6 = t580;
    *(uint8_t*)0x7fff001fefe5 = t581;
    *(uint8_t*)0x7fff001fefe4 = t582;
    *(uint8_t*)0x7fff001fefe3 = t583;
    *(uint8_t*)0x7fff001fefe2 = t584;
    *(uint8_t*)0x7fff001fefe1 = t585;
    *(uint64_t*)0x7fff001fefe0 = v14589;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t586;
    *(uint8_t*)0x7fff001fefde = t587;
    *(uint8_t*)0x7fff001fefdd = t588;
    *(uint8_t*)0x7fff001fefdc = t589;
    *(uint8_t*)0x7fff001fefdb = t590;
    *(uint8_t*)0x7fff001fefda = t591;
    *(uint8_t*)0x7fff001fefd9 = t592;
    *(uint64_t*)0x7fff001fefd8 = v14547;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t593;
    *(uint8_t*)0x7fff001fefd6 = t594;
    *(uint8_t*)0x7fff001fefd5 = t595;
    *(uint8_t*)0x7fff001fefd4 = t596;
    *(uint8_t*)0x7fff001fefd3 = t597;
    *(uint8_t*)0x7fff001fefd2 = t598;
    *(uint8_t*)0x7fff001fefd1 = t599;
    *(uint64_t*)0x7fff001fefd0 = v14603;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t600;
    *(uint8_t*)0x7fff001fefce = t601;
    *(uint8_t*)0x7fff001fefcd = t602;
    *(uint8_t*)0x7fff001fefcc = t603;
    *(uint8_t*)0x7fff001fefcb = t604;
    *(uint8_t*)0x7fff001fefca = t605;
    *(uint8_t*)0x7fff001fefc9 = t606;
    *(uint64_t*)0x7fff001fefc8 = v14581;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a9189: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
