# Devirtualized pseudocode — chain driver_1403c920b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c920b` |
| seed | `0x87fc45e662e5ffd` |
| insns_emulated | `4000` |
| expected_insns | `385` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1649 |
| raw mem_writes | 6591 |
| stmts after lifting | 4040 |
| constant-only writes before fold | 2097 |
| constant-only writes after fold  | 2097 |
| byte-stores coalesced | 221 |
| stmts killed by DCE | 1522 |
| CSE duplicate RHS avoided | 99 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256cc
```

## CSE common sub-expressions

```
    t1 = (v3296 ^ v3294)
    t2 = (v3298 * v3294)
    t3 = (v3309 >> 0x3c)
    t4 = (v3318 >> 0x20)
    t5 = (v3320 >> (zext<64>(extract<7:0>(v3311)) & 0x3f))
    t6 = (v3327 ^ v3305)
    t7 = (v3345 * v3294)
    t8 = (v3358 ^ v3356)
    t9 = (v3360 * v3356)
   t10 = (v3371 >> 0x3c)
   t11 = (v3380 >> 0x20)
   t12 = (v3382 >> (zext<64>(extract<7:0>(v3373)) & 0x3f))
   t13 = (v3389 ^ v3367)
   t14 = (v3396 * v3356)
   t15 = (v3403 ^ v3352)
   t16 = (v3416 ^ v3414)
   t17 = (v3418 * v3414)
   t18 = (v3429 >> 0x3c)
   t19 = (v3438 >> 0x20)
   t20 = (v3440 >> (zext<64>(extract<7:0>(v3431)) & 0x3f))
   t21 = (v3454 ^ v3407)
   t22 = (v3447 ^ v3425)
   t23 = (v3463 * v3414)
   t24 = (v3470 ^ v3352)
   t25 = (v3481 ^ v3474)
   t26 = (v3483 | v3456)
   t27 = concat(extract<63:8>(v3547), ((v3552 == 1) ? 0x1 : 0x0))
   t28 = (v3558 ^ v3556)
   t29 = (v3560 * v3556)
   t30 = (v3571 >> 0x3c)
   t31 = (v3580 >> 0x20)
   t32 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t33 = (v3589 ^ v3567)
   t34 = (v3596 * v3556)
   t35 = concat(0x0, (0x1 & ((v3552 == 1) ? 0x1 : 0x0)))
   t36 = (v3603 ^ v3352)
   t37 = concat(0x0, ((v3636 == 1) ? 0x1 : 0x0))
   t38 = (v3644 ^ v3642)
   t39 = (v3646 * v3642)
   t40 = (v3657 >> 0x3c)
   t41 = (v3666 >> 0x20)
   t42 = (v3668 >> (zext<64>(extract<7:0>(v3659)) & 0x3f))
   t43 = zext<?>(v3683)
   t44 = zext<?>(v3686)
   t45 = (v3675 ^ v3653)
   t46 = (v3694 * v3642)
   t47 = (v3701 ^ v3352)
   t48 = (v3712 - v3543)
   t49 = (v3728 + v3720)
   t50 = (v3730 * v3687)
   t51 = (v3748 + v3767)
   t52 = (v3834 - v3841)
   t53 = (v3687 | v3515)
   t54 = (v3843 * v3851)
   t55 = (v3858 + v3841)
   t56 = (v3887 - v3894)
   t57 = (v3896 * v3851)
   t58 = (v3915 + v3894)
   t59 = (v3927 * v3851)
   t60 = (v3933 + v3929)
   t61 = (v3935 * v2792)
   t62 = zext<?>(v3960)
   t63 = zext<?>(v3963)
   t64 = zext<?>(v3973)
   t65 = zext<?>(v3976)
   t66 = zext<?>(v3984)
   t67 = zext<?>(v3993)
   t68 = zext<?>(v4002)
   t69 = zext<?>(v4010)
   t70 = zext<?>(v4019)
   t71 = zext<?>(v4028)
   t72 = zext<?>(v4037)
   t73 = (v4045 >> 0x17)
   t74 = zext<?>(v4054)
   t75 = zext<?>(v4057)
   t76 = (v4072 >> 0x16)
   t77 = zext<?>(v4081)
   t78 = concat(0x0, (((~(v4098) & ~(v4102)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4114)
   t80 = zext<?>(v4125)
   t81 = zext<?>(v4134)
   t82 = (v4135 << 0x17)
   t83 = (v4038 | v4145)
   t84 = zext<?>(v4159)
   t85 = zext<?>(v4167)
   t86 = (v4175 >> 0x2e)
   t87 = (v3290 >> 0x2d)
   t88 = zext<?>(v4191)
   t89 = zext<?>(v4199)
   t90 = zext<?>(v4207)
   t91 = concat(0x0, ((v4228 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4232)
   t93 = concat(0x0, (((~(v4249) & ~(v4253)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4291)
   t95 = zext<?>(v4299)
   t96 = zext<?>(v4363)
   t97 = zext<?>(v4372)
   t98 = (v4381 & v4152)
   t99 = zext<?>(v4390)
  t100 = (v4391 << 0x2e)
  t101 = (v4383 - v4259)
  t102 = (v4406 + v4399)
  t103 = (v4414 * v4422)
  t104 = (v4424 + v4259)
  t105 = (v4447 * v4422)
  t106 = (v4453 + v4449)
  t107 = (v4257 - v4478)
  t108 = (v4480 * v4422)
  t109 = (v4488 + v4478)
  t110 = (v4571 * v3687)
  t111 = (v4583 + v4579)
  t112 = (v4599 + v4591)
  t113 = (v4601 + v4315)
  t114 = (v4835 * v4833)
  t115 = (v4841 >> 0x20)
  t116 = (v4850 >> 0x3c)
  t117 = (v4843 >> (zext<64>(extract<7:0>(v4852)) & 0x3f))
  t118 = (v4827 << 0x19)
  t119 = (v4866 | v4831)
  t120 = (v4837 ^ v4859)
  t121 = (v4892 * v4833)
  t122 = (v4899 ^ v4825)
  t123 = (v4890 * v4903)
  t124 = -(v4910)
  t125 = (v6815 ^ v6811)
  t126 = (v6817 * v6811)
  t127 = (v6828 >> 0x3c)
  t128 = (v6837 >> 0x20)
  t129 = (v6839 >> (zext<64>(extract<7:0>(v6830)) & 0x3f))
  t130 = (v6855 ^ v6853)
  t131 = (v6857 * v6853)
  t132 = (v6868 >> 0x3c)
  t133 = (v6877 >> 0x20)
  t134 = (v6879 >> (zext<64>(extract<7:0>(v6870)) & 0x3f))
  t135 = (v6846 ^ v6824)
  t136 = (v6893 * v6811)
  t137 = (v6886 ^ v6864)
  t138 = (v6904 * v6853)
  t139 = (v6900 ^ v6911)
  t140 = (v6922 ^ v6915)
  t141 = (v6946 ^ v6944)
  t142 = (v6948 * v6944)
  t143 = (v6959 >> 0x3c)
  t144 = (v6968 >> 0x20)
  t145 = (v6970 >> (zext<64>(extract<7:0>(v6961)) & 0x3f))
  t146 = (v6977 ^ v6955)
  t147 = (v6984 * v6944)
  t148 = (v6991 ^ v6911)
  t149 = (v7013 ^ v6995)
  t150 = (v7015 | v6931)
  t151 = concat(0x0, ((v7087 == 1) ? 0x1 : 0x0))
  t152 = (v6813 ^ v7091)
  t153 = (v7093 * v7091)
  t154 = (v7104 >> 0x3c)
  t155 = (v7113 >> 0x20)
  t156 = (v7115 >> (zext<64>(extract<7:0>(v7106)) & 0x3f))
  t157 = (v7122 ^ v7100)
  t158 = (v7144 * v7091)
  t159 = (v7151 ^ v6911)
  t160 = (v7162 ^ v7155)
  t161 = concat(0x0, ((v7169 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v7186)
  t163 = (v6803 * v7187)
  t164 = (v7215 + v7223)
  t165 = (v7633 * v7659)
  t166 = (v7651 + v7661)
  t167 = (v7720 * v7659)
  t168 = (v7734 + v7728)
  t169 = (v7742 + 0xffffffffffffffa0)
  t170 = (v7800 - v7498)
  t171 = (v7498 + v7732)
  t172 = (v7812 - v7855)
  t173 = (v7855 + v7732)
  t174 = (v7840 + v7875)
  t175 = (v7824 - v7875)
  t176 = (v7977 ^ v7975)
  t177 = (v7979 * v7975)
  t178 = (v7990 >> 0x3c)
  t179 = (v7999 >> 0x20)
  t180 = (v8001 >> (zext<64>(extract<7:0>(v7992)) & 0x3f))
  t181 = (v8008 ^ v7986)
  t182 = (v8038 * v7975)
  t183 = (v8045 ^ v6911)
  t184 = (v8056 - v8113)
  t185 = (v8165 + v8115)
  t186 = zext<?>(v8427)
  t187 = (v8175 * v8428)
  t188 = concat(extract<63:8>(v7867), 0x1)
  t189 = (v8113 + v8446)
  t190 = (v8560 - v8567)
  t191 = (v8583 + v8575)
  t192 = (v8637 - v8567)
  t193 = (v9043 - v8567)
  t194 = (v9058 - v8861)
  t195 = (v9074 + v9066)
  t196 = (v9144 - v8567)
  t197 = (v9174 - v8861)
  t198 = (v9198 + v9190)
  t199 = (v9208 + v8446)
  t200 = (v9224 + v8861)
  t201 = (v9248 + v9240)
  t202 = (v9250 + v9258)
  t203 = concat(extract<63:8>(v9258), 0x0)
  t204 = concat(extract<63:8>(v9262), 0x26)
  t205 = zext<?>(v9301)
  t206 = zext<?>(v9311)
  t207 = (v9312 | v9361)
  t208 = (v9353 * v9370)
  t209 = -(v9377)
  t210 = (v9433 + v9417)
  t211 = (v9790 * v9381)
  t212 = (v9802 - v9770)
  t213 = (v9823 - v9798)
  t214 = (v9798 + v9770)
  t215 = (v9841 + v9833)
  t216 = (v9864 - v9349)
  t217 = (v9874 | v9126)
  t218 = (v9913 ^ v9909)
  t219 = (v9915 * v9909)
  t220 = (v9926 >> 0x3c)
  t221 = (v9935 >> 0x20)
  t222 = (v9937 >> (zext<64>(extract<7:0>(v9928)) & 0x3f))
  t223 = (v9951 * v9896)
  t224 = (v9953 + v9349)
  t225 = (v9944 ^ v9922)
  t226 = (v9987 * v9909)
  t227 = (v10000 ^ v9998)
  t228 = (v10002 * v9998)
  t229 = (v10013 >> 0x3c)
  t230 = (v10022 >> 0x20)
  t231 = (v10024 >> (zext<64>(extract<7:0>(v10015)) & 0x3f))
  t232 = (v10031 ^ v10009)
  t233 = (v10038 * v9998)
  t234 = (v10045 ^ v9994)
  t235 = (v10067 ^ v10049)
  t236 = (v10076 + v10069)
  t237 = (v10086 - v9911)
  t238 = (v10088 * v9896)
  t239 = (v10096 + v9911)
  t240 = zext<?>(v10119)
  t241 = zext<?>(v10122)
  t242 = zext<?>(v10132)
  t243 = zext<?>(v10135)
  t244 = (v10167 >> 0x17)
  t245 = zext<?>(v10176)
  t246 = zext<?>(v10179)
  t247 = concat(0x0, (((~(v10196) & ~(v10200)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v10204)
  t249 = zext<?>(v10207)
  t250 = (v10208 << 0x17)
  t251 = (v10136 | v10218)
  t252 = zext<?>(v10232)
  t253 = (v10078 >> 0x2e)
  t254 = zext<?>(v10267)
  t255 = concat(0x0, (((~(v10285) & ~(v10289)) == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, ((v10305 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v10309)
  t258 = zext<?>(v10317)
  t259 = zext<?>(v10325)
  t260 = (v10326 << 0x2e)
  t261 = (v10225 & v10341)
  t262 = (v10343 | v10334)
  t263 = (v10357 | v6924)
  t264 = (v10368 * v10366)
  t265 = (v10359 | v7015)
  t266 = concat(extract<63:8>(v10233), ((v10379 == 0) ? 0x1 : 0x0))
  t267 = (v10383 * v10350)
  t268 = zext<?>(v10403)
  t269 = (v10391 + v10385)
  t270 = (v10385 + v10145)
  t271 = (v10417 * v10432)
  t272 = (v10370 + v10440)
  t273 = (v10424 - v10440)
  t274 = (v10432 - v10440)
  t275 = (v10444 + v10468)
  t276 = (v10460 - v10468)
  t277 = (v10508 + v10472)
  t278 = zext<?>(v10799)
  t279 = zext<?>(v10807)
  t280 = (v10822 * v9876)
  t281 = zext<?>(v10856)
  t282 = (v10871 >> 0x16)
  t283 = zext<?>(v10898)
  t284 = zext<?>(v10901)
  t285 = concat(0x0, (((~(v10918) & ~(v10922)) == 1) ? 0x1 : 0x0))
  t286 = concat(0x0, (((~(v10935) & ~(v10939)) == 1) ? 0x1 : 0x0))
  t287 = zext<?>(v10943)
  t288 = zext<?>(v10954)
  t289 = zext<?>(v10962)
  t290 = zext<?>(v10971)
  t291 = zext<?>(v10980)
  t292 = (v10972 << 0x16)
  t293 = (v11002 >> 0x2c)
  t294 = zext<?>(v11020)
  t295 = concat(0x0, (((~(v11037) & ~(v11041)) == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v11045)
  t297 = concat(0x0, ((v11066 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v11070)
  t299 = zext<?>(v11078)
  t300 = concat(0x0, (((~(v11095) & ~(v11099)) == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v11103)
  t302 = zext<?>(v11112)
  t303 = concat(0x0, ((v11133 == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v11137)
  t305 = zext<?>(v11145)
  t306 = zext<?>(v11153)
  t307 = zext<?>(v11162)
  t308 = zext<?>(v11171)
  t309 = zext<?>(v11180)
  t310 = (v11189 & v10995)
  t311 = (v11181 << 0x2c)
  t312 = (v11191 | v11198)
  t313 = (v11214 - v11222)
  t314 = (v11234 + v11222)
  t315 = (v11254 ^ v10049)
  t316 = (v11263 + v11256)
  t317 = zext<?>(v11291)
  t318 = zext<?>(v11296)
  t319 = zext<?>(v11306)
  t320 = zext<?>(v11309)
  t321 = (v11317 >> 0x17)
  t322 = zext<?>(v11326)
  t323 = zext<?>(v11329)
  t324 = concat(0x0, (((~(v11348) & ~(v11352)) == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v11358)
  t326 = zext<?>(v11367)
  t327 = zext<?>(v11376)
  t328 = (v11368 << 0x17)
  t329 = (v11310 | v11384)
  t330 = (v11265 >> 0x2e)
  t331 = zext<?>(v11405)
  t332 = concat(0x0, (((~(v11423) & ~(v11427)) == 1) ? 0x1 : 0x0))
  t333 = concat(0x0, ((v11460 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v11464)
  t335 = zext<?>(v11472)
  t336 = zext<?>(v11480)
  t337 = (v11391 & v11489)
  t338 = (v11481 << 0x2e)
  t339 = (v11491 | v11498)
  t340 = (v11514 * v11505)
  t341 = (v11516 - v11522)
  t342 = (v11528 * v11536)
  t343 = (v11287 + v11538)
  t344 = (v11550 - v11542)
  t345 = -(v11566)
  t346 = (v11566 + v11582)
  t347 = -(v11586)
  t348 = (v11538 + v11522)
  t349 = (v11614 + v11582)
  t350 = (v11622 + v11602)
  t351 = (v11638 * v9804)
  t352 = (v11640 + v9770)
  t353 = (v11673 + v11665)
  t354 = (v11675 * v9381)
  t355 = (v11665 - v11683)
  t356 = (v11687 + v11205)
  t357 = (v11683 + v11656)
  t358 = (v11711 + v11703)
  t359 = (v11713 + v11721)
  t360 = -(v11744)
  t361 = concat(extract<63:8>(v11721), 0x26)
  t362 = concat(extract<63:8>(v11630), 0x1)
  t363 = zext<?>(v11912)
  t364 = zext<?>(v11929)
  t365 = zext<?>(v11946)
  t366 = zext<?>(v11954)
  t367 = (v11955 * v11746)
  t368 = (v11962 + v11744)
  t369 = (v12006 - v11998)
  t370 = (v12018 + v12008)
  t371 = (v12020 * v11536)
  t372 = (v12044 * v11536)
  t373 = (v12052 | v12054)
  t374 = (v12056 * v12030)
  t375 = (v12069 + v12063)
  t376 = (v12016 + v12038)
  t377 = (v12104 - v12096)
  t378 = (v12116 + v12038)
  t379 = (v12132 + v12124)
  t380 = (v12134 + v12142)
  t381 = (v12165 - v12048)
  t382 = (v12167 + v12175)
  t383 = (v12042 + v12183)
  t384 = (v12183 - v12199)
  t385 = (v12175 + v12203)
  t386 = (v12233 + v12231)
  t387 = (v12247 + v12048)
  t388 = (v12263 + v12199)
  t389 = (v12279 + v12243)
  t390 = (v12287 + v9262)
  t391 = (v12303 + v12295)
  t392 = (v12479 * v12477)
  t393 = (v12485 >> 0x20)
  t394 = (v12494 >> 0x3c)
  t395 = (v12487 >> (zext<64>(extract<7:0>(v12496)) & 0x3f))
  t396 = (v12503 ^ v12481)
  t397 = (v12512 * v12477)
  t398 = (v12519 ^ v12473)
  t399 = (v12475 << 0x30)
  t400 = (v12530 | v12369)
  t401 = (v12544 * v12523)
  t402 = -(v12546)
  t403 = (v12562 * v12523)
  t404 = (v12568 ^ v12473)
  t405 = (v12570 ^ v12564)
  t406 = (v12584 * v12523)
  t407 = (v12590 - v12586)
  t408 = extract<63:56>(v2048)
  t409 = extract<55:48>(v2048)
  t410 = extract<47:40>(v2048)
  t411 = extract<39:32>(v2048)
  t412 = extract<31:24>(v2048)
  t413 = extract<23:16>(v2048)
  t414 = extract<15:8>(v2048)
  t415 = extract<63:56>(v2050)
  t416 = extract<55:48>(v2050)
  t417 = extract<47:40>(v2050)
  t418 = extract<39:32>(v2050)
  t419 = extract<31:24>(v2050)
  t420 = extract<23:16>(v2050)
  t421 = extract<15:8>(v2050)
  t422 = extract<63:56>(v2054)
  t423 = extract<55:48>(v2054)
  t424 = extract<47:40>(v2054)
  t425 = extract<39:32>(v2054)
  t426 = extract<31:24>(v2054)
  t427 = extract<23:16>(v2054)
  t428 = extract<15:8>(v2054)
  t429 = extract<63:56>(v2058)
  t430 = extract<55:48>(v2058)
  t431 = extract<47:40>(v2058)
  t432 = extract<39:32>(v2058)
  t433 = extract<31:24>(v2058)
  t434 = extract<23:16>(v2058)
  t435 = extract<15:8>(v2058)
  t436 = extract<63:56>(v2056)
  t437 = extract<55:48>(v2056)
  t438 = extract<47:40>(v2056)
  t439 = extract<39:32>(v2056)
  t440 = extract<31:24>(v2056)
  t441 = extract<23:16>(v2056)
  t442 = extract<15:8>(v2056)
  t443 = extract<63:56>(v2051)
  t444 = extract<55:48>(v2051)
  t445 = extract<47:40>(v2051)
  t446 = extract<39:32>(v2051)
  t447 = extract<31:24>(v2051)
  t448 = extract<23:16>(v2051)
  t449 = extract<15:8>(v2051)
  t450 = extract<63:56>(v2053)
  t451 = extract<55:48>(v2053)
  t452 = extract<47:40>(v2053)
  t453 = extract<39:32>(v2053)
  t454 = extract<31:24>(v2053)
  t455 = extract<23:16>(v2053)
  t456 = extract<15:8>(v2053)
  t457 = extract<63:56>(v2055)
  t458 = extract<55:48>(v2055)
  t459 = extract<47:40>(v2055)
  t460 = extract<39:32>(v2055)
  t461 = extract<31:24>(v2055)
  t462 = extract<23:16>(v2055)
  t463 = extract<15:8>(v2055)
  t464 = extract<63:56>(v2057)
  t465 = extract<55:48>(v2057)
  t466 = extract<47:40>(v2057)
  t467 = extract<39:32>(v2057)
  t468 = extract<31:24>(v2057)
  t469 = extract<23:16>(v2057)
  t470 = extract<15:8>(v2057)
  t471 = extract<63:56>(v2403)
  t472 = extract<55:48>(v2403)
  t473 = extract<47:40>(v2403)
  t474 = extract<39:32>(v2403)
  t475 = extract<31:24>(v2403)
  t476 = extract<23:16>(v2403)
  t477 = extract<15:8>(v2403)
  t478 = extract<63:56>(v2059)
  t479 = extract<55:48>(v2059)
  t480 = extract<47:40>(v2059)
  t481 = extract<39:32>(v2059)
  t482 = extract<31:24>(v2059)
  t483 = extract<23:16>(v2059)
  t484 = extract<15:8>(v2059)
  t485 = extract<63:56>(v2049)
  t486 = extract<55:48>(v2049)
  t487 = extract<47:40>(v2049)
  t488 = extract<39:32>(v2049)
  t489 = extract<31:24>(v2049)
  t490 = extract<23:16>(v2049)
  t491 = extract<15:8>(v2049)
  t492 = (v3614 - v3621)
  t493 = (0x1 & ((v3552 == 1) ? 0x1 : 0x0))
  t494 = zext<?>(v3682)
  t495 = (extract<31:0>(v3640) & v3683)
  t496 = extract<63:56>(v3687)
  t497 = extract<55:48>(v3687)
  t498 = extract<47:40>(v3687)
  t499 = extract<39:32>(v3687)
  t500 = extract<31:24>(v3686)
  t501 = extract<23:16>(v3686)
  t502 = extract<15:8>(v3686)
  t503 = extract<63:56>(v3771)
  t504 = extract<55:48>(v3771)
  t505 = extract<47:40>(v3771)
  t506 = extract<39:32>(v3771)
  t507 = extract<31:24>(v3771)
  t508 = extract<23:16>(v3771)
  t509 = extract<15:8>(v3771)
  t510 = extract<63:56>(v3851)
  t511 = extract<55:48>(v3851)
  t512 = extract<47:40>(v3851)
  t513 = extract<39:32>(v3851)
  t514 = extract<31:24>(v3851)
  t515 = extract<23:16>(v3851)
  t516 = extract<15:8>(v3851)
  t517 = extract<63:56>(v3943)
  t518 = extract<55:48>(v3943)
  t519 = extract<47:40>(v3943)
  t520 = extract<39:32>(v3943)
  t521 = extract<31:24>(v3943)
  t522 = extract<23:16>(v3943)
  t523 = extract<15:8>(v3943)
  t524 = extract<31:0>(v3290)
  t525 = (v3960 & 0x7fffff)
  t526 = (v3973 & 0x10bfbf)
  t527 = (v3976 + v3976)
  t528 = (0x10bfbf + extract<31:0>(v3290))
  t529 = (v3993 & 0x7fffff)
  t530 = -(v3984)
  t531 = (v4010 + extract<31:0>(v3290))
  t532 = (v4019 + 0x10bfbf)
  t533 = (v4028 & 0x7fffff)
  t534 = extract<31:0>(v4047)
  t535 = (v4054 & 0x7fffff)
  t536 = extract<31:24>(v4057)
  t537 = extract<23:16>(v4057)
  t538 = extract<15:8>(v4057)
  t539 = extract<7:0>(v4057)
  t540 = (extract<31:0>(v4074) & 0x27a19c)
  t541 = (v4037 - v4002)
  t542 = (v4002 - v3963)
  t543 = ((extract<31:0>(v4047) + 0x13d0ce) + zext<?>(v4108))
  t544 = (v4114 - v4081)
  t545 = (v4125 - extract<31:0>(v4104))
  t546 = (v4134 & 0x7fffff)
  t547 = (v4114 & 0x7fffff)
  t548 = (extract<31:0>(v4184) & 0x71fe)
  t549 = (v4081 | extract<31:0>(v4104))
  t550 = -(v4199)
  t551 = (v4207 & 0x7fffff)
  t552 = (extract<31:0>(v4230) & extract<31:0>(v4104))
  t553 = (v4159 - v4167)
  t554 = extract<63:56>(v4261)
  t555 = extract<55:48>(v4261)
  t556 = extract<47:40>(v4261)
  t557 = extract<39:32>(v4261)
  t558 = extract<31:24>(v4261)
  t559 = extract<23:16>(v4261)
  t560 = extract<15:8>(v4261)
  t561 = (extract<31:0>(v4255) | v4232)
  t562 = (v4291 | v4191)
  t563 = (v4167 - v4057)
  t564 = extract<63:56>(v4315)
  t565 = extract<55:48>(v4315)
  t566 = extract<47:40>(v4315)
  t567 = extract<39:32>(v4315)
  t568 = extract<31:24>(v4315)
  t569 = extract<23:16>(v4315)
  t570 = extract<15:8>(v4315)
  t571 = extract<63:56>(v3862)
  t572 = extract<55:48>(v3862)
  t573 = extract<47:40>(v3862)
  t574 = extract<39:32>(v3862)
  t575 = extract<31:24>(v3862)
  t576 = extract<23:16>(v3862)
  t577 = extract<15:8>(v3862)
  t578 = extract<63:56>(v3919)
  t579 = extract<55:48>(v3919)
  t580 = extract<47:40>(v3919)
  t581 = extract<39:32>(v3919)
  t582 = extract<31:24>(v3919)
  t583 = extract<23:16>(v3919)
  t584 = extract<15:8>(v3919)
  t585 = extract<63:56>(v4350)
  t586 = extract<55:48>(v4350)
  t587 = extract<47:40>(v4350)
  t588 = extract<39:32>(v4350)
  t589 = extract<31:24>(v4350)
  t590 = extract<23:16>(v4350)
  t591 = extract<15:8>(v4350)
  t592 = (extract<31:0>(v4177) + zext<?>(v4309))
  t593 = (v4363 - v4299)
  t594 = (v4372 + 0x38ff)
  t595 = extract<63:56>(v4428)
  t596 = extract<55:48>(v4428)
  t597 = extract<47:40>(v4428)
  t598 = extract<39:32>(v4428)
  t599 = extract<31:24>(v4428)
  t600 = extract<23:16>(v4428)
  t601 = extract<15:8>(v4428)
  t602 = extract<63:56>(v4492)
  t603 = extract<55:48>(v4492)
  t604 = extract<47:40>(v4492)
  t605 = extract<39:32>(v4492)
  t606 = extract<31:24>(v4492)
  t607 = extract<23:16>(v4492)
  t608 = extract<15:8>(v4492)
  t609 = extract<63:56>(v4679)
  t610 = extract<55:48>(v4679)
  t611 = extract<47:40>(v4679)
  t612 = extract<39:32>(v4679)
  t613 = extract<31:24>(v4679)
  t614 = extract<23:16>(v4679)
  t615 = extract<15:8>(v4679)
  t616 = extract<63:56>(v4655)
  t617 = extract<55:48>(v4655)
  t618 = extract<47:40>(v4655)
  t619 = extract<39:32>(v4655)
  t620 = extract<31:24>(v4655)
  t621 = extract<23:16>(v4655)
  t622 = extract<15:8>(v4655)
  t623 = extract<63:56>(v4677)
  t624 = extract<55:48>(v4677)
  t625 = extract<47:40>(v4677)
  t626 = extract<39:32>(v4677)
  t627 = extract<31:24>(v4677)
  t628 = extract<23:16>(v4677)
  t629 = extract<15:8>(v4677)
  t630 = extract<63:56>(v4663)
  t631 = extract<55:48>(v4663)
  t632 = extract<47:40>(v4663)
  t633 = extract<39:32>(v4663)
  t634 = extract<31:24>(v4663)
  t635 = extract<23:16>(v4663)
  t636 = extract<15:8>(v4663)
  t637 = extract<63:56>(v4695)
  t638 = extract<55:48>(v4695)
  t639 = extract<47:40>(v4695)
  t640 = extract<39:32>(v4695)
  t641 = extract<31:24>(v4695)
  t642 = extract<23:16>(v4695)
  t643 = extract<15:8>(v4695)
  t644 = extract<63:56>(v4685)
  t645 = extract<55:48>(v4685)
  t646 = extract<47:40>(v4685)
  t647 = extract<39:32>(v4685)
  t648 = extract<31:24>(v4685)
  t649 = extract<23:16>(v4685)
  t650 = extract<15:8>(v4685)
  t651 = extract<63:56>(v4693)
  t652 = extract<55:48>(v4693)
  t653 = extract<47:40>(v4693)
  t654 = extract<39:32>(v4693)
  t655 = extract<31:24>(v4693)
  t656 = extract<23:16>(v4693)
  t657 = extract<15:8>(v4693)
  t658 = extract<63:56>(v4957)
  t659 = extract<55:48>(v4957)
  t660 = extract<47:40>(v4957)
  t661 = extract<39:32>(v4957)
  t662 = extract<31:24>(v4957)
  t663 = extract<23:16>(v4957)
  t664 = extract<15:8>(v4957)
  t665 = extract<63:56>(v4948)
  t666 = extract<55:48>(v4948)
  t667 = extract<47:40>(v4948)
  t668 = extract<39:32>(v4948)
  t669 = extract<31:24>(v4948)
  t670 = extract<23:16>(v4948)
  t671 = extract<15:8>(v4948)
  t672 = extract<63:56>(v4939)
  t673 = extract<55:48>(v4939)
  t674 = extract<47:40>(v4939)
  t675 = extract<39:32>(v4939)
  t676 = extract<31:24>(v4939)
  t677 = extract<23:16>(v4939)
  t678 = extract<15:8>(v4939)
  t679 = extract<63:56>(v4859)
  t680 = extract<55:48>(v4859)
  t681 = extract<47:40>(v4859)
  t682 = extract<39:32>(v4859)
  t683 = extract<31:24>(v4859)
  t684 = extract<23:16>(v4859)
  t685 = extract<15:8>(v4859)
  t686 = extract<63:56>(v4954)
  t687 = extract<55:48>(v4954)
  t688 = extract<47:40>(v4954)
  t689 = extract<39:32>(v4954)
  t690 = extract<31:24>(v4954)
  t691 = extract<23:16>(v4954)
  t692 = extract<15:8>(v4954)
  t693 = extract<63:56>(v4960)
  t694 = extract<55:48>(v4960)
  t695 = extract<47:40>(v4960)
  t696 = extract<39:32>(v4960)
  t697 = extract<31:24>(v4960)
  t698 = extract<23:16>(v4960)
  t699 = extract<15:8>(v4960)
  t700 = extract<63:56>(v4942)
  t701 = extract<55:48>(v4942)
  t702 = extract<47:40>(v4942)
  t703 = extract<39:32>(v4942)
  t704 = extract<31:24>(v4942)
  t705 = extract<23:16>(v4942)
  t706 = extract<15:8>(v4942)
  t707 = extract<63:56>(v5308)
  t708 = extract<55:48>(v5308)
  t709 = extract<47:40>(v5308)
  t710 = extract<39:32>(v5308)
  t711 = extract<31:24>(v5308)
  t712 = extract<23:16>(v5308)
  t713 = extract<15:8>(v5308)
  t714 = extract<63:56>(v4945)
  t715 = extract<55:48>(v4945)
  t716 = extract<47:40>(v4945)
  t717 = extract<39:32>(v4945)
  t718 = extract<31:24>(v4945)
  t719 = extract<23:16>(v4945)
  t720 = extract<15:8>(v4945)
  t721 = extract<63:56>(v4831)
  t722 = extract<55:48>(v4831)
  t723 = extract<47:40>(v4831)
  t724 = extract<39:32>(v4831)
  t725 = extract<31:24>(v4831)
  t726 = extract<23:16>(v4831)
  t727 = extract<15:8>(v4831)
  t728 = extract<63:56>(v6262)
  t729 = extract<55:48>(v6262)
  t730 = extract<47:40>(v6262)
  t731 = extract<39:32>(v6262)
  t732 = extract<31:24>(v6262)
  t733 = extract<23:16>(v6262)
  t734 = extract<15:8>(v6262)
  t735 = extract<63:56>(v6275)
  t736 = extract<55:48>(v6275)
  t737 = extract<47:40>(v6275)
  t738 = extract<39:32>(v6275)
  t739 = extract<31:24>(v6275)
  t740 = extract<23:16>(v6275)
  t741 = extract<15:8>(v6275)
  t742 = extract<63:56>(v6290)
  t743 = extract<55:48>(v6290)
  t744 = extract<47:40>(v6290)
  t745 = extract<39:32>(v6290)
  t746 = extract<31:24>(v6290)
  t747 = extract<23:16>(v6290)
  t748 = extract<15:8>(v6290)
  t749 = extract<63:56>(v6316)
  t750 = extract<55:48>(v6316)
  t751 = extract<47:40>(v6316)
  t752 = extract<39:32>(v6316)
  t753 = extract<31:24>(v6316)
  t754 = extract<23:16>(v6316)
  t755 = extract<15:8>(v6316)
  t756 = extract<63:56>(v6329)
  t757 = extract<55:48>(v6329)
  t758 = extract<47:40>(v6329)
  t759 = extract<39:32>(v6329)
  t760 = extract<31:24>(v6329)
  t761 = extract<23:16>(v6329)
  t762 = extract<15:8>(v6329)
  t763 = extract<63:56>(v6342)
  t764 = extract<55:48>(v6342)
  t765 = extract<47:40>(v6342)
  t766 = extract<39:32>(v6342)
  t767 = extract<31:24>(v6342)
  t768 = extract<23:16>(v6342)
  t769 = extract<15:8>(v6342)
  t770 = extract<63:56>(v6924)
  t771 = extract<55:48>(v6924)
  t772 = extract<47:40>(v6924)
  t773 = extract<39:32>(v6924)
  t774 = extract<31:24>(v6924)
  t775 = extract<23:16>(v6924)
  t776 = extract<15:8>(v6924)
  t777 = extract<63:56>(v6911)
  t778 = extract<55:48>(v6911)
  t779 = extract<47:40>(v6911)
  t780 = extract<39:32>(v6911)
  t781 = extract<31:24>(v6911)
  t782 = extract<23:16>(v6911)
  t783 = extract<15:8>(v6911)
  t784 = extract<63:56>(v7015)
  t785 = extract<55:48>(v7015)
  t786 = extract<47:40>(v7015)
  t787 = extract<39:32>(v7015)
  t788 = extract<31:24>(v7015)
  t789 = extract<23:16>(v7015)
  t790 = extract<15:8>(v7015)
  t791 = extract<63:56>(v7164)
  t792 = extract<55:48>(v7164)
  t793 = extract<47:40>(v7164)
  t794 = extract<39:32>(v7164)
  t795 = extract<31:24>(v7164)
  t796 = extract<23:16>(v7164)
  t797 = extract<15:8>(v7164)
  t798 = (extract<31:0>(v7184) & extract<31:0>(v7089))
  t799 = extract<63:56>(v7187)
  t800 = extract<55:48>(v7187)
  t801 = extract<47:40>(v7187)
  t802 = extract<39:32>(v7187)
  t803 = extract<31:24>(v7186)
  t804 = extract<23:16>(v7186)
  t805 = extract<15:8>(v7186)
  t806 = extract<63:56>(v7842)
  t807 = extract<55:48>(v7842)
  t808 = extract<47:40>(v7842)
  t809 = extract<39:32>(v7842)
  t810 = extract<31:24>(v7842)
  t811 = extract<23:16>(v7842)
  t812 = extract<15:8>(v7842)
  t813 = extract<63:56>(v7879)
  t814 = extract<55:48>(v7879)
  t815 = extract<47:40>(v7879)
  t816 = extract<39:32>(v7879)
  t817 = extract<31:24>(v7879)
  t818 = extract<23:16>(v7879)
  t819 = extract<15:8>(v7879)
  t820 = extract<63:56>(v7898)
  t821 = extract<55:48>(v7898)
  t822 = extract<47:40>(v7898)
  t823 = extract<39:32>(v7898)
  t824 = extract<31:24>(v7898)
  t825 = extract<23:16>(v7898)
  t826 = extract<15:8>(v7898)
  t827 = extract<63:56>(v8049)
  t828 = extract<55:48>(v8049)
  t829 = extract<47:40>(v8049)
  t830 = extract<39:32>(v8049)
  t831 = extract<31:24>(v8049)
  t832 = extract<23:16>(v8049)
  t833 = extract<15:8>(v8049)
  t834 = extract<63:56>(v8408)
  t835 = extract<55:48>(v8408)
  t836 = extract<47:40>(v8408)
  t837 = extract<39:32>(v8408)
  t838 = extract<31:24>(v8408)
  t839 = extract<23:16>(v8408)
  t840 = extract<15:8>(v8408)
  t841 = (v7186 & 0x1)
  t842 = extract<63:56>(v8428)
  t843 = extract<55:48>(v8428)
  t844 = extract<47:40>(v8428)
  t845 = extract<39:32>(v8428)
  t846 = extract<31:24>(v8427)
  t847 = extract<23:16>(v8427)
  t848 = extract<15:8>(v8427)
  t849 = extract<63:56>(v8446)
  t850 = extract<55:48>(v8446)
  t851 = extract<47:40>(v8446)
  t852 = extract<39:32>(v8446)
  t853 = extract<31:24>(v8446)
  t854 = extract<23:16>(v8446)
  t855 = extract<15:8>(v8446)
  t856 = extract<63:56>(v9262)
  t857 = extract<55:48>(v9262)
  t858 = extract<47:40>(v9262)
  t859 = extract<39:32>(v9262)
  t860 = extract<31:24>(v9262)
  t861 = extract<23:16>(v9262)
  t862 = extract<15:8>(v9262)
  t863 = (0x26 | v8427)
  t864 = (0x1 & v9301)
  t865 = extract<63:56>(v9437)
  t866 = extract<55:48>(v9437)
  t867 = extract<47:40>(v9437)
  t868 = extract<39:32>(v9437)
  t869 = extract<31:24>(v9437)
  t870 = extract<23:16>(v9437)
  t871 = extract<15:8>(v9437)
  t872 = extract<63:56>(v9804)
  t873 = extract<55:48>(v9804)
  t874 = extract<47:40>(v9804)
  t875 = extract<39:32>(v9804)
  t876 = extract<31:24>(v9804)
  t877 = extract<23:16>(v9804)
  t878 = extract<15:8>(v9804)
  t879 = extract<63:56>(v9845)
  t880 = extract<55:48>(v9845)
  t881 = extract<47:40>(v9845)
  t882 = extract<39:32>(v9845)
  t883 = extract<31:24>(v9845)
  t884 = extract<23:16>(v9845)
  t885 = extract<15:8>(v9845)
  t886 = extract<63:56>(v9381)
  t887 = extract<55:48>(v9381)
  t888 = extract<47:40>(v9381)
  t889 = extract<39:32>(v9381)
  t890 = extract<31:24>(v9381)
  t891 = extract<23:16>(v9381)
  t892 = extract<15:8>(v9381)
  t893 = extract<63:56>(v9896)
  t894 = extract<55:48>(v9896)
  t895 = extract<47:40>(v9896)
  t896 = extract<39:32>(v9896)
  t897 = extract<31:24>(v9896)
  t898 = extract<23:16>(v9896)
  t899 = extract<15:8>(v9896)
  t900 = extract<63:56>(v9968)
  t901 = extract<55:48>(v9968)
  t902 = extract<47:40>(v9968)
  t903 = extract<39:32>(v9968)
  t904 = extract<31:24>(v9968)
  t905 = extract<23:16>(v9968)
  t906 = extract<15:8>(v9968)
  t907 = extract<63:56>(v10049)
  t908 = extract<55:48>(v10049)
  t909 = extract<47:40>(v10049)
  t910 = extract<39:32>(v10049)
  t911 = extract<31:24>(v10049)
  t912 = extract<23:16>(v10049)
  t913 = extract<15:8>(v10049)
  t914 = extract<63:56>(v10100)
  t915 = extract<55:48>(v10100)
  t916 = extract<47:40>(v10100)
  t917 = extract<39:32>(v10100)
  t918 = extract<31:24>(v10100)
  t919 = extract<23:16>(v10100)
  t920 = extract<15:8>(v10100)
  t921 = extract<31:0>(v10078)
  t922 = (v10119 & 0x7fffff)
  t923 = extract<31:0>((v10078 + v10130))
  t924 = (v10132 & 0x7fffff)
  t925 = extract<31:0>(v10169)
  t926 = (v10176 & 0x7fffff)
  t927 = (v10122 - v10135)
  t928 = extract<31:0>((v10202 + v10154))
  t929 = (extract<31:0>(v10169) + v10204)
  t930 = (v10207 & 0x7fffff)
  t931 = (extract<31:0>(v10260) + 0x1)
  t932 = (v10179 - v10232)
  t933 = (v10204 & 0x7fffff)
  t934 = (extract<31:0>(v10307) & extract<31:0>(v10202))
  t935 = (v10309 | extract<31:0>(v10291))
  t936 = (v10317 + v10267)
  t937 = ((v10379 == 0) ? 0x1 : 0x0)
  t938 = zext<?>(v10402)
  t939 = extract<63:56>(v10404)
  t940 = extract<55:48>(v10404)
  t941 = extract<47:40>(v10404)
  t942 = extract<39:32>(v10404)
  t943 = extract<31:24>(v10403)
  t944 = extract<23:16>(v10403)
  t945 = extract<15:8>(v10403)
  t946 = extract<63:56>(v10512)
  t947 = extract<55:48>(v10512)
  t948 = extract<47:40>(v10512)
  t949 = extract<39:32>(v10512)
  t950 = extract<31:24>(v10512)
  t951 = extract<23:16>(v10512)
  t952 = extract<15:8>(v10512)
  t953 = extract<31:0>(v10797)
  t954 = extract<63:56>(v10830)
  t955 = extract<55:48>(v10830)
  t956 = extract<47:40>(v10830)
  t957 = extract<39:32>(v10830)
  t958 = extract<31:24>(v10830)
  t959 = extract<23:16>(v10830)
  t960 = extract<15:8>(v10830)
  t961 = (v10807 & 0x3fffff)
  t962 = extract<31:0>(v10873)
  t963 = -(v10856)
  t964 = (v10898 + extract<31:0>(v10924))
  t965 = (v10943 & 0x3fffff)
  t966 = (v10943 - v10901)
  t967 = (v10962 - extract<31:0>(v10941))
  t968 = (0x3fffff & v10971)
  t969 = extract<31:0>(v11004)
  t970 = -(v10954)
  t971 = (extract<31:0>(v10873) + extract<31:0>(v10924))
  t972 = (v11045 & 0x3fffff)
  t973 = (extract<31:0>(v11068) & extract<31:0>(v10924))
  t974 = (v11070 | extract<31:0>(v11043))
  t975 = (v10980 - v10954)
  t976 = (v10901 + extract<31:0>(v10941))
  t977 = -(v11103)
  t978 = (v11112 & 0x3fffff)
  t979 = (extract<31:0>(v11135) & extract<31:0>(v10941))
  t980 = (v11137 | extract<31:0>(v11101))
  t981 = (v11145 + v11020)
  t982 = (v11162 + v11078)
  t983 = (v11171 - v11153)
  t984 = extract<31:0>(v11265)
  t985 = (v11291 & 0x7fffff)
  t986 = extract<31:0>((v11265 + v11304))
  t987 = (v11306 & 0x7fffff)
  t988 = extract<31:0>(v11319)
  t989 = (v11326 & 0x7fffff)
  t990 = (v11296 - v11309)
  t991 = (0xfffe00 + extract<31:0>(v11354))
  t992 = (extract<31:0>(v11319) + v11358)
  t993 = (0x7fffff & v11367)
  t994 = (extract<31:0>(v11398) + 0x1)
  t995 = (v11329 - v11376)
  t996 = (v11358 & 0x7fffff)
  t997 = (extract<31:0>(v11462) & extract<31:0>(v11354))
  t998 = (v11464 | extract<31:0>(v11429))
  t999 = (v11472 + v11405)
  t1000 = extract<63:56>(v11774)
  t1001 = extract<55:48>(v11774)
  t1002 = extract<47:40>(v11774)
  t1003 = extract<39:32>(v11774)
  t1004 = extract<31:24>(v11774)
  t1005 = extract<23:16>(v11774)
  t1006 = extract<15:8>(v11774)
  t1007 = extract<63:56>(v11787)
  t1008 = extract<55:48>(v11787)
  t1009 = extract<47:40>(v11787)
  t1010 = extract<39:32>(v11787)
  t1011 = extract<31:24>(v11787)
  t1012 = extract<23:16>(v11787)
  t1013 = extract<15:8>(v11787)
  t1014 = extract<63:56>(v11800)
  t1015 = extract<55:48>(v11800)
  t1016 = extract<47:40>(v11800)
  t1017 = extract<39:32>(v11800)
  t1018 = extract<31:24>(v11800)
  t1019 = extract<23:16>(v11800)
  t1020 = extract<15:8>(v11800)
  t1021 = extract<63:56>(v11813)
  t1022 = extract<55:48>(v11813)
  t1023 = extract<47:40>(v11813)
  t1024 = extract<39:32>(v11813)
  t1025 = extract<31:24>(v11813)
  t1026 = extract<23:16>(v11813)
  t1027 = extract<15:8>(v11813)
  t1028 = extract<63:56>(v11826)
  t1029 = extract<55:48>(v11826)
  t1030 = extract<47:40>(v11826)
  t1031 = extract<39:32>(v11826)
  t1032 = extract<31:24>(v11826)
  t1033 = extract<23:16>(v11826)
  t1034 = extract<15:8>(v11826)
  t1035 = extract<63:56>(v11839)
  t1036 = extract<55:48>(v11839)
  t1037 = extract<47:40>(v11839)
  t1038 = extract<39:32>(v11839)
  t1039 = extract<31:24>(v11839)
  t1040 = extract<23:16>(v11839)
  t1041 = extract<15:8>(v11839)
  t1042 = extract<63:56>(v11246)
  t1043 = extract<55:48>(v11246)
  t1044 = extract<47:40>(v11246)
  t1045 = extract<39:32>(v11246)
  t1046 = extract<31:24>(v11246)
  t1047 = extract<23:16>(v11246)
  t1048 = extract<15:8>(v11246)
  t1049 = extract<63:56>(v11630)
  t1050 = extract<55:48>(v11630)
  t1051 = extract<47:40>(v11630)
  t1052 = extract<39:32>(v11630)
  t1053 = extract<31:24>(v11630)
  t1054 = extract<23:16>(v11630)
  t1055 = extract<15:8>(v11630)
  t1056 = extract<63:56>(v11644)
  t1057 = extract<55:48>(v11644)
  t1058 = extract<47:40>(v11644)
  t1059 = extract<39:32>(v11644)
  t1060 = extract<31:24>(v11644)
  t1061 = extract<23:16>(v11644)
  t1062 = extract<15:8>(v11644)
  t1063 = extract<63:56>(v11725)
  t1064 = extract<55:48>(v11725)
  t1065 = extract<47:40>(v11725)
  t1066 = extract<39:32>(v11725)
  t1067 = extract<31:24>(v11725)
  t1068 = extract<23:16>(v11725)
  t1069 = extract<15:8>(v11725)
  t1070 = (0x1 & concat(v10411, v10412, v10413, v10414))
  t1071 = (0x26 & v11912)
  t1072 = (0x1 & v11929)
  t1073 = (v11946 | 0x1)
  t1074 = extract<63:56>(v11966)
  t1075 = extract<55:48>(v11966)
  t1076 = extract<47:40>(v11966)
  t1077 = extract<39:32>(v11966)
  t1078 = extract<31:24>(v11966)
  t1079 = extract<23:16>(v11966)
  t1080 = extract<15:8>(v11966)
  t1081 = extract<63:56>(v12077)
  t1082 = extract<55:48>(v12077)
  t1083 = extract<47:40>(v12077)
  t1084 = extract<39:32>(v12077)
  t1085 = extract<31:24>(v12077)
  t1086 = extract<23:16>(v12077)
  t1087 = extract<15:8>(v12077)
  t1088 = extract<63:56>(v12146)
  t1089 = extract<55:48>(v12146)
  t1090 = extract<47:40>(v12146)
  t1091 = extract<39:32>(v12146)
  t1092 = extract<31:24>(v12146)
  t1093 = extract<23:16>(v12146)
  t1094 = extract<15:8>(v12146)
  t1095 = extract<63:56>(v12351)
  t1096 = extract<55:48>(v12351)
  t1097 = extract<47:40>(v12351)
  t1098 = extract<39:32>(v12351)
  t1099 = extract<31:24>(v12351)
  t1100 = extract<23:16>(v12351)
  t1101 = extract<15:8>(v12351)
  t1102 = extract<63:56>(v12359)
  t1103 = extract<55:48>(v12359)
  t1104 = extract<47:40>(v12359)
  t1105 = extract<39:32>(v12359)
  t1106 = extract<31:24>(v12359)
  t1107 = extract<23:16>(v12359)
  t1108 = extract<15:8>(v12359)
  t1109 = extract<63:56>(v12391)
  t1110 = extract<55:48>(v12391)
  t1111 = extract<47:40>(v12391)
  t1112 = extract<39:32>(v12391)
  t1113 = extract<31:24>(v12391)
  t1114 = extract<23:16>(v12391)
  t1115 = extract<15:8>(v12391)
  t1116 = extract<63:56>(v12389)
  t1117 = extract<55:48>(v12389)
  t1118 = extract<47:40>(v12389)
  t1119 = extract<39:32>(v12389)
  t1120 = extract<31:24>(v12389)
  t1121 = extract<23:16>(v12389)
  t1122 = extract<15:8>(v12389)
  t1123 = extract<7:0>(v12537)
  t1124 = (0x2 * extract<7:0>(v12537))
  t1125 = (0x3 * extract<7:0>(v12537))
  t1126 = (0x4 * extract<7:0>(v12537))
  t1127 = (0x5 * extract<7:0>(v12537))
  t1128 = (0x6 * extract<7:0>(v12537))
  t1129 = (0x7 * extract<7:0>(v12537))
  t1130 = (0x8 * extract<7:0>(v12537))
  t1131 = (0x9 * extract<7:0>(v12537))
  t1132 = (0xa * extract<7:0>(v12537))
  t1133 = (0xb * extract<7:0>(v12537))
  t1134 = (0xc * extract<7:0>(v12537))
  t1135 = (0xd * extract<7:0>(v12537))
  t1136 = (0xe * extract<7:0>(v12537))
  t1137 = (0xf * extract<7:0>(v12537))
  t1138 = (0x10 * extract<7:0>(v12537))
  t1139 = (0x11 * extract<7:0>(v12537))
  t1140 = (0x12 * extract<7:0>(v12537))
  t1141 = (0x13 * extract<7:0>(v12537))
  t1142 = (0x14 * extract<7:0>(v12537))
  t1143 = (0x15 * extract<7:0>(v12537))
  t1144 = (0x16 * extract<7:0>(v12537))
  t1145 = (0x17 * extract<7:0>(v12537))
  t1146 = (0x18 * extract<7:0>(v12537))
  t1147 = (0x19 * extract<7:0>(v12537))
  t1148 = (0x1a * extract<7:0>(v12537))
  t1149 = (0x1b * extract<7:0>(v12537))
  t1150 = (0x1c * extract<7:0>(v12537))
  t1151 = (0x1d * extract<7:0>(v12537))
  t1152 = (0x1e * extract<7:0>(v12537))
  t1153 = (0x1f * extract<7:0>(v12537))
  t1154 = (0x20 * extract<7:0>(v12537))
  t1155 = (0x21 * extract<7:0>(v12537))
  t1156 = (0x22 * extract<7:0>(v12537))
  t1157 = (0x23 * extract<7:0>(v12537))
  t1158 = (0x24 * extract<7:0>(v12537))
  t1159 = (0x25 * extract<7:0>(v12537))
  t1160 = (0x26 * extract<7:0>(v12537))
  t1161 = (0x27 * extract<7:0>(v12537))
  t1162 = (0x28 * extract<7:0>(v12537))
  t1163 = (0x29 * extract<7:0>(v12537))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142474b37: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426662d5: mov rbp, rsp
    rbp = v2770;

    // 0x1426662dc: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1426662e8: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1426662f0: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1426662f8: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142666336: mov r11, rax
    r11 = v2859;

    // 0x142666368: mov rax, r10
    rax = v2807;

    // 0x14266636b: xor rax, rsi
    rax = v2918;

    // 0x142666372: mov rcx, rax
    rcx = v2929;

    // 0x142666379: mov rdx, rax
    rdx = v2929;

    // 0x142666390: mov r8, r10
    r8 = v2807;

    // 0x142666393: xor r8, rdi
    r8 = v2965;

    // 0x14266639a: mov rcx, r8
    rcx = v2976;

    // 0x1426663a1: mov rax, r8
    rax = v2976;

    // 0x1426663c3: mov rdi, r10
    rdi = v2807;

    // 0x1426663c6: mov r14, r10
    r14 = v2807;

    // 0x1426663c9: xor rdi, rsi
    rdi = v3027;

    // 0x1426663d0: mov rcx, rdi
    rcx = v3040;

    // 0x1426663d7: mov r10, rdi
    r10 = v3040;

    // 0x14266640f: mov rdi, r14
    rdi = v3031;

    // 0x142666416: xor rdi, rsi
    rdi = v3106;

    // 0x14266641d: mov rcx, rdi
    rcx = v3128;

    // 0x142666424: mov r10, rdi
    r10 = v3128;

    // 0x142666445: imul r11, rbx
    r11 = v2867;

    // 0x142666460: mov rsi, r14
    rsi = v3031;

    // 0x142666463: xor rsi, rdx
    rsi = v3215;

    // 0x14266646a: mov rcx, rsi
    rcx = v3226;

    // 0x142666471: mov r10, rsi
    r10 = v3226;

    // 0x142666494: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1426664a6: mov r11, rsi
    r11 = v3290;

    // 0x1426664a9: xor r11, r10
    r11 = t1;

    // 0x1426664ac: imul r11, r10
    r11 = t2;

    // 0x1426664b0: mov rcx, r11
    rcx = v3305;

    // 0x1426664b3: shr rcx, 0x3c
    rcx = t3;

    // 0x1426664b7: mov rax, r11
    rax = v3305;

    // 0x1426664ba: shr rax, 0x20
    rax = t4;

    // 0x1426664be: shr rax, cl
    rax = t5;

    // 0x1426664c7: xor rax, r11
    rax = t6;

    // 0x1426664ca: imul rax, r10
    rax = t7;

    // 0x1426664d8: mov r10, rsi
    r10 = v3290;

    // 0x1426664db: xor r10, r8
    r10 = t8;

    // 0x1426664de: imul r10, r8
    r10 = t9;

    // 0x1426664e2: mov rcx, r10
    rcx = v3367;

    // 0x1426664e5: shr rcx, 0x3c
    rcx = t10;

    // 0x1426664e9: mov rdi, r10
    rdi = v3367;

    // 0x1426664ec: shr rdi, 0x20
    rdi = t11;

    // 0x1426664f0: shr rdi, cl
    rdi = t12;

    // 0x1426664f3: xor rdi, r10
    rdi = t13;

    // 0x1426664f6: imul rdi, r8
    rdi = t14;

    // 0x1426664fa: xor rdi, rax
    rdi = t15;

    // 0x142666507: mov r10, rsi
    r10 = v3290;

    // 0x14266650a: xor r10, r8
    r10 = t16;

    // 0x14266650d: imul r10, r8
    r10 = t17;

    // 0x142666511: mov rcx, r10
    rcx = v3425;

    // 0x142666514: shr rcx, 0x3c
    rcx = t18;

    // 0x142666518: mov r11, r10
    r11 = v3425;

    // 0x14266651b: shr r11, 0x20
    r11 = t19;

    // 0x14266651f: shr r11, cl
    r11 = t20;

    // 0x14266652c: xor rcx, rdi
    rcx = t21;

    // 0x14266652f: xor r11, r10
    r11 = t22;

    // 0x142666532: imul r11, r8
    r11 = t23;

    // 0x142666536: xor r11, rax
    r11 = t24;

    // 0x142666543: xor rdi, r11
    rdi = t25;

    // 0x142666546: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x14266654a: add r8, rdx
    r8 = v3490;

    // 0x14266654d: mov r13, r8
    r13 = v3492;

    // 0x142666568: sub r14, rdx
    r14 = v3533;

    // 0x14266656b: imul r14, r8
    r14 = v3535;

    // 0x14266656f: or rdi, rcx
    rdi = t26;

    // 0x142666572: sete dil
    rdi = t27;

    // 0x142666580: mov r10, rsi
    r10 = v3290;

    // 0x142666583: xor r10, r8
    r10 = t28;

    // 0x142666586: imul r10, r8
    r10 = t29;

    // 0x14266658a: mov rcx, r10
    rcx = v3567;

    // 0x14266658d: shr rcx, 0x3c
    rcx = t30;

    // 0x142666591: mov r11, r10
    r11 = v3567;

    // 0x142666594: shr r11, 0x20
    r11 = t31;

    // 0x142666598: shr r11, cl
    r11 = t32;

    // 0x14266659b: xor r11, r10
    r11 = t33;

    // 0x14266659e: imul r11, r8
    r11 = t34;

    // 0x1426665a2: and bl, dil
    rbx = t35;

    // 0x1426665a5: xor r11, rax
    r11 = t36;

    // 0x1426665b7: sete dil
    rdi = t37;

    // 0x1426665bb: mov r11, rdi
    r11 = v3638;

    // 0x1426665c8: mov r8, rsi
    r8 = v3290;

    // 0x1426665cb: xor r8, rdi
    r8 = t38;

    // 0x1426665ce: imul r8, rdi
    r8 = t39;

    // 0x1426665d2: mov rcx, r8
    rcx = v3653;

    // 0x1426665d5: shr rcx, 0x3c
    rcx = t40;

    // 0x1426665d9: mov r10, r8
    r10 = v3653;

    // 0x1426665dc: shr r10, 0x20
    r10 = t41;

    // 0x1426665e0: shr r10, cl
    r10 = t42;

    // 0x1426665e3: movzx ecx, bl
    rcx = t43;

    // 0x1426665e6: and r11d, ecx
    r11 = t44;

    // 0x1426665e9: xor r10, r8
    r10 = t45;

    // 0x1426665ec: imul r10, rdi
    r10 = t46;

    // 0x1426665f0: xor r10, rax
    r10 = t47;

    // 0x1426665f3: sub r10, rdx
    r10 = v3705;

    // 0x1426665f6: sub r10, r14
    r10 = t48;

    // 0x142666603: add rax, r10
    rax = t49;

    // 0x14266661a: imul rax, r11
    rax = t50;

    // 0x14266661e: add rcx, rax
    rcx = t51;

    // 0x142666656: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14266665b: sub r15, rax
    r15 = t52;

    // 0x14266665e: or r11, qword ptr [rbp - 0x18]
    r11 = t53;

    // 0x142666662: imul r15, r11
    r15 = t54;

    // 0x142666666: add r15, rax
    r15 = t55;

    // 0x142666677: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14266667c: sub rbx, rax
    rbx = t56;

    // 0x142666683: imul rbx, r11
    rbx = t57;

    // 0x142666687: add rbx, rax
    rbx = t58;

    // 0x142666694: imul rax, r11
    rax = t59;

    // 0x1426666a2: add rcx, rax
    rcx = t60;

    // 0x1426666a5: imul rcx, qword ptr [rbp - 8]
    rcx = t61;

    // 0x1426666b4: mov ecx, esi
    rcx = t62;

    // 0x1426666b6: and ecx, r11d
    rcx = t63;

    // 0x1426666be: mov edx, esi
    rdx = t64;

    // 0x1426666c0: and edx, eax
    rdx = t65;

    // 0x1426666c2: add edx, edx
    rdx = t66;

    // 0x1426666c4: add eax, esi
    rax = t67;

    // 0x1426666c6: and eax, r11d
    rax = t68;

    // 0x1426666c9: neg edx
    rdx = t69;

    // 0x1426666cb: add edx, esi
    rdx = t70;

    // 0x1426666cd: add edx, 0x10bfbf
    rdx = t71;

    // 0x1426666d3: and edx, r11d
    rdx = t72;

    // 0x1426666d6: mov r14, rsi
    r14 = v3290;

    // 0x1426666d9: shr r14, 0x17
    r14 = t73;

    // 0x1426666dd: mov edi, r14d
    rdi = t74;

    // 0x1426666e0: and edi, r11d
    rdi = t75;

    // 0x1426666e6: mov r9, rsi
    r9 = v3290;

    // 0x1426666e9: shr r9, 0x16
    r9 = t76;

    // 0x1426666ed: and r9d, 0x27a19c
    r9 = t77;

    // 0x1426666f8: seta dil
    rdi = t78;

    // 0x1426666fe: adc r14d, 0x13d0ce
    r14 = t79;

    // 0x142666705: mov eax, r14d
    rax = t79;

    // 0x142666708: sub eax, r9d
    rax = t80;

    // 0x14266670b: sub eax, edi
    rax = t81;

    // 0x14266670d: mov r8d, eax
    r8 = t81;

    // 0x142666710: shl rax, 0x17
    rax = t82;

    // 0x142666714: or rdx, rax
    rdx = t83;

    // 0x142666717: and r8d, r11d
    r8 = t84;

    // 0x14266671a: and r14d, r11d
    r14 = t85;

    // 0x14266671d: mov r11, rsi
    r11 = v3290;

    // 0x142666720: shr r11, 0x2e
    r11 = t86;

    // 0x142666724: shr rsi, 0x2d
    rsi = t87;

    // 0x142666728: and esi, 0x71fe
    rsi = t88;

    // 0x14266672e: or r9d, edi
    r9 = t89;

    // 0x142666731: neg r9d
    r9 = t90;

    // 0x14266673d: sete cl
    rcx = t91;

    // 0x142666740: and ecx, edi
    rcx = t92;

    // 0x142666747: seta al
    rax = t93;

    // 0x14266674a: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x142666752: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x14266675a: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14266676a: mov r10, qword ptr [rbp - 0x60]
    r10 = v2899;

    // 0x14266676e: mov r13, qword ptr [rbp - 0x50]
    r13 = v3184;

    // 0x142666777: or eax, ecx
    rax = t94;

    // 0x142666779: or eax, esi
    rax = t95;

    // 0x14266677f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3771;

    // 0x142666791: mov rcx, qword ptr [rbp - 8]
    rcx = v3943;

    // 0x14266679d: adc r11d, 0
    r11 = t96;

    // 0x1426667a1: sub r11d, eax
    r11 = t97;

    // 0x1426667ae: and rax, rdx
    rax = t98;

    // 0x1426667b1: add r11d, 0x38ff
    r11 = t99;

    // 0x1426667b8: shl r11, 0x2e
    r11 = t100;

    // 0x1426667bc: sub rax, r8
    rax = t101;

    // 0x1426667bf: add rax, r11
    rax = t102;

    // 0x1426667c2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3851;

    // 0x1426667c6: imul rax, rdx
    rax = t103;

    // 0x1426667ca: add rax, r8
    rax = t104;

    // 0x1426667df: imul rax, rdx
    rax = t105;

    // 0x1426667ed: add rcx, rax
    rcx = t106;

    // 0x1426667fd: mov rax, qword ptr [rbp - 0x20]
    rax = v4261;

    // 0x142666801: sub rdi, rax
    rdi = t107;

    // 0x142666804: imul rdi, rdx
    rdi = t108;

    // 0x142666808: add rdi, rax
    rdi = t109;

    // 0x142666845: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3515;

    // 0x142666849: imul rax, rdx
    rax = v4545;

    // 0x14266685e: imul rcx, rdx
    rcx = v4555;

    // 0x142666862: mov rdx, rcx
    rdx = v4563;

    // 0x142666872: imul rcx, qword ptr [rbp - 0x38]
    rcx = t110;

    // 0x14266687b: add rax, rcx
    rax = t111;

    // 0x142666888: add rcx, rax
    rcx = t112;

    // 0x14266688b: add rcx, rsi
    rcx = t113;

    // 0x142666892: pop rbp
    rbp = v2057;

    // 0x1403e72c3: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v3862;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v3919;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v4428;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v4463;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v4492;

    // 0x1401ce987: mov rdi, r9
    rdi = v4673;

    // 0x1401ce98a: mov r15, r8
    r15 = v4649;

    // 0x1401ce98d: mov r12, rdx
    r12 = v4699;

    // 0x1401ce990: mov rdx, rcx
    rdx = v4643;

    // 0x1401ce99d: mov rsi, r9
    rsi = v4673;

    // 0x1401ce9a0: imul rsi, r8
    rsi = t114;

    // 0x1401ce9a4: mov r9, rsi
    r9 = v4837;

    // 0x1401ce9a7: shr r9, 0x20
    r9 = t115;

    // 0x1401ce9ab: mov rcx, rsi
    rcx = v4837;

    // 0x1401ce9ae: shr rcx, 0x3c
    rcx = t116;

    // 0x1401ce9b2: shr r9, cl
    r9 = t117;

    // 0x1401ce9b5: shl r15, 0x19
    r15 = t118;

    // 0x1401ce9bb: or r15, rdx
    r15 = t119;

    // 0x1401ce9d5: xor rsi, r9
    rsi = t120;

    // 0x1401ce9d8: imul rsi, r8
    rsi = t121;

    // 0x1401ce9dc: xor rsi, rdi
    rsi = t122;

    // 0x1401ce9df: imul r14, rsi
    r14 = t123;

    // 0x1401ce9e3: neg r14
    r14 = t124;

    // 0x1401cf1b3: pop rbx
    rbx = v4693;

    // 0x1401cf1b4: pop rbp
    rbp = v4685;

    // 0x1401cf1b5: pop rdi
    rdi = v4695;

    // 0x1401cf1b6: pop rsi
    rsi = v4663;

    // 0x1401cf1b7: pop r12
    r12 = v4653;

    // 0x1401cf1b9: pop r13
    r13 = v4677;

    // 0x1401cf1bb: pop r14
    r14 = v4655;

    // 0x1401cf1bd: pop r15
    r15 = v4679;

    // 0x14038d0ae: pop rax
    rax = v4873;

    // 0x14038d0c9: pop rax
    rax = v5186;

    // 0x14038d18b: pop rbx
    rbx = v4939;

    // 0x14038d18c: pop rax
    rax = v5233;

    // 0x141e5e9b7: mov rax, qword ptr [r12]
    rax = v5582;

    // 0x14267fabd: mov rbp, rsp
    rbp = v5675;

    // 0x14267fac7: mov r14, qword ptr [r12 + 8]
    r14 = v4887;

    // 0x14267facc: mov r8, qword ptr [r12 + 0xa8]
    r8 = v5220;

    // 0x14267fad4: mov rcx, qword ptr [r12 + 0x198]
    rcx = v5636;

    // 0x14267fb51: mov rcx, r15
    rcx = v5835;

    // 0x14267fb64: imul rdi, rax
    rdi = v5855;

    // 0x14267fb78: mov r9, r14
    r9 = v5697;

    // 0x14267fb82: mov rcx, r9
    rcx = v5894;

    // 0x14267fb89: mov r8, r9
    r8 = v5894;

    // 0x14267fb9d: mov r11, r14
    r11 = v5697;

    // 0x14267fba7: mov rcx, r11
    rcx = v5934;

    // 0x14267fbae: mov rbx, r11
    rbx = v5934;

    // 0x14267fbe4: mov r10, r14
    r10 = v5697;

    // 0x14267fbee: mov rcx, r10
    rcx = v6024;

    // 0x14267fbf5: mov r11, r10
    r11 = v6024;

    // 0x14267fc20: mov r11, r14
    r11 = v5697;

    // 0x14267fc2e: mov rcx, r11
    rcx = v6102;

    // 0x14267fc35: mov rbx, r11
    rbx = v6102;

    // 0x14267fc68: mov r10, r14
    r10 = v5697;

    // 0x14267fc72: mov rcx, r10
    rcx = v6185;

    // 0x14267fc79: mov r11, r10
    r11 = v6185;

    // 0x14267fc9d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v4833;

    // 0x14267fca6: mov r8, qword ptr [r12 + 0x50]
    r8 = v4957;

    // 0x14267fcb2: mov r14, qword ptr [r12 + 0x88]
    r14 = v4948;

    // 0x14267fcc1: mov r9, qword ptr [r12 + 0xc0]
    r9 = v5295;

    // 0x14267fcc9: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v4859;

    // 0x14267fcd8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v5311;

    // 0x14267fce7: mov r13, qword ptr [r12 + 0x150]
    r13 = v5308;

    // 0x14267fcf6: mov r11, qword ptr [r12 + 0x158]
    r11 = v4945;

    // 0x14267fd05: mov rcx, qword ptr [r12 + 0x170]
    rcx = v4831;

    // 0x14267fd11: mov rcx, qword ptr [r12]
    rcx = v5615;

    // 0x14267fd38: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5701;

    // 0x14267fd3f: mov rsi, r15
    rsi = v5835;

    // 0x14267fd52: mov rdi, rax
    rdi = v5820;

    // 0x14267fd55: imul r8, rax
    r8 = v6406;

    // 0x14267fd59: mov rax, qword ptr [rbp - 0x60]
    rax = v5699;

    // 0x14267fd7e: mov rsi, r15
    rsi = v5835;

    // 0x14267fd91: imul r8, rdi
    r8 = v6472;

    // 0x14267fdb6: mov rsi, r15
    rsi = v5835;

    // 0x14267fdc9: imul r8, rdi
    r8 = v6534;

    // 0x14267fe1f: mov rax, rdx
    rax = v6385;

    // 0x14267fe32: imul rsi, rdi
    rsi = v6594;

    // 0x14267fe3a: mov r13, r10
    r13 = v6381;

    // 0x14267fe60: mov rcx, r8
    rcx = v6700;

    // 0x14267fe76: imul rsi, rdi
    rsi = v6722;

    // 0x14267fea2: mov rcx, rax
    rcx = v6772;

    // 0x14267febf: mov r11, qword ptr [rbp - 0x58]
    r11 = v6342;

    // 0x14267fec3: mov rbx, r11
    rbx = v6813;

    // 0x14267fec6: xor rbx, r10
    rbx = t125;

    // 0x14267fec9: imul rbx, r10
    rbx = t126;

    // 0x14267fecd: mov rcx, rbx
    rcx = v6824;

    // 0x14267fed0: shr rcx, 0x3c
    rcx = t127;

    // 0x14267fed4: mov rsi, rbx
    rsi = v6824;

    // 0x14267fed7: shr rsi, 0x20
    rsi = t128;

    // 0x14267fedb: shr rsi, cl
    rsi = t129;

    // 0x14267fee8: mov r15, r11
    r15 = v6813;

    // 0x14267feeb: xor r15, r14
    r15 = t130;

    // 0x14267feee: imul r15, r14
    r15 = t131;

    // 0x14267fef2: mov rcx, r15
    rcx = v6864;

    // 0x14267fef5: shr rcx, 0x3c
    rcx = t132;

    // 0x14267fef9: mov rax, r15
    rax = v6864;

    // 0x14267fefc: shr rax, 0x20
    rax = t133;

    // 0x14267ff00: shr rax, cl
    rax = t134;

    // 0x14267ff03: xor rsi, rbx
    rsi = t135;

    // 0x14267ff06: imul rsi, r10
    rsi = t136;

    // 0x14267ff0a: xor rax, r15
    rax = t137;

    // 0x14267ff0d: imul rax, r14
    rax = t138;

    // 0x14267ff11: xor rsi, rax
    rsi = t139;

    // 0x14267ff1e: xor rcx, rsi
    rcx = t140;

    // 0x14267ff21: mov r14, rcx
    r14 = v6924;

    // 0x14267ff35: mov r10, r11
    r10 = v6813;

    // 0x14267ff38: xor r10, rsi
    r10 = t141;

    // 0x14267ff3b: imul r10, rsi
    r10 = t142;

    // 0x14267ff3f: mov rcx, r10
    rcx = v6955;

    // 0x14267ff42: shr rcx, 0x3c
    rcx = t143;

    // 0x14267ff46: mov rbx, r10
    rbx = v6955;

    // 0x14267ff49: shr rbx, 0x20
    rbx = t144;

    // 0x14267ff4d: shr rbx, cl
    rbx = t145;

    // 0x14267ff50: xor rbx, r10
    rbx = t146;

    // 0x14267ff53: imul rbx, rsi
    rbx = t147;

    // 0x14267ff57: xor rbx, rax
    rbx = t148;

    // 0x14267ff68: xor rcx, rbx
    rcx = t149;

    // 0x14267ff79: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6288;

    // 0x14267ff80: mov rsi, r13
    rsi = v7050;

    // 0x14267ff86: mov r8, rsi
    r8 = v7054;

    // 0x14267ff8f: or rcx, r14
    rcx = t150;

    // 0x14267ff92: sete sil
    rsi = t151;

    // 0x14267ffa0: xor r11, rbx
    r11 = t152;

    // 0x14267ffa3: imul r11, rbx
    r11 = t153;

    // 0x14267ffa7: mov rcx, r11
    rcx = v7100;

    // 0x14267ffaa: shr rcx, 0x3c
    rcx = t154;

    // 0x14267ffae: mov r15, r11
    r15 = v7100;

    // 0x14267ffb1: shr r15, 0x20
    r15 = t155;

    // 0x14267ffb5: shr r15, cl
    r15 = t156;

    // 0x14267ffc2: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6612;

    // 0x14267ffcd: xor r15, r11
    r15 = t157;

    // 0x14267ffd0: imul r15, rbx
    r15 = t158;

    // 0x14267ffd4: xor r15, rax
    r15 = t159;

    // 0x14267ffe1: xor rcx, r15
    rcx = t160;

    // 0x14267fff0: sete cl
    rcx = t161;

    // 0x14267fff3: and ecx, esi
    rcx = t162;

    // 0x142680009: imul r9, rcx
    r9 = t163;

    // 0x14268000d: add rbx, r9
    rbx = t164;

    // 0x14268001a: mov r10, qword ptr [rbp - 0x38]
    r10 = v5701;

    // 0x142680021: mov rdi, r13
    rdi = v7050;

    // 0x14268004a: mov r12, r15
    r12 = v7266;

    // 0x14268004d: xor r12, r8
    r12 = v7268;

    // 0x142680054: mov rcx, r12
    rcx = v7290;

    // 0x14268005b: mov rdx, r12
    rdx = v7290;

    // 0x142680083: mov r12, r15
    r12 = v7266;

    // 0x142680086: xor r12, rsi
    r12 = v7340;

    // 0x14268008d: mov rcx, r12
    rcx = v7351;

    // 0x142680094: mov r8, r12
    r8 = v7351;

    // 0x1426800b2: mov r12, r15
    r12 = v7266;

    // 0x1426800b9: xor r12, rsi
    r12 = v7398;

    // 0x1426800c0: mov rcx, r12
    rcx = v7420;

    // 0x1426800c7: mov r13, r12
    r13 = v7420;

    // 0x1426800f9: mov r11, qword ptr [rbp - 0x20]
    r11 = v5784;

    // 0x1426800fd: imul rbx, r11
    rbx = v7227;

    // 0x142680101: mov rsi, r9
    rsi = v7248;

    // 0x142680110: or r12, rcx
    r12 = v7451;

    // 0x142680120: xor r15, r12
    r15 = v7530;

    // 0x142680127: mov rcx, r15
    rcx = v7539;

    // 0x14268012e: mov r13, r15
    r13 = v7539;

    // 0x142680166: mov rax, qword ptr [rbp - 0x30]
    rax = v6772;

    // 0x14268018b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7187;

    // 0x14268018f: imul r15, rdx
    r15 = t165;

    // 0x142680193: add r8, r15
    r8 = t166;

    // 0x1426801b3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5699;

    // 0x1426801b7: mov rdi, rcx
    rdi = v7700;

    // 0x1426801c4: imul r9, rdx
    r9 = t167;

    // 0x1426801d2: add rcx, r9
    rcx = t168;

    // 0x1426801d5: add rcx, -0x60
    rcx = t169;

    // 0x1426801fd: imul r14, r12
    r14 = v7321;

    // 0x142680204: imul rax, r12
    rax = v7692;

    // 0x14268020b: imul rdi, r12
    rdi = v7777;

    // 0x142680212: sub r14, rbx
    r14 = t170;

    // 0x142680215: mov rsi, r15
    rsi = v7732;

    // 0x142680218: lea rdx, [rbx + r15]
    rdx = t171;

    // 0x142680220: imul r8, r11
    r8 = v7665;

    // 0x142680224: sub rax, r8
    rax = t172;

    // 0x142680227: add r8, r15
    r8 = t173;

    // 0x14268022a: imul rcx, r11
    rcx = v7750;

    // 0x14268022e: add rsi, rcx
    rsi = t174;

    // 0x142680238: sub rdi, rcx
    rdi = t175;

    // 0x142680259: mov rdx, r10
    rdx = v7237;

    // 0x142680280: mov rbx, rdi
    rbx = v7965;

    // 0x14268028d: mov r9, qword ptr [rbp - 0x58]
    r9 = v6342;

    // 0x142680291: xor r9, rdi
    r9 = t176;

    // 0x142680294: imul r9, rdi
    r9 = t177;

    // 0x142680298: mov rcx, r9
    rcx = v7986;

    // 0x14268029b: shr rcx, 0x3c
    rcx = t178;

    // 0x14268029f: mov r10, r9
    r10 = v7986;

    // 0x1426802a2: shr r10, 0x20
    r10 = t179;

    // 0x1426802a6: shr r10, cl
    r10 = t180;

    // 0x1426802a9: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7947;

    // 0x1426802b8: xor r10, r9
    r10 = t181;

    // 0x1426802bb: imul r10, rdi
    r10 = t182;

    // 0x1426802bf: xor r10, qword ptr [rbp - 0x48]
    r10 = t183;

    // 0x1426802c3: mov r9, r10
    r9 = v8049;

    // 0x1426802e0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6676;

    // 0x1426802e7: sub rbx, rcx
    rbx = v8089;

    // 0x1426802f1: imul rbx, rsi
    rbx = v8101;

    // 0x1426802f5: lea rdi, [rcx + rbx]
    rdi = v8109;

    // 0x1426802f9: sub r9, rdi
    r9 = t184;

    // 0x142680306: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6249;

    // 0x14268030a: mov r15, rdx
    r15 = v8125;

    // 0x142680314: mov rcx, r15
    rcx = v8136;

    // 0x14268031b: mov r11, r15
    r11 = v8136;

    // 0x14268032f: add rcx, r9
    rcx = t185;

    // 0x142680332: mov rsi, rcx
    rsi = v8167;

    // 0x142680346: mov r15, rdx
    r15 = v8125;

    // 0x142680350: mov rcx, r15
    rcx = v8199;

    // 0x142680357: mov r10, r15
    r10 = v8199;

    // 0x142680382: mov r12, rdx
    r12 = v8125;

    // 0x14268038c: mov rcx, r12
    rcx = v8266;

    // 0x142680393: mov r11, r12
    r11 = v8266;

    // 0x1426803b1: mov r12, rdx
    r12 = v8125;

    // 0x1426803bb: mov rcx, r12
    rcx = v8324;

    // 0x1426803c2: mov r13, r12
    r13 = v8324;

    // 0x1426803c9: shr r13, cl
    r13 = v8339;

    // 0x1426803f3: mov r15, qword ptr [rbp - 0x28]
    r15 = v5754;

    // 0x1426803f7: imul r14, r15
    r14 = v7832;

    // 0x1426803fb: imul rax, r15
    rax = v7859;

    // 0x1426803ff: mov r11, qword ptr [rbp - 0x30]
    r11 = v7898;

    // 0x142680403: imul r11, r15
    r11 = v8406;

    // 0x14268040b: mov r11, qword ptr [rbp - 0x10]
    r11 = v7187;

    // 0x14268040f: mov r15, qword ptr [rbp - 0x20]
    r15 = v5784;

    // 0x142680413: and r11d, r15d
    r11 = t186;

    // 0x14268041a: imul rsi, r11
    rsi = t187;

    // 0x142680425: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7842;

    // 0x142680440: setne r8b
    r8 = t188;

    // 0x142680447: mov r14, rax
    r14 = v8491;

    // 0x14268045f: mov rcx, rdx
    rcx = v8520;

    // 0x142680466: mov r11, rdx
    r11 = v8520;

    // 0x14268047a: add rdi, rsi
    rdi = t189;

    // 0x14268047d: sub r11, rdi
    r11 = t190;

    // 0x14268048a: add rdx, r11
    rdx = t191;

    // 0x14268049b: mov r10, r12
    r10 = v8483;

    // 0x14268049e: xor r10, r9
    r10 = v8597;

    // 0x1426804a5: mov rcx, r10
    rcx = v8608;

    // 0x1426804ac: mov r11, r10
    r11 = v8608;

    // 0x1426804c0: sub r14, rdi
    r14 = t192;

    // 0x1426804c3: sub r14, rdx
    r14 = v8639;

    // 0x1426804d7: mov r15, r12
    r15 = v8483;

    // 0x1426804da: xor r15, r9
    r15 = v8666;

    // 0x1426804e1: mov rcx, r15
    rcx = v8677;

    // 0x1426804e8: mov r10, r15
    r10 = v8677;

    // 0x142680506: mov r15, r12
    r15 = v8483;

    // 0x142680509: xor r15, r9
    r15 = v8724;

    // 0x142680510: mov rcx, r15
    rcx = v8735;

    // 0x142680517: mov r13, r15
    r13 = v8735;

    // 0x142680553: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5701;

    // 0x142680561: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5754;

    // 0x14268056f: imul r14, rcx
    r14 = v8647;

    // 0x142680573: mov rcx, rax
    rcx = v8766;

    // 0x142680587: mov r15, r12
    r15 = v8483;

    // 0x14268058a: mov rax, r12
    rax = v8483;

    // 0x142680594: xor r15, r9
    r15 = v8876;

    // 0x14268059b: mov rcx, r15
    rcx = v8900;

    // 0x1426805a2: mov r13, r15
    r13 = v8900;

    // 0x1426805d2: mov r12, rcx
    r12 = v8981;

    // 0x1426805df: xor rax, r9
    rax = v8985;

    // 0x1426805e6: mov rcx, rax
    rcx = v8994;

    // 0x1426805ed: mov r13, rax
    r13 = v8994;

    // 0x142680608: sub r13, rdi
    r13 = t193;

    // 0x14268060b: sub r13, rdx
    r13 = v9050;

    // 0x14268060e: sub r13, r14
    r13 = t194;

    // 0x14268061b: add r10, r13
    r10 = t195;

    // 0x142680628: mov rax, qword ptr [rbp - 0x78]
    rax = v7266;

    // 0x14268062c: xor rax, r9
    rax = v9084;

    // 0x142680633: mov rcx, rax
    rcx = v9095;

    // 0x14268063a: mov r11, rax
    r11 = v9095;

    // 0x142680644: mov r15, qword ptr [rbp - 0x98]
    r15 = v7605;

    // 0x142680659: sub r11, rdi
    r11 = t196;

    // 0x142680667: sub r11, rdx
    r11 = v9151;

    // 0x14268066a: sub r11, r14
    r11 = t197;

    // 0x14268066d: sub r11, r10
    r11 = v9182;

    // 0x14268067a: add rcx, r11
    rcx = t198;

    // 0x142680684: add rbx, qword ptr [rbp - 0x68]
    rbx = t199;

    // 0x142680688: add rbx, rdx
    rbx = v9216;

    // 0x14268068b: add rbx, r14
    rbx = t200;

    // 0x14268068e: add rbx, r10
    rbx = v9232;

    // 0x14268069b: add rax, rbx
    rax = t201;

    // 0x14268069e: imul rcx, r15
    rcx = v9200;

    // 0x1426806a2: add rax, rcx
    rax = t202;

    // 0x1426806a9: mov cl, byte ptr [rbp - 0x50]
    rcx = t203;

    // 0x1426806ac: or r8b, cl
    r8 = t188;

    // 0x1426806af: mov al, byte ptr [rbp - 1]
    rax = t204;

    // 0x1426806b2: or al, cl
    rax = t204;

    // 0x1426806b7: or eax, dword ptr [rbp - 0x10]
    rax = t205;

    // 0x1426806be: and edi, eax
    rdi = t206;

    // 0x1426806c0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5701;

    // 0x1426806cc: mov r8, qword ptr [rbp - 0xd8]
    r8 = v8470;

    // 0x1426806d3: mov rax, r8
    rax = v9338;

    // 0x1426806d9: mov r14, qword ptr [rbp - 0x80]
    r14 = v5697;

    // 0x1426806dd: mov rdx, r14
    rdx = v9349;

    // 0x1426806e0: sub rdx, rax
    rdx = v9351;

    // 0x1426806e3: mov r13, qword ptr [rbp - 0x20]
    r13 = v8848;

    // 0x1426806e7: or rdi, r13
    rdi = t207;

    // 0x1426806ea: or rdi, r12
    rdi = v9363;

    // 0x1426806ed: imul rdx, rdi
    rdx = t208;

    // 0x1426806f1: mov r11, rdi
    r11 = v9370;

    // 0x1426806fc: mov rsi, r8
    rsi = v9338;

    // 0x142680702: sub rsi, rax
    rsi = v9402;

    // 0x142680705: add rax, rdx
    rax = v9377;

    // 0x142680708: sub rsi, rdx
    rsi = t209;

    // 0x14268070b: imul rsi, r15
    rsi = v9425;

    // 0x14268070f: add rsi, rax
    rsi = t210;

    // 0x142680743: mov rax, r14
    rax = v9349;

    // 0x142680750: mov rsi, r14
    rsi = v9349;

    // 0x14268077e: mov rdx, r14
    rdx = v9349;

    // 0x142680785: mov r8, r14
    r8 = v9349;

    // 0x1426807cc: mov rsi, rcx
    rsi = v9620;

    // 0x1426807d9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6249;

    // 0x1426807e0: imul rcx, r11
    rcx = t211;

    // 0x1426807e4: mov rax, qword ptr [rbp - 0xa0]
    rax = v6316;

    // 0x1426807eb: sub rax, rsi
    rax = t212;

    // 0x1426807f5: mov rdx, rax
    rdx = v9804;

    // 0x1426807f8: sub rdx, rcx
    rdx = t213;

    // 0x1426807fb: add rcx, rsi
    rcx = t214;

    // 0x1426807fe: imul rdx, r15
    rdx = v9825;

    // 0x142680802: add rdx, rcx
    rdx = t215;

    // 0x142680809: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6262;

    // 0x142680810: sub rdi, r14
    rdi = t216;

    // 0x142680813: mov rcx, r11
    rcx = v9381;

    // 0x142680816: mov r10, r11
    r10 = v9381;

    // 0x142680820: or rcx, r15
    rcx = t217;

    // 0x142680823: mov r9, rcx
    r9 = v9889;

    // 0x142680837: mov r8, qword ptr [rbp - 0x58]
    r8 = v6342;

    // 0x14268083b: mov rsi, r8
    rsi = v9911;

    // 0x14268083e: xor rsi, rdx
    rsi = t218;

    // 0x142680841: imul rsi, rdx
    rsi = t219;

    // 0x142680845: mov rcx, rsi
    rcx = v9922;

    // 0x142680848: shr rcx, 0x3c
    rcx = t220;

    // 0x14268084c: mov rax, rsi
    rax = v9922;

    // 0x14268084f: shr rax, 0x20
    rax = t221;

    // 0x142680853: shr rax, cl
    rax = t222;

    // 0x142680856: mov rcx, rdi
    rcx = v9866;

    // 0x142680859: imul rcx, r9
    rcx = t223;

    // 0x142680861: add rcx, r14
    rcx = t224;

    // 0x14268086b: xor rax, rsi
    rax = t225;

    // 0x14268086e: imul rax, rdx
    rax = t226;

    // 0x14268087c: mov rsi, r8
    rsi = v9911;

    // 0x14268087f: xor rsi, rdx
    rsi = t227;

    // 0x142680882: imul rsi, rdx
    rsi = t228;

    // 0x142680886: mov rcx, rsi
    rcx = v10009;

    // 0x142680889: shr rcx, 0x3c
    rcx = t229;

    // 0x14268088d: mov rdi, rsi
    rdi = v10009;

    // 0x142680890: shr rdi, 0x20
    rdi = t230;

    // 0x142680894: shr rdi, cl
    rdi = t231;

    // 0x142680897: xor rdi, rsi
    rdi = t232;

    // 0x14268089a: imul rdi, rdx
    rdi = t233;

    // 0x14268089e: xor rdi, rax
    rdi = t234;

    // 0x1426808af: xor rax, rdi
    rax = t235;

    // 0x1426808bc: add rdi, rax
    rdi = t236;

    // 0x1426808bf: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6275;

    // 0x1426808c6: sub rcx, r8
    rcx = t237;

    // 0x1426808c9: imul rcx, r9
    rcx = t238;

    // 0x1426808cd: add rcx, r8
    rcx = t239;

    // 0x1426808d7: mov esi, edi
    rsi = t240;

    // 0x1426808d9: and esi, r12d
    rsi = t241;

    // 0x1426808dc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5699;

    // 0x1426808e0: lea eax, [rdi + rcx]
    rax = t242;

    // 0x1426808e3: and eax, r12d
    rax = t243;

    // 0x1426808e6: mov rdx, rcx
    rdx = v10130;

    // 0x1426808e9: mov r14, rcx
    r14 = v10130;

    // 0x1426808f0: mov r9, rdx
    r9 = v10147;

    // 0x1426808fa: mov r8, rdi
    r8 = v10078;

    // 0x1426808fd: shr r8, 0x17
    r8 = t244;

    // 0x142680901: mov edx, r8d
    rdx = t245;

    // 0x142680904: and edx, r12d
    rdx = t246;

    // 0x14268090b: seta cl
    rcx = t247;

    // 0x14268090e: lea esi, [rcx + r9]
    rsi = t248;

    // 0x142680912: add r8d, esi
    r8 = t249;

    // 0x142680915: mov ebx, r8d
    rbx = t249;

    // 0x142680918: shl r8, 0x17
    r8 = t250;

    // 0x14268091c: or rax, r8
    rax = t251;

    // 0x14268091f: and ebx, r12d
    rbx = t252;

    // 0x142680922: mov r8, r14
    r8 = v10145;

    // 0x142680930: shr rdi, 0x2e
    rdi = t253;

    // 0x142680934: add edi, r8d
    rdi = t254;

    // 0x14268093c: seta r8b
    r8 = t255;

    // 0x142680948: sete dl
    rdx = t256;

    // 0x14268094b: and edx, ecx
    rdx = t257;

    // 0x14268094d: or edx, r8d
    rdx = t258;

    // 0x142680950: add edx, edi
    rdx = t259;

    // 0x142680952: shl rdx, 0x2e
    rdx = t260;

    // 0x142680960: and rax, r12
    rax = t261;

    // 0x142680963: or rax, rdx
    rax = t262;

    // 0x142680966: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7164;

    // 0x14268096d: or rsi, qword ptr [rbp - 0x88]
    rsi = t263;

    // 0x14268097e: mov rcx, rax
    rcx = v10350;

    // 0x142680981: imul rcx, rdx
    rcx = t264;

    // 0x142680985: or rsi, qword ptr [rbp - 0x90]
    rsi = t265;

    // 0x14268098c: setne bl
    rbx = t266;

    // 0x142680999: imul rsi, rax
    rsi = t267;

    // 0x14268099d: mov rax, r14
    rax = v10145;

    // 0x1426809a4: or bl, byte ptr [rbp - 0x50]
    rbx = t266;

    // 0x1426809a7: movzx edx, bl
    rdx = t268;

    // 0x1426809ae: or rdx, qword ptr [rbp - 0x18]
    rdx = v10404;

    // 0x1426809b2: add rax, rsi
    rax = t269;

    // 0x1426809b5: add rsi, r14
    rsi = t270;

    // 0x1426809b8: imul rdx, rsi
    rdx = t271;

    // 0x1426809bc: add rcx, rdx
    rcx = t272;

    // 0x1426809bf: sub rax, rdx
    rax = t273;

    // 0x1426809c2: sub rsi, rdx
    rsi = t274;

    // 0x1426809c5: imul rax, r13
    rax = v10452;

    // 0x1426809c9: add rcx, rax
    rcx = t275;

    // 0x1426809cc: sub rsi, rax
    rsi = t276;

    // 0x1426809cf: mov rax, qword ptr [rbp - 0xe0]
    rax = v9025;

    // 0x1426809d6: or rax, r15
    rax = v9126;

    // 0x1426809e0: imul rsi, rax
    rsi = v10480;

    // 0x1426809e4: add rsi, rcx
    rsi = t277;

    // 0x1426809ee: mov r11, qword ptr [rbp - 0xd8]
    r11 = v8470;

    // 0x1426809ff: mov rdx, r11
    rdx = v10531;

    // 0x142680a37: or r14, rdi
    r14 = v10612;

    // 0x142680a3d: mov rdi, r11
    rdi = v10531;

    // 0x142680a8b: or r14, rdx
    r14 = v10774;

    // 0x142680a91: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6329;

    // 0x142680a98: or eax, ecx
    rax = t278;

    // 0x142680a9a: lea r15d, [r11 + rcx]
    r15 = t279;

    // 0x142680a9e: mov esi, r15d
    rsi = t279;

    // 0x142680aa4: mov rax, qword ptr [rbp - 0xb8]
    rax = v6290;

    // 0x142680aab: sub rax, r14
    rax = v10820;

    // 0x142680aae: imul rax, r10
    rax = t280;

    // 0x142680ac3: and esi, edx
    rsi = t281;

    // 0x142680ac8: mov rax, rcx
    rax = v10797;

    // 0x142680acb: shr rax, 0x16
    rax = t282;

    // 0x142680acf: mov rdi, r11
    rdi = v10531;

    // 0x142680adc: lea r8d, [rdi + rax]
    r8 = t283;

    // 0x142680ae0: or edi, eax
    rdi = t284;

    // 0x142680ae7: seta r10b
    r10 = t285;

    // 0x142680af1: seta r13b
    r13 = t286;

    // 0x142680af5: add r8d, r10d
    r8 = t287;

    // 0x142680af8: mov esi, r8d
    rsi = t287;

    // 0x142680afb: and esi, edx
    rsi = t288;

    // 0x142680afd: sub r8d, edi
    r8 = t289;

    // 0x142680b00: sub r8d, r13d
    r8 = t290;

    // 0x142680b03: and edx, r8d
    rdx = t291;

    // 0x142680b06: shl r8, 0x16
    r8 = t292;

    // 0x142680b0a: or r15, r8
    r15 = v10988;

    // 0x142680b0d: mov r8, rcx
    r8 = v10797;

    // 0x142680b10: shr r8, 0x2c
    r8 = t293;

    // 0x142680b1b: or ebx, r8d
    rbx = t294;

    // 0x142680b23: seta cl
    rcx = t295;

    // 0x142680b26: add eax, r10d
    rax = t296;

    // 0x142680b31: sete r9b
    r9 = t297;

    // 0x142680b35: and r9d, r10d
    r9 = t298;

    // 0x142680b38: or r9d, ecx
    r9 = t299;

    // 0x142680b3f: seta al
    rax = t300;

    // 0x142680b42: add edi, r13d
    rdi = t301;

    // 0x142680b45: neg edi
    rdi = t302;

    // 0x142680b4f: sete cl
    rcx = t303;

    // 0x142680b52: and ecx, r13d
    rcx = t304;

    // 0x142680b55: or ecx, eax
    rcx = t305;

    // 0x142680b57: add ecx, ebx
    rcx = t306;

    // 0x142680b59: add r11d, r8d
    r11 = t307;

    // 0x142680b5c: add r11d, r9d
    r11 = t308;

    // 0x142680b5f: sub r11d, ecx
    r11 = t309;

    // 0x142680b6c: and r12, r15
    r12 = t310;

    // 0x142680b6f: shl r11, 0x2c
    r11 = t311;

    // 0x142680b73: or r12, r11
    r12 = t312;

    // 0x142680b76: mov rdi, r12
    rdi = v11205;

    // 0x142680b79: sub rdi, r14
    rdi = v11212;

    // 0x142680b7c: mov rax, qword ptr [rbp - 0xb8]
    rax = v10830;

    // 0x142680b83: sub rdi, rax
    rdi = t313;

    // 0x142680b86: mov r13, qword ptr [rbp - 0x98]
    r13 = v9126;

    // 0x142680b8d: imul rdi, r13
    rdi = v11224;

    // 0x142680b91: add rdi, rax
    rdi = t314;

    // 0x142680b94: add rdi, r14
    rdi = v11238;

    // 0x142680ba1: xor rcx, qword ptr [rbp - 0x80]
    rcx = t315;

    // 0x142680baf: add r14, rcx
    r14 = t316;

    // 0x142680bb2: mov r10, qword ptr [rbp - 0x100]
    r10 = v6303;

    // 0x142680bb9: mov r15, qword ptr [rbp - 0xf8]
    r15 = v6612;

    // 0x142680bc0: sub r15, r10
    r15 = v11275;

    // 0x142680bc3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8071;

    // 0x142680bc7: imul rsi, r15
    rsi = v11277;

    // 0x142680bcb: mov edx, r14d
    rdx = t317;

    // 0x142680bd3: and edx, ecx
    rdx = t318;

    // 0x142680bd5: mov rax, qword ptr [rbp - 0x60]
    rax = v5699;

    // 0x142680bd9: lea r9d, [r14 + rax]
    r9 = t319;

    // 0x142680bdd: and r9d, ecx
    r9 = t320;

    // 0x142680be0: mov r8, r14
    r8 = v11265;

    // 0x142680be3: shr r8, 0x17
    r8 = t321;

    // 0x142680be7: mov ebx, r8d
    rbx = t322;

    // 0x142680bea: and ebx, ecx
    rbx = t323;

    // 0x142680bf7: seta cl
    rcx = t324;

    // 0x142680bfa: mov rax, qword ptr [rbp - 0x118]
    rax = v10147;

    // 0x142680c01: add eax, ecx
    rax = t325;

    // 0x142680c03: add r8d, eax
    r8 = t326;

    // 0x142680c06: and r11d, r8d
    r11 = t327;

    // 0x142680c09: shl r8, 0x17
    r8 = t328;

    // 0x142680c0d: or r9, r8
    r9 = t329;

    // 0x142680c10: shr r14, 0x2e
    r14 = t330;

    // 0x142680c14: add r14d, dword ptr [rbp - 0x110]
    r14 = t331;

    // 0x142680c20: seta dl
    rdx = t332;

    // 0x142680c23: mov r8, qword ptr [rbp - 0x150]
    r8 = v7879;

    // 0x142680c2a: mov r11, qword ptr [rbp - 0x30]
    r11 = v8408;

    // 0x142680c2e: mov rbx, qword ptr [rbp - 0x148]
    rbx = v8019;

    // 0x142680c41: sete r8b
    r8 = t333;

    // 0x142680c45: and r8d, ecx
    r8 = t334;

    // 0x142680c48: or r8d, edx
    r8 = t335;

    // 0x142680c4b: add r8d, r14d
    r8 = t336;

    // 0x142680c58: and r9, rax
    r9 = t337;

    // 0x142680c5b: shl r8, 0x2e
    r8 = t338;

    // 0x142680c5f: or r9, r8
    r9 = t339;

    // 0x142680c70: imul rcx, r9
    rcx = t340;

    // 0x142680c74: mov r9, r10
    r9 = v11273;

    // 0x142680c77: lea rdx, [rsi + r10]
    rdx = v11287;

    // 0x142680c7f: sub rcx, rdx
    rcx = t341;

    // 0x142680c82: mov r14, qword ptr [rbp - 0x10]
    r14 = v8428;

    // 0x142680c86: imul rcx, r14
    rcx = t342;

    // 0x142680c8a: add rsi, rcx
    rsi = t343;

    // 0x142680c8d: mov r8, r15
    r8 = v11277;

    // 0x142680c90: sub r8, rsi
    r8 = t344;

    // 0x142680c93: mov r15, qword ptr [rbp - 0x18]
    r15 = v8491;

    // 0x142680c9b: add rsi, r8
    rsi = v11542;

    // 0x142680c9e: sub r9, rsi
    r9 = t345;

    // 0x142680ca1: imul r9, qword ptr [rbp - 0x20]
    r9 = v11574;

    // 0x142680ca6: add rsi, r9
    rsi = t346;

    // 0x142680ca9: neg rsi
    rsi = t347;

    // 0x142680cac: imul rsi, qword ptr [rbp - 0x88]
    rsi = v11594;

    // 0x142680cb4: add rcx, rdx
    rcx = t348;

    // 0x142680cb7: add rcx, r8
    rcx = v11606;

    // 0x142680cba: add rcx, r9
    rcx = t349;

    // 0x142680cbd: add rcx, rsi
    rcx = t350;

    // 0x142680cc0: mov r9, qword ptr [rbp - 0x68]
    r9 = v9896;

    // 0x142680cc4: imul r9, qword ptr [rbp - 0xa0]
    r9 = t351;

    // 0x142680ccc: add r9, qword ptr [rbp - 0x70]
    r9 = t352;

    // 0x142680cda: mov r11, qword ptr [rbp - 0x38]
    r11 = v5701;

    // 0x142680cee: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6329;

    // 0x142680cf5: add r8, rsi
    r8 = t353;

    // 0x142680cf8: imul r8, qword ptr [rbp - 0x108]
    r8 = t354;

    // 0x142680d00: sub rsi, r8
    rsi = t355;

    // 0x142680d03: add rsi, r12
    rsi = t356;

    // 0x142680d06: add r8, rdx
    r8 = t357;

    // 0x142680d13: add rax, r8
    rax = t358;

    // 0x142680d16: imul rsi, r13
    rsi = v11695;

    // 0x142680d1a: add rax, rsi
    rax = t359;

    // 0x142680d1d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8963;

    // 0x142680d2b: mov r8, qword ptr [rbp - 0x120]
    r8 = v8483;

    // 0x142680d32: mov r10, qword ptr [rbp - 0x58]
    r10 = v6342;

    // 0x142680d36: sub r8, r10
    r8 = t360;

    // 0x142680d3c: mov sil, byte ptr [rbp - 1]
    rsi = t361;

    // 0x142680d40: or sil, bl
    rsi = t361;

    // 0x142680d4a: mov r12, qword ptr [rbp - 0x160]
    r12 = v5578;

    // 0x142680d51: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9262;

    // 0x142680d59: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9437;

    // 0x142680d62: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9845;

    // 0x142680d6b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9968;

    // 0x142680d77: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10100;

    // 0x142680d86: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10512;

    // 0x142680db5: setne cl
    rcx = t362;

    // 0x142680dc2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8071;

    // 0x142680dc6: imul rax, rdx
    rax = v11898;

    // 0x142680dd4: imul r9, rdx
    r9 = v11906;

    // 0x142680dd8: and edx, dword ptr [rbp - 0x50]
    rdx = t363;

    // 0x142680ddb: or edx, r15d
    rdx = t363;

    // 0x142680de2: and esi, edx
    rsi = t364;

    // 0x142680de4: or cl, bl
    rcx = t362;

    // 0x142680de9: and ecx, esi
    rcx = t365;

    // 0x142680deb: or ecx, r13d
    rcx = t366;

    // 0x142680dee: imul rcx, r8
    rcx = t367;

    // 0x142680df2: add rcx, r10
    rcx = t368;

    // 0x142680e0a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6676;

    // 0x142680e11: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6288;

    // 0x142680e18: add rcx, r11
    rcx = v11996;

    // 0x142680e1b: mov rdx, qword ptr [rbp - 0x158]
    rdx = v8049;

    // 0x142680e22: sub rdx, rcx
    rdx = t369;

    // 0x142680e25: mov r10, rcx
    r10 = v11998;

    // 0x142680e32: add rdi, rdx
    rdi = t370;

    // 0x142680e42: imul rdi, r14
    rdi = t371;

    // 0x142680e54: mov rbx, r9
    rbx = v11908;

    // 0x142680e57: imul rdx, r14
    rdx = t372;

    // 0x142680e5b: mov r9, r14
    r9 = v11536;

    // 0x142680e5e: mov r14, qword ptr [rbp - 0x20]
    r14 = v8848;

    // 0x142680e62: or r9, r14
    r9 = t373;

    // 0x142680e65: imul r9, r8
    r9 = t374;

    // 0x142680e76: add r8, r9
    r8 = t375;

    // 0x142680e81: add r10, rdi
    r10 = t376;

    // 0x142680e8e: sub rsi, r10
    rsi = t377;

    // 0x142680e91: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6355;

    // 0x142680e9b: add r8, rdi
    r8 = t378;

    // 0x142680ea8: add rdi, r8
    rdi = t379;

    // 0x142680eab: imul rsi, r14
    rsi = v12106;

    // 0x142680eaf: add rdi, rsi
    rdi = t380;

    // 0x142680eba: mov r8, rbx
    r8 = v12046;

    // 0x142680ebd: sub r8, rdx
    r8 = t381;

    // 0x142680eca: lea rdi, [r8 + rsi]
    rdi = t382;

    // 0x142680ed2: sub r8, rdi
    r8 = v12167;

    // 0x142680ed5: add rcx, r8
    rcx = t383;

    // 0x142680ed8: imul rcx, r14
    rcx = v12191;

    // 0x142680edc: sub r8, rcx
    r8 = t384;

    // 0x142680edf: add rsi, r8
    rsi = t385;

    // 0x142680eea: sub r8, rsi
    r8 = v12203;

    // 0x142680eed: mov r10, r8
    r10 = v12223;

    // 0x142680efa: add r8, r10
    r8 = t386;

    // 0x142680efd: imul r8, r13
    r8 = v12235;

    // 0x142680f04: add rax, rdx
    rax = t387;

    // 0x142680f07: add rax, rdi
    rax = v12255;

    // 0x142680f0a: add rax, rcx
    rax = t388;

    // 0x142680f0d: add rax, rsi
    rax = v12271;

    // 0x142680f10: add rax, r8
    rax = t389;

    // 0x142680f13: add rax, qword ptr [rbp - 0x28]
    rax = t390;

    // 0x142680f21: add rcx, rax
    rcx = t391;

    // 0x142680f2b: pop rbp
    rbp = v4942;

    // 0x14040fb67: mov rsp, r12
    rsp = v11772;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11787;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11800;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v4951;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11813;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11826;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11246;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11630;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v4954;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v4960;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v4681;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v4942;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v4687;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11644;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11725;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11966;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12345;

    // 0x14014ff7b: mov rax, rcx
    rax = v12339;

    // 0x14014ff88: mov r10, rsi
    r10 = v12473;

    // 0x14014ff8b: imul r10, r8
    r10 = t392;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12481;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t393;

    // 0x14014ff96: mov rcx, r10
    rcx = v12481;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t394;

    // 0x14014ff9d: shr rbx, cl
    rbx = t395;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12395;

    // 0x14014ffa3: xor rbx, r10
    rbx = t396;

    // 0x14014ffa6: imul rbx, r8
    rbx = t397;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t398;

    // 0x14014ffad: shl rax, 0x30
    rax = t399;

    // 0x14014ffb1: or rax, r9
    rax = t400;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t401;

    // 0x14014ffc9: neg rcx
    rcx = t402;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t403;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t404;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t405;

    // 0x14014fff8: imul rdx, rbx
    rdx = t406;

    // 0x140150003: sub r9, rdx
    r9 = t407;

    // 0x140150006: mov rdx, rax
    rdx = v12537;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t422;
    *(uint8_t*)0x7fff001fee96 = t423;
    *(uint8_t*)0x7fff001fee95 = t424;
    *(uint8_t*)0x7fff001fee94 = t425;
    *(uint8_t*)0x7fff001fee93 = t426;
    *(uint8_t*)0x7fff001fee92 = t427;
    *(uint8_t*)0x7fff001fee91 = t428;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t429;
    *(uint8_t*)0x7fff001feece = t430;
    *(uint8_t*)0x7fff001feecd = t431;
    *(uint8_t*)0x7fff001feecc = t432;
    *(uint8_t*)0x7fff001feecb = t433;
    *(uint8_t*)0x7fff001feeca = t434;
    *(uint8_t*)0x7fff001feec9 = t435;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t436;
    *(uint8_t*)0x7fff001fee26 = t437;
    *(uint8_t*)0x7fff001fee25 = t438;
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint8_t*)0x7fff001fee23 = t440;
    *(uint8_t*)0x7fff001fee22 = t441;
    *(uint8_t*)0x7fff001fee21 = t442;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t443;
    *(uint8_t*)0x7fff001fef2e = t444;
    *(uint8_t*)0x7fff001fef2d = t445;
    *(uint8_t*)0x7fff001fef2c = t446;
    *(uint8_t*)0x7fff001fef2b = t447;
    *(uint8_t*)0x7fff001fef2a = t448;
    *(uint8_t*)0x7fff001fef29 = t449;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t450;
    *(uint8_t*)0x7fff001fef3e = t451;
    *(uint8_t*)0x7fff001fef3d = t452;
    *(uint8_t*)0x7fff001fef3c = t453;
    *(uint8_t*)0x7fff001fef3b = t454;
    *(uint8_t*)0x7fff001fef3a = t455;
    *(uint8_t*)0x7fff001fef39 = t456;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t457;
    *(uint8_t*)0x7fff001fef46 = t458;
    *(uint8_t*)0x7fff001fef45 = t459;
    *(uint8_t*)0x7fff001fef44 = t460;
    *(uint8_t*)0x7fff001fef43 = t461;
    *(uint8_t*)0x7fff001fef42 = t462;
    *(uint8_t*)0x7fff001fef41 = t463;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t464;
    *(uint8_t*)0x7fff001fef66 = t465;
    *(uint8_t*)0x7fff001fef65 = t466;
    *(uint8_t*)0x7fff001fef64 = t467;
    *(uint8_t*)0x7fff001fef63 = t468;
    *(uint8_t*)0x7fff001fef62 = t469;
    *(uint8_t*)0x7fff001fef61 = t470;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t471;
    *(uint8_t*)0x7fff001fef96 = t472;
    *(uint8_t*)0x7fff001fef95 = t473;
    *(uint8_t*)0x7fff001fef94 = t474;
    *(uint8_t*)0x7fff001fef93 = t475;
    *(uint8_t*)0x7fff001fef92 = t476;
    *(uint8_t*)0x7fff001fef91 = t477;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t478;
    *(uint8_t*)0x7fff001fef9e = t479;
    *(uint8_t*)0x7fff001fef9d = t480;
    *(uint8_t*)0x7fff001fef9c = t481;
    *(uint8_t*)0x7fff001fef9b = t482;
    *(uint8_t*)0x7fff001fef9a = t483;
    *(uint8_t*)0x7fff001fef99 = t484;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403c9222: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142474b48: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142474b59: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426662d4: push rbp
    *(uint8_t*)0x7fff001fee37 = t464;
    *(uint8_t*)0x7fff001fee36 = t465;
    *(uint8_t*)0x7fff001fee35 = t466;
    *(uint8_t*)0x7fff001fee34 = t467;
    *(uint8_t*)0x7fff001fee33 = t468;
    *(uint8_t*)0x7fff001fee32 = t469;
    *(uint8_t*)0x7fff001fee31 = t470;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426662e4: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x14266630c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3958e54651370c8;

    // 0x142666353: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x14266635a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2899;

    // 0x142666412: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3031;

    // 0x142666449: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3184;

    // 0x142666491: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdcf288009c5afe21;

    // 0x142666550: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3492;

    // 0x14266655a: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3515;

    // 0x1426665b4: cmp r11, rcx
    *(bytes<0>*)<sym> = t492;

    // 0x1426665e3: movzx ecx, bl
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x1426665e6: and r11d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x142666616: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t496;
    *(uint8_t*)0x7fff001fedfe = t497;
    *(uint8_t*)0x7fff001fedfd = t498;
    *(uint8_t*)0x7fff001fedfc = t499;
    *(uint8_t*)0x7fff001fedfb = t500;
    *(uint8_t*)0x7fff001fedfa = t501;
    *(uint8_t*)0x7fff001fedf9 = t502;
    *(uint64_t*)0x7fff001fedf8 = v3687;

    // 0x142666621: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t503;
    *(uint8_t*)0x7fff001fee06 = t504;
    *(uint8_t*)0x7fff001fee05 = t505;
    *(uint8_t*)0x7fff001fee04 = t506;
    *(uint8_t*)0x7fff001fee03 = t507;
    *(uint8_t*)0x7fff001fee02 = t508;
    *(uint8_t*)0x7fff001fee01 = t509;
    *(uint64_t*)0x7fff001fee00 = v3771;

    // 0x14266667f: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t510;
    *(uint8_t*)0x7fff001fee0e = t511;
    *(uint8_t*)0x7fff001fee0d = t512;
    *(uint8_t*)0x7fff001fee0c = t513;
    *(uint8_t*)0x7fff001fee0b = t514;
    *(uint8_t*)0x7fff001fee0a = t515;
    *(uint8_t*)0x7fff001fee09 = t516;
    *(uint64_t*)0x7fff001fee08 = v3851;

    // 0x1426666aa: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t517;
    *(uint8_t*)0x7fff001fee2e = t518;
    *(uint8_t*)0x7fff001fee2d = t519;
    *(uint8_t*)0x7fff001fee2c = t520;
    *(uint8_t*)0x7fff001fee2b = t521;
    *(uint8_t*)0x7fff001fee2a = t522;
    *(uint8_t*)0x7fff001fee29 = t523;
    *(uint64_t*)0x7fff001fee28 = v3943;

    // 0x1426666b4: mov ecx, esi
    *(bytes<0>*)<sym> = t524;

    // 0x1426666b6: and ecx, r11d
    *(bytes<0>*)<sym> = t525;

    // 0x1426666be: mov edx, esi
    *(bytes<0>*)<sym> = t524;

    // 0x1426666c0: and edx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x1426666c2: add edx, edx
    *(bytes<0>*)<sym> = t527;

    // 0x1426666c4: add eax, esi
    *(bytes<0>*)<sym> = t528;

    // 0x1426666c6: and eax, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x1426666c9: neg edx
    *(bytes<0>*)<sym> = t530;

    // 0x1426666cb: add edx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x1426666cd: add edx, 0x10bfbf
    *(bytes<0>*)<sym> = t532;

    // 0x1426666d3: and edx, r11d
    *(bytes<0>*)<sym> = t533;

    // 0x1426666dd: mov edi, r14d
    *(bytes<0>*)<sym> = t534;

    // 0x1426666e0: and edi, r11d
    *(bytes<0>*)<sym> = t535;

    // 0x1426666e3: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = t536;
    *(uint8_t*)0x7fff001fee26 = t537;
    *(uint8_t*)0x7fff001fee25 = t538;
    *(uint8_t*)0x7fff001fee24 = t539;
    *(uint32_t*)0x7fff001fee24 = v4057;

    // 0x1426666ed: and r9d, 0x27a19c
    *(bytes<0>*)<sym> = t540;

    // 0x1426666f6: cmp edx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x1426666fc: cmp eax, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1426666fe: adc r14d, 0x13d0ce
    *(bytes<0>*)<sym> = t543;

    // 0x142666708: sub eax, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x14266670b: sub eax, edi
    *(bytes<0>*)<sym> = t545;

    // 0x142666717: and r8d, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x14266671a: and r14d, r11d
    *(bytes<0>*)<sym> = t547;

    // 0x142666728: and esi, 0x71fe
    *(bytes<0>*)<sym> = t548;

    // 0x14266672e: or r9d, edi
    *(bytes<0>*)<sym> = t549;

    // 0x142666731: neg r9d
    *(bytes<0>*)<sym> = t550;

    // 0x142666736: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t551;

    // 0x142666740: and ecx, edi
    *(bytes<0>*)<sym> = t552;

    // 0x142666744: cmp r8d, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x142666762: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t554;
    *(uint8_t*)0x7fff001fee16 = t555;
    *(uint8_t*)0x7fff001fee15 = t556;
    *(uint8_t*)0x7fff001fee14 = t557;
    *(uint8_t*)0x7fff001fee13 = t558;
    *(uint8_t*)0x7fff001fee12 = t559;
    *(uint8_t*)0x7fff001fee11 = t560;
    *(uint64_t*)0x7fff001fee10 = v4261;

    // 0x142666772: mov qword ptr [r13 + r9], r10
    *(uint64_t*)0x7fff001ff008 = v4276;

    // 0x142666777: or eax, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x142666779: or eax, esi
    *(bytes<0>*)<sym> = t562;

    // 0x14266677b: cmp r14d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t563;

    // 0x142666783: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t564;
    *(uint8_t*)0x7fff001fee46 = t565;
    *(uint8_t*)0x7fff001fee45 = t566;
    *(uint8_t*)0x7fff001fee44 = t567;
    *(uint8_t*)0x7fff001fee43 = t568;
    *(uint8_t*)0x7fff001fee42 = t569;
    *(uint8_t*)0x7fff001fee41 = t570;
    *(uint64_t*)0x7fff001fee40 = v4315;

    // 0x142666787: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
    *(uint64_t*)0x7fff001fee48 = v3862;

    // 0x14266678c: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t578;
    *(uint8_t*)0x7fff001fee76 = t579;
    *(uint8_t*)0x7fff001fee75 = t580;
    *(uint8_t*)0x7fff001fee74 = t581;
    *(uint8_t*)0x7fff001fee73 = t582;
    *(uint8_t*)0x7fff001fee72 = t583;
    *(uint8_t*)0x7fff001fee71 = t584;
    *(uint64_t*)0x7fff001fee70 = v3919;

    // 0x142666795: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t585;
    *(uint8_t*)0x7fff001feeee = t586;
    *(uint8_t*)0x7fff001feeed = t587;
    *(uint8_t*)0x7fff001feeec = t588;
    *(uint8_t*)0x7fff001feeeb = t589;
    *(uint8_t*)0x7fff001feeea = t590;
    *(uint8_t*)0x7fff001feee9 = t591;
    *(uint64_t*)0x7fff001feee8 = v4350;

    // 0x14266679d: adc r11d, 0
    *(bytes<0>*)<sym> = t592;

    // 0x1426667a1: sub r11d, eax
    *(bytes<0>*)<sym> = t593;

    // 0x1426667b1: add r11d, 0x38ff
    *(bytes<0>*)<sym> = t594;

    // 0x1426667cd: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t595;
    *(uint8_t*)0x7fff001fef2e = t596;
    *(uint8_t*)0x7fff001fef2d = t597;
    *(uint8_t*)0x7fff001fef2c = t598;
    *(uint8_t*)0x7fff001fef2b = t599;
    *(uint8_t*)0x7fff001fef2a = t600;
    *(uint8_t*)0x7fff001fef29 = t601;
    *(uint64_t*)0x7fff001fef28 = v4428;

    // 0x1426667f5: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v4463;

    // 0x14266680b: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t602;
    *(uint8_t*)0x7fff001fefb6 = t603;
    *(uint8_t*)0x7fff001fefb5 = t604;
    *(uint8_t*)0x7fff001fefb4 = t605;
    *(uint8_t*)0x7fff001fefb3 = t606;
    *(uint8_t*)0x7fff001fefb2 = t607;
    *(uint8_t*)0x7fff001fefb1 = t608;
    *(uint64_t*)0x7fff001fefb0 = v4492;

    // 0x14266681d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v4511;

    // 0x142666833: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v4526;

    // 0x1401ce974: push r15
    *(uint8_t*)0x7fff001feff7 = t609;
    *(uint8_t*)0x7fff001feff6 = t610;
    *(uint8_t*)0x7fff001feff5 = t611;
    *(uint8_t*)0x7fff001feff4 = t612;
    *(uint8_t*)0x7fff001feff3 = t613;
    *(uint8_t*)0x7fff001feff2 = t614;
    *(uint8_t*)0x7fff001feff1 = t615;
    *(uint64_t*)0x7fff001feff0 = v4679;

    // 0x1401ce976: push r14
    *(uint8_t*)0x7fff001fefef = t616;
    *(uint8_t*)0x7fff001fefee = t617;
    *(uint8_t*)0x7fff001fefed = t618;
    *(uint8_t*)0x7fff001fefec = t619;
    *(uint8_t*)0x7fff001fefeb = t620;
    *(uint8_t*)0x7fff001fefea = t621;
    *(uint8_t*)0x7fff001fefe9 = t622;
    *(uint64_t*)0x7fff001fefe8 = v4655;

    // 0x1401ce978: push r13
    *(uint8_t*)0x7fff001fefe7 = t623;
    *(uint8_t*)0x7fff001fefe6 = t624;
    *(uint8_t*)0x7fff001fefe5 = t625;
    *(uint8_t*)0x7fff001fefe4 = t626;
    *(uint8_t*)0x7fff001fefe3 = t627;
    *(uint8_t*)0x7fff001fefe2 = t628;
    *(uint8_t*)0x7fff001fefe1 = t629;
    *(uint64_t*)0x7fff001fefe0 = v4677;

    // 0x1401ce97a: push r12
    *(uint64_t*)0x7fff001fefd8 = v4653;

    // 0x1401ce97c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t630;
    *(uint8_t*)0x7fff001fefd6 = t631;
    *(uint8_t*)0x7fff001fefd5 = t632;
    *(uint8_t*)0x7fff001fefd4 = t633;
    *(uint8_t*)0x7fff001fefd3 = t634;
    *(uint8_t*)0x7fff001fefd2 = t635;
    *(uint8_t*)0x7fff001fefd1 = t636;
    *(uint64_t*)0x7fff001fefd0 = v4663;

    // 0x1401ce97d: push rdi
    *(uint8_t*)0x7fff001fefcf = t637;
    *(uint8_t*)0x7fff001fefce = t638;
    *(uint8_t*)0x7fff001fefcd = t639;
    *(uint8_t*)0x7fff001fefcc = t640;
    *(uint8_t*)0x7fff001fefcb = t641;
    *(uint8_t*)0x7fff001fefca = t642;
    *(uint8_t*)0x7fff001fefc9 = t643;
    *(uint64_t*)0x7fff001fefc8 = v4695;

    // 0x1401ce97e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t644;
    *(uint8_t*)0x7fff001fefc6 = t645;
    *(uint8_t*)0x7fff001fefc5 = t646;
    *(uint8_t*)0x7fff001fefc4 = t647;
    *(uint8_t*)0x7fff001fefc3 = t648;
    *(uint8_t*)0x7fff001fefc2 = t649;
    *(uint8_t*)0x7fff001fefc1 = t650;
    *(uint64_t*)0x7fff001fefc0 = v4685;

    // 0x1401ce97f: push rbx
    *(uint8_t*)0x7fff001fefbf = t651;
    *(uint8_t*)0x7fff001fefbe = t652;
    *(uint8_t*)0x7fff001fefbd = t653;
    *(uint8_t*)0x7fff001fefbc = t654;
    *(uint8_t*)0x7fff001fefbb = t655;
    *(uint8_t*)0x7fff001fefba = t656;
    *(uint8_t*)0x7fff001fefb9 = t657;
    *(uint64_t*)0x7fff001fefb8 = v4693;

    // 0x1401ce9e6: cmp dword ptr [rcx + r14], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v4887;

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
    *(uint64_t*)0x7fff001fee70 = v4833;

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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v4951;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t658;
    *(uint8_t*)0x7fff001fee96 = t659;
    *(uint8_t*)0x7fff001fee95 = t660;
    *(uint8_t*)0x7fff001fee94 = t661;
    *(uint8_t*)0x7fff001fee93 = t662;
    *(uint8_t*)0x7fff001fee92 = t663;
    *(uint8_t*)0x7fff001fee91 = t664;
    *(uint64_t*)0x7fff001fee90 = v4957;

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
    *(uint8_t*)0x7fff001feecf = t665;
    *(uint8_t*)0x7fff001feece = t666;
    *(uint8_t*)0x7fff001feecd = t667;
    *(uint8_t*)0x7fff001feecc = t668;
    *(uint8_t*)0x7fff001feecb = t669;
    *(uint8_t*)0x7fff001feeca = t670;
    *(uint8_t*)0x7fff001feec9 = t671;
    *(uint64_t*)0x7fff001feec8 = v4948;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v4873;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v5172;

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
    *(uint64_t*)0x7fff001fee30 = v5186;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v5220;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5233;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t672;
    *(uint8_t*)0x7fff001fee26 = t673;
    *(uint8_t*)0x7fff001fee25 = t674;
    *(uint8_t*)0x7fff001fee24 = t675;
    *(uint8_t*)0x7fff001fee23 = t676;
    *(uint8_t*)0x7fff001fee22 = t677;
    *(uint8_t*)0x7fff001fee21 = t678;
    *(uint64_t*)0x7fff001fee20 = v4939;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v5295;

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
    *(uint8_t*)0x7fff001fef2f = t679;
    *(uint8_t*)0x7fff001fef2e = t680;
    *(uint8_t*)0x7fff001fef2d = t681;
    *(uint8_t*)0x7fff001fef2c = t682;
    *(uint8_t*)0x7fff001fef2b = t683;
    *(uint8_t*)0x7fff001fef2a = t684;
    *(uint8_t*)0x7fff001fef29 = t685;
    *(uint64_t*)0x7fff001fef28 = v4859;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v5311;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t686;
    *(uint8_t*)0x7fff001fef3e = t687;
    *(uint8_t*)0x7fff001fef3d = t688;
    *(uint8_t*)0x7fff001fef3c = t689;
    *(uint8_t*)0x7fff001fef3b = t690;
    *(uint8_t*)0x7fff001fef3a = t691;
    *(uint8_t*)0x7fff001fef39 = t692;
    *(uint64_t*)0x7fff001fef38 = v4954;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t693;
    *(uint8_t*)0x7fff001fef46 = t694;
    *(uint8_t*)0x7fff001fef45 = t695;
    *(uint8_t*)0x7fff001fef44 = t696;
    *(uint8_t*)0x7fff001fef43 = t697;
    *(uint8_t*)0x7fff001fef42 = t698;
    *(uint8_t*)0x7fff001fef41 = t699;
    *(uint64_t*)0x7fff001fef40 = v4960;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v4681;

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
    *(uint8_t*)0x7fff001fef67 = t700;
    *(uint8_t*)0x7fff001fef66 = t701;
    *(uint8_t*)0x7fff001fef65 = t702;
    *(uint8_t*)0x7fff001fef64 = t703;
    *(uint8_t*)0x7fff001fef63 = t704;
    *(uint8_t*)0x7fff001fef62 = t705;
    *(uint8_t*)0x7fff001fef61 = t706;
    *(uint64_t*)0x7fff001fef60 = v4942;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v4687;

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
    *(uint8_t*)0x7fff001fef97 = t707;
    *(uint8_t*)0x7fff001fef96 = t708;
    *(uint8_t*)0x7fff001fef95 = t709;
    *(uint8_t*)0x7fff001fef94 = t710;
    *(uint8_t*)0x7fff001fef93 = t711;
    *(uint8_t*)0x7fff001fef92 = t712;
    *(uint8_t*)0x7fff001fef91 = t713;
    *(uint64_t*)0x7fff001fef90 = v5308;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t714;
    *(uint8_t*)0x7fff001fef9e = t715;
    *(uint8_t*)0x7fff001fef9d = t716;
    *(uint8_t*)0x7fff001fef9c = t717;
    *(uint8_t*)0x7fff001fef9b = t718;
    *(uint8_t*)0x7fff001fef9a = t719;
    *(uint8_t*)0x7fff001fef99 = t720;
    *(uint64_t*)0x7fff001fef98 = v4945;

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
    *(uint8_t*)0x7fff001fefb7 = t721;
    *(uint8_t*)0x7fff001fefb6 = t722;
    *(uint8_t*)0x7fff001fefb5 = t723;
    *(uint8_t*)0x7fff001fefb4 = t724;
    *(uint8_t*)0x7fff001fefb3 = t725;
    *(uint8_t*)0x7fff001fefb2 = t726;
    *(uint8_t*)0x7fff001fefb1 = t727;
    *(uint64_t*)0x7fff001fefb0 = v4831;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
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

    // 0x1403e72ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v5582;

    // 0x141e5e9c8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v5615;

    // 0x141e5e9d9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5636;

    // 0x14267fabc: push rbp
    *(uint8_t*)0x7fff001fee37 = t700;
    *(uint8_t*)0x7fff001fee36 = t701;
    *(uint8_t*)0x7fff001fee35 = t702;
    *(uint8_t*)0x7fff001fee34 = t703;
    *(uint8_t*)0x7fff001fee33 = t704;
    *(uint8_t*)0x7fff001fee32 = t705;
    *(uint8_t*)0x7fff001fee31 = t706;
    *(uint64_t*)0x7fff001fee30 = v4942;

    // 0x14267fadc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xc9;
    *(uint8_t*)0x7fff001fedfe = 0x83;
    *(uint8_t*)0x7fff001fedfd = 0xfc;
    *(uint8_t*)0x7fff001fedfc = 0xdf;
    *(uint8_t*)0x7fff001fedfb = 0xfe;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb3;
    *(uint64_t*)0x7fff001fedf8 = v5701;

    // 0x14267faf7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x167c4dfca864cc49;

    // 0x14267fafa: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14267fb0a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x167c4dfca864cc4a;

    // 0x14267fb10: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5754;

    // 0x14267fb20: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa1c4768228d1eb32;

    // 0x14267fb27: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5784;

    // 0x14267fb35: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa1c4768228d1eb31;

    // 0x14267fb4a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v5699;

    // 0x14267fbd6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5994;

    // 0x14267fc23: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v5697;

    // 0x14267fc9a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe3122792d76868e3;

    // 0x14267fca2: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6249;

    // 0x14267fcab: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t728;
    *(uint8_t*)0x7fff001fed8e = t729;
    *(uint8_t*)0x7fff001fed8d = t730;
    *(uint8_t*)0x7fff001fed8c = t731;
    *(uint8_t*)0x7fff001fed8b = t732;
    *(uint8_t*)0x7fff001fed8a = t733;
    *(uint8_t*)0x7fff001fed89 = t734;
    *(uint64_t*)0x7fff001fed88 = v6262;

    // 0x14267fcba: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t735;
    *(uint8_t*)0x7fff001fed86 = t736;
    *(uint8_t*)0x7fff001fed85 = t737;
    *(uint8_t*)0x7fff001fed84 = t738;
    *(uint8_t*)0x7fff001fed83 = t739;
    *(uint8_t*)0x7fff001fed82 = t740;
    *(uint8_t*)0x7fff001fed81 = t741;
    *(uint64_t*)0x7fff001fed80 = v6275;

    // 0x14267fcd1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t742;
    *(uint8_t*)0x7fff001fed7e = t743;
    *(uint8_t*)0x7fff001fed7d = t744;
    *(uint8_t*)0x7fff001fed7c = t745;
    *(uint8_t*)0x7fff001fed7b = t746;
    *(uint8_t*)0x7fff001fed7a = t747;
    *(uint8_t*)0x7fff001fed79 = t748;
    *(uint64_t*)0x7fff001fed78 = v6290;

    // 0x14267fce0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6303;

    // 0x14267fcef: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t749;
    *(uint8_t*)0x7fff001fed96 = t750;
    *(uint8_t*)0x7fff001fed95 = t751;
    *(uint8_t*)0x7fff001fed94 = t752;
    *(uint8_t*)0x7fff001fed93 = t753;
    *(uint8_t*)0x7fff001fed92 = t754;
    *(uint8_t*)0x7fff001fed91 = t755;
    *(uint64_t*)0x7fff001fed90 = v6316;

    // 0x14267fcfe: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t756;
    *(uint8_t*)0x7fff001fed46 = t757;
    *(uint8_t*)0x7fff001fed45 = t758;
    *(uint8_t*)0x7fff001fed44 = t759;
    *(uint8_t*)0x7fff001fed43 = t760;
    *(uint8_t*)0x7fff001fed42 = t761;
    *(uint8_t*)0x7fff001fed41 = t762;
    *(uint64_t*)0x7fff001fed40 = v6329;

    // 0x14267fd0d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t763;
    *(uint8_t*)0x7fff001fedde = t764;
    *(uint8_t*)0x7fff001feddd = t765;
    *(uint8_t*)0x7fff001feddc = t766;
    *(uint8_t*)0x7fff001feddb = t767;
    *(uint8_t*)0x7fff001fedda = t768;
    *(uint8_t*)0x7fff001fedd9 = t769;
    *(uint64_t*)0x7fff001fedd8 = v6342;

    // 0x14267fd15: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6355;

    // 0x14267fd26: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001fed67 = t728;
    *(uint8_t*)0x7fff001fed66 = t729;
    *(uint8_t*)0x7fff001fed65 = t730;
    *(uint8_t*)0x7fff001fed64 = t731;
    *(uint8_t*)0x7fff001fed63 = t732;
    *(uint8_t*)0x7fff001fed62 = t733;
    *(uint8_t*)0x7fff001fed61 = t734;
    *(uint64_t*)0x7fff001fed60 = v6262;

    // 0x14267fd6d: mov qword ptr [rsi + rcx], r14
    *(uint8_t*)0x7fff001fed67 = t735;
    *(uint8_t*)0x7fff001fed66 = t736;
    *(uint8_t*)0x7fff001fed65 = t737;
    *(uint8_t*)0x7fff001fed64 = t738;
    *(uint8_t*)0x7fff001fed63 = t739;
    *(uint8_t*)0x7fff001fed62 = t740;
    *(uint8_t*)0x7fff001fed61 = t741;
    *(uint64_t*)0x7fff001fed60 = v6275;

    // 0x14267fda5: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001fed67 = t756;
    *(uint8_t*)0x7fff001fed66 = t757;
    *(uint8_t*)0x7fff001fed65 = t758;
    *(uint8_t*)0x7fff001fed64 = t759;
    *(uint8_t*)0x7fff001fed63 = t760;
    *(uint8_t*)0x7fff001fed62 = t761;
    *(uint8_t*)0x7fff001fed61 = t762;
    *(uint64_t*)0x7fff001fed60 = v6329;

    // 0x14267fddd: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001fed67 = t749;
    *(uint8_t*)0x7fff001fed66 = t750;
    *(uint8_t*)0x7fff001fed65 = t751;
    *(uint8_t*)0x7fff001fed64 = t752;
    *(uint8_t*)0x7fff001fed63 = t753;
    *(uint8_t*)0x7fff001fed62 = t754;
    *(uint8_t*)0x7fff001fed61 = t755;
    *(uint64_t*)0x7fff001fed60 = v6316;

    // 0x14267fe0e: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x5c;
    *(uint8_t*)0x7fff001fed3e = 0xda;
    *(uint8_t*)0x7fff001fed3d = 0xfb;
    *(uint8_t*)0x7fff001fed3c = 0xef;
    *(uint8_t*)0x7fff001fed3b = 0x49;
    *(uint8_t*)0x7fff001fed3a = 0xfc;
    *(uint8_t*)0x7fff001fed39 = 0xe6;
    *(uint64_t*)0x7fff001fed38 = v6612;

    // 0x14267fe36: mov qword ptr [rsi + r8], rdx
    *(uint64_t*)0x7fff001fed60 = v6644;

    // 0x14267fe45: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6676;

    // 0x14267fe7d: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v6288;

    // 0x14267fe9e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6772;

    // 0x14267ff24: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t770;
    *(uint8_t*)0x7fff001fedae = t771;
    *(uint8_t*)0x7fff001fedad = t772;
    *(uint8_t*)0x7fff001fedac = t773;
    *(uint8_t*)0x7fff001fedab = t774;
    *(uint8_t*)0x7fff001fedaa = t775;
    *(uint8_t*)0x7fff001feda9 = t776;
    *(uint64_t*)0x7fff001feda8 = v6924;

    // 0x14267ff5a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t777;
    *(uint8_t*)0x7fff001fedee = t778;
    *(uint8_t*)0x7fff001feded = t779;
    *(uint8_t*)0x7fff001fedec = t780;
    *(uint8_t*)0x7fff001fedeb = t781;
    *(uint8_t*)0x7fff001fedea = t782;
    *(uint8_t*)0x7fff001fede9 = t783;
    *(uint64_t*)0x7fff001fede8 = v6911;

    // 0x14267ff6b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t784;
    *(uint8_t*)0x7fff001feda6 = t785;
    *(uint8_t*)0x7fff001feda5 = t786;
    *(uint8_t*)0x7fff001feda4 = t787;
    *(uint8_t*)0x7fff001feda3 = t788;
    *(uint8_t*)0x7fff001feda2 = t789;
    *(uint8_t*)0x7fff001feda1 = t790;
    *(uint64_t*)0x7fff001feda0 = v7015;

    // 0x14267ff72: add qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x56;
    *(uint8_t*)0x7fff001fed6e = 0x7f;
    *(uint8_t*)0x7fff001fed6d = 0xd0;
    *(uint8_t*)0x7fff001fed6c = 0x19;
    *(uint8_t*)0x7fff001fed6b = 0xc1;
    *(uint8_t*)0x7fff001fed6a = 0xc6;
    *(uint8_t*)0x7fff001fed69 = 0x1;
    *(uint64_t*)0x7fff001fed68 = v6355;

    // 0x14267ff89: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7054;

    // 0x14267ffc9: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001fed67 = 0x5c;
    *(uint8_t*)0x7fff001fed66 = 0xda;
    *(uint8_t*)0x7fff001fed65 = 0xfb;
    *(uint8_t*)0x7fff001fed64 = 0xef;
    *(uint8_t*)0x7fff001fed63 = 0x49;
    *(uint8_t*)0x7fff001fed62 = 0xfc;
    *(uint8_t*)0x7fff001fed61 = 0xe6;
    *(uint64_t*)0x7fff001fed60 = v7131;

    // 0x14267ffe4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t791;
    *(uint8_t*)0x7fff001fecf6 = t792;
    *(uint8_t*)0x7fff001fecf5 = t793;
    *(uint8_t*)0x7fff001fecf4 = t794;
    *(uint8_t*)0x7fff001fecf3 = t795;
    *(uint8_t*)0x7fff001fecf2 = t796;
    *(uint8_t*)0x7fff001fecf1 = t797;
    *(uint64_t*)0x7fff001fecf0 = v7164;

    // 0x14267fff3: and ecx, esi
    *(bytes<0>*)<sym> = t798;

    // 0x14267fff5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t799;
    *(uint8_t*)0x7fff001fee26 = t800;
    *(uint8_t*)0x7fff001fee25 = t801;
    *(uint8_t*)0x7fff001fee24 = t802;
    *(uint8_t*)0x7fff001fee23 = t803;
    *(uint8_t*)0x7fff001fee22 = t804;
    *(uint8_t*)0x7fff001fee21 = t805;
    *(uint64_t*)0x7fff001fee20 = v7187;

    // 0x142680043: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v5578;

    // 0x1426800b5: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v7266;

    // 0x1426800e5: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v7387;

    // 0x14268014f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426801f6: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v7605;

    // 0x14268021c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t806;
    *(uint8_t*)0x7fff001fee1e = t807;
    *(uint8_t*)0x7fff001fee1d = t808;
    *(uint8_t*)0x7fff001fee1c = t809;
    *(uint8_t*)0x7fff001fee1b = t810;
    *(uint8_t*)0x7fff001fee1a = t811;
    *(uint8_t*)0x7fff001fee19 = t812;
    *(uint64_t*)0x7fff001fee18 = v7842;

    // 0x142680231: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t813;
    *(uint8_t*)0x7fff001fece6 = t814;
    *(uint8_t*)0x7fff001fece5 = t815;
    *(uint8_t*)0x7fff001fece4 = t816;
    *(uint8_t*)0x7fff001fece3 = t817;
    *(uint8_t*)0x7fff001fece2 = t818;
    *(uint8_t*)0x7fff001fece1 = t819;
    *(uint64_t*)0x7fff001fece0 = v7879;

    // 0x14268023b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t820;
    *(uint8_t*)0x7fff001fee06 = t821;
    *(uint8_t*)0x7fff001fee05 = t822;
    *(uint8_t*)0x7fff001fee04 = t823;
    *(uint8_t*)0x7fff001fee03 = t824;
    *(uint8_t*)0x7fff001fee02 = t825;
    *(uint8_t*)0x7fff001fee01 = t826;
    *(uint64_t*)0x7fff001fee00 = v7898;

    // 0x1426802b1: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x14;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v8019;

    // 0x1426802c6: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t827;
    *(uint8_t*)0x7fff001fecde = t828;
    *(uint8_t*)0x7fff001fecdd = t829;
    *(uint8_t*)0x7fff001fecdc = t830;
    *(uint8_t*)0x7fff001fecdb = t831;
    *(uint8_t*)0x7fff001fecda = t832;
    *(uint8_t*)0x7fff001fecd9 = t833;
    *(uint64_t*)0x7fff001fecd8 = v8049;

    // 0x1426802d2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8071;

    // 0x142680407: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t834;
    *(uint8_t*)0x7fff001fee06 = t835;
    *(uint8_t*)0x7fff001fee05 = t836;
    *(uint8_t*)0x7fff001fee04 = t837;
    *(uint8_t*)0x7fff001fee03 = t838;
    *(uint8_t*)0x7fff001fee02 = t839;
    *(uint8_t*)0x7fff001fee01 = t840;
    *(uint64_t*)0x7fff001fee00 = v8408;

    // 0x142680413: and r11d, r15d
    *(bytes<0>*)<sym> = t841;

    // 0x142680416: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t842;
    *(uint8_t*)0x7fff001fee26 = t843;
    *(uint8_t*)0x7fff001fee25 = t844;
    *(uint8_t*)0x7fff001fee24 = t845;
    *(uint8_t*)0x7fff001fee23 = t846;
    *(uint8_t*)0x7fff001fee22 = t847;
    *(uint8_t*)0x7fff001fee21 = t848;
    *(uint64_t*)0x7fff001fee20 = v8428;

    // 0x14268041e: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t849;
    *(uint8_t*)0x7fff001fedce = t850;
    *(uint8_t*)0x7fff001fedcd = t851;
    *(uint8_t*)0x7fff001fedcc = t852;
    *(uint8_t*)0x7fff001fedcb = t853;
    *(uint8_t*)0x7fff001fedca = t854;
    *(uint8_t*)0x7fff001fedc9 = t855;
    *(uint64_t*)0x7fff001fedc8 = v8446;

    // 0x14268042d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8470;

    // 0x14268044a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8491;

    // 0x14268052e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x9d;
    *(uint8_t*)0x7fff001fecfe = 0x6b;
    *(uint8_t*)0x7fff001fecfd = 0xc5;
    *(uint8_t*)0x7fff001fecfc = 0x8e;
    *(uint8_t*)0x7fff001fecfb = 0x5a;
    *(uint8_t*)0x7fff001fecfa = 0x4c;
    *(uint8_t*)0x7fff001fecf9 = 0xba;
    *(uint64_t*)0x7fff001fecf8 = v8766;

    // 0x14268054c: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x2a;
    *(uint8_t*)0x7fff001fed06 = 0x22;
    *(uint8_t*)0x7fff001fed05 = 0xbc;
    *(uint8_t*)0x7fff001fed04 = 0x83;
    *(uint8_t*)0x7fff001fed03 = 0x75;
    *(uint8_t*)0x7fff001fed02 = 0xf5;
    *(uint8_t*)0x7fff001fed01 = 0x7a;
    *(uint64_t*)0x7fff001fed00 = v8804;

    // 0x14268055c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x26;

    // 0x14268056b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8848;

    // 0x14268058d: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8483;

    // 0x1426805c8: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x73;
    *(uint8_t*)0x7fff001fed0e = 0x5e;
    *(uint8_t*)0x7fff001fed0d = 0x25;
    *(uint8_t*)0x7fff001fed0c = 0x47;
    *(uint8_t*)0x7fff001fed0b = 0xea;
    *(uint8_t*)0x7fff001fed0a = 0x69;
    *(uint8_t*)0x7fff001fed09 = 0x7c;
    *(uint64_t*)0x7fff001fed08 = v8963;

    // 0x14268065c: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9025;

    // 0x1426806a5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t856;
    *(uint8_t*)0x7fff001fee0e = t857;
    *(uint8_t*)0x7fff001fee0d = t858;
    *(uint8_t*)0x7fff001fee0c = t859;
    *(uint8_t*)0x7fff001fee0b = t860;
    *(uint8_t*)0x7fff001fee0a = t861;
    *(uint8_t*)0x7fff001fee09 = t862;
    *(uint64_t*)0x7fff001fee08 = v9262;

    // 0x1426806b7: or eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t863;

    // 0x1426806be: and edi, eax
    *(bytes<0>*)<sym> = t864;

    // 0x142680712: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t865;
    *(uint8_t*)0x7fff001fedbe = t866;
    *(uint8_t*)0x7fff001fedbd = t867;
    *(uint8_t*)0x7fff001fedbc = t868;
    *(uint8_t*)0x7fff001fedbb = t869;
    *(uint8_t*)0x7fff001fedba = t870;
    *(uint8_t*)0x7fff001fedb9 = t871;
    *(uint64_t*)0x7fff001fedb8 = v9437;

    // 0x14268075f: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x3ff3f0;

    // 0x142680765: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xffaca70c;

    // 0x1426807a4: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x6ffddb;

    // 0x1426807b0: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xff8e8338;

    // 0x1426807d5: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x88;
    *(uint8_t*)0x7fff001fedc6 = 0x9a;
    *(uint8_t*)0x7fff001fedc5 = 0xbb;
    *(uint8_t*)0x7fff001fedc4 = 0x6d;
    *(uint8_t*)0x7fff001fedc3 = 0x12;
    *(uint8_t*)0x7fff001fedc2 = 0xdd;
    *(uint8_t*)0x7fff001fedc1 = 0xa9;
    *(uint64_t*)0x7fff001fedc0 = v9770;

    // 0x1426807ee: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t872;
    *(uint8_t*)0x7fff001fed96 = t873;
    *(uint8_t*)0x7fff001fed95 = t874;
    *(uint8_t*)0x7fff001fed94 = t875;
    *(uint8_t*)0x7fff001fed93 = t876;
    *(uint8_t*)0x7fff001fed92 = t877;
    *(uint8_t*)0x7fff001fed91 = t878;
    *(uint64_t*)0x7fff001fed90 = v9804;

    // 0x142680805: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t879;
    *(uint8_t*)0x7fff001fedf6 = t880;
    *(uint8_t*)0x7fff001fedf5 = t881;
    *(uint8_t*)0x7fff001fedf4 = t882;
    *(uint8_t*)0x7fff001fedf3 = t883;
    *(uint8_t*)0x7fff001fedf2 = t884;
    *(uint8_t*)0x7fff001fedf1 = t885;
    *(uint64_t*)0x7fff001fedf0 = v9845;

    // 0x142680819: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t886;
    *(uint8_t*)0x7fff001fed2e = t887;
    *(uint8_t*)0x7fff001fed2d = t888;
    *(uint8_t*)0x7fff001fed2c = t889;
    *(uint8_t*)0x7fff001fed2b = t890;
    *(uint8_t*)0x7fff001fed2a = t891;
    *(uint8_t*)0x7fff001fed29 = t892;
    *(uint64_t*)0x7fff001fed28 = v9381;

    // 0x142680826: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9126;

    // 0x14268085d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t893;
    *(uint8_t*)0x7fff001fedce = t894;
    *(uint8_t*)0x7fff001fedcd = t895;
    *(uint8_t*)0x7fff001fedcc = t896;
    *(uint8_t*)0x7fff001fedcb = t897;
    *(uint8_t*)0x7fff001fedca = t898;
    *(uint8_t*)0x7fff001fedc9 = t899;
    *(uint64_t*)0x7fff001fedc8 = v9896;

    // 0x142680864: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t900;
    *(uint8_t*)0x7fff001fed8e = t901;
    *(uint8_t*)0x7fff001fed8d = t902;
    *(uint8_t*)0x7fff001fed8c = t903;
    *(uint8_t*)0x7fff001fed8b = t904;
    *(uint8_t*)0x7fff001fed8a = t905;
    *(uint8_t*)0x7fff001fed89 = t906;
    *(uint64_t*)0x7fff001fed88 = v9968;

    // 0x1426808a1: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t907;
    *(uint8_t*)0x7fff001fedb6 = t908;
    *(uint8_t*)0x7fff001fedb5 = t909;
    *(uint8_t*)0x7fff001fedb4 = t910;
    *(uint8_t*)0x7fff001fedb3 = t911;
    *(uint8_t*)0x7fff001fedb2 = t912;
    *(uint8_t*)0x7fff001fedb1 = t913;
    *(uint64_t*)0x7fff001fedb0 = v10049;

    // 0x1426808d0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t914;
    *(uint8_t*)0x7fff001fed86 = t915;
    *(uint8_t*)0x7fff001fed85 = t916;
    *(uint8_t*)0x7fff001fed84 = t917;
    *(uint8_t*)0x7fff001fed83 = t918;
    *(uint8_t*)0x7fff001fed82 = t919;
    *(uint8_t*)0x7fff001fed81 = t920;
    *(uint64_t*)0x7fff001fed80 = v10100;

    // 0x1426808d7: mov esi, edi
    *(bytes<0>*)<sym> = t921;

    // 0x1426808d9: and esi, r12d
    *(bytes<0>*)<sym> = t922;

    // 0x1426808e0: lea eax, [rdi + rcx]
    *(bytes<0>*)<sym> = t923;

    // 0x1426808e3: and eax, r12d
    *(bytes<0>*)<sym> = t924;

    // 0x1426808f3: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xfe;
    *(uint64_t*)0x7fff001fed18 = v10147;

    // 0x142680901: mov edx, r8d
    *(bytes<0>*)<sym> = t925;

    // 0x142680904: and edx, r12d
    *(bytes<0>*)<sym> = t926;

    // 0x142680909: cmp esi, eax
    *(bytes<0>*)<sym> = t927;

    // 0x14268090e: lea esi, [rcx + r9]
    *(bytes<0>*)<sym> = t928;

    // 0x142680912: add r8d, esi
    *(bytes<0>*)<sym> = t929;

    // 0x14268091f: and ebx, r12d
    *(bytes<0>*)<sym> = t930;

    // 0x142680929: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10242;

    // 0x142680934: add edi, r8d
    *(bytes<0>*)<sym> = t931;

    // 0x14268093a: cmp edx, ebx
    *(bytes<0>*)<sym> = t932;

    // 0x142680942: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t933;

    // 0x14268094b: and edx, ecx
    *(bytes<0>*)<sym> = t934;

    // 0x14268094d: or edx, r8d
    *(bytes<0>*)<sym> = t935;

    // 0x142680950: add edx, edi
    *(bytes<0>*)<sym> = t936;

    // 0x1426809a7: movzx edx, bl
    *(bytes<0>*)<sym> = t937;
    *(bytes<0>*)<sym> = t938;

    // 0x1426809aa: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t939;
    *(uint8_t*)0x7fff001fede6 = t940;
    *(uint8_t*)0x7fff001fede5 = t941;
    *(uint8_t*)0x7fff001fede4 = t942;
    *(uint8_t*)0x7fff001fede3 = t943;
    *(uint8_t*)0x7fff001fede2 = t944;
    *(uint8_t*)0x7fff001fede1 = t945;
    *(uint64_t*)0x7fff001fede0 = v10404;

    // 0x1426809d9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10490;

    // 0x1426809e7: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t946;
    *(uint8_t*)0x7fff001feda6 = t947;
    *(uint8_t*)0x7fff001feda5 = t948;
    *(uint8_t*)0x7fff001feda4 = t949;
    *(uint8_t*)0x7fff001feda3 = t950;
    *(uint8_t*)0x7fff001feda2 = t951;
    *(uint8_t*)0x7fff001feda1 = t952;
    *(uint64_t*)0x7fff001feda0 = v10512;

    // 0x142680a0e: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142680a1b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x142680a58: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142680a61: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142680a6f: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x142680a98: or eax, ecx
    *(bytes<0>*)<sym> = t953;

    // 0x142680a9a: lea r15d, [r11 + rcx]
    *(bytes<0>*)<sym> = t953;

    // 0x142680ab2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t954;
    *(uint8_t*)0x7fff001fed7e = t955;
    *(uint8_t*)0x7fff001fed7d = t956;
    *(uint8_t*)0x7fff001fed7c = t957;
    *(uint8_t*)0x7fff001fed7b = t958;
    *(uint8_t*)0x7fff001fed7a = t959;
    *(uint8_t*)0x7fff001fed79 = t960;
    *(uint64_t*)0x7fff001fed78 = v10830;

    // 0x142680ac3: and esi, edx
    *(bytes<0>*)<sym> = t961;

    // 0x142680adc: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t962;

    // 0x142680ae0: or edi, eax
    *(bytes<0>*)<sym> = t962;

    // 0x142680ae5: cmp ebx, esi
    *(bytes<0>*)<sym> = t963;

    // 0x142680aee: cmp r15d, esi
    *(bytes<0>*)<sym> = t963;

    // 0x142680af5: add r8d, r10d
    *(bytes<0>*)<sym> = t964;

    // 0x142680afb: and esi, edx
    *(bytes<0>*)<sym> = t965;

    // 0x142680afd: sub r8d, edi
    *(bytes<0>*)<sym> = t966;

    // 0x142680b00: sub r8d, r13d
    *(bytes<0>*)<sym> = t967;

    // 0x142680b03: and edx, r8d
    *(bytes<0>*)<sym> = t968;

    // 0x142680b1b: or ebx, r8d
    *(bytes<0>*)<sym> = t969;

    // 0x142680b20: cmp r9d, esi
    *(bytes<0>*)<sym> = t970;

    // 0x142680b26: add eax, r10d
    *(bytes<0>*)<sym> = t971;

    // 0x142680b2c: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t972;

    // 0x142680b35: and r9d, r10d
    *(bytes<0>*)<sym> = t973;

    // 0x142680b38: or r9d, ecx
    *(bytes<0>*)<sym> = t974;

    // 0x142680b3d: cmp edx, esi
    *(bytes<0>*)<sym> = t975;

    // 0x142680b42: add edi, r13d
    *(bytes<0>*)<sym> = t976;

    // 0x142680b45: neg edi
    *(bytes<0>*)<sym> = t977;

    // 0x142680b49: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t978;

    // 0x142680b52: and ecx, r13d
    *(bytes<0>*)<sym> = t979;

    // 0x142680b55: or ecx, eax
    *(bytes<0>*)<sym> = t980;

    // 0x142680b57: add ecx, ebx
    *(bytes<0>*)<sym> = t981;

    // 0x142680b59: add r11d, r8d
    *(bytes<0>*)<sym> = t969;

    // 0x142680b5c: add r11d, r9d
    *(bytes<0>*)<sym> = t982;

    // 0x142680b5f: sub r11d, ecx
    *(bytes<0>*)<sym> = t983;

    // 0x142680bcb: mov edx, r14d
    *(bytes<0>*)<sym> = t984;

    // 0x142680bd3: and edx, ecx
    *(bytes<0>*)<sym> = t985;

    // 0x142680bd9: lea r9d, [r14 + rax]
    *(bytes<0>*)<sym> = t986;

    // 0x142680bdd: and r9d, ecx
    *(bytes<0>*)<sym> = t987;

    // 0x142680be7: mov ebx, r8d
    *(bytes<0>*)<sym> = t988;

    // 0x142680bea: and ebx, ecx
    *(bytes<0>*)<sym> = t989;

    // 0x142680bf4: cmp edx, r9d
    *(bytes<0>*)<sym> = t990;

    // 0x142680c01: add eax, ecx
    *(bytes<0>*)<sym> = t991;

    // 0x142680c03: add r8d, eax
    *(bytes<0>*)<sym> = t992;

    // 0x142680c06: and r11d, r8d
    *(bytes<0>*)<sym> = t993;

    // 0x142680c14: add r14d, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t994;

    // 0x142680c1d: cmp ebx, r11d
    *(bytes<0>*)<sym> = t995;

    // 0x142680c35: mov qword ptr [r11 + r8], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11435;

    // 0x142680c3c: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t996;

    // 0x142680c45: and r8d, ecx
    *(bytes<0>*)<sym> = t997;

    // 0x142680c48: or r8d, edx
    *(bytes<0>*)<sym> = t998;

    // 0x142680c4b: add r8d, r14d
    *(bytes<0>*)<sym> = t999;

    // 0x142680d55: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t1000;
    *(uint8_t*)0x7fff001fee46 = t1001;
    *(uint8_t*)0x7fff001fee45 = t1002;
    *(uint8_t*)0x7fff001fee44 = t1003;
    *(uint8_t*)0x7fff001fee43 = t1004;
    *(uint8_t*)0x7fff001fee42 = t1005;
    *(uint8_t*)0x7fff001fee41 = t1006;
    *(uint64_t*)0x7fff001fee40 = v11774;

    // 0x142680d5d: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t1007;
    *(uint8_t*)0x7fff001fee4e = t1008;
    *(uint8_t*)0x7fff001fee4d = t1009;
    *(uint8_t*)0x7fff001fee4c = t1010;
    *(uint8_t*)0x7fff001fee4b = t1011;
    *(uint8_t*)0x7fff001fee4a = t1012;
    *(uint8_t*)0x7fff001fee49 = t1013;
    *(uint64_t*)0x7fff001fee48 = v11787;

    // 0x142680d66: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1014;
    *(uint8_t*)0x7fff001fee76 = t1015;
    *(uint8_t*)0x7fff001fee75 = t1016;
    *(uint8_t*)0x7fff001fee74 = t1017;
    *(uint8_t*)0x7fff001fee73 = t1018;
    *(uint8_t*)0x7fff001fee72 = t1019;
    *(uint8_t*)0x7fff001fee71 = t1020;
    *(uint64_t*)0x7fff001fee70 = v11800;

    // 0x142680d72: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t1021;
    *(uint8_t*)0x7fff001fee96 = t1022;
    *(uint8_t*)0x7fff001fee95 = t1023;
    *(uint8_t*)0x7fff001fee94 = t1024;
    *(uint8_t*)0x7fff001fee93 = t1025;
    *(uint8_t*)0x7fff001fee92 = t1026;
    *(uint8_t*)0x7fff001fee91 = t1027;
    *(uint64_t*)0x7fff001fee90 = v11813;

    // 0x142680d7e: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t1028;
    *(uint8_t*)0x7fff001feece = t1029;
    *(uint8_t*)0x7fff001feecd = t1030;
    *(uint8_t*)0x7fff001feecc = t1031;
    *(uint8_t*)0x7fff001feecb = t1032;
    *(uint8_t*)0x7fff001feeca = t1033;
    *(uint8_t*)0x7fff001feec9 = t1034;
    *(uint64_t*)0x7fff001feec8 = v11826;

    // 0x142680d8d: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t1035;
    *(uint8_t*)0x7fff001feeee = t1036;
    *(uint8_t*)0x7fff001feeed = t1037;
    *(uint8_t*)0x7fff001feeec = t1038;
    *(uint8_t*)0x7fff001feeeb = t1039;
    *(uint8_t*)0x7fff001feeea = t1040;
    *(uint8_t*)0x7fff001feee9 = t1041;
    *(uint64_t*)0x7fff001feee8 = v11839;

    // 0x142680d95: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t1042;
    *(uint8_t*)0x7fff001fef2e = t1043;
    *(uint8_t*)0x7fff001fef2d = t1044;
    *(uint8_t*)0x7fff001fef2c = t1045;
    *(uint8_t*)0x7fff001fef2b = t1046;
    *(uint8_t*)0x7fff001fef2a = t1047;
    *(uint8_t*)0x7fff001fef29 = t1048;
    *(uint64_t*)0x7fff001fef28 = v11246;

    // 0x142680d9d: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1049;
    *(uint8_t*)0x7fff001fef36 = t1050;
    *(uint8_t*)0x7fff001fef35 = t1051;
    *(uint8_t*)0x7fff001fef34 = t1052;
    *(uint8_t*)0x7fff001fef33 = t1053;
    *(uint8_t*)0x7fff001fef32 = t1054;
    *(uint8_t*)0x7fff001fef31 = t1055;
    *(uint64_t*)0x7fff001fef30 = v11630;

    // 0x142680da5: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t1056;
    *(uint8_t*)0x7fff001fef96 = t1057;
    *(uint8_t*)0x7fff001fef95 = t1058;
    *(uint8_t*)0x7fff001fef94 = t1059;
    *(uint8_t*)0x7fff001fef93 = t1060;
    *(uint8_t*)0x7fff001fef92 = t1061;
    *(uint8_t*)0x7fff001fef91 = t1062;
    *(uint64_t*)0x7fff001fef90 = v11644;

    // 0x142680dad: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1063;
    *(uint8_t*)0x7fff001fef9e = t1064;
    *(uint8_t*)0x7fff001fef9d = t1065;
    *(uint8_t*)0x7fff001fef9c = t1066;
    *(uint8_t*)0x7fff001fef9b = t1067;
    *(uint8_t*)0x7fff001fef9a = t1068;
    *(uint8_t*)0x7fff001fef99 = t1069;
    *(uint64_t*)0x7fff001fef98 = v11725;

    // 0x142680dd8: and edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t1070;

    // 0x142680de2: and esi, edx
    *(bytes<0>*)<sym> = t1071;

    // 0x142680de9: and ecx, esi
    *(bytes<0>*)<sym> = t1072;

    // 0x142680deb: or ecx, r13d
    *(bytes<0>*)<sym> = t1073;

    // 0x142680df5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1074;
    *(uint8_t*)0x7fff001fefb6 = t1075;
    *(uint8_t*)0x7fff001fefb5 = t1076;
    *(uint8_t*)0x7fff001fefb4 = t1077;
    *(uint8_t*)0x7fff001fefb3 = t1078;
    *(uint8_t*)0x7fff001fefb2 = t1079;
    *(uint8_t*)0x7fff001fefb1 = t1080;
    *(uint64_t*)0x7fff001fefb0 = v11966;

    // 0x142680e79: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t1081;
    *(uint8_t*)0x7fff001fefde = t1082;
    *(uint8_t*)0x7fff001fefdd = t1083;
    *(uint8_t*)0x7fff001fefdc = t1084;
    *(uint8_t*)0x7fff001fefdb = t1085;
    *(uint8_t*)0x7fff001fefda = t1086;
    *(uint8_t*)0x7fff001fefd9 = t1087;
    *(uint64_t*)0x7fff001fefd8 = v12077;

    // 0x142680eb2: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t1088;
    *(uint8_t*)0x7fff001fefe6 = t1089;
    *(uint8_t*)0x7fff001fefe5 = t1090;
    *(uint8_t*)0x7fff001fefe4 = t1091;
    *(uint8_t*)0x7fff001fefe3 = t1092;
    *(uint8_t*)0x7fff001fefe2 = t1093;
    *(uint8_t*)0x7fff001fefe1 = t1094;
    *(uint64_t*)0x7fff001fefe0 = v12146;

    // 0x14040fb6a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x14040fb6f;

    // 0x14040fb77: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x14040fb7b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1095;
    *(uint8_t*)0x7fff001feff6 = t1096;
    *(uint8_t*)0x7fff001feff5 = t1097;
    *(uint8_t*)0x7fff001feff4 = t1098;
    *(uint8_t*)0x7fff001feff3 = t1099;
    *(uint8_t*)0x7fff001feff2 = t1100;
    *(uint8_t*)0x7fff001feff1 = t1101;
    *(uint64_t*)0x7fff001feff0 = v12351;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1102;
    *(uint8_t*)0x7fff001fefee = t1103;
    *(uint8_t*)0x7fff001fefed = t1104;
    *(uint8_t*)0x7fff001fefec = t1105;
    *(uint8_t*)0x7fff001fefeb = t1106;
    *(uint8_t*)0x7fff001fefea = t1107;
    *(uint8_t*)0x7fff001fefe9 = t1108;
    *(uint64_t*)0x7fff001fefe8 = v12359;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1109;
    *(uint8_t*)0x7fff001fefe6 = t1110;
    *(uint8_t*)0x7fff001fefe5 = t1111;
    *(uint8_t*)0x7fff001fefe4 = t1112;
    *(uint8_t*)0x7fff001fefe3 = t1113;
    *(uint8_t*)0x7fff001fefe2 = t1114;
    *(uint8_t*)0x7fff001fefe1 = t1115;
    *(uint64_t*)0x7fff001fefe0 = v12391;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1116;
    *(uint8_t*)0x7fff001fefde = t1117;
    *(uint8_t*)0x7fff001fefdd = t1118;
    *(uint8_t*)0x7fff001fefdc = t1119;
    *(uint8_t*)0x7fff001fefdb = t1120;
    *(uint8_t*)0x7fff001fefda = t1121;
    *(uint8_t*)0x7fff001fefd9 = t1122;
    *(uint64_t*)0x7fff001fefd8 = v12389;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;
```
