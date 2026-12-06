# Devirtualized pseudocode — chain bdll_1803ed9b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ed9b8` |
| seed | `0xfff329d1ee8c8e3b` |
| insns_emulated | `4000` |
| expected_insns | `742` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efaafcf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1503 |
| raw mem_writes | 6954 |
| stmts after lifting | 3993 |
| constant-only writes before fold | 2100 |
| constant-only writes after fold  | 2100 |
| byte-stores coalesced | 247 |
| stmts killed by DCE | 1601 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.02 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x28
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efaafd1
```

## CSE common sub-expressions

```
    t1 = (v2850 + v2844)
    t2 = -(v2857)
    t3 = (v2859 + v2782)
    t4 = (v2867 + 0xffffffffffffff58)
    t5 = (v2877 + v2869)
    t6 = (v2844 + v2950)
    t7 = (v2969 * v3318)
    t8 = (v3044 + v3320)
    t9 = (v3320 - v3348)
   t10 = (v3044 - v3078)
   t11 = (v3401 + v3394)
   t12 = (v3417 + v3409)
   t13 = (v3628 ^ v3624)
   t14 = (v3630 * v3624)
   t15 = (v3641 >> 0x3c)
   t16 = (v3650 >> 0x20)
   t17 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t18 = (v3659 ^ v3637)
   t19 = (v3675 ^ v3673)
   t20 = (v3677 * v3673)
   t21 = (v3688 >> 0x3c)
   t22 = (v3697 >> 0x20)
   t23 = (v3699 >> (zext<64>(extract<7:0>(v3690)) & 0x3f))
   t24 = (v3666 * v3624)
   t25 = (v3706 ^ v3684)
   t26 = (v3717 * v3673)
   t27 = (v3724 ^ v3713)
   t28 = (v3748 ^ v3735)
   t29 = (v3750 * v3735)
   t30 = (v3761 >> 0x3c)
   t31 = (v3770 >> 0x20)
   t32 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t33 = (v3786 + v3728)
   t34 = (v3779 ^ v3757)
   t35 = (v3796 * v3735)
   t36 = (v3803 ^ v3713)
   t37 = (v3814 ^ v3807)
   t38 = (v3825 ^ v3823)
   t39 = (v3827 * v3823)
   t40 = (v3838 >> 0x3c)
   t41 = (v3847 >> 0x20)
   t42 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t43 = (v3856 ^ v3834)
   t44 = (v3863 * v3823)
   t45 = (v3870 ^ v3713)
   t46 = (v3881 ^ v3874)
   t47 = (v3883 | v3816)
   t48 = concat(0x0, ((v3917 == 1) ? 0x1 : 0x0))
   t49 = (v3626 ^ v3921)
   t50 = (v3923 * v3921)
   t51 = (v3934 >> 0x3c)
   t52 = (v3943 >> 0x20)
   t53 = (v3945 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
   t54 = (v3952 ^ v3930)
   t55 = (v3959 * v3921)
   t56 = (v3966 ^ v3713)
   t57 = concat(0x0, ((v3992 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4044)
   t59 = (v3788 * v4052)
   t60 = (v4214 - v4210)
   t61 = (v4224 + v4210)
   t62 = (v4400 - v4392)
   t63 = (v4410 + v4402)
   t64 = (v4428 ^ v4424)
   t65 = (v4430 * v4424)
   t66 = (v4441 >> 0x3c)
   t67 = (v4450 >> 0x20)
   t68 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t69 = (v4459 ^ v4437)
   t70 = (v4474 * v4424)
   t71 = (v4487 ^ v4485)
   t72 = (v4491 * v4485)
   t73 = (v4502 >> 0x3c)
   t74 = (v4511 >> 0x20)
   t75 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t76 = (v4520 ^ v4498)
   t77 = (v4527 * v4485)
   t78 = (v4481 ^ v4534)
   t79 = (v4545 ^ v4538)
   t80 = (v4554 ^ v3673)
   t81 = (v4556 * v3673)
   t82 = (v4567 >> 0x3c)
   t83 = (v4576 >> 0x20)
   t84 = (v4578 >> (zext<64>(extract<7:0>(v4569)) & 0x3f))
   t85 = (v4585 ^ v4563)
   t86 = (v4592 * v3673)
   t87 = (v4599 ^ v4534)
   t88 = (v4610 ^ v4603)
   t89 = (v4632 - v4466)
   t90 = (v4612 | v4547)
   t91 = concat(extract<63:8>(v4655), ((v4666 == 1) ? 0x1 : 0x0))
   t92 = (v4672 ^ v4670)
   t93 = (v4674 * v4670)
   t94 = (v4685 >> 0x3c)
   t95 = (v4694 >> 0x20)
   t96 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t97 = concat(extract<63:8>(v4655), (((v4666 == 1) ? 0x1 : 0x0) & 0x1))
   t98 = (v4703 ^ v4681)
   t99 = (v4734 * v4670)
  t100 = (v4741 ^ v4534)
  t101 = concat(0x0, ((v4767 == 1) ? 0x1 : 0x0))
  t102 = (v4775 ^ v4773)
  t103 = (v4777 * v4773)
  t104 = (v4788 >> 0x3c)
  t105 = (v4797 >> 0x20)
  t106 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
  t107 = zext<?>(v4814)
  t108 = zext<?>(v4817)
  t109 = (v4806 ^ v4784)
  t110 = (v4838 * v4773)
  t111 = (v4845 ^ v4534)
  t112 = (v4849 - v4466)
  t113 = (v4867 - v4659)
  t114 = (v4936 + v4886)
  t115 = (v5104 * v4825)
  t116 = (v4659 + v5106)
  t117 = (v5132 + v4466)
  t118 = (v5153 - v5134)
  t119 = (v5335 * v5337)
  t120 = (v5343 + v5339)
  t121 = (v5339 - v5355)
  t122 = (v5378 + v5370)
  t123 = (v5413 + v5405)
  t124 = (v5405 - v5425)
  t125 = (v5448 + v5440)
  t126 = (v5450 * v5458)
  t127 = (v5458 | v5423)
  t128 = (v5522 * v5337)
  t129 = (v5528 | v5353)
  t130 = (v5530 | v5475)
  t131 = (v5555 * v2969)
  t132 = (v5562 - v3348)
  t133 = (v5720 - v4466)
  t134 = (v5722 - v4659)
  t135 = (v5730 - v5106)
  t136 = (v5738 - v5746)
  t137 = (v5756 + v5748)
  t138 = (v5766 + v2792)
  t139 = (v5768 + v5746)
  t140 = (v5784 + v5776)
  t141 = (v5440 - v5460)
  t142 = (v5853 + v5845)
  t143 = (v5845 - v5865)
  t144 = (v5877 + v5869)
  t145 = (v5546 * v5937)
  t146 = (v5962 - v5956)
  t147 = (v5986 + v5978)
  t148 = (v6026 - v6024)
  t149 = (v6028 * v5475)
  t150 = -(v6024)
  t151 = (v6024 + v6036)
  t152 = (v6042 - v6036)
  t153 = (v6066 + v6050)
  t154 = (v6089 * v2969)
  t155 = (v5925 + v3320)
  t156 = (v6091 + v6103)
  t157 = (v6095 - v6103)
  t158 = (v6133 * v5475)
  t159 = (v6123 + v6149)
  t160 = (v6141 - v6149)
  t161 = (v6169 + v6153)
  t162 = (v6208 * v5475)
  t163 = (v6226 - v6236)
  t164 = (v6256 + v6240)
  t165 = -(v6285)
  t166 = (v5475 | v5908)
  t167 = (v6309 * v6287)
  t168 = (v6316 + v6285)
  t169 = (v5524 + v2831)
  t170 = (v6417 + v5355)
  t171 = (v6433 + v5425)
  t172 = (v6441 + v5460)
  t173 = (v6449 + v5865)
  t174 = (v6473 + v6465)
  t175 = (v6475 + v5800)
  t176 = (v6671 * v6669)
  t177 = (v6677 >> 0x20)
  t178 = (v6686 >> 0x3c)
  t179 = (v6695 >> (zext<64>(extract<7:0>(v6688)) & 0x3f))
  t180 = (v6735 - v6727)
  t181 = (v7619 + v7613)
  t182 = -(v7626)
  t183 = (v7628 + v7551)
  t184 = (v7636 + 0xffffffffffffff58)
  t185 = (v7646 + v7638)
  t186 = (v7613 + v7719)
  t187 = -(v8117)
  t188 = (v8132 + v6746)
  t189 = (v7813 - v7847)
  t190 = (v8170 + v8163)
  t191 = (v8186 + v8178)
  t192 = (v8397 ^ v8393)
  t193 = (v8399 * v8393)
  t194 = (v8410 >> 0x3c)
  t195 = (v8419 >> 0x20)
  t196 = (v8421 >> (zext<64>(extract<7:0>(v8412)) & 0x3f))
  t197 = (v8428 ^ v8406)
  t198 = (v8444 ^ v8442)
  t199 = (v8446 * v8442)
  t200 = (v8457 >> 0x3c)
  t201 = (v8466 >> 0x20)
  t202 = (v8468 >> (zext<64>(extract<7:0>(v8459)) & 0x3f))
  t203 = (v8435 * v8393)
  t204 = (v8475 ^ v8453)
  t205 = (v8486 * v8442)
  t206 = (v8493 ^ v8482)
  t207 = (v8517 ^ v8504)
  t208 = (v8519 * v8504)
  t209 = (v8530 >> 0x3c)
  t210 = (v8539 >> 0x20)
  t211 = (v8541 >> (zext<64>(extract<7:0>(v8532)) & 0x3f))
  t212 = (v8555 + v8497)
  t213 = (v8548 ^ v8526)
  t214 = (v8565 * v8504)
  t215 = (v8572 ^ v8482)
  t216 = (v8583 ^ v8576)
  t217 = (v8594 ^ v8592)
  t218 = (v8596 * v8592)
  t219 = (v8607 >> 0x3c)
  t220 = (v8616 >> 0x20)
  t221 = (v8618 >> (zext<64>(extract<7:0>(v8609)) & 0x3f))
  t222 = (v8625 ^ v8603)
  t223 = (v8632 * v8592)
  t224 = (v8639 ^ v8482)
  t225 = (v8650 ^ v8643)
  t226 = (v8652 | v8585)
  t227 = concat(0x0, ((v8686 == 1) ? 0x1 : 0x0))
  t228 = (v8395 ^ v8690)
  t229 = (v8692 * v8690)
  t230 = (v8703 >> 0x3c)
  t231 = (v8712 >> 0x20)
  t232 = (v8714 >> (zext<64>(extract<7:0>(v8705)) & 0x3f))
  t233 = (v8721 ^ v8699)
  t234 = (v8728 * v8690)
  t235 = (v8735 ^ v8482)
  t236 = concat(0x0, ((v8761 == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v8813)
  t238 = (v8557 * v8821)
  t239 = (v8983 - v8979)
  t240 = (v8993 + v8979)
  t241 = (v9169 - v9161)
  t242 = (v9179 + v9171)
  t243 = (v9197 ^ v9193)
  t244 = (v9199 * v9193)
  t245 = (v9210 >> 0x3c)
  t246 = (v9219 >> 0x20)
  t247 = (v9221 >> (zext<64>(extract<7:0>(v9212)) & 0x3f))
  t248 = (v9228 ^ v9206)
  t249 = (v9243 * v9193)
  t250 = (v9256 ^ v9254)
  t251 = (v9260 * v9254)
  t252 = (v9271 >> 0x3c)
  t253 = (v9280 >> 0x20)
  t254 = (v9282 >> (zext<64>(extract<7:0>(v9273)) & 0x3f))
  t255 = (v9289 ^ v9267)
  t256 = (v9296 * v9254)
  t257 = (v9250 ^ v9303)
  t258 = (v9314 ^ v9307)
  t259 = (v9323 ^ v8442)
  t260 = (v9325 * v8442)
  t261 = (v9336 >> 0x3c)
  t262 = (v9345 >> 0x20)
  t263 = (v9347 >> (zext<64>(extract<7:0>(v9338)) & 0x3f))
  t264 = (v9354 ^ v9332)
  t265 = (v9361 * v8442)
  t266 = (v9368 ^ v9303)
  t267 = (v9379 ^ v9372)
  t268 = (v9401 - v9235)
  t269 = (v9381 | v9316)
  t270 = concat(extract<63:8>(v9424), ((v9435 == 1) ? 0x1 : 0x0))
  t271 = (v9441 ^ v9439)
  t272 = (v9443 * v9439)
  t273 = (v9454 >> 0x3c)
  t274 = (v9463 >> 0x20)
  t275 = (v9465 >> (zext<64>(extract<7:0>(v9456)) & 0x3f))
  t276 = concat(extract<63:8>(v9424), (((v9435 == 1) ? 0x1 : 0x0) & 0x1))
  t277 = (v9472 ^ v9450)
  t278 = (v9503 * v9439)
  t279 = (v9510 ^ v9303)
  t280 = concat(0x0, ((v9536 == 1) ? 0x1 : 0x0))
  t281 = (v9544 ^ v9542)
  t282 = (v9546 * v9542)
  t283 = (v9557 >> 0x3c)
  t284 = (v9566 >> 0x20)
  t285 = (v9568 >> (zext<64>(extract<7:0>(v9559)) & 0x3f))
  t286 = zext<?>(v9583)
  t287 = zext<?>(v9586)
  t288 = (v9575 ^ v9553)
  t289 = (v9607 * v9542)
  t290 = (v9614 ^ v9303)
  t291 = (v9618 - v9235)
  t292 = (v9636 - v9428)
  t293 = (v9705 + v9655)
  t294 = (v9873 * v9594)
  t295 = (v9428 + v9875)
  t296 = (v9901 + v9235)
  t297 = (v9922 - v9903)
  t298 = (v10104 * v10106)
  t299 = (v10112 + v10108)
  t300 = (v10108 - v10124)
  t301 = (v10147 + v10139)
  t302 = (v10182 + v10174)
  t303 = (v10174 - v10194)
  t304 = (v10217 + v10209)
  t305 = (v10219 * v10227)
  t306 = (v10227 | v10192)
  t307 = (v10291 * v10106)
  t308 = (v10297 | v10122)
  t309 = (v10299 | v10244)
  t310 = (v10489 - v9235)
  t311 = (v10491 - v9428)
  t312 = (v10499 - v9875)
  t313 = (v10525 + v10517)
  t314 = (v10535 + v7561)
  t315 = (v10553 + v10545)
  t316 = (v10209 - v10229)
  t317 = (v10622 + v10614)
  t318 = (v10646 + v10638)
  t319 = (v10315 * v10706)
  t320 = (v10731 - v10725)
  t321 = (v10795 - v10793)
  t322 = (v10797 * v10244)
  t323 = -(v10793)
  t324 = (v10793 + v10805)
  t325 = (v10811 - v10805)
  t326 = (v10864 - v10872)
  t327 = (v10902 * v10244)
  t328 = (v10892 + v10918)
  t329 = (v10910 - v10918)
  t330 = (v10977 * v10244)
  t331 = (v10995 - v11005)
  t332 = (v11078 * v11056)
  t333 = (v11085 + v11054)
  t334 = (v10293 + v7600)
  t335 = (v11186 + v10124)
  t336 = (v11202 + v10194)
  t337 = (v11210 + v10229)
  t338 = (v11242 + v11234)
  t339 = (v11244 + v10569)
  t340 = (v11476 * v11474)
  t341 = (v11482 >> 0x20)
  t342 = (v11491 >> 0x3c)
  t343 = (v11484 >> (zext<64>(extract<7:0>(v11493)) & 0x3f))
  t344 = -(v11517)
  t345 = (v11478 ^ v11500)
  t346 = (v11540 * v11474)
  t347 = (v11547 ^ v11314)
  t348 = (v11573 + v11468)
  t349 = (v11602 * v11551)
  t350 = (v11619 ^ v11604)
  t351 = zext<?>(v11630)
  t352 = (v11640 * v11551)
  t353 = (v11646 ^ v11642)
  t354 = (((v11674 | v11678) == 1) ? v11592 : v11664)
  t355 = (((~(v11695) & ~(v11699)) == 1) ? v11648 : v11691)
  t356 = (v11703 * v11551)
  t357 = (v11709 ^ v11314)
  t358 = (v11722 ^ v11705)
  t359 = (v11736 * v11551)
  t360 = (v11742 - v11738)
  t361 = extract<63:56>(v2059)
  t362 = extract<55:48>(v2059)
  t363 = extract<47:40>(v2059)
  t364 = extract<39:32>(v2059)
  t365 = extract<31:24>(v2059)
  t366 = extract<23:16>(v2059)
  t367 = extract<15:8>(v2059)
  t368 = extract<63:56>(v2050)
  t369 = extract<55:48>(v2050)
  t370 = extract<47:40>(v2050)
  t371 = extract<39:32>(v2050)
  t372 = extract<31:24>(v2050)
  t373 = extract<23:16>(v2050)
  t374 = extract<15:8>(v2050)
  t375 = extract<63:56>(v2056)
  t376 = extract<55:48>(v2056)
  t377 = extract<47:40>(v2056)
  t378 = extract<39:32>(v2056)
  t379 = extract<31:24>(v2056)
  t380 = extract<23:16>(v2056)
  t381 = extract<15:8>(v2056)
  t382 = extract<63:56>(v2048)
  t383 = extract<55:48>(v2048)
  t384 = extract<47:40>(v2048)
  t385 = extract<39:32>(v2048)
  t386 = extract<31:24>(v2048)
  t387 = extract<23:16>(v2048)
  t388 = extract<15:8>(v2048)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = extract<63:56>(v2055)
  t397 = extract<55:48>(v2055)
  t398 = extract<47:40>(v2055)
  t399 = extract<39:32>(v2055)
  t400 = extract<31:24>(v2055)
  t401 = extract<23:16>(v2055)
  t402 = extract<15:8>(v2055)
  t403 = extract<63:56>(v2054)
  t404 = extract<55:48>(v2054)
  t405 = extract<47:40>(v2054)
  t406 = extract<39:32>(v2054)
  t407 = extract<31:24>(v2054)
  t408 = extract<23:16>(v2054)
  t409 = extract<15:8>(v2054)
  t410 = extract<63:56>(v2051)
  t411 = extract<55:48>(v2051)
  t412 = extract<47:40>(v2051)
  t413 = extract<39:32>(v2051)
  t414 = extract<31:24>(v2051)
  t415 = extract<23:16>(v2051)
  t416 = extract<15:8>(v2051)
  t417 = extract<63:56>(v2247)
  t418 = extract<55:48>(v2247)
  t419 = extract<47:40>(v2247)
  t420 = extract<39:32>(v2247)
  t421 = extract<31:24>(v2247)
  t422 = extract<23:16>(v2247)
  t423 = extract<15:8>(v2247)
  t424 = extract<63:56>(v2058)
  t425 = extract<55:48>(v2058)
  t426 = extract<47:40>(v2058)
  t427 = extract<39:32>(v2058)
  t428 = extract<31:24>(v2058)
  t429 = extract<23:16>(v2058)
  t430 = extract<15:8>(v2058)
  t431 = extract<63:56>(v2053)
  t432 = extract<55:48>(v2053)
  t433 = extract<47:40>(v2053)
  t434 = extract<39:32>(v2053)
  t435 = extract<31:24>(v2053)
  t436 = extract<23:16>(v2053)
  t437 = extract<15:8>(v2053)
  t438 = extract<63:56>(v2057)
  t439 = extract<55:48>(v2057)
  t440 = extract<47:40>(v2057)
  t441 = extract<39:32>(v2057)
  t442 = extract<31:24>(v2057)
  t443 = extract<23:16>(v2057)
  t444 = extract<15:8>(v2057)
  t445 = extract<63:56>(v2805)
  t446 = extract<55:48>(v2805)
  t447 = extract<47:40>(v2805)
  t448 = extract<39:32>(v2805)
  t449 = extract<31:24>(v2805)
  t450 = extract<23:16>(v2805)
  t451 = extract<15:8>(v2805)
  t452 = extract<63:56>(v2818)
  t453 = extract<55:48>(v2818)
  t454 = extract<47:40>(v2818)
  t455 = extract<39:32>(v2818)
  t456 = extract<31:24>(v2818)
  t457 = extract<23:16>(v2818)
  t458 = extract<15:8>(v2818)
  t459 = extract<63:56>(v2969)
  t460 = extract<55:48>(v2969)
  t461 = extract<47:40>(v2969)
  t462 = extract<39:32>(v2969)
  t463 = extract<31:24>(v2969)
  t464 = extract<23:16>(v2969)
  t465 = extract<15:8>(v2969)
  t466 = extract<63:56>(v3003)
  t467 = extract<55:48>(v3003)
  t468 = extract<47:40>(v3003)
  t469 = extract<39:32>(v3003)
  t470 = extract<31:24>(v3003)
  t471 = extract<23:16>(v3003)
  t472 = extract<15:8>(v3003)
  t473 = extract<63:56>(v3016)
  t474 = extract<55:48>(v3016)
  t475 = extract<47:40>(v3016)
  t476 = extract<39:32>(v3016)
  t477 = extract<31:24>(v3016)
  t478 = extract<23:16>(v3016)
  t479 = extract<15:8>(v3016)
  t480 = extract<63:56>(v3031)
  t481 = extract<55:48>(v3031)
  t482 = extract<47:40>(v3031)
  t483 = extract<39:32>(v3031)
  t484 = extract<31:24>(v3031)
  t485 = extract<23:16>(v3031)
  t486 = extract<15:8>(v3031)
  t487 = extract<63:56>(v3258)
  t488 = extract<55:48>(v3258)
  t489 = extract<47:40>(v3258)
  t490 = extract<39:32>(v3258)
  t491 = extract<31:24>(v3258)
  t492 = extract<23:16>(v3258)
  t493 = extract<15:8>(v3258)
  t494 = extract<63:56>(v3320)
  t495 = extract<55:48>(v3320)
  t496 = extract<47:40>(v3320)
  t497 = extract<39:32>(v3320)
  t498 = extract<31:24>(v3320)
  t499 = extract<23:16>(v3320)
  t500 = extract<15:8>(v3320)
  t501 = extract<63:56>(v3044)
  t502 = extract<55:48>(v3044)
  t503 = extract<47:40>(v3044)
  t504 = extract<39:32>(v3044)
  t505 = extract<31:24>(v3044)
  t506 = extract<23:16>(v3044)
  t507 = extract<15:8>(v3044)
  t508 = extract<63:56>(v3348)
  t509 = extract<55:48>(v3348)
  t510 = extract<47:40>(v3348)
  t511 = extract<39:32>(v3348)
  t512 = extract<31:24>(v3348)
  t513 = extract<23:16>(v3348)
  t514 = extract<15:8>(v3348)
  t515 = extract<63:56>(v3373)
  t516 = extract<55:48>(v3373)
  t517 = extract<47:40>(v3373)
  t518 = extract<39:32>(v3373)
  t519 = extract<31:24>(v3373)
  t520 = extract<23:16>(v3373)
  t521 = extract<15:8>(v3373)
  t522 = extract<63:56>(v3427)
  t523 = extract<55:48>(v3427)
  t524 = extract<47:40>(v3427)
  t525 = extract<39:32>(v3427)
  t526 = extract<31:24>(v3427)
  t527 = extract<23:16>(v3427)
  t528 = extract<15:8>(v3427)
  t529 = (v3970 - v3977)
  t530 = (extract<31:0>(v3994) & extract<31:0>(v3919))
  t531 = extract<63:56>(v4045)
  t532 = extract<55:48>(v4045)
  t533 = extract<47:40>(v4045)
  t534 = extract<39:32>(v4045)
  t535 = extract<31:24>(v4044)
  t536 = extract<23:16>(v4044)
  t537 = extract<15:8>(v4044)
  t538 = extract<63:56>(v4712)
  t539 = extract<55:48>(v4712)
  t540 = extract<47:40>(v4712)
  t541 = extract<39:32>(v4712)
  t542 = extract<31:24>(v4712)
  t543 = extract<23:16>(v4712)
  t544 = extract<15:8>(v4712)
  t545 = (v4745 - v4752)
  t546 = (((v4666 == 1) ? 0x1 : 0x0) & 0x1)
  t547 = zext<?>(v4813)
  t548 = (extract<31:0>(v4771) & v4814)
  t549 = extract<63:56>(v4818)
  t550 = extract<55:48>(v4818)
  t551 = extract<47:40>(v4818)
  t552 = extract<39:32>(v4818)
  t553 = extract<31:24>(v4817)
  t554 = extract<23:16>(v4817)
  t555 = extract<15:8>(v4817)
  t556 = extract<63:56>(v4466)
  t557 = extract<55:48>(v4466)
  t558 = extract<47:40>(v4466)
  t559 = extract<39:32>(v4466)
  t560 = extract<31:24>(v4466)
  t561 = extract<23:16>(v4466)
  t562 = extract<15:8>(v4466)
  t563 = extract<63:56>(v4659)
  t564 = extract<55:48>(v4659)
  t565 = extract<47:40>(v4659)
  t566 = extract<39:32>(v4659)
  t567 = extract<31:24>(v4659)
  t568 = extract<23:16>(v4659)
  t569 = extract<15:8>(v4659)
  t570 = extract<63:56>(v5106)
  t571 = extract<55:48>(v5106)
  t572 = extract<47:40>(v5106)
  t573 = extract<39:32>(v5106)
  t574 = extract<31:24>(v5106)
  t575 = extract<23:16>(v5106)
  t576 = extract<15:8>(v5106)
  t577 = extract<63:56>(v5134)
  t578 = extract<55:48>(v5134)
  t579 = extract<47:40>(v5134)
  t580 = extract<39:32>(v5134)
  t581 = extract<31:24>(v5134)
  t582 = extract<23:16>(v5134)
  t583 = extract<15:8>(v5134)
  t584 = extract<63:56>(v5176)
  t585 = extract<55:48>(v5176)
  t586 = extract<47:40>(v5176)
  t587 = extract<39:32>(v5176)
  t588 = extract<31:24>(v5176)
  t589 = extract<23:16>(v5176)
  t590 = extract<15:8>(v5176)
  t591 = extract<63:56>(v5355)
  t592 = extract<55:48>(v5355)
  t593 = extract<47:40>(v5355)
  t594 = extract<39:32>(v5355)
  t595 = extract<31:24>(v5355)
  t596 = extract<23:16>(v5355)
  t597 = extract<15:8>(v5355)
  t598 = extract<63:56>(v5425)
  t599 = extract<55:48>(v5425)
  t600 = extract<47:40>(v5425)
  t601 = extract<39:32>(v5425)
  t602 = extract<31:24>(v5425)
  t603 = extract<23:16>(v5425)
  t604 = extract<15:8>(v5425)
  t605 = extract<63:56>(v5460)
  t606 = extract<55:48>(v5460)
  t607 = extract<47:40>(v5460)
  t608 = extract<39:32>(v5460)
  t609 = extract<31:24>(v5460)
  t610 = extract<23:16>(v5460)
  t611 = extract<15:8>(v5460)
  t612 = extract<63:56>(v5800)
  t613 = extract<55:48>(v5800)
  t614 = extract<47:40>(v5800)
  t615 = extract<39:32>(v5800)
  t616 = extract<31:24>(v5800)
  t617 = extract<23:16>(v5800)
  t618 = extract<15:8>(v5800)
  t619 = extract<63:56>(v5937)
  t620 = extract<55:48>(v5937)
  t621 = extract<47:40>(v5937)
  t622 = extract<39:32>(v5937)
  t623 = extract<31:24>(v5937)
  t624 = extract<23:16>(v5937)
  t625 = extract<15:8>(v5937)
  t626 = extract<63:56>(v6000)
  t627 = extract<55:48>(v6000)
  t628 = extract<47:40>(v6000)
  t629 = extract<39:32>(v6000)
  t630 = extract<31:24>(v6000)
  t631 = extract<23:16>(v6000)
  t632 = extract<15:8>(v6000)
  t633 = extract<63:56>(v5990)
  t634 = extract<55:48>(v5990)
  t635 = extract<47:40>(v5990)
  t636 = extract<39:32>(v5990)
  t637 = extract<31:24>(v5990)
  t638 = extract<23:16>(v5990)
  t639 = extract<15:8>(v5990)
  t640 = extract<63:56>(v6070)
  t641 = extract<55:48>(v6070)
  t642 = extract<47:40>(v6070)
  t643 = extract<39:32>(v6070)
  t644 = extract<31:24>(v6070)
  t645 = extract<23:16>(v6070)
  t646 = extract<15:8>(v6070)
  t647 = extract<63:56>(v6173)
  t648 = extract<55:48>(v6173)
  t649 = extract<47:40>(v6173)
  t650 = extract<39:32>(v6173)
  t651 = extract<31:24>(v6173)
  t652 = extract<23:16>(v6173)
  t653 = extract<15:8>(v6173)
  t654 = extract<63:56>(v6260)
  t655 = extract<55:48>(v6260)
  t656 = extract<47:40>(v6260)
  t657 = extract<39:32>(v6260)
  t658 = extract<31:24>(v6260)
  t659 = extract<23:16>(v6260)
  t660 = extract<15:8>(v6260)
  t661 = extract<63:56>(v6320)
  t662 = extract<55:48>(v6320)
  t663 = extract<47:40>(v6320)
  t664 = extract<39:32>(v6320)
  t665 = extract<31:24>(v6320)
  t666 = extract<23:16>(v6320)
  t667 = extract<15:8>(v6320)
  t668 = extract<63:56>(v6539)
  t669 = extract<55:48>(v6539)
  t670 = extract<47:40>(v6539)
  t671 = extract<39:32>(v6539)
  t672 = extract<31:24>(v6539)
  t673 = extract<23:16>(v6539)
  t674 = extract<15:8>(v6539)
  t675 = extract<63:56>(v6543)
  t676 = extract<55:48>(v6543)
  t677 = extract<47:40>(v6543)
  t678 = extract<39:32>(v6543)
  t679 = extract<31:24>(v6543)
  t680 = extract<23:16>(v6543)
  t681 = extract<15:8>(v6543)
  t682 = extract<63:56>(v6559)
  t683 = extract<55:48>(v6559)
  t684 = extract<47:40>(v6559)
  t685 = extract<39:32>(v6559)
  t686 = extract<31:24>(v6559)
  t687 = extract<23:16>(v6559)
  t688 = extract<15:8>(v6559)
  t689 = extract<63:56>(v6517)
  t690 = extract<55:48>(v6517)
  t691 = extract<47:40>(v6517)
  t692 = extract<39:32>(v6517)
  t693 = extract<31:24>(v6517)
  t694 = extract<23:16>(v6517)
  t695 = extract<15:8>(v6517)
  t696 = extract<63:56>(v6551)
  t697 = extract<55:48>(v6551)
  t698 = extract<47:40>(v6551)
  t699 = extract<39:32>(v6551)
  t700 = extract<31:24>(v6551)
  t701 = extract<23:16>(v6551)
  t702 = extract<15:8>(v6551)
  t703 = (v6752 - 0xf)
  t704 = extract<63:56>(v6746)
  t705 = extract<55:48>(v6746)
  t706 = extract<47:40>(v6746)
  t707 = extract<39:32>(v6746)
  t708 = extract<31:24>(v6746)
  t709 = extract<23:16>(v6746)
  t710 = extract<15:8>(v6746)
  t711 = extract<63:56>(v6815)
  t712 = extract<55:48>(v6815)
  t713 = extract<47:40>(v6815)
  t714 = extract<39:32>(v6815)
  t715 = extract<31:24>(v6815)
  t716 = extract<23:16>(v6815)
  t717 = extract<15:8>(v6815)
  t718 = extract<63:56>(v6752)
  t719 = extract<55:48>(v6752)
  t720 = extract<47:40>(v6752)
  t721 = extract<39:32>(v6752)
  t722 = extract<31:24>(v6752)
  t723 = extract<23:16>(v6752)
  t724 = extract<15:8>(v6752)
  t725 = extract<63:56>(v6812)
  t726 = extract<55:48>(v6812)
  t727 = extract<47:40>(v6812)
  t728 = extract<39:32>(v6812)
  t729 = extract<31:24>(v6812)
  t730 = extract<23:16>(v6812)
  t731 = extract<15:8>(v6812)
  t732 = extract<63:56>(v6750)
  t733 = extract<55:48>(v6750)
  t734 = extract<47:40>(v6750)
  t735 = extract<39:32>(v6750)
  t736 = extract<31:24>(v6750)
  t737 = extract<23:16>(v6750)
  t738 = extract<15:8>(v6750)
  t739 = extract<63:56>(v6673)
  t740 = extract<55:48>(v6673)
  t741 = extract<47:40>(v6673)
  t742 = extract<39:32>(v6673)
  t743 = extract<31:24>(v6673)
  t744 = extract<23:16>(v6673)
  t745 = extract<15:8>(v6673)
  t746 = extract<63:56>(v6824)
  t747 = extract<55:48>(v6824)
  t748 = extract<47:40>(v6824)
  t749 = extract<39:32>(v6824)
  t750 = extract<31:24>(v6824)
  t751 = extract<23:16>(v6824)
  t752 = extract<15:8>(v6824)
  t753 = extract<63:56>(v6821)
  t754 = extract<55:48>(v6821)
  t755 = extract<47:40>(v6821)
  t756 = extract<39:32>(v6821)
  t757 = extract<31:24>(v6821)
  t758 = extract<23:16>(v6821)
  t759 = extract<15:8>(v6821)
  t760 = extract<63:56>(v7016)
  t761 = extract<55:48>(v7016)
  t762 = extract<47:40>(v7016)
  t763 = extract<39:32>(v7016)
  t764 = extract<31:24>(v7016)
  t765 = extract<23:16>(v7016)
  t766 = extract<15:8>(v7016)
  t767 = extract<63:56>(v6818)
  t768 = extract<55:48>(v6818)
  t769 = extract<47:40>(v6818)
  t770 = extract<39:32>(v6818)
  t771 = extract<31:24>(v6818)
  t772 = extract<23:16>(v6818)
  t773 = extract<15:8>(v6818)
  t774 = extract<63:56>(v6563)
  t775 = extract<55:48>(v6563)
  t776 = extract<47:40>(v6563)
  t777 = extract<39:32>(v6563)
  t778 = extract<31:24>(v6563)
  t779 = extract<23:16>(v6563)
  t780 = extract<15:8>(v6563)
  t781 = extract<63:56>(v6573)
  t782 = extract<55:48>(v6573)
  t783 = extract<47:40>(v6573)
  t784 = extract<39:32>(v6573)
  t785 = extract<31:24>(v6573)
  t786 = extract<23:16>(v6573)
  t787 = extract<15:8>(v6573)
  t788 = extract<63:56>(v7574)
  t789 = extract<55:48>(v7574)
  t790 = extract<47:40>(v7574)
  t791 = extract<39:32>(v7574)
  t792 = extract<31:24>(v7574)
  t793 = extract<23:16>(v7574)
  t794 = extract<15:8>(v7574)
  t795 = extract<63:56>(v7587)
  t796 = extract<55:48>(v7587)
  t797 = extract<47:40>(v7587)
  t798 = extract<39:32>(v7587)
  t799 = extract<31:24>(v7587)
  t800 = extract<23:16>(v7587)
  t801 = extract<15:8>(v7587)
  t802 = extract<63:56>(v7772)
  t803 = extract<55:48>(v7772)
  t804 = extract<47:40>(v7772)
  t805 = extract<39:32>(v7772)
  t806 = extract<31:24>(v7772)
  t807 = extract<23:16>(v7772)
  t808 = extract<15:8>(v7772)
  t809 = extract<63:56>(v7785)
  t810 = extract<55:48>(v7785)
  t811 = extract<47:40>(v7785)
  t812 = extract<39:32>(v7785)
  t813 = extract<31:24>(v7785)
  t814 = extract<23:16>(v7785)
  t815 = extract<15:8>(v7785)
  t816 = extract<63:56>(v7813)
  t817 = extract<55:48>(v7813)
  t818 = extract<47:40>(v7813)
  t819 = extract<39:32>(v7813)
  t820 = extract<31:24>(v7813)
  t821 = extract<23:16>(v7813)
  t822 = extract<15:8>(v7813)
  t823 = extract<63:56>(v8117)
  t824 = extract<55:48>(v8117)
  t825 = extract<47:40>(v8117)
  t826 = extract<39:32>(v8117)
  t827 = extract<31:24>(v8117)
  t828 = extract<23:16>(v8117)
  t829 = extract<15:8>(v8117)
  t830 = extract<63:56>(v8142)
  t831 = extract<55:48>(v8142)
  t832 = extract<47:40>(v8142)
  t833 = extract<39:32>(v8142)
  t834 = extract<31:24>(v8142)
  t835 = extract<23:16>(v8142)
  t836 = extract<15:8>(v8142)
  t837 = (v8739 - v8746)
  t838 = (extract<31:0>(v8763) & extract<31:0>(v8688))
  t839 = extract<63:56>(v8814)
  t840 = extract<55:48>(v8814)
  t841 = extract<47:40>(v8814)
  t842 = extract<39:32>(v8814)
  t843 = extract<31:24>(v8813)
  t844 = extract<23:16>(v8813)
  t845 = extract<15:8>(v8813)
  t846 = (v9514 - v9521)
  t847 = (((v9435 == 1) ? 0x1 : 0x0) & 0x1)
  t848 = zext<?>(v9582)
  t849 = (extract<31:0>(v9540) & v9583)
  t850 = extract<63:56>(v9587)
  t851 = extract<55:48>(v9587)
  t852 = extract<47:40>(v9587)
  t853 = extract<39:32>(v9587)
  t854 = extract<31:24>(v9586)
  t855 = extract<23:16>(v9586)
  t856 = extract<15:8>(v9586)
  t857 = extract<63:56>(v9235)
  t858 = extract<55:48>(v9235)
  t859 = extract<47:40>(v9235)
  t860 = extract<39:32>(v9235)
  t861 = extract<31:24>(v9235)
  t862 = extract<23:16>(v9235)
  t863 = extract<15:8>(v9235)
  t864 = extract<63:56>(v9428)
  t865 = extract<55:48>(v9428)
  t866 = extract<47:40>(v9428)
  t867 = extract<39:32>(v9428)
  t868 = extract<31:24>(v9428)
  t869 = extract<23:16>(v9428)
  t870 = extract<15:8>(v9428)
  t871 = extract<63:56>(v9875)
  t872 = extract<55:48>(v9875)
  t873 = extract<47:40>(v9875)
  t874 = extract<39:32>(v9875)
  t875 = extract<31:24>(v9875)
  t876 = extract<23:16>(v9875)
  t877 = extract<15:8>(v9875)
  t878 = extract<63:56>(v9903)
  t879 = extract<55:48>(v9903)
  t880 = extract<47:40>(v9903)
  t881 = extract<39:32>(v9903)
  t882 = extract<31:24>(v9903)
  t883 = extract<23:16>(v9903)
  t884 = extract<15:8>(v9903)
  t885 = extract<63:56>(v10124)
  t886 = extract<55:48>(v10124)
  t887 = extract<47:40>(v10124)
  t888 = extract<39:32>(v10124)
  t889 = extract<31:24>(v10124)
  t890 = extract<23:16>(v10124)
  t891 = extract<15:8>(v10124)
  t892 = extract<63:56>(v10194)
  t893 = extract<55:48>(v10194)
  t894 = extract<47:40>(v10194)
  t895 = extract<39:32>(v10194)
  t896 = extract<31:24>(v10194)
  t897 = extract<23:16>(v10194)
  t898 = extract<15:8>(v10194)
  t899 = extract<63:56>(v10229)
  t900 = extract<55:48>(v10229)
  t901 = extract<47:40>(v10229)
  t902 = extract<39:32>(v10229)
  t903 = extract<31:24>(v10229)
  t904 = extract<23:16>(v10229)
  t905 = extract<15:8>(v10229)
  t906 = extract<63:56>(v10569)
  t907 = extract<55:48>(v10569)
  t908 = extract<47:40>(v10569)
  t909 = extract<39:32>(v10569)
  t910 = extract<31:24>(v10569)
  t911 = extract<23:16>(v10569)
  t912 = extract<15:8>(v10569)
  t913 = extract<63:56>(v10706)
  t914 = extract<55:48>(v10706)
  t915 = extract<47:40>(v10706)
  t916 = extract<39:32>(v10706)
  t917 = extract<31:24>(v10706)
  t918 = extract<23:16>(v10706)
  t919 = extract<15:8>(v10706)
  t920 = extract<63:56>(v10769)
  t921 = extract<55:48>(v10769)
  t922 = extract<47:40>(v10769)
  t923 = extract<39:32>(v10769)
  t924 = extract<31:24>(v10769)
  t925 = extract<23:16>(v10769)
  t926 = extract<15:8>(v10769)
  t927 = extract<63:56>(v10759)
  t928 = extract<55:48>(v10759)
  t929 = extract<47:40>(v10759)
  t930 = extract<39:32>(v10759)
  t931 = extract<31:24>(v10759)
  t932 = extract<23:16>(v10759)
  t933 = extract<15:8>(v10759)
  t934 = extract<63:56>(v10839)
  t935 = extract<55:48>(v10839)
  t936 = extract<47:40>(v10839)
  t937 = extract<39:32>(v10839)
  t938 = extract<31:24>(v10839)
  t939 = extract<23:16>(v10839)
  t940 = extract<15:8>(v10839)
  t941 = extract<63:56>(v10942)
  t942 = extract<55:48>(v10942)
  t943 = extract<47:40>(v10942)
  t944 = extract<39:32>(v10942)
  t945 = extract<31:24>(v10942)
  t946 = extract<23:16>(v10942)
  t947 = extract<15:8>(v10942)
  t948 = extract<63:56>(v11029)
  t949 = extract<55:48>(v11029)
  t950 = extract<47:40>(v11029)
  t951 = extract<39:32>(v11029)
  t952 = extract<31:24>(v11029)
  t953 = extract<23:16>(v11029)
  t954 = extract<15:8>(v11029)
  t955 = extract<63:56>(v11089)
  t956 = extract<55:48>(v11089)
  t957 = extract<47:40>(v11089)
  t958 = extract<39:32>(v11089)
  t959 = extract<31:24>(v11089)
  t960 = extract<23:16>(v11089)
  t961 = extract<15:8>(v11089)
  t962 = extract<63:56>(v11308)
  t963 = extract<55:48>(v11308)
  t964 = extract<47:40>(v11308)
  t965 = extract<39:32>(v11308)
  t966 = extract<31:24>(v11308)
  t967 = extract<23:16>(v11308)
  t968 = extract<15:8>(v11308)
  t969 = extract<63:56>(v11312)
  t970 = extract<55:48>(v11312)
  t971 = extract<47:40>(v11312)
  t972 = extract<39:32>(v11312)
  t973 = extract<31:24>(v11312)
  t974 = extract<23:16>(v11312)
  t975 = extract<15:8>(v11312)
  t976 = extract<63:56>(v11332)
  t977 = extract<55:48>(v11332)
  t978 = extract<47:40>(v11332)
  t979 = extract<39:32>(v11332)
  t980 = extract<31:24>(v11332)
  t981 = extract<23:16>(v11332)
  t982 = extract<15:8>(v11332)
  t983 = extract<63:56>(v11328)
  t984 = extract<55:48>(v11328)
  t985 = extract<47:40>(v11328)
  t986 = extract<39:32>(v11328)
  t987 = extract<31:24>(v11328)
  t988 = extract<23:16>(v11328)
  t989 = extract<15:8>(v11328)
  t990 = extract<63:56>(v11286)
  t991 = extract<55:48>(v11286)
  t992 = extract<47:40>(v11286)
  t993 = extract<39:32>(v11286)
  t994 = extract<31:24>(v11286)
  t995 = extract<23:16>(v11286)
  t996 = extract<15:8>(v11286)
  t997 = extract<63:56>(v11342)
  t998 = extract<55:48>(v11342)
  t999 = extract<47:40>(v11342)
  t1000 = extract<39:32>(v11342)
  t1001 = extract<31:24>(v11342)
  t1002 = extract<23:16>(v11342)
  t1003 = extract<15:8>(v11342)
  t1004 = extract<63:56>(v11320)
  t1005 = extract<55:48>(v11320)
  t1006 = extract<47:40>(v11320)
  t1007 = extract<39:32>(v11320)
  t1008 = extract<31:24>(v11320)
  t1009 = extract<23:16>(v11320)
  t1010 = extract<15:8>(v11320)
  t1011 = (v11468 - v11523)
  t1012 = extract<63:56>(v11470)
  t1013 = extract<55:48>(v11470)
  t1014 = extract<47:40>(v11470)
  t1015 = extract<39:32>(v11470)
  t1016 = extract<31:24>(v11470)
  t1017 = extract<23:16>(v11470)
  t1018 = extract<15:8>(v11470)
  t1019 = extract<63:56>(v11573)
  t1020 = extract<55:48>(v11573)
  t1021 = extract<47:40>(v11573)
  t1022 = extract<39:32>(v11573)
  t1023 = extract<31:24>(v11573)
  t1024 = extract<23:16>(v11573)
  t1025 = extract<15:8>(v11573)
  t1026 = extract<31:0>(v11621)
  t1027 = -(v11592)
  t1028 = extract<63:56>(v11592)
  t1029 = extract<55:48>(v11592)
  t1030 = extract<47:40>(v11592)
  t1031 = extract<39:32>(v11592)
  t1032 = extract<31:24>(v11592)
  t1033 = extract<23:16>(v11592)
  t1034 = extract<15:8>(v11592)
  t1035 = -(v11657)
  t1036 = extract<63:56>(v11314)
  t1037 = extract<55:48>(v11314)
  t1038 = extract<47:40>(v11314)
  t1039 = extract<39:32>(v11314)
  t1040 = extract<31:24>(v11314)
  t1041 = extract<23:16>(v11314)
  t1042 = extract<15:8>(v11314)
  t1043 = extract<7:0>(v11738)
  t1044 = (0x2 * extract<7:0>(v11738))
  t1045 = (0x3 * extract<7:0>(v11738))
  t1046 = (0x4 * extract<7:0>(v11738))
  t1047 = (0x5 * extract<7:0>(v11738))
  t1048 = (0x6 * extract<7:0>(v11738))
  t1049 = (0x7 * extract<7:0>(v11738))
  t1050 = (0x8 * extract<7:0>(v11738))
  t1051 = (0x9 * extract<7:0>(v11738))
  t1052 = (0xa * extract<7:0>(v11738))
  t1053 = (0xb * extract<7:0>(v11738))
  t1054 = (0xc * extract<7:0>(v11738))
  t1055 = (0xd * extract<7:0>(v11738))
  t1056 = (0xe * extract<7:0>(v11738))
  t1057 = (0xf * extract<7:0>(v11738))
  t1058 = (0x10 * extract<7:0>(v11738))
  t1059 = (0x11 * extract<7:0>(v11738))
  t1060 = (0x12 * extract<7:0>(v11738))
  t1061 = (0x13 * extract<7:0>(v11738))
  t1062 = (0x14 * extract<7:0>(v11738))
  t1063 = (0x15 * extract<7:0>(v11738))
  t1064 = (0x16 * extract<7:0>(v11738))
  t1065 = (0x17 * extract<7:0>(v11738))
  t1066 = (0x18 * extract<7:0>(v11738))
  t1067 = (0x19 * extract<7:0>(v11738))
  t1068 = (0x1a * extract<7:0>(v11738))
  t1069 = (0x1b * extract<7:0>(v11738))
  t1070 = (0x1c * extract<7:0>(v11738))
  t1071 = (0x1d * extract<7:0>(v11738))
  t1072 = (0x1e * extract<7:0>(v11738))
  t1073 = (0x1f * extract<7:0>(v11738))
  t1074 = (0x20 * extract<7:0>(v11738))
  t1075 = (0x21 * extract<7:0>(v11738))
  t1076 = (0x22 * extract<7:0>(v11738))
  t1077 = (0x23 * extract<7:0>(v11738))
  t1078 = (0x24 * extract<7:0>(v11738))
  t1079 = (0x25 * extract<7:0>(v11738))
  t1080 = (0x26 * extract<7:0>(v11738))
  t1081 = (0x27 * extract<7:0>(v11738))
  t1082 = (0x28 * extract<7:0>(v11738))
  t1083 = (0x29 * extract<7:0>(v11738))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c46906: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b486e4: mov rbp, rsp
    rbp = v2770;

    // 0x180b486ee: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b486f9: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180b48702: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b4870b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b48717: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180b4871f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180b48734: lea rdx, [rax + rcx]
    rdx = t1;

    // 0x180b48738: neg rdx
    rdx = t2;

    // 0x180b4873b: lea rsi, [rdx + rbp]
    rsi = t3;

    // 0x180b4873f: add rsi, -0xa8
    rsi = t4;

    // 0x180b48750: add rdx, rsi
    rdx = t5;

    // 0x180b487a4: mov r14, qword ptr [r12 + 0x78]
    r14 = v2048;

    // 0x180b487b7: imul rdx, rsi
    rdx = v2879;

    // 0x180b487bb: add rcx, rdi
    rcx = t6;

    // 0x180b487be: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b487cd: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b487d9: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180b487e1: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180b487f0: mov r15, qword ptr [r12 + 0x138]
    r15 = v2053;

    // 0x180b487f8: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180b4881f: mov rdi, rax
    rdi = v3078;

    // 0x180b48832: imul rcx, rsi
    rcx = v3092;

    // 0x180b48839: mov rdx, rbx
    rdx = v3029;

    // 0x180b4883c: mov rdi, rbx
    rdi = v3029;

    // 0x180b48876: imul rbx, r9
    rbx = v3154;

    // 0x180b48891: imul rdx, r8
    rdx = v3193;

    // 0x180b488a0: sub r11, r10
    r11 = v2805;

    // 0x180b488a3: imul r11, r8
    r11 = v3246;

    // 0x180b488a7: add r11, r10
    r11 = v3254;

    // 0x180b488c4: mov r9, rdx
    r9 = v3296;

    // 0x180b488d8: imul r14, rdx
    r14 = t7;

    // 0x180b488ea: lea rdx, [r15 + r14]
    rdx = t8;

    // 0x180b488ee: imul rdx, r9
    rdx = v3346;

    // 0x180b488f6: sub r14, rdx
    r14 = t9;

    // 0x180b48903: add r14, qword ptr [rdx + rcx]
    r14 = v3363;

    // 0x180b4891b: sub r15, rax
    r15 = t10;

    // 0x180b4891e: add r15, rcx
    r15 = t11;

    // 0x180b4892b: add rax, r15
    rax = t12;

    // 0x180b4892e: imul rax, r8
    rax = v3419;

    // 0x180b4894b: mov rcx, rdi
    rcx = v3114;

    // 0x180b4894e: mov r10, qword ptr [rbp - 0x10]
    r10 = v3046;

    // 0x180b48952: sub rcx, r10
    rcx = v3467;

    // 0x180b48990: imul rax, rsi
    rax = v3498;

    // 0x180b489aa: add rax, r10
    rax = v3536;

    // 0x180b489ad: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2923;

    // 0x180b489b1: imul r9, rbx
    r9 = v3548;

    // 0x180b489d6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2818;

    // 0x180b489da: mov rdi, rdx
    rdi = v3626;

    // 0x180b489dd: xor rdi, r11
    rdi = t13;

    // 0x180b489e0: imul rdi, r11
    rdi = t14;

    // 0x180b489e4: mov rcx, rdi
    rcx = v3637;

    // 0x180b489e7: shr rcx, 0x3c
    rcx = t15;

    // 0x180b489eb: mov r9, rdi
    r9 = v3637;

    // 0x180b489ee: shr r9, 0x20
    r9 = t16;

    // 0x180b489f2: shr r9, cl
    r9 = t17;

    // 0x180b489f5: xor r9, rdi
    r9 = t18;

    // 0x180b48a02: mov r15, rdx
    r15 = v3626;

    // 0x180b48a05: xor r15, rdi
    r15 = t19;

    // 0x180b48a08: imul r15, rdi
    r15 = t20;

    // 0x180b48a0c: mov rcx, r15
    rcx = v3684;

    // 0x180b48a0f: shr rcx, 0x3c
    rcx = t21;

    // 0x180b48a13: mov r14, r15
    r14 = v3684;

    // 0x180b48a16: shr r14, 0x20
    r14 = t22;

    // 0x180b48a1a: shr r14, cl
    r14 = t23;

    // 0x180b48a1d: imul r9, r11
    r9 = t24;

    // 0x180b48a21: xor r14, r15
    r14 = t25;

    // 0x180b48a24: imul r14, rdi
    r14 = t26;

    // 0x180b48a28: xor r14, r9
    r14 = t27;

    // 0x180b48a3c: mov r12, rdx
    r12 = v3626;

    // 0x180b48a3f: xor r12, r15
    r12 = t28;

    // 0x180b48a42: imul r12, r15
    r12 = t29;

    // 0x180b48a46: mov rcx, r12
    rcx = v3757;

    // 0x180b48a49: shr rcx, 0x3c
    rcx = t30;

    // 0x180b48a4d: mov r13, r12
    r13 = v3757;

    // 0x180b48a50: shr r13, 0x20
    r13 = t31;

    // 0x180b48a54: shr r13, cl
    r13 = t32;

    // 0x180b48a61: add r11, r14
    r11 = t33;

    // 0x180b48a64: xor r13, r12
    r13 = t34;

    // 0x180b48a67: imul r13, r15
    r13 = t35;

    // 0x180b48a6b: xor r13, r9
    r13 = t36;

    // 0x180b48a78: xor r15, r13
    r15 = t37;

    // 0x180b48a85: mov r12, rdx
    r12 = v3626;

    // 0x180b48a88: xor r12, r14
    r12 = t38;

    // 0x180b48a8b: imul r12, r14
    r12 = t39;

    // 0x180b48a8f: mov rcx, r12
    rcx = v3834;

    // 0x180b48a92: shr rcx, 0x3c
    rcx = t40;

    // 0x180b48a96: mov r13, r12
    r13 = v3834;

    // 0x180b48a99: shr r13, 0x20
    r13 = t41;

    // 0x180b48a9d: shr r13, cl
    r13 = t42;

    // 0x180b48aa0: xor r13, r12
    r13 = t43;

    // 0x180b48aa3: imul r13, r14
    r13 = t44;

    // 0x180b48aa7: xor r13, r9
    r13 = t45;

    // 0x180b48ab4: xor rcx, r13
    rcx = t46;

    // 0x180b48ab7: imul rax, r8
    rax = v3616;

    // 0x180b48ac1: or rcx, r15
    rcx = t47;

    // 0x180b48ac4: sete al
    rax = t48;

    // 0x180b48ad1: xor rdx, r15
    rdx = t49;

    // 0x180b48ad4: imul rdx, r15
    rdx = t50;

    // 0x180b48ad8: mov rcx, rdx
    rcx = v3930;

    // 0x180b48adb: shr rcx, 0x3c
    rcx = t51;

    // 0x180b48adf: mov r13, rdx
    r13 = v3930;

    // 0x180b48ae2: shr r13, 0x20
    r13 = t52;

    // 0x180b48ae6: shr r13, cl
    r13 = t53;

    // 0x180b48ae9: xor r13, rdx
    r13 = t54;

    // 0x180b48aec: imul r13, r15
    r13 = t55;

    // 0x180b48af0: xor r13, r9
    r13 = t56;

    // 0x180b48b02: sete dl
    rdx = t57;

    // 0x180b48b21: mov r13, r14
    r13 = v4000;

    // 0x180b48b24: xor r13, r15
    r13 = v4004;

    // 0x180b48b2b: mov rcx, r13
    rcx = v4015;

    // 0x180b48b32: mov r12, r13
    r12 = v4015;

    // 0x180b48b3c: and edx, eax
    rdx = t58;

    // 0x180b48b3e: mov rax, rdx
    rax = v4045;

    // 0x180b48b59: mov r13, r14
    r13 = v4000;

    // 0x180b48b5c: xor r13, rdx
    r13 = v4076;

    // 0x180b48b63: mov rcx, r13
    rcx = v4087;

    // 0x180b48b6a: mov r15, r13
    r15 = v4087;

    // 0x180b48b88: mov r9, r14
    r9 = v4000;

    // 0x180b48b8b: xor r9, rdx
    r9 = v4134;

    // 0x180b48b92: mov rcx, r9
    rcx = v4145;

    // 0x180b48b99: mov r13, r9
    r13 = v4145;

    // 0x180b48bc7: imul r11, rax
    r11 = t59;

    // 0x180b48bd5: sub r13, r11
    r13 = t60;

    // 0x180b48bd8: imul r13, qword ptr [rbp - 8]
    r13 = v4216;

    // 0x180b48bed: mov r8, r14
    r8 = v4000;

    // 0x180b48bf0: xor r8, r9
    r8 = v4237;

    // 0x180b48bf7: mov rcx, r8
    rcx = v4248;

    // 0x180b48bfe: mov r12, r8
    r12 = v4248;

    // 0x180b48c41: xor r14, rsi
    r14 = v4336;

    // 0x180b48c48: mov rcx, r14
    rcx = v4345;

    // 0x180b48c4f: mov r10, r14
    r10 = v4345;

    // 0x180b48c63: add r13, r11
    r13 = t61;

    // 0x180b48c66: mov rcx, r10
    rcx = v4385;

    // 0x180b48c69: sub rcx, r13
    rcx = t62;

    // 0x180b48c76: add r8, rcx
    r8 = t63;

    // 0x180b48c87: mov rax, qword ptr [rbp - 0x30]
    rax = v3016;

    // 0x180b48c8b: mov r11, rax
    r11 = v4426;

    // 0x180b48c8e: xor r11, rsi
    r11 = t64;

    // 0x180b48c91: imul r11, rsi
    r11 = t65;

    // 0x180b48c95: mov rcx, r11
    rcx = v4437;

    // 0x180b48c98: shr rcx, 0x3c
    rcx = t66;

    // 0x180b48c9c: mov r9, r11
    r9 = v4437;

    // 0x180b48c9f: shr r9, 0x20
    r9 = t67;

    // 0x180b48ca3: shr r9, cl
    r9 = t68;

    // 0x180b48ca6: add r8, r13
    r8 = v4392;

    // 0x180b48ca9: xor r9, r11
    r9 = t69;

    // 0x180b48cac: imul r9, rsi
    r9 = t70;

    // 0x180b48cba: mov r14, rax
    r14 = v4426;

    // 0x180b48cbd: mov r13, rax
    r13 = v4426;

    // 0x180b48cc0: xor r14, r11
    r14 = t71;

    // 0x180b48cc3: imul r14, r11
    r14 = t72;

    // 0x180b48cc7: mov rcx, r14
    rcx = v4498;

    // 0x180b48cca: shr rcx, 0x3c
    rcx = t73;

    // 0x180b48cce: mov rsi, r14
    rsi = v4498;

    // 0x180b48cd1: shr rsi, 0x20
    rsi = t74;

    // 0x180b48cd5: shr rsi, cl
    rsi = t75;

    // 0x180b48cd8: xor rsi, r14
    rsi = t76;

    // 0x180b48cdb: imul rsi, r11
    rsi = t77;

    // 0x180b48cdf: xor r9, rsi
    r9 = t78;

    // 0x180b48cec: xor r11, r9
    r11 = t79;

    // 0x180b48cef: mov r9, rax
    r9 = v4426;

    // 0x180b48cf2: xor r9, rdi
    r9 = t80;

    // 0x180b48cf5: imul r9, rdi
    r9 = t81;

    // 0x180b48cf9: mov rcx, r9
    rcx = v4563;

    // 0x180b48cfc: shr rcx, 0x3c
    rcx = t82;

    // 0x180b48d00: mov r14, r9
    r14 = v4563;

    // 0x180b48d03: shr r14, 0x20
    r14 = t83;

    // 0x180b48d07: shr r14, cl
    r14 = t84;

    // 0x180b48d0a: xor r14, r9
    r14 = t85;

    // 0x180b48d0d: imul r14, rdi
    r14 = t86;

    // 0x180b48d11: xor r14, rsi
    r14 = t87;

    // 0x180b48d1e: xor rcx, r14
    rcx = t88;

    // 0x180b48d21: mov r15, qword ptr [rbp - 0x18]
    r15 = v2846;

    // 0x180b48d28: mov rax, rbx
    rax = v3581;

    // 0x180b48d38: sub r9, r8
    r9 = t89;

    // 0x180b48d46: imul r9, rdx
    r9 = v4634;

    // 0x180b48d4a: mov rdx, r9
    rdx = v4655;

    // 0x180b48d4d: or rcx, r11
    rcx = t90;

    // 0x180b48d50: sete r9b
    r9 = t91;

    // 0x180b48d5e: mov r11, r13
    r11 = v4489;

    // 0x180b48d61: xor r11, rdi
    r11 = t92;

    // 0x180b48d64: imul r11, rdi
    r11 = t93;

    // 0x180b48d68: mov rcx, r11
    rcx = v4681;

    // 0x180b48d6b: shr rcx, 0x3c
    rcx = t94;

    // 0x180b48d6f: mov r14, r11
    r14 = v4681;

    // 0x180b48d72: shr r14, 0x20
    r14 = t95;

    // 0x180b48d76: shr r14, cl
    r14 = t96;

    // 0x180b48d79: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3220;

    // 0x180b48d7d: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3258;

    // 0x180b48d81: mov r12, qword ptr [rbp - 0x40]
    r12 = v3201;

    // 0x180b48d89: and r9b, al
    r9 = t97;

    // 0x180b48d8c: xor r14, r11
    r14 = t98;

    // 0x180b48d8f: imul r14, rdi
    r14 = t99;

    // 0x180b48d93: xor r14, rsi
    r14 = t100;

    // 0x180b48da5: sete al
    rax = t101;

    // 0x180b48da8: mov rbx, rax
    rbx = v4769;

    // 0x180b48db5: mov rax, r13
    rax = v4489;

    // 0x180b48db8: xor rax, r11
    rax = t102;

    // 0x180b48dbb: imul rax, r11
    rax = t103;

    // 0x180b48dbf: mov rcx, rax
    rcx = v4784;

    // 0x180b48dc2: shr rcx, 0x3c
    rcx = t104;

    // 0x180b48dc6: mov rdi, rax
    rdi = v4784;

    // 0x180b48dc9: shr rdi, 0x20
    rdi = t105;

    // 0x180b48dcd: shr rdi, cl
    rdi = t106;

    // 0x180b48dd0: movzx ecx, r9b
    rcx = t107;

    // 0x180b48dd4: and ebx, ecx
    rbx = t108;

    // 0x180b48dd6: mov r12, rbx
    r12 = v4818;

    // 0x180b48de0: xor rdi, rax
    rdi = t109;

    // 0x180b48de3: imul rdi, r11
    rdi = t110;

    // 0x180b48de7: xor rdi, rsi
    rdi = t111;

    // 0x180b48df1: sub rdi, r8
    rdi = t112;

    // 0x180b48dfb: sub rdi, rdx
    rdi = t113;

    // 0x180b48e08: mov r11, qword ptr [rbp - 0x10]
    r11 = v3046;

    // 0x180b48e0c: mov r9, r11
    r9 = v4896;

    // 0x180b48e0f: xor r9, rax
    r9 = v4894;

    // 0x180b48e16: mov rcx, r9
    rcx = v4907;

    // 0x180b48e1d: mov rsi, r9
    rsi = v4907;

    // 0x180b48e31: add rbx, rdi
    rbx = t114;

    // 0x180b48e45: mov rdi, r11
    rdi = v4896;

    // 0x180b48e48: xor rdi, rax
    rdi = v4957;

    // 0x180b48e4f: mov rcx, rdi
    rcx = v4968;

    // 0x180b48e56: mov r14, rdi
    r14 = v4968;

    // 0x180b48e81: mov rdi, r11
    rdi = v4896;

    // 0x180b48e84: mov r13, r11
    r13 = v4896;

    // 0x180b48e87: xor rdi, rsi
    rdi = v5024;

    // 0x180b48e8e: mov rcx, rdi
    rcx = v5037;

    // 0x180b48e95: mov r9, rdi
    r9 = v5037;

    // 0x180b48eba: mov rsi, rbx
    rsi = v4938;

    // 0x180b48ebd: imul rsi, r12
    rsi = t115;

    // 0x180b48ec8: mov r11, qword ptr [rbp - 0x28]
    r11 = v2904;

    // 0x180b48ecf: lea rdi, [rdx + rsi]
    rdi = t116;

    // 0x180b48ed3: add rdi, r8
    rdi = t117;

    // 0x180b48ee4: sub rsi, rdi
    rsi = t118;

    // 0x180b48eee: imul rsi, rdx
    rsi = v5155;

    // 0x180b48f06: mov rdi, r13
    rdi = v5028;

    // 0x180b48f09: mov r8, r13
    r8 = v5028;

    // 0x180b48f0c: xor rdi, rsi
    rdi = v5200;

    // 0x180b48f13: mov rcx, rdi
    rcx = v5213;

    // 0x180b48f1a: mov r9, rdi
    r9 = v5213;

    // 0x180b48f45: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3427;

    // 0x180b48f50: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3587;

    // 0x180b48f54: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3890;

    // 0x180b48f7e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4045;

    // 0x180b48f85: imul rax, r9
    rax = t119;

    // 0x180b48f93: add rcx, rax
    rcx = t120;

    // 0x180b48f96: mov rsi, qword ptr [rbp - 8]
    rsi = v3300;

    // 0x180b48f9a: imul rcx, rsi
    rcx = v5345;

    // 0x180b48fa2: sub rax, rcx
    rax = t121;

    // 0x180b48faf: add rcx, rax
    rcx = t122;

    // 0x180b48fb2: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4318;

    // 0x180b48fc1: sub rax, rcx
    rax = v5370;

    // 0x180b48fce: add rdx, rax
    rdx = t123;

    // 0x180b48fd1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4642;

    // 0x180b48fd8: imul rdx, rcx
    rdx = v5415;

    // 0x180b48fe3: sub rax, rdx
    rax = t124;

    // 0x180b48ff0: add r12, rax
    r12 = t125;

    // 0x180b48ff3: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4818;

    // 0x180b48ffa: imul r12, r13
    r12 = t126;

    // 0x180b49005: or r13, rcx
    r13 = t127;

    // 0x180b49012: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2831;

    // 0x180b49029: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2846;

    // 0x180b4903f: imul r14, r9
    r14 = t128;

    // 0x180b49043: mov rdx, r9
    rdx = v5337;

    // 0x180b49046: or rdx, rsi
    rdx = t129;

    // 0x180b49049: mov r9, rsi
    r9 = v5353;

    // 0x180b4904c: or rdx, r13
    rdx = t130;

    // 0x180b4904f: or rdx, r15
    rdx = v5539;

    // 0x180b4905f: imul rsi, qword ptr [rbp - 0x88]
    rsi = t131;

    // 0x180b49067: sub rsi, qword ptr [rbp - 0x80]
    rsi = t132;

    // 0x180b49079: or rsi, r15
    rsi = v5388;

    // 0x180b49080: or r15, r9
    r15 = v5537;

    // 0x180b49083: mov r10, r8
    r10 = v5204;

    // 0x180b49098: add rcx, r8
    rcx = v5204;

    // 0x180b490b0: xor r10, r9
    r10 = v5664;

    // 0x180b490b7: mov rcx, r10
    rcx = v5673;

    // 0x180b490be: mov r8, r10
    r8 = v5673;

    // 0x180b490d3: mov rcx, r8
    rcx = v5713;

    // 0x180b490d6: sub rcx, qword ptr [rbp - 0xd0]
    rcx = t133;

    // 0x180b490dd: sub rcx, qword ptr [rbp - 0xd8]
    rcx = t134;

    // 0x180b490e4: sub rcx, qword ptr [rbp - 0x40]
    rcx = t135;

    // 0x180b490e8: mov r10, qword ptr [rbp - 0x30]
    r10 = v5176;

    // 0x180b490ec: sub rcx, r10
    rcx = t136;

    // 0x180b490f9: add r9, rcx
    r9 = t137;

    // 0x180b490fc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5134;

    // 0x180b49100: add rcx, qword ptr [rbp - 0xa0]
    rcx = t138;

    // 0x180b49107: add rcx, r10
    rcx = t139;

    // 0x180b49114: add r10, rcx
    r10 = t140;

    // 0x180b49117: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5317;

    // 0x180b49122: add r10, r9
    r10 = v5786;

    // 0x180b4912c: sub r8, r11
    r8 = v5819;

    // 0x180b4913c: sub rax, r12
    rax = t141;

    // 0x180b49149: add r9, rax
    r9 = t142;

    // 0x180b4914c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5163;

    // 0x180b49150: imul r9, rdi
    r9 = v5855;

    // 0x180b49154: sub rax, r9
    rax = t143;

    // 0x180b49161: add r12, rax
    r12 = t144;

    // 0x180b49164: mov r8, rcx
    r8 = v5794;

    // 0x180b49173: or r8, rdi
    r8 = v5863;

    // 0x180b4918a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2805;

    // 0x180b4918e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5298;

    // 0x180b49192: sub rcx, rdi
    rcx = v5933;

    // 0x180b49199: imul rdx, rcx
    rdx = t145;

    // 0x180b4919d: mov rbx, rax
    rbx = v5925;

    // 0x180b491a0: sub rbx, rdi
    rbx = v5960;

    // 0x180b491a3: sub rbx, rdx
    rbx = t146;

    // 0x180b491a6: add rdx, rdi
    rdx = v5956;

    // 0x180b491a9: imul rbx, r8
    rbx = v5970;

    // 0x180b491ad: add rbx, rdx
    rbx = t147;

    // 0x180b491b0: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x180b491b7: mov rcx, qword ptr [rbp - 8]
    rcx = v5800;

    // 0x180b491c4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2818;

    // 0x180b491c8: mov rbx, qword ptr [rbp - 0x120]
    rbx = v2950;

    // 0x180b491cf: sub rbx, rdx
    rbx = t148;

    // 0x180b491d2: imul rbx, r13
    rbx = t149;

    // 0x180b491d6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5281;

    // 0x180b491da: sub rcx, rdx
    rcx = t150;

    // 0x180b491dd: add rdx, rbx
    rdx = t151;

    // 0x180b491e0: sub rcx, rbx
    rcx = t152;

    // 0x180b491e3: imul rcx, r8
    rcx = v6058;

    // 0x180b491e7: add rcx, rdx
    rcx = t153;

    // 0x180b491f9: imul rdx, qword ptr [rbp - 0x88]
    rdx = t154;

    // 0x180b49201: add rax, qword ptr [rbp - 0x110]
    rax = t155;

    // 0x180b49208: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3348;

    // 0x180b4920c: add rdx, rbx
    rdx = t156;

    // 0x180b4920f: sub rax, rbx
    rax = t157;

    // 0x180b49212: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5574;

    // 0x180b49216: add rdx, rcx
    rdx = v6105;

    // 0x180b49219: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3373;

    // 0x180b49220: sub rbx, rcx
    rbx = v6131;

    // 0x180b49223: sub rax, rcx
    rax = v6113;

    // 0x180b49226: imul rbx, r13
    rbx = t158;

    // 0x180b4922a: add rdx, rbx
    rdx = t159;

    // 0x180b4922d: sub rax, rbx
    rax = t160;

    // 0x180b49230: imul rax, r8
    rax = v6161;

    // 0x180b49234: add rax, rdx
    rax = t161;

    // 0x180b4923c: mov rax, qword ptr [rbp - 0x128]
    rax = v3003;

    // 0x180b49243: sub rax, rdi
    rax = v6192;

    // 0x180b4924a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5937;

    // 0x180b4924e: sub rdx, rsi
    rdx = v6206;

    // 0x180b49251: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3044;

    // 0x180b49258: sub rbx, rdi
    rbx = v6216;

    // 0x180b4925b: sub rbx, rsi
    rbx = v6218;

    // 0x180b49262: imul rdx, r13
    rdx = t162;

    // 0x180b49266: add rax, rdx
    rax = v6236;

    // 0x180b49269: sub rbx, rdx
    rbx = t163;

    // 0x180b4926c: imul rbx, r8
    rbx = v6248;

    // 0x180b49270: add rbx, rax
    rbx = t164;

    // 0x180b49289: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3031;

    // 0x180b49290: sub rdi, rdx
    rdi = t165;

    // 0x180b49293: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3059;

    // 0x180b4929a: add rsi, rax
    rsi = v6281;

    // 0x180b492a1: or r13, r8
    r13 = t166;

    // 0x180b492a4: imul r13, rdi
    r13 = t167;

    // 0x180b492a8: add r13, rdx
    r13 = t168;

    // 0x180b492b3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5628;

    // 0x180b492b7: add rcx, rsi
    rcx = v6305;

    // 0x180b492ba: sub rax, rsi
    rax = v6281;

    // 0x180b492c1: add rax, rcx
    rax = v6341;

    // 0x180b492cc: add r11, qword ptr [rbp - 0xa0]
    r11 = v2792;

    // 0x180b492e0: add rax, r10
    rax = v6390;

    // 0x180b492eb: add r14, qword ptr [rbp - 0x90]
    r14 = t169;

    // 0x180b492f2: add r14, qword ptr [rbp - 0x38]
    r14 = t170;

    // 0x180b492f6: add r14, qword ptr [rbp - 0x28]
    r14 = v6425;

    // 0x180b492fa: add r14, qword ptr [rbp - 0xc0]
    r14 = t171;

    // 0x180b49301: add r14, qword ptr [rbp - 0xb0]
    r14 = t172;

    // 0x180b49308: add r14, r9
    r14 = t173;

    // 0x180b4930b: add r14, qword ptr [rbp - 0x10]
    r14 = v6457;

    // 0x180b49319: add rax, r14
    rax = t174;

    // 0x180b4931c: add rax, qword ptr [rbp - 8]
    rax = t175;

    // 0x180b49327: pop rbp
    rbp = v2057;

    // 0x1803c3e00: mov rsp, r12
    rsp = v5998;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5990;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6070;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6173;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6260;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6320;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6361;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18003a7a5: mov rbx, r8
    rbx = v6523;

    // 0x18003a7a8: mov rdi, rdx
    rdi = v6533;

    // 0x18003a7ab: mov rsi, rcx
    rsi = v6531;

    // 0x18003a7b8: mov r11, r9
    r11 = v6545;

    // 0x18003a7bb: imul r11, r10
    r11 = t176;

    // 0x18003a7bf: mov r8, r11
    r8 = v6673;

    // 0x18003a7c2: shr r8, 0x20
    r8 = t177;

    // 0x18003a7c6: mov rcx, r11
    rcx = v6673;

    // 0x18003a7c9: shr rcx, 0x3c
    rcx = t178;

    // 0x18003a7cd: mov rdx, r8
    rdx = v6679;

    // 0x18003a7d0: shr rdx, cl
    rdx = t179;

    // 0x18003a7da: sub r14, rax
    r14 = v6706;

    // 0x18003a84e: mov r14, qword ptr [rsi + 8]
    r14 = v4712;

    // 0x18003a852: sub r14, rax
    r14 = v6725;

    // 0x18003a855: mov r15, rbx
    r15 = v6663;

    // 0x18003a858: sub r15, r14
    r15 = t180;

    // 0x18003a885: lea r14, [rax + rbx]
    r14 = v6663;

    // 0x18003a889: mov rcx, rax
    rcx = v6704;

    // 0x18003a88c: mov rdx, rdi
    rdx = v6665;

    // 0x18003a88f: mov r8, rbx
    r8 = v6663;

    // 0x180291f30: mov rax, rcx
    rax = v6748;

    // 0x18003a89f: pop rbx
    rbx = v6551;

    // 0x18003a8a0: pop rdi
    rdi = v6517;

    // 0x18003a8a1: pop rsi
    rsi = v6559;

    // 0x18003a8a2: pop r14
    r14 = v6543;

    // 0x18003a8a4: pop r15
    r15 = v6539;

    // 0x180390143: pop rax
    rax = v6766;

    // 0x18039025e: pop rbx
    rbx = v6812;

    // 0x18039025f: pop rax
    rax = v6892;

    // 0x1803901b4: pop rax
    rax = v7019;

    // 0x1801e0fc7: mov rax, qword ptr [r12]
    rax = v7446;

    // 0x180b486e4: mov rbp, rsp
    rbp = v7539;

    // 0x180b486ee: mov rax, qword ptr [r12]
    rax = v7479;

    // 0x180b486f9: mov r11, qword ptr [r12 + 8]
    r11 = v6815;

    // 0x180b48702: mov rax, qword ptr [r12 + 0x38]
    rax = v6752;

    // 0x180b4870b: mov rax, qword ptr [r12 + 0x50]
    rax = v7003;

    // 0x180b48717: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v6824;

    // 0x180b4871f: mov r13, qword ptr [r12 + 0x198]
    r13 = v7500;

    // 0x180b48734: lea rdx, [rax + rcx]
    rdx = t181;

    // 0x180b48738: neg rdx
    rdx = t182;

    // 0x180b4873b: lea rsi, [rdx + rbp]
    rsi = t183;

    // 0x180b4873f: add rsi, -0xa8
    rsi = t184;

    // 0x180b48750: add rdx, rsi
    rdx = t185;

    // 0x180b487a4: mov r14, qword ptr [r12 + 0x78]
    r14 = v6748;

    // 0x180b487bb: add rcx, rdi
    rcx = t186;

    // 0x180b487be: mov rax, qword ptr [r12 + 0x80]
    rax = v6750;

    // 0x180b487cd: mov rax, qword ptr [r12 + 0xb8]
    rax = v6821;

    // 0x180b487d9: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v7167;

    // 0x180b487e1: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v6782;

    // 0x180b487f0: mov r15, qword ptr [r12 + 0x138]
    r15 = v6563;

    // 0x180b487f8: mov rax, qword ptr [r12 + 0x170]
    rax = v7180;

    // 0x180b4881f: mov rdi, rax
    rdi = v7847;

    // 0x180b48836: add rcx, rdx
    rcx = v7839;

    // 0x180b48839: mov rdx, rbx
    rdx = v7798;

    // 0x180b4883c: mov rdi, rbx
    rdi = v7798;

    // 0x180b48876: imul rbx, r9
    rbx = v7923;

    // 0x180b488a0: sub r11, r10
    r11 = v7574;

    // 0x180b488a7: add r11, r10
    r11 = v7828;

    // 0x180b488c4: mov r9, rdx
    r9 = v8065;

    // 0x180b488ea: lea rdx, [r15 + r14]
    rdx = v7813;

    // 0x180b488ee: imul rdx, r9
    rdx = v8115;

    // 0x180b488f6: sub r14, rdx
    r14 = t187;

    // 0x180b48903: add r14, qword ptr [rdx + rcx]
    r14 = t188;

    // 0x180b4891b: sub r15, rax
    r15 = t189;

    // 0x180b4891e: add r15, rcx
    r15 = t190;

    // 0x180b4892b: add rax, r15
    rax = t191;

    // 0x180b4894b: mov rcx, rdi
    rcx = v7883;

    // 0x180b4894e: mov r10, qword ptr [rbp - 0x10]
    r10 = v7815;

    // 0x180b48952: sub rcx, r10
    rcx = v8236;

    // 0x180b48990: imul rax, rsi
    rax = v8267;

    // 0x180b489aa: add rax, r10
    rax = v8305;

    // 0x180b489ad: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7692;

    // 0x180b489b1: imul r9, rbx
    r9 = v8317;

    // 0x180b489d6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7587;

    // 0x180b489da: mov rdi, rdx
    rdi = v8395;

    // 0x180b489dd: xor rdi, r11
    rdi = t192;

    // 0x180b489e0: imul rdi, r11
    rdi = t193;

    // 0x180b489e4: mov rcx, rdi
    rcx = v8406;

    // 0x180b489e7: shr rcx, 0x3c
    rcx = t194;

    // 0x180b489eb: mov r9, rdi
    r9 = v8406;

    // 0x180b489ee: shr r9, 0x20
    r9 = t195;

    // 0x180b489f2: shr r9, cl
    r9 = t196;

    // 0x180b489f5: xor r9, rdi
    r9 = t197;

    // 0x180b48a02: mov r15, rdx
    r15 = v8395;

    // 0x180b48a05: xor r15, rdi
    r15 = t198;

    // 0x180b48a08: imul r15, rdi
    r15 = t199;

    // 0x180b48a0c: mov rcx, r15
    rcx = v8453;

    // 0x180b48a0f: shr rcx, 0x3c
    rcx = t200;

    // 0x180b48a13: mov r14, r15
    r14 = v8453;

    // 0x180b48a16: shr r14, 0x20
    r14 = t201;

    // 0x180b48a1a: shr r14, cl
    r14 = t202;

    // 0x180b48a1d: imul r9, r11
    r9 = t203;

    // 0x180b48a21: xor r14, r15
    r14 = t204;

    // 0x180b48a24: imul r14, rdi
    r14 = t205;

    // 0x180b48a28: xor r14, r9
    r14 = t206;

    // 0x180b48a3c: mov r12, rdx
    r12 = v8395;

    // 0x180b48a3f: xor r12, r15
    r12 = t207;

    // 0x180b48a42: imul r12, r15
    r12 = t208;

    // 0x180b48a46: mov rcx, r12
    rcx = v8526;

    // 0x180b48a49: shr rcx, 0x3c
    rcx = t209;

    // 0x180b48a4d: mov r13, r12
    r13 = v8526;

    // 0x180b48a50: shr r13, 0x20
    r13 = t210;

    // 0x180b48a54: shr r13, cl
    r13 = t211;

    // 0x180b48a61: add r11, r14
    r11 = t212;

    // 0x180b48a64: xor r13, r12
    r13 = t213;

    // 0x180b48a67: imul r13, r15
    r13 = t214;

    // 0x180b48a6b: xor r13, r9
    r13 = t215;

    // 0x180b48a78: xor r15, r13
    r15 = t216;

    // 0x180b48a85: mov r12, rdx
    r12 = v8395;

    // 0x180b48a88: xor r12, r14
    r12 = t217;

    // 0x180b48a8b: imul r12, r14
    r12 = t218;

    // 0x180b48a8f: mov rcx, r12
    rcx = v8603;

    // 0x180b48a92: shr rcx, 0x3c
    rcx = t219;

    // 0x180b48a96: mov r13, r12
    r13 = v8603;

    // 0x180b48a99: shr r13, 0x20
    r13 = t220;

    // 0x180b48a9d: shr r13, cl
    r13 = t221;

    // 0x180b48aa0: xor r13, r12
    r13 = t222;

    // 0x180b48aa3: imul r13, r14
    r13 = t223;

    // 0x180b48aa7: xor r13, r9
    r13 = t224;

    // 0x180b48ab4: xor rcx, r13
    rcx = t225;

    // 0x180b48ac1: or rcx, r15
    rcx = t226;

    // 0x180b48ac4: sete al
    rax = t227;

    // 0x180b48ad1: xor rdx, r15
    rdx = t228;

    // 0x180b48ad4: imul rdx, r15
    rdx = t229;

    // 0x180b48ad8: mov rcx, rdx
    rcx = v8699;

    // 0x180b48adb: shr rcx, 0x3c
    rcx = t230;

    // 0x180b48adf: mov r13, rdx
    r13 = v8699;

    // 0x180b48ae2: shr r13, 0x20
    r13 = t231;

    // 0x180b48ae6: shr r13, cl
    r13 = t232;

    // 0x180b48ae9: xor r13, rdx
    r13 = t233;

    // 0x180b48aec: imul r13, r15
    r13 = t234;

    // 0x180b48af0: xor r13, r9
    r13 = t235;

    // 0x180b48b02: sete dl
    rdx = t236;

    // 0x180b48b21: mov r13, r14
    r13 = v8769;

    // 0x180b48b24: xor r13, r15
    r13 = v8773;

    // 0x180b48b2b: mov rcx, r13
    rcx = v8784;

    // 0x180b48b32: mov r12, r13
    r12 = v8784;

    // 0x180b48b3c: and edx, eax
    rdx = t237;

    // 0x180b48b3e: mov rax, rdx
    rax = v8814;

    // 0x180b48b59: mov r13, r14
    r13 = v8769;

    // 0x180b48b5c: xor r13, rdx
    r13 = v8845;

    // 0x180b48b63: mov rcx, r13
    rcx = v8856;

    // 0x180b48b6a: mov r15, r13
    r15 = v8856;

    // 0x180b48b88: mov r9, r14
    r9 = v8769;

    // 0x180b48b8b: xor r9, rdx
    r9 = v8903;

    // 0x180b48b92: mov rcx, r9
    rcx = v8914;

    // 0x180b48b99: mov r13, r9
    r13 = v8914;

    // 0x180b48bc7: imul r11, rax
    r11 = t238;

    // 0x180b48bd5: sub r13, r11
    r13 = t239;

    // 0x180b48bd8: imul r13, qword ptr [rbp - 8]
    r13 = v8985;

    // 0x180b48bed: mov r8, r14
    r8 = v8769;

    // 0x180b48bf0: xor r8, r9
    r8 = v9006;

    // 0x180b48bf7: mov rcx, r8
    rcx = v9017;

    // 0x180b48bfe: mov r12, r8
    r12 = v9017;

    // 0x180b48c41: xor r14, rsi
    r14 = v9105;

    // 0x180b48c48: mov rcx, r14
    rcx = v9114;

    // 0x180b48c4f: mov r10, r14
    r10 = v9114;

    // 0x180b48c63: add r13, r11
    r13 = t240;

    // 0x180b48c66: mov rcx, r10
    rcx = v9154;

    // 0x180b48c69: sub rcx, r13
    rcx = t241;

    // 0x180b48c76: add r8, rcx
    r8 = t242;

    // 0x180b48c87: mov rax, qword ptr [rbp - 0x30]
    rax = v7785;

    // 0x180b48c8b: mov r11, rax
    r11 = v9195;

    // 0x180b48c8e: xor r11, rsi
    r11 = t243;

    // 0x180b48c91: imul r11, rsi
    r11 = t244;

    // 0x180b48c95: mov rcx, r11
    rcx = v9206;

    // 0x180b48c98: shr rcx, 0x3c
    rcx = t245;

    // 0x180b48c9c: mov r9, r11
    r9 = v9206;

    // 0x180b48c9f: shr r9, 0x20
    r9 = t246;

    // 0x180b48ca3: shr r9, cl
    r9 = t247;

    // 0x180b48ca6: add r8, r13
    r8 = v9161;

    // 0x180b48ca9: xor r9, r11
    r9 = t248;

    // 0x180b48cac: imul r9, rsi
    r9 = t249;

    // 0x180b48cba: mov r14, rax
    r14 = v9195;

    // 0x180b48cbd: mov r13, rax
    r13 = v9195;

    // 0x180b48cc0: xor r14, r11
    r14 = t250;

    // 0x180b48cc3: imul r14, r11
    r14 = t251;

    // 0x180b48cc7: mov rcx, r14
    rcx = v9267;

    // 0x180b48cca: shr rcx, 0x3c
    rcx = t252;

    // 0x180b48cce: mov rsi, r14
    rsi = v9267;

    // 0x180b48cd1: shr rsi, 0x20
    rsi = t253;

    // 0x180b48cd5: shr rsi, cl
    rsi = t254;

    // 0x180b48cd8: xor rsi, r14
    rsi = t255;

    // 0x180b48cdb: imul rsi, r11
    rsi = t256;

    // 0x180b48cdf: xor r9, rsi
    r9 = t257;

    // 0x180b48cec: xor r11, r9
    r11 = t258;

    // 0x180b48cef: mov r9, rax
    r9 = v9195;

    // 0x180b48cf2: xor r9, rdi
    r9 = t259;

    // 0x180b48cf5: imul r9, rdi
    r9 = t260;

    // 0x180b48cf9: mov rcx, r9
    rcx = v9332;

    // 0x180b48cfc: shr rcx, 0x3c
    rcx = t261;

    // 0x180b48d00: mov r14, r9
    r14 = v9332;

    // 0x180b48d03: shr r14, 0x20
    r14 = t262;

    // 0x180b48d07: shr r14, cl
    r14 = t263;

    // 0x180b48d0a: xor r14, r9
    r14 = t264;

    // 0x180b48d0d: imul r14, rdi
    r14 = t265;

    // 0x180b48d11: xor r14, rsi
    r14 = t266;

    // 0x180b48d1e: xor rcx, r14
    rcx = t267;

    // 0x180b48d21: mov r15, qword ptr [rbp - 0x18]
    r15 = v7615;

    // 0x180b48d28: mov rax, rbx
    rax = v8350;

    // 0x180b48d38: sub r9, r8
    r9 = t268;

    // 0x180b48d46: imul r9, rdx
    r9 = v9403;

    // 0x180b48d4a: mov rdx, r9
    rdx = v9424;

    // 0x180b48d4d: or rcx, r11
    rcx = t269;

    // 0x180b48d50: sete r9b
    r9 = t270;

    // 0x180b48d5e: mov r11, r13
    r11 = v9258;

    // 0x180b48d61: xor r11, rdi
    r11 = t271;

    // 0x180b48d64: imul r11, rdi
    r11 = t272;

    // 0x180b48d68: mov rcx, r11
    rcx = v9450;

    // 0x180b48d6b: shr rcx, 0x3c
    rcx = t273;

    // 0x180b48d6f: mov r14, r11
    r14 = v9450;

    // 0x180b48d72: shr r14, 0x20
    r14 = t274;

    // 0x180b48d76: shr r14, cl
    r14 = t275;

    // 0x180b48d79: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7989;

    // 0x180b48d7d: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8027;

    // 0x180b48d81: mov r12, qword ptr [rbp - 0x40]
    r12 = v7970;

    // 0x180b48d89: and r9b, al
    r9 = t276;

    // 0x180b48d8c: xor r14, r11
    r14 = t277;

    // 0x180b48d8f: imul r14, rdi
    r14 = t278;

    // 0x180b48d93: xor r14, rsi
    r14 = t279;

    // 0x180b48da5: sete al
    rax = t280;

    // 0x180b48da8: mov rbx, rax
    rbx = v9538;

    // 0x180b48db5: mov rax, r13
    rax = v9258;

    // 0x180b48db8: xor rax, r11
    rax = t281;

    // 0x180b48dbb: imul rax, r11
    rax = t282;

    // 0x180b48dbf: mov rcx, rax
    rcx = v9553;

    // 0x180b48dc2: shr rcx, 0x3c
    rcx = t283;

    // 0x180b48dc6: mov rdi, rax
    rdi = v9553;

    // 0x180b48dc9: shr rdi, 0x20
    rdi = t284;

    // 0x180b48dcd: shr rdi, cl
    rdi = t285;

    // 0x180b48dd0: movzx ecx, r9b
    rcx = t286;

    // 0x180b48dd4: and ebx, ecx
    rbx = t287;

    // 0x180b48dd6: mov r12, rbx
    r12 = v9587;

    // 0x180b48de0: xor rdi, rax
    rdi = t288;

    // 0x180b48de3: imul rdi, r11
    rdi = t289;

    // 0x180b48de7: xor rdi, rsi
    rdi = t290;

    // 0x180b48df1: sub rdi, r8
    rdi = t291;

    // 0x180b48dfb: sub rdi, rdx
    rdi = t292;

    // 0x180b48e08: mov r11, qword ptr [rbp - 0x10]
    r11 = v7815;

    // 0x180b48e0c: mov r9, r11
    r9 = v9665;

    // 0x180b48e0f: xor r9, rax
    r9 = v9663;

    // 0x180b48e16: mov rcx, r9
    rcx = v9676;

    // 0x180b48e1d: mov rsi, r9
    rsi = v9676;

    // 0x180b48e31: add rbx, rdi
    rbx = t293;

    // 0x180b48e45: mov rdi, r11
    rdi = v9665;

    // 0x180b48e48: xor rdi, rax
    rdi = v9726;

    // 0x180b48e4f: mov rcx, rdi
    rcx = v9737;

    // 0x180b48e56: mov r14, rdi
    r14 = v9737;

    // 0x180b48e81: mov rdi, r11
    rdi = v9665;

    // 0x180b48e84: mov r13, r11
    r13 = v9665;

    // 0x180b48e87: xor rdi, rsi
    rdi = v9793;

    // 0x180b48e8e: mov rcx, rdi
    rcx = v9806;

    // 0x180b48e95: mov r9, rdi
    r9 = v9806;

    // 0x180b48eba: mov rsi, rbx
    rsi = v9707;

    // 0x180b48ebd: imul rsi, r12
    rsi = t294;

    // 0x180b48ec8: mov r11, qword ptr [rbp - 0x28]
    r11 = v7673;

    // 0x180b48ecf: lea rdi, [rdx + rsi]
    rdi = t295;

    // 0x180b48ed3: add rdi, r8
    rdi = t296;

    // 0x180b48ee4: sub rsi, rdi
    rsi = t297;

    // 0x180b48f06: mov rdi, r13
    rdi = v9797;

    // 0x180b48f09: mov r8, r13
    r8 = v9797;

    // 0x180b48f0c: xor rdi, rsi
    rdi = v9969;

    // 0x180b48f13: mov rcx, rdi
    rcx = v9982;

    // 0x180b48f1a: mov r9, rdi
    r9 = v9982;

    // 0x180b48f45: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8196;

    // 0x180b48f50: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8356;

    // 0x180b48f54: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8659;

    // 0x180b48f7e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v8814;

    // 0x180b48f85: imul rax, r9
    rax = t298;

    // 0x180b48f93: add rcx, rax
    rcx = t299;

    // 0x180b48f96: mov rsi, qword ptr [rbp - 8]
    rsi = v8069;

    // 0x180b48f9a: imul rcx, rsi
    rcx = v10114;

    // 0x180b48fa2: sub rax, rcx
    rax = t300;

    // 0x180b48faf: add rcx, rax
    rcx = t301;

    // 0x180b48fb2: mov r15, qword ptr [rbp - 0xe8]
    r15 = v9087;

    // 0x180b48fc1: sub rax, rcx
    rax = v10139;

    // 0x180b48fce: add rdx, rax
    rdx = t302;

    // 0x180b48fd1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9411;

    // 0x180b48fd8: imul rdx, rcx
    rdx = v10184;

    // 0x180b48fe3: sub rax, rdx
    rax = t303;

    // 0x180b48ff0: add r12, rax
    r12 = t304;

    // 0x180b48ff3: mov r13, qword ptr [rbp - 0xc8]
    r13 = v9587;

    // 0x180b48ffa: imul r12, r13
    r12 = t305;

    // 0x180b49005: or r13, rcx
    r13 = t306;

    // 0x180b49012: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7600;

    // 0x180b49029: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7615;

    // 0x180b4903f: imul r14, r9
    r14 = t307;

    // 0x180b49043: mov rdx, r9
    rdx = v10106;

    // 0x180b49046: or rdx, rsi
    rdx = t308;

    // 0x180b49049: mov r9, rsi
    r9 = v10122;

    // 0x180b4904c: or rdx, r13
    rdx = t309;

    // 0x180b4904f: or rdx, r15
    rdx = v10308;

    // 0x180b49067: sub rsi, qword ptr [rbp - 0x80]
    rsi = t187;

    // 0x180b49079: or rsi, r15
    rsi = v10157;

    // 0x180b49080: or r15, r9
    r15 = v10306;

    // 0x180b49083: mov r10, r8
    r10 = v9973;

    // 0x180b49098: add rcx, r8
    rcx = v9973;

    // 0x180b490b0: xor r10, r9
    r10 = v10433;

    // 0x180b490b7: mov rcx, r10
    rcx = v10442;

    // 0x180b490be: mov r8, r10
    r8 = v10442;

    // 0x180b490d3: mov rcx, r8
    rcx = v10482;

    // 0x180b490d6: sub rcx, qword ptr [rbp - 0xd0]
    rcx = t310;

    // 0x180b490dd: sub rcx, qword ptr [rbp - 0xd8]
    rcx = t311;

    // 0x180b490e4: sub rcx, qword ptr [rbp - 0x40]
    rcx = t312;

    // 0x180b490e8: mov r10, qword ptr [rbp - 0x30]
    r10 = v9945;

    // 0x180b490ec: sub rcx, r10
    rcx = v10507;

    // 0x180b490f9: add r9, rcx
    r9 = t313;

    // 0x180b490fc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9903;

    // 0x180b49100: add rcx, qword ptr [rbp - 0xa0]
    rcx = t314;

    // 0x180b49107: add rcx, r10
    rcx = v10537;

    // 0x180b49114: add r10, rcx
    r10 = t315;

    // 0x180b49117: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10086;

    // 0x180b49122: add r10, r9
    r10 = v10555;

    // 0x180b4912c: sub r8, r11
    r8 = v10588;

    // 0x180b4913c: sub rax, r12
    rax = t316;

    // 0x180b49149: add r9, rax
    r9 = t317;

    // 0x180b4914c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9932;

    // 0x180b49154: sub rax, r9
    rax = v10614;

    // 0x180b49161: add r12, rax
    r12 = t318;

    // 0x180b49164: mov r8, rcx
    r8 = v10563;

    // 0x180b49173: or r8, rdi
    r8 = v10632;

    // 0x180b4918a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7574;

    // 0x180b4918e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10067;

    // 0x180b49192: sub rcx, rdi
    rcx = v10702;

    // 0x180b49199: imul rdx, rcx
    rdx = t319;

    // 0x180b4919d: mov rbx, rax
    rbx = v10694;

    // 0x180b491a0: sub rbx, rdi
    rbx = v10729;

    // 0x180b491a3: sub rbx, rdx
    rbx = t320;

    // 0x180b491a6: add rdx, rdi
    rdx = v10725;

    // 0x180b491ad: add rbx, rdx
    rbx = v10747;

    // 0x180b491b0: mov r12, qword ptr [rbp - 0xf8]
    r12 = v7442;

    // 0x180b491b7: mov rcx, qword ptr [rbp - 8]
    rcx = v10569;

    // 0x180b491c4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7587;

    // 0x180b491c8: mov rbx, qword ptr [rbp - 0x120]
    rbx = v7719;

    // 0x180b491cf: sub rbx, rdx
    rbx = t321;

    // 0x180b491d2: imul rbx, r13
    rbx = t322;

    // 0x180b491d6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10050;

    // 0x180b491da: sub rcx, rdx
    rcx = t323;

    // 0x180b491dd: add rdx, rbx
    rdx = t324;

    // 0x180b491e0: sub rcx, rbx
    rcx = t325;

    // 0x180b491e7: add rcx, rdx
    rcx = v10819;

    // 0x180b49201: add rax, qword ptr [rbp - 0x110]
    rax = v10694;

    // 0x180b49208: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8117;

    // 0x180b4920c: add rdx, rbx
    rdx = v10872;

    // 0x180b4920f: sub rax, rbx
    rax = t326;

    // 0x180b49212: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10343;

    // 0x180b49216: add rdx, rcx
    rdx = v10874;

    // 0x180b49219: mov rbx, qword ptr [rbp - 0x108]
    rbx = v8142;

    // 0x180b49220: sub rbx, rcx
    rbx = v10900;

    // 0x180b49223: sub rax, rcx
    rax = v10882;

    // 0x180b49226: imul rbx, r13
    rbx = t327;

    // 0x180b4922a: add rdx, rbx
    rdx = t328;

    // 0x180b4922d: sub rax, rbx
    rax = t329;

    // 0x180b49234: add rax, rdx
    rax = v10922;

    // 0x180b4923c: mov rax, qword ptr [rbp - 0x128]
    rax = v7772;

    // 0x180b49243: sub rax, rdi
    rax = v10961;

    // 0x180b4924a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10706;

    // 0x180b4924e: sub rdx, rsi
    rdx = v10975;

    // 0x180b49251: mov rbx, qword ptr [rbp - 0x118]
    rbx = v7813;

    // 0x180b49258: sub rbx, rdi
    rbx = v10985;

    // 0x180b4925b: sub rbx, rsi
    rbx = v10987;

    // 0x180b49262: imul rdx, r13
    rdx = t330;

    // 0x180b49266: add rax, rdx
    rax = v11005;

    // 0x180b49269: sub rbx, rdx
    rbx = t331;

    // 0x180b49270: add rbx, rax
    rbx = v11009;

    // 0x180b49289: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7800;

    // 0x180b49293: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7828;

    // 0x180b4929a: add rsi, rax
    rsi = v11050;

    // 0x180b492a1: or r13, r8
    r13 = v10244;

    // 0x180b492a4: imul r13, rdi
    r13 = t332;

    // 0x180b492a8: add r13, rdx
    r13 = t333;

    // 0x180b492b3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10397;

    // 0x180b492b7: add rcx, rsi
    rcx = v11074;

    // 0x180b492ba: sub rax, rsi
    rax = v11050;

    // 0x180b492c1: add rax, rcx
    rax = v11110;

    // 0x180b492cc: add r11, qword ptr [rbp - 0xa0]
    r11 = v7561;

    // 0x180b492e0: add rax, r10
    rax = v11159;

    // 0x180b492eb: add r14, qword ptr [rbp - 0x90]
    r14 = t334;

    // 0x180b492f2: add r14, qword ptr [rbp - 0x38]
    r14 = t335;

    // 0x180b492f6: add r14, qword ptr [rbp - 0x28]
    r14 = v11194;

    // 0x180b492fa: add r14, qword ptr [rbp - 0xc0]
    r14 = t336;

    // 0x180b49301: add r14, qword ptr [rbp - 0xb0]
    r14 = t337;

    // 0x180b49308: add r14, r9
    r14 = v11218;

    // 0x180b4930b: add r14, qword ptr [rbp - 0x10]
    r14 = v11226;

    // 0x180b49319: add rax, r14
    rax = t338;

    // 0x180b4931c: add rax, qword ptr [rbp - 8]
    rax = t339;

    // 0x180b49327: pop rbp
    rbp = v6573;

    // 0x1803c9bec: mov rsp, r12
    rsp = v10767;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10759;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10839;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10942;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11029;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6673;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6824;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6821;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11089;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7016;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6553;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6818;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6563;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11130;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6573;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6768;

    // 0x18006d4e4: mov r14, r8
    r14 = v11292;

    // 0x18006d4e7: mov r12, rdx
    r12 = v11302;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v11300;

    // 0x18006d4f7: mov rdi, r9
    rdi = v11314;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t340;

    // 0x18006d4fe: mov r8, rdi
    r8 = v11478;

    // 0x18006d501: shr r8, 0x20
    r8 = t341;

    // 0x18006d505: mov rcx, rdi
    rcx = v11478;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t342;

    // 0x18006d50c: shr r8, cl
    r8 = t343;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v9481;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = v6746;

    // 0x18006d52a: mov rcx, rax
    rcx = v11519;

    // 0x18006d52d: sub rcx, r15
    rcx = t344;

    // 0x18006d539: xor rdi, r8
    rdi = t345;

    // 0x18006d53c: imul rdi, rdx
    rdi = t346;

    // 0x18006d540: xor rdi, r9
    rdi = t347;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v11517;

    // 0x18006d54f: sub rcx, r12
    rcx = v11571;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = t348;

    // 0x18006d55b: sub rax, r12
    rax = v11519;

    // 0x18006d568: imul rcx, rdi
    rcx = t349;

    // 0x18006d57b: xor r13, rcx
    r13 = t350;

    // 0x18006d57e: mov rbp, rax
    rbp = v11594;

    // 0x18006d581: mov ecx, r13d
    rcx = t351;

    // 0x18006d591: imul rcx, rdi
    rcx = t352;

    // 0x18006d59f: xor rdx, rcx
    rdx = t353;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v11648;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v11655;

    // 0x18006d5a8: add rbp, rax
    rbp = v11594;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t354;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t355;

    // 0x18006d5c8: imul rax, rdi
    rax = t356;

    // 0x18006d5db: xor rcx, r9
    rcx = t357;

    // 0x18006d5de: xor rcx, rax
    rcx = t358;

    // 0x18006d5eb: imul rax, rdi
    rax = t359;

    // 0x18006d5f6: sub r8, rax
    r8 = t360;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v11701;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t368;
    *(uint8_t*)0x7fff001fee7e = t369;
    *(uint8_t*)0x7fff001fee7d = t370;
    *(uint8_t*)0x7fff001fee7c = t371;
    *(uint8_t*)0x7fff001fee7b = t372;
    *(uint8_t*)0x7fff001fee7a = t373;
    *(uint8_t*)0x7fff001fee79 = t374;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t382;
    *(uint8_t*)0x7fff001feebe = t383;
    *(uint8_t*)0x7fff001feebd = t384;
    *(uint8_t*)0x7fff001feebc = t385;
    *(uint8_t*)0x7fff001feebb = t386;
    *(uint8_t*)0x7fff001feeba = t387;
    *(uint8_t*)0x7fff001feeb9 = t388;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t389;
    *(uint8_t*)0x7fff001feec6 = t390;
    *(uint8_t*)0x7fff001feec5 = t391;
    *(uint8_t*)0x7fff001feec4 = t392;
    *(uint8_t*)0x7fff001feec3 = t393;
    *(uint8_t*)0x7fff001feec2 = t394;
    *(uint8_t*)0x7fff001feec1 = t395;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t396;
    *(uint8_t*)0x7fff001feee6 = t397;
    *(uint8_t*)0x7fff001feee5 = t398;
    *(uint8_t*)0x7fff001feee4 = t399;
    *(uint8_t*)0x7fff001feee3 = t400;
    *(uint8_t*)0x7fff001feee2 = t401;
    *(uint8_t*)0x7fff001feee1 = t402;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t403;
    *(uint8_t*)0x7fff001feefe = t404;
    *(uint8_t*)0x7fff001feefd = t405;
    *(uint8_t*)0x7fff001feefc = t406;
    *(uint8_t*)0x7fff001feefb = t407;
    *(uint8_t*)0x7fff001feefa = t408;
    *(uint8_t*)0x7fff001feef9 = t409;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t410;
    *(uint8_t*)0x7fff001fef0e = t411;
    *(uint8_t*)0x7fff001fef0d = t412;
    *(uint8_t*)0x7fff001fef0c = t413;
    *(uint8_t*)0x7fff001fef0b = t414;
    *(uint8_t*)0x7fff001fef0a = t415;
    *(uint8_t*)0x7fff001fef09 = t416;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t417;
    *(uint8_t*)0x7fff001fef36 = t418;
    *(uint8_t*)0x7fff001fef35 = t419;
    *(uint8_t*)0x7fff001fef34 = t420;
    *(uint8_t*)0x7fff001fef33 = t421;
    *(uint8_t*)0x7fff001fef32 = t422;
    *(uint8_t*)0x7fff001fef31 = t423;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t424;
    *(uint8_t*)0x7fff001fef66 = t425;
    *(uint8_t*)0x7fff001fef65 = t426;
    *(uint8_t*)0x7fff001fef64 = t427;
    *(uint8_t*)0x7fff001fef63 = t428;
    *(uint8_t*)0x7fff001fef62 = t429;
    *(uint8_t*)0x7fff001fef61 = t430;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t431;
    *(uint8_t*)0x7fff001fef7e = t432;
    *(uint8_t*)0x7fff001fef7d = t433;
    *(uint8_t*)0x7fff001fef7c = t434;
    *(uint8_t*)0x7fff001fef7b = t435;
    *(uint8_t*)0x7fff001fef7a = t436;
    *(uint8_t*)0x7fff001fef79 = t437;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t438;
    *(uint8_t*)0x7fff001fefbe = t439;
    *(uint8_t*)0x7fff001fefbd = t440;
    *(uint8_t*)0x7fff001fefbc = t441;
    *(uint8_t*)0x7fff001fefbb = t442;
    *(uint8_t*)0x7fff001fefba = t443;
    *(uint8_t*)0x7fff001fefb9 = t444;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ed9cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c46917: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c46928: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b486e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b486f2: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x180b486fe: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t445;
    *(uint8_t*)0x7fff001fedc6 = t446;
    *(uint8_t*)0x7fff001fedc5 = t447;
    *(uint8_t*)0x7fff001fedc4 = t448;
    *(uint8_t*)0x7fff001fedc3 = t449;
    *(uint8_t*)0x7fff001fedc2 = t450;
    *(uint8_t*)0x7fff001fedc1 = t451;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x180b48707: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t452;
    *(uint8_t*)0x7fff001fedbe = t453;
    *(uint8_t*)0x7fff001fedbd = t454;
    *(uint8_t*)0x7fff001fedbc = t455;
    *(uint8_t*)0x7fff001fedbb = t456;
    *(uint8_t*)0x7fff001fedba = t457;
    *(uint8_t*)0x7fff001fedb9 = t458;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x180b48710: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x180b48760: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x844266fcc30dde;

    // 0x180b48774: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x41558f3fde4ff5aa;

    // 0x180b4877b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2923;

    // 0x180b48789: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x41558f3fde4ff5a9;

    // 0x180b4879d: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v2950;

    // 0x180b487a9: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t459;
    *(uint8_t*)0x7fff001fedae = t460;
    *(uint8_t*)0x7fff001fedad = t461;
    *(uint8_t*)0x7fff001fedac = t462;
    *(uint8_t*)0x7fff001fedab = t463;
    *(uint8_t*)0x7fff001fedaa = t464;
    *(uint8_t*)0x7fff001feda9 = t465;
    *(uint64_t*)0x7fff001feda8 = v2969;

    // 0x180b487c6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t466;
    *(uint8_t*)0x7fff001fed0e = t467;
    *(uint8_t*)0x7fff001fed0d = t468;
    *(uint8_t*)0x7fff001fed0c = t469;
    *(uint8_t*)0x7fff001fed0b = t470;
    *(uint8_t*)0x7fff001fed0a = t471;
    *(uint8_t*)0x7fff001fed09 = t472;
    *(uint64_t*)0x7fff001fed08 = v3003;

    // 0x180b487d5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t473;
    *(uint8_t*)0x7fff001fee06 = t474;
    *(uint8_t*)0x7fff001fee05 = t475;
    *(uint8_t*)0x7fff001fee04 = t476;
    *(uint8_t*)0x7fff001fee03 = t477;
    *(uint8_t*)0x7fff001fee02 = t478;
    *(uint8_t*)0x7fff001fee01 = t479;
    *(uint64_t*)0x7fff001fee00 = v3016;

    // 0x180b487e9: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t480;
    *(uint8_t*)0x7fff001fed06 = t481;
    *(uint8_t*)0x7fff001fed05 = t482;
    *(uint8_t*)0x7fff001fed04 = t483;
    *(uint8_t*)0x7fff001fed03 = t484;
    *(uint8_t*)0x7fff001fed02 = t485;
    *(uint8_t*)0x7fff001fed01 = t486;
    *(uint64_t*)0x7fff001fed00 = v3031;

    // 0x180b48800: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3046;

    // 0x180b4883f: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v3029;

    // 0x180b4888d: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3201;

    // 0x180b48895: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3220;

    // 0x180b48899: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x180b488aa: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t487;
    *(uint8_t*)0x7fff001fedee = t488;
    *(uint8_t*)0x7fff001feded = t489;
    *(uint8_t*)0x7fff001fedec = t490;
    *(uint8_t*)0x7fff001fedeb = t491;
    *(uint8_t*)0x7fff001fedea = t492;
    *(uint8_t*)0x7fff001fede9 = t493;
    *(uint64_t*)0x7fff001fede8 = v3258;

    // 0x180b488ba: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x72b58ee006982d72;

    // 0x180b488ca: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3300;

    // 0x180b488dc: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t494;
    *(uint8_t*)0x7fff001fed26 = t495;
    *(uint8_t*)0x7fff001fed25 = t496;
    *(uint8_t*)0x7fff001fed24 = t497;
    *(uint8_t*)0x7fff001fed23 = t498;
    *(uint8_t*)0x7fff001fed22 = t499;
    *(uint8_t*)0x7fff001fed21 = t500;
    *(uint64_t*)0x7fff001fed20 = v3320;

    // 0x180b488e3: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t501;
    *(uint8_t*)0x7fff001fed1e = t502;
    *(uint8_t*)0x7fff001fed1d = t503;
    *(uint8_t*)0x7fff001fed1c = t504;
    *(uint8_t*)0x7fff001fed1b = t505;
    *(uint8_t*)0x7fff001fed1a = t506;
    *(uint8_t*)0x7fff001fed19 = t507;
    *(uint64_t*)0x7fff001fed18 = v3044;

    // 0x180b488f2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t508;
    *(uint8_t*)0x7fff001fedb6 = t509;
    *(uint8_t*)0x7fff001fedb5 = t510;
    *(uint8_t*)0x7fff001fedb4 = t511;
    *(uint8_t*)0x7fff001fedb3 = t512;
    *(uint8_t*)0x7fff001fedb2 = t513;
    *(uint8_t*)0x7fff001fedb1 = t514;
    *(uint64_t*)0x7fff001fedb0 = v3348;

    // 0x180b48907: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t515;
    *(uint8_t*)0x7fff001fed2e = t516;
    *(uint8_t*)0x7fff001fed2d = t517;
    *(uint8_t*)0x7fff001fed2c = t518;
    *(uint8_t*)0x7fff001fed2b = t519;
    *(uint8_t*)0x7fff001fed2a = t520;
    *(uint8_t*)0x7fff001fed29 = t521;
    *(uint64_t*)0x7fff001fed28 = v3373;

    // 0x180b48932: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t522;
    *(uint8_t*)0x7fff001fedd6 = t523;
    *(uint8_t*)0x7fff001fedd5 = t524;
    *(uint8_t*)0x7fff001fedd4 = t525;
    *(uint8_t*)0x7fff001fedd3 = t526;
    *(uint8_t*)0x7fff001fedd2 = t527;
    *(uint8_t*)0x7fff001fedd1 = t528;
    *(uint64_t*)0x7fff001fedd0 = v3427;

    // 0x180b48936: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x180b48944: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x72b58ee006982d71;

    // 0x180b4897f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x180b489b8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3587;

    // 0x180b48a35: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x180b48abb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3890;

    // 0x180b48aff: cmp r13, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x180b48b3c: and edx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x180b48b41: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t531;
    *(uint8_t*)0x7fff001fed46 = t532;
    *(uint8_t*)0x7fff001fed45 = t533;
    *(uint8_t*)0x7fff001fed44 = t534;
    *(uint8_t*)0x7fff001fed43 = t535;
    *(uint8_t*)0x7fff001fed42 = t536;
    *(uint8_t*)0x7fff001fed41 = t537;
    *(uint64_t*)0x7fff001fed40 = v4045;

    // 0x180b48c1f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6130ca831fe8f185;

    // 0x180b48c30: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4318;

    // 0x180b48d3f: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v4642;

    // 0x180b48d85: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff047 = t538;
    *(uint8_t*)0x7fff001ff046 = t539;
    *(uint8_t*)0x7fff001ff045 = t540;
    *(uint8_t*)0x7fff001ff044 = t541;
    *(uint8_t*)0x7fff001ff043 = t542;
    *(uint8_t*)0x7fff001ff042 = t543;
    *(uint8_t*)0x7fff001ff041 = t544;
    *(uint64_t*)0x7fff001ff040 = v4712;

    // 0x180b48da2: cmp r14, rcx
    *(bytes<0>*)<sym> = t545;

    // 0x180b48dd0: movzx ecx, r9b
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t547;

    // 0x180b48dd4: and ebx, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x180b48dd9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t549;
    *(uint8_t*)0x7fff001fed6e = t550;
    *(uint8_t*)0x7fff001fed6d = t551;
    *(uint8_t*)0x7fff001fed6c = t552;
    *(uint8_t*)0x7fff001fed6b = t553;
    *(uint8_t*)0x7fff001fed6a = t554;
    *(uint8_t*)0x7fff001fed69 = t555;
    *(uint64_t*)0x7fff001fed68 = v4818;

    // 0x180b48dea: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t556;
    *(uint8_t*)0x7fff001fed66 = t557;
    *(uint8_t*)0x7fff001fed65 = t558;
    *(uint8_t*)0x7fff001fed64 = t559;
    *(uint8_t*)0x7fff001fed63 = t560;
    *(uint8_t*)0x7fff001fed62 = t561;
    *(uint8_t*)0x7fff001fed61 = t562;
    *(uint64_t*)0x7fff001fed60 = v4466;

    // 0x180b48df4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t563;
    *(uint8_t*)0x7fff001fed5e = t564;
    *(uint8_t*)0x7fff001fed5d = t565;
    *(uint8_t*)0x7fff001fed5c = t566;
    *(uint8_t*)0x7fff001fed5b = t567;
    *(uint8_t*)0x7fff001fed5a = t568;
    *(uint8_t*)0x7fff001fed59 = t569;
    *(uint64_t*)0x7fff001fed58 = v4659;

    // 0x180b48ea9: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5004;

    // 0x180b48ec1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t570;
    *(uint8_t*)0x7fff001fedf6 = t571;
    *(uint8_t*)0x7fff001fedf5 = t572;
    *(uint8_t*)0x7fff001fedf4 = t573;
    *(uint8_t*)0x7fff001fedf3 = t574;
    *(uint8_t*)0x7fff001fedf2 = t575;
    *(uint8_t*)0x7fff001fedf1 = t576;
    *(uint64_t*)0x7fff001fedf0 = v5106;

    // 0x180b48ed6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t577;
    *(uint8_t*)0x7fff001fedee = t578;
    *(uint8_t*)0x7fff001feded = t579;
    *(uint8_t*)0x7fff001fedec = t580;
    *(uint8_t*)0x7fff001fedeb = t581;
    *(uint8_t*)0x7fff001fedea = t582;
    *(uint8_t*)0x7fff001fede9 = t583;
    *(uint64_t*)0x7fff001fede8 = v5134;

    // 0x180b48eea: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5163;

    // 0x180b48ef2: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t584;
    *(uint8_t*)0x7fff001fee06 = t585;
    *(uint8_t*)0x7fff001fee05 = t586;
    *(uint8_t*)0x7fff001fee04 = t587;
    *(uint8_t*)0x7fff001fee03 = t588;
    *(uint8_t*)0x7fff001fee02 = t589;
    *(uint8_t*)0x7fff001fee01 = t590;
    *(uint64_t*)0x7fff001fee00 = v5176;

    // 0x180b48f3b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdabf4e6bc3df5892;

    // 0x180b48f4c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5281;

    // 0x180b48f5c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5298;

    // 0x180b48f6d: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5317;

    // 0x180b48f9e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t591;
    *(uint8_t*)0x7fff001fedfe = t592;
    *(uint8_t*)0x7fff001fedfd = t593;
    *(uint8_t*)0x7fff001fedfc = t594;
    *(uint8_t*)0x7fff001fedfb = t595;
    *(uint8_t*)0x7fff001fedfa = t596;
    *(uint8_t*)0x7fff001fedf9 = t597;
    *(uint64_t*)0x7fff001fedf8 = v5355;

    // 0x180b48fbd: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5390;

    // 0x180b48fdc: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t598;
    *(uint8_t*)0x7fff001fed76 = t599;
    *(uint8_t*)0x7fff001fed75 = t600;
    *(uint8_t*)0x7fff001fed74 = t601;
    *(uint8_t*)0x7fff001fed73 = t602;
    *(uint8_t*)0x7fff001fed72 = t603;
    *(uint8_t*)0x7fff001fed71 = t604;
    *(uint64_t*)0x7fff001fed70 = v5425;

    // 0x180b48ffe: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t605;
    *(uint8_t*)0x7fff001fed86 = t606;
    *(uint8_t*)0x7fff001fed85 = t607;
    *(uint8_t*)0x7fff001fed84 = t608;
    *(uint8_t*)0x7fff001fed83 = t609;
    *(uint8_t*)0x7fff001fed82 = t610;
    *(uint8_t*)0x7fff001fed81 = t611;
    *(uint64_t*)0x7fff001fed80 = v5460;

    // 0x180b4906f: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5574;

    // 0x180b4909b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5628;

    // 0x180b4909f: sub qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x180b49125: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t612;
    *(uint8_t*)0x7fff001fee2e = t613;
    *(uint8_t*)0x7fff001fee2d = t614;
    *(uint8_t*)0x7fff001fee2c = t615;
    *(uint8_t*)0x7fff001fee2b = t616;
    *(uint8_t*)0x7fff001fee2a = t617;
    *(uint8_t*)0x7fff001fee29 = t618;
    *(uint64_t*)0x7fff001fee28 = v5800;

    // 0x180b4916f: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5893;

    // 0x180b49195: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t619;
    *(uint8_t*)0x7fff001fedc6 = t620;
    *(uint8_t*)0x7fff001fedc5 = t621;
    *(uint8_t*)0x7fff001fedc4 = t622;
    *(uint8_t*)0x7fff001fedc3 = t623;
    *(uint8_t*)0x7fff001fedc2 = t624;
    *(uint8_t*)0x7fff001fedc1 = t625;
    *(uint64_t*)0x7fff001fedc0 = v5937;

    // 0x180b491bb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t626;
    *(uint8_t*)0x7fff001fee46 = t627;
    *(uint8_t*)0x7fff001fee45 = t628;
    *(uint8_t*)0x7fff001fee44 = t629;
    *(uint8_t*)0x7fff001fee43 = t630;
    *(uint8_t*)0x7fff001fee42 = t631;
    *(uint8_t*)0x7fff001fee41 = t632;
    *(uint64_t*)0x7fff001fee40 = v6000;

    // 0x180b491bf: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t633;
    *(uint8_t*)0x7fff001fee4e = t634;
    *(uint8_t*)0x7fff001fee4d = t635;
    *(uint8_t*)0x7fff001fee4c = t636;
    *(uint8_t*)0x7fff001fee4b = t637;
    *(uint8_t*)0x7fff001fee4a = t638;
    *(uint8_t*)0x7fff001fee49 = t639;
    *(uint64_t*)0x7fff001fee48 = v5990;

    // 0x180b491ea: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t640;
    *(uint8_t*)0x7fff001fee7e = t641;
    *(uint8_t*)0x7fff001fee7d = t642;
    *(uint8_t*)0x7fff001fee7c = t643;
    *(uint8_t*)0x7fff001fee7b = t644;
    *(uint8_t*)0x7fff001fee7a = t645;
    *(uint8_t*)0x7fff001fee79 = t646;
    *(uint64_t*)0x7fff001fee78 = v6070;

    // 0x180b49237: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t647;
    *(uint8_t*)0x7fff001feebe = t648;
    *(uint8_t*)0x7fff001feebd = t649;
    *(uint8_t*)0x7fff001feebc = t650;
    *(uint8_t*)0x7fff001feebb = t651;
    *(uint8_t*)0x7fff001feeba = t652;
    *(uint8_t*)0x7fff001feeb9 = t653;
    *(uint64_t*)0x7fff001feeb8 = v6173;

    // 0x180b49273: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t654;
    *(uint8_t*)0x7fff001feec6 = t655;
    *(uint8_t*)0x7fff001feec5 = t656;
    *(uint8_t*)0x7fff001feec4 = t657;
    *(uint8_t*)0x7fff001feec3 = t658;
    *(uint8_t*)0x7fff001feec2 = t659;
    *(uint8_t*)0x7fff001feec1 = t660;
    *(uint64_t*)0x7fff001feec0 = v6260;

    // 0x180b492ab: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t661;
    *(uint8_t*)0x7fff001fef0e = t662;
    *(uint8_t*)0x7fff001fef0d = t663;
    *(uint8_t*)0x7fff001fef0c = t664;
    *(uint8_t*)0x7fff001fef0b = t665;
    *(uint8_t*)0x7fff001fef0a = t666;
    *(uint8_t*)0x7fff001fef09 = t667;
    *(uint64_t*)0x7fff001fef08 = v6320;

    // 0x180b492c4: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6361;

    // 0x180b492e3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6398;

    // 0x18003a79a: push r15
    *(uint8_t*)0x7fff001feff7 = t668;
    *(uint8_t*)0x7fff001feff6 = t669;
    *(uint8_t*)0x7fff001feff5 = t670;
    *(uint8_t*)0x7fff001feff4 = t671;
    *(uint8_t*)0x7fff001feff3 = t672;
    *(uint8_t*)0x7fff001feff2 = t673;
    *(uint8_t*)0x7fff001feff1 = t674;
    *(uint64_t*)0x7fff001feff0 = v6539;

    // 0x18003a79c: push r14
    *(uint8_t*)0x7fff001fefef = t675;
    *(uint8_t*)0x7fff001fefee = t676;
    *(uint8_t*)0x7fff001fefed = t677;
    *(uint8_t*)0x7fff001fefec = t678;
    *(uint8_t*)0x7fff001fefeb = t679;
    *(uint8_t*)0x7fff001fefea = t680;
    *(uint8_t*)0x7fff001fefe9 = t681;
    *(uint64_t*)0x7fff001fefe8 = v6543;

    // 0x18003a79e: push rsi
    *(uint8_t*)0x7fff001fefe7 = t682;
    *(uint8_t*)0x7fff001fefe6 = t683;
    *(uint8_t*)0x7fff001fefe5 = t684;
    *(uint8_t*)0x7fff001fefe4 = t685;
    *(uint8_t*)0x7fff001fefe3 = t686;
    *(uint8_t*)0x7fff001fefe2 = t687;
    *(uint8_t*)0x7fff001fefe1 = t688;
    *(uint64_t*)0x7fff001fefe0 = v6559;

    // 0x18003a79f: push rdi
    *(uint8_t*)0x7fff001fefdf = t689;
    *(uint8_t*)0x7fff001fefde = t690;
    *(uint8_t*)0x7fff001fefdd = t691;
    *(uint8_t*)0x7fff001fefdc = t692;
    *(uint8_t*)0x7fff001fefdb = t693;
    *(uint8_t*)0x7fff001fefda = t694;
    *(uint8_t*)0x7fff001fefd9 = t695;
    *(uint64_t*)0x7fff001fefd8 = v6517;

    // 0x18003a7a0: push rbx
    *(uint8_t*)0x7fff001fefd7 = t696;
    *(uint8_t*)0x7fff001fefd6 = t697;
    *(uint8_t*)0x7fff001fefd5 = t698;
    *(uint8_t*)0x7fff001fefd4 = t699;
    *(uint8_t*)0x7fff001fefd3 = t700;
    *(uint8_t*)0x7fff001fefd2 = t701;
    *(uint8_t*)0x7fff001fefd1 = t702;
    *(uint64_t*)0x7fff001fefd0 = v6551;

    // 0x18003a7dd: cmp rbx, r14
    *(bytes<0>*)<sym> = v6663;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t703;

    // 0x18003a897: mov qword ptr [rsi + 8], r14
    *(uint8_t*)0x7fff001ff047 = t704;
    *(uint8_t*)0x7fff001ff046 = t705;
    *(uint8_t*)0x7fff001ff045 = t706;
    *(uint8_t*)0x7fff001ff044 = t707;
    *(uint8_t*)0x7fff001ff043 = t708;
    *(uint8_t*)0x7fff001ff042 = t709;
    *(uint8_t*)0x7fff001ff041 = t710;
    *(uint64_t*)0x7fff001ff040 = v6746;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t711;
    *(uint8_t*)0x7fff001fee4e = t712;
    *(uint8_t*)0x7fff001fee4d = t713;
    *(uint8_t*)0x7fff001fee4c = t714;
    *(uint8_t*)0x7fff001fee4b = t715;
    *(uint8_t*)0x7fff001fee4a = t716;
    *(uint8_t*)0x7fff001fee49 = t717;
    *(uint64_t*)0x7fff001fee48 = v6815;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6766;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6878;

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
    *(uint8_t*)0x7fff001fee7f = t718;
    *(uint8_t*)0x7fff001fee7e = t719;
    *(uint8_t*)0x7fff001fee7d = t720;
    *(uint8_t*)0x7fff001fee7c = t721;
    *(uint8_t*)0x7fff001fee7b = t722;
    *(uint8_t*)0x7fff001fee7a = t723;
    *(uint8_t*)0x7fff001fee79 = t724;
    *(uint64_t*)0x7fff001fee78 = v6752;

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
    *(uint64_t*)0x7fff001fee28 = v6892;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t725;
    *(uint8_t*)0x7fff001fee26 = t726;
    *(uint8_t*)0x7fff001fee25 = t727;
    *(uint8_t*)0x7fff001fee24 = t728;
    *(uint8_t*)0x7fff001fee23 = t729;
    *(uint8_t*)0x7fff001fee22 = t730;
    *(uint8_t*)0x7fff001fee21 = t731;
    *(uint64_t*)0x7fff001fee20 = v6812;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7003;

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
    *(uint64_t*)0x7fff001feeb8 = v6748;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t732;
    *(uint8_t*)0x7fff001feec6 = t733;
    *(uint8_t*)0x7fff001feec5 = t734;
    *(uint8_t*)0x7fff001feec4 = t735;
    *(uint8_t*)0x7fff001feec3 = t736;
    *(uint8_t*)0x7fff001feec2 = t737;
    *(uint8_t*)0x7fff001feec1 = t738;
    *(uint64_t*)0x7fff001feec0 = v6750;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t739;
    *(uint8_t*)0x7fff001feece = t740;
    *(uint8_t*)0x7fff001feecd = t741;
    *(uint8_t*)0x7fff001feecc = t742;
    *(uint8_t*)0x7fff001feecb = t743;
    *(uint8_t*)0x7fff001feeca = t744;
    *(uint8_t*)0x7fff001feec9 = t745;
    *(uint64_t*)0x7fff001feec8 = v6673;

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
    *(uint8_t*)0x7fff001feee7 = t746;
    *(uint8_t*)0x7fff001feee6 = t747;
    *(uint8_t*)0x7fff001feee5 = t748;
    *(uint8_t*)0x7fff001feee4 = t749;
    *(uint8_t*)0x7fff001feee3 = t750;
    *(uint8_t*)0x7fff001feee2 = t751;
    *(uint8_t*)0x7fff001feee1 = t752;
    *(uint64_t*)0x7fff001feee0 = v6824;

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
    *(uint8_t*)0x7fff001feeff = t753;
    *(uint8_t*)0x7fff001feefe = t754;
    *(uint8_t*)0x7fff001feefd = t755;
    *(uint8_t*)0x7fff001feefc = t756;
    *(uint8_t*)0x7fff001feefb = t757;
    *(uint8_t*)0x7fff001feefa = t758;
    *(uint8_t*)0x7fff001feef9 = t759;
    *(uint64_t*)0x7fff001feef8 = v6821;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7019;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7167;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v6782;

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
    *(uint8_t*)0x7fff001fef37 = t760;
    *(uint8_t*)0x7fff001fef36 = t761;
    *(uint8_t*)0x7fff001fef35 = t762;
    *(uint8_t*)0x7fff001fef34 = t763;
    *(uint8_t*)0x7fff001fef33 = t764;
    *(uint8_t*)0x7fff001fef32 = t765;
    *(uint8_t*)0x7fff001fef31 = t766;
    *(uint64_t*)0x7fff001fef30 = v7016;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6553;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t767;
    *(uint8_t*)0x7fff001fef66 = t768;
    *(uint8_t*)0x7fff001fef65 = t769;
    *(uint8_t*)0x7fff001fef64 = t770;
    *(uint8_t*)0x7fff001fef63 = t771;
    *(uint8_t*)0x7fff001fef62 = t772;
    *(uint8_t*)0x7fff001fef61 = t773;
    *(uint64_t*)0x7fff001fef60 = v6818;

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
    *(uint8_t*)0x7fff001fef7f = t774;
    *(uint8_t*)0x7fff001fef7e = t775;
    *(uint8_t*)0x7fff001fef7d = t776;
    *(uint8_t*)0x7fff001fef7c = t777;
    *(uint8_t*)0x7fff001fef7b = t778;
    *(uint8_t*)0x7fff001fef7a = t779;
    *(uint8_t*)0x7fff001fef79 = t780;
    *(uint64_t*)0x7fff001fef78 = v6563;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v7180;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t781;
    *(uint8_t*)0x7fff001fefbe = t782;
    *(uint8_t*)0x7fff001fefbd = t783;
    *(uint8_t*)0x7fff001fefbc = t784;
    *(uint8_t*)0x7fff001fefbb = t785;
    *(uint8_t*)0x7fff001fefba = t786;
    *(uint8_t*)0x7fff001fefb9 = t787;
    *(uint64_t*)0x7fff001fefb8 = v6573;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6768;

    // 0x1803c3e2c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7446;

    // 0x1801e0fd8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7479;

    // 0x1801e0fe9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7500;

    // 0x180b486e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t781;
    *(uint8_t*)0x7fff001fee36 = t782;
    *(uint8_t*)0x7fff001fee35 = t783;
    *(uint8_t*)0x7fff001fee34 = t784;
    *(uint8_t*)0x7fff001fee33 = t785;
    *(uint8_t*)0x7fff001fee32 = t786;
    *(uint8_t*)0x7fff001fee31 = t787;
    *(uint64_t*)0x7fff001fee30 = v6573;

    // 0x180b486f2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xac;
    *(uint8_t*)0x7fff001fed96 = 0x13;
    *(uint8_t*)0x7fff001fed95 = 0xeb;
    *(uint8_t*)0x7fff001fed94 = 0x99;
    *(uint8_t*)0x7fff001fed93 = 0xf1;
    *(uint8_t*)0x7fff001fed92 = 0x11;
    *(uint8_t*)0x7fff001fed91 = 0x6c;
    *(uint64_t*)0x7fff001fed90 = v7561;

    // 0x180b486fe: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t788;
    *(uint8_t*)0x7fff001fedc6 = t789;
    *(uint8_t*)0x7fff001fedc5 = t790;
    *(uint8_t*)0x7fff001fedc4 = t791;
    *(uint8_t*)0x7fff001fedc3 = t792;
    *(uint8_t*)0x7fff001fedc2 = t793;
    *(uint8_t*)0x7fff001fedc1 = t794;
    *(uint64_t*)0x7fff001fedc0 = v7574;

    // 0x180b48707: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t795;
    *(uint8_t*)0x7fff001fedbe = t796;
    *(uint8_t*)0x7fff001fedbd = t797;
    *(uint8_t*)0x7fff001fedbc = t798;
    *(uint8_t*)0x7fff001fedbb = t799;
    *(uint8_t*)0x7fff001fedba = t800;
    *(uint8_t*)0x7fff001fedb9 = t801;
    *(uint64_t*)0x7fff001fedb8 = v7587;

    // 0x180b48710: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v7600;

    // 0x180b48760: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xf0989e87b93d5f24;

    // 0x180b48774: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x3169eb609aca46f0;

    // 0x180b4877b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7692;

    // 0x180b48789: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x3169eb609aca46ef;

    // 0x180b4879d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7719;

    // 0x180b487a9: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7738;

    // 0x180b487c6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t802;
    *(uint8_t*)0x7fff001fed0e = t803;
    *(uint8_t*)0x7fff001fed0d = t804;
    *(uint8_t*)0x7fff001fed0c = t805;
    *(uint8_t*)0x7fff001fed0b = t806;
    *(uint8_t*)0x7fff001fed0a = t807;
    *(uint8_t*)0x7fff001fed09 = t808;
    *(uint64_t*)0x7fff001fed08 = v7772;

    // 0x180b487d5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t809;
    *(uint8_t*)0x7fff001fee06 = t810;
    *(uint8_t*)0x7fff001fee05 = t811;
    *(uint8_t*)0x7fff001fee04 = t812;
    *(uint8_t*)0x7fff001fee03 = t813;
    *(uint8_t*)0x7fff001fee02 = t814;
    *(uint8_t*)0x7fff001fee01 = t815;
    *(uint64_t*)0x7fff001fee00 = v7785;

    // 0x180b487e9: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x80;
    *(uint8_t*)0x7fff001fed02 = 0x29;
    *(uint8_t*)0x7fff001fed01 = 0x1f;
    *(uint64_t*)0x7fff001fed00 = v7800;

    // 0x180b48800: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7815;

    // 0x180b4883f: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v7798;

    // 0x180b4888d: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v7970;

    // 0x180b48895: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7989;

    // 0x180b48899: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v7828;

    // 0x180b488aa: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v8027;

    // 0x180b488ba: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x62c9eb00c3127eb8;

    // 0x180b488ca: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v8069;

    // 0x180b488dc: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8089;

    // 0x180b488e3: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t816;
    *(uint8_t*)0x7fff001fed1e = t817;
    *(uint8_t*)0x7fff001fed1d = t818;
    *(uint8_t*)0x7fff001fed1c = t819;
    *(uint8_t*)0x7fff001fed1b = t820;
    *(uint8_t*)0x7fff001fed1a = t821;
    *(uint8_t*)0x7fff001fed19 = t822;
    *(uint64_t*)0x7fff001fed18 = v7813;

    // 0x180b488f2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t823;
    *(uint8_t*)0x7fff001fedb6 = t824;
    *(uint8_t*)0x7fff001fedb5 = t825;
    *(uint8_t*)0x7fff001fedb4 = t826;
    *(uint8_t*)0x7fff001fedb3 = t827;
    *(uint8_t*)0x7fff001fedb2 = t828;
    *(uint8_t*)0x7fff001fedb1 = t829;
    *(uint64_t*)0x7fff001fedb0 = v8117;

    // 0x180b48907: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t830;
    *(uint8_t*)0x7fff001fed2e = t831;
    *(uint8_t*)0x7fff001fed2d = t832;
    *(uint8_t*)0x7fff001fed2c = t833;
    *(uint8_t*)0x7fff001fed2b = t834;
    *(uint8_t*)0x7fff001fed2a = t835;
    *(uint8_t*)0x7fff001fed29 = t836;
    *(uint64_t*)0x7fff001fed28 = v8142;

    // 0x180b48932: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8196;

    // 0x180b48936: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7673;

    // 0x180b48944: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x62c9eb00c3127eb7;

    // 0x180b4897f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v7615;

    // 0x180b489b8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8356;

    // 0x180b48a35: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v7442;

    // 0x180b48abb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8659;

    // 0x180b48aff: cmp r13, rcx
    *(bytes<0>*)<sym> = t837;

    // 0x180b48b3c: and edx, eax
    *(bytes<0>*)<sym> = t838;

    // 0x180b48b41: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t839;
    *(uint8_t*)0x7fff001fed46 = t840;
    *(uint8_t*)0x7fff001fed45 = t841;
    *(uint8_t*)0x7fff001fed44 = t842;
    *(uint8_t*)0x7fff001fed43 = t843;
    *(uint8_t*)0x7fff001fed42 = t844;
    *(uint8_t*)0x7fff001fed41 = t845;
    *(uint64_t*)0x7fff001fed40 = v8814;

    // 0x180b48c1f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6130ca831fe8f185;

    // 0x180b48c30: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9087;

    // 0x180b48d3f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9411;

    // 0x180b48d85: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v9481;

    // 0x180b48da2: cmp r14, rcx
    *(bytes<0>*)<sym> = t846;

    // 0x180b48dd0: movzx ecx, r9b
    *(bytes<0>*)<sym> = t847;
    *(bytes<0>*)<sym> = t848;

    // 0x180b48dd4: and ebx, ecx
    *(bytes<0>*)<sym> = t849;

    // 0x180b48dd9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t850;
    *(uint8_t*)0x7fff001fed6e = t851;
    *(uint8_t*)0x7fff001fed6d = t852;
    *(uint8_t*)0x7fff001fed6c = t853;
    *(uint8_t*)0x7fff001fed6b = t854;
    *(uint8_t*)0x7fff001fed6a = t855;
    *(uint8_t*)0x7fff001fed69 = t856;
    *(uint64_t*)0x7fff001fed68 = v9587;

    // 0x180b48dea: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t857;
    *(uint8_t*)0x7fff001fed66 = t858;
    *(uint8_t*)0x7fff001fed65 = t859;
    *(uint8_t*)0x7fff001fed64 = t860;
    *(uint8_t*)0x7fff001fed63 = t861;
    *(uint8_t*)0x7fff001fed62 = t862;
    *(uint8_t*)0x7fff001fed61 = t863;
    *(uint64_t*)0x7fff001fed60 = v9235;

    // 0x180b48df4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t864;
    *(uint8_t*)0x7fff001fed5e = t865;
    *(uint8_t*)0x7fff001fed5d = t866;
    *(uint8_t*)0x7fff001fed5c = t867;
    *(uint8_t*)0x7fff001fed5b = t868;
    *(uint8_t*)0x7fff001fed5a = t869;
    *(uint8_t*)0x7fff001fed59 = t870;
    *(uint64_t*)0x7fff001fed58 = v9428;

    // 0x180b48ea9: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xc9;
    *(uint8_t*)0x7fff001fee16 = 0x3f;
    *(uint8_t*)0x7fff001fee15 = 0xb9;
    *(uint8_t*)0x7fff001fee14 = 0x53;
    *(uint8_t*)0x7fff001fee13 = 0x90;
    *(uint8_t*)0x7fff001fee12 = 0x78;
    *(uint8_t*)0x7fff001fee11 = 0x2f;
    *(uint64_t*)0x7fff001fee10 = v9773;

    // 0x180b48ec1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t871;
    *(uint8_t*)0x7fff001fedf6 = t872;
    *(uint8_t*)0x7fff001fedf5 = t873;
    *(uint8_t*)0x7fff001fedf4 = t874;
    *(uint8_t*)0x7fff001fedf3 = t875;
    *(uint8_t*)0x7fff001fedf2 = t876;
    *(uint8_t*)0x7fff001fedf1 = t877;
    *(uint64_t*)0x7fff001fedf0 = v9875;

    // 0x180b48ed6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t878;
    *(uint8_t*)0x7fff001fedee = t879;
    *(uint8_t*)0x7fff001feded = t880;
    *(uint8_t*)0x7fff001fedec = t881;
    *(uint8_t*)0x7fff001fedeb = t882;
    *(uint8_t*)0x7fff001fedea = t883;
    *(uint8_t*)0x7fff001fede9 = t884;
    *(uint64_t*)0x7fff001fede8 = v9903;

    // 0x180b48eea: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9932;

    // 0x180b48ef2: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9945;

    // 0x180b48f3b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdabf4e6bc3df5892;

    // 0x180b48f4c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10050;

    // 0x180b48f5c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10067;

    // 0x180b48f6d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10086;

    // 0x180b48f9e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t885;
    *(uint8_t*)0x7fff001fedfe = t886;
    *(uint8_t*)0x7fff001fedfd = t887;
    *(uint8_t*)0x7fff001fedfc = t888;
    *(uint8_t*)0x7fff001fedfb = t889;
    *(uint8_t*)0x7fff001fedfa = t890;
    *(uint8_t*)0x7fff001fedf9 = t891;
    *(uint64_t*)0x7fff001fedf8 = v10124;

    // 0x180b48fbd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10159;

    // 0x180b48fdc: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t892;
    *(uint8_t*)0x7fff001fed76 = t893;
    *(uint8_t*)0x7fff001fed75 = t894;
    *(uint8_t*)0x7fff001fed74 = t895;
    *(uint8_t*)0x7fff001fed73 = t896;
    *(uint8_t*)0x7fff001fed72 = t897;
    *(uint8_t*)0x7fff001fed71 = t898;
    *(uint64_t*)0x7fff001fed70 = v10194;

    // 0x180b48ffe: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t899;
    *(uint8_t*)0x7fff001fed86 = t900;
    *(uint8_t*)0x7fff001fed85 = t901;
    *(uint8_t*)0x7fff001fed84 = t902;
    *(uint8_t*)0x7fff001fed83 = t903;
    *(uint8_t*)0x7fff001fed82 = t904;
    *(uint8_t*)0x7fff001fed81 = t905;
    *(uint64_t*)0x7fff001fed80 = v10229;

    // 0x180b4906f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10343;

    // 0x180b4909b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10397;

    // 0x180b4909f: sub qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7828;

    // 0x180b49125: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t906;
    *(uint8_t*)0x7fff001fee2e = t907;
    *(uint8_t*)0x7fff001fee2d = t908;
    *(uint8_t*)0x7fff001fee2c = t909;
    *(uint8_t*)0x7fff001fee2b = t910;
    *(uint8_t*)0x7fff001fee2a = t911;
    *(uint8_t*)0x7fff001fee29 = t912;
    *(uint64_t*)0x7fff001fee28 = v10569;

    // 0x180b4916f: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10662;

    // 0x180b49195: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t913;
    *(uint8_t*)0x7fff001fedc6 = t914;
    *(uint8_t*)0x7fff001fedc5 = t915;
    *(uint8_t*)0x7fff001fedc4 = t916;
    *(uint8_t*)0x7fff001fedc3 = t917;
    *(uint8_t*)0x7fff001fedc2 = t918;
    *(uint8_t*)0x7fff001fedc1 = t919;
    *(uint64_t*)0x7fff001fedc0 = v10706;

    // 0x180b491bb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t920;
    *(uint8_t*)0x7fff001fee46 = t921;
    *(uint8_t*)0x7fff001fee45 = t922;
    *(uint8_t*)0x7fff001fee44 = t923;
    *(uint8_t*)0x7fff001fee43 = t924;
    *(uint8_t*)0x7fff001fee42 = t925;
    *(uint8_t*)0x7fff001fee41 = t926;
    *(uint64_t*)0x7fff001fee40 = v10769;

    // 0x180b491bf: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t927;
    *(uint8_t*)0x7fff001fee4e = t928;
    *(uint8_t*)0x7fff001fee4d = t929;
    *(uint8_t*)0x7fff001fee4c = t930;
    *(uint8_t*)0x7fff001fee4b = t931;
    *(uint8_t*)0x7fff001fee4a = t932;
    *(uint8_t*)0x7fff001fee49 = t933;
    *(uint64_t*)0x7fff001fee48 = v10759;

    // 0x180b491ea: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t934;
    *(uint8_t*)0x7fff001fee7e = t935;
    *(uint8_t*)0x7fff001fee7d = t936;
    *(uint8_t*)0x7fff001fee7c = t937;
    *(uint8_t*)0x7fff001fee7b = t938;
    *(uint8_t*)0x7fff001fee7a = t939;
    *(uint8_t*)0x7fff001fee79 = t940;
    *(uint64_t*)0x7fff001fee78 = v10839;

    // 0x180b49237: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t941;
    *(uint8_t*)0x7fff001feebe = t942;
    *(uint8_t*)0x7fff001feebd = t943;
    *(uint8_t*)0x7fff001feebc = t944;
    *(uint8_t*)0x7fff001feebb = t945;
    *(uint8_t*)0x7fff001feeba = t946;
    *(uint8_t*)0x7fff001feeb9 = t947;
    *(uint64_t*)0x7fff001feeb8 = v10942;

    // 0x180b49273: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t948;
    *(uint8_t*)0x7fff001feec6 = t949;
    *(uint8_t*)0x7fff001feec5 = t950;
    *(uint8_t*)0x7fff001feec4 = t951;
    *(uint8_t*)0x7fff001feec3 = t952;
    *(uint8_t*)0x7fff001feec2 = t953;
    *(uint8_t*)0x7fff001feec1 = t954;
    *(uint64_t*)0x7fff001feec0 = v11029;

    // 0x180b492ab: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t955;
    *(uint8_t*)0x7fff001fef0e = t956;
    *(uint8_t*)0x7fff001fef0d = t957;
    *(uint8_t*)0x7fff001fef0c = t958;
    *(uint8_t*)0x7fff001fef0b = t959;
    *(uint8_t*)0x7fff001fef0a = t960;
    *(uint8_t*)0x7fff001fef09 = t961;
    *(uint64_t*)0x7fff001fef08 = v11089;

    // 0x180b492c4: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v11130;

    // 0x180b492e3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11167;

    // 0x1803c9bef: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x1803c9bf4;

    // 0x1803c9bfc: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x1803c9c01;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t962;
    *(uint8_t*)0x7fff001feff6 = t963;
    *(uint8_t*)0x7fff001feff5 = t964;
    *(uint8_t*)0x7fff001feff4 = t965;
    *(uint8_t*)0x7fff001feff3 = t966;
    *(uint8_t*)0x7fff001feff2 = t967;
    *(uint8_t*)0x7fff001feff1 = t968;
    *(uint64_t*)0x7fff001feff0 = v11308;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t969;
    *(uint8_t*)0x7fff001fefee = t970;
    *(uint8_t*)0x7fff001fefed = t971;
    *(uint8_t*)0x7fff001fefec = t972;
    *(uint8_t*)0x7fff001fefeb = t973;
    *(uint8_t*)0x7fff001fefea = t974;
    *(uint8_t*)0x7fff001fefe9 = t975;
    *(uint64_t*)0x7fff001fefe8 = v11312;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t976;
    *(uint8_t*)0x7fff001fefe6 = t977;
    *(uint8_t*)0x7fff001fefe5 = t978;
    *(uint8_t*)0x7fff001fefe4 = t979;
    *(uint8_t*)0x7fff001fefe3 = t980;
    *(uint8_t*)0x7fff001fefe2 = t981;
    *(uint8_t*)0x7fff001fefe1 = t982;
    *(uint64_t*)0x7fff001fefe0 = v11332;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11322;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t983;
    *(uint8_t*)0x7fff001fefd6 = t984;
    *(uint8_t*)0x7fff001fefd5 = t985;
    *(uint8_t*)0x7fff001fefd4 = t986;
    *(uint8_t*)0x7fff001fefd3 = t987;
    *(uint8_t*)0x7fff001fefd2 = t988;
    *(uint8_t*)0x7fff001fefd1 = t989;
    *(uint64_t*)0x7fff001fefd0 = v11328;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t990;
    *(uint8_t*)0x7fff001fefce = t991;
    *(uint8_t*)0x7fff001fefcd = t992;
    *(uint8_t*)0x7fff001fefcc = t993;
    *(uint8_t*)0x7fff001fefcb = t994;
    *(uint8_t*)0x7fff001fefca = t995;
    *(uint8_t*)0x7fff001fefc9 = t996;
    *(uint64_t*)0x7fff001fefc8 = v11286;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t997;
    *(uint8_t*)0x7fff001fefc6 = t998;
    *(uint8_t*)0x7fff001fefc5 = t999;
    *(uint8_t*)0x7fff001fefc4 = t1000;
    *(uint8_t*)0x7fff001fefc3 = t1001;
    *(uint8_t*)0x7fff001fefc2 = t1002;
    *(uint8_t*)0x7fff001fefc1 = t1003;
    *(uint64_t*)0x7fff001fefc0 = v11342;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t1004;
    *(uint8_t*)0x7fff001fefbe = t1005;
    *(uint8_t*)0x7fff001fefbd = t1006;
    *(uint8_t*)0x7fff001fefbc = t1007;
    *(uint8_t*)0x7fff001fefbb = t1008;
    *(uint8_t*)0x7fff001fefba = t1009;
    *(uint8_t*)0x7fff001fefb9 = t1010;
    *(uint64_t*)0x7fff001fefb8 = v11320;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v11468;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = t1011;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t1012;
    *(uint8_t*)0x7fff001fefb6 = t1013;
    *(uint8_t*)0x7fff001fefb5 = t1014;
    *(uint8_t*)0x7fff001fefb4 = t1015;
    *(uint8_t*)0x7fff001fefb3 = t1016;
    *(uint8_t*)0x7fff001fefb2 = t1017;
    *(uint8_t*)0x7fff001fefb1 = t1018;
    *(uint64_t*)0x7fff001fefb0 = v11470;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = t1019;
    *(uint8_t*)0x7fff001fef9e = t1020;
    *(uint8_t*)0x7fff001fef9d = t1021;
    *(uint8_t*)0x7fff001fef9c = t1022;
    *(uint8_t*)0x7fff001fef9b = t1023;
    *(uint8_t*)0x7fff001fef9a = t1024;
    *(uint8_t*)0x7fff001fef99 = t1025;
    *(uint64_t*)0x7fff001fef98 = v11573;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v11515;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t1026;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t1027;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t1028;
    *(uint8_t*)0x7fff001fefae = t1029;
    *(uint8_t*)0x7fff001fefad = t1030;
    *(uint8_t*)0x7fff001fefac = t1031;
    *(uint8_t*)0x7fff001fefab = t1032;
    *(uint8_t*)0x7fff001fefaa = t1033;
    *(uint8_t*)0x7fff001fefa9 = t1034;
    *(uint64_t*)0x7fff001fefa8 = v11592;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t1035;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1036;
    *(uint8_t*)0x7fff001fefa6 = t1037;
    *(uint8_t*)0x7fff001fefa5 = t1038;
    *(uint8_t*)0x7fff001fefa4 = t1039;
    *(uint8_t*)0x7fff001fefa3 = t1040;
    *(uint8_t*)0x7fff001fefa2 = t1041;
    *(uint8_t*)0x7fff001fefa1 = t1042;
    *(uint64_t*)0x7fff001fefa0 = v11314;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efa9e0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;
```
