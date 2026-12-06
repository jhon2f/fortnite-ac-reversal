# Devirtualized pseudocode — chain bdll_1803c8cf6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c8cf6` |
| seed | `0x31a90b872a98e9ed` |
| insns_emulated | `1875` |
| expected_insns | `950` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1660 |
| raw mem_writes | 2349 |
| stmts after lifting | 4009 |
| constant-only writes before fold | 1990 |
| constant-only writes after fold  | 1990 |
| byte-stores coalesced | 229 |
| stmts killed by DCE | 1465 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x58f8ec6543d8c481
   rdx = 0xe546fbcb0805d6f0
   r12 = 0x600000000400
   r13 = 0x9f3eabf27bc8d1ed
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2852 - v2818)
    t2 = (v2877 + v2856)
    t3 = (v2877 + v2908)
    t4 = (v2923 - v2818)
    t5 = (v2824 + v2818)
    t6 = (v3499 - v3051)
    t7 = (v3477 + v3512)
    t8 = (v3577 - v3584)
    t9 = (v3594 + v3586)
   t10 = (v3756 + v3765)
   t11 = (v3767 - v3736)
   t12 = (v3783 + v3775)
   t13 = (v4072 + v3765)
   t14 = (v4092 - v4030)
   t15 = (v4108 + v4100)
   t16 = (v4259 ^ v4257)
   t17 = (v4261 * v4257)
   t18 = (v4272 >> 0x3c)
   t19 = (v4281 >> 0x20)
   t20 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t21 = (v4299 ^ v4297)
   t22 = (v4301 * v4297)
   t23 = (v4312 >> 0x3c)
   t24 = (v4321 >> 0x20)
   t25 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t26 = (v4290 ^ v4268)
   t27 = (v4337 * v4257)
   t28 = (v4330 ^ v4308)
   t29 = (v4348 * v4297)
   t30 = (v4344 ^ v4355)
   t31 = (v4366 + v4359)
   t32 = (v4378 ^ v4376)
   t33 = (v4380 * v4376)
   t34 = (v4391 >> 0x3c)
   t35 = (v4400 >> 0x20)
   t36 = (v4402 >> (zext<64>(extract<7:0>(v4393)) & 0x3f))
   t37 = (v4409 ^ v4387)
   t38 = (v4416 * v4376)
   t39 = (v4423 ^ v4355)
   t40 = (v4434 ^ v4427)
   t41 = (v4445 ^ v4443)
   t42 = (v4447 * v4443)
   t43 = (v4458 >> 0x3c)
   t44 = (v4467 >> 0x20)
   t45 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t46 = (v4476 ^ v4454)
   t47 = (v4483 * v4443)
   t48 = (v4490 ^ v4355)
   t49 = (v4501 ^ v4494)
   t50 = (v4209 - v4510)
   t51 = (v4503 | v4436)
   t52 = concat(0x0, ((v4573 == 1) ? 0x1 : 0x0))
   t53 = (v4579 ^ v4577)
   t54 = (v4581 * v4577)
   t55 = (v4592 >> 0x3c)
   t56 = (v4601 >> 0x20)
   t57 = (v4603 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
   t58 = (v4610 ^ v4588)
   t59 = (v4617 * v4577)
   t60 = (v4624 ^ v4355)
   t61 = concat(0x0, ((v4643 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4649)
   t63 = (v4368 * v4657)
   t64 = (v4883 - v4857)
   t65 = (v5061 - v5068)
   t66 = (v5084 + v5076)
   t67 = (v5304 - v5138)
   t68 = (v5506 - v5138)
   t69 = (v5524 + v5516)
   t70 = (v5746 - v5738)
   t71 = (v5975 - v5138)
   t72 = (v6014 + v6006)
   t73 = (v5738 + v2792)
   t74 = (v6040 + v6032)
   t75 = (v6083 * v6085)
   t76 = (v6134 * v6085)
   t77 = (v6140 + v6136)
   t78 = (v6194 - v6091)
   t79 = (v6075 - v6219)
   t80 = (v6246 ^ v3079)
   t81 = (v6274 - v3736)
   t82 = (v6284 + v6276)
   t83 = (v6305 + v3248)
   t84 = (v6334 + v6326)
   t85 = (v6367 + v6359)
   t86 = (v6400 + v6392)
   t87 = (v6435 + v6427)
   t88 = (v6470 + v6462)
   t89 = (v6480 - v6261)
   t90 = (v6490 * v6085)
   t91 = (v6498 * v6085)
   t92 = (v6504 * v6085)
   t93 = (v6514 * v6085)
   t94 = (v6548 * v6085)
   t95 = -(v6638)
   t96 = (v6741 - v6743)
   t97 = (v6745 - v6494)
   t98 = (v6494 + v6743)
   t99 = (v6739 - v6767)
  t100 = (v6492 - v6767)
  t101 = (v6791 - v6743)
  t102 = (v6801 * v6793)
  t103 = (v6793 - v6767)
  t104 = (v6775 + v6838)
  t105 = (v6856 - v6743)
  t106 = (v6864 + v6872)
  t107 = (v6980 - v6500)
  t108 = (v6996 + v6988)
  t109 = (v7021 - v7019)
  t110 = (v7023 + v7008)
  t111 = (v7031 - v6970)
  t112 = (v7047 + v7039)
  t113 = (v7057 - v7019)
  t114 = (v7067 - v7019)
  t115 = (v6500 + v3812)
  t116 = (v7170 + v6506)
  t117 = (v6959 - v7172)
  t118 = (v7188 + v7180)
  t119 = (v7210 - v7202)
  t120 = (v7236 - v7226)
  t121 = (v7008 - v7172)
  t122 = (v7281 + v7273)
  t123 = (v7291 - v6506)
  t124 = (v6506 + v3428)
  t125 = -(v7220)
  t126 = (v7433 - v7431)
  t127 = (v6731 + v7435)
  t128 = (v7435 + v6838)
  t129 = (v7463 + v7471)
  t130 = (v7532 + v6254)
  t131 = (v6563 * v4051)
  t132 = (v7557 - v7553)
  t133 = (v7553 + v4131)
  t134 = (v6550 + v3010)
  t135 = (v7683 + v7675)
  t136 = (v7685 + v6054)
  t137 = (v7847 * v7845)
  t138 = (v7853 >> 0x20)
  t139 = (v7862 >> 0x3c)
  t140 = (v7855 >> (zext<64>(extract<7:0>(v7864)) & 0x3f))
  t141 = (v7871 ^ v7849)
  t142 = (v7878 * v7845)
  t143 = (v7885 ^ v7843)
  t144 = (v7896 * v7889)
  t145 = (v7902 ^ v7898)
  t146 = zext<?>(v7972)
  t147 = (v9109 ^ v9107)
  t148 = (v9111 * v9107)
  t149 = (v9122 >> 0x3c)
  t150 = (v9131 >> 0x20)
  t151 = (v9133 >> (zext<64>(extract<7:0>(v9124)) & 0x3f))
  t152 = (v9149 ^ v9147)
  t153 = (v9151 * v9147)
  t154 = (v9162 >> 0x3c)
  t155 = (v9171 >> 0x20)
  t156 = (v9173 >> (zext<64>(extract<7:0>(v9164)) & 0x3f))
  t157 = (v9140 ^ v9118)
  t158 = (v9187 * v9107)
  t159 = (v9180 ^ v9158)
  t160 = (v9198 * v9147)
  t161 = (v9205 ^ v9194)
  t162 = (v9216 + v9209)
  t163 = (v9228 ^ v9226)
  t164 = (v9230 * v9226)
  t165 = (v9241 >> 0x3c)
  t166 = (v9250 >> 0x20)
  t167 = (v9252 >> (zext<64>(extract<7:0>(v9243)) & 0x3f))
  t168 = (v9259 ^ v9237)
  t169 = (v9266 * v9226)
  t170 = (v9273 ^ v9194)
  t171 = (v9284 ^ v9277)
  t172 = (v9295 ^ v9293)
  t173 = (v9297 * v9293)
  t174 = (v9308 >> 0x3c)
  t175 = (v9317 >> 0x20)
  t176 = (v9319 >> (zext<64>(extract<7:0>(v9310)) & 0x3f))
  t177 = (v9326 ^ v9304)
  t178 = (v9333 * v9293)
  t179 = (v9340 ^ v9194)
  t180 = (v9351 ^ v9344)
  t181 = (v9353 | v9286)
  t182 = concat(0x0, ((v9372 == 1) ? 0x1 : 0x0))
  t183 = (v9378 ^ v9376)
  t184 = (v9380 * v9376)
  t185 = (v9391 >> 0x3c)
  t186 = (v9400 >> 0x20)
  t187 = (v9402 >> (zext<64>(extract<7:0>(v9393)) & 0x3f))
  t188 = (v9409 ^ v9387)
  t189 = (v9416 * v9376)
  t190 = (v9423 ^ v9194)
  t191 = concat(0x0, ((v9442 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v9448)
  t193 = (v9469 ^ v9467)
  t194 = (v9471 * v9467)
  t195 = (v9482 >> 0x3c)
  t196 = (v9491 >> 0x20)
  t197 = (v9493 >> (zext<64>(extract<7:0>(v9484)) & 0x3f))
  t198 = (v9509 ^ v9507)
  t199 = (v9511 * v9507)
  t200 = (v9522 >> 0x3c)
  t201 = (v9531 >> 0x20)
  t202 = (v9533 >> (zext<64>(extract<7:0>(v9524)) & 0x3f))
  t203 = (v9500 ^ v9478)
  t204 = (v9547 * v9467)
  t205 = (v9540 ^ v9518)
  t206 = (v9558 * v9507)
  t207 = (v9218 * v9449)
  t208 = (v9593 - v9569)
  t209 = (v9554 ^ v9565)
  t210 = (v9614 ^ v9607)
  t211 = concat(0x0, ((v9628 == 0) ? 0x1 : 0x0))
  t212 = (v9645 ^ v9643)
  t213 = (v9647 * v9643)
  t214 = (v9658 >> 0x3c)
  t215 = (v9667 >> 0x20)
  t216 = (v9669 >> (zext<64>(extract<7:0>(v9660)) & 0x3f))
  t217 = (v9676 ^ v9654)
  t218 = (v9683 * v9643)
  t219 = (v9690 ^ v9565)
  t220 = (v9701 ^ v9694)
  t221 = concat(0x0, ((v9715 == 0) ? 0x1 : 0x0))
  t222 = (v9710 | v9623)
  t223 = concat(0x1c576b9b3b4944, ((v9735 == 1) ? 0x1 : 0x0))
  t224 = (v9741 ^ v9739)
  t225 = (v9743 * v9739)
  t226 = (v9754 >> 0x3c)
  t227 = (v9763 >> 0x20)
  t228 = (v9765 >> (zext<64>(extract<7:0>(v9756)) & 0x3f))
  t229 = (v9772 ^ v9750)
  t230 = (v9922 * v9739)
  t231 = concat(0x0, (0x1 & ((v9735 == 1) ? 0x1 : 0x0)))
  t232 = (v9929 ^ v9565)
  t233 = concat(0x0, ((v9969 == 0) ? 0x1 : 0x0))
  t234 = concat(0x0, ((v9969 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v9989)
  t236 = (v9994 ^ v9992)
  t237 = (v9996 * v9992)
  t238 = (v10007 >> 0x3c)
  t239 = (v10016 >> 0x20)
  t240 = (v10018 >> (zext<64>(extract<7:0>(v10009)) & 0x3f))
  t241 = zext<?>(v10032)
  t242 = (v10025 ^ v10003)
  t243 = (v10051 * v9992)
  t244 = (v10058 ^ v9565)
  t245 = (v9603 + v9569)
  t246 = (v10088 - v10080)
  t247 = (v10098 + v10090)
  t248 = (v10100 * v10033)
  t249 = (v10108 + v10080)
  t250 = (v10122 ^ v10120)
  t251 = (v10124 * v10120)
  t252 = (v10135 >> 0x3c)
  t253 = (v10144 >> 0x20)
  t254 = (v10146 >> (zext<64>(extract<7:0>(v10137)) & 0x3f))
  t255 = (v10153 ^ v10131)
  t256 = (v10169 ^ v10167)
  t257 = (v10173 * v10167)
  t258 = (v10184 >> 0x3c)
  t259 = (v10193 >> 0x20)
  t260 = (v10195 >> (zext<64>(extract<7:0>(v10186)) & 0x3f))
  t261 = (v10160 * v10120)
  t262 = (v10202 ^ v10180)
  t263 = (v10213 * v10167)
  t264 = (v10220 ^ v10209)
  t265 = (v10233 ^ v10231)
  t266 = (v10235 * v10231)
  t267 = (v10246 >> 0x3c)
  t268 = (v10255 >> 0x20)
  t269 = (v10257 >> (zext<64>(extract<7:0>(v10248)) & 0x3f))
  t270 = (v10271 ^ v10224)
  t271 = (v10264 ^ v10242)
  t272 = (v10280 * v10231)
  t273 = (v10287 ^ v10209)
  t274 = (v10298 ^ v10291)
  t275 = (v10331 - v10112)
  t276 = (v10300 | v10273)
  t277 = concat(0x0, ((v10363 == 1) ? 0x1 : 0x0))
  t278 = concat(0x0, (((v10363 == 1) ? 0x1 : 0x0) & 0x1))
  t279 = (v10376 ^ v10374)
  t280 = (v10378 * v10374)
  t281 = (v10389 >> 0x3c)
  t282 = (v10398 >> 0x20)
  t283 = (v10400 >> (zext<64>(extract<7:0>(v10391)) & 0x3f))
  t284 = (v10407 ^ v10385)
  t285 = (v10414 * v10374)
  t286 = (v10421 ^ v10209)
  t287 = concat(0x0, ((v10447 == 1) ? 0x1 : 0x0))
  t288 = (v10455 ^ v10453)
  t289 = (v10457 * v10453)
  t290 = (v10468 >> 0x3c)
  t291 = (v10477 >> 0x20)
  t292 = (v10479 >> (zext<64>(extract<7:0>(v10470)) & 0x3f))
  t293 = zext<?>(v10494)
  t294 = zext<?>(v10497)
  t295 = (v10486 ^ v10464)
  t296 = (v10516 * v10453)
  t297 = (v10523 ^ v10209)
  t298 = (v10545 - v10112)
  t299 = (v10547 - v10354)
  t300 = (v10171 ^ v10563)
  t301 = (v10567 * v10563)
  t302 = (v10578 >> 0x3c)
  t303 = (v10587 >> 0x20)
  t304 = (v10589 >> (zext<64>(extract<7:0>(v10580)) & 0x3f))
  t305 = (v10603 + v10555)
  t306 = (v10596 ^ v10574)
  t307 = (v10613 * v10563)
  t308 = (v10626 ^ v10624)
  t309 = (v10628 * v10624)
  t310 = (v10639 >> 0x3c)
  t311 = (v10648 >> 0x20)
  t312 = (v10650 >> (zext<64>(extract<7:0>(v10641)) & 0x3f))
  t313 = (v10657 ^ v10635)
  t314 = (v10664 * v10624)
  t315 = (v10620 ^ v10671)
  t316 = (v10682 ^ v10675)
  t317 = (v10693 ^ v10691)
  t318 = (v10695 * v10691)
  t319 = (v10706 >> 0x3c)
  t320 = (v10715 >> 0x20)
  t321 = (v10717 >> (zext<64>(extract<7:0>(v10708)) & 0x3f))
  t322 = (v10724 ^ v10702)
  t323 = (v10731 * v10691)
  t324 = (v10738 ^ v10671)
  t325 = (v10749 ^ v10742)
  t326 = (v10605 * v10498)
  t327 = (v10354 + v10758)
  t328 = (v10773 + v10112)
  t329 = (v10783 - v10775)
  t330 = (v10751 | v10684)
  t331 = concat(extract<63:8>(v10684), ((v10815 == 1) ? 0x1 : 0x0))
  t332 = (v10821 ^ v10819)
  t333 = (v10823 * v10819)
  t334 = (v10834 >> 0x3c)
  t335 = (v10843 >> 0x20)
  t336 = (v10845 >> (zext<64>(extract<7:0>(v10836)) & 0x3f))
  t337 = concat(extract<63:8>(v10684), (((v10815 == 1) ? 0x1 : 0x0) & 0x1))
  t338 = (v10852 ^ v10830)
  t339 = (v10866 * v10819)
  t340 = (v10873 ^ v10671)
  t341 = concat(0x0, ((v10892 == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v10916)
  t343 = zext<?>(v10919)
  t344 = (v10931 ^ v10929)
  t345 = (v10935 * v10929)
  t346 = (v10946 >> 0x3c)
  t347 = (v10955 >> 0x20)
  t348 = (v10957 >> (zext<64>(extract<7:0>(v10948)) & 0x3f))
  t349 = (v10964 ^ v10942)
  t350 = (v10971 * v10929)
  t351 = (v10978 ^ v10671)
  t352 = (v10989 - v10112)
  t353 = (v10991 - v10354)
  t354 = (v10999 - v10758)
  t355 = (v11007 - v10806)
  t356 = (v11023 + v11015)
  t357 = (v10775 + v9790)
  t358 = (v11033 + v10806)
  t359 = (v11049 + v11041)
  t360 = (v11025 * v10927)
  t361 = (v11051 + v11059)
  t362 = concat(0x0, (((v9628 == 0) ? 0x1 : 0x0) | ((v9969 == 0) ? 0x1 : 0x0)))
  t363 = (v11110 | v11103)
  t364 = (v11130 | v11121)
  t365 = concat(0x0, (((v9715 == 0) ? 0x1 : 0x0) | (((v9628 == 0) ? 0x1 : 0x0) | ((v9969 == 0) ? 0x1 : 0x0))))
  t366 = concat(0x0, ((((v9715 == 0) ? 0x1 : 0x0) | (((v9628 == 0) ? 0x1 : 0x0) | ((v9969 == 0) ? 0x1 : 0x0))) & 0xee))
  t367 = (v10933 - v11224)
  t368 = (v11236 | v11238)
  t369 = (v11258 * v9449)
  t370 = (v11264 + v11260)
  t371 = (v11260 - v11276)
  t372 = (v11299 + v11291)
  t373 = (v11301 * v11309)
  t374 = (v11291 - v11311)
  t375 = (v11334 + v11326)
  t376 = (v11359 | v11234)
  t377 = (v11366 | v11063)
  t378 = zext<?>(v11381)
  t379 = (v11382 | v11373)
  t380 = (v11384 * v11226)
  t381 = (v11391 + v11224)
  t382 = (v11439 - v11441)
  t383 = (v11443 + v11154)
  t384 = (v11467 - v11441)
  t385 = (v11471 - v11461)
  t386 = (v11487 + v11479)
  t387 = (v11489 * v11309)
  t388 = (v11497 + v11461)
  t389 = (v11441 + v11501)
  t390 = -(v11501)
  t391 = (v11517 * v11373)
  t392 = (v11525 + v11509)
  t393 = (v11610 * v11309)
  t394 = (v11618 + v11578)
  t395 = (v11598 + v11622)
  t396 = -(v11622)
  t397 = (v11638 * v11373)
  t398 = (v11646 + v11630)
  t399 = (v11558 - v11669)
  t400 = (v11687 - v11669)
  t401 = (v11691 - v11681)
  t402 = (v11707 + v11699)
  t403 = (v11709 * v11309)
  t404 = (v11717 + v11681)
  t405 = (v11669 + v11721)
  t406 = -(v11721)
  t407 = (v11737 * v11373)
  t408 = (v11745 + v11729)
  t409 = (v11768 * v11770)
  t410 = (v11770 - v11776)
  t411 = (v11776 + v11786)
  t412 = (v11772 - v11790)
  t413 = (v11798 * v11309)
  t414 = (v11786 + v11806)
  t415 = -(v11812)
  t416 = (v11820 * v11240)
  t417 = (v11836 + v10527)
  t418 = (v11844 * v11852)
  t419 = (v10982 + v11834)
  t420 = (v11858 - v11854)
  t421 = (v11874 + v11866)
  t422 = (v11326 - v11344)
  t423 = (v11884 + v11892)
  t424 = (v11894 * v11852)
  t425 = (v11884 - v11896)
  t426 = (v11908 + v11900)
  t427 = (v11900 - v11920)
  t428 = (v11924 + v11892)
  t429 = (v11876 * v11940)
  t430 = (v11932 * v11940)
  t431 = (v11940 | v11918)
  t432 = (v11957 - v11790)
  t433 = (v11790 + v11806)
  t434 = (v11959 - v11806)
  t435 = (v11967 + v11828)
  t436 = (v11975 - v11828)
  t437 = (v11991 * v11950)
  t438 = (v11999 + v11983)
  t439 = (v11431 - v12022)
  t440 = (v12024 + v11154)
  t441 = (v12046 - v12022)
  t442 = (v12050 - v12040)
  t443 = (v12066 + v12058)
  t444 = (v12068 * v11810)
  t445 = (v12076 + v12040)
  t446 = (v12022 + v12080)
  t447 = -(v12080)
  t448 = (v12096 * v11373)
  t449 = (v12104 + v12088)
  t450 = (v12127 | v11373)
  t451 = (v12136 * v12129)
  t452 = (v12142 + v12138)
  t453 = (v12144 * v8860)
  t454 = (v12167 + v11854)
  t455 = (v12169 + v11942)
  t456 = (v12224 + v10062)
  t457 = (v12251 * v9449)
  t458 = (v12253 + v8729)
  t459 = (v12257 + v11276)
  t460 = (v12265 + v11311)
  t461 = (v12273 + v11344)
  t462 = (v12281 + v11896)
  t463 = (v12289 + v11920)
  t464 = (v12297 + v11946)
  t465 = (v12313 + v12305)
  t466 = (v12315 + v11076)
  t467 = (v12479 * v12477)
  t468 = (v12485 >> 0x20)
  t469 = (v12494 >> 0x3c)
  t470 = (v12487 >> (zext<64>(extract<7:0>(v12496)) & 0x3f))
  t471 = (v12503 ^ v12481)
  t472 = (v12510 * v12477)
  t473 = (v12517 ^ v12475)
  t474 = (v12528 * v12521)
  t475 = (v12534 ^ v12530)
  t476 = (v12521 * v12551)
  t477 = (v12557 ^ v12553)
  t478 = (v12576 * v12473)
  t479 = extract<127:64>((zext<?>(v12576) * zext<?>(v12473)))
  t480 = extract<63:0>(bvudiv(concat(v12579, v12578), zext<?>(v12365)))
  t481 = extract<63:0>(bvurem(concat(v12579, v12578), zext<?>(v12365)))
  t482 = extract<63:56>(v2059)
  t483 = extract<55:48>(v2059)
  t484 = extract<47:40>(v2059)
  t485 = extract<39:32>(v2059)
  t486 = extract<31:24>(v2059)
  t487 = extract<23:16>(v2059)
  t488 = extract<15:8>(v2059)
  t489 = extract<63:56>(v2050)
  t490 = extract<55:48>(v2050)
  t491 = extract<47:40>(v2050)
  t492 = extract<39:32>(v2050)
  t493 = extract<31:24>(v2050)
  t494 = extract<23:16>(v2050)
  t495 = extract<15:8>(v2050)
  t496 = extract<63:56>(v2056)
  t497 = extract<55:48>(v2056)
  t498 = extract<47:40>(v2056)
  t499 = extract<39:32>(v2056)
  t500 = extract<31:24>(v2056)
  t501 = extract<23:16>(v2056)
  t502 = extract<15:8>(v2056)
  t503 = extract<63:56>(v2048)
  t504 = extract<55:48>(v2048)
  t505 = extract<47:40>(v2048)
  t506 = extract<39:32>(v2048)
  t507 = extract<31:24>(v2048)
  t508 = extract<23:16>(v2048)
  t509 = extract<15:8>(v2048)
  t510 = extract<63:56>(v2049)
  t511 = extract<55:48>(v2049)
  t512 = extract<47:40>(v2049)
  t513 = extract<39:32>(v2049)
  t514 = extract<31:24>(v2049)
  t515 = extract<23:16>(v2049)
  t516 = extract<15:8>(v2049)
  t517 = extract<63:56>(v2055)
  t518 = extract<55:48>(v2055)
  t519 = extract<47:40>(v2055)
  t520 = extract<39:32>(v2055)
  t521 = extract<31:24>(v2055)
  t522 = extract<23:16>(v2055)
  t523 = extract<15:8>(v2055)
  t524 = extract<63:56>(v2054)
  t525 = extract<55:48>(v2054)
  t526 = extract<47:40>(v2054)
  t527 = extract<39:32>(v2054)
  t528 = extract<31:24>(v2054)
  t529 = extract<23:16>(v2054)
  t530 = extract<15:8>(v2054)
  t531 = extract<63:56>(v2051)
  t532 = extract<55:48>(v2051)
  t533 = extract<47:40>(v2051)
  t534 = extract<39:32>(v2051)
  t535 = extract<31:24>(v2051)
  t536 = extract<23:16>(v2051)
  t537 = extract<15:8>(v2051)
  t538 = extract<63:56>(v2247)
  t539 = extract<55:48>(v2247)
  t540 = extract<47:40>(v2247)
  t541 = extract<39:32>(v2247)
  t542 = extract<31:24>(v2247)
  t543 = extract<23:16>(v2247)
  t544 = extract<15:8>(v2247)
  t545 = extract<63:56>(v2058)
  t546 = extract<55:48>(v2058)
  t547 = extract<47:40>(v2058)
  t548 = extract<39:32>(v2058)
  t549 = extract<31:24>(v2058)
  t550 = extract<23:16>(v2058)
  t551 = extract<15:8>(v2058)
  t552 = extract<63:56>(v2053)
  t553 = extract<55:48>(v2053)
  t554 = extract<47:40>(v2053)
  t555 = extract<39:32>(v2053)
  t556 = extract<31:24>(v2053)
  t557 = extract<23:16>(v2053)
  t558 = extract<15:8>(v2053)
  t559 = extract<63:56>(v2057)
  t560 = extract<55:48>(v2057)
  t561 = extract<47:40>(v2057)
  t562 = extract<39:32>(v2057)
  t563 = extract<31:24>(v2057)
  t564 = extract<23:16>(v2057)
  t565 = extract<15:8>(v2057)
  t566 = extract<63:56>(v2805)
  t567 = extract<55:48>(v2805)
  t568 = extract<47:40>(v2805)
  t569 = extract<39:32>(v2805)
  t570 = extract<31:24>(v2805)
  t571 = extract<23:16>(v2805)
  t572 = extract<15:8>(v2805)
  t573 = extract<63:56>(v2856)
  t574 = extract<55:48>(v2856)
  t575 = extract<47:40>(v2856)
  t576 = extract<39:32>(v2856)
  t577 = extract<31:24>(v2856)
  t578 = extract<23:16>(v2856)
  t579 = extract<15:8>(v2856)
  t580 = extract<63:56>(v2908)
  t581 = extract<55:48>(v2908)
  t582 = extract<47:40>(v2908)
  t583 = extract<39:32>(v2908)
  t584 = extract<31:24>(v2908)
  t585 = extract<23:16>(v2908)
  t586 = extract<15:8>(v2908)
  t587 = extract<63:56>(v2818)
  t588 = extract<55:48>(v2818)
  t589 = extract<47:40>(v2818)
  t590 = extract<39:32>(v2818)
  t591 = extract<31:24>(v2818)
  t592 = extract<23:16>(v2818)
  t593 = extract<15:8>(v2818)
  t594 = extract<63:56>(v2985)
  t595 = extract<55:48>(v2985)
  t596 = extract<47:40>(v2985)
  t597 = extract<39:32>(v2985)
  t598 = extract<31:24>(v2985)
  t599 = extract<23:16>(v2985)
  t600 = extract<15:8>(v2985)
  t601 = extract<63:56>(v3012)
  t602 = extract<55:48>(v3012)
  t603 = extract<47:40>(v3012)
  t604 = extract<39:32>(v3012)
  t605 = extract<31:24>(v3012)
  t606 = extract<23:16>(v3012)
  t607 = extract<15:8>(v3012)
  t608 = extract<63:56>(v3025)
  t609 = extract<55:48>(v3025)
  t610 = extract<47:40>(v3025)
  t611 = extract<39:32>(v3025)
  t612 = extract<31:24>(v3025)
  t613 = extract<23:16>(v3025)
  t614 = extract<15:8>(v3025)
  t615 = extract<63:56>(v3038)
  t616 = extract<55:48>(v3038)
  t617 = extract<47:40>(v3038)
  t618 = extract<39:32>(v3038)
  t619 = extract<31:24>(v3038)
  t620 = extract<23:16>(v3038)
  t621 = extract<15:8>(v3038)
  t622 = extract<63:56>(v3053)
  t623 = extract<55:48>(v3053)
  t624 = extract<47:40>(v3053)
  t625 = extract<39:32>(v3053)
  t626 = extract<31:24>(v3053)
  t627 = extract<23:16>(v3053)
  t628 = extract<15:8>(v3053)
  t629 = extract<63:56>(v3079)
  t630 = extract<55:48>(v3079)
  t631 = extract<47:40>(v3079)
  t632 = extract<39:32>(v3079)
  t633 = extract<31:24>(v3079)
  t634 = extract<23:16>(v3079)
  t635 = extract<15:8>(v3079)
  t636 = extract<63:56>(v3092)
  t637 = extract<55:48>(v3092)
  t638 = extract<47:40>(v3092)
  t639 = extract<39:32>(v3092)
  t640 = extract<31:24>(v3092)
  t641 = extract<23:16>(v3092)
  t642 = extract<15:8>(v3092)
  t643 = extract<63:56>(v3512)
  t644 = extract<55:48>(v3512)
  t645 = extract<47:40>(v3512)
  t646 = extract<39:32>(v3512)
  t647 = extract<31:24>(v3512)
  t648 = extract<23:16>(v3512)
  t649 = extract<15:8>(v3512)
  t650 = extract<63:56>(v3608)
  t651 = extract<55:48>(v3608)
  t652 = extract<47:40>(v3608)
  t653 = extract<39:32>(v3608)
  t654 = extract<31:24>(v3608)
  t655 = extract<23:16>(v3608)
  t656 = extract<15:8>(v3608)
  t657 = extract<63:56>(v3785)
  t658 = extract<55:48>(v3785)
  t659 = extract<47:40>(v3785)
  t660 = extract<39:32>(v3785)
  t661 = extract<31:24>(v3785)
  t662 = extract<23:16>(v3785)
  t663 = extract<15:8>(v3785)
  t664 = extract<63:56>(v4110)
  t665 = extract<55:48>(v4110)
  t666 = extract<47:40>(v4110)
  t667 = extract<39:32>(v4110)
  t668 = extract<31:24>(v4110)
  t669 = extract<23:16>(v4110)
  t670 = extract<15:8>(v4110)
  t671 = extract<63:56>(v4211)
  t672 = extract<55:48>(v4211)
  t673 = extract<47:40>(v4211)
  t674 = extract<39:32>(v4211)
  t675 = extract<31:24>(v4211)
  t676 = extract<23:16>(v4211)
  t677 = extract<15:8>(v4211)
  t678 = (v4628 - v4635)
  t679 = (extract<31:0>(v4647) & extract<31:0>(v4575))
  t680 = extract<63:56>(v4650)
  t681 = extract<55:48>(v4650)
  t682 = extract<47:40>(v4650)
  t683 = extract<39:32>(v4650)
  t684 = extract<31:24>(v4649)
  t685 = extract<23:16>(v4649)
  t686 = extract<15:8>(v4649)
  t687 = extract<63:56>(v6054)
  t688 = extract<55:48>(v6054)
  t689 = extract<47:40>(v6054)
  t690 = extract<39:32>(v6054)
  t691 = extract<31:24>(v6054)
  t692 = extract<23:16>(v6054)
  t693 = extract<15:8>(v6054)
  t694 = extract<63:56>(v6091)
  t695 = extract<55:48>(v6091)
  t696 = extract<47:40>(v6091)
  t697 = extract<39:32>(v6091)
  t698 = extract<31:24>(v6091)
  t699 = extract<23:16>(v6091)
  t700 = extract<15:8>(v6091)
  t701 = extract<63:56>(v6254)
  t702 = extract<55:48>(v6254)
  t703 = extract<47:40>(v6254)
  t704 = extract<39:32>(v6254)
  t705 = extract<31:24>(v6254)
  t706 = extract<23:16>(v6254)
  t707 = extract<15:8>(v6254)
  t708 = extract<63:56>(v6286)
  t709 = extract<55:48>(v6286)
  t710 = extract<47:40>(v6286)
  t711 = extract<39:32>(v6286)
  t712 = extract<31:24>(v6286)
  t713 = extract<23:16>(v6286)
  t714 = extract<15:8>(v6286)
  t715 = extract<63:56>(v6307)
  t716 = extract<55:48>(v6307)
  t717 = extract<47:40>(v6307)
  t718 = extract<39:32>(v6307)
  t719 = extract<31:24>(v6307)
  t720 = extract<23:16>(v6307)
  t721 = extract<15:8>(v6307)
  t722 = extract<63:56>(v6514)
  t723 = extract<55:48>(v6514)
  t724 = extract<47:40>(v6514)
  t725 = extract<39:32>(v6514)
  t726 = extract<31:24>(v6514)
  t727 = extract<23:16>(v6514)
  t728 = extract<15:8>(v6514)
  t729 = extract<63:56>(v6533)
  t730 = extract<55:48>(v6533)
  t731 = extract<47:40>(v6533)
  t732 = extract<39:32>(v6533)
  t733 = extract<31:24>(v6533)
  t734 = extract<23:16>(v6533)
  t735 = extract<15:8>(v6533)
  t736 = extract<63:56>(v6581)
  t737 = extract<55:48>(v6581)
  t738 = extract<47:40>(v6581)
  t739 = extract<39:32>(v6581)
  t740 = extract<63:56>(v6696)
  t741 = extract<55:48>(v6696)
  t742 = extract<47:40>(v6696)
  t743 = extract<39:32>(v6696)
  t744 = extract<31:24>(v6696)
  t745 = extract<23:16>(v6696)
  t746 = extract<15:8>(v6696)
  t747 = extract<63:56>(v6686)
  t748 = extract<55:48>(v6686)
  t749 = extract<47:40>(v6686)
  t750 = extract<39:32>(v6686)
  t751 = extract<31:24>(v6686)
  t752 = extract<23:16>(v6686)
  t753 = extract<15:8>(v6686)
  t754 = extract<63:56>(v6803)
  t755 = extract<55:48>(v6803)
  t756 = extract<47:40>(v6803)
  t757 = extract<39:32>(v6803)
  t758 = extract<31:24>(v6803)
  t759 = extract<23:16>(v6803)
  t760 = extract<15:8>(v6803)
  t761 = extract<63:56>(v6938)
  t762 = extract<55:48>(v6938)
  t763 = extract<47:40>(v6938)
  t764 = extract<39:32>(v6938)
  t765 = extract<31:24>(v6938)
  t766 = extract<23:16>(v6938)
  t767 = extract<15:8>(v6938)
  t768 = extract<63:56>(v7149)
  t769 = extract<55:48>(v7149)
  t770 = extract<47:40>(v7149)
  t771 = extract<39:32>(v7149)
  t772 = extract<31:24>(v7149)
  t773 = extract<23:16>(v7149)
  t774 = extract<15:8>(v7149)
  t775 = extract<63:56>(v7351)
  t776 = extract<55:48>(v7351)
  t777 = extract<47:40>(v7351)
  t778 = extract<39:32>(v7351)
  t779 = extract<31:24>(v7351)
  t780 = extract<23:16>(v7351)
  t781 = extract<15:8>(v7351)
  t782 = extract<63:56>(v7412)
  t783 = extract<55:48>(v7412)
  t784 = extract<47:40>(v7412)
  t785 = extract<39:32>(v7412)
  t786 = extract<31:24>(v7412)
  t787 = extract<23:16>(v7412)
  t788 = extract<15:8>(v7412)
  t789 = extract<63:56>(v7513)
  t790 = extract<55:48>(v7513)
  t791 = extract<47:40>(v7513)
  t792 = extract<39:32>(v7513)
  t793 = extract<31:24>(v7513)
  t794 = extract<23:16>(v7513)
  t795 = extract<15:8>(v7513)
  t796 = extract<63:56>(v7534)
  t797 = extract<55:48>(v7534)
  t798 = extract<47:40>(v7534)
  t799 = extract<39:32>(v7534)
  t800 = extract<31:24>(v7534)
  t801 = extract<23:16>(v7534)
  t802 = extract<15:8>(v7534)
  t803 = extract<63:56>(v7579)
  t804 = extract<55:48>(v7579)
  t805 = extract<47:40>(v7579)
  t806 = extract<39:32>(v7579)
  t807 = extract<31:24>(v7579)
  t808 = extract<23:16>(v7579)
  t809 = extract<15:8>(v7579)
  t810 = extract<63:56>(v7769)
  t811 = extract<55:48>(v7769)
  t812 = extract<47:40>(v7769)
  t813 = extract<39:32>(v7769)
  t814 = extract<31:24>(v7769)
  t815 = extract<23:16>(v7769)
  t816 = extract<15:8>(v7769)
  t817 = extract<63:56>(v7727)
  t818 = extract<55:48>(v7727)
  t819 = extract<47:40>(v7727)
  t820 = extract<39:32>(v7727)
  t821 = extract<31:24>(v7727)
  t822 = extract<23:16>(v7727)
  t823 = extract<15:8>(v7727)
  t824 = extract<63:56>(v7761)
  t825 = extract<55:48>(v7761)
  t826 = extract<47:40>(v7761)
  t827 = extract<39:32>(v7761)
  t828 = extract<31:24>(v7761)
  t829 = extract<23:16>(v7761)
  t830 = extract<15:8>(v7761)
  t831 = extract<63:56>(v7926)
  t832 = extract<55:48>(v7926)
  t833 = extract<47:40>(v7926)
  t834 = extract<39:32>(v7926)
  t835 = extract<31:24>(v7926)
  t836 = extract<23:16>(v7926)
  t837 = extract<15:8>(v7926)
  t838 = extract<63:56>(v7921)
  t839 = extract<55:48>(v7921)
  t840 = extract<47:40>(v7921)
  t841 = extract<39:32>(v7921)
  t842 = extract<31:24>(v7921)
  t843 = extract<23:16>(v7921)
  t844 = extract<15:8>(v7921)
  t845 = extract<63:56>(zext<?>(v7972))
  t846 = extract<55:48>(zext<?>(v7972))
  t847 = extract<47:40>(zext<?>(v7972))
  t848 = extract<39:32>(zext<?>(v7972))
  t849 = extract<31:24>(zext<?>(v7972))
  t850 = extract<23:16>(zext<?>(v7972))
  t851 = extract<15:8>(v7972)
  t852 = extract<63:56>(v7984)
  t853 = extract<55:48>(v7984)
  t854 = extract<47:40>(v7984)
  t855 = extract<39:32>(v7984)
  t856 = extract<31:24>(v7984)
  t857 = extract<23:16>(v7984)
  t858 = extract<63:56>(v7733)
  t859 = extract<55:48>(v7733)
  t860 = extract<47:40>(v7733)
  t861 = extract<39:32>(v7733)
  t862 = extract<31:24>(v7733)
  t863 = extract<23:16>(v7733)
  t864 = extract<15:8>(v7733)
  t865 = extract<63:56>(v7998)
  t866 = extract<55:48>(v7998)
  t867 = extract<47:40>(v7998)
  t868 = extract<39:32>(v7998)
  t869 = extract<31:24>(v7998)
  t870 = extract<23:16>(v7998)
  t871 = extract<15:8>(v7998)
  t872 = extract<63:56>(v7923)
  t873 = extract<55:48>(v7923)
  t874 = extract<47:40>(v7923)
  t875 = extract<39:32>(v7923)
  t876 = extract<31:24>(v7923)
  t877 = extract<23:16>(v7923)
  t878 = extract<15:8>(v7923)
  t879 = extract<63:56>(v7904)
  t880 = extract<55:48>(v7904)
  t881 = extract<47:40>(v7904)
  t882 = extract<39:32>(v7904)
  t883 = extract<31:24>(v7904)
  t884 = extract<23:16>(v7904)
  t885 = extract<15:8>(v7904)
  t886 = extract<63:56>(v7889)
  t887 = extract<55:48>(v7889)
  t888 = extract<47:40>(v7889)
  t889 = extract<39:32>(v7889)
  t890 = extract<31:24>(v7889)
  t891 = extract<23:16>(v7889)
  t892 = extract<15:8>(v7889)
  t893 = extract<63:56>(v7919)
  t894 = extract<55:48>(v7919)
  t895 = extract<47:40>(v7919)
  t896 = extract<39:32>(v7919)
  t897 = extract<31:24>(v7919)
  t898 = extract<23:16>(v7919)
  t899 = extract<15:8>(v7919)
  t900 = extract<63:56>(v7749)
  t901 = extract<55:48>(v7749)
  t902 = extract<47:40>(v7749)
  t903 = extract<39:32>(v7749)
  t904 = extract<31:24>(v7749)
  t905 = extract<23:16>(v7749)
  t906 = extract<15:8>(v7749)
  t907 = extract<63:56>(v7753)
  t908 = extract<55:48>(v7753)
  t909 = extract<47:40>(v7753)
  t910 = extract<39:32>(v7753)
  t911 = extract<31:24>(v7753)
  t912 = extract<23:16>(v7753)
  t913 = extract<15:8>(v7753)
  t914 = extract<63:56>(v8125)
  t915 = extract<55:48>(v8125)
  t916 = extract<47:40>(v8125)
  t917 = extract<39:32>(v8125)
  t918 = extract<31:24>(v8125)
  t919 = extract<23:16>(v8125)
  t920 = extract<15:8>(v8125)
  t921 = extract<63:56>(v7755)
  t922 = extract<55:48>(v7755)
  t923 = extract<47:40>(v7755)
  t924 = extract<39:32>(v7755)
  t925 = extract<31:24>(v7755)
  t926 = extract<23:16>(v7755)
  t927 = extract<15:8>(v7755)
  t928 = extract<63:56>(v8122)
  t929 = extract<55:48>(v8122)
  t930 = extract<47:40>(v8122)
  t931 = extract<39:32>(v8122)
  t932 = extract<31:24>(v8122)
  t933 = extract<23:16>(v8122)
  t934 = extract<15:8>(v8122)
  t935 = extract<63:56>(v7929)
  t936 = extract<55:48>(v7929)
  t937 = extract<47:40>(v7929)
  t938 = extract<39:32>(v7929)
  t939 = extract<31:24>(v7929)
  t940 = extract<23:16>(v7929)
  t941 = extract<15:8>(v7929)
  t942 = extract<63:56>(v7773)
  t943 = extract<55:48>(v7773)
  t944 = extract<47:40>(v7773)
  t945 = extract<39:32>(v7773)
  t946 = extract<31:24>(v7773)
  t947 = extract<23:16>(v7773)
  t948 = extract<15:8>(v7773)
  t949 = extract<63:56>(v8286)
  t950 = extract<55:48>(v8286)
  t951 = extract<47:40>(v8286)
  t952 = extract<39:32>(v8286)
  t953 = extract<31:24>(v8286)
  t954 = extract<23:16>(v8286)
  t955 = extract<15:8>(v8286)
  t956 = extract<63:56>(v7783)
  t957 = extract<55:48>(v7783)
  t958 = extract<47:40>(v7783)
  t959 = extract<39:32>(v7783)
  t960 = extract<31:24>(v7783)
  t961 = extract<23:16>(v7783)
  t962 = extract<15:8>(v7783)
  t963 = extract<63:56>(v7841)
  t964 = extract<55:48>(v7841)
  t965 = extract<47:40>(v7841)
  t966 = extract<39:32>(v7841)
  t967 = extract<31:24>(v7841)
  t968 = extract<23:16>(v7841)
  t969 = extract<15:8>(v7841)
  t970 = (v9427 - v9434)
  t971 = (extract<31:0>(v9446) & extract<31:0>(v9374))
  t972 = extract<63:56>(v9449)
  t973 = extract<55:48>(v9449)
  t974 = extract<47:40>(v9449)
  t975 = extract<39:32>(v9449)
  t976 = extract<31:24>(v9448)
  t977 = extract<23:16>(v9448)
  t978 = extract<15:8>(v9448)
  t979 = extract<63:56>(v9803)
  t980 = extract<55:48>(v9803)
  t981 = extract<47:40>(v9803)
  t982 = extract<39:32>(v9803)
  t983 = extract<31:24>(v9803)
  t984 = extract<23:16>(v9803)
  t985 = extract<15:8>(v9803)
  t986 = extract<63:56>(v9816)
  t987 = extract<55:48>(v9816)
  t988 = extract<47:40>(v9816)
  t989 = extract<39:32>(v9816)
  t990 = extract<31:24>(v9816)
  t991 = extract<23:16>(v9816)
  t992 = extract<15:8>(v9816)
  t993 = extract<63:56>(v9844)
  t994 = extract<55:48>(v9844)
  t995 = extract<47:40>(v9844)
  t996 = extract<39:32>(v9844)
  t997 = extract<31:24>(v9844)
  t998 = extract<23:16>(v9844)
  t999 = extract<15:8>(v9844)
  t1000 = extract<63:56>(v9870)
  t1001 = extract<55:48>(v9870)
  t1002 = extract<47:40>(v9870)
  t1003 = extract<39:32>(v9870)
  t1004 = extract<31:24>(v9870)
  t1005 = extract<23:16>(v9870)
  t1006 = extract<15:8>(v9870)
  t1007 = extract<63:56>(v9883)
  t1008 = extract<55:48>(v9883)
  t1009 = extract<47:40>(v9883)
  t1010 = extract<39:32>(v9883)
  t1011 = extract<31:24>(v9883)
  t1012 = extract<23:16>(v9883)
  t1013 = extract<15:8>(v9883)
  t1014 = extract<63:56>(v8860)
  t1015 = extract<55:48>(v8860)
  t1016 = extract<47:40>(v8860)
  t1017 = extract<39:32>(v8860)
  t1018 = extract<31:24>(v8860)
  t1019 = extract<23:16>(v8860)
  t1020 = extract<15:8>(v8860)
  t1021 = (v9940 - v9947)
  t1022 = (0x1 & ((v9735 == 1) ? 0x1 : 0x0))
  t1023 = zext<?>(v9988)
  t1024 = (extract<31:0>(v9986) & v9989)
  t1025 = extract<63:56>(v10033)
  t1026 = extract<55:48>(v10033)
  t1027 = extract<47:40>(v10033)
  t1028 = extract<39:32>(v10033)
  t1029 = extract<31:24>(v10032)
  t1030 = extract<23:16>(v10032)
  t1031 = extract<15:8>(v10032)
  t1032 = extract<63:56>(v10062)
  t1033 = extract<55:48>(v10062)
  t1034 = extract<47:40>(v10062)
  t1035 = extract<39:32>(v10062)
  t1036 = extract<31:24>(v10062)
  t1037 = extract<23:16>(v10062)
  t1038 = extract<15:8>(v10062)
  t1039 = (v10425 - v10432)
  t1040 = (((v10363 == 1) ? 0x1 : 0x0) & 0x1)
  t1041 = zext<?>(v10493)
  t1042 = (extract<31:0>(v10451) & v10494)
  t1043 = extract<63:56>(v10498)
  t1044 = extract<55:48>(v10498)
  t1045 = extract<47:40>(v10498)
  t1046 = extract<39:32>(v10498)
  t1047 = extract<31:24>(v10497)
  t1048 = extract<23:16>(v10497)
  t1049 = extract<15:8>(v10497)
  t1050 = extract<63:56>(v10527)
  t1051 = extract<55:48>(v10527)
  t1052 = extract<47:40>(v10527)
  t1053 = extract<39:32>(v10527)
  t1054 = extract<31:24>(v10527)
  t1055 = extract<23:16>(v10527)
  t1056 = extract<15:8>(v10527)
  t1057 = (v10877 - v10884)
  t1058 = (((v10815 == 1) ? 0x1 : 0x0) & 0x1)
  t1059 = zext<?>(v10915)
  t1060 = (extract<31:0>(v10913) & v10916)
  t1061 = extract<63:56>(v10927)
  t1062 = extract<55:48>(v10927)
  t1063 = extract<47:40>(v10927)
  t1064 = extract<39:32>(v10927)
  t1065 = extract<31:24>(v10919)
  t1066 = extract<23:16>(v10919)
  t1067 = extract<15:8>(v10919)
  t1068 = extract<63:56>(v11076)
  t1069 = extract<55:48>(v11076)
  t1070 = extract<47:40>(v11076)
  t1071 = extract<39:32>(v11076)
  t1072 = extract<31:24>(v11076)
  t1073 = extract<23:16>(v11076)
  t1074 = extract<15:8>(v11076)
  t1075 = extract<63:56>(v11132)
  t1076 = extract<55:48>(v11132)
  t1077 = extract<47:40>(v11132)
  t1078 = extract<39:32>(v11132)
  t1079 = extract<31:24>(v11132)
  t1080 = extract<23:16>(v11132)
  t1081 = extract<15:8>(v11132)
  t1082 = extract<63:56>(v11240)
  t1083 = extract<55:48>(v11240)
  t1084 = extract<47:40>(v11240)
  t1085 = extract<39:32>(v11240)
  t1086 = extract<31:24>(v11240)
  t1087 = extract<23:16>(v11240)
  t1088 = extract<15:8>(v11240)
  t1089 = extract<63:56>(v11276)
  t1090 = extract<55:48>(v11276)
  t1091 = extract<47:40>(v11276)
  t1092 = extract<39:32>(v11276)
  t1093 = extract<31:24>(v11276)
  t1094 = extract<23:16>(v11276)
  t1095 = extract<15:8>(v11276)
  t1096 = extract<63:56>(v11311)
  t1097 = extract<55:48>(v11311)
  t1098 = extract<47:40>(v11311)
  t1099 = extract<39:32>(v11311)
  t1100 = extract<31:24>(v11311)
  t1101 = extract<23:16>(v11311)
  t1102 = extract<15:8>(v11311)
  t1103 = extract<63:56>(v11344)
  t1104 = extract<55:48>(v11344)
  t1105 = extract<47:40>(v11344)
  t1106 = extract<39:32>(v11344)
  t1107 = extract<31:24>(v11344)
  t1108 = extract<23:16>(v11344)
  t1109 = extract<15:8>(v11344)
  t1110 = ((((v9715 == 0) ? 0x1 : 0x0) | (((v9628 == 0) ? 0x1 : 0x0) | ((v9969 == 0) ? 0x1 : 0x0))) & 0xee)
  t1111 = zext<?>(v11380)
  t1112 = extract<63:56>(v11084)
  t1113 = extract<55:48>(v11084)
  t1114 = extract<47:40>(v11084)
  t1115 = extract<39:32>(v11084)
  t1116 = extract<31:24>(v11084)
  t1117 = extract<23:16>(v11084)
  t1118 = extract<15:8>(v11084)
  t1119 = extract<63:56>(v11408)
  t1120 = extract<55:48>(v11408)
  t1121 = extract<47:40>(v11408)
  t1122 = extract<39:32>(v11408)
  t1123 = extract<31:24>(v11408)
  t1124 = extract<23:16>(v11408)
  t1125 = extract<15:8>(v11408)
  t1126 = extract<63:56>(v11529)
  t1127 = extract<55:48>(v11529)
  t1128 = extract<47:40>(v11529)
  t1129 = extract<39:32>(v11529)
  t1130 = extract<31:24>(v11529)
  t1131 = extract<23:16>(v11529)
  t1132 = extract<15:8>(v11529)
  t1133 = extract<63:56>(v11650)
  t1134 = extract<55:48>(v11650)
  t1135 = extract<47:40>(v11650)
  t1136 = extract<39:32>(v11650)
  t1137 = extract<31:24>(v11650)
  t1138 = extract<23:16>(v11650)
  t1139 = extract<15:8>(v11650)
  t1140 = extract<63:56>(v11749)
  t1141 = extract<55:48>(v11749)
  t1142 = extract<47:40>(v11749)
  t1143 = extract<39:32>(v11749)
  t1144 = extract<31:24>(v11749)
  t1145 = extract<23:16>(v11749)
  t1146 = extract<15:8>(v11749)
  t1147 = extract<63:56>(v12003)
  t1148 = extract<55:48>(v12003)
  t1149 = extract<47:40>(v12003)
  t1150 = extract<39:32>(v12003)
  t1151 = extract<31:24>(v12003)
  t1152 = extract<23:16>(v12003)
  t1153 = extract<15:8>(v12003)
  t1154 = extract<63:56>(v12108)
  t1155 = extract<55:48>(v12108)
  t1156 = extract<47:40>(v12108)
  t1157 = extract<39:32>(v12108)
  t1158 = extract<31:24>(v12108)
  t1159 = extract<23:16>(v12108)
  t1160 = extract<15:8>(v12108)
  t1161 = extract<63:56>(v12152)
  t1162 = extract<55:48>(v12152)
  t1163 = extract<47:40>(v12152)
  t1164 = extract<39:32>(v12152)
  t1165 = extract<31:24>(v12152)
  t1166 = extract<23:16>(v12152)
  t1167 = extract<15:8>(v12152)
  t1168 = extract<63:56>(v12177)
  t1169 = extract<55:48>(v12177)
  t1170 = extract<47:40>(v12177)
  t1171 = extract<39:32>(v12177)
  t1172 = extract<31:24>(v12177)
  t1173 = extract<23:16>(v12177)
  t1174 = extract<15:8>(v12177)
  t1175 = extract<63:56>(v12232)
  t1176 = extract<55:48>(v12232)
  t1177 = extract<47:40>(v12232)
  t1178 = extract<39:32>(v12232)
  t1179 = extract<31:24>(v12232)
  t1180 = extract<23:16>(v12232)
  t1181 = extract<15:8>(v12232)
  t1182 = extract<63:56>(v12401)
  t1183 = extract<55:48>(v12401)
  t1184 = extract<47:40>(v12401)
  t1185 = extract<39:32>(v12401)
  t1186 = extract<31:24>(v12401)
  t1187 = extract<23:16>(v12401)
  t1188 = extract<15:8>(v12401)
  t1189 = extract<63:56>(v12359)
  t1190 = extract<55:48>(v12359)
  t1191 = extract<47:40>(v12359)
  t1192 = extract<39:32>(v12359)
  t1193 = extract<31:24>(v12359)
  t1194 = extract<23:16>(v12359)
  t1195 = extract<15:8>(v12359)
  t1196 = extract<63:56>(v12393)
  t1197 = extract<55:48>(v12393)
  t1198 = extract<47:40>(v12393)
  t1199 = extract<39:32>(v12393)
  t1200 = extract<31:24>(v12393)
  t1201 = extract<23:16>(v12393)
  t1202 = extract<15:8>(v12393)
  t1203 = (v12387 & v12536)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181747ae5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18149c8f4: mov rbp, rsp
    rbp = v2770;

    // 0x18149c8fe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18149c909: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18149c915: mov r11, qword ptr [r12 + 0x178]
    r11 = v2057;

    // 0x18149c91d: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x18149c94d: mov rdx, rax
    rdx = v2850;

    // 0x18149c950: mov r10, rax
    r10 = v2850;

    // 0x18149c953: sub rdx, r11
    rdx = t1;

    // 0x18149c967: lea rdi, [rax + rdx]
    rdi = t2;

    // 0x18149c97f: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x18149c992: add rax, r9
    rax = t3;

    // 0x18149c999: sub rax, r11
    rax = t4;

    // 0x18149c99c: sub rax, rdi
    rax = v2942;

    // 0x18149c99f: add rsi, r11
    rsi = t5;

    // 0x18149c9a2: add rsi, rdi
    rsi = v2958;

    // 0x18149c9ac: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x18149c9b9: add rsi, rax
    rsi = v2966;

    // 0x18149c9bc: mov r13, qword ptr [r12 + 0x50]
    r13 = v2234;

    // 0x18149c9c1: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18149c9ca: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18149c9d9: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18149c9e5: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18149c9ed: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18149ca08: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18149ca14: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18149ca23: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18149ca4a: mov rsi, r10
    rsi = v2854;

    // 0x18149ca4d: mov rbx, r10
    rbx = v2854;

    // 0x18149ca53: mov r9, rsi
    r9 = v3135;

    // 0x18149ca6d: add rdi, r10
    rdi = v3167;

    // 0x18149ca88: mov r10, rax
    r10 = v3120;

    // 0x18149caa9: mov rdi, rbx
    rdi = v3133;

    // 0x18149cadc: mov r10, rbx
    r10 = v3248;

    // 0x18149cae9: sub r10, r9
    r10 = v3317;

    // 0x18149caec: add r10, rax
    r10 = v3332;

    // 0x18149cb2d: add rbx, r14
    rbx = v3394;

    // 0x18149cb4b: add r9, r11
    r9 = v3428;

    // 0x18149cb6f: mov rbx, r15
    rbx = v2848;

    // 0x18149cb76: mov r15, qword ptr [rbp - 0x28]
    r15 = v3038;

    // 0x18149cb81: sub r15, rdx
    r15 = t6;

    // 0x18149cb88: add r10, r15
    r10 = t7;

    // 0x18149cb8b: sub r10, rdi
    r10 = v3531;

    // 0x18149cb91: add r9, rdi
    r9 = v3547;

    // 0x18149cb98: add r9, r10
    r9 = v3555;

    // 0x18149cba8: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x18149cbaf: sub rdi, r15
    rdi = t8;

    // 0x18149cbbc: add r10, rdi
    r10 = t9;

    // 0x18149cbc3: add r10, r15
    r10 = v3584;

    // 0x18149cc05: sub rsi, r9
    rsi = v3669;

    // 0x18149cc1f: add rdi, r9
    rdi = v3706;

    // 0x18149cc26: add rdi, r10
    rdi = v3714;

    // 0x18149cc4a: mov r10, rcx
    r10 = v2820;

    // 0x18149cc4d: mov rax, qword ptr [rbp - 0x10]
    rax = v3079;

    // 0x18149cc51: add rsi, rax
    rsi = t10;

    // 0x18149cc54: sub rsi, rdx
    rsi = t11;

    // 0x18149cc61: add rcx, rsi
    rcx = t12;

    // 0x18149cc6b: mov rsi, rcx
    rsi = v3785;

    // 0x18149cc86: add rsi, rcx
    rsi = v3812;

    // 0x18149ccb1: mov rcx, r10
    rcx = v3763;

    // 0x18149ccde: add rsi, r9
    rsi = v3854;

    // 0x18149cd12: sub r9, r10
    r9 = v3972;

    // 0x18149cd25: add rsi, r10
    rsi = v3998;

    // 0x18149cd2c: add rsi, r11
    rsi = v4006;

    // 0x18149cd39: mov rdx, rcx
    rdx = v3870;

    // 0x18149cd3f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3105;

    // 0x18149cd43: mov r10, rdi
    r10 = v4037;

    // 0x18149cd6a: mov r11, rdx
    r11 = v4028;

    // 0x18149cd71: add r10, rax
    r10 = t13;

    // 0x18149cd74: sub r10, r9
    r10 = t14;

    // 0x18149cd81: add rax, r10
    rax = t15;

    // 0x18149cd9f: mov r9, rcx
    r9 = v4051;

    // 0x18149cda2: mov r13, rbx
    r13 = v3493;

    // 0x18149cda9: mov r10, rax
    r10 = v4110;

    // 0x18149cdac: sub r10, r9
    r10 = v4158;

    // 0x18149cdb3: add r9, rdx
    r9 = v4131;

    // 0x18149cdb6: add r9, r10
    r9 = v4172;

    // 0x18149cdc7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2856;

    // 0x18149cdcf: mov rax, qword ptr [rbp - 8]
    rax = v2818;

    // 0x18149cdd3: mov r12, rax
    r12 = v4207;

    // 0x18149cdd6: add rax, rcx
    rax = v4207;

    // 0x18149cdea: sub rsi, rcx
    rsi = v4232;

    // 0x18149ce04: mov r11, r15
    r11 = v3584;

    // 0x18149ce07: xor r11, rsi
    r11 = t16;

    // 0x18149ce0a: imul r11, rsi
    r11 = t17;

    // 0x18149ce0e: mov rcx, r11
    rcx = v4268;

    // 0x18149ce11: shr rcx, 0x3c
    rcx = t18;

    // 0x18149ce15: mov r10, r11
    r10 = v4268;

    // 0x18149ce18: shr r10, 0x20
    r10 = t19;

    // 0x18149ce1c: shr r10, cl
    r10 = t20;

    // 0x18149ce29: mov r14, r15
    r14 = v3584;

    // 0x18149ce2c: xor r14, rbx
    r14 = t21;

    // 0x18149ce2f: imul r14, rbx
    r14 = t22;

    // 0x18149ce33: mov rcx, r14
    rcx = v4308;

    // 0x18149ce36: shr rcx, 0x3c
    rcx = t23;

    // 0x18149ce3a: mov r9, r14
    r9 = v4308;

    // 0x18149ce3d: shr r9, 0x20
    r9 = t24;

    // 0x18149ce41: shr r9, cl
    r9 = t25;

    // 0x18149ce44: xor r10, r11
    r10 = t26;

    // 0x18149ce47: imul r10, rsi
    r10 = t27;

    // 0x18149ce4b: xor r9, r14
    r9 = t28;

    // 0x18149ce4e: imul r9, rbx
    r9 = t29;

    // 0x18149ce52: xor r10, r9
    r10 = t30;

    // 0x18149ce5f: add rsi, r10
    rsi = t31;

    // 0x18149ce6c: mov r11, r15
    r11 = v3584;

    // 0x18149ce6f: xor r11, r10
    r11 = t32;

    // 0x18149ce72: imul r11, r10
    r11 = t33;

    // 0x18149ce76: mov rcx, r11
    rcx = v4387;

    // 0x18149ce79: shr rcx, 0x3c
    rcx = t34;

    // 0x18149ce7d: mov rbx, r11
    rbx = v4387;

    // 0x18149ce80: shr rbx, 0x20
    rbx = t35;

    // 0x18149ce84: shr rbx, cl
    rbx = t36;

    // 0x18149ce87: xor rbx, r11
    rbx = t37;

    // 0x18149ce8a: imul rbx, r10
    rbx = t38;

    // 0x18149ce8e: xor rbx, r9
    rbx = t39;

    // 0x18149ce9b: xor r10, rbx
    r10 = t40;

    // 0x18149cea8: mov rbx, r15
    rbx = v3584;

    // 0x18149ceab: xor rbx, r11
    rbx = t41;

    // 0x18149ceae: imul rbx, r11
    rbx = t42;

    // 0x18149ceb2: mov rcx, rbx
    rcx = v4454;

    // 0x18149ceb5: shr rcx, 0x3c
    rcx = t43;

    // 0x18149ceb9: mov r14, rbx
    r14 = v4454;

    // 0x18149cebc: shr r14, 0x20
    r14 = t44;

    // 0x18149cec0: shr r14, cl
    r14 = t45;

    // 0x18149cec3: xor r14, rbx
    r14 = t46;

    // 0x18149cec6: imul r14, r11
    r14 = t47;

    // 0x18149ceca: xor r14, r9
    r14 = t48;

    // 0x18149ced7: xor rcx, r14
    rcx = t49;

    // 0x18149cee1: sub r12, rdx
    r12 = t50;

    // 0x18149cefa: or rcx, r10
    rcx = t51;

    // 0x18149cefd: sete bl
    rbx = t52;

    // 0x18149cf0a: mov r11, r15
    r11 = v3584;

    // 0x18149cf0d: xor r11, r10
    r11 = t53;

    // 0x18149cf10: imul r11, r10
    r11 = t54;

    // 0x18149cf14: mov rcx, r11
    rcx = v4588;

    // 0x18149cf17: shr rcx, 0x3c
    rcx = t55;

    // 0x18149cf1b: mov r14, r11
    r14 = v4588;

    // 0x18149cf1e: shr r14, 0x20
    r14 = t56;

    // 0x18149cf22: shr r14, cl
    r14 = t57;

    // 0x18149cf25: xor r14, r11
    r14 = t58;

    // 0x18149cf28: imul r14, r10
    r14 = t59;

    // 0x18149cf2c: xor r14, r9
    r14 = t60;

    // 0x18149cf41: sete cl
    rcx = t61;

    // 0x18149cf44: and ecx, ebx
    rcx = t62;

    // 0x18149cf46: mov rax, rcx
    rax = v4650;

    // 0x18149cf57: mov r11, rdi
    r11 = v4037;

    // 0x18149cf5a: xor r11, r10
    r11 = v4670;

    // 0x18149cf61: mov rcx, r11
    rcx = v4681;

    // 0x18149cf68: mov r9, r11
    r9 = v4681;

    // 0x18149cf7f: mov r14, rdi
    r14 = v4037;

    // 0x18149cf82: mov r8, rdi
    r8 = v4037;

    // 0x18149cf85: xor r14, rbx
    r14 = v4717;

    // 0x18149cf8c: mov rcx, r14
    rcx = v4730;

    // 0x18149cf93: mov r11, r14
    r11 = v4730;

    // 0x18149cfb5: mov rbx, rdi
    rbx = v4037;

    // 0x18149cfb8: xor rbx, r10
    rbx = v4781;

    // 0x18149cfbf: mov rcx, rbx
    rcx = v4792;

    // 0x18149cfc6: mov r14, rbx
    r14 = v4792;

    // 0x18149cff4: imul rsi, rax
    rsi = t63;

    // 0x18149cff8: mov r15, qword ptr [rbp - 0x60]
    r15 = v4028;

    // 0x18149d010: sub r10, rsi
    r10 = t64;

    // 0x18149d027: mov r14, rdi
    r14 = v4037;

    // 0x18149d02a: xor r14, r11
    r14 = v4906;

    // 0x18149d031: mov rcx, r14
    rcx = v4917;

    // 0x18149d038: mov r12, r14
    r12 = v4917;

    // 0x18149d06f: mov rbx, rdi
    rbx = v4037;

    // 0x18149d072: xor rbx, r11
    rbx = v4992;

    // 0x18149d079: mov rcx, rbx
    rcx = v5003;

    // 0x18149d080: mov r14, rbx
    r14 = v5003;

    // 0x18149d09a: add r10, rsi
    r10 = v4857;

    // 0x18149d09d: sub r14, r10
    r14 = t65;

    // 0x18149d0aa: add r13, r14
    r13 = t66;

    // 0x18149d0b7: mov r9, rdi
    r9 = v4037;

    // 0x18149d0ba: xor r9, rsi
    r9 = v5094;

    // 0x18149d0c1: mov rcx, r9
    rcx = v5105;

    // 0x18149d0c8: mov rdx, r9
    rdx = v5105;

    // 0x18149d0d6: add r13, r10
    r13 = v5068;

    // 0x18149d0ea: mov r10, rdi
    r10 = v4037;

    // 0x18149d0ed: xor r10, r9
    r10 = v5157;

    // 0x18149d0f4: mov rcx, r10
    rcx = v5168;

    // 0x18149d0fb: mov rsi, r10
    rsi = v5168;

    // 0x18149d119: mov r10, rdi
    r10 = v4037;

    // 0x18149d11c: xor r10, r9
    r10 = v5215;

    // 0x18149d123: mov rcx, r10
    rcx = v5226;

    // 0x18149d12a: mov r11, r10
    r11 = v5226;

    // 0x18149d158: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3911;

    // 0x18149d15e: mov r12, r15
    r12 = v4861;

    // 0x18149d16e: sub r15, r13
    r15 = t67;

    // 0x18149d18f: mov rdi, r8
    rdi = v4721;

    // 0x18149d192: xor rdi, rsi
    rdi = v5347;

    // 0x18149d199: mov rcx, rdi
    rcx = v5358;

    // 0x18149d1a0: mov r9, rdi
    r9 = v5358;

    // 0x18149d1dc: xor r8, rsi
    r8 = v5439;

    // 0x18149d1e3: mov rcx, r8
    rcx = v5448;

    // 0x18149d1ea: mov rdi, r8
    rdi = v5448;

    // 0x18149d202: mov rcx, rdi
    rcx = v5488;

    // 0x18149d205: sub rcx, r13
    rcx = t68;

    // 0x18149d208: sub rcx, r15
    rcx = v5508;

    // 0x18149d215: add r10, rcx
    r10 = t69;

    // 0x18149d222: mov r14, qword ptr [rbp - 0x98]
    r14 = v3120;

    // 0x18149d229: mov rdx, r14
    rdx = v5536;

    // 0x18149d22c: xor rdx, rdi
    rdx = v5534;

    // 0x18149d233: mov rcx, rdx
    rcx = v5547;

    // 0x18149d23a: mov rsi, rdx
    rsi = v5547;

    // 0x18149d251: mov r11, r14
    r11 = v5536;

    // 0x18149d254: xor r11, r9
    r11 = v5583;

    // 0x18149d25b: mov rcx, r11
    rcx = v5594;

    // 0x18149d262: mov rdx, r11
    rdx = v5594;

    // 0x18149d284: mov r9, r14
    r9 = v5536;

    // 0x18149d287: xor r9, rdi
    r9 = v5645;

    // 0x18149d28e: mov rcx, r9
    rcx = v5656;

    // 0x18149d295: mov r11, r9
    r11 = v5656;

    // 0x18149d2ca: mov rax, qword ptr [rbp - 0x78]
    rax = v2921;

    // 0x18149d2d4: add rsi, r13
    rsi = v5138;

    // 0x18149d2e1: sub rdi, rsi
    rdi = t70;

    // 0x18149d305: mov r9, r14
    r9 = v5536;

    // 0x18149d308: xor r9, r8
    r9 = v5789;

    // 0x18149d30f: mov rcx, r9
    rcx = v5800;

    // 0x18149d316: mov r11, r9
    r11 = v5800;

    // 0x18149d341: mov r8, qword ptr [rbp - 0x48]
    r8 = v4531;

    // 0x18149d34d: mov rcx, qword ptr [rbp - 8]
    rcx = v4211;

    // 0x18149d351: mov r8, qword ptr [rbp - 0x50]
    r8 = v4546;

    // 0x18149d361: mov rax, r9
    rax = v5898;

    // 0x18149d36e: mov r9, r14
    r9 = v5536;

    // 0x18149d371: xor r9, r8
    r9 = v5902;

    // 0x18149d378: mov rcx, r9
    rcx = v5913;

    // 0x18149d37f: mov r11, r9
    r11 = v5913;

    // 0x18149d38c: mov rbx, rax
    rbx = v5900;

    // 0x18149d3a2: sub r11, r13
    r11 = t71;

    // 0x18149d3a5: sub r11, r15
    r11 = v5982;

    // 0x18149d3a8: sub r11, r10
    r11 = v5990;

    // 0x18149d3ab: sub r11, rdi
    r11 = v5998;

    // 0x18149d3b8: add rax, r11
    rax = t72;

    // 0x18149d3bb: add rsi, qword ptr [rbp - 0xc8]
    rsi = t73;

    // 0x18149d3c2: add rsi, rdi
    rsi = v6024;

    // 0x18149d3cf: add rcx, rsi
    rcx = t74;

    // 0x18149d3d6: add rcx, rax
    rcx = v6042;

    // 0x18149d3dd: mov r12, qword ptr [rbp - 0x40]
    r12 = v2985;

    // 0x18149d3e1: sub r12, r14
    r12 = v6073;

    // 0x18149d3e4: mov rcx, r12
    rcx = v6075;

    // 0x18149d3e7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4650;

    // 0x18149d3eb: imul rcx, rbx
    rcx = t75;

    // 0x18149d3ef: add r14, rcx
    r14 = v6087;

    // 0x18149d3f9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5032;

    // 0x18149d3fd: mov rax, rdx
    rax = v6110;

    // 0x18149d400: mov r10, qword ptr [rbp - 0x38]
    r10 = v4865;

    // 0x18149d404: or rax, r10
    rax = v6114;

    // 0x18149d415: imul rax, rbx
    rax = t76;

    // 0x18149d423: add rdi, rax
    rdi = t77;

    // 0x18149d42a: mov r9, rdi
    r9 = v6150;

    // 0x18149d434: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5314;

    // 0x18149d438: or r10, rsi
    r10 = v6167;

    // 0x18149d43b: or r10, rdx
    r10 = v6110;

    // 0x18149d442: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3066;

    // 0x18149d446: sub rdi, r14
    rdi = t78;

    // 0x18149d451: add rcx, rdi
    rcx = v6087;

    // 0x18149d454: sub r12, rcx
    r12 = t79;

    // 0x18149d472: xor r8, qword ptr [rbp - 0x10]
    r8 = t80;

    // 0x18149d476: mov r10, r8
    r10 = v6254;

    // 0x18149d47d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3025;

    // 0x18149d484: sub rcx, qword ptr [rbp - 0xc0]
    rcx = t81;

    // 0x18149d495: add rdi, rcx
    rdi = t82;

    // 0x18149d49f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3512;

    // 0x18149d4a3: add rcx, qword ptr [rbp - 0x88]
    rcx = t83;

    // 0x18149d4ae: sub rax, r9
    rax = v6136;

    // 0x18149d4bb: add r8, rax
    r8 = t84;

    // 0x18149d4c9: sub rax, r8
    rax = v6326;

    // 0x18149d4d6: add rdx, rax
    rdx = t85;

    // 0x18149d4e4: sub rax, rdx
    rax = v6359;

    // 0x18149d4f1: add rdx, rax
    rdx = t86;

    // 0x18149d4f4: mov r13, qword ptr [rbp - 0x18]
    r13 = v5421;

    // 0x18149d500: sub rax, rdx
    rax = v6392;

    // 0x18149d50d: add rsi, rax
    rsi = t87;

    // 0x18149d510: mov r14, qword ptr [rbp - 0x100]
    r14 = v5756;

    // 0x18149d522: sub rax, rsi
    rax = v6427;

    // 0x18149d52f: add rdx, rax
    rdx = t88;

    // 0x18149d532: mov rax, qword ptr [rbp - 0x30]
    rax = v3012;

    // 0x18149d536: sub rax, r10
    rax = t89;

    // 0x18149d539: mov r15, rax
    r15 = v6482;

    // 0x18149d53c: mov rsi, rax
    rsi = v6482;

    // 0x18149d53f: imul r15, rbx
    r15 = t90;

    // 0x18149d543: mov r8, rdi
    r8 = v6286;

    // 0x18149d546: imul r8, rbx
    r8 = t91;

    // 0x18149d54a: mov r9, rcx
    r9 = v6307;

    // 0x18149d54d: imul r9, rbx
    r9 = t92;

    // 0x18149d551: mov rax, qword ptr [rbp - 0xb0]
    rax = v3053;

    // 0x18149d558: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5885;

    // 0x18149d55c: sub rax, rdi
    rax = v6510;

    // 0x18149d566: imul rax, rbx
    rax = t93;

    // 0x18149d57b: imul r10, rbx
    r10 = t94;

    // 0x18149d57f: mov rcx, r13
    rcx = v6410;

    // 0x18149d582: or rbx, r13
    rbx = v6085;

    // 0x18149d585: or rbx, qword ptr [rbp - 0x40]
    rbx = v6556;

    // 0x18149d589: mov r13, rbx
    r13 = v6563;

    // 0x18149d58c: or r13, r14
    r13 = v6570;

    // 0x18149d58f: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5946;

    // 0x18149d596: or r13, r11
    r13 = v6572;

    // 0x18149d5a5: or r11, r14
    r11 = v6445;

    // 0x18149d5b0: mov rax, rdi
    rax = v6512;

    // 0x18149d5b3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6091;

    // 0x18149d5ba: sub rax, rdi
    rax = t95;

    // 0x18149d5bd: sub rax, r12
    rax = v6640;

    // 0x18149d5c0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6204;

    // 0x18149d5c4: sub rax, rcx
    rax = v6648;

    // 0x18149d5c7: add rcx, rdi
    rcx = v6638;

    // 0x18149d5ca: add rcx, r12
    rcx = v6666;

    // 0x18149d5d1: add rcx, rax
    rcx = v6674;

    // 0x18149d5d4: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2673;

    // 0x18149d5db: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6054;

    // 0x18149d601: mov rax, qword ptr [rbp - 0xa8]
    rax = v3051;

    // 0x18149d60c: mov r11, qword ptr [rbp - 0x38]
    r11 = v6254;

    // 0x18149d610: sub rcx, r11
    rcx = t96;

    // 0x18149d613: sub rcx, r15
    rcx = t97;

    // 0x18149d61b: lea r12, [r15 + r11]
    r12 = t98;

    // 0x18149d61f: add r15, rcx
    r15 = v6494;

    // 0x18149d622: sub rax, r15
    rax = t99;

    // 0x18149d625: sub rsi, r15
    rsi = t100;

    // 0x18149d628: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3092;

    // 0x18149d62f: sub rdx, r11
    rdx = t101;

    // 0x18149d632: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6581;

    // 0x18149d636: imul rdi, rdx
    rdi = t102;

    // 0x18149d63e: sub rdx, r15
    rdx = t103;

    // 0x18149d641: add rcx, r12
    rcx = v6765;

    // 0x18149d64e: mov r12, qword ptr [rbp - 0x60]
    r12 = v4028;

    // 0x18149d659: add rax, rdi
    rax = t104;

    // 0x18149d65c: sub rax, r11
    rax = t105;

    // 0x18149d669: add rax, rdi
    rax = t106;

    // 0x18149d66c: mov r15, qword ptr [rbp - 0x58]
    r15 = v5314;

    // 0x18149d674: sub rsi, rax
    rsi = v6783;

    // 0x18149d677: sub rdx, rax
    rdx = v6818;

    // 0x18149d67a: add rcx, rax
    rcx = v6826;

    // 0x18149d682: sub rdx, rsi
    rdx = v6896;

    // 0x18149d685: add rcx, rsi
    rcx = v6904;

    // 0x18149d688: mov r11, qword ptr [rbp - 0x30]
    r11 = v6614;

    // 0x18149d690: add rcx, rdx
    rcx = v6924;

    // 0x18149d6a4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3051;

    // 0x18149d6ab: mov rax, r14
    rax = v6966;

    // 0x18149d6ae: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3736;

    // 0x18149d6bb: sub rax, r8
    rax = t107;

    // 0x18149d6c8: add rdx, rax
    rdx = t108;

    // 0x18149d6dd: lea r12, [r8 + rdx]
    r12 = v6500;

    // 0x18149d6e1: mov rax, r14
    rax = v6966;

    // 0x18149d6e4: sub rax, r12
    rax = t109;

    // 0x18149d6e7: add rax, rsi
    rax = t110;

    // 0x18149d6ea: sub rax, rcx
    rax = t111;

    // 0x18149d6f7: add rcx, rax
    rcx = t112;

    // 0x18149d6fa: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6286;

    // 0x18149d701: sub r14, r12
    r14 = t113;

    // 0x18149d704: mov rax, qword ptr [rbp - 0x128]
    rax = v3785;

    // 0x18149d70b: sub rax, r12
    rax = t114;

    // 0x18149d70e: add r8, qword ptr [rbp - 0x120]
    r8 = t115;

    // 0x18149d715: add r8, rdx
    r8 = v7077;

    // 0x18149d718: mov r12, r15
    r12 = v6882;

    // 0x18149d71f: sub r14, rcx
    r14 = v7059;

    // 0x18149d722: sub rax, rcx
    rax = v7069;

    // 0x18149d725: add r8, rcx
    r8 = v7085;

    // 0x18149d728: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5421;

    // 0x18149d730: sub rax, r14
    rax = v7107;

    // 0x18149d733: add r8, r14
    r8 = v7115;

    // 0x18149d73a: add r8, rax
    r8 = v7137;

    // 0x18149d73d: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x18149d74b: mov r11, qword ptr [rbp - 0x138]
    r11 = v3229;

    // 0x18149d752: add r11, r9
    r11 = t116;

    // 0x18149d755: sub rdi, r11
    rdi = t117;

    // 0x18149d762: add rcx, rdi
    rcx = t118;

    // 0x18149d765: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5885;

    // 0x18149d769: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6533;

    // 0x18149d770: add rdi, r15
    rdi = v7200;

    // 0x18149d773: mov rax, qword ptr [rbp - 0xb8]
    rax = v2805;

    // 0x18149d77a: sub rax, rdi
    rax = t119;

    // 0x18149d77d: mov r8, rdi
    r8 = v7202;

    // 0x18149d785: add r15, rax
    r15 = v7200;

    // 0x18149d788: mov rdi, rax
    rdi = v7222;

    // 0x18149d78b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6514;

    // 0x18149d792: sub r14, r15
    r14 = t120;

    // 0x18149d799: mov rax, rdx
    rax = v7123;

    // 0x18149d79c: or rax, r12
    rax = v7093;

    // 0x18149d79f: sub rsi, r11
    rsi = t121;

    // 0x18149d7a2: mov r15, qword ptr [rbp - 8]
    r15 = v6116;

    // 0x18149d7aa: sub rsi, rcx
    rsi = v7259;

    // 0x18149d7b7: add rdx, rsi
    rdx = t122;

    // 0x18149d7ba: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6307;

    // 0x18149d7be: sub rsi, r9
    rsi = t123;

    // 0x18149d7c1: add r9, qword ptr [rbp - 0x140]
    r9 = t124;

    // 0x18149d7c8: sub rsi, rcx
    rsi = v7293;

    // 0x18149d7cb: add r9, rcx
    r9 = v7301;

    // 0x18149d7d2: sub rsi, rdx
    rsi = v7309;

    // 0x18149d7d5: add r9, rdx
    r9 = v7317;

    // 0x18149d7d8: mov r11, qword ptr [rbp - 0x30]
    r11 = v6614;

    // 0x18149d7e0: add r9, rsi
    r9 = v7337;

    // 0x18149d7e3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x18149d7f2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5868;

    // 0x18149d7f6: sub rdx, r8
    rdx = t125;

    // 0x18149d7f9: lea rcx, [r8 + rdi]
    rcx = v7220;

    // 0x18149d7fd: sub rdx, rdi
    rdx = v7374;

    // 0x18149d800: add rcx, r14
    rcx = v7382;

    // 0x18149d803: sub rdx, r14
    rdx = v7384;

    // 0x18149d80a: add rdx, rcx
    rdx = v7392;

    // 0x18149d815: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2908;

    // 0x18149d81c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3051;

    // 0x18149d823: sub rdx, rcx
    rdx = t126;

    // 0x18149d826: add r13, rdx
    r13 = t127;

    // 0x18149d82d: add rdx, qword ptr [rbp - 0x20]
    rdx = t128;

    // 0x18149d831: sub rdx, r13
    rdx = v7455;

    // 0x18149d83e: add rdx, rdi
    rdx = t129;

    // 0x18149d845: add rdx, r13
    rdx = v7451;

    // 0x18149d848: add rcx, rdx
    rcx = v7431;

    // 0x18149d852: add rdx, rcx
    rdx = v7493;

    // 0x18149d85d: mov rax, qword ptr [rbp - 0x10]
    rax = v6803;

    // 0x18149d861: add rax, qword ptr [rbp - 0x38]
    rax = t130;

    // 0x18149d86d: imul rbx, qword ptr [rbp - 0x118]
    rbx = t131;

    // 0x18149d875: mov rax, qword ptr [rbp - 0x110]
    rax = v4110;

    // 0x18149d87c: sub rax, rbx
    rax = t132;

    // 0x18149d883: add rbx, qword ptr [rbp - 0x108]
    rbx = t133;

    // 0x18149d88a: add rbx, rax
    rbx = v7571;

    // 0x18149d8b2: add r10, qword ptr [rbp - 0x130]
    r10 = t134;

    // 0x18149d8b9: add r10, qword ptr [rbp - 0xf0]
    r10 = v7627;

    // 0x18149d8c0: add r10, qword ptr [rbp - 0x90]
    r10 = v7635;

    // 0x18149d8c7: add r10, qword ptr [rbp - 0x88]
    r10 = v7643;

    // 0x18149d8ce: add r10, qword ptr [rbp - 0x68]
    r10 = v7651;

    // 0x18149d8d2: add r10, qword ptr [rbp - 0xe8]
    r10 = v7659;

    // 0x18149d8d9: add r10, qword ptr [rbp - 0x70]
    r10 = v7667;

    // 0x18149d8e7: add rax, r10
    rax = t135;

    // 0x18149d8ea: add rax, qword ptr [rbp - 0x50]
    rax = t136;

    // 0x18149d8f5: pop rbp
    rbp = v2057;

    // 0x180400a90: mov rsp, r12
    rsp = v7359;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6686;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6938;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7149;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7351;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7412;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7513;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7534;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7579;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18014a175: mov r10, rdx
    r10 = v7743;

    // 0x18014a178: mov rax, rcx
    rax = v7741;

    // 0x18014a185: mov rsi, rcx
    rsi = v7741;

    // 0x18014a188: imul rsi, r11
    rsi = t137;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7849;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t138;

    // 0x18014a193: mov rcx, rsi
    rcx = v7849;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t139;

    // 0x18014a19a: shr rdx, cl
    rdx = t140;

    // 0x18014a19d: xor rdx, rsi
    rdx = t141;

    // 0x18014a1a0: imul rdx, r11
    rdx = t142;

    // 0x18014a1a4: xor rdx, rax
    rdx = t143;

    // 0x18014a1b1: imul rax, rdx
    rax = t144;

    // 0x18014a1bf: xor rcx, rax
    rcx = t145;

    // 0x18014a222: mov r11, rcx
    r11 = v7904;

    // 0x18014a225: mov rax, r11
    rax = v7919;

    // 0x18014a228: pop rbx
    rbx = v7761;

    // 0x18014a229: pop rdi
    rdi = v7727;

    // 0x18014a22a: pop rsi
    rsi = v7769;

    // 0x18039013d: pop rax
    rax = t146;

    // 0x180390143: pop rax
    rax = v7921;

    // 0x18039025e: pop rbx
    rbx = v7923;

    // 0x18039025f: pop rax
    rax = v7998;

    // 0x1803901b4: pop rax
    rax = v8125;

    // 0x18002157f: mov rax, qword ptr [r12]
    rax = v8552;

    // 0x181174dca: mov rbp, rsp
    rbp = v8645;

    // 0x181174dd4: mov rbx, r12
    rbx = v8548;

    // 0x181174dd7: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8606;

    // 0x181174e17: mov r9, qword ptr [rbx + 0x50]
    r9 = v8109;

    // 0x181174e28: mov rsi, rdx
    rsi = v8669;

    // 0x181174e3b: imul r8, r12
    r8 = v8752;

    // 0x181174e51: mov rdi, rax
    rdi = v8781;

    // 0x181174e61: mov rax, rsi
    rax = v8740;

    // 0x181174e77: imul rcx, rdi
    rcx = v8814;

    // 0x181174e7b: mov r11, rdi
    r11 = v8783;

    // 0x181174e95: mov r10, rsi
    r10 = v8856;

    // 0x181174e98: mov rsi, qword ptr [rbx + 0x170]
    rsi = v8286;

    // 0x181174ebf: imul rdi, r10
    rdi = v8889;

    // 0x181174eda: mov rdi, rax
    rdi = v8794;

    // 0x181174eea: mov rax, r9
    rax = v8729;

    // 0x181174f04: imul r14, r12
    r14 = v8980;

    // 0x181174f15: mov r9, rdi
    r9 = v8938;

    // 0x181174f2b: imul rcx, r11
    rcx = v9021;

    // 0x181174f4f: imul rdi, r10
    rdi = v9060;

    // 0x181174f6a: mov r10, rsi
    r10 = v8860;

    // 0x181174f6d: xor r10, rdx
    r10 = t147;

    // 0x181174f70: imul r10, rdx
    r10 = t148;

    // 0x181174f74: mov rcx, r10
    rcx = v9118;

    // 0x181174f77: shr rcx, 0x3c
    rcx = t149;

    // 0x181174f7b: mov rdi, r10
    rdi = v9118;

    // 0x181174f7e: shr rdi, 0x20
    rdi = t150;

    // 0x181174f82: shr rdi, cl
    rdi = t151;

    // 0x181174f8f: mov r14, rsi
    r14 = v8860;

    // 0x181174f92: xor r14, r11
    r14 = t152;

    // 0x181174f95: imul r14, r11
    r14 = t153;

    // 0x181174f99: mov rcx, r14
    rcx = v9158;

    // 0x181174f9c: shr rcx, 0x3c
    rcx = t154;

    // 0x181174fa0: mov r15, r14
    r15 = v9158;

    // 0x181174fa3: shr r15, 0x20
    r15 = t155;

    // 0x181174fa7: shr r15, cl
    r15 = t156;

    // 0x181174faa: xor rdi, r10
    rdi = t157;

    // 0x181174fad: imul rdi, rdx
    rdi = t158;

    // 0x181174fb1: xor r15, r14
    r15 = t159;

    // 0x181174fb4: imul r15, r11
    r15 = t160;

    // 0x181174fb8: xor r15, rdi
    r15 = t161;

    // 0x181174fc5: add rdx, r15
    rdx = t162;

    // 0x181174fd2: mov r11, rsi
    r11 = v8860;

    // 0x181174fd5: xor r11, r10
    r11 = t163;

    // 0x181174fd8: imul r11, r10
    r11 = t164;

    // 0x181174fdc: mov rcx, r11
    rcx = v9237;

    // 0x181174fdf: shr rcx, 0x3c
    rcx = t165;

    // 0x181174fe3: mov r14, r11
    r14 = v9237;

    // 0x181174fe6: shr r14, 0x20
    r14 = t166;

    // 0x181174fea: shr r14, cl
    r14 = t167;

    // 0x181174fed: xor r14, r11
    r14 = t168;

    // 0x181174ff0: imul r14, r10
    r14 = t169;

    // 0x181174ff4: xor r14, rdi
    r14 = t170;

    // 0x181175001: xor r11, r14
    r11 = t171;

    // 0x18117500e: mov r14, rsi
    r14 = v8860;

    // 0x181175011: xor r14, r10
    r14 = t172;

    // 0x181175014: imul r14, r10
    r14 = t173;

    // 0x181175018: mov rcx, r14
    rcx = v9304;

    // 0x18117501b: shr rcx, 0x3c
    rcx = t174;

    // 0x18117501f: mov r15, r14
    r15 = v9304;

    // 0x181175022: shr r15, 0x20
    r15 = t175;

    // 0x181175026: shr r15, cl
    r15 = t176;

    // 0x181175029: xor r15, r14
    r15 = t177;

    // 0x18117502c: imul r15, r10
    r15 = t178;

    // 0x181175030: xor r15, rdi
    r15 = t179;

    // 0x18117503d: xor rcx, r15
    rcx = t180;

    // 0x181175043: or rcx, r11
    rcx = t181;

    // 0x181175046: sete r10b
    r10 = t182;

    // 0x181175054: mov r14, rsi
    r14 = v8860;

    // 0x181175057: xor r14, r11
    r14 = t183;

    // 0x18117505a: imul r14, r11
    r14 = t184;

    // 0x18117505e: mov rcx, r14
    rcx = v9387;

    // 0x181175061: shr rcx, 0x3c
    rcx = t185;

    // 0x181175065: mov r15, r14
    r15 = v9387;

    // 0x181175068: shr r15, 0x20
    r15 = t186;

    // 0x18117506c: shr r15, cl
    r15 = t187;

    // 0x18117506f: xor r15, r14
    r15 = t188;

    // 0x181175072: imul r15, r11
    r15 = t189;

    // 0x181175076: xor r15, rdi
    r15 = t190;

    // 0x18117508b: sete al
    rax = t191;

    // 0x18117508e: and eax, r10d
    rax = t192;

    // 0x18117509f: mov r14, rsi
    r14 = v8860;

    // 0x1811750a2: xor r14, rdi
    r14 = t193;

    // 0x1811750a5: imul r14, rdi
    r14 = t194;

    // 0x1811750a9: mov rcx, r14
    rcx = v9478;

    // 0x1811750ac: shr rcx, 0x3c
    rcx = t195;

    // 0x1811750b0: mov r10, r14
    r10 = v9478;

    // 0x1811750b3: shr r10, 0x20
    r10 = t196;

    // 0x1811750b7: shr r10, cl
    r10 = t197;

    // 0x1811750c4: mov r13, rsi
    r13 = v8860;

    // 0x1811750c7: xor r13, r15
    r13 = t198;

    // 0x1811750ca: imul r13, r15
    r13 = t199;

    // 0x1811750ce: mov rcx, r13
    rcx = v9518;

    // 0x1811750d1: shr rcx, 0x3c
    rcx = t200;

    // 0x1811750d5: mov r11, r13
    r11 = v9518;

    // 0x1811750d8: shr r11, 0x20
    r11 = t201;

    // 0x1811750dc: shr r11, cl
    r11 = t202;

    // 0x1811750df: xor r10, r14
    r10 = t203;

    // 0x1811750e2: imul r10, rdi
    r10 = t204;

    // 0x1811750e6: xor r11, r13
    r11 = t205;

    // 0x1811750e9: imul r11, r15
    r11 = t206;

    // 0x1811750ed: imul rdx, rax
    rdx = t207;

    // 0x181175105: sub rdi, rdx
    rdi = t208;

    // 0x181175108: imul rdi, rax
    rdi = v9595;

    // 0x18117510c: xor r10, r11
    r10 = t209;

    // 0x18117511b: xor r14, r10
    r14 = t210;

    // 0x18117511e: setne al
    rax = t211;

    // 0x18117512f: mov r15, rsi
    r15 = v8860;

    // 0x181175132: xor r15, r10
    r15 = t212;

    // 0x181175135: imul r15, r10
    r15 = t213;

    // 0x181175139: mov rcx, r15
    rcx = v9654;

    // 0x18117513c: shr rcx, 0x3c
    rcx = t214;

    // 0x181175140: mov r13, r15
    r13 = v9654;

    // 0x181175143: shr r13, 0x20
    r13 = t215;

    // 0x181175147: shr r13, cl
    r13 = t216;

    // 0x18117514a: xor r13, r15
    r13 = t217;

    // 0x18117514d: imul r13, r10
    r13 = t218;

    // 0x181175151: xor r13, r11
    r13 = t219;

    // 0x181175160: xor rcx, r13
    rcx = t220;

    // 0x181175163: setne al
    rax = t221;

    // 0x18117516a: or rcx, r14
    rcx = t222;

    // 0x18117516d: sete r10b
    r10 = t223;

    // 0x18117517b: mov rax, rsi
    rax = v8860;

    // 0x18117517e: xor rax, r14
    rax = t224;

    // 0x181175181: imul rax, r14
    rax = t225;

    // 0x181175185: mov rcx, rax
    rcx = v9750;

    // 0x181175188: shr rcx, 0x3c
    rcx = t226;

    // 0x18117518c: mov r13, rax
    r13 = v9750;

    // 0x18117518f: shr r13, 0x20
    r13 = t227;

    // 0x181175193: shr r13, cl
    r13 = t228;

    // 0x18117519d: mov rcx, qword ptr [rbx]
    rcx = v8585;

    // 0x1811751a4: mov rcx, qword ptr [rbx + 8]
    rcx = v7926;

    // 0x1811751af: mov rcx, qword ptr [rbx + 0xa0]
    rcx = v7749;

    // 0x1811751bd: mov r15, qword ptr [rbx + 0xb8]
    r15 = v7753;

    // 0x1811751c4: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v8273;

    // 0x1811751cf: mov rcx, qword ptr [rbx + 0xf0]
    rcx = v8122;

    // 0x1811751dd: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v7763;

    // 0x1811751e8: mov rcx, qword ptr [rbx + 0x120]
    rcx = v7929;

    // 0x1811751f6: mov rcx, qword ptr [rbx + 0x138]
    rcx = v7773;

    // 0x18117520e: mov rbx, rsi
    rbx = v8860;

    // 0x18117521c: xor r13, rax
    r13 = t229;

    // 0x18117521f: imul r13, r14
    r13 = t230;

    // 0x181175223: and r12b, r10b
    r12 = t231;

    // 0x181175226: xor r13, r11
    r13 = t232;

    // 0x18117523a: setne sil
    rsi = t233;

    // 0x181175242: sete cl
    rcx = t234;

    // 0x181175245: mov r14, rcx
    r14 = v9984;

    // 0x181175248: movzx eax, r12b
    rax = t235;

    // 0x181175256: mov r8, rbx
    r8 = v9898;

    // 0x181175259: xor r8, rsi
    r8 = t236;

    // 0x18117525c: imul r8, rsi
    r8 = t237;

    // 0x181175260: mov rcx, r8
    rcx = v10003;

    // 0x181175263: shr rcx, 0x3c
    rcx = t238;

    // 0x181175267: mov r10, r8
    r10 = v10003;

    // 0x18117526a: shr r10, 0x20
    r10 = t239;

    // 0x18117526e: shr r10, cl
    r10 = t240;

    // 0x181175271: and r14d, eax
    r14 = t241;

    // 0x18117527b: xor r10, r8
    r10 = t242;

    // 0x18117527e: imul r10, rsi
    r10 = t243;

    // 0x181175282: xor r10, r11
    r10 = t244;

    // 0x18117528c: add rdi, rdx
    rdi = t245;

    // 0x18117528f: mov rax, r10
    rax = v10062;

    // 0x181175292: sub rax, rdi
    rax = t246;

    // 0x18117529f: add rbx, rax
    rbx = t247;

    // 0x1811752a2: imul rbx, r14
    rbx = t248;

    // 0x1811752a6: add rbx, rdi
    rbx = t249;

    // 0x1811752b3: mov rax, r15
    rax = v9829;

    // 0x1811752b6: xor rax, rsi
    rax = t250;

    // 0x1811752b9: imul rax, rsi
    rax = t251;

    // 0x1811752bd: mov rcx, rax
    rcx = v10131;

    // 0x1811752c0: shr rcx, 0x3c
    rcx = t252;

    // 0x1811752c4: mov rdx, rax
    rdx = v10131;

    // 0x1811752c7: shr rdx, 0x20
    rdx = t253;

    // 0x1811752cb: shr rdx, cl
    rdx = t254;

    // 0x1811752ce: xor rdx, rax
    rdx = t255;

    // 0x1811752db: mov r10, r15
    r10 = v9829;

    // 0x1811752de: mov r14, r15
    r14 = v9829;

    // 0x1811752e1: xor r10, rax
    r10 = t256;

    // 0x1811752e4: imul r10, rax
    r10 = t257;

    // 0x1811752e8: mov rcx, r10
    rcx = v10180;

    // 0x1811752eb: shr rcx, 0x3c
    rcx = t258;

    // 0x1811752ef: mov rdi, r10
    rdi = v10180;

    // 0x1811752f2: shr rdi, 0x20
    rdi = t259;

    // 0x1811752f6: shr rdi, cl
    rdi = t260;

    // 0x1811752f9: imul rdx, rsi
    rdx = t261;

    // 0x1811752fd: xor rdi, r10
    rdi = t262;

    // 0x181175300: imul rdi, rax
    rdi = t263;

    // 0x181175304: xor rdi, rdx
    rdi = t264;

    // 0x181175311: mov rsi, r15
    rsi = v9829;

    // 0x181175314: xor rsi, rax
    rsi = t265;

    // 0x181175317: imul rsi, rax
    rsi = t266;

    // 0x18117531b: mov rcx, rsi
    rcx = v10242;

    // 0x18117531e: shr rcx, 0x3c
    rcx = t267;

    // 0x181175322: mov r10, rsi
    r10 = v10242;

    // 0x181175325: shr r10, 0x20
    r10 = t268;

    // 0x181175329: shr r10, cl
    r10 = t269;

    // 0x181175336: xor rcx, rdi
    rcx = t270;

    // 0x181175339: xor r10, rsi
    r10 = t271;

    // 0x18117533c: imul r10, rax
    r10 = t272;

    // 0x181175340: xor r10, rdx
    r10 = t273;

    // 0x18117534d: xor rax, r10
    rax = t274;

    // 0x181175350: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8783;

    // 0x181175356: mov r15, r9
    r15 = v9001;

    // 0x18117536a: sub r12, rbx
    r12 = t275;

    // 0x181175378: imul r12, rsi
    r12 = v10333;

    // 0x18117537c: or rax, rcx
    rax = t276;

    // 0x18117537f: sete sil
    rsi = t277;

    // 0x181175383: and sil, dil
    rsi = t278;

    // 0x181175390: mov rdi, r14
    rdi = v10171;

    // 0x181175393: xor rdi, rax
    rdi = t279;

    // 0x181175396: imul rdi, rax
    rdi = t280;

    // 0x18117539a: mov rcx, rdi
    rcx = v10385;

    // 0x18117539d: shr rcx, 0x3c
    rcx = t281;

    // 0x1811753a1: mov r11, rdi
    r11 = v10385;

    // 0x1811753a4: shr r11, 0x20
    r11 = t282;

    // 0x1811753a8: shr r11, cl
    r11 = t283;

    // 0x1811753ab: xor r11, rdi
    r11 = t284;

    // 0x1811753ae: imul r11, rax
    r11 = t285;

    // 0x1811753b2: xor r11, rdx
    r11 = t286;

    // 0x1811753c4: sete cl
    rcx = t287;

    // 0x1811753c7: mov r8, rcx
    r8 = v10449;

    // 0x1811753d4: mov rdi, r14
    rdi = v10171;

    // 0x1811753d7: xor rdi, rax
    rdi = t288;

    // 0x1811753da: imul rdi, rax
    rdi = t289;

    // 0x1811753de: mov rcx, rdi
    rcx = v10464;

    // 0x1811753e1: shr rcx, 0x3c
    rcx = t290;

    // 0x1811753e5: mov r9, rdi
    r9 = v10464;

    // 0x1811753e8: shr r9, 0x20
    r9 = t291;

    // 0x1811753ec: shr r9, cl
    r9 = t292;

    // 0x1811753ef: movzx ecx, sil
    rcx = t293;

    // 0x1811753f3: and r8d, ecx
    r8 = t294;

    // 0x1811753fa: xor r9, rdi
    r9 = t295;

    // 0x1811753fd: imul r9, rax
    r9 = t296;

    // 0x181175401: xor r9, rdx
    r9 = t297;

    // 0x181175408: mov rax, r9
    rax = v10527;

    // 0x18117540b: sub rax, rbx
    rax = t298;

    // 0x18117540e: sub rax, r12
    rax = t299;

    // 0x18117541b: mov r9, r14
    r9 = v10171;

    // 0x18117541e: xor r14, rsi
    r14 = t300;

    // 0x181175421: imul r14, rsi
    r14 = t301;

    // 0x181175425: mov rcx, r14
    rcx = v10574;

    // 0x181175428: shr rcx, 0x3c
    rcx = t302;

    // 0x18117542c: mov rdx, r14
    rdx = v10574;

    // 0x18117542f: shr rdx, 0x20
    rdx = t303;

    // 0x181175433: shr rdx, cl
    rdx = t304;

    // 0x181175440: add r10, rax
    r10 = t305;

    // 0x181175443: xor rdx, r14
    rdx = t306;

    // 0x181175446: imul rdx, rsi
    rdx = t307;

    // 0x181175454: mov r14, r9
    r14 = v10565;

    // 0x181175457: xor r14, rsi
    r14 = t308;

    // 0x18117545a: imul r14, rsi
    r14 = t309;

    // 0x18117545e: mov rcx, r14
    rcx = v10635;

    // 0x181175461: shr rcx, 0x3c
    rcx = t310;

    // 0x181175465: mov rdi, r14
    rdi = v10635;

    // 0x181175468: shr rdi, 0x20
    rdi = t311;

    // 0x18117546c: shr rdi, cl
    rdi = t312;

    // 0x18117546f: xor rdi, r14
    rdi = t313;

    // 0x181175472: imul rdi, rsi
    rdi = t314;

    // 0x181175476: xor rdx, rdi
    rdx = t315;

    // 0x181175483: xor r14, rdx
    r14 = t316;

    // 0x181175490: mov rsi, r9
    rsi = v10565;

    // 0x181175493: xor rsi, rdx
    rsi = t317;

    // 0x181175496: imul rsi, rdx
    rsi = t318;

    // 0x18117549a: mov rcx, rsi
    rcx = v10702;

    // 0x18117549d: shr rcx, 0x3c
    rcx = t319;

    // 0x1811754a1: mov r13, rsi
    r13 = v10702;

    // 0x1811754a4: shr r13, 0x20
    r13 = t320;

    // 0x1811754a8: shr r13, cl
    r13 = t321;

    // 0x1811754ab: xor r13, rsi
    r13 = t322;

    // 0x1811754ae: imul r13, rdx
    r13 = t323;

    // 0x1811754b2: xor r13, rdi
    r13 = t324;

    // 0x1811754bf: xor rcx, r13
    rcx = t325;

    // 0x1811754c2: imul r10, r8
    r10 = t326;

    // 0x1811754c6: mov r8, qword ptr [rbp - 0x40]
    r8 = v8858;

    // 0x1811754d0: lea rdx, [r12 + r10]
    rdx = t327;

    // 0x1811754d4: add rdx, rbx
    rdx = t328;

    // 0x1811754e1: sub rsi, rdx
    rsi = t329;

    // 0x1811754ec: imul rsi, rax
    rsi = v10785;

    // 0x1811754f0: or rcx, r14
    rcx = t330;

    // 0x1811754f3: sete r14b
    r14 = t331;

    // 0x181175501: mov rax, r9
    rax = v10565;

    // 0x181175504: xor rax, r13
    rax = t332;

    // 0x181175507: imul rax, r13
    rax = t333;

    // 0x18117550b: mov rcx, rax
    rcx = v10830;

    // 0x18117550e: shr rcx, 0x3c
    rcx = t334;

    // 0x181175512: mov r15, rax
    r15 = v10830;

    // 0x181175515: shr r15, 0x20
    r15 = t335;

    // 0x181175519: shr r15, cl
    r15 = t336;

    // 0x18117551c: and r14b, r8b
    r14 = t337;

    // 0x18117551f: xor r15, rax
    r15 = t338;

    // 0x181175522: imul r15, r13
    r15 = t339;

    // 0x181175526: xor r15, rdi
    r15 = t340;

    // 0x181175540: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9088;

    // 0x181175550: sete cl
    rcx = t341;

    // 0x181175553: movzx eax, r14b
    rax = t342;

    // 0x181175557: and ecx, eax
    rcx = t343;

    // 0x181175559: mov r8, rcx
    r8 = v10920;

    // 0x181175566: mov r14, r9
    r14 = v10565;

    // 0x181175569: mov r15, r9
    r15 = v10565;

    // 0x18117556c: xor r14, rax
    r14 = t344;

    // 0x18117556f: imul r14, rax
    r14 = t345;

    // 0x181175573: mov rcx, r14
    rcx = v10942;

    // 0x181175576: shr rcx, 0x3c
    rcx = t346;

    // 0x18117557a: mov r13, r14
    r13 = v10942;

    // 0x18117557d: shr r13, 0x20
    r13 = t347;

    // 0x181175581: shr r13, cl
    r13 = t348;

    // 0x181175584: xor r13, r14
    r13 = t349;

    // 0x181175587: imul r13, rax
    r13 = t350;

    // 0x18117558b: xor r13, rdi
    r13 = t351;

    // 0x18117558e: mov rax, r13
    rax = v10982;

    // 0x181175591: sub rax, rbx
    rax = t352;

    // 0x181175594: sub rax, r12
    rax = t353;

    // 0x181175597: sub rax, r10
    rax = t354;

    // 0x18117559a: sub rax, rsi
    rax = t355;

    // 0x1811755a7: add rcx, rax
    rcx = t356;

    // 0x1811755aa: add rdx, qword ptr [rbp - 0x48]
    rdx = t357;

    // 0x1811755ae: add rdx, rsi
    rdx = t358;

    // 0x1811755bb: add rax, rdx
    rax = t359;

    // 0x1811755be: imul rcx, r8
    rcx = t360;

    // 0x1811755c2: mov rbx, r8
    rbx = v10927;

    // 0x1811755c9: add rax, rcx
    rax = t361;

    // 0x1811755cc: mov rdi, rax
    rdi = v11076;

    // 0x1811755d6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9630;

    // 0x1811755da: mov rax, rdx
    rax = v11097;

    // 0x1811755dd: mov rcx, qword ptr [rbp - 8]
    rcx = v8697;

    // 0x1811755e1: or rax, rcx
    rax = v11099;

    // 0x1811755e4: mov r9, qword ptr [rbp - 0x20]
    r9 = v9971;

    // 0x1811755e8: or dl, r9b
    rdx = t362;

    // 0x1811755eb: mov rsi, rdx
    rsi = v11112;

    // 0x1811755ee: or r9, rax
    r9 = t363;

    // 0x1811755f1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9717;

    // 0x1811755f5: mov rax, rdx
    rax = v11128;

    // 0x1811755f8: or rax, r9
    rax = t364;

    // 0x181175609: mov rax, qword ptr [rbp - 0x18]
    rax = v9001;

    // 0x18117562c: or dl, cl
    rdx = t221;

    // 0x18117562e: or dl, sil
    rdx = t365;

    // 0x181175631: and dl, al
    rdx = t366;

    // 0x181175633: mov rax, rdx
    rax = v11215;

    // 0x181175636: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9857;

    // 0x18117563a: sub r15, rcx
    r15 = t367;

    // 0x18117563d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10498;

    // 0x181175641: mov rdx, rsi
    rdx = v11234;

    // 0x181175644: mov r9, qword ptr [rbp - 0x98]
    r9 = v10341;

    // 0x18117564b: or rdx, r9
    rdx = t368;

    // 0x18117565c: imul r10, qword ptr [rbp - 0x70]
    r10 = t369;

    // 0x18117566b: add r14, r10
    r14 = t370;

    // 0x18117566e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9575;

    // 0x181175672: imul r14, rdx
    r14 = v11266;

    // 0x18117567a: sub r10, r14
    r10 = t371;

    // 0x181175687: add r14, r10
    r14 = t372;

    // 0x18117568a: mov r11, qword ptr [rbp - 0xa0]
    r11 = v10033;

    // 0x181175691: imul r14, r11
    r14 = t373;

    // 0x181175699: sub r10, r14
    r10 = t374;

    // 0x1811756a6: add r14, r10
    r14 = t375;

    // 0x1811756a9: imul r14, r9
    r14 = v11336;

    // 0x1811756b5: or r9, rsi
    r9 = t376;

    // 0x1811756b8: or r9, rbx
    r9 = t377;

    // 0x1811756bb: movzx eax, al
    rax = t378;

    // 0x1811756be: or rax, r9
    rax = t379;

    // 0x1811756c1: imul rax, r15
    rax = t380;

    // 0x1811756c5: mov r14, qword ptr [rbp - 0xa8]
    r14 = v8667;

    // 0x1811756cf: add rax, rcx
    rax = t381;

    // 0x1811756e0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9831;

    // 0x1811756e7: mov rax, rbx
    rax = v11431;

    // 0x1811756ea: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9883;

    // 0x1811756f1: sub rax, rcx
    rax = t382;

    // 0x1811756f4: add rax, r8
    rax = t383;

    // 0x1811756f7: mov r8, rdx
    r8 = v11274;

    // 0x1811756fa: imul rax, rdx
    rax = v11451;

    // 0x18117570c: sub rdx, rcx
    rdx = t384;

    // 0x18117570f: sub rdx, rax
    rdx = t385;

    // 0x18117571c: add r15, rdx
    r15 = t386;

    // 0x18117571f: imul r15, r11
    r15 = t387;

    // 0x181175723: add r15, rax
    r15 = t388;

    // 0x181175726: add rcx, r15
    rcx = t389;

    // 0x181175729: neg r15
    r15 = t390;

    // 0x18117572c: imul r15, r9
    r15 = t391;

    // 0x181175730: add r15, rcx
    r15 = t392;

    // 0x181175748: mov rdx, rax
    rdx = v11558;

    // 0x18117574b: mov r12, qword ptr [rbp - 0x28]
    r12 = v10898;

    // 0x181175752: imul rdx, r8
    rdx = v11570;

    // 0x181175756: mov rcx, r8
    rcx = v11459;

    // 0x18117576a: mov r8, r12
    r8 = v11568;

    // 0x18117577d: imul r12, r11
    r12 = t393;

    // 0x181175781: add r12, rdx
    r12 = t394;

    // 0x181175784: add r8, r12
    r8 = t395;

    // 0x181175787: neg r12
    r12 = t396;

    // 0x18117578a: imul r12, r9
    r12 = t397;

    // 0x18117578e: add r12, r8
    r12 = t398;

    // 0x181175798: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v9816;

    // 0x18117579f: sub rax, rsi
    rax = t399;

    // 0x1811757a2: mov r8, rcx
    r8 = v11582;

    // 0x1811757a5: imul rax, rcx
    rax = v11671;

    // 0x1811757b7: sub rdx, rsi
    rdx = t400;

    // 0x1811757ba: sub rdx, rax
    rdx = t401;

    // 0x1811757c7: add r15, rdx
    r15 = t402;

    // 0x1811757ca: imul r15, r11
    r15 = t403;

    // 0x1811757ce: add r15, rax
    r15 = t404;

    // 0x1811757d1: add rsi, r15
    rsi = t405;

    // 0x1811757d4: neg r15
    r15 = t406;

    // 0x1811757d7: imul r15, r9
    r15 = t407;

    // 0x1811757db: add r15, rsi
    r15 = t408;

    // 0x1811757ef: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9803;

    // 0x1811757f6: imul rcx, rdx
    rcx = t409;

    // 0x1811757fa: mov r12, qword ptr [rbp - 0xc0]
    r12 = v9870;

    // 0x181175801: sub rdx, r12
    rdx = t410;

    // 0x181175804: imul rdx, r8
    rdx = v11778;

    // 0x181175808: add r12, rdx
    r12 = t411;

    // 0x18117580b: sub rcx, r12
    rcx = t412;

    // 0x18117580e: imul rcx, r11
    rcx = t413;

    // 0x181175812: mov rdi, r11
    rdi = v11309;

    // 0x181175815: add rdx, rcx
    rdx = t414;

    // 0x181175818: neg rdx
    rdx = t415;

    // 0x18117581b: imul rdx, qword ptr [rbp - 0x30]
    rdx = t416;

    // 0x18117582a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9790;

    // 0x181175831: add r15, qword ptr [rbp - 0x78]
    r15 = t417;

    // 0x181175835: mov rax, qword ptr [rbp - 0x50]
    rax = v10498;

    // 0x181175839: imul r15, rax
    r15 = t418;

    // 0x18117583d: add r13, rsi
    r13 = t419;

    // 0x181175840: sub r13, r15
    r13 = t420;

    // 0x18117584d: add r11, r13
    r11 = t421;

    // 0x181175850: sub r10, qword ptr [rbp - 8]
    r10 = t422;

    // 0x18117585e: lea rsi, [r10 + r13]
    rsi = t423;

    // 0x181175862: imul rsi, rax
    rsi = t424;

    // 0x181175866: sub r10, rsi
    r10 = t425;

    // 0x181175873: add r8, r10
    r8 = t426;

    // 0x181175876: mov rax, qword ptr [rbp - 0x10]
    rax = v10793;

    // 0x18117587a: imul r8, rax
    r8 = v11910;

    // 0x18117587e: sub r10, r8
    r10 = t427;

    // 0x181175881: add r10, r13
    r10 = t428;

    // 0x181175884: mov r13, qword ptr [rbp - 0x80]
    r13 = v10927;

    // 0x181175888: imul r11, r13
    r11 = t429;

    // 0x18117588c: imul r10, r13
    r10 = t430;

    // 0x181175890: or r13, rax
    r13 = t431;

    // 0x181175893: mov rax, qword ptr [rbp - 0x58]
    rax = v9857;

    // 0x181175897: sub rax, r12
    rax = t432;

    // 0x18117589a: add r12, rcx
    r12 = t433;

    // 0x18117589d: sub rax, rcx
    rax = t434;

    // 0x1811758a0: add r12, rdx
    r12 = t435;

    // 0x1811758a3: sub rax, rdx
    rax = t436;

    // 0x1811758a6: imul rax, r13
    rax = t437;

    // 0x1811758aa: add rax, r12
    rax = t438;

    // 0x1811758b4: mov r12, qword ptr [rbp - 0xe0]
    r12 = v9844;

    // 0x1811758bb: sub rbx, r12
    rbx = t439;

    // 0x1811758be: add rbx, qword ptr [rbp - 0x88]
    rbx = t440;

    // 0x1811758c5: imul rbx, qword ptr [rbp - 0x68]
    rbx = v12032;

    // 0x1811758d9: sub rax, r12
    rax = t441;

    // 0x1811758dc: sub rax, rbx
    rax = t442;

    // 0x1811758e9: add rdx, rax
    rdx = t443;

    // 0x1811758ec: imul rdx, rdi
    rdx = t444;

    // 0x1811758f0: add rdx, rbx
    rdx = t445;

    // 0x1811758f3: add r12, rdx
    r12 = t446;

    // 0x1811758f6: neg rdx
    rdx = t447;

    // 0x1811758f9: imul rdx, r9
    rdx = t448;

    // 0x1811758fd: add rdx, r12
    rdx = t449;

    // 0x181175907: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11132;

    // 0x18117590b: or rcx, r9
    rcx = t450;

    // 0x181175918: imul rax, rcx
    rax = t451;

    // 0x181175926: add rcx, rax
    rcx = t452;

    // 0x181175929: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t453;

    // 0x181175942: add rax, r15
    rax = t454;

    // 0x181175945: add rax, r11
    rax = t455;

    // 0x18117597f: add rax, qword ptr [rbp - 0xd0]
    rax = t456;

    // 0x181175997: imul rax, qword ptr [rbp - 0x70]
    rax = t457;

    // 0x18117599c: add rax, qword ptr [rbp - 0xe8]
    rax = t458;

    // 0x1811759a3: add rax, qword ptr [rbp - 0x20]
    rax = t459;

    // 0x1811759a7: add rax, qword ptr [rbp - 0x18]
    rax = t460;

    // 0x1811759ab: add rax, qword ptr [rbp - 8]
    rax = t461;

    // 0x1811759af: add rax, rsi
    rax = t462;

    // 0x1811759b2: add rax, r8
    rax = t463;

    // 0x1811759b5: add rax, r10
    rax = t464;

    // 0x1811759c2: add rcx, rax
    rcx = t465;

    // 0x1811759c5: add rcx, qword ptr [rbp - 0x90]
    rcx = t466;

    // 0x1811759cc: mov r12, r14
    r12 = v11395;

    // 0x1811759d6: pop rbp
    rbp = v7783;

    // 0x1803f7332: mov rsp, r12
    rsp = v12331;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7926;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11408;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11529;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11650;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7919;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11749;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7753;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12003;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12108;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7763;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7929;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7773;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12152;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7783;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7841;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v12375;

    // 0x18014a178: mov rax, rcx
    rax = v12373;

    // 0x18014a185: mov rsi, rcx
    rsi = v12373;

    // 0x18014a188: imul rsi, r11
    rsi = t467;

    // 0x18014a18c: mov rdx, rsi
    rdx = v12481;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t468;

    // 0x18014a193: mov rcx, rsi
    rcx = v12481;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t469;

    // 0x18014a19a: shr rdx, cl
    rdx = t470;

    // 0x18014a19d: xor rdx, rsi
    rdx = t471;

    // 0x18014a1a0: imul rdx, r11
    rdx = t472;

    // 0x18014a1a4: xor rdx, rax
    rdx = t473;

    // 0x18014a1b1: imul rax, rdx
    rax = t474;

    // 0x18014a1bf: xor rcx, rax
    rcx = t475;

    // 0x18014a1d1: imul rdx, rax
    rdx = t476;

    // 0x18014a1df: xor rsi, rdx
    rsi = t477;

    // 0x18014a1e2: mov r11, rcx
    r11 = v12536;

    // 0x18014a1ea: mov rax, r11
    rax = v12566;

    // 0x18014a1ed: mul r10
    rax = t478;
    rdx = t479;

    // 0x18014a1f0: div r8
    rax = t480;
    rdx = t481;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t482;
    *(uint8_t*)0x7fff001fee4e = t483;
    *(uint8_t*)0x7fff001fee4d = t484;
    *(uint8_t*)0x7fff001fee4c = t485;
    *(uint8_t*)0x7fff001fee4b = t486;
    *(uint8_t*)0x7fff001fee4a = t487;
    *(uint8_t*)0x7fff001fee49 = t488;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t489;
    *(uint8_t*)0x7fff001fee7e = t490;
    *(uint8_t*)0x7fff001fee7d = t491;
    *(uint8_t*)0x7fff001fee7c = t492;
    *(uint8_t*)0x7fff001fee7b = t493;
    *(uint8_t*)0x7fff001fee7a = t494;
    *(uint8_t*)0x7fff001fee79 = t495;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t496;
    *(uint8_t*)0x7fff001fee26 = t497;
    *(uint8_t*)0x7fff001fee25 = t498;
    *(uint8_t*)0x7fff001fee24 = t499;
    *(uint8_t*)0x7fff001fee23 = t500;
    *(uint8_t*)0x7fff001fee22 = t501;
    *(uint8_t*)0x7fff001fee21 = t502;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t503;
    *(uint8_t*)0x7fff001feebe = t504;
    *(uint8_t*)0x7fff001feebd = t505;
    *(uint8_t*)0x7fff001feebc = t506;
    *(uint8_t*)0x7fff001feebb = t507;
    *(uint8_t*)0x7fff001feeba = t508;
    *(uint8_t*)0x7fff001feeb9 = t509;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t510;
    *(uint8_t*)0x7fff001feec6 = t511;
    *(uint8_t*)0x7fff001feec5 = t512;
    *(uint8_t*)0x7fff001feec4 = t513;
    *(uint8_t*)0x7fff001feec3 = t514;
    *(uint8_t*)0x7fff001feec2 = t515;
    *(uint8_t*)0x7fff001feec1 = t516;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t517;
    *(uint8_t*)0x7fff001feee6 = t518;
    *(uint8_t*)0x7fff001feee5 = t519;
    *(uint8_t*)0x7fff001feee4 = t520;
    *(uint8_t*)0x7fff001feee3 = t521;
    *(uint8_t*)0x7fff001feee2 = t522;
    *(uint8_t*)0x7fff001feee1 = t523;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t524;
    *(uint8_t*)0x7fff001feefe = t525;
    *(uint8_t*)0x7fff001feefd = t526;
    *(uint8_t*)0x7fff001feefc = t527;
    *(uint8_t*)0x7fff001feefb = t528;
    *(uint8_t*)0x7fff001feefa = t529;
    *(uint8_t*)0x7fff001feef9 = t530;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t531;
    *(uint8_t*)0x7fff001fef0e = t532;
    *(uint8_t*)0x7fff001fef0d = t533;
    *(uint8_t*)0x7fff001fef0c = t534;
    *(uint8_t*)0x7fff001fef0b = t535;
    *(uint8_t*)0x7fff001fef0a = t536;
    *(uint8_t*)0x7fff001fef09 = t537;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t538;
    *(uint8_t*)0x7fff001fef36 = t539;
    *(uint8_t*)0x7fff001fef35 = t540;
    *(uint8_t*)0x7fff001fef34 = t541;
    *(uint8_t*)0x7fff001fef33 = t542;
    *(uint8_t*)0x7fff001fef32 = t543;
    *(uint8_t*)0x7fff001fef31 = t544;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t545;
    *(uint8_t*)0x7fff001fef66 = t546;
    *(uint8_t*)0x7fff001fef65 = t547;
    *(uint8_t*)0x7fff001fef64 = t548;
    *(uint8_t*)0x7fff001fef63 = t549;
    *(uint8_t*)0x7fff001fef62 = t550;
    *(uint8_t*)0x7fff001fef61 = t551;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t552;
    *(uint8_t*)0x7fff001fef7e = t553;
    *(uint8_t*)0x7fff001fef7d = t554;
    *(uint8_t*)0x7fff001fef7c = t555;
    *(uint8_t*)0x7fff001fef7b = t556;
    *(uint8_t*)0x7fff001fef7a = t557;
    *(uint8_t*)0x7fff001fef79 = t558;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t559;
    *(uint8_t*)0x7fff001fefbe = t560;
    *(uint8_t*)0x7fff001fefbd = t561;
    *(uint8_t*)0x7fff001fefbc = t562;
    *(uint8_t*)0x7fff001fefbb = t563;
    *(uint8_t*)0x7fff001fefba = t564;
    *(uint8_t*)0x7fff001fefb9 = t565;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c8d0d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181747af6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181747b07: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18149c8f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t559;
    *(uint8_t*)0x7fff001fee36 = t560;
    *(uint8_t*)0x7fff001fee35 = t561;
    *(uint8_t*)0x7fff001fee34 = t562;
    *(uint8_t*)0x7fff001fee33 = t563;
    *(uint8_t*)0x7fff001fee32 = t564;
    *(uint8_t*)0x7fff001fee31 = t565;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18149c902: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x18149c90e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t566;
    *(uint8_t*)0x7fff001fed7e = t567;
    *(uint8_t*)0x7fff001fed7d = t568;
    *(uint8_t*)0x7fff001fed7c = t569;
    *(uint8_t*)0x7fff001fed7b = t570;
    *(uint8_t*)0x7fff001fed7a = t571;
    *(uint8_t*)0x7fff001fed79 = t572;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x18149c93f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd08af6fa97af996e;

    // 0x18149c956: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t573;
    *(uint8_t*)0x7fff001fedde = t574;
    *(uint8_t*)0x7fff001feddd = t575;
    *(uint8_t*)0x7fff001feddc = t576;
    *(uint8_t*)0x7fff001feddb = t577;
    *(uint8_t*)0x7fff001fedda = t578;
    *(uint8_t*)0x7fff001fedd9 = t579;
    *(uint64_t*)0x7fff001fedd8 = v2856;

    // 0x18149c97c: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x9826920361a6c37c;

    // 0x18149c987: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t580;
    *(uint8_t*)0x7fff001fece6 = t581;
    *(uint8_t*)0x7fff001fece5 = t582;
    *(uint8_t*)0x7fff001fece4 = t583;
    *(uint8_t*)0x7fff001fece3 = t584;
    *(uint8_t*)0x7fff001fece2 = t585;
    *(uint8_t*)0x7fff001fece1 = t586;
    *(uint64_t*)0x7fff001fece0 = v2908;

    // 0x18149c995: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t587;
    *(uint8_t*)0x7fff001fee2e = t588;
    *(uint8_t*)0x7fff001fee2d = t589;
    *(uint8_t*)0x7fff001fee2c = t590;
    *(uint8_t*)0x7fff001fee2b = t591;
    *(uint8_t*)0x7fff001fee2a = t592;
    *(uint8_t*)0x7fff001fee29 = t593;
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x18149c9a5: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x18149c9b1: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t594;
    *(uint8_t*)0x7fff001fedf6 = t595;
    *(uint8_t*)0x7fff001fedf5 = t596;
    *(uint8_t*)0x7fff001fedf4 = t597;
    *(uint8_t*)0x7fff001fedf3 = t598;
    *(uint8_t*)0x7fff001fedf2 = t599;
    *(uint8_t*)0x7fff001fedf1 = t600;
    *(uint64_t*)0x7fff001fedf0 = v2985;

    // 0x18149c9c6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t601;
    *(uint8_t*)0x7fff001fee06 = t602;
    *(uint8_t*)0x7fff001fee05 = t603;
    *(uint8_t*)0x7fff001fee04 = t604;
    *(uint8_t*)0x7fff001fee03 = t605;
    *(uint8_t*)0x7fff001fee02 = t606;
    *(uint8_t*)0x7fff001fee01 = t607;
    *(uint64_t*)0x7fff001fee00 = v3012;

    // 0x18149c9d2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t608;
    *(uint8_t*)0x7fff001feda6 = t609;
    *(uint8_t*)0x7fff001feda5 = t610;
    *(uint8_t*)0x7fff001feda4 = t611;
    *(uint8_t*)0x7fff001feda3 = t612;
    *(uint8_t*)0x7fff001feda2 = t613;
    *(uint8_t*)0x7fff001feda1 = t614;
    *(uint64_t*)0x7fff001feda0 = v3025;

    // 0x18149c9e1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t615;
    *(uint8_t*)0x7fff001fee0e = t616;
    *(uint8_t*)0x7fff001fee0d = t617;
    *(uint8_t*)0x7fff001fee0c = t618;
    *(uint8_t*)0x7fff001fee0b = t619;
    *(uint8_t*)0x7fff001fee0a = t620;
    *(uint8_t*)0x7fff001fee09 = t621;
    *(uint64_t*)0x7fff001fee08 = v3038;

    // 0x18149c9f5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t622;
    *(uint8_t*)0x7fff001fed86 = t623;
    *(uint8_t*)0x7fff001fed85 = t624;
    *(uint8_t*)0x7fff001fed84 = t625;
    *(uint8_t*)0x7fff001fed83 = t626;
    *(uint8_t*)0x7fff001fed82 = t627;
    *(uint8_t*)0x7fff001fed81 = t628;
    *(uint64_t*)0x7fff001fed80 = v3053;

    // 0x18149ca04: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3066;

    // 0x18149ca10: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t629;
    *(uint8_t*)0x7fff001fee26 = t630;
    *(uint8_t*)0x7fff001fee25 = t631;
    *(uint8_t*)0x7fff001fee24 = t632;
    *(uint8_t*)0x7fff001fee23 = t633;
    *(uint8_t*)0x7fff001fee22 = t634;
    *(uint8_t*)0x7fff001fee21 = t635;
    *(uint64_t*)0x7fff001fee20 = v3079;

    // 0x18149ca1c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t636;
    *(uint8_t*)0x7fff001fecee = t637;
    *(uint8_t*)0x7fff001feced = t638;
    *(uint8_t*)0x7fff001fecec = t639;
    *(uint8_t*)0x7fff001feceb = t640;
    *(uint8_t*)0x7fff001fecea = t641;
    *(uint8_t*)0x7fff001fece9 = t642;
    *(uint64_t*)0x7fff001fece8 = v3092;

    // 0x18149ca2b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3105;

    // 0x18149ca7a: mov qword ptr [r9 + rdi], rax
    *(uint8_t*)0x180340f5f = 0x0;
    *(uint8_t*)0x180340f5e = 0x0;
    *(uint8_t*)0x180340f5d = 0x0;
    *(uint8_t*)0x180340f5c = 0x0;
    *(uint8_t*)0x180340f5b = 0x0;
    *(uint8_t*)0x180340f5a = 0x0;
    *(uint8_t*)0x180340f59 = 0x0;
    *(uint64_t*)0x180340f58 = v3120;

    // 0x18149ca92: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3120;

    // 0x18149cabc: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x70;
    *(uint8_t*)0x7fff001fecfe = 0x37;
    *(uint8_t*)0x7fff001fecfd = 0x66;
    *(uint8_t*)0x7fff001fecfc = 0x9a;
    *(uint8_t*)0x7fff001fecfb = 0x86;
    *(uint8_t*)0x7fff001fecfa = 0x6d;
    *(uint8_t*)0x7fff001fecf9 = 0x7d;
    *(uint64_t*)0x7fff001fecf8 = v3229;

    // 0x18149cac7: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3248;

    // 0x18149cad6: cmp r11, r10
    *(bytes<0>*)<sym> = v3220;

    // 0x18149cb44: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v3428;

    // 0x18149cb4e: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x7fff001ff037 = 0xf3;
    *(uint8_t*)0x7fff001ff036 = 0x49;
    *(uint8_t*)0x7fff001ff035 = 0xcf;
    *(uint8_t*)0x7fff001ff034 = 0xb;
    *(uint8_t*)0x7fff001ff033 = 0x83;
    *(uint8_t*)0x7fff001ff032 = 0x61;
    *(uint8_t*)0x7fff001ff031 = 0x90;
    *(uint64_t*)0x7fff001ff030 = v3406;

    // 0x18149cb7a: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3051;

    // 0x18149cb84: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t643;
    *(uint8_t*)0x7fff001fee0e = t644;
    *(uint8_t*)0x7fff001fee0d = t645;
    *(uint8_t*)0x7fff001fee0c = t646;
    *(uint8_t*)0x7fff001fee0b = t647;
    *(uint8_t*)0x7fff001fee0a = t648;
    *(uint8_t*)0x7fff001fee09 = t649;
    *(uint64_t*)0x7fff001fee08 = v3512;

    // 0x18149cbd0: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x7fff001ff17f = t650;
    *(uint8_t*)0x7fff001ff17e = t651;
    *(uint8_t*)0x7fff001ff17d = t652;
    *(uint8_t*)0x7fff001ff17c = t653;
    *(uint8_t*)0x7fff001ff17b = t654;
    *(uint8_t*)0x7fff001ff17a = t655;
    *(uint8_t*)0x7fff001ff179 = t656;
    *(uint64_t*)0x7fff001ff178 = v3608;

    // 0x18149cc15: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3010;

    // 0x18149cc36: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3736;

    // 0x18149cc64: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t657;
    *(uint8_t*)0x7fff001fed0e = t658;
    *(uint8_t*)0x7fff001fed0d = t659;
    *(uint8_t*)0x7fff001fed0c = t660;
    *(uint8_t*)0x7fff001fed0b = t661;
    *(uint8_t*)0x7fff001fed0a = t662;
    *(uint8_t*)0x7fff001fed09 = t663;
    *(uint64_t*)0x7fff001fed08 = v3785;

    // 0x18149cc7f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xc2;
    *(uint8_t*)0x7fff001fed12 = 0x7a;
    *(uint8_t*)0x7fff001fed11 = 0x26;
    *(uint64_t*)0x7fff001fed10 = v3812;

    // 0x18149cc93: mov qword ptr [r9 + rdi], rsi
    *(uint64_t*)0x180320b98 = v3831;

    // 0x18149ccd4: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xbcf14ff0389cc090;

    // 0x18149ccda: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3911;

    // 0x18149cd56: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x37;
    *(uint8_t*)0x7fff001fed1a = 0x79;
    *(uint8_t*)0x7fff001fed19 = 0x61;
    *(uint64_t*)0x7fff001fed18 = v4051;

    // 0x18149cd6d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4028;

    // 0x18149cd84: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t664;
    *(uint8_t*)0x7fff001fed26 = t665;
    *(uint8_t*)0x7fff001fed25 = t666;
    *(uint8_t*)0x7fff001fed24 = t667;
    *(uint8_t*)0x7fff001fed23 = t668;
    *(uint8_t*)0x7fff001fed22 = t669;
    *(uint8_t*)0x7fff001fed21 = t670;
    *(uint64_t*)0x7fff001fed20 = v4110;

    // 0x18149cd98: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0xc8;
    *(uint8_t*)0x7fff001fed2a = 0x86;
    *(uint8_t*)0x7fff001fed29 = 0x9e;
    *(uint64_t*)0x7fff001fed28 = v4131;

    // 0x18149cdc3: mov qword ptr [r10 + rsi], r9
    *(uint8_t*)0x180320ba7 = 0x0;
    *(uint8_t*)0x180320ba6 = 0x0;
    *(uint8_t*)0x180320ba5 = 0x0;
    *(uint8_t*)0x180320ba4 = 0x0;
    *(uint8_t*)0x180320ba3 = 0xc8;
    *(uint8_t*)0x180320ba2 = 0x86;
    *(uint8_t*)0x180320ba1 = 0x9e;
    *(uint64_t*)0x180320ba0 = v4180;

    // 0x18149cdd9: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t671;
    *(uint8_t*)0x7fff001fee2e = t672;
    *(uint8_t*)0x7fff001fee2d = t673;
    *(uint8_t*)0x7fff001fee2c = t674;
    *(uint8_t*)0x7fff001fee2b = t675;
    *(uint8_t*)0x7fff001fee2a = t676;
    *(uint8_t*)0x7fff001fee29 = t677;
    *(uint64_t*)0x7fff001fee28 = v4211;

    // 0x18149cee4: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v2921;

    // 0x18149ceec: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v4531;

    // 0x18149cef4: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4546;

    // 0x18149cf39: cmp r14, rcx
    *(bytes<0>*)<sym> = t678;

    // 0x18149cf44: and ecx, ebx
    *(bytes<0>*)<sym> = t679;

    // 0x18149cf49: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t680;
    *(uint8_t*)0x7fff001fedc6 = t681;
    *(uint8_t*)0x7fff001fedc5 = t682;
    *(uint8_t*)0x7fff001fedc4 = t683;
    *(uint8_t*)0x7fff001fedc3 = t684;
    *(uint8_t*)0x7fff001fedc2 = t685;
    *(uint8_t*)0x7fff001fedc1 = t686;
    *(uint64_t*)0x7fff001fedc0 = v4650;

    // 0x18149d002: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4865;

    // 0x18149d05b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdde5cb5a57182277;

    // 0x18149d08c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5032;

    // 0x18149d174: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5314;

    // 0x18149d1be: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x71399c7ea8b97521;

    // 0x18149d1ce: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5421;

    // 0x18149d1fe: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5488;

    // 0x18149d2e8: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5756;

    // 0x18149d337: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf03ac1aa83e498c7;

    // 0x18149d349: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5868;

    // 0x18149d359: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5885;

    // 0x18149d391: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5946;

    // 0x18149d3d9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t687;
    *(uint8_t*)0x7fff001fede6 = t688;
    *(uint8_t*)0x7fff001fede5 = t689;
    *(uint8_t*)0x7fff001fede4 = t690;
    *(uint8_t*)0x7fff001fede3 = t691;
    *(uint8_t*)0x7fff001fede2 = t692;
    *(uint8_t*)0x7fff001fede1 = t693;
    *(uint64_t*)0x7fff001fede0 = v6054;

    // 0x18149d3f2: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t694;
    *(uint8_t*)0x7fff001fed9e = t695;
    *(uint8_t*)0x7fff001fed9d = t696;
    *(uint8_t*)0x7fff001fed9c = t697;
    *(uint8_t*)0x7fff001fed9b = t698;
    *(uint8_t*)0x7fff001fed9a = t699;
    *(uint8_t*)0x7fff001fed99 = t700;
    *(uint64_t*)0x7fff001fed98 = v6091;

    // 0x18149d407: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6116;

    // 0x18149d42d: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6150;

    // 0x18149d43e: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v6176;

    // 0x18149d44d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6204;

    // 0x18149d479: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t701;
    *(uint8_t*)0x7fff001fedfe = t702;
    *(uint8_t*)0x7fff001fedfd = t703;
    *(uint8_t*)0x7fff001fedfc = t704;
    *(uint8_t*)0x7fff001fedfb = t705;
    *(uint8_t*)0x7fff001fedfa = t706;
    *(uint8_t*)0x7fff001fedf9 = t707;
    *(uint64_t*)0x7fff001fedf8 = v6254;

    // 0x18149d498: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t708;
    *(uint8_t*)0x7fff001fed5e = t709;
    *(uint8_t*)0x7fff001fed5d = t710;
    *(uint8_t*)0x7fff001fed5c = t711;
    *(uint8_t*)0x7fff001fed5b = t712;
    *(uint8_t*)0x7fff001fed5a = t713;
    *(uint8_t*)0x7fff001fed59 = t714;
    *(uint64_t*)0x7fff001fed58 = v6286;

    // 0x18149d4aa: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t715;
    *(uint8_t*)0x7fff001fee0e = t716;
    *(uint8_t*)0x7fff001fee0d = t717;
    *(uint8_t*)0x7fff001fee0c = t718;
    *(uint8_t*)0x7fff001fee0b = t719;
    *(uint8_t*)0x7fff001fee0a = t720;
    *(uint8_t*)0x7fff001fee09 = t721;
    *(uint64_t*)0x7fff001fee08 = v6307;

    // 0x18149d4c2: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v6344;

    // 0x18149d4dd: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v6377;

    // 0x18149d4fc: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6412;

    // 0x18149d51b: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v6447;

    // 0x18149d55f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t722;
    *(uint8_t*)0x7fff001fed86 = t723;
    *(uint8_t*)0x7fff001fed85 = t724;
    *(uint8_t*)0x7fff001fed84 = t725;
    *(uint8_t*)0x7fff001fed83 = t726;
    *(uint8_t*)0x7fff001fed82 = t727;
    *(uint8_t*)0x7fff001fed81 = t728;
    *(uint64_t*)0x7fff001fed80 = v6514;

    // 0x18149d56a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t729;
    *(uint8_t*)0x7fff001fed56 = t730;
    *(uint8_t*)0x7fff001fed55 = t731;
    *(uint8_t*)0x7fff001fed54 = t732;
    *(uint8_t*)0x7fff001fed53 = t733;
    *(uint8_t*)0x7fff001fed52 = t734;
    *(uint8_t*)0x7fff001fed51 = t735;
    *(uint64_t*)0x7fff001fed50 = v6533;

    // 0x18149d599: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t736;
    *(uint8_t*)0x7fff001fee26 = t737;
    *(uint8_t*)0x7fff001fee25 = t738;
    *(uint8_t*)0x7fff001fee24 = t739;
    *(uint8_t*)0x7fff001fee23 = t684;
    *(uint8_t*)0x7fff001fee22 = t685;
    *(uint8_t*)0x7fff001fee21 = t686;
    *(uint64_t*)0x7fff001fee20 = v6581;

    // 0x18149d5a1: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6599;

    // 0x18149d5a8: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v6614;

    // 0x18149d5df: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t740;
    *(uint8_t*)0x7fff001fee46 = t741;
    *(uint8_t*)0x7fff001fee45 = t742;
    *(uint8_t*)0x7fff001fee44 = t743;
    *(uint8_t*)0x7fff001fee43 = t744;
    *(uint8_t*)0x7fff001fee42 = t745;
    *(uint8_t*)0x7fff001fee41 = t746;
    *(uint64_t*)0x7fff001fee40 = v6696;

    // 0x18149d5e2: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t747;
    *(uint8_t*)0x7fff001fee7e = t748;
    *(uint8_t*)0x7fff001fee7d = t749;
    *(uint8_t*)0x7fff001fee7c = t750;
    *(uint8_t*)0x7fff001fee7b = t751;
    *(uint8_t*)0x7fff001fee7a = t752;
    *(uint8_t*)0x7fff001fee79 = t753;
    *(uint64_t*)0x7fff001fee78 = v6686;

    // 0x18149d63a: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t754;
    *(uint8_t*)0x7fff001fee26 = t755;
    *(uint8_t*)0x7fff001fee25 = t756;
    *(uint8_t*)0x7fff001fee24 = t757;
    *(uint8_t*)0x7fff001fee23 = t758;
    *(uint8_t*)0x7fff001fee22 = t759;
    *(uint8_t*)0x7fff001fee21 = t760;
    *(uint64_t*)0x7fff001fee20 = v6803;

    // 0x18149d655: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6838;

    // 0x18149d693: mov qword ptr [r14 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t761;
    *(uint8_t*)0x7fff001feebe = t762;
    *(uint8_t*)0x7fff001feebd = t763;
    *(uint8_t*)0x7fff001feebc = t764;
    *(uint8_t*)0x7fff001feebb = t765;
    *(uint8_t*)0x7fff001feeba = t766;
    *(uint8_t*)0x7fff001feeb9 = t767;
    *(uint64_t*)0x7fff001feeb8 = v6938;

    // 0x18149d744: mov qword ptr [rax + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t768;
    *(uint8_t*)0x7fff001feec6 = t769;
    *(uint8_t*)0x7fff001feec5 = t770;
    *(uint8_t*)0x7fff001feec4 = t771;
    *(uint8_t*)0x7fff001feec3 = t772;
    *(uint8_t*)0x7fff001feec2 = t773;
    *(uint8_t*)0x7fff001feec1 = t774;
    *(uint64_t*)0x7fff001feec0 = v7149;

    // 0x18149d7ea: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t775;
    *(uint8_t*)0x7fff001feee6 = t776;
    *(uint8_t*)0x7fff001feee5 = t777;
    *(uint8_t*)0x7fff001feee4 = t778;
    *(uint8_t*)0x7fff001feee3 = t779;
    *(uint8_t*)0x7fff001feee2 = t780;
    *(uint8_t*)0x7fff001feee1 = t781;
    *(uint64_t*)0x7fff001feee0 = v7351;

    // 0x18149d80d: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t782;
    *(uint8_t*)0x7fff001fef0e = t783;
    *(uint8_t*)0x7fff001fef0d = t784;
    *(uint8_t*)0x7fff001fef0c = t785;
    *(uint8_t*)0x7fff001fef0b = t786;
    *(uint8_t*)0x7fff001fef0a = t787;
    *(uint8_t*)0x7fff001fef09 = t788;
    *(uint64_t*)0x7fff001fef08 = v7412;

    // 0x18149d855: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t789;
    *(uint8_t*)0x7fff001fef36 = t790;
    *(uint8_t*)0x7fff001fef35 = t791;
    *(uint8_t*)0x7fff001fef34 = t792;
    *(uint8_t*)0x7fff001fef33 = t793;
    *(uint8_t*)0x7fff001fef32 = t794;
    *(uint8_t*)0x7fff001fef31 = t795;
    *(uint64_t*)0x7fff001fef30 = v7513;

    // 0x18149d865: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t796;
    *(uint8_t*)0x7fff001fef7e = t797;
    *(uint8_t*)0x7fff001fef7d = t798;
    *(uint8_t*)0x7fff001fef7c = t799;
    *(uint8_t*)0x7fff001fef7b = t800;
    *(uint8_t*)0x7fff001fef7a = t801;
    *(uint8_t*)0x7fff001fef79 = t802;
    *(uint64_t*)0x7fff001fef78 = v7534;

    // 0x18149d88d: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t803;
    *(uint8_t*)0x7fff001fefb6 = t804;
    *(uint8_t*)0x7fff001fefb5 = t805;
    *(uint8_t*)0x7fff001fefb4 = t806;
    *(uint8_t*)0x7fff001fefb3 = t807;
    *(uint8_t*)0x7fff001fefb2 = t808;
    *(uint8_t*)0x7fff001fefb1 = t809;
    *(uint64_t*)0x7fff001fefb0 = v7579;

    // 0x18149d8aa: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7608;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t810;
    *(uint8_t*)0x7fff001feff6 = t811;
    *(uint8_t*)0x7fff001feff5 = t812;
    *(uint8_t*)0x7fff001feff4 = t813;
    *(uint8_t*)0x7fff001feff3 = t814;
    *(uint8_t*)0x7fff001feff2 = t815;
    *(uint8_t*)0x7fff001feff1 = t816;
    *(uint64_t*)0x7fff001feff0 = v7769;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t817;
    *(uint8_t*)0x7fff001fefee = t818;
    *(uint8_t*)0x7fff001fefed = t819;
    *(uint8_t*)0x7fff001fefec = t820;
    *(uint8_t*)0x7fff001fefeb = t821;
    *(uint8_t*)0x7fff001fefea = t822;
    *(uint8_t*)0x7fff001fefe9 = t823;
    *(uint64_t*)0x7fff001fefe8 = v7727;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t824;
    *(uint8_t*)0x7fff001fefe6 = t825;
    *(uint8_t*)0x7fff001fefe5 = t826;
    *(uint8_t*)0x7fff001fefe4 = t827;
    *(uint8_t*)0x7fff001fefe3 = t828;
    *(uint8_t*)0x7fff001fefe2 = t829;
    *(uint8_t*)0x7fff001fefe1 = t830;
    *(uint64_t*)0x7fff001fefe0 = v7761;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7755;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t831;
    *(uint8_t*)0x7fff001fee4e = t832;
    *(uint8_t*)0x7fff001fee4d = t833;
    *(uint8_t*)0x7fff001fee4c = t834;
    *(uint8_t*)0x7fff001fee4b = t835;
    *(uint8_t*)0x7fff001fee4a = t836;
    *(uint8_t*)0x7fff001fee49 = t837;
    *(uint64_t*)0x7fff001fee48 = v7926;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t838;
    *(uint8_t*)0x7fff001fee36 = t839;
    *(uint8_t*)0x7fff001fee35 = t840;
    *(uint8_t*)0x7fff001fee34 = t841;
    *(uint8_t*)0x7fff001fee33 = t842;
    *(uint8_t*)0x7fff001fee32 = t843;
    *(uint8_t*)0x7fff001fee31 = t844;
    *(uint64_t*)0x7fff001fee30 = v7921;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t845;
    *(uint8_t*)0x7fff001fee2e = t846;
    *(uint8_t*)0x7fff001fee2d = t847;
    *(uint8_t*)0x7fff001fee2c = t848;
    *(uint8_t*)0x7fff001fee2b = t849;
    *(uint8_t*)0x7fff001fee2a = t850;
    *(uint8_t*)0x7fff001fee29 = t851;
    *(uint64_t*)0x7fff001fee28 = t146;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t852;
    *(uint8_t*)0x7fff001fee56 = t853;
    *(uint8_t*)0x7fff001fee55 = t854;
    *(uint8_t*)0x7fff001fee54 = t855;
    *(uint8_t*)0x7fff001fee53 = t856;
    *(uint8_t*)0x7fff001fee52 = t857;
    *(uint8_t*)0x7fff001fee51 = t851;
    *(uint64_t*)0x7fff001fee50 = v7984;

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
    *(uint8_t*)0x7fff001fee7f = t858;
    *(uint8_t*)0x7fff001fee7e = t859;
    *(uint8_t*)0x7fff001fee7d = t860;
    *(uint8_t*)0x7fff001fee7c = t861;
    *(uint8_t*)0x7fff001fee7b = t862;
    *(uint8_t*)0x7fff001fee7a = t863;
    *(uint8_t*)0x7fff001fee79 = t864;
    *(uint64_t*)0x7fff001fee78 = v7733;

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
    *(uint8_t*)0x7fff001fee2f = t865;
    *(uint8_t*)0x7fff001fee2e = t866;
    *(uint8_t*)0x7fff001fee2d = t867;
    *(uint8_t*)0x7fff001fee2c = t868;
    *(uint8_t*)0x7fff001fee2b = t869;
    *(uint8_t*)0x7fff001fee2a = t870;
    *(uint8_t*)0x7fff001fee29 = t871;
    *(uint64_t*)0x7fff001fee28 = v7998;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t872;
    *(uint8_t*)0x7fff001fee26 = t873;
    *(uint8_t*)0x7fff001fee25 = t874;
    *(uint8_t*)0x7fff001fee24 = t875;
    *(uint8_t*)0x7fff001fee23 = t876;
    *(uint8_t*)0x7fff001fee22 = t877;
    *(uint8_t*)0x7fff001fee21 = t878;
    *(uint64_t*)0x7fff001fee20 = v7923;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8109;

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
    *(uint8_t*)0x7fff001feebf = t879;
    *(uint8_t*)0x7fff001feebe = t880;
    *(uint8_t*)0x7fff001feebd = t881;
    *(uint8_t*)0x7fff001feebc = t882;
    *(uint8_t*)0x7fff001feebb = t883;
    *(uint8_t*)0x7fff001feeba = t884;
    *(uint8_t*)0x7fff001feeb9 = t885;
    *(uint64_t*)0x7fff001feeb8 = v7904;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t886;
    *(uint8_t*)0x7fff001feec6 = t887;
    *(uint8_t*)0x7fff001feec5 = t888;
    *(uint8_t*)0x7fff001feec4 = t889;
    *(uint8_t*)0x7fff001feec3 = t890;
    *(uint8_t*)0x7fff001feec2 = t891;
    *(uint8_t*)0x7fff001feec1 = t892;
    *(uint64_t*)0x7fff001feec0 = v7889;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t893;
    *(uint8_t*)0x7fff001feece = t894;
    *(uint8_t*)0x7fff001feecd = t895;
    *(uint8_t*)0x7fff001feecc = t896;
    *(uint8_t*)0x7fff001feecb = t897;
    *(uint8_t*)0x7fff001feeca = t898;
    *(uint8_t*)0x7fff001feec9 = t899;
    *(uint64_t*)0x7fff001feec8 = v7919;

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
    *(uint8_t*)0x7fff001feee7 = t900;
    *(uint8_t*)0x7fff001feee6 = t901;
    *(uint8_t*)0x7fff001feee5 = t902;
    *(uint8_t*)0x7fff001feee4 = t903;
    *(uint8_t*)0x7fff001feee3 = t904;
    *(uint8_t*)0x7fff001feee2 = t905;
    *(uint8_t*)0x7fff001feee1 = t906;
    *(uint64_t*)0x7fff001feee0 = v7749;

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
    *(uint8_t*)0x7fff001feeff = t907;
    *(uint8_t*)0x7fff001feefe = t908;
    *(uint8_t*)0x7fff001feefd = t909;
    *(uint8_t*)0x7fff001feefc = t910;
    *(uint8_t*)0x7fff001feefb = t911;
    *(uint8_t*)0x7fff001feefa = t912;
    *(uint8_t*)0x7fff001feef9 = t913;
    *(uint64_t*)0x7fff001feef8 = v7753;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t914;
    *(uint8_t*)0x7fff001fee36 = t915;
    *(uint8_t*)0x7fff001fee35 = t916;
    *(uint8_t*)0x7fff001fee34 = t917;
    *(uint8_t*)0x7fff001fee33 = t918;
    *(uint8_t*)0x7fff001fee32 = t919;
    *(uint8_t*)0x7fff001fee31 = t920;
    *(uint64_t*)0x7fff001fee30 = v8125;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8273;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t921;
    *(uint8_t*)0x7fff001fef0e = t922;
    *(uint8_t*)0x7fff001fef0d = t923;
    *(uint8_t*)0x7fff001fef0c = t924;
    *(uint8_t*)0x7fff001fef0b = t925;
    *(uint8_t*)0x7fff001fef0a = t926;
    *(uint8_t*)0x7fff001fef09 = t927;
    *(uint64_t*)0x7fff001fef08 = v7755;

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
    *(uint8_t*)0x7fff001fef37 = t928;
    *(uint8_t*)0x7fff001fef36 = t929;
    *(uint8_t*)0x7fff001fef35 = t930;
    *(uint8_t*)0x7fff001fef34 = t931;
    *(uint8_t*)0x7fff001fef33 = t932;
    *(uint8_t*)0x7fff001fef32 = t933;
    *(uint8_t*)0x7fff001fef31 = t934;
    *(uint64_t*)0x7fff001fef30 = v8122;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7763;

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
    *(uint8_t*)0x7fff001fef67 = t935;
    *(uint8_t*)0x7fff001fef66 = t936;
    *(uint8_t*)0x7fff001fef65 = t937;
    *(uint8_t*)0x7fff001fef64 = t938;
    *(uint8_t*)0x7fff001fef63 = t939;
    *(uint8_t*)0x7fff001fef62 = t940;
    *(uint8_t*)0x7fff001fef61 = t941;
    *(uint64_t*)0x7fff001fef60 = v7929;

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
    *(uint8_t*)0x7fff001fef7f = t942;
    *(uint8_t*)0x7fff001fef7e = t943;
    *(uint8_t*)0x7fff001fef7d = t944;
    *(uint8_t*)0x7fff001fef7c = t945;
    *(uint8_t*)0x7fff001fef7b = t946;
    *(uint8_t*)0x7fff001fef7a = t947;
    *(uint8_t*)0x7fff001fef79 = t948;
    *(uint64_t*)0x7fff001fef78 = v7773;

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
    *(uint8_t*)0x7fff001fefb7 = t949;
    *(uint8_t*)0x7fff001fefb6 = t950;
    *(uint8_t*)0x7fff001fefb5 = t951;
    *(uint8_t*)0x7fff001fefb4 = t952;
    *(uint8_t*)0x7fff001fefb3 = t953;
    *(uint8_t*)0x7fff001fefb2 = t954;
    *(uint8_t*)0x7fff001fefb1 = t955;
    *(uint64_t*)0x7fff001fefb0 = v8286;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t956;
    *(uint8_t*)0x7fff001fefbe = t957;
    *(uint8_t*)0x7fff001fefbd = t958;
    *(uint8_t*)0x7fff001fefbc = t959;
    *(uint8_t*)0x7fff001fefbb = t960;
    *(uint8_t*)0x7fff001fefba = t961;
    *(uint8_t*)0x7fff001fefb9 = t962;
    *(uint64_t*)0x7fff001fefb8 = v7783;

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
    *(uint8_t*)0x7fff001fefd7 = t963;
    *(uint8_t*)0x7fff001fefd6 = t964;
    *(uint8_t*)0x7fff001fefd5 = t965;
    *(uint8_t*)0x7fff001fefd4 = t966;
    *(uint8_t*)0x7fff001fefd3 = t967;
    *(uint8_t*)0x7fff001fefd2 = t968;
    *(uint8_t*)0x7fff001fefd1 = t969;
    *(uint64_t*)0x7fff001fefd0 = v7841;

    // 0x180400abc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8552;

    // 0x180021590: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8585;

    // 0x1800215a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8606;

    // 0x181174dc9: push rbp
    *(uint8_t*)0x7fff001fee37 = t956;
    *(uint8_t*)0x7fff001fee36 = t957;
    *(uint8_t*)0x7fff001fee35 = t958;
    *(uint8_t*)0x7fff001fee34 = t959;
    *(uint8_t*)0x7fff001fee33 = t960;
    *(uint8_t*)0x7fff001fee32 = t961;
    *(uint8_t*)0x7fff001fee31 = t962;
    *(uint64_t*)0x7fff001fee30 = v7783;

    // 0x181174df8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x93e7d6fda1f74137;

    // 0x181174dff: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v8697;

    // 0x181174e10: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x93e7d6fda1f74138;

    // 0x181174e4b: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x769583cdc9ea546a;

    // 0x181174e7e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8783;

    // 0x181174e8e: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x53384e7e63f3eadc;

    // 0x181174ec3: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v8858;

    // 0x181174eed: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v8729;

    // 0x181174f5c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v9088;

    // 0x181175083: cmp r15, rcx
    *(bytes<0>*)<sym> = t970;

    // 0x18117508e: and eax, r10d
    *(bytes<0>*)<sym> = t971;

    // 0x181175091: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t972;
    *(uint8_t*)0x7fff001fedc6 = t973;
    *(uint8_t*)0x7fff001fedc5 = t974;
    *(uint8_t*)0x7fff001fedc4 = t975;
    *(uint8_t*)0x7fff001fedc3 = t976;
    *(uint8_t*)0x7fff001fedc2 = t977;
    *(uint8_t*)0x7fff001fedc1 = t978;
    *(uint64_t*)0x7fff001fedc0 = v9449;

    // 0x1811750f7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9575;

    // 0x181175121: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9630;

    // 0x181175166: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9717;

    // 0x181175196: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v8667;

    // 0x1811751a0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xf;
    *(uint8_t*)0x7fff001fedee = 0xf0;
    *(uint8_t*)0x7fff001feded = 0xf3;
    *(uint8_t*)0x7fff001fedec = 0x82;
    *(uint8_t*)0x7fff001fedeb = 0x84;
    *(uint8_t*)0x7fff001fedea = 0x59;
    *(uint8_t*)0x7fff001fede9 = 0xa5;
    *(uint64_t*)0x7fff001fede8 = v9790;

    // 0x1811751a8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t979;
    *(uint8_t*)0x7fff001fed6e = t980;
    *(uint8_t*)0x7fff001fed6d = t981;
    *(uint8_t*)0x7fff001fed6c = t982;
    *(uint8_t*)0x7fff001fed6b = t983;
    *(uint8_t*)0x7fff001fed6a = t984;
    *(uint8_t*)0x7fff001fed69 = t985;
    *(uint64_t*)0x7fff001fed68 = v9803;

    // 0x1811751b6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t986;
    *(uint8_t*)0x7fff001fed7e = t987;
    *(uint8_t*)0x7fff001fed7d = t988;
    *(uint8_t*)0x7fff001fed7c = t989;
    *(uint8_t*)0x7fff001fed7b = t990;
    *(uint8_t*)0x7fff001fed7a = t991;
    *(uint8_t*)0x7fff001fed79 = t992;
    *(uint64_t*)0x7fff001fed78 = v9816;

    // 0x1811751cb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v9831;

    // 0x1811751d6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t993;
    *(uint8_t*)0x7fff001fed56 = t994;
    *(uint8_t*)0x7fff001fed55 = t995;
    *(uint8_t*)0x7fff001fed54 = t996;
    *(uint8_t*)0x7fff001fed53 = t997;
    *(uint8_t*)0x7fff001fed52 = t998;
    *(uint8_t*)0x7fff001fed51 = t999;
    *(uint64_t*)0x7fff001fed50 = v9844;

    // 0x1811751e4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v9857;

    // 0x1811751ef: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t1000;
    *(uint8_t*)0x7fff001fed76 = t1001;
    *(uint8_t*)0x7fff001fed75 = t1002;
    *(uint8_t*)0x7fff001fed74 = t1003;
    *(uint8_t*)0x7fff001fed73 = t1004;
    *(uint8_t*)0x7fff001fed72 = t1005;
    *(uint8_t*)0x7fff001fed71 = t1006;
    *(uint64_t*)0x7fff001fed70 = v9870;

    // 0x1811751fd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t1007;
    *(uint8_t*)0x7fff001fed86 = t1008;
    *(uint8_t*)0x7fff001fed85 = t1009;
    *(uint8_t*)0x7fff001fed84 = t1010;
    *(uint8_t*)0x7fff001fed83 = t1011;
    *(uint8_t*)0x7fff001fed82 = t1012;
    *(uint8_t*)0x7fff001fed81 = t1013;
    *(uint64_t*)0x7fff001fed80 = v9883;

    // 0x181175211: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t1014;
    *(uint8_t*)0x7fff001fed5e = t1015;
    *(uint8_t*)0x7fff001fed5d = t1016;
    *(uint8_t*)0x7fff001fed5c = t1017;
    *(uint8_t*)0x7fff001fed5b = t1018;
    *(uint8_t*)0x7fff001fed5a = t1019;
    *(uint8_t*)0x7fff001fed59 = t1020;
    *(uint64_t*)0x7fff001fed58 = v8860;

    // 0x181175218: mov qword ptr [rcx + r8], rsi
    *(uint8_t*)0x180320b9f = t1014;
    *(uint8_t*)0x180320b9e = t1015;
    *(uint8_t*)0x180320b9d = t1016;
    *(uint8_t*)0x180320b9c = t1017;
    *(uint8_t*)0x180320b9b = t1018;
    *(uint8_t*)0x180320b9a = t1019;
    *(uint8_t*)0x180320b99 = t1020;
    *(uint64_t*)0x180320b98 = v8860;

    // 0x181175237: cmp r13, rax
    *(bytes<0>*)<sym> = t1021;

    // 0x18117523e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9971;

    // 0x181175248: movzx eax, r12b
    *(bytes<0>*)<sym> = t1022;
    *(bytes<0>*)<sym> = t1023;

    // 0x181175271: and r14d, eax
    *(bytes<0>*)<sym> = t1024;

    // 0x181175274: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t1025;
    *(uint8_t*)0x7fff001fed96 = t1026;
    *(uint8_t*)0x7fff001fed95 = t1027;
    *(uint8_t*)0x7fff001fed94 = t1028;
    *(uint8_t*)0x7fff001fed93 = t1029;
    *(uint8_t*)0x7fff001fed92 = t1030;
    *(uint8_t*)0x7fff001fed91 = t1031;
    *(uint64_t*)0x7fff001fed90 = v10033;

    // 0x181175285: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t1032;
    *(uint8_t*)0x7fff001fed66 = t1033;
    *(uint8_t*)0x7fff001fed65 = t1034;
    *(uint8_t*)0x7fff001fed64 = t1035;
    *(uint8_t*)0x7fff001fed63 = t1036;
    *(uint8_t*)0x7fff001fed62 = t1037;
    *(uint8_t*)0x7fff001fed61 = t1038;
    *(uint64_t*)0x7fff001fed60 = v10062;

    // 0x181175359: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v9001;

    // 0x181175371: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10341;

    // 0x1811753c1: cmp r11, rax
    *(bytes<0>*)<sym> = t1039;

    // 0x1811753ef: movzx ecx, sil
    *(bytes<0>*)<sym> = t1040;
    *(bytes<0>*)<sym> = t1041;

    // 0x1811753f3: and r8d, ecx
    *(bytes<0>*)<sym> = t1042;

    // 0x1811753f6: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t1043;
    *(uint8_t*)0x7fff001fede6 = t1044;
    *(uint8_t*)0x7fff001fede5 = t1045;
    *(uint8_t*)0x7fff001fede4 = t1046;
    *(uint8_t*)0x7fff001fede3 = t1047;
    *(uint8_t*)0x7fff001fede2 = t1048;
    *(uint8_t*)0x7fff001fede1 = t1049;
    *(uint64_t*)0x7fff001fede0 = v10498;

    // 0x181175404: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t1050;
    *(uint8_t*)0x7fff001fedbe = t1051;
    *(uint8_t*)0x7fff001fedbd = t1052;
    *(uint8_t*)0x7fff001fedbc = t1053;
    *(uint8_t*)0x7fff001fedbb = t1054;
    *(uint8_t*)0x7fff001fedba = t1055;
    *(uint8_t*)0x7fff001fedb9 = t1056;
    *(uint64_t*)0x7fff001fedb8 = v10527;

    // 0x1811754e8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10793;

    // 0x181175533: cmp r15, rax
    *(bytes<0>*)<sym> = t1057;

    // 0x181175547: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0xc8;
    *(uint8_t*)0x7fff001fee0a = 0x86;
    *(uint8_t*)0x7fff001fee09 = 0x9e;
    *(uint64_t*)0x7fff001fee08 = v10898;

    // 0x181175553: movzx eax, r14b
    *(bytes<0>*)<sym> = t1058;
    *(bytes<0>*)<sym> = t1059;

    // 0x181175557: and ecx, eax
    *(bytes<0>*)<sym> = t1060;

    // 0x1811755c5: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t1061;
    *(uint8_t*)0x7fff001fedb6 = t1062;
    *(uint8_t*)0x7fff001fedb5 = t1063;
    *(uint8_t*)0x7fff001fedb4 = t1064;
    *(uint8_t*)0x7fff001fedb3 = t1065;
    *(uint8_t*)0x7fff001fedb2 = t1066;
    *(uint8_t*)0x7fff001fedb1 = t1067;
    *(uint64_t*)0x7fff001fedb0 = v10927;

    // 0x1811755cf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1068;
    *(uint8_t*)0x7fff001feda6 = t1069;
    *(uint8_t*)0x7fff001feda5 = t1070;
    *(uint8_t*)0x7fff001feda4 = t1071;
    *(uint8_t*)0x7fff001feda3 = t1072;
    *(uint8_t*)0x7fff001feda2 = t1073;
    *(uint8_t*)0x7fff001feda1 = t1074;
    *(uint64_t*)0x7fff001feda0 = v11076;

    // 0x1811755fb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1075;
    *(uint8_t*)0x7fff001fedf6 = t1076;
    *(uint8_t*)0x7fff001fedf5 = t1077;
    *(uint8_t*)0x7fff001fedf4 = t1078;
    *(uint8_t*)0x7fff001fedf3 = t1079;
    *(uint8_t*)0x7fff001fedf2 = t1080;
    *(uint8_t*)0x7fff001fedf1 = t1081;
    *(uint64_t*)0x7fff001fedf0 = v11132;

    // 0x181175610: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0xf7;
    *(uint8_t*)0x7fff001fedad = 0xe4;
    *(uint8_t*)0x7fff001fedac = 0xe0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x6e;
    *(uint8_t*)0x7fff001feda9 = 0x5a;
    *(uint64_t*)0x7fff001feda8 = v11154;

    // 0x181175624: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xa6;
    *(uint8_t*)0x7fff001fedfe = 0x45;
    *(uint8_t*)0x7fff001fedfd = 0x1b;
    *(uint8_t*)0x7fff001fedfc = 0x4a;
    *(uint8_t*)0x7fff001fedfb = 0xc1;
    *(uint8_t*)0x7fff001fedfa = 0xa6;
    *(uint8_t*)0x7fff001fedf9 = 0xfb;
    *(uint64_t*)0x7fff001fedf8 = v11174;

    // 0x18117564e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1082;
    *(uint8_t*)0x7fff001fee06 = t1083;
    *(uint8_t*)0x7fff001fee05 = t1084;
    *(uint8_t*)0x7fff001fee04 = t1085;
    *(uint8_t*)0x7fff001fee03 = t1086;
    *(uint8_t*)0x7fff001fee02 = t1087;
    *(uint8_t*)0x7fff001fee01 = t1088;
    *(uint64_t*)0x7fff001fee00 = v11240;

    // 0x181175676: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t1089;
    *(uint8_t*)0x7fff001fee16 = t1090;
    *(uint8_t*)0x7fff001fee15 = t1091;
    *(uint8_t*)0x7fff001fee14 = t1092;
    *(uint8_t*)0x7fff001fee13 = t1093;
    *(uint8_t*)0x7fff001fee12 = t1094;
    *(uint8_t*)0x7fff001fee11 = t1095;
    *(uint64_t*)0x7fff001fee10 = v11276;

    // 0x181175695: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t1096;
    *(uint8_t*)0x7fff001fee1e = t1097;
    *(uint8_t*)0x7fff001fee1d = t1098;
    *(uint8_t*)0x7fff001fee1c = t1099;
    *(uint8_t*)0x7fff001fee1b = t1100;
    *(uint8_t*)0x7fff001fee1a = t1101;
    *(uint8_t*)0x7fff001fee19 = t1102;
    *(uint64_t*)0x7fff001fee18 = v11311;

    // 0x1811756ad: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t1103;
    *(uint8_t*)0x7fff001fee2e = t1104;
    *(uint8_t*)0x7fff001fee2d = t1105;
    *(uint8_t*)0x7fff001fee2c = t1106;
    *(uint8_t*)0x7fff001fee2b = t1107;
    *(uint8_t*)0x7fff001fee2a = t1108;
    *(uint8_t*)0x7fff001fee29 = t1109;
    *(uint64_t*)0x7fff001fee28 = v11344;

    // 0x1811756bb: movzx eax, al
    *(bytes<0>*)<sym> = t1110;
    *(bytes<0>*)<sym> = t1111;

    // 0x1811756cc: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = t1112;
    *(uint8_t*)0x7fff001fee46 = t1113;
    *(uint8_t*)0x7fff001fee45 = t1114;
    *(uint8_t*)0x7fff001fee44 = t1115;
    *(uint8_t*)0x7fff001fee43 = t1116;
    *(uint8_t*)0x7fff001fee42 = t1117;
    *(uint8_t*)0x7fff001fee41 = t1118;
    *(uint64_t*)0x7fff001fee40 = v11084;

    // 0x1811756d2: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t1119;
    *(uint8_t*)0x7fff001fee7e = t1120;
    *(uint8_t*)0x7fff001fee7d = t1121;
    *(uint8_t*)0x7fff001fee7c = t1122;
    *(uint8_t*)0x7fff001fee7b = t1123;
    *(uint8_t*)0x7fff001fee7a = t1124;
    *(uint8_t*)0x7fff001fee79 = t1125;
    *(uint64_t*)0x7fff001fee78 = v11408;

    // 0x181175733: mov qword ptr [r14 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t1126;
    *(uint8_t*)0x7fff001feebe = t1127;
    *(uint8_t*)0x7fff001feebd = t1128;
    *(uint8_t*)0x7fff001feebc = t1129;
    *(uint8_t*)0x7fff001feebb = t1130;
    *(uint8_t*)0x7fff001feeba = t1131;
    *(uint8_t*)0x7fff001feeb9 = t1132;
    *(uint64_t*)0x7fff001feeb8 = v11529;

    // 0x181175791: mov qword ptr [r14 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t1133;
    *(uint8_t*)0x7fff001feec6 = t1134;
    *(uint8_t*)0x7fff001feec5 = t1135;
    *(uint8_t*)0x7fff001feec4 = t1136;
    *(uint8_t*)0x7fff001feec3 = t1137;
    *(uint8_t*)0x7fff001feec2 = t1138;
    *(uint8_t*)0x7fff001feec1 = t1139;
    *(uint64_t*)0x7fff001feec0 = v11650;

    // 0x1811757de: mov qword ptr [r14 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t1140;
    *(uint8_t*)0x7fff001feee6 = t1141;
    *(uint8_t*)0x7fff001feee5 = t1142;
    *(uint8_t*)0x7fff001feee4 = t1143;
    *(uint8_t*)0x7fff001feee3 = t1144;
    *(uint8_t*)0x7fff001feee2 = t1145;
    *(uint8_t*)0x7fff001feee1 = t1146;
    *(uint64_t*)0x7fff001feee0 = v11749;

    // 0x1811758ad: mov qword ptr [r14 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t1147;
    *(uint8_t*)0x7fff001fef0e = t1148;
    *(uint8_t*)0x7fff001fef0d = t1149;
    *(uint8_t*)0x7fff001fef0c = t1150;
    *(uint8_t*)0x7fff001fef0b = t1151;
    *(uint8_t*)0x7fff001fef0a = t1152;
    *(uint8_t*)0x7fff001fef09 = t1153;
    *(uint64_t*)0x7fff001fef08 = v12003;

    // 0x181175900: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t1154;
    *(uint8_t*)0x7fff001fef36 = t1155;
    *(uint8_t*)0x7fff001fef35 = t1156;
    *(uint8_t*)0x7fff001fef34 = t1157;
    *(uint8_t*)0x7fff001fef33 = t1158;
    *(uint8_t*)0x7fff001fef32 = t1159;
    *(uint8_t*)0x7fff001fef31 = t1160;
    *(uint64_t*)0x7fff001fef30 = v12108;

    // 0x181175931: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1161;
    *(uint8_t*)0x7fff001fefb6 = t1162;
    *(uint8_t*)0x7fff001fefb5 = t1163;
    *(uint8_t*)0x7fff001fefb4 = t1164;
    *(uint8_t*)0x7fff001fefb3 = t1165;
    *(uint8_t*)0x7fff001fefb2 = t1166;
    *(uint8_t*)0x7fff001fefb1 = t1167;
    *(uint64_t*)0x7fff001fefb0 = v12152;

    // 0x181175948: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1168;
    *(uint8_t*)0x7fff001fefde = t1169;
    *(uint8_t*)0x7fff001fefdd = t1170;
    *(uint8_t*)0x7fff001fefdc = t1171;
    *(uint8_t*)0x7fff001fefdb = t1172;
    *(uint8_t*)0x7fff001fefda = t1173;
    *(uint8_t*)0x7fff001fefd9 = t1174;
    *(uint64_t*)0x7fff001fefd8 = v12177;

    // 0x181175959: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12196;

    // 0x18117596a: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v12209;

    // 0x181175986: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1175;
    *(uint8_t*)0x7fff001feff6 = t1176;
    *(uint8_t*)0x7fff001feff5 = t1177;
    *(uint8_t*)0x7fff001feff4 = t1178;
    *(uint8_t*)0x7fff001feff3 = t1179;
    *(uint8_t*)0x7fff001feff2 = t1180;
    *(uint8_t*)0x7fff001feff1 = t1181;
    *(uint64_t*)0x7fff001feff0 = v12232;

    // 0x1803f7335: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x1803f733a;

    // 0x1803f7342: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x1803f7347;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t1182;
    *(uint8_t*)0x7fff001feff6 = t1183;
    *(uint8_t*)0x7fff001feff5 = t1184;
    *(uint8_t*)0x7fff001feff4 = t1185;
    *(uint8_t*)0x7fff001feff3 = t1186;
    *(uint8_t*)0x7fff001feff2 = t1187;
    *(uint8_t*)0x7fff001feff1 = t1188;
    *(uint64_t*)0x7fff001feff0 = v12401;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t1189;
    *(uint8_t*)0x7fff001fefee = t1190;
    *(uint8_t*)0x7fff001fefed = t1191;
    *(uint8_t*)0x7fff001fefec = t1192;
    *(uint8_t*)0x7fff001fefeb = t1193;
    *(uint8_t*)0x7fff001fefea = t1194;
    *(uint8_t*)0x7fff001fefe9 = t1195;
    *(uint64_t*)0x7fff001fefe8 = v12359;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1196;
    *(uint8_t*)0x7fff001fefe6 = t1197;
    *(uint8_t*)0x7fff001fefe5 = t1198;
    *(uint8_t*)0x7fff001fefe4 = t1199;
    *(uint8_t*)0x7fff001fefe3 = t1200;
    *(uint8_t*)0x7fff001fefe2 = t1201;
    *(uint8_t*)0x7fff001fefe1 = t1202;
    *(uint64_t*)0x7fff001fefe0 = v12393;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v12387;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t1203;
```
