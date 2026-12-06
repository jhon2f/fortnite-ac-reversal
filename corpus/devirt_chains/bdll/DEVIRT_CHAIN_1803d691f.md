# Devirtualized pseudocode — chain bdll_1803d691f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d691f` |
| seed | `0xe971ea85412aa883` |
| insns_emulated | `4000` |
| expected_insns | `3451` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180ee1689` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3454 |
| raw mem_writes | 4517 |
| stmts after lifting | 7971 |
| constant-only writes before fold | 5323 |
| constant-only writes after fold  | 5323 |
| byte-stores coalesced | 454 |
| stmts killed by DCE | 4116 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x5b1aa5
   rcx = 0x16a
   rdx = 0xafb51e1f
   r12 = 0x63ed8089
   r13 = 0xcb950
   rsp = 0x7fff001fed28
   rip = 0x180ee168b
```

## CSE common sub-expressions

```
    t1 = (v3187 - v3449)
    t2 = (v3542 + v3453)
    t3 = (v6241 ^ v6237)
    t4 = (v6243 * v6237)
    t5 = (v6254 >> 0x3c)
    t6 = (v6263 >> 0x20)
    t7 = (v6265 >> (zext<64>(extract<7:0>(v6256)) & 0x3f))
    t8 = (v6272 ^ v6250)
    t9 = (v6289 * v6237)
   t10 = (v6302 ^ v6300)
   t11 = (v6304 * v6300)
   t12 = (v6315 >> 0x3c)
   t13 = (v6324 >> 0x20)
   t14 = (v6326 >> (zext<64>(extract<7:0>(v6317)) & 0x3f))
   t15 = (v6333 ^ v6311)
   t16 = (v6340 * v6300)
   t17 = (v6347 ^ v6296)
   t18 = (v6358 ^ v6351)
   t19 = (v6369 ^ v6367)
   t20 = (v6371 * v6367)
   t21 = (v6382 >> 0x3c)
   t22 = (v6391 >> 0x20)
   t23 = (v6393 >> (zext<64>(extract<7:0>(v6384)) & 0x3f))
   t24 = (v6400 ^ v6378)
   t25 = (v6407 * v6367)
   t26 = (v6414 ^ v6296)
   t27 = (v6427 ^ v6425)
   t28 = (v6429 * v6425)
   t29 = (v6440 >> 0x3c)
   t30 = (v6449 >> 0x20)
   t31 = (v6451 >> (zext<64>(extract<7:0>(v6442)) & 0x3f))
   t32 = (v6465 ^ v6418)
   t33 = (v6467 | v6360)
   t34 = (v6458 ^ v6436)
   t35 = (v6481 * v6425)
   t36 = (v6488 ^ v6296)
   t37 = (v6499 ^ v6492)
   t38 = (v6501 | v6474)
   t39 = concat(0x0, ((v6519 == 1) ? 0x1 : 0x0))
   t40 = (v6239 ^ v6532)
   t41 = (v6534 * v6532)
   t42 = (v6545 >> 0x3c)
   t43 = (v6554 >> 0x20)
   t44 = (v6556 >> (zext<64>(extract<7:0>(v6547)) & 0x3f))
   t45 = (v6563 ^ v6541)
   t46 = (v6570 * v6532)
   t47 = (v6577 ^ v6296)
   t48 = (v6588 - v5999)
   t49 = (v6590 - v6140)
   t50 = (v6630 + v6622)
   t51 = (v6716 & v6718)
   t52 = (v6720 + v6720)
   t53 = (v6718 + v6735)
   t54 = (v6737 - v6727)
   t55 = (v6749 & v6751)
   t56 = (v6739 & v6751)
   t57 = (v6778 >> 0x2a)
   t58 = (v6798 >> 0x29)
   t59 = zext<?>(v6809)
   t60 = zext<?>(v6812)
   t61 = zext<?>(v6828)
   t62 = zext<?>(v6831)
   t63 = (v6741 & v6751)
   t64 = zext<?>(v6855)
   t65 = zext<?>(v6864)
   t66 = (v6865 << 0x2a)
   t67 = (v6873 | v6840)
   t68 = (v6887 * v6889)
   t69 = (v6891 - v6880)
   t70 = (v6889 - v6880)
   t71 = (v6909 - v6905)
   t72 = (v6905 + v6880)
   t73 = (v6976 + v6927)
   t74 = (v7203 & v6800)
   t75 = (v7205 + v7205)
   t76 = (v7195 + v6800)
   t77 = (v7220 - v7212)
   t78 = zext<?>(v7241)
   t79 = (v7249 - v6880)
   t80 = (v6880 + v7270)
   t81 = (v7222 & v7282)
   t82 = zext<?>(v7308)
   t83 = (v7224 & v7282)
   t84 = zext<?>(v7332)
   t85 = (v7333 << 0x2a)
   t86 = (v7341 | v7317)
   t87 = (v7355 - v7274)
   t88 = -(v7274)
   t89 = (v7274 + v7365)
   t90 = (v7371 - v7365)
   t91 = (v7365 + v7270)
   t92 = (v7251 - v7395)
   t93 = (v7606 - v7560)
   t94 = (v7560 + v7616)
   t95 = (v7599 - v7657)
   t96 = (v7665 + v7650)
   t97 = (v7683 - v7657)
   t98 = (v7696 - v7692)
   t99 = (v7712 + v7704)
  t100 = (v7616 + v7692)
  t101 = (v7608 - v7722)
  t102 = (v7692 + v7657)
  t103 = (v7348 - v7909)
  t104 = (v7923 * v7909)
  t105 = (v7909 + v7919)
  t106 = (v7925 - v7919)
  t107 = (v6581 - v8302)
  t108 = (v8352 + v8344)
  t109 = (v8811 * v8809)
  t110 = (v8817 >> 0x20)
  t111 = (v8826 >> 0x3c)
  t112 = (v8819 >> (zext<64>(extract<7:0>(v8828)) & 0x3f))
  t113 = (v9699 ^ v9697)
  t114 = (v9701 * v9697)
  t115 = (v9712 >> 0x3c)
  t116 = (v9721 >> 0x20)
  t117 = (v9723 >> (zext<64>(extract<7:0>(v9714)) & 0x3f))
  t118 = (v9730 ^ v9708)
  t119 = (v9766 * v9697)
  t120 = (v9779 ^ v9777)
  t121 = (v9781 * v9777)
  t122 = (v9792 >> 0x3c)
  t123 = (v9801 >> 0x20)
  t124 = (v9803 >> (zext<64>(extract<7:0>(v9794)) & 0x3f))
  t125 = (v9810 ^ v9788)
  t126 = (v9817 * v9777)
  t127 = (v9824 ^ v9773)
  t128 = (v9835 ^ v9828)
  t129 = (v9846 ^ v9844)
  t130 = (v9861 * v9844)
  t131 = (v9872 >> 0x3c)
  t132 = (v9881 >> 0x20)
  t133 = (v9883 >> (zext<64>(extract<7:0>(v9874)) & 0x3f))
  t134 = (v9890 ^ v9868)
  t135 = (v9897 * v9844)
  t136 = (v9904 ^ v9773)
  t137 = (v9926 ^ v9908)
  t138 = (v9928 | v9837)
  t139 = (v9944 ^ v9942)
  t140 = (v9946 * v9942)
  t141 = (v9957 >> 0x3c)
  t142 = (v9966 >> 0x20)
  t143 = (v9968 >> (zext<64>(extract<7:0>(v9959)) & 0x3f))
  t144 = (v9977 ^ v9953)
  t145 = (v9984 * v9942)
  t146 = (v9991 ^ v9773)
  t147 = (v10002 ^ v9995)
  t148 = (v10004 | v9935)
  t149 = concat(0x0, ((v10016 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v10022)
  t151 = concat(extract<63:8>(v9935), 0x1)
  t152 = (v10410 ^ v10408)
  t153 = (v10414 * v10408)
  t154 = (v10425 >> 0x3c)
  t155 = (v10434 >> 0x20)
  t156 = (v10436 >> (zext<64>(extract<7:0>(v10427)) & 0x3f))
  t157 = (v10452 ^ v10450)
  t158 = (v10454 * v10450)
  t159 = (v10465 >> 0x3c)
  t160 = (v10474 >> 0x20)
  t161 = (v10476 >> (zext<64>(extract<7:0>(v10467)) & 0x3f))
  t162 = (v10443 ^ v10421)
  t163 = (v10490 * v10408)
  t164 = (v10483 ^ v10461)
  t165 = (v10501 * v10450)
  t166 = (v10497 ^ v10508)
  t167 = (v10519 ^ v10512)
  t168 = (v10541 ^ v10528)
  t169 = (v10543 * v10528)
  t170 = (v10554 >> 0x3c)
  t171 = (v10563 >> 0x20)
  t172 = (v10565 >> (zext<64>(extract<7:0>(v10556)) & 0x3f))
  t173 = (v10572 ^ v10550)
  t174 = (v10579 * v10528)
  t175 = (v10586 ^ v10508)
  t176 = (v10610 ^ v10590)
  t177 = (v10612 | v10521)
  t178 = concat(extract<63:8>(v10521), ((v10633 == 1) ? 0x1 : 0x0))
  t179 = (v10639 ^ v10637)
  t180 = (v10641 * v10637)
  t181 = (v10652 >> 0x3c)
  t182 = (v10661 >> 0x20)
  t183 = (v10663 >> (zext<64>(extract<7:0>(v10654)) & 0x3f))
  t184 = (v10670 ^ v10648)
  t185 = (v10677 * v10637)
  t186 = concat(extract<63:8>(v10521), 0x0)
  t187 = (v10684 ^ v10597)
  t188 = concat(0x0, ((v10710 == 1) ? 0x1 : 0x0))
  t189 = (v10030 | v9737)
  t190 = (v10767 | v10754)
  t191 = (v10845 * v10827)
  t192 = (v10851 + v10847)
  t193 = (v10853 * v8835)
  t194 = (v14485 ^ v14483)
  t195 = (v14487 * v14483)
  t196 = (v14498 >> 0x3c)
  t197 = (v14507 >> 0x20)
  t198 = (v14509 >> (zext<64>(extract<7:0>(v14500)) & 0x3f))
  t199 = (v14516 ^ v14494)
  t200 = (v14530 * v14483)
  t201 = (v14537 ^ v9773)
  t202 = (v14596 - v14588)
  t203 = (v14606 + v14598)
  t204 = (v14608 * v10023)
  t205 = (v14616 + v14588)
  t206 = (v14697 - v14620)
  t207 = (v14713 - v14620)
  t208 = (v14715 - v14709)
  t209 = (v14735 ^ v14731)
  t210 = (v14737 * v14731)
  t211 = (v14748 >> 0x3c)
  t212 = (v14757 >> 0x20)
  t213 = (v14759 >> (zext<64>(extract<7:0>(v14750)) & 0x3f))
  t214 = (v14773 + v14723)
  t215 = (v14766 ^ v14744)
  t216 = (v14783 * v14731)
  t217 = (v14790 ^ v10508)
  t218 = (v14818 + v14620)
  t219 = (v14828 - v14620)
  t220 = (v14830 - v14709)
  t221 = (v14854 - v14820)
  t222 = (v14876 + v14868)
  t223 = (v14820 + v10876)
  t224 = (v14902 + v14894)
  t225 = (v14935 * v14937)
  t226 = (v14937 - v14943)
  t227 = (v14953 + v14943)
  t228 = (v14939 - v14957)
  t229 = (v14979 - v14957)
  t230 = (v15179 - v15175)
  t231 = (v15189 + v15181)
  t232 = (v15220 * v15191)
  t233 = (v15175 + v15222)
  t234 = (v15238 - v15226)
  t235 = (v15212 + v15244)
  t236 = (v15240 - v15226)
  t237 = (v15264 - v15260)
  t238 = (v15280 + v15272)
  t239 = (v15191 - v15234)
  t240 = (v15290 - v15260)
  t241 = (v15260 + v15226)
  t242 = (v15336 + v15328)
  t243 = (v15369 * v14733)
  t244 = zext<?>(v15377)
  t245 = zext<?>(v15382)
  t246 = zext<?>(v15390)
  t247 = zext<?>(v15398)
  t248 = zext<?>(v15401)
  t249 = zext<?>(v15409)
  t250 = (v15412 >> 0x18)
  t251 = zext<?>(v15421)
  t252 = zext<?>(v15424)
  t253 = zext<?>(v15434)
  t254 = zext<?>(v15442)
  t255 = zext<?>(v15445)
  t256 = zext<?>(v15453)
  t257 = zext<?>(v15456)
  t258 = zext<?>(v15459)
  t259 = zext<?>(v15467)
  t260 = zext<?>(v15475)
  t261 = zext<?>(v15483)
  t262 = zext<?>(v15499)
  t263 = (v15500 << 0x18)
  t264 = (v15410 | v15510)
  t265 = (v15524 >> 0x30)
  t266 = zext<?>(v15533)
  t267 = zext<?>(v15536)
  t268 = zext<?>(v15544)
  t269 = zext<?>(v15552)
  t270 = zext<?>(v15560)
  t271 = zext<?>(v15563)
  t272 = zext<?>(v15571)
  t273 = zext<?>(v15576)
  t274 = zext<?>(v15592)
  t275 = concat(0x0, (((~(v15610) & ~(v15614)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v15652)
  t277 = (v15661 & v15517)
  t278 = (v15653 << 0x30)
  t279 = (v15663 | v15670)
  t280 = (v15684 * v15677)
  t281 = (v15690 * v15677)
  t282 = (v15686 + v15714)
  t283 = (v15704 - v15714)
  t284 = (v15726 * v15734)
  t285 = (v15736 + v15718)
  t286 = (v15776 * v15774)
  t287 = (v15782 + v15778)
  t288 = (v15784 + v15770)
  t289 = (v15800 * v15375)
  t290 = (v15371 + v15811)
  t291 = (v15807 - v15811)
  t292 = (v15823 * v15734)
  t293 = (v15831 + v15815)
  t294 = (v15863 - v15865)
  t295 = (v15875 + v15867)
  t296 = (v15939 | v15712)
  t297 = (v15948 * v15931)
  t298 = (v15959 - v15955)
  t299 = (v15975 + v15967)
  t300 = (v15955 + v15912)
  t301 = (v15993 + v15985)
  t302 = (v21415 * v10827)
  t303 = (v21423 + v21407)
  t304 = (v21508 * v21516)
  t305 = (v21488 - v21518)
  t306 = (v21532 + v21530)
  t307 = (v21563 - v21518)
  t308 = (v21593 + v21585)
  t309 = (v21518 + v21498)
  t310 = (v21623 + v21615)
  t311 = (v21658 - v21668)
  t312 = (v21678 + v21670)
  t313 = (v21670 + v14794)
  t314 = (v21710 + v21702)
  t315 = (v21720 + v21496)
  t316 = (v21740 + v21738)
  t317 = (v21805 * v21516)
  t318 = (v21795 - v21813)
  t319 = (v21825 + v21817)
  t320 = (v21817 - v21835)
  t321 = (v21847 + v21839)
  t322 = (v21869 + v21861)
  t323 = (v21891 + v21883)
  t324 = (v21905 + v21813)
  t325 = (v21913 + v21835)
  t326 = (v21953 + v21945)
  t327 = (v21955 + v14916)
  t328 = (v22171 * v22169)
  t329 = (v22177 >> 0x20)
  t330 = (v22186 >> 0x3c)
  t331 = (v22179 >> (zext<64>(extract<7:0>(v22188)) & 0x3f))
  t332 = (v22993 * v22976)
  t333 = zext<?>(v23001)
  t334 = zext<?>(v23004)
  t335 = zext<?>(v23012)
  t336 = zext<?>(v23015)
  t337 = (v23032 >> 0x18)
  t338 = zext<?>(v23043)
  t339 = zext<?>(v23057)
  t340 = concat(0x0, (((~(v23074) & ~(v23078)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v23082)
  t342 = zext<?>(v23091)
  t343 = zext<?>(v23096)
  t344 = (v23092 << 0x18)
  t345 = (v23016 | v23104)
  t346 = (v23125 >> 0x30)
  t347 = zext<?>(v23145)
  t348 = concat(0x0, (((~(v23163) & ~(v23167)) == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v23182)
  t350 = zext<?>(v23193)
  t351 = concat(0x0, ((v23216 == 1) ? 0x1 : 0x0))
  t352 = zext<?>(v23220)
  t353 = zext<?>(v23228)
  t354 = zext<?>(v23236)
  t355 = (v23237 << 0x30)
  t356 = (v23111 & v23252)
  t357 = (v23254 | v23245)
  t358 = (v23506 - v23261)
  t359 = zext<?>(v23822)
  t360 = zext<?>(v23825)
  t361 = zext<?>(v23834)
  t362 = zext<?>(v23844)
  t363 = zext<?>(v23853)
  t364 = concat(0x0, (((~(v23888) & ~(v23892)) == 1) ? 0x1 : 0x0))
  t365 = concat(0x0, (((~(v23912) & ~(v23916)) == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v23922)
  t367 = zext<?>(v23933)
  t368 = zext<?>(v23942)
  t369 = (v23943 << 0x18)
  t370 = (v23854 | v23953)
  t371 = zext<?>(v23969)
  t372 = zext<?>(v23980)
  t373 = zext<?>(v23988)
  t374 = concat(0x0, (((~(v24012) & ~(v24016)) == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v24020)
  t376 = zext<?>(v24042)
  t377 = zext<?>(v24051)
  t378 = concat(0x0, ((v24076 == 1) ? 0x1 : 0x0))
  t379 = zext<?>(v24080)
  t380 = zext<?>(v24088)
  t381 = concat(0x0, (((~(v24105) & ~(v24109)) == 1) ? 0x1 : 0x0))
  t382 = zext<?>(v24113)
  t383 = zext<?>(v24122)
  t384 = zext<?>(v24131)
  t385 = concat(0x0, ((v24152 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v24156)
  t387 = zext<?>(v24164)
  t388 = zext<?>(v24180)
  t389 = zext<?>(v24189)
  t390 = (v24190 << 0x30)
  t391 = (v23960 & v24205)
  t392 = (v24207 | v24198)
  t393 = (v24223 ^ v24221)
  t394 = (v24238 * v24221)
  t395 = (v24249 >> 0x3c)
  t396 = (v24258 >> 0x20)
  t397 = (v24260 >> (zext<64>(extract<7:0>(v24251)) & 0x3f))
  t398 = (v24267 ^ v24245)
  t399 = (v24274 * v24221)
  t400 = (v24225 ^ v24285)
  t401 = (v24287 * v24285)
  t402 = (v24298 >> 0x3c)
  t403 = (v24307 >> 0x20)
  t404 = (v24309 >> (zext<64>(extract<7:0>(v24300)) & 0x3f))
  t405 = (v24316 ^ v24294)
  t406 = (v24323 * v24285)
  t407 = zext<?>(v24334)
  t408 = zext<?>(v24337)
  t409 = (v24330 ^ v24281)
  t410 = (v24352 ^ v24345)
  t411 = (v24361 + v24354)
  t412 = zext<?>(v24373)
  t413 = zext<?>(v24383)
  t414 = zext<?>(v24402)
  t415 = zext<?>(v24411)
  t416 = zext<?>(v24418)
  t417 = zext<?>(v24426)
  t418 = zext<?>(v24441)
  t419 = zext<?>(v24448)
  t420 = zext<?>(v24456)
  t421 = zext<?>(v24467)
  t422 = zext<?>(v24480)
  t423 = zext<?>(v24492)
  t424 = zext<?>(v24500)
  t425 = zext<?>(v24503)
  t426 = zext<?>(v24512)
  t427 = (v24363 >> 0x18)
  t428 = zext<?>(v24534)
  t429 = zext<?>(v24539)
  t430 = zext<?>(v24544)
  t431 = zext<?>(v24555)
  t432 = zext<?>(v24560)
  t433 = zext<?>(v24569)
  t434 = zext<?>(v24577)
  t435 = zext<?>(v24586)
  t436 = zext<?>(v24594)
  t437 = concat(extract<63:8>(v24476), (extract<7:0>(v24337) ^ 0xa7))
  t438 = concat(extract<63:8>(v24476), ((extract<7:0>(v24337) ^ 0xa7) + 0x16))
  t439 = concat(extract<63:8>(v24478), (extract<7:0>(v24337) ^ 0x7d))
  t440 = concat(extract<63:8>(v24478), ((extract<7:0>(v24337) ^ 0x7d) + 0xea))
  t441 = zext<?>(v24633)
  t442 = zext<?>(v24636)
  t443 = zext<?>(v24646)
  t444 = zext<?>(v24654)
  t445 = extract<63:56>(v2059)
  t446 = extract<55:48>(v2059)
  t447 = extract<47:40>(v2059)
  t448 = extract<39:32>(v2059)
  t449 = extract<31:24>(v2059)
  t450 = extract<23:16>(v2059)
  t451 = extract<15:8>(v2059)
  t452 = extract<63:56>(v2050)
  t453 = extract<55:48>(v2050)
  t454 = extract<47:40>(v2050)
  t455 = extract<39:32>(v2050)
  t456 = extract<31:24>(v2050)
  t457 = extract<23:16>(v2050)
  t458 = extract<15:8>(v2050)
  t459 = extract<63:56>(v2056)
  t460 = extract<55:48>(v2056)
  t461 = extract<47:40>(v2056)
  t462 = extract<39:32>(v2056)
  t463 = extract<31:24>(v2056)
  t464 = extract<23:16>(v2056)
  t465 = extract<15:8>(v2056)
  t466 = extract<63:56>(v2048)
  t467 = extract<55:48>(v2048)
  t468 = extract<47:40>(v2048)
  t469 = extract<39:32>(v2048)
  t470 = extract<31:24>(v2048)
  t471 = extract<23:16>(v2048)
  t472 = extract<15:8>(v2048)
  t473 = extract<63:56>(v2049)
  t474 = extract<55:48>(v2049)
  t475 = extract<47:40>(v2049)
  t476 = extract<39:32>(v2049)
  t477 = extract<31:24>(v2049)
  t478 = extract<23:16>(v2049)
  t479 = extract<15:8>(v2049)
  t480 = extract<63:56>(v2055)
  t481 = extract<55:48>(v2055)
  t482 = extract<47:40>(v2055)
  t483 = extract<39:32>(v2055)
  t484 = extract<31:24>(v2055)
  t485 = extract<23:16>(v2055)
  t486 = extract<15:8>(v2055)
  t487 = extract<63:56>(v2054)
  t488 = extract<55:48>(v2054)
  t489 = extract<47:40>(v2054)
  t490 = extract<39:32>(v2054)
  t491 = extract<31:24>(v2054)
  t492 = extract<23:16>(v2054)
  t493 = extract<15:8>(v2054)
  t494 = extract<63:56>(v2051)
  t495 = extract<55:48>(v2051)
  t496 = extract<47:40>(v2051)
  t497 = extract<39:32>(v2051)
  t498 = extract<31:24>(v2051)
  t499 = extract<23:16>(v2051)
  t500 = extract<15:8>(v2051)
  t501 = extract<63:56>(v2247)
  t502 = extract<55:48>(v2247)
  t503 = extract<47:40>(v2247)
  t504 = extract<39:32>(v2247)
  t505 = extract<31:24>(v2247)
  t506 = extract<23:16>(v2247)
  t507 = extract<15:8>(v2247)
  t508 = extract<63:56>(v2058)
  t509 = extract<55:48>(v2058)
  t510 = extract<47:40>(v2058)
  t511 = extract<39:32>(v2058)
  t512 = extract<31:24>(v2058)
  t513 = extract<23:16>(v2058)
  t514 = extract<15:8>(v2058)
  t515 = extract<63:56>(v2053)
  t516 = extract<55:48>(v2053)
  t517 = extract<47:40>(v2053)
  t518 = extract<39:32>(v2053)
  t519 = extract<31:24>(v2053)
  t520 = extract<23:16>(v2053)
  t521 = extract<15:8>(v2053)
  t522 = extract<63:56>(v2057)
  t523 = extract<55:48>(v2057)
  t524 = extract<47:40>(v2057)
  t525 = extract<39:32>(v2057)
  t526 = extract<31:24>(v2057)
  t527 = extract<23:16>(v2057)
  t528 = extract<15:8>(v2057)
  t529 = extract<63:56>(v3031)
  t530 = extract<55:48>(v3031)
  t531 = extract<47:40>(v3031)
  t532 = extract<39:32>(v3031)
  t533 = extract<31:24>(v3031)
  t534 = extract<23:16>(v3031)
  t535 = extract<15:8>(v3031)
  t536 = extract<63:56>(v3044)
  t537 = extract<55:48>(v3044)
  t538 = extract<47:40>(v3044)
  t539 = extract<39:32>(v3044)
  t540 = extract<31:24>(v3044)
  t541 = extract<23:16>(v3044)
  t542 = extract<15:8>(v3044)
  t543 = extract<63:56>(v3070)
  t544 = extract<55:48>(v3070)
  t545 = extract<47:40>(v3070)
  t546 = extract<39:32>(v3070)
  t547 = extract<31:24>(v3070)
  t548 = extract<23:16>(v3070)
  t549 = extract<15:8>(v3070)
  t550 = extract<63:56>(v3083)
  t551 = extract<55:48>(v3083)
  t552 = extract<47:40>(v3083)
  t553 = extract<39:32>(v3083)
  t554 = extract<31:24>(v3083)
  t555 = extract<23:16>(v3083)
  t556 = extract<15:8>(v3083)
  t557 = extract<63:56>(v3096)
  t558 = extract<55:48>(v3096)
  t559 = extract<47:40>(v3096)
  t560 = extract<39:32>(v3096)
  t561 = extract<31:24>(v3096)
  t562 = extract<23:16>(v3096)
  t563 = extract<15:8>(v3096)
  t564 = extract<63:56>(v3109)
  t565 = extract<55:48>(v3109)
  t566 = extract<47:40>(v3109)
  t567 = extract<39:32>(v3109)
  t568 = extract<31:24>(v3109)
  t569 = extract<23:16>(v3109)
  t570 = extract<15:8>(v3109)
  t571 = extract<63:56>(v3135)
  t572 = extract<55:48>(v3135)
  t573 = extract<47:40>(v3135)
  t574 = extract<39:32>(v3135)
  t575 = extract<31:24>(v3135)
  t576 = extract<23:16>(v3135)
  t577 = extract<15:8>(v3135)
  t578 = extract<63:56>(v3148)
  t579 = extract<55:48>(v3148)
  t580 = extract<47:40>(v3148)
  t581 = extract<39:32>(v3148)
  t582 = extract<31:24>(v3148)
  t583 = extract<23:16>(v3148)
  t584 = extract<15:8>(v3148)
  t585 = extract<63:56>(v3161)
  t586 = extract<55:48>(v3161)
  t587 = extract<47:40>(v3161)
  t588 = extract<39:32>(v3161)
  t589 = extract<31:24>(v3161)
  t590 = extract<23:16>(v3161)
  t591 = extract<15:8>(v3161)
  t592 = extract<63:56>(v3174)
  t593 = extract<55:48>(v3174)
  t594 = extract<47:40>(v3174)
  t595 = extract<39:32>(v3174)
  t596 = extract<31:24>(v3174)
  t597 = extract<23:16>(v3174)
  t598 = extract<15:8>(v3174)
  t599 = extract<63:56>(v6753)
  t600 = extract<55:48>(v6753)
  t601 = extract<47:40>(v6753)
  t602 = extract<39:32>(v6753)
  t603 = extract<31:24>(v6753)
  t604 = extract<23:16>(v6753)
  t605 = extract<15:8>(v6753)
  t606 = extract<63:56>(v6780)
  t607 = extract<55:48>(v6780)
  t608 = extract<47:40>(v6780)
  t609 = extract<39:32>(v6780)
  t610 = extract<31:24>(v6780)
  t611 = extract<23:16>(v6780)
  t612 = extract<15:8>(v6780)
  t613 = extract<31:0>(v6802)
  t614 = (v6809 & 0x3effdd)
  t615 = (v6771 - v6735)
  t616 = extract<31:0>(v6780)
  t617 = (v6828 + zext<?>(v6822))
  t618 = (v6771 - v6840)
  t619 = (v6831 - (v6812 + zext<?>(v6849)))
  t620 = (v6855 + 0x1f7fee)
  t621 = extract<63:56>(v6980)
  t622 = extract<55:48>(v6980)
  t623 = extract<47:40>(v6980)
  t624 = extract<39:32>(v6980)
  t625 = extract<31:24>(v6980)
  t626 = extract<23:16>(v6980)
  t627 = extract<15:8>(v6980)
  t628 = extract<63:56>(v7100)
  t629 = extract<55:48>(v7100)
  t630 = extract<47:40>(v7100)
  t631 = extract<39:32>(v7100)
  t632 = extract<31:24>(v7100)
  t633 = extract<23:16>(v7100)
  t634 = extract<15:8>(v7100)
  t635 = (0x4573b3 & extract<31:0>(v6802))
  t636 = (v7284 - v6753)
  t637 = ((0x22b9d9 + extract<31:0>(v6780)) + zext<?>(v7302))
  t638 = (v7284 - v7317)
  t639 = (v7308 - (v7241 + zext<?>(v7326)))
  t640 = extract<63:56>(v7497)
  t641 = extract<55:48>(v7497)
  t642 = extract<47:40>(v7497)
  t643 = extract<39:32>(v7497)
  t644 = extract<31:24>(v7497)
  t645 = extract<23:16>(v7497)
  t646 = extract<15:8>(v7497)
  t647 = extract<63:56>(v8055)
  t648 = extract<55:48>(v8055)
  t649 = extract<47:40>(v8055)
  t650 = extract<39:32>(v8055)
  t651 = extract<31:24>(v8055)
  t652 = extract<23:16>(v8055)
  t653 = extract<15:8>(v8055)
  t654 = extract<63:56>(v8068)
  t655 = extract<55:48>(v8068)
  t656 = extract<47:40>(v8068)
  t657 = extract<39:32>(v8068)
  t658 = extract<31:24>(v8068)
  t659 = extract<23:16>(v8068)
  t660 = extract<15:8>(v8068)
  t661 = extract<63:56>(v8081)
  t662 = extract<55:48>(v8081)
  t663 = extract<47:40>(v8081)
  t664 = extract<39:32>(v8081)
  t665 = extract<31:24>(v8081)
  t666 = extract<23:16>(v8081)
  t667 = extract<15:8>(v8081)
  t668 = extract<63:56>(v7836)
  t669 = extract<55:48>(v7836)
  t670 = extract<47:40>(v7836)
  t671 = extract<39:32>(v7836)
  t672 = extract<31:24>(v7836)
  t673 = extract<23:16>(v7836)
  t674 = extract<15:8>(v7836)
  t675 = extract<63:56>(v7905)
  t676 = extract<55:48>(v7905)
  t677 = extract<47:40>(v7905)
  t678 = extract<39:32>(v7905)
  t679 = extract<31:24>(v7905)
  t680 = extract<23:16>(v7905)
  t681 = extract<15:8>(v7905)
  t682 = extract<63:56>(v7958)
  t683 = extract<55:48>(v7958)
  t684 = extract<47:40>(v7958)
  t685 = extract<39:32>(v7958)
  t686 = extract<31:24>(v7958)
  t687 = extract<23:16>(v7958)
  t688 = extract<15:8>(v7958)
  t689 = extract<63:56>(v7982)
  t690 = extract<55:48>(v7982)
  t691 = extract<47:40>(v7982)
  t692 = extract<39:32>(v7982)
  t693 = extract<31:24>(v7982)
  t694 = extract<23:16>(v7982)
  t695 = extract<15:8>(v7982)
  t696 = extract<63:56>(v8010)
  t697 = extract<55:48>(v8010)
  t698 = extract<47:40>(v8010)
  t699 = extract<39:32>(v8010)
  t700 = extract<31:24>(v8010)
  t701 = extract<23:16>(v8010)
  t702 = extract<15:8>(v8010)
  t703 = extract<63:56>(v8208)
  t704 = extract<55:48>(v8208)
  t705 = extract<47:40>(v8208)
  t706 = extract<39:32>(v8208)
  t707 = extract<31:24>(v8208)
  t708 = extract<23:16>(v8208)
  t709 = extract<15:8>(v8208)
  t710 = extract<63:56>(v8659)
  t711 = extract<55:48>(v8659)
  t712 = extract<47:40>(v8659)
  t713 = extract<39:32>(v8659)
  t714 = extract<31:24>(v8659)
  t715 = extract<23:16>(v8659)
  t716 = extract<15:8>(v8659)
  t717 = extract<63:56>(v8663)
  t718 = extract<55:48>(v8663)
  t719 = extract<47:40>(v8663)
  t720 = extract<39:32>(v8663)
  t721 = extract<31:24>(v8663)
  t722 = extract<23:16>(v8663)
  t723 = extract<15:8>(v8663)
  t724 = extract<63:56>(v8683)
  t725 = extract<55:48>(v8683)
  t726 = extract<47:40>(v8683)
  t727 = extract<39:32>(v8683)
  t728 = extract<31:24>(v8683)
  t729 = extract<23:16>(v8683)
  t730 = extract<15:8>(v8683)
  t731 = extract<63:56>(v8637)
  t732 = extract<55:48>(v8637)
  t733 = extract<47:40>(v8637)
  t734 = extract<39:32>(v8637)
  t735 = extract<31:24>(v8637)
  t736 = extract<23:16>(v8637)
  t737 = extract<15:8>(v8637)
  t738 = extract<63:56>(v8671)
  t739 = extract<55:48>(v8671)
  t740 = extract<47:40>(v8671)
  t741 = extract<39:32>(v8671)
  t742 = extract<31:24>(v8671)
  t743 = extract<23:16>(v8671)
  t744 = extract<15:8>(v8671)
  t745 = extract<63:56>(v8864)
  t746 = extract<55:48>(v8864)
  t747 = extract<47:40>(v8864)
  t748 = extract<39:32>(v8864)
  t749 = extract<31:24>(v8864)
  t750 = extract<23:16>(v8864)
  t751 = extract<15:8>(v8864)
  t752 = extract<63:56>(v8835)
  t753 = extract<55:48>(v8835)
  t754 = extract<47:40>(v8835)
  t755 = extract<39:32>(v8835)
  t756 = extract<31:24>(v8835)
  t757 = extract<23:16>(v8835)
  t758 = extract<15:8>(v8835)
  t759 = extract<63:56>(v8861)
  t760 = extract<55:48>(v8861)
  t761 = extract<47:40>(v8861)
  t762 = extract<39:32>(v8861)
  t763 = extract<31:24>(v8861)
  t764 = extract<23:16>(v8861)
  t765 = extract<15:8>(v8861)
  t766 = extract<63:56>(v8828)
  t767 = extract<55:48>(v8828)
  t768 = extract<47:40>(v8828)
  t769 = extract<39:32>(v8828)
  t770 = extract<31:24>(v8828)
  t771 = extract<23:16>(v8828)
  t772 = extract<15:8>(v8828)
  t773 = extract<63:56>(v8653)
  t774 = extract<55:48>(v8653)
  t775 = extract<47:40>(v8653)
  t776 = extract<39:32>(v8653)
  t777 = extract<31:24>(v8653)
  t778 = extract<23:16>(v8653)
  t779 = extract<15:8>(v8653)
  t780 = extract<63:56>(v8879)
  t781 = extract<55:48>(v8879)
  t782 = extract<47:40>(v8879)
  t783 = extract<39:32>(v8879)
  t784 = extract<31:24>(v8879)
  t785 = extract<23:16>(v8879)
  t786 = extract<15:8>(v8879)
  t787 = extract<63:56>(v8876)
  t788 = extract<55:48>(v8876)
  t789 = extract<47:40>(v8876)
  t790 = extract<39:32>(v8876)
  t791 = extract<31:24>(v8876)
  t792 = extract<23:16>(v8876)
  t793 = extract<15:8>(v8876)
  t794 = extract<63:56>(v8665)
  t795 = extract<55:48>(v8665)
  t796 = extract<47:40>(v8665)
  t797 = extract<39:32>(v8665)
  t798 = extract<31:24>(v8665)
  t799 = extract<23:16>(v8665)
  t800 = extract<15:8>(v8665)
  t801 = extract<63:56>(v9071)
  t802 = extract<55:48>(v9071)
  t803 = extract<47:40>(v9071)
  t804 = extract<39:32>(v9071)
  t805 = extract<31:24>(v9071)
  t806 = extract<23:16>(v9071)
  t807 = extract<15:8>(v9071)
  t808 = extract<63:56>(v8873)
  t809 = extract<55:48>(v8873)
  t810 = extract<47:40>(v8873)
  t811 = extract<39:32>(v8873)
  t812 = extract<31:24>(v8873)
  t813 = extract<23:16>(v8873)
  t814 = extract<15:8>(v8873)
  t815 = extract<63:56>(v8693)
  t816 = extract<55:48>(v8693)
  t817 = extract<47:40>(v8693)
  t818 = extract<39:32>(v8693)
  t819 = extract<31:24>(v8693)
  t820 = extract<23:16>(v8693)
  t821 = extract<15:8>(v8693)
  t822 = extract<63:56>(v9616)
  t823 = extract<55:48>(v9616)
  t824 = extract<47:40>(v9616)
  t825 = extract<39:32>(v9616)
  t826 = extract<31:24>(v9616)
  t827 = extract<23:16>(v9616)
  t828 = extract<15:8>(v9616)
  t829 = extract<63:56>(v9773)
  t830 = extract<55:48>(v9773)
  t831 = extract<47:40>(v9773)
  t832 = extract<39:32>(v9773)
  t833 = extract<31:24>(v9773)
  t834 = extract<23:16>(v9773)
  t835 = extract<15:8>(v9773)
  t836 = (extract<31:0>(v10020) & 0x1)
  t837 = extract<63:56>(v10023)
  t838 = extract<55:48>(v10023)
  t839 = extract<47:40>(v10023)
  t840 = extract<39:32>(v10023)
  t841 = extract<31:24>(v10022)
  t842 = extract<23:16>(v10022)
  t843 = extract<15:8>(v10022)
  t844 = extract<63:56>(v10412)
  t845 = extract<55:48>(v10412)
  t846 = extract<47:40>(v10412)
  t847 = extract<39:32>(v10412)
  t848 = extract<31:24>(v10412)
  t849 = extract<23:16>(v10412)
  t850 = extract<15:8>(v10412)
  t851 = extract<63:56>(v10508)
  t852 = extract<55:48>(v10508)
  t853 = extract<47:40>(v10508)
  t854 = extract<39:32>(v10508)
  t855 = extract<31:24>(v10508)
  t856 = extract<23:16>(v10508)
  t857 = extract<15:8>(v10508)
  t858 = (v10695 - v10702)
  t859 = extract<63:56>(v10736)
  t860 = extract<55:48>(v10736)
  t861 = extract<47:40>(v10736)
  t862 = extract<39:32>(v10736)
  t863 = extract<31:24>(v10736)
  t864 = extract<23:16>(v10736)
  t865 = extract<15:8>(v10736)
  t866 = extract<63:56>(v10769)
  t867 = extract<55:48>(v10769)
  t868 = extract<47:40>(v10769)
  t869 = extract<39:32>(v10769)
  t870 = extract<31:24>(v10769)
  t871 = extract<23:16>(v10769)
  t872 = extract<15:8>(v10769)
  t873 = extract<63:56>(v10827)
  t874 = extract<55:48>(v10827)
  t875 = extract<47:40>(v10827)
  t876 = extract<39:32>(v10827)
  t877 = extract<31:24>(v10827)
  t878 = extract<23:16>(v10827)
  t879 = extract<15:8>(v10827)
  t880 = extract<63:56>(v10861)
  t881 = extract<55:48>(v10861)
  t882 = extract<47:40>(v10861)
  t883 = extract<39:32>(v10861)
  t884 = extract<31:24>(v10861)
  t885 = extract<23:16>(v10861)
  t886 = extract<15:8>(v10861)
  t887 = extract<63:56>(v10902)
  t888 = extract<55:48>(v10902)
  t889 = extract<47:40>(v10902)
  t890 = extract<39:32>(v10902)
  t891 = extract<31:24>(v10902)
  t892 = extract<23:16>(v10902)
  t893 = extract<15:8>(v10902)
  t894 = extract<63:56>(v10915)
  t895 = extract<55:48>(v10915)
  t896 = extract<47:40>(v10915)
  t897 = extract<39:32>(v10915)
  t898 = extract<31:24>(v10915)
  t899 = extract<23:16>(v10915)
  t900 = extract<15:8>(v10915)
  t901 = extract<63:56>(v10941)
  t902 = extract<55:48>(v10941)
  t903 = extract<47:40>(v10941)
  t904 = extract<39:32>(v10941)
  t905 = extract<31:24>(v10941)
  t906 = extract<23:16>(v10941)
  t907 = extract<15:8>(v10941)
  t908 = extract<63:56>(v10967)
  t909 = extract<55:48>(v10967)
  t910 = extract<47:40>(v10967)
  t911 = extract<39:32>(v10967)
  t912 = extract<31:24>(v10967)
  t913 = extract<23:16>(v10967)
  t914 = extract<15:8>(v10967)
  t915 = extract<63:56>(v14541)
  t916 = extract<55:48>(v14541)
  t917 = extract<47:40>(v14541)
  t918 = extract<39:32>(v14541)
  t919 = extract<31:24>(v14541)
  t920 = extract<23:16>(v14541)
  t921 = extract<15:8>(v14541)
  t922 = extract<63:56>(v14794)
  t923 = extract<55:48>(v14794)
  t924 = extract<47:40>(v14794)
  t925 = extract<39:32>(v14794)
  t926 = extract<31:24>(v14794)
  t927 = extract<23:16>(v14794)
  t928 = extract<15:8>(v14794)
  t929 = extract<63:56>(v14916)
  t930 = extract<55:48>(v14916)
  t931 = extract<47:40>(v14916)
  t932 = extract<39:32>(v14916)
  t933 = extract<31:24>(v14916)
  t934 = extract<23:16>(v14916)
  t935 = extract<15:8>(v14916)
  t936 = extract<63:56>(v15051)
  t937 = extract<55:48>(v15051)
  t938 = extract<47:40>(v15051)
  t939 = extract<39:32>(v15051)
  t940 = extract<31:24>(v15051)
  t941 = extract<23:16>(v15051)
  t942 = extract<15:8>(v15051)
  t943 = extract<63:56>(v15350)
  t944 = extract<55:48>(v15350)
  t945 = extract<47:40>(v15350)
  t946 = extract<39:32>(v15350)
  t947 = extract<31:24>(v15350)
  t948 = extract<23:16>(v15350)
  t949 = extract<15:8>(v15350)
  t950 = extract<31:0>(v15371)
  t951 = (v15377 & 0xfff)
  t952 = (v15382 << 0x3)
  t953 = (v15398 & 0x1ff000)
  t954 = extract<31:0>((v15391 + (v15402 * 0x8)))
  t955 = extract<31:0>(v15414)
  t956 = (v15421 & 0xfff)
  t957 = (v15424 << 0x3)
  t958 = (v15442 & 0xfffff000)
  t959 = extract<31:0>((v15435 + (v15446 * 0x8)))
  t960 = (v15456 >> 0x15)
  t961 = (v15459 & 0x7)
  t962 = (v15467 | v15453)
  t963 = (v15453 & 0xfffff8)
  t964 = (v15409 - v15390)
  t965 = (v15475 + zext<?>(v15493))
  t966 = extract<31:0>(v15526)
  t967 = (v15533 & 0xfff)
  t968 = (extract<31:0>(v15414) >> 0x15)
  t969 = (v15544 & 0x7)
  t970 = extract<31:0>((v15553 + (v15537 * 0x8)))
  t971 = (extract<31:0>(v15526) & 0xf000)
  t972 = extract<31:0>((v15561 + (v15564 * 0x8)))
  t973 = (v15499 & 0xffffff)
  t974 = (v15483 - v15434)
  t975 = (v15571 + zext<?>(v15586))
  t976 = (v15483 - v15576)
  t977 = (v15576 - 0xcc1b8a)
  t978 = ((extract<31:0>(v15616) + v15592) + zext<?>(v15646))
  t979 = extract<63:56>(v15740)
  t980 = extract<55:48>(v15740)
  t981 = extract<47:40>(v15740)
  t982 = extract<39:32>(v15740)
  t983 = extract<31:24>(v15740)
  t984 = extract<23:16>(v15740)
  t985 = extract<15:8>(v15740)
  t986 = extract<63:56>(v15835)
  t987 = extract<55:48>(v15835)
  t988 = extract<47:40>(v15835)
  t989 = extract<39:32>(v15835)
  t990 = extract<31:24>(v15835)
  t991 = extract<23:16>(v15835)
  t992 = extract<15:8>(v15835)
  t993 = extract<63:56>(v15891)
  t994 = extract<55:48>(v15891)
  t995 = extract<47:40>(v15891)
  t996 = extract<39:32>(v15891)
  t997 = extract<31:24>(v15891)
  t998 = extract<23:16>(v15891)
  t999 = extract<15:8>(v15891)
  t1000 = extract<63:56>(v16007)
  t1001 = extract<55:48>(v16007)
  t1002 = extract<47:40>(v16007)
  t1003 = extract<39:32>(v16007)
  t1004 = extract<31:24>(v16007)
  t1005 = extract<23:16>(v16007)
  t1006 = extract<15:8>(v16007)
  t1007 = extract<63:56>(v21077)
  t1008 = extract<55:48>(v21077)
  t1009 = extract<47:40>(v21077)
  t1010 = extract<39:32>(v21077)
  t1011 = extract<31:24>(v21077)
  t1012 = extract<23:16>(v21077)
  t1013 = extract<15:8>(v21077)
  t1014 = extract<63:56>(v21090)
  t1015 = extract<55:48>(v21090)
  t1016 = extract<47:40>(v21090)
  t1017 = extract<39:32>(v21090)
  t1018 = extract<31:24>(v21090)
  t1019 = extract<23:16>(v21090)
  t1020 = extract<15:8>(v21090)
  t1021 = extract<63:56>(v21103)
  t1022 = extract<55:48>(v21103)
  t1023 = extract<47:40>(v21103)
  t1024 = extract<39:32>(v21103)
  t1025 = extract<31:24>(v21103)
  t1026 = extract<23:16>(v21103)
  t1027 = extract<15:8>(v21103)
  t1028 = extract<63:56>(v21116)
  t1029 = extract<55:48>(v21116)
  t1030 = extract<47:40>(v21116)
  t1031 = extract<39:32>(v21116)
  t1032 = extract<31:24>(v21116)
  t1033 = extract<23:16>(v21116)
  t1034 = extract<15:8>(v21116)
  t1035 = extract<63:56>(v21129)
  t1036 = extract<55:48>(v21129)
  t1037 = extract<47:40>(v21129)
  t1038 = extract<39:32>(v21129)
  t1039 = extract<31:24>(v21129)
  t1040 = extract<23:16>(v21129)
  t1041 = extract<15:8>(v21129)
  t1042 = extract<63:56>(v21142)
  t1043 = extract<55:48>(v21142)
  t1044 = extract<47:40>(v21142)
  t1045 = extract<39:32>(v21142)
  t1046 = extract<31:24>(v21142)
  t1047 = extract<23:16>(v21142)
  t1048 = extract<15:8>(v21142)
  t1049 = extract<63:56>(v21155)
  t1050 = extract<55:48>(v21155)
  t1051 = extract<47:40>(v21155)
  t1052 = extract<39:32>(v21155)
  t1053 = extract<31:24>(v21155)
  t1054 = extract<23:16>(v21155)
  t1055 = extract<15:8>(v21155)
  t1056 = extract<63:56>(v21168)
  t1057 = extract<55:48>(v21168)
  t1058 = extract<47:40>(v21168)
  t1059 = extract<39:32>(v21168)
  t1060 = extract<31:24>(v21168)
  t1061 = extract<23:16>(v21168)
  t1062 = extract<15:8>(v21168)
  t1063 = extract<63:56>(v21427)
  t1064 = extract<55:48>(v21427)
  t1065 = extract<47:40>(v21427)
  t1066 = extract<39:32>(v21427)
  t1067 = extract<31:24>(v21427)
  t1068 = extract<23:16>(v21427)
  t1069 = extract<15:8>(v21427)
  t1070 = extract<63:56>(v21633)
  t1071 = extract<55:48>(v21633)
  t1072 = extract<47:40>(v21633)
  t1073 = extract<39:32>(v21633)
  t1074 = extract<31:24>(v21633)
  t1075 = extract<23:16>(v21633)
  t1076 = extract<15:8>(v21633)
  t1077 = extract<63:56>(v21756)
  t1078 = extract<55:48>(v21756)
  t1079 = extract<47:40>(v21756)
  t1080 = extract<39:32>(v21756)
  t1081 = extract<31:24>(v21756)
  t1082 = extract<23:16>(v21756)
  t1083 = extract<15:8>(v21756)
  t1084 = extract<63:56>(v22019)
  t1085 = extract<55:48>(v22019)
  t1086 = extract<47:40>(v22019)
  t1087 = extract<39:32>(v22019)
  t1088 = extract<31:24>(v22019)
  t1089 = extract<23:16>(v22019)
  t1090 = extract<15:8>(v22019)
  t1091 = extract<63:56>(v22023)
  t1092 = extract<55:48>(v22023)
  t1093 = extract<47:40>(v22023)
  t1094 = extract<39:32>(v22023)
  t1095 = extract<31:24>(v22023)
  t1096 = extract<23:16>(v22023)
  t1097 = extract<15:8>(v22023)
  t1098 = extract<63:56>(v22043)
  t1099 = extract<55:48>(v22043)
  t1100 = extract<47:40>(v22043)
  t1101 = extract<39:32>(v22043)
  t1102 = extract<31:24>(v22043)
  t1103 = extract<23:16>(v22043)
  t1104 = extract<15:8>(v22043)
  t1105 = extract<63:56>(v22039)
  t1106 = extract<55:48>(v22039)
  t1107 = extract<47:40>(v22039)
  t1108 = extract<39:32>(v22039)
  t1109 = extract<31:24>(v22039)
  t1110 = extract<23:16>(v22039)
  t1111 = extract<15:8>(v22039)
  t1112 = extract<63:56>(v21997)
  t1113 = extract<55:48>(v21997)
  t1114 = extract<47:40>(v21997)
  t1115 = extract<39:32>(v21997)
  t1116 = extract<31:24>(v21997)
  t1117 = extract<23:16>(v21997)
  t1118 = extract<15:8>(v21997)
  t1119 = extract<63:56>(v22031)
  t1120 = extract<55:48>(v22031)
  t1121 = extract<47:40>(v22031)
  t1122 = extract<39:32>(v22031)
  t1123 = extract<31:24>(v22031)
  t1124 = extract<23:16>(v22031)
  t1125 = extract<15:8>(v22031)
  t1126 = extract<63:56>(v22224)
  t1127 = extract<55:48>(v22224)
  t1128 = extract<47:40>(v22224)
  t1129 = extract<39:32>(v22224)
  t1130 = extract<31:24>(v22224)
  t1131 = extract<23:16>(v22224)
  t1132 = extract<15:8>(v22224)
  t1133 = extract<63:56>(v22195)
  t1134 = extract<55:48>(v22195)
  t1135 = extract<47:40>(v22195)
  t1136 = extract<39:32>(v22195)
  t1137 = extract<31:24>(v22195)
  t1138 = extract<23:16>(v22195)
  t1139 = extract<15:8>(v22195)
  t1140 = extract<63:56>(v22221)
  t1141 = extract<55:48>(v22221)
  t1142 = extract<47:40>(v22221)
  t1143 = extract<39:32>(v22221)
  t1144 = extract<31:24>(v22221)
  t1145 = extract<23:16>(v22221)
  t1146 = extract<15:8>(v22221)
  t1147 = extract<63:56>(v22188)
  t1148 = extract<55:48>(v22188)
  t1149 = extract<47:40>(v22188)
  t1150 = extract<39:32>(v22188)
  t1151 = extract<31:24>(v22188)
  t1152 = extract<23:16>(v22188)
  t1153 = extract<15:8>(v22188)
  t1154 = extract<63:56>(v22013)
  t1155 = extract<55:48>(v22013)
  t1156 = extract<47:40>(v22013)
  t1157 = extract<39:32>(v22013)
  t1158 = extract<31:24>(v22013)
  t1159 = extract<23:16>(v22013)
  t1160 = extract<15:8>(v22013)
  t1161 = extract<63:56>(v22015)
  t1162 = extract<55:48>(v22015)
  t1163 = extract<47:40>(v22015)
  t1164 = extract<39:32>(v22015)
  t1165 = extract<31:24>(v22015)
  t1166 = extract<23:16>(v22015)
  t1167 = extract<15:8>(v22015)
  t1168 = extract<63:56>(v22239)
  t1169 = extract<55:48>(v22239)
  t1170 = extract<47:40>(v22239)
  t1171 = extract<39:32>(v22239)
  t1172 = extract<31:24>(v22239)
  t1173 = extract<23:16>(v22239)
  t1174 = extract<15:8>(v22239)
  t1175 = extract<63:56>(v22236)
  t1176 = extract<55:48>(v22236)
  t1177 = extract<47:40>(v22236)
  t1178 = extract<39:32>(v22236)
  t1179 = extract<31:24>(v22236)
  t1180 = extract<23:16>(v22236)
  t1181 = extract<15:8>(v22236)
  t1182 = extract<63:56>(v22025)
  t1183 = extract<55:48>(v22025)
  t1184 = extract<47:40>(v22025)
  t1185 = extract<39:32>(v22025)
  t1186 = extract<31:24>(v22025)
  t1187 = extract<23:16>(v22025)
  t1188 = extract<15:8>(v22025)
  t1189 = extract<63:56>(v22431)
  t1190 = extract<55:48>(v22431)
  t1191 = extract<47:40>(v22431)
  t1192 = extract<39:32>(v22431)
  t1193 = extract<31:24>(v22431)
  t1194 = extract<23:16>(v22431)
  t1195 = extract<15:8>(v22431)
  t1196 = extract<63:56>(v22227)
  t1197 = extract<55:48>(v22227)
  t1198 = extract<47:40>(v22227)
  t1199 = extract<39:32>(v22227)
  t1200 = extract<31:24>(v22227)
  t1201 = extract<23:16>(v22227)
  t1202 = extract<15:8>(v22227)
  t1203 = extract<63:56>(v22233)
  t1204 = extract<55:48>(v22233)
  t1205 = extract<47:40>(v22233)
  t1206 = extract<39:32>(v22233)
  t1207 = extract<31:24>(v22233)
  t1208 = extract<23:16>(v22233)
  t1209 = extract<15:8>(v22233)
  t1210 = extract<63:56>(v22053)
  t1211 = extract<55:48>(v22053)
  t1212 = extract<47:40>(v22053)
  t1213 = extract<39:32>(v22053)
  t1214 = extract<31:24>(v22053)
  t1215 = extract<23:16>(v22053)
  t1216 = extract<15:8>(v22053)
  t1217 = extract<63:56>(v22976)
  t1218 = extract<55:48>(v22976)
  t1219 = extract<47:40>(v22976)
  t1220 = extract<39:32>(v22976)
  t1221 = extract<31:24>(v22976)
  t1222 = extract<23:16>(v22976)
  t1223 = extract<15:8>(v22976)
  t1224 = extract<31:0>(v22995)
  t1225 = (v23001 & 0xffffff)
  t1226 = extract<31:0>((v22989 + v22995))
  t1227 = (v23012 & 0xffffff)
  t1228 = extract<31:0>(v23036)
  t1229 = extract<63:56>(v23036)
  t1230 = extract<55:48>(v23036)
  t1231 = extract<47:40>(v23036)
  t1232 = extract<39:32>(v23036)
  t1233 = extract<31:24>(v23036)
  t1234 = extract<23:16>(v23036)
  t1235 = extract<15:8>(v23036)
  t1236 = (v23043 & 0xffffff)
  t1237 = (v23004 - v23015)
  t1238 = (0x600000 + extract<31:0>(v23080))
  t1239 = extract<31:0>((v23083 + v23036))
  t1240 = (v23091 & 0xffffff)
  t1241 = extract<63:56>(v23127)
  t1242 = extract<55:48>(v23127)
  t1243 = extract<47:40>(v23127)
  t1244 = extract<39:32>(v23127)
  t1245 = extract<31:24>(v23127)
  t1246 = extract<23:16>(v23127)
  t1247 = extract<15:8>(v23127)
  t1248 = extract<31:0>(v23127)
  t1249 = (v23057 - v23096)
  t1250 = (v23082 - 0xab0fd167)
  t1251 = (v23182 & 0xffffff)
  t1252 = (v23193 - 0xc88ca3)
  t1253 = (extract<31:0>(v23218) & extract<31:0>(v23080))
  t1254 = (v23220 | extract<31:0>(v23171))
  t1255 = (v23228 + v23145)
  t1256 = extract<63:56>(v23261)
  t1257 = extract<55:48>(v23261)
  t1258 = extract<47:40>(v23261)
  t1259 = extract<39:32>(v23261)
  t1260 = extract<31:24>(v23261)
  t1261 = extract<23:16>(v23261)
  t1262 = extract<15:8>(v23261)
  t1263 = extract<63:56>(v23516)
  t1264 = extract<55:48>(v23516)
  t1265 = extract<47:40>(v23516)
  t1266 = extract<39:32>(v23516)
  t1267 = extract<31:24>(v23516)
  t1268 = extract<23:16>(v23516)
  t1269 = extract<15:8>(v23516)
  t1270 = extract<63:56>(v23034)
  t1271 = extract<55:48>(v23034)
  t1272 = extract<47:40>(v23034)
  t1273 = extract<39:32>(v23034)
  t1274 = extract<31:24>(v23034)
  t1275 = extract<23:16>(v23034)
  t1276 = extract<15:8>(v23034)
  t1277 = extract<31:0>(v23034)
  t1278 = -(v23822)
  t1279 = (v23825 & 0xffffff)
  t1280 = -(extract<31:0>(v23034))
  t1281 = (v23844 & 0xffffff)
  t1282 = (v23834 - 0xd85e0a)
  t1283 = (v23834 - v23853)
  t1284 = (extract<31:0>(v23920) + extract<31:0>(v23901))
  t1285 = -(v23922)
  t1286 = (v23933 + extract<31:0>(v23918))
  t1287 = (v23969 & 0xffffff)
  t1288 = (v23942 & 0xffffff)
  t1289 = (v23980 - v23988)
  t1290 = extract<31:0>(v23918)
  t1291 = (v24020 - 0xab0fd167)
  t1292 = (v24042 & 0xffffff)
  t1293 = (v24051 - 0xc88ca3)
  t1294 = (extract<31:0>(v24078) & extract<31:0>(v23918))
  t1295 = (v24080 | extract<31:0>(v24018))
  t1296 = (v23980 - 0xd85e0a)
  t1297 = (v23922 + 0xab0fd167)
  t1298 = -(v24113)
  t1299 = (v24122 & 0xffffff)
  t1300 = (v24131 - 0xc88ca3)
  t1301 = (extract<31:0>(v24154) & extract<31:0>(v23901))
  t1302 = (v24156 | extract<31:0>(v24111))
  t1303 = (v24164 + extract<31:0>(v23127))
  t1304 = (v24088 - v24180)
  t1305 = extract<63:56>(v24214)
  t1306 = extract<55:48>(v24214)
  t1307 = extract<47:40>(v24214)
  t1308 = extract<39:32>(v24214)
  t1309 = extract<31:24>(v24214)
  t1310 = extract<23:16>(v24214)
  t1311 = extract<15:8>(v24214)
  t1312 = extract<31:0>(v24330)
  t1313 = (v24334 ^ extract<31:0>(v24281))
  t1314 = (0xfff000 & extract<31:0>(v24363))
  t1315 = (0xfff & extract<31:0>(v24363))
  t1316 = (v24383 * 0x1d9)
  t1317 = (v24383 * 0xe51)
  t1318 = (v24411 << 0xc)
  t1319 = (v24373 >> 0xc)
  t1320 = extract<31:24>(v24426)
  t1321 = extract<23:16>(v24426)
  t1322 = extract<15:8>(v24426)
  t1323 = (v24426 * 0x1d9)
  t1324 = (v24441 << 0xc)
  t1325 = (v24448 + v24402)
  t1326 = (v24456 + v24418)
  t1327 = (v24337 ^ 0xe920281c)
  t1328 = (v24467 & 0x1fffff)
  t1329 = extract<31:0>((v24481 + v24468))
  t1330 = (v24500 + 0xa283f5e3)
  t1331 = (v24503 & 0x1fffff)
  t1332 = extract<31:24>(v24512)
  t1333 = extract<23:16>(v24512)
  t1334 = extract<15:8>(v24512)
  t1335 = (extract<31:0>(v24527) * 0x1d9)
  t1336 = (v24383 * 0x39)
  t1337 = (v24539 + v24534)
  t1338 = (v24426 * 0xe51)
  t1339 = (v24555 + v24544)
  t1340 = (v24411 >> 0xc)
  t1341 = (v24569 + v24560)
  t1342 = (v24441 >> 0xc)
  t1343 = (v24586 + v24577)
  t1344 = extract<31:0>((0xffffffffa283f5e3 + v24481))
  t1345 = (v24633 >> 0x15)
  t1346 = (v24456 & 0xffffff)
  t1347 = (v24467 & 0xffffff)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d98f5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814d918a: mov rbp, rsp
    rbp = v2770;

    // 0x1814d9194: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1814d91a3: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1814d91f2: mov r9, r8
    r9 = v2855;

    // 0x1814d9218: or rcx, rdx
    rcx = v2874;

    // 0x1814d921b: mov rax, r8
    rax = v2855;

    // 0x1814d924d: add rcx, rsi
    rcx = v2998;

    // 0x1814d9254: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1814d925f: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1814d9268: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1814d9271: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1814d927d: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1814d9289: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1814d9298: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1814d92a7: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1814d92b6: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1814d92c2: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1814d92d1: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1814d92e0: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1814d92ef: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1814d92fe: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x1814d930b: mov rdx, rax
    rdx = v2996;

    // 0x1814d9318: mov r11, r13
    r11 = v3189;

    // 0x1814d931b: xor r11, rsi
    r11 = v3193;

    // 0x1814d9322: mov rcx, r11
    rcx = v3204;

    // 0x1814d9329: mov rdi, r11
    rdi = v3204;

    // 0x1814d9330: shr rdi, cl
    rdi = v3219;

    // 0x1814d9344: mov r11, r13
    r11 = v3189;

    // 0x1814d9347: xor r11, rsi
    r11 = v3244;

    // 0x1814d934e: mov rcx, r11
    rcx = v3255;

    // 0x1814d9355: mov rax, r11
    rax = v3255;

    // 0x1814d9380: mov rbx, r13
    rbx = v3189;

    // 0x1814d9387: xor rbx, r11
    rbx = v3311;

    // 0x1814d938e: mov rcx, rbx
    rcx = v3333;

    // 0x1814d9395: mov rdi, rbx
    rdi = v3333;

    // 0x1814d93b7: xor r13, r11
    r13 = v3391;

    // 0x1814d93be: mov rcx, r13
    rcx = v3400;

    // 0x1814d93c5: mov r14, r13
    r14 = v3400;

    // 0x1814d93ea: mov rdi, r11
    rdi = v3449;

    // 0x1814d93f0: sub r10, r11
    r10 = t1;

    // 0x1814d9415: or rcx, rsi
    rcx = v3304;

    // 0x1814d9422: imul r10, r13
    r10 = v3461;

    // 0x1814d942a: add r10, rdi
    r10 = t2;

    // 0x1814d9447: mov r8, qword ptr [rbp - 0x88]
    r8 = v2805;

    // 0x1814d9458: mov r14, r11
    r14 = v3595;

    // 0x1814d945b: mov r10, qword ptr [rbp - 0x80]
    r10 = v3122;

    // 0x1814d9475: mov rdx, r9
    rdx = v3635;

    // 0x1814d947c: or rdx, rsi
    rdx = v3611;

    // 0x1814d94a8: add rdx, rax
    rdx = v3701;

    // 0x1814d94ab: mov rax, r14
    rax = v3601;

    // 0x1814d94be: imul rdx, r13
    rdx = v3709;

    // 0x1814d94cc: add rcx, rsi
    rcx = v3753;

    // 0x1814d94fe: mov rdx, r15
    rdx = v3771;

    // 0x1814d9501: xor rdx, rax
    rdx = v3801;

    // 0x1814d9508: mov rcx, rdx
    rcx = v3812;

    // 0x1814d950f: mov rsi, rdx
    rsi = v3812;

    // 0x1814d952d: mov rdi, rsi
    rdi = v3858;

    // 0x1814d953a: mov rdx, r15
    rdx = v3771;

    // 0x1814d953d: xor rdx, rax
    rdx = v3864;

    // 0x1814d9544: mov rcx, rdx
    rcx = v3875;

    // 0x1814d954b: mov rsi, rdx
    rsi = v3875;

    // 0x1814d955f: mov r9, rdi
    r9 = v3862;

    // 0x1814d9579: mov rsi, r15
    rsi = v3771;

    // 0x1814d957c: xor rsi, rax
    rsi = v3933;

    // 0x1814d9583: mov rcx, rsi
    rcx = v3944;

    // 0x1814d958a: mov rdi, rsi
    rdi = v3944;

    // 0x1814d95b1: or rcx, rdx
    rcx = v3926;

    // 0x1814d95c8: mov rsi, r15
    rsi = v3771;

    // 0x1814d95cb: xor rsi, rdx
    rsi = v4038;

    // 0x1814d95d2: mov rcx, rsi
    rcx = v4049;

    // 0x1814d95d9: mov rdi, rsi
    rdi = v4049;

    // 0x1814d960b: mov r14, rcx
    r14 = v4120;

    // 0x1814d9612: mov rax, r10
    rax = v3599;

    // 0x1814d9640: imul r14, r11
    r14 = v3843;

    // 0x1814d9648: mov rax, qword ptr [rbp - 0x68]
    rax = v3500;

    // 0x1814d9652: mov r14, r15
    r14 = v3771;

    // 0x1814d9655: mov r8, r15
    r8 = v3771;

    // 0x1814d965c: mov r9, rbx
    r9 = v3580;

    // 0x1814d965f: mov r10, rbx
    r10 = v3580;

    // 0x1814d9666: mov r13, r15
    r13 = v3771;

    // 0x1814d966d: mov rsi, rbx
    rsi = v3580;

    // 0x1814d96e0: or rdx, rdi
    rdx = v4462;

    // 0x1814d96f8: or rdx, rax
    rdx = v4487;

    // 0x1814d96ff: mov rdi, r14
    rdi = v4218;

    // 0x1814d9710: mov r8, rdx
    r8 = v4494;

    // 0x1814d9713: xor r8, rsi
    r8 = v4517;

    // 0x1814d971a: mov rcx, r8
    rcx = v4528;

    // 0x1814d9721: mov rax, r8
    rax = v4528;

    // 0x1814d9742: mov r8, rdx
    r8 = v4494;

    // 0x1814d9745: xor r8, rsi
    r8 = v4577;

    // 0x1814d974c: mov rcx, r8
    rcx = v4588;

    // 0x1814d9753: mov r10, r8
    r10 = v4588;

    // 0x1814d9771: mov rbx, rdx
    rbx = v4494;

    // 0x1814d9774: xor rbx, r9
    rbx = v4635;

    // 0x1814d977b: mov rcx, rbx
    rcx = v4646;

    // 0x1814d9782: mov rsi, rbx
    rsi = v4646;

    // 0x1814d97ad: xor rdx, rax
    rdx = v4702;

    // 0x1814d97b4: mov rcx, rdx
    rcx = v4711;

    // 0x1814d97bb: mov r9, rdx
    r9 = v4711;

    // 0x1814d97d2: or rcx, r8
    rcx = v4677;

    // 0x1814d97fe: or rax, rcx
    rax = v4749;

    // 0x1814d981a: mov r15, qword ptr [rbp - 0x20]
    r15 = v3535;

    // 0x1814d9825: or rcx, rdx
    rcx = v4881;

    // 0x1814d982d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4190;

    // 0x1814d9834: add r11, rcx
    r11 = v4890;

    // 0x1814d983e: mov r13, qword ptr [rbp - 0x50]
    r13 = v2849;

    // 0x1814d9846: add r12, r11
    r12 = v4920;

    // 0x1814d9865: mov rcx, r14
    rcx = v4218;

    // 0x1814d986b: mov r8, rcx
    r8 = v4961;

    // 0x1814d9875: mov rcx, rdi
    rcx = v4944;

    // 0x1814d987e: mov rdx, r14
    rdx = v4218;

    // 0x1814d9881: sub rdx, rdi
    rdx = v4998;

    // 0x1814d9884: mov r9, r14
    r9 = v4218;

    // 0x1814d9887: mov r12, r14
    r12 = v4218;

    // 0x1814d9899: mov rsi, rdi
    rsi = v4944;

    // 0x1814d98b9: or rdi, rdx
    rdi = v5050;

    // 0x1814d98c6: mov rsi, rdi
    rsi = v5106;

    // 0x1814d98c9: xor rsi, rdx
    rsi = v5113;

    // 0x1814d98d0: mov rcx, rsi
    rcx = v5124;

    // 0x1814d98d7: mov r8, rsi
    r8 = v5124;

    // 0x1814d98e8: mov r11, r8
    r11 = v5160;

    // 0x1814d98f5: mov rsi, rdi
    rsi = v5106;

    // 0x1814d98f8: xor rsi, rdx
    rsi = v5166;

    // 0x1814d98ff: mov rcx, rsi
    rcx = v5177;

    // 0x1814d9906: mov r8, rsi
    r8 = v5177;

    // 0x1814d991d: mov r9, rdi
    r9 = v5106;

    // 0x1814d9920: xor r9, rsi
    r9 = v5213;

    // 0x1814d9927: mov rcx, r9
    rcx = v5224;

    // 0x1814d992e: mov r10, r9
    r10 = v5224;

    // 0x1814d9943: mov rcx, r11
    rcx = v5164;

    // 0x1814d9980: mov r9, rdi
    r9 = v5106;

    // 0x1814d9983: xor r9, rdx
    r9 = v5334;

    // 0x1814d998a: mov rcx, r9
    rcx = v5345;

    // 0x1814d9991: mov r10, r9
    r10 = v5345;

    // 0x1814d9998: shr r10, cl
    r10 = v5360;

    // 0x1814d99c0: or rcx, rsi
    rcx = v5314;

    // 0x1814d99d0: xor rdi, rsi
    rdi = v5437;

    // 0x1814d99d7: mov rcx, rdi
    rcx = v5446;

    // 0x1814d99de: mov r9, rdi
    r9 = v5446;

    // 0x1814d9a16: mov rbx, rcx
    rbx = v5527;

    // 0x1814d9a27: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2792;

    // 0x1814d9a2e: mov r8, rdi
    r8 = v5549;

    // 0x1814d9a31: xor r8, rsi
    r8 = v5547;

    // 0x1814d9a38: mov rcx, r8
    rcx = v5560;

    // 0x1814d9a3f: mov rdx, r8
    rdx = v5560;

    // 0x1814d9a53: mov r10, rdi
    r10 = v5549;

    // 0x1814d9a56: mov r14, rdi
    r14 = v5549;

    // 0x1814d9a59: xor r10, r9
    r10 = v5589;

    // 0x1814d9a60: mov rcx, r10
    rcx = v5602;

    // 0x1814d9a67: mov rdi, r10
    rdi = v5602;

    // 0x1814d9a99: mov r8, r14
    r8 = v5593;

    // 0x1814d9a9c: xor r8, rdx
    r8 = v5669;

    // 0x1814d9aa3: mov rcx, r8
    rcx = v5680;

    // 0x1814d9aaa: mov r9, r8
    r9 = v5680;

    // 0x1814d9acb: imul rax, rbx
    rax = v5290;

    // 0x1814d9ae1: mov r8, r14
    r8 = v5593;

    // 0x1814d9ae4: xor r8, rsi
    r8 = v5756;

    // 0x1814d9aeb: mov rcx, r8
    rcx = v5767;

    // 0x1814d9af2: mov r9, r8
    r9 = v5767;

    // 0x1814d9b1d: mov r9, rcx
    r9 = v5828;

    // 0x1814d9b31: mov rsi, r14
    rsi = v5593;

    // 0x1814d9b34: xor rsi, rdx
    rsi = v5848;

    // 0x1814d9b3b: mov rcx, rsi
    rcx = v5859;

    // 0x1814d9b42: mov r8, rsi
    r8 = v5859;

    // 0x1814d9b5d: mov rcx, r8
    rcx = v5899;

    // 0x1814d9b7a: mov rdi, r12
    rdi = v5010;

    // 0x1814d9b7d: xor rdi, rdx
    rdi = v5937;

    // 0x1814d9b84: mov rcx, rdi
    rcx = v5948;

    // 0x1814d9b8b: mov rsi, rdi
    rsi = v5948;

    // 0x1814d9ba4: add r11, rax
    r11 = v5736;

    // 0x1814d9bb4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3189;

    // 0x1814d9bb8: xor rdx, rdi
    rdx = v6015;

    // 0x1814d9bbf: mov rcx, rdx
    rcx = v6026;

    // 0x1814d9bc6: mov r9, rdx
    r9 = v6026;

    // 0x1814d9be8: mov r10, r9
    r10 = v6076;

    // 0x1814d9bf2: mov rcx, r15
    rcx = v4872;

    // 0x1814d9bf5: mov r15, r13
    r15 = v4928;

    // 0x1814d9c08: mov rdx, rax
    rdx = v6057;

    // 0x1814d9c0b: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6138;

    // 0x1814d9c14: mov rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x1814d9c3d: sub r10, r8
    r10 = v6199;

    // 0x1814d9c51: sub r10, r9
    r10 = v6207;

    // 0x1814d9c5e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3031;

    // 0x1814d9c62: mov r12, rdx
    r12 = v6239;

    // 0x1814d9c65: xor r12, r14
    r12 = t3;

    // 0x1814d9c68: imul r12, r14
    r12 = t4;

    // 0x1814d9c6c: mov rcx, r12
    rcx = v6250;

    // 0x1814d9c6f: shr rcx, 0x3c
    rcx = t5;

    // 0x1814d9c73: mov rsi, r12
    rsi = v6250;

    // 0x1814d9c76: shr rsi, 0x20
    rsi = t6;

    // 0x1814d9c7a: shr rsi, cl
    rsi = t7;

    // 0x1814d9c8a: xor rsi, r12
    rsi = t8;

    // 0x1814d9c8d: imul rsi, r14
    rsi = t9;

    // 0x1814d9c9b: mov r14, rdx
    r14 = v6239;

    // 0x1814d9c9e: xor r14, r10
    r14 = t10;

    // 0x1814d9ca1: imul r14, r10
    r14 = t11;

    // 0x1814d9ca5: mov rcx, r14
    rcx = v6311;

    // 0x1814d9ca8: shr rcx, 0x3c
    rcx = t12;

    // 0x1814d9cac: mov r12, r14
    r12 = v6311;

    // 0x1814d9caf: shr r12, 0x20
    r12 = t13;

    // 0x1814d9cb3: shr r12, cl
    r12 = t14;

    // 0x1814d9cb6: xor r12, r14
    r12 = t15;

    // 0x1814d9cb9: imul r12, r10
    r12 = t16;

    // 0x1814d9cbd: xor r12, rsi
    r12 = t17;

    // 0x1814d9cca: xor r10, r12
    r10 = t18;

    // 0x1814d9cd7: mov r13, rdx
    r13 = v6239;

    // 0x1814d9cda: xor r13, r12
    r13 = t19;

    // 0x1814d9cdd: imul r13, r12
    r13 = t20;

    // 0x1814d9ce1: mov rcx, r13
    rcx = v6378;

    // 0x1814d9ce4: shr rcx, 0x3c
    rcx = t21;

    // 0x1814d9ce8: mov r14, r13
    r14 = v6378;

    // 0x1814d9ceb: shr r14, 0x20
    r14 = t22;

    // 0x1814d9cef: shr r14, cl
    r14 = t23;

    // 0x1814d9cf2: xor r14, r13
    r14 = t24;

    // 0x1814d9cf5: imul r14, r12
    r14 = t25;

    // 0x1814d9cf9: xor r14, rsi
    r14 = t26;

    // 0x1814d9d06: mov rax, rdx
    rax = v6239;

    // 0x1814d9d09: xor rax, r12
    rax = t27;

    // 0x1814d9d0c: imul rax, r12
    rax = t28;

    // 0x1814d9d10: mov rcx, rax
    rcx = v6436;

    // 0x1814d9d13: shr rcx, 0x3c
    rcx = t29;

    // 0x1814d9d17: mov r13, rax
    r13 = v6436;

    // 0x1814d9d1a: shr r13, 0x20
    r13 = t30;

    // 0x1814d9d1e: shr r13, cl
    r13 = t31;

    // 0x1814d9d2b: xor rcx, r14
    rcx = t32;

    // 0x1814d9d2e: or rcx, r10
    rcx = t33;

    // 0x1814d9d31: xor r13, rax
    r13 = t34;

    // 0x1814d9d34: imul r13, r12
    r13 = t35;

    // 0x1814d9d38: xor r13, rsi
    r13 = t36;

    // 0x1814d9d45: xor rax, r13
    rax = t37;

    // 0x1814d9d48: mov r10, qword ptr [rbp - 0x10]
    r10 = v6120;

    // 0x1814d9d50: or rax, rcx
    rax = t38;

    // 0x1814d9d59: sete r12b
    r12 = t39;

    // 0x1814d9d6a: xor rdx, rax
    rdx = t40;

    // 0x1814d9d6d: imul rdx, rax
    rdx = t41;

    // 0x1814d9d71: mov rcx, rdx
    rcx = v6541;

    // 0x1814d9d74: shr rcx, 0x3c
    rcx = t42;

    // 0x1814d9d78: mov r15, rdx
    r15 = v6541;

    // 0x1814d9d7b: shr r15, 0x20
    r15 = t43;

    // 0x1814d9d7f: shr r15, cl
    r15 = t44;

    // 0x1814d9d82: xor r15, rdx
    r15 = t45;

    // 0x1814d9d85: imul r15, rax
    r15 = t46;

    // 0x1814d9d89: xor r15, rsi
    r15 = t47;

    // 0x1814d9d8c: mov rax, r15
    rax = v6581;

    // 0x1814d9d8f: sub rax, r11
    rax = t48;

    // 0x1814d9d92: sub rax, qword ptr [rbp - 0x28]
    rax = t49;

    // 0x1814d9d96: sub rax, r8
    rax = v6598;

    // 0x1814d9d99: sub rax, r9
    rax = v6606;

    // 0x1814d9d9c: sub rax, rbx
    rax = v6614;

    // 0x1814d9da9: add rcx, rax
    rcx = t50;

    // 0x1814d9db3: add rdi, r8
    rdi = v6640;

    // 0x1814d9db6: add rdi, r9
    rdi = v6648;

    // 0x1814d9db9: add rdi, rbx
    rdi = v6656;

    // 0x1814d9dd1: add rax, rcx
    rax = v6674;

    // 0x1814d9de2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3109;

    // 0x1814d9de9: and rcx, r8
    rcx = t51;

    // 0x1814d9dec: add rcx, rcx
    rcx = t52;

    // 0x1814d9df9: lea rax, [r8 + rdx]
    rax = t53;

    // 0x1814d9dfd: mov rsi, rax
    rsi = v6737;

    // 0x1814d9e00: sub rax, rcx
    rax = t54;

    // 0x1814d9e03: mov rdi, r8
    rdi = v6718;

    // 0x1814d9e10: and rdi, r9
    rdi = t55;

    // 0x1814d9e1a: and rsi, r9
    rsi = t56;

    // 0x1814d9e1d: mov rdi, r8
    rdi = v6718;

    // 0x1814d9e20: shr rdi, 0x2a
    rdi = t57;

    // 0x1814d9e2b: mov r13, r8
    r13 = v6718;

    // 0x1814d9e2e: mov r11, r8
    r11 = v6718;

    // 0x1814d9e31: shr r13, 0x29
    r13 = t58;

    // 0x1814d9e35: mov ecx, r13d
    rcx = t59;

    // 0x1814d9e38: and ecx, 0x3effdd
    rcx = t60;

    // 0x1814d9e41: mov edx, edi
    rdx = t61;

    // 0x1814d9e43: adc edx, 0
    rdx = t62;

    // 0x1814d9e46: and rax, r9
    rax = t63;

    // 0x1814d9e4c: sbb edx, ecx
    rdx = t64;

    // 0x1814d9e4e: add edx, 0x1f7fee
    rdx = t65;

    // 0x1814d9e54: shl rdx, 0x2a
    rdx = t66;

    // 0x1814d9e58: or rdx, rax
    rdx = t67;

    // 0x1814d9e65: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3031;

    // 0x1814d9e69: imul rax, rcx
    rax = t68;

    // 0x1814d9e6d: sub rax, rdx
    rax = t69;

    // 0x1814d9e70: mov r14, qword ptr [rbp - 0x48]
    r14 = v5527;

    // 0x1814d9e74: imul rax, r14
    rax = v6895;

    // 0x1814d9e78: sub rcx, rdx
    rcx = t70;

    // 0x1814d9e7b: sub rcx, rax
    rcx = t71;

    // 0x1814d9e7e: mov rsi, rcx
    rsi = v6917;

    // 0x1814d9e81: add rax, rdx
    rax = t72;

    // 0x1814d9e84: or r12, qword ptr [rbp - 0x38]
    r12 = v6157;

    // 0x1814d9e8c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5828;

    // 0x1814d9e93: or r12, rdi
    r12 = v6953;

    // 0x1814d9e96: or r12, qword ptr [rbp - 0x20]
    r12 = v6100;

    // 0x1814d9e9a: or r12, qword ptr [rbp - 0x18]
    r12 = v4120;

    // 0x1814d9e9e: imul rsi, r12
    rsi = v6925;

    // 0x1814d9ea2: add rsi, rax
    rsi = t73;

    // 0x1814d9ea9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5321;

    // 0x1814d9ead: or rcx, qword ptr [rbp - 0xd0]
    rcx = v5510;

    // 0x1814d9eb4: mov rax, qword ptr [rbp - 0xd8]
    rax = v5408;

    // 0x1814d9ebb: or rax, r12
    rax = v6969;

    // 0x1814d9ebe: or rcx, rax
    rcx = v7010;

    // 0x1814d9ec1: or rcx, r10
    rcx = v7017;

    // 0x1814d9ed2: imul rax, rcx
    rax = v7042;

    // 0x1814d9ee0: mov r10, qword ptr [rbp - 0x78]
    r10 = v4218;

    // 0x1814d9ee4: mov r9, r10
    r9 = v7050;

    // 0x1814d9ee7: xor r9, rsi
    r9 = v7048;

    // 0x1814d9eee: mov rcx, r9
    rcx = v7061;

    // 0x1814d9ef5: mov r8, r9
    r8 = v7061;

    // 0x1814d9f0c: imul rcx, qword ptr [rbp - 0x70]
    rcx = v3044;

    // 0x1814d9f26: mov r9, r10
    r9 = v7050;

    // 0x1814d9f29: xor r9, rax
    r9 = v7126;

    // 0x1814d9f30: mov rcx, r9
    rcx = v7137;

    // 0x1814d9f37: mov rsi, r9
    rsi = v7137;

    // 0x1814d9f65: mov rcx, r10
    rcx = v7195;

    // 0x1814d9f68: and rcx, r11
    rcx = t74;

    // 0x1814d9f6b: add rcx, rcx
    rcx = t75;

    // 0x1814d9f6e: lea rax, [r10 + r11]
    rax = t76;

    // 0x1814d9f72: mov r11, rax
    r11 = v7220;

    // 0x1814d9f75: sub rax, rcx
    rax = t77;

    // 0x1814d9f78: mov r9, r10
    r9 = v7195;

    // 0x1814d9f7f: and r9d, r13d
    r9 = t78;

    // 0x1814d9f82: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3070;

    // 0x1814d9f89: sub rbx, rdx
    rbx = t79;

    // 0x1814d9f8c: mov r8, r14
    r8 = v6903;

    // 0x1814d9f8f: or r8, rdi
    r8 = v7259;

    // 0x1814d9f92: mov r13, r8
    r13 = v7261;

    // 0x1814d9f95: imul r13, rbx
    r13 = v7251;

    // 0x1814d9f99: add rdx, r13
    rdx = t80;

    // 0x1814d9fa6: and r11, rdi
    r11 = t81;

    // 0x1814d9fa9: mov rcx, r10
    rcx = v7195;

    // 0x1814d9fb7: adc ecx, dword ptr [rbp - 0xc0]
    rcx = t82;

    // 0x1814d9fbd: and rax, rdi
    rax = t83;

    // 0x1814d9fc3: sbb ecx, r9d
    rcx = t84;

    // 0x1814d9fc6: shl rcx, 0x2a
    rcx = t85;

    // 0x1814d9fca: or rcx, rax
    rcx = t86;

    // 0x1814d9fcd: mov rax, rcx
    rax = v7348;

    // 0x1814d9fd0: sub rax, rdx
    rax = t87;

    // 0x1814d9fd3: imul rax, qword ptr [rbp - 0x18]
    rax = v7357;

    // 0x1814d9fd8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4944;

    // 0x1814d9fdc: sub rdi, rdx
    rdi = t88;

    // 0x1814d9fdf: add rdx, rax
    rdx = t89;

    // 0x1814d9fe2: sub rdi, rax
    rdi = t90;

    // 0x1814d9fe5: add rax, r13
    rax = t91;

    // 0x1814d9fe8: sub rbx, rax
    rbx = t92;

    // 0x1814d9feb: mov rax, rdi
    rax = v7387;

    // 0x1814d9fee: mov r14, qword ptr [rbp - 0x38]
    r14 = v6157;

    // 0x1814d9ff6: add rdx, rax
    rdx = v7379;

    // 0x1814d9ff9: sub rbx, rax
    rbx = v7403;

    // 0x1814d9ffc: sub rdi, rax
    rdi = v7387;

    // 0x1814d9fff: mov rax, rbx
    rax = v7427;

    // 0x1814da007: add rdx, rax
    rdx = v7419;

    // 0x1814da00a: sub rdi, rax
    rdi = v7435;

    // 0x1814da00d: sub rbx, rax
    rbx = v7427;

    // 0x1814da015: add rdx, rdi
    rdx = v7449;

    // 0x1814da018: sub rbx, rdi
    rbx = v7465;

    // 0x1814da020: add rbx, rdx
    rbx = v7477;

    // 0x1814da02a: mov rax, qword ptr [rbp - 0x78]
    rax = v4218;

    // 0x1814da046: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5023;

    // 0x1814da054: or rbx, rax
    rbx = v7528;

    // 0x1814da071: mov r11, qword ptr [rbp - 0x80]
    r11 = v3122;

    // 0x1814da075: mov rsi, r11
    rsi = v7586;

    // 0x1814da082: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3083;

    // 0x1814da089: sub rdi, rbx
    rdi = t93;

    // 0x1814da08c: imul r8, rdi
    r8 = v7608;

    // 0x1814da0a2: add rbx, r8
    rbx = t94;

    // 0x1814da0a5: sub rax, rbx
    rax = t95;

    // 0x1814da0a8: add rax, rdx
    rax = t96;

    // 0x1814da0bc: mov r13, qword ptr [rbp - 0x18]
    r13 = v4120;

    // 0x1814da0c0: imul rax, r13
    rax = v7673;

    // 0x1814da0c4: sub rsi, rbx
    rsi = t97;

    // 0x1814da0c7: sub rsi, rax
    rsi = t98;

    // 0x1814da0d4: add rdx, rsi
    rdx = t99;

    // 0x1814da0d7: add r8, rax
    r8 = t100;

    // 0x1814da0da: sub rdi, r8
    rdi = t101;

    // 0x1814da0dd: add rax, rbx
    rax = t102;

    // 0x1814da0e0: mov rsi, rdx
    rsi = v7714;

    // 0x1814da0e7: sub rdi, rsi
    rdi = v7730;

    // 0x1814da0ea: sub rdx, rsi
    rdx = v7714;

    // 0x1814da0ed: add rax, rsi
    rax = v7738;

    // 0x1814da0f0: mov rsi, rdi
    rsi = v7752;

    // 0x1814da0f3: mov r8, qword ptr [rbp - 0x20]
    r8 = v6100;

    // 0x1814da0fb: sub rdx, rsi
    rdx = v7760;

    // 0x1814da0fe: sub rdi, rsi
    rdi = v7752;

    // 0x1814da101: add rax, rsi
    rax = v7768;

    // 0x1814da104: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6120;

    // 0x1814da10c: sub rdi, rdx
    rdi = v7792;

    // 0x1814da10f: add rax, rdx
    rax = v7800;

    // 0x1814da112: mov r9, qword ptr [rbp - 0x30]
    r9 = v6525;

    // 0x1814da11a: add rax, rdi
    rax = v7822;

    // 0x1814da123: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3500;

    // 0x1814da127: or rdi, r9
    rdi = v7830;

    // 0x1814da12d: or rdi, rdx
    rdi = v7862;

    // 0x1814da130: or rdi, rsi
    rdi = v7864;

    // 0x1814da141: imul rsi, rdi
    rsi = v7889;

    // 0x1814da152: imul rdx, qword ptr [rbp - 0x128]
    rdx = v3096;

    // 0x1814da15a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3109;

    // 0x1814da161: sub rcx, rsi
    rcx = t103;

    // 0x1814da164: imul rcx, r13
    rcx = v7911;

    // 0x1814da172: imul rdi, rsi
    rdi = t104;

    // 0x1814da176: add rsi, rcx
    rsi = t105;

    // 0x1814da179: sub rdi, rcx
    rdi = t106;

    // 0x1814da17c: mov r14, qword ptr [rbp - 0x28]
    r14 = v6935;

    // 0x1814da180: or r14, r8
    r14 = v7778;

    // 0x1814da187: add rdi, rsi
    rdi = v7929;

    // 0x1814da194: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7966;

    // 0x1814da1a6: imul rsi, qword ptr [rbp - 0x130]
    rsi = v3135;

    // 0x1814da1ae: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3148;

    // 0x1814da1b5: mov r8, qword ptr [rbp - 0x58]
    r8 = v4944;

    // 0x1814da1b9: sub rcx, r8
    rcx = v7986;

    // 0x1814da1bc: imul rcx, r12
    rcx = v7990;

    // 0x1814da1c0: add rcx, r8
    rcx = v7998;

    // 0x1814da1c3: mov r11, rcx
    r11 = v8002;

    // 0x1814da1c6: mov r8, qword ptr [rbp - 0x140]
    r8 = v3161;

    // 0x1814da1cd: mov r9, qword ptr [rbp - 0x78]
    r9 = v4218;

    // 0x1814da1d1: sub r8, r9
    r8 = v8012;

    // 0x1814da1d6: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4098;

    // 0x1814da1dd: or rbx, qword ptr [rbp - 0x110]
    rbx = v4018;

    // 0x1814da1e4: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2673;

    // 0x1814da1eb: mov r12, qword ptr [rbp - 0x50]
    r12 = v6697;

    // 0x1814da1f2: mov r12, qword ptr [rbp - 0x60]
    r12 = v6980;

    // 0x1814da1fa: mov r12, qword ptr [rbp - 0x70]
    r12 = v7100;

    // 0x1814da202: mov r12, qword ptr [rbp - 0x90]
    r12 = v7497;

    // 0x1814da230: mov r11, rbx
    r11 = v8040;

    // 0x1814da236: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5828;

    // 0x1814da23f: or rcx, r14
    rcx = v7947;

    // 0x1814da246: add rcx, r9
    rcx = v8014;

    // 0x1814da25a: imul rax, qword ptr [rbp - 0x68]
    rax = v8192;

    // 0x1814da26c: imul rcx, qword ptr [rbp - 0x148]
    rcx = v3174;

    // 0x1814da27b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x1814da282: sub r10, rcx
    r10 = v7195;

    // 0x1814da285: imul r10, r13
    r10 = v8225;

    // 0x1814da289: lea rax, [r10 + rcx]
    rax = v8233;

    // 0x1814da2a2: add rcx, rax
    rcx = v8237;

    // 0x1814da2ac: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5270;

    // 0x1814da2b3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5899;

    // 0x1814da2ce: add rax, rcx
    rax = v8276;

    // 0x1814da2d1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6076;

    // 0x1814da2e8: mov r14, qword ptr [rbp - 0x20]
    r14 = v6100;

    // 0x1814da2f0: sub r15, rax
    r15 = t107;

    // 0x1814da2f3: sub r15, rcx
    r15 = v8336;

    // 0x1814da300: add rdx, r15
    rdx = t108;

    // 0x1814da30a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6525;

    // 0x1814da312: add rax, rcx
    rax = v8362;

    // 0x1814da322: add rcx, rdx
    rcx = v8386;

    // 0x1814da336: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5527;

    // 0x1814da33a: imul rdx, rcx
    rdx = v8413;

    // 0x1814da34f: imul rax, rcx
    rax = v8429;

    // 0x1814da365: sub rax, rcx
    rax = v8431;

    // 0x1814da375: imul rdi, r13
    rdi = v8453;

    // 0x1814da38f: sub rax, r9
    rax = v8465;

    // 0x1814da3a3: sub rax, r10
    rax = v8481;

    // 0x1814da3ae: sub rax, r8
    rax = v8503;

    // 0x1814da3b8: add rcx, rdx
    rcx = v8421;

    // 0x1814da3be: add rcx, r9
    rcx = v8551;

    // 0x1814da3c1: add rcx, r10
    rcx = v8559;

    // 0x1814da3c4: add rcx, r8
    rcx = v8567;

    // 0x1814da3c7: add rcx, rax
    rcx = v8575;

    // 0x1814da3db: mov r12, r11
    r12 = v8149;

    // 0x1814da3e5: pop rbp
    rbp = v2057;

    // 0x18040aab8: mov rsp, r12
    rsp = v8609;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8055;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8068;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8081;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7836;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7905;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7958;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7982;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8010;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8173;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8208;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8257;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18001bc31: mov rdi, rcx
    rdi = v8651;

    // 0x18001bc3e: mov r15, rcx
    r15 = v8651;

    // 0x18001bc41: imul r15, rax
    r15 = t109;

    // 0x18001bc45: mov r8, r15
    r8 = v8813;

    // 0x18001bc48: shr r8, 0x20
    r8 = t110;

    // 0x18001bc4c: mov rcx, r15
    rcx = v8813;

    // 0x18001bc4f: shr rcx, 0x3c
    rcx = t111;

    // 0x18001bc53: shr r8, cl
    r8 = t112;

    // 0x18001bd99: pop rbx
    rbx = v8671;

    // 0x18001bd9a: pop rdi
    rdi = v8637;

    // 0x18001bd9b: pop rsi
    rsi = v8679;

    // 0x18001bd9c: pop r12
    r12 = v8673;

    // 0x18001bd9e: pop r13
    r13 = v8683;

    // 0x18001bda0: pop r14
    r14 = v8663;

    // 0x18001bda2: pop r15
    r15 = v8659;

    // 0x180390143: pop rax
    rax = v8809;

    // 0x18039025e: pop rbx
    rbx = v8861;

    // 0x18039025f: pop rax
    rax = v8947;

    // 0x1803901b4: pop rax
    rax = v9074;

    // 0x18138367f: mov rax, qword ptr [r12]
    rax = v9501;

    // 0x180a27d4b: mov rbp, rsp
    rbp = v9594;

    // 0x180a27d55: mov r8, qword ptr [r12 + 8]
    r8 = v8864;

    // 0x180a27d5a: mov r9, qword ptr [r12 + 0x198]
    r9 = v9555;

    // 0x180a27d99: imul rdi, rsi
    rdi = v9660;

    // 0x180a27d9d: mov rax, rsi
    rax = v9646;

    // 0x180a27daa: mov r15, r9
    r15 = v9618;

    // 0x180a27db7: mov rsi, r8
    rsi = v9616;

    // 0x180a27dba: xor rsi, rdx
    rsi = t113;

    // 0x180a27dbd: imul rsi, rdx
    rsi = t114;

    // 0x180a27dc1: mov rcx, rsi
    rcx = v9708;

    // 0x180a27dc4: shr rcx, 0x3c
    rcx = t115;

    // 0x180a27dc8: mov r9, rsi
    r9 = v9708;

    // 0x180a27dcb: shr r9, 0x20
    r9 = t116;

    // 0x180a27dcf: shr r9, cl
    r9 = t117;

    // 0x180a27ddf: xor r9, rsi
    r9 = t118;

    // 0x180a27de2: imul r9, rdx
    r9 = t119;

    // 0x180a27df0: mov rsi, r8
    rsi = v9616;

    // 0x180a27df3: xor rsi, rdx
    rsi = t120;

    // 0x180a27df6: imul rsi, rdx
    rsi = t121;

    // 0x180a27dfa: mov rcx, rsi
    rcx = v9788;

    // 0x180a27dfd: shr rcx, 0x3c
    rcx = t122;

    // 0x180a27e01: mov rdi, rsi
    rdi = v9788;

    // 0x180a27e04: shr rdi, 0x20
    rdi = t123;

    // 0x180a27e08: shr rdi, cl
    rdi = t124;

    // 0x180a27e0b: xor rdi, rsi
    rdi = t125;

    // 0x180a27e0e: imul rdi, rdx
    rdi = t126;

    // 0x180a27e12: xor rdi, r9
    rdi = t127;

    // 0x180a27e1f: xor rsi, rdi
    rsi = t128;

    // 0x180a27e2c: mov rdi, r8
    rdi = v9616;

    // 0x180a27e2f: mov r10, r8
    r10 = v9616;

    // 0x180a27e39: xor rdi, rdx
    rdi = t129;

    // 0x180a27e3c: imul rdi, rdx
    rdi = t130;

    // 0x180a27e40: mov rcx, rdi
    rcx = v9868;

    // 0x180a27e43: shr rcx, 0x3c
    rcx = t131;

    // 0x180a27e47: mov r8, rdi
    r8 = v9868;

    // 0x180a27e4a: shr r8, 0x20
    r8 = t132;

    // 0x180a27e4e: shr r8, cl
    r8 = t133;

    // 0x180a27e51: xor r8, rdi
    r8 = t134;

    // 0x180a27e54: imul r8, rdx
    r8 = t135;

    // 0x180a27e58: xor r8, r9
    r8 = t136;

    // 0x180a27e6c: xor rdx, r8
    rdx = t137;

    // 0x180a27e6f: or rdx, rsi
    rdx = t138;

    // 0x180a27e7c: mov rdi, r10
    rdi = v9848;

    // 0x180a27e7f: xor rdi, rsi
    rdi = t139;

    // 0x180a27e82: imul rdi, rsi
    rdi = t140;

    // 0x180a27e86: mov rcx, rdi
    rcx = v9953;

    // 0x180a27e89: shr rcx, 0x3c
    rcx = t141;

    // 0x180a27e8d: mov r8, rdi
    r8 = v9953;

    // 0x180a27e90: shr r8, 0x20
    r8 = t142;

    // 0x180a27e94: mov rbx, qword ptr [r12 + 0x170]
    rbx = v9235;

    // 0x180a27e9c: shr r8, cl
    r8 = t143;

    // 0x180a27e9f: xor r8, rdi
    r8 = t144;

    // 0x180a27ea2: imul r8, rsi
    r8 = t145;

    // 0x180a27ea6: xor r8, r9
    r8 = t146;

    // 0x180a27eb3: xor rcx, r8
    rcx = t147;

    // 0x180a27eb6: or rcx, rdx
    rcx = t148;

    // 0x180a27ebe: sete cl
    rcx = t149;

    // 0x180a27ec1: and ecx, eax
    rcx = t150;

    // 0x180a27ec3: mov r14, rcx
    r14 = v10023;

    // 0x180a27eda: seta dl
    rdx = t151;

    // 0x180a27ee7: mov r8, rbx
    r8 = v9975;

    // 0x180a27ef1: mov rcx, r8
    rcx = v10066;

    // 0x180a27ef8: mov rsi, r8
    rsi = v10066;

    // 0x180a27f0c: mov r10, rbx
    r10 = v9975;

    // 0x180a27f16: mov rcx, r10
    rcx = v10106;

    // 0x180a27f1d: mov r13, r10
    r13 = v10106;

    // 0x180a27f56: mov r8, rbx
    r8 = v9975;

    // 0x180a27f60: mov rcx, r8
    rcx = v10195;

    // 0x180a27f67: mov r9, r8
    r9 = v10195;

    // 0x180a27f6e: shr r9, cl
    r9 = v10210;

    // 0x180a27f8f: mov rax, r15
    rax = v9695;

    // 0x180a27fa6: mov r8, rbx
    r8 = v9975;

    // 0x180a27fb0: mov rcx, r8
    rcx = v10293;

    // 0x180a27fb7: mov r9, r8
    r9 = v10293;

    // 0x180a28000: mov rdi, rax
    rdi = v10264;

    // 0x180a2800d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v8665;

    // 0x180a2801f: mov r8, rcx
    r8 = v10406;

    // 0x180a28022: mov r13, rcx
    r13 = v10406;

    // 0x180a28025: xor r8, rsi
    r8 = t152;

    // 0x180a28028: imul r8, rsi
    r8 = t153;

    // 0x180a2802c: mov rcx, r8
    rcx = v10421;

    // 0x180a2802f: shr rcx, 0x3c
    rcx = t154;

    // 0x180a28033: mov rdx, r8
    rdx = v10421;

    // 0x180a28036: shr rdx, 0x20
    rdx = t155;

    // 0x180a2803a: shr rdx, cl
    rdx = t156;

    // 0x180a28047: mov rax, r13
    rax = v10412;

    // 0x180a2804a: xor rax, r9
    rax = t157;

    // 0x180a2804d: imul rax, r9
    rax = t158;

    // 0x180a28051: mov rcx, rax
    rcx = v10461;

    // 0x180a28054: shr rcx, 0x3c
    rcx = t159;

    // 0x180a28058: mov r10, rax
    r10 = v10461;

    // 0x180a2805b: shr r10, 0x20
    r10 = t160;

    // 0x180a2805f: shr r10, cl
    r10 = t161;

    // 0x180a28062: xor rdx, r8
    rdx = t162;

    // 0x180a28065: imul rdx, rsi
    rdx = t163;

    // 0x180a28069: xor r10, rax
    r10 = t164;

    // 0x180a2806c: imul r10, r9
    r10 = t165;

    // 0x180a28070: xor rdx, r10
    rdx = t166;

    // 0x180a2807d: xor rsi, rdx
    rsi = t167;

    // 0x180a28091: mov r8, r13
    r8 = v10412;

    // 0x180a28094: xor r8, rdx
    r8 = t168;

    // 0x180a28097: imul r8, rdx
    r8 = t169;

    // 0x180a2809b: mov rcx, r8
    rcx = v10550;

    // 0x180a2809e: shr rcx, 0x3c
    rcx = t170;

    // 0x180a280a2: mov r9, r8
    r9 = v10550;

    // 0x180a280a5: shr r9, 0x20
    r9 = t171;

    // 0x180a280a9: shr r9, cl
    r9 = t172;

    // 0x180a280ac: xor r9, r8
    r9 = t173;

    // 0x180a280af: imul r9, rdx
    r9 = t174;

    // 0x180a280b3: xor r9, r10
    r9 = t175;

    // 0x180a280b6: mov rax, r10
    rax = v10508;

    // 0x180a280ca: xor rcx, r9
    rcx = t176;

    // 0x180a280d1: or rcx, rsi
    rcx = t177;

    // 0x180a280d4: sete sil
    rsi = t178;

    // 0x180a280e2: mov r9, r13
    r9 = v10412;

    // 0x180a280e5: xor r9, r8
    r9 = t179;

    // 0x180a280e8: imul r9, r8
    r9 = t180;

    // 0x180a280ec: mov rcx, r9
    rcx = v10648;

    // 0x180a280ef: shr rcx, 0x3c
    rcx = t181;

    // 0x180a280f3: mov r10, r9
    r10 = v10648;

    // 0x180a280f6: shr r10, 0x20
    r10 = t182;

    // 0x180a280fa: shr r10, cl
    r10 = t183;

    // 0x180a280fd: xor r10, r9
    r10 = t184;

    // 0x180a28100: imul r10, r8
    r10 = t185;

    // 0x180a28104: and sil, bl
    rsi = t186;

    // 0x180a28107: xor r10, rax
    r10 = t187;

    // 0x180a2811c: sete dil
    rdi = t188;

    // 0x180a2812d: or r14, qword ptr [rbp - 0x190]
    r14 = t189;

    // 0x180a28146: mov rsi, r14
    rsi = v10736;

    // 0x180a28149: or rsi, rax
    rsi = t190;

    // 0x180a2815d: or rcx, rdi
    rcx = v10718;

    // 0x180a28167: mov rdx, rcx
    rdx = v10800;

    // 0x180a2816a: or rdx, r15
    rdx = v10363;

    // 0x180a2816d: or rdx, rsi
    rdx = v10769;

    // 0x180a28181: imul rcx, rdx
    rcx = t191;

    // 0x180a2818f: add rdx, rcx
    rdx = t192;

    // 0x180a28192: imul rdx, qword ptr [r12 + 0x38]
    rdx = t193;

    // 0x180a2819f: mov rcx, qword ptr [r12]
    rcx = v9534;

    // 0x180a281aa: mov rcx, qword ptr [r12 + 0x50]
    rcx = v9058;

    // 0x180a281b6: mov rax, qword ptr [r12 + 0x78]
    rax = v8828;

    // 0x180a281c2: mov rax, qword ptr [r12 + 0x80]
    rax = v8653;

    // 0x180a281ce: mov rcx, qword ptr [r12 + 0x88]
    rcx = v8655;

    // 0x180a281da: mov rax, qword ptr [r12 + 0xb8]
    rax = v8876;

    // 0x180a281e9: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v9222;

    // 0x180a281f8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9071;

    // 0x180a28204: mov r14, qword ptr [r12 + 0xf8]
    r14 = v8870;

    // 0x180a2820c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v8867;

    // 0x180a28218: mov rax, qword ptr [r12 + 0x190]
    rax = v8697;

    // 0x180a28231: mov rax, qword ptr [rbp - 8]
    rax = v9674;

    // 0x180a28246: mov r15, qword ptr [rbp - 0x130]
    r15 = v10264;

    // 0x180a28257: mov rcx, rdi
    rcx = v11036;

    // 0x180a2826a: mov r8, qword ptr [rbp - 0x40]
    r8 = v9672;

    // 0x180a2826e: imul rbx, r8
    rbx = v11050;

    // 0x180a28282: mov rcx, rdi
    rcx = v11036;

    // 0x180a2829c: imul r12, r8
    r12 = v11104;

    // 0x180a282b0: mov rcx, rdi
    rcx = v11036;

    // 0x180a282c3: imul r9, r8
    r9 = v11145;

    // 0x180a282db: mov rcx, rdi
    rcx = v11036;

    // 0x180a282ee: imul r9, r8
    r9 = v11197;

    // 0x180a28306: mov rcx, rdi
    rcx = v11036;

    // 0x180a28319: imul r9, r8
    r9 = v11249;

    // 0x180a28348: mov rcx, rdi
    rcx = v11036;

    // 0x180a2834b: mov r13, rdi
    r13 = v11036;

    // 0x180a28351: imul rcx, r8
    rcx = v11314;

    // 0x180a2836d: mov rdi, r14
    rdi = v10980;

    // 0x180a28391: mov rdx, r14
    rdx = v10980;

    // 0x180a283c0: or rsi, rax
    rsi = v11479;

    // 0x180a283ca: mov rax, r13
    rax = v11312;

    // 0x180a283d0: imul rax, r8
    rax = v11506;

    // 0x180a283d4: mov r13, r8
    r13 = v11058;

    // 0x180a28401: mov rsi, rax
    rsi = v11559;

    // 0x180a28406: mov r15, rdi
    r15 = v11359;

    // 0x180a28421: mov r14, rdx
    r14 = v11436;

    // 0x180a28443: mov r9, r10
    r9 = v11477;

    // 0x180a28446: or rsi, rax
    rsi = v11666;

    // 0x180a28449: mov rdi, rsi
    rdi = v11675;

    // 0x180a28455: mov r8, qword ptr [rbp - 0x80]
    r8 = v11012;

    // 0x180a28460: mov r10, r8
    r10 = v11697;

    // 0x180a28463: mov r8, rcx
    r8 = v11655;

    // 0x180a28490: imul rdx, r13
    rdx = v11782;

    // 0x180a28520: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10980;

    // 0x180a2853d: mov rdx, rcx
    rdx = v12032;

    // 0x180a2855e: or rsi, rdx
    rsi = v12088;

    // 0x180a28561: mov rcx, rsi
    rcx = v12095;

    // 0x180a285d2: imul rax, r13
    rax = v12262;

    // 0x180a28620: mov r13, r11
    r13 = v11964;

    // 0x180a2863b: mov r11, qword ptr [rbp - 0xf8]
    r11 = v12126;

    // 0x180a2864a: mov r14, qword ptr [rbp - 0x90]
    r14 = v10980;

    // 0x180a28705: mov r11, qword ptr [rbp - 0x90]
    r11 = v10980;

    // 0x180a2871a: mov rdx, rax
    rdx = v12740;

    // 0x180a2871d: mov r15, qword ptr [rbp - 0x28]
    r15 = v11359;

    // 0x180a2873f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11157;

    // 0x180a28750: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11209;

    // 0x180a28757: mov r14, qword ptr [rbp - 0x20]
    r14 = v11436;

    // 0x180a28776: or rdx, rax
    rdx = v12835;

    // 0x180a28779: mov rsi, rdx
    rsi = v12842;

    // 0x180a28783: mov rdx, rcx
    rdx = v12810;

    // 0x180a28786: mov rax, rdi
    rax = v12804;

    // 0x180a2878d: mov r8, rdx
    r8 = v12862;

    // 0x180a28790: mov r10, rax
    r10 = v12864;

    // 0x180a287c2: mov r13, qword ptr [rbp - 0x40]
    r13 = v9672;

    // 0x180a287c6: imul rcx, r13
    rcx = v12977;

    // 0x180a2883d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v11261;

    // 0x180a28874: mov rdx, rcx
    rdx = v13225;

    // 0x180a28895: or rsi, rdx
    rsi = v13281;

    // 0x180a28898: mov r12, rsi
    r12 = v13288;

    // 0x180a288a2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10995;

    // 0x180a288f7: mov rax, rbx
    rax = v13159;

    // 0x180a28902: mov r15, r9
    r15 = v13405;

    // 0x180a2891c: imul rcx, r13
    rcx = v13459;

    // 0x180a2892a: mov r13, rax
    r13 = v13415;

    // 0x180a289bb: mov r8, qword ptr [rbp - 0x88]
    r8 = v10995;

    // 0x180a28a21: mov r13, qword ptr [rbp - 0x108]
    r13 = v13613;

    // 0x180a28a5e: mov rax, qword ptr [rbp - 0x90]
    rax = v10980;

    // 0x180a28a77: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11359;

    // 0x180a28a7d: mov rcx, rsi
    rcx = v13976;

    // 0x180a28aa8: or rdx, rcx
    rdx = v14040;

    // 0x180a28abc: imul rax, qword ptr [rbp - 0x40]
    rax = v14067;

    // 0x180a28b06: mov rsi, r11
    rsi = v14122;

    // 0x180a28b09: xor rsi, rdx
    rsi = v14126;

    // 0x180a28b10: mov rcx, rsi
    rcx = v14137;

    // 0x180a28b17: mov rax, rsi
    rax = v14137;

    // 0x180a28b2b: mov r8, r11
    r8 = v14122;

    // 0x180a28b2e: xor r8, rdi
    r8 = v14166;

    // 0x180a28b35: mov rcx, r8
    rcx = v14177;

    // 0x180a28b3c: mov r9, r8
    r9 = v14177;

    // 0x180a28b5e: mov rdi, r11
    rdi = v14122;

    // 0x180a28b61: xor rdi, rsi
    rdi = v14228;

    // 0x180a28b68: mov rcx, rdi
    rcx = v14239;

    // 0x180a28b6f: mov rdx, rdi
    rdx = v14239;

    // 0x180a28b8d: mov rdi, r11
    rdi = v14122;

    // 0x180a28b90: xor rdi, rsi
    rdi = v14286;

    // 0x180a28b97: mov rcx, rdi
    rcx = v14297;

    // 0x180a28b9e: mov r8, rdi
    r8 = v14297;

    // 0x180a28ba5: shr r8, cl
    r8 = v14312;

    // 0x180a28be5: or rdi, rcx
    rdi = v14328;

    // 0x180a28bf6: mov r8, r11
    r8 = v14122;

    // 0x180a28bf9: xor r8, rdi
    r8 = v14406;

    // 0x180a28c00: mov rcx, r8
    rcx = v14417;

    // 0x180a28c07: mov r9, r8
    r9 = v14417;

    // 0x180a28c39: mov r9, qword ptr [rbp - 0x128]
    r9 = v9616;

    // 0x180a28c40: xor r9, rax
    r9 = t194;

    // 0x180a28c43: imul r9, rax
    r9 = t195;

    // 0x180a28c47: mov rcx, r9
    rcx = v14494;

    // 0x180a28c4a: shr rcx, 0x3c
    rcx = t196;

    // 0x180a28c4e: mov r8, r9
    r8 = v14494;

    // 0x180a28c51: shr r8, 0x20
    r8 = t197;

    // 0x180a28c55: shr r8, cl
    r8 = t198;

    // 0x180a28c5b: xor r8, r9
    r8 = t199;

    // 0x180a28c5e: imul r8, rax
    r8 = t200;

    // 0x180a28c62: xor r8, qword ptr [rbp - 0x118]
    r8 = t201;

    // 0x180a28c70: imul rdx, r14
    rdx = v14382;

    // 0x180a28c88: imul rcx, qword ptr [rbp - 0x190]
    rcx = v14576;

    // 0x180a28c93: mov rdx, r8
    rdx = v14541;

    // 0x180a28c96: sub rdx, rcx
    rdx = t202;

    // 0x180a28ca3: add rax, rdx
    rax = t203;

    // 0x180a28ca6: imul rax, qword ptr [rbp - 0x208]
    rax = t204;

    // 0x180a28cae: add rax, rcx
    rax = t205;

    // 0x180a28cbb: mov rsi, qword ptr [rbp - 0x198]
    rsi = v9975;

    // 0x180a28cc9: mov rcx, rsi
    rcx = v14639;

    // 0x180a28cd0: mov rdi, rsi
    rdi = v14639;

    // 0x180a28cf6: sub rdx, rax
    rdx = t206;

    // 0x180a28cf9: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v10754;

    // 0x180a28d00: imul rdx, r9
    rdx = v14699;

    // 0x180a28d04: mov rsi, rdi
    rsi = v14679;

    // 0x180a28d07: sub rsi, rax
    rsi = t207;

    // 0x180a28d0a: sub rsi, rdx
    rsi = t208;

    // 0x180a28d17: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v10412;

    // 0x180a28d1e: mov r8, rbx
    r8 = v14733;

    // 0x180a28d21: xor r8, rdi
    r8 = t209;

    // 0x180a28d24: imul r8, rdi
    r8 = t210;

    // 0x180a28d28: mov rcx, r8
    rcx = v14744;

    // 0x180a28d2b: shr rcx, 0x3c
    rcx = t211;

    // 0x180a28d2f: mov r10, r8
    r10 = v14744;

    // 0x180a28d32: shr r10, 0x20
    r10 = t212;

    // 0x180a28d36: shr r10, cl
    r10 = t213;

    // 0x180a28d43: add rcx, rsi
    rcx = t214;

    // 0x180a28d46: xor r10, r8
    r10 = t215;

    // 0x180a28d49: imul r10, rdi
    r10 = t216;

    // 0x180a28d4d: xor r10, qword ptr [rbp - 0xb8]
    r10 = t217;

    // 0x180a28d5b: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v10363;

    // 0x180a28d66: lea rsi, [rdx + rcx]
    rsi = v14709;

    // 0x180a28d6a: add rsi, rax
    rsi = t218;

    // 0x180a28d6d: mov rdi, r10
    rdi = v14794;

    // 0x180a28d70: sub rdi, rax
    rdi = t219;

    // 0x180a28d73: sub rdi, rdx
    rdi = t220;

    // 0x180a28d76: sub rdi, rcx
    rdi = v14838;

    // 0x180a28d83: sub rax, rsi
    rax = t221;

    // 0x180a28d8e: sub rdi, rax
    rdi = v14846;

    // 0x180a28d9b: add rcx, rdi
    rcx = t222;

    // 0x180a28d9e: add rsi, qword ptr [rbp - 0x200]
    rsi = t223;

    // 0x180a28da5: add rsi, rax
    rsi = v14886;

    // 0x180a28db2: add rax, rsi
    rax = t224;

    // 0x180a28dbd: add rax, rcx
    rax = v14904;

    // 0x180a28dd1: mov rax, qword ptr [rbp - 0xc0]
    rax = v10941;

    // 0x180a28dd8: imul rcx, rax
    rcx = t225;

    // 0x180a28ddc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10902;

    // 0x180a28de3: sub rax, rdx
    rax = t226;

    // 0x180a28de6: imul rax, r9
    rax = v14945;

    // 0x180a28dea: add rax, rdx
    rax = t227;

    // 0x180a28ded: sub rcx, rax
    rcx = t228;

    // 0x180a28df4: mov r15, qword ptr [rbp - 0x58]
    r15 = v10915;

    // 0x180a28df8: mov r10, r15
    r10 = v14977;

    // 0x180a28dfb: sub r10, rax
    r10 = t229;

    // 0x180a28dfe: add rax, rcx
    rax = v14957;

    // 0x180a28e01: sub r10, rcx
    r10 = v14981;

    // 0x180a28e0e: mov rdi, r11
    rdi = v14122;

    // 0x180a28e11: xor rdi, rsi
    rdi = v15005;

    // 0x180a28e18: mov rcx, rdi
    rcx = v15016;

    // 0x180a28e1f: mov rdx, rdi
    rdx = v15016;

    // 0x180a28e29: mov r12, qword ptr [rbp - 0x188]
    r12 = v10800;

    // 0x180a28e34: add r10, rax
    r10 = v14989;

    // 0x180a28e4f: mov rsi, r11
    rsi = v14122;

    // 0x180a28e52: xor rsi, rax
    rsi = v15081;

    // 0x180a28e59: mov rcx, rsi
    rcx = v15092;

    // 0x180a28e60: mov r13, rsi
    r13 = v15092;

    // 0x180a28e67: shr r13, cl
    r13 = v15107;

    // 0x180a28ea3: imul rcx, r14
    rcx = v15167;

    // 0x180a28ea7: mov rdx, r15
    rdx = v14977;

    // 0x180a28eaa: sub rdx, rcx
    rdx = t230;

    // 0x180a28eb7: add rax, rdx
    rax = t231;

    // 0x180a28ec4: mov r14, qword ptr [rbp - 0x130]
    r14 = v10264;

    // 0x180a28edb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10736;

    // 0x180a28ee2: imul rsi, rax
    rsi = t232;

    // 0x180a28ee6: add rcx, rsi
    rcx = t233;

    // 0x180a28ee9: mov r10, rsi
    r10 = v15222;

    // 0x180a28ef6: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v10954;

    // 0x180a28f01: sub rdi, rcx
    rdi = t234;

    // 0x180a28f04: add rdx, rdi
    rdx = t235;

    // 0x180a28f07: imul rdx, r9
    rdx = v15252;

    // 0x180a28f0b: sub rsi, rcx
    rsi = t236;

    // 0x180a28f0e: sub rsi, rdx
    rsi = t237;

    // 0x180a28f1b: add rdi, rsi
    rdi = t238;

    // 0x180a28f1e: sub rax, r10
    rax = t239;

    // 0x180a28f21: sub rax, rdx
    rax = t240;

    // 0x180a28f24: add rdx, rcx
    rdx = t241;

    // 0x180a28f2b: mov r15, r8
    r15 = v14812;

    // 0x180a28f2e: sub rax, rdi
    rax = v15298;

    // 0x180a28f31: add rdx, rdi
    rdx = v15306;

    // 0x180a28f3e: add rcx, rdx
    rcx = t242;

    // 0x180a28f45: add rcx, rax
    rcx = v15338;

    // 0x180a28f59: imul rax, rbx
    rax = t243;

    // 0x180a28f5d: mov r12, rbx
    r12 = v14733;

    // 0x180a28f60: mov edi, eax
    rdi = t244;

    // 0x180a28f67: and edi, ebx
    rdi = t245;

    // 0x180a28f69: shl edi, 3
    rdi = t246;

    // 0x180a28f6c: mov ecx, eax
    rcx = t247;

    // 0x180a28f6e: and ecx, 0x1ff000
    rcx = t248;

    // 0x180a28f74: lea ecx, [rdi + rcx*8]
    rcx = t249;

    // 0x180a28f77: mov rsi, rax
    rsi = v15371;

    // 0x180a28f7a: shr rsi, 0x18
    rsi = t250;

    // 0x180a28f7e: mov edx, esi
    rdx = t251;

    // 0x180a28f80: and edx, ebx
    rdx = t252;

    // 0x180a28f88: shl edx, 3
    rdx = t253;

    // 0x180a28f8b: mov r8d, esi
    r8 = t254;

    // 0x180a28f8e: and r8d, 0xfffff000
    r8 = t255;

    // 0x180a28f95: lea ebx, [rdx + r8*8]
    rbx = t256;

    // 0x180a28f99: mov r8d, eax
    r8 = t257;

    // 0x180a28f9c: shr r8d, 0x15
    r8 = t258;

    // 0x180a28fa0: and r8d, 7
    r8 = t259;

    // 0x180a28fa4: or r8d, ebx
    r8 = t260;

    // 0x180a28fa7: and ebx, 0xfffff8
    rbx = t261;

    // 0x180a28faf: adc r8d, 0
    r8 = t262;

    // 0x180a28fb3: mov edi, r8d
    rdi = t262;

    // 0x180a28fb6: shl r8, 0x18
    r8 = t263;

    // 0x180a28fba: or rcx, r8
    rcx = t264;

    // 0x180a28fbd: mov r8, rax
    r8 = v15371;

    // 0x180a28fc0: shr r8, 0x30
    r8 = t265;

    // 0x180a28fc4: mov r9d, r8d
    r9 = t266;

    // 0x180a28fc7: and r9d, r10d
    r9 = t267;

    // 0x180a28fca: shr esi, 0x15
    rsi = t268;

    // 0x180a28fcd: and esi, 7
    rsi = t269;

    // 0x180a28fd0: lea esi, [rsi + r9*8]
    rsi = t270;

    // 0x180a28fd4: and r8d, 0xf000
    r8 = t271;

    // 0x180a28fdb: lea esi, [rsi + r8*8]
    rsi = t272;

    // 0x180a28fe5: and edi, r8d
    rdi = t273;

    // 0x180a28fea: adc esi, 0
    rsi = t274;

    // 0x180a28ff1: seta dl
    rdx = t275;

    // 0x180a28ff4: mov r9, r14
    r9 = v15201;

    // 0x180a2900b: adc edx, esi
    rdx = t276;

    // 0x180a29017: and rsi, rcx
    rsi = t277;

    // 0x180a2901a: shl rdx, 0x30
    rdx = t278;

    // 0x180a2901e: or rsi, rdx
    rsi = t279;

    // 0x180a2902b: imul rcx, rsi
    rcx = t280;

    // 0x180a29039: imul rdx, rsi
    rdx = t281;

    // 0x180a2903d: add r11, rdx
    r11 = v15692;

    // 0x180a29040: add rdx, qword ptr [rbp - 0x10]
    rdx = v15692;

    // 0x180a29044: mov r14, qword ptr [rbp - 0x1e0]
    r14 = v14523;

    // 0x180a2904b: imul r11, r14
    r11 = v15696;

    // 0x180a2904f: add rcx, r11
    rcx = t282;

    // 0x180a29052: sub rdx, r11
    rdx = t283;

    // 0x180a29055: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v10827;

    // 0x180a2905c: imul rdx, rdi
    rdx = t284;

    // 0x180a29060: add rdx, rcx
    rdx = t285;

    // 0x180a2908f: mov rcx, r12
    rcx = v15375;

    // 0x180a29092: imul rcx, r11
    rcx = t286;

    // 0x180a290a0: add rsi, rcx
    rsi = t287;

    // 0x180a290a3: add rsi, rdx
    rsi = t288;

    // 0x180a290a9: imul r11, r12
    r11 = t289;

    // 0x180a290ad: imul rsi, r14
    rsi = v15792;

    // 0x180a290b1: add rax, rsi
    rax = t290;

    // 0x180a290b4: sub r11, rsi
    r11 = t291;

    // 0x180a290b7: imul r11, rdi
    r11 = t292;

    // 0x180a290bb: add r11, rax
    r11 = t293;

    // 0x180a290d2: mov rcx, rax
    rcx = v15856;

    // 0x180a290d5: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10967;

    // 0x180a290d9: sub rcx, rdi
    rcx = t294;

    // 0x180a290e6: add r8, rcx
    r8 = t295;

    // 0x180a290e9: mov rsi, qword ptr [rbp - 0x188]
    rsi = v10800;

    // 0x180a290f4: add r8, rdi
    r8 = v15865;

    // 0x180a2910b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10982;

    // 0x180a2911f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10769;

    // 0x180a29126: or rdi, r14
    rdi = t296;

    // 0x180a29129: or rdi, r15
    rdi = v15941;

    // 0x180a2912c: imul rdi, rdx
    rdi = t297;

    // 0x180a29133: sub rax, rdi
    rax = t298;

    // 0x180a29140: add rdx, rax
    rdx = t299;

    // 0x180a29143: add rdi, rcx
    rdi = t300;

    // 0x180a29150: add rax, rdi
    rax = t301;

    // 0x180a29157: add rax, rdx
    rax = v15995;

    // 0x180a29161: mov rax, qword ptr [rbp - 0xa0]
    rax = v11655;

    // 0x180a29168: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11964;

    // 0x180a29172: mov r12, qword ptr [rbp - 0x80]
    r12 = v11012;

    // 0x180a2917a: mov r9, qword ptr [rbp - 0x50]
    r9 = v12873;

    // 0x180a29185: mov r14, rax
    r14 = v16026;

    // 0x180a291bd: mov rax, qword ptr [rbp - 0x30]
    rax = v12881;

    // 0x180a291d1: mov r10, qword ptr [rbp - 0xd8]
    r10 = v13415;

    // 0x180a29239: mov rdi, qword ptr [rbp - 0x70]
    rdi = v12212;

    // 0x180a29282: mov r9, rdx
    r9 = v16517;

    // 0x180a29285: mov rdx, r12
    rdx = v16032;

    // 0x180a29294: mov r12, r14
    r12 = v16055;

    // 0x180a292a1: mov r13, qword ptr [rbp - 0x10]
    r13 = v16080;

    // 0x180a292b0: mov r13, qword ptr [rbp - 0x78]
    r13 = v16178;

    // 0x180a292bf: mov r13, qword ptr [rbp - 0x18]
    r13 = v16247;

    // 0x180a29330: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11964;

    // 0x180a2933a: mov rax, qword ptr [rbp - 0x30]
    rax = v12881;

    // 0x180a2934c: mov r15, qword ptr [rbp - 0x68]
    r15 = v12864;

    // 0x180a2935e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v13415;

    // 0x180a29377: mov rsi, qword ptr [rbp - 0x40]
    rsi = v16048;

    // 0x180a293a5: mov r11, qword ptr [rbp - 0x10]
    r11 = v16565;

    // 0x180a293b4: mov rdi, rcx
    rdi = v16823;

    // 0x180a293d6: mov rsi, r12
    rsi = v16896;

    // 0x180a293fd: mov r10, qword ptr [rbp - 0x78]
    r10 = v16597;

    // 0x180a2941c: mov rbx, qword ptr [rbp - 0x80]
    rbx = v11012;

    // 0x180a29471: mov r11, qword ptr [rbp - 0x18]
    r11 = v16629;

    // 0x180a29490: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12881;

    // 0x180a294ae: mov r8, r13
    r8 = v17409;

    // 0x180a294df: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v16659;

    // 0x180a2950a: mov r10, qword ptr [rbp - 0x68]
    r10 = v12864;

    // 0x180a29530: mov rsi, qword ptr [rbp - 0x28]
    rsi = v17157;

    // 0x180a29536: mov r8, qword ptr [rbp - 0xd0]
    r8 = v17230;

    // 0x180a29543: mov rdi, qword ptr [rbp - 0x10]
    rdi = v17357;

    // 0x180a2957c: mov r10, qword ptr [rbp - 0x70]
    r10 = v16689;

    // 0x180a2959c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v16940;

    // 0x180a295a3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v16896;

    // 0x180a295b6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v13415;

    // 0x180a295c1: mov r14, qword ptr [rbp - 0xb0]
    r14 = v16659;

    // 0x180a295ea: mov rbx, qword ptr [rbp - 0x80]
    rbx = v17526;

    // 0x180a295ee: mov rsi, qword ptr [rbp - 0x18]
    rsi = v17652;

    // 0x180a29626: mov r15, qword ptr [rbp - 0x220]
    r15 = v16737;

    // 0x180a29638: mov rdi, qword ptr [rbp - 0x70]
    rdi = v16689;

    // 0x180a2965d: mov r14, qword ptr [rbp - 0x68]
    r14 = v17741;

    // 0x180a296bb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v17357;

    // 0x180a296c1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v17442;

    // 0x180a296cd: mov r8, qword ptr [rbp - 0x80]
    r8 = v17526;

    // 0x180a296d4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v17652;

    // 0x180a296e7: mov r11, qword ptr [rbp - 0x60]
    r11 = v17891;

    // 0x180a2975c: mov rsi, qword ptr [rbp - 0x228]
    rsi = v16783;

    // 0x180a2976e: mov rdx, rsi
    rdx = v18435;

    // 0x180a297c6: mov rdx, qword ptr [rbp - 0x148]
    rdx = v15132;

    // 0x180a297dd: mov rax, qword ptr [rbp - 0x138]
    rax = v16260;

    // 0x180a297e4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v16354;

    // 0x180a297ed: mov r13, rsi
    r13 = v18549;

    // 0x180a29831: mov r11, qword ptr [rbp - 0xe8]
    r11 = v13321;

    // 0x180a29857: mov r14, r11
    r14 = v18641;

    // 0x180a29872: mov r12, qword ptr [rbp - 0x88]
    r12 = v13690;

    // 0x180a298ce: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v12126;

    // 0x180a29955: mov rsi, qword ptr [rbp - 0x38]
    rsi = v18549;

    // 0x180a2998b: mov rbx, r12
    rbx = v19172;

    // 0x180a2998e: mov rcx, rsi
    rcx = v19061;

    // 0x180a29995: mov r12, qword ptr [rbp - 0x230]
    r12 = v17093;

    // 0x180a2999f: mov rax, rcx
    rax = v19184;

    // 0x180a29a3a: mov rcx, rsi
    rcx = v19061;

    // 0x180a29a49: mov rsi, r11
    rsi = v19314;

    // 0x180a29a6d: mov rdx, qword ptr [rbp - 0x180]
    rdx = v11291;

    // 0x180a29a74: mov rsi, qword ptr [rbp - 0x178]
    rsi = v11322;

    // 0x180a29a7b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10980;

    // 0x180a29ac6: mov rax, qword ptr [rbp - 0xf8]
    rax = v19393;

    // 0x180a29b25: mov r11, qword ptr [rbp - 0x88]
    r11 = v19321;

    // 0x180a29b50: mov rax, qword ptr [rbp - 0xf0]
    rax = v19314;

    // 0x180a29b9a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v16940;

    // 0x180a29bb4: mov rcx, qword ptr [rbp - 0x338]
    rcx = v11486;

    // 0x180a29bbb: mov rdx, qword ptr [rbp - 0x330]
    rdx = v11514;

    // 0x180a29bcb: mov rcx, qword ptr [rbp - 0x98]
    rcx = v16823;

    // 0x180a29be7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v18549;

    // 0x180a29bf1: mov rdx, qword ptr [rbp - 0x238]
    rdx = v17409;

    // 0x180a29c01: mov rdi, qword ptr [rbp - 0x240]
    rdi = v17209;

    // 0x180a29c29: mov rdx, qword ptr [rbp - 0x318]
    rdx = v11919;

    // 0x180a29c30: mov rsi, qword ptr [rbp - 0x310]
    rsi = v11984;

    // 0x180a29c47: mov rdi, qword ptr [rbp - 0x40]
    rdi = v16905;

    // 0x180a29c62: mov rsi, qword ptr [rbp - 0x160]
    rsi = v16834;

    // 0x180a29c8d: mov rsi, qword ptr [rbp - 0x328]
    rsi = v11675;

    // 0x180a29c94: mov rdi, qword ptr [rbp - 0x320]
    rdi = v11790;

    // 0x180a29cba: mov rdx, qword ptr [rbp - 0x2f8]
    rdx = v12656;

    // 0x180a29cc1: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v12716;

    // 0x180a29cdf: mov rsi, qword ptr [rbp - 0x168]
    rsi = v16856;

    // 0x180a29d07: mov rsi, qword ptr [rbp - 0x308]
    rsi = v12095;

    // 0x180a29d0e: mov rdi, qword ptr [rbp - 0x300]
    rdi = v12270;

    // 0x180a29d24: mov rdx, qword ptr [rbp - 0x2d8]
    rdx = v13112;

    // 0x180a29d2b: mov rsi, qword ptr [rbp - 0x2d0]
    rsi = v13179;

    // 0x180a29d67: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v12842;

    // 0x180a29d6e: mov rdi, qword ptr [rbp - 0x2e0]
    rdi = v12987;

    // 0x180a29d78: mov rdx, qword ptr [rbp - 0x170]
    rdx = v16878;

    // 0x180a29d9a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v13859;

    // 0x180a29da1: mov rsi, qword ptr [rbp - 0x288]
    rsi = v13926;

    // 0x180a29dda: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v13288;

    // 0x180a29de1: mov r10, qword ptr [rbp - 0x2b8]
    r10 = v13467;

    // 0x180a29dec: mov rdx, qword ptr [rbp - 0x138]
    rdx = v19583;

    // 0x180a29e12: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v18084;

    // 0x180a29e43: mov r10, qword ptr [rbp - 0x140]
    r10 = v19608;

    // 0x180a29e60: mov rax, qword ptr [rbp - 0x90]
    rax = v20073;

    // 0x180a29e67: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v20144;

    // 0x180a29e8e: mov rax, qword ptr [rbp - 0x38]
    rax = v18549;

    // 0x180a29ec2: mov rsi, qword ptr [rbp - 0x148]
    rsi = v19930;

    // 0x180a29ecf: mov rdx, qword ptr [rbp - 0x2a8]
    rdx = v14047;

    // 0x180a29ed6: mov r14, qword ptr [rbp - 0x298]
    r14 = v14075;

    // 0x180a29edd: mov r13, qword ptr [rbp - 0x290]
    r13 = v14101;

    // 0x180a29ef1: mov r13, qword ptr [rbp - 0x120]
    r13 = v19366;

    // 0x180a29f29: mov rsi, qword ptr [rbp - 0x340]
    rsi = v9497;

    // 0x180a29f30: mov r14, qword ptr [rbp - 0x128]
    r14 = v14916;

    // 0x180a29f3a: mov r14, qword ptr [rbp - 0x348]
    r14 = v10861;

    // 0x180a29f45: mov r14, qword ptr [rbp - 0x278]
    r14 = v15051;

    // 0x180a29f50: mov r14, qword ptr [rbp - 0x270]
    r14 = v15350;

    // 0x180a29f5e: mov r14, qword ptr [rbp - 0x268]
    r14 = v15740;

    // 0x180a29f6c: mov r14, qword ptr [rbp - 0x260]
    r14 = v15835;

    // 0x180a29f7a: mov r14, qword ptr [rbp - 0x258]
    r14 = v15891;

    // 0x180a29f88: mov r14, qword ptr [rbp - 0x250]
    r14 = v16007;

    // 0x180a29fef: mov rdx, qword ptr [rbp - 0x88]
    rdx = v19992;

    // 0x180a29ffd: or rdx, rcx
    rdx = v21354;

    // 0x180a2a00e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v18521;

    // 0x180a2a01f: mov rbx, qword ptr [rbp - 0x1e0]
    rbx = v14523;

    // 0x180a2a026: imul rax, rbx
    rax = v21383;

    // 0x180a2a02a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v18504;

    // 0x180a2a034: imul rcx, qword ptr [rbp - 0x1f0]
    rcx = t302;

    // 0x180a2a03c: add rcx, rdx
    rcx = t303;

    // 0x180a2a03f: mov r12, rsi
    r12 = v21075;

    // 0x180a2a05a: imul rax, rbx
    rax = v21450;

    // 0x180a2a06b: mov r8, qword ptr [rbp - 0x190]
    r8 = v9737;

    // 0x180a2a072: imul rcx, r8
    rcx = v21464;

    // 0x180a2a079: mov rdx, qword ptr [rbp - 0x280]
    rdx = v14679;

    // 0x180a2a083: mov r11, qword ptr [rbp - 0x200]
    r11 = v10876;

    // 0x180a2a09a: mov r9, qword ptr [rbp - 0x208]
    r9 = v10023;

    // 0x180a2a0a1: imul rax, r9
    rax = t304;

    // 0x180a2a0a5: sub rdx, rax
    rdx = t305;

    // 0x180a2a0a8: mov rsi, rdx
    rsi = v21522;

    // 0x180a2a0b5: add rdx, rsi
    rdx = t306;

    // 0x180a2a0c9: mov r10, qword ptr [rbp - 0x350]
    r10 = v10889;

    // 0x180a2a0d0: mov rdi, r10
    rdi = v21551;

    // 0x180a2a0d9: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v10363;

    // 0x180a2a0e4: sub rdi, rax
    rdi = t307;

    // 0x180a2a0e7: sub rdi, rdx
    rdi = v21577;

    // 0x180a2a0f4: add rsi, rdi
    rsi = t308;

    // 0x180a2a0ff: add rax, rcx
    rax = t309;

    // 0x180a2a102: add rax, rdx
    rax = v21607;

    // 0x180a2a10f: add rcx, rax
    rcx = t310;

    // 0x180a2a112: add rcx, rsi
    rcx = v21625;

    // 0x180a2a127: imul rax, rbx
    rax = v21652;

    // 0x180a2a12b: mov rcx, r10
    rcx = v21551;

    // 0x180a2a131: mov rdi, qword ptr [rbp - 0x2c8]
    rdi = v14541;

    // 0x180a2a138: sub rcx, rdi
    rcx = t311;

    // 0x180a2a145: add rdx, rcx
    rdx = t312;

    // 0x180a2a148: add rcx, qword ptr [rbp - 0x2a0]
    rcx = t313;

    // 0x180a2a14f: mov r10, qword ptr [rbp - 0x210]
    r10 = v10787;

    // 0x180a2a15a: sub rcx, rdx
    rcx = v21688;

    // 0x180a2a167: add rsi, rcx
    rsi = t314;

    // 0x180a2a16a: mov rcx, rdi
    rcx = v21668;

    // 0x180a2a16d: add rcx, r11
    rcx = t315;

    // 0x180a2a170: add rcx, rdx
    rcx = v21722;

    // 0x180a2a173: mov rdx, rcx
    rdx = v21730;

    // 0x180a2a180: add rcx, rdx
    rcx = t316;

    // 0x180a2a183: mov r11, qword ptr [rbp - 0x218]
    r11 = v10718;

    // 0x180a2a18e: add rcx, rsi
    rcx = v21742;

    // 0x180a2a1a3: imul rcx, rbx
    rcx = v21775;

    // 0x180a2a1b4: imul rdx, r8
    rdx = v21783;

    // 0x180a2a1c8: imul rsi, r9
    rsi = t317;

    // 0x180a2a1cc: sub rcx, rsi
    rcx = t318;

    // 0x180a2a1d9: add rdi, rcx
    rdi = t319;

    // 0x180a2a1dc: imul rdi, qword ptr [rbp - 0x1f8]
    rdi = v21827;

    // 0x180a2a1e4: sub rcx, rdi
    rcx = t320;

    // 0x180a2a1f1: add r8, rcx
    r8 = t321;

    // 0x180a2a1f8: sub rcx, r8
    rcx = v21839;

    // 0x180a2a205: add r9, rcx
    r9 = t322;

    // 0x180a2a20c: sub rcx, r9
    rcx = v21861;

    // 0x180a2a219: add r10, rcx
    r10 = t323;

    // 0x180a2a223: add rax, rsi
    rax = t324;

    // 0x180a2a226: add rax, rdi
    rax = t325;

    // 0x180a2a229: add rax, r8
    rax = v21921;

    // 0x180a2a22c: add rax, r9
    rax = v21929;

    // 0x180a2a22f: add rax, r10
    rax = v21937;

    // 0x180a2a23c: add rcx, rax
    rcx = t326;

    // 0x180a2a23f: add rcx, qword ptr [rbp - 0x128]
    rcx = t327;

    // 0x180a2a24d: pop rbp
    rbp = v8693;

    // 0x1803d98a9: mov rsp, r12
    rsp = v21435;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8864;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v21090;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v21103;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v21116;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v21129;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8879;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8876;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v21142;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v21155;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8870;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v21168;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8873;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v21427;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8693;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8697;

    // 0x18001bc31: mov rdi, rcx
    rdi = v22011;

    // 0x18001bc3e: mov r15, rcx
    r15 = v22011;

    // 0x18001bc41: imul r15, rax
    r15 = t328;

    // 0x18001bc45: mov r8, r15
    r8 = v22173;

    // 0x18001bc48: shr r8, 0x20
    r8 = t329;

    // 0x18001bc4c: mov rcx, r15
    rcx = v22173;

    // 0x18001bc4f: shr rcx, 0x3c
    rcx = t330;

    // 0x18001bc53: shr r8, cl
    r8 = t331;

    // 0x18001bd99: pop rbx
    rbx = v22031;

    // 0x18001bd9a: pop rdi
    rdi = v21997;

    // 0x18001bd9b: pop rsi
    rsi = v22039;

    // 0x18001bd9c: pop r12
    r12 = v22033;

    // 0x18001bd9e: pop r13
    r13 = v22043;

    // 0x18001bda0: pop r14
    r14 = v22023;

    // 0x18001bda2: pop r15
    r15 = v22019;

    // 0x180390143: pop rax
    rax = v22169;

    // 0x18039025e: pop rbx
    rbx = v22221;

    // 0x18039025f: pop rax
    rax = v22307;

    // 0x1803901b4: pop rax
    rax = v22434;

    // 0x180bd3576: mov rax, qword ptr [r12]
    rax = v22861;

    // 0x180ee1253: mov rbp, rsp
    rbp = v22954;

    // 0x180ee1256: sub rsp, 0x108
    rsp = 0x7fff001fed28;

    // 0x180ee125d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v22013;

    // 0x180ee126c: mov rax, qword ptr [r12 + 0xf8]
    rax = v22230;

    // 0x180ee1274: mov r11, r12
    r11 = v22857;

    // 0x180ee1281: imul rdx, rcx
    rdx = t332;

    // 0x180ee128b: mov edi, edx
    rdi = t333;

    // 0x180ee128d: and edi, r12d
    rdi = t334;

    // 0x180ee1290: lea r9d, [rax + rdx]
    r9 = t335;

    // 0x180ee1294: and r9d, r12d
    r9 = t336;

    // 0x180ee1297: mov rcx, rax
    rcx = v22989;

    // 0x180ee129e: mov r8, rdx
    r8 = v22995;

    // 0x180ee12a1: mov r10, rdx
    r10 = v22995;

    // 0x180ee12a4: shr r8, 0x18
    r8 = t337;

    // 0x180ee12a8: mov esi, r8d
    rsi = t338;

    // 0x180ee12af: and esi, r12d
    rsi = t339;

    // 0x180ee12b7: seta dl
    rdx = t340;

    // 0x180ee12ba: add ecx, edx
    rcx = t341;

    // 0x180ee12bc: lea edi, [rcx + r8]
    rdi = t342;

    // 0x180ee12c0: mov ebx, edi
    rbx = t342;

    // 0x180ee12c2: and ebx, r12d
    rbx = t343;

    // 0x180ee12c5: shl rdi, 0x18
    rdi = t344;

    // 0x180ee12c9: or r9, rdi
    r9 = t345;

    // 0x180ee12d0: mov rdi, r10
    rdi = v23034;

    // 0x180ee12d3: shr rdi, 0x30
    rdi = t346;

    // 0x180ee12de: add eax, edi
    rax = t347;

    // 0x180ee12e4: mov r8, qword ptr [r11 + 0x198]
    r8 = v22915;

    // 0x180ee12eb: seta dil
    rdi = t348;

    // 0x180ee12f8: sub ecx, esi
    rcx = t349;

    // 0x180ee12fa: mov r13, rsi
    r13 = v23175;

    // 0x180ee12fd: and ecx, r12d
    rcx = t350;

    // 0x180ee1309: sete sil
    rsi = t351;

    // 0x180ee130d: and esi, edx
    rsi = t352;

    // 0x180ee130f: or esi, edi
    rsi = t353;

    // 0x180ee1311: add esi, eax
    rsi = t354;

    // 0x180ee1313: shl rsi, 0x30
    rsi = t355;

    // 0x180ee1321: and r9, rax
    r9 = t356;

    // 0x180ee1324: or r9, rsi
    r9 = t357;

    // 0x180ee1357: mov r8, rcx
    r8 = v23337;

    // 0x180ee135e: mov rax, qword ptr [r11 + 0x170]
    rax = v22595;

    // 0x180ee13d4: sub rdx, r9
    rdx = t358;

    // 0x180ee13d7: imul rdx, r8
    rdx = v23508;

    // 0x180ee1468: mov rcx, qword ptr [r11 + 0x190]
    rcx = v22057;

    // 0x180ee148b: mov esi, r10d
    rsi = t359;

    // 0x180ee148e: neg esi
    rsi = t360;

    // 0x180ee1490: and esi, r12d
    rsi = t361;

    // 0x180ee1496: sub r11d, r10d
    r11 = t362;

    // 0x180ee1499: and r11d, r12d
    r11 = t363;

    // 0x180ee149c: mov r8, rax
    r8 = v23807;

    // 0x180ee14b6: seta cl
    rcx = t364;

    // 0x180ee14be: seta dl
    rdx = t365;

    // 0x180ee14c1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v23036;

    // 0x180ee14c5: add esi, ecx
    rsi = t366;

    // 0x180ee14ca: sub edi, esi
    rdi = t367;

    // 0x180ee14cc: add edi, edx
    rdi = t368;

    // 0x180ee14ce: mov ebx, edi
    rbx = t368;

    // 0x180ee14d0: shl rdi, 0x18
    rdi = t369;

    // 0x180ee14d4: or r11, rdi
    r11 = t370;

    // 0x180ee14d7: mov r9d, esi
    r9 = t366;

    // 0x180ee14da: neg r9d
    r9 = t371;

    // 0x180ee14e2: and r9d, edi
    r9 = t372;

    // 0x180ee14e5: and ebx, edi
    rbx = t373;

    // 0x180ee14f1: seta r10b
    r10 = t374;

    // 0x180ee14f5: add r8d, edx
    r8 = t375;

    // 0x180ee14f8: mov rbx, r13
    rbx = v23191;

    // 0x180ee1502: sub r8d, ebx
    r8 = t376;

    // 0x180ee1505: and r8d, edi
    r8 = t377;

    // 0x180ee1519: sete dil
    rdi = t378;

    // 0x180ee151d: and edi, edx
    rdi = t379;

    // 0x180ee151f: or edi, r10d
    rdi = t380;

    // 0x180ee1527: seta dl
    rdx = t381;

    // 0x180ee152a: add esi, ebx
    rsi = t382;

    // 0x180ee152c: neg esi
    rsi = t383;

    // 0x180ee152e: and esi, r13d
    rsi = t384;

    // 0x180ee1536: sete bl
    rbx = t385;

    // 0x180ee1539: and ebx, ecx
    rbx = t386;

    // 0x180ee153b: or ebx, edx
    rbx = t387;

    // 0x180ee153d: add edi, eax
    rdi = t380;

    // 0x180ee153f: add ebx, dword ptr [rbp - 0x88]
    rbx = t388;

    // 0x180ee1545: sub edi, ebx
    rdi = t389;

    // 0x180ee1547: shl rdi, 0x30
    rdi = t390;

    // 0x180ee1555: and r11, rax
    r11 = t391;

    // 0x180ee1558: or r11, rdi
    r11 = t392;

    // 0x180ee1565: mov rsi, r11
    rsi = v24214;

    // 0x180ee1568: mov rdi, r11
    rdi = v24214;

    // 0x180ee156f: xor rsi, rdx
    rsi = t393;

    // 0x180ee1572: imul rsi, rdx
    rsi = t394;

    // 0x180ee1576: mov rcx, rsi
    rcx = v24245;

    // 0x180ee1579: shr rcx, 0x3c
    rcx = t395;

    // 0x180ee157d: mov rax, rsi
    rax = v24245;

    // 0x180ee1580: shr rax, 0x20
    rax = t396;

    // 0x180ee1584: shr rax, cl
    rax = t397;

    // 0x180ee1587: xor rax, rsi
    rax = t398;

    // 0x180ee158a: imul rax, rdx
    rax = t399;

    // 0x180ee1598: xor rdi, rsi
    rdi = t400;

    // 0x180ee159b: imul rdi, rsi
    rdi = t401;

    // 0x180ee159f: mov rcx, rdi
    rcx = v24294;

    // 0x180ee15a2: shr rcx, 0x3c
    rcx = t402;

    // 0x180ee15a6: mov rdx, rdi
    rdx = v24294;

    // 0x180ee15a9: shr rdx, 0x20
    rdx = t403;

    // 0x180ee15ad: shr rdx, cl
    rdx = t404;

    // 0x180ee15b0: xor rdx, rdi
    rdx = t405;

    // 0x180ee15b3: imul rdx, rsi
    rdx = t406;

    // 0x180ee15b7: mov edi, edx
    rdi = t407;

    // 0x180ee15b9: xor edi, eax
    rdi = t408;

    // 0x180ee15bb: xor rdx, rax
    rdx = t409;

    // 0x180ee15c8: xor rax, rdx
    rax = t410;

    // 0x180ee15d5: add rcx, rax
    rcx = t411;

    // 0x180ee15dd: and esi, ecx
    rsi = t412;

    // 0x180ee15e4: and edx, ecx
    rdx = t413;

    // 0x180ee15e6: mov r9d, edx
    r9 = t413;

    // 0x180ee15f0: imul r9d, r15d
    r9 = t414;

    // 0x180ee15f4: mov r10d, edx
    r10 = t413;

    // 0x180ee15f7: mov r15d, dword ptr [rbp - 8]
    r15 = 0xe51;

    // 0x180ee15fb: imul r10d, r15d
    r10 = t415;

    // 0x180ee15ff: mov ebx, r10d
    rbx = t415;

    // 0x180ee1602: shl ebx, 0xc
    rbx = t416;

    // 0x180ee1605: shr esi, 0xc
    rsi = t417;

    // 0x180ee160b: imul esi, eax
    rsi = t418;

    // 0x180ee160e: mov eax, esi
    rax = t418;

    // 0x180ee1610: shl eax, 0xc
    rax = t419;

    // 0x180ee1613: add eax, r9d
    rax = t420;

    // 0x180ee1616: mov r8d, eax
    r8 = t420;

    // 0x180ee1619: add eax, ebx
    rax = t421;

    // 0x180ee161b: mov r12d, edi
    r12 = t408;

    // 0x180ee161e: mov r11d, edi
    r11 = t408;

    // 0x180ee1621: xor edi, 0xe920281c
    rdi = t422;

    // 0x180ee1627: mov ebx, eax
    rbx = t421;

    // 0x180ee1629: mov r14d, 0x1fffff
    r14 = 0x1fffff;

    // 0x180ee162f: and ebx, r14d
    rbx = t423;

    // 0x180ee1632: lea r13d, [rdi + rax]
    r13 = t424;

    // 0x180ee1636: add r13d, 0xa283f5e3
    r13 = t425;

    // 0x180ee163d: and r13d, r14d
    r13 = t426;

    // 0x180ee1644: shr rcx, 0x18
    rcx = t427;

    // 0x180ee1648: imul ecx, dword ptr [rbp - 0x60]
    rcx = t428;

    // 0x180ee164c: imul edx, dword ptr [rbp - 0x10]
    rdx = t429;

    // 0x180ee1650: add edx, ecx
    rdx = t430;

    // 0x180ee1652: mov ecx, dword ptr [rbp - 0x28]
    rcx = t417;

    // 0x180ee1655: imul ecx, r15d
    rcx = t431;

    // 0x180ee1659: add ecx, edx
    rcx = t432;

    // 0x180ee165b: shr r10d, 0xc
    r10 = t433;

    // 0x180ee165f: add r10d, ecx
    r10 = t434;

    // 0x180ee1662: shr esi, 0xc
    rsi = t435;

    // 0x180ee1665: add esi, r10d
    rsi = t436;

    // 0x180ee1668: xor r12b, 0xa7
    r12 = t437;

    // 0x180ee166c: add r12b, 0x16
    r12 = t438;

    // 0x180ee1670: xor r11b, 0x7d
    r11 = t439;

    // 0x180ee1674: add r11b, 0xea
    r11 = t440;

    // 0x180ee1678: lea ecx, [rdi - 0x5d7c0a1d]
    rcx = t441;

    // 0x180ee167e: shr ecx, 0x15
    rcx = t442;

    // 0x180ee1681: mov edi, 0xffffff
    rdi = 0xffffff;

    // 0x180ee1686: and r8d, edi
    r8 = t443;

    // 0x180ee1689: and eax, edi
    rax = t444;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t445;
    *(uint8_t*)0x7fff001fee4e = t446;
    *(uint8_t*)0x7fff001fee4d = t447;
    *(uint8_t*)0x7fff001fee4c = t448;
    *(uint8_t*)0x7fff001fee4b = t449;
    *(uint8_t*)0x7fff001fee4a = t450;
    *(uint8_t*)0x7fff001fee49 = t451;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t452;
    *(uint8_t*)0x7fff001fee7e = t453;
    *(uint8_t*)0x7fff001fee7d = t454;
    *(uint8_t*)0x7fff001fee7c = t455;
    *(uint8_t*)0x7fff001fee7b = t456;
    *(uint8_t*)0x7fff001fee7a = t457;
    *(uint8_t*)0x7fff001fee79 = t458;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t459;
    *(uint8_t*)0x7fff001fee26 = t460;
    *(uint8_t*)0x7fff001fee25 = t461;
    *(uint8_t*)0x7fff001fee24 = t462;
    *(uint8_t*)0x7fff001fee23 = t463;
    *(uint8_t*)0x7fff001fee22 = t464;
    *(uint8_t*)0x7fff001fee21 = t465;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t466;
    *(uint8_t*)0x7fff001feebe = t467;
    *(uint8_t*)0x7fff001feebd = t468;
    *(uint8_t*)0x7fff001feebc = t469;
    *(uint8_t*)0x7fff001feebb = t470;
    *(uint8_t*)0x7fff001feeba = t471;
    *(uint8_t*)0x7fff001feeb9 = t472;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t473;
    *(uint8_t*)0x7fff001feec6 = t474;
    *(uint8_t*)0x7fff001feec5 = t475;
    *(uint8_t*)0x7fff001feec4 = t476;
    *(uint8_t*)0x7fff001feec3 = t477;
    *(uint8_t*)0x7fff001feec2 = t478;
    *(uint8_t*)0x7fff001feec1 = t479;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t480;
    *(uint8_t*)0x7fff001feee6 = t481;
    *(uint8_t*)0x7fff001feee5 = t482;
    *(uint8_t*)0x7fff001feee4 = t483;
    *(uint8_t*)0x7fff001feee3 = t484;
    *(uint8_t*)0x7fff001feee2 = t485;
    *(uint8_t*)0x7fff001feee1 = t486;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t487;
    *(uint8_t*)0x7fff001feefe = t488;
    *(uint8_t*)0x7fff001feefd = t489;
    *(uint8_t*)0x7fff001feefc = t490;
    *(uint8_t*)0x7fff001feefb = t491;
    *(uint8_t*)0x7fff001feefa = t492;
    *(uint8_t*)0x7fff001feef9 = t493;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t494;
    *(uint8_t*)0x7fff001fef0e = t495;
    *(uint8_t*)0x7fff001fef0d = t496;
    *(uint8_t*)0x7fff001fef0c = t497;
    *(uint8_t*)0x7fff001fef0b = t498;
    *(uint8_t*)0x7fff001fef0a = t499;
    *(uint8_t*)0x7fff001fef09 = t500;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t501;
    *(uint8_t*)0x7fff001fef36 = t502;
    *(uint8_t*)0x7fff001fef35 = t503;
    *(uint8_t*)0x7fff001fef34 = t504;
    *(uint8_t*)0x7fff001fef33 = t505;
    *(uint8_t*)0x7fff001fef32 = t506;
    *(uint8_t*)0x7fff001fef31 = t507;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t508;
    *(uint8_t*)0x7fff001fef66 = t509;
    *(uint8_t*)0x7fff001fef65 = t510;
    *(uint8_t*)0x7fff001fef64 = t511;
    *(uint8_t*)0x7fff001fef63 = t512;
    *(uint8_t*)0x7fff001fef62 = t513;
    *(uint8_t*)0x7fff001fef61 = t514;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t515;
    *(uint8_t*)0x7fff001fef7e = t516;
    *(uint8_t*)0x7fff001fef7d = t517;
    *(uint8_t*)0x7fff001fef7c = t518;
    *(uint8_t*)0x7fff001fef7b = t519;
    *(uint8_t*)0x7fff001fef7a = t520;
    *(uint8_t*)0x7fff001fef79 = t521;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t522;
    *(uint8_t*)0x7fff001fefbe = t523;
    *(uint8_t*)0x7fff001fefbd = t524;
    *(uint8_t*)0x7fff001fefbc = t525;
    *(uint8_t*)0x7fff001fefbb = t526;
    *(uint8_t*)0x7fff001fefba = t527;
    *(uint8_t*)0x7fff001fefb9 = t528;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d6936: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d98f6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d98f80: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814d9189: push rbp
    *(uint8_t*)0x7fff001fee37 = t522;
    *(uint8_t*)0x7fff001fee36 = t523;
    *(uint8_t*)0x7fff001fee35 = t524;
    *(uint8_t*)0x7fff001fee34 = t525;
    *(uint8_t*)0x7fff001fee33 = t526;
    *(uint8_t*)0x7fff001fee32 = t527;
    *(uint8_t*)0x7fff001fee31 = t528;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814d919c: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1814d91ab: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1814d91bc: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd50567dff7091837;

    // 0x1814d91d0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd50567dff7091838;

    // 0x1814d920a: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x19;

    // 0x1814d9224: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x1814d9228: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d9258: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3018;

    // 0x1814d9264: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t529;
    *(uint8_t*)0x7fff001fedd6 = t530;
    *(uint8_t*)0x7fff001fedd5 = t531;
    *(uint8_t*)0x7fff001fedd4 = t532;
    *(uint8_t*)0x7fff001fedd3 = t533;
    *(uint8_t*)0x7fff001fedd2 = t534;
    *(uint8_t*)0x7fff001fedd1 = t535;
    *(uint64_t*)0x7fff001fedd0 = v3031;

    // 0x1814d926d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t536;
    *(uint8_t*)0x7fff001fedc6 = t537;
    *(uint8_t*)0x7fff001fedc5 = t538;
    *(uint8_t*)0x7fff001fedc4 = t539;
    *(uint8_t*)0x7fff001fedc3 = t540;
    *(uint8_t*)0x7fff001fedc2 = t541;
    *(uint8_t*)0x7fff001fedc1 = t542;
    *(uint64_t*)0x7fff001fedc0 = v3044;

    // 0x1814d9276: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v3057;

    // 0x1814d9282: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t543;
    *(uint8_t*)0x7fff001feda6 = t544;
    *(uint8_t*)0x7fff001feda5 = t545;
    *(uint8_t*)0x7fff001feda4 = t546;
    *(uint8_t*)0x7fff001feda3 = t547;
    *(uint8_t*)0x7fff001feda2 = t548;
    *(uint8_t*)0x7fff001feda1 = t549;
    *(uint64_t*)0x7fff001feda0 = v3070;

    // 0x1814d9291: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t550;
    *(uint8_t*)0x7fff001fed16 = t551;
    *(uint8_t*)0x7fff001fed15 = t552;
    *(uint8_t*)0x7fff001fed14 = t553;
    *(uint8_t*)0x7fff001fed13 = t554;
    *(uint8_t*)0x7fff001fed12 = t555;
    *(uint8_t*)0x7fff001fed11 = t556;
    *(uint64_t*)0x7fff001fed10 = v3083;

    // 0x1814d92a0: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t557;
    *(uint8_t*)0x7fff001fed0e = t558;
    *(uint8_t*)0x7fff001fed0d = t559;
    *(uint8_t*)0x7fff001fed0c = t560;
    *(uint8_t*)0x7fff001fed0b = t561;
    *(uint8_t*)0x7fff001fed0a = t562;
    *(uint8_t*)0x7fff001fed09 = t563;
    *(uint64_t*)0x7fff001fed08 = v3096;

    // 0x1814d92af: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t564;
    *(uint8_t*)0x7fff001fed8e = t565;
    *(uint8_t*)0x7fff001fed8d = t566;
    *(uint8_t*)0x7fff001fed8c = t567;
    *(uint8_t*)0x7fff001fed8b = t568;
    *(uint8_t*)0x7fff001fed8a = t569;
    *(uint8_t*)0x7fff001fed89 = t570;
    *(uint64_t*)0x7fff001fed88 = v3109;

    // 0x1814d92be: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3122;

    // 0x1814d92ca: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t571;
    *(uint8_t*)0x7fff001fed06 = t572;
    *(uint8_t*)0x7fff001fed05 = t573;
    *(uint8_t*)0x7fff001fed04 = t574;
    *(uint8_t*)0x7fff001fed03 = t575;
    *(uint8_t*)0x7fff001fed02 = t576;
    *(uint8_t*)0x7fff001fed01 = t577;
    *(uint64_t*)0x7fff001fed00 = v3135;

    // 0x1814d92d9: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t578;
    *(uint8_t*)0x7fff001fecfe = t579;
    *(uint8_t*)0x7fff001fecfd = t580;
    *(uint8_t*)0x7fff001fecfc = t581;
    *(uint8_t*)0x7fff001fecfb = t582;
    *(uint8_t*)0x7fff001fecfa = t583;
    *(uint8_t*)0x7fff001fecf9 = t584;
    *(uint64_t*)0x7fff001fecf8 = v3148;

    // 0x1814d92e8: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t585;
    *(uint8_t*)0x7fff001fecf6 = t586;
    *(uint8_t*)0x7fff001fecf5 = t587;
    *(uint8_t*)0x7fff001fecf4 = t588;
    *(uint8_t*)0x7fff001fecf3 = t589;
    *(uint8_t*)0x7fff001fecf2 = t590;
    *(uint8_t*)0x7fff001fecf1 = t591;
    *(uint64_t*)0x7fff001fecf0 = v3161;

    // 0x1814d92f7: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t592;
    *(uint8_t*)0x7fff001fecee = t593;
    *(uint8_t*)0x7fff001feced = t594;
    *(uint8_t*)0x7fff001fecec = t595;
    *(uint8_t*)0x7fff001feceb = t596;
    *(uint8_t*)0x7fff001fecea = t597;
    *(uint8_t*)0x7fff001fece9 = t598;
    *(uint64_t*)0x7fff001fece8 = v3174;

    // 0x1814d9383: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3189;

    // 0x1814d93a9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3291;

    // 0x1814d9405: cmp r14, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d940b: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v3500;

    // 0x1814d9426: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3535;

    // 0x1814d942d: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2849;

    // 0x1814d946b: cmp esi, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d947f: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d94dd: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1814d959e: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3922;

    // 0x1814d95b4: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4018;

    // 0x1814d95fa: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4098;

    // 0x1814d960e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4120;

    // 0x1814d963c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4171;

    // 0x1814d9644: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v4190;

    // 0x1814d9695: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d96af: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d96b4: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d96c5: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d9857: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4944;

    // 0x1814d986e: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4961;

    // 0x1814d988a: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v4218;

    // 0x1814d9892: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v5023;

    // 0x1814d98a3: cmp rdx, r8
    *(bytes<0>*)<sym> = v5050;

    // 0x1814d98ac: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1814d9949: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5270;

    // 0x1814d9972: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5321;

    // 0x1814d99b7: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5408;

    // 0x1814d99fe: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d9a05: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v5510;

    // 0x1814d9a19: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5527;

    // 0x1814d9b10: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x61462c874f010c37;

    // 0x1814d9b20: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5828;

    // 0x1814d9b56: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v5899;

    // 0x1814d9beb: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v6076;

    // 0x1814d9bfd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6100;

    // 0x1814d9c04: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6120;

    // 0x1814d9c10: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6140;

    // 0x1814d9c1e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6157;

    // 0x1814d9dc9: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v6525;

    // 0x1814d9dd4: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6697;

    // 0x1814d9e13: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t599;
    *(uint8_t*)0x7fff001fed6e = t600;
    *(uint8_t*)0x7fff001fed6d = t601;
    *(uint8_t*)0x7fff001fed6c = t602;
    *(uint8_t*)0x7fff001fed6b = t603;
    *(uint8_t*)0x7fff001fed6a = t604;
    *(uint8_t*)0x7fff001fed69 = t605;
    *(uint64_t*)0x7fff001fed68 = v6753;

    // 0x1814d9e24: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t606;
    *(uint8_t*)0x7fff001fed76 = t607;
    *(uint8_t*)0x7fff001fed75 = t608;
    *(uint8_t*)0x7fff001fed74 = t609;
    *(uint8_t*)0x7fff001fed73 = t610;
    *(uint8_t*)0x7fff001fed72 = t611;
    *(uint8_t*)0x7fff001fed71 = t612;
    *(uint64_t*)0x7fff001fed70 = v6780;

    // 0x1814d9e35: mov ecx, r13d
    *(bytes<0>*)<sym> = t613;

    // 0x1814d9e38: and ecx, 0x3effdd
    *(bytes<0>*)<sym> = t614;

    // 0x1814d9e3e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t615;

    // 0x1814d9e41: mov edx, edi
    *(bytes<0>*)<sym> = t616;

    // 0x1814d9e43: adc edx, 0
    *(bytes<0>*)<sym> = t617;

    // 0x1814d9e49: cmp rsi, rax
    *(bytes<0>*)<sym> = t618;

    // 0x1814d9e4c: sbb edx, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x1814d9e4e: add edx, 0x1f7fee
    *(bytes<0>*)<sym> = t620;

    // 0x1814d9e88: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v6935;

    // 0x1814d9ea5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t621;
    *(uint8_t*)0x7fff001fedd6 = t622;
    *(uint8_t*)0x7fff001fedd5 = t623;
    *(uint8_t*)0x7fff001fedd4 = t624;
    *(uint8_t*)0x7fff001fedd3 = t625;
    *(uint8_t*)0x7fff001fedd2 = t626;
    *(uint8_t*)0x7fff001fedd1 = t627;
    *(uint64_t*)0x7fff001fedd0 = v6980;

    // 0x1814d9ec4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7024;

    // 0x1814d9f11: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t628;
    *(uint8_t*)0x7fff001fedc6 = t629;
    *(uint8_t*)0x7fff001fedc5 = t630;
    *(uint8_t*)0x7fff001fedc4 = t631;
    *(uint8_t*)0x7fff001fedc3 = t632;
    *(uint8_t*)0x7fff001fedc2 = t633;
    *(uint8_t*)0x7fff001fedc1 = t634;
    *(uint64_t*)0x7fff001fedc0 = v7100;

    // 0x1814d9f7f: and r9d, r13d
    *(bytes<0>*)<sym> = t635;

    // 0x1814d9fb0: cmp r11, qword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t636;

    // 0x1814d9fb7: adc ecx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t637;

    // 0x1814d9fc0: cmp r11, rax
    *(bytes<0>*)<sym> = t638;

    // 0x1814d9fc3: sbb ecx, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x1814da023: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t640;
    *(uint8_t*)0x7fff001feda6 = t641;
    *(uint8_t*)0x7fff001feda5 = t642;
    *(uint8_t*)0x7fff001feda4 = t643;
    *(uint8_t*)0x7fff001feda3 = t644;
    *(uint8_t*)0x7fff001feda2 = t645;
    *(uint8_t*)0x7fff001feda1 = t646;
    *(uint64_t*)0x7fff001feda0 = v7497;

    // 0x1814da03f: cmp rax, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v7528;

    // 0x1814da098: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x190;

    // 0x1814da133: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v7871;

    // 0x1814da1ef: mov qword ptr [rbx], r12
    *(uint64_t*)0x7fff001fee40 = v8042;

    // 0x1814da1f6: mov qword ptr [rbx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t647;
    *(uint8_t*)0x7fff001fee4e = t648;
    *(uint8_t*)0x7fff001fee4d = t649;
    *(uint8_t*)0x7fff001fee4c = t650;
    *(uint8_t*)0x7fff001fee4b = t651;
    *(uint8_t*)0x7fff001fee4a = t652;
    *(uint8_t*)0x7fff001fee49 = t653;
    *(uint64_t*)0x7fff001fee48 = v8055;

    // 0x1814da1fe: mov qword ptr [rbx + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t654;
    *(uint8_t*)0x7fff001fee7e = t655;
    *(uint8_t*)0x7fff001fee7d = t656;
    *(uint8_t*)0x7fff001fee7c = t657;
    *(uint8_t*)0x7fff001fee7b = t658;
    *(uint8_t*)0x7fff001fee7a = t659;
    *(uint8_t*)0x7fff001fee79 = t660;
    *(uint64_t*)0x7fff001fee78 = v8068;

    // 0x1814da209: mov qword ptr [rbx + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t661;
    *(uint8_t*)0x7fff001feebe = t662;
    *(uint8_t*)0x7fff001feebd = t663;
    *(uint8_t*)0x7fff001feebc = t664;
    *(uint8_t*)0x7fff001feebb = t665;
    *(uint8_t*)0x7fff001feeba = t666;
    *(uint8_t*)0x7fff001feeb9 = t667;
    *(uint64_t*)0x7fff001feeb8 = v8081;

    // 0x1814da20d: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t668;
    *(uint8_t*)0x7fff001feec6 = t669;
    *(uint8_t*)0x7fff001feec5 = t670;
    *(uint8_t*)0x7fff001feec4 = t671;
    *(uint8_t*)0x7fff001feec3 = t672;
    *(uint8_t*)0x7fff001feec2 = t673;
    *(uint8_t*)0x7fff001feec1 = t674;
    *(uint64_t*)0x7fff001feec0 = v7836;

    // 0x1814da214: mov qword ptr [rbx + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t675;
    *(uint8_t*)0x7fff001feee6 = t676;
    *(uint8_t*)0x7fff001feee5 = t677;
    *(uint8_t*)0x7fff001feee4 = t678;
    *(uint8_t*)0x7fff001feee3 = t679;
    *(uint8_t*)0x7fff001feee2 = t680;
    *(uint8_t*)0x7fff001feee1 = t681;
    *(uint64_t*)0x7fff001feee0 = v7905;

    // 0x1814da21b: mov qword ptr [rbx + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t682;
    *(uint8_t*)0x7fff001feefe = t683;
    *(uint8_t*)0x7fff001feefd = t684;
    *(uint8_t*)0x7fff001feefc = t685;
    *(uint8_t*)0x7fff001feefb = t686;
    *(uint8_t*)0x7fff001feefa = t687;
    *(uint8_t*)0x7fff001feef9 = t688;
    *(uint64_t*)0x7fff001feef8 = v7958;

    // 0x1814da222: mov qword ptr [rbx + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t689;
    *(uint8_t*)0x7fff001fef0e = t690;
    *(uint8_t*)0x7fff001fef0d = t691;
    *(uint8_t*)0x7fff001fef0c = t692;
    *(uint8_t*)0x7fff001fef0b = t693;
    *(uint8_t*)0x7fff001fef0a = t694;
    *(uint8_t*)0x7fff001fef09 = t695;
    *(uint64_t*)0x7fff001fef08 = v7982;

    // 0x1814da229: mov qword ptr [rbx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t696;
    *(uint8_t*)0x7fff001fef36 = t697;
    *(uint8_t*)0x7fff001fef35 = t698;
    *(uint8_t*)0x7fff001fef34 = t699;
    *(uint8_t*)0x7fff001fef33 = t700;
    *(uint8_t*)0x7fff001fef32 = t701;
    *(uint8_t*)0x7fff001fef31 = t702;
    *(uint64_t*)0x7fff001fef30 = v8010;

    // 0x1814da249: mov qword ptr [rbx + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v8173;

    // 0x1814da274: mov qword ptr [rbx + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t703;
    *(uint8_t*)0x7fff001fef7e = t704;
    *(uint8_t*)0x7fff001fef7d = t705;
    *(uint8_t*)0x7fff001fef7c = t706;
    *(uint8_t*)0x7fff001fef7b = t707;
    *(uint8_t*)0x7fff001fef7a = t708;
    *(uint8_t*)0x7fff001fef79 = t709;
    *(uint64_t*)0x7fff001fef78 = v8208;

    // 0x1814da2a5: mov qword ptr [rbx + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8257;

    // 0x1814da325: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8394;

    // 0x18001bc22: push r15
    *(uint8_t*)0x7fff001feff7 = t710;
    *(uint8_t*)0x7fff001feff6 = t711;
    *(uint8_t*)0x7fff001feff5 = t712;
    *(uint8_t*)0x7fff001feff4 = t713;
    *(uint8_t*)0x7fff001feff3 = t714;
    *(uint8_t*)0x7fff001feff2 = t715;
    *(uint8_t*)0x7fff001feff1 = t716;
    *(uint64_t*)0x7fff001feff0 = v8659;

    // 0x18001bc24: push r14
    *(uint8_t*)0x7fff001fefef = t717;
    *(uint8_t*)0x7fff001fefee = t718;
    *(uint8_t*)0x7fff001fefed = t719;
    *(uint8_t*)0x7fff001fefec = t720;
    *(uint8_t*)0x7fff001fefeb = t721;
    *(uint8_t*)0x7fff001fefea = t722;
    *(uint8_t*)0x7fff001fefe9 = t723;
    *(uint64_t*)0x7fff001fefe8 = v8663;

    // 0x18001bc26: push r13
    *(uint8_t*)0x7fff001fefe7 = t724;
    *(uint8_t*)0x7fff001fefe6 = t725;
    *(uint8_t*)0x7fff001fefe5 = t726;
    *(uint8_t*)0x7fff001fefe4 = t727;
    *(uint8_t*)0x7fff001fefe3 = t728;
    *(uint8_t*)0x7fff001fefe2 = t729;
    *(uint8_t*)0x7fff001fefe1 = t730;
    *(uint64_t*)0x7fff001fefe0 = v8683;

    // 0x18001bc28: push r12
    *(uint64_t*)0x7fff001fefd8 = v8673;

    // 0x18001bc2a: push rsi
    *(uint64_t*)0x7fff001fefd0 = v8679;

    // 0x18001bc2b: push rdi
    *(uint8_t*)0x7fff001fefcf = t731;
    *(uint8_t*)0x7fff001fefce = t732;
    *(uint8_t*)0x7fff001fefcd = t733;
    *(uint8_t*)0x7fff001fefcc = t734;
    *(uint8_t*)0x7fff001fefcb = t735;
    *(uint8_t*)0x7fff001fefca = t736;
    *(uint8_t*)0x7fff001fefc9 = t737;
    *(uint64_t*)0x7fff001fefc8 = v8637;

    // 0x18001bc2c: push rbx
    *(uint8_t*)0x7fff001fefc7 = t738;
    *(uint8_t*)0x7fff001fefc6 = t739;
    *(uint8_t*)0x7fff001fefc5 = t740;
    *(uint8_t*)0x7fff001fefc4 = t741;
    *(uint8_t*)0x7fff001fefc3 = t742;
    *(uint8_t*)0x7fff001fefc2 = t743;
    *(uint8_t*)0x7fff001fefc1 = t744;
    *(uint64_t*)0x7fff001fefc0 = v8671;

    // 0x18001bc59: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t745;
    *(uint8_t*)0x7fff001fee4e = t746;
    *(uint8_t*)0x7fff001fee4d = t747;
    *(uint8_t*)0x7fff001fee4c = t748;
    *(uint8_t*)0x7fff001fee4b = t749;
    *(uint8_t*)0x7fff001fee4a = t750;
    *(uint8_t*)0x7fff001fee49 = t751;
    *(uint64_t*)0x7fff001fee48 = v8864;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8809;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v8933;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t752;
    *(uint8_t*)0x7fff001fee7e = t753;
    *(uint8_t*)0x7fff001fee7d = t754;
    *(uint8_t*)0x7fff001fee7c = t755;
    *(uint8_t*)0x7fff001fee7b = t756;
    *(uint8_t*)0x7fff001fee7a = t757;
    *(uint8_t*)0x7fff001fee79 = t758;
    *(uint64_t*)0x7fff001fee78 = v8835;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v8947;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t759;
    *(uint8_t*)0x7fff001fee26 = t760;
    *(uint8_t*)0x7fff001fee25 = t761;
    *(uint8_t*)0x7fff001fee24 = t762;
    *(uint8_t*)0x7fff001fee23 = t763;
    *(uint8_t*)0x7fff001fee22 = t764;
    *(uint8_t*)0x7fff001fee21 = t765;
    *(uint64_t*)0x7fff001fee20 = v8861;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v9058;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t766;
    *(uint8_t*)0x7fff001feebe = t767;
    *(uint8_t*)0x7fff001feebd = t768;
    *(uint8_t*)0x7fff001feebc = t769;
    *(uint8_t*)0x7fff001feebb = t770;
    *(uint8_t*)0x7fff001feeba = t771;
    *(uint8_t*)0x7fff001feeb9 = t772;
    *(uint64_t*)0x7fff001feeb8 = v8828;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t773;
    *(uint8_t*)0x7fff001feec6 = t774;
    *(uint8_t*)0x7fff001feec5 = t775;
    *(uint8_t*)0x7fff001feec4 = t776;
    *(uint8_t*)0x7fff001feec3 = t777;
    *(uint8_t*)0x7fff001feec2 = t778;
    *(uint8_t*)0x7fff001feec1 = t779;
    *(uint64_t*)0x7fff001feec0 = v8653;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v8655;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t780;
    *(uint8_t*)0x7fff001feee6 = t781;
    *(uint8_t*)0x7fff001feee5 = t782;
    *(uint8_t*)0x7fff001feee4 = t783;
    *(uint8_t*)0x7fff001feee3 = t784;
    *(uint8_t*)0x7fff001feee2 = t785;
    *(uint8_t*)0x7fff001feee1 = t786;
    *(uint64_t*)0x7fff001feee0 = v8879;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t787;
    *(uint8_t*)0x7fff001feefe = t788;
    *(uint8_t*)0x7fff001feefd = t789;
    *(uint8_t*)0x7fff001feefc = t790;
    *(uint8_t*)0x7fff001feefb = t791;
    *(uint8_t*)0x7fff001feefa = t792;
    *(uint8_t*)0x7fff001feef9 = t793;
    *(uint64_t*)0x7fff001feef8 = v8876;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9074;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v9222;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t794;
    *(uint8_t*)0x7fff001fef0e = t795;
    *(uint8_t*)0x7fff001fef0d = t796;
    *(uint8_t*)0x7fff001fef0c = t797;
    *(uint8_t*)0x7fff001fef0b = t798;
    *(uint8_t*)0x7fff001fef0a = t799;
    *(uint8_t*)0x7fff001fef09 = t800;
    *(uint64_t*)0x7fff001fef08 = v8665;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t801;
    *(uint8_t*)0x7fff001fef36 = t802;
    *(uint8_t*)0x7fff001fef35 = t803;
    *(uint8_t*)0x7fff001fef34 = t804;
    *(uint8_t*)0x7fff001fef33 = t805;
    *(uint8_t*)0x7fff001fef32 = t806;
    *(uint8_t*)0x7fff001fef31 = t807;
    *(uint64_t*)0x7fff001fef30 = v9071;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8870;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint64_t*)0x7fff001fef60 = v8867;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t808;
    *(uint8_t*)0x7fff001fef7e = t809;
    *(uint8_t*)0x7fff001fef7d = t810;
    *(uint8_t*)0x7fff001fef7c = t811;
    *(uint8_t*)0x7fff001fef7b = t812;
    *(uint8_t*)0x7fff001fef7a = t813;
    *(uint8_t*)0x7fff001fef79 = t814;
    *(uint64_t*)0x7fff001fef78 = v8873;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v9235;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t815;
    *(uint8_t*)0x7fff001fefbe = t816;
    *(uint8_t*)0x7fff001fefbd = t817;
    *(uint8_t*)0x7fff001fefbc = t818;
    *(uint8_t*)0x7fff001fefbb = t819;
    *(uint8_t*)0x7fff001fefba = t820;
    *(uint8_t*)0x7fff001fefb9 = t821;
    *(uint64_t*)0x7fff001fefb8 = v8693;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8697;

    // 0x18040aae4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9501;

    // 0x181383690: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9534;

    // 0x1813836a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9555;

    // 0x180a27d4a: push rbp
    *(uint8_t*)0x7fff001fee37 = t815;
    *(uint8_t*)0x7fff001fee36 = t816;
    *(uint8_t*)0x7fff001fee35 = t817;
    *(uint8_t*)0x7fff001fee34 = t818;
    *(uint8_t*)0x7fff001fee33 = t819;
    *(uint8_t*)0x7fff001fee32 = t820;
    *(uint8_t*)0x7fff001fee31 = t821;
    *(uint64_t*)0x7fff001fee30 = v8693;

    // 0x180a27d7b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1e0317670cc11c0c;

    // 0x180a27da3: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v9674;

    // 0x180a27dd4: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9737;

    // 0x180a27ddb: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9672;

    // 0x180a27e32: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t822;
    *(uint8_t*)0x7fff001fed0e = t823;
    *(uint8_t*)0x7fff001fed0d = t824;
    *(uint8_t*)0x7fff001fed0c = t825;
    *(uint8_t*)0x7fff001fed0b = t826;
    *(uint8_t*)0x7fff001fed0a = t827;
    *(uint8_t*)0x7fff001fed09 = t828;
    *(uint64_t*)0x7fff001fed08 = v9616;

    // 0x180a27e5b: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t829;
    *(uint8_t*)0x7fff001fed1e = t830;
    *(uint8_t*)0x7fff001fed1d = t831;
    *(uint8_t*)0x7fff001fed1c = t832;
    *(uint8_t*)0x7fff001fed1b = t833;
    *(uint8_t*)0x7fff001fed1a = t834;
    *(uint8_t*)0x7fff001fed19 = t835;
    *(uint64_t*)0x7fff001fed18 = v9773;

    // 0x180a27ec1: and ecx, eax
    *(bytes<0>*)<sym> = t836;

    // 0x180a27ec6: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t837;
    *(uint8_t*)0x7fff001fec2e = t838;
    *(uint8_t*)0x7fff001fec2d = t839;
    *(uint8_t*)0x7fff001fec2c = t840;
    *(uint8_t*)0x7fff001fec2b = t841;
    *(uint8_t*)0x7fff001fec2a = t842;
    *(uint8_t*)0x7fff001fec29 = t843;
    *(uint64_t*)0x7fff001fec28 = v10023;

    // 0x180a27ed7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x37d512d178e9638;

    // 0x180a27f4f: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x94;
    *(uint8_t*)0x7fff001fec9e = 0xd0;
    *(uint8_t*)0x7fff001fec9d = 0x49;
    *(uint8_t*)0x7fff001fec9c = 0xbb;
    *(uint8_t*)0x7fff001fec9b = 0x13;
    *(uint8_t*)0x7fff001fec9a = 0x31;
    *(uint8_t*)0x7fff001fec99 = 0x11;
    *(uint64_t*)0x7fff001fec98 = v9975;

    // 0x180a27f7b: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v10153;

    // 0x180a27fd8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x62496fa6552948e5;

    // 0x180a27fec: mov qword ptr [rbp - 0x1e8], r15
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10363;

    // 0x180a27ffd: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf6d329faa0831c78;

    // 0x180a28003: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x93;
    *(uint8_t*)0x7fff001fed06 = 0xaf;
    *(uint8_t*)0x7fff001fed05 = 0x52;
    *(uint8_t*)0x7fff001fed04 = 0xb2;
    *(uint8_t*)0x7fff001fed03 = 0xdf;
    *(uint8_t*)0x7fff001fed02 = 0x70;
    *(uint8_t*)0x7fff001fed01 = 0x24;
    *(uint64_t*)0x7fff001fed00 = v10264;

    // 0x180a2808a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t844;
    *(uint8_t*)0x7fff001fed86 = t845;
    *(uint8_t*)0x7fff001fed85 = t846;
    *(uint8_t*)0x7fff001fed84 = t847;
    *(uint8_t*)0x7fff001fed83 = t848;
    *(uint8_t*)0x7fff001fed82 = t849;
    *(uint8_t*)0x7fff001fed81 = t850;
    *(uint64_t*)0x7fff001fed80 = v10412;

    // 0x180a280b9: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t851;
    *(uint8_t*)0x7fff001fed7e = t852;
    *(uint8_t*)0x7fff001fed7d = t853;
    *(uint8_t*)0x7fff001fed7c = t854;
    *(uint8_t*)0x7fff001fed7b = t855;
    *(uint8_t*)0x7fff001fed7a = t856;
    *(uint8_t*)0x7fff001fed79 = t857;
    *(uint64_t*)0x7fff001fed78 = v10508;

    // 0x180a28114: cmp r10, rcx
    *(bytes<0>*)<sym> = t858;

    // 0x180a28126: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v10718;

    // 0x180a28134: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t859;
    *(uint8_t*)0x7fff001fed26 = t860;
    *(uint8_t*)0x7fff001fed25 = t861;
    *(uint8_t*)0x7fff001fed24 = t862;
    *(uint8_t*)0x7fff001fed23 = t863;
    *(uint8_t*)0x7fff001fed22 = t864;
    *(uint8_t*)0x7fff001fed21 = t865;
    *(uint64_t*)0x7fff001fed20 = v10736;

    // 0x180a2813f: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v10754;

    // 0x180a2814c: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t866;
    *(uint8_t*)0x7fff001fed36 = t867;
    *(uint8_t*)0x7fff001fed35 = t868;
    *(uint8_t*)0x7fff001fed34 = t869;
    *(uint8_t*)0x7fff001fed33 = t870;
    *(uint8_t*)0x7fff001fed32 = t871;
    *(uint8_t*)0x7fff001fed31 = t872;
    *(uint64_t*)0x7fff001fed30 = v10769;

    // 0x180a28156: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10787;

    // 0x180a28160: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10800;

    // 0x180a28170: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t873;
    *(uint8_t*)0x7fff001fec46 = t874;
    *(uint8_t*)0x7fff001fec45 = t875;
    *(uint8_t*)0x7fff001fec44 = t876;
    *(uint8_t*)0x7fff001fec43 = t877;
    *(uint8_t*)0x7fff001fec42 = t878;
    *(uint8_t*)0x7fff001fec41 = t879;
    *(uint64_t*)0x7fff001fec40 = v10827;

    // 0x180a28198: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = t880;
    *(uint8_t*)0x7fff001feaee = t881;
    *(uint8_t*)0x7fff001feaed = t882;
    *(uint8_t*)0x7fff001feaec = t883;
    *(uint8_t*)0x7fff001feaeb = t884;
    *(uint8_t*)0x7fff001feaea = t885;
    *(uint8_t*)0x7fff001feae9 = t886;
    *(uint64_t*)0x7fff001feae8 = v10861;

    // 0x180a281a3: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0xf1;
    *(uint8_t*)0x7fff001fec36 = 0x1c;
    *(uint8_t*)0x7fff001fec35 = 0xd2;
    *(uint8_t*)0x7fff001fec34 = 0x76;
    *(uint8_t*)0x7fff001fec33 = 0x7d;
    *(uint8_t*)0x7fff001fec32 = 0xe5;
    *(uint8_t*)0x7fff001fec31 = 0xb2;
    *(uint64_t*)0x7fff001fec30 = v10876;

    // 0x180a281af: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x1;
    *(uint8_t*)0x7fff001feae3 = 0x7f;
    *(uint8_t*)0x7fff001feae2 = 0xff;
    *(uint8_t*)0x7fff001feae1 = 0xb6;
    *(uint64_t*)0x7fff001feae0 = v10889;

    // 0x180a281bb: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t887;
    *(uint8_t*)0x7fff001fed6e = t888;
    *(uint8_t*)0x7fff001fed6d = t889;
    *(uint8_t*)0x7fff001fed6c = t890;
    *(uint8_t*)0x7fff001fed6b = t891;
    *(uint8_t*)0x7fff001fed6a = t892;
    *(uint8_t*)0x7fff001fed69 = t893;
    *(uint64_t*)0x7fff001fed68 = v10902;

    // 0x180a281ca: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t894;
    *(uint8_t*)0x7fff001fedde = t895;
    *(uint8_t*)0x7fff001feddd = t896;
    *(uint8_t*)0x7fff001feddc = t897;
    *(uint8_t*)0x7fff001feddb = t898;
    *(uint8_t*)0x7fff001fedda = t899;
    *(uint8_t*)0x7fff001fedd9 = t900;
    *(uint64_t*)0x7fff001fedd8 = v10915;

    // 0x180a281d6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10928;

    // 0x180a281e2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t901;
    *(uint8_t*)0x7fff001fed76 = t902;
    *(uint8_t*)0x7fff001fed75 = t903;
    *(uint8_t*)0x7fff001fed74 = t904;
    *(uint8_t*)0x7fff001fed73 = t905;
    *(uint8_t*)0x7fff001fed72 = t906;
    *(uint8_t*)0x7fff001fed71 = t907;
    *(uint64_t*)0x7fff001fed70 = v10941;

    // 0x180a281f1: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v10954;

    // 0x180a28200: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t908;
    *(uint8_t*)0x7fff001fedbe = t909;
    *(uint8_t*)0x7fff001fedbd = t910;
    *(uint8_t*)0x7fff001fedbc = t911;
    *(uint8_t*)0x7fff001fedbb = t912;
    *(uint8_t*)0x7fff001fedba = t913;
    *(uint8_t*)0x7fff001fedb9 = t914;
    *(uint64_t*)0x7fff001fedb8 = v10967;

    // 0x180a28214: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10982;

    // 0x180a28220: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10995;

    // 0x180a28238: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v11012;

    // 0x180a28288: mov qword ptr [rbp - 0x340], r12
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x7f;
    *(uint8_t*)0x7fff001feaf4 = 0xff;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x1f;
    *(uint8_t*)0x7fff001feaf1 = 0xee;
    *(uint64_t*)0x7fff001feaf0 = v9497;

    // 0x180a282ca: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v11157;

    // 0x180a282f5: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v11209;

    // 0x180a28320: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v11261;

    // 0x180a28341: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x5b;
    *(uint8_t*)0x7fff001fecb6 = 0xdc;
    *(uint8_t*)0x7fff001fecb5 = 0x7;
    *(uint8_t*)0x7fff001fecb4 = 0x73;
    *(uint64_t*)0x7fff001fecb0 = v11291;

    // 0x180a28355: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x1f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v11322;

    // 0x180a2837a: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x8;

    // 0x180a2837d: mov dword ptr [rbp - 0x68], r11d
    *(uint32_t*)0x7fff001fedc8 = 0x400;

    // 0x180a28394: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v10980;

    // 0x180a2839f: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a283c3: mov qword ptr [rbp - 0x338], rsi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x60;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x4;
    *(uint64_t*)0x7fff001feaf8 = v11486;

    // 0x180a283d7: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x1f;
    *(uint8_t*)0x7fff001feb04 = 0xff;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x1f;
    *(uint8_t*)0x7fff001feb01 = 0xe9;
    *(uint64_t*)0x7fff001feb00 = v11514;

    // 0x180a283eb: mov dword ptr [rbp - 0x1d4], eax
    *(uint8_t*)0x7fff001fec5f = 0x61;
    *(uint8_t*)0x7fff001fec5e = 0x98;
    *(uint8_t*)0x7fff001fec5d = 0xa6;
    *(uint8_t*)0x7fff001fec5c = 0xe5;
    *(uint32_t*)0x7fff001fec5c = 0x6198a6e5;

    // 0x180a283fe: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xc;

    // 0x180a28409: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v11359;

    // 0x180a2841c: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a28424: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11436;

    // 0x180a2844c: mov qword ptr [rbp - 0x328], rsi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x60;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x4;
    *(uint64_t*)0x7fff001feb08 = v11675;

    // 0x180a28466: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v11655;

    // 0x180a28494: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x1f;
    *(uint8_t*)0x7fff001feb14 = 0xff;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x1f;
    *(uint8_t*)0x7fff001feb11 = 0xe9;
    *(uint64_t*)0x7fff001feb10 = v11790;

    // 0x180a284ca: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xffffab26;

    // 0x180a284d1: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1564c;

    // 0x180a284ec: mov qword ptr [rbp - 0x318], rdx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0xe1;
    *(uint64_t*)0x7fff001feb18 = v11919;

    // 0x180a284f5: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a284fa: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xe15f;

    // 0x180a28519: mov qword ptr [rbp - 0x310], r8
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v11984;

    // 0x180a28533: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x180a28549: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x180a28564: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x60;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x4;
    *(uint64_t*)0x7fff001feb28 = v12095;

    // 0x180a28577: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v12126;

    // 0x180a285be: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v12212;

    // 0x180a285d6: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x1f;
    *(uint8_t*)0x7fff001feb34 = 0xff;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x1f;
    *(uint8_t*)0x7fff001feb31 = 0xe9;
    *(uint64_t*)0x7fff001feb30 = v12270;

    // 0x180a28623: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v11964;

    // 0x180a2862d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0xfffed700;

    // 0x180a2865e: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v12429;

    // 0x180a28680: mov dword ptr [rbp - 0x170], edi
    *(uint32_t*)0x7fff001fecc0 = 0x9ed700;

    // 0x180a2868d: cmp dword ptr [rbp - 8], edx
    *(bytes<0>*)<sym> = 0xff700000;

    // 0x180a28694: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a286bc: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xffff0600;

    // 0x180a286df: mov qword ptr [rbp - 0x2f8], r8
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x22;
    *(uint64_t*)0x7fff001feb38 = v12656;

    // 0x180a286e6: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xb848;

    // 0x180a286f2: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xffff7c26;

    // 0x180a286fe: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0xe;
    *(uint8_t*)0x7fff001feb42 = 0xcc;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v12716;

    // 0x180a28717: cmp eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x14;

    // 0x180a28732: cmp ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2877c: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x60;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x4;
    *(uint64_t*)0x7fff001feb48 = v12842;

    // 0x180a28793: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v12864;

    // 0x180a28799: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v12873;

    // 0x180a287a1: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12881;

    // 0x180a287ca: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x1f;
    *(uint8_t*)0x7fff001feb54 = 0xff;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x1f;
    *(uint8_t*)0x7fff001feb51 = 0xe9;
    *(uint64_t*)0x7fff001feb50 = v12987;

    // 0x180a28802: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffffab26;

    // 0x180a28809: cmp edx, esi
    *(bytes<0>*)<sym> = 0x1564c;

    // 0x180a28822: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0xe7;
    *(uint64_t*)0x7fff001feb58 = v13112;

    // 0x180a2882b: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a28830: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a28856: mov qword ptr [rbp - 0x2d0], r10
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v13179;

    // 0x180a2886a: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x400;

    // 0x180a28880: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x180a2889b: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x60;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x4;
    *(uint64_t*)0x7fff001feb70 = v13288;

    // 0x180a288bd: mov dword ptr [rbp - 0x120], edx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180a288e3: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v13321;

    // 0x180a28905: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v13405;

    // 0x180a28920: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x1f;
    *(uint8_t*)0x7fff001feb7c = 0xff;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x1f;
    *(uint8_t*)0x7fff001feb79 = 0xe9;
    *(uint64_t*)0x7fff001feb78 = v13467;

    // 0x180a28972: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v13415;

    // 0x180a2897d: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2898e: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v13613;

    // 0x180a28995: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a289ce: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v13690;

    // 0x180a289df: cmp dword ptr [rbp - 0x38], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a289ef: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x180a289f5: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a289fc: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180a28a30: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x15;
    *(uint64_t*)0x7fff001fed28 = v13859;

    // 0x180a28a3d: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x15448;

    // 0x180a28a49: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xffffab26;

    // 0x180a28a57: mov qword ptr [rbp - 0x288], r12
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x38;
    *(uint8_t*)0x7fff001febaa = 0x4a;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v13926;

    // 0x180a28a71: cmp edx, 0x1c
    *(bytes<0>*)<sym> = 0x400;

    // 0x180a28a89: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x180a28aab: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x60;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x4;
    *(uint64_t*)0x7fff001feb88 = v14047;

    // 0x180a28ac1: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x1f;
    *(uint8_t*)0x7fff001feb9c = 0xff;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x1f;
    *(uint8_t*)0x7fff001feb99 = 0xe9;
    *(uint64_t*)0x7fff001feb98 = v14075;

    // 0x180a28ae6: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0xa;
    *(uint8_t*)0x7fff001feba6 = 0xbe;
    *(uint8_t*)0x7fff001feba5 = 0x74;
    *(uint8_t*)0x7fff001feba4 = 0x7a;
    *(uint8_t*)0x7fff001feba3 = 0x55;
    *(uint8_t*)0x7fff001feba2 = 0x30;
    *(uint8_t*)0x7fff001feba1 = 0x7b;
    *(uint64_t*)0x7fff001feba0 = v14101;

    // 0x180a28bcf: mov qword ptr [rbp - 0x2b0], r9
    *(uint8_t*)0x7fff001feb87 = 0x8f;
    *(uint8_t*)0x7fff001feb86 = 0x3c;
    *(uint8_t*)0x7fff001feb85 = 0x9f;
    *(uint8_t*)0x7fff001feb84 = 0xaa;
    *(uint8_t*)0x7fff001feb83 = 0x61;
    *(uint8_t*)0x7fff001feb82 = 0x3a;
    *(uint8_t*)0x7fff001feb81 = 0x39;
    *(uint64_t*)0x7fff001feb80 = v14362;

    // 0x180a28c28: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a28c69: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = t915;
    *(uint8_t*)0x7fff001feb6e = t916;
    *(uint8_t*)0x7fff001feb6d = t917;
    *(uint8_t*)0x7fff001feb6c = t918;
    *(uint8_t*)0x7fff001feb6b = t919;
    *(uint8_t*)0x7fff001feb6a = t920;
    *(uint8_t*)0x7fff001feb69 = t921;
    *(uint64_t*)0x7fff001feb68 = v14541;

    // 0x180a28c74: mov qword ptr [rbp - 0x1e0], r14
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v14523;

    // 0x180a28ce5: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = 0xb3;
    *(uint8_t*)0x7fff001febb6 = 0x1;
    *(uint8_t*)0x7fff001febb5 = 0x9;
    *(uint8_t*)0x7fff001febb4 = 0xee;
    *(uint8_t*)0x7fff001febb3 = 0x8a;
    *(uint8_t*)0x7fff001febb2 = 0xe0;
    *(uint8_t*)0x7fff001febb1 = 0x75;
    *(uint64_t*)0x7fff001febb0 = v14679;

    // 0x180a28d54: mov qword ptr [rbp - 0x2a0], r10
    *(uint8_t*)0x7fff001feb97 = t922;
    *(uint8_t*)0x7fff001feb96 = t923;
    *(uint8_t*)0x7fff001feb95 = t924;
    *(uint8_t*)0x7fff001feb94 = t925;
    *(uint8_t*)0x7fff001feb93 = t926;
    *(uint8_t*)0x7fff001feb92 = t927;
    *(uint8_t*)0x7fff001feb91 = t928;
    *(uint64_t*)0x7fff001feb90 = v14794;

    // 0x180a28dc0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t929;
    *(uint8_t*)0x7fff001fed0e = t930;
    *(uint8_t*)0x7fff001fed0d = t931;
    *(uint8_t*)0x7fff001fed0c = t932;
    *(uint8_t*)0x7fff001fed0b = t933;
    *(uint8_t*)0x7fff001fed0a = t934;
    *(uint8_t*)0x7fff001fed09 = t935;
    *(uint64_t*)0x7fff001fed08 = v14916;

    // 0x180a28e37: mov qword ptr [rbp - 0x278], r10
    *(uint8_t*)0x7fff001febbf = t936;
    *(uint8_t*)0x7fff001febbe = t937;
    *(uint8_t*)0x7fff001febbd = t938;
    *(uint8_t*)0x7fff001febbc = t939;
    *(uint8_t*)0x7fff001febbb = t940;
    *(uint8_t*)0x7fff001febba = t941;
    *(uint8_t*)0x7fff001febb9 = t942;
    *(uint64_t*)0x7fff001febb8 = v15051;

    // 0x180a28e81: mov qword ptr [rbp - 0x148], r13
    *(uint64_t*)0x7fff001fece8 = v15132;

    // 0x180a28f48: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t943;
    *(uint8_t*)0x7fff001febc6 = t944;
    *(uint8_t*)0x7fff001febc5 = t945;
    *(uint8_t*)0x7fff001febc4 = t946;
    *(uint8_t*)0x7fff001febc3 = t947;
    *(uint8_t*)0x7fff001febc2 = t948;
    *(uint8_t*)0x7fff001febc1 = t949;
    *(uint64_t*)0x7fff001febc0 = v15350;

    // 0x180a28f60: mov edi, eax
    *(bytes<0>*)<sym> = t950;

    // 0x180a28f67: and edi, ebx
    *(bytes<0>*)<sym> = t951;

    // 0x180a28f69: shl edi, 3
    *(bytes<0>*)<sym> = t952;

    // 0x180a28f6c: mov ecx, eax
    *(bytes<0>*)<sym> = t950;

    // 0x180a28f6e: and ecx, 0x1ff000
    *(bytes<0>*)<sym> = t953;

    // 0x180a28f74: lea ecx, [rdi + rcx*8]
    *(bytes<0>*)<sym> = t954;

    // 0x180a28f7e: mov edx, esi
    *(bytes<0>*)<sym> = t955;

    // 0x180a28f80: and edx, ebx
    *(bytes<0>*)<sym> = t956;

    // 0x180a28f88: shl edx, 3
    *(bytes<0>*)<sym> = t957;

    // 0x180a28f8b: mov r8d, esi
    *(bytes<0>*)<sym> = t955;

    // 0x180a28f8e: and r8d, 0xfffff000
    *(bytes<0>*)<sym> = t958;

    // 0x180a28f95: lea ebx, [rdx + r8*8]
    *(bytes<0>*)<sym> = t959;

    // 0x180a28f99: mov r8d, eax
    *(bytes<0>*)<sym> = t950;

    // 0x180a28f9c: shr r8d, 0x15
    *(bytes<0>*)<sym> = t960;

    // 0x180a28fa0: and r8d, 7
    *(bytes<0>*)<sym> = t961;

    // 0x180a28fa4: or r8d, ebx
    *(bytes<0>*)<sym> = t962;

    // 0x180a28fa7: and ebx, 0xfffff8
    *(bytes<0>*)<sym> = t963;

    // 0x180a28fad: cmp ecx, edi
    *(bytes<0>*)<sym> = t964;

    // 0x180a28faf: adc r8d, 0
    *(bytes<0>*)<sym> = t965;

    // 0x180a28fc4: mov r9d, r8d
    *(bytes<0>*)<sym> = t966;

    // 0x180a28fc7: and r9d, r10d
    *(bytes<0>*)<sym> = t967;

    // 0x180a28fca: shr esi, 0x15
    *(bytes<0>*)<sym> = t968;

    // 0x180a28fcd: and esi, 7
    *(bytes<0>*)<sym> = t969;

    // 0x180a28fd0: lea esi, [rsi + r9*8]
    *(bytes<0>*)<sym> = t970;

    // 0x180a28fd4: and r8d, 0xf000
    *(bytes<0>*)<sym> = t971;

    // 0x180a28fdb: lea esi, [rsi + r8*8]
    *(bytes<0>*)<sym> = t972;

    // 0x180a28fe5: and edi, r8d
    *(bytes<0>*)<sym> = t973;

    // 0x180a28fe8: cmp ebx, edx
    *(bytes<0>*)<sym> = t974;

    // 0x180a28fea: adc esi, 0
    *(bytes<0>*)<sym> = t975;

    // 0x180a28fef: cmp ebx, edi
    *(bytes<0>*)<sym> = t976;

    // 0x180a29009: cmp edi, ebx
    *(bytes<0>*)<sym> = t977;

    // 0x180a2900b: adc edx, esi
    *(bytes<0>*)<sym> = t978;

    // 0x180a29063: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = t979;
    *(uint8_t*)0x7fff001febce = t980;
    *(uint8_t*)0x7fff001febcd = t981;
    *(uint8_t*)0x7fff001febcc = t982;
    *(uint8_t*)0x7fff001febcb = t983;
    *(uint8_t*)0x7fff001febca = t984;
    *(uint8_t*)0x7fff001febc9 = t985;
    *(uint64_t*)0x7fff001febc8 = v15740;

    // 0x180a290be: mov qword ptr [rbp - 0x260], r11
    *(uint8_t*)0x7fff001febd7 = t986;
    *(uint8_t*)0x7fff001febd6 = t987;
    *(uint8_t*)0x7fff001febd5 = t988;
    *(uint8_t*)0x7fff001febd4 = t989;
    *(uint8_t*)0x7fff001febd3 = t990;
    *(uint8_t*)0x7fff001febd2 = t991;
    *(uint8_t*)0x7fff001febd1 = t992;
    *(uint64_t*)0x7fff001febd0 = v15835;

    // 0x180a290f7: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = t993;
    *(uint8_t*)0x7fff001febde = t994;
    *(uint8_t*)0x7fff001febdd = t995;
    *(uint8_t*)0x7fff001febdc = t996;
    *(uint8_t*)0x7fff001febdb = t997;
    *(uint8_t*)0x7fff001febda = t998;
    *(uint8_t*)0x7fff001febd9 = t999;
    *(uint64_t*)0x7fff001febd8 = v15891;

    // 0x180a2915a: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = t1000;
    *(uint8_t*)0x7fff001febe6 = t1001;
    *(uint8_t*)0x7fff001febe5 = t1002;
    *(uint8_t*)0x7fff001febe4 = t1003;
    *(uint8_t*)0x7fff001febe3 = t1004;
    *(uint8_t*)0x7fff001febe2 = t1005;
    *(uint8_t*)0x7fff001febe1 = t1006;
    *(uint64_t*)0x7fff001febe0 = v16007;

    // 0x180a2918b: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v16048;

    // 0x180a29196: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16080;

    // 0x180a291c9: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v16178;

    // 0x180a291f4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16247;

    // 0x180a291fc: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v16260;

    // 0x180a29232: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16354;

    // 0x180a2923f: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180a292a8: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v16565;

    // 0x180a292b7: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v16597;

    // 0x180a292c6: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v16629;

    // 0x180a292d1: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v16659;

    // 0x180a292e2: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v16689;

    // 0x180a292eb: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x9e;
    *(uint8_t*)0x7fff001fec91 = 0xd7;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x9ed700;

    // 0x180a292f4: mov dword ptr [rbp - 0xc8], r10d
    *(uint32_t*)0x7fff001fed68 = 0x9ed700;

    // 0x180a292fe: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x9e;
    *(uint8_t*)0x7fff001fec11 = 0xd7;
    *(uint64_t*)0x7fff001fec10 = v16737;

    // 0x180a29308: mov dword ptr [rbp - 0x1a4], r8d
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x9e;
    *(uint8_t*)0x7fff001fec8d = 0xd7;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x9ed700;

    // 0x180a29312: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x11;
    *(uint8_t*)0x7fff001fec89 = 0x43;
    *(uint8_t*)0x7fff001fec88 = 0x87;
    *(uint32_t*)0x7fff001fec88 = 0x114387;

    // 0x180a2931b: mov qword ptr [rbp - 0x228], r9
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x1;
    *(uint8_t*)0x7fff001fec0a = 0xec;
    *(uint8_t*)0x7fff001fec09 = 0xbb;
    *(uint64_t*)0x7fff001fec08 = v16783;

    // 0x180a29329: mov qword ptr [rbp - 0x248], r13
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v16803;

    // 0x180a29345: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v16834;

    // 0x180a29357: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v16856;

    // 0x180a2936c: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v16878;

    // 0x180a2937e: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v16905;

    // 0x180a29387: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x3454da;

    // 0x180a2938e: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v16940;

    // 0x180a2939b: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a293a9: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xfe68a9b4;

    // 0x180a293b7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v16823;

    // 0x180a293c5: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17022;

    // 0x180a293cf: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17035;

    // 0x180a293d9: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v16896;

    // 0x180a293f0: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v17093;

    // 0x180a29401: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x3454da;

    // 0x180a2940a: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x180a29412: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29418: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17157;

    // 0x180a29429: mov dword ptr [rbp - 0x1c4], esi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x58;
    *(uint32_t*)0x7fff001fec6c = 0x58;

    // 0x180a29434: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v17209;

    // 0x180a29441: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v17230;

    // 0x180a29450: mov dword ptr [rbp - 0x1d0], esi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x180a29459: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0xb1;

    // 0x180a29479: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xfe3454da;

    // 0x180a29485: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0xfe68a9b4;

    // 0x180a2948c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v17357;

    // 0x180a294a1: mov dword ptr [rbp - 0x110], r14d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180a294b1: mov qword ptr [rbp - 0x238], r13
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v17409;

    // 0x180a294cc: mov dword ptr [rbp - 0x1cc], esi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x2c;
    *(uint32_t*)0x7fff001fec64 = 0x2c;

    // 0x180a294d7: mov dword ptr [rbp - 0x1c8], esi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x2c;
    *(uint32_t*)0x7fff001fec68 = 0x2c;

    // 0x180a294ed: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x3454da;

    // 0x180a294f9: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29500: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v17526;

    // 0x180a29519: mov dword ptr [rbp - 0x1b0], r15d
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x180a29547: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v17442;

    // 0x180a2954f: mov dword ptr [rbp - 0x78], r14d
    *(uint32_t*)0x7fff001fedb8 = 0x59;

    // 0x180a2955d: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v17652;

    // 0x180a2956a: mov dword ptr [rbp - 0x1c0], r15d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x59;
    *(uint32_t*)0x7fff001fec70 = 0x59;

    // 0x180a29574: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x180a29580: cmp r10d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0xff612900;

    // 0x180a2958a: mov dword ptr [rbp - 0x19c], ecx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x180a29592: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0xfe68a9b4;

    // 0x180a29598: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v17741;

    // 0x180a295f6: mov dword ptr [rbp - 0xc0], r8d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180a29607: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17891;

    // 0x180a29614: mov dword ptr [rbp - 0x1b8], edi
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x2c;
    *(uint32_t*)0x7fff001fec78 = 0x2c;

    // 0x180a2961d: mov dword ptr [rbp - 0x1bc], ecx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x2c;
    *(uint32_t*)0x7fff001fec74 = 0x2c;

    // 0x180a2962d: cmp r15d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29665: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x59;

    // 0x180a2966e: mov dword ptr [rbp - 0x150], r9d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x59;

    // 0x180a2967c: mov dword ptr [rbp - 0x1ac], ecx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x180a29694: mov dword ptr [rbp - 0x1b4], edi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x59;
    *(uint32_t*)0x7fff001fec7c = 0x59;

    // 0x180a2969d: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18084;

    // 0x180a296ad: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180a296f5: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29740: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29757: cmp edx, esi
    *(bytes<0>*)<sym> = 0xff726c87;

    // 0x180a29763: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfe248800;

    // 0x180a297a3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc3 = 0x33;
    *(uint8_t*)0x7fff001fedc2 = 0xab;
    *(uint8_t*)0x7fff001fedc1 = 0xb;
    *(uint64_t*)0x7fff001fedc0 = v18504;

    // 0x180a297b5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xf6;
    *(uint8_t*)0x7fff001fed6e = 0x9;
    *(uint8_t*)0x7fff001fed6d = 0x5f;
    *(uint8_t*)0x7fff001fed6c = 0x88;
    *(uint8_t*)0x7fff001fed6b = 0xcc;
    *(uint8_t*)0x7fff001fed6a = 0x54;
    *(uint8_t*)0x7fff001fed69 = 0xf4;
    *(uint64_t*)0x7fff001fed68 = v18521;

    // 0x180a297f0: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v18549;

    // 0x180a298a6: mov dword ptr [rbp - 0xe8], edi
    *(uint32_t*)0x7fff001fed48 = 0x1726c87;

    // 0x180a298bc: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a298c2: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29938: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2993f: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x900000;

    // 0x180a299e7: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v19321;

    // 0x180a299f0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19339;

    // 0x180a29a01: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19366;

    // 0x180a29a10: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v19393;

    // 0x180a29a1f: cmp dword ptr [rbp - 0x50], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29a27: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x8d9379;

    // 0x180a29a2d: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x180a29a33: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29a4c: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v19314;

    // 0x180a29a53: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29a5c: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180a29a64: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x1db7800;

    // 0x180a29a82: mov qword ptr [rsi + rdi], rdx
    *(uint64_t*)0x7fff001fed50 = v19550;

    // 0x180a29a8d: mov dword ptr [rbp - 0xa8], ebx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180a29a9e: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v19583;

    // 0x180a29ab3: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v19608;

    // 0x180a29aea: mov dword ptr [rbp - 0xa4], esi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x45;
    *(uint32_t*)0x7fff001fed8c = 0x45;

    // 0x180a29af2: mov dword ptr [rbp - 0x58], edi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180a29afa: mov dword ptr [rbp - 0x178], esi
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x45;

    // 0x180a29b03: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v19469;

    // 0x180a29b1d: mov dword ptr [rbp - 0x180], esi
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x11;

    // 0x180a29b2c: cmp r11d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29b5d: mov dword ptr [rbp - 0xf0], r13d
    *(uint32_t*)0x7fff001fed40 = 0x89;

    // 0x180a29b79: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19930;

    // 0x180a29b89: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x11;
    *(uint32_t*)0x7fff001fedec = 0x11;

    // 0x180a29b93: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v19992;

    // 0x180a29bab: cmp dword ptr [rbp - 0xa0], ebx
    *(bytes<0>*)<sym> = 0xffffffd3;

    // 0x180a29be0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v20073;

    // 0x180a29bf8: cmp dword ptr [rbp - 0x248], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29c1e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v20144;

    // 0x180a29c27: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xffffffa7;

    // 0x180a29c5a: mov dword ptr [rbp - 0x98], edi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180a29c86: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffffffd3;

    // 0x180a29ca1: mov dword ptr [rbp - 0x40], r10d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180a29ca7: cmp dword ptr [rbp - 0x1d0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29cb4: cmp ebx, dword ptr [rbp - 0x1cc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29d00: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xffffffd4;

    // 0x180a29d1b: mov dword ptr [rbp - 0x20], r11d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180a29d21: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffffffa7;

    // 0x180a29d3f: cmp dword ptr [rbp - 0x78], 0
    *(bytes<0>*)<sym> = 0x59;

    // 0x180a29d61: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0xffffffd3;

    // 0x180a29d97: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29db5: cmp dword ptr [rbp - 0xc0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29dd0: cmp dword ptr [rbp - 0xb8], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29de8: mov dword ptr [r10 + rsi], edx
    *(uint32_t*)0x7fff001fed50 = 0x6b0a1503;

    // 0x180a29dfc: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29e19: cmp edx, r15d
    *(bytes<0>*)<sym> = 0xffffffa7;

    // 0x180a29e22: cmp dword ptr [rbp - 0xd8], 0
    *(bytes<0>*)<sym> = 0x59;

    // 0x180a29e36: cmp dword ptr [rbp - 0xf8], r9d
    *(bytes<0>*)<sym> = 0xffffffba;

    // 0x180a29e4f: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x46;

    // 0x180a29e9b: cmp dword ptr [rbp - 0x178], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29ea7: test dword ptr [rbp - 0x58], 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29ec9: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29ee4: mov qword ptr [r14 + rdx], r13
    *(uint64_t*)0x7fff001fed50 = v20964;

    // 0x180a29f07: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xffffff77;

    // 0x180a29f11: cmp dword ptr [rbp - 0xf0], 0
    *(bytes<0>*)<sym> = 0x89;

    // 0x180a29f26: cmp dword ptr [rbp - 0x44], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a29f37: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee47 = t1007;
    *(uint8_t*)0x7fff001fee46 = t1008;
    *(uint8_t*)0x7fff001fee45 = t1009;
    *(uint8_t*)0x7fff001fee44 = t1010;
    *(uint8_t*)0x7fff001fee43 = t1011;
    *(uint8_t*)0x7fff001fee42 = t1012;
    *(uint8_t*)0x7fff001fee41 = t1013;
    *(uint64_t*)0x7fff001fee40 = v21077;

    // 0x180a29f41: mov qword ptr [rsi + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t1014;
    *(uint8_t*)0x7fff001fee7e = t1015;
    *(uint8_t*)0x7fff001fee7d = t1016;
    *(uint8_t*)0x7fff001fee7c = t1017;
    *(uint8_t*)0x7fff001fee7b = t1018;
    *(uint8_t*)0x7fff001fee7a = t1019;
    *(uint8_t*)0x7fff001fee79 = t1020;
    *(uint64_t*)0x7fff001fee78 = v21090;

    // 0x180a29f4c: mov qword ptr [rsi + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t1021;
    *(uint8_t*)0x7fff001feebe = t1022;
    *(uint8_t*)0x7fff001feebd = t1023;
    *(uint8_t*)0x7fff001feebc = t1024;
    *(uint8_t*)0x7fff001feebb = t1025;
    *(uint8_t*)0x7fff001feeba = t1026;
    *(uint8_t*)0x7fff001feeb9 = t1027;
    *(uint64_t*)0x7fff001feeb8 = v21103;

    // 0x180a29f57: mov qword ptr [rsi + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t1028;
    *(uint8_t*)0x7fff001feec6 = t1029;
    *(uint8_t*)0x7fff001feec5 = t1030;
    *(uint8_t*)0x7fff001feec4 = t1031;
    *(uint8_t*)0x7fff001feec3 = t1032;
    *(uint8_t*)0x7fff001feec2 = t1033;
    *(uint8_t*)0x7fff001feec1 = t1034;
    *(uint64_t*)0x7fff001feec0 = v21116;

    // 0x180a29f65: mov qword ptr [rsi + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t1035;
    *(uint8_t*)0x7fff001feece = t1036;
    *(uint8_t*)0x7fff001feecd = t1037;
    *(uint8_t*)0x7fff001feecc = t1038;
    *(uint8_t*)0x7fff001feecb = t1039;
    *(uint8_t*)0x7fff001feeca = t1040;
    *(uint8_t*)0x7fff001feec9 = t1041;
    *(uint64_t*)0x7fff001feec8 = v21129;

    // 0x180a29f73: mov qword ptr [rsi + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t1042;
    *(uint8_t*)0x7fff001fef0e = t1043;
    *(uint8_t*)0x7fff001fef0d = t1044;
    *(uint8_t*)0x7fff001fef0c = t1045;
    *(uint8_t*)0x7fff001fef0b = t1046;
    *(uint8_t*)0x7fff001fef0a = t1047;
    *(uint8_t*)0x7fff001fef09 = t1048;
    *(uint64_t*)0x7fff001fef08 = v21142;

    // 0x180a29f81: mov qword ptr [rsi + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t1049;
    *(uint8_t*)0x7fff001fef36 = t1050;
    *(uint8_t*)0x7fff001fef35 = t1051;
    *(uint8_t*)0x7fff001fef34 = t1052;
    *(uint8_t*)0x7fff001fef33 = t1053;
    *(uint8_t*)0x7fff001fef32 = t1054;
    *(uint8_t*)0x7fff001fef31 = t1055;
    *(uint64_t*)0x7fff001fef30 = v21155;

    // 0x180a29f8f: mov qword ptr [rsi + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t1056;
    *(uint8_t*)0x7fff001fef66 = t1057;
    *(uint8_t*)0x7fff001fef65 = t1058;
    *(uint8_t*)0x7fff001fef64 = t1059;
    *(uint8_t*)0x7fff001fef63 = t1060;
    *(uint8_t*)0x7fff001fef62 = t1061;
    *(uint8_t*)0x7fff001fef61 = t1062;
    *(uint64_t*)0x7fff001fef60 = v21168;

    // 0x180a29f9d: cmp dword ptr [rbp - 8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2a042: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1063;
    *(uint8_t*)0x7fff001fefb6 = t1064;
    *(uint8_t*)0x7fff001fefb5 = t1065;
    *(uint8_t*)0x7fff001fefb4 = t1066;
    *(uint8_t*)0x7fff001fefb3 = t1067;
    *(uint8_t*)0x7fff001fefb2 = t1068;
    *(uint8_t*)0x7fff001fefb1 = t1069;
    *(uint64_t*)0x7fff001fefb0 = v21427;

    // 0x180a2a115: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1070;
    *(uint8_t*)0x7fff001fefde = t1071;
    *(uint8_t*)0x7fff001fefdd = t1072;
    *(uint8_t*)0x7fff001fefdc = t1073;
    *(uint8_t*)0x7fff001fefdb = t1074;
    *(uint8_t*)0x7fff001fefda = t1075;
    *(uint8_t*)0x7fff001fefd9 = t1076;
    *(uint64_t*)0x7fff001fefd8 = v21633;

    // 0x180a2a191: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1077;
    *(uint8_t*)0x7fff001fefe6 = t1078;
    *(uint8_t*)0x7fff001fefe5 = t1079;
    *(uint8_t*)0x7fff001fefe4 = t1080;
    *(uint8_t*)0x7fff001fefe3 = t1081;
    *(uint8_t*)0x7fff001fefe2 = t1082;
    *(uint8_t*)0x7fff001fefe1 = t1083;
    *(uint64_t*)0x7fff001fefe0 = v21756;

    // 0x1803d98b9: call 0x18001bc22
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1803d98be;

    // 0x18001bc22: push r15
    *(uint8_t*)0x7fff001feff7 = t1084;
    *(uint8_t*)0x7fff001feff6 = t1085;
    *(uint8_t*)0x7fff001feff5 = t1086;
    *(uint8_t*)0x7fff001feff4 = t1087;
    *(uint8_t*)0x7fff001feff3 = t1088;
    *(uint8_t*)0x7fff001feff2 = t1089;
    *(uint8_t*)0x7fff001feff1 = t1090;
    *(uint64_t*)0x7fff001feff0 = v22019;

    // 0x18001bc24: push r14
    *(uint8_t*)0x7fff001fefef = t1091;
    *(uint8_t*)0x7fff001fefee = t1092;
    *(uint8_t*)0x7fff001fefed = t1093;
    *(uint8_t*)0x7fff001fefec = t1094;
    *(uint8_t*)0x7fff001fefeb = t1095;
    *(uint8_t*)0x7fff001fefea = t1096;
    *(uint8_t*)0x7fff001fefe9 = t1097;
    *(uint64_t*)0x7fff001fefe8 = v22023;

    // 0x18001bc26: push r13
    *(uint8_t*)0x7fff001fefe7 = t1098;
    *(uint8_t*)0x7fff001fefe6 = t1099;
    *(uint8_t*)0x7fff001fefe5 = t1100;
    *(uint8_t*)0x7fff001fefe4 = t1101;
    *(uint8_t*)0x7fff001fefe3 = t1102;
    *(uint8_t*)0x7fff001fefe2 = t1103;
    *(uint8_t*)0x7fff001fefe1 = t1104;
    *(uint64_t*)0x7fff001fefe0 = v22043;

    // 0x18001bc28: push r12
    *(uint64_t*)0x7fff001fefd8 = v22033;

    // 0x18001bc2a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1105;
    *(uint8_t*)0x7fff001fefd6 = t1106;
    *(uint8_t*)0x7fff001fefd5 = t1107;
    *(uint8_t*)0x7fff001fefd4 = t1108;
    *(uint8_t*)0x7fff001fefd3 = t1109;
    *(uint8_t*)0x7fff001fefd2 = t1110;
    *(uint8_t*)0x7fff001fefd1 = t1111;
    *(uint64_t*)0x7fff001fefd0 = v22039;

    // 0x18001bc2b: push rdi
    *(uint8_t*)0x7fff001fefcf = t1112;
    *(uint8_t*)0x7fff001fefce = t1113;
    *(uint8_t*)0x7fff001fefcd = t1114;
    *(uint8_t*)0x7fff001fefcc = t1115;
    *(uint8_t*)0x7fff001fefcb = t1116;
    *(uint8_t*)0x7fff001fefca = t1117;
    *(uint8_t*)0x7fff001fefc9 = t1118;
    *(uint64_t*)0x7fff001fefc8 = v21997;

    // 0x18001bc2c: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1119;
    *(uint8_t*)0x7fff001fefc6 = t1120;
    *(uint8_t*)0x7fff001fefc5 = t1121;
    *(uint8_t*)0x7fff001fefc4 = t1122;
    *(uint8_t*)0x7fff001fefc3 = t1123;
    *(uint8_t*)0x7fff001fefc2 = t1124;
    *(uint8_t*)0x7fff001fefc1 = t1125;
    *(uint64_t*)0x7fff001fefc0 = v22031;

    // 0x18001bc59: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1803d98c6: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x1803d98cb;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1126;
    *(uint8_t*)0x7fff001fee4e = t1127;
    *(uint8_t*)0x7fff001fee4d = t1128;
    *(uint8_t*)0x7fff001fee4c = t1129;
    *(uint8_t*)0x7fff001fee4b = t1130;
    *(uint8_t*)0x7fff001fee4a = t1131;
    *(uint8_t*)0x7fff001fee49 = t1132;
    *(uint64_t*)0x7fff001fee48 = v22224;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v22169;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v22293;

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
    *(uint8_t*)0x7fff001fee7f = t1133;
    *(uint8_t*)0x7fff001fee7e = t1134;
    *(uint8_t*)0x7fff001fee7d = t1135;
    *(uint8_t*)0x7fff001fee7c = t1136;
    *(uint8_t*)0x7fff001fee7b = t1137;
    *(uint8_t*)0x7fff001fee7a = t1138;
    *(uint8_t*)0x7fff001fee79 = t1139;
    *(uint64_t*)0x7fff001fee78 = v22195;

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
    *(uint8_t*)0x7fff001fee2f = 0x94;
    *(uint8_t*)0x7fff001fee2e = 0xd0;
    *(uint8_t*)0x7fff001fee2d = 0x49;
    *(uint8_t*)0x7fff001fee2c = 0xbb;
    *(uint64_t*)0x7fff001fee28 = v22307;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1140;
    *(uint8_t*)0x7fff001fee26 = t1141;
    *(uint8_t*)0x7fff001fee25 = t1142;
    *(uint8_t*)0x7fff001fee24 = t1143;
    *(uint8_t*)0x7fff001fee23 = t1144;
    *(uint8_t*)0x7fff001fee22 = t1145;
    *(uint8_t*)0x7fff001fee21 = t1146;
    *(uint64_t*)0x7fff001fee20 = v22221;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v22418;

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
    *(uint8_t*)0x7fff001feebf = t1147;
    *(uint8_t*)0x7fff001feebe = t1148;
    *(uint8_t*)0x7fff001feebd = t1149;
    *(uint8_t*)0x7fff001feebc = t1150;
    *(uint8_t*)0x7fff001feebb = t1151;
    *(uint8_t*)0x7fff001feeba = t1152;
    *(uint8_t*)0x7fff001feeb9 = t1153;
    *(uint64_t*)0x7fff001feeb8 = v22188;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t1154;
    *(uint8_t*)0x7fff001feec6 = t1155;
    *(uint8_t*)0x7fff001feec5 = t1156;
    *(uint8_t*)0x7fff001feec4 = t1157;
    *(uint8_t*)0x7fff001feec3 = t1158;
    *(uint8_t*)0x7fff001feec2 = t1159;
    *(uint8_t*)0x7fff001feec1 = t1160;
    *(uint64_t*)0x7fff001feec0 = v22013;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t1161;
    *(uint8_t*)0x7fff001feece = t1162;
    *(uint8_t*)0x7fff001feecd = t1163;
    *(uint8_t*)0x7fff001feecc = t1164;
    *(uint8_t*)0x7fff001feecb = t1165;
    *(uint8_t*)0x7fff001feeca = t1166;
    *(uint8_t*)0x7fff001feec9 = t1167;
    *(uint64_t*)0x7fff001feec8 = v22015;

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
    *(uint8_t*)0x7fff001feee7 = t1168;
    *(uint8_t*)0x7fff001feee6 = t1169;
    *(uint8_t*)0x7fff001feee5 = t1170;
    *(uint8_t*)0x7fff001feee4 = t1171;
    *(uint8_t*)0x7fff001feee3 = t1172;
    *(uint8_t*)0x7fff001feee2 = t1173;
    *(uint8_t*)0x7fff001feee1 = t1174;
    *(uint64_t*)0x7fff001feee0 = v22239;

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
    *(uint8_t*)0x7fff001feeff = t1175;
    *(uint8_t*)0x7fff001feefe = t1176;
    *(uint8_t*)0x7fff001feefd = t1177;
    *(uint8_t*)0x7fff001feefc = t1178;
    *(uint8_t*)0x7fff001feefb = t1179;
    *(uint8_t*)0x7fff001feefa = t1180;
    *(uint8_t*)0x7fff001feef9 = t1181;
    *(uint64_t*)0x7fff001feef8 = v22236;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v22434;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v22582;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1182;
    *(uint8_t*)0x7fff001fef0e = t1183;
    *(uint8_t*)0x7fff001fef0d = t1184;
    *(uint8_t*)0x7fff001fef0c = t1185;
    *(uint8_t*)0x7fff001fef0b = t1186;
    *(uint8_t*)0x7fff001fef0a = t1187;
    *(uint8_t*)0x7fff001fef09 = t1188;
    *(uint64_t*)0x7fff001fef08 = v22025;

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
    *(uint8_t*)0x7fff001fef37 = t1189;
    *(uint8_t*)0x7fff001fef36 = t1190;
    *(uint8_t*)0x7fff001fef35 = t1191;
    *(uint8_t*)0x7fff001fef34 = t1192;
    *(uint8_t*)0x7fff001fef33 = t1193;
    *(uint8_t*)0x7fff001fef32 = t1194;
    *(uint8_t*)0x7fff001fef31 = t1195;
    *(uint64_t*)0x7fff001fef30 = v22431;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v22230;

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
    *(uint8_t*)0x7fff001fef67 = t1196;
    *(uint8_t*)0x7fff001fef66 = t1197;
    *(uint8_t*)0x7fff001fef65 = t1198;
    *(uint8_t*)0x7fff001fef64 = t1199;
    *(uint8_t*)0x7fff001fef63 = t1200;
    *(uint8_t*)0x7fff001fef62 = t1201;
    *(uint8_t*)0x7fff001fef61 = t1202;
    *(uint64_t*)0x7fff001fef60 = v22227;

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
    *(uint8_t*)0x7fff001fef7f = t1203;
    *(uint8_t*)0x7fff001fef7e = t1204;
    *(uint8_t*)0x7fff001fef7d = t1205;
    *(uint8_t*)0x7fff001fef7c = t1206;
    *(uint8_t*)0x7fff001fef7b = t1207;
    *(uint8_t*)0x7fff001fef7a = t1208;
    *(uint8_t*)0x7fff001fef79 = t1209;
    *(uint64_t*)0x7fff001fef78 = v22233;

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
    *(uint8_t*)0x7fff001fefb7 = 0x94;
    *(uint8_t*)0x7fff001fefb6 = 0xd0;
    *(uint8_t*)0x7fff001fefb5 = 0x49;
    *(uint8_t*)0x7fff001fefb4 = 0xbb;
    *(uint8_t*)0x7fff001fefb3 = 0x13;
    *(uint8_t*)0x7fff001fefb2 = 0x31;
    *(uint8_t*)0x7fff001fefb1 = 0x11;
    *(uint64_t*)0x7fff001fefb0 = v22595;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1210;
    *(uint8_t*)0x7fff001fefbe = t1211;
    *(uint8_t*)0x7fff001fefbd = t1212;
    *(uint8_t*)0x7fff001fefbc = t1213;
    *(uint8_t*)0x7fff001fefbb = t1214;
    *(uint8_t*)0x7fff001fefba = t1215;
    *(uint8_t*)0x7fff001fefb9 = t1216;
    *(uint64_t*)0x7fff001fefb8 = v22053;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v22057;

    // 0x1803d98d5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v22861;

    // 0x180bd3587: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb7;
    *(uint8_t*)0x7fff001fee46 = 0x32;
    *(uint8_t*)0x7fff001fee45 = 0x72;
    *(uint8_t*)0x7fff001fee44 = 0xd8;
    *(uint8_t*)0x7fff001fee43 = 0x81;
    *(uint8_t*)0x7fff001fee42 = 0x21;
    *(uint8_t*)0x7fff001fee41 = 0x1b;
    *(uint64_t*)0x7fff001fee40 = v22894;

    // 0x180bd3598: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9d;
    *(uint8_t*)0x7fff001fefde = 0x57;
    *(uint8_t*)0x7fff001fefdd = 0x90;
    *(uint8_t*)0x7fff001fefdc = 0xed;
    *(uint8_t*)0x7fff001fefdb = 0x54;
    *(uint8_t*)0x7fff001fefda = 0xf6;
    *(uint8_t*)0x7fff001fefd9 = 0xb0;
    *(uint64_t*)0x7fff001fefd8 = v22915;

    // 0x180ee1252: push rbp
    *(uint8_t*)0x7fff001fee37 = t1210;
    *(uint8_t*)0x7fff001fee36 = t1211;
    *(uint8_t*)0x7fff001fee35 = t1212;
    *(uint8_t*)0x7fff001fee34 = t1213;
    *(uint8_t*)0x7fff001fee33 = t1214;
    *(uint8_t*)0x7fff001fee32 = t1215;
    *(uint8_t*)0x7fff001fee31 = t1216;
    *(uint64_t*)0x7fff001fee30 = v22053;

    // 0x180ee1265: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t1217;
    *(uint8_t*)0x7fff001fed3e = t1218;
    *(uint8_t*)0x7fff001fed3d = t1219;
    *(uint8_t*)0x7fff001fed3c = t1220;
    *(uint8_t*)0x7fff001fed3b = t1221;
    *(uint8_t*)0x7fff001fed3a = t1222;
    *(uint8_t*)0x7fff001fed39 = t1223;
    *(uint64_t*)0x7fff001fed38 = v22976;

    // 0x180ee128b: mov edi, edx
    *(bytes<0>*)<sym> = t1224;

    // 0x180ee128d: and edi, r12d
    *(bytes<0>*)<sym> = t1225;

    // 0x180ee1290: lea r9d, [rax + rdx]
    *(bytes<0>*)<sym> = t1226;

    // 0x180ee1294: and r9d, r12d
    *(bytes<0>*)<sym> = t1227;

    // 0x180ee12a8: mov esi, r8d
    *(bytes<0>*)<sym> = t1228;

    // 0x180ee12ab: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t1229;
    *(uint8_t*)0x7fff001fedb6 = t1230;
    *(uint8_t*)0x7fff001fedb5 = t1231;
    *(uint8_t*)0x7fff001fedb4 = t1232;
    *(uint8_t*)0x7fff001fedb3 = t1233;
    *(uint8_t*)0x7fff001fedb2 = t1234;
    *(uint8_t*)0x7fff001fedb1 = t1235;
    *(uint64_t*)0x7fff001fedb0 = v23036;

    // 0x180ee12af: and esi, r12d
    *(bytes<0>*)<sym> = t1236;

    // 0x180ee12b4: cmp edi, r9d
    *(bytes<0>*)<sym> = t1237;

    // 0x180ee12ba: add ecx, edx
    *(bytes<0>*)<sym> = t1238;

    // 0x180ee12bc: lea edi, [rcx + r8]
    *(bytes<0>*)<sym> = t1239;

    // 0x180ee12c2: and ebx, r12d
    *(bytes<0>*)<sym> = t1240;

    // 0x180ee12d7: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t1241;
    *(uint8_t*)0x7fff001fedae = t1242;
    *(uint8_t*)0x7fff001fedad = t1243;
    *(uint8_t*)0x7fff001fedac = t1244;
    *(uint8_t*)0x7fff001fedab = t1245;
    *(uint8_t*)0x7fff001fedaa = t1246;
    *(uint8_t*)0x7fff001feda9 = t1247;
    *(uint64_t*)0x7fff001feda8 = v23127;

    // 0x180ee12de: add eax, edi
    *(bytes<0>*)<sym> = t1248;

    // 0x180ee12e2: cmp esi, ebx
    *(bytes<0>*)<sym> = t1249;

    // 0x180ee12f8: sub ecx, esi
    *(bytes<0>*)<sym> = t1250;

    // 0x180ee12fd: and ecx, r12d
    *(bytes<0>*)<sym> = t1251;

    // 0x180ee1307: cmp ecx, ebx
    *(bytes<0>*)<sym> = t1252;

    // 0x180ee130d: and esi, edx
    *(bytes<0>*)<sym> = t1253;

    // 0x180ee130f: or esi, edi
    *(bytes<0>*)<sym> = t1254;

    // 0x180ee1311: add esi, eax
    *(bytes<0>*)<sym> = t1255;

    // 0x180ee1327: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t1256;
    *(uint8_t*)0x7fff001fee16 = t1257;
    *(uint8_t*)0x7fff001fee15 = t1258;
    *(uint8_t*)0x7fff001fee14 = t1259;
    *(uint8_t*)0x7fff001fee13 = t1260;
    *(uint8_t*)0x7fff001fee12 = t1261;
    *(uint8_t*)0x7fff001fee11 = t1262;
    *(uint64_t*)0x7fff001fee10 = v23261;

    // 0x180ee1337: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x9d;
    *(uint8_t*)0x7fff001fedce = 0x57;
    *(uint8_t*)0x7fff001fedcd = 0x90;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0x54;
    *(uint8_t*)0x7fff001fedca = 0xf6;
    *(uint8_t*)0x7fff001fedc9 = 0xb0;
    *(uint64_t*)0x7fff001fedc8 = v23169;

    // 0x180ee133b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x46c167897ea11ee1;

    // 0x180ee1341: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v23307;

    // 0x180ee1351: cmp r8, rax
    *(bytes<0>*)<sym> = 0x46c167897ea11ee2;

    // 0x180ee135a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23337;

    // 0x180ee1365: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v22991;

    // 0x180ee1369: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x94;
    *(uint8_t*)0x7fff001fed36 = 0xd0;
    *(uint8_t*)0x7fff001fed35 = 0x49;
    *(uint8_t*)0x7fff001fed34 = 0xbb;
    *(uint8_t*)0x7fff001fed33 = 0x13;
    *(uint8_t*)0x7fff001fed32 = 0x31;
    *(uint8_t*)0x7fff001fed31 = 0x11;
    *(uint64_t*)0x7fff001fed30 = v23352;

    // 0x180ee1392: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0xe;
    *(uint32_t*)0x7fff001fee28 = 0xe51;

    // 0x180ee13b4: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x39;

    // 0x180ee13db: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t1263;
    *(uint8_t*)0x7fff001fedde = t1264;
    *(uint8_t*)0x7fff001feddd = t1265;
    *(uint8_t*)0x7fff001feddc = t1266;
    *(uint8_t*)0x7fff001feddb = t1267;
    *(uint8_t*)0x7fff001fedda = t1268;
    *(uint8_t*)0x7fff001fedd9 = t1269;
    *(uint64_t*)0x7fff001fedd8 = v23516;

    // 0x180ee140c: cmp edx, esi
    *(bytes<0>*)<sym> = 0xff74f000;

    // 0x180ee1412: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffd91000;

    // 0x180ee141e: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfff8eb19;

    // 0x180ee144b: cmp dl, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x180ee145a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x74;
    *(uint8_t*)0x7fff001fed4a = 0x2b;
    *(uint8_t*)0x7fff001fed49 = 0x71;
    *(uint64_t*)0x7fff001fed48 = v23758;

    // 0x180ee1465: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x7;
    *(uint8_t*)0x7fff001fede1 = 0x42;
    *(uint32_t*)0x7fff001fede0 = 0x742b7;

    // 0x180ee146f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v23792;

    // 0x180ee1484: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t1270;
    *(uint8_t*)0x7fff001fed56 = t1271;
    *(uint8_t*)0x7fff001fed55 = t1272;
    *(uint8_t*)0x7fff001fed54 = t1273;
    *(uint8_t*)0x7fff001fed53 = t1274;
    *(uint8_t*)0x7fff001fed52 = t1275;
    *(uint8_t*)0x7fff001fed51 = t1276;
    *(uint64_t*)0x7fff001fed50 = v23034;

    // 0x180ee148b: mov esi, r10d
    *(bytes<0>*)<sym> = t1277;

    // 0x180ee148e: neg esi
    *(bytes<0>*)<sym> = t1278;

    // 0x180ee1490: and esi, r12d
    *(bytes<0>*)<sym> = t1279;

    // 0x180ee1496: sub r11d, r10d
    *(bytes<0>*)<sym> = t1280;

    // 0x180ee1499: and r11d, r12d
    *(bytes<0>*)<sym> = t1281;

    // 0x180ee14af: cmp esi, r14d
    *(bytes<0>*)<sym> = t1282;

    // 0x180ee14b2: mov dword ptr [rbp - 0x6c], r14d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0xd8;
    *(uint8_t*)0x7fff001fedc5 = 0x5e;
    *(uint8_t*)0x7fff001fedc4 = 0xa;
    *(uint32_t*)0x7fff001fedc4 = 0xd85e0a;

    // 0x180ee14bb: cmp esi, r11d
    *(bytes<0>*)<sym> = t1283;

    // 0x180ee14c5: add esi, ecx
    *(bytes<0>*)<sym> = t1284;

    // 0x180ee14ca: sub edi, esi
    *(bytes<0>*)<sym> = t1285;

    // 0x180ee14cc: add edi, edx
    *(bytes<0>*)<sym> = t1286;

    // 0x180ee14da: neg r9d
    *(bytes<0>*)<sym> = t1285;

    // 0x180ee14e2: and r9d, edi
    *(bytes<0>*)<sym> = t1287;

    // 0x180ee14e5: and ebx, edi
    *(bytes<0>*)<sym> = t1288;

    // 0x180ee14ee: cmp r9d, ebx
    *(bytes<0>*)<sym> = t1289;

    // 0x180ee14f5: add r8d, edx
    *(bytes<0>*)<sym> = t1290;

    // 0x180ee14fb: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xab;
    *(uint8_t*)0x7fff001fed5a = 0xf;
    *(uint8_t*)0x7fff001fed59 = 0xd1;
    *(uint64_t*)0x7fff001fed58 = v23191;

    // 0x180ee1502: sub r8d, ebx
    *(bytes<0>*)<sym> = t1291;

    // 0x180ee1505: and r8d, edi
    *(bytes<0>*)<sym> = t1292;

    // 0x180ee1516: cmp r8d, r12d
    *(bytes<0>*)<sym> = t1293;

    // 0x180ee151d: and edi, edx
    *(bytes<0>*)<sym> = t1294;

    // 0x180ee151f: or edi, r10d
    *(bytes<0>*)<sym> = t1295;

    // 0x180ee1524: cmp r9d, r14d
    *(bytes<0>*)<sym> = t1296;

    // 0x180ee152a: add esi, ebx
    *(bytes<0>*)<sym> = t1297;

    // 0x180ee152c: neg esi
    *(bytes<0>*)<sym> = t1298;

    // 0x180ee152e: and esi, r13d
    *(bytes<0>*)<sym> = t1299;

    // 0x180ee1533: cmp esi, r12d
    *(bytes<0>*)<sym> = t1300;

    // 0x180ee1539: and ebx, ecx
    *(bytes<0>*)<sym> = t1301;

    // 0x180ee153b: or ebx, edx
    *(bytes<0>*)<sym> = t1302;

    // 0x180ee153f: add ebx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t1303;

    // 0x180ee1545: sub edi, ebx
    *(bytes<0>*)<sym> = t1304;

    // 0x180ee156b: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t1305;
    *(uint8_t*)0x7fff001fedf6 = t1306;
    *(uint8_t*)0x7fff001fedf5 = t1307;
    *(uint8_t*)0x7fff001fedf4 = t1308;
    *(uint8_t*)0x7fff001fedf3 = t1309;
    *(uint8_t*)0x7fff001fedf2 = t1310;
    *(uint8_t*)0x7fff001fedf1 = t1311;
    *(uint64_t*)0x7fff001fedf0 = v24214;

    // 0x180ee15b7: mov edi, edx
    *(bytes<0>*)<sym> = t1312;

    // 0x180ee15b9: xor edi, eax
    *(bytes<0>*)<sym> = t1313;

    // 0x180ee15dd: and esi, ecx
    *(bytes<0>*)<sym> = t1314;

    // 0x180ee15e4: and edx, ecx
    *(bytes<0>*)<sym> = t1315;

    // 0x180ee15ec: mov dword ptr [rbp - 0x60], r15d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x1;
    *(uint32_t*)0x7fff001fedd0 = 0x1d9;

    // 0x180ee15f0: imul r9d, r15d
    *(bytes<0>*)<sym> = t1316;

    // 0x180ee15fb: imul r10d, r15d
    *(bytes<0>*)<sym> = t1317;

    // 0x180ee1602: shl ebx, 0xc
    *(bytes<0>*)<sym> = t1318;

    // 0x180ee1605: shr esi, 0xc
    *(bytes<0>*)<sym> = t1319;

    // 0x180ee1608: mov dword ptr [rbp - 0x28], esi
    *(uint8_t*)0x7fff001fee0b = t1320;
    *(uint8_t*)0x7fff001fee0a = t1321;
    *(uint8_t*)0x7fff001fee09 = t1322;
    *(uint32_t*)0x7fff001fee08 = v24426;

    // 0x180ee160b: imul esi, eax
    *(bytes<0>*)<sym> = t1323;

    // 0x180ee1610: shl eax, 0xc
    *(bytes<0>*)<sym> = t1324;

    // 0x180ee1613: add eax, r9d
    *(bytes<0>*)<sym> = t1325;

    // 0x180ee1619: add eax, ebx
    *(bytes<0>*)<sym> = t1326;

    // 0x180ee1621: xor edi, 0xe920281c
    *(bytes<0>*)<sym> = t1327;

    // 0x180ee162f: and ebx, r14d
    *(bytes<0>*)<sym> = t1328;

    // 0x180ee1632: lea r13d, [rdi + rax]
    *(bytes<0>*)<sym> = t1329;

    // 0x180ee1636: add r13d, 0xa283f5e3
    *(bytes<0>*)<sym> = t1330;

    // 0x180ee163d: and r13d, r14d
    *(bytes<0>*)<sym> = t1331;

    // 0x180ee1640: mov dword ptr [rbp - 0x30], r13d
    *(uint8_t*)0x7fff001fee03 = t1332;
    *(uint8_t*)0x7fff001fee02 = t1333;
    *(uint8_t*)0x7fff001fee01 = t1334;
    *(uint32_t*)0x7fff001fee00 = v24512;

    // 0x180ee1648: imul ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1335;

    // 0x180ee164c: imul edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1336;

    // 0x180ee1650: add edx, ecx
    *(bytes<0>*)<sym> = t1337;

    // 0x180ee1655: imul ecx, r15d
    *(bytes<0>*)<sym> = t1338;

    // 0x180ee1659: add ecx, edx
    *(bytes<0>*)<sym> = t1339;

    // 0x180ee165b: shr r10d, 0xc
    *(bytes<0>*)<sym> = t1340;

    // 0x180ee165f: add r10d, ecx
    *(bytes<0>*)<sym> = t1341;

    // 0x180ee1662: shr esi, 0xc
    *(bytes<0>*)<sym> = t1342;

    // 0x180ee1665: add esi, r10d
    *(bytes<0>*)<sym> = t1343;

    // 0x180ee1678: lea ecx, [rdi - 0x5d7c0a1d]
    *(bytes<0>*)<sym> = t1344;

    // 0x180ee167e: shr ecx, 0x15
    *(bytes<0>*)<sym> = t1345;

    // 0x180ee1686: and r8d, edi
    *(bytes<0>*)<sym> = t1346;

    // 0x180ee1689: and eax, edi
    *(bytes<0>*)<sym> = t1347;
```
