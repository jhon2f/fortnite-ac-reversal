# Devirtualized pseudocode — chain bdll_1803e15d0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e15d0` |
| seed | `0x6ec7e874d5689463` |
| insns_emulated | `3763` |
| expected_insns | `1039` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfb912bdfbdf6c63d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1021 |
| raw mem_writes | 6611 |
| stmts after lifting | 2514 |
| constant-only writes before fold | 1184 |
| constant-only writes after fold  | 1184 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 595 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.86 |

## Final register state (meta.final_regs)

```
   rax = 0x438f6d69d76ffb5c
   rcx = 0xef13d79eec681745
   rdx = 0x10
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef78
   rip = 0xfb912bdfbdf6c63f
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2792)
    t2 = (v2983 + v2964)
    t3 = (v3006 - v3004)
    t4 = (v3004 - v2807)
    t5 = (v3071 + v3061)
    t6 = (v3086 + v3078)
    t7 = (v3113 + v3061)
    t8 = (v3120 - v3096)
    t9 = (v3136 + v3128)
   t10 = (v3333 - v3341)
   t11 = (v3353 + v3345)
   t12 = (v3532 ^ v3530)
   t13 = (v3534 * v3530)
   t14 = (v3545 >> 0x3c)
   t15 = (v3554 >> 0x20)
   t16 = (v3556 >> (zext<64>(extract<7:0>(v3547)) & 0x3f))
   t17 = (v3563 ^ v3541)
   t18 = (v3591 * v3530)
   t19 = (v3604 ^ v3602)
   t20 = (v3606 * v3602)
   t21 = (v3617 >> 0x3c)
   t22 = (v3626 >> 0x20)
   t23 = (v3628 >> (zext<64>(extract<7:0>(v3619)) & 0x3f))
   t24 = (v3635 ^ v3613)
   t25 = (v3642 * v3602)
   t26 = (v3598 ^ v3649)
   t27 = (v3660 + v3653)
   t28 = (v3672 ^ v3670)
   t29 = (v3674 * v3670)
   t30 = (v3685 >> 0x3c)
   t31 = (v3694 >> 0x20)
   t32 = (v3696 >> (zext<64>(extract<7:0>(v3687)) & 0x3f))
   t33 = (v3703 ^ v3681)
   t34 = (v3710 * v3670)
   t35 = (v3717 ^ v3649)
   t36 = (v3730 ^ v3728)
   t37 = (v3743 * v3728)
   t38 = (v3754 >> 0x3c)
   t39 = (v3763 >> 0x20)
   t40 = (v3765 >> (zext<64>(extract<7:0>(v3756)) & 0x3f))
   t41 = (v3779 ^ v3721)
   t42 = (v3772 ^ v3750)
   t43 = (v3788 * v3728)
   t44 = (v3795 ^ v3649)
   t45 = (v3806 ^ v3799)
   t46 = (v3161 + v2782)
   t47 = (v3815 + 0xffffffffffffff30)
   t48 = -(v3161)
   t49 = (v3859 + v3884)
   t50 = (v3897 + v3841)
   t51 = (v3367 + v2782)
   t52 = (v3924 + 0xffffffffffffff30)
   t53 = -(v3367)
   t54 = (v3808 | v3781)
   t55 = concat(0x0, ((v3980 == 1) ? 0x1 : 0x0))
   t56 = (v4150 ^ v4148)
   t57 = (v4152 * v4148)
   t58 = (v4163 >> 0x3c)
   t59 = (v4172 >> 0x20)
   t60 = (v4174 >> (zext<64>(extract<7:0>(v4165)) & 0x3f))
   t61 = (v4181 ^ v4159)
   t62 = (v4203 * v4148)
   t63 = (v4210 ^ v3649)
   t64 = concat(0x0, ((v4236 == 1) ? 0x1 : 0x0))
   t65 = (v4242 ^ v4240)
   t66 = (v4244 * v4240)
   t67 = (v4255 >> 0x3c)
   t68 = (v4264 >> 0x20)
   t69 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t70 = zext<?>(v4280)
   t71 = (v4281 * v3662)
   t72 = (v4273 ^ v4251)
   t73 = (v4292 * v4240)
   t74 = (v4305 ^ v4303)
   t75 = (v4307 * v4303)
   t76 = (v4318 >> 0x3c)
   t77 = (v4327 >> 0x20)
   t78 = (v4329 >> (zext<64>(extract<7:0>(v4320)) & 0x3f))
   t79 = (v4336 ^ v4314)
   t80 = (v4343 * v4303)
   t81 = (v4350 ^ v4299)
   t82 = (v4363 ^ v4361)
   t83 = (v4365 * v4361)
   t84 = (v4376 >> 0x3c)
   t85 = (v4385 >> 0x20)
   t86 = (v4387 >> (zext<64>(extract<7:0>(v4378)) & 0x3f))
   t87 = (v4401 ^ v4354)
   t88 = (v4394 ^ v4372)
   t89 = (v4410 * v4361)
   t90 = (v4417 ^ v4299)
   t91 = (v4428 ^ v4421)
   t92 = (v4430 | v4403)
   t93 = (v4446 ^ v4444)
   t94 = (v4448 * v4444)
   t95 = (v4459 >> 0x3c)
   t96 = (v4468 >> 0x20)
   t97 = (v4470 >> (zext<64>(extract<7:0>(v4461)) & 0x3f))
   t98 = (v4477 ^ v4455)
   t99 = (v4484 * v4444)
  t100 = (v4491 ^ v4299)
  t101 = (v4502 ^ v4495)
  t102 = (v4535 - v4288)
  t103 = (v4537 + 0x122fc)
  t104 = (v4504 | v4437)
  t105 = concat(0x0, ((v4562 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4568)
  t107 = (v4591 ^ v4589)
  t108 = (v4593 * v4589)
  t109 = (v4604 >> 0x3c)
  t110 = (v4613 >> 0x20)
  t111 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
  t112 = (v4622 ^ v4600)
  t113 = (v4629 * v4589)
  t114 = (v4636 ^ v4299)
  t115 = (v4288 + v3982)
  t116 = (v4288 + v4553)
  t117 = (v4679 - v4671)
  t118 = (v4689 + v4681)
  t119 = (v4701 ^ v4699)
  t120 = (v4703 * v4699)
  t121 = (v4714 >> 0x3c)
  t122 = (v4723 >> 0x20)
  t123 = (v4725 >> (zext<64>(extract<7:0>(v4716)) & 0x3f))
  t124 = (v4741 ^ v4739)
  t125 = (v4743 * v4739)
  t126 = (v4754 >> 0x3c)
  t127 = (v4763 >> 0x20)
  t128 = (v4765 >> (zext<64>(extract<7:0>(v4756)) & 0x3f))
  t129 = (v4732 ^ v4710)
  t130 = (v4779 * v4699)
  t131 = (v4772 ^ v4750)
  t132 = (v4790 * v4739)
  t133 = (v4797 ^ v4786)
  t134 = (v4808 ^ v4801)
  t135 = (v4819 ^ v4817)
  t136 = (v4821 * v4817)
  t137 = (v4832 >> 0x3c)
  t138 = (v4841 >> 0x20)
  t139 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
  t140 = (v4850 ^ v4828)
  t141 = (v4857 * v4817)
  t142 = (v4864 ^ v4786)
  t143 = (v4875 ^ v4868)
  t144 = (v4886 ^ v4884)
  t145 = (v4888 * v4884)
  t146 = (v4899 >> 0x3c)
  t147 = (v4908 >> 0x20)
  t148 = (v4910 >> (zext<64>(extract<7:0>(v4901)) & 0x3f))
  t149 = (v4877 | v4810)
  t150 = (v4917 ^ v4895)
  t151 = (v4931 * v4884)
  t152 = (v4938 ^ v4786)
  t153 = (v4949 ^ v4942)
  t154 = (v4691 * v4576)
  t155 = (v4671 + v4958)
  t156 = (v5007 - v4999)
  t157 = (v4951 | v4924)
  t158 = concat(0x0, ((v5046 == 1) ? 0x1 : 0x0))
  t159 = (v5054 ^ v5052)
  t160 = (v5056 * v5052)
  t161 = (v5067 >> 0x3c)
  t162 = (v5076 >> 0x20)
  t163 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
  t164 = (v5085 ^ v5063)
  t165 = (v5127 * v5052)
  t166 = (v5134 ^ v4786)
  t167 = (v5156 - v4999)
  t168 = (v5174 + v5166)
  t169 = (v5209 - v5201)
  t170 = (v5875 - v4999)
  t171 = (v5914 + v5906)
  t172 = (v4553 + v4658)
  t173 = (v5924 + v4958)
  t174 = (v5956 + v5948)
  t175 = (v6133 ^ v6141)
  t176 = (v6143 - v6150)
  t177 = (v6160 | v4517)
  t178 = (v6152 * v6162)
  t179 = (v6150 + v6180)
  t180 = (v6186 - v6193)
  t181 = (v6249 + v6201)
  t182 = (v6345 & v6141)
  t183 = (v6347 + v6347)
  t184 = (v6337 + v6141)
  t185 = (v6362 - v6354)
  t186 = (v6374 >> 0x21)
  t187 = zext<?>(v6392)
  t188 = -(v6406)
  t189 = (v6430 & v6428)
  t190 = (v6364 & v6428)
  t191 = (v6446 >> 0x22)
  t192 = zext<?>(v6470)
  t193 = (v6366 & v6428)
  t194 = zext<?>(v6494)
  t195 = (v6495 << 0x22)
  t196 = (v6479 - v6511)
  t197 = (v6526 + v6519)
  t198 = (v6578 ^ v6141)
  t199 = (v6602 - v6604)
  t200 = (v6606 * v6162)
  t201 = (v6604 + v6614)
  t202 = (v6586 - v6618)
  t203 = -(v6638)
  t204 = (v6595 - v6646)
  t205 = (v6684 + v6674)
  t206 = (v6731 & v6714)
  t207 = (v6767 & v6714)
  t208 = (v6759 + 0x10)
  t209 = (v6727 >> 0x29)
  t210 = concat(0x0, (((~(v6818) & ~(v6822)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6849)
  t212 = (v6776 & v6714)
  t213 = zext<?>(v6873)
  t214 = zext<?>(v6890)
  t215 = (v6899 << 0x29)
  t216 = (v6858 - v6914)
  t217 = (v6916 + v6907)
  t218 = (v6924 * v6162)
  t219 = (v6947 + v6932)
  t220 = (v6940 - v6949)
  t221 = (v6967 + v6957)
  t222 = -(v6981)
  t223 = (v7003 + v7001)
  t224 = (v7005 - v6965)
  t225 = (v7109 + v7117)
  t226 = (v7119 - v7121)
  t227 = (v7131 + v3905)
  t228 = (v7154 + v7117)
  t229 = (v7156 - v7166)
  t230 = (v7166 + v2944)
  t231 = (v7186 + v7178)
  t232 = (v7121 - v7221)
  t233 = (v7236 + v7228)
  t234 = (v7277 + v7271)
  t235 = zext<?>(v7358)
  t236 = zext<?>(v7361)
  t237 = zext<?>(v7371)
  t238 = zext<?>(v7374)
  t239 = (v7382 >> 0x16)
  t240 = zext<?>(v7391)
  t241 = zext<?>(v7394)
  t242 = concat(0x0, (((~(v7418) & ~(v7422)) == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v7443)
  t244 = zext<?>(v7452)
  t245 = zext<?>(v7461)
  t246 = (v7453 << 0x16)
  t247 = (v7375 | v7469)
  t248 = (v7483 >> 0x2c)
  t249 = zext<?>(v7501)
  t250 = concat(0x0, (((~(v7519) & ~(v7523)) == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, ((v7678 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v7682)
  t253 = zext<?>(v7690)
  t254 = zext<?>(v7698)
  t255 = (v7707 & v7476)
  t256 = (v7699 << 0x2c)
  t257 = (v7709 | v7716)
  t258 = (v7356 - v7723)
  t259 = (v7742 - v7723)
  t260 = (v7723 + v7738)
  t261 = (v7744 - v7738)
  t262 = (v7814 + v4640)
  t263 = (v7830 + v5138)
  t264 = (v7822 * v7840)
  t265 = (v7804 - v7842)
  t266 = (v7832 + v7846)
  t267 = (v7878 + v7876)
  t268 = (v7842 + v7795)
  t269 = (v7904 + v7896)
  t270 = (v7943 + v4658)
  t271 = (v7986 * v7840)
  t272 = (v7980 - v7988)
  t273 = (v8000 + v7992)
  t274 = (v8022 + v8014)
  t275 = (v7984 + v8036)
  t276 = (v8066 + v8064)
  t277 = (v8080 + v7988)
  t278 = (v8128 + v8120)
  t279 = (v8130 + v7527)
  t280 = (v8360 * v8358)
  t281 = (v8366 >> 0x20)
  t282 = (v8375 >> 0x3c)
  t283 = (v8368 >> (zext<64>(extract<7:0>(v8377)) & 0x3f))
  t284 = (v8384 ^ v8362)
  t285 = (v8391 * v8358)
  t286 = (v8398 ^ v8178)
  t287 = zext<?>(v8456)
  t288 = concat(extract<63:8>(v8457), (extract<7:0>(v8456) ^ 0x8d))
  t289 = (v8477 * v8402)
  t290 = (v8483 ^ v8479)
  t291 = (((v8511 | v8515) == 1) ? v8354 : v8501)
  t292 = (((~(v8521) & ~(v8525)) == 1) ? v8485 : v8517)
  t293 = (v8529 * v8402)
  t294 = (v8535 ^ v8178)
  t295 = (v8537 ^ v8531)
  t296 = (v8551 * v8402)
  t297 = (v8557 - v8553)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2247)
  t355 = extract<55:48>(v2247)
  t356 = extract<47:40>(v2247)
  t357 = extract<39:32>(v2247)
  t358 = extract<31:24>(v2247)
  t359 = extract<23:16>(v2247)
  t360 = extract<15:8>(v2247)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2792)
  t383 = extract<55:48>(v2792)
  t384 = extract<47:40>(v2792)
  t385 = extract<39:32>(v2792)
  t386 = extract<31:24>(v2792)
  t387 = extract<23:16>(v2792)
  t388 = extract<15:8>(v2792)
  t389 = extract<63:56>(v2927)
  t390 = extract<55:48>(v2927)
  t391 = extract<47:40>(v2927)
  t392 = extract<39:32>(v2927)
  t393 = extract<31:24>(v2927)
  t394 = extract<23:16>(v2927)
  t395 = extract<15:8>(v2927)
  t396 = extract<63:56>(v2985)
  t397 = extract<55:48>(v2985)
  t398 = extract<47:40>(v2985)
  t399 = extract<39:32>(v2985)
  t400 = extract<31:24>(v2985)
  t401 = extract<23:16>(v2985)
  t402 = extract<15:8>(v2985)
  t403 = extract<63:56>(v3004)
  t404 = extract<55:48>(v3004)
  t405 = extract<47:40>(v3004)
  t406 = extract<39:32>(v3004)
  t407 = extract<31:24>(v3004)
  t408 = extract<23:16>(v3004)
  t409 = extract<15:8>(v3004)
  t410 = extract<63:56>(v3027)
  t411 = extract<55:48>(v3027)
  t412 = extract<47:40>(v3027)
  t413 = extract<39:32>(v3027)
  t414 = extract<31:24>(v3027)
  t415 = extract<23:16>(v3027)
  t416 = extract<15:8>(v3027)
  t417 = extract<63:56>(v3528)
  t418 = extract<55:48>(v3528)
  t419 = extract<47:40>(v3528)
  t420 = extract<39:32>(v3528)
  t421 = extract<31:24>(v3528)
  t422 = extract<23:16>(v3528)
  t423 = extract<15:8>(v3528)
  t424 = extract<63:56>(v3884)
  t425 = extract<55:48>(v3884)
  t426 = extract<47:40>(v3884)
  t427 = extract<39:32>(v3884)
  t428 = extract<31:24>(v3884)
  t429 = extract<23:16>(v3884)
  t430 = extract<15:8>(v3884)
  t431 = extract<63:56>(v3905)
  t432 = extract<55:48>(v3905)
  t433 = extract<47:40>(v3905)
  t434 = extract<39:32>(v3905)
  t435 = extract<31:24>(v3905)
  t436 = extract<23:16>(v3905)
  t437 = extract<15:8>(v3905)
  t438 = extract<63:56>(v3926)
  t439 = extract<55:48>(v3926)
  t440 = extract<47:40>(v3926)
  t441 = extract<39:32>(v3926)
  t442 = extract<31:24>(v3926)
  t443 = extract<23:16>(v3926)
  t444 = extract<15:8>(v3926)
  t445 = extract<63:56>(v3995)
  t446 = extract<55:48>(v3995)
  t447 = extract<47:40>(v3995)
  t448 = extract<39:32>(v3995)
  t449 = extract<31:24>(v3995)
  t450 = extract<23:16>(v3995)
  t451 = extract<15:8>(v3995)
  t452 = extract<63:56>(v4021)
  t453 = extract<55:48>(v4021)
  t454 = extract<47:40>(v4021)
  t455 = extract<39:32>(v4021)
  t456 = extract<31:24>(v4021)
  t457 = extract<23:16>(v4021)
  t458 = extract<15:8>(v4021)
  t459 = extract<63:56>(v4034)
  t460 = extract<55:48>(v4034)
  t461 = extract<47:40>(v4034)
  t462 = extract<39:32>(v4034)
  t463 = extract<31:24>(v4034)
  t464 = extract<23:16>(v4034)
  t465 = extract<15:8>(v4034)
  t466 = extract<63:56>(v4060)
  t467 = extract<55:48>(v4060)
  t468 = extract<47:40>(v4060)
  t469 = extract<39:32>(v4060)
  t470 = extract<31:24>(v4060)
  t471 = extract<23:16>(v4060)
  t472 = extract<15:8>(v4060)
  t473 = extract<63:56>(v4086)
  t474 = extract<55:48>(v4086)
  t475 = extract<47:40>(v4086)
  t476 = extract<39:32>(v4086)
  t477 = extract<31:24>(v4086)
  t478 = extract<23:16>(v4086)
  t479 = extract<15:8>(v4086)
  t480 = (v4214 - v4221)
  t481 = (extract<31:0>(v4238) & extract<31:0>(v4146))
  t482 = (extract<31:0>(v4566) & 0x1)
  t483 = extract<63:56>(v4569)
  t484 = extract<55:48>(v4569)
  t485 = extract<47:40>(v4569)
  t486 = extract<39:32>(v4569)
  t487 = extract<31:24>(v4568)
  t488 = extract<23:16>(v4568)
  t489 = extract<15:8>(v4568)
  t490 = extract<63:56>(v4640)
  t491 = extract<55:48>(v4640)
  t492 = extract<47:40>(v4640)
  t493 = extract<39:32>(v4640)
  t494 = extract<31:24>(v4640)
  t495 = extract<23:16>(v4640)
  t496 = extract<15:8>(v4640)
  t497 = extract<63:56>(v4658)
  t498 = extract<55:48>(v4658)
  t499 = extract<47:40>(v4658)
  t500 = extract<39:32>(v4658)
  t501 = extract<31:24>(v4658)
  t502 = extract<23:16>(v4658)
  t503 = extract<15:8>(v4658)
  t504 = extract<63:56>(v4958)
  t505 = extract<55:48>(v4958)
  t506 = extract<47:40>(v4958)
  t507 = extract<39:32>(v4958)
  t508 = extract<31:24>(v4958)
  t509 = extract<23:16>(v4958)
  t510 = extract<15:8>(v4958)
  t511 = extract<63:56>(v5094)
  t512 = extract<55:48>(v5094)
  t513 = extract<47:40>(v5094)
  t514 = extract<39:32>(v5094)
  t515 = extract<31:24>(v5094)
  t516 = extract<23:16>(v5094)
  t517 = extract<15:8>(v5094)
  t518 = extract<63:56>(v5138)
  t519 = extract<55:48>(v5138)
  t520 = extract<47:40>(v5138)
  t521 = extract<39:32>(v5138)
  t522 = extract<31:24>(v5138)
  t523 = extract<23:16>(v5138)
  t524 = extract<15:8>(v5138)
  t525 = extract<63:56>(v5981)
  t526 = extract<55:48>(v5981)
  t527 = extract<47:40>(v5981)
  t528 = extract<39:32>(v5981)
  t529 = extract<31:24>(v5981)
  t530 = extract<23:16>(v5981)
  t531 = extract<15:8>(v5981)
  t532 = extract<63:56>(v6101)
  t533 = extract<55:48>(v6101)
  t534 = extract<47:40>(v6101)
  t535 = extract<39:32>(v6101)
  t536 = extract<31:24>(v6101)
  t537 = extract<23:16>(v6101)
  t538 = extract<15:8>(v6101)
  t539 = extract<63:56>(v6162)
  t540 = extract<55:48>(v6162)
  t541 = extract<47:40>(v6162)
  t542 = extract<39:32>(v6162)
  t543 = extract<31:24>(v6162)
  t544 = extract<23:16>(v6162)
  t545 = extract<15:8>(v6162)
  t546 = (extract<31:0>(v6376) & 0x5c360d3e)
  t547 = (v6439 - v6432)
  t548 = ((0x2e1b069f + extract<31:0>(v6448)) + zext<?>(v6464))
  t549 = (v6439 - v6479)
  t550 = (v6470 - (v6392 + zext<?>(v6488)))
  t551 = extract<63:56>(v6548)
  t552 = extract<55:48>(v6548)
  t553 = extract<47:40>(v6548)
  t554 = extract<39:32>(v6548)
  t555 = extract<31:24>(v6548)
  t556 = extract<23:16>(v6548)
  t557 = extract<15:8>(v6548)
  t558 = (v6733 - v6769)
  t559 = (extract<31:0>(v6793) + zext<?>(v6843))
  t560 = (v6858 - 0x10)
  t561 = ((v6849 + extract<31:0>(v6824)) + zext<?>(v6867))
  t562 = ((v6873 + 0xffffffff) + 0x1)
  t563 = extract<63:56>(v7005)
  t564 = extract<55:48>(v7005)
  t565 = extract<47:40>(v7005)
  t566 = extract<39:32>(v7005)
  t567 = extract<31:24>(v7005)
  t568 = extract<23:16>(v7005)
  t569 = extract<15:8>(v7005)
  t570 = extract<63:56>(v7088)
  t571 = extract<55:48>(v7088)
  t572 = extract<47:40>(v7088)
  t573 = extract<39:32>(v7088)
  t574 = extract<31:24>(v7088)
  t575 = extract<23:16>(v7088)
  t576 = extract<15:8>(v7088)
  t577 = extract<63:56>(v7135)
  t578 = extract<55:48>(v7135)
  t579 = extract<47:40>(v7135)
  t580 = extract<39:32>(v7135)
  t581 = extract<31:24>(v7135)
  t582 = extract<23:16>(v7135)
  t583 = extract<15:8>(v7135)
  t584 = extract<63:56>(v7200)
  t585 = extract<55:48>(v7200)
  t586 = extract<47:40>(v7200)
  t587 = extract<39:32>(v7200)
  t588 = extract<31:24>(v7200)
  t589 = extract<23:16>(v7200)
  t590 = extract<15:8>(v7200)
  t591 = extract<31:0>(v7356)
  t592 = (v7358 & 0x3fffff)
  t593 = extract<31:0>(v7003)
  t594 = (v7371 & 0x3fffff)
  t595 = extract<31:0>(v7384)
  t596 = (v7391 & 0x3fffff)
  t597 = (v7361 - v7374)
  t598 = extract<31:0>(v7424)
  t599 = (extract<31:0>(v7384) + v7443)
  t600 = (0x3fffff & v7452)
  t601 = extract<31:0>(v7485)
  t602 = (v7394 - v7461)
  t603 = extract<63:56>(v7527)
  t604 = extract<55:48>(v7527)
  t605 = extract<47:40>(v7527)
  t606 = extract<39:32>(v7527)
  t607 = extract<31:24>(v7527)
  t608 = extract<23:16>(v7527)
  t609 = extract<15:8>(v7527)
  t610 = extract<63:56>(v7540)
  t611 = extract<55:48>(v7540)
  t612 = extract<47:40>(v7540)
  t613 = extract<39:32>(v7540)
  t614 = extract<31:24>(v7540)
  t615 = extract<23:16>(v7540)
  t616 = extract<15:8>(v7540)
  t617 = extract<63:56>(v7553)
  t618 = extract<55:48>(v7553)
  t619 = extract<47:40>(v7553)
  t620 = extract<39:32>(v7553)
  t621 = extract<31:24>(v7553)
  t622 = extract<23:16>(v7553)
  t623 = extract<15:8>(v7553)
  t624 = extract<63:56>(v6706)
  t625 = extract<55:48>(v6706)
  t626 = extract<47:40>(v6706)
  t627 = extract<39:32>(v6706)
  t628 = extract<31:24>(v6706)
  t629 = extract<23:16>(v6706)
  t630 = extract<15:8>(v6706)
  t631 = extract<63:56>(v7064)
  t632 = extract<55:48>(v7064)
  t633 = extract<47:40>(v7064)
  t634 = extract<39:32>(v7064)
  t635 = extract<31:24>(v7064)
  t636 = extract<23:16>(v7064)
  t637 = extract<15:8>(v7064)
  t638 = extract<63:56>(v7588)
  t639 = extract<55:48>(v7588)
  t640 = extract<47:40>(v7588)
  t641 = extract<39:32>(v7588)
  t642 = extract<31:24>(v7588)
  t643 = extract<23:16>(v7588)
  t644 = extract<15:8>(v7588)
  t645 = extract<63:56>(v7601)
  t646 = extract<55:48>(v7601)
  t647 = extract<47:40>(v7601)
  t648 = extract<39:32>(v7601)
  t649 = extract<31:24>(v7601)
  t650 = extract<23:16>(v7601)
  t651 = extract<15:8>(v7601)
  t652 = extract<63:56>(v7614)
  t653 = extract<55:48>(v7614)
  t654 = extract<47:40>(v7614)
  t655 = extract<39:32>(v7614)
  t656 = extract<31:24>(v7614)
  t657 = extract<23:16>(v7614)
  t658 = extract<15:8>(v7614)
  t659 = extract<63:56>(v7285)
  t660 = extract<55:48>(v7285)
  t661 = extract<47:40>(v7285)
  t662 = extract<39:32>(v7285)
  t663 = extract<31:24>(v7285)
  t664 = extract<23:16>(v7285)
  t665 = extract<15:8>(v7285)
  t666 = (v7443 & 0x3fffff)
  t667 = (extract<31:0>(v7680) & extract<31:0>(v7424))
  t668 = (v7682 | extract<31:0>(v7651))
  t669 = (v7690 + v7501)
  t670 = extract<63:56>(v7774)
  t671 = extract<55:48>(v7774)
  t672 = extract<47:40>(v7774)
  t673 = extract<39:32>(v7774)
  t674 = extract<31:24>(v7774)
  t675 = extract<23:16>(v7774)
  t676 = extract<15:8>(v7774)
  t677 = extract<63:56>(v7920)
  t678 = extract<55:48>(v7920)
  t679 = extract<47:40>(v7920)
  t680 = extract<39:32>(v7920)
  t681 = extract<31:24>(v7920)
  t682 = extract<23:16>(v7920)
  t683 = extract<15:8>(v7920)
  t684 = extract<63:56>(v7951)
  t685 = extract<55:48>(v7951)
  t686 = extract<47:40>(v7951)
  t687 = extract<39:32>(v7951)
  t688 = extract<31:24>(v7951)
  t689 = extract<23:16>(v7951)
  t690 = extract<15:8>(v7951)
  t691 = extract<63:56>(v8194)
  t692 = extract<55:48>(v8194)
  t693 = extract<47:40>(v8194)
  t694 = extract<39:32>(v8194)
  t695 = extract<31:24>(v8194)
  t696 = extract<23:16>(v8194)
  t697 = extract<15:8>(v8194)
  t698 = extract<63:56>(v8198)
  t699 = extract<55:48>(v8198)
  t700 = extract<47:40>(v8198)
  t701 = extract<39:32>(v8198)
  t702 = extract<31:24>(v8198)
  t703 = extract<23:16>(v8198)
  t704 = extract<15:8>(v8198)
  t705 = extract<63:56>(v8218)
  t706 = extract<55:48>(v8218)
  t707 = extract<47:40>(v8218)
  t708 = extract<39:32>(v8218)
  t709 = extract<31:24>(v8218)
  t710 = extract<23:16>(v8218)
  t711 = extract<15:8>(v8218)
  t712 = extract<63:56>(v8214)
  t713 = extract<55:48>(v8214)
  t714 = extract<47:40>(v8214)
  t715 = extract<39:32>(v8214)
  t716 = extract<31:24>(v8214)
  t717 = extract<23:16>(v8214)
  t718 = extract<15:8>(v8214)
  t719 = extract<63:56>(v8172)
  t720 = extract<55:48>(v8172)
  t721 = extract<47:40>(v8172)
  t722 = extract<39:32>(v8172)
  t723 = extract<31:24>(v8172)
  t724 = extract<23:16>(v8172)
  t725 = extract<15:8>(v8172)
  t726 = extract<63:56>(v8228)
  t727 = extract<55:48>(v8228)
  t728 = extract<47:40>(v8228)
  t729 = extract<39:32>(v8228)
  t730 = extract<31:24>(v8228)
  t731 = extract<23:16>(v8228)
  t732 = extract<15:8>(v8228)
  t733 = extract<63:56>(v8206)
  t734 = extract<55:48>(v8206)
  t735 = extract<47:40>(v8206)
  t736 = extract<39:32>(v8206)
  t737 = extract<31:24>(v8206)
  t738 = extract<23:16>(v8206)
  t739 = extract<15:8>(v8206)
  t740 = (extract<31:0>(v8402) * 0x72)
  t741 = -(v8354)
  t742 = -(v8494)
  t743 = extract<7:0>(v8553)
  t744 = (0x2 * extract<7:0>(v8553))
  t745 = (0x3 * extract<7:0>(v8553))
  t746 = (0x4 * extract<7:0>(v8553))
  t747 = (0x5 * extract<7:0>(v8553))
  t748 = (0x6 * extract<7:0>(v8553))
  t749 = (0x7 * extract<7:0>(v8553))
  t750 = (0x8 * extract<7:0>(v8553))
  t751 = (0x9 * extract<7:0>(v8553))
  t752 = (0xa * extract<7:0>(v8553))
  t753 = (0xb * extract<7:0>(v8553))
  t754 = (0xc * extract<7:0>(v8553))
  t755 = (0xd * extract<7:0>(v8553))
  t756 = (0xe * extract<7:0>(v8553))
  t757 = (0xf * extract<7:0>(v8553))
  t758 = (0x10 * extract<7:0>(v8553))
  t759 = (0x11 * extract<7:0>(v8553))
  t760 = (0x12 * extract<7:0>(v8553))
  t761 = (0x13 * extract<7:0>(v8553))
  t762 = (0x14 * extract<7:0>(v8553))
  t763 = (0x15 * extract<7:0>(v8553))
  t764 = (0x16 * extract<7:0>(v8553))
  t765 = (0x17 * extract<7:0>(v8553))
  t766 = (0x18 * extract<7:0>(v8553))
  t767 = (0x19 * extract<7:0>(v8553))
  t768 = (0x1a * extract<7:0>(v8553))
  t769 = (0x1b * extract<7:0>(v8553))
  t770 = (0x1c * extract<7:0>(v8553))
  t771 = (0x1d * extract<7:0>(v8553))
  t772 = (0x1e * extract<7:0>(v8553))
  t773 = (0x1f * extract<7:0>(v8553))
  t774 = (0x20 * extract<7:0>(v8553))
  t775 = (0x21 * extract<7:0>(v8553))
  t776 = (0x22 * extract<7:0>(v8553))
  t777 = (0x23 * extract<7:0>(v8553))
  t778 = (0x24 * extract<7:0>(v8553))
  t779 = (0x25 * extract<7:0>(v8553))
  t780 = (0x26 * extract<7:0>(v8553))
  t781 = (0x27 * extract<7:0>(v8553))
  t782 = (0x28 * extract<7:0>(v8553))
  t783 = (0x29 * extract<7:0>(v8553))
  t784 = (0x2a * extract<7:0>(v8553))
  t785 = (0x2b * extract<7:0>(v8553))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813c3c39: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814f921c: mov rbp, rsp
    rbp = v2770;

    // 0x1814f9226: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1814f922f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1814f923e: mov rcx, r8
    rcx = v2807;

    // 0x1814f9241: sub rcx, rax
    rcx = t1;

    // 0x1814f9244: mov rdi, rcx
    rdi = v2811;

    // 0x1814f926a: mov r9, rax
    r9 = v2852;

    // 0x1814f9283: mov rsi, rax
    rsi = v2884;

    // 0x1814f929c: mov rcx, rax
    rcx = v2905;

    // 0x1814f929f: or rcx, r9
    rcx = v2918;

    // 0x1814f92a2: imul rdi, rcx
    rdi = v2819;

    // 0x1814f92d2: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1814f92da: add rax, rdx
    rax = t2;

    // 0x1814f92e4: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x1814f92ec: mov rdx, r8
    rdx = v2807;

    // 0x1814f92ef: sub rdx, r14
    rdx = t3;

    // 0x1814f92f6: imul rdx, rcx
    rdx = v3008;

    // 0x1814f9312: sub r14, r8
    r14 = t4;

    // 0x1814f9322: add rdi, r14
    rdi = t5;

    // 0x1814f932f: add r9, rdi
    r9 = t6;

    // 0x1814f9332: imul r9, r11
    r9 = v3088;

    // 0x1814f9347: add rdi, r14
    rdi = t7;

    // 0x1814f934a: sub rdi, r9
    rdi = t8;

    // 0x1814f9357: add rbx, rdi
    rbx = t9;

    // 0x1814f9362: add rbx, r9
    rbx = v3096;

    // 0x1814f9372: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1814f937a: mov rdi, r12
    rdi = v2673;

    // 0x1814f9384: mov r12, rax
    r12 = v3178;

    // 0x1814f938a: mov r9, r8
    r9 = v2807;

    // 0x1814f9390: mov r8, r9
    r8 = v3205;

    // 0x1814f93a3: imul r15, rcx
    r15 = v3225;

    // 0x1814f93be: mov r15, r9
    r15 = v3205;

    // 0x1814f93d1: imul r13, rcx
    r13 = v3285;

    // 0x1814f93ef: imul r14, r11
    r14 = v3061;

    // 0x1814f93f3: sub r12, r14
    r12 = t10;

    // 0x1814f9400: add r15, r12
    r15 = t11;

    // 0x1814f9407: add r15, r14
    r15 = v3341;

    // 0x1814f9417: mov r14, r9
    r14 = v3205;

    // 0x1814f942a: imul r12, rcx
    r12 = v3396;

    // 0x1814f942e: mov rsi, rax
    rsi = v3178;

    // 0x1814f945b: imul r14, rcx
    r14 = v3456;

    // 0x1814f9480: mov r11, r10
    r11 = v2805;

    // 0x1814f9487: mov rdi, qword ptr [rdi + 0x78]
    rdi = v2048;

    // 0x1814f9495: mov r13, rdi
    r13 = v3528;

    // 0x1814f9498: xor r13, r12
    r13 = t12;

    // 0x1814f949b: imul r13, r12
    r13 = t13;

    // 0x1814f949f: mov rcx, r13
    rcx = v3541;

    // 0x1814f94a2: shr rcx, 0x3c
    rcx = t14;

    // 0x1814f94a6: mov r9, r13
    r9 = v3541;

    // 0x1814f94a9: shr r9, 0x20
    r9 = t15;

    // 0x1814f94ad: shr r9, cl
    r9 = t16;

    // 0x1814f94c4: xor r9, r13
    r9 = t17;

    // 0x1814f94c7: imul r9, r12
    r9 = t18;

    // 0x1814f94d5: mov r12, rdi
    r12 = v3528;

    // 0x1814f94d8: xor r12, r14
    r12 = t19;

    // 0x1814f94db: imul r12, r14
    r12 = t20;

    // 0x1814f94df: mov rcx, r12
    rcx = v3613;

    // 0x1814f94e2: shr rcx, 0x3c
    rcx = t21;

    // 0x1814f94e6: mov r13, r12
    r13 = v3613;

    // 0x1814f94e9: shr r13, 0x20
    r13 = t22;

    // 0x1814f94ed: shr r13, cl
    r13 = t23;

    // 0x1814f94f0: xor r13, r12
    r13 = t24;

    // 0x1814f94f3: imul r13, r14
    r13 = t25;

    // 0x1814f94f7: xor r9, r13
    r9 = t26;

    // 0x1814f9504: add r14, r9
    r14 = t27;

    // 0x1814f9511: mov rax, rdi
    rax = v3528;

    // 0x1814f9514: xor rax, r12
    rax = t28;

    // 0x1814f9517: imul rax, r12
    rax = t29;

    // 0x1814f951b: mov rcx, rax
    rcx = v3681;

    // 0x1814f951e: shr rcx, 0x3c
    rcx = t30;

    // 0x1814f9522: mov r9, rax
    r9 = v3681;

    // 0x1814f9525: shr r9, 0x20
    r9 = t31;

    // 0x1814f9529: shr r9, cl
    r9 = t32;

    // 0x1814f952c: xor r9, rax
    r9 = t33;

    // 0x1814f952f: imul r9, r12
    r9 = t34;

    // 0x1814f9533: xor r9, r13
    r9 = t35;

    // 0x1814f9540: mov rax, rdi
    rax = v3528;

    // 0x1814f954a: xor rax, r8
    rax = t36;

    // 0x1814f954d: imul rax, r8
    rax = t37;

    // 0x1814f9551: mov rcx, rax
    rcx = v3750;

    // 0x1814f9554: shr rcx, 0x3c
    rcx = t38;

    // 0x1814f9558: mov r12, rax
    r12 = v3750;

    // 0x1814f955b: shr r12, 0x20
    r12 = t39;

    // 0x1814f955f: shr r12, cl
    r12 = t40;

    // 0x1814f956c: xor rdx, r9
    rdx = t41;

    // 0x1814f956f: xor r12, rax
    r12 = t42;

    // 0x1814f9572: imul r12, r8
    r12 = t43;

    // 0x1814f9576: xor r12, r13
    r12 = t44;

    // 0x1814f9583: xor rax, r12
    rax = t45;

    // 0x1814f9586: lea r10, [rbx + rbp]
    r10 = t46;

    // 0x1814f958a: add r10, -0xd0
    r10 = t47;

    // 0x1814f9591: neg rbx
    rbx = t48;

    // 0x1814f9594: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2852;

    // 0x1814f95c8: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2673;

    // 0x1814f95cf: mov rsi, qword ptr [r11 + 0xf0]
    rsi = v2247;

    // 0x1814f95dd: add r8, rsi
    r8 = t49;

    // 0x1814f95e0: add r8, r12
    r8 = t50;

    // 0x1814f95e7: lea rsi, [r15 + rbp]
    rsi = t51;

    // 0x1814f95eb: add rsi, -0xd0
    rsi = t52;

    // 0x1814f95f6: neg r15
    r15 = t53;

    // 0x1814f9607: or rax, rdx
    rax = t54;

    // 0x1814f960a: mov r12, qword ptr [r11]
    r12 = v2710;

    // 0x1814f9614: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x1814f961f: mov rax, qword ptr [r11 + 0x50]
    rax = v2234;

    // 0x1814f962a: mov rax, qword ptr [r11 + 0x80]
    rax = v2049;

    // 0x1814f9638: mov rax, qword ptr [r11 + 0xb8]
    rax = v2054;

    // 0x1814f9654: mov rax, qword ptr [r11 + 0x120]
    rax = v2058;

    // 0x1814f9662: mov rax, qword ptr [r11 + 0x170]
    rax = v2411;

    // 0x1814f9670: mov rax, qword ptr [r11 + 0x178]
    rax = v2057;

    // 0x1814f967e: mov r15, qword ptr [rbp - 0x30]
    r15 = v2792;

    // 0x1814f9682: mov rax, qword ptr [rbp - 0x70]
    rax = v2927;

    // 0x1814f968e: mov rax, qword ptr [rbp - 0x78]
    rax = v3004;

    // 0x1814f9692: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3027;

    // 0x1814f96a9: sete r8b
    r8 = t55;

    // 0x1814f96b7: mov rdx, rdi
    rdx = v3528;

    // 0x1814f96ba: xor rdx, rax
    rdx = t56;

    // 0x1814f96bd: imul rdx, rax
    rdx = t57;

    // 0x1814f96c1: mov rcx, rdx
    rcx = v4159;

    // 0x1814f96c4: shr rcx, 0x3c
    rcx = t58;

    // 0x1814f96c8: mov rsi, rdx
    rsi = v4159;

    // 0x1814f96cb: shr rsi, 0x20
    rsi = t59;

    // 0x1814f96cf: shr rsi, cl
    rsi = t60;

    // 0x1814f96dc: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3245;

    // 0x1814f96e4: xor rsi, rdx
    rsi = t61;

    // 0x1814f96e7: imul rsi, rax
    rsi = t62;

    // 0x1814f96eb: xor rsi, r13
    rsi = t63;

    // 0x1814f96fe: sete r11b
    r11 = t64;

    // 0x1814f970c: mov rdi, r15
    rdi = v4099;

    // 0x1814f970f: xor rdi, rsi
    rdi = t65;

    // 0x1814f9712: imul rdi, rsi
    rdi = t66;

    // 0x1814f9716: mov rcx, rdi
    rcx = v4251;

    // 0x1814f9719: shr rcx, 0x3c
    rcx = t67;

    // 0x1814f971d: mov rax, rdi
    rax = v4251;

    // 0x1814f9720: shr rax, 0x20
    rax = t68;

    // 0x1814f9724: shr rax, cl
    rax = t69;

    // 0x1814f9727: and r11d, r8d
    r11 = t70;

    // 0x1814f972a: imul r11, r14
    r11 = t71;

    // 0x1814f972e: xor rax, rdi
    rax = t72;

    // 0x1814f9731: imul rax, rsi
    rax = t73;

    // 0x1814f973f: mov r9, r15
    r9 = v4099;

    // 0x1814f9742: xor r9, rsi
    r9 = t74;

    // 0x1814f9745: imul r9, rsi
    r9 = t75;

    // 0x1814f9749: mov rcx, r9
    rcx = v4314;

    // 0x1814f974c: shr rcx, 0x3c
    rcx = t76;

    // 0x1814f9750: mov rdi, r9
    rdi = v4314;

    // 0x1814f9753: shr rdi, 0x20
    rdi = t77;

    // 0x1814f9757: shr rdi, cl
    rdi = t78;

    // 0x1814f975a: xor rdi, r9
    rdi = t79;

    // 0x1814f975d: imul rdi, rsi
    rdi = t80;

    // 0x1814f9761: xor rdi, rax
    rdi = t81;

    // 0x1814f976e: mov r9, r15
    r9 = v4099;

    // 0x1814f9771: xor r9, rsi
    r9 = t82;

    // 0x1814f9774: imul r9, rsi
    r9 = t83;

    // 0x1814f9778: mov rcx, r9
    rcx = v4372;

    // 0x1814f977b: shr rcx, 0x3c
    rcx = t84;

    // 0x1814f977f: mov r10, r9
    r10 = v4372;

    // 0x1814f9782: shr r10, 0x20
    r10 = t85;

    // 0x1814f9786: shr r10, cl
    r10 = t86;

    // 0x1814f9793: xor rcx, rdi
    rcx = t87;

    // 0x1814f9796: xor r10, r9
    r10 = t88;

    // 0x1814f9799: imul r10, rsi
    r10 = t89;

    // 0x1814f979d: xor r10, rax
    r10 = t90;

    // 0x1814f97aa: xor rdi, r10
    rdi = t91;

    // 0x1814f97ad: or rdi, rcx
    rdi = t92;

    // 0x1814f97ba: mov r9, r15
    r9 = v4099;

    // 0x1814f97bd: xor r9, rsi
    r9 = t93;

    // 0x1814f97c0: imul r9, rsi
    r9 = t94;

    // 0x1814f97c4: mov rcx, r9
    rcx = v4455;

    // 0x1814f97c7: shr rcx, 0x3c
    rcx = t95;

    // 0x1814f97cb: mov r10, r9
    r10 = v4455;

    // 0x1814f97ce: shr r10, 0x20
    r10 = t96;

    // 0x1814f97d2: shr r10, cl
    r10 = t97;

    // 0x1814f97d5: xor r10, r9
    r10 = t98;

    // 0x1814f97d8: imul r10, rsi
    r10 = t99;

    // 0x1814f97dc: xor r10, rax
    r10 = t100;

    // 0x1814f97e9: xor rcx, r10
    rcx = t101;

    // 0x1814f97ec: mov r10, qword ptr [rbp - 0x20]
    r10 = v2805;

    // 0x1814f97f3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3059;

    // 0x1814f9807: sub rbx, r11
    rbx = t102;

    // 0x1814f980a: add rbx, 0x122fc
    rbx = t103;

    // 0x1814f9811: imul rbx, rdx
    rbx = v4545;

    // 0x1814f9815: or rcx, rdi
    rcx = t104;

    // 0x1814f981d: sete cl
    rcx = t105;

    // 0x1814f9820: and ecx, esi
    rcx = t106;

    // 0x1814f9822: mov rdx, rcx
    rdx = v4569;

    // 0x1814f9836: mov rdi, r15
    rdi = v4099;

    // 0x1814f9839: xor rdi, rsi
    rdi = t107;

    // 0x1814f983c: imul rdi, rsi
    rdi = t108;

    // 0x1814f9840: mov rcx, rdi
    rcx = v4600;

    // 0x1814f9843: shr rcx, 0x3c
    rcx = t109;

    // 0x1814f9847: mov r8, rdi
    r8 = v4600;

    // 0x1814f984a: shr r8, 0x20
    r8 = t110;

    // 0x1814f984e: shr r8, cl
    r8 = t111;

    // 0x1814f9851: xor r8, rdi
    r8 = t112;

    // 0x1814f9854: imul r8, rsi
    r8 = t113;

    // 0x1814f9858: xor r8, rax
    r8 = t114;

    // 0x1814f9862: lea rax, [r11 + r12]
    rax = t115;

    // 0x1814f986a: add r11, rbx
    r11 = t116;

    // 0x1814f986d: mov rax, r8
    rax = v4640;

    // 0x1814f9870: sub rax, r11
    rax = t117;

    // 0x1814f987d: add r13, rax
    r13 = t118;

    // 0x1814f988a: mov r9, r15
    r9 = v4099;

    // 0x1814f988d: xor r9, rdi
    r9 = t119;

    // 0x1814f9890: imul r9, rdi
    r9 = t120;

    // 0x1814f9894: mov rcx, r9
    rcx = v4710;

    // 0x1814f9897: shr rcx, 0x3c
    rcx = t121;

    // 0x1814f989b: mov rax, r9
    rax = v4710;

    // 0x1814f989e: shr rax, 0x20
    rax = t122;

    // 0x1814f98a2: shr rax, cl
    rax = t123;

    // 0x1814f98af: mov r14, r15
    r14 = v4099;

    // 0x1814f98b2: xor r14, rsi
    r14 = t124;

    // 0x1814f98b5: imul r14, rsi
    r14 = t125;

    // 0x1814f98b9: mov rcx, r14
    rcx = v4750;

    // 0x1814f98bc: shr rcx, 0x3c
    rcx = t126;

    // 0x1814f98c0: mov r12, r14
    r12 = v4750;

    // 0x1814f98c3: shr r12, 0x20
    r12 = t127;

    // 0x1814f98c7: shr r12, cl
    r12 = t128;

    // 0x1814f98ca: xor rax, r9
    rax = t129;

    // 0x1814f98cd: imul rax, rdi
    rax = t130;

    // 0x1814f98d1: xor r12, r14
    r12 = t131;

    // 0x1814f98d4: imul r12, rsi
    r12 = t132;

    // 0x1814f98d8: xor r12, rax
    r12 = t133;

    // 0x1814f98e5: xor rdi, r12
    rdi = t134;

    // 0x1814f98f2: mov r9, r15
    r9 = v4099;

    // 0x1814f98f5: xor r9, rsi
    r9 = t135;

    // 0x1814f98f8: imul r9, rsi
    r9 = t136;

    // 0x1814f98fc: mov rcx, r9
    rcx = v4828;

    // 0x1814f98ff: shr rcx, 0x3c
    rcx = t137;

    // 0x1814f9903: mov r14, r9
    r14 = v4828;

    // 0x1814f9906: shr r14, 0x20
    r14 = t138;

    // 0x1814f990a: shr r14, cl
    r14 = t139;

    // 0x1814f990d: xor r14, r9
    r14 = t140;

    // 0x1814f9910: imul r14, rsi
    r14 = t141;

    // 0x1814f9914: xor r14, rax
    r14 = t142;

    // 0x1814f9921: xor r9, r14
    r9 = t143;

    // 0x1814f992e: mov r14, r15
    r14 = v4099;

    // 0x1814f9931: xor r14, rsi
    r14 = t144;

    // 0x1814f9934: imul r14, rsi
    r14 = t145;

    // 0x1814f9938: mov rcx, r14
    rcx = v4895;

    // 0x1814f993b: shr rcx, 0x3c
    rcx = t146;

    // 0x1814f993f: mov r12, r14
    r12 = v4895;

    // 0x1814f9942: shr r12, 0x20
    r12 = t147;

    // 0x1814f9946: shr r12, cl
    r12 = t148;

    // 0x1814f9949: or r9, rdi
    r9 = t149;

    // 0x1814f994c: xor r12, r14
    r12 = t150;

    // 0x1814f994f: imul r12, rsi
    r12 = t151;

    // 0x1814f9953: xor r12, rax
    r12 = t152;

    // 0x1814f9960: xor rcx, r12
    rcx = t153;

    // 0x1814f9963: imul r13, rdx
    r13 = t154;

    // 0x1814f996e: mov rdx, r10
    rdx = v4511;

    // 0x1814f997e: mov r10, qword ptr [rbp - 0x48]
    r10 = v2886;

    // 0x1814f9988: add r11, r13
    r11 = t155;

    // 0x1814f9995: sub r13, r11
    r13 = t156;

    // 0x1814f99a6: or rcx, r9
    rcx = t157;

    // 0x1814f99a9: sete dl
    rdx = t158;

    // 0x1814f99ac: mov r8, rdx
    r8 = v5048;

    // 0x1814f99b9: mov rdi, r15
    rdi = v4099;

    // 0x1814f99bc: xor rdi, rsi
    rdi = t159;

    // 0x1814f99bf: imul rdi, rsi
    rdi = t160;

    // 0x1814f99c3: mov rcx, rdi
    rcx = v5063;

    // 0x1814f99c6: shr rcx, 0x3c
    rcx = t161;

    // 0x1814f99ca: mov r9, rdi
    r9 = v5063;

    // 0x1814f99cd: shr r9, 0x20
    r9 = t162;

    // 0x1814f99d1: shr r9, cl
    r9 = t163;

    // 0x1814f99de: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3905;

    // 0x1814f99e2: mov r14, qword ptr [rbp - 0x50]
    r14 = v3305;

    // 0x1814f99f1: xor r9, rdi
    r9 = t164;

    // 0x1814f99f4: imul r9, rsi
    r9 = t165;

    // 0x1814f99f8: xor r9, rax
    r9 = t166;

    // 0x1814f9a02: mov rax, r9
    rax = v5138;

    // 0x1814f9a05: sub rax, r11
    rax = t167;

    // 0x1814f9a08: sub rax, r13
    rax = v5158;

    // 0x1814f9a15: add rdi, rax
    rdi = t168;

    // 0x1814f9a24: add rax, r11
    rax = v4999;

    // 0x1814f9a31: sub r10, rax
    r10 = t169;

    // 0x1814f9a3e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4073;

    // 0x1814f9a45: mov rax, rdx
    rax = v5221;

    // 0x1814f9a48: xor rax, r9
    rax = v5219;

    // 0x1814f9a4f: mov rcx, rax
    rcx = v5232;

    // 0x1814f9a56: mov r8, rax
    r8 = v5232;

    // 0x1814f9a6d: mov r12, rdx
    r12 = v5221;

    // 0x1814f9a70: xor r12, r14
    r12 = v5268;

    // 0x1814f9a77: mov rcx, r12
    rcx = v5279;

    // 0x1814f9a7e: mov rax, r12
    rax = v5279;

    // 0x1814f9aa0: mov r14, rdx
    r14 = v5221;

    // 0x1814f9aa3: xor r14, r9
    r14 = v5330;

    // 0x1814f9aaa: mov rcx, r14
    rcx = v5341;

    // 0x1814f9ab1: mov r12, r14
    r12 = v5341;

    // 0x1814f9aec: mov r14, rdx
    r14 = v5221;

    // 0x1814f9aef: xor r14, r9
    r14 = v5413;

    // 0x1814f9af6: mov rcx, r14
    rcx = v5424;

    // 0x1814f9afd: mov r12, r14
    r12 = v5424;

    // 0x1814f9b1e: mov r15, qword ptr [rbp - 0x18]
    r15 = v2852;

    // 0x1814f9b47: mov r12, r9
    r12 = v5519;

    // 0x1814f9b4a: xor r12, r14
    r12 = v5521;

    // 0x1814f9b51: mov rcx, r12
    rcx = v5532;

    // 0x1814f9b58: mov rax, r12
    rax = v5532;

    // 0x1814f9b5f: shr rax, cl
    rax = v5547;

    // 0x1814f9b6c: mov r8, r9
    r8 = v5519;

    // 0x1814f9b6f: xor r8, rsi
    r8 = v5561;

    // 0x1814f9b76: mov rcx, r8
    rcx = v5572;

    // 0x1814f9b7d: mov rdx, r8
    rdx = v5572;

    // 0x1814f9baf: mov rsi, r9
    rsi = v5519;

    // 0x1814f9bb2: xor rsi, rax
    rsi = v5639;

    // 0x1814f9bb9: mov rcx, rsi
    rcx = v5650;

    // 0x1814f9bc0: mov r8, rsi
    r8 = v5650;

    // 0x1814f9beb: mov r8, r9
    r8 = v5519;

    // 0x1814f9bee: xor r8, rsi
    r8 = v5706;

    // 0x1814f9bf5: mov rcx, r8
    rcx = v5717;

    // 0x1814f9bfc: mov r12, r8
    r12 = v5717;

    // 0x1814f9c03: shr r12, cl
    r12 = v5732;

    // 0x1814f9c06: or rax, r14
    rax = v5632;

    // 0x1814f9c20: or rcx, rax
    rcx = v5746;

    // 0x1814f9c23: mov rax, qword ptr [rbp - 0x38]
    rax = v3926;

    // 0x1814f9c27: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3953;

    // 0x1814f9c45: mov r14, rax
    r14 = v5815;

    // 0x1814f9c52: mov rsi, r9
    rsi = v5519;

    // 0x1814f9c55: xor rsi, rax
    rsi = v5824;

    // 0x1814f9c5c: mov rcx, rsi
    rcx = v5835;

    // 0x1814f9c63: mov r8, rsi
    r8 = v5835;

    // 0x1814f9c77: sub r8, r11
    r8 = t170;

    // 0x1814f9c7a: sub r8, r13
    r8 = v5882;

    // 0x1814f9c7d: sub r8, rdi
    r8 = v5890;

    // 0x1814f9c80: sub r8, r10
    r8 = v5898;

    // 0x1814f9c8d: add rax, r8
    rax = t171;

    // 0x1814f9c90: add rbx, qword ptr [rbp - 0x60]
    rbx = t172;

    // 0x1814f9c94: add rbx, qword ptr [rbp - 0x88]
    rbx = t173;

    // 0x1814f9c9b: add rbx, qword ptr [rbp - 0x80]
    rbx = v5932;

    // 0x1814f9c9f: add rbx, r10
    rbx = v5940;

    // 0x1814f9cac: add rcx, rbx
    rcx = t174;

    // 0x1814f9cb7: add rcx, rax
    rcx = v5958;

    // 0x1814f9cd2: or rcx, qword ptr [rbp - 0x40]
    rcx = v2905;

    // 0x1814f9cd6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x1814f9cda: mov rax, qword ptr [rbp - 0x10]
    rax = v4120;

    // 0x1814f9cde: sub rdx, rax
    rdx = v6027;

    // 0x1814f9ce1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5109;

    // 0x1814f9ce5: or rsi, qword ptr [rbp - 0x48]
    rsi = v5491;

    // 0x1814f9ced: or rcx, rsi
    rcx = v6020;

    // 0x1814f9cf4: mov rsi, r14
    rsi = v5822;

    // 0x1814f9cf7: or rsi, rcx
    rsi = v6059;

    // 0x1814f9cfe: imul rdx, rsi
    rdx = v6031;

    // 0x1814f9d02: add rdx, rax
    rdx = v6097;

    // 0x1814f9d16: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x1814f9d2a: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4060;

    // 0x1814f9d31: xor rdi, r10
    rdi = t175;

    // 0x1814f9d34: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3995;

    // 0x1814f9d3b: sub rdi, r13
    rdi = t176;

    // 0x1814f9d3e: mov rax, qword ptr [rbp - 0xb8]
    rax = v4569;

    // 0x1814f9d45: or rax, qword ptr [rbp - 0x68]
    rax = t177;

    // 0x1814f9d4d: imul rdi, rax
    rdi = t178;

    // 0x1814f9d5e: add r13, rdi
    r13 = t179;

    // 0x1814f9d61: sub rdx, r13
    rdx = t180;

    // 0x1814f9d6e: mov r12, r9
    r12 = v5519;

    // 0x1814f9d71: xor r12, rbx
    r12 = v6209;

    // 0x1814f9d78: mov rcx, r12
    rcx = v6220;

    // 0x1814f9d7f: mov r14, r12
    r14 = v6220;

    // 0x1814f9d93: add rax, rdx
    rax = t181;

    // 0x1814f9da0: xor r9, rdx
    r9 = v6259;

    // 0x1814f9da7: mov rcx, r9
    rcx = v6268;

    // 0x1814f9dae: mov r8, r9
    r8 = v6268;

    // 0x1814f9de3: mov rcx, r9
    rcx = v6337;

    // 0x1814f9de6: and rcx, r10
    rcx = t182;

    // 0x1814f9de9: add rcx, rcx
    rcx = t183;

    // 0x1814f9dec: lea r12, [r9 + r10]
    r12 = t184;

    // 0x1814f9df0: mov rdx, r12
    rdx = v6362;

    // 0x1814f9df3: sub r12, rcx
    r12 = t185;

    // 0x1814f9df6: mov r11, r10
    r11 = v6141;

    // 0x1814f9df9: shr r11, 0x21
    r11 = t186;

    // 0x1814f9dfd: mov rcx, r9
    rcx = v6337;

    // 0x1814f9e04: and r11d, r9d
    r11 = t187;

    // 0x1814f9e07: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5017;

    // 0x1814f9e0f: add rdi, rax
    rdi = v6180;

    // 0x1814f9e12: neg rdi
    rdi = t188;

    // 0x1814f9e15: mov r15, qword ptr [rbp - 0x38]
    r15 = v6041;

    // 0x1814f9e27: mov rbx, r10
    rbx = v6141;

    // 0x1814f9e2a: and rbx, r9
    rbx = t189;

    // 0x1814f9e2d: and rdx, r9
    rdx = t190;

    // 0x1814f9e30: mov r14, r10
    r14 = v6141;

    // 0x1814f9e33: shr r14, 0x22
    r14 = t191;

    // 0x1814f9e3e: adc ecx, r14d
    rcx = t192;

    // 0x1814f9e41: and r12, r9
    r12 = t193;

    // 0x1814f9e47: sbb ecx, r11d
    rcx = t194;

    // 0x1814f9e4a: add rax, r13
    rax = v6193;

    // 0x1814f9e4d: add rax, rdi
    rax = v6503;

    // 0x1814f9e50: shl rcx, 0x22
    rcx = t195;

    // 0x1814f9e54: sub r12, rax
    r12 = t196;

    // 0x1814f9e57: add r12, rcx
    r12 = t197;

    // 0x1814f9e5a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5822;

    // 0x1814f9e62: add r12, rax
    r12 = v6511;

    // 0x1814f9e87: xor r9, r10
    r9 = t198;

    // 0x1814f9e97: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x1814f9e9b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3528;

    // 0x1814f9ea2: sub rcx, rdx
    rcx = t199;

    // 0x1814f9ea5: imul rcx, qword ptr [rbp - 0x10]
    rcx = t200;

    // 0x1814f9eaa: add rdx, rcx
    rdx = t201;

    // 0x1814f9ead: sub r9, rdx
    r9 = t202;

    // 0x1814f9eb4: add rcx, r9
    rcx = v6614;

    // 0x1814f9eb7: add r9, rdx
    r9 = v6618;

    // 0x1814f9eba: neg rcx
    rcx = t203;

    // 0x1814f9ec1: sub rax, r9
    rax = t204;

    // 0x1814f9ec4: sub rax, rcx
    rax = v6666;

    // 0x1814f9ec7: mov rdx, rcx
    rdx = v6662;

    // 0x1814f9ed4: add rcx, rax
    rcx = t205;

    // 0x1814f9ed7: add r9, rdx
    r9 = v6646;

    // 0x1814f9ede: add r9, rcx
    r9 = v6694;

    // 0x1814f9eeb: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4133;

    // 0x1814f9ef2: mov r8, r15
    r8 = v6716;

    // 0x1814f9ef8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4086;

    // 0x1814f9eff: lea rax, [r15 + rdx]
    rax = v6727;

    // 0x1814f9f03: mov r11, rax
    r11 = v6729;

    // 0x1814f9f06: and r11, r10
    r11 = t206;

    // 0x1814f9f09: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5791;

    // 0x1814f9f10: mov rdi, r13
    rdi = v6740;

    // 0x1814f9f19: sub rax, r13
    rax = v6729;

    // 0x1814f9f1c: mov rbx, rax
    rbx = v6759;

    // 0x1814f9f1f: and rbx, r10
    rbx = t207;

    // 0x1814f9f22: add rax, 0x10
    rax = t208;

    // 0x1814f9f26: mov r14, r15
    r14 = v6716;

    // 0x1814f9f2d: shr rdx, 0x29
    rdx = t209;

    // 0x1814f9f31: mov rsi, r13
    rsi = v6740;

    // 0x1814f9f3d: seta cl
    rcx = t210;

    // 0x1814f9f4a: mov r12, qword ptr [rbp - 0x138]
    r12 = v3418;

    // 0x1814f9f58: adc edx, r14d
    rdx = t211;

    // 0x1814f9f5b: and rax, r10
    rax = t212;

    // 0x1814f9f62: adc edx, ecx
    rdx = t213;

    // 0x1814f9f68: adc edx, -1
    rdx = t214;

    // 0x1814f9f6b: sub edx, esi
    rdx = t214;

    // 0x1814f9f6d: shl rdx, 0x29
    rdx = t215;

    // 0x1814f9f71: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4021;

    // 0x1814f9f78: sub rax, rsi
    rax = t216;

    // 0x1814f9f7b: add rax, rdx
    rax = t217;

    // 0x1814f9f7e: imul rax, qword ptr [rbp - 0x10]
    rax = t218;

    // 0x1814f9f8d: mov r10, qword ptr [rbp - 0x20]
    r10 = v2805;

    // 0x1814f9f94: mov rdx, rsi
    rdx = v6914;

    // 0x1814f9f97: add rdx, rax
    rdx = t219;

    // 0x1814f9f9a: sub rcx, rdx
    rcx = t220;

    // 0x1814f9f9d: mov rsi, rdx
    rsi = v6949;

    // 0x1814f9faa: add r8, rcx
    r8 = t221;

    // 0x1814f9fb2: add rax, r8
    rax = v6932;

    // 0x1814f9fb5: neg rax
    rax = t222;

    // 0x1814f9fbd: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3004;

    // 0x1814f9fc1: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4086;

    // 0x1814f9fc8: lea rcx, [r14 + rdx]
    rcx = t223;

    // 0x1814f9fd0: sub rcx, rsi
    rcx = t224;

    // 0x1814f9fd3: sub rcx, r8
    rcx = v7018;

    // 0x1814f9fd6: add r8, rsi
    r8 = v6965;

    // 0x1814f9fd9: sub rcx, rax
    rcx = v7026;

    // 0x1814f9fdc: add r8, rax
    r8 = v7034;

    // 0x1814f9fdf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5822;

    // 0x1814f9fe7: add r8, rcx
    r8 = v7050;

    // 0x1814f9fea: mov rax, rdx
    rax = v7001;

    // 0x1814f9fed: sub rax, r15
    rax = v7072;

    // 0x1814f9ff0: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6079;

    // 0x1814f9ff4: imul rax, rbx
    rax = v7074;

    // 0x1814f9ff8: add rax, r15
    rax = v7084;

    // 0x1814fa010: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4034;

    // 0x1814fa017: lea rax, [rdi + rcx]
    rax = t225;

    // 0x1814fa01b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3884;

    // 0x1814fa022: sub rax, rdx
    rax = t226;

    // 0x1814fa025: imul rax, rbx
    rax = v7123;

    // 0x1814fa029: add rax, qword ptr [rbp - 0x58]
    rax = t227;

    // 0x1814fa031: mov rax, qword ptr [rbp - 0x160]
    rax = v2964;

    // 0x1814fa038: add rax, rcx
    rax = t228;

    // 0x1814fa03b: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2985;

    // 0x1814fa042: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7164;

    // 0x1814fa047: sub rax, rcx
    rax = t229;

    // 0x1814fa04a: add rcx, qword ptr [rbp - 0x170]
    rcx = t230;

    // 0x1814fa05b: add r11, rcx
    r11 = t231;

    // 0x1814fa062: add r11, rax
    r11 = v7188;

    // 0x1814fa076: sub rdx, rax
    rdx = t232;

    // 0x1814fa083: add rcx, rdx
    rcx = t233;

    // 0x1814fa086: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6000;

    // 0x1814fa096: or rdx, rsi
    rdx = v7257;

    // 0x1814fa099: imul rdx, rcx
    rdx = v7238;

    // 0x1814fa0aa: add r11, rdx
    r11 = t234;

    // 0x1814fa0ad: mov rax, qword ptr [rbp - 0xa8]
    rax = v4047;

    // 0x1814fa0b4: sub rax, r13
    rax = v7293;

    // 0x1814fa0b7: imul rax, rbx
    rax = v7295;

    // 0x1814fa0bb: add rax, r13
    rax = v7303;

    // 0x1814fa0cc: add rdi, qword ptr [rbp - 0xb0]
    rdi = v7326;

    // 0x1814fa0d3: imul rdi, rbx
    rdi = v7334;

    // 0x1814fa0e4: mov rsi, r14
    rsi = v7003;

    // 0x1814fa0e7: mov r13d, esi
    r13 = t235;

    // 0x1814fa0ea: and r13d, r15d
    r13 = t236;

    // 0x1814fa0ed: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4103;

    // 0x1814fa0f1: lea r10d, [rcx + r14]
    r10 = t237;

    // 0x1814fa0f5: and r10d, r15d
    r10 = t238;

    // 0x1814fa0f8: mov rax, r14
    rax = v7003;

    // 0x1814fa0fb: shr rax, 0x16
    rax = t239;

    // 0x1814fa0ff: mov edx, eax
    rdx = t240;

    // 0x1814fa101: and edx, r15d
    rdx = t241;

    // 0x1814fa10d: seta bl
    rbx = t242;

    // 0x1814fa11a: mov r12, qword ptr [rbp - 0x150]
    r12 = v3487;

    // 0x1814fa121: mov r14, qword ptr [rbp - 0x148]
    r14 = v3572;

    // 0x1814fa12d: add ecx, ebx
    rcx = t243;

    // 0x1814fa12f: add eax, ecx
    rax = t244;

    // 0x1814fa131: and r15d, eax
    r15 = t245;

    // 0x1814fa134: shl rax, 0x16
    rax = t246;

    // 0x1814fa138: or r10, rax
    r10 = t247;

    // 0x1814fa13b: mov rax, rsi
    rax = v7356;

    // 0x1814fa13e: shr rax, 0x2c
    rax = t248;

    // 0x1814fa142: mov r14, qword ptr [rbp - 0x70]
    r14 = v4103;

    // 0x1814fa14a: add r14d, eax
    r14 = t249;

    // 0x1814fa152: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2673;

    // 0x1814fa159: mov r15, qword ptr [rbp - 0x98]
    r15 = v5981;

    // 0x1814fa163: mov r12, qword ptr [rbp - 0x90]
    r12 = v6101;

    // 0x1814fa16e: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6548;

    // 0x1814fa184: mov r8, qword ptr [rbp - 0x78]
    r8 = v7088;

    // 0x1814fa18f: mov r8, qword ptr [rbp - 0x58]
    r8 = v7135;

    // 0x1814fa19a: mov r8, qword ptr [rbp - 0x10]
    r8 = v7200;

    // 0x1814fa1ac: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7307;

    // 0x1814fa1ba: seta al
    rax = t250;

    // 0x1814fa1c4: mov r12, rdx
    r12 = v7525;

    // 0x1814fa1cf: sete dl
    rdx = t251;

    // 0x1814fa1d2: and edx, ebx
    rdx = t252;

    // 0x1814fa1d4: or edx, eax
    rdx = t253;

    // 0x1814fa1d6: add edx, r14d
    rdx = t254;

    // 0x1814fa1e3: and rax, r10
    rax = t255;

    // 0x1814fa1e6: shl rdx, 0x2c
    rdx = t256;

    // 0x1814fa1ea: or rax, rdx
    rax = t257;

    // 0x1814fa1ed: sub rsi, rax
    rsi = t258;

    // 0x1814fa1f0: imul rsi, qword ptr [rbp - 0x40]
    rsi = v7730;

    // 0x1814fa1f5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7005;

    // 0x1814fa1f9: sub rcx, rax
    rcx = t259;

    // 0x1814fa1fc: add rax, rsi
    rax = t260;

    // 0x1814fa1ff: sub rcx, rsi
    rcx = t261;

    // 0x1814fa202: mov r14, qword ptr [rbp - 0x18]
    r14 = v5822;

    // 0x1814fa20a: add rcx, rax
    rcx = v7752;

    // 0x1814fa223: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3982;

    // 0x1814fa23a: add rcx, qword ptr [rbp - 0x110]
    rcx = t262;

    // 0x1814fa24b: add rdx, qword ptr [rbp - 0xe8]
    rdx = t263;

    // 0x1814fa252: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4569;

    // 0x1814fa259: imul rcx, r10
    rcx = t264;

    // 0x1814fa25d: sub rsi, rcx
    rsi = t265;

    // 0x1814fa260: add rdx, rsi
    rdx = t266;

    // 0x1814fa263: mov r11, qword ptr [rbp - 0x50]
    r11 = v5109;

    // 0x1814fa26b: sub rsi, rdx
    rsi = v7846;

    // 0x1814fa26e: mov rdi, rsi
    rdi = v7868;

    // 0x1814fa27b: add rsi, rdi
    rsi = t267;

    // 0x1814fa27e: add rcx, rax
    rcx = t268;

    // 0x1814fa281: add rcx, rdx
    rcx = v7888;

    // 0x1814fa28e: add rax, rcx
    rax = t269;

    // 0x1814fa291: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5491;

    // 0x1814fa299: add rax, rsi
    rax = v7906;

    // 0x1814fa2ae: mov r9, qword ptr [rbp - 0x158]
    r9 = v4008;

    // 0x1814fa2b8: add rax, qword ptr [rbp - 0x60]
    rax = t270;

    // 0x1814fa2ce: mov r8, qword ptr [rbp - 0x68]
    r8 = v4517;

    // 0x1814fa2d2: imul rax, r8
    rax = v7970;

    // 0x1814fa2e0: imul r8, rcx
    r8 = v7978;

    // 0x1814fa2f2: imul rdx, r10
    rdx = t271;

    // 0x1814fa2f6: sub r8, rdx
    r8 = t272;

    // 0x1814fa303: add rsi, r8
    rsi = t273;

    // 0x1814fa30b: sub r8, rsi
    r8 = v7992;

    // 0x1814fa318: add rdi, r8
    rdi = t274;

    // 0x1814fa31f: sub r8, rdi
    r8 = v8014;

    // 0x1814fa322: add rcx, r8
    rcx = t275;

    // 0x1814fa329: sub r8, rcx
    r8 = v8036;

    // 0x1814fa32c: mov r10, r8
    r10 = v8056;

    // 0x1814fa339: add r8, r10
    r8 = t276;

    // 0x1814fa343: add rax, rdx
    rax = t277;

    // 0x1814fa346: add rax, rsi
    rax = v8088;

    // 0x1814fa349: add rax, rdi
    rax = v8096;

    // 0x1814fa34c: add rax, rcx
    rax = v8104;

    // 0x1814fa34f: add rax, r8
    rax = v8112;

    // 0x1814fa35c: add rcx, rax
    rcx = t278;

    // 0x1814fa35f: add rcx, r15
    rcx = t279;

    // 0x1814fa369: pop rbp
    rbp = v2057;

    // 0x1803a2884: mov rsp, r12
    rsp = v7664;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7540;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7553;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6706;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7064;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7588;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7601;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7614;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7285;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7638;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7346;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7774;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800153b8: mov rdi, rdx
    rdi = v8188;

    // 0x1800153bb: mov rsi, rcx
    rsi = v8186;

    // 0x1800153c8: mov rdx, r8
    rdx = v8178;

    // 0x1800153cb: imul rdx, rax
    rdx = t280;

    // 0x1800153cf: mov rbp, rdx
    rbp = v8362;

    // 0x1800153d2: shr rbp, 0x20
    rbp = t281;

    // 0x1800153d6: mov rcx, rdx
    rcx = v8362;

    // 0x1800153d9: shr rcx, 0x3c
    rcx = t282;

    // 0x1800153dd: shr rbp, cl
    rbp = t283;

    // 0x1800153e0: xor rbp, rdx
    rbp = t284;

    // 0x1800153e3: imul rbp, rax
    rbp = t285;

    // 0x1800153e7: xor rbp, r8
    rbp = t286;

    // 0x1800153f1: mov r12, rcx
    r12 = v8411;

    // 0x1800153f4: sub r12, rdx
    r12 = v8413;

    // 0x1800153f7: mov r15, rdi
    r15 = v8354;

    // 0x1800153fa: sub r15, r12
    r15 = v8423;

    // 0x180015415: sub rax, rdx
    rax = v8435;

    // 0x180015421: mov rbx, r8
    rbx = v8178;

    // 0x180015424: imul ecx, ebp, 0x72
    rcx = t287;

    // 0x180015427: xor cl, 0x8d
    rcx = t288;

    // 0x18001542a: mov r14, rax
    r14 = v8437;

    // 0x18001543a: imul rcx, rbp
    rcx = t289;

    // 0x180015448: xor rdx, rcx
    rdx = t290;

    // 0x18001544b: mov rcx, rdx
    rcx = v8485;

    // 0x18001544e: xor rcx, r14
    rcx = v8492;

    // 0x180015451: add r14, rax
    r14 = v8437;

    // 0x180015457: cmovbe r14, rdi
    r14 = t291;

    // 0x18001545e: cmova r14, rdx
    r14 = t292;

    // 0x18001546c: imul rax, rbp
    rax = t293;

    // 0x18001547a: xor rcx, r8
    rcx = t294;

    // 0x18001547d: xor rcx, rax
    rcx = t295;

    // 0x18001548a: imul rax, rbp
    rax = t296;

    // 0x180015495: sub r8, rax
    r8 = t297;

    // 0x180015498: mov rdx, r14
    rdx = v8527;

    // 0x18001549b: call r8
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee7f = t305;
    *(uint8_t*)0x7fff001fee7e = t306;
    *(uint8_t*)0x7fff001fee7d = t307;
    *(uint8_t*)0x7fff001fee7c = t308;
    *(uint8_t*)0x7fff001fee7b = t309;
    *(uint8_t*)0x7fff001fee7a = t310;
    *(uint8_t*)0x7fff001fee79 = t311;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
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
    *(uint8_t*)0x7fff001feebf = t319;
    *(uint8_t*)0x7fff001feebe = t320;
    *(uint8_t*)0x7fff001feebd = t321;
    *(uint8_t*)0x7fff001feebc = t322;
    *(uint8_t*)0x7fff001feebb = t323;
    *(uint8_t*)0x7fff001feeba = t324;
    *(uint8_t*)0x7fff001feeb9 = t325;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t326;
    *(uint8_t*)0x7fff001feec6 = t327;
    *(uint8_t*)0x7fff001feec5 = t328;
    *(uint8_t*)0x7fff001feec4 = t329;
    *(uint8_t*)0x7fff001feec3 = t330;
    *(uint8_t*)0x7fff001feec2 = t331;
    *(uint8_t*)0x7fff001feec1 = t332;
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
    *(uint8_t*)0x7fff001feee7 = t333;
    *(uint8_t*)0x7fff001feee6 = t334;
    *(uint8_t*)0x7fff001feee5 = t335;
    *(uint8_t*)0x7fff001feee4 = t336;
    *(uint8_t*)0x7fff001feee3 = t337;
    *(uint8_t*)0x7fff001feee2 = t338;
    *(uint8_t*)0x7fff001feee1 = t339;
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
    *(uint8_t*)0x7fff001feeff = t340;
    *(uint8_t*)0x7fff001feefe = t341;
    *(uint8_t*)0x7fff001feefd = t342;
    *(uint8_t*)0x7fff001feefc = t343;
    *(uint8_t*)0x7fff001feefb = t344;
    *(uint8_t*)0x7fff001feefa = t345;
    *(uint8_t*)0x7fff001feef9 = t346;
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
    *(uint8_t*)0x7fff001fef0f = t347;
    *(uint8_t*)0x7fff001fef0e = t348;
    *(uint8_t*)0x7fff001fef0d = t349;
    *(uint8_t*)0x7fff001fef0c = t350;
    *(uint8_t*)0x7fff001fef0b = t351;
    *(uint8_t*)0x7fff001fef0a = t352;
    *(uint8_t*)0x7fff001fef09 = t353;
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
    *(uint8_t*)0x7fff001fef37 = t354;
    *(uint8_t*)0x7fff001fef36 = t355;
    *(uint8_t*)0x7fff001fef35 = t356;
    *(uint8_t*)0x7fff001fef34 = t357;
    *(uint8_t*)0x7fff001fef33 = t358;
    *(uint8_t*)0x7fff001fef32 = t359;
    *(uint8_t*)0x7fff001fef31 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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
    *(uint8_t*)0x7fff001fef7f = t368;
    *(uint8_t*)0x7fff001fef7e = t369;
    *(uint8_t*)0x7fff001fef7d = t370;
    *(uint8_t*)0x7fff001fef7c = t371;
    *(uint8_t*)0x7fff001fef7b = t372;
    *(uint8_t*)0x7fff001fef7a = t373;
    *(uint8_t*)0x7fff001fef79 = t374;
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
    *(uint8_t*)0x7fff001fefbf = t375;
    *(uint8_t*)0x7fff001fefbe = t376;
    *(uint8_t*)0x7fff001fefbd = t377;
    *(uint8_t*)0x7fff001fefbc = t378;
    *(uint8_t*)0x7fff001fefbb = t379;
    *(uint8_t*)0x7fff001fefba = t380;
    *(uint8_t*)0x7fff001fefb9 = t381;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e15e7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813c3c4a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813c3c5b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814f921b: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814f922b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t382;
    *(uint8_t*)0x7fff001fee06 = t383;
    *(uint8_t*)0x7fff001fee05 = t384;
    *(uint8_t*)0x7fff001fee04 = t385;
    *(uint8_t*)0x7fff001fee03 = t386;
    *(uint8_t*)0x7fff001fee02 = t387;
    *(uint8_t*)0x7fff001fee01 = t388;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1814f9251: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc1d3ca0aa3900bef;

    // 0x1814f9254: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1814f9264: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc1d3ca0aa3900bf0;

    // 0x1814f926d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x1814f927d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfcbb893b8b078604;

    // 0x1814f9292: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfcbb893b8b078603;

    // 0x1814f9298: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2905;

    // 0x1814f92a6: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t389;
    *(uint8_t*)0x7fff001fedc6 = t390;
    *(uint8_t*)0x7fff001fedc5 = t391;
    *(uint8_t*)0x7fff001fedc4 = t392;
    *(uint8_t*)0x7fff001fedc3 = t393;
    *(uint8_t*)0x7fff001fedc2 = t394;
    *(uint8_t*)0x7fff001fedc1 = t395;
    *(uint64_t*)0x7fff001fedc0 = v2927;

    // 0x1814f92b7: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xa9;
    *(uint8_t*)0x7fff001fecc6 = 0x70;
    *(uint8_t*)0x7fff001fecc5 = 0x76;
    *(uint8_t*)0x7fff001fecc4 = 0x92;
    *(uint8_t*)0x7fff001fecc3 = 0xa7;
    *(uint8_t*)0x7fff001fecc2 = 0xc4;
    *(uint8_t*)0x7fff001fecc1 = 0x4b;
    *(uint64_t*)0x7fff001fecc0 = v2944;

    // 0x1814f92cb: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xc;
    *(uint8_t*)0x7fff001fecd6 = 0xba;
    *(uint8_t*)0x7fff001fecd5 = 0xd;
    *(uint8_t*)0x7fff001fecd4 = 0x41;
    *(uint8_t*)0x7fff001fecd3 = 0x91;
    *(uint8_t*)0x7fff001fecd2 = 0x44;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v2964;

    // 0x1814f92dd: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t396;
    *(uint8_t*)0x7fff001fecce = t397;
    *(uint8_t*)0x7fff001feccd = t398;
    *(uint8_t*)0x7fff001feccc = t399;
    *(uint8_t*)0x7fff001feccb = t400;
    *(uint8_t*)0x7fff001fecca = t401;
    *(uint8_t*)0x7fff001fecc9 = t402;
    *(uint64_t*)0x7fff001fecc8 = v2985;

    // 0x1814f92f2: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t403;
    *(uint8_t*)0x7fff001fedbe = t404;
    *(uint8_t*)0x7fff001fedbd = t405;
    *(uint8_t*)0x7fff001fedbc = t406;
    *(uint8_t*)0x7fff001fedbb = t407;
    *(uint8_t*)0x7fff001fedba = t408;
    *(uint8_t*)0x7fff001fedb9 = t409;
    *(uint64_t*)0x7fff001fedb8 = v3004;

    // 0x1814f92fa: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t410;
    *(uint8_t*)0x7fff001fedce = t411;
    *(uint8_t*)0x7fff001fedcd = t412;
    *(uint8_t*)0x7fff001fedcc = t413;
    *(uint8_t*)0x7fff001fedcb = t414;
    *(uint8_t*)0x7fff001fedca = t415;
    *(uint8_t*)0x7fff001fedc9 = t416;
    *(uint64_t*)0x7fff001fedc8 = v3027;

    // 0x1814f930b: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x12150b1c0140790c;

    // 0x1814f9336: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3059;

    // 0x1814f935e: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2886;

    // 0x1814f937d: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1814f93ad: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3245;

    // 0x1814f93db: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3305;

    // 0x1814f9437: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x48;
    *(uint8_t*)0x7fff001fecfe = 0x68;
    *(uint8_t*)0x7fff001fecfd = 0xb3;
    *(uint8_t*)0x7fff001fecfc = 0x9e;
    *(uint8_t*)0x7fff001fecfb = 0xa;
    *(uint8_t*)0x7fff001fecfa = 0x6b;
    *(uint8_t*)0x7fff001fecf9 = 0xd0;
    *(uint64_t*)0x7fff001fecf8 = v3418;

    // 0x1814f9462: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v3178;

    // 0x1814f946c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x8f;
    *(uint8_t*)0x7fff001fece6 = 0xdd;
    *(uint8_t*)0x7fff001fece5 = 0xde;
    *(uint8_t*)0x7fff001fece4 = 0xb7;
    *(uint8_t*)0x7fff001fece3 = 0x5a;
    *(uint8_t*)0x7fff001fece2 = 0xbf;
    *(uint8_t*)0x7fff001fece1 = 0xae;
    *(uint64_t*)0x7fff001fece0 = v3487;

    // 0x1814f9483: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x60;
    *(uint8_t*)0x7fff001fee16 = 0x87;
    *(uint8_t*)0x7fff001fee15 = 0x4a;
    *(uint8_t*)0x7fff001fee14 = 0xd4;
    *(uint8_t*)0x7fff001fee13 = 0x26;
    *(uint8_t*)0x7fff001fee12 = 0x4c;
    *(uint8_t*)0x7fff001fee11 = 0x86;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1814f94bd: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0xa6;
    *(uint8_t*)0x7fff001feced = 0x2c;
    *(uint8_t*)0x7fff001fecec = 0xbd;
    *(uint8_t*)0x7fff001feceb = 0x62;
    *(uint8_t*)0x7fff001fecea = 0x4d;
    *(uint8_t*)0x7fff001fece9 = 0x49;
    *(uint64_t*)0x7fff001fece8 = v3572;

    // 0x1814f9543: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t417;
    *(uint8_t*)0x7fff001fed46 = t418;
    *(uint8_t*)0x7fff001fed45 = t419;
    *(uint8_t*)0x7fff001fed44 = t420;
    *(uint8_t*)0x7fff001fed43 = t421;
    *(uint8_t*)0x7fff001fed42 = t422;
    *(uint8_t*)0x7fff001fed41 = t423;
    *(uint64_t*)0x7fff001fed40 = v3528;

    // 0x1814f95a9: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x69;
    *(uint8_t*)0x7fff001fed16 = 0x63;
    *(uint8_t*)0x7fff001fed15 = 0xc6;
    *(uint8_t*)0x7fff001fed14 = 0xe;
    *(uint8_t*)0x7fff001fed13 = 0x16;
    *(uint8_t*)0x7fff001fed12 = 0x12;
    *(uint8_t*)0x7fff001fed11 = 0xa0;
    *(uint64_t*)0x7fff001fed10 = v3841;

    // 0x1814f95c1: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xf3;
    *(uint8_t*)0x7fff001fed06 = 0x2b;
    *(uint8_t*)0x7fff001fed05 = 0x12;
    *(uint8_t*)0x7fff001fed04 = 0xc4;
    *(uint8_t*)0x7fff001fed03 = 0x8d;
    *(uint8_t*)0x7fff001fed02 = 0x52;
    *(uint8_t*)0x7fff001fed01 = 0xa7;
    *(uint64_t*)0x7fff001fed00 = v3863;

    // 0x1814f95d6: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t424;
    *(uint8_t*)0x7fff001fed0e = t425;
    *(uint8_t*)0x7fff001fed0d = t426;
    *(uint8_t*)0x7fff001fed0c = t427;
    *(uint8_t*)0x7fff001fed0b = t428;
    *(uint8_t*)0x7fff001fed0a = t429;
    *(uint8_t*)0x7fff001fed09 = t430;
    *(uint64_t*)0x7fff001fed08 = v3884;

    // 0x1814f95e3: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t431;
    *(uint8_t*)0x7fff001fedde = t432;
    *(uint8_t*)0x7fff001feddd = t433;
    *(uint8_t*)0x7fff001feddc = t434;
    *(uint8_t*)0x7fff001feddb = t435;
    *(uint8_t*)0x7fff001fedda = t436;
    *(uint8_t*)0x7fff001fedd9 = t437;
    *(uint64_t*)0x7fff001fedd8 = v3905;

    // 0x1814f95f2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t438;
    *(uint8_t*)0x7fff001fedfe = t439;
    *(uint8_t*)0x7fff001fedfd = t440;
    *(uint8_t*)0x7fff001fedfc = t441;
    *(uint8_t*)0x7fff001fedfb = t442;
    *(uint8_t*)0x7fff001fedfa = t443;
    *(uint8_t*)0x7fff001fedf9 = t444;
    *(uint64_t*)0x7fff001fedf8 = v3926;

    // 0x1814f95fd: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3953;

    // 0x1814f960d: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x9c;
    *(uint8_t*)0x7fff001fed2e = 0x79;
    *(uint8_t*)0x7fff001fed2d = 0x62;
    *(uint8_t*)0x7fff001fed2c = 0xe8;
    *(uint8_t*)0x7fff001fed2b = 0x5a;
    *(uint8_t*)0x7fff001fed2a = 0x6;
    *(uint8_t*)0x7fff001fed29 = 0x30;
    *(uint64_t*)0x7fff001fed28 = v3982;

    // 0x1814f9618: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t445;
    *(uint8_t*)0x7fff001fed96 = t446;
    *(uint8_t*)0x7fff001fed95 = t447;
    *(uint8_t*)0x7fff001fed94 = t448;
    *(uint8_t*)0x7fff001fed93 = t449;
    *(uint8_t*)0x7fff001fed92 = t450;
    *(uint8_t*)0x7fff001fed91 = t451;
    *(uint64_t*)0x7fff001fed90 = v3995;

    // 0x1814f9623: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v4008;

    // 0x1814f9631: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t452;
    *(uint8_t*)0x7fff001fed36 = t453;
    *(uint8_t*)0x7fff001fed35 = t454;
    *(uint8_t*)0x7fff001fed34 = t455;
    *(uint8_t*)0x7fff001fed33 = t456;
    *(uint8_t*)0x7fff001fed32 = t457;
    *(uint8_t*)0x7fff001fed31 = t458;
    *(uint64_t*)0x7fff001fed30 = v4021;

    // 0x1814f963f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t459;
    *(uint8_t*)0x7fff001fed1e = t460;
    *(uint8_t*)0x7fff001fed1d = t461;
    *(uint8_t*)0x7fff001fed1c = t462;
    *(uint8_t*)0x7fff001fed1b = t463;
    *(uint8_t*)0x7fff001fed1a = t464;
    *(uint8_t*)0x7fff001fed19 = t465;
    *(uint64_t*)0x7fff001fed18 = v4034;

    // 0x1814f964d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4047;

    // 0x1814f965b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t466;
    *(uint8_t*)0x7fff001fed56 = t467;
    *(uint8_t*)0x7fff001fed55 = t468;
    *(uint8_t*)0x7fff001fed54 = t469;
    *(uint8_t*)0x7fff001fed53 = t470;
    *(uint8_t*)0x7fff001fed52 = t471;
    *(uint8_t*)0x7fff001fed51 = t472;
    *(uint64_t*)0x7fff001fed50 = v4060;

    // 0x1814f9669: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4073;

    // 0x1814f9677: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t473;
    *(uint8_t*)0x7fff001fed76 = t474;
    *(uint8_t*)0x7fff001fed75 = t475;
    *(uint8_t*)0x7fff001fed74 = t476;
    *(uint8_t*)0x7fff001fed73 = t477;
    *(uint8_t*)0x7fff001fed72 = t478;
    *(uint8_t*)0x7fff001fed71 = t479;
    *(uint64_t*)0x7fff001fed70 = v4086;

    // 0x1814f968a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4103;

    // 0x1814f969a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4120;

    // 0x1814f96a2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4133;

    // 0x1814f96e0: mov qword ptr [rcx + rdi], r9
    *(uint64_t*)0x7fff001fed60 = v3863;

    // 0x1814f96fb: cmp rsi, rax
    *(bytes<0>*)<sym> = t480;

    // 0x1814f9727: and r11d, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x1814f97f9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4517;

    // 0x1814f9820: and ecx, esi
    *(bytes<0>*)<sym> = t482;

    // 0x1814f9825: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t483;
    *(uint8_t*)0x7fff001fed7e = t484;
    *(uint8_t*)0x7fff001fed7d = t485;
    *(uint8_t*)0x7fff001fed7c = t486;
    *(uint8_t*)0x7fff001fed7b = t487;
    *(uint8_t*)0x7fff001fed7a = t488;
    *(uint8_t*)0x7fff001fed79 = t489;
    *(uint64_t*)0x7fff001fed78 = v4569;

    // 0x1814f985b: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t490;
    *(uint8_t*)0x7fff001fed26 = t491;
    *(uint8_t*)0x7fff001fed25 = t492;
    *(uint8_t*)0x7fff001fed24 = t493;
    *(uint8_t*)0x7fff001fed23 = t494;
    *(uint8_t*)0x7fff001fed22 = t495;
    *(uint8_t*)0x7fff001fed21 = t496;
    *(uint64_t*)0x7fff001fed20 = v4640;

    // 0x1814f9866: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t497;
    *(uint8_t*)0x7fff001fedd6 = t498;
    *(uint8_t*)0x7fff001fedd5 = t499;
    *(uint8_t*)0x7fff001fedd4 = t500;
    *(uint8_t*)0x7fff001fedd3 = t501;
    *(uint8_t*)0x7fff001fedd2 = t502;
    *(uint8_t*)0x7fff001fedd1 = t503;
    *(uint64_t*)0x7fff001fedd0 = v4658;

    // 0x1814f9967: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t504;
    *(uint8_t*)0x7fff001fedae = t505;
    *(uint8_t*)0x7fff001fedad = t506;
    *(uint8_t*)0x7fff001fedac = t507;
    *(uint8_t*)0x7fff001fedab = t508;
    *(uint8_t*)0x7fff001fedaa = t509;
    *(uint8_t*)0x7fff001feda9 = t510;
    *(uint64_t*)0x7fff001feda8 = v4958;

    // 0x1814f999c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5017;

    // 0x1814f99e6: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001fed67 = t511;
    *(uint8_t*)0x7fff001fed66 = t512;
    *(uint8_t*)0x7fff001fed65 = t513;
    *(uint8_t*)0x7fff001fed64 = t514;
    *(uint8_t*)0x7fff001fed63 = t515;
    *(uint8_t*)0x7fff001fed62 = t516;
    *(uint8_t*)0x7fff001fed61 = t517;
    *(uint64_t*)0x7fff001fed60 = v5094;

    // 0x1814f99ed: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5109;

    // 0x1814f99fb: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t518;
    *(uint8_t*)0x7fff001fed4e = t519;
    *(uint8_t*)0x7fff001fed4d = t520;
    *(uint8_t*)0x7fff001fed4c = t521;
    *(uint8_t*)0x7fff001fed4b = t522;
    *(uint8_t*)0x7fff001fed4a = t523;
    *(uint8_t*)0x7fff001fed49 = t524;
    *(uint64_t*)0x7fff001fed48 = v5138;

    // 0x1814f9a20: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5188;

    // 0x1814f9b2b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5491;

    // 0x1814f9b36: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814f9c32: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5791;

    // 0x1814f9caf: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5822;

    // 0x1814f9cba: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t525;
    *(uint8_t*)0x7fff001fed9e = t526;
    *(uint8_t*)0x7fff001fed9d = t527;
    *(uint8_t*)0x7fff001fed9c = t528;
    *(uint8_t*)0x7fff001fed9b = t529;
    *(uint8_t*)0x7fff001fed9a = t530;
    *(uint8_t*)0x7fff001fed99 = t531;
    *(uint64_t*)0x7fff001fed98 = v5981;

    // 0x1814f9cc8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6000;

    // 0x1814f9ce9: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6041;

    // 0x1814f9cf0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6059;

    // 0x1814f9cfa: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6079;

    // 0x1814f9d05: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t532;
    *(uint8_t*)0x7fff001feda6 = t533;
    *(uint8_t*)0x7fff001feda5 = t534;
    *(uint8_t*)0x7fff001feda4 = t535;
    *(uint8_t*)0x7fff001feda3 = t536;
    *(uint8_t*)0x7fff001feda2 = t537;
    *(uint8_t*)0x7fff001feda1 = t538;
    *(uint64_t*)0x7fff001feda0 = v6101;

    // 0x1814f9d49: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t539;
    *(uint8_t*)0x7fff001fee26 = t540;
    *(uint8_t*)0x7fff001fee25 = t541;
    *(uint8_t*)0x7fff001fee24 = t542;
    *(uint8_t*)0x7fff001fee23 = t543;
    *(uint8_t*)0x7fff001fee22 = t544;
    *(uint8_t*)0x7fff001fee21 = t545;
    *(uint64_t*)0x7fff001fee20 = v6162;

    // 0x1814f9e04: and r11d, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x1814f9e3b: cmp rdx, rbx
    *(bytes<0>*)<sym> = t547;

    // 0x1814f9e3e: adc ecx, r14d
    *(bytes<0>*)<sym> = t548;

    // 0x1814f9e44: cmp rdx, r12
    *(bytes<0>*)<sym> = t549;

    // 0x1814f9e47: sbb ecx, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x1814f9e65: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t551;
    *(uint8_t*)0x7fff001fed96 = t552;
    *(uint8_t*)0x7fff001fed95 = t553;
    *(uint8_t*)0x7fff001fed94 = t554;
    *(uint8_t*)0x7fff001fed93 = t555;
    *(uint8_t*)0x7fff001fed92 = t556;
    *(uint8_t*)0x7fff001fed91 = t557;
    *(uint64_t*)0x7fff001fed90 = v6548;

    // 0x1814f9f3a: cmp r11, rbx
    *(bytes<0>*)<sym> = t558;

    // 0x1814f9f51: mov qword ptr [rbx + r12], r13
    *(uint64_t*)0x7fff001fed60 = v6740;

    // 0x1814f9f55: cmp r11, r8
    *(bytes<0>*)<sym> = v6733;

    // 0x1814f9f58: adc edx, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x1814f9f5e: cmp rax, 0x10
    *(bytes<0>*)<sym> = t560;

    // 0x1814f9f62: adc edx, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1814f9f64: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1814f9f68: adc edx, -1
    *(bytes<0>*)<sym> = t562;

    // 0x1814f9fcc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t563;
    *(uint8_t*)0x7fff001fee06 = t564;
    *(uint8_t*)0x7fff001fee05 = t565;
    *(uint8_t*)0x7fff001fee04 = t566;
    *(uint8_t*)0x7fff001fee03 = t567;
    *(uint8_t*)0x7fff001fee02 = t568;
    *(uint8_t*)0x7fff001fee01 = t569;
    *(uint64_t*)0x7fff001fee00 = v7005;

    // 0x1814f9ffb: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t570;
    *(uint8_t*)0x7fff001fedbe = t571;
    *(uint8_t*)0x7fff001fedbd = t572;
    *(uint8_t*)0x7fff001fedbc = t573;
    *(uint8_t*)0x7fff001fedbb = t574;
    *(uint8_t*)0x7fff001fedba = t575;
    *(uint8_t*)0x7fff001fedb9 = t576;
    *(uint64_t*)0x7fff001fedb8 = v7088;

    // 0x1814fa02d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t577;
    *(uint8_t*)0x7fff001fedde = t578;
    *(uint8_t*)0x7fff001feddd = t579;
    *(uint8_t*)0x7fff001feddc = t580;
    *(uint8_t*)0x7fff001feddb = t581;
    *(uint8_t*)0x7fff001fedda = t582;
    *(uint8_t*)0x7fff001fedd9 = t583;
    *(uint64_t*)0x7fff001fedd8 = v7135;

    // 0x1814fa065: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t584;
    *(uint8_t*)0x7fff001fee26 = t585;
    *(uint8_t*)0x7fff001fee25 = t586;
    *(uint8_t*)0x7fff001fee24 = t587;
    *(uint8_t*)0x7fff001fee23 = t588;
    *(uint8_t*)0x7fff001fee22 = t589;
    *(uint8_t*)0x7fff001fee21 = t590;
    *(uint64_t*)0x7fff001fee20 = v7200;

    // 0x1814fa0be: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v7307;

    // 0x1814fa0e7: mov r13d, esi
    *(bytes<0>*)<sym> = t591;

    // 0x1814fa0ea: and r13d, r15d
    *(bytes<0>*)<sym> = t592;

    // 0x1814fa0f1: lea r10d, [rcx + r14]
    *(bytes<0>*)<sym> = t593;

    // 0x1814fa0f5: and r10d, r15d
    *(bytes<0>*)<sym> = t594;

    // 0x1814fa0ff: mov edx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x1814fa101: and edx, r15d
    *(bytes<0>*)<sym> = t596;

    // 0x1814fa10a: cmp r13d, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x1814fa128: mov qword ptr [r13 + r12], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0xa6;
    *(uint8_t*)0x7fff001fed65 = 0x2c;
    *(uint8_t*)0x7fff001fed64 = 0xbd;
    *(uint8_t*)0x7fff001fed63 = 0x62;
    *(uint8_t*)0x7fff001fed62 = 0x4d;
    *(uint8_t*)0x7fff001fed61 = 0x49;
    *(uint64_t*)0x7fff001fed60 = v7430;

    // 0x1814fa12d: add ecx, ebx
    *(bytes<0>*)<sym> = t598;

    // 0x1814fa12f: add eax, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x1814fa131: and r15d, eax
    *(bytes<0>*)<sym> = t600;

    // 0x1814fa14a: add r14d, eax
    *(bytes<0>*)<sym> = t601;

    // 0x1814fa14f: cmp edx, r15d
    *(bytes<0>*)<sym> = t602;

    // 0x1814fa160: mov qword ptr [rdx], r15
    *(uint8_t*)0x7fff001fee47 = t603;
    *(uint8_t*)0x7fff001fee46 = t604;
    *(uint8_t*)0x7fff001fee45 = t605;
    *(uint8_t*)0x7fff001fee44 = t606;
    *(uint8_t*)0x7fff001fee43 = t607;
    *(uint8_t*)0x7fff001fee42 = t608;
    *(uint8_t*)0x7fff001fee41 = t609;
    *(uint64_t*)0x7fff001fee40 = v7527;

    // 0x1814fa16a: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t610;
    *(uint8_t*)0x7fff001fee4e = t611;
    *(uint8_t*)0x7fff001fee4d = t612;
    *(uint8_t*)0x7fff001fee4c = t613;
    *(uint8_t*)0x7fff001fee4b = t614;
    *(uint8_t*)0x7fff001fee4a = t615;
    *(uint8_t*)0x7fff001fee49 = t616;
    *(uint64_t*)0x7fff001fee48 = v7540;

    // 0x1814fa175: mov qword ptr [rdx + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t617;
    *(uint8_t*)0x7fff001fee7e = t618;
    *(uint8_t*)0x7fff001fee7d = t619;
    *(uint8_t*)0x7fff001fee7c = t620;
    *(uint8_t*)0x7fff001fee7b = t621;
    *(uint8_t*)0x7fff001fee7a = t622;
    *(uint8_t*)0x7fff001fee79 = t623;
    *(uint64_t*)0x7fff001fee78 = v7553;

    // 0x1814fa179: mov qword ptr [rdx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t624;
    *(uint8_t*)0x7fff001feebe = t625;
    *(uint8_t*)0x7fff001feebd = t626;
    *(uint8_t*)0x7fff001feebc = t627;
    *(uint8_t*)0x7fff001feebb = t628;
    *(uint8_t*)0x7fff001feeba = t629;
    *(uint8_t*)0x7fff001feeb9 = t630;
    *(uint64_t*)0x7fff001feeb8 = v6706;

    // 0x1814fa17d: mov qword ptr [rdx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t631;
    *(uint8_t*)0x7fff001feec6 = t632;
    *(uint8_t*)0x7fff001feec5 = t633;
    *(uint8_t*)0x7fff001feec4 = t634;
    *(uint8_t*)0x7fff001feec3 = t635;
    *(uint8_t*)0x7fff001feec2 = t636;
    *(uint8_t*)0x7fff001feec1 = t637;
    *(uint64_t*)0x7fff001feec0 = v7064;

    // 0x1814fa188: mov qword ptr [rdx + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t638;
    *(uint8_t*)0x7fff001feee6 = t639;
    *(uint8_t*)0x7fff001feee5 = t640;
    *(uint8_t*)0x7fff001feee4 = t641;
    *(uint8_t*)0x7fff001feee3 = t642;
    *(uint8_t*)0x7fff001feee2 = t643;
    *(uint8_t*)0x7fff001feee1 = t644;
    *(uint64_t*)0x7fff001feee0 = v7588;

    // 0x1814fa193: mov qword ptr [rdx + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t645;
    *(uint8_t*)0x7fff001feefe = t646;
    *(uint8_t*)0x7fff001feefd = t647;
    *(uint8_t*)0x7fff001feefc = t648;
    *(uint8_t*)0x7fff001feefb = t649;
    *(uint8_t*)0x7fff001feefa = t650;
    *(uint8_t*)0x7fff001feef9 = t651;
    *(uint64_t*)0x7fff001feef8 = v7601;

    // 0x1814fa19e: mov qword ptr [rdx + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t652;
    *(uint8_t*)0x7fff001fef0e = t653;
    *(uint8_t*)0x7fff001fef0d = t654;
    *(uint8_t*)0x7fff001fef0c = t655;
    *(uint8_t*)0x7fff001fef0b = t656;
    *(uint8_t*)0x7fff001fef0a = t657;
    *(uint8_t*)0x7fff001fef09 = t658;
    *(uint64_t*)0x7fff001fef08 = v7614;

    // 0x1814fa1a5: mov qword ptr [rdx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t659;
    *(uint8_t*)0x7fff001fef36 = t660;
    *(uint8_t*)0x7fff001fef35 = t661;
    *(uint8_t*)0x7fff001fef34 = t662;
    *(uint8_t*)0x7fff001fef33 = t663;
    *(uint8_t*)0x7fff001fef32 = t664;
    *(uint8_t*)0x7fff001fef31 = t665;
    *(uint64_t*)0x7fff001fef30 = v7285;

    // 0x1814fa1b3: mov qword ptr [rdx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7638;

    // 0x1814fa1bd: mov qword ptr [rdx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7346;

    // 0x1814fa1c9: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t666;

    // 0x1814fa1d2: and edx, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x1814fa1d4: or edx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x1814fa1d6: add edx, r14d
    *(bytes<0>*)<sym> = t669;

    // 0x1814fa20d: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t670;
    *(uint8_t*)0x7fff001fefbe = t671;
    *(uint8_t*)0x7fff001fefbd = t672;
    *(uint8_t*)0x7fff001fefbc = t673;
    *(uint8_t*)0x7fff001fefbb = t674;
    *(uint8_t*)0x7fff001fefba = t675;
    *(uint8_t*)0x7fff001fefb9 = t676;
    *(uint64_t*)0x7fff001fefb8 = v7774;

    // 0x1814fa29c: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t677;
    *(uint8_t*)0x7fff001fefde = t678;
    *(uint8_t*)0x7fff001fefdd = t679;
    *(uint8_t*)0x7fff001fefdc = t680;
    *(uint8_t*)0x7fff001fefdb = t681;
    *(uint8_t*)0x7fff001fefda = t682;
    *(uint8_t*)0x7fff001fefd9 = t683;
    *(uint64_t*)0x7fff001fefd8 = v7920;

    // 0x1814fa2bc: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t684;
    *(uint8_t*)0x7fff001fefe6 = t685;
    *(uint8_t*)0x7fff001fefe5 = t686;
    *(uint8_t*)0x7fff001fefe4 = t687;
    *(uint8_t*)0x7fff001fefe3 = t688;
    *(uint8_t*)0x7fff001fefe2 = t689;
    *(uint8_t*)0x7fff001fefe1 = t690;
    *(uint64_t*)0x7fff001fefe0 = v7951;

    // 0x1803a2887: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1803a288c;

    // 0x1803a2894: call 0x1800153a8
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1803a2899;

    // 0x1800153a8: push r15
    *(uint8_t*)0x7fff001feff7 = t691;
    *(uint8_t*)0x7fff001feff6 = t692;
    *(uint8_t*)0x7fff001feff5 = t693;
    *(uint8_t*)0x7fff001feff4 = t694;
    *(uint8_t*)0x7fff001feff3 = t695;
    *(uint8_t*)0x7fff001feff2 = t696;
    *(uint8_t*)0x7fff001feff1 = t697;
    *(uint64_t*)0x7fff001feff0 = v8194;

    // 0x1800153aa: push r14
    *(uint8_t*)0x7fff001fefef = t698;
    *(uint8_t*)0x7fff001fefee = t699;
    *(uint8_t*)0x7fff001fefed = t700;
    *(uint8_t*)0x7fff001fefec = t701;
    *(uint8_t*)0x7fff001fefeb = t702;
    *(uint8_t*)0x7fff001fefea = t703;
    *(uint8_t*)0x7fff001fefe9 = t704;
    *(uint64_t*)0x7fff001fefe8 = v8198;

    // 0x1800153ac: push r13
    *(uint8_t*)0x7fff001fefe7 = t705;
    *(uint8_t*)0x7fff001fefe6 = t706;
    *(uint8_t*)0x7fff001fefe5 = t707;
    *(uint8_t*)0x7fff001fefe4 = t708;
    *(uint8_t*)0x7fff001fefe3 = t709;
    *(uint8_t*)0x7fff001fefe2 = t710;
    *(uint8_t*)0x7fff001fefe1 = t711;
    *(uint64_t*)0x7fff001fefe0 = v8218;

    // 0x1800153ae: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8208;

    // 0x1800153b0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t712;
    *(uint8_t*)0x7fff001fefd6 = t713;
    *(uint8_t*)0x7fff001fefd5 = t714;
    *(uint8_t*)0x7fff001fefd4 = t715;
    *(uint8_t*)0x7fff001fefd3 = t716;
    *(uint8_t*)0x7fff001fefd2 = t717;
    *(uint8_t*)0x7fff001fefd1 = t718;
    *(uint64_t*)0x7fff001fefd0 = v8214;

    // 0x1800153b1: push rdi
    *(uint8_t*)0x7fff001fefcf = t719;
    *(uint8_t*)0x7fff001fefce = t720;
    *(uint8_t*)0x7fff001fefcd = t721;
    *(uint8_t*)0x7fff001fefcc = t722;
    *(uint8_t*)0x7fff001fefcb = t723;
    *(uint8_t*)0x7fff001fefca = t724;
    *(uint8_t*)0x7fff001fefc9 = t725;
    *(uint64_t*)0x7fff001fefc8 = v8172;

    // 0x1800153b2: push rbp
    *(uint8_t*)0x7fff001fefc7 = t726;
    *(uint8_t*)0x7fff001fefc6 = t727;
    *(uint8_t*)0x7fff001fefc5 = t728;
    *(uint8_t*)0x7fff001fefc4 = t729;
    *(uint8_t*)0x7fff001fefc3 = t730;
    *(uint8_t*)0x7fff001fefc2 = t731;
    *(uint8_t*)0x7fff001fefc1 = t732;
    *(uint64_t*)0x7fff001fefc0 = v8228;

    // 0x1800153b3: push rbx
    *(uint8_t*)0x7fff001fefbf = t733;
    *(uint8_t*)0x7fff001fefbe = t734;
    *(uint8_t*)0x7fff001fefbd = t735;
    *(uint8_t*)0x7fff001fefbc = t736;
    *(uint8_t*)0x7fff001fefbb = t737;
    *(uint8_t*)0x7fff001fefba = t738;
    *(uint8_t*)0x7fff001fefb9 = t739;
    *(uint64_t*)0x7fff001fefb8 = v8206;

    // 0x180015418: cmp rdi, rax
    *(bytes<0>*)<sym> = v8354;

    // 0x180015424: imul ecx, ebp, 0x72
    *(bytes<0>*)<sym> = t740;

    // 0x180015454: cmp r14, rdi
    *(bytes<0>*)<sym> = t741;

    // 0x18001545b: cmp rax, rcx
    *(bytes<0>*)<sym> = t742;

    // 0x18001549b: call r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x1;
    *(uint8_t*)0x7fff001fef79 = 0x54;
    *(uint64_t*)0x7fff001fef78 = 0x18001549e;

    // 0xfb912bdfbdf6b1eb: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t743;
    *(uint8_t*)0x438f6d69d76ffb5c = t743;

    // 0xfb912bdfbdf6b1ed: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t744;
    *(uint8_t*)0x438f6d69d76ffb5c = t744;

    // 0xfb912bdfbdf6b1ef: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t745;
    *(uint8_t*)0x438f6d69d76ffb5c = t745;

    // 0xfb912bdfbdf6b1f1: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t746;
    *(uint8_t*)0x438f6d69d76ffb5c = t746;

    // 0xfb912bdfbdf6b1f3: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t747;
    *(uint8_t*)0x438f6d69d76ffb5c = t747;

    // 0xfb912bdfbdf6b1f5: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t748;
    *(uint8_t*)0x438f6d69d76ffb5c = t748;

    // 0xfb912bdfbdf6b1f7: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t749;
    *(uint8_t*)0x438f6d69d76ffb5c = t749;

    // 0xfb912bdfbdf6b1f9: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t750;
    *(uint8_t*)0x438f6d69d76ffb5c = t750;

    // 0xfb912bdfbdf6b1fb: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t751;
    *(uint8_t*)0x438f6d69d76ffb5c = t751;

    // 0xfb912bdfbdf6b1fd: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t752;
    *(uint8_t*)0x438f6d69d76ffb5c = t752;

    // 0xfb912bdfbdf6b1ff: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t753;
    *(uint8_t*)0x438f6d69d76ffb5c = t753;

    // 0xfb912bdfbdf6b201: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t754;
    *(uint8_t*)0x438f6d69d76ffb5c = t754;

    // 0xfb912bdfbdf6b203: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t755;
    *(uint8_t*)0x438f6d69d76ffb5c = t755;

    // 0xfb912bdfbdf6b205: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t756;
    *(uint8_t*)0x438f6d69d76ffb5c = t756;

    // 0xfb912bdfbdf6b207: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t757;
    *(uint8_t*)0x438f6d69d76ffb5c = t757;

    // 0xfb912bdfbdf6b209: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t758;
    *(uint8_t*)0x438f6d69d76ffb5c = t758;

    // 0xfb912bdfbdf6b20b: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t759;
    *(uint8_t*)0x438f6d69d76ffb5c = t759;

    // 0xfb912bdfbdf6b20d: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t760;
    *(uint8_t*)0x438f6d69d76ffb5c = t760;

    // 0xfb912bdfbdf6b20f: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t761;
    *(uint8_t*)0x438f6d69d76ffb5c = t761;

    // 0xfb912bdfbdf6b211: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t762;
    *(uint8_t*)0x438f6d69d76ffb5c = t762;

    // 0xfb912bdfbdf6b213: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t763;
    *(uint8_t*)0x438f6d69d76ffb5c = t763;

    // 0xfb912bdfbdf6b215: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t764;
    *(uint8_t*)0x438f6d69d76ffb5c = t764;

    // 0xfb912bdfbdf6b217: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t765;
    *(uint8_t*)0x438f6d69d76ffb5c = t765;

    // 0xfb912bdfbdf6b219: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t766;
    *(uint8_t*)0x438f6d69d76ffb5c = t766;

    // 0xfb912bdfbdf6b21b: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t767;
    *(uint8_t*)0x438f6d69d76ffb5c = t767;

    // 0xfb912bdfbdf6b21d: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t768;
    *(uint8_t*)0x438f6d69d76ffb5c = t768;

    // 0xfb912bdfbdf6b21f: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t769;
    *(uint8_t*)0x438f6d69d76ffb5c = t769;

    // 0xfb912bdfbdf6b221: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t770;
    *(uint8_t*)0x438f6d69d76ffb5c = t770;

    // 0xfb912bdfbdf6b223: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t771;
    *(uint8_t*)0x438f6d69d76ffb5c = t771;

    // 0xfb912bdfbdf6b225: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t772;
    *(uint8_t*)0x438f6d69d76ffb5c = t772;

    // 0xfb912bdfbdf6b227: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t773;
    *(uint8_t*)0x438f6d69d76ffb5c = t773;

    // 0xfb912bdfbdf6b229: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t774;
    *(uint8_t*)0x438f6d69d76ffb5c = t774;

    // 0xfb912bdfbdf6b22b: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t775;
    *(uint8_t*)0x438f6d69d76ffb5c = t775;

    // 0xfb912bdfbdf6b22d: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t776;
    *(uint8_t*)0x438f6d69d76ffb5c = t776;

    // 0xfb912bdfbdf6b22f: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t777;
    *(uint8_t*)0x438f6d69d76ffb5c = t777;

    // 0xfb912bdfbdf6b231: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t778;
    *(uint8_t*)0x438f6d69d76ffb5c = t778;

    // 0xfb912bdfbdf6b233: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t779;
    *(uint8_t*)0x438f6d69d76ffb5c = t779;

    // 0xfb912bdfbdf6b235: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t780;
    *(uint8_t*)0x438f6d69d76ffb5c = t780;

    // 0xfb912bdfbdf6b237: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t781;
    *(uint8_t*)0x438f6d69d76ffb5c = t781;

    // 0xfb912bdfbdf6b239: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t782;
    *(uint8_t*)0x438f6d69d76ffb5c = t782;

    // 0xfb912bdfbdf6b23b: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t783;
    *(uint8_t*)0x438f6d69d76ffb5c = t783;

    // 0xfb912bdfbdf6b23d: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t784;
    *(uint8_t*)0x438f6d69d76ffb5c = t784;

    // 0xfb912bdfbdf6b23f: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t785;
    *(uint8_t*)0x438f6d69d76ffb5c = t785;
```
