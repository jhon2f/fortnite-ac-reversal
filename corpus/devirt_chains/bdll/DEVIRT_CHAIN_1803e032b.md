# Devirtualized pseudocode — chain bdll_1803e032b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e032b` |
| seed | `0x27ac63322556a9b8` |
| insns_emulated | `4000` |
| expected_insns | `9567` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74b7033e69728617` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2455 |
| raw mem_writes | 4989 |
| stmts after lifting | 5016 |
| constant-only writes before fold | 2919 |
| constant-only writes after fold  | 2919 |
| byte-stores coalesced | 261 |
| stmts killed by DCE | 2204 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.84 |

## Final register state (meta.final_regs)

```
   rax = 0x3b728b1671f58a90
   rcx = 0xb0da1a7e74e3aa72
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0x74b7033e69728619
```

## CSE common sub-expressions

```
    t1 = (v3968 - v3706)
    t2 = (v3959 + v3970)
    t3 = (v3997 + v3978)
    t4 = (v4041 + v4051)
    t5 = (v4381 - v4383)
    t6 = (v4418 + v3970)
    t7 = (v4475 + v4427)
    t8 = (v4522 ^ v4518)
    t9 = (v4524 * v4518)
   t10 = (v4535 >> 0x3c)
   t11 = (v4544 >> 0x20)
   t12 = (v4546 >> (zext<64>(extract<7:0>(v4537)) & 0x3f))
   t13 = (v4562 ^ v4560)
   t14 = (v4564 * v4560)
   t15 = (v4575 >> 0x3c)
   t16 = (v4584 >> 0x20)
   t17 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t18 = (v4553 ^ v4531)
   t19 = (v4600 * v4518)
   t20 = (v4593 ^ v4571)
   t21 = (v4611 * v4560)
   t22 = (v4607 ^ v4618)
   t23 = (v4702 ^ v4695)
   t24 = concat(0x0, ((v4716 == 0) ? 0x1 : 0x0))
   t25 = (v4733 ^ v4731)
   t26 = (v4735 * v4731)
   t27 = (v4746 >> 0x3c)
   t28 = (v4755 >> 0x20)
   t29 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
   t30 = (v4764 ^ v4742)
   t31 = (v4792 * v4731)
   t32 = (v4799 ^ v4618)
   t33 = (v4810 ^ v4803)
   t34 = concat(0x0, ((v4824 == 0) ? 0x1 : 0x0))
   t35 = (v4841 ^ v4839)
   t36 = (v4843 * v4839)
   t37 = (v4854 >> 0x3c)
   t38 = (v4863 >> 0x20)
   t39 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t40 = (v4872 ^ v4850)
   t41 = (v4894 * v4839)
   t42 = (v4901 ^ v4618)
   t43 = (v4912 ^ v4905)
   t44 = concat(0x0, ((v4926 == 0) ? 0x1 : 0x0))
   t45 = (v4819 | v4711)
   t46 = (v4941 | v4921)
   t47 = concat(0x0, ((v4960 == 1) ? 0x1 : 0x0))
   t48 = (v4520 ^ v4964)
   t49 = (v4966 * v4964)
   t50 = (v4977 >> 0x3c)
   t51 = (v4986 >> 0x20)
   t52 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t53 = (v4995 ^ v4973)
   t54 = (v5006 * v4964)
   t55 = (v5013 ^ v4618)
   t56 = (v5043 - v5035)
   t57 = (v5053 + v5045)
   t58 = concat(0x0, (((v4824 == 0) ? 0x1 : 0x0) | v4938))
   t59 = concat(0x0, (((v4716 == 0) ? 0x1 : 0x0) | v2823))
   t60 = concat(0x0, ((((v4716 == 0) ? 0x1 : 0x0) | v2823) | (((v4824 == 0) ? 0x1 : 0x0) | v4938)))
   t61 = (v7216 - v7218)
   t62 = zext<?>(v7253)
   t63 = (v7392 - v7287)
   t64 = (v7383 - v7287)
   t65 = (v7472 - v7470)
   t66 = (v7474 + v7482)
   t67 = (v7470 + v7496)
   t68 = -(v7500)
   t69 = (v7510 + v7482)
   t70 = (v7484 - v7534)
   t71 = (v7620 - v7518)
   t72 = (v7673 + v7665)
   t73 = (v7765 + v7763)
   t74 = (v7775 - v7769)
   t75 = (v7755 + v7777)
   t76 = (v7814 - v7797)
   t77 = (v7816 + v7807)
   t78 = (v7832 * v7765)
   t79 = (v7763 - v7797)
   t80 = (v7834 + v7838)
   t81 = (v7866 + v7858)
   t82 = (v7838 + v7765)
   t83 = (v7613 - v7797)
   t84 = (v7942 + v7934)
   t85 = (v7976 + v7968)
   t86 = (v8009 | v4928)
   t87 = (v8011 | v4718)
   t88 = (v8018 | v2813)
   t89 = (v8172 * v8165)
   t90 = (v8178 + v8174)
   t91 = (v8180 * v3463)
   t92 = (v8203 - v8205)
   t93 = -(v8205)
   t94 = (v8338 - v8348)
   t95 = (v8358 + v8350)
   t96 = (v8609 * v8611)
   t97 = (v8611 + v8617)
   t98 = (v8619 + v8580)
   t99 = (v9425 + v5017)
  t100 = zext<?>(v10202)
  t101 = (v10207 ^ v10205)
  t102 = (v10211 * v10205)
  t103 = (v10222 >> 0x3c)
  t104 = (v10231 >> 0x20)
  t105 = (v10233 >> (zext<64>(extract<7:0>(v10224)) & 0x3f))
  t106 = (v10240 ^ v10218)
  t107 = (v10256 ^ v10254)
  t108 = (v10260 * v10254)
  t109 = (v10271 >> 0x3c)
  t110 = (v10280 >> 0x20)
  t111 = (v10282 >> (zext<64>(extract<7:0>(v10273)) & 0x3f))
  t112 = (v10289 ^ v10267)
  t113 = (v10296 * v10254)
  t114 = (v10062 ^ v2057)
  t115 = (v10247 * v10205)
  t116 = (v10380 ^ v10303)
  t117 = concat(0x0, ((v10423 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v10427)
  t119 = (v10450 ^ v10437)
  t120 = (v10452 * v10437)
  t121 = (v10463 >> 0x3c)
  t122 = (v10472 >> 0x20)
  t123 = (v10474 >> (zext<64>(extract<7:0>(v10465)) & 0x3f))
  t124 = (v10481 ^ v10459)
  t125 = (v10488 * v10437)
  t126 = (v10495 ^ v10303)
  t127 = concat(0x0, ((v10532 == 1) ? 0x1 : 0x0))
  t128 = (v10545 ^ v10543)
  t129 = (v10547 * v10543)
  t130 = (v10558 >> 0x3c)
  t131 = (v10567 >> 0x20)
  t132 = (v10569 >> (zext<64>(extract<7:0>(v10560)) & 0x3f))
  t133 = (v10576 ^ v10554)
  t134 = (v10583 * v10543)
  t135 = concat(0x0, (((v10532 == 1) ? 0x1 : 0x0) & ((v10423 == 1) ? 0x1 : 0x0)))
  t136 = (v10590 ^ v10303)
  t137 = concat(0x0, ((v10623 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v10627)
  t139 = zext<?>(v10740)
  t140 = zext<?>(v10743)
  t141 = (v11914 * v11876)
  t142 = (v11916 + v11920)
  t143 = (v11906 * v11876)
  t144 = (v11947 + v11920)
  t145 = (v12015 * v11876)
  t146 = (v12023 + v11920)
  t147 = (v12125 * v11876)
  t148 = (v12188 * v11876)
  t149 = (v12152 * v11876)
  t150 = (v12160 + v11920)
  t151 = (v12196 + v11920)
  t152 = (v12200 + v11920)
  t153 = (v13414 ^ v13412)
  t154 = (v13416 * v13412)
  t155 = (v13427 >> 0x3c)
  t156 = (v13436 >> 0x20)
  t157 = (v13438 >> (zext<64>(extract<7:0>(v13429)) & 0x3f))
  t158 = (v13445 ^ v13423)
  t159 = (v13452 * v13412)
  t160 = (v13459 ^ v10303)
  t161 = (v13499 - v13336)
  t162 = (v13507 - v13361)
  t163 = (v13531 + v13523)
  t164 = (v13545 ^ v13541)
  t165 = (v13547 * v13541)
  t166 = (v13558 >> 0x3c)
  t167 = (v13567 >> 0x20)
  t168 = (v13569 >> (zext<64>(extract<7:0>(v13560)) & 0x3f))
  t169 = (v13585 ^ v13583)
  t170 = (v13587 * v13583)
  t171 = (v13598 >> 0x3c)
  t172 = (v13607 >> 0x20)
  t173 = (v13609 >> (zext<64>(extract<7:0>(v13600)) & 0x3f))
  t174 = (v13576 ^ v13554)
  t175 = (v13623 * v13541)
  t176 = (v13616 ^ v13594)
  t177 = (v13634 * v13583)
  t178 = zext<?>(v13647)
  t179 = (v13533 * v13648)
  t180 = (v13630 ^ v13641)
  t181 = (v13731 ^ v13729)
  t182 = (v13733 * v13729)
  t183 = (v13744 >> 0x3c)
  t184 = (v13753 >> 0x20)
  t185 = (v13755 >> (zext<64>(extract<7:0>(v13746)) & 0x3f))
  t186 = (v13762 ^ v13740)
  t187 = (v13794 * v13729)
  t188 = (v13801 ^ v13641)
  t189 = (v13826 ^ v13828)
  t190 = (v13830 * v13828)
  t191 = (v13841 >> 0x3c)
  t192 = (v13850 >> 0x20)
  t193 = (v13852 >> (zext<64>(extract<7:0>(v13843)) & 0x3f))
  t194 = (v13859 ^ v13837)
  t195 = (v13866 * v13828)
  t196 = (v13873 ^ v13641)
  t197 = concat(extract<63:8>(v13781), ((v13892 == 1) ? 0x1 : 0x0))
  t198 = (v13543 ^ v13900)
  t199 = (v13902 * v13900)
  t200 = (v13913 >> 0x3c)
  t201 = (v13922 >> 0x20)
  t202 = (v13926 >> (zext<64>(extract<7:0>(v13915)) & 0x3f))
  t203 = concat(extract<63:8>(v13909), 0x2)
  t204 = (v13933 ^ v13924)
  t205 = (v13965 * v13900)
  t206 = (v13972 ^ v13641)
  t207 = (v13996 - v13336)
  t208 = (v14004 - v13361)
  t209 = (v14020 - v13666)
  t210 = (v14036 + v14028)
  t211 = (v14062 + v13666)
  t212 = (v14078 + v14070)
  t213 = concat(extract<63:8>(v14028), ((v13820 == 1) ? 0x1 : 0x0))
  t214 = concat(extract<63:8>(v14028), (((v13820 == 1) ? 0x1 : 0x0) & ((v13685 == 1) ? 0x1 : 0x0)))
  t215 = concat(extract<63:8>(v14028), ((((v13820 == 1) ? 0x1 : 0x0) & ((v13685 == 1) ? 0x1 : 0x0)) & ((v13892 == 1) ? 0x1 : 0x0)))
  t216 = zext<?>(v14105)
  t217 = zext<?>(v14108)
  t218 = (v14038 * v14109)
  t219 = (v14080 + v14116)
  t220 = (v14150 - v14152)
  t221 = (v14154 + v14162)
  t222 = (v14174 | v14120)
  t223 = (v14164 * v14227)
  t224 = (v14258 + v14152)
  t225 = (v14325 - v14327)
  t226 = (v14343 - v14327)
  t227 = (v14345 - v14337)
  t228 = (v14353 + v14361)
  t229 = (v14337 + v14373)
  t230 = (v14363 - v14373)
  t231 = (v14327 + v14379)
  t232 = -(v14379)
  t233 = (v14395 + v14415)
  t234 = (v14387 - v14415)
  t235 = (v14403 - v14415)
  t236 = (v14427 * v14443)
  t237 = (v14419 + v14461)
  t238 = (v14435 - v14461)
  t239 = (v14473 * v14194)
  t240 = (v14481 + v14465)
  t241 = (v14497 * v14493)
  t242 = (v14505 + v14499)
  t243 = (v14292 + v14499)
  t244 = (v14513 - v14523)
  t245 = (v14527 + v14535)
  t246 = (v14547 * v14495)
  t247 = (v14553 * v14495)
  t248 = (v14549 + v14523)
  t249 = (v14560 - v14523)
  t250 = (v14564 + v14582)
  t251 = (v14572 - v14582)
  t252 = (v14545 - v14582)
  t253 = (v14586 + v14612)
  t254 = (v14602 - v14612)
  t255 = (v14624 * v14234)
  t256 = (v14632 + v14616)
  t257 = (v14657 - v14659)
  t258 = (v14661 * v14669)
  t259 = (v14671 + v14659)
  t260 = (v14706 - v14704)
  t261 = (v14696 - v14704)
  t262 = (v14731 - v14716)
  t263 = (v14739 + v14747)
  t264 = (v14716 + v14704)
  t265 = (v14704 & 0xffffffffffffff00)
  t266 = (v14789 | v14782)
  t267 = (v14798 * v14791)
  t268 = (v14800 - v14757)
  t269 = (v14757 + v14806)
  t270 = (v14810 - v14806)
  t271 = (v14749 - v14806)
  t272 = (v14818 + v14842)
  t273 = (v14834 - v14842)
  t274 = (v14854 * v14862)
  t275 = (v14864 + v14846)
  t276 = (v14967 - v14969)
  t277 = (v14971 * v14669)
  t278 = (v14979 + v14969)
  t279 = concat(0x0, ((v13892 == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, (((v13892 == 1) ? 0x1 : 0x0) & ((v13820 == 1) ? 0x1 : 0x0)))
  t281 = concat(0x0, ((((v13892 == 1) ? 0x1 : 0x0) & ((v13820 == 1) ? 0x1 : 0x0)) & ((v13685 == 1) ? 0x1 : 0x0)))
  t282 = zext<?>(v15867)
  t283 = zext<?>(v15870)
  t284 = zext<?>(v15878)
  t285 = zext<?>(v15881)
  t286 = zext<?>(v15889)
  t287 = zext<?>(v15892)
  t288 = zext<?>(v15900)
  t289 = zext<?>(v15908)
  t290 = (v16139 - v16125)
  t291 = (v16141 - v16135)
  t292 = (v16159 + v16157)
  t293 = (v16161 * v16195)
  t294 = (v16187 + v16197)
  t295 = (v16406 * v14443)
  t296 = (v16398 - v16414)
  t297 = (v16426 + v16418)
  t298 = (v16428 * v16195)
  t299 = (v16464 + v16414)
  t300 = (v16472 + v16436)
  t301 = (v16488 + v16480)
  t302 = (v16490 + v14122)
  t303 = (v16726 * v16724)
  t304 = (v16732 >> 0x20)
  t305 = (v16741 >> 0x3c)
  t306 = (v16734 >> (zext<64>(extract<7:0>(v16743)) & 0x3f))
  t307 = (v16728 ^ v16750)
  t308 = (v16788 * v16724)
  t309 = (v16795 ^ v16562)
  t310 = (v16850 * v16799)
  t311 = (v16856 ^ v16852)
  t312 = zext<?>(v16878)
  t313 = (v16888 * v16799)
  t314 = (v16894 ^ v16890)
  t315 = (((~(v16943) & ~(v16947)) == 1) ? v16896 : v16939)
  t316 = (v16951 * v16799)
  t317 = (v16957 ^ v16562)
  t318 = (v16970 ^ v16953)
  t319 = (v16984 * v16799)
  t320 = (v16990 - v16986)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2050)
  t329 = extract<55:48>(v2050)
  t330 = extract<47:40>(v2050)
  t331 = extract<39:32>(v2050)
  t332 = extract<31:24>(v2050)
  t333 = extract<23:16>(v2050)
  t334 = extract<15:8>(v2050)
  t335 = extract<63:56>(v2056)
  t336 = extract<55:48>(v2056)
  t337 = extract<47:40>(v2056)
  t338 = extract<39:32>(v2056)
  t339 = extract<31:24>(v2056)
  t340 = extract<23:16>(v2056)
  t341 = extract<15:8>(v2056)
  t342 = extract<63:56>(v2048)
  t343 = extract<55:48>(v2048)
  t344 = extract<47:40>(v2048)
  t345 = extract<39:32>(v2048)
  t346 = extract<31:24>(v2048)
  t347 = extract<23:16>(v2048)
  t348 = extract<15:8>(v2048)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v2055)
  t357 = extract<55:48>(v2055)
  t358 = extract<47:40>(v2055)
  t359 = extract<39:32>(v2055)
  t360 = extract<31:24>(v2055)
  t361 = extract<23:16>(v2055)
  t362 = extract<15:8>(v2055)
  t363 = extract<63:56>(v2054)
  t364 = extract<55:48>(v2054)
  t365 = extract<47:40>(v2054)
  t366 = extract<39:32>(v2054)
  t367 = extract<31:24>(v2054)
  t368 = extract<23:16>(v2054)
  t369 = extract<15:8>(v2054)
  t370 = extract<63:56>(v2051)
  t371 = extract<55:48>(v2051)
  t372 = extract<47:40>(v2051)
  t373 = extract<39:32>(v2051)
  t374 = extract<31:24>(v2051)
  t375 = extract<23:16>(v2051)
  t376 = extract<15:8>(v2051)
  t377 = extract<63:56>(v2247)
  t378 = extract<55:48>(v2247)
  t379 = extract<47:40>(v2247)
  t380 = extract<39:32>(v2247)
  t381 = extract<31:24>(v2247)
  t382 = extract<23:16>(v2247)
  t383 = extract<15:8>(v2247)
  t384 = extract<63:56>(v2058)
  t385 = extract<55:48>(v2058)
  t386 = extract<47:40>(v2058)
  t387 = extract<39:32>(v2058)
  t388 = extract<31:24>(v2058)
  t389 = extract<23:16>(v2058)
  t390 = extract<15:8>(v2058)
  t391 = extract<63:56>(v2053)
  t392 = extract<55:48>(v2053)
  t393 = extract<47:40>(v2053)
  t394 = extract<39:32>(v2053)
  t395 = extract<31:24>(v2053)
  t396 = extract<23:16>(v2053)
  t397 = extract<15:8>(v2053)
  t398 = extract<63:56>(v2057)
  t399 = extract<55:48>(v2057)
  t400 = extract<47:40>(v2057)
  t401 = extract<39:32>(v2057)
  t402 = extract<31:24>(v2057)
  t403 = extract<23:16>(v2057)
  t404 = extract<15:8>(v2057)
  t405 = extract<63:56>(v3385)
  t406 = extract<55:48>(v3385)
  t407 = extract<47:40>(v3385)
  t408 = extract<39:32>(v3385)
  t409 = extract<31:24>(v3385)
  t410 = extract<23:16>(v3385)
  t411 = extract<15:8>(v3385)
  t412 = extract<63:56>(v3398)
  t413 = extract<55:48>(v3398)
  t414 = extract<47:40>(v3398)
  t415 = extract<39:32>(v3398)
  t416 = extract<31:24>(v3398)
  t417 = extract<23:16>(v3398)
  t418 = extract<15:8>(v3398)
  t419 = extract<63:56>(v3424)
  t420 = extract<55:48>(v3424)
  t421 = extract<47:40>(v3424)
  t422 = extract<39:32>(v3424)
  t423 = extract<31:24>(v3424)
  t424 = extract<23:16>(v3424)
  t425 = extract<15:8>(v3424)
  t426 = extract<63:56>(v3437)
  t427 = extract<55:48>(v3437)
  t428 = extract<47:40>(v3437)
  t429 = extract<39:32>(v3437)
  t430 = extract<31:24>(v3437)
  t431 = extract<23:16>(v3437)
  t432 = extract<15:8>(v3437)
  t433 = extract<63:56>(v3463)
  t434 = extract<55:48>(v3463)
  t435 = extract<47:40>(v3463)
  t436 = extract<39:32>(v3463)
  t437 = extract<31:24>(v3463)
  t438 = extract<23:16>(v3463)
  t439 = extract<15:8>(v3463)
  t440 = extract<63:56>(v3476)
  t441 = extract<55:48>(v3476)
  t442 = extract<47:40>(v3476)
  t443 = extract<39:32>(v3476)
  t444 = extract<31:24>(v3476)
  t445 = extract<23:16>(v3476)
  t446 = extract<15:8>(v3476)
  t447 = extract<63:56>(v3489)
  t448 = extract<55:48>(v3489)
  t449 = extract<47:40>(v3489)
  t450 = extract<39:32>(v3489)
  t451 = extract<31:24>(v3489)
  t452 = extract<23:16>(v3489)
  t453 = extract<15:8>(v3489)
  t454 = extract<63:56>(v3502)
  t455 = extract<55:48>(v3502)
  t456 = extract<47:40>(v3502)
  t457 = extract<39:32>(v3502)
  t458 = extract<31:24>(v3502)
  t459 = extract<23:16>(v3502)
  t460 = extract<15:8>(v3502)
  t461 = extract<63:56>(v3515)
  t462 = extract<55:48>(v3515)
  t463 = extract<47:40>(v3515)
  t464 = extract<39:32>(v3515)
  t465 = extract<31:24>(v3515)
  t466 = extract<23:16>(v3515)
  t467 = extract<15:8>(v3515)
  t468 = extract<63:56>(v4164)
  t469 = extract<55:48>(v4164)
  t470 = extract<47:40>(v4164)
  t471 = extract<39:32>(v4164)
  t472 = extract<31:24>(v4164)
  t473 = extract<23:16>(v4164)
  t474 = extract<15:8>(v4164)
  t475 = extract<63:56>(v5017)
  t476 = extract<55:48>(v5017)
  t477 = extract<47:40>(v5017)
  t478 = extract<39:32>(v5017)
  t479 = extract<31:24>(v5017)
  t480 = extract<23:16>(v5017)
  t481 = extract<15:8>(v5017)
  t482 = ((((v4716 == 0) ? 0x1 : 0x0) | v2823) | (((v4824 == 0) ? 0x1 : 0x0) | v4938))
  t483 = zext<?>(v7252)
  t484 = extract<63:56>(v7438)
  t485 = extract<55:48>(v7438)
  t486 = extract<47:40>(v7438)
  t487 = extract<39:32>(v7438)
  t488 = extract<31:24>(v7438)
  t489 = extract<23:16>(v7438)
  t490 = extract<15:8>(v7438)
  t491 = extract<63:56>(v7721)
  t492 = extract<55:48>(v7721)
  t493 = extract<47:40>(v7721)
  t494 = extract<39:32>(v7721)
  t495 = extract<31:24>(v7721)
  t496 = extract<23:16>(v7721)
  t497 = extract<15:8>(v7721)
  t498 = extract<63:56>(v7990)
  t499 = extract<55:48>(v7990)
  t500 = extract<47:40>(v7990)
  t501 = extract<39:32>(v7990)
  t502 = extract<31:24>(v7990)
  t503 = extract<23:16>(v7990)
  t504 = extract<15:8>(v7990)
  t505 = extract<63:56>(v8188)
  t506 = extract<55:48>(v8188)
  t507 = extract<47:40>(v8188)
  t508 = extract<39:32>(v8188)
  t509 = extract<31:24>(v8188)
  t510 = extract<23:16>(v8188)
  t511 = extract<15:8>(v8188)
  t512 = extract<63:56>(v8252)
  t513 = extract<55:48>(v8252)
  t514 = extract<47:40>(v8252)
  t515 = extract<39:32>(v8252)
  t516 = extract<31:24>(v8252)
  t517 = extract<23:16>(v8252)
  t518 = extract<15:8>(v8252)
  t519 = extract<63:56>(v8414)
  t520 = extract<55:48>(v8414)
  t521 = extract<47:40>(v8414)
  t522 = extract<39:32>(v8414)
  t523 = extract<31:24>(v8414)
  t524 = extract<23:16>(v8414)
  t525 = extract<15:8>(v8414)
  t526 = extract<63:56>(v8493)
  t527 = extract<55:48>(v8493)
  t528 = extract<47:40>(v8493)
  t529 = extract<39:32>(v8493)
  t530 = extract<31:24>(v8493)
  t531 = extract<23:16>(v8493)
  t532 = extract<15:8>(v8493)
  t533 = extract<63:56>(v9686)
  t534 = extract<55:48>(v9686)
  t535 = extract<47:40>(v9686)
  t536 = extract<39:32>(v9686)
  t537 = extract<31:24>(v9686)
  t538 = extract<23:16>(v9686)
  t539 = extract<15:8>(v9686)
  t540 = extract<63:56>(v9909)
  t541 = extract<55:48>(v9909)
  t542 = extract<47:40>(v9909)
  t543 = extract<39:32>(v9909)
  t544 = extract<31:24>(v9909)
  t545 = extract<23:16>(v9909)
  t546 = extract<15:8>(v9909)
  t547 = extract<63:56>(v10188)
  t548 = extract<55:48>(v10188)
  t549 = extract<47:40>(v10188)
  t550 = extract<39:32>(v10188)
  t551 = extract<31:24>(v10188)
  t552 = extract<23:16>(v10188)
  t553 = extract<15:8>(v10188)
  t554 = extract<7:0>(v10188)
  t555 = zext<?>(v10201)
  t556 = extract<63:56>(v10307)
  t557 = extract<55:48>(v10307)
  t558 = extract<47:40>(v10307)
  t559 = extract<39:32>(v10307)
  t560 = extract<31:24>(v10307)
  t561 = extract<23:16>(v10307)
  t562 = extract<15:8>(v10307)
  t563 = (v10384 - v10408)
  t564 = extract<31:0>(v10425)
  t565 = extract<63:56>(v10258)
  t566 = extract<55:48>(v10258)
  t567 = extract<47:40>(v10258)
  t568 = extract<39:32>(v10258)
  t569 = extract<31:24>(v10202)
  t570 = extract<23:16>(v10202)
  t571 = extract<15:8>(v10202)
  t572 = extract<63:56>(v10303)
  t573 = extract<55:48>(v10303)
  t574 = extract<47:40>(v10303)
  t575 = extract<39:32>(v10303)
  t576 = extract<31:24>(v10303)
  t577 = extract<23:16>(v10303)
  t578 = extract<15:8>(v10303)
  t579 = (v10499 - v10517)
  t580 = ((v10532 == 1) ? 0x1 : 0x0)
  t581 = extract<31:0>(v10534)
  t582 = (v10601 - v10608)
  t583 = extract<31:0>(v10625)
  t584 = ((v10623 == 1) ? 0x1 : 0x0)
  t585 = (((v10532 == 1) ? 0x1 : 0x0) & ((v10423 == 1) ? 0x1 : 0x0))
  t586 = zext<?>(v10739)
  t587 = (v10740 & v10627)
  t588 = extract<63:56>(v10744)
  t589 = extract<55:48>(v10744)
  t590 = extract<47:40>(v10744)
  t591 = extract<39:32>(v10744)
  t592 = extract<31:24>(v10743)
  t593 = extract<23:16>(v10743)
  t594 = extract<15:8>(v10743)
  t595 = extract<63:56>(v11012)
  t596 = extract<55:48>(v11012)
  t597 = extract<47:40>(v11012)
  t598 = extract<39:32>(v11012)
  t599 = extract<31:24>(v11012)
  t600 = extract<23:16>(v11012)
  t601 = extract<15:8>(v11012)
  t602 = extract<63:56>(v11025)
  t603 = extract<55:48>(v11025)
  t604 = extract<47:40>(v11025)
  t605 = extract<39:32>(v11025)
  t606 = extract<31:24>(v11025)
  t607 = extract<23:16>(v11025)
  t608 = extract<15:8>(v11025)
  t609 = extract<63:56>(v11051)
  t610 = extract<55:48>(v11051)
  t611 = extract<47:40>(v11051)
  t612 = extract<39:32>(v11051)
  t613 = extract<31:24>(v11051)
  t614 = extract<23:16>(v11051)
  t615 = extract<15:8>(v11051)
  t616 = extract<63:56>(v11064)
  t617 = extract<55:48>(v11064)
  t618 = extract<47:40>(v11064)
  t619 = extract<39:32>(v11064)
  t620 = extract<31:24>(v11064)
  t621 = extract<23:16>(v11064)
  t622 = extract<15:8>(v11064)
  t623 = extract<63:56>(v11077)
  t624 = extract<55:48>(v11077)
  t625 = extract<47:40>(v11077)
  t626 = extract<39:32>(v11077)
  t627 = extract<31:24>(v11077)
  t628 = extract<23:16>(v11077)
  t629 = extract<15:8>(v11077)
  t630 = extract<63:56>(v11090)
  t631 = extract<55:48>(v11090)
  t632 = extract<47:40>(v11090)
  t633 = extract<39:32>(v11090)
  t634 = extract<31:24>(v11090)
  t635 = extract<23:16>(v11090)
  t636 = extract<15:8>(v11090)
  t637 = extract<63:56>(v11116)
  t638 = extract<55:48>(v11116)
  t639 = extract<47:40>(v11116)
  t640 = extract<39:32>(v11116)
  t641 = extract<31:24>(v11116)
  t642 = extract<23:16>(v11116)
  t643 = extract<15:8>(v11116)
  t644 = extract<63:56>(v11932)
  t645 = extract<55:48>(v11932)
  t646 = extract<47:40>(v11932)
  t647 = extract<39:32>(v11932)
  t648 = extract<31:24>(v11932)
  t649 = extract<23:16>(v11932)
  t650 = extract<15:8>(v11932)
  t651 = extract<63:56>(v11959)
  t652 = extract<55:48>(v11959)
  t653 = extract<47:40>(v11959)
  t654 = extract<39:32>(v11959)
  t655 = extract<31:24>(v11959)
  t656 = extract<23:16>(v11959)
  t657 = extract<15:8>(v11959)
  t658 = extract<63:56>(v12035)
  t659 = extract<55:48>(v12035)
  t660 = extract<47:40>(v12035)
  t661 = extract<39:32>(v12035)
  t662 = extract<31:24>(v12035)
  t663 = extract<23:16>(v12035)
  t664 = extract<15:8>(v12035)
  t665 = extract<63:56>(v12448)
  t666 = extract<55:48>(v12448)
  t667 = extract<47:40>(v12448)
  t668 = extract<39:32>(v12448)
  t669 = extract<31:24>(v12448)
  t670 = extract<23:16>(v12448)
  t671 = extract<15:8>(v12448)
  t672 = extract<63:56>(v12483)
  t673 = extract<55:48>(v12483)
  t674 = extract<47:40>(v12483)
  t675 = extract<39:32>(v12483)
  t676 = extract<31:24>(v12483)
  t677 = extract<23:16>(v12483)
  t678 = extract<15:8>(v12483)
  t679 = extract<63:56>(v12519)
  t680 = extract<55:48>(v12519)
  t681 = extract<47:40>(v12519)
  t682 = extract<39:32>(v12519)
  t683 = extract<31:24>(v12519)
  t684 = extract<23:16>(v12519)
  t685 = extract<15:8>(v12519)
  t686 = extract<63:56>(v13154)
  t687 = extract<55:48>(v13154)
  t688 = extract<47:40>(v13154)
  t689 = extract<39:32>(v13154)
  t690 = extract<31:24>(v13154)
  t691 = extract<23:16>(v13154)
  t692 = extract<15:8>(v13154)
  t693 = (v10743 & 0x1)
  t694 = extract<63:56>(v13648)
  t695 = extract<55:48>(v13648)
  t696 = extract<47:40>(v13648)
  t697 = extract<39:32>(v13648)
  t698 = extract<31:24>(v13647)
  t699 = extract<23:16>(v13647)
  t700 = extract<15:8>(v13647)
  t701 = (v13670 - v13677)
  t702 = extract<31:24>(v13543)
  t703 = extract<23:16>(v13543)
  t704 = extract<15:8>(v13543)
  t705 = extract<7:0>(v13543)
  t706 = extract<31:0>(v13543)
  t707 = (v13805 - v13812)
  t708 = (v13877 - v13884)
  t709 = extract<63:56>(v13976)
  t710 = extract<55:48>(v13976)
  t711 = extract<47:40>(v13976)
  t712 = extract<39:32>(v13976)
  t713 = extract<31:24>(v13976)
  t714 = extract<23:16>(v13976)
  t715 = extract<15:8>(v13976)
  t716 = ((((v13820 == 1) ? 0x1 : 0x0) & ((v13685 == 1) ? 0x1 : 0x0)) & ((v13892 == 1) ? 0x1 : 0x0))
  t717 = zext<?>(v14104)
  t718 = (v14105 & 0x1)
  t719 = extract<63:56>(v14122)
  t720 = extract<55:48>(v14122)
  t721 = extract<47:40>(v14122)
  t722 = extract<39:32>(v14122)
  t723 = extract<31:24>(v14122)
  t724 = extract<23:16>(v14122)
  t725 = extract<15:8>(v14122)
  t726 = extract<63:56>(v14176)
  t727 = extract<55:48>(v14176)
  t728 = extract<47:40>(v14176)
  t729 = extract<39:32>(v14176)
  t730 = extract<31:24>(v14176)
  t731 = extract<23:16>(v14176)
  t732 = extract<15:8>(v14176)
  t733 = extract<63:56>(v14120)
  t734 = extract<55:48>(v14120)
  t735 = extract<47:40>(v14120)
  t736 = extract<39:32>(v14120)
  t737 = extract<31:24>(v14108)
  t738 = extract<23:16>(v14108)
  t739 = extract<15:8>(v14108)
  t740 = extract<63:56>(v14211)
  t741 = extract<55:48>(v14211)
  t742 = extract<47:40>(v14211)
  t743 = extract<39:32>(v14211)
  t744 = extract<31:24>(v14211)
  t745 = extract<23:16>(v14211)
  t746 = extract<15:8>(v14211)
  t747 = extract<63:56>(v14227)
  t748 = extract<55:48>(v14227)
  t749 = extract<47:40>(v14227)
  t750 = extract<39:32>(v14227)
  t751 = extract<31:24>(v14227)
  t752 = extract<23:16>(v14227)
  t753 = extract<15:8>(v14227)
  t754 = extract<63:56>(v14262)
  t755 = extract<55:48>(v14262)
  t756 = extract<47:40>(v14262)
  t757 = extract<39:32>(v14262)
  t758 = extract<31:24>(v14262)
  t759 = extract<23:16>(v14262)
  t760 = extract<15:8>(v14262)
  t761 = extract<63:56>(v14443)
  t762 = extract<55:48>(v14443)
  t763 = extract<47:40>(v14443)
  t764 = extract<39:32>(v14443)
  t765 = extract<63:56>(v14636)
  t766 = extract<55:48>(v14636)
  t767 = extract<47:40>(v14636)
  t768 = extract<39:32>(v14636)
  t769 = extract<31:24>(v14636)
  t770 = extract<23:16>(v14636)
  t771 = extract<15:8>(v14636)
  t772 = extract<63:56>(v14675)
  t773 = extract<55:48>(v14675)
  t774 = extract<47:40>(v14675)
  t775 = extract<39:32>(v14675)
  t776 = extract<31:24>(v14675)
  t777 = extract<23:16>(v14675)
  t778 = extract<15:8>(v14675)
  t779 = extract<63:56>(v14948)
  t780 = extract<55:48>(v14948)
  t781 = extract<47:40>(v14948)
  t782 = extract<39:32>(v14948)
  t783 = extract<31:24>(v14948)
  t784 = extract<23:16>(v14948)
  t785 = extract<15:8>(v14948)
  t786 = extract<63:56>(v14983)
  t787 = extract<55:48>(v14983)
  t788 = extract<47:40>(v14983)
  t789 = extract<39:32>(v14983)
  t790 = extract<31:24>(v14983)
  t791 = extract<23:16>(v14983)
  t792 = extract<15:8>(v14983)
  t793 = extract<63:56>(v15383)
  t794 = extract<55:48>(v15383)
  t795 = extract<47:40>(v15383)
  t796 = extract<39:32>(v15383)
  t797 = extract<31:24>(v15383)
  t798 = extract<23:16>(v15383)
  t799 = extract<15:8>(v15383)
  t800 = extract<63:56>(v15396)
  t801 = extract<55:48>(v15396)
  t802 = extract<47:40>(v15396)
  t803 = extract<39:32>(v15396)
  t804 = extract<31:24>(v15396)
  t805 = extract<23:16>(v15396)
  t806 = extract<15:8>(v15396)
  t807 = extract<63:56>(v14485)
  t808 = extract<55:48>(v14485)
  t809 = extract<47:40>(v14485)
  t810 = extract<39:32>(v14485)
  t811 = extract<31:24>(v14485)
  t812 = extract<23:16>(v14485)
  t813 = extract<15:8>(v14485)
  t814 = extract<63:56>(v15420)
  t815 = extract<55:48>(v15420)
  t816 = extract<47:40>(v15420)
  t817 = extract<39:32>(v15420)
  t818 = extract<31:24>(v15420)
  t819 = extract<23:16>(v15420)
  t820 = extract<15:8>(v15420)
  t821 = extract<63:56>(v15433)
  t822 = extract<55:48>(v15433)
  t823 = extract<47:40>(v15433)
  t824 = extract<39:32>(v15433)
  t825 = extract<31:24>(v15433)
  t826 = extract<23:16>(v15433)
  t827 = extract<15:8>(v15433)
  t828 = extract<63:56>(v14868)
  t829 = extract<55:48>(v14868)
  t830 = extract<47:40>(v14868)
  t831 = extract<39:32>(v14868)
  t832 = extract<31:24>(v14868)
  t833 = extract<23:16>(v14868)
  t834 = extract<15:8>(v14868)
  t835 = extract<63:56>(v15457)
  t836 = extract<55:48>(v15457)
  t837 = extract<47:40>(v15457)
  t838 = extract<39:32>(v15457)
  t839 = extract<31:24>(v15457)
  t840 = extract<23:16>(v15457)
  t841 = extract<15:8>(v15457)
  t842 = extract<63:56>(v15721)
  t843 = extract<55:48>(v15721)
  t844 = extract<47:40>(v15721)
  t845 = extract<39:32>(v15721)
  t846 = extract<31:24>(v15721)
  t847 = extract<23:16>(v15721)
  t848 = extract<15:8>(v15721)
  t849 = ((((v13892 == 1) ? 0x1 : 0x0) & ((v13820 == 1) ? 0x1 : 0x0)) & ((v13685 == 1) ? 0x1 : 0x0))
  t850 = zext<?>(v15866)
  t851 = (v15867 & 0x1)
  t852 = (v15878 & 0x1)
  t853 = (v15889 & extract<31:0>(v10625))
  t854 = (v15892 & v15881)
  t855 = (v15900 | v15870)
  t856 = extract<63:56>(v16201)
  t857 = extract<55:48>(v16201)
  t858 = extract<47:40>(v16201)
  t859 = extract<39:32>(v16201)
  t860 = extract<31:24>(v16201)
  t861 = extract<23:16>(v16201)
  t862 = extract<15:8>(v16201)
  t863 = extract<63:56>(v16556)
  t864 = extract<55:48>(v16556)
  t865 = extract<47:40>(v16556)
  t866 = extract<39:32>(v16556)
  t867 = extract<31:24>(v16556)
  t868 = extract<23:16>(v16556)
  t869 = extract<15:8>(v16556)
  t870 = extract<63:56>(v16560)
  t871 = extract<55:48>(v16560)
  t872 = extract<47:40>(v16560)
  t873 = extract<39:32>(v16560)
  t874 = extract<31:24>(v16560)
  t875 = extract<23:16>(v16560)
  t876 = extract<15:8>(v16560)
  t877 = extract<63:56>(v16580)
  t878 = extract<55:48>(v16580)
  t879 = extract<47:40>(v16580)
  t880 = extract<39:32>(v16580)
  t881 = extract<31:24>(v16580)
  t882 = extract<23:16>(v16580)
  t883 = extract<15:8>(v16580)
  t884 = extract<63:56>(v16576)
  t885 = extract<55:48>(v16576)
  t886 = extract<47:40>(v16576)
  t887 = extract<39:32>(v16576)
  t888 = extract<31:24>(v16576)
  t889 = extract<23:16>(v16576)
  t890 = extract<15:8>(v16576)
  t891 = extract<63:56>(v16534)
  t892 = extract<55:48>(v16534)
  t893 = extract<47:40>(v16534)
  t894 = extract<39:32>(v16534)
  t895 = extract<31:24>(v16534)
  t896 = extract<23:16>(v16534)
  t897 = extract<15:8>(v16534)
  t898 = extract<63:56>(v16590)
  t899 = extract<55:48>(v16590)
  t900 = extract<47:40>(v16590)
  t901 = extract<39:32>(v16590)
  t902 = extract<31:24>(v16590)
  t903 = extract<23:16>(v16590)
  t904 = extract<15:8>(v16590)
  t905 = extract<63:56>(v16568)
  t906 = extract<55:48>(v16568)
  t907 = extract<47:40>(v16568)
  t908 = extract<39:32>(v16568)
  t909 = extract<31:24>(v16568)
  t910 = extract<23:16>(v16568)
  t911 = extract<15:8>(v16568)
  t912 = extract<63:56>(v16716)
  t913 = extract<55:48>(v16716)
  t914 = extract<47:40>(v16716)
  t915 = extract<39:32>(v16716)
  t916 = extract<31:24>(v16716)
  t917 = extract<23:16>(v16716)
  t918 = extract<15:8>(v16716)
  t919 = extract<63:56>(v16718)
  t920 = extract<55:48>(v16718)
  t921 = extract<47:40>(v16718)
  t922 = extract<39:32>(v16718)
  t923 = extract<31:24>(v16718)
  t924 = extract<23:16>(v16718)
  t925 = extract<15:8>(v16718)
  t926 = extract<31:0>(v16858)
  t927 = -(v16905)
  t928 = extract<63:56>(v16562)
  t929 = extract<55:48>(v16562)
  t930 = extract<47:40>(v16562)
  t931 = extract<39:32>(v16562)
  t932 = extract<31:24>(v16562)
  t933 = extract<23:16>(v16562)
  t934 = extract<15:8>(v16562)
  t935 = extract<7:0>(v16986)
  t936 = (0x2 * extract<7:0>(v16986))
  t937 = (0x3 * extract<7:0>(v16986))
  t938 = (0x4 * extract<7:0>(v16986))
  t939 = (0x5 * extract<7:0>(v16986))
  t940 = (0x6 * extract<7:0>(v16986))
  t941 = (0x7 * extract<7:0>(v16986))
  t942 = (0x8 * extract<7:0>(v16986))
  t943 = (0x9 * extract<7:0>(v16986))
  t944 = (0xa * extract<7:0>(v16986))
  t945 = (0xb * extract<7:0>(v16986))
  t946 = (0xc * extract<7:0>(v16986))
  t947 = (0xd * extract<7:0>(v16986))
  t948 = (0xe * extract<7:0>(v16986))
  t949 = (0xf * extract<7:0>(v16986))
  t950 = (0x10 * extract<7:0>(v16986))
  t951 = (0x11 * extract<7:0>(v16986))
  t952 = (0x12 * extract<7:0>(v16986))
  t953 = (0x13 * extract<7:0>(v16986))
  t954 = (0x14 * extract<7:0>(v16986))
  t955 = (0x15 * extract<7:0>(v16986))
  t956 = (0x16 * extract<7:0>(v16986))
  t957 = (0x17 * extract<7:0>(v16986))
  t958 = (0x18 * extract<7:0>(v16986))
  t959 = (0x19 * extract<7:0>(v16986))
  t960 = (0x1a * extract<7:0>(v16986))
  t961 = (0x1b * extract<7:0>(v16986))
  t962 = (0x1c * extract<7:0>(v16986))
  t963 = (0x1d * extract<7:0>(v16986))
  t964 = (0x1e * extract<7:0>(v16986))
  t965 = (0x1f * extract<7:0>(v16986))
  t966 = (0x20 * extract<7:0>(v16986))
  t967 = (0x21 * extract<7:0>(v16986))
  t968 = (0x22 * extract<7:0>(v16986))
  t969 = (0x23 * extract<7:0>(v16986))
  t970 = (0x24 * extract<7:0>(v16986))
  t971 = (0x25 * extract<7:0>(v16986))
  t972 = (0x26 * extract<7:0>(v16986))
  t973 = (0x27 * extract<7:0>(v16986))
  t974 = (0x28 * extract<7:0>(v16986))
  t975 = (0x29 * extract<7:0>(v16986))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fa2969: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180512950: mov rbp, rsp
    rbp = v2770;

    // 0x180512962: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1805129a3: mov r9, rcx
    r9 = v2843;

    // 0x1805129a6: mov rbx, rcx
    rbx = v2843;

    // 0x180512a03: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180512a12: add r10, rcx
    r10 = v2985;

    // 0x180512a1f: mov rsi, r11
    rsi = v2979;

    // 0x180512a22: xor rsi, rax
    rsi = v3001;

    // 0x180512a29: mov rcx, rsi
    rcx = v3012;

    // 0x180512a30: mov rdi, rsi
    rdi = v3012;

    // 0x180512a3d: mov r8, rdi
    r8 = v3041;

    // 0x180512a4a: mov rdi, r11
    rdi = v2979;

    // 0x180512a4d: mov r15, r11
    r15 = v2979;

    // 0x180512a50: xor rdi, rsi
    rdi = v3050;

    // 0x180512a57: mov rcx, rdi
    rcx = v3063;

    // 0x180512a5e: mov r14, rdi
    r14 = v3063;

    // 0x180512aac: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180512ad2: mov rdx, r8
    rdx = v3092;

    // 0x180512afb: mov r14, r15
    r14 = v3054;

    // 0x180512afe: mov r8, r15
    r8 = v3054;

    // 0x180512b08: xor r14, rdi
    r14 = v3239;

    // 0x180512b0f: mov rcx, r14
    rcx = v3263;

    // 0x180512b16: mov r15, r14
    r15 = v3263;

    // 0x180512b2a: mov r14, rdx
    r14 = v3201;

    // 0x180512b4c: or rcx, rbx
    rcx = v3219;

    // 0x180512b62: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180512b6d: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180512b76: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180512b82: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180512b8e: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180512b9a: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180512bb8: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180512bc7: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180512bd6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180512be5: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180512bf4: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180512c30: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x180512c47: xor r8, r9
    r8 = v3590;

    // 0x180512c4e: mov rcx, r8
    rcx = v3599;

    // 0x180512c55: mov r15, r8
    r15 = v3599;

    // 0x180512ca1: imul rdi, r14
    rdi = v3700;

    // 0x180512cac: mov rdx, r8
    rdx = v3706;

    // 0x180512caf: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3168;

    // 0x180512cc5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2843;

    // 0x180512ccd: add rax, r11
    rax = v3744;

    // 0x180512cda: mov r15, qword ptr [rbp - 0x50]
    r15 = v2794;

    // 0x180512cf2: imul r10, r14
    r10 = v3787;

    // 0x180512d06: add r9, rdi
    r9 = v3817;

    // 0x180512d27: imul r11, r14
    r11 = v3856;

    // 0x180512d3b: mov r11, rcx
    r11 = v3752;

    // 0x180512d42: add r10, rdi
    r10 = v3897;

    // 0x180512d77: mov rcx, r15
    rcx = v3768;

    // 0x180512d7a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3489;

    // 0x180512d81: sub r15, r8
    r15 = t1;

    // 0x180512d84: add rdi, r15
    rdi = t2;

    // 0x180512d98: add r12, rdi
    r12 = t3;

    // 0x180512dcd: mov rdi, r15
    rdi = v3970;

    // 0x180512dd0: sub rdi, r12
    rdi = v4049;

    // 0x180512dd3: add r8, r12
    r8 = v3706;

    // 0x180512dd6: add r13, rdi
    r13 = t4;

    // 0x180512dd9: mov r12, rdi
    r12 = v4051;

    // 0x180512de0: mov rbx, r11
    rbx = v4028;

    // 0x180512dea: add r8, r13
    r8 = v4059;

    // 0x180512e1a: sub r12, r13
    r12 = v4075;

    // 0x180512e3e: imul rsi, r14
    rsi = v4202;

    // 0x180512e4f: mov rax, rcx
    rax = v3966;

    // 0x180512e66: mov r14, qword ptr [rbp - 0x60]
    r14 = v2843;

    // 0x180512e7b: mov rdi, rax
    rdi = v4223;

    // 0x180512e81: sub r13, r12
    r13 = v4262;

    // 0x180512e98: sub rdx, r12
    rdx = v4288;

    // 0x180512e9b: sub rdx, rax
    rdx = v4300;

    // 0x180512eb5: add r8, r12
    r8 = v4334;

    // 0x180512eb8: add r8, rax
    r8 = v4342;

    // 0x180512ebf: add r8, rdx
    r8 = v4350;

    // 0x180512ec6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3502;

    // 0x180512ecd: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x180512ed1: sub rcx, rax
    rcx = t5;

    // 0x180512ed8: add rcx, rax
    rcx = v4383;

    // 0x180512eec: mov r14, rdi
    r14 = v4260;

    // 0x180512eef: add rax, r15
    rax = t6;

    // 0x180512efc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3054;

    // 0x180512f03: xor rsi, rdx
    rsi = v4435;

    // 0x180512f0a: mov rcx, rsi
    rcx = v4446;

    // 0x180512f11: mov r8, rsi
    r8 = v4446;

    // 0x180512f25: add rcx, rax
    rcx = t7;

    // 0x180512f28: mov r15, rcx
    r15 = v4477;

    // 0x180512f36: mov rdi, r8
    rdi = v4498;

    // 0x180512f4a: mov r13, qword ptr [rbp - 0x20]
    r13 = v3385;

    // 0x180512f4e: mov rdx, r13
    rdx = v4520;

    // 0x180512f51: xor rdx, rax
    rdx = t8;

    // 0x180512f54: imul rdx, rax
    rdx = t9;

    // 0x180512f58: mov rcx, rdx
    rcx = v4531;

    // 0x180512f5b: shr rcx, 0x3c
    rcx = t10;

    // 0x180512f5f: mov r12, rdx
    r12 = v4531;

    // 0x180512f62: shr r12, 0x20
    r12 = t11;

    // 0x180512f66: shr r12, cl
    r12 = t12;

    // 0x180512f73: mov r11, r13
    r11 = v4520;

    // 0x180512f76: xor r11, rsi
    r11 = t13;

    // 0x180512f79: imul r11, rsi
    r11 = t14;

    // 0x180512f7d: mov rcx, r11
    rcx = v4571;

    // 0x180512f80: shr rcx, 0x3c
    rcx = t15;

    // 0x180512f84: mov r8, r11
    r8 = v4571;

    // 0x180512f87: shr r8, 0x20
    r8 = t16;

    // 0x180512f8b: shr r8, cl
    r8 = t17;

    // 0x180512f8e: xor r12, rdx
    r12 = t18;

    // 0x180512f91: imul r12, rax
    r12 = t19;

    // 0x180512f95: xor r8, r11
    r8 = t20;

    // 0x180512f98: imul r8, rsi
    r8 = t21;

    // 0x180512f9c: mov rax, qword ptr [rbp - 0x98]
    rax = v4130;

    // 0x180512fa3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4164;

    // 0x180512fc3: imul rax, qword ptr [rbp - 0x58]
    rax = v4647;

    // 0x180512fcb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2843;

    // 0x180512fe9: xor r12, r8
    r12 = t22;

    // 0x180512ff8: xor rsi, r12
    rsi = t23;

    // 0x180512ffb: setne cl
    rcx = t24;

    // 0x18051300c: mov r14, r13
    r14 = v4520;

    // 0x18051300f: xor r14, r11
    r14 = t25;

    // 0x180513012: imul r14, r11
    r14 = t26;

    // 0x180513016: mov rcx, r14
    rcx = v4742;

    // 0x180513019: shr rcx, 0x3c
    rcx = t27;

    // 0x18051301d: mov r12, r14
    r12 = v4742;

    // 0x180513020: shr r12, 0x20
    r12 = t28;

    // 0x180513024: shr r12, cl
    r12 = t29;

    // 0x180513036: xor r12, r14
    r12 = t30;

    // 0x180513039: imul r12, r11
    r12 = t31;

    // 0x18051303d: xor r12, r8
    r12 = t32;

    // 0x18051304c: xor r9, r12
    r9 = t33;

    // 0x18051304f: setne cl
    rcx = t34;

    // 0x180513060: mov r14, r13
    r14 = v4520;

    // 0x180513063: xor r14, r11
    r14 = t35;

    // 0x180513066: imul r14, r11
    r14 = t36;

    // 0x18051306a: mov rcx, r14
    rcx = v4850;

    // 0x18051306d: shr rcx, 0x3c
    rcx = t37;

    // 0x180513071: mov r12, r14
    r12 = v4850;

    // 0x180513074: shr r12, 0x20
    r12 = t38;

    // 0x180513078: shr r12, cl
    r12 = t39;

    // 0x180513085: mov r15, qword ptr [rbp - 0x10]
    r15 = v3938;

    // 0x18051308d: xor r12, r14
    r12 = t40;

    // 0x180513090: imul r12, r11
    r12 = t41;

    // 0x180513094: xor r12, r8
    r12 = t42;

    // 0x1805130a4: xor rcx, r12
    rcx = t43;

    // 0x1805130a7: setne r10b
    r10 = t44;

    // 0x1805130b2: or r9, rsi
    r9 = t45;

    // 0x1805130b8: or r9, rcx
    r9 = t46;

    // 0x1805130bb: sete r10b
    r10 = t47;

    // 0x1805130c9: xor r13, rsi
    r13 = t48;

    // 0x1805130cc: imul r13, rsi
    r13 = t49;

    // 0x1805130d0: mov rcx, r13
    rcx = v4973;

    // 0x1805130d3: shr rcx, 0x3c
    rcx = t50;

    // 0x1805130d7: mov r9, r13
    r9 = v4973;

    // 0x1805130da: shr r9, 0x20
    r9 = t51;

    // 0x1805130de: shr r9, cl
    r9 = t52;

    // 0x1805130e1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4094;

    // 0x1805130e9: xor r9, r13
    r9 = t53;

    // 0x1805130ec: imul r9, rsi
    r9 = t54;

    // 0x1805130f0: xor r9, r8
    r9 = t55;

    // 0x1805130fa: add rdx, rax
    rdx = v4655;

    // 0x1805130fd: mov rax, r9
    rax = v5017;

    // 0x180513100: sub rax, rdx
    rax = t56;

    // 0x18051310d: add r14, rax
    r14 = t57;

    // 0x18051311b: add r14, rdx
    r14 = v5035;

    // 0x180513128: mov r8, r11
    r8 = v5004;

    // 0x18051312b: xor r8, rsi
    r8 = v5093;

    // 0x180513132: mov rcx, r8
    rcx = v5104;

    // 0x180513139: mov rdx, r8
    rdx = v5104;

    // 0x18051314d: mov r10, r11
    r10 = v5004;

    // 0x180513150: xor r10, r9
    r10 = v5133;

    // 0x180513157: mov rcx, r10
    rcx = v5144;

    // 0x18051315e: mov rax, r10
    rax = v5144;

    // 0x180513190: mov r8, r11
    r8 = v5004;

    // 0x180513193: xor r8, rdx
    r8 = v5211;

    // 0x18051319a: mov rcx, r8
    rcx = v5222;

    // 0x1805131a1: mov r9, r8
    r9 = v5222;

    // 0x1805131c2: mov r10, qword ptr [rbp - 0x50]
    r10 = v2794;

    // 0x1805131c9: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4028;

    // 0x1805131eb: mov rbx, r8
    rbx = v5314;

    // 0x1805131fe: mov r8, r11
    r8 = v5004;

    // 0x180513201: xor r8, rsi
    r8 = v5329;

    // 0x180513208: mov rcx, r8
    rcx = v5340;

    // 0x18051320f: mov r9, r8
    r9 = v5340;

    // 0x180513241: mov rdi, rsi
    rdi = v5410;

    // 0x180513255: mov rsi, r11
    rsi = v5004;

    // 0x180513258: xor rsi, rdx
    rsi = v5430;

    // 0x18051325f: mov rcx, rsi
    rcx = v5441;

    // 0x180513266: mov r8, rsi
    r8 = v5441;

    // 0x180513281: mov rax, r8
    rax = v5481;

    // 0x18051328b: sub rax, rbx
    rax = v5501;

    // 0x1805132a6: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4130;

    // 0x1805132b0: lea rcx, [r14 + rbx]
    rcx = v5085;

    // 0x1805132b4: add rcx, rdx
    rcx = v5564;

    // 0x1805132d3: add rcx, rdx
    rcx = v5566;

    // 0x1805132f1: mov r8, r11
    r8 = v5004;

    // 0x1805132f4: xor r8, rsi
    r8 = v5641;

    // 0x1805132fb: mov rcx, r8
    rcx = v5652;

    // 0x180513302: mov rdx, r8
    rdx = v5652;

    // 0x180513316: mov r10, r11
    r10 = v5004;

    // 0x180513319: xor r10, r9
    r10 = v5681;

    // 0x180513320: mov rcx, r10
    rcx = v5692;

    // 0x180513327: mov rax, r10
    rax = v5692;

    // 0x18051335f: mov rsi, r11
    rsi = v5004;

    // 0x180513362: xor rsi, rdx
    rsi = v5766;

    // 0x180513369: mov rcx, rsi
    rcx = v5777;

    // 0x180513370: mov r8, rsi
    r8 = v5777;

    // 0x1805133a3: mov rsi, r11
    rsi = v5004;

    // 0x1805133a6: xor rsi, rdx
    rsi = v5840;

    // 0x1805133ad: mov rcx, rsi
    rcx = v5851;

    // 0x1805133b4: mov r8, rsi
    r8 = v5851;

    // 0x1805133c8: mov r10, qword ptr [rbp - 0x30]
    r10 = v4362;

    // 0x1805133cc: mov r15, qword ptr [rbp - 0x78]
    r15 = v4397;

    // 0x1805133f5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4630;

    // 0x18051342f: mov r10, r11
    r10 = v5004;

    // 0x180513463: mov r11, r8
    r11 = v6097;

    // 0x1805134c9: add r10, r11
    r10 = v6285;

    // 0x1805134d1: sub rax, r11
    rax = v6295;

    // 0x1805134fc: mov rsi, r11
    rsi = v6278;

    // 0x1805134ff: xor rsi, rax
    rsi = v6357;

    // 0x180513506: mov rcx, rsi
    rcx = v6368;

    // 0x18051350d: mov rdx, rsi
    rdx = v6368;

    // 0x180513528: mov rdi, r11
    rdi = v6278;

    // 0x18051352b: xor rdi, rsi
    rdi = v6408;

    // 0x180513532: mov rcx, rdi
    rcx = v6419;

    // 0x180513539: mov rax, rdi
    rax = v6419;

    // 0x180513557: mov rdi, r11
    rdi = v6278;

    // 0x18051355e: xor rdi, rsi
    rdi = v6466;

    // 0x180513565: mov rcx, rdi
    rcx = v6488;

    // 0x18051356c: mov r8, rdi
    r8 = v6488;

    // 0x1805135a7: mov rdi, r11
    rdi = v6278;

    // 0x1805135aa: xor rdi, rsi
    rdi = v6560;

    // 0x1805135b1: mov rcx, rdi
    rcx = v6571;

    // 0x1805135b8: mov r8, rdi
    r8 = v6571;

    // 0x1805135e8: imul r10, r9
    r10 = v6287;

    // 0x1805136f1: add r14, qword ptr [rbp - 0x10]
    r14 = v7084;

    // 0x1805136f5: add r14, qword ptr [rbp - 0x28]
    r14 = v7092;

    // 0x1805136f9: add r14, qword ptr [rbp - 0x70]
    r14 = v7100;

    // 0x18051371a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5622;

    // 0x180513722: mov r15, rcx
    r15 = v7144;

    // 0x180513729: add rax, rdx
    rax = v7118;

    // 0x18051372c: mov r14, rax
    r14 = v7170;

    // 0x180513733: mov rax, qword ptr [rbp - 0x40]
    rax = v4826;

    // 0x180513737: or al, byte ptr [rbp - 0xd8]
    rax = t58;

    // 0x18051373d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4718;

    // 0x180513741: or cl, byte ptr [rbp - 0xe8]
    rcx = t59;

    // 0x180513747: or cl, al
    rcx = t60;

    // 0x180513749: mov rax, qword ptr [rbp - 0xb0]
    rax = v3489;

    // 0x180513750: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3398;

    // 0x180513757: sub rax, rdx
    rax = t61;

    // 0x18051375a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5410;

    // 0x180513761: mov rsi, r11
    rsi = v7228;

    // 0x180513764: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5301;

    // 0x180513768: or rsi, rdi
    rsi = v7232;

    // 0x18051376f: movzx ecx, cl
    rcx = t62;

    // 0x180513772: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4663;

    // 0x18051377c: or rcx, rsi
    rcx = v7234;

    // 0x180513787: add rax, rdx
    rax = v7218;

    // 0x180513793: mov rdx, rsi
    rdx = v7295;

    // 0x1805137c9: or rdx, rsi
    rdx = v7353;

    // 0x1805137da: sub rsi, rax
    rsi = t63;

    // 0x1805137dd: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5584;

    // 0x1805137e5: sub rdx, rax
    rdx = t64;

    // 0x1805137e8: add rax, rsi
    rax = v7287;

    // 0x1805137eb: sub rdx, rsi
    rdx = v7410;

    // 0x1805137f2: add rdx, rax
    rdx = v7418;

    // 0x1805137f5: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x180513803: mov r8, qword ptr [rbp - 0x90]
    r8 = v3120;

    // 0x18051380a: mov r10, qword ptr [rbp - 0x128]
    r10 = v3424;

    // 0x180513811: sub r10, r8
    r10 = t65;

    // 0x18051381e: add r10, rax
    r10 = t66;

    // 0x180513821: mov r14, qword ptr [rbp - 0x58]
    r14 = v3693;

    // 0x180513825: mov rdx, r14
    rdx = v7492;

    // 0x180513828: imul rdx, r10
    rdx = v7484;

    // 0x18051382c: add r8, rdx
    r8 = t67;

    // 0x18051382f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5004;

    // 0x180513836: sub rsi, r8
    rsi = t68;

    // 0x180513839: mov r15, r8
    r15 = v7500;

    // 0x18051383c: add rsi, rax
    rsi = t69;

    // 0x18051383f: mov r9, rsi
    r9 = v7520;

    // 0x180513846: add rdx, r9
    rdx = v7496;

    // 0x180513849: sub r10, rdx
    r10 = t70;

    // 0x18051384c: mov r8, r10
    r8 = v7542;

    // 0x18051384f: mov r13, qword ptr [rbp - 0x18]
    r13 = v5063;

    // 0x180513857: sub rsi, r9
    rsi = v7520;

    // 0x18051385a: sub rsi, r8
    rsi = v7558;

    // 0x180513861: mov rax, r11
    rax = v7228;

    // 0x180513864: or rax, rbx
    rax = v7404;

    // 0x180513867: sub r10, r8
    r10 = v7542;

    // 0x18051386a: sub r10, rsi
    r10 = v7587;

    // 0x180513871: mov rdi, r10
    rdi = v7603;

    // 0x18051387e: mov r11, qword ptr [rbp - 0x50]
    r11 = v2794;

    // 0x180513885: mov r10, rcx
    r10 = v7613;

    // 0x18051388f: sub r10, r15
    r10 = t71;

    // 0x180513892: sub r10, r9
    r10 = v7633;

    // 0x180513895: sub r10, r8
    r10 = v7641;

    // 0x180513898: sub r10, rsi
    r10 = v7649;

    // 0x18051389b: sub r10, rdi
    r10 = v7657;

    // 0x1805138a8: add r9, r10
    r9 = t72;

    // 0x1805138ab: add rdx, qword ptr [rbp - 0x130]
    rdx = v7534;

    // 0x1805138b2: add rdx, r8
    rdx = v7683;

    // 0x1805138b5: add rdx, rsi
    rdx = v7691;

    // 0x1805138b8: add rdx, rdi
    rdx = v7699;

    // 0x1805138bb: mov r15, qword ptr [rbp - 0x10]
    r15 = v7144;

    // 0x1805138c3: add rdx, r9
    rdx = v7707;

    // 0x1805138c6: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x1805138db: mov rdi, r11
    rdi = v7611;

    // 0x1805138f8: mov r10, qword ptr [rbp - 0x138]
    r10 = v3437;

    // 0x1805138ff: lea r8, [r10 + rdx]
    r8 = t73;

    // 0x180513903: imul r8, r14
    r8 = v7767;

    // 0x180513907: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3168;

    // 0x18051390e: mov r9, r11
    r9 = v7773;

    // 0x180513911: sub r9, r8
    r9 = t74;

    // 0x180513914: add rsi, r9
    rsi = t75;

    // 0x18051391b: add rsi, r8
    rsi = v7769;

    // 0x18051392b: mov rdi, r11
    rdi = v7773;

    // 0x18051392e: sub rdi, rsi
    rdi = t76;

    // 0x180513931: add rdi, r8
    rdi = t77;

    // 0x18051393e: imul r8, r10
    r8 = t78;

    // 0x180513942: sub rdx, rsi
    rdx = t79;

    // 0x180513945: add r8, rdx
    r8 = t80;

    // 0x18051394c: sub rdi, r8
    rdi = v7824;

    // 0x180513959: add r9, rdi
    r9 = t81;

    // 0x18051395c: add rdx, r10
    rdx = t82;

    // 0x18051395f: mov r14, qword ptr [rbp - 0x28]
    r14 = v7234;

    // 0x180513967: sub rdx, r8
    rdx = v7876;

    // 0x18051396a: sub rdx, r9
    rdx = v7890;

    // 0x180513971: sub rcx, rsi
    rcx = t83;

    // 0x180513974: sub rcx, r8
    rcx = v7910;

    // 0x180513977: sub rcx, r9
    rcx = v7918;

    // 0x18051397a: sub rcx, rdx
    rcx = v7926;

    // 0x180513987: add r11, rcx
    r11 = t84;

    // 0x18051398a: add r8, rsi
    r8 = v7797;

    // 0x18051398d: add r8, r9
    r8 = v7952;

    // 0x180513990: add r8, rdx
    r8 = v7960;

    // 0x18051399d: add rdx, r8
    rdx = t85;

    // 0x1805139a4: add rdx, r11
    rdx = v7978;

    // 0x1805139ae: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4826;

    // 0x1805139b2: or rsi, qword ptr [rbp - 0xd8]
    rsi = t86;

    // 0x1805139b9: or rsi, qword ptr [rbp - 0x48]
    rsi = t87;

    // 0x1805139bd: or rsi, qword ptr [rbp - 0xe8]
    rsi = t88;

    // 0x1805139d2: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3450;

    // 0x1805139dd: or rsi, r14
    rsi = v8025;

    // 0x1805139e0: mov rdx, rsi
    rdx = v8042;

    // 0x1805139e3: mov r11, rsi
    r11 = v8042;

    // 0x1805139fc: add rsi, r9
    rsi = v8038;

    // 0x180513a07: add rdx, rdi
    rdx = v8073;

    // 0x180513a14: mov r9, qword ptr [rbp - 0x30]
    r9 = v6278;

    // 0x180513a1c: add r8, rdx
    r8 = v8081;

    // 0x180513a23: add rsi, r8
    rsi = v8105;

    // 0x180513a26: add rdx, r9
    rdx = v8091;

    // 0x180513a29: sub rdx, r8
    rdx = v8117;

    // 0x180513a2c: mov r14, r15
    r14 = v7715;

    // 0x180513a33: add rdx, rsi
    rdx = v8109;

    // 0x180513a3d: or r11, rbx
    r11 = v8051;

    // 0x180513a40: or r11, r15
    r11 = v8158;

    // 0x180513a4d: imul rdx, r11
    rdx = t89;

    // 0x180513a5b: add rsi, rdx
    rsi = t90;

    // 0x180513a5e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t91;

    // 0x180513a6d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3515;

    // 0x180513a74: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3476;

    // 0x180513a7b: sub rdx, rsi
    rdx = t92;

    // 0x180513a83: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5004;

    // 0x180513a8a: sub rdi, rsi
    rdi = t93;

    // 0x180513a8d: lea rcx, [rdx + rsi]
    rcx = v8205;

    // 0x180513a91: sub rdi, rdx
    rdi = v8221;

    // 0x180513a94: mov rdx, r15
    rdx = v7715;

    // 0x180513a97: or rdx, rbx
    rdx = v7404;

    // 0x180513a9e: add rdx, rcx
    rdx = v8229;

    // 0x180513aa8: mov r13, rax
    r13 = v7729;

    // 0x180513ac7: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3054;

    // 0x180513adc: add r9, rcx
    r9 = v8287;

    // 0x180513adf: lea r11, [r15 + rcx]
    r11 = v8287;

    // 0x180513ae6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3693;

    // 0x180513aea: mov r10, rbx
    r10 = v8307;

    // 0x180513aed: or r10, r12
    r10 = v8309;

    // 0x180513af0: imul r10, r11
    r10 = v8299;

    // 0x180513afa: mov rax, qword ptr [rbp - 0x90]
    rax = v7613;

    // 0x180513b04: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3489;

    // 0x180513b0b: sub rax, r8
    rax = t94;

    // 0x180513b18: add rsi, rax
    rsi = t95;

    // 0x180513b1b: mov rdi, r14
    rdi = v8133;

    // 0x180513b2c: mov rax, r15
    rax = v8281;

    // 0x180513b2f: xor rax, rcx
    rax = v8374;

    // 0x180513b36: mov rcx, rax
    rcx = v8385;

    // 0x180513b3d: mov r14, rax
    r14 = v8385;

    // 0x180513b47: add rsi, r8
    rsi = v8348;

    // 0x180513b54: mov rax, qword ptr [rbp - 0xf8]
    rax = v3515;

    // 0x180513b5b: sub rax, r15
    rax = v8440;

    // 0x180513b5e: mov r13, qword ptr [rbp - 0x28]
    r13 = v7234;

    // 0x180513b62: or r13, qword ptr [rbp - 0x20]
    r13 = v5584;

    // 0x180513b66: mov rsi, r12
    rsi = v7256;

    // 0x180513b69: or rsi, qword ptr [rbp - 0x18]
    rsi = v5063;

    // 0x180513b6d: or rsi, rbx
    rsi = v8307;

    // 0x180513b70: or rsi, r13
    rsi = v8468;

    // 0x180513b73: or rsi, rdi
    rsi = v8475;

    // 0x180513b76: imul rsi, rax
    rsi = v8442;

    // 0x180513b7a: add rsi, r15
    rsi = v8489;

    // 0x180513b87: xor r15, rdi
    r15 = v8501;

    // 0x180513b8e: mov rcx, r15
    rcx = v8510;

    // 0x180513b95: mov rax, r15
    rax = v8510;

    // 0x180513be0: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3676;

    // 0x180513be7: or rdi, qword ptr [rbp - 0x178]
    rdi = v3339;

    // 0x180513bee: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3226;

    // 0x180513bf5: or rcx, r12
    rcx = v7256;

    // 0x180513bf8: or rdi, rcx
    rdi = v8595;

    // 0x180513c05: mov r12, qword ptr [rbp - 0x100]
    r12 = v3502;

    // 0x180513c0c: imul rcx, r12
    rcx = t96;

    // 0x180513c1a: add r12, r15
    r12 = t97;

    // 0x180513c1d: add r12, r14
    r12 = t98;

    // 0x180513c27: sub rcx, rdi
    rcx = v8613;

    // 0x180513c2a: add r14, rcx
    r14 = v8647;

    // 0x180513c2d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5063;

    // 0x180513c35: sub r12, rdi
    r12 = v8627;

    // 0x180513c38: sub r12, r14
    r12 = v8669;

    // 0x180513c3b: mov r15, qword ptr [rbp - 0x10]
    r15 = v7144;

    // 0x180513c3f: mov rcx, r15
    rcx = v8685;

    // 0x180513c42: or rcx, r13
    rcx = v8452;

    // 0x180513c49: add rdi, r8
    rdi = v8574;

    // 0x180513c4c: add rdi, r14
    rdi = v8700;

    // 0x180513c5c: add r8, rcx
    r8 = v8696;

    // 0x180513c5f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x180513c7a: mov rdi, rbx
    rdi = v8663;

    // 0x180513c7d: sub r11, r9
    r11 = v8299;

    // 0x180513c87: sub rdx, r9
    rdx = v8340;

    // 0x180513c8a: sub rdx, r11
    rdx = v8784;

    // 0x180513ca4: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3411;

    // 0x180513cb2: add r10, r9
    r10 = v8818;

    // 0x180513cb5: add r10, r11
    r10 = v8826;

    // 0x180513cc9: mov r11, r15
    r11 = v8685;

    // 0x180513ccc: add rdx, rcx
    rdx = v8852;

    // 0x180513cee: mov rax, rcx
    rax = v8879;

    // 0x180513d12: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v2887;

    // 0x180513d43: mov r14, qword ptr [rbp - 0x58]
    r14 = v3693;

    // 0x180513d4f: mov rax, qword ptr [rbp - 0x188]
    rax = v3541;

    // 0x180513d59: mov r9, qword ptr [rbp - 0x190]
    r9 = v3528;

    // 0x180513d63: sub rax, rcx
    rax = v8971;

    // 0x180513d66: sbb r9, r8
    r9 = v8981;

    // 0x180513d79: mov rax, qword ptr [rbp - 0x60]
    rax = v2843;

    // 0x180513d7d: mov r10, qword ptr [rbp - 0x98]
    r10 = v4130;

    // 0x180513d8d: mov rsi, rax
    rsi = v9034;

    // 0x180513da9: mov r10, qword ptr [rbp - 0x50]
    r10 = v2794;

    // 0x180513db2: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5410;

    // 0x180513dc5: add rdx, r9
    rdx = v9109;

    // 0x180513dc8: add rcx, qword ptr [rbp - 0x110]
    rcx = v2914;

    // 0x180513dd6: add rcx, rax
    rcx = v9113;

    // 0x180513df9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6278;

    // 0x180513e0d: imul rcx, qword ptr [rbp - 0x78]
    rcx = v9201;

    // 0x180513e24: mov r8, qword ptr [rbp - 0x198]
    r8 = v3554;

    // 0x180513e2b: sub rsi, r8
    rsi = v9217;

    // 0x180513e3b: sub rax, r8
    rax = v9182;

    // 0x180513e41: mov r13, qword ptr [rbp - 0x20]
    r13 = v5584;

    // 0x180513e4d: sub rax, rdx
    rax = v9249;

    // 0x180513e61: add rdx, rcx
    rdx = v9263;

    // 0x180513e76: mov r9, qword ptr [rbp - 0x108]
    r9 = v3372;

    // 0x180513e87: imul rcx, r14
    rcx = v9318;

    // 0x180513e9c: add rax, rcx
    rax = v9326;

    // 0x180513e9f: mov rdx, r9
    rdx = v9308;

    // 0x180513ed0: mov rdx, r9
    rdx = v9308;

    // 0x180513ee4: sub r9, r8
    r9 = v9405;

    // 0x180513ee7: add r8, rdx
    r8 = v9391;

    // 0x180513f05: imul rdx, r14
    rdx = v9435;

    // 0x180513f16: add rax, rcx
    rax = v9344;

    // 0x180513f19: sub rbx, rcx
    rbx = v9457;

    // 0x180513f2d: sub rbx, rcx
    rbx = v9477;

    // 0x180513f3d: add rcx, rax
    rcx = v9469;

    // 0x180513f4d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7144;

    // 0x180513f55: add rax, rsi
    rax = v9527;

    // 0x180513f78: add rcx, rax
    rcx = v9566;

    // 0x180513f7b: add rax, r11
    rax = v9433;

    // 0x180513f82: sub rax, rcx
    rax = v9576;

    // 0x180513fa0: add rcx, rax
    rcx = v9608;

    // 0x180513fad: add rax, rcx
    rax = v9620;

    // 0x180513fb4: add rax, rsi
    rax = v9622;

    // 0x180513fd0: add rax, r9
    rax = v9655;

    // 0x180513fdb: add r10, qword ptr [rbp - 0x170]
    r10 = t99;

    // 0x180513ff4: imul rax, r14
    rax = v9705;

    // 0x18051400d: sub rax, rcx
    rax = v9707;

    // 0x180514021: sub rax, rsi
    rax = v9725;

    // 0x180514036: sub rax, r8
    rax = v9747;

    // 0x18051404a: sub rax, r9
    rax = v9769;

    // 0x18051405e: sub rax, r10
    rax = v9791;

    // 0x180514072: add rdx, rcx
    rdx = v9441;

    // 0x180514075: add rdx, rsi
    rdx = v9835;

    // 0x180514078: add rdx, r8
    rdx = v9843;

    // 0x18051407b: add rdx, r9
    rdx = v9851;

    // 0x18051407e: add rdx, r10
    rdx = v9859;

    // 0x180514081: add rdx, r11
    rdx = v9867;

    // 0x18051409c: pop rbp
    rbp = v2057;

    // 0x1809f738c: mov rbp, rsp
    rbp = v9914;

    // 0x1809f7396: mov r15, r12
    r15 = v8734;

    // 0x1809f7399: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1809f73a1: mov r8, qword ptr [r12 + 0x198]
    r8 = v9541;

    // 0x1809f73da: mov rax, rcx
    rax = v9938;

    // 0x1809f73dd: mov rdi, rcx
    rdi = v9938;

    // 0x1809f7421: mov r11, rdx
    r11 = v10054;

    // 0x1809f7491: mov rcx, qword ptr [r15 + 0xf0]
    rcx = v8414;

    // 0x1809f749f: movzx r8d, cl
    r8 = t100;

    // 0x1809f74ad: mov rdi, r8
    rdi = v10203;

    // 0x1809f74b0: mov r14, r8
    r14 = v10203;

    // 0x1809f74b3: xor rdi, rbx
    rdi = t101;

    // 0x1809f74b6: imul rdi, rbx
    rdi = t102;

    // 0x1809f74ba: mov rcx, rdi
    rcx = v10218;

    // 0x1809f74bd: shr rcx, 0x3c
    rcx = t103;

    // 0x1809f74c1: mov r8, rdi
    r8 = v10218;

    // 0x1809f74c4: shr r8, 0x20
    r8 = t104;

    // 0x1809f74c8: shr r8, cl
    r8 = t105;

    // 0x1809f74cb: xor r8, rdi
    r8 = t106;

    // 0x1809f74d8: mov r9, r14
    r9 = v10209;

    // 0x1809f74db: mov r13, r14
    r13 = v10209;

    // 0x1809f74de: xor r9, rdi
    r9 = t107;

    // 0x1809f74e1: imul r9, rdi
    r9 = t108;

    // 0x1809f74e5: mov rcx, r9
    rcx = v10267;

    // 0x1809f74e8: shr rcx, 0x3c
    rcx = t109;

    // 0x1809f74ec: mov r14, r9
    r14 = v10267;

    // 0x1809f74ef: shr r14, 0x20
    r14 = t110;

    // 0x1809f74f3: shr r14, cl
    r14 = t111;

    // 0x1809f74f6: xor r14, r9
    r14 = t112;

    // 0x1809f74f9: imul r14, rdi
    r14 = t113;

    // 0x1809f74fd: xor r11, qword ptr [r15 + 0x178]
    r11 = t114;

    // 0x1809f750f: imul rsi, r10
    rsi = v10035;

    // 0x1809f7513: imul rdx, r10
    rdx = v10083;

    // 0x1809f7517: imul rax, r10
    rax = v10121;

    // 0x1809f752d: imul r8, rbx
    r8 = t115;

    // 0x1809f7531: xor r8, r14
    r8 = t116;

    // 0x1809f7534: mov rax, qword ptr [r15 + 0x120]
    rax = v8726;

    // 0x1809f7554: sete bl
    rbx = t117;

    // 0x1809f7557: mov r11d, ebx
    r11 = t118;

    // 0x1809f756e: mov r9, r13
    r9 = v10258;

    // 0x1809f7571: xor r9, r8
    r9 = t119;

    // 0x1809f7574: imul r9, r8
    r9 = t120;

    // 0x1809f7578: mov rcx, r9
    rcx = v10459;

    // 0x1809f757b: shr rcx, 0x3c
    rcx = t121;

    // 0x1809f757f: mov r10, r9
    r10 = v10459;

    // 0x1809f7582: shr r10, 0x20
    r10 = t122;

    // 0x1809f7586: shr r10, cl
    r10 = t123;

    // 0x1809f7589: xor r10, r9
    r10 = t124;

    // 0x1809f758c: imul r10, r8
    r10 = t125;

    // 0x1809f7590: xor r10, r14
    r10 = t126;

    // 0x1809f75a6: sete bl
    rbx = t127;

    // 0x1809f75b9: mov r9, r13
    r9 = v10258;

    // 0x1809f75bc: xor r9, r8
    r9 = t128;

    // 0x1809f75bf: imul r9, r8
    r9 = t129;

    // 0x1809f75c3: mov rcx, r9
    rcx = v10554;

    // 0x1809f75c6: shr rcx, 0x3c
    rcx = t130;

    // 0x1809f75ca: mov r10, r9
    r10 = v10554;

    // 0x1809f75cd: shr r10, 0x20
    r10 = t131;

    // 0x1809f75d1: shr r10, cl
    r10 = t132;

    // 0x1809f75d4: xor r10, r9
    r10 = t133;

    // 0x1809f75d7: imul r10, r8
    r10 = t134;

    // 0x1809f75db: and bl, r11b
    rbx = t135;

    // 0x1809f75de: xor r10, r14
    r10 = t136;

    // 0x1809f75f1: sete r8b
    r8 = t137;

    // 0x1809f75f5: mov r14d, r8d
    r14 = t138;

    // 0x1809f7609: mov r10, rdi
    r10 = v10404;

    // 0x1809f760c: xor r10, r9
    r10 = v10637;

    // 0x1809f7613: mov rcx, r10
    rcx = v10648;

    // 0x1809f761a: mov r8, r10
    r8 = v10648;

    // 0x1809f7635: mov r10, rdi
    r10 = v10404;

    // 0x1809f7638: xor r10, r9
    r10 = v10688;

    // 0x1809f763f: mov rcx, r10
    rcx = v10699;

    // 0x1809f7646: mov r11, r10
    r11 = v10699;

    // 0x1809f7657: movzx ecx, bl
    rcx = t139;

    // 0x1809f765a: and ecx, r14d
    rcx = t140;

    // 0x1809f767f: mov r11, rdi
    r11 = v10404;

    // 0x1809f7682: xor r11, r9
    r11 = v10782;

    // 0x1809f7689: mov rcx, r11
    rcx = v10793;

    // 0x1809f7690: mov rbx, r11
    rbx = v10793;

    // 0x1809f76b9: or r9, r10
    r9 = v10771;

    // 0x1809f76c6: mov r11, rdi
    r11 = v10404;

    // 0x1809f76c9: xor r11, r10
    r11 = v10872;

    // 0x1809f76d0: mov rcx, r11
    rcx = v10883;

    // 0x1809f76d7: mov rbx, r11
    rbx = v10883;

    // 0x1809f76fe: or rcx, r9
    rcx = v10865;

    // 0x1809f770e: mov r10, rdi
    r10 = v10404;

    // 0x1809f7711: xor r10, r9
    r10 = v10959;

    // 0x1809f7718: mov rcx, r10
    rcx = v10970;

    // 0x1809f771f: mov r8, r10
    r8 = v10970;

    // 0x1809f7729: mov rcx, qword ptr [r15]
    rcx = v7178;

    // 0x1809f7733: mov rax, qword ptr [r15 + 8]
    rax = v2059;

    // 0x1809f773e: mov rcx, qword ptr [r15 + 0x38]
    rcx = v7438;

    // 0x1809f7749: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x1809f7754: mov rcx, qword ptr [r15 + 0x78]
    rcx = v7721;

    // 0x1809f775f: mov rcx, qword ptr [r15 + 0x80]
    rcx = v7990;

    // 0x1809f776d: mov rax, qword ptr [r15 + 0xa0]
    rax = v2055;

    // 0x1809f7778: mov rcx, qword ptr [r15 + 0xc8]
    rcx = v8252;

    // 0x1809f7794: mov rcx, qword ptr [r15 + 0x138]
    rcx = v8493;

    // 0x1809f77a2: mov rcx, qword ptr [r15 + 0x170]
    rcx = v8858;

    // 0x1809f77b0: mov rcx, qword ptr [r15 + 0x188]
    rcx = v9150;

    // 0x1809f77be: mov rcx, qword ptr [r15 + 0x180]
    rcx = v9142;

    // 0x1809f77e8: mov r9, rdi
    r9 = v10404;

    // 0x1809f77eb: xor r9, rsi
    r9 = v11188;

    // 0x1809f77f2: mov rcx, r9
    rcx = v11199;

    // 0x1809f77f9: mov r10, r9
    r10 = v11199;

    // 0x1809f7832: mov r10, rdi
    r10 = v10404;

    // 0x1809f7835: xor r10, rsi
    r10 = v11271;

    // 0x1809f783c: mov rcx, r10
    rcx = v11282;

    // 0x1809f7843: mov r11, r10
    r11 = v11282;

    // 0x1809f786e: xor rdi, rsi
    rdi = v11338;

    // 0x1809f7875: mov rcx, rdi
    rcx = v11347;

    // 0x1809f787c: mov r11, rdi
    r11 = v11347;

    // 0x1809f78cf: mov rdi, r12
    rdi = v11459;

    // 0x1809f78d2: xor rdi, rdx
    rdi = v11466;

    // 0x1809f78d9: mov rcx, rdi
    rcx = v11477;

    // 0x1809f78e0: mov r14, rdi
    r14 = v11477;

    // 0x1809f7903: mov rdi, r12
    rdi = v11459;

    // 0x1809f7906: xor rdi, rdx
    rdi = v11531;

    // 0x1809f790d: mov rcx, rdi
    rcx = v11542;

    // 0x1809f7914: mov r8, rdi
    r8 = v11542;

    // 0x1809f7927: or edx, dword ptr [rbp - 0x28]
    rdx = t140;

    // 0x1809f794f: mov r8, r12
    r8 = v11459;

    // 0x1809f7952: xor r8, rdi
    r8 = v11626;

    // 0x1809f7959: mov rcx, r8
    rcx = v11637;

    // 0x1809f7960: mov r10, r8
    r10 = v11637;

    // 0x1809f7990: mov r8, r12
    r8 = v11459;

    // 0x1809f7993: xor r8, rdi
    r8 = v11703;

    // 0x1809f799a: mov rcx, r8
    rcx = v11714;

    // 0x1809f79a1: mov r10, r8
    r10 = v11714;

    // 0x1809f79fc: or ecx, edx
    rcx = t140;

    // 0x1809f7a08: mov r15, qword ptr [rbp - 0x38]
    r15 = v9940;

    // 0x1809f7a0f: mov r9, qword ptr [rbp - 0x20]
    r9 = v10131;

    // 0x1809f7a23: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10169;

    // 0x1809f7a27: imul rdx, rcx
    rdx = t141;

    // 0x1809f7a2b: mov r8, qword ptr [rbp - 0x30]
    r8 = v10361;

    // 0x1809f7a2f: add rdx, r8
    rdx = t142;

    // 0x1809f7a32: mov r10, qword ptr [rbp - 0x40]
    r10 = v9989;

    // 0x1809f7a36: imul rdx, r10
    rdx = v11922;

    // 0x1809f7a3e: imul rax, rcx
    rax = t143;

    // 0x1809f7a42: add rax, r8
    rax = t144;

    // 0x1809f7a45: imul rax, r10
    rax = v11951;

    // 0x1809f7a7b: imul rax, rcx
    rax = t145;

    // 0x1809f7a7f: add rax, r8
    rax = t146;

    // 0x1809f7a82: imul rax, r10
    rax = v12027;

    // 0x1809f7af5: imul r10, rcx
    r10 = t147;

    // 0x1809f7b1e: imul rdx, rcx
    rdx = t148;

    // 0x1809f7b22: imul rbx, rcx
    rbx = t149;

    // 0x1809f7b26: add r10, r8
    r10 = t150;

    // 0x1809f7b29: add rdx, r8
    rdx = t151;

    // 0x1809f7b2c: mov r13, rdx
    r13 = v12212;

    // 0x1809f7b2f: add rbx, r8
    rbx = t152;

    // 0x1809f7b72: mov rdi, rax
    rdi = v12262;

    // 0x1809f7b7c: mov rcx, rdi
    rcx = v12281;

    // 0x1809f7b83: mov r8, rdi
    r8 = v12281;

    // 0x1809f7baf: mov rsi, rax
    rsi = v12262;

    // 0x1809f7bb9: mov rcx, rsi
    rcx = v12353;

    // 0x1809f7bc0: mov rdi, rsi
    rdi = v12353;

    // 0x1809f7bcd: mov r9, rdi
    r9 = v12382;

    // 0x1809f7bda: mov rdi, rax
    rdi = v12262;

    // 0x1809f7be4: mov rcx, rdi
    rcx = v12402;

    // 0x1809f7beb: mov r11, rdi
    r11 = v12402;

    // 0x1809f7c00: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9989;

    // 0x1809f7c04: imul r10, rcx
    r10 = v12204;

    // 0x1809f7c20: imul r13, rcx
    r13 = v12220;

    // 0x1809f7c37: imul rbx, rcx
    rbx = v12222;

    // 0x1809f7c42: mov rbx, rcx
    rbx = v12446;

    // 0x1809f7c7f: mov rdi, rax
    rdi = v12262;

    // 0x1809f7c89: mov rcx, rdi
    rcx = v12611;

    // 0x1809f7c90: mov r11, rdi
    r11 = v12611;

    // 0x1809f7cd6: mov rcx, rax
    rcx = v12712;

    // 0x1809f7cdd: mov r10, rax
    r10 = v12712;

    // 0x1809f7d14: mov r9, rax
    r9 = v12793;

    // 0x1809f7d28: mov rax, qword ptr [rbp - 0x80]
    rax = v10391;

    // 0x1809f7d2c: mov r10, rax
    r10 = v12815;

    // 0x1809f7d2f: xor r10, r8
    r10 = v12813;

    // 0x1809f7d36: mov rcx, r10
    rcx = v12826;

    // 0x1809f7d3d: mov rdx, r10
    rdx = v12826;

    // 0x1809f7d51: mov r11, rax
    r11 = v12815;

    // 0x1809f7d54: mov r13, rax
    r13 = v12815;

    // 0x1809f7d57: xor r11, rdi
    r11 = v12855;

    // 0x1809f7d5e: mov rcx, r11
    rcx = v12868;

    // 0x1809f7d65: mov rax, r11
    rax = v12868;

    // 0x1809f7d97: mov r8, r13
    r8 = v12859;

    // 0x1809f7d9a: xor r8, rdx
    r8 = v12935;

    // 0x1809f7da1: mov rcx, r8
    rcx = v12946;

    // 0x1809f7da8: mov r10, r8
    r10 = v12946;

    // 0x1809f7ddf: mov r8, r13
    r8 = v12859;

    // 0x1809f7de2: xor r8, rdi
    r8 = v13022;

    // 0x1809f7de9: mov rcx, r8
    rcx = v13033;

    // 0x1809f7df0: mov r10, r8
    r10 = v13033;

    // 0x1809f7e13: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11424;

    // 0x1809f7e21: mov r8, qword ptr [rbp - 0x60]
    r8 = v10344;

    // 0x1809f7e2d: mov r10, rdi
    r10 = v13110;

    // 0x1809f7e3a: mov r8, r13
    r8 = v12859;

    // 0x1809f7e3d: xor r8, rdi
    r8 = v13114;

    // 0x1809f7e44: mov rcx, r8
    rcx = v13125;

    // 0x1809f7e4b: mov r11, r8
    r11 = v13125;

    // 0x1809f7e55: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11077;

    // 0x1809f7e59: mov r13, qword ptr [rbp - 0x18]
    r13 = v11932;

    // 0x1809f7e65: mov r9, r10
    r9 = v13169;

    // 0x1809f7e7d: mov rax, r11
    rax = v13200;

    // 0x1809f7e80: sub rax, rsi
    rax = v13218;

    // 0x1809f7e9a: xor r12, rdx
    r12 = v13238;

    // 0x1809f7ea1: mov rcx, r12
    rcx = v13247;

    // 0x1809f7ea8: mov rax, r12
    rax = v13247;

    // 0x1809f7eb6: add r10, rsi
    r10 = v13002;

    // 0x1809f7ed9: sub r11, r10
    r11 = v13326;

    // 0x1809f7edc: imul r11, rcx
    r11 = v13328;

    // 0x1809f7ee0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11828;

    // 0x1809f7ee9: lea rdi, [r10 + r11]
    rdi = v13336;

    // 0x1809f7efa: imul r14, rcx
    r14 = v13353;

    // 0x1809f7efe: mov r8, rcx
    r8 = v13342;

    // 0x1809f7f08: sub rax, r10
    rax = v13299;

    // 0x1809f7f28: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10258;

    // 0x1809f7f2c: xor rsi, rax
    rsi = t153;

    // 0x1809f7f2f: imul rsi, rax
    rsi = t154;

    // 0x1809f7f33: mov rcx, rsi
    rcx = v13423;

    // 0x1809f7f36: shr rcx, 0x3c
    rcx = t155;

    // 0x1809f7f3a: mov rdx, rsi
    rdx = v13423;

    // 0x1809f7f3d: shr rdx, 0x20
    rdx = t156;

    // 0x1809f7f41: shr rdx, cl
    rdx = t157;

    // 0x1809f7f44: xor rdx, rsi
    rdx = t158;

    // 0x1809f7f47: imul rdx, rax
    rdx = t159;

    // 0x1809f7f4b: xor rdx, qword ptr [rbp - 0x70]
    rdx = t160;

    // 0x1809f7f5f: sub rdx, r10
    rdx = v13463;

    // 0x1809f7f62: sub rdx, r11
    rdx = t161;

    // 0x1809f7f65: sub rdx, r14
    rdx = t162;

    // 0x1809f7f68: sub rdx, r13
    rdx = v13515;

    // 0x1809f7f75: add r15, rdx
    r15 = t163;

    // 0x1809f7f82: mov r12, qword ptr [rbp - 0xc0]
    r12 = v11012;

    // 0x1809f7f89: mov rax, r12
    rax = v13543;

    // 0x1809f7f8c: xor rax, r9
    rax = t164;

    // 0x1809f7f8f: imul rax, r9
    rax = t165;

    // 0x1809f7f93: mov rcx, rax
    rcx = v13554;

    // 0x1809f7f96: shr rcx, 0x3c
    rcx = t166;

    // 0x1809f7f9a: mov rbx, rax
    rbx = v13554;

    // 0x1809f7f9d: shr rbx, 0x20
    rbx = t167;

    // 0x1809f7fa1: shr rbx, cl
    rbx = t168;

    // 0x1809f7fae: mov rdx, r12
    rdx = v13543;

    // 0x1809f7fb1: xor rdx, r8
    rdx = t169;

    // 0x1809f7fb4: imul rdx, r8
    rdx = t170;

    // 0x1809f7fb8: mov rcx, rdx
    rcx = v13594;

    // 0x1809f7fbb: shr rcx, 0x3c
    rcx = t171;

    // 0x1809f7fbf: mov rsi, rdx
    rsi = v13594;

    // 0x1809f7fc2: shr rsi, 0x20
    rsi = t172;

    // 0x1809f7fc6: shr rsi, cl
    rsi = t173;

    // 0x1809f7fc9: xor rbx, rax
    rbx = t174;

    // 0x1809f7fcc: imul rbx, r9
    rbx = t175;

    // 0x1809f7fd0: xor rsi, rdx
    rsi = t176;

    // 0x1809f7fd3: imul rsi, r8
    rsi = t177;

    // 0x1809f7fd7: mov rax, qword ptr [rbp - 0x28]
    rax = v10744;

    // 0x1809f7fdb: and eax, dword ptr [rbp - 0x40]
    rax = t178;

    // 0x1809f7fe2: imul r15, rax
    r15 = t179;

    // 0x1809f7fe6: xor rbx, rsi
    rbx = t180;

    // 0x1809f7ffd: mov rax, qword ptr [rbp - 0xb8]
    rax = v11959;

    // 0x1809f801b: mov rax, qword ptr [rbp - 0xb0]
    rax = v12035;

    // 0x1809f8035: mov rdx, r12
    rdx = v13543;

    // 0x1809f8038: xor rdx, rax
    rdx = t181;

    // 0x1809f803b: imul rdx, rax
    rdx = t182;

    // 0x1809f803f: mov rcx, rdx
    rcx = v13740;

    // 0x1809f8042: shr rcx, 0x3c
    rcx = t183;

    // 0x1809f8046: mov r8, rdx
    r8 = v13740;

    // 0x1809f8049: shr r8, 0x20
    r8 = t184;

    // 0x1809f804d: shr r8, cl
    r8 = t185;

    // 0x1809f805a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12465;

    // 0x1809f8061: mov rbx, qword ptr [rbp - 0x138]
    rbx = v12448;

    // 0x1809f806c: xor r8, rdx
    r8 = t186;

    // 0x1809f806f: imul r8, rax
    r8 = t187;

    // 0x1809f8073: xor r8, rsi
    r8 = t188;

    // 0x1809f8087: mov rax, r12
    rax = v13543;

    // 0x1809f8094: xor rax, r8
    rax = t189;

    // 0x1809f8097: imul rax, r8
    rax = t190;

    // 0x1809f809b: mov rcx, rax
    rcx = v13837;

    // 0x1809f809e: shr rcx, 0x3c
    rcx = t191;

    // 0x1809f80a2: mov rdx, rax
    rdx = v13837;

    // 0x1809f80a5: shr rdx, 0x20
    rdx = t192;

    // 0x1809f80a9: shr rdx, cl
    rdx = t193;

    // 0x1809f80ac: xor rdx, rax
    rdx = t194;

    // 0x1809f80af: imul rdx, r8
    rdx = t195;

    // 0x1809f80b3: xor rdx, rsi
    rdx = t196;

    // 0x1809f80c3: sete bl
    rbx = t197;

    // 0x1809f80d6: xor r12, r9
    r12 = t198;

    // 0x1809f80d9: imul r12, r9
    r12 = t199;

    // 0x1809f80dd: mov rcx, r12
    rcx = v13909;

    // 0x1809f80e0: shr rcx, 0x3c
    rcx = t200;

    // 0x1809f80e4: mov r8, r12
    r8 = v13909;

    // 0x1809f80e7: mov rdx, r12
    rdx = v13909;

    // 0x1809f80ea: shr r8, 0x20
    r8 = t201;

    // 0x1809f80ee: shr r8, cl
    r8 = t202;

    // 0x1809f80f1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12483;

    // 0x1809f80f8: mov r12b, byte ptr [rbp - 3]
    r12 = t203;

    // 0x1809f8107: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12312;

    // 0x1809f810b: mov r12, qword ptr [rbp - 0x140]
    r12 = v12519;

    // 0x1809f8116: xor r8, rdx
    r8 = t204;

    // 0x1809f8119: imul r8, r9
    r8 = t205;

    // 0x1809f811d: xor r8, rsi
    r8 = t206;

    // 0x1809f8127: mov rax, r8
    rax = v13976;

    // 0x1809f812a: sub rax, r10
    rax = v13994;

    // 0x1809f812d: sub rax, r11
    rax = t207;

    // 0x1809f8130: sub rax, r14
    rax = t208;

    // 0x1809f8133: sub rax, r13
    rax = v14012;

    // 0x1809f8136: sub rax, r15
    rax = t209;

    // 0x1809f8143: add rcx, rax
    rcx = t210;

    // 0x1809f8150: add rdi, r13
    rdi = v14054;

    // 0x1809f8153: add rdi, r15
    rdi = t211;

    // 0x1809f8160: add rdx, rdi
    rdx = t212;

    // 0x1809f8163: mov al, byte ptr [rbp - 0x60]
    rax = t213;

    // 0x1809f8166: and al, byte ptr [rbp - 0x70]
    rax = t214;

    // 0x1809f8169: and al, bl
    rax = t215;

    // 0x1809f816b: movzx eax, al
    rax = t216;

    // 0x1809f816e: and eax, dword ptr [rbp - 0x40]
    rax = t217;

    // 0x1809f8171: imul rcx, rax
    rcx = t218;

    // 0x1809f8175: mov rsi, rax
    rsi = v14109;

    // 0x1809f8178: add rdx, rcx
    rdx = t219;

    // 0x1809f817f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9959;

    // 0x1809f8189: mov rax, qword ptr [rbp - 0xd0]
    rax = v11996;

    // 0x1809f8190: mov rdx, qword ptr [rbp - 0x168]
    rdx = v11025;

    // 0x1809f8197: sub rax, rdx
    rax = t220;

    // 0x1809f819a: mov r9, qword ptr [rbp - 0x90]
    r9 = v9938;

    // 0x1809f81a1: add rax, r9
    rax = t221;

    // 0x1809f81a4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13648;

    // 0x1809f81a8: mov r10, rcx
    r10 = v14172;

    // 0x1809f81ab: or r10, rsi
    r10 = t222;

    // 0x1809f81b5: mov rbx, rsi
    rbx = v14120;

    // 0x1809f81bf: mov r8, qword ptr [rbp - 0x58]
    r8 = v13477;

    // 0x1809f81c3: mov r11, r8
    r11 = v14207;

    // 0x1809f81c6: or r11, r10
    r11 = v14176;

    // 0x1809f81c9: mov rsi, qword ptr [rbp - 0x118]
    rsi = v13308;

    // 0x1809f81d2: or rdi, r11
    rdi = v14211;

    // 0x1809f81d5: mov r13, r11
    r13 = v14211;

    // 0x1809f81e3: imul rax, rdi
    rax = t223;

    // 0x1809f81e7: add rax, rdx
    rax = t224;

    // 0x1809f820c: mov rax, qword ptr [rbp - 0x30]
    rax = v12587;

    // 0x1809f8217: mov rdx, qword ptr [rbp - 0x150]
    rdx = v12674;

    // 0x1809f821e: or rdx, qword ptr [rbp - 0x18]
    rdx = v14309;

    // 0x1809f8225: mov r15, r10
    r15 = v14292;

    // 0x1809f8228: mov rdx, qword ptr [rbp - 0x178]
    rdx = v11051;

    // 0x1809f822f: sub r15, rdx
    r15 = t225;

    // 0x1809f8232: imul r15, rax
    r15 = v14329;

    // 0x1809f8236: mov r14, rax
    r14 = v14318;

    // 0x1809f8239: mov r11, qword ptr [rbp - 0x68]
    r11 = v12465;

    // 0x1809f823d: sub r11, rdx
    r11 = t226;

    // 0x1809f8240: sub r11, r15
    r11 = t227;

    // 0x1809f824d: add r11, rax
    r11 = t228;

    // 0x1809f8250: mov rax, r11
    rax = v14363;

    // 0x1809f8253: imul rax, rsi
    rax = v14371;

    // 0x1809f8257: mov rdi, rsi
    rdi = v14218;

    // 0x1809f825a: add r15, rax
    r15 = t229;

    // 0x1809f825d: sub r11, rax
    r11 = t230;

    // 0x1809f8260: add rdx, r15
    rdx = t231;

    // 0x1809f8263: neg r15
    r15 = t232;

    // 0x1809f8266: mov rax, r15
    rax = v14403;

    // 0x1809f8269: mov r12, qword ptr [rbp - 0x98]
    r12 = v13342;

    // 0x1809f8270: imul rax, r12
    rax = v14411;

    // 0x1809f8274: add rdx, rax
    rdx = t233;

    // 0x1809f8277: sub r11, rax
    r11 = t234;

    // 0x1809f827a: sub r15, rax
    r15 = t235;

    // 0x1809f827d: or rcx, r8
    rcx = v14172;

    // 0x1809f8284: imul r11, rcx
    r11 = t236;

    // 0x1809f8288: add rdx, r11
    rdx = t237;

    // 0x1809f828b: sub r15, r11
    r15 = t238;

    // 0x1809f828e: imul r15, rbx
    r15 = t239;

    // 0x1809f8292: add r15, rdx
    r15 = t240;

    // 0x1809f829f: mov r8, qword ptr [rbp - 0x180]
    r8 = v11064;

    // 0x1809f82a6: mov rdx, r8
    rdx = v14495;

    // 0x1809f82a9: imul rdx, rax
    rdx = t241;

    // 0x1809f82ad: mov r11, qword ptr [rbp - 0xd8]
    r11 = v12166;

    // 0x1809f82b7: add r11, rdx
    r11 = t242;

    // 0x1809f82ba: lea rsi, [r10 + rdx]
    rsi = t243;

    // 0x1809f82be: imul rsi, r14
    rsi = v14521;

    // 0x1809f82c2: sub r11, rsi
    r11 = t244;

    // 0x1809f82cf: add r11, rdx
    r11 = t245;

    // 0x1809f82d2: mov rbx, r11
    rbx = v14537;

    // 0x1809f82df: imul rdx, r8
    rdx = t246;

    // 0x1809f82e6: imul rax, r8
    rax = t247;

    // 0x1809f82ea: add rdx, rsi
    rdx = t248;

    // 0x1809f82ed: sub rax, rsi
    rax = t249;

    // 0x1809f82f0: mov rsi, r11
    rsi = v14537;

    // 0x1809f82f3: imul rsi, rdi
    rsi = v14580;

    // 0x1809f82f7: add rdx, rsi
    rdx = t250;

    // 0x1809f82fa: sub rax, rsi
    rax = t251;

    // 0x1809f82fd: sub rbx, rsi
    rbx = t252;

    // 0x1809f8300: mov r11, r12
    r11 = v14413;

    // 0x1809f8303: imul rax, r12
    rax = v14594;

    // 0x1809f8307: add rdx, rax
    rdx = t253;

    // 0x1809f830a: sub rbx, rax
    rbx = t254;

    // 0x1809f830d: imul rbx, r13
    rbx = t255;

    // 0x1809f8311: add rbx, rdx
    rbx = t256;

    // 0x1809f831b: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10307;

    // 0x1809f8322: mov rcx, r8
    rcx = v14655;

    // 0x1809f8325: mov rax, qword ptr [rbp - 0x190]
    rax = v11090;

    // 0x1809f832c: sub rcx, rax
    rcx = t257;

    // 0x1809f832f: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14227;

    // 0x1809f8333: imul rcx, rbx
    rcx = t258;

    // 0x1809f8337: add rcx, rax
    rcx = t259;

    // 0x1809f833e: mov r13, qword ptr [rbp - 0x158]
    r13 = v11976;

    // 0x1809f8348: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v10188;

    // 0x1809f834f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11103;

    // 0x1809f8356: sub rsi, rdx
    rsi = t260;

    // 0x1809f8359: imul rsi, r14
    rsi = v14708;

    // 0x1809f8361: sub r13, rdx
    r13 = t261;

    // 0x1809f8364: sub r13, rsi
    r13 = t262;

    // 0x1809f8371: add r13, rax
    r13 = t263;

    // 0x1809f8374: add rsi, rdx
    rsi = t264;

    // 0x1809f8377: mov rax, qword ptr [rbp - 0x38]
    rax = v9940;

    // 0x1809f837f: and rdx, 0xffffffffffffff00
    rdx = t265;

    // 0x1809f8389: or rax, rdx
    rax = t266;

    // 0x1809f8396: imul rdx, rax
    rdx = t267;

    // 0x1809f839a: mov rax, r13
    rax = v14749;

    // 0x1809f839d: imul rax, rdi
    rax = v14804;

    // 0x1809f83a1: sub rdx, rsi
    rdx = t268;

    // 0x1809f83a4: add rsi, rax
    rsi = t269;

    // 0x1809f83a7: sub rdx, rax
    rdx = t270;

    // 0x1809f83aa: sub r13, rax
    r13 = t271;

    // 0x1809f83ad: imul rdx, r12
    rdx = v14826;

    // 0x1809f83b1: add rsi, rdx
    rsi = t272;

    // 0x1809f83b4: sub r13, rdx
    r13 = t273;

    // 0x1809f83b7: mov r9, qword ptr [rbp - 0xa8]
    r9 = v14211;

    // 0x1809f83be: imul r13, r9
    r13 = t274;

    // 0x1809f83c2: add r13, rsi
    r13 = t275;

    // 0x1809f83c5: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10391;

    // 0x1809f83c9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12312;

    // 0x1809f83cd: sub rcx, rsi
    rcx = v14878;

    // 0x1809f83d0: mov rax, rdi
    rax = v14377;

    // 0x1809f83d3: imul rax, rcx
    rax = v14880;

    // 0x1809f83e5: add rsi, rax
    rsi = v14890;

    // 0x1809f83ee: imul rdx, r12
    rdx = v14908;

    // 0x1809f83f8: imul rcx, r9
    rcx = v14862;

    // 0x1809f83fc: add rcx, rsi
    rcx = v14944;

    // 0x1809f8403: mov rax, r8
    rax = v14655;

    // 0x1809f8406: mov rcx, qword ptr [rbp - 0x198]
    rcx = v11116;

    // 0x1809f840d: sub rax, rcx
    rax = t276;

    // 0x1809f8410: imul rax, rbx
    rax = t277;

    // 0x1809f8414: add rax, rcx
    rax = t278;

    // 0x1809f8428: mov rax, qword ptr [rbp - 0x1a0]
    rax = v11129;

    // 0x1809f8448: add r10, r8
    r10 = v14292;

    // 0x1809f844b: imul r10, r14
    r10 = v15027;

    // 0x1809f8456: mov r9, qword ptr [rbp - 0xa0]
    r9 = v11424;

    // 0x1809f845d: lea rax, [r8 + r9]
    rax = v15050;

    // 0x1809f8465: imul rax, rdi
    rax = v15060;

    // 0x1809f8481: add r12, r8
    r12 = v15094;

    // 0x1809f850b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9940;

    // 0x1809f8518: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v9936;

    // 0x1809f851f: mov r9, qword ptr [rbp - 0x78]
    r9 = v14122;

    // 0x1809f8526: mov r9, qword ptr [rbp - 0xd0]
    r9 = v14262;

    // 0x1809f8535: mov r9, qword ptr [rbp - 0xd8]
    r9 = v14636;

    // 0x1809f8543: mov r9, qword ptr [rbp - 0x68]
    r9 = v14675;

    // 0x1809f8555: mov r9, qword ptr [rbp - 0x20]
    r9 = v14948;

    // 0x1809f8596: sub r8, r12
    r8 = v15094;

    // 0x1809f8599: add r8, rcx
    r8 = v15549;

    // 0x1809f85a1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v15073;

    // 0x1809f85a8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v15060;

    // 0x1809f85af: sub rdx, r12
    rdx = v15580;

    // 0x1809f85b2: sub rdx, r8
    rdx = v15588;

    // 0x1809f85bd: mov rax, qword ptr [rbp - 0x10]
    rax = v15035;

    // 0x1809f85c1: add rax, qword ptr [rbp - 0x90]
    rax = v15608;

    // 0x1809f85cb: add rax, r12
    rax = v15110;

    // 0x1809f85ce: add rax, r8
    rax = v15572;

    // 0x1809f85d1: add rax, rdx
    rax = v15604;

    // 0x1809f85d8: mov rax, qword ptr [rbp - 0x1b8]
    rax = v11155;

    // 0x1809f85df: mov rcx, qword ptr [rbp - 0x128]
    rcx = v12068;

    // 0x1809f85e6: sub rcx, rax
    rcx = v15663;

    // 0x1809f85e9: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v11142;

    // 0x1809f85f0: mov r13, qword ptr [rbp - 0x120]
    r13 = v12087;

    // 0x1809f85f7: sbb r13, r11
    r13 = v15675;

    // 0x1809f85fa: mov r8, r13
    r8 = v15677;

    // 0x1809f85fd: mov r12, qword ptr [rbp - 0x118]
    r12 = v13308;

    // 0x1809f8608: mov r9, rcx
    r9 = v15665;

    // 0x1809f860b: mov r15, rcx
    r15 = v15665;

    // 0x1809f8612: mov rsi, r9
    rsi = v15697;

    // 0x1809f8615: add rsi, rax
    rsi = v15661;

    // 0x1809f8618: mov rdi, r8
    rdi = v15689;

    // 0x1809f861e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v14983;

    // 0x1809f8647: add rdx, rcx
    rdx = v15736;

    // 0x1809f864e: add r11, rdx
    r11 = v15747;

    // 0x1809f8651: sub rax, r9
    rax = v15742;

    // 0x1809f8654: sbb r11, r8
    r11 = v15759;

    // 0x1809f8671: mov r10, qword ptr [rbp - 0x40]
    r10 = v9989;

    // 0x1809f8680: add rsi, rax
    rsi = v15830;

    // 0x1809f8686: mov dl, byte ptr [rbp - 0xb8]
    rdx = t279;

    // 0x1809f868c: and dl, byte ptr [rbp - 0x60]
    rdx = t280;

    // 0x1809f868f: and dl, byte ptr [rbp - 0x70]
    rdx = t281;

    // 0x1809f8692: movzx edx, dl
    rdx = t282;

    // 0x1809f8695: and edx, r10d
    rdx = t283;

    // 0x1809f8698: mov ebx, dword ptr [rbp - 0xf0]
    rbx = t284;

    // 0x1809f869e: and ebx, r10d
    rbx = t285;

    // 0x1809f86a1: mov r10d, dword ptr [rbp - 0xf4]
    r10 = t286;

    // 0x1809f86a8: and r10d, dword ptr [rbp - 0xec]
    r10 = t287;

    // 0x1809f86af: and r10d, ebx
    r10 = t288;

    // 0x1809f86b2: or r10d, edx
    r10 = t289;

    // 0x1809f86bb: or ecx, r10d
    rcx = t289;

    // 0x1809f86be: sub r15, r9
    r15 = v15695;

    // 0x1809f86c1: mov rdx, r13
    rdx = v15677;

    // 0x1809f86c4: sbb rdx, r8
    rdx = v15945;

    // 0x1809f86c7: mov r8, qword ptr [rbp - 0x10]
    r8 = v15642;

    // 0x1809f86d2: sub r15, rax
    r15 = v15937;

    // 0x1809f86d5: sbb rdx, r11
    rdx = v15947;

    // 0x1809f86dc: mov r8, rdx
    r8 = v15984;

    // 0x1809f86df: mov rax, rcx
    rax = v15930;

    // 0x1809f86e5: or rdx, r8
    rdx = v15988;

    // 0x1809f86e8: add rax, rsi
    rax = v15834;

    // 0x1809f870a: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v11038;

    // 0x1809f8721: mov rdi, qword ptr [rbp - 0x130]
    rdi = v10999;

    // 0x1809f8728: mov rax, rdi
    rax = v16071;

    // 0x1809f872e: mov rdx, rax
    rdx = v16075;

    // 0x1809f8731: mov r8, qword ptr [rbp - 0x188]
    r8 = v12536;

    // 0x1809f873e: imul rcx, qword ptr [rbp - 0x30]
    rcx = v16095;

    // 0x1809f8756: mov r9, qword ptr [rbp - 0x98]
    r9 = v13342;

    // 0x1809f875d: imul rsi, r9
    rsi = v16117;

    // 0x1809f8761: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v13976;

    // 0x1809f8768: sub rdx, rcx
    rdx = t290;

    // 0x1809f876b: sub rdx, rsi
    rdx = t291;

    // 0x1809f876e: mov r8, rdx
    r8 = v16149;

    // 0x1809f877b: add rdx, r8
    rdx = t292;

    // 0x1809f8791: mov r11, qword ptr [rbp - 0xb0]
    r11 = v14120;

    // 0x1809f8798: imul rdx, r11
    rdx = t293;

    // 0x1809f879c: add rsi, rdx
    rsi = t294;

    // 0x1809f87b7: mov r8, qword ptr [rbp - 0x18]
    r8 = v13169;

    // 0x1809f87bf: sub rax, rcx
    rax = v16075;

    // 0x1809f87d2: add rcx, rdi
    rcx = v16071;

    // 0x1809f87e5: imul rdx, r9
    rdx = v16254;

    // 0x1809f8811: mov rcx, qword ptr [rbp - 0x170]
    rcx = v12793;

    // 0x1809f8834: add rcx, rsi
    rcx = v16346;

    // 0x1809f883b: sub rsi, rcx
    rsi = v16342;

    // 0x1809f8848: lea rdi, [rsi + rdx]
    rdi = v16368;

    // 0x1809f884c: imul rdi, r12
    rdi = v16370;

    // 0x1809f8860: imul r8, r9
    r8 = v16386;

    // 0x1809f886a: imul rdx, qword ptr [rbp - 0x28]
    rdx = t295;

    // 0x1809f886f: sub rsi, rdx
    rsi = t296;

    // 0x1809f887c: add r9, rsi
    r9 = t297;

    // 0x1809f887f: imul r9, r11
    r9 = t298;

    // 0x1809f8883: add rax, r10
    rax = v16051;

    // 0x1809f8886: add rax, rcx
    rax = v16440;

    // 0x1809f888f: add rax, rdx
    rax = t299;

    // 0x1809f8892: add rax, r9
    rax = t300;

    // 0x1809f889f: add rcx, rax
    rcx = t301;

    // 0x1809f88a2: add rcx, qword ptr [rbp - 0x78]
    rcx = t302;

    // 0x1809f88a6: mov r12, r14
    r12 = v15381;

    // 0x1809f88b0: pop rbp
    rbp = v9909;

    // 0x1803e86d6: mov rsp, r12
    rsp = v16506;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15396;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14485;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15420;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8139;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8188;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15433;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14868;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15457;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15721;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15955;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9287;

    // 0x180019c50: mov r15, r8
    r15 = v16540;

    // 0x180019c53: mov rbp, rdx
    rbp = v16550;

    // 0x180019c56: mov rsi, rcx
    rsi = v16548;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v13950;

    // 0x180019c6b: mov rdi, r9
    rdi = v16562;

    // 0x180019c6e: imul rdi, rdx
    rdi = t303;

    // 0x180019c72: mov r8, rdi
    r8 = v16728;

    // 0x180019c75: shr r8, 0x20
    r8 = t304;

    // 0x180019c79: mov rcx, rdi
    rcx = v16728;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t305;

    // 0x180019c80: shr r8, cl
    r8 = t306;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c90: mov rax, qword ptr [r15 + 0x10]
    rax = v13773;

    // 0x180019c94: mov rcx, rax
    rcx = v16767;

    // 0x180019c97: sub rcx, r12
    rcx = v16769;

    // 0x180019ca3: xor rdi, r8
    rdi = t307;

    // 0x180019ca6: imul rdi, rdx
    rdi = t308;

    // 0x180019caa: xor rdi, r9
    rdi = t309;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v16765;

    // 0x180019cb8: sub rcx, r13
    rcx = v16819;

    // 0x180019cc4: sub rax, r13
    rax = v16767;

    // 0x180019cd1: imul rcx, rdi
    rcx = t310;

    // 0x180019cdf: xor r15, rcx
    r15 = t311;

    // 0x180019ce7: mov rbp, rax
    rbp = v16842;

    // 0x180019cea: mov ecx, r15d
    rcx = t312;

    // 0x180019cfa: imul rcx, rdi
    rcx = t313;

    // 0x180019d08: xor rdx, rcx
    rdx = t314;

    // 0x180019d0b: mov rcx, rdx
    rcx = v16896;

    // 0x180019d0e: xor rcx, rbp
    rcx = v16903;

    // 0x180019d11: add rbp, rax
    rbp = v16842;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v16840;

    // 0x180019d23: cmova rbp, rdx
    rbp = t315;

    // 0x180019d31: imul rax, rdi
    rax = t316;

    // 0x180019d44: xor rcx, r9
    rcx = t317;

    // 0x180019d47: xor rcx, rax
    rcx = t318;

    // 0x180019d54: imul rax, rdi
    rax = t319;

    // 0x180019d5f: sub r8, rax
    r8 = t320;

    // 0x180019d62: mov rdx, rbp
    rdx = v16949;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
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
    *(uint8_t*)0x7fff001fee7f = t328;
    *(uint8_t*)0x7fff001fee7e = t329;
    *(uint8_t*)0x7fff001fee7d = t330;
    *(uint8_t*)0x7fff001fee7c = t331;
    *(uint8_t*)0x7fff001fee7b = t332;
    *(uint8_t*)0x7fff001fee7a = t333;
    *(uint8_t*)0x7fff001fee79 = t334;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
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
    *(uint8_t*)0x7fff001feebf = t342;
    *(uint8_t*)0x7fff001feebe = t343;
    *(uint8_t*)0x7fff001feebd = t344;
    *(uint8_t*)0x7fff001feebc = t345;
    *(uint8_t*)0x7fff001feebb = t346;
    *(uint8_t*)0x7fff001feeba = t347;
    *(uint8_t*)0x7fff001feeb9 = t348;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t349;
    *(uint8_t*)0x7fff001feec6 = t350;
    *(uint8_t*)0x7fff001feec5 = t351;
    *(uint8_t*)0x7fff001feec4 = t352;
    *(uint8_t*)0x7fff001feec3 = t353;
    *(uint8_t*)0x7fff001feec2 = t354;
    *(uint8_t*)0x7fff001feec1 = t355;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t356;
    *(uint8_t*)0x7fff001feee6 = t357;
    *(uint8_t*)0x7fff001feee5 = t358;
    *(uint8_t*)0x7fff001feee4 = t359;
    *(uint8_t*)0x7fff001feee3 = t360;
    *(uint8_t*)0x7fff001feee2 = t361;
    *(uint8_t*)0x7fff001feee1 = t362;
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
    *(uint8_t*)0x7fff001feeff = t363;
    *(uint8_t*)0x7fff001feefe = t364;
    *(uint8_t*)0x7fff001feefd = t365;
    *(uint8_t*)0x7fff001feefc = t366;
    *(uint8_t*)0x7fff001feefb = t367;
    *(uint8_t*)0x7fff001feefa = t368;
    *(uint8_t*)0x7fff001feef9 = t369;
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
    *(uint8_t*)0x7fff001fef0f = t370;
    *(uint8_t*)0x7fff001fef0e = t371;
    *(uint8_t*)0x7fff001fef0d = t372;
    *(uint8_t*)0x7fff001fef0c = t373;
    *(uint8_t*)0x7fff001fef0b = t374;
    *(uint8_t*)0x7fff001fef0a = t375;
    *(uint8_t*)0x7fff001fef09 = t376;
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
    *(uint8_t*)0x7fff001fef37 = t377;
    *(uint8_t*)0x7fff001fef36 = t378;
    *(uint8_t*)0x7fff001fef35 = t379;
    *(uint8_t*)0x7fff001fef34 = t380;
    *(uint8_t*)0x7fff001fef33 = t381;
    *(uint8_t*)0x7fff001fef32 = t382;
    *(uint8_t*)0x7fff001fef31 = t383;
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
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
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
    *(uint8_t*)0x7fff001fef7f = t391;
    *(uint8_t*)0x7fff001fef7e = t392;
    *(uint8_t*)0x7fff001fef7d = t393;
    *(uint8_t*)0x7fff001fef7c = t394;
    *(uint8_t*)0x7fff001fef7b = t395;
    *(uint8_t*)0x7fff001fef7a = t396;
    *(uint8_t*)0x7fff001fef79 = t397;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t398;
    *(uint8_t*)0x7fff001fefbe = t399;
    *(uint8_t*)0x7fff001fefbd = t400;
    *(uint8_t*)0x7fff001fefbc = t401;
    *(uint8_t*)0x7fff001fefbb = t402;
    *(uint8_t*)0x7fff001fefba = t403;
    *(uint8_t*)0x7fff001fefb9 = t404;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e0342: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fa297a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fa298b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18051294f: push rbp
    *(uint8_t*)0x7fff001fee37 = t398;
    *(uint8_t*)0x7fff001fee36 = t399;
    *(uint8_t*)0x7fff001fee35 = t400;
    *(uint8_t*)0x7fff001fee34 = t401;
    *(uint8_t*)0x7fff001fee33 = t402;
    *(uint8_t*)0x7fff001fee32 = t403;
    *(uint8_t*)0x7fff001fee31 = t404;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180512976: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xffab197c7fdc7e85;

    // 0x18051297c: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2813;

    // 0x18051298f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xffab197c7fdc7e86;

    // 0x18051299f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1805129a9: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2843;

    // 0x1805129be: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v2887;

    // 0x1805129d4: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2914;

    // 0x1805129df: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v2933;

    // 0x180512a7d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede3 = 0xe;
    *(uint8_t*)0x7fff001fede2 = 0x62;
    *(uint8_t*)0x7fff001fede1 = 0x82;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x180512a84: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3120;

    // 0x180512a98: mov qword ptr [rbp - 0x130], r13
    *(uint64_t*)0x7fff001fed00 = v3140;

    // 0x180512ab4: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3168;

    // 0x180512aea: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3226;

    // 0x180512b01: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v3054;

    // 0x180512b2d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3201;

    // 0x180512b43: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v3339;

    // 0x180512b66: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x6d;
    *(uint8_t*)0x7fff001fed2e = 0x74;
    *(uint8_t*)0x7fff001fed2d = 0xe7;
    *(uint8_t*)0x7fff001fed2c = 0x95;
    *(uint8_t*)0x7fff001fed2b = 0xcb;
    *(uint8_t*)0x7fff001fed2a = 0x80;
    *(uint8_t*)0x7fff001fed29 = 0xa6;
    *(uint64_t*)0x7fff001fed28 = v3372;

    // 0x180512b72: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t405;
    *(uint8_t*)0x7fff001fee16 = t406;
    *(uint8_t*)0x7fff001fee15 = t407;
    *(uint8_t*)0x7fff001fee14 = t408;
    *(uint8_t*)0x7fff001fee13 = t409;
    *(uint8_t*)0x7fff001fee12 = t410;
    *(uint8_t*)0x7fff001fee11 = t411;
    *(uint64_t*)0x7fff001fee10 = v3385;

    // 0x180512b7b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t412;
    *(uint8_t*)0x7fff001fed16 = t413;
    *(uint8_t*)0x7fff001fed15 = t414;
    *(uint8_t*)0x7fff001fed14 = t415;
    *(uint8_t*)0x7fff001fed13 = t416;
    *(uint8_t*)0x7fff001fed12 = t417;
    *(uint8_t*)0x7fff001fed11 = t418;
    *(uint64_t*)0x7fff001fed10 = v3398;

    // 0x180512b87: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3411;

    // 0x180512b93: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t419;
    *(uint8_t*)0x7fff001fed0e = t420;
    *(uint8_t*)0x7fff001fed0d = t421;
    *(uint8_t*)0x7fff001fed0c = t422;
    *(uint8_t*)0x7fff001fed0b = t423;
    *(uint8_t*)0x7fff001fed0a = t424;
    *(uint8_t*)0x7fff001fed09 = t425;
    *(uint64_t*)0x7fff001fed08 = v3424;

    // 0x180512ba2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t426;
    *(uint8_t*)0x7fff001fecfe = t427;
    *(uint8_t*)0x7fff001fecfd = t428;
    *(uint8_t*)0x7fff001fecfc = t429;
    *(uint8_t*)0x7fff001fecfb = t430;
    *(uint8_t*)0x7fff001fecfa = t431;
    *(uint8_t*)0x7fff001fecf9 = t432;
    *(uint64_t*)0x7fff001fecf8 = v3437;

    // 0x180512bb1: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3450;

    // 0x180512bc0: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t433;
    *(uint8_t*)0x7fff001fece6 = t434;
    *(uint8_t*)0x7fff001fece5 = t435;
    *(uint8_t*)0x7fff001fece4 = t436;
    *(uint8_t*)0x7fff001fece3 = t437;
    *(uint8_t*)0x7fff001fece2 = t438;
    *(uint8_t*)0x7fff001fece1 = t439;
    *(uint64_t*)0x7fff001fece0 = v3463;

    // 0x180512bcf: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t440;
    *(uint8_t*)0x7fff001fecde = t441;
    *(uint8_t*)0x7fff001fecdd = t442;
    *(uint8_t*)0x7fff001fecdc = t443;
    *(uint8_t*)0x7fff001fecdb = t444;
    *(uint8_t*)0x7fff001fecda = t445;
    *(uint8_t*)0x7fff001fecd9 = t446;
    *(uint64_t*)0x7fff001fecd8 = v3476;

    // 0x180512bde: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t447;
    *(uint8_t*)0x7fff001fed86 = t448;
    *(uint8_t*)0x7fff001fed85 = t449;
    *(uint8_t*)0x7fff001fed84 = t450;
    *(uint8_t*)0x7fff001fed83 = t451;
    *(uint8_t*)0x7fff001fed82 = t452;
    *(uint8_t*)0x7fff001fed81 = t453;
    *(uint64_t*)0x7fff001fed80 = v3489;

    // 0x180512bed: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t454;
    *(uint8_t*)0x7fff001fed36 = t455;
    *(uint8_t*)0x7fff001fed35 = t456;
    *(uint8_t*)0x7fff001fed34 = t457;
    *(uint8_t*)0x7fff001fed33 = t458;
    *(uint8_t*)0x7fff001fed32 = t459;
    *(uint8_t*)0x7fff001fed31 = t460;
    *(uint64_t*)0x7fff001fed30 = v3502;

    // 0x180512bfc: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t461;
    *(uint8_t*)0x7fff001fed3e = t462;
    *(uint8_t*)0x7fff001fed3d = t463;
    *(uint8_t*)0x7fff001fed3c = t464;
    *(uint8_t*)0x7fff001fed3b = t465;
    *(uint8_t*)0x7fff001fed3a = t466;
    *(uint8_t*)0x7fff001fed39 = t467;
    *(uint64_t*)0x7fff001fed38 = v3515;

    // 0x180512c0b: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3528;

    // 0x180512c1a: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3541;

    // 0x180512c29: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3554;

    // 0x180512c34: movups xmmword ptr [r9 + rcx], xmm0
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x0;
    *(uint8_t*)0x60000000040c = 0x0;
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x0;
    *(uint8_t*)0x600000000409 = 0x0;
    *(uint8_t*)0x600000000408 = 0x0;
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x0;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint128_t*)0x600000000400 = 0x0;

    // 0x180512c69: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x600000000417 = 0x0;
    *(uint8_t*)0x600000000416 = 0x0;
    *(uint8_t*)0x600000000415 = 0x0;
    *(uint8_t*)0x600000000414 = 0x0;
    *(uint8_t*)0x600000000413 = 0x0;
    *(uint8_t*)0x600000000412 = 0x0;
    *(uint8_t*)0x600000000411 = 0x0;
    *(uint64_t*)0x600000000410 = v3140;

    // 0x180512c83: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180512c89: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v3676;

    // 0x180512d2b: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3693;

    // 0x180512d66: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3938;

    // 0x180512d87: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180512dac: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xf09540eaa7a7e290;

    // 0x180512de3: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v4028;

    // 0x180512ded: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4094;

    // 0x180512dfe: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x54bd441c67cad316;

    // 0x180512e05: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4130;

    // 0x180512e1d: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t468;
    *(uint8_t*)0x7fff001fedf6 = t469;
    *(uint8_t*)0x7fff001fedf5 = t470;
    *(uint8_t*)0x7fff001fedf4 = t471;
    *(uint8_t*)0x7fff001fedf3 = t472;
    *(uint8_t*)0x7fff001fedf2 = t473;
    *(uint8_t*)0x7fff001fedf1 = t474;
    *(uint64_t*)0x7fff001fedf0 = v4164;

    // 0x180512ec2: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4362;

    // 0x180512edb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4397;

    // 0x180512f39: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v4498;

    // 0x180512faf: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v4630;

    // 0x180512fd1: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4663;

    // 0x180512ffe: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4718;

    // 0x180513031: movups xmmword ptr [rcx + r9], xmm0
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x180513052: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4826;

    // 0x180513089: mov qword ptr [rcx + r10], r15
    *(uint64_t*)0x7fff001fec70 = v4881;

    // 0x1805130ab: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4928;

    // 0x1805130f3: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t475;
    *(uint8_t*)0x7fff001fecc6 = t476;
    *(uint8_t*)0x7fff001fecc5 = t477;
    *(uint8_t*)0x7fff001fecc4 = t478;
    *(uint8_t*)0x7fff001fecc3 = t479;
    *(uint8_t*)0x7fff001fecc2 = t480;
    *(uint8_t*)0x7fff001fecc1 = t481;
    *(uint64_t*)0x7fff001fecc0 = v5017;

    // 0x180513113: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5063;

    // 0x1805131e3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5301;

    // 0x180513230: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x577ccf93b8834a8e;

    // 0x180513244: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5410;

    // 0x18051327a: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v5481;

    // 0x180513287: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5318;

    // 0x18051329f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5538;

    // 0x1805132c7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5584;

    // 0x1805132cf: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5597;

    // 0x1805132e3: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5622;

    // 0x18051334c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbfc33aaae6b6028c;

    // 0x18051338e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x681a67cc7d2b119b;

    // 0x1805133d0: mov qword ptr [rcx + r10], r15
    *(uint64_t*)0x7fff001fec70 = v5884;

    // 0x1805133eb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3d59b7dd9efcd742;

    // 0x180513432: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v5004;

    // 0x18051343e: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180513446: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18051347f: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18051348b: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18051349d: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805134db: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805134e3: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805134ec: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18051355a: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v6278;

    // 0x1805135e4: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6643;

    // 0x18051361a: cmp r8w, cx
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x18051364b: cmp r13d, 0x201
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x180513662: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x180513679: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x1d;

    // 0x18051368f: cmp cx, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805136a0: test ecx, 0x7e1
    *(bytes<0>*)<sym> = 0x7e0;

    // 0x1805136bb: cmp di, r9w
    *(bytes<0>*)<sym> = 0xffe0;

    // 0x1805136cd: cmp r13w, 0x1f
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1805136dc: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x20;

    // 0x180513711: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180513725: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7144;

    // 0x18051372f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7170;

    // 0x18051376b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7234;

    // 0x18051376f: movzx ecx, cl
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x18051377f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7265;

    // 0x1805137ac: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xffffffffffff0040;

    // 0x1805137bf: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x1805137fc: mov qword ptr [rax], r14
    *(uint64_t*)0x7fff001fee40 = v7178;

    // 0x1805137ff: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t484;
    *(uint8_t*)0x7fff001fee7e = t485;
    *(uint8_t*)0x7fff001fee7d = t486;
    *(uint8_t*)0x7fff001fee7c = t487;
    *(uint8_t*)0x7fff001fee7b = t488;
    *(uint8_t*)0x7fff001fee7a = t489;
    *(uint8_t*)0x7fff001fee79 = t490;
    *(uint64_t*)0x7fff001fee78 = v7438;

    // 0x180513888: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7613;

    // 0x1805138cd: mov qword ptr [rax + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t491;
    *(uint8_t*)0x7fff001feebe = t492;
    *(uint8_t*)0x7fff001feebd = t493;
    *(uint8_t*)0x7fff001feebc = t494;
    *(uint8_t*)0x7fff001feebb = t495;
    *(uint8_t*)0x7fff001feeba = t496;
    *(uint8_t*)0x7fff001feeb9 = t497;
    *(uint64_t*)0x7fff001feeb8 = v7721;

    // 0x1805139a7: mov qword ptr [rax + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t498;
    *(uint8_t*)0x7fff001feec6 = t499;
    *(uint8_t*)0x7fff001feec5 = t500;
    *(uint8_t*)0x7fff001feec4 = t501;
    *(uint8_t*)0x7fff001feec3 = t502;
    *(uint8_t*)0x7fff001feec2 = t503;
    *(uint8_t*)0x7fff001feec1 = t504;
    *(uint64_t*)0x7fff001feec0 = v7990;

    // 0x180513a36: mov qword ptr [rax + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8139;

    // 0x180513a66: mov qword ptr [rax + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t505;
    *(uint8_t*)0x7fff001feefe = t506;
    *(uint8_t*)0x7fff001feefd = t507;
    *(uint8_t*)0x7fff001feefc = t508;
    *(uint8_t*)0x7fff001feefb = t509;
    *(uint8_t*)0x7fff001feefa = t510;
    *(uint8_t*)0x7fff001feef9 = t511;
    *(uint64_t*)0x7fff001feef8 = v8188;

    // 0x180513aa1: mov qword ptr [rax + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t512;
    *(uint8_t*)0x7fff001fef0e = t513;
    *(uint8_t*)0x7fff001fef0d = t514;
    *(uint8_t*)0x7fff001fef0c = t515;
    *(uint8_t*)0x7fff001fef0b = t516;
    *(uint8_t*)0x7fff001fef0a = t517;
    *(uint8_t*)0x7fff001fef09 = t518;
    *(uint64_t*)0x7fff001fef08 = v8252;

    // 0x180513b4a: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t519;
    *(uint8_t*)0x7fff001fef36 = t520;
    *(uint8_t*)0x7fff001fef35 = t521;
    *(uint8_t*)0x7fff001fef34 = t522;
    *(uint8_t*)0x7fff001fef33 = t523;
    *(uint8_t*)0x7fff001fef32 = t524;
    *(uint8_t*)0x7fff001fef31 = t525;
    *(uint64_t*)0x7fff001fef30 = v8414;

    // 0x180513c66: mov qword ptr [r12 + 0x120], r8
    *(uint64_t*)0x7fff001fef60 = v8726;

    // 0x180513c6e: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t526;
    *(uint8_t*)0x7fff001fef7e = t527;
    *(uint8_t*)0x7fff001fef7d = t528;
    *(uint8_t*)0x7fff001fef7c = t529;
    *(uint8_t*)0x7fff001fef7b = t530;
    *(uint8_t*)0x7fff001fef7a = t531;
    *(uint8_t*)0x7fff001fef79 = t532;
    *(uint64_t*)0x7fff001fef78 = v8493;

    // 0x180513ccf: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8858;

    // 0x180513ddc: mov qword ptr [r12 + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v9142;

    // 0x180513de4: mov qword ptr [r12 + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v9150;

    // 0x180513e64: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v9287;

    // 0x180513f58: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9541;

    // 0x180513fb7: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9634;

    // 0x180513fd3: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9667;

    // 0x180513fe2: mov qword ptr [r12 + 0x1b0], r10
    *(uint8_t*)0x7fff001feff7 = t533;
    *(uint8_t*)0x7fff001feff6 = t534;
    *(uint8_t*)0x7fff001feff5 = t535;
    *(uint8_t*)0x7fff001feff4 = t536;
    *(uint8_t*)0x7fff001feff3 = t537;
    *(uint8_t*)0x7fff001feff2 = t538;
    *(uint8_t*)0x7fff001feff1 = t539;
    *(uint64_t*)0x7fff001feff0 = v9686;

    // 0x1809f738b: push rbp
    *(uint8_t*)0x7fff001fee37 = t540;
    *(uint8_t*)0x7fff001fee36 = t541;
    *(uint8_t*)0x7fff001fee35 = t542;
    *(uint8_t*)0x7fff001fee34 = t543;
    *(uint8_t*)0x7fff001fee33 = t544;
    *(uint8_t*)0x7fff001fee32 = t545;
    *(uint8_t*)0x7fff001fee31 = t546;
    *(uint64_t*)0x7fff001fee30 = v9909;

    // 0x1809f73b5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x69929cfa80b716ab;

    // 0x1809f73bb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9959;

    // 0x1809f73cc: cmp r8, rax
    *(bytes<0>*)<sym> = 0x69929cfa80b716ac;

    // 0x1809f73e0: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9938;

    // 0x1809f744e: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xf7;
    *(uint8_t*)0x7fff001fedfe = 0xf8;
    *(uint8_t*)0x7fff001fedfd = 0x10;
    *(uint8_t*)0x7fff001fedfc = 0xbf;
    *(uint8_t*)0x7fff001fedfb = 0xfb;
    *(uint8_t*)0x7fff001fedfa = 0xe6;
    *(uint8_t*)0x7fff001fedf9 = 0x1c;
    *(uint64_t*)0x7fff001fedf8 = v9940;

    // 0x1809f746c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v10131;

    // 0x1809f748d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10169;

    // 0x1809f7498: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t547;
    *(uint8_t*)0x7fff001fec86 = t548;
    *(uint8_t*)0x7fff001fec85 = t549;
    *(uint8_t*)0x7fff001fec84 = t550;
    *(uint8_t*)0x7fff001fec83 = t551;
    *(uint8_t*)0x7fff001fec82 = t552;
    *(uint8_t*)0x7fff001fec81 = t553;
    *(uint64_t*)0x7fff001fec80 = v10188;

    // 0x1809f749f: movzx r8d, cl
    *(bytes<0>*)<sym> = t554;
    *(bytes<0>*)<sym> = t555;

    // 0x1809f7504: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t556;
    *(uint8_t*)0x7fff001fed56 = t557;
    *(uint8_t*)0x7fff001fed55 = t558;
    *(uint8_t*)0x7fff001fed54 = t559;
    *(uint8_t*)0x7fff001fed53 = t560;
    *(uint8_t*)0x7fff001fed52 = t561;
    *(uint8_t*)0x7fff001fed51 = t562;
    *(uint64_t*)0x7fff001fed50 = v10307;

    // 0x1809f750b: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9989;

    // 0x1809f751b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3;
    *(uint64_t*)0x7fff001fedd0 = v10344;

    // 0x1809f7529: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v10361;

    // 0x1809f753b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10391;

    // 0x1809f7551: cmp r8, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x1809f7557: mov r11d, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x1809f755a: mov dword ptr [rbp - 0xf0], ebx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = t564;

    // 0x1809f756a: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t565;
    *(uint8_t*)0x7fff001fedbe = t566;
    *(uint8_t*)0x7fff001fedbd = t567;
    *(uint8_t*)0x7fff001fedbc = t568;
    *(uint8_t*)0x7fff001fedbb = t569;
    *(uint8_t*)0x7fff001fedba = t570;
    *(uint8_t*)0x7fff001fedb9 = t571;
    *(uint64_t*)0x7fff001fedb8 = v10258;

    // 0x1809f7593: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t572;
    *(uint8_t*)0x7fff001fedc6 = t573;
    *(uint8_t*)0x7fff001fedc5 = t574;
    *(uint8_t*)0x7fff001fedc4 = t575;
    *(uint8_t*)0x7fff001fedc3 = t576;
    *(uint8_t*)0x7fff001fedc2 = t577;
    *(uint8_t*)0x7fff001fedc1 = t578;
    *(uint64_t*)0x7fff001fedc0 = v10303;

    // 0x1809f75a3: cmp r10, rcx
    *(bytes<0>*)<sym> = t579;

    // 0x1809f75a9: mov dword ptr [rbp - 0xf4], ebx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = t580;
    *(uint32_t*)0x7fff001fed3c = t581;

    // 0x1809f75ee: cmp r10, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x1809f75f5: mov r14d, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x1809f75f8: mov dword ptr [rbp - 0xec], r8d
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = t584;
    *(uint32_t*)0x7fff001fed44 = t583;

    // 0x1809f7657: movzx ecx, bl
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x1809f765a: and ecx, r14d
    *(bytes<0>*)<sym> = t587;

    // 0x1809f765d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t588;
    *(uint8_t*)0x7fff001fee0e = t589;
    *(uint8_t*)0x7fff001fee0d = t590;
    *(uint8_t*)0x7fff001fee0c = t591;
    *(uint8_t*)0x7fff001fee0b = t592;
    *(uint8_t*)0x7fff001fee0a = t593;
    *(uint8_t*)0x7fff001fee09 = t594;
    *(uint64_t*)0x7fff001fee08 = v10744;

    // 0x1809f7671: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1809f76b6: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1809f76f8: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1809f772c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x28;
    *(uint8_t*)0x7fff001fed06 = 0xcc;
    *(uint8_t*)0x7fff001fed05 = 0xeb;
    *(uint8_t*)0x7fff001fed04 = 0xe5;
    *(uint8_t*)0x7fff001fed03 = 0x2c;
    *(uint8_t*)0x7fff001fed02 = 0x8f;
    *(uint8_t*)0x7fff001fed01 = 0xb4;
    *(uint64_t*)0x7fff001fed00 = v10999;

    // 0x1809f7737: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t595;
    *(uint8_t*)0x7fff001fed76 = t596;
    *(uint8_t*)0x7fff001fed75 = t597;
    *(uint8_t*)0x7fff001fed74 = t598;
    *(uint8_t*)0x7fff001fed73 = t599;
    *(uint8_t*)0x7fff001fed72 = t600;
    *(uint8_t*)0x7fff001fed71 = t601;
    *(uint64_t*)0x7fff001fed70 = v11012;

    // 0x1809f7742: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t602;
    *(uint8_t*)0x7fff001fecce = t603;
    *(uint8_t*)0x7fff001feccd = t604;
    *(uint8_t*)0x7fff001feccc = t605;
    *(uint8_t*)0x7fff001feccb = t606;
    *(uint8_t*)0x7fff001fecca = t607;
    *(uint8_t*)0x7fff001fecc9 = t608;
    *(uint64_t*)0x7fff001fecc8 = v11025;

    // 0x1809f774d: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x7f;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xb6;
    *(uint64_t*)0x7fff001fec68 = v11038;

    // 0x1809f7758: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t609;
    *(uint8_t*)0x7fff001fecbe = t610;
    *(uint8_t*)0x7fff001fecbd = t611;
    *(uint8_t*)0x7fff001fecbc = t612;
    *(uint8_t*)0x7fff001fecbb = t613;
    *(uint8_t*)0x7fff001fecba = t614;
    *(uint8_t*)0x7fff001fecb9 = t615;
    *(uint64_t*)0x7fff001fecb8 = v11051;

    // 0x1809f7766: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t616;
    *(uint8_t*)0x7fff001fecb6 = t617;
    *(uint8_t*)0x7fff001fecb5 = t618;
    *(uint8_t*)0x7fff001fecb4 = t619;
    *(uint8_t*)0x7fff001fecb3 = t620;
    *(uint8_t*)0x7fff001fecb2 = t621;
    *(uint8_t*)0x7fff001fecb1 = t622;
    *(uint64_t*)0x7fff001fecb0 = v11064;

    // 0x1809f7774: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t623;
    *(uint8_t*)0x7fff001fedde = t624;
    *(uint8_t*)0x7fff001feddd = t625;
    *(uint8_t*)0x7fff001feddc = t626;
    *(uint8_t*)0x7fff001feddb = t627;
    *(uint8_t*)0x7fff001fedda = t628;
    *(uint8_t*)0x7fff001fedd9 = t629;
    *(uint64_t*)0x7fff001fedd8 = v11077;

    // 0x1809f777f: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t630;
    *(uint8_t*)0x7fff001feca6 = t631;
    *(uint8_t*)0x7fff001feca5 = t632;
    *(uint8_t*)0x7fff001feca4 = t633;
    *(uint8_t*)0x7fff001feca3 = t634;
    *(uint8_t*)0x7fff001feca2 = t635;
    *(uint8_t*)0x7fff001feca1 = t636;
    *(uint64_t*)0x7fff001feca0 = v11090;

    // 0x1809f778d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v11103;

    // 0x1809f779b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t637;
    *(uint8_t*)0x7fff001fec9e = t638;
    *(uint8_t*)0x7fff001fec9d = t639;
    *(uint8_t*)0x7fff001fec9c = t640;
    *(uint8_t*)0x7fff001fec9b = t641;
    *(uint8_t*)0x7fff001fec9a = t642;
    *(uint8_t*)0x7fff001fec99 = t643;
    *(uint64_t*)0x7fff001fec98 = v11116;

    // 0x1809f77a9: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v11129;

    // 0x1809f77b7: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v11142;

    // 0x1809f77c5: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v11155;

    // 0x1809f77d3: mov dword ptr [rsi + r14], edi
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint32_t*)0x7fff001ff038 = 0x0;

    // 0x1809f7821: mov dword ptr [rbp - 0xe4], r13d
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x1809f78a9: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v11424;

    // 0x1809f78b3: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v9936;

    // 0x1809f78ec: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1809f7939: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdb0d0124c15e7d1f;

    // 0x1809f7942: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1809f7980: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9d1134c8ff6d404d;

    // 0x1809f79c1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa2ca0a378945137f;

    // 0x1809f79ca: test rsi, rsi
    *(bytes<0>*)<sym> = v11403;

    // 0x1809f79d0: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1809f79ea: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v11828;

    // 0x1809f79f3: mov dword ptr [rbp - 0x48], edi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1809f7a3a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t644;
    *(uint8_t*)0x7fff001fee1e = t645;
    *(uint8_t*)0x7fff001fee1d = t646;
    *(uint8_t*)0x7fff001fee1c = t647;
    *(uint8_t*)0x7fff001fee1b = t648;
    *(uint8_t*)0x7fff001fee1a = t649;
    *(uint8_t*)0x7fff001fee19 = t650;
    *(uint64_t*)0x7fff001fee18 = v11932;

    // 0x1809f7a49: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t651;
    *(uint8_t*)0x7fff001fed7e = t652;
    *(uint8_t*)0x7fff001fed7d = t653;
    *(uint8_t*)0x7fff001fed7c = t654;
    *(uint8_t*)0x7fff001fed7b = t655;
    *(uint8_t*)0x7fff001fed7a = t656;
    *(uint8_t*)0x7fff001fed79 = t657;
    *(uint64_t*)0x7fff001fed78 = v11959;

    // 0x1809f7a5d: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x16;
    *(uint8_t*)0x7fff001fecde = 0x43;
    *(uint8_t*)0x7fff001fecdd = 0x3;
    *(uint8_t*)0x7fff001fecdc = 0xfb;
    *(uint8_t*)0x7fff001fecdb = 0x70;
    *(uint8_t*)0x7fff001fecda = 0x97;
    *(uint8_t*)0x7fff001fecd9 = 0xa3;
    *(uint64_t*)0x7fff001fecd8 = v11976;

    // 0x1809f7a71: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v11996;

    // 0x1809f7a86: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t658;
    *(uint8_t*)0x7fff001fed86 = t659;
    *(uint8_t*)0x7fff001fed85 = t660;
    *(uint8_t*)0x7fff001fed84 = t661;
    *(uint8_t*)0x7fff001fed83 = t662;
    *(uint8_t*)0x7fff001fed82 = t663;
    *(uint8_t*)0x7fff001fed81 = t664;
    *(uint64_t*)0x7fff001fed80 = v12035;

    // 0x1809f7aa9: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12068;

    // 0x1809f7ab4: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12087;

    // 0x1809f7b06: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v12166;

    // 0x1809f7b9a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12312;

    // 0x1809f7c08: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t665;
    *(uint8_t*)0x7fff001fecfe = t666;
    *(uint8_t*)0x7fff001fecfd = t667;
    *(uint8_t*)0x7fff001fecfc = t668;
    *(uint8_t*)0x7fff001fecfb = t669;
    *(uint8_t*)0x7fff001fecfa = t670;
    *(uint8_t*)0x7fff001fecf9 = t671;
    *(uint64_t*)0x7fff001fecf8 = v12448;

    // 0x1809f7c1c: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v12465;

    // 0x1809f7c24: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t672;
    *(uint8_t*)0x7fff001fed8e = t673;
    *(uint8_t*)0x7fff001fed8d = t674;
    *(uint8_t*)0x7fff001fed8c = t675;
    *(uint8_t*)0x7fff001fed8b = t676;
    *(uint8_t*)0x7fff001fed8a = t677;
    *(uint8_t*)0x7fff001fed89 = t678;
    *(uint64_t*)0x7fff001fed88 = v12483;

    // 0x1809f7c34: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x2;

    // 0x1809f7c3b: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t679;
    *(uint8_t*)0x7fff001fecf6 = t680;
    *(uint8_t*)0x7fff001fecf5 = t681;
    *(uint8_t*)0x7fff001fecf4 = t682;
    *(uint8_t*)0x7fff001fecf3 = t683;
    *(uint8_t*)0x7fff001fecf2 = t684;
    *(uint8_t*)0x7fff001fecf1 = t685;
    *(uint64_t*)0x7fff001fecf0 = v12519;

    // 0x1809f7c48: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x9;
    *(uint8_t*)0x7fff001fecae = 0xec;
    *(uint8_t*)0x7fff001fecad = 0xc1;
    *(uint8_t*)0x7fff001fecac = 0x85;
    *(uint8_t*)0x7fff001fecab = 0x87;
    *(uint8_t*)0x7fff001fecaa = 0x87;
    *(uint8_t*)0x7fff001feca9 = 0x21;
    *(uint64_t*)0x7fff001feca8 = v12536;

    // 0x1809f7c71: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12587;

    // 0x1809f7cb6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12674;

    // 0x1809f7cfd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4d7b59048afb8334;

    // 0x1809f7d03: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12776;

    // 0x1809f7d17: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v12793;

    // 0x1809f7e10: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x38766cfbaeda84ca;

    // 0x1809f7e25: mov dword ptr [r8 + r9], ecx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint32_t*)0x7fff001ff040 = 0x0;

    // 0x1809f7e5d: mov qword ptr [r13 + r9], rcx
    *(uint8_t*)0x7fff001ff087 = t686;
    *(uint8_t*)0x7fff001ff086 = t687;
    *(uint8_t*)0x7fff001ff085 = t688;
    *(uint8_t*)0x7fff001ff084 = t689;
    *(uint8_t*)0x7fff001ff083 = t690;
    *(uint8_t*)0x7fff001ff082 = t691;
    *(uint8_t*)0x7fff001ff081 = t692;
    *(uint64_t*)0x7fff001ff080 = v13154;

    // 0x1809f7e68: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13169;

    // 0x1809f7e76: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x14;
    *(uint8_t*)0x7fff001fecd6 = 0xee;
    *(uint8_t*)0x7fff001fecd5 = 0xec;
    *(uint8_t*)0x7fff001fecd4 = 0x1c;
    *(uint8_t*)0x7fff001fecd3 = 0x9e;
    *(uint8_t*)0x7fff001fecd2 = 0x16;
    *(uint8_t*)0x7fff001fecd1 = 0xd0;
    *(uint64_t*)0x7fff001fecd0 = v13200;

    // 0x1809f7ec8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13308;

    // 0x1809f7f01: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13342;

    // 0x1809f7f57: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13477;

    // 0x1809f7fdb: and eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t693;

    // 0x1809f7fde: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t694;
    *(uint8_t*)0x7fff001fee0e = t695;
    *(uint8_t*)0x7fff001fee0d = t696;
    *(uint8_t*)0x7fff001fee0c = t697;
    *(uint8_t*)0x7fff001fee0b = t698;
    *(uint8_t*)0x7fff001fee0a = t699;
    *(uint8_t*)0x7fff001fee09 = t700;
    *(uint64_t*)0x7fff001fee08 = v13648;

    // 0x1809f7ff3: cmp rbx, rax
    *(bytes<0>*)<sym> = t701;

    // 0x1809f8004: mov dword ptr [rax + r9], r12d
    *(uint8_t*)0x7fff001ff04f = t702;
    *(uint8_t*)0x7fff001ff04e = t703;
    *(uint8_t*)0x7fff001ff04d = t704;
    *(uint8_t*)0x7fff001ff04c = t705;
    *(uint32_t*)0x7fff001ff04c = t706;

    // 0x1809f8022: movups xmmword ptr [rax + r9], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1809f8068: mov qword ptr [rbx + r9], rcx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v13773;

    // 0x1809f8080: cmp r8, rax
    *(bytes<0>*)<sym> = t707;

    // 0x1809f80c0: cmp rdx, rax
    *(bytes<0>*)<sym> = t708;

    // 0x1809f8103: mov byte ptr [rcx + rax], r12b
    *(uint8_t*)0x7fff001ff037 = 0x2;

    // 0x1809f8112: mov qword ptr [r12 + rax], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v13950;

    // 0x1809f8120: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t709;
    *(uint8_t*)0x7fff001fed76 = t710;
    *(uint8_t*)0x7fff001fed75 = t711;
    *(uint8_t*)0x7fff001fed74 = t712;
    *(uint8_t*)0x7fff001fed73 = t713;
    *(uint8_t*)0x7fff001fed72 = t714;
    *(uint8_t*)0x7fff001fed71 = t715;
    *(uint64_t*)0x7fff001fed70 = v13976;

    // 0x1809f816b: movzx eax, al
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x1809f816e: and eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t718;

    // 0x1809f817b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t719;
    *(uint8_t*)0x7fff001fedbe = t720;
    *(uint8_t*)0x7fff001fedbd = t721;
    *(uint8_t*)0x7fff001fedbc = t722;
    *(uint8_t*)0x7fff001fedbb = t723;
    *(uint8_t*)0x7fff001fedba = t724;
    *(uint8_t*)0x7fff001fedb9 = t725;
    *(uint64_t*)0x7fff001fedb8 = v14122;

    // 0x1809f81ae: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t726;
    *(uint8_t*)0x7fff001fed6e = t727;
    *(uint8_t*)0x7fff001fed6d = t728;
    *(uint8_t*)0x7fff001fed6c = t729;
    *(uint8_t*)0x7fff001fed6b = t730;
    *(uint8_t*)0x7fff001fed6a = t731;
    *(uint8_t*)0x7fff001fed69 = t732;
    *(uint64_t*)0x7fff001fed68 = v14176;

    // 0x1809f81b8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t733;
    *(uint8_t*)0x7fff001fed86 = t734;
    *(uint8_t*)0x7fff001fed85 = t735;
    *(uint8_t*)0x7fff001fed84 = t736;
    *(uint8_t*)0x7fff001fed83 = t737;
    *(uint8_t*)0x7fff001fed82 = t738;
    *(uint8_t*)0x7fff001fed81 = t739;
    *(uint64_t*)0x7fff001fed80 = v14120;

    // 0x1809f81d8: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t740;
    *(uint8_t*)0x7fff001fed8e = t741;
    *(uint8_t*)0x7fff001fed8d = t742;
    *(uint8_t*)0x7fff001fed8c = t743;
    *(uint8_t*)0x7fff001fed8b = t744;
    *(uint8_t*)0x7fff001fed8a = t745;
    *(uint8_t*)0x7fff001fed89 = t746;
    *(uint64_t*)0x7fff001fed88 = v14211;

    // 0x1809f81df: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t747;
    *(uint8_t*)0x7fff001fee26 = t748;
    *(uint8_t*)0x7fff001fee25 = t749;
    *(uint8_t*)0x7fff001fee24 = t750;
    *(uint8_t*)0x7fff001fee23 = t751;
    *(uint8_t*)0x7fff001fee22 = t752;
    *(uint8_t*)0x7fff001fee21 = t753;
    *(uint64_t*)0x7fff001fee20 = v14227;

    // 0x1809f81ea: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t754;
    *(uint8_t*)0x7fff001fed66 = t755;
    *(uint8_t*)0x7fff001fed65 = t756;
    *(uint8_t*)0x7fff001fed64 = t757;
    *(uint8_t*)0x7fff001fed63 = t758;
    *(uint8_t*)0x7fff001fed62 = t759;
    *(uint8_t*)0x7fff001fed61 = t760;
    *(uint64_t*)0x7fff001fed60 = v14262;

    // 0x1809f8280: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t761;
    *(uint8_t*)0x7fff001fee0e = t762;
    *(uint8_t*)0x7fff001fee0d = t763;
    *(uint8_t*)0x7fff001fee0c = t764;
    *(uint8_t*)0x7fff001fee0b = t698;
    *(uint8_t*)0x7fff001fee0a = t699;
    *(uint8_t*)0x7fff001fee09 = t700;
    *(uint64_t*)0x7fff001fee08 = v14443;

    // 0x1809f8314: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t765;
    *(uint8_t*)0x7fff001fed5e = t766;
    *(uint8_t*)0x7fff001fed5d = t767;
    *(uint8_t*)0x7fff001fed5c = t768;
    *(uint8_t*)0x7fff001fed5b = t769;
    *(uint8_t*)0x7fff001fed5a = t770;
    *(uint8_t*)0x7fff001fed59 = t771;
    *(uint64_t*)0x7fff001fed58 = v14636;

    // 0x1809f833a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t772;
    *(uint8_t*)0x7fff001fedce = t773;
    *(uint8_t*)0x7fff001fedcd = t774;
    *(uint8_t*)0x7fff001fedcc = t775;
    *(uint8_t*)0x7fff001fedcb = t776;
    *(uint8_t*)0x7fff001fedca = t777;
    *(uint8_t*)0x7fff001fedc9 = t778;
    *(uint64_t*)0x7fff001fedc8 = v14675;

    // 0x1809f835d: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14341;

    // 0x1809f83ff: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t779;
    *(uint8_t*)0x7fff001fee16 = t780;
    *(uint8_t*)0x7fff001fee15 = t781;
    *(uint8_t*)0x7fff001fee14 = t782;
    *(uint8_t*)0x7fff001fee13 = t783;
    *(uint8_t*)0x7fff001fee12 = t784;
    *(uint8_t*)0x7fff001fee11 = t785;
    *(uint64_t*)0x7fff001fee10 = v14948;

    // 0x1809f8417: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t786;
    *(uint8_t*)0x7fff001fed56 = t787;
    *(uint8_t*)0x7fff001fed55 = t788;
    *(uint8_t*)0x7fff001fed54 = t789;
    *(uint8_t*)0x7fff001fed53 = t790;
    *(uint8_t*)0x7fff001fed52 = t791;
    *(uint8_t*)0x7fff001fed51 = t792;
    *(uint64_t*)0x7fff001fed50 = v14983;

    // 0x1809f8433: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15006;

    // 0x1809f844f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v15035;

    // 0x1809f8461: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xc7;
    *(uint8_t*)0x7fff001fedb6 = 0xa7;
    *(uint8_t*)0x7fff001fedb5 = 0x64;
    *(uint8_t*)0x7fff001fedb4 = 0xc1;
    *(uint8_t*)0x7fff001fedb3 = 0x98;
    *(uint8_t*)0x7fff001fedb2 = 0xc3;
    *(uint8_t*)0x7fff001fedb1 = 0x47;
    *(uint64_t*)0x7fff001fedb0 = v15060;

    // 0x1809f8469: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xc7;
    *(uint8_t*)0x7fff001fedae = 0xa7;
    *(uint8_t*)0x7fff001fedad = 0x64;
    *(uint8_t*)0x7fff001fedac = 0xc1;
    *(uint8_t*)0x7fff001fedab = 0x98;
    *(uint8_t*)0x7fff001fedaa = 0xc3;
    *(uint8_t*)0x7fff001feda9 = 0x47;
    *(uint64_t*)0x7fff001feda8 = v15073;

    // 0x1809f84ca: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f84d5: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x3ff;

    // 0x1809f8504: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15340;

    // 0x1809f8523: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = t793;
    *(uint8_t*)0x7fff001fee46 = t794;
    *(uint8_t*)0x7fff001fee45 = t795;
    *(uint8_t*)0x7fff001fee44 = t796;
    *(uint8_t*)0x7fff001fee43 = t797;
    *(uint8_t*)0x7fff001fee42 = t798;
    *(uint8_t*)0x7fff001fee41 = t799;
    *(uint64_t*)0x7fff001fee40 = v15383;

    // 0x1809f852d: mov qword ptr [r14 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t800;
    *(uint8_t*)0x7fff001fee7e = t801;
    *(uint8_t*)0x7fff001fee7d = t802;
    *(uint8_t*)0x7fff001fee7c = t803;
    *(uint8_t*)0x7fff001fee7b = t804;
    *(uint8_t*)0x7fff001fee7a = t805;
    *(uint8_t*)0x7fff001fee79 = t806;
    *(uint64_t*)0x7fff001fee78 = v15396;

    // 0x1809f8531: mov qword ptr [r14 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t807;
    *(uint8_t*)0x7fff001feebe = t808;
    *(uint8_t*)0x7fff001feebd = t809;
    *(uint8_t*)0x7fff001feebc = t810;
    *(uint8_t*)0x7fff001feebb = t811;
    *(uint8_t*)0x7fff001feeba = t812;
    *(uint8_t*)0x7fff001feeb9 = t813;
    *(uint64_t*)0x7fff001feeb8 = v14485;

    // 0x1809f853c: mov qword ptr [r14 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t814;
    *(uint8_t*)0x7fff001feec6 = t815;
    *(uint8_t*)0x7fff001feec5 = t816;
    *(uint8_t*)0x7fff001feec4 = t817;
    *(uint8_t*)0x7fff001feec3 = t818;
    *(uint8_t*)0x7fff001feec2 = t819;
    *(uint8_t*)0x7fff001feec1 = t820;
    *(uint64_t*)0x7fff001feec0 = v15420;

    // 0x1809f8547: mov qword ptr [r14 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t821;
    *(uint8_t*)0x7fff001fef0e = t822;
    *(uint8_t*)0x7fff001fef0d = t823;
    *(uint8_t*)0x7fff001fef0c = t824;
    *(uint8_t*)0x7fff001fef0b = t825;
    *(uint8_t*)0x7fff001fef0a = t826;
    *(uint8_t*)0x7fff001fef09 = t827;
    *(uint64_t*)0x7fff001fef08 = v15433;

    // 0x1809f854e: mov qword ptr [r14 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t828;
    *(uint8_t*)0x7fff001fef36 = t829;
    *(uint8_t*)0x7fff001fef35 = t830;
    *(uint8_t*)0x7fff001fef34 = t831;
    *(uint8_t*)0x7fff001fef33 = t832;
    *(uint8_t*)0x7fff001fef32 = t833;
    *(uint8_t*)0x7fff001fef31 = t834;
    *(uint64_t*)0x7fff001fef30 = v14868;

    // 0x1809f8559: mov qword ptr [r14 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t835;
    *(uint8_t*)0x7fff001fef66 = t836;
    *(uint8_t*)0x7fff001fef65 = t837;
    *(uint8_t*)0x7fff001fef64 = t838;
    *(uint8_t*)0x7fff001fef63 = t839;
    *(uint8_t*)0x7fff001fef62 = t840;
    *(uint8_t*)0x7fff001fef61 = t841;
    *(uint64_t*)0x7fff001fef60 = v15457;

    // 0x1809f8569: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x3ff;

    // 0x1809f85d4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15642;

    // 0x1809f8625: mov qword ptr [r14 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t842;
    *(uint8_t*)0x7fff001fef7e = t843;
    *(uint8_t*)0x7fff001fef7d = t844;
    *(uint8_t*)0x7fff001fef7c = t845;
    *(uint8_t*)0x7fff001fef7b = t846;
    *(uint8_t*)0x7fff001fef7a = t847;
    *(uint8_t*)0x7fff001fef79 = t848;
    *(uint64_t*)0x7fff001fef78 = v15721;

    // 0x1809f8692: movzx edx, dl
    *(bytes<0>*)<sym> = t849;
    *(bytes<0>*)<sym> = t850;

    // 0x1809f8695: and edx, r10d
    *(bytes<0>*)<sym> = t851;

    // 0x1809f8698: mov ebx, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t564;

    // 0x1809f869e: and ebx, r10d
    *(bytes<0>*)<sym> = t852;

    // 0x1809f86a1: mov r10d, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = t581;

    // 0x1809f86a8: and r10d, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t853;

    // 0x1809f86af: and r10d, ebx
    *(bytes<0>*)<sym> = t854;

    // 0x1809f86b2: or r10d, edx
    *(bytes<0>*)<sym> = t855;

    // 0x1809f86cb: mov qword ptr [r14 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v15955;

    // 0x1809f86ee: mov qword ptr [r14 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v16012;

    // 0x1809f86f5: mov qword ptr [r14 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v16004;

    // 0x1809f879f: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t856;
    *(uint8_t*)0x7fff001fefde = t857;
    *(uint8_t*)0x7fff001fefdd = t858;
    *(uint8_t*)0x7fff001fefdc = t859;
    *(uint8_t*)0x7fff001fefdb = t860;
    *(uint8_t*)0x7fff001fefda = t861;
    *(uint8_t*)0x7fff001fefd9 = t862;
    *(uint64_t*)0x7fff001fefd8 = v16201;

    // 0x1809f87ec: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v16292;

    // 0x1809f8800: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v16313;

    // 0x1803e86d9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x1803e86de;

    // 0x1803e86e6: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x1803e86eb;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t863;
    *(uint8_t*)0x7fff001feff6 = t864;
    *(uint8_t*)0x7fff001feff5 = t865;
    *(uint8_t*)0x7fff001feff4 = t866;
    *(uint8_t*)0x7fff001feff3 = t867;
    *(uint8_t*)0x7fff001feff2 = t868;
    *(uint8_t*)0x7fff001feff1 = t869;
    *(uint64_t*)0x7fff001feff0 = v16556;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t870;
    *(uint8_t*)0x7fff001fefee = t871;
    *(uint8_t*)0x7fff001fefed = t872;
    *(uint8_t*)0x7fff001fefec = t873;
    *(uint8_t*)0x7fff001fefeb = t874;
    *(uint8_t*)0x7fff001fefea = t875;
    *(uint8_t*)0x7fff001fefe9 = t876;
    *(uint64_t*)0x7fff001fefe8 = v16560;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t877;
    *(uint8_t*)0x7fff001fefe6 = t878;
    *(uint8_t*)0x7fff001fefe5 = t879;
    *(uint8_t*)0x7fff001fefe4 = t880;
    *(uint8_t*)0x7fff001fefe3 = t881;
    *(uint8_t*)0x7fff001fefe2 = t882;
    *(uint8_t*)0x7fff001fefe1 = t883;
    *(uint64_t*)0x7fff001fefe0 = v16580;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16570;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t884;
    *(uint8_t*)0x7fff001fefd6 = t885;
    *(uint8_t*)0x7fff001fefd5 = t886;
    *(uint8_t*)0x7fff001fefd4 = t887;
    *(uint8_t*)0x7fff001fefd3 = t888;
    *(uint8_t*)0x7fff001fefd2 = t889;
    *(uint8_t*)0x7fff001fefd1 = t890;
    *(uint64_t*)0x7fff001fefd0 = v16576;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t891;
    *(uint8_t*)0x7fff001fefce = t892;
    *(uint8_t*)0x7fff001fefcd = t893;
    *(uint8_t*)0x7fff001fefcc = t894;
    *(uint8_t*)0x7fff001fefcb = t895;
    *(uint8_t*)0x7fff001fefca = t896;
    *(uint8_t*)0x7fff001fefc9 = t897;
    *(uint64_t*)0x7fff001fefc8 = v16534;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t898;
    *(uint8_t*)0x7fff001fefc6 = t899;
    *(uint8_t*)0x7fff001fefc5 = t900;
    *(uint8_t*)0x7fff001fefc4 = t901;
    *(uint8_t*)0x7fff001fefc3 = t902;
    *(uint8_t*)0x7fff001fefc2 = t903;
    *(uint8_t*)0x7fff001fefc1 = t904;
    *(uint64_t*)0x7fff001fefc0 = v16590;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t905;
    *(uint8_t*)0x7fff001fefbe = t906;
    *(uint8_t*)0x7fff001fefbd = t907;
    *(uint8_t*)0x7fff001fefbc = t908;
    *(uint8_t*)0x7fff001fefbb = t909;
    *(uint8_t*)0x7fff001fefba = t910;
    *(uint8_t*)0x7fff001fefb9 = t911;
    *(uint64_t*)0x7fff001fefb8 = v16568;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v16722;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v16722;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t912;
    *(uint8_t*)0x7fff001fefb6 = t913;
    *(uint8_t*)0x7fff001fefb5 = t914;
    *(uint8_t*)0x7fff001fefb4 = t915;
    *(uint8_t*)0x7fff001fefb3 = t916;
    *(uint8_t*)0x7fff001fefb2 = t917;
    *(uint8_t*)0x7fff001fefb1 = t918;
    *(uint64_t*)0x7fff001fefb0 = v16716;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v16821;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t919;
    *(uint8_t*)0x7fff001fef86 = t920;
    *(uint8_t*)0x7fff001fef85 = t921;
    *(uint8_t*)0x7fff001fef84 = t922;
    *(uint8_t*)0x7fff001fef83 = t923;
    *(uint8_t*)0x7fff001fef82 = t924;
    *(uint8_t*)0x7fff001fef81 = t925;
    *(uint64_t*)0x7fff001fef80 = v16718;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t926;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v16840;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t927;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t928;
    *(uint8_t*)0x7fff001fefa6 = t929;
    *(uint8_t*)0x7fff001fefa5 = t930;
    *(uint8_t*)0x7fff001fefa4 = t931;
    *(uint8_t*)0x7fff001fefa3 = t932;
    *(uint8_t*)0x7fff001fefa2 = t933;
    *(uint8_t*)0x7fff001fefa1 = t934;
    *(uint64_t*)0x7fff001fefa0 = v16562;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0x74b7033e69727c4b: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t935;
    *(uint8_t*)0x3b728b1671f58a90 = t935;

    // 0x74b7033e69727c4d: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t936;
    *(uint8_t*)0x3b728b1671f58a90 = t936;

    // 0x74b7033e69727c4f: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t937;
    *(uint8_t*)0x3b728b1671f58a90 = t937;

    // 0x74b7033e69727c51: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t938;
    *(uint8_t*)0x3b728b1671f58a90 = t938;

    // 0x74b7033e69727c53: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t939;
    *(uint8_t*)0x3b728b1671f58a90 = t939;

    // 0x74b7033e69727c55: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t940;
    *(uint8_t*)0x3b728b1671f58a90 = t940;

    // 0x74b7033e69727c57: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t941;
    *(uint8_t*)0x3b728b1671f58a90 = t941;

    // 0x74b7033e69727c59: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t942;
    *(uint8_t*)0x3b728b1671f58a90 = t942;

    // 0x74b7033e69727c5b: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t943;
    *(uint8_t*)0x3b728b1671f58a90 = t943;

    // 0x74b7033e69727c5d: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t944;
    *(uint8_t*)0x3b728b1671f58a90 = t944;

    // 0x74b7033e69727c5f: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t945;
    *(uint8_t*)0x3b728b1671f58a90 = t945;

    // 0x74b7033e69727c61: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t946;
    *(uint8_t*)0x3b728b1671f58a90 = t946;

    // 0x74b7033e69727c63: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t947;
    *(uint8_t*)0x3b728b1671f58a90 = t947;

    // 0x74b7033e69727c65: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t948;
    *(uint8_t*)0x3b728b1671f58a90 = t948;

    // 0x74b7033e69727c67: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t949;
    *(uint8_t*)0x3b728b1671f58a90 = t949;

    // 0x74b7033e69727c69: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t950;
    *(uint8_t*)0x3b728b1671f58a90 = t950;

    // 0x74b7033e69727c6b: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t951;
    *(uint8_t*)0x3b728b1671f58a90 = t951;

    // 0x74b7033e69727c6d: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t952;
    *(uint8_t*)0x3b728b1671f58a90 = t952;

    // 0x74b7033e69727c6f: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t953;
    *(uint8_t*)0x3b728b1671f58a90 = t953;

    // 0x74b7033e69727c71: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t954;
    *(uint8_t*)0x3b728b1671f58a90 = t954;

    // 0x74b7033e69727c73: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t955;
    *(uint8_t*)0x3b728b1671f58a90 = t955;

    // 0x74b7033e69727c75: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t956;
    *(uint8_t*)0x3b728b1671f58a90 = t956;

    // 0x74b7033e69727c77: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t957;
    *(uint8_t*)0x3b728b1671f58a90 = t957;

    // 0x74b7033e69727c79: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t958;
    *(uint8_t*)0x3b728b1671f58a90 = t958;

    // 0x74b7033e69727c7b: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t959;
    *(uint8_t*)0x3b728b1671f58a90 = t959;

    // 0x74b7033e69727c7d: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t960;
    *(uint8_t*)0x3b728b1671f58a90 = t960;

    // 0x74b7033e69727c7f: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t961;
    *(uint8_t*)0x3b728b1671f58a90 = t961;

    // 0x74b7033e69727c81: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t962;
    *(uint8_t*)0x3b728b1671f58a90 = t962;

    // 0x74b7033e69727c83: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t963;
    *(uint8_t*)0x3b728b1671f58a90 = t963;

    // 0x74b7033e69727c85: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t964;
    *(uint8_t*)0x3b728b1671f58a90 = t964;

    // 0x74b7033e69727c87: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t965;
    *(uint8_t*)0x3b728b1671f58a90 = t965;

    // 0x74b7033e69727c89: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t966;
    *(uint8_t*)0x3b728b1671f58a90 = t966;

    // 0x74b7033e69727c8b: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t967;
    *(uint8_t*)0x3b728b1671f58a90 = t967;

    // 0x74b7033e69727c8d: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t968;
    *(uint8_t*)0x3b728b1671f58a90 = t968;

    // 0x74b7033e69727c8f: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t969;
    *(uint8_t*)0x3b728b1671f58a90 = t969;

    // 0x74b7033e69727c91: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t970;
    *(uint8_t*)0x3b728b1671f58a90 = t970;

    // 0x74b7033e69727c93: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t971;
    *(uint8_t*)0x3b728b1671f58a90 = t971;

    // 0x74b7033e69727c95: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t972;
    *(uint8_t*)0x3b728b1671f58a90 = t972;

    // 0x74b7033e69727c97: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t973;
    *(uint8_t*)0x3b728b1671f58a90 = t973;

    // 0x74b7033e69727c99: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t974;
    *(uint8_t*)0x3b728b1671f58a90 = t974;

    // 0x74b7033e69727c9b: add byte ptr [rax], al
    *(uint8_t*)0x3b728b1671f58a90 = t975;
    *(uint8_t*)0x3b728b1671f58a90 = t975;
```
