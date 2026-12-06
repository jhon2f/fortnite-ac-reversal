# Devirtualized pseudocode — chain bdll_1803c4f66

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4f66` |
| seed | `0x8de309ec6d81e800` |
| insns_emulated | `4000` |
| expected_insns | `1535` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180aec964` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3644 |
| raw mem_writes | 2811 |
| stmts after lifting | 6455 |
| constant-only writes before fold | 3906 |
| constant-only writes after fold  | 3906 |
| byte-stores coalesced | 288 |
| stmts killed by DCE | 3208 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0xde1866b7caa1767b
   rcx = 0x4
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fec80
   rip = 0x180aec96e
```

## CSE common sub-expressions

```
    t1 = -(v4070)
    t2 = (v4550 + v4558)
    t3 = (v5122 + v4550)
    t4 = (v5130 - v4562)
    t5 = (v5185 + v5193)
    t6 = (v4562 + v5217)
    t7 = (v5251 >> 0x2a)
    t8 = zext<?>(v5260)
    t9 = (v5217 & v5273)
   t10 = (v5282 + 0x8)
   t11 = (v5290 & v5273)
   t12 = zext<?>(v5313)
   t13 = (v5314 << 0x2a)
   t14 = (v5322 | v5298)
   t15 = (v5345 - v5329)
   t16 = (v5361 + v5353)
   t17 = (v5383 - v5375)
   t18 = (v5568 - v5375)
   t19 = (v6123 + v6119)
   t20 = (v6131 - v5393)
   t21 = (v5375 + v5393)
   t22 = (v7507 - v7523)
   t23 = -(v7857)
   t24 = (v8214 - v8210)
   t25 = (v8202 - v8210)
   t26 = (v9063 - v9023)
   t27 = (v9023 + v9073)
   t28 = (v9200 - v9077)
   t29 = (v9232 - v9077)
   t30 = (v9270 - v9262)
   t31 = -(v9662)
   t32 = (v9833 - v9843)
   t33 = (v9914 * v9908)
   t34 = (v9920 + v9928)
   t35 = (v9936 + v9932)
   t36 = (v9948 * v9934)
   t37 = (v9998 - v10014)
   t38 = (v10006 + v10014)
   t39 = (v10061 + v10069)
   t40 = (v13296 ^ v13292)
   t41 = (v13298 * v13292)
   t42 = (v13309 >> 0x3c)
   t43 = (v13318 >> 0x20)
   t44 = (v13320 >> (zext<64>(extract<7:0>(v13311)) & 0x3f))
   t45 = (v13336 ^ v13334)
   t46 = (v13340 * v13334)
   t47 = (v13351 >> 0x3c)
   t48 = (v13360 >> 0x20)
   t49 = (v13362 >> (zext<64>(extract<7:0>(v13353)) & 0x3f))
   t50 = (v13327 ^ v13305)
   t51 = (v13376 * v13292)
   t52 = (v13369 ^ v13347)
   t53 = (v13387 * v13334)
   t54 = (v13394 ^ v13383)
   t55 = (v13405 ^ v13398)
   t56 = (v13418 ^ v13414)
   t57 = (v13420 * v13414)
   t58 = (v13431 >> 0x3c)
   t59 = (v13440 >> 0x20)
   t60 = (v13442 >> (zext<64>(extract<7:0>(v13433)) & 0x3f))
   t61 = (v13449 ^ v13427)
   t62 = (v13456 * v13414)
   t63 = (v13463 ^ v13383)
   t64 = (v13474 ^ v13467)
   t65 = (v13476 | v13407)
   t66 = concat(0x0, ((v13507 == 1) ? 0x1 : 0x0))
   t67 = (v13513 ^ v13511)
   t68 = (v13517 * v13511)
   t69 = (v13528 >> 0x3c)
   t70 = (v13537 >> 0x20)
   t71 = (v13539 >> (zext<64>(extract<7:0>(v13530)) & 0x3f))
   t72 = (v13546 ^ v13524)
   t73 = (v13553 * v13511)
   t74 = (v13560 ^ v13383)
   t75 = concat(0x0, ((v13586 == 1) ? 0x1 : 0x0))
   t76 = (v13598 ^ v13596)
   t77 = (v13600 * v13596)
   t78 = (v13611 >> 0x3c)
   t79 = (v13620 >> 0x20)
   t80 = (v13622 >> (zext<64>(extract<7:0>(v13613)) & 0x3f))
   t81 = zext<?>(v13636)
   t82 = (v13629 ^ v13607)
   t83 = (v13657 * v13596)
   t84 = (v13664 ^ v13383)
   t85 = (v13715 + v13668)
   t86 = (v13717 + v13874)
   t87 = (v13878 * v13644)
   t88 = (v13874 - v13886)
   t89 = (v13933 + v13925)
   t90 = (v13925 + v14110)
   t91 = (v14138 + v14130)
   t92 = (v13925 + v14219)
   t93 = (v14317 + v14309)
   t94 = (v14327 + v13886)
   t95 = (v14367 + v14359)
   t96 = (v14701 | v13637)
   t97 = (v14710 - v14693)
   t98 = (v14720 * v14703)
   t99 = -(v14722)
  t100 = (v14712 - v14844)
  t101 = (v14844 + v14693)
  t102 = (v14989 - v14726)
  t103 = (v14999 * v14991)
  t104 = (v15018 - v15012)
  t105 = (v14991 - v15012)
  t106 = (v15012 + v14726)
  t107 = (v15273 + v15289)
  t108 = (v15291 * v14703)
  t109 = (v15281 + v15293)
  t110 = (v15348 * v15289)
  t111 = (v15350 + v15273)
  t112 = (v15340 - v15293)
  t113 = (v15354 - v15293)
  t114 = (v15377 - v15293)
  t115 = (v15632 - v15598)
  t116 = (v15634 * v14703)
  t117 = (v15598 + v15642)
  t118 = (v15646 - v15642)
  t119 = (v15663 - v15642)
  t120 = (v15697 - v15642)
  t121 = (v15895 * v10881)
  t122 = (v16161 * v15999)
  t123 = (v16155 - v16169)
  t124 = (v16173 + v16181)
  t125 = (v16197 + v16189)
  t126 = (v16181 + v16211)
  t127 = (v16241 + v16239)
  t128 = (v16169 + v16145)
  t129 = (v16279 + v14392)
  t130 = (v16297 + v16287)
  t131 = (v19017 + v19009)
  t132 = (v19259 - v19086)
  t133 = (v19261 - v19252)
  t134 = (v19279 + v19277)
  t135 = (v19361 + v19347)
  t136 = (v19405 - v19398)
  t137 = (v19398 + v19444)
  t138 = (v19842 * v16481)
  t139 = (v19835 - v19459)
  t140 = (v19844 - v19459)
  t141 = (v19988 - v19980)
  t142 = (v20052 * v20054)
  t143 = (v20054 - v20060)
  t144 = (v20060 + v20072)
  t145 = (v20095 - v20087)
  t146 = (v20044 + v20097)
  t147 = (v20163 - v20144)
  t148 = (v20056 - v20105)
  t149 = (v20062 - v20501)
  t150 = (v20782 + v20774)
  t151 = (v20837 + v16348)
  t152 = (v20839 + v18033)
  t153 = (v20930 + v19042)
  t154 = (v21013 ^ v21011)
  t155 = (v21034 - v21015)
  t156 = (v21044 + v21036)
  t157 = concat(0x0, (((~(v21065) & ~(v21069)) == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((~(v21086) & ~(v21090)) == 1) ? 0x1 : 0x0))
  t159 = concat(0x6baa946faa9398, ((v21109 == 1) ? 0x1 : 0x0))
  t160 = concat(0x6baa946faa9398, (((v21109 == 1) ? 0x1 : 0x0) | (((~(v21065) & ~(v21069)) == 1) ? 0x1 : 0x0)))
  t161 = (v21130 + v21015)
  t162 = zext<?>(v21158)
  t163 = (v21046 * v21159)
  t164 = (v21370 ^ v21011)
  t165 = (v21379 - v21372)
  t166 = (v21389 + v21381)
  t167 = (v21391 * v21165)
  t168 = (v21372 + v21009)
  t169 = (v21403 + v21399)
  t170 = (v21419 ^ v21011)
  t171 = (v21428 + v21421)
  t172 = (v21451 ^ v21011)
  t173 = (v21460 - v21453)
  t174 = (v21470 + v21462)
  t175 = (v21472 * v21165)
  t176 = (v21453 + v21009)
  t177 = (v21484 + v21480)
  t178 = (v21500 ^ v21011)
  t179 = (v21509 + v21502)
  t180 = (v21532 ^ v21011)
  t181 = (v21541 - v21534)
  t182 = (v21551 + v21543)
  t183 = (v21553 * v21165)
  t184 = (v21534 + v21009)
  t185 = (v21576 + v21561)
  t186 = (v21605 ^ v21011)
  t187 = (v21614 - v21607)
  t188 = (v21624 + v21616)
  t189 = (v21636 + v21607)
  t190 = (v21626 * v21165)
  t191 = (v21686 ^ v21011)
  t192 = concat(0x0, (((~(v21713) & ~(v21717)) == 1) ? 0x1 : 0x0))
  t193 = (v21723 - v21688)
  t194 = (v21733 + v21725)
  t195 = (v21735 * v21721)
  t196 = (v21743 + v21688)
  t197 = (v21766 ^ v21011)
  t198 = (v21768 - v21758)
  t199 = (v21783 + v21775)
  t200 = (v21785 * v21793)
  t201 = (v21799 ^ v21011)
  t202 = (v21801 - v21758)
  t203 = (v21808 - v21795)
  t204 = (v21824 + v21816)
  t205 = (v21758 + v21009)
  t206 = (v21834 + v21795)
  t207 = (v21826 * v21071)
  t208 = (v21842 + v21850)
  t209 = (v21864 * v21793)
  t210 = (v21887 ^ v21011)
  t211 = (v21896 - v21883)
  t212 = (v21923 + v21915)
  t213 = (v21925 * v21071)
  t214 = (v21941 + v21933)
  t215 = (v21966 ^ v21011)
  t216 = (v21968 + v21977)
  t217 = (v21993 + v21985)
  t218 = (v21995 * v21071)
  t219 = zext<?>(v22007)
  t220 = (v22010 ^ v21011)
  t221 = (v22012 + v21977)
  t222 = (v22027 + v22019)
  t223 = (v22037 ^ v21011)
  t224 = (v22039 + v21977)
  t225 = (v22054 + v22046)
  t226 = (v22064 ^ v21011)
  t227 = (v22066 + v21977)
  t228 = (v22081 + v22073)
  t229 = (v22091 ^ v21011)
  t230 = (v22093 + v21977)
  t231 = (v22108 + v22100)
  t232 = (v22118 ^ v21011)
  t233 = (v22120 + v21977)
  t234 = (v22135 + v22127)
  t235 = (v22145 ^ v21011)
  t236 = (v22147 + v21977)
  t237 = (v22162 + v22154)
  t238 = (v22029 * v21071)
  t239 = (v22056 * v21071)
  t240 = (v22083 * v21071)
  t241 = (v22110 * v21071)
  t242 = (v22137 * v21071)
  t243 = (v22164 * v21071)
  t244 = (v22285 ^ v21011)
  t245 = (v22294 - v22287)
  t246 = (v22296 + v21026)
  t247 = (v22315 * v21721)
  t248 = (v22296 - v21009)
  t249 = (v22321 + v21258)
  t250 = (v22329 - v22317)
  t251 = (v22317 + v22287)
  t252 = (v22337 * v22353)
  t253 = (v22359 ^ v21011)
  t254 = (v22361 - v22345)
  t255 = (v22368 - v22355)
  t256 = (v22384 + v22376)
  t257 = (v22345 + v21009)
  t258 = (v22394 + v22355)
  t259 = (v22386 * v21071)
  t260 = (v22402 + v22410)
  t261 = (v22437 ^ v21011)
  t262 = (v21026 - v22439)
  t263 = (v22454 + v22446)
  t264 = concat(extract<63:8>(v22414), ((v21699 == 1) ? 0x1 : 0x0))
  t265 = concat(extract<63:8>(v22414), (((v21699 == 1) ? 0x1 : 0x0) | (((~(v21086) & ~(v21090)) == 1) ? 0x1 : 0x0)))
  t266 = zext<?>(v22474)
  t267 = (v22456 * v22475)
  t268 = (v22439 + v21009)
  t269 = (v22481 + v22477)
  t270 = zext<?>(v22523)
  t271 = zext<?>(v22526)
  t272 = zext<?>(v22534)
  t273 = zext<?>(v22543)
  t274 = zext<?>(v22552)
  t275 = zext<?>(v22562)
  t276 = (v22570 ^ v21011)
  t277 = (v22589 - v22572)
  t278 = zext<?>(v22608)
  t279 = concat(extract<63:16>(v22609), extract<15:0>(v22608))
  t280 = zext<?>(v22632)
  t281 = zext<?>(v22640)
  t282 = (v22650 ^ v22648)
  t283 = (v22652 * v22648)
  t284 = (v22663 >> 0x3c)
  t285 = (v22672 >> 0x20)
  t286 = (v22674 >> (zext<64>(extract<7:0>(v22665)) & 0x3f))
  t287 = (v22681 ^ v22659)
  t288 = (v22688 * v22648)
  t289 = (v22701 ^ v22699)
  t290 = (v22703 * v22699)
  t291 = (v22714 >> 0x3c)
  t292 = (v22723 >> 0x20)
  t293 = (v22725 >> (zext<64>(extract<7:0>(v22716)) & 0x3f))
  t294 = (v22732 ^ v22710)
  t295 = (v22739 * v22699)
  t296 = (v22695 ^ v22746)
  t297 = (v22759 ^ v22757)
  t298 = (v22761 * v22757)
  t299 = (v22772 >> 0x3c)
  t300 = (v22781 >> 0x20)
  t301 = (v22783 >> (zext<64>(extract<7:0>(v22774)) & 0x3f))
  t302 = (v22797 ^ v22750)
  t303 = (v22790 ^ v22768)
  t304 = (v22806 * v22757)
  t305 = (v22813 ^ v22746)
  t306 = (v22824 ^ v22817)
  t307 = (v22826 | v22799)
  t308 = concat(0x0, ((v22845 == 1) ? 0x1 : 0x0))
  t309 = (v22641 ^ v22849)
  t310 = (v22851 * v22849)
  t311 = (v22862 >> 0x3c)
  t312 = (v22871 >> 0x20)
  t313 = (v22873 >> (zext<64>(extract<7:0>(v22864)) & 0x3f))
  t314 = (v22880 ^ v22858)
  t315 = (v22887 * v22849)
  t316 = (v22894 ^ v22746)
  t317 = concat(0x0, ((v22920 == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v22924)
  t319 = (v22591 + v22581)
  t320 = (v22932 * v22925)
  t321 = (v22591 + v22938)
  t322 = (v22940 - v22934)
  t323 = (v22948 * v22475)
  t324 = (v22962 + v22572)
  t325 = (v22934 + v22970)
  t326 = (v22999 ^ v21011)
  t327 = (v22938 - v23001)
  t328 = (v23016 + v23008)
  t329 = (v23018 * v21165)
  t330 = (v23001 + v21009)
  t331 = (v23030 + v23026)
  t332 = (v23070 ^ v21011)
  t333 = (v22581 - v23072)
  t334 = (v23087 + v23079)
  t335 = (v23282 ^ v21011)
  t336 = zext<?>(v23389)
  t337 = (v23072 - v23284)
  t338 = (v23405 + v23397)
  t339 = (v23089 * v23390)
  t340 = (v23407 + v23415)
  t341 = (v23419 * v23427)
  t342 = (v23433 ^ v21011)
  t343 = (v23284 + v23429)
  t344 = (v23437 - v23444)
  t345 = (v23454 + v23446)
  t346 = (v23464 ^ v21011)
  t347 = (v23466 - v23444)
  t348 = (v23456 * v23481)
  t349 = (v23473 - v23483)
  t350 = (v23495 + v23487)
  t351 = (v23284 + v23038)
  t352 = (v23505 + v23429)
  t353 = (v23513 + v23483)
  t354 = (v23497 * v23529)
  t355 = (v23521 + v23531)
  t356 = extract<63:56>(v2059)
  t357 = extract<55:48>(v2059)
  t358 = extract<47:40>(v2059)
  t359 = extract<39:32>(v2059)
  t360 = extract<31:24>(v2059)
  t361 = extract<23:16>(v2059)
  t362 = extract<15:8>(v2059)
  t363 = extract<63:56>(v2050)
  t364 = extract<55:48>(v2050)
  t365 = extract<47:40>(v2050)
  t366 = extract<39:32>(v2050)
  t367 = extract<31:24>(v2050)
  t368 = extract<23:16>(v2050)
  t369 = extract<15:8>(v2050)
  t370 = extract<63:56>(v2056)
  t371 = extract<55:48>(v2056)
  t372 = extract<47:40>(v2056)
  t373 = extract<39:32>(v2056)
  t374 = extract<31:24>(v2056)
  t375 = extract<23:16>(v2056)
  t376 = extract<15:8>(v2056)
  t377 = extract<63:56>(v2048)
  t378 = extract<55:48>(v2048)
  t379 = extract<47:40>(v2048)
  t380 = extract<39:32>(v2048)
  t381 = extract<31:24>(v2048)
  t382 = extract<23:16>(v2048)
  t383 = extract<15:8>(v2048)
  t384 = extract<63:56>(v2049)
  t385 = extract<55:48>(v2049)
  t386 = extract<47:40>(v2049)
  t387 = extract<39:32>(v2049)
  t388 = extract<31:24>(v2049)
  t389 = extract<23:16>(v2049)
  t390 = extract<15:8>(v2049)
  t391 = extract<63:56>(v2055)
  t392 = extract<55:48>(v2055)
  t393 = extract<47:40>(v2055)
  t394 = extract<39:32>(v2055)
  t395 = extract<31:24>(v2055)
  t396 = extract<23:16>(v2055)
  t397 = extract<15:8>(v2055)
  t398 = extract<63:56>(v2054)
  t399 = extract<55:48>(v2054)
  t400 = extract<47:40>(v2054)
  t401 = extract<39:32>(v2054)
  t402 = extract<31:24>(v2054)
  t403 = extract<23:16>(v2054)
  t404 = extract<15:8>(v2054)
  t405 = extract<63:56>(v2051)
  t406 = extract<55:48>(v2051)
  t407 = extract<47:40>(v2051)
  t408 = extract<39:32>(v2051)
  t409 = extract<31:24>(v2051)
  t410 = extract<23:16>(v2051)
  t411 = extract<15:8>(v2051)
  t412 = extract<63:56>(v2247)
  t413 = extract<55:48>(v2247)
  t414 = extract<47:40>(v2247)
  t415 = extract<39:32>(v2247)
  t416 = extract<31:24>(v2247)
  t417 = extract<23:16>(v2247)
  t418 = extract<15:8>(v2247)
  t419 = extract<63:56>(v2058)
  t420 = extract<55:48>(v2058)
  t421 = extract<47:40>(v2058)
  t422 = extract<39:32>(v2058)
  t423 = extract<31:24>(v2058)
  t424 = extract<23:16>(v2058)
  t425 = extract<15:8>(v2058)
  t426 = extract<63:56>(v2053)
  t427 = extract<55:48>(v2053)
  t428 = extract<47:40>(v2053)
  t429 = extract<39:32>(v2053)
  t430 = extract<31:24>(v2053)
  t431 = extract<23:16>(v2053)
  t432 = extract<15:8>(v2053)
  t433 = extract<63:56>(v2057)
  t434 = extract<55:48>(v2057)
  t435 = extract<47:40>(v2057)
  t436 = extract<39:32>(v2057)
  t437 = extract<31:24>(v2057)
  t438 = extract<23:16>(v2057)
  t439 = extract<15:8>(v2057)
  t440 = extract<63:56>(v2805)
  t441 = extract<55:48>(v2805)
  t442 = extract<47:40>(v2805)
  t443 = extract<39:32>(v2805)
  t444 = extract<31:24>(v2805)
  t445 = extract<23:16>(v2805)
  t446 = extract<15:8>(v2805)
  t447 = extract<63:56>(v2818)
  t448 = extract<55:48>(v2818)
  t449 = extract<47:40>(v2818)
  t450 = extract<39:32>(v2818)
  t451 = extract<31:24>(v2818)
  t452 = extract<23:16>(v2818)
  t453 = extract<15:8>(v2818)
  t454 = extract<63:56>(v2844)
  t455 = extract<55:48>(v2844)
  t456 = extract<47:40>(v2844)
  t457 = extract<39:32>(v2844)
  t458 = extract<31:24>(v2844)
  t459 = extract<23:16>(v2844)
  t460 = extract<15:8>(v2844)
  t461 = extract<63:56>(v2932)
  t462 = extract<55:48>(v2932)
  t463 = extract<47:40>(v2932)
  t464 = extract<39:32>(v2932)
  t465 = extract<31:24>(v2932)
  t466 = extract<23:16>(v2932)
  t467 = extract<15:8>(v2932)
  t468 = extract<63:56>(v2965)
  t469 = extract<55:48>(v2965)
  t470 = extract<47:40>(v2965)
  t471 = extract<39:32>(v2965)
  t472 = extract<31:24>(v2965)
  t473 = extract<23:16>(v2965)
  t474 = extract<15:8>(v2965)
  t475 = extract<63:56>(v2978)
  t476 = extract<55:48>(v2978)
  t477 = extract<47:40>(v2978)
  t478 = extract<39:32>(v2978)
  t479 = extract<31:24>(v2978)
  t480 = extract<23:16>(v2978)
  t481 = extract<15:8>(v2978)
  t482 = extract<63:56>(v2991)
  t483 = extract<55:48>(v2991)
  t484 = extract<47:40>(v2991)
  t485 = extract<39:32>(v2991)
  t486 = extract<31:24>(v2991)
  t487 = extract<23:16>(v2991)
  t488 = extract<15:8>(v2991)
  t489 = extract<63:56>(v3017)
  t490 = extract<55:48>(v3017)
  t491 = extract<47:40>(v3017)
  t492 = extract<39:32>(v3017)
  t493 = extract<31:24>(v3017)
  t494 = extract<23:16>(v3017)
  t495 = extract<15:8>(v3017)
  t496 = extract<63:56>(v4070)
  t497 = extract<55:48>(v4070)
  t498 = extract<47:40>(v4070)
  t499 = extract<39:32>(v4070)
  t500 = extract<31:24>(v4070)
  t501 = extract<23:16>(v4070)
  t502 = extract<15:8>(v4070)
  t503 = extract<63:56>(v5217)
  t504 = extract<55:48>(v5217)
  t505 = extract<47:40>(v5217)
  t506 = extract<39:32>(v5217)
  t507 = extract<31:24>(v5217)
  t508 = extract<23:16>(v5217)
  t509 = extract<15:8>(v5217)
  t510 = extract<31:0>(v5253)
  t511 = (v5298 - v5275)
  t512 = (v5260 + zext<?>(v5307))
  t513 = extract<63:56>(v8146)
  t514 = extract<55:48>(v8146)
  t515 = extract<47:40>(v8146)
  t516 = extract<39:32>(v8146)
  t517 = extract<31:24>(v8146)
  t518 = extract<23:16>(v8146)
  t519 = extract<15:8>(v8146)
  t520 = extract<63:56>(v8278)
  t521 = extract<55:48>(v8278)
  t522 = extract<47:40>(v8278)
  t523 = extract<39:32>(v8278)
  t524 = extract<31:24>(v8278)
  t525 = extract<23:16>(v8278)
  t526 = extract<15:8>(v8278)
  t527 = extract<63:56>(v9304)
  t528 = extract<55:48>(v9304)
  t529 = extract<47:40>(v9304)
  t530 = extract<39:32>(v9304)
  t531 = extract<31:24>(v9304)
  t532 = extract<23:16>(v9304)
  t533 = extract<15:8>(v9304)
  t534 = extract<63:56>(v9735)
  t535 = extract<55:48>(v9735)
  t536 = extract<47:40>(v9735)
  t537 = extract<39:32>(v9735)
  t538 = extract<31:24>(v9735)
  t539 = extract<23:16>(v9735)
  t540 = extract<15:8>(v9735)
  t541 = extract<63:56>(v10040)
  t542 = extract<55:48>(v10040)
  t543 = extract<47:40>(v10040)
  t544 = extract<39:32>(v10040)
  t545 = extract<31:24>(v10040)
  t546 = extract<23:16>(v10040)
  t547 = extract<15:8>(v10040)
  t548 = extract<63:56>(v10635)
  t549 = extract<55:48>(v10635)
  t550 = extract<47:40>(v10635)
  t551 = extract<39:32>(v10635)
  t552 = extract<31:24>(v10635)
  t553 = extract<23:16>(v10635)
  t554 = extract<15:8>(v10635)
  t555 = extract<63:56>(v10688)
  t556 = extract<55:48>(v10688)
  t557 = extract<47:40>(v10688)
  t558 = extract<39:32>(v10688)
  t559 = extract<31:24>(v10688)
  t560 = extract<23:16>(v10688)
  t561 = extract<15:8>(v10688)
  t562 = extract<63:56>(v10714)
  t563 = extract<55:48>(v10714)
  t564 = extract<47:40>(v10714)
  t565 = extract<39:32>(v10714)
  t566 = extract<31:24>(v10714)
  t567 = extract<23:16>(v10714)
  t568 = extract<15:8>(v10714)
  t569 = extract<63:56>(v10727)
  t570 = extract<55:48>(v10727)
  t571 = extract<47:40>(v10727)
  t572 = extract<39:32>(v10727)
  t573 = extract<31:24>(v10727)
  t574 = extract<23:16>(v10727)
  t575 = extract<15:8>(v10727)
  t576 = extract<63:56>(v10855)
  t577 = extract<55:48>(v10855)
  t578 = extract<47:40>(v10855)
  t579 = extract<39:32>(v10855)
  t580 = extract<31:24>(v10855)
  t581 = extract<23:16>(v10855)
  t582 = extract<15:8>(v10855)
  t583 = extract<63:56>(v10881)
  t584 = extract<55:48>(v10881)
  t585 = extract<47:40>(v10881)
  t586 = extract<39:32>(v10881)
  t587 = extract<31:24>(v10881)
  t588 = extract<23:16>(v10881)
  t589 = extract<15:8>(v10881)
  t590 = (v13564 - v13571)
  t591 = (extract<31:0>(v13594) & extract<31:0>(v13509))
  t592 = extract<63:56>(v13637)
  t593 = extract<55:48>(v13637)
  t594 = extract<47:40>(v13637)
  t595 = extract<39:32>(v13637)
  t596 = extract<31:24>(v13636)
  t597 = extract<23:16>(v13636)
  t598 = extract<15:8>(v13636)
  t599 = extract<63:56>(v13886)
  t600 = extract<55:48>(v13886)
  t601 = extract<47:40>(v13886)
  t602 = extract<39:32>(v13886)
  t603 = extract<31:24>(v13886)
  t604 = extract<23:16>(v13886)
  t605 = extract<15:8>(v13886)
  t606 = extract<63:56>(v14392)
  t607 = extract<55:48>(v14392)
  t608 = extract<47:40>(v14392)
  t609 = extract<39:32>(v14392)
  t610 = extract<31:24>(v14392)
  t611 = extract<23:16>(v14392)
  t612 = extract<15:8>(v14392)
  t613 = extract<63:56>(v14400)
  t614 = extract<55:48>(v14400)
  t615 = extract<47:40>(v14400)
  t616 = extract<39:32>(v14400)
  t617 = extract<31:24>(v14400)
  t618 = extract<23:16>(v14400)
  t619 = extract<15:8>(v14400)
  t620 = extract<63:56>(v14970)
  t621 = extract<55:48>(v14970)
  t622 = extract<47:40>(v14970)
  t623 = extract<39:32>(v14970)
  t624 = extract<31:24>(v14970)
  t625 = extract<23:16>(v14970)
  t626 = extract<15:8>(v14970)
  t627 = extract<63:56>(v14703)
  t628 = extract<55:48>(v14703)
  t629 = extract<47:40>(v14703)
  t630 = extract<39:32>(v14703)
  t631 = extract<31:24>(v14703)
  t632 = extract<23:16>(v14703)
  t633 = extract<15:8>(v14703)
  t634 = extract<63:56>(v15138)
  t635 = extract<55:48>(v15138)
  t636 = extract<47:40>(v15138)
  t637 = extract<39:32>(v15138)
  t638 = extract<31:24>(v15138)
  t639 = extract<23:16>(v15138)
  t640 = extract<15:8>(v15138)
  t641 = extract<63:56>(v15495)
  t642 = extract<55:48>(v15495)
  t643 = extract<47:40>(v15495)
  t644 = extract<39:32>(v15495)
  t645 = extract<31:24>(v15495)
  t646 = extract<23:16>(v15495)
  t647 = extract<15:8>(v15495)
  t648 = extract<63:56>(v15797)
  t649 = extract<55:48>(v15797)
  t650 = extract<47:40>(v15797)
  t651 = extract<39:32>(v15797)
  t652 = extract<31:24>(v15797)
  t653 = extract<23:16>(v15797)
  t654 = extract<15:8>(v15797)
  t655 = extract<63:56>(v15903)
  t656 = extract<55:48>(v15903)
  t657 = extract<47:40>(v15903)
  t658 = extract<39:32>(v15903)
  t659 = extract<31:24>(v15903)
  t660 = extract<23:16>(v15903)
  t661 = extract<15:8>(v15903)
  t662 = extract<63:56>(v16321)
  t663 = extract<55:48>(v16321)
  t664 = extract<47:40>(v16321)
  t665 = extract<39:32>(v16321)
  t666 = extract<31:24>(v16321)
  t667 = extract<23:16>(v16321)
  t668 = extract<15:8>(v16321)
  t669 = extract<63:56>(v16348)
  t670 = extract<55:48>(v16348)
  t671 = extract<47:40>(v16348)
  t672 = extract<39:32>(v16348)
  t673 = extract<31:24>(v16348)
  t674 = extract<23:16>(v16348)
  t675 = extract<15:8>(v16348)
  t676 = extract<63:56>(v16363)
  t677 = extract<55:48>(v16363)
  t678 = extract<47:40>(v16363)
  t679 = extract<39:32>(v16363)
  t680 = extract<31:24>(v16363)
  t681 = extract<23:16>(v16363)
  t682 = extract<15:8>(v16363)
  t683 = extract<63:56>(v16481)
  t684 = extract<55:48>(v16481)
  t685 = extract<47:40>(v16481)
  t686 = extract<39:32>(v16481)
  t687 = extract<31:24>(v16481)
  t688 = extract<23:16>(v16481)
  t689 = extract<15:8>(v16481)
  t690 = extract<63:56>(v16514)
  t691 = extract<55:48>(v16514)
  t692 = extract<47:40>(v16514)
  t693 = extract<39:32>(v16514)
  t694 = extract<31:24>(v16514)
  t695 = extract<23:16>(v16514)
  t696 = extract<15:8>(v16514)
  t697 = extract<63:56>(v16555)
  t698 = extract<55:48>(v16555)
  t699 = extract<47:40>(v16555)
  t700 = extract<39:32>(v16555)
  t701 = extract<31:24>(v16555)
  t702 = extract<23:16>(v16555)
  t703 = extract<15:8>(v16555)
  t704 = extract<63:56>(v19042)
  t705 = extract<55:48>(v19042)
  t706 = extract<47:40>(v19042)
  t707 = extract<39:32>(v19042)
  t708 = extract<31:24>(v19042)
  t709 = extract<23:16>(v19042)
  t710 = extract<15:8>(v19042)
  t711 = extract<63:56>(v19407)
  t712 = extract<55:48>(v19407)
  t713 = extract<47:40>(v19407)
  t714 = extract<39:32>(v19407)
  t715 = extract<31:24>(v19407)
  t716 = extract<23:16>(v19407)
  t717 = extract<15:8>(v19407)
  t718 = extract<63:56>(v19444)
  t719 = extract<55:48>(v19444)
  t720 = extract<47:40>(v19444)
  t721 = extract<39:32>(v19444)
  t722 = extract<31:24>(v19444)
  t723 = extract<23:16>(v19444)
  t724 = extract<15:8>(v19444)
  t725 = extract<63:56>(v19739)
  t726 = extract<55:48>(v19739)
  t727 = extract<47:40>(v19739)
  t728 = extract<39:32>(v19739)
  t729 = extract<31:24>(v19739)
  t730 = extract<23:16>(v19739)
  t731 = extract<15:8>(v19739)
  t732 = extract<63:56>(v19369)
  t733 = extract<55:48>(v19369)
  t734 = extract<47:40>(v19369)
  t735 = extract<39:32>(v19369)
  t736 = extract<31:24>(v19369)
  t737 = extract<23:16>(v19369)
  t738 = extract<15:8>(v19369)
  t739 = extract<63:56>(v20004)
  t740 = extract<55:48>(v20004)
  t741 = extract<47:40>(v20004)
  t742 = extract<39:32>(v20004)
  t743 = extract<31:24>(v20004)
  t744 = extract<23:16>(v20004)
  t745 = extract<15:8>(v20004)
  t746 = extract<63:56>(v20023)
  t747 = extract<55:48>(v20023)
  t748 = extract<47:40>(v20023)
  t749 = extract<39:32>(v20023)
  t750 = extract<31:24>(v20023)
  t751 = extract<23:16>(v20023)
  t752 = extract<15:8>(v20023)
  t753 = extract<63:56>(v20072)
  t754 = extract<55:48>(v20072)
  t755 = extract<47:40>(v20072)
  t756 = extract<39:32>(v20072)
  t757 = extract<31:24>(v20072)
  t758 = extract<23:16>(v20072)
  t759 = extract<15:8>(v20072)
  t760 = extract<63:56>(v20087)
  t761 = extract<55:48>(v20087)
  t762 = extract<47:40>(v20087)
  t763 = extract<39:32>(v20087)
  t764 = extract<31:24>(v20087)
  t765 = extract<23:16>(v20087)
  t766 = extract<15:8>(v20087)
  t767 = extract<63:56>(v20144)
  t768 = extract<55:48>(v20144)
  t769 = extract<47:40>(v20144)
  t770 = extract<39:32>(v20144)
  t771 = extract<31:24>(v20144)
  t772 = extract<23:16>(v20144)
  t773 = extract<15:8>(v20144)
  t774 = extract<63:56>(v20478)
  t775 = extract<55:48>(v20478)
  t776 = extract<47:40>(v20478)
  t777 = extract<39:32>(v20478)
  t778 = extract<31:24>(v20478)
  t779 = extract<23:16>(v20478)
  t780 = extract<15:8>(v20478)
  t781 = extract<63:56>(v20545)
  t782 = extract<55:48>(v20545)
  t783 = extract<47:40>(v20545)
  t784 = extract<39:32>(v20545)
  t785 = extract<31:24>(v20545)
  t786 = extract<23:16>(v20545)
  t787 = extract<15:8>(v20545)
  t788 = extract<63:56>(v20792)
  t789 = extract<55:48>(v20792)
  t790 = extract<47:40>(v20792)
  t791 = extract<39:32>(v20792)
  t792 = extract<31:24>(v20792)
  t793 = extract<23:16>(v20792)
  t794 = extract<15:8>(v20792)
  t795 = extract<63:56>(v20847)
  t796 = extract<55:48>(v20847)
  t797 = extract<47:40>(v20847)
  t798 = extract<39:32>(v20847)
  t799 = extract<31:24>(v20847)
  t800 = extract<23:16>(v20847)
  t801 = extract<15:8>(v20847)
  t802 = extract<63:56>(v20956)
  t803 = extract<55:48>(v20956)
  t804 = extract<47:40>(v20956)
  t805 = extract<39:32>(v20956)
  t806 = extract<31:24>(v20956)
  t807 = extract<23:16>(v20956)
  t808 = extract<15:8>(v20956)
  t809 = extract<63:56>(v20983)
  t810 = extract<55:48>(v20983)
  t811 = extract<47:40>(v20983)
  t812 = extract<39:32>(v20983)
  t813 = extract<31:24>(v20983)
  t814 = extract<23:16>(v20983)
  t815 = extract<15:8>(v20983)
  t816 = (v21011 - v21054)
  t817 = (v21011 - v21075)
  t818 = (v21011 - v21105)
  t819 = ((v21109 == 1) ? 0x1 : 0x0)
  t820 = extract<63:56>(v21138)
  t821 = extract<55:48>(v21138)
  t822 = extract<47:40>(v21138)
  t823 = extract<39:32>(v21138)
  t824 = extract<31:24>(v21138)
  t825 = extract<23:16>(v21138)
  t826 = extract<15:8>(v21138)
  t827 = (((v21109 == 1) ? 0x1 : 0x0) | (((~(v21065) & ~(v21069)) == 1) ? 0x1 : 0x0))
  t828 = zext<?>(v21157)
  t829 = extract<63:56>(v21167)
  t830 = extract<55:48>(v21167)
  t831 = extract<47:40>(v21167)
  t832 = extract<39:32>(v21167)
  t833 = extract<31:24>(v21167)
  t834 = extract<23:16>(v21167)
  t835 = extract<15:8>(v21167)
  t836 = extract<63:56>(v21193)
  t837 = extract<55:48>(v21193)
  t838 = extract<47:40>(v21193)
  t839 = extract<39:32>(v21193)
  t840 = extract<31:24>(v21193)
  t841 = extract<23:16>(v21193)
  t842 = extract<15:8>(v21193)
  t843 = extract<63:56>(v21206)
  t844 = extract<55:48>(v21206)
  t845 = extract<47:40>(v21206)
  t846 = extract<39:32>(v21206)
  t847 = extract<31:24>(v21206)
  t848 = extract<23:16>(v21206)
  t849 = extract<15:8>(v21206)
  t850 = extract<63:56>(v21219)
  t851 = extract<55:48>(v21219)
  t852 = extract<47:40>(v21219)
  t853 = extract<39:32>(v21219)
  t854 = extract<31:24>(v21219)
  t855 = extract<23:16>(v21219)
  t856 = extract<15:8>(v21219)
  t857 = extract<63:56>(v21245)
  t858 = extract<55:48>(v21245)
  t859 = extract<47:40>(v21245)
  t860 = extract<39:32>(v21245)
  t861 = extract<31:24>(v21245)
  t862 = extract<23:16>(v21245)
  t863 = extract<15:8>(v21245)
  t864 = extract<63:56>(v21271)
  t865 = extract<55:48>(v21271)
  t866 = extract<47:40>(v21271)
  t867 = extract<39:32>(v21271)
  t868 = extract<31:24>(v21271)
  t869 = extract<23:16>(v21271)
  t870 = extract<15:8>(v21271)
  t871 = extract<63:56>(v21297)
  t872 = extract<55:48>(v21297)
  t873 = extract<47:40>(v21297)
  t874 = extract<39:32>(v21297)
  t875 = extract<31:24>(v21297)
  t876 = extract<23:16>(v21297)
  t877 = extract<15:8>(v21297)
  t878 = extract<63:56>(v21338)
  t879 = extract<55:48>(v21338)
  t880 = extract<47:40>(v21338)
  t881 = extract<39:32>(v21338)
  t882 = extract<31:24>(v21338)
  t883 = extract<23:16>(v21338)
  t884 = extract<15:8>(v21338)
  t885 = extract<63:56>(v21430)
  t886 = extract<55:48>(v21430)
  t887 = extract<47:40>(v21430)
  t888 = extract<39:32>(v21430)
  t889 = extract<31:24>(v21430)
  t890 = extract<23:16>(v21430)
  t891 = extract<15:8>(v21430)
  t892 = extract<63:56>(v21511)
  t893 = extract<55:48>(v21511)
  t894 = extract<47:40>(v21511)
  t895 = extract<39:32>(v21511)
  t896 = extract<31:24>(v21511)
  t897 = extract<23:16>(v21511)
  t898 = extract<15:8>(v21511)
  t899 = extract<63:56>(v21165)
  t900 = extract<55:48>(v21165)
  t901 = extract<47:40>(v21165)
  t902 = extract<39:32>(v21165)
  t903 = extract<31:24>(v21158)
  t904 = extract<23:16>(v21158)
  t905 = extract<15:8>(v21158)
  t906 = extract<63:56>(v21644)
  t907 = extract<55:48>(v21644)
  t908 = extract<47:40>(v21644)
  t909 = extract<39:32>(v21644)
  t910 = extract<31:24>(v21644)
  t911 = extract<23:16>(v21644)
  t912 = extract<15:8>(v21644)
  t913 = (v21011 - v21695)
  t914 = (v21011 - v21709)
  t915 = extract<63:56>(v21864)
  t916 = extract<55:48>(v21864)
  t917 = extract<47:40>(v21864)
  t918 = extract<39:32>(v21864)
  t919 = extract<31:24>(v21864)
  t920 = extract<23:16>(v21864)
  t921 = extract<15:8>(v21864)
  t922 = extract<63:56>(v21945)
  t923 = extract<55:48>(v21945)
  t924 = extract<47:40>(v21945)
  t925 = extract<39:32>(v21945)
  t926 = extract<31:24>(v21945)
  t927 = extract<23:16>(v21945)
  t928 = extract<15:8>(v21945)
  t929 = concat(v21668, v21669, v21670, v21671, v21672, v21673, v21674, v21675, v21956, v21957, v21958, v21959, v21960, v21961, v21962, v21963)
  t930 = extract<63:56>(v22176)
  t931 = extract<55:48>(v22176)
  t932 = extract<47:40>(v22176)
  t933 = extract<39:32>(v22176)
  t934 = extract<31:24>(v22176)
  t935 = extract<23:16>(v22176)
  t936 = extract<15:8>(v22176)
  t937 = extract<63:56>(v22193)
  t938 = extract<55:48>(v22193)
  t939 = extract<47:40>(v22193)
  t940 = extract<39:32>(v22193)
  t941 = extract<31:24>(v22193)
  t942 = extract<23:16>(v22193)
  t943 = extract<15:8>(v22193)
  t944 = extract<63:56>(v22210)
  t945 = extract<55:48>(v22210)
  t946 = extract<47:40>(v22210)
  t947 = extract<39:32>(v22210)
  t948 = extract<31:24>(v22210)
  t949 = extract<23:16>(v22210)
  t950 = extract<15:8>(v22210)
  t951 = extract<63:56>(v22227)
  t952 = extract<55:48>(v22227)
  t953 = extract<47:40>(v22227)
  t954 = extract<39:32>(v22227)
  t955 = extract<31:24>(v22227)
  t956 = extract<23:16>(v22227)
  t957 = extract<15:8>(v22227)
  t958 = extract<63:56>(v22244)
  t959 = extract<55:48>(v22244)
  t960 = extract<47:40>(v22244)
  t961 = extract<39:32>(v22244)
  t962 = extract<31:24>(v22244)
  t963 = extract<23:16>(v22244)
  t964 = extract<15:8>(v22244)
  t965 = extract<63:56>(v22272)
  t966 = extract<55:48>(v22272)
  t967 = extract<47:40>(v22272)
  t968 = extract<39:32>(v22272)
  t969 = extract<31:24>(v22272)
  t970 = extract<23:16>(v22272)
  t971 = extract<15:8>(v22272)
  t972 = extract<63:56>(v22424)
  t973 = extract<55:48>(v22424)
  t974 = extract<47:40>(v22424)
  t975 = extract<39:32>(v22424)
  t976 = extract<31:24>(v22424)
  t977 = extract<23:16>(v22424)
  t978 = extract<15:8>(v22424)
  t979 = (((v21699 == 1) ? 0x1 : 0x0) | (((~(v21086) & ~(v21090)) == 1) ? 0x1 : 0x0))
  t980 = zext<?>(v22473)
  t981 = extract<31:0>(v21011)
  t982 = (v22523 ^ 0xa4af0732)
  t983 = (v22526 + 0x7f02bda)
  t984 = (v22534 * extract<31:0>(v21297))
  t985 = (v22543 & 0x7ffff)
  t986 = (v22543 >> 0x13)
  t987 = (extract<31:0>(v22624) << 0x13)
  t988 = (v22632 | v22562)
  t989 = (v22898 - v22905)
  t990 = (extract<31:0>(v22922) & extract<31:0>(v22847))
  t991 = extract<63:56>(v22970)
  t992 = extract<55:48>(v22970)
  t993 = extract<47:40>(v22970)
  t994 = extract<39:32>(v22970)
  t995 = extract<31:24>(v22970)
  t996 = extract<23:16>(v22970)
  t997 = extract<15:8>(v22970)
  t998 = extract<63:56>(v23051)
  t999 = extract<55:48>(v23051)
  t1000 = extract<47:40>(v23051)
  t1001 = extract<39:32>(v23051)
  t1002 = extract<31:24>(v23051)
  t1003 = extract<23:16>(v23051)
  t1004 = extract<15:8>(v23051)
  t1005 = (0x1 | v22924)
  t1006 = extract<63:56>(v23577)
  t1007 = extract<55:48>(v23577)
  t1008 = extract<47:40>(v23577)
  t1009 = extract<39:32>(v23577)
  t1010 = extract<31:24>(v23577)
  t1011 = extract<23:16>(v23577)
  t1012 = extract<15:8>(v23577)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18093fa46: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dd6431: mov rbp, rsp
    rbp = v2770;

    // 0x180dd643b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180dd6446: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180dd644f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180dd6458: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180dd6464: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180dd646d: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180dd6475: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180dd649d: mov rdx, rsi
    rdx = v2887;

    // 0x180dd64ae: mov rcx, r8
    rcx = v2904;

    // 0x180dd64c1: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180dd64d7: add rax, rsi
    rax = v2949;

    // 0x180dd64da: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180dd64e9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180dd64f8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180dd6516: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180dd6525: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180dd654c: mov rsi, rdx
    rsi = v3045;

    // 0x180dd654f: xor rsi, rax
    rsi = v3047;

    // 0x180dd6556: mov rcx, rsi
    rcx = v3058;

    // 0x180dd655d: mov rdi, rsi
    rdi = v3058;

    // 0x180dd6578: mov rsi, rdx
    rsi = v3045;

    // 0x180dd657b: mov r9, rdx
    r9 = v3045;

    // 0x180dd657e: xor r9, rax
    r9 = v3098;

    // 0x180dd6585: mov rcx, r9
    rcx = v3111;

    // 0x180dd658c: mov rdx, r9
    rdx = v3111;

    // 0x180dd65aa: mov r9, rsi
    r9 = v3100;

    // 0x180dd65ad: mov r15, rsi
    r15 = v3100;

    // 0x180dd65b4: xor r9, rax
    r9 = v3158;

    // 0x180dd65bb: mov rcx, r9
    rcx = v3182;

    // 0x180dd65c2: mov r10, r9
    r10 = v3182;

    // 0x180dd65c9: shr r10, cl
    r10 = v3197;

    // 0x180dd6608: mov rsi, rbx
    rsi = v2857;

    // 0x180dd661d: or r14, rcx
    r14 = v3213;

    // 0x180dd662d: xor r15, r14
    r15 = v3305;

    // 0x180dd6634: mov rcx, r15
    rcx = v3314;

    // 0x180dd6642: mov r12, r15
    r12 = v3314;

    // 0x180dd6674: imul rcx, rdx
    rcx = v3393;

    // 0x180dd667f: mov rbx, rsi
    rbx = v3269;

    // 0x180dd668c: mov r9, qword ptr [rbp - 8]
    r9 = v2887;

    // 0x180dd6694: add r10, r11
    r10 = v3447;

    // 0x180dd66b6: mov r8, rdi
    r8 = v3271;

    // 0x180dd66c9: imul r10, rdx
    r10 = v3505;

    // 0x180dd66f7: add rcx, r11
    rcx = v3560;

    // 0x180dd6712: mov r11, rdx
    r11 = v3582;

    // 0x180dd6715: xor r11, r10
    r11 = v3584;

    // 0x180dd671c: mov rcx, r11
    rcx = v3595;

    // 0x180dd6723: mov r8, r11
    r8 = v3595;

    // 0x180dd673a: mov r14, rdx
    r14 = v3582;

    // 0x180dd673d: xor r14, rbx
    r14 = v3631;

    // 0x180dd6744: mov rcx, r14
    rcx = v3642;

    // 0x180dd674b: mov r11, r14
    r11 = v3642;

    // 0x180dd6763: mov r10, rdx
    r10 = v3582;

    // 0x180dd6766: xor r10, rax
    r10 = v3158;

    // 0x180dd676d: mov rcx, r10
    rcx = v3702;

    // 0x180dd6774: mov rbx, r10
    rbx = v3702;

    // 0x180dd677b: shr rbx, cl
    rbx = v3717;

    // 0x180dd67af: mov r11, rdx
    r11 = v3582;

    // 0x180dd67b2: xor r11, r10
    r11 = v3774;

    // 0x180dd67b9: mov rcx, r11
    rcx = v3785;

    // 0x180dd67c0: mov rbx, r11
    rbx = v3785;

    // 0x180dd67c7: shr rbx, cl
    rbx = v3800;

    // 0x180dd67e5: mov r8, rsi
    r8 = v3471;

    // 0x180dd67f2: mov r9, qword ptr [rbp - 0x88]
    r9 = v2965;

    // 0x180dd67f9: sub r9, rsi
    r9 = v3873;

    // 0x180dd6802: mov rcx, rdx
    rcx = v3582;

    // 0x180dd6809: mov r8, rdx
    r8 = v3582;

    // 0x180dd6829: sub r10, rdx
    r10 = v3931;

    // 0x180dd6844: mov r11, rdx
    r11 = v3582;

    // 0x180dd6865: imul r9, rax
    r9 = v3875;

    // 0x180dd6870: mov rax, qword ptr [rbp - 0x10]
    rax = v3100;

    // 0x180dd6874: mov rcx, rax
    rcx = v4085;

    // 0x180dd687b: mov rsi, rcx
    rsi = v4089;

    // 0x180dd6882: mov r8, rax
    r8 = v4085;

    // 0x180dd6899: add rcx, rax
    rcx = v4129;

    // 0x180dd68b1: mov rcx, rax
    rcx = v4085;

    // 0x180dd68c9: mov r15, rcx
    r15 = v4178;

    // 0x180dd68cc: mov rsi, rcx
    rsi = v4178;

    // 0x180dd68cf: xor r15, r14
    r15 = v4203;

    // 0x180dd68d6: mov rcx, r15
    rcx = v4216;

    // 0x180dd68dd: mov r8, r15
    r8 = v4216;

    // 0x180dd68fb: mov r14, rsi
    r14 = v4207;

    // 0x180dd68fe: xor r14, r10
    r14 = v4263;

    // 0x180dd6905: mov rcx, r14
    rcx = v4274;

    // 0x180dd690c: mov r15, r14
    r15 = v4274;

    // 0x180dd6937: mov r12, rsi
    r12 = v4207;

    // 0x180dd693a: xor r12, r15
    r12 = v4330;

    // 0x180dd6941: mov rcx, r12
    rcx = v4341;

    // 0x180dd6948: mov r14, r12
    r14 = v4341;

    // 0x180dd6966: mov r12, rsi
    r12 = v4207;

    // 0x180dd6969: xor r12, r15
    r12 = v4388;

    // 0x180dd6970: mov rcx, r12
    rcx = v4399;

    // 0x180dd6977: mov r13, r12
    r13 = v4399;

    // 0x180dd69c9: or rcx, qword ptr [rbp - 0x38]
    rcx = v3386;

    // 0x180dd69cd: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3854;

    // 0x180dd69d4: sub r15, r9
    r15 = t1;

    // 0x180dd69de: lea r8, [r15 + rax]
    r8 = t2;

    // 0x180dd69e2: imul r8, rcx
    r8 = v4560;

    // 0x180dd6a0e: mov r12, rdx
    r12 = v3582;

    // 0x180dd6a11: xor r12, r10
    r12 = v4593;

    // 0x180dd6a18: mov rcx, r12
    rcx = v4604;

    // 0x180dd6a1f: mov rdi, r12
    rdi = v4604;

    // 0x180dd6a36: mov rax, rdx
    rax = v3582;

    // 0x180dd6a39: xor rax, r13
    rax = v4640;

    // 0x180dd6a40: mov rcx, rax
    rcx = v4651;

    // 0x180dd6a47: mov r12, rax
    r12 = v4651;

    // 0x180dd6a69: mov r10, rdx
    r10 = v3582;

    // 0x180dd6a6c: xor r10, rax
    r10 = v4702;

    // 0x180dd6a73: mov rcx, r10
    rcx = v4713;

    // 0x180dd6a7a: mov r13, r10
    r13 = v4713;

    // 0x180dd6ab5: mov r12, rdx
    r12 = v3582;

    // 0x180dd6ab8: xor r12, r10
    r12 = v4785;

    // 0x180dd6abf: mov rcx, r12
    rcx = v4796;

    // 0x180dd6ac6: mov r13, r12
    r13 = v4796;

    // 0x180dd6aee: mov rdi, rdx
    rdi = v3582;

    // 0x180dd6af1: mov rax, rdx
    rax = v3582;

    // 0x180dd6af8: mov r9, rax
    r9 = v4865;

    // 0x180dd6b02: mov rax, rdx
    rax = v3582;

    // 0x180dd6b09: mov rcx, rax
    rcx = v4887;

    // 0x180dd6b7d: mov r12, qword ptr [rbp - 0x28]
    r12 = v3269;

    // 0x180dd6b84: add rbx, r15
    rbx = t3;

    // 0x180dd6b9b: imul r14, rax
    r14 = v4585;

    // 0x180dd6bac: sub rbx, r8
    rbx = t4;

    // 0x180dd6baf: add rax, rbx
    rax = t5;

    // 0x180dd6bb7: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4070;

    // 0x180dd6bbe: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3471;

    // 0x180dd6bc2: lea rdx, [rcx + rsi]
    rdx = v5213;

    // 0x180dd6bc6: add r8, rdx
    r8 = t6;

    // 0x180dd6bd4: mov rax, rcx
    rax = v5215;

    // 0x180dd6bd7: mov r8, rcx
    r8 = v5215;

    // 0x180dd6bde: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2965;

    // 0x180dd6be5: shr rcx, 0x2a
    rcx = t7;

    // 0x180dd6be9: sub ecx, eax
    rcx = t8;

    // 0x180dd6beb: imul ecx, dword ptr [rbp - 0x18]
    rcx = t8;

    // 0x180dd6bf9: and rdx, r9
    rdx = t9;

    // 0x180dd6bfc: add r8, rsi
    r8 = v5213;

    // 0x180dd6bff: add r8, 8
    r8 = t10;

    // 0x180dd6c03: and r8, r9
    r8 = t11;

    // 0x180dd6c09: adc ecx, eax
    rcx = t12;

    // 0x180dd6c0b: shl rcx, 0x2a
    rcx = t13;

    // 0x180dd6c0f: or rcx, r8
    rcx = t14;

    // 0x180dd6c23: sub rax, rcx
    rax = t15;

    // 0x180dd6c30: add r8, rax
    r8 = t16;

    // 0x180dd6c38: add r8, rcx
    r8 = v5329;

    // 0x180dd6c42: sub r14, r8
    r14 = t17;

    // 0x180dd6c45: imul r14, qword ptr [rbp - 0x38]
    r14 = v5385;

    // 0x180dd6c5c: mov rsi, r10
    rsi = v5238;

    // 0x180dd6c5f: mov r9, r10
    r9 = v5238;

    // 0x180dd6c82: mov r11, r10
    r11 = v5462;

    // 0x180dd6c8c: mov r11, r9
    r11 = v5412;

    // 0x180dd6cd4: mov rbx, rdi
    rbx = v4861;

    // 0x180dd6cd7: xor rbx, r10
    rbx = v5575;

    // 0x180dd6cde: mov rcx, rbx
    rcx = v5586;

    // 0x180dd6ce5: mov r11, rbx
    r11 = v5586;

    // 0x180dd6cf9: mov r12, rdi
    r12 = v4861;

    // 0x180dd6cfc: xor r12, r15
    r12 = v5615;

    // 0x180dd6d03: mov rcx, r12
    rcx = v5626;

    // 0x180dd6d0a: mov rdx, r12
    rdx = v5626;

    // 0x180dd6d3c: mov rbx, rdi
    rbx = v4861;

    // 0x180dd6d3f: xor rbx, r11
    rbx = v5693;

    // 0x180dd6d46: mov rcx, rbx
    rcx = v5704;

    // 0x180dd6d4d: mov r15, rbx
    r15 = v5704;

    // 0x180dd6d78: mov r15, rdi
    r15 = v4861;

    // 0x180dd6d7b: xor r15, rbx
    r15 = v5760;

    // 0x180dd6d82: mov rcx, r15
    rcx = v5771;

    // 0x180dd6d89: mov r12, r15
    r12 = v5771;

    // 0x180dd6d90: shr r12, cl
    r12 = v5786;

    // 0x180dd6e0f: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4887;

    // 0x180dd6e5f: imul rcx, r15
    rcx = v5836;

    // 0x180dd6e63: sub rax, r8
    rax = t18;

    // 0x180dd6e66: add rax, rcx
    rax = t19;

    // 0x180dd6e73: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3471;

    // 0x180dd6e77: mov rdi, rsi
    rdi = v6141;

    // 0x180dd6e7a: xor rdi, r9
    rdi = v6139;

    // 0x180dd6e81: mov rcx, rdi
    rcx = v6152;

    // 0x180dd6e88: mov rdx, rdi
    rdx = v6152;

    // 0x180dd6e9f: mov rbx, rsi
    rbx = v6141;

    // 0x180dd6ea2: xor rbx, r10
    rbx = v6188;

    // 0x180dd6ea9: mov rcx, rbx
    rcx = v6199;

    // 0x180dd6eb0: mov rdi, rbx
    rdi = v6199;

    // 0x180dd6ed2: mov r10, rsi
    r10 = v6141;

    // 0x180dd6ed5: xor r10, r9
    r10 = v6250;

    // 0x180dd6edc: mov rcx, r10
    rcx = v6261;

    // 0x180dd6ee3: mov rbx, r10
    rbx = v6261;

    // 0x180dd6f11: sub rax, r14
    rax = t20;

    // 0x180dd6f23: mov r13, qword ptr [rbp - 0x30]
    r13 = v4528;

    // 0x180dd6f3d: mov r10, rsi
    r10 = v6141;

    // 0x180dd6f40: xor r10, r9
    r10 = v6362;

    // 0x180dd6f47: mov rcx, r10
    rcx = v6373;

    // 0x180dd6f4e: mov r15, r10
    r15 = v6373;

    // 0x180dd6f71: lea rcx, [r8 + r14]
    rcx = t21;

    // 0x180dd6f7c: mov r9, rdx
    r9 = v6441;

    // 0x180dd6f89: mov r8, rsi
    r8 = v6141;

    // 0x180dd6f8c: xor r8, rax
    r8 = v6445;

    // 0x180dd6f93: mov rcx, r8
    rcx = v6456;

    // 0x180dd6f9a: mov rdx, r8
    rdx = v6456;

    // 0x180dd6fa7: mov r11, r9
    r11 = v6485;

    // 0x180dd6fb8: mov r10, rdx
    r10 = v6516;

    // 0x180dd6fcc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3100;

    // 0x180dd6fd0: xor rdi, rax
    rdi = v6536;

    // 0x180dd6fd7: mov rcx, rdi
    rcx = v6547;

    // 0x180dd6fde: mov rdx, rdi
    rdx = v6547;

    // 0x180dd6ff3: mov rax, rdx
    rax = v6587;

    // 0x180dd7007: mov rdi, r12
    rdi = v6439;

    // 0x180dd700a: xor rdi, rsi
    rdi = v6607;

    // 0x180dd7011: mov rcx, rdi
    rcx = v6618;

    // 0x180dd7018: mov rdx, rdi
    rdx = v6618;

    // 0x180dd702f: mov r9, r12
    r9 = v6439;

    // 0x180dd7032: xor r9, r8
    r9 = v6654;

    // 0x180dd7039: mov rcx, r9
    rcx = v6665;

    // 0x180dd7040: mov rdi, r9
    rdi = v6665;

    // 0x180dd7062: mov r8, r12
    r8 = v6439;

    // 0x180dd7065: xor r8, rsi
    r8 = v6716;

    // 0x180dd706c: mov rcx, r8
    rcx = v6727;

    // 0x180dd7073: mov r9, r8
    r9 = v6727;

    // 0x180dd70c6: add rsi, rdi
    rsi = v6819;

    // 0x180dd70d0: sub rdi, rsi
    rdi = v6815;

    // 0x180dd70e1: add r11, rdi
    r11 = v6841;

    // 0x180dd70e9: mov rax, qword ptr [rbp - 0x60]
    rax = v2859;

    // 0x180dd70ed: mov r15, qword ptr [rbp - 8]
    r15 = v2887;

    // 0x180dd70fb: sub rdi, r11
    rdi = v6841;

    // 0x180dd7108: lea r14, [rdi + rbx]
    r14 = v6895;

    // 0x180dd7121: mov rax, r12
    rax = v6439;

    // 0x180dd7124: mov r9, r12
    r9 = v6439;

    // 0x180dd712b: xor rax, r10
    rax = v6912;

    // 0x180dd7132: mov rcx, rax
    rcx = v6936;

    // 0x180dd7139: mov r12, rax
    r12 = v6936;

    // 0x180dd7178: xor r9, rax
    r9 = v7013;

    // 0x180dd717f: mov rcx, r9
    rcx = v7022;

    // 0x180dd7186: mov r10, r9
    r10 = v7022;

    // 0x180dd719a: add r10, rdi
    r10 = v7062;

    // 0x180dd719d: sub r10, r14
    r10 = v7069;

    // 0x180dd71b4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5166;

    // 0x180dd71ca: sub rdi, r14
    rdi = v6887;

    // 0x180dd71cd: sub rdi, rax
    rdi = v7130;

    // 0x180dd71d0: add rbx, rdi
    rbx = v6895;

    // 0x180dd71d7: mov r15, rcx
    r15 = v7128;

    // 0x180dd71da: sub rdi, rbx
    rdi = v7138;

    // 0x180dd71e7: add rcx, rdi
    rcx = v7168;

    // 0x180dd71ea: add r13, qword ptr [rbp - 0xf0]
    r13 = v2792;

    // 0x180dd71f1: add r13, rsi
    r13 = v7178;

    // 0x180dd71f4: add r13, r11
    r13 = v7186;

    // 0x180dd71f7: add r13, r14
    r13 = v7194;

    // 0x180dd71fa: add r13, rax
    r13 = v7202;

    // 0x180dd71fd: add r13, rbx
    r13 = v7210;

    // 0x180dd7214: mov rbx, rdx
    rbx = v7236;

    // 0x180dd721b: add rax, rcx
    rax = v7228;

    // 0x180dd722f: mov rax, qword ptr [rbp - 0x10]
    rax = v3100;

    // 0x180dd7233: mov rcx, rax
    rcx = v7276;

    // 0x180dd723a: mov r8, qword ptr [rbp - 0x30]
    r8 = v4528;

    // 0x180dd7242: mov r9, rax
    r9 = v7276;

    // 0x180dd7257: add rax, rcx
    rax = v7280;

    // 0x180dd7262: mov rcx, r9
    rcx = v7290;

    // 0x180dd7273: mov r10, rcx
    r10 = v7314;

    // 0x180dd7276: mov r11, rcx
    r11 = v7314;

    // 0x180dd7279: xor r10, r9
    r10 = v7320;

    // 0x180dd7280: mov rcx, r10
    rcx = v7333;

    // 0x180dd7287: mov r8, r10
    r8 = v7333;

    // 0x180dd7291: add rsi, rdi
    rsi = v7316;

    // 0x180dd72a5: mov r9, r11
    r9 = v7324;

    // 0x180dd72a8: xor r9, rdi
    r9 = v7381;

    // 0x180dd72af: mov rcx, r9
    rcx = v7392;

    // 0x180dd72b6: mov r10, r9
    r10 = v7392;

    // 0x180dd72e2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2805;

    // 0x180dd72e6: add rdx, rsi
    rdx = v7463;

    // 0x180dd72e9: add rcx, rsi
    rcx = v7459;

    // 0x180dd72ec: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6485;

    // 0x180dd72f4: mov rsi, rdx
    rsi = v7465;

    // 0x180dd72f7: sub rcx, rdi
    rcx = v7473;

    // 0x180dd7307: sub rsi, rdi
    rsi = v7487;

    // 0x180dd730a: add rdi, rax
    rdi = v7300;

    // 0x180dd730d: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7499;

    // 0x180dd7312: sub rsi, rdx
    rsi = t22;

    // 0x180dd7315: add rdi, rdx
    rdi = v7523;

    // 0x180dd7318: or r12, qword ptr [rbp - 0xb0]
    r12 = v6869;

    // 0x180dd731f: mov r11, r15
    r11 = v7158;

    // 0x180dd7326: mov rax, r15
    rax = v7158;

    // 0x180dd7329: or rax, r12
    rax = v7543;

    // 0x180dd7330: mov rcx, rax
    rcx = v7565;

    // 0x180dd7333: or rcx, rbx
    rcx = v7242;

    // 0x180dd733e: add rdi, rsi
    rdi = v7535;

    // 0x180dd7348: mov r13, qword ptr [rbp - 0x40]
    r13 = v6439;

    // 0x180dd7389: mov r9, r8
    r9 = v7726;

    // 0x180dd7390: or rcx, r9
    rcx = v7736;

    // 0x180dd73d3: mov r14, qword ptr [rbp - 0x50]
    r14 = v2818;

    // 0x180dd73d7: sub rcx, r14
    rcx = t23;

    // 0x180dd73da: add rcx, r8
    rcx = v7859;

    // 0x180dd73e1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5238;

    // 0x180dd741e: mov r9, r8
    r9 = v7962;

    // 0x180dd7425: or r10, r9
    r10 = v7972;

    // 0x180dd7428: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5425;

    // 0x180dd7460: mov rsi, r14
    rsi = v7857;

    // 0x180dd7463: sub r10, r14
    r10 = t23;

    // 0x180dd7466: add r10, rdx
    r10 = v8088;

    // 0x180dd7469: sub r10, rcx
    r10 = v8096;

    // 0x180dd7470: add r10, rcx
    r10 = v7875;

    // 0x180dd7473: add rsi, r10
    rsi = v8086;

    // 0x180dd7479: mov r8, qword ptr [rbp - 8]
    r8 = v7236;

    // 0x180dd7481: add r10, rsi
    r10 = v8124;

    // 0x180dd7484: mov r9, r13
    r9 = v7626;

    // 0x180dd7487: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4861;

    // 0x180dd748b: sub r9, rsi
    r9 = v8154;

    // 0x180dd7493: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6485;

    // 0x180dd7497: or rcx, qword ptr [rbp - 0x38]
    rcx = v3386;

    // 0x180dd749f: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3903;

    // 0x180dd74a6: sub rdi, r9
    rdi = v8190;

    // 0x180dd74a9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2844;

    // 0x180dd74ad: add rdx, rdi
    rdx = v8200;

    // 0x180dd74b0: imul rcx, rdx
    rcx = v8202;

    // 0x180dd74b4: add rdi, qword ptr [rbp - 0xe8]
    rdi = v3017;

    // 0x180dd74bb: sub rdi, rcx
    rdi = t24;

    // 0x180dd74c2: sub rdx, rcx
    rdx = t25;

    // 0x180dd74c5: add r9, rsi
    r9 = v8156;

    // 0x180dd74c8: add r9, rcx
    r9 = v8210;

    // 0x180dd74cb: sub rdx, rdi
    rdx = v8234;

    // 0x180dd74ce: add r9, rdi
    r9 = v8250;

    // 0x180dd74d5: add r9, rdx
    r9 = v8266;

    // 0x180dd74d8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3100;

    // 0x180dd74ed: mov r12, rcx
    r12 = v8286;

    // 0x180dd74f3: sub r8, rcx
    r8 = v8290;

    // 0x180dd74f6: mov rax, r8
    rax = v8308;

    // 0x180dd7514: mov rdx, rcx
    rdx = v8335;

    // 0x180dd7517: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4089;

    // 0x180dd7555: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4180;

    // 0x180dd7580: mov r14, r15
    r14 = v8516;

    // 0x180dd758a: mov rcx, r14
    rcx = v8535;

    // 0x180dd7591: mov rsi, r14
    rsi = v8535;

    // 0x180dd7598: shr rsi, cl
    rsi = v8550;

    // 0x180dd75a5: mov rdx, r15
    rdx = v8516;

    // 0x180dd75af: mov rcx, rdx
    rcx = v8575;

    // 0x180dd75b6: mov rax, rdx
    rax = v8575;

    // 0x180dd75e8: mov rax, r15
    rax = v8516;

    // 0x180dd75ef: mov r11, r15
    r11 = v8516;

    // 0x180dd75f9: mov rcx, r11
    rcx = v8666;

    // 0x180dd7600: mov r13, r11
    r13 = v8666;

    // 0x180dd7632: mov rcx, rax
    rcx = v8731;

    // 0x180dd7639: mov r13, rax
    r13 = v8731;

    // 0x180dd7660: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x180dd7667: mov rax, qword ptr [rbp - 0xa8]
    rax = v7255;

    // 0x180dd7672: mov rax, qword ptr [rbp - 0xf8]
    rax = v7607;

    // 0x180dd7685: mov r10, r13
    r10 = v8801;

    // 0x180dd768f: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4180;

    // 0x180dd76a4: imul rax, rcx
    rax = v8884;

    // 0x180dd76a8: add r12, rax
    r12 = v8886;

    // 0x180dd76c3: mov r11, qword ptr [rbp - 0x70]
    r11 = v8488;

    // 0x180dd76d0: lea rax, [r8 + r12]
    rax = v8890;

    // 0x180dd76d8: lea rdx, [r8 + r12]
    rdx = v8890;

    // 0x180dd7704: or rdi, rax
    rdi = v8981;

    // 0x180dd7707: mov rax, qword ptr [rbp - 0x78]
    rax = v4861;

    // 0x180dd7717: mov r14, qword ptr [rbp - 0x30]
    r14 = v4528;

    // 0x180dd7727: mov r8, qword ptr [rbp - 0x150]
    r8 = v2932;

    // 0x180dd772e: sub r8, rdi
    r8 = t26;

    // 0x180dd7731: imul rax, r8
    rax = v9065;

    // 0x180dd7735: add rdi, rax
    rdi = t27;

    // 0x180dd7741: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4887;

    // 0x180dd774b: mov rsi, r11
    rsi = v9104;

    // 0x180dd7752: or r13, rsi
    r13 = v9036;

    // 0x180dd777b: or r13, rsi
    r13 = v9168;

    // 0x180dd777e: mov r11, qword ptr [rbp - 0x110]
    r11 = v5988;

    // 0x180dd7789: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5966;

    // 0x180dd7790: or rsi, r11
    rsi = v9191;

    // 0x180dd7796: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6024;

    // 0x180dd77a1: sub rsi, rdi
    rsi = t28;

    // 0x180dd77a4: add rsi, rdx
    rsi = v9216;

    // 0x180dd77a7: mov rdx, r13
    rdx = v9175;

    // 0x180dd77aa: sub rdx, rdi
    rdx = t29;

    // 0x180dd77b2: add rdi, rdx
    rdi = v9077;

    // 0x180dd77b5: sub rsi, rdx
    rsi = v9224;

    // 0x180dd77b8: add rdx, rax
    rdx = v9073;

    // 0x180dd77bb: mov rax, r8
    rax = v9065;

    // 0x180dd77be: sub rax, rdx
    rax = t30;

    // 0x180dd77c6: add rdi, rsi
    rdi = v9246;

    // 0x180dd77c9: sub rax, rsi
    rax = v9272;

    // 0x180dd77d1: add rax, rdi
    rax = v9284;

    // 0x180dd77e5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6439;

    // 0x180dd77e9: mov rdi, rdx
    rdi = v9325;

    // 0x180dd7813: mov r12, qword ptr [rbp - 0x88]
    r12 = v2965;

    // 0x180dd781a: add r12, rax
    r12 = v9352;

    // 0x180dd781d: add r11, rax
    r11 = v9342;

    // 0x180dd782a: mov r8, qword ptr [rbp - 0x60]
    r8 = v2859;

    // 0x180dd7831: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8516;

    // 0x180dd7845: imul rdx, rcx
    rdx = v9393;

    // 0x180dd7863: mov rcx, r10
    rcx = v9416;

    // 0x180dd7880: add rdx, rcx
    rdx = v9456;

    // 0x180dd78ab: sub r10, qword ptr [rbp - 0x58]
    r10 = v9416;

    // 0x180dd78b3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6794;

    // 0x180dd78c7: or r14, qword ptr [rbp - 0x28]
    r14 = v6485;

    // 0x180dd78cb: mov rcx, r14
    rcx = v9540;

    // 0x180dd78d2: sub r11, rcx
    r11 = v9362;

    // 0x180dd78e2: add rdi, rcx
    rdi = v9549;

    // 0x180dd78e5: sub r12, rcx
    r12 = v9354;

    // 0x180dd78e8: mov r9, qword ptr [rbp - 0x38]
    r9 = v3386;

    // 0x180dd78f0: add rdi, rsi
    rdi = v9589;

    // 0x180dd78f3: sub r12, rsi
    r12 = v9579;

    // 0x180dd78f9: mov r8, qword ptr [rbp - 0x68]
    r8 = v7585;

    // 0x180dd7907: mov r11, qword ptr [rbp - 0x40]
    r11 = v6439;

    // 0x180dd790e: add r12, rdi
    r12 = v9593;

    // 0x180dd7911: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x180dd791f: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2978;

    // 0x180dd7926: sub r11, rdi
    r11 = t31;

    // 0x180dd7929: mov r15, qword ptr [rbp - 0x98]
    r15 = v5238;

    // 0x180dd7930: mov rsi, r15
    rsi = v9672;

    // 0x180dd793b: sub rsi, rdi
    rsi = t31;

    // 0x180dd793e: sub rsi, r11
    rsi = v9687;

    // 0x180dd7946: add rsi, r11
    rsi = v9683;

    // 0x180dd7949: add rdi, rsi
    rdi = v9662;

    // 0x180dd7954: add rsi, rdi
    rsi = v9715;

    // 0x180dd795e: mov r12, rax
    r12 = v9649;

    // 0x180dd796b: mov rsi, r15
    rsi = v9672;

    // 0x180dd798a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7432;

    // 0x180dd7998: mov rdi, qword ptr [rbp - 0x160]
    rdi = v2991;

    // 0x180dd799f: add rdi, rcx
    rdi = v9785;

    // 0x180dd79a2: add r11, rcx
    r11 = v9781;

    // 0x180dd79a9: sub r11, r14
    r11 = v9795;

    // 0x180dd79b9: add rsi, r14
    rsi = v9803;

    // 0x180dd79bc: sub rdi, r14
    rdi = v9787;

    // 0x180dd79bf: mov r11, r9
    r11 = v9587;

    // 0x180dd79c2: imul rcx, r9
    rcx = v9817;

    // 0x180dd79c6: add rsi, rcx
    rsi = v9843;

    // 0x180dd79c9: sub rdi, rcx
    rdi = t32;

    // 0x180dd79cc: mov rax, r8
    rax = v9611;

    // 0x180dd79d3: add rdi, rsi
    rdi = v9847;

    // 0x180dd79de: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3854;

    // 0x180dd79e5: sub r14, r10
    r14 = v9888;

    // 0x180dd79e8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3471;

    // 0x180dd79ec: add r10, rcx
    r10 = v9898;

    // 0x180dd79fd: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4070;

    // 0x180dd7a04: imul rsi, rdi
    rsi = t33;

    // 0x180dd7a08: add rsi, rcx
    rsi = v9916;

    // 0x180dd7a0b: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3004;

    // 0x180dd7a12: lea rcx, [rsi + rdi]
    rcx = t34;

    // 0x180dd7a16: mov r8, rsi
    r8 = v9920;

    // 0x180dd7a27: add rdi, r8
    rdi = t35;

    // 0x180dd7a2a: mov r8, qword ptr [rbp - 0x148]
    r8 = v5217;

    // 0x180dd7a35: imul r8, rsi
    r8 = t36;

    // 0x180dd7a39: sub rcx, rbx
    rcx = v9930;

    // 0x180dd7a3c: sub rdi, rbx
    rdi = v9940;

    // 0x180dd7a3f: add r8, rbx
    r8 = v9954;

    // 0x180dd7a42: mov rsi, rcx
    rsi = v9958;

    // 0x180dd7a45: mov r9, qword ptr [rbp - 0x28]
    r9 = v6485;

    // 0x180dd7a4d: sub rdi, rsi
    rdi = v9966;

    // 0x180dd7a50: sub rcx, rsi
    rcx = v9958;

    // 0x180dd7a53: add r8, rsi
    r8 = v9974;

    // 0x180dd7a56: imul rdi, r11
    rdi = v9990;

    // 0x180dd7a5a: sub rcx, rdi
    rcx = t37;

    // 0x180dd7a5d: add r8, rdi
    r8 = t38;

    // 0x180dd7a60: mov rbx, rax
    rbx = v9863;

    // 0x180dd7a67: add r8, rcx
    r8 = v10026;

    // 0x180dd7a72: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3017;

    // 0x180dd7a79: sub r8, rdx
    r8 = v10059;

    // 0x180dd7a86: add r8, rax
    r8 = t39;

    // 0x180dd7aa4: mov rcx, r8
    rcx = v10071;

    // 0x180dd7aab: sub rsi, rdx
    rsi = v10090;

    // 0x180dd7aae: sub rsi, rcx
    rsi = v10100;

    // 0x180dd7ac2: mov rsi, r11
    rsi = v9841;

    // 0x180dd7ac5: sub r8, rcx
    r8 = v10071;

    // 0x180dd7ac8: sub r8, rdi
    r8 = v10132;

    // 0x180dd7acf: add rcx, rdx
    rcx = v9492;

    // 0x180dd7ad2: add rcx, rdi
    rcx = v10126;

    // 0x180dd7adf: add rdx, rcx
    rdx = v10168;

    // 0x180dd7ae2: add rdx, r8
    rdx = v10170;

    // 0x180dd7aed: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3030;

    // 0x180dd7af4: mov rdi, r14
    rdi = v9890;

    // 0x180dd7af7: add rdx, r14
    rdx = v9890;

    // 0x180dd7afa: mov r8, qword ptr [rbp - 0x50]
    r8 = v8172;

    // 0x180dd7b02: add r13, r14
    r13 = v9175;

    // 0x180dd7b05: sub r13, r8
    r13 = v10215;

    // 0x180dd7b0d: add rdi, qword ptr [rbp - 0x78]
    rdi = v4861;

    // 0x180dd7b11: sub rdx, r8
    rdx = v10201;

    // 0x180dd7b14: sub rdx, r13
    rdx = v10243;

    // 0x180dd7b17: sub rdi, r8
    rdi = v10235;

    // 0x180dd7b1a: add r10, r8
    r10 = v10211;

    // 0x180dd7b1d: sub rdi, r13
    rdi = v10259;

    // 0x180dd7b20: add r10, r13
    r10 = v10231;

    // 0x180dd7b23: mov r11, qword ptr [rbp - 0x18]
    r11 = v7158;

    // 0x180dd7b2b: sub rdx, rdi
    rdx = v10251;

    // 0x180dd7b2e: add r10, rdi
    r10 = v10293;

    // 0x180dd7b31: mov rbx, qword ptr [rbp - 8]
    rbx = v7236;

    // 0x180dd7b39: add r10, rdx
    r10 = v10315;

    // 0x180dd7b59: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6587;

    // 0x180dd7b60: sub rcx, rax
    rcx = v10352;

    // 0x180dd7b74: add rcx, rax
    rcx = v10348;

    // 0x180dd7b81: sub rax, rcx
    rax = v10384;

    // 0x180dd7b84: add rcx, qword ptr [rbp - 0xf0]
    rcx = v2792;

    // 0x180dd7b8b: mov rdx, rcx
    rdx = v10394;

    // 0x180dd7b9f: add rcx, rax
    rcx = v10406;

    // 0x180dd7baa: mov r10, qword ptr [rbp - 0x48]
    r10 = v9510;

    // 0x180dd7bae: add r10, qword ptr [rbp - 0x178]
    r10 = v2831;

    // 0x180dd7bbf: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9525;

    // 0x180dd7bc3: add rax, rdi
    rax = v10447;

    // 0x180dd7bca: sub rdi, rax
    rdi = v10449;

    // 0x180dd7bcd: mov rcx, rsi
    rcx = v10130;

    // 0x180dd7bd4: sub rdi, rcx
    rdi = v10463;

    // 0x180dd7bd7: mov r8, rcx
    r8 = v10473;

    // 0x180dd7be4: lea rdx, [rdi + rcx]
    rdx = v10487;

    // 0x180dd7bf0: sub rdi, rdx
    rdi = v10477;

    // 0x180dd7bfd: add rsi, rdi
    rsi = v10503;

    // 0x180dd7c08: sub rdi, rsi
    rdi = v10495;

    // 0x180dd7c0b: add rcx, rdi
    rcx = v10487;

    // 0x180dd7c12: sub rdi, rcx
    rdi = v10517;

    // 0x180dd7c15: mov r9, rdi
    r9 = v10537;

    // 0x180dd7c22: add rdi, r9
    rdi = v10547;

    // 0x180dd7c29: add rax, r10
    rax = v10439;

    // 0x180dd7c2c: add rax, r8
    rax = v10561;

    // 0x180dd7c2f: add rax, rdx
    rax = v10569;

    // 0x180dd7c32: add rax, rsi
    rax = v10577;

    // 0x180dd7c35: add rax, rcx
    rax = v10585;

    // 0x180dd7c38: add rax, rdi
    rax = v10593;

    // 0x180dd7c56: pop rbp
    rbp = v2057;

    // 0x1809a8ecb: mov rbp, rsp
    rbp = v10640;

    // 0x1809a8ed5: mov rax, qword ptr [r12]
    rax = v8803;

    // 0x1809a8ee0: mov rax, qword ptr [r12 + 8]
    rax = v8816;

    // 0x1809a8ee9: mov rax, qword ptr [r12 + 0x38]
    rax = v8146;

    // 0x1809a8ef5: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1809a8f01: mov rax, qword ptr [r12 + 0x78]
    rax = v8278;

    // 0x1809a8f0a: mov rax, qword ptr [r12 + 0x80]
    rax = v9304;

    // 0x1809a8f19: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1809a8f21: mov rdi, qword ptr [r12 + 0x198]
    rdi = v10418;

    // 0x1809a8f6b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v9641;

    // 0x1809a8f81: add rax, rdx
    rax = v10839;

    // 0x1809a8f84: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v9735;

    // 0x1809a8f93: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9869;

    // 0x1809a8fa2: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v10040;

    // 0x1809a8fb1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v10178;

    // 0x1809a8fc0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10319;

    // 0x1809a9010: mov rax, rcx
    rax = v10922;

    // 0x1809a9025: mov rdi, rcx
    rdi = v10922;

    // 0x1809a9032: mov r10, rcx
    r10 = v10922;

    // 0x1809a9035: mov r15, rcx
    r15 = v10922;

    // 0x1809a904c: sub rax, rcx
    rax = v11073;

    // 0x1809a9063: mov r9, rcx
    r9 = v10922;

    // 0x1809a9074: mov r14, rcx
    r14 = v10922;

    // 0x1809a9077: xor r14, rdx
    r14 = v11139;

    // 0x1809a907e: mov rcx, r14
    rcx = v11150;

    // 0x1809a9085: mov r11, r14
    r11 = v11150;

    // 0x1809a90a7: mov r14, r15
    r14 = v11038;

    // 0x1809a90aa: xor r14, rdx
    r14 = v11206;

    // 0x1809a90b1: mov rcx, r14
    rcx = v11217;

    // 0x1809a90b8: mov rax, r14
    rax = v11217;

    // 0x1809a90d6: mov r14, r15
    r14 = v11038;

    // 0x1809a90d9: xor r14, rdx
    r14 = v11264;

    // 0x1809a90e0: mov rcx, r14
    rcx = v11275;

    // 0x1809a90ee: mov r12, r14
    r12 = v11275;

    // 0x1809a9129: mov r14, r15
    r14 = v11038;

    // 0x1809a912c: xor r14, rdx
    r14 = v11358;

    // 0x1809a9133: mov rcx, r14
    rcx = v11369;

    // 0x1809a913a: mov r12, r14
    r12 = v11369;

    // 0x1809a9174: imul r8, rax
    r8 = v10986;

    // 0x1809a9182: mov r14, qword ptr [rbp - 0x40]
    r14 = v10742;

    // 0x1809a91a7: add rsi, rcx
    rsi = v11524;

    // 0x1809a91b4: mov rcx, qword ptr [rax + rsi]
    rcx = v6516;

    // 0x1809a91b8: mov rsi, rcx
    rsi = v11546;

    // 0x1809a91c3: mov r12, rcx
    r12 = v11546;

    // 0x1809a91f4: mov rdx, r15
    rdx = v11038;

    // 0x1809a91f7: xor rdx, rax
    rdx = v11602;

    // 0x1809a91fe: mov rcx, rdx
    rcx = v11613;

    // 0x1809a9205: mov r8, rdx
    r8 = v11613;

    // 0x1809a921c: mov r11, r15
    r11 = v11038;

    // 0x1809a921f: xor r11, rdx
    r11 = v11649;

    // 0x1809a9226: mov rcx, r11
    rcx = v11660;

    // 0x1809a922d: mov r9, r11
    r9 = v11660;

    // 0x1809a924f: mov rdx, r15
    rdx = v11038;

    // 0x1809a9252: xor rdx, rax
    rdx = v11711;

    // 0x1809a9259: mov rcx, rdx
    rcx = v11722;

    // 0x1809a9260: mov r11, rdx
    r11 = v11722;

    // 0x1809a929b: mov r9, r15
    r9 = v11038;

    // 0x1809a929e: xor r9, rdx
    r9 = v11794;

    // 0x1809a92a5: mov rcx, r9
    rcx = v11805;

    // 0x1809a92ac: mov r11, r9
    r11 = v11805;

    // 0x1809a92e6: sub rax, r15
    rax = v11880;

    // 0x1809a930c: mov rax, qword ptr [rbp - 0x48]
    rax = v10996;

    // 0x1809a933b: mov rax, qword ptr [rbp - 8]
    rax = v10946;

    // 0x1809a934c: mov r10, r12
    r10 = v11559;

    // 0x1809a9356: mov rcx, r10
    rcx = v12057;

    // 0x1809a935d: mov r14, r10
    r14 = v12057;

    // 0x1809a9385: mov rdx, r12
    rdx = v11559;

    // 0x1809a9388: mov r15, r12
    r15 = v11559;

    // 0x1809a9392: mov rcx, rdx
    rcx = v12120;

    // 0x1809a9399: mov r10, rdx
    r10 = v12120;

    // 0x1809a93cb: mov rcx, r12
    rcx = v12185;

    // 0x1809a93d2: mov r14, r12
    r14 = v12185;

    // 0x1809a940c: mov r14, qword ptr [rbp - 0x38]
    r14 = v11462;

    // 0x1809a941a: imul r11, rdx
    r11 = v11863;

    // 0x1809a9430: mov rdx, r15
    rdx = v12111;

    // 0x1809a9433: mov r12, r15
    r12 = v12111;

    // 0x1809a943d: mov rcx, rdx
    rcx = v12346;

    // 0x1809a9444: mov r8, rdx
    r8 = v12346;

    // 0x1809a947e: add rdi, r9
    rdi = v12437;

    // 0x1809a949a: mov rdx, qword ptr [rcx + rax]
    rdx = v6516;

    // 0x1809a94b9: mov rax, qword ptr [rbp - 8]
    rax = v10946;

    // 0x1809a94c0: imul rax, r14
    rax = v12500;

    // 0x1809a94d2: mov r8, r12
    r8 = v12337;

    // 0x1809a94e8: mov rdi, r12
    rdi = v12337;

    // 0x1809a9503: mov rax, rdx
    rax = v12477;

    // 0x1809a9506: mov r13, rdx
    r13 = v12477;

    // 0x1809a9513: mov r9, rdi
    r9 = v12551;

    // 0x1809a9519: mov r14, rax
    r14 = v12609;

    // 0x1809a9520: mov rcx, r9
    rcx = v12637;

    // 0x1809a9559: mov rdx, rdi
    rdx = v12551;

    // 0x1809a956c: mov rdi, r14
    rdi = v12784;

    // 0x1809a9596: or rax, rcx
    rax = v12660;

    // 0x1809a95b4: mov r12, rax
    r12 = v12881;

    // 0x1809a95b7: xor r12, r13
    r12 = v12913;

    // 0x1809a95be: mov rcx, r12
    rcx = v12924;

    // 0x1809a95c5: mov rdx, r12
    rdx = v12924;

    // 0x1809a95e3: mov r11, rax
    r11 = v12881;

    // 0x1809a95e6: xor r11, r13
    r11 = v12971;

    // 0x1809a95ed: mov rcx, r11
    rcx = v12982;

    // 0x1809a95f4: mov r12, r11
    r12 = v12982;

    // 0x1809a961f: mov r13, rax
    r13 = v12881;

    // 0x1809a9622: xor r13, rdi
    r13 = v13038;

    // 0x1809a9629: mov rcx, r13
    rcx = v13049;

    // 0x1809a9630: mov r12, r13
    r12 = v13049;

    // 0x1809a9637: shr r12, cl
    r12 = v13064;

    // 0x1809a965b: xor rax, rdi
    rax = v13105;

    // 0x1809a9662: mov rcx, rax
    rcx = v13114;

    // 0x1809a9669: mov r12, rax
    r12 = v13114;

    // 0x1809a96a3: mov rax, rcx
    rax = v13209;

    // 0x1809a96a6: mov r14, rcx
    r14 = v13209;

    // 0x1809a96a9: or rax, qword ptr [rbp - 0x30]
    rax = v13211;

    // 0x1809a96b2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10740;

    // 0x1809a96bc: mov rdx, qword ptr [rbp - 8]
    rdx = v12508;

    // 0x1809a96cc: mov r12, qword ptr [rbp - 0x10]
    r12 = v10781;

    // 0x1809a96d4: add r15, rsi
    r15 = v13270;

    // 0x1809a96e1: mov r9, qword ptr [rbp - 0x70]
    r9 = v10714;

    // 0x1809a96e5: mov rsi, r9
    rsi = v13294;

    // 0x1809a96e8: xor rsi, rdx
    rsi = t40;

    // 0x1809a96eb: imul rsi, rdx
    rsi = t41;

    // 0x1809a96ef: mov rcx, rsi
    rcx = v13305;

    // 0x1809a96f2: shr rcx, 0x3c
    rcx = t42;

    // 0x1809a96f6: mov rax, rsi
    rax = v13305;

    // 0x1809a96f9: shr rax, 0x20
    rax = t43;

    // 0x1809a96fd: shr rax, cl
    rax = t44;

    // 0x1809a970a: mov r8, r9
    r8 = v13294;

    // 0x1809a970d: mov r10, r9
    r10 = v13294;

    // 0x1809a9710: xor r8, rdi
    r8 = t45;

    // 0x1809a9713: imul r8, rdi
    r8 = t46;

    // 0x1809a9717: mov rcx, r8
    rcx = v13347;

    // 0x1809a971a: shr rcx, 0x3c
    rcx = t47;

    // 0x1809a971e: mov r9, r8
    r9 = v13347;

    // 0x1809a9721: shr r9, 0x20
    r9 = t48;

    // 0x1809a9725: shr r9, cl
    r9 = t49;

    // 0x1809a9728: xor rax, rsi
    rax = t50;

    // 0x1809a972b: imul rax, rdx
    rax = t51;

    // 0x1809a972f: xor r9, r8
    r9 = t52;

    // 0x1809a9732: imul r9, rdi
    r9 = t53;

    // 0x1809a9736: xor r9, rax
    r9 = t54;

    // 0x1809a9743: xor rsi, r9
    rsi = t55;

    // 0x1809a9750: mov r9, r10
    r9 = v13338;

    // 0x1809a9753: mov rdi, r10
    rdi = v13338;

    // 0x1809a9756: xor rdi, rdx
    rdi = t56;

    // 0x1809a9759: imul rdi, rdx
    rdi = t57;

    // 0x1809a975d: mov rcx, rdi
    rcx = v13427;

    // 0x1809a9760: shr rcx, 0x3c
    rcx = t58;

    // 0x1809a9764: mov r8, rdi
    r8 = v13427;

    // 0x1809a9767: shr r8, 0x20
    r8 = t59;

    // 0x1809a976b: shr r8, cl
    r8 = t60;

    // 0x1809a976e: xor r8, rdi
    r8 = t61;

    // 0x1809a9771: imul r8, rdx
    r8 = t62;

    // 0x1809a9775: xor r8, rax
    r8 = t63;

    // 0x1809a9782: xor rcx, r8
    rcx = t64;

    // 0x1809a9798: mov r10, qword ptr [rbp - 0x38]
    r10 = v11462;

    // 0x1809a979c: imul r13, r10
    r13 = v13487;

    // 0x1809a97a2: or rcx, rsi
    rcx = t65;

    // 0x1809a97a5: sete dl
    rdx = t66;

    // 0x1809a97b2: mov rdi, r9
    rdi = v13416;

    // 0x1809a97b5: mov r11, r9
    r11 = v13416;

    // 0x1809a97b8: xor rdi, rsi
    rdi = t67;

    // 0x1809a97bb: imul rdi, rsi
    rdi = t68;

    // 0x1809a97bf: mov rcx, rdi
    rcx = v13524;

    // 0x1809a97c2: shr rcx, 0x3c
    rcx = t69;

    // 0x1809a97c6: mov r8, rdi
    r8 = v13524;

    // 0x1809a97c9: shr r8, 0x20
    r8 = t70;

    // 0x1809a97cd: shr r8, cl
    r8 = t71;

    // 0x1809a97d0: xor r8, rdi
    r8 = t72;

    // 0x1809a97d3: imul r8, rsi
    r8 = t73;

    // 0x1809a97d7: xor r8, rax
    r8 = t74;

    // 0x1809a97f3: mov rbx, qword ptr [rcx + r15]
    rbx = v6516;

    // 0x1809a97f7: sete sil
    rsi = t75;

    // 0x1809a97fb: mov r9, rsi
    r9 = v13592;

    // 0x1809a9808: mov r8, r11
    r8 = v13515;

    // 0x1809a980b: xor r8, rdi
    r8 = t76;

    // 0x1809a980e: imul r8, rdi
    r8 = t77;

    // 0x1809a9812: mov rcx, r8
    rcx = v13607;

    // 0x1809a9815: shr rcx, 0x3c
    rcx = t78;

    // 0x1809a9819: mov rsi, r8
    rsi = v13607;

    // 0x1809a981c: shr rsi, 0x20
    rsi = t79;

    // 0x1809a9820: shr rsi, cl
    rsi = t80;

    // 0x1809a9823: and r9d, edx
    r9 = t81;

    // 0x1809a9826: mov r11, r9
    r11 = v13637;

    // 0x1809a982d: xor rsi, r8
    rsi = t82;

    // 0x1809a9830: imul rsi, rdi
    rsi = t83;

    // 0x1809a9834: xor rsi, rax
    rsi = t84;

    // 0x1809a9841: mov rdx, rbx
    rdx = v13590;

    // 0x1809a984b: mov rcx, rdx
    rcx = v13686;

    // 0x1809a9852: mov r9, rdx
    r9 = v13686;

    // 0x1809a9866: add r15, rsi
    r15 = t85;

    // 0x1809a987a: mov rsi, rbx
    rsi = v13590;

    // 0x1809a9884: mov rcx, rsi
    rcx = v13747;

    // 0x1809a988b: mov rax, rsi
    rax = v13747;

    // 0x1809a98a9: mov rsi, rbx
    rsi = v13590;

    // 0x1809a98b3: mov rcx, rsi
    rcx = v13805;

    // 0x1809a98ba: mov r8, rsi
    r8 = v13805;

    // 0x1809a98f2: mov rdi, r10
    rdi = v13489;

    // 0x1809a98f5: imul rdi, rsi
    rdi = v13870;

    // 0x1809a98f9: add r15, rdi
    r15 = t86;

    // 0x1809a98fc: imul r15, r11
    r15 = t87;

    // 0x1809a9904: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10742;

    // 0x1809a990a: mov r8, r12
    r8 = v13278;

    // 0x1809a9914: sub rdi, r15
    rdi = t88;

    // 0x1809a9921: add rsi, rdi
    rsi = t89;

    // 0x1809a9924: mov r11, rsi
    r11 = v13935;

    // 0x1809a993b: mov rax, rbx
    rax = v13590;

    // 0x1809a9949: mov rcx, rbx
    rcx = v13980;

    // 0x1809a9950: mov r12, rbx
    r12 = v13980;

    // 0x1809a9961: mov rbx, r8
    rbx = v13905;

    // 0x1809a9990: mov r10, rax
    r10 = v13960;

    // 0x1809a999a: mov rcx, r10
    rcx = v14070;

    // 0x1809a99a1: mov r15, r10
    r15 = v14070;

    // 0x1809a99bc: lea rcx, [rdi + r15]
    rcx = t90;

    // 0x1809a99c0: sub rcx, r11
    rcx = v14128;

    // 0x1809a99cd: add rdx, rcx
    rdx = t91;

    // 0x1809a99d0: mov r9, r14
    r9 = v13213;

    // 0x1809a99e0: mov r14, qword ptr [rbp - 0x60]
    r14 = v12551;

    // 0x1809a99e4: mov rax, r14
    rax = v14159;

    // 0x1809a99ee: mov rcx, rax
    rcx = v14170;

    // 0x1809a99f5: mov r12, rax
    r12 = v14170;

    // 0x1809a99ff: mov r15, qword ptr [rbp - 0x30]
    r15 = v12407;

    // 0x1809a9a27: sub rsi, r11
    rsi = v13935;

    // 0x1809a9a2a: sub rsi, rdx
    rsi = v14254;

    // 0x1809a9a35: add rdi, r12
    rdi = t92;

    // 0x1809a9a38: sub rdi, r11
    rdi = v14285;

    // 0x1809a9a3b: sub rdi, rdx
    rdi = v14293;

    // 0x1809a9a3e: sub rdi, rsi
    rdi = v14301;

    // 0x1809a9a4b: add rcx, rdi
    rcx = t93;

    // 0x1809a9a55: add r13, qword ptr [rbp - 0x50]
    r13 = t94;

    // 0x1809a9a59: add r13, r11
    r13 = v14335;

    // 0x1809a9a5c: add r13, rdx
    r13 = v14343;

    // 0x1809a9a5f: add r13, rsi
    r13 = v14351;

    // 0x1809a9a6c: add rdx, r13
    rdx = t95;

    // 0x1809a9a77: add rdx, rcx
    rdx = v14369;

    // 0x1809a9a7a: mov rdi, rdx
    rdi = v14392;

    // 0x1809a9a81: or r10, qword ptr [rbp - 0x20]
    r10 = v13907;

    // 0x1809a9a85: or r10, r8
    r10 = v14052;

    // 0x1809a9a88: mov rdx, r10
    rdx = v14420;

    // 0x1809a9a8b: or rdx, r15
    rdx = v14201;

    // 0x1809a9aaa: add rax, rcx
    rax = v14453;

    // 0x1809a9aba: mov rsi, rcx
    rsi = v14467;

    // 0x1809a9af4: or r9, r15
    r9 = v14542;

    // 0x1809a9afa: mov rcx, r8
    rcx = v14556;

    // 0x1809a9b1c: mov rbx, qword ptr [rbp - 0x88]
    rbx = v9754;

    // 0x1809a9b2d: mov rax, rsi
    rax = v14637;

    // 0x1809a9b34: mov r8, rcx
    r8 = v14583;

    // 0x1809a9b3a: or r8, rax
    r8 = v14667;

    // 0x1809a9b45: add r8, r9
    r8 = v14549;

    // 0x1809a9b48: mov r11, qword ptr [rbp - 0x38]
    r11 = v11462;

    // 0x1809a9b4c: or r11, qword ptr [rbp - 8]
    r11 = t96;

    // 0x1809a9b50: mov rax, qword ptr [rbp - 0xe8]
    rax = v10688;

    // 0x1809a9b57: sub rax, r8
    rax = t97;

    // 0x1809a9b5a: mov r9, rax
    r9 = v14712;

    // 0x1809a9b5d: imul r9, r11
    r9 = t98;

    // 0x1809a9b61: mov r14, qword ptr [rbp - 0x18]
    r14 = v13590;

    // 0x1809a9b68: mov r12, r15
    r12 = v14728;

    // 0x1809a9ba4: add r13, r12
    r13 = v14798;

    // 0x1809a9ba7: sub r13, r9
    r13 = t99;

    // 0x1809a9baa: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13907;

    // 0x1809a9bb2: lea rdx, [r9 + r13]
    rdx = v14722;

    // 0x1809a9bb6: sub rax, rdx
    rax = t100;

    // 0x1809a9bb9: add rdx, r8
    rdx = t101;

    // 0x1809a9bc6: add rcx, rsi
    rcx = v14877;

    // 0x1809a9bc9: sub rcx, r9
    rcx = t99;

    // 0x1809a9bcc: sub rcx, r13
    rcx = v14892;

    // 0x1809a9bcf: mov rsi, rax
    rsi = v14846;

    // 0x1809a9bd2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v14052;

    // 0x1809a9bdd: add rdx, rsi
    rdx = v14854;

    // 0x1809a9be0: sub rcx, rsi
    rcx = v14900;

    // 0x1809a9be3: sub rax, rsi
    rax = v14846;

    // 0x1809a9be6: mov r12, qword ptr [rbp - 0x28]
    r12 = v14252;

    // 0x1809a9bee: add rdx, rcx
    rdx = v14916;

    // 0x1809a9bf1: mov rsi, rax
    rsi = v14932;

    // 0x1809a9bf4: sub rsi, rcx
    rsi = v14954;

    // 0x1809a9bf7: mov r13, qword ptr [rbp - 0x30]
    r13 = v14201;

    // 0x1809a9bff: add rsi, rdx
    rsi = v14946;

    // 0x1809a9c06: mov r8, qword ptr [rbp - 0x70]
    r8 = v10714;

    // 0x1809a9c0a: sub r8, r14
    r8 = t102;

    // 0x1809a9c0d: mov rdx, r11
    rdx = v14703;

    // 0x1809a9c14: imul rdx, r8
    rdx = t103;

    // 0x1809a9c18: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10894;

    // 0x1809a9c22: sub rcx, rdx
    rcx = t104;

    // 0x1809a9c25: sub r8, rdx
    r8 = t105;

    // 0x1809a9c28: add rdx, r14
    rdx = t106;

    // 0x1809a9c2b: mov rsi, rcx
    rsi = v15026;

    // 0x1809a9c32: mov r14, rdi
    r14 = v14838;

    // 0x1809a9c35: add rdx, rsi
    rdx = v15042;

    // 0x1809a9c38: sub r8, rsi
    r8 = v15034;

    // 0x1809a9c3b: sub rcx, rsi
    rcx = v15026;

    // 0x1809a9c3e: mov rsi, r8
    rsi = v15066;

    // 0x1809a9c45: add rdx, rsi
    rdx = v15058;

    // 0x1809a9c48: sub rcx, rsi
    rcx = v15074;

    // 0x1809a9c4b: sub r8, rsi
    r8 = v15066;

    // 0x1809a9c52: add rdx, rcx
    rdx = v15088;

    // 0x1809a9c55: mov rsi, r8
    rsi = v15104;

    // 0x1809a9c58: sub rsi, rcx
    rsi = v15124;

    // 0x1809a9c5f: add rsi, rdx
    rsi = v15116;

    // 0x1809a9c66: mov rax, qword ptr [rbp - 0x80]
    rax = v11038;

    // 0x1809a9c82: mov r8, qword ptr [rbp - 0x48]
    r8 = v10996;

    // 0x1809a9c8e: or r8, rcx
    r8 = v15163;

    // 0x1809a9c95: mov rax, qword ptr [rbp - 0xd0]
    rax = v11976;

    // 0x1809a9ca0: add rax, qword ptr [rbp - 0xd8]
    rax = v11948;

    // 0x1809a9ca7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v12784;

    // 0x1809a9cb5: mov r15, r8
    r15 = v15195;

    // 0x1809a9cbe: mov rbx, qword ptr [rbp - 0x68]
    rbx = v12280;

    // 0x1809a9cc2: imul rax, rbx
    rax = v15257;

    // 0x1809a9cc6: mov rcx, r15
    rcx = v15249;

    // 0x1809a9ccf: mov r12, qword ptr [rbp - 0xf8]
    r12 = v10727;

    // 0x1809a9cd6: lea rsi, [rcx + r12]
    rsi = t107;

    // 0x1809a9cda: imul rsi, r11
    rsi = t108;

    // 0x1809a9cde: add rax, rsi
    rax = t109;

    // 0x1809a9ce5: mov r11, qword ptr [rbp - 0xb8]
    r11 = v12855;

    // 0x1809a9cf9: add rdi, rdx
    rdi = v15332;

    // 0x1809a9d06: imul rdx, r12
    rdx = t110;

    // 0x1809a9d0a: add rdx, rcx
    rdx = t111;

    // 0x1809a9d0d: add rcx, qword ptr [rbp - 0xc8]
    rcx = v15273;

    // 0x1809a9d18: add rcx, r11
    rcx = v15362;

    // 0x1809a9d1b: sub rdi, rsi
    rdi = t112;

    // 0x1809a9d1e: sub rdx, rsi
    rdx = t113;

    // 0x1809a9d21: sub rcx, rsi
    rcx = t114;

    // 0x1809a9d28: add rax, rdi
    rax = v15297;

    // 0x1809a9d2b: sub rdx, rdi
    rdx = v15393;

    // 0x1809a9d2e: sub rcx, rdi
    rcx = v15401;

    // 0x1809a9d31: mov rsi, rdx
    rsi = v15421;

    // 0x1809a9d34: mov r8, r9
    r8 = v14910;

    // 0x1809a9d3b: add rax, rsi
    rax = v15413;

    // 0x1809a9d3e: sub rcx, rsi
    rcx = v15429;

    // 0x1809a9d41: sub rdx, rsi
    rdx = v15421;

    // 0x1809a9d44: mov r9, qword ptr [rbp - 0x28]
    r9 = v14252;

    // 0x1809a9d4c: add rax, rcx
    rax = v15445;

    // 0x1809a9d4f: sub rdx, rcx
    rdx = v15461;

    // 0x1809a9d56: add rdx, rax
    rdx = v15475;

    // 0x1809a9d59: mov r12, qword ptr [rbp - 0x88]
    r12 = v9754;

    // 0x1809a9d81: add rdx, rcx
    rdx = v15522;

    // 0x1809a9d84: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10742;

    // 0x1809a9d90: mov rax, qword ptr [rbp - 0x78]
    rax = v12609;

    // 0x1809a9da7: mov r11, qword ptr [rbp - 0x60]
    r11 = v12551;

    // 0x1809a9dab: mov rdx, r11
    rdx = v15575;

    // 0x1809a9db8: add rdx, rax
    rdx = v15553;

    // 0x1809a9dbb: mov rcx, rsi
    rcx = v15532;

    // 0x1809a9dc4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13590;

    // 0x1809a9dcb: mov rsi, qword ptr [rbp - 0x108]
    rsi = v10855;

    // 0x1809a9dd2: sub rsi, rdx
    rsi = t115;

    // 0x1809a9dd5: imul rsi, qword ptr [rbp - 0x58]
    rsi = t116;

    // 0x1809a9ddd: mov rax, r11
    rax = v15575;

    // 0x1809a9de9: lea rcx, [rdx + rsi]
    rcx = t117;

    // 0x1809a9ded: sub rdi, rsi
    rdi = t118;

    // 0x1809a9df0: sub rax, rsi
    rax = t119;

    // 0x1809a9df3: mov rdx, r11
    rdx = v15671;

    // 0x1809a9df6: sub rdx, rsi
    rdx = t120;

    // 0x1809a9dfd: mov rbx, r14
    rbx = v15056;

    // 0x1809a9e00: add rcx, rdi
    rcx = v15679;

    // 0x1809a9e03: sub rax, rdi
    rax = v15689;

    // 0x1809a9e06: sub rdx, rdi
    rdx = v15699;

    // 0x1809a9e09: mov rsi, rdx
    rsi = v15729;

    // 0x1809a9e0c: mov rdx, rax
    rdx = v15721;

    // 0x1809a9e13: add rcx, rdx
    rcx = v15713;

    // 0x1809a9e16: sub rsi, rdx
    rsi = v15737;

    // 0x1809a9e19: sub rax, rdx
    rax = v15721;

    // 0x1809a9e1c: mov rdx, rsi
    rdx = v15753;

    // 0x1809a9e1f: mov r14, r9
    r14 = v15469;

    // 0x1809a9e26: add rcx, rdx
    rcx = v15745;

    // 0x1809a9e29: sub rax, rdx
    rax = v15761;

    // 0x1809a9e30: add rax, rcx
    rax = v15777;

    // 0x1809a9e49: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10868;

    // 0x1809a9e66: add rdx, rcx
    rdx = v15822;

    // 0x1809a9e7b: add r10, rcx
    r10 = v15846;

    // 0x1809a9e82: add r10, rdx
    r10 = v15836;

    // 0x1809a9e97: mov rdi, qword ptr [rbp - 0x10]
    rdi = v14429;

    // 0x1809a9ea9: add rcx, rax
    rcx = v15893;

    // 0x1809a9eac: imul rcx, qword ptr [rbp - 0x118]
    rcx = t121;

    // 0x1809a9ed4: add rcx, rax
    rcx = v15924;

    // 0x1809a9ee7: mov rax, qword ptr [rbp - 0x80]
    rax = v11038;

    // 0x1809a9eeb: mov r9, qword ptr [rbp - 0x48]
    r9 = v15195;

    // 0x1809a9ef2: imul rax, qword ptr [rbp - 0xe0]
    rax = v15953;

    // 0x1809a9efd: mov rdx, rax
    rdx = v15961;

    // 0x1809a9f0a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10907;

    // 0x1809a9f15: add rcx, r15
    rcx = v15965;

    // 0x1809a9f18: add rax, r15
    rax = v15965;

    // 0x1809a9f1b: mov rsi, qword ptr [rbp - 8]
    rsi = v13637;

    // 0x1809a9f23: sub rax, rcx
    rax = v15991;

    // 0x1809a9f2d: add rdx, rcx
    rdx = v16001;

    // 0x1809a9f30: add rdx, rax
    rdx = v16013;

    // 0x1809a9f50: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v14219;

    // 0x1809a9f57: sub rdx, rax
    rdx = v16066;

    // 0x1809a9f67: add rax, qword ptr [rbp - 0x98]
    rax = v10662;

    // 0x1809a9f7f: add rdx, rcx
    rdx = v16096;

    // 0x1809a9f9c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11462;

    // 0x1809a9fa0: imul r9, rdi
    r9 = v16131;

    // 0x1809a9fb5: imul rdi, rax
    rdi = v16153;

    // 0x1809a9fc6: imul rax, rsi
    rax = t122;

    // 0x1809a9fca: sub rdi, rax
    rdi = t123;

    // 0x1809a9fd7: lea rdx, [rdi + rcx]
    rdx = t124;

    // 0x1809a9fdf: sub rdi, rdx
    rdi = v16173;

    // 0x1809a9fec: add rsi, rdi
    rsi = t125;

    // 0x1809a9ff3: sub rdi, rsi
    rdi = v16189;

    // 0x1809a9ff6: add rcx, rdi
    rcx = t126;

    // 0x1809a9ffd: sub rdi, rcx
    rdi = v16211;

    // 0x1809aa000: mov r8, rdi
    r8 = v16231;

    // 0x1809aa00d: add rdi, r8
    rdi = t127;

    // 0x1809aa014: add rax, r9
    rax = t128;

    // 0x1809aa017: add rax, rdx
    rax = v16255;

    // 0x1809aa01a: add rax, rsi
    rax = v16263;

    // 0x1809aa01d: add rax, rcx
    rax = v16271;

    // 0x1809aa020: add rax, qword ptr [rbp - 0x50]
    rax = t129;

    // 0x1809aa02e: add rcx, rdi
    rcx = v16295;

    // 0x1809aa031: add rcx, rax
    rcx = t130;

    // 0x1809aa03b: pop rbp
    rbp = v10635;

    // 0x181570eca: mov rbp, rsp
    rbp = v16326;

    // 0x181570ed4: mov rax, qword ptr [r12]
    rax = v14400;

    // 0x181570edc: mov r13, qword ptr [r12 + 8]
    r13 = v14463;

    // 0x181570ee1: mov rax, qword ptr [r12 + 0x38]
    rax = v14970;

    // 0x181570eea: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181570ef6: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x181570efe: mov r9, qword ptr [r12 + 0x198]
    r9 = v16108;

    // 0x181570f45: mov rsi, rcx
    rsi = v16453;

    // 0x181570f58: mov rsi, qword ptr [r12 + 0x78]
    rsi = v15138;

    // 0x181570f68: add rax, rdi
    rax = v16498;

    // 0x181570f6b: mov rsi, qword ptr [r12 + 0x80]
    rsi = v15495;

    // 0x181570f77: mov r11, qword ptr [r12 + 0xb8]
    r11 = v15560;

    // 0x181570f83: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v15866;

    // 0x181570f8b: mov r8, qword ptr [r12 + 0x120]
    r8 = v15934;

    // 0x181570f9a: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x181570fa9: mov rdi, qword ptr [r12 + 0x170]
    rdi = v16033;

    // 0x181570fd3: mov rsi, rcx
    rsi = v16453;

    // 0x181570fed: add rax, rdi
    rax = v16627;

    // 0x18157100b: mov rsi, rcx
    rsi = v16453;

    // 0x181571025: add rax, rdi
    rax = v16689;

    // 0x181571043: mov rsi, rcx
    rsi = v16453;

    // 0x181571061: add rax, rdi
    rax = v16751;

    // 0x1815710d3: sub rcx, rdi
    rcx = v16891;

    // 0x1815710e6: add rsi, rdi
    rsi = v16917;

    // 0x1815710ed: add rsi, r8
    rsi = v16925;

    // 0x181571108: mov r8, rcx
    r8 = v16947;

    // 0x18157110b: mov r15, rcx
    r15 = v16947;

    // 0x18157110e: xor r8, rsi
    r8 = v16949;

    // 0x181571115: mov rcx, r8
    rcx = v16962;

    // 0x18157111c: mov r11, r8
    r11 = v16962;

    // 0x181571130: mov r10, r15
    r10 = v16953;

    // 0x181571133: xor r10, r9
    r10 = v16991;

    // 0x18157113a: mov rcx, r10
    rcx = v17002;

    // 0x181571141: mov rdi, r10
    rdi = v17002;

    // 0x181571163: mov r9, r15
    r9 = v16953;

    // 0x181571166: xor r9, r8
    r9 = v17053;

    // 0x18157116d: mov rcx, r9
    rcx = v17064;

    // 0x181571174: mov rsi, r9
    rsi = v17064;

    // 0x181571192: mov r9, r15
    r9 = v16953;

    // 0x181571195: xor r9, r8
    r9 = v17111;

    // 0x18157119c: mov rcx, r9
    rcx = v17122;

    // 0x1815711a3: mov r10, r9
    r10 = v17122;

    // 0x1815711f7: mov r9, r15
    r9 = v16953;

    // 0x1815711fa: xor r9, r8
    r9 = v17231;

    // 0x181571201: mov rcx, r9
    rcx = v17242;

    // 0x181571208: mov r10, r9
    r10 = v17242;

    // 0x181571244: mov r10, r13
    r10 = v16361;

    // 0x18157124e: mov rcx, r10
    rcx = v17332;

    // 0x181571255: mov r9, r10
    r9 = v17332;

    // 0x181571269: mov rbx, r13
    rbx = v16361;

    // 0x181571273: mov rcx, rbx
    rcx = v17372;

    // 0x18157127a: mov rdi, rbx
    rdi = v17372;

    // 0x1815712ac: mov r10, r13
    r10 = v16361;

    // 0x1815712ba: mov rcx, r10
    rcx = v17461;

    // 0x1815712c1: mov r11, r10
    r11 = v17461;

    // 0x1815712e2: mov rbx, rcx
    rbx = v17510;

    // 0x1815712f6: mov rcx, r13
    rcx = v17528;

    // 0x1815712fd: mov r11, r13
    r11 = v17528;

    // 0x181571304: shr r11, cl
    r11 = v17543;

    // 0x18157130a: mov r8, rbx
    r8 = v17557;

    // 0x18157134a: mov r9, r15
    r9 = v16953;

    // 0x18157134d: xor r9, rdi
    r9 = v17644;

    // 0x181571354: mov rcx, r9
    rcx = v17655;

    // 0x18157135b: mov r8, r9
    r8 = v17655;

    // 0x181571376: mov r10, r15
    r10 = v16953;

    // 0x181571379: xor r10, r9
    r10 = v17695;

    // 0x181571380: mov rcx, r10
    rcx = v17706;

    // 0x181571387: mov rdi, r10
    rdi = v17706;

    // 0x1815713a5: mov r10, r15
    r10 = v16953;

    // 0x1815713a8: xor r10, r9
    r10 = v17753;

    // 0x1815713af: mov rcx, r10
    rcx = v17764;

    // 0x1815713b6: mov r11, r10
    r11 = v17764;

    // 0x1815713f7: sub r8, rsi
    r8 = v17847;

    // 0x1815713fe: or r9, rcx
    r9 = v17795;

    // 0x18157140e: mov r10, r15
    r10 = v16953;

    // 0x181571418: xor r10, r9
    r10 = v17870;

    // 0x18157141f: mov rcx, r10
    rcx = v17892;

    // 0x181571426: mov r11, r10
    r11 = v17892;

    // 0x181571456: mov r10, rax
    r10 = v17962;

    // 0x181571467: mov r9, r15
    r9 = v16953;

    // 0x18157146a: xor r9, rdx
    r9 = v17982;

    // 0x181571471: mov rcx, r9
    rcx = v17993;

    // 0x181571478: mov rax, r9
    rax = v17993;

    // 0x181571493: add r8, rsi
    r8 = v17595;

    // 0x181571496: mov rcx, rax
    rcx = v18033;

    // 0x181571499: sub rcx, r8
    rcx = v18059;

    // 0x1815714b7: mov r10, qword ptr [rbp - 0xb0]
    r10 = v16568;

    // 0x1815714be: mov r9, r10
    r9 = v18085;

    // 0x1815714c1: xor r9, rsi
    r9 = v18083;

    // 0x1815714c8: mov rcx, r9
    rcx = v18096;

    // 0x1815714cf: mov rdi, r9
    rdi = v18096;

    // 0x1815714d9: add r13, r8
    r13 = v18051;

    // 0x1815714ed: mov r8, r10
    r8 = v18085;

    // 0x1815714f0: xor r8, rsi
    r8 = v18144;

    // 0x1815714f7: mov rcx, r8
    rcx = v18155;

    // 0x1815714fe: mov r9, r8
    r9 = v18155;

    // 0x181571529: mov r9, r10
    r9 = v18085;

    // 0x18157152c: mov rax, r10
    rax = v18085;

    // 0x18157152f: xor r9, rsi
    r9 = v18211;

    // 0x181571536: mov rcx, r9
    rcx = v18224;

    // 0x18157153d: mov r10, r9
    r10 = v18224;

    // 0x18157155e: mov r15, qword ptr [rbp - 0x10]
    r15 = v16391;

    // 0x181571576: sub rsi, r13
    rsi = v18302;

    // 0x18157158d: mov r9, rax
    r9 = v18215;

    // 0x181571590: mov r11, rax
    r11 = v18215;

    // 0x181571593: xor r9, r8
    r9 = v18325;

    // 0x18157159a: mov rcx, r9
    rcx = v18338;

    // 0x1815715a1: mov r10, r9
    r10 = v18338;

    // 0x1815715d3: mov r9, rcx
    r9 = v18408;

    // 0x1815715e4: mov r8, r11
    r8 = v18329;

    // 0x1815715e7: xor r8, rax
    r8 = v18428;

    // 0x1815715ee: mov rcx, r8
    rcx = v18439;

    // 0x1815715f5: mov r10, r8
    r10 = v18439;

    // 0x181571610: mov rcx, r10
    rcx = v18479;

    // 0x181571613: sub rcx, r13
    rcx = v18497;

    // 0x181571616: sub rcx, rsi
    rcx = v18499;

    // 0x181571637: mov rax, r15
    rax = v18280;

    // 0x181571648: mov r11, qword ptr [rbp - 0x78]
    r11 = v16527;

    // 0x18157164c: mov r10, r11
    r10 = v18545;

    // 0x18157164f: xor r10, r9
    r10 = v18543;

    // 0x181571656: mov rcx, r10
    rcx = v18556;

    // 0x18157165d: mov r8, r10
    r8 = v18556;

    // 0x181571664: shr r8, cl
    r8 = v18571;

    // 0x181571678: mov r10, r11
    r10 = v18545;

    // 0x18157167b: mov r14, r11
    r14 = v18545;

    // 0x18157167e: xor r10, r9
    r10 = v18596;

    // 0x181571685: mov rcx, r10
    rcx = v18609;

    // 0x18157168c: mov rbx, r10
    rbx = v18609;

    // 0x1815716b7: mov r10, r14
    r10 = v18600;

    // 0x1815716ba: mov r15, r14
    r15 = v18600;

    // 0x1815716bd: xor r10, r9
    r10 = v18665;

    // 0x1815716c4: mov rcx, r10
    rcx = v18678;

    // 0x1815716cb: mov rbx, r10
    rbx = v18678;

    // 0x1815716f5: add r9, r13
    r9 = v18125;

    // 0x181571702: sub r10, r9
    r10 = v18753;

    // 0x181571721: mov rbx, r15
    rbx = v18669;

    // 0x181571724: mov rax, r15
    rax = v18669;

    // 0x181571727: xor rbx, r11
    rbx = v18789;

    // 0x18157172e: mov rcx, rbx
    rcx = v18802;

    // 0x181571735: mov r15, rbx
    r15 = v18802;

    // 0x18157175f: mov rbx, rdi
    rbx = v18873;

    // 0x18157176c: mov r11, rax
    r11 = v18793;

    // 0x18157176f: mov r15, rax
    r15 = v18793;

    // 0x181571772: xor r11, rdi
    r11 = v18877;

    // 0x181571779: mov rcx, r11
    rcx = v18890;

    // 0x181571787: mov r12, r11
    r12 = v18890;

    // 0x1815717a1: mov rcx, r12
    rcx = v18950;

    // 0x1815717a4: sub rcx, r13
    rcx = v18957;

    // 0x1815717a7: sub rcx, rsi
    rcx = v18959;

    // 0x1815717aa: sub rcx, rdx
    rcx = v18967;

    // 0x1815717ad: sub rcx, r10
    rcx = v18975;

    // 0x1815717bd: add r9, qword ptr [rbp - 0x80]
    r9 = v16348;

    // 0x1815717c1: add r9, r10
    r9 = v19001;

    // 0x1815717ce: add rcx, r9
    rcx = t131;

    // 0x1815717dc: add rcx, rax
    rcx = v19019;

    // 0x1815717f0: mov r8, qword ptr [rbp - 0x10]
    r8 = v16391;

    // 0x181571812: mov r13, qword ptr [rbp - 0x28]
    r13 = v16389;

    // 0x18157182d: sub rcx, rax
    rcx = v19104;

    // 0x18157184b: add rax, rcx
    rax = v19136;

    // 0x18157185b: mov rdi, rcx
    rdi = v19150;

    // 0x18157185e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v18763;

    // 0x181571862: or rcx, qword ptr [rbp - 0x40]
    rcx = v18284;

    // 0x181571866: mov rax, qword ptr [rbp - 0x38]
    rax = v18408;

    // 0x18157186a: or rax, rbx
    rax = v18932;

    // 0x18157186d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v17829;

    // 0x181571874: or rsi, rcx
    rsi = v19162;

    // 0x181571877: or rsi, rax
    rsi = v19171;

    // 0x18157187a: mov r10, rax
    r10 = v19171;

    // 0x181571881: mov r11, qword ptr [rbp - 0x68]
    r11 = v17962;

    // 0x181571885: or rsi, r11
    rsi = v19207;

    // 0x181571893: add rdi, rdx
    rdi = v19158;

    // 0x1815718aa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16363;

    // 0x1815718ae: sub rdx, r13
    rdx = t132;

    // 0x1815718b1: sub rdx, rax
    rdx = t133;

    // 0x1815718b4: mov rsi, rdx
    rsi = v19269;

    // 0x1815718c1: add rdx, rsi
    rdx = t134;

    // 0x1815718d2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v17615;

    // 0x1815718d8: or rdi, qword ptr [rbp - 8]
    rdi = v16419;

    // 0x1815718dc: mov rsi, r10
    rsi = v19194;

    // 0x1815718df: or rsi, rdi
    rsi = v19315;

    // 0x1815718e2: mov r10, rdi
    r10 = v19315;

    // 0x1815718e5: or rsi, rcx
    rsi = v19324;

    // 0x1815718e8: or rsi, r11
    rsi = v19333;

    // 0x1815718eb: imul rsi, rdx
    rsi = v19281;

    // 0x1815718ff: add rdi, rsi
    rdi = t135;

    // 0x18157191c: mov r9, r15
    r9 = v18881;

    // 0x18157191f: xor rbx, r15
    rbx = v19388;

    // 0x181571922: mov rax, qword ptr [rbp - 0x30]
    rax = v16481;

    // 0x181571926: sub rax, rbx
    rax = t136;

    // 0x18157192d: or r10, r11
    r10 = v19331;

    // 0x181571934: imul r10, rax
    r10 = v19407;

    // 0x18157193c: add rbx, r10
    rbx = t137;

    // 0x181571968: mov r13, r15
    r13 = v18881;

    // 0x18157196f: mov r10, r15
    r10 = v18881;

    // 0x1815719b1: mov r11, r9
    r11 = v19396;

    // 0x1815719b8: mov rax, r9
    rax = v19396;

    // 0x1815719ef: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v15503;

    // 0x1815719f6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v19042;

    // 0x181571a00: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v19231;

    // 0x181571a43: imul rcx, qword ptr [rbp - 0x30]
    rcx = t138;

    // 0x181571a52: mov rsi, qword ptr [rbp - 0x10]
    rsi = v16391;

    // 0x181571a74: or rsi, qword ptr [rbp - 0x58]
    rsi = v16859;

    // 0x181571a78: mov r13, qword ptr [rbp - 0x70]
    r13 = v18763;

    // 0x181571a7c: or rsi, r13
    rsi = v19890;

    // 0x181571a7f: or rsi, qword ptr [rbp - 0x20]
    rsi = v19899;

    // 0x181571a86: imul r9, rsi
    r9 = v19913;

    // 0x181571a91: sub rax, rbx
    rax = t139;

    // 0x181571a99: sub rcx, rbx
    rcx = t140;

    // 0x181571a9c: add rbx, rax
    rbx = v19459;

    // 0x181571a9f: sub rcx, rax
    rcx = v19956;

    // 0x181571aa2: add rax, qword ptr [rbp - 0x48]
    rax = v19444;

    // 0x181571aa6: mov rsi, qword ptr [rbp - 8]
    rsi = v19407;

    // 0x181571aaa: sub rsi, rax
    rsi = t141;

    // 0x181571aad: mov r10, qword ptr [rbp - 0x38]
    r10 = v18408;

    // 0x181571ab5: add rbx, rcx
    rbx = v19964;

    // 0x181571abc: sub rsi, rcx
    rsi = v19990;

    // 0x181571ada: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16514;

    // 0x181571ade: imul rbx, rsi
    rbx = t142;

    // 0x181571ae2: mov rax, qword ptr [rbp - 0x98]
    rax = v16555;

    // 0x181571ae9: sub rsi, rax
    rsi = t143;

    // 0x181571aec: mov rcx, qword ptr [rbp - 0x18]
    rcx = v19426;

    // 0x181571af0: imul rcx, rsi
    rcx = v20062;

    // 0x181571af8: add rax, rcx
    rax = t144;

    // 0x181571afb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16389;

    // 0x181571aff: sub rcx, rax
    rcx = t145;

    // 0x181571b02: mov r14, rax
    r14 = v20087;

    // 0x181571b0c: add r9, rcx
    r9 = t146;

    // 0x181571b1d: mov rdi, qword ptr [rbp - 0x88]
    rdi = v17303;

    // 0x181571b28: mov rcx, qword ptr [rbp - 0x80]
    rcx = v16348;

    // 0x181571b2c: add rcx, rax
    rcx = v20142;

    // 0x181571b3d: sub r8, rcx
    r8 = t147;

    // 0x181571b40: mov r11, qword ptr [rbp - 0x68]
    r11 = v17962;

    // 0x181571b48: add rax, r8
    rax = v20175;

    // 0x181571b4b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v18479;

    // 0x181571b52: sub rcx, rax
    rcx = v20187;

    // 0x181571b6a: mov rcx, r15
    rcx = v20207;

    // 0x181571b7b: sub r15, rdx
    r15 = v20226;

    // 0x181571b7e: sub r12, rax
    r12 = v18950;

    // 0x181571b89: sub r12, rcx
    r12 = v20236;

    // 0x181571b8c: sub r12, r15
    r12 = v20259;

    // 0x181571b9c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18284;

    // 0x181571ba4: sub rbx, r14
    rbx = t148;

    // 0x181571ba7: sub rbx, r9
    rbx = v20291;

    // 0x181571bb8: mov r12, rdi
    r12 = v20136;

    // 0x181571bc9: add rdi, rax
    rdi = v20319;

    // 0x181571bd4: sub rax, rdi
    rax = v20315;

    // 0x181571be1: add r15, rax
    r15 = v20341;

    // 0x181571be8: sub rax, r15
    rax = v20333;

    // 0x181571bf5: add r14, rax
    r14 = v20363;

    // 0x181571bfc: sub rax, r14
    rax = v20355;

    // 0x181571bff: mov rcx, r10
    rcx = v19998;

    // 0x181571c0a: sub rax, rcx
    rax = v20377;

    // 0x181571c17: add r11, rax
    r11 = v20410;

    // 0x181571c1a: mov rcx, r13
    rcx = v19897;

    // 0x181571c21: sub rax, r11
    rax = v20402;

    // 0x181571c2e: add r13, rax
    r13 = v20434;

    // 0x181571c31: mov rax, qword ptr [rbp - 0xc0]
    rax = v18932;

    // 0x181571c44: or rax, rcx
    rax = v20420;

    // 0x181571c47: mov rcx, qword ptr [rbp - 8]
    rcx = v20023;

    // 0x181571c4f: add rcx, qword ptr [rbp - 0x10]
    rcx = v20004;

    // 0x181571c53: mov r10, qword ptr [rbp - 0xa0]
    r10 = v15503;

    // 0x181571c5e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v20072;

    // 0x181571c62: add rcx, r9
    rcx = v20499;

    // 0x181571c65: sub rsi, rcx
    rsi = t149;

    // 0x181571c68: sub rsi, rbx
    rsi = v20509;

    // 0x181571c6f: add r9, qword ptr [rbp - 0x98]
    r9 = v20087;

    // 0x181571c76: add r9, rbx
    r9 = v20529;

    // 0x181571c79: add r9, rsi
    r9 = v20537;

    // 0x181571c83: mov rax, qword ptr [rbp - 0x78]
    rax = v19925;

    // 0x181571c8e: mov rax, qword ptr [rbp - 0xf0]
    rax = v16542;

    // 0x181571c95: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v16953;

    // 0x181571c9c: sub rax, rcx
    rax = v20577;

    // 0x181571ca7: add rax, rcx
    rax = v20579;

    // 0x181571cb1: mov rax, qword ptr [rbp - 0x90]
    rax = v17829;

    // 0x181571cb8: or rax, r12
    rax = v20313;

    // 0x181571cbb: or rax, qword ptr [rbp - 0x68]
    rax = v17962;

    // 0x181571ccd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v16568;

    // 0x181571ce6: mov r12, rax
    r12 = v20638;

    // 0x181571ced: add r12, r9
    r12 = v20634;

    // 0x181571cf8: add r9, qword ptr [rbp - 0x30]
    r9 = v19861;

    // 0x181571d0d: add rsi, rax
    rsi = v20678;

    // 0x181571d15: mov rcx, qword ptr [rbp - 0x20]
    rcx = v19171;

    // 0x181571d19: or rcx, qword ptr [rbp - 0x70]
    rcx = v18763;

    // 0x181571d21: add rdx, rax
    rdx = v20672;

    // 0x181571d24: add r12, rsi
    r12 = v20694;

    // 0x181571d27: sub rdx, rsi
    rdx = v20711;

    // 0x181571d2e: add rdx, r12
    rdx = v20719;

    // 0x181571d38: add r8, qword ptr [rbp - 0x28]
    r8 = v20144;

    // 0x181571d3c: add r8, qword ptr [rbp - 0x60]
    r8 = v20758;

    // 0x181571d40: add r8, qword ptr [rbp - 0x58]
    r8 = v20766;

    // 0x181571d4e: add rax, r8
    rax = t150;

    // 0x181571d51: add rax, qword ptr [rbp - 0x50]
    rax = v20784;

    // 0x181571d88: add rax, qword ptr [rbp - 0x80]
    rax = t151;

    // 0x181571d8c: add rax, qword ptr [rbp - 0xe8]
    rax = t152;

    // 0x181571dac: add rax, qword ptr [rbp - 0xf8]
    rax = v16376;

    // 0x181571db3: add rdi, rax
    rdi = v20872;

    // 0x181571db6: add rdi, r15
    rdi = v20880;

    // 0x181571db9: add rdi, r14
    rdi = v20888;

    // 0x181571dbc: add rdi, qword ptr [rbp - 0x38]
    rdi = v20896;

    // 0x181571dc0: add rdi, r11
    rdi = v20904;

    // 0x181571dc3: add rdi, r13
    rdi = v20912;

    // 0x181571dd3: add rax, qword ptr [rbp - 0xa8]
    rax = t153;

    // 0x181571dda: mov r12, r10
    r12 = v20486;

    // 0x181571de4: pop rbp
    rbp = v16321;

    // 0x180aebfc2: mov rbp, rsp
    rbp = v20961;

    // 0x180aebfc5: sub rsp, 0x1b0
    rsp = 0x7fff001fec80;

    // 0x180aebfcc: mov rax, qword ptr [r12]
    rax = v19739;

    // 0x180aebfd7: mov rax, qword ptr [r12 + 8]
    rax = v19752;

    // 0x180aebfe3: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180aebfeb: mov r13, qword ptr [r12 + 0x198]
    r13 = v20792;

    // 0x180aebffd: xor rdx, r13
    rdx = t154;

    // 0x180aec007: mov rbx, rcx
    rbx = v21022;

    // 0x180aec00d: mov rax, rbx
    rax = v21026;

    // 0x180aec010: sub rax, rdx
    rax = t155;

    // 0x180aec01d: add rsi, rax
    rsi = t156;

    // 0x180aec030: seta r15b
    r15 = t157;

    // 0x180aec04c: seta dil
    rdi = t158;

    // 0x180aec061: setb al
    rax = t159;

    // 0x180aec067: or al, r15b
    rax = t160;

    // 0x180aec077: add rdi, rdx
    rdi = t161;

    // 0x180aec081: movzx eax, al
    rax = t162;

    // 0x180aec084: imul rsi, rax
    rsi = t163;

    // 0x180aec088: mov rdx, rax
    rdx = v21159;

    // 0x180aec08b: mov rax, qword ptr [r12 + 0x38]
    rax = v19369;

    // 0x180aec094: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180aec0a0: mov rax, qword ptr [r12 + 0x78]
    rax = v20478;

    // 0x180aec0ac: mov rax, qword ptr [r12 + 0x80]
    rax = v20545;

    // 0x180aec0bb: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180aec0ca: mov rax, qword ptr [r12 + 0xb8]
    rax = v20564;

    // 0x180aec0d9: mov rax, qword ptr [r12 + 0xc8]
    rax = v15797;

    // 0x180aec0e8: mov rax, qword ptr [r12 + 0xf0]
    rax = v15866;

    // 0x180aec0f7: mov rax, qword ptr [r12 + 0xf8]
    rax = v15903;

    // 0x180aec106: mov rax, qword ptr [r12 + 0x120]
    rax = v20593;

    // 0x180aec115: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180aec142: mov r10, qword ptr [r12 + 0x170]
    r10 = v20739;

    // 0x180aec14a: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180aec167: xor rax, r13
    rax = t164;

    // 0x180aec16a: mov rsi, rbx
    rsi = v21026;

    // 0x180aec16d: sub rsi, rax
    rsi = t165;

    // 0x180aec17a: add rdi, rsi
    rdi = t166;

    // 0x180aec17d: imul rdi, rdx
    rdi = t167;

    // 0x180aec181: add rax, r11
    rax = t168;

    // 0x180aec184: add rax, rdi
    rax = t169;

    // 0x180aec191: xor rdi, r13
    rdi = t170;

    // 0x180aec19e: add rsi, rdi
    rsi = t171;

    // 0x180aec1b9: xor rax, r13
    rax = t172;

    // 0x180aec1bc: mov rdi, rbx
    rdi = v21026;

    // 0x180aec1bf: sub rdi, rax
    rdi = t173;

    // 0x180aec1cc: add r8, rdi
    r8 = t174;

    // 0x180aec1cf: imul r8, rdx
    r8 = t175;

    // 0x180aec1d3: add rax, r11
    rax = t176;

    // 0x180aec1d6: add rax, r8
    rax = t177;

    // 0x180aec1e3: xor rdi, r13
    rdi = t178;

    // 0x180aec1f0: add r14, rdi
    r14 = t179;

    // 0x180aec20b: xor rax, r13
    rax = t180;

    // 0x180aec20e: mov rdi, rbx
    rdi = v21026;

    // 0x180aec211: sub rdi, rax
    rdi = t181;

    // 0x180aec21e: add r8, rdi
    r8 = t182;

    // 0x180aec221: imul r8, rdx
    r8 = t183;

    // 0x180aec229: add rax, r11
    rax = t184;

    // 0x180aec22c: add rax, r8
    rax = t185;

    // 0x180aec247: xor rax, r13
    rax = t186;

    // 0x180aec24a: mov rsi, rbx
    rsi = v21026;

    // 0x180aec24d: sub rsi, rax
    rsi = t187;

    // 0x180aec25a: add rdi, rsi
    rdi = t188;

    // 0x180aec26a: add rsi, rax
    rsi = t189;

    // 0x180aec274: imul rdi, rdx
    rdi = t190;

    // 0x180aec286: xor rax, r13
    rax = t191;

    // 0x180aec2ac: seta dl
    rdx = t192;

    // 0x180aec2af: mov rdi, rbx
    rdi = v21026;

    // 0x180aec2b2: sub rdi, rax
    rdi = t193;

    // 0x180aec2bf: add rsi, rdi
    rsi = t194;

    // 0x180aec2c2: imul rsi, rdx
    rsi = t195;

    // 0x180aec2ca: add rsi, rax
    rsi = t196;

    // 0x180aec2d7: xor rax, r13
    rax = t197;

    // 0x180aec2da: sub rax, rsi
    rax = t198;

    // 0x180aec2e7: add rdi, rax
    rdi = t199;

    // 0x180aec2ea: mov r9, qword ptr [rbp - 0x10]
    r9 = v21092;

    // 0x180aec2ee: imul rdi, r9
    rdi = t200;

    // 0x180aec2fc: xor rax, r13
    rax = t201;

    // 0x180aec2ff: sub rax, rsi
    rax = t202;

    // 0x180aec302: sub rax, rdi
    rax = t203;

    // 0x180aec30f: add r8, rax
    r8 = t204;

    // 0x180aec312: add rsi, r11
    rsi = t205;

    // 0x180aec315: add rsi, rdi
    rsi = t206;

    // 0x180aec318: imul r8, r15
    r8 = t207;

    // 0x180aec31c: add rsi, r8
    rsi = t208;

    // 0x180aec31f: mov rax, r14
    rax = v21511;

    // 0x180aec322: sub rax, r10
    rax = v21862;

    // 0x180aec32c: imul rax, r9
    rax = t209;

    // 0x180aec33a: xor rdi, r13
    rdi = t210;

    // 0x180aec33d: sub rdi, r10
    rdi = v21889;

    // 0x180aec344: sub rdi, rax
    rdi = t211;

    // 0x180aec351: add r8, rdi
    r8 = t212;

    // 0x180aec354: add rax, r10
    rax = v21883;

    // 0x180aec357: imul r8, r15
    r8 = t213;

    // 0x180aec35b: add r8, rax
    r8 = t214;

    // 0x180aec376: xor rax, r13
    rax = t215;

    // 0x180aec379: mov rsi, r11
    rsi = v21009;

    // 0x180aec37f: add rax, rsi
    rax = t216;

    // 0x180aec38c: add rdi, rax
    rdi = t217;

    // 0x180aec38f: imul rdi, r15
    rdi = t218;

    // 0x180aec393: movdqu xmm0, xmmword ptr [rdi + rcx]
    zmm0 = t219;

    // 0x180aec3a2: xor rax, r13
    rax = t220;

    // 0x180aec3a5: add rax, rsi
    rax = t221;

    // 0x180aec3b2: add rdi, rax
    rdi = t222;

    // 0x180aec3bf: xor rax, r13
    rax = t223;

    // 0x180aec3c2: add rax, rsi
    rax = t224;

    // 0x180aec3cf: add r8, rax
    r8 = t225;

    // 0x180aec3dc: xor rax, r13
    rax = t226;

    // 0x180aec3df: add rax, rsi
    rax = t227;

    // 0x180aec3ec: add r9, rax
    r9 = t228;

    // 0x180aec3f9: xor rax, r13
    rax = t229;

    // 0x180aec3fc: add rax, rsi
    rax = t230;

    // 0x180aec409: add r10, rax
    r10 = t231;

    // 0x180aec416: xor rax, r13
    rax = t232;

    // 0x180aec419: add rax, rsi
    rax = t233;

    // 0x180aec426: add r14, rax
    r14 = t234;

    // 0x180aec433: xor rax, r13
    rax = t235;

    // 0x180aec436: add rax, rsi
    rax = t236;

    // 0x180aec443: add rsi, rax
    rsi = t237;

    // 0x180aec446: imul rdi, r15
    rdi = t238;

    // 0x180aec44a: mov rax, qword ptr [rdi + rcx]
    rax = v21945;

    // 0x180aec455: imul r8, r15
    r8 = t239;

    // 0x180aec459: mov rax, qword ptr [r8 + rcx]
    rax = v21945;

    // 0x180aec464: imul r9, r15
    r9 = t240;

    // 0x180aec468: mov rax, qword ptr [r9 + rcx]
    rax = v21945;

    // 0x180aec470: imul r10, r15
    r10 = t241;

    // 0x180aec474: mov rax, qword ptr [r10 + rcx]
    rax = v21945;

    // 0x180aec47f: imul r14, r15
    r14 = t242;

    // 0x180aec483: mov rax, qword ptr [r14 + rcx]
    rax = v21945;

    // 0x180aec48e: imul rsi, r15
    rsi = t243;

    // 0x180aec496: mov rax, qword ptr [rsi + rcx]
    rax = v21945;

    // 0x180aec4ab: xor rax, r13
    rax = t244;

    // 0x180aec4b8: sub rsi, rax
    rsi = t245;

    // 0x180aec4bf: lea rcx, [rsi + rbx]
    rcx = t246;

    // 0x180aec4c3: imul rcx, rdx
    rcx = t247;

    // 0x180aec4c7: sub rsi, r11
    rsi = t248;

    // 0x180aec4ca: add rsi, qword ptr [rbp - 0xa8]
    rsi = t249;

    // 0x180aec4d1: sub rsi, rcx
    rsi = t250;

    // 0x180aec4d4: add rcx, rax
    rcx = t251;

    // 0x180aec4d7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v21092;

    // 0x180aec4db: imul rsi, rdx
    rsi = t252;

    // 0x180aec4e9: xor rax, r13
    rax = t253;

    // 0x180aec4ec: sub rax, rcx
    rax = t254;

    // 0x180aec4ef: sub rax, rsi
    rax = t255;

    // 0x180aec4fc: add rdi, rax
    rdi = t256;

    // 0x180aec4ff: add rcx, r11
    rcx = t257;

    // 0x180aec502: add rcx, rsi
    rcx = t258;

    // 0x180aec505: imul rdi, r15
    rdi = t259;

    // 0x180aec509: add rcx, rdi
    rcx = t260;

    // 0x180aec516: mov rax, qword ptr [rax + rcx]
    rax = v21945;

    // 0x180aec52b: xor rax, r13
    rax = t261;

    // 0x180aec52e: sub rbx, rax
    rbx = t262;

    // 0x180aec53b: add rsi, rbx
    rsi = t263;

    // 0x180aec53e: mov cl, byte ptr [rbp - 0x18]
    rcx = t264;

    // 0x180aec541: or cl, dl
    rcx = t265;

    // 0x180aec543: movzx edi, cl
    rdi = t266;

    // 0x180aec546: imul rsi, rdi
    rsi = t267;

    // 0x180aec54a: add rax, r11
    rax = t268;

    // 0x180aec54d: add rax, rsi
    rax = t269;

    // 0x180aec568: mov r12d, r13d
    r12 = t270;

    // 0x180aec56b: xor r12d, 0xa4af0732
    r12 = t271;

    // 0x180aec572: add r12d, 0x7f02bda
    r12 = t272;

    // 0x180aec579: imul r12d, dword ptr [rbp - 0xb0]
    r12 = t273;

    // 0x180aec586: mov ecx, r12d
    rcx = t273;

    // 0x180aec589: and ecx, eax
    rcx = t274;

    // 0x180aec58b: lea esi, [rdx + r12]
    rsi = t273;

    // 0x180aec58f: and esi, eax
    rsi = t275;

    // 0x180aec59b: xor r9, r13
    r9 = t276;

    // 0x180aec5b2: sub r10, r9
    r10 = t277;

    // 0x180aec5ba: shr r12d, 0x13
    r12 = t278;

    // 0x180aec5c0: adc r12w, ax
    r12 = t279;

    // 0x180aec5c4: shl r12d, 0x13
    r12 = t280;

    // 0x180aec5c8: or r12d, esi
    r12 = t281;

    // 0x180aec5d5: mov r8, r12
    r8 = v22641;

    // 0x180aec5d8: xor r8, rax
    r8 = t282;

    // 0x180aec5db: imul r8, rax
    r8 = t283;

    // 0x180aec5df: mov rcx, r8
    rcx = v22659;

    // 0x180aec5e2: shr rcx, 0x3c
    rcx = t284;

    // 0x180aec5e6: mov rsi, r8
    rsi = v22659;

    // 0x180aec5e9: shr rsi, 0x20
    rsi = t285;

    // 0x180aec5ed: shr rsi, cl
    rsi = t286;

    // 0x180aec5f0: xor rsi, r8
    rsi = t287;

    // 0x180aec5f3: imul rsi, rax
    rsi = t288;

    // 0x180aec601: mov r14, r12
    r14 = v22641;

    // 0x180aec604: xor r14, rax
    r14 = t289;

    // 0x180aec607: imul r14, rax
    r14 = t290;

    // 0x180aec60b: mov rcx, r14
    rcx = v22710;

    // 0x180aec60e: shr rcx, 0x3c
    rcx = t291;

    // 0x180aec612: mov r8, r14
    r8 = v22710;

    // 0x180aec615: shr r8, 0x20
    r8 = t292;

    // 0x180aec619: shr r8, cl
    r8 = t293;

    // 0x180aec61c: xor r8, r14
    r8 = t294;

    // 0x180aec61f: imul r8, rax
    r8 = t295;

    // 0x180aec623: xor rsi, r8
    rsi = t296;

    // 0x180aec630: mov r15, r12
    r15 = v22641;

    // 0x180aec633: xor r15, rax
    r15 = t297;

    // 0x180aec636: imul r15, rax
    r15 = t298;

    // 0x180aec63a: mov rcx, r15
    rcx = v22768;

    // 0x180aec63d: shr rcx, 0x3c
    rcx = t299;

    // 0x180aec641: mov r14, r15
    r14 = v22768;

    // 0x180aec644: shr r14, 0x20
    r14 = t300;

    // 0x180aec648: shr r14, cl
    r14 = t301;

    // 0x180aec655: xor rcx, rsi
    rcx = t302;

    // 0x180aec658: xor r14, r15
    r14 = t303;

    // 0x180aec65b: imul r14, rax
    r14 = t304;

    // 0x180aec65f: xor r14, r8
    r14 = t305;

    // 0x180aec66c: xor rsi, r14
    rsi = t306;

    // 0x180aec671: or rsi, rcx
    rsi = t307;

    // 0x180aec674: sete al
    rax = t308;

    // 0x180aec681: xor r12, rsi
    r12 = t309;

    // 0x180aec684: imul r12, rsi
    r12 = t310;

    // 0x180aec688: mov rcx, r12
    rcx = v22858;

    // 0x180aec68b: shr rcx, 0x3c
    rcx = t311;

    // 0x180aec68f: mov r15, r12
    r15 = v22858;

    // 0x180aec692: shr r15, 0x20
    r15 = t312;

    // 0x180aec696: shr r15, cl
    r15 = t313;

    // 0x180aec699: xor r15, r12
    r15 = t314;

    // 0x180aec69c: imul r15, rsi
    r15 = t315;

    // 0x180aec6a0: xor r15, r8
    r15 = t316;

    // 0x180aec6b3: sete r14b
    r14 = t317;

    // 0x180aec6b7: and r14d, eax
    r14 = t318;

    // 0x180aec6ba: lea rax, [r10 + rbx]
    rax = t319;

    // 0x180aec6be: imul rax, r14
    rax = t320;

    // 0x180aec6c2: mov r8, qword ptr [rbp - 0x28]
    r8 = v21026;

    // 0x180aec6c6: add r10, r8
    r10 = t321;

    // 0x180aec6c9: sub r10, rax
    r10 = t322;

    // 0x180aec6cc: imul r10, rdi
    r10 = t323;

    // 0x180aec6dd: add rdi, r9
    rdi = t324;

    // 0x180aec6e7: add rax, rdi
    rax = t325;

    // 0x180aec6f8: xor rdi, r13
    rdi = t326;

    // 0x180aec6fb: sub r8, rdi
    r8 = t327;

    // 0x180aec708: add rax, r8
    rax = t328;

    // 0x180aec70b: imul rax, qword ptr [rbp - 0x38]
    rax = t329;

    // 0x180aec710: add rdi, r11
    rdi = t330;

    // 0x180aec713: mov r12, r11
    r12 = v21009;

    // 0x180aec71d: add rdi, rax
    rdi = t331;

    // 0x180aec72e: xor rax, r13
    rax = t332;

    // 0x180aec731: sub rbx, rax
    rbx = t333;

    // 0x180aec73e: add rdi, rbx
    rdi = t334;

    // 0x180aec74b: mov r9, r10
    r9 = v22997;

    // 0x180aec74e: xor r9, r8
    r9 = v23097;

    // 0x180aec755: mov rcx, r9
    rcx = v23108;

    // 0x180aec75c: mov rdx, r9
    rdx = v23108;

    // 0x180aec770: mov rbx, r10
    rbx = v22997;

    // 0x180aec773: xor rbx, r11
    rbx = v23137;

    // 0x180aec77a: mov rcx, rbx
    rcx = v23148;

    // 0x180aec781: mov r15, rbx
    r15 = v23148;

    // 0x180aec7b3: mov r11, r10
    r11 = v22997;

    // 0x180aec7b6: xor r11, r8
    r11 = v23215;

    // 0x180aec7bd: mov rcx, r11
    rcx = v23226;

    // 0x180aec7c4: mov rbx, r11
    rbx = v23226;

    // 0x180aec7ef: xor r15, r13
    r15 = t335;

    // 0x180aec7f5: or rcx, r9
    rcx = v23208;

    // 0x180aec806: xor r10, r9
    r10 = v23307;

    // 0x180aec80d: mov rcx, r10
    rcx = v23316;

    // 0x180aec814: mov r11, r10
    r11 = v23316;

    // 0x180aec83d: or edx, r14d
    rdx = t336;

    // 0x180aec840: sub rax, r15
    rax = t337;

    // 0x180aec84d: add rcx, rax
    rcx = t338;

    // 0x180aec850: imul rdi, rdx
    rdi = t339;

    // 0x180aec854: add rcx, rdi
    rcx = t340;

    // 0x180aec857: mov r11, qword ptr [rbp - 0x30]
    r11 = v21721;

    // 0x180aec85b: imul rcx, r11
    rcx = t341;

    // 0x180aec869: mov rbx, r13
    rbx = v21011;

    // 0x180aec86c: xor rax, r13
    rax = t342;

    // 0x180aec86f: lea rdi, [r15 + rcx]
    rdi = t343;

    // 0x180aec873: sub rax, rdi
    rax = t344;

    // 0x180aec880: add r9, rax
    r9 = t345;

    // 0x180aec88d: xor rax, r13
    rax = t346;

    // 0x180aec890: sub rax, rdi
    rax = t347;

    // 0x180aec893: mov r13, qword ptr [rbp - 0x10]
    r13 = v21092;

    // 0x180aec897: imul r9, r13
    r9 = t348;

    // 0x180aec89b: sub rax, r9
    rax = t349;

    // 0x180aec8a8: add r8, rax
    r8 = t350;

    // 0x180aec8ab: add r15, r12
    r15 = t351;

    // 0x180aec8ae: add r15, rcx
    r15 = t352;

    // 0x180aec8b1: add r15, r9
    r15 = t353;

    // 0x180aec8b4: mov r12, qword ptr [rbp - 0x78]
    r12 = v21071;

    // 0x180aec8b8: imul r8, r12
    r8 = t354;

    // 0x180aec8c6: mov r10, qword ptr [rbp - 0x80]
    r10 = v21336;

    // 0x180aec8ca: mov r9, r10
    r9 = v23537;

    // 0x180aec8cd: xor r9, rdi
    r9 = v23535;

    // 0x180aec8d4: mov rcx, r9
    rcx = v23548;

    // 0x180aec8db: mov rax, r9
    rax = v23548;

    // 0x180aec8e5: add r15, r8
    r15 = t355;

    // 0x180aec8ec: mov r8, r10
    r8 = v23537;

    // 0x180aec8ef: mov r14, r10
    r14 = v23537;

    // 0x180aec8f2: xor r8, rsi
    r8 = v22849;

    // 0x180aec8f9: mov rcx, r8
    rcx = v23607;

    // 0x180aec900: mov r10, r8
    r10 = v23607;

    // 0x180aec90d: imul rax, rdi
    rax = 0xde1866b7caa1767b;

    // 0x180aec918: xor r10, rax
    r10 = 0x2aa6e10139adfa63;

    // 0x180aec925: add rdi, r10
    rdi = 0x218286a938526c10;

    // 0x180aec932: mov r8, r14
    r8 = v23598;

    // 0x180aec935: xor r8, rsi
    r8 = v23675;

    // 0x180aec93c: mov rcx, r8
    rcx = v23686;

    // 0x180aec93f: shr rcx, 0x3c
    rcx = 0x4;

    // 0x180aec943: mov r9, r8
    r9 = v23686;

    // 0x180aec954: xor r9, rax
    r9 = 0x20039e24c9f6a561;

    // 0x180aec961: xor r8, r9
    r8 = 0x45ed85045861a2e9;

    // 0x180aec964: movabs rsi, 0x317492cce3b71a25
    rsi = 0x317492cce3b71a25;

    // 0x1803c4f6e: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x1803c4f73;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t356;
    *(uint8_t*)0x7fff001fee4e = t357;
    *(uint8_t*)0x7fff001fee4d = t358;
    *(uint8_t*)0x7fff001fee4c = t359;
    *(uint8_t*)0x7fff001fee4b = t360;
    *(uint8_t*)0x7fff001fee4a = t361;
    *(uint8_t*)0x7fff001fee49 = t362;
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
    *(uint8_t*)0x7fff001fee7f = t363;
    *(uint8_t*)0x7fff001fee7e = t364;
    *(uint8_t*)0x7fff001fee7d = t365;
    *(uint8_t*)0x7fff001fee7c = t366;
    *(uint8_t*)0x7fff001fee7b = t367;
    *(uint8_t*)0x7fff001fee7a = t368;
    *(uint8_t*)0x7fff001fee79 = t369;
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
    *(uint8_t*)0x7fff001fee27 = t370;
    *(uint8_t*)0x7fff001fee26 = t371;
    *(uint8_t*)0x7fff001fee25 = t372;
    *(uint8_t*)0x7fff001fee24 = t373;
    *(uint8_t*)0x7fff001fee23 = t374;
    *(uint8_t*)0x7fff001fee22 = t375;
    *(uint8_t*)0x7fff001fee21 = t376;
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
    *(uint8_t*)0x7fff001feebf = t377;
    *(uint8_t*)0x7fff001feebe = t378;
    *(uint8_t*)0x7fff001feebd = t379;
    *(uint8_t*)0x7fff001feebc = t380;
    *(uint8_t*)0x7fff001feebb = t381;
    *(uint8_t*)0x7fff001feeba = t382;
    *(uint8_t*)0x7fff001feeb9 = t383;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t384;
    *(uint8_t*)0x7fff001feec6 = t385;
    *(uint8_t*)0x7fff001feec5 = t386;
    *(uint8_t*)0x7fff001feec4 = t387;
    *(uint8_t*)0x7fff001feec3 = t388;
    *(uint8_t*)0x7fff001feec2 = t389;
    *(uint8_t*)0x7fff001feec1 = t390;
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
    *(uint8_t*)0x7fff001feee7 = t391;
    *(uint8_t*)0x7fff001feee6 = t392;
    *(uint8_t*)0x7fff001feee5 = t393;
    *(uint8_t*)0x7fff001feee4 = t394;
    *(uint8_t*)0x7fff001feee3 = t395;
    *(uint8_t*)0x7fff001feee2 = t396;
    *(uint8_t*)0x7fff001feee1 = t397;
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
    *(uint8_t*)0x7fff001feeff = t398;
    *(uint8_t*)0x7fff001feefe = t399;
    *(uint8_t*)0x7fff001feefd = t400;
    *(uint8_t*)0x7fff001feefc = t401;
    *(uint8_t*)0x7fff001feefb = t402;
    *(uint8_t*)0x7fff001feefa = t403;
    *(uint8_t*)0x7fff001feef9 = t404;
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
    *(uint8_t*)0x7fff001fef0f = t405;
    *(uint8_t*)0x7fff001fef0e = t406;
    *(uint8_t*)0x7fff001fef0d = t407;
    *(uint8_t*)0x7fff001fef0c = t408;
    *(uint8_t*)0x7fff001fef0b = t409;
    *(uint8_t*)0x7fff001fef0a = t410;
    *(uint8_t*)0x7fff001fef09 = t411;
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
    *(uint8_t*)0x7fff001fef37 = t412;
    *(uint8_t*)0x7fff001fef36 = t413;
    *(uint8_t*)0x7fff001fef35 = t414;
    *(uint8_t*)0x7fff001fef34 = t415;
    *(uint8_t*)0x7fff001fef33 = t416;
    *(uint8_t*)0x7fff001fef32 = t417;
    *(uint8_t*)0x7fff001fef31 = t418;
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
    *(uint8_t*)0x7fff001fef67 = t419;
    *(uint8_t*)0x7fff001fef66 = t420;
    *(uint8_t*)0x7fff001fef65 = t421;
    *(uint8_t*)0x7fff001fef64 = t422;
    *(uint8_t*)0x7fff001fef63 = t423;
    *(uint8_t*)0x7fff001fef62 = t424;
    *(uint8_t*)0x7fff001fef61 = t425;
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
    *(uint8_t*)0x7fff001fef7f = t426;
    *(uint8_t*)0x7fff001fef7e = t427;
    *(uint8_t*)0x7fff001fef7d = t428;
    *(uint8_t*)0x7fff001fef7c = t429;
    *(uint8_t*)0x7fff001fef7b = t430;
    *(uint8_t*)0x7fff001fef7a = t431;
    *(uint8_t*)0x7fff001fef79 = t432;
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
    *(uint8_t*)0x7fff001fefbf = t433;
    *(uint8_t*)0x7fff001fefbe = t434;
    *(uint8_t*)0x7fff001fefbd = t435;
    *(uint8_t*)0x7fff001fefbc = t436;
    *(uint8_t*)0x7fff001fefbb = t437;
    *(uint8_t*)0x7fff001fefba = t438;
    *(uint8_t*)0x7fff001fefb9 = t439;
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

    // 0x1803c4f7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18093fa57: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18093fa68: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180dd6430: push rbp
    *(uint8_t*)0x7fff001fee37 = t433;
    *(uint8_t*)0x7fff001fee36 = t434;
    *(uint8_t*)0x7fff001fee35 = t435;
    *(uint8_t*)0x7fff001fee34 = t436;
    *(uint8_t*)0x7fff001fee33 = t437;
    *(uint8_t*)0x7fff001fee32 = t438;
    *(uint8_t*)0x7fff001fee31 = t439;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dd643f: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x180dd644b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t440;
    *(uint8_t*)0x7fff001fedce = t441;
    *(uint8_t*)0x7fff001fedcd = t442;
    *(uint8_t*)0x7fff001fedcc = t443;
    *(uint8_t*)0x7fff001fedcb = t444;
    *(uint8_t*)0x7fff001fedca = t445;
    *(uint8_t*)0x7fff001fedc9 = t446;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x180dd6454: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t447;
    *(uint8_t*)0x7fff001fede6 = t448;
    *(uint8_t*)0x7fff001fede5 = t449;
    *(uint8_t*)0x7fff001fede4 = t450;
    *(uint8_t*)0x7fff001fede3 = t451;
    *(uint8_t*)0x7fff001fede2 = t452;
    *(uint8_t*)0x7fff001fede1 = t453;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x180dd645d: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v2831;

    // 0x180dd6469: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t454;
    *(uint8_t*)0x7fff001fedc6 = t455;
    *(uint8_t*)0x7fff001fedc5 = t456;
    *(uint8_t*)0x7fff001fedc4 = t457;
    *(uint8_t*)0x7fff001fedc3 = t458;
    *(uint8_t*)0x7fff001fedc2 = t459;
    *(uint8_t*)0x7fff001fedc1 = t460;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x180dd6496: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfbceca244ad58bb6;

    // 0x180dd64a0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2887;

    // 0x180dd64c9: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t461;
    *(uint8_t*)0x7fff001fece6 = t462;
    *(uint8_t*)0x7fff001fece5 = t463;
    *(uint8_t*)0x7fff001fece4 = t464;
    *(uint8_t*)0x7fff001fece3 = t465;
    *(uint8_t*)0x7fff001fece2 = t466;
    *(uint8_t*)0x7fff001fece1 = t467;
    *(uint64_t*)0x7fff001fece0 = v2932;

    // 0x180dd64e2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t468;
    *(uint8_t*)0x7fff001fedae = t469;
    *(uint8_t*)0x7fff001fedad = t470;
    *(uint8_t*)0x7fff001fedac = t471;
    *(uint8_t*)0x7fff001fedab = t472;
    *(uint8_t*)0x7fff001fedaa = t473;
    *(uint8_t*)0x7fff001feda9 = t474;
    *(uint64_t*)0x7fff001feda8 = v2965;

    // 0x180dd64f1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t475;
    *(uint8_t*)0x7fff001fecde = t476;
    *(uint8_t*)0x7fff001fecdd = t477;
    *(uint8_t*)0x7fff001fecdc = t478;
    *(uint8_t*)0x7fff001fecdb = t479;
    *(uint8_t*)0x7fff001fecda = t480;
    *(uint8_t*)0x7fff001fecd9 = t481;
    *(uint64_t*)0x7fff001fecd8 = v2978;

    // 0x180dd6500: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t482;
    *(uint8_t*)0x7fff001fecd6 = t483;
    *(uint8_t*)0x7fff001fecd5 = t484;
    *(uint8_t*)0x7fff001fecd4 = t485;
    *(uint8_t*)0x7fff001fecd3 = t486;
    *(uint8_t*)0x7fff001fecd2 = t487;
    *(uint8_t*)0x7fff001fecd1 = t488;
    *(uint64_t*)0x7fff001fecd0 = v2991;

    // 0x180dd650f: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3004;

    // 0x180dd651e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t489;
    *(uint8_t*)0x7fff001fed4e = t490;
    *(uint8_t*)0x7fff001fed4d = t491;
    *(uint8_t*)0x7fff001fed4c = t492;
    *(uint8_t*)0x7fff001fed4b = t493;
    *(uint8_t*)0x7fff001fed4a = t494;
    *(uint8_t*)0x7fff001fed49 = t495;
    *(uint64_t*)0x7fff001fed48 = v3017;

    // 0x180dd652d: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3030;

    // 0x180dd65b0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3100;

    // 0x180dd65e0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3147;

    // 0x180dd663b: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x180dd6660: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6678: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3386;

    // 0x180dd6682: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3269;

    // 0x180dd66af: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2859;

    // 0x180dd67e1: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3471;

    // 0x180dd67eb: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v3854;

    // 0x180dd680f: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v3903;

    // 0x180dd682f: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180dd6836: cmp r10, r8
    *(bytes<0>*)<sym> = v3941;

    // 0x180dd6861: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4057;

    // 0x180dd6869: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t496;
    *(uint8_t*)0x7fff001fed66 = t497;
    *(uint8_t*)0x7fff001fed65 = t498;
    *(uint8_t*)0x7fff001fed64 = t499;
    *(uint8_t*)0x7fff001fed63 = t500;
    *(uint8_t*)0x7fff001fed62 = t501;
    *(uint8_t*)0x7fff001fed61 = t502;
    *(uint64_t*)0x7fff001fed60 = v4070;

    // 0x180dd687e: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4089;

    // 0x180dd6888: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v4111;

    // 0x180dd689f: cmp rcx, r8
    *(bytes<0>*)<sym> = v4139;

    // 0x180dd69b3: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4180;

    // 0x180dd69c5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4528;

    // 0x180dd6afb: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4865;

    // 0x180dd6b0c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4887;

    // 0x180dd6b2b: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180dd6b40: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x180dd6b51: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6b64: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6b97: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5166;

    // 0x180dd6bc9: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t503;
    *(uint8_t*)0x7fff001fecee = t504;
    *(uint8_t*)0x7fff001feced = t505;
    *(uint8_t*)0x7fff001fecec = t506;
    *(uint8_t*)0x7fff001feceb = t507;
    *(uint8_t*)0x7fff001fecea = t508;
    *(uint8_t*)0x7fff001fece9 = t509;
    *(uint64_t*)0x7fff001fece8 = v5217;

    // 0x180dd6be9: sub ecx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x180dd6c06: cmp r8, rdx
    *(bytes<0>*)<sym> = t511;

    // 0x180dd6c09: adc ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x180dd6c62: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v5238;

    // 0x180dd6c6d: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v5425;

    // 0x180dd6c76: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6c95: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6ca5: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6dc2: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4861;

    // 0x180dd6dd9: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6de7: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6e04: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v5966;

    // 0x180dd6e1a: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v5988;

    // 0x180dd6e23: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6e36: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v6024;

    // 0x180dd6e54: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x180dd6f6e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf22ebcc0c5d07096;

    // 0x180dd6faa: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6485;

    // 0x180dd6fbb: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v6516;

    // 0x180dd6ff6: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v6587;

    // 0x180dd70b0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6794;

    // 0x180dd70f4: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6869;

    // 0x180dd7127: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v6439;

    // 0x180dd715a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9f20fccc3231bf85;

    // 0x180dd71bf: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v7006;

    // 0x180dd7217: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7236;

    // 0x180dd721e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7255;

    // 0x180dd72ca: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v7432;

    // 0x180dd7322: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v7158;

    // 0x180dd732c: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v7543;

    // 0x180dd7336: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7585;

    // 0x180dd7341: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v7607;

    // 0x180dd7375: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dd737d: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dd739e: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd73b8: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd740a: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd7412: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dd7440: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd749b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8172;

    // 0x180dd750d: cmp rcx, qword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = v8335;

    // 0x180dd7525: cmp rcx, 0x17
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x180dd752b: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v8354;

    // 0x180dd7534: cmp rax, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x180dd7544: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd7566: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8488;

    // 0x180dd75eb: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v8516;

    // 0x180dd766e: mov qword ptr [r13], rax
    *(uint64_t*)0x7fff001fee40 = v8803;

    // 0x180dd7679: mov qword ptr [r13 + 8], rax
    *(uint64_t*)0x7fff001fee48 = v8816;

    // 0x180dd767d: mov qword ptr [r13 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t513;
    *(uint8_t*)0x7fff001fee7e = t514;
    *(uint8_t*)0x7fff001fee7d = t515;
    *(uint8_t*)0x7fff001fee7c = t516;
    *(uint8_t*)0x7fff001fee7b = t517;
    *(uint8_t*)0x7fff001fee7a = t518;
    *(uint8_t*)0x7fff001fee79 = t519;
    *(uint64_t*)0x7fff001fee78 = v8146;

    // 0x180dd7681: mov qword ptr [r13 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t520;
    *(uint8_t*)0x7fff001feebe = t521;
    *(uint8_t*)0x7fff001feebd = t522;
    *(uint8_t*)0x7fff001feebc = t523;
    *(uint8_t*)0x7fff001feebb = t524;
    *(uint8_t*)0x7fff001feeba = t525;
    *(uint8_t*)0x7fff001feeb9 = t526;
    *(uint64_t*)0x7fff001feeb8 = v8278;

    // 0x180dd76fa: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180dd773a: cmp r13d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd7757: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd77d4: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t527;
    *(uint8_t*)0x7fff001feec6 = t528;
    *(uint8_t*)0x7fff001feec5 = t529;
    *(uint8_t*)0x7fff001feec4 = t530;
    *(uint8_t*)0x7fff001feec3 = t531;
    *(uint8_t*)0x7fff001feec2 = t532;
    *(uint8_t*)0x7fff001feec1 = t533;
    *(uint64_t*)0x7fff001feec0 = v9304;

    // 0x180dd78bb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9510;

    // 0x180dd78c3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9525;

    // 0x180dd7918: mov qword ptr [rax + 0xb8], r12
    *(uint64_t*)0x7fff001feef8 = v9641;

    // 0x180dd7957: mov qword ptr [rax + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t534;
    *(uint8_t*)0x7fff001fef0e = t535;
    *(uint8_t*)0x7fff001fef0d = t536;
    *(uint8_t*)0x7fff001fef0c = t537;
    *(uint8_t*)0x7fff001fef0b = t538;
    *(uint8_t*)0x7fff001fef0a = t539;
    *(uint8_t*)0x7fff001fef09 = t540;
    *(uint64_t*)0x7fff001fef08 = v9735;

    // 0x180dd79d6: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v9869;

    // 0x180dd7a6a: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t541;
    *(uint8_t*)0x7fff001fef3e = t542;
    *(uint8_t*)0x7fff001fef3d = t543;
    *(uint8_t*)0x7fff001fef3c = t544;
    *(uint8_t*)0x7fff001fef3b = t545;
    *(uint8_t*)0x7fff001fef3a = t546;
    *(uint8_t*)0x7fff001fef39 = t547;
    *(uint64_t*)0x7fff001fef38 = v10040;

    // 0x180dd7ae5: mov qword ptr [r12 + 0x120], rdx
    *(uint64_t*)0x7fff001fef60 = v10178;

    // 0x180dd7b3c: mov qword ptr [r12 + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v10319;

    // 0x180dd7ba2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10418;

    // 0x1809a8eca: push rbp
    *(uint8_t*)0x7fff001fee37 = t548;
    *(uint8_t*)0x7fff001fee36 = t549;
    *(uint8_t*)0x7fff001fee35 = t550;
    *(uint8_t*)0x7fff001fee34 = t551;
    *(uint8_t*)0x7fff001fee33 = t552;
    *(uint8_t*)0x7fff001fee32 = t553;
    *(uint8_t*)0x7fff001fee31 = t554;
    *(uint64_t*)0x7fff001fee30 = v10635;

    // 0x1809a8ed9: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v10662;

    // 0x1809a8ee5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10675;

    // 0x1809a8eee: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t555;
    *(uint8_t*)0x7fff001fed4e = t556;
    *(uint8_t*)0x7fff001fed4d = t557;
    *(uint8_t*)0x7fff001fed4c = t558;
    *(uint8_t*)0x7fff001fed4b = t559;
    *(uint8_t*)0x7fff001fed4a = t560;
    *(uint8_t*)0x7fff001fed49 = t561;
    *(uint64_t*)0x7fff001fed48 = v10688;

    // 0x1809a8efa: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v10701;

    // 0x1809a8f06: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t562;
    *(uint8_t*)0x7fff001fedc6 = t563;
    *(uint8_t*)0x7fff001fedc5 = t564;
    *(uint8_t*)0x7fff001fedc4 = t565;
    *(uint8_t*)0x7fff001fedc3 = t566;
    *(uint8_t*)0x7fff001fedc2 = t567;
    *(uint8_t*)0x7fff001fedc1 = t568;
    *(uint64_t*)0x7fff001fedc0 = v10714;

    // 0x1809a8f12: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t569;
    *(uint8_t*)0x7fff001fed3e = t570;
    *(uint8_t*)0x7fff001fed3d = t571;
    *(uint8_t*)0x7fff001fed3c = t572;
    *(uint8_t*)0x7fff001fed3b = t573;
    *(uint8_t*)0x7fff001fed3a = t574;
    *(uint8_t*)0x7fff001fed39 = t575;
    *(uint64_t*)0x7fff001fed38 = v10727;

    // 0x1809a8f42: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfef0bcaeaa9ba172;

    // 0x1809a8f45: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v10742;

    // 0x1809a8f4d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10781;

    // 0x1809a8f73: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10822;

    // 0x1809a8f8c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t576;
    *(uint8_t*)0x7fff001fed2e = t577;
    *(uint8_t*)0x7fff001fed2d = t578;
    *(uint8_t*)0x7fff001fed2c = t579;
    *(uint8_t*)0x7fff001fed2b = t580;
    *(uint8_t*)0x7fff001fed2a = t581;
    *(uint8_t*)0x7fff001fed29 = t582;
    *(uint64_t*)0x7fff001fed28 = v10855;

    // 0x1809a8f9b: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v10868;

    // 0x1809a8faa: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t583;
    *(uint8_t*)0x7fff001fed1e = t584;
    *(uint8_t*)0x7fff001fed1d = t585;
    *(uint8_t*)0x7fff001fed1c = t586;
    *(uint8_t*)0x7fff001fed1b = t587;
    *(uint8_t*)0x7fff001fed1a = t588;
    *(uint8_t*)0x7fff001fed19 = t589;
    *(uint64_t*)0x7fff001fed18 = v10881;

    // 0x1809a8fb9: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10894;

    // 0x1809a8fc8: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v10907;

    // 0x1809a8ff1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10933;

    // 0x1809a8ff8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10946;

    // 0x1809a8ffc: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v10740;

    // 0x1809a9017: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10996;

    // 0x1809a902b: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v11018;

    // 0x1809a903e: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1809a9052: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a90e7: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v9754;

    // 0x1809a9170: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v11462;

    // 0x1809a91dd: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffff19b9e2bbb7;

    // 0x1809a92e2: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v11038;

    // 0x1809a92ec: cmp rax, r10
    *(bytes<0>*)<sym> = v11901;

    // 0x1809a9301: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v11948;

    // 0x1809a9308: cmp rax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a9313: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v11976;

    // 0x1809a93e3: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v12156;

    // 0x1809a9408: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v12280;

    // 0x1809a9413: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v12295;

    // 0x1809a9462: cmp r8, rax
    *(bytes<0>*)<sym> = 0x713025d186ac5833;

    // 0x1809a946f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12407;

    // 0x1809a94c4: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12508;

    // 0x1809a94ef: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x1809a951c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v12609;

    // 0x1809a9526: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xfffffee6461d4449;

    // 0x1809a952f: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xe6461d4448;

    // 0x1809a9543: cmp r9, rcx
    *(bytes<0>*)<sym> = v12717;

    // 0x1809a9555: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v12551;

    // 0x1809a9565: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v12784;

    // 0x1809a9572: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v12805;

    // 0x1809a9579: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xffffff19b9e2bbb7;

    // 0x1809a9580: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xe6461d4448;

    // 0x1809a958b: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v12855;

    // 0x1809a97e6: cmp r8, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x1809a9823: and r9d, edx
    *(bytes<0>*)<sym> = t591;

    // 0x1809a9829: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t592;
    *(uint8_t*)0x7fff001fee2e = t593;
    *(uint8_t*)0x7fff001fee2d = t594;
    *(uint8_t*)0x7fff001fee2c = t595;
    *(uint8_t*)0x7fff001fee2b = t596;
    *(uint8_t*)0x7fff001fee2a = t597;
    *(uint8_t*)0x7fff001fee29 = t598;
    *(uint64_t*)0x7fff001fee28 = v13637;

    // 0x1809a9900: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t599;
    *(uint8_t*)0x7fff001fede6 = t600;
    *(uint8_t*)0x7fff001fede5 = t601;
    *(uint8_t*)0x7fff001fede4 = t602;
    *(uint8_t*)0x7fff001fede3 = t603;
    *(uint8_t*)0x7fff001fede2 = t604;
    *(uint8_t*)0x7fff001fede1 = t605;
    *(uint64_t*)0x7fff001fede0 = v13886;

    // 0x1809a9910: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13907;

    // 0x1809a993e: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v13590;

    // 0x1809a9973: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc1b2f3be27debbdf;

    // 0x1809a99b5: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v14110;

    // 0x1809a9a11: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v14219;

    // 0x1809a9a18: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v14052;

    // 0x1809a9a31: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v14252;

    // 0x1809a9a6f: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v14201;

    // 0x1809a9a7d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t606;
    *(uint8_t*)0x7fff001fede6 = t607;
    *(uint8_t*)0x7fff001fede5 = t608;
    *(uint8_t*)0x7fff001fede4 = t609;
    *(uint8_t*)0x7fff001fede3 = t610;
    *(uint8_t*)0x7fff001fede2 = t611;
    *(uint8_t*)0x7fff001fede1 = t612;
    *(uint64_t*)0x7fff001fede0 = v14392;

    // 0x1809a9a8e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v14429;

    // 0x1809a9aca: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1809a9adc: cmp r8, r9
    *(bytes<0>*)<sym> = 0xb9e2bbff;

    // 0x1809a9b12: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xb9e2bbb7;

    // 0x1809a9b19: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb9e2bbff;

    // 0x1809a9b23: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t613;
    *(uint8_t*)0x7fff001fee46 = t614;
    *(uint8_t*)0x7fff001fee45 = t615;
    *(uint8_t*)0x7fff001fee44 = t616;
    *(uint8_t*)0x7fff001fee43 = t617;
    *(uint8_t*)0x7fff001fee42 = t618;
    *(uint8_t*)0x7fff001fee41 = t619;
    *(uint64_t*)0x7fff001fee40 = v14400;

    // 0x1809a9b29: mov qword ptr [rbx + 8], rax
    *(uint64_t*)0x7fff001fee48 = v14463;

    // 0x1809a9b82: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1809a9b89: cmp rdx, r13
    *(bytes<0>*)<sym> = 0xb9e2bbff;

    // 0x1809a9c02: mov qword ptr [rbx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t620;
    *(uint8_t*)0x7fff001fee7e = t621;
    *(uint8_t*)0x7fff001fee7d = t622;
    *(uint8_t*)0x7fff001fee7c = t623;
    *(uint8_t*)0x7fff001fee7b = t624;
    *(uint8_t*)0x7fff001fee7a = t625;
    *(uint8_t*)0x7fff001fee79 = t626;
    *(uint64_t*)0x7fff001fee78 = v14970;

    // 0x1809a9c10: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t627;
    *(uint8_t*)0x7fff001fedde = t628;
    *(uint8_t*)0x7fff001feddd = t629;
    *(uint8_t*)0x7fff001feddc = t630;
    *(uint8_t*)0x7fff001feddb = t631;
    *(uint8_t*)0x7fff001fedda = t632;
    *(uint8_t*)0x7fff001fedd9 = t633;
    *(uint64_t*)0x7fff001fedd8 = v14703;

    // 0x1809a9c62: mov qword ptr [rbx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t634;
    *(uint8_t*)0x7fff001feebe = t635;
    *(uint8_t*)0x7fff001feebd = t636;
    *(uint8_t*)0x7fff001feebc = t637;
    *(uint8_t*)0x7fff001feebb = t638;
    *(uint8_t*)0x7fff001feeba = t639;
    *(uint8_t*)0x7fff001feeb9 = t640;
    *(uint64_t*)0x7fff001feeb8 = v15138;

    // 0x1809a9c7b: cmp rcx, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v15163;

    // 0x1809a9c91: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v15195;

    // 0x1809a9ce1: cmp rdi, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a9d60: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t641;
    *(uint8_t*)0x7fff001feec6 = t642;
    *(uint8_t*)0x7fff001feec5 = t643;
    *(uint8_t*)0x7fff001feec4 = t644;
    *(uint8_t*)0x7fff001feec3 = t645;
    *(uint8_t*)0x7fff001feec2 = t646;
    *(uint8_t*)0x7fff001feec1 = t647;
    *(uint64_t*)0x7fff001feec0 = v15495;

    // 0x1809a9d9f: mov qword ptr [r12 + 0xb8], rdx
    *(uint64_t*)0x7fff001feef8 = v15560;

    // 0x1809a9e33: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t648;
    *(uint8_t*)0x7fff001fef0e = t649;
    *(uint8_t*)0x7fff001fef0d = t650;
    *(uint8_t*)0x7fff001fef0c = t651;
    *(uint8_t*)0x7fff001fef0b = t652;
    *(uint8_t*)0x7fff001fef0a = t653;
    *(uint8_t*)0x7fff001fef09 = t654;
    *(uint64_t*)0x7fff001fef08 = v15797;

    // 0x1809a9e85: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x6e;
    *(uint8_t*)0x7fff001fef32 = 0x6b;
    *(uint8_t*)0x7fff001fef31 = 0x75;
    *(uint64_t*)0x7fff001fef30 = v15866;

    // 0x1809a9eb4: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t655;
    *(uint8_t*)0x7fff001fef3e = t656;
    *(uint8_t*)0x7fff001fef3d = t657;
    *(uint8_t*)0x7fff001fef3c = t658;
    *(uint8_t*)0x7fff001fef3b = t659;
    *(uint8_t*)0x7fff001fef3a = t660;
    *(uint8_t*)0x7fff001fef39 = t661;
    *(uint64_t*)0x7fff001fef38 = v15903;

    // 0x1809a9edf: mov qword ptr [r12 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v15934;

    // 0x1809a9f33: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v16033;

    // 0x1809a9f82: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v16108;

    // 0x181570ec9: push rbp
    *(uint8_t*)0x7fff001fee37 = t662;
    *(uint8_t*)0x7fff001fee36 = t663;
    *(uint8_t*)0x7fff001fee35 = t664;
    *(uint8_t*)0x7fff001fee34 = t665;
    *(uint8_t*)0x7fff001fee33 = t666;
    *(uint8_t*)0x7fff001fee32 = t667;
    *(uint8_t*)0x7fff001fee31 = t668;
    *(uint64_t*)0x7fff001fee30 = v16321;

    // 0x181570ed8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t669;
    *(uint8_t*)0x7fff001fedb6 = t670;
    *(uint8_t*)0x7fff001fedb5 = t671;
    *(uint8_t*)0x7fff001fedb4 = t672;
    *(uint8_t*)0x7fff001fedb3 = t673;
    *(uint8_t*)0x7fff001fedb2 = t674;
    *(uint8_t*)0x7fff001fedb1 = t675;
    *(uint64_t*)0x7fff001fedb0 = v16348;

    // 0x181570ee6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t676;
    *(uint8_t*)0x7fff001fedee = t677;
    *(uint8_t*)0x7fff001feded = t678;
    *(uint8_t*)0x7fff001fedec = t679;
    *(uint8_t*)0x7fff001fedeb = t680;
    *(uint8_t*)0x7fff001fedea = t681;
    *(uint8_t*)0x7fff001fede9 = t682;
    *(uint64_t*)0x7fff001fede8 = v16363;

    // 0x181570eef: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v16376;

    // 0x181570f1f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed5582873502ae2f;

    // 0x181570f25: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v16419;

    // 0x181570f35: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed5582873502ae30;

    // 0x181570f5d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t683;
    *(uint8_t*)0x7fff001fee06 = t684;
    *(uint8_t*)0x7fff001fee05 = t685;
    *(uint8_t*)0x7fff001fee04 = t686;
    *(uint8_t*)0x7fff001fee03 = t687;
    *(uint8_t*)0x7fff001fee02 = t688;
    *(uint8_t*)0x7fff001fee01 = t689;
    *(uint64_t*)0x7fff001fee00 = v16481;

    // 0x181570f73: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t690;
    *(uint8_t*)0x7fff001fedd6 = t691;
    *(uint8_t*)0x7fff001fedd5 = t692;
    *(uint8_t*)0x7fff001fedd4 = t693;
    *(uint8_t*)0x7fff001fedd3 = t694;
    *(uint8_t*)0x7fff001fedd2 = t695;
    *(uint8_t*)0x7fff001fedd1 = t696;
    *(uint64_t*)0x7fff001fedd0 = v16514;

    // 0x181570f7f: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v16527;

    // 0x181570f93: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v16542;

    // 0x181570fa2: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t697;
    *(uint8_t*)0x7fff001fed9e = t698;
    *(uint8_t*)0x7fff001fed9d = t699;
    *(uint8_t*)0x7fff001fed9c = t700;
    *(uint8_t*)0x7fff001fed9b = t701;
    *(uint8_t*)0x7fff001fed9a = t702;
    *(uint8_t*)0x7fff001fed99 = t703;
    *(uint64_t*)0x7fff001fed98 = v16555;

    // 0x181570fb1: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v16568;

    // 0x181570fc2: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x6e;
    *(uint8_t*)0x7fff001ff212 = 0x6b;
    *(uint8_t*)0x7fff001ff211 = 0x75;
    *(uint64_t*)0x7fff001ff210 = v16540;

    // 0x181570ffa: mov qword ptr [rsi + rax], r11
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint64_t*)0x7fff001ff218 = v16527;

    // 0x181571032: mov qword ptr [rsi + rax], r13
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint64_t*)0x7fff001ff220 = v16361;

    // 0x18157105d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v16389;

    // 0x18157106e: mov qword ptr [rsi + rax], r8
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint64_t*)0x7fff001ff228 = v16542;

    // 0x18157108c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v16391;

    // 0x1815710b1: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdba1dbd273287e4d;

    // 0x1815710b8: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v16859;

    // 0x1815710c9: cmp r9, r8
    *(bytes<0>*)<sym> = 0xdba1dbd273287e4e;

    // 0x1815711d4: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v17187;

    // 0x181571226: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9e7b9a40067ddbfe;

    // 0x181571233: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v17303;

    // 0x1815712af: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v16361;

    // 0x18157130d: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xfe;
    *(uint8_t*)0x7fff001fed66 = 0xa3;
    *(uint8_t*)0x7fff001fed65 = 0xf9;
    *(uint8_t*)0x7fff001fed64 = 0xf8;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xd5;
    *(uint8_t*)0x7fff001fed61 = 0xd6;
    *(uint64_t*)0x7fff001fed60 = v17557;

    // 0x181571334: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17615;

    // 0x1815713e6: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v17829;

    // 0x181571411: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v16953;

    // 0x181571446: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181571459: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17962;

    // 0x18157148c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xfb;
    *(uint8_t*)0x7fff001fed4e = 0x15;
    *(uint8_t*)0x7fff001fed4d = 0x59;
    *(uint8_t*)0x7fff001fed4c = 0xc2;
    *(uint8_t*)0x7fff001fed4b = 0x5e;
    *(uint8_t*)0x7fff001fed4a = 0x2;
    *(uint8_t*)0x7fff001fed49 = 0x8f;
    *(uint64_t*)0x7fff001fed48 = v18033;

    // 0x181571568: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18284;

    // 0x1815715c2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5bf145e2e084ccd2;

    // 0x1815715d6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v18408;

    // 0x181571609: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0xf;
    *(uint8_t*)0x7fff001fed5e = 0x5a;
    *(uint8_t*)0x7fff001fed5d = 0xa4;
    *(uint8_t*)0x7fff001fed5c = 0x2d;
    *(uint8_t*)0x7fff001fed5b = 0x78;
    *(uint8_t*)0x7fff001fed5a = 0x46;
    *(uint8_t*)0x7fff001fed59 = 0xe1;
    *(uint64_t*)0x7fff001fed58 = v18479;

    // 0x181571634: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xabbcda64a2f4a382;

    // 0x181571708: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18763;

    // 0x181571758: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x829cb69bcedefe69;

    // 0x181571780: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v15503;

    // 0x1815717d5: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18932;

    // 0x1815717df: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t704;
    *(uint8_t*)0x7fff001fed8e = t705;
    *(uint8_t*)0x7fff001fed8d = t706;
    *(uint8_t*)0x7fff001fed8c = t707;
    *(uint8_t*)0x7fff001fed8b = t708;
    *(uint8_t*)0x7fff001fed8a = t709;
    *(uint8_t*)0x7fff001fed89 = t710;
    *(uint64_t*)0x7fff001fed88 = v19042;

    // 0x18157187d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19171;

    // 0x181571888: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v19209;

    // 0x181571896: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v19231;

    // 0x1815718c6: cmp qword ptr [rbp - 0xd0], 0
    *(bytes<0>*)<sym> = v17557;

    // 0x181571929: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t711;
    *(uint8_t*)0x7fff001fee2e = t712;
    *(uint8_t*)0x7fff001fee2d = t713;
    *(uint8_t*)0x7fff001fee2c = t714;
    *(uint8_t*)0x7fff001fee2b = t715;
    *(uint8_t*)0x7fff001fee2a = t716;
    *(uint8_t*)0x7fff001fee29 = t717;
    *(uint64_t*)0x7fff001fee28 = v19407;

    // 0x181571930: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v19426;

    // 0x181571938: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t718;
    *(uint8_t*)0x7fff001fedee = t719;
    *(uint8_t*)0x7fff001feded = t720;
    *(uint8_t*)0x7fff001fedec = t721;
    *(uint8_t*)0x7fff001fedeb = t722;
    *(uint8_t*)0x7fff001fedea = t723;
    *(uint8_t*)0x7fff001fede9 = t724;
    *(uint64_t*)0x7fff001fede8 = v19444;

    // 0x181571980: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18157198a: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815719c1: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815719cf: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815719df: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815719ed: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815719fd: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t725;
    *(uint8_t*)0x7fff001fee46 = t726;
    *(uint8_t*)0x7fff001fee45 = t727;
    *(uint8_t*)0x7fff001fee44 = t728;
    *(uint8_t*)0x7fff001fee43 = t729;
    *(uint8_t*)0x7fff001fee42 = t730;
    *(uint8_t*)0x7fff001fee41 = t731;
    *(uint64_t*)0x7fff001fee40 = v19739;

    // 0x181571a07: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x4b;
    *(uint8_t*)0x7fff001fee4e = 0xc5;
    *(uint8_t*)0x7fff001fee4d = 0x5c;
    *(uint8_t*)0x7fff001fee4c = 0x26;
    *(uint8_t*)0x7fff001fee4b = 0x7c;
    *(uint8_t*)0x7fff001fee4a = 0xce;
    *(uint8_t*)0x7fff001fee49 = 0x72;
    *(uint64_t*)0x7fff001fee48 = v19752;

    // 0x181571a0b: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t732;
    *(uint8_t*)0x7fff001fee7e = t733;
    *(uint8_t*)0x7fff001fee7d = t734;
    *(uint8_t*)0x7fff001fee7c = t735;
    *(uint8_t*)0x7fff001fee7b = t736;
    *(uint8_t*)0x7fff001fee7a = t737;
    *(uint8_t*)0x7fff001fee79 = t738;
    *(uint64_t*)0x7fff001fee78 = v19369;

    // 0x181571a66: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v19861;

    // 0x181571a8d: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v19925;

    // 0x181571ab8: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t739;
    *(uint8_t*)0x7fff001fee26 = t740;
    *(uint8_t*)0x7fff001fee25 = t741;
    *(uint8_t*)0x7fff001fee24 = t742;
    *(uint8_t*)0x7fff001fee23 = t743;
    *(uint8_t*)0x7fff001fee22 = t744;
    *(uint8_t*)0x7fff001fee21 = t745;
    *(uint64_t*)0x7fff001fee20 = v20004;

    // 0x181571abf: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t746;
    *(uint8_t*)0x7fff001fee2e = t747;
    *(uint8_t*)0x7fff001fee2d = t748;
    *(uint8_t*)0x7fff001fee2c = t749;
    *(uint8_t*)0x7fff001fee2b = t750;
    *(uint8_t*)0x7fff001fee2a = t751;
    *(uint8_t*)0x7fff001fee29 = t752;
    *(uint64_t*)0x7fff001fee28 = v20023;

    // 0x181571af4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t753;
    *(uint8_t*)0x7fff001fee1e = t754;
    *(uint8_t*)0x7fff001fee1d = t755;
    *(uint8_t*)0x7fff001fee1c = t756;
    *(uint8_t*)0x7fff001fee1b = t757;
    *(uint8_t*)0x7fff001fee1a = t758;
    *(uint8_t*)0x7fff001fee19 = t759;
    *(uint64_t*)0x7fff001fee18 = v20072;

    // 0x181571b05: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t760;
    *(uint8_t*)0x7fff001fed9e = t761;
    *(uint8_t*)0x7fff001fed9d = t762;
    *(uint8_t*)0x7fff001fed9c = t763;
    *(uint8_t*)0x7fff001fed9b = t764;
    *(uint8_t*)0x7fff001fed9a = t765;
    *(uint8_t*)0x7fff001fed99 = t766;
    *(uint64_t*)0x7fff001fed98 = v20087;

    // 0x181571b2f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t767;
    *(uint8_t*)0x7fff001fee0e = t768;
    *(uint8_t*)0x7fff001fee0d = t769;
    *(uint8_t*)0x7fff001fee0c = t770;
    *(uint8_t*)0x7fff001fee0b = t771;
    *(uint8_t*)0x7fff001fee0a = t772;
    *(uint8_t*)0x7fff001fee09 = t773;
    *(uint64_t*)0x7fff001fee08 = v20144;

    // 0x181571b6d: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20207;

    // 0x181571b85: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v20244;

    // 0x181571c06: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v20387;

    // 0x181571c3c: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v20446;

    // 0x181571c5a: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t774;
    *(uint8_t*)0x7fff001feebe = t775;
    *(uint8_t*)0x7fff001feebd = t776;
    *(uint8_t*)0x7fff001feebc = t777;
    *(uint8_t*)0x7fff001feebb = t778;
    *(uint8_t*)0x7fff001feeba = t779;
    *(uint8_t*)0x7fff001feeb9 = t780;
    *(uint64_t*)0x7fff001feeb8 = v20478;

    // 0x181571c7c: mov qword ptr [r10 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t781;
    *(uint8_t*)0x7fff001feec6 = t782;
    *(uint8_t*)0x7fff001feec5 = t783;
    *(uint8_t*)0x7fff001feec4 = t784;
    *(uint8_t*)0x7fff001feec3 = t785;
    *(uint8_t*)0x7fff001feec2 = t786;
    *(uint8_t*)0x7fff001feec1 = t787;
    *(uint64_t*)0x7fff001feec0 = v20545;

    // 0x181571c87: mov qword ptr [r10 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v20564;

    // 0x181571caa: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v20593;

    // 0x181571d31: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v20739;

    // 0x181571d55: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t788;
    *(uint8_t*)0x7fff001fefde = t789;
    *(uint8_t*)0x7fff001fefdd = t790;
    *(uint8_t*)0x7fff001fefdc = t791;
    *(uint8_t*)0x7fff001fefdb = t792;
    *(uint8_t*)0x7fff001fefda = t793;
    *(uint8_t*)0x7fff001fefd9 = t794;
    *(uint64_t*)0x7fff001fefd8 = v20792;

    // 0x181571d66: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x2;
    *(uint8_t*)0x7fff001fefe6 = 0x5f;
    *(uint8_t*)0x7fff001fefe5 = 0x42;
    *(uint8_t*)0x7fff001fefe4 = 0x5f;
    *(uint8_t*)0x7fff001fefe3 = 0x54;
    *(uint8_t*)0x7fff001fefe2 = 0x19;
    *(uint8_t*)0x7fff001fefe1 = 0xdf;
    *(uint64_t*)0x7fff001fefe0 = v20811;

    // 0x181571d77: mov qword ptr [r10 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xf1;
    *(uint8_t*)0x7fff001fefee = 0xbd;
    *(uint8_t*)0x7fff001fefed = 0xa7;
    *(uint8_t*)0x7fff001fefec = 0xde;
    *(uint8_t*)0x7fff001fefeb = 0x86;
    *(uint8_t*)0x7fff001fefea = 0xfc;
    *(uint8_t*)0x7fff001fefe9 = 0x8c;
    *(uint64_t*)0x7fff001fefe8 = v20824;

    // 0x181571d93: mov qword ptr [r10 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t795;
    *(uint8_t*)0x7fff001feff6 = t796;
    *(uint8_t*)0x7fff001feff5 = t797;
    *(uint8_t*)0x7fff001feff4 = t798;
    *(uint8_t*)0x7fff001feff3 = t799;
    *(uint8_t*)0x7fff001feff2 = t800;
    *(uint8_t*)0x7fff001feff1 = t801;
    *(uint64_t*)0x7fff001feff0 = v20847;

    // 0x180aebfc1: push rbp
    *(uint8_t*)0x7fff001fee37 = t802;
    *(uint8_t*)0x7fff001fee36 = t803;
    *(uint8_t*)0x7fff001fee35 = t804;
    *(uint8_t*)0x7fff001fee34 = t805;
    *(uint8_t*)0x7fff001fee33 = t806;
    *(uint8_t*)0x7fff001fee32 = t807;
    *(uint8_t*)0x7fff001fee31 = t808;
    *(uint64_t*)0x7fff001fee30 = v20956;

    // 0x180aebfd0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t809;
    *(uint8_t*)0x7fff001fed7e = t810;
    *(uint8_t*)0x7fff001fed7d = t811;
    *(uint8_t*)0x7fff001fed7c = t812;
    *(uint8_t*)0x7fff001fed7b = t813;
    *(uint8_t*)0x7fff001fed7a = t814;
    *(uint8_t*)0x7fff001fed79 = t815;
    *(uint64_t*)0x7fff001fed78 = v20983;

    // 0x180aebfdc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x4b;
    *(uint8_t*)0x7fff001fed9e = 0xc5;
    *(uint8_t*)0x7fff001fed9d = 0x5c;
    *(uint8_t*)0x7fff001fed9c = 0x26;
    *(uint8_t*)0x7fff001fed9b = 0x7c;
    *(uint8_t*)0x7fff001fed9a = 0xce;
    *(uint8_t*)0x7fff001fed99 = 0x72;
    *(uint64_t*)0x7fff001fed98 = v20996;

    // 0x180aec02d: cmp r13, rax
    *(bytes<0>*)<sym> = t816;

    // 0x180aec049: cmp r13, rax
    *(bytes<0>*)<sym> = t817;

    // 0x180aec050: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21092;

    // 0x180aec05e: cmp r13, rax
    *(bytes<0>*)<sym> = t818;

    // 0x180aec064: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t819;
    *(uint8_t*)0x7fff001fee2e = t819;

    // 0x180aec07a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t820;
    *(uint8_t*)0x7fff001fed26 = t821;
    *(uint8_t*)0x7fff001fed25 = t822;
    *(uint8_t*)0x7fff001fed24 = t823;
    *(uint8_t*)0x7fff001fed23 = t824;
    *(uint8_t*)0x7fff001fed22 = t825;
    *(uint8_t*)0x7fff001fed21 = t826;
    *(uint64_t*)0x7fff001fed20 = v21138;

    // 0x180aec081: movzx eax, al
    *(bytes<0>*)<sym> = t827;
    *(bytes<0>*)<sym> = t828;

    // 0x180aec090: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t829;
    *(uint8_t*)0x7fff001fedde = t830;
    *(uint8_t*)0x7fff001feddd = t831;
    *(uint8_t*)0x7fff001feddc = t832;
    *(uint8_t*)0x7fff001feddb = t833;
    *(uint8_t*)0x7fff001fedda = t834;
    *(uint8_t*)0x7fff001fedd9 = t835;
    *(uint64_t*)0x7fff001fedd8 = v21167;

    // 0x180aec099: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v21180;

    // 0x180aec0a5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t836;
    *(uint8_t*)0x7fff001fed06 = t837;
    *(uint8_t*)0x7fff001fed05 = t838;
    *(uint8_t*)0x7fff001fed04 = t839;
    *(uint8_t*)0x7fff001fed03 = t840;
    *(uint8_t*)0x7fff001fed02 = t841;
    *(uint8_t*)0x7fff001fed01 = t842;
    *(uint64_t*)0x7fff001fed00 = v21193;

    // 0x180aec0b4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t843;
    *(uint8_t*)0x7fff001fecf6 = t844;
    *(uint8_t*)0x7fff001fecf5 = t845;
    *(uint8_t*)0x7fff001fecf4 = t846;
    *(uint8_t*)0x7fff001fecf3 = t847;
    *(uint8_t*)0x7fff001fecf2 = t848;
    *(uint8_t*)0x7fff001fecf1 = t849;
    *(uint64_t*)0x7fff001fecf0 = v21206;

    // 0x180aec0c3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t850;
    *(uint8_t*)0x7fff001fece6 = t851;
    *(uint8_t*)0x7fff001fece5 = t852;
    *(uint8_t*)0x7fff001fece4 = t853;
    *(uint8_t*)0x7fff001fece3 = t854;
    *(uint8_t*)0x7fff001fece2 = t855;
    *(uint8_t*)0x7fff001fece1 = t856;
    *(uint64_t*)0x7fff001fece0 = v21219;

    // 0x180aec0d2: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v21232;

    // 0x180aec0e1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t857;
    *(uint8_t*)0x7fff001fecd6 = t858;
    *(uint8_t*)0x7fff001fecd5 = t859;
    *(uint8_t*)0x7fff001fecd4 = t860;
    *(uint8_t*)0x7fff001fecd3 = t861;
    *(uint8_t*)0x7fff001fecd2 = t862;
    *(uint8_t*)0x7fff001fecd1 = t863;
    *(uint64_t*)0x7fff001fecd0 = v21245;

    // 0x180aec0f0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x6e;
    *(uint8_t*)0x7fff001fed8a = 0x6b;
    *(uint8_t*)0x7fff001fed89 = 0x75;
    *(uint64_t*)0x7fff001fed88 = v21258;

    // 0x180aec0ff: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t864;
    *(uint8_t*)0x7fff001fecce = t865;
    *(uint8_t*)0x7fff001feccd = t866;
    *(uint8_t*)0x7fff001feccc = t867;
    *(uint8_t*)0x7fff001feccb = t868;
    *(uint8_t*)0x7fff001fecca = t869;
    *(uint8_t*)0x7fff001fecc9 = t870;
    *(uint64_t*)0x7fff001fecc8 = v21271;

    // 0x180aec10e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21284;

    // 0x180aec11d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t871;
    *(uint8_t*)0x7fff001fed86 = t872;
    *(uint8_t*)0x7fff001fed85 = t873;
    *(uint8_t*)0x7fff001fed84 = t874;
    *(uint8_t*)0x7fff001fed83 = t875;
    *(uint8_t*)0x7fff001fed82 = t876;
    *(uint8_t*)0x7fff001fed81 = t877;
    *(uint64_t*)0x7fff001fed80 = v21297;

    // 0x180aec12c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v21310;

    // 0x180aec13b: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v21323;

    // 0x180aec152: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t878;
    *(uint8_t*)0x7fff001fecae = t879;
    *(uint8_t*)0x7fff001fecad = t880;
    *(uint8_t*)0x7fff001fecac = t881;
    *(uint8_t*)0x7fff001fecab = t882;
    *(uint8_t*)0x7fff001fecaa = t883;
    *(uint8_t*)0x7fff001feca9 = t884;
    *(uint64_t*)0x7fff001feca8 = v21338;

    // 0x180aec1ab: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fec87 = t885;
    *(uint8_t*)0x7fff001fec86 = t886;
    *(uint8_t*)0x7fff001fec85 = t887;
    *(uint8_t*)0x7fff001fec84 = t888;
    *(uint8_t*)0x7fff001fec83 = t889;
    *(uint8_t*)0x7fff001fec82 = t890;
    *(uint8_t*)0x7fff001fec81 = t891;
    *(uint64_t*)0x7fff001fec80 = v21430;

    // 0x180aec1fd: mov qword ptr [rdi + rax], r14
    *(uint8_t*)0x7fff001fec87 = t892;
    *(uint8_t*)0x7fff001fec86 = t893;
    *(uint8_t*)0x7fff001fec85 = t894;
    *(uint8_t*)0x7fff001fec84 = t895;
    *(uint8_t*)0x7fff001fec83 = t896;
    *(uint8_t*)0x7fff001fec82 = t897;
    *(uint8_t*)0x7fff001fec81 = t898;
    *(uint64_t*)0x7fff001fec80 = v21511;

    // 0x180aec225: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t899;
    *(uint8_t*)0x7fff001fedfe = t900;
    *(uint8_t*)0x7fff001fedfd = t901;
    *(uint8_t*)0x7fff001fedfc = t902;
    *(uint8_t*)0x7fff001fedfb = t903;
    *(uint8_t*)0x7fff001fedfa = t904;
    *(uint8_t*)0x7fff001fedf9 = t905;
    *(uint64_t*)0x7fff001fedf8 = v21165;

    // 0x180aec239: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fec87 = t885;
    *(uint8_t*)0x7fff001fec86 = t886;
    *(uint8_t*)0x7fff001fec85 = t887;
    *(uint8_t*)0x7fff001fec84 = t888;
    *(uint8_t*)0x7fff001fec83 = t889;
    *(uint8_t*)0x7fff001fec82 = t890;
    *(uint8_t*)0x7fff001fec81 = t891;
    *(uint64_t*)0x7fff001fec80 = v21430;

    // 0x180aec26d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t906;
    *(uint8_t*)0x7fff001fed96 = t907;
    *(uint8_t*)0x7fff001fed95 = t908;
    *(uint8_t*)0x7fff001fed94 = t909;
    *(uint8_t*)0x7fff001fed93 = t910;
    *(uint8_t*)0x7fff001fed92 = t911;
    *(uint8_t*)0x7fff001fed91 = t912;
    *(uint64_t*)0x7fff001fed90 = v21644;

    // 0x180aec278: movups xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x180aec293: cmp r13, rsi
    *(bytes<0>*)<sym> = t913;

    // 0x180aec2a4: cmp r13, rsi
    *(bytes<0>*)<sym> = t914;

    // 0x180aec2c6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21721;

    // 0x180aec325: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t915;
    *(uint8_t*)0x7fff001fecee = t916;
    *(uint8_t*)0x7fff001feced = t917;
    *(uint8_t*)0x7fff001fecec = t918;
    *(uint8_t*)0x7fff001feceb = t919;
    *(uint8_t*)0x7fff001fecea = t920;
    *(uint8_t*)0x7fff001fece9 = t921;
    *(uint64_t*)0x7fff001fece8 = v21864;

    // 0x180aec340: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21336;

    // 0x180aec368: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x7fff001fec87 = t922;
    *(uint8_t*)0x7fff001fec86 = t923;
    *(uint8_t*)0x7fff001fec85 = t924;
    *(uint8_t*)0x7fff001fec84 = t925;
    *(uint8_t*)0x7fff001fec83 = t926;
    *(uint8_t*)0x7fff001fec82 = t927;
    *(uint8_t*)0x7fff001fec81 = t928;
    *(uint64_t*)0x7fff001fec80 = v21945;

    // 0x180aec393: movdqu xmm0, xmmword ptr [rdi + rcx]
    *(bytes<0>*)<sym> = t929;

    // 0x180aec44e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t930;
    *(uint8_t*)0x7fff001fed1e = t931;
    *(uint8_t*)0x7fff001fed1d = t932;
    *(uint8_t*)0x7fff001fed1c = t933;
    *(uint8_t*)0x7fff001fed1b = t934;
    *(uint8_t*)0x7fff001fed1a = t935;
    *(uint8_t*)0x7fff001fed19 = t936;
    *(uint64_t*)0x7fff001fed18 = v22176;

    // 0x180aec45d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t937;
    *(uint8_t*)0x7fff001fecfe = t938;
    *(uint8_t*)0x7fff001fecfd = t939;
    *(uint8_t*)0x7fff001fecfc = t940;
    *(uint8_t*)0x7fff001fecfb = t941;
    *(uint8_t*)0x7fff001fecfa = t942;
    *(uint8_t*)0x7fff001fecf9 = t943;
    *(uint64_t*)0x7fff001fecf8 = v22193;

    // 0x180aec46c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t944;
    *(uint8_t*)0x7fff001fede6 = t945;
    *(uint8_t*)0x7fff001fede5 = t946;
    *(uint8_t*)0x7fff001fede4 = t947;
    *(uint8_t*)0x7fff001fede3 = t948;
    *(uint8_t*)0x7fff001fede2 = t949;
    *(uint8_t*)0x7fff001fede1 = t950;
    *(uint64_t*)0x7fff001fede0 = v22210;

    // 0x180aec478: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t951;
    *(uint8_t*)0x7fff001fed16 = t952;
    *(uint8_t*)0x7fff001fed15 = t953;
    *(uint8_t*)0x7fff001fed14 = t954;
    *(uint8_t*)0x7fff001fed13 = t955;
    *(uint8_t*)0x7fff001fed12 = t956;
    *(uint8_t*)0x7fff001fed11 = t957;
    *(uint64_t*)0x7fff001fed10 = v22227;

    // 0x180aec487: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t958;
    *(uint8_t*)0x7fff001fedae = t959;
    *(uint8_t*)0x7fff001fedad = t960;
    *(uint8_t*)0x7fff001fedac = t961;
    *(uint8_t*)0x7fff001fedab = t962;
    *(uint8_t*)0x7fff001fedaa = t963;
    *(uint8_t*)0x7fff001feda9 = t964;
    *(uint64_t*)0x7fff001feda8 = v22244;

    // 0x180aec492: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21071;

    // 0x180aec49a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t965;
    *(uint8_t*)0x7fff001fed0e = t966;
    *(uint8_t*)0x7fff001fed0d = t967;
    *(uint8_t*)0x7fff001fed0c = t968;
    *(uint8_t*)0x7fff001fed0b = t969;
    *(uint8_t*)0x7fff001fed0a = t970;
    *(uint8_t*)0x7fff001fed09 = t971;
    *(uint64_t*)0x7fff001fed08 = v22272;

    // 0x180aec4bb: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xfc;
    *(uint64_t*)0x7fff001fee08 = v21026;

    // 0x180aec51a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t972;
    *(uint8_t*)0x7fff001feda6 = t973;
    *(uint8_t*)0x7fff001feda5 = t974;
    *(uint8_t*)0x7fff001feda4 = t975;
    *(uint8_t*)0x7fff001feda3 = t976;
    *(uint8_t*)0x7fff001feda2 = t977;
    *(uint8_t*)0x7fff001feda1 = t978;
    *(uint64_t*)0x7fff001feda0 = v22424;

    // 0x180aec543: movzx edi, cl
    *(bytes<0>*)<sym> = t979;
    *(bytes<0>*)<sym> = t980;

    // 0x180aec55d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22499;

    // 0x180aec561: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v20946;

    // 0x180aec568: mov r12d, r13d
    *(bytes<0>*)<sym> = t981;

    // 0x180aec56b: xor r12d, 0xa4af0732
    *(bytes<0>*)<sym> = t982;

    // 0x180aec572: add r12d, 0x7f02bda
    *(bytes<0>*)<sym> = t983;

    // 0x180aec579: imul r12d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t984;

    // 0x180aec589: and ecx, eax
    *(bytes<0>*)<sym> = t985;

    // 0x180aec58f: and esi, eax
    *(bytes<0>*)<sym> = t985;

    // 0x180aec5ba: shr r12d, 0x13
    *(bytes<0>*)<sym> = t986;

    // 0x180aec5be: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aec5c4: shl r12d, 0x13
    *(bytes<0>*)<sym> = t987;

    // 0x180aec5c8: or r12d, esi
    *(bytes<0>*)<sym> = t988;

    // 0x180aec6b0: cmp r15, rcx
    *(bytes<0>*)<sym> = t989;

    // 0x180aec6b7: and r14d, eax
    *(bytes<0>*)<sym> = t990;

    // 0x180aec6e0: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t991;
    *(uint8_t*)0x7fff001fed3e = t992;
    *(uint8_t*)0x7fff001fed3d = t993;
    *(uint8_t*)0x7fff001fed3c = t994;
    *(uint8_t*)0x7fff001fed3b = t995;
    *(uint8_t*)0x7fff001fed3a = t996;
    *(uint8_t*)0x7fff001fed39 = t997;
    *(uint64_t*)0x7fff001fed38 = v22970;

    // 0x180aec716: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v21009;

    // 0x180aec720: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t998;
    *(uint8_t*)0x7fff001fee16 = t999;
    *(uint8_t*)0x7fff001fee15 = t1000;
    *(uint8_t*)0x7fff001fee14 = t1001;
    *(uint8_t*)0x7fff001fee13 = t1002;
    *(uint8_t*)0x7fff001fee12 = t1003;
    *(uint8_t*)0x7fff001fee11 = t1004;
    *(uint64_t*)0x7fff001fee10 = v23051;

    // 0x180aec834: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aec83d: or edx, r14d
    *(bytes<0>*)<sym> = t1005;

    // 0x180aec8e8: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t1006;
    *(uint8_t*)0x7fff001fedee = t1007;
    *(uint8_t*)0x7fff001feded = t1008;
    *(uint8_t*)0x7fff001fedec = t1009;
    *(uint8_t*)0x7fff001fedeb = t1010;
    *(uint8_t*)0x7fff001fedea = t1011;
    *(uint8_t*)0x7fff001fede9 = t1012;
    *(uint64_t*)0x7fff001fede8 = v23577;
```
