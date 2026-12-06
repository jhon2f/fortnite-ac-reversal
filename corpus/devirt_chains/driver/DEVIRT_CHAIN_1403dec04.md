# Devirtualized pseudocode — chain driver_1403dec04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dec04` |
| seed | `0x346780c9f31b40ab` |
| insns_emulated | `4000` |
| expected_insns | `2839` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1405874a5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3524 |
| raw mem_writes | 3251 |
| stmts after lifting | 6775 |
| constant-only writes before fold | 4435 |
| constant-only writes after fold  | 4435 |
| byte-stores coalesced | 341 |
| stmts killed by DCE | 3493 |
| CSE duplicate RHS avoided | 44 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x24
   rcx = 0x13100feed5d16e2b
   rdx = 0x7b8fafedc4e022eb
   r12 = 0xc5ea5eda9fe2657c
   r13 = 0x71c5ce21
   rsp = 0x7fff001feb68
   rip = 0x1405874ac
```

## CSE common sub-expressions

```
    t1 = (v4934 & v4936)
    t2 = (v4938 + v4938)
    t3 = (v4953 + v4936)
    t4 = (v4955 - v4945)
    t5 = (v4979 & v4977)
    t6 = (v4963 & v4977)
    t7 = (v4995 >> 0x23)
    t8 = (v5004 >> 0x22)
    t9 = zext<?>(v5013)
   t10 = zext<?>(v5016)
   t11 = zext<?>(v5032)
   t12 = zext<?>(v5046)
   t13 = (v4965 & v4977)
   t14 = zext<?>(v5070)
   t15 = zext<?>(v5079)
   t16 = (v5080 << 0x23)
   t17 = (v5088 | v5055)
   t18 = zext<?>(v5189)
   t19 = zext<?>(v5192)
   t20 = zext<?>(v5200)
   t21 = (v4936 + v5209)
   t22 = (v5211 - v5201)
   t23 = (v5213 & v5229)
   t24 = zext<?>(v5238)
   t25 = zext<?>(v5241)
   t26 = (v5215 & v5229)
   t27 = concat(0x0, (((~(v5265) & ~(v5269)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5273)
   t29 = zext<?>(v5289)
   t30 = zext<?>(v5292)
   t31 = zext<?>(v5301)
   t32 = zext<?>(v5310)
   t33 = (v5311 << 0x23)
   t34 = (v5319 | v5249)
   t35 = (v5411 & v4936)
   t36 = (v5413 + v5413)
   t37 = (v5409 + v4936)
   t38 = (v5428 - v5420)
   t39 = (v5446 & v5448)
   t40 = (v5432 & v5448)
   t41 = (v5464 >> 0x23)
   t42 = (v5409 >> 0x22)
   t43 = zext<?>(v5480)
   t44 = zext<?>(v5509)
   t45 = (v5434 & v5448)
   t46 = zext<?>(v5533)
   t47 = (v5534 << 0x23)
   t48 = (v5542 | v5518)
   t49 = (v5680 & v5430)
   t50 = (v5682 + v5682)
   t51 = (v5430 + v5697)
   t52 = (v5699 - v5689)
   t53 = (v5701 & v5732)
   t54 = zext<?>(v5741)
   t55 = zext<?>(v5744)
   t56 = zext<?>(v5760)
   t57 = zext<?>(v5763)
   t58 = (v5703 & v5732)
   t59 = zext<?>(v5787)
   t60 = zext<?>(v5796)
   t61 = (v5797 << 0x23)
   t62 = (v5805 | v5772)
   t63 = (v8622 & v8624)
   t64 = (v8626 + v8626)
   t65 = (v8614 + v8624)
   t66 = (v8641 - v8633)
   t67 = (v8643 & v8655)
   t68 = zext<?>(v8687)
   t69 = zext<?>(v8703)
   t70 = (v8645 & v8655)
   t71 = zext<?>(v8727)
   t72 = (v8728 << 0x23)
   t73 = (v8712 - v8470)
   t74 = (v8756 + v8749)
   t75 = (v8764 * v8401)
   t76 = (v8772 + v8474)
   t77 = (v8484 + v8798)
   t78 = -(v8798)
   t79 = (v8827 + v8802)
   t80 = concat(extract<63:8>(v8802), 0x0)
   t81 = concat(extract<63:8>(v8749), 0x0)
   t82 = (v8991 + v8624)
   t83 = (v8993 + v8987)
   t84 = (v9018 - v9039)
   t85 = (v9051 + v9043)
   t86 = (v9001 - v9039)
   t87 = (v9039 + v9063)
   t88 = (v9067 - v9085)
   t89 = (v9075 + v9085)
   t90 = (v9105 + v9097)
   t91 = (v9107 + v9126)
   t92 = (v9185 - v9151)
   t93 = (v9187 + v9195)
   t94 = (v9213 - v9209)
   t95 = (v9197 - v9209)
   t96 = (v9227 - v9223)
   t97 = (v9209 + v9247)
   t98 = (v9255 + v9223)
   t99 = (v9263 + v9271)
  t100 = (v9294 & v9296)
  t101 = (v9298 + v9298)
  t102 = (v9296 + v9313)
  t103 = (v9315 - v9305)
  t104 = (v9323 & v9352)
  t105 = zext<?>(v9363)
  t106 = zext<?>(v9381)
  t107 = (v9325 & v9352)
  t108 = zext<?>(v9405)
  t109 = zext<?>(v9414)
  t110 = (v9415 << 0x23)
  t111 = (v9423 | v9390)
  t112 = (v9437 * v9430)
  t113 = (v9445 * v9443)
  t114 = (v9447 + v3624)
  t115 = (v9475 + v9439)
  t116 = (v9511 - v9502)
  t117 = (v9521 + v9513)
  t118 = (v9545 - v9535)
  t119 = (v9561 + v9553)
  t120 = (v9523 - v9535)
  t121 = (v9535 + v9502)
  t122 = (v9571 - v9589)
  t123 = (v9579 + v9589)
  t124 = (v9609 + v9601)
  t125 = (v9611 + v9619)
  t126 = (v9642 - v9151)
  t127 = (v9644 + v9652)
  t128 = (v9177 - v9664)
  t129 = (v9654 - v9664)
  t130 = (v9680 - v9676)
  t131 = (v9664 + v9247)
  t132 = (v9700 + v9676)
  t133 = (v9708 + v9696)
  t134 = zext<?>(v9767)
  t135 = zext<?>(v9806)
  t136 = zext<?>(v9921)
  t137 = zext<?>(v9932)
  t138 = zext<?>(v9941)
  t139 = zext<?>(v9954)
  t140 = zext<?>(v9963)
  t141 = zext<?>(v9974)
  t142 = zext<?>(v9983)
  t143 = zext<?>(v9992)
  t144 = zext<?>(v10001)
  t145 = zext<?>(v10010)
  t146 = zext<?>(v10023)
  t147 = zext<?>(v10032)
  t148 = zext<?>(v10105)
  t149 = (v14968 ^ v14964)
  t150 = (v14970 * v14964)
  t151 = (v14981 >> 0x3c)
  t152 = (v14990 >> 0x20)
  t153 = (v14992 >> (zext<64>(extract<7:0>(v14983)) & 0x3f))
  t154 = (v14999 ^ v14977)
  t155 = (v15029 * v14964)
  t156 = (v15042 ^ v15040)
  t157 = (v15046 * v15040)
  t158 = (v15057 >> 0x3c)
  t159 = (v15066 >> 0x20)
  t160 = (v15068 >> (zext<64>(extract<7:0>(v15059)) & 0x3f))
  t161 = (v14966 ^ v15082)
  t162 = (v15084 * v15082)
  t163 = (v15095 >> 0x3c)
  t164 = (v15104 >> 0x20)
  t165 = (v15106 >> (zext<64>(extract<7:0>(v15097)) & 0x3f))
  t166 = (v15075 ^ v15053)
  t167 = (v15120 * v15040)
  t168 = (v15113 ^ v15091)
  t169 = (v15131 * v15082)
  t170 = (v15138 ^ v15036)
  t171 = (v15149 ^ v15142)
  t172 = (v15160 ^ v15158)
  t173 = (v15162 * v15158)
  t174 = (v15173 >> 0x3c)
  t175 = (v15182 >> 0x20)
  t176 = (v15184 >> (zext<64>(extract<7:0>(v15175)) & 0x3f))
  t177 = (v15191 ^ v15169)
  t178 = (v15198 * v15158)
  t179 = (v15205 ^ v15036)
  t180 = (v15216 ^ v15209)
  t181 = (v15127 ^ v15036)
  t182 = (v15258 + v15240)
  t183 = (v15218 | v15151)
  t184 = concat(0x0, ((v15280 == 1) ? 0x1 : 0x0))
  t185 = (v15286 ^ v15284)
  t186 = (v15288 * v15284)
  t187 = (v15299 >> 0x3c)
  t188 = (v15308 >> 0x20)
  t189 = (v15310 >> (zext<64>(extract<7:0>(v15301)) & 0x3f))
  t190 = (v15317 ^ v15295)
  t191 = (v15324 * v15284)
  t192 = (v15331 ^ v15036)
  t193 = concat(0x0, ((v15350 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v15356)
  t195 = (v15260 * v15364)
  t196 = (v15496 - v15481)
  t197 = (v15519 + v15481)
  t198 = (v15783 - v15790)
  t199 = (v15806 + v15798)
  t200 = (v15897 - v15889)
  t201 = (v15907 + v15899)
  t202 = (v16056 - v16054)
  t203 = (v16371 - v15889)
  t204 = (v16397 + v16389)
  t205 = (v16476 - v15889)
  t206 = (v16525 + v16517)
  t207 = (v16054 + v12022)
  t208 = (v16559 + v16551)
  t209 = (v16614 - v16616)
  t210 = (v16626 | v15506)
  t211 = (v16642 * v16618)
  t212 = (v16616 + v16649)
  t213 = -(v16649)
  t214 = (v16618 - v16649)
  t215 = (v19829 - v19833)
  t216 = (v19849 - v19833)
  t217 = (v19851 - v19845)
  t218 = (v19833 + v19871)
  t219 = -(v19871)
  t220 = (v19929 - v19931)
  t221 = (v19941 * v19943)
  t222 = (v19949 * v19943)
  t223 = (v19943 * v19933)
  t224 = (v19931 + v19955)
  t225 = (v19967 - v19959)
  t226 = (v19985 - v19959)
  t227 = (v19992 - v19977)
  t228 = (v20008 + v20000)
  t229 = (v19959 + v19977)
  t230 = (v19977 + v19955)
  t231 = (v20034 - v20026)
  t232 = (v20091 + v15240)
  t233 = zext<?>(v20205)
  t234 = zext<?>(v20218)
  t235 = zext<?>(v20229)
  t236 = zext<?>(v20242)
  t237 = zext<?>(v20253)
  t238 = (v20099 >> 0x20)
  t239 = zext<?>(v20345)
  t240 = zext<?>(v20358)
  t241 = zext<?>(v20374)
  t242 = zext<?>(v20407)
  t243 = zext<?>(v20423)
  t244 = (v20513 + v19951)
  t245 = (v19951 - v20523)
  t246 = (v20535 + v20527)
  t247 = (v20557 + v20549)
  t248 = (v20579 + v20571)
  t249 = (v20601 + v20593)
  t250 = (v20623 + v20615)
  t251 = (v19945 + v12061)
  t252 = (v20637 + v20523)
  t253 = (v20693 + v20685)
  t254 = (v20695 + v16595)
  t255 = (v20776 & v20774)
  t256 = (v20785 * v20761)
  t257 = zext<?>(v20791)
  t258 = zext<?>(v20794)
  t259 = zext<?>(v20802)
  t260 = (v20803 + (v20803 * 0x2))
  t261 = (v20823 >> 0x14)
  t262 = (v20838 & v20845)
  t263 = zext<?>(v20865)
  t264 = (v20866 + (v20866 * 0x2))
  t265 = (v20870 << 0x14)
  t266 = (v20872 + v20821)
  t267 = (v20889 & v20887)
  t268 = (v20879 + v20759)
  t269 = (v20911 & v20774)
  t270 = (v20759 >> 0x28)
  t271 = (0x10 + (v20920 + v20879))
  t272 = concat(0x0, (((~(v20949) & ~(v20953)) == 1) ? 0x1 : 0x0))
  t273 = (v20955 & v20774)
  t274 = zext<?>(v20974)
  t275 = (v20825 >> 0x28)
  t276 = (v20990 & v20983)
  t277 = zext<?>(v21010)
  t278 = (v20992 + (v20992 * 0x2))
  t279 = (v21011 + (v21018 * 0x8))
  t280 = zext<?>(v21022)
  t281 = (v21023 + (v21023 * 0x2))
  t282 = zext<?>(v21043)
  t283 = ((v21044 + v21020) + zext<?>(v21053))
  t284 = zext<?>(v21078)
  t285 = (v21079 << 0x28)
  t286 = (v21081 | v20959)
  t287 = concat(v20493, v20494, v20495, v20496, v20325, v20326, v20327, v20328)
  t288 = concat(0x0, (((~(v21122) & ~(v21126)) == 1) ? 0x1 : 0x0))
  t289 = (v21247 - v21088)
  t290 = (v21249 * v21130)
  t291 = (v21261 ^ v21095)
  t292 = (v21270 - v21263)
  t293 = concat(extract<63:8>(v20898), 0x0)
  t294 = concat(extract<63:8>(v20920), 0x0)
  t295 = zext<?>(v21450)
  t296 = concat(extract<63:8>(v21451), 0x0)
  t297 = (v21272 + v21681)
  t298 = concat(0x0, ((v21702 == 1) ? 0x1 : 0x0))
  t299 = concat(0x0, (((~(v21732) & ~(v21736)) == 1) ? 0x1 : 0x0))
  t300 = (v21272 + v21751)
  t301 = concat(0xcd1a09f0f6d171, ((v21101 == 1) ? 0x1 : 0x0))
  t302 = concat(0xcd1a09f0f6d171, (((v21101 == 1) ? 0x1 : 0x0) | (((~(v21732) & ~(v21736)) == 1) ? 0x1 : 0x0)))
  t303 = zext<?>(v21787)
  t304 = (v21761 * v21788)
  t305 = (v21769 + v21790)
  t306 = (v21819 ^ v21095)
  t307 = (v21828 - v21821)
  t308 = (v21830 + v21681)
  t309 = (v21830 + v21751)
  t310 = (v21852 * v21794)
  t311 = (v21860 + v21868)
  t312 = (v21884 ^ v21095)
  t313 = (v21893 - v21886)
  t314 = (v21895 + v21681)
  t315 = (v21895 + v21751)
  t316 = (v21917 * v21794)
  t317 = (v21925 + v21933)
  t318 = (v21949 ^ v21095)
  t319 = (v21958 - v21951)
  t320 = (v21960 + v21681)
  t321 = (v21960 + v21751)
  t322 = (v21982 * v21794)
  t323 = (v21990 + v21998)
  t324 = (v22025 ^ v21095)
  t325 = (v22044 - v22027)
  t326 = (v22046 + v22036)
  t327 = (v22046 + v22064)
  t328 = (v22027 + v21542)
  t329 = (v22082 * v21794)
  t330 = (v22100 + v22108)
  t331 = (v22135 ^ v21095)
  t332 = (v22144 - v22137)
  t333 = (v22146 + v21681)
  t334 = (v22146 + v21751)
  t335 = (v22168 * v21794)
  t336 = (v22176 + v22184)
  t337 = (v22211 ^ v21095)
  t338 = (v22220 - v22213)
  t339 = (v22222 + v21681)
  t340 = (v22222 + v21751)
  t341 = (v22244 * v21794)
  t342 = (v22252 + v22260)
  t343 = (v22287 ^ v21095)
  t344 = (v22296 - v22289)
  t345 = (v22298 + v22056)
  t346 = (v22298 + v22080)
  t347 = (v22289 + v21542)
  t348 = (v22320 * v21794)
  t349 = (v22336 + v22344)
  t350 = (v22356 ^ v21095)
  t351 = (v22376 + v22358)
  t352 = (v22410 ^ v21095)
  t353 = (v22419 - v22412)
  t354 = (v22421 + v22056)
  t355 = (v22421 + v22080)
  t356 = (v22412 + v21542)
  t357 = (v22465 * v21794)
  t358 = (v22494 + v22515)
  t359 = (v22527 ^ v21095)
  t360 = (v22536 - v22529)
  t361 = (v22538 + v22056)
  t362 = (v22538 + v22080)
  t363 = (v22529 + v22481)
  t364 = (v22573 * v22502)
  t365 = (v22589 + v22597)
  t366 = zext<?>(v22734)
  t367 = zext<?>(v22737)
  t368 = zext<?>(v22745)
  t369 = (v22926 * v22928)
  t370 = (v22947 ^ v21095)
  t371 = concat(0x0, (((~(v22978) & ~(v22982)) == 1) ? 0x1 : 0x0))
  t372 = (v22999 * v22928)
  t373 = (v23001 + v22560)
  t374 = (v23005 - v22960)
  t375 = (v23032 + v23024)
  t376 = (v23042 | v22986)
  t377 = (v23034 * v23044)
  t378 = (v22960 + v23055)
  t379 = (v23057 + v22934)
  t380 = (v23059 + v23051)
  t381 = (v23516 ^ v23518)
  t382 = (v23527 - v23520)
  t383 = (v23537 + v23529)
  t384 = (v23520 + v23551)
  t385 = (v23578 + v23570)
  t386 = (v23664 ^ v23518)
  t387 = (v23666 + v23645)
  t388 = (v23685 ^ v23681)
  t389 = (v23687 * v23681)
  t390 = (v23698 >> 0x3c)
  t391 = (v23707 >> 0x20)
  t392 = (v23709 >> (zext<64>(extract<7:0>(v23700)) & 0x3f))
  t393 = (v23723 + v23673)
  t394 = (v23716 ^ v23694)
  t395 = (v23733 * v23681)
  t396 = (v23746 ^ v23744)
  t397 = (v23750 * v23744)
  t398 = (v23761 >> 0x3c)
  t399 = (v23770 >> 0x20)
  t400 = (v23772 >> (zext<64>(extract<7:0>(v23763)) & 0x3f))
  t401 = (v23779 ^ v23757)
  t402 = (v23786 * v23744)
  t403 = (v23592 * v21128)
  t404 = (v23740 ^ v23793)
  t405 = (v23808 ^ v23801)
  t406 = concat(0x0, ((v23822 == 0) ? 0x1 : 0x0))
  t407 = (v23748 ^ v23837)
  t408 = (v23839 * v23837)
  t409 = (v23850 >> 0x3c)
  t410 = (v23859 >> 0x20)
  t411 = (v23861 >> (zext<64>(extract<7:0>(v23852)) & 0x3f))
  t412 = (v23868 ^ v23846)
  t413 = (v23886 * v23837)
  t414 = extract<63:56>(v2048)
  t415 = extract<55:48>(v2048)
  t416 = extract<47:40>(v2048)
  t417 = extract<39:32>(v2048)
  t418 = extract<31:24>(v2048)
  t419 = extract<23:16>(v2048)
  t420 = extract<15:8>(v2048)
  t421 = extract<63:56>(v2050)
  t422 = extract<55:48>(v2050)
  t423 = extract<47:40>(v2050)
  t424 = extract<39:32>(v2050)
  t425 = extract<31:24>(v2050)
  t426 = extract<23:16>(v2050)
  t427 = extract<15:8>(v2050)
  t428 = extract<63:56>(v2054)
  t429 = extract<55:48>(v2054)
  t430 = extract<47:40>(v2054)
  t431 = extract<39:32>(v2054)
  t432 = extract<31:24>(v2054)
  t433 = extract<23:16>(v2054)
  t434 = extract<15:8>(v2054)
  t435 = extract<63:56>(v2058)
  t436 = extract<55:48>(v2058)
  t437 = extract<47:40>(v2058)
  t438 = extract<39:32>(v2058)
  t439 = extract<31:24>(v2058)
  t440 = extract<23:16>(v2058)
  t441 = extract<15:8>(v2058)
  t442 = extract<63:56>(v2056)
  t443 = extract<55:48>(v2056)
  t444 = extract<47:40>(v2056)
  t445 = extract<39:32>(v2056)
  t446 = extract<31:24>(v2056)
  t447 = extract<23:16>(v2056)
  t448 = extract<15:8>(v2056)
  t449 = extract<63:56>(v2051)
  t450 = extract<55:48>(v2051)
  t451 = extract<47:40>(v2051)
  t452 = extract<39:32>(v2051)
  t453 = extract<31:24>(v2051)
  t454 = extract<23:16>(v2051)
  t455 = extract<15:8>(v2051)
  t456 = extract<63:56>(v2053)
  t457 = extract<55:48>(v2053)
  t458 = extract<47:40>(v2053)
  t459 = extract<39:32>(v2053)
  t460 = extract<31:24>(v2053)
  t461 = extract<23:16>(v2053)
  t462 = extract<15:8>(v2053)
  t463 = extract<63:56>(v2055)
  t464 = extract<55:48>(v2055)
  t465 = extract<47:40>(v2055)
  t466 = extract<39:32>(v2055)
  t467 = extract<31:24>(v2055)
  t468 = extract<23:16>(v2055)
  t469 = extract<15:8>(v2055)
  t470 = extract<63:56>(v2057)
  t471 = extract<55:48>(v2057)
  t472 = extract<47:40>(v2057)
  t473 = extract<39:32>(v2057)
  t474 = extract<31:24>(v2057)
  t475 = extract<23:16>(v2057)
  t476 = extract<15:8>(v2057)
  t477 = extract<63:56>(v2403)
  t478 = extract<55:48>(v2403)
  t479 = extract<47:40>(v2403)
  t480 = extract<39:32>(v2403)
  t481 = extract<31:24>(v2403)
  t482 = extract<23:16>(v2403)
  t483 = extract<15:8>(v2403)
  t484 = extract<63:56>(v2059)
  t485 = extract<55:48>(v2059)
  t486 = extract<47:40>(v2059)
  t487 = extract<39:32>(v2059)
  t488 = extract<31:24>(v2059)
  t489 = extract<23:16>(v2059)
  t490 = extract<15:8>(v2059)
  t491 = extract<63:56>(v2049)
  t492 = extract<55:48>(v2049)
  t493 = extract<47:40>(v2049)
  t494 = extract<39:32>(v2049)
  t495 = extract<31:24>(v2049)
  t496 = extract<23:16>(v2049)
  t497 = extract<15:8>(v2049)
  t498 = extract<63:56>(v3570)
  t499 = extract<55:48>(v3570)
  t500 = extract<47:40>(v3570)
  t501 = extract<39:32>(v3570)
  t502 = extract<31:24>(v3570)
  t503 = extract<23:16>(v3570)
  t504 = extract<15:8>(v3570)
  t505 = extract<63:56>(v3583)
  t506 = extract<55:48>(v3583)
  t507 = extract<47:40>(v3583)
  t508 = extract<39:32>(v3583)
  t509 = extract<31:24>(v3583)
  t510 = extract<23:16>(v3583)
  t511 = extract<15:8>(v3583)
  t512 = extract<63:56>(v3611)
  t513 = extract<55:48>(v3611)
  t514 = extract<47:40>(v3611)
  t515 = extract<39:32>(v3611)
  t516 = extract<31:24>(v3611)
  t517 = extract<23:16>(v3611)
  t518 = extract<15:8>(v3611)
  t519 = extract<63:56>(v3624)
  t520 = extract<55:48>(v3624)
  t521 = extract<47:40>(v3624)
  t522 = extract<39:32>(v3624)
  t523 = extract<31:24>(v3624)
  t524 = extract<23:16>(v3624)
  t525 = extract<15:8>(v3624)
  t526 = extract<63:56>(v3637)
  t527 = extract<55:48>(v3637)
  t528 = extract<47:40>(v3637)
  t529 = extract<39:32>(v3637)
  t530 = extract<31:24>(v3637)
  t531 = extract<23:16>(v3637)
  t532 = extract<15:8>(v3637)
  t533 = extract<63:56>(v3650)
  t534 = extract<55:48>(v3650)
  t535 = extract<47:40>(v3650)
  t536 = extract<39:32>(v3650)
  t537 = extract<31:24>(v3650)
  t538 = extract<23:16>(v3650)
  t539 = extract<15:8>(v3650)
  t540 = extract<63:56>(v4638)
  t541 = extract<55:48>(v4638)
  t542 = extract<47:40>(v4638)
  t543 = extract<39:32>(v4638)
  t544 = extract<31:24>(v4638)
  t545 = extract<23:16>(v4638)
  t546 = extract<15:8>(v4638)
  t547 = extract<63:56>(v4718)
  t548 = extract<55:48>(v4718)
  t549 = extract<47:40>(v4718)
  t550 = extract<39:32>(v4718)
  t551 = extract<31:24>(v4718)
  t552 = extract<23:16>(v4718)
  t553 = extract<15:8>(v4718)
  t554 = extract<31:0>(v5006)
  t555 = (v5013 & 0x823edeb)
  t556 = (v4988 - v4981)
  t557 = extract<31:0>(v4997)
  t558 = extract<63:56>(v4997)
  t559 = extract<55:48>(v4997)
  t560 = extract<47:40>(v4997)
  t561 = extract<39:32>(v4997)
  t562 = extract<31:24>(v4997)
  t563 = extract<23:16>(v4997)
  t564 = extract<15:8>(v4997)
  t565 = (v5032 + zext<?>(v5026))
  t566 = (v4988 - v5055)
  t567 = (v5046 - (v5016 + zext<?>(v5064)))
  t568 = (v5070 + 0x1411f6f5)
  t569 = extract<63:56>(v5095)
  t570 = extract<55:48>(v5095)
  t571 = extract<47:40>(v5095)
  t572 = extract<39:32>(v5095)
  t573 = extract<31:24>(v5095)
  t574 = extract<23:16>(v5095)
  t575 = extract<15:8>(v5095)
  t576 = extract<31:0>(v4936)
  t577 = (v5189 & 0x4d9419ae)
  t578 = (v5192 + v5192)
  t579 = (v5238 & 0x1f5d42b0)
  t580 = (v5249 - v5231)
  t581 = (extract<31:0>(v5271) | v5241)
  t582 = (v5231 - v5209)
  t583 = (v5289 + zext<?>(v5283))
  t584 = (v5292 - v5273)
  t585 = (v5301 + 0x1faea158)
  t586 = extract<63:56>(v5326)
  t587 = extract<55:48>(v5326)
  t588 = extract<47:40>(v5326)
  t589 = extract<39:32>(v5326)
  t590 = extract<31:24>(v5326)
  t591 = extract<23:16>(v5326)
  t592 = extract<15:8>(v5326)
  t593 = (extract<31:0>(v5473) & extract<31:0>(v5006))
  t594 = extract<63:56>(v5006)
  t595 = extract<55:48>(v5006)
  t596 = extract<47:40>(v5006)
  t597 = extract<39:32>(v5006)
  t598 = extract<31:24>(v5006)
  t599 = extract<23:16>(v5006)
  t600 = extract<15:8>(v5006)
  t601 = (v5457 - v5450)
  t602 = ((extract<31:0>(v5466) + extract<31:0>(v5507)) + zext<?>(v5501))
  t603 = (v5457 - v5518)
  t604 = (v5509 - (v5480 + zext<?>(v5527)))
  t605 = (v5741 & 0x192d105)
  t606 = (v5734 - v5697)
  t607 = extract<31:0>(v5507)
  t608 = (v5760 + zext<?>(v5754))
  t609 = (v5734 - v5772)
  t610 = (v5763 - (v5744 + zext<?>(v5781)))
  t611 = (v5787 + 0x10c96882)
  t612 = extract<63:56>(v5549)
  t613 = extract<55:48>(v5549)
  t614 = extract<47:40>(v5549)
  t615 = extract<39:32>(v5549)
  t616 = extract<31:24>(v5549)
  t617 = extract<23:16>(v5549)
  t618 = extract<15:8>(v5549)
  t619 = extract<63:56>(v6535)
  t620 = extract<55:48>(v6535)
  t621 = extract<47:40>(v6535)
  t622 = extract<39:32>(v6535)
  t623 = extract<31:24>(v6535)
  t624 = extract<23:16>(v6535)
  t625 = extract<15:8>(v6535)
  t626 = extract<63:56>(v5812)
  t627 = extract<55:48>(v5812)
  t628 = extract<47:40>(v5812)
  t629 = extract<39:32>(v5812)
  t630 = extract<31:24>(v5812)
  t631 = extract<23:16>(v5812)
  t632 = extract<15:8>(v5812)
  t633 = (0x2192d105 & extract<31:0>(v5006))
  t634 = (v8664 - v8657)
  t635 = ((0x10c96882 + extract<31:0>(v4997)) + zext<?>(v8697))
  t636 = (v8664 - v8712)
  t637 = (v8703 - (v8687 + zext<?>(v8721)))
  t638 = extract<63:56>(v8831)
  t639 = extract<55:48>(v8831)
  t640 = extract<47:40>(v8831)
  t641 = extract<39:32>(v8831)
  t642 = extract<31:24>(v8831)
  t643 = extract<23:16>(v8831)
  t644 = extract<15:8>(v8831)
  t645 = extract<63:56>(v9130)
  t646 = extract<55:48>(v9130)
  t647 = extract<47:40>(v9130)
  t648 = extract<39:32>(v9130)
  t649 = extract<31:24>(v9130)
  t650 = extract<23:16>(v9130)
  t651 = extract<15:8>(v9130)
  t652 = extract<63:56>(v9275)
  t653 = extract<55:48>(v9275)
  t654 = extract<47:40>(v9275)
  t655 = extract<39:32>(v9275)
  t656 = extract<31:24>(v9275)
  t657 = extract<23:16>(v9275)
  t658 = extract<15:8>(v9275)
  t659 = extract<63:56>(v9333)
  t660 = extract<55:48>(v9333)
  t661 = extract<47:40>(v9333)
  t662 = extract<39:32>(v9333)
  t663 = extract<31:24>(v9333)
  t664 = extract<23:16>(v9333)
  t665 = extract<15:8>(v9333)
  t666 = (extract<31:0>(v9361) & 0x1d9b9b59)
  t667 = (v9354 - v9313)
  t668 = (extract<31:0>(v9379) + zext<?>(v9373))
  t669 = (v9354 - v9390)
  t670 = (v9381 - (v9363 + zext<?>(v9399)))
  t671 = (v9405 + 0x1ecdcdac)
  t672 = extract<63:56>(v9479)
  t673 = extract<55:48>(v9479)
  t674 = extract<47:40>(v9479)
  t675 = extract<39:32>(v9479)
  t676 = extract<31:24>(v9479)
  t677 = extract<23:16>(v9479)
  t678 = extract<15:8>(v9479)
  t679 = extract<63:56>(v9623)
  t680 = extract<55:48>(v9623)
  t681 = extract<47:40>(v9623)
  t682 = extract<39:32>(v9623)
  t683 = extract<31:24>(v9623)
  t684 = extract<23:16>(v9623)
  t685 = extract<15:8>(v9623)
  t686 = extract<63:56>(v9716)
  t687 = extract<55:48>(v9716)
  t688 = extract<47:40>(v9716)
  t689 = extract<39:32>(v9716)
  t690 = extract<31:24>(v9716)
  t691 = extract<23:16>(v9716)
  t692 = extract<15:8>(v9716)
  t693 = (extract<31:0>(v9765) - 0x894f6279)
  t694 = (v9767 - 0xd154d1e8)
  t695 = (0x894f6279 + v9806)
  t696 = (0x8670b8f3 - v9921)
  t697 = (v9932 - 0xd154d1e8)
  t698 = (v9806 + v9941)
  t699 = (v9806 - v9954)
  t700 = (0x5aa43461 - v9921)
  t701 = (v9974 - 0xd154d1e8)
  t702 = (v9921 + 0xd154d1e8)
  t703 = (v9983 - v9941)
  t704 = (v9992 + v9941)
  t705 = (v9963 - v10001)
  t706 = (v10010 + v10001)
  t707 = (v10032 + v10023)
  t708 = extract<31:24>(v10105)
  t709 = extract<23:16>(v10105)
  t710 = extract<15:8>(v10105)
  t711 = extract<63:56>(v10877)
  t712 = extract<55:48>(v10877)
  t713 = extract<47:40>(v10877)
  t714 = extract<39:32>(v10877)
  t715 = extract<31:24>(v10877)
  t716 = extract<23:16>(v10877)
  t717 = extract<15:8>(v10877)
  t718 = extract<63:56>(v10890)
  t719 = extract<55:48>(v10890)
  t720 = extract<47:40>(v10890)
  t721 = extract<39:32>(v10890)
  t722 = extract<31:24>(v10890)
  t723 = extract<23:16>(v10890)
  t724 = extract<15:8>(v10890)
  t725 = extract<63:56>(v10903)
  t726 = extract<55:48>(v10903)
  t727 = extract<47:40>(v10903)
  t728 = extract<39:32>(v10903)
  t729 = extract<31:24>(v10903)
  t730 = extract<23:16>(v10903)
  t731 = extract<15:8>(v10903)
  t732 = extract<63:56>(v10916)
  t733 = extract<55:48>(v10916)
  t734 = extract<47:40>(v10916)
  t735 = extract<39:32>(v10916)
  t736 = extract<31:24>(v10916)
  t737 = extract<23:16>(v10916)
  t738 = extract<15:8>(v10916)
  t739 = extract<63:56>(v10929)
  t740 = extract<55:48>(v10929)
  t741 = extract<47:40>(v10929)
  t742 = extract<39:32>(v10929)
  t743 = extract<31:24>(v10929)
  t744 = extract<23:16>(v10929)
  t745 = extract<15:8>(v10929)
  t746 = extract<63:56>(v10942)
  t747 = extract<55:48>(v10942)
  t748 = extract<47:40>(v10942)
  t749 = extract<39:32>(v10942)
  t750 = extract<31:24>(v10942)
  t751 = extract<23:16>(v10942)
  t752 = extract<15:8>(v10942)
  t753 = extract<63:56>(v10955)
  t754 = extract<55:48>(v10955)
  t755 = extract<47:40>(v10955)
  t756 = extract<39:32>(v10955)
  t757 = extract<31:24>(v10955)
  t758 = extract<23:16>(v10955)
  t759 = extract<15:8>(v10955)
  t760 = extract<7:0>(v10105)
  t761 = extract<63:56>(v12035)
  t762 = extract<55:48>(v12035)
  t763 = extract<47:40>(v12035)
  t764 = extract<39:32>(v12035)
  t765 = extract<31:24>(v12035)
  t766 = extract<23:16>(v12035)
  t767 = extract<15:8>(v12035)
  t768 = extract<63:56>(v12048)
  t769 = extract<55:48>(v12048)
  t770 = extract<47:40>(v12048)
  t771 = extract<39:32>(v12048)
  t772 = extract<31:24>(v12048)
  t773 = extract<23:16>(v12048)
  t774 = extract<15:8>(v12048)
  t775 = extract<63:56>(v12087)
  t776 = extract<55:48>(v12087)
  t777 = extract<47:40>(v12087)
  t778 = extract<39:32>(v12087)
  t779 = extract<31:24>(v12087)
  t780 = extract<23:16>(v12087)
  t781 = extract<15:8>(v12087)
  t782 = extract<63:56>(v12100)
  t783 = extract<55:48>(v12100)
  t784 = extract<47:40>(v12100)
  t785 = extract<39:32>(v12100)
  t786 = extract<31:24>(v12100)
  t787 = extract<23:16>(v12100)
  t788 = extract<15:8>(v12100)
  t789 = extract<63:56>(v15240)
  t790 = extract<55:48>(v15240)
  t791 = extract<47:40>(v15240)
  t792 = extract<39:32>(v15240)
  t793 = extract<31:24>(v15240)
  t794 = extract<23:16>(v15240)
  t795 = extract<15:8>(v15240)
  t796 = (v15335 - v15342)
  t797 = (extract<31:0>(v15354) & extract<31:0>(v15282))
  t798 = extract<63:56>(v15357)
  t799 = extract<55:48>(v15357)
  t800 = extract<47:40>(v15357)
  t801 = extract<39:32>(v15357)
  t802 = extract<31:24>(v15356)
  t803 = extract<23:16>(v15356)
  t804 = extract<15:8>(v15356)
  t805 = extract<63:56>(v16595)
  t806 = extract<55:48>(v16595)
  t807 = extract<47:40>(v16595)
  t808 = extract<39:32>(v16595)
  t809 = extract<31:24>(v16595)
  t810 = extract<23:16>(v16595)
  t811 = extract<15:8>(v16595)
  t812 = extract<63:56>(v16731)
  t813 = extract<55:48>(v16731)
  t814 = extract<47:40>(v16731)
  t815 = extract<39:32>(v16731)
  t816 = extract<31:24>(v16731)
  t817 = extract<23:16>(v16731)
  t818 = extract<15:8>(v16731)
  t819 = extract<63:56>(v19602)
  t820 = extract<55:48>(v19602)
  t821 = extract<47:40>(v19602)
  t822 = extract<39:32>(v19602)
  t823 = extract<31:24>(v19602)
  t824 = extract<23:16>(v19602)
  t825 = extract<15:8>(v19602)
  t826 = extract<63:56>(v19615)
  t827 = extract<55:48>(v19615)
  t828 = extract<47:40>(v19615)
  t829 = extract<39:32>(v19615)
  t830 = extract<31:24>(v19615)
  t831 = extract<23:16>(v19615)
  t832 = extract<15:8>(v19615)
  t833 = extract<63:56>(v19908)
  t834 = extract<55:48>(v19908)
  t835 = extract<47:40>(v19908)
  t836 = extract<39:32>(v19908)
  t837 = extract<31:24>(v19908)
  t838 = extract<23:16>(v19908)
  t839 = extract<15:8>(v19908)
  t840 = extract<63:56>(v20068)
  t841 = extract<55:48>(v20068)
  t842 = extract<47:40>(v20068)
  t843 = extract<39:32>(v20068)
  t844 = extract<31:24>(v20068)
  t845 = extract<23:16>(v20068)
  t846 = extract<15:8>(v20068)
  t847 = (0xfbe03367 - extract<31:0>(v20099))
  t848 = (v20205 + extract<31:0>(v20099))
  t849 = (0x706a2961 - v20218)
  t850 = (0x1 - v20218)
  t851 = (0x46221a5c - v20218)
  t852 = extract<31:24>(v20218)
  t853 = extract<23:16>(v20218)
  t854 = extract<15:8>(v20218)
  t855 = (0xcd285f13 - extract<31:0>(v20331))
  t856 = (v20345 + extract<31:0>(v20331))
  t857 = (0x7e144176 - v20358)
  t858 = (0xe1024a9f - v20358)
  t859 = (0xb3f59f1f - v20358)
  t860 = extract<31:24>(v20358)
  t861 = extract<23:16>(v20358)
  t862 = extract<15:8>(v20358)
  t863 = extract<63:56>(v20761)
  t864 = extract<55:48>(v20761)
  t865 = extract<47:40>(v20761)
  t866 = extract<39:32>(v20761)
  t867 = extract<31:24>(v20761)
  t868 = extract<23:16>(v20761)
  t869 = extract<15:8>(v20761)
  t870 = extract<31:0>(v20787)
  t871 = (v20791 & 0xfffff)
  t872 = (v20794 << 0x3)
  t873 = extract<63:56>(v20803)
  t874 = extract<55:48>(v20803)
  t875 = extract<47:40>(v20803)
  t876 = extract<39:32>(v20803)
  t877 = extract<31:24>(v20802)
  t878 = extract<23:16>(v20802)
  t879 = extract<15:8>(v20802)
  t880 = extract<63:56>(v20787)
  t881 = extract<55:48>(v20787)
  t882 = extract<47:40>(v20787)
  t883 = extract<39:32>(v20787)
  t884 = extract<31:24>(v20787)
  t885 = extract<23:16>(v20787)
  t886 = extract<15:8>(v20787)
  t887 = extract<63:56>(v20847)
  t888 = extract<55:48>(v20847)
  t889 = extract<47:40>(v20847)
  t890 = extract<39:32>(v20847)
  t891 = extract<31:24>(v20847)
  t892 = extract<23:16>(v20847)
  t893 = extract<15:8>(v20847)
  t894 = extract<31:0>((v20847 * 0x8))
  t895 = extract<63:56>(v20891)
  t896 = extract<55:48>(v20891)
  t897 = extract<47:40>(v20891)
  t898 = extract<39:32>(v20891)
  t899 = extract<31:24>(v20891)
  t900 = extract<23:16>(v20891)
  t901 = extract<15:8>(v20891)
  t902 = extract<63:56>(v20759)
  t903 = extract<55:48>(v20759)
  t904 = extract<47:40>(v20759)
  t905 = extract<39:32>(v20759)
  t906 = extract<31:24>(v20759)
  t907 = extract<23:16>(v20759)
  t908 = extract<15:8>(v20759)
  t909 = (v20778 - v20913)
  t910 = (v20959 - 0x10)
  t911 = ((extract<31:0>(v20957) + extract<31:0>(v20933)) + zext<?>(v20968))
  t912 = extract<63:56>(v20992)
  t913 = extract<55:48>(v20992)
  t914 = extract<47:40>(v20992)
  t915 = extract<39:32>(v20992)
  t916 = extract<31:24>(v20992)
  t917 = extract<23:16>(v20992)
  t918 = extract<15:8>(v20992)
  t919 = (extract<31:0>(v20868) >> 0x14)
  t920 = (extract<31:0>(v20983) >> 0x14)
  t921 = extract<63:56>(v21023)
  t922 = extract<55:48>(v21023)
  t923 = extract<47:40>(v21023)
  t924 = extract<39:32>(v21023)
  t925 = extract<31:24>(v21022)
  t926 = extract<23:16>(v21022)
  t927 = extract<15:8>(v21022)
  t928 = (extract<31:0>(v21041) << 0x17)
  t929 = (v20898 - v20821)
  t930 = extract<63:56>(v21059)
  t931 = extract<55:48>(v21059)
  t932 = extract<47:40>(v21059)
  t933 = extract<39:32>(v21059)
  t934 = extract<31:24>(v21059)
  t935 = extract<23:16>(v21059)
  t936 = extract<15:8>(v21059)
  t937 = extract<31:0>((v21059 + v20975))
  t938 = (v21095 - v21097)
  t939 = (v21095 - v21111)
  t940 = extract<31:0>(v21395)
  t941 = extract<63:56>(v21477)
  t942 = extract<55:48>(v21477)
  t943 = extract<47:40>(v21477)
  t944 = extract<39:32>(v21477)
  t945 = extract<31:24>(v21477)
  t946 = extract<23:16>(v21477)
  t947 = extract<15:8>(v21477)
  t948 = extract<63:56>(v21490)
  t949 = extract<55:48>(v21490)
  t950 = extract<47:40>(v21490)
  t951 = extract<39:32>(v21490)
  t952 = extract<31:24>(v21490)
  t953 = extract<23:16>(v21490)
  t954 = extract<15:8>(v21490)
  t955 = extract<63:56>(v21503)
  t956 = extract<55:48>(v21503)
  t957 = extract<47:40>(v21503)
  t958 = extract<39:32>(v21503)
  t959 = extract<31:24>(v21503)
  t960 = extract<23:16>(v21503)
  t961 = extract<15:8>(v21503)
  t962 = extract<63:56>(v21516)
  t963 = extract<55:48>(v21516)
  t964 = extract<47:40>(v21516)
  t965 = extract<39:32>(v21516)
  t966 = extract<31:24>(v21516)
  t967 = extract<23:16>(v21516)
  t968 = extract<15:8>(v21516)
  t969 = extract<63:56>(v21529)
  t970 = extract<55:48>(v21529)
  t971 = extract<47:40>(v21529)
  t972 = extract<39:32>(v21529)
  t973 = extract<31:24>(v21529)
  t974 = extract<23:16>(v21529)
  t975 = extract<15:8>(v21529)
  t976 = extract<63:56>(v21557)
  t977 = extract<55:48>(v21557)
  t978 = extract<47:40>(v21557)
  t979 = extract<39:32>(v21557)
  t980 = extract<31:24>(v21557)
  t981 = extract<23:16>(v21557)
  t982 = extract<15:8>(v21557)
  t983 = extract<63:56>(v21570)
  t984 = extract<55:48>(v21570)
  t985 = extract<47:40>(v21570)
  t986 = extract<39:32>(v21570)
  t987 = extract<31:24>(v21570)
  t988 = extract<23:16>(v21570)
  t989 = extract<15:8>(v21570)
  t990 = extract<63:56>(v21583)
  t991 = extract<55:48>(v21583)
  t992 = extract<47:40>(v21583)
  t993 = extract<39:32>(v21583)
  t994 = extract<31:24>(v21583)
  t995 = extract<23:16>(v21583)
  t996 = extract<15:8>(v21583)
  t997 = extract<63:56>(v21622)
  t998 = extract<55:48>(v21622)
  t999 = extract<47:40>(v21622)
  t1000 = extract<39:32>(v21622)
  t1001 = extract<31:24>(v21622)
  t1002 = extract<23:16>(v21622)
  t1003 = extract<15:8>(v21622)
  t1004 = extract<63:56>(v21635)
  t1005 = extract<55:48>(v21635)
  t1006 = extract<47:40>(v21635)
  t1007 = extract<39:32>(v21635)
  t1008 = extract<31:24>(v21635)
  t1009 = extract<23:16>(v21635)
  t1010 = extract<15:8>(v21635)
  t1011 = (v21095 - v21691)
  t1012 = (v21095 - v21721)
  t1013 = (((v21101 == 1) ? 0x1 : 0x0) | (((~(v21732) & ~(v21736)) == 1) ? 0x1 : 0x0))
  t1014 = zext<?>(v21786)
  t1015 = extract<63:56>(v22358)
  t1016 = extract<55:48>(v22358)
  t1017 = extract<47:40>(v22358)
  t1018 = extract<39:32>(v22358)
  t1019 = extract<31:24>(v22358)
  t1020 = extract<23:16>(v22358)
  t1021 = extract<15:8>(v22358)
  t1022 = extract<63:56>(v22378)
  t1023 = extract<55:48>(v22378)
  t1024 = extract<47:40>(v22378)
  t1025 = extract<39:32>(v22378)
  t1026 = extract<31:24>(v22378)
  t1027 = extract<23:16>(v22378)
  t1028 = extract<15:8>(v22378)
  t1029 = extract<63:56>(v21794)
  t1030 = extract<55:48>(v21794)
  t1031 = extract<47:40>(v21794)
  t1032 = extract<39:32>(v21794)
  t1033 = extract<31:24>(v21787)
  t1034 = extract<23:16>(v21787)
  t1035 = extract<15:8>(v21787)
  t1036 = extract<31:0>(v21095)
  t1037 = (v22734 ^ 0xf83f7746)
  t1038 = (v22737 + 0xaa487aec)
  t1039 = extract<31:24>(v22745)
  t1040 = extract<23:16>(v22745)
  t1041 = extract<15:8>(v22745)
  t1042 = extract<63:56>(v22930)
  t1043 = extract<55:48>(v22930)
  t1044 = extract<47:40>(v22930)
  t1045 = extract<39:32>(v22930)
  t1046 = extract<31:24>(v22930)
  t1047 = extract<23:16>(v22930)
  t1048 = extract<15:8>(v22930)
  t1049 = (v21095 - v22967)
  t1050 = extract<63:56>(v22960)
  t1051 = extract<55:48>(v22960)
  t1052 = extract<47:40>(v22960)
  t1053 = extract<39:32>(v22960)
  t1054 = extract<31:24>(v22960)
  t1055 = extract<23:16>(v22960)
  t1056 = extract<15:8>(v22960)
  t1057 = extract<63:56>(v23893)
  t1058 = extract<55:48>(v23893)
  t1059 = extract<47:40>(v23893)
  t1060 = extract<39:32>(v23893)
  t1061 = extract<31:24>(v23893)
  t1062 = extract<23:16>(v23893)
  t1063 = extract<15:8>(v23893)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400b01af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14107597e: mov rbp, rsp
    rbp = v2770;

    // 0x141075988: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141075990: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14107599f: mov rdx, r13
    rdx = v2796;

    // 0x1410759a2: sub rdx, rax
    rdx = v2798;

    // 0x1410759af: mov rdi, rax
    rdi = v2792;

    // 0x1410759b2: mov rbx, rax
    rbx = v2792;

    // 0x1410759b5: xor rdi, rsi
    rdi = v2808;

    // 0x1410759bc: mov rcx, rdi
    rcx = v2821;

    // 0x1410759c3: mov rax, rdi
    rax = v2821;

    // 0x1410759da: mov r8, rbx
    r8 = v2812;

    // 0x1410759dd: xor r8, rdi
    r8 = v2857;

    // 0x1410759e4: mov rcx, r8
    rcx = v2868;

    // 0x1410759eb: mov r9, r8
    r9 = v2868;

    // 0x141075a03: mov r11, r9
    r11 = v2908;

    // 0x141075a10: mov r8, rbx
    r8 = v2812;

    // 0x141075a13: xor r8, rdi
    r8 = v2921;

    // 0x141075a1a: mov rcx, r8
    rcx = v2932;

    // 0x141075a21: mov r9, r8
    r9 = v2932;

    // 0x141075a60: mov r8, rbx
    r8 = v2812;

    // 0x141075a63: xor r8, rdi
    r8 = v3008;

    // 0x141075a6a: mov rcx, r8
    rcx = v3019;

    // 0x141075a71: mov r9, r8
    r9 = v3019;

    // 0x141075a9d: or rax, rsi
    rax = v2963;

    // 0x141075aa9: mov rax, rdi
    rax = v3096;

    // 0x141075aac: imul rax, rdx
    rax = v2800;

    // 0x141075ae3: mov r10, rbx
    r10 = v2812;

    // 0x141075ae6: mov rdi, rbx
    rdi = v2812;

    // 0x141075ae9: xor rdi, rsi
    rdi = v3164;

    // 0x141075af0: mov rcx, rdi
    rcx = v3177;

    // 0x141075af7: mov rbx, rdi
    rbx = v3177;

    // 0x141075b0b: mov r9, r10
    r9 = v3166;

    // 0x141075b0e: mov r14, r10
    r14 = v3166;

    // 0x141075b11: xor r9, r8
    r9 = v3206;

    // 0x141075b18: mov rcx, r9
    rcx = v3219;

    // 0x141075b1f: mov r10, r9
    r10 = v3219;

    // 0x141075b3a: mov r9, rbx
    r9 = v3255;

    // 0x141075b57: mov rdi, r14
    rdi = v3210;

    // 0x141075b5a: xor rdi, rsi
    rdi = v3291;

    // 0x141075b61: mov rcx, rdi
    rcx = v3302;

    // 0x141075b68: mov r8, rdi
    r8 = v3302;

    // 0x141075b79: mov r10, r9
    r10 = v3277;

    // 0x141075ba1: mov r8, r14
    r8 = v3210;

    // 0x141075ba8: xor r8, rdi
    r8 = v3374;

    // 0x141075baf: mov rcx, r8
    rcx = v3396;

    // 0x141075bb6: mov r9, r8
    r9 = v3396;

    // 0x141075bfc: imul rdx, rcx
    rdx = v2800;

    // 0x141075c03: add rax, r14
    rax = v3116;

    // 0x141075c15: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141075c2c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141075c38: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141075c44: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141075c4c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141075c5b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141075c6a: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141075c79: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141075c88: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141075ca5: mov rdx, r10
    rdx = v3663;

    // 0x141075ca8: xor rdx, rax
    rdx = v3665;

    // 0x141075caf: mov rcx, rdx
    rcx = v3676;

    // 0x141075cb6: mov rsi, rdx
    rsi = v3676;

    // 0x141075cc7: mov rdi, rsi
    rdi = v3712;

    // 0x141075cd4: mov rdx, r10
    rdx = v3663;

    // 0x141075cd7: xor rdx, rax
    rdx = v3718;

    // 0x141075cde: mov rcx, rdx
    rcx = v3729;

    // 0x141075ce5: mov rsi, rdx
    rsi = v3729;

    // 0x141075cf9: mov r8, rdi
    r8 = v3716;

    // 0x141075d09: mov rbx, rax
    rbx = v3780;

    // 0x141075d1d: mov rdx, r10
    rdx = v3663;

    // 0x141075d20: xor rdx, rax
    rdx = v3800;

    // 0x141075d27: mov rcx, rdx
    rcx = v3811;

    // 0x141075d2e: mov rdi, rdx
    rdi = v3811;

    // 0x141075d49: mov r12, qword ptr [rbp - 0x10]
    r12 = v2794;

    // 0x141075d63: mov rax, r8
    rax = v3776;

    // 0x141075d90: mov r8, r10
    r8 = v3663;

    // 0x141075d93: xor r8, rdi
    r8 = v3929;

    // 0x141075d9a: mov rcx, r8
    rcx = v3940;

    // 0x141075da1: mov r9, r8
    r9 = v3940;

    // 0x141075dd4: or rsi, rbx
    rsi = v3787;

    // 0x141075de3: or rdi, qword ptr [rbp - 0x70]
    rdi = v4027;

    // 0x141075df3: imul rcx, rdi
    rcx = v4074;

    // 0x141075e0a: imul rdx, r15
    rdx = v4098;

    // 0x141075e38: mov rdi, r10
    rdi = v3663;

    // 0x141075e3b: mov r9, r10
    r9 = v3663;

    // 0x141075e3e: xor r9, rax
    r9 = v4161;

    // 0x141075e45: mov rcx, r9
    rcx = v4174;

    // 0x141075e4c: mov rsi, r9
    rsi = v4174;

    // 0x141075e63: xor r10, r9
    r10 = v4210;

    // 0x141075e6a: mov rcx, r10
    rcx = v4219;

    // 0x141075e71: mov rdx, r10
    rdx = v4219;

    // 0x141075e89: mov rax, rdx
    rax = v4259;

    // 0x141075eb8: mov r10, rdi
    r10 = v4163;

    // 0x141075ebf: xor rdi, rsi
    rdi = v4310;

    // 0x141075ec6: mov rcx, rdi
    rcx = v4332;

    // 0x141075ecd: mov r9, rdi
    r9 = v4332;

    // 0x141075ee1: mov rsi, rax
    rsi = v4270;

    // 0x141075f10: mov rdi, r10
    rdi = v4312;

    // 0x141075f13: xor rdi, rax
    rdi = v4430;

    // 0x141075f1a: mov rcx, rdi
    rcx = v4441;

    // 0x141075f21: mov r10, rdi
    r10 = v4441;

    // 0x141075f74: mov r11, r14
    r11 = v3596;

    // 0x141075fa0: imul rbx, rax
    rbx = v4153;

    // 0x141075fa4: mov r10, rax
    r10 = v4611;

    // 0x141075faa: mov r9, qword ptr [rbp - 0x18]
    r9 = v3162;

    // 0x141075fae: imul rcx, r9
    rcx = v4624;

    // 0x141075fb2: mov rax, qword ptr [rbp - 0xa8]
    rax = v3611;

    // 0x141075fc7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2794;

    // 0x141075fce: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3862;

    // 0x141075fd2: mov rcx, rbx
    rcx = v4662;

    // 0x141075ff5: imul rdx, r10
    rdx = v4676;

    // 0x141075ffc: imul rcx, r9
    rcx = v4706;

    // 0x141076000: mov rax, qword ptr [rbp - 0xb0]
    rax = v3624;

    // 0x141076018: mov rdx, rbx
    rdx = v4662;

    // 0x14107605c: mov r13, r10
    r13 = v4622;

    // 0x14107605f: imul rax, r10
    rax = v4752;

    // 0x141076065: mov r10, rsi
    r10 = v4653;

    // 0x14107606e: mov rsi, r8
    rsi = v4797;

    // 0x141076077: imul rdx, r9
    rdx = v4850;

    // 0x14107608c: mov r14, r10
    r14 = v4824;

    // 0x14107608f: mov rax, rbx
    rax = v4662;

    // 0x1410760b2: imul rdx, r13
    rdx = v4896;

    // 0x1410760c3: mov r12, qword ptr [rbp - 0x48]
    r12 = v3583;

    // 0x1410760c7: and rdx, r12
    rdx = t1;

    // 0x1410760ca: add rdx, rdx
    rdx = t2;

    // 0x1410760d7: add rcx, r12
    rcx = t3;

    // 0x1410760da: mov rsi, rcx
    rsi = v4955;

    // 0x1410760dd: sub rcx, rdx
    rcx = t4;

    // 0x1410760e0: imul rax, r9
    rax = v4926;

    // 0x1410760ee: mov rdx, r12
    rdx = v4936;

    // 0x1410760f1: and rdx, r15
    rdx = t5;

    // 0x1410760f4: and rsi, r15
    rsi = t6;

    // 0x1410760f7: mov r9, r12
    r9 = v4936;

    // 0x1410760fa: shr r9, 0x23
    r9 = t7;

    // 0x1410760fe: mov r10, r12
    r10 = v4936;

    // 0x141076101: shr r10, 0x22
    r10 = t8;

    // 0x141076105: mov edi, r10d
    rdi = t9;

    // 0x141076108: and edi, 0x823edeb
    rdi = t10;

    // 0x141076111: mov edx, r9d
    rdx = t11;

    // 0x141076118: adc edx, 0
    rdx = t12;

    // 0x14107611b: and rcx, r15
    rcx = t13;

    // 0x141076121: sbb edx, edi
    rdx = t14;

    // 0x141076123: add edx, 0x1411f6f5
    rdx = t15;

    // 0x141076129: shl rdx, 0x23
    rdx = t16;

    // 0x14107612d: or rdx, rcx
    rdx = t17;

    // 0x141076145: mov r15, r14
    r15 = v4882;

    // 0x141076148: mov rax, rbx
    rax = v4662;

    // 0x14107614b: mov r14, rbx
    r14 = v4662;

    // 0x14107616e: imul rdx, r13
    rdx = v5140;

    // 0x141076179: mov edx, r12d
    rdx = t18;

    // 0x14107617c: and edx, 0x4d9419ae
    rdx = t19;

    // 0x141076182: add edx, edx
    rdx = t20;

    // 0x141076189: lea rcx, [r12 + rsi]
    rcx = t21;

    // 0x14107618d: mov rdi, rcx
    rdi = v5211;

    // 0x141076190: sub rcx, rdx
    rcx = t22;

    // 0x141076193: mov r8, qword ptr [rbp - 0x18]
    r8 = v3162;

    // 0x141076197: imul rax, r8
    rax = v5181;

    // 0x1410761a5: and rdi, rbx
    rdi = t23;

    // 0x1410761a8: mov edx, r10d
    rdx = t24;

    // 0x1410761ab: and edx, 0x1f5d42b0
    rdx = t25;

    // 0x1410761b1: and rcx, rbx
    rcx = t26;

    // 0x1410761b9: seta bl
    rbx = t27;

    // 0x1410761bc: or ebx, edx
    rbx = t28;

    // 0x1410761c1: mov edx, r9d
    rdx = t29;

    // 0x1410761c4: adc edx, 0
    rdx = t30;

    // 0x1410761c7: sub edx, ebx
    rdx = t31;

    // 0x1410761c9: add edx, 0x1faea158
    rdx = t32;

    // 0x1410761cf: shl rdx, 0x23
    rdx = t33;

    // 0x1410761d3: or rdx, rcx
    rdx = t34;

    // 0x1410761e8: mov rbx, r15
    rbx = v5124;

    // 0x1410761ee: mov rdi, r14
    rdi = v5128;

    // 0x1410761f1: mov rcx, r14
    rcx = v5128;

    // 0x141076214: imul rdx, r13
    rdx = v5371;

    // 0x14107621b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3650;

    // 0x141076222: mov rax, rsi
    rax = v5409;

    // 0x141076225: and rax, r12
    rax = t35;

    // 0x141076228: add rax, rax
    rax = t36;

    // 0x14107622b: lea rcx, [rsi + r12]
    rcx = t37;

    // 0x14107622f: mov r9, r12
    r9 = v4936;

    // 0x141076232: mov rdx, rcx
    rdx = v5428;

    // 0x141076235: sub rcx, rax
    rcx = t38;

    // 0x141076238: imul r15, r8
    r15 = v5401;

    // 0x14107623c: mov rax, rsi
    rax = v5409;

    // 0x141076249: and rax, r12
    rax = t39;

    // 0x14107624c: and rdx, r12
    rdx = t40;

    // 0x14107624f: mov r14, rsi
    r14 = v5409;

    // 0x141076252: shr r14, 0x23
    r14 = t41;

    // 0x141076256: shr rsi, 0x22
    rsi = t42;

    // 0x14107625a: and esi, r10d
    rsi = t43;

    // 0x141076267: mov r8, qword ptr [rbp - 0x58]
    r8 = v4997;

    // 0x14107626b: adc r14d, r8d
    r14 = t44;

    // 0x14107626e: and rcx, r12
    rcx = t45;

    // 0x141076274: sbb r14d, esi
    r14 = t46;

    // 0x141076277: shl r14, 0x23
    r14 = t47;

    // 0x14107627b: or r14, rcx
    r14 = t48;

    // 0x14107628b: mov r12, rdi
    r12 = v5357;

    // 0x14107628e: mov rcx, rdi
    rcx = v5357;

    // 0x1410762b1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4816;

    // 0x1410762b5: imul rdx, rsi
    rdx = v5579;

    // 0x1410762c9: mov rcx, r12
    rcx = v5565;

    // 0x1410762ec: imul rdx, rsi
    rdx = v5640;

    // 0x1410762f0: mov rbx, rsi
    rbx = v5605;

    // 0x141076300: and rax, r9
    rax = t49;

    // 0x141076303: add rax, rax
    rax = t50;

    // 0x141076310: lea rdx, [r9 + rcx]
    rdx = t51;

    // 0x141076314: mov rsi, rdx
    rsi = v5699;

    // 0x141076317: sub rdx, rax
    rdx = t52;

    // 0x14107631a: mov r13, qword ptr [rbp - 0x18]
    r13 = v3162;

    // 0x14107631e: imul rdi, r13
    rdi = v5611;

    // 0x141076329: imul r12, r13
    r12 = v5672;

    // 0x141076337: and rsi, rdi
    rsi = t53;

    // 0x14107633a: mov eax, r10d
    rax = t54;

    // 0x14107633d: and eax, 0x192d105
    rax = t55;

    // 0x141076345: mov r10d, r8d
    r10 = t56;

    // 0x141076348: adc r10d, 0
    r10 = t57;

    // 0x14107634c: and rdx, rdi
    rdx = t58;

    // 0x141076352: sbb r10d, eax
    r10 = t59;

    // 0x141076355: add r10d, 0x10c96882
    r10 = t60;

    // 0x14107635c: shl r10, 0x23
    r10 = t61;

    // 0x141076360: or r10, rdx
    r10 = t62;

    // 0x14107636d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x141076374: mov r11, qword ptr [rbp - 0x80]
    r11 = v3862;

    // 0x141076378: mov rcx, r11
    rcx = v5830;

    // 0x141076398: mov rdx, r11
    rdx = v5830;

    // 0x1410763ab: imul rsi, rbx
    rsi = v5873;

    // 0x1410763b5: imul rax, qword ptr [rbp - 0x60]
    rax = v5844;

    // 0x1410763d5: add rdi, rdx
    rdi = v5931;

    // 0x1410763df: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4472;

    // 0x1410763f0: mov r9, rcx
    r9 = v5962;

    // 0x141076466: mov r15, qword ptr [rbp - 0x10]
    r15 = v2794;

    // 0x141076477: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4797;

    // 0x141076490: mov r14, qword ptr [rbp - 0x18]
    r14 = v3162;

    // 0x1410764ad: mov rcx, r11
    rcx = v5830;

    // 0x1410764cd: mov rsi, r11
    rsi = v5830;

    // 0x1410764e0: imul rdi, qword ptr [rbp - 0x30]
    rdi = v6304;

    // 0x1410764eb: mov r8, qword ptr [rbp - 0x60]
    r8 = v4045;

    // 0x1410764ef: imul rax, r8
    rax = v6275;

    // 0x14107650e: add rbx, rsi
    rbx = v6364;

    // 0x141076568: mov rax, qword ptr [rbp - 0x48]
    rax = v3583;

    // 0x141076570: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5713;

    // 0x1410765c2: mov rcx, r11
    rcx = v5830;

    // 0x1410765e2: mov rdx, r11
    rdx = v5830;

    // 0x1410765f5: mov r10, qword ptr [rbp - 0x30]
    r10 = v4816;

    // 0x1410765f9: imul rsi, r10
    rsi = v6704;

    // 0x141076603: mov rsi, r8
    rsi = v6332;

    // 0x141076606: imul rax, r8
    rax = v6675;

    // 0x14107661a: mov r9, qword ptr [rbp - 0x28]
    r9 = v3596;

    // 0x14107661e: mov rcx, rdi
    rcx = v6656;

    // 0x141076627: mov r13, qword ptr [rbp - 0x18]
    r13 = v3162;

    // 0x14107662f: add rcx, rdx
    rcx = v6770;

    // 0x141076646: mov rcx, r11
    rcx = v5830;

    // 0x141076666: mov r14, r15
    r14 = v6166;

    // 0x141076679: imul rdx, r10
    rdx = v6853;

    // 0x141076683: imul rax, rsi
    rax = v6824;

    // 0x14107669d: mov r9, r8
    r9 = v6911;

    // 0x1410766ae: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3557;

    // 0x1410766b5: mov rdi, r8
    rdi = v6927;

    // 0x1410766bf: mov rcx, rdi
    rcx = v6938;

    // 0x1410766c6: mov rdx, rdi
    rdx = v6938;

    // 0x1410766d0: add r9, rsi
    r9 = v6919;

    // 0x1410766eb: mov rsi, r8
    rsi = v6927;

    // 0x1410766f5: mov rcx, rsi
    rcx = v7008;

    // 0x1410766fc: mov rdi, rsi
    rdi = v7008;

    // 0x141076703: shr rdi, cl
    rdi = v7023;

    // 0x141076709: mov r9, rdi
    r9 = v7037;

    // 0x141076716: mov rdi, r8
    rdi = v6927;

    // 0x141076719: mov r11, r8
    r11 = v6927;

    // 0x141076723: mov rcx, rdi
    rcx = v7059;

    // 0x14107672a: mov r8, rdi
    r8 = v7059;

    // 0x141076776: mov r8, r11
    r8 = v7050;

    // 0x141076780: mov rcx, r8
    rcx = v7172;

    // 0x141076787: mov r9, r8
    r9 = v7172;

    // 0x1410767ba: mov r8, r11
    r8 = v7050;

    // 0x1410767c4: mov rcx, r8
    rcx = v7256;

    // 0x1410767cb: mov r9, r8
    r9 = v7256;

    // 0x1410767fd: mov r9, qword ptr [rbp - 0x40]
    r9 = v4163;

    // 0x141076801: mov rdi, r9
    rdi = v7324;

    // 0x141076804: xor rdi, rdx
    rdi = v7322;

    // 0x14107680b: mov rcx, rdi
    rcx = v7335;

    // 0x141076812: mov r11, rdi
    r11 = v7335;

    // 0x14107682c: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5943;

    // 0x141076857: mov rax, r11
    rax = v7406;

    // 0x14107685a: sub rax, r10
    rax = v7428;

    // 0x141076867: mov r11, qword ptr [rbp - 0x68]
    r11 = v3210;

    // 0x14107686b: mov rdi, r11
    rdi = v7440;

    // 0x14107686e: xor rdi, rdx
    rdi = v7438;

    // 0x141076875: mov rcx, rdi
    rcx = v7451;

    // 0x14107687c: mov r8, rdi
    r8 = v7451;

    // 0x1410768a8: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v7482;

    // 0x1410768b7: lea r15, [r10 + rcx]
    r15 = v7519;

    // 0x1410768bb: mov rax, r8
    rax = v7501;

    // 0x1410768d8: mov rdx, r9
    rdx = v7324;

    // 0x1410768db: xor rdx, rax
    rdx = v7556;

    // 0x1410768e2: mov rcx, rdx
    rcx = v7567;

    // 0x1410768e9: mov rsi, rdx
    rsi = v7567;

    // 0x141076905: imul rdi, qword ptr [rbp - 0x70]
    rdi = v7548;

    // 0x14107692b: imul r8, rax
    r8 = v7659;

    // 0x14107692f: mov rax, rsi
    rax = v7607;

    // 0x14107694f: mov rsi, r11
    rsi = v7440;

    // 0x141076952: mov r12, r11
    r12 = v7440;

    // 0x141076955: xor r12, r9
    r12 = v7712;

    // 0x14107695c: mov rcx, r12
    rcx = v7725;

    // 0x141076963: mov r11, r12
    r11 = v7725;

    // 0x14107697a: mov rdx, rsi
    rdx = v7714;

    // 0x14107697d: xor rdx, r12
    rdx = v7761;

    // 0x141076984: mov rcx, rdx
    rcx = v7772;

    // 0x14107698b: mov rax, rdx
    rax = v7772;

    // 0x1410769a0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4593;

    // 0x1410769a7: mov rdx, r13
    rdx = v6778;

    // 0x1410769b3: imul r14, rcx
    r14 = v7704;

    // 0x1410769c9: mov rax, qword ptr [rbp - 0x128]
    rax = v6604;

    // 0x1410769eb: mov r9, rsi
    r9 = v7714;

    // 0x1410769ee: xor r9, rax
    r9 = v7879;

    // 0x1410769f5: mov rcx, r9
    rcx = v7890;

    // 0x1410769fc: mov r12, r9
    r12 = v7890;

    // 0x141076a10: mov r13, qword ptr [rbp - 0x138]
    r13 = v6376;

    // 0x141076a41: mov r9, rsi
    r9 = v7714;

    // 0x141076a44: xor r9, rax
    r9 = v7967;

    // 0x141076a4b: mov rcx, r9
    rcx = v7978;

    // 0x141076a52: mov r12, r9
    r12 = v7978;

    // 0x141076a84: mov r9, rsi
    r9 = v7714;

    // 0x141076a87: xor r9, r12
    r9 = v8051;

    // 0x141076a8e: mov rcx, r9
    rcx = v8062;

    // 0x141076a95: mov rdx, r9
    rdx = v8062;

    // 0x141076aa3: mov rdi, rax
    rdi = v8098;

    // 0x141076adb: mov r9, rsi
    r9 = v7714;

    // 0x141076ade: xor r9, rdx
    r9 = v8181;

    // 0x141076ae5: mov rcx, r9
    rcx = v8192;

    // 0x141076aec: mov rsi, r9
    rsi = v8192;

    // 0x141076b0b: mov rcx, rsi
    rcx = v8232;

    // 0x141076b1b: sub rcx, rax
    rcx = v8272;

    // 0x141076b2b: add r10, qword ptr [rbp - 0x110]
    r10 = v3544;

    // 0x141076b43: add r10, rax
    r10 = v8330;

    // 0x141076b53: mov rax, qword ptr [rbp - 0xc8]
    rax = v3480;

    // 0x141076b5d: imul rdx, rax
    rdx = v8290;

    // 0x141076b61: mov r13, rax
    r13 = v8358;

    // 0x141076b7c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3557;

    // 0x141076b83: mov rcx, rax
    rcx = v8403;

    // 0x141076b8a: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3780;

    // 0x141076ba3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7667;

    // 0x141076bac: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3916;

    // 0x141076bb3: mov r12, qword ptr [rbp - 0x70]
    r12 = v3096;

    // 0x141076bb7: or rsi, r12
    rsi = v8448;

    // 0x141076bc0: imul rsi, rax
    rsi = v8403;

    // 0x141076bc4: mov rdx, rax
    rdx = v8403;

    // 0x141076bea: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4163;

    // 0x141076bee: mov r10, rbx
    r10 = v8494;

    // 0x141076bf1: xor r10, r9
    r10 = v8492;

    // 0x141076bf8: mov rcx, r10
    rcx = v8505;

    // 0x141076bff: mov r11, r10
    r11 = v8505;

    // 0x141076c06: shr r11, cl
    r11 = v8520;

    // 0x141076c1a: mov r10, rbx
    r10 = v8494;

    // 0x141076c1d: xor r10, r9
    r10 = v8545;

    // 0x141076c24: mov rcx, r10
    rcx = v8556;

    // 0x141076c27: mov rbx, r10
    rbx = v8556;

    // 0x141076c32: shr r10, cl
    r10 = v8571;

    // 0x141076c59: mov r10, r9
    r10 = v8614;

    // 0x141076c5c: mov r15, qword ptr [rbp - 0x48]
    r15 = v3583;

    // 0x141076c60: and r10, r15
    r10 = t63;

    // 0x141076c63: add r10, r10
    r10 = t64;

    // 0x141076c66: lea rcx, [r9 + r15]
    rcx = t65;

    // 0x141076c6a: mov r11, rcx
    r11 = v8641;

    // 0x141076c6d: sub rcx, r10
    rcx = t66;

    // 0x141076c70: mov r10, r9
    r10 = v8614;

    // 0x141076c80: and r11, rax
    r11 = t67;

    // 0x141076c83: mov rbx, r9
    rbx = v8614;

    // 0x141076c8e: and r9d, dword ptr [rbp - 0x90]
    r9 = t68;

    // 0x141076c98: adc ebx, dword ptr [rbp - 0x58]
    rbx = t69;

    // 0x141076c9b: and rcx, rax
    rcx = t70;

    // 0x141076ca1: sbb ebx, r9d
    rbx = t71;

    // 0x141076cae: mov r10, qword ptr [rbp - 0x140]
    r10 = v6784;

    // 0x141076cc0: shl rbx, 0x23
    rbx = t72;

    // 0x141076cc4: sub rcx, rdx
    rcx = t73;

    // 0x141076cc7: add rcx, rbx
    rcx = t74;

    // 0x141076cca: imul rcx, r14
    rcx = t75;

    // 0x141076cd2: add rcx, rdi
    rcx = t76;

    // 0x141076cd8: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7820;

    // 0x141076cdf: imul rcx, r10
    rcx = v8780;

    // 0x141076ce3: add rsi, rcx
    rsi = t77;

    // 0x141076ce6: sub rdx, rcx
    rdx = t78;

    // 0x141076ce9: mov r14, r13
    r14 = v8369;

    // 0x141076cec: or r14, qword ptr [rbp - 0x30]
    r14 = v8818;

    // 0x141076cf0: imul rdx, r14
    rdx = v8810;

    // 0x141076cf4: add rdx, rsi
    rdx = t79;

    // 0x141076cfe: mov r8, qword ptr [rbp - 0x160]
    r8 = v4521;

    // 0x141076d05: or r8, qword ptr [rbp - 0x170]
    r8 = v4281;

    // 0x141076d0c: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3570;

    // 0x141076d13: sub rdi, qword ptr [rbp - 0x68]
    rdi = v8859;

    // 0x141076d17: mov r9, qword ptr [rbp - 0x10]
    r9 = v2794;

    // 0x141076d21: mov sil, byte ptr [rbp - 1]
    rsi = t80;

    // 0x141076d34: or r8, qword ptr [rbp - 0x168]
    r8 = v4401;

    // 0x141076d3b: setne bl
    rbx = t81;

    // 0x141076d3e: or bl, sil
    rbx = t81;

    // 0x141076d43: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3916;

    // 0x141076d58: mov r8, qword ptr [rbp - 0x28]
    r8 = v7377;

    // 0x141076d64: or rdx, r14
    rdx = v8820;

    // 0x141076d67: imul rdx, rdi
    rdx = v8861;

    // 0x141076d6b: mov rax, rdx
    rax = v8977;

    // 0x141076d78: mov r13, qword ptr [rbp - 0x108]
    r13 = v3598;

    // 0x141076d8d: add rdx, r15
    rdx = t82;

    // 0x141076d90: add rdx, rcx
    rdx = t83;

    // 0x141076da3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4045;

    // 0x141076da7: or rdi, r8
    rdi = v9026;

    // 0x141076daa: mov rcx, rdi
    rcx = v9028;

    // 0x141076dad: mov r12, rdi
    r12 = v9028;

    // 0x141076db0: imul rcx, rdx
    rcx = v9001;

    // 0x141076db4: sub rsi, rcx
    rsi = t84;

    // 0x141076dc1: add rdi, rsi
    rdi = t85;

    // 0x141076dd2: sub rdx, rcx
    rdx = t86;

    // 0x141076dd5: add rcx, rsi
    rcx = t87;

    // 0x141076dd8: mov r11, qword ptr [rbp - 0x20]
    r11 = v7667;

    // 0x141076ddc: imul rdi, r11
    rdi = v9053;

    // 0x141076de0: sub rdx, rdi
    rdx = t88;

    // 0x141076de3: add rcx, rdi
    rcx = t89;

    // 0x141076df0: add rsi, rcx
    rsi = t90;

    // 0x141076df3: mov rcx, r10
    rcx = v8796;

    // 0x141076df6: mov r15, r10
    r15 = v8796;

    // 0x141076dfc: imul rdx, rcx
    rdx = v9089;

    // 0x141076e00: add rsi, rdx
    rsi = t91;

    // 0x141076e34: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3611;

    // 0x141076e3b: sub r8, rsi
    r8 = t92;

    // 0x141076e48: add r8, rdi
    r8 = t93;

    // 0x141076e4b: mov rbx, r12
    rbx = v9037;

    // 0x141076e4e: mov rdi, r12
    rdi = v9037;

    // 0x141076e51: imul rbx, r8
    rbx = v9197;

    // 0x141076e55: mov r9, rdx
    r9 = v9177;

    // 0x141076e58: sub r9, rbx
    r9 = t94;

    // 0x141076e5b: imul r9, r11
    r9 = v9215;

    // 0x141076e5f: sub r8, rbx
    r8 = t95;

    // 0x141076e62: sub r8, r9
    r8 = t96;

    // 0x141076e65: mov r10, r8
    r10 = v9235;

    // 0x141076e75: add rbx, r8
    rbx = t97;

    // 0x141076e78: add rbx, r9
    rbx = t98;

    // 0x141076e7b: imul r10, rcx
    r10 = v9243;

    // 0x141076e7f: add rbx, r10
    rbx = t99;

    // 0x141076e93: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3583;

    // 0x141076e97: and r9, rbx
    r9 = t100;

    // 0x141076e9a: add r9, r9
    r9 = t101;

    // 0x141076ea7: add rbx, r10
    rbx = t102;

    // 0x141076eaa: mov r11, rbx
    r11 = v9315;

    // 0x141076ead: sub rbx, r9
    rbx = t103;

    // 0x141076eb0: add rax, qword ptr [rbp - 0x68]
    rax = v8981;

    // 0x141076ec2: and r11, rax
    r11 = t104;

    // 0x141076ec5: mov r9, qword ptr [rbp - 0x90]
    r9 = v5006;

    // 0x141076ecc: and r9d, 0x1d9b9b59
    r9 = t105;

    // 0x141076ed6: mov r10, qword ptr [rbp - 0x58]
    r10 = v4997;

    // 0x141076eda: adc r10d, 0
    r10 = t106;

    // 0x141076ede: and rbx, rax
    rbx = t107;

    // 0x141076ee4: sbb r10d, r9d
    r10 = t108;

    // 0x141076ee7: add r10d, 0x1ecdcdac
    r10 = t109;

    // 0x141076eee: shl r10, 0x23
    r10 = t110;

    // 0x141076ef2: or r10, rbx
    r10 = t111;

    // 0x141076eff: imul r9, r10
    r9 = t112;

    // 0x141076f03: mov r11, r10
    r11 = v9430;

    // 0x141076f10: imul r10, r11
    r10 = t113;

    // 0x141076f14: add r10, qword ptr [rbp - 0xb0]
    r10 = t114;

    // 0x141076f1b: mov r12, qword ptr [rbp - 0x40]
    r12 = v8893;

    // 0x141076f1f: or r12, r14
    r12 = v8820;

    // 0x141076f25: imul r12, r10
    r12 = v9451;

    // 0x141076f29: add r12, r9
    r12 = t115;

    // 0x141076f3a: mov r14, qword ptr [rbp - 0x10]
    r14 = v2794;

    // 0x141076f41: mov r15, qword ptr [rbp - 0x188]
    r15 = v3637;

    // 0x141076f48: mov r10, r15
    r10 = v9509;

    // 0x141076f4b: sub r10, r9
    r10 = t116;

    // 0x141076f58: add rax, r10
    rax = t117;

    // 0x141076f5b: mov r12, rdi
    r12 = v9207;

    // 0x141076f5e: mov r10, rdi
    r10 = v9207;

    // 0x141076f61: imul r10, rax
    r10 = v9523;

    // 0x141076f76: sub r11, r10
    r11 = t118;

    // 0x141076f83: add rbx, r11
    rbx = t119;

    // 0x141076f86: sub rax, r10
    rax = t120;

    // 0x141076f89: add r10, r9
    r10 = t121;

    // 0x141076f8c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7667;

    // 0x141076f90: imul rbx, rdi
    rbx = v9563;

    // 0x141076f94: sub rax, rbx
    rax = t122;

    // 0x141076f97: add r10, rbx
    r10 = t123;

    // 0x141076fa4: add r9, r10
    r9 = t124;

    // 0x141076fa7: imul rax, rcx
    rax = v9593;

    // 0x141076fab: add r9, rax
    r9 = t125;

    // 0x141076fb2: mov r9, qword ptr [rbp - 0x98]
    r9 = v3650;

    // 0x141076fb9: sub r9, rsi
    r9 = t126;

    // 0x141076fc6: add r9, rax
    r9 = t127;

    // 0x141076fc9: mov rax, r12
    rax = v9531;

    // 0x141076fcc: imul rax, r9
    rax = v9654;

    // 0x141076fd0: sub rdx, rax
    rdx = t128;

    // 0x141076fd3: imul rdx, rdi
    rdx = v9668;

    // 0x141076fd7: sub r9, rax
    r9 = t129;

    // 0x141076fda: sub r9, rdx
    r9 = t130;

    // 0x141076fdd: imul r9, rcx
    r9 = v9688;

    // 0x141076fe1: add rax, r8
    rax = t131;

    // 0x141076fe4: add rax, rdx
    rax = t132;

    // 0x141076fe7: add rax, r9
    rax = t133;

    // 0x141076ff8: mov r8, qword ptr [rbp - 0x110]
    r8 = v3544;

    // 0x141077016: mov rdi, r15
    rdi = v9509;

    // 0x141077019: sub edi, ebx
    rdi = t134;

    // 0x14107701b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7377;

    // 0x141077035: sub edi, ecx
    rdi = t135;

    // 0x141077048: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3162;

    // 0x141077069: mov r13, r14
    r13 = v9500;

    // 0x14107707f: mov r14, rsi
    r14 = v9894;

    // 0x141077082: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3096;

    // 0x141077088: imul ecx, edi
    rcx = t135;

    // 0x141077098: add r15d, ecx
    r15 = t136;

    // 0x14107709e: sub edx, r15d
    rdx = t137;

    // 0x1410770a1: sub edx, eax
    rdx = t138;

    // 0x1410770a3: imul edx, r13d
    rdx = t138;

    // 0x1410770a7: add ecx, edx
    rcx = t139;

    // 0x1410770a9: sub edi, ecx
    rdi = t140;

    // 0x1410770ae: sub ecx, r15d
    rcx = t141;

    // 0x1410770b1: sub ecx, eax
    rcx = t142;

    // 0x1410770b3: add r15d, eax
    r15 = t143;

    // 0x1410770b6: sub ecx, edx
    rcx = t144;

    // 0x1410770b8: add r15d, edx
    r15 = t145;

    // 0x1410770bb: imul ecx, r9d
    rcx = t144;

    // 0x1410770bf: sub edi, ecx
    rdi = t146;

    // 0x1410770c1: add r15d, ecx
    r15 = t147;

    // 0x1410770d6: mov r9, qword ptr [rbp - 0x68]
    r9 = v3210;

    // 0x1410770da: mov r8, r9
    r8 = v10061;

    // 0x1410770dd: xor r8, rdx
    r8 = v10059;

    // 0x1410770e4: mov rcx, r8
    rcx = v10072;

    // 0x1410770eb: mov rax, r8
    rax = v10072;

    // 0x1410770f5: imul edi, r14d
    rdi = t146;

    // 0x1410770f9: add r15d, edi
    r15 = t148;

    // 0x141077114: mov r8, r9
    r8 = v10061;

    // 0x141077117: xor r8, rdx
    r8 = v10132;

    // 0x14107711e: mov rcx, r8
    rcx = v10143;

    // 0x141077125: mov r9, r8
    r9 = v10143;

    // 0x14107715d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3598;

    // 0x14107717f: mov r13, r9
    r13 = v10201;

    // 0x1410771a0: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6967;

    // 0x1410771c2: mov rax, qword ptr [rbp - 0x28]
    rax = v7377;

    // 0x141077213: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3210;

    // 0x141077217: mov r8, rsi
    r8 = v10486;

    // 0x14107721a: xor r8, rdi
    r8 = v10484;

    // 0x141077221: mov rcx, r8
    rcx = v10497;

    // 0x141077228: mov rax, r8
    rax = v10497;

    // 0x141077243: xor rsi, rdi
    rsi = v10537;

    // 0x14107724a: mov rcx, rsi
    rcx = v10546;

    // 0x141077251: mov r8, rsi
    r8 = v10546;

    // 0x14107727f: mov r15, qword ptr [rbp - 0x108]
    r15 = v3598;

    // 0x141077286: mov r8, r15
    r8 = v10612;

    // 0x1410772ba: mov r10, qword ptr [rbp - 0x18]
    r10 = v10041;

    // 0x1410772c4: mov rdx, r15
    rdx = v10612;

    // 0x141077301: mov r9, qword ptr [rbp - 0x10]
    r9 = v10627;

    // 0x141077305: mov rsi, r9
    rsi = v10827;

    // 0x14107730c: mov rdi, r15
    rdi = v10612;

    // 0x14107731a: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x141077321: mov r11, qword ptr [rbp - 0x50]
    r11 = v8382;

    // 0x141077329: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8831;

    // 0x141077335: mov r8, qword ptr [rbp - 0x48]
    r8 = v9333;

    // 0x14107733e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9130;

    // 0x14107734d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9275;

    // 0x14107735c: mov r8, qword ptr [rbp - 0x40]
    r8 = v9479;

    // 0x141077368: mov r8, qword ptr [rbp - 0x58]
    r8 = v9623;

    // 0x141077374: mov r8, qword ptr [rbp - 0x60]
    r8 = v9716;

    // 0x141077380: mov ebx, dword ptr [rbp - 0xb0]
    rbx = t148;

    // 0x1410773ab: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7107;

    // 0x1410773af: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7501;

    // 0x1410773c6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3096;

    // 0x1410773ca: imul rax, rdi
    rax = v11035;

    // 0x1410773d1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8129;

    // 0x1410773e8: mov r10, qword ptr [rbp - 0x30]
    r10 = v8098;

    // 0x1410773f0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8232;

    // 0x1410773fa: sub rdx, rcx
    rdx = v11085;

    // 0x1410773fd: mov rsi, rdx
    rsi = v11093;

    // 0x14107740d: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3544;

    // 0x14107741a: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8358;

    // 0x141077425: add rsi, rcx
    rsi = v11123;

    // 0x141077435: add rax, rdx
    rax = v11147;

    // 0x14107744a: mov r14, qword ptr [rbp - 0x28]
    r14 = v7377;

    // 0x14107745c: lea rdx, [rax + rcx]
    rdx = v11182;

    // 0x141077460: imul rdx, qword ptr [rbp - 0xd0]
    rdx = v11184;

    // 0x141077479: imul rsi, rdi
    rsi = v11200;

    // 0x14107748d: imul rdi, qword ptr [rbp - 0x20]
    rdi = v11216;

    // 0x141077498: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v11236;

    // 0x1410774b4: mov r10, r14
    r10 = v11176;

    // 0x1410774bb: sub rax, r9
    rax = v11248;

    // 0x1410774c1: imul rax, rbx
    rax = v11284;

    // 0x1410774c5: add r10, r15
    r10 = v10612;

    // 0x1410774d4: add r10, r9
    r10 = v11328;

    // 0x1410774f1: pop rbp
    rbp = v2057;

    // 0x1403ae5b8: mov rbp, qword ptr [r12 + 0x1a4]
    rbp = v11155;

    // 0x1403ae5c0: mov eax, dword ptr [r12 + 0x198]
    rax = t148;

    // 0x1424e7413: mov rax, qword ptr [r12]
    rax = v10864;

    // 0x140cf1ace: mov rbp, rsp
    rbp = v11469;

    // 0x140cf1ad8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140cf1aec: mov r13, qword ptr [r12 + 0x19c]
    r13 = v11430;

    // 0x140cf1b41: mov rcx, rdx
    rcx = v11579;

    // 0x140cf1b54: imul rdx, rsi
    rdx = v11610;

    // 0x140cf1b68: mov rsi, r11
    rsi = v11504;

    // 0x140cf1b72: mov rcx, rsi
    rcx = v11649;

    // 0x140cf1b79: mov rdi, rsi
    rdi = v11649;

    // 0x140cf1b8d: mov r9, r11
    r9 = v11504;

    // 0x140cf1b97: mov rcx, r9
    rcx = v11689;

    // 0x140cf1b9e: mov rax, r9
    rax = v11689;

    // 0x140cf1c03: mov r8, r11
    r8 = v11504;

    // 0x140cf1c14: mov rcx, r8
    rcx = v11834;

    // 0x140cf1c1b: mov r9, r8
    r9 = v11834;

    // 0x140cf1c71: mov rcx, r11
    rcx = v11949;

    // 0x140cf1c78: mov r9, r11
    r9 = v11949;

    // 0x140cf1ca1: mov rdi, qword ptr [r12]
    rdi = v11409;

    // 0x140cf1cac: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140cf1cb8: mov rdi, qword ptr [r12 + 0x48]
    rdi = v10877;

    // 0x140cf1cc4: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140cf1cd3: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140cf1ce2: mov rdi, qword ptr [r12 + 0x150]
    rdi = v10942;

    // 0x140cf1cf1: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140cf1d0a: mov rax, qword ptr [rdi + r14]
    rax = v6604;

    // 0x140cf1d3f: mov r8, rcx
    r8 = v12154;

    // 0x140cf1d66: sub rdx, rax
    rdx = v12203;

    // 0x140cf1d69: add rax, rsi
    rax = v11738;

    // 0x140cf1d6c: or r15, rdi
    r15 = v12188;

    // 0x140cf1d73: add rax, rdx
    rax = v12219;

    // 0x140cf1d94: mov r14, r13
    r14 = v11506;

    // 0x140cf1daf: mov r13, r10
    r13 = v12201;

    // 0x140cf1db5: sub rcx, rdx
    rcx = v12290;

    // 0x140cf1db8: add rdx, rax
    rdx = v12265;

    // 0x140cf1dbf: add rdx, rcx
    rdx = v12306;

    // 0x140cf1df4: mov rdi, r9
    rdi = v12161;

    // 0x140cf1dfb: mov r9, r8
    r9 = v12169;

    // 0x140cf1e01: sub rcx, rdx
    rcx = v12370;

    // 0x140cf1e04: add rdx, rax
    rdx = v12343;

    // 0x140cf1e0b: add rdx, rcx
    rdx = v12386;

    // 0x140cf1e41: sub rcx, rdx
    rcx = v12435;

    // 0x140cf1e44: add rdx, rax
    rdx = v12412;

    // 0x140cf1e4b: mov rbx, r15
    rbx = v12227;

    // 0x140cf1e4e: add rdx, rcx
    rdx = v12451;

    // 0x140cf1e87: sub rcx, rdx
    rcx = v12513;

    // 0x140cf1e8a: add rdx, rax
    rdx = v12490;

    // 0x140cf1e91: add rdx, rcx
    rdx = v12529;

    // 0x140cf1ec3: mov r11, rdi
    r11 = v12362;

    // 0x140cf1ecd: sub rcx, rdx
    rcx = v12591;

    // 0x140cf1ed0: add rdx, rax
    rdx = v12566;

    // 0x140cf1ed7: add rdx, rcx
    rdx = v12607;

    // 0x140cf1f0f: mov r15, qword ptr [rbp - 8]
    r15 = v11491;

    // 0x140cf1f19: mov rsi, rdx
    rsi = v12673;

    // 0x140cf1f45: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11579;

    // 0x140cf1f4c: sub rax, rcx
    rax = v12729;

    // 0x140cf1f53: add rcx, rsi
    rcx = v12681;

    // 0x140cf1f7c: mov rcx, r9
    rcx = v12368;

    // 0x140cf1f8a: mov r9, rdi
    r9 = v12727;

    // 0x140cf1f8d: sub rax, rdx
    rax = v12817;

    // 0x140cf1f93: add r8, rdx
    r8 = v12835;

    // 0x140cf1f9e: add r8, rax
    r8 = v12843;

    // 0x140cf1fc6: sub rax, rsi
    rax = v12899;

    // 0x140cf1fcc: add rdi, rsi
    rdi = v12915;

    // 0x140cf1fd3: add rdi, rax
    rdi = v12923;

    // 0x140cf1fd6: mov r11, r10
    r11 = v12408;

    // 0x140cf1fdc: mov r10, qword ptr [rbp - 0x90]
    r10 = v12328;

    // 0x140cf1ff1: mov r13, r10
    r13 = v12947;

    // 0x140cf20d7: mov r10, qword ptr [rbp - 0x78]
    r10 = v12713;

    // 0x140cf20e4: mov r8, qword ptr [rbp - 0x30]
    r8 = v11579;

    // 0x140cf20eb: sub rcx, rdx
    rcx = v13289;

    // 0x140cf20f2: add rax, rdx
    rax = v13305;

    // 0x140cf20fa: add rax, rcx
    rax = v13313;

    // 0x140cf2100: mov r11, r14
    r11 = v12263;

    // 0x140cf2116: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12673;

    // 0x140cf2123: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12475;

    // 0x140cf212d: mov rbx, rdi
    rbx = v13372;

    // 0x140cf21e0: mov r10, qword ptr [rbp - 0x38]
    r10 = v12368;

    // 0x140cf21eb: sub rcx, rdx
    rcx = v13672;

    // 0x140cf21ee: mov r11, qword ptr [rbp - 8]
    r11 = v11491;

    // 0x140cf21f5: add rax, rdx
    rax = v13690;

    // 0x140cf21f8: mov r14, qword ptr [rbp - 0x10]
    r14 = v12463;

    // 0x140cf2200: add rax, rcx
    rax = v13698;

    // 0x140cf2203: mov rsi, qword ptr [rbp - 0x70]
    rsi = v12551;

    // 0x140cf2209: mov rcx, qword ptr [rbp - 0x88]
    rcx = v12248;

    // 0x140cf2216: mov r8, rcx
    r8 = v13724;

    // 0x140cf2224: mov r12, rsi
    r12 = v13720;

    // 0x140cf22c0: mov rdi, qword ptr [rbp - 0x170]
    rdi = v12263;

    // 0x140cf22d7: mov r12, qword ptr [rbp - 0x78]
    r12 = v12713;

    // 0x140cf22e7: sub rax, rcx
    rax = v14013;

    // 0x140cf22f1: mov r13, r11
    r13 = v13688;

    // 0x140cf22f4: add rdx, rcx
    rdx = v14037;

    // 0x140cf22f7: add rdx, rax
    rdx = v14047;

    // 0x140cf22fe: mov r8, qword ptr [rbp - 0x18]
    r8 = v12629;

    // 0x140cf235d: mov r14, r9
    r14 = v14224;

    // 0x140cf236d: mov r8, r12
    r8 = v14009;

    // 0x140cf237d: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v11504;

    // 0x140cf2384: mov r11, rbx
    r11 = v14255;

    // 0x140cf238e: mov rcx, r11
    rcx = v14266;

    // 0x140cf2395: mov rsi, r11
    rsi = v14266;

    // 0x140cf23bd: mov r10, rbx
    r10 = v14255;

    // 0x140cf23c0: mov rdx, rbx
    rdx = v14255;

    // 0x140cf23ca: mov rcx, r10
    rcx = v14329;

    // 0x140cf23d1: mov r11, r10
    r11 = v14329;

    // 0x140cf240c: mov r8, rdx
    r8 = v14320;

    // 0x140cf2416: mov rcx, r8
    rcx = v14424;

    // 0x140cf241d: mov r10, r8
    r10 = v14424;

    // 0x140cf245a: mov r8, rdx
    r8 = v14320;

    // 0x140cf2464: mov rcx, r8
    rcx = v14526;

    // 0x140cf246b: mov r10, r8
    r10 = v14526;

    // 0x140cf249b: mov rsi, r13
    rsi = v14045;

    // 0x140cf249e: mov rcx, r13
    rcx = v14045;

    // 0x140cf24c4: mov r11, rax
    r11 = v14635;

    // 0x140cf24ce: add r13, r9
    r13 = v14625;

    // 0x140cf24de: mov r9, r12
    r9 = v14009;

    // 0x140cf24e1: mov rax, r12
    rax = v14009;

    // 0x140cf2501: mov r14, rdi
    r14 = v13990;

    // 0x140cf2519: add rax, r8
    rax = v14719;

    // 0x140cf2540: add rcx, r8
    rcx = v14770;

    // 0x140cf2543: mov rdi, qword ptr [rbp - 0x178]
    rdi = v11564;

    // 0x140cf254a: imul rax, rdi
    rax = v14731;

    // 0x140cf2564: mov r15, qword ptr [rbp - 0x168]
    r15 = v12188;

    // 0x140cf256f: add rdx, r8
    rdx = v14818;

    // 0x140cf2593: mov r10, qword ptr [rbp - 0x190]
    r10 = v12061;

    // 0x140cf25ad: imul r8, rdi
    r8 = v14889;

    // 0x140cf25e4: mov rdx, rcx
    rdx = v14954;

    // 0x140cf25f1: mov r11, qword ptr [rbp - 0x180]
    r11 = v12048;

    // 0x140cf25f8: mov r10, r11
    r10 = v14966;

    // 0x140cf25fb: xor r10, rax
    r10 = t149;

    // 0x140cf25fe: imul r10, rax
    r10 = t150;

    // 0x140cf2602: mov rcx, r10
    rcx = v14977;

    // 0x140cf2605: shr rcx, 0x3c
    rcx = t151;

    // 0x140cf2609: mov r8, r10
    r8 = v14977;

    // 0x140cf260c: shr r8, 0x20
    r8 = t152;

    // 0x140cf2610: shr r8, cl
    r8 = t153;

    // 0x140cf2617: add rdx, r9
    rdx = v14962;

    // 0x140cf2621: xor r8, r10
    r8 = t154;

    // 0x140cf2624: imul r8, rax
    r8 = t155;

    // 0x140cf2632: mov r9, r11
    r9 = v14966;

    // 0x140cf2635: mov r12, r11
    r12 = v14966;

    // 0x140cf2638: xor r9, rax
    r9 = t156;

    // 0x140cf263b: imul r9, rax
    r9 = t157;

    // 0x140cf263f: mov rcx, r9
    rcx = v15053;

    // 0x140cf2642: shr rcx, 0x3c
    rcx = t158;

    // 0x140cf2646: mov rdx, r9
    rdx = v15053;

    // 0x140cf2649: shr rdx, 0x20
    rdx = t159;

    // 0x140cf264d: shr rdx, cl
    rdx = t160;

    // 0x140cf265a: xor r11, r10
    r11 = t161;

    // 0x140cf265d: imul r11, r10
    r11 = t162;

    // 0x140cf2661: mov rcx, r11
    rcx = v15091;

    // 0x140cf2664: shr rcx, 0x3c
    rcx = t163;

    // 0x140cf2668: mov rbx, r11
    rbx = v15091;

    // 0x140cf266b: shr rbx, 0x20
    rbx = t164;

    // 0x140cf266f: shr rbx, cl
    rbx = t165;

    // 0x140cf2672: xor rdx, r9
    rdx = t166;

    // 0x140cf2675: imul rdx, rax
    rdx = t167;

    // 0x140cf2679: xor rbx, r11
    rbx = t168;

    // 0x140cf267c: imul rbx, r10
    rbx = t169;

    // 0x140cf2680: xor rbx, r8
    rbx = t170;

    // 0x140cf268d: xor r9, rbx
    r9 = t171;

    // 0x140cf269a: mov r10, r12
    r10 = v15044;

    // 0x140cf269d: xor r10, rax
    r10 = t172;

    // 0x140cf26a0: imul r10, rax
    r10 = t173;

    // 0x140cf26a4: mov rcx, r10
    rcx = v15169;

    // 0x140cf26a7: shr rcx, 0x3c
    rcx = t174;

    // 0x140cf26ab: mov r11, r10
    r11 = v15169;

    // 0x140cf26ae: shr r11, 0x20
    r11 = t175;

    // 0x140cf26b2: shr r11, cl
    r11 = t176;

    // 0x140cf26b5: xor r11, r10
    r11 = t177;

    // 0x140cf26b8: imul r11, rax
    r11 = t178;

    // 0x140cf26bc: xor r11, r8
    r11 = t179;

    // 0x140cf26c9: xor rcx, r11
    rcx = t180;

    // 0x140cf26d7: xor rdx, r8
    rdx = t181;

    // 0x140cf26eb: add rax, rdx
    rax = t182;

    // 0x140cf26f0: or rcx, r9
    rcx = t183;

    // 0x140cf26f3: sete bl
    rbx = t184;

    // 0x140cf2700: mov r10, r12
    r10 = v15044;

    // 0x140cf2703: xor r10, r9
    r10 = t185;

    // 0x140cf2706: imul r10, r9
    r10 = t186;

    // 0x140cf270a: mov rcx, r10
    rcx = v15295;

    // 0x140cf270d: shr rcx, 0x3c
    rcx = t187;

    // 0x140cf2711: mov r11, r10
    r11 = v15295;

    // 0x140cf2714: shr r11, 0x20
    r11 = t188;

    // 0x140cf2718: shr r11, cl
    r11 = t189;

    // 0x140cf271b: xor r11, r10
    r11 = t190;

    // 0x140cf271e: imul r11, r9
    r11 = t191;

    // 0x140cf2722: xor r11, r8
    r11 = t192;

    // 0x140cf2737: sete cl
    rcx = t193;

    // 0x140cf273a: and ecx, ebx
    rcx = t194;

    // 0x140cf273c: mov rdx, rcx
    rdx = v15357;

    // 0x140cf2750: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12629;

    // 0x140cf2754: mov r8, rsi
    r8 = v15379;

    // 0x140cf2757: xor r8, r9
    r8 = v15377;

    // 0x140cf275e: mov rcx, r8
    rcx = v15390;

    // 0x140cf2765: mov r12, r8
    r12 = v15390;

    // 0x140cf277c: mov r11, rsi
    r11 = v15379;

    // 0x140cf277f: xor r11, r10
    r11 = v15426;

    // 0x140cf2786: mov rcx, r11
    rcx = v15437;

    // 0x140cf278d: mov r8, r11
    r8 = v15437;

    // 0x140cf27a2: imul rax, rdx
    rax = t195;

    // 0x140cf27a8: mov rdx, r14
    rdx = v14707;

    // 0x140cf27b7: sub r9, rax
    r9 = t196;

    // 0x140cf27c1: imul r9, rcx
    r9 = v15498;

    // 0x140cf27e4: mov r11, rsi
    r11 = v15379;

    // 0x140cf27e7: xor r11, r10
    r11 = v15549;

    // 0x140cf27ee: mov rcx, r11
    rcx = v15560;

    // 0x140cf27f5: mov r14, r11
    r14 = v15560;

    // 0x140cf2829: mov r14, rsi
    r14 = v15379;

    // 0x140cf282c: xor r14, r11
    r14 = v15633;

    // 0x140cf2833: mov rcx, r14
    rcx = v15644;

    // 0x140cf283a: mov r12, r14
    r12 = v15644;

    // 0x140cf2868: mov r14, rcx
    r14 = v15712;

    // 0x140cf287c: mov r11, rsi
    r11 = v15379;

    // 0x140cf287f: xor r11, r10
    r11 = v15732;

    // 0x140cf2886: mov rcx, r11
    rcx = v15743;

    // 0x140cf288d: mov rbx, r11
    rbx = v15743;

    // 0x140cf28a1: add r9, rax
    r9 = t197;

    // 0x140cf28a4: sub rbx, r9
    rbx = t198;

    // 0x140cf28b1: add r8, rbx
    r8 = t199;

    // 0x140cf28be: mov r10, qword ptr [rbp - 0xf0]
    r10 = v11504;

    // 0x140cf28cc: mov rcx, r10
    rcx = v15827;

    // 0x140cf28d3: mov r11, r10
    r11 = v15827;

    // 0x140cf28f6: add r8, r9
    r8 = v15790;

    // 0x140cf28f9: mov rax, r11
    rax = v15867;

    // 0x140cf28fc: sub rax, r8
    rax = t200;

    // 0x140cf2909: add r9, rax
    r9 = t201;

    // 0x140cf2916: mov rsi, qword ptr [rbp - 0x118]
    rsi = v12074;

    // 0x140cf291d: mov r10, rsi
    r10 = v15919;

    // 0x140cf2920: xor r10, rax
    r10 = v15917;

    // 0x140cf2927: mov rcx, r10
    rcx = v15930;

    // 0x140cf292e: mov r14, r10
    r14 = v15930;

    // 0x140cf2942: mov rbx, rsi
    rbx = v15919;

    // 0x140cf2945: xor rbx, r11
    rbx = v15959;

    // 0x140cf294c: mov rcx, rbx
    rcx = v15970;

    // 0x140cf2953: mov r13, rbx
    r13 = v15970;

    // 0x140cf296b: mov rax, qword ptr [rbp - 0x38]
    rax = v12368;

    // 0x140cf297e: lea rax, [r8 + r9]
    rax = v15889;

    // 0x140cf298c: sub rbx, rax
    rbx = t202;

    // 0x140cf29ad: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v14141;

    // 0x140cf29b4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v14369;

    // 0x140cf29d0: mov r11, rsi
    r11 = v15919;

    // 0x140cf29d3: xor r11, r10
    r11 = v16115;

    // 0x140cf29da: mov rcx, r11
    rcx = v16126;

    // 0x140cf29e1: mov r13, r11
    r13 = v16126;

    // 0x140cf29f5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14055;

    // 0x140cf2a23: mov r10, rsi
    r10 = v15919;

    // 0x140cf2a26: xor r10, rdx
    r10 = v16203;

    // 0x140cf2a2d: mov rcx, r10
    rcx = v16214;

    // 0x140cf2a34: mov r11, r10
    r11 = v16214;

    // 0x140cf2a5f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v15225;

    // 0x140cf2a66: mov rdx, qword ptr [rdx + rcx]
    rdx = v6604;

    // 0x140cf2a77: mov r11, rcx
    r11 = v16295;

    // 0x140cf2a84: xor rsi, r12
    rsi = v16304;

    // 0x140cf2a8b: mov rcx, rsi
    rcx = v16313;

    // 0x140cf2a92: mov r10, rsi
    r10 = v16313;

    // 0x140cf2aad: mov rcx, r10
    rcx = v16353;

    // 0x140cf2ab0: sub rcx, r8
    rcx = t203;

    // 0x140cf2ab3: sub rcx, r9
    rcx = v16373;

    // 0x140cf2ab6: sub rcx, rbx
    rcx = v16381;

    // 0x140cf2ac3: add rsi, rcx
    rsi = t204;

    // 0x140cf2ad0: mov r10, qword ptr [rbp - 0xf0]
    r10 = v11504;

    // 0x140cf2ade: mov rcx, r10
    rcx = v16418;

    // 0x140cf2ae5: mov r14, r10
    r14 = v16418;

    // 0x140cf2b01: mov rcx, r14
    rcx = v16458;

    // 0x140cf2b04: sub rcx, r8
    rcx = t205;

    // 0x140cf2b07: sub rcx, r9
    rcx = v16478;

    // 0x140cf2b15: sub rcx, rbx
    rcx = v16486;

    // 0x140cf2b18: sub rcx, rsi
    rcx = v16509;

    // 0x140cf2b25: add rdi, rcx
    rdi = t206;

    // 0x140cf2b28: add rax, qword ptr [rbp - 0x1a0]
    rax = t207;

    // 0x140cf2b2f: add rax, rbx
    rax = v16535;

    // 0x140cf2b32: add rax, rsi
    rax = v16543;

    // 0x140cf2b3f: add rcx, rax
    rcx = t208;

    // 0x140cf2b42: mov rax, qword ptr [rbp - 0x110]
    rax = v14635;

    // 0x140cf2b50: mov r8, rax
    r8 = v16571;

    // 0x140cf2b5a: add rcx, rdi
    rcx = v16561;

    // 0x140cf2b64: mov rsi, qword ptr [rbp - 0x120]
    rsi = v12035;

    // 0x140cf2b6b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v12115;

    // 0x140cf2b72: sub rsi, rcx
    rsi = t209;

    // 0x140cf2b75: mov rax, qword ptr [rbp - 0x188]
    rax = v15357;

    // 0x140cf2b7c: or rax, qword ptr [rbp - 0x30]
    rax = t210;

    // 0x140cf2b80: or rax, qword ptr [rbp - 0x38]
    rax = v16628;

    // 0x140cf2b84: or rax, qword ptr [rbp - 0x108]
    rax = v16635;

    // 0x140cf2b8b: imul rax, rsi
    rax = t211;

    // 0x140cf2b92: add rcx, rax
    rcx = t212;

    // 0x140cf2b95: sub rdx, rax
    rdx = t213;

    // 0x140cf2b98: sub rsi, rax
    rsi = t214;

    // 0x140cf2b9b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v16066;

    // 0x140cf2ba3: add rcx, rdx
    rcx = v16661;

    // 0x140cf2ba6: mov rax, rsi
    rax = v16677;

    // 0x140cf2ba9: sub rax, rdx
    rax = v16699;

    // 0x140cf2bac: or r8, r11
    r8 = v16302;

    // 0x140cf2bba: add rax, rcx
    rax = v16691;

    // 0x140cf2bc4: mov rax, qword ptr [rbp - 0xa0]
    rax = v11916;

    // 0x140cf2bcb: or rax, qword ptr [rbp - 0x40]
    rax = v16750;

    // 0x140cf2bd6: or rax, qword ptr [rbp - 0x48]
    rax = v16759;

    // 0x140cf2bda: mov rcx, r8
    rcx = v16709;

    // 0x140cf2bdd: or rcx, rdi
    rcx = v16685;

    // 0x140cf2be7: or rax, rcx
    rax = v16766;

    // 0x140cf2bea: mov rcx, rax
    rcx = v16793;

    // 0x140cf2bf7: imul rax, rcx
    rax = v16802;

    // 0x140cf2c08: imul rcx, qword ptr [rbp - 8]
    rcx = v11491;

    // 0x140cf2c14: mov rax, qword ptr [rbp - 0x50]
    rax = v12475;

    // 0x140cf2c1a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v12248;

    // 0x140cf2c2d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v12629;

    // 0x140cf2c38: mov r14, rsi
    r14 = v16837;

    // 0x140cf2c3e: mov r9, qword ptr [rbp - 0x70]
    r9 = v12551;

    // 0x140cf2c4c: mov r11, qword ptr [rbp - 0xd8]
    r11 = v12956;

    // 0x140cf2c76: mov r15, r9
    r15 = v16877;

    // 0x140cf2c84: mov rax, qword ptr [rbp - 0x80]
    rax = v12943;

    // 0x140cf2caf: mov rax, qword ptr [rbp - 0x90]
    rax = v12328;

    // 0x140cf2cba: mov rdi, qword ptr [rbp - 0x58]
    rdi = v13372;

    // 0x140cf2cf2: mov r9, r14
    r9 = v16873;

    // 0x140cf2cff: mov r10, r15
    r10 = v16971;

    // 0x140cf2d0d: mov r11, qword ptr [rbp - 8]
    r11 = v16951;

    // 0x140cf2d1b: mov r11, qword ptr [rbp - 0x40]
    r11 = v17026;

    // 0x140cf2d2c: mov r11, qword ptr [rbp - 0x48]
    r11 = v17077;

    // 0x140cf2d64: mov r12, qword ptr [rbp - 0x80]
    r12 = v12943;

    // 0x140cf2d73: mov rax, qword ptr [rbp - 0x50]
    rax = v12475;

    // 0x140cf2d96: mov r10, qword ptr [rbp - 0x18]
    r10 = v12629;

    // 0x140cf2db3: mov rax, qword ptr [rbp - 0x90]
    rax = v12328;

    // 0x140cf2dc4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v16839;

    // 0x140cf2e02: mov rax, qword ptr [rbp - 0x58]
    rax = v13372;

    // 0x140cf2e54: mov r12, r8
    r12 = v17784;

    // 0x140cf2e69: mov r8, qword ptr [rbp - 8]
    r8 = v17247;

    // 0x140cf2e76: mov r9, qword ptr [rbp - 0x40]
    r9 = v17279;

    // 0x140cf2e96: mov rdi, qword ptr [rbp - 0x70]
    rdi = v12551;

    // 0x140cf2eaf: mov rcx, r12
    rcx = v17791;

    // 0x140cf2eed: mov r10, qword ptr [rbp - 0x48]
    r10 = v17311;

    // 0x140cf2f0d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12943;

    // 0x140cf2f32: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17871;

    // 0x140cf2f46: mov rdi, r14
    rdi = v18150;

    // 0x140cf2f60: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v17357;

    // 0x140cf2f7b: mov r9, qword ptr [rbp - 0x90]
    r9 = v12328;

    // 0x140cf2f8a: mov rax, qword ptr [rbp - 0xe0]
    rax = v17545;

    // 0x140cf2fa3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v17791;

    // 0x140cf2fb4: mov r13, rcx
    r13 = v18129;

    // 0x140cf2fbc: mov r8, rdi
    r8 = v18157;

    // 0x140cf2fc6: mov r12, qword ptr [rbp - 0x98]
    r12 = v18053;

    // 0x140cf301b: mov r14, qword ptr [rbp - 0xf8]
    r14 = v17969;

    // 0x140cf3081: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13372;

    // 0x140cf3088: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v17357;

    // 0x140cf30df: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v17403;

    // 0x140cf310a: mov rcx, rsi
    rcx = v18820;

    // 0x140cf310d: or rcx, rax
    rcx = v18887;

    // 0x140cf3127: mov rcx, qword ptr [rbp - 0x118]
    rcx = v12074;

    // 0x140cf3131: or r8, rax
    r8 = v18898;

    // 0x140cf3142: sub rdx, rcx
    rdx = v18925;

    // 0x140cf3145: imul rdx, qword ptr [rbp - 0x30]
    rdx = v18929;

    // 0x140cf3161: mov r8, qword ptr [rbp - 0x50]
    r8 = v17443;

    // 0x140cf31ab: mov r8, qword ptr [rbp - 0xa8]
    r8 = v17565;

    // 0x140cf31d5: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v17948;

    // 0x140cf320a: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v17423;

    // 0x140cf3248: mov r8, qword ptr [rbp - 0x18]
    r8 = v17871;

    // 0x140cf3267: mov r15, qword ptr [rbp - 0xe0]
    r15 = v17545;

    // 0x140cf3293: mov r12, qword ptr [rbp - 0x200]
    r12 = v14832;

    // 0x140cf329a: mov r15, qword ptr [rbp - 0x1f8]
    r15 = v15010;

    // 0x140cf32b1: mov r15, qword ptr [rbp - 0x98]
    r15 = v18053;

    // 0x140cf335f: mov r12, qword ptr [rbp - 0x198]
    r12 = v10862;

    // 0x140cf3366: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v16595;

    // 0x140cf3371: mov rcx, qword ptr [rbp - 0x120]
    rcx = v16731;

    // 0x140cf3380: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v16818;

    // 0x140cf339a: mov r9, qword ptr [rbp - 0x118]
    r9 = v12074;

    // 0x140cf33a1: lea rcx, [rdx + r9]
    rcx = v18937;

    // 0x140cf33a8: add rax, rsi
    rax = v19670;

    // 0x140cf33ab: mov r14, qword ptr [rbp - 0x108]
    r14 = v15712;

    // 0x140cf33c4: add rdx, rax
    rdx = v18937;

    // 0x140cf33cd: mov rdi, rdx
    rdi = v19714;

    // 0x140cf33d0: sub rdi, r9
    rdi = v19722;

    // 0x140cf33d3: mov r9, qword ptr [rbp - 0x38]
    r9 = v16023;

    // 0x140cf33db: mov r11, qword ptr [rbp - 0xf0]
    r11 = v11504;

    // 0x140cf33e5: sub rdi, rsi
    rdi = v19740;

    // 0x140cf33ed: sub rdx, rsi
    rdx = v19714;

    // 0x140cf33f0: sub rdx, rdi
    rdx = v19760;

    // 0x140cf33fb: add rax, rcx
    rax = v19668;

    // 0x140cf33fe: add rax, rsi
    rax = v19780;

    // 0x140cf3401: add rax, rdi
    rax = v19788;

    // 0x140cf3404: add rax, rdx
    rax = v19796;

    // 0x140cf3407: mov rsi, r12
    rsi = v19600;

    // 0x140cf341c: mov r12, r11
    r12 = v19738;

    // 0x140cf341f: imul rax, r11
    rax = v19825;

    // 0x140cf3423: mov rdx, qword ptr [rbp - 0x218]
    rdx = v12087;

    // 0x140cf342a: sub rax, rdx
    rax = t215;

    // 0x140cf342d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15506;

    // 0x140cf3431: imul rax, rdi
    rax = v19835;

    // 0x140cf3435: mov rcx, r11
    rcx = v19738;

    // 0x140cf3438: sub rcx, rdx
    rcx = t216;

    // 0x140cf343b: sub rcx, rax
    rcx = t217;

    // 0x140cf3442: add rcx, rax
    rcx = v19845;

    // 0x140cf3445: add rdx, rcx
    rdx = t218;

    // 0x140cf3448: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v16775;

    // 0x140cf344f: or rbx, r9
    rbx = v19732;

    // 0x140cf3452: neg rcx
    rcx = t219;

    // 0x140cf3459: add rcx, rdx
    rcx = v19879;

    // 0x140cf3463: mov r15, rsi
    r15 = v19812;

    // 0x140cf3466: mov r10, qword ptr [rbp - 0x220]
    r10 = v12100;

    // 0x140cf346d: mov r9, qword ptr [rbp - 0x180]
    r9 = v12048;

    // 0x140cf3474: sub r10, r9
    r10 = t220;

    // 0x140cf3481: mov rdx, qword ptr [rbp - 0x188]
    rdx = v15357;

    // 0x140cf3488: imul rax, rdx
    rax = t221;

    // 0x140cf3496: imul rcx, rdx
    rcx = t222;

    // 0x140cf349a: imul rdx, r10
    rdx = t223;

    // 0x140cf349e: add r9, rdx
    r9 = t224;

    // 0x140cf34ab: sub rsi, r9
    rsi = t225;

    // 0x140cf34ae: imul rsi, rdi
    rsi = v19969;

    // 0x140cf34bc: mov r11, qword ptr [rbp - 0x170]
    r11 = v12263;

    // 0x140cf34c6: sub rdi, r9
    rdi = t226;

    // 0x140cf34c9: sub rdi, rsi
    rdi = t227;

    // 0x140cf34d6: add r8, rdi
    r8 = t228;

    // 0x140cf34d9: add r9, rsi
    r9 = t229;

    // 0x140cf34dc: add rsi, rdx
    rsi = t230;

    // 0x140cf34df: mov rdx, r10
    rdx = v19933;

    // 0x140cf34e2: sub rdx, rsi
    rdx = t231;

    // 0x140cf34e9: add r9, r8
    r9 = v20018;

    // 0x140cf34ec: sub rdx, r8
    rdx = v20036;

    // 0x140cf34f3: add rdx, r9
    rdx = v20048;

    // 0x140cf3507: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v12022;

    // 0x140cf3511: add rdi, qword ptr [rbp - 0x210]
    rdi = t232;

    // 0x140cf3518: mov rdx, qword ptr [rbp - 0x178]
    rdx = v11564;

    // 0x140cf3588: sub r9d, edi
    r9 = t233;

    // 0x140cf358b: imul r9d, r11d
    r9 = t233;

    // 0x140cf358f: add r9d, edi
    r9 = t234;

    // 0x140cf3595: sub r10d, r9d
    r10 = t235;

    // 0x140cf359c: sub r12d, r9d
    r12 = t236;

    // 0x140cf35a1: sub ebx, r9d
    rbx = t237;

    // 0x140cf35a4: add r9d, r10d
    r9 = t234;

    // 0x140cf35a7: sub r12d, r10d
    r12 = t236;

    // 0x140cf35aa: sub ebx, r10d
    rbx = t237;

    // 0x140cf35ad: mov r10, r12
    r10 = v20270;

    // 0x140cf35b0: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v16302;

    // 0x140cf35bb: add r9d, r10d
    r9 = t234;

    // 0x140cf35be: sub ebx, r10d
    rbx = t237;

    // 0x140cf35c5: add ebx, r9d
    rbx = t234;

    // 0x140cf35c8: mov r9, qword ptr [rbp - 0x198]
    r9 = v10862;

    // 0x140cf35d6: shr rdi, 0x20
    rdi = t238;

    // 0x140cf35de: sub r8d, edi
    r8 = t239;

    // 0x140cf35e1: imul r8d, r11d
    r8 = t239;

    // 0x140cf35e5: add r8d, edi
    r8 = t240;

    // 0x140cf35ec: sub esi, r8d
    rsi = t241;

    // 0x140cf3609: sub ebx, r8d
    rbx = t242;

    // 0x140cf3610: sub edx, r8d
    rdx = t243;

    // 0x140cf3613: add r8d, esi
    r8 = t240;

    // 0x140cf3616: sub ebx, esi
    rbx = t242;

    // 0x140cf3618: sub edx, esi
    rdx = t243;

    // 0x140cf361e: mov r10, r12
    r10 = v20288;

    // 0x140cf3621: add r8d, ebx
    r8 = t240;

    // 0x140cf3624: sub edx, ebx
    rdx = t243;

    // 0x140cf362a: add edx, r8d
    rdx = t240;

    // 0x140cf362d: mov r12, r9
    r12 = v20322;

    // 0x140cf364c: add rdx, rcx
    rdx = t244;

    // 0x140cf364f: imul rdx, qword ptr [rbp - 0x30]
    rdx = v20515;

    // 0x140cf3654: sub rcx, rdx
    rcx = t245;

    // 0x140cf3661: add rsi, rcx
    rsi = t246;

    // 0x140cf366c: sub rcx, rsi
    rcx = v20527;

    // 0x140cf3679: add rdi, rcx
    rdi = t247;

    // 0x140cf3681: sub rcx, rdi
    rcx = v20549;

    // 0x140cf368e: add r8, rcx
    r8 = t248;

    // 0x140cf3696: sub rcx, r8
    rcx = v20571;

    // 0x140cf36a3: add r9, rcx
    r9 = t249;

    // 0x140cf36aa: sub rcx, r9
    rcx = v20593;

    // 0x140cf36b7: add r10, rcx
    r10 = t250;

    // 0x140cf36c2: add rax, qword ptr [rbp - 0x190]
    rax = t251;

    // 0x140cf36c9: add rax, rdx
    rax = t252;

    // 0x140cf36cc: add rax, rsi
    rax = v20645;

    // 0x140cf36cf: add rax, rdi
    rax = v20653;

    // 0x140cf36d2: add rax, r8
    rax = v20661;

    // 0x140cf36d5: add rax, r9
    rax = v20669;

    // 0x140cf36d8: add rax, r10
    rax = v20677;

    // 0x140cf36e5: add rcx, rax
    rcx = t253;

    // 0x140cf36e8: add rcx, qword ptr [rbp - 0xe8]
    rcx = t254;

    // 0x140cf36f6: pop rbp
    rbp = v11382;

    // 0x140586a6e: mov rbp, rsp
    rbp = v20724;

    // 0x140586a71: sub rsp, 0x2c8
    rsp = 0x7fff001feb68;

    // 0x140586a78: mov r13, r12
    r13 = v20490;

    // 0x140586a82: mov r9, qword ptr [r12 + 0x50]
    r9 = v10890;

    // 0x140586a87: mov rsi, qword ptr [r12 + 0x158]
    rsi = v10955;

    // 0x140586a9d: mov rcx, r9
    rcx = v20759;

    // 0x140586aa0: and rcx, r11
    rcx = t255;

    // 0x140586aad: imul rdx, rsi
    rdx = t256;

    // 0x140586ab1: mov eax, edx
    rax = t257;

    // 0x140586ab3: and eax, 0xfffff
    rax = t258;

    // 0x140586ab8: shl eax, 3
    rax = t259;

    // 0x140586ac2: lea rax, [rax + rax*2]
    rax = t260;

    // 0x140586ac6: mov rsi, rdx
    rsi = v20787;

    // 0x140586ac9: mov r10, rdx
    r10 = v20787;

    // 0x140586ad3: shr rsi, 0x14
    rsi = t261;

    // 0x140586adc: and rsi, rdx
    rsi = t262;

    // 0x140586ae6: lea edx, [rsi*8]
    rdx = t263;

    // 0x140586aed: lea rsi, [rdx + rdx*2]
    rsi = t264;

    // 0x140586af1: mov rdi, rsi
    rdi = v20868;

    // 0x140586af4: shl rdi, 0x14
    rdi = t265;

    // 0x140586af8: add rdi, rax
    rdi = t266;

    // 0x140586b05: mov r8, rdi
    r8 = v20879;

    // 0x140586b08: and r8, rdx
    r8 = t267;

    // 0x140586b0b: mov rbx, r8
    rbx = v20891;

    // 0x140586b15: lea r8, [rdi + r9]
    r8 = t268;

    // 0x140586b19: and r8, r11
    r8 = t269;

    // 0x140586b1c: mov r14, r9
    r14 = v20759;

    // 0x140586b26: shr r9, 0x28
    r9 = t270;

    // 0x140586b2f: lea rcx, [r14 + rdi + 0x10]
    rcx = t271;

    // 0x140586b34: seta dl
    rdx = t272;

    // 0x140586b37: and rcx, r11
    rcx = t273;

    // 0x140586b3e: adc edx, r9d
    rdx = t274;

    // 0x140586b41: shr r10, 0x28
    r10 = t275;

    // 0x140586b4a: and rdi, r10
    rdi = t276;

    // 0x140586b54: shr esi, 0x14
    rsi = t277;

    // 0x140586b57: lea rdi, [rdi + rdi*2]
    rdi = t278;

    // 0x140586b5b: lea rsi, [rsi + rdi*8]
    rsi = t279;

    // 0x140586b5f: shr r10d, 0x14
    r10 = t280;

    // 0x140586b6a: lea rdi, [r10 + r10*2]
    rdi = t281;

    // 0x140586b6e: shl edi, 0x17
    rdi = t282;

    // 0x140586b74: adc rdi, rsi
    rdi = t283;

    // 0x140586b7e: lea r15d, [rdi + rdx]
    r15 = t284;

    // 0x140586b82: shl r15, 0x28
    r15 = t285;

    // 0x140586b86: or r15, rcx
    r15 = t286;

    // 0x140586b89: mov r12, qword ptr [r12 + 0x198]
    r12 = t287;

    // 0x140586bb4: seta dl
    rdx = t288;

    // 0x140586bb7: mov r11, rdx
    r11 = v21128;

    // 0x140586bc1: mov rax, qword ptr [r13 + 0xf0]
    rax = v19804;

    // 0x140586bd2: mov rsi, rax
    rsi = v21143;

    // 0x140586bdc: mov rcx, rsi
    rcx = v21156;

    // 0x140586be3: mov r10, rsi
    r10 = v21156;

    // 0x140586bf7: mov r8, rax
    r8 = v21143;

    // 0x140586c01: mov rcx, r8
    rcx = v21196;

    // 0x140586c08: mov r9, r8
    r9 = v21196;

    // 0x140586c27: sub r8, r15
    r8 = t289;

    // 0x140586c2a: imul r8, r11
    r8 = t290;

    // 0x140586c38: xor rdi, r12
    rdi = t291;

    // 0x140586c45: sub rsi, rdi
    rsi = t292;

    // 0x140586c4b: mov rdx, r10
    rdx = v21232;

    // 0x140586c5b: sete bl
    rbx = t293;

    // 0x140586c6b: mov r10, rax
    r10 = v21143;

    // 0x140586c79: mov rcx, r10
    rcx = v21327;

    // 0x140586c80: mov r11, r10
    r11 = v21327;

    // 0x140586ca8: sete r14b
    r14 = t294;

    // 0x140586cc1: mov rcx, rax
    rcx = v21410;

    // 0x140586cc8: mov r11, rax
    r11 = v21410;

    // 0x140586cd9: mov ecx, r14d
    rcx = t295;

    // 0x140586cdc: and cl, bl
    rcx = t296;

    // 0x140586cee: mov r9, qword ptr [r13]
    r9 = v19602;

    // 0x140586cf9: mov rdx, qword ptr [r13 + 8]
    rdx = v19615;

    // 0x140586d04: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x140586d0f: mov rdx, qword ptr [r13 + 0x48]
    rdx = v10877;

    // 0x140586d1a: mov rdx, qword ptr [r13 + 0x88]
    rdx = v10903;

    // 0x140586d28: mov r9, qword ptr [r13 + 0xa8]
    r9 = v19636;

    // 0x140586d2f: mov rdx, qword ptr [r13 + 0xc0]
    rdx = v2390;

    // 0x140586d3d: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x140586d4b: mov rdx, qword ptr [r13 + 0xf8]
    rdx = v10916;

    // 0x140586d59: mov rdx, qword ptr [r13 + 0x100]
    rdx = v10929;

    // 0x140586d83: mov rdx, qword ptr [r13 + 0x150]
    rdx = v19908;

    // 0x140586d91: mov rax, qword ptr [r13 + 0x170]
    rax = v20068;

    // 0x140586dc4: lea rax, [rsi + r15]
    rax = t297;

    // 0x140586dcc: mov r11, rcx
    r11 = v21674;

    // 0x140586dde: setb dl
    rdx = t298;

    // 0x140586df8: seta r8b
    r8 = t299;

    // 0x140586e0a: add rsi, r13
    rsi = t300;

    // 0x140586e0d: sub rsi, rax
    rsi = v21753;

    // 0x140586e10: add rax, rdi
    rax = v21263;

    // 0x140586e13: mov cl, byte ptr [rbp - 0xa8]
    rcx = t301;

    // 0x140586e19: or cl, r8b
    rcx = t302;

    // 0x140586e1c: movzx ecx, cl
    rcx = t303;

    // 0x140586e1f: imul rsi, rcx
    rsi = t304;

    // 0x140586e23: mov r8, rcx
    r8 = v21788;

    // 0x140586e26: add rax, rsi
    rax = t305;

    // 0x140586e47: xor rax, r12
    rax = t306;

    // 0x140586e54: sub rcx, rax
    rcx = t307;

    // 0x140586e57: lea rsi, [rcx + r15]
    rsi = t308;

    // 0x140586e5f: add rcx, r13
    rcx = t309;

    // 0x140586e62: sub rcx, rsi
    rcx = v21844;

    // 0x140586e65: add rsi, rax
    rsi = v21821;

    // 0x140586e68: imul rcx, r8
    rcx = t310;

    // 0x140586e6c: add rsi, rcx
    rsi = t311;

    // 0x140586e86: xor rax, r12
    rax = t312;

    // 0x140586e93: sub rcx, rax
    rcx = t313;

    // 0x140586e96: lea rsi, [rcx + r15]
    rsi = t314;

    // 0x140586e9e: add rcx, r13
    rcx = t315;

    // 0x140586ea1: sub rcx, rsi
    rcx = v21909;

    // 0x140586ea4: add rsi, rax
    rsi = v21886;

    // 0x140586ea7: imul rcx, r8
    rcx = t316;

    // 0x140586eab: add rsi, rcx
    rsi = t317;

    // 0x140586ec6: xor rax, r12
    rax = t318;

    // 0x140586ed3: sub rcx, rax
    rcx = t319;

    // 0x140586ed6: lea rsi, [rcx + r15]
    rsi = t320;

    // 0x140586ede: add rcx, r13
    rcx = t321;

    // 0x140586ee1: sub rcx, rsi
    rcx = v21974;

    // 0x140586ee4: add rsi, rax
    rsi = v21951;

    // 0x140586ee7: imul rcx, r8
    rcx = t322;

    // 0x140586eeb: add rsi, rcx
    rsi = t323;

    // 0x140586f09: xor rax, r12
    rax = t324;

    // 0x140586f0c: mov rdx, r15
    rdx = v21681;

    // 0x140586f1c: sub rcx, rax
    rcx = t325;

    // 0x140586f1f: lea rsi, [rcx + rdx]
    rsi = t326;

    // 0x140586f23: mov r14, rdx
    r14 = v22036;

    // 0x140586f2a: mov rdx, r13
    rdx = v21751;

    // 0x140586f30: add rcx, rdx
    rcx = t327;

    // 0x140586f33: mov rbx, rdx
    rbx = v22064;

    // 0x140586f36: sub rcx, rsi
    rcx = v22072;

    // 0x140586f39: add rax, r9
    rax = t328;

    // 0x140586f3c: mov rdx, r9
    rdx = v21542;

    // 0x140586f3f: add rax, rsi
    rax = v22090;

    // 0x140586f42: imul rcx, r8
    rcx = t329;

    // 0x140586f46: add rax, rcx
    rax = t330;

    // 0x140586f67: xor rax, r12
    rax = t331;

    // 0x140586f74: sub rcx, rax
    rcx = t332;

    // 0x140586f77: lea rsi, [rcx + r15]
    rsi = t333;

    // 0x140586f7f: add rcx, r13
    rcx = t334;

    // 0x140586f82: sub rcx, rsi
    rcx = v22160;

    // 0x140586f85: add rsi, rax
    rsi = v22137;

    // 0x140586f88: imul rcx, r8
    rcx = t335;

    // 0x140586f8c: add rsi, rcx
    rsi = t336;

    // 0x140586faa: xor rax, r12
    rax = t337;

    // 0x140586fb7: sub rcx, rax
    rcx = t338;

    // 0x140586fba: lea rsi, [rcx + r15]
    rsi = t339;

    // 0x140586fc2: add rcx, r13
    rcx = t340;

    // 0x140586fc5: sub rcx, rsi
    rcx = v22236;

    // 0x140586fc8: add rsi, rax
    rsi = v22213;

    // 0x140586fcb: imul rcx, r8
    rcx = t341;

    // 0x140586fcf: add rsi, rcx
    rsi = t342;

    // 0x140586ff0: xor rax, r12
    rax = t343;

    // 0x140586ffd: sub rcx, rax
    rcx = t344;

    // 0x140587000: lea rsi, [rcx + r14]
    rsi = t345;

    // 0x140587008: add rcx, rbx
    rcx = t346;

    // 0x14058700b: sub rcx, rsi
    rcx = v22312;

    // 0x14058700e: add rax, r9
    rax = t347;

    // 0x140587011: add rax, rsi
    rax = v22328;

    // 0x140587014: imul rcx, r8
    rcx = t348;

    // 0x140587018: add rax, rcx
    rax = t349;

    // 0x140587025: xor rcx, r12
    rcx = t350;

    // 0x140587039: add rsi, rcx
    rsi = t351;

    // 0x14058705b: xor rax, r12
    rax = t352;

    // 0x140587068: sub rcx, rax
    rcx = t353;

    // 0x14058706b: lea rsi, [rcx + r14]
    rsi = t354;

    // 0x14058707b: add rcx, rbx
    rcx = t355;

    // 0x14058707e: sub rcx, rsi
    rcx = v22457;

    // 0x140587081: add rax, r9
    rax = t356;

    // 0x140587084: mov r15, r9
    r15 = v21542;

    // 0x14058708e: add rax, rsi
    rax = v22473;

    // 0x140587091: mov r9, r8
    r9 = v21794;

    // 0x140587098: imul rcx, r8
    rcx = t357;

    // 0x14058709c: add rax, rcx
    rax = t358;

    // 0x1405870a9: xor r8, r12
    r8 = t359;

    // 0x1405870b6: sub rcx, r8
    rcx = t360;

    // 0x1405870b9: lea rsi, [rcx + r14]
    rsi = t361;

    // 0x1405870c1: add rcx, rbx
    rcx = t362;

    // 0x1405870c4: mov rdx, rbx
    rdx = v22080;

    // 0x1405870cb: sub rcx, rsi
    rcx = v22552;

    // 0x1405870ce: add r8, r15
    r8 = t363;

    // 0x1405870d1: add r8, rsi
    r8 = v22581;

    // 0x1405870d4: imul rcx, r9
    rcx = t364;

    // 0x1405870d8: add r8, rcx
    r8 = t365;

    // 0x1405870db: mov rcx, r10
    rcx = v21947;

    // 0x1405870ed: mov r11, rdi
    r11 = v21882;

    // 0x140587127: mov esi, r12d
    rsi = t366;

    // 0x14058712a: xor esi, 0xf83f7746
    rsi = t367;

    // 0x140587130: add esi, 0xaa487aec
    rsi = t368;

    // 0x1405871ba: mov r13, qword ptr [rbp - 0x250]
    r13 = v21635;

    // 0x1405871c1: imul rax, r13
    rax = t369;

    // 0x1405871c5: mov r10, rax
    r10 = v22930;

    // 0x1405871da: xor rsi, r12
    rsi = t370;

    // 0x1405871ec: seta cl
    rcx = t371;

    // 0x1405871ef: mov rdi, rcx
    rdi = v22984;

    // 0x140587203: imul rax, r13
    rax = t372;

    // 0x140587207: add rax, rdx
    rax = t373;

    // 0x140587211: sub rax, rsi
    rax = t374;

    // 0x14058721e: add rcx, rax
    rcx = t375;

    // 0x140587221: mov rax, qword ptr [rbp - 0xb0]
    rax = v21708;

    // 0x140587228: or rax, rdi
    rax = t376;

    // 0x14058722b: imul rcx, rax
    rcx = t377;

    // 0x14058722f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v22098;

    // 0x140587236: lea r12, [rsi + rdx]
    r12 = t378;

    // 0x14058723a: add r12, r10
    r12 = t379;

    // 0x14058723d: add r12, rcx
    r12 = t380;

    // 0x140587255: mov r10, rdi
    r10 = v23083;

    // 0x140587361: mov r11, qword ptr [rbp - 0x80]
    r11 = v21095;

    // 0x140587365: xor rsi, r11
    rsi = t381;

    // 0x140587368: mov rdi, qword ptr [rbp - 0x20]
    rdi = v22056;

    // 0x14058736c: sub rdi, rsi
    rdi = t382;

    // 0x140587379: add r10, rdi
    r10 = t383;

    // 0x14058737c: mov rax, rdx
    rax = v23055;

    // 0x14058738d: add rsi, rax
    rsi = t384;

    // 0x14058739a: add r9, rsi
    r9 = t385;

    // 0x1405873a2: add r9, r10
    r9 = v23580;

    // 0x1405873b1: shr ebx, cl
    rbx = 0xd4626;

    // 0x1405873ba: mov r15, rax
    r15 = v23631;

    // 0x1405873bd: sub r15, rdi
    r15 = 0xfffffffffffffed0;

    // 0x1405873c0: mov rcx, rdx
    rcx = v23055;

    // 0x1405873d4: xor rdi, r11
    rdi = t386;

    // 0x1405873d7: add rdi, rcx
    rdi = t387;

    // 0x1405873e4: mov rax, qword ptr [rbp - 0x30]
    rax = v22930;

    // 0x1405873e8: mov r11, rax
    r11 = v23683;

    // 0x1405873eb: xor r11, r10
    r11 = t388;

    // 0x1405873ee: imul r11, r10
    r11 = t389;

    // 0x1405873f2: mov rcx, r11
    rcx = v23694;

    // 0x1405873f5: shr rcx, 0x3c
    rcx = t390;

    // 0x1405873f9: mov rdx, r11
    rdx = v23694;

    // 0x1405873fc: shr rdx, 0x20
    rdx = t391;

    // 0x140587400: shr rdx, cl
    rdx = t392;

    // 0x14058740d: add r14, rdi
    r14 = t393;

    // 0x140587410: xor rdx, r11
    rdx = t394;

    // 0x140587413: imul rdx, r10
    rdx = t395;

    // 0x140587421: mov r10, rax
    r10 = v23683;

    // 0x140587424: mov r11, rax
    r11 = v23683;

    // 0x140587427: xor r10, rdi
    r10 = t396;

    // 0x14058742a: imul r10, rdi
    r10 = t397;

    // 0x14058742e: mov rcx, r10
    rcx = v23757;

    // 0x140587431: shr rcx, 0x3c
    rcx = t398;

    // 0x140587435: mov rsi, r10
    rsi = v23757;

    // 0x140587438: shr rsi, 0x20
    rsi = t399;

    // 0x14058743c: shr rsi, cl
    rsi = t400;

    // 0x14058743f: xor rsi, r10
    rsi = t401;

    // 0x140587442: imul rsi, rdi
    rsi = t402;

    // 0x140587446: imul r9, qword ptr [rbp - 0xf8]
    r9 = t403;

    // 0x14058744e: xor rdx, rsi
    rdx = t404;

    // 0x14058745d: xor r10, rdx
    r10 = t405;

    // 0x140587460: setne cl
    rcx = t406;

    // 0x14058746a: movabs rdi, 0x2a46db622dc8d257
    rdi = 0x2a46db622dc8d257;

    // 0x140587474: xor r11, rdi
    r11 = t407;

    // 0x140587477: imul r11, rdi
    r11 = t408;

    // 0x14058747b: mov rcx, r11
    rcx = v23846;

    // 0x14058747e: shr rcx, 0x3c
    rcx = t409;

    // 0x140587482: mov rdx, r11
    rdx = v23846;

    // 0x140587485: shr rdx, 0x20
    rdx = t410;

    // 0x140587489: shr rdx, cl
    rdx = t411;

    // 0x14058748c: movabs rcx, 0x13100feed5d16e2b
    rcx = 0x13100feed5d16e2b;

    // 0x140587496: mov r13d, dword ptr [rbp - 0x48]
    r13 = 0x71c5ce21;

    // 0x14058749e: xor rdx, r11
    rdx = t412;

    // 0x1405874a1: imul rdx, rdi
    rdx = t413;

    // 0x1403dec0c: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xec;
    *(uint64_t*)0x7fff001fee38 = 0x1403dec11;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t414;
    *(uint8_t*)0x7fff001fee4e = t415;
    *(uint8_t*)0x7fff001fee4d = t416;
    *(uint8_t*)0x7fff001fee4c = t417;
    *(uint8_t*)0x7fff001fee4b = t418;
    *(uint8_t*)0x7fff001fee4a = t419;
    *(uint8_t*)0x7fff001fee49 = t420;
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
    *(uint8_t*)0x7fff001fee77 = t421;
    *(uint8_t*)0x7fff001fee76 = t422;
    *(uint8_t*)0x7fff001fee75 = t423;
    *(uint8_t*)0x7fff001fee74 = t424;
    *(uint8_t*)0x7fff001fee73 = t425;
    *(uint8_t*)0x7fff001fee72 = t426;
    *(uint8_t*)0x7fff001fee71 = t427;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t428;
    *(uint8_t*)0x7fff001fee96 = t429;
    *(uint8_t*)0x7fff001fee95 = t430;
    *(uint8_t*)0x7fff001fee94 = t431;
    *(uint8_t*)0x7fff001fee93 = t432;
    *(uint8_t*)0x7fff001fee92 = t433;
    *(uint8_t*)0x7fff001fee91 = t434;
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
    *(uint8_t*)0x7fff001feecf = t435;
    *(uint8_t*)0x7fff001feece = t436;
    *(uint8_t*)0x7fff001feecd = t437;
    *(uint8_t*)0x7fff001feecc = t438;
    *(uint8_t*)0x7fff001feecb = t439;
    *(uint8_t*)0x7fff001feeca = t440;
    *(uint8_t*)0x7fff001feec9 = t441;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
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
    *(uint8_t*)0x7fff001fef2f = t449;
    *(uint8_t*)0x7fff001fef2e = t450;
    *(uint8_t*)0x7fff001fef2d = t451;
    *(uint8_t*)0x7fff001fef2c = t452;
    *(uint8_t*)0x7fff001fef2b = t453;
    *(uint8_t*)0x7fff001fef2a = t454;
    *(uint8_t*)0x7fff001fef29 = t455;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t456;
    *(uint8_t*)0x7fff001fef3e = t457;
    *(uint8_t*)0x7fff001fef3d = t458;
    *(uint8_t*)0x7fff001fef3c = t459;
    *(uint8_t*)0x7fff001fef3b = t460;
    *(uint8_t*)0x7fff001fef3a = t461;
    *(uint8_t*)0x7fff001fef39 = t462;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t463;
    *(uint8_t*)0x7fff001fef46 = t464;
    *(uint8_t*)0x7fff001fef45 = t465;
    *(uint8_t*)0x7fff001fef44 = t466;
    *(uint8_t*)0x7fff001fef43 = t467;
    *(uint8_t*)0x7fff001fef42 = t468;
    *(uint8_t*)0x7fff001fef41 = t469;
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
    *(uint8_t*)0x7fff001fef67 = t470;
    *(uint8_t*)0x7fff001fef66 = t471;
    *(uint8_t*)0x7fff001fef65 = t472;
    *(uint8_t*)0x7fff001fef64 = t473;
    *(uint8_t*)0x7fff001fef63 = t474;
    *(uint8_t*)0x7fff001fef62 = t475;
    *(uint8_t*)0x7fff001fef61 = t476;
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
    *(uint8_t*)0x7fff001fef97 = t477;
    *(uint8_t*)0x7fff001fef96 = t478;
    *(uint8_t*)0x7fff001fef95 = t479;
    *(uint8_t*)0x7fff001fef94 = t480;
    *(uint8_t*)0x7fff001fef93 = t481;
    *(uint8_t*)0x7fff001fef92 = t482;
    *(uint8_t*)0x7fff001fef91 = t483;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t484;
    *(uint8_t*)0x7fff001fef9e = t485;
    *(uint8_t*)0x7fff001fef9d = t486;
    *(uint8_t*)0x7fff001fef9c = t487;
    *(uint8_t*)0x7fff001fef9b = t488;
    *(uint8_t*)0x7fff001fef9a = t489;
    *(uint8_t*)0x7fff001fef99 = t490;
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
    *(uint8_t*)0x7fff001fefb7 = t491;
    *(uint8_t*)0x7fff001fefb6 = t492;
    *(uint8_t*)0x7fff001fefb5 = t493;
    *(uint8_t*)0x7fff001fefb4 = t494;
    *(uint8_t*)0x7fff001fefb3 = t495;
    *(uint8_t*)0x7fff001fefb2 = t496;
    *(uint8_t*)0x7fff001fefb1 = t497;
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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403dec1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400b01c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400b01d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14107597d: push rbp
    *(uint8_t*)0x7fff001fee37 = t470;
    *(uint8_t*)0x7fff001fee36 = t471;
    *(uint8_t*)0x7fff001fee35 = t472;
    *(uint8_t*)0x7fff001fee34 = t473;
    *(uint8_t*)0x7fff001fee33 = t474;
    *(uint8_t*)0x7fff001fee32 = t475;
    *(uint8_t*)0x7fff001fee31 = t476;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141075a42: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v2919;

    // 0x141075a8f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141075aa5: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3096;

    // 0x141075aba: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x141075abe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x422e896a1c294925;

    // 0x141075ad2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x422e896a1c294926;

    // 0x141075b47: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141075b7c: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v3277;

    // 0x141075b90: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141075ba4: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3210;

    // 0x141075bd7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141075bde: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x141075bed: mov dword ptr [rbp - 0x11c], esi
    *(uint32_t*)0x7fff001fed14 = 0x1;

    // 0x141075bf5: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3480;

    // 0x141075c0a: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3162;

    // 0x141075c0e: mov qword ptr [rbp - 0x180], r12
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x141075c19: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3544;

    // 0x141075c25: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3557;

    // 0x141075c31: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t498;
    *(uint8_t*)0x7fff001fecbe = t499;
    *(uint8_t*)0x7fff001fecbd = t500;
    *(uint8_t*)0x7fff001fecbc = t501;
    *(uint8_t*)0x7fff001fecbb = t502;
    *(uint8_t*)0x7fff001fecba = t503;
    *(uint8_t*)0x7fff001fecb9 = t504;
    *(uint64_t*)0x7fff001fecb8 = v3570;

    // 0x141075c40: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t505;
    *(uint8_t*)0x7fff001fedee = t506;
    *(uint8_t*)0x7fff001feded = t507;
    *(uint8_t*)0x7fff001fedec = t508;
    *(uint8_t*)0x7fff001fedeb = t509;
    *(uint8_t*)0x7fff001fedea = t510;
    *(uint8_t*)0x7fff001fede9 = t511;
    *(uint64_t*)0x7fff001fede8 = v3583;

    // 0x141075c54: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3598;

    // 0x141075c63: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t512;
    *(uint8_t*)0x7fff001fed8e = t513;
    *(uint8_t*)0x7fff001fed8d = t514;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint8_t*)0x7fff001fed8b = t516;
    *(uint8_t*)0x7fff001fed8a = t517;
    *(uint8_t*)0x7fff001fed89 = t518;
    *(uint64_t*)0x7fff001fed88 = v3611;

    // 0x141075c72: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t519;
    *(uint8_t*)0x7fff001fed86 = t520;
    *(uint8_t*)0x7fff001fed85 = t521;
    *(uint8_t*)0x7fff001fed84 = t522;
    *(uint8_t*)0x7fff001fed83 = t523;
    *(uint8_t*)0x7fff001fed82 = t524;
    *(uint8_t*)0x7fff001fed81 = t525;
    *(uint64_t*)0x7fff001fed80 = v3624;

    // 0x141075c81: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t526;
    *(uint8_t*)0x7fff001fecae = t527;
    *(uint8_t*)0x7fff001fecad = t528;
    *(uint8_t*)0x7fff001fecac = t529;
    *(uint8_t*)0x7fff001fecab = t530;
    *(uint8_t*)0x7fff001fecaa = t531;
    *(uint8_t*)0x7fff001feca9 = t532;
    *(uint64_t*)0x7fff001feca8 = v3637;

    // 0x141075c90: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t533;
    *(uint8_t*)0x7fff001fed9e = t534;
    *(uint8_t*)0x7fff001fed9d = t535;
    *(uint8_t*)0x7fff001fed9c = t536;
    *(uint8_t*)0x7fff001fed9b = t537;
    *(uint8_t*)0x7fff001fed9a = t538;
    *(uint8_t*)0x7fff001fed99 = t539;
    *(uint64_t*)0x7fff001fed98 = v3650;

    // 0x141075d0c: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3780;

    // 0x141075d66: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v3776;

    // 0x141075d7f: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3916;

    // 0x141075dc2: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3989;

    // 0x141075ddc: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v4027;

    // 0x141075de7: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4045;

    // 0x141075deb: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v3862;

    // 0x141075e9b: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v4281;

    // 0x141075ea8: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x141075ebb: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4163;

    // 0x141075ee4: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4270;

    // 0x141075ef7: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v4401;

    // 0x141075f39: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4472;

    // 0x141075f5e: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4521;

    // 0x141075f6a: mov dword ptr [rbp - 0x114], ecx
    *(uint32_t*)0x7fff001fed1c = 0x1;

    // 0x141075f70: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3596;

    // 0x141075f93: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4593;

    // 0x141075fb9: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001feca7 = t540;
    *(uint8_t*)0x7fff001feca6 = t541;
    *(uint8_t*)0x7fff001feca5 = t542;
    *(uint8_t*)0x7fff001feca4 = t543;
    *(uint8_t*)0x7fff001feca3 = t544;
    *(uint8_t*)0x7fff001feca2 = t545;
    *(uint8_t*)0x7fff001feca1 = t546;
    *(uint64_t*)0x7fff001feca0 = v4638;

    // 0x141076007: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001feca7 = t547;
    *(uint8_t*)0x7fff001feca6 = t548;
    *(uint8_t*)0x7fff001feca5 = t549;
    *(uint8_t*)0x7fff001feca4 = t550;
    *(uint8_t*)0x7fff001feca3 = t551;
    *(uint8_t*)0x7fff001feca2 = t552;
    *(uint8_t*)0x7fff001feca1 = t553;
    *(uint64_t*)0x7fff001feca0 = v4718;

    // 0x141076058: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4797;

    // 0x14107607b: mov qword ptr [rdx + rdi], rsi
    *(uint64_t*)0x7fff001feca0 = v4843;

    // 0x141076105: mov edi, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x141076108: and edi, 0x823edeb
    *(bytes<0>*)<sym> = t555;

    // 0x14107610e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t556;

    // 0x141076111: mov edx, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x141076114: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t558;
    *(uint8_t*)0x7fff001fedde = t559;
    *(uint8_t*)0x7fff001feddd = t560;
    *(uint8_t*)0x7fff001feddc = t561;
    *(uint8_t*)0x7fff001feddb = t562;
    *(uint8_t*)0x7fff001fedda = t563;
    *(uint8_t*)0x7fff001fedd9 = t564;
    *(uint64_t*)0x7fff001fedd8 = v4997;

    // 0x141076118: adc edx, 0
    *(bytes<0>*)<sym> = t565;

    // 0x14107611e: cmp rsi, rcx
    *(bytes<0>*)<sym> = t566;

    // 0x141076121: sbb edx, edi
    *(bytes<0>*)<sym> = t567;

    // 0x141076123: add edx, 0x1411f6f5
    *(bytes<0>*)<sym> = t568;

    // 0x141076134: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001feca7 = t569;
    *(uint8_t*)0x7fff001feca6 = t570;
    *(uint8_t*)0x7fff001feca5 = t571;
    *(uint8_t*)0x7fff001feca4 = t572;
    *(uint8_t*)0x7fff001feca3 = t573;
    *(uint8_t*)0x7fff001feca2 = t574;
    *(uint8_t*)0x7fff001feca1 = t575;
    *(uint64_t*)0x7fff001feca0 = v5095;

    // 0x141076172: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4816;

    // 0x141076179: mov edx, r12d
    *(bytes<0>*)<sym> = t576;

    // 0x14107617c: and edx, 0x4d9419ae
    *(bytes<0>*)<sym> = t577;

    // 0x141076182: add edx, edx
    *(bytes<0>*)<sym> = t578;

    // 0x1410761a8: mov edx, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x1410761ab: and edx, 0x1f5d42b0
    *(bytes<0>*)<sym> = t579;

    // 0x1410761b6: cmp rcx, rdi
    *(bytes<0>*)<sym> = t580;

    // 0x1410761bc: or ebx, edx
    *(bytes<0>*)<sym> = t581;

    // 0x1410761be: cmp rdi, rsi
    *(bytes<0>*)<sym> = t582;

    // 0x1410761c1: mov edx, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x1410761c4: adc edx, 0
    *(bytes<0>*)<sym> = t583;

    // 0x1410761c7: sub edx, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x1410761c9: add edx, 0x1faea158
    *(bytes<0>*)<sym> = t585;

    // 0x1410761da: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001feca7 = t586;
    *(uint8_t*)0x7fff001feca6 = t587;
    *(uint8_t*)0x7fff001feca5 = t588;
    *(uint8_t*)0x7fff001feca4 = t589;
    *(uint8_t*)0x7fff001feca3 = t590;
    *(uint8_t*)0x7fff001feca2 = t591;
    *(uint8_t*)0x7fff001feca1 = t592;
    *(uint64_t*)0x7fff001feca0 = v5326;

    // 0x14107625a: and esi, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x14107625d: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t594;
    *(uint8_t*)0x7fff001feda6 = t595;
    *(uint8_t*)0x7fff001feda5 = t596;
    *(uint8_t*)0x7fff001feda4 = t597;
    *(uint8_t*)0x7fff001feda3 = t598;
    *(uint8_t*)0x7fff001feda2 = t599;
    *(uint8_t*)0x7fff001feda1 = t600;
    *(uint64_t*)0x7fff001feda0 = v5006;

    // 0x141076264: cmp rdx, rax
    *(bytes<0>*)<sym> = t601;

    // 0x14107626b: adc r14d, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x141076271: cmp rdx, rcx
    *(bytes<0>*)<sym> = t603;

    // 0x141076274: sbb r14d, esi
    *(bytes<0>*)<sym> = t604;

    // 0x141076322: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v5713;

    // 0x14107633a: mov eax, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x14107633d: and eax, 0x192d105
    *(bytes<0>*)<sym> = t605;

    // 0x141076342: cmp rsi, rcx
    *(bytes<0>*)<sym> = t606;

    // 0x141076345: mov r10d, r8d
    *(bytes<0>*)<sym> = t607;

    // 0x141076348: adc r10d, 0
    *(bytes<0>*)<sym> = t608;

    // 0x14107634f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t609;

    // 0x141076352: sbb r10d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x141076355: add r10d, 0x10c96882
    *(bytes<0>*)<sym> = t611;

    // 0x1410763d8: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5943;

    // 0x141076452: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107645d: mov qword ptr [r15 + rax], r14
    *(uint8_t*)0x7fff001feca7 = t612;
    *(uint8_t*)0x7fff001feca6 = t613;
    *(uint8_t*)0x7fff001feca5 = t614;
    *(uint8_t*)0x7fff001feca4 = t615;
    *(uint8_t*)0x7fff001feca3 = t616;
    *(uint8_t*)0x7fff001feca2 = t617;
    *(uint8_t*)0x7fff001feca1 = t618;
    *(uint64_t*)0x7fff001feca0 = v5549;

    // 0x141076461: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141076482: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6194;

    // 0x14107649a: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0xb7d06904;

    // 0x141076511: mov qword ptr [rbp - 0x138], rbx
    *(uint64_t*)0x7fff001fecf8 = v6376;

    // 0x14107653e: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141076566: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfb4d;

    // 0x141076577: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001feca7 = t619;
    *(uint8_t*)0x7fff001feca6 = t620;
    *(uint8_t*)0x7fff001feca5 = t621;
    *(uint8_t*)0x7fff001feca4 = t622;
    *(uint8_t*)0x7fff001feca3 = t623;
    *(uint8_t*)0x7fff001feca2 = t624;
    *(uint8_t*)0x7fff001feca1 = t625;
    *(uint64_t*)0x7fff001feca0 = v6535;

    // 0x141076580: mov qword ptr [r12 + rcx], r10
    *(uint8_t*)0x7fff001feca7 = t626;
    *(uint8_t*)0x7fff001feca6 = t627;
    *(uint8_t*)0x7fff001feca5 = t628;
    *(uint8_t*)0x7fff001feca4 = t629;
    *(uint8_t*)0x7fff001feca3 = t630;
    *(uint8_t*)0x7fff001feca2 = t631;
    *(uint8_t*)0x7fff001feca1 = t632;
    *(uint64_t*)0x7fff001feca0 = v5812;

    // 0x14107659a: mov qword ptr [rbp - 0x128], r14
    *(uint64_t*)0x7fff001fed08 = v6604;

    // 0x141076632: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v6784;

    // 0x1410766d3: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v6967;

    // 0x141076746: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v7107;

    // 0x141076766: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x185f820d068e246a;

    // 0x1410767a7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x82e2940db8f849c7;

    // 0x1410767ec: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1b2b6e42ea215bd7;

    // 0x14107683a: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7377;

    // 0x14107684c: mov qword ptr [rbp - 0x150], r11
    *(uint64_t*)0x7fff001fece0 = v7406;

    // 0x1410768a1: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v7501;

    // 0x1410768b0: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v7519;

    // 0x1410768fe: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v7607;

    // 0x14107690a: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v7625;

    // 0x141076927: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7667;

    // 0x1410769ac: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v7820;

    // 0x1410769c6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfa70ef6d6917e224;

    // 0x141076a31: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc85747486eff331;

    // 0x141076a74: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5c94ff13a5e1ab81;

    // 0x141076aa6: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8098;

    // 0x141076ab4: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v8129;

    // 0x141076b04: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v8232;

    // 0x141076b64: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v8358;

    // 0x141076b6e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8382;

    // 0x141076b91: or qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v8411;

    // 0x141076c8e: and r9d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t633;

    // 0x141076c95: cmp r11, r10
    *(bytes<0>*)<sym> = t634;

    // 0x141076c98: adc ebx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t635;

    // 0x141076c9e: cmp r11, rcx
    *(bytes<0>*)<sym> = t636;

    // 0x141076ca1: sbb ebx, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x141076cf7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t638;
    *(uint8_t*)0x7fff001fed7e = t639;
    *(uint8_t*)0x7fff001fed7d = t640;
    *(uint8_t*)0x7fff001fed7c = t641;
    *(uint8_t*)0x7fff001fed7b = t642;
    *(uint8_t*)0x7fff001fed7a = t643;
    *(uint8_t*)0x7fff001fed79 = t644;
    *(uint64_t*)0x7fff001fed78 = v8831;

    // 0x141076d30: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8893;

    // 0x141076e03: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t645;
    *(uint8_t*)0x7fff001fed96 = t646;
    *(uint8_t*)0x7fff001fed95 = t647;
    *(uint8_t*)0x7fff001fed94 = t648;
    *(uint8_t*)0x7fff001fed93 = t649;
    *(uint8_t*)0x7fff001fed92 = t650;
    *(uint8_t*)0x7fff001fed91 = t651;
    *(uint64_t*)0x7fff001fed90 = v9130;

    // 0x141076e82: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t652;
    *(uint8_t*)0x7fff001fed8e = t653;
    *(uint8_t*)0x7fff001fed8d = t654;
    *(uint8_t*)0x7fff001fed8c = t655;
    *(uint8_t*)0x7fff001fed8b = t656;
    *(uint8_t*)0x7fff001fed8a = t657;
    *(uint8_t*)0x7fff001fed89 = t658;
    *(uint64_t*)0x7fff001fed88 = v9275;

    // 0x141076eb4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t659;
    *(uint8_t*)0x7fff001fedee = t660;
    *(uint8_t*)0x7fff001feded = t661;
    *(uint8_t*)0x7fff001fedec = t662;
    *(uint8_t*)0x7fff001fedeb = t663;
    *(uint8_t*)0x7fff001fedea = t664;
    *(uint8_t*)0x7fff001fede9 = t665;
    *(uint64_t*)0x7fff001fede8 = v9333;

    // 0x141076ecc: and r9d, 0x1d9b9b59
    *(bytes<0>*)<sym> = t666;

    // 0x141076ed3: cmp r11, r10
    *(bytes<0>*)<sym> = t667;

    // 0x141076eda: adc r10d, 0
    *(bytes<0>*)<sym> = t668;

    // 0x141076ee1: cmp r11, rbx
    *(bytes<0>*)<sym> = t669;

    // 0x141076ee4: sbb r10d, r9d
    *(bytes<0>*)<sym> = t670;

    // 0x141076ee7: add r10d, 0x1ecdcdac
    *(bytes<0>*)<sym> = t671;

    // 0x141076f2c: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t672;
    *(uint8_t*)0x7fff001fedf6 = t673;
    *(uint8_t*)0x7fff001fedf5 = t674;
    *(uint8_t*)0x7fff001fedf4 = t675;
    *(uint8_t*)0x7fff001fedf3 = t676;
    *(uint8_t*)0x7fff001fedf2 = t677;
    *(uint8_t*)0x7fff001fedf1 = t678;
    *(uint64_t*)0x7fff001fedf0 = v9479;

    // 0x141076fae: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t679;
    *(uint8_t*)0x7fff001fedde = t680;
    *(uint8_t*)0x7fff001feddd = t681;
    *(uint8_t*)0x7fff001feddc = t682;
    *(uint8_t*)0x7fff001feddb = t683;
    *(uint8_t*)0x7fff001fedda = t684;
    *(uint8_t*)0x7fff001fedd9 = t685;
    *(uint64_t*)0x7fff001fedd8 = v9623;

    // 0x141076fea: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t686;
    *(uint8_t*)0x7fff001fedd6 = t687;
    *(uint8_t*)0x7fff001fedd5 = t688;
    *(uint8_t*)0x7fff001fedd4 = t689;
    *(uint8_t*)0x7fff001fedd3 = t690;
    *(uint8_t*)0x7fff001fedd2 = t691;
    *(uint8_t*)0x7fff001fedd1 = t692;
    *(uint64_t*)0x7fff001fedd0 = v9716;

    // 0x141077019: sub edi, ebx
    *(bytes<0>*)<sym> = t693;

    // 0x141077035: sub edi, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x141077051: mov dword ptr [rbp - 0x34], r9d
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x14107706f: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v9869;

    // 0x141077098: add r15d, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x14107709e: sub edx, r15d
    *(bytes<0>*)<sym> = t696;

    // 0x1410770a1: sub edx, eax
    *(bytes<0>*)<sym> = t697;

    // 0x1410770a7: add ecx, edx
    *(bytes<0>*)<sym> = t698;

    // 0x1410770a9: sub edi, ecx
    *(bytes<0>*)<sym> = t699;

    // 0x1410770ae: sub ecx, r15d
    *(bytes<0>*)<sym> = t700;

    // 0x1410770b1: sub ecx, eax
    *(bytes<0>*)<sym> = t701;

    // 0x1410770b3: add r15d, eax
    *(bytes<0>*)<sym> = t702;

    // 0x1410770b6: sub ecx, edx
    *(bytes<0>*)<sym> = t703;

    // 0x1410770b8: add r15d, edx
    *(bytes<0>*)<sym> = t704;

    // 0x1410770bf: sub edi, ecx
    *(bytes<0>*)<sym> = t705;

    // 0x1410770c1: add r15d, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x1410770c8: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v10041;

    // 0x1410770f9: add r15d, edi
    *(bytes<0>*)<sym> = t707;

    // 0x1410770fc: mov dword ptr [rbp - 0xb0], r15d
    *(uint8_t*)0x7fff001fed83 = t708;
    *(uint8_t*)0x7fff001fed82 = t709;
    *(uint8_t*)0x7fff001fed81 = t710;
    *(uint32_t*)0x7fff001fed80 = v10105;

    // 0x141077189: cmp eax, edx
    *(bytes<0>*)<sym> = 0xffcdaf87;

    // 0x1410771ae: mov dword ptr [rax + rdi], r8d
    *(uint32_t*)0x7fff001feca0 = 0x80e09249;

    // 0x14107729d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10627;

    // 0x1410772da: cmp dword ptr [rbp - 0x98], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410772e7: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141077317: cmp r9, r8
    *(bytes<0>*)<sym> = 0x325079;

    // 0x141077325: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v10864;

    // 0x141077330: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t711;
    *(uint8_t*)0x7fff001fee8e = t712;
    *(uint8_t*)0x7fff001fee8d = t713;
    *(uint8_t*)0x7fff001fee8c = t714;
    *(uint8_t*)0x7fff001fee8b = t715;
    *(uint8_t*)0x7fff001fee8a = t716;
    *(uint8_t*)0x7fff001fee89 = t717;
    *(uint64_t*)0x7fff001fee88 = v10877;

    // 0x141077339: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t718;
    *(uint8_t*)0x7fff001fee96 = t719;
    *(uint8_t*)0x7fff001fee95 = t720;
    *(uint8_t*)0x7fff001fee94 = t721;
    *(uint8_t*)0x7fff001fee93 = t722;
    *(uint8_t*)0x7fff001fee92 = t723;
    *(uint8_t*)0x7fff001fee91 = t724;
    *(uint64_t*)0x7fff001fee90 = v10890;

    // 0x141077345: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t725;
    *(uint8_t*)0x7fff001feece = t726;
    *(uint8_t*)0x7fff001feecd = t727;
    *(uint8_t*)0x7fff001feecc = t728;
    *(uint8_t*)0x7fff001feecb = t729;
    *(uint8_t*)0x7fff001feeca = t730;
    *(uint8_t*)0x7fff001feec9 = t731;
    *(uint64_t*)0x7fff001feec8 = v10903;

    // 0x141077354: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t732;
    *(uint8_t*)0x7fff001fef3e = t733;
    *(uint8_t*)0x7fff001fef3d = t734;
    *(uint8_t*)0x7fff001fef3c = t735;
    *(uint8_t*)0x7fff001fef3b = t736;
    *(uint8_t*)0x7fff001fef3a = t737;
    *(uint8_t*)0x7fff001fef39 = t738;
    *(uint64_t*)0x7fff001fef38 = v10916;

    // 0x141077360: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t739;
    *(uint8_t*)0x7fff001fef46 = t740;
    *(uint8_t*)0x7fff001fef45 = t741;
    *(uint8_t*)0x7fff001fef44 = t742;
    *(uint8_t*)0x7fff001fef43 = t743;
    *(uint8_t*)0x7fff001fef42 = t744;
    *(uint8_t*)0x7fff001fef41 = t745;
    *(uint64_t*)0x7fff001fef40 = v10929;

    // 0x14107736c: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t746;
    *(uint8_t*)0x7fff001fef96 = t747;
    *(uint8_t*)0x7fff001fef95 = t748;
    *(uint8_t*)0x7fff001fef94 = t749;
    *(uint8_t*)0x7fff001fef93 = t750;
    *(uint8_t*)0x7fff001fef92 = t751;
    *(uint8_t*)0x7fff001fef91 = t752;
    *(uint64_t*)0x7fff001fef90 = v10942;

    // 0x141077378: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t753;
    *(uint8_t*)0x7fff001fef9e = t754;
    *(uint8_t*)0x7fff001fef9d = t755;
    *(uint8_t*)0x7fff001fef9c = t756;
    *(uint8_t*)0x7fff001fef9b = t757;
    *(uint8_t*)0x7fff001fef9a = t758;
    *(uint8_t*)0x7fff001fef99 = t759;
    *(uint64_t*)0x7fff001fef98 = v10955;

    // 0x141077386: mov dword ptr [r12 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t708;
    *(uint8_t*)0x7fff001fefda = t709;
    *(uint8_t*)0x7fff001fefd9 = t710;
    *(uint32_t*)0x7fff001fefd8 = v10105;

    // 0x141077438: mov qword ptr [r12 + 0x1a4], rax
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x46;
    *(uint8_t*)0x7fff001fefe5 = 0xdb;
    *(uint64_t*)0x7fff001fefe4 = v11155;

    // 0x1403ae5d0: xchg dword ptr [rbx], eax
    *(uint8_t*)0x140328e3f = t708;
    *(uint8_t*)0x140328e3e = t709;
    *(uint8_t*)0x140328e3d = t710;
    *(uint8_t*)0x140328e3c = t760;
    *(uint32_t*)0x140328e3c = v10105;

    // 0x1424e7424: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v11409;

    // 0x1424e7435: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v11430;

    // 0x140cf1acd: push rbp
    *(uint64_t*)0x7fff001fee30 = v11382;

    // 0x140cf1ae0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v11491;

    // 0x140cf1b0e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5eab2efc3b0b2459;

    // 0x140cf1b15: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v11534;

    // 0x140cf1b25: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5eab2efc3b0b245a;

    // 0x140cf1b2c: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v11564;

    // 0x140cf1b3d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11579;

    // 0x140cf1be2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf20d665bb28f607a;

    // 0x140cf1be9: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v11790;

    // 0x140cf1bf3: mov dword ptr [rbp - 0x158], ebx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x140cf1c06: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11504;

    // 0x140cf1c2f: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v11745;

    // 0x140cf1c45: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1e5b69b6c47603ca;

    // 0x140cf1c4c: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v11916;

    // 0x140cf1c5a: mov dword ptr [rbp - 0x15c], edi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x140cf1c9e: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x5be03ce547664c57;

    // 0x140cf1ca5: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v12022;

    // 0x140cf1cb1: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t761;
    *(uint8_t*)0x7fff001fed16 = t762;
    *(uint8_t*)0x7fff001fed15 = t763;
    *(uint8_t*)0x7fff001fed14 = t764;
    *(uint8_t*)0x7fff001fed13 = t765;
    *(uint8_t*)0x7fff001fed12 = t766;
    *(uint8_t*)0x7fff001fed11 = t767;
    *(uint64_t*)0x7fff001fed10 = v12035;

    // 0x140cf1cbd: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t768;
    *(uint8_t*)0x7fff001fecb6 = t769;
    *(uint8_t*)0x7fff001fecb5 = t770;
    *(uint8_t*)0x7fff001fecb4 = t771;
    *(uint8_t*)0x7fff001fecb3 = t772;
    *(uint8_t*)0x7fff001fecb2 = t773;
    *(uint8_t*)0x7fff001fecb1 = t774;
    *(uint64_t*)0x7fff001fecb0 = v12048;

    // 0x140cf1ccc: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x3d;
    *(uint64_t*)0x7fff001feca0 = v12061;

    // 0x140cf1cdb: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v12074;

    // 0x140cf1cea: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = t775;
    *(uint8_t*)0x7fff001fec1e = t776;
    *(uint8_t*)0x7fff001fec1d = t777;
    *(uint8_t*)0x7fff001fec1c = t778;
    *(uint8_t*)0x7fff001fec1b = t779;
    *(uint8_t*)0x7fff001fec1a = t780;
    *(uint8_t*)0x7fff001fec19 = t781;
    *(uint64_t*)0x7fff001fec18 = v12087;

    // 0x140cf1cf9: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = t782;
    *(uint8_t*)0x7fff001fec16 = t783;
    *(uint8_t*)0x7fff001fec15 = t784;
    *(uint8_t*)0x7fff001fec14 = t785;
    *(uint8_t*)0x7fff001fec13 = t786;
    *(uint8_t*)0x7fff001fec12 = t787;
    *(uint8_t*)0x7fff001fec11 = t788;
    *(uint64_t*)0x7fff001fec10 = v12100;

    // 0x140cf1d0e: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v12115;

    // 0x140cf1d19: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v12128;

    // 0x140cf1d25: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x140cf1d4e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdf292be7c19697a0;

    // 0x140cf1d55: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12188;

    // 0x140cf1d83: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v12248;

    // 0x140cf1dcf: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v12328;

    // 0x140cf1e5e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v12475;

    // 0x140cf1ea1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v12551;

    // 0x140cf1ee7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12629;

    // 0x140cf1f1c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v12673;

    // 0x140cf1f56: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff077 = 0x82;
    *(uint8_t*)0x7fff001ff076 = 0x67;
    *(uint8_t*)0x7fff001ff075 = 0x4e;
    *(uint8_t*)0x7fff001ff074 = 0x5a;
    *(uint8_t*)0x7fff001ff073 = 0xdd;
    *(uint8_t*)0x7fff001ff072 = 0x99;
    *(uint8_t*)0x7fff001ff071 = 0x9d;
    *(uint64_t*)0x7fff001ff070 = v12705;

    // 0x140cf1f78: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v12713;

    // 0x140cf1f7f: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v12368;

    // 0x140cf1f96: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v12463;

    // 0x140cf1fea: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v12956;

    // 0x140cf2013: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v12943;

    // 0x140cf202f: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v10862;

    // 0x140cf2054: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf205b: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2083: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2094: mov dword ptr [rcx + r8], esi
    *(uint8_t*)0x7fff001ff07b = 0xc;
    *(uint8_t*)0x7fff001ff07a = 0x8b;
    *(uint8_t*)0x7fff001ff079 = 0xc6;
    *(uint8_t*)0x7fff001ff078 = 0xf7;
    *(uint32_t*)0x7fff001ff078 = 0xc8bc6f7;

    // 0x140cf2098: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xc3ec3;

    // 0x140cf20ba: mov dword ptr [rcx + rdi], eax
    *(uint8_t*)0x7fff001ff07f = 0x4f;
    *(uint8_t*)0x7fff001ff07e = 0x8c;
    *(uint8_t*)0x7fff001ff07d = 0x3e;
    *(uint8_t*)0x7fff001ff07c = 0xc3;
    *(uint32_t*)0x7fff001ff07c = 0x4f8c3ec3;

    // 0x140cf2103: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0xb6;
    *(uint8_t*)0x7fff001fecc6 = 0x6c;
    *(uint8_t*)0x7fff001fecc5 = 0xd7;
    *(uint8_t*)0x7fff001fecc4 = 0x4a;
    *(uint8_t*)0x7fff001fecc3 = 0xd4;
    *(uint8_t*)0x7fff001fecc2 = 0xe2;
    *(uint8_t*)0x7fff001fecc1 = 0x7c;
    *(uint64_t*)0x7fff001fecc0 = v12263;

    // 0x140cf2130: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v13372;

    // 0x140cf2174: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf217b: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x4ab44;

    // 0x140cf2198: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffee9f8;

    // 0x140cf219e: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x2df17;

    // 0x140cf21bf: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff083 = 0x91;
    *(uint8_t*)0x7fff001ff082 = 0x96;
    *(uint8_t*)0x7fff001ff081 = 0x74;
    *(uint8_t*)0x7fff001ff080 = 0x53;
    *(uint32_t*)0x7fff001ff080 = 0x91967453;

    // 0x140cf225e: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2265: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2287: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2292: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf22b3: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff087 = 0x94;
    *(uint8_t*)0x7fff001ff086 = 0x5d;
    *(uint8_t*)0x7fff001ff085 = 0x2f;
    *(uint8_t*)0x7fff001ff084 = 0xa7;
    *(uint32_t*)0x7fff001ff084 = 0x945d2fa7;

    // 0x140cf22fa: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v14055;

    // 0x140cf2330: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v14141;

    // 0x140cf234c: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2353: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x2b067;

    // 0x140cf23e6: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14369;

    // 0x140cf23fc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf11e5cb21ebdfe7;

    // 0x140cf2431: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x10;
    *(uint8_t*)0x7fff001fedce = 0x5b;
    *(uint8_t*)0x7fff001fedcd = 0xc5;
    *(uint8_t*)0x7fff001fedcc = 0x7;
    *(uint64_t*)0x7fff001fedc8 = v14365;

    // 0x140cf2441: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc5faee4c566a8812;

    // 0x140cf248b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc7c26e43f405d0f1;

    // 0x140cf2495: mov dword ptr [rbp - 0x14c], esi
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x140cf24c7: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v14635;

    // 0x140cf2572: mov qword ptr [rbp - 0x200], rdx
    *(uint64_t*)0x7fff001fec30 = v14832;

    // 0x140cf261a: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v15010;

    // 0x140cf26d0: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v15225;

    // 0x140cf26da: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t789;
    *(uint8_t*)0x7fff001fec26 = t790;
    *(uint8_t*)0x7fff001fec25 = t791;
    *(uint8_t*)0x7fff001fec24 = t792;
    *(uint8_t*)0x7fff001fec23 = t793;
    *(uint8_t*)0x7fff001fec22 = t794;
    *(uint8_t*)0x7fff001fec21 = t795;
    *(uint64_t*)0x7fff001fec20 = v15240;

    // 0x140cf272f: cmp r11, rcx
    *(bytes<0>*)<sym> = t796;

    // 0x140cf273a: and ecx, ebx
    *(bytes<0>*)<sym> = t797;

    // 0x140cf273f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t798;
    *(uint8_t*)0x7fff001fecae = t799;
    *(uint8_t*)0x7fff001fecad = t800;
    *(uint8_t*)0x7fff001fecac = t801;
    *(uint8_t*)0x7fff001fecab = t802;
    *(uint8_t*)0x7fff001fecaa = t803;
    *(uint8_t*)0x7fff001feca9 = t804;
    *(uint64_t*)0x7fff001feca8 = v15357;

    // 0x140cf27bd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15506;

    // 0x140cf27d4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x34437aab90b7fa99;

    // 0x140cf2818: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7722f6207e9d53c5;

    // 0x140cf2858: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x893ceb3e00502ade;

    // 0x140cf286b: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v15712;

    // 0x140cf28eb: mov qword ptr [rbp - 0x208], r11
    *(uint64_t*)0x7fff001fec28 = v15867;

    // 0x140cf2971: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16023;

    // 0x140cf2992: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v16066;

    // 0x140cf29aa: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x518fbdb6188641e4;

    // 0x140cf29f9: mov dword ptr [rcx + rdx], edi
    *(uint8_t*)0x7fff001ff08b = 0xa8;
    *(uint8_t*)0x7fff001ff08a = 0xa2;
    *(uint8_t*)0x7fff001ff089 = 0xb0;
    *(uint8_t*)0x7fff001ff088 = 0x67;
    *(uint32_t*)0x7fff001ff088 = 0xa8a2b067;

    // 0x140cf2a12: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x58fcd95ac20131ef;

    // 0x140cf2a55: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa42dc406f5e01ffc;

    // 0x140cf2aa6: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0x7f;
    *(uint8_t*)0x7fff001fec46 = 0xcc;
    *(uint8_t*)0x7fff001fec45 = 0x13;
    *(uint8_t*)0x7fff001fec44 = 0x24;
    *(uint8_t*)0x7fff001fec43 = 0x4c;
    *(uint8_t*)0x7fff001fec42 = 0xde;
    *(uint8_t*)0x7fff001fec41 = 0x3c;
    *(uint64_t*)0x7fff001fec40 = v16353;

    // 0x140cf2afa: mov qword ptr [rbp - 0x1e8], r14
    *(uint64_t*)0x7fff001fec48 = v16458;

    // 0x140cf2b0a: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v16302;

    // 0x140cf2b53: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v16571;

    // 0x140cf2b5d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t805;
    *(uint8_t*)0x7fff001fed4e = t806;
    *(uint8_t*)0x7fff001fed4d = t807;
    *(uint8_t*)0x7fff001fed4c = t808;
    *(uint8_t*)0x7fff001fed4b = t809;
    *(uint8_t*)0x7fff001fed4a = t810;
    *(uint8_t*)0x7fff001fed49 = t811;
    *(uint64_t*)0x7fff001fed48 = v16595;

    // 0x140cf2bb3: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v16709;

    // 0x140cf2bbd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t812;
    *(uint8_t*)0x7fff001fed16 = t813;
    *(uint8_t*)0x7fff001fed15 = t814;
    *(uint8_t*)0x7fff001fed14 = t815;
    *(uint8_t*)0x7fff001fed13 = t816;
    *(uint8_t*)0x7fff001fed12 = t817;
    *(uint8_t*)0x7fff001fed11 = t818;
    *(uint64_t*)0x7fff001fed10 = v16731;

    // 0x140cf2be0: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v16775;

    // 0x140cf2c0d: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v16818;

    // 0x140cf2c23: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v16839;

    // 0x140cf2c6f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v16951;

    // 0x140cf2c96: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v17026;

    // 0x140cf2cab: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v17077;

    // 0x140cf2d14: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v17247;

    // 0x140cf2d22: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v17279;

    // 0x140cf2d26: and dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140cf2d33: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17311;

    // 0x140cf2d45: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v17357;

    // 0x140cf2d54: mov dword ptr [rbp - 0x148], r8d
    *(uint32_t*)0x7fff001fece8 = 0x535b22b3;

    // 0x140cf2d5d: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0xb;
    *(uint8_t*)0x7fff001fec8a = 0x12;
    *(uint8_t*)0x7fff001fec89 = 0xdc;
    *(uint64_t*)0x7fff001fec88 = v17403;

    // 0x140cf2d6c: mov qword ptr [rbp - 0x1c0], r12
    *(uint64_t*)0x7fff001fec70 = v17423;

    // 0x140cf2d7a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v17443;

    // 0x140cf2d82: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v17461;

    // 0x140cf2d8f: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v17481;

    // 0x140cf2dbd: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v17545;

    // 0x140cf2dd5: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2ddf: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2de5: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140cf2df6: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v17565;

    // 0x140cf2e11: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e1d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e31: mov dword ptr [rbp - 0x144], r9d
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x140cf2e45: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v17763;

    // 0x140cf2e60: mov dword ptr [rbp - 0x140], edx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140cf2e6d: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e81: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e87: mov dword ptr [rbp - 0x1c], edx
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140cf2e8c: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e92: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v17871;

    // 0x140cf2eb2: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v17791;

    // 0x140cf2ebd: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140cf2ec4: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v17948;

    // 0x140cf2edb: mov dword ptr [rbp - 0x134], edx
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x140cf2ee5: mov dword ptr [rbp - 0x13c], edx
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x140cf2ef5: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2f00: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2f06: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v18053;

    // 0x140cf2f2b: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v17969;

    // 0x140cf2f3a: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140cf2f50: mov dword ptr [rbp - 0x130], esi
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140cf2f58: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140cf2f67: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0xd0cb54bc;

    // 0x140cf2f6d: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140cf2f72: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2f78: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140cf2fbf: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v18157;

    // 0x140cf2fe8: mov dword ptr [rbp - 0x12c], ecx
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x140cf3045: mov dword ptr [rbp - 0x5c], r8d
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x140cf304f: cmp r8d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3059: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140cf3094: mov dword ptr [rbp - 0x58], edi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140cf30a7: mov dword ptr [rbp - 0xf8], esi
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x140cf30af: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x140cf30c0: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x140cf30cc: cmp ebx, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = 0x2426776f;

    // 0x140cf30e6: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xb7b7b978;

    // 0x140cf30f5: mov dword ptr [rbp - 0x24], ecx
    *(uint32_t*)0x7fff001fee0c = 0x2;

    // 0x140cf3100: mov dword ptr [rbp - 0xb0], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140cf3151: cmp dword ptr [rbp - 0x88], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3171: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140cf317e: cmp dword ptr [rbp - 0x140], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf318e: add dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140cf319e: cmp dword ptr [rbp - 0x1b8], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf31be: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140cf31c8: cmp dword ptr [rbp - 0xd0], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf31df: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf31ef: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140cf31f2: cmp dword ptr [rbp - 0x13c], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf31fc: cmp dword ptr [rbp - 0x20], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf322a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf323a: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3240: cmp dword ptr [rbp - 0x40], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3252: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v19239;

    // 0x140cf3261: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf327f: mov dword ptr [rbp - 8], r12d
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140cf3283: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf32a1: mov qword ptr [r13 + r12], r15
    *(uint8_t*)0x7fff001ff093 = 0x52;
    *(uint8_t*)0x7fff001ff092 = 0x2f;
    *(uint8_t*)0x7fff001ff091 = 0xf;
    *(uint8_t*)0x7fff001ff090 = 0xc6;
    *(uint8_t*)0x7fff001ff08f = 0x12;
    *(uint8_t*)0x7fff001ff08e = 0x5a;
    *(uint8_t*)0x7fff001ff08d = 0xbe;
    *(uint64_t*)0x7fff001ff08c = v19320;

    // 0x140cf32a6: cmp dword ptr [rbp - 0x90], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf32c2: add dword ptr [rbp - 0xd8], r14d
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x140cf32d9: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140cf32e2: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf32e9: cmp dword ptr [rbp - 0x58], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3302: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3309: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3326: cmp dword ptr [rbp - 0xb0], edi
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x140cf335c: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x140cf336d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t819;
    *(uint8_t*)0x7fff001fee46 = t820;
    *(uint8_t*)0x7fff001fee45 = t821;
    *(uint8_t*)0x7fff001fee44 = t822;
    *(uint8_t*)0x7fff001fee43 = t823;
    *(uint8_t*)0x7fff001fee42 = t824;
    *(uint8_t*)0x7fff001fee41 = t825;
    *(uint64_t*)0x7fff001fee40 = v19602;

    // 0x140cf3378: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t826;
    *(uint8_t*)0x7fff001fee4e = t827;
    *(uint8_t*)0x7fff001fee4d = t828;
    *(uint8_t*)0x7fff001fee4c = t829;
    *(uint8_t*)0x7fff001fee4b = t830;
    *(uint8_t*)0x7fff001fee4a = t831;
    *(uint8_t*)0x7fff001fee49 = t832;
    *(uint64_t*)0x7fff001fee48 = v19615;

    // 0x140cf3387: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v19636;

    // 0x140cf340a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xa;
    *(uint8_t*)0x7fff001fef36 = 0x39;
    *(uint8_t*)0x7fff001fef35 = 0x15;
    *(uint8_t*)0x7fff001fef34 = 0x61;
    *(uint8_t*)0x7fff001fef33 = 0xbd;
    *(uint8_t*)0x7fff001fef32 = 0xbb;
    *(uint8_t*)0x7fff001fef31 = 0x29;
    *(uint64_t*)0x7fff001fef30 = v19804;

    // 0x140cf345c: mov qword ptr [rsi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t833;
    *(uint8_t*)0x7fff001fef96 = t834;
    *(uint8_t*)0x7fff001fef95 = t835;
    *(uint8_t*)0x7fff001fef94 = t836;
    *(uint8_t*)0x7fff001fef93 = t837;
    *(uint8_t*)0x7fff001fef92 = t838;
    *(uint8_t*)0x7fff001fef91 = t839;
    *(uint64_t*)0x7fff001fef90 = v19908;

    // 0x140cf34f6: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t840;
    *(uint8_t*)0x7fff001fefb6 = t841;
    *(uint8_t*)0x7fff001fefb5 = t842;
    *(uint8_t*)0x7fff001fefb4 = t843;
    *(uint8_t*)0x7fff001fefb3 = t844;
    *(uint8_t*)0x7fff001fefb2 = t845;
    *(uint8_t*)0x7fff001fefb1 = t846;
    *(uint64_t*)0x7fff001fefb0 = v20068;

    // 0x140cf3588: sub r9d, edi
    *(bytes<0>*)<sym> = t847;

    // 0x140cf358f: add r9d, edi
    *(bytes<0>*)<sym> = t848;

    // 0x140cf3595: sub r10d, r9d
    *(bytes<0>*)<sym> = t849;

    // 0x140cf359c: sub r12d, r9d
    *(bytes<0>*)<sym> = t850;

    // 0x140cf35a1: sub ebx, r9d
    *(bytes<0>*)<sym> = t851;

    // 0x140cf35cf: mov dword ptr [r9 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t852;
    *(uint8_t*)0x7fff001fefda = t853;
    *(uint8_t*)0x7fff001fefd9 = t854;
    *(uint32_t*)0x7fff001fefd8 = v20218;

    // 0x140cf35de: sub r8d, edi
    *(bytes<0>*)<sym> = t855;

    // 0x140cf35e5: add r8d, edi
    *(bytes<0>*)<sym> = t856;

    // 0x140cf35ec: sub esi, r8d
    *(bytes<0>*)<sym> = t857;

    // 0x140cf3609: sub ebx, r8d
    *(bytes<0>*)<sym> = t858;

    // 0x140cf3610: sub edx, r8d
    *(bytes<0>*)<sym> = t859;

    // 0x140cf3630: mov dword ptr [r9 + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t860;
    *(uint8_t*)0x7fff001fefde = t861;
    *(uint8_t*)0x7fff001fefdd = t862;
    *(uint32_t*)0x7fff001fefdc = v20358;

    // 0x140cf363b: mov dword ptr [r9 + 0x1a0], edi
    *(uint8_t*)0x7fff001fefe3 = 0x7e;
    *(uint8_t*)0x7fff001fefe2 = 0x6;
    *(uint8_t*)0x7fff001fefe1 = 0x22;
    *(uint8_t*)0x7fff001fefe0 = 0x8e;
    *(uint32_t*)0x7fff001fefe0 = 0x7e06228e;

    // 0x140586a6d: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x46;
    *(uint8_t*)0x7fff001fee31 = 0xdb;
    *(uint64_t*)0x7fff001fee30 = v20719;

    // 0x140586a7b: mov qword ptr [rbp - 0x270], r12
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x7f;
    *(uint8_t*)0x7fff001febc4 = 0xff;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x1f;
    *(uint8_t*)0x7fff001febc1 = 0xee;
    *(uint64_t*)0x7fff001febc0 = v20490;

    // 0x140586a8f: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t863;
    *(uint8_t*)0x7fff001fedd6 = t864;
    *(uint8_t*)0x7fff001fedd5 = t865;
    *(uint8_t*)0x7fff001fedd4 = t866;
    *(uint8_t*)0x7fff001fedd3 = t867;
    *(uint8_t*)0x7fff001fedd2 = t868;
    *(uint8_t*)0x7fff001fedd1 = t869;
    *(uint64_t*)0x7fff001fedd0 = v20761;

    // 0x140586ab1: mov eax, edx
    *(bytes<0>*)<sym> = t870;

    // 0x140586ab3: and eax, 0xfffff
    *(bytes<0>*)<sym> = t871;

    // 0x140586ab8: shl eax, 3
    *(bytes<0>*)<sym> = t872;

    // 0x140586abb: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t873;
    *(uint8_t*)0x7fff001fed0e = t874;
    *(uint8_t*)0x7fff001fed0d = t875;
    *(uint8_t*)0x7fff001fed0c = t876;
    *(uint8_t*)0x7fff001fed0b = t877;
    *(uint8_t*)0x7fff001fed0a = t878;
    *(uint8_t*)0x7fff001fed09 = t879;
    *(uint64_t*)0x7fff001fed08 = v20803;

    // 0x140586acc: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t880;
    *(uint8_t*)0x7fff001fed96 = t881;
    *(uint8_t*)0x7fff001fed95 = t882;
    *(uint8_t*)0x7fff001fed94 = t883;
    *(uint8_t*)0x7fff001fed93 = t884;
    *(uint8_t*)0x7fff001fed92 = t885;
    *(uint8_t*)0x7fff001fed91 = t886;
    *(uint64_t*)0x7fff001fed90 = v20787;

    // 0x140586adf: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t887;
    *(uint8_t*)0x7fff001fed9e = t888;
    *(uint8_t*)0x7fff001fed9d = t889;
    *(uint8_t*)0x7fff001fed9c = t890;
    *(uint8_t*)0x7fff001fed9b = t891;
    *(uint8_t*)0x7fff001fed9a = t892;
    *(uint8_t*)0x7fff001fed99 = t893;
    *(uint64_t*)0x7fff001fed98 = v20847;

    // 0x140586ae6: lea edx, [rsi*8]
    *(bytes<0>*)<sym> = t894;

    // 0x140586b0e: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = t895;
    *(uint8_t*)0x7fff001fec2e = t896;
    *(uint8_t*)0x7fff001fec2d = t897;
    *(uint8_t*)0x7fff001fec2c = t898;
    *(uint8_t*)0x7fff001fec2b = t899;
    *(uint8_t*)0x7fff001fec2a = t900;
    *(uint8_t*)0x7fff001fec29 = t901;
    *(uint64_t*)0x7fff001fec28 = v20891;

    // 0x140586b1f: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = t902;
    *(uint8_t*)0x7fff001fec76 = t903;
    *(uint8_t*)0x7fff001fec75 = t904;
    *(uint8_t*)0x7fff001fec74 = t905;
    *(uint8_t*)0x7fff001fec73 = t906;
    *(uint8_t*)0x7fff001fec72 = t907;
    *(uint8_t*)0x7fff001fec71 = t908;
    *(uint64_t*)0x7fff001fec70 = v20759;

    // 0x140586b2c: cmp rcx, r8
    *(bytes<0>*)<sym> = t909;

    // 0x140586b3a: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t910;

    // 0x140586b3e: adc edx, r9d
    *(bytes<0>*)<sym> = t911;

    // 0x140586b4d: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = t912;
    *(uint8_t*)0x7fff001fec0e = t913;
    *(uint8_t*)0x7fff001fec0d = t914;
    *(uint8_t*)0x7fff001fec0c = t915;
    *(uint8_t*)0x7fff001fec0b = t916;
    *(uint8_t*)0x7fff001fec0a = t917;
    *(uint8_t*)0x7fff001fec09 = t918;
    *(uint64_t*)0x7fff001fec08 = v20992;

    // 0x140586b54: shr esi, 0x14
    *(bytes<0>*)<sym> = t919;

    // 0x140586b5f: shr r10d, 0x14
    *(bytes<0>*)<sym> = t920;

    // 0x140586b63: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = t921;
    *(uint8_t*)0x7fff001fec16 = t922;
    *(uint8_t*)0x7fff001fec15 = t923;
    *(uint8_t*)0x7fff001fec14 = t924;
    *(uint8_t*)0x7fff001fec13 = t925;
    *(uint8_t*)0x7fff001fec12 = t926;
    *(uint8_t*)0x7fff001fec11 = t927;
    *(uint64_t*)0x7fff001fec10 = v21023;

    // 0x140586b6e: shl edi, 0x17
    *(bytes<0>*)<sym> = t928;

    // 0x140586b71: cmp rbx, rax
    *(bytes<0>*)<sym> = t929;

    // 0x140586b77: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = t930;
    *(uint8_t*)0x7fff001fec36 = t931;
    *(uint8_t*)0x7fff001fec35 = t932;
    *(uint8_t*)0x7fff001fec34 = t933;
    *(uint8_t*)0x7fff001fec33 = t934;
    *(uint8_t*)0x7fff001fec32 = t935;
    *(uint8_t*)0x7fff001fec31 = t936;
    *(uint64_t*)0x7fff001fec30 = v21059;

    // 0x140586b7e: lea r15d, [rdi + rdx]
    *(bytes<0>*)<sym> = t937;

    // 0x140586b9b: cmp r12, rcx
    *(bytes<0>*)<sym> = t938;

    // 0x140586bb1: cmp r12, rcx
    *(bytes<0>*)<sym> = t939;

    // 0x140586bba: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v21128;

    // 0x140586c58: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x99d4be2392959acc;

    // 0x140586c5e: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140586c6e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xa;
    *(uint8_t*)0x7fff001fedbe = 0x39;
    *(uint8_t*)0x7fff001fedbd = 0x15;
    *(uint8_t*)0x7fff001fedbc = 0x61;
    *(uint8_t*)0x7fff001fedbb = 0xbd;
    *(uint8_t*)0x7fff001fedba = 0xbb;
    *(uint8_t*)0x7fff001fedb9 = 0x29;
    *(uint64_t*)0x7fff001fedb8 = v21143;

    // 0x140586c94: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0xe1;
    *(uint8_t*)0x7fff001fec6e = 0xbf;
    *(uint8_t*)0x7fff001fec6d = 0x63;
    *(uint8_t*)0x7fff001fec6c = 0x5f;
    *(uint8_t*)0x7fff001fec6b = 0x79;
    *(uint8_t*)0x7fff001fec6a = 0xea;
    *(uint8_t*)0x7fff001fec69 = 0xf0;
    *(uint64_t*)0x7fff001fec68 = v21287;

    // 0x140586ca5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6248166c442142ba;

    // 0x140586cac: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140586cd9: mov ecx, r14d
    *(bytes<0>*)<sym> = t940;

    // 0x140586ceb: cmp r11, r9
    *(bytes<0>*)<sym> = 0xeb747c0b7f5230b8;

    // 0x140586cf2: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = t941;
    *(uint8_t*)0x7fff001febbe = t942;
    *(uint8_t*)0x7fff001febbd = t943;
    *(uint8_t*)0x7fff001febbc = t944;
    *(uint8_t*)0x7fff001febbb = t945;
    *(uint8_t*)0x7fff001febba = t946;
    *(uint8_t*)0x7fff001febb9 = t947;
    *(uint64_t*)0x7fff001febb8 = v21477;

    // 0x140586cfd: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = t948;
    *(uint8_t*)0x7fff001febf6 = t949;
    *(uint8_t*)0x7fff001febf5 = t950;
    *(uint8_t*)0x7fff001febf4 = t951;
    *(uint8_t*)0x7fff001febf3 = t952;
    *(uint8_t*)0x7fff001febf2 = t953;
    *(uint8_t*)0x7fff001febf1 = t954;
    *(uint64_t*)0x7fff001febf0 = v21490;

    // 0x140586d08: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t955;
    *(uint8_t*)0x7fff001fed26 = t956;
    *(uint8_t*)0x7fff001fed25 = t957;
    *(uint8_t*)0x7fff001fed24 = t958;
    *(uint8_t*)0x7fff001fed23 = t959;
    *(uint8_t*)0x7fff001fed22 = t960;
    *(uint8_t*)0x7fff001fed21 = t961;
    *(uint64_t*)0x7fff001fed20 = v21503;

    // 0x140586d13: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t962;
    *(uint8_t*)0x7fff001fed5e = t963;
    *(uint8_t*)0x7fff001fed5d = t964;
    *(uint8_t*)0x7fff001fed5c = t965;
    *(uint8_t*)0x7fff001fed5b = t966;
    *(uint8_t*)0x7fff001fed5a = t967;
    *(uint8_t*)0x7fff001fed59 = t968;
    *(uint64_t*)0x7fff001fed58 = v21516;

    // 0x140586d21: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t969;
    *(uint8_t*)0x7fff001fed1e = t970;
    *(uint8_t*)0x7fff001fed1d = t971;
    *(uint8_t*)0x7fff001fed1c = t972;
    *(uint8_t*)0x7fff001fed1b = t973;
    *(uint8_t*)0x7fff001fed1a = t974;
    *(uint8_t*)0x7fff001fed19 = t975;
    *(uint64_t*)0x7fff001fed18 = v21529;

    // 0x140586d36: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1;
    *(uint8_t*)0x7fff001febcb = 0x40;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x3d;
    *(uint64_t*)0x7fff001febc8 = v21544;

    // 0x140586d44: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t976;
    *(uint8_t*)0x7fff001fec3e = t977;
    *(uint8_t*)0x7fff001fec3d = t978;
    *(uint8_t*)0x7fff001fec3c = t979;
    *(uint8_t*)0x7fff001fec3b = t980;
    *(uint8_t*)0x7fff001fec3a = t981;
    *(uint8_t*)0x7fff001fec39 = t982;
    *(uint64_t*)0x7fff001fec38 = v21557;

    // 0x140586d52: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = t983;
    *(uint8_t*)0x7fff001febee = t984;
    *(uint8_t*)0x7fff001febed = t985;
    *(uint8_t*)0x7fff001febec = t986;
    *(uint8_t*)0x7fff001febeb = t987;
    *(uint8_t*)0x7fff001febea = t988;
    *(uint8_t*)0x7fff001febe9 = t989;
    *(uint64_t*)0x7fff001febe8 = v21570;

    // 0x140586d60: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t990;
    *(uint8_t*)0x7fff001fed66 = t991;
    *(uint8_t*)0x7fff001fed65 = t992;
    *(uint8_t*)0x7fff001fed64 = t993;
    *(uint8_t*)0x7fff001fed63 = t994;
    *(uint8_t*)0x7fff001fed62 = t995;
    *(uint8_t*)0x7fff001fed61 = t996;
    *(uint64_t*)0x7fff001fed60 = v21583;

    // 0x140586d6e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v21596;

    // 0x140586d7c: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v21609;

    // 0x140586d8a: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t997;
    *(uint8_t*)0x7fff001fed56 = t998;
    *(uint8_t*)0x7fff001fed55 = t999;
    *(uint8_t*)0x7fff001fed54 = t1000;
    *(uint8_t*)0x7fff001fed53 = t1001;
    *(uint8_t*)0x7fff001fed52 = t1002;
    *(uint8_t*)0x7fff001fed51 = t1003;
    *(uint64_t*)0x7fff001fed50 = v21622;

    // 0x140586d98: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = t1004;
    *(uint8_t*)0x7fff001febe6 = t1005;
    *(uint8_t*)0x7fff001febe5 = t1006;
    *(uint8_t*)0x7fff001febe4 = t1007;
    *(uint8_t*)0x7fff001febe3 = t1008;
    *(uint8_t*)0x7fff001febe2 = t1009;
    *(uint8_t*)0x7fff001febe1 = t1010;
    *(uint64_t*)0x7fff001febe0 = v21635;

    // 0x140586da3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v21648;

    // 0x140586db2: mov dword ptr [rbp - 0x260], eax
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x140586ddb: cmp r12, rcx
    *(bytes<0>*)<sym> = t1011;

    // 0x140586de1: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v21708;

    // 0x140586df5: cmp r12, rcx
    *(bytes<0>*)<sym> = t1012;

    // 0x140586dfc: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21738;

    // 0x140586e1c: movzx ecx, cl
    *(bytes<0>*)<sym> = t1013;
    *(bytes<0>*)<sym> = t1014;

    // 0x140586e36: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v21806;

    // 0x140586efb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22012;

    // 0x140586f56: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v22122;

    // 0x140586f9c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22198;

    // 0x140586fdf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v22274;

    // 0x140587028: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t1015;
    *(uint8_t*)0x7fff001fec26 = t1016;
    *(uint8_t*)0x7fff001fec25 = t1017;
    *(uint8_t*)0x7fff001fec24 = t1018;
    *(uint8_t*)0x7fff001fec23 = t1019;
    *(uint8_t*)0x7fff001fec22 = t1020;
    *(uint8_t*)0x7fff001fec21 = t1021;
    *(uint64_t*)0x7fff001fec20 = v22358;

    // 0x14058703c: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = t1022;
    *(uint8_t*)0x7fff001fec1e = t1023;
    *(uint8_t*)0x7fff001fec1d = t1024;
    *(uint8_t*)0x7fff001fec1c = t1025;
    *(uint8_t*)0x7fff001fec1b = t1026;
    *(uint8_t*)0x7fff001fec1a = t1027;
    *(uint8_t*)0x7fff001fec19 = t1028;
    *(uint64_t*)0x7fff001fec18 = v22378;

    // 0x14058704d: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fece7 = t1022;
    *(uint8_t*)0x7fff001fece6 = t1023;
    *(uint8_t*)0x7fff001fece5 = t1024;
    *(uint8_t*)0x7fff001fece4 = t1025;
    *(uint8_t*)0x7fff001fece3 = t1026;
    *(uint8_t*)0x7fff001fece2 = t1027;
    *(uint8_t*)0x7fff001fece1 = t1028;
    *(uint64_t*)0x7fff001fece0 = v22378;

    // 0x14058706f: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xfb;
    *(uint64_t*)0x7fff001fee10 = v22056;

    // 0x140587077: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21689;

    // 0x140587087: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v22098;

    // 0x140587094: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t1029;
    *(uint8_t*)0x7fff001fedde = t1030;
    *(uint8_t*)0x7fff001feddd = t1031;
    *(uint8_t*)0x7fff001feddc = t1032;
    *(uint8_t*)0x7fff001feddb = t1033;
    *(uint8_t*)0x7fff001fedda = t1034;
    *(uint8_t*)0x7fff001fedd9 = t1035;
    *(uint64_t*)0x7fff001fedd8 = v21794;

    // 0x1405870c7: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0xff;
    *(uint8_t*)0x7fff001fedfe = 0xff;
    *(uint8_t*)0x7fff001fedfd = 0xff;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xfc;
    *(uint64_t*)0x7fff001fedf8 = v22080;

    // 0x1405870e6: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v21947;

    // 0x1405870f0: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21882;

    // 0x1405870f9: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14058710a: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v22673;

    // 0x140587117: mov qword ptr [rbp - 0x2c0], rdi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v22693;

    // 0x140587127: mov esi, r12d
    *(bytes<0>*)<sym> = t1036;

    // 0x14058712a: xor esi, 0xf83f7746
    *(bytes<0>*)<sym> = t1037;

    // 0x140587130: add esi, 0xaa487aec
    *(bytes<0>*)<sym> = t1038;

    // 0x140587164: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14058716b: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140587189: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14058719a: mov dword ptr [r10 + rax], esi
    *(uint8_t*)0x7fff001fece3 = t1039;
    *(uint8_t*)0x7fff001fece2 = t1040;
    *(uint8_t*)0x7fff001fece1 = t1041;
    *(uint32_t*)0x7fff001fece0 = v22745;

    // 0x14058719e: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405871c8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1042;
    *(uint8_t*)0x7fff001fee06 = t1043;
    *(uint8_t*)0x7fff001fee05 = t1044;
    *(uint8_t*)0x7fff001fee04 = t1045;
    *(uint8_t*)0x7fff001fee03 = t1046;
    *(uint8_t*)0x7fff001fee02 = t1047;
    *(uint8_t*)0x7fff001fee01 = t1048;
    *(uint64_t*)0x7fff001fee00 = v22930;

    // 0x1405871d6: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = v20493;
    *(uint8_t*)0x7fff001fedb6 = v20494;
    *(uint8_t*)0x7fff001fedb5 = v20495;
    *(uint8_t*)0x7fff001fedb4 = v20496;
    *(uint8_t*)0x7fff001fedb3 = v20325;
    *(uint8_t*)0x7fff001fedb2 = v20326;
    *(uint8_t*)0x7fff001fedb1 = v20327;
    *(uint64_t*)0x7fff001fedb0 = v21095;

    // 0x1405871e9: cmp r12, rax
    *(bytes<0>*)<sym> = t1049;

    // 0x1405871f2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22984;

    // 0x14058720a: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = t1050;
    *(uint8_t*)0x7fff001feb6e = t1051;
    *(uint8_t*)0x7fff001feb6d = t1052;
    *(uint8_t*)0x7fff001feb6c = t1053;
    *(uint8_t*)0x7fff001feb6b = t1054;
    *(uint8_t*)0x7fff001feb6a = t1055;
    *(uint8_t*)0x7fff001feb69 = t1056;
    *(uint64_t*)0x7fff001feb68 = v22960;

    // 0x140587261: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x2c;
    *(uint32_t*)0x7fff001feda4 = 0x2c;

    // 0x140587279: mov dword ptr [rbp - 4], edi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x2;
    *(uint8_t*)0x7fff001fee2c = 0x5b;
    *(uint32_t*)0x7fff001fee2c = 0x25b;

    // 0x140587291: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v23099;

    // 0x1405872bf: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xffc79800;

    // 0x1405872d0: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0xffee6000;

    // 0x1405872ed: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x2bd;

    // 0x14058730f: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0xfffff34e;

    // 0x14058731a: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x71;
    *(uint8_t*)0x7fff001fedea = 0xc5;
    *(uint8_t*)0x7fff001fede9 = 0xce;
    *(uint32_t*)0x7fff001fede8 = 0x71c5ce21;

    // 0x140587321: test r10d, 0x1fff
    *(bytes<0>*)<sym> = 0x134e;

    // 0x140587350: mov qword ptr [rbp - 0x2a0], r15
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x6a;
    *(uint8_t*)0x7fff001feb92 = 0x31;
    *(uint8_t*)0x7fff001feb91 = 0x34;
    *(uint64_t*)0x7fff001feb90 = v23498;

    // 0x140587389: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3;
    *(uint64_t*)0x7fff001fee18 = v23551;

    // 0x1405873c6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v23645;

    // 0x140587463: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v23824;

    // 0x14058749a: mov dword ptr [rcx + r8], r13d
    *(uint8_t*)0x7fff001fece3 = 0x71;
    *(uint8_t*)0x7fff001fece2 = 0xc5;
    *(uint8_t*)0x7fff001fece1 = 0xce;
    *(uint32_t*)0x7fff001fece0 = 0x71c5ce21;

    // 0x1405874a5: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t1057;
    *(uint8_t*)0x7fff001fec96 = t1058;
    *(uint8_t*)0x7fff001fec95 = t1059;
    *(uint8_t*)0x7fff001fec94 = t1060;
    *(uint8_t*)0x7fff001fec93 = t1061;
    *(uint8_t*)0x7fff001fec92 = t1062;
    *(uint8_t*)0x7fff001fec91 = t1063;
    *(uint64_t*)0x7fff001fec90 = v23893;
```
