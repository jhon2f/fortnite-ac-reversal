# Devirtualized pseudocode — chain bdll_1803d816a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d816a` |
| seed | `0x7b6391553b5752a3` |
| insns_emulated | `4000` |
| expected_insns | `1486` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1811f75e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3559 |
| raw mem_writes | 2960 |
| stmts after lifting | 6519 |
| constant-only writes before fold | 4123 |
| constant-only writes after fold  | 4123 |
| byte-stores coalesced | 300 |
| stmts killed by DCE | 3352 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x6c658556c0cfeebe
   rdx = 0x0
   r12 = 0x6652e47cb2bb9861
   r13 = 0x23b51cbc40b0f3fa
   rsp = 0x7fff001fec88
   rip = 0x1811f75eb
```

## CSE common sub-expressions

```
    t1 = (v2861 + v2055)
    t2 = (v2933 - v2918)
    t3 = (v2960 + v2952)
    t4 = (v2995 ^ v2058)
    t5 = (v7295 ^ v7291)
    t6 = (v7297 * v7291)
    t7 = (v7308 >> 0x3c)
    t8 = (v7317 >> 0x20)
    t9 = (v7319 >> (zext<64>(extract<7:0>(v7310)) & 0x3f))
   t10 = (v7335 ^ v7333)
   t11 = (v7337 * v7333)
   t12 = (v7348 >> 0x3c)
   t13 = (v7357 >> 0x20)
   t14 = (v7359 >> (zext<64>(extract<7:0>(v7350)) & 0x3f))
   t15 = (v7326 ^ v7304)
   t16 = (v7373 * v7291)
   t17 = (v7366 ^ v7344)
   t18 = (v7384 * v7333)
   t19 = (v7380 ^ v7391)
   t20 = (v7402 ^ v7395)
   t21 = (v7413 ^ v7411)
   t22 = (v7415 * v7411)
   t23 = (v7426 >> 0x3c)
   t24 = (v7435 >> 0x20)
   t25 = (v7437 >> (zext<64>(extract<7:0>(v7428)) & 0x3f))
   t26 = (v7444 ^ v7422)
   t27 = (v7451 * v7411)
   t28 = (v7458 ^ v7391)
   t29 = (v7469 ^ v7462)
   t30 = (v7471 | v7404)
   t31 = concat(0x0, ((v7514 == 1) ? 0x1 : 0x0))
   t32 = (v7520 ^ v7518)
   t33 = (v7522 * v7518)
   t34 = (v7533 >> 0x3c)
   t35 = (v7542 >> 0x20)
   t36 = (v7544 >> (zext<64>(extract<7:0>(v7535)) & 0x3f))
   t37 = (v7551 ^ v7529)
   t38 = (v7558 * v7518)
   t39 = (v7565 ^ v7391)
   t40 = concat(0x0, ((v7591 == 1) ? 0x1 : 0x0))
   t41 = (v7605 ^ v7603)
   t42 = (v7607 * v7603)
   t43 = (v7618 >> 0x3c)
   t44 = (v7627 >> 0x20)
   t45 = (v7629 >> (zext<64>(extract<7:0>(v7620)) & 0x3f))
   t46 = zext<?>(v7645)
   t47 = (v7636 ^ v7614)
   t48 = (v7664 * v7603)
   t49 = (v7671 ^ v7391)
   t50 = (v7703 + v7682)
   t51 = (v7705 + v7699)
   t52 = (v7713 * v7646)
   t53 = (v7699 - v7721)
   t54 = (v7733 + v7725)
   t55 = (v7861 + v7813)
   t56 = (v7725 + v8208)
   t57 = (v8250 + v8242)
   t58 = (v8260 + v7721)
   t59 = (v8292 + v8284)
   t60 = -(v8549)
   t61 = (v8557 * v7646)
   t62 = -(v8545)
   t63 = (v8791 - v8565)
   t64 = (v9024 - v8565)
   t65 = (v8565 + v8545)
   t66 = (v8535 - v9040)
   t67 = zext<?>(v9231)
   t68 = (v9241 - v9239)
   t69 = (v9251 * v9243)
   t70 = (v9258 + v9239)
   t71 = (v9398 - v9396)
   t72 = (v9392 + v9410)
   t73 = -(v9422)
   t74 = (v9434 * v9213)
   t75 = -(v9424)
   t76 = (v9426 - v9382)
   t77 = (v9606 + v9598)
   t78 = (v9554 - v9436)
   t79 = (v9614 - v9436)
   t80 = (v9436 + v9410)
   t81 = (v9400 - v9638)
   t82 = (v9638 + v9396)
   t83 = -(v9937)
   t84 = (v9945 * v9977)
   t85 = -(v9933)
   t86 = (v9991 - v9979)
   t87 = (v10024 - v9979)
   t88 = (v9979 + v9933)
   t89 = (v10048 - v10040)
   t90 = (v10177 * v9977)
   t91 = (v9929 - v10185)
   t92 = (v10197 + v10189)
   t93 = (v10229 * v10231)
   t94 = (v10298 * v9977)
   t95 = (v10282 - v10306)
   t96 = -(v10306)
   t97 = -(v10322)
   t98 = (v10457 + v7675)
   t99 = (v10459 * v9977)
  t100 = (v10471 - v10467)
  t101 = (v10485 - v10467)
  t102 = (v10505 + v10503)
  t103 = (v10467 + v2792)
  t104 = (v10531 + v10523)
  t105 = (v10582 + v10574)
  t106 = (v10604 + v10596)
  t107 = (v10185 + v10566)
  t108 = (v10642 + v8306)
  t109 = (v10658 + v10650)
  t110 = (v10733 ^ v10731)
  t111 = concat(0x0, (((~(v10753) & ~(v10757)) == 1) ? 0x1 : 0x0))
  t112 = (v10772 ^ v10731)
  t113 = (v10774 - v10735)
  t114 = (v10789 + v10781)
  t115 = (v10791 * v10759)
  t116 = (v10735 + v10716)
  t117 = (v10803 + v10799)
  t118 = (v10830 * v10718)
  t119 = (v10838 ^ v10836)
  t120 = (v10853 * v10836)
  t121 = (v10864 >> 0x3c)
  t122 = (v10873 >> 0x20)
  t123 = (v10875 >> (zext<64>(extract<7:0>(v10866)) & 0x3f))
  t124 = (v10882 ^ v10860)
  t125 = (v10889 * v10836)
  t126 = (v10904 ^ v10902)
  t127 = (v10906 * v10902)
  t128 = (v10917 >> 0x3c)
  t129 = (v10926 >> 0x20)
  t130 = (v10928 >> (zext<64>(extract<7:0>(v10919)) & 0x3f))
  t131 = (v10948 ^ v10913)
  t132 = (v10955 * v10902)
  t133 = (v11100 ^ v10731)
  t134 = (v11143 - v11102)
  t135 = (v11153 + v11145)
  t136 = (v10900 ^ v10975)
  t137 = (v11094 + v11163)
  t138 = (v11610 ^ v11109)
  t139 = (v11135 - v11612)
  t140 = (v11667 + v11619)
  t141 = (v12185 + v12181)
  t142 = (v11612 - v11102)
  t143 = (v12195 - v11932)
  t144 = (v12187 + v12203)
  t145 = (v11102 + v10716)
  t146 = (v12219 + v11932)
  t147 = (v12211 * v10759)
  t148 = (v12227 + v12235)
  t149 = (v15361 ^ v15357)
  t150 = (v15363 * v15357)
  t151 = (v15374 >> 0x3c)
  t152 = (v15383 >> 0x20)
  t153 = (v15385 >> (zext<64>(extract<7:0>(v15376)) & 0x3f))
  t154 = (v15392 ^ v15370)
  t155 = (v15399 * v15357)
  t156 = -(v15418)
  t157 = (v15441 - v15416)
  t158 = (v15406 ^ v15451)
  t159 = (v15460 ^ v15453)
  t160 = concat(0x0, ((v15474 == 1) ? 0x1 : 0x0))
  t161 = (v15491 ^ v15489)
  t162 = (v15495 * v15489)
  t163 = (v15506 >> 0x3c)
  t164 = (v15515 >> 0x20)
  t165 = (v15517 >> (zext<64>(extract<7:0>(v15508)) & 0x3f))
  t166 = (v15524 ^ v15502)
  t167 = (v15545 * v15489)
  t168 = (v15552 ^ v15451)
  t169 = (v15565 ^ v15556)
  t170 = (v15576 ^ v15574)
  t171 = (v15578 * v15574)
  t172 = (v15589 >> 0x3c)
  t173 = (v15598 >> 0x20)
  t174 = (v15600 >> (zext<64>(extract<7:0>(v15591)) & 0x3f))
  t175 = (v15607 ^ v15585)
  t176 = (v15614 * v15574)
  t177 = (v15621 ^ v15563)
  t178 = (v15632 ^ v15625)
  t179 = (v15634 | v15567)
  t180 = (v15469 | v15641)
  t181 = concat(extract<63:8>(v15591), ((v15653 == 0) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v15591), (((v15653 == 0) ? 0x1 : 0x0) | v13248))
  t183 = zext<?>(v15665)
  t184 = (v15443 * v15666)
  t185 = (v15683 - v15679)
  t186 = (v15693 + v15685)
  t187 = (v15685 - v15703)
  t188 = (v15715 + v15707)
  t189 = zext<?>(v15725)
  t190 = concat(extract<63:8>(v15726), ((((~(v10753) & ~(v10757)) == 1) ? 0x1 : 0x0) & v11119))
  t191 = concat(0x0, (0x1 & (((~(v10753) & ~(v10757)) == 1) ? 0x1 : 0x0)))
  t192 = zext<?>(v15743)
  t193 = zext<?>(v15758)
  t194 = (v15759 | v15744)
  t195 = (v15717 * v15772)
  t196 = (v15707 - v15790)
  t197 = (v15842 + v15794)
  t198 = zext<?>(v16007)
  t199 = (v15844 * v16008)
  t200 = (v16186 - v11163)
  t201 = (v16212 - v15679)
  t202 = (v16214 - v15703)
  t203 = (v16222 - v15790)
  t204 = (v16230 - v16021)
  t205 = (v16246 + v16238)
  t206 = (v15679 + v11181)
  t207 = (v16256 + v15703)
  t208 = (v16264 + v15790)
  t209 = (v16272 + v16021)
  t210 = (v16288 + v16280)
  t211 = concat(0x0, ((v16434 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v16440)
  t213 = (v16469 * v16441)
  t214 = -(v16475)
  t215 = (v16591 - v16471)
  t216 = (v16475 + v16601)
  t217 = (v16593 - v16601)
  t218 = -(v16605)
  t219 = (v16854 - v16634)
  t220 = (v16862 * v15744)
  t221 = (v17071 - v16634)
  t222 = (v16634 + v16870)
  t223 = (v17079 - v16870)
  t224 = (v16605 + v17087)
  t225 = (v17105 - v17087)
  t226 = (v17089 * v15759)
  t227 = (v17097 + v17115)
  t228 = (v17107 - v17115)
  t229 = (v17127 * v17137)
  t230 = (v17144 + v17119)
  t231 = (v17169 & v17171)
  t232 = (v17173 + v17173)
  t233 = (v17167 + v17171)
  t234 = (v17188 - v17180)
  t235 = (v17200 >> 0x28)
  t236 = (v17209 >> 0x28)
  t237 = zext<?>(v17218)
  t238 = (v17226 & v17228)
  t239 = (v17190 & v17228)
  t240 = (v17244 >> 0x29)
  t241 = (v17253 >> 0x29)
  t242 = zext<?>(v17272)
  t243 = (v17192 & v17228)
  t244 = zext<?>(v17296)
  t245 = (v17297 << 0x29)
  t246 = (v17305 | v17281)
  t247 = (v17319 * v17321)
  t248 = (v17323 - v17312)
  t249 = zext<?>(v17345)
  t250 = (v17346 | v17353)
  t251 = (v17355 * v17327)
  t252 = (v17362 + v17312)
  t253 = (v17374 ^ v17171)
  t254 = (v17376 - v17366)
  t255 = (v17383 * v15772)
  t256 = (v17321 - v17366)
  t257 = (v17366 + v17391)
  t258 = (v17395 - v17391)
  t259 = (v17411 * v17137)
  t260 = (v17419 + v17403)
  t261 = (v17531 - v17483)
  t262 = (v17552 * v17343)
  t263 = (v17560 - v17554)
  t264 = (v17533 - v17554)
  t265 = (v17554 + v17483)
  t266 = (v17499 + v17562)
  t267 = (v17578 + v17588)
  t268 = (v17570 - v17588)
  t269 = (v17562 - v17588)
  t270 = (v17799 + v17755)
  t271 = (v17755 + v17737)
  t272 = (v17815 - v17610)
  t273 = (v17817 * v15744)
  t274 = (v17807 - v17610)
  t275 = (v17610 + v17825)
  t276 = (v17829 - v17825)
  t277 = (v17592 + v17837)
  t278 = (v17600 - v17837)
  t279 = (v17839 * v15759)
  t280 = (v17847 + v17863)
  t281 = (v17855 - v17863)
  t282 = (v17875 * v17137)
  t283 = (v17883 + v17867)
  t284 = zext<?>(v17908)
  t285 = concat(extract<63:8>(v17909), (extract<7:0>(v17906) ^ 0x6c))
  t286 = concat(extract<63:8>(v17909), ((extract<7:0>(v17906) ^ 0x6c) + 0xf0))
  t287 = (v17947 * v17558)
  t288 = -(v17964)
  t289 = (v17951 + v17991)
  t290 = (v17949 - v17995)
  t291 = (v18022 - v18024)
  t292 = (v18034 * v17558)
  t293 = (v18024 + v18036)
  t294 = (v17523 - v18036)
  t295 = (v18036 + v18101)
  t296 = (v18026 - v18116)
  t297 = (v18145 - v11163)
  t298 = (v18165 * v15666)
  t299 = (v18171 + v18167)
  t300 = concat(extract<63:8>(v18191), (extract<7:0>(v18191) ^ 0x89))
  t301 = concat(extract<63:8>(v18191), ((extract<7:0>(v18191) ^ 0x89) + 0x15))
  t302 = zext<?>(v18208)
  t303 = -(v18220)
  t304 = (v18222 - v18187)
  t305 = (v18230 - v17991)
  t306 = (v18238 * v18246)
  t307 = (v18185 - v18187)
  t308 = (v18263 - v18248)
  t309 = (v18290 + v17737)
  t310 = (v18292 - v18157)
  t311 = (v18300 - v18308)
  t312 = (v18310 * v18246)
  t313 = (v18308 + v18157)
  t314 = (v18330 - v18322)
  t315 = (v18349 - v18187)
  t316 = (v18357 - v17991)
  t317 = (v18365 - v18248)
  t318 = (v18373 * v18381)
  t319 = (v18387 - v18318)
  t320 = (v18389 * v18381)
  t321 = (v18401 - v18157)
  t322 = (v18403 - v18318)
  t323 = (v18419 - v18383)
  t324 = (v18421 * v18429)
  t325 = (v18411 - v18397)
  t326 = (v18446 * v18429)
  t327 = (v18429 | v18460)
  t328 = (v18469 * v18462)
  t329 = (v18475 + v18471)
  t330 = (v18477 * v11003)
  t331 = (v17991 + v17964)
  t332 = (v18502 + v18187)
  t333 = (v18510 + v18248)
  t334 = (v18518 + v18383)
  t335 = (v18526 + v18431)
  t336 = (v18555 * v10718)
  t337 = (v18557 * v18462)
  t338 = (v18561 + v10832)
  t339 = (v18584 * v18462)
  t340 = (v18590 + v18586)
  t341 = (v18592 * v11029)
  t342 = (v18615 * v18462)
  t343 = (v18621 + v18617)
  t344 = (v18623 * v11055)
  t345 = (v18646 + v18040)
  t346 = (v18648 + v18157)
  t347 = (v18656 + v18318)
  t348 = (v18664 + v18397)
  t349 = (v18672 + v18458)
  t350 = (v18699 - v18161)
  t351 = (v18709 + v18701)
  t352 = (v18711 * v18719)
  t353 = (v18725 - v18161)
  t354 = (v18727 - v18721)
  t355 = (v18745 + v18743)
  t356 = (v18161 + v11181)
  t357 = (v18755 + v18721)
  t358 = (v18771 + v18763)
  t359 = (v18806 * v15666)
  t360 = (v18808 + v10935)
  t361 = (v18167 - v18181)
  t362 = (v18828 + v18820)
  t363 = (v18830 * v18460)
  t364 = (v18820 - v18838)
  t365 = (v18850 + v18842)
  t366 = (v18852 * v18719)
  t367 = (v18842 - v18860)
  t368 = (v18872 + v18864)
  t369 = (v18181 + v18812)
  t370 = (v18886 + v18838)
  t371 = (v18894 + v18860)
  t372 = (v18910 + v16302)
  t373 = (v18926 + v18918)
  t374 = concat(0x0, (((~(v19062) & ~(v19066)) == 1) ? 0x1 : 0x0))
  t375 = (v19085 ^ v19049)
  t376 = (v19109 + v19087)
  t377 = (v19125 + v19117)
  t378 = (v19127 * v19070)
  t379 = (v19208 ^ v19049)
  t380 = (v19230 - v19210)
  t381 = (v19297 + v19249)
  t382 = (v19204 ^ v19191)
  t383 = (v19481 ^ v19049)
  t384 = (v19210 - v19483)
  t385 = (v19619 + v19611)
  t386 = (v19621 + v19629)
  t387 = (v19633 * v19068)
  t388 = (v19483 + v19083)
  t389 = (v19645 + v19641)
  t390 = (v19924 ^ v19490)
  t391 = (v19944 - v19926)
  t392 = (v20210 + v19946)
  t393 = (v19946 - v21431)
  t394 = (v21433 + v20423)
  t395 = (v21441 - v21449)
  t396 = (v21451 + v21427)
  t397 = (v21467 + v21431)
  t398 = (v21469 + v21449)
  t399 = (v21459 * v19068)
  t400 = (v21477 + v21485)
  t401 = (v23487 ^ v23489)
  t402 = (v23498 - v23491)
  t403 = (v23508 + v23500)
  t404 = (v23491 + v19083)
  t405 = (v23518 + v23526)
  t406 = (v23530 - v21691)
  t407 = (v23538 - v23472)
  t408 = (v23554 + v23546)
  t409 = (v23564 * v23755)
  t410 = (v23941 ^ v23937)
  t411 = (v23943 * v23937)
  t412 = (v23954 >> 0x3c)
  t413 = (v23963 >> 0x20)
  t414 = (v23965 >> (zext<64>(extract<7:0>(v23956)) & 0x3f))
  t415 = (v23972 ^ v23950)
  t416 = (v24001 * v23937)
  t417 = (v24014 ^ v24012)
  t418 = (v24016 * v24012)
  t419 = (v24027 >> 0x3c)
  t420 = (v24036 >> 0x20)
  t421 = (v24038 >> (zext<64>(extract<7:0>(v24029)) & 0x3f))
  t422 = (v24045 ^ v24023)
  t423 = (v24052 * v24012)
  t424 = (v24059 ^ v24008)
  t425 = (v24072 ^ v24070)
  t426 = (v24074 * v24070)
  t427 = (v24085 >> 0x3c)
  t428 = (v24094 >> 0x20)
  t429 = (v24096 >> (zext<64>(extract<7:0>(v24087)) & 0x3f))
  t430 = (v24110 ^ v24063)
  t431 = (v24103 ^ v24081)
  t432 = (v24119 * v24070)
  t433 = (v24126 ^ v24008)
  t434 = (v24137 ^ v24130)
  t435 = zext<?>(v24182)
  t436 = extract<63:56>(v2059)
  t437 = extract<55:48>(v2059)
  t438 = extract<47:40>(v2059)
  t439 = extract<39:32>(v2059)
  t440 = extract<31:24>(v2059)
  t441 = extract<23:16>(v2059)
  t442 = extract<15:8>(v2059)
  t443 = extract<63:56>(v2050)
  t444 = extract<55:48>(v2050)
  t445 = extract<47:40>(v2050)
  t446 = extract<39:32>(v2050)
  t447 = extract<31:24>(v2050)
  t448 = extract<23:16>(v2050)
  t449 = extract<15:8>(v2050)
  t450 = extract<63:56>(v2056)
  t451 = extract<55:48>(v2056)
  t452 = extract<47:40>(v2056)
  t453 = extract<39:32>(v2056)
  t454 = extract<31:24>(v2056)
  t455 = extract<23:16>(v2056)
  t456 = extract<15:8>(v2056)
  t457 = extract<63:56>(v2048)
  t458 = extract<55:48>(v2048)
  t459 = extract<47:40>(v2048)
  t460 = extract<39:32>(v2048)
  t461 = extract<31:24>(v2048)
  t462 = extract<23:16>(v2048)
  t463 = extract<15:8>(v2048)
  t464 = extract<63:56>(v2049)
  t465 = extract<55:48>(v2049)
  t466 = extract<47:40>(v2049)
  t467 = extract<39:32>(v2049)
  t468 = extract<31:24>(v2049)
  t469 = extract<23:16>(v2049)
  t470 = extract<15:8>(v2049)
  t471 = extract<63:56>(v2055)
  t472 = extract<55:48>(v2055)
  t473 = extract<47:40>(v2055)
  t474 = extract<39:32>(v2055)
  t475 = extract<31:24>(v2055)
  t476 = extract<23:16>(v2055)
  t477 = extract<15:8>(v2055)
  t478 = extract<63:56>(v2054)
  t479 = extract<55:48>(v2054)
  t480 = extract<47:40>(v2054)
  t481 = extract<39:32>(v2054)
  t482 = extract<31:24>(v2054)
  t483 = extract<23:16>(v2054)
  t484 = extract<15:8>(v2054)
  t485 = extract<63:56>(v2051)
  t486 = extract<55:48>(v2051)
  t487 = extract<47:40>(v2051)
  t488 = extract<39:32>(v2051)
  t489 = extract<31:24>(v2051)
  t490 = extract<23:16>(v2051)
  t491 = extract<15:8>(v2051)
  t492 = extract<63:56>(v2247)
  t493 = extract<55:48>(v2247)
  t494 = extract<47:40>(v2247)
  t495 = extract<39:32>(v2247)
  t496 = extract<31:24>(v2247)
  t497 = extract<23:16>(v2247)
  t498 = extract<15:8>(v2247)
  t499 = extract<63:56>(v2058)
  t500 = extract<55:48>(v2058)
  t501 = extract<47:40>(v2058)
  t502 = extract<39:32>(v2058)
  t503 = extract<31:24>(v2058)
  t504 = extract<23:16>(v2058)
  t505 = extract<15:8>(v2058)
  t506 = extract<63:56>(v2053)
  t507 = extract<55:48>(v2053)
  t508 = extract<47:40>(v2053)
  t509 = extract<39:32>(v2053)
  t510 = extract<31:24>(v2053)
  t511 = extract<23:16>(v2053)
  t512 = extract<15:8>(v2053)
  t513 = extract<63:56>(v2057)
  t514 = extract<55:48>(v2057)
  t515 = extract<47:40>(v2057)
  t516 = extract<39:32>(v2057)
  t517 = extract<31:24>(v2057)
  t518 = extract<23:16>(v2057)
  t519 = extract<15:8>(v2057)
  t520 = extract<63:56>(v2805)
  t521 = extract<55:48>(v2805)
  t522 = extract<47:40>(v2805)
  t523 = extract<39:32>(v2805)
  t524 = extract<31:24>(v2805)
  t525 = extract<23:16>(v2805)
  t526 = extract<15:8>(v2805)
  t527 = extract<63:56>(v2818)
  t528 = extract<55:48>(v2818)
  t529 = extract<47:40>(v2818)
  t530 = extract<39:32>(v2818)
  t531 = extract<31:24>(v2818)
  t532 = extract<23:16>(v2818)
  t533 = extract<15:8>(v2818)
  t534 = extract<63:56>(v2844)
  t535 = extract<55:48>(v2844)
  t536 = extract<47:40>(v2844)
  t537 = extract<39:32>(v2844)
  t538 = extract<31:24>(v2844)
  t539 = extract<23:16>(v2844)
  t540 = extract<15:8>(v2844)
  t541 = extract<63:56>(v2970)
  t542 = extract<55:48>(v2970)
  t543 = extract<47:40>(v2970)
  t544 = extract<39:32>(v2970)
  t545 = extract<31:24>(v2970)
  t546 = extract<23:16>(v2970)
  t547 = extract<15:8>(v2970)
  t548 = extract<63:56>(v2997)
  t549 = extract<55:48>(v2997)
  t550 = extract<47:40>(v2997)
  t551 = extract<39:32>(v2997)
  t552 = extract<31:24>(v2997)
  t553 = extract<23:16>(v2997)
  t554 = extract<15:8>(v2997)
  t555 = extract<63:56>(v3015)
  t556 = extract<55:48>(v3015)
  t557 = extract<47:40>(v3015)
  t558 = extract<39:32>(v3015)
  t559 = extract<31:24>(v3015)
  t560 = extract<23:16>(v3015)
  t561 = extract<15:8>(v3015)
  t562 = extract<63:56>(v3028)
  t563 = extract<55:48>(v3028)
  t564 = extract<47:40>(v3028)
  t565 = extract<39:32>(v3028)
  t566 = extract<31:24>(v3028)
  t567 = extract<23:16>(v3028)
  t568 = extract<15:8>(v3028)
  t569 = (v7569 - v7576)
  t570 = (extract<31:0>(v7601) & extract<31:0>(v7516))
  t571 = extract<63:56>(v7646)
  t572 = extract<55:48>(v7646)
  t573 = extract<47:40>(v7646)
  t574 = extract<39:32>(v7646)
  t575 = extract<31:24>(v7645)
  t576 = extract<23:16>(v7645)
  t577 = extract<15:8>(v7645)
  t578 = extract<63:56>(v7675)
  t579 = extract<55:48>(v7675)
  t580 = extract<47:40>(v7675)
  t581 = extract<39:32>(v7675)
  t582 = extract<31:24>(v7675)
  t583 = extract<23:16>(v7675)
  t584 = extract<15:8>(v7675)
  t585 = extract<63:56>(v8306)
  t586 = extract<55:48>(v8306)
  t587 = extract<47:40>(v8306)
  t588 = extract<39:32>(v8306)
  t589 = extract<31:24>(v8306)
  t590 = extract<23:16>(v8306)
  t591 = extract<15:8>(v8306)
  t592 = extract<63:56>(v9158)
  t593 = extract<55:48>(v9158)
  t594 = extract<47:40>(v9158)
  t595 = extract<39:32>(v9158)
  t596 = extract<31:24>(v9158)
  t597 = extract<23:16>(v9158)
  t598 = extract<15:8>(v9158)
  t599 = extract<63:56>(v9148)
  t600 = extract<55:48>(v9148)
  t601 = extract<47:40>(v9148)
  t602 = extract<39:32>(v9148)
  t603 = extract<31:24>(v9148)
  t604 = extract<23:16>(v9148)
  t605 = extract<15:8>(v9148)
  t606 = (0x1 & v7645)
  t607 = extract<63:56>(v9262)
  t608 = extract<55:48>(v9262)
  t609 = extract<47:40>(v9262)
  t610 = extract<39:32>(v9262)
  t611 = extract<31:24>(v9262)
  t612 = extract<23:16>(v9262)
  t613 = extract<15:8>(v9262)
  t614 = extract<63:56>(v9746)
  t615 = extract<55:48>(v9746)
  t616 = extract<47:40>(v9746)
  t617 = extract<39:32>(v9746)
  t618 = extract<31:24>(v9746)
  t619 = extract<23:16>(v9746)
  t620 = extract<15:8>(v9746)
  t621 = extract<63:56>(v10154)
  t622 = extract<55:48>(v10154)
  t623 = extract<47:40>(v10154)
  t624 = extract<39:32>(v10154)
  t625 = extract<31:24>(v10154)
  t626 = extract<23:16>(v10154)
  t627 = extract<15:8>(v10154)
  t628 = extract<63:56>(v10241)
  t629 = extract<55:48>(v10241)
  t630 = extract<47:40>(v10241)
  t631 = extract<39:32>(v10241)
  t632 = extract<31:24>(v10241)
  t633 = extract<23:16>(v10241)
  t634 = extract<15:8>(v10241)
  t635 = extract<63:56>(v10436)
  t636 = extract<55:48>(v10436)
  t637 = extract<47:40>(v10436)
  t638 = extract<39:32>(v10436)
  t639 = extract<31:24>(v10436)
  t640 = extract<23:16>(v10436)
  t641 = extract<15:8>(v10436)
  t642 = extract<63:56>(v10545)
  t643 = extract<55:48>(v10545)
  t644 = extract<47:40>(v10545)
  t645 = extract<39:32>(v10545)
  t646 = extract<31:24>(v10545)
  t647 = extract<23:16>(v10545)
  t648 = extract<15:8>(v10545)
  t649 = extract<63:56>(v10676)
  t650 = extract<55:48>(v10676)
  t651 = extract<47:40>(v10676)
  t652 = extract<39:32>(v10676)
  t653 = extract<31:24>(v10676)
  t654 = extract<23:16>(v10676)
  t655 = extract<15:8>(v10676)
  t656 = extract<63:56>(v10703)
  t657 = extract<55:48>(v10703)
  t658 = extract<47:40>(v10703)
  t659 = extract<39:32>(v10703)
  t660 = extract<31:24>(v10703)
  t661 = extract<23:16>(v10703)
  t662 = extract<15:8>(v10703)
  t663 = extract<63:56>(v10718)
  t664 = extract<55:48>(v10718)
  t665 = extract<47:40>(v10718)
  t666 = extract<39:32>(v10718)
  t667 = extract<31:24>(v10718)
  t668 = extract<23:16>(v10718)
  t669 = extract<15:8>(v10718)
  t670 = (v10731 - v10742)
  t671 = extract<63:56>(v10832)
  t672 = extract<55:48>(v10832)
  t673 = extract<47:40>(v10832)
  t674 = extract<39:32>(v10832)
  t675 = extract<31:24>(v10832)
  t676 = extract<23:16>(v10832)
  t677 = extract<15:8>(v10832)
  t678 = extract<63:56>(v10962)
  t679 = extract<55:48>(v10962)
  t680 = extract<47:40>(v10962)
  t681 = extract<39:32>(v10962)
  t682 = extract<31:24>(v10962)
  t683 = extract<23:16>(v10962)
  t684 = extract<15:8>(v10962)
  t685 = extract<63:56>(v10975)
  t686 = extract<55:48>(v10975)
  t687 = extract<47:40>(v10975)
  t688 = extract<39:32>(v10975)
  t689 = extract<31:24>(v10975)
  t690 = extract<23:16>(v10975)
  t691 = extract<15:8>(v10975)
  t692 = extract<63:56>(v10990)
  t693 = extract<55:48>(v10990)
  t694 = extract<47:40>(v10990)
  t695 = extract<39:32>(v10990)
  t696 = extract<31:24>(v10990)
  t697 = extract<23:16>(v10990)
  t698 = extract<15:8>(v10990)
  t699 = extract<63:56>(v11003)
  t700 = extract<55:48>(v11003)
  t701 = extract<47:40>(v11003)
  t702 = extract<39:32>(v11003)
  t703 = extract<31:24>(v11003)
  t704 = extract<23:16>(v11003)
  t705 = extract<15:8>(v11003)
  t706 = extract<63:56>(v11016)
  t707 = extract<55:48>(v11016)
  t708 = extract<47:40>(v11016)
  t709 = extract<39:32>(v11016)
  t710 = extract<31:24>(v11016)
  t711 = extract<23:16>(v11016)
  t712 = extract<15:8>(v11016)
  t713 = extract<63:56>(v11042)
  t714 = extract<55:48>(v11042)
  t715 = extract<47:40>(v11042)
  t716 = extract<39:32>(v11042)
  t717 = extract<31:24>(v11042)
  t718 = extract<23:16>(v11042)
  t719 = extract<15:8>(v11042)
  t720 = extract<63:56>(v11055)
  t721 = extract<55:48>(v11055)
  t722 = extract<47:40>(v11055)
  t723 = extract<39:32>(v11055)
  t724 = extract<31:24>(v11055)
  t725 = extract<23:16>(v11055)
  t726 = extract<15:8>(v11055)
  t727 = extract<63:56>(v11068)
  t728 = extract<55:48>(v11068)
  t729 = extract<47:40>(v11068)
  t730 = extract<39:32>(v11068)
  t731 = extract<31:24>(v11068)
  t732 = extract<23:16>(v11068)
  t733 = extract<15:8>(v11068)
  t734 = extract<63:56>(v11081)
  t735 = extract<55:48>(v11081)
  t736 = extract<47:40>(v11081)
  t737 = extract<39:32>(v11081)
  t738 = extract<31:24>(v11081)
  t739 = extract<23:16>(v11081)
  t740 = extract<15:8>(v11081)
  t741 = extract<63:56>(v10731)
  t742 = extract<55:48>(v10731)
  t743 = extract<47:40>(v10731)
  t744 = extract<39:32>(v10731)
  t745 = extract<31:24>(v10731)
  t746 = extract<23:16>(v10731)
  t747 = extract<15:8>(v10731)
  t748 = extract<63:56>(v11163)
  t749 = extract<55:48>(v11163)
  t750 = extract<47:40>(v11163)
  t751 = extract<39:32>(v11163)
  t752 = extract<31:24>(v11163)
  t753 = extract<23:16>(v11163)
  t754 = extract<15:8>(v11163)
  t755 = extract<63:56>(v11181)
  t756 = extract<55:48>(v11181)
  t757 = extract<47:40>(v11181)
  t758 = extract<39:32>(v11181)
  t759 = extract<31:24>(v11181)
  t760 = extract<23:16>(v11181)
  t761 = extract<15:8>(v11181)
  t762 = extract<63:56>(v15420)
  t763 = extract<55:48>(v15420)
  t764 = extract<47:40>(v15420)
  t765 = extract<39:32>(v15420)
  t766 = extract<31:24>(v15420)
  t767 = extract<23:16>(v15420)
  t768 = extract<15:8>(v15420)
  t769 = (((v15653 == 0) ? 0x1 : 0x0) | v13248)
  t770 = zext<?>(v15664)
  t771 = extract<63:56>(v15666)
  t772 = extract<55:48>(v15666)
  t773 = extract<47:40>(v15666)
  t774 = extract<39:32>(v15666)
  t775 = extract<31:24>(v15665)
  t776 = extract<23:16>(v15665)
  t777 = extract<15:8>(v15665)
  t778 = extract<31:0>(v15410)
  t779 = ((((~(v10753) & ~(v10757)) == 1) ? 0x1 : 0x0) & v11119)
  t780 = zext<?>(v15742)
  t781 = extract<63:56>(v15744)
  t782 = extract<55:48>(v15744)
  t783 = extract<47:40>(v15744)
  t784 = extract<39:32>(v15744)
  t785 = extract<31:24>(v15743)
  t786 = extract<23:16>(v15743)
  t787 = extract<15:8>(v15743)
  t788 = (0x1 & (((~(v10753) & ~(v10757)) == 1) ? 0x1 : 0x0))
  t789 = zext<?>(v15757)
  t790 = extract<63:56>(v15759)
  t791 = extract<55:48>(v15759)
  t792 = extract<47:40>(v15759)
  t793 = extract<39:32>(v15759)
  t794 = extract<31:24>(v15758)
  t795 = extract<23:16>(v15758)
  t796 = extract<15:8>(v15758)
  t797 = extract<63:56>(v15772)
  t798 = extract<55:48>(v15772)
  t799 = extract<47:40>(v15772)
  t800 = extract<39:32>(v15772)
  t801 = extract<31:24>(v15772)
  t802 = extract<23:16>(v15772)
  t803 = extract<15:8>(v15772)
  t804 = zext<?>(v16006)
  t805 = extract<63:56>(v16008)
  t806 = extract<55:48>(v16008)
  t807 = extract<47:40>(v16008)
  t808 = extract<39:32>(v16008)
  t809 = extract<31:24>(v16007)
  t810 = extract<23:16>(v16007)
  t811 = extract<15:8>(v16007)
  t812 = extract<63:56>(v16193)
  t813 = extract<55:48>(v16193)
  t814 = extract<47:40>(v16193)
  t815 = extract<39:32>(v16193)
  t816 = extract<31:24>(v16193)
  t817 = extract<23:16>(v16193)
  t818 = extract<15:8>(v16193)
  t819 = extract<63:56>(v16302)
  t820 = extract<55:48>(v16302)
  t821 = extract<47:40>(v16302)
  t822 = extract<39:32>(v16302)
  t823 = extract<31:24>(v16302)
  t824 = extract<23:16>(v16302)
  t825 = extract<15:8>(v16302)
  t826 = (extract<31:0>(v16438) & extract<31:0>(v16436))
  t827 = extract<63:56>(v16441)
  t828 = extract<55:48>(v16441)
  t829 = extract<47:40>(v16441)
  t830 = extract<39:32>(v16441)
  t831 = extract<31:24>(v16440)
  t832 = extract<23:16>(v16440)
  t833 = extract<15:8>(v16440)
  t834 = extract<63:56>(v16613)
  t835 = extract<55:48>(v16613)
  t836 = extract<47:40>(v16613)
  t837 = extract<39:32>(v16613)
  t838 = extract<31:24>(v16613)
  t839 = extract<23:16>(v16613)
  t840 = extract<15:8>(v16613)
  t841 = extract<63:56>(v17137)
  t842 = extract<55:48>(v17137)
  t843 = extract<47:40>(v17137)
  t844 = extract<39:32>(v17137)
  t845 = (extract<31:0>(v17202) & extract<31:0>(v17211))
  t846 = (v17237 - v17230)
  t847 = ((extract<31:0>(v17257) + extract<31:0>(v17246)) + zext<?>(v17266))
  t848 = (v17237 - v17281)
  t849 = (v17272 - (v17218 + zext<?>(v17290)))
  t850 = (0xfe & v16440)
  t851 = extract<63:56>(v17672)
  t852 = extract<55:48>(v17672)
  t853 = extract<47:40>(v17672)
  t854 = extract<39:32>(v17672)
  t855 = extract<31:24>(v17672)
  t856 = extract<23:16>(v17672)
  t857 = extract<15:8>(v17672)
  t858 = extract<63:56>(v17159)
  t859 = extract<55:48>(v17159)
  t860 = extract<47:40>(v17159)
  t861 = extract<39:32>(v17159)
  t862 = extract<31:24>(v17159)
  t863 = extract<23:16>(v17159)
  t864 = extract<15:8>(v17159)
  t865 = extract<63:56>(v17423)
  t866 = extract<55:48>(v17423)
  t867 = extract<47:40>(v17423)
  t868 = extract<39:32>(v17423)
  t869 = extract<31:24>(v17423)
  t870 = extract<23:16>(v17423)
  t871 = extract<15:8>(v17423)
  t872 = extract<63:56>(v17887)
  t873 = extract<55:48>(v17887)
  t874 = extract<47:40>(v17887)
  t875 = extract<39:32>(v17887)
  t876 = extract<31:24>(v17887)
  t877 = extract<23:16>(v17887)
  t878 = extract<15:8>(v17887)
  t879 = extract<31:0>(v17906)
  t880 = extract<63:56>(v17964)
  t881 = extract<55:48>(v17964)
  t882 = extract<47:40>(v17964)
  t883 = extract<39:32>(v17964)
  t884 = extract<31:24>(v17964)
  t885 = extract<23:16>(v17964)
  t886 = extract<15:8>(v17964)
  t887 = extract<63:56>(v18003)
  t888 = extract<55:48>(v18003)
  t889 = extract<47:40>(v18003)
  t890 = extract<39:32>(v18003)
  t891 = extract<31:24>(v18003)
  t892 = extract<23:16>(v18003)
  t893 = extract<15:8>(v18003)
  t894 = extract<63:56>(v18040)
  t895 = extract<55:48>(v18040)
  t896 = extract<47:40>(v18040)
  t897 = extract<39:32>(v18040)
  t898 = extract<31:24>(v18040)
  t899 = extract<23:16>(v18040)
  t900 = extract<15:8>(v18040)
  t901 = extract<63:56>(v18059)
  t902 = extract<55:48>(v18059)
  t903 = extract<47:40>(v18059)
  t904 = extract<39:32>(v18059)
  t905 = extract<31:24>(v18059)
  t906 = extract<23:16>(v18059)
  t907 = extract<15:8>(v18059)
  t908 = extract<63:56>(v18080)
  t909 = extract<55:48>(v18080)
  t910 = extract<47:40>(v18080)
  t911 = extract<39:32>(v18080)
  t912 = extract<31:24>(v18080)
  t913 = extract<23:16>(v18080)
  t914 = extract<15:8>(v18080)
  t915 = extract<63:56>(v18101)
  t916 = extract<55:48>(v18101)
  t917 = extract<47:40>(v18101)
  t918 = extract<39:32>(v18101)
  t919 = extract<31:24>(v18101)
  t920 = extract<23:16>(v18101)
  t921 = extract<15:8>(v18101)
  t922 = extract<63:56>(v18124)
  t923 = extract<55:48>(v18124)
  t924 = extract<47:40>(v18124)
  t925 = extract<39:32>(v18124)
  t926 = extract<31:24>(v18124)
  t927 = extract<23:16>(v18124)
  t928 = extract<15:8>(v18124)
  t929 = extract<31:0>(v18200)
  t930 = extract<63:56>(v18248)
  t931 = extract<55:48>(v18248)
  t932 = extract<47:40>(v18248)
  t933 = extract<39:32>(v18248)
  t934 = extract<31:24>(v18248)
  t935 = extract<23:16>(v18248)
  t936 = extract<15:8>(v18248)
  t937 = extract<63:56>(v18271)
  t938 = extract<55:48>(v18271)
  t939 = extract<47:40>(v18271)
  t940 = extract<39:32>(v18271)
  t941 = extract<31:24>(v18271)
  t942 = extract<23:16>(v18271)
  t943 = extract<15:8>(v18271)
  t944 = extract<63:56>(v18431)
  t945 = extract<55:48>(v18431)
  t946 = extract<47:40>(v18431)
  t947 = extract<39:32>(v18431)
  t948 = extract<31:24>(v18431)
  t949 = extract<23:16>(v18431)
  t950 = extract<15:8>(v18431)
  t951 = extract<63:56>(v18485)
  t952 = extract<55:48>(v18485)
  t953 = extract<47:40>(v18485)
  t954 = extract<39:32>(v18485)
  t955 = extract<31:24>(v18485)
  t956 = extract<23:16>(v18485)
  t957 = extract<15:8>(v18485)
  t958 = extract<63:56>(v18534)
  t959 = extract<55:48>(v18534)
  t960 = extract<47:40>(v18534)
  t961 = extract<39:32>(v18534)
  t962 = extract<31:24>(v18534)
  t963 = extract<23:16>(v18534)
  t964 = extract<15:8>(v18534)
  t965 = extract<63:56>(v18565)
  t966 = extract<55:48>(v18565)
  t967 = extract<47:40>(v18565)
  t968 = extract<39:32>(v18565)
  t969 = extract<31:24>(v18565)
  t970 = extract<23:16>(v18565)
  t971 = extract<15:8>(v18565)
  t972 = extract<63:56>(v18600)
  t973 = extract<55:48>(v18600)
  t974 = extract<47:40>(v18600)
  t975 = extract<39:32>(v18600)
  t976 = extract<31:24>(v18600)
  t977 = extract<23:16>(v18600)
  t978 = extract<15:8>(v18600)
  t979 = extract<63:56>(v18631)
  t980 = extract<55:48>(v18631)
  t981 = extract<47:40>(v18631)
  t982 = extract<39:32>(v18631)
  t983 = extract<31:24>(v18631)
  t984 = extract<23:16>(v18631)
  t985 = extract<15:8>(v18631)
  t986 = extract<63:56>(v18680)
  t987 = extract<55:48>(v18680)
  t988 = extract<47:40>(v18680)
  t989 = extract<39:32>(v18680)
  t990 = extract<31:24>(v18680)
  t991 = extract<23:16>(v18680)
  t992 = extract<15:8>(v18680)
  t993 = extract<63:56>(v18787)
  t994 = extract<55:48>(v18787)
  t995 = extract<47:40>(v18787)
  t996 = extract<39:32>(v18787)
  t997 = extract<31:24>(v18787)
  t998 = extract<23:16>(v18787)
  t999 = extract<15:8>(v18787)
  t1000 = extract<63:56>(v18944)
  t1001 = extract<55:48>(v18944)
  t1002 = extract<47:40>(v18944)
  t1003 = extract<39:32>(v18944)
  t1004 = extract<31:24>(v18944)
  t1005 = extract<23:16>(v18944)
  t1006 = extract<15:8>(v18944)
  t1007 = extract<63:56>(v18971)
  t1008 = extract<55:48>(v18971)
  t1009 = extract<47:40>(v18971)
  t1010 = extract<39:32>(v18971)
  t1011 = extract<31:24>(v18971)
  t1012 = extract<23:16>(v18971)
  t1013 = extract<15:8>(v18971)
  t1014 = extract<63:56>(v18984)
  t1015 = extract<55:48>(v18984)
  t1016 = extract<47:40>(v18984)
  t1017 = extract<39:32>(v18984)
  t1018 = extract<31:24>(v18984)
  t1019 = extract<23:16>(v18984)
  t1020 = extract<15:8>(v18984)
  t1021 = extract<63:56>(v19010)
  t1022 = extract<55:48>(v19010)
  t1023 = extract<47:40>(v19010)
  t1024 = extract<39:32>(v19010)
  t1025 = extract<31:24>(v19010)
  t1026 = extract<23:16>(v19010)
  t1027 = extract<15:8>(v19010)
  t1028 = extract<63:56>(v19023)
  t1029 = extract<55:48>(v19023)
  t1030 = extract<47:40>(v19023)
  t1031 = extract<39:32>(v19023)
  t1032 = extract<31:24>(v19023)
  t1033 = extract<23:16>(v19023)
  t1034 = extract<15:8>(v19023)
  t1035 = extract<63:56>(v19036)
  t1036 = extract<55:48>(v19036)
  t1037 = extract<47:40>(v19036)
  t1038 = extract<39:32>(v19036)
  t1039 = extract<31:24>(v19036)
  t1040 = extract<23:16>(v19036)
  t1041 = extract<15:8>(v19036)
  t1042 = (v19049 - v19051)
  t1043 = extract<63:56>(v19135)
  t1044 = extract<55:48>(v19135)
  t1045 = extract<47:40>(v19135)
  t1046 = extract<39:32>(v19135)
  t1047 = extract<31:24>(v19135)
  t1048 = extract<23:16>(v19135)
  t1049 = extract<15:8>(v19135)
  t1050 = extract<63:56>(v19152)
  t1051 = extract<55:48>(v19152)
  t1052 = extract<47:40>(v19152)
  t1053 = extract<39:32>(v19152)
  t1054 = extract<31:24>(v19152)
  t1055 = extract<23:16>(v19152)
  t1056 = extract<15:8>(v19152)
  t1057 = extract<63:56>(v19165)
  t1058 = extract<55:48>(v19165)
  t1059 = extract<47:40>(v19165)
  t1060 = extract<39:32>(v19165)
  t1061 = extract<31:24>(v19165)
  t1062 = extract<23:16>(v19165)
  t1063 = extract<15:8>(v19165)
  t1064 = extract<63:56>(v19178)
  t1065 = extract<55:48>(v19178)
  t1066 = extract<47:40>(v19178)
  t1067 = extract<39:32>(v19178)
  t1068 = extract<31:24>(v19178)
  t1069 = extract<23:16>(v19178)
  t1070 = extract<15:8>(v19178)
  t1071 = extract<63:56>(v19191)
  t1072 = extract<55:48>(v19191)
  t1073 = extract<47:40>(v19191)
  t1074 = extract<39:32>(v19191)
  t1075 = extract<31:24>(v19191)
  t1076 = extract<23:16>(v19191)
  t1077 = extract<15:8>(v19191)
  t1078 = extract<63:56>(v19463)
  t1079 = extract<55:48>(v19463)
  t1080 = extract<47:40>(v19463)
  t1081 = extract<39:32>(v19463)
  t1082 = extract<31:24>(v19463)
  t1083 = extract<23:16>(v19463)
  t1084 = extract<15:8>(v19463)
  t1085 = extract<63:56>(v19049)
  t1086 = extract<55:48>(v19049)
  t1087 = extract<47:40>(v19049)
  t1088 = extract<39:32>(v19049)
  t1089 = extract<31:24>(v19049)
  t1090 = extract<23:16>(v19049)
  t1091 = extract<15:8>(v19049)
  t1092 = extract<63:56>(v19926)
  t1093 = extract<55:48>(v19926)
  t1094 = extract<47:40>(v19926)
  t1095 = extract<39:32>(v19926)
  t1096 = extract<31:24>(v19926)
  t1097 = extract<23:16>(v19926)
  t1098 = extract<15:8>(v19926)
  t1099 = extract<63:56>(v20220)
  t1100 = extract<55:48>(v20220)
  t1101 = extract<47:40>(v20220)
  t1102 = extract<39:32>(v20220)
  t1103 = extract<31:24>(v20220)
  t1104 = extract<23:16>(v20220)
  t1105 = extract<15:8>(v20220)
  t1106 = extract<63:56>(v23757)
  t1107 = extract<55:48>(v23757)
  t1108 = extract<47:40>(v23757)
  t1109 = extract<39:32>(v23757)
  t1110 = extract<31:24>(v23757)
  t1111 = extract<23:16>(v23757)
  t1112 = extract<15:8>(v23757)
  t1113 = (extract<31:0>(v24178) & extract<31:0>(v24180))
  t1114 = extract<63:56>(v24183)
  t1115 = extract<55:48>(v24183)
  t1116 = extract<47:40>(v24183)
  t1117 = extract<39:32>(v24183)
  t1118 = extract<31:24>(v24182)
  t1119 = extract<23:16>(v24182)
  t1120 = extract<15:8>(v24182)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812db152: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180de8f7e: mov rbp, rsp
    rbp = v2770;

    // 0x180de8f88: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180de8f93: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180de8f9c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180de8fa8: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180de8fb4: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180de8fc0: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180de8ff9: mov r8, rsi
    r8 = v2899;

    // 0x180de9000: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180de9012: add rax, qword ptr [r12 + 0xa0]
    rax = t1;

    // 0x180de9024: sub rcx, rax
    rcx = t2;

    // 0x180de9031: add rsi, rcx
    rsi = t3;

    // 0x180de9034: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180de9047: add rsi, rax
    rsi = v2918;

    // 0x180de904a: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180de9052: xor rax, qword ptr [r12 + 0x120]
    rax = t4;

    // 0x180de9061: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180de9070: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180de907f: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180de90ad: mov r8, rdi
    r8 = v2857;

    // 0x180de90c5: mov rsi, rdi
    rsi = v3104;

    // 0x180de90d5: mov r11, r10
    r11 = v3056;

    // 0x180de90d8: xor r11, r9
    r11 = v3122;

    // 0x180de90df: mov rcx, r11
    rcx = v3133;

    // 0x180de90e6: mov rax, r11
    rax = v3133;

    // 0x180de9112: mov r9, r10
    r9 = v3056;

    // 0x180de9115: xor r9, rsi
    r9 = v3194;

    // 0x180de911c: mov rcx, r9
    rcx = v3205;

    // 0x180de9123: mov r11, r9
    r11 = v3205;

    // 0x180de914e: mov rbx, r10
    rbx = v3056;

    // 0x180de9151: xor rbx, r11
    rbx = v3261;

    // 0x180de9158: mov rcx, rbx
    rcx = v3272;

    // 0x180de915f: mov r9, rbx
    r9 = v3272;

    // 0x180de917d: mov rbx, r10
    rbx = v3056;

    // 0x180de9180: xor rbx, r11
    rbx = v3319;

    // 0x180de9187: mov rcx, rbx
    rcx = v3330;

    // 0x180de918e: mov r14, rbx
    r14 = v3330;

    // 0x180de91c6: mov rax, r10
    rax = v3056;

    // 0x180de91cd: mov rsi, rax
    rsi = v3413;

    // 0x180de91e1: mov rax, r10
    rax = v3056;

    // 0x180de91f9: sub rcx, r10
    rcx = v3461;

    // 0x180de9217: mov rsi, r10
    rsi = v3056;

    // 0x180de9259: mov rax, r10
    rax = v3056;

    // 0x180de925c: xor rax, r12
    rax = v3608;

    // 0x180de9263: mov rcx, rax
    rcx = v3619;

    // 0x180de926a: mov r13, rax
    r13 = v3619;

    // 0x180de927e: mov rdi, r10
    rdi = v3056;

    // 0x180de9281: xor rdi, r8
    rdi = v3648;

    // 0x180de9288: mov rcx, rdi
    rcx = v3659;

    // 0x180de928f: mov rdx, rdi
    rdx = v3659;

    // 0x180de92c1: mov rdi, r10
    rdi = v3056;

    // 0x180de92c4: xor rdi, rax
    rdi = v3726;

    // 0x180de92cb: mov rcx, rdi
    rcx = v3737;

    // 0x180de92d2: mov r8, rdi
    r8 = v3737;

    // 0x180de92fd: mov rdi, r10
    rdi = v3056;

    // 0x180de9300: xor rdi, rax
    rdi = v3793;

    // 0x180de9307: mov rcx, rdi
    rcx = v3804;

    // 0x180de930e: mov r8, rdi
    r8 = v3804;

    // 0x180de9348: mov r11, qword ptr [rbp - 0x38]
    r11 = v3164;

    // 0x180de934c: imul r11, rcx
    r11 = v3910;

    // 0x180de9356: mov rdi, r10
    rdi = v3056;

    // 0x180de935d: mov r14, r10
    r14 = v3056;

    // 0x180de93ca: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3060;

    // 0x180de93f3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3578;

    // 0x180de93f7: imul rcx, rax
    rcx = v4207;

    // 0x180de93fe: mov rax, rdi
    rax = v4138;

    // 0x180de940d: add rax, rdx
    rax = v4231;

    // 0x180de9410: mov rcx, rax
    rcx = v4243;

    // 0x180de9425: mov rax, r12
    rax = v4255;

    // 0x180de943f: add rcx, r12
    rcx = v4279;

    // 0x180de9461: mov rcx, r10
    rcx = v3056;

    // 0x180de9464: mov r13, r10
    r13 = v3056;

    // 0x180de946a: mov rdx, r13
    rdx = v4350;

    // 0x180de9471: mov rdi, rdx
    rdi = v4359;

    // 0x180de9474: sub rdi, r13
    rdi = v4366;

    // 0x180de9477: sub rdi, r13
    rdi = v4368;

    // 0x180de947a: mov r14, r9
    r14 = v3435;

    // 0x180de9481: mov r11, r9
    r11 = v3435;

    // 0x180de9484: sub r11, r14
    r11 = v4393;

    // 0x180de9487: sub r11, r14
    r11 = v4395;

    // 0x180de948a: sub rdx, r13
    rdx = v4359;

    // 0x180de948d: mov rax, rdx
    rax = v4411;

    // 0x180de9494: mov r8, r11
    r8 = v4403;

    // 0x180de949b: add r8, rdi
    r8 = v4376;

    // 0x180de949e: mov r10, r8
    r10 = v4437;

    // 0x180de94a1: add r8, rax
    r8 = v4421;

    // 0x180de94a4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3413;

    // 0x180de94ab: mov rax, r15
    rax = v4457;

    // 0x180de94b2: sub rax, r15
    rax = v4466;

    // 0x180de94b5: sub rax, r15
    rax = v4473;

    // 0x180de94b8: sub r9, r14
    r9 = v3435;

    // 0x180de94c6: sub rbx, rsi
    rbx = v4508;

    // 0x180de94c9: add r9, rdx
    r9 = v4411;

    // 0x180de94d0: add r9, rdx
    r9 = v4526;

    // 0x180de94d7: add r9, r11
    r9 = v4541;

    // 0x180de94da: add r9, rax
    r9 = v4481;

    // 0x180de94e7: sub r9, rcx
    r9 = v4556;

    // 0x180de9501: mov rax, r8
    rax = v4447;

    // 0x180de950c: add r8, rcx
    r8 = v4614;

    // 0x180de952f: mov r10, r14
    r10 = v4386;

    // 0x180de9544: add r10, r13
    r10 = v4688;

    // 0x180de959c: or r9, rax
    r9 = v4607;

    // 0x180de95a9: mov rax, r9
    rax = v4894;

    // 0x180de95ac: xor rax, r8
    rax = v4901;

    // 0x180de95b3: mov rcx, rax
    rcx = v4912;

    // 0x180de95ba: mov rdi, rax
    rdi = v4912;

    // 0x180de95ce: mov r11, r9
    r11 = v4894;

    // 0x180de95d1: xor r11, r10
    r11 = v4941;

    // 0x180de95d8: mov rcx, r11
    rcx = v4952;

    // 0x180de95df: mov r14, r11
    r14 = v4952;

    // 0x180de9611: mov r10, r9
    r10 = v4894;

    // 0x180de9614: xor r10, r8
    r10 = v5019;

    // 0x180de961b: mov rcx, r10
    rcx = v5030;

    // 0x180de9622: mov r11, r10
    r11 = v5030;

    // 0x180de9650: xor r9, rax
    r9 = v5093;

    // 0x180de9657: mov rcx, r9
    rcx = v5102;

    // 0x180de965e: mov r10, r9
    r10 = v5102;

    // 0x180de9697: or rax, qword ptr [rbp - 0x68]
    rax = v5190;

    // 0x180de969b: imul rax, rdx
    rax = v4588;

    // 0x180de969f: mov r9, rax
    r9 = v5210;

    // 0x180de96a6: mov r15, qword ptr [rbp - 0x38]
    r15 = v4255;

    // 0x180de96be: mov rax, r15
    rax = v5227;

    // 0x180de96c7: mov rdi, rax
    rdi = v5251;

    // 0x180de96f0: mov rcx, r15
    rcx = v5227;

    // 0x180de9719: mov r13, qword ptr [rbp - 0x100]
    r13 = v4346;

    // 0x180de9720: mov rdx, r13
    rdx = v5398;

    // 0x180de9750: mov rsi, rax
    rsi = v5455;

    // 0x180de976b: mov rax, r13
    rax = v5398;

    // 0x180de97c3: mov r12, rsi
    r12 = v5659;

    // 0x180de97c8: mov rbx, rdx
    rbx = v5424;

    // 0x180de9812: mov rax, rcx
    rax = v5413;

    // 0x180de9821: mov r11, rcx
    r11 = v5413;

    // 0x180de98b5: mov rax, qword ptr [rbp - 0x48]
    rax = v5693;

    // 0x180de98bb: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5713;

    // 0x180de9934: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5859;

    // 0x180de9944: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5832;

    // 0x180de99a8: mov r8, qword ptr [rbp - 0x128]
    r8 = v6019;

    // 0x180de99f2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5433;

    // 0x180de99fc: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5504;

    // 0x180de9a06: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5462;

    // 0x180de9a10: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5424;

    // 0x180de9a38: mov r9, qword ptr [rbp - 0x48]
    r9 = v5693;

    // 0x180de9a40: mov r11, qword ptr [rbp - 0x98]
    r11 = v5413;

    // 0x180de9a4b: mov r9, qword ptr [rbp - 0x58]
    r9 = v5615;

    // 0x180de9a92: mov rdi, rsi
    rdi = v6773;

    // 0x180de9af4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6125;

    // 0x180de9af8: or rcx, r15
    rcx = v6940;

    // 0x180de9b0c: or rdx, r8
    rdx = v6965;

    // 0x180de9b19: mov r9, rdx
    r9 = v6972;

    // 0x180de9b1c: xor r9, r8
    r9 = v6979;

    // 0x180de9b23: mov rcx, r9
    rcx = v6990;

    // 0x180de9b2a: mov rdi, r9
    rdi = v6990;

    // 0x180de9b3e: mov rbx, rdx
    rbx = v6972;

    // 0x180de9b41: xor rbx, r11
    rbx = v7019;

    // 0x180de9b48: mov rcx, rbx
    rcx = v7030;

    // 0x180de9b4f: mov rsi, rbx
    rsi = v7030;

    // 0x180de9b81: mov r9, rdx
    r9 = v6972;

    // 0x180de9b84: xor r9, rdi
    r9 = v7097;

    // 0x180de9b8b: mov rcx, r9
    rcx = v7108;

    // 0x180de9b92: mov r11, r9
    r11 = v7108;

    // 0x180de9bc0: xor rdx, r8
    rdx = v7171;

    // 0x180de9bc7: mov rcx, rdx
    rcx = v7180;

    // 0x180de9bce: mov r9, rdx
    r9 = v7180;

    // 0x180de9c1e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2805;

    // 0x180de9c22: mov r8, rbx
    r8 = v7293;

    // 0x180de9c25: xor r8, rdi
    r8 = t5;

    // 0x180de9c28: imul r8, rdi
    r8 = t6;

    // 0x180de9c2c: mov rcx, r8
    rcx = v7304;

    // 0x180de9c2f: shr rcx, 0x3c
    rcx = t7;

    // 0x180de9c33: mov rax, r8
    rax = v7304;

    // 0x180de9c36: shr rax, 0x20
    rax = t8;

    // 0x180de9c3a: shr rax, cl
    rax = t9;

    // 0x180de9c47: mov r11, rbx
    r11 = v7293;

    // 0x180de9c4a: xor r11, r9
    r11 = t10;

    // 0x180de9c4d: imul r11, r9
    r11 = t11;

    // 0x180de9c51: mov rcx, r11
    rcx = v7344;

    // 0x180de9c54: shr rcx, 0x3c
    rcx = t12;

    // 0x180de9c58: mov rsi, r11
    rsi = v7344;

    // 0x180de9c5b: shr rsi, 0x20
    rsi = t13;

    // 0x180de9c5f: shr rsi, cl
    rsi = t14;

    // 0x180de9c62: xor rax, r8
    rax = t15;

    // 0x180de9c65: imul rax, rdi
    rax = t16;

    // 0x180de9c69: xor rsi, r11
    rsi = t17;

    // 0x180de9c6c: imul rsi, r9
    rsi = t18;

    // 0x180de9c70: xor rax, rsi
    rax = t19;

    // 0x180de9c7d: xor r8, rax
    r8 = t20;

    // 0x180de9c8a: mov rdi, rbx
    rdi = v7293;

    // 0x180de9c8d: xor rdi, rax
    rdi = t21;

    // 0x180de9c90: imul rdi, rax
    rdi = t22;

    // 0x180de9c94: mov rcx, rdi
    rcx = v7422;

    // 0x180de9c97: shr rcx, 0x3c
    rcx = t23;

    // 0x180de9c9b: mov r9, rdi
    r9 = v7422;

    // 0x180de9c9e: shr r9, 0x20
    r9 = t24;

    // 0x180de9ca2: shr r9, cl
    r9 = t25;

    // 0x180de9ca5: xor r9, rdi
    r9 = t26;

    // 0x180de9ca8: imul r9, rax
    r9 = t27;

    // 0x180de9cac: xor r9, rsi
    r9 = t28;

    // 0x180de9cb9: xor rcx, r9
    rcx = t29;

    // 0x180de9cbc: mov r13, qword ptr [rbp - 0x28]
    r13 = v2899;

    // 0x180de9cd6: mov r12, qword ptr [rbp - 0x68]
    r12 = v3897;

    // 0x180de9cda: imul rdi, r12
    rdi = v7488;

    // 0x180de9ce0: or rcx, r8
    rcx = t30;

    // 0x180de9ce3: sete al
    rax = t31;

    // 0x180de9cf0: mov r9, rbx
    r9 = v7293;

    // 0x180de9cf3: xor r9, r8
    r9 = t32;

    // 0x180de9cf6: imul r9, r8
    r9 = t33;

    // 0x180de9cfa: mov rcx, r9
    rcx = v7529;

    // 0x180de9cfd: shr rcx, 0x3c
    rcx = t34;

    // 0x180de9d01: mov r11, r9
    r11 = v7529;

    // 0x180de9d04: shr r11, 0x20
    r11 = t35;

    // 0x180de9d08: shr r11, cl
    r11 = t36;

    // 0x180de9d0b: xor r11, r9
    r11 = t37;

    // 0x180de9d0e: imul r11, r8
    r11 = t38;

    // 0x180de9d12: xor r11, rsi
    r11 = t39;

    // 0x180de9d25: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4326;

    // 0x180de9d29: mov r8, qword ptr [rbp - 0x70]
    r8 = v5210;

    // 0x180de9d31: sete r9b
    r9 = t40;

    // 0x180de9d35: mov r14, r9
    r14 = v7599;

    // 0x180de9d42: mov r11, rbx
    r11 = v7293;

    // 0x180de9d45: xor r11, r9
    r11 = t41;

    // 0x180de9d48: imul r11, r9
    r11 = t42;

    // 0x180de9d4c: mov rcx, r11
    rcx = v7614;

    // 0x180de9d4f: shr rcx, 0x3c
    rcx = t43;

    // 0x180de9d53: mov rbx, r11
    rbx = v7614;

    // 0x180de9d56: shr rbx, 0x20
    rbx = t44;

    // 0x180de9d5a: shr rbx, cl
    rbx = t45;

    // 0x180de9d61: and r14d, eax
    r14 = t46;

    // 0x180de9d68: xor rbx, r11
    rbx = t47;

    // 0x180de9d6b: imul rbx, r9
    rbx = t48;

    // 0x180de9d6f: xor rbx, rsi
    rbx = t49;

    // 0x180de9d72: mov rcx, rbx
    rcx = v7675;

    // 0x180de9d86: mov rbx, r12
    rbx = v7496;

    // 0x180de9d89: imul rbx, rax
    rbx = v7695;

    // 0x180de9d97: add r8, rcx
    r8 = t50;

    // 0x180de9d9a: add r8, rbx
    r8 = t51;

    // 0x180de9d9d: imul r8, r14
    r8 = t52;

    // 0x180de9da1: sub rbx, r8
    rbx = t53;

    // 0x180de9dae: add r9, rbx
    r9 = t54;

    // 0x180de9db1: mov rax, qword ptr [rbp - 0x108]
    rax = v2857;

    // 0x180de9dba: mov r12, r13
    r12 = v7478;

    // 0x180de9dcf: mov rdx, rax
    rdx = v7774;

    // 0x180de9dd2: or rdx, rcx
    rdx = v7749;

    // 0x180de9ddd: mov rax, rbx
    rax = v7725;

    // 0x180de9de0: sub rax, r9
    rax = v7811;

    // 0x180de9ded: mov r13, r15
    r13 = v7643;

    // 0x180de9df0: xor r13, rdx
    r13 = v7821;

    // 0x180de9df7: mov rcx, r13
    rcx = v7832;

    // 0x180de9dfe: mov r10, r13
    r10 = v7832;

    // 0x180de9e12: add rsi, rax
    rsi = t55;

    // 0x180de9e26: mov r13, r15
    r13 = v7643;

    // 0x180de9e29: xor r13, rdx
    r13 = v7882;

    // 0x180de9e30: mov rcx, r13
    rcx = v7893;

    // 0x180de9e37: mov rax, r13
    rax = v7893;

    // 0x180de9e55: mov r11, r15
    r11 = v7643;

    // 0x180de9e58: xor r11, rdx
    r11 = v7940;

    // 0x180de9e5f: mov rcx, r11
    rcx = v7951;

    // 0x180de9e66: mov r13, r11
    r13 = v7951;

    // 0x180de9e94: mov r10, qword ptr [rbp - 0x60]
    r10 = v4194;

    // 0x180de9eb7: mov r11, r15
    r11 = v7643;

    // 0x180de9eba: xor r11, r10
    r11 = v8051;

    // 0x180de9ec1: mov rcx, r11
    rcx = v8062;

    // 0x180de9ec8: mov r13, r11
    r13 = v8062;

    // 0x180de9ef3: mov r14, r10
    r14 = v8133;

    // 0x180de9f00: mov r13, r15
    r13 = v7643;

    // 0x180de9f03: xor r13, r11
    r13 = v8137;

    // 0x180de9f0a: mov rcx, r13
    rcx = v8148;

    // 0x180de9f11: mov r10, r13
    r10 = v8148;

    // 0x180de9f36: add rbx, r10
    rbx = t56;

    // 0x180de9f39: sub rbx, r9
    rbx = v8226;

    // 0x180de9f3c: sub rbx, rsi
    rbx = v8234;

    // 0x180de9f49: add rax, rbx
    rax = t57;

    // 0x180de9f53: add rdi, r8
    rdi = t58;

    // 0x180de9f56: add rdi, r9
    rdi = v8268;

    // 0x180de9f59: add rdi, rsi
    rdi = v8276;

    // 0x180de9f66: add rcx, rdi
    rcx = t59;

    // 0x180de9f6d: add rcx, rax
    rcx = v8294;

    // 0x180de9f7d: mov rcx, rax
    rcx = v8325;

    // 0x180de9f80: or rcx, r9
    rcx = v8327;

    // 0x180de9f86: lea rsi, [rax + r9]
    rsi = v8327;

    // 0x180de9f93: lea rdx, [rax + rcx]
    rdx = v8338;

    // 0x180de9fb5: or rdx, rdi
    rdx = v8391;

    // 0x180de9fb8: mov rax, qword ptr [rbp - 0x38]
    rax = v4255;

    // 0x180de9fbe: mov rcx, rsi
    rcx = v8416;

    // 0x180de9fc1: or rcx, r9
    rcx = v8327;

    // 0x180de9fc7: add rcx, rsi
    rcx = v8427;

    // 0x180de9fd1: add rsi, r9
    rsi = v8327;

    // 0x180de9fea: or rcx, rdi
    rcx = v8492;

    // 0x180de9fed: sub rcx, rdx
    rcx = v8506;

    // 0x180de9ff5: add rdx, rcx
    rdx = v8521;

    // 0x180de9ff8: mov r10, qword ptr [rbp - 0x158]
    r10 = v2818;

    // 0x180de9fff: sub r10, rdx
    r10 = v8533;

    // 0x180dea002: mov r14, r10
    r14 = v8535;

    // 0x180dea005: imul r14, qword ptr [rbp - 0x68]
    r14 = v8543;

    // 0x180dea00a: add rcx, r14
    rcx = v8545;

    // 0x180dea00d: neg rcx
    rcx = t60;

    // 0x180dea010: imul rcx, qword ptr [rbp - 0x30]
    rcx = t61;

    // 0x180dea05a: mov r11, r9
    r11 = v8663;

    // 0x180dea061: or r8, r11
    r8 = v8673;

    // 0x180dea0a4: sub r8, rdx
    r8 = v8768;

    // 0x180dea0a7: add r8, rsi
    r8 = v8759;

    // 0x180dea0aa: sub r8, r14
    r8 = t62;

    // 0x180dea0ad: sub r8, rcx
    r8 = t63;

    // 0x180dea0ea: mov r11, r9
    r11 = v8898;

    // 0x180dea0f1: or rsi, r11
    rsi = v8908;

    // 0x180dea0f4: mov rax, qword ptr [rbp - 0x130]
    rax = v5251;

    // 0x180dea12b: sub rsi, rdx
    rsi = v9001;

    // 0x180dea12e: add rsi, rdi
    rsi = v8994;

    // 0x180dea131: sub rsi, r14
    rsi = t62;

    // 0x180dea134: sub rsi, rcx
    rsi = t64;

    // 0x180dea137: add rcx, r14
    rcx = t65;

    // 0x180dea13a: sub r10, rcx
    r10 = t66;

    // 0x180dea13d: add rcx, rdx
    rcx = v9040;

    // 0x180dea140: sub rsi, r8
    rsi = v9032;

    // 0x180dea143: sub r10, r8
    r10 = v9048;

    // 0x180dea146: add rcx, r8
    rcx = v9056;

    // 0x180dea149: mov rax, rsi
    rax = v9064;

    // 0x180dea14c: mov r14, qword ptr [rbp - 0x78]
    r14 = v7774;

    // 0x180dea154: sub r10, rax
    r10 = v9072;

    // 0x180dea157: sub rsi, rax
    rsi = v9064;

    // 0x180dea15a: add rcx, rax
    rcx = v9080;

    // 0x180dea15d: mov r15, qword ptr [rbp - 0x70]
    r15 = v8025;

    // 0x180dea165: sub rsi, r10
    rsi = v9104;

    // 0x180dea168: add rcx, r10
    rcx = v9112;

    // 0x180dea16b: mov r8, qword ptr [rbp - 0x28]
    r8 = v8179;

    // 0x180dea173: add rcx, rsi
    rcx = v9134;

    // 0x180dea176: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x180dea17d: mov rax, qword ptr [rbp - 0x48]
    rax = v8306;

    // 0x180dea18a: mov rax, qword ptr [rbp - 0x60]
    rax = v4194;

    // 0x180dea193: mov rcx, rax
    rcx = v9191;

    // 0x180dea196: mov r9, qword ptr [rbp - 0x68]
    r9 = v3897;

    // 0x180dea1a2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7646;

    // 0x180dea1a6: or eax, edi
    rax = t46;

    // 0x180dea1a8: or eax, dword ptr [rbp - 0x50]
    rax = t46;

    // 0x180dea1ae: and ecx, eax
    rcx = t67;

    // 0x180dea1b0: mov rax, qword ptr [rbp - 0x168]
    rax = v2844;

    // 0x180dea1b7: mov rdx, qword ptr [rbp - 0x160]
    rdx = v2997;

    // 0x180dea1be: sub rdx, rax
    rdx = t68;

    // 0x180dea1c1: or ecx, r8d
    rcx = t67;

    // 0x180dea1c4: imul rcx, rdx
    rcx = t69;

    // 0x180dea1c8: add rcx, rax
    rcx = t70;

    // 0x180dea1d0: mov rax, qword ptr [rbp - 0x148]
    rax = v4698;

    // 0x180dea1d7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4688;

    // 0x180dea1de: add rax, rcx
    rax = v9283;

    // 0x180dea1f6: mov r10, qword ptr [rbp - 0x40]
    r10 = v4823;

    // 0x180dea205: or r10, rax
    r10 = v9303;

    // 0x180dea208: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4836;

    // 0x180dea213: add rdx, qword ptr [rbp - 0x150]
    rdx = v4752;

    // 0x180dea21a: mov rax, qword ptr [rbp - 0x98]
    rax = v6675;

    // 0x180dea221: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6736;

    // 0x180dea235: mov rcx, r10
    rcx = v9335;

    // 0x180dea23b: imul rdx, qword ptr [rbp - 0x18]
    rdx = v9384;

    // 0x180dea244: mov r13, qword ptr [rbp - 0x170]
    r13 = v2970;

    // 0x180dea24b: sub r13, r8
    r13 = t71;

    // 0x180dea24e: mov rsi, r13
    rsi = v9400;

    // 0x180dea251: imul rsi, r9
    rsi = v9408;

    // 0x180dea255: add rdx, rsi
    rdx = t72;

    // 0x180dea258: mov rax, rdx
    rax = v9414;

    // 0x180dea25b: mov r11, rdx
    r11 = v9414;

    // 0x180dea25e: neg rax
    rax = t73;

    // 0x180dea261: mov rdx, rax
    rdx = v9426;

    // 0x180dea264: imul rdx, rdi
    rdx = t74;

    // 0x180dea272: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6809;

    // 0x180dea27c: mov r9, r10
    r9 = v9459;

    // 0x180dea283: or r12, r9
    r12 = v9375;

    // 0x180dea2b3: add r12, rdi
    r12 = v9518;

    // 0x180dea2b6: mov rdi, r12
    rdi = v9544;

    // 0x180dea2b9: sub rdi, r11
    rdi = t75;

    // 0x180dea2bc: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6862;

    // 0x180dea2c7: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6773;

    // 0x180dea2ce: or r10, r9
    r10 = v9571;

    // 0x180dea2ea: add r9, r11
    r9 = v9582;

    // 0x180dea2ed: sub rax, rcx
    rax = t76;

    // 0x180dea2f0: add rax, r9
    rax = t77;

    // 0x180dea2f3: sub rdi, rdx
    rdi = t78;

    // 0x180dea2f6: sub rax, rdx
    rax = t79;

    // 0x180dea2f9: add rdx, rsi
    rdx = t80;

    // 0x180dea2fc: sub r13, rdx
    r13 = t81;

    // 0x180dea2ff: add rdx, r8
    rdx = t82;

    // 0x180dea307: sub rax, rdi
    rax = v9630;

    // 0x180dea30a: sub r13, rdi
    r13 = v9646;

    // 0x180dea30d: add rdx, rdi
    rdx = v9654;

    // 0x180dea310: mov rcx, rax
    rcx = v9666;

    // 0x180dea317: mov rsi, r13
    rsi = v9674;

    // 0x180dea31a: sub rsi, rcx
    rsi = v9696;

    // 0x180dea31d: sub rax, rcx
    rax = v9666;

    // 0x180dea320: add rdx, rcx
    rdx = v9682;

    // 0x180dea327: sub rax, rsi
    rax = v9706;

    // 0x180dea32a: add rdx, rsi
    rdx = v9714;

    // 0x180dea332: add rdx, rax
    rdx = v9734;

    // 0x180dea335: mov r11, qword ptr [rbp - 0x108]
    r11 = v2857;

    // 0x180dea345: mov r9, qword ptr [rbp - 0x88]
    r9 = v7643;

    // 0x180dea34c: mov r8, r9
    r8 = v9773;

    // 0x180dea352: mov rax, qword ptr [rbp - 0x38]
    rax = v4255;

    // 0x180dea359: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x180dea379: sub rax, r8
    rax = v9786;

    // 0x180dea37c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5190;

    // 0x180dea384: add r8, rax
    r8 = v9828;

    // 0x180dea387: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3015;

    // 0x180dea38e: sub rbx, r8
    rbx = v9840;

    // 0x180dea391: mov r15, qword ptr [rbp - 0x100]
    r15 = v4346;

    // 0x180dea398: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9382;

    // 0x180dea39f: imul rdi, r15
    rdi = v9854;

    // 0x180dea3a7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3041;

    // 0x180dea3bb: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3897;

    // 0x180dea3c3: imul rsi, rdi
    rsi = v9810;

    // 0x180dea3d5: imul rsi, rdi
    rsi = v9927;

    // 0x180dea3d9: imul rdi, rbx
    rdi = v9842;

    // 0x180dea3dd: add rax, rdi
    rax = v9933;

    // 0x180dea3e0: neg rax
    rax = t83;

    // 0x180dea3f1: mov r10, qword ptr [rbp - 0x30]
    r10 = v7646;

    // 0x180dea3f5: imul rax, r10
    rax = t84;

    // 0x180dea3f9: sub r9, r8
    r9 = v9970;

    // 0x180dea3fc: sub r9, rdi
    r9 = t85;

    // 0x180dea3ff: sub r9, rax
    r9 = t86;

    // 0x180dea402: mov r11, qword ptr [rbp - 0x38]
    r11 = v4255;

    // 0x180dea409: sub r11, r8
    r11 = v10009;

    // 0x180dea40c: sub r11, rdi
    r11 = t85;

    // 0x180dea40f: sub r11, rax
    r11 = t87;

    // 0x180dea412: add rax, rdi
    rax = t88;

    // 0x180dea415: mov rdi, rbx
    rdi = v9842;

    // 0x180dea418: sub rdi, rax
    rdi = t89;

    // 0x180dea41b: add rax, r8
    rax = v10040;

    // 0x180dea423: sub r11, r9
    r11 = v10032;

    // 0x180dea426: sub rdi, r9
    rdi = v10050;

    // 0x180dea429: add rax, r9
    rax = v10058;

    // 0x180dea42c: mov rcx, r11
    rcx = v10070;

    // 0x180dea42f: mov r9, qword ptr [rbp - 0x78]
    r9 = v7774;

    // 0x180dea437: sub rdi, rcx
    rdi = v10078;

    // 0x180dea43a: sub r11, rcx
    r11 = v10070;

    // 0x180dea43d: add rax, rcx
    rax = v10086;

    // 0x180dea440: mov r14, qword ptr [rbp - 0x70]
    r14 = v8025;

    // 0x180dea448: sub r11, rdi
    r11 = v10110;

    // 0x180dea44b: add rax, rdi
    rax = v10118;

    // 0x180dea44e: mov r13, qword ptr [rbp - 0x28]
    r13 = v8179;

    // 0x180dea456: add rax, r11
    rax = v10140;

    // 0x180dea459: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x180dea474: imul rax, r10
    rax = t90;

    // 0x180dea478: sub rsi, rax
    rsi = t91;

    // 0x180dea485: add rcx, rsi
    rcx = t92;

    // 0x180dea488: mov rbx, rsi
    rbx = v10189;

    // 0x180dea48b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7789;

    // 0x180dea493: or rsi, r14
    rsi = v10126;

    // 0x180dea496: or rsi, r13
    rsi = v10148;

    // 0x180dea4a3: mov r11, qword ptr [rbp - 0x180]
    r11 = v3028;

    // 0x180dea4aa: imul rdi, r11
    rdi = t93;

    // 0x180dea4b2: add rdi, r11
    rdi = v10231;

    // 0x180dea4b5: mov r11, r8
    r11 = v10162;

    // 0x180dea4bf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9862;

    // 0x180dea4c3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9382;

    // 0x180dea4ca: add rdi, rdx
    rdi = v10262;

    // 0x180dea4d6: imul rdi, r10
    rdi = t94;

    // 0x180dea4da: sub r12, rdi
    r12 = t95;

    // 0x180dea4e2: add rdx, rdi
    rdx = v10306;

    // 0x180dea4e5: sub r15, rdi
    r15 = t96;

    // 0x180dea4e8: add rsi, rdx
    rsi = v10322;

    // 0x180dea4eb: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v9887;

    // 0x180dea4f2: sub rdi, rdx
    rdi = t97;

    // 0x180dea4f5: add rsi, r12
    rsi = v10338;

    // 0x180dea4f8: mov rdx, r15
    rdx = v10330;

    // 0x180dea4fb: sub rdx, r12
    rdx = v10364;

    // 0x180dea4fe: sub rdi, r12
    rdi = v10348;

    // 0x180dea501: mov r8, r9
    r8 = v10096;

    // 0x180dea508: add rsi, r8
    rsi = v10356;

    // 0x180dea50b: sub rdi, r8
    rdi = v10374;

    // 0x180dea50e: sub rdx, r8
    rdx = v10366;

    // 0x180dea515: add rsi, rdi
    rsi = v10388;

    // 0x180dea518: sub rdx, rdi
    rdx = v10404;

    // 0x180dea51f: add rdx, rsi
    rdx = v10416;

    // 0x180dea529: mov r12, r11
    r12 = v10249;

    // 0x180dea536: add rdx, qword ptr [rbp - 0xc0]
    rdx = t98;

    // 0x180dea53d: imul rdx, r10
    rdx = t99;

    // 0x180dea54b: sub rsi, rdx
    rsi = t100;

    // 0x180dea552: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8208;

    // 0x180dea559: sub rdi, rdx
    rdi = t101;

    // 0x180dea55c: sub rdi, rsi
    rdi = v10487;

    // 0x180dea55f: mov r10, rdi
    r10 = v10495;

    // 0x180dea56c: add rdi, r10
    rdi = t102;

    // 0x180dea56f: add rdx, qword ptr [rbp - 0x110]
    rdx = t103;

    // 0x180dea576: add rdx, rsi
    rdx = v10515;

    // 0x180dea583: add rsi, rdx
    rsi = t104;

    // 0x180dea58a: add rsi, rdi
    rsi = v10533;

    // 0x180dea594: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9912;

    // 0x180dea59f: sub rbx, rcx
    rbx = v10207;

    // 0x180dea5ac: add rdx, rbx
    rdx = t105;

    // 0x180dea5b3: sub rbx, rdx
    rbx = v10574;

    // 0x180dea5c0: add rsi, rbx
    rsi = t106;

    // 0x180dea5c7: add rax, rdi
    rax = t107;

    // 0x180dea5ca: add rax, rcx
    rax = v10618;

    // 0x180dea5cd: add rax, rdx
    rax = v10626;

    // 0x180dea5d0: add rax, rsi
    rax = v10634;

    // 0x180dea5d3: add rax, qword ptr [rbp - 0x48]
    rax = t108;

    // 0x180dea5e1: add rcx, rax
    rcx = t109;

    // 0x180dea5eb: pop rbp
    rbp = v2057;

    // 0x180f58b22: mov rbp, rsp
    rbp = v10681;

    // 0x180f58b2c: mov rax, qword ptr [r12 + 0x38]
    rax = v9148;

    // 0x180f58b35: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180f58b3d: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v10241;

    // 0x180f58b4c: mov r9, qword ptr [r12 + 0x198]
    r9 = v10545;

    // 0x180f58b5e: xor rdx, r9
    rdx = t110;

    // 0x180f58b70: seta al
    rax = t111;

    // 0x180f58b81: xor rcx, r9
    rcx = t112;

    // 0x180f58b84: sub rcx, rdx
    rcx = t113;

    // 0x180f58b91: add rsi, rcx
    rsi = t114;

    // 0x180f58b94: imul rsi, rax
    rsi = t115;

    // 0x180f58b98: add rdx, rbx
    rdx = t116;

    // 0x180f58b9f: add rdx, rsi
    rdx = t117;

    // 0x180f58bac: imul rcx, rdi
    rcx = t118;

    // 0x180f58bba: mov rdi, rcx
    rdi = v10832;

    // 0x180f58bbd: mov r8, rcx
    r8 = v10832;

    // 0x180f58bc7: xor rdi, rsi
    rdi = t119;

    // 0x180f58bca: imul rdi, rsi
    rdi = t120;

    // 0x180f58bce: mov rcx, rdi
    rcx = v10860;

    // 0x180f58bd1: shr rcx, 0x3c
    rcx = t121;

    // 0x180f58bd5: mov rax, rdi
    rax = v10860;

    // 0x180f58bd8: shr rax, 0x20
    rax = t122;

    // 0x180f58bdc: shr rax, cl
    rax = t123;

    // 0x180f58bdf: xor rax, rdi
    rax = t124;

    // 0x180f58be2: imul rax, rsi
    rax = t125;

    // 0x180f58be6: mov r10, rax
    r10 = v10896;

    // 0x180f58bf3: mov rdi, r8
    rdi = v10840;

    // 0x180f58bf6: xor rdi, rsi
    rdi = t126;

    // 0x180f58bf9: imul rdi, rsi
    rdi = t127;

    // 0x180f58bfd: mov rcx, rdi
    rcx = v10913;

    // 0x180f58c00: shr rcx, 0x3c
    rcx = t128;

    // 0x180f58c04: mov r11, rdi
    r11 = v10913;

    // 0x180f58c07: shr r11, 0x20
    r11 = t129;

    // 0x180f58c0b: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180f58c17: shr r11, cl
    r11 = t130;

    // 0x180f58c1a: xor r11, rdi
    r11 = t131;

    // 0x180f58c1d: mov rax, qword ptr [r12 + 0x78]
    rax = v9262;

    // 0x180f58c29: imul r11, rsi
    r11 = t132;

    // 0x180f58c31: mov rax, qword ptr [r12 + 0x80]
    rax = v9746;

    // 0x180f58c40: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180f58c4f: mov rax, qword ptr [r12 + 0xc8]
    rax = v10154;

    // 0x180f58c6a: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180f58c79: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180f58c88: mov rax, qword ptr [r12 + 0x170]
    rax = v10436;

    // 0x180f58c97: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180f58ca6: mov r8, qword ptr [r12]
    r8 = v9158;

    // 0x180f58cc2: xor rsi, r9
    rsi = t133;

    // 0x180f58cc5: mov r13, r9
    r13 = v10731;

    // 0x180f58cdd: mov rcx, r9
    rcx = v11135;

    // 0x180f58ce0: sub rcx, rsi
    rcx = t134;

    // 0x180f58ced: add rdi, rcx
    rdi = t135;

    // 0x180f58cf0: xor r10, r11
    r10 = t136;

    // 0x180f58cfa: add r8, r10
    r8 = t137;

    // 0x180f58d04: mov rcx, rax
    rcx = v11098;

    // 0x180f58d0b: mov rdx, rax
    rdx = v11098;

    // 0x180f58d24: sub r8, rax
    r8 = v11228;

    // 0x180f58d40: mov rdx, rax
    rdx = v11098;

    // 0x180f58d57: mov r14, rax
    r14 = v11098;

    // 0x180f58d5a: xor r14, r10
    r14 = v11324;

    // 0x180f58d61: mov rcx, r14
    rcx = v11335;

    // 0x180f58d68: mov r11, r14
    r11 = v11335;

    // 0x180f58d83: mov r12, rax
    r12 = v11098;

    // 0x180f58d86: xor r12, r15
    r12 = v11364;

    // 0x180f58d8d: mov rcx, r12
    rcx = v11386;

    // 0x180f58d94: mov r8, r12
    r8 = v11386;

    // 0x180f58dc6: mov r14, rax
    r14 = v11098;

    // 0x180f58dc9: xor r14, r11
    r14 = v11453;

    // 0x180f58dd0: mov rcx, r14
    rcx = v11464;

    // 0x180f58dd7: mov r15, r14
    r15 = v11464;

    // 0x180f58e02: mov r15, rax
    r15 = v11098;

    // 0x180f58e05: xor r15, r14
    r15 = v11520;

    // 0x180f58e0c: mov rcx, r15
    rcx = v11531;

    // 0x180f58e13: mov r12, r15
    r12 = v11531;

    // 0x180f58e4b: xor r8, r13
    r8 = t138;

    // 0x180f58e4e: sub r9, r8
    r9 = t139;

    // 0x180f58e5b: mov r12, rax
    r12 = v11098;

    // 0x180f58e5e: xor r12, r15
    r12 = v11627;

    // 0x180f58e65: mov rcx, r12
    rcx = v11638;

    // 0x180f58e6c: mov r14, r12
    r14 = v11638;

    // 0x180f58e80: add r10, r9
    r10 = t140;

    // 0x180f58e94: mov r12, rax
    r12 = v11098;

    // 0x180f58e97: xor r12, r15
    r12 = v11688;

    // 0x180f58e9e: mov rcx, r12
    rcx = v11699;

    // 0x180f58ea5: mov r9, r12
    r9 = v11699;

    // 0x180f58ec3: mov r12, rax
    r12 = v11098;

    // 0x180f58ec6: xor r12, r15
    r12 = v11746;

    // 0x180f58ecd: mov rcx, r12
    rcx = v11757;

    // 0x180f58ed4: mov r13, r12
    r13 = v11757;

    // 0x180f58f0f: mov r12, rax
    r12 = v11098;

    // 0x180f58f12: xor r12, r15
    r12 = v11829;

    // 0x180f58f19: mov rcx, r12
    rcx = v11840;

    // 0x180f58f20: mov r13, r12
    r13 = v11840;

    // 0x180f58f54: imul rdi, r9
    rdi = v11155;

    // 0x180f58f5e: mov r9, rax
    r9 = v11098;

    // 0x180f58f65: mov r11, rax
    r11 = v11098;

    // 0x180f58f7b: mov r12, rax
    r12 = v11098;

    // 0x180f58ff5: imul r10, rax
    r10 = v11669;

    // 0x180f59003: add rcx, r10
    rcx = t141;

    // 0x180f59006: sub r8, rsi
    r8 = t142;

    // 0x180f59009: sub r8, rdi
    r8 = t143;

    // 0x180f5900c: add rcx, r8
    rcx = t144;

    // 0x180f5900f: add rsi, qword ptr [rbp - 0x18]
    rsi = t145;

    // 0x180f59013: add rsi, rdi
    rsi = t146;

    // 0x180f59016: imul rcx, qword ptr [rbp - 0x68]
    rcx = t147;

    // 0x180f5901b: add rsi, rcx
    rsi = t148;

    // 0x180f59033: mov rax, rsi
    rax = v12249;

    // 0x180f5904d: add rcx, rsi
    rcx = v12273;

    // 0x180f59053: mov rdx, rsi
    rdx = v12249;

    // 0x180f59078: mov r8, rcx
    r8 = v12342;

    // 0x180f5908c: mov r10, r11
    r10 = v12360;

    // 0x180f5908f: sub r11, r8
    r11 = v12360;

    // 0x180f59092: sub r11, r8
    r11 = v12369;

    // 0x180f59098: mov r9, r12
    r9 = v11983;

    // 0x180f590a8: mov rbx, rsi
    rbx = v12400;

    // 0x180f590af: mov rdi, rbx
    rdi = v12409;

    // 0x180f590b2: sub rbx, rsi
    rbx = v12409;

    // 0x180f590b5: sub rbx, rsi
    rbx = v12418;

    // 0x180f590c6: sub rdi, rsi
    rdi = v12416;

    // 0x180f590c9: sub r10, r8
    r10 = v12367;

    // 0x180f590cc: mov r12, r11
    r12 = v12377;

    // 0x180f590de: mov r13, rdi
    r13 = v12455;

    // 0x180f590e5: mov rdx, r10
    rdx = v12463;

    // 0x180f590f0: add r11, rbx
    r11 = v12426;

    // 0x180f590fd: mov r14, r11
    r14 = v12519;

    // 0x180f59114: add r10, rdi
    r10 = v12455;

    // 0x180f5911b: add rdi, r11
    rdi = v12519;

    // 0x180f5911e: add r10, rax
    r10 = v12538;

    // 0x180f59121: add r10, r12
    r10 = v12473;

    // 0x180f59124: add rdx, r13
    rdx = v12496;

    // 0x180f59127: add rdx, r10
    rdx = v12590;

    // 0x180f5912a: mov r12, qword ptr [rbp - 0x90]
    r12 = v11983;

    // 0x180f59131: mov rbx, r12
    rbx = v12614;

    // 0x180f5913e: sub rdx, rbx
    rdx = v12606;

    // 0x180f59145: sub rdx, rax
    rdx = v12632;

    // 0x180f59162: or rdx, rdi
    rdx = v12652;

    // 0x180f5916d: lea r11, [rdx + rax]
    r11 = v12698;

    // 0x180f59195: or r8, rsi
    r8 = v12743;

    // 0x180f59205: mov r10, rdx
    r10 = v12684;

    // 0x180f59208: xor r10, r9
    r10 = v12949;

    // 0x180f5920f: mov rcx, r10
    rcx = v12960;

    // 0x180f59216: mov r8, r10
    r8 = v12960;

    // 0x180f5921d: shr r8, cl
    r8 = v12975;

    // 0x180f5922a: mov r11, rdx
    r11 = v12684;

    // 0x180f5922d: xor r11, rax
    r11 = v12989;

    // 0x180f59234: mov rcx, r11
    rcx = v13000;

    // 0x180f5923b: mov rdi, r11
    rdi = v13000;

    // 0x180f5926d: mov r9, rdx
    r9 = v12684;

    // 0x180f59270: xor r9, r8
    r9 = v13067;

    // 0x180f59277: mov rcx, r9
    rcx = v13078;

    // 0x180f5927e: mov r10, r9
    r10 = v13078;

    // 0x180f592ac: xor rdx, rax
    rdx = v13141;

    // 0x180f592b3: mov rcx, rdx
    rcx = v13150;

    // 0x180f592ba: mov r9, rdx
    r9 = v13150;

    // 0x180f592f3: or rax, qword ptr [rbp - 0x70]
    rax = v13238;

    // 0x180f592f7: imul rax, qword ptr [rbp - 8]
    rax = v12436;

    // 0x180f592fc: mov r9, rax
    r9 = v13258;

    // 0x180f59306: mov rax, qword ptr [rbp - 0x88]
    rax = v12249;

    // 0x180f59320: mov rdi, rax
    rdi = v13275;

    // 0x180f59323: mov r8, rax
    r8 = v13275;

    // 0x180f59352: mov rcx, r8
    rcx = v13299;

    // 0x180f5937b: mov rcx, r12
    rcx = v12614;

    // 0x180f5937e: mov r10, r12
    r10 = v12614;

    // 0x180f5938e: mov r13, rdx
    r13 = v13461;

    // 0x180f5939e: mov rax, r12
    rax = v12614;

    // 0x180f593d0: mov rdi, rax
    rdi = v13568;

    // 0x180f5940a: mov rbx, rdx
    rbx = v13652;

    // 0x180f59414: mov rax, r12
    rax = v12614;

    // 0x180f5947c: mov r14, rcx
    r14 = v13767;

    // 0x180f594ba: mov rbx, qword ptr [rbp - 0x20]
    rbx = v13661;

    // 0x180f59501: mov rax, qword ptr [rbp - 0x10]
    rax = v13724;

    // 0x180f59505: mov rsi, qword ptr [rbp - 8]
    rsi = v13461;

    // 0x180f59515: mov r11, rbx
    r11 = v13976;

    // 0x180f59586: mov r8, qword ptr [rbp - 0x20]
    r8 = v13957;

    // 0x180f5959a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v13800;

    // 0x180f5960f: mov r14, qword ptr [rbp - 8]
    r14 = v14184;

    // 0x180f59640: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v13546;

    // 0x180f5964a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v13494;

    // 0x180f59654: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v13575;

    // 0x180f5965e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v13652;

    // 0x180f59688: mov r8, qword ptr [rbp - 0x10]
    r8 = v13724;

    // 0x180f59690: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v13767;

    // 0x180f5969b: mov r8, qword ptr [rbp - 0x40]
    r8 = v13706;

    // 0x180f59755: mov rcx, r14
    rcx = v14522;

    // 0x180f59758: or rcx, r10
    rcx = v15006;

    // 0x180f5976c: or rdx, r12
    rdx = v15031;

    // 0x180f59779: mov r8, rdx
    r8 = v15038;

    // 0x180f5977c: xor r8, rdi
    r8 = v15045;

    // 0x180f59783: mov rcx, r8
    rcx = v15056;

    // 0x180f5978a: mov rsi, r8
    rsi = v15056;

    // 0x180f59791: shr rsi, cl
    rsi = v15071;

    // 0x180f5979e: mov r10, rdx
    r10 = v15038;

    // 0x180f597a1: xor r10, r9
    r10 = v15085;

    // 0x180f597a8: mov rcx, r10
    rcx = v15096;

    // 0x180f597af: mov r11, r10
    r11 = v15096;

    // 0x180f597e1: mov r9, rdx
    r9 = v15038;

    // 0x180f597e4: xor r9, r8
    r9 = v15163;

    // 0x180f597eb: mov rcx, r9
    rcx = v15174;

    // 0x180f597f2: mov r10, r9
    r10 = v15174;

    // 0x180f59820: xor rdx, rdi
    rdx = v15237;

    // 0x180f59827: mov rcx, rdx
    rcx = v15246;

    // 0x180f5982e: mov r9, rdx
    r9 = v15246;

    // 0x180f5987e: mov r8, qword ptr [rbp - 0x120]
    r8 = v10832;

    // 0x180f59885: mov rsi, r8
    rsi = v15359;

    // 0x180f59888: xor rsi, rdx
    rsi = t149;

    // 0x180f5988b: imul rsi, rdx
    rsi = t150;

    // 0x180f5988f: mov rcx, rsi
    rcx = v15370;

    // 0x180f59892: shr rcx, 0x3c
    rcx = t151;

    // 0x180f59896: mov rdi, rsi
    rdi = v15370;

    // 0x180f59899: shr rdi, 0x20
    rdi = t152;

    // 0x180f5989d: shr rdi, cl
    rdi = t153;

    // 0x180f598a0: xor rdi, rsi
    rdi = t154;

    // 0x180f598a3: imul rdi, rdx
    rdi = t155;

    // 0x180f598a7: mov r9, qword ptr [rbp - 0x68]
    r9 = v10759;

    // 0x180f598af: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11163;

    // 0x180f598b6: mov rdx, rcx
    rdx = v15416;

    // 0x180f598b9: neg rdx
    rdx = t156;

    // 0x180f598bc: mov r11, rdx
    r11 = v15420;

    // 0x180f598d0: sub rbx, rcx
    rbx = t157;

    // 0x180f598d3: mov r10, qword ptr [rbp - 0x80]
    r10 = v10975;

    // 0x180f598d7: xor rdi, r10
    rdi = t158;

    // 0x180f598e6: xor rdx, rdi
    rdx = t159;

    // 0x180f598e9: sete cl
    rcx = t160;

    // 0x180f598fa: mov rdi, r8
    rdi = v15359;

    // 0x180f598fd: mov r14, r8
    r14 = v15359;

    // 0x180f59900: xor rdi, rsi
    rdi = t161;

    // 0x180f59903: imul rdi, rsi
    rdi = t162;

    // 0x180f59907: mov rcx, rdi
    rcx = v15502;

    // 0x180f5990a: shr rcx, 0x3c
    rcx = t163;

    // 0x180f5990e: mov r8, rdi
    r8 = v15502;

    // 0x180f59911: shr r8, 0x20
    r8 = t164;

    // 0x180f59915: shr r8, cl
    r8 = t165;

    // 0x180f59918: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12322;

    // 0x180f5991c: mov r12, qword ptr [rbp - 0x98]
    r12 = v13258;

    // 0x180f5992a: xor r8, rdi
    r8 = t166;

    // 0x180f5992d: imul r8, rsi
    r8 = t167;

    // 0x180f59931: xor r8, r10
    r8 = t168;

    // 0x180f59934: mov rax, r10
    rax = v15451;

    // 0x180f59941: xor rdi, r8
    rdi = t169;

    // 0x180f5994e: mov r8, r14
    r8 = v15493;

    // 0x180f59951: xor r8, rsi
    r8 = t170;

    // 0x180f59954: imul r8, rsi
    r8 = t171;

    // 0x180f59958: mov rcx, r8
    rcx = v15585;

    // 0x180f5995b: shr rcx, 0x3c
    rcx = t172;

    // 0x180f5995f: mov r10, r8
    r10 = v15585;

    // 0x180f59962: shr r10, 0x20
    r10 = t173;

    // 0x180f59966: shr r10, cl
    r10 = t174;

    // 0x180f59969: xor r10, r8
    r10 = t175;

    // 0x180f5996c: imul r10, rsi
    r10 = t176;

    // 0x180f59970: xor r10, rax
    r10 = t177;

    // 0x180f5997d: xor rsi, r10
    rsi = t178;

    // 0x180f59980: or rsi, rdi
    rsi = t179;

    // 0x180f59983: or rdx, rsi
    rdx = t180;

    // 0x180f59986: setne cl
    rcx = t181;

    // 0x180f59989: or cl, byte ptr [rbp - 0x18]
    rcx = t182;

    // 0x180f5998c: movzx eax, cl
    rax = t183;

    // 0x180f59993: imul rbx, rax
    rbx = t184;

    // 0x180f59997: mov rdx, r11
    rdx = v15428;

    // 0x180f5999a: sub rdx, rbx
    rdx = t185;

    // 0x180f599a7: add rdi, rdx
    rdi = t186;

    // 0x180f599aa: imul rdi, qword ptr [rbp - 0x70]
    rdi = v15695;

    // 0x180f599af: sub rdx, rdi
    rdx = t187;

    // 0x180f599bc: add r8, rdx
    r8 = t188;

    // 0x180f599bf: mov ecx, r9d
    rcx = t189;

    // 0x180f599c2: and cl, byte ptr [rbp - 0xe8]
    rcx = t190;

    // 0x180f599c8: and r13b, r9b
    r13 = t191;

    // 0x180f599cb: movzx r10d, cl
    r10 = t192;

    // 0x180f599d3: movzx eax, r13b
    rax = t193;

    // 0x180f599db: or rax, r10
    rax = t194;

    // 0x180f599e2: imul r8, rax
    r8 = t195;

    // 0x180f599e6: sub rdx, r8
    rdx = t196;

    // 0x180f599f3: mov r13, r12
    r13 = v15543;

    // 0x180f599f6: xor r13, r11
    r13 = v15802;

    // 0x180f599fd: mov rcx, r13
    rcx = v15813;

    // 0x180f59a04: mov r15, r13
    r15 = v15813;

    // 0x180f59a18: add r10, rdx
    r10 = t197;

    // 0x180f59a2c: mov r11, r12
    r11 = v15543;

    // 0x180f59a2f: xor r11, rdx
    r11 = v15863;

    // 0x180f59a36: mov rcx, r11
    rcx = v15874;

    // 0x180f59a3d: mov r13, r11
    r13 = v15874;

    // 0x180f59a68: mov rax, r12
    rax = v15543;

    // 0x180f59a6b: xor rax, r11
    rax = v15930;

    // 0x180f59a72: mov rcx, rax
    rcx = v15941;

    // 0x180f59a79: mov r13, rax
    r13 = v15941;

    // 0x180f59a9a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12168;

    // 0x180f59a9e: and cl, r9b
    rcx = t191;

    // 0x180f59aa1: movzx ecx, cl
    rcx = t198;

    // 0x180f59aa8: imul r10, rcx
    r10 = t199;

    // 0x180f59abf: mov r11, r12
    r11 = v15543;

    // 0x180f59ac2: xor r11, rdx
    r11 = v16041;

    // 0x180f59ac9: mov rcx, r11
    rcx = v16052;

    // 0x180f59ad0: mov r13, r11
    r13 = v16052;

    // 0x180f59afe: mov rdx, rcx
    rdx = v16115;

    // 0x180f59b0f: mov r11, r12
    r11 = v15543;

    // 0x180f59b12: xor r11, rax
    r11 = v16135;

    // 0x180f59b19: mov rcx, r11
    rcx = v16146;

    // 0x180f59b20: mov r9, r11
    r9 = v16146;

    // 0x180f59b34: sub r9, qword ptr [rbp - 0xe0]
    r9 = t200;

    // 0x180f59b42: mov rax, r9
    rax = v16193;

    // 0x180f59b45: sub rax, rbx
    rax = t201;

    // 0x180f59b48: sub rax, rdi
    rax = t202;

    // 0x180f59b4b: sub rax, r8
    rax = t203;

    // 0x180f59b4e: sub rax, r10
    rax = t204;

    // 0x180f59b5b: add rcx, rax
    rcx = t205;

    // 0x180f59b5e: add rbx, qword ptr [rbp - 0x130]
    rbx = t206;

    // 0x180f59b65: add rbx, rdi
    rbx = t207;

    // 0x180f59b68: add rbx, r8
    rbx = t208;

    // 0x180f59b6b: add rbx, r10
    rbx = t209;

    // 0x180f59b78: add rax, rbx
    rax = t210;

    // 0x180f59b7f: add rax, rcx
    rax = v16290;

    // 0x180f59b8e: mov rcx, rax
    rcx = v16321;

    // 0x180f59b91: or rcx, rdi
    rcx = v16323;

    // 0x180f59b97: add rcx, rax
    rcx = v16334;

    // 0x180f59ba1: add rax, rdi
    rax = v16323;

    // 0x180f59bc6: or rcx, r8
    rcx = v16399;

    // 0x180f59bce: sete al
    rax = t211;

    // 0x180f59bd1: mov r8, qword ptr [rbp - 0x10]
    r8 = v15476;

    // 0x180f59bd5: and r8d, eax
    r8 = t212;

    // 0x180f59bdc: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10703;

    // 0x180f59be0: sub rdx, rcx
    rdx = v16459;

    // 0x180f59be3: mov rsi, rdx
    rsi = v16461;

    // 0x180f59be6: imul rsi, r8
    rsi = t213;

    // 0x180f59bea: add rcx, rsi
    rcx = v16471;

    // 0x180f59bed: mov r14, qword ptr [rbp - 0x88]
    r14 = v12249;

    // 0x180f59bf7: mov r8, rax
    r8 = v16485;

    // 0x180f59bfa: or r8, rdi
    r8 = v16323;

    // 0x180f59c00: add r8, rax
    r8 = v16496;

    // 0x180f59c0a: add rax, rdi
    rax = v16323;

    // 0x180f59c25: sub r8, rcx
    r8 = t214;

    // 0x180f59c28: add r8, r10
    r8 = v16575;

    // 0x180f59c2b: mov rax, rdx
    rax = v16461;

    // 0x180f59c2e: sub rax, rsi
    rax = t215;

    // 0x180f59c31: imul r8, qword ptr [rbp - 0x18]
    r8 = v16583;

    // 0x180f59c36: add rcx, r8
    rcx = t216;

    // 0x180f59c39: sub rax, r8
    rax = t217;

    // 0x180f59c40: mov rsi, rax
    rsi = v16613;

    // 0x180f59c43: imul rsi, qword ptr [rbp - 0x70]
    rsi = v16632;

    // 0x180f59c8e: mov r11, rax
    r11 = v16734;

    // 0x180f59c95: or rdi, r11
    rdi = v16744;

    // 0x180f59cd6: sub rdi, rcx
    rdi = t218;

    // 0x180f59cd9: add rdi, rax
    rdi = v16846;

    // 0x180f59cdc: sub rdi, rsi
    rdi = t219;

    // 0x180f59cdf: imul rdi, qword ptr [rbp - 8]
    rdi = t220;

    // 0x180f59d18: mov r11, rax
    r11 = v16953;

    // 0x180f59d1f: or r10, r11
    r10 = v16963;

    // 0x180f59d22: mov r9, qword ptr [rbp - 0x140]
    r9 = v13301;

    // 0x180f59d5a: sub r10, rcx
    r10 = t218;

    // 0x180f59d5d: add r10, rax
    r10 = v17063;

    // 0x180f59d60: sub r10, rsi
    r10 = t221;

    // 0x180f59d63: lea rax, [rsi + rdi]
    rax = t222;

    // 0x180f59d67: sub r10, rdi
    r10 = t223;

    // 0x180f59d6a: add rcx, rax
    rcx = t224;

    // 0x180f59d6d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16613;

    // 0x180f59d71: sub rdx, rax
    rdx = t225;

    // 0x180f59d74: imul r10, qword ptr [rbp - 0x20]
    r10 = t226;

    // 0x180f59d79: add rcx, r10
    rcx = t227;

    // 0x180f59d7c: sub rdx, r10
    rdx = t228;

    // 0x180f59d7f: mov r14, qword ptr [rbp - 0x60]
    r14 = v16008;

    // 0x180f59d83: or r14, qword ptr [rbp - 0x80]
    r14 = v17135;

    // 0x180f59d87: imul rdx, r14
    rdx = t229;

    // 0x180f59d8f: add rdx, rcx
    rdx = t230;

    // 0x180f59d92: mov rbx, qword ptr [rbp - 0x168]
    rbx = v11081;

    // 0x180f59d99: mov rax, rbx
    rax = v17167;

    // 0x180f59d9c: mov rdi, qword ptr [rbp - 0x170]
    rdi = v11042;

    // 0x180f59da3: and rax, rdi
    rax = t231;

    // 0x180f59da6: add rax, rax
    rax = t232;

    // 0x180f59da9: lea rcx, [rbx + rdi]
    rcx = t233;

    // 0x180f59dad: mov r8, rcx
    r8 = v17188;

    // 0x180f59db0: sub rcx, rax
    rcx = t234;

    // 0x180f59db3: mov rax, rbx
    rax = v17167;

    // 0x180f59db6: shr rax, 0x28
    rax = t235;

    // 0x180f59dba: mov rsi, rdi
    rsi = v17171;

    // 0x180f59dbd: shr rsi, 0x28
    rsi = t236;

    // 0x180f59dc1: and eax, esi
    rax = t237;

    // 0x180f59dc3: mov r10, rbx
    r10 = v17167;

    // 0x180f59dd0: and r10, r13
    r10 = t238;

    // 0x180f59dd3: and r8, r13
    r8 = t239;

    // 0x180f59dd6: mov r11, rdi
    r11 = v17171;

    // 0x180f59dd9: shr r11, 0x29
    r11 = t240;

    // 0x180f59ddd: mov rsi, rbx
    rsi = v17167;

    // 0x180f59de0: mov r12, rbx
    r12 = v17167;

    // 0x180f59de3: shr rsi, 0x29
    rsi = t241;

    // 0x180f59dea: adc esi, r11d
    rsi = t242;

    // 0x180f59ded: and rcx, r13
    rcx = t243;

    // 0x180f59df3: sbb esi, eax
    rsi = t244;

    // 0x180f59df5: shl rsi, 0x29
    rsi = t245;

    // 0x180f59df9: or rsi, rcx
    rsi = t246;

    // 0x180f59e06: mov r11, qword ptr [rbp - 0x178]
    r11 = v10962;

    // 0x180f59e0d: imul rax, r11
    rax = t247;

    // 0x180f59e11: sub rax, rsi
    rax = t248;

    // 0x180f59e14: mov r9, qword ptr [rbp - 0x18]
    r9 = v13238;

    // 0x180f59e20: mov rbx, qword ptr [rbp - 0x10]
    rbx = v16441;

    // 0x180f59e24: and ecx, ebx
    rcx = t249;

    // 0x180f59e26: mov r15, qword ptr [rbp - 0x70]
    r15 = v11919;

    // 0x180f59e2a: or rcx, r15
    rcx = t250;

    // 0x180f59e2d: imul rcx, rax
    rcx = t251;

    // 0x180f59e31: add rcx, rsi
    rcx = t252;

    // 0x180f59e34: mov rax, r12
    rax = v17255;

    // 0x180f59e37: xor rax, rdi
    rax = t253;

    // 0x180f59e3a: sub rax, rcx
    rax = t254;

    // 0x180f59e3d: imul rax, qword ptr [rbp - 0x50]
    rax = t255;

    // 0x180f59e42: sub r11, rcx
    r11 = t256;

    // 0x180f59e45: add rcx, rax
    rcx = t257;

    // 0x180f59e48: sub r11, rax
    r11 = t258;

    // 0x180f59e4b: imul r11, r14
    r11 = t259;

    // 0x180f59e4f: add r11, rcx
    r11 = t260;

    // 0x180f59e52: mov rax, qword ptr [rbp - 0x150]
    rax = v12815;

    // 0x180f59e59: mov rcx, qword ptr [rbp - 0x148]
    rcx = v12765;

    // 0x180f59e60: add rax, rcx
    rax = v17433;

    // 0x180f59e6e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12870;

    // 0x180f59e79: or rsi, rax
    rsi = v17451;

    // 0x180f59e7c: mov r12, qword ptr [rbp - 0x158]
    r12 = v12898;

    // 0x180f59e87: add r12, qword ptr [rbp - 0x160]
    r12 = v12852;

    // 0x180f59e8e: mov rax, qword ptr [rbp - 0xa8]
    rax = v14720;

    // 0x180f59e95: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14779;

    // 0x180f59ea1: mov r14, rsi
    r14 = v17483;

    // 0x180f59ea7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v10990;

    // 0x180f59eae: sub rdi, rsi
    rdi = t261;

    // 0x180f59eb5: mov rax, rdi
    rax = v17533;

    // 0x180f59eb8: imul rax, rbx
    rax = t262;

    // 0x180f59ebc: mov r13, rbx
    r13 = v17343;

    // 0x180f59ebf: mov rcx, r14
    rcx = v17523;

    // 0x180f59ec2: sub rcx, rax
    rcx = t263;

    // 0x180f59ec5: sub rdi, rax
    rdi = t264;

    // 0x180f59ec8: lea r8, [rax + rsi]
    r8 = t265;

    // 0x180f59ecc: add r12, rcx
    r12 = t266;

    // 0x180f59ecf: imul r12, r9
    r12 = v17580;

    // 0x180f59ed3: add r8, r12
    r8 = t267;

    // 0x180f59ed6: sub rdi, r12
    rdi = t268;

    // 0x180f59ed9: mov rbx, rdi
    rbx = v17600;

    // 0x180f59edc: imul rbx, r15
    rbx = v17608;

    // 0x180f59eec: mov r15, qword ptr [rbp - 0xa0]
    r15 = v14890;

    // 0x180f59efe: or r10, r15
    r10 = v17616;

    // 0x180f59f07: mov rax, qword ptr [rbp - 0x128]
    rax = v10455;

    // 0x180f59f0e: mov r15, qword ptr [rbp - 0x68]
    r15 = v16302;

    // 0x180f59f23: mov r15, rax
    r15 = v17670;

    // 0x180f59f3a: or r10, rax
    r10 = v17721;

    // 0x180f59f44: sub rcx, r12
    rcx = t269;

    // 0x180f59f47: mov rax, qword ptr [rbp - 0xb8]
    rax = v14926;

    // 0x180f59f52: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v14823;

    // 0x180f59f59: or rdx, rax
    rdx = v17772;

    // 0x180f59f75: add rax, r11
    rax = v17783;

    // 0x180f59f78: add rax, rcx
    rax = t270;

    // 0x180f59f7b: lea rsi, [rcx + r10]
    rsi = t271;

    // 0x180f59f7f: sub rsi, rbx
    rsi = t272;

    // 0x180f59f82: imul rsi, qword ptr [rbp - 8]
    rsi = t273;

    // 0x180f59f87: sub rax, rbx
    rax = t274;

    // 0x180f59f8a: lea r11, [rbx + rsi]
    r11 = t275;

    // 0x180f59f8e: sub rax, rsi
    rax = t276;

    // 0x180f59f91: add r8, r11
    r8 = t277;

    // 0x180f59f94: sub rdi, r11
    rdi = t278;

    // 0x180f59f97: imul rax, qword ptr [rbp - 0x20]
    rax = t279;

    // 0x180f59f9c: add r8, rax
    r8 = t280;

    // 0x180f59f9f: sub rdi, rax
    rdi = t281;

    // 0x180f59fa2: imul rdi, qword ptr [rbp - 0x48]
    rdi = t282;

    // 0x180f59fa7: add rdi, r8
    rdi = t283;

    // 0x180f59fb1: mov rax, qword ptr [rbp - 0xe8]
    rax = v10731;

    // 0x180f59fb8: mov ecx, eax
    rcx = t284;

    // 0x180f59fba: xor cl, 0x6c
    rcx = t285;

    // 0x180f59fbd: add cl, 0xf0
    rcx = t286;

    // 0x180f59fc0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15543;

    // 0x180f59fc4: mov rdx, rsi
    rdx = v17926;

    // 0x180f59fca: mov r11, qword ptr [rbp - 0x28]
    r11 = v11016;

    // 0x180f59fce: sub r11, rdx
    r11 = v17937;

    // 0x180f59fd1: mov rax, r11
    rax = v17939;

    // 0x180f59fd4: mov rdi, r11
    rdi = v17939;

    // 0x180f59fd7: imul rax, r13
    rax = t287;

    // 0x180f59fdb: mov r11, qword ptr [rbp - 0x88]
    r11 = v12249;

    // 0x180f59fe5: add rdx, rax
    rdx = v17951;

    // 0x180f59fec: sub r11, rdx
    r11 = t288;

    // 0x180f59fef: imul r11, r9
    r11 = v17983;

    // 0x180f59ff3: add rax, r11
    rax = t289;

    // 0x180f59ff6: sub rdi, rax
    rdi = t290;

    // 0x180f59ffd: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v11068;

    // 0x180f5a004: mov rcx, qword ptr [rbp - 0x78]
    rcx = v17483;

    // 0x180f5a008: sub rdi, rcx
    rdi = t291;

    // 0x180f5a00b: mov rax, rdi
    rax = v18026;

    // 0x180f5a00e: imul rax, r13
    rax = t292;

    // 0x180f5a012: add rcx, rax
    rcx = t293;

    // 0x180f5a019: sub r14, rax
    r14 = t294;

    // 0x180f5a020: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11983;

    // 0x180f5a027: add rcx, r14
    rcx = v18059;

    // 0x180f5a031: mov rdx, r9
    rdx = v17335;

    // 0x180f5a034: imul rdx, rcx
    rdx = v18080;

    // 0x180f5a03c: add rax, rdx
    rax = t295;

    // 0x180f5a03f: sub rdi, rax
    rdi = t296;

    // 0x180f5a042: mov r15, rdi
    r15 = v18124;

    // 0x180f5a056: sub r9, qword ptr [rbp - 0xe0]
    r9 = t297;

    // 0x180f5a05d: mov r12, qword ptr [rbp - 0x70]
    r12 = v11919;

    // 0x180f5a061: imul r15, r12
    r15 = v18132;

    // 0x180f5a065: imul r9, r12
    r9 = v18147;

    // 0x180f5a073: imul r14, qword ptr [rbp - 0x58]
    r14 = t298;

    // 0x180f5a082: add rbx, r14
    rbx = t299;

    // 0x180f5a085: imul rbx, r12
    rbx = v18173;

    // 0x180f5a089: mov rdx, qword ptr [rbp - 0x28]
    rdx = v18003;

    // 0x180f5a08d: imul r12, rdx
    r12 = v18185;

    // 0x180f5a091: mov r10, qword ptr [rbp - 0xe8]
    r10 = v10731;

    // 0x180f5a098: xor r10b, 0x89
    r10 = t300;

    // 0x180f5a09c: add r10b, 0x15
    r10 = t301;

    // 0x180f5a0a0: mov ecx, r10d
    rcx = t302;

    // 0x180f5a0a3: mov r13, rsi
    r13 = v17926;

    // 0x180f5a0a9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v17964;

    // 0x180f5a0ad: sub r13, rdi
    r13 = t303;

    // 0x180f5a0b0: sub r13, r12
    r13 = t304;

    // 0x180f5a0b3: sub r13, r11
    r13 = t305;

    // 0x180f5a0b6: mov r8, qword ptr [rbp - 8]
    r8 = v15744;

    // 0x180f5a0ba: imul r13, r8
    r13 = t306;

    // 0x180f5a0c2: sub rdx, r12
    rdx = t307;

    // 0x180f5a0c5: sub rdx, r13
    rdx = t308;

    // 0x180f5a0cc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v18059;

    // 0x180f5a0d0: add rsi, qword ptr [rbp - 0xd8]
    rsi = t309;

    // 0x180f5a0d7: sub rsi, r15
    rsi = t310;

    // 0x180f5a0da: mov rax, qword ptr [rbp - 0x18]
    rax = v18101;

    // 0x180f5a0de: sub rsi, rax
    rsi = t311;

    // 0x180f5a0e1: imul rsi, r8
    rsi = t312;

    // 0x180f5a0e5: add rax, r15
    rax = t313;

    // 0x180f5a0e8: mov r8, qword ptr [rbp - 0x90]
    r8 = v18080;

    // 0x180f5a0ef: sub r8, rax
    r8 = t314;

    // 0x180f5a0f2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12249;

    // 0x180f5a0fc: sub rdx, rdi
    rdx = t303;

    // 0x180f5a0ff: sub rdx, r12
    rdx = t315;

    // 0x180f5a102: sub rdx, r11
    rdx = t316;

    // 0x180f5a105: sub rdx, r13
    rdx = t317;

    // 0x180f5a108: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15759;

    // 0x180f5a10c: imul rdx, rcx
    rdx = t318;

    // 0x180f5a110: mov r13, r8
    r13 = v18332;

    // 0x180f5a113: sub r13, rsi
    r13 = t319;

    // 0x180f5a116: imul r13, rcx
    r13 = t320;

    // 0x180f5a11a: mov r10, qword ptr [rbp - 0xf0]
    r10 = v18124;

    // 0x180f5a121: sub r10, r15
    r10 = t321;

    // 0x180f5a124: sub r10, rsi
    r10 = t322;

    // 0x180f5a127: mov rax, qword ptr [rbp - 0x28]
    rax = v18271;

    // 0x180f5a12b: sub rax, rdx
    rax = t323;

    // 0x180f5a12e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v17137;

    // 0x180f5a132: imul rax, rdi
    rax = t324;

    // 0x180f5a13a: sub r10, r13
    r10 = t325;

    // 0x180f5a13d: imul r10, rdi
    r10 = t326;

    // 0x180f5a141: mov r8, r10
    r8 = v18454;

    // 0x180f5a144: mov r10, qword ptr [rbp - 0x50]
    r10 = v15772;

    // 0x180f5a148: or rdi, r10
    rdi = t327;

    // 0x180f5a155: imul rax, rdi
    rax = t328;

    // 0x180f5a163: add rcx, rax
    rcx = t329;

    // 0x180f5a166: imul rcx, qword ptr [rbp - 0x180]
    rcx = t330;

    // 0x180f5a16e: mov rax, qword ptr [rbp - 0x128]
    rax = v10455;

    // 0x180f5a17c: add r11, qword ptr [rbp - 0x40]
    r11 = t331;

    // 0x180f5a180: add r11, r12
    r11 = t332;

    // 0x180f5a183: add r11, qword ptr [rbp - 0x38]
    r11 = t333;

    // 0x180f5a187: add r11, rdx
    r11 = t334;

    // 0x180f5a18a: add r11, qword ptr [rbp - 0x28]
    r11 = t335;

    // 0x180f5a18e: mov r12, rax
    r12 = v18489;

    // 0x180f5a1a2: imul rax, qword ptr [rbp - 0x198]
    rax = t336;

    // 0x180f5a1aa: imul rax, rdi
    rax = t337;

    // 0x180f5a1ae: add rax, qword ptr [rbp - 0x120]
    rax = t338;

    // 0x180f5a1c7: imul rax, rdi
    rax = t339;

    // 0x180f5a1d5: add rcx, rax
    rcx = t340;

    // 0x180f5a1d8: imul rcx, qword ptr [rbp - 0x188]
    rcx = t341;

    // 0x180f5a1f2: imul rax, rdi
    rax = t342;

    // 0x180f5a200: add rcx, rax
    rcx = t343;

    // 0x180f5a203: imul rcx, qword ptr [rbp - 0x190]
    rcx = t344;

    // 0x180f5a213: mov rax, qword ptr [rbp - 0x18]
    rax = v18101;

    // 0x180f5a217: add rax, qword ptr [rbp - 0x78]
    rax = t345;

    // 0x180f5a21b: add rax, r15
    rax = t346;

    // 0x180f5a21e: add rax, rsi
    rax = t347;

    // 0x180f5a221: add rax, r13
    rax = t348;

    // 0x180f5a224: add rax, r8
    rax = t349;

    // 0x180f5a22f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v15420;

    // 0x180f5a236: sub rcx, r9
    rcx = t350;

    // 0x180f5a243: add rax, rcx
    rax = t351;

    // 0x180f5a246: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16008;

    // 0x180f5a24a: imul rax, rsi
    rax = t352;

    // 0x180f5a24e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v16193;

    // 0x180f5a255: sub rcx, r9
    rcx = t353;

    // 0x180f5a258: sub rcx, rax
    rcx = t354;

    // 0x180f5a25b: mov rdx, rcx
    rdx = v18735;

    // 0x180f5a268: add rcx, rdx
    rcx = t355;

    // 0x180f5a26b: add r9, qword ptr [rbp - 0x130]
    r9 = t356;

    // 0x180f5a272: add r9, rax
    r9 = t357;

    // 0x180f5a27f: add rax, r9
    rax = t358;

    // 0x180f5a282: mov rdi, qword ptr [rbp - 0x80]
    rdi = v16115;

    // 0x180f5a28a: add rax, rcx
    rax = v18773;

    // 0x180f5a29f: imul rax, qword ptr [rbp - 0x58]
    rax = t359;

    // 0x180f5a2a4: add rax, qword ptr [rbp - 0x1a0]
    rax = t360;

    // 0x180f5a2ab: sub r14, rbx
    r14 = t361;

    // 0x180f5a2b8: add rcx, r14
    rcx = t362;

    // 0x180f5a2bb: imul rcx, r10
    rcx = t363;

    // 0x180f5a2bf: sub r14, rcx
    r14 = t364;

    // 0x180f5a2cc: add rdx, r14
    rdx = t365;

    // 0x180f5a2cf: imul rdx, rsi
    rdx = t366;

    // 0x180f5a2d3: sub r14, rdx
    r14 = t367;

    // 0x180f5a2e0: add rsi, r14
    rsi = t368;

    // 0x180f5a2e7: add rbx, rax
    rbx = t369;

    // 0x180f5a2ea: add rbx, rcx
    rbx = t370;

    // 0x180f5a2ed: add rbx, rdx
    rbx = t371;

    // 0x180f5a2f0: add rbx, rsi
    rbx = v18902;

    // 0x180f5a2f3: add rbx, qword ptr [rbp - 0x68]
    rbx = t372;

    // 0x180f5a301: add rax, rbx
    rax = t373;

    // 0x180f5a30b: pop rbp
    rbp = v10676;

    // 0x1811f668f: mov rbp, rsp
    rbp = v18949;

    // 0x1811f6692: sub rsp, 0x1a8
    rsp = 0x7fff001fec88;

    // 0x1811f6699: mov rax, qword ptr [r12]
    rax = v17672;

    // 0x1811f66a4: mov rax, qword ptr [r12 + 0x38]
    rax = v17159;

    // 0x1811f66b0: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1811f66bc: mov rax, qword ptr [r12 + 0x78]
    rax = v17423;

    // 0x1811f66c8: mov rax, qword ptr [r12 + 0x80]
    rax = v17887;

    // 0x1811f66d7: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1811f66e6: mov r10, qword ptr [r12 + 0x198]
    r10 = v18787;

    // 0x1811f66fd: seta dl
    rdx = t374;

    // 0x1811f6700: mov rdi, rdx
    rdi = v19068;

    // 0x1811f6707: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1811f6719: xor rax, r10
    rax = t375;

    // 0x1811f6723: mov rdx, r8
    rdx = v19083;

    // 0x1811f672d: add rdx, rax
    rdx = t376;

    // 0x1811f673a: add rax, rdx
    rax = t377;

    // 0x1811f673d: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v18534;

    // 0x1811f674c: imul rax, rdi
    rax = t378;

    // 0x1811f6750: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v18565;

    // 0x1811f675f: mov rdx, qword ptr [r12 + 0x138]
    rdx = v18631;

    // 0x1811f676e: mov rdx, qword ptr [r12 + 0x170]
    rdx = v18680;

    // 0x1811f677d: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x1811f678c: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x1811f67a2: xor r11, r10
    r11 = t379;

    // 0x1811f67b7: sub rdi, r11
    rdi = t380;

    // 0x1811f67c4: mov r9, r14
    r9 = v19206;

    // 0x1811f67c7: xor r9, r8
    r9 = v19257;

    // 0x1811f67ce: mov rcx, r9
    rcx = v19268;

    // 0x1811f67d5: mov rsi, r9
    rsi = v19268;

    // 0x1811f67e9: add rdx, rdi
    rdx = t381;

    // 0x1811f67fd: mov r8, r14
    r8 = v19206;

    // 0x1811f6800: xor r8, rdi
    r8 = v19318;

    // 0x1811f6807: mov rcx, r8
    rcx = v19329;

    // 0x1811f680e: mov rax, r8
    rax = v19329;

    // 0x1811f682c: mov r8, r14
    r8 = v19206;

    // 0x1811f682f: xor r8, rdi
    r8 = v19376;

    // 0x1811f6836: mov rcx, r8
    rcx = v19387;

    // 0x1811f683d: mov r9, r8
    r9 = v19387;

    // 0x1811f6872: xor rbx, r13
    rbx = t382;

    // 0x1811f6886: xor rsi, r10
    rsi = t383;

    // 0x1811f6889: mov rbx, r10
    rbx = v19049;

    // 0x1811f6895: or r8, rcx
    r8 = v19418;

    // 0x1811f68a6: mov r9, r14
    r9 = v19206;

    // 0x1811f68a9: xor r9, r8
    r9 = v19519;

    // 0x1811f68b0: mov rcx, r9
    rcx = v19530;

    // 0x1811f68b7: mov r10, r9
    r10 = v19530;

    // 0x1811f68e2: mov rdi, rcx
    rdi = v19591;

    // 0x1811f68e9: sub r11, rsi
    r11 = t384;

    // 0x1811f68f6: add rcx, r11
    rcx = t385;

    // 0x1811f68f9: imul rdx, rdi
    rdx = v19299;

    // 0x1811f68fd: add rcx, rdx
    rcx = t386;

    // 0x1811f6900: imul rcx, qword ptr [rbp - 0x50]
    rcx = t387;

    // 0x1811f6905: add rsi, qword ptr [rbp - 8]
    rsi = t388;

    // 0x1811f6909: add rsi, rcx
    rsi = t389;

    // 0x1811f6924: mov rsi, r10
    rsi = v19663;

    // 0x1811f6927: xor rsi, rdx
    rsi = v19665;

    // 0x1811f692e: mov rcx, rsi
    rcx = v19676;

    // 0x1811f6935: mov rax, rsi
    rax = v19676;

    // 0x1811f6950: mov rsi, r10
    rsi = v19663;

    // 0x1811f6953: xor rsi, rdx
    rsi = v19716;

    // 0x1811f695a: mov rcx, rsi
    rcx = v19727;

    // 0x1811f6961: mov rdi, rsi
    rdi = v19727;

    // 0x1811f698c: mov r8, r10
    r8 = v19663;

    // 0x1811f698f: xor r8, rdi
    r8 = v19783;

    // 0x1811f6996: mov rcx, r8
    rcx = v19794;

    // 0x1811f699d: mov rsi, r8
    rsi = v19794;

    // 0x1811f69a4: shr rsi, cl
    rsi = v19809;

    // 0x1811f69bb: mov r8, r10
    r8 = v19663;

    // 0x1811f69be: xor r8, rdi
    r8 = v19841;

    // 0x1811f69c5: mov rcx, r8
    rcx = v19852;

    // 0x1811f69cc: mov r9, r8
    r9 = v19852;

    // 0x1811f6a07: xor rdx, rbx
    rdx = t390;

    // 0x1811f6a18: sub r11, rdx
    r11 = t391;

    // 0x1811f6a21: mov rsi, r10
    rsi = v19663;

    // 0x1811f6a28: mov r8, r10
    r8 = v19663;

    // 0x1811f6a32: mov r15, r10
    r15 = v19663;

    // 0x1811f6a9c: mov rsi, r15
    rsi = v19983;

    // 0x1811f6ac1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v19230;

    // 0x1811f6ac5: add rdx, r11
    rdx = t392;

    // 0x1811f6ac8: imul rdx, rcx
    rdx = v20212;

    // 0x1811f6aed: mov rcx, r14
    rcx = v19206;

    // 0x1811f6af6: mov rdi, rcx
    rdi = v20266;

    // 0x1811f6b1c: mov rdx, r14
    rdx = v19206;

    // 0x1811f6b23: mov r8, r14
    r8 = v19206;

    // 0x1811f6b63: mov rcx, r15
    rcx = v19983;

    // 0x1811f6b74: mov rcx, r15
    rcx = v19983;

    // 0x1811f6b7d: mov r13, rcx
    r13 = v20494;

    // 0x1811f6bc9: mov rdi, r13
    rdi = v20503;

    // 0x1811f6bfd: mov rdx, rdi
    rdx = v20629;

    // 0x1811f6c36: mov rax, qword ptr [rbp - 0x80]
    rax = v19206;

    // 0x1811f6c4b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v19983;

    // 0x1811f6c70: mov rax, qword ptr [rbp - 0xe8]
    rax = v20275;

    // 0x1811f6ccc: or r9, rsi
    r9 = v21024;

    // 0x1811f6ce3: or r9, rcx
    r9 = v21040;

    // 0x1811f6cf4: mov rbx, r9
    rbx = v21056;

    // 0x1811f6cf7: xor rbx, rdx
    rbx = v21071;

    // 0x1811f6cfe: mov rcx, rbx
    rcx = v21082;

    // 0x1811f6d05: mov rsi, rbx
    rsi = v21082;

    // 0x1811f6d2a: mov rbx, r9
    rbx = v21056;

    // 0x1811f6d2d: xor rbx, rdx
    rbx = v21137;

    // 0x1811f6d34: mov rcx, rbx
    rcx = v21148;

    // 0x1811f6d3b: mov r14, rbx
    r14 = v21148;

    // 0x1811f6d66: mov r14, r9
    r14 = v21056;

    // 0x1811f6d69: xor r14, rdx
    r14 = v21204;

    // 0x1811f6d70: mov rcx, r14
    rcx = v21215;

    // 0x1811f6d77: mov r15, r14
    r15 = v21215;

    // 0x1811f6da2: xor r9, rdx
    r9 = v21271;

    // 0x1811f6da9: mov rcx, r9
    rcx = v21280;

    // 0x1811f6db0: mov r15, r9
    r15 = v21280;

    // 0x1811f6dfd: or rax, qword ptr [rbp - 0x58]
    rax = v21407;

    // 0x1811f6e01: imul rax, qword ptr [rbp - 0x28]
    rax = v20432;

    // 0x1811f6e06: mov rcx, qword ptr [rbp - 8]
    rcx = v19083;

    // 0x1811f6e0a: sub r11, rcx
    r11 = t393;

    // 0x1811f6e0d: add r11, r10
    r11 = t394;

    // 0x1811f6e10: mov rdx, qword ptr [rbp - 0x30]
    rdx = v20220;

    // 0x1811f6e14: sub r11, rdx
    r11 = t395;

    // 0x1811f6e17: add r11, rax
    r11 = t396;

    // 0x1811f6e1a: mov rax, qword ptr [rbp - 0x38]
    rax = v19926;

    // 0x1811f6e1e: add rax, rcx
    rax = t397;

    // 0x1811f6e21: add rax, rdx
    rax = t398;

    // 0x1811f6e24: imul r11, qword ptr [rbp - 0x50]
    r11 = t399;

    // 0x1811f6e29: add rax, r11
    rax = t400;

    // 0x1811f6e2c: mov rcx, rax
    rcx = v21489;

    // 0x1811f6e39: mov rax, qword ptr [rax + rcx]
    rax = v10935;

    // 0x1811f6e58: mov rsi, rax
    rsi = v21501;

    // 0x1811f6e5b: mov r8, rax
    r8 = v21501;

    // 0x1811f6e90: mov rdx, r8
    rdx = v21534;

    // 0x1811f6eb6: or r9, rax
    r9 = v21684;

    // 0x1811f6ec2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v19983;

    // 0x1811f6ecc: mov rsi, qword ptr [rbp - 0x40]
    rsi = v20629;

    // 0x1811f6ed5: mov rax, qword ptr [rbp - 0x18]
    rax = v20507;

    // 0x1811f6edc: mov rdx, rax
    rdx = v21735;

    // 0x1811f6ef7: mov rax, qword ptr [rbp - 0x48]
    rax = v20464;

    // 0x1811f6f10: mov rax, qword ptr [rbp - 0x68]
    rax = v20527;

    // 0x1811f6f24: mov rax, rsi
    rax = v21726;

    // 0x1811f6ff0: mov rax, qword ptr [rbp - 0x30]
    rax = v21843;

    // 0x1811f7010: mov rax, qword ptr [rbp - 0x28]
    rax = v21715;

    // 0x1811f7043: mov rax, qword ptr [rbp - 0x70]
    rax = v22031;

    // 0x1811f704b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v21958;

    // 0x1811f7091: mov rcx, qword ptr [rbp - 0x28]
    rcx = v21715;

    // 0x1811f70d9: mov r11, qword ptr [rbp - 0x110]
    r11 = v22118;

    // 0x1811f7131: mov rsi, qword ptr [rbp - 0x18]
    rsi = v20507;

    // 0x1811f7138: mov rdi, qword ptr [rbp - 0x48]
    rdi = v20464;

    // 0x1811f713f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v21742;

    // 0x1811f7149: mov r9, qword ptr [rbp - 0x40]
    r9 = v21726;

    // 0x1811f716e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v21843;

    // 0x1811f7178: mov r9, qword ptr [rbp - 0x68]
    r9 = v20527;

    // 0x1811f718c: mov rsi, rdx
    rsi = v22826;

    // 0x1811f71aa: mov rdi, rsi
    rdi = v22841;

    // 0x1811f7212: or r12, r8
    r12 = v23066;

    // 0x1811f7226: or rdi, r11
    rdi = v23089;

    // 0x1811f724c: mov r9, rdi
    r9 = v23096;

    // 0x1811f724f: xor r9, rsi
    r9 = v23154;

    // 0x1811f7256: mov rcx, r9
    rcx = v23165;

    // 0x1811f725d: mov r8, r9
    r8 = v23165;

    // 0x1811f727a: mov r9, rdi
    r9 = v23096;

    // 0x1811f727d: xor r9, rsi
    r9 = v23212;

    // 0x1811f7284: mov rcx, r9
    rcx = v23223;

    // 0x1811f728b: mov rax, r9
    rax = v23223;

    // 0x1811f72b6: mov r9, rdi
    r9 = v23096;

    // 0x1811f72b9: xor r9, r8
    r9 = v23279;

    // 0x1811f72c0: mov rcx, r9
    rcx = v23290;

    // 0x1811f72c7: mov r10, r9
    r10 = v23290;

    // 0x1811f72f2: xor rdi, r9
    rdi = v23346;

    // 0x1811f72f9: mov rcx, rdi
    rcx = v23355;

    // 0x1811f7300: mov r10, rdi
    r10 = v23355;

    // 0x1811f7339: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v20197;

    // 0x1811f7356: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v19049;

    // 0x1811f735d: xor rax, rcx
    rax = t401;

    // 0x1811f7360: mov rsi, qword ptr [rbp - 0x60]
    rsi = v19230;

    // 0x1811f7364: sub rsi, rax
    rsi = t402;

    // 0x1811f7371: add rcx, rsi
    rcx = t403;

    // 0x1811f7374: add rax, qword ptr [rbp - 8]
    rax = t404;

    // 0x1811f7378: imul rcx, qword ptr [rbp - 0x58]
    rcx = v23510;

    // 0x1811f737d: add rax, rcx
    rax = t405;

    // 0x1811f7380: sub rax, qword ptr [rbp - 0x38]
    rax = t406;

    // 0x1811f7384: sub rax, rdx
    rax = t407;

    // 0x1811f7391: add rcx, rax
    rcx = t408;

    // 0x1811f7394: mov rdx, rcx
    rdx = v23556;

    // 0x1811f73a1: mov r8, qword ptr [rbp - 0x78]
    r8 = v19983;

    // 0x1811f73a5: mov rsi, r8
    rsi = v23568;

    // 0x1811f73a8: xor rsi, rax
    rsi = v23566;

    // 0x1811f73af: mov rcx, rsi
    rcx = v23579;

    // 0x1811f73b6: mov rdi, rsi
    rdi = v23579;

    // 0x1811f73ca: mov r10, r8
    r10 = v23568;

    // 0x1811f73cd: xor r10, r9
    r10 = v23608;

    // 0x1811f73d4: mov rcx, r10
    rcx = v23619;

    // 0x1811f73db: mov r11, r10
    r11 = v23619;

    // 0x1811f740d: mov rsi, r8
    rsi = v23568;

    // 0x1811f7410: mov r15, r8
    r15 = v23568;

    // 0x1811f7413: xor rsi, rax
    rsi = v23686;

    // 0x1811f741a: mov rcx, rsi
    rcx = v23699;

    // 0x1811f7421: mov r10, rsi
    r10 = v23699;

    // 0x1811f7442: mov r8, qword ptr [rbp - 0x50]
    r8 = v19068;

    // 0x1811f7446: imul rdx, r8
    rdx = t409;

    // 0x1811f7458: mov r14, rbx
    r14 = v23463;

    // 0x1811f745b: mov r12, rbx
    r12 = v23463;

    // 0x1811f745e: imul r14, rax
    r14 = v23772;

    // 0x1811f7475: mov r10, r15
    r10 = v23690;

    // 0x1811f7478: xor r10, r9
    r10 = v23798;

    // 0x1811f747f: mov rcx, r10
    rcx = v23809;

    // 0x1811f7486: mov rbx, r10
    rbx = v23809;

    // 0x1811f74c2: mov r9, r15
    r9 = v23690;

    // 0x1811f74c5: xor r9, rsi
    r9 = v23888;

    // 0x1811f74cc: mov rcx, r9
    rcx = v23899;

    // 0x1811f74d3: mov rax, r9
    rax = v23899;

    // 0x1811f74e0: mov rbx, rax
    rbx = v23928;

    // 0x1811f74ed: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v19152;

    // 0x1811f74f4: mov r10, rdx
    r10 = v23939;

    // 0x1811f74f7: xor r10, r9
    r10 = t410;

    // 0x1811f74fa: imul r10, r9
    r10 = t411;

    // 0x1811f74fe: mov rcx, r10
    rcx = v23950;

    // 0x1811f7501: shr rcx, 0x3c
    rcx = t412;

    // 0x1811f7505: mov r15, r10
    r15 = v23950;

    // 0x1811f7508: shr r15, 0x20
    r15 = t413;

    // 0x1811f750c: shr r15, cl
    r15 = t414;

    // 0x1811f7513: xor rbx, rdi
    rbx = 0xa951794c16e527e2;

    // 0x1811f751d: xor r15, r10
    r15 = t415;

    // 0x1811f7520: imul r15, r9
    r15 = t416;

    // 0x1811f752e: mov r9, rdx
    r9 = v23939;

    // 0x1811f7531: xor r9, rdi
    r9 = t417;

    // 0x1811f7534: imul r9, rdi
    r9 = t418;

    // 0x1811f7538: mov rcx, r9
    rcx = v24023;

    // 0x1811f753b: shr rcx, 0x3c
    rcx = t419;

    // 0x1811f753f: mov rsi, r9
    rsi = v24023;

    // 0x1811f7542: shr rsi, 0x20
    rsi = t420;

    // 0x1811f7546: shr rsi, cl
    rsi = t421;

    // 0x1811f7549: xor rsi, r9
    rsi = t422;

    // 0x1811f754c: imul rsi, rdi
    rsi = t423;

    // 0x1811f7550: xor rsi, r15
    rsi = t424;

    // 0x1811f755d: mov r9, rdx
    r9 = v23939;

    // 0x1811f7560: xor r9, rdi
    r9 = t425;

    // 0x1811f7563: imul r9, rdi
    r9 = t426;

    // 0x1811f7567: mov rcx, r9
    rcx = v24081;

    // 0x1811f756a: shr rcx, 0x3c
    rcx = t427;

    // 0x1811f756e: mov r10, r9
    r10 = v24081;

    // 0x1811f7571: shr r10, 0x20
    r10 = t428;

    // 0x1811f7575: shr r10, cl
    r10 = t429;

    // 0x1811f7582: xor rcx, rsi
    rcx = t430;

    // 0x1811f7585: xor r10, r9
    r10 = t431;

    // 0x1811f7588: imul r10, rdi
    r10 = t432;

    // 0x1811f758c: xor r10, r15
    r10 = t433;

    // 0x1811f7599: xor rdi, r10
    rdi = t434;

    // 0x1811f75a1: movabs rsi, 0x23b51cbc40b007ce
    rsi = 0x23b51cbc40b007ce;

    // 0x1811f75af: imul r13, r12
    r13 = v24150;

    // 0x1811f75c3: imul r9, r11
    r9 = 0x0;

    // 0x1811f75c7: mov rax, qword ptr [rbp - 0xc0]
    rax = v19049;

    // 0x1811f75ce: mov r11, r8
    r11 = v23755;

    // 0x1811f75d1: and eax, r11d
    rax = t435;

    // 0x1811f75d8: sub r13, r9
    r13 = v24152;

    // 0x1811f75e5: add r12, r13
    r12 = 0x6652e47cb2bb9861;

    // 0x1811f75e8: mov r8, r12
    r8 = v24211;

    // 0x1803d8172: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1803d8177;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t436;
    *(uint8_t*)0x7fff001fee4e = t437;
    *(uint8_t*)0x7fff001fee4d = t438;
    *(uint8_t*)0x7fff001fee4c = t439;
    *(uint8_t*)0x7fff001fee4b = t440;
    *(uint8_t*)0x7fff001fee4a = t441;
    *(uint8_t*)0x7fff001fee49 = t442;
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
    *(uint8_t*)0x7fff001fee7f = t443;
    *(uint8_t*)0x7fff001fee7e = t444;
    *(uint8_t*)0x7fff001fee7d = t445;
    *(uint8_t*)0x7fff001fee7c = t446;
    *(uint8_t*)0x7fff001fee7b = t447;
    *(uint8_t*)0x7fff001fee7a = t448;
    *(uint8_t*)0x7fff001fee79 = t449;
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
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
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
    *(uint8_t*)0x7fff001feebf = t457;
    *(uint8_t*)0x7fff001feebe = t458;
    *(uint8_t*)0x7fff001feebd = t459;
    *(uint8_t*)0x7fff001feebc = t460;
    *(uint8_t*)0x7fff001feebb = t461;
    *(uint8_t*)0x7fff001feeba = t462;
    *(uint8_t*)0x7fff001feeb9 = t463;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t464;
    *(uint8_t*)0x7fff001feec6 = t465;
    *(uint8_t*)0x7fff001feec5 = t466;
    *(uint8_t*)0x7fff001feec4 = t467;
    *(uint8_t*)0x7fff001feec3 = t468;
    *(uint8_t*)0x7fff001feec2 = t469;
    *(uint8_t*)0x7fff001feec1 = t470;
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
    *(uint8_t*)0x7fff001feee7 = t471;
    *(uint8_t*)0x7fff001feee6 = t472;
    *(uint8_t*)0x7fff001feee5 = t473;
    *(uint8_t*)0x7fff001feee4 = t474;
    *(uint8_t*)0x7fff001feee3 = t475;
    *(uint8_t*)0x7fff001feee2 = t476;
    *(uint8_t*)0x7fff001feee1 = t477;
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
    *(uint8_t*)0x7fff001feeff = t478;
    *(uint8_t*)0x7fff001feefe = t479;
    *(uint8_t*)0x7fff001feefd = t480;
    *(uint8_t*)0x7fff001feefc = t481;
    *(uint8_t*)0x7fff001feefb = t482;
    *(uint8_t*)0x7fff001feefa = t483;
    *(uint8_t*)0x7fff001feef9 = t484;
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
    *(uint8_t*)0x7fff001fef0f = t485;
    *(uint8_t*)0x7fff001fef0e = t486;
    *(uint8_t*)0x7fff001fef0d = t487;
    *(uint8_t*)0x7fff001fef0c = t488;
    *(uint8_t*)0x7fff001fef0b = t489;
    *(uint8_t*)0x7fff001fef0a = t490;
    *(uint8_t*)0x7fff001fef09 = t491;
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
    *(uint8_t*)0x7fff001fef37 = t492;
    *(uint8_t*)0x7fff001fef36 = t493;
    *(uint8_t*)0x7fff001fef35 = t494;
    *(uint8_t*)0x7fff001fef34 = t495;
    *(uint8_t*)0x7fff001fef33 = t496;
    *(uint8_t*)0x7fff001fef32 = t497;
    *(uint8_t*)0x7fff001fef31 = t498;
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
    *(uint8_t*)0x7fff001fef67 = t499;
    *(uint8_t*)0x7fff001fef66 = t500;
    *(uint8_t*)0x7fff001fef65 = t501;
    *(uint8_t*)0x7fff001fef64 = t502;
    *(uint8_t*)0x7fff001fef63 = t503;
    *(uint8_t*)0x7fff001fef62 = t504;
    *(uint8_t*)0x7fff001fef61 = t505;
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
    *(uint8_t*)0x7fff001fef7f = t506;
    *(uint8_t*)0x7fff001fef7e = t507;
    *(uint8_t*)0x7fff001fef7d = t508;
    *(uint8_t*)0x7fff001fef7c = t509;
    *(uint8_t*)0x7fff001fef7b = t510;
    *(uint8_t*)0x7fff001fef7a = t511;
    *(uint8_t*)0x7fff001fef79 = t512;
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
    *(uint8_t*)0x7fff001fefbf = t513;
    *(uint8_t*)0x7fff001fefbe = t514;
    *(uint8_t*)0x7fff001fefbd = t515;
    *(uint8_t*)0x7fff001fefbc = t516;
    *(uint8_t*)0x7fff001fefbb = t517;
    *(uint8_t*)0x7fff001fefba = t518;
    *(uint8_t*)0x7fff001fefb9 = t519;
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

    // 0x1803d8181: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812db163: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812db174: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180de8f7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180de8f8c: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x180de8f98: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t520;
    *(uint8_t*)0x7fff001fedbe = t521;
    *(uint8_t*)0x7fff001fedbd = t522;
    *(uint8_t*)0x7fff001fedbc = t523;
    *(uint8_t*)0x7fff001fedbb = t524;
    *(uint8_t*)0x7fff001fedba = t525;
    *(uint8_t*)0x7fff001fedb9 = t526;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x180de8fa1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t527;
    *(uint8_t*)0x7fff001fecde = t528;
    *(uint8_t*)0x7fff001fecdd = t529;
    *(uint8_t*)0x7fff001fecdc = t530;
    *(uint8_t*)0x7fff001fecdb = t531;
    *(uint8_t*)0x7fff001fecda = t532;
    *(uint8_t*)0x7fff001fecd9 = t533;
    *(uint64_t*)0x7fff001fecd8 = v2818;

    // 0x180de8fad: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v2831;

    // 0x180de8fb9: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t534;
    *(uint8_t*)0x7fff001fecce = t535;
    *(uint8_t*)0x7fff001feccd = t536;
    *(uint8_t*)0x7fff001feccc = t537;
    *(uint8_t*)0x7fff001feccb = t538;
    *(uint8_t*)0x7fff001fecca = t539;
    *(uint8_t*)0x7fff001fecc9 = t540;
    *(uint64_t*)0x7fff001fecc8 = v2844;

    // 0x180de8fdf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf98b13e639512fc7;

    // 0x180de8ff2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf98b13e639512fc8;

    // 0x180de8ffc: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2899;

    // 0x180de9020: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2914;

    // 0x180de903c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t541;
    *(uint8_t*)0x7fff001fecc6 = t542;
    *(uint8_t*)0x7fff001fecc5 = t543;
    *(uint8_t*)0x7fff001fecc4 = t544;
    *(uint8_t*)0x7fff001fecc3 = t545;
    *(uint8_t*)0x7fff001fecc2 = t546;
    *(uint8_t*)0x7fff001fecc1 = t547;
    *(uint64_t*)0x7fff001fecc0 = v2970;

    // 0x180de905a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t548;
    *(uint8_t*)0x7fff001fecd6 = t549;
    *(uint8_t*)0x7fff001fecd5 = t550;
    *(uint8_t*)0x7fff001fecd4 = t551;
    *(uint8_t*)0x7fff001fecd3 = t552;
    *(uint8_t*)0x7fff001fecd2 = t553;
    *(uint8_t*)0x7fff001fecd1 = t554;
    *(uint64_t*)0x7fff001fecd0 = v2997;

    // 0x180de9069: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t555;
    *(uint8_t*)0x7fff001fecbe = t556;
    *(uint8_t*)0x7fff001fecbd = t557;
    *(uint8_t*)0x7fff001fecbc = t558;
    *(uint8_t*)0x7fff001fecbb = t559;
    *(uint8_t*)0x7fff001fecba = t560;
    *(uint8_t*)0x7fff001fecb9 = t561;
    *(uint64_t*)0x7fff001fecb8 = v3015;

    // 0x180de9078: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t562;
    *(uint8_t*)0x7fff001fecb6 = t563;
    *(uint8_t*)0x7fff001fecb5 = t564;
    *(uint8_t*)0x7fff001fecb4 = t565;
    *(uint8_t*)0x7fff001fecb3 = t566;
    *(uint8_t*)0x7fff001fecb2 = t567;
    *(uint8_t*)0x7fff001fecb1 = t568;
    *(uint64_t*)0x7fff001fecb0 = v3028;

    // 0x180de9087: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3041;

    // 0x180de90a9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3060;

    // 0x180de90b0: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v2857;

    // 0x180de90be: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3091;

    // 0x180de90fd: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3164;

    // 0x180de91d0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3413;

    // 0x180de91ff: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180de9208: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de9244: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3578;

    // 0x180de9248: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x180de9344: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3897;

    // 0x180de9380: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de9392: cmp edx, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180de939e: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de93b0: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de93ef: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4194;

    // 0x180de9421: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v4255;

    // 0x180de9449: cmp rcx, rax
    *(bytes<0>*)<sym> = v4289;

    // 0x180de9457: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4326;

    // 0x180de94bb: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4346;

    // 0x180de9516: cmp r10, rdi
    *(bytes<0>*)<sym> = v4598;

    // 0x180de951d: cmp rax, r10
    *(bytes<0>*)<sym> = v4607;

    // 0x180de9523: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de9536: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v4698;

    // 0x180de954b: mov qword ptr [rbp - 0x138], r13
    *(uint64_t*)0x7fff001fecf8 = v4688;

    // 0x180de9555: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v4752;

    // 0x180de9568: cmp r13, r8
    *(bytes<0>*)<sym> = v4688;

    // 0x180de9574: cmp r10, r8
    *(bytes<0>*)<sym> = v4752;

    // 0x180de957b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4823;

    // 0x180de9581: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4836;

    // 0x180de9693: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5190;

    // 0x180de96a2: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5210;

    // 0x180de96ca: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v5251;

    // 0x180de96d5: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0xe0000008;

    // 0x180de96f7: cmp edx, esi
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x180de9744: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5433;

    // 0x180de975e: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5462;

    // 0x180de9772: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5504;

    // 0x180de9797: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v5579;

    // 0x180de97a0: mov dword ptr [rbp - 0xf0], ebx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180de97ab: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5615;

    // 0x180de97b6: mov dword ptr [rbp - 0xe8], esi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180de97cb: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5424;

    // 0x180de97d7: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5693;

    // 0x180de97e4: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5713;

    // 0x180de97f1: mov dword ptr [rbp - 0xec], eax
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x180de97fd: mov dword ptr [rbp - 0xe4], eax
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x180de9824: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5413;

    // 0x180de9835: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v5832;

    // 0x180de9845: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v5859;

    // 0x180de9857: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5878;

    // 0x180de985d: mov dword ptr [rbp - 0xe0], edx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180de987f: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de98a8: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de98ae: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v6019;

    // 0x180de98e5: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de98f8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6125;

    // 0x180de98ff: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de9926: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de992b: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180de999b: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de99a6: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de99b2: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de99d8: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de99e9: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de9a31: cmp dword ptr [rbp - 0x1c], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de9a59: cmp r11d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de9a60: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v6675;

    // 0x180de9a73: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de9a7f: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v6736;

    // 0x180de9a95: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v6773;

    // 0x180de9aa9: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v6809;

    // 0x180de9ac0: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x2;

    // 0x180de9ac8: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6862;

    // 0x180de9ad1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de9d22: cmp r11, rcx
    *(bytes<0>*)<sym> = t569;

    // 0x180de9d61: and r14d, eax
    *(bytes<0>*)<sym> = t570;

    // 0x180de9d64: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t571;
    *(uint8_t*)0x7fff001fee06 = t572;
    *(uint8_t*)0x7fff001fee05 = t573;
    *(uint8_t*)0x7fff001fee04 = t574;
    *(uint8_t*)0x7fff001fee03 = t575;
    *(uint8_t*)0x7fff001fee02 = t576;
    *(uint8_t*)0x7fff001fee01 = t577;
    *(uint64_t*)0x7fff001fee00 = v7646;

    // 0x180de9d75: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t578;
    *(uint8_t*)0x7fff001fed76 = t579;
    *(uint8_t*)0x7fff001fed75 = t580;
    *(uint8_t*)0x7fff001fed74 = t581;
    *(uint8_t*)0x7fff001fed73 = t582;
    *(uint8_t*)0x7fff001fed72 = t583;
    *(uint8_t*)0x7fff001fed71 = t584;
    *(uint64_t*)0x7fff001fed70 = v7675;

    // 0x180de9dc0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7749;

    // 0x180de9dcb: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7774;

    // 0x180de9dd5: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7789;

    // 0x180de9e9f: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v8025;

    // 0x180de9eec: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf357c51053311267;

    // 0x180de9f21: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v8179;

    // 0x180de9f2f: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v8208;

    // 0x180de9f70: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t585;
    *(uint8_t*)0x7fff001fedee = t586;
    *(uint8_t*)0x7fff001feded = t587;
    *(uint8_t*)0x7fff001fedec = t588;
    *(uint8_t*)0x7fff001fedeb = t589;
    *(uint8_t*)0x7fff001fedea = t590;
    *(uint8_t*)0x7fff001fede9 = t591;
    *(uint64_t*)0x7fff001fede8 = v8306;

    // 0x180de9f8c: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180de9f9e: cmp rsi, rdx
    *(bytes<0>*)<sym> = v8346;

    // 0x180de9fd6: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de9fdd: cmp rsi, rcx
    *(bytes<0>*)<sym> = v8451;

    // 0x180dea039: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v7643;

    // 0x180dea045: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dea04e: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dea078: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dea0d5: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dea0dd: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dea10b: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dea181: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t592;
    *(uint8_t*)0x7fff001fee46 = t593;
    *(uint8_t*)0x7fff001fee45 = t594;
    *(uint8_t*)0x7fff001fee44 = t595;
    *(uint8_t*)0x7fff001fee43 = t596;
    *(uint8_t*)0x7fff001fee42 = t597;
    *(uint8_t*)0x7fff001fee41 = t598;
    *(uint64_t*)0x7fff001fee40 = v9158;

    // 0x180dea185: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t599;
    *(uint8_t*)0x7fff001fee7e = t600;
    *(uint8_t*)0x7fff001fee7d = t601;
    *(uint8_t*)0x7fff001fee7c = t602;
    *(uint8_t*)0x7fff001fee7b = t603;
    *(uint8_t*)0x7fff001fee7a = t604;
    *(uint8_t*)0x7fff001fee79 = t605;
    *(uint64_t*)0x7fff001fee78 = v9148;

    // 0x180dea1ae: and ecx, eax
    *(bytes<0>*)<sym> = t606;

    // 0x180dea1cb: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t607;
    *(uint8_t*)0x7fff001feebe = t608;
    *(uint8_t*)0x7fff001feebd = t609;
    *(uint8_t*)0x7fff001feebc = t610;
    *(uint8_t*)0x7fff001feebb = t611;
    *(uint8_t*)0x7fff001feeba = t612;
    *(uint8_t*)0x7fff001feeb9 = t613;
    *(uint64_t*)0x7fff001feeb8 = v9262;

    // 0x180dea1f2: cmp rax, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dea26a: cmp r12d, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dea286: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dea2ac: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9382;

    // 0x180dea360: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t614;
    *(uint8_t*)0x7fff001feec6 = t615;
    *(uint8_t*)0x7fff001feec5 = t616;
    *(uint8_t*)0x7fff001feec4 = t617;
    *(uint8_t*)0x7fff001feec3 = t618;
    *(uint8_t*)0x7fff001feec2 = t619;
    *(uint8_t*)0x7fff001feec1 = t620;
    *(uint64_t*)0x7fff001feec0 = v9746;

    // 0x180dea3a3: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9862;

    // 0x180dea3b4: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v9887;

    // 0x180dea3c7: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9912;

    // 0x180dea460: mov qword ptr [r8 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t621;
    *(uint8_t*)0x7fff001fef0e = t622;
    *(uint8_t*)0x7fff001fef0d = t623;
    *(uint8_t*)0x7fff001fef0c = t624;
    *(uint8_t*)0x7fff001fef0b = t625;
    *(uint8_t*)0x7fff001fef0a = t626;
    *(uint8_t*)0x7fff001fef09 = t627;
    *(uint64_t*)0x7fff001fef08 = v10154;

    // 0x180dea4b8: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t628;
    *(uint8_t*)0x7fff001fef36 = t629;
    *(uint8_t*)0x7fff001fef35 = t630;
    *(uint8_t*)0x7fff001fef34 = t631;
    *(uint8_t*)0x7fff001fef33 = t632;
    *(uint8_t*)0x7fff001fef32 = t633;
    *(uint8_t*)0x7fff001fef31 = t634;
    *(uint64_t*)0x7fff001fef30 = v10241;

    // 0x180dea522: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t635;
    *(uint8_t*)0x7fff001fefb6 = t636;
    *(uint8_t*)0x7fff001fefb5 = t637;
    *(uint8_t*)0x7fff001fefb4 = t638;
    *(uint8_t*)0x7fff001fefb3 = t639;
    *(uint8_t*)0x7fff001fefb2 = t640;
    *(uint8_t*)0x7fff001fefb1 = t641;
    *(uint64_t*)0x7fff001fefb0 = v10436;

    // 0x180dea58d: mov qword ptr [r11 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t642;
    *(uint8_t*)0x7fff001fefde = t643;
    *(uint8_t*)0x7fff001fefdd = t644;
    *(uint8_t*)0x7fff001fefdc = t645;
    *(uint8_t*)0x7fff001fefdb = t646;
    *(uint8_t*)0x7fff001fefda = t647;
    *(uint8_t*)0x7fff001fefd9 = t648;
    *(uint64_t*)0x7fff001fefd8 = v10545;

    // 0x180f58b21: push rbp
    *(uint8_t*)0x7fff001fee37 = t649;
    *(uint8_t*)0x7fff001fee36 = t650;
    *(uint8_t*)0x7fff001fee35 = t651;
    *(uint8_t*)0x7fff001fee34 = t652;
    *(uint8_t*)0x7fff001fee33 = t653;
    *(uint8_t*)0x7fff001fee32 = t654;
    *(uint8_t*)0x7fff001fee31 = t655;
    *(uint64_t*)0x7fff001fee30 = v10676;

    // 0x180f58b31: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t656;
    *(uint8_t*)0x7fff001fedee = t657;
    *(uint8_t*)0x7fff001feded = t658;
    *(uint8_t*)0x7fff001fedec = t659;
    *(uint8_t*)0x7fff001fedeb = t660;
    *(uint8_t*)0x7fff001fedea = t661;
    *(uint8_t*)0x7fff001fede9 = t662;
    *(uint64_t*)0x7fff001fede8 = v10703;

    // 0x180f58b45: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t663;
    *(uint8_t*)0x7fff001fec9e = t664;
    *(uint8_t*)0x7fff001fec9d = t665;
    *(uint8_t*)0x7fff001fec9c = t666;
    *(uint8_t*)0x7fff001fec9b = t667;
    *(uint8_t*)0x7fff001fec9a = t668;
    *(uint8_t*)0x7fff001fec99 = t669;
    *(uint64_t*)0x7fff001fec98 = v10718;

    // 0x180f58b6d: cmp r9, rcx
    *(bytes<0>*)<sym> = t670;

    // 0x180f58b73: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10759;

    // 0x180f58b9b: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v10716;

    // 0x180f58bc0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t671;
    *(uint8_t*)0x7fff001fed16 = t672;
    *(uint8_t*)0x7fff001fed15 = t673;
    *(uint8_t*)0x7fff001fed14 = t674;
    *(uint8_t*)0x7fff001fed13 = t675;
    *(uint8_t*)0x7fff001fed12 = t676;
    *(uint8_t*)0x7fff001fed11 = t677;
    *(uint64_t*)0x7fff001fed10 = v10832;

    // 0x180f58c10: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v10935;

    // 0x180f58c22: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t678;
    *(uint8_t*)0x7fff001fecbe = t679;
    *(uint8_t*)0x7fff001fecbd = t680;
    *(uint8_t*)0x7fff001fecbc = t681;
    *(uint8_t*)0x7fff001fecbb = t682;
    *(uint8_t*)0x7fff001fecba = t683;
    *(uint8_t*)0x7fff001fecb9 = t684;
    *(uint64_t*)0x7fff001fecb8 = v10962;

    // 0x180f58c2d: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t685;
    *(uint8_t*)0x7fff001fedb6 = t686;
    *(uint8_t*)0x7fff001fedb5 = t687;
    *(uint8_t*)0x7fff001fedb4 = t688;
    *(uint8_t*)0x7fff001fedb3 = t689;
    *(uint8_t*)0x7fff001fedb2 = t690;
    *(uint8_t*)0x7fff001fedb1 = t691;
    *(uint64_t*)0x7fff001fedb0 = v10975;

    // 0x180f58c39: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t692;
    *(uint8_t*)0x7fff001fed5e = t693;
    *(uint8_t*)0x7fff001fed5d = t694;
    *(uint8_t*)0x7fff001fed5c = t695;
    *(uint8_t*)0x7fff001fed5b = t696;
    *(uint8_t*)0x7fff001fed5a = t697;
    *(uint8_t*)0x7fff001fed59 = t698;
    *(uint64_t*)0x7fff001fed58 = v10990;

    // 0x180f58c48: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t699;
    *(uint8_t*)0x7fff001fecb6 = t700;
    *(uint8_t*)0x7fff001fecb5 = t701;
    *(uint8_t*)0x7fff001fecb4 = t702;
    *(uint8_t*)0x7fff001fecb3 = t703;
    *(uint8_t*)0x7fff001fecb2 = t704;
    *(uint8_t*)0x7fff001fecb1 = t705;
    *(uint64_t*)0x7fff001fecb0 = v11003;

    // 0x180f58c57: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t706;
    *(uint8_t*)0x7fff001fee0e = t707;
    *(uint8_t*)0x7fff001fee0d = t708;
    *(uint8_t*)0x7fff001fee0c = t709;
    *(uint8_t*)0x7fff001fee0b = t710;
    *(uint8_t*)0x7fff001fee0a = t711;
    *(uint8_t*)0x7fff001fee09 = t712;
    *(uint64_t*)0x7fff001fee08 = v11016;

    // 0x180f58c63: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v11029;

    // 0x180f58c72: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t713;
    *(uint8_t*)0x7fff001fecc6 = t714;
    *(uint8_t*)0x7fff001fecc5 = t715;
    *(uint8_t*)0x7fff001fecc4 = t716;
    *(uint8_t*)0x7fff001fecc3 = t717;
    *(uint8_t*)0x7fff001fecc2 = t718;
    *(uint8_t*)0x7fff001fecc1 = t719;
    *(uint64_t*)0x7fff001fecc0 = v11042;

    // 0x180f58c81: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t720;
    *(uint8_t*)0x7fff001feca6 = t721;
    *(uint8_t*)0x7fff001feca5 = t722;
    *(uint8_t*)0x7fff001feca4 = t723;
    *(uint8_t*)0x7fff001feca3 = t724;
    *(uint8_t*)0x7fff001feca2 = t725;
    *(uint8_t*)0x7fff001feca1 = t726;
    *(uint64_t*)0x7fff001feca0 = v11055;

    // 0x180f58c90: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t727;
    *(uint8_t*)0x7fff001fed46 = t728;
    *(uint8_t*)0x7fff001fed45 = t729;
    *(uint8_t*)0x7fff001fed44 = t730;
    *(uint8_t*)0x7fff001fed43 = t731;
    *(uint8_t*)0x7fff001fed42 = t732;
    *(uint8_t*)0x7fff001fed41 = t733;
    *(uint64_t*)0x7fff001fed40 = v11068;

    // 0x180f58c9f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t734;
    *(uint8_t*)0x7fff001fecce = t735;
    *(uint8_t*)0x7fff001feccd = t736;
    *(uint8_t*)0x7fff001feccc = t737;
    *(uint8_t*)0x7fff001feccb = t738;
    *(uint8_t*)0x7fff001fecca = t739;
    *(uint8_t*)0x7fff001fecc9 = t740;
    *(uint64_t*)0x7fff001fecc8 = v11081;

    // 0x180f58cc8: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t741;
    *(uint8_t*)0x7fff001fed4e = t742;
    *(uint8_t*)0x7fff001fed4d = t743;
    *(uint8_t*)0x7fff001fed4c = t744;
    *(uint8_t*)0x7fff001fed4b = t745;
    *(uint8_t*)0x7fff001fed4a = t746;
    *(uint8_t*)0x7fff001fed49 = t747;
    *(uint64_t*)0x7fff001fed48 = v10731;

    // 0x180f58cd6: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v11122;

    // 0x180f58cf3: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t748;
    *(uint8_t*)0x7fff001fed56 = t749;
    *(uint8_t*)0x7fff001fed55 = t750;
    *(uint8_t*)0x7fff001fed54 = t751;
    *(uint8_t*)0x7fff001fed53 = t752;
    *(uint8_t*)0x7fff001fed52 = t753;
    *(uint8_t*)0x7fff001fed51 = t754;
    *(uint64_t*)0x7fff001fed50 = v11163;

    // 0x180f58cfd: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t755;
    *(uint8_t*)0x7fff001fed06 = t756;
    *(uint8_t*)0x7fff001fed05 = t757;
    *(uint8_t*)0x7fff001fed04 = t758;
    *(uint8_t*)0x7fff001fed03 = t759;
    *(uint8_t*)0x7fff001fed02 = t760;
    *(uint8_t*)0x7fff001fed01 = t761;
    *(uint64_t*)0x7fff001fed00 = v11181;

    // 0x180f58d2a: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180f58d31: cmp r8, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f58d7c: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v10455;

    // 0x180f58f50: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v11919;

    // 0x180f58f88: cmp r15d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f58f92: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f58fa9: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f58fb7: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f58ff1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v12168;

    // 0x180f5902c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12249;

    // 0x180f5905a: cmp rcx, rax
    *(bytes<0>*)<sym> = v12283;

    // 0x180f59067: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v12322;

    // 0x180f5909b: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v11983;

    // 0x180f590c2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12436;

    // 0x180f5910d: cmp rbx, r14
    *(bytes<0>*)<sym> = v12426;

    // 0x180f59155: cmp rdi, r14
    *(bytes<0>*)<sym> = v12652;

    // 0x180f5917e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5919b: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v12765;

    // 0x180f591aa: cmp r8, rsi
    *(bytes<0>*)<sym> = v12765;

    // 0x180f591b6: mov qword ptr [rbp - 0x150], rbx
    *(uint64_t*)0x7fff001fece0 = v12815;

    // 0x180f591cf: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v12852;

    // 0x180f591d8: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v12870;

    // 0x180f591dc: cmp rcx, rax
    *(bytes<0>*)<sym> = v12852;

    // 0x180f591e4: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v12898;

    // 0x180f592ef: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13238;

    // 0x180f592ff: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v13258;

    // 0x180f5932c: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v13301;

    // 0x180f59337: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0xe0000008;

    // 0x180f59359: cmp edx, esi
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x180f59391: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v13461;

    // 0x180f593a5: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v13494;

    // 0x180f593c4: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v13546;

    // 0x180f593d8: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v13575;

    // 0x180f593ed: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v13631;

    // 0x180f59400: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13661;

    // 0x180f5940d: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v13652;

    // 0x180f5941b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13706;

    // 0x180f59422: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13724;

    // 0x180f5942c: mov dword ptr [rbp - 0x110], r8d
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180f59444: mov dword ptr [rbp - 0x108], r9d
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180f59451: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v13800;

    // 0x180f5945e: mov dword ptr [rbp - 0x114], eax
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x180f5946a: mov dword ptr [rbp - 0x10c], eax
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180f5947f: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v13767;

    // 0x180f594a9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f594ae: mov dword ptr [rbp - 0x104], eax
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180f594c0: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v13957;

    // 0x180f594cf: mov dword ptr [rbp - 0xfc], eax
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180f594db: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x180f594ec: mov dword ptr [rbp - 0xf4], r11d
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x180f594f5: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f594fb: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180f5951f: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180f59540: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59552: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v14184;

    // 0x180f59558: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5957c: cmp dword ptr [rbp - 0x50], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f595e6: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f595f0: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f595fa: cmp esi, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59626: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59637: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59681: cmp dword ptr [rbp - 0x30], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f596a9: cmp ebx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f596af: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v14720;

    // 0x180f596c3: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f596cd: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v14779;

    // 0x180f596d7: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180f596e3: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v14823;

    // 0x180f596f2: mov dword ptr [rbp - 0x2c], eax
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x180f596f7: cmp ecx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59708: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v14890;

    // 0x180f59719: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180f59723: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v14926;

    // 0x180f5972a: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59738: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v14955;

    // 0x180f598bf: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t762;
    *(uint8_t*)0x7fff001fed66 = t763;
    *(uint8_t*)0x7fff001fed65 = t764;
    *(uint8_t*)0x7fff001fed64 = t765;
    *(uint8_t*)0x7fff001fed63 = t766;
    *(uint8_t*)0x7fff001fed62 = t767;
    *(uint8_t*)0x7fff001fed61 = t768;
    *(uint64_t*)0x7fff001fed60 = v15420;

    // 0x180f598ec: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15476;

    // 0x180f5998c: movzx eax, cl
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x180f5998f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t771;
    *(uint8_t*)0x7fff001fedde = t772;
    *(uint8_t*)0x7fff001feddd = t773;
    *(uint8_t*)0x7fff001feddc = t774;
    *(uint8_t*)0x7fff001feddb = t775;
    *(uint8_t*)0x7fff001fedda = t776;
    *(uint8_t*)0x7fff001fedd9 = t777;
    *(uint64_t*)0x7fff001fedd8 = v15666;

    // 0x180f599bf: mov ecx, r9d
    *(bytes<0>*)<sym> = t778;

    // 0x180f599cb: movzx r10d, cl
    *(bytes<0>*)<sym> = t779;
    *(bytes<0>*)<sym> = t780;

    // 0x180f599cf: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t781;
    *(uint8_t*)0x7fff001fee2e = t782;
    *(uint8_t*)0x7fff001fee2d = t783;
    *(uint8_t*)0x7fff001fee2c = t784;
    *(uint8_t*)0x7fff001fee2b = t785;
    *(uint8_t*)0x7fff001fee2a = t786;
    *(uint8_t*)0x7fff001fee29 = t787;
    *(uint64_t*)0x7fff001fee28 = v15744;

    // 0x180f599d3: movzx eax, r13b
    *(bytes<0>*)<sym> = t788;
    *(bytes<0>*)<sym> = t789;

    // 0x180f599d7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t790;
    *(uint8_t*)0x7fff001fee16 = t791;
    *(uint8_t*)0x7fff001fee15 = t792;
    *(uint8_t*)0x7fff001fee14 = t793;
    *(uint8_t*)0x7fff001fee13 = t794;
    *(uint8_t*)0x7fff001fee12 = t795;
    *(uint8_t*)0x7fff001fee11 = t796;
    *(uint64_t*)0x7fff001fee10 = v15759;

    // 0x180f599de: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t797;
    *(uint8_t*)0x7fff001fede6 = t798;
    *(uint8_t*)0x7fff001fede5 = t799;
    *(uint8_t*)0x7fff001fede4 = t800;
    *(uint8_t*)0x7fff001fede3 = t801;
    *(uint8_t*)0x7fff001fede2 = t802;
    *(uint8_t*)0x7fff001fede1 = t803;
    *(uint64_t*)0x7fff001fede0 = v15772;

    // 0x180f59aa1: movzx ecx, cl
    *(bytes<0>*)<sym> = t788;
    *(bytes<0>*)<sym> = t804;

    // 0x180f59aa4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t805;
    *(uint8_t*)0x7fff001fedd6 = t806;
    *(uint8_t*)0x7fff001fedd5 = t807;
    *(uint8_t*)0x7fff001fedd4 = t808;
    *(uint8_t*)0x7fff001fedd3 = t809;
    *(uint8_t*)0x7fff001fedd2 = t810;
    *(uint8_t*)0x7fff001fedd1 = t811;
    *(uint64_t*)0x7fff001fedd0 = v16008;

    // 0x180f59aee: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9505f0447e9797f0;

    // 0x180f59b01: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v16115;

    // 0x180f59b3b: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t812;
    *(uint8_t*)0x7fff001fed9e = t813;
    *(uint8_t*)0x7fff001fed9d = t814;
    *(uint8_t*)0x7fff001fed9c = t815;
    *(uint8_t*)0x7fff001fed9b = t816;
    *(uint8_t*)0x7fff001fed9a = t817;
    *(uint8_t*)0x7fff001fed99 = t818;
    *(uint64_t*)0x7fff001fed98 = v16193;

    // 0x180f59b82: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t819;
    *(uint8_t*)0x7fff001fedce = t820;
    *(uint8_t*)0x7fff001fedcd = t821;
    *(uint8_t*)0x7fff001fedcc = t822;
    *(uint8_t*)0x7fff001fedcb = t823;
    *(uint8_t*)0x7fff001fedca = t824;
    *(uint8_t*)0x7fff001fedc9 = t825;
    *(uint64_t*)0x7fff001fedc8 = v16302;

    // 0x180f59ba7: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59bae: cmp rax, rcx
    *(bytes<0>*)<sym> = v16358;

    // 0x180f59bcb: test rsi, rsi
    *(bytes<0>*)<sym> = v15641;

    // 0x180f59bd5: and r8d, eax
    *(bytes<0>*)<sym> = t826;

    // 0x180f59bd8: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t827;
    *(uint8_t*)0x7fff001fee26 = t828;
    *(uint8_t*)0x7fff001fee25 = t829;
    *(uint8_t*)0x7fff001fee24 = t830;
    *(uint8_t*)0x7fff001fee23 = t831;
    *(uint8_t*)0x7fff001fee22 = t832;
    *(uint8_t*)0x7fff001fee21 = t833;
    *(uint64_t*)0x7fff001fee20 = v16441;

    // 0x180f59c10: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59c17: cmp rax, r8
    *(bytes<0>*)<sym> = v16520;

    // 0x180f59c3c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t834;
    *(uint8_t*)0x7fff001fedee = t835;
    *(uint8_t*)0x7fff001feded = t836;
    *(uint8_t*)0x7fff001fedec = t837;
    *(uint8_t*)0x7fff001fedeb = t838;
    *(uint8_t*)0x7fff001fedea = t839;
    *(uint8_t*)0x7fff001fede9 = t840;
    *(uint64_t*)0x7fff001fede8 = v16613;

    // 0x180f59c6c: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v15543;

    // 0x180f59c79: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59c82: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180f59cac: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59d03: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59d0c: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180f59d3a: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59d8b: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t841;
    *(uint8_t*)0x7fff001fedee = t842;
    *(uint8_t*)0x7fff001feded = t843;
    *(uint8_t*)0x7fff001fedec = t844;
    *(uint8_t*)0x7fff001fedeb = t809;
    *(uint8_t*)0x7fff001fedea = t810;
    *(uint8_t*)0x7fff001fede9 = t811;
    *(uint64_t*)0x7fff001fede8 = v17137;

    // 0x180f59dc1: and eax, esi
    *(bytes<0>*)<sym> = t845;

    // 0x180f59de7: cmp r8, r10
    *(bytes<0>*)<sym> = t846;

    // 0x180f59dea: adc esi, r11d
    *(bytes<0>*)<sym> = t847;

    // 0x180f59df0: cmp r8, rcx
    *(bytes<0>*)<sym> = t848;

    // 0x180f59df3: sbb esi, eax
    *(bytes<0>*)<sym> = t849;

    // 0x180f59e24: and ecx, ebx
    *(bytes<0>*)<sym> = t850;

    // 0x180f59e6a: cmp rax, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59eb1: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v17483;

    // 0x180f59ee8: cmp r10d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x29;

    // 0x180f59f01: cmp eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f59f12: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t851;
    *(uint8_t*)0x7fff001fee46 = t852;
    *(uint8_t*)0x7fff001fee45 = t853;
    *(uint8_t*)0x7fff001fee44 = t854;
    *(uint8_t*)0x7fff001fee43 = t855;
    *(uint8_t*)0x7fff001fee42 = t856;
    *(uint8_t*)0x7fff001fee41 = t857;
    *(uint64_t*)0x7fff001fee40 = v17672;

    // 0x180f59f15: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t858;
    *(uint8_t*)0x7fff001fee7e = t859;
    *(uint8_t*)0x7fff001fee7d = t860;
    *(uint8_t*)0x7fff001fee7c = t861;
    *(uint8_t*)0x7fff001fee7b = t862;
    *(uint8_t*)0x7fff001fee7a = t863;
    *(uint8_t*)0x7fff001fee79 = t864;
    *(uint64_t*)0x7fff001fee78 = v17159;

    // 0x180f59f1f: mov qword ptr [rax + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t865;
    *(uint8_t*)0x7fff001feebe = t866;
    *(uint8_t*)0x7fff001feebd = t867;
    *(uint8_t*)0x7fff001feebc = t868;
    *(uint8_t*)0x7fff001feebb = t869;
    *(uint8_t*)0x7fff001feeba = t870;
    *(uint8_t*)0x7fff001feeb9 = t871;
    *(uint64_t*)0x7fff001feeb8 = v17423;

    // 0x180f59f3d: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v17737;

    // 0x180f59faa: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t872;
    *(uint8_t*)0x7fff001feec6 = t873;
    *(uint8_t*)0x7fff001feec5 = t874;
    *(uint8_t*)0x7fff001feec4 = t875;
    *(uint8_t*)0x7fff001feec3 = t876;
    *(uint8_t*)0x7fff001feec2 = t877;
    *(uint8_t*)0x7fff001feec1 = t878;
    *(uint64_t*)0x7fff001feec0 = v17887;

    // 0x180f59fb8: mov ecx, eax
    *(bytes<0>*)<sym> = t879;

    // 0x180f59fe8: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t880;
    *(uint8_t*)0x7fff001fedf6 = t881;
    *(uint8_t*)0x7fff001fedf5 = t882;
    *(uint8_t*)0x7fff001fedf4 = t883;
    *(uint8_t*)0x7fff001fedf3 = t884;
    *(uint8_t*)0x7fff001fedf2 = t885;
    *(uint8_t*)0x7fff001fedf1 = t886;
    *(uint64_t*)0x7fff001fedf0 = v17964;

    // 0x180f59ff9: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t887;
    *(uint8_t*)0x7fff001fee0e = t888;
    *(uint8_t*)0x7fff001fee0d = t889;
    *(uint8_t*)0x7fff001fee0c = t890;
    *(uint8_t*)0x7fff001fee0b = t891;
    *(uint8_t*)0x7fff001fee0a = t892;
    *(uint8_t*)0x7fff001fee09 = t893;
    *(uint64_t*)0x7fff001fee08 = v18003;

    // 0x180f5a015: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t894;
    *(uint8_t*)0x7fff001fedbe = t895;
    *(uint8_t*)0x7fff001fedbd = t896;
    *(uint8_t*)0x7fff001fedbc = t897;
    *(uint8_t*)0x7fff001fedbb = t898;
    *(uint8_t*)0x7fff001fedba = t899;
    *(uint8_t*)0x7fff001fedb9 = t900;
    *(uint64_t*)0x7fff001fedb8 = v18040;

    // 0x180f5a01c: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t901;
    *(uint8_t*)0x7fff001fee26 = t902;
    *(uint8_t*)0x7fff001fee25 = t903;
    *(uint8_t*)0x7fff001fee24 = t904;
    *(uint8_t*)0x7fff001fee23 = t905;
    *(uint8_t*)0x7fff001fee22 = t906;
    *(uint8_t*)0x7fff001fee21 = t907;
    *(uint64_t*)0x7fff001fee20 = v18059;

    // 0x180f5a02a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t908;
    *(uint8_t*)0x7fff001feda6 = t909;
    *(uint8_t*)0x7fff001feda5 = t910;
    *(uint8_t*)0x7fff001feda4 = t911;
    *(uint8_t*)0x7fff001feda3 = t912;
    *(uint8_t*)0x7fff001feda2 = t913;
    *(uint8_t*)0x7fff001feda1 = t914;
    *(uint64_t*)0x7fff001feda0 = v18080;

    // 0x180f5a038: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t915;
    *(uint8_t*)0x7fff001fee1e = t916;
    *(uint8_t*)0x7fff001fee1d = t917;
    *(uint8_t*)0x7fff001fee1c = t918;
    *(uint8_t*)0x7fff001fee1b = t919;
    *(uint8_t*)0x7fff001fee1a = t920;
    *(uint8_t*)0x7fff001fee19 = t921;
    *(uint64_t*)0x7fff001fee18 = v18101;

    // 0x180f5a045: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t922;
    *(uint8_t*)0x7fff001fed46 = t923;
    *(uint8_t*)0x7fff001fed45 = t924;
    *(uint8_t*)0x7fff001fed44 = t925;
    *(uint8_t*)0x7fff001fed43 = t926;
    *(uint8_t*)0x7fff001fed42 = t927;
    *(uint8_t*)0x7fff001fed41 = t928;
    *(uint64_t*)0x7fff001fed40 = v18124;

    // 0x180f5a0a0: mov ecx, r10d
    *(bytes<0>*)<sym> = t929;

    // 0x180f5a0be: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t930;
    *(uint8_t*)0x7fff001fedfe = t931;
    *(uint8_t*)0x7fff001fedfd = t932;
    *(uint8_t*)0x7fff001fedfc = t933;
    *(uint8_t*)0x7fff001fedfb = t934;
    *(uint8_t*)0x7fff001fedfa = t935;
    *(uint8_t*)0x7fff001fedf9 = t936;
    *(uint64_t*)0x7fff001fedf8 = v18248;

    // 0x180f5a0c8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t937;
    *(uint8_t*)0x7fff001fee0e = t938;
    *(uint8_t*)0x7fff001fee0d = t939;
    *(uint8_t*)0x7fff001fee0c = t940;
    *(uint8_t*)0x7fff001fee0b = t941;
    *(uint8_t*)0x7fff001fee0a = t942;
    *(uint8_t*)0x7fff001fee09 = t943;
    *(uint64_t*)0x7fff001fee08 = v18271;

    // 0x180f5a136: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t944;
    *(uint8_t*)0x7fff001fee0e = t945;
    *(uint8_t*)0x7fff001fee0d = t946;
    *(uint8_t*)0x7fff001fee0c = t947;
    *(uint8_t*)0x7fff001fee0b = t948;
    *(uint8_t*)0x7fff001fee0a = t949;
    *(uint8_t*)0x7fff001fee09 = t950;
    *(uint64_t*)0x7fff001fee08 = v18431;

    // 0x180f5a175: mov qword ptr [rax + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t951;
    *(uint8_t*)0x7fff001feee6 = t952;
    *(uint8_t*)0x7fff001feee5 = t953;
    *(uint8_t*)0x7fff001feee4 = t954;
    *(uint8_t*)0x7fff001feee3 = t955;
    *(uint8_t*)0x7fff001feee2 = t956;
    *(uint8_t*)0x7fff001feee1 = t957;
    *(uint64_t*)0x7fff001feee0 = v18485;

    // 0x180f5a191: mov qword ptr [rax + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t958;
    *(uint8_t*)0x7fff001fef0e = t959;
    *(uint8_t*)0x7fff001fef0d = t960;
    *(uint8_t*)0x7fff001fef0c = t961;
    *(uint8_t*)0x7fff001fef0b = t962;
    *(uint8_t*)0x7fff001fef0a = t963;
    *(uint8_t*)0x7fff001fef09 = t964;
    *(uint64_t*)0x7fff001fef08 = v18534;

    // 0x180f5a1b5: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t965;
    *(uint8_t*)0x7fff001fef36 = t966;
    *(uint8_t*)0x7fff001fef35 = t967;
    *(uint8_t*)0x7fff001fef34 = t968;
    *(uint8_t*)0x7fff001fef33 = t969;
    *(uint8_t*)0x7fff001fef32 = t970;
    *(uint8_t*)0x7fff001fef31 = t971;
    *(uint64_t*)0x7fff001fef30 = v18565;

    // 0x180f5a1e0: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t972;
    *(uint8_t*)0x7fff001fef3e = t973;
    *(uint8_t*)0x7fff001fef3d = t974;
    *(uint8_t*)0x7fff001fef3c = t975;
    *(uint8_t*)0x7fff001fef3b = t976;
    *(uint8_t*)0x7fff001fef3a = t977;
    *(uint8_t*)0x7fff001fef39 = t978;
    *(uint64_t*)0x7fff001fef38 = v18600;

    // 0x180f5a20b: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t979;
    *(uint8_t*)0x7fff001fef7e = t980;
    *(uint8_t*)0x7fff001fef7d = t981;
    *(uint8_t*)0x7fff001fef7c = t982;
    *(uint8_t*)0x7fff001fef7b = t983;
    *(uint8_t*)0x7fff001fef7a = t984;
    *(uint8_t*)0x7fff001fef79 = t985;
    *(uint64_t*)0x7fff001fef78 = v18631;

    // 0x180f5a227: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t986;
    *(uint8_t*)0x7fff001fefb6 = t987;
    *(uint8_t*)0x7fff001fefb5 = t988;
    *(uint8_t*)0x7fff001fefb4 = t989;
    *(uint8_t*)0x7fff001fefb3 = t990;
    *(uint8_t*)0x7fff001fefb2 = t991;
    *(uint8_t*)0x7fff001fefb1 = t992;
    *(uint64_t*)0x7fff001fefb0 = v18680;

    // 0x180f5a28d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t993;
    *(uint8_t*)0x7fff001fefde = t994;
    *(uint8_t*)0x7fff001fefdd = t995;
    *(uint8_t*)0x7fff001fefdc = t996;
    *(uint8_t*)0x7fff001fefdb = t997;
    *(uint8_t*)0x7fff001fefda = t998;
    *(uint8_t*)0x7fff001fefd9 = t999;
    *(uint64_t*)0x7fff001fefd8 = v18787;

    // 0x1811f668e: push rbp
    *(uint8_t*)0x7fff001fee37 = t1000;
    *(uint8_t*)0x7fff001fee36 = t1001;
    *(uint8_t*)0x7fff001fee35 = t1002;
    *(uint8_t*)0x7fff001fee34 = t1003;
    *(uint8_t*)0x7fff001fee33 = t1004;
    *(uint8_t*)0x7fff001fee32 = t1005;
    *(uint8_t*)0x7fff001fee31 = t1006;
    *(uint64_t*)0x7fff001fee30 = v18944;

    // 0x1811f669d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1007;
    *(uint8_t*)0x7fff001fed3e = t1008;
    *(uint8_t*)0x7fff001fed3d = t1009;
    *(uint8_t*)0x7fff001fed3c = t1010;
    *(uint8_t*)0x7fff001fed3b = t1011;
    *(uint8_t*)0x7fff001fed3a = t1012;
    *(uint8_t*)0x7fff001fed39 = t1013;
    *(uint64_t*)0x7fff001fed38 = v18971;

    // 0x1811f66a9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t1014;
    *(uint8_t*)0x7fff001fece6 = t1015;
    *(uint8_t*)0x7fff001fece5 = t1016;
    *(uint8_t*)0x7fff001fece4 = t1017;
    *(uint8_t*)0x7fff001fece3 = t1018;
    *(uint8_t*)0x7fff001fece2 = t1019;
    *(uint8_t*)0x7fff001fece1 = t1020;
    *(uint64_t*)0x7fff001fece0 = v18984;

    // 0x1811f66b5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v18997;

    // 0x1811f66c1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t1021;
    *(uint8_t*)0x7fff001fecd6 = t1022;
    *(uint8_t*)0x7fff001fecd5 = t1023;
    *(uint8_t*)0x7fff001fecd4 = t1024;
    *(uint8_t*)0x7fff001fecd3 = t1025;
    *(uint8_t*)0x7fff001fecd2 = t1026;
    *(uint8_t*)0x7fff001fecd1 = t1027;
    *(uint64_t*)0x7fff001fecd0 = v19010;

    // 0x1811f66d0: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t1028;
    *(uint8_t*)0x7fff001fecce = t1029;
    *(uint8_t*)0x7fff001feccd = t1030;
    *(uint8_t*)0x7fff001feccc = t1031;
    *(uint8_t*)0x7fff001feccb = t1032;
    *(uint8_t*)0x7fff001fecca = t1033;
    *(uint8_t*)0x7fff001fecc9 = t1034;
    *(uint64_t*)0x7fff001fecc8 = v19023;

    // 0x1811f66df: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t1035;
    *(uint8_t*)0x7fff001fecbe = t1036;
    *(uint8_t*)0x7fff001fecbd = t1037;
    *(uint8_t*)0x7fff001fecbc = t1038;
    *(uint8_t*)0x7fff001fecbb = t1039;
    *(uint8_t*)0x7fff001fecba = t1040;
    *(uint8_t*)0x7fff001fecb9 = t1041;
    *(uint64_t*)0x7fff001fecb8 = v19036;

    // 0x1811f66fa: cmp r10, rax
    *(bytes<0>*)<sym> = t1042;

    // 0x1811f6703: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19068;

    // 0x1811f6726: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v19083;

    // 0x1811f6745: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t1043;
    *(uint8_t*)0x7fff001fecc6 = t1044;
    *(uint8_t*)0x7fff001fecc5 = t1045;
    *(uint8_t*)0x7fff001fecc4 = t1046;
    *(uint8_t*)0x7fff001fecc3 = t1047;
    *(uint8_t*)0x7fff001fecc2 = t1048;
    *(uint8_t*)0x7fff001fecc1 = t1049;
    *(uint64_t*)0x7fff001fecc0 = v19135;

    // 0x1811f6758: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t1050;
    *(uint8_t*)0x7fff001fed46 = t1051;
    *(uint8_t*)0x7fff001fed45 = t1052;
    *(uint8_t*)0x7fff001fed44 = t1053;
    *(uint8_t*)0x7fff001fed43 = t1054;
    *(uint8_t*)0x7fff001fed42 = t1055;
    *(uint8_t*)0x7fff001fed41 = t1056;
    *(uint64_t*)0x7fff001fed40 = v19152;

    // 0x1811f6767: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t1057;
    *(uint8_t*)0x7fff001fecae = t1058;
    *(uint8_t*)0x7fff001fecad = t1059;
    *(uint8_t*)0x7fff001fecac = t1060;
    *(uint8_t*)0x7fff001fecab = t1061;
    *(uint8_t*)0x7fff001fecaa = t1062;
    *(uint8_t*)0x7fff001feca9 = t1063;
    *(uint64_t*)0x7fff001feca8 = v19165;

    // 0x1811f6776: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t1064;
    *(uint8_t*)0x7fff001feca6 = t1065;
    *(uint8_t*)0x7fff001feca5 = t1066;
    *(uint8_t*)0x7fff001feca4 = t1067;
    *(uint8_t*)0x7fff001feca3 = t1068;
    *(uint8_t*)0x7fff001feca2 = t1069;
    *(uint8_t*)0x7fff001feca1 = t1070;
    *(uint64_t*)0x7fff001feca0 = v19178;

    // 0x1811f6785: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = t1071;
    *(uint8_t*)0x7fff001fecb6 = t1072;
    *(uint8_t*)0x7fff001fecb5 = t1073;
    *(uint8_t*)0x7fff001fecb4 = t1074;
    *(uint8_t*)0x7fff001fecb3 = t1075;
    *(uint8_t*)0x7fff001fecb2 = t1076;
    *(uint8_t*)0x7fff001fecb1 = t1077;
    *(uint64_t*)0x7fff001fecb0 = v19191;

    // 0x1811f67ac: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v19217;

    // 0x1811f67b3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xfc;
    *(uint64_t*)0x7fff001fedd0 = v19230;

    // 0x1811f685e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x14;
    *(uint8_t*)0x7fff001fed86 = 0xa5;
    *(uint8_t*)0x7fff001fed85 = 0x74;
    *(uint8_t*)0x7fff001fed84 = 0xd3;
    *(uint8_t*)0x7fff001fed83 = 0xa5;
    *(uint8_t*)0x7fff001fed82 = 0x2f;
    *(uint8_t*)0x7fff001fed81 = 0x32;
    *(uint64_t*)0x7fff001fed80 = v19365;

    // 0x1811f6875: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t1078;
    *(uint8_t*)0x7fff001fecde = t1079;
    *(uint8_t*)0x7fff001fecdd = t1080;
    *(uint8_t*)0x7fff001fecdc = t1081;
    *(uint8_t*)0x7fff001fecdb = t1082;
    *(uint8_t*)0x7fff001fecda = t1083;
    *(uint8_t*)0x7fff001fecd9 = t1084;
    *(uint64_t*)0x7fff001fecd8 = v19463;

    // 0x1811f688c: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t1085;
    *(uint8_t*)0x7fff001fed76 = t1086;
    *(uint8_t*)0x7fff001fed75 = t1087;
    *(uint8_t*)0x7fff001fed74 = t1088;
    *(uint8_t*)0x7fff001fed73 = t1089;
    *(uint8_t*)0x7fff001fed72 = t1090;
    *(uint8_t*)0x7fff001fed71 = t1091;
    *(uint64_t*)0x7fff001fed70 = v19049;

    // 0x1811f68d5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f68e5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v19591;

    // 0x1811f6a0a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1092;
    *(uint8_t*)0x7fff001fedfe = t1093;
    *(uint8_t*)0x7fff001fedfd = t1094;
    *(uint8_t*)0x7fff001fedfc = t1095;
    *(uint8_t*)0x7fff001fedfb = t1096;
    *(uint8_t*)0x7fff001fedfa = t1097;
    *(uint8_t*)0x7fff001fedf9 = t1098;
    *(uint64_t*)0x7fff001fedf8 = v19926;

    // 0x1811f6a39: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6a4a: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6a73: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6a81: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6aba: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20197;

    // 0x1811f6acc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1099;
    *(uint8_t*)0x7fff001fee06 = t1100;
    *(uint8_t*)0x7fff001fee05 = t1101;
    *(uint8_t*)0x7fff001fee04 = t1102;
    *(uint8_t*)0x7fff001fee03 = t1103;
    *(uint8_t*)0x7fff001fee02 = t1104;
    *(uint8_t*)0x7fff001fee01 = t1105;
    *(uint64_t*)0x7fff001fee00 = v20220;

    // 0x1811f6add: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1811f6afd: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0xc0000008;

    // 0x1811f6b06: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20275;

    // 0x1811f6b1f: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19206;

    // 0x1811f6b2a: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1811f6b5b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v20432;

    // 0x1811f6b5f: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19983;

    // 0x1811f6b6a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v20464;

    // 0x1811f6b87: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v20507;

    // 0x1811f6b90: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v20527;

    // 0x1811f6ba6: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v18542;

    // 0x1811f6bb0: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6bba: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6bdb: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1811f6bed: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6c00: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v20629;

    // 0x1811f6c08: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6c10: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6c25: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6c41: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6c51: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20856;

    // 0x1811f6c5f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v20877;

    // 0x1811f6c69: cmp dword ptr [rbp - 0x68], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6c87: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v20934;

    // 0x1811f6c99: cmp dword ptr [rbp - 0x18], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6ca1: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6cb2: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6d12: mov dword ptr [rbp - 0xd8], r13d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1811f6df6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21407;

    // 0x1811f6e48: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x7f;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xb6;
    *(uint8_t*)0x7fff001fed5c = 0x69;
    *(uint32_t*)0x7fff001fed5c = 0x7fffb669;

    // 0x1811f6e5e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v21501;

    // 0x1811f6e6b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v21547;

    // 0x1811f6e76: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1811f6e97: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6eb9: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v21691;

    // 0x1811f6eed: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v21742;

    // 0x1811f6f0a: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1811f6f17: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v21843;

    // 0x1811f6f34: mov dword ptr [rbp - 0xd0], r15d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1811f6f3b: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v21726;

    // 0x1811f6f3f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v21715;

    // 0x1811f6f5c: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v21958;

    // 0x1811f6f72: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1811f6f7c: mov dword ptr [rbp - 0xc4], r15d
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1811f6f8c: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22031;

    // 0x1811f6f9e: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1811f6fac: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v22079;

    // 0x1811f6fc1: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6fc8: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v22118;

    // 0x1811f6fdc: mov dword ptr [rbp - 0xcc], edx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1811f6fe4: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f6fea: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1811f7016: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1811f702c: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f703d: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f706e: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f70d6: cmp eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f70e3: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f70ed: cmp edi, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f7117: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f7128: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f7167: cmp dword ptr [rbp - 0x20], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f7186: cmp edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f719d: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f71a6: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v22878;

    // 0x1811f71ad: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22841;

    // 0x1811f71ba: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1811f71c7: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22941;

    // 0x1811f71d3: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1811f71d9: cmp esi, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f71e9: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v23008;

    // 0x1811f71fa: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1811f7201: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23044;

    // 0x1811f7205: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f722f: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23110;

    // 0x1811f7335: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23450;

    // 0x1811f7348: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xfd;
    *(uint8_t*)0x7fff001fee23 = 0x80;
    *(uint8_t*)0x7fff001fee22 = 0x20;
    *(uint8_t*)0x7fff001fee21 = 0x36;
    *(uint64_t*)0x7fff001fee20 = v23472;

    // 0x1811f744a: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t1106;
    *(uint8_t*)0x7fff001fee2e = t1107;
    *(uint8_t*)0x7fff001fee2d = t1108;
    *(uint8_t*)0x7fff001fee2c = t1109;
    *(uint8_t*)0x7fff001fee2b = t1110;
    *(uint8_t*)0x7fff001fee2a = t1111;
    *(uint8_t*)0x7fff001fee29 = t1112;
    *(uint64_t*)0x7fff001fee28 = v23757;

    // 0x1811f74a4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd7535e71657c44f9;

    // 0x1811f74b4: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23870;

    // 0x1811f7516: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0xa9;
    *(uint8_t*)0x7fff001feda6 = 0x51;
    *(uint8_t*)0x7fff001feda5 = 0x79;
    *(uint8_t*)0x7fff001feda4 = 0x4c;
    *(uint8_t*)0x7fff001feda3 = 0x16;
    *(uint8_t*)0x7fff001feda2 = 0xe5;
    *(uint8_t*)0x7fff001feda1 = 0x27;
    *(uint64_t*)0x7fff001feda0 = v23983;

    // 0x1811f75d1: and eax, r11d
    *(bytes<0>*)<sym> = t1113;

    // 0x1811f75d4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1114;
    *(uint8_t*)0x7fff001fedee = t1115;
    *(uint8_t*)0x7fff001feded = t1116;
    *(uint8_t*)0x7fff001fedec = t1117;
    *(uint8_t*)0x7fff001fedeb = t1118;
    *(uint8_t*)0x7fff001fedea = t1119;
    *(uint8_t*)0x7fff001fede9 = t1120;
    *(uint64_t*)0x7fff001fede8 = v24183;
```
