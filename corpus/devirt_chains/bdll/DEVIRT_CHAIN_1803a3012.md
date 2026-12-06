# Devirtualized pseudocode — chain bdll_1803a3012

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a3012` |
| seed | `0xa5cc91c4bc61c192` |
| insns_emulated | `4370` |
| expected_insns | `5357` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb92d03ea3cd45de6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1839 |
| raw mem_writes | 6328 |
| stmts after lifting | 3557 |
| constant-only writes before fold | 1727 |
| constant-only writes after fold  | 1727 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 1237 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xb92d03ea3cd44b94
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef18
   rip = 0xb92d03ea3cd45de8
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2059), 0x0)
    t2 = concat(extract<63:8>(v2059), 0x1)
    t3 = (v4086 ^ v4084)
    t4 = (v4088 * v4084)
    t5 = (v4099 >> 0x3c)
    t6 = (v4108 >> 0x20)
    t7 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
    t8 = (v4126 ^ v4124)
    t9 = (v4128 * v4124)
   t10 = (v4139 >> 0x3c)
   t11 = (v4148 >> 0x20)
   t12 = (v4150 >> (zext<64>(extract<7:0>(v4141)) & 0x3f))
   t13 = (v4117 ^ v4095)
   t14 = (v4164 * v4084)
   t15 = (v4157 ^ v4135)
   t16 = (v4175 * v4124)
   t17 = (v4182 ^ v4171)
   t18 = concat(0x0, ((v4246 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4250)
   t20 = (v4260 ^ v4258)
   t21 = (v4262 * v4258)
   t22 = (v4273 >> 0x3c)
   t23 = (v4282 >> 0x20)
   t24 = (v4284 >> (zext<64>(extract<7:0>(v4275)) & 0x3f))
   t25 = (v4291 ^ v4269)
   t26 = (v4298 * v4258)
   t27 = (v4305 ^ v4171)
   t28 = concat(0x0, ((v4331 == 1) ? 0x1 : 0x0))
   t29 = (v4337 ^ v4335)
   t30 = (v4339 * v4335)
   t31 = (v4350 >> 0x3c)
   t32 = (v4359 >> 0x20)
   t33 = (v4361 >> (zext<64>(extract<7:0>(v4352)) & 0x3f))
   t34 = (v4368 ^ v4346)
   t35 = (v4375 * v4335)
   t36 = (v4382 ^ v4171)
   t37 = concat(0x0, ((v4401 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4407)
   t39 = zext<?>(v4415)
   t40 = (v3135 ^ v4436)
   t41 = (v4438 * v4436)
   t42 = (v4449 >> 0x3c)
   t43 = (v4458 >> 0x20)
   t44 = (v4460 >> (zext<64>(extract<7:0>(v4451)) & 0x3f))
   t45 = (v4467 ^ v4445)
   t46 = (v4474 * v4436)
   t47 = (v4481 ^ v4171)
   t48 = (v4511 - v4503)
   t49 = (v4521 + v4513)
   t50 = (v4523 * v4423)
   t51 = (v4531 + v4503)
   t52 = (v4665 - v4575)
   t53 = (v4975 - v4575)
   t54 = (v4977 - v4688)
   t55 = (v4993 + v4985)
   t56 = (v5205 + v4575)
   t57 = (v5215 - v5207)
   t58 = (v5419 - v4575)
   t59 = (v5421 - v4688)
   t60 = (v5437 - v5238)
   t61 = (v5453 + v5445)
   t62 = (v5207 + v3014)
   t63 = (v5463 + v5238)
   t64 = (v5471 + v5483)
   t65 = (v5485 + v5479)
   t66 = zext<?>(v5536)
   t67 = (v5557 >> 0x16)
   t68 = zext<?>(v5584)
   t69 = zext<?>(v5587)
   t70 = zext<?>(v5595)
   t71 = zext<?>(v5605)
   t72 = zext<?>(v5613)
   t73 = zext<?>(v5622)
   t74 = (v5630 >> 0x17)
   t75 = zext<?>(v5648)
   t76 = zext<?>(v5651)
   t77 = zext<?>(v5703)
   t78 = zext<?>(v5729)
   t79 = zext<?>(v5745)
   t80 = zext<?>(v5754)
   t81 = (v5746 << 0x17)
   t82 = (v5623 | v5762)
   t83 = (v5516 >> 0x2d)
   t84 = (v5801 >> 0x2e)
   t85 = concat(0x0, (((~(v5828) & ~(v5832)) == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5867)
   t87 = zext<?>(v5946)
   t88 = zext<?>(v5963)
   t89 = (v5980 & v5769)
   t90 = zext<?>(v5989)
   t91 = (v5990 << 0x2e)
   t92 = (v5982 | v5998)
   t93 = (v6059 - v6005)
   t94 = (v6057 >> 0x25)
   t95 = (v6069 + v6005)
   t96 = (v6095 & v6130)
   t97 = (v6085 & v6130)
   t98 = (v6146 & v6130)
   t99 = (v6087 + v6155)
  t100 = (v6097 >> 0x26)
  t101 = concat(0x0, (((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6196)
  t103 = (v6157 & v6130)
  t104 = zext<?>(v6220)
  t105 = zext<?>(v6263)
  t106 = zext<?>(v6272)
  t107 = (v6273 << 0x26)
  t108 = (v6281 | v6205)
  t109 = (v6295 * v6297)
  t110 = (v6297 - v6288)
  t111 = (v6288 + v6315)
  t112 = (v6338 - v6330)
  t113 = (v6348 * v6350)
  t114 = (v6005 - v6330)
  t115 = (v6356 - v6352)
  t116 = (v6340 - v6352)
  t117 = (v6352 + v6330)
  t118 = (v6380 + v6390)
  t119 = (v6372 - v6390)
  t120 = (v6430 + v6394)
  t121 = (v6496 + v6504)
  t122 = (v6506 * v6350)
  t123 = (v6521 - v6508)
  t124 = (v6539 + v6531)
  t125 = (v6555 * v6504)
  t126 = (v6557 + v6496)
  t127 = (v6561 - v6508)
  t128 = (v6569 - v6549)
  t129 = (v6609 - v6508)
  t130 = (v6617 - v6549)
  t131 = (v6641 + v6633)
  t132 = (v6651 * v6504)
  t133 = (v6653 + v6496)
  t134 = (v6657 - v6508)
  t135 = (v6508 + v6529)
  t136 = (v6665 - v6549)
  t137 = (v6673 + v6549)
  t138 = (v6697 - v6713)
  t139 = (v6705 + v6713)
  t140 = (v6733 + v6725)
  t141 = (v6735 + v6743)
  t142 = (v6768 - v3120)
  t143 = (v6770 - v3233)
  t144 = (v6778 - v6790)
  t145 = (v6794 + v6802)
  t146 = (v6832 * v6804)
  t147 = (v6814 - v6834)
  t148 = (v6804 - v6834)
  t149 = (v6822 + v6834)
  t150 = (v6846 - v6862)
  t151 = (v6854 + v6862)
  t152 = (v6874 + v6884)
  t153 = (v6957 - v6949)
  t154 = (v6967 + v6959)
  t155 = (v6977 * v6969)
  t156 = (v6992 - v6979)
  t157 = (v7008 + v7000)
  t158 = (v6969 - v6979)
  t159 = (v6979 + v6949)
  t160 = (v7018 - v7034)
  t161 = (v7026 + v7034)
  t162 = (v7054 + v7046)
  t163 = (v7056 + v7064)
  t164 = (v6303 - v6315)
  t165 = (v6299 - v6330)
  t166 = (v7095 * v6830)
  t167 = (v6330 + v7103)
  t168 = (v7087 - v7103)
  t169 = (v7132 + v7107)
  t170 = (v7191 * v6830)
  t171 = (v6830 | v7175)
  t172 = (v7203 * v7237)
  t173 = (v7245 + v7212)
  t174 = (v7251 - v7258)
  t175 = (v7274 + v7266)
  t176 = (v7235 - v7258)
  t177 = (v7302 - v7284)
  t178 = (v7324 - v7258)
  t179 = (v7326 - v7284)
  t180 = (v7350 + v7342)
  t181 = (v7366 - v7284)
  t182 = (v7284 + v7258)
  t183 = (v7390 - v7408)
  t184 = (v7398 + v7408)
  t185 = (v7428 + v7420)
  t186 = (v7430 + v7440)
  t187 = (v7609 + v4485)
  t188 = (v7181 - v7199)
  t189 = (v7650 + v7642)
  t190 = (v7642 - v7660)
  t191 = (v7672 + v7664)
  t192 = (v7694 + v7686)
  t193 = (v7686 - v7704)
  t194 = (v7708 + v7716)
  t195 = (v7718 + 0x1fd5)
  t196 = (v7746 + v7199)
  t197 = (v7754 + v7660)
  t198 = (v7770 + v7704)
  t199 = (v7778 + v7734)
  t200 = (v7794 + v7786)
  t201 = (v7796 + v5493)
  t202 = concat(extract<63:8>(v7199), 0x0)
  t203 = concat(extract<63:8>(v7199), 0x1)
  t204 = zext<?>(v8619)
  t205 = (v9144 ^ v9142)
  t206 = (v9146 * v9142)
  t207 = (v9157 >> 0x3c)
  t208 = (v9166 >> 0x20)
  t209 = (v9168 >> (zext<64>(extract<7:0>(v9159)) & 0x3f))
  t210 = (v9184 ^ v9182)
  t211 = (v9186 * v9182)
  t212 = (v9197 >> 0x3c)
  t213 = (v9206 >> 0x20)
  t214 = (v9208 >> (zext<64>(extract<7:0>(v9199)) & 0x3f))
  t215 = (v9175 ^ v9153)
  t216 = (v9222 * v9142)
  t217 = (v9215 ^ v9193)
  t218 = (v9233 * v9182)
  t219 = (v9240 ^ v9229)
  t220 = concat(0x0, ((v9304 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v9308)
  t222 = (v9318 ^ v9316)
  t223 = (v9320 * v9316)
  t224 = (v9331 >> 0x3c)
  t225 = (v9340 >> 0x20)
  t226 = (v9342 >> (zext<64>(extract<7:0>(v9333)) & 0x3f))
  t227 = (v9349 ^ v9327)
  t228 = (v9356 * v9316)
  t229 = (v9363 ^ v9229)
  t230 = concat(0x0, ((v9389 == 1) ? 0x1 : 0x0))
  t231 = (v9395 ^ v9393)
  t232 = (v9397 * v9393)
  t233 = (v9408 >> 0x3c)
  t234 = (v9417 >> 0x20)
  t235 = (v9419 >> (zext<64>(extract<7:0>(v9410)) & 0x3f))
  t236 = (v9426 ^ v9404)
  t237 = (v9433 * v9393)
  t238 = (v9440 ^ v9229)
  t239 = concat(0x0, ((v9459 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v9465)
  t241 = zext<?>(v9473)
  t242 = (v8192 ^ v9494)
  t243 = (v9496 * v9494)
  t244 = (v9507 >> 0x3c)
  t245 = (v9516 >> 0x20)
  t246 = (v9518 >> (zext<64>(extract<7:0>(v9509)) & 0x3f))
  t247 = (v9525 ^ v9503)
  t248 = (v9532 * v9494)
  t249 = (v9539 ^ v9229)
  t250 = (v9569 - v9561)
  t251 = (v9579 + v9571)
  t252 = (v9581 * v9481)
  t253 = (v9589 + v9561)
  t254 = (v9723 - v9633)
  t255 = (v10033 - v9633)
  t256 = (v10035 - v9746)
  t257 = (v10051 + v10043)
  t258 = zext<?>(v10061)
  t259 = (v10066 ^ v10064)
  t260 = (v10068 * v10064)
  t261 = (v10079 >> 0x3c)
  t262 = (v10088 >> 0x20)
  t263 = (v10090 >> (zext<64>(extract<7:0>(v10081)) & 0x3f))
  t264 = (v10097 ^ v10075)
  t265 = (v10113 ^ v10111)
  t266 = (v10115 * v10111)
  t267 = (v10126 >> 0x3c)
  t268 = (v10135 >> 0x20)
  t269 = (v10137 >> (zext<64>(extract<7:0>(v10128)) & 0x3f))
  t270 = (v10104 * v10064)
  t271 = (v10144 ^ v10122)
  t272 = (v10155 * v10111)
  t273 = (v10151 ^ v10162)
  t274 = (v10175 ^ v10173)
  t275 = (v10177 * v10173)
  t276 = (v10188 >> 0x3c)
  t277 = (v10197 >> 0x20)
  t278 = (v10199 >> (zext<64>(extract<7:0>(v10190)) & 0x3f))
  t279 = (v10213 ^ v10166)
  t280 = (v10206 ^ v10184)
  t281 = (v10222 * v10173)
  t282 = (v10229 ^ v10162)
  t283 = (v10240 ^ v10233)
  t284 = (v10264 + v9633)
  t285 = (v10274 - v10266)
  t286 = (v10242 | v10215)
  t287 = concat(0x0, ((v10306 == 1) ? 0x1 : 0x0))
  t288 = (v10319 ^ v10317)
  t289 = (v10321 * v10317)
  t290 = (v10332 >> 0x3c)
  t291 = (v10341 >> 0x20)
  t292 = (v10343 >> (zext<64>(extract<7:0>(v10334)) & 0x3f))
  t293 = (v10350 ^ v10328)
  t294 = (v10357 * v10317)
  t295 = (v10364 ^ v10162)
  t296 = concat(0x0, ((v10383 == 1) ? 0x1 : 0x0))
  t297 = (v10062 ^ v10411)
  t298 = (v10413 * v10411)
  t299 = (v10424 >> 0x3c)
  t300 = (v10433 >> 0x20)
  t301 = (v10435 >> (zext<64>(extract<7:0>(v10426)) & 0x3f))
  t302 = (v10442 ^ v10420)
  t303 = (v10449 * v10411)
  t304 = (v10456 ^ v10162)
  t305 = (v10478 - v9633)
  t306 = (v10480 - v9746)
  t307 = (v10512 + v10504)
  t308 = (v10266 + v8071)
  t309 = (v10530 + v10542)
  t310 = zext<?>(v10595)
  t311 = (v10616 >> 0x16)
  t312 = zext<?>(v10643)
  t313 = zext<?>(v10646)
  t314 = zext<?>(v10654)
  t315 = zext<?>(v10664)
  t316 = zext<?>(v10672)
  t317 = zext<?>(v10681)
  t318 = (v10689 >> 0x17)
  t319 = zext<?>(v10707)
  t320 = zext<?>(v10710)
  t321 = zext<?>(v10762)
  t322 = zext<?>(v10788)
  t323 = zext<?>(v10804)
  t324 = zext<?>(v10813)
  t325 = (v10805 << 0x17)
  t326 = (v10682 | v10821)
  t327 = (v10575 >> 0x2d)
  t328 = (v10860 >> 0x2e)
  t329 = concat(0x0, (((~(v10887) & ~(v10891)) == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v10926)
  t331 = zext<?>(v11005)
  t332 = zext<?>(v11022)
  t333 = (v11039 & v10828)
  t334 = zext<?>(v11048)
  t335 = (v11049 << 0x2e)
  t336 = (v11041 | v11057)
  t337 = (v11118 - v11064)
  t338 = (v11116 >> 0x25)
  t339 = (v11154 & v11189)
  t340 = (v11144 & v11189)
  t341 = (v11205 & v11189)
  t342 = (v11146 + v11214)
  t343 = (v11156 >> 0x26)
  t344 = concat(0x0, (((~(v11247) & ~(v11251)) == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v11255)
  t346 = (v11216 & v11189)
  t347 = zext<?>(v11279)
  t348 = zext<?>(v11322)
  t349 = zext<?>(v11331)
  t350 = (v11332 << 0x26)
  t351 = (v11340 | v11264)
  t352 = (v11354 * v11356)
  t353 = (v11356 - v11347)
  t354 = (v11347 + v11374)
  t355 = (v11397 - v11389)
  t356 = (v11407 * v11409)
  t357 = (v11064 - v11389)
  t358 = (v11415 - v11411)
  t359 = (v11399 - v11411)
  t360 = (v11411 + v11389)
  t361 = (v11439 + v11449)
  t362 = (v11431 - v11449)
  t363 = (v11523 - v11516)
  t364 = (v11525 + v11533)
  t365 = (v11543 + v11516)
  t366 = (v11533 - v11547)
  t367 = (v11555 + v11563)
  t368 = (v11565 * v11409)
  t369 = (v11573 - v11547)
  t370 = (v11580 - v11567)
  t371 = (v11598 + v11590)
  t372 = (v11614 * v11563)
  t373 = (v11616 + v11555)
  t374 = (v11620 - v11567)
  t375 = (v11628 - v11608)
  t376 = (v11650 - v11588)
  t377 = (v11668 - v11567)
  t378 = (v11676 - v11608)
  t379 = (v11700 + v11692)
  t380 = (v11710 * v11563)
  t381 = (v11712 + v11555)
  t382 = (v11716 - v11567)
  t383 = (v11567 + v11588)
  t384 = (v11724 - v11608)
  t385 = (v11732 + v11608)
  t386 = (v11792 + v11784)
  t387 = (v11827 - v8177)
  t388 = (v11829 - v8290)
  t389 = (v11837 - v11849)
  t390 = (v11853 + v11861)
  t391 = (v11891 * v11863)
  t392 = (v11873 - v11893)
  t393 = (v11863 - v11893)
  t394 = (v11881 + v11893)
  t395 = (v11905 - v11921)
  t396 = (v11913 + v11921)
  t397 = (v12016 - v12008)
  t398 = (v12026 + v12018)
  t399 = (v12036 * v12028)
  t400 = (v12051 - v12038)
  t401 = (v12067 + v12059)
  t402 = (v12028 - v12038)
  t403 = (v12038 + v12008)
  t404 = (v12077 - v12093)
  t405 = (v12085 + v12093)
  t406 = (v12113 + v12105)
  t407 = (v11362 - v11374)
  t408 = (v11358 - v11389)
  t409 = (v12154 * v11889)
  t410 = (v11389 + v12162)
  t411 = (v12146 - v12162)
  t412 = (v12191 + v12166)
  t413 = (v12250 * v11889)
  t414 = (v11889 | v12234)
  t415 = (v12278 * v12280)
  t416 = (v12282 - v12271)
  t417 = (v12286 + v12294)
  t418 = (v12262 * v12296)
  t419 = (v12304 + v12271)
  t420 = (v12310 - v12317)
  t421 = (v12333 + v12325)
  t422 = (v12347 * v12280)
  t423 = (v12294 - v12317)
  t424 = (v12349 + v12353)
  t425 = (v12361 - v12343)
  t426 = (v12383 - v12317)
  t427 = (v12385 - v12343)
  t428 = (v12409 + v12401)
  t429 = (v12419 * v12280)
  t430 = (v12421 + v12353)
  t431 = (v12425 - v12343)
  t432 = (v12343 + v12317)
  t433 = (v12487 + v12479)
  t434 = (v12522 + v12524)
  t435 = (v12528 + v12526)
  t436 = (v12530 + v10015)
  t437 = (v12560 + v12552)
  t438 = (v12574 + v12524)
  t439 = (v12602 + v12600)
  t440 = (v12666 + v12524)
  t441 = (v12668 + v9543)
  t442 = (v12240 - v12258)
  t443 = (v12709 + v12701)
  t444 = (v12701 - v12719)
  t445 = (v12731 + v12723)
  t446 = (v12753 + v12745)
  t447 = (v12767 + v12775)
  t448 = (v12777 + 0x1fd5)
  t449 = (v12805 + v12258)
  t450 = (v12813 + v12719)
  t451 = (v12853 + v12845)
  t452 = (v12855 + v10552)
  t453 = (v13111 * v13109)
  t454 = (v13117 >> 0x20)
  t455 = (v13126 >> 0x3c)
  t456 = (v13119 >> (zext<64>(extract<7:0>(v13128)) & 0x3f))
  t457 = (v13135 ^ v13113)
  t458 = (v13142 * v13109)
  t459 = (v13149 ^ v13099)
  t460 = (v13101 * v13153)
  t461 = -(v13186)
  t462 = (v13105 * v13153)
  t463 = -(v13202)
  t464 = (v13107 * v13153)
  t465 = (v13224 * v13153)
  t466 = (v13230 ^ v13099)
  t467 = (v13232 ^ v13226)
  t468 = -(v13218)
  t469 = (v13103 * v13153)
  t470 = (v13271 - v13267)
  t471 = extract<63:56>(v2059)
  t472 = extract<55:48>(v2059)
  t473 = extract<47:40>(v2059)
  t474 = extract<39:32>(v2059)
  t475 = extract<31:24>(v2059)
  t476 = extract<23:16>(v2059)
  t477 = extract<15:8>(v2059)
  t478 = extract<63:56>(v2050)
  t479 = extract<55:48>(v2050)
  t480 = extract<47:40>(v2050)
  t481 = extract<39:32>(v2050)
  t482 = extract<31:24>(v2050)
  t483 = extract<23:16>(v2050)
  t484 = extract<15:8>(v2050)
  t485 = extract<63:56>(v2056)
  t486 = extract<55:48>(v2056)
  t487 = extract<47:40>(v2056)
  t488 = extract<39:32>(v2056)
  t489 = extract<31:24>(v2056)
  t490 = extract<23:16>(v2056)
  t491 = extract<15:8>(v2056)
  t492 = extract<63:56>(v2048)
  t493 = extract<55:48>(v2048)
  t494 = extract<47:40>(v2048)
  t495 = extract<39:32>(v2048)
  t496 = extract<31:24>(v2048)
  t497 = extract<23:16>(v2048)
  t498 = extract<15:8>(v2048)
  t499 = extract<63:56>(v2049)
  t500 = extract<55:48>(v2049)
  t501 = extract<47:40>(v2049)
  t502 = extract<39:32>(v2049)
  t503 = extract<31:24>(v2049)
  t504 = extract<23:16>(v2049)
  t505 = extract<15:8>(v2049)
  t506 = extract<63:56>(v2055)
  t507 = extract<55:48>(v2055)
  t508 = extract<47:40>(v2055)
  t509 = extract<39:32>(v2055)
  t510 = extract<31:24>(v2055)
  t511 = extract<23:16>(v2055)
  t512 = extract<15:8>(v2055)
  t513 = extract<63:56>(v2054)
  t514 = extract<55:48>(v2054)
  t515 = extract<47:40>(v2054)
  t516 = extract<39:32>(v2054)
  t517 = extract<31:24>(v2054)
  t518 = extract<23:16>(v2054)
  t519 = extract<15:8>(v2054)
  t520 = extract<63:56>(v2051)
  t521 = extract<55:48>(v2051)
  t522 = extract<47:40>(v2051)
  t523 = extract<39:32>(v2051)
  t524 = extract<31:24>(v2051)
  t525 = extract<23:16>(v2051)
  t526 = extract<15:8>(v2051)
  t527 = extract<63:56>(v2247)
  t528 = extract<55:48>(v2247)
  t529 = extract<47:40>(v2247)
  t530 = extract<39:32>(v2247)
  t531 = extract<31:24>(v2247)
  t532 = extract<23:16>(v2247)
  t533 = extract<15:8>(v2247)
  t534 = extract<63:56>(v2058)
  t535 = extract<55:48>(v2058)
  t536 = extract<47:40>(v2058)
  t537 = extract<39:32>(v2058)
  t538 = extract<31:24>(v2058)
  t539 = extract<23:16>(v2058)
  t540 = extract<15:8>(v2058)
  t541 = extract<63:56>(v2053)
  t542 = extract<55:48>(v2053)
  t543 = extract<47:40>(v2053)
  t544 = extract<39:32>(v2053)
  t545 = extract<31:24>(v2053)
  t546 = extract<23:16>(v2053)
  t547 = extract<15:8>(v2053)
  t548 = extract<63:56>(v2057)
  t549 = extract<55:48>(v2057)
  t550 = extract<47:40>(v2057)
  t551 = extract<39:32>(v2057)
  t552 = extract<31:24>(v2057)
  t553 = extract<23:16>(v2057)
  t554 = extract<15:8>(v2057)
  t555 = extract<63:56>(v3054)
  t556 = extract<55:48>(v3054)
  t557 = extract<47:40>(v3054)
  t558 = extract<39:32>(v3054)
  t559 = extract<31:24>(v3054)
  t560 = extract<23:16>(v3054)
  t561 = extract<15:8>(v3054)
  t562 = extract<63:56>(v3081)
  t563 = extract<55:48>(v3081)
  t564 = extract<47:40>(v3081)
  t565 = extract<39:32>(v3081)
  t566 = extract<31:24>(v3081)
  t567 = extract<23:16>(v3081)
  t568 = extract<15:8>(v3081)
  t569 = extract<63:56>(v3094)
  t570 = extract<55:48>(v3094)
  t571 = extract<47:40>(v3094)
  t572 = extract<39:32>(v3094)
  t573 = extract<31:24>(v3094)
  t574 = extract<23:16>(v3094)
  t575 = extract<15:8>(v3094)
  t576 = extract<63:56>(v3107)
  t577 = extract<55:48>(v3107)
  t578 = extract<47:40>(v3107)
  t579 = extract<39:32>(v3107)
  t580 = extract<31:24>(v3107)
  t581 = extract<23:16>(v3107)
  t582 = extract<15:8>(v3107)
  t583 = extract<63:56>(v3122)
  t584 = extract<55:48>(v3122)
  t585 = extract<47:40>(v3122)
  t586 = extract<39:32>(v3122)
  t587 = extract<31:24>(v3122)
  t588 = extract<23:16>(v3122)
  t589 = extract<15:8>(v3122)
  t590 = extract<63:56>(v3137)
  t591 = extract<55:48>(v3137)
  t592 = extract<47:40>(v3137)
  t593 = extract<39:32>(v3137)
  t594 = extract<31:24>(v3137)
  t595 = extract<23:16>(v3137)
  t596 = extract<15:8>(v3137)
  t597 = extract<63:56>(v3135)
  t598 = extract<55:48>(v3135)
  t599 = extract<47:40>(v3135)
  t600 = extract<39:32>(v3135)
  t601 = extract<31:24>(v3135)
  t602 = extract<23:16>(v3135)
  t603 = extract<15:8>(v3135)
  t604 = (v4224 - v4231)
  t605 = (extract<31:0>(v4248) & 0x1)
  t606 = (v4309 - v4316)
  t607 = (v4386 - v4393)
  t608 = (extract<31:0>(v4405) & extract<31:0>(v4333))
  t609 = (v4407 & v4250)
  t610 = extract<63:56>(v4416)
  t611 = extract<55:48>(v4416)
  t612 = extract<47:40>(v4416)
  t613 = extract<39:32>(v4416)
  t614 = extract<31:24>(v4415)
  t615 = extract<23:16>(v4415)
  t616 = extract<15:8>(v4415)
  t617 = extract<63:56>(v4485)
  t618 = extract<55:48>(v4485)
  t619 = extract<47:40>(v4485)
  t620 = extract<39:32>(v4485)
  t621 = extract<31:24>(v4485)
  t622 = extract<23:16>(v4485)
  t623 = extract<15:8>(v4485)
  t624 = extract<63:56>(v5493)
  t625 = extract<55:48>(v5493)
  t626 = extract<47:40>(v5493)
  t627 = extract<39:32>(v5493)
  t628 = extract<31:24>(v5493)
  t629 = extract<23:16>(v5493)
  t630 = extract<15:8>(v5493)
  t631 = extract<31:0>(v5516)
  t632 = (v5584 & 0x7fffff)
  t633 = (v5536 & 0x7fffff)
  t634 = (v5536 + 0x268be2)
  t635 = (v5613 & 0x7fffff)
  t636 = extract<31:0>(v5632)
  t637 = (extract<31:0>(v5632) & 0x7fffff)
  t638 = (v5648 & 0x7fffff)
  t639 = (v5622 - v5605)
  t640 = ((v5648 + 0x75d577) + zext<?>(v5739))
  t641 = (0x7fffff & v5745)
  t642 = (v5651 - v5703)
  t643 = extract<31:0>(v5834)
  t644 = extract<31:0>(v5803)
  t645 = (v5754 - v5729)
  t646 = ((v5946 + v5867) + zext<?>(v5957))
  t647 = (v5963 + 0x1e2ed)
  t648 = (v6132 - v6139)
  t649 = extract<31:0>(v6172)
  t650 = (v6205 - v6155)
  t651 = ((v6196 + extract<31:0>(v6194)) + zext<?>(v6214))
  t652 = (v6139 - v6148)
  t653 = extract<63:56>(v6237)
  t654 = extract<55:48>(v6237)
  t655 = extract<47:40>(v6237)
  t656 = extract<39:32>(v6237)
  t657 = extract<31:24>(v6237)
  t658 = extract<23:16>(v6237)
  t659 = extract<15:8>(v6237)
  t660 = extract<63:56>(v6122)
  t661 = extract<55:48>(v6122)
  t662 = extract<47:40>(v6122)
  t663 = extract<39:32>(v6122)
  t664 = extract<31:24>(v6122)
  t665 = extract<23:16>(v6122)
  t666 = extract<15:8>(v6122)
  t667 = (v6220 - zext<?>(v6231))
  t668 = (v6263 + 0x1e2edeb)
  t669 = extract<63:56>(v6315)
  t670 = extract<55:48>(v6315)
  t671 = extract<47:40>(v6315)
  t672 = extract<39:32>(v6315)
  t673 = extract<31:24>(v6315)
  t674 = extract<23:16>(v6315)
  t675 = extract<15:8>(v6315)
  t676 = extract<63:56>(v6434)
  t677 = extract<55:48>(v6434)
  t678 = extract<47:40>(v6434)
  t679 = extract<39:32>(v6434)
  t680 = extract<31:24>(v6434)
  t681 = extract<23:16>(v6434)
  t682 = extract<15:8>(v6434)
  t683 = extract<63:56>(v6747)
  t684 = extract<55:48>(v6747)
  t685 = extract<47:40>(v6747)
  t686 = extract<39:32>(v6747)
  t687 = extract<31:24>(v6747)
  t688 = extract<23:16>(v6747)
  t689 = extract<15:8>(v6747)
  t690 = extract<63:56>(v6888)
  t691 = extract<55:48>(v6888)
  t692 = extract<47:40>(v6888)
  t693 = extract<39:32>(v6888)
  t694 = extract<31:24>(v6888)
  t695 = extract<23:16>(v6888)
  t696 = extract<15:8>(v6888)
  t697 = extract<63:56>(v7068)
  t698 = extract<55:48>(v7068)
  t699 = extract<47:40>(v7068)
  t700 = extract<39:32>(v7068)
  t701 = extract<31:24>(v7068)
  t702 = extract<23:16>(v7068)
  t703 = extract<15:8>(v7068)
  t704 = extract<63:56>(v7136)
  t705 = extract<55:48>(v7136)
  t706 = extract<47:40>(v7136)
  t707 = extract<39:32>(v7136)
  t708 = extract<31:24>(v7136)
  t709 = extract<23:16>(v7136)
  t710 = extract<15:8>(v7136)
  t711 = extract<63:56>(v7444)
  t712 = extract<55:48>(v7444)
  t713 = extract<47:40>(v7444)
  t714 = extract<39:32>(v7444)
  t715 = extract<31:24>(v7444)
  t716 = extract<23:16>(v7444)
  t717 = extract<15:8>(v7444)
  t718 = extract<63:56>(v7617)
  t719 = extract<55:48>(v7617)
  t720 = extract<47:40>(v7617)
  t721 = extract<39:32>(v7617)
  t722 = extract<31:24>(v7617)
  t723 = extract<23:16>(v7617)
  t724 = extract<15:8>(v7617)
  t725 = extract<63:56>(v7822)
  t726 = extract<55:48>(v7822)
  t727 = extract<47:40>(v7822)
  t728 = extract<39:32>(v7822)
  t729 = extract<31:24>(v7822)
  t730 = extract<23:16>(v7822)
  t731 = extract<15:8>(v7822)
  t732 = extract<63:56>(v8071)
  t733 = extract<55:48>(v8071)
  t734 = extract<47:40>(v8071)
  t735 = extract<39:32>(v8071)
  t736 = extract<31:24>(v8071)
  t737 = extract<23:16>(v8071)
  t738 = extract<15:8>(v8071)
  t739 = extract<63:56>(v8111)
  t740 = extract<55:48>(v8111)
  t741 = extract<47:40>(v8111)
  t742 = extract<39:32>(v8111)
  t743 = extract<31:24>(v8111)
  t744 = extract<23:16>(v8111)
  t745 = extract<15:8>(v8111)
  t746 = extract<63:56>(v8138)
  t747 = extract<55:48>(v8138)
  t748 = extract<47:40>(v8138)
  t749 = extract<39:32>(v8138)
  t750 = extract<31:24>(v8138)
  t751 = extract<23:16>(v8138)
  t752 = extract<15:8>(v8138)
  t753 = extract<63:56>(v8151)
  t754 = extract<55:48>(v8151)
  t755 = extract<47:40>(v8151)
  t756 = extract<39:32>(v8151)
  t757 = extract<31:24>(v8151)
  t758 = extract<23:16>(v8151)
  t759 = extract<15:8>(v8151)
  t760 = extract<63:56>(v8164)
  t761 = extract<55:48>(v8164)
  t762 = extract<47:40>(v8164)
  t763 = extract<39:32>(v8164)
  t764 = extract<31:24>(v8164)
  t765 = extract<23:16>(v8164)
  t766 = extract<15:8>(v8164)
  t767 = extract<63:56>(v8179)
  t768 = extract<55:48>(v8179)
  t769 = extract<47:40>(v8179)
  t770 = extract<39:32>(v8179)
  t771 = extract<31:24>(v8179)
  t772 = extract<23:16>(v8179)
  t773 = extract<15:8>(v8179)
  t774 = extract<63:56>(v8194)
  t775 = extract<55:48>(v8194)
  t776 = extract<47:40>(v8194)
  t777 = extract<39:32>(v8194)
  t778 = extract<31:24>(v8194)
  t779 = extract<23:16>(v8194)
  t780 = extract<15:8>(v8194)
  t781 = extract<63:56>(v8207)
  t782 = extract<55:48>(v8207)
  t783 = extract<47:40>(v8207)
  t784 = extract<39:32>(v8207)
  t785 = extract<31:24>(v8207)
  t786 = extract<23:16>(v8207)
  t787 = extract<15:8>(v8207)
  t788 = extract<31:0>(v3135)
  t789 = extract<63:56>(v8620)
  t790 = extract<55:48>(v8620)
  t791 = extract<47:40>(v8620)
  t792 = extract<39:32>(v8620)
  t793 = extract<63:56>(v8192)
  t794 = extract<55:48>(v8192)
  t795 = extract<47:40>(v8192)
  t796 = extract<39:32>(v8192)
  t797 = extract<31:24>(v8192)
  t798 = extract<23:16>(v8192)
  t799 = extract<15:8>(v8192)
  t800 = (v9282 - v9289)
  t801 = (extract<31:0>(v9306) & 0x1)
  t802 = (v9367 - v9374)
  t803 = (v9444 - v9451)
  t804 = (extract<31:0>(v9463) & extract<31:0>(v9391))
  t805 = (v9465 & v9308)
  t806 = extract<63:56>(v9474)
  t807 = extract<55:48>(v9474)
  t808 = extract<47:40>(v9474)
  t809 = extract<39:32>(v9474)
  t810 = extract<31:24>(v9473)
  t811 = extract<23:16>(v9473)
  t812 = extract<15:8>(v9473)
  t813 = extract<63:56>(v9543)
  t814 = extract<55:48>(v9543)
  t815 = extract<47:40>(v9543)
  t816 = extract<39:32>(v9543)
  t817 = extract<31:24>(v9543)
  t818 = extract<23:16>(v9543)
  t819 = extract<15:8>(v9543)
  t820 = extract<31:0>(v8207)
  t821 = (v10368 - v10375)
  t822 = extract<63:56>(v10460)
  t823 = extract<55:48>(v10460)
  t824 = extract<47:40>(v10460)
  t825 = extract<39:32>(v10460)
  t826 = extract<31:24>(v10460)
  t827 = extract<23:16>(v10460)
  t828 = extract<15:8>(v10460)
  t829 = extract<63:56>(v10552)
  t830 = extract<55:48>(v10552)
  t831 = extract<47:40>(v10552)
  t832 = extract<39:32>(v10552)
  t833 = extract<31:24>(v10552)
  t834 = extract<23:16>(v10552)
  t835 = extract<15:8>(v10552)
  t836 = extract<31:0>(v10575)
  t837 = (v10643 & 0x7fffff)
  t838 = (v10595 & 0x7fffff)
  t839 = (v10595 + 0x268be2)
  t840 = (v10672 & 0x7fffff)
  t841 = extract<31:0>(v10691)
  t842 = (extract<31:0>(v10691) & 0x7fffff)
  t843 = (v10707 & 0x7fffff)
  t844 = (v10681 - v10664)
  t845 = ((v10707 + 0x75d577) + zext<?>(v10798))
  t846 = (0x7fffff & v10804)
  t847 = (v10710 - v10762)
  t848 = extract<31:0>(v10893)
  t849 = extract<31:0>(v10862)
  t850 = (v10813 - v10788)
  t851 = ((v11005 + v10926) + zext<?>(v11016))
  t852 = (v11022 + 0x1e2ed)
  t853 = (v11191 - v11198)
  t854 = extract<31:0>(v11231)
  t855 = (v11264 - v11214)
  t856 = ((v11255 + extract<31:0>(v11253)) + zext<?>(v11273))
  t857 = (v11198 - v11207)
  t858 = extract<63:56>(v11296)
  t859 = extract<55:48>(v11296)
  t860 = extract<47:40>(v11296)
  t861 = extract<39:32>(v11296)
  t862 = extract<31:24>(v11296)
  t863 = extract<23:16>(v11296)
  t864 = extract<15:8>(v11296)
  t865 = extract<63:56>(v11181)
  t866 = extract<55:48>(v11181)
  t867 = extract<47:40>(v11181)
  t868 = extract<39:32>(v11181)
  t869 = extract<31:24>(v11181)
  t870 = extract<23:16>(v11181)
  t871 = extract<15:8>(v11181)
  t872 = (v11279 - zext<?>(v11290))
  t873 = (v11322 + 0x1e2edeb)
  t874 = extract<63:56>(v11374)
  t875 = extract<55:48>(v11374)
  t876 = extract<47:40>(v11374)
  t877 = extract<39:32>(v11374)
  t878 = extract<31:24>(v11374)
  t879 = extract<23:16>(v11374)
  t880 = extract<15:8>(v11374)
  t881 = extract<63:56>(v11493)
  t882 = extract<55:48>(v11493)
  t883 = extract<47:40>(v11493)
  t884 = extract<39:32>(v11493)
  t885 = extract<31:24>(v11493)
  t886 = extract<23:16>(v11493)
  t887 = extract<15:8>(v11493)
  t888 = extract<63:56>(v11806)
  t889 = extract<55:48>(v11806)
  t890 = extract<47:40>(v11806)
  t891 = extract<39:32>(v11806)
  t892 = extract<31:24>(v11806)
  t893 = extract<23:16>(v11806)
  t894 = extract<15:8>(v11806)
  t895 = extract<63:56>(v11947)
  t896 = extract<55:48>(v11947)
  t897 = extract<47:40>(v11947)
  t898 = extract<39:32>(v11947)
  t899 = extract<31:24>(v11947)
  t900 = extract<23:16>(v11947)
  t901 = extract<15:8>(v11947)
  t902 = extract<63:56>(v12127)
  t903 = extract<55:48>(v12127)
  t904 = extract<47:40>(v12127)
  t905 = extract<39:32>(v12127)
  t906 = extract<31:24>(v12127)
  t907 = extract<23:16>(v12127)
  t908 = extract<15:8>(v12127)
  t909 = extract<63:56>(v12195)
  t910 = extract<55:48>(v12195)
  t911 = extract<47:40>(v12195)
  t912 = extract<39:32>(v12195)
  t913 = extract<31:24>(v12195)
  t914 = extract<23:16>(v12195)
  t915 = extract<15:8>(v12195)
  t916 = extract<63:56>(v12503)
  t917 = extract<55:48>(v12503)
  t918 = extract<47:40>(v12503)
  t919 = extract<39:32>(v12503)
  t920 = extract<31:24>(v12503)
  t921 = extract<23:16>(v12503)
  t922 = extract<15:8>(v12503)
  t923 = extract<63:56>(v12676)
  t924 = extract<55:48>(v12676)
  t925 = extract<47:40>(v12676)
  t926 = extract<39:32>(v12676)
  t927 = extract<31:24>(v12676)
  t928 = extract<23:16>(v12676)
  t929 = extract<15:8>(v12676)
  t930 = extract<63:56>(v12921)
  t931 = extract<55:48>(v12921)
  t932 = extract<47:40>(v12921)
  t933 = extract<39:32>(v12921)
  t934 = extract<31:24>(v12921)
  t935 = extract<23:16>(v12921)
  t936 = extract<15:8>(v12921)
  t937 = extract<63:56>(v12925)
  t938 = extract<55:48>(v12925)
  t939 = extract<47:40>(v12925)
  t940 = extract<39:32>(v12925)
  t941 = extract<31:24>(v12925)
  t942 = extract<23:16>(v12925)
  t943 = extract<15:8>(v12925)
  t944 = extract<63:56>(v12945)
  t945 = extract<55:48>(v12945)
  t946 = extract<47:40>(v12945)
  t947 = extract<39:32>(v12945)
  t948 = extract<31:24>(v12945)
  t949 = extract<23:16>(v12945)
  t950 = extract<15:8>(v12945)
  t951 = extract<63:56>(v12941)
  t952 = extract<55:48>(v12941)
  t953 = extract<47:40>(v12941)
  t954 = extract<39:32>(v12941)
  t955 = extract<31:24>(v12941)
  t956 = extract<23:16>(v12941)
  t957 = extract<15:8>(v12941)
  t958 = extract<63:56>(v12899)
  t959 = extract<55:48>(v12899)
  t960 = extract<47:40>(v12899)
  t961 = extract<39:32>(v12899)
  t962 = extract<31:24>(v12899)
  t963 = extract<23:16>(v12899)
  t964 = extract<15:8>(v12899)
  t965 = extract<63:56>(v12955)
  t966 = extract<55:48>(v12955)
  t967 = extract<47:40>(v12955)
  t968 = extract<39:32>(v12955)
  t969 = extract<31:24>(v12955)
  t970 = extract<23:16>(v12955)
  t971 = extract<15:8>(v12955)
  t972 = extract<63:56>(v12933)
  t973 = extract<55:48>(v12933)
  t974 = extract<47:40>(v12933)
  t975 = extract<39:32>(v12933)
  t976 = extract<31:24>(v12933)
  t977 = extract<23:16>(v12933)
  t978 = extract<15:8>(v12933)
  t979 = extract<63:56>(v12915)
  t980 = extract<55:48>(v12915)
  t981 = extract<47:40>(v12915)
  t982 = extract<39:32>(v12915)
  t983 = extract<31:24>(v12915)
  t984 = extract<23:16>(v12915)
  t985 = extract<15:8>(v12915)
  t986 = extract<31:24>(v12913)
  t987 = extract<23:16>(v12913)
  t988 = extract<15:8>(v12913)
  t989 = extract<7:0>(v12913)
  t990 = extract<31:0>(v12913)
  t991 = extract<63:56>(v12927)
  t992 = extract<55:48>(v12927)
  t993 = extract<47:40>(v12927)
  t994 = extract<39:32>(v12927)
  t995 = extract<31:24>(v12927)
  t996 = extract<23:16>(v12927)
  t997 = extract<15:8>(v12927)
  t998 = extract<63:56>(v12905)
  t999 = extract<55:48>(v12905)
  t1000 = extract<47:40>(v12905)
  t1001 = extract<39:32>(v12905)
  t1002 = extract<31:24>(v12905)
  t1003 = extract<23:16>(v12905)
  t1004 = extract<15:8>(v12905)
  t1005 = extract<63:56>(v13218)
  t1006 = extract<55:48>(v13218)
  t1007 = extract<47:40>(v13218)
  t1008 = extract<39:32>(v13218)
  t1009 = extract<31:24>(v13218)
  t1010 = extract<23:16>(v13218)
  t1011 = extract<15:8>(v13218)
  t1012 = extract<63:56>(v13267)
  t1013 = extract<55:48>(v13267)
  t1014 = extract<47:40>(v13267)
  t1015 = extract<39:32>(v13267)
  t1016 = extract<31:24>(v13267)
  t1017 = extract<23:16>(v13267)
  t1018 = extract<15:8>(v13267)
  t1019 = extract<63:56>(v13239)
  t1020 = extract<55:48>(v13239)
  t1021 = extract<47:40>(v13239)
  t1022 = extract<39:32>(v13239)
  t1023 = extract<31:24>(v13239)
  t1024 = extract<23:16>(v13239)
  t1025 = extract<15:8>(v13239)
  t1026 = extract<7:0>(v13284)
  t1027 = (0x2 * extract<7:0>(v13284))
  t1028 = (0x3 * extract<7:0>(v13284))
  t1029 = (0x4 * extract<7:0>(v13284))
  t1030 = (0x5 * extract<7:0>(v13284))
  t1031 = (0x6 * extract<7:0>(v13284))
  t1032 = (0x7 * extract<7:0>(v13284))
  t1033 = (0x8 * extract<7:0>(v13284))
  t1034 = (0x9 * extract<7:0>(v13284))
  t1035 = (0xa * extract<7:0>(v13284))
  t1036 = (0xb * extract<7:0>(v13284))
  t1037 = (0xc * extract<7:0>(v13284))
  t1038 = (0xd * extract<7:0>(v13284))
  t1039 = (0xe * extract<7:0>(v13284))
  t1040 = (0xf * extract<7:0>(v13284))
  t1041 = (0x10 * extract<7:0>(v13284))
  t1042 = (0x11 * extract<7:0>(v13284))
  t1043 = (0x12 * extract<7:0>(v13284))
  t1044 = (0x13 * extract<7:0>(v13284))
  t1045 = (0x14 * extract<7:0>(v13284))
  t1046 = (0x15 * extract<7:0>(v13284))
  t1047 = (0x16 * extract<7:0>(v13284))
  t1048 = (0x17 * extract<7:0>(v13284))
  t1049 = (0x18 * extract<7:0>(v13284))
  t1050 = (0x19 * extract<7:0>(v13284))
  t1051 = (0x1a * extract<7:0>(v13284))
  t1052 = (0x1b * extract<7:0>(v13284))
  t1053 = (0x1c * extract<7:0>(v13284))
  t1054 = (0x1d * extract<7:0>(v13284))
  t1055 = (0x1e * extract<7:0>(v13284))
  t1056 = (0x1f * extract<7:0>(v13284))
  t1057 = (0x20 * extract<7:0>(v13284))
  t1058 = (0x21 * extract<7:0>(v13284))
  t1059 = (0x22 * extract<7:0>(v13284))
  t1060 = (0x23 * extract<7:0>(v13284))
  t1061 = (0x24 * extract<7:0>(v13284))
  t1062 = (0x25 * extract<7:0>(v13284))
  t1063 = (0x26 * extract<7:0>(v13284))
  t1064 = (0x27 * extract<7:0>(v13284))
  t1065 = (0x28 * extract<7:0>(v13284))
  t1066 = (0x29 * extract<7:0>(v13284))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18152f612: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804e336b: mov rbp, rsp
    rbp = v2770;

    // 0x1804e3375: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x1804e337a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1804e339c: setb dil
    rdi = t1;

    // 0x1804e33b9: mov rsi, rcx
    rsi = v2836;

    // 0x1804e33d6: mov r9, r8
    r9 = v2869;

    // 0x1804e33d9: imul r9, rdx
    r9 = v2877;

    // 0x1804e342b: imul r11, rsi
    r11 = v2959;

    // 0x1804e344c: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x1804e345e: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1804e3467: imul r8, r15
    r8 = v3027;

    // 0x1804e346b: mov r13, r15
    r13 = v2988;

    // 0x1804e3471: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x1804e347a: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x1804e3486: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x1804e3495: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1804e349d: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1804e34ac: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x1804e34b4: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1804e34c0: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1804e34f7: mov r9, r8
    r9 = v3169;

    // 0x1804e351e: mov rbx, r9
    rbx = v3193;

    // 0x1804e3535: mov rax, r8
    rax = v3197;

    // 0x1804e3538: imul rax, rdx
    rax = v3256;

    // 0x1804e353f: imul r9, rsi
    r9 = v3262;

    // 0x1804e3546: mov r8, rcx
    r8 = v3274;

    // 0x1804e35cc: mov r11, r13
    r11 = v3071;

    // 0x1804e35d3: imul r8, r13
    r8 = v3459;

    // 0x1804e35e8: mov r8, rcx
    r8 = v3274;

    // 0x1804e35fb: or dil, sil
    rdi = t2;

    // 0x1804e3602: imul rdi, r9
    rdi = v3512;

    // 0x1804e3631: mov r13, r14
    r13 = v2794;

    // 0x1804e3654: imul rax, rdx
    rax = v3605;

    // 0x1804e3678: imul r8, rsi
    r8 = v3644;

    // 0x1804e3695: imul rdi, r11
    rdi = v3674;

    // 0x1804e36b4: mov r9, r12
    r9 = v3165;

    // 0x1804e36b7: xor r9, rdi
    r9 = v3723;

    // 0x1804e36be: mov rcx, r9
    rcx = v3734;

    // 0x1804e36c5: mov r8, r9
    r8 = v3734;

    // 0x1804e36d9: mov rbx, r12
    rbx = v3165;

    // 0x1804e36dc: xor rbx, r11
    rbx = v3763;

    // 0x1804e36e3: mov rcx, rbx
    rcx = v3774;

    // 0x1804e36ea: mov rax, rbx
    rax = v3774;

    // 0x1804e371c: mov r9, r12
    r9 = v3165;

    // 0x1804e371f: xor r9, r8
    r9 = v3842;

    // 0x1804e3726: mov rcx, r9
    rcx = v3853;

    // 0x1804e372d: mov r11, r9
    r11 = v3853;

    // 0x1804e3758: mov r11, r12
    r11 = v3165;

    // 0x1804e375b: xor r11, r9
    r11 = v3909;

    // 0x1804e3762: mov rcx, r11
    rcx = v3920;

    // 0x1804e3769: mov rbx, r11
    rbx = v3920;

    // 0x1804e379c: mov r9, r12
    r9 = v3165;

    // 0x1804e379f: xor r9, r8
    r9 = v3992;

    // 0x1804e37a6: mov rcx, r9
    rcx = v4003;

    // 0x1804e37ad: mov r11, r9
    r11 = v4003;

    // 0x1804e37d8: mov r15, rax
    r15 = v4064;

    // 0x1804e37ec: mov r9, r10
    r9 = v3135;

    // 0x1804e37ef: xor r9, rax
    r9 = t3;

    // 0x1804e37f2: imul r9, rax
    r9 = t4;

    // 0x1804e37f6: mov rcx, r9
    rcx = v4095;

    // 0x1804e37f9: shr rcx, 0x3c
    rcx = t5;

    // 0x1804e37fd: mov r8, r9
    r8 = v4095;

    // 0x1804e3800: shr r8, 0x20
    r8 = t6;

    // 0x1804e3804: shr r8, cl
    r8 = t7;

    // 0x1804e3811: mov rbx, r10
    rbx = v3135;

    // 0x1804e3814: xor rbx, r11
    rbx = t8;

    // 0x1804e3817: imul rbx, r11
    rbx = t9;

    // 0x1804e381b: mov rcx, rbx
    rcx = v4135;

    // 0x1804e381e: shr rcx, 0x3c
    rcx = t10;

    // 0x1804e3822: mov r14, rbx
    r14 = v4135;

    // 0x1804e3825: shr r14, 0x20
    r14 = t11;

    // 0x1804e3829: shr r14, cl
    r14 = t12;

    // 0x1804e382c: xor r8, r9
    r8 = t13;

    // 0x1804e382f: imul r8, rax
    r8 = t14;

    // 0x1804e3833: xor r14, rbx
    r14 = t15;

    // 0x1804e3836: imul r14, r11
    r14 = t16;

    // 0x1804e3851: sub rax, rdi
    rax = v4210;

    // 0x1804e3854: imul rax, rcx
    rax = v4212;

    // 0x1804e3858: xor r14, r8
    r14 = t17;

    // 0x1804e386b: sete r9b
    r9 = t18;

    // 0x1804e386f: and r9d, edx
    r9 = t19;

    // 0x1804e387c: mov r11, r10
    r11 = v3135;

    // 0x1804e387f: xor r11, rdx
    r11 = t20;

    // 0x1804e3882: imul r11, rdx
    r11 = t21;

    // 0x1804e3886: mov rcx, r11
    rcx = v4269;

    // 0x1804e3889: shr rcx, 0x3c
    rcx = t22;

    // 0x1804e388d: mov rbx, r11
    rbx = v4269;

    // 0x1804e3890: shr rbx, 0x20
    rbx = t23;

    // 0x1804e3894: shr rbx, cl
    rbx = t24;

    // 0x1804e3897: xor rbx, r11
    rbx = t25;

    // 0x1804e389a: imul rbx, rdx
    rbx = t26;

    // 0x1804e389e: xor rbx, r8
    rbx = t27;

    // 0x1804e38b0: sete dl
    rdx = t28;

    // 0x1804e38bd: mov rbx, r10
    rbx = v3135;

    // 0x1804e38c0: xor rbx, r11
    rbx = t29;

    // 0x1804e38c3: imul rbx, r11
    rbx = t30;

    // 0x1804e38c7: mov rcx, rbx
    rcx = v4346;

    // 0x1804e38ca: shr rcx, 0x3c
    rcx = t31;

    // 0x1804e38ce: mov r14, rbx
    r14 = v4346;

    // 0x1804e38d1: shr r14, 0x20
    r14 = t32;

    // 0x1804e38d5: shr r14, cl
    r14 = t33;

    // 0x1804e38d8: xor r14, rbx
    r14 = t34;

    // 0x1804e38db: imul r14, r11
    r14 = t35;

    // 0x1804e38df: xor r14, r8
    r14 = t36;

    // 0x1804e38f4: sete cl
    rcx = t37;

    // 0x1804e38f7: and ecx, edx
    rcx = t38;

    // 0x1804e38f9: and ecx, r9d
    rcx = t39;

    // 0x1804e38fc: mov r11, rcx
    r11 = v4416;

    // 0x1804e390d: xor r10, rdx
    r10 = t40;

    // 0x1804e3910: imul r10, rdx
    r10 = t41;

    // 0x1804e3914: mov rcx, r10
    rcx = v4445;

    // 0x1804e3917: shr rcx, 0x3c
    rcx = t42;

    // 0x1804e391b: mov r9, r10
    r9 = v4445;

    // 0x1804e391e: shr r9, 0x20
    r9 = t43;

    // 0x1804e3922: shr r9, cl
    r9 = t44;

    // 0x1804e3925: xor r9, r10
    r9 = t45;

    // 0x1804e3928: imul r9, rdx
    r9 = t46;

    // 0x1804e392c: xor r9, r8
    r9 = t47;

    // 0x1804e3936: add rax, rdi
    rax = v4220;

    // 0x1804e3939: mov rcx, r9
    rcx = v4485;

    // 0x1804e393c: sub rcx, rax
    rcx = t48;

    // 0x1804e3949: add r9, rcx
    r9 = t49;

    // 0x1804e394c: imul r9, r11
    r9 = t50;

    // 0x1804e395a: mov rdi, r12
    rdi = v3165;

    // 0x1804e395d: xor rdi, rdx
    rdi = v4535;

    // 0x1804e3964: mov rcx, rdi
    rcx = v4546;

    // 0x1804e396b: mov r8, rdi
    r8 = v4546;

    // 0x1804e3975: add r9, rax
    r9 = t51;

    // 0x1804e3989: mov rdx, r12
    rdx = v3165;

    // 0x1804e398c: xor rdx, rax
    rdx = v4594;

    // 0x1804e3993: mov rcx, rdx
    rcx = v4605;

    // 0x1804e399a: mov rdi, rdx
    rdi = v4605;

    // 0x1804e39bf: sub r15, r9
    r15 = t52;

    // 0x1804e39c9: imul r15, rax
    r15 = v4667;

    // 0x1804e39ec: mov rdi, r12
    rdi = v3165;

    // 0x1804e39ef: xor rdi, rdx
    rdi = v4718;

    // 0x1804e39f6: mov rcx, rdi
    rcx = v4729;

    // 0x1804e39fd: mov r10, rdi
    r10 = v4729;

    // 0x1804e3a2f: mov rdi, r12
    rdi = v3165;

    // 0x1804e3a32: xor rdi, rsi
    rdi = v4802;

    // 0x1804e3a39: mov rcx, rdi
    rcx = v4813;

    // 0x1804e3a40: mov r10, rdi
    r10 = v4813;

    // 0x1804e3a47: shr r10, cl
    r10 = v4828;

    // 0x1804e3a72: mov rdi, r12
    rdi = v3165;

    // 0x1804e3a75: xor rdi, rsi
    rdi = v4879;

    // 0x1804e3a7c: mov rcx, rdi
    rcx = v4890;

    // 0x1804e3a83: mov r10, rdi
    r10 = v4890;

    // 0x1804e3a93: mov rbx, r11
    rbx = v4926;

    // 0x1804e3aab: mov rax, r10
    rax = v4957;

    // 0x1804e3aae: sub rax, r9
    rax = t53;

    // 0x1804e3ab1: sub rax, r15
    rax = t54;

    // 0x1804e3abe: add rdi, rax
    rdi = t55;

    // 0x1804e3ace: mov rax, rsi
    rax = v5003;

    // 0x1804e3ad1: xor rax, r8
    rax = v5005;

    // 0x1804e3ad8: mov rcx, rax
    rcx = v5016;

    // 0x1804e3adf: mov rdx, rax
    rdx = v5016;

    // 0x1804e3af6: mov r11, rsi
    r11 = v5003;

    // 0x1804e3af9: xor r11, r10
    r11 = v5052;

    // 0x1804e3b00: mov rcx, r11
    rcx = v5063;

    // 0x1804e3b07: mov rax, r11
    rax = v5063;

    // 0x1804e3b29: mov r10, rsi
    r10 = v5003;

    // 0x1804e3b2c: xor r10, r8
    r10 = v5114;

    // 0x1804e3b33: mov rcx, r10
    rcx = v5125;

    // 0x1804e3b3a: mov r11, r10
    r11 = v5125;

    // 0x1804e3b6c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3071;

    // 0x1804e3b76: lea r14, [r15 + rdi]
    r14 = v4688;

    // 0x1804e3b7a: add r14, r9
    r14 = t56;

    // 0x1804e3b87: sub rdx, r14
    rdx = t57;

    // 0x1804e3b92: imul rdx, r10
    rdx = v5217;

    // 0x1804e3b96: or r8, rcx
    r8 = v5156;

    // 0x1804e3ba9: mov r10, rsi
    r10 = v5003;

    // 0x1804e3bac: xor r10, r8
    r10 = v5258;

    // 0x1804e3bb3: mov rcx, r10
    rcx = v5269;

    // 0x1804e3bba: mov r11, r10
    r11 = v5269;

    // 0x1804e3beb: mov r11, r8
    r11 = v5332;

    // 0x1804e3bfc: xor rsi, r8
    rsi = v5352;

    // 0x1804e3c03: mov rcx, rsi
    rcx = v5361;

    // 0x1804e3c0a: mov r10, rsi
    r10 = v5361;

    // 0x1804e3c22: mov rax, r10
    rax = v5401;

    // 0x1804e3c25: sub rax, r9
    rax = t58;

    // 0x1804e3c28: sub rax, r15
    rax = t59;

    // 0x1804e3c2b: sub rax, rdi
    rax = v5429;

    // 0x1804e3c2e: sub rax, rdx
    rax = t60;

    // 0x1804e3c3b: add rcx, rax
    rcx = t61;

    // 0x1804e3c3e: add r14, qword ptr [rbp - 0x70]
    r14 = t62;

    // 0x1804e3c42: add r14, rdx
    r14 = t63;

    // 0x1804e3c45: imul rcx, r11
    rcx = v5455;

    // 0x1804e3c53: add r14, rax
    r14 = t64;

    // 0x1804e3c56: add r14, rcx
    r14 = t65;

    // 0x1804e3c5d: mov r14, r12
    r14 = v3165;

    // 0x1804e3c60: mov rcx, r12
    rcx = v3165;

    // 0x1804e3c63: mov rsi, qword ptr [rbp - 8]
    rsi = v3054;

    // 0x1804e3c6e: lea r15d, [r12 + rsi]
    r15 = t66;

    // 0x1804e3c72: mov r9d, r15d
    r9 = t66;

    // 0x1804e3c75: sub r15d, ecx
    r15 = t66;

    // 0x1804e3c78: sub r15d, ecx
    r15 = t66;

    // 0x1804e3c7b: mov rdx, rsi
    rdx = v5516;

    // 0x1804e3c7e: shr rdx, 0x16
    rdx = t67;

    // 0x1804e3c82: mov rax, r12
    rax = v3165;

    // 0x1804e3c90: mov edi, esi
    rdi = t68;

    // 0x1804e3c92: and edi, ecx
    rdi = t69;

    // 0x1804e3c94: and r9d, ecx
    r9 = t70;

    // 0x1804e3c97: mov r13d, r15d
    r13 = t66;

    // 0x1804e3c9a: and r13d, ecx
    r13 = t71;

    // 0x1804e3c9d: add r15d, 0x268be2
    r15 = t72;

    // 0x1804e3ca4: and r15d, ecx
    r15 = t73;

    // 0x1804e3ca7: mov r12, rsi
    r12 = v5516;

    // 0x1804e3caa: shr r12, 0x17
    r12 = t74;

    // 0x1804e3cae: mov r11, r14
    r11 = v5512;

    // 0x1804e3cb5: lea r8d, [r11 + r12]
    r8 = t75;

    // 0x1804e3cb9: and r12d, ecx
    r12 = t76;

    // 0x1804e3cce: add r8d, ebx
    r8 = t75;

    // 0x1804e3cd1: mov edi, r8d
    rdi = t75;

    // 0x1804e3cd4: and edi, ecx
    rdi = t77;

    // 0x1804e3cd6: sub r8d, edx
    r8 = t75;

    // 0x1804e3cd9: sub r8d, r10d
    r8 = t75;

    // 0x1804e3cdc: mov r9d, r8d
    r9 = t75;

    // 0x1804e3cdf: and r9d, ecx
    r9 = t78;

    // 0x1804e3ce5: adc r8d, 0x75d577
    r8 = t79;

    // 0x1804e3cec: and ecx, r8d
    rcx = t80;

    // 0x1804e3cef: shl r8, 0x17
    r8 = t81;

    // 0x1804e3cf3: or r15, r8
    r15 = t82;

    // 0x1804e3cf6: mov rax, rsi
    rax = v5516;

    // 0x1804e3cf9: shr rsi, 0x2d
    rsi = t83;

    // 0x1804e3cfd: mov r8, r14
    r8 = v5512;

    // 0x1804e3d07: mov r8, rax
    r8 = v5776;

    // 0x1804e3d0a: shr r8, 0x2e
    r8 = t84;

    // 0x1804e3d0e: mov r13, r14
    r13 = v5512;

    // 0x1804e3d1a: seta al
    rax = t85;

    // 0x1804e3d31: or r12d, eax
    r12 = t86;

    // 0x1804e3d54: add r13d, r8d
    r13 = t87;

    // 0x1804e3d5a: adc r13d, r12d
    r13 = t88;

    // 0x1804e3d5d: sub r13d, edi
    r13 = t88;

    // 0x1804e3d6a: and rax, r15
    rax = t89;

    // 0x1804e3d6d: add r13d, 0x1e2ed
    r13 = t90;

    // 0x1804e3d74: shl r13, 0x2e
    r13 = t91;

    // 0x1804e3d78: or rax, r13
    rax = t92;

    // 0x1804e3d7b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3577;

    // 0x1804e3d87: or rcx, qword ptr [rbp - 0x90]
    rcx = v2900;

    // 0x1804e3d8e: mov r12, qword ptr [rbp - 0x30]
    r12 = v4926;

    // 0x1804e3d92: or r12, qword ptr [rbp - 0x28]
    r12 = v5225;

    // 0x1804e3d96: mov r13, qword ptr [rbp - 0x48]
    r13 = v5332;

    // 0x1804e3d9a: or rcx, r13
    rcx = v6041;

    // 0x1804e3da0: mov r15, qword ptr [rbp - 8]
    r15 = v3054;

    // 0x1804e3da4: mov rdx, r15
    rdx = v6057;

    // 0x1804e3da7: sub rdx, rax
    rdx = t93;

    // 0x1804e3daa: imul rdx, rcx
    rdx = v6061;

    // 0x1804e3dae: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5518;

    // 0x1804e3db2: add rdi, rdi
    rdi = v6073;

    // 0x1804e3db5: lea rcx, [r14 + r15]
    rcx = v6057;

    // 0x1804e3db9: mov rsi, rcx
    rsi = v6083;

    // 0x1804e3dbc: sub rcx, rdi
    rcx = v6083;

    // 0x1804e3dbf: mov r8, r15
    r8 = v6057;

    // 0x1804e3dc2: mov rdi, r15
    rdi = v6057;

    // 0x1804e3dc5: shr r15, 0x25
    r15 = t94;

    // 0x1804e3dc9: mov r9, r14
    r9 = v5512;

    // 0x1804e3dd3: add rdx, rax
    rdx = t95;

    // 0x1804e3de0: and r8, r10
    r8 = t96;

    // 0x1804e3de3: and rsi, r10
    rsi = t97;

    // 0x1804e3de6: mov r11, rcx
    r11 = v6087;

    // 0x1804e3de9: and r11, r10
    r11 = t98;

    // 0x1804e3df6: add rcx, rbx
    rcx = t99;

    // 0x1804e3dfd: shr rdi, 0x26
    rdi = t100;

    // 0x1804e3e07: seta r14b
    r14 = t101;

    // 0x1804e3e0b: add edi, r9d
    rdi = t102;

    // 0x1804e3e0e: and rcx, r10
    rcx = t103;

    // 0x1804e3e14: adc edi, r14d
    rdi = t104;

    // 0x1804e3e1a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5493;

    // 0x1804e3e1e: mov r9, qword ptr [rbp - 0x60]
    r9 = v2673;

    // 0x1804e3e29: sbb edi, r15d
    rdi = t105;

    // 0x1804e3e2c: add edi, 0x1e2edeb
    rdi = t106;

    // 0x1804e3e32: shl rdi, 0x26
    rdi = t107;

    // 0x1804e3e36: or rdi, rcx
    rdi = t108;

    // 0x1804e3e43: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3137;

    // 0x1804e3e47: imul r11, rdx
    r11 = t109;

    // 0x1804e3e4b: sub rdx, rdi
    rdx = t110;

    // 0x1804e3e4e: mov rcx, rdx
    rcx = v6303;

    // 0x1804e3e51: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4192;

    // 0x1804e3e55: imul rcx, rsi
    rcx = v6311;

    // 0x1804e3e5d: add rdi, rcx
    rdi = t111;

    // 0x1804e3e60: mov r8, qword ptr [rbp - 0x20]
    r8 = v3081;

    // 0x1804e3e64: sub r8, rdi
    r8 = t112;

    // 0x1804e3e67: mov rcx, r8
    rcx = v6340;

    // 0x1804e3e6a: mov r10, qword ptr [rbp - 0x58]
    r10 = v4416;

    // 0x1804e3e6e: imul rcx, r10
    rcx = t113;

    // 0x1804e3e72: sub rax, rdi
    rax = t114;

    // 0x1804e3e75: sub rax, rcx
    rax = t115;

    // 0x1804e3e78: sub r8, rcx
    r8 = t116;

    // 0x1804e3e7b: add rcx, rdi
    rcx = t117;

    // 0x1804e3e7e: mov r14, qword ptr [rbp - 0x50]
    r14 = v4675;

    // 0x1804e3e82: imul rax, r14
    rax = v6364;

    // 0x1804e3e86: add rcx, rax
    rcx = t118;

    // 0x1804e3e89: sub r8, rax
    r8 = t119;

    // 0x1804e3e8c: mov r15, r13
    r15 = v6041;

    // 0x1804e3e8f: or r12, r13
    r12 = v6034;

    // 0x1804e3e96: imul r8, r12
    r8 = v6402;

    // 0x1804e3e9a: add r8, rcx
    r8 = t120;

    // 0x1804e3eab: mov r13, qword ptr [rbp - 0x40]
    r13 = v3577;

    // 0x1804e3eb2: mov r9, qword ptr [rbp - 0x98]
    r9 = v3562;

    // 0x1804e3ec9: imul r9, rsi
    r9 = v6476;

    // 0x1804e3ed3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3094;

    // 0x1804e3eda: lea rcx, [r8 + r12]
    rcx = t121;

    // 0x1804e3ede: imul rcx, r10
    rcx = t122;

    // 0x1804e3ef2: mov rsi, r9
    rsi = v6488;

    // 0x1804e3ef5: sub rax, rcx
    rax = t123;

    // 0x1804e3f02: add r9, rax
    r9 = t124;

    // 0x1804e3f05: imul r9, r14
    r9 = v6541;

    // 0x1804e3f09: mov rax, r14
    rax = v6388;

    // 0x1804e3f16: imul r10, r12
    r10 = t125;

    // 0x1804e3f1a: add r10, r8
    r10 = t126;

    // 0x1804e3f1d: sub r10, rcx
    r10 = t127;

    // 0x1804e3f20: sub r10, r9
    r10 = t128;

    // 0x1804e3f3c: sub rbx, rcx
    rbx = t129;

    // 0x1804e3f3f: sub rbx, r9
    rbx = t130;

    // 0x1804e3f42: sub rbx, r10
    rbx = v6625;

    // 0x1804e3f4f: add r14, rbx
    r14 = t131;

    // 0x1804e3f5c: imul rbx, r12
    rbx = t132;

    // 0x1804e3f60: add rbx, r8
    rbx = t133;

    // 0x1804e3f63: sub rbx, rcx
    rbx = t134;

    // 0x1804e3f66: add rcx, rsi
    rcx = t135;

    // 0x1804e3f69: sub rbx, r9
    rbx = t136;

    // 0x1804e3f6c: add rcx, r9
    rcx = t137;

    // 0x1804e3f6f: sub rbx, r10
    rbx = v6681;

    // 0x1804e3f72: add rcx, r10
    rcx = v6689;

    // 0x1804e3f75: imul r14, qword ptr [rbp - 0x28]
    r14 = v6643;

    // 0x1804e3f7a: sub rbx, r14
    rbx = t138;

    // 0x1804e3f7d: add rcx, r14
    rcx = t139;

    // 0x1804e3f8a: add r8, rcx
    r8 = t140;

    // 0x1804e3f8d: imul rbx, r15
    rbx = v6717;

    // 0x1804e3f91: add r8, rbx
    r8 = t141;

    // 0x1804e3f94: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x1804e3f9c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3107;

    // 0x1804e3fa3: sub r8, qword ptr [rbp - 0xa0]
    r8 = t142;

    // 0x1804e3faa: sub r8, qword ptr [rbp - 0xb8]
    r8 = t143;

    // 0x1804e3fb1: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3197;

    // 0x1804e3fb8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4192;

    // 0x1804e3fbc: imul r9, rbx
    r9 = v6786;

    // 0x1804e3fc0: sub r8, r9
    r8 = t144;

    // 0x1804e3fcd: add r8, rcx
    r8 = t145;

    // 0x1804e3fd0: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3237;

    // 0x1804e3fe1: mov r12, qword ptr [rbp - 0x58]
    r12 = v4416;

    // 0x1804e3fe5: mov rcx, r12
    rcx = v6830;

    // 0x1804e3fe8: imul rcx, r8
    rcx = t146;

    // 0x1804e3fec: sub r10, rcx
    r10 = t147;

    // 0x1804e3fef: sub r8, rcx
    r8 = t148;

    // 0x1804e3ff2: add r9, rcx
    r9 = t149;

    // 0x1804e3ff5: imul r10, rax
    r10 = v6838;

    // 0x1804e3ff9: sub r8, r10
    r8 = t150;

    // 0x1804e3ffc: add r9, r10
    r9 = t151;

    // 0x1804e3fff: mov r15, qword ptr [rbp - 0x18]
    r15 = v6412;

    // 0x1804e4003: imul r8, r15
    r8 = v6866;

    // 0x1804e4007: add r9, r8
    r9 = t152;

    // 0x1804e401b: mov r14, r13
    r14 = v6455;

    // 0x1804e403e: imul r9, rbx
    r9 = v6937;

    // 0x1804e4045: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3122;

    // 0x1804e404c: sub r8, r9
    r8 = t153;

    // 0x1804e4059: add rcx, r8
    rcx = t154;

    // 0x1804e405c: mov r8, r12
    r8 = v6830;

    // 0x1804e405f: imul r8, rcx
    r8 = t155;

    // 0x1804e4073: sub r10, r8
    r10 = t156;

    // 0x1804e4080: add rbx, r10
    rbx = t157;

    // 0x1804e4083: sub rcx, r8
    rcx = t158;

    // 0x1804e4086: add r8, r9
    r8 = t159;

    // 0x1804e4089: imul rbx, rax
    rbx = v7010;

    // 0x1804e408d: sub rcx, rbx
    rcx = t160;

    // 0x1804e4090: add r8, rbx
    r8 = t161;

    // 0x1804e409d: add r9, r8
    r9 = t162;

    // 0x1804e40a0: imul rcx, r15
    rcx = v7038;

    // 0x1804e40a4: add r9, rcx
    r9 = t163;

    // 0x1804e40ae: sub rdx, qword ptr [rbp - 8]
    rdx = t164;

    // 0x1804e40b2: sub r11, rdi
    r11 = t165;

    // 0x1804e40b5: imul r11, r12
    r11 = t166;

    // 0x1804e40b9: add rdi, r11
    rdi = t167;

    // 0x1804e40bc: sub rdx, r11
    rdx = t168;

    // 0x1804e40bf: mov rcx, r15
    rcx = v6882;

    // 0x1804e40c5: imul rdx, rcx
    rdx = v7115;

    // 0x1804e40c9: add rdx, rdi
    rdx = t169;

    // 0x1804e40d3: mov rdx, rsi
    rdx = v6755;

    // 0x1804e40e0: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4064;

    // 0x1804e40f5: add r15, rsi
    r15 = v7165;

    // 0x1804e40f8: mov r8, qword ptr [rbp - 0x38]
    r8 = v4192;

    // 0x1804e40fc: imul r15, r8
    r15 = v7167;

    // 0x1804e4110: imul rdi, r12
    rdi = t170;

    // 0x1804e4114: or r12, r8
    r12 = t171;

    // 0x1804e412e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3150;

    // 0x1804e4146: imul r12, r9
    r12 = t172;

    // 0x1804e4157: add r12, r8
    r12 = t173;

    // 0x1804e415a: sub r9, r12
    r9 = t174;

    // 0x1804e4167: add r8, r9
    r8 = t175;

    // 0x1804e416a: imul r8, rax
    r8 = v7276;

    // 0x1804e417c: sub r10, r12
    r10 = t176;

    // 0x1804e417f: add r9, r10
    r9 = v7294;

    // 0x1804e4182: sub r9, r8
    r9 = t177;

    // 0x1804e4185: mov r14, qword ptr [rbp - 0x30]
    r14 = v4926;

    // 0x1804e418d: mov rax, qword ptr [rbp - 0x20]
    rax = v6591;

    // 0x1804e4191: sub rax, r12
    rax = t178;

    // 0x1804e4194: sub rax, r8
    rax = t179;

    // 0x1804e4197: sub rax, r9
    rax = v7334;

    // 0x1804e41a4: add r11, rax
    r11 = t180;

    // 0x1804e41b5: add rax, r10
    rax = v7294;

    // 0x1804e41b8: sub rax, r8
    rax = t181;

    // 0x1804e41bb: add r8, r12
    r8 = t182;

    // 0x1804e41be: sub rax, r9
    rax = v7374;

    // 0x1804e41c1: add r8, r9
    r8 = v7382;

    // 0x1804e41c4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5225;

    // 0x1804e41c8: imul r11, rbx
    r11 = v7352;

    // 0x1804e41cc: sub rax, r11
    rax = t183;

    // 0x1804e41cf: add r8, r11
    r8 = t184;

    // 0x1804e41dc: add rcx, r8
    rcx = t185;

    // 0x1804e41df: mov r12, qword ptr [rbp - 0x48]
    r12 = v5332;

    // 0x1804e41e3: imul rax, r12
    rax = v7412;

    // 0x1804e41e7: add rcx, rax
    rcx = t186;

    // 0x1804e41f1: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2792;

    // 0x1804e41f8: mov r9, qword ptr [rbp - 0x70]
    r9 = v3014;

    // 0x1804e4218: mov r11, r14
    r11 = v7318;

    // 0x1804e421b: sub rax, rcx
    rax = v7467;

    // 0x1804e422b: imul r8, rbx
    r8 = v7503;

    // 0x1804e422f: mov rax, qword ptr [rbp - 0x80]
    rax = v5401;

    // 0x1804e4236: sub rax, rcx
    rax = v7517;

    // 0x1804e423c: mov r14, rax
    r14 = v7533;

    // 0x1804e424c: add r8, rcx
    r8 = v7511;

    // 0x1804e425c: imul rax, r12
    rax = v7545;

    // 0x1804e4288: add rax, qword ptr [rbp - 0xa8]
    rax = t187;

    // 0x1804e42a4: sub rsi, rdi
    rsi = t188;

    // 0x1804e42b1: add rcx, rsi
    rcx = t189;

    // 0x1804e42b4: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7652;

    // 0x1804e42b9: sub rsi, rcx
    rsi = t190;

    // 0x1804e42c6: add r8, rsi
    r8 = t191;

    // 0x1804e42cd: sub rsi, r8
    rsi = v7664;

    // 0x1804e42da: add r9, rsi
    r9 = t192;

    // 0x1804e42dd: imul r9, rbx
    r9 = v7696;

    // 0x1804e42e1: sub rsi, r9
    rsi = t193;

    // 0x1804e42ee: add rsi, r11
    rsi = t194;

    // 0x1804e42f1: add rsi, 0x1fd5
    rsi = t195;

    // 0x1804e42f8: imul rsi, r12
    rsi = v7726;

    // 0x1804e42fc: add rax, r10
    rax = v7463;

    // 0x1804e4302: add rax, rdi
    rax = t196;

    // 0x1804e4305: add rax, rcx
    rax = t197;

    // 0x1804e4308: add rax, r8
    rax = v7762;

    // 0x1804e430b: add rax, r9
    rax = t198;

    // 0x1804e430e: add rax, rsi
    rax = t199;

    // 0x1804e431b: add rcx, rax
    rcx = t200;

    // 0x1804e431e: add rcx, qword ptr [rbp - 0x10]
    rcx = t201;

    // 0x1804e4322: mov r12, rdx
    r12 = v7155;

    // 0x1804e432c: pop rbp
    rbp = v2057;

    // 0x1804e336b: mov rbp, rsp
    rbp = v7827;

    // 0x1804e3375: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x1804e337a: mov r14, qword ptr [r12 + 0x198]
    r14 = v7575;

    // 0x1804e339c: setb dil
    rdi = t202;

    // 0x1804e33b9: mov rsi, rcx
    rsi = v7893;

    // 0x1804e33d6: mov r9, r8
    r9 = v7926;

    // 0x1804e33d9: imul r9, rdx
    r9 = v7934;

    // 0x1804e342b: imul r11, rsi
    r11 = v8016;

    // 0x1804e344c: mov r9, qword ptr [r12]
    r9 = v6237;

    // 0x1804e345e: mov r9, qword ptr [r12 + 8]
    r9 = v6122;

    // 0x1804e346b: mov r13, r15
    r13 = v8045;

    // 0x1804e346e: add rax, r8
    rax = v8092;

    // 0x1804e3471: mov r8, qword ptr [r12 + 0x38]
    r8 = v6434;

    // 0x1804e347a: mov r8, qword ptr [r12 + 0x78]
    r8 = v6747;

    // 0x1804e3486: mov r8, qword ptr [r12 + 0x80]
    r8 = v6888;

    // 0x1804e3495: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1804e349d: mov r8, qword ptr [r12 + 0xc8]
    r8 = v7068;

    // 0x1804e34ac: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x1804e34b4: mov r8, qword ptr [r12 + 0x138]
    r8 = v7136;

    // 0x1804e34c0: mov r8, qword ptr [r12 + 0x170]
    r8 = v7444;

    // 0x1804e34f7: mov r9, r8
    r9 = v8226;

    // 0x1804e351e: mov rbx, r9
    rbx = v8250;

    // 0x1804e3535: mov rax, r8
    rax = v8254;

    // 0x1804e3538: imul rax, rdx
    rax = v8313;

    // 0x1804e353f: imul r9, rsi
    r9 = v8319;

    // 0x1804e3546: mov r8, rcx
    r8 = v8331;

    // 0x1804e35cc: mov r11, r13
    r11 = v8128;

    // 0x1804e35e8: mov r8, rcx
    r8 = v8331;

    // 0x1804e35fb: or dil, sil
    rdi = t203;

    // 0x1804e3602: imul rdi, r9
    rdi = v8569;

    // 0x1804e361d: mov eax, dword ptr [rdi + rax]
    rax = t204;

    // 0x1804e3631: mov r13, r14
    r13 = v7851;

    // 0x1804e3654: imul rax, rdx
    rax = v8663;

    // 0x1804e3678: imul r8, rsi
    r8 = v8702;

    // 0x1804e3699: add rax, rdi
    rax = v8748;

    // 0x1804e36b4: mov r9, r12
    r9 = v8222;

    // 0x1804e36b7: xor r9, rdi
    r9 = v8781;

    // 0x1804e36be: mov rcx, r9
    rcx = v8792;

    // 0x1804e36c5: mov r8, r9
    r8 = v8792;

    // 0x1804e36d9: mov rbx, r12
    rbx = v8222;

    // 0x1804e36dc: xor rbx, r11
    rbx = v8821;

    // 0x1804e36e3: mov rcx, rbx
    rcx = v8832;

    // 0x1804e36ea: mov rax, rbx
    rax = v8832;

    // 0x1804e371c: mov r9, r12
    r9 = v8222;

    // 0x1804e371f: xor r9, r8
    r9 = v8900;

    // 0x1804e3726: mov rcx, r9
    rcx = v8911;

    // 0x1804e372d: mov r11, r9
    r11 = v8911;

    // 0x1804e3758: mov r11, r12
    r11 = v8222;

    // 0x1804e375b: xor r11, r9
    r11 = v8967;

    // 0x1804e3762: mov rcx, r11
    rcx = v8978;

    // 0x1804e3769: mov rbx, r11
    rbx = v8978;

    // 0x1804e379c: mov r9, r12
    r9 = v8222;

    // 0x1804e379f: xor r9, r8
    r9 = v9050;

    // 0x1804e37a6: mov rcx, r9
    rcx = v9061;

    // 0x1804e37ad: mov r11, r9
    r11 = v9061;

    // 0x1804e37d8: mov r15, rax
    r15 = v9122;

    // 0x1804e37ec: mov r9, r10
    r9 = v8192;

    // 0x1804e37ef: xor r9, rax
    r9 = t205;

    // 0x1804e37f2: imul r9, rax
    r9 = t206;

    // 0x1804e37f6: mov rcx, r9
    rcx = v9153;

    // 0x1804e37f9: shr rcx, 0x3c
    rcx = t207;

    // 0x1804e37fd: mov r8, r9
    r8 = v9153;

    // 0x1804e3800: shr r8, 0x20
    r8 = t208;

    // 0x1804e3804: shr r8, cl
    r8 = t209;

    // 0x1804e3811: mov rbx, r10
    rbx = v8192;

    // 0x1804e3814: xor rbx, r11
    rbx = t210;

    // 0x1804e3817: imul rbx, r11
    rbx = t211;

    // 0x1804e381b: mov rcx, rbx
    rcx = v9193;

    // 0x1804e381e: shr rcx, 0x3c
    rcx = t212;

    // 0x1804e3822: mov r14, rbx
    r14 = v9193;

    // 0x1804e3825: shr r14, 0x20
    r14 = t213;

    // 0x1804e3829: shr r14, cl
    r14 = t214;

    // 0x1804e382c: xor r8, r9
    r8 = t215;

    // 0x1804e382f: imul r8, rax
    r8 = t216;

    // 0x1804e3833: xor r14, rbx
    r14 = t217;

    // 0x1804e3836: imul r14, r11
    r14 = t218;

    // 0x1804e3851: sub rax, rdi
    rax = v9268;

    // 0x1804e3854: imul rax, rcx
    rax = v9270;

    // 0x1804e3858: xor r14, r8
    r14 = t219;

    // 0x1804e386b: sete r9b
    r9 = t220;

    // 0x1804e386f: and r9d, edx
    r9 = t221;

    // 0x1804e387c: mov r11, r10
    r11 = v8192;

    // 0x1804e387f: xor r11, rdx
    r11 = t222;

    // 0x1804e3882: imul r11, rdx
    r11 = t223;

    // 0x1804e3886: mov rcx, r11
    rcx = v9327;

    // 0x1804e3889: shr rcx, 0x3c
    rcx = t224;

    // 0x1804e388d: mov rbx, r11
    rbx = v9327;

    // 0x1804e3890: shr rbx, 0x20
    rbx = t225;

    // 0x1804e3894: shr rbx, cl
    rbx = t226;

    // 0x1804e3897: xor rbx, r11
    rbx = t227;

    // 0x1804e389a: imul rbx, rdx
    rbx = t228;

    // 0x1804e389e: xor rbx, r8
    rbx = t229;

    // 0x1804e38b0: sete dl
    rdx = t230;

    // 0x1804e38bd: mov rbx, r10
    rbx = v8192;

    // 0x1804e38c0: xor rbx, r11
    rbx = t231;

    // 0x1804e38c3: imul rbx, r11
    rbx = t232;

    // 0x1804e38c7: mov rcx, rbx
    rcx = v9404;

    // 0x1804e38ca: shr rcx, 0x3c
    rcx = t233;

    // 0x1804e38ce: mov r14, rbx
    r14 = v9404;

    // 0x1804e38d1: shr r14, 0x20
    r14 = t234;

    // 0x1804e38d5: shr r14, cl
    r14 = t235;

    // 0x1804e38d8: xor r14, rbx
    r14 = t236;

    // 0x1804e38db: imul r14, r11
    r14 = t237;

    // 0x1804e38df: xor r14, r8
    r14 = t238;

    // 0x1804e38f4: sete cl
    rcx = t239;

    // 0x1804e38f7: and ecx, edx
    rcx = t240;

    // 0x1804e38f9: and ecx, r9d
    rcx = t241;

    // 0x1804e38fc: mov r11, rcx
    r11 = v9474;

    // 0x1804e390d: xor r10, rdx
    r10 = t242;

    // 0x1804e3910: imul r10, rdx
    r10 = t243;

    // 0x1804e3914: mov rcx, r10
    rcx = v9503;

    // 0x1804e3917: shr rcx, 0x3c
    rcx = t244;

    // 0x1804e391b: mov r9, r10
    r9 = v9503;

    // 0x1804e391e: shr r9, 0x20
    r9 = t245;

    // 0x1804e3922: shr r9, cl
    r9 = t246;

    // 0x1804e3925: xor r9, r10
    r9 = t247;

    // 0x1804e3928: imul r9, rdx
    r9 = t248;

    // 0x1804e392c: xor r9, r8
    r9 = t249;

    // 0x1804e3936: add rax, rdi
    rax = v9278;

    // 0x1804e3939: mov rcx, r9
    rcx = v9543;

    // 0x1804e393c: sub rcx, rax
    rcx = t250;

    // 0x1804e3949: add r9, rcx
    r9 = t251;

    // 0x1804e394c: imul r9, r11
    r9 = t252;

    // 0x1804e395a: mov rdi, r12
    rdi = v8222;

    // 0x1804e395d: xor rdi, rdx
    rdi = v9593;

    // 0x1804e3964: mov rcx, rdi
    rcx = v9604;

    // 0x1804e396b: mov r8, rdi
    r8 = v9604;

    // 0x1804e3975: add r9, rax
    r9 = t253;

    // 0x1804e3989: mov rdx, r12
    rdx = v8222;

    // 0x1804e398c: xor rdx, rax
    rdx = v9652;

    // 0x1804e3993: mov rcx, rdx
    rcx = v9663;

    // 0x1804e399a: mov rdi, rdx
    rdi = v9663;

    // 0x1804e39bf: sub r15, r9
    r15 = t254;

    // 0x1804e39c9: imul r15, rax
    r15 = v9725;

    // 0x1804e39ec: mov rdi, r12
    rdi = v8222;

    // 0x1804e39ef: xor rdi, rdx
    rdi = v9776;

    // 0x1804e39f6: mov rcx, rdi
    rcx = v9787;

    // 0x1804e39fd: mov r10, rdi
    r10 = v9787;

    // 0x1804e3a2f: mov rdi, r12
    rdi = v8222;

    // 0x1804e3a32: xor rdi, rsi
    rdi = v9860;

    // 0x1804e3a39: mov rcx, rdi
    rcx = v9871;

    // 0x1804e3a40: mov r10, rdi
    r10 = v9871;

    // 0x1804e3a47: shr r10, cl
    r10 = v9886;

    // 0x1804e3a72: mov rdi, r12
    rdi = v8222;

    // 0x1804e3a75: xor rdi, rsi
    rdi = v9937;

    // 0x1804e3a7c: mov rcx, rdi
    rcx = v9948;

    // 0x1804e3a83: mov r10, rdi
    r10 = v9948;

    // 0x1804e3a93: mov rbx, r11
    rbx = v9984;

    // 0x1804e3aab: mov rax, r10
    rax = v10015;

    // 0x1804e3aae: sub rax, r9
    rax = t255;

    // 0x1804e3ab1: sub rax, r15
    rax = t256;

    // 0x1804e3abe: add rdi, rax
    rdi = t257;

    // 0x1804e3ac1: mov esi, dword ptr [rbp - 0x68]
    rsi = t258;

    // 0x1804e3ace: mov rax, rsi
    rax = v10062;

    // 0x1804e3ad1: xor rax, r8
    rax = t259;

    // 0x1804e3ad4: imul rax, r8
    rax = t260;

    // 0x1804e3ad8: mov rcx, rax
    rcx = v10075;

    // 0x1804e3adb: shr rcx, 0x3c
    rcx = t261;

    // 0x1804e3adf: mov rdx, rax
    rdx = v10075;

    // 0x1804e3ae2: shr rdx, 0x20
    rdx = t262;

    // 0x1804e3ae6: shr rdx, cl
    rdx = t263;

    // 0x1804e3ae9: xor rdx, rax
    rdx = t264;

    // 0x1804e3af6: mov r11, rsi
    r11 = v10062;

    // 0x1804e3af9: xor r11, r10
    r11 = t265;

    // 0x1804e3afc: imul r11, r10
    r11 = t266;

    // 0x1804e3b00: mov rcx, r11
    rcx = v10122;

    // 0x1804e3b03: shr rcx, 0x3c
    rcx = t267;

    // 0x1804e3b07: mov rax, r11
    rax = v10122;

    // 0x1804e3b0a: shr rax, 0x20
    rax = t268;

    // 0x1804e3b0e: shr rax, cl
    rax = t269;

    // 0x1804e3b11: imul rdx, r8
    rdx = t270;

    // 0x1804e3b15: xor rax, r11
    rax = t271;

    // 0x1804e3b18: imul rax, r10
    rax = t272;

    // 0x1804e3b1c: xor rdx, rax
    rdx = t273;

    // 0x1804e3b29: mov r10, rsi
    r10 = v10062;

    // 0x1804e3b2c: xor r10, r8
    r10 = t274;

    // 0x1804e3b2f: imul r10, r8
    r10 = t275;

    // 0x1804e3b33: mov rcx, r10
    rcx = v10184;

    // 0x1804e3b36: shr rcx, 0x3c
    rcx = t276;

    // 0x1804e3b3a: mov r11, r10
    r11 = v10184;

    // 0x1804e3b3d: shr r11, 0x20
    r11 = t277;

    // 0x1804e3b41: shr r11, cl
    r11 = t278;

    // 0x1804e3b4e: xor rcx, rdx
    rcx = t279;

    // 0x1804e3b51: xor r11, r10
    r11 = t280;

    // 0x1804e3b54: imul r11, r8
    r11 = t281;

    // 0x1804e3b58: xor r11, rax
    r11 = t282;

    // 0x1804e3b65: xor r8, r11
    r8 = t283;

    // 0x1804e3b6c: mov r11, qword ptr [rbp - 0x10]
    r11 = v8128;

    // 0x1804e3b76: lea r14, [r15 + rdi]
    r14 = v9746;

    // 0x1804e3b7a: add r14, r9
    r14 = t284;

    // 0x1804e3b87: sub rdx, r14
    rdx = t285;

    // 0x1804e3b96: or r8, rcx
    r8 = t286;

    // 0x1804e3b99: sete bl
    rbx = t287;

    // 0x1804e3ba9: mov r10, rsi
    r10 = v10062;

    // 0x1804e3bac: xor r10, r8
    r10 = t288;

    // 0x1804e3baf: imul r10, r8
    r10 = t289;

    // 0x1804e3bb3: mov rcx, r10
    rcx = v10328;

    // 0x1804e3bb6: shr rcx, 0x3c
    rcx = t290;

    // 0x1804e3bba: mov r11, r10
    r11 = v10328;

    // 0x1804e3bbd: shr r11, 0x20
    r11 = t291;

    // 0x1804e3bc1: shr r11, cl
    r11 = t292;

    // 0x1804e3bc4: xor r11, r10
    r11 = t293;

    // 0x1804e3bc7: imul r11, r8
    r11 = t294;

    // 0x1804e3bcb: xor r11, rax
    r11 = t295;

    // 0x1804e3be1: sete r8b
    r8 = t296;

    // 0x1804e3beb: mov r11, r8
    r11 = v10391;

    // 0x1804e3bfc: xor rsi, r8
    rsi = t297;

    // 0x1804e3bff: imul rsi, r8
    rsi = t298;

    // 0x1804e3c03: mov rcx, rsi
    rcx = v10420;

    // 0x1804e3c06: shr rcx, 0x3c
    rcx = t299;

    // 0x1804e3c0a: mov r10, rsi
    r10 = v10420;

    // 0x1804e3c0d: shr r10, 0x20
    r10 = t300;

    // 0x1804e3c11: shr r10, cl
    r10 = t301;

    // 0x1804e3c14: xor r10, rsi
    r10 = t302;

    // 0x1804e3c17: imul r10, r8
    r10 = t303;

    // 0x1804e3c1b: xor r10, rax
    r10 = t304;

    // 0x1804e3c22: mov rax, r10
    rax = v10460;

    // 0x1804e3c25: sub rax, r9
    rax = t305;

    // 0x1804e3c28: sub rax, r15
    rax = t306;

    // 0x1804e3c2b: sub rax, rdi
    rax = v10488;

    // 0x1804e3c2e: sub rax, rdx
    rax = v10496;

    // 0x1804e3c3b: add rcx, rax
    rcx = t307;

    // 0x1804e3c3e: add r14, qword ptr [rbp - 0x70]
    r14 = t308;

    // 0x1804e3c42: add r14, rdx
    r14 = v10522;

    // 0x1804e3c53: add r14, rax
    r14 = t309;

    // 0x1804e3c56: add r14, rcx
    r14 = v10544;

    // 0x1804e3c5d: mov r14, r12
    r14 = v8222;

    // 0x1804e3c60: mov rcx, r12
    rcx = v8222;

    // 0x1804e3c63: mov rsi, qword ptr [rbp - 8]
    rsi = v8111;

    // 0x1804e3c6e: lea r15d, [r12 + rsi]
    r15 = t310;

    // 0x1804e3c72: mov r9d, r15d
    r9 = t310;

    // 0x1804e3c75: sub r15d, ecx
    r15 = t310;

    // 0x1804e3c78: sub r15d, ecx
    r15 = t310;

    // 0x1804e3c7b: mov rdx, rsi
    rdx = v10575;

    // 0x1804e3c7e: shr rdx, 0x16
    rdx = t311;

    // 0x1804e3c82: mov rax, r12
    rax = v8222;

    // 0x1804e3c90: mov edi, esi
    rdi = t312;

    // 0x1804e3c92: and edi, ecx
    rdi = t313;

    // 0x1804e3c94: and r9d, ecx
    r9 = t314;

    // 0x1804e3c97: mov r13d, r15d
    r13 = t310;

    // 0x1804e3c9a: and r13d, ecx
    r13 = t315;

    // 0x1804e3c9d: add r15d, 0x268be2
    r15 = t316;

    // 0x1804e3ca4: and r15d, ecx
    r15 = t317;

    // 0x1804e3ca7: mov r12, rsi
    r12 = v10575;

    // 0x1804e3caa: shr r12, 0x17
    r12 = t318;

    // 0x1804e3cae: mov r11, r14
    r11 = v10571;

    // 0x1804e3cb5: lea r8d, [r11 + r12]
    r8 = t319;

    // 0x1804e3cb9: and r12d, ecx
    r12 = t320;

    // 0x1804e3cce: add r8d, ebx
    r8 = t319;

    // 0x1804e3cd1: mov edi, r8d
    rdi = t319;

    // 0x1804e3cd4: and edi, ecx
    rdi = t321;

    // 0x1804e3cd6: sub r8d, edx
    r8 = t319;

    // 0x1804e3cd9: sub r8d, r10d
    r8 = t319;

    // 0x1804e3cdc: mov r9d, r8d
    r9 = t319;

    // 0x1804e3cdf: and r9d, ecx
    r9 = t322;

    // 0x1804e3ce5: adc r8d, 0x75d577
    r8 = t323;

    // 0x1804e3cec: and ecx, r8d
    rcx = t324;

    // 0x1804e3cef: shl r8, 0x17
    r8 = t325;

    // 0x1804e3cf3: or r15, r8
    r15 = t326;

    // 0x1804e3cf6: mov rax, rsi
    rax = v10575;

    // 0x1804e3cf9: shr rsi, 0x2d
    rsi = t327;

    // 0x1804e3cfd: mov r8, r14
    r8 = v10571;

    // 0x1804e3d07: mov r8, rax
    r8 = v10835;

    // 0x1804e3d0a: shr r8, 0x2e
    r8 = t328;

    // 0x1804e3d0e: mov r13, r14
    r13 = v10571;

    // 0x1804e3d1a: seta al
    rax = t329;

    // 0x1804e3d31: or r12d, eax
    r12 = t330;

    // 0x1804e3d54: add r13d, r8d
    r13 = t331;

    // 0x1804e3d5a: adc r13d, r12d
    r13 = t332;

    // 0x1804e3d5d: sub r13d, edi
    r13 = t332;

    // 0x1804e3d6a: and rax, r15
    rax = t333;

    // 0x1804e3d6d: add r13d, 0x1e2ed
    r13 = t334;

    // 0x1804e3d74: shl r13, 0x2e
    r13 = t335;

    // 0x1804e3d78: or rax, r13
    rax = t336;

    // 0x1804e3d7b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8635;

    // 0x1804e3d87: or rcx, qword ptr [rbp - 0x90]
    rcx = v7957;

    // 0x1804e3d8e: mov r12, qword ptr [rbp - 0x30]
    r12 = v9984;

    // 0x1804e3d92: or r12, qword ptr [rbp - 0x28]
    r12 = v10284;

    // 0x1804e3d96: mov r13, qword ptr [rbp - 0x48]
    r13 = v10391;

    // 0x1804e3d9a: or rcx, r13
    rcx = v11100;

    // 0x1804e3d9d: or rcx, r12
    rcx = v11093;

    // 0x1804e3da0: mov r15, qword ptr [rbp - 8]
    r15 = v8111;

    // 0x1804e3da4: mov rdx, r15
    rdx = v11116;

    // 0x1804e3da7: sub rdx, rax
    rdx = t337;

    // 0x1804e3dae: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10577;

    // 0x1804e3db2: add rdi, rdi
    rdi = v11132;

    // 0x1804e3db5: lea rcx, [r14 + r15]
    rcx = v11116;

    // 0x1804e3db9: mov rsi, rcx
    rsi = v11142;

    // 0x1804e3dbc: sub rcx, rdi
    rcx = v11142;

    // 0x1804e3dbf: mov r8, r15
    r8 = v11116;

    // 0x1804e3dc2: mov rdi, r15
    rdi = v11116;

    // 0x1804e3dc5: shr r15, 0x25
    r15 = t338;

    // 0x1804e3dc9: mov r9, r14
    r9 = v10571;

    // 0x1804e3dd3: add rdx, rax
    rdx = v11064;

    // 0x1804e3de0: and r8, r10
    r8 = t339;

    // 0x1804e3de3: and rsi, r10
    rsi = t340;

    // 0x1804e3de6: mov r11, rcx
    r11 = v11146;

    // 0x1804e3de9: and r11, r10
    r11 = t341;

    // 0x1804e3df6: add rcx, rbx
    rcx = t342;

    // 0x1804e3dfd: shr rdi, 0x26
    rdi = t343;

    // 0x1804e3e07: seta r14b
    r14 = t344;

    // 0x1804e3e0b: add edi, r9d
    rdi = t345;

    // 0x1804e3e0e: and rcx, r10
    rcx = t346;

    // 0x1804e3e14: adc edi, r14d
    rdi = t347;

    // 0x1804e3e1a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10552;

    // 0x1804e3e1e: mov r9, qword ptr [rbp - 0x60]
    r9 = v7812;

    // 0x1804e3e29: sbb edi, r15d
    rdi = t348;

    // 0x1804e3e2c: add edi, 0x1e2edeb
    rdi = t349;

    // 0x1804e3e32: shl rdi, 0x26
    rdi = t350;

    // 0x1804e3e36: or rdi, rcx
    rdi = t351;

    // 0x1804e3e43: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8194;

    // 0x1804e3e47: imul r11, rdx
    r11 = t352;

    // 0x1804e3e4b: sub rdx, rdi
    rdx = t353;

    // 0x1804e3e4e: mov rcx, rdx
    rcx = v11362;

    // 0x1804e3e51: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9250;

    // 0x1804e3e55: imul rcx, rsi
    rcx = v11370;

    // 0x1804e3e5d: add rdi, rcx
    rdi = t354;

    // 0x1804e3e60: mov r8, qword ptr [rbp - 0x20]
    r8 = v8138;

    // 0x1804e3e64: sub r8, rdi
    r8 = t355;

    // 0x1804e3e67: mov rcx, r8
    rcx = v11399;

    // 0x1804e3e6a: mov r10, qword ptr [rbp - 0x58]
    r10 = v9474;

    // 0x1804e3e6e: imul rcx, r10
    rcx = t356;

    // 0x1804e3e72: sub rax, rdi
    rax = t357;

    // 0x1804e3e75: sub rax, rcx
    rax = t358;

    // 0x1804e3e78: sub r8, rcx
    r8 = t359;

    // 0x1804e3e7b: add rcx, rdi
    rcx = t360;

    // 0x1804e3e7e: mov r14, qword ptr [rbp - 0x50]
    r14 = v9733;

    // 0x1804e3e82: imul rax, r14
    rax = v11423;

    // 0x1804e3e86: add rcx, rax
    rcx = t361;

    // 0x1804e3e89: sub r8, rax
    r8 = t362;

    // 0x1804e3e8c: mov r15, r13
    r15 = v11100;

    // 0x1804e3e8f: or r12, r13
    r12 = v11100;

    // 0x1804e3e9a: add r8, rcx
    r8 = v11453;

    // 0x1804e3eab: mov r13, qword ptr [rbp - 0x40]
    r13 = v8635;

    // 0x1804e3eb2: mov r9, qword ptr [rbp - 0x98]
    r9 = v8620;

    // 0x1804e3eb9: sub r9, rax
    r9 = t363;

    // 0x1804e3ec6: add r9, r8
    r9 = t364;

    // 0x1804e3ec9: imul r9, rsi
    r9 = v11535;

    // 0x1804e3ecd: add r9, rax
    r9 = t365;

    // 0x1804e3ed0: sub r8, r9
    r8 = t366;

    // 0x1804e3ed3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v8151;

    // 0x1804e3eda: lea rcx, [r8 + r12]
    rcx = t367;

    // 0x1804e3ede: imul rcx, r10
    rcx = t368;

    // 0x1804e3eef: sub rax, r9
    rax = t369;

    // 0x1804e3ef2: mov rsi, r9
    rsi = v11547;

    // 0x1804e3ef5: sub rax, rcx
    rax = t370;

    // 0x1804e3f02: add r9, rax
    r9 = t371;

    // 0x1804e3f05: imul r9, r14
    r9 = v11600;

    // 0x1804e3f09: mov rax, r14
    rax = v11447;

    // 0x1804e3f16: imul r10, r12
    r10 = t372;

    // 0x1804e3f1a: add r10, r8
    r10 = t373;

    // 0x1804e3f1d: sub r10, rcx
    r10 = t374;

    // 0x1804e3f20: sub r10, r9
    r10 = t375;

    // 0x1804e3f39: sub rbx, rsi
    rbx = t376;

    // 0x1804e3f3c: sub rbx, rcx
    rbx = t377;

    // 0x1804e3f3f: sub rbx, r9
    rbx = t378;

    // 0x1804e3f42: sub rbx, r10
    rbx = v11684;

    // 0x1804e3f4f: add r14, rbx
    r14 = t379;

    // 0x1804e3f5c: imul rbx, r12
    rbx = t380;

    // 0x1804e3f60: add rbx, r8
    rbx = t381;

    // 0x1804e3f63: sub rbx, rcx
    rbx = t382;

    // 0x1804e3f66: add rcx, rsi
    rcx = t383;

    // 0x1804e3f69: sub rbx, r9
    rbx = t384;

    // 0x1804e3f6c: add rcx, r9
    rcx = t385;

    // 0x1804e3f6f: sub rbx, r10
    rbx = v11740;

    // 0x1804e3f72: add rcx, r10
    rcx = v11748;

    // 0x1804e3f7a: sub rbx, r14
    rbx = v11756;

    // 0x1804e3f7d: add rcx, r14
    rcx = v11764;

    // 0x1804e3f8a: add r8, rcx
    r8 = t386;

    // 0x1804e3f91: add r8, rbx
    r8 = v11794;

    // 0x1804e3f94: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7812;

    // 0x1804e3f9c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8164;

    // 0x1804e3fa3: sub r8, qword ptr [rbp - 0xa0]
    r8 = t387;

    // 0x1804e3faa: sub r8, qword ptr [rbp - 0xb8]
    r8 = t388;

    // 0x1804e3fb1: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8254;

    // 0x1804e3fb8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v9250;

    // 0x1804e3fbc: imul r9, rbx
    r9 = v11845;

    // 0x1804e3fc0: sub r8, r9
    r8 = t389;

    // 0x1804e3fcd: add r8, rcx
    r8 = t390;

    // 0x1804e3fd0: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8294;

    // 0x1804e3fe1: mov r12, qword ptr [rbp - 0x58]
    r12 = v9474;

    // 0x1804e3fe5: mov rcx, r12
    rcx = v11889;

    // 0x1804e3fe8: imul rcx, r8
    rcx = t391;

    // 0x1804e3fec: sub r10, rcx
    r10 = t392;

    // 0x1804e3fef: sub r8, rcx
    r8 = t393;

    // 0x1804e3ff2: add r9, rcx
    r9 = t394;

    // 0x1804e3ff5: imul r10, rax
    r10 = v11897;

    // 0x1804e3ff9: sub r8, r10
    r8 = t395;

    // 0x1804e3ffc: add r9, r10
    r9 = t396;

    // 0x1804e3fff: mov r15, qword ptr [rbp - 0x18]
    r15 = v11471;

    // 0x1804e4007: add r9, r8
    r9 = v11933;

    // 0x1804e401b: mov r14, r13
    r14 = v11514;

    // 0x1804e403e: imul r9, rbx
    r9 = v11996;

    // 0x1804e4045: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8179;

    // 0x1804e404c: sub r8, r9
    r8 = t397;

    // 0x1804e4059: add rcx, r8
    rcx = t398;

    // 0x1804e405c: mov r8, r12
    r8 = v11889;

    // 0x1804e405f: imul r8, rcx
    r8 = t399;

    // 0x1804e4073: sub r10, r8
    r10 = t400;

    // 0x1804e4080: add rbx, r10
    rbx = t401;

    // 0x1804e4083: sub rcx, r8
    rcx = t402;

    // 0x1804e4086: add r8, r9
    r8 = t403;

    // 0x1804e4089: imul rbx, rax
    rbx = v12069;

    // 0x1804e408d: sub rcx, rbx
    rcx = t404;

    // 0x1804e4090: add r8, rbx
    r8 = t405;

    // 0x1804e409d: add r9, r8
    r9 = t406;

    // 0x1804e40a4: add r9, rcx
    r9 = v12115;

    // 0x1804e40ae: sub rdx, qword ptr [rbp - 8]
    rdx = t407;

    // 0x1804e40b2: sub r11, rdi
    r11 = t408;

    // 0x1804e40b5: imul r11, r12
    r11 = t409;

    // 0x1804e40b9: add rdi, r11
    rdi = t410;

    // 0x1804e40bc: sub rdx, r11
    rdx = t411;

    // 0x1804e40bf: mov rcx, r15
    rcx = v11941;

    // 0x1804e40c2: or rcx, rax
    rcx = v11612;

    // 0x1804e40c5: imul rdx, rcx
    rdx = v12174;

    // 0x1804e40c9: add rdx, rdi
    rdx = t412;

    // 0x1804e40d3: mov rdx, rsi
    rdx = v11814;

    // 0x1804e40e0: mov r13, qword ptr [rbp - 0xb0]
    r13 = v9122;

    // 0x1804e40f5: add r15, rsi
    r15 = v12224;

    // 0x1804e40f8: mov r8, qword ptr [rbp - 0x38]
    r8 = v9250;

    // 0x1804e40fc: imul r15, r8
    r15 = v12226;

    // 0x1804e4110: imul rdi, r12
    rdi = t413;

    // 0x1804e4114: or r12, r8
    r12 = t414;

    // 0x1804e412e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8207;

    // 0x1804e4132: imul r9, rbx
    r9 = t415;

    // 0x1804e4136: sub r9, r8
    r9 = t416;

    // 0x1804e4143: add r9, r10
    r9 = t417;

    // 0x1804e4146: imul r12, r9
    r12 = t418;

    // 0x1804e4157: add r12, r8
    r12 = t419;

    // 0x1804e415a: sub r9, r12
    r9 = t420;

    // 0x1804e4167: add r8, r9
    r8 = t421;

    // 0x1804e416a: imul r8, rax
    r8 = v12335;

    // 0x1804e4178: imul r9, rbx
    r9 = t422;

    // 0x1804e417c: sub r10, r12
    r10 = t423;

    // 0x1804e417f: add r9, r10
    r9 = t424;

    // 0x1804e4182: sub r9, r8
    r9 = t425;

    // 0x1804e4185: mov r14, qword ptr [rbp - 0x30]
    r14 = v9984;

    // 0x1804e418d: mov rax, qword ptr [rbp - 0x20]
    rax = v11650;

    // 0x1804e4191: sub rax, r12
    rax = t426;

    // 0x1804e4194: sub rax, r8
    rax = t427;

    // 0x1804e4197: sub rax, r9
    rax = v12393;

    // 0x1804e41a4: add r11, rax
    r11 = t428;

    // 0x1804e41b1: imul rax, rbx
    rax = t429;

    // 0x1804e41b5: add rax, r10
    rax = t430;

    // 0x1804e41b8: sub rax, r8
    rax = t431;

    // 0x1804e41bb: add r8, r12
    r8 = t432;

    // 0x1804e41be: sub rax, r9
    rax = v12433;

    // 0x1804e41c1: add r8, r9
    r8 = v12441;

    // 0x1804e41c4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10284;

    // 0x1804e41cc: sub rax, r11
    rax = v12449;

    // 0x1804e41cf: add r8, r11
    r8 = v12457;

    // 0x1804e41dc: add rcx, r8
    rcx = t433;

    // 0x1804e41df: mov r12, qword ptr [rbp - 0x48]
    r12 = v10391;

    // 0x1804e41e7: add rcx, rax
    rcx = v12489;

    // 0x1804e41f1: mov r10, qword ptr [rbp - 0xf0]
    r10 = v7849;

    // 0x1804e41f8: mov r9, qword ptr [rbp - 0x70]
    r9 = v8071;

    // 0x1804e41fc: lea rax, [r10 + r9]
    rax = t434;

    // 0x1804e420a: add rcx, rax
    rcx = t435;

    // 0x1804e420d: add rcx, qword ptr [rbp - 0x88]
    rcx = t436;

    // 0x1804e4218: mov r11, r14
    r11 = v12377;

    // 0x1804e421b: sub rax, rcx
    rax = v12526;

    // 0x1804e4228: add r8, rax
    r8 = t437;

    // 0x1804e422f: mov rax, qword ptr [rbp - 0x80]
    rax = v10460;

    // 0x1804e4233: add rax, r9
    rax = t438;

    // 0x1804e4236: sub rax, rcx
    rax = v12576;

    // 0x1804e4239: sub rax, r8
    rax = v12584;

    // 0x1804e423c: mov r14, rax
    r14 = v12592;

    // 0x1804e4249: add rax, r14
    rax = t439;

    // 0x1804e424c: add r8, rcx
    r8 = v12546;

    // 0x1804e4259: add rcx, r8
    rcx = v12620;

    // 0x1804e4260: add rcx, rax
    rcx = v12622;

    // 0x1804e4285: add rax, r9
    rax = t440;

    // 0x1804e4288: add rax, qword ptr [rbp - 0xa8]
    rax = t441;

    // 0x1804e42a4: sub rsi, rdi
    rsi = t442;

    // 0x1804e42b1: add rcx, rsi
    rcx = t443;

    // 0x1804e42b4: imul rcx, qword ptr [rbp - 0x50]
    rcx = v12711;

    // 0x1804e42b9: sub rsi, rcx
    rsi = t444;

    // 0x1804e42c6: add r8, rsi
    r8 = t445;

    // 0x1804e42cd: sub rsi, r8
    rsi = v12723;

    // 0x1804e42da: add r9, rsi
    r9 = t446;

    // 0x1804e42e1: sub rsi, r9
    rsi = v12745;

    // 0x1804e42ee: add rsi, r11
    rsi = t447;

    // 0x1804e42f1: add rsi, 0x1fd5
    rsi = t448;

    // 0x1804e42fc: add rax, r10
    rax = v12522;

    // 0x1804e4302: add rax, rdi
    rax = t449;

    // 0x1804e4305: add rax, rcx
    rax = t450;

    // 0x1804e4308: add rax, r8
    rax = v12821;

    // 0x1804e430b: add rax, r9
    rax = v12829;

    // 0x1804e430e: add rax, rsi
    rax = v12837;

    // 0x1804e431b: add rcx, rax
    rcx = t451;

    // 0x1804e431e: add rcx, qword ptr [rbp - 0x10]
    rcx = t452;

    // 0x1804e4322: mov r12, rdx
    r12 = v12214;

    // 0x1804e432c: pop rbp
    rbp = v7822;

    // 0x1803b9906: mov rsp, r12
    rsp = v12871;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11181;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11493;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11806;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11947;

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
    r9 = v12127;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12195;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12503;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2ac8: mov rdi, qword ptr [rsp + 0x100]
    rdi = v8192;

    // 0x1801a2b02: mov rdx, rdi
    rdx = v13099;

    // 0x1801a2b05: imul rdx, rax
    rdx = t453;

    // 0x1801a2b09: mov rbp, rdx
    rbp = v13113;

    // 0x1801a2b0c: shr rbp, 0x20
    rbp = t454;

    // 0x1801a2b10: mov rcx, rdx
    rcx = v13113;

    // 0x1801a2b13: shr rcx, 0x3c
    rcx = t455;

    // 0x1801a2b17: shr rbp, cl
    rbp = t456;

    // 0x1801a2b1a: xor rbp, rdx
    rbp = t457;

    // 0x1801a2b1d: imul rbp, rax
    rbp = t458;

    // 0x1801a2b21: xor rbp, rdi
    rbp = t459;

    // 0x1801a2b34: imul r14, rbp
    r14 = t460;

    // 0x1801a2b3f: neg r14
    r14 = t461;

    // 0x1801a2b42: mov rcx, qword ptr [rax + r14]
    rcx = 0x0;

    // 0x1801a2b46: imul rbx, rbp
    rbx = t462;

    // 0x1801a2b51: neg rbx
    rbx = t463;

    // 0x1801a2b54: mov r12, qword ptr [rax + rbx]
    r12 = 0x0;

    // 0x1801a2b58: imul rsi, rbp
    rsi = t464;

    // 0x1801a2b6d: imul rdx, rbp
    rdx = t465;

    // 0x1801a2b7b: xor r8, rdi
    r8 = t466;

    // 0x1801a2b7e: xor r8, rdx
    r8 = t467;

    // 0x1801a2b89: neg rsi
    rsi = t468;

    // 0x1801a2b8c: mov rdx, qword ptr [rax + rsi]
    rdx = 0x0;

    // 0x1801a2b90: imul r10, rbp
    r10 = t469;

    // 0x1801a2ba0: sub rax, r10
    rax = t470;

    // 0x1801a2ba3: movabs r15, 0xe483610821bd85be
    r15 = 0xe483610821bd85be;

    // 0x1801a2bb2: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t471;
    *(uint8_t*)0x7fff001fee4e = t472;
    *(uint8_t*)0x7fff001fee4d = t473;
    *(uint8_t*)0x7fff001fee4c = t474;
    *(uint8_t*)0x7fff001fee4b = t475;
    *(uint8_t*)0x7fff001fee4a = t476;
    *(uint8_t*)0x7fff001fee49 = t477;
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
    *(uint8_t*)0x7fff001fee7f = t478;
    *(uint8_t*)0x7fff001fee7e = t479;
    *(uint8_t*)0x7fff001fee7d = t480;
    *(uint8_t*)0x7fff001fee7c = t481;
    *(uint8_t*)0x7fff001fee7b = t482;
    *(uint8_t*)0x7fff001fee7a = t483;
    *(uint8_t*)0x7fff001fee79 = t484;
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
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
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
    *(uint8_t*)0x7fff001feebf = t492;
    *(uint8_t*)0x7fff001feebe = t493;
    *(uint8_t*)0x7fff001feebd = t494;
    *(uint8_t*)0x7fff001feebc = t495;
    *(uint8_t*)0x7fff001feebb = t496;
    *(uint8_t*)0x7fff001feeba = t497;
    *(uint8_t*)0x7fff001feeb9 = t498;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t499;
    *(uint8_t*)0x7fff001feec6 = t500;
    *(uint8_t*)0x7fff001feec5 = t501;
    *(uint8_t*)0x7fff001feec4 = t502;
    *(uint8_t*)0x7fff001feec3 = t503;
    *(uint8_t*)0x7fff001feec2 = t504;
    *(uint8_t*)0x7fff001feec1 = t505;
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
    *(uint8_t*)0x7fff001feee7 = t506;
    *(uint8_t*)0x7fff001feee6 = t507;
    *(uint8_t*)0x7fff001feee5 = t508;
    *(uint8_t*)0x7fff001feee4 = t509;
    *(uint8_t*)0x7fff001feee3 = t510;
    *(uint8_t*)0x7fff001feee2 = t511;
    *(uint8_t*)0x7fff001feee1 = t512;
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
    *(uint8_t*)0x7fff001feeff = t513;
    *(uint8_t*)0x7fff001feefe = t514;
    *(uint8_t*)0x7fff001feefd = t515;
    *(uint8_t*)0x7fff001feefc = t516;
    *(uint8_t*)0x7fff001feefb = t517;
    *(uint8_t*)0x7fff001feefa = t518;
    *(uint8_t*)0x7fff001feef9 = t519;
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
    *(uint8_t*)0x7fff001fef0f = t520;
    *(uint8_t*)0x7fff001fef0e = t521;
    *(uint8_t*)0x7fff001fef0d = t522;
    *(uint8_t*)0x7fff001fef0c = t523;
    *(uint8_t*)0x7fff001fef0b = t524;
    *(uint8_t*)0x7fff001fef0a = t525;
    *(uint8_t*)0x7fff001fef09 = t526;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t527;
    *(uint8_t*)0x7fff001fef36 = t528;
    *(uint8_t*)0x7fff001fef35 = t529;
    *(uint8_t*)0x7fff001fef34 = t530;
    *(uint8_t*)0x7fff001fef33 = t531;
    *(uint8_t*)0x7fff001fef32 = t532;
    *(uint8_t*)0x7fff001fef31 = t533;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t534;
    *(uint8_t*)0x7fff001fef66 = t535;
    *(uint8_t*)0x7fff001fef65 = t536;
    *(uint8_t*)0x7fff001fef64 = t537;
    *(uint8_t*)0x7fff001fef63 = t538;
    *(uint8_t*)0x7fff001fef62 = t539;
    *(uint8_t*)0x7fff001fef61 = t540;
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
    *(uint8_t*)0x7fff001fef7f = t541;
    *(uint8_t*)0x7fff001fef7e = t542;
    *(uint8_t*)0x7fff001fef7d = t543;
    *(uint8_t*)0x7fff001fef7c = t544;
    *(uint8_t*)0x7fff001fef7b = t545;
    *(uint8_t*)0x7fff001fef7a = t546;
    *(uint8_t*)0x7fff001fef79 = t547;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t548;
    *(uint8_t*)0x7fff001fefbe = t549;
    *(uint8_t*)0x7fff001fefbd = t550;
    *(uint8_t*)0x7fff001fefbc = t551;
    *(uint8_t*)0x7fff001fefbb = t552;
    *(uint8_t*)0x7fff001fefba = t553;
    *(uint8_t*)0x7fff001fefb9 = t554;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a3029: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18152f623: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18152f634: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804e336a: push rbp
    *(uint8_t*)0x7fff001fee37 = t548;
    *(uint8_t*)0x7fff001fee36 = t549;
    *(uint8_t*)0x7fff001fee35 = t550;
    *(uint8_t*)0x7fff001fee34 = t551;
    *(uint8_t*)0x7fff001fee33 = t552;
    *(uint8_t*)0x7fff001fee32 = t553;
    *(uint8_t*)0x7fff001fee31 = t554;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804e3399: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa54c0c50cc29e215;

    // 0x1804e33ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa54c0c50cc29e216;

    // 0x1804e33bf: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1804e33ea: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x8fe51427fb3d8fad;

    // 0x1804e33f1: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2900;

    // 0x1804e3404: cmp r14, r10
    *(bytes<0>*)<sym> = 0x8fe51427fb3d8fae;

    // 0x1804e343c: cmp r14, r10
    *(bytes<0>*)<sym> = 0x3dd58e392ed13774;

    // 0x1804e3450: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3014;

    // 0x1804e345a: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x1804e3463: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t555;
    *(uint8_t*)0x7fff001fee2e = t556;
    *(uint8_t*)0x7fff001fee2d = t557;
    *(uint8_t*)0x7fff001fee2c = t558;
    *(uint8_t*)0x7fff001fee2b = t559;
    *(uint8_t*)0x7fff001fee2a = t560;
    *(uint8_t*)0x7fff001fee29 = t561;
    *(uint64_t*)0x7fff001fee28 = v3054;

    // 0x1804e3476: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t562;
    *(uint8_t*)0x7fff001fee16 = t563;
    *(uint8_t*)0x7fff001fee15 = t564;
    *(uint8_t*)0x7fff001fee14 = t565;
    *(uint8_t*)0x7fff001fee13 = t566;
    *(uint8_t*)0x7fff001fee12 = t567;
    *(uint8_t*)0x7fff001fee11 = t568;
    *(uint64_t*)0x7fff001fee10 = v3081;

    // 0x1804e347f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t569;
    *(uint8_t*)0x7fff001fed6e = t570;
    *(uint8_t*)0x7fff001fed6d = t571;
    *(uint8_t*)0x7fff001fed6c = t572;
    *(uint8_t*)0x7fff001fed6b = t573;
    *(uint8_t*)0x7fff001fed6a = t574;
    *(uint8_t*)0x7fff001fed69 = t575;
    *(uint64_t*)0x7fff001fed68 = v3094;

    // 0x1804e348e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t576;
    *(uint8_t*)0x7fff001fed56 = t577;
    *(uint8_t*)0x7fff001fed55 = t578;
    *(uint8_t*)0x7fff001fed54 = t579;
    *(uint8_t*)0x7fff001fed53 = t580;
    *(uint8_t*)0x7fff001fed52 = t581;
    *(uint8_t*)0x7fff001fed51 = t582;
    *(uint64_t*)0x7fff001fed50 = v3107;

    // 0x1804e34a5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t583;
    *(uint8_t*)0x7fff001fed4e = t584;
    *(uint8_t*)0x7fff001fed4d = t585;
    *(uint8_t*)0x7fff001fed4c = t586;
    *(uint8_t*)0x7fff001fed4b = t587;
    *(uint8_t*)0x7fff001fed4a = t588;
    *(uint8_t*)0x7fff001fed49 = t589;
    *(uint64_t*)0x7fff001fed48 = v3122;

    // 0x1804e34bc: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t590;
    *(uint8_t*)0x7fff001fee1e = t591;
    *(uint8_t*)0x7fff001fee1d = t592;
    *(uint8_t*)0x7fff001fee1c = t593;
    *(uint8_t*)0x7fff001fee1b = t594;
    *(uint8_t*)0x7fff001fee1a = t595;
    *(uint8_t*)0x7fff001fee19 = t596;
    *(uint64_t*)0x7fff001fee18 = v3137;

    // 0x1804e34c8: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3150;

    // 0x1804e3507: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3197;

    // 0x1804e352e: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3237;

    // 0x1804e3549: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v3233;

    // 0x1804e3569: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v3329;

    // 0x1804e35cf: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3071;

    // 0x1804e35d7: mov dword ptr [r8 + rax], ebx
    *(uint32_t*)0x7fff001fed38 = 0xab88fd74;

    // 0x1804e3606: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3120;

    // 0x1804e3620: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3562;

    // 0x1804e36a6: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fed3f = t597;
    *(uint8_t*)0x7fff001fed3e = t598;
    *(uint8_t*)0x7fff001fed3d = t599;
    *(uint8_t*)0x7fff001fed3c = t600;
    *(uint8_t*)0x7fff001fed3b = t601;
    *(uint8_t*)0x7fff001fed3a = t602;
    *(uint8_t*)0x7fff001fed39 = t603;
    *(uint64_t*)0x7fff001fed38 = v3135;

    // 0x1804e37cb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26e2d1771cfef03c;

    // 0x1804e37db: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4064;

    // 0x1804e3843: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4192;

    // 0x1804e3868: cmp r14, rcx
    *(bytes<0>*)<sym> = t604;

    // 0x1804e386f: and r9d, edx
    *(bytes<0>*)<sym> = t605;

    // 0x1804e38ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = t606;

    // 0x1804e38ec: cmp r14, rcx
    *(bytes<0>*)<sym> = t607;

    // 0x1804e38f7: and ecx, edx
    *(bytes<0>*)<sym> = t608;

    // 0x1804e38f9: and ecx, r9d
    *(bytes<0>*)<sym> = t609;

    // 0x1804e38ff: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t610;
    *(uint8_t*)0x7fff001fedde = t611;
    *(uint8_t*)0x7fff001feddd = t612;
    *(uint8_t*)0x7fff001feddc = t613;
    *(uint8_t*)0x7fff001feddb = t614;
    *(uint8_t*)0x7fff001fedda = t615;
    *(uint8_t*)0x7fff001fedd9 = t616;
    *(uint64_t*)0x7fff001fedd8 = v4416;

    // 0x1804e392f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t617;
    *(uint8_t*)0x7fff001fed8e = t618;
    *(uint8_t*)0x7fff001fed8d = t619;
    *(uint8_t*)0x7fff001fed8c = t620;
    *(uint8_t*)0x7fff001fed8b = t621;
    *(uint8_t*)0x7fff001fed8a = t622;
    *(uint8_t*)0x7fff001fed89 = t623;
    *(uint64_t*)0x7fff001fed88 = v4485;

    // 0x1804e39ae: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3577;

    // 0x1804e39c5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4675;

    // 0x1804e39dc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xea0eef15487a07d0;

    // 0x1804e3a1f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1ed5c5ead91e8e73;

    // 0x1804e3a61: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x186d40d33b20b214;

    // 0x1804e3a96: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4926;

    // 0x1804e3aa4: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4957;

    // 0x1804e3b8e: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5225;

    // 0x1804e3bd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3bee: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5332;

    // 0x1804e3c1e: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5401;

    // 0x1804e3c59: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t624;
    *(uint8_t*)0x7fff001fee26 = t625;
    *(uint8_t*)0x7fff001fee25 = t626;
    *(uint8_t*)0x7fff001fee24 = t627;
    *(uint8_t*)0x7fff001fee23 = t628;
    *(uint8_t*)0x7fff001fee22 = t629;
    *(uint8_t*)0x7fff001fee21 = t630;
    *(uint64_t*)0x7fff001fee20 = v5493;

    // 0x1804e3c6a: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5518;

    // 0x1804e3c6e: lea r15d, [r12 + rsi]
    *(bytes<0>*)<sym> = t631;

    // 0x1804e3c90: mov edi, esi
    *(bytes<0>*)<sym> = t631;

    // 0x1804e3c92: and edi, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x1804e3c94: and r9d, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x1804e3c9a: and r13d, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x1804e3c9d: add r15d, 0x268be2
    *(bytes<0>*)<sym> = t634;

    // 0x1804e3ca4: and r15d, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x1804e3cb5: lea r8d, [r11 + r12]
    *(bytes<0>*)<sym> = t636;

    // 0x1804e3cb9: and r12d, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x1804e3cbe: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3cc7: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3cd4: and edi, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x1804e3cdf: and r9d, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x1804e3ce2: cmp r15d, r13d
    *(bytes<0>*)<sym> = t639;

    // 0x1804e3ce5: adc r8d, 0x75d577
    *(bytes<0>*)<sym> = t640;

    // 0x1804e3cec: and ecx, r8d
    *(bytes<0>*)<sym> = t641;

    // 0x1804e3d17: cmp r12d, edi
    *(bytes<0>*)<sym> = t642;

    // 0x1804e3d23: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d31: or r12d, eax
    *(bytes<0>*)<sym> = t643;

    // 0x1804e3d36: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d43: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d54: add r13d, r8d
    *(bytes<0>*)<sym> = t644;

    // 0x1804e3d57: cmp ecx, r9d
    *(bytes<0>*)<sym> = t645;

    // 0x1804e3d5a: adc r13d, r12d
    *(bytes<0>*)<sym> = t646;

    // 0x1804e3d6d: add r13d, 0x1e2ed
    *(bytes<0>*)<sym> = t647;

    // 0x1804e3e04: cmp r8, rsi
    *(bytes<0>*)<sym> = t648;

    // 0x1804e3e0b: add edi, r9d
    *(bytes<0>*)<sym> = t649;

    // 0x1804e3e11: cmp rcx, rbx
    *(bytes<0>*)<sym> = t650;

    // 0x1804e3e14: adc edi, r14d
    *(bytes<0>*)<sym> = t651;

    // 0x1804e3e17: cmp rsi, r11
    *(bytes<0>*)<sym> = t652;

    // 0x1804e3e22: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = t653;
    *(uint8_t*)0x7fff001fee46 = t654;
    *(uint8_t*)0x7fff001fee45 = t655;
    *(uint8_t*)0x7fff001fee44 = t656;
    *(uint8_t*)0x7fff001fee43 = t657;
    *(uint8_t*)0x7fff001fee42 = t658;
    *(uint8_t*)0x7fff001fee41 = t659;
    *(uint64_t*)0x7fff001fee40 = v6237;

    // 0x1804e3e25: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t660;
    *(uint8_t*)0x7fff001fee4e = t661;
    *(uint8_t*)0x7fff001fee4d = t662;
    *(uint8_t*)0x7fff001fee4c = t663;
    *(uint8_t*)0x7fff001fee4b = t664;
    *(uint8_t*)0x7fff001fee4a = t665;
    *(uint8_t*)0x7fff001fee49 = t666;
    *(uint64_t*)0x7fff001fee48 = v6122;

    // 0x1804e3e29: sbb edi, r15d
    *(bytes<0>*)<sym> = t667;

    // 0x1804e3e2c: add edi, 0x1e2edeb
    *(bytes<0>*)<sym> = t668;

    // 0x1804e3e59: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t669;
    *(uint8_t*)0x7fff001fee2e = t670;
    *(uint8_t*)0x7fff001fee2d = t671;
    *(uint8_t*)0x7fff001fee2c = t672;
    *(uint8_t*)0x7fff001fee2b = t673;
    *(uint8_t*)0x7fff001fee2a = t674;
    *(uint8_t*)0x7fff001fee29 = t675;
    *(uint64_t*)0x7fff001fee28 = v6315;

    // 0x1804e3e92: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6412;

    // 0x1804e3e9d: mov qword ptr [r9 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t676;
    *(uint8_t*)0x7fff001fee7e = t677;
    *(uint8_t*)0x7fff001fee7d = t678;
    *(uint8_t*)0x7fff001fee7c = t679;
    *(uint8_t*)0x7fff001fee7b = t680;
    *(uint8_t*)0x7fff001fee7a = t681;
    *(uint8_t*)0x7fff001fee79 = t682;
    *(uint64_t*)0x7fff001fee78 = v6434;

    // 0x1804e3f35: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6591;

    // 0x1804e3f98: mov qword ptr [rsi + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t683;
    *(uint8_t*)0x7fff001feebe = t684;
    *(uint8_t*)0x7fff001feebd = t685;
    *(uint8_t*)0x7fff001feebc = t686;
    *(uint8_t*)0x7fff001feebb = t687;
    *(uint8_t*)0x7fff001feeba = t688;
    *(uint8_t*)0x7fff001feeb9 = t689;
    *(uint64_t*)0x7fff001feeb8 = v6747;

    // 0x1804e400a: mov qword ptr [rsi + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t690;
    *(uint8_t*)0x7fff001feec6 = t691;
    *(uint8_t*)0x7fff001feec5 = t692;
    *(uint8_t*)0x7fff001feec4 = t693;
    *(uint8_t*)0x7fff001feec3 = t694;
    *(uint8_t*)0x7fff001feec2 = t695;
    *(uint8_t*)0x7fff001feec1 = t696;
    *(uint64_t*)0x7fff001feec0 = v6888;

    // 0x1804e40a7: mov qword ptr [rsi + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t697;
    *(uint8_t*)0x7fff001fef0e = t698;
    *(uint8_t*)0x7fff001fef0d = t699;
    *(uint8_t*)0x7fff001fef0c = t700;
    *(uint8_t*)0x7fff001fef0b = t701;
    *(uint8_t*)0x7fff001fef0a = t702;
    *(uint8_t*)0x7fff001fef09 = t703;
    *(uint64_t*)0x7fff001fef08 = v7068;

    // 0x1804e40cc: mov qword ptr [rsi + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t704;
    *(uint8_t*)0x7fff001fef7e = t705;
    *(uint8_t*)0x7fff001fef7d = t706;
    *(uint8_t*)0x7fff001fef7c = t707;
    *(uint8_t*)0x7fff001fef7b = t708;
    *(uint8_t*)0x7fff001fef7a = t709;
    *(uint8_t*)0x7fff001fef79 = t710;
    *(uint64_t*)0x7fff001fef78 = v7136;

    // 0x1804e41ea: mov qword ptr [rdx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t711;
    *(uint8_t*)0x7fff001fefb6 = t712;
    *(uint8_t*)0x7fff001fefb5 = t713;
    *(uint8_t*)0x7fff001fefb4 = t714;
    *(uint8_t*)0x7fff001fefb3 = t715;
    *(uint8_t*)0x7fff001fefb2 = t716;
    *(uint8_t*)0x7fff001fefb1 = t717;
    *(uint64_t*)0x7fff001fefb0 = v7444;

    // 0x1804e4263: mov qword ptr [rdx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7575;

    // 0x1804e4274: mov qword ptr [rdx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7594;

    // 0x1804e428f: mov qword ptr [rdx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t718;
    *(uint8_t*)0x7fff001fefee = t719;
    *(uint8_t*)0x7fff001fefed = t720;
    *(uint8_t*)0x7fff001fefec = t721;
    *(uint8_t*)0x7fff001fefeb = t722;
    *(uint8_t*)0x7fff001fefea = t723;
    *(uint8_t*)0x7fff001fefe9 = t724;
    *(uint64_t*)0x7fff001fefe8 = v7617;

    // 0x1804e336a: push rbp
    *(uint8_t*)0x7fff001fee37 = t725;
    *(uint8_t*)0x7fff001fee36 = t726;
    *(uint8_t*)0x7fff001fee35 = t727;
    *(uint8_t*)0x7fff001fee34 = t728;
    *(uint8_t*)0x7fff001fee33 = t729;
    *(uint8_t*)0x7fff001fee32 = t730;
    *(uint8_t*)0x7fff001fee31 = t731;
    *(uint64_t*)0x7fff001fee30 = v7822;

    // 0x1804e3399: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x545099f6689ae491;

    // 0x1804e33ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x545099f6689ae492;

    // 0x1804e33bf: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v7849;

    // 0x1804e33ea: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x3ee9a1cd97ae9229;

    // 0x1804e33f1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7957;

    // 0x1804e3404: cmp r14, r10
    *(bytes<0>*)<sym> = 0x3ee9a1cd97ae922a;

    // 0x1804e343c: cmp r14, r10
    *(bytes<0>*)<sym> = 0xecda1bdecb4239f0;

    // 0x1804e3450: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t732;
    *(uint8_t*)0x7fff001fedc6 = t733;
    *(uint8_t*)0x7fff001fedc5 = t734;
    *(uint8_t*)0x7fff001fedc4 = t735;
    *(uint8_t*)0x7fff001fedc3 = t736;
    *(uint8_t*)0x7fff001fedc2 = t737;
    *(uint8_t*)0x7fff001fedc1 = t738;
    *(uint64_t*)0x7fff001fedc0 = v8071;

    // 0x1804e345a: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v7812;

    // 0x1804e3463: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t739;
    *(uint8_t*)0x7fff001fee2e = t740;
    *(uint8_t*)0x7fff001fee2d = t741;
    *(uint8_t*)0x7fff001fee2c = t742;
    *(uint8_t*)0x7fff001fee2b = t743;
    *(uint8_t*)0x7fff001fee2a = t744;
    *(uint8_t*)0x7fff001fee29 = t745;
    *(uint64_t*)0x7fff001fee28 = v8111;

    // 0x1804e3476: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t746;
    *(uint8_t*)0x7fff001fee16 = t747;
    *(uint8_t*)0x7fff001fee15 = t748;
    *(uint8_t*)0x7fff001fee14 = t749;
    *(uint8_t*)0x7fff001fee13 = t750;
    *(uint8_t*)0x7fff001fee12 = t751;
    *(uint8_t*)0x7fff001fee11 = t752;
    *(uint64_t*)0x7fff001fee10 = v8138;

    // 0x1804e347f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t753;
    *(uint8_t*)0x7fff001fed6e = t754;
    *(uint8_t*)0x7fff001fed6d = t755;
    *(uint8_t*)0x7fff001fed6c = t756;
    *(uint8_t*)0x7fff001fed6b = t757;
    *(uint8_t*)0x7fff001fed6a = t758;
    *(uint8_t*)0x7fff001fed69 = t759;
    *(uint64_t*)0x7fff001fed68 = v8151;

    // 0x1804e348e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t760;
    *(uint8_t*)0x7fff001fed56 = t761;
    *(uint8_t*)0x7fff001fed55 = t762;
    *(uint8_t*)0x7fff001fed54 = t763;
    *(uint8_t*)0x7fff001fed53 = t764;
    *(uint8_t*)0x7fff001fed52 = t765;
    *(uint8_t*)0x7fff001fed51 = t766;
    *(uint64_t*)0x7fff001fed50 = v8164;

    // 0x1804e34a5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t767;
    *(uint8_t*)0x7fff001fed4e = t768;
    *(uint8_t*)0x7fff001fed4d = t769;
    *(uint8_t*)0x7fff001fed4c = t770;
    *(uint8_t*)0x7fff001fed4b = t771;
    *(uint8_t*)0x7fff001fed4a = t772;
    *(uint8_t*)0x7fff001fed49 = t773;
    *(uint64_t*)0x7fff001fed48 = v8179;

    // 0x1804e34bc: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t774;
    *(uint8_t*)0x7fff001fee1e = t775;
    *(uint8_t*)0x7fff001fee1d = t776;
    *(uint8_t*)0x7fff001fee1c = t777;
    *(uint8_t*)0x7fff001fee1b = t778;
    *(uint8_t*)0x7fff001fee1a = t779;
    *(uint8_t*)0x7fff001fee19 = t780;
    *(uint64_t*)0x7fff001fee18 = v8194;

    // 0x1804e34c8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t781;
    *(uint8_t*)0x7fff001fedce = t782;
    *(uint8_t*)0x7fff001fedcd = t783;
    *(uint8_t*)0x7fff001fedcc = t784;
    *(uint8_t*)0x7fff001fedcb = t785;
    *(uint8_t*)0x7fff001fedca = t786;
    *(uint8_t*)0x7fff001fedc9 = t787;
    *(uint64_t*)0x7fff001fedc8 = v8207;

    // 0x1804e3507: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xeb;
    *(uint8_t*)0x7fff001fed66 = 0xba;
    *(uint8_t*)0x7fff001fed65 = 0xad;
    *(uint8_t*)0x7fff001fed64 = 0x46;
    *(uint8_t*)0x7fff001fed63 = 0x92;
    *(uint8_t*)0x7fff001fed62 = 0x34;
    *(uint8_t*)0x7fff001fed61 = 0x3b;
    *(uint64_t*)0x7fff001fed60 = v8254;

    // 0x1804e352e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x7d;
    *(uint8_t*)0x7fff001fed5e = 0xa6;
    *(uint8_t*)0x7fff001fed5d = 0xca;
    *(uint8_t*)0x7fff001fed5c = 0xef;
    *(uint8_t*)0x7fff001fed5b = 0xbc;
    *(uint8_t*)0x7fff001fed5a = 0x32;
    *(uint8_t*)0x7fff001fed59 = 0xb2;
    *(uint64_t*)0x7fff001fed58 = v8294;

    // 0x1804e3549: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x8b;
    *(uint8_t*)0x7fff001fed7e = 0x80;
    *(uint8_t*)0x7fff001fed7d = 0xfe;
    *(uint8_t*)0x7fff001fed7c = 0x28;
    *(uint8_t*)0x7fff001fed7b = 0xec;
    *(uint8_t*)0x7fff001fed7a = 0xbb;
    *(uint8_t*)0x7fff001fed79 = 0xc0;
    *(uint64_t*)0x7fff001fed78 = v8290;

    // 0x1804e3569: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x82;
    *(uint8_t*)0x7fff001fed76 = 0x59;
    *(uint8_t*)0x7fff001fed75 = 0xb5;
    *(uint8_t*)0x7fff001fed74 = 0xf;
    *(uint8_t*)0x7fff001fed73 = 0x43;
    *(uint8_t*)0x7fff001fed72 = 0xed;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v8386;

    // 0x1804e35cf: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v8128;

    // 0x1804e35d7: mov dword ptr [r8 + rax], ebx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x0;

    // 0x1804e3606: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v8177;

    // 0x1804e361d: mov eax, dword ptr [rdi + rax]
    *(bytes<0>*)<sym> = t788;

    // 0x1804e3620: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t789;
    *(uint8_t*)0x7fff001fed9e = t790;
    *(uint8_t*)0x7fff001fed9d = t791;
    *(uint8_t*)0x7fff001fed9c = t792;
    *(uint8_t*)0x7fff001fed9b = t601;
    *(uint8_t*)0x7fff001fed9a = t602;
    *(uint8_t*)0x7fff001fed99 = t603;
    *(uint64_t*)0x7fff001fed98 = v8620;

    // 0x1804e36a6: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001ff027 = t793;
    *(uint8_t*)0x7fff001ff026 = t794;
    *(uint8_t*)0x7fff001ff025 = t795;
    *(uint8_t*)0x7fff001ff024 = t796;
    *(uint8_t*)0x7fff001ff023 = t797;
    *(uint8_t*)0x7fff001ff022 = t798;
    *(uint8_t*)0x7fff001ff021 = t799;
    *(uint64_t*)0x7fff001ff020 = v8192;

    // 0x1804e37cb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26e2d1771cfef03c;

    // 0x1804e37db: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9122;

    // 0x1804e3843: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9250;

    // 0x1804e3868: cmp r14, rcx
    *(bytes<0>*)<sym> = t800;

    // 0x1804e386f: and r9d, edx
    *(bytes<0>*)<sym> = t801;

    // 0x1804e38ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = t802;

    // 0x1804e38ec: cmp r14, rcx
    *(bytes<0>*)<sym> = t803;

    // 0x1804e38f7: and ecx, edx
    *(bytes<0>*)<sym> = t804;

    // 0x1804e38f9: and ecx, r9d
    *(bytes<0>*)<sym> = t805;

    // 0x1804e38ff: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t806;
    *(uint8_t*)0x7fff001fedde = t807;
    *(uint8_t*)0x7fff001feddd = t808;
    *(uint8_t*)0x7fff001feddc = t809;
    *(uint8_t*)0x7fff001feddb = t810;
    *(uint8_t*)0x7fff001fedda = t811;
    *(uint8_t*)0x7fff001fedd9 = t812;
    *(uint64_t*)0x7fff001fedd8 = v9474;

    // 0x1804e392f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t813;
    *(uint8_t*)0x7fff001fed8e = t814;
    *(uint8_t*)0x7fff001fed8d = t815;
    *(uint8_t*)0x7fff001fed8c = t816;
    *(uint8_t*)0x7fff001fed8b = t817;
    *(uint8_t*)0x7fff001fed8a = t818;
    *(uint8_t*)0x7fff001fed89 = t819;
    *(uint64_t*)0x7fff001fed88 = v9543;

    // 0x1804e39ae: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xaa;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0xb3;
    *(uint8_t*)0x7fff001fedf4 = 0x10;
    *(uint8_t*)0x7fff001fedf3 = 0x96;
    *(uint8_t*)0x7fff001fedf2 = 0xe0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v8635;

    // 0x1804e39c5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9733;

    // 0x1804e39dc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xea0eef15487a07d0;

    // 0x1804e3a1f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1ed5c5ead91e8e73;

    // 0x1804e3a61: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x186d40d33b20b214;

    // 0x1804e3a96: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9984;

    // 0x1804e3aa4: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x29;
    *(uint8_t*)0x7fff001fedae = 0x96;
    *(uint8_t*)0x7fff001fedad = 0xd8;
    *(uint8_t*)0x7fff001fedac = 0xd3;
    *(uint8_t*)0x7fff001fedab = 0xea;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0xb1;
    *(uint64_t*)0x7fff001feda8 = v10015;

    // 0x1804e3ac1: mov esi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t820;

    // 0x1804e3b8e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10284;

    // 0x1804e3bd8: cmp r11, rcx
    *(bytes<0>*)<sym> = t821;

    // 0x1804e3bee: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10391;

    // 0x1804e3c1e: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t822;
    *(uint8_t*)0x7fff001fedb6 = t823;
    *(uint8_t*)0x7fff001fedb5 = t824;
    *(uint8_t*)0x7fff001fedb4 = t825;
    *(uint8_t*)0x7fff001fedb3 = t826;
    *(uint8_t*)0x7fff001fedb2 = t827;
    *(uint8_t*)0x7fff001fedb1 = t828;
    *(uint64_t*)0x7fff001fedb0 = v10460;

    // 0x1804e3c59: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t829;
    *(uint8_t*)0x7fff001fee26 = t830;
    *(uint8_t*)0x7fff001fee25 = t831;
    *(uint8_t*)0x7fff001fee24 = t832;
    *(uint8_t*)0x7fff001fee23 = t833;
    *(uint8_t*)0x7fff001fee22 = t834;
    *(uint8_t*)0x7fff001fee21 = t835;
    *(uint64_t*)0x7fff001fee20 = v10552;

    // 0x1804e3c6a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10577;

    // 0x1804e3c6e: lea r15d, [r12 + rsi]
    *(bytes<0>*)<sym> = t836;

    // 0x1804e3c90: mov edi, esi
    *(bytes<0>*)<sym> = t836;

    // 0x1804e3c92: and edi, ecx
    *(bytes<0>*)<sym> = t837;

    // 0x1804e3c94: and r9d, ecx
    *(bytes<0>*)<sym> = t838;

    // 0x1804e3c9a: and r13d, ecx
    *(bytes<0>*)<sym> = t838;

    // 0x1804e3c9d: add r15d, 0x268be2
    *(bytes<0>*)<sym> = t839;

    // 0x1804e3ca4: and r15d, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x1804e3cb5: lea r8d, [r11 + r12]
    *(bytes<0>*)<sym> = t841;

    // 0x1804e3cb9: and r12d, ecx
    *(bytes<0>*)<sym> = t842;

    // 0x1804e3cbe: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3cc7: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3cd4: and edi, ecx
    *(bytes<0>*)<sym> = t843;

    // 0x1804e3cdf: and r9d, ecx
    *(bytes<0>*)<sym> = t843;

    // 0x1804e3ce2: cmp r15d, r13d
    *(bytes<0>*)<sym> = t844;

    // 0x1804e3ce5: adc r8d, 0x75d577
    *(bytes<0>*)<sym> = t845;

    // 0x1804e3cec: and ecx, r8d
    *(bytes<0>*)<sym> = t846;

    // 0x1804e3d17: cmp r12d, edi
    *(bytes<0>*)<sym> = t847;

    // 0x1804e3d23: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d31: or r12d, eax
    *(bytes<0>*)<sym> = t848;

    // 0x1804e3d36: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d43: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d54: add r13d, r8d
    *(bytes<0>*)<sym> = t849;

    // 0x1804e3d57: cmp ecx, r9d
    *(bytes<0>*)<sym> = t850;

    // 0x1804e3d5a: adc r13d, r12d
    *(bytes<0>*)<sym> = t851;

    // 0x1804e3d6d: add r13d, 0x1e2ed
    *(bytes<0>*)<sym> = t852;

    // 0x1804e3e04: cmp r8, rsi
    *(bytes<0>*)<sym> = t853;

    // 0x1804e3e0b: add edi, r9d
    *(bytes<0>*)<sym> = t854;

    // 0x1804e3e11: cmp rcx, rbx
    *(bytes<0>*)<sym> = t855;

    // 0x1804e3e14: adc edi, r14d
    *(bytes<0>*)<sym> = t856;

    // 0x1804e3e17: cmp rsi, r11
    *(bytes<0>*)<sym> = t857;

    // 0x1804e3e22: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = t858;
    *(uint8_t*)0x7fff001fee46 = t859;
    *(uint8_t*)0x7fff001fee45 = t860;
    *(uint8_t*)0x7fff001fee44 = t861;
    *(uint8_t*)0x7fff001fee43 = t862;
    *(uint8_t*)0x7fff001fee42 = t863;
    *(uint8_t*)0x7fff001fee41 = t864;
    *(uint64_t*)0x7fff001fee40 = v11296;

    // 0x1804e3e25: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t865;
    *(uint8_t*)0x7fff001fee4e = t866;
    *(uint8_t*)0x7fff001fee4d = t867;
    *(uint8_t*)0x7fff001fee4c = t868;
    *(uint8_t*)0x7fff001fee4b = t869;
    *(uint8_t*)0x7fff001fee4a = t870;
    *(uint8_t*)0x7fff001fee49 = t871;
    *(uint64_t*)0x7fff001fee48 = v11181;

    // 0x1804e3e29: sbb edi, r15d
    *(bytes<0>*)<sym> = t872;

    // 0x1804e3e2c: add edi, 0x1e2edeb
    *(bytes<0>*)<sym> = t873;

    // 0x1804e3e59: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t874;
    *(uint8_t*)0x7fff001fee2e = t875;
    *(uint8_t*)0x7fff001fee2d = t876;
    *(uint8_t*)0x7fff001fee2c = t877;
    *(uint8_t*)0x7fff001fee2b = t878;
    *(uint8_t*)0x7fff001fee2a = t879;
    *(uint8_t*)0x7fff001fee29 = t880;
    *(uint64_t*)0x7fff001fee28 = v11374;

    // 0x1804e3e92: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11471;

    // 0x1804e3e9d: mov qword ptr [r9 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t881;
    *(uint8_t*)0x7fff001fee7e = t882;
    *(uint8_t*)0x7fff001fee7d = t883;
    *(uint8_t*)0x7fff001fee7c = t884;
    *(uint8_t*)0x7fff001fee7b = t885;
    *(uint8_t*)0x7fff001fee7a = t886;
    *(uint8_t*)0x7fff001fee79 = t887;
    *(uint64_t*)0x7fff001fee78 = v11493;

    // 0x1804e3f35: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0xe5;
    *(uint8_t*)0x7fff001fee16 = 0x6;
    *(uint8_t*)0x7fff001fee15 = 0x1c;
    *(uint8_t*)0x7fff001fee14 = 0xc;
    *(uint8_t*)0x7fff001fee13 = 0x3;
    *(uint8_t*)0x7fff001fee12 = 0xf3;
    *(uint8_t*)0x7fff001fee11 = 0x2a;
    *(uint64_t*)0x7fff001fee10 = v11650;

    // 0x1804e3f98: mov qword ptr [rsi + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t888;
    *(uint8_t*)0x7fff001feebe = t889;
    *(uint8_t*)0x7fff001feebd = t890;
    *(uint8_t*)0x7fff001feebc = t891;
    *(uint8_t*)0x7fff001feebb = t892;
    *(uint8_t*)0x7fff001feeba = t893;
    *(uint8_t*)0x7fff001feeb9 = t894;
    *(uint64_t*)0x7fff001feeb8 = v11806;

    // 0x1804e400a: mov qword ptr [rsi + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t895;
    *(uint8_t*)0x7fff001feec6 = t896;
    *(uint8_t*)0x7fff001feec5 = t897;
    *(uint8_t*)0x7fff001feec4 = t898;
    *(uint8_t*)0x7fff001feec3 = t899;
    *(uint8_t*)0x7fff001feec2 = t900;
    *(uint8_t*)0x7fff001feec1 = t901;
    *(uint64_t*)0x7fff001feec0 = v11947;

    // 0x1804e40a7: mov qword ptr [rsi + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t902;
    *(uint8_t*)0x7fff001fef0e = t903;
    *(uint8_t*)0x7fff001fef0d = t904;
    *(uint8_t*)0x7fff001fef0c = t905;
    *(uint8_t*)0x7fff001fef0b = t906;
    *(uint8_t*)0x7fff001fef0a = t907;
    *(uint8_t*)0x7fff001fef09 = t908;
    *(uint64_t*)0x7fff001fef08 = v12127;

    // 0x1804e40cc: mov qword ptr [rsi + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t909;
    *(uint8_t*)0x7fff001fef7e = t910;
    *(uint8_t*)0x7fff001fef7d = t911;
    *(uint8_t*)0x7fff001fef7c = t912;
    *(uint8_t*)0x7fff001fef7b = t913;
    *(uint8_t*)0x7fff001fef7a = t914;
    *(uint8_t*)0x7fff001fef79 = t915;
    *(uint64_t*)0x7fff001fef78 = v12195;

    // 0x1804e41ea: mov qword ptr [rdx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t916;
    *(uint8_t*)0x7fff001fefb6 = t917;
    *(uint8_t*)0x7fff001fefb5 = t918;
    *(uint8_t*)0x7fff001fefb4 = t919;
    *(uint8_t*)0x7fff001fefb3 = t920;
    *(uint8_t*)0x7fff001fefb2 = t921;
    *(uint8_t*)0x7fff001fefb1 = t922;
    *(uint64_t*)0x7fff001fefb0 = v12503;

    // 0x1804e4263: mov qword ptr [rdx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12634;

    // 0x1804e4274: mov qword ptr [rdx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12653;

    // 0x1804e428f: mov qword ptr [rdx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t923;
    *(uint8_t*)0x7fff001fefee = t924;
    *(uint8_t*)0x7fff001fefed = t925;
    *(uint8_t*)0x7fff001fefec = t926;
    *(uint8_t*)0x7fff001fefeb = t927;
    *(uint8_t*)0x7fff001fefea = t928;
    *(uint8_t*)0x7fff001fefe9 = t929;
    *(uint64_t*)0x7fff001fefe8 = v12676;

    // 0x1803b9909: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x1803b990e;

    // 0x1803b9916: call 0x1801a2aac
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x99;
    *(uint64_t*)0x7fff001feff8 = 0x1803b991b;

    // 0x1801a2aac: push r15
    *(uint8_t*)0x7fff001feff7 = t930;
    *(uint8_t*)0x7fff001feff6 = t931;
    *(uint8_t*)0x7fff001feff5 = t932;
    *(uint8_t*)0x7fff001feff4 = t933;
    *(uint8_t*)0x7fff001feff3 = t934;
    *(uint8_t*)0x7fff001feff2 = t935;
    *(uint8_t*)0x7fff001feff1 = t936;
    *(uint64_t*)0x7fff001feff0 = v12921;

    // 0x1801a2aae: push r14
    *(uint8_t*)0x7fff001fefef = t937;
    *(uint8_t*)0x7fff001fefee = t938;
    *(uint8_t*)0x7fff001fefed = t939;
    *(uint8_t*)0x7fff001fefec = t940;
    *(uint8_t*)0x7fff001fefeb = t941;
    *(uint8_t*)0x7fff001fefea = t942;
    *(uint8_t*)0x7fff001fefe9 = t943;
    *(uint64_t*)0x7fff001fefe8 = v12925;

    // 0x1801a2ab0: push r13
    *(uint8_t*)0x7fff001fefe7 = t944;
    *(uint8_t*)0x7fff001fefe6 = t945;
    *(uint8_t*)0x7fff001fefe5 = t946;
    *(uint8_t*)0x7fff001fefe4 = t947;
    *(uint8_t*)0x7fff001fefe3 = t948;
    *(uint8_t*)0x7fff001fefe2 = t949;
    *(uint8_t*)0x7fff001fefe1 = t950;
    *(uint64_t*)0x7fff001fefe0 = v12945;

    // 0x1801a2ab2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12935;

    // 0x1801a2ab4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t951;
    *(uint8_t*)0x7fff001fefd6 = t952;
    *(uint8_t*)0x7fff001fefd5 = t953;
    *(uint8_t*)0x7fff001fefd4 = t954;
    *(uint8_t*)0x7fff001fefd3 = t955;
    *(uint8_t*)0x7fff001fefd2 = t956;
    *(uint8_t*)0x7fff001fefd1 = t957;
    *(uint64_t*)0x7fff001fefd0 = v12941;

    // 0x1801a2ab5: push rdi
    *(uint8_t*)0x7fff001fefcf = t958;
    *(uint8_t*)0x7fff001fefce = t959;
    *(uint8_t*)0x7fff001fefcd = t960;
    *(uint8_t*)0x7fff001fefcc = t961;
    *(uint8_t*)0x7fff001fefcb = t962;
    *(uint8_t*)0x7fff001fefca = t963;
    *(uint8_t*)0x7fff001fefc9 = t964;
    *(uint64_t*)0x7fff001fefc8 = v12899;

    // 0x1801a2ab6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t965;
    *(uint8_t*)0x7fff001fefc6 = t966;
    *(uint8_t*)0x7fff001fefc5 = t967;
    *(uint8_t*)0x7fff001fefc4 = t968;
    *(uint8_t*)0x7fff001fefc3 = t969;
    *(uint8_t*)0x7fff001fefc2 = t970;
    *(uint8_t*)0x7fff001fefc1 = t971;
    *(uint64_t*)0x7fff001fefc0 = v12955;

    // 0x1801a2ab7: push rbx
    *(uint8_t*)0x7fff001fefbf = t972;
    *(uint8_t*)0x7fff001fefbe = t973;
    *(uint8_t*)0x7fff001fefbd = t974;
    *(uint8_t*)0x7fff001fefbc = t975;
    *(uint8_t*)0x7fff001fefbb = t976;
    *(uint8_t*)0x7fff001fefba = t977;
    *(uint8_t*)0x7fff001fefb9 = t978;
    *(uint64_t*)0x7fff001fefb8 = v12933;

    // 0x1801a2abf: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fef9f = t979;
    *(uint8_t*)0x7fff001fef9e = t980;
    *(uint8_t*)0x7fff001fef9d = t981;
    *(uint8_t*)0x7fff001fef9c = t982;
    *(uint8_t*)0x7fff001fef9b = t983;
    *(uint8_t*)0x7fff001fef9a = t984;
    *(uint8_t*)0x7fff001fef99 = t985;
    *(uint64_t*)0x7fff001fef98 = v12915;

    // 0x1801a2ac4: mov dword ptr [rsp + 0x3c], ecx
    *(uint8_t*)0x7fff001fef5f = t986;
    *(uint8_t*)0x7fff001fef5e = t987;
    *(uint8_t*)0x7fff001fef5d = t988;
    *(uint8_t*)0x7fff001fef5c = t989;
    *(uint32_t*)0x7fff001fef5c = t990;

    // 0x1801a2b29: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fef8f = t991;
    *(uint8_t*)0x7fff001fef8e = t992;
    *(uint8_t*)0x7fff001fef8d = t993;
    *(uint8_t*)0x7fff001fef8c = t994;
    *(uint8_t*)0x7fff001fef8b = t995;
    *(uint8_t*)0x7fff001fef8a = t996;
    *(uint8_t*)0x7fff001fef89 = t997;
    *(uint64_t*)0x7fff001fef88 = v12927;

    // 0x1801a2b31: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fef87 = t998;
    *(uint8_t*)0x7fff001fef86 = t999;
    *(uint8_t*)0x7fff001fef85 = t1000;
    *(uint8_t*)0x7fff001fef84 = t1001;
    *(uint8_t*)0x7fff001fef83 = t1002;
    *(uint8_t*)0x7fff001fef82 = t1003;
    *(uint8_t*)0x7fff001fef81 = t1004;
    *(uint64_t*)0x7fff001fef80 = v12905;

    // 0x1801a2b81: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001fefb7 = t1005;
    *(uint8_t*)0x7fff001fefb6 = t1006;
    *(uint8_t*)0x7fff001fefb5 = t1007;
    *(uint8_t*)0x7fff001fefb4 = t1008;
    *(uint8_t*)0x7fff001fefb3 = t1009;
    *(uint8_t*)0x7fff001fefb2 = t1010;
    *(uint8_t*)0x7fff001fefb1 = t1011;
    *(uint64_t*)0x7fff001fefb0 = v13218;

    // 0x1801a2b9b: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fef57 = t1012;
    *(uint8_t*)0x7fff001fef56 = t1013;
    *(uint8_t*)0x7fff001fef55 = t1014;
    *(uint8_t*)0x7fff001fef54 = t1015;
    *(uint8_t*)0x7fff001fef53 = t1016;
    *(uint8_t*)0x7fff001fef52 = t1017;
    *(uint8_t*)0x7fff001fef51 = t1018;
    *(uint64_t*)0x7fff001fef50 = v13267;

    // 0x1801a2bad: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef4f = t1019;
    *(uint8_t*)0x7fff001fef4e = t1020;
    *(uint8_t*)0x7fff001fef4d = t1021;
    *(uint8_t*)0x7fff001fef4c = t1022;
    *(uint8_t*)0x7fff001fef4b = t1023;
    *(uint8_t*)0x7fff001fef4a = t1024;
    *(uint8_t*)0x7fff001fef49 = t1025;
    *(uint64_t*)0x7fff001fef48 = v13239;

    // 0x1801a2bb2: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x2b;
    *(uint64_t*)0x7fff001fef18 = 0x1801a2bb4;

    // 0xb92d03ea3cd44b94: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1026;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1026;

    // 0xb92d03ea3cd44b96: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1027;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1027;

    // 0xb92d03ea3cd44b98: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1028;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1028;

    // 0xb92d03ea3cd44b9a: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1029;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1029;

    // 0xb92d03ea3cd44b9c: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1030;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1030;

    // 0xb92d03ea3cd44b9e: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1031;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1031;

    // 0xb92d03ea3cd44ba0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1032;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1032;

    // 0xb92d03ea3cd44ba2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1033;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1033;

    // 0xb92d03ea3cd44ba4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1034;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1034;

    // 0xb92d03ea3cd44ba6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1035;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1035;

    // 0xb92d03ea3cd44ba8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1036;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1036;

    // 0xb92d03ea3cd44baa: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1037;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1037;

    // 0xb92d03ea3cd44bac: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1038;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1038;

    // 0xb92d03ea3cd44bae: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1039;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1039;

    // 0xb92d03ea3cd44bb0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1040;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1040;

    // 0xb92d03ea3cd44bb2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1041;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1041;

    // 0xb92d03ea3cd44bb4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1042;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1042;

    // 0xb92d03ea3cd44bb6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1043;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1043;

    // 0xb92d03ea3cd44bb8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1044;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1044;

    // 0xb92d03ea3cd44bba: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1045;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1045;

    // 0xb92d03ea3cd44bbc: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1046;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1046;

    // 0xb92d03ea3cd44bbe: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1047;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1047;

    // 0xb92d03ea3cd44bc0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1048;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1048;

    // 0xb92d03ea3cd44bc2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1049;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1049;

    // 0xb92d03ea3cd44bc4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1050;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1050;

    // 0xb92d03ea3cd44bc6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1051;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1051;

    // 0xb92d03ea3cd44bc8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1052;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1052;

    // 0xb92d03ea3cd44bca: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1053;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1053;

    // 0xb92d03ea3cd44bcc: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1054;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1054;

    // 0xb92d03ea3cd44bce: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1055;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1055;

    // 0xb92d03ea3cd44bd0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1056;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1056;

    // 0xb92d03ea3cd44bd2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1057;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1057;

    // 0xb92d03ea3cd44bd4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1058;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1058;

    // 0xb92d03ea3cd44bd6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1059;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1059;

    // 0xb92d03ea3cd44bd8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1060;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1060;

    // 0xb92d03ea3cd44bda: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1061;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1061;

    // 0xb92d03ea3cd44bdc: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1062;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1062;

    // 0xb92d03ea3cd44bde: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1063;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1063;

    // 0xb92d03ea3cd44be0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1064;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1064;

    // 0xb92d03ea3cd44be2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1065;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1065;

    // 0xb92d03ea3cd44be4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t1066;
    *(uint8_t*)0xb92d03ea3cd44b94 = t1066;
```
