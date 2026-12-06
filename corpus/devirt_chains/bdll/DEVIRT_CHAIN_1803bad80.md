# Devirtualized pseudocode — chain bdll_1803bad80

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bad80` |
| seed | `0x721669938f184c2c` |
| insns_emulated | `4000` |
| expected_insns | `2325` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa885160234277c15` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2198 |
| raw mem_writes | 5144 |
| stmts after lifting | 4276 |
| constant-only writes before fold | 2127 |
| constant-only writes after fold  | 2127 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1503 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa885160234277c17
```

## CSE common sub-expressions

```
    t1 = (v3200 + v3372)
    t2 = (v3202 + v3430)
    t3 = zext<?>(v3580)
    t4 = zext<?>(v3585)
    t5 = (v3593 >> 0x1a)
    t6 = concat(0x0, ((v3611 == 1) ? 0x1 : 0x0))
    t7 = zext<?>(v3619)
    t8 = (v3628 << 0x1a)
    t9 = (v3586 | v3630)
   t10 = (v3644 >> 0x34)
   t11 = concat(0x0, ((v3676 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3680)
   t13 = zext<?>(v3688)
   t14 = (v3689 << 0x34)
   t15 = (v3637 & v3704)
   t16 = (v3706 | v3697)
   t17 = (v3729 - v3713)
   t18 = (v4270 ^ v4266)
   t19 = (v4272 * v4266)
   t20 = (v4283 >> 0x3c)
   t21 = (v4292 >> 0x20)
   t22 = (v4294 >> (zext<64>(extract<7:0>(v4285)) & 0x3f))
   t23 = (v4308 ^ v4312)
   t24 = (v4314 * v4312)
   t25 = (v4325 >> 0x3c)
   t26 = (v4334 >> 0x20)
   t27 = (v4336 >> (zext<64>(extract<7:0>(v4327)) & 0x3f))
   t28 = (v4301 ^ v4279)
   t29 = (v4350 * v4266)
   t30 = (v4343 ^ v4321)
   t31 = (v4361 * v4312)
   t32 = (v4368 ^ v4357)
   t33 = (v4379 ^ v4372)
   t34 = (v4388 ^ v4390)
   t35 = (v4392 * v4390)
   t36 = (v4403 >> 0x3c)
   t37 = (v4412 >> 0x20)
   t38 = (v4414 >> (zext<64>(extract<7:0>(v4405)) & 0x3f))
   t39 = (v4421 ^ v4399)
   t40 = (v4428 * v4390)
   t41 = (v4435 ^ v4357)
   t42 = (v4446 ^ v4439)
   t43 = (v4448 | v4381)
   t44 = concat(0x0, ((v4471 == 1) ? 0x1 : 0x0))
   t45 = (v4486 ^ v4488)
   t46 = (v4490 * v4488)
   t47 = (v4501 >> 0x3c)
   t48 = (v4510 >> 0x20)
   t49 = (v4512 >> (zext<64>(extract<7:0>(v4503)) & 0x3f))
   t50 = (v4519 ^ v4497)
   t51 = (v4526 * v4488)
   t52 = (v4533 ^ v4357)
   t53 = (v4544 ^ v4537)
   t54 = concat(0x0, ((v4551 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4568)
   t56 = (v4589 ^ v4591)
   t57 = (v4593 * v4591)
   t58 = (v4604 >> 0x3c)
   t59 = (v4613 >> 0x20)
   t60 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
   t61 = (v4622 ^ v4600)
   t62 = (v4629 * v4591)
   t63 = (v4636 ^ v4357)
   t64 = (v4640 - v4455)
   t65 = (v4655 + v4647)
   t66 = (v4657 * v4576)
   t67 = (v4665 + v4455)
   t68 = (v4873 - v4669)
   t69 = (v5081 - v4669)
   t70 = (v5146 + v5096)
   t71 = (v5486 - v4669)
   t72 = (v5523 + v5515)
   t73 = (v5553 ^ v5549)
   t74 = (v5555 * v5549)
   t75 = (v5566 >> 0x3c)
   t76 = (v5575 >> 0x20)
   t77 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t78 = (v5591 - v5541)
   t79 = (v5584 ^ v5562)
   t80 = (v5601 * v5549)
   t81 = (v5614 ^ v5612)
   t82 = (v5616 * v5612)
   t83 = (v5627 >> 0x3c)
   t84 = (v5636 >> 0x20)
   t85 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
   t86 = (v5645 ^ v5623)
   t87 = (v5652 * v5612)
   t88 = (v5659 ^ v5608)
   t89 = (v5672 ^ v5670)
   t90 = (v5674 * v5670)
   t91 = (v5685 >> 0x3c)
   t92 = (v5694 >> 0x20)
   t93 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
   t94 = (v5710 ^ v5663)
   t95 = (v5703 ^ v5681)
   t96 = (v5719 * v5670)
   t97 = (v5726 ^ v5608)
   t98 = (v5737 ^ v5730)
   t99 = (v5739 | v5712)
  t100 = concat(0x0, ((v5781 == 1) ? 0x1 : 0x0))
  t101 = (v5787 ^ v5785)
  t102 = (v5789 * v5785)
  t103 = (v5800 >> 0x3c)
  t104 = (v5809 >> 0x20)
  t105 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t106 = (v5818 ^ v5796)
  t107 = (v5832 * v5785)
  t108 = (v5839 ^ v5608)
  t109 = concat(0x0, ((v5865 == 1) ? 0x1 : 0x0))
  t110 = (v5551 ^ v5871)
  t111 = (v5873 * v5871)
  t112 = (v5884 >> 0x3c)
  t113 = (v5893 >> 0x20)
  t114 = (v5895 >> (zext<64>(extract<7:0>(v5886)) & 0x3f))
  t115 = (v5902 ^ v5880)
  t116 = (v5929 * v5871)
  t117 = (v5936 ^ v5608)
  t118 = (v5958 - v4669)
  t119 = (v6000 + v5992)
  t120 = (v4669 + v3057)
  t121 = (v6076 ^ v3109)
  t122 = (v6091 - v6084)
  t123 = (v6108 | v4466)
  t124 = concat(0x0, ((v6115 == 0) ? 0x1 : 0x0))
  t125 = zext<?>(v6251)
  t126 = (v6266 * v6093)
  t127 = (v6084 + v6279)
  t128 = (v6500 - v6283)
  t129 = (v6507 + v6491)
  t130 = (v6093 - v6529)
  t131 = (v6551 - v6283)
  t132 = (v6627 + v6625)
  t133 = (v6637 * v6629)
  t134 = (v6665 - v6639)
  t135 = (v6675 + v6667)
  t136 = (v6677 + v6645)
  t137 = (v6695 | v6697)
  t138 = (v6693 + v6697)
  t139 = (v6706 - v6699)
  t140 = (v6629 - v6639)
  t141 = (v6746 & v6744)
  t142 = (v6710 & v6744)
  t143 = (v6762 >> 0x28)
  t144 = zext<?>(v6782)
  t145 = zext<?>(v6798)
  t146 = (v6712 & v6744)
  t147 = zext<?>(v6822)
  t148 = (v6823 << 0x28)
  t149 = (v6831 | v6807)
  t150 = (v6856 + v6838)
  t151 = (v6874 + v6882)
  t152 = (v6894 + v6639)
  t153 = (v6926 + v6918)
  t154 = zext<?>(v6982)
  t155 = zext<?>(v6990)
  t156 = zext<?>(v6999)
  t157 = zext<?>(v7004)
  t158 = (v7013 >> 0x19)
  t159 = zext<?>(v7031)
  t160 = (v7041 + v7039)
  t161 = (v7062 * v7043)
  t162 = zext<?>(v7090)
  t163 = zext<?>(v7098)
  t164 = (v7108 >> 0x1a)
  t165 = zext<?>(v7135)
  t166 = concat(0x0, (((~(v7153) & ~(v7157)) == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, (((~(v7170) & ~(v7174)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v7178)
  t169 = zext<?>(v7189)
  t170 = zext<?>(v7198)
  t171 = (v7199 << 0x1a)
  t172 = (v7099 | v7209)
  t173 = (v6980 >> 0x33)
  t174 = zext<?>(v7241)
  t175 = zext<?>(v7249)
  t176 = zext<?>(v7257)
  t177 = (v7223 >> 0x34)
  t178 = concat(0x0, (((~(v7288) & ~(v7292)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7296)
  t180 = concat(0x0, ((v7317 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7321)
  t182 = zext<?>(v7329)
  t183 = concat(0x0, (((~(v7346) & ~(v7350)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v7364)
  t185 = zext<?>(v7373)
  t186 = concat(0x0, ((v7394 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7398)
  t188 = zext<?>(v7406)
  t189 = zext<?>(v7414)
  t190 = zext<?>(v7423)
  t191 = zext<?>(v7432)
  t192 = zext<?>(v7441)
  t193 = (v7216 & v7450)
  t194 = (v7470 - v7480)
  t195 = (v7482 + v7452)
  t196 = (v7490 + v7498)
  t197 = (v7442 << 0x34)
  t198 = (v7500 + v7508)
  t199 = (v7527 - v7480)
  t200 = (v7472 - v7480)
  t201 = (v7575 + v7565)
  t202 = (v7589 + v7480)
  t203 = (v7621 + v7613)
  t204 = zext<?>(v7645)
  t205 = (v7646 - v7648)
  t206 = (v7681 - v7683)
  t207 = (v7709 + v7683)
  t208 = (0x36dd7 + (v7896 + v7898))
  t209 = (v8350 & 0xffffffffffffff00)
  t210 = (v8359 | v8352)
  t211 = (v8385 | v8352)
  t212 = (v8394 * v8361)
  t213 = (v8400 * v8361)
  t214 = (v8387 + v8402)
  t215 = (v8417 * v8410)
  t216 = (v8483 * v8408)
  t217 = (v8477 - v8491)
  t218 = (v8507 + v8499)
  t219 = (v8529 + v8521)
  t220 = (v8545 + v8553)
  t221 = (v8396 + v8425)
  t222 = (v8402 - v8425)
  t223 = (v8583 + v8591)
  t224 = (v8599 * v8591)
  t225 = (v8601 + v8583)
  t226 = (v8654 - v8447)
  t227 = (v8672 + v8664)
  t228 = (v8747 + v8739)
  t229 = (v8761 + v8769)
  t230 = (v8783 + v8491)
  t231 = (v8839 + v8831)
  t232 = (v8841 + v7900)
  t233 = (v9300 + v9472)
  t234 = (v9302 + v9530)
  t235 = zext<?>(v9680)
  t236 = zext<?>(v9685)
  t237 = (v9693 >> 0x1a)
  t238 = concat(0x0, ((v9711 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v9719)
  t240 = (v9728 << 0x1a)
  t241 = (v9686 | v9730)
  t242 = (v9744 >> 0x34)
  t243 = concat(0x0, ((v9776 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v9780)
  t245 = zext<?>(v9788)
  t246 = (v9789 << 0x34)
  t247 = (v9737 & v9804)
  t248 = (v9806 | v9797)
  t249 = (v9829 - v9813)
  t250 = (v10370 ^ v10366)
  t251 = (v10372 * v10366)
  t252 = (v10383 >> 0x3c)
  t253 = (v10392 >> 0x20)
  t254 = (v10394 >> (zext<64>(extract<7:0>(v10385)) & 0x3f))
  t255 = (v10408 ^ v10412)
  t256 = (v10414 * v10412)
  t257 = (v10425 >> 0x3c)
  t258 = (v10434 >> 0x20)
  t259 = (v10436 >> (zext<64>(extract<7:0>(v10427)) & 0x3f))
  t260 = (v10401 ^ v10379)
  t261 = (v10450 * v10366)
  t262 = (v10443 ^ v10421)
  t263 = (v10461 * v10412)
  t264 = (v10468 ^ v10457)
  t265 = (v10479 ^ v10472)
  t266 = (v10488 ^ v10490)
  t267 = (v10492 * v10490)
  t268 = (v10503 >> 0x3c)
  t269 = (v10512 >> 0x20)
  t270 = (v10514 >> (zext<64>(extract<7:0>(v10505)) & 0x3f))
  t271 = (v10521 ^ v10499)
  t272 = (v10528 * v10490)
  t273 = (v10535 ^ v10457)
  t274 = (v10546 ^ v10539)
  t275 = (v10548 | v10481)
  t276 = concat(0x0, ((v10571 == 1) ? 0x1 : 0x0))
  t277 = (v10586 ^ v10588)
  t278 = (v10590 * v10588)
  t279 = (v10601 >> 0x3c)
  t280 = (v10610 >> 0x20)
  t281 = (v10612 >> (zext<64>(extract<7:0>(v10603)) & 0x3f))
  t282 = (v10619 ^ v10597)
  t283 = (v10626 * v10588)
  t284 = (v10633 ^ v10457)
  t285 = (v10644 ^ v10637)
  t286 = concat(0x0, ((v10651 == 1) ? 0x1 : 0x0))
  t287 = zext<?>(v10668)
  t288 = (v10689 ^ v10691)
  t289 = (v10693 * v10691)
  t290 = (v10704 >> 0x3c)
  t291 = (v10713 >> 0x20)
  t292 = (v10715 >> (zext<64>(extract<7:0>(v10706)) & 0x3f))
  t293 = (v10722 ^ v10700)
  t294 = (v10729 * v10691)
  t295 = (v10736 ^ v10457)
  t296 = (v10740 - v10555)
  t297 = (v10755 + v10747)
  t298 = (v10757 * v10676)
  t299 = (v10765 + v10555)
  t300 = (v10973 - v10769)
  t301 = (v11181 - v10769)
  t302 = (v11188 - v11000)
  t303 = (v11246 + v11196)
  t304 = (v11586 - v10769)
  t305 = (v11588 - v11000)
  t306 = (v11623 + v11615)
  t307 = (v11637 + v10769)
  t308 = (v11653 ^ v11649)
  t309 = (v11655 * v11649)
  t310 = (v11666 >> 0x3c)
  t311 = (v11675 >> 0x20)
  t312 = (v11677 >> (zext<64>(extract<7:0>(v11668)) & 0x3f))
  t313 = (v11691 - v11641)
  t314 = (v11684 ^ v11662)
  t315 = (v11701 * v11649)
  t316 = (v11714 ^ v11712)
  t317 = (v11716 * v11712)
  t318 = (v11727 >> 0x3c)
  t319 = (v11736 >> 0x20)
  t320 = (v11738 >> (zext<64>(extract<7:0>(v11729)) & 0x3f))
  t321 = (v11745 ^ v11723)
  t322 = (v11752 * v11712)
  t323 = (v11759 ^ v11708)
  t324 = (v11772 ^ v11770)
  t325 = (v11774 * v11770)
  t326 = (v11785 >> 0x3c)
  t327 = (v11794 >> 0x20)
  t328 = (v11796 >> (zext<64>(extract<7:0>(v11787)) & 0x3f))
  t329 = (v11810 ^ v11763)
  t330 = (v11803 ^ v11781)
  t331 = (v11819 * v11770)
  t332 = (v11826 ^ v11708)
  t333 = (v11837 ^ v11830)
  t334 = (v11839 | v11812)
  t335 = concat(0x0, ((v11881 == 1) ? 0x1 : 0x0))
  t336 = (v11887 ^ v11885)
  t337 = (v11889 * v11885)
  t338 = (v11900 >> 0x3c)
  t339 = (v11909 >> 0x20)
  t340 = (v11911 >> (zext<64>(extract<7:0>(v11902)) & 0x3f))
  t341 = concat(0x0, (((v11881 == 1) ? 0x1 : 0x0) & 0x1))
  t342 = (v11918 ^ v11896)
  t343 = (v11932 * v11885)
  t344 = (v11939 ^ v11708)
  t345 = concat(0x0, ((v11965 == 1) ? 0x1 : 0x0))
  t346 = (v11651 ^ v11971)
  t347 = (v11973 * v11971)
  t348 = (v11984 >> 0x3c)
  t349 = (v11993 >> 0x20)
  t350 = (v11995 >> (zext<64>(extract<7:0>(v11986)) & 0x3f))
  t351 = zext<?>(v12010)
  t352 = zext<?>(v12013)
  t353 = (v12002 ^ v11980)
  t354 = (v12032 * v11971)
  t355 = (v12039 ^ v11708)
  t356 = (v12061 - v10769)
  t357 = (v12063 - v11000)
  t358 = (v12087 - v11872)
  t359 = (v12103 + v12095)
  t360 = (v10769 + v9157)
  t361 = (v12113 + v11637)
  t362 = (v12129 + v11872)
  t363 = (v12105 * v12014)
  t364 = (v12137 + v12145)
  t365 = (v12179 ^ v9209)
  t366 = (v12194 - v12187)
  t367 = (v12211 | v10566)
  t368 = concat(0x0, ((v12218 == 0) ? 0x1 : 0x0))
  t369 = zext<?>(v12354)
  t370 = (v12355 | v10983)
  t371 = (v12369 * v12196)
  t372 = (v12187 + v12382)
  t373 = (v12603 - v12386)
  t374 = (v12610 + v12594)
  t375 = (v12196 - v12632)
  t376 = (v12654 - v12386)
  t377 = (v12696 | v11859)
  t378 = (v12672 * v12698)
  t379 = (v12688 + v12705)
  t380 = (v12730 + v12728)
  t381 = (v12740 * v12732)
  t382 = (v12768 - v12742)
  t383 = (v12778 + v12770)
  t384 = (v12780 + v12748)
  t385 = (v12732 - v12742)
  t386 = (v12849 & v12847)
  t387 = (v12813 & v12847)
  t388 = (v12865 >> 0x28)
  t389 = zext<?>(v12885)
  t390 = zext<?>(v12901)
  t391 = zext<?>(v12925)
  t392 = (v12926 << 0x28)
  t393 = (v12959 + v12941)
  t394 = (v12977 + v12985)
  t395 = (v12997 + v12742)
  t396 = (v13029 + v13021)
  t397 = (v12987 * v12698)
  t398 = (v13031 + v13039)
  t399 = zext<?>(v13085)
  t400 = zext<?>(v13093)
  t401 = zext<?>(v13102)
  t402 = zext<?>(v13107)
  t403 = (v13116 >> 0x19)
  t404 = zext<?>(v13134)
  t405 = (v13144 + v13142)
  t406 = (v13165 * v13146)
  t407 = zext<?>(v13193)
  t408 = zext<?>(v13201)
  t409 = (v13211 >> 0x1a)
  t410 = zext<?>(v13238)
  t411 = concat(0x0, (((~(v13256) & ~(v13260)) == 1) ? 0x1 : 0x0))
  t412 = concat(0x0, (((~(v13273) & ~(v13277)) == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v13281)
  t414 = zext<?>(v13292)
  t415 = zext<?>(v13301)
  t416 = (v13302 << 0x1a)
  t417 = (v13202 | v13312)
  t418 = (v13083 >> 0x33)
  t419 = zext<?>(v13344)
  t420 = zext<?>(v13352)
  t421 = zext<?>(v13360)
  t422 = (v13326 >> 0x34)
  t423 = concat(0x0, (((~(v13391) & ~(v13395)) == 1) ? 0x1 : 0x0))
  t424 = zext<?>(v13399)
  t425 = concat(0x0, ((v13420 == 1) ? 0x1 : 0x0))
  t426 = zext<?>(v13424)
  t427 = zext<?>(v13432)
  t428 = concat(0x0, (((~(v13449) & ~(v13453)) == 1) ? 0x1 : 0x0))
  t429 = zext<?>(v13467)
  t430 = zext<?>(v13476)
  t431 = concat(0x0, ((v13497 == 1) ? 0x1 : 0x0))
  t432 = zext<?>(v13501)
  t433 = zext<?>(v13509)
  t434 = zext<?>(v13517)
  t435 = zext<?>(v13526)
  t436 = zext<?>(v13535)
  t437 = zext<?>(v13544)
  t438 = (v13319 & v13553)
  t439 = (v13573 - v13583)
  t440 = (v13585 + v13555)
  t441 = (v13593 + v13601)
  t442 = (v13545 << 0x34)
  t443 = (v13603 + v13611)
  t444 = (v13630 - v13583)
  t445 = (v13575 - v13583)
  t446 = (v13678 + v13668)
  t447 = (v13692 + v13583)
  t448 = (v13724 + v13716)
  t449 = (v13680 * v13734)
  t450 = (v13726 + v13736)
  t451 = zext<?>(v13748)
  t452 = (v13749 - v13751)
  t453 = (v13753 * v13734)
  t454 = (v13761 + v13751)
  t455 = (v13784 - v13786)
  t456 = (v13805 * v13788)
  t457 = (v13812 + v13786)
  t458 = (0x36dd7 + (v13999 + v14001))
  t459 = (v14453 & 0xffffffffffffff00)
  t460 = (v14462 | v14455)
  t461 = (v14488 | v14455)
  t462 = (v14497 * v14464)
  t463 = (v14503 * v14464)
  t464 = (v14490 + v14505)
  t465 = (v14520 * v14513)
  t466 = (v14586 * v14511)
  t467 = (v14580 - v14594)
  t468 = (v14610 + v14602)
  t469 = (v14602 - v14620)
  t470 = (v14632 + v14624)
  t471 = (v14648 + v14656)
  t472 = (v14499 + v14528)
  t473 = (v14505 - v14528)
  t474 = (v14686 + v14694)
  t475 = (v14702 * v14694)
  t476 = (v14704 + v14686)
  t477 = (v14678 + v14698)
  t478 = (v14708 - v14698)
  t479 = (v14724 * v12698)
  t480 = (v14732 + v14716)
  t481 = (v14757 - v14550)
  t482 = (v14775 + v14767)
  t483 = (v14550 + v9157)
  t484 = (v14801 + v14793)
  t485 = (v14777 * v14811)
  t486 = (v14803 + v14813)
  t487 = (v14850 + v14842)
  t488 = (v14842 - v14860)
  t489 = (v14864 + v14872)
  t490 = (v14874 * v14811)
  t491 = (v14886 + v14594)
  t492 = (v14894 + v14620)
  t493 = (v14918 + v14860)
  t494 = (v14926 + v14882)
  t495 = (v14942 + v14934)
  t496 = (v14944 + v14003)
  t497 = concat(extract<63:8>(v15020), 0x1)
  t498 = (v14992 * v15178)
  t499 = (v15184 >> 0x20)
  t500 = (v15193 >> 0x3c)
  t501 = (v15186 >> (zext<64>(extract<7:0>(v15195)) & 0x3f))
  t502 = (v15202 ^ v15180)
  t503 = (v15209 * v15178)
  t504 = (v15216 ^ v15168)
  t505 = (0x23e0 + v15234)
  t506 = (v15257 * v15220)
  t507 = (v15263 ^ v15168)
  t508 = (v15265 ^ v15259)
  t509 = (v15279 * v15220)
  t510 = (v15285 - v15281)
  t511 = extract<63:56>(v2059)
  t512 = extract<55:48>(v2059)
  t513 = extract<47:40>(v2059)
  t514 = extract<39:32>(v2059)
  t515 = extract<31:24>(v2059)
  t516 = extract<23:16>(v2059)
  t517 = extract<15:8>(v2059)
  t518 = extract<63:56>(v2050)
  t519 = extract<55:48>(v2050)
  t520 = extract<47:40>(v2050)
  t521 = extract<39:32>(v2050)
  t522 = extract<31:24>(v2050)
  t523 = extract<23:16>(v2050)
  t524 = extract<15:8>(v2050)
  t525 = extract<63:56>(v2056)
  t526 = extract<55:48>(v2056)
  t527 = extract<47:40>(v2056)
  t528 = extract<39:32>(v2056)
  t529 = extract<31:24>(v2056)
  t530 = extract<23:16>(v2056)
  t531 = extract<15:8>(v2056)
  t532 = extract<63:56>(v2048)
  t533 = extract<55:48>(v2048)
  t534 = extract<47:40>(v2048)
  t535 = extract<39:32>(v2048)
  t536 = extract<31:24>(v2048)
  t537 = extract<23:16>(v2048)
  t538 = extract<15:8>(v2048)
  t539 = extract<63:56>(v2049)
  t540 = extract<55:48>(v2049)
  t541 = extract<47:40>(v2049)
  t542 = extract<39:32>(v2049)
  t543 = extract<31:24>(v2049)
  t544 = extract<23:16>(v2049)
  t545 = extract<15:8>(v2049)
  t546 = extract<63:56>(v2055)
  t547 = extract<55:48>(v2055)
  t548 = extract<47:40>(v2055)
  t549 = extract<39:32>(v2055)
  t550 = extract<31:24>(v2055)
  t551 = extract<23:16>(v2055)
  t552 = extract<15:8>(v2055)
  t553 = extract<63:56>(v2054)
  t554 = extract<55:48>(v2054)
  t555 = extract<47:40>(v2054)
  t556 = extract<39:32>(v2054)
  t557 = extract<31:24>(v2054)
  t558 = extract<23:16>(v2054)
  t559 = extract<15:8>(v2054)
  t560 = extract<63:56>(v2051)
  t561 = extract<55:48>(v2051)
  t562 = extract<47:40>(v2051)
  t563 = extract<39:32>(v2051)
  t564 = extract<31:24>(v2051)
  t565 = extract<23:16>(v2051)
  t566 = extract<15:8>(v2051)
  t567 = extract<63:56>(v2247)
  t568 = extract<55:48>(v2247)
  t569 = extract<47:40>(v2247)
  t570 = extract<39:32>(v2247)
  t571 = extract<31:24>(v2247)
  t572 = extract<23:16>(v2247)
  t573 = extract<15:8>(v2247)
  t574 = extract<63:56>(v2058)
  t575 = extract<55:48>(v2058)
  t576 = extract<47:40>(v2058)
  t577 = extract<39:32>(v2058)
  t578 = extract<31:24>(v2058)
  t579 = extract<23:16>(v2058)
  t580 = extract<15:8>(v2058)
  t581 = extract<63:56>(v2053)
  t582 = extract<55:48>(v2053)
  t583 = extract<47:40>(v2053)
  t584 = extract<39:32>(v2053)
  t585 = extract<31:24>(v2053)
  t586 = extract<23:16>(v2053)
  t587 = extract<15:8>(v2053)
  t588 = extract<63:56>(v2057)
  t589 = extract<55:48>(v2057)
  t590 = extract<47:40>(v2057)
  t591 = extract<39:32>(v2057)
  t592 = extract<31:24>(v2057)
  t593 = extract<23:16>(v2057)
  t594 = extract<15:8>(v2057)
  t595 = extract<63:56>(v3070)
  t596 = extract<55:48>(v3070)
  t597 = extract<47:40>(v3070)
  t598 = extract<39:32>(v3070)
  t599 = extract<31:24>(v3070)
  t600 = extract<23:16>(v3070)
  t601 = extract<15:8>(v3070)
  t602 = extract<63:56>(v3083)
  t603 = extract<55:48>(v3083)
  t604 = extract<47:40>(v3083)
  t605 = extract<39:32>(v3083)
  t606 = extract<31:24>(v3083)
  t607 = extract<23:16>(v3083)
  t608 = extract<15:8>(v3083)
  t609 = extract<63:56>(v3109)
  t610 = extract<55:48>(v3109)
  t611 = extract<47:40>(v3109)
  t612 = extract<39:32>(v3109)
  t613 = extract<31:24>(v3109)
  t614 = extract<23:16>(v3109)
  t615 = extract<15:8>(v3109)
  t616 = extract<63:56>(v3122)
  t617 = extract<55:48>(v3122)
  t618 = extract<47:40>(v3122)
  t619 = extract<39:32>(v3122)
  t620 = extract<31:24>(v3122)
  t621 = extract<23:16>(v3122)
  t622 = extract<15:8>(v3122)
  t623 = extract<63:56>(v3135)
  t624 = extract<55:48>(v3135)
  t625 = extract<47:40>(v3135)
  t626 = extract<39:32>(v3135)
  t627 = extract<31:24>(v3135)
  t628 = extract<23:16>(v3135)
  t629 = extract<15:8>(v3135)
  t630 = extract<63:56>(v3148)
  t631 = extract<55:48>(v3148)
  t632 = extract<47:40>(v3148)
  t633 = extract<39:32>(v3148)
  t634 = extract<31:24>(v3148)
  t635 = extract<23:16>(v3148)
  t636 = extract<15:8>(v3148)
  t637 = extract<63:56>(v3161)
  t638 = extract<55:48>(v3161)
  t639 = extract<47:40>(v3161)
  t640 = extract<39:32>(v3161)
  t641 = extract<31:24>(v3161)
  t642 = extract<23:16>(v3161)
  t643 = extract<15:8>(v3161)
  t644 = extract<63:56>(v3187)
  t645 = extract<55:48>(v3187)
  t646 = extract<47:40>(v3187)
  t647 = extract<39:32>(v3187)
  t648 = extract<31:24>(v3187)
  t649 = extract<23:16>(v3187)
  t650 = extract<15:8>(v3187)
  t651 = extract<63:56>(v3391)
  t652 = extract<55:48>(v3391)
  t653 = extract<47:40>(v3391)
  t654 = extract<39:32>(v3391)
  t655 = extract<31:24>(v3391)
  t656 = extract<23:16>(v3391)
  t657 = extract<15:8>(v3391)
  t658 = extract<63:56>(v3449)
  t659 = extract<55:48>(v3449)
  t660 = extract<47:40>(v3449)
  t661 = extract<39:32>(v3449)
  t662 = extract<31:24>(v3449)
  t663 = extract<23:16>(v3449)
  t664 = extract<15:8>(v3449)
  t665 = extract<31:0>((0x34 + v3578))
  t666 = (v3580 & 0x3ffffff)
  t667 = (v3585 - 0x34)
  t668 = (extract<31:0>(v3595) + extract<31:0>(v3617))
  t669 = (v3619 & 0x3ffffff)
  t670 = (extract<31:0>(v3678) & extract<31:0>(v3617))
  t671 = (v3680 + extract<31:0>(v3646))
  t672 = extract<63:56>(v4466)
  t673 = extract<55:48>(v4466)
  t674 = extract<47:40>(v4466)
  t675 = extract<39:32>(v4466)
  t676 = extract<31:24>(v4466)
  t677 = extract<23:16>(v4466)
  t678 = extract<15:8>(v4466)
  t679 = extract<63:56>(v4546)
  t680 = extract<55:48>(v4546)
  t681 = extract<47:40>(v4546)
  t682 = extract<39:32>(v4546)
  t683 = extract<31:24>(v4546)
  t684 = extract<23:16>(v4546)
  t685 = extract<15:8>(v4546)
  t686 = (extract<31:0>(v4566) & extract<31:0>(v4484))
  t687 = extract<63:56>(v4569)
  t688 = extract<55:48>(v4569)
  t689 = extract<47:40>(v4569)
  t690 = extract<39:32>(v4569)
  t691 = extract<31:24>(v4568)
  t692 = extract<23:16>(v4568)
  t693 = extract<15:8>(v4568)
  t694 = (v5843 - v5850)
  t695 = extract<63:56>(v5940)
  t696 = extract<55:48>(v5940)
  t697 = extract<47:40>(v5940)
  t698 = extract<39:32>(v5940)
  t699 = extract<31:24>(v5940)
  t700 = extract<23:16>(v5940)
  t701 = extract<15:8>(v5940)
  t702 = extract<63:56>(v6046)
  t703 = extract<55:48>(v6046)
  t704 = extract<47:40>(v6046)
  t705 = extract<39:32>(v6046)
  t706 = extract<31:24>(v6046)
  t707 = extract<23:16>(v6046)
  t708 = extract<15:8>(v6046)
  t709 = (extract<31:0>(v6117) & 0x1)
  t710 = extract<63:56>(v6259)
  t711 = extract<55:48>(v6259)
  t712 = extract<47:40>(v6259)
  t713 = extract<39:32>(v6259)
  t714 = extract<31:24>(v6251)
  t715 = extract<23:16>(v6251)
  t716 = extract<15:8>(v6251)
  t717 = (0x4a1019 | extract<31:0>(v6764))
  t718 = (v6755 - v6748)
  t719 = ((0x4a1019 + extract<31:0>(v6764)) + zext<?>(v6792))
  t720 = (v6755 - v6807)
  t721 = (v6798 - (v6782 + zext<?>(v6816)))
  t722 = extract<63:56>(v6838)
  t723 = extract<55:48>(v6838)
  t724 = extract<47:40>(v6838)
  t725 = extract<39:32>(v6838)
  t726 = extract<31:24>(v6838)
  t727 = extract<23:16>(v6838)
  t728 = extract<15:8>(v6838)
  t729 = extract<63:56>(v6940)
  t730 = extract<55:48>(v6940)
  t731 = extract<47:40>(v6940)
  t732 = extract<39:32>(v6940)
  t733 = extract<31:24>(v6940)
  t734 = extract<23:16>(v6940)
  t735 = extract<15:8>(v6940)
  t736 = (0xfa73abcc & extract<31:0>(v6980))
  t737 = (v6982 + v6982)
  t738 = extract<31:0>((v6970 + v6980))
  t739 = (v6999 - v6990)
  t740 = (extract<31:0>(v7015) & 0xffdb0dfd)
  t741 = extract<63:56>(v7043)
  t742 = extract<55:48>(v7043)
  t743 = extract<47:40>(v7043)
  t744 = extract<39:32>(v7043)
  t745 = extract<31:24>(v7043)
  t746 = extract<23:16>(v7043)
  t747 = extract<15:8>(v7043)
  t748 = extract<63:56>(v7064)
  t749 = extract<55:48>(v7064)
  t750 = extract<47:40>(v7064)
  t751 = extract<39:32>(v7064)
  t752 = extract<31:24>(v7064)
  t753 = extract<23:16>(v7064)
  t754 = extract<15:8>(v7064)
  t755 = (v6999 & 0x3ffffff)
  t756 = (v7004 & 0x3ffffff)
  t757 = (0xffed86fe + extract<31:0>(v7110))
  t758 = (0x273abcc - v7090)
  t759 = (v7098 - v7090)
  t760 = (v7135 + extract<31:0>(v7159))
  t761 = (v7178 - v7031)
  t762 = (v7189 - extract<31:0>(v7176))
  t763 = (extract<31:0>(v7225) & 0x12ff)
  t764 = (v7178 & 0x3ffffff)
  t765 = (v7198 & 0x3ffffff)
  t766 = (0x3ed86fe - v7249)
  t767 = (extract<31:0>(v7110) + extract<31:0>(v7159))
  t768 = (v7296 & 0x3ffffff)
  t769 = (extract<31:0>(v7319) & extract<31:0>(v7159))
  t770 = (v7321 | extract<31:0>(v7294))
  t771 = (v7257 - v7249)
  t772 = (v7031 + extract<31:0>(v7176))
  t773 = -(v7364)
  t774 = (v7373 & 0x3ffffff)
  t775 = (extract<31:0>(v7396) & extract<31:0>(v7176))
  t776 = (v7398 | extract<31:0>(v7352))
  t777 = (v7406 + v7241)
  t778 = (0x97f + extract<31:0>(v7265))
  t779 = (v7423 + v7329)
  t780 = (v7432 - v7414)
  t781 = extract<31:0>(v3070)
  t782 = extract<63:56>(v7900)
  t783 = extract<55:48>(v7900)
  t784 = extract<47:40>(v7900)
  t785 = extract<39:32>(v7900)
  t786 = extract<31:24>(v7900)
  t787 = extract<23:16>(v7900)
  t788 = extract<15:8>(v7900)
  t789 = extract<63:56>(v6617)
  t790 = extract<55:48>(v6617)
  t791 = extract<47:40>(v6617)
  t792 = extract<39:32>(v6617)
  t793 = extract<31:24>(v6617)
  t794 = extract<23:16>(v6617)
  t795 = extract<15:8>(v6617)
  t796 = extract<63:56>(v7937)
  t797 = extract<55:48>(v7937)
  t798 = extract<47:40>(v7937)
  t799 = extract<39:32>(v7937)
  t800 = extract<31:24>(v7937)
  t801 = extract<23:16>(v7937)
  t802 = extract<15:8>(v7937)
  t803 = extract<63:56>(v7637)
  t804 = extract<55:48>(v7637)
  t805 = extract<47:40>(v7637)
  t806 = extract<39:32>(v7637)
  t807 = extract<31:24>(v7637)
  t808 = extract<23:16>(v7637)
  t809 = extract<15:8>(v7637)
  t810 = extract<63:56>(v7662)
  t811 = extract<55:48>(v7662)
  t812 = extract<47:40>(v7662)
  t813 = extract<39:32>(v7662)
  t814 = extract<31:24>(v7662)
  t815 = extract<23:16>(v7662)
  t816 = extract<15:8>(v7662)
  t817 = extract<63:56>(v7713)
  t818 = extract<55:48>(v7713)
  t819 = extract<47:40>(v7713)
  t820 = extract<39:32>(v7713)
  t821 = extract<31:24>(v7713)
  t822 = extract<23:16>(v7713)
  t823 = extract<15:8>(v7713)
  t824 = extract<63:56>(v8633)
  t825 = extract<55:48>(v8633)
  t826 = extract<47:40>(v8633)
  t827 = extract<39:32>(v8633)
  t828 = extract<31:24>(v8633)
  t829 = extract<23:16>(v8633)
  t830 = extract<15:8>(v8633)
  t831 = extract<63:56>(v8865)
  t832 = extract<55:48>(v8865)
  t833 = extract<47:40>(v8865)
  t834 = extract<39:32>(v8865)
  t835 = extract<31:24>(v8865)
  t836 = extract<23:16>(v8865)
  t837 = extract<15:8>(v8865)
  t838 = extract<63:56>(v9157)
  t839 = extract<55:48>(v9157)
  t840 = extract<47:40>(v9157)
  t841 = extract<39:32>(v9157)
  t842 = extract<31:24>(v9157)
  t843 = extract<23:16>(v9157)
  t844 = extract<15:8>(v9157)
  t845 = extract<63:56>(v9170)
  t846 = extract<55:48>(v9170)
  t847 = extract<47:40>(v9170)
  t848 = extract<39:32>(v9170)
  t849 = extract<31:24>(v9170)
  t850 = extract<23:16>(v9170)
  t851 = extract<15:8>(v9170)
  t852 = extract<63:56>(v9183)
  t853 = extract<55:48>(v9183)
  t854 = extract<47:40>(v9183)
  t855 = extract<39:32>(v9183)
  t856 = extract<31:24>(v9183)
  t857 = extract<23:16>(v9183)
  t858 = extract<15:8>(v9183)
  t859 = extract<63:56>(v9209)
  t860 = extract<55:48>(v9209)
  t861 = extract<47:40>(v9209)
  t862 = extract<39:32>(v9209)
  t863 = extract<31:24>(v9209)
  t864 = extract<23:16>(v9209)
  t865 = extract<15:8>(v9209)
  t866 = extract<63:56>(v9222)
  t867 = extract<55:48>(v9222)
  t868 = extract<47:40>(v9222)
  t869 = extract<39:32>(v9222)
  t870 = extract<31:24>(v9222)
  t871 = extract<23:16>(v9222)
  t872 = extract<15:8>(v9222)
  t873 = extract<63:56>(v9235)
  t874 = extract<55:48>(v9235)
  t875 = extract<47:40>(v9235)
  t876 = extract<39:32>(v9235)
  t877 = extract<31:24>(v9235)
  t878 = extract<23:16>(v9235)
  t879 = extract<15:8>(v9235)
  t880 = extract<63:56>(v9248)
  t881 = extract<55:48>(v9248)
  t882 = extract<47:40>(v9248)
  t883 = extract<39:32>(v9248)
  t884 = extract<31:24>(v9248)
  t885 = extract<23:16>(v9248)
  t886 = extract<15:8>(v9248)
  t887 = extract<63:56>(v9261)
  t888 = extract<55:48>(v9261)
  t889 = extract<47:40>(v9261)
  t890 = extract<39:32>(v9261)
  t891 = extract<31:24>(v9261)
  t892 = extract<23:16>(v9261)
  t893 = extract<15:8>(v9261)
  t894 = extract<63:56>(v9287)
  t895 = extract<55:48>(v9287)
  t896 = extract<47:40>(v9287)
  t897 = extract<39:32>(v9287)
  t898 = extract<31:24>(v9287)
  t899 = extract<23:16>(v9287)
  t900 = extract<15:8>(v9287)
  t901 = extract<63:56>(v9491)
  t902 = extract<55:48>(v9491)
  t903 = extract<47:40>(v9491)
  t904 = extract<39:32>(v9491)
  t905 = extract<31:24>(v9491)
  t906 = extract<23:16>(v9491)
  t907 = extract<15:8>(v9491)
  t908 = extract<63:56>(v9549)
  t909 = extract<55:48>(v9549)
  t910 = extract<47:40>(v9549)
  t911 = extract<39:32>(v9549)
  t912 = extract<31:24>(v9549)
  t913 = extract<23:16>(v9549)
  t914 = extract<15:8>(v9549)
  t915 = extract<31:0>((0x34 + v9678))
  t916 = (v9680 & 0x3ffffff)
  t917 = (v9685 - 0x34)
  t918 = (extract<31:0>(v9695) + extract<31:0>(v9717))
  t919 = (v9719 & 0x3ffffff)
  t920 = (extract<31:0>(v9778) & extract<31:0>(v9717))
  t921 = (v9780 + extract<31:0>(v9746))
  t922 = extract<63:56>(v10566)
  t923 = extract<55:48>(v10566)
  t924 = extract<47:40>(v10566)
  t925 = extract<39:32>(v10566)
  t926 = extract<31:24>(v10566)
  t927 = extract<23:16>(v10566)
  t928 = extract<15:8>(v10566)
  t929 = extract<63:56>(v10646)
  t930 = extract<55:48>(v10646)
  t931 = extract<47:40>(v10646)
  t932 = extract<39:32>(v10646)
  t933 = extract<31:24>(v10646)
  t934 = extract<23:16>(v10646)
  t935 = extract<15:8>(v10646)
  t936 = (extract<31:0>(v10666) & extract<31:0>(v10584))
  t937 = extract<63:56>(v10669)
  t938 = extract<55:48>(v10669)
  t939 = extract<47:40>(v10669)
  t940 = extract<39:32>(v10669)
  t941 = extract<31:24>(v10668)
  t942 = extract<23:16>(v10668)
  t943 = extract<15:8>(v10668)
  t944 = extract<63:56>(v11000)
  t945 = extract<55:48>(v11000)
  t946 = extract<47:40>(v11000)
  t947 = extract<39:32>(v11000)
  t948 = extract<31:24>(v11000)
  t949 = extract<23:16>(v11000)
  t950 = extract<15:8>(v11000)
  t951 = (v11943 - v11950)
  t952 = (((v11881 == 1) ? 0x1 : 0x0) & 0x1)
  t953 = zext<?>(v12009)
  t954 = (extract<31:0>(v11969) & v12010)
  t955 = extract<63:56>(v12014)
  t956 = extract<55:48>(v12014)
  t957 = extract<47:40>(v12014)
  t958 = extract<39:32>(v12014)
  t959 = extract<31:24>(v12013)
  t960 = extract<23:16>(v12013)
  t961 = extract<15:8>(v12013)
  t962 = extract<63:56>(v12043)
  t963 = extract<55:48>(v12043)
  t964 = extract<47:40>(v12043)
  t965 = extract<39:32>(v12043)
  t966 = extract<31:24>(v12043)
  t967 = extract<23:16>(v12043)
  t968 = extract<15:8>(v12043)
  t969 = extract<63:56>(v12149)
  t970 = extract<55:48>(v12149)
  t971 = extract<47:40>(v12149)
  t972 = extract<39:32>(v12149)
  t973 = extract<31:24>(v12149)
  t974 = extract<23:16>(v12149)
  t975 = extract<15:8>(v12149)
  t976 = (extract<31:0>(v12220) & 0x1)
  t977 = extract<63:56>(v12362)
  t978 = extract<55:48>(v12362)
  t979 = extract<47:40>(v12362)
  t980 = extract<39:32>(v12362)
  t981 = extract<31:24>(v12362)
  t982 = extract<23:16>(v12362)
  t983 = extract<15:8>(v12362)
  t984 = extract<63:56>(v12698)
  t985 = extract<55:48>(v12698)
  t986 = extract<47:40>(v12698)
  t987 = extract<39:32>(v12698)
  t988 = extract<31:24>(v12698)
  t989 = extract<23:16>(v12698)
  t990 = extract<15:8>(v12698)
  t991 = extract<31:0>(v12867)
  t992 = (v12858 - v12851)
  t993 = (extract<31:0>(v12867) + zext<?>(v12895))
  t994 = (v12901 - (v12885 + zext<?>(v12919)))
  t995 = extract<63:56>(v12941)
  t996 = extract<55:48>(v12941)
  t997 = extract<47:40>(v12941)
  t998 = extract<39:32>(v12941)
  t999 = extract<31:24>(v12941)
  t1000 = extract<23:16>(v12941)
  t1001 = extract<15:8>(v12941)
  t1002 = extract<63:56>(v13043)
  t1003 = extract<55:48>(v13043)
  t1004 = extract<47:40>(v13043)
  t1005 = extract<39:32>(v13043)
  t1006 = extract<31:24>(v13043)
  t1007 = extract<23:16>(v13043)
  t1008 = extract<15:8>(v13043)
  t1009 = (0x95368015 & extract<31:0>(v13083))
  t1010 = (v13085 + v13085)
  t1011 = extract<31:0>((v13073 + v13083))
  t1012 = (v13102 - v13093)
  t1013 = (extract<31:0>(v13118) & 0xb75a804a)
  t1014 = extract<63:56>(v13146)
  t1015 = extract<55:48>(v13146)
  t1016 = extract<47:40>(v13146)
  t1017 = extract<39:32>(v13146)
  t1018 = extract<31:24>(v13146)
  t1019 = extract<23:16>(v13146)
  t1020 = extract<15:8>(v13146)
  t1021 = extract<63:56>(v13167)
  t1022 = extract<55:48>(v13167)
  t1023 = extract<47:40>(v13167)
  t1024 = extract<39:32>(v13167)
  t1025 = extract<31:24>(v13167)
  t1026 = extract<23:16>(v13167)
  t1027 = extract<15:8>(v13167)
  t1028 = (v13102 & 0x3ffffff)
  t1029 = (v13107 & 0x3ffffff)
  t1030 = (0x5bad4025 + extract<31:0>(v13213))
  t1031 = (0x1368015 - v13193)
  t1032 = (v13201 - v13193)
  t1033 = (v13238 + extract<31:0>(v13262))
  t1034 = (v13281 - v13134)
  t1035 = (v13292 - extract<31:0>(v13279))
  t1036 = (extract<31:0>(v13328) & 0x15ad)
  t1037 = (v13281 & 0x3ffffff)
  t1038 = (v13301 & 0x3ffffff)
  t1039 = (0x3ad4025 - v13352)
  t1040 = (extract<31:0>(v13213) + extract<31:0>(v13262))
  t1041 = (v13399 & 0x3ffffff)
  t1042 = (extract<31:0>(v13422) & extract<31:0>(v13262))
  t1043 = (v13424 | extract<31:0>(v13397))
  t1044 = (v13360 - v13352)
  t1045 = (v13134 + extract<31:0>(v13279))
  t1046 = -(v13467)
  t1047 = (v13476 & 0x3ffffff)
  t1048 = (extract<31:0>(v13499) & extract<31:0>(v13279))
  t1049 = (v13501 | extract<31:0>(v13455))
  t1050 = (v13509 + v13344)
  t1051 = (0xad6 + extract<31:0>(v13368))
  t1052 = (v13526 + v13432)
  t1053 = (v13535 - v13517)
  t1054 = extract<31:0>(v9170)
  t1055 = extract<63:56>(v14003)
  t1056 = extract<55:48>(v14003)
  t1057 = extract<47:40>(v14003)
  t1058 = extract<39:32>(v14003)
  t1059 = extract<31:24>(v14003)
  t1060 = extract<23:16>(v14003)
  t1061 = extract<15:8>(v14003)
  t1062 = extract<63:56>(v12720)
  t1063 = extract<55:48>(v12720)
  t1064 = extract<47:40>(v12720)
  t1065 = extract<39:32>(v12720)
  t1066 = extract<31:24>(v12720)
  t1067 = extract<23:16>(v12720)
  t1068 = extract<15:8>(v12720)
  t1069 = extract<63:56>(v14040)
  t1070 = extract<55:48>(v14040)
  t1071 = extract<47:40>(v14040)
  t1072 = extract<39:32>(v14040)
  t1073 = extract<31:24>(v14040)
  t1074 = extract<23:16>(v14040)
  t1075 = extract<15:8>(v14040)
  t1076 = extract<63:56>(v13740)
  t1077 = extract<55:48>(v13740)
  t1078 = extract<47:40>(v13740)
  t1079 = extract<39:32>(v13740)
  t1080 = extract<31:24>(v13740)
  t1081 = extract<23:16>(v13740)
  t1082 = extract<15:8>(v13740)
  t1083 = extract<63:56>(v13765)
  t1084 = extract<55:48>(v13765)
  t1085 = extract<47:40>(v13765)
  t1086 = extract<39:32>(v13765)
  t1087 = extract<31:24>(v13765)
  t1088 = extract<23:16>(v13765)
  t1089 = extract<15:8>(v13765)
  t1090 = extract<63:56>(v13816)
  t1091 = extract<55:48>(v13816)
  t1092 = extract<47:40>(v13816)
  t1093 = extract<39:32>(v13816)
  t1094 = extract<31:24>(v13816)
  t1095 = extract<23:16>(v13816)
  t1096 = extract<15:8>(v13816)
  t1097 = extract<63:56>(v14736)
  t1098 = extract<55:48>(v14736)
  t1099 = extract<47:40>(v14736)
  t1100 = extract<39:32>(v14736)
  t1101 = extract<31:24>(v14736)
  t1102 = extract<23:16>(v14736)
  t1103 = extract<15:8>(v14736)
  t1104 = extract<63:56>(v14817)
  t1105 = extract<55:48>(v14817)
  t1106 = extract<47:40>(v14817)
  t1107 = extract<39:32>(v14817)
  t1108 = extract<31:24>(v14817)
  t1109 = extract<23:16>(v14817)
  t1110 = extract<15:8>(v14817)
  t1111 = extract<63:56>(v15008)
  t1112 = extract<55:48>(v15008)
  t1113 = extract<47:40>(v15008)
  t1114 = extract<39:32>(v15008)
  t1115 = extract<31:24>(v15008)
  t1116 = extract<23:16>(v15008)
  t1117 = extract<15:8>(v15008)
  t1118 = extract<63:56>(v15012)
  t1119 = extract<55:48>(v15012)
  t1120 = extract<47:40>(v15012)
  t1121 = extract<39:32>(v15012)
  t1122 = extract<31:24>(v15012)
  t1123 = extract<23:16>(v15012)
  t1124 = extract<15:8>(v15012)
  t1125 = extract<63:56>(v15032)
  t1126 = extract<55:48>(v15032)
  t1127 = extract<47:40>(v15032)
  t1128 = extract<39:32>(v15032)
  t1129 = extract<31:24>(v15032)
  t1130 = extract<23:16>(v15032)
  t1131 = extract<15:8>(v15032)
  t1132 = extract<63:56>(v15028)
  t1133 = extract<55:48>(v15028)
  t1134 = extract<47:40>(v15028)
  t1135 = extract<39:32>(v15028)
  t1136 = extract<31:24>(v15028)
  t1137 = extract<23:16>(v15028)
  t1138 = extract<15:8>(v15028)
  t1139 = extract<63:56>(v14986)
  t1140 = extract<55:48>(v14986)
  t1141 = extract<47:40>(v14986)
  t1142 = extract<39:32>(v14986)
  t1143 = extract<31:24>(v14986)
  t1144 = extract<23:16>(v14986)
  t1145 = extract<15:8>(v14986)
  t1146 = extract<63:56>(v15042)
  t1147 = extract<55:48>(v15042)
  t1148 = extract<47:40>(v15042)
  t1149 = extract<39:32>(v15042)
  t1150 = extract<31:24>(v15042)
  t1151 = extract<23:16>(v15042)
  t1152 = extract<15:8>(v15042)
  t1153 = extract<63:56>(v15020)
  t1154 = extract<55:48>(v15020)
  t1155 = extract<47:40>(v15020)
  t1156 = extract<39:32>(v15020)
  t1157 = extract<31:24>(v15020)
  t1158 = extract<23:16>(v15020)
  t1159 = extract<15:8>(v15020)
  t1160 = extract<31:24>(v15014)
  t1161 = extract<23:16>(v15014)
  t1162 = extract<15:8>(v15014)
  t1163 = extract<31:0>(v15014)
  t1164 = extract<7:0>(v15014)
  t1165 = extract<7:0>(v15281)
  t1166 = (0x2 * extract<7:0>(v15281))
  t1167 = (0x3 * extract<7:0>(v15281))
  t1168 = (0x4 * extract<7:0>(v15281))
  t1169 = (0x5 * extract<7:0>(v15281))
  t1170 = (0x6 * extract<7:0>(v15281))
  t1171 = (0x7 * extract<7:0>(v15281))
  t1172 = (0x8 * extract<7:0>(v15281))
  t1173 = (0x9 * extract<7:0>(v15281))
  t1174 = (0xa * extract<7:0>(v15281))
  t1175 = (0xb * extract<7:0>(v15281))
  t1176 = (0xc * extract<7:0>(v15281))
  t1177 = (0xd * extract<7:0>(v15281))
  t1178 = (0xe * extract<7:0>(v15281))
  t1179 = (0xf * extract<7:0>(v15281))
  t1180 = (0x10 * extract<7:0>(v15281))
  t1181 = (0x11 * extract<7:0>(v15281))
  t1182 = (0x12 * extract<7:0>(v15281))
  t1183 = (0x13 * extract<7:0>(v15281))
  t1184 = (0x14 * extract<7:0>(v15281))
  t1185 = (0x15 * extract<7:0>(v15281))
  t1186 = (0x16 * extract<7:0>(v15281))
  t1187 = (0x17 * extract<7:0>(v15281))
  t1188 = (0x18 * extract<7:0>(v15281))
  t1189 = (0x19 * extract<7:0>(v15281))
  t1190 = (0x1a * extract<7:0>(v15281))
  t1191 = (0x1b * extract<7:0>(v15281))
  t1192 = (0x1c * extract<7:0>(v15281))
  t1193 = (0x1d * extract<7:0>(v15281))
  t1194 = (0x1e * extract<7:0>(v15281))
  t1195 = (0x1f * extract<7:0>(v15281))
  t1196 = (0x20 * extract<7:0>(v15281))
  t1197 = (0x21 * extract<7:0>(v15281))
  t1198 = (0x22 * extract<7:0>(v15281))
  t1199 = (0x23 * extract<7:0>(v15281))
  t1200 = (0x24 * extract<7:0>(v15281))
  t1201 = (0x25 * extract<7:0>(v15281))
  t1202 = (0x26 * extract<7:0>(v15281))
  t1203 = (0x27 * extract<7:0>(v15281))
  t1204 = (0x28 * extract<7:0>(v15281))
  t1205 = (0x29 * extract<7:0>(v15281))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815fe077: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180857f11: mov rbp, rsp
    rbp = v2770;

    // 0x180857f1b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180857f4a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180857fa7: mov r13, rsi
    r13 = v2838;

    // 0x180857faa: mov r11, rsi
    r11 = v2838;

    // 0x180857fb7: mov rsi, r8
    rsi = v2878;

    // 0x180857fca: sub rdi, rdx
    rdi = v2959;

    // 0x180858015: add rdi, r10
    rdi = v3023;

    // 0x180858018: mov r10, rsi
    r10 = v2948;

    // 0x18085801b: add rdx, rsi
    rdx = v2948;

    // 0x180858022: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x18085802d: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180858039: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x180858042: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18085804e: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18085805d: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180858069: mov r9, qword ptr [r12 + 0xc8]
    r9 = v2051;

    // 0x180858078: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180858084: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180858093: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18085809f: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x1808580ae: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1808580b3: mov r9, qword ptr [r12 + 0x80]
    r9 = v2049;

    // 0x1808580bf: mov rdx, r8
    rdx = v3096;

    // 0x180858114: sub rdi, r14
    rdi = v3292;

    // 0x180858124: mov r8, rdx
    r8 = v3310;

    // 0x180858127: mov r10, r11
    r10 = v2927;

    // 0x18085812d: mov rdi, r10
    rdi = v3322;

    // 0x180858130: mov rdx, r10
    rdx = v3322;

    // 0x18085815e: add rsi, rdi
    rsi = t1;

    // 0x180858186: add r9, rdx
    r9 = t2;

    // 0x18085818d: mov rsi, rbx
    rsi = v2923;

    // 0x18085819b: mov rax, qword ptr [rcx + rbx]
    rax = v3035;

    // 0x1808581a6: add r14, rbx
    r14 = v3474;

    // 0x1808581ad: mov rdx, r15
    rdx = v2792;

    // 0x1808581cd: mov rdi, rsi
    rdi = v3468;

    // 0x1808581d4: add r11, qword ptr [rbp - 0xc0]
    r11 = v2859;

    // 0x1808581db: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3122;

    // 0x1808581df: lea r8d, [rsi + 0x34]
    r8 = t3;

    // 0x1808581e8: and r8d, eax
    r8 = t4;

    // 0x1808581eb: mov rcx, rsi
    rcx = v3578;

    // 0x1808581ee: shr rcx, 0x1a
    rcx = t5;

    // 0x1808581f9: setb r10b
    r10 = t6;

    // 0x1808581fd: add ecx, r10d
    rcx = t7;

    // 0x180858200: mov r15, rcx
    r15 = v3620;

    // 0x180858203: shl r15, 0x1a
    r15 = t8;

    // 0x180858207: or r8, r15
    r8 = t9;

    // 0x18085820a: mov r15, rsi
    r15 = v3578;

    // 0x18085820d: shr r15, 0x34
    r15 = t10;

    // 0x180858221: sete r12b
    r12 = t11;

    // 0x180858225: and r12d, r10d
    r12 = t12;

    // 0x180858228: add r12d, r15d
    r12 = t13;

    // 0x18085822b: shl r12, 0x34
    r12 = t14;

    // 0x180858239: and r8, rax
    r8 = t15;

    // 0x18085823c: or r8, r12
    r8 = t16;

    // 0x180858245: mov r10, rbx
    r10 = v3474;

    // 0x180858248: sub r10, r8
    r10 = t17;

    // 0x18085824e: imul r10, rcx
    r10 = v3731;

    // 0x180858271: mov r12, r9
    r12 = v3762;

    // 0x180858274: xor r12, r15
    r12 = v3764;

    // 0x18085827b: mov rcx, r12
    rcx = v3775;

    // 0x180858282: mov rsi, r12
    rsi = v3775;

    // 0x1808582aa: mov r15, r9
    r15 = v3762;

    // 0x1808582ad: xor r15, rbx
    r15 = v3825;

    // 0x1808582b4: mov rcx, r15
    rcx = v3836;

    // 0x1808582bb: mov rdx, r15
    rdx = v3836;

    // 0x1808582cf: mov rax, r9
    rax = v3762;

    // 0x1808582d2: xor rax, r12
    rax = v3865;

    // 0x1808582d9: mov rcx, rax
    rcx = v3876;

    // 0x1808582e0: mov r13, rax
    r13 = v3876;

    // 0x180858304: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x180858353: mov r15, r9
    r15 = v3762;

    // 0x180858356: xor r15, rax
    r15 = v4027;

    // 0x18085835d: mov rcx, r15
    rcx = v4049;

    // 0x180858364: mov r13, r15
    r13 = v4049;

    // 0x180858394: or rax, r12
    rax = v4007;

    // 0x1808583a5: xor r9, rax
    r9 = v4141;

    // 0x1808583ac: mov rcx, r9
    rcx = v4150;

    // 0x1808583b3: mov r13, r9
    r13 = v4150;

    // 0x1808583bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3530;

    // 0x1808583f8: mov r11, rax
    r11 = v4246;

    // 0x180858409: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3070;

    // 0x180858410: mov rsi, r8
    rsi = v4268;

    // 0x180858413: xor rsi, rdx
    rsi = t18;

    // 0x180858416: imul rsi, rdx
    rsi = t19;

    // 0x18085841a: mov rcx, rsi
    rcx = v4279;

    // 0x18085841d: shr rcx, 0x3c
    rcx = t20;

    // 0x180858421: mov rax, rsi
    rax = v4279;

    // 0x180858424: shr rax, 0x20
    rax = t21;

    // 0x180858428: shr rax, cl
    rax = t22;

    // 0x18085842b: mov rdi, r8
    rdi = v4268;

    // 0x18085842e: mov r14, r8
    r14 = v4268;

    // 0x18085843b: xor rdi, r8
    rdi = t23;

    // 0x18085843e: imul rdi, r8
    rdi = t24;

    // 0x180858442: mov rcx, rdi
    rcx = v4321;

    // 0x180858445: shr rcx, 0x3c
    rcx = t25;

    // 0x180858449: mov r9, rdi
    r9 = v4321;

    // 0x18085844c: shr r9, 0x20
    r9 = t26;

    // 0x180858450: shr r9, cl
    r9 = t27;

    // 0x180858453: xor rax, rsi
    rax = t28;

    // 0x180858456: imul rax, rdx
    rax = t29;

    // 0x18085845a: xor r9, rdi
    r9 = t30;

    // 0x18085845d: imul r9, r8
    r9 = t31;

    // 0x180858461: xor r9, rax
    r9 = t32;

    // 0x18085846e: xor rsi, r9
    rsi = t33;

    // 0x180858471: mov rdx, r14
    rdx = v4310;

    // 0x18085847e: xor rdx, rdi
    rdx = t34;

    // 0x180858481: imul rdx, rdi
    rdx = t35;

    // 0x180858485: mov rcx, rdx
    rcx = v4399;

    // 0x180858488: shr rcx, 0x3c
    rcx = t36;

    // 0x18085848c: mov r8, rdx
    r8 = v4399;

    // 0x18085848f: shr r8, 0x20
    r8 = t37;

    // 0x180858493: shr r8, cl
    r8 = t38;

    // 0x180858496: xor r8, rdx
    r8 = t39;

    // 0x180858499: imul r8, rdi
    r8 = t40;

    // 0x18085849d: xor r8, rax
    r8 = t41;

    // 0x1808584aa: xor rcx, r8
    rcx = t42;

    // 0x1808584ad: imul rbx, r11
    rbx = v3983;

    // 0x1808584b3: or rcx, rsi
    rcx = t43;

    // 0x1808584ba: sete dl
    rdx = t44;

    // 0x1808584bd: mov rsi, r14
    rsi = v4310;

    // 0x1808584ca: xor rsi, rdi
    rsi = t45;

    // 0x1808584cd: imul rsi, rdi
    rsi = t46;

    // 0x1808584d1: mov rcx, rsi
    rcx = v4497;

    // 0x1808584d4: shr rcx, 0x3c
    rcx = t47;

    // 0x1808584d8: mov r8, rsi
    r8 = v4497;

    // 0x1808584db: shr r8, 0x20
    r8 = t48;

    // 0x1808584df: shr r8, cl
    r8 = t49;

    // 0x1808584e2: xor r8, rsi
    r8 = t50;

    // 0x1808584e5: imul r8, rdi
    r8 = t51;

    // 0x1808584e9: xor r8, rax
    r8 = t52;

    // 0x1808584f6: xor rcx, r8
    rcx = t53;

    // 0x180858502: sete cl
    rcx = t54;

    // 0x180858505: and ecx, edx
    rcx = t55;

    // 0x180858507: mov r8, rcx
    r8 = v4569;

    // 0x180858511: mov rdx, r14
    rdx = v4310;

    // 0x18085851e: xor rdx, rsi
    rdx = t56;

    // 0x180858521: imul rdx, rsi
    rdx = t57;

    // 0x180858525: mov rcx, rdx
    rcx = v4600;

    // 0x180858528: shr rcx, 0x3c
    rcx = t58;

    // 0x18085852c: mov rdi, rdx
    rdi = v4600;

    // 0x18085852f: shr rdi, 0x20
    rdi = t59;

    // 0x180858533: shr rdi, cl
    rdi = t60;

    // 0x180858536: xor rdi, rdx
    rdi = t61;

    // 0x180858539: imul rdi, rsi
    rdi = t62;

    // 0x18085853d: xor rdi, rax
    rdi = t63;

    // 0x180858540: sub rdi, rbx
    rdi = t64;

    // 0x18085854d: add r10, rdi
    r10 = t65;

    // 0x180858550: imul r10, r8
    r10 = t66;

    // 0x180858554: add r10, rbx
    r10 = t67;

    // 0x180858561: mov rsi, r12
    rsi = v4227;

    // 0x18085856b: mov rcx, rsi
    rcx = v4688;

    // 0x180858572: mov rax, rsi
    rax = v4688;

    // 0x180858586: mov r8, r12
    r8 = v4227;

    // 0x180858590: mov rcx, r8
    rcx = v4728;

    // 0x180858597: mov r9, r8
    r9 = v4728;

    // 0x1808585c9: mov rdi, r12
    rdi = v4227;

    // 0x1808585d3: mov rcx, rdi
    rcx = v4806;

    // 0x1808585da: mov r8, rdi
    r8 = v4806;

    // 0x1808585e1: shr r8, cl
    r8 = v4821;

    // 0x1808585fb: mov r14, qword ptr [rbp - 0x20]
    r14 = v2825;

    // 0x18085860f: sub rdi, r10
    rdi = t68;

    // 0x18085861d: mov r15, rdi
    r15 = v4896;

    // 0x180858637: mov r8, r12
    r8 = v4227;

    // 0x180858641: mov rcx, r8
    rcx = v4933;

    // 0x180858648: mov r9, r8
    r9 = v4933;

    // 0x180858672: mov rbx, rsi
    rbx = v5004;

    // 0x18085867f: mov r9, r12
    r9 = v4227;

    // 0x180858689: mov rcx, r9
    rcx = v5019;

    // 0x180858690: mov r8, r9
    r8 = v5019;

    // 0x18085869f: mov rdi, rbx
    rdi = v5050;

    // 0x1808586b0: sub r8, r10
    r8 = t69;

    // 0x1808586b3: sub r8, r15
    r8 = v5088;

    // 0x1808586c0: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3174;

    // 0x1808586c4: mov r9, rbx
    r9 = v5106;

    // 0x1808586c7: xor r9, rdx
    r9 = v5104;

    // 0x1808586ce: mov rcx, r9
    rcx = v5117;

    // 0x1808586d5: mov rax, r9
    rax = v5117;

    // 0x1808586e9: add r11, r8
    r11 = t70;

    // 0x1808586fd: mov r8, rbx
    r8 = v5106;

    // 0x180858700: xor r8, rdx
    r8 = v5167;

    // 0x180858707: mov rcx, r8
    rcx = v5178;

    // 0x18085870e: mov r9, r8
    r9 = v5178;

    // 0x180858739: mov r9, rbx
    r9 = v5106;

    // 0x18085873c: mov rsi, rbx
    rsi = v5106;

    // 0x18085873f: xor r9, r8
    r9 = v5234;

    // 0x180858746: mov rcx, r9
    rcx = v5247;

    // 0x18085874d: mov rbx, r9
    rbx = v5247;

    // 0x180858782: mov r9, rsi
    r9 = v5238;

    // 0x180858785: xor r9, r8
    r9 = v5316;

    // 0x18085878c: mov rcx, r9
    rcx = v5327;

    // 0x180858793: mov rbx, r9
    rbx = v5327;

    // 0x1808587c7: mov rdi, r8
    rdi = v5397;

    // 0x1808587db: mov r8, rsi
    r8 = v5238;

    // 0x1808587de: xor r8, rdx
    r8 = v5417;

    // 0x1808587e5: mov rcx, r8
    rcx = v5428;

    // 0x1808587ec: mov rbx, r8
    rbx = v5428;

    // 0x180858807: mov rax, rbx
    rax = v5468;

    // 0x18085880a: sub rax, r10
    rax = t71;

    // 0x180858811: sub rax, r15
    rax = v5488;

    // 0x180858814: sub rax, r11
    rax = v5507;

    // 0x180858821: add r8, rax
    r8 = t72;

    // 0x18085882c: lea r9, [rbx + r10]
    r9 = v4669;

    // 0x180858830: add r9, r8
    r9 = v5539;

    // 0x18085883d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3122;

    // 0x180858841: mov r12, rdi
    r12 = v5551;

    // 0x180858844: xor r12, r15
    r12 = t73;

    // 0x180858847: imul r12, r15
    r12 = t74;

    // 0x18085884b: mov rcx, r12
    rcx = v5562;

    // 0x18085884e: shr rcx, 0x3c
    rcx = t75;

    // 0x180858852: mov rax, r12
    rax = v5562;

    // 0x180858855: shr rax, 0x20
    rax = t76;

    // 0x180858859: shr rax, cl
    rax = t77;

    // 0x180858866: sub rsi, r9
    rsi = t78;

    // 0x180858869: xor rax, r12
    rax = t79;

    // 0x18085886c: imul rax, r15
    rax = t80;

    // 0x18085887a: mov r12, rdi
    r12 = v5551;

    // 0x18085887d: xor r12, r9
    r12 = t81;

    // 0x180858880: imul r12, r9
    r12 = t82;

    // 0x180858884: mov rcx, r12
    rcx = v5623;

    // 0x180858887: shr rcx, 0x3c
    rcx = t83;

    // 0x18085888b: mov r15, r12
    r15 = v5623;

    // 0x18085888e: shr r15, 0x20
    r15 = t84;

    // 0x180858892: shr r15, cl
    r15 = t85;

    // 0x180858895: xor r15, r12
    r15 = t86;

    // 0x180858898: imul r15, r9
    r15 = t87;

    // 0x18085889c: xor r15, rax
    r15 = t88;

    // 0x1808588a9: mov r12, rdi
    r12 = v5551;

    // 0x1808588ac: xor r12, r9
    r12 = t89;

    // 0x1808588af: imul r12, r9
    r12 = t90;

    // 0x1808588b3: mov rcx, r12
    rcx = v5681;

    // 0x1808588b6: shr rcx, 0x3c
    rcx = t91;

    // 0x1808588ba: mov r13, r12
    r13 = v5681;

    // 0x1808588bd: shr r13, 0x20
    r13 = t92;

    // 0x1808588c1: shr r13, cl
    r13 = t93;

    // 0x1808588ce: xor rcx, r15
    rcx = t94;

    // 0x1808588d1: xor r13, r12
    r13 = t95;

    // 0x1808588d4: imul r13, r9
    r13 = t96;

    // 0x1808588d8: xor r13, rax
    r13 = t97;

    // 0x1808588e5: xor r9, r13
    r9 = t98;

    // 0x1808588e8: mov r14, qword ptr [rbp - 0x40]
    r14 = v2792;

    // 0x1808588ef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3468;

    // 0x180858902: or r9, rcx
    r9 = t99;

    // 0x180858905: sete r15b
    r15 = t100;

    // 0x180858913: mov r12, rdi
    r12 = v5551;

    // 0x180858916: xor r12, r9
    r12 = t101;

    // 0x180858919: imul r12, r9
    r12 = t102;

    // 0x18085891d: mov rcx, r12
    rcx = v5796;

    // 0x180858920: shr rcx, 0x3c
    rcx = t103;

    // 0x180858924: mov r13, r12
    r13 = v5796;

    // 0x180858927: shr r13, 0x20
    r13 = t104;

    // 0x18085892b: shr r13, cl
    r13 = t105;

    // 0x180858931: xor r13, r12
    r13 = t106;

    // 0x180858934: imul r13, r9
    r13 = t107;

    // 0x180858938: xor r13, rax
    r13 = t108;

    // 0x18085894b: sete r9b
    r9 = t109;

    // 0x18085894f: mov r12, r9
    r12 = v5867;

    // 0x18085895c: xor rdi, r9
    rdi = t110;

    // 0x18085895f: imul rdi, r9
    rdi = t111;

    // 0x180858963: mov rcx, rdi
    rcx = v5880;

    // 0x180858966: shr rcx, 0x3c
    rcx = t112;

    // 0x18085896a: mov r13, rdi
    r13 = v5880;

    // 0x18085896d: shr r13, 0x20
    r13 = t113;

    // 0x180858971: shr r13, cl
    r13 = t114;

    // 0x18085897f: xor r13, rdi
    r13 = t115;

    // 0x180858982: imul r13, r9
    r13 = t116;

    // 0x180858986: xor r13, rax
    r13 = t117;

    // 0x180858990: mov rax, r13
    rax = v5940;

    // 0x180858993: sub rax, r10
    rax = t118;

    // 0x180858996: sub rax, qword ptr [rbp - 0x68]
    rax = v5960;

    // 0x18085899a: sub rax, r11
    rax = v5968;

    // 0x18085899d: sub rax, r8
    rax = v5976;

    // 0x1808589a0: sub rax, rsi
    rax = v5984;

    // 0x1808589ad: add rcx, rax
    rcx = t119;

    // 0x1808589b0: add r10, qword ptr [rbp - 0xd0]
    r10 = t120;

    // 0x1808589b7: add r10, rbx
    r10 = v6010;

    // 0x1808589ba: add r10, r8
    r10 = v6018;

    // 0x1808589bd: add r10, rsi
    r10 = v6026;

    // 0x1808589c4: add r10, rcx
    r10 = v6034;

    // 0x1808589e5: xor r8, qword ptr [rbp - 0xa0]
    r8 = t121;

    // 0x1808589ec: mov r11, qword ptr [rbp - 0x70]
    r11 = v3083;

    // 0x1808589f0: sub r11, r8
    r11 = t122;

    // 0x1808589f6: mov rax, qword ptr [rbp - 0x58]
    rax = v4546;

    // 0x1808589fa: or rax, qword ptr [rbp - 0x60]
    rax = t123;

    // 0x1808589fe: setne r14b
    r14 = t124;

    // 0x180858a0c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4227;

    // 0x180858a13: mov rdx, rdi
    rdx = v6121;

    // 0x180858a1d: mov rcx, rdx
    rcx = v6132;

    // 0x180858a24: mov rsi, rdx
    rsi = v6132;

    // 0x180858a3f: mov rdx, rdi
    rdx = v6121;

    // 0x180858a49: mov rcx, rdx
    rcx = v6183;

    // 0x180858a50: mov rdi, rdx
    rdi = v6183;

    // 0x180858a71: mov r13, rdi
    r13 = v6223;

    // 0x180858a81: and r14d, dword ptr [rbp - 0x38]
    r14 = t125;

    // 0x180858a85: or r14, qword ptr [rbp - 0x28]
    r14 = v6252;

    // 0x180858a89: mov rsi, r14
    rsi = v6259;

    // 0x180858a90: imul rsi, r11
    rsi = t126;

    // 0x180858a94: add r8, rsi
    r8 = t127;

    // 0x180858a97: mov r9, qword ptr [rbp - 0x90]
    r9 = v2838;

    // 0x180858aaf: mov rbx, r9
    rbx = v6291;

    // 0x180858ac4: mov rcx, r10
    rcx = v6243;

    // 0x180858b1e: sub r12, r8
    r12 = t128;

    // 0x180858b21: add r12, rdx
    r12 = t129;

    // 0x180858b24: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5050;

    // 0x180858b2c: add rsi, r12
    rsi = v6279;

    // 0x180858b2f: sub r11, rsi
    r11 = t130;

    // 0x180858b32: mov r9, qword ptr [rbp - 0x88]
    r9 = v5397;

    // 0x180858b3d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3148;

    // 0x180858b41: sub rcx, r8
    rcx = t131;

    // 0x180858b44: sub rcx, r11
    rcx = v6553;

    // 0x180858b47: sub rcx, r12
    rcx = v6561;

    // 0x180858b4a: add r12, r8
    r12 = v6283;

    // 0x180858b4d: add r12, r11
    r12 = v6577;

    // 0x180858b50: mov r8, qword ptr [rbp - 0x10]
    r8 = v5911;

    // 0x180858b54: or r8, qword ptr [rbp - 0x20]
    r8 = v5759;

    // 0x180858b60: add r12, rcx
    r12 = v6585;

    // 0x180858b6d: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3391;

    // 0x180858b74: add r15, rax
    r15 = t132;

    // 0x180858b77: mov rsi, r14
    rsi = v6259;

    // 0x180858b7a: imul rsi, r15
    rsi = t133;

    // 0x180858b8b: mov r14, r13
    r14 = v6239;

    // 0x180858b92: mov r13, qword ptr [rbp - 0x100]
    r13 = v3372;

    // 0x180858b99: sub r13, rsi
    r13 = t134;

    // 0x180858ba6: add r10, r13
    r10 = t135;

    // 0x180858ba9: add r10, rax
    r10 = t136;

    // 0x180858bac: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3476;

    // 0x180858bb3: mov rcx, rdx
    rcx = v6693;

    // 0x180858bb6: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3161;

    // 0x180858bbd: or rcx, r11
    rcx = t137;

    // 0x180858bc0: lea rax, [rdx + r11]
    rax = t138;

    // 0x180858bc4: mov rbx, rdx
    rbx = v6693;

    // 0x180858bc7: mov rdx, rax
    rdx = v6706;

    // 0x180858bca: sub rax, rcx
    rax = t139;

    // 0x180858bd1: sub r15, rsi
    r15 = t140;

    // 0x180858bd4: sub r15, r10
    r15 = v6724;

    // 0x180858be5: mov rdi, r11
    rdi = v6697;

    // 0x180858be8: and rdi, rcx
    rdi = t141;

    // 0x180858beb: and rdx, rcx
    rdx = t142;

    // 0x180858bee: mov r9, r11
    r9 = v6697;

    // 0x180858bf1: shr r9, 0x28
    r9 = t143;

    // 0x180858bf5: mov r11, rbx
    r11 = v6708;

    // 0x180858bff: or ebx, r9d
    rbx = t144;

    // 0x180858c05: adc r11d, r9d
    r11 = t145;

    // 0x180858c08: and rax, rcx
    rax = t146;

    // 0x180858c0e: sbb r11d, ebx
    r11 = t147;

    // 0x180858c11: shl r11, 0x28
    r11 = t148;

    // 0x180858c15: or r11, rax
    r11 = t149;

    // 0x180858c1f: mov rax, r13
    rax = v6667;

    // 0x180858c22: add rax, r11
    rax = t150;

    // 0x180858c25: sub rax, r10
    rax = v6858;

    // 0x180858c28: sub rax, r15
    rax = v6866;

    // 0x180858c35: add rax, rcx
    rax = t151;

    // 0x180858c38: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3354;

    // 0x180858c43: add rcx, rsi
    rcx = t152;

    // 0x180858c46: add rcx, r10
    rcx = v6902;

    // 0x180858c49: add rcx, r15
    rcx = v6910;

    // 0x180858c56: add rdx, rcx
    rdx = t153;

    // 0x180858c5d: add rdx, rax
    rdx = v6928;

    // 0x180858c81: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3109;

    // 0x180858c88: and eax, r14d
    rax = t154;

    // 0x180858c8b: add eax, eax
    rax = t155;

    // 0x180858c8d: lea r8d, [r11 + r14]
    r8 = t156;

    // 0x180858c91: mov edx, r8d
    rdx = t156;

    // 0x180858c94: sub r8d, eax
    r8 = t157;

    // 0x180858c97: mov r10, r14
    r10 = v6980;

    // 0x180858c9a: shr r10, 0x19
    r10 = t158;

    // 0x180858c9e: mov rax, r11
    rax = v6970;

    // 0x180858ca5: and r10d, eax
    r10 = t159;

    // 0x180858cb2: mov rax, qword ptr [rbp - 0x30]
    rax = v3449;

    // 0x180858cb6: add rax, rcx
    rax = t160;

    // 0x180858cbd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6259;

    // 0x180858cc1: imul rcx, rax
    rcx = t161;

    // 0x180858cd3: and edx, eax
    rdx = t162;

    // 0x180858cd5: and r8d, eax
    r8 = t163;

    // 0x180858cde: mov rax, r14
    rax = v6980;

    // 0x180858ce1: shr rax, 0x1a
    rax = t164;

    // 0x180858ce5: mov r9, r11
    r9 = v6970;

    // 0x180858cf2: add r9d, eax
    r9 = t165;

    // 0x180858cf9: seta cl
    rcx = t166;

    // 0x180858d01: seta sil
    rsi = t167;

    // 0x180858d05: add r9d, ecx
    r9 = t168;

    // 0x180858d08: mov edx, r9d
    rdx = t168;

    // 0x180858d0b: sub r9d, r10d
    r9 = t169;

    // 0x180858d0e: sub r9d, esi
    r9 = t170;

    // 0x180858d11: mov r15d, r9d
    r15 = t170;

    // 0x180858d14: shl r9, 0x1a
    r9 = t171;

    // 0x180858d18: or r8, r9
    r8 = t172;

    // 0x180858d1b: mov r9, r14
    r9 = v6980;

    // 0x180858d1e: shr r14, 0x33
    r14 = t173;

    // 0x180858d22: mov rbx, r11
    rbx = v6970;

    // 0x180858d29: and r14d, r11d
    r14 = t174;

    // 0x180858d2c: and edx, r13d
    rdx = t175;

    // 0x180858d2f: and r15d, r13d
    r15 = t176;

    // 0x180858d32: shr r9, 0x34
    r9 = t177;

    // 0x180858d3f: seta r11b
    r11 = t178;

    // 0x180858d43: add eax, ecx
    rax = t179;

    // 0x180858d4c: sete dil
    rdi = t180;

    // 0x180858d50: and edi, ecx
    rdi = t181;

    // 0x180858d52: or edi, r11d
    rdi = t182;

    // 0x180858d5a: seta al
    rax = t183;

    // 0x180858d64: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3927;

    // 0x180858d73: add r10d, esi
    r10 = t184;

    // 0x180858d76: neg r10d
    r10 = t185;

    // 0x180858d82: sete cl
    rcx = t186;

    // 0x180858d85: and ecx, esi
    rcx = t187;

    // 0x180858d87: or ecx, eax
    rcx = t188;

    // 0x180858d89: add ecx, r14d
    rcx = t189;

    // 0x180858d8c: add ebx, r9d
    rbx = t190;

    // 0x180858d8f: add ebx, edi
    rbx = t191;

    // 0x180858d91: sub ebx, ecx
    rbx = t192;

    // 0x180858d9d: and r8, rax
    r8 = t193;

    // 0x180858daa: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x180858db1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3430;

    // 0x180858dbb: mov r9, qword ptr [rbp - 0x18]
    r9 = v7064;

    // 0x180858dbf: sub rcx, r9
    rcx = t194;

    // 0x180858dc2: add rcx, r8
    rcx = t195;

    // 0x180858dcf: add rcx, rdx
    rcx = t196;

    // 0x180858dd2: shl rbx, 0x34
    rbx = t197;

    // 0x180858dd6: add rcx, rbx
    rcx = t198;

    // 0x180858dde: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7043;

    // 0x180858de2: sub rdx, r9
    rdx = t199;

    // 0x180858de5: sub rdx, rcx
    rdx = v7529;

    // 0x180858df0: sub rax, r9
    rax = t200;

    // 0x180858df3: sub rax, rcx
    rax = v7549;

    // 0x180858df6: sub rax, rdx
    rax = v7557;

    // 0x180858df9: mov rdi, rdx
    rdi = v7545;

    // 0x180858e06: add rdx, rax
    rdx = t201;

    // 0x180858e09: mov rax, qword ptr [rbp - 0x128]
    rax = v3412;

    // 0x180858e10: mov r8, qword ptr [rbp - 0x90]
    r8 = v2838;

    // 0x180858e1a: add rax, r9
    rax = t202;

    // 0x180858e1d: add rax, rcx
    rax = v7597;

    // 0x180858e20: add rax, rdi
    rax = v7605;

    // 0x180858e2d: add r10, rax
    r10 = t203;

    // 0x180858e30: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6595;

    // 0x180858e38: add r10, rdx
    r10 = v7623;

    // 0x180858e3b: mov r11d, dword ptr [rbp - 0xa8]
    r11 = t204;

    // 0x180858e42: mov rax, qword ptr [rbp - 0x148]
    rax = v3135;

    // 0x180858e49: sub r11, rax
    r11 = t205;

    // 0x180858e50: add r11, rax
    r11 = v7648;

    // 0x180858e5a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3161;

    // 0x180858e61: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6838;

    // 0x180858e68: sub rcx, rdx
    rcx = t206;

    // 0x180858e71: or rbx, qword ptr [rbp - 0x10]
    rbx = v7695;

    // 0x180858e75: imul rbx, rcx
    rbx = v7685;

    // 0x180858e79: add rbx, rdx
    rbx = t207;

    // 0x180858e8a: sub rax, qword ptr [rbp - 0x50]
    rax = v7723;

    // 0x180858ec7: mov rdx, r14
    rdx = v7756;

    // 0x180858edb: mov r15, qword ptr [rbp - 0x70]
    r15 = v6315;

    // 0x180858f07: mov rax, qword ptr [rbp - 0x68]
    rax = v6046;

    // 0x180858f0b: lea rdi, [rdx + rax + 0x36dd7]
    rdi = t208;

    // 0x180858f17: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x180858f25: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6940;

    // 0x180858f46: mov r10, rax
    r10 = v7913;

    // 0x180858f6f: mov r9, qword ptr [rbp - 0x50]
    r9 = v3174;

    // 0x180858f77: sub r8, rcx
    r8 = v8027;

    // 0x180858f7d: mov rax, qword ptr [rbp - 0xc0]
    rax = v2859;

    // 0x180858f84: sub rax, r9
    rax = v8061;

    // 0x180858f87: mov r15, qword ptr [rbp - 0x80]
    r15 = v5050;

    // 0x180858f8f: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3512;

    // 0x180858f96: sub rdi, rcx
    rdi = v8077;

    // 0x180858f99: add rcx, r8
    rcx = v8073;

    // 0x180858f9c: sub rax, rsi
    rax = v8063;

    // 0x180858f9f: sub rax, r8
    rax = v8095;

    // 0x180858fa2: sub rdi, r8
    rdi = v8079;

    // 0x180858fa5: add r8, rsi
    r8 = v7764;

    // 0x180858fa8: mov r13, qword ptr [rbp - 0x88]
    r13 = v5397;

    // 0x180858fb3: add rcx, rax
    rcx = v8129;

    // 0x180858fb6: sub rdi, rax
    rdi = v8111;

    // 0x180858fb9: add r8, rax
    r8 = v8129;

    // 0x180858fc1: add rcx, rdi
    rcx = v8157;

    // 0x180858fc4: add r8, rdi
    r8 = v8157;

    // 0x180858fcf: add r8, rcx
    r8 = v8161;

    // 0x180858fe3: mov rax, qword ptr [rbp - 0x120]
    rax = v3762;

    // 0x180858fea: mov rsi, rax
    rsi = v8210;

    // 0x180858fed: xor rsi, rdi
    rsi = v8208;

    // 0x180858ff4: mov rcx, rsi
    rcx = v8221;

    // 0x180858ffb: mov r8, rsi
    r8 = v8221;

    // 0x180859015: xor rax, rsi
    rax = v8261;

    // 0x18085901c: mov rcx, rax
    rcx = v8270;

    // 0x180859023: mov r8, rax
    r8 = v8270;

    // 0x180859035: mov rax, qword ptr [rbp - 0x140]
    rax = v4014;

    // 0x18085903c: or rax, qword ptr [rbp - 0x138]
    rax = v4112;

    // 0x180859043: mov r9, qword ptr [rbp - 0x130]
    r9 = v4229;

    // 0x18085904a: or r9, rax
    r9 = v8319;

    // 0x180859055: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3187;

    // 0x18085905c: and rcx, 0xffffffffffffff00
    rcx = t209;

    // 0x180859067: or r8, rcx
    r8 = t210;

    // 0x18085906a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x18085907a: or rsi, rcx
    rsi = t211;

    // 0x180859087: imul rcx, r8
    rcx = t212;

    // 0x180859095: imul rdi, r8
    rdi = t213;

    // 0x180859099: mov r8, r9
    r8 = v8328;

    // 0x18085909c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4569;

    // 0x1808590a3: or r8, rbx
    r8 = v8408;

    // 0x1808590a6: add rsi, rdi
    rsi = t214;

    // 0x1808590a9: imul rsi, r8
    rsi = t215;

    // 0x1808590b7: mov r9, qword ptr [rbp - 0x158]
    r9 = v3963;

    // 0x1808590c1: mov r12, qword ptr [rbp - 0x28]
    r12 = v4883;

    // 0x1808590c9: add r8, r9
    r8 = v8431;

    // 0x1808590cc: mov rax, qword ptr [rbp - 0xf0]
    rax = v5468;

    // 0x1808590ed: imul r9, qword ptr [rbp - 0x38]
    r9 = v8475;

    // 0x1808590ff: imul r11, rbx
    r11 = t216;

    // 0x180859107: sub r9, r11
    r9 = t217;

    // 0x180859114: add rbx, r9
    rbx = t218;

    // 0x18085911b: sub r9, rbx
    r9 = v8499;

    // 0x180859128: add r14, r9
    r14 = t219;

    // 0x18085912b: mov rax, r15
    rax = v8071;

    // 0x180859132: sub r9, r14
    r9 = v8521;

    // 0x18085913f: lea r15, [r9 + rdx]
    r15 = t220;

    // 0x180859147: or r13, r12
    r13 = v8441;

    // 0x18085914a: or r13, rax
    r13 = v8539;

    // 0x18085914d: add rcx, rsi
    rcx = t221;

    // 0x180859150: sub rdi, rsi
    rdi = t222;

    // 0x180859153: mov rax, qword ptr [rbp - 0xc8]
    rax = v3187;

    // 0x18085915a: lea rsi, [rdi + rax]
    rsi = t223;

    // 0x18085916c: imul r13, rax
    r13 = t224;

    // 0x180859170: add r13, rdi
    r13 = t225;

    // 0x180859173: add rcx, rsi
    rcx = v8575;

    // 0x180859176: sub r13, rsi
    r13 = v8605;

    // 0x18085917e: add r13, rcx
    r13 = v8613;

    // 0x180859181: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x180859190: mov rax, qword ptr [rbp - 0xe8]
    rax = v5940;

    // 0x180859197: sub rax, r8
    rax = t226;

    // 0x18085919a: sub rax, r10
    rax = v8656;

    // 0x1808591a7: add rcx, rax
    rcx = t227;

    // 0x1808591b1: add r8, r10
    r8 = v8682;

    // 0x1808591c1: mov rax, qword ptr [rbp - 0x10]
    rax = v5911;

    // 0x1808591c9: add rsi, rcx
    rsi = v8700;

    // 0x1808591de: imul rdx, qword ptr [rbp - 0x38]
    rdx = v8733;

    // 0x1808591e3: sub r9, r15
    r9 = v8545;

    // 0x1808591f0: add rcx, r9
    rcx = t228;

    // 0x1808591f8: sub r9, rcx
    r9 = v8739;

    // 0x180859205: add r9, rsi
    r9 = t229;

    // 0x180859213: add rdx, r11
    rdx = t230;

    // 0x180859216: add rdx, rbx
    rdx = v8791;

    // 0x180859219: add rdx, r14
    rdx = v8799;

    // 0x18085921c: add rdx, r15
    rdx = v8807;

    // 0x18085921f: add rdx, rcx
    rdx = v8815;

    // 0x180859222: add rdx, r9
    rdx = v8823;

    // 0x18085922f: add rcx, rdx
    rcx = t231;

    // 0x180859232: add rcx, qword ptr [rbp - 0x30]
    rcx = t232;

    // 0x18085923d: pop rbp
    rbp = v2057;

    // 0x180857f11: mov rbp, rsp
    rbp = v8870;

    // 0x180857f1b: mov r15, qword ptr [r12 + 0x198]
    r15 = v8714;

    // 0x180857f4a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180857f80: imul rdx, rcx
    rdx = v8980;

    // 0x180857fa7: mov r13, rsi
    r13 = v8938;

    // 0x180857faa: mov r11, rsi
    r11 = v8938;

    // 0x180857fb7: mov rsi, r8
    rsi = v8978;

    // 0x180858011: imul r10, rbx
    r10 = v9113;

    // 0x180858018: mov r10, rsi
    r10 = v9048;

    // 0x18085801e: imul rcx, rbx
    rcx = v9077;

    // 0x180858022: mov r8, qword ptr [r12]
    r8 = v7900;

    // 0x18085802d: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180858039: mov rsi, qword ptr [r12 + 0x38]
    rsi = v6617;

    // 0x180858042: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18085804e: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18085805d: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180858069: mov r9, qword ptr [r12 + 0xc8]
    r9 = v7662;

    // 0x180858078: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180858084: mov r9, qword ptr [r12 + 0x120]
    r9 = v7713;

    // 0x180858093: mov rsi, qword ptr [r12 + 0x170]
    rsi = v8189;

    // 0x18085809f: mov r9, qword ptr [r12 + 0x178]
    r9 = v8633;

    // 0x1808580ae: mov rsi, qword ptr [r12 + 0x78]
    rsi = v7937;

    // 0x1808580b3: mov r9, qword ptr [r12 + 0x80]
    r9 = v7637;

    // 0x1808580bf: mov rdx, r8
    rdx = v9196;

    // 0x1808580ff: imul r14, qword ptr [rbp - 0x20]
    r14 = v9371;

    // 0x180858124: mov r8, rdx
    r8 = v9410;

    // 0x180858127: mov r10, r11
    r10 = v9027;

    // 0x18085812d: mov rdi, r10
    rdi = v9422;

    // 0x180858130: mov rdx, r10
    rdx = v9422;

    // 0x18085815e: add rsi, rdi
    rsi = t233;

    // 0x180858186: add r9, rdx
    r9 = t234;

    // 0x18085818d: mov rsi, rbx
    rsi = v9023;

    // 0x180858190: imul rcx, rbx
    rcx = v9344;

    // 0x1808581ad: mov rdx, r15
    rdx = v8892;

    // 0x1808581be: imul r8, rsi
    r8 = v9418;

    // 0x1808581c6: add r11, rax
    r11 = v9444;

    // 0x1808581c9: imul r11, rsi
    r11 = v9645;

    // 0x1808581cd: mov rdi, rsi
    rdi = v9568;

    // 0x1808581db: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9222;

    // 0x1808581df: lea r8d, [rsi + 0x34]
    r8 = t235;

    // 0x1808581e8: and r8d, eax
    r8 = t236;

    // 0x1808581eb: mov rcx, rsi
    rcx = v9678;

    // 0x1808581ee: shr rcx, 0x1a
    rcx = t237;

    // 0x1808581f9: setb r10b
    r10 = t238;

    // 0x1808581fd: add ecx, r10d
    rcx = t239;

    // 0x180858200: mov r15, rcx
    r15 = v9720;

    // 0x180858203: shl r15, 0x1a
    r15 = t240;

    // 0x180858207: or r8, r15
    r8 = t241;

    // 0x18085820a: mov r15, rsi
    r15 = v9678;

    // 0x18085820d: shr r15, 0x34
    r15 = t242;

    // 0x180858221: sete r12b
    r12 = t243;

    // 0x180858225: and r12d, r10d
    r12 = t244;

    // 0x180858228: add r12d, r15d
    r12 = t245;

    // 0x18085822b: shl r12, 0x34
    r12 = t246;

    // 0x180858239: and r8, rax
    r8 = t247;

    // 0x18085823c: or r8, r12
    r8 = t248;

    // 0x180858245: mov r10, rbx
    r10 = v9574;

    // 0x180858248: sub r10, r8
    r10 = t249;

    // 0x18085824e: imul r10, rcx
    r10 = v9831;

    // 0x180858271: mov r12, r9
    r12 = v9862;

    // 0x180858274: xor r12, r15
    r12 = v9864;

    // 0x18085827b: mov rcx, r12
    rcx = v9875;

    // 0x180858282: mov rsi, r12
    rsi = v9875;

    // 0x1808582aa: mov r15, r9
    r15 = v9862;

    // 0x1808582ad: xor r15, rbx
    r15 = v9925;

    // 0x1808582b4: mov rcx, r15
    rcx = v9936;

    // 0x1808582bb: mov rdx, r15
    rdx = v9936;

    // 0x1808582cf: mov rax, r9
    rax = v9862;

    // 0x1808582d2: xor rax, r12
    rax = v9965;

    // 0x1808582d9: mov rcx, rax
    rcx = v9976;

    // 0x1808582e0: mov r13, rax
    r13 = v9976;

    // 0x1808582f8: imul rdi, qword ptr [rbp - 0x10]
    rdi = v9906;

    // 0x180858304: mov rax, qword ptr [rbp - 0x40]
    rax = v8892;

    // 0x180858353: mov r15, r9
    r15 = v9862;

    // 0x180858356: xor r15, rax
    r15 = v10127;

    // 0x18085835d: mov rcx, r15
    rcx = v10149;

    // 0x180858364: mov r13, r15
    r13 = v10149;

    // 0x180858394: or rax, r12
    rax = v10107;

    // 0x1808583a5: xor r9, rax
    r9 = v10241;

    // 0x1808583ac: mov rcx, r9
    rcx = v10250;

    // 0x1808583b3: mov r13, r9
    r13 = v10250;

    // 0x1808583bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9630;

    // 0x1808583f8: mov r11, rax
    r11 = v10346;

    // 0x180858409: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9170;

    // 0x180858410: mov rsi, r8
    rsi = v10368;

    // 0x180858413: xor rsi, rdx
    rsi = t250;

    // 0x180858416: imul rsi, rdx
    rsi = t251;

    // 0x18085841a: mov rcx, rsi
    rcx = v10379;

    // 0x18085841d: shr rcx, 0x3c
    rcx = t252;

    // 0x180858421: mov rax, rsi
    rax = v10379;

    // 0x180858424: shr rax, 0x20
    rax = t253;

    // 0x180858428: shr rax, cl
    rax = t254;

    // 0x18085842b: mov rdi, r8
    rdi = v10368;

    // 0x18085842e: mov r14, r8
    r14 = v10368;

    // 0x18085843b: xor rdi, r8
    rdi = t255;

    // 0x18085843e: imul rdi, r8
    rdi = t256;

    // 0x180858442: mov rcx, rdi
    rcx = v10421;

    // 0x180858445: shr rcx, 0x3c
    rcx = t257;

    // 0x180858449: mov r9, rdi
    r9 = v10421;

    // 0x18085844c: shr r9, 0x20
    r9 = t258;

    // 0x180858450: shr r9, cl
    r9 = t259;

    // 0x180858453: xor rax, rsi
    rax = t260;

    // 0x180858456: imul rax, rdx
    rax = t261;

    // 0x18085845a: xor r9, rdi
    r9 = t262;

    // 0x18085845d: imul r9, r8
    r9 = t263;

    // 0x180858461: xor r9, rax
    r9 = t264;

    // 0x18085846e: xor rsi, r9
    rsi = t265;

    // 0x180858471: mov rdx, r14
    rdx = v10410;

    // 0x18085847e: xor rdx, rdi
    rdx = t266;

    // 0x180858481: imul rdx, rdi
    rdx = t267;

    // 0x180858485: mov rcx, rdx
    rcx = v10499;

    // 0x180858488: shr rcx, 0x3c
    rcx = t268;

    // 0x18085848c: mov r8, rdx
    r8 = v10499;

    // 0x18085848f: shr r8, 0x20
    r8 = t269;

    // 0x180858493: shr r8, cl
    r8 = t270;

    // 0x180858496: xor r8, rdx
    r8 = t271;

    // 0x180858499: imul r8, rdi
    r8 = t272;

    // 0x18085849d: xor r8, rax
    r8 = t273;

    // 0x1808584aa: xor rcx, r8
    rcx = t274;

    // 0x1808584ad: imul rbx, r11
    rbx = v10083;

    // 0x1808584b3: or rcx, rsi
    rcx = t275;

    // 0x1808584ba: sete dl
    rdx = t276;

    // 0x1808584bd: mov rsi, r14
    rsi = v10410;

    // 0x1808584ca: xor rsi, rdi
    rsi = t277;

    // 0x1808584cd: imul rsi, rdi
    rsi = t278;

    // 0x1808584d1: mov rcx, rsi
    rcx = v10597;

    // 0x1808584d4: shr rcx, 0x3c
    rcx = t279;

    // 0x1808584d8: mov r8, rsi
    r8 = v10597;

    // 0x1808584db: shr r8, 0x20
    r8 = t280;

    // 0x1808584df: shr r8, cl
    r8 = t281;

    // 0x1808584e2: xor r8, rsi
    r8 = t282;

    // 0x1808584e5: imul r8, rdi
    r8 = t283;

    // 0x1808584e9: xor r8, rax
    r8 = t284;

    // 0x1808584f6: xor rcx, r8
    rcx = t285;

    // 0x180858502: sete cl
    rcx = t286;

    // 0x180858505: and ecx, edx
    rcx = t287;

    // 0x180858507: mov r8, rcx
    r8 = v10669;

    // 0x180858511: mov rdx, r14
    rdx = v10410;

    // 0x18085851e: xor rdx, rsi
    rdx = t288;

    // 0x180858521: imul rdx, rsi
    rdx = t289;

    // 0x180858525: mov rcx, rdx
    rcx = v10700;

    // 0x180858528: shr rcx, 0x3c
    rcx = t290;

    // 0x18085852c: mov rdi, rdx
    rdi = v10700;

    // 0x18085852f: shr rdi, 0x20
    rdi = t291;

    // 0x180858533: shr rdi, cl
    rdi = t292;

    // 0x180858536: xor rdi, rdx
    rdi = t293;

    // 0x180858539: imul rdi, rsi
    rdi = t294;

    // 0x18085853d: xor rdi, rax
    rdi = t295;

    // 0x180858540: sub rdi, rbx
    rdi = t296;

    // 0x18085854d: add r10, rdi
    r10 = t297;

    // 0x180858550: imul r10, r8
    r10 = t298;

    // 0x180858554: add r10, rbx
    r10 = t299;

    // 0x180858561: mov rsi, r12
    rsi = v10327;

    // 0x18085856b: mov rcx, rsi
    rcx = v10788;

    // 0x180858572: mov rax, rsi
    rax = v10788;

    // 0x180858586: mov r8, r12
    r8 = v10327;

    // 0x180858590: mov rcx, r8
    rcx = v10828;

    // 0x180858597: mov r9, r8
    r9 = v10828;

    // 0x1808585c9: mov rdi, r12
    rdi = v10327;

    // 0x1808585d3: mov rcx, rdi
    rcx = v10906;

    // 0x1808585da: mov r8, rdi
    r8 = v10906;

    // 0x1808585fb: mov r14, qword ptr [rbp - 0x20]
    r14 = v8925;

    // 0x18085860f: sub rdi, r10
    rdi = t300;

    // 0x180858619: imul rdi, rsi
    rdi = v10975;

    // 0x18085861d: mov r15, rdi
    r15 = v10996;

    // 0x180858637: mov r8, r12
    r8 = v10327;

    // 0x180858641: mov rcx, r8
    rcx = v11033;

    // 0x180858648: mov r9, r8
    r9 = v11033;

    // 0x180858672: mov rbx, rsi
    rbx = v11104;

    // 0x18085867f: mov r9, r12
    r9 = v10327;

    // 0x180858689: mov rcx, r9
    rcx = v11119;

    // 0x180858690: mov r8, r9
    r8 = v11119;

    // 0x18085869f: mov rdi, rbx
    rdi = v11150;

    // 0x1808586b0: sub r8, r10
    r8 = t301;

    // 0x1808586b3: sub r8, r15
    r8 = t302;

    // 0x1808586c0: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9274;

    // 0x1808586c4: mov r9, rbx
    r9 = v11206;

    // 0x1808586c7: xor r9, rdx
    r9 = v11204;

    // 0x1808586ce: mov rcx, r9
    rcx = v11217;

    // 0x1808586d5: mov rax, r9
    rax = v11217;

    // 0x1808586e9: add r11, r8
    r11 = t303;

    // 0x1808586fd: mov r8, rbx
    r8 = v11206;

    // 0x180858700: xor r8, rdx
    r8 = v11267;

    // 0x180858707: mov rcx, r8
    rcx = v11278;

    // 0x18085870e: mov r9, r8
    r9 = v11278;

    // 0x180858739: mov r9, rbx
    r9 = v11206;

    // 0x18085873c: mov rsi, rbx
    rsi = v11206;

    // 0x18085873f: xor r9, r8
    r9 = v11334;

    // 0x180858746: mov rcx, r9
    rcx = v11347;

    // 0x18085874d: mov rbx, r9
    rbx = v11347;

    // 0x180858782: mov r9, rsi
    r9 = v11338;

    // 0x180858785: xor r9, r8
    r9 = v11416;

    // 0x18085878c: mov rcx, r9
    rcx = v11427;

    // 0x180858793: mov rbx, r9
    rbx = v11427;

    // 0x1808587c7: mov rdi, r8
    rdi = v11497;

    // 0x1808587db: mov r8, rsi
    r8 = v11338;

    // 0x1808587de: xor r8, rdx
    r8 = v11517;

    // 0x1808587e5: mov rcx, r8
    rcx = v11528;

    // 0x1808587ec: mov rbx, r8
    rbx = v11528;

    // 0x180858807: mov rax, rbx
    rax = v11568;

    // 0x18085880a: sub rax, r10
    rax = t304;

    // 0x180858811: sub rax, r15
    rax = t305;

    // 0x180858814: sub rax, r11
    rax = v11607;

    // 0x180858821: add r8, rax
    r8 = t306;

    // 0x180858828: lea rbx, [r15 + r11]
    rbx = v11000;

    // 0x18085882c: lea r9, [rbx + r10]
    r9 = t307;

    // 0x180858830: add r9, r8
    r9 = v11639;

    // 0x18085883d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9222;

    // 0x180858841: mov r12, rdi
    r12 = v11651;

    // 0x180858844: xor r12, r15
    r12 = t308;

    // 0x180858847: imul r12, r15
    r12 = t309;

    // 0x18085884b: mov rcx, r12
    rcx = v11662;

    // 0x18085884e: shr rcx, 0x3c
    rcx = t310;

    // 0x180858852: mov rax, r12
    rax = v11662;

    // 0x180858855: shr rax, 0x20
    rax = t311;

    // 0x180858859: shr rax, cl
    rax = t312;

    // 0x180858866: sub rsi, r9
    rsi = t313;

    // 0x180858869: xor rax, r12
    rax = t314;

    // 0x18085886c: imul rax, r15
    rax = t315;

    // 0x18085887a: mov r12, rdi
    r12 = v11651;

    // 0x18085887d: xor r12, r9
    r12 = t316;

    // 0x180858880: imul r12, r9
    r12 = t317;

    // 0x180858884: mov rcx, r12
    rcx = v11723;

    // 0x180858887: shr rcx, 0x3c
    rcx = t318;

    // 0x18085888b: mov r15, r12
    r15 = v11723;

    // 0x18085888e: shr r15, 0x20
    r15 = t319;

    // 0x180858892: shr r15, cl
    r15 = t320;

    // 0x180858895: xor r15, r12
    r15 = t321;

    // 0x180858898: imul r15, r9
    r15 = t322;

    // 0x18085889c: xor r15, rax
    r15 = t323;

    // 0x1808588a9: mov r12, rdi
    r12 = v11651;

    // 0x1808588ac: xor r12, r9
    r12 = t324;

    // 0x1808588af: imul r12, r9
    r12 = t325;

    // 0x1808588b3: mov rcx, r12
    rcx = v11781;

    // 0x1808588b6: shr rcx, 0x3c
    rcx = t326;

    // 0x1808588ba: mov r13, r12
    r13 = v11781;

    // 0x1808588bd: shr r13, 0x20
    r13 = t327;

    // 0x1808588c1: shr r13, cl
    r13 = t328;

    // 0x1808588ce: xor rcx, r15
    rcx = t329;

    // 0x1808588d1: xor r13, r12
    r13 = t330;

    // 0x1808588d4: imul r13, r9
    r13 = t331;

    // 0x1808588d8: xor r13, rax
    r13 = t332;

    // 0x1808588e5: xor r9, r13
    r9 = t333;

    // 0x1808588e8: mov r14, qword ptr [rbp - 0x40]
    r14 = v8892;

    // 0x1808588ef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9568;

    // 0x1808588fe: imul rsi, r15
    rsi = v11693;

    // 0x180858902: or r9, rcx
    r9 = t334;

    // 0x180858905: sete r15b
    r15 = t335;

    // 0x180858913: mov r12, rdi
    r12 = v11651;

    // 0x180858916: xor r12, r9
    r12 = t336;

    // 0x180858919: imul r12, r9
    r12 = t337;

    // 0x18085891d: mov rcx, r12
    rcx = v11896;

    // 0x180858920: shr rcx, 0x3c
    rcx = t338;

    // 0x180858924: mov r13, r12
    r13 = v11896;

    // 0x180858927: shr r13, 0x20
    r13 = t339;

    // 0x18085892b: shr r13, cl
    r13 = t340;

    // 0x18085892e: and r15b, dl
    r15 = t341;

    // 0x180858931: xor r13, r12
    r13 = t342;

    // 0x180858934: imul r13, r9
    r13 = t343;

    // 0x180858938: xor r13, rax
    r13 = t344;

    // 0x18085894b: sete r9b
    r9 = t345;

    // 0x18085894f: mov r12, r9
    r12 = v11967;

    // 0x18085895c: xor rdi, r9
    rdi = t346;

    // 0x18085895f: imul rdi, r9
    rdi = t347;

    // 0x180858963: mov rcx, rdi
    rcx = v11980;

    // 0x180858966: shr rcx, 0x3c
    rcx = t348;

    // 0x18085896a: mov r13, rdi
    r13 = v11980;

    // 0x18085896d: shr r13, 0x20
    r13 = t349;

    // 0x180858971: shr r13, cl
    r13 = t350;

    // 0x180858974: movzx ecx, r15b
    rcx = t351;

    // 0x180858978: and r12d, ecx
    r12 = t352;

    // 0x18085897f: xor r13, rdi
    r13 = t353;

    // 0x180858982: imul r13, r9
    r13 = t354;

    // 0x180858986: xor r13, rax
    r13 = t355;

    // 0x180858990: mov rax, r13
    rax = v12043;

    // 0x180858993: sub rax, r10
    rax = t356;

    // 0x180858996: sub rax, qword ptr [rbp - 0x68]
    rax = t357;

    // 0x18085899a: sub rax, r11
    rax = v12071;

    // 0x18085899d: sub rax, r8
    rax = v12079;

    // 0x1808589a0: sub rax, rsi
    rax = t358;

    // 0x1808589ad: add rcx, rax
    rcx = t359;

    // 0x1808589b0: add r10, qword ptr [rbp - 0xd0]
    r10 = t360;

    // 0x1808589b7: add r10, rbx
    r10 = t361;

    // 0x1808589ba: add r10, r8
    r10 = v12121;

    // 0x1808589bd: add r10, rsi
    r10 = t362;

    // 0x1808589c0: imul rcx, r12
    rcx = t363;

    // 0x1808589c4: add r10, rcx
    r10 = t364;

    // 0x1808589e5: xor r8, qword ptr [rbp - 0xa0]
    r8 = t365;

    // 0x1808589ec: mov r11, qword ptr [rbp - 0x70]
    r11 = v9183;

    // 0x1808589f0: sub r11, r8
    r11 = t366;

    // 0x1808589f6: mov rax, qword ptr [rbp - 0x58]
    rax = v10646;

    // 0x1808589fa: or rax, qword ptr [rbp - 0x60]
    rax = t367;

    // 0x1808589fe: setne r14b
    r14 = t368;

    // 0x180858a0c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10327;

    // 0x180858a13: mov rdx, rdi
    rdx = v12224;

    // 0x180858a1d: mov rcx, rdx
    rcx = v12235;

    // 0x180858a24: mov rsi, rdx
    rsi = v12235;

    // 0x180858a3f: mov rdx, rdi
    rdx = v12224;

    // 0x180858a49: mov rcx, rdx
    rcx = v12286;

    // 0x180858a50: mov rdi, rdx
    rdi = v12286;

    // 0x180858a71: mov r13, rdi
    r13 = v12326;

    // 0x180858a81: and r14d, dword ptr [rbp - 0x38]
    r14 = t369;

    // 0x180858a85: or r14, qword ptr [rbp - 0x28]
    r14 = t370;

    // 0x180858a89: mov rsi, r14
    rsi = v12362;

    // 0x180858a90: imul rsi, r11
    rsi = t371;

    // 0x180858a94: add r8, rsi
    r8 = t372;

    // 0x180858a97: mov r9, qword ptr [rbp - 0x90]
    r9 = v8938;

    // 0x180858aaf: mov rbx, r9
    rbx = v12394;

    // 0x180858ac4: mov rcx, r10
    rcx = v12346;

    // 0x180858b1e: sub r12, r8
    r12 = t373;

    // 0x180858b21: add r12, rdx
    r12 = t374;

    // 0x180858b24: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11150;

    // 0x180858b2c: add rsi, r12
    rsi = v12382;

    // 0x180858b2f: sub r11, rsi
    r11 = t375;

    // 0x180858b32: mov r9, qword ptr [rbp - 0x88]
    r9 = v11497;

    // 0x180858b3d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9248;

    // 0x180858b41: sub rcx, r8
    rcx = t376;

    // 0x180858b44: sub rcx, r11
    rcx = v12656;

    // 0x180858b47: sub rcx, r12
    rcx = v12664;

    // 0x180858b4a: add r12, r8
    r12 = v12386;

    // 0x180858b4d: add r12, r11
    r12 = v12680;

    // 0x180858b50: mov r8, qword ptr [rbp - 0x10]
    r8 = v12014;

    // 0x180858b54: or r8, qword ptr [rbp - 0x20]
    r8 = t377;

    // 0x180858b58: imul rcx, r8
    rcx = t378;

    // 0x180858b60: add r12, rcx
    r12 = t379;

    // 0x180858b6d: mov r15, qword ptr [rbp - 0xf8]
    r15 = v9491;

    // 0x180858b74: add r15, rax
    r15 = t380;

    // 0x180858b77: mov rsi, r14
    rsi = v12362;

    // 0x180858b7a: imul rsi, r15
    rsi = t381;

    // 0x180858b8b: mov r14, r13
    r14 = v12342;

    // 0x180858b92: mov r13, qword ptr [rbp - 0x100]
    r13 = v9472;

    // 0x180858b99: sub r13, rsi
    r13 = t382;

    // 0x180858ba6: add r10, r13
    r10 = t383;

    // 0x180858ba9: add r10, rax
    r10 = t384;

    // 0x180858bac: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9576;

    // 0x180858bb3: mov rcx, rdx
    rcx = v12796;

    // 0x180858bb6: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9261;

    // 0x180858bbd: or rcx, r11
    rcx = v12800;

    // 0x180858bc0: lea rax, [rdx + r11]
    rax = v12800;

    // 0x180858bc4: mov rbx, rdx
    rbx = v12796;

    // 0x180858bc7: mov rdx, rax
    rdx = v12809;

    // 0x180858bd1: sub r15, rsi
    r15 = t385;

    // 0x180858bd4: sub r15, r10
    r15 = v12827;

    // 0x180858be5: mov rdi, r11
    rdi = v12800;

    // 0x180858be8: and rdi, rcx
    rdi = t386;

    // 0x180858beb: and rdx, rcx
    rdx = t387;

    // 0x180858bee: mov r9, r11
    r9 = v12800;

    // 0x180858bf1: shr r9, 0x28
    r9 = t388;

    // 0x180858bf5: mov r11, rbx
    r11 = v12811;

    // 0x180858bff: or ebx, r9d
    rbx = t389;

    // 0x180858c05: adc r11d, r9d
    r11 = t390;

    // 0x180858c0e: sbb r11d, ebx
    r11 = t391;

    // 0x180858c11: shl r11, 0x28
    r11 = t392;

    // 0x180858c15: or r11, rax
    r11 = v12934;

    // 0x180858c1f: mov rax, r13
    rax = v12770;

    // 0x180858c22: add rax, r11
    rax = t393;

    // 0x180858c25: sub rax, r10
    rax = v12961;

    // 0x180858c28: sub rax, r15
    rax = v12969;

    // 0x180858c35: add rax, rcx
    rax = t394;

    // 0x180858c38: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9454;

    // 0x180858c43: add rcx, rsi
    rcx = t395;

    // 0x180858c46: add rcx, r10
    rcx = v13005;

    // 0x180858c49: add rcx, r15
    rcx = v13013;

    // 0x180858c56: add rdx, rcx
    rdx = t396;

    // 0x180858c59: imul rax, r8
    rax = t397;

    // 0x180858c5d: add rdx, rax
    rdx = t398;

    // 0x180858c81: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9209;

    // 0x180858c88: and eax, r14d
    rax = t399;

    // 0x180858c8b: add eax, eax
    rax = t400;

    // 0x180858c8d: lea r8d, [r11 + r14]
    r8 = t401;

    // 0x180858c91: mov edx, r8d
    rdx = t401;

    // 0x180858c94: sub r8d, eax
    r8 = t402;

    // 0x180858c97: mov r10, r14
    r10 = v13083;

    // 0x180858c9a: shr r10, 0x19
    r10 = t403;

    // 0x180858c9e: mov rax, r11
    rax = v13073;

    // 0x180858ca5: and r10d, eax
    r10 = t404;

    // 0x180858cb2: mov rax, qword ptr [rbp - 0x30]
    rax = v9549;

    // 0x180858cb6: add rax, rcx
    rax = t405;

    // 0x180858cbd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12362;

    // 0x180858cc1: imul rcx, rax
    rcx = t406;

    // 0x180858cd3: and edx, eax
    rdx = t407;

    // 0x180858cd5: and r8d, eax
    r8 = t408;

    // 0x180858cde: mov rax, r14
    rax = v13083;

    // 0x180858ce1: shr rax, 0x1a
    rax = t409;

    // 0x180858ce5: mov r9, r11
    r9 = v13073;

    // 0x180858cf2: add r9d, eax
    r9 = t410;

    // 0x180858cf9: seta cl
    rcx = t411;

    // 0x180858d01: seta sil
    rsi = t412;

    // 0x180858d05: add r9d, ecx
    r9 = t413;

    // 0x180858d08: mov edx, r9d
    rdx = t413;

    // 0x180858d0b: sub r9d, r10d
    r9 = t414;

    // 0x180858d0e: sub r9d, esi
    r9 = t415;

    // 0x180858d11: mov r15d, r9d
    r15 = t415;

    // 0x180858d14: shl r9, 0x1a
    r9 = t416;

    // 0x180858d18: or r8, r9
    r8 = t417;

    // 0x180858d1b: mov r9, r14
    r9 = v13083;

    // 0x180858d1e: shr r14, 0x33
    r14 = t418;

    // 0x180858d22: mov rbx, r11
    rbx = v13073;

    // 0x180858d29: and r14d, r11d
    r14 = t419;

    // 0x180858d2c: and edx, r13d
    rdx = t420;

    // 0x180858d2f: and r15d, r13d
    r15 = t421;

    // 0x180858d32: shr r9, 0x34
    r9 = t422;

    // 0x180858d3f: seta r11b
    r11 = t423;

    // 0x180858d43: add eax, ecx
    rax = t424;

    // 0x180858d4c: sete dil
    rdi = t425;

    // 0x180858d50: and edi, ecx
    rdi = t426;

    // 0x180858d52: or edi, r11d
    rdi = t427;

    // 0x180858d5a: seta al
    rax = t428;

    // 0x180858d64: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10027;

    // 0x180858d73: add r10d, esi
    r10 = t429;

    // 0x180858d76: neg r10d
    r10 = t430;

    // 0x180858d82: sete cl
    rcx = t431;

    // 0x180858d85: and ecx, esi
    rcx = t432;

    // 0x180858d87: or ecx, eax
    rcx = t433;

    // 0x180858d89: add ecx, r14d
    rcx = t434;

    // 0x180858d8c: add ebx, r9d
    rbx = t435;

    // 0x180858d8f: add ebx, edi
    rbx = t436;

    // 0x180858d91: sub ebx, ecx
    rbx = t437;

    // 0x180858d9d: and r8, rax
    r8 = t438;

    // 0x180858daa: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8892;

    // 0x180858db1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9530;

    // 0x180858dbb: mov r9, qword ptr [rbp - 0x18]
    r9 = v13167;

    // 0x180858dbf: sub rcx, r9
    rcx = t439;

    // 0x180858dc2: add rcx, r8
    rcx = t440;

    // 0x180858dcf: add rcx, rdx
    rcx = t441;

    // 0x180858dd2: shl rbx, 0x34
    rbx = t442;

    // 0x180858dd6: add rcx, rbx
    rcx = t443;

    // 0x180858dde: mov rdx, qword ptr [rbp - 0x30]
    rdx = v13146;

    // 0x180858de2: sub rdx, r9
    rdx = t444;

    // 0x180858de5: sub rdx, rcx
    rdx = v13632;

    // 0x180858df0: sub rax, r9
    rax = t445;

    // 0x180858df3: sub rax, rcx
    rax = v13652;

    // 0x180858df6: sub rax, rdx
    rax = v13660;

    // 0x180858df9: mov rdi, rdx
    rdi = v13648;

    // 0x180858e06: add rdx, rax
    rdx = t446;

    // 0x180858e09: mov rax, qword ptr [rbp - 0x128]
    rax = v9512;

    // 0x180858e10: mov r8, qword ptr [rbp - 0x90]
    r8 = v8938;

    // 0x180858e1a: add rax, r9
    rax = t447;

    // 0x180858e1d: add rax, rcx
    rax = v13700;

    // 0x180858e20: add rax, rdi
    rax = v13708;

    // 0x180858e2d: add r10, rax
    r10 = t448;

    // 0x180858e30: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12698;

    // 0x180858e34: imul rdx, rcx
    rdx = t449;

    // 0x180858e38: add r10, rdx
    r10 = t450;

    // 0x180858e3b: mov r11d, dword ptr [rbp - 0xa8]
    r11 = t451;

    // 0x180858e42: mov rax, qword ptr [rbp - 0x148]
    rax = v9235;

    // 0x180858e49: sub r11, rax
    r11 = t452;

    // 0x180858e4c: imul r11, rcx
    r11 = t453;

    // 0x180858e50: add r11, rax
    r11 = t454;

    // 0x180858e5a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9261;

    // 0x180858e61: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12941;

    // 0x180858e68: sub rcx, rdx
    rcx = t455;

    // 0x180858e71: or rbx, qword ptr [rbp - 0x10]
    rbx = v12014;

    // 0x180858e75: imul rbx, rcx
    rbx = t456;

    // 0x180858e79: add rbx, rdx
    rbx = t457;

    // 0x180858e8a: sub rax, qword ptr [rbp - 0x50]
    rax = v13826;

    // 0x180858eb6: imul rsi, qword ptr [rbp - 0x28]
    rsi = v13840;

    // 0x180858ec7: mov rdx, r14
    rdx = v13859;

    // 0x180858edb: mov r15, qword ptr [rbp - 0x70]
    r15 = v12418;

    // 0x180858f07: mov rax, qword ptr [rbp - 0x68]
    rax = v12149;

    // 0x180858f0b: lea rdi, [rdx + rax + 0x36dd7]
    rdi = t458;

    // 0x180858f17: mov rax, qword ptr [rbp - 0xb8]
    rax = v8641;

    // 0x180858f25: mov rdi, qword ptr [rbp - 0x78]
    rdi = v13043;

    // 0x180858f46: mov r10, rax
    r10 = v14016;

    // 0x180858f6f: mov r9, qword ptr [rbp - 0x50]
    r9 = v9274;

    // 0x180858f73: lea rcx, [rsi + r9]
    rcx = v13867;

    // 0x180858f7d: mov rax, qword ptr [rbp - 0xc0]
    rax = v8959;

    // 0x180858f84: sub rax, r9
    rax = v14164;

    // 0x180858f87: mov r15, qword ptr [rbp - 0x80]
    r15 = v11150;

    // 0x180858f8f: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9612;

    // 0x180858f99: add rcx, r8
    rcx = v14146;

    // 0x180858f9f: sub rax, r8
    rax = v14198;

    // 0x180858fa2: sub rdi, r8
    rdi = v14182;

    // 0x180858fa5: add r8, rsi
    r8 = v13867;

    // 0x180858fa8: mov r13, qword ptr [rbp - 0x88]
    r13 = v11497;

    // 0x180858fb3: add rcx, rax
    rcx = v14190;

    // 0x180858fb6: sub rdi, rax
    rdi = v14214;

    // 0x180858fb9: add r8, rax
    r8 = v14222;

    // 0x180858fbc: imul rdi, qword ptr [rbp - 0x20]
    rdi = v14244;

    // 0x180858fcf: add r8, rcx
    r8 = v14264;

    // 0x180858fe3: mov rax, qword ptr [rbp - 0x120]
    rax = v9862;

    // 0x180858fea: mov rsi, rax
    rsi = v14313;

    // 0x180858fed: xor rsi, rdi
    rsi = v14311;

    // 0x180858ff4: mov rcx, rsi
    rcx = v14324;

    // 0x180858ffb: mov r8, rsi
    r8 = v14324;

    // 0x180859015: xor rax, rsi
    rax = v14364;

    // 0x18085901c: mov rcx, rax
    rcx = v14373;

    // 0x180859023: mov r8, rax
    r8 = v14373;

    // 0x180859035: mov rax, qword ptr [rbp - 0x140]
    rax = v10114;

    // 0x18085903c: or rax, qword ptr [rbp - 0x138]
    rax = v10212;

    // 0x180859043: mov r9, qword ptr [rbp - 0x130]
    r9 = v10329;

    // 0x18085904a: or r9, rax
    r9 = v14422;

    // 0x180859055: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9287;

    // 0x18085905c: and rcx, 0xffffffffffffff00
    rcx = t459;

    // 0x180859067: or r8, rcx
    r8 = t460;

    // 0x18085906a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8892;

    // 0x18085907a: or rsi, rcx
    rsi = t461;

    // 0x180859087: imul rcx, r8
    rcx = t462;

    // 0x180859095: imul rdi, r8
    rdi = t463;

    // 0x180859099: mov r8, r9
    r8 = v14431;

    // 0x18085909c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v10669;

    // 0x1808590a3: or r8, rbx
    r8 = v14511;

    // 0x1808590a6: add rsi, rdi
    rsi = t464;

    // 0x1808590a9: imul rsi, r8
    rsi = t465;

    // 0x1808590b7: mov r9, qword ptr [rbp - 0x158]
    r9 = v10063;

    // 0x1808590c1: mov r12, qword ptr [rbp - 0x28]
    r12 = v10983;

    // 0x1808590c5: imul r8, r12
    r8 = v14536;

    // 0x1808590cc: mov rax, qword ptr [rbp - 0xf0]
    rax = v11568;

    // 0x1808590ed: imul r9, qword ptr [rbp - 0x38]
    r9 = v14578;

    // 0x1808590ff: imul r11, rbx
    r11 = t466;

    // 0x180859107: sub r9, r11
    r9 = t467;

    // 0x180859114: add rbx, r9
    rbx = t468;

    // 0x180859117: imul rbx, r12
    rbx = v14612;

    // 0x18085911b: sub r9, rbx
    r9 = t469;

    // 0x180859128: add r14, r9
    r14 = t470;

    // 0x18085912b: mov rax, r15
    rax = v14174;

    // 0x180859132: sub r9, r14
    r9 = v14624;

    // 0x18085913f: lea r15, [r9 + rdx]
    r15 = t471;

    // 0x180859147: or r13, r12
    r13 = v14544;

    // 0x18085914a: or r13, rax
    r13 = v14664;

    // 0x18085914d: add rcx, rsi
    rcx = t472;

    // 0x180859150: sub rdi, rsi
    rdi = t473;

    // 0x180859153: mov rax, qword ptr [rbp - 0xc8]
    rax = v9287;

    // 0x18085915a: lea rsi, [rdi + rax]
    rsi = t474;

    // 0x18085915e: imul rsi, r13
    rsi = v14696;

    // 0x18085916c: imul r13, rax
    r13 = t475;

    // 0x180859170: add r13, rdi
    r13 = t476;

    // 0x180859173: add rcx, rsi
    rcx = t477;

    // 0x180859176: sub r13, rsi
    r13 = t478;

    // 0x180859179: imul r13, qword ptr [rbp - 0x48]
    r13 = t479;

    // 0x18085917e: add r13, rcx
    r13 = t480;

    // 0x180859181: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8641;

    // 0x180859190: mov rax, qword ptr [rbp - 0xe8]
    rax = v12043;

    // 0x180859197: sub rax, r8
    rax = t481;

    // 0x18085919a: sub rax, r10
    rax = v14759;

    // 0x1808591a7: add rcx, rax
    rcx = t482;

    // 0x1808591aa: add r8, qword ptr [rbp - 0xd0]
    r8 = t483;

    // 0x1808591b1: add r8, r10
    r8 = v14785;

    // 0x1808591be: add rsi, r8
    rsi = t484;

    // 0x1808591c1: mov rax, qword ptr [rbp - 0x10]
    rax = v12014;

    // 0x1808591c5: imul rcx, rax
    rcx = t485;

    // 0x1808591c9: add rsi, rcx
    rsi = t486;

    // 0x1808591de: imul rdx, qword ptr [rbp - 0x38]
    rdx = v14836;

    // 0x1808591e3: sub r9, r15
    r9 = v14648;

    // 0x1808591f0: add rcx, r9
    rcx = t487;

    // 0x1808591f3: imul rcx, qword ptr [rbp - 0x20]
    rcx = v14852;

    // 0x1808591f8: sub r9, rcx
    r9 = t488;

    // 0x180859205: add r9, rsi
    r9 = t489;

    // 0x180859208: imul r9, rax
    r9 = t490;

    // 0x180859213: add rdx, r11
    rdx = t491;

    // 0x180859216: add rdx, rbx
    rdx = t492;

    // 0x180859219: add rdx, r14
    rdx = v14902;

    // 0x18085921c: add rdx, r15
    rdx = v14910;

    // 0x18085921f: add rdx, rcx
    rdx = t493;

    // 0x180859222: add rdx, r9
    rdx = t494;

    // 0x18085922f: add rcx, rdx
    rcx = t495;

    // 0x180859232: add rcx, qword ptr [rbp - 0x30]
    rcx = t496;

    // 0x18085923d: pop rbp
    rbp = v8865;

    // 0x1803d7da9: mov rsp, r12
    rsp = v14744;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12720;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14040;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13740;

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
    r9 = v13765;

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
    rsi = v13816;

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
    rax = v14292;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14736;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801ddadf: mov r15, r8
    r15 = v14992;

    // 0x1801ddae2: mov r14, rdx
    r14 = v15002;

    // 0x1801ddae5: mov rax, rcx
    rax = v15000;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t497;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v9670;

    // 0x1801ddb01: imul r8, rdx
    r8 = t498;

    // 0x1801ddb05: mov rdi, r8
    rdi = v15180;

    // 0x1801ddb08: shr rdi, 0x20
    rdi = t499;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v15180;

    // 0x1801ddb0f: shr rcx, 0x3c
    rcx = t500;

    // 0x1801ddb13: shr rdi, cl
    rdi = t501;

    // 0x1801ddb16: xor rdi, r8
    rdi = t502;

    // 0x1801ddb19: imul rdi, rdx
    rdi = t503;

    // 0x1801ddb1d: xor rdi, r15
    rdi = t504;

    // 0x1801ddb24: or rsi, rax
    rsi = v15172;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = t505;

    // 0x1801ddb42: imul rax, rdi
    rax = t506;

    // 0x1801ddb50: xor rcx, r15
    rcx = t507;

    // 0x1801ddb53: xor rcx, rax
    rcx = t508;

    // 0x1801ddb60: imul rax, rdi
    rax = t509;

    // 0x1801ddb6b: sub r8, rax
    r8 = t510;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v15255;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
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
    *(uint8_t*)0x7fff001fee7f = t518;
    *(uint8_t*)0x7fff001fee7e = t519;
    *(uint8_t*)0x7fff001fee7d = t520;
    *(uint8_t*)0x7fff001fee7c = t521;
    *(uint8_t*)0x7fff001fee7b = t522;
    *(uint8_t*)0x7fff001fee7a = t523;
    *(uint8_t*)0x7fff001fee79 = t524;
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
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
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
    *(uint8_t*)0x7fff001feebf = t532;
    *(uint8_t*)0x7fff001feebe = t533;
    *(uint8_t*)0x7fff001feebd = t534;
    *(uint8_t*)0x7fff001feebc = t535;
    *(uint8_t*)0x7fff001feebb = t536;
    *(uint8_t*)0x7fff001feeba = t537;
    *(uint8_t*)0x7fff001feeb9 = t538;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t539;
    *(uint8_t*)0x7fff001feec6 = t540;
    *(uint8_t*)0x7fff001feec5 = t541;
    *(uint8_t*)0x7fff001feec4 = t542;
    *(uint8_t*)0x7fff001feec3 = t543;
    *(uint8_t*)0x7fff001feec2 = t544;
    *(uint8_t*)0x7fff001feec1 = t545;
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
    *(uint8_t*)0x7fff001feee7 = t546;
    *(uint8_t*)0x7fff001feee6 = t547;
    *(uint8_t*)0x7fff001feee5 = t548;
    *(uint8_t*)0x7fff001feee4 = t549;
    *(uint8_t*)0x7fff001feee3 = t550;
    *(uint8_t*)0x7fff001feee2 = t551;
    *(uint8_t*)0x7fff001feee1 = t552;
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
    *(uint8_t*)0x7fff001feeff = t553;
    *(uint8_t*)0x7fff001feefe = t554;
    *(uint8_t*)0x7fff001feefd = t555;
    *(uint8_t*)0x7fff001feefc = t556;
    *(uint8_t*)0x7fff001feefb = t557;
    *(uint8_t*)0x7fff001feefa = t558;
    *(uint8_t*)0x7fff001feef9 = t559;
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
    *(uint8_t*)0x7fff001fef0f = t560;
    *(uint8_t*)0x7fff001fef0e = t561;
    *(uint8_t*)0x7fff001fef0d = t562;
    *(uint8_t*)0x7fff001fef0c = t563;
    *(uint8_t*)0x7fff001fef0b = t564;
    *(uint8_t*)0x7fff001fef0a = t565;
    *(uint8_t*)0x7fff001fef09 = t566;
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
    *(uint8_t*)0x7fff001fef37 = t567;
    *(uint8_t*)0x7fff001fef36 = t568;
    *(uint8_t*)0x7fff001fef35 = t569;
    *(uint8_t*)0x7fff001fef34 = t570;
    *(uint8_t*)0x7fff001fef33 = t571;
    *(uint8_t*)0x7fff001fef32 = t572;
    *(uint8_t*)0x7fff001fef31 = t573;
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
    *(uint8_t*)0x7fff001fef67 = t574;
    *(uint8_t*)0x7fff001fef66 = t575;
    *(uint8_t*)0x7fff001fef65 = t576;
    *(uint8_t*)0x7fff001fef64 = t577;
    *(uint8_t*)0x7fff001fef63 = t578;
    *(uint8_t*)0x7fff001fef62 = t579;
    *(uint8_t*)0x7fff001fef61 = t580;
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
    *(uint8_t*)0x7fff001fef7f = t581;
    *(uint8_t*)0x7fff001fef7e = t582;
    *(uint8_t*)0x7fff001fef7d = t583;
    *(uint8_t*)0x7fff001fef7c = t584;
    *(uint8_t*)0x7fff001fef7b = t585;
    *(uint8_t*)0x7fff001fef7a = t586;
    *(uint8_t*)0x7fff001fef79 = t587;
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
    *(uint8_t*)0x7fff001fefbf = t588;
    *(uint8_t*)0x7fff001fefbe = t589;
    *(uint8_t*)0x7fff001fefbd = t590;
    *(uint8_t*)0x7fff001fefbc = t591;
    *(uint8_t*)0x7fff001fefbb = t592;
    *(uint8_t*)0x7fff001fefba = t593;
    *(uint8_t*)0x7fff001fefb9 = t594;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bad97: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815fe088: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815fe099: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180857f10: push rbp
    *(uint8_t*)0x7fff001fee37 = t588;
    *(uint8_t*)0x7fff001fee36 = t589;
    *(uint8_t*)0x7fff001fee35 = t590;
    *(uint8_t*)0x7fff001fee34 = t591;
    *(uint8_t*)0x7fff001fee33 = t592;
    *(uint8_t*)0x7fff001fee32 = t593;
    *(uint8_t*)0x7fff001fee31 = t594;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180857f2d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa54dc59c3044c641;

    // 0x180857f40: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa54dc59c3044c642;

    // 0x180857f46: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2825;

    // 0x180857f6f: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v2859;

    // 0x180857f8e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x87f66de2bf1fd92b;

    // 0x180857fa1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x87f66de2bf1fd92c;

    // 0x180857fad: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2838;

    // 0x180858026: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3057;

    // 0x180858032: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t595;
    *(uint8_t*)0x7fff001fed8e = t596;
    *(uint8_t*)0x7fff001fed8d = t597;
    *(uint8_t*)0x7fff001fed8c = t598;
    *(uint8_t*)0x7fff001fed8b = t599;
    *(uint8_t*)0x7fff001fed8a = t600;
    *(uint8_t*)0x7fff001fed89 = t601;
    *(uint64_t*)0x7fff001fed88 = v3070;

    // 0x18085803e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t602;
    *(uint8_t*)0x7fff001fedc6 = t603;
    *(uint8_t*)0x7fff001fedc5 = t604;
    *(uint8_t*)0x7fff001fedc4 = t605;
    *(uint8_t*)0x7fff001fedc3 = t606;
    *(uint8_t*)0x7fff001fedc2 = t607;
    *(uint8_t*)0x7fff001fedc1 = t608;
    *(uint64_t*)0x7fff001fedc0 = v3083;

    // 0x180858047: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v3096;

    // 0x180858056: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t609;
    *(uint8_t*)0x7fff001fed96 = t610;
    *(uint8_t*)0x7fff001fed95 = t611;
    *(uint8_t*)0x7fff001fed94 = t612;
    *(uint8_t*)0x7fff001fed93 = t613;
    *(uint8_t*)0x7fff001fed92 = t614;
    *(uint8_t*)0x7fff001fed91 = t615;
    *(uint64_t*)0x7fff001fed90 = v3109;

    // 0x180858065: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t616;
    *(uint8_t*)0x7fff001fee1e = t617;
    *(uint8_t*)0x7fff001fee1d = t618;
    *(uint8_t*)0x7fff001fee1c = t619;
    *(uint8_t*)0x7fff001fee1b = t620;
    *(uint8_t*)0x7fff001fee1a = t621;
    *(uint8_t*)0x7fff001fee19 = t622;
    *(uint64_t*)0x7fff001fee18 = v3122;

    // 0x180858071: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t623;
    *(uint8_t*)0x7fff001fecee = t624;
    *(uint8_t*)0x7fff001feced = t625;
    *(uint8_t*)0x7fff001fecec = t626;
    *(uint8_t*)0x7fff001feceb = t627;
    *(uint8_t*)0x7fff001fecea = t628;
    *(uint8_t*)0x7fff001fece9 = t629;
    *(uint64_t*)0x7fff001fece8 = v3135;

    // 0x180858080: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t630;
    *(uint8_t*)0x7fff001fedee = t631;
    *(uint8_t*)0x7fff001feded = t632;
    *(uint8_t*)0x7fff001fedec = t633;
    *(uint8_t*)0x7fff001fedeb = t634;
    *(uint8_t*)0x7fff001fedea = t635;
    *(uint8_t*)0x7fff001fede9 = t636;
    *(uint64_t*)0x7fff001fede8 = v3148;

    // 0x18085808c: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t637;
    *(uint8_t*)0x7fff001fed86 = t638;
    *(uint8_t*)0x7fff001fed85 = t639;
    *(uint8_t*)0x7fff001fed84 = t640;
    *(uint8_t*)0x7fff001fed83 = t641;
    *(uint8_t*)0x7fff001fed82 = t642;
    *(uint8_t*)0x7fff001fed81 = t643;
    *(uint64_t*)0x7fff001fed80 = v3161;

    // 0x18085809b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3174;

    // 0x1808580a7: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t644;
    *(uint8_t*)0x7fff001fed6e = t645;
    *(uint8_t*)0x7fff001fed6d = t646;
    *(uint8_t*)0x7fff001fed6c = t647;
    *(uint8_t*)0x7fff001fed6b = t648;
    *(uint8_t*)0x7fff001fed6a = t649;
    *(uint8_t*)0x7fff001fed69 = t650;
    *(uint64_t*)0x7fff001fed68 = v3187;

    // 0x1808580bb: mov qword ptr [rcx + rdx], rdi
    *(uint64_t*)0x7fff001fed58 = v3035;

    // 0x180858150: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3354;

    // 0x180858157: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v3372;

    // 0x180858161: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t651;
    *(uint8_t*)0x7fff001fed3e = t652;
    *(uint8_t*)0x7fff001fed3d = t653;
    *(uint8_t*)0x7fff001fed3c = t654;
    *(uint8_t*)0x7fff001fed3b = t655;
    *(uint8_t*)0x7fff001fed3a = t656;
    *(uint8_t*)0x7fff001fed39 = t657;
    *(uint64_t*)0x7fff001fed38 = v3391;

    // 0x180858175: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3412;

    // 0x18085817f: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3430;

    // 0x180858189: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t658;
    *(uint8_t*)0x7fff001fee06 = t659;
    *(uint8_t*)0x7fff001fee05 = t660;
    *(uint8_t*)0x7fff001fee04 = t661;
    *(uint8_t*)0x7fff001fee03 = t662;
    *(uint8_t*)0x7fff001fee02 = t663;
    *(uint8_t*)0x7fff001fee01 = t664;
    *(uint64_t*)0x7fff001fee00 = v3449;

    // 0x18085819f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3476;

    // 0x1808581b0: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1808581b7: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3512;

    // 0x1808581c2: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3530;

    // 0x1808581d0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3468;

    // 0x1808581df: lea r8d, [rsi + 0x34]
    *(bytes<0>*)<sym> = t665;

    // 0x1808581e8: and r8d, eax
    *(bytes<0>*)<sym> = t666;

    // 0x1808581f5: cmp r8d, 0x34
    *(bytes<0>*)<sym> = t667;

    // 0x1808581fd: add ecx, r10d
    *(bytes<0>*)<sym> = t668;

    // 0x180858211: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x18085821b: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t669;

    // 0x180858225: and r12d, r10d
    *(bytes<0>*)<sym> = t670;

    // 0x180858228: add r12d, r15d
    *(bytes<0>*)<sym> = t671;

    // 0x1808582fd: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v3927;

    // 0x180858312: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v3963;

    // 0x18085833b: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4014;

    // 0x18085834c: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3762;

    // 0x18085838a: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4112;

    // 0x1808583c1: mov qword ptr [rcx + r14], r11
    *(uint8_t*)0x7fff001fed5f = 0x91;
    *(uint8_t*)0x7fff001fed5e = 0xd0;
    *(uint8_t*)0x7fff001fed5d = 0x59;
    *(uint8_t*)0x7fff001fed5c = 0x2f;
    *(uint8_t*)0x7fff001fed5b = 0x6c;
    *(uint8_t*)0x7fff001fed5a = 0x8e;
    *(uint8_t*)0x7fff001fed59 = 0x6c;
    *(uint64_t*)0x7fff001fed58 = v3570;

    // 0x1808583db: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808583e6: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4229;

    // 0x1808583fb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4246;

    // 0x1808584b6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t672;
    *(uint8_t*)0x7fff001fedd6 = t673;
    *(uint8_t*)0x7fff001fedd5 = t674;
    *(uint8_t*)0x7fff001fedd4 = t675;
    *(uint8_t*)0x7fff001fedd3 = t676;
    *(uint8_t*)0x7fff001fedd2 = t677;
    *(uint8_t*)0x7fff001fedd1 = t678;
    *(uint64_t*)0x7fff001fedd0 = v4466;

    // 0x1808584f9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t679;
    *(uint8_t*)0x7fff001fedde = t680;
    *(uint8_t*)0x7fff001feddd = t681;
    *(uint8_t*)0x7fff001feddc = t682;
    *(uint8_t*)0x7fff001feddb = t683;
    *(uint8_t*)0x7fff001fedda = t684;
    *(uint8_t*)0x7fff001fedd9 = t685;
    *(uint64_t*)0x7fff001fedd8 = v4546;

    // 0x180858505: and ecx, edx
    *(bytes<0>*)<sym> = t686;

    // 0x18085850a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t687;
    *(uint8_t*)0x7fff001fed26 = t688;
    *(uint8_t*)0x7fff001fed25 = t689;
    *(uint8_t*)0x7fff001fed24 = t690;
    *(uint8_t*)0x7fff001fed23 = t691;
    *(uint8_t*)0x7fff001fed22 = t692;
    *(uint8_t*)0x7fff001fed21 = t693;
    *(uint64_t*)0x7fff001fed20 = v4569;

    // 0x180858615: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4883;

    // 0x180858630: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v4227;

    // 0x18085866b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x12d775e286b4c44a;

    // 0x1808586a2: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v5050;

    // 0x1808587b4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf43e889d67835e79;

    // 0x1808587ca: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5397;

    // 0x180858800: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v5468;

    // 0x18085880d: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v4900;

    // 0x1808588fa: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v5759;

    // 0x180858948: cmp r13, rcx
    *(bytes<0>*)<sym> = t694;

    // 0x18085897b: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5911;

    // 0x180858989: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t695;
    *(uint8_t*)0x7fff001fed4e = t696;
    *(uint8_t*)0x7fff001fed4d = t697;
    *(uint8_t*)0x7fff001fed4c = t698;
    *(uint8_t*)0x7fff001fed4b = t699;
    *(uint8_t*)0x7fff001fed4a = t700;
    *(uint8_t*)0x7fff001fed49 = t701;
    *(uint64_t*)0x7fff001fed48 = v5940;

    // 0x1808589c7: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t702;
    *(uint8_t*)0x7fff001fedce = t703;
    *(uint8_t*)0x7fff001fedcd = t704;
    *(uint8_t*)0x7fff001fedcc = t705;
    *(uint8_t*)0x7fff001fedcb = t706;
    *(uint8_t*)0x7fff001fedca = t707;
    *(uint8_t*)0x7fff001fedc9 = t708;
    *(uint64_t*)0x7fff001fedc8 = v6046;

    // 0x180858a81: and r14d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t709;

    // 0x180858a8c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t710;
    *(uint8_t*)0x7fff001fee1e = t711;
    *(uint8_t*)0x7fff001fee1d = t712;
    *(uint8_t*)0x7fff001fee1c = t713;
    *(uint8_t*)0x7fff001fee1b = t714;
    *(uint8_t*)0x7fff001fee1a = t715;
    *(uint8_t*)0x7fff001fee19 = t716;
    *(uint64_t*)0x7fff001fee18 = v6259;

    // 0x180858ab8: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v6315;

    // 0x180858acd: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xfe00e033;

    // 0x180858ae8: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6403;

    // 0x180858af5: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfc633585;

    // 0x180858afd: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x39cca7b;

    // 0x180858b5c: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v6595;

    // 0x180858b8e: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v6239;

    // 0x180858bff: or ebx, r9d
    *(bytes<0>*)<sym> = t717;

    // 0x180858c02: cmp rdx, rdi
    *(bytes<0>*)<sym> = t718;

    // 0x180858c05: adc r11d, r9d
    *(bytes<0>*)<sym> = t719;

    // 0x180858c0b: cmp rdx, rax
    *(bytes<0>*)<sym> = t720;

    // 0x180858c0e: sbb r11d, ebx
    *(bytes<0>*)<sym> = t721;

    // 0x180858c18: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t722;
    *(uint8_t*)0x7fff001fed9e = t723;
    *(uint8_t*)0x7fff001fed9d = t724;
    *(uint8_t*)0x7fff001fed9c = t725;
    *(uint8_t*)0x7fff001fed9b = t726;
    *(uint8_t*)0x7fff001fed9a = t727;
    *(uint8_t*)0x7fff001fed99 = t728;
    *(uint64_t*)0x7fff001fed98 = v6838;

    // 0x180858c60: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t729;
    *(uint8_t*)0x7fff001fedbe = t730;
    *(uint8_t*)0x7fff001fedbd = t731;
    *(uint8_t*)0x7fff001fedbc = t732;
    *(uint8_t*)0x7fff001fedbb = t733;
    *(uint8_t*)0x7fff001fedba = t734;
    *(uint8_t*)0x7fff001fedb9 = t735;
    *(uint64_t*)0x7fff001fedb8 = v6940;

    // 0x180858c88: and eax, r14d
    *(bytes<0>*)<sym> = t736;

    // 0x180858c8b: add eax, eax
    *(bytes<0>*)<sym> = t737;

    // 0x180858c8d: lea r8d, [r11 + r14]
    *(bytes<0>*)<sym> = t738;

    // 0x180858c94: sub r8d, eax
    *(bytes<0>*)<sym> = t739;

    // 0x180858ca5: and r10d, eax
    *(bytes<0>*)<sym> = t740;

    // 0x180858cb9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t741;
    *(uint8_t*)0x7fff001fee06 = t742;
    *(uint8_t*)0x7fff001fee05 = t743;
    *(uint8_t*)0x7fff001fee04 = t744;
    *(uint8_t*)0x7fff001fee03 = t745;
    *(uint8_t*)0x7fff001fee02 = t746;
    *(uint8_t*)0x7fff001fee01 = t747;
    *(uint64_t*)0x7fff001fee00 = v7043;

    // 0x180858cc5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t748;
    *(uint8_t*)0x7fff001fee1e = t749;
    *(uint8_t*)0x7fff001fee1d = t750;
    *(uint8_t*)0x7fff001fee1c = t751;
    *(uint8_t*)0x7fff001fee1b = t752;
    *(uint8_t*)0x7fff001fee1a = t753;
    *(uint8_t*)0x7fff001fee19 = t754;
    *(uint64_t*)0x7fff001fee18 = v7064;

    // 0x180858cd3: and edx, eax
    *(bytes<0>*)<sym> = t755;

    // 0x180858cd5: and r8d, eax
    *(bytes<0>*)<sym> = t756;

    // 0x180858cf2: add r9d, eax
    *(bytes<0>*)<sym> = t757;

    // 0x180858cf7: cmp esi, edx
    *(bytes<0>*)<sym> = t758;

    // 0x180858cfe: cmp r8d, edx
    *(bytes<0>*)<sym> = t759;

    // 0x180858d05: add r9d, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x180858d0b: sub r9d, r10d
    *(bytes<0>*)<sym> = t761;

    // 0x180858d0e: sub r9d, esi
    *(bytes<0>*)<sym> = t762;

    // 0x180858d29: and r14d, r11d
    *(bytes<0>*)<sym> = t763;

    // 0x180858d2c: and edx, r13d
    *(bytes<0>*)<sym> = t764;

    // 0x180858d2f: and r15d, r13d
    *(bytes<0>*)<sym> = t765;

    // 0x180858d3d: cmp edi, edx
    *(bytes<0>*)<sym> = t766;

    // 0x180858d43: add eax, ecx
    *(bytes<0>*)<sym> = t767;

    // 0x180858d47: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t768;

    // 0x180858d50: and edi, ecx
    *(bytes<0>*)<sym> = t769;

    // 0x180858d52: or edi, r11d
    *(bytes<0>*)<sym> = t770;

    // 0x180858d57: cmp r15d, edx
    *(bytes<0>*)<sym> = t771;

    // 0x180858d73: add r10d, esi
    *(bytes<0>*)<sym> = t772;

    // 0x180858d76: neg r10d
    *(bytes<0>*)<sym> = t773;

    // 0x180858d7b: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t774;

    // 0x180858d85: and ecx, esi
    *(bytes<0>*)<sym> = t775;

    // 0x180858d87: or ecx, eax
    *(bytes<0>*)<sym> = t776;

    // 0x180858d89: add ecx, r14d
    *(bytes<0>*)<sym> = t777;

    // 0x180858d8c: add ebx, r9d
    *(bytes<0>*)<sym> = t778;

    // 0x180858d8f: add ebx, edi
    *(bytes<0>*)<sym> = t779;

    // 0x180858d91: sub ebx, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x180858e3b: mov r11d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t781;

    // 0x180858ed5: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180858efa: cmp edi, r13d
    *(bytes<0>*)<sym> = 0xffe00040;

    // 0x180858f13: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t782;
    *(uint8_t*)0x7fff001fee06 = t783;
    *(uint8_t*)0x7fff001fee05 = t784;
    *(uint8_t*)0x7fff001fee04 = t785;
    *(uint8_t*)0x7fff001fee03 = t786;
    *(uint8_t*)0x7fff001fee02 = t787;
    *(uint8_t*)0x7fff001fee01 = t788;
    *(uint64_t*)0x7fff001fee00 = v7900;

    // 0x180858f1e: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t782;
    *(uint8_t*)0x7fff001fee46 = t783;
    *(uint8_t*)0x7fff001fee45 = t784;
    *(uint8_t*)0x7fff001fee44 = t785;
    *(uint8_t*)0x7fff001fee43 = t786;
    *(uint8_t*)0x7fff001fee42 = t787;
    *(uint8_t*)0x7fff001fee41 = t788;
    *(uint64_t*)0x7fff001fee40 = v7900;

    // 0x180858f21: mov qword ptr [rax + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t789;
    *(uint8_t*)0x7fff001fee7e = t790;
    *(uint8_t*)0x7fff001fee7d = t791;
    *(uint8_t*)0x7fff001fee7c = t792;
    *(uint8_t*)0x7fff001fee7b = t793;
    *(uint8_t*)0x7fff001fee7a = t794;
    *(uint8_t*)0x7fff001fee79 = t795;
    *(uint64_t*)0x7fff001fee78 = v6617;

    // 0x180858f29: mov qword ptr [rax + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t796;
    *(uint8_t*)0x7fff001feebe = t797;
    *(uint8_t*)0x7fff001feebd = t798;
    *(uint8_t*)0x7fff001feebc = t799;
    *(uint8_t*)0x7fff001feebb = t800;
    *(uint8_t*)0x7fff001feeba = t801;
    *(uint8_t*)0x7fff001feeb9 = t802;
    *(uint64_t*)0x7fff001feeb8 = v7937;

    // 0x180858f2d: mov qword ptr [rax + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t803;
    *(uint8_t*)0x7fff001feec6 = t804;
    *(uint8_t*)0x7fff001feec5 = t805;
    *(uint8_t*)0x7fff001feec4 = t806;
    *(uint8_t*)0x7fff001feec3 = t807;
    *(uint8_t*)0x7fff001feec2 = t808;
    *(uint8_t*)0x7fff001feec1 = t809;
    *(uint64_t*)0x7fff001feec0 = v7637;

    // 0x180858f34: mov qword ptr [rax + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t810;
    *(uint8_t*)0x7fff001fef0e = t811;
    *(uint8_t*)0x7fff001fef0d = t812;
    *(uint8_t*)0x7fff001fef0c = t813;
    *(uint8_t*)0x7fff001fef0b = t814;
    *(uint8_t*)0x7fff001fef0a = t815;
    *(uint8_t*)0x7fff001fef09 = t816;
    *(uint64_t*)0x7fff001fef08 = v7662;

    // 0x180858f3f: mov qword ptr [rax + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t817;
    *(uint8_t*)0x7fff001fef66 = t818;
    *(uint8_t*)0x7fff001fef65 = t819;
    *(uint8_t*)0x7fff001fef64 = t820;
    *(uint8_t*)0x7fff001fef63 = t821;
    *(uint8_t*)0x7fff001fef62 = t822;
    *(uint8_t*)0x7fff001fef61 = t823;
    *(uint64_t*)0x7fff001fef60 = v7713;

    // 0x180858f4b: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1fffc0;

    // 0x180858fd2: mov qword ptr [r10 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v8189;

    // 0x180859188: mov qword ptr [r12 + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t824;
    *(uint8_t*)0x7fff001fefbe = t825;
    *(uint8_t*)0x7fff001fefbd = t826;
    *(uint8_t*)0x7fff001fefbc = t827;
    *(uint8_t*)0x7fff001fefbb = t828;
    *(uint8_t*)0x7fff001fefba = t829;
    *(uint8_t*)0x7fff001fefb9 = t830;
    *(uint64_t*)0x7fff001fefb8 = v8633;

    // 0x1808591cc: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8714;

    // 0x180857f10: push rbp
    *(uint8_t*)0x7fff001fee37 = t831;
    *(uint8_t*)0x7fff001fee36 = t832;
    *(uint8_t*)0x7fff001fee35 = t833;
    *(uint8_t*)0x7fff001fee34 = t834;
    *(uint8_t*)0x7fff001fee33 = t835;
    *(uint8_t*)0x7fff001fee32 = t836;
    *(uint8_t*)0x7fff001fee31 = t837;
    *(uint64_t*)0x7fff001fee30 = v8865;

    // 0x180857f2d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2f84c9b6cb13d0d1;

    // 0x180857f40: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2f84c9b6cb13d0d2;

    // 0x180857f46: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8925;

    // 0x180857f6f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xc;
    *(uint8_t*)0x7fff001fed76 = 0xa3;
    *(uint8_t*)0x7fff001fed75 = 0x5d;
    *(uint8_t*)0x7fff001fed74 = 0x1a;
    *(uint8_t*)0x7fff001fed73 = 0xdb;
    *(uint8_t*)0x7fff001fed72 = 0x3d;
    *(uint8_t*)0x7fff001fed71 = 0x5e;
    *(uint64_t*)0x7fff001fed70 = v8959;

    // 0x180857f8e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x122d71fd59eee3bb;

    // 0x180857f91: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180857fa1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x122d71fd59eee3bc;

    // 0x180857fad: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v8938;

    // 0x180858026: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t838;
    *(uint8_t*)0x7fff001fed66 = t839;
    *(uint8_t*)0x7fff001fed65 = t840;
    *(uint8_t*)0x7fff001fed64 = t841;
    *(uint8_t*)0x7fff001fed63 = t842;
    *(uint8_t*)0x7fff001fed62 = t843;
    *(uint8_t*)0x7fff001fed61 = t844;
    *(uint64_t*)0x7fff001fed60 = v9157;

    // 0x180858032: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t845;
    *(uint8_t*)0x7fff001fed8e = t846;
    *(uint8_t*)0x7fff001fed8d = t847;
    *(uint8_t*)0x7fff001fed8c = t848;
    *(uint8_t*)0x7fff001fed8b = t849;
    *(uint8_t*)0x7fff001fed8a = t850;
    *(uint8_t*)0x7fff001fed89 = t851;
    *(uint64_t*)0x7fff001fed88 = v9170;

    // 0x18085803e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t852;
    *(uint8_t*)0x7fff001fedc6 = t853;
    *(uint8_t*)0x7fff001fedc5 = t854;
    *(uint8_t*)0x7fff001fedc4 = t855;
    *(uint8_t*)0x7fff001fedc3 = t856;
    *(uint8_t*)0x7fff001fedc2 = t857;
    *(uint8_t*)0x7fff001fedc1 = t858;
    *(uint64_t*)0x7fff001fedc0 = v9183;

    // 0x180858047: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v9196;

    // 0x180858056: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t859;
    *(uint8_t*)0x7fff001fed96 = t860;
    *(uint8_t*)0x7fff001fed95 = t861;
    *(uint8_t*)0x7fff001fed94 = t862;
    *(uint8_t*)0x7fff001fed93 = t863;
    *(uint8_t*)0x7fff001fed92 = t864;
    *(uint8_t*)0x7fff001fed91 = t865;
    *(uint64_t*)0x7fff001fed90 = v9209;

    // 0x180858065: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t866;
    *(uint8_t*)0x7fff001fee1e = t867;
    *(uint8_t*)0x7fff001fee1d = t868;
    *(uint8_t*)0x7fff001fee1c = t869;
    *(uint8_t*)0x7fff001fee1b = t870;
    *(uint8_t*)0x7fff001fee1a = t871;
    *(uint8_t*)0x7fff001fee19 = t872;
    *(uint64_t*)0x7fff001fee18 = v9222;

    // 0x180858071: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t873;
    *(uint8_t*)0x7fff001fecee = t874;
    *(uint8_t*)0x7fff001feced = t875;
    *(uint8_t*)0x7fff001fecec = t876;
    *(uint8_t*)0x7fff001feceb = t877;
    *(uint8_t*)0x7fff001fecea = t878;
    *(uint8_t*)0x7fff001fece9 = t879;
    *(uint64_t*)0x7fff001fece8 = v9235;

    // 0x180858080: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t880;
    *(uint8_t*)0x7fff001fedee = t881;
    *(uint8_t*)0x7fff001feded = t882;
    *(uint8_t*)0x7fff001fedec = t883;
    *(uint8_t*)0x7fff001fedeb = t884;
    *(uint8_t*)0x7fff001fedea = t885;
    *(uint8_t*)0x7fff001fede9 = t886;
    *(uint64_t*)0x7fff001fede8 = v9248;

    // 0x18085808c: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t887;
    *(uint8_t*)0x7fff001fed86 = t888;
    *(uint8_t*)0x7fff001fed85 = t889;
    *(uint8_t*)0x7fff001fed84 = t890;
    *(uint8_t*)0x7fff001fed83 = t891;
    *(uint8_t*)0x7fff001fed82 = t892;
    *(uint8_t*)0x7fff001fed81 = t893;
    *(uint64_t*)0x7fff001fed80 = v9261;

    // 0x18085809b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9274;

    // 0x1808580a7: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t894;
    *(uint8_t*)0x7fff001fed6e = t895;
    *(uint8_t*)0x7fff001fed6d = t896;
    *(uint8_t*)0x7fff001fed6c = t897;
    *(uint8_t*)0x7fff001fed6b = t898;
    *(uint8_t*)0x7fff001fed6a = t899;
    *(uint8_t*)0x7fff001fed69 = t900;
    *(uint64_t*)0x7fff001fed68 = v9287;

    // 0x1808580bb: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v9135;

    // 0x180858150: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9454;

    // 0x180858157: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xd4;
    *(uint8_t*)0x7fff001fed36 = 0x25;
    *(uint8_t*)0x7fff001fed35 = 0x8f;
    *(uint8_t*)0x7fff001fed34 = 0x1a;
    *(uint8_t*)0x7fff001fed33 = 0x7c;
    *(uint8_t*)0x7fff001fed32 = 0x71;
    *(uint8_t*)0x7fff001fed31 = 0x6c;
    *(uint64_t*)0x7fff001fed30 = v9472;

    // 0x180858161: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t901;
    *(uint8_t*)0x7fff001fed3e = t902;
    *(uint8_t*)0x7fff001fed3d = t903;
    *(uint8_t*)0x7fff001fed3c = t904;
    *(uint8_t*)0x7fff001fed3b = t905;
    *(uint8_t*)0x7fff001fed3a = t906;
    *(uint8_t*)0x7fff001fed39 = t907;
    *(uint64_t*)0x7fff001fed38 = v9491;

    // 0x180858175: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xd2;
    *(uint8_t*)0x7fff001fed0e = 0x5f;
    *(uint8_t*)0x7fff001fed0d = 0xd;
    *(uint8_t*)0x7fff001fed0c = 0xa9;
    *(uint8_t*)0x7fff001fed0b = 0x41;
    *(uint8_t*)0x7fff001fed0a = 0xe0;
    *(uint8_t*)0x7fff001fed09 = 0x2;
    *(uint64_t*)0x7fff001fed08 = v9512;

    // 0x18085817f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x2d;
    *(uint8_t*)0x7fff001fed1e = 0xa0;
    *(uint8_t*)0x7fff001fed1d = 0x72;
    *(uint8_t*)0x7fff001fed1c = 0x57;
    *(uint8_t*)0x7fff001fed1b = 0xbe;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0xd;
    *(uint64_t*)0x7fff001fed18 = v9530;

    // 0x180858189: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t908;
    *(uint8_t*)0x7fff001fee06 = t909;
    *(uint8_t*)0x7fff001fee05 = t910;
    *(uint8_t*)0x7fff001fee04 = t911;
    *(uint8_t*)0x7fff001fee03 = t912;
    *(uint8_t*)0x7fff001fee02 = t913;
    *(uint8_t*)0x7fff001fee01 = t914;
    *(uint64_t*)0x7fff001fee00 = v9549;

    // 0x18085819f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v9576;

    // 0x1808581b0: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xcb;
    *(uint8_t*)0x7fff001fedf6 = 0x87;
    *(uint8_t*)0x7fff001fedf5 = 0x64;
    *(uint8_t*)0x7fff001fedf4 = 0xb7;
    *(uint8_t*)0x7fff001fedf3 = 0x7c;
    *(uint8_t*)0x7fff001fedf2 = 0xf4;
    *(uint8_t*)0x7fff001fedf1 = 0x5d;
    *(uint64_t*)0x7fff001fedf0 = v8892;

    // 0x1808581b7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9612;

    // 0x1808581c2: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9630;

    // 0x1808581d0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9568;

    // 0x1808581df: lea r8d, [rsi + 0x34]
    *(bytes<0>*)<sym> = t915;

    // 0x1808581e8: and r8d, eax
    *(bytes<0>*)<sym> = t916;

    // 0x1808581f5: cmp r8d, 0x34
    *(bytes<0>*)<sym> = t917;

    // 0x1808581fd: add ecx, r10d
    *(bytes<0>*)<sym> = t918;

    // 0x180858211: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v8641;

    // 0x18085821b: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t919;

    // 0x180858225: and r12d, r10d
    *(bytes<0>*)<sym> = t920;

    // 0x180858228: add r12d, r15d
    *(bytes<0>*)<sym> = t921;

    // 0x1808582fd: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint64_t*)0x7fff001fed28 = v10027;

    // 0x18085830c: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180858312: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x7a;
    *(uint8_t*)0x7fff001fecde = 0x19;
    *(uint8_t*)0x7fff001fecdd = 0xe;
    *(uint8_t*)0x7fff001fecdc = 0xb6;
    *(uint8_t*)0x7fff001fecdb = 0x51;
    *(uint8_t*)0x7fff001fecda = 0xd0;
    *(uint8_t*)0x7fff001fecd9 = 0x1e;
    *(uint64_t*)0x7fff001fecd8 = v10063;

    // 0x18085833b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10114;

    // 0x18085834c: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9862;

    // 0x18085838a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10212;

    // 0x1808583c1: mov qword ptr [rcx + r14], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v9670;

    // 0x1808583db: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808583e6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10329;

    // 0x1808583fb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10346;

    // 0x1808584b6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t922;
    *(uint8_t*)0x7fff001fedd6 = t923;
    *(uint8_t*)0x7fff001fedd5 = t924;
    *(uint8_t*)0x7fff001fedd4 = t925;
    *(uint8_t*)0x7fff001fedd3 = t926;
    *(uint8_t*)0x7fff001fedd2 = t927;
    *(uint8_t*)0x7fff001fedd1 = t928;
    *(uint64_t*)0x7fff001fedd0 = v10566;

    // 0x1808584f9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t929;
    *(uint8_t*)0x7fff001fedde = t930;
    *(uint8_t*)0x7fff001feddd = t931;
    *(uint8_t*)0x7fff001feddc = t932;
    *(uint8_t*)0x7fff001feddb = t933;
    *(uint8_t*)0x7fff001fedda = t934;
    *(uint8_t*)0x7fff001fedd9 = t935;
    *(uint64_t*)0x7fff001fedd8 = v10646;

    // 0x180858505: and ecx, edx
    *(bytes<0>*)<sym> = t936;

    // 0x18085850a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t937;
    *(uint8_t*)0x7fff001fed26 = t938;
    *(uint8_t*)0x7fff001fed25 = t939;
    *(uint8_t*)0x7fff001fed24 = t940;
    *(uint8_t*)0x7fff001fed23 = t941;
    *(uint8_t*)0x7fff001fed22 = t942;
    *(uint8_t*)0x7fff001fed21 = t943;
    *(uint64_t*)0x7fff001fed20 = v10669;

    // 0x180858615: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10983;

    // 0x180858630: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10327;

    // 0x18085866b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8f83b9f8642104c;

    // 0x1808586a2: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11150;

    // 0x1808587b4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf43e889d67835e79;

    // 0x1808587ca: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11497;

    // 0x180858800: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0xfb;
    *(uint8_t*)0x7fff001fed46 = 0xc4;
    *(uint8_t*)0x7fff001fed45 = 0xac;
    *(uint8_t*)0x7fff001fed44 = 0x61;
    *(uint8_t*)0x7fff001fed43 = 0x71;
    *(uint8_t*)0x7fff001fed42 = 0xf1;
    *(uint8_t*)0x7fff001fed41 = 0x90;
    *(uint64_t*)0x7fff001fed40 = v11568;

    // 0x18085880d: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t944;
    *(uint8_t*)0x7fff001fedce = t945;
    *(uint8_t*)0x7fff001fedcd = t946;
    *(uint8_t*)0x7fff001fedcc = t947;
    *(uint8_t*)0x7fff001fedcb = t948;
    *(uint8_t*)0x7fff001fedca = t949;
    *(uint8_t*)0x7fff001fedc9 = t950;
    *(uint64_t*)0x7fff001fedc8 = v11000;

    // 0x1808588fa: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11859;

    // 0x180858948: cmp r13, rcx
    *(bytes<0>*)<sym> = t951;

    // 0x180858974: movzx ecx, r15b
    *(bytes<0>*)<sym> = t952;
    *(bytes<0>*)<sym> = t953;

    // 0x180858978: and r12d, ecx
    *(bytes<0>*)<sym> = t954;

    // 0x18085897b: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t955;
    *(uint8_t*)0x7fff001fee26 = t956;
    *(uint8_t*)0x7fff001fee25 = t957;
    *(uint8_t*)0x7fff001fee24 = t958;
    *(uint8_t*)0x7fff001fee23 = t959;
    *(uint8_t*)0x7fff001fee22 = t960;
    *(uint8_t*)0x7fff001fee21 = t961;
    *(uint64_t*)0x7fff001fee20 = v12014;

    // 0x180858989: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t962;
    *(uint8_t*)0x7fff001fed4e = t963;
    *(uint8_t*)0x7fff001fed4d = t964;
    *(uint8_t*)0x7fff001fed4c = t965;
    *(uint8_t*)0x7fff001fed4b = t966;
    *(uint8_t*)0x7fff001fed4a = t967;
    *(uint8_t*)0x7fff001fed49 = t968;
    *(uint64_t*)0x7fff001fed48 = v12043;

    // 0x1808589c7: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t969;
    *(uint8_t*)0x7fff001fedce = t970;
    *(uint8_t*)0x7fff001fedcd = t971;
    *(uint8_t*)0x7fff001fedcc = t972;
    *(uint8_t*)0x7fff001fedcb = t973;
    *(uint8_t*)0x7fff001fedca = t974;
    *(uint8_t*)0x7fff001fedc9 = t975;
    *(uint64_t*)0x7fff001fedc8 = v12149;

    // 0x180858a81: and r14d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t976;

    // 0x180858a8c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t977;
    *(uint8_t*)0x7fff001fee1e = t978;
    *(uint8_t*)0x7fff001fee1d = t979;
    *(uint8_t*)0x7fff001fee1c = t980;
    *(uint8_t*)0x7fff001fee1b = t981;
    *(uint8_t*)0x7fff001fee1a = t982;
    *(uint8_t*)0x7fff001fee19 = t983;
    *(uint64_t*)0x7fff001fee18 = v12362;

    // 0x180858ab8: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xff;
    *(uint64_t*)0x7fff001fedc0 = v12418;

    // 0x180858acd: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xfd03cbea;

    // 0x180858ae8: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12506;

    // 0x180858af5: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfc22f4a3;

    // 0x180858afd: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3dd0b5d;

    // 0x180858b5c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t984;
    *(uint8_t*)0x7fff001fedee = t985;
    *(uint8_t*)0x7fff001feded = t986;
    *(uint8_t*)0x7fff001fedec = t987;
    *(uint8_t*)0x7fff001fedeb = t988;
    *(uint8_t*)0x7fff001fedea = t989;
    *(uint8_t*)0x7fff001fede9 = t990;
    *(uint64_t*)0x7fff001fede8 = v12698;

    // 0x180858b8e: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xd1;
    *(uint8_t*)0x7fff001fedde = 0x5f;
    *(uint8_t*)0x7fff001feddd = 0xa8;
    *(uint8_t*)0x7fff001feddc = 0xec;
    *(uint8_t*)0x7fff001feddb = 0x87;
    *(uint8_t*)0x7fff001fedda = 0xb7;
    *(uint8_t*)0x7fff001fedd9 = 0x5a;
    *(uint64_t*)0x7fff001fedd8 = v12342;

    // 0x180858bff: or ebx, r9d
    *(bytes<0>*)<sym> = t991;

    // 0x180858c02: cmp rdx, rdi
    *(bytes<0>*)<sym> = t992;

    // 0x180858c05: adc r11d, r9d
    *(bytes<0>*)<sym> = t993;

    // 0x180858c0b: cmp rdx, rax
    *(bytes<0>*)<sym> = v12858;

    // 0x180858c0e: sbb r11d, ebx
    *(bytes<0>*)<sym> = t994;

    // 0x180858c18: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t995;
    *(uint8_t*)0x7fff001fed9e = t996;
    *(uint8_t*)0x7fff001fed9d = t997;
    *(uint8_t*)0x7fff001fed9c = t998;
    *(uint8_t*)0x7fff001fed9b = t999;
    *(uint8_t*)0x7fff001fed9a = t1000;
    *(uint8_t*)0x7fff001fed99 = t1001;
    *(uint64_t*)0x7fff001fed98 = v12941;

    // 0x180858c60: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t1002;
    *(uint8_t*)0x7fff001fedbe = t1003;
    *(uint8_t*)0x7fff001fedbd = t1004;
    *(uint8_t*)0x7fff001fedbc = t1005;
    *(uint8_t*)0x7fff001fedbb = t1006;
    *(uint8_t*)0x7fff001fedba = t1007;
    *(uint8_t*)0x7fff001fedb9 = t1008;
    *(uint64_t*)0x7fff001fedb8 = v13043;

    // 0x180858c88: and eax, r14d
    *(bytes<0>*)<sym> = t1009;

    // 0x180858c8b: add eax, eax
    *(bytes<0>*)<sym> = t1010;

    // 0x180858c8d: lea r8d, [r11 + r14]
    *(bytes<0>*)<sym> = t1011;

    // 0x180858c94: sub r8d, eax
    *(bytes<0>*)<sym> = t1012;

    // 0x180858ca5: and r10d, eax
    *(bytes<0>*)<sym> = t1013;

    // 0x180858cb9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1014;
    *(uint8_t*)0x7fff001fee06 = t1015;
    *(uint8_t*)0x7fff001fee05 = t1016;
    *(uint8_t*)0x7fff001fee04 = t1017;
    *(uint8_t*)0x7fff001fee03 = t1018;
    *(uint8_t*)0x7fff001fee02 = t1019;
    *(uint8_t*)0x7fff001fee01 = t1020;
    *(uint64_t*)0x7fff001fee00 = v13146;

    // 0x180858cc5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1021;
    *(uint8_t*)0x7fff001fee1e = t1022;
    *(uint8_t*)0x7fff001fee1d = t1023;
    *(uint8_t*)0x7fff001fee1c = t1024;
    *(uint8_t*)0x7fff001fee1b = t1025;
    *(uint8_t*)0x7fff001fee1a = t1026;
    *(uint8_t*)0x7fff001fee19 = t1027;
    *(uint64_t*)0x7fff001fee18 = v13167;

    // 0x180858cd3: and edx, eax
    *(bytes<0>*)<sym> = t1028;

    // 0x180858cd5: and r8d, eax
    *(bytes<0>*)<sym> = t1029;

    // 0x180858cf2: add r9d, eax
    *(bytes<0>*)<sym> = t1030;

    // 0x180858cf7: cmp esi, edx
    *(bytes<0>*)<sym> = t1031;

    // 0x180858cfe: cmp r8d, edx
    *(bytes<0>*)<sym> = t1032;

    // 0x180858d05: add r9d, ecx
    *(bytes<0>*)<sym> = t1033;

    // 0x180858d0b: sub r9d, r10d
    *(bytes<0>*)<sym> = t1034;

    // 0x180858d0e: sub r9d, esi
    *(bytes<0>*)<sym> = t1035;

    // 0x180858d29: and r14d, r11d
    *(bytes<0>*)<sym> = t1036;

    // 0x180858d2c: and edx, r13d
    *(bytes<0>*)<sym> = t1037;

    // 0x180858d2f: and r15d, r13d
    *(bytes<0>*)<sym> = t1038;

    // 0x180858d3d: cmp edi, edx
    *(bytes<0>*)<sym> = t1039;

    // 0x180858d43: add eax, ecx
    *(bytes<0>*)<sym> = t1040;

    // 0x180858d47: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t1041;

    // 0x180858d50: and edi, ecx
    *(bytes<0>*)<sym> = t1042;

    // 0x180858d52: or edi, r11d
    *(bytes<0>*)<sym> = t1043;

    // 0x180858d57: cmp r15d, edx
    *(bytes<0>*)<sym> = t1044;

    // 0x180858d6f: mov byte ptr [rdx + rcx], r11b
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x180858d73: add r10d, esi
    *(bytes<0>*)<sym> = t1045;

    // 0x180858d76: neg r10d
    *(bytes<0>*)<sym> = t1046;

    // 0x180858d7b: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t1047;

    // 0x180858d85: and ecx, esi
    *(bytes<0>*)<sym> = t1048;

    // 0x180858d87: or ecx, eax
    *(bytes<0>*)<sym> = t1049;

    // 0x180858d89: add ecx, r14d
    *(bytes<0>*)<sym> = t1050;

    // 0x180858d8c: add ebx, r9d
    *(bytes<0>*)<sym> = t1051;

    // 0x180858d8f: add ebx, edi
    *(bytes<0>*)<sym> = t1052;

    // 0x180858d91: sub ebx, ecx
    *(bytes<0>*)<sym> = t1053;

    // 0x180858e3b: mov r11d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t1054;

    // 0x180858ed5: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180858efa: cmp edi, r13d
    *(bytes<0>*)<sym> = 0xffe00040;

    // 0x180858f13: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t1055;
    *(uint8_t*)0x7fff001fee06 = t1056;
    *(uint8_t*)0x7fff001fee05 = t1057;
    *(uint8_t*)0x7fff001fee04 = t1058;
    *(uint8_t*)0x7fff001fee03 = t1059;
    *(uint8_t*)0x7fff001fee02 = t1060;
    *(uint8_t*)0x7fff001fee01 = t1061;
    *(uint64_t*)0x7fff001fee00 = v14003;

    // 0x180858f1e: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t1055;
    *(uint8_t*)0x7fff001fee46 = t1056;
    *(uint8_t*)0x7fff001fee45 = t1057;
    *(uint8_t*)0x7fff001fee44 = t1058;
    *(uint8_t*)0x7fff001fee43 = t1059;
    *(uint8_t*)0x7fff001fee42 = t1060;
    *(uint8_t*)0x7fff001fee41 = t1061;
    *(uint64_t*)0x7fff001fee40 = v14003;

    // 0x180858f21: mov qword ptr [rax + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t1062;
    *(uint8_t*)0x7fff001fee7e = t1063;
    *(uint8_t*)0x7fff001fee7d = t1064;
    *(uint8_t*)0x7fff001fee7c = t1065;
    *(uint8_t*)0x7fff001fee7b = t1066;
    *(uint8_t*)0x7fff001fee7a = t1067;
    *(uint8_t*)0x7fff001fee79 = t1068;
    *(uint64_t*)0x7fff001fee78 = v12720;

    // 0x180858f29: mov qword ptr [rax + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t1069;
    *(uint8_t*)0x7fff001feebe = t1070;
    *(uint8_t*)0x7fff001feebd = t1071;
    *(uint8_t*)0x7fff001feebc = t1072;
    *(uint8_t*)0x7fff001feebb = t1073;
    *(uint8_t*)0x7fff001feeba = t1074;
    *(uint8_t*)0x7fff001feeb9 = t1075;
    *(uint64_t*)0x7fff001feeb8 = v14040;

    // 0x180858f2d: mov qword ptr [rax + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t1076;
    *(uint8_t*)0x7fff001feec6 = t1077;
    *(uint8_t*)0x7fff001feec5 = t1078;
    *(uint8_t*)0x7fff001feec4 = t1079;
    *(uint8_t*)0x7fff001feec3 = t1080;
    *(uint8_t*)0x7fff001feec2 = t1081;
    *(uint8_t*)0x7fff001feec1 = t1082;
    *(uint64_t*)0x7fff001feec0 = v13740;

    // 0x180858f34: mov qword ptr [rax + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t1083;
    *(uint8_t*)0x7fff001fef0e = t1084;
    *(uint8_t*)0x7fff001fef0d = t1085;
    *(uint8_t*)0x7fff001fef0c = t1086;
    *(uint8_t*)0x7fff001fef0b = t1087;
    *(uint8_t*)0x7fff001fef0a = t1088;
    *(uint8_t*)0x7fff001fef09 = t1089;
    *(uint64_t*)0x7fff001fef08 = v13765;

    // 0x180858f3f: mov qword ptr [rax + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t1090;
    *(uint8_t*)0x7fff001fef66 = t1091;
    *(uint8_t*)0x7fff001fef65 = t1092;
    *(uint8_t*)0x7fff001fef64 = t1093;
    *(uint8_t*)0x7fff001fef63 = t1094;
    *(uint8_t*)0x7fff001fef62 = t1095;
    *(uint8_t*)0x7fff001fef61 = t1096;
    *(uint64_t*)0x7fff001fef60 = v13816;

    // 0x180858f4b: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1fffc0;

    // 0x180858fd2: mov qword ptr [r10 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14292;

    // 0x180859188: mov qword ptr [r12 + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t1097;
    *(uint8_t*)0x7fff001fefbe = t1098;
    *(uint8_t*)0x7fff001fefbd = t1099;
    *(uint8_t*)0x7fff001fefbc = t1100;
    *(uint8_t*)0x7fff001fefbb = t1101;
    *(uint8_t*)0x7fff001fefba = t1102;
    *(uint8_t*)0x7fff001fefb9 = t1103;
    *(uint64_t*)0x7fff001fefb8 = v14736;

    // 0x1808591cc: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1104;
    *(uint8_t*)0x7fff001fefde = t1105;
    *(uint8_t*)0x7fff001fefdd = t1106;
    *(uint8_t*)0x7fff001fefdc = t1107;
    *(uint8_t*)0x7fff001fefdb = t1108;
    *(uint8_t*)0x7fff001fefda = t1109;
    *(uint8_t*)0x7fff001fefd9 = t1110;
    *(uint64_t*)0x7fff001fefd8 = v14817;

    // 0x1803d7dac: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x1803d7db1;

    // 0x1803d7db9: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x1803d7dbe;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t1111;
    *(uint8_t*)0x7fff001feff6 = t1112;
    *(uint8_t*)0x7fff001feff5 = t1113;
    *(uint8_t*)0x7fff001feff4 = t1114;
    *(uint8_t*)0x7fff001feff3 = t1115;
    *(uint8_t*)0x7fff001feff2 = t1116;
    *(uint8_t*)0x7fff001feff1 = t1117;
    *(uint64_t*)0x7fff001feff0 = v15008;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t1118;
    *(uint8_t*)0x7fff001fefee = t1119;
    *(uint8_t*)0x7fff001fefed = t1120;
    *(uint8_t*)0x7fff001fefec = t1121;
    *(uint8_t*)0x7fff001fefeb = t1122;
    *(uint8_t*)0x7fff001fefea = t1123;
    *(uint8_t*)0x7fff001fefe9 = t1124;
    *(uint64_t*)0x7fff001fefe8 = v15012;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t1125;
    *(uint8_t*)0x7fff001fefe6 = t1126;
    *(uint8_t*)0x7fff001fefe5 = t1127;
    *(uint8_t*)0x7fff001fefe4 = t1128;
    *(uint8_t*)0x7fff001fefe3 = t1129;
    *(uint8_t*)0x7fff001fefe2 = t1130;
    *(uint8_t*)0x7fff001fefe1 = t1131;
    *(uint64_t*)0x7fff001fefe0 = v15032;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v15022;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1132;
    *(uint8_t*)0x7fff001fefd6 = t1133;
    *(uint8_t*)0x7fff001fefd5 = t1134;
    *(uint8_t*)0x7fff001fefd4 = t1135;
    *(uint8_t*)0x7fff001fefd3 = t1136;
    *(uint8_t*)0x7fff001fefd2 = t1137;
    *(uint8_t*)0x7fff001fefd1 = t1138;
    *(uint64_t*)0x7fff001fefd0 = v15028;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t1139;
    *(uint8_t*)0x7fff001fefce = t1140;
    *(uint8_t*)0x7fff001fefcd = t1141;
    *(uint8_t*)0x7fff001fefcc = t1142;
    *(uint8_t*)0x7fff001fefcb = t1143;
    *(uint8_t*)0x7fff001fefca = t1144;
    *(uint8_t*)0x7fff001fefc9 = t1145;
    *(uint64_t*)0x7fff001fefc8 = v14986;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1146;
    *(uint8_t*)0x7fff001fefc6 = t1147;
    *(uint8_t*)0x7fff001fefc5 = t1148;
    *(uint8_t*)0x7fff001fefc4 = t1149;
    *(uint8_t*)0x7fff001fefc3 = t1150;
    *(uint8_t*)0x7fff001fefc2 = t1151;
    *(uint8_t*)0x7fff001fefc1 = t1152;
    *(uint64_t*)0x7fff001fefc0 = v15042;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t1153;
    *(uint8_t*)0x7fff001fefbe = t1154;
    *(uint8_t*)0x7fff001fefbd = t1155;
    *(uint8_t*)0x7fff001fefbc = t1156;
    *(uint8_t*)0x7fff001fefbb = t1157;
    *(uint8_t*)0x7fff001fefba = t1158;
    *(uint8_t*)0x7fff001fefb9 = t1159;
    *(uint64_t*)0x7fff001fefb8 = v15020;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t1160;
    *(uint8_t*)0x7fff001fef42 = t1161;
    *(uint8_t*)0x7fff001fef41 = t1162;
    *(uint32_t*)0x7fff001fef40 = t1163;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t1160;
    *(uint8_t*)0x7fff001fef7e = t1161;
    *(uint8_t*)0x7fff001fef7d = t1162;
    *(uint8_t*)0x7fff001fef7c = t1164;
    *(uint32_t*)0x7fff001fef7c = t1163;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa885160234276fcb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0xa885160234276fcd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0xa885160234276fcf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0xa885160234276fd1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0xa885160234276fd3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0xa885160234276fd5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0xa885160234276fd7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0xa885160234276fd9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0xa885160234276fdb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0xa885160234276fdd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;

    // 0xa885160234276fdf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1175;
    *(uint8_t*)0x0 = t1175;

    // 0xa885160234276fe1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1176;
    *(uint8_t*)0x0 = t1176;

    // 0xa885160234276fe3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1177;
    *(uint8_t*)0x0 = t1177;

    // 0xa885160234276fe5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1178;
    *(uint8_t*)0x0 = t1178;

    // 0xa885160234276fe7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1179;
    *(uint8_t*)0x0 = t1179;

    // 0xa885160234276fe9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1180;
    *(uint8_t*)0x0 = t1180;

    // 0xa885160234276feb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1181;
    *(uint8_t*)0x0 = t1181;

    // 0xa885160234276fed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1182;
    *(uint8_t*)0x0 = t1182;

    // 0xa885160234276fef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1183;
    *(uint8_t*)0x0 = t1183;

    // 0xa885160234276ff1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1184;
    *(uint8_t*)0x0 = t1184;

    // 0xa885160234276ff3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1185;
    *(uint8_t*)0x0 = t1185;

    // 0xa885160234276ff5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1186;
    *(uint8_t*)0x0 = t1186;

    // 0xa885160234276ff7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1187;
    *(uint8_t*)0x0 = t1187;

    // 0xa885160234276ff9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1188;
    *(uint8_t*)0x0 = t1188;

    // 0xa885160234276ffb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1189;
    *(uint8_t*)0x0 = t1189;

    // 0xa885160234276ffd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1190;
    *(uint8_t*)0x0 = t1190;

    // 0xa885160234276fff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1191;
    *(uint8_t*)0x0 = t1191;

    // 0xa885160234277001: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1192;
    *(uint8_t*)0x0 = t1192;

    // 0xa885160234277003: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1193;
    *(uint8_t*)0x0 = t1193;

    // 0xa885160234277005: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1194;
    *(uint8_t*)0x0 = t1194;

    // 0xa885160234277007: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1195;
    *(uint8_t*)0x0 = t1195;

    // 0xa885160234277009: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1196;
    *(uint8_t*)0x0 = t1196;

    // 0xa88516023427700b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1197;
    *(uint8_t*)0x0 = t1197;

    // 0xa88516023427700d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1198;
    *(uint8_t*)0x0 = t1198;

    // 0xa88516023427700f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1199;
    *(uint8_t*)0x0 = t1199;

    // 0xa885160234277011: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1200;
    *(uint8_t*)0x0 = t1200;

    // 0xa885160234277013: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1201;
    *(uint8_t*)0x0 = t1201;

    // 0xa885160234277015: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1202;
    *(uint8_t*)0x0 = t1202;

    // 0xa885160234277017: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1203;
    *(uint8_t*)0x0 = t1203;

    // 0xa885160234277019: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1204;
    *(uint8_t*)0x0 = t1204;

    // 0xa88516023427701b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1205;
    *(uint8_t*)0x0 = t1205;
```
