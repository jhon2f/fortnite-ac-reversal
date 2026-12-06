# Devirtualized pseudocode — chain bdll_1803c53f2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c53f2` |
| seed | `0xea1efb3d25602873` |
| insns_emulated | `4000` |
| expected_insns | `2574` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x91aa1770e58db656` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2339 |
| raw mem_writes | 5228 |
| stmts after lifting | 4919 |
| constant-only writes before fold | 2886 |
| constant-only writes after fold  | 2886 |
| byte-stores coalesced | 269 |
| stmts killed by DCE | 2255 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.95 |

## Final register state (meta.final_regs)

```
   rax = 0x91aa1770e58dabae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x91aa1770e58db658
```

## CSE common sub-expressions

```
    t1 = (v6614 ^ v6610)
    t2 = (v6616 * v6610)
    t3 = (v6627 >> 0x3c)
    t4 = (v6636 >> 0x20)
    t5 = (v6638 >> (zext<64>(extract<7:0>(v6629)) & 0x3f))
    t6 = (v6645 ^ v6623)
    t7 = (v6661 ^ v6659)
    t8 = (v6663 * v6659)
    t9 = (v6674 >> 0x3c)
   t10 = (v6683 >> 0x20)
   t11 = (v6685 >> (zext<64>(extract<7:0>(v6676)) & 0x3f))
   t12 = (v6652 * v6610)
   t13 = (v6692 ^ v6670)
   t14 = (v6703 * v6659)
   t15 = (v6710 ^ v6699)
   t16 = (v6723 ^ v6721)
   t17 = (v6725 * v6721)
   t18 = (v6736 >> 0x3c)
   t19 = (v6745 >> 0x20)
   t20 = (v6747 >> (zext<64>(extract<7:0>(v6738)) & 0x3f))
   t21 = (v6761 ^ v6714)
   t22 = (v6754 ^ v6732)
   t23 = (v6783 * v6721)
   t24 = (v6790 ^ v6699)
   t25 = (v6801 ^ v6794)
   t26 = (v6803 | v6770)
   t27 = concat(0x0, ((v6894 == 1) ? 0x1 : 0x0))
   t28 = (v6900 ^ v6898)
   t29 = (v6902 * v6898)
   t30 = (v6913 >> 0x3c)
   t31 = (v6922 >> 0x20)
   t32 = (v6924 >> (zext<64>(extract<7:0>(v6915)) & 0x3f))
   t33 = (v6931 ^ v6909)
   t34 = (v6938 * v6898)
   t35 = (v6945 ^ v6699)
   t36 = (v6956 ^ v6949)
   t37 = concat(0x0, ((v6963 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6980)
   t39 = (v7001 ^ v6999)
   t40 = (v7003 * v6999)
   t41 = (v7014 >> 0x3c)
   t42 = (v7023 >> 0x20)
   t43 = (v7025 >> (zext<64>(extract<7:0>(v7016)) & 0x3f))
   t44 = (v7032 ^ v7010)
   t45 = (v7039 * v6999)
   t46 = (v7046 ^ v6699)
   t47 = (v7103 + v7050)
   t48 = (v7105 + v7264)
   t49 = (v7268 * v6981)
   t50 = (v7264 - v7276)
   t51 = (v7299 + v7291)
   t52 = (v7527 + v7291)
   t53 = (v7534 - v7322)
   t54 = (v7550 + v7542)
   t55 = (v7631 + v7291)
   t56 = (v7638 - v7322)
   t57 = (v7666 + v7658)
   t58 = (v7676 + v7276)
   t59 = (v7684 + v7322)
   t60 = (v7708 + v7700)
   t61 = -(v8274)
   t62 = (v8276 * v8284)
   t63 = (v8266 - v8270)
   t64 = (v8290 - v8286)
   t65 = (v8308 - v8270)
   t66 = (v8316 - v8342)
   t67 = (v8346 - v8286)
   t68 = (v8332 + v8286)
   t69 = (v8362 + v8342)
   t70 = (v8412 | v6763)
   t71 = (v8414 | v6803)
   t72 = concat(0x0, ((v8443 == 0) ? 0x1 : 0x0))
   t73 = zext<?>(v8475)
   t74 = (v8476 | v8340)
   t75 = (v8483 * v8423)
   t76 = -(v8492)
   t77 = (v8740 + v8732)
   t78 = (v8726 + v8752)
   t79 = -(v8756)
   t80 = (v8758 * v8284)
   t81 = (v8742 - v8752)
   t82 = (v8770 - v8766)
   t83 = (v8797 - v8752)
   t84 = (v8809 - v8805)
   t85 = (v8817 - v8766)
   t86 = (v8833 + v8825)
   t87 = (v8752 + v8656)
   t88 = (v8843 + v8726)
   t89 = (v8851 + v8766)
   t90 = (v8859 + v8805)
   t91 = -(v8984)
   t92 = (v8986 * v8284)
   t93 = (v8970 - v8980)
   t94 = (v8998 - v8994)
   t95 = (v9034 - v8980)
   t96 = (v9042 - v9060)
   t97 = (v9072 - v8994)
   t98 = (v9080 + v8994)
   t99 = (v9096 + v9060)
  t100 = -(v9170)
  t101 = (v9265 * v9273)
  t102 = -(v9275)
  t103 = -(v9303)
  t104 = (v9315 - v9275)
  t105 = (v9351 + v9303)
  t106 = (v9435 * v9273)
  t107 = (v9433 - v9443)
  t108 = (v9455 + v9447)
  t109 = (v9447 - v9465)
  t110 = (v9477 + v9469)
  t111 = (v9501 + v9499)
  t112 = (v9443 + v9429)
  t113 = (v9515 + v9465)
  t114 = (v9539 + v7722)
  t115 = (v9555 + v9547)
  t116 = (v9768 ^ v9766)
  t117 = (v9770 * v9766)
  t118 = (v9781 >> 0x3c)
  t119 = (v9790 >> 0x20)
  t120 = (v9792 >> (zext<64>(extract<7:0>(v9783)) & 0x3f))
  t121 = (v9799 ^ v9777)
  t122 = (v9806 * v9766)
  t123 = (v9819 ^ v9817)
  t124 = (v9821 * v9817)
  t125 = (v9832 >> 0x3c)
  t126 = (v9841 >> 0x20)
  t127 = (v9843 >> (zext<64>(extract<7:0>(v9834)) & 0x3f))
  t128 = (v9850 ^ v9828)
  t129 = (v9857 * v9817)
  t130 = (v9864 ^ v9813)
  t131 = (v9875 ^ v9868)
  t132 = (v9886 ^ v9884)
  t133 = (v9888 * v9884)
  t134 = (v9899 >> 0x3c)
  t135 = (v9908 >> 0x20)
  t136 = (v9910 >> (zext<64>(extract<7:0>(v9901)) & 0x3f))
  t137 = (v9917 ^ v9895)
  t138 = (v9924 * v9884)
  t139 = (v9931 ^ v9813)
  t140 = (v9953 ^ v9935)
  t141 = (v9955 | v9877)
  t142 = concat(0x0, ((v9974 == 1) ? 0x1 : 0x0))
  t143 = (v9980 ^ v9978)
  t144 = (v9982 * v9978)
  t145 = (v9993 >> 0x3c)
  t146 = (v10002 >> 0x20)
  t147 = (v10004 >> (zext<64>(extract<7:0>(v9995)) & 0x3f))
  t148 = (v10011 ^ v9989)
  t149 = (v10018 * v9978)
  t150 = (v10025 ^ v9813)
  t151 = concat(0x0, ((v10051 == 1) ? 0x1 : 0x0))
  t152 = (v10061 ^ v10059)
  t153 = (v10065 * v10059)
  t154 = (v10076 >> 0x3c)
  t155 = (v10085 >> 0x20)
  t156 = (v10087 >> (zext<64>(extract<7:0>(v10078)) & 0x3f))
  t157 = zext<?>(v10101)
  t158 = (v10094 ^ v10072)
  t159 = (v10120 * v10059)
  t160 = (v10133 ^ v10131)
  t161 = (v10135 * v10131)
  t162 = (v10146 >> 0x3c)
  t163 = (v10155 >> 0x20)
  t164 = (v10157 >> (zext<64>(extract<7:0>(v10148)) & 0x3f))
  t165 = (v10164 ^ v10142)
  t166 = (v10171 * v10131)
  t167 = (v10127 ^ v10178)
  t168 = (v10189 ^ v10182)
  t169 = (v10211 ^ v10209)
  t170 = (v10224 * v10209)
  t171 = (v10235 >> 0x3c)
  t172 = (v10244 >> 0x20)
  t173 = (v10246 >> (zext<64>(extract<7:0>(v10237)) & 0x3f))
  t174 = (v10253 ^ v10231)
  t175 = (v10260 * v10209)
  t176 = (v10267 ^ v10178)
  t177 = (v10293 ^ v10291)
  t178 = (v10295 * v10291)
  t179 = (v10306 >> 0x3c)
  t180 = (v10315 >> 0x20)
  t181 = (v10317 >> (zext<64>(extract<7:0>(v10308)) & 0x3f))
  t182 = (v10331 ^ v10271)
  t183 = (v10324 ^ v10302)
  t184 = (v10351 * v10291)
  t185 = (v10358 ^ v10278)
  t186 = (v10369 ^ v10362)
  t187 = concat(0x0, ((v10383 == 1) ? 0x1 : 0x0))
  t188 = (v10400 ^ v10398)
  t189 = (v10402 * v10398)
  t190 = (v10413 >> 0x3c)
  t191 = (v10422 >> 0x20)
  t192 = (v10424 >> (zext<64>(extract<7:0>(v10415)) & 0x3f))
  t193 = (v10442 ^ v10438)
  t194 = (v10444 * v10438)
  t195 = (v10455 >> 0x3c)
  t196 = (v10464 >> 0x20)
  t197 = (v10466 >> (zext<64>(extract<7:0>(v10457)) & 0x3f))
  t198 = (v10431 ^ v10409)
  t199 = (v10480 * v10398)
  t200 = (v10473 ^ v10451)
  t201 = (v10491 * v10438)
  t202 = (v10487 ^ v10498)
  t203 = (v10509 ^ v10502)
  t204 = (v10520 ^ v10518)
  t205 = (v10522 * v10518)
  t206 = (v10533 >> 0x3c)
  t207 = (v10542 >> 0x20)
  t208 = (v10544 >> (zext<64>(extract<7:0>(v10535)) & 0x3f))
  t209 = (v10551 ^ v10529)
  t210 = (v10558 * v10518)
  t211 = (v10565 ^ v10498)
  t212 = (v10589 ^ v10569)
  t213 = (v10600 ^ v10598)
  t214 = (v10602 * v10598)
  t215 = (v10613 >> 0x3c)
  t216 = (v10622 >> 0x20)
  t217 = (v10624 >> (zext<64>(extract<7:0>(v10615)) & 0x3f))
  t218 = (v10591 | v10511)
  t219 = (v10631 ^ v10609)
  t220 = (v10645 * v10598)
  t221 = (v10652 ^ v10576)
  t222 = (v10663 ^ v10656)
  t223 = (v10665 | v10638)
  t224 = concat(0x0, ((v10712 == 1) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v10656), 0x1)
  t226 = (v10378 | v10191)
  t227 = (v10767 | v10333)
  t228 = concat(0x0, ((v10779 == 0) ? 0x1 : 0x0))
  t229 = concat(0x0, (((v10779 == 0) ? 0x1 : 0x0) | 0x1))
  t230 = concat(0x0, ((((v10779 == 0) ? 0x1 : 0x0) | 0x1) & 0x7f))
  t231 = zext<?>(v10798)
  t232 = (v10808 * v10801)
  t233 = (v10814 + v10810)
  t234 = (v10816 * v2057)
  t235 = (v10850 * v10102)
  t236 = (v10852 + v2234)
  t237 = zext<?>(v11088)
  t238 = zext<?>(v11093)
  t239 = (v11101 >> 0x17)
  t240 = concat(0x0, ((v11130 == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v11138)
  t242 = (v11147 << 0x17)
  t243 = (v11149 | v11094)
  t244 = (v9600 >> 0x2e)
  t245 = concat(0x0, ((v11182 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v11186)
  t247 = zext<?>(v11194)
  t248 = (v11195 << 0x2e)
  t249 = (v11156 & v11210)
  t250 = (v11212 | v11203)
  t251 = (v11265 - v11219)
  t252 = (v11751 - v11263)
  t253 = (v11753 - v11747)
  t254 = (v12157 - v12159)
  t255 = (v12497 - v11070)
  t256 = (v12499 + v12488)
  t257 = (v12507 - v12461)
  t258 = (v12519 - v12515)
  t259 = (v12535 + v12527)
  t260 = (v12495 - v12621)
  t261 = (v12635 + v12623)
  t262 = (v12652 + v12642)
  t263 = (v12675 + v12650)
  t264 = (v12690 + v12682)
  t265 = (v12713 + v12650)
  t266 = (v12728 + v12720)
  t267 = (v12751 + v12650)
  t268 = (v12766 + v12758)
  t269 = (v12789 + v12650)
  t270 = (v12804 + v12796)
  t271 = (v12816 + v12650)
  t272 = (v12831 + v12823)
  t273 = (v12843 + v12650)
  t274 = (v12858 + v12850)
  t275 = (v12872 + v12650)
  t276 = (v12887 + v12879)
  t277 = (v12899 + v12650)
  t278 = (v12914 + v12906)
  t279 = (v12926 + v12650)
  t280 = (v12941 + v12933)
  t281 = (v12953 + v12650)
  t282 = (v12968 + v12960)
  t283 = (v12980 + v12650)
  t284 = (v12995 + v12987)
  t285 = (v13007 + v12650)
  t286 = (v13022 + v13014)
  t287 = (v13034 + v12650)
  t288 = (v13060 + v13052)
  t289 = (v13072 + v12650)
  t290 = (v13087 + v13079)
  t291 = (v13307 ^ v13303)
  t292 = (v13309 * v13303)
  t293 = (v13320 >> 0x3c)
  t294 = (v13329 >> 0x20)
  t295 = (v13331 >> (zext<64>(extract<7:0>(v13322)) & 0x3f))
  t296 = (v13338 ^ v13316)
  t297 = (v13345 * v13303)
  t298 = (v13352 ^ v9813)
  t299 = (v13365 ^ v13363)
  t300 = (v13367 * v13363)
  t301 = (v13378 >> 0x3c)
  t302 = (v13387 >> 0x20)
  t303 = (v13389 >> (zext<64>(extract<7:0>(v13380)) & 0x3f))
  t304 = (v13403 + v13356)
  t305 = (v13396 ^ v13374)
  t306 = (v13413 * v13363)
  t307 = (v13426 ^ v13424)
  t308 = (v13428 * v13424)
  t309 = (v13439 >> 0x3c)
  t310 = (v13448 >> 0x20)
  t311 = (v13450 >> (zext<64>(extract<7:0>(v13441)) & 0x3f))
  t312 = (v13457 ^ v13435)
  t313 = (v13464 * v13424)
  t314 = (v13471 ^ v13420)
  t315 = (v13482 ^ v13475)
  t316 = (v13493 ^ v13491)
  t317 = (v13495 * v13491)
  t318 = (v13506 >> 0x3c)
  t319 = (v13515 >> 0x20)
  t320 = (v13517 >> (zext<64>(extract<7:0>(v13508)) & 0x3f))
  t321 = (v13524 ^ v13502)
  t322 = (v13531 * v13491)
  t323 = (v13538 ^ v13420)
  t324 = (v13551 ^ v13549)
  t325 = (v13553 * v13549)
  t326 = (v13564 >> 0x3c)
  t327 = (v13573 >> 0x20)
  t328 = (v13575 >> (zext<64>(extract<7:0>(v13566)) & 0x3f))
  t329 = (v13589 ^ v13542)
  t330 = (v13591 | v13484)
  t331 = (v13582 ^ v13560)
  t332 = (v13605 * v13549)
  t333 = (v13612 ^ v13420)
  t334 = (v13623 ^ v13616)
  t335 = (v13405 * v10102)
  t336 = (v13660 - v13632)
  t337 = (v13625 | v13598)
  t338 = concat(0x0, ((v13686 == 1) ? 0x1 : 0x0))
  t339 = (v13694 ^ v13692)
  t340 = (v13696 * v13692)
  t341 = (v13707 >> 0x3c)
  t342 = (v13716 >> 0x20)
  t343 = (v13718 >> (zext<64>(extract<7:0>(v13709)) & 0x3f))
  t344 = zext<?>(v13732)
  t345 = (v13725 ^ v13703)
  t346 = (v13740 * v13692)
  t347 = (v13747 ^ v13420)
  t348 = (v13670 + v13632)
  t349 = (v13777 - v13769)
  t350 = (v13787 + v13779)
  t351 = (v13789 * v13733)
  t352 = (v13797 + v13769)
  t353 = (v13822 - v13803)
  t354 = (v13849 | v10191)
  t355 = concat(0x7fff001fed, ((v13856 == 1) ? 0x1 : 0x0))
  t356 = (v14170 ^ v14168)
  t357 = (v14172 * v14168)
  t358 = (v14183 >> 0x3c)
  t359 = (v14192 >> 0x20)
  t360 = (v14194 >> (zext<64>(extract<7:0>(v14185)) & 0x3f))
  t361 = (v14201 ^ v14179)
  t362 = (v14208 * v14168)
  t363 = (v14215 ^ v10178)
  t364 = (v14237 - v13803)
  t365 = (v14255 + v14247)
  t366 = (v14267 ^ v14265)
  t367 = (v14269 * v14265)
  t368 = (v14280 >> 0x3c)
  t369 = (v14289 >> 0x20)
  t370 = (v14291 >> (zext<64>(extract<7:0>(v14282)) & 0x3f))
  t371 = (v14298 ^ v14276)
  t372 = (v14305 * v14265)
  t373 = (v14312 ^ v10498)
  t374 = (v14348 - v13803)
  t375 = (v14374 - v14340)
  t376 = (v14398 + v14390)
  t377 = (v14340 + v10877)
  t378 = (v14424 + v14416)
  t379 = (v14459 - v13305)
  t380 = (v14473 - v14461)
  t381 = (v14485 | v14487)
  t382 = (v14489 | v13801)
  t383 = (v14514 * v14463)
  t384 = (v14483 + v14516)
  t385 = (v14475 - v14516)
  t386 = (v14463 - v14516)
  t387 = zext<?>(v14665)
  t388 = zext<?>(v14673)
  t389 = (v14674 * v14655)
  t390 = (v14693 - v14685)
  t391 = (v14655 - v14707)
  t392 = (v14725 - v14685)
  t393 = (v14770 + v14762)
  t394 = (v14850 - v14843)
  t395 = (v14852 + v14860)
  t396 = (v14870 * v14862)
  t397 = (v14876 - v14872)
  t398 = (v14878 - v14843)
  t399 = (v14886 + v14860)
  t400 = (v14906 - v14872)
  t401 = (v14872 + v14843)
  t402 = (v14938 + v14930)
  t403 = (v14973 - v14975)
  t404 = (v14507 * v14977)
  t405 = (v14975 + v14985)
  t406 = (v14991 - v14985)
  t407 = (v14977 - v14985)
  t408 = (v15107 - v15109)
  t409 = (v15111 * v14487)
  t410 = (v15109 + v15130)
  t411 = (v15638 - v15134)
  t412 = (v15660 + v15653)
  t413 = (v15719 & v15704)
  t414 = (v15728 >> 0x1b)
  t415 = (v15730 & v15704)
  t416 = (v15717 >> 0x36)
  t417 = (v15860 & v15862)
  t418 = (v15864 + v15864)
  t419 = (v15852 + v15862)
  t420 = (v15881 - v15871)
  t421 = (v15111 - v15130)
  t422 = (v15929 - v15914)
  t423 = (v15931 * v13801)
  t424 = (v15954 + v15914)
  t425 = (v15956 + v15950)
  t426 = (v15889 & v15983)
  t427 = (v15999 >> 0x24)
  t428 = (v15862 >> 0x23)
  t429 = zext<?>(v16222)
  t430 = zext<?>(v16238)
  t431 = (v15891 & v16268)
  t432 = zext<?>(v16285)
  t433 = (v16270 - v15134)
  t434 = (v16286 << 0x24)
  t435 = (v16294 + v16302)
  t436 = (v16309 - v15914)
  t437 = (v16317 - v15950)
  t438 = (v16333 - v15950)
  t439 = (v16405 - v16403)
  t440 = (v16415 + v16407)
  t441 = (v16437 - v16429)
  t442 = (v16451 - v16429)
  t443 = (v16471 + v16469)
  t444 = (v16429 + v10877)
  t445 = (v16497 + v16489)
  t446 = (v16532 * v10102)
  t447 = (v16538 + v16534)
  t448 = (v16534 - v16548)
  t449 = (v16560 + v16552)
  t450 = (v16562 * v13801)
  t451 = (v16552 - v16570)
  t452 = (v16582 + v16574)
  t453 = (v16604 + v16596)
  t454 = (v16626 + v16618)
  t455 = (v16548 + v10856)
  t456 = (v16640 + v16570)
  t457 = (v16680 + v16672)
  t458 = (v16682 + v16103)
  t459 = extract<63:56>(v2059)
  t460 = extract<55:48>(v2059)
  t461 = extract<47:40>(v2059)
  t462 = extract<39:32>(v2059)
  t463 = extract<31:24>(v2059)
  t464 = extract<23:16>(v2059)
  t465 = extract<15:8>(v2059)
  t466 = extract<63:56>(v2050)
  t467 = extract<55:48>(v2050)
  t468 = extract<47:40>(v2050)
  t469 = extract<39:32>(v2050)
  t470 = extract<31:24>(v2050)
  t471 = extract<23:16>(v2050)
  t472 = extract<15:8>(v2050)
  t473 = extract<63:56>(v2056)
  t474 = extract<55:48>(v2056)
  t475 = extract<47:40>(v2056)
  t476 = extract<39:32>(v2056)
  t477 = extract<31:24>(v2056)
  t478 = extract<23:16>(v2056)
  t479 = extract<15:8>(v2056)
  t480 = extract<63:56>(v2048)
  t481 = extract<55:48>(v2048)
  t482 = extract<47:40>(v2048)
  t483 = extract<39:32>(v2048)
  t484 = extract<31:24>(v2048)
  t485 = extract<23:16>(v2048)
  t486 = extract<15:8>(v2048)
  t487 = extract<63:56>(v2049)
  t488 = extract<55:48>(v2049)
  t489 = extract<47:40>(v2049)
  t490 = extract<39:32>(v2049)
  t491 = extract<31:24>(v2049)
  t492 = extract<23:16>(v2049)
  t493 = extract<15:8>(v2049)
  t494 = extract<63:56>(v2055)
  t495 = extract<55:48>(v2055)
  t496 = extract<47:40>(v2055)
  t497 = extract<39:32>(v2055)
  t498 = extract<31:24>(v2055)
  t499 = extract<23:16>(v2055)
  t500 = extract<15:8>(v2055)
  t501 = extract<63:56>(v2054)
  t502 = extract<55:48>(v2054)
  t503 = extract<47:40>(v2054)
  t504 = extract<39:32>(v2054)
  t505 = extract<31:24>(v2054)
  t506 = extract<23:16>(v2054)
  t507 = extract<15:8>(v2054)
  t508 = extract<63:56>(v2051)
  t509 = extract<55:48>(v2051)
  t510 = extract<47:40>(v2051)
  t511 = extract<39:32>(v2051)
  t512 = extract<31:24>(v2051)
  t513 = extract<23:16>(v2051)
  t514 = extract<15:8>(v2051)
  t515 = extract<63:56>(v2247)
  t516 = extract<55:48>(v2247)
  t517 = extract<47:40>(v2247)
  t518 = extract<39:32>(v2247)
  t519 = extract<31:24>(v2247)
  t520 = extract<23:16>(v2247)
  t521 = extract<15:8>(v2247)
  t522 = extract<63:56>(v2058)
  t523 = extract<55:48>(v2058)
  t524 = extract<47:40>(v2058)
  t525 = extract<39:32>(v2058)
  t526 = extract<31:24>(v2058)
  t527 = extract<23:16>(v2058)
  t528 = extract<15:8>(v2058)
  t529 = extract<63:56>(v2053)
  t530 = extract<55:48>(v2053)
  t531 = extract<47:40>(v2053)
  t532 = extract<39:32>(v2053)
  t533 = extract<31:24>(v2053)
  t534 = extract<23:16>(v2053)
  t535 = extract<15:8>(v2053)
  t536 = extract<63:56>(v2057)
  t537 = extract<55:48>(v2057)
  t538 = extract<47:40>(v2057)
  t539 = extract<39:32>(v2057)
  t540 = extract<31:24>(v2057)
  t541 = extract<23:16>(v2057)
  t542 = extract<15:8>(v2057)
  t543 = extract<63:56>(v2805)
  t544 = extract<55:48>(v2805)
  t545 = extract<47:40>(v2805)
  t546 = extract<39:32>(v2805)
  t547 = extract<31:24>(v2805)
  t548 = extract<23:16>(v2805)
  t549 = extract<15:8>(v2805)
  t550 = extract<63:56>(v2818)
  t551 = extract<55:48>(v2818)
  t552 = extract<47:40>(v2818)
  t553 = extract<39:32>(v2818)
  t554 = extract<31:24>(v2818)
  t555 = extract<23:16>(v2818)
  t556 = extract<15:8>(v2818)
  t557 = extract<63:56>(v2928)
  t558 = extract<55:48>(v2928)
  t559 = extract<47:40>(v2928)
  t560 = extract<39:32>(v2928)
  t561 = extract<31:24>(v2928)
  t562 = extract<23:16>(v2928)
  t563 = extract<15:8>(v2928)
  t564 = extract<63:56>(v2972)
  t565 = extract<55:48>(v2972)
  t566 = extract<47:40>(v2972)
  t567 = extract<39:32>(v2972)
  t568 = extract<31:24>(v2972)
  t569 = extract<23:16>(v2972)
  t570 = extract<15:8>(v2972)
  t571 = extract<63:56>(v2985)
  t572 = extract<55:48>(v2985)
  t573 = extract<47:40>(v2985)
  t574 = extract<39:32>(v2985)
  t575 = extract<31:24>(v2985)
  t576 = extract<23:16>(v2985)
  t577 = extract<15:8>(v2985)
  t578 = extract<63:56>(v3011)
  t579 = extract<55:48>(v3011)
  t580 = extract<47:40>(v3011)
  t581 = extract<39:32>(v3011)
  t582 = extract<31:24>(v3011)
  t583 = extract<23:16>(v3011)
  t584 = extract<15:8>(v3011)
  t585 = extract<63:56>(v6763)
  t586 = extract<55:48>(v6763)
  t587 = extract<47:40>(v6763)
  t588 = extract<39:32>(v6763)
  t589 = extract<31:24>(v6763)
  t590 = extract<23:16>(v6763)
  t591 = extract<15:8>(v6763)
  t592 = extract<63:56>(v6803)
  t593 = extract<55:48>(v6803)
  t594 = extract<47:40>(v6803)
  t595 = extract<39:32>(v6803)
  t596 = extract<31:24>(v6803)
  t597 = extract<23:16>(v6803)
  t598 = extract<15:8>(v6803)
  t599 = extract<63:56>(v6958)
  t600 = extract<55:48>(v6958)
  t601 = extract<47:40>(v6958)
  t602 = extract<39:32>(v6958)
  t603 = extract<31:24>(v6958)
  t604 = extract<23:16>(v6958)
  t605 = extract<15:8>(v6958)
  t606 = (extract<31:0>(v6978) & extract<31:0>(v6896))
  t607 = extract<63:56>(v6981)
  t608 = extract<55:48>(v6981)
  t609 = extract<47:40>(v6981)
  t610 = extract<39:32>(v6981)
  t611 = extract<31:24>(v6980)
  t612 = extract<23:16>(v6980)
  t613 = extract<15:8>(v6980)
  t614 = extract<63:56>(v7722)
  t615 = extract<55:48>(v7722)
  t616 = extract<47:40>(v7722)
  t617 = extract<39:32>(v7722)
  t618 = extract<31:24>(v7722)
  t619 = extract<23:16>(v7722)
  t620 = extract<15:8>(v7722)
  t621 = extract<63:56>(v8447)
  t622 = extract<55:48>(v8447)
  t623 = extract<47:40>(v8447)
  t624 = extract<39:32>(v8447)
  t625 = extract<31:24>(v8447)
  t626 = extract<23:16>(v8447)
  t627 = extract<15:8>(v8447)
  t628 = extract<63:56>(v8404)
  t629 = extract<55:48>(v8404)
  t630 = extract<47:40>(v8404)
  t631 = extract<39:32>(v8404)
  t632 = extract<31:24>(v8404)
  t633 = extract<23:16>(v8404)
  t634 = extract<15:8>(v8404)
  t635 = (extract<31:0>(v8473) & 0x1)
  t636 = extract<63:56>(v8526)
  t637 = extract<55:48>(v8526)
  t638 = extract<47:40>(v8526)
  t639 = extract<39:32>(v8526)
  t640 = extract<31:24>(v8526)
  t641 = extract<23:16>(v8526)
  t642 = extract<15:8>(v8526)
  t643 = extract<63:56>(v8879)
  t644 = extract<55:48>(v8879)
  t645 = extract<47:40>(v8879)
  t646 = extract<39:32>(v8879)
  t647 = extract<31:24>(v8879)
  t648 = extract<23:16>(v8879)
  t649 = extract<15:8>(v8879)
  t650 = extract<63:56>(v9118)
  t651 = extract<55:48>(v9118)
  t652 = extract<47:40>(v9118)
  t653 = extract<39:32>(v9118)
  t654 = extract<31:24>(v9118)
  t655 = extract<23:16>(v9118)
  t656 = extract<15:8>(v9118)
  t657 = extract<63:56>(v9184)
  t658 = extract<55:48>(v9184)
  t659 = extract<47:40>(v9184)
  t660 = extract<39:32>(v9184)
  t661 = extract<31:24>(v9184)
  t662 = extract<23:16>(v9184)
  t663 = extract<15:8>(v9184)
  t664 = extract<63:56>(v9367)
  t665 = extract<55:48>(v9367)
  t666 = extract<47:40>(v9367)
  t667 = extract<39:32>(v9367)
  t668 = extract<31:24>(v9367)
  t669 = extract<23:16>(v9367)
  t670 = extract<15:8>(v9367)
  t671 = extract<63:56>(v9573)
  t672 = extract<55:48>(v9573)
  t673 = extract<47:40>(v9573)
  t674 = extract<39:32>(v9573)
  t675 = extract<31:24>(v9573)
  t676 = extract<23:16>(v9573)
  t677 = extract<15:8>(v9573)
  t678 = extract<63:56>(v9813)
  t679 = extract<55:48>(v9813)
  t680 = extract<47:40>(v9813)
  t681 = extract<39:32>(v9813)
  t682 = extract<31:24>(v9813)
  t683 = extract<23:16>(v9813)
  t684 = extract<15:8>(v9813)
  t685 = (v10029 - v10036)
  t686 = (extract<31:0>(v10055) & extract<31:0>(v9976))
  t687 = extract<63:56>(v10102)
  t688 = extract<55:48>(v10102)
  t689 = extract<47:40>(v10102)
  t690 = extract<39:32>(v10102)
  t691 = extract<31:24>(v10101)
  t692 = extract<23:16>(v10101)
  t693 = extract<15:8>(v10101)
  t694 = extract<63:56>(v10191)
  t695 = extract<55:48>(v10191)
  t696 = extract<47:40>(v10191)
  t697 = extract<39:32>(v10191)
  t698 = extract<31:24>(v10191)
  t699 = extract<23:16>(v10191)
  t700 = extract<15:8>(v10191)
  t701 = extract<63:56>(v10063)
  t702 = extract<55:48>(v10063)
  t703 = extract<47:40>(v10063)
  t704 = extract<39:32>(v10063)
  t705 = extract<31:24>(v10063)
  t706 = extract<23:16>(v10063)
  t707 = extract<15:8>(v10063)
  t708 = extract<63:56>(v10178)
  t709 = extract<55:48>(v10178)
  t710 = extract<47:40>(v10178)
  t711 = extract<39:32>(v10178)
  t712 = extract<31:24>(v10178)
  t713 = extract<23:16>(v10178)
  t714 = extract<15:8>(v10178)
  t715 = extract<63:56>(v10333)
  t716 = extract<55:48>(v10333)
  t717 = extract<47:40>(v10333)
  t718 = extract<39:32>(v10333)
  t719 = extract<31:24>(v10333)
  t720 = extract<23:16>(v10333)
  t721 = extract<15:8>(v10333)
  t722 = extract<63:56>(v10498)
  t723 = extract<55:48>(v10498)
  t724 = extract<47:40>(v10498)
  t725 = extract<39:32>(v10498)
  t726 = extract<31:24>(v10498)
  t727 = extract<23:16>(v10498)
  t728 = extract<15:8>(v10498)
  t729 = ((((v10779 == 0) ? 0x1 : 0x0) | 0x1) & 0x7f)
  t730 = zext<?>(v10797)
  t731 = extract<63:56>(v10835)
  t732 = extract<55:48>(v10835)
  t733 = extract<47:40>(v10835)
  t734 = extract<39:32>(v10835)
  t735 = extract<31:24>(v10835)
  t736 = extract<23:16>(v10835)
  t737 = extract<15:8>(v10835)
  t738 = extract<63:56>(v10856)
  t739 = extract<55:48>(v10856)
  t740 = extract<47:40>(v10856)
  t741 = extract<39:32>(v10856)
  t742 = extract<31:24>(v10856)
  t743 = extract<23:16>(v10856)
  t744 = extract<15:8>(v10856)
  t745 = extract<63:56>(v10877)
  t746 = extract<55:48>(v10877)
  t747 = extract<47:40>(v10877)
  t748 = extract<39:32>(v10877)
  t749 = extract<31:24>(v10877)
  t750 = extract<23:16>(v10877)
  t751 = extract<15:8>(v10877)
  t752 = extract<63:56>(v10890)
  t753 = extract<55:48>(v10890)
  t754 = extract<47:40>(v10890)
  t755 = extract<39:32>(v10890)
  t756 = extract<31:24>(v10890)
  t757 = extract<23:16>(v10890)
  t758 = extract<15:8>(v10890)
  t759 = extract<63:56>(v10903)
  t760 = extract<55:48>(v10903)
  t761 = extract<47:40>(v10903)
  t762 = extract<39:32>(v10903)
  t763 = extract<31:24>(v10903)
  t764 = extract<23:16>(v10903)
  t765 = extract<15:8>(v10903)
  t766 = extract<63:56>(v10916)
  t767 = extract<55:48>(v10916)
  t768 = extract<47:40>(v10916)
  t769 = extract<39:32>(v10916)
  t770 = extract<31:24>(v10916)
  t771 = extract<23:16>(v10916)
  t772 = extract<15:8>(v10916)
  t773 = extract<63:56>(v10929)
  t774 = extract<55:48>(v10929)
  t775 = extract<47:40>(v10929)
  t776 = extract<39:32>(v10929)
  t777 = extract<31:24>(v10929)
  t778 = extract<23:16>(v10929)
  t779 = extract<15:8>(v10929)
  t780 = extract<63:56>(v10942)
  t781 = extract<55:48>(v10942)
  t782 = extract<47:40>(v10942)
  t783 = extract<39:32>(v10942)
  t784 = extract<31:24>(v10942)
  t785 = extract<23:16>(v10942)
  t786 = extract<15:8>(v10942)
  t787 = extract<63:56>(v10955)
  t788 = extract<55:48>(v10955)
  t789 = extract<47:40>(v10955)
  t790 = extract<39:32>(v10955)
  t791 = extract<31:24>(v10955)
  t792 = extract<23:16>(v10955)
  t793 = extract<15:8>(v10955)
  t794 = extract<63:56>(v10968)
  t795 = extract<55:48>(v10968)
  t796 = extract<47:40>(v10968)
  t797 = extract<39:32>(v10968)
  t798 = extract<31:24>(v10968)
  t799 = extract<23:16>(v10968)
  t800 = extract<15:8>(v10968)
  t801 = extract<63:56>(v10994)
  t802 = extract<55:48>(v10994)
  t803 = extract<47:40>(v10994)
  t804 = extract<39:32>(v10994)
  t805 = extract<31:24>(v10994)
  t806 = extract<23:16>(v10994)
  t807 = extract<15:8>(v10994)
  t808 = extract<63:56>(v11007)
  t809 = extract<55:48>(v11007)
  t810 = extract<47:40>(v11007)
  t811 = extract<39:32>(v11007)
  t812 = extract<31:24>(v11007)
  t813 = extract<23:16>(v11007)
  t814 = extract<15:8>(v11007)
  t815 = extract<31:0>((0x8 + v9600))
  t816 = (v11088 & 0x7fffff)
  t817 = extract<63:56>(v9600)
  t818 = extract<55:48>(v9600)
  t819 = extract<47:40>(v9600)
  t820 = extract<39:32>(v9600)
  t821 = extract<31:24>(v9600)
  t822 = extract<23:16>(v9600)
  t823 = extract<15:8>(v9600)
  t824 = (v11093 - 0x8)
  t825 = (extract<31:0>(v11114) + extract<31:0>(v11136))
  t826 = (v11138 & 0x7fffff)
  t827 = (extract<31:0>(v11184) & extract<31:0>(v11136))
  t828 = (v11186 + extract<31:0>(v11163))
  t829 = extract<63:56>(v12173)
  t830 = extract<55:48>(v12173)
  t831 = extract<47:40>(v12173)
  t832 = extract<39:32>(v12173)
  t833 = extract<31:24>(v12173)
  t834 = extract<23:16>(v12173)
  t835 = extract<15:8>(v12173)
  t836 = extract<63:56>(v12654)
  t837 = extract<55:48>(v12654)
  t838 = extract<47:40>(v12654)
  t839 = extract<39:32>(v12654)
  t840 = extract<31:24>(v12654)
  t841 = extract<23:16>(v12654)
  t842 = extract<15:8>(v12654)
  t843 = extract<63:56>(v12692)
  t844 = extract<55:48>(v12692)
  t845 = extract<47:40>(v12692)
  t846 = extract<39:32>(v12692)
  t847 = extract<31:24>(v12692)
  t848 = extract<23:16>(v12692)
  t849 = extract<15:8>(v12692)
  t850 = extract<63:56>(v12730)
  t851 = extract<55:48>(v12730)
  t852 = extract<47:40>(v12730)
  t853 = extract<39:32>(v12730)
  t854 = extract<31:24>(v12730)
  t855 = extract<23:16>(v12730)
  t856 = extract<15:8>(v12730)
  t857 = extract<63:56>(v12768)
  t858 = extract<55:48>(v12768)
  t859 = extract<47:40>(v12768)
  t860 = extract<39:32>(v12768)
  t861 = extract<31:24>(v12768)
  t862 = extract<23:16>(v12768)
  t863 = extract<15:8>(v12768)
  t864 = (extract<31:0>(v13690) & 0x1)
  t865 = extract<63:56>(v13751)
  t866 = extract<55:48>(v13751)
  t867 = extract<47:40>(v13751)
  t868 = extract<39:32>(v13751)
  t869 = extract<31:24>(v13751)
  t870 = extract<23:16>(v13751)
  t871 = extract<15:8>(v13751)
  t872 = extract<63:56>(v14219)
  t873 = extract<55:48>(v14219)
  t874 = extract<47:40>(v14219)
  t875 = extract<39:32>(v14219)
  t876 = extract<31:24>(v14219)
  t877 = extract<23:16>(v14219)
  t878 = extract<15:8>(v14219)
  t879 = extract<63:56>(v14316)
  t880 = extract<55:48>(v14316)
  t881 = extract<47:40>(v14316)
  t882 = extract<39:32>(v14316)
  t883 = extract<31:24>(v14316)
  t884 = extract<23:16>(v14316)
  t885 = extract<15:8>(v14316)
  t886 = extract<63:56>(v14440)
  t887 = extract<55:48>(v14440)
  t888 = extract<47:40>(v14440)
  t889 = extract<39:32>(v14440)
  t890 = extract<31:24>(v14440)
  t891 = extract<23:16>(v14440)
  t892 = extract<15:8>(v14440)
  t893 = extract<63:56>(v13801)
  t894 = extract<55:48>(v13801)
  t895 = extract<47:40>(v13801)
  t896 = extract<39:32>(v13801)
  t897 = extract<31:24>(v13732)
  t898 = extract<23:16>(v13732)
  t899 = extract<15:8>(v13732)
  t900 = extract<63:56>(v14623)
  t901 = extract<55:48>(v14623)
  t902 = extract<47:40>(v14623)
  t903 = extract<39:32>(v14623)
  t904 = extract<31:24>(v14623)
  t905 = extract<23:16>(v14623)
  t906 = extract<15:8>(v14623)
  t907 = (0x7e & v10101)
  t908 = (v14665 | v13732)
  t909 = extract<63:56>(v14822)
  t910 = extract<55:48>(v14822)
  t911 = extract<47:40>(v14822)
  t912 = extract<39:32>(v14822)
  t913 = extract<31:24>(v14822)
  t914 = extract<23:16>(v14822)
  t915 = extract<15:8>(v14822)
  t916 = extract<63:56>(v14954)
  t917 = extract<55:48>(v14954)
  t918 = extract<47:40>(v14954)
  t919 = extract<39:32>(v14954)
  t920 = extract<31:24>(v14954)
  t921 = extract<23:16>(v14954)
  t922 = extract<15:8>(v14954)
  t923 = extract<63:56>(v15047)
  t924 = extract<55:48>(v15047)
  t925 = extract<47:40>(v15047)
  t926 = extract<39:32>(v15047)
  t927 = extract<31:24>(v15047)
  t928 = extract<23:16>(v15047)
  t929 = extract<15:8>(v15047)
  t930 = extract<63:56>(v15111)
  t931 = extract<55:48>(v15111)
  t932 = extract<47:40>(v15111)
  t933 = extract<39:32>(v15111)
  t934 = extract<31:24>(v15111)
  t935 = extract<23:16>(v15111)
  t936 = extract<15:8>(v15111)
  t937 = extract<63:56>(v15134)
  t938 = extract<55:48>(v15134)
  t939 = extract<47:40>(v15134)
  t940 = extract<39:32>(v15134)
  t941 = extract<31:24>(v15134)
  t942 = extract<23:16>(v15134)
  t943 = extract<15:8>(v15134)
  t944 = extract<63:56>(v15668)
  t945 = extract<55:48>(v15668)
  t946 = extract<47:40>(v15668)
  t947 = extract<39:32>(v15668)
  t948 = extract<31:24>(v15668)
  t949 = extract<23:16>(v15668)
  t950 = extract<15:8>(v15668)
  t951 = extract<63:56>((v15111 - v15130))
  t952 = extract<55:48>((v15111 - v15130))
  t953 = extract<47:40>((v15111 - v15130))
  t954 = extract<39:32>((v15111 - v15130))
  t955 = extract<31:24>((v15111 - v15130))
  t956 = extract<23:16>((v15111 - v15130))
  t957 = extract<15:8>((v15111 - v15130))
  t958 = extract<63:56>(v15914)
  t959 = extract<55:48>(v15914)
  t960 = extract<47:40>(v15914)
  t961 = extract<39:32>(v15914)
  t962 = extract<31:24>(v15914)
  t963 = extract<23:16>(v15914)
  t964 = extract<15:8>(v15914)
  t965 = extract<63:56>(v15931)
  t966 = extract<55:48>(v15931)
  t967 = extract<47:40>(v15931)
  t968 = extract<39:32>(v15931)
  t969 = extract<31:24>(v15931)
  t970 = extract<23:16>(v15931)
  t971 = extract<15:8>(v15931)
  t972 = extract<63:56>(v15964)
  t973 = extract<55:48>(v15964)
  t974 = extract<47:40>(v15964)
  t975 = extract<39:32>(v15964)
  t976 = extract<31:24>(v15964)
  t977 = extract<23:16>(v15964)
  t978 = extract<15:8>(v15964)
  t979 = extract<63:56>(v16001)
  t980 = extract<55:48>(v16001)
  t981 = extract<47:40>(v16001)
  t982 = extract<39:32>(v16001)
  t983 = extract<31:24>(v16001)
  t984 = extract<23:16>(v16001)
  t985 = extract<15:8>(v16001)
  t986 = extract<63:56>(v16103)
  t987 = extract<55:48>(v16103)
  t988 = extract<47:40>(v16103)
  t989 = extract<39:32>(v16103)
  t990 = extract<31:24>(v16103)
  t991 = extract<23:16>(v16103)
  t992 = extract<15:8>(v16103)
  t993 = extract<63:56>(v16116)
  t994 = extract<55:48>(v16116)
  t995 = extract<47:40>(v16116)
  t996 = extract<39:32>(v16116)
  t997 = extract<31:24>(v16116)
  t998 = extract<23:16>(v16116)
  t999 = extract<15:8>(v16116)
  t1000 = extract<63:56>(v16129)
  t1001 = extract<55:48>(v16129)
  t1002 = extract<47:40>(v16129)
  t1003 = extract<39:32>(v16129)
  t1004 = extract<31:24>(v16129)
  t1005 = extract<23:16>(v16129)
  t1006 = extract<15:8>(v16129)
  t1007 = extract<63:56>(v16150)
  t1008 = extract<55:48>(v16150)
  t1009 = extract<47:40>(v16150)
  t1010 = extract<39:32>(v16150)
  t1011 = extract<31:24>(v16150)
  t1012 = extract<23:16>(v16150)
  t1013 = extract<15:8>(v16150)
  t1014 = (0x10d59c61 & extract<31:0>(v16177))
  t1015 = (v15992 - v15985)
  t1016 = ((0x86ace30 + extract<31:0>(v16001)) + zext<?>(v16232))
  t1017 = extract<63:56>(v16247)
  t1018 = extract<55:48>(v16247)
  t1019 = extract<47:40>(v16247)
  t1020 = extract<39:32>(v16247)
  t1021 = extract<31:24>(v16247)
  t1022 = extract<23:16>(v16247)
  t1023 = extract<15:8>(v16247)
  t1024 = (v15992 - v16270)
  t1025 = (v16238 - (v16222 + zext<?>(v16279)))
  t1026 = extract<63:56>(v16371)
  t1027 = extract<55:48>(v16371)
  t1028 = extract<47:40>(v16371)
  t1029 = extract<39:32>(v16371)
  t1030 = extract<31:24>(v16371)
  t1031 = extract<23:16>(v16371)
  t1032 = extract<15:8>(v16371)
  t1033 = extract<63:56>(v16390)
  t1034 = extract<55:48>(v16390)
  t1035 = extract<47:40>(v16390)
  t1036 = extract<39:32>(v16390)
  t1037 = extract<31:24>(v16390)
  t1038 = extract<23:16>(v16390)
  t1039 = extract<15:8>(v16390)
  t1040 = extract<63:56>(v16513)
  t1041 = extract<55:48>(v16513)
  t1042 = extract<47:40>(v16513)
  t1043 = extract<39:32>(v16513)
  t1044 = extract<31:24>(v16513)
  t1045 = extract<23:16>(v16513)
  t1046 = extract<15:8>(v16513)
  t1047 = extract<7:0>(v16780)
  t1048 = (0x2 * extract<7:0>(v16780))
  t1049 = (0x3 * extract<7:0>(v16780))
  t1050 = (0x4 * extract<7:0>(v16780))
  t1051 = (0x5 * extract<7:0>(v16780))
  t1052 = (0x6 * extract<7:0>(v16780))
  t1053 = (0x7 * extract<7:0>(v16780))
  t1054 = (0x8 * extract<7:0>(v16780))
  t1055 = (0x9 * extract<7:0>(v16780))
  t1056 = (0xa * extract<7:0>(v16780))
  t1057 = (0xb * extract<7:0>(v16780))
  t1058 = (0xc * extract<7:0>(v16780))
  t1059 = (0xd * extract<7:0>(v16780))
  t1060 = (0xe * extract<7:0>(v16780))
  t1061 = (0xf * extract<7:0>(v16780))
  t1062 = (0x10 * extract<7:0>(v16780))
  t1063 = (0x11 * extract<7:0>(v16780))
  t1064 = (0x12 * extract<7:0>(v16780))
  t1065 = (0x13 * extract<7:0>(v16780))
  t1066 = (0x14 * extract<7:0>(v16780))
  t1067 = (0x15 * extract<7:0>(v16780))
  t1068 = (0x16 * extract<7:0>(v16780))
  t1069 = (0x17 * extract<7:0>(v16780))
  t1070 = (0x18 * extract<7:0>(v16780))
  t1071 = (0x19 * extract<7:0>(v16780))
  t1072 = (0x1a * extract<7:0>(v16780))
  t1073 = (0x1b * extract<7:0>(v16780))
  t1074 = (0x1c * extract<7:0>(v16780))
  t1075 = (0x1d * extract<7:0>(v16780))
  t1076 = (0x1e * extract<7:0>(v16780))
  t1077 = (0x1f * extract<7:0>(v16780))
  t1078 = (0x20 * extract<7:0>(v16780))
  t1079 = (0x21 * extract<7:0>(v16780))
  t1080 = (0x22 * extract<7:0>(v16780))
  t1081 = (0x23 * extract<7:0>(v16780))
  t1082 = (0x24 * extract<7:0>(v16780))
  t1083 = (0x25 * extract<7:0>(v16780))
  t1084 = (0x26 * extract<7:0>(v16780))
  t1085 = (0x27 * extract<7:0>(v16780))
  t1086 = (0x28 * extract<7:0>(v16780))
  t1087 = (0x29 * extract<7:0>(v16780))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808e1c6f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18067d4ce: mov rbp, rsp
    rbp = v2770;

    // 0x18067d4d8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18067d4e3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18067d4ef: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18067d4fb: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18067d507: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18067d537: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18067d549: mov rcx, r13
    rcx = v2900;

    // 0x18067d55c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18067d568: imul rdx, rsi
    rdx = v2920;

    // 0x18067d579: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18067d588: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18067d5a6: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18067d5b5: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18067d5dc: mov rsi, r10
    rsi = v3039;

    // 0x18067d5df: xor rsi, rdx
    rsi = v3041;

    // 0x18067d5e6: mov rcx, rsi
    rcx = v3052;

    // 0x18067d5ed: mov rax, rsi
    rax = v3052;

    // 0x18067d604: mov r9, r10
    r9 = v3039;

    // 0x18067d607: xor r9, rdi
    r9 = v3088;

    // 0x18067d60e: mov rcx, r9
    rcx = v3099;

    // 0x18067d615: mov rsi, r9
    rsi = v3099;

    // 0x18067d637: mov rdi, r10
    rdi = v3039;

    // 0x18067d63a: xor rdi, rdx
    rdi = v3150;

    // 0x18067d641: mov rcx, rdi
    rcx = v3161;

    // 0x18067d648: mov r9, rdi
    r9 = v3161;

    // 0x18067d683: mov rdi, r10
    rdi = v3039;

    // 0x18067d686: xor rdi, rsi
    rdi = v3233;

    // 0x18067d68d: mov rcx, rdi
    rcx = v3244;

    // 0x18067d694: mov r9, rdi
    r9 = v3244;

    // 0x18067d6e7: mov r8, r10
    r8 = v3039;

    // 0x18067d6ea: mov r11, r10
    r11 = v3039;

    // 0x18067d6f5: mov rcx, r10
    rcx = v3039;

    // 0x18067d778: mov rsi, r8
    rsi = v3351;

    // 0x18067d77b: mov r11, r8
    r11 = v3351;

    // 0x18067d7a3: imul rdx, rcx
    rdx = v3651;

    // 0x18067d7aa: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2896;

    // 0x18067d7b7: imul rax, qword ptr [rbp - 0x18]
    rax = v3706;

    // 0x18067d7d7: mov r13, qword ptr [rbp - 0x78]
    r13 = v2844;

    // 0x18067d7f8: mov rsi, rcx
    rsi = v3795;

    // 0x18067d7fb: mov r9, rcx
    r9 = v3795;

    // 0x18067d7fe: xor rsi, rdx
    rsi = v3797;

    // 0x18067d805: mov rcx, rsi
    rcx = v3810;

    // 0x18067d80c: mov r8, rsi
    r8 = v3810;

    // 0x18067d82a: mov r10, r8
    r10 = v3856;

    // 0x18067d837: mov rsi, r9
    rsi = v3801;

    // 0x18067d83a: xor rsi, rdx
    rsi = v3862;

    // 0x18067d841: mov rcx, rsi
    rcx = v3873;

    // 0x18067d848: mov rax, rsi
    rax = v3873;

    // 0x18067d866: mov rsi, r9
    rsi = v3801;

    // 0x18067d870: xor rsi, rdx
    rsi = v3920;

    // 0x18067d877: mov rcx, rsi
    rcx = v3942;

    // 0x18067d87e: mov r8, rsi
    r8 = v3942;

    // 0x18067d8cf: mov rsi, r9
    rsi = v3801;

    // 0x18067d8d2: xor rsi, rdx
    rsi = v4044;

    // 0x18067d8d9: mov rcx, rsi
    rcx = v4055;

    // 0x18067d8e0: mov r8, rsi
    r8 = v4055;

    // 0x18067d919: mov rsi, rdx
    rsi = v4120;

    // 0x18067d948: add rbx, r14
    rbx = v4020;

    // 0x18067d94b: mov rax, qword ptr [rbp - 0x18]
    rax = v2883;

    // 0x18067d94f: imul rbx, rax
    rbx = v4182;

    // 0x18067d95e: add rdx, r14
    rdx = v4020;

    // 0x18067d961: imul rdx, rax
    rdx = v4211;

    // 0x18067d978: mov rax, rcx
    rax = v4114;

    // 0x18067d97b: mov rdi, rcx
    rdi = v4114;

    // 0x18067d989: mov rsi, rax
    rsi = v4260;

    // 0x18067d9a4: mov rdx, rcx
    rdx = v4299;

    // 0x18067d9ae: mov rdx, rdi
    rdx = v4247;

    // 0x18067d9f5: mov r15, r11
    r15 = v3626;

    // 0x18067da04: mov rcx, qword ptr [rbp - 8]
    rcx = v3375;

    // 0x18067da10: mov rax, qword ptr [rbp - 0x38]
    rax = v3397;

    // 0x18067da25: mov rax, qword ptr [rbp - 0x88]
    rax = v3417;

    // 0x18067da2f: mov rcx, rax
    rcx = v4529;

    // 0x18067da37: mov rdi, rcx
    rdi = v4536;

    // 0x18067da9b: mov rdi, r10
    rdi = v4706;

    // 0x18067db1e: mov r15, rdi
    r15 = v4716;

    // 0x18067db28: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4637;

    // 0x18067db39: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4753;

    // 0x18067db4e: mov r8, qword ptr [rbp - 0x48]
    r8 = v4902;

    // 0x18067db7b: mov r8, qword ptr [rbp - 8]
    r8 = v4464;

    // 0x18067db9b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4663;

    // 0x18067dbba: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4718;

    // 0x18067dc08: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4791;

    // 0x18067dc1a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4753;

    // 0x18067dc5f: mov r11, qword ptr [rbp - 0x10]
    r11 = v3355;

    // 0x18067dc70: mov r8, qword ptr [rbp - 0x28]
    r8 = v5124;

    // 0x18067dca2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4484;

    // 0x18067dca9: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4588;

    // 0x18067dcb9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3417;

    // 0x18067dcc5: mov r9, rdx
    r9 = v5570;

    // 0x18067dccf: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4536;

    // 0x18067dce0: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4656;

    // 0x18067dd03: mov rdi, rdx
    rdi = v5648;

    // 0x18067dd34: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3397;

    // 0x18067dd6e: mov rax, qword ptr [rbp - 0x98]
    rax = v5015;

    // 0x18067dd79: or r12, rax
    r12 = v5857;

    // 0x18067dd8d: or r12, r15
    r12 = v5871;

    // 0x18067dd9a: mov rsi, r12
    rsi = v5887;

    // 0x18067dd9d: xor rsi, rdx
    rsi = v5894;

    // 0x18067dda4: mov rcx, rsi
    rcx = v5905;

    // 0x18067ddab: mov rax, rsi
    rax = v5905;

    // 0x18067ddc2: mov r8, r12
    r8 = v5887;

    // 0x18067ddc5: xor r8, rdi
    r8 = v5941;

    // 0x18067ddcc: mov rcx, r8
    rcx = v5952;

    // 0x18067ddd3: mov rsi, r8
    rsi = v5952;

    // 0x18067ddf5: mov rdi, r12
    rdi = v5887;

    // 0x18067ddf8: xor rdi, rdx
    rdi = v6003;

    // 0x18067ddff: mov rcx, rdi
    rcx = v6014;

    // 0x18067de06: mov r8, rdi
    r8 = v6014;

    // 0x18067de41: xor r12, rsi
    r12 = v6086;

    // 0x18067de48: mov rcx, r12
    rcx = v6095;

    // 0x18067de4f: mov rdi, r12
    rdi = v6095;

    // 0x18067de80: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2844;

    // 0x18067de87: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3757;

    // 0x18067deb0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3689;

    // 0x18067debb: imul rax, rcx
    rax = v6236;

    // 0x18067debf: mov r9, qword ptr [rbp - 0x20]
    r9 = v4127;

    // 0x18067dec7: add r13, rcx
    r13 = v6236;

    // 0x18067dede: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3311;

    // 0x18067df12: mov rcx, rsi
    rcx = v6227;

    // 0x18067df15: mov r15, rsi
    r15 = v6227;

    // 0x18067df18: imul rcx, rax
    rcx = v6302;

    // 0x18067df20: add rdx, rax
    rdx = v6302;

    // 0x18067df26: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2896;

    // 0x18067df33: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2883;

    // 0x18067df3b: add r10, rdx
    r10 = v6375;

    // 0x18067dfbd: mov rsi, rdx
    rsi = v6519;

    // 0x18067dfe1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4020;

    // 0x18067dfe8: add r10, rcx
    r10 = v6560;

    // 0x18067dfef: add r12, rcx
    r12 = v6560;

    // 0x18067dff6: add rsi, rcx
    rsi = v6560;

    // 0x18067dff9: mov r14, rsi
    r14 = v6586;

    // 0x18067e000: add rdx, rcx
    rdx = v6560;

    // 0x18067e003: mov r11, rdx
    r11 = v6600;

    // 0x18067e010: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2985;

    // 0x18067e017: mov rdx, r8
    rdx = v6612;

    // 0x18067e01a: xor rdx, rax
    rdx = t1;

    // 0x18067e01d: imul rdx, rax
    rdx = t2;

    // 0x18067e021: mov rcx, rdx
    rcx = v6623;

    // 0x18067e024: shr rcx, 0x3c
    rcx = t3;

    // 0x18067e028: mov r9, rdx
    r9 = v6623;

    // 0x18067e02b: shr r9, 0x20
    r9 = t4;

    // 0x18067e02f: shr r9, cl
    r9 = t5;

    // 0x18067e032: xor r9, rdx
    r9 = t6;

    // 0x18067e03f: mov rdi, r8
    rdi = v6612;

    // 0x18067e042: xor rdi, rsi
    rdi = t7;

    // 0x18067e045: imul rdi, rsi
    rdi = t8;

    // 0x18067e049: mov rcx, rdi
    rcx = v6670;

    // 0x18067e04c: shr rcx, 0x3c
    rcx = t9;

    // 0x18067e050: mov rdx, rdi
    rdx = v6670;

    // 0x18067e053: shr rdx, 0x20
    rdx = t10;

    // 0x18067e057: shr rdx, cl
    rdx = t11;

    // 0x18067e05a: imul r9, rax
    r9 = t12;

    // 0x18067e05e: xor rdx, rdi
    rdx = t13;

    // 0x18067e061: imul rdx, rsi
    rdx = t14;

    // 0x18067e065: xor rdx, r9
    rdx = t15;

    // 0x18067e072: mov rsi, r8
    rsi = v6612;

    // 0x18067e075: xor rsi, rax
    rsi = t16;

    // 0x18067e078: imul rsi, rax
    rsi = t17;

    // 0x18067e07c: mov rcx, rsi
    rcx = v6732;

    // 0x18067e07f: shr rcx, 0x3c
    rcx = t18;

    // 0x18067e083: mov rdi, rsi
    rdi = v6732;

    // 0x18067e086: shr rdi, 0x20
    rdi = t19;

    // 0x18067e08a: shr rdi, cl
    rdi = t20;

    // 0x18067e097: xor rcx, rdx
    rcx = t21;

    // 0x18067e09a: mov rdx, rcx
    rdx = v6763;

    // 0x18067e0a4: xor rdi, rsi
    rdi = t22;

    // 0x18067e0a7: imul rdi, rax
    rdi = t23;

    // 0x18067e0ab: xor rdi, r9
    rdi = t24;

    // 0x18067e0b8: xor rcx, rdi
    rcx = t25;

    // 0x18067e0c3: imul r10, rbx
    r10 = v6562;

    // 0x18067e0ce: imul r12, rbx
    r12 = v6574;

    // 0x18067e0d2: imul r14, rbx
    r14 = v6594;

    // 0x18067e0dd: imul r11, rbx
    r11 = v6608;

    // 0x18067e0f2: mov r11, r15
    r11 = v6339;

    // 0x18067e0f5: imul r11, rax
    r11 = v6874;

    // 0x18067e0fb: or rcx, rdx
    rcx = t26;

    // 0x18067e0fe: sete al
    rax = t27;

    // 0x18067e10b: mov rsi, r8
    rsi = v6612;

    // 0x18067e10e: xor rsi, rdx
    rsi = t28;

    // 0x18067e111: imul rsi, rdx
    rsi = t29;

    // 0x18067e115: mov rcx, rsi
    rcx = v6909;

    // 0x18067e118: shr rcx, 0x3c
    rcx = t30;

    // 0x18067e11c: mov rbx, rsi
    rbx = v6909;

    // 0x18067e11f: shr rbx, 0x20
    rbx = t31;

    // 0x18067e123: shr rbx, cl
    rbx = t32;

    // 0x18067e126: xor rbx, rsi
    rbx = t33;

    // 0x18067e129: imul rbx, rdx
    rbx = t34;

    // 0x18067e12d: xor rbx, r9
    rbx = t35;

    // 0x18067e13a: xor rcx, rbx
    rcx = t36;

    // 0x18067e14a: sete r15b
    r15 = t37;

    // 0x18067e14e: and r15d, eax
    r15 = t38;

    // 0x18067e15f: mov rsi, r8
    rsi = v6612;

    // 0x18067e162: xor rsi, rdx
    rsi = t39;

    // 0x18067e165: imul rsi, rdx
    rsi = t40;

    // 0x18067e169: mov rcx, rsi
    rcx = v7010;

    // 0x18067e16c: shr rcx, 0x3c
    rcx = t41;

    // 0x18067e170: mov rax, rsi
    rax = v7010;

    // 0x18067e173: shr rax, 0x20
    rax = t42;

    // 0x18067e177: shr rax, cl
    rax = t43;

    // 0x18067e17a: xor rax, rsi
    rax = t44;

    // 0x18067e17d: imul rax, rdx
    rax = t45;

    // 0x18067e181: xor rax, r9
    rax = t46;

    // 0x18067e18b: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4192;

    // 0x18067e1a1: mov rbx, r14
    rbx = v7061;

    // 0x18067e1a4: xor rbx, rsi
    rbx = v7063;

    // 0x18067e1ab: mov rcx, rbx
    rcx = v7074;

    // 0x18067e1b2: mov rdx, rbx
    rdx = v7074;

    // 0x18067e1c6: add r10, rax
    r10 = t47;

    // 0x18067e1da: mov rbx, r14
    rbx = v7061;

    // 0x18067e1dd: xor rbx, rsi
    rbx = v7124;

    // 0x18067e1e4: mov rcx, rbx
    rcx = v7135;

    // 0x18067e1eb: mov rdi, rbx
    rdi = v7135;

    // 0x18067e216: mov rax, r14
    rax = v7061;

    // 0x18067e219: xor rax, rdx
    rax = v7191;

    // 0x18067e220: mov rcx, rax
    rcx = v7202;

    // 0x18067e227: mov rsi, rax
    rsi = v7202;

    // 0x18067e25b: imul rsi, qword ptr [rbp - 0x80]
    rsi = v7262;

    // 0x18067e260: add r10, rsi
    r10 = t48;

    // 0x18067e263: imul r10, r15
    r10 = t49;

    // 0x18067e267: mov r15, qword ptr [rbp - 0x18]
    r15 = v2883;

    // 0x18067e271: sub rsi, r10
    rsi = t50;

    // 0x18067e27e: add r8, rsi
    r8 = t51;

    // 0x18067e288: imul r8, rcx
    r8 = v7301;

    // 0x18067e2a0: mov rdx, r14
    rdx = v7061;

    // 0x18067e2a3: xor rdx, r9
    rdx = v7335;

    // 0x18067e2aa: mov rcx, rdx
    rcx = v7357;

    // 0x18067e2b1: mov rax, rdx
    rax = v7357;

    // 0x18067e2d7: mov rax, qword ptr [rbp - 0xc8]
    rax = v4219;

    // 0x18067e300: mov r13, rdx
    r13 = v7454;

    // 0x18067e30d: xor r14, rax
    r14 = v7458;

    // 0x18067e314: mov rcx, r14
    rcx = v7467;

    // 0x18067e31b: mov r9, r14
    r9 = v7467;

    // 0x18067e339: add r9, rsi
    r9 = t52;

    // 0x18067e33c: sub r9, r8
    r9 = t53;

    // 0x18067e349: add rax, r9
    rax = t54;

    // 0x18067e34c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4127;

    // 0x18067e361: mov r9, qword ptr [rbp - 0x150]
    r9 = v3801;

    // 0x18067e368: xor r9, rdx
    r9 = v7580;

    // 0x18067e36f: mov rcx, r9
    rcx = v7591;

    // 0x18067e376: mov rdi, r9
    rdi = v7591;

    // 0x18067e38e: add rdi, rsi
    rdi = t55;

    // 0x18067e395: sub rdi, r8
    rdi = t56;

    // 0x18067e398: sub rdi, rax
    rdi = v7650;

    // 0x18067e3a5: add rcx, rdi
    rcx = t57;

    // 0x18067e3af: add r11, r10
    r11 = t58;

    // 0x18067e3b2: add r11, r8
    r11 = t59;

    // 0x18067e3b5: add r11, rax
    r11 = v7692;

    // 0x18067e3c2: add rax, r11
    rax = t60;

    // 0x18067e3c9: add rax, rcx
    rax = v7710;

    // 0x18067e3d5: mov r8, qword ptr [rbp - 8]
    r8 = v7441;

    // 0x18067e3f5: mov r9, r8
    r9 = v7743;

    // 0x18067e40e: mov rdi, r8
    rdi = v7828;

    // 0x18067e415: or rcx, rdi
    rcx = v7838;

    // 0x18067e43c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6389;

    // 0x18067e44e: mov rax, qword ptr [rbp - 0x98]
    rax = v6825;

    // 0x18067e45d: mov rax, qword ptr [rbp - 0x10]
    rax = v6481;

    // 0x18067e488: or rcx, rdi
    rcx = v7977;

    // 0x18067e48b: mov rax, qword ptr [rbp - 0x100]
    rax = v4114;

    // 0x18067e4bb: mov rax, qword ptr [rbp - 0xa0]
    rax = v6844;

    // 0x18067e4d4: mov rdi, r8
    rdi = v8098;

    // 0x18067e4db: or rdx, rdi
    rdx = v8108;

    // 0x18067e4fc: mov rax, qword ptr [rbp - 0x28]
    rax = v7061;

    // 0x18067e500: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6859;

    // 0x18067e526: mov rbx, r15
    rbx = v7984;

    // 0x18067e529: or rdx, rdi
    rdx = v8215;

    // 0x18067e52c: sub rdx, rcx
    rdx = v8231;

    // 0x18067e52f: mov r11, qword ptr [rbp - 0x50]
    r11 = v6214;

    // 0x18067e53b: mov rdi, qword ptr [rbp - 0x168]
    rdi = v2818;

    // 0x18067e542: sub rdi, r8
    rdi = v8254;

    // 0x18067e545: mov rsi, rdi
    rsi = v8256;

    // 0x18067e548: mov r10, rdi
    r10 = v8256;

    // 0x18067e54b: mov r15, qword ptr [rbp - 0x80]
    r15 = v3689;

    // 0x18067e54f: imul rsi, r15
    rsi = v8264;

    // 0x18067e553: lea rdi, [rdx + rsi]
    rdi = v8270;

    // 0x18067e557: neg rdi
    rdi = t61;

    // 0x18067e55a: mov r14, qword ptr [rbp - 0x30]
    r14 = v6981;

    // 0x18067e55e: imul rdi, r14
    rdi = t62;

    // 0x18067e562: sub r10, rsi
    r10 = t63;

    // 0x18067e565: sub r10, rdi
    r10 = t64;

    // 0x18067e568: mov r9, qword ptr [rbp - 0x178]
    r9 = v2805;

    // 0x18067e56f: sub r9, r8
    r9 = v8306;

    // 0x18067e572: sub r9, rsi
    r9 = t65;

    // 0x18067e575: add rsi, rcx
    rsi = v8270;

    // 0x18067e578: add rsi, rdx
    rsi = v8324;

    // 0x18067e57b: mov rax, qword ptr [rbp - 0x38]
    rax = v7309;

    // 0x18067e57f: imul r10, rax
    r10 = v8298;

    // 0x18067e583: sub r9, r10
    r9 = t66;

    // 0x18067e586: sub r9, rdi
    r9 = t67;

    // 0x18067e589: add rsi, rdi
    rsi = t68;

    // 0x18067e58c: add rsi, r10
    rsi = t69;

    // 0x18067e58f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7498;

    // 0x18067e593: or rcx, qword ptr [rbp - 0x20]
    rcx = v7562;

    // 0x18067e59b: mov r8, rcx
    r8 = v8380;

    // 0x18067e5a2: add rsi, r9
    rsi = v8370;

    // 0x18067e5a5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6958;

    // 0x18067e5ac: or rdx, qword ptr [rbp - 0xc0]
    rdx = t70;

    // 0x18067e5b3: mov rdi, qword ptr [rbp - 0x170]
    rdi = v2928;

    // 0x18067e5ba: sub rdi, r13
    rdi = v8421;

    // 0x18067e5bf: or rdx, qword ptr [rbp - 0x48]
    rdx = t71;

    // 0x18067e5c3: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x18067e5ca: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7722;

    // 0x18067e5d7: mov rdx, r12
    rdx = v8445;

    // 0x18067e5da: setne cl
    rcx = t72;

    // 0x18067e5dd: and ecx, r15d
    rcx = t73;

    // 0x18067e5e0: or rcx, rax
    rcx = t74;

    // 0x18067e5e3: mov r12, rax
    r12 = v8340;

    // 0x18067e5e6: imul rcx, rdi
    rcx = t75;

    // 0x18067e5ea: mov rsi, qword ptr [rbp - 8]
    rsi = v7441;

    // 0x18067e5ee: sub rsi, r13
    rsi = v8496;

    // 0x18067e5f1: sub rsi, rcx
    rsi = t76;

    // 0x18067e5f4: add rcx, r13
    rcx = v8492;

    // 0x18067e5fb: add rsi, rcx
    rsi = v8514;

    // 0x18067e602: mov rax, qword ptr [rbp - 0xe0]
    rax = v4656;

    // 0x18067e609: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5590;

    // 0x18067e625: mov r8, qword ptr [rbp - 0x88]
    r8 = v5627;

    // 0x18067e62f: mov rdi, r8
    rdi = v8587;

    // 0x18067e636: or rsi, rdi
    rsi = v8561;

    // 0x18067e652: or rsi, rdi
    rsi = v8642;

    // 0x18067e655: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5704;

    // 0x18067e65d: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5658;

    // 0x18067e661: or rbx, rcx
    rbx = v8672;

    // 0x18067e671: mov rax, qword ptr [rbp - 0x60]
    rax = v5804;

    // 0x18067e679: or rbx, rax
    rbx = v8683;

    // 0x18067e67c: mov rdi, rsi
    rdi = v8656;

    // 0x18067e685: mov rdx, r11
    rdx = v8246;

    // 0x18067e688: imul rbx, r11
    rbx = v8716;

    // 0x18067e68c: mov r9, rdi
    r9 = v8708;

    // 0x18067e692: mov r11, qword ptr [rbp - 0x180]
    r11 = v2972;

    // 0x18067e699: add r11, r9
    r11 = t77;

    // 0x18067e69c: mov rcx, r15
    rcx = v8268;

    // 0x18067e69f: imul rcx, r11
    rcx = v8742;

    // 0x18067e6a3: lea r8, [rbx + rcx]
    r8 = t78;

    // 0x18067e6a7: neg r8
    r8 = t79;

    // 0x18067e6aa: imul r8, r14
    r8 = t80;

    // 0x18067e6ae: sub r11, rcx
    r11 = t81;

    // 0x18067e6b1: sub r11, r8
    r11 = t82;

    // 0x18067e6be: mov rax, qword ptr [rbp - 0x78]
    rax = v2844;

    // 0x18067e6c8: imul r11, r12
    r11 = v8778;

    // 0x18067e6cc: sub r10, rcx
    r10 = t83;

    // 0x18067e6cf: sub r10, r11
    r10 = t84;

    // 0x18067e6d2: sub r10, r8
    r10 = t85;

    // 0x18067e6df: add r9, r10
    r9 = t86;

    // 0x18067e6e2: add rcx, rsi
    rcx = t87;

    // 0x18067e6e5: add rcx, rbx
    rcx = t88;

    // 0x18067e6e8: add rcx, r8
    rcx = t89;

    // 0x18067e6eb: add rcx, r11
    rcx = t90;

    // 0x18067e6f3: add rcx, r9
    rcx = v8867;

    // 0x18067e6f6: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x18067e71a: mov r8, qword ptr [rbp - 8]
    r8 = v7441;

    // 0x18067e721: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4114;

    // 0x18067e72b: sub rbx, r8
    rbx = v8937;

    // 0x18067e732: mov rax, rdx
    rax = v8724;

    // 0x18067e735: mov rdx, r8
    rdx = v8928;

    // 0x18067e738: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2985;

    // 0x18067e73f: sub r11, r8
    r11 = v8960;

    // 0x18067e742: sub r11, rbx
    r11 = v8962;

    // 0x18067e745: mov r8, r15
    r8 = v8268;

    // 0x18067e748: imul r8, r11
    r8 = v8970;

    // 0x18067e74c: lea r9, [rbx + r8]
    r9 = v8980;

    // 0x18067e750: neg r9
    r9 = t91;

    // 0x18067e753: imul r9, r14
    r9 = t92;

    // 0x18067e757: sub r11, r8
    r11 = t93;

    // 0x18067e75a: sub r11, r9
    r11 = t94;

    // 0x18067e771: mov r10, rcx
    r10 = v9024;

    // 0x18067e774: sub r10, rdx
    r10 = v9032;

    // 0x18067e777: sub r10, r8
    r10 = t95;

    // 0x18067e77a: add r8, rdx
    r8 = v8980;

    // 0x18067e77d: mov r14, qword ptr [rbp - 0x38]
    r14 = v7309;

    // 0x18067e781: imul r11, r14
    r11 = v9006;

    // 0x18067e785: sub r10, r11
    r10 = t96;

    // 0x18067e788: sub r10, rbx
    r10 = v9064;

    // 0x18067e78b: add r8, rbx
    r8 = v9050;

    // 0x18067e78e: sub r10, r9
    r10 = t97;

    // 0x18067e791: add r8, r9
    r8 = t98;

    // 0x18067e794: add r8, r11
    r8 = t99;

    // 0x18067e797: mov r15, qword ptr [rbp - 0x10]
    r15 = v8380;

    // 0x18067e79f: add r8, r10
    r8 = v9104;

    // 0x18067e7aa: mov r8, qword ptr [rbp - 0x188]
    r8 = v2998;

    // 0x18067e7b8: add rcx, r8
    rcx = v9137;

    // 0x18067e7c3: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3011;

    // 0x18067e7ca: sub r13, rcx
    r13 = t100;

    // 0x18067e7d1: add r13, rcx
    r13 = v9170;

    // 0x18067e7dc: mov r10, qword ptr [rbp - 0x160]
    r10 = v3626;

    // 0x18067e7e6: imul r10, rax
    r10 = v9205;

    // 0x18067e7fc: mov rax, qword ptr [rbp - 0x80]
    rax = v3689;

    // 0x18067e80a: imul rdx, rax
    rdx = v9231;

    // 0x18067e80e: imul r11, rax
    r11 = v9221;

    // 0x18067e815: mov r9, qword ptr [rbp - 0x110]
    r9 = v3024;

    // 0x18067e81c: add r9, rdi
    r9 = v9241;

    // 0x18067e823: lea rcx, [r10 + rax]
    rcx = v9213;

    // 0x18067e82a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6981;

    // 0x18067e82e: imul rcx, rbx
    rcx = t101;

    // 0x18067e832: sub r9, rax
    r9 = v9251;

    // 0x18067e835: sub r9, rcx
    r9 = t102;

    // 0x18067e838: add rdi, qword ptr [rbp - 0x28]
    rdi = v7061;

    // 0x18067e83c: imul r9, r14
    r9 = v9287;

    // 0x18067e840: sub rdi, rax
    rdi = v9295;

    // 0x18067e843: sub rdi, r9
    rdi = t103;

    // 0x18067e846: sub rdi, rcx
    rdi = t104;

    // 0x18067e84d: add rax, rsi
    rax = v8656;

    // 0x18067e853: add rax, rcx
    rax = v9275;

    // 0x18067e856: add rax, r9
    rax = t105;

    // 0x18067e859: add rax, rdi
    rax = v9359;

    // 0x18067e87f: imul rcx, r14
    rcx = v9396;

    // 0x18067e895: mov r8, rdx
    r8 = v9421;

    // 0x18067e8a2: mov rsi, r11
    rsi = v9237;

    // 0x18067e8a8: imul rax, rbx
    rax = t106;

    // 0x18067e8ac: sub rsi, rax
    rsi = t107;

    // 0x18067e8b9: add rcx, rsi
    rcx = t108;

    // 0x18067e8bc: imul rcx, r14
    rcx = v9457;

    // 0x18067e8c0: sub rsi, rcx
    rsi = t109;

    // 0x18067e8cd: add rdx, rsi
    rdx = t110;

    // 0x18067e8d5: sub rsi, rdx
    rsi = v9469;

    // 0x18067e8d8: mov rdi, rsi
    rdi = v9491;

    // 0x18067e8e5: add rsi, rdi
    rsi = t111;

    // 0x18067e8ed: add rax, r8
    rax = t112;

    // 0x18067e8f0: add rax, rcx
    rax = t113;

    // 0x18067e8f3: add rax, rdx
    rax = v9523;

    // 0x18067e8f6: add rax, rsi
    rax = v9531;

    // 0x18067e8f9: add rax, qword ptr [rbp - 0x18]
    rax = t114;

    // 0x18067e907: add rcx, rax
    rcx = t115;

    // 0x18067e911: pop rbp
    rbp = v2057;

    // 0x180abcb89: mov rbp, rsp
    rbp = v9578;

    // 0x180abcb93: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180abcb98: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180abcba0: mov r14, qword ptr [r12 + 0x198]
    r14 = v9402;

    // 0x180abcbd8: mov rdi, rcx
    rdi = v9646;

    // 0x180abcbe6: mov rax, rdx
    rax = v9602;

    // 0x180abcc04: imul rdx, rdi
    rdx = v9705;

    // 0x180abcc3b: mov r10, rsi
    r10 = v9600;

    // 0x180abcc3e: xor r10, rdi
    r10 = t116;

    // 0x180abcc41: imul r10, rdi
    r10 = t117;

    // 0x180abcc45: mov rcx, r10
    rcx = v9777;

    // 0x180abcc48: shr rcx, 0x3c
    rcx = t118;

    // 0x180abcc4c: mov rax, r10
    rax = v9777;

    // 0x180abcc4f: shr rax, 0x20
    rax = t119;

    // 0x180abcc53: shr rax, cl
    rax = t120;

    // 0x180abcc56: xor rax, r10
    rax = t121;

    // 0x180abcc59: imul rax, rdi
    rax = t122;

    // 0x180abcc67: mov r10, rsi
    r10 = v9600;

    // 0x180abcc6a: xor r10, rdi
    r10 = t123;

    // 0x180abcc6d: imul r10, rdi
    r10 = t124;

    // 0x180abcc71: mov rcx, r10
    rcx = v9828;

    // 0x180abcc74: shr rcx, 0x3c
    rcx = t125;

    // 0x180abcc78: mov r11, r10
    r11 = v9828;

    // 0x180abcc7b: shr r11, 0x20
    r11 = t126;

    // 0x180abcc7f: shr r11, cl
    r11 = t127;

    // 0x180abcc82: xor r11, r10
    r11 = t128;

    // 0x180abcc85: imul r11, rdi
    r11 = t129;

    // 0x180abcc89: xor r11, rax
    r11 = t130;

    // 0x180abcc96: xor rdi, r11
    rdi = t131;

    // 0x180abcca3: mov r11, rsi
    r11 = v9600;

    // 0x180abcca6: xor r11, r10
    r11 = t132;

    // 0x180abcca9: imul r11, r10
    r11 = t133;

    // 0x180abccad: mov rcx, r11
    rcx = v9895;

    // 0x180abccb0: shr rcx, 0x3c
    rcx = t134;

    // 0x180abccb4: mov rbx, r11
    rbx = v9895;

    // 0x180abccb7: shr rbx, 0x20
    rbx = t135;

    // 0x180abccbb: shr rbx, cl
    rbx = t136;

    // 0x180abccbe: xor rbx, r11
    rbx = t137;

    // 0x180abccc1: imul rbx, r10
    rbx = t138;

    // 0x180abccc5: xor rbx, rax
    rbx = t139;

    // 0x180abccd6: xor rcx, rbx
    rcx = t140;

    // 0x180abccdb: or rcx, rdi
    rcx = t141;

    // 0x180abccde: sete bl
    rbx = t142;

    // 0x180abcceb: mov r10, rsi
    r10 = v9600;

    // 0x180abccee: xor r10, rdi
    r10 = t143;

    // 0x180abccf1: imul r10, rdi
    r10 = t144;

    // 0x180abccf5: mov rcx, r10
    rcx = v9989;

    // 0x180abccf8: shr rcx, 0x3c
    rcx = t145;

    // 0x180abccfc: mov r11, r10
    r11 = v9989;

    // 0x180abccff: shr r11, 0x20
    r11 = t146;

    // 0x180abcd03: shr r11, cl
    r11 = t147;

    // 0x180abcd06: xor r11, r10
    r11 = t148;

    // 0x180abcd09: imul r11, rdi
    r11 = t149;

    // 0x180abcd0d: xor r11, rax
    r11 = t150;

    // 0x180abcd1f: sete dil
    rdi = t151;

    // 0x180abcd23: mov r13, rdi
    r13 = v10053;

    // 0x180abcd26: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9367;

    // 0x180abcd38: mov r11, rcx
    r11 = v10057;

    // 0x180abcd3b: mov r15, rcx
    r15 = v10057;

    // 0x180abcd3e: xor r11, rdi
    r11 = t152;

    // 0x180abcd41: imul r11, rdi
    r11 = t153;

    // 0x180abcd45: mov rcx, r11
    rcx = v10072;

    // 0x180abcd48: shr rcx, 0x3c
    rcx = t154;

    // 0x180abcd4c: mov r10, r11
    r10 = v10072;

    // 0x180abcd4f: shr r10, 0x20
    r10 = t155;

    // 0x180abcd53: shr r10, cl
    r10 = t156;

    // 0x180abcd56: and r13d, ebx
    r13 = t157;

    // 0x180abcd5d: xor r10, r11
    r10 = t158;

    // 0x180abcd60: imul r10, rdi
    r10 = t159;

    // 0x180abcd6e: mov r11, r15
    r11 = v10063;

    // 0x180abcd71: xor r11, rdi
    r11 = t160;

    // 0x180abcd74: imul r11, rdi
    r11 = t161;

    // 0x180abcd78: mov rcx, r11
    rcx = v10142;

    // 0x180abcd7b: shr rcx, 0x3c
    rcx = t162;

    // 0x180abcd7f: mov rbx, r11
    rbx = v10142;

    // 0x180abcd82: shr rbx, 0x20
    rbx = t163;

    // 0x180abcd86: shr rbx, cl
    rbx = t164;

    // 0x180abcd89: xor rbx, r11
    rbx = t165;

    // 0x180abcd8c: imul rbx, rdi
    rbx = t166;

    // 0x180abcd90: xor r10, rbx
    r10 = t167;

    // 0x180abcd9d: xor rax, r10
    rax = t168;

    // 0x180abcdae: mov r11, r15
    r11 = v10063;

    // 0x180abcdb5: xor r11, r10
    r11 = t169;

    // 0x180abcdb8: imul r11, r10
    r11 = t170;

    // 0x180abcdbc: mov rcx, r11
    rcx = v10231;

    // 0x180abcdbf: shr rcx, 0x3c
    rcx = t171;

    // 0x180abcdc3: mov rdi, r11
    rdi = v10231;

    // 0x180abcdc6: shr rdi, 0x20
    rdi = t172;

    // 0x180abcdca: shr rdi, cl
    rdi = t173;

    // 0x180abcdcd: xor rdi, r11
    rdi = t174;

    // 0x180abcdd0: imul rdi, r10
    rdi = t175;

    // 0x180abcdd4: xor rdi, rbx
    rdi = t176;

    // 0x180abcdd7: mov r13, rbx
    r13 = v10178;

    // 0x180abcdeb: mov r11, r15
    r11 = v10063;

    // 0x180abcdee: xor r11, r10
    r11 = t177;

    // 0x180abcdf1: imul r11, r10
    r11 = t178;

    // 0x180abcdf5: mov rcx, r11
    rcx = v10302;

    // 0x180abcdf8: shr rcx, 0x3c
    rcx = t179;

    // 0x180abcdfc: mov rbx, r11
    rbx = v10302;

    // 0x180abcdff: shr rbx, 0x20
    rbx = t180;

    // 0x180abce03: shr rbx, cl
    rbx = t181;

    // 0x180abce10: xor r8, rdi
    r8 = t182;

    // 0x180abce1a: xor rbx, r11
    rbx = t183;

    // 0x180abce1d: imul rbx, r10
    rbx = t184;

    // 0x180abce21: xor rbx, r13
    rbx = t185;

    // 0x180abce30: xor r10, rbx
    r10 = t186;

    // 0x180abce33: sete al
    rax = t187;

    // 0x180abce47: mov rdi, rsi
    rdi = v9600;

    // 0x180abce4a: xor rdi, r11
    rdi = t188;

    // 0x180abce4d: imul rdi, r11
    rdi = t189;

    // 0x180abce51: mov rcx, rdi
    rcx = v10409;

    // 0x180abce54: shr rcx, 0x3c
    rcx = t190;

    // 0x180abce58: mov rbx, rdi
    rbx = v10409;

    // 0x180abce5b: shr rbx, 0x20
    rbx = t191;

    // 0x180abce5f: shr rbx, cl
    rbx = t192;

    // 0x180abce6c: mov r13, r12
    r13 = v8887;

    // 0x180abce6f: mov rax, rsi
    rax = v9600;

    // 0x180abce72: xor rax, r15
    rax = t193;

    // 0x180abce75: imul rax, r15
    rax = t194;

    // 0x180abce79: mov rcx, rax
    rcx = v10451;

    // 0x180abce7c: shr rcx, 0x3c
    rcx = t195;

    // 0x180abce80: mov r12, rax
    r12 = v10451;

    // 0x180abce83: shr r12, 0x20
    r12 = t196;

    // 0x180abce87: shr r12, cl
    r12 = t197;

    // 0x180abce8a: xor rbx, rdi
    rbx = t198;

    // 0x180abce8d: imul rbx, r11
    rbx = t199;

    // 0x180abce91: xor r12, rax
    r12 = t200;

    // 0x180abce94: imul r12, r15
    r12 = t201;

    // 0x180abce98: xor rbx, r12
    rbx = t202;

    // 0x180abcea5: xor r11, rbx
    r11 = t203;

    // 0x180abceb2: mov rbx, rsi
    rbx = v9600;

    // 0x180abceb5: xor rbx, rdi
    rbx = t204;

    // 0x180abceb8: imul rbx, rdi
    rbx = t205;

    // 0x180abcebc: mov rcx, rbx
    rcx = v10529;

    // 0x180abcebf: shr rcx, 0x3c
    rcx = t206;

    // 0x180abcec3: mov r15, rbx
    r15 = v10529;

    // 0x180abcec6: shr r15, 0x20
    r15 = t207;

    // 0x180abceca: shr r15, cl
    r15 = t208;

    // 0x180abcecd: xor r15, rbx
    r15 = t209;

    // 0x180abced0: imul r15, rdi
    r15 = t210;

    // 0x180abced4: xor r15, r12
    r15 = t211;

    // 0x180abced7: mov rax, r12
    rax = v10498;

    // 0x180abceeb: xor rbx, r15
    rbx = t212;

    // 0x180abcef8: mov r15, rsi
    r15 = v9600;

    // 0x180abcefb: xor r15, rdi
    r15 = t213;

    // 0x180abcefe: imul r15, rdi
    r15 = t214;

    // 0x180abcf02: mov rcx, r15
    rcx = v10609;

    // 0x180abcf05: shr rcx, 0x3c
    rcx = t215;

    // 0x180abcf09: mov r12, r15
    r12 = v10609;

    // 0x180abcf0c: shr r12, 0x20
    r12 = t216;

    // 0x180abcf10: shr r12, cl
    r12 = t217;

    // 0x180abcf13: or rbx, r11
    rbx = t218;

    // 0x180abcf16: xor r12, r15
    r12 = t219;

    // 0x180abcf19: imul r12, rdi
    r12 = t220;

    // 0x180abcf1d: xor r12, rax
    r12 = t221;

    // 0x180abcf2a: xor rcx, r12
    rcx = t222;

    // 0x180abcf44: or rcx, rbx
    rcx = t223;

    // 0x180abcf4c: sete cl
    rcx = t224;

    // 0x180abcf63: or rcx, rdi
    rcx = v10736;

    // 0x180abcf68: mov r12b, byte ptr [rbp - 0x38]
    r12 = t225;

    // 0x180abcf6f: or r10, qword ptr [rbp - 0x68]
    r10 = t226;

    // 0x180abcf73: or r10, r8
    r10 = t227;

    // 0x180abcf76: setne dil
    rdi = t228;

    // 0x180abcf7a: or dil, r12b
    rdi = t229;

    // 0x180abcf7d: and dil, bl
    rdi = t230;

    // 0x180abcf80: movzx edi, dil
    rdi = t231;

    // 0x180abcf84: or rdi, rcx
    rdi = v10799;

    // 0x180abcf91: imul rcx, rdi
    rcx = t232;

    // 0x180abcf9f: add rdi, rcx
    rdi = t233;

    // 0x180abcfa9: imul rdi, qword ptr [r13 + 0x178]
    rdi = t234;

    // 0x180abcfc2: imul rcx, qword ptr [rbp - 0x80]
    rcx = t235;

    // 0x180abcfc7: add rcx, qword ptr [r13 + 0x50]
    rcx = t236;

    // 0x180abcfda: mov rcx, qword ptr [r13]
    rcx = v8447;

    // 0x180abcfe5: mov rax, qword ptr [r13 + 0x38]
    rax = v8404;

    // 0x180abcff0: mov rax, qword ptr [r13 + 0x78]
    rax = v8526;

    // 0x180abcffb: mov rcx, qword ptr [r13 + 0x80]
    rcx = v8879;

    // 0x180abd009: mov rax, qword ptr [r13 + 0xa0]
    rax = v2055;

    // 0x180abd017: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x180abd025: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v9118;

    // 0x180abd033: mov rax, qword ptr [r13 + 0xf0]
    rax = v2247;

    // 0x180abd03e: mov rdi, qword ptr [r13 + 0xf8]
    rdi = v9151;

    // 0x180abd04c: mov rax, qword ptr [r13 + 0x120]
    rax = v9184;

    // 0x180abd057: mov rdi, qword ptr [r13 + 0x138]
    rdi = v2053;

    // 0x180abd085: mov r8, qword ptr [rbp - 0x28]
    r8 = v9676;

    // 0x180abd089: mov rdi, r8
    rdi = v11044;

    // 0x180abd09c: imul r10, qword ptr [rbp - 0x30]
    r10 = v11058;

    // 0x180abd0a1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9602;

    // 0x180abd0ab: lea edi, [rsi + 8]
    rdi = t237;

    // 0x180abd0b3: and edi, eax
    rdi = t238;

    // 0x180abd0b5: mov r11, rsi
    r11 = v9600;

    // 0x180abd0bf: shr r11, 0x17
    r11 = t239;

    // 0x180abd0c8: setb bl
    rbx = t240;

    // 0x180abd0cb: add r11d, ebx
    r11 = t241;

    // 0x180abd0ce: mov r10, r11
    r10 = v11139;

    // 0x180abd0d1: shl r10, 0x17
    r10 = t242;

    // 0x180abd0d5: or r10, rdi
    r10 = t243;

    // 0x180abd0d8: shr rsi, 0x2e
    rsi = t244;

    // 0x180abd0e6: sete r15b
    r15 = t245;

    // 0x180abd0ea: and r15d, ebx
    r15 = t246;

    // 0x180abd0ed: add r15d, esi
    r15 = t247;

    // 0x180abd0f0: shl r15, 0x2e
    r15 = t248;

    // 0x180abd0fe: and r10, rax
    r10 = t249;

    // 0x180abd101: or r10, r15
    r10 = t250;

    // 0x180abd135: mov rdi, rsi
    rdi = v11263;

    // 0x180abd138: sub rdi, r10
    rdi = t251;

    // 0x180abd154: mov r9, r8
    r9 = v11044;

    // 0x180abd157: mov r11, r8
    r11 = v11044;

    // 0x180abd16a: mov r13, qword ptr [rbp - 0x48]
    r13 = v9764;

    // 0x180abd16e: or r12b, r13b
    r12 = t225;

    // 0x180abd175: imul rbx, r11
    rbx = v11306;

    // 0x180abd19b: mov r8, r9
    r8 = v11292;

    // 0x180abd1ae: imul rbx, r11
    rbx = v11387;

    // 0x180abd1f1: mov r8, r9
    r8 = v11292;

    // 0x180abd204: imul rbx, r11
    rbx = v11479;

    // 0x180abd243: mov rdi, r9
    rdi = v11292;

    // 0x180abd256: imul rbx, r11
    rbx = v11560;

    // 0x180abd288: mov rbx, r10
    rbx = v11281;

    // 0x180abd29c: mov r11, rbx
    r11 = v11651;

    // 0x180abd2a3: or r11, rdi
    r11 = v11618;

    // 0x180abd2d0: add r11, rdi
    r11 = v11729;

    // 0x180abd2d3: mov rax, qword ptr [rbp - 0x30]
    rax = v9646;

    // 0x180abd2d7: imul r11, rax
    r11 = v11737;

    // 0x180abd2db: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9600;

    // 0x180abd2e2: sub rdi, rsi
    rdi = t252;

    // 0x180abd2e5: sub rdi, r11
    rdi = t253;

    // 0x180abd2ec: add rdi, r11
    rdi = v11747;

    // 0x180abd336: imul r11, rax
    r11 = v11844;

    // 0x180abd344: mov rdi, r12
    rdi = v11803;

    // 0x180abd36a: mov rdi, rbx
    rdi = v11901;

    // 0x180abd37a: add rdi, r12
    rdi = v11927;

    // 0x180abd38d: sub rbx, rdi
    rbx = v11958;

    // 0x180abd390: add r10, rdi
    r10 = v11974;

    // 0x180abd397: add r10, rbx
    r10 = v11994;

    // 0x180abd3b9: mov rdi, r9
    rdi = v11292;

    // 0x180abd3cc: mov rdi, r11
    rdi = v12050;

    // 0x180abd3cf: mov rsi, rax
    rsi = v11745;

    // 0x180abd3d2: imul rdi, rax
    rdi = v12058;

    // 0x180abd403: sub r11, r15
    r11 = v12101;

    // 0x180abd406: add r10, r15
    r10 = v12117;

    // 0x180abd40d: add r10, r11
    r10 = v12137;

    // 0x180abd410: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11426;

    // 0x180abd414: mov rax, qword ptr [rbp - 0x78]
    rax = v10994;

    // 0x180abd418: sub rdi, rax
    rdi = t254;

    // 0x180abd41f: add rdi, rax
    rdi = v12159;

    // 0x180abd43d: mov rdi, r9
    rdi = v11292;

    // 0x180abd450: mov rdi, r11
    rdi = v12215;

    // 0x180abd453: imul rdi, rsi
    rdi = v12223;

    // 0x180abd48b: sub r11, r15
    r11 = v12264;

    // 0x180abd48e: add r10, r15
    r10 = v12280;

    // 0x180abd495: add r10, r11
    r10 = v12311;

    // 0x180abd4c9: add r8, r11
    r8 = v12368;

    // 0x180abd4e7: mov r8, r9
    r8 = v11292;

    // 0x180abd4fa: imul r10, rsi
    r10 = v12422;

    // 0x180abd541: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10968;

    // 0x180abd545: mov r9, rdx
    r9 = v12495;

    // 0x180abd548: sub r9, rcx
    r9 = t255;

    // 0x180abd54b: add r9, rax
    r9 = t256;

    // 0x180abd54e: imul rdi, rsi
    rdi = v12478;

    // 0x180abd552: sub r9, r8
    r9 = t257;

    // 0x180abd555: sub r9, rdi
    r9 = t258;

    // 0x180abd562: add rax, r9
    rax = t259;

    // 0x180abd56b: mov rcx, r13
    rcx = v11314;

    // 0x180abd572: add r8, rax
    r8 = v12553;

    // 0x180abd57d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11022;

    // 0x180abd5a3: sub rdx, rax
    rdx = t260;

    // 0x180abd5b0: mov rsi, r14
    rsi = v9604;

    // 0x180abd5b6: add rax, rdx
    rax = t261;

    // 0x180abd5b9: mov r14, rdx
    r14 = v12623;

    // 0x180abd5c6: add rdx, rax
    rdx = t262;

    // 0x180abd5da: add rax, r14
    rax = t263;

    // 0x180abd5e7: add rcx, rax
    rcx = t264;

    // 0x180abd5fb: add rax, r14
    rax = t265;

    // 0x180abd608: add rcx, rax
    rcx = t266;

    // 0x180abd61c: add rax, r14
    rax = t267;

    // 0x180abd629: add rcx, rax
    rcx = t268;

    // 0x180abd63d: add rax, r14
    rax = t269;

    // 0x180abd64a: add r10, rax
    r10 = t270;

    // 0x180abd65a: add rax, r14
    rax = t271;

    // 0x180abd667: add r11, rax
    r11 = t272;

    // 0x180abd677: add rax, r14
    rax = t273;

    // 0x180abd684: add rbx, rax
    rbx = t274;

    // 0x180abd687: mov r15, rbx
    r15 = v12860;

    // 0x180abd697: add rax, r14
    rax = t275;

    // 0x180abd6a4: add r9, rax
    r9 = t276;

    // 0x180abd6b4: add rax, r14
    rax = t277;

    // 0x180abd6c1: add r12, rax
    r12 = t278;

    // 0x180abd6d1: add rax, r14
    rax = t279;

    // 0x180abd6de: add r13, rax
    r13 = t280;

    // 0x180abd6ee: add rax, r14
    rax = t281;

    // 0x180abd6fb: add r8, rax
    r8 = t282;

    // 0x180abd70b: add rax, r14
    rax = t283;

    // 0x180abd718: add rdi, rax
    rdi = t284;

    // 0x180abd728: add rax, r14
    rax = t285;

    // 0x180abd735: add rbx, rax
    rbx = t286;

    // 0x180abd74c: add rax, r14
    rax = t287;

    // 0x180abd759: add rcx, rax
    rcx = t288;

    // 0x180abd769: add rax, r14
    rax = t289;

    // 0x180abd776: add rdx, rax
    rdx = t290;

    // 0x180abd779: mov rax, qword ptr [rbp - 0x48]
    rax = v9764;

    // 0x180abd77d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12654;

    // 0x180abd789: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12692;

    // 0x180abd795: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12730;

    // 0x180abd7a1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12768;

    // 0x180abd802: mov r12, rbx
    r12 = v13276;

    // 0x180abd809: mov rbx, rcx
    rbx = v13282;

    // 0x180abd821: mov r15, qword ptr [rbp - 0xc0]
    r15 = v9600;

    // 0x180abd828: mov rsi, r15
    rsi = v13305;

    // 0x180abd82b: xor rsi, rdx
    rsi = t291;

    // 0x180abd82e: imul rsi, rdx
    rsi = t292;

    // 0x180abd832: mov rcx, rsi
    rcx = v13316;

    // 0x180abd835: shr rcx, 0x3c
    rcx = t293;

    // 0x180abd839: mov rax, rsi
    rax = v13316;

    // 0x180abd83c: shr rax, 0x20
    rax = t294;

    // 0x180abd840: shr rax, cl
    rax = t295;

    // 0x180abd843: xor rax, rsi
    rax = t296;

    // 0x180abd846: imul rax, rdx
    rax = t297;

    // 0x180abd84a: xor rax, qword ptr [rbp - 0x58]
    rax = t298;

    // 0x180abd858: mov rdx, r15
    rdx = v13305;

    // 0x180abd85b: xor rdx, r8
    rdx = t299;

    // 0x180abd85e: imul rdx, r8
    rdx = t300;

    // 0x180abd862: mov rcx, rdx
    rcx = v13374;

    // 0x180abd865: shr rcx, 0x3c
    rcx = t301;

    // 0x180abd869: mov rsi, rdx
    rsi = v13374;

    // 0x180abd86c: shr rsi, 0x20
    rsi = t302;

    // 0x180abd870: shr rsi, cl
    rsi = t303;

    // 0x180abd87d: add r11, rax
    r11 = t304;

    // 0x180abd880: xor rsi, rdx
    rsi = t305;

    // 0x180abd883: imul rsi, r8
    rsi = t306;

    // 0x180abd891: mov rdx, r15
    rdx = v13305;

    // 0x180abd894: xor rdx, rax
    rdx = t307;

    // 0x180abd897: imul rdx, rax
    rdx = t308;

    // 0x180abd89b: mov rcx, rdx
    rcx = v13435;

    // 0x180abd89e: shr rcx, 0x3c
    rcx = t309;

    // 0x180abd8a2: mov r8, rdx
    r8 = v13435;

    // 0x180abd8a5: shr r8, 0x20
    r8 = t310;

    // 0x180abd8a9: shr r8, cl
    r8 = t311;

    // 0x180abd8ac: xor r8, rdx
    r8 = t312;

    // 0x180abd8af: imul r8, rax
    r8 = t313;

    // 0x180abd8b3: xor r8, rsi
    r8 = t314;

    // 0x180abd8c0: xor rdi, r8
    rdi = t315;

    // 0x180abd8cd: mov rdx, r15
    rdx = v13305;

    // 0x180abd8d0: xor rdx, r8
    rdx = t316;

    // 0x180abd8d3: imul rdx, r8
    rdx = t317;

    // 0x180abd8d7: mov rcx, rdx
    rcx = v13502;

    // 0x180abd8da: shr rcx, 0x3c
    rcx = t318;

    // 0x180abd8de: mov rax, rdx
    rax = v13502;

    // 0x180abd8e1: shr rax, 0x20
    rax = t319;

    // 0x180abd8e5: shr rax, cl
    rax = t320;

    // 0x180abd8e8: xor rax, rdx
    rax = t321;

    // 0x180abd8eb: imul rax, r8
    rax = t322;

    // 0x180abd8ef: xor rax, rsi
    rax = t323;

    // 0x180abd8fc: mov rdx, r15
    rdx = v13305;

    // 0x180abd8ff: xor rdx, r10
    rdx = t324;

    // 0x180abd902: imul rdx, r10
    rdx = t325;

    // 0x180abd906: mov rcx, rdx
    rcx = v13560;

    // 0x180abd909: shr rcx, 0x3c
    rcx = t326;

    // 0x180abd90d: mov r8, rdx
    r8 = v13560;

    // 0x180abd910: shr r8, 0x20
    r8 = t327;

    // 0x180abd914: shr r8, cl
    r8 = t328;

    // 0x180abd921: xor rcx, rax
    rcx = t329;

    // 0x180abd924: or rcx, rdi
    rcx = t330;

    // 0x180abd927: xor r8, rdx
    r8 = t331;

    // 0x180abd92a: imul r8, r10
    r8 = t332;

    // 0x180abd92e: xor r8, rsi
    r8 = t333;

    // 0x180abd93b: xor rdx, r8
    rdx = t334;

    // 0x180abd93e: imul r11, qword ptr [rbp - 0x80]
    r11 = t335;

    // 0x180abd943: mov r14, qword ptr [rbp - 0xe0]
    r14 = v12633;

    // 0x180abd94d: mov r9, qword ptr [rbp - 0x30]
    r9 = v9646;

    // 0x180abd962: sub rax, r11
    rax = t336;

    // 0x180abd965: imul rax, rdi
    rax = v13662;

    // 0x180abd96b: or rdx, rcx
    rdx = t337;

    // 0x180abd96e: sete dil
    rdi = t338;

    // 0x180abd972: mov r8, rdi
    r8 = v13688;

    // 0x180abd97f: mov rdi, r15
    rdi = v13305;

    // 0x180abd982: xor rdi, rdx
    rdi = t339;

    // 0x180abd985: imul rdi, rdx
    rdi = t340;

    // 0x180abd989: mov rcx, rdi
    rcx = v13703;

    // 0x180abd98c: shr rcx, 0x3c
    rcx = t341;

    // 0x180abd990: mov r10, rdi
    r10 = v13703;

    // 0x180abd993: shr r10, 0x20
    r10 = t342;

    // 0x180abd997: shr r10, cl
    r10 = t343;

    // 0x180abd99a: and r8d, r9d
    r8 = t344;

    // 0x180abd99d: xor r10, rdi
    r10 = t345;

    // 0x180abd9a0: imul r10, rdx
    r10 = t346;

    // 0x180abd9a4: xor r10, rsi
    r10 = t347;

    // 0x180abd9ae: add rax, r11
    rax = t348;

    // 0x180abd9b1: mov rcx, r10
    rcx = v13751;

    // 0x180abd9b4: sub rcx, rax
    rcx = t349;

    // 0x180abd9c1: add rsi, rcx
    rsi = t350;

    // 0x180abd9c4: imul rsi, r8
    rsi = t351;

    // 0x180abd9c8: mov r11, r8
    r11 = v13733;

    // 0x180abd9cb: add rsi, rax
    rsi = t352;

    // 0x180abd9d1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v11243;

    // 0x180abd9e4: sub rdx, rsi
    rdx = t353;

    // 0x180abd9f5: mov rax, qword ptr [rbp - 0x140]
    rax = v10333;

    // 0x180abd9fc: or rax, qword ptr [rbp - 0x68]
    rax = t354;

    // 0x180abda07: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13101;

    // 0x180abda0f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13118;

    // 0x180abda17: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13135;

    // 0x180abda1f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13152;

    // 0x180abda27: mov rdi, qword ptr [rbp - 0x118]
    rdi = v13167;

    // 0x180abda32: mov rdi, qword ptr [rbp - 0x110]
    rdi = v13182;

    // 0x180abda3d: mov rdi, qword ptr [rbp - 0x108]
    rdi = v13197;

    // 0x180abda48: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v13212;

    // 0x180abda53: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v13227;

    // 0x180abda64: mov rdi, qword ptr [rbp - 0x100]
    rdi = v13246;

    // 0x180abda6f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v13261;

    // 0x180abda83: sete al
    rax = t355;

    // 0x180abda8b: mov r10, qword ptr [rbp - 0x98]
    r10 = v10385;

    // 0x180abda9f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10063;

    // 0x180abdaa3: xor rdi, rax
    rdi = t356;

    // 0x180abdaa6: imul rdi, rax
    rdi = t357;

    // 0x180abdaaa: mov rcx, rdi
    rcx = v14179;

    // 0x180abdaad: shr rcx, 0x3c
    rcx = t358;

    // 0x180abdab1: mov r8, rdi
    r8 = v14179;

    // 0x180abdab4: shr r8, 0x20
    r8 = t359;

    // 0x180abdab8: shr r8, cl
    r8 = t360;

    // 0x180abdabb: xor r8, rdi
    r8 = t361;

    // 0x180abdabe: imul r8, rax
    r8 = t362;

    // 0x180abdac2: xor r8, qword ptr [rbp - 0x158]
    r8 = t363;

    // 0x180abdacd: mov rcx, r8
    rcx = v14219;

    // 0x180abdad0: sub rcx, rsi
    rcx = t364;

    // 0x180abdad3: sub rcx, rdx
    rcx = v14239;

    // 0x180abdae0: add rax, rcx
    rax = t365;

    // 0x180abdaed: mov r8, r15
    r8 = v13305;

    // 0x180abdaf0: xor r8, rdi
    r8 = t366;

    // 0x180abdaf3: imul r8, rdi
    r8 = t367;

    // 0x180abdaf7: mov rcx, r8
    rcx = v14276;

    // 0x180abdafa: shr rcx, 0x3c
    rcx = t368;

    // 0x180abdafe: mov rbx, r8
    rbx = v14276;

    // 0x180abdb01: shr rbx, 0x20
    rbx = t369;

    // 0x180abdb05: shr rbx, cl
    rbx = t370;

    // 0x180abdb08: xor rbx, r8
    rbx = t371;

    // 0x180abdb0b: imul rbx, rdi
    rbx = t372;

    // 0x180abdb0f: xor rbx, qword ptr [rbp - 0x148]
    rbx = t373;

    // 0x180abdb22: add rcx, rsi
    rcx = v13803;

    // 0x180abdb25: mov rdi, rbx
    rdi = v14316;

    // 0x180abdb28: sub rdi, rsi
    rdi = t374;

    // 0x180abdb2b: sub rdi, rdx
    rdi = v14350;

    // 0x180abdb2e: sub rdi, rax
    rdi = v14358;

    // 0x180abdb3b: sub rax, rcx
    rax = t375;

    // 0x180abdb3e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v10736;

    // 0x180abdb49: sub rdi, rax
    rdi = v14366;

    // 0x180abdb56: add rdx, rdi
    rdx = t376;

    // 0x180abdb59: add rcx, qword ptr [rbp - 0xd8]
    rcx = t377;

    // 0x180abdb60: add rcx, rax
    rcx = v14408;

    // 0x180abdb6d: add rax, rcx
    rax = t378;

    // 0x180abdb70: mov r8, qword ptr [rbp - 0xd0]
    r8 = v10718;

    // 0x180abdb7b: add rax, rdx
    rax = v14426;

    // 0x180abdb82: mov rbx, qword ptr [rbp - 0x88]
    rbx = v10890;

    // 0x180abdb89: mov rcx, r15
    rcx = v13305;

    // 0x180abdb8c: sub rbx, r15
    rbx = t379;

    // 0x180abdb8f: mov r15, qword ptr [rbp - 0x60]
    r15 = v11426;

    // 0x180abdb93: mov rax, r15
    rax = v14471;

    // 0x180abdb96: sub rax, rcx
    rax = t380;

    // 0x180abdb99: mov rsi, rcx
    rsi = v14461;

    // 0x180abdb9c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v13642;

    // 0x180abdba0: mov r12, qword ptr [rbp - 0x80]
    r12 = v10102;

    // 0x180abdba4: or rcx, r12
    rcx = t381;

    // 0x180abdbab: or rcx, r11
    rcx = t382;

    // 0x180abdbae: mov rdx, rcx
    rdx = v14507;

    // 0x180abdbb1: imul rdx, rbx
    rdx = t383;

    // 0x180abdbb5: add rsi, rdx
    rsi = t384;

    // 0x180abdbb8: sub rax, rdx
    rax = t385;

    // 0x180abdbbb: sub rbx, rdx
    rbx = t386;

    // 0x180abdbbe: mov r13, qword ptr [rbp - 0xb8]
    r13 = v13832;

    // 0x180abdbc9: add rsi, rax
    rsi = v14520;

    // 0x180abdbcc: mov rdx, rbx
    rdx = v14536;

    // 0x180abdbcf: sub rdx, rax
    rdx = v14558;

    // 0x180abdbd9: mov rax, r10
    rax = v14161;

    // 0x180abdbdc: or rax, r9
    rax = v14384;

    // 0x180abdbe3: or rax, r8
    rax = v14434;

    // 0x180abdbea: mov rbx, r8
    rbx = v14434;

    // 0x180abdbf1: add rdx, rsi
    rdx = v14550;

    // 0x180abdc01: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12016;

    // 0x180abdc05: mov r8, qword ptr [rbp - 0x90]
    r8 = v10903;

    // 0x180abdc0c: sub r8, rdx
    r8 = v14653;

    // 0x180abdc12: and eax, r12d
    rax = t387;

    // 0x180abdc15: or eax, r11d
    rax = t388;

    // 0x180abdc18: imul rax, r8
    rax = t389;

    // 0x180abdc1c: add rdx, rax
    rdx = v14681;

    // 0x180abdc1f: mov rsi, qword ptr [rbp - 0x150]
    rsi = v10929;

    // 0x180abdc26: sub rsi, rdx
    rsi = t390;

    // 0x180abdc2d: add rax, rsi
    rax = v14681;

    // 0x180abdc30: sub r8, rax
    r8 = t391;

    // 0x180abdc40: sub rax, rdx
    rax = t392;

    // 0x180abdc43: add rdx, rsi
    rdx = v14685;

    // 0x180abdc46: sub rax, rsi
    rax = v14732;

    // 0x180abdc49: mov rsi, r8
    rsi = v14715;

    // 0x180abdc50: sub rax, rsi
    rax = v14748;

    // 0x180abdc5d: add rdi, rax
    rdi = t393;

    // 0x180abdc60: add rdx, rsi
    rdx = v14740;

    // 0x180abdc63: mov rax, r8
    rax = v14715;

    // 0x180abdc66: sub rax, rsi
    rax = v14788;

    // 0x180abdc6d: add rdx, rdi
    rdx = v14780;

    // 0x180abdc70: sub rax, rdi
    rax = v14790;

    // 0x180abdc77: add rax, rdx
    rax = v14802;

    // 0x180abdc8e: mov rdi, qword ptr [rbp - 0x160]
    rdi = v10916;

    // 0x180abdc95: sub rdi, rax
    rdi = t394;

    // 0x180abdca2: add rdi, rdx
    rdi = t395;

    // 0x180abdca5: mov rsi, rcx
    rsi = v14507;

    // 0x180abdca8: imul rsi, rdi
    rsi = t396;

    // 0x180abdcac: mov r8, qword ptr [rbp - 0x168]
    r8 = v10942;

    // 0x180abdcb3: sub r8, rsi
    r8 = t397;

    // 0x180abdcb6: sub r8, rax
    r8 = t398;

    // 0x180abdcb9: add r8, rdx
    r8 = t399;

    // 0x180abdcc0: sub rdi, r8
    rdi = v14862;

    // 0x180abdcc3: sub rdi, rsi
    rdi = t400;

    // 0x180abdcc6: add rsi, rax
    rsi = t401;

    // 0x180abdcc9: add rsi, r8
    rsi = v14922;

    // 0x180abdcd6: add rax, rsi
    rax = t402;

    // 0x180abdcd9: mov r8, qword ptr [rbp - 0x10]
    r8 = v14599;

    // 0x180abdce1: add rax, rdi
    rax = v14940;

    // 0x180abdce8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10955;

    // 0x180abdcef: mov rax, qword ptr [rbp - 0x170]
    rax = v10981;

    // 0x180abdcf6: sub rdx, rax
    rdx = t403;

    // 0x180abdcf9: imul rcx, rdx
    rcx = t404;

    // 0x180abdcfd: mov rsi, r15
    rsi = v14471;

    // 0x180abdd03: add rax, rcx
    rax = t405;

    // 0x180abdd06: sub rsi, rcx
    rsi = t406;

    // 0x180abdd09: sub rdx, rcx
    rdx = t407;

    // 0x180abdd10: add rax, rsi
    rax = v14999;

    // 0x180abdd13: sub rdx, rsi
    rdx = v15015;

    // 0x180abdd1a: add rdx, rax
    rdx = v15027;

    // 0x180abdd2e: mov rax, qword ptr [rbp - 0x138]
    rax = v11803;

    // 0x180abdd46: mov rsi, rax
    rsi = v15077;

    // 0x180abdd4c: mov rdi, rax
    rdi = v15088;

    // 0x180abdd56: add rsi, rdx
    rsi = v15089;

    // 0x180abdd59: mov r15, qword ptr [rbp - 0x40]
    r15 = v10063;

    // 0x180abdd5d: mov rax, qword ptr [rbp - 0x50]
    rax = v11022;

    // 0x180abdd61: sub r15, rax
    r15 = t408;

    // 0x180abdd68: imul r15, r12
    r15 = t409;

    // 0x180abdd6c: add rax, r15
    rax = t410;

    // 0x180abdd7d: mov rax, rcx
    rax = v15070;

    // 0x180abdd83: add rax, rdi
    rax = v15093;

    // 0x180abdd89: mov rcx, qword ptr [rbp - 0x128]
    rcx = v13288;

    // 0x180abddd0: mov r10, rax
    r10 = v15162;

    // 0x180abdec1: sub r11, qword ptr [rbp - 0x50]
    r11 = t411;

    // 0x180abdec5: add r11, rdx
    r11 = t412;

    // 0x180abded5: mov r11, qword ptr [rbp - 0x38]
    r11 = v12016;

    // 0x180abded9: mov r8, r11
    r8 = v15706;

    // 0x180abdedf: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10994;

    // 0x180abdee3: mov rbx, rcx
    rbx = v15717;

    // 0x180abdee6: and rbx, rax
    rbx = t413;

    // 0x180abdee9: mov r10, rcx
    r10 = v15717;

    // 0x180abdeec: shr r10, 0x1b
    r10 = t414;

    // 0x180abdef0: and r10, rax
    r10 = t415;

    // 0x180abdefa: shr rcx, 0x36
    rcx = t416;

    // 0x180abdf06: mov rcx, r8
    rcx = v15710;

    // 0x180abdf11: mov r9, rcx
    r9 = v15786;

    // 0x180abdf18: add r9, r8
    r9 = v15782;

    // 0x180abdf1f: mov r14, r11
    r14 = v15751;

    // 0x180abdf26: mov rdi, r14
    rdi = v15813;

    // 0x180abdf2d: add rdi, r9
    rdi = v15799;

    // 0x180abdf4a: add rdi, rax
    rdi = v15850;

    // 0x180abdf4d: mov rdx, rdi
    rdx = v15852;

    // 0x180abdf50: mov r15, qword ptr [rbp - 0x178]
    r15 = v11007;

    // 0x180abdf57: and rdx, r15
    rdx = t417;

    // 0x180abdf5a: add rdx, rdx
    rdx = t418;

    // 0x180abdf5d: mov r13, rdi
    r13 = v15852;

    // 0x180abdf60: add rdi, r15
    rdi = t419;

    // 0x180abdf63: mov r12, rdi
    r12 = v15881;

    // 0x180abdf66: sub rdi, rdx
    rdi = t420;

    // 0x180abdf69: mov rax, qword ptr [rbp - 0x38]
    rax = v12016;

    // 0x180abdf74: mov rdx, qword ptr [rbp - 0x30]
    rdx = v15668;

    // 0x180abdf78: imul rdx, qword ptr [rbp - 0x48]
    rdx = v15912;

    // 0x180abdf81: mov r11, qword ptr [rbp - 0x40]
    r11 = t421;

    // 0x180abdf85: sub r11, rdx
    r11 = t422;

    // 0x180abdf8c: imul r11, qword ptr [rbp - 0x58]
    r11 = t423;

    // 0x180abdf91: mov rax, qword ptr [rbp - 0x50]
    rax = v15134;

    // 0x180abdf95: add rax, rdx
    rax = t424;

    // 0x180abdf98: add rax, r11
    rax = t425;

    // 0x180abdfac: and r12, rax
    r12 = t426;

    // 0x180abdfaf: mov rax, r15
    rax = v15862;

    // 0x180abdfb2: shr rax, 0x24
    rax = t427;

    // 0x180abdfba: mov rdx, rsi
    rdx = v15843;

    // 0x180abdfd1: mov r8, qword ptr [rbp - 0x78]
    r8 = v15765;

    // 0x180abdfe4: mov r9, qword ptr [rbp - 0x180]
    r9 = v10440;

    // 0x180abdfeb: mov r10, qword ptr [rbp - 0x68]
    r10 = v14440;

    // 0x180abdff2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v14623;

    // 0x180abdffd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v14822;

    // 0x180abe00a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v14954;

    // 0x180abe01a: shr r15, 0x23
    r15 = t428;

    // 0x180abe01e: mov rcx, r13
    rcx = v15985;

    // 0x180abe03f: and ecx, r15d
    rcx = t429;

    // 0x180abe045: adc eax, dword ptr [rbp - 0x60]
    rax = t430;

    // 0x180abe048: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v15047;

    // 0x180abe056: add eax, edx
    rax = t430;

    // 0x180abe062: and rdi, rdx
    rdi = t431;

    // 0x180abe068: sbb eax, ecx
    rax = t432;

    // 0x180abe06a: sub rdi, qword ptr [rbp - 0x50]
    rdi = t433;

    // 0x180abe06e: shl rax, 0x24
    rax = t434;

    // 0x180abe072: add rdi, rax
    rdi = t435;

    // 0x180abe075: sub rdi, qword ptr [rbp - 0x30]
    rdi = t436;

    // 0x180abe079: sub rdi, r11
    rdi = t437;

    // 0x180abe07c: mov rax, qword ptr [rbp - 0x40]
    rax = v15931;

    // 0x180abe080: sub rax, r11
    rax = t438;

    // 0x180abe083: mov r8, qword ptr [rbp - 0xb8]
    r8 = v13832;

    // 0x180abe08e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15964;

    // 0x180abe092: add rcx, rdi
    rcx = v16349;

    // 0x180abe095: sub rax, rdi
    rax = v16335;

    // 0x180abe09d: add rax, rcx
    rax = v16351;

    // 0x180abe0a7: mov rax, qword ptr [rbp - 0x188]
    rax = v10835;

    // 0x180abe0b5: mov rcx, qword ptr [rbp - 0x130]
    rcx = v13751;

    // 0x180abe0bc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14219;

    // 0x180abe0c0: sub rdx, rcx
    rdx = t439;

    // 0x180abe0cd: add rax, rdx
    rax = t440;

    // 0x180abe0d8: add rax, rcx
    rax = v16403;

    // 0x180abe0e5: sub rcx, rax
    rcx = t441;

    // 0x180abe0f0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v14316;

    // 0x180abe0f4: sub rdx, rax
    rdx = t442;

    // 0x180abe0f7: sub rdx, rcx
    rdx = v16453;

    // 0x180abe0fa: mov rsi, rdx
    rsi = v16461;

    // 0x180abe107: add rdx, rsi
    rdx = t443;

    // 0x180abe10a: add rax, qword ptr [rbp - 0xd8]
    rax = t444;

    // 0x180abe111: add rax, rcx
    rax = v16481;

    // 0x180abe11e: add rcx, rax
    rcx = t445;

    // 0x180abe121: mov r11, qword ptr [rbp - 0xd0]
    r11 = v10718;

    // 0x180abe12c: add rcx, rdx
    rcx = v16499;

    // 0x180abe140: imul rcx, qword ptr [rbp - 0x80]
    rcx = t446;

    // 0x180abe14f: add rax, rcx
    rax = t447;

    // 0x180abe152: imul rax, qword ptr [rbp - 0x48]
    rax = v16540;

    // 0x180abe157: sub rcx, rax
    rcx = t448;

    // 0x180abe164: add rdx, rcx
    rdx = t449;

    // 0x180abe167: imul rdx, qword ptr [rbp - 0x58]
    rdx = t450;

    // 0x180abe16c: sub rcx, rdx
    rcx = t451;

    // 0x180abe179: add rsi, rcx
    rsi = t452;

    // 0x180abe180: sub rcx, rsi
    rcx = v16574;

    // 0x180abe18d: add rdi, rcx
    rdi = t453;

    // 0x180abe195: sub rcx, rdi
    rcx = v16596;

    // 0x180abe1a2: add r8, rcx
    r8 = t454;

    // 0x180abe1a9: add rax, qword ptr [rbp - 0x190]
    rax = t455;

    // 0x180abe1b0: add rax, rdx
    rax = t456;

    // 0x180abe1b3: add rax, rsi
    rax = v16648;

    // 0x180abe1b6: add rax, rdi
    rax = v16656;

    // 0x180abe1b9: add rax, r8
    rax = v16664;

    // 0x180abe1c6: add rcx, rax
    rcx = t457;

    // 0x180abe1c9: add rcx, r10
    rcx = t458;

    // 0x180abe1cc: mov r12, r9
    r12 = v16101;

    // 0x180abe1d6: pop rbp
    rbp = v9573;

    // 0x1803dea46: mov rsp, r12
    rsp = v16698;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16116;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16129;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16150;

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
    r9 = v16247;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9151;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9184;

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
    rax = v16371;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v16390;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803dea56: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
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
    *(uint8_t*)0x7fff001fee7f = t466;
    *(uint8_t*)0x7fff001fee7e = t467;
    *(uint8_t*)0x7fff001fee7d = t468;
    *(uint8_t*)0x7fff001fee7c = t469;
    *(uint8_t*)0x7fff001fee7b = t470;
    *(uint8_t*)0x7fff001fee7a = t471;
    *(uint8_t*)0x7fff001fee79 = t472;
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
    *(uint8_t*)0x7fff001fee27 = t473;
    *(uint8_t*)0x7fff001fee26 = t474;
    *(uint8_t*)0x7fff001fee25 = t475;
    *(uint8_t*)0x7fff001fee24 = t476;
    *(uint8_t*)0x7fff001fee23 = t477;
    *(uint8_t*)0x7fff001fee22 = t478;
    *(uint8_t*)0x7fff001fee21 = t479;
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
    *(uint8_t*)0x7fff001feebf = t480;
    *(uint8_t*)0x7fff001feebe = t481;
    *(uint8_t*)0x7fff001feebd = t482;
    *(uint8_t*)0x7fff001feebc = t483;
    *(uint8_t*)0x7fff001feebb = t484;
    *(uint8_t*)0x7fff001feeba = t485;
    *(uint8_t*)0x7fff001feeb9 = t486;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t487;
    *(uint8_t*)0x7fff001feec6 = t488;
    *(uint8_t*)0x7fff001feec5 = t489;
    *(uint8_t*)0x7fff001feec4 = t490;
    *(uint8_t*)0x7fff001feec3 = t491;
    *(uint8_t*)0x7fff001feec2 = t492;
    *(uint8_t*)0x7fff001feec1 = t493;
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
    *(uint8_t*)0x7fff001feee7 = t494;
    *(uint8_t*)0x7fff001feee6 = t495;
    *(uint8_t*)0x7fff001feee5 = t496;
    *(uint8_t*)0x7fff001feee4 = t497;
    *(uint8_t*)0x7fff001feee3 = t498;
    *(uint8_t*)0x7fff001feee2 = t499;
    *(uint8_t*)0x7fff001feee1 = t500;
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
    *(uint8_t*)0x7fff001feeff = t501;
    *(uint8_t*)0x7fff001feefe = t502;
    *(uint8_t*)0x7fff001feefd = t503;
    *(uint8_t*)0x7fff001feefc = t504;
    *(uint8_t*)0x7fff001feefb = t505;
    *(uint8_t*)0x7fff001feefa = t506;
    *(uint8_t*)0x7fff001feef9 = t507;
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
    *(uint8_t*)0x7fff001fef0f = t508;
    *(uint8_t*)0x7fff001fef0e = t509;
    *(uint8_t*)0x7fff001fef0d = t510;
    *(uint8_t*)0x7fff001fef0c = t511;
    *(uint8_t*)0x7fff001fef0b = t512;
    *(uint8_t*)0x7fff001fef0a = t513;
    *(uint8_t*)0x7fff001fef09 = t514;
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
    *(uint8_t*)0x7fff001fef37 = t515;
    *(uint8_t*)0x7fff001fef36 = t516;
    *(uint8_t*)0x7fff001fef35 = t517;
    *(uint8_t*)0x7fff001fef34 = t518;
    *(uint8_t*)0x7fff001fef33 = t519;
    *(uint8_t*)0x7fff001fef32 = t520;
    *(uint8_t*)0x7fff001fef31 = t521;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t522;
    *(uint8_t*)0x7fff001fef66 = t523;
    *(uint8_t*)0x7fff001fef65 = t524;
    *(uint8_t*)0x7fff001fef64 = t525;
    *(uint8_t*)0x7fff001fef63 = t526;
    *(uint8_t*)0x7fff001fef62 = t527;
    *(uint8_t*)0x7fff001fef61 = t528;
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
    *(uint8_t*)0x7fff001fef7f = t529;
    *(uint8_t*)0x7fff001fef7e = t530;
    *(uint8_t*)0x7fff001fef7d = t531;
    *(uint8_t*)0x7fff001fef7c = t532;
    *(uint8_t*)0x7fff001fef7b = t533;
    *(uint8_t*)0x7fff001fef7a = t534;
    *(uint8_t*)0x7fff001fef79 = t535;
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
    *(uint8_t*)0x7fff001fefbf = t536;
    *(uint8_t*)0x7fff001fefbe = t537;
    *(uint8_t*)0x7fff001fefbd = t538;
    *(uint8_t*)0x7fff001fefbc = t539;
    *(uint8_t*)0x7fff001fefbb = t540;
    *(uint8_t*)0x7fff001fefba = t541;
    *(uint8_t*)0x7fff001fefb9 = t542;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c5409: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808e1c80: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808e1c91: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18067d4cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t536;
    *(uint8_t*)0x7fff001fee36 = t537;
    *(uint8_t*)0x7fff001fee35 = t538;
    *(uint8_t*)0x7fff001fee34 = t539;
    *(uint8_t*)0x7fff001fee33 = t540;
    *(uint8_t*)0x7fff001fee32 = t541;
    *(uint8_t*)0x7fff001fee31 = t542;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18067d4dc: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x18067d4e8: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t543;
    *(uint8_t*)0x7fff001fecbe = t544;
    *(uint8_t*)0x7fff001fecbd = t545;
    *(uint8_t*)0x7fff001fecbc = t546;
    *(uint8_t*)0x7fff001fecbb = t547;
    *(uint8_t*)0x7fff001fecba = t548;
    *(uint8_t*)0x7fff001fecb9 = t549;
    *(uint64_t*)0x7fff001fecb8 = v2805;

    // 0x18067d4f4: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t550;
    *(uint8_t*)0x7fff001fecce = t551;
    *(uint8_t*)0x7fff001feccd = t552;
    *(uint8_t*)0x7fff001feccc = t553;
    *(uint8_t*)0x7fff001feccb = t554;
    *(uint8_t*)0x7fff001fecca = t555;
    *(uint8_t*)0x7fff001fecc9 = t556;
    *(uint64_t*)0x7fff001fecc8 = v2818;

    // 0x18067d500: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v2831;

    // 0x18067d528: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2c6bfd902aaa04a6;

    // 0x18067d52b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v2844;

    // 0x18067d533: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2883;

    // 0x18067d561: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t557;
    *(uint8_t*)0x7fff001fecc6 = t558;
    *(uint8_t*)0x7fff001fecc5 = t559;
    *(uint8_t*)0x7fff001fecc4 = t560;
    *(uint8_t*)0x7fff001fecc3 = t561;
    *(uint8_t*)0x7fff001fecc2 = t562;
    *(uint8_t*)0x7fff001fecc1 = t563;
    *(uint64_t*)0x7fff001fecc0 = v2928;

    // 0x18067d56f: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v2896;

    // 0x18067d581: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t564;
    *(uint8_t*)0x7fff001fecb6 = t565;
    *(uint8_t*)0x7fff001fecb5 = t566;
    *(uint8_t*)0x7fff001fecb4 = t567;
    *(uint8_t*)0x7fff001fecb3 = t568;
    *(uint8_t*)0x7fff001fecb2 = t569;
    *(uint8_t*)0x7fff001fecb1 = t570;
    *(uint64_t*)0x7fff001fecb0 = v2972;

    // 0x18067d590: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t571;
    *(uint8_t*)0x7fff001fed3e = t572;
    *(uint8_t*)0x7fff001fed3d = t573;
    *(uint8_t*)0x7fff001fed3c = t574;
    *(uint8_t*)0x7fff001fed3b = t575;
    *(uint8_t*)0x7fff001fed3a = t576;
    *(uint8_t*)0x7fff001fed39 = t577;
    *(uint64_t*)0x7fff001fed38 = v2985;

    // 0x18067d59f: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v2998;

    // 0x18067d5ae: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t578;
    *(uint8_t*)0x7fff001feca6 = t579;
    *(uint8_t*)0x7fff001feca5 = t580;
    *(uint8_t*)0x7fff001feca4 = t581;
    *(uint8_t*)0x7fff001feca3 = t582;
    *(uint8_t*)0x7fff001feca2 = t583;
    *(uint8_t*)0x7fff001feca1 = t584;
    *(uint64_t*)0x7fff001feca0 = v3011;

    // 0x18067d5bd: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3024;

    // 0x18067d6cc: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v3311;

    // 0x18067d6f1: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3355;

    // 0x18067d703: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3375;

    // 0x18067d709: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3397;

    // 0x18067d712: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3417;

    // 0x18067d732: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067d745: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18067d755: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067d765: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067d79f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3689;

    // 0x18067d7c6: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3744;

    // 0x18067d7e1: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3757;

    // 0x18067d869: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v3801;

    // 0x18067d89c: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v3860;

    // 0x18067d8fe: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x40443adda2dbf197;

    // 0x18067d939: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4127;

    // 0x18067d941: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v4020;

    // 0x18067d953: mov qword ptr [rbp - 0x140], rbx
    *(uint64_t*)0x7fff001fecf0 = v4192;

    // 0x18067d965: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4219;

    // 0x18067d97e: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4114;

    // 0x18067d98c: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v4260;

    // 0x18067d995: cmp r8d, 0xfffff8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067d9b9: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067d9c9: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067d9ec: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4418;

    // 0x18067d9f8: mov qword ptr [rbp - 0x160], r11
    *(uint64_t*)0x7fff001fecd0 = v3626;

    // 0x18067da0c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4464;

    // 0x18067da17: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4484;

    // 0x18067da3a: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4536;

    // 0x18067da4e: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x18067da5f: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v4588;

    // 0x18067da66: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18067da72: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4637;

    // 0x18067da7e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4663;

    // 0x18067da8e: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v4656;

    // 0x18067daa2: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4718;

    // 0x18067dab3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4753;

    // 0x18067daca: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v4791;

    // 0x18067dad5: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18067daf5: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dafa: mov dword ptr [rbp - 0xe4], ebx
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x18067db09: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067db0f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4902;

    // 0x18067db17: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4915;

    // 0x18067db21: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v4716;

    // 0x18067db56: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5015;

    // 0x18067db66: mov dword ptr [rbp - 0xf0], ebx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18067db73: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xffe;

    // 0x18067db89: mov dword ptr [rbp - 0xec], ecx
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x18067dba2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5124;

    // 0x18067dba6: shr dword ptr [rbp - 0x70], 0xc
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18067dbb7: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18067dbdb: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dbf2: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dbf9: mov dword ptr [rbp - 0xe8], edi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18067dc36: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dc7d: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dc83: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dc93: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dc99: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dcd9: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v5590;

    // 0x18067dcec: cmp edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dcf6: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v5627;

    // 0x18067dd08: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5658;

    // 0x18067dd18: cmp edi, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dd21: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v5704;

    // 0x18067dd27: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dd44: cmp dword ptr [rbp - 0xa8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dd4d: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067dd51: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18067dd56: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5804;

    // 0x18067deac: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6214;

    // 0x18067df3e: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v6389;

    // 0x18067df9c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6481;

    // 0x18067e09d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t585;
    *(uint8_t*)0x7fff001fed76 = t586;
    *(uint8_t*)0x7fff001fed75 = t587;
    *(uint8_t*)0x7fff001fed74 = t588;
    *(uint8_t*)0x7fff001fed73 = t589;
    *(uint8_t*)0x7fff001fed72 = t590;
    *(uint8_t*)0x7fff001fed71 = t591;
    *(uint64_t*)0x7fff001fed70 = v6763;

    // 0x18067e0bb: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t592;
    *(uint8_t*)0x7fff001fedee = t593;
    *(uint8_t*)0x7fff001feded = t594;
    *(uint8_t*)0x7fff001fedec = t595;
    *(uint8_t*)0x7fff001fedeb = t596;
    *(uint8_t*)0x7fff001fedea = t597;
    *(uint8_t*)0x7fff001fede9 = t598;
    *(uint64_t*)0x7fff001fede8 = v6803;

    // 0x18067e0c7: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v6825;

    // 0x18067e0d6: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v6844;

    // 0x18067e0e1: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v6859;

    // 0x18067e13d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t599;
    *(uint8_t*)0x7fff001fed7e = t600;
    *(uint8_t*)0x7fff001fed7d = t601;
    *(uint8_t*)0x7fff001fed7c = t602;
    *(uint8_t*)0x7fff001fed7b = t603;
    *(uint8_t*)0x7fff001fed7a = t604;
    *(uint8_t*)0x7fff001fed79 = t605;
    *(uint64_t*)0x7fff001fed78 = v6958;

    // 0x18067e14e: and r15d, eax
    *(bytes<0>*)<sym> = t606;

    // 0x18067e151: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t607;
    *(uint8_t*)0x7fff001fee06 = t608;
    *(uint8_t*)0x7fff001fee05 = t609;
    *(uint8_t*)0x7fff001fee04 = t610;
    *(uint8_t*)0x7fff001fee03 = t611;
    *(uint8_t*)0x7fff001fee02 = t612;
    *(uint8_t*)0x7fff001fee01 = t613;
    *(uint64_t*)0x7fff001fee00 = v6981;

    // 0x18067e284: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7309;

    // 0x18067e29c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v7061;

    // 0x18067e2d4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x73e6bb7b856b9946;

    // 0x18067e2e9: mov word ptr [rbp - 0xc8], ax
    *(uint16_t*)0x7fff001fed68 = 0x0;

    // 0x18067e2f9: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7441;

    // 0x18067e32b: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v7498;

    // 0x18067e353: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7562;

    // 0x18067e3cc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t614;
    *(uint8_t*)0x7fff001fee1e = t615;
    *(uint8_t*)0x7fff001fee1d = t616;
    *(uint8_t*)0x7fff001fee1c = t617;
    *(uint8_t*)0x7fff001fee1b = t618;
    *(uint8_t*)0x7fff001fee1a = t619;
    *(uint8_t*)0x7fff001fee19 = t620;
    *(uint64_t*)0x7fff001fee18 = v7722;

    // 0x18067e3fc: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067e403: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18067e42f: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067e455: mov qword ptr [rax + r11], r13
    *(uint64_t*)0x7fff001fec90 = v7906;

    // 0x18067e461: mov qword ptr [r12 + r11], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint64_t*)0x7fff001fec90 = v7925;

    // 0x18067e4ae: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067e4b5: cmp edx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18067e4f6: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067e507: mov word ptr [r8 + r11], ax
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint16_t*)0x7fff001fec90 = 0x0;

    // 0x18067e59e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8380;

    // 0x18067e5ce: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t621;
    *(uint8_t*)0x7fff001fee46 = t622;
    *(uint8_t*)0x7fff001fee45 = t623;
    *(uint8_t*)0x7fff001fee44 = t624;
    *(uint8_t*)0x7fff001fee43 = t625;
    *(uint8_t*)0x7fff001fee42 = t626;
    *(uint8_t*)0x7fff001fee41 = t627;
    *(uint64_t*)0x7fff001fee40 = v8447;

    // 0x18067e5d2: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t628;
    *(uint8_t*)0x7fff001fee7e = t629;
    *(uint8_t*)0x7fff001fee7d = t630;
    *(uint8_t*)0x7fff001fee7c = t631;
    *(uint8_t*)0x7fff001fee7b = t632;
    *(uint8_t*)0x7fff001fee7a = t633;
    *(uint8_t*)0x7fff001fee79 = t634;
    *(uint64_t*)0x7fff001fee78 = v8404;

    // 0x18067e5dd: and ecx, r15d
    *(bytes<0>*)<sym> = t635;

    // 0x18067e5fe: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t636;
    *(uint8_t*)0x7fff001feebe = t637;
    *(uint8_t*)0x7fff001feebd = t638;
    *(uint8_t*)0x7fff001feebc = t639;
    *(uint8_t*)0x7fff001feebb = t640;
    *(uint8_t*)0x7fff001feeba = t641;
    *(uint8_t*)0x7fff001feeb9 = t642;
    *(uint64_t*)0x7fff001feeb8 = v8526;

    // 0x18067e61f: cmp esi, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067e63b: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067e6fd: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t643;
    *(uint8_t*)0x7fff001feec6 = t644;
    *(uint8_t*)0x7fff001feec5 = t645;
    *(uint8_t*)0x7fff001feec4 = t646;
    *(uint8_t*)0x7fff001feec3 = t647;
    *(uint8_t*)0x7fff001feec2 = t648;
    *(uint8_t*)0x7fff001feec1 = t649;
    *(uint64_t*)0x7fff001feec0 = v8879;

    // 0x18067e7a2: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t650;
    *(uint8_t*)0x7fff001fef0e = t651;
    *(uint8_t*)0x7fff001fef0d = t652;
    *(uint8_t*)0x7fff001fef0c = t653;
    *(uint8_t*)0x7fff001fef0b = t654;
    *(uint8_t*)0x7fff001fef0a = t655;
    *(uint8_t*)0x7fff001fef09 = t656;
    *(uint64_t*)0x7fff001fef08 = v9118;

    // 0x18067e7bb: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9151;

    // 0x18067e7d4: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t657;
    *(uint8_t*)0x7fff001fef66 = t658;
    *(uint8_t*)0x7fff001fef65 = t659;
    *(uint8_t*)0x7fff001fef64 = t660;
    *(uint8_t*)0x7fff001fef63 = t661;
    *(uint8_t*)0x7fff001fef62 = t662;
    *(uint8_t*)0x7fff001fef61 = t663;
    *(uint64_t*)0x7fff001fef60 = v9184;

    // 0x18067e85c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t664;
    *(uint8_t*)0x7fff001fefb6 = t665;
    *(uint8_t*)0x7fff001fefb5 = t666;
    *(uint8_t*)0x7fff001fefb4 = t667;
    *(uint8_t*)0x7fff001fefb3 = t668;
    *(uint8_t*)0x7fff001fefb2 = t669;
    *(uint8_t*)0x7fff001fefb1 = t670;
    *(uint64_t*)0x7fff001fefb0 = v9367;

    // 0x18067e886: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9402;

    // 0x180abcb88: push rbp
    *(uint8_t*)0x7fff001fee37 = t671;
    *(uint8_t*)0x7fff001fee36 = t672;
    *(uint8_t*)0x7fff001fee35 = t673;
    *(uint8_t*)0x7fff001fee34 = t674;
    *(uint8_t*)0x7fff001fee33 = t675;
    *(uint8_t*)0x7fff001fee32 = t676;
    *(uint8_t*)0x7fff001fee31 = t677;
    *(uint64_t*)0x7fff001fee30 = v9573;

    // 0x180abcbbf: cmp r14, rax
    *(bytes<0>*)<sym> = 0x39859db6110b4b2b;

    // 0x180abcbd2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x39859db6110b4b2c;

    // 0x180abcbdb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9646;

    // 0x180abcbe9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9602;

    // 0x180abcbf0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9676;

    // 0x180abcc18: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xedb8e1555c55efd1;

    // 0x180abcc2b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaba3dbfc83c2bbe0;

    // 0x180abccc8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t678;
    *(uint8_t*)0x7fff001fedde = t679;
    *(uint8_t*)0x7fff001feddd = t680;
    *(uint8_t*)0x7fff001feddc = t681;
    *(uint8_t*)0x7fff001feddb = t682;
    *(uint8_t*)0x7fff001fedda = t683;
    *(uint8_t*)0x7fff001fedd9 = t684;
    *(uint64_t*)0x7fff001fedd8 = v9813;

    // 0x180abcd1c: cmp r11, rcx
    *(bytes<0>*)<sym> = t685;

    // 0x180abcd56: and r13d, ebx
    *(bytes<0>*)<sym> = t686;

    // 0x180abcd59: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t687;
    *(uint8_t*)0x7fff001fedb6 = t688;
    *(uint8_t*)0x7fff001fedb5 = t689;
    *(uint8_t*)0x7fff001fedb4 = t690;
    *(uint8_t*)0x7fff001fedb3 = t691;
    *(uint8_t*)0x7fff001fedb2 = t692;
    *(uint8_t*)0x7fff001fedb1 = t693;
    *(uint64_t*)0x7fff001fedb0 = v10102;

    // 0x180abcda0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t694;
    *(uint8_t*)0x7fff001fedce = t695;
    *(uint8_t*)0x7fff001fedcd = t696;
    *(uint8_t*)0x7fff001fedcc = t697;
    *(uint8_t*)0x7fff001fedcb = t698;
    *(uint8_t*)0x7fff001fedca = t699;
    *(uint8_t*)0x7fff001fedc9 = t700;
    *(uint64_t*)0x7fff001fedc8 = v10191;

    // 0x180abcdb1: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t701;
    *(uint8_t*)0x7fff001fedf6 = t702;
    *(uint8_t*)0x7fff001fedf5 = t703;
    *(uint8_t*)0x7fff001fedf4 = t704;
    *(uint8_t*)0x7fff001fedf3 = t705;
    *(uint8_t*)0x7fff001fedf2 = t706;
    *(uint8_t*)0x7fff001fedf1 = t707;
    *(uint64_t*)0x7fff001fedf0 = v10063;

    // 0x180abcdda: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t708;
    *(uint8_t*)0x7fff001fecde = t709;
    *(uint8_t*)0x7fff001fecdd = t710;
    *(uint8_t*)0x7fff001fecdc = t711;
    *(uint8_t*)0x7fff001fecdb = t712;
    *(uint8_t*)0x7fff001fecda = t713;
    *(uint8_t*)0x7fff001fecd9 = t714;
    *(uint64_t*)0x7fff001fecd8 = v10178;

    // 0x180abce13: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t715;
    *(uint8_t*)0x7fff001fecf6 = t716;
    *(uint8_t*)0x7fff001fecf5 = t717;
    *(uint8_t*)0x7fff001fecf4 = t718;
    *(uint8_t*)0x7fff001fecf3 = t719;
    *(uint8_t*)0x7fff001fecf2 = t720;
    *(uint8_t*)0x7fff001fecf1 = t721;
    *(uint64_t*)0x7fff001fecf0 = v10333;

    // 0x180abce36: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v10385;

    // 0x180abceda: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = t722;
    *(uint8_t*)0x7fff001fecee = t723;
    *(uint8_t*)0x7fff001feced = t724;
    *(uint8_t*)0x7fff001fecec = t725;
    *(uint8_t*)0x7fff001feceb = t726;
    *(uint8_t*)0x7fff001fecea = t727;
    *(uint8_t*)0x7fff001fece9 = t728;
    *(uint64_t*)0x7fff001fece8 = v10498;

    // 0x180abcf36: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x7e;

    // 0x180abcf3d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v9764;

    // 0x180abcf51: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10718;

    // 0x180abcf5c: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10736;

    // 0x180abcf80: movzx edi, dil
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x180abcfa2: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v10440;

    // 0x180abcfb1: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t731;
    *(uint8_t*)0x7fff001fecae = t732;
    *(uint8_t*)0x7fff001fecad = t733;
    *(uint8_t*)0x7fff001fecac = t734;
    *(uint8_t*)0x7fff001fecab = t735;
    *(uint8_t*)0x7fff001fecaa = t736;
    *(uint8_t*)0x7fff001feca9 = t737;
    *(uint64_t*)0x7fff001feca8 = v10835;

    // 0x180abcfcb: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t738;
    *(uint8_t*)0x7fff001feca6 = t739;
    *(uint8_t*)0x7fff001feca5 = t740;
    *(uint8_t*)0x7fff001feca4 = t741;
    *(uint8_t*)0x7fff001feca3 = t742;
    *(uint8_t*)0x7fff001feca2 = t743;
    *(uint8_t*)0x7fff001feca1 = t744;
    *(uint64_t*)0x7fff001feca0 = v10856;

    // 0x180abcfde: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t745;
    *(uint8_t*)0x7fff001fed5e = t746;
    *(uint8_t*)0x7fff001fed5d = t747;
    *(uint8_t*)0x7fff001fed5c = t748;
    *(uint8_t*)0x7fff001fed5b = t749;
    *(uint8_t*)0x7fff001fed5a = t750;
    *(uint8_t*)0x7fff001fed59 = t751;
    *(uint64_t*)0x7fff001fed58 = v10877;

    // 0x180abcfe9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t752;
    *(uint8_t*)0x7fff001fedae = t753;
    *(uint8_t*)0x7fff001fedad = t754;
    *(uint8_t*)0x7fff001fedac = t755;
    *(uint8_t*)0x7fff001fedab = t756;
    *(uint8_t*)0x7fff001fedaa = t757;
    *(uint8_t*)0x7fff001feda9 = t758;
    *(uint64_t*)0x7fff001feda8 = v10890;

    // 0x180abcff4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t759;
    *(uint8_t*)0x7fff001feda6 = t760;
    *(uint8_t*)0x7fff001feda5 = t761;
    *(uint8_t*)0x7fff001feda4 = t762;
    *(uint8_t*)0x7fff001feda3 = t763;
    *(uint8_t*)0x7fff001feda2 = t764;
    *(uint8_t*)0x7fff001feda1 = t765;
    *(uint64_t*)0x7fff001feda0 = v10903;

    // 0x180abd002: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t766;
    *(uint8_t*)0x7fff001fecd6 = t767;
    *(uint8_t*)0x7fff001fecd5 = t768;
    *(uint8_t*)0x7fff001fecd4 = t769;
    *(uint8_t*)0x7fff001fecd3 = t770;
    *(uint8_t*)0x7fff001fecd2 = t771;
    *(uint8_t*)0x7fff001fecd1 = t772;
    *(uint64_t*)0x7fff001fecd0 = v10916;

    // 0x180abd010: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t773;
    *(uint8_t*)0x7fff001fece6 = t774;
    *(uint8_t*)0x7fff001fece5 = t775;
    *(uint8_t*)0x7fff001fece4 = t776;
    *(uint8_t*)0x7fff001fece3 = t777;
    *(uint8_t*)0x7fff001fece2 = t778;
    *(uint8_t*)0x7fff001fece1 = t779;
    *(uint64_t*)0x7fff001fece0 = v10929;

    // 0x180abd01e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t780;
    *(uint8_t*)0x7fff001fecce = t781;
    *(uint8_t*)0x7fff001feccd = t782;
    *(uint8_t*)0x7fff001feccc = t783;
    *(uint8_t*)0x7fff001feccb = t784;
    *(uint8_t*)0x7fff001fecca = t785;
    *(uint8_t*)0x7fff001fecc9 = t786;
    *(uint64_t*)0x7fff001fecc8 = v10942;

    // 0x180abd02c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t787;
    *(uint8_t*)0x7fff001fed96 = t788;
    *(uint8_t*)0x7fff001fed95 = t789;
    *(uint8_t*)0x7fff001fed94 = t790;
    *(uint8_t*)0x7fff001fed93 = t791;
    *(uint8_t*)0x7fff001fed92 = t792;
    *(uint8_t*)0x7fff001fed91 = t793;
    *(uint64_t*)0x7fff001fed90 = v10955;

    // 0x180abd03a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t794;
    *(uint8_t*)0x7fff001fee1e = t795;
    *(uint8_t*)0x7fff001fee1d = t796;
    *(uint8_t*)0x7fff001fee1c = t797;
    *(uint8_t*)0x7fff001fee1b = t798;
    *(uint8_t*)0x7fff001fee1a = t799;
    *(uint8_t*)0x7fff001fee19 = t800;
    *(uint64_t*)0x7fff001fee18 = v10968;

    // 0x180abd045: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v10981;

    // 0x180abd053: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t801;
    *(uint8_t*)0x7fff001fedbe = t802;
    *(uint8_t*)0x7fff001fedbd = t803;
    *(uint8_t*)0x7fff001fedbc = t804;
    *(uint8_t*)0x7fff001fedbb = t805;
    *(uint8_t*)0x7fff001fedba = t806;
    *(uint8_t*)0x7fff001fedb9 = t807;
    *(uint64_t*)0x7fff001fedb8 = v10994;

    // 0x180abd05e: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t808;
    *(uint8_t*)0x7fff001fecbe = t809;
    *(uint8_t*)0x7fff001fecbd = t810;
    *(uint8_t*)0x7fff001fecbc = t811;
    *(uint8_t*)0x7fff001fecbb = t812;
    *(uint8_t*)0x7fff001fecba = t813;
    *(uint8_t*)0x7fff001fecb9 = t814;
    *(uint64_t*)0x7fff001fecb8 = v11007;

    // 0x180abd074: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11022;

    // 0x180abd0ab: lea edi, [rsi + 8]
    *(bytes<0>*)<sym> = t815;

    // 0x180abd0b3: and edi, eax
    *(bytes<0>*)<sym> = t816;

    // 0x180abd0b8: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t817;
    *(uint8_t*)0x7fff001fed76 = t818;
    *(uint8_t*)0x7fff001fed75 = t819;
    *(uint8_t*)0x7fff001fed74 = t820;
    *(uint8_t*)0x7fff001fed73 = t821;
    *(uint8_t*)0x7fff001fed72 = t822;
    *(uint8_t*)0x7fff001fed71 = t823;
    *(uint64_t*)0x7fff001fed70 = v9600;

    // 0x180abd0c5: cmp edi, 8
    *(bytes<0>*)<sym> = t824;

    // 0x180abd0cb: add r11d, ebx
    *(bytes<0>*)<sym> = t825;

    // 0x180abd0df: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t826;

    // 0x180abd0ea: and r15d, ebx
    *(bytes<0>*)<sym> = t827;

    // 0x180abd0ed: add r15d, esi
    *(bytes<0>*)<sym> = t828;

    // 0x180abd110: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xedb8e1555c55efd2;

    // 0x180abd125: mov word ptr [rbp - 0x20], si
    *(uint16_t*)0x7fff001fee10 = 0xfef0;

    // 0x180abd1d2: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v11426;

    // 0x180abd1e0: mov qword ptr [r8 + rdi], rax
    *(uint64_t*)0x7fff001fed80 = v11426;

    // 0x180abd232: mov qword ptr [r8 + rdi], rbx
    *(uint64_t*)0x7fff001fed80 = v11518;

    // 0x180abd279: mov dword ptr [r11 + rbx], edi
    *(uint32_t*)0x7fff001fed80 = 0xe61d2a7e;

    // 0x180abd292: cmp edi, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x180abd2ac: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180abd305: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v11803;

    // 0x180abd356: cmp r15, rdi
    *(bytes<0>*)<sym> = v11869;

    // 0x180abd3a8: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v12016;

    // 0x180abd42c: mov qword ptr [r11 + r10], rdi
    *(uint8_t*)0x7fff001fed87 = t829;
    *(uint8_t*)0x7fff001fed86 = t830;
    *(uint8_t*)0x7fff001fed85 = t831;
    *(uint8_t*)0x7fff001fed84 = t832;
    *(uint8_t*)0x7fff001fed83 = t833;
    *(uint8_t*)0x7fff001fed82 = t834;
    *(uint8_t*)0x7fff001fed81 = t835;
    *(uint64_t*)0x7fff001fed80 = v12173;

    // 0x180abd480: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11243;

    // 0x180abd4d6: mov qword ptr [rdi + r10], r8
    *(uint64_t*)0x7fff001fed80 = v12380;

    // 0x180abd597: mov word ptr [rsi + r8], ax
    *(uint16_t*)0x7fff001fed80 = 0xfef0;

    // 0x180abd5c9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t836;
    *(uint8_t*)0x7fff001fee26 = t837;
    *(uint8_t*)0x7fff001fee25 = t838;
    *(uint8_t*)0x7fff001fee24 = t839;
    *(uint8_t*)0x7fff001fee23 = t840;
    *(uint8_t*)0x7fff001fee22 = t841;
    *(uint8_t*)0x7fff001fee21 = t842;
    *(uint64_t*)0x7fff001fee20 = v12654;

    // 0x180abd5ea: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t843;
    *(uint8_t*)0x7fff001fee0e = t844;
    *(uint8_t*)0x7fff001fee0d = t845;
    *(uint8_t*)0x7fff001fee0c = t846;
    *(uint8_t*)0x7fff001fee0b = t847;
    *(uint8_t*)0x7fff001fee0a = t848;
    *(uint8_t*)0x7fff001fee09 = t849;
    *(uint64_t*)0x7fff001fee08 = v12692;

    // 0x180abd60b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t850;
    *(uint8_t*)0x7fff001fee16 = t851;
    *(uint8_t*)0x7fff001fee15 = t852;
    *(uint8_t*)0x7fff001fee14 = t853;
    *(uint8_t*)0x7fff001fee13 = t854;
    *(uint8_t*)0x7fff001fee12 = t855;
    *(uint8_t*)0x7fff001fee11 = t856;
    *(uint64_t*)0x7fff001fee10 = v12730;

    // 0x180abd62c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t857;
    *(uint8_t*)0x7fff001fee1e = t858;
    *(uint8_t*)0x7fff001fee1d = t859;
    *(uint8_t*)0x7fff001fee1c = t860;
    *(uint8_t*)0x7fff001fee1b = t861;
    *(uint8_t*)0x7fff001fee1a = t862;
    *(uint8_t*)0x7fff001fee19 = t863;
    *(uint64_t*)0x7fff001fee18 = v12768;

    // 0x180abd745: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x6f;
    *(uint8_t*)0x7fff001fed56 = 0xf4;
    *(uint8_t*)0x7fff001fed55 = 0xfc;
    *(uint8_t*)0x7fff001fed54 = 0xce;
    *(uint8_t*)0x7fff001fed53 = 0x59;
    *(uint8_t*)0x7fff001fed52 = 0xb3;
    *(uint8_t*)0x7fff001fed51 = 0x6c;
    *(uint64_t*)0x7fff001fed50 = v12633;

    // 0x180abd785: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13101;

    // 0x180abd791: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v13118;

    // 0x180abd79d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v13135;

    // 0x180abd7a9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v13152;

    // 0x180abd7b1: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13167;

    // 0x180abd7bc: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13182;

    // 0x180abd7c7: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13197;

    // 0x180abd7d2: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v13212;

    // 0x180abd7dd: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13227;

    // 0x180abd7ec: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13246;

    // 0x180abd7f7: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13261;

    // 0x180abd810: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13288;

    // 0x180abd954: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13642;

    // 0x180abd99a: and r8d, r9d
    *(bytes<0>*)<sym> = t864;

    // 0x180abd9a7: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t865;
    *(uint8_t*)0x7fff001fed06 = t866;
    *(uint8_t*)0x7fff001fed05 = t867;
    *(uint8_t*)0x7fff001fed04 = t868;
    *(uint8_t*)0x7fff001fed03 = t869;
    *(uint8_t*)0x7fff001fed02 = t870;
    *(uint8_t*)0x7fff001fed01 = t871;
    *(uint64_t*)0x7fff001fed00 = v13751;

    // 0x180abd9ea: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13832;

    // 0x180abdac9: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t872;
    *(uint8_t*)0x7fff001fee0e = t873;
    *(uint8_t*)0x7fff001fee0d = t874;
    *(uint8_t*)0x7fff001fee0c = t875;
    *(uint8_t*)0x7fff001fee0b = t876;
    *(uint8_t*)0x7fff001fee0a = t877;
    *(uint8_t*)0x7fff001fee09 = t878;
    *(uint64_t*)0x7fff001fee08 = v14219;

    // 0x180abdb16: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t879;
    *(uint8_t*)0x7fff001fee16 = t880;
    *(uint8_t*)0x7fff001fee15 = t881;
    *(uint8_t*)0x7fff001fee14 = t882;
    *(uint8_t*)0x7fff001fee13 = t883;
    *(uint8_t*)0x7fff001fee12 = t884;
    *(uint8_t*)0x7fff001fee11 = t885;
    *(uint64_t*)0x7fff001fee10 = v14316;

    // 0x180abdb7e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t886;
    *(uint8_t*)0x7fff001fedce = t887;
    *(uint8_t*)0x7fff001fedcd = t888;
    *(uint8_t*)0x7fff001fedcc = t889;
    *(uint8_t*)0x7fff001fedcb = t890;
    *(uint8_t*)0x7fff001fedca = t891;
    *(uint8_t*)0x7fff001fedc9 = t892;
    *(uint64_t*)0x7fff001fedc8 = v14440;

    // 0x180abdba7: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t893;
    *(uint8_t*)0x7fff001fedde = t894;
    *(uint8_t*)0x7fff001feddd = t895;
    *(uint8_t*)0x7fff001feddc = t896;
    *(uint8_t*)0x7fff001feddb = t897;
    *(uint8_t*)0x7fff001fedda = t898;
    *(uint8_t*)0x7fff001fedd9 = t899;
    *(uint64_t*)0x7fff001fedd8 = v13801;

    // 0x180abdbd2: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14161;

    // 0x180abdbdf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14581;

    // 0x180abdbe6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14599;

    // 0x180abdbf4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t900;
    *(uint8_t*)0x7fff001fedae = t901;
    *(uint8_t*)0x7fff001fedad = t902;
    *(uint8_t*)0x7fff001fedac = t903;
    *(uint8_t*)0x7fff001fedab = t904;
    *(uint8_t*)0x7fff001fedaa = t905;
    *(uint8_t*)0x7fff001feda9 = t906;
    *(uint64_t*)0x7fff001feda8 = v14623;

    // 0x180abdc12: and eax, r12d
    *(bytes<0>*)<sym> = t907;

    // 0x180abdc15: or eax, r11d
    *(bytes<0>*)<sym> = t908;

    // 0x180abdc7a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t909;
    *(uint8_t*)0x7fff001feda6 = t910;
    *(uint8_t*)0x7fff001feda5 = t911;
    *(uint8_t*)0x7fff001feda4 = t912;
    *(uint8_t*)0x7fff001feda3 = t913;
    *(uint8_t*)0x7fff001feda2 = t914;
    *(uint8_t*)0x7fff001feda1 = t915;
    *(uint64_t*)0x7fff001feda0 = v14822;

    // 0x180abdce4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t916;
    *(uint8_t*)0x7fff001fedc6 = t917;
    *(uint8_t*)0x7fff001fedc5 = t918;
    *(uint8_t*)0x7fff001fedc4 = t919;
    *(uint8_t*)0x7fff001fedc3 = t920;
    *(uint8_t*)0x7fff001fedc2 = t921;
    *(uint8_t*)0x7fff001fedc1 = t922;
    *(uint64_t*)0x7fff001fedc0 = v14954;

    // 0x180abdd1d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t923;
    *(uint8_t*)0x7fff001fed96 = t924;
    *(uint8_t*)0x7fff001fed95 = t925;
    *(uint8_t*)0x7fff001fed94 = t926;
    *(uint8_t*)0x7fff001fed93 = t927;
    *(uint8_t*)0x7fff001fed92 = t928;
    *(uint8_t*)0x7fff001fed91 = t929;
    *(uint64_t*)0x7fff001fed90 = v15047;

    // 0x180abdd64: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t930;
    *(uint8_t*)0x7fff001fedf6 = t931;
    *(uint8_t*)0x7fff001fedf5 = t932;
    *(uint8_t*)0x7fff001fedf4 = t933;
    *(uint8_t*)0x7fff001fedf3 = t934;
    *(uint8_t*)0x7fff001fedf2 = t935;
    *(uint8_t*)0x7fff001fedf1 = t936;
    *(uint64_t*)0x7fff001fedf0 = v15111;

    // 0x180abdd6f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t937;
    *(uint8_t*)0x7fff001fede6 = t938;
    *(uint8_t*)0x7fff001fede5 = t939;
    *(uint8_t*)0x7fff001fede4 = t940;
    *(uint8_t*)0x7fff001fede3 = t941;
    *(uint8_t*)0x7fff001fede2 = t942;
    *(uint8_t*)0x7fff001fede1 = t943;
    *(uint64_t*)0x7fff001fede0 = v15134;

    // 0x180abdd97: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x180abdde5: cmp r9d, 0x75e911
    *(bytes<0>*)<sym> = 0xfff842bf;

    // 0x180abddf0: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x7842bf;

    // 0x180abde1c: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xff9f7fde;

    // 0x180abde4d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x7bd3a0;

    // 0x180abde54: cmp r8d, 0x42c60
    *(bytes<0>*)<sym> = 0xfffbd3a1;

    // 0x180abde64: cmp r13d, 0x55326b
    *(bytes<0>*)<sym> = 0xfffbd3a1;

    // 0x180abde84: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0xffdddbbf;

    // 0x180abde92: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x5ddbbf;

    // 0x180abdec8: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t944;
    *(uint8_t*)0x7fff001fee06 = t945;
    *(uint8_t*)0x7fff001fee05 = t946;
    *(uint8_t*)0x7fff001fee04 = t947;
    *(uint8_t*)0x7fff001fee03 = t948;
    *(uint8_t*)0x7fff001fee02 = t949;
    *(uint8_t*)0x7fff001fee01 = t950;
    *(uint64_t*)0x7fff001fee00 = v15668;

    // 0x180abdecc: sub qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t951;
    *(uint8_t*)0x7fff001fedf6 = t952;
    *(uint8_t*)0x7fff001fedf5 = t953;
    *(uint8_t*)0x7fff001fedf4 = t954;
    *(uint8_t*)0x7fff001fedf3 = t955;
    *(uint8_t*)0x7fff001fedf2 = t956;
    *(uint8_t*)0x7fff001fedf1 = t957;
    *(uint64_t*)0x7fff001fedf0 = t421;

    // 0x180abdf02: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v15765;

    // 0x180abdf7d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t958;
    *(uint8_t*)0x7fff001fee06 = t959;
    *(uint8_t*)0x7fff001fee05 = t960;
    *(uint8_t*)0x7fff001fee04 = t961;
    *(uint8_t*)0x7fff001fee03 = t962;
    *(uint8_t*)0x7fff001fee02 = t963;
    *(uint8_t*)0x7fff001fee01 = t964;
    *(uint64_t*)0x7fff001fee00 = v15914;

    // 0x180abdf88: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t965;
    *(uint8_t*)0x7fff001fedf6 = t966;
    *(uint8_t*)0x7fff001fedf5 = t967;
    *(uint8_t*)0x7fff001fedf4 = t968;
    *(uint8_t*)0x7fff001fedf3 = t969;
    *(uint8_t*)0x7fff001fedf2 = t970;
    *(uint8_t*)0x7fff001fedf1 = t971;
    *(uint64_t*)0x7fff001fedf0 = v15931;

    // 0x180abdf9b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t972;
    *(uint8_t*)0x7fff001fedfe = t973;
    *(uint8_t*)0x7fff001fedfd = t974;
    *(uint8_t*)0x7fff001fedfc = t975;
    *(uint8_t*)0x7fff001fedfb = t976;
    *(uint8_t*)0x7fff001fedfa = t977;
    *(uint8_t*)0x7fff001fedf9 = t978;
    *(uint64_t*)0x7fff001fedf8 = v15964;

    // 0x180abdfb6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t979;
    *(uint8_t*)0x7fff001fedd6 = t980;
    *(uint8_t*)0x7fff001fedd5 = t981;
    *(uint8_t*)0x7fff001fedd4 = t982;
    *(uint8_t*)0x7fff001fedd3 = t983;
    *(uint8_t*)0x7fff001fedd2 = t984;
    *(uint8_t*)0x7fff001fedd1 = t985;
    *(uint64_t*)0x7fff001fedd0 = v16001;

    // 0x180abdfcb: cmp r8, r9
    *(bytes<0>*)<sym> = v15782;

    // 0x180abdfe1: cmp rsi, r9
    *(bytes<0>*)<sym> = v15843;

    // 0x180abdfef: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = t986;
    *(uint8_t*)0x7fff001fee46 = t987;
    *(uint8_t*)0x7fff001fee45 = t988;
    *(uint8_t*)0x7fff001fee44 = t989;
    *(uint8_t*)0x7fff001fee43 = t990;
    *(uint8_t*)0x7fff001fee42 = t991;
    *(uint8_t*)0x7fff001fee41 = t992;
    *(uint64_t*)0x7fff001fee40 = v16103;

    // 0x180abdff9: mov qword ptr [r9 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t993;
    *(uint8_t*)0x7fff001fee7e = t994;
    *(uint8_t*)0x7fff001fee7d = t995;
    *(uint8_t*)0x7fff001fee7c = t996;
    *(uint8_t*)0x7fff001fee7b = t997;
    *(uint8_t*)0x7fff001fee7a = t998;
    *(uint8_t*)0x7fff001fee79 = t999;
    *(uint64_t*)0x7fff001fee78 = v16116;

    // 0x180abe004: mov qword ptr [r9 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t1000;
    *(uint8_t*)0x7fff001feebe = t1001;
    *(uint8_t*)0x7fff001feebd = t1002;
    *(uint8_t*)0x7fff001feebc = t1003;
    *(uint8_t*)0x7fff001feebb = t1004;
    *(uint8_t*)0x7fff001feeba = t1005;
    *(uint8_t*)0x7fff001feeb9 = t1006;
    *(uint64_t*)0x7fff001feeb8 = v16129;

    // 0x180abe00e: mov qword ptr [r9 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1007;
    *(uint8_t*)0x7fff001feec6 = t1008;
    *(uint8_t*)0x7fff001feec5 = t1009;
    *(uint8_t*)0x7fff001feec4 = t1010;
    *(uint8_t*)0x7fff001feec3 = t1011;
    *(uint8_t*)0x7fff001feec2 = t1012;
    *(uint8_t*)0x7fff001feec1 = t1013;
    *(uint64_t*)0x7fff001feec0 = v16150;

    // 0x180abe031: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180abe03f: and ecx, r15d
    *(bytes<0>*)<sym> = t1014;

    // 0x180abe042: cmp r12, r13
    *(bytes<0>*)<sym> = t1015;

    // 0x180abe045: adc eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1016;

    // 0x180abe04f: mov qword ptr [r9 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t1017;
    *(uint8_t*)0x7fff001fef0e = t1018;
    *(uint8_t*)0x7fff001fef0d = t1019;
    *(uint8_t*)0x7fff001fef0c = t1020;
    *(uint8_t*)0x7fff001fef0b = t1021;
    *(uint8_t*)0x7fff001fef0a = t1022;
    *(uint8_t*)0x7fff001fef09 = t1023;
    *(uint64_t*)0x7fff001fef08 = v16247;

    // 0x180abe065: cmp r12, rdi
    *(bytes<0>*)<sym> = t1024;

    // 0x180abe068: sbb eax, ecx
    *(bytes<0>*)<sym> = t1025;

    // 0x180abe0a0: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1026;
    *(uint8_t*)0x7fff001fefb6 = t1027;
    *(uint8_t*)0x7fff001fefb5 = t1028;
    *(uint8_t*)0x7fff001fefb4 = t1029;
    *(uint8_t*)0x7fff001fefb3 = t1030;
    *(uint8_t*)0x7fff001fefb2 = t1031;
    *(uint8_t*)0x7fff001fefb1 = t1032;
    *(uint64_t*)0x7fff001fefb0 = v16371;

    // 0x180abe0ae: mov qword ptr [r9 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t1033;
    *(uint8_t*)0x7fff001fefbe = t1034;
    *(uint8_t*)0x7fff001fefbd = t1035;
    *(uint8_t*)0x7fff001fefbc = t1036;
    *(uint8_t*)0x7fff001fefbb = t1037;
    *(uint8_t*)0x7fff001fefba = t1038;
    *(uint8_t*)0x7fff001fefb9 = t1039;
    *(uint64_t*)0x7fff001fefb8 = v16390;

    // 0x180abe12f: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1040;
    *(uint8_t*)0x7fff001fefde = t1041;
    *(uint8_t*)0x7fff001fefdd = t1042;
    *(uint8_t*)0x7fff001fefdc = t1043;
    *(uint8_t*)0x7fff001fefdb = t1044;
    *(uint8_t*)0x7fff001fefda = t1045;
    *(uint8_t*)0x7fff001fefd9 = t1046;
    *(uint64_t*)0x7fff001fefd8 = v16513;

    // 0x1803dea49: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x1803dea4e;

    // 0x1803dea56: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x1803dea58;

    // 0x91aa1770e58dabae: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1047;
    *(uint8_t*)0x91aa1770e58dabae = t1047;

    // 0x91aa1770e58dabb0: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1048;
    *(uint8_t*)0x91aa1770e58dabae = t1048;

    // 0x91aa1770e58dabb2: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1049;
    *(uint8_t*)0x91aa1770e58dabae = t1049;

    // 0x91aa1770e58dabb4: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1050;
    *(uint8_t*)0x91aa1770e58dabae = t1050;

    // 0x91aa1770e58dabb6: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1051;
    *(uint8_t*)0x91aa1770e58dabae = t1051;

    // 0x91aa1770e58dabb8: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1052;
    *(uint8_t*)0x91aa1770e58dabae = t1052;

    // 0x91aa1770e58dabba: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1053;
    *(uint8_t*)0x91aa1770e58dabae = t1053;

    // 0x91aa1770e58dabbc: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1054;
    *(uint8_t*)0x91aa1770e58dabae = t1054;

    // 0x91aa1770e58dabbe: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1055;
    *(uint8_t*)0x91aa1770e58dabae = t1055;

    // 0x91aa1770e58dabc0: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1056;
    *(uint8_t*)0x91aa1770e58dabae = t1056;

    // 0x91aa1770e58dabc2: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1057;
    *(uint8_t*)0x91aa1770e58dabae = t1057;

    // 0x91aa1770e58dabc4: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1058;
    *(uint8_t*)0x91aa1770e58dabae = t1058;

    // 0x91aa1770e58dabc6: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1059;
    *(uint8_t*)0x91aa1770e58dabae = t1059;

    // 0x91aa1770e58dabc8: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1060;
    *(uint8_t*)0x91aa1770e58dabae = t1060;

    // 0x91aa1770e58dabca: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1061;
    *(uint8_t*)0x91aa1770e58dabae = t1061;

    // 0x91aa1770e58dabcc: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1062;
    *(uint8_t*)0x91aa1770e58dabae = t1062;

    // 0x91aa1770e58dabce: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1063;
    *(uint8_t*)0x91aa1770e58dabae = t1063;

    // 0x91aa1770e58dabd0: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1064;
    *(uint8_t*)0x91aa1770e58dabae = t1064;

    // 0x91aa1770e58dabd2: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1065;
    *(uint8_t*)0x91aa1770e58dabae = t1065;

    // 0x91aa1770e58dabd4: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1066;
    *(uint8_t*)0x91aa1770e58dabae = t1066;

    // 0x91aa1770e58dabd6: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1067;
    *(uint8_t*)0x91aa1770e58dabae = t1067;

    // 0x91aa1770e58dabd8: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1068;
    *(uint8_t*)0x91aa1770e58dabae = t1068;

    // 0x91aa1770e58dabda: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1069;
    *(uint8_t*)0x91aa1770e58dabae = t1069;

    // 0x91aa1770e58dabdc: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1070;
    *(uint8_t*)0x91aa1770e58dabae = t1070;

    // 0x91aa1770e58dabde: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1071;
    *(uint8_t*)0x91aa1770e58dabae = t1071;

    // 0x91aa1770e58dabe0: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1072;
    *(uint8_t*)0x91aa1770e58dabae = t1072;

    // 0x91aa1770e58dabe2: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1073;
    *(uint8_t*)0x91aa1770e58dabae = t1073;

    // 0x91aa1770e58dabe4: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1074;
    *(uint8_t*)0x91aa1770e58dabae = t1074;

    // 0x91aa1770e58dabe6: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1075;
    *(uint8_t*)0x91aa1770e58dabae = t1075;

    // 0x91aa1770e58dabe8: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1076;
    *(uint8_t*)0x91aa1770e58dabae = t1076;

    // 0x91aa1770e58dabea: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1077;
    *(uint8_t*)0x91aa1770e58dabae = t1077;

    // 0x91aa1770e58dabec: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1078;
    *(uint8_t*)0x91aa1770e58dabae = t1078;

    // 0x91aa1770e58dabee: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1079;
    *(uint8_t*)0x91aa1770e58dabae = t1079;

    // 0x91aa1770e58dabf0: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1080;
    *(uint8_t*)0x91aa1770e58dabae = t1080;

    // 0x91aa1770e58dabf2: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1081;
    *(uint8_t*)0x91aa1770e58dabae = t1081;

    // 0x91aa1770e58dabf4: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1082;
    *(uint8_t*)0x91aa1770e58dabae = t1082;

    // 0x91aa1770e58dabf6: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1083;
    *(uint8_t*)0x91aa1770e58dabae = t1083;

    // 0x91aa1770e58dabf8: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1084;
    *(uint8_t*)0x91aa1770e58dabae = t1084;

    // 0x91aa1770e58dabfa: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1085;
    *(uint8_t*)0x91aa1770e58dabae = t1085;

    // 0x91aa1770e58dabfc: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1086;
    *(uint8_t*)0x91aa1770e58dabae = t1086;

    // 0x91aa1770e58dabfe: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1087;
    *(uint8_t*)0x91aa1770e58dabae = t1087;
```
