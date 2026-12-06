# Devirtualized pseudocode — chain bdll_1803ea760

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ea760` |
| seed | `0xcb87e34e47bd2e60` |
| insns_emulated | `4000` |
| expected_insns | `5070` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1816aa7d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3588 |
| raw mem_writes | 3079 |
| stmts after lifting | 6667 |
| constant-only writes before fold | 4194 |
| constant-only writes after fold  | 4194 |
| byte-stores coalesced | 320 |
| stmts killed by DCE | 3392 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x89f1f8b17cc139eb
   rdx = 0x3fffffffffffffff
   r12 = 0x0
   r13 = 0x83
   rsp = 0x7fff001feca0
   rip = 0x1816aa7d9
```

## CSE common sub-expressions

```
    t1 = (v3574 + v3652)
    t2 = (v3576 + v3432)
    t3 = (v6774 + v3671)
    t4 = (v6795 - v6816)
    t5 = (v6828 + v6820)
    t6 = (v6776 - v6816)
    t7 = (v6884 - v6840)
    t8 = (v6908 + v6816)
    t9 = (v6916 + v6840)
   t10 = (v6934 + v6932)
   t11 = (v6936 + v6900)
   t12 = (v6963 ^ v6990)
   t13 = (v6992 + v6999)
   t14 = (v6982 ^ v6990)
   t15 = (v7009 + v6999)
   t16 = (v7001 - v7041)
   t17 = (v7016 - v7041)
   t18 = (v7041 + v7053)
   t19 = (v7057 - v7053)
   t20 = (v7039 - v7065)
   t21 = (v7091 + v7065)
   t22 = (v7121 - v7137)
   t23 = (v7129 + v7137)
   t24 = (v7157 + v7149)
   t25 = (v7159 + v7167)
   t26 = (v7201 ^ v6990)
   t27 = (v7216 - v7209)
   t28 = (v7209 + v7228)
   t29 = (v7236 - v7243)
   t30 = (v7270 + v7262)
   t31 = (v7228 + v7280)
   t32 = (v7232 - v7295)
   t33 = (v8046 + v7243)
   t34 = -(v8065)
   t35 = (v8091 - v8099)
   t36 = (v8099 + v8065)
   t37 = (v8111 + v8121)
   t38 = (v12046 * v10053)
   t39 = (v12054 ^ v12052)
   t40 = (v12058 * v12052)
   t41 = (v12069 >> 0x3c)
   t42 = (v12078 >> 0x20)
   t43 = (v12080 >> (zext<64>(extract<7:0>(v12071)) & 0x3f))
   t44 = (v12096 ^ v12094)
   t45 = (v12098 * v12094)
   t46 = (v12109 >> 0x3c)
   t47 = (v12118 >> 0x20)
   t48 = (v12120 >> (zext<64>(extract<7:0>(v12111)) & 0x3f))
   t49 = (v12087 ^ v12065)
   t50 = (v12134 * v12052)
   t51 = (v12127 ^ v12105)
   t52 = (v12145 * v12094)
   t53 = (v12158 ^ v12156)
   t54 = (v12160 * v12156)
   t55 = (v12171 >> 0x3c)
   t56 = (v12180 >> 0x20)
   t57 = (v12182 >> (zext<64>(extract<7:0>(v12173)) & 0x3f))
   t58 = (v12189 ^ v12167)
   t59 = (v12196 * v12156)
   t60 = (v12203 ^ v12141)
   t61 = (v12216 ^ v12214)
   t62 = (v12229 * v12214)
   t63 = (v12240 >> 0x3c)
   t64 = (v12249 >> 0x20)
   t65 = (v12251 >> (zext<64>(extract<7:0>(v12242)) & 0x3f))
   t66 = (v12265 ^ v12207)
   t67 = (v12258 ^ v12236)
   t68 = (v12274 * v12214)
   t69 = (v12281 ^ v12141)
   t70 = (v12292 ^ v12285)
   t71 = (v12152 ^ v12141)
   t72 = (v12319 + v12301)
   t73 = (v12294 | v12267)
   t74 = concat(0x0, ((v12341 == 1) ? 0x1 : 0x0))
   t75 = (v12347 ^ v12345)
   t76 = (v12349 * v12345)
   t77 = (v12360 >> 0x3c)
   t78 = (v12369 >> 0x20)
   t79 = (v12371 >> (zext<64>(extract<7:0>(v12362)) & 0x3f))
   t80 = (v12378 ^ v12356)
   t81 = (v12385 * v12345)
   t82 = (v12392 ^ v12141)
   t83 = concat(0x0, ((v12411 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v12417)
   t85 = (v12321 * v12418)
   t86 = (v12464 - v12436)
   t87 = (v12474 + v12436)
   t88 = (v12537 - v12478)
   t89 = (v12605 + v12555)
   t90 = (v12697 + v12478)
   t91 = (v12725 - v12723)
   t92 = -(v12723)
   t93 = (v13119 - v12478)
   t94 = (v13121 - v13129)
   t95 = (v13149 + v13141)
   t96 = (v13197 ^ v13193)
   t97 = (v13199 * v13193)
   t98 = (v13210 >> 0x3c)
   t99 = (v13219 >> 0x20)
  t100 = (v13221 >> (zext<64>(extract<7:0>(v13212)) & 0x3f))
  t101 = (v13235 + v13185)
  t102 = (v13228 ^ v13206)
  t103 = (v13245 * v13193)
  t104 = (v13258 ^ v13256)
  t105 = (v13260 * v13256)
  t106 = (v13271 >> 0x3c)
  t107 = (v13280 >> 0x20)
  t108 = (v13282 >> (zext<64>(extract<7:0>(v13273)) & 0x3f))
  t109 = (v13289 ^ v13267)
  t110 = (v13296 * v13256)
  t111 = (v13303 ^ v13252)
  t112 = (v13314 ^ v13307)
  t113 = (v13325 ^ v13323)
  t114 = (v13327 * v13323)
  t115 = (v13338 >> 0x3c)
  t116 = (v13347 >> 0x20)
  t117 = (v13349 >> (zext<64>(extract<7:0>(v13340)) & 0x3f))
  t118 = (v13356 ^ v13334)
  t119 = (v13363 * v13323)
  t120 = (v13370 ^ v13252)
  t121 = (v13383 ^ v13381)
  t122 = (v13385 * v13381)
  t123 = (v13396 >> 0x3c)
  t124 = (v13405 >> 0x20)
  t125 = (v13407 >> (zext<64>(extract<7:0>(v13398)) & 0x3f))
  t126 = (v13421 ^ v13374)
  t127 = (v13423 | v13316)
  t128 = (v13414 ^ v13392)
  t129 = (v13437 * v13381)
  t130 = (v13444 ^ v13252)
  t131 = (v13455 ^ v13448)
  t132 = (v13457 | v13430)
  t133 = concat(0x0, ((v13504 == 1) ? 0x1 : 0x0))
  t134 = (v13195 ^ v13508)
  t135 = (v13510 * v13508)
  t136 = (v13521 >> 0x3c)
  t137 = (v13530 >> 0x20)
  t138 = (v13532 >> (zext<64>(extract<7:0>(v13523)) & 0x3f))
  t139 = (v13539 ^ v13517)
  t140 = (v13546 * v13508)
  t141 = (v13553 ^ v13252)
  t142 = (v13557 - v12478)
  t143 = (v13575 - v13129)
  t144 = (v13617 + v13609)
  t145 = (v12478 + v10001)
  t146 = (v13627 + v13583)
  t147 = (v13651 + v13683)
  t148 = (v13832 - v13814)
  t149 = (v13842 | v12418)
  t150 = (v13844 | v13777)
  t151 = (v13858 * v13834)
  t152 = (v13824 - v13862)
  t153 = (v13876 + v13868)
  t154 = (v13866 - v13862)
  t155 = zext<?>(v14014)
  t156 = (v14090 - v14083)
  t157 = (v14100 + v14092)
  t158 = (v14112 + v14120)
  t159 = (v13862 + v13814)
  t160 = (v14165 * v14022)
  t161 = (v14216 * v14214)
  t162 = (v14550 + v14218)
  t163 = (v14562 * v14569)
  t164 = (v14575 * v14569)
  t165 = (v14587 + v14583)
  t166 = (v14571 - v14583)
  t167 = (v14577 - v14583)
  t168 = (v14605 - v14617)
  t169 = (v14646 + v14617)
  t170 = (v14597 - v14617)
  t171 = concat(extract<63:8>(v14762), 0x1)
  t172 = (v14855 - v14848)
  t173 = (v14865 + v14857)
  t174 = (v14881 + v14875)
  t175 = (v14968 * v10083)
  t176 = (v15078 * v15074)
  t177 = (v15086 + v15080)
  t178 = (v15098 + v15090)
  t179 = (v15108 * v15076)
  t180 = (v15114 * v15076)
  t181 = (v15110 + v15125)
  t182 = (v15121 - v15125)
  t183 = (v15165 + v15129)
  t184 = (v15191 | v12418)
  t185 = (v15205 | v14615)
  t186 = (v15219 * v15181)
  t187 = (v15568 * v15564)
  t188 = (v15570 + v15560)
  t189 = (v15582 + v15574)
  t190 = (v15592 * v15566)
  t191 = (v15598 * v15566)
  t192 = (v15594 + v15611)
  t193 = (v15605 - v15611)
  t194 = (v15631 + v15615)
  t195 = (v15818 - v15820)
  t196 = (v15830 + v15820)
  t197 = (v15844 - v15836)
  t198 = (v15854 + v15846)
  t199 = (v15870 - v15836)
  t200 = (v15872 - v15866)
  t201 = (v15890 + v15888)
  t202 = (v15902 - v15836)
  t203 = (v15915 - v15866)
  t204 = (v15933 - v15931)
  t205 = (v15949 + v15941)
  t206 = (v15836 + v15931)
  t207 = (v15959 + v15866)
  t208 = (v15983 + v15975)
  t209 = (v16018 + v13557)
  t210 = (v16071 * v16073)
  t211 = (v16079 * v16073)
  t212 = (v16085 + v16081)
  t213 = (v16087 + 0x34400)
  t214 = (v16081 - v16103)
  t215 = (v16115 + v16107)
  t216 = (v16107 - v16125)
  t217 = (v16137 + v16129)
  t218 = (v16159 + v16151)
  t219 = (v16181 + v16173)
  t220 = (v16075 + v16032)
  t221 = (v16195 + v16103)
  t222 = (v16203 + v16125)
  t223 = (v16243 + v16235)
  t224 = (v16245 + v13693)
  t225 = (v16302 ^ v16300)
  t226 = (v16321 - v16304)
  t227 = (v16344 + v16336)
  t228 = concat(0x0, (((~(v16379) & ~(v16383)) == 1) ? 0x1 : 0x0))
  t229 = concat(0x0, (((~(v16411) & ~(v16415)) == 1) ? 0x1 : 0x0))
  t230 = concat(0x0, ((v16441 == 1) ? 0x1 : 0x0))
  t231 = (v16447 | v16387)
  t232 = (v16346 * v16460)
  t233 = (v16304 + v16296)
  t234 = (v16484 + v16467)
  t235 = (v17004 ^ v16300)
  t236 = (v17024 - v17017)
  t237 = (v17034 + v17026)
  t238 = (v17036 * v16471)
  t239 = (v17017 + v16296)
  t240 = (v17059 + v17044)
  t241 = (v17079 ^ v16300)
  t242 = (v17100 - v17081)
  t243 = (v17102 + v17098)
  t244 = (v17102 + v17741)
  t245 = (v17743 - v17735)
  t246 = (v17081 + v17759)
  t247 = (v17761 + v17735)
  t248 = (v17751 * v17777)
  t249 = (v17769 + v17779)
  t250 = (v17806 ^ v17808)
  t251 = (v17817 - v17810)
  t252 = (v17819 + v17098)
  t253 = (v17819 + v17741)
  t254 = (v17855 - v17840)
  t255 = (v17810 + v17759)
  t256 = (v17873 + v17840)
  t257 = (v17865 * v17777)
  t258 = (v17881 + v17889)
  t259 = (v17907 ^ v17808)
  t260 = (v17916 - v17909)
  t261 = (v17918 + v17098)
  t262 = (v17918 + v17863)
  t263 = (v17932 - v17928)
  t264 = (v17909 + v17759)
  t265 = (v17948 + v17928)
  t266 = (v17940 * v17893)
  t267 = (v17956 + v17964)
  t268 = (v18460 * v16909)
  t269 = (v18468 & v18466)
  t270 = (0x54 + v18462)
  t271 = (v18477 & v18466)
  t272 = (v18462 >> 0x24)
  t273 = zext<?>(v18501)
  t274 = (v18502 << 0x24)
  t275 = (v18479 - v18517)
  t276 = (v18519 + v18510)
  t277 = (v18535 ^ v18537)
  t278 = (v18546 - v18539)
  t279 = (v18539 + v16296)
  t280 = (v18564 + v18556)
  t281 = (v18527 * v18574)
  t282 = (v18582 ^ v18537)
  t283 = (v18548 + v18591)
  t284 = (v18591 - v18584)
  t285 = (v18660 + v18603)
  t286 = (v18566 + v18828)
  t287 = (v18851 - v18853)
  t288 = (v18855 * v16417)
  t289 = (v18986 + v18584)
  t290 = (v18863 + v18984)
  t291 = (v19024 - v18863)
  t292 = (v19044 + v19042)
  t293 = (v19046 * v18574)
  t294 = (v18548 + v16313)
  t295 = (v19060 - v18828)
  t296 = (v19068 * v16460)
  t297 = zext<?>(v20382)
  t298 = concat(extract<63:8>(v20383), (extract<7:0>(v20380) ^ 0x1))
  t299 = zext<?>(v20396)
  t300 = zext<?>(v20403)
  t301 = (v20424 * v20404)
  t302 = (v20721 - v20432)
  t303 = (v20777 + v20729)
  t304 = zext<?>(v20789)
  t305 = (v20843 - v20432)
  t306 = (v20867 + v20859)
  t307 = (v20869 * v20790)
  t308 = zext<?>(v21152)
  t309 = concat(extract<63:8>(v21153), ((((~(v16379) & ~(v16383)) == 1) ? 0x1 : 0x0) & extract<7:0>(v20399)))
  t310 = (v21162 + v21146)
  t311 = (v21172 - v21164)
  t312 = zext<?>(v21183)
  t313 = (v21174 * v21184)
  t314 = (v21164 + v21197)
  t315 = (v21247 - v21239)
  t316 = (v21257 + v20919)
  t317 = (v21265 + v21146)
  t318 = (v21273 + v21197)
  t319 = (v21281 + v21293)
  t320 = (v22470 * v20404)
  t321 = (v22506 + v22502)
  t322 = (v22478 - v22502)
  t323 = (v22486 - v22502)
  t324 = (v22494 - v22502)
  t325 = (v22554 * v22570)
  t326 = (v22546 + v22572)
  t327 = (v22562 - v22572)
  t328 = (v22586 * v22600)
  t329 = (v22618 + v22584)
  t330 = (v22658 - v22660)
  t331 = (v22662 * v22598)
  t332 = (v22676 - v22660)
  t333 = (v22660 + v22670)
  t334 = (v22680 - v22670)
  t335 = zext<?>(v22728)
  t336 = zext<?>(v22733)
  t337 = (v22734 | v16447)
  t338 = (v22750 * v22752)
  t339 = (v22741 | v22760)
  t340 = (v22796 * v22752)
  t341 = (v22806 * v22798)
  t342 = (v22808 + v22754)
  t343 = (v22798 * v22748)
  t344 = (v22804 * v22802)
  t345 = (v22824 + v22820)
  t346 = (v22844 * v22802)
  t347 = (v22846 + v22820)
  t348 = (v22836 * v22598)
  t349 = (v22812 + v22858)
  t350 = (v22850 - v22858)
  t351 = (v22901 * v22903)
  t352 = (v22932 * v22934)
  t353 = (v22968 * v22934)
  t354 = (v22966 * v22934)
  t355 = (v23040 * v22934)
  t356 = (v23016 * v23062)
  t357 = (v23030 - v23064)
  t358 = (v23032 - v23064)
  t359 = (v23046 - v23064)
  t360 = (v23054 + v23064)
  t361 = (v23104 * v20790)
  t362 = (v23112 - v23128)
  t363 = (v23120 + v23128)
  t364 = (v23132 * v22600)
  t365 = (v23140 + v23148)
  t366 = concat(extract<63:8>(v22729), (v22727 | ((v16358 == 1) ? 0x1 : 0x0)))
  t367 = zext<?>(v23272)
  t368 = zext<?>(v23275)
  t369 = (v23285 * v23263)
  t370 = (v23292 + v23247)
  t371 = (v23334 * v23308)
  t372 = -(v23308)
  t373 = (v23348 + 0x1)
  t374 = (v23358 + v23348)
  t375 = (v23372 | v23062)
  t376 = (v23340 * v23374)
  t377 = (v23326 + v23392)
  t378 = (v23362 - v23392)
  t379 = (v23364 - v23392)
  t380 = (v23404 * v21184)
  t381 = (v23396 + v23420)
  t382 = (v23412 - v23420)
  t383 = extract<63:56>(v2059)
  t384 = extract<55:48>(v2059)
  t385 = extract<47:40>(v2059)
  t386 = extract<39:32>(v2059)
  t387 = extract<31:24>(v2059)
  t388 = extract<23:16>(v2059)
  t389 = extract<15:8>(v2059)
  t390 = extract<63:56>(v2050)
  t391 = extract<55:48>(v2050)
  t392 = extract<47:40>(v2050)
  t393 = extract<39:32>(v2050)
  t394 = extract<31:24>(v2050)
  t395 = extract<23:16>(v2050)
  t396 = extract<15:8>(v2050)
  t397 = extract<63:56>(v2056)
  t398 = extract<55:48>(v2056)
  t399 = extract<47:40>(v2056)
  t400 = extract<39:32>(v2056)
  t401 = extract<31:24>(v2056)
  t402 = extract<23:16>(v2056)
  t403 = extract<15:8>(v2056)
  t404 = extract<63:56>(v2048)
  t405 = extract<55:48>(v2048)
  t406 = extract<47:40>(v2048)
  t407 = extract<39:32>(v2048)
  t408 = extract<31:24>(v2048)
  t409 = extract<23:16>(v2048)
  t410 = extract<15:8>(v2048)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<63:56>(v2055)
  t419 = extract<55:48>(v2055)
  t420 = extract<47:40>(v2055)
  t421 = extract<39:32>(v2055)
  t422 = extract<31:24>(v2055)
  t423 = extract<23:16>(v2055)
  t424 = extract<15:8>(v2055)
  t425 = extract<63:56>(v2054)
  t426 = extract<55:48>(v2054)
  t427 = extract<47:40>(v2054)
  t428 = extract<39:32>(v2054)
  t429 = extract<31:24>(v2054)
  t430 = extract<23:16>(v2054)
  t431 = extract<15:8>(v2054)
  t432 = extract<63:56>(v2051)
  t433 = extract<55:48>(v2051)
  t434 = extract<47:40>(v2051)
  t435 = extract<39:32>(v2051)
  t436 = extract<31:24>(v2051)
  t437 = extract<23:16>(v2051)
  t438 = extract<15:8>(v2051)
  t439 = extract<63:56>(v2247)
  t440 = extract<55:48>(v2247)
  t441 = extract<47:40>(v2247)
  t442 = extract<39:32>(v2247)
  t443 = extract<31:24>(v2247)
  t444 = extract<23:16>(v2247)
  t445 = extract<15:8>(v2247)
  t446 = extract<63:56>(v2058)
  t447 = extract<55:48>(v2058)
  t448 = extract<47:40>(v2058)
  t449 = extract<39:32>(v2058)
  t450 = extract<31:24>(v2058)
  t451 = extract<23:16>(v2058)
  t452 = extract<15:8>(v2058)
  t453 = extract<63:56>(v2053)
  t454 = extract<55:48>(v2053)
  t455 = extract<47:40>(v2053)
  t456 = extract<39:32>(v2053)
  t457 = extract<31:24>(v2053)
  t458 = extract<23:16>(v2053)
  t459 = extract<15:8>(v2053)
  t460 = extract<63:56>(v2057)
  t461 = extract<55:48>(v2057)
  t462 = extract<47:40>(v2057)
  t463 = extract<39:32>(v2057)
  t464 = extract<31:24>(v2057)
  t465 = extract<23:16>(v2057)
  t466 = extract<15:8>(v2057)
  t467 = extract<63:56>(v3468)
  t468 = extract<55:48>(v3468)
  t469 = extract<47:40>(v3468)
  t470 = extract<39:32>(v3468)
  t471 = extract<31:24>(v3468)
  t472 = extract<23:16>(v3468)
  t473 = extract<15:8>(v3468)
  t474 = extract<63:56>(v3481)
  t475 = extract<55:48>(v3481)
  t476 = extract<47:40>(v3481)
  t477 = extract<39:32>(v3481)
  t478 = extract<31:24>(v3481)
  t479 = extract<23:16>(v3481)
  t480 = extract<15:8>(v3481)
  t481 = extract<63:56>(v3494)
  t482 = extract<55:48>(v3494)
  t483 = extract<47:40>(v3494)
  t484 = extract<39:32>(v3494)
  t485 = extract<31:24>(v3494)
  t486 = extract<23:16>(v3494)
  t487 = extract<15:8>(v3494)
  t488 = extract<63:56>(v3509)
  t489 = extract<55:48>(v3509)
  t490 = extract<47:40>(v3509)
  t491 = extract<39:32>(v3509)
  t492 = extract<31:24>(v3509)
  t493 = extract<23:16>(v3509)
  t494 = extract<15:8>(v3509)
  t495 = extract<63:56>(v3522)
  t496 = extract<55:48>(v3522)
  t497 = extract<47:40>(v3522)
  t498 = extract<39:32>(v3522)
  t499 = extract<31:24>(v3522)
  t500 = extract<23:16>(v3522)
  t501 = extract<15:8>(v3522)
  t502 = extract<63:56>(v3671)
  t503 = extract<55:48>(v3671)
  t504 = extract<47:40>(v3671)
  t505 = extract<39:32>(v3671)
  t506 = extract<31:24>(v3671)
  t507 = extract<23:16>(v3671)
  t508 = extract<15:8>(v3671)
  t509 = extract<63:56>(v3690)
  t510 = extract<55:48>(v3690)
  t511 = extract<47:40>(v3690)
  t512 = extract<39:32>(v3690)
  t513 = extract<31:24>(v3690)
  t514 = extract<23:16>(v3690)
  t515 = extract<15:8>(v3690)
  t516 = extract<63:56>(v7171)
  t517 = extract<55:48>(v7171)
  t518 = extract<47:40>(v7171)
  t519 = extract<39:32>(v7171)
  t520 = extract<31:24>(v7171)
  t521 = extract<23:16>(v7171)
  t522 = extract<15:8>(v7171)
  t523 = extract<63:56>(v7243)
  t524 = extract<55:48>(v7243)
  t525 = extract<47:40>(v7243)
  t526 = extract<39:32>(v7243)
  t527 = extract<31:24>(v7243)
  t528 = extract<23:16>(v7243)
  t529 = extract<15:8>(v7243)
  t530 = extract<63:56>(v7280)
  t531 = extract<55:48>(v7280)
  t532 = extract<47:40>(v7280)
  t533 = extract<39:32>(v7280)
  t534 = extract<31:24>(v7280)
  t535 = extract<23:16>(v7280)
  t536 = extract<15:8>(v7280)
  t537 = extract<63:56>(v7303)
  t538 = extract<55:48>(v7303)
  t539 = extract<47:40>(v7303)
  t540 = extract<39:32>(v7303)
  t541 = extract<31:24>(v7303)
  t542 = extract<23:16>(v7303)
  t543 = extract<15:8>(v7303)
  t544 = extract<63:56>(v6944)
  t545 = extract<55:48>(v6944)
  t546 = extract<47:40>(v6944)
  t547 = extract<39:32>(v6944)
  t548 = extract<31:24>(v6944)
  t549 = extract<23:16>(v6944)
  t550 = extract<15:8>(v6944)
  t551 = extract<63:56>(v7885)
  t552 = extract<55:48>(v7885)
  t553 = extract<47:40>(v7885)
  t554 = extract<39:32>(v7885)
  t555 = extract<31:24>(v7885)
  t556 = extract<23:16>(v7885)
  t557 = extract<15:8>(v7885)
  t558 = extract<63:56>(v8125)
  t559 = extract<55:48>(v8125)
  t560 = extract<47:40>(v8125)
  t561 = extract<39:32>(v8125)
  t562 = extract<31:24>(v8125)
  t563 = extract<23:16>(v8125)
  t564 = extract<15:8>(v8125)
  t565 = extract<63:56>(v8230)
  t566 = extract<55:48>(v8230)
  t567 = extract<47:40>(v8230)
  t568 = extract<39:32>(v8230)
  t569 = extract<31:24>(v8230)
  t570 = extract<23:16>(v8230)
  t571 = extract<15:8>(v8230)
  t572 = extract<63:56>(v9063)
  t573 = extract<55:48>(v9063)
  t574 = extract<47:40>(v9063)
  t575 = extract<39:32>(v9063)
  t576 = extract<31:24>(v9063)
  t577 = extract<23:16>(v9063)
  t578 = extract<15:8>(v9063)
  t579 = extract<63:56>(v9703)
  t580 = extract<55:48>(v9703)
  t581 = extract<47:40>(v9703)
  t582 = extract<39:32>(v9703)
  t583 = extract<31:24>(v9703)
  t584 = extract<23:16>(v9703)
  t585 = extract<15:8>(v9703)
  t586 = extract<63:56>(v10014)
  t587 = extract<55:48>(v10014)
  t588 = extract<47:40>(v10014)
  t589 = extract<39:32>(v10014)
  t590 = extract<31:24>(v10014)
  t591 = extract<23:16>(v10014)
  t592 = extract<15:8>(v10014)
  t593 = extract<63:56>(v10027)
  t594 = extract<55:48>(v10027)
  t595 = extract<47:40>(v10027)
  t596 = extract<39:32>(v10027)
  t597 = extract<31:24>(v10027)
  t598 = extract<23:16>(v10027)
  t599 = extract<15:8>(v10027)
  t600 = extract<63:56>(v10040)
  t601 = extract<55:48>(v10040)
  t602 = extract<47:40>(v10040)
  t603 = extract<39:32>(v10040)
  t604 = extract<31:24>(v10040)
  t605 = extract<23:16>(v10040)
  t606 = extract<15:8>(v10040)
  t607 = extract<63:56>(v10053)
  t608 = extract<55:48>(v10053)
  t609 = extract<47:40>(v10053)
  t610 = extract<39:32>(v10053)
  t611 = extract<31:24>(v10053)
  t612 = extract<23:16>(v10053)
  t613 = extract<15:8>(v10053)
  t614 = extract<63:56>(v10070)
  t615 = extract<55:48>(v10070)
  t616 = extract<47:40>(v10070)
  t617 = extract<39:32>(v10070)
  t618 = extract<31:24>(v10070)
  t619 = extract<23:16>(v10070)
  t620 = extract<15:8>(v10070)
  t621 = extract<63:56>(v10083)
  t622 = extract<55:48>(v10083)
  t623 = extract<47:40>(v10083)
  t624 = extract<39:32>(v10083)
  t625 = extract<31:24>(v10083)
  t626 = extract<23:16>(v10083)
  t627 = extract<15:8>(v10083)
  t628 = extract<63:56>(v10109)
  t629 = extract<55:48>(v10109)
  t630 = extract<47:40>(v10109)
  t631 = extract<39:32>(v10109)
  t632 = extract<31:24>(v10109)
  t633 = extract<23:16>(v10109)
  t634 = extract<15:8>(v10109)
  t635 = extract<63:56>(v10122)
  t636 = extract<55:48>(v10122)
  t637 = extract<47:40>(v10122)
  t638 = extract<39:32>(v10122)
  t639 = extract<31:24>(v10122)
  t640 = extract<23:16>(v10122)
  t641 = extract<15:8>(v10122)
  t642 = extract<63:56>(v10174)
  t643 = extract<55:48>(v10174)
  t644 = extract<47:40>(v10174)
  t645 = extract<39:32>(v10174)
  t646 = extract<31:24>(v10174)
  t647 = extract<23:16>(v10174)
  t648 = extract<15:8>(v10174)
  t649 = extract<63:56>(v10832)
  t650 = extract<55:48>(v10832)
  t651 = extract<47:40>(v10832)
  t652 = extract<39:32>(v10832)
  t653 = extract<31:24>(v10832)
  t654 = extract<23:16>(v10832)
  t655 = extract<15:8>(v10832)
  t656 = extract<63:56>(v12056)
  t657 = extract<55:48>(v12056)
  t658 = extract<47:40>(v12056)
  t659 = extract<39:32>(v12056)
  t660 = extract<31:24>(v12056)
  t661 = extract<23:16>(v12056)
  t662 = extract<15:8>(v12056)
  t663 = extract<63:56>(v12301)
  t664 = extract<55:48>(v12301)
  t665 = extract<47:40>(v12301)
  t666 = extract<39:32>(v12301)
  t667 = extract<31:24>(v12301)
  t668 = extract<23:16>(v12301)
  t669 = extract<15:8>(v12301)
  t670 = (v12396 - v12403)
  t671 = (extract<31:0>(v12415) & extract<31:0>(v12343))
  t672 = extract<63:56>(v12418)
  t673 = extract<55:48>(v12418)
  t674 = extract<47:40>(v12418)
  t675 = extract<39:32>(v12418)
  t676 = extract<31:24>(v12417)
  t677 = extract<23:16>(v12417)
  t678 = extract<15:8>(v12417)
  t679 = extract<63:56>(v12697)
  t680 = extract<55:48>(v12697)
  t681 = extract<47:40>(v12697)
  t682 = extract<39:32>(v12697)
  t683 = extract<31:24>(v12697)
  t684 = extract<23:16>(v12697)
  t685 = extract<15:8>(v12697)
  t686 = extract<63:56>(v13557)
  t687 = extract<55:48>(v13557)
  t688 = extract<47:40>(v13557)
  t689 = extract<39:32>(v13557)
  t690 = extract<31:24>(v13557)
  t691 = extract<23:16>(v13557)
  t692 = extract<15:8>(v13557)
  t693 = extract<63:56>(v13693)
  t694 = extract<55:48>(v13693)
  t695 = extract<47:40>(v13693)
  t696 = extract<39:32>(v13693)
  t697 = extract<31:24>(v13693)
  t698 = extract<23:16>(v13693)
  t699 = extract<15:8>(v13693)
  t700 = (extract<31:0>(v13860) & 0x1)
  t701 = extract<63:56>(v14022)
  t702 = extract<55:48>(v14022)
  t703 = extract<47:40>(v14022)
  t704 = extract<39:32>(v14022)
  t705 = extract<31:24>(v14014)
  t706 = extract<23:16>(v14014)
  t707 = extract<15:8>(v14014)
  t708 = extract<63:56>(v14142)
  t709 = extract<55:48>(v14142)
  t710 = extract<47:40>(v14142)
  t711 = extract<39:32>(v14142)
  t712 = extract<31:24>(v14142)
  t713 = extract<23:16>(v14142)
  t714 = extract<15:8>(v14142)
  t715 = extract<63:56>(v14177)
  t716 = extract<55:48>(v14177)
  t717 = extract<47:40>(v14177)
  t718 = extract<39:32>(v14177)
  t719 = extract<31:24>(v14177)
  t720 = extract<23:16>(v14177)
  t721 = extract<15:8>(v14177)
  t722 = extract<63:56>(v14712)
  t723 = extract<55:48>(v14712)
  t724 = extract<47:40>(v14712)
  t725 = extract<39:32>(v14712)
  t726 = extract<31:24>(v14712)
  t727 = extract<23:16>(v14712)
  t728 = extract<15:8>(v14712)
  t729 = extract<63:56>(v14124)
  t730 = extract<55:48>(v14124)
  t731 = extract<47:40>(v14124)
  t732 = extract<39:32>(v14124)
  t733 = extract<31:24>(v14124)
  t734 = extract<23:16>(v14124)
  t735 = extract<15:8>(v14124)
  t736 = extract<63:56>(v14749)
  t737 = extract<55:48>(v14749)
  t738 = extract<47:40>(v14749)
  t739 = extract<39:32>(v14749)
  t740 = extract<31:24>(v14749)
  t741 = extract<23:16>(v14749)
  t742 = extract<15:8>(v14749)
  t743 = extract<63:56>(v14762)
  t744 = extract<55:48>(v14762)
  t745 = extract<47:40>(v14762)
  t746 = extract<39:32>(v14762)
  t747 = extract<31:24>(v14762)
  t748 = extract<23:16>(v14762)
  t749 = extract<15:8>(v14762)
  t750 = extract<63:56>(v14686)
  t751 = extract<55:48>(v14686)
  t752 = extract<47:40>(v14686)
  t753 = extract<39:32>(v14686)
  t754 = extract<31:24>(v14686)
  t755 = extract<23:16>(v14686)
  t756 = extract<15:8>(v14686)
  t757 = extract<63:56>(v14889)
  t758 = extract<55:48>(v14889)
  t759 = extract<47:40>(v14889)
  t760 = extract<39:32>(v14889)
  t761 = extract<31:24>(v14889)
  t762 = extract<23:16>(v14889)
  t763 = extract<15:8>(v14889)
  t764 = extract<63:56>(v14976)
  t765 = extract<55:48>(v14976)
  t766 = extract<47:40>(v14976)
  t767 = extract<39:32>(v14976)
  t768 = extract<31:24>(v14976)
  t769 = extract<23:16>(v14976)
  t770 = extract<15:8>(v14976)
  t771 = extract<63:56>(v15169)
  t772 = extract<55:48>(v15169)
  t773 = extract<47:40>(v15169)
  t774 = extract<39:32>(v15169)
  t775 = extract<31:24>(v15169)
  t776 = extract<23:16>(v15169)
  t777 = extract<15:8>(v15169)
  t778 = extract<63:56>(v15230)
  t779 = extract<55:48>(v15230)
  t780 = extract<47:40>(v15230)
  t781 = extract<39:32>(v15230)
  t782 = extract<31:24>(v15230)
  t783 = extract<23:16>(v15230)
  t784 = extract<15:8>(v15230)
  t785 = extract<63:56>(v15635)
  t786 = extract<55:48>(v15635)
  t787 = extract<47:40>(v15635)
  t788 = extract<39:32>(v15635)
  t789 = extract<31:24>(v15635)
  t790 = extract<23:16>(v15635)
  t791 = extract<15:8>(v15635)
  t792 = extract<63:56>(v15999)
  t793 = extract<55:48>(v15999)
  t794 = extract<47:40>(v15999)
  t795 = extract<39:32>(v15999)
  t796 = extract<31:24>(v15999)
  t797 = extract<23:16>(v15999)
  t798 = extract<15:8>(v15999)
  t799 = extract<63:56>(v16269)
  t800 = extract<55:48>(v16269)
  t801 = extract<47:40>(v16269)
  t802 = extract<39:32>(v16269)
  t803 = extract<31:24>(v16269)
  t804 = extract<23:16>(v16269)
  t805 = extract<15:8>(v16269)
  t806 = (v16300 - v16354)
  t807 = ((v16358 == 1) ? 0x1 : 0x0)
  t808 = (v16300 - v16368)
  t809 = (v16300 - v16400)
  t810 = (v16300 - v16430)
  t811 = extract<63:56>(v16460)
  t812 = extract<55:48>(v16460)
  t813 = extract<47:40>(v16460)
  t814 = extract<39:32>(v16460)
  t815 = extract<31:24>(v16460)
  t816 = extract<23:16>(v16460)
  t817 = extract<15:8>(v16460)
  t818 = extract<63:56>(v16844)
  t819 = extract<55:48>(v16844)
  t820 = extract<47:40>(v16844)
  t821 = extract<39:32>(v16844)
  t822 = extract<31:24>(v16844)
  t823 = extract<23:16>(v16844)
  t824 = extract<15:8>(v16844)
  t825 = extract<63:56>(v16870)
  t826 = extract<55:48>(v16870)
  t827 = extract<47:40>(v16870)
  t828 = extract<39:32>(v16870)
  t829 = extract<31:24>(v16870)
  t830 = extract<23:16>(v16870)
  t831 = extract<15:8>(v16870)
  t832 = extract<63:56>(v16883)
  t833 = extract<55:48>(v16883)
  t834 = extract<47:40>(v16883)
  t835 = extract<39:32>(v16883)
  t836 = extract<31:24>(v16883)
  t837 = extract<23:16>(v16883)
  t838 = extract<15:8>(v16883)
  t839 = extract<63:56>(v16896)
  t840 = extract<55:48>(v16896)
  t841 = extract<47:40>(v16896)
  t842 = extract<39:32>(v16896)
  t843 = extract<31:24>(v16896)
  t844 = extract<23:16>(v16896)
  t845 = extract<15:8>(v16896)
  t846 = extract<63:56>(v16909)
  t847 = extract<55:48>(v16909)
  t848 = extract<47:40>(v16909)
  t849 = extract<39:32>(v16909)
  t850 = extract<31:24>(v16909)
  t851 = extract<23:16>(v16909)
  t852 = extract<15:8>(v16909)
  t853 = extract<63:56>(v16935)
  t854 = extract<55:48>(v16935)
  t855 = extract<47:40>(v16935)
  t856 = extract<39:32>(v16935)
  t857 = extract<31:24>(v16935)
  t858 = extract<23:16>(v16935)
  t859 = extract<15:8>(v16935)
  t860 = extract<63:56>(v16961)
  t861 = extract<55:48>(v16961)
  t862 = extract<47:40>(v16961)
  t863 = extract<39:32>(v16961)
  t864 = extract<31:24>(v16961)
  t865 = extract<23:16>(v16961)
  t866 = extract<15:8>(v16961)
  t867 = extract<63:56>(v16974)
  t868 = extract<55:48>(v16974)
  t869 = extract<47:40>(v16974)
  t870 = extract<39:32>(v16974)
  t871 = extract<31:24>(v16974)
  t872 = extract<23:16>(v16974)
  t873 = extract<15:8>(v16974)
  t874 = extract<63:56>(v16987)
  t875 = extract<55:48>(v16987)
  t876 = extract<47:40>(v16987)
  t877 = extract<39:32>(v16987)
  t878 = extract<31:24>(v16987)
  t879 = extract<23:16>(v16987)
  t880 = extract<15:8>(v16987)
  t881 = extract<63:56>(v16300)
  t882 = extract<55:48>(v16300)
  t883 = extract<47:40>(v16300)
  t884 = extract<39:32>(v16300)
  t885 = extract<31:24>(v16300)
  t886 = extract<23:16>(v16300)
  t887 = extract<15:8>(v16300)
  t888 = (v18479 - v18470)
  t889 = (extract<31:0>(v18486) + zext<?>(v18495))
  t890 = extract<63:56>(v18832)
  t891 = extract<55:48>(v18832)
  t892 = extract<47:40>(v18832)
  t893 = extract<39:32>(v18832)
  t894 = extract<31:24>(v18832)
  t895 = extract<23:16>(v18832)
  t896 = extract<15:8>(v18832)
  t897 = extract<63:56>(v19076)
  t898 = extract<55:48>(v19076)
  t899 = extract<47:40>(v19076)
  t900 = extract<39:32>(v19076)
  t901 = extract<31:24>(v19076)
  t902 = extract<23:16>(v19076)
  t903 = extract<15:8>(v19076)
  t904 = extract<31:0>(v20380)
  t905 = (extract<7:0>(v20380) ^ 0x1)
  t906 = (v20396 & extract<31:0>(v20401))
  t907 = extract<63:56>(v20404)
  t908 = extract<55:48>(v20404)
  t909 = extract<47:40>(v20404)
  t910 = extract<39:32>(v20404)
  t911 = extract<31:24>(v20403)
  t912 = extract<23:16>(v20403)
  t913 = extract<15:8>(v20403)
  t914 = (0x1 & extract<31:0>(v20401))
  t915 = extract<63:56>(v20790)
  t916 = extract<55:48>(v20790)
  t917 = extract<47:40>(v20790)
  t918 = extract<39:32>(v20790)
  t919 = extract<31:24>(v20789)
  t920 = extract<23:16>(v20789)
  t921 = extract<15:8>(v20789)
  t922 = extract<31:0>(v21150)
  t923 = ((((~(v16379) & ~(v16383)) == 1) ? 0x1 : 0x0) & extract<7:0>(v20399))
  t924 = zext<?>(v21182)
  t925 = extract<63:56>(v21184)
  t926 = extract<55:48>(v21184)
  t927 = extract<47:40>(v21184)
  t928 = extract<39:32>(v21184)
  t929 = extract<31:24>(v21183)
  t930 = extract<23:16>(v21183)
  t931 = extract<15:8>(v21183)
  t932 = extract<63:56>(v21303)
  t933 = extract<55:48>(v21303)
  t934 = extract<47:40>(v21303)
  t935 = extract<39:32>(v21303)
  t936 = extract<31:24>(v21303)
  t937 = extract<23:16>(v21303)
  t938 = extract<15:8>(v21303)
  t939 = extract<63:56>(v22600)
  t940 = extract<55:48>(v22600)
  t941 = extract<47:40>(v22600)
  t942 = extract<39:32>(v22600)
  t943 = extract<63:56>(v22708)
  t944 = extract<55:48>(v22708)
  t945 = extract<47:40>(v22708)
  t946 = extract<39:32>(v22708)
  t947 = extract<31:24>(v22708)
  t948 = extract<23:16>(v22708)
  t949 = extract<15:8>(v22708)
  t950 = zext<?>(v22727)
  t951 = (v22728 & 0x1)
  t952 = extract<63:56>(v22760)
  t953 = extract<55:48>(v22760)
  t954 = extract<47:40>(v22760)
  t955 = extract<39:32>(v22760)
  t956 = extract<63:56>(v22778)
  t957 = extract<55:48>(v22778)
  t958 = extract<47:40>(v22778)
  t959 = extract<39:32>(v22778)
  t960 = extract<31:24>(v22778)
  t961 = extract<23:16>(v22778)
  t962 = extract<15:8>(v22778)
  t963 = extract<63:56>(v22882)
  t964 = extract<55:48>(v22882)
  t965 = extract<47:40>(v22882)
  t966 = extract<39:32>(v22882)
  t967 = extract<31:24>(v22882)
  t968 = extract<23:16>(v22882)
  t969 = extract<15:8>(v22882)
  t970 = extract<63:56>(v22913)
  t971 = extract<55:48>(v22913)
  t972 = extract<47:40>(v22913)
  t973 = extract<39:32>(v22913)
  t974 = extract<31:24>(v22913)
  t975 = extract<23:16>(v22913)
  t976 = extract<15:8>(v22913)
  t977 = (v22727 | ((v16358 == 1) ? 0x1 : 0x0))
  t978 = zext<?>(v23271)
  t979 = (v23272 & 0x1)
  t980 = extract<63:56>(v23374)
  t981 = extract<55:48>(v23374)
  t982 = extract<47:40>(v23374)
  t983 = extract<39:32>(v23374)
  t984 = extract<31:24>(v23374)
  t985 = extract<23:16>(v23374)
  t986 = extract<15:8>(v23374)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181054720: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180591bdf: mov rbp, rsp
    rbp = v2783;

    // 0x180591be9: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x180591bf1: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180591c1c: mov r13, rdx
    r13 = v2840;

    // 0x180591c38: mov rbx, rdx
    rbx = v2872;

    // 0x180591c4d: mov rsi, rdi
    rsi = v2805;

    // 0x180591c50: mov r8, rdi
    r8 = v2805;

    // 0x180591c69: mov rsi, r8
    rsi = v2909;

    // 0x180591c6c: mov rdx, r8
    rdx = v2909;

    // 0x180591c93: mov r9, rsi
    r9 = v2964;

    // 0x180591c96: mov r10, rsi
    r10 = v2964;

    // 0x180591ca0: mov rcx, r9
    rcx = v3015;

    // 0x180591ca7: mov rsi, r9
    rsi = v3015;

    // 0x180591cc8: mov rdi, r10
    rdi = v3006;

    // 0x180591cd2: mov rcx, rdi
    rcx = v3080;

    // 0x180591cd9: mov r8, rdi
    r8 = v3080;

    // 0x180591ced: mov r14, r8
    r14 = v3116;

    // 0x180591cfa: mov r9, r10
    r9 = v3006;

    // 0x180591cfd: mov r8, r10
    r8 = v3006;

    // 0x180591d0e: mov rcx, r9
    rcx = v3153;

    // 0x180591d15: mov r10, r9
    r10 = v3153;

    // 0x180591d63: mov r10, r8
    r10 = v3133;

    // 0x180591d6d: mov rcx, r10
    rcx = v3266;

    // 0x180591d74: mov r11, r10
    r11 = v3266;

    // 0x180591dae: mov rcx, rax
    rcx = v3349;

    // 0x180591db1: mov r14, rax
    r14 = v3349;

    // 0x180591db7: add rdx, rsi
    rdx = v3051;

    // 0x180591dba: sub rcx, rsi
    rcx = v3355;

    // 0x180591dbd: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180591de0: mov r9, rax
    r9 = v3392;

    // 0x180591dfa: imul rcx, rbx
    rcx = v3371;

    // 0x180591dfe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180591e09: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180591e12: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180591e21: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180591e30: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180591e38: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180591e47: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180591e56: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180591e83: mov rbx, qword ptr [r12 + 0x38]
    rbx = v2050;

    // 0x180591e88: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180591e9e: mov rcx, rdi
    rcx = v3507;

    // 0x180591ea1: mov r11, rdi
    r11 = v3507;

    // 0x180591ec5: mov rdx, r15
    rdx = v2807;

    // 0x180591edc: add rbx, r9
    rbx = t1;

    // 0x180591ee3: add r8, rsi
    r8 = t2;

    // 0x180591eed: imul r14, r13
    r14 = v3622;

    // 0x180591f1f: mov r8, rax
    r8 = v3756;

    // 0x180591f33: mov rsi, r10
    rsi = v3578;

    // 0x180591f36: xor rsi, rax
    rsi = v3777;

    // 0x180591f3d: mov rcx, rsi
    rcx = v3788;

    // 0x180591f44: mov r9, rsi
    r9 = v3788;

    // 0x180591f5f: mov rsi, r10
    rsi = v3578;

    // 0x180591f62: xor rsi, rax
    rsi = v3828;

    // 0x180591f69: mov rcx, rsi
    rcx = v3839;

    // 0x180591f70: mov r15, rsi
    r15 = v3839;

    // 0x180591f9b: mov rsi, r10
    rsi = v3578;

    // 0x180591f9e: xor rsi, rax
    rsi = v3895;

    // 0x180591fa5: mov rcx, rsi
    rcx = v3906;

    // 0x180591fac: mov r15, rsi
    r15 = v3906;

    // 0x180591fff: movq xmm1, r8
    zmm1 = 0x0;

    // 0x180592004: punpcklqdq xmm0, xmm1
    zmm0 = 0x0;

    // 0x180592019: mov r8, r10
    r8 = v3578;

    // 0x18059201c: xor r8, r15
    r8 = v4036;

    // 0x180592023: mov rcx, r8
    rcx = v4047;

    // 0x18059202a: mov rdx, r8
    rdx = v4047;

    // 0x180592073: or rdx, rcx
    rdx = v4158;

    // 0x18059207d: mov rcx, rdx
    rcx = v4171;

    // 0x180592080: or rcx, qword ptr [rbp - 0x18]
    rcx = v4189;

    // 0x180592084: imul rcx, r11
    rcx = v3986;

    // 0x180592094: imul r12, qword ptr [rbp - 0x10]
    r12 = v4218;

    // 0x1805920a3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2807;

    // 0x1805920c4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2840;

    // 0x1805920cb: imul rdx, r11
    rdx = v4267;

    // 0x180592103: imul rdx, r11
    rdx = v4344;

    // 0x180592139: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3379;

    // 0x18059217a: mov rdi, r10
    rdi = v3578;

    // 0x18059217d: xor rdi, rdx
    rdi = v4462;

    // 0x180592184: mov rcx, rdi
    rcx = v4473;

    // 0x18059218b: mov r8, rdi
    r8 = v4473;

    // 0x1805921ac: imul r14, r11
    r14 = v4427;

    // 0x1805921b0: imul rax, r11
    rax = v4454;

    // 0x1805921b4: mov r12, r11
    r12 = v4291;

    // 0x1805921bf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4023;

    // 0x1805921d3: mov rbx, r10
    rbx = v3578;

    // 0x1805921d6: xor rbx, r11
    rbx = v4569;

    // 0x1805921dd: mov rcx, rbx
    rcx = v4580;

    // 0x1805921e4: mov rdi, rbx
    rdi = v4580;

    // 0x1805921f8: mov r8, r10
    r8 = v3578;

    // 0x1805921fb: xor r8, rdx
    r8 = v4609;

    // 0x180592202: mov rcx, r8
    rcx = v4620;

    // 0x180592209: mov r9, r8
    r9 = v4620;

    // 0x18059223b: mov r8, r10
    r8 = v3578;

    // 0x18059223e: xor r8, rdi
    r8 = v4687;

    // 0x180592245: mov rcx, r8
    rcx = v4698;

    // 0x18059224c: mov r11, r8
    r11 = v4698;

    // 0x18059227a: xor r10, rdx
    r10 = v4761;

    // 0x180592281: mov rcx, r10
    rcx = v4770;

    // 0x180592288: mov r8, r10
    r8 = v4770;

    // 0x1805922b1: mov r9, rdx
    r9 = v4840;

    // 0x1805922be: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3006;

    // 0x1805922cc: mov rcx, rdi
    rcx = v4855;

    // 0x1805922d3: mov r8, rdi
    r8 = v4855;

    // 0x1805922e1: mov r11, r9
    r11 = v4884;

    // 0x180592307: sub r9, rsi
    r9 = v4924;

    // 0x180592314: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3535;

    // 0x18059231b: mov r8, r10
    r8 = v4953;

    // 0x18059231e: xor r8, rdi
    r8 = v4951;

    // 0x180592325: mov rcx, r8
    rcx = v4964;

    // 0x18059232c: mov rdx, r8
    rdx = v4964;

    // 0x18059233a: add r9, rsi
    r9 = v4565;

    // 0x18059234e: mov r8, r10
    r8 = v4953;

    // 0x180592351: mov r11, r10
    r11 = v4953;

    // 0x180592354: xor r8, rdi
    r8 = v5016;

    // 0x18059235b: mov rcx, r8
    rcx = v5029;

    // 0x180592362: mov rsi, r8
    rsi = v5029;

    // 0x180592380: mov r8, r10
    r8 = v4953;

    // 0x180592383: xor r8, rdi
    r8 = v5076;

    // 0x18059238a: mov rcx, r8
    rcx = v5087;

    // 0x180592391: mov r10, r8
    r10 = v5087;

    // 0x1805923bf: mov rdi, r13
    rdi = v4240;

    // 0x1805923cd: mov r15, r13
    r15 = v4240;

    // 0x1805923d0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2872;

    // 0x1805923e5: sub rdi, r9
    rdi = v5191;

    // 0x1805923e8: imul rdi, r8
    rdi = v5193;

    // 0x1805923ec: mov r13, rdi
    r13 = v5201;

    // 0x180592400: mov r8, r11
    r8 = v5020;

    // 0x180592403: mov r10, r11
    r10 = v5020;

    // 0x180592406: xor r10, rdi
    r10 = v5216;

    // 0x18059240d: mov rcx, r10
    rcx = v5229;

    // 0x180592414: mov r11, r10
    r11 = v5229;

    // 0x180592425: mov rdi, rbx
    rdi = v5171;

    // 0x180592458: mov r14, rcx
    r14 = v5307;

    // 0x180592469: mov rsi, r8
    rsi = v5218;

    // 0x18059246c: xor rsi, rax
    rsi = v5327;

    // 0x180592473: mov rcx, rsi
    rcx = v5338;

    // 0x18059247a: mov rdi, rsi
    rdi = v5338;

    // 0x180592495: mov rax, rdi
    rax = v5378;

    // 0x180592498: sub rax, r9
    rax = v5396;

    // 0x18059249e: mov r8, r13
    r8 = v5205;

    // 0x1805924bc: mov rdx, r10
    rdx = v5297;

    // 0x1805924c2: mov rdi, rbx
    rdi = v5299;

    // 0x1805924c5: mov rsi, rbx
    rsi = v5299;

    // 0x1805924ce: mov rcx, rdx
    rcx = v5439;

    // 0x1805924d1: mov rbx, rdx
    rbx = v5439;

    // 0x1805924db: sub rcx, rdi
    rcx = v5467;

    // 0x1805924de: mov r13, rdi
    r13 = v5448;

    // 0x1805924e8: mov rdx, r11
    rdx = v5429;

    // 0x1805924f3: mov rax, r12
    rax = v4538;

    // 0x1805924fc: lea rdi, [r8 + rdx]
    rdi = v5414;

    // 0x180592500: add rdi, r9
    rdi = v5538;

    // 0x180592518: imul r8, rdx
    r8 = v5550;

    // 0x18059251c: mov rdx, rbx
    rdx = v5469;

    // 0x180592523: mov r11, r13
    r11 = v5490;

    // 0x18059253e: or rdx, rcx
    rdx = v5503;

    // 0x18059254b: mov r10, rdx
    r10 = v5640;

    // 0x18059254e: mov r12, rdx
    r12 = v5640;

    // 0x180592551: xor r10, rsi
    r10 = v5647;

    // 0x180592558: mov rcx, r10
    rcx = v5660;

    // 0x18059255f: mov r11, r10
    r11 = v5660;

    // 0x180592576: mov r14, rdx
    r14 = v5640;

    // 0x180592579: xor r14, r10
    r14 = v5696;

    // 0x180592580: mov rcx, r14
    rcx = v5707;

    // 0x180592587: mov r15, r14
    r15 = v5707;

    // 0x1805925b5: mov r14, rcx
    r14 = v5785;

    // 0x1805925c9: mov rdx, r12
    rdx = v5651;

    // 0x1805925cc: mov r10, r12
    r10 = v5651;

    // 0x1805925cf: xor r10, rsi
    r10 = v5800;

    // 0x1805925d6: mov rcx, r10
    rcx = v5813;

    // 0x1805925dd: mov r15, r10
    r15 = v5813;

    // 0x180592614: mov r15, r12
    r15 = v5651;

    // 0x18059261e: xor r15, r10
    r15 = v5886;

    // 0x180592625: mov rcx, r15
    rcx = v5908;

    // 0x18059262c: mov r13, r15
    r13 = v5908;

    // 0x180592646: mov r14, rax
    r14 = v5527;

    // 0x180592670: xor rdx, r15
    rdx = v6000;

    // 0x180592677: mov rcx, rdx
    rcx = v6009;

    // 0x18059267e: mov rax, rdx
    rax = v6009;

    // 0x180592699: mov r13, rax
    r13 = v6049;

    // 0x18059269c: sub r13, r9
    r13 = v6067;

    // 0x1805926a3: sub r13, qword ptr [rbp - 0x20]
    r13 = v6077;

    // 0x1805926b4: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3535;

    // 0x1805926bb: mov r15, rsi
    r15 = v6103;

    // 0x1805926be: xor r15, rdx
    r15 = v6101;

    // 0x1805926c5: mov rcx, r15
    rcx = v6114;

    // 0x1805926cc: mov rax, r15
    rax = v6114;

    // 0x1805926f4: mov r15, rsi
    r15 = v6103;

    // 0x1805926f7: xor r15, rdx
    r15 = v6164;

    // 0x1805926fe: mov rcx, r15
    rcx = v6175;

    // 0x180592705: mov r13, r15
    r13 = v6175;

    // 0x180592723: imul r11, rcx
    r11 = v6145;

    // 0x180592747: mov r15, rsi
    r15 = v6103;

    // 0x18059274a: xor r15, rdx
    r15 = v6262;

    // 0x180592751: mov rcx, r15
    rcx = v6273;

    // 0x180592758: mov r12, r15
    r12 = v6273;

    // 0x18059278f: mov r15, rsi
    r15 = v6103;

    // 0x180592792: xor r15, r12
    r15 = v6350;

    // 0x180592799: mov rcx, r15
    rcx = v6361;

    // 0x1805927a0: mov r13, r15
    r13 = v6361;

    // 0x1805927e1: xor rsi, rdx
    rsi = v6452;

    // 0x1805927e8: mov rcx, rsi
    rcx = v6461;

    // 0x1805927ef: mov r13, rsi
    r13 = v6461;

    // 0x180592803: sub r13, r9
    r13 = v6501;

    // 0x18059280a: sub r13, qword ptr [rbp - 0x20]
    r13 = v6516;

    // 0x180592845: mov r8, rdx
    r8 = v6594;

    // 0x180592848: add rcx, rax
    rcx = v6584;

    // 0x18059284b: mov rdi, rcx
    rdi = v6607;

    // 0x180592855: or r10, qword ptr [rbp - 0x60]
    r10 = v5862;

    // 0x180592859: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3468;

    // 0x18059285d: mov r9, qword ptr [rbp - 0x10]
    r9 = v5448;

    // 0x180592861: sub rsi, r9
    rsi = v6635;

    // 0x180592878: or r10, qword ptr [rbp - 0x68]
    r10 = v5767;

    // 0x180592883: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x18059288d: mov rdi, r8
    rdi = v6605;

    // 0x18059289d: mov rax, rsi
    rax = v6639;

    // 0x1805928a4: add rax, r9
    rax = v6637;

    // 0x1805928b5: add rcx, qword ptr [rbp - 0x78]
    rcx = t3;

    // 0x1805928c3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2807;

    // 0x1805928d1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4171;

    // 0x1805928d8: or rsi, qword ptr [rbp - 0x40]
    rsi = v6803;

    // 0x1805928dc: mov rdx, rsi
    rdx = v6805;

    // 0x1805928df: mov r11, rsi
    r11 = v6805;

    // 0x1805928e2: imul rdx, rcx
    rdx = v6776;

    // 0x1805928e6: sub rax, rdx
    rax = t4;

    // 0x1805928f3: add rsi, rax
    rsi = t5;

    // 0x1805928f6: mov r14, qword ptr [rbp - 0x38]
    r14 = v5173;

    // 0x1805928fa: imul rsi, r14
    rsi = v6830;

    // 0x1805928fe: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6217;

    // 0x180592905: or r12, r8
    r12 = v6844;

    // 0x180592908: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5558;

    // 0x18059290c: mov rax, rbx
    rax = v6853;

    // 0x18059290f: mov r9, qword ptr [rbp - 0x30]
    r9 = v5307;

    // 0x180592913: or rax, r9
    rax = v6855;

    // 0x18059291d: sub rcx, rdx
    rcx = t6;

    // 0x180592920: sub rcx, rsi
    rcx = t7;

    // 0x180592923: imul rcx, rax
    rcx = v6892;

    // 0x180592927: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3379;

    // 0x18059292e: mov rax, qword ptr [rbp - 0x90]
    rax = v3634;

    // 0x180592938: add rax, rdx
    rax = t8;

    // 0x18059293b: add rax, rsi
    rax = t9;

    // 0x18059293e: mov rdx, rax
    rdx = v6924;

    // 0x18059294b: add rax, rdx
    rax = t10;

    // 0x18059294e: add rax, rcx
    rax = t11;

    // 0x180592985: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3522;

    // 0x18059298c: xor rdx, r10
    rdx = t12;

    // 0x18059298f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3432;

    // 0x180592996: add rdx, rsi
    rdx = t13;

    // 0x180592999: xor rcx, r10
    rcx = t14;

    // 0x18059299c: add rcx, rsi
    rcx = t15;

    // 0x18059299f: mov rsi, r11
    rsi = v6814;

    // 0x1805929a2: mov r15, r11
    r15 = v6814;

    // 0x1805929ac: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3690;

    // 0x1805929b3: imul rsi, r11
    rsi = v7039;

    // 0x1805929b7: sub rdx, rsi
    rdx = t16;

    // 0x1805929ba: imul rdx, r14
    rdx = v7045;

    // 0x1805929be: sub rcx, rsi
    rcx = t17;

    // 0x1805929c1: add rsi, rdx
    rsi = t18;

    // 0x1805929c4: sub rcx, rdx
    rcx = t19;

    // 0x1805929c7: sub r11, rsi
    r11 = t20;

    // 0x1805929ca: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3402;

    // 0x1805929d4: add r8, rsi
    r8 = t21;

    // 0x1805929d7: mov rdx, r11
    rdx = v7081;

    // 0x1805929de: sub rcx, rdx
    rcx = v7073;

    // 0x1805929e1: sub r11, rdx
    r11 = v7081;

    // 0x1805929e4: add r8, rdx
    r8 = v7099;

    // 0x1805929e7: imul rcx, rbx
    rcx = v7113;

    // 0x1805929eb: sub r11, rcx
    r11 = t22;

    // 0x1805929ee: add r8, rcx
    r8 = t23;

    // 0x1805929fb: add rcx, r8
    rcx = t24;

    // 0x1805929fe: imul r11, r12
    r11 = v7141;

    // 0x180592a02: add rcx, r11
    rcx = t25;

    // 0x180592a23: xor r8, r10
    r8 = t26;

    // 0x180592a26: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3481;

    // 0x180592a2d: sub rdx, r8
    rdx = t27;

    // 0x180592a30: mov rcx, r15
    rcx = v7026;

    // 0x180592a33: imul rcx, rdx
    rcx = v7218;

    // 0x180592a37: mov rdi, rdx
    rdi = v7218;

    // 0x180592a47: add r8, rcx
    r8 = t28;

    // 0x180592a51: sub rdx, r8
    rdx = t29;

    // 0x180592a5e: add rsi, rdx
    rsi = t30;

    // 0x180592a61: imul rsi, r14
    rsi = v7272;

    // 0x180592a6c: add rcx, rsi
    rcx = t31;

    // 0x180592a6f: sub rdi, rcx
    rdi = t32;

    // 0x180592a72: mov r10, rdi
    r10 = v7303;

    // 0x180592a81: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5439;

    // 0x180592a93: mov rsi, rcx
    rsi = v7326;

    // 0x180592a96: mov rdi, rcx
    rdi = v7326;

    // 0x180592adb: mov rdi, rdx
    rdi = v7439;

    // 0x180592b00: add rdi, rdx
    rdi = v7499;

    // 0x180592b1a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2673;

    // 0x180592b25: mov rsi, r15
    rsi = v7548;

    // 0x180592b2c: or rsi, rdi
    rsi = v7511;

    // 0x180592b39: mov rax, qword ptr [rbp - 0x10]
    rax = v5448;

    // 0x180592b40: mov rdi, rax
    rdi = v7574;

    // 0x180592b43: mov rdx, rax
    rdx = v7574;

    // 0x180592b59: mov r9, rdx
    r9 = v7596;

    // 0x180592b64: mov rax, rdi
    rax = v7589;

    // 0x180592b67: mov r12, rdi
    r12 = v7589;

    // 0x180592b72: sub r12, rdi
    r12 = v7653;

    // 0x180592b75: mov r13, r12
    r13 = v7671;

    // 0x180592b7c: mov rcx, r10
    rcx = v7576;

    // 0x180592b8a: mov r11, rcx
    r11 = v7690;

    // 0x180592b94: mov rcx, r8
    rcx = v7697;

    // 0x180592ba9: add rcx, rdx
    rcx = v7723;

    // 0x180592bac: mov rbx, rcx
    rbx = v7738;

    // 0x180592bb2: add rcx, r13
    rcx = v7681;

    // 0x180592bb8: mov rdi, r10
    rdi = v7576;

    // 0x180592bbb: sub rdi, r11
    rdi = v7770;

    // 0x180592bd5: mov r11, rdi
    r11 = v7807;

    // 0x180592be0: mov r14, r9
    r14 = v7827;

    // 0x180592c06: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2673;

    // 0x180592c0a: mov r9, qword ptr [rbp - 0x78]
    r9 = v7171;

    // 0x180592c12: mov r9, rdx
    r9 = v7883;

    // 0x180592c15: add r12, qword ptr [rbp - 0x118]
    r12 = v7787;

    // 0x180592c1c: add r12, qword ptr [rbp - 0x110]
    r12 = v7847;

    // 0x180592c23: add r8, r12
    r8 = v7908;

    // 0x180592c26: add rax, r11
    rax = v7814;

    // 0x180592c29: add rax, r8
    rax = v7916;

    // 0x180592c2c: sub rax, r14
    rax = v7932;

    // 0x180592c2f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7631;

    // 0x180592c37: sub rax, rdx
    rax = v7940;

    // 0x180592c40: mov rdx, rax
    rdx = v7968;

    // 0x180592c47: or rdx, rcx
    rdx = v7763;

    // 0x180592c4a: add rsi, rdx
    rsi = v7985;

    // 0x180592c68: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7280;

    // 0x180592c6f: add rcx, qword ptr [rbp - 0x98]
    rcx = t33;

    // 0x180592c7a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v7458;

    // 0x180592c81: add rcx, rdx
    rcx = v8048;

    // 0x180592c84: sub rsi, rcx
    rsi = t34;

    // 0x180592c87: add rsi, rax
    rsi = v8073;

    // 0x180592c8a: mov rax, qword ptr [rbp - 0xd0]
    rax = v7303;

    // 0x180592c91: sub rax, rdx
    rax = v8089;

    // 0x180592c94: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8081;

    // 0x180592c99: sub rax, rsi
    rax = t35;

    // 0x180592c9c: add rsi, rcx
    rsi = t36;

    // 0x180592c9f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6846;

    // 0x180592ca3: imul rax, rdi
    rax = v8103;

    // 0x180592ca7: add rsi, rax
    rsi = t37;

    // 0x180592cb1: mov rax, qword ptr [rbp - 0x190]
    rax = v3494;

    // 0x180592cb8: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5439;

    // 0x180592cbf: sub rax, rcx
    rax = v8144;

    // 0x180592cc7: add rax, rcx
    rax = v8146;

    // 0x180592cd1: mov rax, qword ptr [rbp - 0x50]
    rax = v2807;

    // 0x180592cdd: mov rax, qword ptr [rbp - 0xe8]
    rax = v5651;

    // 0x180592ce7: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3509;

    // 0x180592cee: sub rcx, rax
    rcx = v8207;

    // 0x180592cf1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6662;

    // 0x180592cf5: or rdx, rdi
    rdx = v8119;

    // 0x180592cf8: imul rdx, rcx
    rdx = v8209;

    // 0x180592cfc: add rdx, rax
    rdx = v8226;

    // 0x180592d03: mov r14, qword ptr [rbp - 0x38]
    r14 = v5173;

    // 0x180592d07: or r14, qword ptr [rbp - 0x30]
    r14 = v8249;

    // 0x180592d12: or r14, qword ptr [rbp - 0x178]
    r14 = v8258;

    // 0x180592d19: mov rax, qword ptr [rbp - 0x90]
    rax = v7419;

    // 0x180592d20: mov rdx, rax
    rdx = v8272;

    // 0x180592d26: mov rcx, rax
    rcx = v8276;

    // 0x180592d29: mov rax, qword ptr [rbp - 0xb0]
    rax = v7350;

    // 0x180592d39: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3535;

    // 0x180592d40: mov r11, qword ptr [rbp - 0x168]
    r11 = v4307;

    // 0x180592d57: or r14, qword ptr [rbp - 0x40]
    r14 = v8265;

    // 0x180592d5b: imul r14, rdi
    r14 = v8311;

    // 0x180592d63: mov rax, qword ptr [rbp - 0xa0]
    rax = v7473;

    // 0x180592d6a: or rdx, rax
    rdx = v8337;

    // 0x180592d87: mov rcx, r8
    rcx = v8372;

    // 0x180592d8e: or rcx, rdx
    rcx = v8348;

    // 0x180592d91: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7589;

    // 0x180592d98: add rdx, rdx
    rdx = v8396;

    // 0x180592d9b: mov r9, qword ptr [rbp - 0x70]
    r9 = v7653;

    // 0x180592d9f: sub r9, rdx
    r9 = v8406;

    // 0x180592da2: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7690;

    // 0x180592da9: add rdx, rdx
    rdx = v8416;

    // 0x180592dac: sub r10, rdx
    r10 = v7576;

    // 0x180592daf: mov rsi, r10
    rsi = v8426;

    // 0x180592db6: add r13, r9
    r13 = v8408;

    // 0x180592db9: mov rdx, r13
    rdx = v8443;

    // 0x180592dbc: add r13, rsi
    r13 = v8436;

    // 0x180592dc5: mov rax, qword ptr [rbp - 0x48]
    rax = v7603;

    // 0x180592dd1: sub rax, rsi
    rax = v8479;

    // 0x180592de1: add r10, qword ptr [rbp - 0x60]
    r10 = v7807;

    // 0x180592de5: add r10, r12
    r10 = v7908;

    // 0x180592de8: add r10, rax
    r10 = v8486;

    // 0x180592deb: sub r10, qword ptr [rbp - 0x68]
    r10 = v8534;

    // 0x180592def: sub r10, qword ptr [rbp - 0x10]
    r10 = v8542;

    // 0x180592df9: mov rdx, r10
    rdx = v8566;

    // 0x180592e00: or rdx, r13
    rdx = v8468;

    // 0x180592e03: add rcx, rdx
    rcx = v8583;

    // 0x180592e2c: add r10, rbx
    r10 = v8309;

    // 0x180592e32: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5558;

    // 0x180592e3d: sub rdi, r10
    rdi = v8689;

    // 0x180592e4c: add r14, r10
    r14 = v8685;

    // 0x180592e4f: add r14, rdi
    r14 = v8705;

    // 0x180592e52: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3561;

    // 0x180592e59: mov rdi, rax
    rdi = v8733;

    // 0x180592e64: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v3548;

    // 0x180592e6b: sbb rsi, r9
    rsi = v8745;

    // 0x180592e6e: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v3735;

    // 0x180592e75: sub r11, rax
    r11 = v8757;

    // 0x180592e78: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v3756;

    // 0x180592e7f: sbb rbx, r9
    rbx = v8767;

    // 0x180592e8a: add rax, r11
    rax = v8781;

    // 0x180592e8d: mov r15, r11
    r15 = v8781;

    // 0x180592e90: mov r10, rax
    r10 = v8785;

    // 0x180592e96: mov r11, r9
    r11 = v8797;

    // 0x180592ea3: mov rax, qword ptr [rbp - 0xe8]
    rax = v5651;

    // 0x180592eaa: mov rdx, rax
    rdx = v8809;

    // 0x180592ead: xor rdx, r9
    rdx = v8807;

    // 0x180592eb4: mov rcx, rdx
    rcx = v8820;

    // 0x180592ebb: mov r8, rdx
    r8 = v8820;

    // 0x180592ed6: xor rax, r9
    rax = v8860;

    // 0x180592edd: mov rcx, rax
    rcx = v8869;

    // 0x180592ee4: mov rdx, rax
    rdx = v8869;

    // 0x180592f30: sub rdi, r15
    rdi = v8737;

    // 0x180592f33: sbb rsi, rbx
    rsi = v8749;

    // 0x180592f36: add rdi, rax
    rdi = v8933;

    // 0x180592f39: adc rsi, r8
    rsi = v8948;

    // 0x180592f5f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2840;

    // 0x180592f6c: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5785;

    // 0x180592f7d: add r10, rax
    r10 = v9041;

    // 0x180592f83: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x180592f87: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8230;

    // 0x180592fa2: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6337;

    // 0x180592fab: add rax, r15
    rax = v8793;

    // 0x180592fb9: sbb rdx, rcx
    rdx = v9127;

    // 0x180592fc4: add rax, r10
    rax = v9045;

    // 0x180592fec: mov r10, qword ptr [rbp - 0x100]
    r10 = v3006;

    // 0x180592ff3: mov rdi, r10
    rdi = v9196;

    // 0x180592ffd: mov rcx, rdi
    rcx = v9207;

    // 0x180593004: mov rsi, rdi
    rsi = v9207;

    // 0x18059302d: mov rcx, r10
    rcx = v9254;

    // 0x180593034: mov r9, r10
    r9 = v9254;

    // 0x18059308e: mov r9, qword ptr [rbp - 0x40]
    r9 = v4884;

    // 0x180593096: mov r8, qword ptr [rbp - 0x108]
    r8 = v3455;

    // 0x18059309d: mov rdi, r8
    rdi = v9365;

    // 0x1805930a3: sub rdi, rcx
    rdi = v9369;

    // 0x1805930a9: mov r10, qword ptr [rbp - 0x30]
    r10 = v5307;

    // 0x1805930b1: sub rdi, rdx
    rdi = v9377;

    // 0x1805930b7: add rcx, rax
    rcx = v9238;

    // 0x1805930ba: add rcx, rdx
    rcx = v9415;

    // 0x1805930ca: mov r11, qword ptr [rbp - 0xf8]
    r11 = v6217;

    // 0x1805930d1: imul rsi, r11
    rsi = v9407;

    // 0x1805930e0: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4924;

    // 0x1805930eb: mov rcx, r8
    rcx = v9365;

    // 0x1805930ee: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3379;

    // 0x180593105: add rax, rdx
    rax = v9486;

    // 0x18059311a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6814;

    // 0x180593121: imul rax, rcx
    rax = v9513;

    // 0x18059312f: imul rdx, rcx
    rdx = v9521;

    // 0x180593140: imul rcx, qword ptr [rbp - 0x38]
    rcx = v9529;

    // 0x180593159: sub rdx, rsi
    rdx = v9541;

    // 0x180593169: imul rdi, qword ptr [rbp - 0x18]
    rdi = v9573;

    // 0x18059317e: imul r8, r11
    r8 = v9595;

    // 0x1805931a0: add rax, rsi
    rax = v9637;

    // 0x1805931a9: add rax, r9
    rax = v9661;

    // 0x1805931c7: pop rbp
    rbp = v2057;

    // 0x180c26fea: mov rbp, rsp
    rbp = v9708;

    // 0x180c26ff4: mov r15, qword ptr [r12 + 8]
    r15 = v6755;

    // 0x180c27007: mov r9, rax
    r9 = v9734;

    // 0x180c27018: mov rdx, r15
    rdx = v9730;

    // 0x180c27026: lea rcx, [rdx + rax]
    rcx = v9759;

    // 0x180c2702a: mov r10, qword ptr [r12 + 0x198]
    r10 = v9447;

    // 0x180c27045: mov r11, rsi
    r11 = v9782;

    // 0x180c27062: mov rax, rsi
    rax = v9814;

    // 0x180c27065: mov r13, rsi
    r13 = v9814;

    // 0x180c2706f: imul rax, rcx
    rax = v9761;

    // 0x180c270a5: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180c270b4: add rsi, rdx
    rsi = v9890;

    // 0x180c270cb: mov rbx, r8
    rbx = v9866;

    // 0x180c270d5: lea rdx, [rax + r9]
    rdx = v9831;

    // 0x180c270d9: add rdx, rdi
    rdx = v9941;

    // 0x180c270f7: sub rcx, rdi
    rcx = v9981;

    // 0x180c270fe: mov rax, qword ptr [r12]
    rax = v6615;

    // 0x180c27109: mov rax, qword ptr [r12 + 0x38]
    rax = v6944;

    // 0x180c27115: mov rax, qword ptr [r12 + 0x78]
    rax = v7885;

    // 0x180c2711e: mov rax, qword ptr [r12 + 0x80]
    rax = v8125;

    // 0x180c2712d: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180c2713c: mov r14, qword ptr [r12 + 0xb8]
    r14 = v8160;

    // 0x180c27144: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180c2714c: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180c2715b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c27179: mov rax, qword ptr [r12 + 0x120]
    rax = v9063;

    // 0x180c27188: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180c271b5: mov rax, qword ptr [r12 + 0x170]
    rax = v8725;

    // 0x180c271c4: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180c271d3: mov rax, qword ptr [r12 + 0x188]
    rax = v9153;

    // 0x180c271e2: mov rax, qword ptr [r12 + 0x180]
    rax = v9145;

    // 0x180c27206: mov rdx, rsi
    rdx = v10213;

    // 0x180c27209: mov r8, rsi
    r8 = v10213;

    // 0x180c27224: or rax, rdx
    rax = v10228;

    // 0x180c2722a: mov rdx, r8
    rdx = v10237;

    // 0x180c2724b: or rax, rcx
    rax = v10341;

    // 0x180c27255: mov rcx, rsi
    rcx = v10355;

    // 0x180c2725b: imul rcx, r13
    rcx = v10359;

    // 0x180c27273: mov rcx, r10
    rcx = v9763;

    // 0x180c272b1: mov rdx, rcx
    rdx = v10386;

    // 0x180c272b8: mov rax, rsi
    rax = v10445;

    // 0x180c272cf: or r11, rbx
    r11 = v9928;

    // 0x180c272e1: add r9, rcx
    r9 = v10528;

    // 0x180c27306: mov r8, r12
    r8 = v10585;

    // 0x180c2731b: mov rdi, r15
    rdi = v9730;

    // 0x180c27327: mov rax, r14
    rax = v10066;

    // 0x180c2733b: mov r13, r15
    r13 = v9730;

    // 0x180c27375: or r11, rcx
    r11 = v10755;

    // 0x180c2737e: mov rcx, rax
    rcx = v10628;

    // 0x180c27396: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10122;

    // 0x180c2739d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10426;

    // 0x180c273e4: or r11, r8
    r11 = v10940;

    // 0x180c273f1: mov rsi, r11
    rsi = v10956;

    // 0x180c273f4: xor rsi, rdx
    rsi = v10963;

    // 0x180c273fb: mov rcx, rsi
    rcx = v10974;

    // 0x180c27402: mov rax, rsi
    rax = v10974;

    // 0x180c27416: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10566;

    // 0x180c2742f: mov rsi, r11
    rsi = v10956;

    // 0x180c27432: xor rsi, rdx
    rsi = v11029;

    // 0x180c27439: mov rcx, rsi
    rcx = v11040;

    // 0x180c27440: mov r9, rsi
    r9 = v11040;

    // 0x180c2747d: mov rdx, r11
    rdx = v10956;

    // 0x180c27484: xor rdx, rax
    rdx = v11123;

    // 0x180c2748b: mov rcx, rdx
    rcx = v11145;

    // 0x180c27492: mov rsi, rdx
    rsi = v11145;

    // 0x180c274c4: mov rdi, rdx
    rdi = v11229;

    // 0x180c274d8: xor r11, rax
    r11 = v11244;

    // 0x180c274df: mov rcx, r11
    rcx = v11253;

    // 0x180c274e6: mov rsi, r11
    rsi = v11253;

    // 0x180c2752a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10595;

    // 0x180c27532: imul rax, rdx
    rax = v11361;

    // 0x180c27536: mov r11, rdx
    r11 = v11352;

    // 0x180c2753d: mov r13, qword ptr [rbp - 0x78]
    r13 = v10068;

    // 0x180c27544: add r10, qword ptr [rbp - 0x58]
    r10 = v11382;

    // 0x180c27552: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10506;

    // 0x180c2755a: sub r12, r10
    r12 = v11406;

    // 0x180c2755d: add rax, r10
    rax = v11414;

    // 0x180c27573: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10386;

    // 0x180c2758a: imul rcx, r11
    rcx = v11471;

    // 0x180c2759f: add r8, rax
    r8 = v11507;

    // 0x180c275ab: mov rcx, rdi
    rcx = v11448;

    // 0x180c275cd: mov rax, rcx
    rax = v11540;

    // 0x180c275d4: mov r8, rax
    r8 = v11603;

    // 0x180c275de: mov rax, rcx
    rax = v11540;

    // 0x180c275e1: mov r15, rcx
    r15 = v11540;

    // 0x180c27636: mov r10, r15
    r10 = v11625;

    // 0x180c27644: mov rbx, r15
    rbx = v11625;

    // 0x180c276ca: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10595;

    // 0x180c276d5: mov r12, qword ptr [rbp - 0x20]
    r12 = v11352;

    // 0x180c276d9: imul rcx, r12
    rcx = v11988;

    // 0x180c276eb: add r15, rax
    r15 = v12030;

    // 0x180c276f8: imul rax, qword ptr [rbp - 0x90]
    rax = t38;

    // 0x180c2770a: mov r8, rax
    r8 = v12048;

    // 0x180c2770d: mov r14, rax
    r14 = v12048;

    // 0x180c27710: xor r8, rsi
    r8 = t39;

    // 0x180c27713: imul r8, rsi
    r8 = t40;

    // 0x180c27717: mov rcx, r8
    rcx = v12065;

    // 0x180c2771a: shr rcx, 0x3c
    rcx = t41;

    // 0x180c2771e: mov rax, r8
    rax = v12065;

    // 0x180c27721: shr rax, 0x20
    rax = t42;

    // 0x180c27725: shr rax, cl
    rax = t43;

    // 0x180c27732: mov rbx, r14
    rbx = v12056;

    // 0x180c27735: xor rbx, r10
    rbx = t44;

    // 0x180c27738: imul rbx, r10
    rbx = t45;

    // 0x180c2773c: mov rcx, rbx
    rcx = v12105;

    // 0x180c2773f: shr rcx, 0x3c
    rcx = t46;

    // 0x180c27743: mov r11, rbx
    r11 = v12105;

    // 0x180c27746: shr r11, 0x20
    r11 = t47;

    // 0x180c2774a: shr r11, cl
    r11 = t48;

    // 0x180c2774d: xor rax, r8
    rax = t49;

    // 0x180c27750: imul rax, rsi
    rax = t50;

    // 0x180c27754: xor r11, rbx
    r11 = t51;

    // 0x180c27757: imul r11, r10
    r11 = t52;

    // 0x180c27765: mov r10, r14
    r10 = v12056;

    // 0x180c27768: xor r10, r8
    r10 = t53;

    // 0x180c2776b: imul r10, r8
    r10 = t54;

    // 0x180c2776f: mov rcx, r10
    rcx = v12167;

    // 0x180c27772: shr rcx, 0x3c
    rcx = t55;

    // 0x180c27776: mov rsi, r10
    rsi = v12167;

    // 0x180c27779: shr rsi, 0x20
    rsi = t56;

    // 0x180c2777d: shr rsi, cl
    rsi = t57;

    // 0x180c27780: xor rsi, r10
    rsi = t58;

    // 0x180c27783: imul rsi, r8
    rsi = t59;

    // 0x180c27787: xor rsi, rax
    rsi = t60;

    // 0x180c27794: mov r10, r14
    r10 = v12056;

    // 0x180c2779e: xor r10, r8
    r10 = t61;

    // 0x180c277a1: imul r10, r8
    r10 = t62;

    // 0x180c277a5: mov rcx, r10
    rcx = v12236;

    // 0x180c277a8: shr rcx, 0x3c
    rcx = t63;

    // 0x180c277ac: mov rbx, r10
    rbx = v12236;

    // 0x180c277af: shr rbx, 0x20
    rbx = t64;

    // 0x180c277b3: shr rbx, cl
    rbx = t65;

    // 0x180c277c0: xor rcx, rsi
    rcx = t66;

    // 0x180c277c3: xor rbx, r10
    rbx = t67;

    // 0x180c277c6: imul rbx, r8
    rbx = t68;

    // 0x180c277ca: xor rbx, rax
    rbx = t69;

    // 0x180c277d7: xor r8, rbx
    r8 = t70;

    // 0x180c277da: xor r11, rax
    r11 = t71;

    // 0x180c277ee: add rsi, r11
    rsi = t72;

    // 0x180c277f3: or r8, rcx
    r8 = t73;

    // 0x180c277f6: sete bl
    rbx = t74;

    // 0x180c27803: mov r10, r14
    r10 = v12056;

    // 0x180c27806: xor r10, r8
    r10 = t75;

    // 0x180c27809: imul r10, r8
    r10 = t76;

    // 0x180c2780d: mov rcx, r10
    rcx = v12356;

    // 0x180c27810: shr rcx, 0x3c
    rcx = t77;

    // 0x180c27814: mov r14, r10
    r14 = v12356;

    // 0x180c27817: shr r14, 0x20
    r14 = t78;

    // 0x180c2781b: shr r14, cl
    r14 = t79;

    // 0x180c2781e: xor r14, r10
    r14 = t80;

    // 0x180c27821: imul r14, r8
    r14 = t81;

    // 0x180c27825: xor r14, rax
    r14 = t82;

    // 0x180c2783a: sete al
    rax = t83;

    // 0x180c2783d: and eax, ebx
    rax = t84;

    // 0x180c27843: imul rsi, rax
    rsi = t85;

    // 0x180c27847: mov r11, rdx
    r11 = v11452;

    // 0x180c2784d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v9814;

    // 0x180c27864: sub r13, rsi
    r13 = t86;

    // 0x180c27867: imul r13, rax
    r13 = v12466;

    // 0x180c2786b: add r13, rsi
    r13 = t87;

    // 0x180c27878: mov r8, qword ptr [rbp - 0x10]
    r8 = v10956;

    // 0x180c2787c: xor r8, rax
    r8 = v12486;

    // 0x180c27883: mov rcx, r8
    rcx = v12497;

    // 0x180c2788a: mov rsi, r8
    rsi = v12497;

    // 0x180c278a5: sub rsi, r13
    rsi = t88;

    // 0x180c278b2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11625;

    // 0x180c278b6: mov r10, rdx
    r10 = v12565;

    // 0x180c278b9: xor r10, r8
    r10 = v12563;

    // 0x180c278c0: mov rcx, r10
    rcx = v12576;

    // 0x180c278c7: mov rax, r10
    rax = v12576;

    // 0x180c278db: add r9, rsi
    r9 = t89;

    // 0x180c278ef: mov r8, rdx
    r8 = v12565;

    // 0x180c278f2: mov r14, rdx
    r14 = v12565;

    // 0x180c278f5: xor r8, rsi
    r8 = v12626;

    // 0x180c278fc: mov rcx, r8
    rcx = v12639;

    // 0x180c27903: mov r10, r8
    r10 = v12639;

    // 0x180c2791b: imul r9, r12
    r9 = v12607;

    // 0x180c27926: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9866;

    // 0x180c27930: lea rbx, [r9 + r13]
    rbx = t90;

    // 0x180c2793e: sub rdx, rbx
    rdx = t91;

    // 0x180c27941: neg rbx
    rbx = t92;

    // 0x180c2797a: mov r10, r14
    r10 = v12630;

    // 0x180c2797d: mov r9, r14
    r9 = v12630;

    // 0x180c27980: xor r10, r8
    r10 = v12804;

    // 0x180c27987: mov rcx, r10
    rcx = v12817;

    // 0x180c2798e: mov r14, r10
    r14 = v12817;

    // 0x180c279bb: mov rsi, rcx
    rsi = v12891;

    // 0x180c279cf: mov r10, r9
    r10 = v12808;

    // 0x180c279d2: mov r12, r9
    r12 = v12808;

    // 0x180c279d5: xor r10, r8
    r10 = v12906;

    // 0x180c279dc: mov rcx, r10
    rcx = v12919;

    // 0x180c279e3: mov r14, r10
    r14 = v12919;

    // 0x180c279f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v11519;

    // 0x180c27a3c: mov r8, r12
    r8 = v12910;

    // 0x180c27a3f: xor r8, rdx
    r8 = v13035;

    // 0x180c27a46: mov rcx, r8
    rcx = v13046;

    // 0x180c27a4d: mov r11, r8
    r11 = v13046;

    // 0x180c27a61: mov r10, qword ptr [rbp - 0xc0]
    r10 = v10066;

    // 0x180c27a7d: mov rax, r11
    rax = v13101;

    // 0x180c27a80: sub rax, r13
    rax = t93;

    // 0x180c27a83: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12697;

    // 0x180c27a87: sub rax, rdx
    rax = t94;

    // 0x180c27a8a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12756;

    // 0x180c27a8e: sub rax, rcx
    rax = v13131;

    // 0x180c27a9b: add r9, rax
    r9 = t95;

    // 0x180c27ab0: sub rbx, r14
    rbx = v12735;

    // 0x180c27abd: mov rax, qword ptr [rbp - 0xb0]
    rax = v10070;

    // 0x180c27ac4: mov r10, rax
    r10 = v13195;

    // 0x180c27ac7: xor r10, r8
    r10 = t96;

    // 0x180c27aca: imul r10, r8
    r10 = t97;

    // 0x180c27ace: mov rcx, r10
    rcx = v13206;

    // 0x180c27ad1: shr rcx, 0x3c
    rcx = t98;

    // 0x180c27ad5: mov rdi, r10
    rdi = v13206;

    // 0x180c27ad8: shr rdi, 0x20
    rdi = t99;

    // 0x180c27adc: shr rdi, cl
    rdi = t100;

    // 0x180c27ae9: add rsi, rbx
    rsi = t101;

    // 0x180c27aec: xor rdi, r10
    rdi = t102;

    // 0x180c27aef: imul rdi, r8
    rdi = t103;

    // 0x180c27afd: mov r10, rax
    r10 = v13195;

    // 0x180c27b00: xor r10, r8
    r10 = t104;

    // 0x180c27b03: imul r10, r8
    r10 = t105;

    // 0x180c27b07: mov rcx, r10
    rcx = v13267;

    // 0x180c27b0a: shr rcx, 0x3c
    rcx = t106;

    // 0x180c27b0e: mov rbx, r10
    rbx = v13267;

    // 0x180c27b11: shr rbx, 0x20
    rbx = t107;

    // 0x180c27b15: shr rbx, cl
    rbx = t108;

    // 0x180c27b18: xor rbx, r10
    rbx = t109;

    // 0x180c27b1b: imul rbx, r8
    rbx = t110;

    // 0x180c27b1f: xor rbx, rdi
    rbx = t111;

    // 0x180c27b2c: xor r8, rbx
    r8 = t112;

    // 0x180c27b39: mov r15, rax
    r15 = v13195;

    // 0x180c27b3c: xor r15, rbx
    r15 = t113;

    // 0x180c27b3f: imul r15, rbx
    r15 = t114;

    // 0x180c27b43: mov rcx, r15
    rcx = v13334;

    // 0x180c27b46: shr rcx, 0x3c
    rcx = t115;

    // 0x180c27b4a: mov r10, r15
    r10 = v13334;

    // 0x180c27b4d: shr r10, 0x20
    r10 = t116;

    // 0x180c27b51: shr r10, cl
    r10 = t117;

    // 0x180c27b54: xor r10, r15
    r10 = t118;

    // 0x180c27b57: imul r10, rbx
    r10 = t119;

    // 0x180c27b5b: xor r10, rdi
    r10 = t120;

    // 0x180c27b68: mov r15, rax
    r15 = v13195;

    // 0x180c27b6b: xor r15, rbx
    r15 = t121;

    // 0x180c27b6e: imul r15, rbx
    r15 = t122;

    // 0x180c27b72: mov rcx, r15
    rcx = v13392;

    // 0x180c27b75: shr rcx, 0x3c
    rcx = t123;

    // 0x180c27b79: mov r12, r15
    r12 = v13392;

    // 0x180c27b7c: shr r12, 0x20
    r12 = t124;

    // 0x180c27b80: shr r12, cl
    r12 = t125;

    // 0x180c27b8d: xor rcx, r10
    rcx = t126;

    // 0x180c27b90: or rcx, r8
    rcx = t127;

    // 0x180c27b93: xor r12, r15
    r12 = t128;

    // 0x180c27b96: imul r12, rbx
    r12 = t129;

    // 0x180c27b9a: xor r12, rdi
    r12 = t130;

    // 0x180c27ba7: xor r8, r12
    r8 = t131;

    // 0x180c27baa: mov r11, qword ptr [rbp - 0x40]
    r11 = v10386;

    // 0x180c27bb4: mov r12, qword ptr [rbp - 0x70]
    r12 = v9968;

    // 0x180c27bc9: or r8, rcx
    r8 = t132;

    // 0x180c27bcc: sete r11b
    r11 = t133;

    // 0x180c27bda: xor rax, r8
    rax = t134;

    // 0x180c27bdd: imul rax, r8
    rax = t135;

    // 0x180c27be1: mov rcx, rax
    rcx = v13517;

    // 0x180c27be4: shr rcx, 0x3c
    rcx = t136;

    // 0x180c27be8: mov r10, rax
    r10 = v13517;

    // 0x180c27beb: shr r10, 0x20
    r10 = t137;

    // 0x180c27bef: shr r10, cl
    r10 = t138;

    // 0x180c27bf2: xor r10, rax
    r10 = t139;

    // 0x180c27bf5: imul r10, r8
    r10 = t140;

    // 0x180c27bf9: xor r10, rdi
    r10 = t141;

    // 0x180c27c03: sub r10, r13
    r10 = t142;

    // 0x180c27c06: mov rax, rdx
    rax = v13129;

    // 0x180c27c09: sub r10, rdx
    r10 = t143;

    // 0x180c27c0c: sub r10, qword ptr [rbp - 0x10]
    r10 = v13585;

    // 0x180c27c10: sub r10, r9
    r10 = v13593;

    // 0x180c27c13: sub r10, rsi
    r10 = v13601;

    // 0x180c27c20: add rdx, r10
    rdx = t144;

    // 0x180c27c23: add r13, qword ptr [rbp - 0xe8]
    r13 = t145;

    // 0x180c27c2a: add r13, rax
    r13 = t146;

    // 0x180c27c2d: add r13, r14
    r13 = v13635;

    // 0x180c27c30: add r13, rsi
    r13 = v13643;

    // 0x180c27c3a: mov r10, r11
    r10 = v13659;

    // 0x180c27c4e: add r13, rax
    r13 = t147;

    // 0x180c27c51: add r13, rdx
    r13 = v13685;

    // 0x180c27c58: mov r8, qword ptr [rbp - 0x28]
    r8 = v12446;

    // 0x180c27c5c: mov rcx, r8
    rcx = v13712;

    // 0x180c27c5f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9730;

    // 0x180c27c75: add rax, qword ptr [rbp - 0x48]
    rax = v9734;

    // 0x180c27ca6: add rcx, rdx
    rcx = v13738;

    // 0x180c27ca9: add r11, rdx
    r11 = v13738;

    // 0x180c27cac: mov r9, qword ptr [rbp - 0x20]
    r9 = v12679;

    // 0x180c27cb4: add rax, rcx
    rax = v13779;

    // 0x180c27cb7: sub r11, rcx
    r11 = v13769;

    // 0x180c27cba: mov r13, r11
    r13 = v13791;

    // 0x180c27cc7: mov r11, qword ptr [rbp - 0x40]
    r11 = v10386;

    // 0x180c27cce: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v9877;

    // 0x180c27cd5: mov r12, qword ptr [rbp - 0xb8]
    r12 = v10096;

    // 0x180c27ce2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10027;

    // 0x180c27ce6: sub rdi, r12
    rdi = t148;

    // 0x180c27ce9: mov rsi, r8
    rsi = v13712;

    // 0x180c27cec: or rsi, qword ptr [rbp - 0x38]
    rsi = t149;

    // 0x180c27cf0: or rsi, r9
    rsi = t150;

    // 0x180c27cf3: mov rcx, rsi
    rcx = v13851;

    // 0x180c27cf6: mov r8, rsi
    r8 = v13851;

    // 0x180c27cf9: imul rcx, rdi
    rcx = t151;

    // 0x180c27cfd: mov rsi, rdi
    rsi = v13834;

    // 0x180c27d00: sub rdx, rcx
    rdx = t152;

    // 0x180c27d0d: add r14, rdx
    r14 = t153;

    // 0x180c27d10: mov rdx, r15
    rdx = v13486;

    // 0x180c27d13: or rdx, r10
    rdx = v13670;

    // 0x180c27d1a: or rdx, qword ptr [rbp - 0x18]
    rdx = v13161;

    // 0x180c27d23: mov r9, rdi
    r9 = v13913;

    // 0x180c27d38: or rdi, rdx
    rdi = v13941;

    // 0x180c27d3b: mov r10, rdi
    r10 = v13948;

    // 0x180c27d45: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12743;

    // 0x180c27d4d: sub rsi, rcx
    rsi = t154;

    // 0x180c27d50: sub rsi, r14
    rsi = v13974;

    // 0x180c27d57: mov r15, rsi
    r15 = v13990;

    // 0x180c27d64: and r8d, ebx
    r8 = t155;

    // 0x180c27d67: or r8, rdx
    r8 = v14015;

    // 0x180c27d6e: or rdx, rdi
    rdx = v13968;

    // 0x180c27d79: add r13, rax
    r13 = v13783;

    // 0x180c27d90: mov rsi, qword ptr [rbp - 0x188]
    rsi = v10014;

    // 0x180c27d97: sub rsi, rax
    rsi = t156;

    // 0x180c27da4: add rdx, rsi
    rdx = t157;

    // 0x180c27db4: imul rdx, r10
    rdx = v14102;

    // 0x180c27db8: add r13, rdx
    r13 = t158;

    // 0x180c27dbb: lea rax, [rcx + r12]
    rax = t159;

    // 0x180c27dbf: add rax, r14
    rax = v14132;

    // 0x180c27dc2: add r15, rax
    r15 = v14134;

    // 0x180c27dc9: mov rax, qword ptr [rbp - 0x88]
    rax = v10040;

    // 0x180c27dd0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10213;

    // 0x180c27dd4: sub rax, rcx
    rax = v14161;

    // 0x180c27dd7: imul rax, r8
    rax = t160;

    // 0x180c27ddb: add rax, rcx
    rax = v14173;

    // 0x180c27df7: mov r15, qword ptr [rbp - 0x90]
    r15 = v10053;

    // 0x180c27dfe: imul r15, rdx
    r15 = t161;

    // 0x180c27e02: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11625;

    // 0x180c27e33: mov r10, qword ptr [rbp - 0x168]
    r10 = v11627;

    // 0x180c27e50: mov r11, qword ptr [rbp - 0x160]
    r11 = v11603;

    // 0x180c27e7a: mov r8, qword ptr [rbp - 0x158]
    r8 = v11777;

    // 0x180c27eea: add rax, r15
    rax = t162;

    // 0x180c27ef0: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10053;

    // 0x180c27ef7: imul rdx, rsi
    rdx = t163;

    // 0x180c27f05: imul rcx, rsi
    rcx = t164;

    // 0x180c27f09: mov r14, qword ptr [rbp - 0x28]
    r14 = v12446;

    // 0x180c27f0d: imul rax, r14
    rax = v14554;

    // 0x180c27f11: mov rdi, qword ptr [rbp - 0x138]
    rdi = v12056;

    // 0x180c27f18: add rdi, rax
    rdi = t165;

    // 0x180c27f1b: sub rdx, rax
    rdx = t166;

    // 0x180c27f1e: sub rcx, rax
    rcx = t167;

    // 0x180c27f21: mov rax, rdx
    rax = v14597;

    // 0x180c27f24: mov r11, qword ptr [rbp - 0x20]
    r11 = v12679;

    // 0x180c27f28: imul rax, r11
    rax = v14613;

    // 0x180c27f2c: mov r10, qword ptr [rbp - 0x18]
    r10 = v13161;

    // 0x180c27f30: mov rsi, r10
    rsi = v14621;

    // 0x180c27f33: mov r8, qword ptr [rbp - 0x30]
    r8 = v12743;

    // 0x180c27f37: or rsi, r8
    rsi = v14625;

    // 0x180c27f3a: sub rcx, rax
    rcx = t168;

    // 0x180c27f41: mov rsi, rdi
    rsi = v14589;

    // 0x180c27f44: add rsi, rax
    rsi = t169;

    // 0x180c27f47: sub rdx, rax
    rdx = t170;

    // 0x180c27f4a: add rsi, rcx
    rsi = v14648;

    // 0x180c27f4d: sub rdx, rcx
    rdx = v14656;

    // 0x180c27f50: mov rcx, qword ptr [rbp - 0x48]
    rcx = v13888;

    // 0x180c27f58: add rdx, rsi
    rdx = v14664;

    // 0x180c27f5b: mov rax, qword ptr [rbp - 0x128]
    rax = v12873;

    // 0x180c27f70: mov r12, qword ptr [rbp - 0x198]
    r12 = v9061;

    // 0x180c27f77: mov rax, qword ptr [rbp - 0x50]
    rax = v13693;

    // 0x180c27f7f: mov rax, qword ptr [rbp - 0xf8]
    rax = v14062;

    // 0x180c27f90: mov rax, qword ptr [rbp - 0x80]
    rax = v14142;

    // 0x180c27f99: mov rax, qword ptr [rbp - 0x88]
    rax = v14177;

    // 0x180c27fb0: setne al
    rax = t171;

    // 0x180c27fb3: or al, byte ptr [rbp - 1]
    rax = t171;

    // 0x180c27fbf: or rax, rcx
    rax = v14797;

    // 0x180c27fc2: mov rsi, rcx
    rsi = v14680;

    // 0x180c27fcf: imul rcx, rax
    rcx = v14813;

    // 0x180c27ffa: mov r9, qword ptr [rbp - 0x40]
    r9 = v10386;

    // 0x180c28001: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10070;

    // 0x180c28008: sub rdx, rax
    rdx = t172;

    // 0x180c28015: add rcx, rdx
    rcx = t173;

    // 0x180c28018: imul rcx, qword ptr [rbp - 0x108]
    rcx = v14867;

    // 0x180c2802d: add rdx, rcx
    rdx = t174;

    // 0x180c28038: mov rax, r8
    rax = v14625;

    // 0x180c2803b: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v9782;

    // 0x180c28042: or rax, r13
    rax = v14910;

    // 0x180c28045: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11104;

    // 0x180c2804c: or rcx, qword ptr [rbp - 0xc8]
    rcx = v11326;

    // 0x180c28053: or rax, rsi
    rax = v14811;

    // 0x180c28056: mov r15, rsi
    r15 = v14811;

    // 0x180c28059: mov rdx, rax
    rdx = v14928;

    // 0x180c2805c: or rdx, qword ptr [rbp - 0xd0]
    rdx = v11216;

    // 0x180c28063: or rdx, rcx
    rdx = v14921;

    // 0x180c28066: or rdx, r10
    rdx = v14621;

    // 0x180c28081: add rdx, rcx
    rdx = v14966;

    // 0x180c28084: imul rdx, qword ptr [rbp - 0x1a8]
    rdx = t175;

    // 0x180c280a1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10096;

    // 0x180c280b8: or rax, qword ptr [rbp - 0x58]
    rax = v14196;

    // 0x180c280bc: or rax, r11
    rax = v14615;

    // 0x180c280bf: or rax, r10
    rax = v15027;

    // 0x180c280c2: imul rax, rdx
    rax = v15012;

    // 0x180c280e8: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v10109;

    // 0x180c280ef: mov rcx, rsi
    rcx = v15076;

    // 0x180c280f2: imul rcx, rax
    rcx = t176;

    // 0x180c28105: add rdx, rcx
    rdx = t177;

    // 0x180c28112: add rcx, rdx
    rcx = t178;

    // 0x180c2811f: imul rdx, rsi
    rdx = t179;

    // 0x180c28126: imul rax, rsi
    rax = t180;

    // 0x180c2812a: imul rcx, r14
    rcx = v15100;

    // 0x180c2812e: add rdx, rcx
    rdx = t181;

    // 0x180c28131: sub rax, rcx
    rax = t182;

    // 0x180c28134: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14040;

    // 0x180c28138: or rcx, r11
    rcx = v14615;

    // 0x180c2813f: imul rax, rcx
    rax = v15137;

    // 0x180c28143: add rax, rdx
    rax = t183;

    // 0x180c28146: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10122;

    // 0x180c2814d: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v10371;

    // 0x180c28154: sub rcx, rdx
    rcx = v15177;

    // 0x180c28157: mov rsi, r15
    rsi = v14935;

    // 0x180c2815a: or rsi, r14
    rsi = v14581;

    // 0x180c2815d: or rsi, qword ptr [rbp - 0x38]
    rsi = t184;

    // 0x180c28161: or rsi, r8
    rsi = v15198;

    // 0x180c28164: or rsi, r11
    rsi = t185;

    // 0x180c28167: or rsi, r10
    rsi = v15212;

    // 0x180c2816a: imul rsi, rcx
    rsi = t186;

    // 0x180c2816e: add rsi, rdx
    rsi = v15226;

    // 0x180c2817e: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v10148;

    // 0x180c28192: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v10135;

    // 0x180c281bd: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9866;

    // 0x180c281ca: mov r15, qword ptr [rbp - 0x140]
    r15 = v12891;

    // 0x180c281dd: mov rax, qword ptr [rbp - 0xa8]
    rax = v9814;

    // 0x180c281e9: mov rdx, qword ptr [rbp - 0x190]
    rdx = v11229;

    // 0x180c281f2: mov rax, r9
    rax = v14846;

    // 0x180c281f8: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9968;

    // 0x180c281fe: mov rax, qword ptr [rbp - 0x110]
    rax = v13913;

    // 0x180c28208: mov r9, r13
    r9 = v14910;

    // 0x180c28213: mov rcx, r11
    rcx = v15387;

    // 0x180c28216: or rcx, r14
    rcx = v15358;

    // 0x180c28219: or rcx, rbx
    rcx = v15367;

    // 0x180c2821c: mov r13, qword ptr [rbp - 0x118]
    r13 = v13659;

    // 0x180c28223: or rcx, r13
    rcx = v15410;

    // 0x180c28226: or rcx, rdx
    rcx = v15349;

    // 0x180c28229: or rcx, r15
    rcx = v15419;

    // 0x180c2822c: mov rax, rcx
    rax = v15426;

    // 0x180c28236: add rdx, r8
    rdx = v15440;

    // 0x180c28239: add rax, rdi
    rax = v15240;

    // 0x180c28246: adc rdx, rcx
    rdx = v15460;

    // 0x180c2827b: mov rax, qword ptr [rbp - 0x1d0]
    rax = v10161;

    // 0x180c28282: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11625;

    // 0x180c28286: sub rax, rcx
    rax = v15523;

    // 0x180c2828e: add rax, rcx
    rax = v15525;

    // 0x180c282b2: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v10174;

    // 0x180c282b9: mov rdx, rsi
    rdx = v15566;

    // 0x180c282bc: imul rdx, rcx
    rdx = t187;

    // 0x180c282c0: add rdx, rax
    rdx = t188;

    // 0x180c282cd: add rax, rdx
    rax = t189;

    // 0x180c282da: imul rdx, rsi
    rdx = t190;

    // 0x180c282e1: imul rcx, rsi
    rcx = t191;

    // 0x180c282e5: mov r8, qword ptr [rbp - 0x28]
    r8 = v12446;

    // 0x180c282e9: imul rax, r8
    rax = v15584;

    // 0x180c282ed: add rdx, rax
    rdx = t192;

    // 0x180c282f0: sub rcx, rax
    rcx = t193;

    // 0x180c282f3: imul rcx, qword ptr [rbp - 0x10]
    rcx = v15623;

    // 0x180c282f8: add rcx, rdx
    rcx = t194;

    // 0x180c28303: or rbx, r14
    rbx = v15358;

    // 0x180c28306: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11326;

    // 0x180c28313: mov rax, qword ptr [rbp - 0xd8]
    rax = v11104;

    // 0x180c28325: mov rax, rbx
    rax = v15654;

    // 0x180c28328: or rax, r13
    rax = v15410;

    // 0x180c2832b: or rax, r11
    rax = v15688;

    // 0x180c2832e: or rax, r15
    rax = v15320;

    // 0x180c2834c: mov rcx, rax
    rcx = v15726;

    // 0x180c2834f: add rdx, rsi
    rdx = v15720;

    // 0x180c2835c: add rcx, rax
    rcx = v15741;

    // 0x180c28369: adc rsi, rdx
    rsi = v15751;

    // 0x180c2836c: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v10200;

    // 0x180c28377: mov rax, rcx
    rax = v15743;

    // 0x180c2837d: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v10187;

    // 0x180c28388: add rdx, rdi
    rdx = v15776;

    // 0x180c2838b: add rdx, rsi
    rdx = v15763;

    // 0x180c283a8: mov rcx, qword ptr [rbp - 0x180]
    rcx = v12301;

    // 0x180c283af: sub rax, rcx
    rax = t195;

    // 0x180c283b2: imul rax, r8
    rax = v15822;

    // 0x180c283b6: mov r15, r8
    r15 = v15609;

    // 0x180c283b9: add rax, rcx
    rax = t196;

    // 0x180c283bc: mov rdx, qword ptr [rbp - 0x178]
    rdx = v12537;

    // 0x180c283c3: sub rdx, rax
    rdx = t197;

    // 0x180c283d0: add rcx, rdx
    rcx = t198;

    // 0x180c283d3: mov r14, qword ptr [rbp - 0x20]
    r14 = v12679;

    // 0x180c283d7: imul rcx, r14
    rcx = v15856;

    // 0x180c283db: mov rdx, qword ptr [rbp - 0x170]
    rdx = v13101;

    // 0x180c283e2: sub rdx, rax
    rdx = t199;

    // 0x180c283e5: sub rdx, rcx
    rdx = t200;

    // 0x180c283e8: mov rsi, rdx
    rsi = v15880;

    // 0x180c283f5: add rdx, rsi
    rdx = t201;

    // 0x180c28406: mov rbx, qword ptr [rbp - 0x18]
    rbx = v13161;

    // 0x180c2840e: sub rsi, rax
    rsi = t202;

    // 0x180c28411: sub rsi, rcx
    rsi = t203;

    // 0x180c28414: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10001;

    // 0x180c2841b: sub rsi, rdx
    rsi = v15923;

    // 0x180c2841e: sub rsi, r8
    rsi = t204;

    // 0x180c2842b: add rdi, rsi
    rdi = t205;

    // 0x180c2842e: add rax, r8
    rax = t206;

    // 0x180c28431: add rax, rcx
    rax = t207;

    // 0x180c28434: add rax, rdx
    rax = v15967;

    // 0x180c28441: add rcx, rax
    rcx = t208;

    // 0x180c28444: mov r11, qword ptr [rbp - 0x48]
    r11 = v13888;

    // 0x180c2844c: add rcx, rdi
    rcx = v15985;

    // 0x180c28461: add rax, qword ptr [rbp - 0x148]
    rax = t209;

    // 0x180c2846c: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9877;

    // 0x180c28483: add rcx, rax
    rcx = v16044;

    // 0x180c28498: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12418;

    // 0x180c2849c: imul rax, rcx
    rax = t210;

    // 0x180c284aa: imul rdx, rcx
    rdx = t211;

    // 0x180c284b8: add rcx, rdx
    rcx = t212;

    // 0x180c284bb: add rcx, 0x34400
    rcx = t213;

    // 0x180c284c2: imul rcx, r15
    rcx = v16095;

    // 0x180c284c6: sub rdx, rcx
    rdx = t214;

    // 0x180c284d3: add rsi, rdx
    rsi = t215;

    // 0x180c284d6: imul rsi, r14
    rsi = v16117;

    // 0x180c284da: sub rdx, rsi
    rdx = t216;

    // 0x180c284e7: add rdi, rdx
    rdi = t217;

    // 0x180c284ef: sub rdx, rdi
    rdx = v16129;

    // 0x180c284fc: add r8, rdx
    r8 = t218;

    // 0x180c28503: sub rdx, r8
    rdx = v16151;

    // 0x180c28510: add r9, rdx
    r9 = t219;

    // 0x180c28517: add rax, r10
    rax = t220;

    // 0x180c2851a: add rax, rcx
    rax = t221;

    // 0x180c2851d: add rax, rsi
    rax = t222;

    // 0x180c28520: add rax, rdi
    rax = v16211;

    // 0x180c28523: add rax, r8
    rax = v16219;

    // 0x180c28526: add rax, r9
    rax = v16227;

    // 0x180c28533: add rcx, rax
    rcx = t223;

    // 0x180c28536: add rcx, qword ptr [rbp - 0x50]
    rcx = t224;

    // 0x180c28541: pop rbp
    rbp = v9703;

    // 0x1816a90ee: mov rbp, rsp
    rbp = v16274;

    // 0x1816a90f1: sub rsp, 0x190
    rsp = 0x7fff001feca0;

    // 0x1816a90f8: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1816a9100: mov r8, qword ptr [r12 + 0x170]
    r8 = v15539;

    // 0x1816a9108: mov r10, qword ptr [r12 + 0x198]
    r10 = v15999;

    // 0x1816a911a: xor rdx, r10
    rdx = t225;

    // 0x1816a9127: mov rcx, rax
    rcx = v16313;

    // 0x1816a912a: mov r14, rax
    r14 = v16313;

    // 0x1816a9131: sub rcx, rdx
    rcx = t226;

    // 0x1816a913e: add rax, rcx
    rax = t227;

    // 0x1816a9161: seta sil
    rsi = t228;

    // 0x1816a9165: mov rdi, rsi
    rdi = v16385;

    // 0x1816a917b: seta sil
    rsi = t229;

    // 0x1816a9192: setb sil
    rsi = t230;

    // 0x1816a919d: or rsi, rdi
    rsi = t231;

    // 0x1816a91a0: imul rax, rsi
    rax = t232;

    // 0x1816a91a4: mov r15, rsi
    r15 = v16460;

    // 0x1816a91ab: add rdx, rbx
    rdx = t233;

    // 0x1816a91b8: mov rdi, r8
    rdi = v16298;

    // 0x1816a91bb: xor rdi, rsi
    rdi = v16492;

    // 0x1816a91c2: mov rcx, rdi
    rcx = v16503;

    // 0x1816a91c9: mov r9, rdi
    r9 = v16503;

    // 0x1816a91d3: add rdx, rax
    rdx = t234;

    // 0x1816a91e7: mov rsi, r8
    rsi = v16298;

    // 0x1816a91ea: xor rsi, rax
    rsi = v16551;

    // 0x1816a91f1: mov rcx, rsi
    rcx = v16562;

    // 0x1816a91f8: mov rdi, rsi
    rdi = v16562;

    // 0x1816a920c: mov r11, r9
    r11 = v16547;

    // 0x1816a9226: mov rdi, r8
    rdi = v16298;

    // 0x1816a9229: mov r9, r8
    r9 = v16298;

    // 0x1816a9233: xor rdi, rax
    rdi = v16620;

    // 0x1816a923a: mov rcx, rdi
    rcx = v16644;

    // 0x1816a9241: mov r8, rdi
    r8 = v16644;

    // 0x1816a927b: mov rdi, r9
    rdi = v16624;

    // 0x1816a927e: xor rdi, rsi
    rdi = v16727;

    // 0x1816a9285: mov rcx, rdi
    rcx = v16738;

    // 0x1816a928c: mov r8, rdi
    r8 = v16738;

    // 0x1816a92c6: mov rax, rsi
    rax = v16799;

    // 0x1816a92cd: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1816a92d9: mov rax, qword ptr [r12]
    rax = v14712;

    // 0x1816a92e4: mov rax, qword ptr [r12 + 8]
    rax = v14725;

    // 0x1816a92ed: mov rax, qword ptr [r12 + 0x38]
    rax = v14124;

    // 0x1816a92f9: mov rax, qword ptr [r12 + 0x78]
    rax = v14749;

    // 0x1816a9305: mov rax, qword ptr [r12 + 0x80]
    rax = v14762;

    // 0x1816a9314: mov rax, qword ptr [r12 + 0xa0]
    rax = v14686;

    // 0x1816a9323: mov rax, qword ptr [r12 + 0xb8]
    rax = v14829;

    // 0x1816a932f: mov rax, qword ptr [r12 + 0xf0]
    rax = v14976;

    // 0x1816a933e: mov rax, qword ptr [r12 + 0xf8]
    rax = v15055;

    // 0x1816a934d: mov rax, qword ptr [r12 + 0x120]
    rax = v15169;

    // 0x1816a935c: mov rax, qword ptr [r12 + 0x138]
    rax = v15230;

    // 0x1816a936b: mov rax, qword ptr [r12 + 0x178]
    rax = v15635;

    // 0x1816a9399: xor rax, r10
    rax = t235;

    // 0x1816a939c: mov rcx, r14
    rcx = v16323;

    // 0x1816a939f: sub rcx, rax
    rcx = t236;

    // 0x1816a93ac: add rdx, rcx
    rdx = t237;

    // 0x1816a93af: imul rdx, r15
    rdx = t238;

    // 0x1816a93b7: add rax, rbx
    rax = t239;

    // 0x1816a93ba: add rax, rdx
    rax = t240;

    // 0x1816a93d5: xor r11, r10
    r11 = t241;

    // 0x1816a93e2: mov r14, rcx
    r14 = v17090;

    // 0x1816a93ef: sub rdi, r11
    rdi = t242;

    // 0x1816a93f2: mov rdx, rsi
    rdx = v17002;

    // 0x1816a940b: mov r8, rsi
    r8 = v17002;

    // 0x1816a9416: mov rcx, rax
    rcx = v17077;

    // 0x1816a9419: mov r13, rax
    r13 = v17077;

    // 0x1816a9448: or r10, rbx
    r10 = v17251;

    // 0x1816a9459: mov r12, r13
    r12 = v17170;

    // 0x1816a94ab: or r10, rax
    r10 = v17406;

    // 0x1816a94b8: mov rsi, r10
    rsi = v17422;

    // 0x1816a94bb: xor rsi, rax
    rsi = v17429;

    // 0x1816a94c2: mov rcx, rsi
    rcx = v17440;

    // 0x1816a94c9: mov r8, rsi
    r8 = v17440;

    // 0x1816a94da: mov r9, r8
    r9 = v17476;

    // 0x1816a94e7: mov rsi, r10
    rsi = v17422;

    // 0x1816a94ea: xor rsi, rax
    rsi = v17482;

    // 0x1816a94f1: mov rcx, rsi
    rcx = v17493;

    // 0x1816a94f8: mov r8, rsi
    r8 = v17493;

    // 0x1816a952a: mov r8, r10
    r8 = v17422;

    // 0x1816a952d: xor r8, rax
    r8 = v17549;

    // 0x1816a9534: mov rcx, r8
    rcx = v17571;

    // 0x1816a953b: mov rbx, r8
    rbx = v17571;

    // 0x1816a9562: or rcx, rsi
    rcx = v17542;

    // 0x1816a9572: mov r8, r10
    r8 = v17422;

    // 0x1816a9575: xor r8, rsi
    r8 = v17654;

    // 0x1816a957c: mov rcx, r8
    rcx = v17665;

    // 0x1816a9583: mov rbx, r8
    rbx = v17665;

    // 0x1816a95ae: lea rax, [rdi + r14]
    rax = t243;

    // 0x1816a95b2: imul rax, rcx
    rax = v17733;

    // 0x1816a95b6: mov rsi, rcx
    rsi = v17726;

    // 0x1816a95b9: mov r8, qword ptr [rbp - 0x18]
    r8 = v16313;

    // 0x1816a95bd: add rdi, r8
    rdi = t244;

    // 0x1816a95c0: sub rdi, rax
    rdi = t245;

    // 0x1816a95c3: mov r10, qword ptr [rbp - 0x10]
    r10 = v16296;

    // 0x1816a95c7: add r11, r10
    r11 = t246;

    // 0x1816a95ca: add r11, rax
    r11 = t247;

    // 0x1816a95cd: mov r9, qword ptr [rbp - 0x38]
    r9 = v16460;

    // 0x1816a95d1: imul rdi, r9
    rdi = t248;

    // 0x1816a95d5: add r11, rdi
    r11 = t249;

    // 0x1816a95e2: mov rax, qword ptr [rax + r11]
    rax = v11229;

    // 0x1816a95f7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v16300;

    // 0x1816a95fe: xor rax, r11
    rax = t250;

    // 0x1816a960b: sub rcx, rax
    rcx = t251;

    // 0x1816a960e: lea rdx, [rcx + r14]
    rdx = t252;

    // 0x1816a9619: imul rdx, rsi
    rdx = v17827;

    // 0x1816a9621: add rcx, r8
    rcx = t253;

    // 0x1816a9624: mov rdi, r8
    rdi = v17741;

    // 0x1816a9627: sub rcx, rdx
    rcx = t254;

    // 0x1816a962a: add rax, r10
    rax = t255;

    // 0x1816a962d: add rax, rdx
    rax = t256;

    // 0x1816a9630: imul rcx, r9
    rcx = t257;

    // 0x1816a9634: mov rdx, r9
    rdx = v17777;

    // 0x1816a9637: add rax, rcx
    rax = t258;

    // 0x1816a9644: mov r9, qword ptr [rcx + rax]
    r9 = v11229;

    // 0x1816a9652: xor r8, r11
    r8 = t259;

    // 0x1816a965f: sub rax, r8
    rax = t260;

    // 0x1816a9662: lea rcx, [rax + r14]
    rcx = t261;

    // 0x1816a9666: imul rcx, rsi
    rcx = v17926;

    // 0x1816a966a: add rax, rdi
    rax = t262;

    // 0x1816a966d: sub rax, rcx
    rax = t263;

    // 0x1816a9670: add r8, r10
    r8 = t264;

    // 0x1816a9673: add r8, rcx
    r8 = t265;

    // 0x1816a9676: imul rax, rdx
    rax = t266;

    // 0x1816a967a: add r8, rax
    r8 = t267;

    // 0x1816a9687: mov rdx, qword ptr [rax + r8]
    rdx = v11229;

    // 0x1816a968d: mov r14, r9
    r14 = v17905;

    // 0x1816a96ba: mov rsi, rdx
    rsi = v17978;

    // 0x1816a96c1: mov rdi, r9
    rdi = v17905;

    // 0x1816a96ca: mov r9, rdi
    r9 = v18058;

    // 0x1816a96dd: mov r15, rdx
    r15 = v17978;

    // 0x1816a96e4: mov rdi, r14
    rdi = v17982;

    // 0x1816a971a: or rax, rcx
    rax = v18196;

    // 0x1816a9726: mov rcx, rdx
    rcx = v17978;

    // 0x1816a9731: mov r9, r14
    r9 = v17982;

    // 0x1816a9738: mov r10, r9
    r10 = v18248;

    // 0x1816a97a7: or rax, rcx
    rax = v18424;

    // 0x1816a97c2: imul rcx, qword ptr [rbp - 0x98]
    rcx = t268;

    // 0x1816a97d4: mov rdx, rcx
    rdx = v18462;

    // 0x1816a97d7: and rdx, rsi
    rdx = t269;

    // 0x1816a97da: lea rax, [rcx + 0x54]
    rax = t270;

    // 0x1816a97de: and rax, rsi
    rax = t271;

    // 0x1816a97e1: shr rcx, 0x24
    rcx = t272;

    // 0x1816a97e8: adc ecx, 0
    rcx = t273;

    // 0x1816a97eb: shl rcx, 0x24
    rcx = t274;

    // 0x1816a97f6: sub rax, rsi
    rax = t275;

    // 0x1816a97f9: add rax, rcx
    rax = t276;

    // 0x1816a9806: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16300;

    // 0x1816a980d: xor rcx, rdx
    rcx = t277;

    // 0x1816a981a: sub r11, rcx
    r11 = t278;

    // 0x1816a981d: add rcx, qword ptr [rbp - 0x10]
    rcx = t279;

    // 0x1816a982b: add rdi, rcx
    rdi = t280;

    // 0x1816a982e: mov r15, qword ptr [rbp - 0x30]
    r15 = v16385;

    // 0x1816a9832: imul rax, r15
    rax = t281;

    // 0x1816a9844: xor rax, rdx
    rax = t282;

    // 0x1816a9847: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v17098;

    // 0x1816a984e: lea r12, [r11 + rdx]
    r12 = t283;

    // 0x1816a9852: sub rdx, rax
    rdx = t284;

    // 0x1816a9855: mov r9, rdx
    r9 = v18595;

    // 0x1816a986c: mov r8, rsi
    r8 = v18605;

    // 0x1816a986f: mov rbx, rsi
    rbx = v18605;

    // 0x1816a9879: mov rcx, r8
    rcx = v18631;

    // 0x1816a9880: mov rsi, r8
    rsi = v18631;

    // 0x1816a9894: add r13, r9
    r13 = t285;

    // 0x1816a98a8: mov r9, rbx
    r9 = v18622;

    // 0x1816a98b2: mov rcx, r9
    rcx = v18692;

    // 0x1816a98b9: mov rdx, r9
    rdx = v18692;

    // 0x1816a98d7: mov r9, rbx
    r9 = v18622;

    // 0x1816a98da: mov r14, rbx
    r14 = v18622;

    // 0x1816a98eb: mov rcx, r9
    rcx = v18763;

    // 0x1816a98f2: mov rbx, r9
    rbx = v18763;

    // 0x1816a9920: imul r12, qword ptr [rbp - 0x58]
    r12 = v18593;

    // 0x1816a9925: add rdi, r12
    rdi = t286;

    // 0x1816a992f: mov rsi, rdi
    rsi = v18832;

    // 0x1816a9939: sub rsi, rdi
    rsi = t287;

    // 0x1816a993c: imul rsi, qword ptr [rbp - 0x40]
    rsi = t288;

    // 0x1816a9960: mov r9, r14
    r9 = v18743;

    // 0x1816a996a: mov rcx, r9
    rcx = v18914;

    // 0x1816a9971: mov r14, r9
    r14 = v18914;

    // 0x1816a999f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16296;

    // 0x1816a99ad: add rcx, rax
    rcx = t289;

    // 0x1816a99be: add rcx, r13
    rcx = v18994;

    // 0x1816a99c1: lea rax, [rsi + rdx]
    rax = t290;

    // 0x1816a99c5: sub rcx, rsi
    rcx = t291;

    // 0x1816a99c8: mov rdx, rcx
    rdx = v19034;

    // 0x1816a99d5: add rcx, rdx
    rcx = t292;

    // 0x1816a99d8: imul rcx, r15
    rcx = t293;

    // 0x1816a99dc: mov rdx, qword ptr [rcx + rax]
    rdx = v18440;

    // 0x1816a99e0: add r11, qword ptr [rbp - 0x18]
    r11 = t294;

    // 0x1816a99e4: sub r11, r12
    r11 = t295;

    // 0x1816a99e7: imul r11, qword ptr [rbp - 0x38]
    r11 = t296;

    // 0x1816a99f5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v17982;

    // 0x1816a9a0c: mov rdi, rcx
    rdi = v19137;

    // 0x1816a9a0f: mov rsi, rdx
    rsi = v19058;

    // 0x1816a9a16: mov r9, rdx
    r9 = v19058;

    // 0x1816a9a39: mov r8, qword ptr [rbp - 0x60]
    r8 = v18058;

    // 0x1816a9a53: or rdi, r8
    rdi = v19144;

    // 0x1816a9a62: mov r8, r9
    r8 = v19155;

    // 0x1816a9ac9: or rdi, rax
    rdi = v19440;

    // 0x1816a9add: mov rdx, qword ptr [rbp - 0x118]
    rdx = v16298;

    // 0x1816a9ae4: xor rdx, rax
    rdx = v19465;

    // 0x1816a9aeb: mov rcx, rdx
    rcx = v19476;

    // 0x1816a9af2: mov rdi, rdx
    rdi = v19476;

    // 0x1816a9b29: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16857;

    // 0x1816a9b35: mov rcx, qword ptr [rbp - 0x78]
    rcx = v16922;

    // 0x1816a9b45: mov rdi, rdx
    rdi = v19550;

    // 0x1816a9b48: mov r15, rdx
    r15 = v19550;

    // 0x1816a9b61: mov r9, rcx
    r9 = v19563;

    // 0x1816a9b64: mov r11, rcx
    r11 = v19563;

    // 0x1816a9b95: or r12, r14
    r12 = v19689;

    // 0x1816a9b9e: mov rax, r15
    rax = v19592;

    // 0x1816a9ba5: mov rdi, rax
    rdi = v19720;

    // 0x1816a9baf: mov r14, r11
    r14 = v19625;

    // 0x1816a9bff: or r12, rcx
    r12 = v19859;

    // 0x1816a9c0c: mov rdx, r12
    rdx = v19875;

    // 0x1816a9c0f: xor rdx, rax
    rdx = v19882;

    // 0x1816a9c16: mov rcx, rdx
    rcx = v19893;

    // 0x1816a9c1d: mov r10, rdx
    r10 = v19893;

    // 0x1816a9c38: mov rdx, r12
    rdx = v19875;

    // 0x1816a9c3b: xor rdx, rax
    rdx = v19933;

    // 0x1816a9c42: mov rcx, rdx
    rcx = v19944;

    // 0x1816a9c49: mov r8, rdx
    r8 = v19944;

    // 0x1816a9c64: mov rax, r8
    rax = v19984;

    // 0x1816a9c67: sub rax, rsi
    rax = v20002;

    // 0x1816a9c81: mov rdx, r12
    rdx = v19875;

    // 0x1816a9c84: xor rdx, rax
    rdx = v20022;

    // 0x1816a9c8b: mov rcx, rdx
    rcx = v20033;

    // 0x1816a9c92: mov r8, rdx
    r8 = v20033;

    // 0x1816a9cbd: mov r8, r12
    r8 = v19875;

    // 0x1816a9cc0: xor r8, rdx
    r8 = v20089;

    // 0x1816a9cc7: mov rcx, r8
    rcx = v20100;

    // 0x1816a9cce: mov r9, r8
    r9 = v20100;

    // 0x1816a9d01: mov rdx, r12
    rdx = v19875;

    // 0x1816a9d04: xor rdx, rax
    rdx = v20172;

    // 0x1816a9d0b: mov rcx, rdx
    rcx = v20183;

    // 0x1816a9d12: mov r8, rdx
    r8 = v20183;

    // 0x1816a9d45: add r14, rsi
    r14 = v19544;

    // 0x1816a9d52: mov r9, qword ptr [rbp - 0x70]
    r9 = v17002;

    // 0x1816a9d56: mov rax, r9
    rax = v20276;

    // 0x1816a9d59: xor rax, rsi
    rax = v20274;

    // 0x1816a9d60: mov rcx, rax
    rcx = v20287;

    // 0x1816a9d67: mov r10, rax
    r10 = v20287;

    // 0x1816a9d7b: mov r8, r9
    r8 = v20276;

    // 0x1816a9d7e: mov r13, r9
    r13 = v20276;

    // 0x1816a9d81: xor r8, rdx
    r8 = v20316;

    // 0x1816a9d88: mov rcx, r8
    rcx = v20329;

    // 0x1816a9d8f: mov r9, r8
    r9 = v20329;

    // 0x1816a9da7: mov rax, qword ptr [rbp - 0xa0]
    rax = v16300;

    // 0x1816a9dae: mov ecx, eax
    rcx = t297;

    // 0x1816a9db0: xor cl, 1
    rcx = t298;

    // 0x1816a9db6: mov ecx, eax
    rcx = t299;

    // 0x1816a9db8: mov r15, rax
    r15 = v20380;

    // 0x1816a9dbb: mov r11, qword ptr [rbp - 0x40]
    r11 = v16417;

    // 0x1816a9dbf: and ecx, r11d
    rcx = t300;

    // 0x1816a9dd0: sub rdi, r14
    rdi = v20422;

    // 0x1816a9dd3: imul rdi, rcx
    rdi = t301;

    // 0x1816a9df6: mov rdx, r13
    rdx = v20320;

    // 0x1816a9df9: xor rdx, rax
    rdx = v20462;

    // 0x1816a9e00: mov rcx, rdx
    rcx = v20473;

    // 0x1816a9e07: mov r9, rdx
    r9 = v20473;

    // 0x1816a9e3c: mov rax, r13
    rax = v20320;

    // 0x1816a9e3f: mov rdx, r13
    rdx = v20320;

    // 0x1816a9e42: xor rdx, rsi
    rdx = v20546;

    // 0x1816a9e49: mov rcx, rdx
    rcx = v20559;

    // 0x1816a9e50: mov r9, rdx
    r9 = v20559;

    // 0x1816a9e82: xor rax, rsi
    rax = v20625;

    // 0x1816a9e89: mov rcx, rax
    rcx = v20634;

    // 0x1816a9e90: mov r9, rax
    r9 = v20634;

    // 0x1816a9ea0: mov rbx, r13
    rbx = v20670;

    // 0x1816a9eb8: mov rax, r9
    rax = v20701;

    // 0x1816a9ebb: sub rax, r14
    rax = v20719;

    // 0x1816a9ebe: sub rax, rdi
    rax = t302;

    // 0x1816a9ecb: mov r9, qword ptr [rbp - 0xc0]
    r9 = v17422;

    // 0x1816a9ed2: xor r9, rdx
    r9 = v20737;

    // 0x1816a9ed9: mov rcx, r9
    rcx = v20748;

    // 0x1816a9ee0: mov r8, r9
    r8 = v20748;

    // 0x1816a9ef4: add r10, rax
    r10 = t303;

    // 0x1816a9ef7: mov r13, qword ptr [rbp - 0x58]
    r13 = v17739;

    // 0x1816a9efb: and r13d, r11d
    r13 = t304;

    // 0x1816a9f18: mov rax, r8
    rax = v20819;

    // 0x1816a9f1b: sub rax, r14
    rax = v20841;

    // 0x1816a9f1e: sub rax, rdi
    rax = t305;

    // 0x1816a9f21: sub rax, r10
    rax = v20851;

    // 0x1816a9f2e: add r8, rax
    r8 = t306;

    // 0x1816a9f3b: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v18622;

    // 0x1816a9f42: mov rdx, rsi
    rdx = v20879;

    // 0x1816a9f4c: mov rcx, rdx
    rcx = v20890;

    // 0x1816a9f53: mov r11, rdx
    r11 = v20890;

    // 0x1816a9f5d: add r10, rdi
    r10 = v20432;

    // 0x1816a9f71: mov rdx, rsi
    rdx = v20879;

    // 0x1816a9f74: mov rdi, rsi
    rdi = v20879;

    // 0x1816a9f7e: mov rcx, rdx
    rcx = v20951;

    // 0x1816a9f85: mov r9, rdx
    r9 = v20951;

    // 0x1816a9fb0: mov rdx, rdi
    rdx = v20942;

    // 0x1816a9fba: mov rcx, rdx
    rcx = v21018;

    // 0x1816a9fc1: mov rbx, rdx
    rbx = v21018;

    // 0x1816a9ff3: mov rcx, rdi
    rcx = v21083;

    // 0x1816a9ffa: mov rdx, rdi
    rdx = v21083;

    // 0x1816aa01e: imul r8, r13
    r8 = t307;

    // 0x1816aa022: mov r11, qword ptr [rbp - 0x30]
    r11 = v16385;

    // 0x1816aa026: mov edx, r11d
    rdx = t308;

    // 0x1816aa029: and dl, r15b
    rdx = t309;

    // 0x1816aa02c: lea rsi, [r10 + r14]
    rsi = v20919;

    // 0x1816aa030: add rsi, r8
    rsi = t310;

    // 0x1816aa03d: sub rax, rsi
    rax = t311;

    // 0x1816aa040: movzx edx, dl
    rdx = t312;

    // 0x1816aa047: imul rax, rdx
    rax = t313;

    // 0x1816aa05f: mov rdx, rcx
    rdx = v21219;

    // 0x1816aa066: add rsi, rax
    rsi = t314;

    // 0x1816aa073: sub rcx, rsi
    rcx = t315;

    // 0x1816aa076: add r14, qword ptr [rbp - 0x120]
    r14 = v16844;

    // 0x1816aa07d: add r14, r10
    r14 = t316;

    // 0x1816aa080: add r14, r8
    r14 = t317;

    // 0x1816aa083: add r14, rax
    r14 = t318;

    // 0x1816aa094: add r14, rax
    r14 = t319;

    // 0x1816aa097: add r14, rcx
    r14 = v21295;

    // 0x1816aa09e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v16857;

    // 0x1816aa0b4: mov r10, qword ptr [rbp - 0xa8]
    r10 = v19594;

    // 0x1816aa0bf: mov rsi, rdx
    rsi = v21354;

    // 0x1816aa0c6: or rcx, rsi
    rcx = v21328;

    // 0x1816aa0d7: mov r14, qword ptr [rbp - 0x128]
    r14 = v19720;

    // 0x1816aa0f2: or rcx, rsi
    rcx = v21414;

    // 0x1816aa103: mov rdx, qword ptr [rbp - 0x28]
    rdx = v16799;

    // 0x1816aa119: add rsi, rax
    rsi = v21430;

    // 0x1816aa11c: mov r13, rsi
    r13 = v21446;

    // 0x1816aa13b: add r11, rax
    r11 = v21458;

    // 0x1816aa14f: mov rdx, r12
    rdx = v19875;

    // 0x1816aa152: xor rdx, rsi
    rdx = v21487;

    // 0x1816aa159: mov rcx, rdx
    rcx = v21498;

    // 0x1816aa160: mov rax, rdx
    rax = v21498;

    // 0x1816aa177: xor r12, rdx
    r12 = v21534;

    // 0x1816aa17e: mov rcx, r12
    rcx = v21543;

    // 0x1816aa185: mov r8, r12
    r8 = v21543;

    // 0x1816aa1c5: mov rdi, rax
    rdi = v21605;

    // 0x1816aa1de: mov rdx, r10
    rdx = v21352;

    // 0x1816aa1e5: mov r9, rdx
    r9 = v21672;

    // 0x1816aa234: add r13, r15
    r13 = v21454;

    // 0x1816aa23e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v17982;

    // 0x1816aa24e: mov r8, rcx
    r8 = v21839;

    // 0x1816aa261: mov r10, rax
    r10 = v21882;

    // 0x1816aa264: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18107;

    // 0x1816aa281: mov rsi, qword ptr [rbp - 0x60]
    rsi = v18058;

    // 0x1816aa28a: mov r12, rsi
    r12 = v21939;

    // 0x1816aa2b8: mov r14, r10
    r14 = v21889;

    // 0x1816aa2c5: mov rax, qword ptr [rbp - 0x88]
    rax = v18248;

    // 0x1816aa347: mov rax, qword ptr [rbp - 0x50]
    rax = v22064;

    // 0x1816aa364: mov r8, qword ptr [rbp - 0x20]
    r8 = v21893;

    // 0x1816aa3cf: mov rax, qword ptr [rbp - 0x48]
    rax = v16857;

    // 0x1816aa3f3: mov rax, qword ptr [rbp - 0xb0]
    rax = v21468;

    // 0x1816aa3fd: add rdx, rax
    rdx = v22436;

    // 0x1816aa400: add rsi, rax
    rsi = v22436;

    // 0x1816aa403: add r12, rax
    r12 = v22436;

    // 0x1816aa406: sub rcx, r15
    rcx = v22438;

    // 0x1816aa409: sub rdx, r15
    rdx = v22446;

    // 0x1816aa40c: sub rsi, r15
    rsi = v22454;

    // 0x1816aa40f: sub r12, r15
    r12 = v22462;

    // 0x1816aa412: imul rcx, qword ptr [rbp - 0x18]
    rcx = t320;

    // 0x1816aa417: mov rax, qword ptr [rbp - 0xa8]
    rax = v21820;

    // 0x1816aa41e: add rax, rcx
    rax = t321;

    // 0x1816aa421: sub rdx, rcx
    rdx = t322;

    // 0x1816aa424: sub rsi, rcx
    rsi = t323;

    // 0x1816aa427: sub r12, rcx
    r12 = t324;

    // 0x1816aa42a: mov r9, qword ptr [rbp - 0x38]
    r9 = v20670;

    // 0x1816aa432: add rax, rdx
    rax = v22508;

    // 0x1816aa435: sub rsi, rdx
    rsi = v22524;

    // 0x1816aa438: sub r12, rdx
    r12 = v22532;

    // 0x1816aa43b: mov r8, qword ptr [rbp - 0x58]
    r8 = v20790;

    // 0x1816aa43f: imul rsi, r8
    rsi = t325;

    // 0x1816aa443: add rax, rsi
    rax = t326;

    // 0x1816aa446: mov rcx, rax
    rcx = v22576;

    // 0x1816aa449: sub r12, rsi
    r12 = t327;

    // 0x1816aa44c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v21219;

    // 0x1816aa450: mov rax, rbx
    rax = v22594;

    // 0x1816aa453: mov r11, qword ptr [rbp - 0x40]
    r11 = v21184;

    // 0x1816aa457: or rax, r11
    rax = v22598;

    // 0x1816aa45e: imul r12, rax
    r12 = t328;

    // 0x1816aa462: add r12, rcx
    r12 = t329;

    // 0x1816aa465: mov rcx, qword ptr [rbp - 0x90]
    rcx = v18580;

    // 0x1816aa47e: mov rax, rcx
    rax = v22656;

    // 0x1816aa481: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v16870;

    // 0x1816aa488: sub rax, rdx
    rax = t330;

    // 0x1816aa48b: imul rax, r11
    rax = t331;

    // 0x1816aa49d: sub rsi, rdx
    rsi = t332;

    // 0x1816aa4a0: add rdx, rax
    rdx = t333;

    // 0x1816aa4a3: sub rsi, rax
    rsi = t334;

    // 0x1816aa4aa: add rsi, rdx
    rsi = v22688;

    // 0x1816aa4b4: movzx r13d, byte ptr [rbp - 1]
    r13 = t335;

    // 0x1816aa4b9: mov r10d, r13d
    r10 = t335;

    // 0x1816aa4bc: and r10d, 1
    r10 = t336;

    // 0x1816aa4c0: or r10, qword ptr [rbp - 0xf8]
    r10 = t337;

    // 0x1816aa4d5: mov rdx, qword ptr [rbp - 0x150]
    rdx = v16883;

    // 0x1816aa4dc: imul rdi, rdx
    rdi = t338;

    // 0x1816aa4e0: mov rax, r8
    rax = v22570;

    // 0x1816aa4e3: or rax, r9
    rax = v22758;

    // 0x1816aa4ea: or r10, rax
    r10 = t339;

    // 0x1816aa4f1: mov r8, r10
    r8 = v22778;

    // 0x1816aa4f4: imul r8, rdx
    r8 = t340;

    // 0x1816aa4f8: mov r10, rdx
    r10 = v22752;

    // 0x1816aa509: imul rdx, r8
    rdx = t341;

    // 0x1816aa50d: add rdx, rdi
    rdx = t342;

    // 0x1816aa510: imul r8, rsi
    r8 = t343;

    // 0x1816aa514: imul r9, r10
    r9 = t344;

    // 0x1816aa518: add r9, r8
    r9 = t345;

    // 0x1816aa51b: add r9, qword ptr [rbp - 0x130]
    r9 = v22828;

    // 0x1816aa52c: imul rsi, r10
    rsi = t346;

    // 0x1816aa530: add rsi, r8
    rsi = t347;

    // 0x1816aa533: imul r9, r11
    r9 = t348;

    // 0x1816aa537: add rdx, r9
    rdx = t349;

    // 0x1816aa53a: sub rsi, r9
    rsi = t350;

    // 0x1816aa541: add rsi, rdx
    rsi = v22862;

    // 0x1816aa555: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v16896;

    // 0x1816aa55c: imul rsi, rdx
    rsi = t351;

    // 0x1816aa564: add rsi, rdx
    rsi = v22903;

    // 0x1816aa578: mov r11, qword ptr [rbp - 0x98]
    r11 = v16909;

    // 0x1816aa57f: imul rsi, r11
    rsi = t352;

    // 0x1816aa583: mov rdi, qword ptr [rbp - 0x28]
    rdi = v16799;

    // 0x1816aa599: add rdx, rsi
    rdx = v22936;

    // 0x1816aa5b8: imul rbx, r11
    rbx = t353;

    // 0x1816aa5bc: add rbx, r8
    rbx = v22970;

    // 0x1816aa5bf: mov rax, qword ptr [rbp - 0x10]
    rax = v20244;

    // 0x1816aa5d1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v17002;

    // 0x1816aa5d9: imul r15, r11
    r15 = t354;

    // 0x1816aa5dd: sub r8, rbx
    r8 = v22962;

    // 0x1816aa5e0: add r15, r8
    r15 = v22996;

    // 0x1816aa5e3: add rdi, r15
    rdi = v23008;

    // 0x1816aa5f4: lea r10, [r15 + rsi]
    r10 = v23008;

    // 0x1816aa5f8: add r9, r15
    r9 = v23008;

    // 0x1816aa605: imul r15, r11
    r15 = t355;

    // 0x1816aa609: add r15, r8
    r15 = v23042;

    // 0x1816aa60c: add rbx, rdx
    rbx = v22952;

    // 0x1816aa60f: mov r14, qword ptr [rbp - 0x18]
    r14 = v20404;

    // 0x1816aa613: imul rdi, r14
    rdi = t356;

    // 0x1816aa617: sub r10, rdi
    r10 = t357;

    // 0x1816aa61a: sub r9, rdi
    r9 = t358;

    // 0x1816aa61d: sub r15, rdi
    r15 = t359;

    // 0x1816aa620: add rbx, rdi
    rbx = t360;

    // 0x1816aa628: sub r9, r10
    r9 = v23076;

    // 0x1816aa62b: sub r15, r10
    r15 = v23084;

    // 0x1816aa62e: add rbx, r10
    rbx = v23092;

    // 0x1816aa631: imul r9, qword ptr [rbp - 0x58]
    r9 = t361;

    // 0x1816aa636: sub r15, r9
    r15 = t362;

    // 0x1816aa639: add rbx, r9
    rbx = t363;

    // 0x1816aa63c: imul r15, qword ptr [rbp - 0x60]
    r15 = t364;

    // 0x1816aa641: add rbx, r15
    rbx = t365;

    // 0x1816aa644: mov rsi, qword ptr [rbp - 0x90]
    rsi = v18580;

    // 0x1816aa64b: mov rdx, rsi
    rdx = v23160;

    // 0x1816aa658: mov rdi, qword ptr [rbp - 0x148]
    rdi = v18869;

    // 0x1816aa662: mov r8, qword ptr [rbp - 0xd0]
    r8 = v18832;

    // 0x1816aa669: mov r9, qword ptr [rbp - 0x140]
    r9 = v19076;

    // 0x1816aa670: mov r10, qword ptr [rbp - 0xc8]
    r10 = v19447;

    // 0x1816aa692: or rcx, rdi
    rcx = v23233;

    // 0x1816aa695: or r13b, byte ptr [rbp - 2]
    r13 = t366;

    // 0x1816aa699: mov rdx, qword ptr [rbp - 0x78]
    rdx = v16922;

    // 0x1816aa6a0: movzx r15d, r13b
    r15 = t367;

    // 0x1816aa6a4: and r15d, 1
    r15 = t368;

    // 0x1816aa6a8: mov r8, qword ptr [rbp - 0x30]
    r8 = v21219;

    // 0x1816aa6ac: or r15, r8
    r15 = v23276;

    // 0x1816aa6af: imul r15, rdx
    r15 = t369;

    // 0x1816aa6b3: add r15, rcx
    r15 = t370;

    // 0x1816aa6b6: mov rcx, rax
    rcx = v22982;

    // 0x1816aa6b9: mov r10, rax
    r10 = v22982;

    // 0x1816aa6bc: mov rdx, qword ptr [rbp - 0x158]
    rdx = v16935;

    // 0x1816aa6e3: add rax, rdx
    rax = v23308;

    // 0x1816aa6f0: imul rcx, rdx
    rcx = t371;

    // 0x1816aa6f4: add rcx, rdi
    rcx = v23336;

    // 0x1816aa6f7: sub rdi, rdx
    rdi = t372;

    // 0x1816aa704: imul r11, rsi
    r11 = v23356;

    // 0x1816aa708: lea r9, [rdi + rsi]
    r9 = t373;

    // 0x1816aa70c: add r11, rdi
    r11 = t374;

    // 0x1816aa70f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v22760;

    // 0x1816aa713: or rdx, r14
    rdx = t375;

    // 0x1816aa71a: imul rcx, rdx
    rcx = t376;

    // 0x1816aa71e: add rax, rcx
    rax = t377;

    // 0x1816aa721: sub r9, rcx
    r9 = t378;

    // 0x1816aa724: sub r11, rcx
    r11 = t379;

    // 0x1816aa727: imul r9, qword ptr [rbp - 0x40]
    r9 = t380;

    // 0x1816aa72c: add rax, r9
    rax = t381;

    // 0x1816aa72f: sub r11, r9
    r11 = t382;

    // 0x1816aa736: add r11, rax
    r11 = v23424;

    // 0x1816aa739: mov r14, qword ptr [rbp - 0x108]
    r14 = v17793;

    // 0x1816aa758: mov r8, r14
    r8 = v23452;

    // 0x1816aa75b: shr r8, 0x1f
    r8 = 0x0;

    // 0x1816aa777: mov rdi, rcx
    rdi = v23525;

    // 0x1816aa77a: shl rdi, 0x1f
    rdi = 0x0;

    // 0x1816aa77e: or rax, rdi
    rax = v23476;

    // 0x1816aa781: shr r14, 0x3e
    r14 = 0x0;

    // 0x1816aa79c: movabs rdx, 0x3fffffffffffffff
    rdx = 0x3fffffffffffffff;

    // 0x1816aa7a9: or rax, rcx
    rax = v23585;

    // 0x1816aa7b6: imul rcx, rax
    rcx = 0x89f1f8b17cc139eb;

    // 0x1816aa7c4: imul r9, rax
    r9 = 0x760e074e833ec615;

    // 0x1816aa7c8: movabs rsi, 0x43c05df4424a445b
    rsi = 0x43c05df4424a445b;

    // 0x1816aa7d2: mov rax, qword ptr [rbp - 0x168]
    rax = v16948;

    // 0x1803ea768: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1803ea76d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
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
    *(uint8_t*)0x7fff001fee7f = t390;
    *(uint8_t*)0x7fff001fee7e = t391;
    *(uint8_t*)0x7fff001fee7d = t392;
    *(uint8_t*)0x7fff001fee7c = t393;
    *(uint8_t*)0x7fff001fee7b = t394;
    *(uint8_t*)0x7fff001fee7a = t395;
    *(uint8_t*)0x7fff001fee79 = t396;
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
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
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
    *(uint8_t*)0x7fff001feebf = t404;
    *(uint8_t*)0x7fff001feebe = t405;
    *(uint8_t*)0x7fff001feebd = t406;
    *(uint8_t*)0x7fff001feebc = t407;
    *(uint8_t*)0x7fff001feebb = t408;
    *(uint8_t*)0x7fff001feeba = t409;
    *(uint8_t*)0x7fff001feeb9 = t410;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t411;
    *(uint8_t*)0x7fff001feec6 = t412;
    *(uint8_t*)0x7fff001feec5 = t413;
    *(uint8_t*)0x7fff001feec4 = t414;
    *(uint8_t*)0x7fff001feec3 = t415;
    *(uint8_t*)0x7fff001feec2 = t416;
    *(uint8_t*)0x7fff001feec1 = t417;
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
    *(uint8_t*)0x7fff001feee7 = t418;
    *(uint8_t*)0x7fff001feee6 = t419;
    *(uint8_t*)0x7fff001feee5 = t420;
    *(uint8_t*)0x7fff001feee4 = t421;
    *(uint8_t*)0x7fff001feee3 = t422;
    *(uint8_t*)0x7fff001feee2 = t423;
    *(uint8_t*)0x7fff001feee1 = t424;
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
    *(uint8_t*)0x7fff001feeff = t425;
    *(uint8_t*)0x7fff001feefe = t426;
    *(uint8_t*)0x7fff001feefd = t427;
    *(uint8_t*)0x7fff001feefc = t428;
    *(uint8_t*)0x7fff001feefb = t429;
    *(uint8_t*)0x7fff001feefa = t430;
    *(uint8_t*)0x7fff001feef9 = t431;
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
    *(uint8_t*)0x7fff001fef0f = t432;
    *(uint8_t*)0x7fff001fef0e = t433;
    *(uint8_t*)0x7fff001fef0d = t434;
    *(uint8_t*)0x7fff001fef0c = t435;
    *(uint8_t*)0x7fff001fef0b = t436;
    *(uint8_t*)0x7fff001fef0a = t437;
    *(uint8_t*)0x7fff001fef09 = t438;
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
    *(uint8_t*)0x7fff001fef37 = t439;
    *(uint8_t*)0x7fff001fef36 = t440;
    *(uint8_t*)0x7fff001fef35 = t441;
    *(uint8_t*)0x7fff001fef34 = t442;
    *(uint8_t*)0x7fff001fef33 = t443;
    *(uint8_t*)0x7fff001fef32 = t444;
    *(uint8_t*)0x7fff001fef31 = t445;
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
    *(uint8_t*)0x7fff001fef67 = t446;
    *(uint8_t*)0x7fff001fef66 = t447;
    *(uint8_t*)0x7fff001fef65 = t448;
    *(uint8_t*)0x7fff001fef64 = t449;
    *(uint8_t*)0x7fff001fef63 = t450;
    *(uint8_t*)0x7fff001fef62 = t451;
    *(uint8_t*)0x7fff001fef61 = t452;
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
    *(uint8_t*)0x7fff001fef7f = t453;
    *(uint8_t*)0x7fff001fef7e = t454;
    *(uint8_t*)0x7fff001fef7d = t455;
    *(uint8_t*)0x7fff001fef7c = t456;
    *(uint8_t*)0x7fff001fef7b = t457;
    *(uint8_t*)0x7fff001fef7a = t458;
    *(uint8_t*)0x7fff001fef79 = t459;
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
    *(uint8_t*)0x7fff001fefbf = t460;
    *(uint8_t*)0x7fff001fefbe = t461;
    *(uint8_t*)0x7fff001fefbd = t462;
    *(uint8_t*)0x7fff001fefbc = t463;
    *(uint8_t*)0x7fff001fefbb = t464;
    *(uint8_t*)0x7fff001fefba = t465;
    *(uint8_t*)0x7fff001fefb9 = t466;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803ea777: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181054731: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18105473f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181054754: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180591bde: push rbp
    *(uint8_t*)0x7fff001fee37 = t460;
    *(uint8_t*)0x7fff001fee36 = t461;
    *(uint8_t*)0x7fff001fee35 = t462;
    *(uint8_t*)0x7fff001fee34 = t463;
    *(uint8_t*)0x7fff001fee33 = t464;
    *(uint8_t*)0x7fff001fee32 = t465;
    *(uint8_t*)0x7fff001fee31 = t466;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180591c03: cmp r15, rax
    *(bytes<0>*)<sym> = 0x241cb553caba2571;

    // 0x180591c16: cmp r15, rax
    *(bytes<0>*)<sym> = 0x241cb553caba2572;

    // 0x180591c1f: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v2840;

    // 0x180591c32: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4d26c7519b9f29f4;

    // 0x180591c3b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2872;

    // 0x180591c5b: cmp eax, edx
    *(bytes<0>*)<sym> = 0x68;

    // 0x180591c73: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180591d00: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v3006;

    // 0x180591d40: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3127;

    // 0x180591d92: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2b74ea8beaae6b32;

    // 0x180591d9f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3327;

    // 0x180591dc2: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3379;

    // 0x180591dd9: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3402;

    // 0x180591df3: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3432;

    // 0x180591e02: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3455;

    // 0x180591e0e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t467;
    *(uint8_t*)0x7fff001fedb6 = t468;
    *(uint8_t*)0x7fff001fedb5 = t469;
    *(uint8_t*)0x7fff001fedb4 = t470;
    *(uint8_t*)0x7fff001fedb3 = t471;
    *(uint8_t*)0x7fff001fedb2 = t472;
    *(uint8_t*)0x7fff001fedb1 = t473;
    *(uint64_t*)0x7fff001fedb0 = v3468;

    // 0x180591e1a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t474;
    *(uint8_t*)0x7fff001fed66 = t475;
    *(uint8_t*)0x7fff001fed65 = t476;
    *(uint8_t*)0x7fff001fed64 = t477;
    *(uint8_t*)0x7fff001fed63 = t478;
    *(uint8_t*)0x7fff001fed62 = t479;
    *(uint8_t*)0x7fff001fed61 = t480;
    *(uint64_t*)0x7fff001fed60 = v3481;

    // 0x180591e29: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t481;
    *(uint8_t*)0x7fff001feca6 = t482;
    *(uint8_t*)0x7fff001feca5 = t483;
    *(uint8_t*)0x7fff001feca4 = t484;
    *(uint8_t*)0x7fff001feca3 = t485;
    *(uint8_t*)0x7fff001feca2 = t486;
    *(uint8_t*)0x7fff001feca1 = t487;
    *(uint64_t*)0x7fff001feca0 = v3494;

    // 0x180591e40: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t488;
    *(uint8_t*)0x7fff001fec9e = t489;
    *(uint8_t*)0x7fff001fec9d = t490;
    *(uint8_t*)0x7fff001fec9c = t491;
    *(uint8_t*)0x7fff001fec9b = t492;
    *(uint8_t*)0x7fff001fec9a = t493;
    *(uint8_t*)0x7fff001fec99 = t494;
    *(uint64_t*)0x7fff001fec98 = v3509;

    // 0x180591e4f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t495;
    *(uint8_t*)0x7fff001fed8e = t496;
    *(uint8_t*)0x7fff001fed8d = t497;
    *(uint8_t*)0x7fff001fed8c = t498;
    *(uint8_t*)0x7fff001fed8b = t499;
    *(uint8_t*)0x7fff001fed8a = t500;
    *(uint8_t*)0x7fff001fed89 = t501;
    *(uint64_t*)0x7fff001fed88 = v3522;

    // 0x180591e5e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3535;

    // 0x180591e6d: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v3548;

    // 0x180591e7c: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v3561;

    // 0x180591ea4: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3507;

    // 0x180591ecb: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3634;

    // 0x180591ed5: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3652;

    // 0x180591edf: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t502;
    *(uint8_t*)0x7fff001fedbe = t503;
    *(uint8_t*)0x7fff001fedbd = t504;
    *(uint8_t*)0x7fff001fedbc = t505;
    *(uint8_t*)0x7fff001fedbb = t506;
    *(uint8_t*)0x7fff001fedba = t507;
    *(uint8_t*)0x7fff001fedb9 = t508;
    *(uint64_t*)0x7fff001fedb8 = v3671;

    // 0x180591ee6: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t509;
    *(uint8_t*)0x7fff001fed96 = t510;
    *(uint8_t*)0x7fff001fed95 = t511;
    *(uint8_t*)0x7fff001fed94 = t512;
    *(uint8_t*)0x7fff001fed93 = t513;
    *(uint8_t*)0x7fff001fed92 = t514;
    *(uint8_t*)0x7fff001fed91 = t515;
    *(uint64_t*)0x7fff001fed90 = v3690;

    // 0x180591efe: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x180591f0f: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v3735;

    // 0x180591f22: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v3756;

    // 0x180591fca: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x18059200b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4023;

    // 0x18059203b: movdqu xmmword ptr [r14 + rsi], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint8_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x0;

    // 0x18059205d: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4131;

    // 0x18059206c: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v4158;

    // 0x180592076: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4171;

    // 0x1805920df: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v4307;

    // 0x180592114: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v4358;

    // 0x180592128: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint64_t*)0x7fff001ff0c0 = v4377;

    // 0x1805922e4: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4884;

    // 0x180592300: mov qword ptr [rbp - 0x188], r9
    *(uint64_t*)0x7fff001feca8 = v4924;

    // 0x1805923d7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5173;

    // 0x180592438: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x346169ac5a52294d;

    // 0x18059245b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5307;

    // 0x18059248e: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v5378;

    // 0x1805924a1: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v5205;

    // 0x1805924d4: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5439;

    // 0x1805924e1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5448;

    // 0x1805924ef: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5512;

    // 0x180592514: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5558;

    // 0x18059252a: cmp rcx, r10
    *(bytes<0>*)<sym> = v5503;

    // 0x180592530: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1805925ae: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5767;

    // 0x1805925b8: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v5785;

    // 0x1805925fe: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5862;

    // 0x180592617: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v5651;

    // 0x180592692: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v6049;

    // 0x18059271c: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v6217;

    // 0x180592734: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x66e76cde09007848;

    // 0x180592778: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x983000496c34d0c7;

    // 0x18059277e: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v6337;

    // 0x1805927c9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdee3c4edb8b342df;

    // 0x1805927d1: mov dword ptr [rbp - 0xd4], edx
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x18059284e: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v6607;

    // 0x180592874: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6662;

    // 0x180592887: mov qword ptr [rcx], rdi
    *(uint64_t*)0x7fff001fee40 = v6615;

    // 0x180592890: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v6605;

    // 0x180592899: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6731;

    // 0x1805928a7: mov qword ptr [rcx + 8], rax
    *(uint64_t*)0x7fff001fee48 = v6755;

    // 0x180592919: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v6846;

    // 0x1805929a5: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v6814;

    // 0x180592a05: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t516;
    *(uint8_t*)0x7fff001fedbe = t517;
    *(uint8_t*)0x7fff001fedbd = t518;
    *(uint8_t*)0x7fff001fedbc = t519;
    *(uint8_t*)0x7fff001fedbb = t520;
    *(uint8_t*)0x7fff001fedba = t521;
    *(uint8_t*)0x7fff001fedb9 = t522;
    *(uint64_t*)0x7fff001fedb8 = v7171;

    // 0x180592a4a: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t523;
    *(uint8_t*)0x7fff001fed9e = t524;
    *(uint8_t*)0x7fff001fed9d = t525;
    *(uint8_t*)0x7fff001fed9c = t526;
    *(uint8_t*)0x7fff001fed9b = t527;
    *(uint8_t*)0x7fff001fed9a = t528;
    *(uint8_t*)0x7fff001fed99 = t529;
    *(uint64_t*)0x7fff001fed98 = v7243;

    // 0x180592a65: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t530;
    *(uint8_t*)0x7fff001fedae = t531;
    *(uint8_t*)0x7fff001fedad = t532;
    *(uint8_t*)0x7fff001fedac = t533;
    *(uint8_t*)0x7fff001fedab = t534;
    *(uint8_t*)0x7fff001fedaa = t535;
    *(uint8_t*)0x7fff001feda9 = t536;
    *(uint64_t*)0x7fff001feda8 = v7280;

    // 0x180592a75: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t537;
    *(uint8_t*)0x7fff001fed66 = t538;
    *(uint8_t*)0x7fff001fed65 = t539;
    *(uint8_t*)0x7fff001fed64 = t540;
    *(uint8_t*)0x7fff001fed63 = t541;
    *(uint8_t*)0x7fff001fed62 = t542;
    *(uint8_t*)0x7fff001fed61 = t543;
    *(uint64_t*)0x7fff001fed60 = v7303;

    // 0x180592a9f: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v7350;

    // 0x180592ab5: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v7382;

    // 0x180592acd: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v7419;

    // 0x180592ae7: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v7458;

    // 0x180592af1: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v7473;

    // 0x180592b13: cmp rdx, rdi
    *(bytes<0>*)<sym> = v7499;

    // 0x180592b1e: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t544;
    *(uint8_t*)0x7fff001fee7e = t545;
    *(uint8_t*)0x7fff001fee7d = t546;
    *(uint8_t*)0x7fff001fee7c = t547;
    *(uint8_t*)0x7fff001fee7b = t548;
    *(uint8_t*)0x7fff001fee7a = t549;
    *(uint8_t*)0x7fff001fee79 = t550;
    *(uint64_t*)0x7fff001fee78 = v6944;

    // 0x180592b55: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7603;

    // 0x180592b60: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7631;

    // 0x180592b6e: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v7653;

    // 0x180592b8d: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v7690;

    // 0x180592ba2: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v7589;

    // 0x180592bc6: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v7787;

    // 0x180592bd8: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v7807;

    // 0x180592be3: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v7827;

    // 0x180592bee: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v7847;

    // 0x180592bff: cmp rdx, rbx
    *(bytes<0>*)<sym> = v7723;

    // 0x180592c0e: mov qword ptr [rdx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t551;
    *(uint8_t*)0x7fff001feebe = t552;
    *(uint8_t*)0x7fff001feebd = t553;
    *(uint8_t*)0x7fff001feebc = t554;
    *(uint8_t*)0x7fff001feebb = t555;
    *(uint8_t*)0x7fff001feeba = t556;
    *(uint8_t*)0x7fff001feeb9 = t557;
    *(uint64_t*)0x7fff001feeb8 = v7885;

    // 0x180592c3a: cmp rcx, rbx
    *(bytes<0>*)<sym> = v7763;

    // 0x180592c62: cmp rsi, rdx
    *(bytes<0>*)<sym> = v8009;

    // 0x180592caa: mov qword ptr [r9 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t558;
    *(uint8_t*)0x7fff001feec6 = t559;
    *(uint8_t*)0x7fff001feec5 = t560;
    *(uint8_t*)0x7fff001feec4 = t561;
    *(uint8_t*)0x7fff001feec3 = t562;
    *(uint8_t*)0x7fff001feec2 = t563;
    *(uint8_t*)0x7fff001feec1 = t564;
    *(uint64_t*)0x7fff001feec0 = v8125;

    // 0x180592cca: mov qword ptr [r9 + 0xb8], rax
    *(uint64_t*)0x7fff001feef8 = v8160;

    // 0x180592cff: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t565;
    *(uint8_t*)0x7fff001fee16 = t566;
    *(uint8_t*)0x7fff001fee15 = t567;
    *(uint8_t*)0x7fff001fee14 = t568;
    *(uint8_t*)0x7fff001fee13 = t569;
    *(uint8_t*)0x7fff001fee12 = t570;
    *(uint8_t*)0x7fff001fee11 = t571;
    *(uint64_t*)0x7fff001fee10 = v8230;

    // 0x180592d7d: cmp rax, rdx
    *(bytes<0>*)<sym> = v8337;

    // 0x180592dda: cmp r9, rdx
    *(bytes<0>*)<sym> = v8408;

    // 0x180592df3: cmp r13, rdx
    *(bytes<0>*)<sym> = v8468;

    // 0x180592e1c: cmp rcx, rdx
    *(bytes<0>*)<sym> = v8607;

    // 0x180592f8b: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t572;
    *(uint8_t*)0x7fff001fef66 = t573;
    *(uint8_t*)0x7fff001fef65 = t574;
    *(uint8_t*)0x7fff001fef64 = t575;
    *(uint8_t*)0x7fff001fef63 = t576;
    *(uint8_t*)0x7fff001fef62 = t577;
    *(uint8_t*)0x7fff001fef61 = t578;
    *(uint64_t*)0x7fff001fef60 = v9063;

    // 0x180592fca: mov qword ptr [r12 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v8725;

    // 0x180592fd2: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9145;

    // 0x180592fda: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9153;

    // 0x1805930d8: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9447;

    // 0x180593108: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9494;

    // 0x180c26fe9: push rbp
    *(uint8_t*)0x7fff001fee37 = t579;
    *(uint8_t*)0x7fff001fee36 = t580;
    *(uint8_t*)0x7fff001fee35 = t581;
    *(uint8_t*)0x7fff001fee34 = t582;
    *(uint8_t*)0x7fff001fee33 = t583;
    *(uint8_t*)0x7fff001fee32 = t584;
    *(uint8_t*)0x7fff001fee31 = t585;
    *(uint64_t*)0x7fff001fee30 = v9703;

    // 0x180c2700a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9734;

    // 0x180c2703e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7d00bcd0a6ece25b;

    // 0x180c27048: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9782;

    // 0x180c2705b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7d00bcd0a6ece25c;

    // 0x180c27068: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v9814;

    // 0x180c2707d: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xfbf37b60c57acd13;

    // 0x180c27091: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xfbf37b60c57acd14;

    // 0x180c270aa: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v9877;

    // 0x180c270ce: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v9866;

    // 0x180c270e9: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xd766929eefcb06f0;

    // 0x180c270f0: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v9968;

    // 0x180c27102: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v10001;

    // 0x180c2710e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t586;
    *(uint8_t*)0x7fff001fecae = t587;
    *(uint8_t*)0x7fff001fecad = t588;
    *(uint8_t*)0x7fff001fecac = t589;
    *(uint8_t*)0x7fff001fecab = t590;
    *(uint8_t*)0x7fff001fecaa = t591;
    *(uint8_t*)0x7fff001feca9 = t592;
    *(uint64_t*)0x7fff001feca8 = v10014;

    // 0x180c2711a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t593;
    *(uint8_t*)0x7fff001fedb6 = t594;
    *(uint8_t*)0x7fff001fedb5 = t595;
    *(uint8_t*)0x7fff001fedb4 = t596;
    *(uint8_t*)0x7fff001fedb3 = t597;
    *(uint8_t*)0x7fff001fedb2 = t598;
    *(uint8_t*)0x7fff001fedb1 = t599;
    *(uint64_t*)0x7fff001fedb0 = v10027;

    // 0x180c27126: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t600;
    *(uint8_t*)0x7fff001fedae = t601;
    *(uint8_t*)0x7fff001fedad = t602;
    *(uint8_t*)0x7fff001fedac = t603;
    *(uint8_t*)0x7fff001fedab = t604;
    *(uint8_t*)0x7fff001fedaa = t605;
    *(uint8_t*)0x7fff001feda9 = t606;
    *(uint64_t*)0x7fff001feda8 = v10040;

    // 0x180c27135: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t607;
    *(uint8_t*)0x7fff001feda6 = t608;
    *(uint8_t*)0x7fff001feda5 = t609;
    *(uint8_t*)0x7fff001feda4 = t610;
    *(uint8_t*)0x7fff001feda3 = t611;
    *(uint8_t*)0x7fff001feda2 = t612;
    *(uint8_t*)0x7fff001feda1 = t613;
    *(uint64_t*)0x7fff001feda0 = v10053;

    // 0x180c27154: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t614;
    *(uint8_t*)0x7fff001fed86 = t615;
    *(uint8_t*)0x7fff001fed85 = t616;
    *(uint8_t*)0x7fff001fed84 = t617;
    *(uint8_t*)0x7fff001fed83 = t618;
    *(uint8_t*)0x7fff001fed82 = t619;
    *(uint8_t*)0x7fff001fed81 = t620;
    *(uint64_t*)0x7fff001fed80 = v10070;

    // 0x180c27163: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t621;
    *(uint8_t*)0x7fff001fec8e = t622;
    *(uint8_t*)0x7fff001fec8d = t623;
    *(uint8_t*)0x7fff001fec8c = t624;
    *(uint8_t*)0x7fff001fec8b = t625;
    *(uint8_t*)0x7fff001fec8a = t626;
    *(uint8_t*)0x7fff001fec89 = t627;
    *(uint64_t*)0x7fff001fec88 = v10083;

    // 0x180c27172: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v10096;

    // 0x180c27181: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t628;
    *(uint8_t*)0x7fff001fec7e = t629;
    *(uint8_t*)0x7fff001fec7d = t630;
    *(uint8_t*)0x7fff001fec7c = t631;
    *(uint8_t*)0x7fff001fec7b = t632;
    *(uint8_t*)0x7fff001fec7a = t633;
    *(uint8_t*)0x7fff001fec79 = t634;
    *(uint64_t*)0x7fff001fec78 = v10109;

    // 0x180c27190: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t635;
    *(uint8_t*)0x7fff001fed56 = t636;
    *(uint8_t*)0x7fff001fed55 = t637;
    *(uint8_t*)0x7fff001fed54 = t638;
    *(uint8_t*)0x7fff001fed53 = t639;
    *(uint8_t*)0x7fff001fed52 = t640;
    *(uint8_t*)0x7fff001fed51 = t641;
    *(uint64_t*)0x7fff001fed50 = v10122;

    // 0x180c2719f: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v10135;

    // 0x180c271ae: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v10148;

    // 0x180c271bd: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v10161;

    // 0x180c271cc: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t642;
    *(uint8_t*)0x7fff001fec5e = t643;
    *(uint8_t*)0x7fff001fec5d = t644;
    *(uint8_t*)0x7fff001fec5c = t645;
    *(uint8_t*)0x7fff001fec5b = t646;
    *(uint8_t*)0x7fff001fec5a = t647;
    *(uint8_t*)0x7fff001fec59 = t648;
    *(uint64_t*)0x7fff001fec58 = v10174;

    // 0x180c271db: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10187;

    // 0x180c271ea: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10200;

    // 0x180c2720c: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10213;

    // 0x180c27219: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xc;

    // 0x180c27231: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27262: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10371;

    // 0x180c27286: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v9061;

    // 0x180c2729d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10426;

    // 0x180c272b4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10386;

    // 0x180c272bb: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10445;

    // 0x180c272d6: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v10506;

    // 0x180c272dd: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v10068;

    // 0x180c272fe: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10566;

    // 0x180c27317: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10595;

    // 0x180c2733e: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v9730;

    // 0x180c27346: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v10066;

    // 0x180c27353: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2735d: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27390: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c273a1: mov qword ptr [r8 + rbx], rdx
    *(uint8_t*)0x7fff001ff04f = t649;
    *(uint8_t*)0x7fff001ff04e = t650;
    *(uint8_t*)0x7fff001ff04d = t651;
    *(uint8_t*)0x7fff001ff04c = t652;
    *(uint8_t*)0x7fff001ff04b = t653;
    *(uint8_t*)0x7fff001ff04a = t654;
    *(uint8_t*)0x7fff001ff049 = t655;
    *(uint64_t*)0x7fff001ff048 = v10832;

    // 0x180c273a8: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c273bd: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2741a: mov qword ptr [rcx + r9], rdi
    *(uint8_t*)0x7fff001ff057 = 0xc5;
    *(uint8_t*)0x7fff001ff056 = 0x82;
    *(uint8_t*)0x7fff001ff055 = 0x50;
    *(uint8_t*)0x7fff001ff054 = 0xd6;
    *(uint8_t*)0x7fff001ff053 = 0x46;
    *(uint8_t*)0x7fff001ff052 = 0xb0;
    *(uint8_t*)0x7fff001ff051 = 0x13;
    *(uint64_t*)0x7fff001ff050 = v11005;

    // 0x180c27460: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27466: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v11104;

    // 0x180c27470: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180c27480: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10956;

    // 0x180c274b4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c274ba: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v11216;

    // 0x180c274c7: mov qword ptr [rbp - 0x190], rdx
    *(uint64_t*)0x7fff001feca0 = v11229;

    // 0x180c2750a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27510: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v11326;

    // 0x180c2751f: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x180c27539: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11352;

    // 0x180c275a2: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v11519;

    // 0x180c275d7: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v11603;

    // 0x180c275e8: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v11627;

    // 0x180c275f9: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27600: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27632: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v11625;

    // 0x180c2763d: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v11757;

    // 0x180c2764b: mov qword ptr [rbp - 0x158], rbx
    *(uint64_t*)0x7fff001fecd8 = v11777;

    // 0x180c2765e: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2766c: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2767a: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27687: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27797: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t656;
    *(uint8_t*)0x7fff001fecfe = t657;
    *(uint8_t*)0x7fff001fecfd = t658;
    *(uint8_t*)0x7fff001fecfc = t659;
    *(uint8_t*)0x7fff001fecfb = t660;
    *(uint8_t*)0x7fff001fecfa = t661;
    *(uint8_t*)0x7fff001fecf9 = t662;
    *(uint64_t*)0x7fff001fecf8 = v12056;

    // 0x180c277dd: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t663;
    *(uint8_t*)0x7fff001fecb6 = t664;
    *(uint8_t*)0x7fff001fecb5 = t665;
    *(uint8_t*)0x7fff001fecb4 = t666;
    *(uint8_t*)0x7fff001fecb3 = t667;
    *(uint8_t*)0x7fff001fecb2 = t668;
    *(uint8_t*)0x7fff001fecb1 = t669;
    *(uint64_t*)0x7fff001fecb0 = v12301;

    // 0x180c27832: cmp r14, rax
    *(bytes<0>*)<sym> = t670;

    // 0x180c2783d: and eax, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x180c2783f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t672;
    *(uint8_t*)0x7fff001fedfe = t673;
    *(uint8_t*)0x7fff001fedfd = t674;
    *(uint8_t*)0x7fff001fedfc = t675;
    *(uint8_t*)0x7fff001fedfb = t676;
    *(uint8_t*)0x7fff001fedfa = t677;
    *(uint8_t*)0x7fff001fedf9 = t678;
    *(uint64_t*)0x7fff001fedf8 = v12418;

    // 0x180c27856: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12446;

    // 0x180c2789e: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v12537;

    // 0x180c27917: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v12679;

    // 0x180c2791f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t679;
    *(uint8_t*)0x7fff001fede6 = t680;
    *(uint8_t*)0x7fff001fede5 = t681;
    *(uint8_t*)0x7fff001fede4 = t682;
    *(uint8_t*)0x7fff001fede3 = t683;
    *(uint8_t*)0x7fff001fede2 = t684;
    *(uint8_t*)0x7fff001fede1 = t685;
    *(uint64_t*)0x7fff001fede0 = v12697;

    // 0x180c27947: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12743;

    // 0x180c2794f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12756;

    // 0x180c27963: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v12780;

    // 0x180c279b1: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v12873;

    // 0x180c279be: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v12891;

    // 0x180c279fb: mov qword ptr [rcx + r9], rdi
    *(uint64_t*)0x7fff001fec38 = v11960;

    // 0x180c27a20: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v13006;

    // 0x180c27a2c: mov dword ptr [rbp - 0x94], ecx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x180c27a68: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v13077;

    // 0x180c27a76: mov qword ptr [rbp - 0x170], r11
    *(uint64_t*)0x7fff001fecc0 = v13101;

    // 0x180c27aa4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13161;

    // 0x180c27bfc: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t686;
    *(uint8_t*)0x7fff001fecee = t687;
    *(uint8_t*)0x7fff001feced = t688;
    *(uint8_t*)0x7fff001fecec = t689;
    *(uint8_t*)0x7fff001feceb = t690;
    *(uint8_t*)0x7fff001fecea = t691;
    *(uint8_t*)0x7fff001fece9 = t692;
    *(uint64_t*)0x7fff001fece8 = v13557;

    // 0x180c27c3d: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v13659;

    // 0x180c27c54: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t693;
    *(uint8_t*)0x7fff001fede6 = t694;
    *(uint8_t*)0x7fff001fede5 = t695;
    *(uint8_t*)0x7fff001fede4 = t696;
    *(uint8_t*)0x7fff001fede3 = t697;
    *(uint8_t*)0x7fff001fede2 = t698;
    *(uint8_t*)0x7fff001fede1 = t699;
    *(uint64_t*)0x7fff001fede0 = v13693;

    // 0x180c27d16: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v13888;

    // 0x180c27d26: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v13913;

    // 0x180c27d3e: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v13948;

    // 0x180c27d5d: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13996;

    // 0x180c27d64: and r8d, ebx
    *(bytes<0>*)<sym> = t700;

    // 0x180c27d6a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t701;
    *(uint8_t*)0x7fff001fedd6 = t702;
    *(uint8_t*)0x7fff001fedd5 = t703;
    *(uint8_t*)0x7fff001fedd4 = t704;
    *(uint8_t*)0x7fff001fedd3 = t705;
    *(uint8_t*)0x7fff001fedd2 = t706;
    *(uint8_t*)0x7fff001fedd1 = t707;
    *(uint64_t*)0x7fff001fedd0 = v14022;

    // 0x180c27d71: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v14040;

    // 0x180c27d7c: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v14062;

    // 0x180c27dc5: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t708;
    *(uint8_t*)0x7fff001fedb6 = t709;
    *(uint8_t*)0x7fff001fedb5 = t710;
    *(uint8_t*)0x7fff001fedb4 = t711;
    *(uint8_t*)0x7fff001fedb3 = t712;
    *(uint8_t*)0x7fff001fedb2 = t713;
    *(uint8_t*)0x7fff001fedb1 = t714;
    *(uint64_t*)0x7fff001fedb0 = v14142;

    // 0x180c27dde: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t715;
    *(uint8_t*)0x7fff001fedae = t716;
    *(uint8_t*)0x7fff001fedad = t717;
    *(uint8_t*)0x7fff001fedac = t718;
    *(uint8_t*)0x7fff001fedab = t719;
    *(uint8_t*)0x7fff001fedaa = t720;
    *(uint8_t*)0x7fff001feda9 = t721;
    *(uint64_t*)0x7fff001feda8 = v14177;

    // 0x180c27de9: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v14196;

    // 0x180c27e43: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27e4a: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27e8b: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27e94: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27eaf: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27f7b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t722;
    *(uint8_t*)0x7fff001fee46 = t723;
    *(uint8_t*)0x7fff001fee45 = t724;
    *(uint8_t*)0x7fff001fee44 = t725;
    *(uint8_t*)0x7fff001fee43 = t726;
    *(uint8_t*)0x7fff001fee42 = t727;
    *(uint8_t*)0x7fff001fee41 = t728;
    *(uint64_t*)0x7fff001fee40 = v14712;

    // 0x180c27f86: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v14725;

    // 0x180c27f8b: mov qword ptr [r12 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t729;
    *(uint8_t*)0x7fff001fee7e = t730;
    *(uint8_t*)0x7fff001fee7d = t731;
    *(uint8_t*)0x7fff001fee7c = t732;
    *(uint8_t*)0x7fff001fee7b = t733;
    *(uint8_t*)0x7fff001fee7a = t734;
    *(uint8_t*)0x7fff001fee79 = t735;
    *(uint64_t*)0x7fff001fee78 = v14124;

    // 0x180c27f94: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t736;
    *(uint8_t*)0x7fff001feebe = t737;
    *(uint8_t*)0x7fff001feebd = t738;
    *(uint8_t*)0x7fff001feebc = t739;
    *(uint8_t*)0x7fff001feebb = t740;
    *(uint8_t*)0x7fff001feeba = t741;
    *(uint8_t*)0x7fff001feeb9 = t742;
    *(uint64_t*)0x7fff001feeb8 = v14749;

    // 0x180c27fa0: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t743;
    *(uint8_t*)0x7fff001feec6 = t744;
    *(uint8_t*)0x7fff001feec5 = t745;
    *(uint8_t*)0x7fff001feec4 = t746;
    *(uint8_t*)0x7fff001feec3 = t747;
    *(uint8_t*)0x7fff001feec2 = t748;
    *(uint8_t*)0x7fff001feec1 = t749;
    *(uint64_t*)0x7fff001feec0 = v14762;

    // 0x180c27fa8: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t750;
    *(uint8_t*)0x7fff001feee6 = t751;
    *(uint8_t*)0x7fff001feee5 = t752;
    *(uint8_t*)0x7fff001feee4 = t753;
    *(uint8_t*)0x7fff001feee3 = t754;
    *(uint8_t*)0x7fff001feee2 = t755;
    *(uint8_t*)0x7fff001feee1 = t756;
    *(uint64_t*)0x7fff001feee0 = v14686;

    // 0x180c27fe8: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v14829;

    // 0x180c28030: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t757;
    *(uint8_t*)0x7fff001fef0e = t758;
    *(uint8_t*)0x7fff001fef0d = t759;
    *(uint8_t*)0x7fff001fef0c = t760;
    *(uint8_t*)0x7fff001fef0b = t761;
    *(uint8_t*)0x7fff001fef0a = t762;
    *(uint8_t*)0x7fff001fef09 = t763;
    *(uint64_t*)0x7fff001fef08 = v14889;

    // 0x180c2808c: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t764;
    *(uint8_t*)0x7fff001fef36 = t765;
    *(uint8_t*)0x7fff001fef35 = t766;
    *(uint8_t*)0x7fff001fef34 = t767;
    *(uint8_t*)0x7fff001fef33 = t768;
    *(uint8_t*)0x7fff001fef32 = t769;
    *(uint8_t*)0x7fff001fef31 = t770;
    *(uint64_t*)0x7fff001fef30 = v14976;

    // 0x180c280d6: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v15055;

    // 0x180c2813b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15147;

    // 0x180c281ac: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t771;
    *(uint8_t*)0x7fff001fef66 = t772;
    *(uint8_t*)0x7fff001fef65 = t773;
    *(uint8_t*)0x7fff001fef64 = t774;
    *(uint8_t*)0x7fff001fef63 = t775;
    *(uint8_t*)0x7fff001fef62 = t776;
    *(uint8_t*)0x7fff001fef61 = t777;
    *(uint64_t*)0x7fff001fef60 = v15169;

    // 0x180c28263: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t778;
    *(uint8_t*)0x7fff001fef7e = t779;
    *(uint8_t*)0x7fff001fef7d = t780;
    *(uint8_t*)0x7fff001fef7c = t781;
    *(uint8_t*)0x7fff001fef7b = t782;
    *(uint8_t*)0x7fff001fef7a = t783;
    *(uint8_t*)0x7fff001fef79 = t784;
    *(uint64_t*)0x7fff001fef78 = v15230;

    // 0x180c2826b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v15482;

    // 0x180c28273: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v15472;

    // 0x180c28291: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15539;

    // 0x180c282fb: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t785;
    *(uint8_t*)0x7fff001fefbe = t786;
    *(uint8_t*)0x7fff001fefbd = t787;
    *(uint8_t*)0x7fff001fefbc = t788;
    *(uint8_t*)0x7fff001fefbb = t789;
    *(uint8_t*)0x7fff001fefba = t790;
    *(uint8_t*)0x7fff001fefb9 = t791;
    *(uint64_t*)0x7fff001fefb8 = v15635;

    // 0x180c2838e: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v15788;

    // 0x180c28396: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v15769;

    // 0x180c2844f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t792;
    *(uint8_t*)0x7fff001fefde = t793;
    *(uint8_t*)0x7fff001fefdd = t794;
    *(uint8_t*)0x7fff001fefdc = t795;
    *(uint8_t*)0x7fff001fefdb = t796;
    *(uint8_t*)0x7fff001fefda = t797;
    *(uint8_t*)0x7fff001fefd9 = t798;
    *(uint64_t*)0x7fff001fefd8 = v15999;

    // 0x180c28486: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0x61;
    *(uint64_t*)0x7fff001fefe0 = v16052;

    // 0x1816a90ed: push rbp
    *(uint8_t*)0x7fff001fee37 = t799;
    *(uint8_t*)0x7fff001fee36 = t800;
    *(uint8_t*)0x7fff001fee35 = t801;
    *(uint8_t*)0x7fff001fee34 = t802;
    *(uint8_t*)0x7fff001fee33 = t803;
    *(uint8_t*)0x7fff001fee32 = t804;
    *(uint8_t*)0x7fff001fee31 = t805;
    *(uint64_t*)0x7fff001fee30 = v16269;

    // 0x1816a912d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16313;

    // 0x1816a914b: cmp r10, rcx
    *(bytes<0>*)<sym> = t806;

    // 0x1816a914e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t807;
    *(uint8_t*)0x7fff001fee2e = t807;

    // 0x1816a915e: cmp r10, rcx
    *(bytes<0>*)<sym> = t808;

    // 0x1816a9168: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v16385;

    // 0x1816a9178: cmp r10, rcx
    *(bytes<0>*)<sym> = t809;

    // 0x1816a917f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v16417;

    // 0x1816a918f: cmp r10, rcx
    *(bytes<0>*)<sym> = t810;

    // 0x1816a9196: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v16447;

    // 0x1816a91a7: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t811;
    *(uint8_t*)0x7fff001fedfe = t812;
    *(uint8_t*)0x7fff001fedfd = t813;
    *(uint8_t*)0x7fff001fedfc = t814;
    *(uint8_t*)0x7fff001fedfb = t815;
    *(uint8_t*)0x7fff001fedfa = t816;
    *(uint8_t*)0x7fff001fedf9 = t817;
    *(uint64_t*)0x7fff001fedf8 = v16460;

    // 0x1816a922c: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v16298;

    // 0x1816a9255: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v16609;

    // 0x1816a92aa: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcd3854eebccf0489;

    // 0x1816a92b8: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16799;

    // 0x1816a92d2: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v16825;

    // 0x1816a92dd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t818;
    *(uint8_t*)0x7fff001fed16 = t819;
    *(uint8_t*)0x7fff001fed15 = t820;
    *(uint8_t*)0x7fff001fed14 = t821;
    *(uint8_t*)0x7fff001fed13 = t822;
    *(uint8_t*)0x7fff001fed12 = t823;
    *(uint8_t*)0x7fff001fed11 = t824;
    *(uint64_t*)0x7fff001fed10 = v16844;

    // 0x1816a92e9: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v16857;

    // 0x1816a92f2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t825;
    *(uint8_t*)0x7fff001fed4e = t826;
    *(uint8_t*)0x7fff001fed4d = t827;
    *(uint8_t*)0x7fff001fed4c = t828;
    *(uint8_t*)0x7fff001fed4b = t829;
    *(uint8_t*)0x7fff001fed4a = t830;
    *(uint8_t*)0x7fff001fed49 = t831;
    *(uint64_t*)0x7fff001fed48 = v16870;

    // 0x1816a92fe: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t832;
    *(uint8_t*)0x7fff001fece6 = t833;
    *(uint8_t*)0x7fff001fece5 = t834;
    *(uint8_t*)0x7fff001fece4 = t835;
    *(uint8_t*)0x7fff001fece3 = t836;
    *(uint8_t*)0x7fff001fece2 = t837;
    *(uint8_t*)0x7fff001fece1 = t838;
    *(uint64_t*)0x7fff001fece0 = v16883;

    // 0x1816a930d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t839;
    *(uint8_t*)0x7fff001fed46 = t840;
    *(uint8_t*)0x7fff001fed45 = t841;
    *(uint8_t*)0x7fff001fed44 = t842;
    *(uint8_t*)0x7fff001fed43 = t843;
    *(uint8_t*)0x7fff001fed42 = t844;
    *(uint8_t*)0x7fff001fed41 = t845;
    *(uint64_t*)0x7fff001fed40 = v16896;

    // 0x1816a931c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t846;
    *(uint8_t*)0x7fff001fed9e = t847;
    *(uint8_t*)0x7fff001fed9d = t848;
    *(uint8_t*)0x7fff001fed9c = t849;
    *(uint8_t*)0x7fff001fed9b = t850;
    *(uint8_t*)0x7fff001fed9a = t851;
    *(uint8_t*)0x7fff001fed99 = t852;
    *(uint64_t*)0x7fff001fed98 = v16909;

    // 0x1816a932b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16922;

    // 0x1816a9337: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t853;
    *(uint8_t*)0x7fff001fecde = t854;
    *(uint8_t*)0x7fff001fecdd = t855;
    *(uint8_t*)0x7fff001fecdc = t856;
    *(uint8_t*)0x7fff001fecdb = t857;
    *(uint8_t*)0x7fff001fecda = t858;
    *(uint8_t*)0x7fff001fecd9 = t859;
    *(uint64_t*)0x7fff001fecd8 = v16935;

    // 0x1816a9346: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v16948;

    // 0x1816a9355: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t860;
    *(uint8_t*)0x7fff001fecc6 = t861;
    *(uint8_t*)0x7fff001fecc5 = t862;
    *(uint8_t*)0x7fff001fecc4 = t863;
    *(uint8_t*)0x7fff001fecc3 = t864;
    *(uint8_t*)0x7fff001fecc2 = t865;
    *(uint8_t*)0x7fff001fecc1 = t866;
    *(uint64_t*)0x7fff001fecc0 = v16961;

    // 0x1816a9364: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t867;
    *(uint8_t*)0x7fff001fecbe = t868;
    *(uint8_t*)0x7fff001fecbd = t869;
    *(uint8_t*)0x7fff001fecbc = t870;
    *(uint8_t*)0x7fff001fecbb = t871;
    *(uint8_t*)0x7fff001fecba = t872;
    *(uint8_t*)0x7fff001fecb9 = t873;
    *(uint64_t*)0x7fff001fecb8 = v16974;

    // 0x1816a9373: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t874;
    *(uint8_t*)0x7fff001fecb6 = t875;
    *(uint8_t*)0x7fff001fecb5 = t876;
    *(uint8_t*)0x7fff001fecb4 = t877;
    *(uint8_t*)0x7fff001fecb3 = t878;
    *(uint8_t*)0x7fff001fecb2 = t879;
    *(uint8_t*)0x7fff001fecb1 = t880;
    *(uint64_t*)0x7fff001fecb0 = v16987;

    // 0x1816a9392: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t881;
    *(uint8_t*)0x7fff001fed96 = t882;
    *(uint8_t*)0x7fff001fed95 = t883;
    *(uint8_t*)0x7fff001fed94 = t884;
    *(uint8_t*)0x7fff001fed93 = t885;
    *(uint8_t*)0x7fff001fed92 = t886;
    *(uint8_t*)0x7fff001fed91 = t887;
    *(uint64_t*)0x7fff001fed90 = v16300;

    // 0x1816a93b3: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v16296;

    // 0x1816a940e: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v17002;

    // 0x1816a941c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v17077;

    // 0x1816a9429: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9430: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9452: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v14710;

    // 0x1816a9460: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9475: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a947f: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9523: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v17422;

    // 0x1816a954f: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v17480;

    // 0x1816a95a1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a95e6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v17793;

    // 0x1816a9612: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v17098;

    // 0x1816a961d: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v17739;

    // 0x1816a96aa: mov dword ptr [rbp - 0xd8], edi
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x1816a96cd: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v18058;

    // 0x1816a96d7: mov dword ptr [rbp - 0xc8], ebx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1816a96eb: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v18107;

    // 0x1816a96f5: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1816a96ff: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x1816a972d: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17982;

    // 0x1816a973b: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v18248;

    // 0x1816a9746: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v18268;

    // 0x1816a9751: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a975b: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a976b: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9776: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a97b4: mov qword ptr [rcx + r8], rax
    *(uint64_t*)0x7fff001feca0 = v18440;

    // 0x1816a97e5: cmp rax, rdx
    *(bytes<0>*)<sym> = t888;

    // 0x1816a97e8: adc ecx, 0
    *(bytes<0>*)<sym> = t889;

    // 0x1816a985b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v18580;

    // 0x1816a98dd: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v18622;

    // 0x1816a9928: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t890;
    *(uint8_t*)0x7fff001fed66 = t891;
    *(uint8_t*)0x7fff001fed65 = t892;
    *(uint8_t*)0x7fff001fed64 = t893;
    *(uint8_t*)0x7fff001fed63 = t894;
    *(uint8_t*)0x7fff001fed62 = t895;
    *(uint8_t*)0x7fff001fed61 = t896;
    *(uint64_t*)0x7fff001fed60 = v18832;

    // 0x1816a9947: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v18869;

    // 0x1816a998f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1ad76e3701798572;

    // 0x1816a99b3: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v19002;

    // 0x1816a99ec: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t897;
    *(uint8_t*)0x7fff001fecf6 = t898;
    *(uint8_t*)0x7fff001fecf5 = t899;
    *(uint8_t*)0x7fff001fecf4 = t900;
    *(uint8_t*)0x7fff001fecf3 = t901;
    *(uint8_t*)0x7fff001fecf2 = t902;
    *(uint8_t*)0x7fff001fecf1 = t903;
    *(uint64_t*)0x7fff001fecf0 = v19076;

    // 0x1816a9a19: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v19058;

    // 0x1816a9a29: cmp dword ptr [rbp - 0xd8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9a34: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9a71: cmp dword ptr [rbp - 0xc8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9a7d: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9a8d: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9a97: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9acc: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v19447;

    // 0x1816a9b0a: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x5e;
    *(uint8_t*)0x7fff001fed56 = 0x8c;
    *(uint8_t*)0x7fff001fed55 = 0x40;
    *(uint8_t*)0x7fff001fed54 = 0xa2;
    *(uint8_t*)0x7fff001fed53 = 0xf7;
    *(uint8_t*)0x7fff001fed52 = 0xb9;
    *(uint8_t*)0x7fff001fed51 = 0xfc;
    *(uint64_t*)0x7fff001fed50 = v19516;

    // 0x1816a9b51: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v19594;

    // 0x1816a9b6d: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9b76: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9ba8: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19720;

    // 0x1816a9bbb: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9bd1: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9bd8: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a9c5d: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x8b;
    *(uint8_t*)0x7fff001fed5e = 0xd2;
    *(uint8_t*)0x7fff001fed5d = 0x97;
    *(uint8_t*)0x7fff001fed5c = 0x9b;
    *(uint8_t*)0x7fff001fed5b = 0x5c;
    *(uint8_t*)0x7fff001fed5a = 0x9;
    *(uint8_t*)0x7fff001fed59 = 0xa7;
    *(uint64_t*)0x7fff001fed58 = v19984;

    // 0x1816a9d30: cmp r8, rax
    *(bytes<0>*)<sym> = 0xddf72bdb1cca5281;

    // 0x1816a9d3d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20244;

    // 0x1816a9dae: mov ecx, eax
    *(bytes<0>*)<sym> = t904;

    // 0x1816a9db3: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = t905;
    *(uint8_t*)0x7fff001fee2f = t905;

    // 0x1816a9db6: mov ecx, eax
    *(bytes<0>*)<sym> = t904;

    // 0x1816a9dbf: and ecx, r11d
    *(bytes<0>*)<sym> = t906;

    // 0x1816a9dc2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t907;
    *(uint8_t*)0x7fff001fee1e = t908;
    *(uint8_t*)0x7fff001fee1d = t909;
    *(uint8_t*)0x7fff001fee1c = t910;
    *(uint8_t*)0x7fff001fee1b = t911;
    *(uint8_t*)0x7fff001fee1a = t912;
    *(uint8_t*)0x7fff001fee19 = t913;
    *(uint64_t*)0x7fff001fee18 = v20404;

    // 0x1816a9de6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x59f107415ed178bc;

    // 0x1816a9e2b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc01547c6d45dff63;

    // 0x1816a9e71: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb521e9cadbec1c5a;

    // 0x1816a9ea3: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v20670;

    // 0x1816a9eb1: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x80;
    *(uint8_t*)0x7fff001fecfe = 0xc0;
    *(uint8_t*)0x7fff001fecfd = 0x81;
    *(uint8_t*)0x7fff001fecfc = 0x4;
    *(uint8_t*)0x7fff001fecfb = 0xbb;
    *(uint8_t*)0x7fff001fecfa = 0xbb;
    *(uint8_t*)0x7fff001fecf9 = 0x26;
    *(uint64_t*)0x7fff001fecf8 = v20701;

    // 0x1816a9efb: and r13d, r11d
    *(bytes<0>*)<sym> = t914;

    // 0x1816a9efe: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t915;
    *(uint8_t*)0x7fff001fedde = t916;
    *(uint8_t*)0x7fff001feddd = t917;
    *(uint8_t*)0x7fff001feddc = t918;
    *(uint8_t*)0x7fff001feddb = t919;
    *(uint8_t*)0x7fff001fedda = t920;
    *(uint8_t*)0x7fff001fedd9 = t921;
    *(uint64_t*)0x7fff001fedd8 = v20790;

    // 0x1816a9f0d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x5e;
    *(uint8_t*)0x7fff001fed76 = 0x7d;
    *(uint8_t*)0x7fff001fed75 = 0xda;
    *(uint8_t*)0x7fff001fed74 = 0x60;
    *(uint8_t*)0x7fff001fed73 = 0x2f;
    *(uint8_t*)0x7fff001fed72 = 0x70;
    *(uint8_t*)0x7fff001fed71 = 0x21;
    *(uint64_t*)0x7fff001fed70 = v20819;

    // 0x1816aa026: mov edx, r11d
    *(bytes<0>*)<sym> = t922;

    // 0x1816aa040: movzx edx, dl
    *(bytes<0>*)<sym> = t923;
    *(bytes<0>*)<sym> = t924;

    // 0x1816aa043: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t925;
    *(uint8_t*)0x7fff001fedf6 = t926;
    *(uint8_t*)0x7fff001fedf5 = t927;
    *(uint8_t*)0x7fff001fedf4 = t928;
    *(uint8_t*)0x7fff001fedf3 = t929;
    *(uint8_t*)0x7fff001fedf2 = t930;
    *(uint8_t*)0x7fff001fedf1 = t931;
    *(uint64_t*)0x7fff001fedf0 = v21184;

    // 0x1816aa062: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21219;

    // 0x1816aa09a: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t932;
    *(uint8_t*)0x7fff001fedb6 = t933;
    *(uint8_t*)0x7fff001fedb5 = t934;
    *(uint8_t*)0x7fff001fedb4 = t935;
    *(uint8_t*)0x7fff001fedb3 = t936;
    *(uint8_t*)0x7fff001fedb2 = t937;
    *(uint8_t*)0x7fff001fedb1 = t938;
    *(uint64_t*)0x7fff001fedb0 = v21303;

    // 0x1816aa0ae: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816aa0cb: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816aa13e: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x22;
    *(uint8_t*)0x7fff001fed86 = 0x6e;
    *(uint8_t*)0x7fff001fed85 = 0x4e;
    *(uint8_t*)0x7fff001fed84 = 0x1b;
    *(uint8_t*)0x7fff001fed83 = 0x2a;
    *(uint8_t*)0x7fff001fed82 = 0x7;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v21468;

    // 0x1816aa1d8: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816aa1fb: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816aa203: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816aa237: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0xdd;
    *(uint8_t*)0x7fff001fed8e = 0x91;
    *(uint8_t*)0x7fff001fed8d = 0xb1;
    *(uint8_t*)0x7fff001fed8c = 0xe4;
    *(uint8_t*)0x7fff001fed8b = 0xd5;
    *(uint8_t*)0x7fff001fed8a = 0xf8;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v21820;

    // 0x1816aa26e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v21893;

    // 0x1816aa27b: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816aa2a5: cmp edi, eax
    *(bytes<0>*)<sym> = 0xd743ab20;

    // 0x1816aa2ac: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816aa2b5: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x1816aa2bb: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x57;
    *(uint8_t*)0x7fff001fed7a = 0x43;
    *(uint8_t*)0x7fff001fed79 = 0xab;
    *(uint64_t*)0x7fff001fed78 = v21889;

    // 0x1816aa2da: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v22064;

    // 0x1816aa303: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816aa30a: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816aa336: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0xeb2be30a;

    // 0x1816aa33d: cmp edi, 0x14d41cf7
    *(bytes<0>*)<sym> = 0xeb2be30a;

    // 0x1816aa34e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x6b;
    *(uint8_t*)0x7fff001fede2 = 0x2b;
    *(uint8_t*)0x7fff001fede1 = 0xe3;
    *(uint64_t*)0x7fff001fede0 = v22225;

    // 0x1816aa35d: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816aa36e: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816aa37f: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816aa38e: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x3;

    // 0x1816aa45a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t939;
    *(uint8_t*)0x7fff001fedd6 = t940;
    *(uint8_t*)0x7fff001fedd5 = t941;
    *(uint8_t*)0x7fff001fedd4 = t942;
    *(uint8_t*)0x7fff001fedd3 = t929;
    *(uint8_t*)0x7fff001fedd2 = t930;
    *(uint8_t*)0x7fff001fedd1 = t931;
    *(uint64_t*)0x7fff001fedd0 = v22600;

    // 0x1816aa4ad: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t943;
    *(uint8_t*)0x7fff001fed4e = t944;
    *(uint8_t*)0x7fff001fed4d = t945;
    *(uint8_t*)0x7fff001fed4c = t946;
    *(uint8_t*)0x7fff001fed4b = t947;
    *(uint8_t*)0x7fff001fed4a = t948;
    *(uint8_t*)0x7fff001fed49 = t949;
    *(uint64_t*)0x7fff001fed48 = v22708;

    // 0x1816aa4b4: movzx r13d, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t905;
    *(bytes<0>*)<sym> = t950;

    // 0x1816aa4bc: and r10d, 1
    *(bytes<0>*)<sym> = t951;

    // 0x1816aa4e6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t952;
    *(uint8_t*)0x7fff001fee16 = t953;
    *(uint8_t*)0x7fff001fee15 = t954;
    *(uint8_t*)0x7fff001fee14 = t955;
    *(uint8_t*)0x7fff001fee13 = t919;
    *(uint8_t*)0x7fff001fee12 = t920;
    *(uint8_t*)0x7fff001fee11 = t921;
    *(uint64_t*)0x7fff001fee10 = v22760;

    // 0x1816aa4ed: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t956;
    *(uint8_t*)0x7fff001fedee = t957;
    *(uint8_t*)0x7fff001feded = t958;
    *(uint8_t*)0x7fff001fedec = t959;
    *(uint8_t*)0x7fff001fedeb = t960;
    *(uint8_t*)0x7fff001fedea = t961;
    *(uint8_t*)0x7fff001fede9 = t962;
    *(uint64_t*)0x7fff001fede8 = v22778;

    // 0x1816aa544: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t963;
    *(uint8_t*)0x7fff001fed3e = t964;
    *(uint8_t*)0x7fff001fed3d = t965;
    *(uint8_t*)0x7fff001fed3c = t966;
    *(uint8_t*)0x7fff001fed3b = t967;
    *(uint8_t*)0x7fff001fed3a = t968;
    *(uint8_t*)0x7fff001fed39 = t969;
    *(uint64_t*)0x7fff001fed38 = v22882;

    // 0x1816aa567: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t970;
    *(uint8_t*)0x7fff001fed46 = t971;
    *(uint8_t*)0x7fff001fed45 = t972;
    *(uint8_t*)0x7fff001fed44 = t973;
    *(uint8_t*)0x7fff001fed43 = t974;
    *(uint8_t*)0x7fff001fed42 = t975;
    *(uint8_t*)0x7fff001fed41 = t976;
    *(uint64_t*)0x7fff001fed40 = v22913;

    // 0x1816aa654: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x1816aa677: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v23202;

    // 0x1816aa67b: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x2;

    // 0x1816aa6a0: movzx r15d, r13b
    *(bytes<0>*)<sym> = t977;
    *(bytes<0>*)<sym> = t978;

    // 0x1816aa6a4: and r15d, 1
    *(bytes<0>*)<sym> = t979;

    // 0x1816aa716: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t980;
    *(uint8_t*)0x7fff001fedc6 = t981;
    *(uint8_t*)0x7fff001fedc5 = t982;
    *(uint8_t*)0x7fff001fedc4 = t983;
    *(uint8_t*)0x7fff001fedc3 = t984;
    *(uint8_t*)0x7fff001fedc2 = t985;
    *(uint8_t*)0x7fff001fedc1 = t986;
    *(uint64_t*)0x7fff001fedc0 = v23374;

    // 0x1816aa74a: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1816aa764: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1816aa76d: cmp eax, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816aa785: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;
```
