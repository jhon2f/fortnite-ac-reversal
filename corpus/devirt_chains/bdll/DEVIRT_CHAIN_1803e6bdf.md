# Devirtualized pseudocode — chain bdll_1803e6bdf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e6bdf` |
| seed | `0x8db9b9313d214a63` |
| insns_emulated | `1319` |
| expected_insns | `1258` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803c2bd7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1141 |
| raw mem_writes | 1641 |
| stmts after lifting | 2782 |
| constant-only writes before fold | 1450 |
| constant-only writes after fold  | 1450 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1014 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2792 >> 0x1e)
    t2 = (v3470 ^ v3468)
    t3 = (v3472 * v3468)
    t4 = (v3483 >> 0x3c)
    t5 = (v3492 >> 0x20)
    t6 = (v3494 >> (zext<64>(extract<7:0>(v3485)) & 0x3f))
    t7 = (v3501 ^ v3479)
    t8 = (v3508 * v3468)
    t9 = (v3521 ^ v3519)
   t10 = (v3523 * v3519)
   t11 = (v3534 >> 0x3c)
   t12 = (v3543 >> 0x20)
   t13 = (v3545 >> (zext<64>(extract<7:0>(v3536)) & 0x3f))
   t14 = (v3552 ^ v3530)
   t15 = (v3559 * v3519)
   t16 = (v3566 ^ v3515)
   t17 = (v3579 ^ v3577)
   t18 = (v3581 * v3577)
   t19 = (v3592 >> 0x3c)
   t20 = (v3601 >> 0x20)
   t21 = (v3603 >> (zext<64>(extract<7:0>(v3594)) & 0x3f))
   t22 = (v3617 ^ v3570)
   t23 = (v3610 ^ v3588)
   t24 = (v3626 * v3577)
   t25 = (v3633 ^ v3515)
   t26 = (v3644 ^ v3637)
   t27 = (v3646 | v3619)
   t28 = concat(extract<63:8>(v3717), ((v3722 == 1) ? 0x1 : 0x0))
   t29 = (v3728 ^ v3726)
   t30 = (v3730 * v3726)
   t31 = (v3741 >> 0x3c)
   t32 = (v3750 >> 0x20)
   t33 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t34 = (v3759 ^ v3737)
   t35 = (v3835 * v3726)
   t36 = (v3842 ^ v3515)
   t37 = concat(0x0, ((v3879 == 1) ? 0x1 : 0x0))
   t38 = (v3466 ^ v3907)
   t39 = (v3909 * v3907)
   t40 = (v3920 >> 0x3c)
   t41 = (v3929 >> 0x20)
   t42 = (v3931 >> (zext<64>(extract<7:0>(v3922)) & 0x3f))
   t43 = (v3938 ^ v3916)
   t44 = (v3945 * v3907)
   t45 = (v3952 ^ v3515)
   t46 = (v3975 ^ v3973)
   t47 = (v3977 * v3973)
   t48 = (v3988 >> 0x3c)
   t49 = (v3997 >> 0x20)
   t50 = (v3999 >> (zext<64>(extract<7:0>(v3990)) & 0x3f))
   t51 = (v4013 + v3965)
   t52 = (v4006 ^ v3984)
   t53 = (v4023 * v3973)
   t54 = (v4036 ^ v4034)
   t55 = (v4038 * v4034)
   t56 = (v4049 >> 0x3c)
   t57 = (v4058 >> 0x20)
   t58 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t59 = (v4067 ^ v4045)
   t60 = (v4074 * v4034)
   t61 = (v4081 ^ v4030)
   t62 = (v4094 ^ v4092)
   t63 = (v4096 * v4092)
   t64 = (v4107 >> 0x3c)
   t65 = (v4116 >> 0x20)
   t66 = (v4118 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
   t67 = (v4132 ^ v4085)
   t68 = (v4125 ^ v4103)
   t69 = (v4141 * v4092)
   t70 = (v4148 ^ v4030)
   t71 = (v4159 ^ v4152)
   t72 = (v4161 | v4134)
   t73 = concat(extract<63:8>(v4220), ((v4225 == 1) ? 0x1 : 0x0))
   t74 = (v4242 ^ v4229)
   t75 = (v4244 * v4229)
   t76 = (v4255 >> 0x3c)
   t77 = (v4264 >> 0x20)
   t78 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t79 = (v4273 ^ v4251)
   t80 = (v4297 * v4229)
   t81 = concat(extract<63:8>(v4220), 0x0)
   t82 = (v4304 ^ v4030)
   t83 = concat(0x0, ((v4330 == 1) ? 0x1 : 0x0))
   t84 = (v3805 ^ v4356)
   t85 = (v4358 * v4356)
   t86 = (v4369 >> 0x3c)
   t87 = (v4378 >> 0x20)
   t88 = (v4380 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t89 = (v4387 ^ v4365)
   t90 = (v4394 * v4356)
   t91 = (v4401 ^ v4030)
   t92 = (v4430 + v4422)
   t93 = (v4467 ^ v4469)
   t94 = (v4471 * v4469)
   t95 = (v4482 >> 0x3c)
   t96 = (v4491 >> 0x20)
   t97 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t98 = (v4500 ^ v4478)
   t99 = (v4517 * v4469)
  t100 = (v4528 ^ v4530)
  t101 = (v4532 * v4530)
  t102 = (v4543 >> 0x3c)
  t103 = (v4552 >> 0x20)
  t104 = (v4554 >> (zext<64>(extract<7:0>(v4545)) & 0x3f))
  t105 = (v4561 ^ v4539)
  t106 = (v4568 * v4530)
  t107 = (v4524 ^ v4575)
  t108 = (v4586 ^ v4579)
  t109 = (v4595 ^ v4597)
  t110 = (v4599 * v4597)
  t111 = (v4610 >> 0x3c)
  t112 = (v4619 >> 0x20)
  t113 = (v4621 >> (zext<64>(extract<7:0>(v4612)) & 0x3f))
  t114 = (v4628 ^ v4606)
  t115 = (v4635 * v4597)
  t116 = (v4642 ^ v4575)
  t117 = (v4653 ^ v4655)
  t118 = (v4657 * v4655)
  t119 = (v4668 >> 0x3c)
  t120 = (v4677 >> 0x20)
  t121 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
  t122 = (v4693 ^ v4646)
  t123 = (v4695 | v4588)
  t124 = (v4686 ^ v4664)
  t125 = (v4709 * v4655)
  t126 = (v4716 ^ v4575)
  t127 = (v4727 ^ v4720)
  t128 = (v4729 | v4702)
  t129 = concat(0x0, ((v4778 == 1) ? 0x1 : 0x0))
  t130 = (v4800 ^ v4802)
  t131 = (v4804 * v4802)
  t132 = (v4815 >> 0x3c)
  t133 = (v4824 >> 0x20)
  t134 = (v4826 >> (zext<64>(extract<7:0>(v4817)) & 0x3f))
  t135 = (v4833 ^ v4811)
  t136 = (v4840 * v4802)
  t137 = (v4847 ^ v4575)
  t138 = (v4910 + v4902)
  t139 = (v4465 - v4974)
  t140 = (v4989 + v4981)
  t141 = (v5061 + v5053)
  t142 = (v5086 + v5110)
  t143 = (v5148 - v5150)
  t144 = (v5160 + v5150)
  t145 = (v5150 - v5146)
  t146 = (v5191 + v5146)
  t147 = zext<?>(v5214)
  t148 = (v5217 - v5215)
  t149 = (v5227 + v5215)
  t150 = -(v5146)
  t151 = (v5260 + v5146)
  t152 = (v5295 + v4405)
  t153 = zext<?>(v5668)
  t154 = zext<?>(v5789)
  t155 = zext<?>(v5820)
  t156 = zext<?>(v5911)
  t157 = zext<?>(v6002)
  t158 = zext<?>(v6033)
  t159 = zext<?>(v6064)
  t160 = zext<?>(v6125)
  t161 = zext<?>(v6156)
  t162 = zext<?>(v6277)
  t163 = zext<?>(v6368)
  t164 = (v6505 >> 0x3e)
  t165 = (v6788 ^ v6786)
  t166 = (v6790 * v6786)
  t167 = (v6801 >> 0x3c)
  t168 = (v6810 >> 0x20)
  t169 = (v6812 >> (zext<64>(extract<7:0>(v6803)) & 0x3f))
  t170 = (v6828 ^ v6826)
  t171 = (v6830 * v6826)
  t172 = (v6841 >> 0x3c)
  t173 = (v6850 >> 0x20)
  t174 = (v6852 >> (zext<64>(extract<7:0>(v6843)) & 0x3f))
  t175 = (v6819 ^ v6797)
  t176 = (v6866 * v6786)
  t177 = (v6859 ^ v6837)
  t178 = (v6877 * v6826)
  t179 = (v6884 ^ v6873)
  t180 = (v6895 + v6888)
  t181 = (v6907 ^ v6905)
  t182 = (v6909 * v6905)
  t183 = (v6920 >> 0x3c)
  t184 = (v6929 >> 0x20)
  t185 = (v6931 >> (zext<64>(extract<7:0>(v6922)) & 0x3f))
  t186 = (v6938 ^ v6916)
  t187 = (v6945 * v6905)
  t188 = (v6952 ^ v6873)
  t189 = (v6963 ^ v6956)
  t190 = (v6974 ^ v6972)
  t191 = (v6987 * v6972)
  t192 = (v6998 >> 0x3c)
  t193 = (v7007 >> 0x20)
  t194 = (v7009 >> (zext<64>(extract<7:0>(v7000)) & 0x3f))
  t195 = (v7016 ^ v6994)
  t196 = (v7023 * v6972)
  t197 = (v7030 ^ v6873)
  t198 = (v7041 ^ v7034)
  t199 = (v7043 | v6965)
  t200 = concat(0x0, ((v7062 == 1) ? 0x1 : 0x0))
  t201 = (v7068 ^ v7066)
  t202 = (v7070 * v7066)
  t203 = (v7081 >> 0x3c)
  t204 = (v7090 >> 0x20)
  t205 = (v7092 >> (zext<64>(extract<7:0>(v7083)) & 0x3f))
  t206 = (v7099 ^ v7077)
  t207 = (v7106 * v7066)
  t208 = (v7113 ^ v6873)
  t209 = concat(0x0, ((v7132 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7138)
  t211 = (v7139 * v6897)
  t212 = (v7184 ^ v7182)
  t213 = (v7186 * v7182)
  t214 = (v7197 >> 0x3c)
  t215 = (v7206 >> 0x20)
  t216 = (v7208 >> (zext<64>(extract<7:0>(v7199)) & 0x3f))
  t217 = (v7215 ^ v7193)
  t218 = (v7222 * v7182)
  t219 = (v7235 ^ v7233)
  t220 = (v7237 * v7233)
  t221 = (v7248 >> 0x3c)
  t222 = (v7257 >> 0x20)
  t223 = (v7259 >> (zext<64>(extract<7:0>(v7250)) & 0x3f))
  t224 = (v7266 ^ v7244)
  t225 = (v7273 * v7233)
  t226 = (v7280 ^ v7229)
  t227 = (v7293 ^ v7291)
  t228 = (v7295 * v7291)
  t229 = (v7306 >> 0x3c)
  t230 = (v7315 >> 0x20)
  t231 = (v7317 >> (zext<64>(extract<7:0>(v7308)) & 0x3f))
  t232 = (v7331 ^ v7284)
  t233 = (v7324 ^ v7302)
  t234 = (v7340 * v7291)
  t235 = (v7347 ^ v7229)
  t236 = (v7358 ^ v7351)
  t237 = (v7387 - v7146)
  t238 = (v7400 + 0x3263f)
  t239 = (v7360 | v7333)
  t240 = concat(extract<63:8>(v7431), ((v7436 == 1) ? 0x1 : 0x0))
  t241 = (v7442 ^ v7440)
  t242 = (v7444 * v7440)
  t243 = (v7455 >> 0x3c)
  t244 = (v7464 >> 0x20)
  t245 = (v7466 >> (zext<64>(extract<7:0>(v7457)) & 0x3f))
  t246 = (v7473 ^ v7451)
  t247 = (v7549 * v7440)
  t248 = concat(0x0, (0x1 & ((v7436 == 1) ? 0x1 : 0x0)))
  t249 = (v7556 ^ v7229)
  t250 = concat(0x0, ((v7593 == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v7600)
  t252 = zext<?>(v7603)
  t253 = (v7180 ^ v7624)
  t254 = (v7626 * v7624)
  t255 = (v7637 >> 0x3c)
  t256 = (v7646 >> 0x20)
  t257 = (v7648 >> (zext<64>(extract<7:0>(v7639)) & 0x3f))
  t258 = (v7655 ^ v7633)
  t259 = (v7662 * v7624)
  t260 = (v7669 ^ v7229)
  t261 = (v7146 + v7416)
  t262 = (v7673 - v7680)
  t263 = (v7692 ^ v7690)
  t264 = (v7694 * v7690)
  t265 = (v7705 >> 0x3c)
  t266 = (v7714 >> 0x20)
  t267 = (v7716 >> (zext<64>(extract<7:0>(v7707)) & 0x3f))
  t268 = (v7730 + v7682)
  t269 = (v7723 ^ v7701)
  t270 = (v7740 * v7690)
  t271 = (v7753 ^ v7751)
  t272 = (v7755 * v7751)
  t273 = (v7766 >> 0x3c)
  t274 = (v7775 >> 0x20)
  t275 = (v7777 >> (zext<64>(extract<7:0>(v7768)) & 0x3f))
  t276 = (v7784 ^ v7762)
  t277 = (v7791 * v7751)
  t278 = (v7798 ^ v7747)
  t279 = (v7811 ^ v7809)
  t280 = (v7813 * v7809)
  t281 = (v7824 >> 0x3c)
  t282 = (v7833 >> 0x20)
  t283 = (v7835 >> (zext<64>(extract<7:0>(v7826)) & 0x3f))
  t284 = (v7849 ^ v7802)
  t285 = (v7842 ^ v7820)
  t286 = (v7858 * v7809)
  t287 = (v7865 ^ v7747)
  t288 = (v7876 ^ v7869)
  t289 = (v7732 * v7611)
  t290 = (v7680 + v7885)
  t291 = (v7910 - v7902)
  t292 = (v7878 | v7851)
  t293 = concat(extract<63:8>(v7937), ((v7942 == 1) ? 0x1 : 0x0))
  t294 = (v7959 ^ v7946)
  t295 = (v7961 * v7946)
  t296 = (v7972 >> 0x3c)
  t297 = (v7981 >> 0x20)
  t298 = (v7983 >> (zext<64>(extract<7:0>(v7974)) & 0x3f))
  t299 = (v7990 ^ v7968)
  t300 = (v8014 * v7946)
  t301 = concat(extract<63:8>(v7937), 0x0)
  t302 = (v8021 ^ v7747)
  t303 = concat(0x0, ((v8047 == 1) ? 0x1 : 0x0))
  t304 = (v7519 ^ v8073)
  t305 = (v8075 * v8073)
  t306 = (v8086 >> 0x3c)
  t307 = (v8095 >> 0x20)
  t308 = (v8097 >> (zext<64>(extract<7:0>(v8088)) & 0x3f))
  t309 = (v8104 ^ v8082)
  t310 = (v8111 * v8073)
  t311 = (v8118 ^ v7747)
  t312 = (v8129 - v7902)
  t313 = (v8147 + v8139)
  t314 = (v8184 ^ v8186)
  t315 = (v8188 * v8186)
  t316 = (v8199 >> 0x3c)
  t317 = (v8208 >> 0x20)
  t318 = (v8210 >> (zext<64>(extract<7:0>(v8201)) & 0x3f))
  t319 = (v8224 - v8174)
  t320 = (v8217 ^ v8195)
  t321 = (v8234 * v8186)
  t322 = (v8245 ^ v8247)
  t323 = (v8249 * v8247)
  t324 = (v8260 >> 0x3c)
  t325 = (v8269 >> 0x20)
  t326 = (v8271 >> (zext<64>(extract<7:0>(v8262)) & 0x3f))
  t327 = (v8278 ^ v8256)
  t328 = (v8285 * v8247)
  t329 = (v8241 ^ v8292)
  t330 = (v8303 ^ v8296)
  t331 = (v8312 ^ v8314)
  t332 = (v8316 * v8314)
  t333 = (v8327 >> 0x3c)
  t334 = (v8336 >> 0x20)
  t335 = (v8338 >> (zext<64>(extract<7:0>(v8329)) & 0x3f))
  t336 = (v8345 ^ v8323)
  t337 = (v8352 * v8314)
  t338 = (v8359 ^ v8292)
  t339 = (v8370 ^ v8372)
  t340 = (v8374 * v8372)
  t341 = (v8385 >> 0x3c)
  t342 = (v8394 >> 0x20)
  t343 = (v8396 >> (zext<64>(extract<7:0>(v8387)) & 0x3f))
  t344 = (v8410 ^ v8363)
  t345 = (v8412 | v8305)
  t346 = (v8403 ^ v8381)
  t347 = (v8426 * v8372)
  t348 = (v8433 ^ v8292)
  t349 = (v8444 ^ v8437)
  t350 = (v8446 | v8419)
  t351 = concat(0x0, ((v8495 == 1) ? 0x1 : 0x0))
  t352 = (v8517 ^ v8519)
  t353 = (v8521 * v8519)
  t354 = (v8532 >> 0x3c)
  t355 = (v8541 >> 0x20)
  t356 = (v8543 >> (zext<64>(extract<7:0>(v8534)) & 0x3f))
  t357 = (v8550 ^ v8528)
  t358 = (v8557 * v8519)
  t359 = (v8564 ^ v8292)
  t360 = (v7885 + v7416)
  t361 = (v8568 - v8583)
  t362 = (v8593 - v8575)
  t363 = (v8627 + v8619)
  t364 = (v8583 + v8637)
  t365 = (v8575 + v8639)
  t366 = (v8657 + v8671)
  t367 = (v8182 - v8691)
  t368 = (v8706 + v8698)
  t369 = (v8754 - v8583)
  t370 = (v8778 + v8770)
  t371 = (v8803 + v8827)
  t372 = (v8865 - v8867)
  t373 = (v8877 + v8867)
  t374 = (v8867 - v8863)
  t375 = (v8908 + v8863)
  t376 = zext<?>(v8931)
  t377 = (v8934 - v8932)
  t378 = (v8944 + v8932)
  t379 = (v8967 - v8863)
  t380 = (v8977 + v8863)
  t381 = (v9012 + v8122)
  t382 = (v8639 + v9099)
  t383 = (v9117 + v9109)
  t384 = (v9146 | v7369)
  t385 = (v9155 * v9148)
  t386 = (v9148 * v9161)
  t387 = (v9167 + v9163)
  t388 = (v9189 + v9181)
  t389 = (v9191 + 0x4aec3)
  t390 = (v9221 + v9219)
  t391 = (v9157 + v9099)
  t392 = (v9267 + v9259)
  t393 = (v9269 + v8681)
  t394 = extract<63:56>(v2059)
  t395 = extract<55:48>(v2059)
  t396 = extract<47:40>(v2059)
  t397 = extract<39:32>(v2059)
  t398 = extract<31:24>(v2059)
  t399 = extract<23:16>(v2059)
  t400 = extract<15:8>(v2059)
  t401 = extract<63:56>(v2050)
  t402 = extract<55:48>(v2050)
  t403 = extract<47:40>(v2050)
  t404 = extract<39:32>(v2050)
  t405 = extract<31:24>(v2050)
  t406 = extract<23:16>(v2050)
  t407 = extract<15:8>(v2050)
  t408 = extract<63:56>(v2056)
  t409 = extract<55:48>(v2056)
  t410 = extract<47:40>(v2056)
  t411 = extract<39:32>(v2056)
  t412 = extract<31:24>(v2056)
  t413 = extract<23:16>(v2056)
  t414 = extract<15:8>(v2056)
  t415 = extract<63:56>(v2048)
  t416 = extract<55:48>(v2048)
  t417 = extract<47:40>(v2048)
  t418 = extract<39:32>(v2048)
  t419 = extract<31:24>(v2048)
  t420 = extract<23:16>(v2048)
  t421 = extract<15:8>(v2048)
  t422 = extract<63:56>(v2049)
  t423 = extract<55:48>(v2049)
  t424 = extract<47:40>(v2049)
  t425 = extract<39:32>(v2049)
  t426 = extract<31:24>(v2049)
  t427 = extract<23:16>(v2049)
  t428 = extract<15:8>(v2049)
  t429 = extract<63:56>(v2055)
  t430 = extract<55:48>(v2055)
  t431 = extract<47:40>(v2055)
  t432 = extract<39:32>(v2055)
  t433 = extract<31:24>(v2055)
  t434 = extract<23:16>(v2055)
  t435 = extract<15:8>(v2055)
  t436 = extract<63:56>(v2054)
  t437 = extract<55:48>(v2054)
  t438 = extract<47:40>(v2054)
  t439 = extract<39:32>(v2054)
  t440 = extract<31:24>(v2054)
  t441 = extract<23:16>(v2054)
  t442 = extract<15:8>(v2054)
  t443 = extract<63:56>(v2051)
  t444 = extract<55:48>(v2051)
  t445 = extract<47:40>(v2051)
  t446 = extract<39:32>(v2051)
  t447 = extract<31:24>(v2051)
  t448 = extract<23:16>(v2051)
  t449 = extract<15:8>(v2051)
  t450 = extract<63:56>(v2247)
  t451 = extract<55:48>(v2247)
  t452 = extract<47:40>(v2247)
  t453 = extract<39:32>(v2247)
  t454 = extract<31:24>(v2247)
  t455 = extract<23:16>(v2247)
  t456 = extract<15:8>(v2247)
  t457 = extract<63:56>(v2058)
  t458 = extract<55:48>(v2058)
  t459 = extract<47:40>(v2058)
  t460 = extract<39:32>(v2058)
  t461 = extract<31:24>(v2058)
  t462 = extract<23:16>(v2058)
  t463 = extract<15:8>(v2058)
  t464 = extract<63:56>(v2053)
  t465 = extract<55:48>(v2053)
  t466 = extract<47:40>(v2053)
  t467 = extract<39:32>(v2053)
  t468 = extract<31:24>(v2053)
  t469 = extract<23:16>(v2053)
  t470 = extract<15:8>(v2053)
  t471 = extract<63:56>(v2057)
  t472 = extract<55:48>(v2057)
  t473 = extract<47:40>(v2057)
  t474 = extract<39:32>(v2057)
  t475 = extract<31:24>(v2057)
  t476 = extract<23:16>(v2057)
  t477 = extract<15:8>(v2057)
  t478 = extract<63:56>(v2792)
  t479 = extract<55:48>(v2792)
  t480 = extract<47:40>(v2792)
  t481 = extract<39:32>(v2792)
  t482 = extract<31:24>(v2792)
  t483 = extract<23:16>(v2792)
  t484 = extract<15:8>(v2792)
  t485 = extract<63:56>(v3055)
  t486 = extract<55:48>(v3055)
  t487 = extract<47:40>(v3055)
  t488 = extract<39:32>(v3055)
  t489 = extract<31:24>(v3055)
  t490 = extract<23:16>(v3055)
  t491 = extract<15:8>(v3055)
  t492 = extract<63:56>(v3792)
  t493 = extract<55:48>(v3792)
  t494 = extract<47:40>(v3792)
  t495 = extract<39:32>(v3792)
  t496 = extract<31:24>(v3792)
  t497 = extract<23:16>(v3792)
  t498 = extract<15:8>(v3792)
  t499 = extract<63:56>(v3807)
  t500 = extract<55:48>(v3807)
  t501 = extract<47:40>(v3807)
  t502 = extract<39:32>(v3807)
  t503 = extract<31:24>(v3807)
  t504 = extract<23:16>(v3807)
  t505 = extract<15:8>(v3807)
  t506 = (v3853 - v3860)
  t507 = extract<63:56>(v3805)
  t508 = extract<55:48>(v3805)
  t509 = extract<47:40>(v3805)
  t510 = extract<39:32>(v3805)
  t511 = extract<31:24>(v3805)
  t512 = extract<23:16>(v3805)
  t513 = extract<15:8>(v3805)
  t514 = extract<63:56>(v4284)
  t515 = extract<55:48>(v4284)
  t516 = extract<47:40>(v4284)
  t517 = extract<39:32>(v4284)
  t518 = extract<31:24>(v4284)
  t519 = extract<23:16>(v4284)
  t520 = extract<15:8>(v4284)
  t521 = (v4315 - v4322)
  t522 = extract<63:56>(v5114)
  t523 = extract<55:48>(v5114)
  t524 = extract<47:40>(v5114)
  t525 = extract<39:32>(v5114)
  t526 = extract<31:24>(v5114)
  t527 = extract<23:16>(v5114)
  t528 = extract<15:8>(v5114)
  t529 = extract<63:56>(v5164)
  t530 = extract<55:48>(v5164)
  t531 = extract<47:40>(v5164)
  t532 = extract<39:32>(v5164)
  t533 = extract<31:24>(v5164)
  t534 = extract<23:16>(v5164)
  t535 = extract<15:8>(v5164)
  t536 = extract<63:56>(v5195)
  t537 = extract<55:48>(v5195)
  t538 = extract<47:40>(v5195)
  t539 = extract<39:32>(v5195)
  t540 = extract<31:24>(v5195)
  t541 = extract<23:16>(v5195)
  t542 = extract<15:8>(v5195)
  t543 = extract<31:0>(v2792)
  t544 = extract<63:56>(v5231)
  t545 = extract<55:48>(v5231)
  t546 = extract<47:40>(v5231)
  t547 = extract<39:32>(v5231)
  t548 = extract<31:24>(v5231)
  t549 = extract<23:16>(v5231)
  t550 = extract<15:8>(v5231)
  t551 = extract<63:56>(v5264)
  t552 = extract<55:48>(v5264)
  t553 = extract<47:40>(v5264)
  t554 = extract<39:32>(v5264)
  t555 = extract<31:24>(v5264)
  t556 = extract<23:16>(v5264)
  t557 = extract<15:8>(v5264)
  t558 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5273, v5274, v5275, v5276, v5277, v5278, v5279, v5280)
  t559 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t560 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t561 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t562 = concat(v5240, v5241, v5242, v5243, v5244, v5245, v5246, v5247, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t563 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t564 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t565 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5204, v5205, v5206, v5207, v5208, v5209, v5210, v5211)
  t566 = concat(v5173, v5174, v5175, v5176, v5177, v5178, v5179, v5180, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t567 = concat(v5136, v5137, v5138, v5139, v5140, v5141, v5142, v5143, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t568 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5125, v5126, v5127, v5128, v5129, v5130, v5131, v5132)
  t569 = extract<63:56>(v5578)
  t570 = extract<55:48>(v5578)
  t571 = extract<47:40>(v5578)
  t572 = extract<39:32>(v5578)
  t573 = extract<31:24>(v5578)
  t574 = extract<23:16>(v5578)
  t575 = extract<15:8>(v5578)
  t576 = extract<63:56>(v6505)
  t577 = extract<55:48>(v6505)
  t578 = extract<47:40>(v6505)
  t579 = extract<39:32>(v6505)
  t580 = extract<31:24>(v6505)
  t581 = extract<23:16>(v6505)
  t582 = extract<15:8>(v6505)
  t583 = extract<63:56>(v6768)
  t584 = extract<55:48>(v6768)
  t585 = extract<47:40>(v6768)
  t586 = extract<39:32>(v6768)
  t587 = extract<31:24>(v6768)
  t588 = extract<23:16>(v6768)
  t589 = extract<15:8>(v6768)
  t590 = extract<63:56>(v6716)
  t591 = extract<55:48>(v6716)
  t592 = extract<47:40>(v6716)
  t593 = extract<39:32>(v6716)
  t594 = extract<31:24>(v6716)
  t595 = extract<23:16>(v6716)
  t596 = extract<15:8>(v6716)
  t597 = (v7117 - v7124)
  t598 = (extract<31:0>(v7136) & extract<31:0>(v7064))
  t599 = extract<63:56>(v7146)
  t600 = extract<55:48>(v7146)
  t601 = extract<47:40>(v7146)
  t602 = extract<39:32>(v7146)
  t603 = extract<31:24>(v7146)
  t604 = extract<23:16>(v7146)
  t605 = extract<15:8>(v7146)
  t606 = extract<63:56>(v7416)
  t607 = extract<55:48>(v7416)
  t608 = extract<47:40>(v7416)
  t609 = extract<39:32>(v7416)
  t610 = extract<31:24>(v7416)
  t611 = extract<23:16>(v7416)
  t612 = extract<15:8>(v7416)
  t613 = extract<63:56>(v7506)
  t614 = extract<55:48>(v7506)
  t615 = extract<47:40>(v7506)
  t616 = extract<39:32>(v7506)
  t617 = extract<31:24>(v7506)
  t618 = extract<23:16>(v7506)
  t619 = extract<15:8>(v7506)
  t620 = extract<63:56>(v7521)
  t621 = extract<55:48>(v7521)
  t622 = extract<47:40>(v7521)
  t623 = extract<39:32>(v7521)
  t624 = extract<31:24>(v7521)
  t625 = extract<23:16>(v7521)
  t626 = extract<15:8>(v7521)
  t627 = (v7567 - v7574)
  t628 = (0x1 & ((v7436 == 1) ? 0x1 : 0x0))
  t629 = zext<?>(v7599)
  t630 = (extract<31:0>(v7597) & v7600)
  t631 = extract<63:56>(v7604)
  t632 = extract<55:48>(v7604)
  t633 = extract<47:40>(v7604)
  t634 = extract<39:32>(v7604)
  t635 = extract<31:24>(v7603)
  t636 = extract<23:16>(v7603)
  t637 = extract<15:8>(v7603)
  t638 = extract<63:56>(v7519)
  t639 = extract<55:48>(v7519)
  t640 = extract<47:40>(v7519)
  t641 = extract<39:32>(v7519)
  t642 = extract<31:24>(v7519)
  t643 = extract<23:16>(v7519)
  t644 = extract<15:8>(v7519)
  t645 = extract<63:56>(v8001)
  t646 = extract<55:48>(v8001)
  t647 = extract<47:40>(v8001)
  t648 = extract<39:32>(v8001)
  t649 = extract<31:24>(v8001)
  t650 = extract<23:16>(v8001)
  t651 = extract<15:8>(v8001)
  t652 = (v8032 - v8039)
  t653 = extract<63:56>(v8681)
  t654 = extract<55:48>(v8681)
  t655 = extract<47:40>(v8681)
  t656 = extract<39:32>(v8681)
  t657 = extract<31:24>(v8681)
  t658 = extract<23:16>(v8681)
  t659 = extract<15:8>(v8681)
  t660 = extract<63:56>(v8831)
  t661 = extract<55:48>(v8831)
  t662 = extract<47:40>(v8831)
  t663 = extract<39:32>(v8831)
  t664 = extract<31:24>(v8831)
  t665 = extract<23:16>(v8831)
  t666 = extract<15:8>(v8831)
  t667 = extract<63:56>(v8881)
  t668 = extract<55:48>(v8881)
  t669 = extract<47:40>(v8881)
  t670 = extract<39:32>(v8881)
  t671 = extract<31:24>(v8881)
  t672 = extract<23:16>(v8881)
  t673 = extract<15:8>(v8881)
  t674 = extract<63:56>(v8912)
  t675 = extract<55:48>(v8912)
  t676 = extract<47:40>(v8912)
  t677 = extract<39:32>(v8912)
  t678 = extract<31:24>(v8912)
  t679 = extract<23:16>(v8912)
  t680 = extract<15:8>(v8912)
  t681 = extract<31:0>(v6505)
  t682 = extract<63:56>(v8948)
  t683 = extract<55:48>(v8948)
  t684 = extract<47:40>(v8948)
  t685 = extract<39:32>(v8948)
  t686 = extract<31:24>(v8948)
  t687 = extract<23:16>(v8948)
  t688 = extract<15:8>(v8948)
  t689 = extract<63:56>(v8981)
  t690 = extract<55:48>(v8981)
  t691 = extract<47:40>(v8981)
  t692 = extract<39:32>(v8981)
  t693 = extract<31:24>(v8981)
  t694 = extract<23:16>(v8981)
  t695 = extract<15:8>(v8981)
  t696 = extract<63:56>(v9127)
  t697 = extract<55:48>(v9127)
  t698 = extract<47:40>(v9127)
  t699 = extract<39:32>(v9127)
  t700 = extract<31:24>(v9127)
  t701 = extract<23:16>(v9127)
  t702 = extract<15:8>(v9127)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181281b42: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180fc3664: mov rbp, rsp
    rbp = v2770;

    // 0x180fc366e: mov r11, qword ptr [r12 + 0x38]
    r11 = v2050;

    // 0x180fc3677: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180fc367f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180fc36e8: mov rsi, r8
    rsi = v2898;

    // 0x180fc36fb: imul rdi, rdx
    rdi = v2918;

    // 0x180fc3740: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180fc3748: imul r9, rdx
    r9 = v2995;

    // 0x180fc3759: mov r15, r10
    r15 = v2807;

    // 0x180fc3762: shr r11, cl
    r11 = t1;

    // 0x180fc3773: mov r9, r14
    r9 = v3003;

    // 0x180fc3776: xor r9, r8
    r9 = v3073;

    // 0x180fc377d: mov rcx, r9
    rcx = v3084;

    // 0x180fc3784: mov rdx, r9
    rdx = v3084;

    // 0x180fc3798: mov r11, r14
    r11 = v3003;

    // 0x180fc379b: xor r11, r10
    r11 = v3113;

    // 0x180fc37a2: mov rcx, r11
    rcx = v3124;

    // 0x180fc37a9: mov rbx, r11
    rbx = v3124;

    // 0x180fc37db: mov r10, r14
    r10 = v3003;

    // 0x180fc37de: xor r10, r9
    r10 = v3192;

    // 0x180fc37e5: mov rcx, r10
    rcx = v3203;

    // 0x180fc37ec: mov r11, r10
    r11 = v3203;

    // 0x180fc3817: mov r11, r14
    r11 = v3003;

    // 0x180fc3821: xor r11, r10
    r11 = v3259;

    // 0x180fc3828: mov rcx, r11
    rcx = v3281;

    // 0x180fc382f: mov rbx, r11
    rbx = v3281;

    // 0x180fc3862: mov r10, r14
    r10 = v3003;

    // 0x180fc3865: xor r10, r9
    r10 = v3353;

    // 0x180fc386c: mov rcx, r10
    rcx = v3364;

    // 0x180fc3873: mov r11, r10
    r11 = v3364;

    // 0x180fc38b9: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180fc38cb: mov r10, rdx
    r10 = v3466;

    // 0x180fc38ce: xor r10, r9
    r10 = t2;

    // 0x180fc38d1: imul r10, r9
    r10 = t3;

    // 0x180fc38d5: mov rcx, r10
    rcx = v3479;

    // 0x180fc38d8: shr rcx, 0x3c
    rcx = t4;

    // 0x180fc38dc: mov r8, r10
    r8 = v3479;

    // 0x180fc38df: shr r8, 0x20
    r8 = t5;

    // 0x180fc38e3: shr r8, cl
    r8 = t6;

    // 0x180fc38e6: xor r8, r10
    r8 = t7;

    // 0x180fc38e9: imul r8, r9
    r8 = t8;

    // 0x180fc38f7: mov r11, rdx
    r11 = v3466;

    // 0x180fc38fa: xor r11, r10
    r11 = t9;

    // 0x180fc38fd: imul r11, r10
    r11 = t10;

    // 0x180fc3901: mov rcx, r11
    rcx = v3530;

    // 0x180fc3904: shr rcx, 0x3c
    rcx = t11;

    // 0x180fc3908: mov r9, r11
    r9 = v3530;

    // 0x180fc390b: shr r9, 0x20
    r9 = t12;

    // 0x180fc390f: shr r9, cl
    r9 = t13;

    // 0x180fc3912: xor r9, r11
    r9 = t14;

    // 0x180fc3915: imul r9, r10
    r9 = t15;

    // 0x180fc3919: xor r9, r8
    r9 = t16;

    // 0x180fc3926: mov r11, rdx
    r11 = v3466;

    // 0x180fc3929: xor r11, r10
    r11 = t17;

    // 0x180fc392c: imul r11, r10
    r11 = t18;

    // 0x180fc3930: mov rcx, r11
    rcx = v3588;

    // 0x180fc3933: shr rcx, 0x3c
    rcx = t19;

    // 0x180fc3937: mov r14, r11
    r14 = v3588;

    // 0x180fc393a: shr r14, 0x20
    r14 = t20;

    // 0x180fc393e: shr r14, cl
    r14 = t21;

    // 0x180fc394b: xor rcx, r9
    rcx = t22;

    // 0x180fc394e: xor r14, r11
    r14 = t23;

    // 0x180fc3951: imul r14, r10
    r14 = t24;

    // 0x180fc3955: xor r14, r8
    r14 = t25;

    // 0x180fc3962: xor r9, r14
    r9 = t26;

    // 0x180fc3980: sub r13, rdi
    r13 = v3673;

    // 0x180fc3992: or r9, rcx
    r9 = t27;

    // 0x180fc3995: sete r9b
    r9 = t28;

    // 0x180fc39a3: mov r14, rdx
    r14 = v3466;

    // 0x180fc39a6: xor r14, r10
    r14 = t29;

    // 0x180fc39a9: imul r14, r10
    r14 = t30;

    // 0x180fc39ad: mov rcx, r14
    rcx = v3737;

    // 0x180fc39b0: shr rcx, 0x3c
    rcx = t31;

    // 0x180fc39b4: mov r11, r14
    r11 = v3737;

    // 0x180fc39b7: shr r11, 0x20
    r11 = t32;

    // 0x180fc39bb: shr r11, cl
    r11 = t33;

    // 0x180fc39be: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180fc39c6: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180fc39cf: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180fc39d8: mov r15, qword ptr [r12 + 0x80]
    r15 = v2049;

    // 0x180fc39e0: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180fc39f6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2957;

    // 0x180fc39fe: xor r11, r14
    r11 = t34;

    // 0x180fc3a01: imul r11, r10
    r11 = t35;

    // 0x180fc3a08: xor r11, r8
    r11 = t36;

    // 0x180fc3a21: sete cl
    rcx = t37;

    // 0x180fc3a29: mov rbx, rcx
    rbx = v3887;

    // 0x180fc3a3a: xor rdx, rax
    rdx = t38;

    // 0x180fc3a3d: imul rdx, rax
    rdx = t39;

    // 0x180fc3a41: mov rcx, rdx
    rcx = v3916;

    // 0x180fc3a44: shr rcx, 0x3c
    rcx = t40;

    // 0x180fc3a48: mov rsi, rdx
    rsi = v3916;

    // 0x180fc3a4b: shr rsi, 0x20
    rsi = t41;

    // 0x180fc3a4f: shr rsi, cl
    rsi = t42;

    // 0x180fc3a52: xor rsi, rdx
    rsi = t43;

    // 0x180fc3a55: imul rsi, rax
    rsi = t44;

    // 0x180fc3a59: xor rsi, r8
    rsi = t45;

    // 0x180fc3a60: sub rsi, r8
    rsi = v3956;

    // 0x180fc3a6d: mov r10, r15
    r10 = v3805;

    // 0x180fc3a70: xor r10, r9
    r10 = t46;

    // 0x180fc3a73: imul r10, r9
    r10 = t47;

    // 0x180fc3a77: mov rcx, r10
    rcx = v3984;

    // 0x180fc3a7a: shr rcx, 0x3c
    rcx = t48;

    // 0x180fc3a7e: mov rdx, r10
    rdx = v3984;

    // 0x180fc3a81: shr rdx, 0x20
    rdx = t49;

    // 0x180fc3a85: shr rdx, cl
    rdx = t50;

    // 0x180fc3a92: add r14, rsi
    r14 = t51;

    // 0x180fc3a95: xor rdx, r10
    rdx = t52;

    // 0x180fc3a98: imul rdx, r9
    rdx = t53;

    // 0x180fc3aa6: mov r10, r15
    r10 = v3805;

    // 0x180fc3aa9: xor r10, r9
    r10 = t54;

    // 0x180fc3aac: imul r10, r9
    r10 = t55;

    // 0x180fc3ab0: mov rcx, r10
    rcx = v4045;

    // 0x180fc3ab3: shr rcx, 0x3c
    rcx = t56;

    // 0x180fc3ab7: mov rsi, r10
    rsi = v4045;

    // 0x180fc3aba: shr rsi, 0x20
    rsi = t57;

    // 0x180fc3abe: shr rsi, cl
    rsi = t58;

    // 0x180fc3ac1: xor rsi, r10
    rsi = t59;

    // 0x180fc3ac4: imul rsi, r9
    rsi = t60;

    // 0x180fc3ac8: xor rsi, rdx
    rsi = t61;

    // 0x180fc3ad5: mov r10, r15
    r10 = v3805;

    // 0x180fc3ad8: xor r10, r9
    r10 = t62;

    // 0x180fc3adb: imul r10, r9
    r10 = t63;

    // 0x180fc3adf: mov rcx, r10
    rcx = v4103;

    // 0x180fc3ae2: shr rcx, 0x3c
    rcx = t64;

    // 0x180fc3ae6: mov r11, r10
    r11 = v4103;

    // 0x180fc3ae9: shr r11, 0x20
    r11 = t65;

    // 0x180fc3aed: shr r11, cl
    r11 = t66;

    // 0x180fc3afa: xor rcx, rsi
    rcx = t67;

    // 0x180fc3afd: xor r11, r10
    r11 = t68;

    // 0x180fc3b00: imul r11, r9
    r11 = t69;

    // 0x180fc3b04: xor r11, rdx
    r11 = t70;

    // 0x180fc3b11: xor rsi, r11
    rsi = t71;

    // 0x180fc3b18: mov rax, qword ptr [rbp - 0x30]
    rax = v3038;

    // 0x180fc3b23: add r8, r14
    r8 = v4168;

    // 0x180fc3b30: sub r12, r8
    r12 = v4193;

    // 0x180fc3b3e: or rsi, rcx
    rsi = t72;

    // 0x180fc3b41: sete sil
    rsi = t73;

    // 0x180fc3b53: mov rbx, r15
    rbx = v3805;

    // 0x180fc3b56: xor rbx, r9
    rbx = t74;

    // 0x180fc3b59: imul rbx, r9
    rbx = t75;

    // 0x180fc3b5d: mov rcx, rbx
    rcx = v4251;

    // 0x180fc3b60: shr rcx, 0x3c
    rcx = t76;

    // 0x180fc3b64: mov r11, rbx
    r11 = v4251;

    // 0x180fc3b67: shr r11, 0x20
    r11 = t77;

    // 0x180fc3b6b: shr r11, cl
    r11 = t78;

    // 0x180fc3b78: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3017;

    // 0x180fc3b7c: mov r10, qword ptr [rbp - 8]
    r10 = v3055;

    // 0x180fc3b84: xor r11, rbx
    r11 = t79;

    // 0x180fc3b87: imul r11, r9
    r11 = t80;

    // 0x180fc3b8b: and sil, al
    rsi = t81;

    // 0x180fc3b8e: xor r11, rdx
    r11 = t82;

    // 0x180fc3ba3: sete al
    rax = t83;

    // 0x180fc3bba: xor r15, rsi
    r15 = t84;

    // 0x180fc3bbd: imul r15, rsi
    r15 = t85;

    // 0x180fc3bc1: mov rcx, r15
    rcx = v4365;

    // 0x180fc3bc4: shr rcx, 0x3c
    rcx = t86;

    // 0x180fc3bc8: mov rbx, r15
    rbx = v4365;

    // 0x180fc3bcb: shr rbx, 0x20
    rbx = t87;

    // 0x180fc3bcf: shr rbx, cl
    rbx = t88;

    // 0x180fc3bd2: xor rbx, r15
    rbx = t89;

    // 0x180fc3bd5: imul rbx, rsi
    rbx = t90;

    // 0x180fc3bd9: xor rbx, rdx
    rbx = t91;

    // 0x180fc3bdc: mov rcx, rbx
    rcx = v4405;

    // 0x180fc3bdf: sub rcx, r8
    rcx = v4412;

    // 0x180fc3be2: sub rcx, r12
    rcx = v4414;

    // 0x180fc3bef: add r10, rcx
    r10 = t92;

    // 0x180fc3bfe: add r8, rax
    r8 = v4444;

    // 0x180fc3c01: mov r13, qword ptr [rbp - 0x38]
    r13 = v2792;

    // 0x180fc3c05: mov rdx, r13
    rdx = v4465;

    // 0x180fc3c12: xor rdx, rax
    rdx = t93;

    // 0x180fc3c15: imul rdx, rax
    rdx = t94;

    // 0x180fc3c19: mov rcx, rdx
    rcx = v4478;

    // 0x180fc3c1c: shr rcx, 0x3c
    rcx = t95;

    // 0x180fc3c20: mov r11, rdx
    r11 = v4478;

    // 0x180fc3c23: shr r11, 0x20
    r11 = t96;

    // 0x180fc3c27: shr r11, cl
    r11 = t97;

    // 0x180fc3c34: sub r9, r8
    r9 = v4507;

    // 0x180fc3c37: xor r11, rdx
    r11 = t98;

    // 0x180fc3c3a: imul r11, rax
    r11 = t99;

    // 0x180fc3c3e: mov rdx, r13
    rdx = v4465;

    // 0x180fc3c4b: xor rdx, r8
    rdx = t100;

    // 0x180fc3c4e: imul rdx, r8
    rdx = t101;

    // 0x180fc3c52: mov rcx, rdx
    rcx = v4539;

    // 0x180fc3c55: shr rcx, 0x3c
    rcx = t102;

    // 0x180fc3c59: mov rdi, rdx
    rdi = v4539;

    // 0x180fc3c5c: shr rdi, 0x20
    rdi = t103;

    // 0x180fc3c60: shr rdi, cl
    rdi = t104;

    // 0x180fc3c63: xor rdi, rdx
    rdi = t105;

    // 0x180fc3c66: imul rdi, r8
    rdi = t106;

    // 0x180fc3c6a: xor r11, rdi
    r11 = t107;

    // 0x180fc3c77: xor rdx, r11
    rdx = t108;

    // 0x180fc3c7a: mov r8, r13
    r8 = v4465;

    // 0x180fc3c87: xor r8, rsi
    r8 = t109;

    // 0x180fc3c8a: imul r8, rsi
    r8 = t110;

    // 0x180fc3c8e: mov rcx, r8
    rcx = v4606;

    // 0x180fc3c91: shr rcx, 0x3c
    rcx = t111;

    // 0x180fc3c95: mov r11, r8
    r11 = v4606;

    // 0x180fc3c98: shr r11, 0x20
    r11 = t112;

    // 0x180fc3c9c: shr r11, cl
    r11 = t113;

    // 0x180fc3c9f: xor r11, r8
    r11 = t114;

    // 0x180fc3ca2: imul r11, rsi
    r11 = t115;

    // 0x180fc3ca6: xor r11, rdi
    r11 = t116;

    // 0x180fc3ca9: mov rax, r13
    rax = v4465;

    // 0x180fc3cb6: xor rax, r8
    rax = t117;

    // 0x180fc3cb9: imul rax, r8
    rax = t118;

    // 0x180fc3cbd: mov rcx, rax
    rcx = v4664;

    // 0x180fc3cc0: shr rcx, 0x3c
    rcx = t119;

    // 0x180fc3cc4: mov rsi, rax
    rsi = v4664;

    // 0x180fc3cc7: shr rsi, 0x20
    rsi = t120;

    // 0x180fc3ccb: shr rsi, cl
    rsi = t121;

    // 0x180fc3cd8: xor rcx, r11
    rcx = t122;

    // 0x180fc3cdb: or rcx, rdx
    rcx = t123;

    // 0x180fc3cde: xor rsi, rax
    rsi = t124;

    // 0x180fc3ce1: imul rsi, r8
    rsi = t125;

    // 0x180fc3ce5: xor rsi, rdi
    rsi = t126;

    // 0x180fc3cf2: xor rax, rsi
    rax = t127;

    // 0x180fc3cf5: mov r15, qword ptr [rbp - 0x30]
    r15 = v3038;

    // 0x180fc3cfc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2835;

    // 0x180fc3d10: or rax, rcx
    rax = t128;

    // 0x180fc3d13: sete dl
    rdx = t129;

    // 0x180fc3d1c: mov rax, r13
    rax = v4465;

    // 0x180fc3d29: xor rax, rsi
    rax = t130;

    // 0x180fc3d2c: imul rax, rsi
    rax = t131;

    // 0x180fc3d30: mov rcx, rax
    rcx = v4811;

    // 0x180fc3d33: shr rcx, 0x3c
    rcx = t132;

    // 0x180fc3d37: mov rdx, rax
    rdx = v4811;

    // 0x180fc3d3a: shr rdx, 0x20
    rdx = t133;

    // 0x180fc3d3e: shr rdx, cl
    rdx = t134;

    // 0x180fc3d41: xor rdx, rax
    rdx = t135;

    // 0x180fc3d44: imul rdx, rsi
    rdx = t136;

    // 0x180fc3d48: xor rdx, rdi
    rdx = t137;

    // 0x180fc3d4b: add r14, qword ptr [rbp - 0x48]
    r14 = v3702;

    // 0x180fc3d4f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3432;

    // 0x180fc3d53: sub rdx, r8
    rdx = v4851;

    // 0x180fc3d56: mov rax, rdx
    rax = v4868;

    // 0x180fc3d59: sub rax, r14
    rax = v4876;

    // 0x180fc3d5c: sub rax, r12
    rax = v4878;

    // 0x180fc3d5f: sub rax, r10
    rax = v4886;

    // 0x180fc3d62: sub rax, r9
    rax = v4894;

    // 0x180fc3d6f: add rcx, rax
    rcx = t138;

    // 0x180fc3d72: mov rax, qword ptr [rbp - 0x40]
    rax = v3766;

    // 0x180fc3d76: lea r11, [r8 + rax]
    r11 = v4920;

    // 0x180fc3d7a: add r14, r11
    r14 = v4922;

    // 0x180fc3d7d: add r14, qword ptr [rbp - 8]
    r14 = v4924;

    // 0x180fc3d81: add r14, r9
    r14 = v4932;

    // 0x180fc3d84: mov r9, qword ptr [rbp - 0x28]
    r9 = v4782;

    // 0x180fc3d99: add r14, rcx
    r14 = v4956;

    // 0x180fc3da9: sub r13, rsi
    r13 = t139;

    // 0x180fc3db6: add rdi, r13
    rdi = t140;

    // 0x180fc3dc3: mov rax, r15
    rax = v4736;

    // 0x180fc3dde: or rax, qword ptr [rbp - 0x98]
    rax = v2874;

    // 0x180fc3dec: sub r13, r8
    r13 = v5037;

    // 0x180fc3def: mov r8, qword ptr [rbp - 0x10]
    r8 = v4749;

    // 0x180fc3df7: sub rdx, r13
    rdx = v4868;

    // 0x180fc3e04: add rcx, rdx
    rcx = t141;

    // 0x180fc3e07: mov rdx, r9
    rdx = v4948;

    // 0x180fc3e0e: or rdx, r8
    rdx = v5047;

    // 0x180fc3e1e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4338;

    // 0x180fc3e22: or rax, r12
    rax = v5030;

    // 0x180fc3e25: or rax, rdx
    rax = v5096;

    // 0x180fc3e28: imul rdi, rax
    rdi = v4991;

    // 0x180fc3e2c: add r8, rdi
    r8 = t142;

    // 0x180fc3e2f: mov r9, qword ptr [rbp - 0x20]
    r9 = v2673;

    // 0x180fc3e3a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3792;

    // 0x180fc3e3e: mov rsi, rdi
    rsi = v5146;

    // 0x180fc3e41: mov r8, qword ptr [rbp - 0x58]
    r8 = v3805;

    // 0x180fc3e45: sub rsi, r8
    rsi = t143;

    // 0x180fc3e48: imul rsi, rax
    rsi = v5152;

    // 0x180fc3e4c: add rsi, r8
    rsi = t144;

    // 0x180fc3e53: sub r8, rdi
    r8 = t145;

    // 0x180fc3e56: imul r8, rax
    r8 = v5183;

    // 0x180fc3e5a: add r8, rdi
    r8 = t146;

    // 0x180fc3e64: mov esi, dword ptr [rbp - 0x38]
    rsi = t147;

    // 0x180fc3e67: mov r8, qword ptr [rbp - 0x78]
    r8 = v3807;

    // 0x180fc3e6b: sub r8, rsi
    r8 = t148;

    // 0x180fc3e6e: imul r8, rax
    r8 = v5219;

    // 0x180fc3e72: add r8, rsi
    r8 = t149;

    // 0x180fc3e7c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3003;

    // 0x180fc3e83: sub rsi, rdi
    rsi = t150;

    // 0x180fc3e86: imul rsi, rax
    rsi = v5252;

    // 0x180fc3e8a: add rsi, rdi
    rsi = t151;

    // 0x180fc3e94: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3766;

    // 0x180fc3ea8: add rax, rbx
    rax = t152;

    // 0x180fc3eb2: sub r15, rax
    r15 = v5315;

    // 0x180fc3ec2: add rax, r10
    rax = v5003;

    // 0x180fc3ed6: add rdi, rsi
    rdi = v5351;

    // 0x180fc3ee0: mov r8, qword ptr [rbp - 0x80]
    r8 = v3779;

    // 0x180fc3ee7: add r11, r13
    r11 = v5384;

    // 0x180fc3ef7: add rax, rcx
    rax = v5402;

    // 0x180fc3f01: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3887;

    // 0x180fc3f05: or rdi, qword ptr [rbp - 0x88]
    rdi = v3655;

    // 0x180fc3f32: add rcx, rdi
    rcx = v5450;

    // 0x180fc3f3a: sub rdi, rcx
    rdi = v5446;

    // 0x180fc3f47: add rsi, rdi
    rsi = v5472;

    // 0x180fc3f55: sub rdi, rsi
    rdi = v5464;

    // 0x180fc3f58: mov r10, rdi
    r10 = v5494;

    // 0x180fc3f65: add rdi, r10
    rdi = v5504;

    // 0x180fc3f6c: add rax, r8
    rax = v5382;

    // 0x180fc3f6f: add rax, rcx
    rax = v5518;

    // 0x180fc3f72: add rax, rsi
    rax = v5526;

    // 0x180fc3f75: add rax, rdi
    rax = v5534;

    // 0x180fc3f88: mov r12, r9
    r12 = v5122;

    // 0x180fc3f92: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5363;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5410;

    // 0x18039059f: mov rsp, r12
    rsp = v5568;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;

    // 0x1803905d6: mov r12, rsp
    r12 = v6391;

    // 0x180fc3664: mov rbp, rsp
    rbp = v6483;

    // 0x180fc366e: mov r11, qword ptr [r12 + 0x38]
    r11 = v5114;

    // 0x180fc367f: mov r10, qword ptr [r12 + 0x198]
    r10 = v6444;

    // 0x180fc36e8: mov rsi, r8
    rsi = v6611;

    // 0x180fc36fb: imul rdi, rdx
    rdi = v6631;

    // 0x180fc3740: mov r14, qword ptr [r12 + 0x170]
    r14 = v5264;

    // 0x180fc3748: imul r9, rdx
    r9 = v6708;

    // 0x180fc3759: mov r15, r10
    r15 = v6520;

    // 0x180fc3762: shr r11, cl
    r11 = t164;

    // 0x180fc3773: mov r9, r14
    r9 = v6716;

    // 0x180fc3776: xor r9, r8
    r9 = t165;

    // 0x180fc3779: imul r9, r8
    r9 = t166;

    // 0x180fc377d: mov rcx, r9
    rcx = v6797;

    // 0x180fc3780: shr rcx, 0x3c
    rcx = t167;

    // 0x180fc3784: mov rdx, r9
    rdx = v6797;

    // 0x180fc3787: shr rdx, 0x20
    rdx = t168;

    // 0x180fc378b: shr rdx, cl
    rdx = t169;

    // 0x180fc3798: mov r11, r14
    r11 = v6716;

    // 0x180fc379b: xor r11, r10
    r11 = t170;

    // 0x180fc379e: imul r11, r10
    r11 = t171;

    // 0x180fc37a2: mov rcx, r11
    rcx = v6837;

    // 0x180fc37a5: shr rcx, 0x3c
    rcx = t172;

    // 0x180fc37a9: mov rbx, r11
    rbx = v6837;

    // 0x180fc37ac: shr rbx, 0x20
    rbx = t173;

    // 0x180fc37b0: shr rbx, cl
    rbx = t174;

    // 0x180fc37b3: xor rdx, r9
    rdx = t175;

    // 0x180fc37b6: imul rdx, r8
    rdx = t176;

    // 0x180fc37ba: xor rbx, r11
    rbx = t177;

    // 0x180fc37bd: imul rbx, r10
    rbx = t178;

    // 0x180fc37c1: xor rbx, rdx
    rbx = t179;

    // 0x180fc37ce: add r8, rbx
    r8 = t180;

    // 0x180fc37db: mov r10, r14
    r10 = v6716;

    // 0x180fc37de: xor r10, r9
    r10 = t181;

    // 0x180fc37e1: imul r10, r9
    r10 = t182;

    // 0x180fc37e5: mov rcx, r10
    rcx = v6916;

    // 0x180fc37e8: shr rcx, 0x3c
    rcx = t183;

    // 0x180fc37ec: mov r11, r10
    r11 = v6916;

    // 0x180fc37ef: shr r11, 0x20
    r11 = t184;

    // 0x180fc37f3: shr r11, cl
    r11 = t185;

    // 0x180fc37f6: xor r11, r10
    r11 = t186;

    // 0x180fc37f9: imul r11, r9
    r11 = t187;

    // 0x180fc37fd: xor r11, rdx
    r11 = t188;

    // 0x180fc380a: xor r9, r11
    r9 = t189;

    // 0x180fc3817: mov r11, r14
    r11 = v6716;

    // 0x180fc3821: xor r11, r10
    r11 = t190;

    // 0x180fc3824: imul r11, r10
    r11 = t191;

    // 0x180fc3828: mov rcx, r11
    rcx = v6994;

    // 0x180fc382b: shr rcx, 0x3c
    rcx = t192;

    // 0x180fc382f: mov rbx, r11
    rbx = v6994;

    // 0x180fc3832: shr rbx, 0x20
    rbx = t193;

    // 0x180fc3836: shr rbx, cl
    rbx = t194;

    // 0x180fc3839: xor rbx, r11
    rbx = t195;

    // 0x180fc383c: imul rbx, r10
    rbx = t196;

    // 0x180fc3840: xor rbx, rdx
    rbx = t197;

    // 0x180fc384d: xor rcx, rbx
    rcx = t198;

    // 0x180fc3852: or rcx, r9
    rcx = t199;

    // 0x180fc3855: sete bl
    rbx = t200;

    // 0x180fc3862: mov r10, r14
    r10 = v6716;

    // 0x180fc3865: xor r10, r9
    r10 = t201;

    // 0x180fc3868: imul r10, r9
    r10 = t202;

    // 0x180fc386c: mov rcx, r10
    rcx = v7077;

    // 0x180fc386f: shr rcx, 0x3c
    rcx = t203;

    // 0x180fc3873: mov r11, r10
    r11 = v7077;

    // 0x180fc3876: shr r11, 0x20
    r11 = t204;

    // 0x180fc387a: shr r11, cl
    r11 = t205;

    // 0x180fc387d: xor r11, r10
    r11 = t206;

    // 0x180fc3880: imul r11, r9
    r11 = t207;

    // 0x180fc3884: xor r11, rdx
    r11 = t208;

    // 0x180fc3899: sete dil
    rdi = t209;

    // 0x180fc389d: and edi, ebx
    rdi = t210;

    // 0x180fc389f: imul rdi, r8
    rdi = t211;

    // 0x180fc38b9: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180fc38cb: mov r10, rdx
    r10 = v7180;

    // 0x180fc38ce: xor r10, r9
    r10 = t212;

    // 0x180fc38d1: imul r10, r9
    r10 = t213;

    // 0x180fc38d5: mov rcx, r10
    rcx = v7193;

    // 0x180fc38d8: shr rcx, 0x3c
    rcx = t214;

    // 0x180fc38dc: mov r8, r10
    r8 = v7193;

    // 0x180fc38df: shr r8, 0x20
    r8 = t215;

    // 0x180fc38e3: shr r8, cl
    r8 = t216;

    // 0x180fc38e6: xor r8, r10
    r8 = t217;

    // 0x180fc38e9: imul r8, r9
    r8 = t218;

    // 0x180fc38f7: mov r11, rdx
    r11 = v7180;

    // 0x180fc38fa: xor r11, r10
    r11 = t219;

    // 0x180fc38fd: imul r11, r10
    r11 = t220;

    // 0x180fc3901: mov rcx, r11
    rcx = v7244;

    // 0x180fc3904: shr rcx, 0x3c
    rcx = t221;

    // 0x180fc3908: mov r9, r11
    r9 = v7244;

    // 0x180fc390b: shr r9, 0x20
    r9 = t222;

    // 0x180fc390f: shr r9, cl
    r9 = t223;

    // 0x180fc3912: xor r9, r11
    r9 = t224;

    // 0x180fc3915: imul r9, r10
    r9 = t225;

    // 0x180fc3919: xor r9, r8
    r9 = t226;

    // 0x180fc3926: mov r11, rdx
    r11 = v7180;

    // 0x180fc3929: xor r11, r10
    r11 = t227;

    // 0x180fc392c: imul r11, r10
    r11 = t228;

    // 0x180fc3930: mov rcx, r11
    rcx = v7302;

    // 0x180fc3933: shr rcx, 0x3c
    rcx = t229;

    // 0x180fc3937: mov r14, r11
    r14 = v7302;

    // 0x180fc393a: shr r14, 0x20
    r14 = t230;

    // 0x180fc393e: shr r14, cl
    r14 = t231;

    // 0x180fc394b: xor rcx, r9
    rcx = t232;

    // 0x180fc394e: xor r14, r11
    r14 = t233;

    // 0x180fc3951: imul r14, r10
    r14 = t234;

    // 0x180fc3955: xor r14, r8
    r14 = t235;

    // 0x180fc3962: xor r9, r14
    r9 = t236;

    // 0x180fc3980: sub r13, rdi
    r13 = t237;

    // 0x180fc3983: add r13, 0x3263f
    r13 = t238;

    // 0x180fc398a: imul r13, r10
    r13 = v7408;

    // 0x180fc3992: or r9, rcx
    r9 = t239;

    // 0x180fc3995: sete r9b
    r9 = t240;

    // 0x180fc39a3: mov r14, rdx
    r14 = v7180;

    // 0x180fc39a6: xor r14, r10
    r14 = t241;

    // 0x180fc39a9: imul r14, r10
    r14 = t242;

    // 0x180fc39ad: mov rcx, r14
    rcx = v7451;

    // 0x180fc39b0: shr rcx, 0x3c
    rcx = t243;

    // 0x180fc39b4: mov r11, r14
    r11 = v7451;

    // 0x180fc39b7: shr r11, 0x20
    r11 = t244;

    // 0x180fc39bb: shr r11, cl
    r11 = t245;

    // 0x180fc39be: mov rcx, qword ptr [r12]
    rcx = v6423;

    // 0x180fc39cf: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5164;

    // 0x180fc39d8: mov r15, qword ptr [r12 + 0x80]
    r15 = v5195;

    // 0x180fc39e0: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v5231;

    // 0x180fc39f6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6670;

    // 0x180fc39fe: xor r11, r14
    r11 = t246;

    // 0x180fc3a01: imul r11, r10
    r11 = t247;

    // 0x180fc3a05: and bl, r9b
    rbx = t248;

    // 0x180fc3a08: xor r11, r8
    r11 = t249;

    // 0x180fc3a21: sete cl
    rcx = t250;

    // 0x180fc3a24: movzx eax, bl
    rax = t251;

    // 0x180fc3a27: and ecx, eax
    rcx = t252;

    // 0x180fc3a29: mov rbx, rcx
    rbx = v7604;

    // 0x180fc3a3a: xor rdx, rax
    rdx = t253;

    // 0x180fc3a3d: imul rdx, rax
    rdx = t254;

    // 0x180fc3a41: mov rcx, rdx
    rcx = v7633;

    // 0x180fc3a44: shr rcx, 0x3c
    rcx = t255;

    // 0x180fc3a48: mov rsi, rdx
    rsi = v7633;

    // 0x180fc3a4b: shr rsi, 0x20
    rsi = t256;

    // 0x180fc3a4f: shr rsi, cl
    rsi = t257;

    // 0x180fc3a52: xor rsi, rdx
    rsi = t258;

    // 0x180fc3a55: imul rsi, rax
    rsi = t259;

    // 0x180fc3a59: xor rsi, r8
    rsi = t260;

    // 0x180fc3a5c: lea r8, [rdi + r13]
    r8 = t261;

    // 0x180fc3a60: sub rsi, r8
    rsi = t262;

    // 0x180fc3a6d: mov r10, r15
    r10 = v7519;

    // 0x180fc3a70: xor r10, r9
    r10 = t263;

    // 0x180fc3a73: imul r10, r9
    r10 = t264;

    // 0x180fc3a77: mov rcx, r10
    rcx = v7701;

    // 0x180fc3a7a: shr rcx, 0x3c
    rcx = t265;

    // 0x180fc3a7e: mov rdx, r10
    rdx = v7701;

    // 0x180fc3a81: shr rdx, 0x20
    rdx = t266;

    // 0x180fc3a85: shr rdx, cl
    rdx = t267;

    // 0x180fc3a92: add r14, rsi
    r14 = t268;

    // 0x180fc3a95: xor rdx, r10
    rdx = t269;

    // 0x180fc3a98: imul rdx, r9
    rdx = t270;

    // 0x180fc3aa6: mov r10, r15
    r10 = v7519;

    // 0x180fc3aa9: xor r10, r9
    r10 = t271;

    // 0x180fc3aac: imul r10, r9
    r10 = t272;

    // 0x180fc3ab0: mov rcx, r10
    rcx = v7762;

    // 0x180fc3ab3: shr rcx, 0x3c
    rcx = t273;

    // 0x180fc3ab7: mov rsi, r10
    rsi = v7762;

    // 0x180fc3aba: shr rsi, 0x20
    rsi = t274;

    // 0x180fc3abe: shr rsi, cl
    rsi = t275;

    // 0x180fc3ac1: xor rsi, r10
    rsi = t276;

    // 0x180fc3ac4: imul rsi, r9
    rsi = t277;

    // 0x180fc3ac8: xor rsi, rdx
    rsi = t278;

    // 0x180fc3ad5: mov r10, r15
    r10 = v7519;

    // 0x180fc3ad8: xor r10, r9
    r10 = t279;

    // 0x180fc3adb: imul r10, r9
    r10 = t280;

    // 0x180fc3adf: mov rcx, r10
    rcx = v7820;

    // 0x180fc3ae2: shr rcx, 0x3c
    rcx = t281;

    // 0x180fc3ae6: mov r11, r10
    r11 = v7820;

    // 0x180fc3ae9: shr r11, 0x20
    r11 = t282;

    // 0x180fc3aed: shr r11, cl
    r11 = t283;

    // 0x180fc3afa: xor rcx, rsi
    rcx = t284;

    // 0x180fc3afd: xor r11, r10
    r11 = t285;

    // 0x180fc3b00: imul r11, r9
    r11 = t286;

    // 0x180fc3b04: xor r11, rdx
    r11 = t287;

    // 0x180fc3b11: xor rsi, r11
    rsi = t288;

    // 0x180fc3b14: imul r14, rbx
    r14 = t289;

    // 0x180fc3b18: mov rax, qword ptr [rbp - 0x30]
    rax = v6751;

    // 0x180fc3b23: add r8, r14
    r8 = t290;

    // 0x180fc3b30: sub r12, r8
    r12 = t291;

    // 0x180fc3b3e: or rsi, rcx
    rsi = t292;

    // 0x180fc3b41: sete sil
    rsi = t293;

    // 0x180fc3b53: mov rbx, r15
    rbx = v7519;

    // 0x180fc3b56: xor rbx, r9
    rbx = t294;

    // 0x180fc3b59: imul rbx, r9
    rbx = t295;

    // 0x180fc3b5d: mov rcx, rbx
    rcx = v7968;

    // 0x180fc3b60: shr rcx, 0x3c
    rcx = t296;

    // 0x180fc3b64: mov r11, rbx
    r11 = v7968;

    // 0x180fc3b67: shr r11, 0x20
    r11 = t297;

    // 0x180fc3b6b: shr r11, cl
    r11 = t298;

    // 0x180fc3b78: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6730;

    // 0x180fc3b7c: mov r10, qword ptr [rbp - 8]
    r10 = v6768;

    // 0x180fc3b84: xor r11, rbx
    r11 = t299;

    // 0x180fc3b87: imul r11, r9
    r11 = t300;

    // 0x180fc3b8b: and sil, al
    rsi = t301;

    // 0x180fc3b8e: xor r11, rdx
    r11 = t302;

    // 0x180fc3ba3: sete al
    rax = t303;

    // 0x180fc3bba: xor r15, rsi
    r15 = t304;

    // 0x180fc3bbd: imul r15, rsi
    r15 = t305;

    // 0x180fc3bc1: mov rcx, r15
    rcx = v8082;

    // 0x180fc3bc4: shr rcx, 0x3c
    rcx = t306;

    // 0x180fc3bc8: mov rbx, r15
    rbx = v8082;

    // 0x180fc3bcb: shr rbx, 0x20
    rbx = t307;

    // 0x180fc3bcf: shr rbx, cl
    rbx = t308;

    // 0x180fc3bd2: xor rbx, r15
    rbx = t309;

    // 0x180fc3bd5: imul rbx, rsi
    rbx = t310;

    // 0x180fc3bd9: xor rbx, rdx
    rbx = t311;

    // 0x180fc3bdc: mov rcx, rbx
    rcx = v8122;

    // 0x180fc3bdf: sub rcx, r8
    rcx = t312;

    // 0x180fc3be2: sub rcx, r12
    rcx = v8131;

    // 0x180fc3bef: add r10, rcx
    r10 = t313;

    // 0x180fc3bfe: add r8, rax
    r8 = v7902;

    // 0x180fc3c01: mov r13, qword ptr [rbp - 0x38]
    r13 = v6505;

    // 0x180fc3c05: mov rdx, r13
    rdx = v8182;

    // 0x180fc3c12: xor rdx, rax
    rdx = t314;

    // 0x180fc3c15: imul rdx, rax
    rdx = t315;

    // 0x180fc3c19: mov rcx, rdx
    rcx = v8195;

    // 0x180fc3c1c: shr rcx, 0x3c
    rcx = t316;

    // 0x180fc3c20: mov r11, rdx
    r11 = v8195;

    // 0x180fc3c23: shr r11, 0x20
    r11 = t317;

    // 0x180fc3c27: shr r11, cl
    r11 = t318;

    // 0x180fc3c34: sub r9, r8
    r9 = t319;

    // 0x180fc3c37: xor r11, rdx
    r11 = t320;

    // 0x180fc3c3a: imul r11, rax
    r11 = t321;

    // 0x180fc3c3e: mov rdx, r13
    rdx = v8182;

    // 0x180fc3c4b: xor rdx, r8
    rdx = t322;

    // 0x180fc3c4e: imul rdx, r8
    rdx = t323;

    // 0x180fc3c52: mov rcx, rdx
    rcx = v8256;

    // 0x180fc3c55: shr rcx, 0x3c
    rcx = t324;

    // 0x180fc3c59: mov rdi, rdx
    rdi = v8256;

    // 0x180fc3c5c: shr rdi, 0x20
    rdi = t325;

    // 0x180fc3c60: shr rdi, cl
    rdi = t326;

    // 0x180fc3c63: xor rdi, rdx
    rdi = t327;

    // 0x180fc3c66: imul rdi, r8
    rdi = t328;

    // 0x180fc3c6a: xor r11, rdi
    r11 = t329;

    // 0x180fc3c77: xor rdx, r11
    rdx = t330;

    // 0x180fc3c7a: mov r8, r13
    r8 = v8182;

    // 0x180fc3c87: xor r8, rsi
    r8 = t331;

    // 0x180fc3c8a: imul r8, rsi
    r8 = t332;

    // 0x180fc3c8e: mov rcx, r8
    rcx = v8323;

    // 0x180fc3c91: shr rcx, 0x3c
    rcx = t333;

    // 0x180fc3c95: mov r11, r8
    r11 = v8323;

    // 0x180fc3c98: shr r11, 0x20
    r11 = t334;

    // 0x180fc3c9c: shr r11, cl
    r11 = t335;

    // 0x180fc3c9f: xor r11, r8
    r11 = t336;

    // 0x180fc3ca2: imul r11, rsi
    r11 = t337;

    // 0x180fc3ca6: xor r11, rdi
    r11 = t338;

    // 0x180fc3ca9: mov rax, r13
    rax = v8182;

    // 0x180fc3cb6: xor rax, r8
    rax = t339;

    // 0x180fc3cb9: imul rax, r8
    rax = t340;

    // 0x180fc3cbd: mov rcx, rax
    rcx = v8381;

    // 0x180fc3cc0: shr rcx, 0x3c
    rcx = t341;

    // 0x180fc3cc4: mov rsi, rax
    rsi = v8381;

    // 0x180fc3cc7: shr rsi, 0x20
    rsi = t342;

    // 0x180fc3ccb: shr rsi, cl
    rsi = t343;

    // 0x180fc3cd8: xor rcx, r11
    rcx = t344;

    // 0x180fc3cdb: or rcx, rdx
    rcx = t345;

    // 0x180fc3cde: xor rsi, rax
    rsi = t346;

    // 0x180fc3ce1: imul rsi, r8
    rsi = t347;

    // 0x180fc3ce5: xor rsi, rdi
    rsi = t348;

    // 0x180fc3cf2: xor rax, rsi
    rax = t349;

    // 0x180fc3cf5: mov r15, qword ptr [rbp - 0x30]
    r15 = v6751;

    // 0x180fc3cfc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6548;

    // 0x180fc3d10: or rax, rcx
    rax = t350;

    // 0x180fc3d13: sete dl
    rdx = t351;

    // 0x180fc3d1c: mov rax, r13
    rax = v8182;

    // 0x180fc3d29: xor rax, rsi
    rax = t352;

    // 0x180fc3d2c: imul rax, rsi
    rax = t353;

    // 0x180fc3d30: mov rcx, rax
    rcx = v8528;

    // 0x180fc3d33: shr rcx, 0x3c
    rcx = t354;

    // 0x180fc3d37: mov rdx, rax
    rdx = v8528;

    // 0x180fc3d3a: shr rdx, 0x20
    rdx = t355;

    // 0x180fc3d3e: shr rdx, cl
    rdx = t356;

    // 0x180fc3d41: xor rdx, rax
    rdx = t357;

    // 0x180fc3d44: imul rdx, rsi
    rdx = t358;

    // 0x180fc3d48: xor rdx, rdi
    rdx = t359;

    // 0x180fc3d4b: add r14, qword ptr [rbp - 0x48]
    r14 = t360;

    // 0x180fc3d4f: mov r8, qword ptr [rbp - 0x50]
    r8 = v7146;

    // 0x180fc3d53: sub rdx, r8
    rdx = t361;

    // 0x180fc3d56: mov rax, rdx
    rax = v8585;

    // 0x180fc3d59: sub rax, r14
    rax = t362;

    // 0x180fc3d5c: sub rax, r12
    rax = v8595;

    // 0x180fc3d5f: sub rax, r10
    rax = v8603;

    // 0x180fc3d62: sub rax, r9
    rax = v8611;

    // 0x180fc3d6f: add rcx, rax
    rcx = t363;

    // 0x180fc3d72: mov rax, qword ptr [rbp - 0x40]
    rax = v7480;

    // 0x180fc3d76: lea r11, [r8 + rax]
    r11 = t364;

    // 0x180fc3d7a: add r14, r11
    r14 = t365;

    // 0x180fc3d7d: add r14, qword ptr [rbp - 8]
    r14 = v8641;

    // 0x180fc3d81: add r14, r9
    r14 = v8649;

    // 0x180fc3d84: mov r9, qword ptr [rbp - 0x28]
    r9 = v8499;

    // 0x180fc3d96: add r14, rax
    r14 = t366;

    // 0x180fc3d99: add r14, rcx
    r14 = v8673;

    // 0x180fc3da9: sub r13, rsi
    r13 = t367;

    // 0x180fc3db6: add rdi, r13
    rdi = t368;

    // 0x180fc3dc3: mov rax, r15
    rax = v8453;

    // 0x180fc3dde: or rax, qword ptr [rbp - 0x98]
    rax = v6587;

    // 0x180fc3dec: sub r13, r8
    r13 = t369;

    // 0x180fc3def: mov r8, qword ptr [rbp - 0x10]
    r8 = v8466;

    // 0x180fc3df7: sub rdx, r13
    rdx = v8585;

    // 0x180fc3e04: add rcx, rdx
    rcx = t370;

    // 0x180fc3e07: mov rdx, r9
    rdx = v8665;

    // 0x180fc3e0e: or rdx, r8
    rdx = v8764;

    // 0x180fc3e1e: mov r12, qword ptr [rbp - 0x18]
    r12 = v8055;

    // 0x180fc3e22: or rax, r12
    rax = v8747;

    // 0x180fc3e25: or rax, rdx
    rax = v8813;

    // 0x180fc3e28: imul rdi, rax
    rdi = v8708;

    // 0x180fc3e2c: add r8, rdi
    r8 = t371;

    // 0x180fc3e2f: mov r9, qword ptr [rbp - 0x20]
    r9 = v6400;

    // 0x180fc3e3a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7506;

    // 0x180fc3e3e: mov rsi, rdi
    rsi = v8863;

    // 0x180fc3e41: mov r8, qword ptr [rbp - 0x58]
    r8 = v7519;

    // 0x180fc3e45: sub rsi, r8
    rsi = t372;

    // 0x180fc3e48: imul rsi, rax
    rsi = v8869;

    // 0x180fc3e4c: add rsi, r8
    rsi = t373;

    // 0x180fc3e53: sub r8, rdi
    r8 = t374;

    // 0x180fc3e56: imul r8, rax
    r8 = v8900;

    // 0x180fc3e5a: add r8, rdi
    r8 = t375;

    // 0x180fc3e64: mov esi, dword ptr [rbp - 0x38]
    rsi = t376;

    // 0x180fc3e67: mov r8, qword ptr [rbp - 0x78]
    r8 = v7521;

    // 0x180fc3e6b: sub r8, rsi
    r8 = t377;

    // 0x180fc3e6e: imul r8, rax
    r8 = v8936;

    // 0x180fc3e72: add r8, rsi
    r8 = t378;

    // 0x180fc3e7c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6716;

    // 0x180fc3e83: sub rsi, rdi
    rsi = t379;

    // 0x180fc3e86: imul rsi, rax
    rsi = v8969;

    // 0x180fc3e8a: add rsi, rdi
    rsi = t380;

    // 0x180fc3e94: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7480;

    // 0x180fc3ea8: add rax, rbx
    rax = t381;

    // 0x180fc3eb2: sub r15, rax
    r15 = v9032;

    // 0x180fc3ec2: add rax, r10
    rax = v8720;

    // 0x180fc3ed6: add rdi, rsi
    rdi = v9068;

    // 0x180fc3ee0: mov r8, qword ptr [rbp - 0x80]
    r8 = v7493;

    // 0x180fc3ee4: add r11, r8
    r11 = t382;

    // 0x180fc3ee7: add r11, r13
    r11 = v9101;

    // 0x180fc3ef4: add rax, r11
    rax = t383;

    // 0x180fc3ef7: add rax, rcx
    rax = v9119;

    // 0x180fc3f01: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7604;

    // 0x180fc3f05: or rdi, qword ptr [rbp - 0x88]
    rdi = t384;

    // 0x180fc3f16: imul rax, rdi
    rax = t385;

    // 0x180fc3f24: imul rdi, rcx
    rdi = t386;

    // 0x180fc3f32: add rcx, rdi
    rcx = t387;

    // 0x180fc3f3a: sub rdi, rcx
    rdi = v9163;

    // 0x180fc3f47: add rsi, rdi
    rsi = t388;

    // 0x180fc3f4a: add rsi, 0x4aec3
    rsi = t389;

    // 0x180fc3f55: sub rdi, rsi
    rdi = v9181;

    // 0x180fc3f58: mov r10, rdi
    r10 = v9211;

    // 0x180fc3f65: add rdi, r10
    rdi = t390;

    // 0x180fc3f6c: add rax, r8
    rax = t391;

    // 0x180fc3f6f: add rax, rcx
    rax = v9235;

    // 0x180fc3f72: add rax, rsi
    rax = v9243;

    // 0x180fc3f75: add rax, rdi
    rax = v9251;

    // 0x180fc3f82: add rcx, rax
    rcx = t392;

    // 0x180fc3f85: add rcx, r14
    rcx = t393;

    // 0x180fc3f88: mov r12, r9
    r12 = v8839;

    // 0x180fc3f92: pop rbp
    rbp = v5578;

    // 0x1803c2bc7: mov rsp, r12
    rsp = v9285;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8831;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8881;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8912;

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
    r9 = v8948;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v8981;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c2bd7: ret
    rsp = 0x7fff001ff040;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t401;
    *(uint8_t*)0x7fff001fee7e = t402;
    *(uint8_t*)0x7fff001fee7d = t403;
    *(uint8_t*)0x7fff001fee7c = t404;
    *(uint8_t*)0x7fff001fee7b = t405;
    *(uint8_t*)0x7fff001fee7a = t406;
    *(uint8_t*)0x7fff001fee79 = t407;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t415;
    *(uint8_t*)0x7fff001feebe = t416;
    *(uint8_t*)0x7fff001feebd = t417;
    *(uint8_t*)0x7fff001feebc = t418;
    *(uint8_t*)0x7fff001feebb = t419;
    *(uint8_t*)0x7fff001feeba = t420;
    *(uint8_t*)0x7fff001feeb9 = t421;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t422;
    *(uint8_t*)0x7fff001feec6 = t423;
    *(uint8_t*)0x7fff001feec5 = t424;
    *(uint8_t*)0x7fff001feec4 = t425;
    *(uint8_t*)0x7fff001feec3 = t426;
    *(uint8_t*)0x7fff001feec2 = t427;
    *(uint8_t*)0x7fff001feec1 = t428;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t429;
    *(uint8_t*)0x7fff001feee6 = t430;
    *(uint8_t*)0x7fff001feee5 = t431;
    *(uint8_t*)0x7fff001feee4 = t432;
    *(uint8_t*)0x7fff001feee3 = t433;
    *(uint8_t*)0x7fff001feee2 = t434;
    *(uint8_t*)0x7fff001feee1 = t435;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t436;
    *(uint8_t*)0x7fff001feefe = t437;
    *(uint8_t*)0x7fff001feefd = t438;
    *(uint8_t*)0x7fff001feefc = t439;
    *(uint8_t*)0x7fff001feefb = t440;
    *(uint8_t*)0x7fff001feefa = t441;
    *(uint8_t*)0x7fff001feef9 = t442;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t443;
    *(uint8_t*)0x7fff001fef0e = t444;
    *(uint8_t*)0x7fff001fef0d = t445;
    *(uint8_t*)0x7fff001fef0c = t446;
    *(uint8_t*)0x7fff001fef0b = t447;
    *(uint8_t*)0x7fff001fef0a = t448;
    *(uint8_t*)0x7fff001fef09 = t449;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t450;
    *(uint8_t*)0x7fff001fef36 = t451;
    *(uint8_t*)0x7fff001fef35 = t452;
    *(uint8_t*)0x7fff001fef34 = t453;
    *(uint8_t*)0x7fff001fef33 = t454;
    *(uint8_t*)0x7fff001fef32 = t455;
    *(uint8_t*)0x7fff001fef31 = t456;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t457;
    *(uint8_t*)0x7fff001fef66 = t458;
    *(uint8_t*)0x7fff001fef65 = t459;
    *(uint8_t*)0x7fff001fef64 = t460;
    *(uint8_t*)0x7fff001fef63 = t461;
    *(uint8_t*)0x7fff001fef62 = t462;
    *(uint8_t*)0x7fff001fef61 = t463;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t464;
    *(uint8_t*)0x7fff001fef7e = t465;
    *(uint8_t*)0x7fff001fef7d = t466;
    *(uint8_t*)0x7fff001fef7c = t467;
    *(uint8_t*)0x7fff001fef7b = t468;
    *(uint8_t*)0x7fff001fef7a = t469;
    *(uint8_t*)0x7fff001fef79 = t470;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t471;
    *(uint8_t*)0x7fff001fefbe = t472;
    *(uint8_t*)0x7fff001fefbd = t473;
    *(uint8_t*)0x7fff001fefbc = t474;
    *(uint8_t*)0x7fff001fefbb = t475;
    *(uint8_t*)0x7fff001fefba = t476;
    *(uint8_t*)0x7fff001fefb9 = t477;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e6bf6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181281b53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181281b64: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180fc3663: push rbp
    *(uint8_t*)0x7fff001fee37 = t471;
    *(uint8_t*)0x7fff001fee36 = t472;
    *(uint8_t*)0x7fff001fee35 = t473;
    *(uint8_t*)0x7fff001fee34 = t474;
    *(uint8_t*)0x7fff001fee33 = t475;
    *(uint8_t*)0x7fff001fee32 = t476;
    *(uint8_t*)0x7fff001fee31 = t477;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180fc3673: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t478;
    *(uint8_t*)0x7fff001fedfe = t479;
    *(uint8_t*)0x7fff001fedfd = t480;
    *(uint8_t*)0x7fff001fedfc = t481;
    *(uint8_t*)0x7fff001fedfb = t482;
    *(uint8_t*)0x7fff001fedfa = t483;
    *(uint8_t*)0x7fff001fedf9 = t484;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x180fc36a0: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x2ceca82294107b20;

    // 0x180fc36a7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x180fc36b5: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x6efa92f81eda1704;

    // 0x180fc36c6: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x6efa92f81eda1703;

    // 0x180fc36d1: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2874;

    // 0x180fc371f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2957;

    // 0x180fc3752: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3017;

    // 0x180fc3765: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t485;
    *(uint8_t*)0x7fff001fee2e = t486;
    *(uint8_t*)0x7fff001fee2d = t487;
    *(uint8_t*)0x7fff001fee2c = t488;
    *(uint8_t*)0x7fff001fee2b = t489;
    *(uint8_t*)0x7fff001fee2a = t490;
    *(uint8_t*)0x7fff001fee29 = t491;
    *(uint64_t*)0x7fff001fee28 = v3055;

    // 0x180fc381a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3003;

    // 0x180fc3891: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xefb1d646188a842a;

    // 0x180fc38af: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xef1fc54fa92f9418;

    // 0x180fc38b2: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3038;

    // 0x180fc396b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3655;

    // 0x180fc397c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3432;

    // 0x180fc398e: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3702;

    // 0x180fc39c2: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3766;

    // 0x180fc39cb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v3779;

    // 0x180fc39d4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t492;
    *(uint8_t*)0x7fff001fedc6 = t493;
    *(uint8_t*)0x7fff001fedc5 = t494;
    *(uint8_t*)0x7fff001fedc4 = t495;
    *(uint8_t*)0x7fff001fedc3 = t496;
    *(uint8_t*)0x7fff001fedc2 = t497;
    *(uint8_t*)0x7fff001fedc1 = t498;
    *(uint64_t*)0x7fff001fedc0 = v3792;

    // 0x180fc39e8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t499;
    *(uint8_t*)0x7fff001fedbe = t500;
    *(uint8_t*)0x7fff001fedbd = t501;
    *(uint8_t*)0x7fff001fedbc = t502;
    *(uint8_t*)0x7fff001fedbb = t503;
    *(uint8_t*)0x7fff001fedba = t504;
    *(uint8_t*)0x7fff001fedb9 = t505;
    *(uint64_t*)0x7fff001fedb8 = v3807;

    // 0x180fc39fa: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed90 = v3822;

    // 0x180fc3a15: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x180fc3a19: cmp r11, rax
    *(bytes<0>*)<sym> = t506;

    // 0x180fc3a2c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3887;

    // 0x180fc3b36: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4203;

    // 0x180fc3b4f: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t507;
    *(uint8_t*)0x7fff001fedde = t508;
    *(uint8_t*)0x7fff001feddd = t509;
    *(uint8_t*)0x7fff001feddc = t510;
    *(uint8_t*)0x7fff001feddb = t511;
    *(uint8_t*)0x7fff001fedda = t512;
    *(uint8_t*)0x7fff001fedd9 = t513;
    *(uint64_t*)0x7fff001fedd8 = v3805;

    // 0x180fc3b80: mov qword ptr [rcx + rdi], r10
    *(uint8_t*)0x7fff001fed97 = t514;
    *(uint8_t*)0x7fff001fed96 = t515;
    *(uint8_t*)0x7fff001fed95 = t516;
    *(uint8_t*)0x7fff001fed94 = t517;
    *(uint8_t*)0x7fff001fed93 = t518;
    *(uint8_t*)0x7fff001fed92 = t519;
    *(uint8_t*)0x7fff001fed91 = t520;
    *(uint64_t*)0x7fff001fed90 = v4284;

    // 0x180fc3b9b: cmp r11, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x180fc3bac: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4338;

    // 0x180fc3bfa: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4444;

    // 0x180fc3d06: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4749;

    // 0x180fc3d18: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4782;

    // 0x180fc3e33: mov qword ptr [r9], r14
    *(uint64_t*)0x7fff001fee40 = v4964;

    // 0x180fc3e36: mov qword ptr [r9 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t522;
    *(uint8_t*)0x7fff001fee7e = t523;
    *(uint8_t*)0x7fff001fee7d = t524;
    *(uint8_t*)0x7fff001fee7c = t525;
    *(uint8_t*)0x7fff001fee7b = t526;
    *(uint8_t*)0x7fff001fee7a = t527;
    *(uint8_t*)0x7fff001fee79 = t528;
    *(uint64_t*)0x7fff001fee78 = v5114;

    // 0x180fc3e4f: mov qword ptr [r9 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t529;
    *(uint8_t*)0x7fff001feebe = t530;
    *(uint8_t*)0x7fff001feebd = t531;
    *(uint8_t*)0x7fff001feebc = t532;
    *(uint8_t*)0x7fff001feebb = t533;
    *(uint8_t*)0x7fff001feeba = t534;
    *(uint8_t*)0x7fff001feeb9 = t535;
    *(uint64_t*)0x7fff001feeb8 = v5164;

    // 0x180fc3e5d: mov qword ptr [r9 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t536;
    *(uint8_t*)0x7fff001feec6 = t537;
    *(uint8_t*)0x7fff001feec5 = t538;
    *(uint8_t*)0x7fff001feec4 = t539;
    *(uint8_t*)0x7fff001feec3 = t540;
    *(uint8_t*)0x7fff001feec2 = t541;
    *(uint8_t*)0x7fff001feec1 = t542;
    *(uint64_t*)0x7fff001feec0 = v5195;

    // 0x180fc3e64: mov esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t543;

    // 0x180fc3e75: mov qword ptr [r9 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t544;
    *(uint8_t*)0x7fff001fef0e = t545;
    *(uint8_t*)0x7fff001fef0d = t546;
    *(uint8_t*)0x7fff001fef0c = t547;
    *(uint8_t*)0x7fff001fef0b = t548;
    *(uint8_t*)0x7fff001fef0a = t549;
    *(uint8_t*)0x7fff001fef09 = t550;
    *(uint64_t*)0x7fff001fef08 = v5231;

    // 0x180fc3e8d: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t551;
    *(uint8_t*)0x7fff001fefb6 = t552;
    *(uint8_t*)0x7fff001fefb5 = t553;
    *(uint8_t*)0x7fff001fefb4 = t554;
    *(uint8_t*)0x7fff001fefb3 = t555;
    *(uint8_t*)0x7fff001fefb2 = t556;
    *(uint8_t*)0x7fff001fefb1 = t557;
    *(uint64_t*)0x7fff001fefb0 = v5264;

    // 0x180fc3ed9: mov qword ptr [r9 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v5363;

    // 0x180fc3efa: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5410;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5582;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t558;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5273;
    *(uint8_t*)0x7fff001fefee = v5274;
    *(uint8_t*)0x7fff001fefed = v5275;
    *(uint8_t*)0x7fff001fefec = v5276;
    *(uint8_t*)0x7fff001fefeb = v5277;
    *(uint8_t*)0x7fff001fefea = v5278;
    *(uint8_t*)0x7fff001fefe9 = v5279;
    *(uint128_t*)0x7fff001fefe8 = v5668;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t559;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2554;
    *(uint8_t*)0x7fff001fefb6 = v2555;
    *(uint8_t*)0x7fff001fefb5 = v2556;
    *(uint8_t*)0x7fff001fefb4 = v2557;
    *(uint8_t*)0x7fff001fefb3 = v2558;
    *(uint8_t*)0x7fff001fefb2 = v2559;
    *(uint8_t*)0x7fff001fefb1 = v2560;
    *(uint8_t*)0x7fff001fefaf = v2535;
    *(uint8_t*)0x7fff001fefae = v2536;
    *(uint8_t*)0x7fff001fefad = v2537;
    *(uint8_t*)0x7fff001fefac = v2538;
    *(uint8_t*)0x7fff001fefab = v2539;
    *(uint8_t*)0x7fff001fefaa = v2540;
    *(uint8_t*)0x7fff001fefa9 = v2541;
    *(uint128_t*)0x7fff001fefa8 = v5789;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t560;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2543;
    *(uint8_t*)0x7fff001fefa6 = v2544;
    *(uint8_t*)0x7fff001fefa5 = v2545;
    *(uint8_t*)0x7fff001fefa4 = v2546;
    *(uint8_t*)0x7fff001fefa3 = v2547;
    *(uint8_t*)0x7fff001fefa2 = v2548;
    *(uint8_t*)0x7fff001fefa1 = v2549;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5820;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t561;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2475;
    *(uint8_t*)0x7fff001fef76 = v2476;
    *(uint8_t*)0x7fff001fef75 = v2477;
    *(uint8_t*)0x7fff001fef74 = v2478;
    *(uint8_t*)0x7fff001fef73 = v2479;
    *(uint8_t*)0x7fff001fef72 = v2480;
    *(uint8_t*)0x7fff001fef71 = v2481;
    *(uint8_t*)0x7fff001fef70 = v2482;
    *(uint8_t*)0x7fff001fef6f = v2464;
    *(uint8_t*)0x7fff001fef6e = v2465;
    *(uint8_t*)0x7fff001fef6d = v2466;
    *(uint8_t*)0x7fff001fef6c = v2467;
    *(uint8_t*)0x7fff001fef6b = v2468;
    *(uint8_t*)0x7fff001fef6a = v2469;
    *(uint8_t*)0x7fff001fef69 = v2470;
    *(uint128_t*)0x7fff001fef68 = v5911;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t562;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5240;
    *(uint8_t*)0x7fff001fef46 = v5241;
    *(uint8_t*)0x7fff001fef45 = v5242;
    *(uint8_t*)0x7fff001fef44 = v5243;
    *(uint8_t*)0x7fff001fef43 = v5244;
    *(uint8_t*)0x7fff001fef42 = v5245;
    *(uint8_t*)0x7fff001fef41 = v5246;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v6002;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t563;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2376;
    *(uint8_t*)0x7fff001fef36 = v2377;
    *(uint8_t*)0x7fff001fef35 = v2378;
    *(uint8_t*)0x7fff001fef34 = v2379;
    *(uint8_t*)0x7fff001fef33 = v2380;
    *(uint8_t*)0x7fff001fef32 = v2381;
    *(uint8_t*)0x7fff001fef31 = v2382;
    *(uint8_t*)0x7fff001fef2f = v2357;
    *(uint8_t*)0x7fff001fef2e = v2358;
    *(uint8_t*)0x7fff001fef2d = v2359;
    *(uint8_t*)0x7fff001fef2c = v2360;
    *(uint8_t*)0x7fff001fef2b = v2361;
    *(uint8_t*)0x7fff001fef2a = v2362;
    *(uint8_t*)0x7fff001fef29 = v2363;
    *(uint128_t*)0x7fff001fef28 = v6033;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t564;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2365;
    *(uint8_t*)0x7fff001fef26 = v2366;
    *(uint8_t*)0x7fff001fef25 = v2367;
    *(uint8_t*)0x7fff001fef24 = v2368;
    *(uint8_t*)0x7fff001fef23 = v2369;
    *(uint8_t*)0x7fff001fef22 = v2370;
    *(uint8_t*)0x7fff001fef21 = v2371;
    *(uint8_t*)0x7fff001fef1f = v2346;
    *(uint8_t*)0x7fff001fef1e = v2347;
    *(uint8_t*)0x7fff001fef1d = v2348;
    *(uint8_t*)0x7fff001fef1c = v2349;
    *(uint8_t*)0x7fff001fef1b = v2350;
    *(uint8_t*)0x7fff001fef1a = v2351;
    *(uint8_t*)0x7fff001fef19 = v2352;
    *(uint128_t*)0x7fff001fef18 = v6064;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t565;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v5204;
    *(uint8_t*)0x7fff001feefe = v5205;
    *(uint8_t*)0x7fff001feefd = v5206;
    *(uint8_t*)0x7fff001feefc = v5207;
    *(uint8_t*)0x7fff001feefb = v5208;
    *(uint8_t*)0x7fff001feefa = v5209;
    *(uint8_t*)0x7fff001feef9 = v5210;
    *(uint128_t*)0x7fff001feef8 = v6125;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t566;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v5173;
    *(uint8_t*)0x7fff001feef6 = v5174;
    *(uint8_t*)0x7fff001feef5 = v5175;
    *(uint8_t*)0x7fff001feef4 = v5176;
    *(uint8_t*)0x7fff001feef3 = v5177;
    *(uint8_t*)0x7fff001feef2 = v5178;
    *(uint8_t*)0x7fff001feef1 = v5179;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v6156;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x7f;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xb6;
    *(uint128_t*)0x7fff001feec8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t567;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v5136;
    *(uint8_t*)0x7fff001feeb6 = v5137;
    *(uint8_t*)0x7fff001feeb5 = v5138;
    *(uint8_t*)0x7fff001feeb4 = v5139;
    *(uint8_t*)0x7fff001feeb3 = v5140;
    *(uint8_t*)0x7fff001feeb2 = v5141;
    *(uint8_t*)0x7fff001feeb1 = v5142;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6277;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t568;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v5125;
    *(uint8_t*)0x7fff001fee7e = v5126;
    *(uint8_t*)0x7fff001fee7d = v5127;
    *(uint8_t*)0x7fff001fee7c = v5128;
    *(uint8_t*)0x7fff001fee7b = v5129;
    *(uint8_t*)0x7fff001fee7a = v5130;
    *(uint8_t*)0x7fff001fee79 = v5131;
    *(uint128_t*)0x7fff001fee78 = v6368;

    // 0x18089de95: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee78 = v6423;

    // 0x18089dea6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff010 = v6444;

    // 0x180fc3663: push rbp
    *(uint8_t*)0x7fff001fee67 = t569;
    *(uint8_t*)0x7fff001fee66 = t570;
    *(uint8_t*)0x7fff001fee65 = t571;
    *(uint8_t*)0x7fff001fee64 = t572;
    *(uint8_t*)0x7fff001fee63 = t573;
    *(uint8_t*)0x7fff001fee62 = t574;
    *(uint8_t*)0x7fff001fee61 = t575;
    *(uint64_t*)0x7fff001fee60 = v5578;

    // 0x180fc3673: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fee2f = t576;
    *(uint8_t*)0x7fff001fee2e = t577;
    *(uint8_t*)0x7fff001fee2d = t578;
    *(uint8_t*)0x7fff001fee2c = t579;
    *(uint8_t*)0x7fff001fee2b = t580;
    *(uint8_t*)0x7fff001fee2a = t581;
    *(uint8_t*)0x7fff001fee29 = t582;
    *(uint64_t*)0x7fff001fee28 = v6505;

    // 0x180fc36a0: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x9e0b8d8d7e8127c0;

    // 0x180fc36a7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee38 = v6548;

    // 0x180fc36b5: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xe0197863094ac3a4;

    // 0x180fc36c6: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xe0197863094ac3a3;

    // 0x180fc36d1: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6587;

    // 0x180fc371f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee40 = v6670;

    // 0x180fc3752: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee50 = v6730;

    // 0x180fc3765: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee5f = t583;
    *(uint8_t*)0x7fff001fee5e = t584;
    *(uint8_t*)0x7fff001fee5d = t585;
    *(uint8_t*)0x7fff001fee5c = t586;
    *(uint8_t*)0x7fff001fee5b = t587;
    *(uint8_t*)0x7fff001fee5a = t588;
    *(uint8_t*)0x7fff001fee59 = t589;
    *(uint64_t*)0x7fff001fee58 = v6768;

    // 0x180fc381a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001fedd7 = t590;
    *(uint8_t*)0x7fff001fedd6 = t591;
    *(uint8_t*)0x7fff001fedd5 = t592;
    *(uint8_t*)0x7fff001fedd4 = t593;
    *(uint8_t*)0x7fff001fedd3 = t594;
    *(uint8_t*)0x7fff001fedd2 = t595;
    *(uint8_t*)0x7fff001fedd1 = t596;
    *(uint64_t*)0x7fff001fedd0 = v6716;

    // 0x180fc3891: cmp r11, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x180fc389d: and edi, ebx
    *(bytes<0>*)<sym> = t598;

    // 0x180fc38af: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x603eaaba93a040b8;

    // 0x180fc38b2: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee37 = 0x82;
    *(uint8_t*)0x7fff001fee36 = 0x4d;
    *(uint8_t*)0x7fff001fee35 = 0x6a;
    *(uint8_t*)0x7fff001fee34 = 0x70;
    *(uint8_t*)0x7fff001fee33 = 0x4e;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x37;
    *(uint64_t*)0x7fff001fee30 = v6751;

    // 0x180fc396b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7369;

    // 0x180fc397c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fee17 = t599;
    *(uint8_t*)0x7fff001fee16 = t600;
    *(uint8_t*)0x7fff001fee15 = t601;
    *(uint8_t*)0x7fff001fee14 = t602;
    *(uint8_t*)0x7fff001fee13 = t603;
    *(uint8_t*)0x7fff001fee12 = t604;
    *(uint8_t*)0x7fff001fee11 = t605;
    *(uint64_t*)0x7fff001fee10 = v7146;

    // 0x180fc398e: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fee1f = t606;
    *(uint8_t*)0x7fff001fee1e = t607;
    *(uint8_t*)0x7fff001fee1d = t608;
    *(uint8_t*)0x7fff001fee1c = t609;
    *(uint8_t*)0x7fff001fee1b = t610;
    *(uint8_t*)0x7fff001fee1a = t611;
    *(uint8_t*)0x7fff001fee19 = t612;
    *(uint64_t*)0x7fff001fee18 = v7416;

    // 0x180fc39c2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee27 = 0x1b;
    *(uint8_t*)0x7fff001fee26 = 0x61;
    *(uint8_t*)0x7fff001fee25 = 0xbe;
    *(uint8_t*)0x7fff001fee24 = 0xf4;
    *(uint8_t*)0x7fff001fee23 = 0x88;
    *(uint8_t*)0x7fff001fee22 = 0x6b;
    *(uint8_t*)0x7fff001fee21 = 0xe7;
    *(uint64_t*)0x7fff001fee20 = v7480;

    // 0x180fc39cb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v7493;

    // 0x180fc39d4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedf7 = t613;
    *(uint8_t*)0x7fff001fedf6 = t614;
    *(uint8_t*)0x7fff001fedf5 = t615;
    *(uint8_t*)0x7fff001fedf4 = t616;
    *(uint8_t*)0x7fff001fedf3 = t617;
    *(uint8_t*)0x7fff001fedf2 = t618;
    *(uint8_t*)0x7fff001fedf1 = t619;
    *(uint64_t*)0x7fff001fedf0 = v7506;

    // 0x180fc39e8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedef = t620;
    *(uint8_t*)0x7fff001fedee = t621;
    *(uint8_t*)0x7fff001feded = t622;
    *(uint8_t*)0x7fff001fedec = t623;
    *(uint8_t*)0x7fff001fedeb = t624;
    *(uint8_t*)0x7fff001fedea = t625;
    *(uint8_t*)0x7fff001fede9 = t626;
    *(uint64_t*)0x7fff001fede8 = v7521;

    // 0x180fc39fa: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fedc0 = v7536;

    // 0x180fc3a15: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xee;
    *(uint64_t*)0x7fff001fee40 = v6400;

    // 0x180fc3a19: cmp r11, rax
    *(bytes<0>*)<sym> = t627;

    // 0x180fc3a24: movzx eax, bl
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x180fc3a27: and ecx, eax
    *(bytes<0>*)<sym> = t630;

    // 0x180fc3a2c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee07 = t631;
    *(uint8_t*)0x7fff001fee06 = t632;
    *(uint8_t*)0x7fff001fee05 = t633;
    *(uint8_t*)0x7fff001fee04 = t634;
    *(uint8_t*)0x7fff001fee03 = t635;
    *(uint8_t*)0x7fff001fee02 = t636;
    *(uint8_t*)0x7fff001fee01 = t637;
    *(uint64_t*)0x7fff001fee00 = v7604;

    // 0x180fc3b36: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7920;

    // 0x180fc3b4f: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001fee0f = t638;
    *(uint8_t*)0x7fff001fee0e = t639;
    *(uint8_t*)0x7fff001fee0d = t640;
    *(uint8_t*)0x7fff001fee0c = t641;
    *(uint8_t*)0x7fff001fee0b = t642;
    *(uint8_t*)0x7fff001fee0a = t643;
    *(uint8_t*)0x7fff001fee09 = t644;
    *(uint64_t*)0x7fff001fee08 = v7519;

    // 0x180fc3b80: mov qword ptr [rcx + rdi], r10
    *(uint8_t*)0x7fff001fedc7 = t645;
    *(uint8_t*)0x7fff001fedc6 = t646;
    *(uint8_t*)0x7fff001fedc5 = t647;
    *(uint8_t*)0x7fff001fedc4 = t648;
    *(uint8_t*)0x7fff001fedc3 = t649;
    *(uint8_t*)0x7fff001fedc2 = t650;
    *(uint8_t*)0x7fff001fedc1 = t651;
    *(uint64_t*)0x7fff001fedc0 = v8001;

    // 0x180fc3b9b: cmp r11, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x180fc3bac: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8055;

    // 0x180fc3bfa: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8161;

    // 0x180fc3d06: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8466;

    // 0x180fc3d18: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v8499;

    // 0x180fc3e33: mov qword ptr [r9], r14
    *(uint8_t*)0x7fff001fee7f = t653;
    *(uint8_t*)0x7fff001fee7e = t654;
    *(uint8_t*)0x7fff001fee7d = t655;
    *(uint8_t*)0x7fff001fee7c = t656;
    *(uint8_t*)0x7fff001fee7b = t657;
    *(uint8_t*)0x7fff001fee7a = t658;
    *(uint8_t*)0x7fff001fee79 = t659;
    *(uint64_t*)0x7fff001fee78 = v8681;

    // 0x180fc3e36: mov qword ptr [r9 + 0x38], r8
    *(uint8_t*)0x7fff001feeb7 = t660;
    *(uint8_t*)0x7fff001feeb6 = t661;
    *(uint8_t*)0x7fff001feeb5 = t662;
    *(uint8_t*)0x7fff001feeb4 = t663;
    *(uint8_t*)0x7fff001feeb3 = t664;
    *(uint8_t*)0x7fff001feeb2 = t665;
    *(uint8_t*)0x7fff001feeb1 = t666;
    *(uint64_t*)0x7fff001feeb0 = v8831;

    // 0x180fc3e4f: mov qword ptr [r9 + 0x78], rsi
    *(uint8_t*)0x7fff001feef7 = t667;
    *(uint8_t*)0x7fff001feef6 = t668;
    *(uint8_t*)0x7fff001feef5 = t669;
    *(uint8_t*)0x7fff001feef4 = t670;
    *(uint8_t*)0x7fff001feef3 = t671;
    *(uint8_t*)0x7fff001feef2 = t672;
    *(uint8_t*)0x7fff001feef1 = t673;
    *(uint64_t*)0x7fff001feef0 = v8881;

    // 0x180fc3e5d: mov qword ptr [r9 + 0x80], r8
    *(uint8_t*)0x7fff001feeff = t674;
    *(uint8_t*)0x7fff001feefe = t675;
    *(uint8_t*)0x7fff001feefd = t676;
    *(uint8_t*)0x7fff001feefc = t677;
    *(uint8_t*)0x7fff001feefb = t678;
    *(uint8_t*)0x7fff001feefa = t679;
    *(uint8_t*)0x7fff001feef9 = t680;
    *(uint64_t*)0x7fff001feef8 = v8912;

    // 0x180fc3e64: mov esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t681;

    // 0x180fc3e75: mov qword ptr [r9 + 0xc8], r8
    *(uint8_t*)0x7fff001fef47 = t682;
    *(uint8_t*)0x7fff001fef46 = t683;
    *(uint8_t*)0x7fff001fef45 = t684;
    *(uint8_t*)0x7fff001fef44 = t685;
    *(uint8_t*)0x7fff001fef43 = t686;
    *(uint8_t*)0x7fff001fef42 = t687;
    *(uint8_t*)0x7fff001fef41 = t688;
    *(uint64_t*)0x7fff001fef40 = v8948;

    // 0x180fc3e8d: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefef = t689;
    *(uint8_t*)0x7fff001fefee = t690;
    *(uint8_t*)0x7fff001fefed = t691;
    *(uint8_t*)0x7fff001fefec = t692;
    *(uint8_t*)0x7fff001fefeb = t693;
    *(uint8_t*)0x7fff001fefea = t694;
    *(uint8_t*)0x7fff001fefe9 = t695;
    *(uint64_t*)0x7fff001fefe8 = v8981;

    // 0x180fc3ed9: mov qword ptr [r9 + 0x198], rdi
    *(uint8_t*)0x7fff001ff017 = 0x6e;
    *(uint8_t*)0x7fff001ff016 = 0xe0;
    *(uint8_t*)0x7fff001ff015 = 0xeb;
    *(uint8_t*)0x7fff001ff014 = 0x32;
    *(uint8_t*)0x7fff001ff013 = 0xdc;
    *(uint8_t*)0x7fff001ff012 = 0x80;
    *(uint8_t*)0x7fff001ff011 = 0xa5;
    *(uint64_t*)0x7fff001ff010 = v9080;

    // 0x180fc3efa: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t696;
    *(uint8_t*)0x7fff001ff01e = t697;
    *(uint8_t*)0x7fff001ff01d = t698;
    *(uint8_t*)0x7fff001ff01c = t699;
    *(uint8_t*)0x7fff001ff01b = t700;
    *(uint8_t*)0x7fff001ff01a = t701;
    *(uint8_t*)0x7fff001ff019 = t702;
    *(uint64_t*)0x7fff001ff018 = v9127;

    // 0x1803c2bca: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3c;
    *(uint8_t*)0x7fff001fee71 = 0x2b;
    *(uint64_t*)0x7fff001fee70 = 0x1803c2bcf;
```
