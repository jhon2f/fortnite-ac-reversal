# Devirtualized pseudocode — chain driver_14040a3a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040a3a2` |
| seed | `0xd1c13312ff609726` |
| insns_emulated | `4000` |
| expected_insns | `2002` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1f92bcfb263fa93` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1879 |
| raw mem_writes | 5957 |
| stmts after lifting | 7836 |
| constant-only writes before fold | 5912 |
| constant-only writes after fold  | 5912 |
| byte-stores coalesced | 4001 |
| stmts killed by DCE | 5303 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff070
   rdx = 0xa749fad618ad648e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1f92bcfb263fa95
```

## CSE common sub-expressions

```
    t1 = (v3014 - v2805)
    t2 = zext<?>(v3268)
    t3 = zext<?>(v3273)
    t4 = (v3281 >> 0x18)
    t5 = concat(0x0, ((v3299 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3307)
    t7 = (v3310 << 0x18)
    t8 = (v3274 | v3312)
    t9 = (v3326 >> 0x30)
   t10 = concat(0x0, ((v3369 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3373)
   t12 = zext<?>(v3381)
   t13 = (v3382 << 0x30)
   t14 = (v3319 & v3397)
   t15 = (v3399 | v3390)
   t16 = (v3413 - v3406)
   t17 = zext<?>(v3536)
   t18 = (v3528 * v3537)
   t19 = (v3548 + v3544)
   t20 = (v3556 - v3566)
   t21 = (v3578 + v3570)
   t22 = zext<?>(v3665)
   t23 = zext<?>(v3670)
   t24 = concat(0x0, ((v3687 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v3695)
   t26 = (v3698 << 0x18)
   t27 = (v3671 | v3700)
   t28 = concat(0x0, ((v3726 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3730)
   t30 = zext<?>(v3738)
   t31 = (v3739 << 0x30)
   t32 = (v3707 & v3754)
   t33 = (v3756 - v2946)
   t34 = (v3763 + v3747)
   t35 = (v3800 * v3537)
   t36 = (v3812 + v3808)
   t37 = (v3820 - v3828)
   t38 = (v3840 + v3832)
   t39 = (v3881 * v3537)
   t40 = (v3889 - v3883)
   t41 = (v3907 + v3883)
   t42 = (v3915 + v3932)
   t43 = (v3974 * v3537)
   t44 = (v3976 - v3984)
   t45 = (v4002 + v3984)
   t46 = (v4010 + v3998)
   t47 = (v4087 * v3988)
   t48 = (v4110 + v4095)
   t49 = (v4118 - v4128)
   t50 = (v4140 + v4132)
   t51 = zext<?>(v4222)
   t52 = zext<?>(v4227)
   t53 = (v3854 + v2795)
   t54 = (v4235 + 0xfffffffffffffeb0)
   t55 = -(v3854)
   t56 = concat(0x0, ((v4294 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4302)
   t58 = (v4311 << 0x18)
   t59 = (v4228 | v4313)
   t60 = concat(0x0, ((v4339 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4343)
   t62 = zext<?>(v4351)
   t63 = (v4320 & v4360)
   t64 = (v4352 << 0x30)
   t65 = (v4362 | v4369)
   t66 = (v4407 - v2946)
   t67 = (v4409 + v4398)
   t68 = (v4425 + v4417)
   t69 = (v4454 * v3988)
   t70 = (v4466 + v4462)
   t71 = (v4474 - v4482)
   t72 = (v4494 + v4486)
   t73 = (v4513 - v4482)
   t74 = (v4482 + v2946)
   t75 = (v4562 + v4554)
   t76 = (v4694 + v4405)
   t77 = (v2946 - v4701)
   t78 = (v4719 + v4711)
   t79 = (v4709 - v4383)
   t80 = (v4863 ^ v4859)
   t81 = (v4865 * v4859)
   t82 = (v4876 >> 0x3c)
   t83 = (v4902 >> 0x3a)
   t84 = zext<?>(v4913)
   t85 = (v4906 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
   t86 = (v4916 ^ v4872)
   t87 = (v4932 ^ v4930)
   t88 = (v4934 * v4930)
   t89 = (v4945 >> 0x3c)
   t90 = (v4954 >> 0x3a)
   t91 = zext<?>(v4965)
   t92 = (v4958 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
   t93 = (v4923 * v4859)
   t94 = (v4968 ^ v4941)
   t95 = (v4979 * v4930)
   t96 = (v4986 ^ v4975)
   t97 = (v4999 ^ v4997)
   t98 = (v5001 * v4997)
   t99 = (v5012 >> 0x3c)
  t100 = (v5021 >> 0x3a)
  t101 = zext<?>(v5032)
  t102 = (v5025 >> (zext<64>(extract<7:0>(v5014)) & 0x3f))
  t103 = (v5042 + v4990)
  t104 = (v5035 ^ v5008)
  t105 = (v5052 * v4997)
  t106 = (v5059 ^ v4975)
  t107 = (v5072 ^ v5070)
  t108 = (v5074 * v5070)
  t109 = (v5085 >> 0x3c)
  t110 = (v5094 >> 0x3a)
  t111 = zext<?>(v5105)
  t112 = (v5098 >> (zext<64>(extract<7:0>(v5087)) & 0x3f))
  t113 = (v5115 ^ v5063)
  t114 = (v5108 ^ v5081)
  t115 = (v5124 * v5070)
  t116 = (v5131 ^ v4975)
  t117 = (v5142 ^ v5135)
  t118 = (v5144 | v5117)
  t119 = concat(0x0, ((v5163 == 1) ? 0x1 : 0x0))
  t120 = (v5169 ^ v5167)
  t121 = (v5171 * v5167)
  t122 = (v5182 >> 0x3c)
  t123 = (v5191 >> 0x3a)
  t124 = zext<?>(v5202)
  t125 = (v5195 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
  t126 = (v5205 ^ v5178)
  t127 = (v5242 * v5167)
  t128 = (v5249 ^ v4975)
  t129 = concat(0x0, ((v5275 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5279)
  t131 = (v5280 * v5044)
  t132 = (v5468 - v5350)
  t133 = (v5470 + 0x169f8)
  t134 = (v5486 + v5350)
  t135 = (v5885 - v5877)
  t136 = (v5895 + v5887)
  t137 = (v6246 - v5929)
  t138 = (v6309 - v6307)
  t139 = (v6353 ^ v6349)
  t140 = (v6355 * v6349)
  t141 = (v6366 >> 0x3c)
  t142 = (v6392 >> 0x24)
  t143 = zext<?>(v6403)
  t144 = (v6396 >> (zext<64>(extract<7:0>(v6368)) & 0x3f))
  t145 = (v6413 - v6341)
  t146 = (v6425 ^ v6423)
  t147 = (v6427 * v6423)
  t148 = (v6438 >> 0x3c)
  t149 = (v6447 >> 0x24)
  t150 = zext<?>(v6458)
  t151 = (v6451 >> (zext<64>(extract<7:0>(v6440)) & 0x3f))
  t152 = (v6406 ^ v6362)
  t153 = (v6468 * v6349)
  t154 = (v6461 ^ v6434)
  t155 = (v6479 * v6423)
  t156 = (v6486 ^ v6475)
  t157 = (v6499 ^ v6497)
  t158 = (v6501 * v6497)
  t159 = (v6512 >> 0x3c)
  t160 = (v6521 >> 0x24)
  t161 = zext<?>(v6532)
  t162 = (v6525 >> (zext<64>(extract<7:0>(v6514)) & 0x3f))
  t163 = (v6542 ^ v6490)
  t164 = (v6535 ^ v6508)
  t165 = (v6551 * v6497)
  t166 = (v6558 ^ v6475)
  t167 = (v6569 ^ v6562)
  t168 = (v6571 | v6544)
  t169 = concat(0x3239d44cc5b159, ((v6611 == 1) ? 0x1 : 0x0))
  t170 = (v6625 ^ v6621)
  t171 = (v6627 * v6621)
  t172 = (v6638 >> 0x3c)
  t173 = (v6647 >> 0x24)
  t174 = zext<?>(v6658)
  t175 = (v6651 >> (zext<64>(extract<7:0>(v6640)) & 0x3f))
  t176 = (v6661 ^ v6634)
  t177 = (v6691 * v6621)
  t178 = (v6698 ^ v6475)
  t179 = concat(0x0, ((v6731 == 1) ? 0x1 : 0x0))
  t180 = (v6623 ^ v6737)
  t181 = (v6739 * v6737)
  t182 = (v6750 >> 0x3c)
  t183 = (v6759 >> 0x24)
  t184 = zext<?>(v6770)
  t185 = (v6763 >> (zext<64>(extract<7:0>(v6752)) & 0x3f))
  t186 = (v6773 ^ v6746)
  t187 = (v6789 * v6737)
  t188 = (v6796 ^ v6475)
  t189 = (v6807 - v5929)
  t190 = (v6841 + v6833)
  t191 = (v5929 + v3041)
  t192 = (v6883 + v6875)
  t193 = concat(extract<63:8>(v6918), (extract<7:0>(v3536) ^ 0x1))
  t194 = zext<?>(v6928)
  t195 = zext<?>(v6931)
  t196 = (v6939 * v6941)
  t197 = (v6941 - v6947)
  t198 = zext<?>(v6959)
  t199 = (v6943 - v6947)
  t200 = zext<?>(v7171)
  t201 = (v7181 - v7179)
  t202 = (v7191 * v7183)
  t203 = (v7198 + v7179)
  t204 = (v7403 - v7405)
  t205 = (v7451 + v7405)
  t206 = (v7671 - v7669)
  t207 = -(v7669)
  t208 = (v7669 + v7690)
  t209 = (v7696 - v7690)
  t210 = (v7787 + v7779)
  t211 = (v7977 + v6897)
  t212 = (v7993 + v7985)
  t213 = (v8175 + v2058)
  t214 = (v8512 & v8510)
  t215 = (v8514 + v8514)
  t216 = (v8228 + v8510)
  t217 = (v8529 - v8521)
  t218 = (v8544 & v8554)
  t219 = (v8563 >> 0x24)
  t220 = (v8531 >> 0x23)
  t221 = zext<?>(v8579)
  t222 = (v8546 & v8554)
  t223 = concat(0x0, (((~(v8603) & ~(v8607)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v8611)
  t225 = zext<?>(v8627)
  t226 = zext<?>(v8636)
  t227 = zext<?>(v8645)
  t228 = (v8646 << 0x24)
  t229 = (v8654 | v8587)
  t230 = (v8750 & v8554)
  t231 = (v8759 + v8295)
  t232 = (v8761 & v8554)
  t233 = (v8295 >> 0x24)
  t234 = zext<?>(v8791)
  t235 = (v8792 << 0x24)
  t236 = (v8800 | v8769)
  t237 = (v9231 * v9227)
  t238 = (v9233 + v8042)
  t239 = (v9219 + v9237)
  t240 = (v9255 + v9237)
  t241 = (v9262 - v9270)
  t242 = (v9282 + v9274)
  t243 = (v9292 * v9229)
  t244 = (v9270 + v9294)
  t245 = (v9357 ^ v9353)
  t246 = (v9359 * v9353)
  t247 = (v9370 >> 0x3c)
  t248 = (v9396 >> 0x18)
  t249 = zext<?>(v9407)
  t250 = (v9400 >> (zext<64>(extract<7:0>(v9372)) & 0x3f))
  t251 = (v9410 ^ v9366)
  t252 = (v9426 ^ v9424)
  t253 = (v9428 * v9424)
  t254 = (v9439 >> 0x3c)
  t255 = (v9448 >> 0x18)
  t256 = zext<?>(v9459)
  t257 = (v9452 >> (zext<64>(extract<7:0>(v9441)) & 0x3f))
  t258 = (v9417 * v9353)
  t259 = (v9475 ^ v9473)
  t260 = (v9477 * v9473)
  t261 = (v9488 >> 0x3c)
  t262 = (v9497 >> 0x18)
  t263 = zext<?>(v9508)
  t264 = (v9501 >> (zext<64>(extract<7:0>(v9490)) & 0x3f))
  t265 = (v9462 ^ v9435)
  t266 = (v9518 * v9525)
  t267 = (v9511 ^ v9484)
  t268 = (v9531 * v9473)
  t269 = (v9469 ^ v9527)
  t270 = (v9577 + v9559)
  t271 = (v9538 ^ v9527)
  t272 = (v9594 ^ v9587)
  t273 = concat(0x0, ((v9608 == 0) ? 0x1 : 0x0))
  t274 = (v9625 ^ v9623)
  t275 = (v9627 * v9623)
  t276 = (v9638 >> 0x3c)
  t277 = (v9647 >> 0x18)
  t278 = zext<?>(v9658)
  t279 = (v9651 >> (zext<64>(extract<7:0>(v9640)) & 0x3f))
  t280 = (v9661 ^ v9634)
  t281 = (v9683 * v9623)
  t282 = (v9690 ^ v9527)
  t283 = (v9701 ^ v9694)
  t284 = concat(0x0, ((v9715 == 0) ? 0x1 : 0x0))
  t285 = (v9710 | v9603)
  t286 = concat(0x0, ((v9742 == 1) ? 0x1 : 0x0))
  t287 = (v9748 ^ v9746)
  t288 = (v9750 * v9746)
  t289 = (v9761 >> 0x3c)
  t290 = (v9770 >> 0x18)
  t291 = zext<?>(v9781)
  t292 = (v9774 >> (zext<64>(extract<7:0>(v9763)) & 0x3f))
  t293 = (v9784 ^ v9757)
  t294 = (v9806 * v9746)
  t295 = (v9813 ^ v9527)
  t296 = concat(0x0, ((v9839 == 0) ? 0x1 : 0x0))
  t297 = concat(0x0, ((v9839 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v9858)
  t299 = (v9883 ^ v9879)
  t300 = (v9885 * v9879)
  t301 = (v9896 >> 0x3c)
  t302 = (v9914 >> 0x32)
  t303 = zext<?>(v9925)
  t304 = (v9918 >> (zext<64>(extract<7:0>(v9898)) & 0x3f))
  t305 = (v9928 ^ v9892)
  t306 = (v9944 ^ v9942)
  t307 = (v9946 * v9942)
  t308 = (v9957 >> 0x3c)
  t309 = (v9966 >> 0x32)
  t310 = zext<?>(v9977)
  t311 = (v9970 >> (zext<64>(extract<7:0>(v9959)) & 0x3f))
  t312 = (v9935 * v9879)
  t313 = (v9980 ^ v9953)
  t314 = (v9991 * v9942)
  t315 = (v9998 ^ v9987)
  t316 = (v10011 ^ v10009)
  t317 = (v10013 * v10009)
  t318 = (v10024 >> 0x3c)
  t319 = (v10033 >> 0x32)
  t320 = zext<?>(v10044)
  t321 = (v10037 >> (zext<64>(extract<7:0>(v10026)) & 0x3f))
  t322 = (v10054 ^ v10002)
  t323 = (v10047 ^ v10020)
  t324 = (v10063 * v10009)
  t325 = (v10070 ^ v9987)
  t326 = (v10081 ^ v10074)
  t327 = (v9579 * v9866)
  t328 = (v10140 - v10090)
  t329 = (v10083 | v10056)
  t330 = concat(extract<63:8>(v10020), ((v10159 == 1) ? 0x1 : 0x0))
  t331 = (v10165 ^ v10163)
  t332 = (v10167 * v10163)
  t333 = (v10178 >> 0x3c)
  t334 = (v10187 >> 0x32)
  t335 = zext<?>(v10198)
  t336 = (v10191 >> (zext<64>(extract<7:0>(v10180)) & 0x3f))
  t337 = (v10201 ^ v10174)
  t338 = (v10225 * v10163)
  t339 = concat(extract<63:8>(v10020), (((v10159 == 1) ? 0x1 : 0x0) & 0x1))
  t340 = (v10232 ^ v9987)
  t341 = concat(0x0, ((v10265 == 1) ? 0x1 : 0x0))
  t342 = (v9881 ^ v10288)
  t343 = (v10290 * v10288)
  t344 = (v10301 >> 0x3c)
  t345 = (v10310 >> 0x32)
  t346 = zext<?>(v10321)
  t347 = (v10314 >> (zext<64>(extract<7:0>(v10303)) & 0x3f))
  t348 = zext<?>(v10332)
  t349 = zext<?>(v10335)
  t350 = (v10324 ^ v10297)
  t351 = (v10354 * v10288)
  t352 = (v10361 ^ v9987)
  t353 = (v10150 + v10090)
  t354 = (v10391 - v10383)
  t355 = (v10412 + v10393)
  t356 = (v10414 * v10336)
  t357 = (v10487 + v10383)
  t358 = (v10576 - v10491)
  t359 = (v10922 - v10586)
  t360 = (v10929 - v10616)
  t361 = (v11023 + v10937)
  t362 = (v11136 + v10491)
  t363 = (v11146 - v11138)
  t364 = (v11436 - v10491)
  t365 = (v11443 - v10616)
  t366 = (v11475 + v11467)
  t367 = (v11138 + v8215)
  t368 = (v11501 + v11493)
  t369 = (v11556 - v11574)
  t370 = (v11576 + v11547)
  t371 = (v11592 + v11584)
  t372 = (v11570 + v11619)
  t373 = (v11619 - v11574)
  t374 = (v11631 - v11615)
  t375 = (v11629 + v11653)
  t376 = -(v11653)
  t377 = (v11702 * v11710)
  t378 = (v11621 - v11712)
  t379 = (v11724 + v11716)
  t380 = (v11712 + v11558)
  t381 = (v11742 + v11734)
  t382 = (v11761 | v11768)
  t383 = (v11726 * v11786)
  t384 = (v11744 + v11793)
  t385 = (v11826 * v11710)
  t386 = (v11838 - v11834)
  t387 = (v11848 + v11840)
  t388 = (v11834 + v11860)
  t389 = (v11872 + v11864)
  t390 = (v11850 * v11786)
  t391 = (v11874 + v11882)
  t392 = (v11905 * v11786)
  t393 = (v11907 + v8074)
  t394 = zext<?>(v12081)
  t395 = (v12096 * v11965)
  t396 = extract<127:64>((zext<?>(v12096) * 0x6ec55afaa21cdad8))
  t397 = (v12107 + v11934)
  t398 = ((v12112 + v11951) + zext<?>(v12122))
  t399 = (v12136 + v12120)
  t400 = ((v12157 + v12128) + zext<?>(v12140))
  t401 = (v12205 - v12198)
  t402 = (v12215 + v12207)
  t403 = (v12217 * v11786)
  t404 = (v12227 + v12235)
  t405 = (v12258 * v9859)
  t406 = (v12270 - v12266)
  t407 = (v12280 + v12272)
  t408 = (v12290 + v12266)
  t409 = (v12282 * v11786)
  t410 = (v12292 + v12300)
  t411 = (v12314 * v8323)
  t412 = (v12321 * v11786)
  t413 = (v12325 + v9294)
  t414 = (v12337 * v11786)
  t415 = (v12343 + v12339)
  t416 = (v12345 * v8336)
  t417 = (v12357 | v9610)
  t418 = (v12366 | v12359)
  t419 = (v12375 | v11770)
  t420 = (v12398 * v12391)
  t421 = (v12404 + v12400)
  t422 = (v12406 * v8349)
  t423 = concat(extract<63:8>(v12400), 0xae)
  t424 = zext<?>(v12429)
  t425 = concat(extract<63:8>(v12400), 0xaf)
  t426 = concat(extract<63:8>(v12359), 0x0)
  t427 = concat(extract<63:8>(v12430), 0xae)
  t428 = zext<?>(v12455)
  t429 = (v12686 + v9559)
  t430 = (v12688 * v12705)
  t431 = (v12707 + v12711)
  t432 = (v12698 - v12713)
  t433 = (v12729 + v12721)
  t434 = (v12739 + v12713)
  t435 = (v12749 | v12751)
  t436 = (v12731 * v12753)
  t437 = (v12741 + v12760)
  t438 = (v12785 + v10365)
  t439 = (v12787 * v12751)
  t440 = (v12799 + v12801)
  t441 = (v12811 + v12803)
  t442 = (v12813 + v12795)
  t443 = (v12840 * v12705)
  t444 = (v12846 * v12705)
  t445 = (v12852 + v12848)
  t446 = (v12854 * v12764)
  t447 = (v12848 - v12862)
  t448 = (v12874 + v12866)
  t449 = (v12866 - v12884)
  t450 = (v12896 + v12888)
  t451 = (v12927 + v12919)
  t452 = (v12842 + v12801)
  t453 = (v12941 + v12862)
  t454 = (v12949 + v12884)
  t455 = (v12981 + v12973)
  t456 = (v12983 + v11526)
  t457 = zext<?>(v13053)
  t458 = extract<63:56>(v2048)
  t459 = extract<55:48>(v2048)
  t460 = extract<47:40>(v2048)
  t461 = extract<39:32>(v2048)
  t462 = extract<31:24>(v2048)
  t463 = extract<23:16>(v2048)
  t464 = extract<15:8>(v2048)
  t465 = extract<63:56>(v2050)
  t466 = extract<55:48>(v2050)
  t467 = extract<47:40>(v2050)
  t468 = extract<39:32>(v2050)
  t469 = extract<31:24>(v2050)
  t470 = extract<23:16>(v2050)
  t471 = extract<15:8>(v2050)
  t472 = extract<63:56>(v2054)
  t473 = extract<55:48>(v2054)
  t474 = extract<47:40>(v2054)
  t475 = extract<39:32>(v2054)
  t476 = extract<31:24>(v2054)
  t477 = extract<23:16>(v2054)
  t478 = extract<15:8>(v2054)
  t479 = extract<63:56>(v2058)
  t480 = extract<55:48>(v2058)
  t481 = extract<47:40>(v2058)
  t482 = extract<39:32>(v2058)
  t483 = extract<31:24>(v2058)
  t484 = extract<23:16>(v2058)
  t485 = extract<15:8>(v2058)
  t486 = extract<63:56>(v2056)
  t487 = extract<55:48>(v2056)
  t488 = extract<47:40>(v2056)
  t489 = extract<39:32>(v2056)
  t490 = extract<31:24>(v2056)
  t491 = extract<23:16>(v2056)
  t492 = extract<15:8>(v2056)
  t493 = extract<63:56>(v2051)
  t494 = extract<55:48>(v2051)
  t495 = extract<47:40>(v2051)
  t496 = extract<39:32>(v2051)
  t497 = extract<31:24>(v2051)
  t498 = extract<23:16>(v2051)
  t499 = extract<15:8>(v2051)
  t500 = extract<63:56>(v2053)
  t501 = extract<55:48>(v2053)
  t502 = extract<47:40>(v2053)
  t503 = extract<39:32>(v2053)
  t504 = extract<31:24>(v2053)
  t505 = extract<23:16>(v2053)
  t506 = extract<15:8>(v2053)
  t507 = extract<63:56>(v2055)
  t508 = extract<55:48>(v2055)
  t509 = extract<47:40>(v2055)
  t510 = extract<39:32>(v2055)
  t511 = extract<31:24>(v2055)
  t512 = extract<23:16>(v2055)
  t513 = extract<15:8>(v2055)
  t514 = extract<63:56>(v2057)
  t515 = extract<55:48>(v2057)
  t516 = extract<47:40>(v2057)
  t517 = extract<39:32>(v2057)
  t518 = extract<31:24>(v2057)
  t519 = extract<23:16>(v2057)
  t520 = extract<15:8>(v2057)
  t521 = extract<63:56>(v2403)
  t522 = extract<55:48>(v2403)
  t523 = extract<47:40>(v2403)
  t524 = extract<39:32>(v2403)
  t525 = extract<31:24>(v2403)
  t526 = extract<23:16>(v2403)
  t527 = extract<15:8>(v2403)
  t528 = extract<63:56>(v2059)
  t529 = extract<55:48>(v2059)
  t530 = extract<47:40>(v2059)
  t531 = extract<39:32>(v2059)
  t532 = extract<31:24>(v2059)
  t533 = extract<23:16>(v2059)
  t534 = extract<15:8>(v2059)
  t535 = extract<63:56>(v2049)
  t536 = extract<55:48>(v2049)
  t537 = extract<47:40>(v2049)
  t538 = extract<39:32>(v2049)
  t539 = extract<31:24>(v2049)
  t540 = extract<23:16>(v2049)
  t541 = extract<15:8>(v2049)
  t542 = extract<63:56>(v3054)
  t543 = extract<55:48>(v3054)
  t544 = extract<47:40>(v3054)
  t545 = extract<39:32>(v3054)
  t546 = extract<31:24>(v3054)
  t547 = extract<23:16>(v3054)
  t548 = extract<15:8>(v3054)
  t549 = extract<63:56>(v3067)
  t550 = extract<55:48>(v3067)
  t551 = extract<47:40>(v3067)
  t552 = extract<39:32>(v3067)
  t553 = extract<31:24>(v3067)
  t554 = extract<23:16>(v3067)
  t555 = extract<15:8>(v3067)
  t556 = extract<63:56>(v3106)
  t557 = extract<55:48>(v3106)
  t558 = extract<47:40>(v3106)
  t559 = extract<39:32>(v3106)
  t560 = extract<31:24>(v3106)
  t561 = extract<23:16>(v3106)
  t562 = extract<15:8>(v3106)
  t563 = extract<63:56>(v3121)
  t564 = extract<55:48>(v3121)
  t565 = extract<47:40>(v3121)
  t566 = extract<39:32>(v3121)
  t567 = extract<31:24>(v3121)
  t568 = extract<23:16>(v3121)
  t569 = extract<15:8>(v3121)
  t570 = extract<63:56>(v3134)
  t571 = extract<55:48>(v3134)
  t572 = extract<47:40>(v3134)
  t573 = extract<39:32>(v3134)
  t574 = extract<31:24>(v3134)
  t575 = extract<23:16>(v3134)
  t576 = extract<15:8>(v3134)
  t577 = extract<63:56>(v3173)
  t578 = extract<55:48>(v3173)
  t579 = extract<47:40>(v3173)
  t580 = extract<39:32>(v3173)
  t581 = extract<31:24>(v3173)
  t582 = extract<23:16>(v3173)
  t583 = extract<15:8>(v3173)
  t584 = extract<31:0>((0x8 + v2805))
  t585 = (v3268 & 0xffffff)
  t586 = (v3273 - 0x8)
  t587 = extract<31:0>((v3305 + v3283))
  t588 = extract<63:56>(v2805)
  t589 = extract<55:48>(v2805)
  t590 = extract<47:40>(v2805)
  t591 = extract<39:32>(v2805)
  t592 = extract<31:24>(v2805)
  t593 = extract<23:16>(v2805)
  t594 = extract<15:8>(v2805)
  t595 = extract<63:56>(v3339)
  t596 = extract<55:48>(v3339)
  t597 = extract<47:40>(v3339)
  t598 = extract<39:32>(v3339)
  t599 = extract<31:24>(v3339)
  t600 = extract<23:16>(v3339)
  t601 = extract<15:8>(v3339)
  t602 = (v3307 & 0xffffff)
  t603 = (extract<31:0>(v3371) & extract<31:0>(v3305))
  t604 = (v3373 + extract<31:0>(v3339))
  t605 = extract<63:56>(v3119)
  t606 = extract<55:48>(v3119)
  t607 = extract<47:40>(v3119)
  t608 = extract<39:32>(v3119)
  t609 = extract<31:24>(v3119)
  t610 = extract<23:16>(v3119)
  t611 = extract<15:8>(v3119)
  t612 = (extract<31:0>(v3119) >> 0x1f)
  t613 = extract<31:0>((0x10 + v3266))
  t614 = (v3665 & 0xffffff)
  t615 = (v3670 - 0x10)
  t616 = extract<31:0>((v3693 + v3283))
  t617 = (v3695 & 0xffffff)
  t618 = (extract<31:0>(v3728) & extract<31:0>(v3693))
  t619 = (v3730 + extract<31:0>(v3339))
  t620 = extract<63:56>(v3936)
  t621 = extract<55:48>(v3936)
  t622 = extract<47:40>(v3936)
  t623 = extract<39:32>(v3936)
  t624 = extract<31:24>(v3936)
  t625 = extract<23:16>(v3936)
  t626 = extract<15:8>(v3936)
  t627 = extract<63:56>(v4018)
  t628 = extract<55:48>(v4018)
  t629 = extract<47:40>(v4018)
  t630 = extract<39:32>(v4018)
  t631 = extract<31:24>(v4018)
  t632 = extract<23:16>(v4018)
  t633 = extract<15:8>(v4018)
  t634 = extract<63:56>(v3988)
  t635 = extract<55:48>(v3988)
  t636 = extract<47:40>(v3988)
  t637 = extract<39:32>(v3988)
  t638 = extract<31:24>(v3536)
  t639 = extract<23:16>(v3536)
  t640 = extract<15:8>(v3536)
  t641 = extract<31:0>((0x18 + v4220))
  t642 = (v4222 & 0xffffff)
  t643 = extract<63:56>(v4237)
  t644 = extract<55:48>(v4237)
  t645 = extract<47:40>(v4237)
  t646 = extract<39:32>(v4237)
  t647 = extract<31:24>(v4237)
  t648 = extract<23:16>(v4237)
  t649 = extract<15:8>(v4237)
  t650 = (v4227 - 0x18)
  t651 = (extract<31:0>(v3283) + extract<31:0>(v4300))
  t652 = (v4302 & 0xffffff)
  t653 = (extract<31:0>(v4341) & extract<31:0>(v4300))
  t654 = (v4343 + extract<31:0>(v3339))
  t655 = extract<63:56>(v4376)
  t656 = extract<55:48>(v4376)
  t657 = extract<47:40>(v4376)
  t658 = extract<39:32>(v4376)
  t659 = extract<31:24>(v4376)
  t660 = extract<23:16>(v4376)
  t661 = extract<15:8>(v4376)
  t662 = extract<63:56>(v4535)
  t663 = extract<55:48>(v4535)
  t664 = extract<47:40>(v4535)
  t665 = extract<39:32>(v4535)
  t666 = extract<31:24>(v4535)
  t667 = extract<23:16>(v4535)
  t668 = extract<15:8>(v4535)
  t669 = extract<63:56>(v4758)
  t670 = extract<55:48>(v4758)
  t671 = extract<47:40>(v4758)
  t672 = extract<39:32>(v4758)
  t673 = extract<31:24>(v4758)
  t674 = extract<23:16>(v4758)
  t675 = extract<15:8>(v4758)
  t676 = extract<31:0>(v4878)
  t677 = extract<31:0>(v4947)
  t678 = extract<31:0>(v5014)
  t679 = extract<31:0>(v5087)
  t680 = extract<31:0>(v5184)
  t681 = (v5253 - v5260)
  t682 = (extract<31:0>(v5277) & extract<31:0>(v5165))
  t683 = extract<31:0>(v6368)
  t684 = extract<31:0>(v6440)
  t685 = extract<31:0>(v6514)
  t686 = extract<31:0>(v6640)
  t687 = (v6709 - v6716)
  t688 = extract<31:0>(v6752)
  t689 = extract<63:56>(v6897)
  t690 = extract<55:48>(v6897)
  t691 = extract<47:40>(v6897)
  t692 = extract<39:32>(v6897)
  t693 = extract<31:24>(v6897)
  t694 = extract<23:16>(v6897)
  t695 = extract<15:8>(v6897)
  t696 = (extract<7:0>(v3536) ^ 0x1)
  t697 = zext<?>(v6927)
  t698 = (v6928 & 0x1)
  t699 = (v6931 | 0x1)
  t700 = extract<63:56>(v6905)
  t701 = extract<55:48>(v6905)
  t702 = extract<47:40>(v6905)
  t703 = extract<39:32>(v6905)
  t704 = extract<31:24>(v6905)
  t705 = extract<23:16>(v6905)
  t706 = extract<15:8>(v6905)
  t707 = extract<63:56>(v7024)
  t708 = extract<55:48>(v7024)
  t709 = extract<47:40>(v7024)
  t710 = extract<39:32>(v7024)
  t711 = extract<31:24>(v7024)
  t712 = extract<23:16>(v7024)
  t713 = extract<15:8>(v7024)
  t714 = extract<63:56>(v7150)
  t715 = extract<55:48>(v7150)
  t716 = extract<47:40>(v7150)
  t717 = extract<39:32>(v7150)
  t718 = extract<31:24>(v7150)
  t719 = extract<23:16>(v7150)
  t720 = extract<15:8>(v7150)
  t721 = (0x1 & v6959)
  t722 = extract<63:56>(v7202)
  t723 = extract<55:48>(v7202)
  t724 = extract<47:40>(v7202)
  t725 = extract<39:32>(v7202)
  t726 = extract<31:24>(v7202)
  t727 = extract<23:16>(v7202)
  t728 = extract<15:8>(v7202)
  t729 = extract<63:56>(v7455)
  t730 = extract<55:48>(v7455)
  t731 = extract<47:40>(v7455)
  t732 = extract<39:32>(v7455)
  t733 = extract<31:24>(v7455)
  t734 = extract<23:16>(v7455)
  t735 = extract<15:8>(v7455)
  t736 = extract<63:56>(v7724)
  t737 = extract<55:48>(v7724)
  t738 = extract<47:40>(v7724)
  t739 = extract<39:32>(v7724)
  t740 = extract<31:24>(v7724)
  t741 = extract<23:16>(v7724)
  t742 = extract<15:8>(v7724)
  t743 = extract<63:56>(v8013)
  t744 = extract<55:48>(v8013)
  t745 = extract<47:40>(v8013)
  t746 = extract<39:32>(v8013)
  t747 = extract<31:24>(v8013)
  t748 = extract<23:16>(v8013)
  t749 = extract<15:8>(v8013)
  t750 = extract<63:56>(v8179)
  t751 = extract<55:48>(v8179)
  t752 = extract<47:40>(v8179)
  t753 = extract<39:32>(v8179)
  t754 = extract<31:24>(v8179)
  t755 = extract<23:16>(v8179)
  t756 = extract<15:8>(v8179)
  t757 = extract<63:56>(v8215)
  t758 = extract<55:48>(v8215)
  t759 = extract<47:40>(v8215)
  t760 = extract<39:32>(v8215)
  t761 = extract<31:24>(v8215)
  t762 = extract<23:16>(v8215)
  t763 = extract<15:8>(v8215)
  t764 = extract<63:56>(v8230)
  t765 = extract<55:48>(v8230)
  t766 = extract<47:40>(v8230)
  t767 = extract<39:32>(v8230)
  t768 = extract<31:24>(v8230)
  t769 = extract<23:16>(v8230)
  t770 = extract<15:8>(v8230)
  t771 = extract<63:56>(v8256)
  t772 = extract<55:48>(v8256)
  t773 = extract<47:40>(v8256)
  t774 = extract<39:32>(v8256)
  t775 = extract<31:24>(v8256)
  t776 = extract<23:16>(v8256)
  t777 = extract<15:8>(v8256)
  t778 = extract<63:56>(v8297)
  t779 = extract<55:48>(v8297)
  t780 = extract<47:40>(v8297)
  t781 = extract<39:32>(v8297)
  t782 = extract<31:24>(v8297)
  t783 = extract<23:16>(v8297)
  t784 = extract<15:8>(v8297)
  t785 = extract<63:56>(v8310)
  t786 = extract<55:48>(v8310)
  t787 = extract<47:40>(v8310)
  t788 = extract<39:32>(v8310)
  t789 = extract<31:24>(v8310)
  t790 = extract<23:16>(v8310)
  t791 = extract<15:8>(v8310)
  t792 = extract<63:56>(v8323)
  t793 = extract<55:48>(v8323)
  t794 = extract<47:40>(v8323)
  t795 = extract<39:32>(v8323)
  t796 = extract<31:24>(v8323)
  t797 = extract<23:16>(v8323)
  t798 = extract<15:8>(v8323)
  t799 = extract<63:56>(v8336)
  t800 = extract<55:48>(v8336)
  t801 = extract<47:40>(v8336)
  t802 = extract<39:32>(v8336)
  t803 = extract<31:24>(v8336)
  t804 = extract<23:16>(v8336)
  t805 = extract<15:8>(v8336)
  t806 = extract<63:56>(v8349)
  t807 = extract<55:48>(v8349)
  t808 = extract<47:40>(v8349)
  t809 = extract<39:32>(v8349)
  t810 = extract<31:24>(v8349)
  t811 = extract<23:16>(v8349)
  t812 = extract<15:8>(v8349)
  t813 = extract<63:56>(v8362)
  t814 = extract<55:48>(v8362)
  t815 = extract<47:40>(v8362)
  t816 = extract<39:32>(v8362)
  t817 = extract<31:24>(v8362)
  t818 = extract<23:16>(v8362)
  t819 = extract<15:8>(v8362)
  t820 = extract<63:56>(v8228)
  t821 = extract<55:48>(v8228)
  t822 = extract<47:40>(v8228)
  t823 = extract<39:32>(v8228)
  t824 = extract<31:24>(v8228)
  t825 = extract<23:16>(v8228)
  t826 = extract<15:8>(v8228)
  t827 = (extract<31:0>(v8572) & 0x2959d7c)
  t828 = (v8587 - v8556)
  t829 = (extract<31:0>(v8609) | v8579)
  t830 = (v8556 - v8510)
  t831 = (extract<31:0>(v8565) + zext<?>(v8621))
  t832 = (v8627 - v8611)
  t833 = (v8636 + 0x94acebe)
  t834 = (v8769 - v8752)
  t835 = ((extract<31:0>(v8776) + 0xffffffff) + zext<?>(v8785))
  t836 = extract<63:56>(v8807)
  t837 = extract<55:48>(v8807)
  t838 = extract<47:40>(v8807)
  t839 = extract<39:32>(v8807)
  t840 = extract<31:24>(v8807)
  t841 = extract<23:16>(v8807)
  t842 = extract<15:8>(v8807)
  t843 = extract<63:56>(v9294)
  t844 = extract<55:48>(v9294)
  t845 = extract<47:40>(v9294)
  t846 = extract<39:32>(v9294)
  t847 = extract<31:24>(v9294)
  t848 = extract<23:16>(v9294)
  t849 = extract<15:8>(v9294)
  t850 = extract<63:56>(v9334)
  t851 = extract<55:48>(v9334)
  t852 = extract<47:40>(v9334)
  t853 = extract<39:32>(v9334)
  t854 = extract<31:24>(v9334)
  t855 = extract<23:16>(v9334)
  t856 = extract<15:8>(v9334)
  t857 = extract<31:0>(v9372)
  t858 = extract<31:0>(v9441)
  t859 = extract<31:0>(v9490)
  t860 = extract<63:56>(v9559)
  t861 = extract<55:48>(v9559)
  t862 = extract<47:40>(v9559)
  t863 = extract<39:32>(v9559)
  t864 = extract<31:24>(v9559)
  t865 = extract<23:16>(v9559)
  t866 = extract<15:8>(v9559)
  t867 = extract<31:0>(v9640)
  t868 = extract<63:56>(v9355)
  t869 = extract<55:48>(v9355)
  t870 = extract<47:40>(v9355)
  t871 = extract<39:32>(v9355)
  t872 = extract<31:24>(v9355)
  t873 = extract<23:16>(v9355)
  t874 = extract<15:8>(v9355)
  t875 = extract<31:0>(v9763)
  t876 = extract<63:56>(v8661)
  t877 = extract<55:48>(v8661)
  t878 = extract<47:40>(v8661)
  t879 = extract<39:32>(v8661)
  t880 = extract<31:24>(v8661)
  t881 = extract<23:16>(v8661)
  t882 = extract<15:8>(v8661)
  t883 = (v9817 - v9824)
  t884 = (extract<31:0>(v9856) & extract<31:0>(v9744))
  t885 = extract<63:56>(v9859)
  t886 = extract<55:48>(v9859)
  t887 = extract<47:40>(v9859)
  t888 = extract<39:32>(v9859)
  t889 = extract<31:24>(v9858)
  t890 = extract<23:16>(v9858)
  t891 = extract<15:8>(v9858)
  t892 = extract<31:0>(v9898)
  t893 = extract<31:0>(v9959)
  t894 = extract<31:0>(v10026)
  t895 = extract<31:0>(v10180)
  t896 = extract<63:56>(v10212)
  t897 = extract<55:48>(v10212)
  t898 = extract<47:40>(v10212)
  t899 = extract<39:32>(v10212)
  t900 = extract<31:24>(v10212)
  t901 = extract<23:16>(v10212)
  t902 = extract<15:8>(v10212)
  t903 = (v10243 - v10250)
  t904 = extract<31:0>(v10303)
  t905 = (((v10159 == 1) ? 0x1 : 0x0) & 0x1)
  t906 = zext<?>(v10331)
  t907 = (extract<31:0>(v10286) & v10332)
  t908 = extract<63:56>(v10336)
  t909 = extract<55:48>(v10336)
  t910 = extract<47:40>(v10336)
  t911 = extract<39:32>(v10336)
  t912 = extract<31:24>(v10335)
  t913 = extract<23:16>(v10335)
  t914 = extract<15:8>(v10335)
  t915 = extract<63:56>(v10365)
  t916 = extract<55:48>(v10365)
  t917 = extract<47:40>(v10365)
  t918 = extract<39:32>(v10365)
  t919 = extract<31:24>(v10365)
  t920 = extract<23:16>(v10365)
  t921 = extract<15:8>(v10365)
  t922 = extract<63:56>(v10491)
  t923 = extract<55:48>(v10491)
  t924 = extract<47:40>(v10491)
  t925 = extract<39:32>(v10491)
  t926 = extract<31:24>(v10491)
  t927 = extract<23:16>(v10491)
  t928 = extract<15:8>(v10491)
  t929 = extract<63:56>(v10616)
  t930 = extract<55:48>(v10616)
  t931 = extract<47:40>(v10616)
  t932 = extract<39:32>(v10616)
  t933 = extract<31:24>(v10616)
  t934 = extract<23:16>(v10616)
  t935 = extract<15:8>(v10616)
  t936 = extract<63:56>(v11526)
  t937 = extract<55:48>(v11526)
  t938 = extract<47:40>(v11526)
  t939 = extract<39:32>(v11526)
  t940 = extract<31:24>(v11526)
  t941 = extract<23:16>(v11526)
  t942 = extract<15:8>(v11526)
  t943 = extract<63:56>(v11797)
  t944 = extract<55:48>(v11797)
  t945 = extract<47:40>(v11797)
  t946 = extract<39:32>(v11797)
  t947 = extract<31:24>(v11797)
  t948 = extract<23:16>(v11797)
  t949 = extract<15:8>(v11797)
  t950 = extract<63:56>(v11886)
  t951 = extract<55:48>(v11886)
  t952 = extract<47:40>(v11886)
  t953 = extract<39:32>(v11886)
  t954 = extract<31:24>(v11886)
  t955 = extract<23:16>(v11886)
  t956 = extract<15:8>(v11886)
  t957 = extract<63:56>(v11911)
  t958 = extract<55:48>(v11911)
  t959 = extract<47:40>(v11911)
  t960 = extract<39:32>(v11911)
  t961 = extract<31:24>(v11911)
  t962 = extract<23:16>(v11911)
  t963 = extract<15:8>(v11911)
  t964 = extract<63:56>(v11985)
  t965 = extract<55:48>(v11985)
  t966 = extract<47:40>(v11985)
  t967 = extract<39:32>(v11985)
  t968 = extract<31:24>(v11985)
  t969 = extract<23:16>(v11985)
  t970 = extract<15:8>(v11985)
  t971 = (0x1 | v10335)
  t972 = extract<63:56>(v12138)
  t973 = extract<55:48>(v12138)
  t974 = extract<47:40>(v12138)
  t975 = extract<39:32>(v12138)
  t976 = extract<31:24>(v12138)
  t977 = extract<23:16>(v12138)
  t978 = extract<15:8>(v12138)
  t979 = extract<63:56>(v12159)
  t980 = extract<55:48>(v12159)
  t981 = extract<47:40>(v12159)
  t982 = extract<39:32>(v12159)
  t983 = extract<31:24>(v12159)
  t984 = extract<23:16>(v12159)
  t985 = extract<15:8>(v12159)
  t986 = extract<31:0>(v12427)
  t987 = extract<31:0>(v12448)
  t988 = extract<63:56>(v12479)
  t989 = extract<55:48>(v12479)
  t990 = extract<47:40>(v12479)
  t991 = extract<39:32>(v12479)
  t992 = extract<31:24>(v12479)
  t993 = extract<23:16>(v12479)
  t994 = extract<15:8>(v12479)
  t995 = extract<63:56>(v11692)
  t996 = extract<55:48>(v11692)
  t997 = extract<47:40>(v11692)
  t998 = extract<39:32>(v11692)
  t999 = extract<31:24>(v11692)
  t1000 = extract<23:16>(v11692)
  t1001 = extract<15:8>(v11692)
  t1002 = extract<63:56>(v12503)
  t1003 = extract<55:48>(v12503)
  t1004 = extract<47:40>(v12503)
  t1005 = extract<39:32>(v12503)
  t1006 = extract<31:24>(v12503)
  t1007 = extract<23:16>(v12503)
  t1008 = extract<15:8>(v12503)
  t1009 = extract<63:56>(v12516)
  t1010 = extract<55:48>(v12516)
  t1011 = extract<47:40>(v12516)
  t1012 = extract<39:32>(v12516)
  t1013 = extract<31:24>(v12516)
  t1014 = extract<23:16>(v12516)
  t1015 = extract<15:8>(v12516)
  t1016 = extract<63:56>(v12529)
  t1017 = extract<55:48>(v12529)
  t1018 = extract<47:40>(v12529)
  t1019 = extract<39:32>(v12529)
  t1020 = extract<31:24>(v12529)
  t1021 = extract<23:16>(v12529)
  t1022 = extract<15:8>(v12529)
  t1023 = extract<63:56>(v12542)
  t1024 = extract<55:48>(v12542)
  t1025 = extract<47:40>(v12542)
  t1026 = extract<39:32>(v12542)
  t1027 = extract<31:24>(v12542)
  t1028 = extract<23:16>(v12542)
  t1029 = extract<15:8>(v12542)
  t1030 = extract<63:56>(v12555)
  t1031 = extract<55:48>(v12555)
  t1032 = extract<47:40>(v12555)
  t1033 = extract<39:32>(v12555)
  t1034 = extract<31:24>(v12555)
  t1035 = extract<23:16>(v12555)
  t1036 = extract<15:8>(v12555)
  t1037 = extract<63:56>(v12239)
  t1038 = extract<55:48>(v12239)
  t1039 = extract<47:40>(v12239)
  t1040 = extract<39:32>(v12239)
  t1041 = extract<31:24>(v12239)
  t1042 = extract<23:16>(v12239)
  t1043 = extract<15:8>(v12239)
  t1044 = extract<63:56>(v12304)
  t1045 = extract<55:48>(v12304)
  t1046 = extract<47:40>(v12304)
  t1047 = extract<39:32>(v12304)
  t1048 = extract<31:24>(v12304)
  t1049 = extract<23:16>(v12304)
  t1050 = extract<15:8>(v12304)
  t1051 = extract<63:56>(v12329)
  t1052 = extract<55:48>(v12329)
  t1053 = extract<47:40>(v12329)
  t1054 = extract<39:32>(v12329)
  t1055 = extract<31:24>(v12329)
  t1056 = extract<23:16>(v12329)
  t1057 = extract<15:8>(v12329)
  t1058 = extract<63:56>(v12353)
  t1059 = extract<55:48>(v12353)
  t1060 = extract<47:40>(v12353)
  t1061 = extract<39:32>(v12353)
  t1062 = extract<31:24>(v12353)
  t1063 = extract<23:16>(v12353)
  t1064 = extract<15:8>(v12353)
  t1065 = extract<63:56>(v12414)
  t1066 = extract<55:48>(v12414)
  t1067 = extract<47:40>(v12414)
  t1068 = extract<39:32>(v12414)
  t1069 = extract<31:24>(v12414)
  t1070 = extract<23:16>(v12414)
  t1071 = extract<15:8>(v12414)
  t1072 = extract<63:56>(v12766)
  t1073 = extract<55:48>(v12766)
  t1074 = extract<47:40>(v12766)
  t1075 = extract<39:32>(v12766)
  t1076 = extract<31:24>(v12766)
  t1077 = extract<23:16>(v12766)
  t1078 = extract<15:8>(v12766)
  t1079 = extract<63:56>(v12821)
  t1080 = extract<55:48>(v12821)
  t1081 = extract<47:40>(v12821)
  t1082 = extract<39:32>(v12821)
  t1083 = extract<31:24>(v12821)
  t1084 = extract<23:16>(v12821)
  t1085 = extract<15:8>(v12821)
  t1086 = concat(v12558, v12559, v12560, v12561, v12562, v12563, v12564, v12565, v12545, v12546, v12547, v12548, v12549, v12550, v12551, v12552)
  t1087 = extract<63:56>(v13062)
  t1088 = extract<55:48>(v13062)
  t1089 = extract<47:40>(v13062)
  t1090 = extract<39:32>(v13062)
  t1091 = extract<31:24>(v13062)
  t1092 = extract<23:16>(v13062)
  t1093 = extract<15:8>(v13062)
  t1094 = extract<63:56>(v13037)
  t1095 = extract<55:48>(v13037)
  t1096 = extract<47:40>(v13037)
  t1097 = extract<39:32>(v13037)
  t1098 = extract<31:24>(v13037)
  t1099 = extract<23:16>(v13037)
  t1100 = extract<15:8>(v13037)
  t1101 = extract<63:56>(v13045)
  t1102 = extract<55:48>(v13045)
  t1103 = extract<47:40>(v13045)
  t1104 = extract<39:32>(v13045)
  t1105 = extract<31:24>(v13045)
  t1106 = extract<23:16>(v13045)
  t1107 = extract<15:8>(v13045)
  t1108 = extract<63:56>(v13078)
  t1109 = extract<55:48>(v13078)
  t1110 = extract<47:40>(v13078)
  t1111 = extract<39:32>(v13078)
  t1112 = extract<31:24>(v13078)
  t1113 = extract<23:16>(v13078)
  t1114 = extract<15:8>(v13078)
  t1115 = extract<63:56>(v13076)
  t1116 = extract<55:48>(v13076)
  t1117 = extract<47:40>(v13076)
  t1118 = extract<39:32>(v13076)
  t1119 = extract<31:24>(v13076)
  t1120 = extract<23:16>(v13076)
  t1121 = extract<15:8>(v13076)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14170502d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409ee11d: mov rbp, rsp
    rbp = v2783;

    // 0x1409ee127: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1409ee12c: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1409ee134: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x1409ee171: mov rdi, rcx
    rdi = v2867;

    // 0x1409ee1ac: mov rax, rcx
    rax = v2931;

    // 0x1409ee1bd: mov rcx, rbx
    rcx = v2946;

    // 0x1409ee1d7: or rax, rdi
    rax = v2869;

    // 0x1409ee1e1: add rdx, rsi
    rdx = v2998;

    // 0x1409ee1e4: mov rsi, rbx
    rsi = v2946;

    // 0x1409ee1e7: sub rsi, r10
    rsi = t1;

    // 0x1409ee1ee: mov r14, rax
    r14 = v2987;

    // 0x1409ee1f5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409ee200: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409ee20c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1409ee218: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1409ee227: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1409ee236: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1409ee245: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x1409ee24d: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1409ee259: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1409ee283: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1409ee292: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1409ee2df: mov rax, r10
    rax = v2805;

    // 0x1409ee2e2: lea edx, [r10 + 8]
    rdx = t2;

    // 0x1409ee2eb: and edx, ecx
    rdx = t3;

    // 0x1409ee2ed: mov r15, r10
    r15 = v2805;

    // 0x1409ee2f0: shr r15, 0x18
    r15 = t4;

    // 0x1409ee2f9: setb sil
    rsi = t5;

    // 0x1409ee2fd: lea edi, [rsi + r15]
    rdi = t6;

    // 0x1409ee301: mov r8, rdi
    r8 = v3308;

    // 0x1409ee304: shl r8, 0x18
    r8 = t7;

    // 0x1409ee308: or rdx, r8
    rdx = t8;

    // 0x1409ee30b: mov rcx, r10
    rcx = v2805;

    // 0x1409ee315: shr rcx, 0x30
    rcx = t9;

    // 0x1409ee326: sete r8b
    r8 = t10;

    // 0x1409ee32a: and r8d, esi
    r8 = t11;

    // 0x1409ee32d: add r8d, ecx
    r8 = t12;

    // 0x1409ee330: shl r8, 0x30
    r8 = t13;

    // 0x1409ee33e: and rdx, rcx
    rdx = t14;

    // 0x1409ee341: or rdx, r8
    rdx = t15;

    // 0x1409ee344: mov rsi, rbx
    rsi = v2946;

    // 0x1409ee347: sub rsi, rdx
    rsi = t16;

    // 0x1409ee363: mov r14, r13
    r14 = v2807;

    // 0x1409ee397: mov r8, rdi
    r8 = v3508;

    // 0x1409ee3aa: shr r9d, 0x1f
    r9 = t17;

    // 0x1409ee3ae: imul r13, r9
    r13 = t18;

    // 0x1409ee3b5: add r12, r13
    r12 = t19;

    // 0x1409ee3b8: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2899;

    // 0x1409ee3bf: imul rsi, rcx
    rsi = v3478;

    // 0x1409ee3c3: sub r12, rsi
    r12 = t20;

    // 0x1409ee3d0: add rdx, r12
    rdx = t21;

    // 0x1409ee3d3: mov r10, qword ptr [rbp - 0x60]
    r10 = v2867;

    // 0x1409ee3db: add rdx, rsi
    rdx = v3566;

    // 0x1409ee40c: lea r12d, [rax + 0x10]
    r12 = t22;

    // 0x1409ee415: and r12d, eax
    r12 = t23;

    // 0x1409ee41e: setb sil
    rsi = t24;

    // 0x1409ee422: lea eax, [rsi + r15]
    rax = t25;

    // 0x1409ee426: mov r13, rax
    r13 = v3696;

    // 0x1409ee429: shl r13, 0x18
    r13 = t26;

    // 0x1409ee42d: or r12, r13
    r12 = t27;

    // 0x1409ee438: sete r13b
    r13 = t28;

    // 0x1409ee43c: and r13d, esi
    r13 = t29;

    // 0x1409ee43f: add r13d, dword ptr [rbp - 0x10]
    r13 = t30;

    // 0x1409ee443: shl r13, 0x30
    r13 = t31;

    // 0x1409ee451: and r12, rax
    r12 = t32;

    // 0x1409ee454: sub r12, rbx
    r12 = t33;

    // 0x1409ee457: add r12, r13
    r12 = t34;

    // 0x1409ee467: mov rsi, rdi
    rsi = v3508;

    // 0x1409ee47a: imul r13, r9
    r13 = t35;

    // 0x1409ee481: add rax, r13
    rax = t36;

    // 0x1409ee484: imul r12, rcx
    r12 = v3771;

    // 0x1409ee488: sub rax, r12
    rax = t37;

    // 0x1409ee495: add rsi, rax
    rsi = t38;

    // 0x1409ee49c: add rsi, r12
    rsi = v3828;

    // 0x1409ee4bd: imul r12, r9
    r12 = t39;

    // 0x1409ee4c1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2950;

    // 0x1409ee4c8: sub rax, r12
    rax = t40;

    // 0x1409ee4cb: mov r13, qword ptr [rbp - 0x18]
    r13 = v2807;

    // 0x1409ee4d2: add rcx, r12
    rcx = t41;

    // 0x1409ee4d5: mov r12, qword ptr [rbp - 0x68]
    r12 = v2837;

    // 0x1409ee4d9: or r12, r8
    r12 = v3923;

    // 0x1409ee4dc: imul rax, r12
    rax = v3897;

    // 0x1409ee4e0: add rcx, rax
    rcx = t42;

    // 0x1409ee508: imul rcx, r9
    rcx = t43;

    // 0x1409ee50c: mov rdx, r9
    rdx = v3537;

    // 0x1409ee50f: sub rax, rcx
    rax = t44;

    // 0x1409ee512: imul rax, r12
    rax = v3990;

    // 0x1409ee519: add r10, rcx
    r10 = t45;

    // 0x1409ee51c: add r10, rax
    r10 = t46;

    // 0x1409ee52d: mov r10, r11
    r10 = v2809;

    // 0x1409ee550: mov rcx, rdi
    rcx = v3508;

    // 0x1409ee563: imul r9, rdx
    r9 = t47;

    // 0x1409ee56e: add rax, r9
    rax = t48;

    // 0x1409ee571: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2899;

    // 0x1409ee578: imul r11, r13
    r11 = v4058;

    // 0x1409ee57c: sub rax, r11
    rax = t49;

    // 0x1409ee589: add rcx, rax
    rcx = t50;

    // 0x1409ee5a3: mov r11, qword ptr [rbp - 0x60]
    r11 = v2867;

    // 0x1409ee5ab: add r9, rcx
    r9 = v4175;

    // 0x1409ee5b5: sub rax, rcx
    rax = v4167;

    // 0x1409ee5c5: mov rax, qword ptr [rbp - 0xd0]
    rax = v2805;

    // 0x1409ee5cc: lea r9d, [rax + 0x18]
    r9 = t51;

    // 0x1409ee5d5: and r9d, eax
    r9 = t52;

    // 0x1409ee5d8: lea rax, [rsi + rbp]
    rax = t53;

    // 0x1409ee5dc: add rax, -0x150
    rax = t54;

    // 0x1409ee5e9: neg rsi
    rsi = t55;

    // 0x1409ee5ec: mov r12, r8
    r12 = v3619;

    // 0x1409ee604: setb al
    rax = t56;

    // 0x1409ee607: add r15d, eax
    r15 = t57;

    // 0x1409ee60a: mov rcx, r15
    rcx = v4303;

    // 0x1409ee60d: shl rcx, 0x18
    rcx = t58;

    // 0x1409ee611: or r9, rcx
    r9 = t59;

    // 0x1409ee61d: sete cl
    rcx = t60;

    // 0x1409ee620: and ecx, eax
    rcx = t61;

    // 0x1409ee622: add ecx, dword ptr [rbp - 0x10]
    rcx = t62;

    // 0x1409ee62f: and r9, rax
    r9 = t63;

    // 0x1409ee632: shl rcx, 0x30
    rcx = t64;

    // 0x1409ee636: or r9, rcx
    r9 = t65;

    // 0x1409ee639: mov r15, r9
    r15 = v4376;

    // 0x1409ee64d: mov r8, qword ptr [rbp - 0x40]
    r8 = v3121;

    // 0x1409ee651: mov rcx, r8
    rcx = v4405;

    // 0x1409ee654: sub rcx, rbx
    rcx = t66;

    // 0x1409ee657: add rcx, rax
    rcx = t67;

    // 0x1409ee664: add r9, rcx
    r9 = t68;

    // 0x1409ee684: imul rcx, rdx
    rcx = t69;

    // 0x1409ee68b: add rax, rcx
    rax = t70;

    // 0x1409ee68e: imul r9, r13
    r9 = v4427;

    // 0x1409ee692: sub rax, r9
    rax = t71;

    // 0x1409ee69f: add rcx, rax
    rcx = t72;

    // 0x1409ee6b2: sub rax, r9
    rax = t73;

    // 0x1409ee6b5: lea rdi, [r9 + rbx]
    rdi = t74;

    // 0x1409ee6bd: add rdi, rcx
    rdi = v4529;

    // 0x1409ee6c4: sub rax, rcx
    rax = v4521;

    // 0x1409ee6d1: add rcx, rax
    rcx = t75;

    // 0x1409ee6d4: mov rdi, rcx
    rdi = v4564;

    // 0x1409ee6f1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3080;

    // 0x1409ee716: sub rcx, r9
    rcx = v4620;

    // 0x1409ee731: add r9, qword ptr [rbp - 0xe8]
    r9 = v3236;

    // 0x1409ee738: add r9, rax
    r9 = v4661;

    // 0x1409ee74f: add rax, r8
    rax = t76;

    // 0x1409ee752: mov r8, rbx
    r8 = v2946;

    // 0x1409ee755: sub rbx, rax
    rbx = t77;

    // 0x1409ee762: add rcx, rbx
    rcx = t78;

    // 0x1409ee765: sub r8, r15
    r8 = t79;

    // 0x1409ee768: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2987;

    // 0x1409ee778: add rcx, rax
    rcx = v4701;

    // 0x1409ee7c3: mov r8, qword ptr [rbp - 0x20]
    r8 = v3134;

    // 0x1409ee7c7: mov r11, r8
    r11 = v4861;

    // 0x1409ee7ca: xor r11, r9
    r11 = t80;

    // 0x1409ee7cd: imul r11, r9
    r11 = t81;

    // 0x1409ee7d1: mov rdx, r11
    rdx = v4872;

    // 0x1409ee7d4: shr rdx, 0x3c
    rdx = t82;

    // 0x1409ee7df: mov rdi, r11
    rdi = v4872;

    // 0x1409ee7e4: shr rdi, cl
    rdi = t83;

    // 0x1409ee7e7: mov ecx, edx
    rcx = t84;

    // 0x1409ee7e9: shr rdi, cl
    rdi = t85;

    // 0x1409ee7ec: xor rdi, r11
    rdi = t86;

    // 0x1409ee7f9: mov rdx, r8
    rdx = v4861;

    // 0x1409ee7fc: xor rdx, rbx
    rdx = t87;

    // 0x1409ee7ff: imul rdx, rbx
    rdx = t88;

    // 0x1409ee803: mov r15, rdx
    r15 = v4941;

    // 0x1409ee806: shr r15, 0x3c
    r15 = t89;

    // 0x1409ee80a: mov r11, rdx
    r11 = v4941;

    // 0x1409ee80f: shr r11, cl
    r11 = t90;

    // 0x1409ee812: mov ecx, r15d
    rcx = t91;

    // 0x1409ee815: shr r11, cl
    r11 = t92;

    // 0x1409ee818: imul rdi, r9
    rdi = t93;

    // 0x1409ee81c: xor r11, rdx
    r11 = t94;

    // 0x1409ee81f: imul r11, rbx
    r11 = t95;

    // 0x1409ee823: xor r11, rdi
    r11 = t96;

    // 0x1409ee830: mov rdx, r8
    rdx = v4861;

    // 0x1409ee833: xor rdx, r15
    rdx = t97;

    // 0x1409ee836: imul rdx, r15
    rdx = t98;

    // 0x1409ee83a: mov rbx, rdx
    rbx = v5008;

    // 0x1409ee83d: shr rbx, 0x3c
    rbx = t99;

    // 0x1409ee841: mov r9, rdx
    r9 = v5008;

    // 0x1409ee846: shr r9, cl
    r9 = t100;

    // 0x1409ee849: mov ecx, ebx
    rcx = t101;

    // 0x1409ee84b: shr r9, cl
    r9 = t102;

    // 0x1409ee858: add r14, r11
    r14 = t103;

    // 0x1409ee85b: xor r9, rdx
    r9 = t104;

    // 0x1409ee85e: imul r9, r15
    r9 = t105;

    // 0x1409ee862: xor r9, rdi
    r9 = t106;

    // 0x1409ee86f: mov rdx, r8
    rdx = v4861;

    // 0x1409ee872: xor rdx, r11
    rdx = t107;

    // 0x1409ee875: imul rdx, r11
    rdx = t108;

    // 0x1409ee879: mov rbx, rdx
    rbx = v5081;

    // 0x1409ee87c: shr rbx, 0x3c
    rbx = t109;

    // 0x1409ee880: mov r15, rdx
    r15 = v5081;

    // 0x1409ee885: shr r15, cl
    r15 = t110;

    // 0x1409ee888: mov ecx, ebx
    rcx = t111;

    // 0x1409ee88a: shr r15, cl
    r15 = t112;

    // 0x1409ee897: xor rcx, r9
    rcx = t113;

    // 0x1409ee89a: xor r15, rdx
    r15 = t114;

    // 0x1409ee89d: imul r15, r11
    r15 = t115;

    // 0x1409ee8a1: xor r15, rdi
    r15 = t116;

    // 0x1409ee8ae: xor rdx, r15
    rdx = t117;

    // 0x1409ee8b4: or rdx, rcx
    rdx = t118;

    // 0x1409ee8b7: sete r11b
    r11 = t119;

    // 0x1409ee8c5: mov rbx, r8
    rbx = v4861;

    // 0x1409ee8c8: xor rbx, r9
    rbx = t120;

    // 0x1409ee8cb: imul rbx, r9
    rbx = t121;

    // 0x1409ee8cf: mov rdx, rbx
    rdx = v5178;

    // 0x1409ee8d2: shr rdx, 0x3c
    rdx = t122;

    // 0x1409ee8d6: mov r15, rbx
    r15 = v5178;

    // 0x1409ee8db: shr r15, cl
    r15 = t123;

    // 0x1409ee8de: mov ecx, edx
    rcx = t124;

    // 0x1409ee8e0: shr r15, cl
    r15 = t125;

    // 0x1409ee8e3: mov rax, qword ptr [rbp - 0x38]
    rax = v3623;

    // 0x1409ee8e7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3650;

    // 0x1409ee8f3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4237;

    // 0x1409ee8fe: xor r15, rbx
    r15 = t126;

    // 0x1409ee901: imul r15, r9
    r15 = t127;

    // 0x1409ee905: xor r15, rdi
    r15 = t128;

    // 0x1409ee918: sete r12b
    r12 = t129;

    // 0x1409ee91c: and r12d, r11d
    r12 = t130;

    // 0x1409ee929: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3093;

    // 0x1409ee930: mov rdi, r15
    rdi = v5289;

    // 0x1409ee933: xor rdi, rsi
    rdi = v5287;

    // 0x1409ee93a: mov rax, rdi
    rax = v5300;

    // 0x1409ee94a: mov r8, rdi
    r8 = v5300;

    // 0x1409ee957: imul r12, r14
    r12 = t131;

    // 0x1409ee965: mov rbx, r15
    rbx = v5289;

    // 0x1409ee968: mov r9, r15
    r9 = v5289;

    // 0x1409ee96b: xor rbx, r11
    rbx = v5354;

    // 0x1409ee972: mov rax, rbx
    rax = v5367;

    // 0x1409ee979: mov r14, rbx
    r14 = v5367;

    // 0x1409ee9a7: mov r15, r13
    r15 = v4126;

    // 0x1409ee9bb: sub rdi, r12
    rdi = t132;

    // 0x1409ee9be: add rdi, 0x169f8
    rdi = t133;

    // 0x1409ee9c5: imul rdi, rcx
    rdi = v5478;

    // 0x1409ee9eb: mov r11, r9
    r11 = v5358;

    // 0x1409ee9ee: mov r10, r9
    r10 = v5358;

    // 0x1409ee9f1: xor r11, r14
    r11 = v5513;

    // 0x1409ee9f8: mov rax, r11
    rax = v5526;

    // 0x1409ee9ff: mov rbx, r11
    rbx = v5526;

    // 0x1409eea16: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3936;

    // 0x1409eea4d: mov r11, r10
    r11 = v5517;

    // 0x1409eea50: xor r11, rax
    r11 = v5630;

    // 0x1409eea57: mov rsi, r11
    rsi = v5641;

    // 0x1409eea5e: mov rbx, r11
    rbx = v5641;

    // 0x1409eea68: shr rbx, cl
    rbx = v5658;

    // 0x1409eea75: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4018;

    // 0x1409eea9c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4183;

    // 0x1409eeaa3: mov r9, qword ptr [rbp - 0x90]
    r9 = v4270;

    // 0x1409eeac9: xor r10, r11
    r10 = v5774;

    // 0x1409eead0: mov rsi, r10
    rsi = v5783;

    // 0x1409eead7: mov r9, r10
    r9 = v5783;

    // 0x1409eeae4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4376;

    // 0x1409eeae8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4739;

    // 0x1409eeaf0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4535;

    // 0x1409eeaf4: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4673;

    // 0x1409eeafb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4777;

    // 0x1409eeb14: add rdi, r12
    rdi = t134;

    // 0x1409eeb17: mov rcx, r9
    rcx = v5859;

    // 0x1409eeb1a: sub rcx, rdi
    rcx = t135;

    // 0x1409eeb27: add r15, rcx
    r15 = t136;

    // 0x1409eeb39: add r15, rdi
    r15 = v5877;

    // 0x1409eeb46: mov r11, qword ptr [rbp - 0x30]
    r11 = v5216;

    // 0x1409eeb4a: mov r8, r11
    r8 = v5939;

    // 0x1409eeb4d: xor r8, rdi
    r8 = v5937;

    // 0x1409eeb54: mov rsi, r8
    rsi = v5950;

    // 0x1409eeb5b: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4039;

    // 0x1409eeb6b: mov rax, r8
    rax = v5950;

    // 0x1409eeb78: xor rax, r8
    rax = v5950;

    // 0x1409eeb85: mov r10, r11
    r10 = v5939;

    // 0x1409eeb88: mov r14, r11
    r14 = v5939;

    // 0x1409eeb8b: xor r10, r9
    r10 = v6009;

    // 0x1409eeb92: mov rsi, r10
    rsi = v6022;

    // 0x1409eeb99: mov r8, r10
    r8 = v6022;

    // 0x1409eebaa: xor r8, r10
    r8 = v6022;

    // 0x1409eebbe: xor r11, r10
    r11 = v6077;

    // 0x1409eebc5: mov rsi, r11
    rsi = v6086;

    // 0x1409eebcc: mov rdi, r11
    rdi = v6086;

    // 0x1409eebe6: xor rdi, r11
    rdi = v6086;

    // 0x1409eebfa: mov r10, r14
    r10 = v6013;

    // 0x1409eebfd: xor r10, r8
    r10 = v6146;

    // 0x1409eec04: mov rsi, r10
    rsi = v6157;

    // 0x1409eec0b: mov r11, r10
    r11 = v6157;

    // 0x1409eec28: xor r11, r10
    r11 = v6157;

    // 0x1409eec3f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2867;

    // 0x1409eec45: mov r8, r12
    r8 = v5963;

    // 0x1409eec55: sub rbx, r15
    rbx = t137;

    // 0x1409eec76: or ecx, dword ptr [rbp - 0x48]
    rcx = t17;

    // 0x1409eec79: lea rdi, [r15 + rbx]
    rdi = v5929;

    // 0x1409eec87: sub r11, rdi
    r11 = t138;

    // 0x1409eec97: add rdi, r11
    rdi = v6307;

    // 0x1409eeca4: mov r12, qword ptr [rbp - 0x20]
    r12 = v3134;

    // 0x1409eeca8: mov r13, r12
    r13 = v6351;

    // 0x1409eecab: xor r13, rax
    r13 = t139;

    // 0x1409eecae: imul r13, rax
    r13 = t140;

    // 0x1409eecb2: mov rsi, r13
    rsi = v6362;

    // 0x1409eecb5: shr rsi, 0x3c
    rsi = t141;

    // 0x1409eecc2: mov r9, r13
    r9 = v6362;

    // 0x1409eecc7: shr r9, cl
    r9 = t142;

    // 0x1409eecca: mov ecx, esi
    rcx = t143;

    // 0x1409eeccc: shr r9, cl
    r9 = t144;

    // 0x1409eecd9: sub r8, rdi
    r8 = t145;

    // 0x1409eece6: mov rsi, r12
    rsi = v6351;

    // 0x1409eece9: xor rsi, r14
    rsi = t146;

    // 0x1409eecec: imul rsi, r14
    rsi = t147;

    // 0x1409eecf0: mov r10, rsi
    r10 = v6434;

    // 0x1409eecf3: shr r10, 0x3c
    r10 = t148;

    // 0x1409eecf7: mov rdi, rsi
    rdi = v6434;

    // 0x1409eecfc: shr rdi, cl
    rdi = t149;

    // 0x1409eecff: mov ecx, r10d
    rcx = t150;

    // 0x1409eed02: shr rdi, cl
    rdi = t151;

    // 0x1409eed05: xor r9, r13
    r9 = t152;

    // 0x1409eed08: imul r9, rax
    r9 = t153;

    // 0x1409eed0c: xor rdi, rsi
    rdi = t154;

    // 0x1409eed0f: imul rdi, r14
    rdi = t155;

    // 0x1409eed13: xor rdi, r9
    rdi = t156;

    // 0x1409eed20: mov r14, r12
    r14 = v6351;

    // 0x1409eed23: xor r14, r10
    r14 = t157;

    // 0x1409eed26: imul r14, r10
    r14 = t158;

    // 0x1409eed2a: mov rsi, r14
    rsi = v6508;

    // 0x1409eed2d: shr rsi, 0x3c
    rsi = t159;

    // 0x1409eed31: mov r12, r14
    r12 = v6508;

    // 0x1409eed36: shr r12, cl
    r12 = t160;

    // 0x1409eed39: mov ecx, esi
    rcx = t161;

    // 0x1409eed3b: shr r12, cl
    r12 = t162;

    // 0x1409eed48: xor rcx, rdi
    rcx = t163;

    // 0x1409eed4b: xor r12, r14
    r12 = t164;

    // 0x1409eed4e: imul r12, r10
    r12 = t165;

    // 0x1409eed52: xor r12, r9
    r12 = t166;

    // 0x1409eed5f: xor rsi, r12
    rsi = t167;

    // 0x1409eed62: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4039;

    // 0x1409eed69: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4264;

    // 0x1409eed7f: or rsi, rcx
    rsi = t168;

    // 0x1409eed8f: sete r10b
    r10 = t169;

    // 0x1409eed9d: mov rax, qword ptr [rbp - 0x20]
    rax = v3134;

    // 0x1409eeda1: mov r14, rax
    r14 = v6623;

    // 0x1409eeda4: xor r14, rdi
    r14 = t170;

    // 0x1409eeda7: imul r14, rdi
    r14 = t171;

    // 0x1409eedab: mov rsi, r14
    rsi = v6634;

    // 0x1409eedae: shr rsi, 0x3c
    rsi = t172;

    // 0x1409eedb2: mov r12, r14
    r12 = v6634;

    // 0x1409eedb7: shr r12, cl
    r12 = t173;

    // 0x1409eedba: mov ecx, esi
    rcx = t174;

    // 0x1409eedbc: shr r12, cl
    r12 = t175;

    // 0x1409eedc9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4758;

    // 0x1409eedd4: xor r12, r14
    r12 = t176;

    // 0x1409eedd7: imul r12, rdi
    r12 = t177;

    // 0x1409eedde: xor r12, r9
    r12 = t178;

    // 0x1409eedf0: sete sil
    rsi = t179;

    // 0x1409eedf4: mov r13, rsi
    r13 = v6733;

    // 0x1409eee01: xor rax, r14
    rax = t180;

    // 0x1409eee04: imul rax, r14
    rax = t181;

    // 0x1409eee08: mov rsi, rax
    rsi = v6746;

    // 0x1409eee0b: shr rsi, 0x3c
    rsi = t182;

    // 0x1409eee0f: mov rdi, rax
    rdi = v6746;

    // 0x1409eee14: shr rdi, cl
    rdi = t183;

    // 0x1409eee17: mov ecx, esi
    rcx = t184;

    // 0x1409eee19: shr rdi, cl
    rdi = t185;

    // 0x1409eee23: xor rdi, rax
    rdi = t186;

    // 0x1409eee26: imul rdi, r14
    rdi = t187;

    // 0x1409eee2a: xor rdi, r9
    rdi = t188;

    // 0x1409eee2d: mov rcx, rdi
    rcx = v6800;

    // 0x1409eee30: sub rcx, r15
    rcx = t189;

    // 0x1409eee33: sub rcx, rbx
    rcx = v6809;

    // 0x1409eee36: sub rcx, r11
    rcx = v6817;

    // 0x1409eee39: sub rcx, r8
    rcx = v6825;

    // 0x1409eee46: add rdx, rcx
    rdx = t190;

    // 0x1409eee49: add r15, qword ptr [rbp - 0xf0]
    r15 = t191;

    // 0x1409eee50: add r15, rbx
    r15 = v6851;

    // 0x1409eee53: add r15, r11
    r15 = v6859;

    // 0x1409eee56: add r15, r8
    r15 = v6867;

    // 0x1409eee63: add rax, r15
    rax = t192;

    // 0x1409eee6a: add rax, rdx
    rax = v6885;

    // 0x1409eee6d: mov r10, rax
    r10 = v6897;

    // 0x1409eee77: mov rax, qword ptr [rbp - 0x48]
    rax = v3988;

    // 0x1409eee7b: xor al, 1
    rax = t193;

    // 0x1409eee7d: movzx r8d, al
    r8 = t194;

    // 0x1409eee81: and r8d, dword ptr [rbp - 0x80]
    r8 = t195;

    // 0x1409eee8f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3121;

    // 0x1409eee93: imul rax, rdx
    rax = t196;

    // 0x1409eee97: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3054;

    // 0x1409eee9e: sub rdx, rcx
    rdx = t197;

    // 0x1409eeea1: mov r14, qword ptr [rbp - 0x68]
    r14 = v2837;

    // 0x1409eeea5: or r8d, r14d
    r8 = t198;

    // 0x1409eeea8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6256;

    // 0x1409eeeaf: mov r9, qword ptr [rbp - 0x10]
    r9 = v6589;

    // 0x1409eeeb3: or rsi, r9
    rsi = v6976;

    // 0x1409eeeba: sub rax, rcx
    rax = t199;

    // 0x1409eeebd: lea rdx, [rsi + rcx]
    rdx = v6947;

    // 0x1409eeec1: sub rax, rsi
    rax = v6989;

    // 0x1409eeec4: mov rsi, r13
    rsi = v6782;

    // 0x1409eeecf: add rax, rdx
    rax = v6997;

    // 0x1409eeed2: mov r13, qword ptr [rbp - 0x100]
    r13 = v2673;

    // 0x1409eeee1: mov rax, qword ptr [rbp - 0x110]
    rax = v3067;

    // 0x1409eeee8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5750;

    // 0x1409eeeec: sub rax, rcx
    rax = v7056;

    // 0x1409eeefa: mov r10, rsi
    r10 = v7007;

    // 0x1409eeefd: or r10, r9
    r10 = v6976;

    // 0x1409eef00: or r14, rdx
    r14 = v6957;

    // 0x1409eef03: mov r9, r10
    r9 = v7090;

    // 0x1409eef0a: or r9, r14
    r9 = v7097;

    // 0x1409eef0d: mov rsi, r14
    rsi = v7097;

    // 0x1409eef14: mov r14, qword ptr [rbp - 0x88]
    r14 = v6319;

    // 0x1409eef1b: or r9, r14
    r9 = v7117;

    // 0x1409eef1e: imul r9, rax
    r9 = v7060;

    // 0x1409eef22: add r9, rcx
    r9 = v7146;

    // 0x1409eef2c: and r9d, r8d
    r9 = t200;

    // 0x1409eef2f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3134;

    // 0x1409eef33: mov rax, qword ptr [rbp - 0xd0]
    rax = v2805;

    // 0x1409eef3a: sub rax, rcx
    rax = t201;

    // 0x1409eef3d: or r9, r10
    r9 = v7172;

    // 0x1409eef40: imul r9, rax
    r9 = t202;

    // 0x1409eef44: add r9, rcx
    r9 = t203;

    // 0x1409eef55: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3093;

    // 0x1409eef60: mov rax, qword ptr [rbp - 0xd8]
    rax = v3216;

    // 0x1409eef6a: mov r15, qword ptr [rbp - 0x118]
    r15 = v2931;

    // 0x1409eef71: or rdx, r15
    rdx = v7239;

    // 0x1409eef74: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5907;

    // 0x1409eef78: or rdx, rbx
    rdx = v7248;

    // 0x1409eef8d: sub r10, rdx
    r10 = v7257;

    // 0x1409eef90: mov r11, r10
    r11 = v7265;

    // 0x1409eef99: mov rax, qword ptr [rbp - 0x30]
    rax = v5216;

    // 0x1409eef9d: add rax, r11
    rax = v7275;

    // 0x1409eefa0: mov r12, qword ptr [rbp - 0x28]
    r12 = v6256;

    // 0x1409eefa8: mov rcx, r14
    rcx = v7137;

    // 0x1409eefab: mov r9, r14
    r9 = v7137;

    // 0x1409eefae: or r9, qword ptr [rbp - 0x10]
    r9 = v6589;

    // 0x1409eefb2: sub r10, rax
    r10 = v7283;

    // 0x1409eefb9: add r8, r11
    r8 = v7275;

    // 0x1409eefbc: add rdx, qword ptr [rbp - 0xe8]
    rdx = v3236;

    // 0x1409eefc3: sub r8, rax
    r8 = v7330;

    // 0x1409eefc6: add rdx, rax
    rdx = v7303;

    // 0x1409eefc9: sub r8, r10
    r8 = v7346;

    // 0x1409eefcc: add rdx, r10
    rdx = v7326;

    // 0x1409eefcf: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6782;

    // 0x1409eefd7: add rdx, r8
    rdx = v7380;

    // 0x1409eefe1: mov r8, qword ptr [rbp - 0x128]
    r8 = v3106;

    // 0x1409eefe8: mov r9, qword ptr [rbp - 0x120]
    r9 = v3186;

    // 0x1409eefef: sub r8, r9
    r8 = t204;

    // 0x1409eeff2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5450;

    // 0x1409eeff6: or rdx, r12
    rdx = v7415;

    // 0x1409eeff9: or rdx, rbx
    rdx = v7417;

    // 0x1409eeffc: mov r14, rbx
    r14 = v7248;

    // 0x1409eefff: mov r11, qword ptr [rbp - 0x40]
    r11 = v7090;

    // 0x1409ef003: or rdx, r11
    rdx = v7424;

    // 0x1409ef006: or rdx, rcx
    rdx = v7435;

    // 0x1409ef009: mov rbx, rcx
    rbx = v7307;

    // 0x1409ef00c: imul rdx, r8
    rdx = v7407;

    // 0x1409ef010: add rdx, r9
    rdx = t205;

    // 0x1409ef01a: mov r10, qword ptr [rbp - 0x130]
    r10 = v3160;

    // 0x1409ef032: mov r9, qword ptr [rbp - 0x138]
    r9 = v3147;

    // 0x1409ef04c: mov rax, qword ptr [rbp - 0x48]
    rax = v7068;

    // 0x1409ef053: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4039;

    // 0x1409ef05a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2867;

    // 0x1409ef06e: or r8, rax
    r8 = v7543;

    // 0x1409ef071: or r8, rcx
    r8 = v7527;

    // 0x1409ef086: mov rax, qword ptr [rbp - 0x98]
    rax = v5617;

    // 0x1409ef08f: mov r10, rsi
    r10 = v7378;

    // 0x1409ef092: or r8, rsi
    r8 = v7378;

    // 0x1409ef095: or rax, r8
    rax = v7593;

    // 0x1409ef098: or rax, rbx
    rax = v7449;

    // 0x1409ef0a2: add rdx, r9
    rdx = v7614;

    // 0x1409ef0a5: add rax, qword ptr [rbp - 0x58]
    rax = v4821;

    // 0x1409ef0bb: mov rax, qword ptr [rbp - 0x20]
    rax = v3134;

    // 0x1409ef0bf: mov r8, qword ptr [rbp - 0x140]
    r8 = v3173;

    // 0x1409ef0c6: sub r8, rax
    r8 = t206;

    // 0x1409ef0c9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7097;

    // 0x1409ef0cd: or rdx, rbx
    rdx = v7681;

    // 0x1409ef0d0: imul rdx, r8
    rdx = v7673;

    // 0x1409ef0d4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5750;

    // 0x1409ef0d8: sub rcx, rax
    rcx = t207;

    // 0x1409ef0db: add rax, rdx
    rax = t208;

    // 0x1409ef0de: sub rcx, rdx
    rcx = t209;

    // 0x1409ef0e5: add rcx, rax
    rcx = v7704;

    // 0x1409ef10e: sub rdx, rax
    rdx = v7757;

    // 0x1409ef115: sub rdi, rax
    rdi = v6800;

    // 0x1409ef118: sub rdi, rdx
    rdi = v7771;

    // 0x1409ef125: add rsi, rdi
    rsi = t210;

    // 0x1409ef128: add rax, qword ptr [rbp - 0xf0]
    rax = v3041;

    // 0x1409ef12f: add rax, rdx
    rax = v7797;

    // 0x1409ef143: add rdx, rsi
    rdx = v7815;

    // 0x1409ef14d: or r14, qword ptr [rbp - 0x38]
    r14 = v5450;

    // 0x1409ef15b: imul rax, r14
    rax = v7853;

    // 0x1409ef169: imul r14, rcx
    r14 = v7859;

    // 0x1409ef17e: sub r14, rdx
    r14 = v7861;

    // 0x1409ef192: sub r14, rsi
    r14 = v7879;

    // 0x1409ef1a7: sub r14, rdi
    r14 = v7901;

    // 0x1409ef1c2: add rax, rdx
    rax = v7945;

    // 0x1409ef1c5: add rax, rsi
    rax = v7953;

    // 0x1409ef1c8: add rax, rdi
    rax = v7961;

    // 0x1409ef1cb: add rax, r8
    rax = v7969;

    // 0x1409ef1ce: add rax, qword ptr [rbp - 0xa8]
    rax = t211;

    // 0x1409ef1df: add rcx, rax
    rcx = t212;

    // 0x1409ef1e2: mov r12, r13
    r12 = v7032;

    // 0x1409ef1ec: pop rbp
    rbp = v2057;

    // 0x1422f56a5: mov rbp, rsp
    rbp = v8018;

    // 0x1422f56af: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1422f56b7: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1422f56c3: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v7384;

    // 0x1422f56e0: mov r10, rax
    r10 = v8070;

    // 0x1422f56e3: mov r14, qword ptr [r12 + 0x198]
    r14 = v7827;

    // 0x1422f570a: mov r8, rdx
    r8 = v8104;

    // 0x1422f5728: mov rdx, rax
    rdx = v8123;

    // 0x1422f573b: imul rsi, r8
    rsi = v8143;

    // 0x1422f575d: add rsi, qword ptr [r12 + 0x88]
    rsi = t213;

    // 0x1422f576d: mov rsi, rdx
    rsi = v8198;

    // 0x1422f5777: mov rdx, qword ptr [r12]
    rdx = v6905;

    // 0x1422f5782: mov rdi, qword ptr [r12 + 8]
    rdi = v7024;

    // 0x1422f5787: mov rdx, qword ptr [r12 + 0x30]
    rdx = v7150;

    // 0x1422f5799: mov rdx, qword ptr [r12 + 0x50]
    rdx = v7202;

    // 0x1422f57c3: mov r13, qword ptr [r12 + 0xe8]
    r13 = v2051;

    // 0x1422f57cb: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1422f57da: mov rdx, qword ptr [r12 + 0x100]
    rdx = v7455;

    // 0x1422f57e9: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1422f57f8: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1422f5807: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1422f5816: mov rdx, qword ptr [r12 + 0x170]
    rdx = v7724;

    // 0x1422f5840: mov rcx, rax
    rcx = v8123;

    // 0x1422f5853: mov r9, r8
    r9 = v8106;

    // 0x1422f5856: imul rdx, r8
    rdx = v8409;

    // 0x1422f5871: mov rcx, rax
    rcx = v8123;

    // 0x1422f5884: imul rdx, r8
    rdx = v8471;

    // 0x1422f589c: mov rcx, rdi
    rcx = v8228;

    // 0x1422f589f: and rcx, rsi
    rcx = t214;

    // 0x1422f58a2: add rcx, rcx
    rcx = t215;

    // 0x1422f58a5: lea rdx, [rdi + rsi]
    rdx = t216;

    // 0x1422f58a9: mov r11, rdi
    r11 = v8228;

    // 0x1422f58b0: mov rdi, rdx
    rdi = v8529;

    // 0x1422f58b3: sub rdx, rcx
    rdx = t217;

    // 0x1422f58c0: and rdi, rcx
    rdi = t218;

    // 0x1422f58c3: mov r8, r11
    r8 = v8531;

    // 0x1422f58c6: shr r8, 0x24
    r8 = t219;

    // 0x1422f58ca: shr r11, 0x23
    r11 = t220;

    // 0x1422f58ce: and r11d, 0x2959d7c
    r11 = t221;

    // 0x1422f58d5: and rdx, rcx
    rdx = t222;

    // 0x1422f58de: seta r15b
    r15 = t223;

    // 0x1422f58e2: or r15d, r11d
    r15 = t224;

    // 0x1422f58e8: adc r8d, 0
    r8 = t225;

    // 0x1422f58ec: sub r8d, r15d
    r8 = t226;

    // 0x1422f58ef: add r8d, 0x94acebe
    r8 = t227;

    // 0x1422f58f6: shl r8, 0x24
    r8 = t228;

    // 0x1422f58fa: or r8, rdx
    r8 = t229;

    // 0x1422f590a: mov rdx, rax
    rdx = v8123;

    // 0x1422f591d: imul rsi, r9
    rsi = v8689;

    // 0x1422f5936: mov rdx, r13
    rdx = v8295;

    // 0x1422f5939: and rdx, rcx
    rdx = t230;

    // 0x1422f5946: add rsi, r13
    rsi = t231;

    // 0x1422f5949: and rsi, rcx
    rsi = t232;

    // 0x1422f594c: shr r13, 0x24
    r13 = t233;

    // 0x1422f5953: adc r13d, -1
    r13 = t234;

    // 0x1422f5957: shl r13, 0x24
    r13 = t235;

    // 0x1422f595b: or r13, rsi
    r13 = t236;

    // 0x1422f5985: mov rdi, rdx
    rdi = v8856;

    // 0x1422f599c: mov rdx, rbx
    rdx = v8040;

    // 0x1422f59b9: imul rsi, rdi
    rsi = v8902;

    // 0x1422f5a2a: imul rcx, r9
    rcx = v9031;

    // 0x1422f5a7d: imul rsi, rdi
    rsi = v9095;

    // 0x1422f5aa1: add r15, rdx
    r15 = v9177;

    // 0x1422f5acf: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8323;

    // 0x1422f5ad6: mov rcx, rsi
    rcx = v9229;

    // 0x1422f5ad9: imul rcx, rdx
    rcx = t237;

    // 0x1422f5add: add rcx, qword ptr [rbp - 0x80]
    rcx = t238;

    // 0x1422f5ae1: add rax, rcx
    rax = t239;

    // 0x1422f5af1: add rdx, rcx
    rdx = t240;

    // 0x1422f5af4: imul rax, rdi
    rax = v9245;

    // 0x1422f5af8: sub rdx, rax
    rdx = t241;

    // 0x1422f5b05: add rdi, rdx
    rdi = t242;

    // 0x1422f5b12: imul rcx, rsi
    rcx = t243;

    // 0x1422f5b1d: add rax, rcx
    rax = t244;

    // 0x1422f5b24: mov r13, r11
    r13 = v8964;

    // 0x1422f5b2b: add rdi, rax
    rdi = v9309;

    // 0x1422f5b3f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8228;

    // 0x1422f5b43: mov rdi, rbx
    rdi = v9355;

    // 0x1422f5b46: xor rdi, rsi
    rdi = t245;

    // 0x1422f5b49: imul rdi, rsi
    rdi = t246;

    // 0x1422f5b4d: mov rdx, rdi
    rdx = v9366;

    // 0x1422f5b50: shr rdx, 0x3c
    rdx = t247;

    // 0x1422f5b5b: mov r10, rdi
    r10 = v9366;

    // 0x1422f5b60: shr r10, cl
    r10 = t248;

    // 0x1422f5b63: mov ecx, edx
    rcx = t249;

    // 0x1422f5b65: shr r10, cl
    r10 = t250;

    // 0x1422f5b68: xor r10, rdi
    r10 = t251;

    // 0x1422f5b75: mov r15, rbx
    r15 = v9355;

    // 0x1422f5b78: xor r15, rcx
    r15 = t252;

    // 0x1422f5b7b: imul r15, rcx
    r15 = t253;

    // 0x1422f5b7f: mov rdx, r15
    rdx = v9435;

    // 0x1422f5b82: shr rdx, 0x3c
    rdx = t254;

    // 0x1422f5b86: mov r11, r15
    r11 = v9435;

    // 0x1422f5b8b: shr r11, cl
    r11 = t255;

    // 0x1422f5b8e: mov ecx, edx
    rcx = t256;

    // 0x1422f5b90: shr r11, cl
    r11 = t257;

    // 0x1422f5b93: imul r10, rsi
    r10 = t258;

    // 0x1422f5ba1: mov rdi, rbx
    rdi = v9355;

    // 0x1422f5ba4: xor rdi, rsi
    rdi = t259;

    // 0x1422f5ba7: imul rdi, rsi
    rdi = t260;

    // 0x1422f5bab: mov r9, rdi
    r9 = v9484;

    // 0x1422f5bae: shr r9, 0x3c
    r9 = t261;

    // 0x1422f5bb2: mov rdx, rdi
    rdx = v9484;

    // 0x1422f5bb7: shr rdx, cl
    rdx = t262;

    // 0x1422f5bba: mov ecx, r9d
    rcx = t263;

    // 0x1422f5bbd: shr rdx, cl
    rdx = t264;

    // 0x1422f5bc0: xor r11, r15
    r11 = t265;

    // 0x1422f5bcd: imul r11, rcx
    r11 = t266;

    // 0x1422f5bd1: xor rdx, rdi
    rdx = t267;

    // 0x1422f5bd4: imul rdx, rsi
    rdx = t268;

    // 0x1422f5bd8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8993;

    // 0x1422f5be4: xor r10, r11
    r10 = t269;

    // 0x1422f5bf8: add r13, r10
    r13 = t270;

    // 0x1422f5bfb: xor rdx, r11
    rdx = t271;

    // 0x1422f5c0a: xor r15, rdx
    r15 = t272;

    // 0x1422f5c0d: setne cl
    rcx = t273;

    // 0x1422f5c21: mov r9, rbx
    r9 = v9355;

    // 0x1422f5c24: xor r9, rdi
    r9 = t274;

    // 0x1422f5c27: imul r9, rdi
    r9 = t275;

    // 0x1422f5c2b: mov rdx, r9
    rdx = v9634;

    // 0x1422f5c2e: shr rdx, 0x3c
    rdx = t276;

    // 0x1422f5c32: mov r10, r9
    r10 = v9634;

    // 0x1422f5c37: shr r10, cl
    r10 = t277;

    // 0x1422f5c3a: mov ecx, edx
    rcx = t278;

    // 0x1422f5c3c: shr r10, cl
    r10 = t279;

    // 0x1422f5c49: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8431;

    // 0x1422f5c51: xor r10, r9
    r10 = t280;

    // 0x1422f5c54: imul r10, rdi
    r10 = t281;

    // 0x1422f5c58: xor r10, r11
    r10 = t282;

    // 0x1422f5c67: xor rcx, r10
    rcx = t283;

    // 0x1422f5c6a: setne dil
    rdi = t284;

    // 0x1422f5c77: or rcx, r15
    rcx = t285;

    // 0x1422f5c7a: sete dil
    rdi = t286;

    // 0x1422f5c88: mov r10, rbx
    r10 = v9355;

    // 0x1422f5c8b: xor r10, r9
    r10 = t287;

    // 0x1422f5c8e: imul r10, r9
    r10 = t288;

    // 0x1422f5c92: mov rdx, r10
    rdx = v9757;

    // 0x1422f5c95: shr rdx, 0x3c
    rdx = t289;

    // 0x1422f5c99: mov rbx, r10
    rbx = v9757;

    // 0x1422f5c9e: shr rbx, cl
    rbx = t290;

    // 0x1422f5ca1: mov ecx, edx
    rcx = t291;

    // 0x1422f5ca3: shr rbx, cl
    rbx = t292;

    // 0x1422f5cb0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8491;

    // 0x1422f5cb8: xor rbx, r10
    rbx = t293;

    // 0x1422f5cbb: imul rbx, r9
    rbx = t294;

    // 0x1422f5cbf: xor rbx, r11
    rbx = t295;

    // 0x1422f5cd1: setne cl
    rcx = t296;

    // 0x1422f5ce0: sete al
    rax = t297;

    // 0x1422f5ce3: and eax, edi
    rax = t298;

    // 0x1422f5ce5: mov rbx, rax
    rbx = v9859;

    // 0x1422f5cf6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8230;

    // 0x1422f5cfa: mov r9, rsi
    r9 = v9881;

    // 0x1422f5cfd: xor r9, rdi
    r9 = t299;

    // 0x1422f5d00: imul r9, rdi
    r9 = t300;

    // 0x1422f5d04: mov rdx, r9
    rdx = v9892;

    // 0x1422f5d07: shr rdx, 0x3c
    rdx = t301;

    // 0x1422f5d10: mov r8, r9
    r8 = v9892;

    // 0x1422f5d15: shr r8, cl
    r8 = t302;

    // 0x1422f5d18: mov ecx, edx
    rcx = t303;

    // 0x1422f5d1a: shr r8, cl
    r8 = t304;

    // 0x1422f5d1d: xor r8, r9
    r8 = t305;

    // 0x1422f5d2a: mov r11, rsi
    r11 = v9881;

    // 0x1422f5d2d: xor r11, r10
    r11 = t306;

    // 0x1422f5d30: imul r11, r10
    r11 = t307;

    // 0x1422f5d34: mov rdx, r11
    rdx = v9953;

    // 0x1422f5d37: shr rdx, 0x3c
    rdx = t308;

    // 0x1422f5d3b: mov r9, r11
    r9 = v9953;

    // 0x1422f5d40: shr r9, cl
    r9 = t309;

    // 0x1422f5d43: mov ecx, edx
    rcx = t310;

    // 0x1422f5d45: shr r9, cl
    r9 = t311;

    // 0x1422f5d48: imul r8, rdi
    r8 = t312;

    // 0x1422f5d4c: xor r9, r11
    r9 = t313;

    // 0x1422f5d4f: imul r9, r10
    r9 = t314;

    // 0x1422f5d53: xor r9, r8
    r9 = t315;

    // 0x1422f5d60: mov r10, rsi
    r10 = v9881;

    // 0x1422f5d63: xor r10, rdi
    r10 = t316;

    // 0x1422f5d66: imul r10, rdi
    r10 = t317;

    // 0x1422f5d6a: mov rdx, r10
    rdx = v10020;

    // 0x1422f5d6d: shr rdx, 0x3c
    rdx = t318;

    // 0x1422f5d71: mov r11, r10
    r11 = v10020;

    // 0x1422f5d76: shr r11, cl
    r11 = t319;

    // 0x1422f5d79: mov ecx, edx
    rcx = t320;

    // 0x1422f5d7b: shr r11, cl
    r11 = t321;

    // 0x1422f5d88: xor rcx, r9
    rcx = t322;

    // 0x1422f5d8b: xor r11, r10
    r11 = t323;

    // 0x1422f5d8e: imul r11, rdi
    r11 = t324;

    // 0x1422f5d92: xor r11, r8
    r11 = t325;

    // 0x1422f5d9f: xor rdx, r11
    rdx = t326;

    // 0x1422f5da2: imul r13, rbx
    r13 = t327;

    // 0x1422f5db6: mov r14, qword ptr [rbp - 0x50]
    r14 = v8417;

    // 0x1422f5dcb: sub r9, r13
    r9 = t328;

    // 0x1422f5dce: imul r9, rdi
    r9 = v10142;

    // 0x1422f5dd2: or rdx, rcx
    rdx = t329;

    // 0x1422f5dd5: sete r10b
    r10 = t330;

    // 0x1422f5de3: mov r11, rsi
    r11 = v9881;

    // 0x1422f5de6: xor r11, rdi
    r11 = t331;

    // 0x1422f5de9: imul r11, rdi
    r11 = t332;

    // 0x1422f5ded: mov rdx, r11
    rdx = v10174;

    // 0x1422f5df0: shr rdx, 0x3c
    rdx = t333;

    // 0x1422f5df4: mov rbx, r11
    rbx = v10174;

    // 0x1422f5df9: shr rbx, cl
    rbx = t334;

    // 0x1422f5dfc: mov ecx, edx
    rcx = t335;

    // 0x1422f5dfe: shr rbx, cl
    rbx = t336;

    // 0x1422f5e0b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8731;

    // 0x1422f5e0f: mov r15, qword ptr [rbp - 0x38]
    r15 = v8807;

    // 0x1422f5e17: xor rbx, r11
    rbx = t337;

    // 0x1422f5e1a: imul rbx, rdi
    rbx = t338;

    // 0x1422f5e1e: and r10b, r14b
    r10 = t339;

    // 0x1422f5e21: xor rbx, r8
    rbx = t340;

    // 0x1422f5e33: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8914;

    // 0x1422f5e37: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9544;

    // 0x1422f5e43: sete dl
    rdx = t341;

    // 0x1422f5e46: mov r11, rdx
    r11 = v10284;

    // 0x1422f5e53: xor rsi, rdi
    rsi = t342;

    // 0x1422f5e56: imul rsi, rdi
    rsi = t343;

    // 0x1422f5e5a: mov rdx, rsi
    rdx = v10297;

    // 0x1422f5e5d: shr rdx, 0x3c
    rdx = t344;

    // 0x1422f5e61: mov rbx, rsi
    rbx = v10297;

    // 0x1422f5e66: shr rbx, cl
    rbx = t345;

    // 0x1422f5e69: mov ecx, edx
    rcx = t346;

    // 0x1422f5e6b: shr rbx, cl
    rbx = t347;

    // 0x1422f5e6e: movzx eax, r10b
    rax = t348;

    // 0x1422f5e72: and r11d, eax
    r11 = t349;

    // 0x1422f5e79: xor rbx, rsi
    rbx = t350;

    // 0x1422f5e7c: imul rbx, rdi
    rbx = t351;

    // 0x1422f5e80: xor rbx, r8
    rbx = t352;

    // 0x1422f5e8a: add r9, r13
    r9 = t353;

    // 0x1422f5e8d: mov rax, rbx
    rax = v10365;

    // 0x1422f5e90: sub rax, r9
    rax = t354;

    // 0x1422f5ea4: add rbx, rax
    rbx = t355;

    // 0x1422f5eb1: mov r8, qword ptr [rbp - 0x28]
    r8 = v8243;

    // 0x1422f5eb5: mov r10, r8
    r10 = v10424;

    // 0x1422f5ebf: mov rdx, r10
    rdx = v10435;

    // 0x1422f5ec6: mov r13, qword ptr [rbp - 0x68]
    r13 = v8076;

    // 0x1422f5ed1: mov rdi, r10
    rdi = v10435;

    // 0x1422f5ede: imul rbx, r11
    rbx = t356;

    // 0x1422f5ee2: add rbx, r9
    rbx = t357;

    // 0x1422f5ef6: mov r9, r8
    r9 = v10424;

    // 0x1422f5f00: mov rdx, r9
    rdx = v10521;

    // 0x1422f5f07: mov r10, r9
    r10 = v10521;

    // 0x1422f5f1e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8858;

    // 0x1422f5f32: sub rdx, rbx
    rdx = t358;

    // 0x1422f5f35: mov r12, rbx
    r12 = v10491;

    // 0x1422f5f46: imul rdx, rcx
    rdx = v10578;

    // 0x1422f5f4a: mov r15, rdx
    r15 = v10612;

    // 0x1422f5f7b: mov r10, r8
    r10 = v10424;

    // 0x1422f5f85: mov rdx, r10
    rdx = v10674;

    // 0x1422f5f8c: mov r11, r10
    r11 = v10674;

    // 0x1422f5fc9: mov r10, r8
    r10 = v10424;

    // 0x1422f5fd3: mov rdx, r10
    rdx = v10762;

    // 0x1422f5fda: mov r11, r10
    r11 = v10762;

    // 0x1422f6020: mov rcx, r8
    rcx = v10424;

    // 0x1422f602a: mov rdx, rcx
    rdx = v10876;

    // 0x1422f6031: mov r10, rcx
    r10 = v10876;

    // 0x1422f6034: mov rsi, rcx
    rsi = v10876;

    // 0x1422f604b: sub r10, r12
    r10 = t359;

    // 0x1422f604e: sub r10, r15
    r10 = t360;

    // 0x1422f6051: mov r12, r15
    r12 = v10616;

    // 0x1422f6062: mov r14, qword ptr [rbp - 0x30]
    r14 = v10271;

    // 0x1422f6066: mov r15, r14
    r15 = v10960;

    // 0x1422f6069: xor r15, rax
    r15 = v10958;

    // 0x1422f6070: mov rdx, r15
    rdx = v10971;

    // 0x1422f6077: mov r8, r13
    r8 = v10448;

    // 0x1422f6081: mov rdi, r15
    rdi = v10971;

    // 0x1422f6098: add r11, r10
    r11 = t361;

    // 0x1422f60a5: mov r13, r14
    r13 = v10960;

    // 0x1422f60a8: xor r13, r10
    r13 = v11033;

    // 0x1422f60af: mov rdx, r13
    rdx = v11044;

    // 0x1422f60b6: mov rbx, r13
    rbx = v11044;

    // 0x1422f60ed: mov r10, qword ptr [rbp - 0x48]
    r10 = v8964;

    // 0x1422f60f4: lea r15, [r12 + r11]
    r15 = v10945;

    // 0x1422f60f8: add r15, qword ptr [rbp - 0x10]
    r15 = t362;

    // 0x1422f6106: sub r13, r15
    r13 = t363;

    // 0x1422f613c: mov r8, r14
    r8 = v10960;

    // 0x1422f613f: mov rbx, r14
    rbx = v10960;

    // 0x1422f6142: xor rbx, r9
    rbx = v11206;

    // 0x1422f6149: mov rdx, rbx
    rdx = v11219;

    // 0x1422f6150: mov r14, rbx
    r14 = v11219;

    // 0x1422f6186: mov r14, r8
    r14 = v11208;

    // 0x1422f6189: xor r14, r9
    r14 = v11286;

    // 0x1422f6190: mov rdx, r14
    rdx = v11297;

    // 0x1422f6197: mov rbx, r14
    rbx = v11297;

    // 0x1422f61d5: xor r8, r10
    r8 = v11383;

    // 0x1422f61dc: mov rsi, r8
    rsi = v11392;

    // 0x1422f61e3: mov rdx, r8
    rdx = v11392;

    // 0x1422f61fa: sub rdx, qword ptr [rbp - 0x10]
    rdx = t364;

    // 0x1422f61fe: sub rdx, qword ptr [rbp - 0x70]
    rdx = t365;

    // 0x1422f6202: sub rdx, r11
    rdx = v11451;

    // 0x1422f6205: sub rdx, r13
    rdx = v11459;

    // 0x1422f6212: add rax, rdx
    rax = t366;

    // 0x1422f6215: add r15, qword ptr [rbp - 0xb0]
    r15 = t367;

    // 0x1422f621c: add r15, r13
    r15 = v11485;

    // 0x1422f6229: add rcx, r15
    rcx = t368;

    // 0x1422f6237: mov r11, rdx
    r11 = v11513;

    // 0x1422f623a: add rcx, rax
    rcx = v11503;

    // 0x1422f6259: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8040;

    // 0x1422f6280: mov r9, qword ptr [rbp - 0x58]
    r9 = v8228;

    // 0x1422f6284: sub rsi, r9
    rsi = t369;

    // 0x1422f6287: add rsi, rcx
    rsi = t370;

    // 0x1422f6294: add rcx, rsi
    rcx = t371;

    // 0x1422f6297: mov r15, qword ptr [rbp - 0x18]
    r15 = v11103;

    // 0x1422f629b: mov r8, r15
    r8 = v11602;

    // 0x1422f629e: mov rbx, qword ptr [rbp - 0x98]
    rbx = v10599;

    // 0x1422f62a5: or r8, rbx
    r8 = v11606;

    // 0x1422f62a8: imul r8, rcx
    r8 = v11594;

    // 0x1422f62ac: mov rsi, qword ptr [rbp - 0x128]
    rsi = v8256;

    // 0x1422f62b3: add rdi, rsi
    rdi = t372;

    // 0x1422f62b6: mov rcx, r9
    rcx = v11574;

    // 0x1422f62b9: sub rsi, r9
    rsi = t373;

    // 0x1422f62bc: sub rsi, r8
    rsi = t374;

    // 0x1422f62bf: mov r10, qword ptr [rbp - 0x28]
    r10 = v11156;

    // 0x1422f62c7: add rsi, r8
    rsi = v11615;

    // 0x1422f62ca: add rcx, rsi
    rcx = t375;

    // 0x1422f62cd: neg rsi
    rsi = t376;

    // 0x1422f62d8: add rsi, rcx
    rsi = v11661;

    // 0x1422f62e8: mov r9, qword ptr [rbp - 0x20]
    r9 = v9859;

    // 0x1422f62ec: imul rcx, r9
    rcx = t377;

    // 0x1422f62f0: sub rdi, rcx
    rdi = t378;

    // 0x1422f62fd: add rdx, rdi
    rdx = t379;

    // 0x1422f6300: add rcx, rax
    rcx = t380;

    // 0x1422f630d: add rax, rcx
    rax = t381;

    // 0x1422f6310: mov r13, qword ptr [rbp - 0x60]
    r13 = v10122;

    // 0x1422f6314: or r13, rbx
    r13 = v11752;

    // 0x1422f6317: or r13, r10
    r13 = v11754;

    // 0x1422f631a: mov r10, qword ptr [rbp - 0x40]
    r10 = v10336;

    // 0x1422f631e: or r13, r10
    r13 = t382;

    // 0x1422f6321: mov r8, r13
    r8 = v11770;

    // 0x1422f6324: or r8, r15
    r8 = v11777;

    // 0x1422f6327: or r8, r11
    r8 = v11779;

    // 0x1422f632a: imul rdx, r8
    rdx = t383;

    // 0x1422f632e: add rax, rdx
    rax = t384;

    // 0x1422f633f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8042;

    // 0x1422f6354: imul rdx, r9
    rdx = t385;

    // 0x1422f6358: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8179;

    // 0x1422f635c: sub rdi, rdx
    rdi = t386;

    // 0x1422f6369: add rax, rdi
    rax = t387;

    // 0x1422f637a: add rdx, rdi
    rdx = t388;

    // 0x1422f6387: add rcx, rdx
    rcx = t389;

    // 0x1422f638a: imul rax, r8
    rax = t390;

    // 0x1422f638e: add rcx, rax
    rcx = t391;

    // 0x1422f6395: mov rax, qword ptr [rbp - 0x88]
    rax = v9045;

    // 0x1422f639c: imul rax, r8
    rax = t392;

    // 0x1422f63a0: add rax, qword ptr [rbp - 0x100]
    rax = t393;

    // 0x1422f63b8: mov r9, qword ptr [rbp - 0x68]
    r9 = v8076;

    // 0x1422f63bf: mov rax, qword ptr [rbp - 0x130]
    rax = v8282;

    // 0x1422f63d3: mov r11, qword ptr [rbp - 0x138]
    r11 = v8269;

    // 0x1422f63f7: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9189;

    // 0x1422f63fe: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v9334;

    // 0x1422f640d: mov rax, qword ptr [rbp - 0x50]
    rax = v8417;

    // 0x1422f6411: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8858;

    // 0x1422f641b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8964;

    // 0x1422f6421: mov rbx, rax
    rbx = v12018;

    // 0x1422f644f: or eax, r10d
    rax = t394;

    // 0x1422f6452: or eax, ecx
    rax = t394;

    // 0x1422f6454: or eax, r14d
    rax = t394;

    // 0x1422f645b: mul rdx
    rax = t395;
    rdx = t396;

    // 0x1422f645e: add rdx, r11
    rdx = v12108;

    // 0x1422f6461: add rax, rdi
    rax = t397;

    // 0x1422f6464: adc rdx, r15
    rdx = t398;

    // 0x1422f6471: add rcx, rax
    rcx = t399;

    // 0x1422f6482: adc rax, rdx
    rax = t400;

    // 0x1422f649f: add rax, qword ptr [rbp - 0x140]
    rax = v8198;

    // 0x1422f64b3: mov r10, qword ptr [rbp - 0x150]
    r10 = v8297;

    // 0x1422f64ba: sub r10, rdi
    r10 = t401;

    // 0x1422f64c7: add rbx, r10
    rbx = t402;

    // 0x1422f64d7: imul rbx, r8
    rbx = t403;

    // 0x1422f64db: add r11, rbx
    r11 = t404;

    // 0x1422f64f8: imul rbx, qword ptr [rbp - 0x20]
    rbx = t405;

    // 0x1422f64fd: mov r14, qword ptr [rbp - 0x158]
    r14 = v8310;

    // 0x1422f6504: sub r14, rbx
    r14 = t406;

    // 0x1422f6511: add rdi, r14
    rdi = t407;

    // 0x1422f651e: add r14, rbx
    r14 = t408;

    // 0x1422f6521: imul rdi, r8
    rdi = t409;

    // 0x1422f6525: add r14, rdi
    r14 = t410;

    // 0x1422f6535: imul r12, qword ptr [rbp - 0xa8]
    r12 = t411;

    // 0x1422f653d: imul r12, r8
    r12 = t412;

    // 0x1422f6541: add r12, qword ptr [rbp - 0x118]
    r12 = t413;

    // 0x1422f6552: imul rdi, r8
    rdi = t414;

    // 0x1422f6560: add rcx, rdi
    rcx = t415;

    // 0x1422f6563: imul rcx, qword ptr [rbp - 0x160]
    rcx = t416;

    // 0x1422f656b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9717;

    // 0x1422f6572: or rdx, qword ptr [rbp - 0x110]
    rdx = t417;

    // 0x1422f6579: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9841;

    // 0x1422f6580: or rdi, rdx
    rdi = t418;

    // 0x1422f6583: or rdi, qword ptr [rbp - 0x18]
    rdi = v12368;

    // 0x1422f6587: or rdi, r13
    rdi = t419;

    // 0x1422f658a: mov r15, qword ptr [rbp - 0x70]
    r15 = v11524;

    // 0x1422f658e: or rdi, r15
    rdi = v12382;

    // 0x1422f659b: imul r8, rdi
    r8 = t420;

    // 0x1422f65a9: add rdi, r8
    rdi = t421;

    // 0x1422f65ac: imul rdi, qword ptr [rbp - 0x168]
    rdi = t422;

    // 0x1422f65b4: mov r9, qword ptr [rbp - 0xc0]
    r9 = v10727;

    // 0x1422f65c2: mov r8b, byte ptr [rbp - 3]
    r8 = t423;

    // 0x1422f65c6: mov ebx, r8d
    rbx = t424;

    // 0x1422f65c9: or r8b, byte ptr [rbp - 4]
    r8 = t425;

    // 0x1422f65cd: mov dl, byte ptr [rbp - 5]
    rdx = t426;

    // 0x1422f65d0: or bl, dl
    rbx = t427;

    // 0x1422f65d2: and r8b, bl
    r8 = t423;

    // 0x1422f65d5: mov ebx, r8d
    rbx = t428;

    // 0x1422f65d8: mov r8, qword ptr [rbp - 0x170]
    r8 = v8362;

    // 0x1422f65df: mov r10, qword ptr [rbp - 0x30]
    r10 = v10271;

    // 0x1422f65e3: sub r8, r10
    r8 = v12458;

    // 0x1422f65ed: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8003;

    // 0x1422f65f4: mov r13, qword ptr [rbp - 0x10]
    r13 = v11526;

    // 0x1422f65ff: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11797;

    // 0x1422f6607: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11886;

    // 0x1422f6612: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11911;

    // 0x1422f6620: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12138;

    // 0x1422f662b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12159;

    // 0x1422f6660: mov r12, r9
    r12 = v12477;

    // 0x1422f6677: add rcx, r10
    rcx = v12460;

    // 0x1422f668b: add rax, qword ptr [rbp - 0x120]
    rax = t429;

    // 0x1422f66a0: mov r9, qword ptr [rbp - 0x20]
    r9 = v9859;

    // 0x1422f66a4: imul rax, r9
    rax = t430;

    // 0x1422f66a8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8215;

    // 0x1422f66af: add rax, rsi
    rax = t431;

    // 0x1422f66b2: sub rcx, rax
    rcx = t432;

    // 0x1422f66bf: add rdx, rcx
    rdx = t433;

    // 0x1422f66cc: add rcx, rax
    rcx = t434;

    // 0x1422f66cf: mov rax, qword ptr [rbp - 0x60]
    rax = v10122;

    // 0x1422f66d3: mov r8, qword ptr [rbp - 0x40]
    r8 = v10336;

    // 0x1422f66d7: or rax, r8
    rax = t435;

    // 0x1422f66da: imul rdx, rax
    rdx = t436;

    // 0x1422f66de: mov rdi, rax
    rdi = v12753;

    // 0x1422f66e1: add rcx, rdx
    rcx = t437;

    // 0x1422f66f6: add rax, qword ptr [rbp - 0xd8]
    rax = t438;

    // 0x1422f66fd: imul rax, r8
    rax = t439;

    // 0x1422f6701: mov rdx, rsi
    rdx = v12711;

    // 0x1422f6704: mov r10, qword ptr [rbp - 0x80]
    r10 = v8042;

    // 0x1422f6708: add rdx, r10
    rdx = t440;

    // 0x1422f6715: add rcx, rdx
    rcx = t441;

    // 0x1422f6718: add rcx, rax
    rcx = t442;

    // 0x1422f672d: imul rax, r9
    rax = t443;

    // 0x1422f673b: imul rdx, r9
    rdx = t444;

    // 0x1422f6749: add rcx, rdx
    rcx = t445;

    // 0x1422f674c: imul rcx, rdi
    rcx = t446;

    // 0x1422f6750: sub rdx, rcx
    rdx = t447;

    // 0x1422f675d: add rsi, rdx
    rsi = t448;

    // 0x1422f6760: imul rsi, qword ptr [rbp - 0x98]
    rsi = v12876;

    // 0x1422f6768: sub rdx, rsi
    rdx = t449;

    // 0x1422f6775: add rdi, rdx
    rdi = t450;

    // 0x1422f677d: mov r9, qword ptr [rbp - 0x28]
    r9 = v11156;

    // 0x1422f6781: or r9, r15
    r9 = v12389;

    // 0x1422f6784: sub rdx, rdi
    rdx = v12888;

    // 0x1422f6791: add r8, rdx
    r8 = t451;

    // 0x1422f6798: add rax, r10
    rax = t452;

    // 0x1422f679b: add rax, rcx
    rax = t453;

    // 0x1422f679e: add rax, rsi
    rax = t454;

    // 0x1422f67a1: add rax, rdi
    rax = v12957;

    // 0x1422f67a4: add rax, r8
    rax = v12965;

    // 0x1422f67b1: add rcx, rax
    rcx = t455;

    // 0x1422f67b4: add rcx, qword ptr [rbp - 0x10]
    rcx = t456;

    // 0x1422f67bf: pop rbp
    rbp = v8013;

    // 0x1403f87a7: mov rsp, r12
    rsp = v12634;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11692;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7150;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12503;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12516;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t457;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12188;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12239;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12304;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12329;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12353;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12414;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12667;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140214b6b: mov rsi, rdx
    rsi = v13082;

    // 0x140214b6e: mov rdi, rcx
    rdi = v13025;

    // 0x140214b9d: mov r14, rdx
    r14 = v13196;

    // 0x140214ba4: mov rcx, rdx
    rcx = v13196;

    // 0x140214bae: xor r14, rdx
    r14 = v13218;

    // 0x140214bb5: xor r14, rsi
    r14 = v13232;

    // 0x140214c33: xor rsi, rcx
    rsi = v13269;

    // 0x140214c36: xor rsi, rax
    rsi = v13271;

    // 0x140214c43: imul rax, r14
    rax = 0x0;

    // 0x140214c4e: sub r8, rax
    r8 = v13291;

    // 0x140214c51: mov rcx, rdi
    rcx = v13186;

    // 0x140214c54: mov rdx, rsi
    rdx = v13278;

    // 0x140214c5b: pop rbx
    rbx = v13076;

    // 0x140214c5c: pop rdi
    rdi = v13078;

    // 0x140214c5d: pop rsi
    rsi = v13045;

    // 0x140214c5e: pop r12
    r12 = v13035;

    // 0x140214c60: pop r14
    r14 = v13037;

    // 0x140214c62: pop r15
    r15 = v13062;
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t458;
    *(uint8_t*)0x7fff001fee4e = t459;
    *(uint8_t*)0x7fff001fee4d = t460;
    *(uint8_t*)0x7fff001fee4c = t461;
    *(uint8_t*)0x7fff001fee4b = t462;
    *(uint8_t*)0x7fff001fee4a = t463;
    *(uint8_t*)0x7fff001fee49 = t464;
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
    *(uint8_t*)0x7fff001fee77 = t465;
    *(uint8_t*)0x7fff001fee76 = t466;
    *(uint8_t*)0x7fff001fee75 = t467;
    *(uint8_t*)0x7fff001fee74 = t468;
    *(uint8_t*)0x7fff001fee73 = t469;
    *(uint8_t*)0x7fff001fee72 = t470;
    *(uint8_t*)0x7fff001fee71 = t471;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t472;
    *(uint8_t*)0x7fff001fee96 = t473;
    *(uint8_t*)0x7fff001fee95 = t474;
    *(uint8_t*)0x7fff001fee94 = t475;
    *(uint8_t*)0x7fff001fee93 = t476;
    *(uint8_t*)0x7fff001fee92 = t477;
    *(uint8_t*)0x7fff001fee91 = t478;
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
    *(uint8_t*)0x7fff001feecf = t479;
    *(uint8_t*)0x7fff001feece = t480;
    *(uint8_t*)0x7fff001feecd = t481;
    *(uint8_t*)0x7fff001feecc = t482;
    *(uint8_t*)0x7fff001feecb = t483;
    *(uint8_t*)0x7fff001feeca = t484;
    *(uint8_t*)0x7fff001feec9 = t485;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t493;
    *(uint8_t*)0x7fff001fef2e = t494;
    *(uint8_t*)0x7fff001fef2d = t495;
    *(uint8_t*)0x7fff001fef2c = t496;
    *(uint8_t*)0x7fff001fef2b = t497;
    *(uint8_t*)0x7fff001fef2a = t498;
    *(uint8_t*)0x7fff001fef29 = t499;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t500;
    *(uint8_t*)0x7fff001fef3e = t501;
    *(uint8_t*)0x7fff001fef3d = t502;
    *(uint8_t*)0x7fff001fef3c = t503;
    *(uint8_t*)0x7fff001fef3b = t504;
    *(uint8_t*)0x7fff001fef3a = t505;
    *(uint8_t*)0x7fff001fef39 = t506;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t507;
    *(uint8_t*)0x7fff001fef46 = t508;
    *(uint8_t*)0x7fff001fef45 = t509;
    *(uint8_t*)0x7fff001fef44 = t510;
    *(uint8_t*)0x7fff001fef43 = t511;
    *(uint8_t*)0x7fff001fef42 = t512;
    *(uint8_t*)0x7fff001fef41 = t513;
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
    *(uint8_t*)0x7fff001fef67 = t514;
    *(uint8_t*)0x7fff001fef66 = t515;
    *(uint8_t*)0x7fff001fef65 = t516;
    *(uint8_t*)0x7fff001fef64 = t517;
    *(uint8_t*)0x7fff001fef63 = t518;
    *(uint8_t*)0x7fff001fef62 = t519;
    *(uint8_t*)0x7fff001fef61 = t520;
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
    *(uint8_t*)0x7fff001fef97 = t521;
    *(uint8_t*)0x7fff001fef96 = t522;
    *(uint8_t*)0x7fff001fef95 = t523;
    *(uint8_t*)0x7fff001fef94 = t524;
    *(uint8_t*)0x7fff001fef93 = t525;
    *(uint8_t*)0x7fff001fef92 = t526;
    *(uint8_t*)0x7fff001fef91 = t527;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t528;
    *(uint8_t*)0x7fff001fef9e = t529;
    *(uint8_t*)0x7fff001fef9d = t530;
    *(uint8_t*)0x7fff001fef9c = t531;
    *(uint8_t*)0x7fff001fef9b = t532;
    *(uint8_t*)0x7fff001fef9a = t533;
    *(uint8_t*)0x7fff001fef99 = t534;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t535;
    *(uint8_t*)0x7fff001fefb6 = t536;
    *(uint8_t*)0x7fff001fefb5 = t537;
    *(uint8_t*)0x7fff001fefb4 = t538;
    *(uint8_t*)0x7fff001fefb3 = t539;
    *(uint8_t*)0x7fff001fefb2 = t540;
    *(uint8_t*)0x7fff001fefb1 = t541;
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
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040a3b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14170503e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14170504c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141705061: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1409ee11c: push rbp
    *(uint8_t*)0x7fff001fee37 = t514;
    *(uint8_t*)0x7fff001fee36 = t515;
    *(uint8_t*)0x7fff001fee35 = t516;
    *(uint8_t*)0x7fff001fee34 = t517;
    *(uint8_t*)0x7fff001fee33 = t518;
    *(uint8_t*)0x7fff001fee32 = t519;
    *(uint8_t*)0x7fff001fee31 = t520;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409ee155: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd7b2cad801b3118d;

    // 0x1409ee15b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2837;

    // 0x1409ee16b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd7b2cad801b3118e;

    // 0x1409ee174: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2867;

    // 0x1409ee184: cmp r11, rax
    *(bytes<0>*)<sym> = 0x197fbe9d6251cd84;

    // 0x1409ee18a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v2899;

    // 0x1409ee1a6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x197fbe9d6251cd83;

    // 0x1409ee1af: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v2931;

    // 0x1409ee1c3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2950;

    // 0x1409ee1f1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2987;

    // 0x1409ee1f9: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3041;

    // 0x1409ee205: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t542;
    *(uint8_t*)0x7fff001fed2e = t543;
    *(uint8_t*)0x7fff001fed2d = t544;
    *(uint8_t*)0x7fff001fed2c = t545;
    *(uint8_t*)0x7fff001fed2b = t546;
    *(uint8_t*)0x7fff001fed2a = t547;
    *(uint8_t*)0x7fff001fed29 = t548;
    *(uint64_t*)0x7fff001fed28 = v3054;

    // 0x1409ee211: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t549;
    *(uint8_t*)0x7fff001fed26 = t550;
    *(uint8_t*)0x7fff001fed25 = t551;
    *(uint8_t*)0x7fff001fed24 = t552;
    *(uint8_t*)0x7fff001fed23 = t553;
    *(uint8_t*)0x7fff001fed22 = t554;
    *(uint8_t*)0x7fff001fed21 = t555;
    *(uint64_t*)0x7fff001fed20 = v3067;

    // 0x1409ee220: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3080;

    // 0x1409ee22f: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3093;

    // 0x1409ee23e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t556;
    *(uint8_t*)0x7fff001fed0e = t557;
    *(uint8_t*)0x7fff001fed0d = t558;
    *(uint8_t*)0x7fff001fed0c = t559;
    *(uint8_t*)0x7fff001fed0b = t560;
    *(uint8_t*)0x7fff001fed0a = t561;
    *(uint8_t*)0x7fff001fed09 = t562;
    *(uint64_t*)0x7fff001fed08 = v3106;

    // 0x1409ee255: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t563;
    *(uint8_t*)0x7fff001fedf6 = t564;
    *(uint8_t*)0x7fff001fedf5 = t565;
    *(uint8_t*)0x7fff001fedf4 = t566;
    *(uint8_t*)0x7fff001fedf3 = t567;
    *(uint8_t*)0x7fff001fedf2 = t568;
    *(uint8_t*)0x7fff001fedf1 = t569;
    *(uint64_t*)0x7fff001fedf0 = v3121;

    // 0x1409ee261: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t570;
    *(uint8_t*)0x7fff001fee16 = t571;
    *(uint8_t*)0x7fff001fee15 = t572;
    *(uint8_t*)0x7fff001fee14 = t573;
    *(uint8_t*)0x7fff001fee13 = t574;
    *(uint8_t*)0x7fff001fee12 = t575;
    *(uint8_t*)0x7fff001fee11 = t576;
    *(uint64_t*)0x7fff001fee10 = v3134;

    // 0x1409ee26d: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3147;

    // 0x1409ee27c: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3160;

    // 0x1409ee28b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t577;
    *(uint8_t*)0x7fff001fecf6 = t578;
    *(uint8_t*)0x7fff001fecf5 = t579;
    *(uint8_t*)0x7fff001fecf4 = t580;
    *(uint8_t*)0x7fff001fecf3 = t581;
    *(uint8_t*)0x7fff001fecf2 = t582;
    *(uint8_t*)0x7fff001fecf1 = t583;
    *(uint64_t*)0x7fff001fecf0 = v3173;

    // 0x1409ee29a: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3186;

    // 0x1409ee2af: mov qword ptr [rsi + r10], r8
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3201;

    // 0x1409ee2c0: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3216;

    // 0x1409ee2d4: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3236;

    // 0x1409ee2db: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v3236;

    // 0x1409ee2e2: lea edx, [r10 + 8]
    *(bytes<0>*)<sym> = t584;

    // 0x1409ee2eb: and edx, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x1409ee2f6: cmp edx, 8
    *(bytes<0>*)<sym> = t586;

    // 0x1409ee2fd: lea edi, [rsi + r15]
    *(bytes<0>*)<sym> = t587;

    // 0x1409ee30e: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t588;
    *(uint8_t*)0x7fff001fed66 = t589;
    *(uint8_t*)0x7fff001fed65 = t590;
    *(uint8_t*)0x7fff001fed64 = t591;
    *(uint8_t*)0x7fff001fed63 = t592;
    *(uint8_t*)0x7fff001fed62 = t593;
    *(uint8_t*)0x7fff001fed61 = t594;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1409ee319: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t595;
    *(uint8_t*)0x7fff001fee26 = t596;
    *(uint8_t*)0x7fff001fee25 = t597;
    *(uint8_t*)0x7fff001fee24 = t598;
    *(uint8_t*)0x7fff001fee23 = t599;
    *(uint8_t*)0x7fff001fee22 = t600;
    *(uint8_t*)0x7fff001fee21 = t601;
    *(uint64_t*)0x7fff001fee20 = v3339;

    // 0x1409ee320: test edi, 0xffffff
    *(bytes<0>*)<sym> = t602;

    // 0x1409ee32a: and r8d, esi
    *(bytes<0>*)<sym> = t603;

    // 0x1409ee32d: add r8d, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x1409ee34e: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0xf = t605;
    *(uint8_t*)0xe = t606;
    *(uint8_t*)0xd = t607;
    *(uint8_t*)0xc = t608;
    *(uint8_t*)0xb = t609;
    *(uint8_t*)0xa = t610;
    *(uint8_t*)0x9 = t611;
    *(uint64_t*)0x8 = v3119;

    // 0x1409ee35f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x1409ee379: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1409ee3aa: shr r9d, 0x1f
    *(bytes<0>*)<sym> = t612;

    // 0x1409ee3eb: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xacb48c42f2404020;

    // 0x1409ee3fd: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3623;

    // 0x1409ee408: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3650;

    // 0x1409ee40c: lea r12d, [rax + 0x10]
    *(bytes<0>*)<sym> = t613;

    // 0x1409ee415: and r12d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x1409ee41a: cmp r12d, 0x10
    *(bytes<0>*)<sym> = t615;

    // 0x1409ee422: lea eax, [rsi + r15]
    *(bytes<0>*)<sym> = t616;

    // 0x1409ee433: test eax, 0xffffff
    *(bytes<0>*)<sym> = t617;

    // 0x1409ee43c: and r13d, esi
    *(bytes<0>*)<sym> = t618;

    // 0x1409ee43f: add r13d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t619;

    // 0x1409ee4e3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t620;
    *(uint8_t*)0x7fff001fee0e = t621;
    *(uint8_t*)0x7fff001fee0d = t622;
    *(uint8_t*)0x7fff001fee0c = t623;
    *(uint8_t*)0x7fff001fee0b = t624;
    *(uint8_t*)0x7fff001fee0a = t625;
    *(uint8_t*)0x7fff001fee09 = t626;
    *(uint64_t*)0x7fff001fee08 = v3936;

    // 0x1409ee51f: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t627;
    *(uint8_t*)0x7fff001fee1e = t628;
    *(uint8_t*)0x7fff001fee1d = t629;
    *(uint8_t*)0x7fff001fee1c = t630;
    *(uint8_t*)0x7fff001fee1b = t631;
    *(uint8_t*)0x7fff001fee1a = t632;
    *(uint8_t*)0x7fff001fee19 = t633;
    *(uint64_t*)0x7fff001fee18 = v4018;

    // 0x1409ee567: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t634;
    *(uint8_t*)0x7fff001fedee = t635;
    *(uint8_t*)0x7fff001feded = t636;
    *(uint8_t*)0x7fff001fedec = t637;
    *(uint8_t*)0x7fff001fedeb = t638;
    *(uint8_t*)0x7fff001fedea = t639;
    *(uint8_t*)0x7fff001fede9 = t640;
    *(uint64_t*)0x7fff001fede8 = v3988;

    // 0x1409ee5ae: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v4183;

    // 0x1409ee5cc: lea r9d, [rax + 0x18]
    *(bytes<0>*)<sym> = t641;

    // 0x1409ee5d5: and r9d, eax
    *(bytes<0>*)<sym> = t642;

    // 0x1409ee5e2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t643;
    *(uint8_t*)0x7fff001fed9e = t644;
    *(uint8_t*)0x7fff001fed9d = t645;
    *(uint8_t*)0x7fff001fed9c = t646;
    *(uint8_t*)0x7fff001fed9b = t647;
    *(uint8_t*)0x7fff001fed9a = t648;
    *(uint8_t*)0x7fff001fed99 = t649;
    *(uint64_t*)0x7fff001fed98 = v4237;

    // 0x1409ee5f7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4270;

    // 0x1409ee600: cmp r9d, 0x18
    *(bytes<0>*)<sym> = t650;

    // 0x1409ee607: add r15d, eax
    *(bytes<0>*)<sym> = t651;

    // 0x1409ee616: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t652;

    // 0x1409ee620: and ecx, eax
    *(bytes<0>*)<sym> = t653;

    // 0x1409ee622: add ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t654;

    // 0x1409ee63c: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t655;
    *(uint8_t*)0x7fff001fedb6 = t656;
    *(uint8_t*)0x7fff001fedb5 = t657;
    *(uint8_t*)0x7fff001fedb4 = t658;
    *(uint8_t*)0x7fff001fedb3 = t659;
    *(uint8_t*)0x7fff001fedb2 = t660;
    *(uint8_t*)0x7fff001fedb1 = t661;
    *(uint64_t*)0x7fff001fedb0 = v4376;

    // 0x1409ee6c0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t662;
    *(uint8_t*)0x7fff001fee26 = t663;
    *(uint8_t*)0x7fff001fee25 = t664;
    *(uint8_t*)0x7fff001fee24 = t665;
    *(uint8_t*)0x7fff001fee23 = t666;
    *(uint8_t*)0x7fff001fee22 = t667;
    *(uint8_t*)0x7fff001fee21 = t668;
    *(uint64_t*)0x7fff001fee20 = v4535;

    // 0x1409ee726: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v4264;

    // 0x1409ee73b: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4673;

    // 0x1409ee770: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4739;

    // 0x1409ee77b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t669;
    *(uint8_t*)0x7fff001fed8e = t670;
    *(uint8_t*)0x7fff001fed8d = t671;
    *(uint8_t*)0x7fff001fed8c = t672;
    *(uint8_t*)0x7fff001fed8b = t673;
    *(uint8_t*)0x7fff001fed8a = t674;
    *(uint8_t*)0x7fff001fed89 = t675;
    *(uint64_t*)0x7fff001fed88 = v4758;

    // 0x1409ee786: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4777;

    // 0x1409ee797: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v4794;

    // 0x1409ee7ad: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4821;

    // 0x1409ee7b5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4840;

    // 0x1409ee7e7: mov ecx, edx
    *(bytes<0>*)<sym> = t676;

    // 0x1409ee812: mov ecx, r15d
    *(bytes<0>*)<sym> = t677;

    // 0x1409ee849: mov ecx, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x1409ee888: mov ecx, ebx
    *(bytes<0>*)<sym> = t679;

    // 0x1409ee8de: mov ecx, edx
    *(bytes<0>*)<sym> = t680;

    // 0x1409ee8ef: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5216;

    // 0x1409ee8fa: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x10 = v5216;

    // 0x1409ee915: cmp r15, rax
    *(bytes<0>*)<sym> = t681;

    // 0x1409ee91c: and r12d, r11d
    *(bytes<0>*)<sym> = t682;

    // 0x1409ee994: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v4039;

    // 0x1409ee9ad: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5450;

    // 0x1409ee9d6: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe2c37c28ef9df6af;

    // 0x1409eea35: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x897c168214a8a6e0;

    // 0x1409eea3c: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v5617;

    // 0x1409eea79: movups xmmword ptr [rcx + rsi], xmm0
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x1409eea99: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1785566ce9c2c1b2;

    // 0x1409eeaae: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5750;

    // 0x1409eeaec: mov qword ptr [rdx + rcx], r15
    *(uint64_t*)0x18 = v5750;

    // 0x1409eeaff: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint64_t*)0x18 = v5833;

    // 0x1409eeb0d: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v5859;

    // 0x1409eeb31: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5907;

    // 0x1409eec5b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6256;

    // 0x1409eec73: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x1409eec8c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6319;

    // 0x1409eecca: mov ecx, esi
    *(bytes<0>*)<sym> = t683;

    // 0x1409eecff: mov ecx, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x1409eed39: mov ecx, esi
    *(bytes<0>*)<sym> = t685;

    // 0x1409eed77: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6589;

    // 0x1409eedba: mov ecx, esi
    *(bytes<0>*)<sym> = t686;

    // 0x1409eedd0: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint128_t*)0x8 = 0x0;

    // 0x1409eeded: cmp r12, rcx
    *(bytes<0>*)<sym> = t687;

    // 0x1409eee17: mov ecx, esi
    *(bytes<0>*)<sym> = t688;

    // 0x1409eee70: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t689;
    *(uint8_t*)0x7fff001fed8e = t690;
    *(uint8_t*)0x7fff001fed8d = t691;
    *(uint8_t*)0x7fff001fed8c = t692;
    *(uint8_t*)0x7fff001fed8b = t693;
    *(uint8_t*)0x7fff001fed8a = t694;
    *(uint8_t*)0x7fff001fed89 = t695;
    *(uint64_t*)0x7fff001fed88 = v6897;

    // 0x1409eee7d: movzx r8d, al
    *(bytes<0>*)<sym> = t696;
    *(bytes<0>*)<sym> = t697;

    // 0x1409eee81: and r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t698;

    // 0x1409eeea5: or r8d, r14d
    *(bytes<0>*)<sym> = t699;

    // 0x1409eeec7: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v6782;

    // 0x1409eeed9: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t700;
    *(uint8_t*)0x7fff001fee46 = t701;
    *(uint8_t*)0x7fff001fee45 = t702;
    *(uint8_t*)0x7fff001fee44 = t703;
    *(uint8_t*)0x7fff001fee43 = t704;
    *(uint8_t*)0x7fff001fee42 = t705;
    *(uint8_t*)0x7fff001fee41 = t706;
    *(uint64_t*)0x7fff001fee40 = v6905;

    // 0x1409eeedd: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t707;
    *(uint8_t*)0x7fff001fee4e = t708;
    *(uint8_t*)0x7fff001fee4d = t709;
    *(uint8_t*)0x7fff001fee4c = t710;
    *(uint8_t*)0x7fff001fee4b = t711;
    *(uint8_t*)0x7fff001fee4a = t712;
    *(uint8_t*)0x7fff001fee49 = t713;
    *(uint64_t*)0x7fff001fee48 = v7024;

    // 0x1409eeef3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7068;

    // 0x1409eef06: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v7090;

    // 0x1409eef10: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v7097;

    // 0x1409eef25: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t714;
    *(uint8_t*)0x7fff001fee76 = t715;
    *(uint8_t*)0x7fff001fee75 = t716;
    *(uint8_t*)0x7fff001fee74 = t717;
    *(uint8_t*)0x7fff001fee73 = t718;
    *(uint8_t*)0x7fff001fee72 = t719;
    *(uint8_t*)0x7fff001fee71 = t720;
    *(uint64_t*)0x7fff001fee70 = v7150;

    // 0x1409eef2c: and r9d, r8d
    *(bytes<0>*)<sym> = t721;

    // 0x1409eef47: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t722;
    *(uint8_t*)0x7fff001fee96 = t723;
    *(uint8_t*)0x7fff001fee95 = t724;
    *(uint8_t*)0x7fff001fee94 = t725;
    *(uint8_t*)0x7fff001fee93 = t726;
    *(uint8_t*)0x7fff001fee92 = t727;
    *(uint8_t*)0x7fff001fee91 = t728;
    *(uint64_t*)0x7fff001fee90 = v7202;

    // 0x1409eefda: mov qword ptr [r13 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7384;

    // 0x1409ef013: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t729;
    *(uint8_t*)0x7fff001fef46 = t730;
    *(uint8_t*)0x7fff001fef45 = t731;
    *(uint8_t*)0x7fff001fef44 = t732;
    *(uint8_t*)0x7fff001fef43 = t733;
    *(uint8_t*)0x7fff001fef42 = t734;
    *(uint8_t*)0x7fff001fef41 = t735;
    *(uint64_t*)0x7fff001fef40 = v7455;

    // 0x1409ef0ad: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7631;

    // 0x1409ef0b4: mov qword ptr [r13 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7639;

    // 0x1409ef0e8: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t736;
    *(uint8_t*)0x7fff001fefb6 = t737;
    *(uint8_t*)0x7fff001fefb5 = t738;
    *(uint8_t*)0x7fff001fefb4 = t739;
    *(uint8_t*)0x7fff001fefb3 = t740;
    *(uint8_t*)0x7fff001fefb2 = t741;
    *(uint8_t*)0x7fff001fefb1 = t742;
    *(uint64_t*)0x7fff001fefb0 = v7724;

    // 0x1409ef146: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7827;

    // 0x1422f56a4: push rbp
    *(uint8_t*)0x7fff001fee37 = t743;
    *(uint8_t*)0x7fff001fee36 = t744;
    *(uint8_t*)0x7fff001fee35 = t745;
    *(uint8_t*)0x7fff001fee34 = t746;
    *(uint8_t*)0x7fff001fee33 = t747;
    *(uint8_t*)0x7fff001fee32 = t748;
    *(uint8_t*)0x7fff001fee31 = t749;
    *(uint64_t*)0x7fff001fee30 = v8013;

    // 0x1422f56bf: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v8042;

    // 0x1422f56cb: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8055;

    // 0x1422f5704: cmp r14, rax
    *(bytes<0>*)<sym> = 0x771b8fd107ec8ba0;

    // 0x1422f5765: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t750;
    *(uint8_t*)0x7fff001fedbe = t751;
    *(uint8_t*)0x7fff001fedbd = t752;
    *(uint8_t*)0x7fff001fedbc = t753;
    *(uint8_t*)0x7fff001fedbb = t754;
    *(uint8_t*)0x7fff001fedba = t755;
    *(uint8_t*)0x7fff001fedb9 = t756;
    *(uint64_t*)0x7fff001fedb8 = v8179;

    // 0x1422f5770: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8198;

    // 0x1422f577b: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t757;
    *(uint8_t*)0x7fff001fed86 = t758;
    *(uint8_t*)0x7fff001fed85 = t759;
    *(uint8_t*)0x7fff001fed84 = t760;
    *(uint8_t*)0x7fff001fed83 = t761;
    *(uint8_t*)0x7fff001fed82 = t762;
    *(uint8_t*)0x7fff001fed81 = t763;
    *(uint64_t*)0x7fff001fed80 = v8215;

    // 0x1422f578c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t764;
    *(uint8_t*)0x7fff001fedf6 = t765;
    *(uint8_t*)0x7fff001fedf5 = t766;
    *(uint8_t*)0x7fff001fedf4 = t767;
    *(uint8_t*)0x7fff001fedf3 = t768;
    *(uint8_t*)0x7fff001fedf2 = t769;
    *(uint8_t*)0x7fff001fedf1 = t770;
    *(uint64_t*)0x7fff001fedf0 = v8230;

    // 0x1422f5795: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8243;

    // 0x1422f579e: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t771;
    *(uint8_t*)0x7fff001fed0e = t772;
    *(uint8_t*)0x7fff001fed0d = t773;
    *(uint8_t*)0x7fff001fed0c = t774;
    *(uint8_t*)0x7fff001fed0b = t775;
    *(uint8_t*)0x7fff001fed0a = t776;
    *(uint8_t*)0x7fff001fed09 = t777;
    *(uint64_t*)0x7fff001fed08 = v8256;

    // 0x1422f57ad: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8269;

    // 0x1422f57bc: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8282;

    // 0x1422f57d3: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t778;
    *(uint8_t*)0x7fff001fece6 = t779;
    *(uint8_t*)0x7fff001fece5 = t780;
    *(uint8_t*)0x7fff001fece4 = t781;
    *(uint8_t*)0x7fff001fece3 = t782;
    *(uint8_t*)0x7fff001fece2 = t783;
    *(uint8_t*)0x7fff001fece1 = t784;
    *(uint64_t*)0x7fff001fece0 = v8297;

    // 0x1422f57e2: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t785;
    *(uint8_t*)0x7fff001fecde = t786;
    *(uint8_t*)0x7fff001fecdd = t787;
    *(uint8_t*)0x7fff001fecdc = t788;
    *(uint8_t*)0x7fff001fecdb = t789;
    *(uint8_t*)0x7fff001fecda = t790;
    *(uint8_t*)0x7fff001fecd9 = t791;
    *(uint64_t*)0x7fff001fecd8 = v8310;

    // 0x1422f57f1: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t792;
    *(uint8_t*)0x7fff001fed8e = t793;
    *(uint8_t*)0x7fff001fed8d = t794;
    *(uint8_t*)0x7fff001fed8c = t795;
    *(uint8_t*)0x7fff001fed8b = t796;
    *(uint8_t*)0x7fff001fed8a = t797;
    *(uint8_t*)0x7fff001fed89 = t798;
    *(uint64_t*)0x7fff001fed88 = v8323;

    // 0x1422f5800: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t799;
    *(uint8_t*)0x7fff001fecd6 = t800;
    *(uint8_t*)0x7fff001fecd5 = t801;
    *(uint8_t*)0x7fff001fecd4 = t802;
    *(uint8_t*)0x7fff001fecd3 = t803;
    *(uint8_t*)0x7fff001fecd2 = t804;
    *(uint8_t*)0x7fff001fecd1 = t805;
    *(uint64_t*)0x7fff001fecd0 = v8336;

    // 0x1422f580f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t806;
    *(uint8_t*)0x7fff001fecce = t807;
    *(uint8_t*)0x7fff001feccd = t808;
    *(uint8_t*)0x7fff001feccc = t809;
    *(uint8_t*)0x7fff001feccb = t810;
    *(uint8_t*)0x7fff001fecca = t811;
    *(uint8_t*)0x7fff001fecc9 = t812;
    *(uint64_t*)0x7fff001fecc8 = v8349;

    // 0x1422f581e: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t813;
    *(uint8_t*)0x7fff001fecc6 = t814;
    *(uint8_t*)0x7fff001fecc5 = t815;
    *(uint8_t*)0x7fff001fecc4 = t816;
    *(uint8_t*)0x7fff001fecc3 = t817;
    *(uint8_t*)0x7fff001fecc2 = t818;
    *(uint8_t*)0x7fff001fecc1 = t819;
    *(uint64_t*)0x7fff001fecc0 = v8362;

    // 0x1422f582f: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fecb8 = v8202;

    // 0x1422f5860: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v8431;

    // 0x1422f588e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8491;

    // 0x1422f58ac: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t820;
    *(uint8_t*)0x7fff001fedde = t821;
    *(uint8_t*)0x7fff001feddd = t822;
    *(uint8_t*)0x7fff001feddc = t823;
    *(uint8_t*)0x7fff001feddb = t824;
    *(uint8_t*)0x7fff001fedda = t825;
    *(uint8_t*)0x7fff001fedd9 = t826;
    *(uint64_t*)0x7fff001fedd8 = v8228;

    // 0x1422f58ce: and r11d, 0x2959d7c
    *(bytes<0>*)<sym> = t827;

    // 0x1422f58db: cmp rdx, rdi
    *(bytes<0>*)<sym> = t828;

    // 0x1422f58e2: or r15d, r11d
    *(bytes<0>*)<sym> = t829;

    // 0x1422f58e5: cmp rdi, rsi
    *(bytes<0>*)<sym> = t830;

    // 0x1422f58e8: adc r8d, 0
    *(bytes<0>*)<sym> = t831;

    // 0x1422f58ec: sub r8d, r15d
    *(bytes<0>*)<sym> = t832;

    // 0x1422f58ef: add r8d, 0x94acebe
    *(bytes<0>*)<sym> = t833;

    // 0x1422f5921: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v8417;

    // 0x1422f5928: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x71;
    *(uint8_t*)0x7fff001fed36 = 0x1d;
    *(uint8_t*)0x7fff001fed35 = 0x2d;
    *(uint8_t*)0x7fff001fed34 = 0xbf;
    *(uint8_t*)0x7fff001fed33 = 0xad;
    *(uint8_t*)0x7fff001fed32 = 0x42;
    *(uint8_t*)0x7fff001fed31 = 0x10;
    *(uint64_t*)0x7fff001fed30 = v8074;

    // 0x1422f5932: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8731;

    // 0x1422f5950: cmp rsi, rdx
    *(bytes<0>*)<sym> = t834;

    // 0x1422f5953: adc r13d, -1
    *(bytes<0>*)<sym> = t835;

    // 0x1422f595e: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t836;
    *(uint8_t*)0x7fff001fedfe = t837;
    *(uint8_t*)0x7fff001fedfd = t838;
    *(uint8_t*)0x7fff001fedfc = t839;
    *(uint8_t*)0x7fff001fedfb = t840;
    *(uint8_t*)0x7fff001fedfa = t841;
    *(uint8_t*)0x7fff001fedf9 = t842;
    *(uint64_t*)0x7fff001fedf8 = v8807;

    // 0x1422f596c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2bcec3e5ea963663;

    // 0x1422f596f: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1422f597f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2bcec3e5ea963664;

    // 0x1422f5995: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v8040;

    // 0x1422f59c0: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v8914;

    // 0x1422f59ce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfc9724ce13de3fff;

    // 0x1422f59d1: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1422f59e2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfc9724ce13de4000;

    // 0x1422f5a09: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8993;

    // 0x1422f5a3c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v9045;

    // 0x1422f5a76: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8858;

    // 0x1422f5aa4: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x8d;
    *(uint8_t*)0x7fff001fed2e = 0xdb;
    *(uint8_t*)0x7fff001fed2d = 0x7b;
    *(uint8_t*)0x7fff001fed2c = 0x2a;
    *(uint8_t*)0x7fff001fed2b = 0xd7;
    *(uint8_t*)0x7fff001fed2a = 0xa9;
    *(uint8_t*)0x7fff001fed29 = 0x1e;
    *(uint64_t*)0x7fff001fed28 = v9189;

    // 0x1422f5b16: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t843;
    *(uint8_t*)0x7fff001fed1e = t844;
    *(uint8_t*)0x7fff001fed1d = t845;
    *(uint8_t*)0x7fff001fed1c = t846;
    *(uint8_t*)0x7fff001fed1b = t847;
    *(uint8_t*)0x7fff001fed1a = t848;
    *(uint8_t*)0x7fff001fed19 = t849;
    *(uint64_t*)0x7fff001fed18 = v9294;

    // 0x1422f5b27: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v8964;

    // 0x1422f5b2e: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t850;
    *(uint8_t*)0x7fff001fed46 = t851;
    *(uint8_t*)0x7fff001fed45 = t852;
    *(uint8_t*)0x7fff001fed44 = t853;
    *(uint8_t*)0x7fff001fed43 = t854;
    *(uint8_t*)0x7fff001fed42 = t855;
    *(uint8_t*)0x7fff001fed41 = t856;
    *(uint64_t*)0x7fff001fed40 = v9334;

    // 0x1422f5b63: mov ecx, edx
    *(bytes<0>*)<sym> = t857;

    // 0x1422f5b8e: mov ecx, edx
    *(bytes<0>*)<sym> = t858;

    // 0x1422f5bba: mov ecx, r9d
    *(bytes<0>*)<sym> = t859;

    // 0x1422f5be0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9544;

    // 0x1422f5be7: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t860;
    *(uint8_t*)0x7fff001fed16 = t861;
    *(uint8_t*)0x7fff001fed15 = t862;
    *(uint8_t*)0x7fff001fed14 = t863;
    *(uint8_t*)0x7fff001fed13 = t864;
    *(uint8_t*)0x7fff001fed12 = t865;
    *(uint8_t*)0x7fff001fed11 = t866;
    *(uint64_t*)0x7fff001fed10 = v9559;

    // 0x1422f5c10: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9610;

    // 0x1422f5c3a: mov ecx, edx
    *(bytes<0>*)<sym> = t867;

    // 0x1422f5c4d: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001fecbf = t868;
    *(uint8_t*)0x7fff001fecbe = t869;
    *(uint8_t*)0x7fff001fecbd = t870;
    *(uint8_t*)0x7fff001fecbc = t871;
    *(uint8_t*)0x7fff001fecbb = t872;
    *(uint8_t*)0x7fff001fecba = t873;
    *(uint8_t*)0x7fff001fecb9 = t874;
    *(uint64_t*)0x7fff001fecb8 = v9355;

    // 0x1422f5c6e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9717;

    // 0x1422f5ca1: mov ecx, edx
    *(bytes<0>*)<sym> = t875;

    // 0x1422f5cb4: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001fecbf = t876;
    *(uint8_t*)0x7fff001fecbe = t877;
    *(uint8_t*)0x7fff001fecbd = t878;
    *(uint8_t*)0x7fff001fecbc = t879;
    *(uint8_t*)0x7fff001fecbb = t880;
    *(uint8_t*)0x7fff001fecba = t881;
    *(uint8_t*)0x7fff001fecb9 = t882;
    *(uint64_t*)0x7fff001fecb8 = v8661;

    // 0x1422f5cce: cmp rbx, rax
    *(bytes<0>*)<sym> = t883;

    // 0x1422f5cd4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9841;

    // 0x1422f5ce3: and eax, edi
    *(bytes<0>*)<sym> = t884;

    // 0x1422f5ce8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t885;
    *(uint8_t*)0x7fff001fee16 = t886;
    *(uint8_t*)0x7fff001fee15 = t887;
    *(uint8_t*)0x7fff001fee14 = t888;
    *(uint8_t*)0x7fff001fee13 = t889;
    *(uint8_t*)0x7fff001fee12 = t890;
    *(uint8_t*)0x7fff001fee11 = t891;
    *(uint64_t*)0x7fff001fee10 = v9859;

    // 0x1422f5d18: mov ecx, edx
    *(bytes<0>*)<sym> = t892;

    // 0x1422f5d43: mov ecx, edx
    *(bytes<0>*)<sym> = t893;

    // 0x1422f5d79: mov ecx, edx
    *(bytes<0>*)<sym> = t894;

    // 0x1422f5da6: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0xd8;
    *(uint8_t*)0x7fff001fedce = 0x8;
    *(uint8_t*)0x7fff001fedcd = 0xe7;
    *(uint8_t*)0x7fff001fedcc = 0x33;
    *(uint8_t*)0x7fff001fedcb = 0x16;
    *(uint8_t*)0x7fff001fedca = 0xdf;
    *(uint8_t*)0x7fff001fedc9 = 0x3f;
    *(uint64_t*)0x7fff001fedc8 = v8076;

    // 0x1422f5db0: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0xae;

    // 0x1422f5dbd: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10122;

    // 0x1422f5dfc: mov ecx, edx
    *(bytes<0>*)<sym> = t895;

    // 0x1422f5e13: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fecbf = t896;
    *(uint8_t*)0x7fff001fecbe = t897;
    *(uint8_t*)0x7fff001fecbd = t898;
    *(uint8_t*)0x7fff001fecbc = t899;
    *(uint8_t*)0x7fff001fecbb = t900;
    *(uint8_t*)0x7fff001fecba = t901;
    *(uint8_t*)0x7fff001fecb9 = t902;
    *(uint64_t*)0x7fff001fecb8 = v10212;

    // 0x1422f5e30: cmp rbx, rcx
    *(bytes<0>*)<sym> = t903;

    // 0x1422f5e3f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10271;

    // 0x1422f5e69: mov ecx, edx
    *(bytes<0>*)<sym> = t904;

    // 0x1422f5e6e: movzx eax, r10b
    *(bytes<0>*)<sym> = t905;
    *(bytes<0>*)<sym> = t906;

    // 0x1422f5e72: and r11d, eax
    *(bytes<0>*)<sym> = t907;

    // 0x1422f5e75: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t908;
    *(uint8_t*)0x7fff001fedf6 = t909;
    *(uint8_t*)0x7fff001fedf5 = t910;
    *(uint8_t*)0x7fff001fedf4 = t911;
    *(uint8_t*)0x7fff001fedf3 = t912;
    *(uint8_t*)0x7fff001fedf2 = t913;
    *(uint8_t*)0x7fff001fedf1 = t914;
    *(uint64_t*)0x7fff001fedf0 = v10336;

    // 0x1422f5e83: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t915;
    *(uint8_t*)0x7fff001fed5e = t916;
    *(uint8_t*)0x7fff001fed5d = t917;
    *(uint8_t*)0x7fff001fed5c = t918;
    *(uint8_t*)0x7fff001fed5b = t919;
    *(uint8_t*)0x7fff001fed5a = t920;
    *(uint8_t*)0x7fff001fed59 = t921;
    *(uint64_t*)0x7fff001fed58 = v10365;

    // 0x1422f5e93: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v8003;

    // 0x1422f5f38: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t922;
    *(uint8_t*)0x7fff001fee26 = t923;
    *(uint8_t*)0x7fff001fee25 = t924;
    *(uint8_t*)0x7fff001fee24 = t925;
    *(uint8_t*)0x7fff001fee23 = t926;
    *(uint8_t*)0x7fff001fee22 = t927;
    *(uint8_t*)0x7fff001fee21 = t928;
    *(uint64_t*)0x7fff001fee20 = v10491;

    // 0x1422f5f3f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10599;

    // 0x1422f5f5f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x67;
    *(uint8_t*)0x7fff001fed6e = 0xc7;
    *(uint8_t*)0x7fff001fed6d = 0x98;
    *(uint8_t*)0x7fff001fed6c = 0x63;
    *(uint8_t*)0x7fff001fed6b = 0xf0;
    *(uint8_t*)0x7fff001fed6a = 0xeb;
    *(uint8_t*)0x7fff001fed69 = 0xa2;
    *(uint64_t*)0x7fff001fed68 = v10634;

    // 0x1422f5f6b: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1422f5fb0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x6b;
    *(uint8_t*)0x7fff001fed76 = 0x60;
    *(uint8_t*)0x7fff001fed75 = 0xc7;
    *(uint8_t*)0x7fff001fed74 = 0x4b;
    *(uint8_t*)0x7fff001fed73 = 0xe;
    *(uint8_t*)0x7fff001fed72 = 0x39;
    *(uint8_t*)0x7fff001fed71 = 0x71;
    *(uint64_t*)0x7fff001fed70 = v10727;

    // 0x1422f5fbb: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1422f6009: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x7a;
    *(uint8_t*)0x7fff001fed7e = 0x9a;
    *(uint8_t*)0x7fff001fed7d = 0x1e;
    *(uint8_t*)0x7fff001fed7c = 0x88;
    *(uint8_t*)0x7fff001fed7b = 0xc1;
    *(uint8_t*)0x7fff001fed7a = 0x91;
    *(uint8_t*)0x7fff001fed79 = 0xf;
    *(uint64_t*)0x7fff001fed78 = v10838;

    // 0x1422f6013: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1422f6054: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t929;
    *(uint8_t*)0x7fff001fedc6 = t930;
    *(uint8_t*)0x7fff001fedc5 = t931;
    *(uint8_t*)0x7fff001fedc4 = t932;
    *(uint8_t*)0x7fff001fedc3 = t933;
    *(uint8_t*)0x7fff001fedc2 = t934;
    *(uint8_t*)0x7fff001fedc1 = t935;
    *(uint64_t*)0x7fff001fedc0 = v10616;

    // 0x1422f60e2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11103;

    // 0x1422f610c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11156;

    // 0x1422f6124: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa7b926d8171c1c46;

    // 0x1422f612b: mov dword ptr [rbp - 0x8c], r12d
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1422f6171: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2e36e185ffb0d88a;

    // 0x1422f6178: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1422f61c4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc14423ae37ec1820;

    // 0x1422f623d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t936;
    *(uint8_t*)0x7fff001fee26 = t937;
    *(uint8_t*)0x7fff001fee25 = t938;
    *(uint8_t*)0x7fff001fee24 = t939;
    *(uint8_t*)0x7fff001fee23 = t940;
    *(uint8_t*)0x7fff001fee22 = t941;
    *(uint8_t*)0x7fff001fee21 = t942;
    *(uint64_t*)0x7fff001fee20 = v11526;

    // 0x1422f62d4: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11524;

    // 0x1422f6331: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t943;
    *(uint8_t*)0x7fff001fedde = t944;
    *(uint8_t*)0x7fff001feddd = t945;
    *(uint8_t*)0x7fff001feddc = t946;
    *(uint8_t*)0x7fff001feddb = t947;
    *(uint8_t*)0x7fff001fedda = t948;
    *(uint8_t*)0x7fff001fedd9 = t949;
    *(uint64_t*)0x7fff001fedd8 = v11797;

    // 0x1422f6391: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t950;
    *(uint8_t*)0x7fff001fedbe = t951;
    *(uint8_t*)0x7fff001fedbd = t952;
    *(uint8_t*)0x7fff001fedbc = t953;
    *(uint8_t*)0x7fff001fedbb = t954;
    *(uint8_t*)0x7fff001fedba = t955;
    *(uint8_t*)0x7fff001fedb9 = t956;
    *(uint64_t*)0x7fff001fedb8 = v11886;

    // 0x1422f63a7: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t957;
    *(uint8_t*)0x7fff001fedae = t958;
    *(uint8_t*)0x7fff001fedad = t959;
    *(uint8_t*)0x7fff001fedac = t960;
    *(uint8_t*)0x7fff001fedab = t961;
    *(uint8_t*)0x7fff001fedaa = t962;
    *(uint8_t*)0x7fff001feda9 = t963;
    *(uint64_t*)0x7fff001feda8 = v11911;

    // 0x1422f6405: mov qword ptr [rax + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = t964;
    *(uint8_t*)0x7fff001ff00e = t965;
    *(uint8_t*)0x7fff001ff00d = t966;
    *(uint8_t*)0x7fff001ff00c = t967;
    *(uint8_t*)0x7fff001ff00b = t968;
    *(uint8_t*)0x7fff001ff00a = t969;
    *(uint8_t*)0x7fff001ff009 = t970;
    *(uint64_t*)0x7fff001ff008 = v11985;

    // 0x1422f644f: or eax, r10d
    *(bytes<0>*)<sym> = t971;

    // 0x1422f6474: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t972;
    *(uint8_t*)0x7fff001fede6 = t973;
    *(uint8_t*)0x7fff001fede5 = t974;
    *(uint8_t*)0x7fff001fede4 = t975;
    *(uint8_t*)0x7fff001fede3 = t976;
    *(uint8_t*)0x7fff001fede2 = t977;
    *(uint8_t*)0x7fff001fede1 = t978;
    *(uint64_t*)0x7fff001fede0 = v12138;

    // 0x1422f6485: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t979;
    *(uint8_t*)0x7fff001fedee = t980;
    *(uint8_t*)0x7fff001feded = t981;
    *(uint8_t*)0x7fff001fedec = t982;
    *(uint8_t*)0x7fff001fedeb = t983;
    *(uint8_t*)0x7fff001fedea = t984;
    *(uint8_t*)0x7fff001fede9 = t985;
    *(uint64_t*)0x7fff001fede8 = v12159;

    // 0x1422f65c6: mov ebx, r8d
    *(bytes<0>*)<sym> = t986;

    // 0x1422f65d5: mov ebx, r8d
    *(bytes<0>*)<sym> = t987;

    // 0x1422f65f8: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t988;
    *(uint8_t*)0x7fff001fee46 = t989;
    *(uint8_t*)0x7fff001fee45 = t990;
    *(uint8_t*)0x7fff001fee44 = t991;
    *(uint8_t*)0x7fff001fee43 = t992;
    *(uint8_t*)0x7fff001fee42 = t993;
    *(uint8_t*)0x7fff001fee41 = t994;
    *(uint64_t*)0x7fff001fee40 = v12479;

    // 0x1422f65fb: mov qword ptr [r9 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t995;
    *(uint8_t*)0x7fff001fee4e = t996;
    *(uint8_t*)0x7fff001fee4d = t997;
    *(uint8_t*)0x7fff001fee4c = t998;
    *(uint8_t*)0x7fff001fee4b = t999;
    *(uint8_t*)0x7fff001fee4a = t1000;
    *(uint8_t*)0x7fff001fee49 = t1001;
    *(uint64_t*)0x7fff001fee48 = v11692;

    // 0x1422f6603: mov qword ptr [r9 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t1002;
    *(uint8_t*)0x7fff001fee96 = t1003;
    *(uint8_t*)0x7fff001fee95 = t1004;
    *(uint8_t*)0x7fff001fee94 = t1005;
    *(uint8_t*)0x7fff001fee93 = t1006;
    *(uint8_t*)0x7fff001fee92 = t1007;
    *(uint8_t*)0x7fff001fee91 = t1008;
    *(uint64_t*)0x7fff001fee90 = v12503;

    // 0x1422f660b: mov qword ptr [r9 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t1009;
    *(uint8_t*)0x7fff001feece = t1010;
    *(uint8_t*)0x7fff001feecd = t1011;
    *(uint8_t*)0x7fff001feecc = t1012;
    *(uint8_t*)0x7fff001feecb = t1013;
    *(uint8_t*)0x7fff001feeca = t1014;
    *(uint8_t*)0x7fff001feec9 = t1015;
    *(uint64_t*)0x7fff001feec8 = v12516;

    // 0x1422f6619: mov qword ptr [r9 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t1016;
    *(uint8_t*)0x7fff001feeee = t1017;
    *(uint8_t*)0x7fff001feeed = t1018;
    *(uint8_t*)0x7fff001feeec = t1019;
    *(uint8_t*)0x7fff001feeeb = t1020;
    *(uint8_t*)0x7fff001feeea = t1021;
    *(uint8_t*)0x7fff001feee9 = t1022;
    *(uint64_t*)0x7fff001feee8 = v12529;

    // 0x1422f6624: mov qword ptr [r9 + 0xd8], rsi
    *(uint8_t*)0x7fff001fef1f = t1023;
    *(uint8_t*)0x7fff001fef1e = t1024;
    *(uint8_t*)0x7fff001fef1d = t1025;
    *(uint8_t*)0x7fff001fef1c = t1026;
    *(uint8_t*)0x7fff001fef1b = t1027;
    *(uint8_t*)0x7fff001fef1a = t1028;
    *(uint8_t*)0x7fff001fef19 = t1029;
    *(uint64_t*)0x7fff001fef18 = v12542;

    // 0x1422f662f: mov qword ptr [r9 + 0xe0], rsi
    *(uint8_t*)0x7fff001fef27 = t1030;
    *(uint8_t*)0x7fff001fef26 = t1031;
    *(uint8_t*)0x7fff001fef25 = t1032;
    *(uint8_t*)0x7fff001fef24 = t1033;
    *(uint8_t*)0x7fff001fef23 = t1034;
    *(uint8_t*)0x7fff001fef22 = t1035;
    *(uint8_t*)0x7fff001fef21 = t1036;
    *(uint64_t*)0x7fff001fef20 = v12555;

    // 0x1422f6636: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12188;

    // 0x1422f663d: mov qword ptr [r9 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t1037;
    *(uint8_t*)0x7fff001fef3e = t1038;
    *(uint8_t*)0x7fff001fef3d = t1039;
    *(uint8_t*)0x7fff001fef3c = t1040;
    *(uint8_t*)0x7fff001fef3b = t1041;
    *(uint8_t*)0x7fff001fef3a = t1042;
    *(uint8_t*)0x7fff001fef39 = t1043;
    *(uint64_t*)0x7fff001fef38 = v12239;

    // 0x1422f6644: mov qword ptr [r9 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t1044;
    *(uint8_t*)0x7fff001fef46 = t1045;
    *(uint8_t*)0x7fff001fef45 = t1046;
    *(uint8_t*)0x7fff001fef44 = t1047;
    *(uint8_t*)0x7fff001fef43 = t1048;
    *(uint8_t*)0x7fff001fef42 = t1049;
    *(uint8_t*)0x7fff001fef41 = t1050;
    *(uint64_t*)0x7fff001fef40 = v12304;

    // 0x1422f664b: mov qword ptr [r9 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t1051;
    *(uint8_t*)0x7fff001fef66 = t1052;
    *(uint8_t*)0x7fff001fef65 = t1053;
    *(uint8_t*)0x7fff001fef64 = t1054;
    *(uint8_t*)0x7fff001fef63 = t1055;
    *(uint8_t*)0x7fff001fef62 = t1056;
    *(uint8_t*)0x7fff001fef61 = t1057;
    *(uint64_t*)0x7fff001fef60 = v12329;

    // 0x1422f6652: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1058;
    *(uint8_t*)0x7fff001fef96 = t1059;
    *(uint8_t*)0x7fff001fef95 = t1060;
    *(uint8_t*)0x7fff001fef94 = t1061;
    *(uint8_t*)0x7fff001fef93 = t1062;
    *(uint8_t*)0x7fff001fef92 = t1063;
    *(uint8_t*)0x7fff001fef91 = t1064;
    *(uint64_t*)0x7fff001fef90 = v12353;

    // 0x1422f6659: mov qword ptr [r9 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t1065;
    *(uint8_t*)0x7fff001fef9e = t1066;
    *(uint8_t*)0x7fff001fef9d = t1067;
    *(uint8_t*)0x7fff001fef9c = t1068;
    *(uint8_t*)0x7fff001fef9b = t1069;
    *(uint8_t*)0x7fff001fef9a = t1070;
    *(uint8_t*)0x7fff001fef99 = t1071;
    *(uint64_t*)0x7fff001fef98 = v12414;

    // 0x1422f667a: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12667;

    // 0x1422f66e4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1072;
    *(uint8_t*)0x7fff001fefde = t1073;
    *(uint8_t*)0x7fff001fefdd = t1074;
    *(uint8_t*)0x7fff001fefdc = t1075;
    *(uint8_t*)0x7fff001fefdb = t1076;
    *(uint8_t*)0x7fff001fefda = t1077;
    *(uint8_t*)0x7fff001fefd9 = t1078;
    *(uint64_t*)0x7fff001fefd8 = v12766;

    // 0x1422f671b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1079;
    *(uint8_t*)0x7fff001fefe6 = t1080;
    *(uint8_t*)0x7fff001fefe5 = t1081;
    *(uint8_t*)0x7fff001fefe4 = t1082;
    *(uint8_t*)0x7fff001fefe3 = t1083;
    *(uint8_t*)0x7fff001fefe2 = t1084;
    *(uint8_t*)0x7fff001fefe1 = t1085;
    *(uint64_t*)0x7fff001fefe0 = v12821;

    // 0x1403f87aa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x87;
    *(uint64_t*)0x7fff001fee38 = 0x1403f87af;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t1086;

    // 0x1403f87b7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x87;
    *(uint64_t*)0x7fff001feff8 = 0x1403f87bb;

    // 0x140214b5e: push r15
    *(uint8_t*)0x7fff001feff7 = t1087;
    *(uint8_t*)0x7fff001feff6 = t1088;
    *(uint8_t*)0x7fff001feff5 = t1089;
    *(uint8_t*)0x7fff001feff4 = t1090;
    *(uint8_t*)0x7fff001feff3 = t1091;
    *(uint8_t*)0x7fff001feff2 = t1092;
    *(uint8_t*)0x7fff001feff1 = t1093;
    *(uint64_t*)0x7fff001feff0 = v13062;

    // 0x140214b60: push r14
    *(uint8_t*)0x7fff001fefef = t1094;
    *(uint8_t*)0x7fff001fefee = t1095;
    *(uint8_t*)0x7fff001fefed = t1096;
    *(uint8_t*)0x7fff001fefec = t1097;
    *(uint8_t*)0x7fff001fefeb = t1098;
    *(uint8_t*)0x7fff001fefea = t1099;
    *(uint8_t*)0x7fff001fefe9 = t1100;
    *(uint64_t*)0x7fff001fefe8 = v13037;

    // 0x140214b62: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v13035;

    // 0x140214b64: push rsi
    *(uint8_t*)0x7fff001fefdf = t1101;
    *(uint8_t*)0x7fff001fefde = t1102;
    *(uint8_t*)0x7fff001fefdd = t1103;
    *(uint8_t*)0x7fff001fefdc = t1104;
    *(uint8_t*)0x7fff001fefdb = t1105;
    *(uint8_t*)0x7fff001fefda = t1106;
    *(uint8_t*)0x7fff001fefd9 = t1107;
    *(uint64_t*)0x7fff001fefd8 = v13045;

    // 0x140214b65: push rdi
    *(uint8_t*)0x7fff001fefd7 = t1108;
    *(uint8_t*)0x7fff001fefd6 = t1109;
    *(uint8_t*)0x7fff001fefd5 = t1110;
    *(uint8_t*)0x7fff001fefd4 = t1111;
    *(uint8_t*)0x7fff001fefd3 = t1112;
    *(uint8_t*)0x7fff001fefd2 = t1113;
    *(uint8_t*)0x7fff001fefd1 = t1114;
    *(uint64_t*)0x7fff001fefd0 = v13078;

    // 0x140214b66: push rbx
    *(uint8_t*)0x7fff001fefcf = t1115;
    *(uint8_t*)0x7fff001fefce = t1116;
    *(uint8_t*)0x7fff001fefcd = t1117;
    *(uint8_t*)0x7fff001fefcc = t1118;
    *(uint8_t*)0x7fff001fefcb = t1119;
    *(uint8_t*)0x7fff001fefca = t1120;
    *(uint8_t*)0x7fff001fefc9 = t1121;
    *(uint64_t*)0x7fff001fefc8 = v13076;

    // 0x140214bbc: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140214bf1: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;
```
