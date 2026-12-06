# Devirtualized pseudocode — chain driver_14044e675

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044e675` |
| seed | `0xab5a3a2a981769e2` |
| insns_emulated | `1590` |
| expected_insns | `1403` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1451 |
| raw mem_writes | 1517 |
| stmts after lifting | 2968 |
| constant-only writes before fold | 1438 |
| constant-only writes after fold  | 1438 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 1042 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3786 ^ v3784)
    t2 = (v3788 * v3784)
    t3 = (v3799 >> 0x3c)
    t4 = (v3808 >> 0x20)
    t5 = (v3810 >> (zext<64>(extract<7:0>(v3801)) & 0x3f))
    t6 = (v3826 ^ v3824)
    t7 = (v3828 * v3824)
    t8 = (v3839 >> 0x3c)
    t9 = (v3848 >> 0x20)
   t10 = (v3850 >> (zext<64>(extract<7:0>(v3841)) & 0x3f))
   t11 = (v3817 ^ v3795)
   t12 = (v3864 * v3784)
   t13 = (v3857 ^ v3835)
   t14 = (v3875 * v3824)
   t15 = (v3871 ^ v3882)
   t16 = (v3893 ^ v3886)
   t17 = (v3904 ^ v3902)
   t18 = (v3906 * v3902)
   t19 = (v3917 >> 0x3c)
   t20 = (v3926 >> 0x20)
   t21 = (v3928 >> (zext<64>(extract<7:0>(v3919)) & 0x3f))
   t22 = (v3935 ^ v3913)
   t23 = (v3942 * v3902)
   t24 = (v3949 ^ v3882)
   t25 = (v3960 ^ v3953)
   t26 = (v3962 | v3895)
   t27 = concat(0x0, ((v4010 == 1) ? 0x1 : 0x0))
   t28 = (v4016 ^ v4014)
   t29 = (v4018 * v4014)
   t30 = (v4029 >> 0x3c)
   t31 = (v4038 >> 0x20)
   t32 = (v4040 >> (zext<64>(extract<7:0>(v4031)) & 0x3f))
   t33 = (v4047 ^ v4025)
   t34 = (v4054 * v4014)
   t35 = concat(0x0, (((v4010 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v4061 ^ v3882)
   t37 = concat(0x0, ((v4087 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4094)
   t39 = zext<?>(v4097)
   t40 = (v3782 ^ v4118)
   t41 = (v4120 * v4118)
   t42 = (v4131 >> 0x3c)
   t43 = (v4140 >> 0x20)
   t44 = (v4142 >> (zext<64>(extract<7:0>(v4133)) & 0x3f))
   t45 = (v4149 ^ v4127)
   t46 = (v4156 * v4118)
   t47 = (v4163 ^ v3882)
   t48 = (v4174 - v3774)
   t49 = (v4176 - v4001)
   t50 = (v4192 + v4184)
   t51 = (v4194 * v4105)
   t52 = concat(extract<63:8>(v3882), 0x1)
   t53 = (v4001 + v4202)
   t54 = (v4477 + v3774)
   t55 = (v4487 - v4479)
   t56 = (v4693 - v4202)
   t57 = (v4701 - v4510)
   t58 = (v4717 + v4709)
   t59 = (v4479 + v4269)
   t60 = (v4727 + v4510)
   t61 = (v4743 + v4735)
   t62 = (v4805 * v4807)
   t63 = (v4807 - v4813)
   t64 = (v4823 | v4825)
   t65 = (v4843 * v4815)
   t66 = (v4809 - v4813)
   t67 = (v4850 + v4813)
   t68 = (v4854 - v4850)
   t69 = (v4815 - v4850)
   t70 = (v4862 + v4882)
   t71 = (v4872 - v4882)
   t72 = (v5018 * v4827)
   t73 = -(v5026)
   t74 = (v5038 + v5030)
   t75 = (v5052 - v5026)
   t76 = (v5060 - v5048)
   t77 = (v5076 + v5068)
   t78 = (v5086 + v5026)
   t79 = (v5094 + v5048)
   t80 = (v5110 + v5102)
   t81 = (v5143 + v4167)
   t82 = (v5145 * v4825)
   t83 = (v5171 + v5153)
   t84 = (v5256 * v4827)
   t85 = (v5246 - v5264)
   t86 = (v5276 + v5268)
   t87 = (v5268 - v5286)
   t88 = (v5298 + v5290)
   t89 = (v5328 + v5264)
   t90 = (v5336 + v5286)
   t91 = (v5360 + v5352)
   t92 = (v5362 + v4757)
   t93 = (v5430 ^ v5428)
   t94 = concat(0x0, (((~(v5464) & ~(v5468)) == 1) ? 0x1 : 0x0))
   t95 = (v5495 - v5432)
   t96 = (v5505 + v5497)
   t97 = (v5507 * v5472)
   t98 = (v5432 + v5413)
   t99 = (v5519 + v5515)
  t100 = (v5535 ^ v5428)
  t101 = (v5546 + v5539)
  t102 = (v5556 ^ v5428)
  t103 = concat(0x0, ((v5587 == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, (((~(v5610) & ~(v5614)) == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, (0x1 & (((~(v5610) & ~(v5614)) == 1) ? 0x1 : 0x0)))
  t106 = zext<?>(v6277)
  t107 = zext<?>(v6280)
  t108 = (v5758 | v5593)
  t109 = (v6299 | v5856)
  t110 = (v6306 | v5975)
  t111 = (v6313 | v6281)
  t112 = (v6327 * v6320)
  t113 = (v6333 + v6329)
  t114 = (v6468 ^ v5537)
  t115 = (v6477 - v6470)
  t116 = (v6487 + v6479)
  t117 = (v6489 * v6497)
  t118 = (v6470 + v6503)
  t119 = (v6505 + v6499)
  t120 = (v6521 + v6523)
  t121 = (v6559 ^ v5537)
  t122 = (v6568 - v6561)
  t123 = (v6578 + v6570)
  t124 = (v6580 * v6497)
  t125 = (v6561 + v6503)
  t126 = (v6592 + v6588)
  t127 = (v6621 ^ v5537)
  t128 = (v6630 - v6623)
  t129 = (v6640 + v6632)
  t130 = (v6642 * v6497)
  t131 = (v6623 + v6503)
  t132 = (v6654 + v6650)
  t133 = zext<?>(v6670)
  t134 = zext<?>(v6673)
  t135 = zext<?>(v6681)
  t136 = (v6699 ^ v5537)
  t137 = (v5487 - v6701)
  t138 = (v6716 + v6708)
  t139 = (v6701 + v6503)
  t140 = (v6718 * v6497)
  t141 = (v6726 + v6734)
  t142 = (v6746 ^ v5537)
  t143 = (v6768 + v6748)
  t144 = (v6797 ^ v5537)
  t145 = (v6819 - v6799)
  t146 = (v6835 + v6827)
  t147 = concat(extract<63:8>(v6827), ((v5443 == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v6827), (((v5443 == 1) ? 0x1 : 0x0) | (((~(v5610) & ~(v5614)) == 1) ? 0x1 : 0x0)))
  t149 = zext<?>(v6855)
  t150 = (v6837 * v6856)
  t151 = (v6799 + v6412)
  t152 = (v6870 * v6373)
  t153 = (v6878 ^ v6876)
  t154 = (v6880 * v6876)
  t155 = (v6891 >> 0x3c)
  t156 = (v6900 >> 0x20)
  t157 = (v6902 >> (zext<64>(extract<7:0>(v6893)) & 0x3f))
  t158 = (v6862 + v6858)
  t159 = (v6909 ^ v6887)
  t160 = (v6924 * v6876)
  t161 = (v6939 ^ v6937)
  t162 = (v6941 * v6937)
  t163 = (v6952 >> 0x3c)
  t164 = (v6961 >> 0x20)
  t165 = (v6963 >> (zext<64>(extract<7:0>(v6954)) & 0x3f))
  t166 = (v6970 ^ v6948)
  t167 = (v6986 ^ v6984)
  t168 = (v6988 * v6984)
  t169 = (v6999 >> 0x3c)
  t170 = (v7008 >> 0x20)
  t171 = (v7010 >> (zext<64>(extract<7:0>(v7001)) & 0x3f))
  t172 = (v6977 * v6937)
  t173 = (v7017 ^ v6995)
  t174 = (v7028 * v6984)
  t175 = (v7035 ^ v7024)
  t176 = (v7048 ^ v7046)
  t177 = (v7050 * v7046)
  t178 = (v7061 >> 0x3c)
  t179 = (v7070 >> 0x20)
  t180 = (v7072 >> (zext<64>(extract<7:0>(v7063)) & 0x3f))
  t181 = (v7086 ^ v7039)
  t182 = (v7079 ^ v7057)
  t183 = (v7095 * v7046)
  t184 = (v7102 ^ v7024)
  t185 = (v7113 ^ v7106)
  t186 = (v7122 - v6523)
  t187 = (v6453 + v7124)
  t188 = (v6935 ^ v7024)
  t189 = (v7180 + v7162)
  t190 = (v7115 | v7088)
  t191 = concat(0x0, ((v7202 == 1) ? 0x1 : 0x0))
  t192 = (v6872 ^ v7206)
  t193 = (v7208 * v7206)
  t194 = (v7219 >> 0x3c)
  t195 = (v7228 >> 0x20)
  t196 = (v7230 >> (zext<64>(extract<7:0>(v7221)) & 0x3f))
  t197 = (v7237 ^ v7215)
  t198 = (v7244 * v7206)
  t199 = (v7251 ^ v7024)
  t200 = concat(0x0, ((v7270 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v7276)
  t202 = (v7182 * v7284)
  t203 = zext<?>(v7305)
  t204 = concat(extract<63:8>(v7306), ((((~(v5464) & ~(v5468)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7308)))
  t205 = (v7317 - v7301)
  t206 = zext<?>(v7328)
  t207 = (v7319 * v7329)
  t208 = (v7342 + v7301)
  t209 = (v7504 - v7354)
  t210 = (v7554 + v7506)
  t211 = (v8145 - v7354)
  t212 = (v8163 + v8155)
  t213 = zext<?>(v8177)
  t214 = concat(extract<63:8>(v8178), (extract<7:0>(v7308) & (((~(v5610) & ~(v5614)) == 1) ? 0x1 : 0x0)))
  t215 = (v8234 - v8204)
  t216 = zext<?>(v8245)
  t217 = (v8236 * v8246)
  t218 = (v8359 - v7354)
  t219 = (v8377 - v8259)
  t220 = (v8395 + v8387)
  t221 = (v8461 - v8463)
  t222 = (v8465 * v8473)
  t223 = (v8463 + v8475)
  t224 = (v7497 - v8479)
  t225 = (v8500 + v8492)
  t226 = (v8510 ^ v8180)
  t227 = (v8521 - v8523)
  t228 = (v8525 - v8514)
  t229 = (v8514 + v8523)
  t230 = (v8607 * v7277)
  t231 = (v8609 + v8523)
  t232 = (v8523 - v8463)
  t233 = (v8621 - v8588)
  t234 = (v8629 + v8454)
  t235 = (v8454 - v7354)
  t236 = (v8672 - v8259)
  t237 = (v8711 + v8703)
  t238 = (v8721 + v6360)
  t239 = (v8723 + v8259)
  t240 = (v8713 * v8747)
  t241 = (v8739 + v8749)
  t242 = (v8763 * v8765)
  t243 = (v8767 - v8771)
  t244 = (v8781 * v8773)
  t245 = (v8765 - v8771)
  t246 = (v8771 + v8783)
  t247 = (v8787 - v8783)
  t248 = (v8773 - v8783)
  t249 = (v8873 ^ v8512)
  t250 = (v8884 ^ v8512)
  t251 = (v8893 ^ v8512)
  t252 = (v8902 ^ v8512)
  t253 = concat(extract<63:8>(v8875), ~(extract<7:0>(v8875)))
  t254 = zext<?>(v8925)
  t255 = zext<?>(v8928)
  t256 = (v8929 | v5593)
  t257 = (v8936 | v8943)
  t258 = (v8943 | v8246)
  t259 = (v8871 * v8957)
  t260 = (v8964 + v8855)
  t261 = (v8976 + v8761)
  t262 = (v8978 + 0xded6b)
  t263 = (v9023 + v8533)
  t264 = (v9033 + v8552)
  t265 = (v9043 * v7277)
  t266 = (v9045 + v8976)
  t267 = (v9049 * v9051)
  t268 = (v8957 | v9070)
  t269 = (v9025 * v9086)
  t270 = (v9035 + v9093)
  t271 = (v9116 - v8877)
  t272 = (v9126 + v9118)
  t273 = (v9136 + v8877)
  t274 = (v9128 * v8950)
  t275 = (v9138 + v9146)
  t276 = (v9169 - v8886)
  t277 = (v9179 + v9171)
  t278 = (v9189 + v8886)
  t279 = (v9181 * v9086)
  t280 = (v9191 + v9199)
  t281 = (v9240 * v9232)
  t282 = (v9251 + v9247)
  t283 = (v8895 - v9253)
  t284 = (v9269 + v9261)
  t285 = (v9271 * v9287)
  t286 = (v9279 - v9289)
  t287 = (v9293 - v9247)
  t288 = (v9232 - v9289)
  t289 = (v9309 - v9247)
  t290 = (v9247 + v9325)
  t291 = (v9327 + v9289)
  t292 = (v9349 * v9365)
  t293 = (v9357 + v9367)
  t294 = (v9390 - v9392)
  t295 = (v9402 + v9394)
  t296 = (v9404 * v8950)
  t297 = (v9416 + v9392)
  t298 = (v9418 + v9412)
  t299 = (v9086 * v7143)
  t300 = (v9458 + v9325)
  t301 = (v9483 + v9485)
  t302 = (v9495 - v9487)
  t303 = (v9505 + v9497)
  t304 = (v9531 + v9523)
  t305 = (v9541 - v9487)
  t306 = (v9533 * v9287)
  t307 = (v9557 - v9553)
  t308 = (v9573 + v9565)
  t309 = (v9587 - v9553)
  t310 = (v9611 + v9603)
  t311 = (v9621 + v6360)
  t312 = (v9639 + v9553)
  t313 = (v9663 + v9655)
  t314 = (v9613 * v9365)
  t315 = (v9665 + v9673)
  t316 = (v9045 - v9696)
  t317 = (v9706 + v9698)
  t318 = (v9728 + v9720)
  t319 = (v9752 + v9742)
  t320 = (v9754 * v9551)
  t321 = (v9742 - v9762)
  t322 = (v9774 + v9766)
  t323 = (v9796 + v9788)
  t324 = (v9798 * v9365)
  t325 = (v8613 + v9696)
  t326 = (v9826 + v9762)
  t327 = (v9842 + v9806)
  t328 = (v9858 + v9850)
  t329 = (v9860 + v8980)
  t330 = (v10111 * v10109)
  t331 = (v10117 >> 0x20)
  t332 = (v10126 >> 0x3c)
  t333 = (v10119 >> (zext<64>(extract<7:0>(v10128)) & 0x3f))
  t334 = (v10135 ^ v10113)
  t335 = (v10142 * v10109)
  t336 = (v10149 ^ v10103)
  t337 = (v10160 * v10153)
  t338 = (v10166 ^ v10162)
  t339 = (v10168 * v10101)
  t340 = (v10179 * v10153)
  t341 = -(v10181)
  t342 = (v10197 * v10153)
  t343 = -(v10199)
  t344 = (v10215 * v10153)
  t345 = (v10221 ^ v10103)
  t346 = (v10223 ^ v10217)
  t347 = (v10105 * v10153)
  t348 = (v10257 - v10253)
  t349 = (v10343 * v10341)
  t350 = (v10349 >> 0x20)
  t351 = (v10358 >> 0x3c)
  t352 = (v10351 >> (zext<64>(extract<7:0>(v10360)) & 0x3f))
  t353 = (v10367 ^ v10345)
  t354 = (v10376 * v10341)
  t355 = (v10383 ^ v10337)
  t356 = (v10408 * v10387)
  t357 = -(v10410)
  t358 = (v10426 * v10387)
  t359 = (v10432 ^ v10337)
  t360 = (v10434 ^ v10428)
  t361 = (v10448 * v10387)
  t362 = (v10454 - v10450)
  t363 = (v10520 * v10518)
  t364 = (v10526 >> 0x20)
  t365 = (v10535 >> 0x3c)
  t366 = (v10528 >> (zext<64>(extract<7:0>(v10537)) & 0x3f))
  t367 = (v10544 ^ v10522)
  t368 = (v10551 * v10518)
  t369 = (v10558 ^ v10516)
  t370 = (v10569 * v10562)
  t371 = (v10575 ^ v10571)
  t372 = (v10584 * v10562)
  t373 = (v10590 ^ v10586)
  t374 = (v10599 * v10562)
  t375 = (v10605 ^ v10601)
  t376 = extract<63:56>(v2048)
  t377 = extract<55:48>(v2048)
  t378 = extract<47:40>(v2048)
  t379 = extract<39:32>(v2048)
  t380 = extract<31:24>(v2048)
  t381 = extract<23:16>(v2048)
  t382 = extract<15:8>(v2048)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2054)
  t391 = extract<55:48>(v2054)
  t392 = extract<47:40>(v2054)
  t393 = extract<39:32>(v2054)
  t394 = extract<31:24>(v2054)
  t395 = extract<23:16>(v2054)
  t396 = extract<15:8>(v2054)
  t397 = extract<63:56>(v2058)
  t398 = extract<55:48>(v2058)
  t399 = extract<47:40>(v2058)
  t400 = extract<39:32>(v2058)
  t401 = extract<31:24>(v2058)
  t402 = extract<23:16>(v2058)
  t403 = extract<15:8>(v2058)
  t404 = extract<63:56>(v2056)
  t405 = extract<55:48>(v2056)
  t406 = extract<47:40>(v2056)
  t407 = extract<39:32>(v2056)
  t408 = extract<31:24>(v2056)
  t409 = extract<23:16>(v2056)
  t410 = extract<15:8>(v2056)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2053)
  t419 = extract<55:48>(v2053)
  t420 = extract<47:40>(v2053)
  t421 = extract<39:32>(v2053)
  t422 = extract<31:24>(v2053)
  t423 = extract<23:16>(v2053)
  t424 = extract<15:8>(v2053)
  t425 = extract<63:56>(v2055)
  t426 = extract<55:48>(v2055)
  t427 = extract<47:40>(v2055)
  t428 = extract<39:32>(v2055)
  t429 = extract<31:24>(v2055)
  t430 = extract<23:16>(v2055)
  t431 = extract<15:8>(v2055)
  t432 = extract<63:56>(v2057)
  t433 = extract<55:48>(v2057)
  t434 = extract<47:40>(v2057)
  t435 = extract<39:32>(v2057)
  t436 = extract<31:24>(v2057)
  t437 = extract<23:16>(v2057)
  t438 = extract<15:8>(v2057)
  t439 = extract<63:56>(v2403)
  t440 = extract<55:48>(v2403)
  t441 = extract<47:40>(v2403)
  t442 = extract<39:32>(v2403)
  t443 = extract<31:24>(v2403)
  t444 = extract<23:16>(v2403)
  t445 = extract<15:8>(v2403)
  t446 = extract<63:56>(v2059)
  t447 = extract<55:48>(v2059)
  t448 = extract<47:40>(v2059)
  t449 = extract<39:32>(v2059)
  t450 = extract<31:24>(v2059)
  t451 = extract<23:16>(v2059)
  t452 = extract<15:8>(v2059)
  t453 = extract<63:56>(v2049)
  t454 = extract<55:48>(v2049)
  t455 = extract<47:40>(v2049)
  t456 = extract<39:32>(v2049)
  t457 = extract<31:24>(v2049)
  t458 = extract<23:16>(v2049)
  t459 = extract<15:8>(v2049)
  t460 = (v4072 - v4079)
  t461 = (((v4010 == 1) ? 0x1 : 0x0) & 0x1)
  t462 = zext<?>(v4093)
  t463 = (extract<31:0>(v4091) & v4094)
  t464 = extract<63:56>(v4098)
  t465 = extract<55:48>(v4098)
  t466 = extract<47:40>(v4098)
  t467 = extract<39:32>(v4098)
  t468 = extract<31:24>(v4097)
  t469 = extract<23:16>(v4097)
  t470 = extract<15:8>(v4097)
  t471 = extract<63:56>(v4282)
  t472 = extract<55:48>(v4282)
  t473 = extract<47:40>(v4282)
  t474 = extract<39:32>(v4282)
  t475 = extract<31:24>(v4282)
  t476 = extract<23:16>(v4282)
  t477 = extract<15:8>(v4282)
  t478 = extract<63:56>(v4295)
  t479 = extract<55:48>(v4295)
  t480 = extract<47:40>(v4295)
  t481 = extract<39:32>(v4295)
  t482 = extract<31:24>(v4295)
  t483 = extract<23:16>(v4295)
  t484 = extract<15:8>(v4295)
  t485 = extract<63:56>(v4757)
  t486 = extract<55:48>(v4757)
  t487 = extract<47:40>(v4757)
  t488 = extract<39:32>(v4757)
  t489 = extract<31:24>(v4757)
  t490 = extract<23:16>(v4757)
  t491 = extract<15:8>(v4757)
  t492 = extract<63:56>(v4906)
  t493 = extract<55:48>(v4906)
  t494 = extract<47:40>(v4906)
  t495 = extract<39:32>(v4906)
  t496 = extract<31:24>(v4906)
  t497 = extract<23:16>(v4906)
  t498 = extract<15:8>(v4906)
  t499 = extract<63:56>(v5124)
  t500 = extract<55:48>(v5124)
  t501 = extract<47:40>(v5124)
  t502 = extract<39:32>(v5124)
  t503 = extract<31:24>(v5124)
  t504 = extract<23:16>(v5124)
  t505 = extract<15:8>(v5124)
  t506 = extract<63:56>(v5179)
  t507 = extract<55:48>(v5179)
  t508 = extract<47:40>(v5179)
  t509 = extract<39:32>(v5179)
  t510 = extract<31:24>(v5179)
  t511 = extract<23:16>(v5179)
  t512 = extract<15:8>(v5179)
  t513 = extract<63:56>(v5386)
  t514 = extract<55:48>(v5386)
  t515 = extract<47:40>(v5386)
  t516 = extract<39:32>(v5386)
  t517 = extract<31:24>(v5386)
  t518 = extract<23:16>(v5386)
  t519 = extract<15:8>(v5386)
  t520 = (v5428 - v5439)
  t521 = (v5428 - v5453)
  t522 = extract<63:56>(v5558)
  t523 = extract<55:48>(v5558)
  t524 = extract<47:40>(v5558)
  t525 = extract<39:32>(v5558)
  t526 = extract<31:24>(v5558)
  t527 = extract<23:16>(v5558)
  t528 = extract<15:8>(v5558)
  t529 = (v5428 - v5576)
  t530 = (v5428 - v5606)
  t531 = (0x1 & (((~(v5610) & ~(v5614)) == 1) ? 0x1 : 0x0))
  t532 = zext<?>(v6276)
  t533 = (0x1 & v6277)
  t534 = extract<63:56>(v6281)
  t535 = extract<55:48>(v6281)
  t536 = extract<47:40>(v6281)
  t537 = extract<39:32>(v6281)
  t538 = extract<31:24>(v6280)
  t539 = extract<23:16>(v6280)
  t540 = extract<15:8>(v6280)
  t541 = extract<63:56>(v6360)
  t542 = extract<55:48>(v6360)
  t543 = extract<47:40>(v6360)
  t544 = extract<39:32>(v6360)
  t545 = extract<31:24>(v6360)
  t546 = extract<23:16>(v6360)
  t547 = extract<15:8>(v6360)
  t548 = extract<63:56>(v6373)
  t549 = extract<55:48>(v6373)
  t550 = extract<47:40>(v6373)
  t551 = extract<39:32>(v6373)
  t552 = extract<31:24>(v6373)
  t553 = extract<23:16>(v6373)
  t554 = extract<15:8>(v6373)
  t555 = extract<63:56>(v6386)
  t556 = extract<55:48>(v6386)
  t557 = extract<47:40>(v6386)
  t558 = extract<39:32>(v6386)
  t559 = extract<31:24>(v6386)
  t560 = extract<23:16>(v6386)
  t561 = extract<15:8>(v6386)
  t562 = extract<63:56>(v6399)
  t563 = extract<55:48>(v6399)
  t564 = extract<47:40>(v6399)
  t565 = extract<39:32>(v6399)
  t566 = extract<31:24>(v6399)
  t567 = extract<23:16>(v6399)
  t568 = extract<15:8>(v6399)
  t569 = extract<63:56>(v6414)
  t570 = extract<55:48>(v6414)
  t571 = extract<47:40>(v6414)
  t572 = extract<39:32>(v6414)
  t573 = extract<31:24>(v6414)
  t574 = extract<23:16>(v6414)
  t575 = extract<15:8>(v6414)
  t576 = extract<63:56>(v6427)
  t577 = extract<55:48>(v6427)
  t578 = extract<47:40>(v6427)
  t579 = extract<39:32>(v6427)
  t580 = extract<31:24>(v6427)
  t581 = extract<23:16>(v6427)
  t582 = extract<15:8>(v6427)
  t583 = extract<63:56>(v6440)
  t584 = extract<55:48>(v6440)
  t585 = extract<47:40>(v6440)
  t586 = extract<39:32>(v6440)
  t587 = extract<31:24>(v6440)
  t588 = extract<23:16>(v6440)
  t589 = extract<15:8>(v6440)
  t590 = extract<63:56>(v5548)
  t591 = extract<55:48>(v5548)
  t592 = extract<47:40>(v5548)
  t593 = extract<39:32>(v5548)
  t594 = extract<31:24>(v5548)
  t595 = extract<23:16>(v5548)
  t596 = extract<15:8>(v5548)
  t597 = extract<63:56>(v6525)
  t598 = extract<55:48>(v6525)
  t599 = extract<47:40>(v6525)
  t600 = extract<39:32>(v6525)
  t601 = extract<31:24>(v6525)
  t602 = extract<23:16>(v6525)
  t603 = extract<15:8>(v6525)
  t604 = extract<63:56>(v6546)
  t605 = extract<55:48>(v6546)
  t606 = extract<47:40>(v6546)
  t607 = extract<39:32>(v6546)
  t608 = extract<31:24>(v6546)
  t609 = extract<23:16>(v6546)
  t610 = extract<15:8>(v6546)
  t611 = extract<31:0>(v5537)
  t612 = (v6670 ^ 0xe71dfcb7)
  t613 = (v6673 + 0xd3e8c2b8)
  t614 = extract<31:24>(v6681)
  t615 = extract<23:16>(v6681)
  t616 = extract<15:8>(v6681)
  t617 = extract<7:0>(v6681)
  t618 = extract<63:56>(v5537)
  t619 = extract<55:48>(v5537)
  t620 = extract<47:40>(v5537)
  t621 = extract<39:32>(v5537)
  t622 = extract<31:24>(v5537)
  t623 = extract<23:16>(v5537)
  t624 = extract<15:8>(v5537)
  t625 = extract<63:56>(v6776)
  t626 = extract<55:48>(v6776)
  t627 = extract<47:40>(v6776)
  t628 = extract<39:32>(v6776)
  t629 = extract<31:24>(v6776)
  t630 = extract<23:16>(v6776)
  t631 = extract<15:8>(v6776)
  t632 = (((v5443 == 1) ? 0x1 : 0x0) | (((~(v5610) & ~(v5614)) == 1) ? 0x1 : 0x0))
  t633 = zext<?>(v6854)
  t634 = extract<63:56>(v7124)
  t635 = extract<55:48>(v7124)
  t636 = extract<47:40>(v7124)
  t637 = extract<39:32>(v7124)
  t638 = extract<31:24>(v7124)
  t639 = extract<23:16>(v7124)
  t640 = extract<15:8>(v7124)
  t641 = extract<63:56>(v7143)
  t642 = extract<55:48>(v7143)
  t643 = extract<47:40>(v7143)
  t644 = extract<39:32>(v7143)
  t645 = extract<31:24>(v7143)
  t646 = extract<23:16>(v7143)
  t647 = extract<15:8>(v7143)
  t648 = extract<63:56>(v7162)
  t649 = extract<55:48>(v7162)
  t650 = extract<47:40>(v7162)
  t651 = extract<39:32>(v7162)
  t652 = extract<31:24>(v7162)
  t653 = extract<23:16>(v7162)
  t654 = extract<15:8>(v7162)
  t655 = (v7255 - v7262)
  t656 = (extract<31:0>(v7274) & extract<31:0>(v7204))
  t657 = extract<63:56>(v7277)
  t658 = extract<55:48>(v7277)
  t659 = extract<47:40>(v7277)
  t660 = extract<39:32>(v7277)
  t661 = extract<31:24>(v7276)
  t662 = extract<23:16>(v7276)
  t663 = extract<15:8>(v7276)
  t664 = extract<31:0>(v6497)
  t665 = ((((~(v5464) & ~(v5468)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7308))
  t666 = zext<?>(v7327)
  t667 = extract<63:56>(v7329)
  t668 = extract<55:48>(v7329)
  t669 = extract<47:40>(v7329)
  t670 = extract<39:32>(v7329)
  t671 = extract<31:24>(v7328)
  t672 = extract<23:16>(v7328)
  t673 = extract<15:8>(v7328)
  t674 = extract<31:0>(v7308)
  t675 = extract<63:56>(v8204)
  t676 = extract<55:48>(v8204)
  t677 = extract<47:40>(v8204)
  t678 = extract<39:32>(v8204)
  t679 = extract<31:24>(v8204)
  t680 = extract<23:16>(v8204)
  t681 = extract<15:8>(v8204)
  t682 = extract<63:56>(v7354)
  t683 = extract<55:48>(v7354)
  t684 = extract<47:40>(v7354)
  t685 = extract<39:32>(v7354)
  t686 = extract<31:24>(v7354)
  t687 = extract<23:16>(v7354)
  t688 = extract<15:8>(v7354)
  t689 = (extract<7:0>(v7308) & (((~(v5610) & ~(v5614)) == 1) ? 0x1 : 0x0))
  t690 = zext<?>(v8244)
  t691 = extract<63:56>(v8246)
  t692 = extract<55:48>(v8246)
  t693 = extract<47:40>(v8246)
  t694 = extract<39:32>(v8246)
  t695 = extract<31:24>(v8245)
  t696 = extract<23:16>(v8245)
  t697 = extract<15:8>(v8245)
  t698 = extract<63:56>(v8479)
  t699 = extract<55:48>(v8479)
  t700 = extract<47:40>(v8479)
  t701 = extract<39:32>(v8479)
  t702 = extract<31:24>(v8479)
  t703 = extract<23:16>(v8479)
  t704 = extract<15:8>(v8479)
  t705 = extract<63:56>(v8533)
  t706 = extract<55:48>(v8533)
  t707 = extract<47:40>(v8533)
  t708 = extract<39:32>(v8533)
  t709 = extract<31:24>(v8533)
  t710 = extract<23:16>(v8533)
  t711 = extract<15:8>(v8533)
  t712 = extract<63:56>(v8552)
  t713 = extract<55:48>(v8552)
  t714 = extract<47:40>(v8552)
  t715 = extract<39:32>(v8552)
  t716 = extract<31:24>(v8552)
  t717 = extract<23:16>(v8552)
  t718 = extract<15:8>(v8552)
  t719 = extract<63:56>(v8588)
  t720 = extract<55:48>(v8588)
  t721 = extract<47:40>(v8588)
  t722 = extract<39:32>(v8588)
  t723 = extract<31:24>(v8588)
  t724 = extract<23:16>(v8588)
  t725 = extract<15:8>(v8588)
  t726 = extract<63:56>(v8629)
  t727 = extract<55:48>(v8629)
  t728 = extract<47:40>(v8629)
  t729 = extract<39:32>(v8629)
  t730 = extract<31:24>(v8629)
  t731 = extract<23:16>(v8629)
  t732 = extract<15:8>(v8629)
  t733 = extract<63:56>(v8904)
  t734 = extract<55:48>(v8904)
  t735 = extract<47:40>(v8904)
  t736 = extract<39:32>(v8904)
  t737 = extract<31:24>(v8904)
  t738 = extract<23:16>(v8904)
  t739 = extract<15:8>(v8904)
  t740 = ~(extract<7:0>(v8875))
  t741 = zext<?>(v8924)
  t742 = (v8925 & 0x1)
  t743 = extract<63:56>(v8980)
  t744 = extract<55:48>(v8980)
  t745 = extract<47:40>(v8980)
  t746 = extract<39:32>(v8980)
  t747 = extract<31:24>(v8980)
  t748 = extract<23:16>(v8980)
  t749 = extract<15:8>(v8980)
  t750 = extract<63:56>(v8968)
  t751 = extract<55:48>(v8968)
  t752 = extract<47:40>(v8968)
  t753 = extract<39:32>(v8968)
  t754 = extract<31:24>(v8968)
  t755 = extract<23:16>(v8968)
  t756 = extract<15:8>(v8968)
  t757 = extract<63:56>(v9053)
  t758 = extract<55:48>(v9053)
  t759 = extract<47:40>(v9053)
  t760 = extract<39:32>(v9053)
  t761 = extract<31:24>(v9053)
  t762 = extract<23:16>(v9053)
  t763 = extract<15:8>(v9053)
  t764 = extract<63:56>(v9097)
  t765 = extract<55:48>(v9097)
  t766 = extract<47:40>(v9097)
  t767 = extract<39:32>(v9097)
  t768 = extract<31:24>(v9097)
  t769 = extract<23:16>(v9097)
  t770 = extract<15:8>(v9097)
  t771 = extract<63:56>(v9150)
  t772 = extract<55:48>(v9150)
  t773 = extract<47:40>(v9150)
  t774 = extract<39:32>(v9150)
  t775 = extract<31:24>(v9150)
  t776 = extract<23:16>(v9150)
  t777 = extract<15:8>(v9150)
  t778 = extract<63:56>(v9203)
  t779 = extract<55:48>(v9203)
  t780 = extract<47:40>(v9203)
  t781 = extract<39:32>(v9203)
  t782 = extract<31:24>(v9203)
  t783 = extract<23:16>(v9203)
  t784 = extract<15:8>(v9203)
  t785 = extract<63:56>(v9371)
  t786 = extract<55:48>(v9371)
  t787 = extract<47:40>(v9371)
  t788 = extract<39:32>(v9371)
  t789 = extract<31:24>(v9371)
  t790 = extract<23:16>(v9371)
  t791 = extract<15:8>(v9371)
  t792 = extract<63:56>(v9426)
  t793 = extract<55:48>(v9426)
  t794 = extract<47:40>(v9426)
  t795 = extract<39:32>(v9426)
  t796 = extract<31:24>(v9426)
  t797 = extract<23:16>(v9426)
  t798 = extract<15:8>(v9426)
  t799 = extract<63:56>(v9462)
  t800 = extract<55:48>(v9462)
  t801 = extract<47:40>(v9462)
  t802 = extract<39:32>(v9462)
  t803 = extract<31:24>(v9462)
  t804 = extract<23:16>(v9462)
  t805 = extract<15:8>(v9462)
  t806 = extract<63:56>(v9677)
  t807 = extract<55:48>(v9677)
  t808 = extract<47:40>(v9677)
  t809 = extract<39:32>(v9677)
  t810 = extract<31:24>(v9677)
  t811 = extract<23:16>(v9677)
  t812 = extract<15:8>(v9677)
  t813 = extract<63:56>(v9938)
  t814 = extract<55:48>(v9938)
  t815 = extract<47:40>(v9938)
  t816 = extract<39:32>(v9938)
  t817 = extract<31:24>(v9938)
  t818 = extract<23:16>(v9938)
  t819 = extract<15:8>(v9938)
  t820 = extract<63:56>(v9914)
  t821 = extract<55:48>(v9914)
  t822 = extract<47:40>(v9914)
  t823 = extract<39:32>(v9914)
  t824 = extract<31:24>(v9914)
  t825 = extract<23:16>(v9914)
  t826 = extract<15:8>(v9914)
  t827 = extract<63:56>(v9936)
  t828 = extract<55:48>(v9936)
  t829 = extract<47:40>(v9936)
  t830 = extract<39:32>(v9936)
  t831 = extract<31:24>(v9936)
  t832 = extract<23:16>(v9936)
  t833 = extract<15:8>(v9936)
  t834 = extract<63:56>(v9922)
  t835 = extract<55:48>(v9922)
  t836 = extract<47:40>(v9922)
  t837 = extract<39:32>(v9922)
  t838 = extract<31:24>(v9922)
  t839 = extract<23:16>(v9922)
  t840 = extract<15:8>(v9922)
  t841 = extract<63:56>(v9954)
  t842 = extract<55:48>(v9954)
  t843 = extract<47:40>(v9954)
  t844 = extract<39:32>(v9954)
  t845 = extract<31:24>(v9954)
  t846 = extract<23:16>(v9954)
  t847 = extract<15:8>(v9954)
  t848 = extract<63:56>(v9944)
  t849 = extract<55:48>(v9944)
  t850 = extract<47:40>(v9944)
  t851 = extract<39:32>(v9944)
  t852 = extract<31:24>(v9944)
  t853 = extract<23:16>(v9944)
  t854 = extract<15:8>(v9944)
  t855 = extract<63:56>(v9952)
  t856 = extract<55:48>(v9952)
  t857 = extract<47:40>(v9952)
  t858 = extract<39:32>(v9952)
  t859 = extract<31:24>(v9952)
  t860 = extract<23:16>(v9952)
  t861 = extract<15:8>(v9952)
  t862 = extract<63:56>(v9958)
  t863 = extract<55:48>(v9958)
  t864 = extract<47:40>(v9958)
  t865 = extract<39:32>(v9958)
  t866 = extract<31:24>(v9958)
  t867 = extract<23:16>(v9958)
  t868 = extract<15:8>(v9958)
  t869 = extract<63:56>(v10175)
  t870 = extract<55:48>(v10175)
  t871 = extract<47:40>(v10175)
  t872 = extract<39:32>(v10175)
  t873 = extract<31:24>(v10175)
  t874 = extract<23:16>(v10175)
  t875 = extract<15:8>(v10175)
  t876 = extract<63:56>(v10086)
  t877 = extract<55:48>(v10086)
  t878 = extract<47:40>(v10086)
  t879 = extract<39:32>(v10086)
  t880 = extract<31:24>(v10086)
  t881 = extract<23:16>(v10086)
  t882 = extract<15:8>(v10086)
  t883 = extract<63:56>(v10084)
  t884 = extract<55:48>(v10084)
  t885 = extract<47:40>(v10084)
  t886 = extract<39:32>(v10084)
  t887 = extract<31:24>(v10084)
  t888 = extract<23:16>(v10084)
  t889 = extract<15:8>(v10084)
  t890 = extract<63:56>(v10103)
  t891 = extract<55:48>(v10103)
  t892 = extract<47:40>(v10103)
  t893 = extract<39:32>(v10103)
  t894 = extract<31:24>(v10103)
  t895 = extract<23:16>(v10103)
  t896 = extract<15:8>(v10103)
  t897 = extract<63:56>(v10337)
  t898 = extract<55:48>(v10337)
  t899 = extract<47:40>(v10337)
  t900 = extract<39:32>(v10337)
  t901 = extract<31:24>(v10337)
  t902 = extract<23:16>(v10337)
  t903 = extract<15:8>(v10337)
  t904 = extract<63:56>(v10387)
  t905 = extract<55:48>(v10387)
  t906 = extract<47:40>(v10387)
  t907 = extract<39:32>(v10387)
  t908 = extract<31:24>(v10387)
  t909 = extract<23:16>(v10387)
  t910 = extract<15:8>(v10387)
  t911 = (v10592 & v10577)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140247861: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416f43b8: mov rbp, rsp
    rbp = v2770;

    // 0x1416f43c2: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1416f43ce: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1416f43d6: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1416f444c: imul rsi, rdx
    rsi = v2903;

    // 0x1416f447e: mov r8, r13
    r8 = v2805;

    // 0x1416f4481: xor r8, rdx
    r8 = v2961;

    // 0x1416f4488: mov rcx, r8
    rcx = v2972;

    // 0x1416f448f: mov rdi, r8
    rdi = v2972;

    // 0x1416f44a6: mov r9, r13
    r9 = v2805;

    // 0x1416f44a9: xor r9, r8
    r9 = v3008;

    // 0x1416f44b0: mov rcx, r9
    rcx = v3019;

    // 0x1416f44b7: mov r11, r9
    r11 = v3019;

    // 0x1416f44cc: mov rbx, r11
    rbx = v3059;

    // 0x1416f44d9: mov r8, r13
    r8 = v2805;

    // 0x1416f44dc: xor r8, rdx
    r8 = v3065;

    // 0x1416f44e3: mov rcx, r8
    rcx = v3076;

    // 0x1416f44ea: mov r9, r8
    r9 = v3076;

    // 0x1416f44f1: shr r9, cl
    r9 = v3091;

    // 0x1416f4515: mov r9, r13
    r9 = v2805;

    // 0x1416f4518: xor r9, rdx
    r9 = v3132;

    // 0x1416f451f: mov rcx, r9
    rcx = v3143;

    // 0x1416f4526: mov r11, r9
    r11 = v3143;

    // 0x1416f456d: mov r9, r13
    r9 = v2805;

    // 0x1416f4570: xor r9, r8
    r9 = v3243;

    // 0x1416f4577: mov rcx, r9
    rcx = v3254;

    // 0x1416f457e: mov r11, r9
    r11 = v3254;

    // 0x1416f45a9: mov r14, rcx
    r14 = v3315;

    // 0x1416f45ba: mov r9, r13
    r9 = v2805;

    // 0x1416f45bd: xor r9, r8
    r9 = v3335;

    // 0x1416f45c4: mov rcx, r9
    rcx = v3346;

    // 0x1416f45cb: mov rdi, r9
    rdi = v3346;

    // 0x1416f45e2: mov rbx, r13
    rbx = v2805;

    // 0x1416f45e5: xor rbx, r11
    rbx = v3382;

    // 0x1416f45ec: mov rcx, rbx
    rcx = v3393;

    // 0x1416f45f3: mov r9, rbx
    r9 = v3393;

    // 0x1416f4615: mov r11, r13
    r11 = v2805;

    // 0x1416f4618: xor r11, r8
    r11 = v3444;

    // 0x1416f461f: mov rcx, r11
    rcx = v3455;

    // 0x1416f4626: mov rbx, r11
    rbx = v3455;

    // 0x1416f466c: sub r8, rdx
    r8 = v3544;

    // 0x1416f466f: imul r8, r11
    r8 = v3546;

    // 0x1416f4683: mov r11, r13
    r11 = v2805;

    // 0x1416f4686: xor r11, r9
    r11 = v3567;

    // 0x1416f468d: mov rcx, r11
    rcx = v3578;

    // 0x1416f4694: mov r14, r11
    r14 = v3578;

    // 0x1416f46be: mov rbx, r9
    rbx = v3649;

    // 0x1416f46ce: mov r11, r13
    r11 = v2805;

    // 0x1416f46d1: xor r11, r9
    r11 = v3655;

    // 0x1416f46d8: mov rcx, r11
    rcx = v3666;

    // 0x1416f46df: mov r14, r11
    r14 = v3666;

    // 0x1416f46fd: add r8, rdx
    r8 = v3554;

    // 0x1416f4700: mov rax, r14
    rax = v3724;

    // 0x1416f4717: add r11, r8
    r11 = v3742;

    // 0x1416f471a: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1416f472c: mov r8, rax
    r8 = v3782;

    // 0x1416f472f: xor r8, rdi
    r8 = t1;

    // 0x1416f4732: imul r8, rdi
    r8 = t2;

    // 0x1416f4736: mov rcx, r8
    rcx = v3795;

    // 0x1416f4739: shr rcx, 0x3c
    rcx = t3;

    // 0x1416f473d: mov rdx, r8
    rdx = v3795;

    // 0x1416f4740: shr rdx, 0x20
    rdx = t4;

    // 0x1416f4744: shr rdx, cl
    rdx = t5;

    // 0x1416f4751: mov r14, rax
    r14 = v3782;

    // 0x1416f4754: xor r14, rbx
    r14 = t6;

    // 0x1416f4757: imul r14, rbx
    r14 = t7;

    // 0x1416f475b: mov rcx, r14
    rcx = v3835;

    // 0x1416f475e: shr rcx, 0x3c
    rcx = t8;

    // 0x1416f4762: mov r9, r14
    r9 = v3835;

    // 0x1416f4765: shr r9, 0x20
    r9 = t9;

    // 0x1416f4769: shr r9, cl
    r9 = t10;

    // 0x1416f476c: xor rdx, r8
    rdx = t11;

    // 0x1416f476f: imul rdx, rdi
    rdx = t12;

    // 0x1416f4773: xor r9, r14
    r9 = t13;

    // 0x1416f4776: imul r9, rbx
    r9 = t14;

    // 0x1416f477a: xor rdx, r9
    rdx = t15;

    // 0x1416f4787: xor rdi, rdx
    rdi = t16;

    // 0x1416f4794: mov r8, rax
    r8 = v3782;

    // 0x1416f4797: xor r8, rdx
    r8 = t17;

    // 0x1416f479a: imul r8, rdx
    r8 = t18;

    // 0x1416f479e: mov rcx, r8
    rcx = v3913;

    // 0x1416f47a1: shr rcx, 0x3c
    rcx = t19;

    // 0x1416f47a5: mov rbx, r8
    rbx = v3913;

    // 0x1416f47a8: shr rbx, 0x20
    rbx = t20;

    // 0x1416f47ac: shr rbx, cl
    rbx = t21;

    // 0x1416f47af: xor rbx, r8
    rbx = t22;

    // 0x1416f47b2: imul rbx, rdx
    rbx = t23;

    // 0x1416f47b6: xor rbx, r9
    rbx = t24;

    // 0x1416f47c3: xor rcx, rbx
    rcx = t25;

    // 0x1416f47e0: imul r14, rdx
    r14 = v3980;

    // 0x1416f47e4: or rcx, rdi
    rcx = t26;

    // 0x1416f47e7: sete dl
    rdx = t27;

    // 0x1416f47f4: mov r8, rax
    r8 = v3782;

    // 0x1416f47f7: xor r8, rdi
    r8 = t28;

    // 0x1416f47fa: imul r8, rdi
    r8 = t29;

    // 0x1416f47fe: mov rcx, r8
    rcx = v4025;

    // 0x1416f4801: shr rcx, 0x3c
    rcx = t30;

    // 0x1416f4805: mov rbx, r8
    rbx = v4025;

    // 0x1416f4808: shr rbx, 0x20
    rbx = t31;

    // 0x1416f480c: shr rbx, cl
    rbx = t32;

    // 0x1416f480f: xor rbx, r8
    rbx = t33;

    // 0x1416f4812: imul rbx, rdi
    rbx = t34;

    // 0x1416f4816: and dl, r10b
    rdx = t35;

    // 0x1416f4819: xor rbx, r9
    rbx = t36;

    // 0x1416f482e: sete dil
    rdi = t37;

    // 0x1416f4832: movzx ecx, dl
    rcx = t38;

    // 0x1416f4835: and edi, ecx
    rdi = t39;

    // 0x1416f4837: mov r10, rdi
    r10 = v4098;

    // 0x1416f4848: xor rax, rdx
    rax = t40;

    // 0x1416f484b: imul rax, rdx
    rax = t41;

    // 0x1416f484f: mov rcx, rax
    rcx = v4127;

    // 0x1416f4852: shr rcx, 0x3c
    rcx = t42;

    // 0x1416f4856: mov r8, rax
    r8 = v4127;

    // 0x1416f4859: shr r8, 0x20
    r8 = t43;

    // 0x1416f485d: shr r8, cl
    r8 = t44;

    // 0x1416f4860: xor r8, rax
    r8 = t45;

    // 0x1416f4863: imul r8, rdx
    r8 = t46;

    // 0x1416f4867: xor r8, r9
    r8 = t47;

    // 0x1416f486a: mov rax, r8
    rax = v4167;

    // 0x1416f486d: sub rax, r11
    rax = t48;

    // 0x1416f4870: sub rax, r14
    rax = t49;

    // 0x1416f487d: add rdi, rax
    rdi = t50;

    // 0x1416f4880: imul rdi, r10
    rdi = t51;

    // 0x1416f4895: seta r9b
    r9 = t52;

    // 0x1416f48a3: mov rbx, r13
    rbx = v2805;

    // 0x1416f48a6: xor rbx, rax
    rbx = v4229;

    // 0x1416f48ad: mov rcx, rbx
    rcx = v4240;

    // 0x1416f48b4: mov rdx, rbx
    rdx = v4240;

    // 0x1416f48be: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1416f48c6: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1416f48cf: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1416f48e5: mov r10, qword ptr [rbp - 8]
    r10 = v2942;

    // 0x1416f48fe: mov rbx, r13
    rbx = v2805;

    // 0x1416f4901: xor rbx, rsi
    rbx = v4334;

    // 0x1416f4908: mov rcx, rbx
    rcx = v4345;

    // 0x1416f490f: mov rax, rbx
    rax = v4345;

    // 0x1416f493a: mov r10, r13
    r10 = v2805;

    // 0x1416f493d: xor r10, rdx
    r10 = v4401;

    // 0x1416f4944: mov rcx, r10
    rcx = v4412;

    // 0x1416f494b: mov rsi, r10
    rsi = v4412;

    // 0x1416f4972: lea rdx, [r14 + rdi]
    rdx = t53;

    // 0x1416f4976: add rdx, r11
    rdx = t54;

    // 0x1416f4983: sub rsi, rdx
    rsi = t55;

    // 0x1416f498e: imul rsi, r10
    rsi = v4489;

    // 0x1416f49a7: mov r12, r13
    r12 = v2805;

    // 0x1416f49aa: xor r12, rbx
    r12 = v4523;

    // 0x1416f49b1: mov rcx, r12
    rcx = v4545;

    // 0x1416f49b8: mov r15, r12
    r15 = v4545;

    // 0x1416f49f1: xor r13, r10
    r13 = v4627;

    // 0x1416f49f8: mov rcx, r13
    rcx = v4636;

    // 0x1416f49ff: mov r9, r13
    r9 = v4636;

    // 0x1416f4a13: mov rax, r9
    rax = v4676;

    // 0x1416f4a1c: sub rax, rdi
    rax = t56;

    // 0x1416f4a1f: sub rax, rsi
    rax = t57;

    // 0x1416f4a2c: add rdi, rax
    rdi = t58;

    // 0x1416f4a2f: add rdx, qword ptr [rbp - 0x10]
    rdx = t59;

    // 0x1416f4a33: add rdx, rsi
    rdx = t60;

    // 0x1416f4a40: add r13, rdx
    r13 = t61;

    // 0x1416f4a47: add r13, rdi
    r13 = v4745;

    // 0x1416f4a58: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x1416f4a67: or rax, qword ptr [rbp - 0x78]
    rax = v2861;

    // 0x1416f4a75: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4282;

    // 0x1416f4a79: imul rsi, rdi
    rsi = t62;

    // 0x1416f4a7d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4295;

    // 0x1416f4a81: sub rdi, rcx
    rdi = t63;

    // 0x1416f4a84: mov r15, qword ptr [rbp - 0x50]
    r15 = v3988;

    // 0x1416f4a88: mov r11, qword ptr [rbp - 0x48]
    r11 = v4098;

    // 0x1416f4a8c: or r15, r11
    r15 = t64;

    // 0x1416f4a8f: mov r14, qword ptr [rbp - 0x18]
    r14 = v3695;

    // 0x1416f4a93: or rax, r14
    rax = v4834;

    // 0x1416f4a96: or rax, r15
    rax = v4827;

    // 0x1416f4a99: imul rax, rdi
    rax = t65;

    // 0x1416f4a9d: sub rsi, rcx
    rsi = t66;

    // 0x1416f4aa0: lea r10, [rax + rcx]
    r10 = t67;

    // 0x1416f4aa4: sub rsi, rax
    rsi = t68;

    // 0x1416f4aa7: sub rdi, rax
    rdi = t69;

    // 0x1416f4aaa: mov rcx, qword ptr [rbp - 8]
    rcx = v4497;

    // 0x1416f4aae: imul rsi, rcx
    rsi = v4864;

    // 0x1416f4ab2: add r10, rsi
    r10 = t70;

    // 0x1416f4ab5: sub rdi, rsi
    rdi = t71;

    // 0x1416f4abc: add rdi, r10
    rdi = v4886;

    // 0x1416f4abf: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x1416f4ada: mov r10, qword ptr [rbp - 0x60]
    r10 = v3315;

    // 0x1416f4ae2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3724;

    // 0x1416f4ae6: sub rdi, rsi
    rdi = v4954;

    // 0x1416f4afa: add rax, rsi
    rax = v4950;

    // 0x1416f4b0a: mov rdx, rax
    rdx = v4978;

    // 0x1416f4b10: mov rdi, rdx
    rdi = v4998;

    // 0x1416f4b13: mov r13, qword ptr [rbp - 0x10]
    r13 = v4269;

    // 0x1416f4b1d: imul rsi, r15
    rsi = t72;

    // 0x1416f4b21: sub rdx, rsi
    rdx = t73;

    // 0x1416f4b2e: add rdi, rdx
    rdi = t74;

    // 0x1416f4b31: imul rdi, rcx
    rdi = v5040;

    // 0x1416f4b35: sub r9, rax
    r9 = v4676;

    // 0x1416f4b38: sub r9, rsi
    r9 = t75;

    // 0x1416f4b3b: sub r9, rdi
    r9 = t76;

    // 0x1416f4b48: add rdx, r9
    rdx = t77;

    // 0x1416f4b4b: add rax, r13
    rax = v5008;

    // 0x1416f4b4e: add rax, rsi
    rax = t78;

    // 0x1416f4b51: add rax, rdi
    rax = t79;

    // 0x1416f4b5e: add rsi, rax
    rsi = t80;

    // 0x1416f4b65: add rsi, rdx
    rsi = v5112;

    // 0x1416f4b7a: add rax, r8
    rax = t81;

    // 0x1416f4b7d: imul rax, r11
    rax = t82;

    // 0x1416f4b81: mov r11, qword ptr [rbp - 0x80]
    r11 = v2792;

    // 0x1416f4b85: mov rsi, r13
    rsi = v5008;

    // 0x1416f4b98: add rdx, rax
    rdx = t83;

    // 0x1416f4bc9: add rdx, rsi
    rdx = v5210;

    // 0x1416f4bcc: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5212;

    // 0x1416f4be6: sub rsi, rdi
    rsi = v5224;

    // 0x1416f4bf6: imul r8, r15
    r8 = t84;

    // 0x1416f4bfa: sub rsi, r8
    rsi = t85;

    // 0x1416f4c07: add r9, rsi
    r9 = t86;

    // 0x1416f4c0a: imul r9, rcx
    r9 = v5278;

    // 0x1416f4c0e: sub rsi, r9
    rsi = t87;

    // 0x1416f4c1b: add r10, rsi
    r10 = t88;

    // 0x1416f4c22: add rax, r11
    rax = v5157;

    // 0x1416f4c28: add rax, rdi
    rax = v5320;

    // 0x1416f4c2b: add rax, r8
    rax = t89;

    // 0x1416f4c2e: add rax, r9
    rax = t90;

    // 0x1416f4c31: add rax, r10
    rax = v5344;

    // 0x1416f4c3e: add rdx, rax
    rdx = t91;

    // 0x1416f4c41: add rdx, qword ptr [rbp - 0x20]
    rdx = t92;

    // 0x1416f4c4c: pop rbp
    rbp = v2057;

    // 0x140aa1190: mov rbp, rsp
    rbp = v5391;

    // 0x140aa119a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140aa11a6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140aa11ae: mov rdx, qword ptr [r12 + 0x198]
    rdx = v5124;

    // 0x140aa11c0: xor r9, rdx
    r9 = t93;

    // 0x140aa11e3: seta cl
    rcx = t94;

    // 0x140aa11e6: mov r10, rcx
    r10 = v5470;

    // 0x140aa11f7: mov rax, r8
    rax = v5487;

    // 0x140aa11fa: sub rax, r9
    rax = t95;

    // 0x140aa1207: add rcx, rax
    rcx = t96;

    // 0x140aa120a: imul rcx, r10
    rcx = t97;

    // 0x140aa120e: add r9, rdi
    r9 = t98;

    // 0x140aa1211: add r9, rcx
    r9 = t99;

    // 0x140aa121e: mov r10, rdx
    r10 = v5428;

    // 0x140aa1221: xor rax, rdx
    rax = t100;

    // 0x140aa122e: add r11, rax
    r11 = t101;

    // 0x140aa123b: xor rax, rdx
    rax = t102;

    // 0x140aa1254: setb cl
    rcx = t103;

    // 0x140aa1276: mov rbx, rsi
    rbx = v5426;

    // 0x140aa1279: xor rbx, rax
    rbx = v5620;

    // 0x140aa1280: mov rcx, rbx
    rcx = v5631;

    // 0x140aa1287: mov rdx, rbx
    rdx = v5631;

    // 0x140aa129e: mov r14, rsi
    r14 = v5426;

    // 0x140aa12a1: xor r14, rbx
    r14 = v5667;

    // 0x140aa12a8: mov rcx, r14
    rcx = v5678;

    // 0x140aa12af: mov r15, r14
    r15 = v5678;

    // 0x140aa12c7: mov rax, rdx
    rax = v5707;

    // 0x140aa12ea: mov r14, rsi
    r14 = v5426;

    // 0x140aa12ed: xor r14, rbx
    r14 = v5760;

    // 0x140aa12f4: mov rcx, r14
    rcx = v5771;

    // 0x140aa12fb: mov r15, r14
    r15 = v5771;

    // 0x140aa1333: mov r15, rsi
    r15 = v5426;

    // 0x140aa133a: xor r15, r14
    r15 = v5858;

    // 0x140aa1341: mov rcx, r15
    rcx = v5880;

    // 0x140aa134f: mov r12, r15
    r12 = v5880;

    // 0x140aa138e: mov r12, rax
    r12 = v5977;

    // 0x140aa1391: mov r13, rax
    r13 = v5977;

    // 0x140aa1394: xor r12, r14
    r12 = v5979;

    // 0x140aa139b: mov rcx, r12
    rcx = v5992;

    // 0x140aa13a2: mov rdi, r12
    rdi = v5992;

    // 0x140aa13bd: xor rax, r12
    rax = v6032;

    // 0x140aa13c4: mov rcx, rax
    rcx = v6041;

    // 0x140aa13cb: mov r14, rax
    r14 = v6041;

    // 0x140aa13e9: mov rax, r13
    rax = v5983;

    // 0x140aa13f0: xor rax, rsi
    rax = v6088;

    // 0x140aa13f7: mov rcx, rax
    rcx = v6110;

    // 0x140aa13fe: mov r12, rax
    r12 = v6110;

    // 0x140aa1433: or rax, rcx
    rax = v6141;

    // 0x140aa1443: mov r14, r13
    r14 = v5983;

    // 0x140aa1446: xor r14, rsi
    r14 = v6195;

    // 0x140aa144d: mov rcx, r14
    rcx = v6206;

    // 0x140aa1454: mov r12, r14
    r12 = v6206;

    // 0x140aa1465: mov r13b, byte ptr [rbp - 0x18]
    r13 = t104;

    // 0x140aa1469: and al, r13b
    rax = t105;

    // 0x140aa1484: movzx eax, al
    rax = t106;

    // 0x140aa1487: and ecx, eax
    rcx = t107;

    // 0x140aa1490: or rdx, qword ptr [rbp - 0x30]
    rdx = t108;

    // 0x140aa1494: or rdx, rbx
    rdx = t109;

    // 0x140aa1497: or rdx, r15
    rdx = t110;

    // 0x140aa149a: or rdx, rcx
    rdx = t111;

    // 0x140aa14a7: imul rax, rdx
    rax = t112;

    // 0x140aa14b5: add rcx, rax
    rcx = t113;

    // 0x140aa14b8: mov rax, qword ptr [rbp - 0xa0]
    rax = v4914;

    // 0x140aa14ce: mov rcx, qword ptr [rax]
    rcx = v4757;

    // 0x140aa14d8: mov r15, qword ptr [rax + 8]
    r15 = v4906;

    // 0x140aa14e3: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140aa14eb: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140aa14f9: mov r12, qword ptr [rax + 0xc0]
    r12 = v2390;

    // 0x140aa1500: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140aa150e: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140aa1519: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x140aa1527: mov rbx, qword ptr [rax + 0x170]
    rbx = v2049;

    // 0x140aa1546: xor rax, r10
    rax = t114;

    // 0x140aa1549: mov rcx, r8
    rcx = v5487;

    // 0x140aa154c: sub rcx, rax
    rcx = t115;

    // 0x140aa1559: add rdx, rcx
    rdx = t116;

    // 0x140aa155c: mov r14, qword ptr [rbp - 0x20]
    r14 = v5470;

    // 0x140aa1560: imul rdx, r14
    rdx = t117;

    // 0x140aa1564: mov r9, qword ptr [rbp - 0x28]
    r9 = v5413;

    // 0x140aa1568: add rax, r9
    rax = t118;

    // 0x140aa156b: add rax, rdx
    rax = t119;

    // 0x140aa1578: mov r11, qword ptr [rbp - 0x90]
    r11 = v5558;

    // 0x140aa157f: add rdx, r11
    rdx = t120;

    // 0x140aa1590: mov rsi, rdx
    rsi = v6525;

    // 0x140aa15a4: xor rax, r10
    rax = t121;

    // 0x140aa15a7: mov rcx, r8
    rcx = v5487;

    // 0x140aa15aa: sub rcx, rax
    rcx = t122;

    // 0x140aa15b7: add rdx, rcx
    rdx = t123;

    // 0x140aa15ba: imul rdx, r14
    rdx = t124;

    // 0x140aa15be: add rax, r9
    rax = t125;

    // 0x140aa15c1: add rax, rdx
    rax = t126;

    // 0x140aa15dc: xor rax, r10
    rax = t127;

    // 0x140aa15df: mov rcx, r8
    rcx = v5487;

    // 0x140aa15e2: sub rcx, rax
    rcx = t128;

    // 0x140aa15ef: add rdx, rcx
    rdx = t129;

    // 0x140aa15f2: imul rdx, r14
    rdx = t130;

    // 0x140aa15f6: add rax, r9
    rax = t131;

    // 0x140aa15f9: add rax, rdx
    rax = t132;

    // 0x140aa15fc: mov ecx, r10d
    rcx = t133;

    // 0x140aa15ff: xor ecx, 0xe71dfcb7
    rcx = t134;

    // 0x140aa1605: add ecx, 0xd3e8c2b8
    rcx = t135;

    // 0x140aa1622: xor rax, r10
    rax = t136;

    // 0x140aa1625: sub r8, rax
    r8 = t137;

    // 0x140aa1632: add rcx, r8
    rcx = t138;

    // 0x140aa1635: add rax, r9
    rax = t139;

    // 0x140aa1638: imul rcx, r14
    rcx = t140;

    // 0x140aa163c: add rax, rcx
    rax = t141;

    // 0x140aa1649: xor rcx, r10
    rcx = t142;

    // 0x140aa1660: add rdx, rcx
    rdx = t143;

    // 0x140aa167b: xor rax, r10
    rax = t144;

    // 0x140aa168c: sub rcx, rax
    rcx = t145;

    // 0x140aa1699: add rsi, rcx
    rsi = t146;

    // 0x140aa169c: mov cl, byte ptr [rbp - 8]
    rcx = t147;

    // 0x140aa169f: or cl, r13b
    rcx = t148;

    // 0x140aa16a2: movzx ecx, cl
    rcx = t149;

    // 0x140aa16a5: imul rsi, rcx
    rsi = t150;

    // 0x140aa16a9: add rax, r12
    rax = t151;

    // 0x140aa16b6: imul rdx, r15
    rdx = t152;

    // 0x140aa16c4: mov r8, rdx
    r8 = v6872;

    // 0x140aa16c7: xor r8, rdi
    r8 = t153;

    // 0x140aa16ca: imul r8, rdi
    r8 = t154;

    // 0x140aa16ce: mov rcx, r8
    rcx = v6887;

    // 0x140aa16d1: shr rcx, 0x3c
    rcx = t155;

    // 0x140aa16d5: mov r9, r8
    r9 = v6887;

    // 0x140aa16d8: shr r9, 0x20
    r9 = t156;

    // 0x140aa16dc: shr r9, cl
    r9 = t157;

    // 0x140aa16df: add rax, rsi
    rax = t158;

    // 0x140aa16e2: xor r9, r8
    r9 = t159;

    // 0x140aa16e5: imul r9, rdi
    r9 = t160;

    // 0x140aa16e9: mov r15, r9
    r15 = v6931;

    // 0x140aa16f6: mov r8, rdx
    r8 = v6872;

    // 0x140aa16f9: xor r8, rdi
    r8 = t161;

    // 0x140aa16fc: imul r8, rdi
    r8 = t162;

    // 0x140aa1700: mov rcx, r8
    rcx = v6948;

    // 0x140aa1703: shr rcx, 0x3c
    rcx = t163;

    // 0x140aa1707: mov rsi, r8
    rsi = v6948;

    // 0x140aa170a: shr rsi, 0x20
    rsi = t164;

    // 0x140aa170e: shr rsi, cl
    rsi = t165;

    // 0x140aa1711: xor rsi, r8
    rsi = t166;

    // 0x140aa171e: mov r10, rdx
    r10 = v6872;

    // 0x140aa1721: xor r10, r9
    r10 = t167;

    // 0x140aa1724: imul r10, r9
    r10 = t168;

    // 0x140aa1728: mov rcx, r10
    rcx = v6995;

    // 0x140aa172b: shr rcx, 0x3c
    rcx = t169;

    // 0x140aa172f: mov r8, r10
    r8 = v6995;

    // 0x140aa1732: shr r8, 0x20
    r8 = t170;

    // 0x140aa1736: shr r8, cl
    r8 = t171;

    // 0x140aa1739: imul rsi, rdi
    rsi = t172;

    // 0x140aa173d: xor r8, r10
    r8 = t173;

    // 0x140aa1740: imul r8, r9
    r8 = t174;

    // 0x140aa1744: xor r8, rsi
    r8 = t175;

    // 0x140aa1751: mov r9, rdx
    r9 = v6872;

    // 0x140aa1754: xor r9, rdi
    r9 = t176;

    // 0x140aa1757: imul r9, rdi
    r9 = t177;

    // 0x140aa175b: mov rcx, r9
    rcx = v7057;

    // 0x140aa175e: shr rcx, 0x3c
    rcx = t178;

    // 0x140aa1762: mov r10, r9
    r10 = v7057;

    // 0x140aa1765: shr r10, 0x20
    r10 = t179;

    // 0x140aa1769: shr r10, cl
    r10 = t180;

    // 0x140aa1776: xor rcx, r8
    rcx = t181;

    // 0x140aa1779: xor r10, r9
    r10 = t182;

    // 0x140aa177c: imul r10, rdi
    r10 = t183;

    // 0x140aa1780: xor r10, rsi
    r10 = t184;

    // 0x140aa178d: xor r8, r10
    r8 = t185;

    // 0x140aa179a: sub rdi, r11
    rdi = t186;

    // 0x140aa17a4: add rbx, rdi
    rbx = t187;

    // 0x140aa17ae: xor r15, rsi
    r15 = t188;

    // 0x140aa17c2: add rdi, r15
    rdi = t189;

    // 0x140aa17c7: or r8, rcx
    r8 = t190;

    // 0x140aa17ca: sete bl
    rbx = t191;

    // 0x140aa17d7: xor rdx, r8
    rdx = t192;

    // 0x140aa17da: imul rdx, r8
    rdx = t193;

    // 0x140aa17de: mov rcx, rdx
    rcx = v7215;

    // 0x140aa17e1: shr rcx, 0x3c
    rcx = t194;

    // 0x140aa17e5: mov r9, rdx
    r9 = v7215;

    // 0x140aa17e8: shr r9, 0x20
    r9 = t195;

    // 0x140aa17ec: shr r9, cl
    r9 = t196;

    // 0x140aa17ef: xor r9, rdx
    r9 = t197;

    // 0x140aa17f2: imul r9, r8
    r9 = t198;

    // 0x140aa17f6: xor r9, rsi
    r9 = t199;

    // 0x140aa180b: sete cl
    rcx = t200;

    // 0x140aa180e: and ecx, ebx
    rcx = t201;

    // 0x140aa1810: mov rdx, rcx
    rdx = v7277;

    // 0x140aa1825: imul rdi, rdx
    rdi = t202;

    // 0x140aa1829: mov ecx, r14d
    rcx = t203;

    // 0x140aa182c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5537;

    // 0x140aa1833: and cl, r12b
    rcx = t204;

    // 0x140aa1840: sub rdx, rdi
    rdx = t205;

    // 0x140aa1843: movzx ecx, cl
    rcx = t206;

    // 0x140aa184a: imul rdx, rcx
    rdx = t207;

    // 0x140aa184e: add rdx, rdi
    rdx = t208;

    // 0x140aa1851: mov r15, rdx
    r15 = v7346;

    // 0x140aa185b: sub rax, rcx
    rax = v7299;

    // 0x140aa1877: mov rdi, rax
    rdi = v7393;

    // 0x140aa1881: mov rcx, rdi
    rcx = v7406;

    // 0x140aa1888: mov r8, rdi
    r8 = v7406;

    // 0x140aa189c: mov r10, rax
    r10 = v7393;

    // 0x140aa18a6: mov rcx, r10
    rcx = v7446;

    // 0x140aa18ad: mov rdx, r10
    rdx = v7446;

    // 0x140aa18c8: mov rdi, r8
    rdi = v7497;

    // 0x140aa18cb: sub rdi, r15
    rdi = t209;

    // 0x140aa18d8: mov r10, rax
    r10 = v7393;

    // 0x140aa18e2: mov rcx, r10
    rcx = v7525;

    // 0x140aa18e9: mov rsi, r10
    rsi = v7525;

    // 0x140aa18fd: add r11, rdi
    r11 = t210;

    // 0x140aa1914: mov r9, rax
    r9 = v7393;

    // 0x140aa191e: mov rcx, r9
    rcx = v7593;

    // 0x140aa1925: mov r10, r9
    r10 = v7593;

    // 0x140aa196a: mov rcx, rax
    rcx = v7676;

    // 0x140aa1971: mov rdi, rax
    rdi = v7676;

    // 0x140aa1988: mov r13, r14
    r13 = v6497;

    // 0x140aa19a5: mov rbx, rcx
    rbx = v7748;

    // 0x140aa19b6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5426;

    // 0x140aa19ba: mov r9, rdi
    r9 = v7770;

    // 0x140aa19bd: xor r9, rsi
    r9 = v7768;

    // 0x140aa19c4: mov rcx, r9
    rcx = v7781;

    // 0x140aa19cb: mov rax, r9
    rax = v7781;

    // 0x140aa19df: mov r10, rdi
    r10 = v7770;

    // 0x140aa19e2: xor r10, r14
    r10 = v7810;

    // 0x140aa19e9: mov rcx, r10
    rcx = v7821;

    // 0x140aa19f0: mov rdx, r10
    rdx = v7821;

    // 0x140aa1a22: mov r9, rdi
    r9 = v7770;

    // 0x140aa1a25: xor r9, rax
    r9 = v7888;

    // 0x140aa1a2c: mov rcx, r9
    rcx = v7899;

    // 0x140aa1a33: mov r10, r9
    r10 = v7899;

    // 0x140aa1a6b: mov r9, rdi
    r9 = v7770;

    // 0x140aa1a6e: mov rbx, rdi
    rbx = v7770;

    // 0x140aa1a71: xor r9, rsi
    r9 = v7975;

    // 0x140aa1a78: mov rcx, r9
    rcx = v7988;

    // 0x140aa1a7f: mov r10, r9
    r10 = v7988;

    // 0x140aa1aa6: mov rdi, rsi
    rdi = v8052;

    // 0x140aa1ab3: mov r9, rbx
    r9 = v7979;

    // 0x140aa1ab6: xor r9, rsi
    r9 = v8056;

    // 0x140aa1abd: mov rcx, r9
    rcx = v8067;

    // 0x140aa1ac4: mov r10, r9
    r10 = v8067;

    // 0x140aa1ae8: mov rax, r10
    rax = v8127;

    // 0x140aa1aeb: sub rax, r15
    rax = t211;

    // 0x140aa1aee: sub rax, r11
    rax = v8147;

    // 0x140aa1afb: add rsi, rax
    rsi = t212;

    // 0x140aa1b02: mov eax, r12d
    rax = t213;

    // 0x140aa1b05: mov r13, r12
    r13 = v7308;

    // 0x140aa1b08: mov cl, byte ptr [rbp - 0x18]
    rcx = t104;

    // 0x140aa1b0b: and al, cl
    rax = t214;

    // 0x140aa1b18: add rdx, r15
    rdx = v7354;

    // 0x140aa1b33: sub r9, rdx
    r9 = t215;

    // 0x140aa1b36: movzx eax, al
    rax = t216;

    // 0x140aa1b3d: imul r9, rax
    r9 = t217;

    // 0x140aa1b41: mov rax, qword ptr [rbp - 0x48]
    rax = v5838;

    // 0x140aa1b51: mov r10, qword ptr [rbp - 0x68]
    r10 = v5962;

    // 0x140aa1b62: xor rbx, rax
    rbx = v8292;

    // 0x140aa1b69: mov rcx, rbx
    rcx = v8301;

    // 0x140aa1b70: mov rdi, rbx
    rdi = v8301;

    // 0x140aa1b77: shr rdi, cl
    rdi = v8316;

    // 0x140aa1b89: mov rax, rdi
    rax = v8341;

    // 0x140aa1b8c: sub rax, r15
    rax = t218;

    // 0x140aa1b8f: sub rax, r11
    rax = v8361;

    // 0x140aa1b92: sub rax, rsi
    rax = v8369;

    // 0x140aa1b95: mov rbx, rsi
    rbx = v8173;

    // 0x140aa1b98: sub rax, r9
    rax = t219;

    // 0x140aa1ba5: add r12, rax
    r12 = t220;

    // 0x140aa1ba8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5983;

    // 0x140aa1bac: xor rdx, r14
    rdx = v7810;

    // 0x140aa1bb3: mov rcx, rdx
    rcx = v8414;

    // 0x140aa1bba: mov rax, rdx
    rax = v8414;

    // 0x140aa1bdc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7162;

    // 0x140aa1be3: sub rdx, rsi
    rdx = t221;

    // 0x140aa1be6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7329;

    // 0x140aa1bea: imul rdx, rdi
    rdx = t222;

    // 0x140aa1bee: lea rcx, [rsi + rdx]
    rcx = t223;

    // 0x140aa1bf6: sub r8, rcx
    r8 = t224;

    // 0x140aa1c03: add rcx, r8
    rcx = t225;

    // 0x140aa1c10: mov r8, r13
    r8 = v8180;

    // 0x140aa1c13: xor r11, r13
    r11 = t226;

    // 0x140aa1c16: mov r14, qword ptr [rbp - 0x10]
    r14 = v6386;

    // 0x140aa1c1a: mov r13, qword ptr [rbp - 0x40]
    r13 = v6412;

    // 0x140aa1c1e: sub r14, r13
    r14 = t227;

    // 0x140aa1c21: sub r14, r11
    r14 = t228;

    // 0x140aa1c28: add r11, r13
    r11 = t229;

    // 0x140aa1c2f: mov r11, qword ptr [rbp - 8]
    r11 = v7748;

    // 0x140aa1c3b: add rdx, rcx
    rdx = v8475;

    // 0x140aa1c4c: imul r15, qword ptr [rbp - 0x28]
    r15 = t230;

    // 0x140aa1c51: add r15, r13
    r15 = t231;

    // 0x140aa1c54: sub r13, rsi
    r13 = t232;

    // 0x140aa1c57: sub r13, rdx
    r13 = t233;

    // 0x140aa1c5e: add r13, rax
    r13 = t234;

    // 0x140aa1c61: sub rax, qword ptr [rbp - 0xc8]
    rax = t235;

    // 0x140aa1c68: sub rax, qword ptr [rbp - 0xb0]
    rax = v8656;

    // 0x140aa1c6f: sub rax, rbx
    rax = v8664;

    // 0x140aa1c7a: sub rax, r9
    rax = t236;

    // 0x140aa1c7d: sub rax, r12
    rax = v8695;

    // 0x140aa1c8a: add rcx, rax
    rcx = t237;

    // 0x140aa1c8d: mov rax, qword ptr [rbp - 0xc0]
    rax = v8204;

    // 0x140aa1c94: add rax, qword ptr [rbp - 0xa8]
    rax = t238;

    // 0x140aa1c9b: add rax, r9
    rax = t239;

    // 0x140aa1c9e: add rax, r12
    rax = v8731;

    // 0x140aa1ca1: mov r12, qword ptr [rbp - 0x98]
    r12 = v6281;

    // 0x140aa1ca8: imul rcx, r12
    rcx = t240;

    // 0x140aa1cac: add rax, rcx
    rax = t241;

    // 0x140aa1caf: mov r9, rax
    r9 = v8753;

    // 0x140aa1cbc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6373;

    // 0x140aa1cc3: imul rcx, rsi
    rcx = t242;

    // 0x140aa1cc7: mov rax, qword ptr [rbp - 0x60]
    rax = v6427;

    // 0x140aa1ccb: sub rcx, rax
    rcx = t243;

    // 0x140aa1cce: mov rdx, rdi
    rdx = v8473;

    // 0x140aa1cd1: imul rdx, rcx
    rdx = t244;

    // 0x140aa1cd5: sub rsi, rax
    rsi = t245;

    // 0x140aa1cd8: add rax, rdx
    rax = t246;

    // 0x140aa1cdb: sub rsi, rdx
    rsi = t247;

    // 0x140aa1cde: sub rcx, rdx
    rcx = t248;

    // 0x140aa1ce1: mov rdx, r11
    rdx = v8571;

    // 0x140aa1ce8: add rax, rdx
    rax = v8795;

    // 0x140aa1ceb: sub rcx, rdx
    rcx = v8811;

    // 0x140aa1cee: sub rsi, rdx
    rsi = v8803;

    // 0x140aa1cf1: mov r14, qword ptr [rbp - 0x70]
    r14 = v8098;

    // 0x140aa1cf9: add rax, rcx
    rax = v8825;

    // 0x140aa1cfc: sub rsi, rcx
    rsi = v8841;

    // 0x140aa1cff: mov rdx, rsi
    rdx = v8863;

    // 0x140aa1d0c: mov rcx, r8
    rcx = v8512;

    // 0x140aa1d0f: xor rdi, r8
    rdi = t249;

    // 0x140aa1d1c: xor rbx, r8
    rbx = t250;

    // 0x140aa1d29: xor r11, r8
    r11 = t251;

    // 0x140aa1d36: xor rsi, r8
    rsi = t252;

    // 0x140aa1d3d: not cl
    rcx = t253;

    // 0x140aa1d3f: movzx r8d, cl
    r8 = t254;

    // 0x140aa1d43: and r8d, 1
    r8 = t255;

    // 0x140aa1d47: or r8, qword ptr [rbp - 0x30]
    r8 = t256;

    // 0x140aa1d4b: or r12, r10
    r12 = v8747;

    // 0x140aa1d4e: or r8, r12
    r8 = t257;

    // 0x140aa1d51: or r12, qword ptr [rbp - 0x20]
    r12 = t258;

    // 0x140aa1d55: imul rdx, r12
    rdx = t259;

    // 0x140aa1d59: add rdx, rax
    rdx = t260;

    // 0x140aa1d66: lea rax, [rsi + r9]
    rax = t261;

    // 0x140aa1d6a: add rax, 0xded6b
    rax = t262;

    // 0x140aa1d74: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4914;

    // 0x140aa1d8c: add rdx, qword ptr [rbp - 0x10]
    rdx = t263;

    // 0x140aa1d9a: add rcx, qword ptr [rbp - 0x48]
    rcx = t264;

    // 0x140aa1da8: imul r9, qword ptr [rbp - 0x28]
    r9 = t265;

    // 0x140aa1dad: lea rax, [r9 + rsi]
    rax = t266;

    // 0x140aa1db1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7329;

    // 0x140aa1db5: imul rax, rsi
    rax = t267;

    // 0x140aa1dbd: mov rax, rsi
    rax = v9051;

    // 0x140aa1dc0: or rax, r14
    rax = v9068;

    // 0x140aa1dc3: or r12, rax
    r12 = t268;

    // 0x140aa1dc6: mov rsi, qword ptr [rbp - 8]
    rsi = v7748;

    // 0x140aa1dca: or r12, rsi
    r12 = v9077;

    // 0x140aa1dcd: imul rdx, r12
    rdx = t269;

    // 0x140aa1dd1: add rcx, rdx
    rcx = t270;

    // 0x140aa1dd8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6399;

    // 0x140aa1ddf: sub rdx, rdi
    rdx = t271;

    // 0x140aa1dec: add rcx, rdx
    rcx = t272;

    // 0x140aa1df9: add rdx, rdi
    rdx = t273;

    // 0x140aa1dfc: imul rcx, r8
    rcx = t274;

    // 0x140aa1e00: add rdx, rcx
    rdx = t275;

    // 0x140aa1e0a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6414;

    // 0x140aa1e11: sub rdx, rbx
    rdx = t276;

    // 0x140aa1e1e: add rcx, rdx
    rcx = t277;

    // 0x140aa1e2b: add rdx, rbx
    rdx = t278;

    // 0x140aa1e2e: imul rcx, r12
    rcx = t279;

    // 0x140aa1e32: add rdx, rcx
    rdx = t280;

    // 0x140aa1e46: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5426;

    // 0x140aa1e4e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v7124;

    // 0x140aa1e55: add rdx, rbx
    rdx = v9230;

    // 0x140aa1e58: or rax, rsi
    rax = v9070;

    // 0x140aa1e5b: imul rax, rdx
    rax = t281;

    // 0x140aa1e5f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5558;

    // 0x140aa1e66: add rdi, rax
    rdi = t282;

    // 0x140aa1e69: sub r11, rdi
    r11 = t283;

    // 0x140aa1e76: add rdi, r11
    rdi = t284;

    // 0x140aa1e79: add rcx, rbx
    rcx = v9230;

    // 0x140aa1e7c: mov r14, qword ptr [rbp - 0x20]
    r14 = v8246;

    // 0x140aa1e80: imul rdi, r14
    rdi = t285;

    // 0x140aa1e84: sub rcx, rdi
    rcx = t286;

    // 0x140aa1e87: sub rcx, rax
    rcx = t287;

    // 0x140aa1e8a: sub rdx, rdi
    rdx = t288;

    // 0x140aa1e8d: sub rdx, rax
    rdx = t289;

    // 0x140aa1e90: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6525;

    // 0x140aa1e97: add rax, rbx
    rax = t290;

    // 0x140aa1e9a: add rax, rdi
    rax = t291;

    // 0x140aa1e9d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8285;

    // 0x140aa1ea5: sub rdx, rcx
    rdx = v9317;

    // 0x140aa1ea8: add rax, rcx
    rax = v9335;

    // 0x140aa1eab: mov r11, qword ptr [rbp - 0x98]
    r11 = v6281;

    // 0x140aa1eb2: imul rdx, r11
    rdx = t292;

    // 0x140aa1eb6: add rax, rdx
    rax = t293;

    // 0x140aa1ec0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6440;

    // 0x140aa1ec7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8904;

    // 0x140aa1ecb: sub rcx, rdx
    rcx = t294;

    // 0x140aa1ed8: add rax, rcx
    rax = t295;

    // 0x140aa1edb: imul rax, r8
    rax = t296;

    // 0x140aa1ee9: add rcx, rdx
    rcx = t297;

    // 0x140aa1eec: add rcx, rax
    rcx = t298;

    // 0x140aa1ef6: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6345;

    // 0x140aa1f04: imul r12, qword ptr [rbp - 0xf0]
    r12 = t299;

    // 0x140aa1f0c: add r12, rbx
    r12 = t300;

    // 0x140aa1f16: mov r12, r10
    r12 = v8999;

    // 0x140aa1f19: mov rax, qword ptr [rbp - 0x88]
    rax = v7162;

    // 0x140aa1f20: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8588;

    // 0x140aa1f24: add rax, rcx
    rax = t301;

    // 0x140aa1f27: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8127;

    // 0x140aa1f2e: sub rdx, rax
    rdx = t302;

    // 0x140aa1f3b: add rcx, rdx
    rcx = t303;

    // 0x140aa1f3e: mov r10, qword ptr [rbp - 0x70]
    r10 = v8098;

    // 0x140aa1f46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8629;

    // 0x140aa1f4a: sub rsi, rcx
    rsi = v9521;

    // 0x140aa1f57: add rdx, rsi
    rdx = t304;

    // 0x140aa1f5a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8341;

    // 0x140aa1f5e: sub rsi, rax
    rsi = t305;

    // 0x140aa1f61: mov rbx, r14
    rbx = v9287;

    // 0x140aa1f64: imul rdx, r14
    rdx = t306;

    // 0x140aa1f68: sub rsi, rcx
    rsi = v9543;

    // 0x140aa1f6b: sub rsi, rdx
    rsi = t307;

    // 0x140aa1f78: add rax, rsi
    rax = t308;

    // 0x140aa1f7f: sub r13, rcx
    r13 = v8648;

    // 0x140aa1f82: sub r13, rdx
    r13 = t309;

    // 0x140aa1f85: sub r13, rax
    r13 = v9595;

    // 0x140aa1f92: add rsi, r13
    rsi = t310;

    // 0x140aa1f95: mov r14, qword ptr [rbp - 0x58]
    r14 = v8479;

    // 0x140aa1f99: add r14, qword ptr [rbp - 0xa8]
    r14 = t311;

    // 0x140aa1fa0: add r14, qword ptr [rbp - 0x50]
    r14 = v9623;

    // 0x140aa1fa4: add r14, rcx
    r14 = v9631;

    // 0x140aa1fa7: add r14, rdx
    r14 = t312;

    // 0x140aa1faa: add r14, rax
    r14 = v9647;

    // 0x140aa1fb7: add rax, r14
    rax = t313;

    // 0x140aa1fba: imul rsi, r11
    rsi = t314;

    // 0x140aa1fbe: add rax, rsi
    rax = t315;

    // 0x140aa1fc9: mov r14, qword ptr [rbp - 0x10]
    r14 = v9053;

    // 0x140aa1fcd: sub r9, r14
    r9 = t316;

    // 0x140aa1fda: add rax, r9
    rax = t317;

    // 0x140aa1fe2: sub r9, rax
    r9 = v9698;

    // 0x140aa1fef: add rcx, r9
    rcx = t318;

    // 0x140aa1ff6: sub r9, rcx
    r9 = v9720;

    // 0x140aa1ff9: mov r10, rcx
    r10 = v9738;

    // 0x140aa2006: add rcx, r9
    rcx = t319;

    // 0x140aa2009: imul rcx, rbx
    rcx = t320;

    // 0x140aa200d: sub r9, rcx
    r9 = t321;

    // 0x140aa201a: add rdx, r9
    rdx = t322;

    // 0x140aa2021: sub r9, rdx
    r9 = v9766;

    // 0x140aa202e: add rsi, r9
    rsi = t323;

    // 0x140aa2031: imul rsi, r11
    rsi = t324;

    // 0x140aa2035: add r15, r14
    r15 = t325;

    // 0x140aa2038: add r15, rax
    r15 = v9810;

    // 0x140aa203b: add r15, r10
    r15 = v9818;

    // 0x140aa203e: add r15, rcx
    r15 = t326;

    // 0x140aa2041: add r15, rdx
    r15 = v9834;

    // 0x140aa2044: add r15, rsi
    r15 = t327;

    // 0x140aa2051: add rax, r15
    rax = t328;

    // 0x140aa2054: add rax, qword ptr [rbp - 0x30]
    rax = t329;

    // 0x140aa205f: pop rbp
    rbp = v5386;

    // 0x14049a893: mov rsp, r12
    rsp = v9481;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8968;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9097;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9150;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9203;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9371;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9426;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9445;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v9462;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v9932;

    // 0x1401c07ec: mov rsi, r8
    rsi = v9908;

    // 0x1401c07f4: mov r15, rcx
    r15 = v9902;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t135;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5548;

    // 0x1401c0824: mov r8, rbx
    r8 = v10103;

    // 0x1401c0827: imul r8, rdx
    r8 = t330;

    // 0x1401c082b: mov r13, r8
    r13 = v10113;

    // 0x1401c082e: shr r13, 0x20
    r13 = t331;

    // 0x1401c0832: mov rcx, r8
    rcx = v10113;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t332;

    // 0x1401c0839: shr r13, cl
    r13 = t333;

    // 0x1401c083c: xor r13, r8
    r13 = t334;

    // 0x1401c083f: imul r13, rdx
    r13 = t335;

    // 0x1401c0843: xor r13, rbx
    r13 = t336;

    // 0x1401c0850: imul rcx, r13
    rcx = t337;

    // 0x1401c085e: xor r14, rcx
    r14 = t338;

    // 0x1401c0861: imul r14, rax
    r14 = t339;

    // 0x1401c086f: imul rax, r13
    rax = t340;

    // 0x1401c087a: neg rax
    rax = t341;

    // 0x1401c088b: imul rax, r13
    rax = t342;

    // 0x1401c0896: neg rax
    rax = t343;

    // 0x1401c08a7: imul rax, r13
    rax = t344;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t345;

    // 0x1401c08b8: xor rbp, rax
    rbp = t346;

    // 0x1401c08bb: mov r9, rcx
    r9 = v10195;

    // 0x1401c08c5: imul r12, r13
    r12 = t347;

    // 0x1401c08d0: sub rax, r12
    rax = t348;

    // 0x1401c08d3: mov r8, rbp
    r8 = v10230;

    // 0x14014ff78: mov rsi, r8
    rsi = v10267;

    // 0x14014ff7b: mov rax, rcx
    rax = v10246;

    // 0x14014ff88: mov r10, rsi
    r10 = v10337;

    // 0x14014ff8b: imul r10, r8
    r10 = t349;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10345;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t350;

    // 0x14014ff96: mov rcx, r10
    rcx = v10345;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t351;

    // 0x14014ff9d: shr rbx, cl
    rbx = t352;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10213;

    // 0x14014ffa3: xor rbx, r10
    rbx = t353;

    // 0x14014ffa6: imul rbx, r8
    rbx = t354;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t355;

    // 0x14014ffb1: or rax, r9
    rax = v10239;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t356;

    // 0x14014ffc9: neg rcx
    rcx = t357;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t358;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t359;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t360;

    // 0x14014fff8: imul rdx, rbx
    rdx = t361;

    // 0x140150003: sub r9, rdx
    r9 = t362;

    // 0x140150006: mov rdx, rax
    rdx = v10401;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v10464;

    // 0x140097d94: mov rax, rcx
    rax = v10441;

    // 0x140097da1: mov r10, rcx
    r10 = v10441;

    // 0x140097da4: imul r10, rdx
    r10 = t363;

    // 0x140097da8: mov rsi, r10
    rsi = v10522;

    // 0x140097dab: shr rsi, 0x20
    rsi = t364;

    // 0x140097daf: mov rcx, r10
    rcx = v10522;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t365;

    // 0x140097db6: shr rsi, cl
    rsi = t366;

    // 0x140097db9: xor rsi, r10
    rsi = t367;

    // 0x140097dbc: imul rsi, rdx
    rsi = t368;

    // 0x140097dc0: xor rsi, rax
    rsi = t369;

    // 0x140097dcd: imul rax, rsi
    rax = t370;

    // 0x140097ddb: xor rcx, rax
    rcx = t371;

    // 0x140097de8: imul rax, rsi
    rax = t372;

    // 0x140097df6: xor r11, rax
    r11 = t373;

    // 0x140097e03: imul rax, rsi
    rax = t374;

    // 0x140097e11: xor rsi, rax
    rsi = t375;

    // 0x140097e14: mov r10, rcx
    r10 = v10577;

    // 0x140097e1c: mov rax, r10
    rax = v10614;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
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
    *(uint8_t*)0x7fff001fee77 = t383;
    *(uint8_t*)0x7fff001fee76 = t384;
    *(uint8_t*)0x7fff001fee75 = t385;
    *(uint8_t*)0x7fff001fee74 = t386;
    *(uint8_t*)0x7fff001fee73 = t387;
    *(uint8_t*)0x7fff001fee72 = t388;
    *(uint8_t*)0x7fff001fee71 = t389;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t390;
    *(uint8_t*)0x7fff001fee96 = t391;
    *(uint8_t*)0x7fff001fee95 = t392;
    *(uint8_t*)0x7fff001fee94 = t393;
    *(uint8_t*)0x7fff001fee93 = t394;
    *(uint8_t*)0x7fff001fee92 = t395;
    *(uint8_t*)0x7fff001fee91 = t396;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t397;
    *(uint8_t*)0x7fff001feece = t398;
    *(uint8_t*)0x7fff001feecd = t399;
    *(uint8_t*)0x7fff001feecc = t400;
    *(uint8_t*)0x7fff001feecb = t401;
    *(uint8_t*)0x7fff001feeca = t402;
    *(uint8_t*)0x7fff001feec9 = t403;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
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
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t425;
    *(uint8_t*)0x7fff001fef46 = t426;
    *(uint8_t*)0x7fff001fef45 = t427;
    *(uint8_t*)0x7fff001fef44 = t428;
    *(uint8_t*)0x7fff001fef43 = t429;
    *(uint8_t*)0x7fff001fef42 = t430;
    *(uint8_t*)0x7fff001fef41 = t431;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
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
    *(uint8_t*)0x7fff001fef97 = t439;
    *(uint8_t*)0x7fff001fef96 = t440;
    *(uint8_t*)0x7fff001fef95 = t441;
    *(uint8_t*)0x7fff001fef94 = t442;
    *(uint8_t*)0x7fff001fef93 = t443;
    *(uint8_t*)0x7fff001fef92 = t444;
    *(uint8_t*)0x7fff001fef91 = t445;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t446;
    *(uint8_t*)0x7fff001fef9e = t447;
    *(uint8_t*)0x7fff001fef9d = t448;
    *(uint8_t*)0x7fff001fef9c = t449;
    *(uint8_t*)0x7fff001fef9b = t450;
    *(uint8_t*)0x7fff001fef9a = t451;
    *(uint8_t*)0x7fff001fef99 = t452;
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
    *(uint8_t*)0x7fff001fefb7 = t453;
    *(uint8_t*)0x7fff001fefb6 = t454;
    *(uint8_t*)0x7fff001fefb5 = t455;
    *(uint8_t*)0x7fff001fefb4 = t456;
    *(uint8_t*)0x7fff001fefb3 = t457;
    *(uint8_t*)0x7fff001fefb2 = t458;
    *(uint8_t*)0x7fff001fefb1 = t459;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044e68c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140247872: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140247883: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416f43b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t432;
    *(uint8_t*)0x7fff001fee36 = t433;
    *(uint8_t*)0x7fff001fee35 = t434;
    *(uint8_t*)0x7fff001fee34 = t435;
    *(uint8_t*)0x7fff001fee33 = t436;
    *(uint8_t*)0x7fff001fee32 = t437;
    *(uint8_t*)0x7fff001fee31 = t438;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416f43ca: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1416f43f5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x59943c287ef80636;

    // 0x1416f4408: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x91b92b0f76f1c160;

    // 0x1416f4418: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x91b92b0f76f1c15f;

    // 0x1416f4423: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2861;

    // 0x1416f4470: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2942;

    // 0x1416f454a: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3199;

    // 0x1416f459c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5d39a44fe819f90d;

    // 0x1416f45ac: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3315;

    // 0x1416f465e: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3526;

    // 0x1416f46b7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x73040efc5fe2b66d;

    // 0x1416f46eb: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3695;

    // 0x1416f46f9: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3724;

    // 0x1416f47dc: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3988;

    // 0x1416f4826: cmp rbx, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x1416f4832: movzx ecx, dl
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x1416f4835: and edi, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x1416f483a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t464;
    *(uint8_t*)0x7fff001fedee = t465;
    *(uint8_t*)0x7fff001feded = t466;
    *(uint8_t*)0x7fff001fedec = t467;
    *(uint8_t*)0x7fff001fedeb = t468;
    *(uint8_t*)0x7fff001fedea = t469;
    *(uint8_t*)0x7fff001fede9 = t470;
    *(uint64_t*)0x7fff001fede8 = v4098;

    // 0x1416f488e: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x1416f4892: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc183abfdbfa8c2a;

    // 0x1416f48c2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4269;

    // 0x1416f48cb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t471;
    *(uint8_t*)0x7fff001fedfe = t472;
    *(uint8_t*)0x7fff001fedfd = t473;
    *(uint8_t*)0x7fff001fedfc = t474;
    *(uint8_t*)0x7fff001fedfb = t475;
    *(uint8_t*)0x7fff001fedfa = t476;
    *(uint8_t*)0x7fff001fedf9 = t477;
    *(uint64_t*)0x7fff001fedf8 = v4282;

    // 0x1416f48d7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t478;
    *(uint8_t*)0x7fff001fedf6 = t479;
    *(uint8_t*)0x7fff001fedf5 = t480;
    *(uint8_t*)0x7fff001fedf4 = t481;
    *(uint8_t*)0x7fff001fedf3 = t482;
    *(uint8_t*)0x7fff001fedf2 = t483;
    *(uint8_t*)0x7fff001fedf1 = t484;
    *(uint64_t*)0x7fff001fedf0 = v4295;

    // 0x1416f48e9: mov qword ptr [rcx + rsi], r10
    *(uint64_t*)0x7fff001feda8 = v4310;

    // 0x1416f498a: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4497;

    // 0x1416f49a3: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x1416f49db: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd5c84de86e97ab89;

    // 0x1416f4a4a: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t485;
    *(uint8_t*)0x7fff001fee16 = t486;
    *(uint8_t*)0x7fff001fee15 = t487;
    *(uint8_t*)0x7fff001fee14 = t488;
    *(uint8_t*)0x7fff001fee13 = t489;
    *(uint8_t*)0x7fff001fee12 = t490;
    *(uint8_t*)0x7fff001fee11 = t491;
    *(uint64_t*)0x7fff001fee10 = v4757;

    // 0x1416f4ac3: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t485;
    *(uint8_t*)0x7fff001fee46 = t486;
    *(uint8_t*)0x7fff001fee45 = t487;
    *(uint8_t*)0x7fff001fee44 = t488;
    *(uint8_t*)0x7fff001fee43 = t489;
    *(uint8_t*)0x7fff001fee42 = t490;
    *(uint8_t*)0x7fff001fee41 = t491;
    *(uint64_t*)0x7fff001fee40 = v4757;

    // 0x1416f4ac7: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t492;
    *(uint8_t*)0x7fff001fee4e = t493;
    *(uint8_t*)0x7fff001fee4d = t494;
    *(uint8_t*)0x7fff001fee4c = t495;
    *(uint8_t*)0x7fff001fee4b = t496;
    *(uint8_t*)0x7fff001fee4a = t497;
    *(uint8_t*)0x7fff001fee49 = t498;
    *(uint64_t*)0x7fff001fee48 = v4906;

    // 0x1416f4b68: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t499;
    *(uint8_t*)0x7fff001fefde = t500;
    *(uint8_t*)0x7fff001fefdd = t501;
    *(uint8_t*)0x7fff001fefdc = t502;
    *(uint8_t*)0x7fff001fefdb = t503;
    *(uint8_t*)0x7fff001fefda = t504;
    *(uint8_t*)0x7fff001fefd9 = t505;
    *(uint64_t*)0x7fff001fefd8 = v5124;

    // 0x1416f4b9b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t506;
    *(uint8_t*)0x7fff001fefe6 = t507;
    *(uint8_t*)0x7fff001fefe5 = t508;
    *(uint8_t*)0x7fff001fefe4 = t509;
    *(uint8_t*)0x7fff001fefe3 = t510;
    *(uint8_t*)0x7fff001fefe2 = t511;
    *(uint8_t*)0x7fff001fefe1 = t512;
    *(uint64_t*)0x7fff001fefe0 = v5179;

    // 0x140aa118f: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v5386;

    // 0x140aa11a2: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5413;

    // 0x140aa11cd: cmp rdx, rax
    *(bytes<0>*)<sym> = t520;

    // 0x140aa11e0: cmp rdx, rax
    *(bytes<0>*)<sym> = t521;

    // 0x140aa11e9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5470;

    // 0x140aa123e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t522;
    *(uint8_t*)0x7fff001feda6 = t523;
    *(uint8_t*)0x7fff001feda5 = t524;
    *(uint8_t*)0x7fff001feda4 = t525;
    *(uint8_t*)0x7fff001feda3 = t526;
    *(uint8_t*)0x7fff001feda2 = t527;
    *(uint8_t*)0x7fff001feda1 = t528;
    *(uint64_t*)0x7fff001feda0 = v5558;

    // 0x140aa1251: cmp rdx, rax
    *(bytes<0>*)<sym> = t529;

    // 0x140aa1257: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5593;

    // 0x140aa1265: cmp rdx, rax
    *(bytes<0>*)<sym> = t530;

    // 0x140aa12d9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5740;

    // 0x140aa130f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5729;

    // 0x140aa1322: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5838;

    // 0x140aa1336: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5426;

    // 0x140aa1348: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v4914;

    // 0x140aa1372: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe29f17fa20130614;

    // 0x140aa1378: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5962;

    // 0x140aa13ec: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v5983;

    // 0x140aa141c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xa9;
    *(uint8_t*)0x7fff001fed5e = 0xf9;
    *(uint8_t*)0x7fff001fed5d = 0x8b;
    *(uint8_t*)0x7fff001fed5c = 0xa8;
    *(uint8_t*)0x7fff001fed5b = 0x91;
    *(uint8_t*)0x7fff001fed5a = 0x1d;
    *(uint8_t*)0x7fff001fed59 = 0x79;
    *(uint64_t*)0x7fff001fed58 = v6028;

    // 0x140aa1479: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa1484: movzx eax, al
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x140aa1487: and ecx, eax
    *(bytes<0>*)<sym> = t533;

    // 0x140aa1489: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t534;
    *(uint8_t*)0x7fff001fed9e = t535;
    *(uint8_t*)0x7fff001fed9d = t536;
    *(uint8_t*)0x7fff001fed9c = t537;
    *(uint8_t*)0x7fff001fed9b = t538;
    *(uint8_t*)0x7fff001fed9a = t539;
    *(uint8_t*)0x7fff001fed99 = t540;
    *(uint64_t*)0x7fff001fed98 = v6281;

    // 0x140aa14c7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6345;

    // 0x140aa14d1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t541;
    *(uint8_t*)0x7fff001fed8e = t542;
    *(uint8_t*)0x7fff001fed8d = t543;
    *(uint8_t*)0x7fff001fed8c = t544;
    *(uint8_t*)0x7fff001fed8b = t545;
    *(uint8_t*)0x7fff001fed8a = t546;
    *(uint8_t*)0x7fff001fed89 = t547;
    *(uint64_t*)0x7fff001fed88 = v6360;

    // 0x140aa14dc: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t548;
    *(uint8_t*)0x7fff001fed4e = t549;
    *(uint8_t*)0x7fff001fed4d = t550;
    *(uint8_t*)0x7fff001fed4c = t551;
    *(uint8_t*)0x7fff001fed4b = t552;
    *(uint8_t*)0x7fff001fed4a = t553;
    *(uint8_t*)0x7fff001fed49 = t554;
    *(uint64_t*)0x7fff001fed48 = v6373;

    // 0x140aa14e7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t555;
    *(uint8_t*)0x7fff001fee26 = t556;
    *(uint8_t*)0x7fff001fee25 = t557;
    *(uint8_t*)0x7fff001fee24 = t558;
    *(uint8_t*)0x7fff001fee23 = t559;
    *(uint8_t*)0x7fff001fee22 = t560;
    *(uint8_t*)0x7fff001fee21 = t561;
    *(uint64_t*)0x7fff001fee20 = v6386;

    // 0x140aa14f2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t562;
    *(uint8_t*)0x7fff001fed36 = t563;
    *(uint8_t*)0x7fff001fed35 = t564;
    *(uint8_t*)0x7fff001fed34 = t565;
    *(uint8_t*)0x7fff001fed33 = t566;
    *(uint8_t*)0x7fff001fed32 = t567;
    *(uint8_t*)0x7fff001fed31 = t568;
    *(uint64_t*)0x7fff001fed30 = v6399;

    // 0x140aa1507: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t569;
    *(uint8_t*)0x7fff001fed2e = t570;
    *(uint8_t*)0x7fff001fed2d = t571;
    *(uint8_t*)0x7fff001fed2c = t572;
    *(uint8_t*)0x7fff001fed2b = t573;
    *(uint8_t*)0x7fff001fed2a = t574;
    *(uint8_t*)0x7fff001fed29 = t575;
    *(uint64_t*)0x7fff001fed28 = v6414;

    // 0x140aa1515: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t576;
    *(uint8_t*)0x7fff001fedd6 = t577;
    *(uint8_t*)0x7fff001fedd5 = t578;
    *(uint8_t*)0x7fff001fedd4 = t579;
    *(uint8_t*)0x7fff001fedd3 = t580;
    *(uint8_t*)0x7fff001fedd2 = t581;
    *(uint8_t*)0x7fff001fedd1 = t582;
    *(uint64_t*)0x7fff001fedd0 = v6427;

    // 0x140aa1520: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t583;
    *(uint8_t*)0x7fff001fed26 = t584;
    *(uint8_t*)0x7fff001fed25 = t585;
    *(uint8_t*)0x7fff001fed24 = t586;
    *(uint8_t*)0x7fff001fed23 = t587;
    *(uint8_t*)0x7fff001fed22 = t588;
    *(uint8_t*)0x7fff001fed21 = t589;
    *(uint64_t*)0x7fff001fed20 = v6440;

    // 0x140aa1538: mov qword ptr [rax + r9], r11
    *(uint8_t*)0x7fff001ff03f = t590;
    *(uint8_t*)0x7fff001ff03e = t591;
    *(uint8_t*)0x7fff001ff03d = t592;
    *(uint8_t*)0x7fff001ff03c = t593;
    *(uint8_t*)0x7fff001ff03b = t594;
    *(uint8_t*)0x7fff001ff03a = t595;
    *(uint8_t*)0x7fff001ff039 = t596;
    *(uint64_t*)0x7fff001ff038 = v5548;

    // 0x140aa158c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff02f = t597;
    *(uint8_t*)0x7fff001ff02e = t598;
    *(uint8_t*)0x7fff001ff02d = t599;
    *(uint8_t*)0x7fff001ff02c = t600;
    *(uint8_t*)0x7fff001ff02b = t601;
    *(uint8_t*)0x7fff001ff02a = t602;
    *(uint8_t*)0x7fff001ff029 = t603;
    *(uint64_t*)0x7fff001ff028 = v6525;

    // 0x140aa1593: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t597;
    *(uint8_t*)0x7fff001fed3e = t598;
    *(uint8_t*)0x7fff001fed3d = t599;
    *(uint8_t*)0x7fff001fed3c = t600;
    *(uint8_t*)0x7fff001fed3b = t601;
    *(uint8_t*)0x7fff001fed3a = t602;
    *(uint8_t*)0x7fff001fed39 = t603;
    *(uint64_t*)0x7fff001fed38 = v6525;

    // 0x140aa15ce: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff037 = t604;
    *(uint8_t*)0x7fff001ff036 = t605;
    *(uint8_t*)0x7fff001ff035 = t606;
    *(uint8_t*)0x7fff001ff034 = t607;
    *(uint8_t*)0x7fff001ff033 = t608;
    *(uint8_t*)0x7fff001ff032 = t609;
    *(uint8_t*)0x7fff001ff031 = t610;
    *(uint64_t*)0x7fff001ff030 = v6546;

    // 0x140aa15fc: mov ecx, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x140aa15ff: xor ecx, 0xe71dfcb7
    *(bytes<0>*)<sym> = t612;

    // 0x140aa1605: add ecx, 0xd3e8c2b8
    *(bytes<0>*)<sym> = t613;

    // 0x140aa1615: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff023 = t614;
    *(uint8_t*)0x7fff001ff022 = t615;
    *(uint8_t*)0x7fff001ff021 = t616;
    *(uint8_t*)0x7fff001ff020 = t617;
    *(uint32_t*)0x7fff001ff020 = v6681;

    // 0x140aa164c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t618;
    *(uint8_t*)0x7fff001fed7e = t619;
    *(uint8_t*)0x7fff001fed7d = t620;
    *(uint8_t*)0x7fff001fed7c = t621;
    *(uint8_t*)0x7fff001fed7b = t622;
    *(uint8_t*)0x7fff001fed7a = t623;
    *(uint8_t*)0x7fff001fed79 = t624;
    *(uint64_t*)0x7fff001fed78 = v5537;

    // 0x140aa166d: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = t625;
    *(uint8_t*)0x7fff001ff00e = t626;
    *(uint8_t*)0x7fff001ff00d = t627;
    *(uint8_t*)0x7fff001ff00c = t628;
    *(uint8_t*)0x7fff001ff00b = t629;
    *(uint8_t*)0x7fff001ff00a = t630;
    *(uint8_t*)0x7fff001ff009 = t631;
    *(uint64_t*)0x7fff001ff008 = v6776;

    // 0x140aa167e: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v6412;

    // 0x140aa16a2: movzx ecx, cl
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x140aa179d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t634;
    *(uint8_t*)0x7fff001fed56 = t635;
    *(uint8_t*)0x7fff001fed55 = t636;
    *(uint8_t*)0x7fff001fed54 = t637;
    *(uint8_t*)0x7fff001fed53 = t638;
    *(uint8_t*)0x7fff001fed52 = t639;
    *(uint8_t*)0x7fff001fed51 = t640;
    *(uint64_t*)0x7fff001fed50 = v7124;

    // 0x140aa17a7: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t641;
    *(uint8_t*)0x7fff001fed46 = t642;
    *(uint8_t*)0x7fff001fed45 = t643;
    *(uint8_t*)0x7fff001fed44 = t644;
    *(uint8_t*)0x7fff001fed43 = t645;
    *(uint8_t*)0x7fff001fed42 = t646;
    *(uint8_t*)0x7fff001fed41 = t647;
    *(uint64_t*)0x7fff001fed40 = v7143;

    // 0x140aa17b1: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t648;
    *(uint8_t*)0x7fff001fedae = t649;
    *(uint8_t*)0x7fff001fedad = t650;
    *(uint8_t*)0x7fff001fedac = t651;
    *(uint8_t*)0x7fff001fedab = t652;
    *(uint8_t*)0x7fff001fedaa = t653;
    *(uint8_t*)0x7fff001feda9 = t654;
    *(uint64_t*)0x7fff001feda8 = v7162;

    // 0x140aa1803: cmp r9, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x140aa180e: and ecx, ebx
    *(bytes<0>*)<sym> = t656;

    // 0x140aa1813: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t657;
    *(uint8_t*)0x7fff001fee0e = t658;
    *(uint8_t*)0x7fff001fee0d = t659;
    *(uint8_t*)0x7fff001fee0c = t660;
    *(uint8_t*)0x7fff001fee0b = t661;
    *(uint8_t*)0x7fff001fee0a = t662;
    *(uint8_t*)0x7fff001fee09 = t663;
    *(uint64_t*)0x7fff001fee08 = v7277;

    // 0x140aa1829: mov ecx, r14d
    *(bytes<0>*)<sym> = t664;

    // 0x140aa1843: movzx ecx, cl
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x140aa1846: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t667;
    *(uint8_t*)0x7fff001fedb6 = t668;
    *(uint8_t*)0x7fff001fedb5 = t669;
    *(uint8_t*)0x7fff001fedb4 = t670;
    *(uint8_t*)0x7fff001fedb3 = t671;
    *(uint8_t*)0x7fff001fedb2 = t672;
    *(uint8_t*)0x7fff001fedb1 = t673;
    *(uint64_t*)0x7fff001fedb0 = v7329;

    // 0x140aa1995: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6c9a1d1f6cebca68;

    // 0x140aa19a8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7748;

    // 0x140aa1a9f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x586649ca64c1251d;

    // 0x140aa1ad3: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8098;

    // 0x140aa1ae1: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x1c;
    *(uint8_t*)0x7fff001fed66 = 0xa0;
    *(uint8_t*)0x7fff001fed65 = 0xeb;
    *(uint8_t*)0x7fff001fed64 = 0x1d;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0xe0;
    *(uint8_t*)0x7fff001fed61 = 0x56;
    *(uint64_t*)0x7fff001fed60 = v8127;

    // 0x140aa1b02: mov eax, r12d
    *(bytes<0>*)<sym> = t674;

    // 0x140aa1b11: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7955;

    // 0x140aa1b1b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t675;
    *(uint8_t*)0x7fff001fed76 = t676;
    *(uint8_t*)0x7fff001fed75 = t677;
    *(uint8_t*)0x7fff001fed74 = t678;
    *(uint8_t*)0x7fff001fed73 = t679;
    *(uint8_t*)0x7fff001fed72 = t680;
    *(uint8_t*)0x7fff001fed71 = t681;
    *(uint64_t*)0x7fff001fed70 = v8204;

    // 0x140aa1b22: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t682;
    *(uint8_t*)0x7fff001fed6e = t683;
    *(uint8_t*)0x7fff001fed6d = t684;
    *(uint8_t*)0x7fff001fed6c = t685;
    *(uint8_t*)0x7fff001fed6b = t686;
    *(uint8_t*)0x7fff001fed6a = t687;
    *(uint8_t*)0x7fff001fed69 = t688;
    *(uint64_t*)0x7fff001fed68 = v7354;

    // 0x140aa1b36: movzx eax, al
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x140aa1b39: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t691;
    *(uint8_t*)0x7fff001fee16 = t692;
    *(uint8_t*)0x7fff001fee15 = t693;
    *(uint8_t*)0x7fff001fee14 = t694;
    *(uint8_t*)0x7fff001fee13 = t695;
    *(uint8_t*)0x7fff001fee12 = t696;
    *(uint8_t*)0x7fff001fee11 = t697;
    *(uint64_t*)0x7fff001fee10 = v8246;

    // 0x140aa1b85: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x7e;
    *(uint8_t*)0x7fff001fee1e = 0xe6;
    *(uint8_t*)0x7fff001fee1d = 0x7;
    *(uint8_t*)0x7fff001fee1c = 0x55;
    *(uint8_t*)0x7fff001fee1b = 0x28;
    *(uint8_t*)0x7fff001fee1a = 0x5c;
    *(uint8_t*)0x7fff001fee19 = 0xe0;
    *(uint64_t*)0x7fff001fee18 = v8341;

    // 0x140aa1bf2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t698;
    *(uint8_t*)0x7fff001fedde = t699;
    *(uint8_t*)0x7fff001feddd = t700;
    *(uint8_t*)0x7fff001feddc = t701;
    *(uint8_t*)0x7fff001feddb = t702;
    *(uint8_t*)0x7fff001fedda = t703;
    *(uint8_t*)0x7fff001fedd9 = t704;
    *(uint64_t*)0x7fff001fedd8 = v8479;

    // 0x140aa1c24: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t705;
    *(uint8_t*)0x7fff001fee26 = t706;
    *(uint8_t*)0x7fff001fee25 = t707;
    *(uint8_t*)0x7fff001fee24 = t708;
    *(uint8_t*)0x7fff001fee23 = t709;
    *(uint8_t*)0x7fff001fee22 = t710;
    *(uint8_t*)0x7fff001fee21 = t711;
    *(uint64_t*)0x7fff001fee20 = v8533;

    // 0x140aa1c2b: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t712;
    *(uint8_t*)0x7fff001fedee = t713;
    *(uint8_t*)0x7fff001feded = t714;
    *(uint8_t*)0x7fff001fedec = t715;
    *(uint8_t*)0x7fff001fedeb = t716;
    *(uint8_t*)0x7fff001fedea = t717;
    *(uint8_t*)0x7fff001fede9 = t718;
    *(uint64_t*)0x7fff001fede8 = v8552;

    // 0x140aa1c37: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8573;

    // 0x140aa1c3e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t719;
    *(uint8_t*)0x7fff001fedfe = t720;
    *(uint8_t*)0x7fff001fedfd = t721;
    *(uint8_t*)0x7fff001fedfc = t722;
    *(uint8_t*)0x7fff001fedfb = t723;
    *(uint8_t*)0x7fff001fedfa = t724;
    *(uint8_t*)0x7fff001fedf9 = t725;
    *(uint64_t*)0x7fff001fedf8 = v8588;

    // 0x140aa1c5a: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t726;
    *(uint8_t*)0x7fff001fedf6 = t727;
    *(uint8_t*)0x7fff001fedf5 = t728;
    *(uint8_t*)0x7fff001fedf4 = t729;
    *(uint8_t*)0x7fff001fedf3 = t730;
    *(uint8_t*)0x7fff001fedf2 = t731;
    *(uint8_t*)0x7fff001fedf1 = t732;
    *(uint64_t*)0x7fff001fedf0 = v8629;

    // 0x140aa1c72: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8285;

    // 0x140aa1d39: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t733;
    *(uint8_t*)0x7fff001fedd6 = t734;
    *(uint8_t*)0x7fff001fedd5 = t735;
    *(uint8_t*)0x7fff001fedd4 = t736;
    *(uint8_t*)0x7fff001fedd3 = t737;
    *(uint8_t*)0x7fff001fedd2 = t738;
    *(uint8_t*)0x7fff001fedd1 = t739;
    *(uint64_t*)0x7fff001fedd0 = v8904;

    // 0x140aa1d3f: movzx r8d, cl
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x140aa1d43: and r8d, 1
    *(bytes<0>*)<sym> = t742;

    // 0x140aa1d70: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t743;
    *(uint8_t*)0x7fff001fee06 = t744;
    *(uint8_t*)0x7fff001fee05 = t745;
    *(uint8_t*)0x7fff001fee04 = t746;
    *(uint8_t*)0x7fff001fee03 = t747;
    *(uint8_t*)0x7fff001fee02 = t748;
    *(uint8_t*)0x7fff001fee01 = t749;
    *(uint64_t*)0x7fff001fee00 = v8980;

    // 0x140aa1d7b: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t743;
    *(uint8_t*)0x7fff001fee46 = t744;
    *(uint8_t*)0x7fff001fee45 = t745;
    *(uint8_t*)0x7fff001fee44 = t746;
    *(uint8_t*)0x7fff001fee43 = t747;
    *(uint8_t*)0x7fff001fee42 = t748;
    *(uint8_t*)0x7fff001fee41 = t749;
    *(uint64_t*)0x7fff001fee40 = v8980;

    // 0x140aa1d7e: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t750;
    *(uint8_t*)0x7fff001fee4e = t751;
    *(uint8_t*)0x7fff001fee4d = t752;
    *(uint8_t*)0x7fff001fee4c = t753;
    *(uint8_t*)0x7fff001fee4b = t754;
    *(uint8_t*)0x7fff001fee4a = t755;
    *(uint8_t*)0x7fff001fee49 = t756;
    *(uint64_t*)0x7fff001fee48 = v8968;

    // 0x140aa1db9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t757;
    *(uint8_t*)0x7fff001fee26 = t758;
    *(uint8_t*)0x7fff001fee25 = t759;
    *(uint8_t*)0x7fff001fee24 = t760;
    *(uint8_t*)0x7fff001fee23 = t761;
    *(uint8_t*)0x7fff001fee22 = t762;
    *(uint8_t*)0x7fff001fee21 = t763;
    *(uint64_t*)0x7fff001fee20 = v9053;

    // 0x140aa1dd4: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t764;
    *(uint8_t*)0x7fff001fee76 = t765;
    *(uint8_t*)0x7fff001fee75 = t766;
    *(uint8_t*)0x7fff001fee74 = t767;
    *(uint8_t*)0x7fff001fee73 = t768;
    *(uint8_t*)0x7fff001fee72 = t769;
    *(uint8_t*)0x7fff001fee71 = t770;
    *(uint64_t*)0x7fff001fee70 = v9097;

    // 0x140aa1e03: mov qword ptr [r10 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t771;
    *(uint8_t*)0x7fff001feece = t772;
    *(uint8_t*)0x7fff001feecd = t773;
    *(uint8_t*)0x7fff001feecc = t774;
    *(uint8_t*)0x7fff001feecb = t775;
    *(uint8_t*)0x7fff001feeca = t776;
    *(uint8_t*)0x7fff001feec9 = t777;
    *(uint64_t*)0x7fff001feec8 = v9150;

    // 0x140aa1e35: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t778;
    *(uint8_t*)0x7fff001fef2e = t779;
    *(uint8_t*)0x7fff001fef2d = t780;
    *(uint8_t*)0x7fff001fef2c = t781;
    *(uint8_t*)0x7fff001fef2b = t782;
    *(uint8_t*)0x7fff001fef2a = t783;
    *(uint8_t*)0x7fff001fef29 = t784;
    *(uint64_t*)0x7fff001fef28 = v9203;

    // 0x140aa1eb9: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t785;
    *(uint8_t*)0x7fff001fef36 = t786;
    *(uint8_t*)0x7fff001fef35 = t787;
    *(uint8_t*)0x7fff001fef34 = t788;
    *(uint8_t*)0x7fff001fef33 = t789;
    *(uint8_t*)0x7fff001fef32 = t790;
    *(uint8_t*)0x7fff001fef31 = t791;
    *(uint64_t*)0x7fff001fef30 = v9371;

    // 0x140aa1eef: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t792;
    *(uint8_t*)0x7fff001fef46 = t793;
    *(uint8_t*)0x7fff001fef45 = t794;
    *(uint8_t*)0x7fff001fef44 = t795;
    *(uint8_t*)0x7fff001fef43 = t796;
    *(uint8_t*)0x7fff001fef42 = t797;
    *(uint8_t*)0x7fff001fef41 = t798;
    *(uint64_t*)0x7fff001fef40 = v9426;

    // 0x140aa1efd: mov qword ptr [r10 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9445;

    // 0x140aa1f0f: mov qword ptr [r10 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t799;
    *(uint8_t*)0x7fff001fefb6 = t800;
    *(uint8_t*)0x7fff001fefb5 = t801;
    *(uint8_t*)0x7fff001fefb4 = t802;
    *(uint8_t*)0x7fff001fefb3 = t803;
    *(uint8_t*)0x7fff001fefb2 = t804;
    *(uint8_t*)0x7fff001fefb1 = t805;
    *(uint64_t*)0x7fff001fefb0 = v9462;

    // 0x140aa1fc1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t806;
    *(uint8_t*)0x7fff001fefde = t807;
    *(uint8_t*)0x7fff001fefdd = t808;
    *(uint8_t*)0x7fff001fefdc = t809;
    *(uint8_t*)0x7fff001fefdb = t810;
    *(uint8_t*)0x7fff001fefda = t811;
    *(uint8_t*)0x7fff001fefd9 = t812;
    *(uint64_t*)0x7fff001fefd8 = v9677;

    // 0x14049a896: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x14049a89b;

    // 0x14049a8a3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x14049a8a7;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t813;
    *(uint8_t*)0x7fff001feff6 = t814;
    *(uint8_t*)0x7fff001feff5 = t815;
    *(uint8_t*)0x7fff001feff4 = t816;
    *(uint8_t*)0x7fff001feff3 = t817;
    *(uint8_t*)0x7fff001feff2 = t818;
    *(uint8_t*)0x7fff001feff1 = t819;
    *(uint64_t*)0x7fff001feff0 = v9938;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t820;
    *(uint8_t*)0x7fff001fefee = t821;
    *(uint8_t*)0x7fff001fefed = t822;
    *(uint8_t*)0x7fff001fefec = t823;
    *(uint8_t*)0x7fff001fefeb = t824;
    *(uint8_t*)0x7fff001fefea = t825;
    *(uint8_t*)0x7fff001fefe9 = t826;
    *(uint64_t*)0x7fff001fefe8 = v9914;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t827;
    *(uint8_t*)0x7fff001fefe6 = t828;
    *(uint8_t*)0x7fff001fefe5 = t829;
    *(uint8_t*)0x7fff001fefe4 = t830;
    *(uint8_t*)0x7fff001fefe3 = t831;
    *(uint8_t*)0x7fff001fefe2 = t832;
    *(uint8_t*)0x7fff001fefe1 = t833;
    *(uint64_t*)0x7fff001fefe0 = v9936;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9912;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t834;
    *(uint8_t*)0x7fff001fefd6 = t835;
    *(uint8_t*)0x7fff001fefd5 = t836;
    *(uint8_t*)0x7fff001fefd4 = t837;
    *(uint8_t*)0x7fff001fefd3 = t838;
    *(uint8_t*)0x7fff001fefd2 = t839;
    *(uint8_t*)0x7fff001fefd1 = t840;
    *(uint64_t*)0x7fff001fefd0 = v9922;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t841;
    *(uint8_t*)0x7fff001fefce = t842;
    *(uint8_t*)0x7fff001fefcd = t843;
    *(uint8_t*)0x7fff001fefcc = t844;
    *(uint8_t*)0x7fff001fefcb = t845;
    *(uint8_t*)0x7fff001fefca = t846;
    *(uint8_t*)0x7fff001fefc9 = t847;
    *(uint64_t*)0x7fff001fefc8 = v9954;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t848;
    *(uint8_t*)0x7fff001fefc6 = t849;
    *(uint8_t*)0x7fff001fefc5 = t850;
    *(uint8_t*)0x7fff001fefc4 = t851;
    *(uint8_t*)0x7fff001fefc3 = t852;
    *(uint8_t*)0x7fff001fefc2 = t853;
    *(uint8_t*)0x7fff001fefc1 = t854;
    *(uint64_t*)0x7fff001fefc0 = v9944;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t855;
    *(uint8_t*)0x7fff001fefbe = t856;
    *(uint8_t*)0x7fff001fefbd = t857;
    *(uint8_t*)0x7fff001fefbc = t858;
    *(uint8_t*)0x7fff001fefbb = t859;
    *(uint8_t*)0x7fff001fefba = t860;
    *(uint8_t*)0x7fff001fefb9 = t861;
    *(uint64_t*)0x7fff001fefb8 = v9952;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t862;
    *(uint8_t*)0x7fff001fef16 = t863;
    *(uint8_t*)0x7fff001fef15 = t864;
    *(uint8_t*)0x7fff001fef14 = t865;
    *(uint8_t*)0x7fff001fef13 = t866;
    *(uint8_t*)0x7fff001fef12 = t867;
    *(uint8_t*)0x7fff001fef11 = t868;
    *(uint64_t*)0x7fff001fef10 = v9958;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = t869;
    *(uint8_t*)0x7fff001feed6 = t870;
    *(uint8_t*)0x7fff001feed5 = t871;
    *(uint8_t*)0x7fff001feed4 = t872;
    *(uint8_t*)0x7fff001feed3 = t873;
    *(uint8_t*)0x7fff001feed2 = t874;
    *(uint8_t*)0x7fff001feed1 = t875;
    *(uint64_t*)0x7fff001feed0 = v10175;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t876;
    *(uint8_t*)0x7fff001feece = t877;
    *(uint8_t*)0x7fff001feecd = t878;
    *(uint8_t*)0x7fff001feecc = t879;
    *(uint8_t*)0x7fff001feecb = t880;
    *(uint8_t*)0x7fff001feeca = t881;
    *(uint8_t*)0x7fff001feec9 = t882;
    *(uint64_t*)0x7fff001feec8 = v10086;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t883;
    *(uint8_t*)0x7fff001feec6 = t884;
    *(uint8_t*)0x7fff001feec5 = t885;
    *(uint8_t*)0x7fff001feec4 = t886;
    *(uint8_t*)0x7fff001feec3 = t887;
    *(uint8_t*)0x7fff001feec2 = t888;
    *(uint8_t*)0x7fff001feec1 = t889;
    *(uint64_t*)0x7fff001feec0 = v10084;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = t890;
    *(uint8_t*)0x7fff001feebe = t891;
    *(uint8_t*)0x7fff001feebd = t892;
    *(uint8_t*)0x7fff001feebc = t893;
    *(uint8_t*)0x7fff001feebb = t894;
    *(uint8_t*)0x7fff001feeba = t895;
    *(uint8_t*)0x7fff001feeb9 = t896;
    *(uint64_t*)0x7fff001feeb8 = v10103;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = t897;
    *(uint8_t*)0x7fff001fee86 = t898;
    *(uint8_t*)0x7fff001fee85 = t899;
    *(uint8_t*)0x7fff001fee84 = t900;
    *(uint8_t*)0x7fff001fee83 = t901;
    *(uint8_t*)0x7fff001fee82 = t902;
    *(uint8_t*)0x7fff001fee81 = t903;
    *(uint64_t*)0x7fff001fee80 = v10337;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v10374;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = t904;
    *(uint8_t*)0x7fff001fee76 = t905;
    *(uint8_t*)0x7fff001fee75 = t906;
    *(uint8_t*)0x7fff001fee74 = t907;
    *(uint8_t*)0x7fff001fee73 = t908;
    *(uint8_t*)0x7fff001fee72 = t909;
    *(uint8_t*)0x7fff001fee71 = t910;
    *(uint64_t*)0x7fff001fee70 = v10387;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t911;
```
