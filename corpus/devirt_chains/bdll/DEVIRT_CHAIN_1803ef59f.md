# Devirtualized pseudocode — chain bdll_1803ef59f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ef59f` |
| seed | `0x1d5752f887d40cc2` |
| insns_emulated | `4000` |
| expected_insns | `2033` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f8be883c50cbfae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1929 |
| raw mem_writes | 5718 |
| stmts after lifting | 4005 |
| constant-only writes before fold | 1766 |
| constant-only writes after fold  | 1766 |
| byte-stores coalesced | 211 |
| stmts killed by DCE | 1198 |
| CSE duplicate RHS avoided | 108 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x54
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x3f8be883c50cbfb0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2050), 0x0)
    t2 = zext<?>(v3179)
    t3 = concat(extract<63:8>(v3180), 0x0)
    t4 = (v3859 & v3855)
    t5 = (0x998 + v3857)
    t6 = (v3868 & v3855)
    t7 = (v3857 >> 0x27)
    t8 = zext<?>(v3892)
    t9 = (v3893 << 0x27)
   t10 = (v3901 | v3870)
   t11 = (v4168 - v4170)
   t12 = (v4401 ^ v4397)
   t13 = (v4403 * v4397)
   t14 = (v4414 >> 0x3c)
   t15 = (v4423 >> 0x20)
   t16 = (v4425 >> (zext<64>(extract<7:0>(v4416)) & 0x3f))
   t17 = (v4432 ^ v4410)
   t18 = (v4474 * v4397)
   t19 = (v4487 ^ v4485)
   t20 = (v4491 * v4485)
   t21 = (v4502 >> 0x3c)
   t22 = (v4511 >> 0x20)
   t23 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t24 = (v4520 ^ v4498)
   t25 = (v4527 * v4485)
   t26 = (v4481 ^ v4534)
   t27 = (v4399 ^ v4545)
   t28 = (v4547 * v4545)
   t29 = (v4558 >> 0x3c)
   t30 = (v4567 >> 0x20)
   t31 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
   t32 = (v4583 ^ v4538)
   t33 = (v4576 ^ v4554)
   t34 = (v4605 * v4545)
   t35 = (v4612 ^ v4534)
   t36 = (v4625 ^ v4623)
   t37 = (v4629 * v4623)
   t38 = (v4640 >> 0x3c)
   t39 = (v4649 >> 0x20)
   t40 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t41 = (v4665 ^ v4616)
   t42 = (v4658 ^ v4636)
   t43 = (v4687 * v4623)
   t44 = (v4694 ^ v4534)
   t45 = (v4705 ^ v4698)
   t46 = (v4769 | v4592)
   t47 = (v4771 | v4714)
   t48 = concat(0x0, ((v4783 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4789)
   t50 = (v4812 ^ v4810)
   t51 = (v4814 * v4810)
   t52 = (v4825 >> 0x3c)
   t53 = (v4834 >> 0x20)
   t54 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
   t55 = (v4843 ^ v4821)
   t56 = (v4850 * v4810)
   t57 = (v4857 ^ v4534)
   t58 = (v4861 - v4868)
   t59 = (v4884 + v4876)
   t60 = (v4886 * v4797)
   t61 = (v4894 + v4868)
   t62 = (v4910 ^ v4906)
   t63 = (v4912 * v4906)
   t64 = (v4923 >> 0x3c)
   t65 = (v4932 >> 0x20)
   t66 = (v4934 >> (zext<64>(extract<7:0>(v4925)) & 0x3f))
   t67 = (v4950 ^ v4948)
   t68 = (v4954 * v4948)
   t69 = (v4965 >> 0x3c)
   t70 = (v4974 >> 0x20)
   t71 = (v4976 >> (zext<64>(extract<7:0>(v4967)) & 0x3f))
   t72 = (v4941 ^ v4919)
   t73 = (v4990 * v4906)
   t74 = (v4983 ^ v4961)
   t75 = (v5001 * v4948)
   t76 = (v4997 ^ v5008)
   t77 = (v5019 ^ v5012)
   t78 = (v5030 ^ v5028)
   t79 = (v5032 * v5028)
   t80 = (v5043 >> 0x3c)
   t81 = (v5052 >> 0x20)
   t82 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
   t83 = (v5061 ^ v5039)
   t84 = (v5068 * v5028)
   t85 = (v5075 ^ v5008)
   t86 = (v5086 ^ v5079)
   t87 = (v5106 - v4898)
   t88 = (v5088 | v5021)
   t89 = concat(0x0, ((v5138 == 1) ? 0x1 : 0x0))
   t90 = (v5144 ^ v5142)
   t91 = (v5146 * v5142)
   t92 = (v5157 >> 0x3c)
   t93 = (v5166 >> 0x20)
   t94 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
   t95 = (v5175 ^ v5153)
   t96 = (v5182 * v5142)
   t97 = (v5189 ^ v5008)
   t98 = concat(0x0, ((v5222 == 1) ? 0x1 : 0x0))
   t99 = (v5230 ^ v5228)
  t100 = (v5232 * v5228)
  t101 = (v5243 >> 0x3c)
  t102 = (v5252 >> 0x20)
  t103 = (v5254 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
  t104 = (v5261 ^ v5239)
  t105 = (v5288 * v5228)
  t106 = (v5295 ^ v5008)
  t107 = (v5299 - v4898)
  t108 = (v5326 ^ v5322)
  t109 = (v5328 * v5322)
  t110 = (v5339 >> 0x3c)
  t111 = (v5348 >> 0x20)
  t112 = (v5350 >> (zext<64>(extract<7:0>(v5341)) & 0x3f))
  t113 = (v5364 + v5314)
  t114 = (v5357 ^ v5335)
  t115 = (v5374 * v5322)
  t116 = (v5387 ^ v5385)
  t117 = (v5389 * v5385)
  t118 = (v5400 >> 0x3c)
  t119 = (v5409 >> 0x20)
  t120 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
  t121 = (v5418 ^ v5396)
  t122 = (v5425 * v5385)
  t123 = (v5432 ^ v5381)
  t124 = (v5443 ^ v5436)
  t125 = (v5454 ^ v5452)
  t126 = (v5456 * v5452)
  t127 = (v5467 >> 0x3c)
  t128 = (v5476 >> 0x20)
  t129 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
  t130 = (v5485 ^ v5463)
  t131 = (v5492 * v5452)
  t132 = (v5499 ^ v5381)
  t133 = (v5512 ^ v5510)
  t134 = (v5514 * v5510)
  t135 = (v5525 >> 0x3c)
  t136 = (v5534 >> 0x20)
  t137 = (v5536 >> (zext<64>(extract<7:0>(v5527)) & 0x3f))
  t138 = (v5550 ^ v5503)
  t139 = (v5552 | v5445)
  t140 = (v5543 ^ v5521)
  t141 = (v5566 * v5510)
  t142 = (v5573 ^ v5381)
  t143 = (v5584 ^ v5577)
  t144 = (v5618 - v5610)
  t145 = (v5586 | v5559)
  t146 = concat(0x0, ((v5657 == 1) ? 0x1 : 0x0))
  t147 = (v5663 ^ v5661)
  t148 = (v5665 * v5661)
  t149 = (v5676 >> 0x3c)
  t150 = (v5685 >> 0x20)
  t151 = (v5687 >> (zext<64>(extract<7:0>(v5678)) & 0x3f))
  t152 = (v5694 ^ v5672)
  t153 = (v5725 * v5661)
  t154 = (v5732 ^ v5381)
  t155 = (v5754 - v4898)
  t156 = (v5788 + v5780)
  t157 = (v5610 + v2805)
  t158 = (v5850 - v5843)
  t159 = (v5860 + v5852)
  t160 = (v5870 | v4585)
  t161 = (v5926 | v4790)
  t162 = (v5887 * v5953)
  t163 = concat(extract<63:8>(v5975), 0x0)
  t164 = (v5872 | v4667)
  t165 = concat(extract<63:8>(v5672), ((v6008 == 0) ? 0x1 : 0x0))
  t166 = concat(extract<63:8>(v5672), (((v6008 == 0) ? 0x1 : 0x0) & 0xa2))
  t167 = zext<?>(v6027)
  t168 = (v6037 * v5862)
  t169 = (v6069 * v6071)
  t170 = (v6119 & v6117)
  t171 = (v6121 + v6121)
  t172 = (v6071 + v6117)
  t173 = (v6136 - v6128)
  t174 = (v6138 & v6148)
  t175 = (v6140 & v6148)
  t176 = (v6044 + v6050)
  t177 = (v6174 * v6172)
  t178 = (v6203 - v6188)
  t179 = (v6211 * v6194)
  t180 = (v6223 >> 0x27)
  t181 = (v6232 >> 0x26)
  t182 = zext<?>(v6241)
  t183 = concat(0x0, (((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v6266)
  t185 = (0xffffffffffffda33 + (v6282 + v5831))
  t186 = zext<?>(v6323)
  t187 = zext<?>(v6343)
  t188 = zext<?>(v6352)
  t189 = (v6353 << 0x27)
  t190 = (v6361 | v6157)
  t191 = (v6368 * v6172)
  t192 = (v6381 - v6188)
  t193 = (v6397 - v6188)
  t194 = (v6389 - v6219)
  t195 = (v6405 - v6219)
  t196 = (v6413 + v6219)
  t197 = (v6517 * v6513)
  t198 = (v6505 + v6523)
  t199 = (v6523 * v6513)
  t200 = (v6531 * v6515)
  t201 = (v6533 + v6505)
  t202 = (v6519 + v6505)
  t203 = (v6527 + v6505)
  t204 = (v6505 + v6515)
  t205 = (v6575 - v6611)
  t206 = (v6583 - v6611)
  t207 = (v6599 - v6611)
  t208 = (v6601 + v6611)
  t209 = (v6615 * v6194)
  t210 = (v6623 - v6658)
  t211 = (v6670 - v6658)
  t212 = (v6639 + v6658)
  t213 = (v6708 + v6700)
  t214 = (v6747 - v6745)
  t215 = (v6765 - v6745)
  t216 = (v6816 * v6818)
  t217 = (v6830 * v6826)
  t218 = (v6832 + v6820)
  t219 = (v6844 * v6826)
  t220 = (v6852 * v6818)
  t221 = (v6818 * v6850)
  t222 = (v6854 + v6846)
  t223 = (v6858 + v6846)
  t224 = zext<?>(v6878)
  t225 = (v6881 * v6879)
  t226 = (v6879 + v6870)
  t227 = (v6883 + v6870)
  t228 = (v6862 * v6194)
  t229 = (v6836 + v6903)
  t230 = (v6887 - v6903)
  t231 = (v6895 - v6903)
  t232 = (v6980 * v6976)
  t233 = (v6986 + v6982)
  t234 = (v6988 * v5953)
  t235 = (v7000 * v6978)
  t236 = (v6996 + v7002)
  t237 = (v7025 - v7027)
  t238 = (v7062 - v7060)
  t239 = (v7060 ^ v6978)
  t240 = (v7102 * v6978)
  t241 = (v7113 * v7095)
  t242 = (v7115 + v6982)
  t243 = (v6982 - v7127)
  t244 = (v7095 + v7131)
  t245 = (v7139 * v4790)
  t246 = (v7127 + v7147)
  t247 = (v7002 + v7151)
  t248 = (v7109 - v7151)
  t249 = (v7131 - v7147)
  t250 = (v7214 + v7195)
  t251 = (v7250 + v7242)
  t252 = (v7287 * v7285)
  t253 = (v7293 + v7289)
  t254 = (v7530 * v7532)
  t255 = (v7538 * v7532)
  t256 = (v7289 - v7303)
  t257 = (v7557 + v7549)
  t258 = (v7559 * v7567)
  t259 = (v7303 + v7569)
  t260 = (v7534 + v7573)
  t261 = (v7545 - v7573)
  t262 = (v7612 + v7549)
  t263 = (v7620 - v7569)
  t264 = (v7644 + v7636)
  t265 = (v7656 + v7549)
  t266 = (v7660 - v7569)
  t267 = (v7712 + v7704)
  t268 = (v7802 + v5736)
  t269 = (v7867 * v7567)
  t270 = (v7857 - v7875)
  t271 = (v7887 + v7879)
  t272 = (v7909 + v7901)
  t273 = (v7923 + v7931)
  t274 = (v7953 + v7875)
  t275 = (v7993 + v7985)
  t276 = (v7995 + v6284)
  t277 = (v9101 & v9097)
  t278 = (0x998 + v9099)
  t279 = (v9110 & v9097)
  t280 = (v9099 >> 0x27)
  t281 = zext<?>(v9134)
  t282 = (v9135 << 0x27)
  t283 = (v9143 | v9112)
  t284 = (v9410 - v9412)
  t285 = (v9643 ^ v9639)
  t286 = (v9645 * v9639)
  t287 = (v9656 >> 0x3c)
  t288 = (v9665 >> 0x20)
  t289 = (v9667 >> (zext<64>(extract<7:0>(v9658)) & 0x3f))
  t290 = (v9674 ^ v9652)
  t291 = (v9716 * v9639)
  t292 = (v9729 ^ v9727)
  t293 = (v9733 * v9727)
  t294 = (v9744 >> 0x3c)
  t295 = (v9753 >> 0x20)
  t296 = (v9755 >> (zext<64>(extract<7:0>(v9746)) & 0x3f))
  t297 = (v9762 ^ v9740)
  t298 = (v9769 * v9727)
  t299 = (v9723 ^ v9776)
  t300 = (v9641 ^ v9787)
  t301 = (v9789 * v9787)
  t302 = (v9800 >> 0x3c)
  t303 = (v9809 >> 0x20)
  t304 = (v9811 >> (zext<64>(extract<7:0>(v9802)) & 0x3f))
  t305 = (v9825 ^ v9780)
  t306 = (v9818 ^ v9796)
  t307 = (v9847 * v9787)
  t308 = (v9854 ^ v9776)
  t309 = (v9867 ^ v9865)
  t310 = (v9871 * v9865)
  t311 = (v9882 >> 0x3c)
  t312 = (v9891 >> 0x20)
  t313 = (v9893 >> (zext<64>(extract<7:0>(v9884)) & 0x3f))
  t314 = (v9907 ^ v9858)
  t315 = (v9900 ^ v9878)
  t316 = (v9929 * v9865)
  t317 = (v9936 ^ v9776)
  t318 = (v9947 ^ v9940)
  t319 = (v10011 | v9834)
  t320 = (v10013 | v9956)
  t321 = concat(0x0, ((v10025 == 1) ? 0x1 : 0x0))
  t322 = (v10053 ^ v10051)
  t323 = (v10055 * v10051)
  t324 = (v10066 >> 0x3c)
  t325 = (v10075 >> 0x20)
  t326 = (v10077 >> (zext<64>(extract<7:0>(v10068)) & 0x3f))
  t327 = (v10084 ^ v10062)
  t328 = (v10091 * v10051)
  t329 = (v10098 ^ v9776)
  t330 = (v10125 + v10117)
  t331 = (v10151 ^ v10147)
  t332 = (v10153 * v10147)
  t333 = (v10164 >> 0x3c)
  t334 = (v10173 >> 0x20)
  t335 = (v10175 >> (zext<64>(extract<7:0>(v10166)) & 0x3f))
  t336 = (v10191 ^ v10189)
  t337 = (v10195 * v10189)
  t338 = (v10206 >> 0x3c)
  t339 = (v10215 >> 0x20)
  t340 = (v10217 >> (zext<64>(extract<7:0>(v10208)) & 0x3f))
  t341 = (v10182 ^ v10160)
  t342 = (v10231 * v10147)
  t343 = (v10224 ^ v10202)
  t344 = (v10242 * v10189)
  t345 = (v10238 ^ v10249)
  t346 = (v10260 ^ v10253)
  t347 = (v10271 ^ v10269)
  t348 = (v10273 * v10269)
  t349 = (v10284 >> 0x3c)
  t350 = (v10293 >> 0x20)
  t351 = (v10295 >> (zext<64>(extract<7:0>(v10286)) & 0x3f))
  t352 = (v10302 ^ v10280)
  t353 = (v10309 * v10269)
  t354 = (v10316 ^ v10249)
  t355 = (v10327 ^ v10320)
  t356 = (v10329 | v10262)
  t357 = concat(0x0, ((v10379 == 1) ? 0x1 : 0x0))
  t358 = (v10385 ^ v10383)
  t359 = (v10387 * v10383)
  t360 = (v10398 >> 0x3c)
  t361 = (v10407 >> 0x20)
  t362 = (v10409 >> (zext<64>(extract<7:0>(v10400)) & 0x3f))
  t363 = (v10416 ^ v10394)
  t364 = (v10423 * v10383)
  t365 = (v10430 ^ v10249)
  t366 = concat(0x0, ((v10463 == 1) ? 0x1 : 0x0))
  t367 = (v10471 ^ v10469)
  t368 = (v10473 * v10469)
  t369 = (v10484 >> 0x3c)
  t370 = (v10493 >> 0x20)
  t371 = (v10495 >> (zext<64>(extract<7:0>(v10486)) & 0x3f))
  t372 = (v10502 ^ v10480)
  t373 = (v10529 * v10469)
  t374 = (v10536 ^ v10249)
  t375 = (v10567 ^ v10563)
  t376 = (v10569 * v10563)
  t377 = (v10580 >> 0x3c)
  t378 = (v10589 >> 0x20)
  t379 = (v10591 >> (zext<64>(extract<7:0>(v10582)) & 0x3f))
  t380 = (v10605 + v10555)
  t381 = (v10598 ^ v10576)
  t382 = (v10615 * v10563)
  t383 = (v10628 ^ v10626)
  t384 = (v10630 * v10626)
  t385 = (v10641 >> 0x3c)
  t386 = (v10650 >> 0x20)
  t387 = (v10652 >> (zext<64>(extract<7:0>(v10643)) & 0x3f))
  t388 = (v10659 ^ v10637)
  t389 = (v10666 * v10626)
  t390 = (v10673 ^ v10622)
  t391 = (v10684 ^ v10677)
  t392 = (v10695 ^ v10693)
  t393 = (v10697 * v10693)
  t394 = (v10708 >> 0x3c)
  t395 = (v10717 >> 0x20)
  t396 = (v10719 >> (zext<64>(extract<7:0>(v10710)) & 0x3f))
  t397 = (v10726 ^ v10704)
  t398 = (v10733 * v10693)
  t399 = (v10740 ^ v10622)
  t400 = (v10753 ^ v10751)
  t401 = (v10755 * v10751)
  t402 = (v10766 >> 0x3c)
  t403 = (v10775 >> 0x20)
  t404 = (v10777 >> (zext<64>(extract<7:0>(v10768)) & 0x3f))
  t405 = (v10791 ^ v10744)
  t406 = (v10793 | v10686)
  t407 = (v10784 ^ v10762)
  t408 = (v10807 * v10751)
  t409 = (v10814 ^ v10622)
  t410 = (v10825 ^ v10818)
  t411 = (v10827 | v10800)
  t412 = concat(0x0, ((v10898 == 1) ? 0x1 : 0x0))
  t413 = (v10904 ^ v10902)
  t414 = (v10906 * v10902)
  t415 = (v10917 >> 0x3c)
  t416 = (v10926 >> 0x20)
  t417 = (v10928 >> (zext<64>(extract<7:0>(v10919)) & 0x3f))
  t418 = (v10935 ^ v10913)
  t419 = (v10966 * v10902)
  t420 = (v10973 ^ v10622)
  t421 = (v11029 + v11021)
  t422 = (v11091 - v11084)
  t423 = (v11101 + v11093)
  t424 = (v11111 | v9827)
  t425 = (v11113 | v9909)
  t426 = concat(extract<63:8>(v10913), ((v11249 == 0) ? 0x1 : 0x0))
  t427 = concat(extract<63:8>(v10913), (((v11249 == 0) ? 0x1 : 0x0) | 0x1))
  t428 = concat(extract<63:8>(v10913), ((((v11249 == 0) ? 0x1 : 0x0) | 0x1) & 0x73))
  t429 = zext<?>(v11268)
  t430 = (v11278 * v11103)
  t431 = (v11310 * v11312)
  t432 = (v11360 & v11358)
  t433 = (v11362 + v11362)
  t434 = (v11312 + v11358)
  t435 = (v11377 - v11369)
  t436 = (v11379 & v11389)
  t437 = (v11381 & v11389)
  t438 = (v11285 + v11291)
  t439 = (v11415 * v11413)
  t440 = (v11464 >> 0x27)
  t441 = (v11473 >> 0x26)
  t442 = zext<?>(v11482)
  t443 = concat(0x0, (((~(v11499) & ~(v11503)) == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v11507)
  t445 = (0xffffffffffffda33 + (v11523 + v11072))
  t446 = zext<?>(v11564)
  t447 = zext<?>(v11584)
  t448 = zext<?>(v11593)
  t449 = (v11594 << 0x27)
  t450 = (v11602 | v11398)
  t451 = (v11609 * v11413)
  t452 = (v11758 * v11754)
  t453 = (v11764 * v11754)
  t454 = (v11772 * v11756)
  t455 = (v11988 - v11986)
  t456 = (v12006 - v11986)
  t457 = (v12057 * v12059)
  t458 = (v12093 * v12059)
  t459 = (v12059 * v12091)
  t460 = zext<?>(v12119)
  t461 = (v12122 * v12120)
  t462 = (v12120 + v12111)
  t463 = (v12124 + v12111)
  t464 = (v12221 * v12217)
  t465 = (v12227 + v12223)
  t466 = (v12241 * v12219)
  t467 = (v12266 - v12268)
  t468 = (v12303 - v12301)
  t469 = (v12301 ^ v12219)
  t470 = (v12343 * v12219)
  t471 = (v12354 * v12336)
  t472 = (v12356 + v12223)
  t473 = (v12336 + v12372)
  t474 = (v12455 + v12436)
  t475 = (v12491 + v12483)
  t476 = (v12528 * v12526)
  t477 = (v12534 + v12530)
  t478 = (v12771 * v12773)
  t479 = (v12779 * v12773)
  t480 = (v12798 + v12790)
  t481 = (v12853 + v12790)
  t482 = (v12885 + v12877)
  t483 = (v12897 + v12790)
  t484 = (v12953 + v12945)
  t485 = (v12990 + v12988)
  t486 = (v13000 - v12992)
  t487 = (v13014 + v12992)
  t488 = (v13043 + v10977)
  t489 = (v13053 + v12988)
  t490 = (v13236 + v11525)
  t491 = (v13430 * v13428)
  t492 = (v13436 >> 0x20)
  t493 = (v13445 >> 0x3c)
  t494 = (v13454 >> (zext<64>(extract<7:0>(v13447)) & 0x3f))
  t495 = (v13456 ^ v13432)
  t496 = (v13502 * v13428)
  t497 = (v13509 ^ v13308)
  t498 = (v13438 >> (zext<64>(extract<7:0>(v13447)) & 0x3f))
  t499 = (v13520 ^ v13432)
  t500 = (v13527 * v13428)
  t501 = (v13534 ^ v13308)
  t502 = (v13545 * v13538)
  t503 = (v13551 ^ v13308)
  t504 = (v13553 ^ v13547)
  t505 = (v13567 * v13513)
  t506 = (v13573 - v13569)
  t507 = extract<63:56>(v2059)
  t508 = extract<55:48>(v2059)
  t509 = extract<47:40>(v2059)
  t510 = extract<39:32>(v2059)
  t511 = extract<31:24>(v2059)
  t512 = extract<23:16>(v2059)
  t513 = extract<15:8>(v2059)
  t514 = extract<63:56>(v2050)
  t515 = extract<55:48>(v2050)
  t516 = extract<47:40>(v2050)
  t517 = extract<39:32>(v2050)
  t518 = extract<31:24>(v2050)
  t519 = extract<23:16>(v2050)
  t520 = extract<15:8>(v2050)
  t521 = extract<63:56>(v2056)
  t522 = extract<55:48>(v2056)
  t523 = extract<47:40>(v2056)
  t524 = extract<39:32>(v2056)
  t525 = extract<31:24>(v2056)
  t526 = extract<23:16>(v2056)
  t527 = extract<15:8>(v2056)
  t528 = extract<63:56>(v2048)
  t529 = extract<55:48>(v2048)
  t530 = extract<47:40>(v2048)
  t531 = extract<39:32>(v2048)
  t532 = extract<31:24>(v2048)
  t533 = extract<23:16>(v2048)
  t534 = extract<15:8>(v2048)
  t535 = extract<63:56>(v2049)
  t536 = extract<55:48>(v2049)
  t537 = extract<47:40>(v2049)
  t538 = extract<39:32>(v2049)
  t539 = extract<31:24>(v2049)
  t540 = extract<23:16>(v2049)
  t541 = extract<15:8>(v2049)
  t542 = extract<63:56>(v2055)
  t543 = extract<55:48>(v2055)
  t544 = extract<47:40>(v2055)
  t545 = extract<39:32>(v2055)
  t546 = extract<31:24>(v2055)
  t547 = extract<23:16>(v2055)
  t548 = extract<15:8>(v2055)
  t549 = extract<63:56>(v2054)
  t550 = extract<55:48>(v2054)
  t551 = extract<47:40>(v2054)
  t552 = extract<39:32>(v2054)
  t553 = extract<31:24>(v2054)
  t554 = extract<23:16>(v2054)
  t555 = extract<15:8>(v2054)
  t556 = extract<63:56>(v2051)
  t557 = extract<55:48>(v2051)
  t558 = extract<47:40>(v2051)
  t559 = extract<39:32>(v2051)
  t560 = extract<31:24>(v2051)
  t561 = extract<23:16>(v2051)
  t562 = extract<15:8>(v2051)
  t563 = extract<63:56>(v2247)
  t564 = extract<55:48>(v2247)
  t565 = extract<47:40>(v2247)
  t566 = extract<39:32>(v2247)
  t567 = extract<31:24>(v2247)
  t568 = extract<23:16>(v2247)
  t569 = extract<15:8>(v2247)
  t570 = extract<63:56>(v2058)
  t571 = extract<55:48>(v2058)
  t572 = extract<47:40>(v2058)
  t573 = extract<39:32>(v2058)
  t574 = extract<31:24>(v2058)
  t575 = extract<23:16>(v2058)
  t576 = extract<15:8>(v2058)
  t577 = extract<63:56>(v2053)
  t578 = extract<55:48>(v2053)
  t579 = extract<47:40>(v2053)
  t580 = extract<39:32>(v2053)
  t581 = extract<31:24>(v2053)
  t582 = extract<23:16>(v2053)
  t583 = extract<15:8>(v2053)
  t584 = extract<63:56>(v2057)
  t585 = extract<55:48>(v2057)
  t586 = extract<47:40>(v2057)
  t587 = extract<39:32>(v2057)
  t588 = extract<31:24>(v2057)
  t589 = extract<23:16>(v2057)
  t590 = extract<15:8>(v2057)
  t591 = extract<63:56>(v2818)
  t592 = extract<55:48>(v2818)
  t593 = extract<47:40>(v2818)
  t594 = extract<39:32>(v2818)
  t595 = extract<31:24>(v2818)
  t596 = extract<23:16>(v2818)
  t597 = extract<15:8>(v2818)
  t598 = extract<63:56>(v2831)
  t599 = extract<55:48>(v2831)
  t600 = extract<47:40>(v2831)
  t601 = extract<39:32>(v2831)
  t602 = extract<31:24>(v2831)
  t603 = extract<23:16>(v2831)
  t604 = extract<15:8>(v2831)
  t605 = extract<63:56>(v2972)
  t606 = extract<55:48>(v2972)
  t607 = extract<47:40>(v2972)
  t608 = extract<39:32>(v2972)
  t609 = extract<31:24>(v2972)
  t610 = extract<23:16>(v2972)
  t611 = extract<15:8>(v2972)
  t612 = extract<63:56>(v2985)
  t613 = extract<55:48>(v2985)
  t614 = extract<47:40>(v2985)
  t615 = extract<39:32>(v2985)
  t616 = extract<31:24>(v2985)
  t617 = extract<23:16>(v2985)
  t618 = extract<15:8>(v2985)
  t619 = extract<63:56>(v2998)
  t620 = extract<55:48>(v2998)
  t621 = extract<47:40>(v2998)
  t622 = extract<39:32>(v2998)
  t623 = extract<31:24>(v2998)
  t624 = extract<23:16>(v2998)
  t625 = extract<15:8>(v2998)
  t626 = extract<63:56>(v3011)
  t627 = extract<55:48>(v3011)
  t628 = extract<47:40>(v3011)
  t629 = extract<39:32>(v3011)
  t630 = extract<31:24>(v3011)
  t631 = extract<23:16>(v3011)
  t632 = extract<15:8>(v3011)
  t633 = extract<63:56>(v3024)
  t634 = extract<55:48>(v3024)
  t635 = extract<47:40>(v3024)
  t636 = extract<39:32>(v3024)
  t637 = extract<31:24>(v3024)
  t638 = extract<23:16>(v3024)
  t639 = extract<15:8>(v3024)
  t640 = extract<63:56>(v3037)
  t641 = extract<55:48>(v3037)
  t642 = extract<47:40>(v3037)
  t643 = extract<39:32>(v3037)
  t644 = extract<31:24>(v3037)
  t645 = extract<23:16>(v3037)
  t646 = extract<15:8>(v3037)
  t647 = extract<63:56>(v3052)
  t648 = extract<55:48>(v3052)
  t649 = extract<47:40>(v3052)
  t650 = extract<39:32>(v3052)
  t651 = extract<31:24>(v3052)
  t652 = extract<23:16>(v3052)
  t653 = extract<15:8>(v3052)
  t654 = extract<63:56>(v3065)
  t655 = extract<55:48>(v3065)
  t656 = extract<47:40>(v3065)
  t657 = extract<39:32>(v3065)
  t658 = extract<31:24>(v3065)
  t659 = extract<23:16>(v3065)
  t660 = extract<15:8>(v3065)
  t661 = extract<63:56>(v3091)
  t662 = extract<55:48>(v3091)
  t663 = extract<47:40>(v3091)
  t664 = extract<39:32>(v3091)
  t665 = extract<31:24>(v3091)
  t666 = extract<23:16>(v3091)
  t667 = extract<15:8>(v3091)
  t668 = extract<31:0>(v2867)
  t669 = (v3870 - v3861)
  t670 = (extract<31:0>(v3877) + zext<?>(v3886))
  t671 = extract<63:56>(v3908)
  t672 = extract<55:48>(v3908)
  t673 = extract<47:40>(v3908)
  t674 = extract<39:32>(v3908)
  t675 = extract<31:24>(v3908)
  t676 = extract<23:16>(v3908)
  t677 = extract<15:8>(v3908)
  t678 = extract<63:56>(v4186)
  t679 = extract<55:48>(v4186)
  t680 = extract<47:40>(v4186)
  t681 = extract<39:32>(v4186)
  t682 = extract<31:24>(v4186)
  t683 = extract<23:16>(v4186)
  t684 = extract<15:8>(v4186)
  t685 = extract<63:56>(v4247)
  t686 = extract<55:48>(v4247)
  t687 = extract<47:40>(v4247)
  t688 = extract<39:32>(v4247)
  t689 = extract<31:24>(v4247)
  t690 = extract<23:16>(v4247)
  t691 = extract<15:8>(v4247)
  t692 = extract<63:56>(v4264)
  t693 = extract<55:48>(v4264)
  t694 = extract<47:40>(v4264)
  t695 = extract<39:32>(v4264)
  t696 = extract<31:24>(v4264)
  t697 = extract<23:16>(v4264)
  t698 = extract<15:8>(v4264)
  t699 = extract<63:56>(v4170)
  t700 = extract<55:48>(v4170)
  t701 = extract<47:40>(v4170)
  t702 = extract<39:32>(v4170)
  t703 = extract<31:24>(v4170)
  t704 = extract<23:16>(v4170)
  t705 = extract<15:8>(v4170)
  t706 = extract<63:56>(v4288)
  t707 = extract<55:48>(v4288)
  t708 = extract<47:40>(v4288)
  t709 = extract<39:32>(v4288)
  t710 = extract<31:24>(v4288)
  t711 = extract<23:16>(v4288)
  t712 = extract<15:8>(v4288)
  t713 = extract<63:56>(v4585)
  t714 = extract<55:48>(v4585)
  t715 = extract<47:40>(v4585)
  t716 = extract<39:32>(v4585)
  t717 = extract<31:24>(v4585)
  t718 = extract<23:16>(v4585)
  t719 = extract<15:8>(v4585)
  t720 = extract<63:56>(v4667)
  t721 = extract<55:48>(v4667)
  t722 = extract<47:40>(v4667)
  t723 = extract<39:32>(v4667)
  t724 = extract<31:24>(v4667)
  t725 = extract<23:16>(v4667)
  t726 = extract<15:8>(v4667)
  t727 = extract<63:56>(v4707)
  t728 = extract<55:48>(v4707)
  t729 = extract<47:40>(v4707)
  t730 = extract<39:32>(v4707)
  t731 = extract<31:24>(v4707)
  t732 = extract<23:16>(v4707)
  t733 = extract<15:8>(v4707)
  t734 = (extract<31:0>(v4787) & 0x1)
  t735 = extract<63:56>(v4790)
  t736 = extract<55:48>(v4790)
  t737 = extract<47:40>(v4790)
  t738 = extract<39:32>(v4790)
  t739 = extract<31:24>(v4789)
  t740 = extract<23:16>(v4789)
  t741 = extract<15:8>(v4789)
  t742 = (v5200 - v5207)
  t743 = extract<63:56>(v5705)
  t744 = extract<55:48>(v5705)
  t745 = extract<47:40>(v5705)
  t746 = extract<39:32>(v5705)
  t747 = extract<31:24>(v5705)
  t748 = extract<23:16>(v5705)
  t749 = extract<15:8>(v5705)
  t750 = extract<63:56>(v5736)
  t751 = extract<55:48>(v5736)
  t752 = extract<47:40>(v5736)
  t753 = extract<39:32>(v5736)
  t754 = extract<31:24>(v5736)
  t755 = extract<23:16>(v5736)
  t756 = extract<15:8>(v5736)
  t757 = extract<63:56>(v5953)
  t758 = extract<55:48>(v5953)
  t759 = extract<47:40>(v5953)
  t760 = extract<39:32>(v5953)
  t761 = extract<31:24>(v5953)
  t762 = extract<23:16>(v5953)
  t763 = extract<15:8>(v5953)
  t764 = extract<63:56>(v5975)
  t765 = extract<55:48>(v5975)
  t766 = extract<47:40>(v5975)
  t767 = extract<39:32>(v5975)
  t768 = extract<31:24>(v5975)
  t769 = extract<23:16>(v5975)
  t770 = extract<15:8>(v5975)
  t771 = (((v6008 == 0) ? 0x1 : 0x0) & 0xa2)
  t772 = zext<?>(v6026)
  t773 = (extract<31:0>(v6234) & 0x1d27c)
  t774 = (v6157 - v6150)
  t775 = (extract<31:0>(v6264) | v6241)
  t776 = (v6150 - v6117)
  t777 = extract<63:56>(v6284)
  t778 = extract<55:48>(v6284)
  t779 = extract<47:40>(v6284)
  t780 = extract<39:32>(v6284)
  t781 = extract<31:24>(v6284)
  t782 = extract<23:16>(v6284)
  t783 = extract<15:8>(v6284)
  t784 = extract<63:56>(v6310)
  t785 = extract<55:48>(v6310)
  t786 = extract<47:40>(v6310)
  t787 = extract<39:32>(v6310)
  t788 = extract<31:24>(v6310)
  t789 = extract<23:16>(v6310)
  t790 = extract<15:8>(v6310)
  t791 = (extract<31:0>(v6225) + zext<?>(v6276))
  t792 = extract<63:56>(v6164)
  t793 = extract<55:48>(v6164)
  t794 = extract<47:40>(v6164)
  t795 = extract<39:32>(v6164)
  t796 = extract<31:24>(v6164)
  t797 = extract<23:16>(v6164)
  t798 = extract<15:8>(v6164)
  t799 = (v6323 - v6266)
  t800 = (v6343 + 0xe93e)
  t801 = extract<63:56>(v6473)
  t802 = extract<55:48>(v6473)
  t803 = extract<47:40>(v6473)
  t804 = extract<39:32>(v6473)
  t805 = extract<31:24>(v6473)
  t806 = extract<23:16>(v6473)
  t807 = extract<15:8>(v6473)
  t808 = extract<63:56>(v6194)
  t809 = extract<55:48>(v6194)
  t810 = extract<47:40>(v6194)
  t811 = extract<39:32>(v6194)
  t812 = extract<63:56>(v6724)
  t813 = extract<55:48>(v6724)
  t814 = extract<47:40>(v6724)
  t815 = extract<39:32>(v6724)
  t816 = extract<31:24>(v6724)
  t817 = extract<23:16>(v6724)
  t818 = extract<15:8>(v6724)
  t819 = extract<63:56>(v6797)
  t820 = extract<55:48>(v6797)
  t821 = extract<47:40>(v6797)
  t822 = extract<39:32>(v6797)
  t823 = extract<31:24>(v6797)
  t824 = extract<23:16>(v6797)
  t825 = extract<15:8>(v6797)
  t826 = extract<31:0>(v2831)
  t827 = extract<63:56>(v6957)
  t828 = extract<55:48>(v6957)
  t829 = extract<47:40>(v6957)
  t830 = extract<39:32>(v6957)
  t831 = extract<31:24>(v6957)
  t832 = extract<23:16>(v6957)
  t833 = extract<15:8>(v6957)
  t834 = extract<63:56>(v7006)
  t835 = extract<55:48>(v7006)
  t836 = extract<47:40>(v7006)
  t837 = extract<39:32>(v7006)
  t838 = extract<31:24>(v7006)
  t839 = extract<23:16>(v7006)
  t840 = extract<15:8>(v7006)
  t841 = extract<63:56>(v7041)
  t842 = extract<55:48>(v7041)
  t843 = extract<47:40>(v7041)
  t844 = extract<39:32>(v7041)
  t845 = extract<31:24>(v7041)
  t846 = extract<23:16>(v7041)
  t847 = extract<15:8>(v7041)
  t848 = extract<63:56>(v7076)
  t849 = extract<55:48>(v7076)
  t850 = extract<47:40>(v7076)
  t851 = extract<39:32>(v7076)
  t852 = extract<31:24>(v7076)
  t853 = extract<23:16>(v7076)
  t854 = extract<15:8>(v7076)
  t855 = extract<63:56>(v7264)
  t856 = extract<55:48>(v7264)
  t857 = extract<47:40>(v7264)
  t858 = extract<39:32>(v7264)
  t859 = extract<31:24>(v7264)
  t860 = extract<23:16>(v7264)
  t861 = extract<15:8>(v7264)
  t862 = extract<63:56>(v7728)
  t863 = extract<55:48>(v7728)
  t864 = extract<47:40>(v7728)
  t865 = extract<39:32>(v7728)
  t866 = extract<31:24>(v7728)
  t867 = extract<23:16>(v7728)
  t868 = extract<15:8>(v7728)
  t869 = extract<63:56>(v8021)
  t870 = extract<55:48>(v8021)
  t871 = extract<47:40>(v8021)
  t872 = extract<39:32>(v8021)
  t873 = extract<31:24>(v8021)
  t874 = extract<23:16>(v8021)
  t875 = extract<15:8>(v8021)
  t876 = extract<63:56>(v8048)
  t877 = extract<55:48>(v8048)
  t878 = extract<47:40>(v8048)
  t879 = extract<39:32>(v8048)
  t880 = extract<31:24>(v8048)
  t881 = extract<23:16>(v8048)
  t882 = extract<15:8>(v8048)
  t883 = extract<63:56>(v8061)
  t884 = extract<55:48>(v8061)
  t885 = extract<47:40>(v8061)
  t886 = extract<39:32>(v8061)
  t887 = extract<31:24>(v8061)
  t888 = extract<23:16>(v8061)
  t889 = extract<15:8>(v8061)
  t890 = extract<63:56>(v8074)
  t891 = extract<55:48>(v8074)
  t892 = extract<47:40>(v8074)
  t893 = extract<39:32>(v8074)
  t894 = extract<31:24>(v8074)
  t895 = extract<23:16>(v8074)
  t896 = extract<15:8>(v8074)
  t897 = extract<63:56>(v8215)
  t898 = extract<55:48>(v8215)
  t899 = extract<47:40>(v8215)
  t900 = extract<39:32>(v8215)
  t901 = extract<31:24>(v8215)
  t902 = extract<23:16>(v8215)
  t903 = extract<15:8>(v8215)
  t904 = extract<63:56>(v8228)
  t905 = extract<55:48>(v8228)
  t906 = extract<47:40>(v8228)
  t907 = extract<39:32>(v8228)
  t908 = extract<31:24>(v8228)
  t909 = extract<23:16>(v8228)
  t910 = extract<15:8>(v8228)
  t911 = extract<63:56>(v8241)
  t912 = extract<55:48>(v8241)
  t913 = extract<47:40>(v8241)
  t914 = extract<39:32>(v8241)
  t915 = extract<31:24>(v8241)
  t916 = extract<23:16>(v8241)
  t917 = extract<15:8>(v8241)
  t918 = extract<63:56>(v8254)
  t919 = extract<55:48>(v8254)
  t920 = extract<47:40>(v8254)
  t921 = extract<39:32>(v8254)
  t922 = extract<31:24>(v8254)
  t923 = extract<23:16>(v8254)
  t924 = extract<15:8>(v8254)
  t925 = extract<63:56>(v8267)
  t926 = extract<55:48>(v8267)
  t927 = extract<47:40>(v8267)
  t928 = extract<39:32>(v8267)
  t929 = extract<31:24>(v8267)
  t930 = extract<23:16>(v8267)
  t931 = extract<15:8>(v8267)
  t932 = extract<63:56>(v8280)
  t933 = extract<55:48>(v8280)
  t934 = extract<47:40>(v8280)
  t935 = extract<39:32>(v8280)
  t936 = extract<31:24>(v8280)
  t937 = extract<23:16>(v8280)
  t938 = extract<15:8>(v8280)
  t939 = extract<63:56>(v8295)
  t940 = extract<55:48>(v8295)
  t941 = extract<47:40>(v8295)
  t942 = extract<39:32>(v8295)
  t943 = extract<31:24>(v8295)
  t944 = extract<23:16>(v8295)
  t945 = extract<15:8>(v8295)
  t946 = extract<63:56>(v8308)
  t947 = extract<55:48>(v8308)
  t948 = extract<47:40>(v8308)
  t949 = extract<39:32>(v8308)
  t950 = extract<31:24>(v8308)
  t951 = extract<23:16>(v8308)
  t952 = extract<15:8>(v8308)
  t953 = extract<63:56>(v8334)
  t954 = extract<55:48>(v8334)
  t955 = extract<47:40>(v8334)
  t956 = extract<39:32>(v8334)
  t957 = extract<31:24>(v8334)
  t958 = extract<23:16>(v8334)
  t959 = extract<15:8>(v8334)
  t960 = (v9112 - v9103)
  t961 = (extract<31:0>(v9119) + zext<?>(v9128))
  t962 = extract<63:56>(v9150)
  t963 = extract<55:48>(v9150)
  t964 = extract<47:40>(v9150)
  t965 = extract<39:32>(v9150)
  t966 = extract<31:24>(v9150)
  t967 = extract<23:16>(v9150)
  t968 = extract<15:8>(v9150)
  t969 = extract<63:56>(v9428)
  t970 = extract<55:48>(v9428)
  t971 = extract<47:40>(v9428)
  t972 = extract<39:32>(v9428)
  t973 = extract<31:24>(v9428)
  t974 = extract<23:16>(v9428)
  t975 = extract<15:8>(v9428)
  t976 = extract<63:56>(v9489)
  t977 = extract<55:48>(v9489)
  t978 = extract<47:40>(v9489)
  t979 = extract<39:32>(v9489)
  t980 = extract<31:24>(v9489)
  t981 = extract<23:16>(v9489)
  t982 = extract<15:8>(v9489)
  t983 = extract<63:56>(v9506)
  t984 = extract<55:48>(v9506)
  t985 = extract<47:40>(v9506)
  t986 = extract<39:32>(v9506)
  t987 = extract<31:24>(v9506)
  t988 = extract<23:16>(v9506)
  t989 = extract<15:8>(v9506)
  t990 = extract<63:56>(v9412)
  t991 = extract<55:48>(v9412)
  t992 = extract<47:40>(v9412)
  t993 = extract<39:32>(v9412)
  t994 = extract<31:24>(v9412)
  t995 = extract<23:16>(v9412)
  t996 = extract<15:8>(v9412)
  t997 = extract<63:56>(v9530)
  t998 = extract<55:48>(v9530)
  t999 = extract<47:40>(v9530)
  t1000 = extract<39:32>(v9530)
  t1001 = extract<31:24>(v9530)
  t1002 = extract<23:16>(v9530)
  t1003 = extract<15:8>(v9530)
  t1004 = extract<63:56>(v9827)
  t1005 = extract<55:48>(v9827)
  t1006 = extract<47:40>(v9827)
  t1007 = extract<39:32>(v9827)
  t1008 = extract<31:24>(v9827)
  t1009 = extract<23:16>(v9827)
  t1010 = extract<15:8>(v9827)
  t1011 = extract<63:56>(v9909)
  t1012 = extract<55:48>(v9909)
  t1013 = extract<47:40>(v9909)
  t1014 = extract<39:32>(v9909)
  t1015 = extract<31:24>(v9909)
  t1016 = extract<23:16>(v9909)
  t1017 = extract<15:8>(v9909)
  t1018 = extract<63:56>(v9949)
  t1019 = extract<55:48>(v9949)
  t1020 = extract<47:40>(v9949)
  t1021 = extract<39:32>(v9949)
  t1022 = extract<31:24>(v9949)
  t1023 = extract<23:16>(v9949)
  t1024 = extract<15:8>(v9949)
  t1025 = (v10441 - v10448)
  t1026 = extract<63:56>(v10946)
  t1027 = extract<55:48>(v10946)
  t1028 = extract<47:40>(v10946)
  t1029 = extract<39:32>(v10946)
  t1030 = extract<31:24>(v10946)
  t1031 = extract<23:16>(v10946)
  t1032 = extract<15:8>(v10946)
  t1033 = extract<63:56>(v10977)
  t1034 = extract<55:48>(v10977)
  t1035 = extract<47:40>(v10977)
  t1036 = extract<39:32>(v10977)
  t1037 = extract<31:24>(v10977)
  t1038 = extract<23:16>(v10977)
  t1039 = extract<15:8>(v10977)
  t1040 = ((((v11249 == 0) ? 0x1 : 0x0) | 0x1) & 0x73)
  t1041 = zext<?>(v11267)
  t1042 = (extract<31:0>(v11475) & 0x1d27c)
  t1043 = (v11398 - v11391)
  t1044 = (extract<31:0>(v11505) | v11482)
  t1045 = (v11391 - v11358)
  t1046 = extract<63:56>(v11525)
  t1047 = extract<55:48>(v11525)
  t1048 = extract<47:40>(v11525)
  t1049 = extract<39:32>(v11525)
  t1050 = extract<31:24>(v11525)
  t1051 = extract<23:16>(v11525)
  t1052 = extract<15:8>(v11525)
  t1053 = (extract<31:0>(v11466) + zext<?>(v11517))
  t1054 = extract<63:56>(v11405)
  t1055 = extract<55:48>(v11405)
  t1056 = extract<47:40>(v11405)
  t1057 = extract<39:32>(v11405)
  t1058 = extract<31:24>(v11405)
  t1059 = extract<23:16>(v11405)
  t1060 = extract<15:8>(v11405)
  t1061 = (v11564 - v11507)
  t1062 = (v11584 + 0xe93e)
  t1063 = extract<63:56>(v12038)
  t1064 = extract<55:48>(v12038)
  t1065 = extract<47:40>(v12038)
  t1066 = extract<39:32>(v12038)
  t1067 = extract<31:24>(v12038)
  t1068 = extract<23:16>(v12038)
  t1069 = extract<15:8>(v12038)
  t1070 = extract<31:0>(v8074)
  t1071 = extract<63:56>(v12198)
  t1072 = extract<55:48>(v12198)
  t1073 = extract<47:40>(v12198)
  t1074 = extract<39:32>(v12198)
  t1075 = extract<31:24>(v12198)
  t1076 = extract<23:16>(v12198)
  t1077 = extract<15:8>(v12198)
  t1078 = extract<63:56>(v12247)
  t1079 = extract<55:48>(v12247)
  t1080 = extract<47:40>(v12247)
  t1081 = extract<39:32>(v12247)
  t1082 = extract<31:24>(v12247)
  t1083 = extract<23:16>(v12247)
  t1084 = extract<15:8>(v12247)
  t1085 = extract<63:56>(v12282)
  t1086 = extract<55:48>(v12282)
  t1087 = extract<47:40>(v12282)
  t1088 = extract<39:32>(v12282)
  t1089 = extract<31:24>(v12282)
  t1090 = extract<23:16>(v12282)
  t1091 = extract<15:8>(v12282)
  t1092 = extract<63:56>(v12317)
  t1093 = extract<55:48>(v12317)
  t1094 = extract<47:40>(v12317)
  t1095 = extract<39:32>(v12317)
  t1096 = extract<31:24>(v12317)
  t1097 = extract<23:16>(v12317)
  t1098 = extract<15:8>(v12317)
  t1099 = extract<63:56>(v12505)
  t1100 = extract<55:48>(v12505)
  t1101 = extract<47:40>(v12505)
  t1102 = extract<39:32>(v12505)
  t1103 = extract<31:24>(v12505)
  t1104 = extract<23:16>(v12505)
  t1105 = extract<15:8>(v12505)
  t1106 = extract<63:56>(v12969)
  t1107 = extract<55:48>(v12969)
  t1108 = extract<47:40>(v12969)
  t1109 = extract<39:32>(v12969)
  t1110 = extract<31:24>(v12969)
  t1111 = extract<23:16>(v12969)
  t1112 = extract<15:8>(v12969)
  t1113 = extract<63:56>(v13024)
  t1114 = extract<55:48>(v13024)
  t1115 = extract<47:40>(v13024)
  t1116 = extract<39:32>(v13024)
  t1117 = extract<31:24>(v13024)
  t1118 = extract<23:16>(v13024)
  t1119 = extract<15:8>(v13024)
  t1120 = extract<63:56>(v13069)
  t1121 = extract<55:48>(v13069)
  t1122 = extract<47:40>(v13069)
  t1123 = extract<39:32>(v13069)
  t1124 = extract<31:24>(v13069)
  t1125 = extract<23:16>(v13069)
  t1126 = extract<15:8>(v13069)
  t1127 = extract<63:56>(v13302)
  t1128 = extract<55:48>(v13302)
  t1129 = extract<47:40>(v13302)
  t1130 = extract<39:32>(v13302)
  t1131 = extract<31:24>(v13302)
  t1132 = extract<23:16>(v13302)
  t1133 = extract<15:8>(v13302)
  t1134 = extract<63:56>(v13306)
  t1135 = extract<55:48>(v13306)
  t1136 = extract<47:40>(v13306)
  t1137 = extract<39:32>(v13306)
  t1138 = extract<31:24>(v13306)
  t1139 = extract<23:16>(v13306)
  t1140 = extract<15:8>(v13306)
  t1141 = extract<63:56>(v13322)
  t1142 = extract<55:48>(v13322)
  t1143 = extract<47:40>(v13322)
  t1144 = extract<39:32>(v13322)
  t1145 = extract<31:24>(v13322)
  t1146 = extract<23:16>(v13322)
  t1147 = extract<15:8>(v13322)
  t1148 = extract<63:56>(v13314)
  t1149 = extract<55:48>(v13314)
  t1150 = extract<47:40>(v13314)
  t1151 = extract<39:32>(v13314)
  t1152 = extract<31:24>(v13314)
  t1153 = extract<23:16>(v13314)
  t1154 = extract<15:8>(v13314)
  t1155 = extract<7:0>(v13569)
  t1156 = (0x2 * extract<7:0>(v13569))
  t1157 = (0x3 * extract<7:0>(v13569))
  t1158 = (0x4 * extract<7:0>(v13569))
  t1159 = (0x5 * extract<7:0>(v13569))
  t1160 = (0x6 * extract<7:0>(v13569))
  t1161 = (0x7 * extract<7:0>(v13569))
  t1162 = (0x8 * extract<7:0>(v13569))
  t1163 = (0x9 * extract<7:0>(v13569))
  t1164 = (0xa * extract<7:0>(v13569))
  t1165 = (0xb * extract<7:0>(v13569))
  t1166 = (0xc * extract<7:0>(v13569))
  t1167 = (0xd * extract<7:0>(v13569))
  t1168 = (0xe * extract<7:0>(v13569))
  t1169 = (0xf * extract<7:0>(v13569))
  t1170 = (0x10 * extract<7:0>(v13569))
  t1171 = (0x11 * extract<7:0>(v13569))
  t1172 = (0x12 * extract<7:0>(v13569))
  t1173 = (0x13 * extract<7:0>(v13569))
  t1174 = (0x14 * extract<7:0>(v13569))
  t1175 = (0x15 * extract<7:0>(v13569))
  t1176 = (0x16 * extract<7:0>(v13569))
  t1177 = (0x17 * extract<7:0>(v13569))
  t1178 = (0x18 * extract<7:0>(v13569))
  t1179 = (0x19 * extract<7:0>(v13569))
  t1180 = (0x1a * extract<7:0>(v13569))
  t1181 = (0x1b * extract<7:0>(v13569))
  t1182 = (0x1c * extract<7:0>(v13569))
  t1183 = (0x1d * extract<7:0>(v13569))
  t1184 = (0x1e * extract<7:0>(v13569))
  t1185 = (0x1f * extract<7:0>(v13569))
  t1186 = (0x20 * extract<7:0>(v13569))
  t1187 = (0x21 * extract<7:0>(v13569))
  t1188 = (0x22 * extract<7:0>(v13569))
  t1189 = (0x23 * extract<7:0>(v13569))
  t1190 = (0x24 * extract<7:0>(v13569))
  t1191 = (0x25 * extract<7:0>(v13569))
  t1192 = (0x26 * extract<7:0>(v13569))
  t1193 = (0x27 * extract<7:0>(v13569))
  t1194 = (0x28 * extract<7:0>(v13569))
  t1195 = (0x29 * extract<7:0>(v13569))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800276f9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810fc739: mov rbp, rsp
    rbp = v2783;

    // 0x1810fc743: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810fc74e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810fc757: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1810fc763: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1810fc76b: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x1810fc78d: setb r8b
    r8 = t1;

    // 0x1810fc7a8: mov r9, rsi
    r9 = v2890;

    // 0x1810fc7b6: mov rcx, rdx
    rcx = v2905;

    // 0x1810fc7b9: mov r15, rdx
    r15 = v2905;

    // 0x1810fc7bf: mov rdx, rcx
    rdx = v2911;

    // 0x1810fc7d2: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1810fc7de: imul rsi, r9
    rsi = v2931;

    // 0x1810fc7e8: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1810fc7f1: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1810fc7fd: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x1810fc80c: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x1810fc81b: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1810fc82a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1810fc841: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1810fc850: mov r14, qword ptr [r12 + 0x138]
    r14 = v2053;

    // 0x1810fc85f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1810fc86e: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1810fc87d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1810fc8b8: mov r9, rdi
    r9 = v2846;

    // 0x1810fc8c3: mov rax, rcx
    rax = v2911;

    // 0x1810fc8d6: mov eax, r8d
    rax = t2;

    // 0x1810fc8d9: or al, r11b
    rax = t3;

    // 0x1810fc8e6: add rsi, rdi
    rsi = v3195;

    // 0x1810fc921: mov r11, r13
    r11 = v2844;

    // 0x1810fc9bb: mov rdi, r15
    rdi = v2909;

    // 0x1810fc9db: mov r10, rsi
    r10 = v3466;

    // 0x1810fca60: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2939;

    // 0x1810fca7a: mov rdi, rdx
    rdi = v3616;

    // 0x1810fcae3: sub rax, rdx
    rax = v3742;

    // 0x1810fcaf6: add rsi, rdx
    rsi = v3768;

    // 0x1810fcafd: add rsi, rcx
    rsi = v3776;

    // 0x1810fcb24: mov rbx, r8
    rbx = v3265;

    // 0x1810fcb31: mov r13, qword ptr [rbp - 0x80]
    r13 = v2985;

    // 0x1810fcb35: mov rax, r13
    rax = v3857;

    // 0x1810fcb38: and rax, rdx
    rax = t4;

    // 0x1810fcb3b: lea rcx, [r13 + 0x998]
    rcx = t5;

    // 0x1810fcb42: and rcx, rdx
    rcx = t6;

    // 0x1810fcb45: shr r13, 0x27
    r13 = t7;

    // 0x1810fcb4c: adc r13d, 0
    r13 = t8;

    // 0x1810fcb50: shl r13, 0x27
    r13 = t9;

    // 0x1810fcb54: or r13, rcx
    r13 = t10;

    // 0x1810fcb68: mov r8, qword ptr [rbp - 0x40]
    r8 = v3119;

    // 0x1810fcb6c: mov rsi, r8
    rsi = v3928;

    // 0x1810fcb6f: xor rsi, r10
    rsi = v3926;

    // 0x1810fcb76: mov rcx, rsi
    rcx = v3939;

    // 0x1810fcb7d: mov rdi, rsi
    rdi = v3939;

    // 0x1810fcb91: mov rdx, r8
    rdx = v3928;

    // 0x1810fcb94: xor rdx, r9
    rdx = v3968;

    // 0x1810fcb9b: mov rcx, rdx
    rcx = v3979;

    // 0x1810fcba2: mov rax, rdx
    rax = v3979;

    // 0x1810fcbba: mov r9, rax
    r9 = v4026;

    // 0x1810fcbc7: mov rsi, r8
    rsi = v3928;

    // 0x1810fcbca: xor rsi, rax
    rsi = v4032;

    // 0x1810fcbd1: mov rcx, rsi
    rcx = v4043;

    // 0x1810fcbd8: mov rdx, rsi
    rdx = v4043;

    // 0x1810fcbf6: mov rsi, r8
    rsi = v3928;

    // 0x1810fcbf9: mov r10, r8
    r10 = v3928;

    // 0x1810fcbfc: xor rsi, rax
    rsi = v4090;

    // 0x1810fcc03: mov rcx, rsi
    rcx = v4103;

    // 0x1810fcc0a: mov r8, rsi
    r8 = v4103;

    // 0x1810fcc38: mov rsi, r13
    rsi = v3908;

    // 0x1810fcc3b: mov r8, qword ptr [rbp - 0x88]
    r8 = v3091;

    // 0x1810fcc42: sub rsi, r8
    rsi = t11;

    // 0x1810fcc45: mov r13, rbx
    r13 = v3853;

    // 0x1810fcc4c: add rsi, r8
    rsi = v4170;

    // 0x1810fcc6f: mov rax, qword ptr [rbp - 0xa0]
    rax = v3052;

    // 0x1810fcc7d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3807;

    // 0x1810fcc85: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2818;

    // 0x1810fcc91: mov rax, qword ptr [rbp - 0x98]
    rax = v3037;

    // 0x1810fcc9c: mov r14, rcx
    r14 = v4249;

    // 0x1810fccac: mov r8, r10
    r8 = v4094;

    // 0x1810fccaf: xor r8, rax
    r8 = v4305;

    // 0x1810fccb6: mov rcx, r8
    rcx = v4316;

    // 0x1810fccbd: mov r9, r8
    r9 = v4316;

    // 0x1810fccc7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3568;

    // 0x1810fcceb: mov r10, rcx
    r10 = v4393;

    // 0x1810fccf8: mov r9, rsi
    r9 = v4264;

    // 0x1810fccfb: mov r8, rsi
    r8 = v4264;

    // 0x1810fccfe: xor r8, rax
    r8 = t12;

    // 0x1810fcd01: imul r8, rax
    r8 = t13;

    // 0x1810fcd05: mov rcx, r8
    rcx = v4410;

    // 0x1810fcd08: shr rcx, 0x3c
    rcx = t14;

    // 0x1810fcd0c: mov rdi, r8
    rdi = v4410;

    // 0x1810fcd0f: shr rdi, 0x20
    rdi = t15;

    // 0x1810fcd13: shr rdi, cl
    rdi = t16;

    // 0x1810fcd16: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3672;

    // 0x1810fcd1d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3838;

    // 0x1810fcd28: mov r11, r10
    r11 = v4454;

    // 0x1810fcd2f: xor rdi, r8
    rdi = t17;

    // 0x1810fcd32: imul rdi, rax
    rdi = t18;

    // 0x1810fcd40: mov r8, r9
    r8 = v4399;

    // 0x1810fcd43: mov r10, r9
    r10 = v4399;

    // 0x1810fcd46: xor r8, rdx
    r8 = t19;

    // 0x1810fcd49: imul r8, rdx
    r8 = t20;

    // 0x1810fcd4d: mov rcx, r8
    rcx = v4498;

    // 0x1810fcd50: shr rcx, 0x3c
    rcx = t21;

    // 0x1810fcd54: mov rax, r8
    rax = v4498;

    // 0x1810fcd57: shr rax, 0x20
    rax = t22;

    // 0x1810fcd5b: shr rax, cl
    rax = t23;

    // 0x1810fcd5e: xor rax, r8
    rax = t24;

    // 0x1810fcd61: imul rax, rdx
    rax = t25;

    // 0x1810fcd65: xor rdi, rax
    rdi = t26;

    // 0x1810fcd72: xor r9, r8
    r9 = t27;

    // 0x1810fcd75: imul r9, r8
    r9 = t28;

    // 0x1810fcd79: mov rcx, r9
    rcx = v4554;

    // 0x1810fcd7c: shr rcx, 0x3c
    rcx = t29;

    // 0x1810fcd80: mov rdx, r9
    rdx = v4554;

    // 0x1810fcd83: shr rdx, 0x20
    rdx = t30;

    // 0x1810fcd87: shr rdx, cl
    rdx = t31;

    // 0x1810fcd94: xor rcx, rdi
    rcx = t32;

    // 0x1810fcd97: mov rsi, rcx
    rsi = v4585;

    // 0x1810fcd9e: xor rdx, r9
    rdx = t33;

    // 0x1810fcda1: imul rdx, r8
    rdx = t34;

    // 0x1810fcda5: xor rdx, rax
    rdx = t35;

    // 0x1810fcdb2: mov r8, r10
    r8 = v4489;

    // 0x1810fcdb5: mov r15, r10
    r15 = v4489;

    // 0x1810fcdb8: xor r8, rdi
    r8 = t36;

    // 0x1810fcdbb: imul r8, rdi
    r8 = t37;

    // 0x1810fcdbf: mov rcx, r8
    rcx = v4636;

    // 0x1810fcdc2: shr rcx, 0x3c
    rcx = t38;

    // 0x1810fcdc6: mov r10, r8
    r10 = v4636;

    // 0x1810fcdc9: shr r10, 0x20
    r10 = t39;

    // 0x1810fcdcd: shr r10, cl
    r10 = t40;

    // 0x1810fcdda: xor rcx, rdx
    rcx = t41;

    // 0x1810fcddd: mov r9, rcx
    r9 = v4667;

    // 0x1810fcde4: xor r10, r8
    r10 = t42;

    // 0x1810fcde7: imul r10, rdi
    r10 = t43;

    // 0x1810fcdeb: xor r10, rax
    r10 = t44;

    // 0x1810fcdf8: xor rcx, r10
    rcx = t45;

    // 0x1810fcdfb: mov r8, rcx
    r8 = v4707;

    // 0x1810fce06: mov r14, qword ptr [rbp - 0x48]
    r14 = v3151;

    // 0x1810fce0d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2890;

    // 0x1810fce21: sub rdx, rbx
    rdx = v4755;

    // 0x1810fce24: imul rdx, rcx
    rdx = v4757;

    // 0x1810fce28: mov rcx, r9
    rcx = v4674;

    // 0x1810fce2b: or rcx, rsi
    rcx = t46;

    // 0x1810fce2e: or rcx, r8
    rcx = t47;

    // 0x1810fce36: sete cl
    rcx = t48;

    // 0x1810fce39: and ecx, edi
    rcx = t49;

    // 0x1810fce3b: mov rsi, rcx
    rsi = v4790;

    // 0x1810fce4c: mov r8, r15
    r8 = v4627;

    // 0x1810fce4f: xor r8, rdi
    r8 = t50;

    // 0x1810fce52: imul r8, rdi
    r8 = t51;

    // 0x1810fce56: mov rcx, r8
    rcx = v4821;

    // 0x1810fce59: shr rcx, 0x3c
    rcx = t52;

    // 0x1810fce5d: mov r10, r8
    r10 = v4821;

    // 0x1810fce60: shr r10, 0x20
    r10 = t53;

    // 0x1810fce64: shr r10, cl
    r10 = t54;

    // 0x1810fce67: xor r10, r8
    r10 = t55;

    // 0x1810fce6a: imul r10, rdi
    r10 = t56;

    // 0x1810fce6e: xor r10, rax
    r10 = t57;

    // 0x1810fce71: add rdx, rbx
    rdx = v4765;

    // 0x1810fce74: sub r10, rdx
    r10 = t58;

    // 0x1810fce81: add r9, r10
    r9 = t59;

    // 0x1810fce84: imul r9, rsi
    r9 = t60;

    // 0x1810fce88: add r9, rdx
    r9 = t61;

    // 0x1810fce95: mov rax, qword ptr [rbp - 0x90]
    rax = v3065;

    // 0x1810fce9c: mov rdi, rax
    rdi = v4908;

    // 0x1810fce9f: xor rdi, rsi
    rdi = t62;

    // 0x1810fcea2: imul rdi, rsi
    rdi = t63;

    // 0x1810fcea6: mov rcx, rdi
    rcx = v4919;

    // 0x1810fcea9: shr rcx, 0x3c
    rcx = t64;

    // 0x1810fcead: mov rdx, rdi
    rdx = v4919;

    // 0x1810fceb0: shr rdx, 0x20
    rdx = t65;

    // 0x1810fceb4: shr rdx, cl
    rdx = t66;

    // 0x1810fcec1: mov r10, rax
    r10 = v4908;

    // 0x1810fcec4: mov r11, rax
    r11 = v4908;

    // 0x1810fcec7: xor r10, r8
    r10 = t67;

    // 0x1810fceca: imul r10, r8
    r10 = t68;

    // 0x1810fcece: mov rcx, r10
    rcx = v4961;

    // 0x1810fced1: shr rcx, 0x3c
    rcx = t69;

    // 0x1810fced5: mov rax, r10
    rax = v4961;

    // 0x1810fced8: shr rax, 0x20
    rax = t70;

    // 0x1810fcedc: shr rax, cl
    rax = t71;

    // 0x1810fcedf: xor rdx, rdi
    rdx = t72;

    // 0x1810fcee2: imul rdx, rsi
    rdx = t73;

    // 0x1810fcee6: xor rax, r10
    rax = t74;

    // 0x1810fcee9: imul rax, r8
    rax = t75;

    // 0x1810fceed: xor rdx, rax
    rdx = t76;

    // 0x1810fcefa: xor rsi, rdx
    rsi = t77;

    // 0x1810fcf07: mov rdi, r11
    rdi = v4952;

    // 0x1810fcf0a: xor rdi, rdx
    rdi = t78;

    // 0x1810fcf0d: imul rdi, rdx
    rdi = t79;

    // 0x1810fcf11: mov rcx, rdi
    rcx = v5039;

    // 0x1810fcf14: shr rcx, 0x3c
    rcx = t80;

    // 0x1810fcf18: mov r8, rdi
    r8 = v5039;

    // 0x1810fcf1b: shr r8, 0x20
    r8 = t81;

    // 0x1810fcf1f: shr r8, cl
    r8 = t82;

    // 0x1810fcf22: xor r8, rdi
    r8 = t83;

    // 0x1810fcf25: imul r8, rdx
    r8 = t84;

    // 0x1810fcf29: xor r8, rax
    r8 = t85;

    // 0x1810fcf36: xor rcx, r8
    rcx = t86;

    // 0x1810fcf4b: sub r12, r9
    r12 = t87;

    // 0x1810fcf5c: or rcx, rsi
    rcx = t88;

    // 0x1810fcf5f: sete dil
    rdi = t89;

    // 0x1810fcf6d: mov r8, r11
    r8 = v4952;

    // 0x1810fcf70: xor r8, rsi
    r8 = t90;

    // 0x1810fcf73: imul r8, rsi
    r8 = t91;

    // 0x1810fcf77: mov rcx, r8
    rcx = v5153;

    // 0x1810fcf7a: shr rcx, 0x3c
    rcx = t92;

    // 0x1810fcf7e: mov r10, r8
    r10 = v5153;

    // 0x1810fcf81: shr r10, 0x20
    r10 = t93;

    // 0x1810fcf85: shr r10, cl
    r10 = t94;

    // 0x1810fcf88: xor r10, r8
    r10 = t95;

    // 0x1810fcf8b: imul r10, rsi
    r10 = t96;

    // 0x1810fcf92: xor r10, rax
    r10 = t97;

    // 0x1810fcfa4: sete sil
    rsi = t98;

    // 0x1810fcfa8: mov rdx, rsi
    rdx = v5224;

    // 0x1810fcfb5: mov r10, r11
    r10 = v4952;

    // 0x1810fcfb8: xor r10, r8
    r10 = t99;

    // 0x1810fcfbb: imul r10, r8
    r10 = t100;

    // 0x1810fcfbf: mov rcx, r10
    rcx = v5239;

    // 0x1810fcfc2: shr rcx, 0x3c
    rcx = t101;

    // 0x1810fcfc6: mov rsi, r10
    rsi = v5239;

    // 0x1810fcfc9: shr rsi, 0x20
    rsi = t102;

    // 0x1810fcfcd: shr rsi, cl
    rsi = t103;

    // 0x1810fcfda: xor rsi, r10
    rsi = t104;

    // 0x1810fcfdd: imul rsi, r8
    rsi = t105;

    // 0x1810fcfe1: xor rsi, rax
    rsi = t106;

    // 0x1810fcfe4: sub rsi, r9
    rsi = t107;

    // 0x1810fcfe7: sub rsi, r12
    rsi = v5306;

    // 0x1810fcff4: mov r15, qword ptr [rbp - 0x78]
    r15 = v2972;

    // 0x1810fcff8: mov r10, r15
    r10 = v5324;

    // 0x1810fcffb: xor r10, rdi
    r10 = t108;

    // 0x1810fcffe: imul r10, rdi
    r10 = t109;

    // 0x1810fd002: mov rcx, r10
    rcx = v5335;

    // 0x1810fd005: shr rcx, 0x3c
    rcx = t110;

    // 0x1810fd009: mov rax, r10
    rax = v5335;

    // 0x1810fd00c: shr rax, 0x20
    rax = t111;

    // 0x1810fd010: shr rax, cl
    rax = t112;

    // 0x1810fd01d: add r8, rsi
    r8 = t113;

    // 0x1810fd020: xor rax, r10
    rax = t114;

    // 0x1810fd023: imul rax, rdi
    rax = t115;

    // 0x1810fd031: mov rdi, r15
    rdi = v5324;

    // 0x1810fd034: xor rdi, rsi
    rdi = t116;

    // 0x1810fd037: imul rdi, rsi
    rdi = t117;

    // 0x1810fd03b: mov rcx, rdi
    rcx = v5396;

    // 0x1810fd03e: shr rcx, 0x3c
    rcx = t118;

    // 0x1810fd042: mov r10, rdi
    r10 = v5396;

    // 0x1810fd045: shr r10, 0x20
    r10 = t119;

    // 0x1810fd049: shr r10, cl
    r10 = t120;

    // 0x1810fd04c: xor r10, rdi
    r10 = t121;

    // 0x1810fd04f: imul r10, rsi
    r10 = t122;

    // 0x1810fd053: xor r10, rax
    r10 = t123;

    // 0x1810fd060: xor rsi, r10
    rsi = t124;

    // 0x1810fd06d: mov r11, r15
    r11 = v5324;

    // 0x1810fd070: xor r11, r10
    r11 = t125;

    // 0x1810fd073: imul r11, r10
    r11 = t126;

    // 0x1810fd077: mov rcx, r11
    rcx = v5463;

    // 0x1810fd07a: shr rcx, 0x3c
    rcx = t127;

    // 0x1810fd07e: mov rdi, r11
    rdi = v5463;

    // 0x1810fd081: shr rdi, 0x20
    rdi = t128;

    // 0x1810fd085: shr rdi, cl
    rdi = t129;

    // 0x1810fd088: xor rdi, r11
    rdi = t130;

    // 0x1810fd08b: imul rdi, r10
    rdi = t131;

    // 0x1810fd08f: xor rdi, rax
    rdi = t132;

    // 0x1810fd09c: mov r11, r15
    r11 = v5324;

    // 0x1810fd09f: xor r11, r10
    r11 = t133;

    // 0x1810fd0a2: imul r11, r10
    r11 = t134;

    // 0x1810fd0a6: mov rcx, r11
    rcx = v5521;

    // 0x1810fd0a9: shr rcx, 0x3c
    rcx = t135;

    // 0x1810fd0ad: mov rbx, r11
    rbx = v5521;

    // 0x1810fd0b0: shr rbx, 0x20
    rbx = t136;

    // 0x1810fd0b4: shr rbx, cl
    rbx = t137;

    // 0x1810fd0c1: xor rcx, rdi
    rcx = t138;

    // 0x1810fd0c4: or rcx, rsi
    rcx = t139;

    // 0x1810fd0c7: xor rbx, r11
    rbx = t140;

    // 0x1810fd0ca: imul rbx, r10
    rbx = t141;

    // 0x1810fd0ce: xor rbx, rax
    rbx = t142;

    // 0x1810fd0db: xor rsi, rbx
    rsi = t143;

    // 0x1810fd0e2: mov rdi, r13
    rdi = v4180;

    // 0x1810fd0ee: add r14, r9
    r14 = v4898;

    // 0x1810fd0fb: sub r10, r14
    r10 = t144;

    // 0x1810fd10b: or rsi, rcx
    rsi = t145;

    // 0x1810fd10e: sete dl
    rdx = t146;

    // 0x1810fd11b: mov rbx, r15
    rbx = v5324;

    // 0x1810fd11e: xor rbx, rsi
    rbx = t147;

    // 0x1810fd121: imul rbx, rsi
    rbx = t148;

    // 0x1810fd125: mov rcx, rbx
    rcx = v5672;

    // 0x1810fd128: shr rcx, 0x3c
    rcx = t149;

    // 0x1810fd12c: mov r11, rbx
    r11 = v5672;

    // 0x1810fd12f: shr r11, 0x20
    r11 = t150;

    // 0x1810fd133: shr r11, cl
    r11 = t151;

    // 0x1810fd140: mov r13, qword ptr [rbp - 0x30]
    r13 = v3788;

    // 0x1810fd144: mov r15, qword ptr [rbp - 0x68]
    r15 = v4186;

    // 0x1810fd14e: xor r11, rbx
    r11 = t152;

    // 0x1810fd151: imul r11, rsi
    r11 = t153;

    // 0x1810fd155: xor r11, rax
    r11 = t154;

    // 0x1810fd15c: mov rax, r11
    rax = v5736;

    // 0x1810fd15f: sub rax, r9
    rax = t155;

    // 0x1810fd162: sub rax, r12
    rax = v5756;

    // 0x1810fd165: sub rax, r8
    rax = v5764;

    // 0x1810fd168: sub rax, r10
    rax = v5772;

    // 0x1810fd175: add rcx, rax
    rcx = t156;

    // 0x1810fd178: add r14, qword ptr [rbp - 0xc0]
    r14 = t157;

    // 0x1810fd17f: add r14, r10
    r14 = v5798;

    // 0x1810fd182: mov r9, rdx
    r9 = v5718;

    // 0x1810fd18d: add r14, rcx
    r14 = v5806;

    // 0x1810fd19a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3151;

    // 0x1810fd1a1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2831;

    // 0x1810fd1a8: sub rdx, rax
    rdx = t158;

    // 0x1810fd1b5: add rcx, rdx
    rcx = t159;

    // 0x1810fd1b8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4707;

    // 0x1810fd1bc: or rdi, qword ptr [rbp - 0x58]
    rdi = t160;

    // 0x1810fd1c4: mov r8, qword ptr [rbp - 0x10]
    r8 = v2818;

    // 0x1810fd1c8: mov r10, qword ptr [rbp - 0x40]
    r10 = v3119;

    // 0x1810fd1cc: sub r8, r10
    r8 = v5883;

    // 0x1810fd1cf: mov rsi, r9
    rsi = v5814;

    // 0x1810fd1d2: or rsi, qword ptr [rbp - 0x28]
    rsi = v5628;

    // 0x1810fd1da: mov r15, qword ptr [rbp - 0xc8]
    r15 = v5116;

    // 0x1810fd1e1: or rsi, r15
    rsi = v5915;

    // 0x1810fd1e4: mov r13, qword ptr [rbp - 0x38]
    r13 = v4737;

    // 0x1810fd1e8: mov r11, r13
    r11 = v5924;

    // 0x1810fd1eb: or r11, qword ptr [rbp - 0x20]
    r11 = t161;

    // 0x1810fd1ef: mov r9, qword ptr [rbp - 8]
    r9 = v5270;

    // 0x1810fd1f3: or r11, r9
    r11 = v5928;

    // 0x1810fd1f6: or r11, rsi
    r11 = v5937;

    // 0x1810fd1f9: mov r12, qword ptr [rbp - 0x18]
    r12 = v4454;

    // 0x1810fd1fd: or r11, r12
    r11 = v5944;

    // 0x1810fd204: imul r8, r11
    r8 = t162;

    // 0x1810fd208: add r8, r10
    r8 = v5971;

    // 0x1810fd20f: mov r8b, byte ptr [rbp - 0x70]
    r8 = t163;

    // 0x1810fd216: or rdi, qword ptr [rbp - 0x60]
    rdi = t164;

    // 0x1810fd21a: setne bl
    rbx = t165;

    // 0x1810fd21d: or bl, r8b
    rbx = t165;

    // 0x1810fd220: and bl, dl
    rbx = t166;

    // 0x1810fd222: movzx r8d, bl
    r8 = t167;

    // 0x1810fd226: or r8, r9
    r8 = v6028;

    // 0x1810fd229: or r8, rsi
    r8 = v6030;

    // 0x1810fd22c: imul r8, rcx
    r8 = t168;

    // 0x1810fd24b: mov r11, qword ptr [rbp - 0x78]
    r11 = v2972;

    // 0x1810fd24f: imul rdx, r11
    rdx = t169;

    // 0x1810fd253: sub rdx, r10
    rdx = v6073;

    // 0x1810fd25a: add rdx, r10
    rdx = v5885;

    // 0x1810fd25d: mov rbx, r9
    rbx = v5935;

    // 0x1810fd260: or rbx, r15
    rbx = v5915;

    // 0x1810fd271: mov r9, r11
    r9 = v6071;

    // 0x1810fd274: and r9, r10
    r9 = t170;

    // 0x1810fd277: add r9, r9
    r9 = t171;

    // 0x1810fd27a: lea rcx, [r11 + r10]
    rcx = t172;

    // 0x1810fd27e: mov rsi, rcx
    rsi = v6136;

    // 0x1810fd281: sub rcx, r9
    rcx = t173;

    // 0x1810fd28e: and rsi, rax
    rsi = t174;

    // 0x1810fd291: and rcx, rax
    rcx = t175;

    // 0x1810fd294: add r8, rdi
    r8 = t176;

    // 0x1810fd2a1: mov r9, r11
    r9 = v6071;

    // 0x1810fd2a4: imul r9, rdi
    r9 = t177;

    // 0x1810fd2a8: sub r9, rdx
    r9 = v6176;

    // 0x1810fd2ab: imul r9, r13
    r9 = v6180;

    // 0x1810fd2af: mov r13, rbx
    r13 = v6099;

    // 0x1810fd2b2: or r13, qword ptr [rbp - 0x20]
    r13 = v4790;

    // 0x1810fd2b6: mov r15, r11
    r15 = v6071;

    // 0x1810fd2b9: sub r15, rdx
    r15 = v6201;

    // 0x1810fd2bc: sub r15, r9
    r15 = t178;

    // 0x1810fd2bf: imul r15, r13
    r15 = t179;

    // 0x1810fd2c3: mov rbx, r11
    rbx = v6071;

    // 0x1810fd2c6: shr rbx, 0x27
    rbx = t180;

    // 0x1810fd2ca: mov r12, r11
    r12 = v6071;

    // 0x1810fd2cd: shr r12, 0x26
    r12 = t181;

    // 0x1810fd2d1: and r12d, 0x1d27c
    r12 = t182;

    // 0x1810fd2dd: seta al
    rax = t183;

    // 0x1810fd2e0: or eax, r12d
    rax = t184;

    // 0x1810fd2f0: lea rsi, [rsi + r14 - 0x25cd]
    rsi = t185;

    // 0x1810fd2fc: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2673;

    // 0x1810fd306: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5975;

    // 0x1810fd30e: adc ebx, 0
    rbx = t186;

    // 0x1810fd315: sub ebx, eax
    rbx = t187;

    // 0x1810fd317: add ebx, 0xe93e
    rbx = t188;

    // 0x1810fd31d: shl rbx, 0x27
    rbx = t189;

    // 0x1810fd321: or rbx, rcx
    rbx = t190;

    // 0x1810fd324: mov rcx, rbx
    rcx = v6368;

    // 0x1810fd327: imul rbx, rdi
    rbx = t191;

    // 0x1810fd32b: sub rcx, rdx
    rcx = v6375;

    // 0x1810fd32e: sub rcx, r9
    rcx = t192;

    // 0x1810fd331: sub rbx, rdx
    rbx = v6377;

    // 0x1810fd334: sub rbx, r9
    rbx = t193;

    // 0x1810fd337: add r9, rdx
    r9 = v6188;

    // 0x1810fd33a: sub rcx, r15
    rcx = t194;

    // 0x1810fd33d: sub rbx, r15
    rbx = t195;

    // 0x1810fd340: add r9, r15
    r9 = t196;

    // 0x1810fd343: mov r11, qword ptr [rbp - 0x28]
    r11 = v5628;

    // 0x1810fd34b: sub rbx, rcx
    rbx = v6429;

    // 0x1810fd34e: add r9, rcx
    r9 = v6437;

    // 0x1810fd351: mov r15, qword ptr [rbp - 0x30]
    r15 = v5718;

    // 0x1810fd359: add r9, rbx
    r9 = v6459;

    // 0x1810fd36a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3151;

    // 0x1810fd388: mov r10, qword ptr [rbp - 0x80]
    r10 = v2985;

    // 0x1810fd38c: mov rcx, r10
    rcx = v6515;

    // 0x1810fd38f: imul rcx, rsi
    rcx = t197;

    // 0x1810fd393: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3908;

    // 0x1810fd39a: lea rdx, [r8 + rbx]
    rdx = t198;

    // 0x1810fd39e: imul rbx, rsi
    rbx = t199;

    // 0x1810fd3ac: imul r9, r10
    r9 = t200;

    // 0x1810fd3b0: add r9, r8
    r9 = t201;

    // 0x1810fd3b8: add rcx, r8
    rcx = t202;

    // 0x1810fd3bb: sub rcx, r9
    rcx = v6549;

    // 0x1810fd3be: add rbx, r8
    rbx = t203;

    // 0x1810fd3c1: lea rsi, [r8 + r10]
    rsi = t204;

    // 0x1810fd3c5: sub rsi, r9
    rsi = v6573;

    // 0x1810fd3c8: sub rdx, r9
    rdx = v6525;

    // 0x1810fd3cb: sub rbx, r9
    rbx = v6565;

    // 0x1810fd3ce: mov r8, rbx
    r8 = v6591;

    // 0x1810fd3d1: add r9, rax
    r9 = v6496;

    // 0x1810fd3d4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4737;

    // 0x1810fd3d8: imul rcx, rbx
    rcx = v6557;

    // 0x1810fd3dc: sub rsi, rcx
    rsi = t205;

    // 0x1810fd3df: sub rdx, rcx
    rdx = t206;

    // 0x1810fd3e2: sub r8, rcx
    r8 = t207;

    // 0x1810fd3e5: add r9, rcx
    r9 = t208;

    // 0x1810fd3ec: imul rsi, r13
    rsi = t209;

    // 0x1810fd3f0: sub rdx, rsi
    rdx = t210;

    // 0x1810fd3f3: mov rcx, r8
    rcx = v6631;

    // 0x1810fd3f6: sub rcx, rsi
    rcx = t211;

    // 0x1810fd3f9: add r9, rsi
    r9 = t212;

    // 0x1810fd400: sub rcx, rdx
    rcx = v6672;

    // 0x1810fd403: add r9, rdx
    r9 = v6680;

    // 0x1810fd410: add rax, r9
    rax = t213;

    // 0x1810fd413: mov r9, r15
    r9 = v6467;

    // 0x1810fd41a: add rax, rcx
    rax = v6710;

    // 0x1810fd41d: mov r10, r14
    r10 = v6297;

    // 0x1810fd427: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2998;

    // 0x1810fd42e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3104;

    // 0x1810fd435: sub rdx, rcx
    rdx = t214;

    // 0x1810fd438: mov r15, qword ptr [rbp - 8]
    r15 = v6099;

    // 0x1810fd440: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3024;

    // 0x1810fd447: mov rax, rdi
    rax = v6763;

    // 0x1810fd44a: sub rax, rcx
    rax = t215;

    // 0x1810fd44d: add rcx, rdx
    rcx = v6745;

    // 0x1810fd450: sub rax, rdx
    rax = v6767;

    // 0x1810fd453: mov r14, qword ptr [rbp - 0x50]
    r14 = v5897;

    // 0x1810fd45b: add rax, rcx
    rax = v6775;

    // 0x1810fd46f: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3011;

    // 0x1810fd476: imul rcx, r8
    rcx = t216;

    // 0x1810fd47a: mov rdx, rbx
    rdx = v6609;

    // 0x1810fd47d: imul rdx, r8
    rdx = v6818;

    // 0x1810fd48b: imul rax, rdx
    rax = t217;

    // 0x1810fd48f: add rax, rcx
    rax = t218;

    // 0x1810fd49c: imul rsi, rdx
    rsi = t219;

    // 0x1810fd4ae: imul rcx, r8
    rcx = t220;

    // 0x1810fd4b2: imul r8, rdx
    r8 = t221;

    // 0x1810fd4b6: add rcx, rsi
    rcx = t222;

    // 0x1810fd4b9: add r8, rsi
    r8 = t223;

    // 0x1810fd4bc: mov edx, dword ptr [rbp - 0xa8]
    rdx = t224;

    // 0x1810fd4cc: imul rsi, rdx
    rsi = t225;

    // 0x1810fd4d0: add rdx, r8
    rdx = t226;

    // 0x1810fd4d3: add rsi, r8
    rsi = t227;

    // 0x1810fd4d6: imul rcx, r13
    rcx = t228;

    // 0x1810fd4da: add rax, rcx
    rax = t229;

    // 0x1810fd4dd: sub rdx, rcx
    rdx = t230;

    // 0x1810fd4e0: sub rsi, rcx
    rsi = t231;

    // 0x1810fd4e7: add rax, rdx
    rax = v6907;

    // 0x1810fd4ea: sub rsi, rdx
    rsi = v6923;

    // 0x1810fd4f1: mov r13, r9
    r13 = v6718;

    // 0x1810fd4f4: add rsi, rax
    rsi = v6935;

    // 0x1810fd508: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3065;

    // 0x1810fd50f: mov rax, rcx
    rax = v6978;

    // 0x1810fd512: imul rax, r9
    rax = t232;

    // 0x1810fd516: mov rdx, rdi
    rdx = v6763;

    // 0x1810fd519: add rdx, rax
    rdx = t233;

    // 0x1810fd51c: imul rdx, qword ptr [rbp - 0x58]
    rdx = t234;

    // 0x1810fd52b: imul r8, rcx
    r8 = t235;

    // 0x1810fd52f: add rdx, r8
    rdx = t236;

    // 0x1810fd539: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2985;

    // 0x1810fd53d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3037;

    // 0x1810fd544: sub rdx, rsi
    rdx = t237;

    // 0x1810fd54b: add rdx, rsi
    rdx = v7027;

    // 0x1810fd555: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3052;

    // 0x1810fd55c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2972;

    // 0x1810fd560: sub rsi, rdx
    rsi = t238;

    // 0x1810fd567: add rsi, rdx
    rsi = v7060;

    // 0x1810fd571: xor rdx, rcx
    rdx = t239;

    // 0x1810fd577: imul r9, rcx
    r9 = t240;

    // 0x1810fd585: imul rcx, rdx
    rcx = t241;

    // 0x1810fd589: add rcx, rax
    rcx = t242;

    // 0x1810fd58c: imul rcx, rbx
    rcx = v7119;

    // 0x1810fd590: sub rax, rcx
    rax = t243;

    // 0x1810fd593: add rdx, rax
    rdx = t244;

    // 0x1810fd596: imul rdx, qword ptr [rbp - 0x20]
    rdx = t245;

    // 0x1810fd59b: add rcx, rdx
    rcx = t246;

    // 0x1810fd59e: add r8, rcx
    r8 = t247;

    // 0x1810fd5a1: sub r9, rcx
    r9 = t248;

    // 0x1810fd5a4: sub rax, rdx
    rax = t249;

    // 0x1810fd5ab: add r8, r9
    r8 = v7159;

    // 0x1810fd5ae: sub rax, r9
    rax = v7175;

    // 0x1810fd5cb: add rdx, rax
    rdx = t250;

    // 0x1810fd5d2: add r8, rdx
    r8 = v7187;

    // 0x1810fd5d5: sub rax, rdx
    rax = v7195;

    // 0x1810fd5e2: add rcx, rax
    rcx = t251;

    // 0x1810fd5e9: add rcx, r8
    rcx = v7234;

    // 0x1810fd5f3: mov r12, r10
    r12 = v6732;

    // 0x1810fd600: mov r11, qword ptr [rbp - 0x88]
    r11 = v3091;

    // 0x1810fd607: imul r11, rdx
    r11 = t252;

    // 0x1810fd615: add r9, r11
    r9 = t253;

    // 0x1810fd618: imul r9, rbx
    r9 = v7295;

    // 0x1810fd61c: mov r15, r13
    r15 = v6955;

    // 0x1810fd61f: mov r8, r13
    r8 = v6955;

    // 0x1810fd622: or r15, rbx
    r15 = v6609;

    // 0x1810fd63e: add rax, r14
    rax = v7324;

    // 0x1810fd641: imul rax, rbx
    rax = v7326;

    // 0x1810fd649: mov rcx, rbx
    rcx = v6609;

    // 0x1810fd656: mov r13, qword ptr [rbp - 0x110]
    r13 = v3078;

    // 0x1810fd673: add r10, rsi
    r10 = v7355;

    // 0x1810fd696: add rbx, rsi
    rbx = v7379;

    // 0x1810fd6a2: mov rax, qword ptr [rbp - 0xb0]
    rax = v3672;

    // 0x1810fd6a9: add rax, r13
    rax = v7407;

    // 0x1810fd6b6: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2844;

    // 0x1810fd6c1: add rcx, r13
    rcx = v7421;

    // 0x1810fd6c4: add rax, rsi
    rax = v7409;

    // 0x1810fd6c7: add rcx, rsi
    rcx = v7425;

    // 0x1810fd6ca: add r10, rbx
    r10 = v7399;

    // 0x1810fd6cd: sub rax, rbx
    rax = v7433;

    // 0x1810fd6d0: sub rcx, rbx
    rcx = v7441;

    // 0x1810fd6d3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5628;

    // 0x1810fd6db: add r10, rax
    r10 = v7475;

    // 0x1810fd6de: sub rcx, rax
    rcx = v7465;

    // 0x1810fd6f2: add rsi, r10
    rsi = v7479;

    // 0x1810fd6f5: mov r8, r12
    r8 = v7283;

    // 0x1810fd70a: mov rax, qword ptr [rbp - 0x88]
    rax = v3091;

    // 0x1810fd711: imul rcx, rax
    rcx = t254;

    // 0x1810fd718: imul rdx, rax
    rdx = t255;

    // 0x1810fd71c: sub r11, r9
    r11 = t256;

    // 0x1810fd71f: mov rax, qword ptr [rbp - 0x70]
    rax = v6050;

    // 0x1810fd723: add rax, r11
    rax = t257;

    // 0x1810fd726: mov r13, qword ptr [rbp - 0x20]
    r13 = v4790;

    // 0x1810fd72a: imul rax, r13
    rax = t258;

    // 0x1810fd72e: add r9, rax
    r9 = t259;

    // 0x1810fd731: add rcx, r9
    rcx = t260;

    // 0x1810fd734: sub rdx, r9
    rdx = t261;

    // 0x1810fd745: mov r12, qword ptr [rbp - 8]
    r12 = v6099;

    // 0x1810fd750: add rsi, r11
    rsi = t262;

    // 0x1810fd753: sub rsi, rax
    rsi = t263;

    // 0x1810fd756: sub rsi, rdx
    rsi = v7628;

    // 0x1810fd763: add r9, rsi
    r9 = t264;

    // 0x1810fd774: add rsi, r11
    rsi = t265;

    // 0x1810fd777: sub rsi, rax
    rsi = t266;

    // 0x1810fd77a: add rcx, rdx
    rcx = v7581;

    // 0x1810fd77d: sub rsi, rdx
    rsi = v7668;

    // 0x1810fd784: add rcx, r9
    rcx = v7676;

    // 0x1810fd787: sub rsi, r9
    rsi = v7684;

    // 0x1810fd794: add rdx, rsi
    rdx = t267;

    // 0x1810fd797: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5718;

    // 0x1810fd79f: add rdx, rcx
    rdx = v7696;

    // 0x1810fd7a9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2805;

    // 0x1810fd7b0: mov rax, qword ptr [rbp - 0x100]
    rax = v4205;

    // 0x1810fd7c7: imul r15, rcx
    r15 = v7761;

    // 0x1810fd7ec: add rcx, qword ptr [rbp - 0x68]
    rcx = t268;

    // 0x1810fd801: mov rax, rdi
    rax = v7722;

    // 0x1810fd804: add rdx, rcx
    rdx = v7814;

    // 0x1810fd80e: mov rdi, r8
    rdi = v7517;

    // 0x1810fd820: mov r11, qword ptr [rbp - 0x10]
    r11 = v7334;

    // 0x1810fd834: imul rdx, r13
    rdx = t269;

    // 0x1810fd838: sub r14, rdx
    r14 = t270;

    // 0x1810fd845: add rsi, r14
    rsi = t271;

    // 0x1810fd84c: sub r14, rsi
    r14 = v7879;

    // 0x1810fd859: add r8, r14
    r8 = t272;

    // 0x1810fd860: sub r14, r8
    r14 = v7901;

    // 0x1810fd86d: add r14, r9
    r14 = t273;

    // 0x1810fd874: add rcx, qword ptr [rbp - 0xb8]
    rcx = v2939;

    // 0x1810fd87e: add rcx, rdx
    rcx = t274;

    // 0x1810fd881: add rcx, rsi
    rcx = v7961;

    // 0x1810fd884: add rcx, r8
    rcx = v7969;

    // 0x1810fd887: add rcx, r14
    rcx = v7977;

    // 0x1810fd894: add rax, rcx
    rax = t275;

    // 0x1810fd897: add rax, qword ptr [rbp - 0x40]
    rax = t276;

    // 0x1810fd89b: mov r12, rdi
    r12 = v7847;

    // 0x1810fd8a5: pop rbp
    rbp = v2057;

    // 0x1810fc739: mov rbp, rsp
    rbp = v8026;

    // 0x1810fc743: mov rax, qword ptr [r12]
    rax = v6284;

    // 0x1810fc74e: mov rax, qword ptr [r12 + 8]
    rax = v6310;

    // 0x1810fc757: mov rax, qword ptr [r12 + 0x38]
    rax = v6164;

    // 0x1810fc763: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1810fc76b: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v7828;

    // 0x1810fc7a8: mov r9, rsi
    r9 = v8133;

    // 0x1810fc7b6: mov rcx, rdx
    rcx = v8148;

    // 0x1810fc7b9: mov r15, rdx
    r15 = v8148;

    // 0x1810fc7bf: mov rdx, rcx
    rdx = v8154;

    // 0x1810fc7d2: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1810fc7e5: add rax, rsi
    rax = v8199;

    // 0x1810fc7e8: mov rdx, qword ptr [r12 + 0x78]
    rdx = v6473;

    // 0x1810fc7f1: mov rdx, qword ptr [r12 + 0x80]
    rdx = v6724;

    // 0x1810fc7fd: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v6797;

    // 0x1810fc80c: mov r10, qword ptr [r12 + 0xb8]
    r10 = v6957;

    // 0x1810fc81b: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v7006;

    // 0x1810fc82a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7041;

    // 0x1810fc841: mov rsi, qword ptr [r12 + 0x120]
    rsi = v7076;

    // 0x1810fc850: mov r14, qword ptr [r12 + 0x138]
    r14 = v7264;

    // 0x1810fc85f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v7509;

    // 0x1810fc86e: mov rsi, qword ptr [r12 + 0x178]
    rsi = v7728;

    // 0x1810fc87d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7783;

    // 0x1810fc8b8: mov r9, rdi
    r9 = v8089;

    // 0x1810fc8c3: mov rax, rcx
    rax = v8154;

    // 0x1810fc8df: imul rdi, rax
    rdi = v8414;

    // 0x1810fc921: mov r11, r13
    r11 = v8087;

    // 0x1810fc9bb: mov rdi, r15
    rdi = v8152;

    // 0x1810fc9db: mov r10, rsi
    r10 = v8708;

    // 0x1810fca60: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8182;

    // 0x1810fca7a: mov rdi, rdx
    rdi = v8858;

    // 0x1810fcacf: imul rdx, rax
    rdx = v8963;

    // 0x1810fcafd: add rsi, rcx
    rsi = v9018;

    // 0x1810fcb24: mov rbx, r8
    rbx = v8507;

    // 0x1810fcb31: mov r13, qword ptr [rbp - 0x80]
    r13 = v8228;

    // 0x1810fcb35: mov rax, r13
    rax = v9099;

    // 0x1810fcb38: and rax, rdx
    rax = t277;

    // 0x1810fcb3b: lea rcx, [r13 + 0x998]
    rcx = t278;

    // 0x1810fcb42: and rcx, rdx
    rcx = t279;

    // 0x1810fcb45: shr r13, 0x27
    r13 = t280;

    // 0x1810fcb4c: adc r13d, 0
    r13 = t281;

    // 0x1810fcb50: shl r13, 0x27
    r13 = t282;

    // 0x1810fcb54: or r13, rcx
    r13 = t283;

    // 0x1810fcb68: mov r8, qword ptr [rbp - 0x40]
    r8 = v8362;

    // 0x1810fcb6c: mov rsi, r8
    rsi = v9170;

    // 0x1810fcb6f: xor rsi, r10
    rsi = v9168;

    // 0x1810fcb76: mov rcx, rsi
    rcx = v9181;

    // 0x1810fcb7d: mov rdi, rsi
    rdi = v9181;

    // 0x1810fcb91: mov rdx, r8
    rdx = v9170;

    // 0x1810fcb94: xor rdx, r9
    rdx = v9210;

    // 0x1810fcb9b: mov rcx, rdx
    rcx = v9221;

    // 0x1810fcba2: mov rax, rdx
    rax = v9221;

    // 0x1810fcbba: mov r9, rax
    r9 = v9268;

    // 0x1810fcbc7: mov rsi, r8
    rsi = v9170;

    // 0x1810fcbca: xor rsi, rax
    rsi = v9274;

    // 0x1810fcbd1: mov rcx, rsi
    rcx = v9285;

    // 0x1810fcbd8: mov rdx, rsi
    rdx = v9285;

    // 0x1810fcbf6: mov rsi, r8
    rsi = v9170;

    // 0x1810fcbf9: mov r10, r8
    r10 = v9170;

    // 0x1810fcbfc: xor rsi, rax
    rsi = v9332;

    // 0x1810fcc03: mov rcx, rsi
    rcx = v9345;

    // 0x1810fcc0a: mov r8, rsi
    r8 = v9345;

    // 0x1810fcc38: mov rsi, r13
    rsi = v9150;

    // 0x1810fcc3b: mov r8, qword ptr [rbp - 0x88]
    r8 = v8334;

    // 0x1810fcc42: sub rsi, r8
    rsi = t284;

    // 0x1810fcc45: mov r13, rbx
    r13 = v9095;

    // 0x1810fcc4c: add rsi, r8
    rsi = v9412;

    // 0x1810fcc6f: mov rax, qword ptr [rbp - 0xa0]
    rax = v8295;

    // 0x1810fcc7d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9049;

    // 0x1810fcc85: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8061;

    // 0x1810fcc91: mov rax, qword ptr [rbp - 0x98]
    rax = v8280;

    // 0x1810fcc9c: mov r14, rcx
    r14 = v9491;

    // 0x1810fccac: mov r8, r10
    r8 = v9336;

    // 0x1810fccaf: xor r8, rax
    r8 = v9547;

    // 0x1810fccb6: mov rcx, r8
    rcx = v9558;

    // 0x1810fccbd: mov r9, r8
    r9 = v9558;

    // 0x1810fccc7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8810;

    // 0x1810fcceb: mov r10, rcx
    r10 = v9635;

    // 0x1810fccf8: mov r9, rsi
    r9 = v9506;

    // 0x1810fccfb: mov r8, rsi
    r8 = v9506;

    // 0x1810fccfe: xor r8, rax
    r8 = t285;

    // 0x1810fcd01: imul r8, rax
    r8 = t286;

    // 0x1810fcd05: mov rcx, r8
    rcx = v9652;

    // 0x1810fcd08: shr rcx, 0x3c
    rcx = t287;

    // 0x1810fcd0c: mov rdi, r8
    rdi = v9652;

    // 0x1810fcd0f: shr rdi, 0x20
    rdi = t288;

    // 0x1810fcd13: shr rdi, cl
    rdi = t289;

    // 0x1810fcd16: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8914;

    // 0x1810fcd1d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9080;

    // 0x1810fcd28: mov r11, r10
    r11 = v9696;

    // 0x1810fcd2f: xor rdi, r8
    rdi = t290;

    // 0x1810fcd32: imul rdi, rax
    rdi = t291;

    // 0x1810fcd40: mov r8, r9
    r8 = v9641;

    // 0x1810fcd43: mov r10, r9
    r10 = v9641;

    // 0x1810fcd46: xor r8, rdx
    r8 = t292;

    // 0x1810fcd49: imul r8, rdx
    r8 = t293;

    // 0x1810fcd4d: mov rcx, r8
    rcx = v9740;

    // 0x1810fcd50: shr rcx, 0x3c
    rcx = t294;

    // 0x1810fcd54: mov rax, r8
    rax = v9740;

    // 0x1810fcd57: shr rax, 0x20
    rax = t295;

    // 0x1810fcd5b: shr rax, cl
    rax = t296;

    // 0x1810fcd5e: xor rax, r8
    rax = t297;

    // 0x1810fcd61: imul rax, rdx
    rax = t298;

    // 0x1810fcd65: xor rdi, rax
    rdi = t299;

    // 0x1810fcd72: xor r9, r8
    r9 = t300;

    // 0x1810fcd75: imul r9, r8
    r9 = t301;

    // 0x1810fcd79: mov rcx, r9
    rcx = v9796;

    // 0x1810fcd7c: shr rcx, 0x3c
    rcx = t302;

    // 0x1810fcd80: mov rdx, r9
    rdx = v9796;

    // 0x1810fcd83: shr rdx, 0x20
    rdx = t303;

    // 0x1810fcd87: shr rdx, cl
    rdx = t304;

    // 0x1810fcd94: xor rcx, rdi
    rcx = t305;

    // 0x1810fcd97: mov rsi, rcx
    rsi = v9827;

    // 0x1810fcd9e: xor rdx, r9
    rdx = t306;

    // 0x1810fcda1: imul rdx, r8
    rdx = t307;

    // 0x1810fcda5: xor rdx, rax
    rdx = t308;

    // 0x1810fcdb2: mov r8, r10
    r8 = v9731;

    // 0x1810fcdb5: mov r15, r10
    r15 = v9731;

    // 0x1810fcdb8: xor r8, rdi
    r8 = t309;

    // 0x1810fcdbb: imul r8, rdi
    r8 = t310;

    // 0x1810fcdbf: mov rcx, r8
    rcx = v9878;

    // 0x1810fcdc2: shr rcx, 0x3c
    rcx = t311;

    // 0x1810fcdc6: mov r10, r8
    r10 = v9878;

    // 0x1810fcdc9: shr r10, 0x20
    r10 = t312;

    // 0x1810fcdcd: shr r10, cl
    r10 = t313;

    // 0x1810fcdda: xor rcx, rdx
    rcx = t314;

    // 0x1810fcddd: mov r9, rcx
    r9 = v9909;

    // 0x1810fcde4: xor r10, r8
    r10 = t315;

    // 0x1810fcde7: imul r10, rdi
    r10 = t316;

    // 0x1810fcdeb: xor r10, rax
    r10 = t317;

    // 0x1810fcdf8: xor rcx, r10
    rcx = t318;

    // 0x1810fcdfb: mov r8, rcx
    r8 = v9949;

    // 0x1810fce06: mov r14, qword ptr [rbp - 0x48]
    r14 = v8394;

    // 0x1810fce0d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8133;

    // 0x1810fce21: sub rdx, rbx
    rdx = v9997;

    // 0x1810fce28: mov rcx, r9
    rcx = v9916;

    // 0x1810fce2b: or rcx, rsi
    rcx = t319;

    // 0x1810fce2e: or rcx, r8
    rcx = t320;

    // 0x1810fce36: sete cl
    rcx = t321;

    // 0x1810fce3b: mov rsi, rcx
    rsi = v10031;

    // 0x1810fce4c: mov r8, r15
    r8 = v9869;

    // 0x1810fce4f: xor r8, rdi
    r8 = t322;

    // 0x1810fce52: imul r8, rdi
    r8 = t323;

    // 0x1810fce56: mov rcx, r8
    rcx = v10062;

    // 0x1810fce59: shr rcx, 0x3c
    rcx = t324;

    // 0x1810fce5d: mov r10, r8
    r10 = v10062;

    // 0x1810fce60: shr r10, 0x20
    r10 = t325;

    // 0x1810fce64: shr r10, cl
    r10 = t326;

    // 0x1810fce67: xor r10, r8
    r10 = t327;

    // 0x1810fce6a: imul r10, rdi
    r10 = t328;

    // 0x1810fce6e: xor r10, rax
    r10 = t329;

    // 0x1810fce71: add rdx, rbx
    rdx = v9969;

    // 0x1810fce74: sub r10, rdx
    r10 = v10102;

    // 0x1810fce81: add r9, r10
    r9 = t330;

    // 0x1810fce88: add r9, rdx
    r9 = v10109;

    // 0x1810fce95: mov rax, qword ptr [rbp - 0x90]
    rax = v8308;

    // 0x1810fce9c: mov rdi, rax
    rdi = v10149;

    // 0x1810fce9f: xor rdi, rsi
    rdi = t331;

    // 0x1810fcea2: imul rdi, rsi
    rdi = t332;

    // 0x1810fcea6: mov rcx, rdi
    rcx = v10160;

    // 0x1810fcea9: shr rcx, 0x3c
    rcx = t333;

    // 0x1810fcead: mov rdx, rdi
    rdx = v10160;

    // 0x1810fceb0: shr rdx, 0x20
    rdx = t334;

    // 0x1810fceb4: shr rdx, cl
    rdx = t335;

    // 0x1810fcec1: mov r10, rax
    r10 = v10149;

    // 0x1810fcec4: mov r11, rax
    r11 = v10149;

    // 0x1810fcec7: xor r10, r8
    r10 = t336;

    // 0x1810fceca: imul r10, r8
    r10 = t337;

    // 0x1810fcece: mov rcx, r10
    rcx = v10202;

    // 0x1810fced1: shr rcx, 0x3c
    rcx = t338;

    // 0x1810fced5: mov rax, r10
    rax = v10202;

    // 0x1810fced8: shr rax, 0x20
    rax = t339;

    // 0x1810fcedc: shr rax, cl
    rax = t340;

    // 0x1810fcedf: xor rdx, rdi
    rdx = t341;

    // 0x1810fcee2: imul rdx, rsi
    rdx = t342;

    // 0x1810fcee6: xor rax, r10
    rax = t343;

    // 0x1810fcee9: imul rax, r8
    rax = t344;

    // 0x1810fceed: xor rdx, rax
    rdx = t345;

    // 0x1810fcefa: xor rsi, rdx
    rsi = t346;

    // 0x1810fcf07: mov rdi, r11
    rdi = v10193;

    // 0x1810fcf0a: xor rdi, rdx
    rdi = t347;

    // 0x1810fcf0d: imul rdi, rdx
    rdi = t348;

    // 0x1810fcf11: mov rcx, rdi
    rcx = v10280;

    // 0x1810fcf14: shr rcx, 0x3c
    rcx = t349;

    // 0x1810fcf18: mov r8, rdi
    r8 = v10280;

    // 0x1810fcf1b: shr r8, 0x20
    r8 = t350;

    // 0x1810fcf1f: shr r8, cl
    r8 = t351;

    // 0x1810fcf22: xor r8, rdi
    r8 = t352;

    // 0x1810fcf25: imul r8, rdx
    r8 = t353;

    // 0x1810fcf29: xor r8, rax
    r8 = t354;

    // 0x1810fcf36: xor rcx, r8
    rcx = t355;

    // 0x1810fcf4b: sub r12, r9
    r12 = v10347;

    // 0x1810fcf5c: or rcx, rsi
    rcx = t356;

    // 0x1810fcf5f: sete dil
    rdi = t357;

    // 0x1810fcf6d: mov r8, r11
    r8 = v10193;

    // 0x1810fcf70: xor r8, rsi
    r8 = t358;

    // 0x1810fcf73: imul r8, rsi
    r8 = t359;

    // 0x1810fcf77: mov rcx, r8
    rcx = v10394;

    // 0x1810fcf7a: shr rcx, 0x3c
    rcx = t360;

    // 0x1810fcf7e: mov r10, r8
    r10 = v10394;

    // 0x1810fcf81: shr r10, 0x20
    r10 = t361;

    // 0x1810fcf85: shr r10, cl
    r10 = t362;

    // 0x1810fcf88: xor r10, r8
    r10 = t363;

    // 0x1810fcf8b: imul r10, rsi
    r10 = t364;

    // 0x1810fcf92: xor r10, rax
    r10 = t365;

    // 0x1810fcfa4: sete sil
    rsi = t366;

    // 0x1810fcfa8: mov rdx, rsi
    rdx = v10465;

    // 0x1810fcfb5: mov r10, r11
    r10 = v10193;

    // 0x1810fcfb8: xor r10, r8
    r10 = t367;

    // 0x1810fcfbb: imul r10, r8
    r10 = t368;

    // 0x1810fcfbf: mov rcx, r10
    rcx = v10480;

    // 0x1810fcfc2: shr rcx, 0x3c
    rcx = t369;

    // 0x1810fcfc6: mov rsi, r10
    rsi = v10480;

    // 0x1810fcfc9: shr rsi, 0x20
    rsi = t370;

    // 0x1810fcfcd: shr rsi, cl
    rsi = t371;

    // 0x1810fcfda: xor rsi, r10
    rsi = t372;

    // 0x1810fcfdd: imul rsi, r8
    rsi = t373;

    // 0x1810fcfe1: xor rsi, rax
    rsi = t374;

    // 0x1810fcfe4: sub rsi, r9
    rsi = v10540;

    // 0x1810fcfe7: sub rsi, r12
    rsi = v10547;

    // 0x1810fcff4: mov r15, qword ptr [rbp - 0x78]
    r15 = v8215;

    // 0x1810fcff8: mov r10, r15
    r10 = v10565;

    // 0x1810fcffb: xor r10, rdi
    r10 = t375;

    // 0x1810fcffe: imul r10, rdi
    r10 = t376;

    // 0x1810fd002: mov rcx, r10
    rcx = v10576;

    // 0x1810fd005: shr rcx, 0x3c
    rcx = t377;

    // 0x1810fd009: mov rax, r10
    rax = v10576;

    // 0x1810fd00c: shr rax, 0x20
    rax = t378;

    // 0x1810fd010: shr rax, cl
    rax = t379;

    // 0x1810fd01d: add r8, rsi
    r8 = t380;

    // 0x1810fd020: xor rax, r10
    rax = t381;

    // 0x1810fd023: imul rax, rdi
    rax = t382;

    // 0x1810fd031: mov rdi, r15
    rdi = v10565;

    // 0x1810fd034: xor rdi, rsi
    rdi = t383;

    // 0x1810fd037: imul rdi, rsi
    rdi = t384;

    // 0x1810fd03b: mov rcx, rdi
    rcx = v10637;

    // 0x1810fd03e: shr rcx, 0x3c
    rcx = t385;

    // 0x1810fd042: mov r10, rdi
    r10 = v10637;

    // 0x1810fd045: shr r10, 0x20
    r10 = t386;

    // 0x1810fd049: shr r10, cl
    r10 = t387;

    // 0x1810fd04c: xor r10, rdi
    r10 = t388;

    // 0x1810fd04f: imul r10, rsi
    r10 = t389;

    // 0x1810fd053: xor r10, rax
    r10 = t390;

    // 0x1810fd060: xor rsi, r10
    rsi = t391;

    // 0x1810fd06d: mov r11, r15
    r11 = v10565;

    // 0x1810fd070: xor r11, r10
    r11 = t392;

    // 0x1810fd073: imul r11, r10
    r11 = t393;

    // 0x1810fd077: mov rcx, r11
    rcx = v10704;

    // 0x1810fd07a: shr rcx, 0x3c
    rcx = t394;

    // 0x1810fd07e: mov rdi, r11
    rdi = v10704;

    // 0x1810fd081: shr rdi, 0x20
    rdi = t395;

    // 0x1810fd085: shr rdi, cl
    rdi = t396;

    // 0x1810fd088: xor rdi, r11
    rdi = t397;

    // 0x1810fd08b: imul rdi, r10
    rdi = t398;

    // 0x1810fd08f: xor rdi, rax
    rdi = t399;

    // 0x1810fd09c: mov r11, r15
    r11 = v10565;

    // 0x1810fd09f: xor r11, r10
    r11 = t400;

    // 0x1810fd0a2: imul r11, r10
    r11 = t401;

    // 0x1810fd0a6: mov rcx, r11
    rcx = v10762;

    // 0x1810fd0a9: shr rcx, 0x3c
    rcx = t402;

    // 0x1810fd0ad: mov rbx, r11
    rbx = v10762;

    // 0x1810fd0b0: shr rbx, 0x20
    rbx = t403;

    // 0x1810fd0b4: shr rbx, cl
    rbx = t404;

    // 0x1810fd0c1: xor rcx, rdi
    rcx = t405;

    // 0x1810fd0c4: or rcx, rsi
    rcx = t406;

    // 0x1810fd0c7: xor rbx, r11
    rbx = t407;

    // 0x1810fd0ca: imul rbx, r10
    rbx = t408;

    // 0x1810fd0ce: xor rbx, rax
    rbx = t409;

    // 0x1810fd0db: xor rsi, rbx
    rsi = t410;

    // 0x1810fd0e2: mov rdi, r13
    rdi = v9422;

    // 0x1810fd0ee: add r14, r9
    r14 = v10139;

    // 0x1810fd0fb: sub r10, r14
    r10 = v10859;

    // 0x1810fd10b: or rsi, rcx
    rsi = t411;

    // 0x1810fd10e: sete dl
    rdx = t412;

    // 0x1810fd11b: mov rbx, r15
    rbx = v10565;

    // 0x1810fd11e: xor rbx, rsi
    rbx = t413;

    // 0x1810fd121: imul rbx, rsi
    rbx = t414;

    // 0x1810fd125: mov rcx, rbx
    rcx = v10913;

    // 0x1810fd128: shr rcx, 0x3c
    rcx = t415;

    // 0x1810fd12c: mov r11, rbx
    r11 = v10913;

    // 0x1810fd12f: shr r11, 0x20
    r11 = t416;

    // 0x1810fd133: shr r11, cl
    r11 = t417;

    // 0x1810fd140: mov r13, qword ptr [rbp - 0x30]
    r13 = v9030;

    // 0x1810fd144: mov r15, qword ptr [rbp - 0x68]
    r15 = v9428;

    // 0x1810fd14e: xor r11, rbx
    r11 = t418;

    // 0x1810fd151: imul r11, rsi
    r11 = t419;

    // 0x1810fd155: xor r11, rax
    r11 = t420;

    // 0x1810fd15c: mov rax, r11
    rax = v10977;

    // 0x1810fd15f: sub rax, r9
    rax = v10995;

    // 0x1810fd162: sub rax, r12
    rax = v10997;

    // 0x1810fd165: sub rax, r8
    rax = v11005;

    // 0x1810fd168: sub rax, r10
    rax = v11013;

    // 0x1810fd175: add rcx, rax
    rcx = t421;

    // 0x1810fd178: add r14, qword ptr [rbp - 0xc0]
    r14 = v8048;

    // 0x1810fd17f: add r14, r10
    r14 = v11039;

    // 0x1810fd182: mov r9, rdx
    r9 = v10959;

    // 0x1810fd18d: add r14, rcx
    r14 = v11047;

    // 0x1810fd19a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8394;

    // 0x1810fd1a1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8074;

    // 0x1810fd1a8: sub rdx, rax
    rdx = t422;

    // 0x1810fd1b5: add rcx, rdx
    rcx = t423;

    // 0x1810fd1b8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9949;

    // 0x1810fd1bc: or rdi, qword ptr [rbp - 0x58]
    rdi = t424;

    // 0x1810fd1c4: mov r8, qword ptr [rbp - 0x10]
    r8 = v8061;

    // 0x1810fd1c8: mov r10, qword ptr [rbp - 0x40]
    r10 = v8362;

    // 0x1810fd1cc: sub r8, r10
    r8 = v11124;

    // 0x1810fd1cf: mov rsi, r9
    rsi = v11055;

    // 0x1810fd1d2: or rsi, qword ptr [rbp - 0x28]
    rsi = v10869;

    // 0x1810fd1da: mov r15, qword ptr [rbp - 0xc8]
    r15 = v10357;

    // 0x1810fd1e1: or rsi, r15
    rsi = v11156;

    // 0x1810fd1e4: mov r13, qword ptr [rbp - 0x38]
    r13 = v9979;

    // 0x1810fd1e8: mov r11, r13
    r11 = v11165;

    // 0x1810fd1eb: or r11, qword ptr [rbp - 0x20]
    r11 = v10031;

    // 0x1810fd1ef: mov r9, qword ptr [rbp - 8]
    r9 = v10511;

    // 0x1810fd1f3: or r11, r9
    r11 = v11176;

    // 0x1810fd1f6: or r11, rsi
    r11 = v11158;

    // 0x1810fd1f9: mov r12, qword ptr [rbp - 0x18]
    r12 = v9696;

    // 0x1810fd1fd: or r11, r12
    r11 = v11192;

    // 0x1810fd208: add r8, r10
    r8 = v11126;

    // 0x1810fd216: or rdi, qword ptr [rbp - 0x60]
    rdi = t425;

    // 0x1810fd21a: setne bl
    rbx = t426;

    // 0x1810fd21d: or bl, r8b
    rbx = t427;

    // 0x1810fd220: and bl, dl
    rbx = t428;

    // 0x1810fd222: movzx r8d, bl
    r8 = t429;

    // 0x1810fd226: or r8, r9
    r8 = v11269;

    // 0x1810fd229: or r8, rsi
    r8 = v11271;

    // 0x1810fd22c: imul r8, rcx
    r8 = t430;

    // 0x1810fd24b: mov r11, qword ptr [rbp - 0x78]
    r11 = v8215;

    // 0x1810fd24f: imul rdx, r11
    rdx = t431;

    // 0x1810fd253: sub rdx, r10
    rdx = v11314;

    // 0x1810fd25a: add rdx, r10
    rdx = v11126;

    // 0x1810fd25d: mov rbx, r9
    rbx = v11176;

    // 0x1810fd260: or rbx, r15
    rbx = v11156;

    // 0x1810fd271: mov r9, r11
    r9 = v11312;

    // 0x1810fd274: and r9, r10
    r9 = t432;

    // 0x1810fd277: add r9, r9
    r9 = t433;

    // 0x1810fd27a: lea rcx, [r11 + r10]
    rcx = t434;

    // 0x1810fd27e: mov rsi, rcx
    rsi = v11377;

    // 0x1810fd281: sub rcx, r9
    rcx = t435;

    // 0x1810fd28e: and rsi, rax
    rsi = t436;

    // 0x1810fd291: and rcx, rax
    rcx = t437;

    // 0x1810fd294: add r8, rdi
    r8 = t438;

    // 0x1810fd2a1: mov r9, r11
    r9 = v11312;

    // 0x1810fd2a4: imul r9, rdi
    r9 = t439;

    // 0x1810fd2a8: sub r9, rdx
    r9 = v11417;

    // 0x1810fd2af: mov r13, rbx
    r13 = v11340;

    // 0x1810fd2b2: or r13, qword ptr [rbp - 0x20]
    r13 = v10031;

    // 0x1810fd2b6: mov r15, r11
    r15 = v11312;

    // 0x1810fd2b9: sub r15, rdx
    r15 = v11442;

    // 0x1810fd2bc: sub r15, r9
    r15 = v11444;

    // 0x1810fd2c3: mov rbx, r11
    rbx = v11312;

    // 0x1810fd2c6: shr rbx, 0x27
    rbx = t440;

    // 0x1810fd2ca: mov r12, r11
    r12 = v11312;

    // 0x1810fd2cd: shr r12, 0x26
    r12 = t441;

    // 0x1810fd2d1: and r12d, 0x1d27c
    r12 = t442;

    // 0x1810fd2dd: seta al
    rax = t443;

    // 0x1810fd2e0: or eax, r12d
    rax = t444;

    // 0x1810fd2f0: lea rsi, [rsi + r14 - 0x25cd]
    rsi = t445;

    // 0x1810fd2fc: mov r14, qword ptr [rbp - 0xd8]
    r14 = v8011;

    // 0x1810fd306: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11216;

    // 0x1810fd30e: adc ebx, 0
    rbx = t446;

    // 0x1810fd315: sub ebx, eax
    rbx = t447;

    // 0x1810fd317: add ebx, 0xe93e
    rbx = t448;

    // 0x1810fd31d: shl rbx, 0x27
    rbx = t449;

    // 0x1810fd321: or rbx, rcx
    rbx = t450;

    // 0x1810fd324: mov rcx, rbx
    rcx = v11609;

    // 0x1810fd327: imul rbx, rdi
    rbx = t451;

    // 0x1810fd32b: sub rcx, rdx
    rcx = v11616;

    // 0x1810fd32e: sub rcx, r9
    rcx = v11622;

    // 0x1810fd331: sub rbx, rdx
    rbx = v11618;

    // 0x1810fd334: sub rbx, r9
    rbx = v11638;

    // 0x1810fd337: add r9, rdx
    r9 = v11330;

    // 0x1810fd33a: sub rcx, r15
    rcx = v11630;

    // 0x1810fd33d: sub rbx, r15
    rbx = v11646;

    // 0x1810fd340: add r9, r15
    r9 = v11460;

    // 0x1810fd343: mov r11, qword ptr [rbp - 0x28]
    r11 = v10869;

    // 0x1810fd34b: sub rbx, rcx
    rbx = v11670;

    // 0x1810fd34e: add r9, rcx
    r9 = v11688;

    // 0x1810fd351: mov r15, qword ptr [rbp - 0x30]
    r15 = v10959;

    // 0x1810fd359: add r9, rbx
    r9 = v11710;

    // 0x1810fd36a: mov r12, qword ptr [rbp - 0x48]
    r12 = v8394;

    // 0x1810fd388: mov r10, qword ptr [rbp - 0x80]
    r10 = v8228;

    // 0x1810fd38c: mov rcx, r10
    rcx = v11756;

    // 0x1810fd38f: imul rcx, rsi
    rcx = t452;

    // 0x1810fd393: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v9150;

    // 0x1810fd39a: lea rdx, [r8 + rbx]
    rdx = v11764;

    // 0x1810fd39e: imul rbx, rsi
    rbx = t453;

    // 0x1810fd3ac: imul r9, r10
    r9 = t454;

    // 0x1810fd3b0: add r9, r8
    r9 = v11774;

    // 0x1810fd3b8: add rcx, r8
    rcx = v11760;

    // 0x1810fd3bb: sub rcx, r9
    rcx = v11790;

    // 0x1810fd3be: add rbx, r8
    rbx = v11768;

    // 0x1810fd3c1: lea rsi, [r8 + r10]
    rsi = v11756;

    // 0x1810fd3c5: sub rsi, r9
    rsi = v11814;

    // 0x1810fd3c8: sub rdx, r9
    rdx = v11766;

    // 0x1810fd3cb: sub rbx, r9
    rbx = v11806;

    // 0x1810fd3ce: mov r8, rbx
    r8 = v11832;

    // 0x1810fd3d1: add r9, rax
    r9 = v11737;

    // 0x1810fd3d4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v9979;

    // 0x1810fd3dc: sub rsi, rcx
    rsi = v11816;

    // 0x1810fd3df: sub rdx, rcx
    rdx = v11824;

    // 0x1810fd3e2: sub r8, rcx
    r8 = v11840;

    // 0x1810fd3e5: add r9, rcx
    r9 = v11842;

    // 0x1810fd3f0: sub rdx, rsi
    rdx = v11864;

    // 0x1810fd3f3: mov rcx, r8
    rcx = v11872;

    // 0x1810fd3f6: sub rcx, rsi
    rcx = v11911;

    // 0x1810fd3f9: add r9, rsi
    r9 = v11880;

    // 0x1810fd400: sub rcx, rdx
    rcx = v11913;

    // 0x1810fd403: add r9, rdx
    r9 = v11921;

    // 0x1810fd413: mov r9, r15
    r9 = v11708;

    // 0x1810fd41a: add rax, rcx
    rax = v11961;

    // 0x1810fd41d: mov r10, r14
    r10 = v11538;

    // 0x1810fd427: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8241;

    // 0x1810fd42e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8347;

    // 0x1810fd435: sub rdx, rcx
    rdx = t455;

    // 0x1810fd438: mov r15, qword ptr [rbp - 8]
    r15 = v11340;

    // 0x1810fd440: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8267;

    // 0x1810fd447: mov rax, rdi
    rax = v12004;

    // 0x1810fd44a: sub rax, rcx
    rax = t456;

    // 0x1810fd44d: add rcx, rdx
    rcx = v11986;

    // 0x1810fd450: sub rax, rdx
    rax = v12008;

    // 0x1810fd453: mov r14, qword ptr [rbp - 0x50]
    r14 = v11138;

    // 0x1810fd45b: add rax, rcx
    rax = v12016;

    // 0x1810fd46f: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8254;

    // 0x1810fd476: imul rcx, r8
    rcx = t457;

    // 0x1810fd47a: mov rdx, rbx
    rdx = v11850;

    // 0x1810fd48f: add rax, rcx
    rax = v12061;

    // 0x1810fd4ae: imul rcx, r8
    rcx = t458;

    // 0x1810fd4b2: imul r8, rdx
    r8 = t459;

    // 0x1810fd4b6: add rcx, rsi
    rcx = v12095;

    // 0x1810fd4b9: add r8, rsi
    r8 = v12099;

    // 0x1810fd4bc: mov edx, dword ptr [rbp - 0xa8]
    rdx = t460;

    // 0x1810fd4cc: imul rsi, rdx
    rsi = t461;

    // 0x1810fd4d0: add rdx, r8
    rdx = t462;

    // 0x1810fd4d3: add rsi, r8
    rsi = t463;

    // 0x1810fd4da: add rax, rcx
    rax = v12077;

    // 0x1810fd4dd: sub rdx, rcx
    rdx = v12128;

    // 0x1810fd4e0: sub rsi, rcx
    rsi = v12136;

    // 0x1810fd4e7: add rax, rdx
    rax = v12148;

    // 0x1810fd4ea: sub rsi, rdx
    rsi = v12164;

    // 0x1810fd4f1: mov r13, r9
    r13 = v11959;

    // 0x1810fd4f4: add rsi, rax
    rsi = v12176;

    // 0x1810fd508: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8308;

    // 0x1810fd50f: mov rax, rcx
    rax = v12219;

    // 0x1810fd512: imul rax, r9
    rax = t464;

    // 0x1810fd516: mov rdx, rdi
    rdx = v12004;

    // 0x1810fd519: add rdx, rax
    rdx = t465;

    // 0x1810fd52b: imul r8, rcx
    r8 = t466;

    // 0x1810fd52f: add rdx, r8
    rdx = v12243;

    // 0x1810fd539: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8228;

    // 0x1810fd53d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8280;

    // 0x1810fd544: sub rdx, rsi
    rdx = t467;

    // 0x1810fd54b: add rdx, rsi
    rdx = v12268;

    // 0x1810fd555: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8295;

    // 0x1810fd55c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8215;

    // 0x1810fd560: sub rsi, rdx
    rsi = t468;

    // 0x1810fd567: add rsi, rdx
    rsi = v12301;

    // 0x1810fd571: xor rdx, rcx
    rdx = t469;

    // 0x1810fd577: imul r9, rcx
    r9 = t470;

    // 0x1810fd585: imul rcx, rdx
    rcx = t471;

    // 0x1810fd589: add rcx, rax
    rcx = t472;

    // 0x1810fd590: sub rax, rcx
    rax = v12223;

    // 0x1810fd593: add rdx, rax
    rdx = t473;

    // 0x1810fd59b: add rcx, rdx
    rcx = v12388;

    // 0x1810fd59e: add r8, rcx
    r8 = v12243;

    // 0x1810fd5a1: sub r9, rcx
    r9 = v12350;

    // 0x1810fd5a4: sub rax, rdx
    rax = v12372;

    // 0x1810fd5ab: add r8, r9
    r8 = v12400;

    // 0x1810fd5ae: sub rax, r9
    rax = v12416;

    // 0x1810fd5cb: add rdx, rax
    rdx = t474;

    // 0x1810fd5d2: add r8, rdx
    r8 = v12428;

    // 0x1810fd5d5: sub rax, rdx
    rax = v12436;

    // 0x1810fd5e2: add rcx, rax
    rcx = t475;

    // 0x1810fd5e9: add rcx, r8
    rcx = v12475;

    // 0x1810fd5f3: mov r12, r10
    r12 = v11973;

    // 0x1810fd600: mov r11, qword ptr [rbp - 0x88]
    r11 = v8334;

    // 0x1810fd607: imul r11, rdx
    r11 = t476;

    // 0x1810fd615: add r9, r11
    r9 = t477;

    // 0x1810fd61c: mov r15, r13
    r15 = v12196;

    // 0x1810fd61f: mov r8, r13
    r8 = v12196;

    // 0x1810fd622: or r15, rbx
    r15 = v11850;

    // 0x1810fd63e: add rax, r14
    rax = v12565;

    // 0x1810fd649: mov rcx, rbx
    rcx = v11850;

    // 0x1810fd656: mov r13, qword ptr [rbp - 0x110]
    r13 = v8321;

    // 0x1810fd673: add r10, rsi
    r10 = v12596;

    // 0x1810fd696: add rbx, rsi
    rbx = v12620;

    // 0x1810fd6a2: mov rax, qword ptr [rbp - 0xb0]
    rax = v8914;

    // 0x1810fd6a9: add rax, r13
    rax = v12648;

    // 0x1810fd6b6: mov rdi, qword ptr [rbp - 0x108]
    rdi = v8087;

    // 0x1810fd6c1: add rcx, r13
    rcx = v12662;

    // 0x1810fd6c4: add rax, rsi
    rax = v12650;

    // 0x1810fd6c7: add rcx, rsi
    rcx = v12666;

    // 0x1810fd6ca: add r10, rbx
    r10 = v12640;

    // 0x1810fd6cd: sub rax, rbx
    rax = v12674;

    // 0x1810fd6d0: sub rcx, rbx
    rcx = v12682;

    // 0x1810fd6d3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10869;

    // 0x1810fd6db: add r10, rax
    r10 = v12716;

    // 0x1810fd6de: sub rcx, rax
    rcx = v12706;

    // 0x1810fd6f2: add rsi, r10
    rsi = v12720;

    // 0x1810fd6f5: mov r8, r12
    r8 = v12524;

    // 0x1810fd70a: mov rax, qword ptr [rbp - 0x88]
    rax = v8334;

    // 0x1810fd711: imul rcx, rax
    rcx = t478;

    // 0x1810fd718: imul rdx, rax
    rdx = t479;

    // 0x1810fd71c: sub r11, r9
    r11 = v12530;

    // 0x1810fd71f: mov rax, qword ptr [rbp - 0x70]
    rax = v11291;

    // 0x1810fd723: add rax, r11
    rax = t480;

    // 0x1810fd726: mov r13, qword ptr [rbp - 0x20]
    r13 = v10031;

    // 0x1810fd72e: add r9, rax
    r9 = v12810;

    // 0x1810fd731: add rcx, r9
    rcx = v12775;

    // 0x1810fd734: sub rdx, r9
    rdx = v12786;

    // 0x1810fd745: mov r12, qword ptr [rbp - 8]
    r12 = v11340;

    // 0x1810fd750: add rsi, r11
    rsi = t481;

    // 0x1810fd753: sub rsi, rax
    rsi = v12861;

    // 0x1810fd756: sub rsi, rdx
    rsi = v12869;

    // 0x1810fd763: add r9, rsi
    r9 = t482;

    // 0x1810fd774: add rsi, r11
    rsi = t483;

    // 0x1810fd777: sub rsi, rax
    rsi = v12901;

    // 0x1810fd77a: add rcx, rdx
    rcx = v12822;

    // 0x1810fd77d: sub rsi, rdx
    rsi = v12909;

    // 0x1810fd784: add rcx, r9
    rcx = v12917;

    // 0x1810fd787: sub rsi, r9
    rsi = v12925;

    // 0x1810fd794: add rdx, rsi
    rdx = t484;

    // 0x1810fd797: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10959;

    // 0x1810fd79f: add rdx, rcx
    rdx = v12937;

    // 0x1810fd7a9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8048;

    // 0x1810fd7b0: mov rax, qword ptr [rbp - 0x100]
    rax = v9447;

    // 0x1810fd7b7: add rax, rsi
    rax = t485;

    // 0x1810fd7c4: sub rcx, rax
    rcx = t486;

    // 0x1810fd7d5: add rcx, rax
    rcx = t487;

    // 0x1810fd7d8: add rcx, r15
    rcx = v13016;

    // 0x1810fd7ec: add rcx, qword ptr [rbp - 0x68]
    rcx = t488;

    // 0x1810fd7fa: add rdx, rsi
    rdx = t489;

    // 0x1810fd801: mov rax, rdi
    rax = v12963;

    // 0x1810fd804: add rdx, rcx
    rdx = v13055;

    // 0x1810fd80e: mov rdi, r8
    rdi = v12758;

    // 0x1810fd820: mov r11, qword ptr [rbp - 0x10]
    r11 = v12575;

    // 0x1810fd824: sub r14, r11
    r14 = v12561;

    // 0x1810fd831: add rdx, r14
    rdx = v13106;

    // 0x1810fd838: sub r14, rdx
    r14 = v13098;

    // 0x1810fd845: add rsi, r14
    rsi = v13128;

    // 0x1810fd84c: sub r14, rsi
    r14 = v13120;

    // 0x1810fd859: add r8, r14
    r8 = v13150;

    // 0x1810fd860: sub r14, r8
    r14 = v13142;

    // 0x1810fd86d: add r14, r9
    r14 = v13172;

    // 0x1810fd874: add rcx, qword ptr [rbp - 0xb8]
    rcx = v8182;

    // 0x1810fd87b: add rcx, r11
    rcx = v13186;

    // 0x1810fd87e: add rcx, rdx
    rcx = v13194;

    // 0x1810fd881: add rcx, rsi
    rcx = v13202;

    // 0x1810fd884: add rcx, r8
    rcx = v13210;

    // 0x1810fd887: add rcx, r14
    rcx = v13218;

    // 0x1810fd897: add rax, qword ptr [rbp - 0x40]
    rax = t490;

    // 0x1810fd89b: mov r12, rdi
    r12 = v13088;

    // 0x1810fd8a5: pop rbp
    rbp = v8021;

    // 0x1803e15bb: mov rsp, r12
    rsp = v13252;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11551;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11405;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11714;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11965;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12038;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12198;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12247;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12282;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12317;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12505;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12750;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12969;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18004ef91: mov rsi, rcx
    rsi = v13294;

    // 0x18004ef94: movabs r14, 0x94d049bb133111eb
    r14 = 0x94d049bb133111eb;

    // 0x18004ef9e: mov r15, r9
    r15 = v13308;

    // 0x18004efa1: imul r15, r14
    r15 = t491;

    // 0x18004efa5: mov r11, r15
    r11 = v13432;

    // 0x18004efa8: shr r11, 0x20
    r11 = t492;

    // 0x18004efac: mov rcx, r15
    rcx = v13432;

    // 0x18004efaf: shr rcx, 0x3c
    rcx = t493;

    // 0x18004efb3: mov r10, r11
    r10 = v13438;

    // 0x18004efb6: shr r10, cl
    r10 = t494;

    // 0x18004efb9: mov rbx, rdx
    rbx = v13296;

    // 0x18004efbc: mov rdi, qword ptr [rsp + 0x70]
    rdi = v5705;

    // 0x18004efc5: or rbx, r8
    rbx = v13286;

    // 0x18004efcf: sub rdx, rax
    rdx = v13483;

    // 0x18004efd7: xor r10, r15
    r10 = t495;

    // 0x18004efda: imul r10, r14
    r10 = t496;

    // 0x18004efde: xor r10, r9
    r10 = t497;

    // 0x18004efe1: shr r11, cl
    r11 = t498;

    // 0x18004efe4: xor r11, r15
    r11 = t499;

    // 0x18004efe7: imul r11, r14
    r11 = t500;

    // 0x18004efeb: xor r11, r9
    r11 = t501;

    // 0x18004eff8: imul rax, r11
    rax = t502;

    // 0x18004f006: xor r8, r9
    r8 = t503;

    // 0x18004f009: xor r8, rax
    r8 = t504;

    // 0x18004f016: imul rax, r10
    rax = t505;

    // 0x18004f021: sub r9, rax
    r9 = t506;

    // 0x18004f024: mov rcx, rsi
    rcx = v13426;

    // 0x18004f027: mov rdx, rbx
    rdx = v13474;

    // 0x18004f02a: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t507;
    *(uint8_t*)0x7fff001fee4e = t508;
    *(uint8_t*)0x7fff001fee4d = t509;
    *(uint8_t*)0x7fff001fee4c = t510;
    *(uint8_t*)0x7fff001fee4b = t511;
    *(uint8_t*)0x7fff001fee4a = t512;
    *(uint8_t*)0x7fff001fee49 = t513;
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
    *(uint8_t*)0x7fff001fee7f = t514;
    *(uint8_t*)0x7fff001fee7e = t515;
    *(uint8_t*)0x7fff001fee7d = t516;
    *(uint8_t*)0x7fff001fee7c = t517;
    *(uint8_t*)0x7fff001fee7b = t518;
    *(uint8_t*)0x7fff001fee7a = t519;
    *(uint8_t*)0x7fff001fee79 = t520;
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
    *(uint8_t*)0x7fff001fee27 = t521;
    *(uint8_t*)0x7fff001fee26 = t522;
    *(uint8_t*)0x7fff001fee25 = t523;
    *(uint8_t*)0x7fff001fee24 = t524;
    *(uint8_t*)0x7fff001fee23 = t525;
    *(uint8_t*)0x7fff001fee22 = t526;
    *(uint8_t*)0x7fff001fee21 = t527;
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
    *(uint8_t*)0x7fff001feebf = t528;
    *(uint8_t*)0x7fff001feebe = t529;
    *(uint8_t*)0x7fff001feebd = t530;
    *(uint8_t*)0x7fff001feebc = t531;
    *(uint8_t*)0x7fff001feebb = t532;
    *(uint8_t*)0x7fff001feeba = t533;
    *(uint8_t*)0x7fff001feeb9 = t534;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t535;
    *(uint8_t*)0x7fff001feec6 = t536;
    *(uint8_t*)0x7fff001feec5 = t537;
    *(uint8_t*)0x7fff001feec4 = t538;
    *(uint8_t*)0x7fff001feec3 = t539;
    *(uint8_t*)0x7fff001feec2 = t540;
    *(uint8_t*)0x7fff001feec1 = t541;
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
    *(uint8_t*)0x7fff001feee7 = t542;
    *(uint8_t*)0x7fff001feee6 = t543;
    *(uint8_t*)0x7fff001feee5 = t544;
    *(uint8_t*)0x7fff001feee4 = t545;
    *(uint8_t*)0x7fff001feee3 = t546;
    *(uint8_t*)0x7fff001feee2 = t547;
    *(uint8_t*)0x7fff001feee1 = t548;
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
    *(uint8_t*)0x7fff001feeff = t549;
    *(uint8_t*)0x7fff001feefe = t550;
    *(uint8_t*)0x7fff001feefd = t551;
    *(uint8_t*)0x7fff001feefc = t552;
    *(uint8_t*)0x7fff001feefb = t553;
    *(uint8_t*)0x7fff001feefa = t554;
    *(uint8_t*)0x7fff001feef9 = t555;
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
    *(uint8_t*)0x7fff001fef0f = t556;
    *(uint8_t*)0x7fff001fef0e = t557;
    *(uint8_t*)0x7fff001fef0d = t558;
    *(uint8_t*)0x7fff001fef0c = t559;
    *(uint8_t*)0x7fff001fef0b = t560;
    *(uint8_t*)0x7fff001fef0a = t561;
    *(uint8_t*)0x7fff001fef09 = t562;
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
    *(uint8_t*)0x7fff001fef37 = t563;
    *(uint8_t*)0x7fff001fef36 = t564;
    *(uint8_t*)0x7fff001fef35 = t565;
    *(uint8_t*)0x7fff001fef34 = t566;
    *(uint8_t*)0x7fff001fef33 = t567;
    *(uint8_t*)0x7fff001fef32 = t568;
    *(uint8_t*)0x7fff001fef31 = t569;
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
    *(uint8_t*)0x7fff001fef67 = t570;
    *(uint8_t*)0x7fff001fef66 = t571;
    *(uint8_t*)0x7fff001fef65 = t572;
    *(uint8_t*)0x7fff001fef64 = t573;
    *(uint8_t*)0x7fff001fef63 = t574;
    *(uint8_t*)0x7fff001fef62 = t575;
    *(uint8_t*)0x7fff001fef61 = t576;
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
    *(uint8_t*)0x7fff001fef7f = t577;
    *(uint8_t*)0x7fff001fef7e = t578;
    *(uint8_t*)0x7fff001fef7d = t579;
    *(uint8_t*)0x7fff001fef7c = t580;
    *(uint8_t*)0x7fff001fef7b = t581;
    *(uint8_t*)0x7fff001fef7a = t582;
    *(uint8_t*)0x7fff001fef79 = t583;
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
    *(uint8_t*)0x7fff001fefbf = t584;
    *(uint8_t*)0x7fff001fefbe = t585;
    *(uint8_t*)0x7fff001fefbd = t586;
    *(uint8_t*)0x7fff001fefbc = t587;
    *(uint8_t*)0x7fff001fefbb = t588;
    *(uint8_t*)0x7fff001fefba = t589;
    *(uint8_t*)0x7fff001fefb9 = t590;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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

    // 0x1803ef5b6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18002770a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180027718: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18002772d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1810fc738: push rbp
    *(uint8_t*)0x7fff001fee37 = t584;
    *(uint8_t*)0x7fff001fee36 = t585;
    *(uint8_t*)0x7fff001fee35 = t586;
    *(uint8_t*)0x7fff001fee34 = t587;
    *(uint8_t*)0x7fff001fee33 = t588;
    *(uint8_t*)0x7fff001fee32 = t589;
    *(uint8_t*)0x7fff001fee31 = t590;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810fc747: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x1810fc753: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t591;
    *(uint8_t*)0x7fff001fee26 = t592;
    *(uint8_t*)0x7fff001fee25 = t593;
    *(uint8_t*)0x7fff001fee24 = t594;
    *(uint8_t*)0x7fff001fee23 = t595;
    *(uint8_t*)0x7fff001fee22 = t596;
    *(uint8_t*)0x7fff001fee21 = t597;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x1810fc75c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t598;
    *(uint8_t*)0x7fff001fed8e = t599;
    *(uint8_t*)0x7fff001fed8d = t600;
    *(uint8_t*)0x7fff001fed8c = t601;
    *(uint8_t*)0x7fff001fed8b = t602;
    *(uint8_t*)0x7fff001fed8a = t603;
    *(uint8_t*)0x7fff001fed89 = t604;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x1810fc78a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbac52ab503935bb;

    // 0x1810fc7a1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbac52ab503935bc;

    // 0x1810fc7ab: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2890;

    // 0x1810fc7d7: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v2939;

    // 0x1810fc7ed: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t605;
    *(uint8_t*)0x7fff001fedbe = t606;
    *(uint8_t*)0x7fff001fedbd = t607;
    *(uint8_t*)0x7fff001fedbc = t608;
    *(uint8_t*)0x7fff001fedbb = t609;
    *(uint8_t*)0x7fff001fedba = t610;
    *(uint8_t*)0x7fff001fedb9 = t611;
    *(uint64_t*)0x7fff001fedb8 = v2972;

    // 0x1810fc7f9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t612;
    *(uint8_t*)0x7fff001fedb6 = t613;
    *(uint8_t*)0x7fff001fedb5 = t614;
    *(uint8_t*)0x7fff001fedb4 = t615;
    *(uint8_t*)0x7fff001fedb3 = t616;
    *(uint8_t*)0x7fff001fedb2 = t617;
    *(uint8_t*)0x7fff001fedb1 = t618;
    *(uint64_t*)0x7fff001fedb0 = v2985;

    // 0x1810fc805: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t619;
    *(uint8_t*)0x7fff001fed56 = t620;
    *(uint8_t*)0x7fff001fed55 = t621;
    *(uint8_t*)0x7fff001fed54 = t622;
    *(uint8_t*)0x7fff001fed53 = t623;
    *(uint8_t*)0x7fff001fed52 = t624;
    *(uint8_t*)0x7fff001fed51 = t625;
    *(uint64_t*)0x7fff001fed50 = v2998;

    // 0x1810fc814: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t626;
    *(uint8_t*)0x7fff001fed4e = t627;
    *(uint8_t*)0x7fff001fed4d = t628;
    *(uint8_t*)0x7fff001fed4c = t629;
    *(uint8_t*)0x7fff001fed4b = t630;
    *(uint8_t*)0x7fff001fed4a = t631;
    *(uint8_t*)0x7fff001fed49 = t632;
    *(uint64_t*)0x7fff001fed48 = v3011;

    // 0x1810fc823: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t633;
    *(uint8_t*)0x7fff001fed3e = t634;
    *(uint8_t*)0x7fff001fed3d = t635;
    *(uint8_t*)0x7fff001fed3c = t636;
    *(uint8_t*)0x7fff001fed3b = t637;
    *(uint8_t*)0x7fff001fed3a = t638;
    *(uint8_t*)0x7fff001fed39 = t639;
    *(uint64_t*)0x7fff001fed38 = v3024;

    // 0x1810fc832: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t640;
    *(uint8_t*)0x7fff001fed9e = t641;
    *(uint8_t*)0x7fff001fed9d = t642;
    *(uint8_t*)0x7fff001fed9c = t643;
    *(uint8_t*)0x7fff001fed9b = t644;
    *(uint8_t*)0x7fff001fed9a = t645;
    *(uint8_t*)0x7fff001fed99 = t646;
    *(uint64_t*)0x7fff001fed98 = v3037;

    // 0x1810fc849: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t647;
    *(uint8_t*)0x7fff001fed96 = t648;
    *(uint8_t*)0x7fff001fed95 = t649;
    *(uint8_t*)0x7fff001fed94 = t650;
    *(uint8_t*)0x7fff001fed93 = t651;
    *(uint8_t*)0x7fff001fed92 = t652;
    *(uint8_t*)0x7fff001fed91 = t653;
    *(uint64_t*)0x7fff001fed90 = v3052;

    // 0x1810fc858: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t654;
    *(uint8_t*)0x7fff001feda6 = t655;
    *(uint8_t*)0x7fff001feda5 = t656;
    *(uint8_t*)0x7fff001feda4 = t657;
    *(uint8_t*)0x7fff001feda3 = t658;
    *(uint8_t*)0x7fff001feda2 = t659;
    *(uint8_t*)0x7fff001feda1 = t660;
    *(uint64_t*)0x7fff001feda0 = v3065;

    // 0x1810fc867: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v3078;

    // 0x1810fc876: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t661;
    *(uint8_t*)0x7fff001fedae = t662;
    *(uint8_t*)0x7fff001fedad = t663;
    *(uint8_t*)0x7fff001fedac = t664;
    *(uint8_t*)0x7fff001fedab = t665;
    *(uint8_t*)0x7fff001fedaa = t666;
    *(uint8_t*)0x7fff001feda9 = t667;
    *(uint64_t*)0x7fff001feda8 = v3091;

    // 0x1810fc885: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v3104;

    // 0x1810fc89a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3119;

    // 0x1810fc8b5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf7bd050d2a385e10;

    // 0x1810fc8d6: mov eax, r8d
    *(bytes<0>*)<sym> = t668;

    // 0x1810fc902: mov dword ptr [r8 + rsi], edi
    *(uint8_t*)0x7fff001ff127 = 0x40;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint32_t*)0x7fff001ff124 = 0x40000000;

    // 0x1810fc910: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1810fc91a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x92e4647f24070ac0;

    // 0x1810fc948: mov qword ptr [rdi + r15], rbx
    *(uint8_t*)0x7fff001fed1f = t619;
    *(uint8_t*)0x7fff001fed1e = t620;
    *(uint8_t*)0x7fff001fed1d = t621;
    *(uint8_t*)0x7fff001fed1c = t622;
    *(uint8_t*)0x7fff001fed1b = t623;
    *(uint8_t*)0x7fff001fed1a = t624;
    *(uint8_t*)0x7fff001fed19 = t625;
    *(uint64_t*)0x7fff001fed18 = v2998;

    // 0x1810fc96d: mov qword ptr [rdi + r15], r10
    *(uint8_t*)0x7fff001fed1f = t626;
    *(uint8_t*)0x7fff001fed1e = t627;
    *(uint8_t*)0x7fff001fed1d = t628;
    *(uint8_t*)0x7fff001fed1c = t629;
    *(uint8_t*)0x7fff001fed1b = t630;
    *(uint8_t*)0x7fff001fed1a = t631;
    *(uint8_t*)0x7fff001fed19 = t632;
    *(uint64_t*)0x7fff001fed18 = v3011;

    // 0x1810fc992: mov qword ptr [rdi + r15], r14
    *(uint8_t*)0x7fff001fed1f = t654;
    *(uint8_t*)0x7fff001fed1e = t655;
    *(uint8_t*)0x7fff001fed1d = t656;
    *(uint8_t*)0x7fff001fed1c = t657;
    *(uint8_t*)0x7fff001fed1b = t658;
    *(uint8_t*)0x7fff001fed1a = t659;
    *(uint8_t*)0x7fff001fed19 = t660;
    *(uint64_t*)0x7fff001fed18 = v3065;

    // 0x1810fc9b7: mov qword ptr [rdi + r15], rdx
    *(uint64_t*)0x7fff001fed18 = v3050;

    // 0x1810fca4f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3568;

    // 0x1810fca9a: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v2844;

    // 0x1810fcaa7: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3672;

    // 0x1810fcab8: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3151;

    // 0x1810fcb00: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3788;

    // 0x1810fcb08: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3807;

    // 0x1810fcb20: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3838;

    // 0x1810fcb49: cmp rcx, rax
    *(bytes<0>*)<sym> = t669;

    // 0x1810fcb4c: adc r13d, 0
    *(bytes<0>*)<sym> = t670;

    // 0x1810fcb57: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t671;
    *(uint8_t*)0x7fff001fed66 = t672;
    *(uint8_t*)0x7fff001fed65 = t673;
    *(uint8_t*)0x7fff001fed64 = t674;
    *(uint8_t*)0x7fff001fed63 = t675;
    *(uint8_t*)0x7fff001fed62 = t676;
    *(uint8_t*)0x7fff001fed61 = t677;
    *(uint64_t*)0x7fff001fed60 = v3908;

    // 0x1810fcc4f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t678;
    *(uint8_t*)0x7fff001fedce = t679;
    *(uint8_t*)0x7fff001fedcd = t680;
    *(uint8_t*)0x7fff001fedcc = t681;
    *(uint8_t*)0x7fff001fedcb = t682;
    *(uint8_t*)0x7fff001fedca = t683;
    *(uint8_t*)0x7fff001fedc9 = t684;
    *(uint64_t*)0x7fff001fedc8 = v4186;

    // 0x1810fcc56: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v4205;

    // 0x1810fcc81: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed1f = t685;
    *(uint8_t*)0x7fff001fed1e = t686;
    *(uint8_t*)0x7fff001fed1d = t687;
    *(uint8_t*)0x7fff001fed1c = t688;
    *(uint8_t*)0x7fff001fed1b = t689;
    *(uint8_t*)0x7fff001fed1a = t690;
    *(uint8_t*)0x7fff001fed19 = t691;
    *(uint64_t*)0x7fff001fed18 = v4247;

    // 0x1810fcc89: mov qword ptr [r12 + rcx], rsi
    *(uint8_t*)0x7fff001fed1f = t692;
    *(uint8_t*)0x7fff001fed1e = t693;
    *(uint8_t*)0x7fff001fed1d = t694;
    *(uint8_t*)0x7fff001fed1c = t695;
    *(uint8_t*)0x7fff001fed1b = t696;
    *(uint8_t*)0x7fff001fed1a = t697;
    *(uint8_t*)0x7fff001fed19 = t698;
    *(uint64_t*)0x7fff001fed18 = v4264;

    // 0x1810fcc8d: mov qword ptr [r15 + rcx], r8
    *(uint8_t*)0x7fff001fed1f = t699;
    *(uint8_t*)0x7fff001fed1e = t700;
    *(uint8_t*)0x7fff001fed1d = t701;
    *(uint8_t*)0x7fff001fed1c = t702;
    *(uint8_t*)0x7fff001fed1b = t703;
    *(uint8_t*)0x7fff001fed1a = t704;
    *(uint8_t*)0x7fff001fed19 = t705;
    *(uint64_t*)0x7fff001fed18 = v4170;

    // 0x1810fcc98: mov qword ptr [r14 + rcx], rax
    *(uint8_t*)0x7fff001fed1f = t706;
    *(uint8_t*)0x7fff001fed1e = t707;
    *(uint8_t*)0x7fff001fed1d = t708;
    *(uint8_t*)0x7fff001fed1c = t709;
    *(uint8_t*)0x7fff001fed1b = t710;
    *(uint8_t*)0x7fff001fed1a = t711;
    *(uint8_t*)0x7fff001fed19 = t712;
    *(uint64_t*)0x7fff001fed18 = v4288;

    // 0x1810fcccb: mov qword ptr [r11 + r14], rcx
    *(uint64_t*)0x7fff001fed18 = v4345;

    // 0x1810fcce5: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe81458d76a83b654;

    // 0x1810fcd21: mov qword ptr [rsi + r14], rcx
    *(uint64_t*)0x7fff001fed18 = v4439;

    // 0x1810fcd2b: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4454;

    // 0x1810fcd9a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t713;
    *(uint8_t*)0x7fff001fedde = t714;
    *(uint8_t*)0x7fff001feddd = t715;
    *(uint8_t*)0x7fff001feddc = t716;
    *(uint8_t*)0x7fff001feddb = t717;
    *(uint8_t*)0x7fff001fedda = t718;
    *(uint8_t*)0x7fff001fedd9 = t719;
    *(uint64_t*)0x7fff001fedd8 = v4585;

    // 0x1810fcde0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t720;
    *(uint8_t*)0x7fff001fedd6 = t721;
    *(uint8_t*)0x7fff001fedd5 = t722;
    *(uint8_t*)0x7fff001fedd4 = t723;
    *(uint8_t*)0x7fff001fedd3 = t724;
    *(uint8_t*)0x7fff001fedd2 = t725;
    *(uint8_t*)0x7fff001fedd1 = t726;
    *(uint64_t*)0x7fff001fedd0 = v4667;

    // 0x1810fcdfe: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t727;
    *(uint8_t*)0x7fff001fede6 = t728;
    *(uint8_t*)0x7fff001fede5 = t729;
    *(uint8_t*)0x7fff001fede4 = t730;
    *(uint8_t*)0x7fff001fede3 = t731;
    *(uint8_t*)0x7fff001fede2 = t732;
    *(uint8_t*)0x7fff001fede1 = t733;
    *(uint64_t*)0x7fff001fede0 = v4707;

    // 0x1810fce13: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4737;

    // 0x1810fce39: and ecx, edi
    *(bytes<0>*)<sym> = t734;

    // 0x1810fce3e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t735;
    *(uint8_t*)0x7fff001fee16 = t736;
    *(uint8_t*)0x7fff001fee15 = t737;
    *(uint8_t*)0x7fff001fee14 = t738;
    *(uint8_t*)0x7fff001fee13 = t739;
    *(uint8_t*)0x7fff001fee12 = t740;
    *(uint8_t*)0x7fff001fee11 = t741;
    *(uint64_t*)0x7fff001fee10 = v4790;

    // 0x1810fcf51: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v5116;

    // 0x1810fcfa1: cmp r10, rcx
    *(bytes<0>*)<sym> = t742;

    // 0x1810fcfd6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5270;

    // 0x1810fd101: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5628;

    // 0x1810fd148: mov qword ptr [rcx + r13], r15
    *(uint8_t*)0x7fff001ff027 = t743;
    *(uint8_t*)0x7fff001ff026 = t744;
    *(uint8_t*)0x7fff001ff025 = t745;
    *(uint8_t*)0x7fff001ff024 = t746;
    *(uint8_t*)0x7fff001ff023 = t747;
    *(uint8_t*)0x7fff001ff022 = t748;
    *(uint8_t*)0x7fff001ff021 = t749;
    *(uint64_t*)0x7fff001ff020 = v5705;

    // 0x1810fd158: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t750;
    *(uint8_t*)0x7fff001fedce = t751;
    *(uint8_t*)0x7fff001fedcd = t752;
    *(uint8_t*)0x7fff001fedcc = t753;
    *(uint8_t*)0x7fff001fedcb = t754;
    *(uint8_t*)0x7fff001fedca = t755;
    *(uint8_t*)0x7fff001fedc9 = t756;
    *(uint64_t*)0x7fff001fedc8 = v5736;

    // 0x1810fd185: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5718;

    // 0x1810fd1d6: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5897;

    // 0x1810fd200: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t757;
    *(uint8_t*)0x7fff001fedde = t758;
    *(uint8_t*)0x7fff001feddd = t759;
    *(uint8_t*)0x7fff001feddc = t760;
    *(uint8_t*)0x7fff001feddb = t761;
    *(uint8_t*)0x7fff001fedda = t762;
    *(uint8_t*)0x7fff001fedd9 = t763;
    *(uint64_t*)0x7fff001fedd8 = v5953;

    // 0x1810fd20b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t764;
    *(uint8_t*)0x7fff001fee26 = t765;
    *(uint8_t*)0x7fff001fee25 = t766;
    *(uint8_t*)0x7fff001fee24 = t767;
    *(uint8_t*)0x7fff001fee23 = t768;
    *(uint8_t*)0x7fff001fee22 = t769;
    *(uint8_t*)0x7fff001fee21 = t770;
    *(uint64_t*)0x7fff001fee20 = v5975;

    // 0x1810fd222: movzx r8d, bl
    *(bytes<0>*)<sym> = t771;
    *(bytes<0>*)<sym> = t772;

    // 0x1810fd23d: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v6050;

    // 0x1810fd263: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v6099;

    // 0x1810fd2d1: and r12d, 0x1d27c
    *(bytes<0>*)<sym> = t773;

    // 0x1810fd2da: cmp rcx, rsi
    *(bytes<0>*)<sym> = t774;

    // 0x1810fd2e0: or eax, r12d
    *(bytes<0>*)<sym> = t775;

    // 0x1810fd2e3: cmp rsi, r10
    *(bytes<0>*)<sym> = t776;

    // 0x1810fd2f8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t777;
    *(uint8_t*)0x7fff001fedf6 = t778;
    *(uint8_t*)0x7fff001fedf5 = t779;
    *(uint8_t*)0x7fff001fedf4 = t780;
    *(uint8_t*)0x7fff001fedf3 = t781;
    *(uint8_t*)0x7fff001fedf2 = t782;
    *(uint8_t*)0x7fff001fedf1 = t783;
    *(uint64_t*)0x7fff001fedf0 = v6284;

    // 0x1810fd303: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t777;
    *(uint8_t*)0x7fff001fee46 = t778;
    *(uint8_t*)0x7fff001fee45 = t779;
    *(uint8_t*)0x7fff001fee44 = t780;
    *(uint8_t*)0x7fff001fee43 = t781;
    *(uint8_t*)0x7fff001fee42 = t782;
    *(uint8_t*)0x7fff001fee41 = t783;
    *(uint64_t*)0x7fff001fee40 = v6284;

    // 0x1810fd30a: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t784;
    *(uint8_t*)0x7fff001fee4e = t785;
    *(uint8_t*)0x7fff001fee4d = t786;
    *(uint8_t*)0x7fff001fee4c = t787;
    *(uint8_t*)0x7fff001fee4b = t788;
    *(uint8_t*)0x7fff001fee4a = t789;
    *(uint8_t*)0x7fff001fee49 = t790;
    *(uint64_t*)0x7fff001fee48 = v6310;

    // 0x1810fd30e: adc ebx, 0
    *(bytes<0>*)<sym> = t791;

    // 0x1810fd311: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t792;
    *(uint8_t*)0x7fff001fee7e = t793;
    *(uint8_t*)0x7fff001fee7d = t794;
    *(uint8_t*)0x7fff001fee7c = t795;
    *(uint8_t*)0x7fff001fee7b = t796;
    *(uint8_t*)0x7fff001fee7a = t797;
    *(uint8_t*)0x7fff001fee79 = t798;
    *(uint64_t*)0x7fff001fee78 = v6164;

    // 0x1810fd315: sub ebx, eax
    *(bytes<0>*)<sym> = t799;

    // 0x1810fd317: add ebx, 0xe93e
    *(bytes<0>*)<sym> = t800;

    // 0x1810fd35c: mov qword ptr [r14 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t801;
    *(uint8_t*)0x7fff001feebe = t802;
    *(uint8_t*)0x7fff001feebd = t803;
    *(uint8_t*)0x7fff001feebc = t804;
    *(uint8_t*)0x7fff001feebb = t805;
    *(uint8_t*)0x7fff001feeba = t806;
    *(uint8_t*)0x7fff001feeb9 = t807;
    *(uint64_t*)0x7fff001feeb8 = v6473;

    // 0x1810fd3e8: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t808;
    *(uint8_t*)0x7fff001fedd6 = t809;
    *(uint8_t*)0x7fff001fedd5 = t810;
    *(uint8_t*)0x7fff001fedd4 = t811;
    *(uint8_t*)0x7fff001fedd3 = t739;
    *(uint8_t*)0x7fff001fedd2 = t740;
    *(uint8_t*)0x7fff001fedd1 = t741;
    *(uint64_t*)0x7fff001fedd0 = v6194;

    // 0x1810fd420: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t812;
    *(uint8_t*)0x7fff001feec6 = t813;
    *(uint8_t*)0x7fff001feec5 = t814;
    *(uint8_t*)0x7fff001feec4 = t815;
    *(uint8_t*)0x7fff001feec3 = t816;
    *(uint8_t*)0x7fff001feec2 = t817;
    *(uint8_t*)0x7fff001feec1 = t818;
    *(uint64_t*)0x7fff001feec0 = v6724;

    // 0x1810fd45e: mov qword ptr [r10 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t819;
    *(uint8_t*)0x7fff001feee6 = t820;
    *(uint8_t*)0x7fff001feee5 = t821;
    *(uint8_t*)0x7fff001feee4 = t822;
    *(uint8_t*)0x7fff001feee3 = t823;
    *(uint8_t*)0x7fff001feee2 = t824;
    *(uint8_t*)0x7fff001feee1 = t825;
    *(uint64_t*)0x7fff001feee0 = v6797;

    // 0x1810fd4bc: mov edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t826;

    // 0x1810fd4f7: mov qword ptr [r10 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t827;
    *(uint8_t*)0x7fff001feefe = t828;
    *(uint8_t*)0x7fff001feefd = t829;
    *(uint8_t*)0x7fff001feefc = t830;
    *(uint8_t*)0x7fff001feefb = t831;
    *(uint8_t*)0x7fff001feefa = t832;
    *(uint8_t*)0x7fff001feef9 = t833;
    *(uint64_t*)0x7fff001feef8 = v6957;

    // 0x1810fd532: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t834;
    *(uint8_t*)0x7fff001fef0e = t835;
    *(uint8_t*)0x7fff001fef0d = t836;
    *(uint8_t*)0x7fff001fef0c = t837;
    *(uint8_t*)0x7fff001fef0b = t838;
    *(uint8_t*)0x7fff001fef0a = t839;
    *(uint8_t*)0x7fff001fef09 = t840;
    *(uint64_t*)0x7fff001fef08 = v7006;

    // 0x1810fd54e: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t841;
    *(uint8_t*)0x7fff001fef36 = t842;
    *(uint8_t*)0x7fff001fef35 = t843;
    *(uint8_t*)0x7fff001fef34 = t844;
    *(uint8_t*)0x7fff001fef33 = t845;
    *(uint8_t*)0x7fff001fef32 = t846;
    *(uint8_t*)0x7fff001fef31 = t847;
    *(uint64_t*)0x7fff001fef30 = v7041;

    // 0x1810fd56a: mov qword ptr [r10 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t848;
    *(uint8_t*)0x7fff001fef66 = t849;
    *(uint8_t*)0x7fff001fef65 = t850;
    *(uint8_t*)0x7fff001fef64 = t851;
    *(uint8_t*)0x7fff001fef63 = t852;
    *(uint8_t*)0x7fff001fef62 = t853;
    *(uint8_t*)0x7fff001fef61 = t854;
    *(uint64_t*)0x7fff001fef60 = v7076;

    // 0x1810fd5ec: mov qword ptr [r10 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t855;
    *(uint8_t*)0x7fff001fef7e = t856;
    *(uint8_t*)0x7fff001fef7d = t857;
    *(uint8_t*)0x7fff001fef7c = t858;
    *(uint8_t*)0x7fff001fef7b = t859;
    *(uint8_t*)0x7fff001fef7a = t860;
    *(uint8_t*)0x7fff001fef79 = t861;
    *(uint64_t*)0x7fff001fef78 = v7264;

    // 0x1810fd645: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7334;

    // 0x1810fd6f8: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v7509;

    // 0x1810fd7a2: mov qword ptr [r8 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t862;
    *(uint8_t*)0x7fff001fefbe = t863;
    *(uint8_t*)0x7fff001fefbd = t864;
    *(uint8_t*)0x7fff001fefbc = t865;
    *(uint8_t*)0x7fff001fefbb = t866;
    *(uint8_t*)0x7fff001fefba = t867;
    *(uint8_t*)0x7fff001fefb9 = t868;
    *(uint64_t*)0x7fff001fefb8 = v7728;

    // 0x1810fd7db: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7783;

    // 0x1810fd807: mov qword ptr [r8 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7828;

    // 0x1810fc738: push rbp
    *(uint8_t*)0x7fff001fee37 = t869;
    *(uint8_t*)0x7fff001fee36 = t870;
    *(uint8_t*)0x7fff001fee35 = t871;
    *(uint8_t*)0x7fff001fee34 = t872;
    *(uint8_t*)0x7fff001fee33 = t873;
    *(uint8_t*)0x7fff001fee32 = t874;
    *(uint8_t*)0x7fff001fee31 = t875;
    *(uint64_t*)0x7fff001fee30 = v8021;

    // 0x1810fc747: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t876;
    *(uint8_t*)0x7fff001fed76 = t877;
    *(uint8_t*)0x7fff001fed75 = t878;
    *(uint8_t*)0x7fff001fed74 = t879;
    *(uint8_t*)0x7fff001fed73 = t880;
    *(uint8_t*)0x7fff001fed72 = t881;
    *(uint8_t*)0x7fff001fed71 = t882;
    *(uint64_t*)0x7fff001fed70 = v8048;

    // 0x1810fc753: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t883;
    *(uint8_t*)0x7fff001fee26 = t884;
    *(uint8_t*)0x7fff001fee25 = t885;
    *(uint8_t*)0x7fff001fee24 = t886;
    *(uint8_t*)0x7fff001fee23 = t887;
    *(uint8_t*)0x7fff001fee22 = t888;
    *(uint8_t*)0x7fff001fee21 = t889;
    *(uint64_t*)0x7fff001fee20 = v8061;

    // 0x1810fc75c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t890;
    *(uint8_t*)0x7fff001fed8e = t891;
    *(uint8_t*)0x7fff001fed8d = t892;
    *(uint8_t*)0x7fff001fed8c = t893;
    *(uint8_t*)0x7fff001fed8b = t894;
    *(uint8_t*)0x7fff001fed8a = t895;
    *(uint8_t*)0x7fff001fed89 = t896;
    *(uint64_t*)0x7fff001fed88 = v8074;

    // 0x1810fc78a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf21a1b62cca125eb;

    // 0x1810fc7a1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf21a1b62cca125ec;

    // 0x1810fc7ab: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8133;

    // 0x1810fc7d7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v8182;

    // 0x1810fc7ed: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t897;
    *(uint8_t*)0x7fff001fedbe = t898;
    *(uint8_t*)0x7fff001fedbd = t899;
    *(uint8_t*)0x7fff001fedbc = t900;
    *(uint8_t*)0x7fff001fedbb = t901;
    *(uint8_t*)0x7fff001fedba = t902;
    *(uint8_t*)0x7fff001fedb9 = t903;
    *(uint64_t*)0x7fff001fedb8 = v8215;

    // 0x1810fc7f9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t904;
    *(uint8_t*)0x7fff001fedb6 = t905;
    *(uint8_t*)0x7fff001fedb5 = t906;
    *(uint8_t*)0x7fff001fedb4 = t907;
    *(uint8_t*)0x7fff001fedb3 = t908;
    *(uint8_t*)0x7fff001fedb2 = t909;
    *(uint8_t*)0x7fff001fedb1 = t910;
    *(uint64_t*)0x7fff001fedb0 = v8228;

    // 0x1810fc805: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t911;
    *(uint8_t*)0x7fff001fed56 = t912;
    *(uint8_t*)0x7fff001fed55 = t913;
    *(uint8_t*)0x7fff001fed54 = t914;
    *(uint8_t*)0x7fff001fed53 = t915;
    *(uint8_t*)0x7fff001fed52 = t916;
    *(uint8_t*)0x7fff001fed51 = t917;
    *(uint64_t*)0x7fff001fed50 = v8241;

    // 0x1810fc814: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t918;
    *(uint8_t*)0x7fff001fed4e = t919;
    *(uint8_t*)0x7fff001fed4d = t920;
    *(uint8_t*)0x7fff001fed4c = t921;
    *(uint8_t*)0x7fff001fed4b = t922;
    *(uint8_t*)0x7fff001fed4a = t923;
    *(uint8_t*)0x7fff001fed49 = t924;
    *(uint64_t*)0x7fff001fed48 = v8254;

    // 0x1810fc823: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t925;
    *(uint8_t*)0x7fff001fed3e = t926;
    *(uint8_t*)0x7fff001fed3d = t927;
    *(uint8_t*)0x7fff001fed3c = t928;
    *(uint8_t*)0x7fff001fed3b = t929;
    *(uint8_t*)0x7fff001fed3a = t930;
    *(uint8_t*)0x7fff001fed39 = t931;
    *(uint64_t*)0x7fff001fed38 = v8267;

    // 0x1810fc832: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t932;
    *(uint8_t*)0x7fff001fed9e = t933;
    *(uint8_t*)0x7fff001fed9d = t934;
    *(uint8_t*)0x7fff001fed9c = t935;
    *(uint8_t*)0x7fff001fed9b = t936;
    *(uint8_t*)0x7fff001fed9a = t937;
    *(uint8_t*)0x7fff001fed99 = t938;
    *(uint64_t*)0x7fff001fed98 = v8280;

    // 0x1810fc849: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t939;
    *(uint8_t*)0x7fff001fed96 = t940;
    *(uint8_t*)0x7fff001fed95 = t941;
    *(uint8_t*)0x7fff001fed94 = t942;
    *(uint8_t*)0x7fff001fed93 = t943;
    *(uint8_t*)0x7fff001fed92 = t944;
    *(uint8_t*)0x7fff001fed91 = t945;
    *(uint64_t*)0x7fff001fed90 = v8295;

    // 0x1810fc858: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t946;
    *(uint8_t*)0x7fff001feda6 = t947;
    *(uint8_t*)0x7fff001feda5 = t948;
    *(uint8_t*)0x7fff001feda4 = t949;
    *(uint8_t*)0x7fff001feda3 = t950;
    *(uint8_t*)0x7fff001feda2 = t951;
    *(uint8_t*)0x7fff001feda1 = t952;
    *(uint64_t*)0x7fff001feda0 = v8308;

    // 0x1810fc867: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8321;

    // 0x1810fc876: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t953;
    *(uint8_t*)0x7fff001fedae = t954;
    *(uint8_t*)0x7fff001fedad = t955;
    *(uint8_t*)0x7fff001fedac = t956;
    *(uint8_t*)0x7fff001fedab = t957;
    *(uint8_t*)0x7fff001fedaa = t958;
    *(uint8_t*)0x7fff001feda9 = t959;
    *(uint64_t*)0x7fff001feda8 = v8334;

    // 0x1810fc885: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x7a;
    *(uint8_t*)0x7fff001fed46 = 0xd0;
    *(uint8_t*)0x7fff001fed45 = 0xfc;
    *(uint8_t*)0x7fff001fed44 = 0x1a;
    *(uint8_t*)0x7fff001fed43 = 0x92;
    *(uint8_t*)0x7fff001fed42 = 0x3d;
    *(uint8_t*)0x7fff001fed41 = 0xfc;
    *(uint64_t*)0x7fff001fed40 = v8347;

    // 0x1810fc89a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8362;

    // 0x1810fc8b5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xde2acdc4a6a04e40;

    // 0x1810fc902: mov dword ptr [r8 + rsi], edi
    *(uint32_t*)0x7fff001fed18 = 0xc0e7efb0;

    // 0x1810fc910: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v8011;

    // 0x1810fc91a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x79522d36a06efaf0;

    // 0x1810fc948: mov qword ptr [rdi + r15], rbx
    *(uint8_t*)0x7fff001fed1f = t911;
    *(uint8_t*)0x7fff001fed1e = t912;
    *(uint8_t*)0x7fff001fed1d = t913;
    *(uint8_t*)0x7fff001fed1c = t914;
    *(uint8_t*)0x7fff001fed1b = t915;
    *(uint8_t*)0x7fff001fed1a = t916;
    *(uint8_t*)0x7fff001fed19 = t917;
    *(uint64_t*)0x7fff001fed18 = v8241;

    // 0x1810fc96d: mov qword ptr [rdi + r15], r10
    *(uint8_t*)0x7fff001fed1f = t918;
    *(uint8_t*)0x7fff001fed1e = t919;
    *(uint8_t*)0x7fff001fed1d = t920;
    *(uint8_t*)0x7fff001fed1c = t921;
    *(uint8_t*)0x7fff001fed1b = t922;
    *(uint8_t*)0x7fff001fed1a = t923;
    *(uint8_t*)0x7fff001fed19 = t924;
    *(uint64_t*)0x7fff001fed18 = v8254;

    // 0x1810fc992: mov qword ptr [rdi + r15], r14
    *(uint8_t*)0x7fff001fed1f = t946;
    *(uint8_t*)0x7fff001fed1e = t947;
    *(uint8_t*)0x7fff001fed1d = t948;
    *(uint8_t*)0x7fff001fed1c = t949;
    *(uint8_t*)0x7fff001fed1b = t950;
    *(uint8_t*)0x7fff001fed1a = t951;
    *(uint8_t*)0x7fff001fed19 = t952;
    *(uint64_t*)0x7fff001fed18 = v8308;

    // 0x1810fc9b7: mov qword ptr [rdi + r15], rdx
    *(uint64_t*)0x7fff001fed18 = v8293;

    // 0x1810fca4f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8810;

    // 0x1810fca9a: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v8087;

    // 0x1810fcaa7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x8b;
    *(uint8_t*)0x7fff001fed86 = 0x64;
    *(uint8_t*)0x7fff001fed85 = 0xc3;
    *(uint8_t*)0x7fff001fed84 = 0xba;
    *(uint8_t*)0x7fff001fed83 = 0xb;
    *(uint8_t*)0x7fff001fed82 = 0xf4;
    *(uint8_t*)0x7fff001fed81 = 0x1e;
    *(uint64_t*)0x7fff001fed80 = v8914;

    // 0x1810fcab8: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x16;
    *(uint8_t*)0x7fff001fedee = 0x9e;
    *(uint8_t*)0x7fff001feded = 0xed;
    *(uint8_t*)0x7fff001fedec = 0x76;
    *(uint8_t*)0x7fff001fedeb = 0x4a;
    *(uint8_t*)0x7fff001fedea = 0x2c;
    *(uint8_t*)0x7fff001fede9 = 0x89;
    *(uint64_t*)0x7fff001fede8 = v8394;

    // 0x1810fcb00: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v9030;

    // 0x1810fcb08: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v9049;

    // 0x1810fcb20: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v9080;

    // 0x1810fcb49: cmp rcx, rax
    *(bytes<0>*)<sym> = t960;

    // 0x1810fcb4c: adc r13d, 0
    *(bytes<0>*)<sym> = t961;

    // 0x1810fcb57: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t962;
    *(uint8_t*)0x7fff001fed66 = t963;
    *(uint8_t*)0x7fff001fed65 = t964;
    *(uint8_t*)0x7fff001fed64 = t965;
    *(uint8_t*)0x7fff001fed63 = t966;
    *(uint8_t*)0x7fff001fed62 = t967;
    *(uint8_t*)0x7fff001fed61 = t968;
    *(uint64_t*)0x7fff001fed60 = v9150;

    // 0x1810fcc4f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t969;
    *(uint8_t*)0x7fff001fedce = t970;
    *(uint8_t*)0x7fff001fedcd = t971;
    *(uint8_t*)0x7fff001fedcc = t972;
    *(uint8_t*)0x7fff001fedcb = t973;
    *(uint8_t*)0x7fff001fedca = t974;
    *(uint8_t*)0x7fff001fedc9 = t975;
    *(uint64_t*)0x7fff001fedc8 = v9428;

    // 0x1810fcc56: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x55;
    *(uint8_t*)0x7fff001fed36 = 0xaa;
    *(uint8_t*)0x7fff001fed35 = 0xae;
    *(uint8_t*)0x7fff001fed34 = 0x79;
    *(uint8_t*)0x7fff001fed33 = 0xd3;
    *(uint8_t*)0x7fff001fed32 = 0xf7;
    *(uint8_t*)0x7fff001fed31 = 0x71;
    *(uint64_t*)0x7fff001fed30 = v9447;

    // 0x1810fcc81: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed1f = t976;
    *(uint8_t*)0x7fff001fed1e = t977;
    *(uint8_t*)0x7fff001fed1d = t978;
    *(uint8_t*)0x7fff001fed1c = t979;
    *(uint8_t*)0x7fff001fed1b = t980;
    *(uint8_t*)0x7fff001fed1a = t981;
    *(uint8_t*)0x7fff001fed19 = t982;
    *(uint64_t*)0x7fff001fed18 = v9489;

    // 0x1810fcc89: mov qword ptr [r12 + rcx], rsi
    *(uint8_t*)0x7fff001fed1f = t983;
    *(uint8_t*)0x7fff001fed1e = t984;
    *(uint8_t*)0x7fff001fed1d = t985;
    *(uint8_t*)0x7fff001fed1c = t986;
    *(uint8_t*)0x7fff001fed1b = t987;
    *(uint8_t*)0x7fff001fed1a = t988;
    *(uint8_t*)0x7fff001fed19 = t989;
    *(uint64_t*)0x7fff001fed18 = v9506;

    // 0x1810fcc8d: mov qword ptr [r15 + rcx], r8
    *(uint8_t*)0x7fff001fed1f = t990;
    *(uint8_t*)0x7fff001fed1e = t991;
    *(uint8_t*)0x7fff001fed1d = t992;
    *(uint8_t*)0x7fff001fed1c = t993;
    *(uint8_t*)0x7fff001fed1b = t994;
    *(uint8_t*)0x7fff001fed1a = t995;
    *(uint8_t*)0x7fff001fed19 = t996;
    *(uint64_t*)0x7fff001fed18 = v9412;

    // 0x1810fcc98: mov qword ptr [r14 + rcx], rax
    *(uint8_t*)0x7fff001fed1f = t997;
    *(uint8_t*)0x7fff001fed1e = t998;
    *(uint8_t*)0x7fff001fed1d = t999;
    *(uint8_t*)0x7fff001fed1c = t1000;
    *(uint8_t*)0x7fff001fed1b = t1001;
    *(uint8_t*)0x7fff001fed1a = t1002;
    *(uint8_t*)0x7fff001fed19 = t1003;
    *(uint64_t*)0x7fff001fed18 = v9530;

    // 0x1810fcccb: mov qword ptr [r11 + r14], rcx
    *(uint64_t*)0x7fff001fed18 = v9587;

    // 0x1810fcce5: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe81458d76a83b654;

    // 0x1810fcd21: mov qword ptr [rsi + r14], rcx
    *(uint64_t*)0x7fff001fed18 = v9681;

    // 0x1810fcd2b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9696;

    // 0x1810fcd9a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1004;
    *(uint8_t*)0x7fff001fedde = t1005;
    *(uint8_t*)0x7fff001feddd = t1006;
    *(uint8_t*)0x7fff001feddc = t1007;
    *(uint8_t*)0x7fff001feddb = t1008;
    *(uint8_t*)0x7fff001fedda = t1009;
    *(uint8_t*)0x7fff001fedd9 = t1010;
    *(uint64_t*)0x7fff001fedd8 = v9827;

    // 0x1810fcde0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1011;
    *(uint8_t*)0x7fff001fedd6 = t1012;
    *(uint8_t*)0x7fff001fedd5 = t1013;
    *(uint8_t*)0x7fff001fedd4 = t1014;
    *(uint8_t*)0x7fff001fedd3 = t1015;
    *(uint8_t*)0x7fff001fedd2 = t1016;
    *(uint8_t*)0x7fff001fedd1 = t1017;
    *(uint64_t*)0x7fff001fedd0 = v9909;

    // 0x1810fcdfe: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t1018;
    *(uint8_t*)0x7fff001fede6 = t1019;
    *(uint8_t*)0x7fff001fede5 = t1020;
    *(uint8_t*)0x7fff001fede4 = t1021;
    *(uint8_t*)0x7fff001fede3 = t1022;
    *(uint8_t*)0x7fff001fede2 = t1023;
    *(uint8_t*)0x7fff001fede1 = t1024;
    *(uint64_t*)0x7fff001fede0 = v9949;

    // 0x1810fce13: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9979;

    // 0x1810fce3e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10031;

    // 0x1810fcf51: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10357;

    // 0x1810fcfa1: cmp r10, rcx
    *(bytes<0>*)<sym> = t1025;

    // 0x1810fcfd6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10511;

    // 0x1810fd101: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10869;

    // 0x1810fd148: mov qword ptr [rcx + r13], r15
    *(uint8_t*)0x7fff001fed1f = t1026;
    *(uint8_t*)0x7fff001fed1e = t1027;
    *(uint8_t*)0x7fff001fed1d = t1028;
    *(uint8_t*)0x7fff001fed1c = t1029;
    *(uint8_t*)0x7fff001fed1b = t1030;
    *(uint8_t*)0x7fff001fed1a = t1031;
    *(uint8_t*)0x7fff001fed19 = t1032;
    *(uint64_t*)0x7fff001fed18 = v10946;

    // 0x1810fd158: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t1033;
    *(uint8_t*)0x7fff001fedce = t1034;
    *(uint8_t*)0x7fff001fedcd = t1035;
    *(uint8_t*)0x7fff001fedcc = t1036;
    *(uint8_t*)0x7fff001fedcb = t1037;
    *(uint8_t*)0x7fff001fedca = t1038;
    *(uint8_t*)0x7fff001fedc9 = t1039;
    *(uint64_t*)0x7fff001fedc8 = v10977;

    // 0x1810fd185: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10959;

    // 0x1810fd1d6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11138;

    // 0x1810fd200: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11194;

    // 0x1810fd20b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v11216;

    // 0x1810fd222: movzx r8d, bl
    *(bytes<0>*)<sym> = t1040;
    *(bytes<0>*)<sym> = t1041;

    // 0x1810fd23d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x1e;
    *(uint8_t*)0x7fff001fedc6 = 0x58;
    *(uint8_t*)0x7fff001fedc5 = 0xb9;
    *(uint8_t*)0x7fff001fedc4 = 0xc8;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0x57;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v11291;

    // 0x1810fd263: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11340;

    // 0x1810fd2d1: and r12d, 0x1d27c
    *(bytes<0>*)<sym> = t1042;

    // 0x1810fd2da: cmp rcx, rsi
    *(bytes<0>*)<sym> = t1043;

    // 0x1810fd2e0: or eax, r12d
    *(bytes<0>*)<sym> = t1044;

    // 0x1810fd2e3: cmp rsi, r10
    *(bytes<0>*)<sym> = t1045;

    // 0x1810fd2f8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t1046;
    *(uint8_t*)0x7fff001fedf6 = t1047;
    *(uint8_t*)0x7fff001fedf5 = t1048;
    *(uint8_t*)0x7fff001fedf4 = t1049;
    *(uint8_t*)0x7fff001fedf3 = t1050;
    *(uint8_t*)0x7fff001fedf2 = t1051;
    *(uint8_t*)0x7fff001fedf1 = t1052;
    *(uint64_t*)0x7fff001fedf0 = v11525;

    // 0x1810fd303: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t1046;
    *(uint8_t*)0x7fff001fee46 = t1047;
    *(uint8_t*)0x7fff001fee45 = t1048;
    *(uint8_t*)0x7fff001fee44 = t1049;
    *(uint8_t*)0x7fff001fee43 = t1050;
    *(uint8_t*)0x7fff001fee42 = t1051;
    *(uint8_t*)0x7fff001fee41 = t1052;
    *(uint64_t*)0x7fff001fee40 = v11525;

    // 0x1810fd30a: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11551;

    // 0x1810fd30e: adc ebx, 0
    *(bytes<0>*)<sym> = t1053;

    // 0x1810fd311: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t1054;
    *(uint8_t*)0x7fff001fee7e = t1055;
    *(uint8_t*)0x7fff001fee7d = t1056;
    *(uint8_t*)0x7fff001fee7c = t1057;
    *(uint8_t*)0x7fff001fee7b = t1058;
    *(uint8_t*)0x7fff001fee7a = t1059;
    *(uint8_t*)0x7fff001fee79 = t1060;
    *(uint64_t*)0x7fff001fee78 = v11405;

    // 0x1810fd315: sub ebx, eax
    *(bytes<0>*)<sym> = t1061;

    // 0x1810fd317: add ebx, 0xe93e
    *(bytes<0>*)<sym> = t1062;

    // 0x1810fd35c: mov qword ptr [r14 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11714;

    // 0x1810fd3e8: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11435;

    // 0x1810fd420: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v11965;

    // 0x1810fd45e: mov qword ptr [r10 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t1063;
    *(uint8_t*)0x7fff001feee6 = t1064;
    *(uint8_t*)0x7fff001feee5 = t1065;
    *(uint8_t*)0x7fff001feee4 = t1066;
    *(uint8_t*)0x7fff001feee3 = t1067;
    *(uint8_t*)0x7fff001feee2 = t1068;
    *(uint8_t*)0x7fff001feee1 = t1069;
    *(uint64_t*)0x7fff001feee0 = v12038;

    // 0x1810fd4bc: mov edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t1070;

    // 0x1810fd4f7: mov qword ptr [r10 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t1071;
    *(uint8_t*)0x7fff001feefe = t1072;
    *(uint8_t*)0x7fff001feefd = t1073;
    *(uint8_t*)0x7fff001feefc = t1074;
    *(uint8_t*)0x7fff001feefb = t1075;
    *(uint8_t*)0x7fff001feefa = t1076;
    *(uint8_t*)0x7fff001feef9 = t1077;
    *(uint64_t*)0x7fff001feef8 = v12198;

    // 0x1810fd532: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t1078;
    *(uint8_t*)0x7fff001fef0e = t1079;
    *(uint8_t*)0x7fff001fef0d = t1080;
    *(uint8_t*)0x7fff001fef0c = t1081;
    *(uint8_t*)0x7fff001fef0b = t1082;
    *(uint8_t*)0x7fff001fef0a = t1083;
    *(uint8_t*)0x7fff001fef09 = t1084;
    *(uint64_t*)0x7fff001fef08 = v12247;

    // 0x1810fd54e: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t1085;
    *(uint8_t*)0x7fff001fef36 = t1086;
    *(uint8_t*)0x7fff001fef35 = t1087;
    *(uint8_t*)0x7fff001fef34 = t1088;
    *(uint8_t*)0x7fff001fef33 = t1089;
    *(uint8_t*)0x7fff001fef32 = t1090;
    *(uint8_t*)0x7fff001fef31 = t1091;
    *(uint64_t*)0x7fff001fef30 = v12282;

    // 0x1810fd56a: mov qword ptr [r10 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t1092;
    *(uint8_t*)0x7fff001fef66 = t1093;
    *(uint8_t*)0x7fff001fef65 = t1094;
    *(uint8_t*)0x7fff001fef64 = t1095;
    *(uint8_t*)0x7fff001fef63 = t1096;
    *(uint8_t*)0x7fff001fef62 = t1097;
    *(uint8_t*)0x7fff001fef61 = t1098;
    *(uint64_t*)0x7fff001fef60 = v12317;

    // 0x1810fd5ec: mov qword ptr [r10 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t1099;
    *(uint8_t*)0x7fff001fef7e = t1100;
    *(uint8_t*)0x7fff001fef7d = t1101;
    *(uint8_t*)0x7fff001fef7c = t1102;
    *(uint8_t*)0x7fff001fef7b = t1103;
    *(uint8_t*)0x7fff001fef7a = t1104;
    *(uint8_t*)0x7fff001fef79 = t1105;
    *(uint64_t*)0x7fff001fef78 = v12505;

    // 0x1810fd645: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12575;

    // 0x1810fd6f8: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12750;

    // 0x1810fd7a2: mov qword ptr [r8 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t1106;
    *(uint8_t*)0x7fff001fefbe = t1107;
    *(uint8_t*)0x7fff001fefbd = t1108;
    *(uint8_t*)0x7fff001fefbc = t1109;
    *(uint8_t*)0x7fff001fefbb = t1110;
    *(uint8_t*)0x7fff001fefba = t1111;
    *(uint8_t*)0x7fff001fefb9 = t1112;
    *(uint64_t*)0x7fff001fefb8 = v12969;

    // 0x1810fd7db: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1113;
    *(uint8_t*)0x7fff001fefde = t1114;
    *(uint8_t*)0x7fff001fefdd = t1115;
    *(uint8_t*)0x7fff001fefdc = t1116;
    *(uint8_t*)0x7fff001fefdb = t1117;
    *(uint8_t*)0x7fff001fefda = t1118;
    *(uint8_t*)0x7fff001fefd9 = t1119;
    *(uint64_t*)0x7fff001fefd8 = v13024;

    // 0x1810fd807: mov qword ptr [r8 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t1120;
    *(uint8_t*)0x7fff001fefe6 = t1121;
    *(uint8_t*)0x7fff001fefe5 = t1122;
    *(uint8_t*)0x7fff001fefe4 = t1123;
    *(uint8_t*)0x7fff001fefe3 = t1124;
    *(uint8_t*)0x7fff001fefe2 = t1125;
    *(uint8_t*)0x7fff001fefe1 = t1126;
    *(uint64_t*)0x7fff001fefe0 = v13069;

    // 0x1803e15be: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1803e15c3;

    // 0x1803e15cb: call 0x18004ef86
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1803e15d0;

    // 0x18004ef86: push r15
    *(uint8_t*)0x7fff001feff7 = t1127;
    *(uint8_t*)0x7fff001feff6 = t1128;
    *(uint8_t*)0x7fff001feff5 = t1129;
    *(uint8_t*)0x7fff001feff4 = t1130;
    *(uint8_t*)0x7fff001feff3 = t1131;
    *(uint8_t*)0x7fff001feff2 = t1132;
    *(uint8_t*)0x7fff001feff1 = t1133;
    *(uint64_t*)0x7fff001feff0 = v13302;

    // 0x18004ef88: push r14
    *(uint8_t*)0x7fff001fefef = t1134;
    *(uint8_t*)0x7fff001fefee = t1135;
    *(uint8_t*)0x7fff001fefed = t1136;
    *(uint8_t*)0x7fff001fefec = t1137;
    *(uint8_t*)0x7fff001fefeb = t1138;
    *(uint8_t*)0x7fff001fefea = t1139;
    *(uint8_t*)0x7fff001fefe9 = t1140;
    *(uint64_t*)0x7fff001fefe8 = v13306;

    // 0x18004ef8a: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1141;
    *(uint8_t*)0x7fff001fefe6 = t1142;
    *(uint8_t*)0x7fff001fefe5 = t1143;
    *(uint8_t*)0x7fff001fefe4 = t1144;
    *(uint8_t*)0x7fff001fefe3 = t1145;
    *(uint8_t*)0x7fff001fefe2 = t1146;
    *(uint8_t*)0x7fff001fefe1 = t1147;
    *(uint64_t*)0x7fff001fefe0 = v13322;

    // 0x18004ef8b: push rdi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v13280;

    // 0x18004ef8c: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1148;
    *(uint8_t*)0x7fff001fefd6 = t1149;
    *(uint8_t*)0x7fff001fefd5 = t1150;
    *(uint8_t*)0x7fff001fefd4 = t1151;
    *(uint8_t*)0x7fff001fefd3 = t1152;
    *(uint8_t*)0x7fff001fefd2 = t1153;
    *(uint8_t*)0x7fff001fefd1 = t1154;
    *(uint64_t*)0x7fff001fefd0 = v13314;

    // 0x18004efd2: cmp rbx, rdx
    *(bytes<0>*)<sym> = v13474;

    // 0x18004f02a: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x4;
    *(uint8_t*)0x7fff001fefa9 = 0xf0;
    *(uint64_t*)0x7fff001fefa8 = 0x18004f02d;

    // 0x3f8be883c50cb124: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x3f8be883c50cb126: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x3f8be883c50cb128: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x3f8be883c50cb12a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x3f8be883c50cb12c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x3f8be883c50cb12e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x3f8be883c50cb130: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x3f8be883c50cb132: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x3f8be883c50cb134: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x3f8be883c50cb136: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x3f8be883c50cb138: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x3f8be883c50cb13a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x3f8be883c50cb13c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x3f8be883c50cb13e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x3f8be883c50cb140: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0x3f8be883c50cb142: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0x3f8be883c50cb144: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0x3f8be883c50cb146: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0x3f8be883c50cb148: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0x3f8be883c50cb14a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;

    // 0x3f8be883c50cb14c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1175;
    *(uint8_t*)0x0 = t1175;

    // 0x3f8be883c50cb14e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1176;
    *(uint8_t*)0x0 = t1176;

    // 0x3f8be883c50cb150: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1177;
    *(uint8_t*)0x0 = t1177;

    // 0x3f8be883c50cb152: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1178;
    *(uint8_t*)0x0 = t1178;

    // 0x3f8be883c50cb154: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1179;
    *(uint8_t*)0x0 = t1179;

    // 0x3f8be883c50cb156: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1180;
    *(uint8_t*)0x0 = t1180;

    // 0x3f8be883c50cb158: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1181;
    *(uint8_t*)0x0 = t1181;

    // 0x3f8be883c50cb15a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1182;
    *(uint8_t*)0x0 = t1182;

    // 0x3f8be883c50cb15c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1183;
    *(uint8_t*)0x0 = t1183;

    // 0x3f8be883c50cb15e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1184;
    *(uint8_t*)0x0 = t1184;

    // 0x3f8be883c50cb160: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1185;
    *(uint8_t*)0x0 = t1185;

    // 0x3f8be883c50cb162: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1186;
    *(uint8_t*)0x0 = t1186;

    // 0x3f8be883c50cb164: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1187;
    *(uint8_t*)0x0 = t1187;

    // 0x3f8be883c50cb166: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1188;
    *(uint8_t*)0x0 = t1188;

    // 0x3f8be883c50cb168: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1189;
    *(uint8_t*)0x0 = t1189;

    // 0x3f8be883c50cb16a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1190;
    *(uint8_t*)0x0 = t1190;

    // 0x3f8be883c50cb16c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1191;
    *(uint8_t*)0x0 = t1191;

    // 0x3f8be883c50cb16e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1192;
    *(uint8_t*)0x0 = t1192;

    // 0x3f8be883c50cb170: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1193;
    *(uint8_t*)0x0 = t1193;

    // 0x3f8be883c50cb172: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1194;
    *(uint8_t*)0x0 = t1194;

    // 0x3f8be883c50cb174: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1195;
    *(uint8_t*)0x0 = t1195;
```
