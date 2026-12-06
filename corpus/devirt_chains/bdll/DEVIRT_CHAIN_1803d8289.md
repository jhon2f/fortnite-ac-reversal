# Devirtualized pseudocode — chain bdll_1803d8289

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d8289` |
| seed | `0xfa0cfc9bd5b4a64f` |
| insns_emulated | `4000` |
| expected_insns | `2320` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180ccc3a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3567 |
| raw mem_writes | 4693 |
| stmts after lifting | 8260 |
| constant-only writes before fold | 5241 |
| constant-only writes after fold  | 5241 |
| byte-stores coalesced | 474 |
| stmts killed by DCE | 4485 |
| CSE duplicate RHS avoided | 41 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x1803c9606
   rcx = 0xf02e915f606de96e
   rdx = 0xf172ae35b1fd80d9
   r12 = 0x7fff001fee40
   r13 = 0xa45fb5cb76ff0525
   rsp = 0x7fff001fed70
   rip = 0x180ccc3a3
```

## CSE common sub-expressions

```
    t1 = (v6198 ^ v6194)
    t2 = (v6200 * v6194)
    t3 = (v6211 >> 0x3c)
    t4 = (v6220 >> 0x20)
    t5 = (v6222 >> (zext<64>(extract<7:0>(v6213)) & 0x3f))
    t6 = (v6229 ^ v6207)
    t7 = (v6245 ^ v6243)
    t8 = (v6247 * v6243)
    t9 = (v6258 >> 0x3c)
   t10 = (v6267 >> 0x20)
   t11 = (v6269 >> (zext<64>(extract<7:0>(v6260)) & 0x3f))
   t12 = (v6236 * v6194)
   t13 = (v6276 ^ v6254)
   t14 = (v6287 * v6243)
   t15 = (v6294 ^ v6283)
   t16 = (v6307 ^ v6305)
   t17 = (v6309 * v6305)
   t18 = (v6320 >> 0x3c)
   t19 = (v6329 >> 0x20)
   t20 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
   t21 = (v6345 ^ v6298)
   t22 = (v6338 ^ v6316)
   t23 = (v6354 * v6305)
   t24 = (v6361 ^ v6283)
   t25 = (v6372 ^ v6365)
   t26 = (v6374 | v6347)
   t27 = concat(0x0, ((v6403 == 1) ? 0x1 : 0x0))
   t28 = (v6409 ^ v6407)
   t29 = (v6411 * v6407)
   t30 = (v6422 >> 0x3c)
   t31 = (v6431 >> 0x20)
   t32 = (v6433 >> (zext<64>(extract<7:0>(v6424)) & 0x3f))
   t33 = (v6440 ^ v6418)
   t34 = (v6447 * v6407)
   t35 = (v6454 ^ v6283)
   t36 = concat(0x0, ((v6480 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v6484)
   t38 = zext<?>(v6833)
   t39 = (v6383 * v6834)
   t40 = (v6885 - v6881)
   t41 = (v6895 + v6887)
   t42 = (v6905 + v6881)
   t43 = (v7152 - v6909)
   t44 = (v7343 - v6909)
   t45 = (v7377 + v7369)
   t46 = (v7412 - v7404)
   t47 = (v7885 - v6909)
   t48 = (v7921 + v7913)
   t49 = (v8000 - v6909)
   t50 = (v8046 + v8038)
   t51 = (v6909 + v3289)
   t52 = (v8088 + v8080)
   t53 = (v8121 * v8123)
   t54 = (v8150 - v8143)
   t55 = (v8160 + v8152)
   t56 = (v8172 + v8236)
   t57 = (v8268 - v8266)
   t58 = (v8259 - v8266)
   t59 = (v8313 + v8305)
   t60 = (v8337 * v8303)
   t61 = -(v8421)
   t62 = (v8465 * v8421)
   t63 = concat(extract<63:8>(v8553), 0x1)
   t64 = (v8791 | v8767)
   t65 = (v8783 * v8793)
   t66 = (v8817 - v8800)
   t67 = (v8827 + v8819)
   t68 = (v7993 - v8800)
   t69 = (v8870 + v8862)
   t70 = (v8891 * v8804)
   t71 = (v8897 + v8893)
   t72 = (v8921 + v8913)
   t73 = (v8945 + v8937)
   t74 = (v8967 + v8959)
   t75 = (v8977 * v3419)
   t76 = (v8800 + v9267)
   t77 = (v9285 + v9277)
   t78 = (v9403 * v8793)
   t79 = (v9405 + v3328)
   t80 = (v9449 + v9441)
   t81 = (v9451 + v8102)
   t82 = (v10514 ^ v10512)
   t83 = (v10516 * v10512)
   t84 = (v10527 >> 0x3c)
   t85 = (v10536 >> 0x20)
   t86 = (v10538 >> (zext<64>(extract<7:0>(v10529)) & 0x3f))
   t87 = (v10545 ^ v10523)
   t88 = (v10561 ^ v10559)
   t89 = (v10563 * v10559)
   t90 = (v10574 >> 0x3c)
   t91 = (v10583 >> 0x20)
   t92 = (v10585 >> (zext<64>(extract<7:0>(v10576)) & 0x3f))
   t93 = (v10552 * v10512)
   t94 = (v10592 ^ v10570)
   t95 = (v10603 * v10559)
   t96 = (v10610 ^ v10599)
   t97 = (v10623 ^ v10621)
   t98 = (v10625 * v10621)
   t99 = (v10636 >> 0x3c)
  t100 = (v10645 >> 0x20)
  t101 = (v10647 >> (zext<64>(extract<7:0>(v10638)) & 0x3f))
  t102 = (v10661 ^ v10614)
  t103 = (v10654 ^ v10632)
  t104 = (v10670 * v10621)
  t105 = (v10677 ^ v10599)
  t106 = (v10688 ^ v10681)
  t107 = (v10718 + v10699)
  t108 = (v10690 | v10663)
  t109 = concat(extract<63:8>(v10908), ((v10913 == 1) ? 0x1 : 0x0))
  t110 = (v10919 ^ v10917)
  t111 = (v10932 * v10917)
  t112 = (v10943 >> 0x3c)
  t113 = (v10952 >> 0x20)
  t114 = (v10954 >> (zext<64>(extract<7:0>(v10945)) & 0x3f))
  t115 = (v10961 ^ v10939)
  t116 = (v10968 * v10917)
  t117 = concat(0x0, (0x1 & ((v10913 == 1) ? 0x1 : 0x0)))
  t118 = (v10975 ^ v10599)
  t119 = concat(0x0, ((v11008 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v11015)
  t121 = (v11020 ^ v11018)
  t122 = (v11022 * v11018)
  t123 = (v11033 >> 0x3c)
  t124 = (v11042 >> 0x20)
  t125 = (v11044 >> (zext<64>(extract<7:0>(v11035)) & 0x3f))
  t126 = zext<?>(v11058)
  t127 = (v11051 ^ v11029)
  t128 = (v11079 * v11018)
  t129 = (v11086 ^ v10599)
  t130 = (v11090 - v11097)
  t131 = (v11117 ^ v11115)
  t132 = (v11121 * v11115)
  t133 = (v11132 >> 0x3c)
  t134 = (v11141 >> 0x20)
  t135 = (v11143 >> (zext<64>(extract<7:0>(v11134)) & 0x3f))
  t136 = (v11157 + v11105)
  t137 = (v11150 ^ v11128)
  t138 = (v11167 * v11115)
  t139 = (v11180 ^ v11178)
  t140 = (v11184 * v11178)
  t141 = (v11195 >> 0x3c)
  t142 = (v11204 >> 0x20)
  t143 = (v11206 >> (zext<64>(extract<7:0>(v11197)) & 0x3f))
  t144 = (v11213 ^ v11191)
  t145 = (v11220 * v11178)
  t146 = (v11227 ^ v11174)
  t147 = (v11238 ^ v11231)
  t148 = (v11119 ^ v11247)
  t149 = (v11260 * v11247)
  t150 = (v11271 >> 0x3c)
  t151 = (v11280 >> 0x20)
  t152 = (v11282 >> (zext<64>(extract<7:0>(v11273)) & 0x3f))
  t153 = (v11289 ^ v11267)
  t154 = (v11296 * v11247)
  t155 = (v11303 ^ v11174)
  t156 = (v11316 ^ v11314)
  t157 = (v11318 * v11314)
  t158 = (v11329 >> 0x3c)
  t159 = (v11338 >> 0x20)
  t160 = (v11340 >> (zext<64>(extract<7:0>(v11331)) & 0x3f))
  t161 = (v11354 ^ v11307)
  t162 = (v11356 | v11240)
  t163 = (v11347 ^ v11325)
  t164 = (v11370 * v11314)
  t165 = (v11377 ^ v11174)
  t166 = (v11388 ^ v11381)
  t167 = (v11159 * v11066)
  t168 = (v11390 | v11363)
  t169 = concat(0x0, ((v11406 == 0) ? 0x1 : 0x0))
  t170 = (v11397 + v11097)
  t171 = (v11440 - v11412)
  t172 = (v11487 - v11485)
  t173 = (v11509 - v11501)
  t174 = zext<?>(v11834)
  t175 = (v12189 - v11412)
  t176 = (v12228 + v12220)
  t177 = (v11412 + v11769)
  t178 = (v12270 + v12262)
  t179 = (v12325 - v12318)
  t180 = (v12335 + v12327)
  t181 = (v12365 + v12420)
  t182 = (v12467 - v12465)
  t183 = (v12469 - v12458)
  t184 = (v12487 + v12485)
  t185 = (v12507 + v12515)
  t186 = (v12538 - v12540)
  t187 = -(v12556)
  t188 = (v12542 - v12578)
  t189 = (v12622 - v12556)
  t190 = (v12624 + v12596)
  t191 = (v12556 + v12574)
  t192 = (v12632 - v12574)
  t193 = (v12671 * v12586)
  t194 = (v12648 - v12678)
  t195 = (v12690 + v12682)
  t196 = (v12640 + v12678)
  t197 = (v12708 - v12678)
  t198 = (v12761 - v12765)
  t199 = (v12763 - v12620)
  t200 = (v12806 + v12814)
  t201 = (v12824 * v12816)
  t202 = (v12793 + v12831)
  t203 = (v12814 - v12835)
  t204 = (v12789 + v12843)
  t205 = (v12816 - v12863)
  t206 = (v13201 + v13185)
  t207 = (v12863 + v12620)
  t208 = (v13263 + v13255)
  t209 = (v13298 + v10510)
  t210 = (v13310 - v13308)
  t211 = (v13300 - v13308)
  t212 = (v13330 + v13338)
  t213 = (v13334 + v13338)
  t214 = (v13387 * v13389)
  t215 = (v14251 | v14253)
  t216 = (v14268 * v14255)
  t217 = (v14276 + v14242)
  t218 = -(v14290)
  t219 = (v14312 * v14304)
  t220 = (v14318 * v14304)
  t221 = (v14314 - v14280)
  t222 = (v14320 - v14280)
  t223 = -(v14280)
  t224 = (v14601 + v14599)
  t225 = (v14605 - v14603)
  t226 = (v14647 + v14639)
  t227 = (v14680 + v14601)
  t228 = (v14731 * v14249)
  t229 = (v14721 - v14739)
  t230 = (v14751 + v14743)
  t231 = (v14773 + v14765)
  t232 = (v14795 + v14787)
  t233 = (v14817 + v14809)
  t234 = (v14831 + v14739)
  t235 = (v14879 + v14871)
  t236 = (v14881 + v14102)
  t237 = (v15111 * v15109)
  t238 = (v15117 >> 0x20)
  t239 = (v15126 >> 0x3c)
  t240 = (v15119 >> (zext<64>(extract<7:0>(v15128)) & 0x3f))
  t241 = (v16486 + v15182)
  t242 = (v17712 ^ v17708)
  t243 = (v17714 * v17708)
  t244 = (v17725 >> 0x3c)
  t245 = (v17734 >> 0x20)
  t246 = (v17736 >> (zext<64>(extract<7:0>(v17727)) & 0x3f))
  t247 = (v17743 ^ v17721)
  t248 = (v17759 ^ v17757)
  t249 = (v17761 * v17757)
  t250 = (v17772 >> 0x3c)
  t251 = (v17781 >> 0x20)
  t252 = (v17783 >> (zext<64>(extract<7:0>(v17774)) & 0x3f))
  t253 = (v17750 * v17708)
  t254 = (v17790 ^ v17768)
  t255 = (v17801 * v17757)
  t256 = (v17808 ^ v17797)
  t257 = (v17821 ^ v17819)
  t258 = (v17823 * v17819)
  t259 = (v17834 >> 0x3c)
  t260 = (v17843 >> 0x20)
  t261 = (v17845 >> (zext<64>(extract<7:0>(v17836)) & 0x3f))
  t262 = (v17859 ^ v17812)
  t263 = (v17852 ^ v17830)
  t264 = (v17868 * v17819)
  t265 = (v17875 ^ v17797)
  t266 = (v17886 ^ v17879)
  t267 = (v17888 | v17861)
  t268 = concat(extract<63:8>(v17947), ((v17952 == 1) ? 0x1 : 0x0))
  t269 = concat(extract<63:8>(v17947), 0x0)
  t270 = (v17965 ^ v17963)
  t271 = (v17967 * v17963)
  t272 = (v17978 >> 0x3c)
  t273 = (v17987 >> 0x20)
  t274 = (v17989 >> (zext<64>(extract<7:0>(v17980)) & 0x3f))
  t275 = (v17996 ^ v17974)
  t276 = (v18003 * v17963)
  t277 = (v18010 ^ v17797)
  t278 = concat(0x0, ((v18029 == 1) ? 0x1 : 0x0))
  t279 = (v17710 ^ v18046)
  t280 = (v18048 * v18046)
  t281 = (v18059 >> 0x3c)
  t282 = (v18068 >> 0x20)
  t283 = (v18070 >> (zext<64>(extract<7:0>(v18061)) & 0x3f))
  t284 = (v18077 ^ v18055)
  t285 = (v18084 * v18046)
  t286 = (v18091 ^ v17797)
  t287 = (v18095 - v17225)
  t288 = (v18102 - v17498)
  t289 = (v18134 + v18126)
  t290 = (v18442 - v18446)
  t291 = (v18444 - v18506)
  t292 = (v18470 - v18520)
  t293 = (v18508 - v18540)
  t294 = (v18702 - v18520)
  t295 = (v18704 + v18695)
  t296 = (v18520 + v18536)
  t297 = (v18712 - v18536)
  t298 = (v18744 + v18736)
  t299 = (v18754 + v18770)
  t300 = (v18762 - v18770)
  t301 = (v18815 + v16490)
  t302 = (v18842 + v18875)
  t303 = (v18975 - v18968)
  t304 = (v18985 + v18977)
  t305 = (v18997 + v19005)
  t306 = (v20863 ^ v20861)
  t307 = (v20867 * v20861)
  t308 = (v20878 >> 0x3c)
  t309 = (v20887 >> 0x20)
  t310 = (v20889 >> (zext<64>(extract<7:0>(v20880)) & 0x3f))
  t311 = (v20896 ^ v20874)
  t312 = (v20915 * v20861)
  t313 = (v20928 ^ v20926)
  t314 = (v20930 * v20926)
  t315 = (v20941 >> 0x3c)
  t316 = (v20950 >> 0x20)
  t317 = (v20952 >> (zext<64>(extract<7:0>(v20943)) & 0x3f))
  t318 = (v20959 ^ v20937)
  t319 = (v20966 * v20926)
  t320 = (v20922 ^ v20973)
  t321 = (v20986 ^ v20984)
  t322 = (v20988 * v20984)
  t323 = (v20999 >> 0x3c)
  t324 = (v21008 >> 0x20)
  t325 = (v21010 >> (zext<64>(extract<7:0>(v21001)) & 0x3f))
  t326 = (v21017 ^ v20977)
  t327 = (v21019 ^ v20995)
  t328 = (v21033 * v20984)
  t329 = (v21040 ^ v20973)
  t330 = (v21051 ^ v21044)
  t331 = (v21053 | v21026)
  t332 = concat(extract<63:8>(v21026), ((v21065 == 1) ? 0x1 : 0x0))
  t333 = (v21082 ^ v21069)
  t334 = (v21084 * v21069)
  t335 = (v21095 >> 0x3c)
  t336 = (v21104 >> 0x20)
  t337 = (v21106 >> (zext<64>(extract<7:0>(v21097)) & 0x3f))
  t338 = concat(0x0, (0x1 & ((v21065 == 1) ? 0x1 : 0x0)))
  t339 = (v21113 ^ v21091)
  t340 = (v21129 * v21069)
  t341 = (v21136 ^ v20973)
  t342 = concat(0x0, ((v21155 == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v21162)
  t344 = zext<?>(v21165)
  t345 = (v21188 ^ v21186)
  t346 = (v21190 * v21186)
  t347 = (v21201 >> 0x3c)
  t348 = (v21221 >> 0x20)
  t349 = (v21223 >> (zext<64>(extract<7:0>(v21203)) & 0x3f))
  t350 = (v21230 ^ v21197)
  t351 = (v21237 * v21186)
  t352 = (v21244 ^ v20973)
  t353 = (v21274 - v21266)
  t354 = (v21284 + v21276)
  t355 = (v21286 * v21173)
  t356 = (v21294 + v21266)
  t357 = (v21590 - v21371)
  t358 = concat(extract<63:8>(v21026), 0x0)
  t359 = (v21776 - v21371)
  t360 = (v21778 - v21600)
  t361 = (v21794 + v21786)
  t362 = (v22106 + v21371)
  t363 = (v22116 - v22108)
  t364 = (v22201 - v21371)
  t365 = (v22208 - v21600)
  t366 = (v22224 - v22126)
  t367 = (v22240 + v22232)
  t368 = (v22108 + v22252)
  t369 = (v22265 + v22126)
  t370 = (v22281 + v22273)
  t371 = (v22316 | v22318)
  t372 = (v22380 | v22338)
  t373 = (v22405 * v22387)
  t374 = (v22411 + v22407)
  t375 = concat(extract<63:8>(v21371), 0x0)
  t376 = (v22606 + v21248)
  t377 = (v22608 * v22318)
  t378 = (v22616 + v22459)
  t379 = (v22628 - v22620)
  t380 = (v21769 - v22620)
  t381 = (v22642 - v22638)
  t382 = (v22658 + v22650)
  t383 = (v22830 * v22838)
  t384 = (v22854 * v22838)
  t385 = (v22840 + v22818)
  t386 = (v22874 - v22866)
  t387 = -(v22862)
  t388 = (v22896 + v22888)
  t389 = (v22916 * v22912)
  t390 = (v22922 * v22912)
  t391 = (v22918 + v22910)
  t392 = (v22938 - v22928)
  t393 = (v22940 + v22802)
  t394 = (v22956 + v22948)
  t395 = (v22958 + v22924)
  t396 = (v22930 + v22974)
  t397 = (v22924 - v22974)
  t398 = (v23052 * v22387)
  t399 = (v23058 + v23054)
  t400 = (v23060 * v19689)
  t401 = (v23083 + v22866)
  t402 = (v23085 + v22884)
  t403 = (v22620 + v22252)
  t404 = (v23112 + v22638)
  t405 = (v23128 + v23120)
  t406 = (v22888 - v22906)
  t407 = (v23171 + v23163)
  t408 = (v23163 - v23181)
  t409 = (v23193 + v23185)
  t410 = (v23207 + v22862)
  t411 = (v23215 + v22906)
  t412 = (v23223 + v23181)
  t413 = (v23247 + v23239)
  t414 = (v23249 + v22297)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2050)
  t423 = extract<55:48>(v2050)
  t424 = extract<47:40>(v2050)
  t425 = extract<39:32>(v2050)
  t426 = extract<31:24>(v2050)
  t427 = extract<23:16>(v2050)
  t428 = extract<15:8>(v2050)
  t429 = extract<63:56>(v2056)
  t430 = extract<55:48>(v2056)
  t431 = extract<47:40>(v2056)
  t432 = extract<39:32>(v2056)
  t433 = extract<31:24>(v2056)
  t434 = extract<23:16>(v2056)
  t435 = extract<15:8>(v2056)
  t436 = extract<63:56>(v2048)
  t437 = extract<55:48>(v2048)
  t438 = extract<47:40>(v2048)
  t439 = extract<39:32>(v2048)
  t440 = extract<31:24>(v2048)
  t441 = extract<23:16>(v2048)
  t442 = extract<15:8>(v2048)
  t443 = extract<63:56>(v2049)
  t444 = extract<55:48>(v2049)
  t445 = extract<47:40>(v2049)
  t446 = extract<39:32>(v2049)
  t447 = extract<31:24>(v2049)
  t448 = extract<23:16>(v2049)
  t449 = extract<15:8>(v2049)
  t450 = extract<63:56>(v2055)
  t451 = extract<55:48>(v2055)
  t452 = extract<47:40>(v2055)
  t453 = extract<39:32>(v2055)
  t454 = extract<31:24>(v2055)
  t455 = extract<23:16>(v2055)
  t456 = extract<15:8>(v2055)
  t457 = extract<63:56>(v2054)
  t458 = extract<55:48>(v2054)
  t459 = extract<47:40>(v2054)
  t460 = extract<39:32>(v2054)
  t461 = extract<31:24>(v2054)
  t462 = extract<23:16>(v2054)
  t463 = extract<15:8>(v2054)
  t464 = extract<63:56>(v2051)
  t465 = extract<55:48>(v2051)
  t466 = extract<47:40>(v2051)
  t467 = extract<39:32>(v2051)
  t468 = extract<31:24>(v2051)
  t469 = extract<23:16>(v2051)
  t470 = extract<15:8>(v2051)
  t471 = extract<63:56>(v2247)
  t472 = extract<55:48>(v2247)
  t473 = extract<47:40>(v2247)
  t474 = extract<39:32>(v2247)
  t475 = extract<31:24>(v2247)
  t476 = extract<23:16>(v2247)
  t477 = extract<15:8>(v2247)
  t478 = extract<63:56>(v2058)
  t479 = extract<55:48>(v2058)
  t480 = extract<47:40>(v2058)
  t481 = extract<39:32>(v2058)
  t482 = extract<31:24>(v2058)
  t483 = extract<23:16>(v2058)
  t484 = extract<15:8>(v2058)
  t485 = extract<63:56>(v2053)
  t486 = extract<55:48>(v2053)
  t487 = extract<47:40>(v2053)
  t488 = extract<39:32>(v2053)
  t489 = extract<31:24>(v2053)
  t490 = extract<23:16>(v2053)
  t491 = extract<15:8>(v2053)
  t492 = extract<63:56>(v2057)
  t493 = extract<55:48>(v2057)
  t494 = extract<47:40>(v2057)
  t495 = extract<39:32>(v2057)
  t496 = extract<31:24>(v2057)
  t497 = extract<23:16>(v2057)
  t498 = extract<15:8>(v2057)
  t499 = extract<63:56>(v3302)
  t500 = extract<55:48>(v3302)
  t501 = extract<47:40>(v3302)
  t502 = extract<39:32>(v3302)
  t503 = extract<31:24>(v3302)
  t504 = extract<23:16>(v3302)
  t505 = extract<15:8>(v3302)
  t506 = extract<63:56>(v3315)
  t507 = extract<55:48>(v3315)
  t508 = extract<47:40>(v3315)
  t509 = extract<39:32>(v3315)
  t510 = extract<31:24>(v3315)
  t511 = extract<23:16>(v3315)
  t512 = extract<15:8>(v3315)
  t513 = extract<63:56>(v3341)
  t514 = extract<55:48>(v3341)
  t515 = extract<47:40>(v3341)
  t516 = extract<39:32>(v3341)
  t517 = extract<31:24>(v3341)
  t518 = extract<23:16>(v3341)
  t519 = extract<15:8>(v3341)
  t520 = extract<63:56>(v3354)
  t521 = extract<55:48>(v3354)
  t522 = extract<47:40>(v3354)
  t523 = extract<39:32>(v3354)
  t524 = extract<31:24>(v3354)
  t525 = extract<23:16>(v3354)
  t526 = extract<15:8>(v3354)
  t527 = extract<63:56>(v3367)
  t528 = extract<55:48>(v3367)
  t529 = extract<47:40>(v3367)
  t530 = extract<39:32>(v3367)
  t531 = extract<31:24>(v3367)
  t532 = extract<23:16>(v3367)
  t533 = extract<15:8>(v3367)
  t534 = extract<63:56>(v3380)
  t535 = extract<55:48>(v3380)
  t536 = extract<47:40>(v3380)
  t537 = extract<39:32>(v3380)
  t538 = extract<31:24>(v3380)
  t539 = extract<23:16>(v3380)
  t540 = extract<15:8>(v3380)
  t541 = extract<63:56>(v3393)
  t542 = extract<55:48>(v3393)
  t543 = extract<47:40>(v3393)
  t544 = extract<39:32>(v3393)
  t545 = extract<31:24>(v3393)
  t546 = extract<23:16>(v3393)
  t547 = extract<15:8>(v3393)
  t548 = extract<63:56>(v3419)
  t549 = extract<55:48>(v3419)
  t550 = extract<47:40>(v3419)
  t551 = extract<39:32>(v3419)
  t552 = extract<31:24>(v3419)
  t553 = extract<23:16>(v3419)
  t554 = extract<15:8>(v3419)
  t555 = extract<63:56>(v3432)
  t556 = extract<55:48>(v3432)
  t557 = extract<47:40>(v3432)
  t558 = extract<39:32>(v3432)
  t559 = extract<31:24>(v3432)
  t560 = extract<23:16>(v3432)
  t561 = extract<15:8>(v3432)
  t562 = (v6458 - v6465)
  t563 = (extract<31:0>(v6482) & extract<31:0>(v6405))
  t564 = (0x1 | v6484)
  t565 = extract<63:56>(v6834)
  t566 = extract<55:48>(v6834)
  t567 = extract<47:40>(v6834)
  t568 = extract<39:32>(v6834)
  t569 = extract<31:24>(v6833)
  t570 = extract<23:16>(v6833)
  t571 = extract<15:8>(v6833)
  t572 = extract<63:56>(v8102)
  t573 = extract<55:48>(v8102)
  t574 = extract<47:40>(v8102)
  t575 = extract<39:32>(v8102)
  t576 = extract<31:24>(v8102)
  t577 = extract<23:16>(v8102)
  t578 = extract<15:8>(v8102)
  t579 = extract<63:56>(v8634)
  t580 = extract<55:48>(v8634)
  t581 = extract<47:40>(v8634)
  t582 = extract<39:32>(v8634)
  t583 = extract<31:24>(v8634)
  t584 = extract<23:16>(v8634)
  t585 = extract<15:8>(v8634)
  t586 = extract<63:56>(v8133)
  t587 = extract<55:48>(v8133)
  t588 = extract<47:40>(v8133)
  t589 = extract<39:32>(v8133)
  t590 = extract<31:24>(v8133)
  t591 = extract<23:16>(v8133)
  t592 = extract<15:8>(v8133)
  t593 = extract<63:56>(v8240)
  t594 = extract<55:48>(v8240)
  t595 = extract<47:40>(v8240)
  t596 = extract<39:32>(v8240)
  t597 = extract<31:24>(v8240)
  t598 = extract<23:16>(v8240)
  t599 = extract<15:8>(v8240)
  t600 = extract<63:56>(v8409)
  t601 = extract<55:48>(v8409)
  t602 = extract<47:40>(v8409)
  t603 = extract<39:32>(v8409)
  t604 = extract<31:24>(v8409)
  t605 = extract<23:16>(v8409)
  t606 = extract<15:8>(v8409)
  t607 = extract<63:56>(v8519)
  t608 = extract<55:48>(v8519)
  t609 = extract<47:40>(v8519)
  t610 = extract<39:32>(v8519)
  t611 = extract<31:24>(v8519)
  t612 = extract<23:16>(v8519)
  t613 = extract<15:8>(v8519)
  t614 = extract<63:56>(v8568)
  t615 = extract<55:48>(v8568)
  t616 = extract<47:40>(v8568)
  t617 = extract<39:32>(v8568)
  t618 = extract<31:24>(v8568)
  t619 = extract<23:16>(v8568)
  t620 = extract<15:8>(v8568)
  t621 = extract<63:56>(v8576)
  t622 = extract<55:48>(v8576)
  t623 = extract<47:40>(v8576)
  t624 = extract<39:32>(v8576)
  t625 = extract<31:24>(v8576)
  t626 = extract<23:16>(v8576)
  t627 = extract<15:8>(v8576)
  t628 = extract<63:56>(v8793)
  t629 = extract<55:48>(v8793)
  t630 = extract<47:40>(v8793)
  t631 = extract<39:32>(v8793)
  t632 = extract<31:24>(v8793)
  t633 = extract<23:16>(v8793)
  t634 = extract<15:8>(v8793)
  t635 = extract<63:56>(v8872)
  t636 = extract<55:48>(v8872)
  t637 = extract<47:40>(v8872)
  t638 = extract<39:32>(v8872)
  t639 = extract<31:24>(v8872)
  t640 = extract<23:16>(v8872)
  t641 = extract<15:8>(v8872)
  t642 = extract<63:56>(v9120)
  t643 = extract<55:48>(v9120)
  t644 = extract<47:40>(v9120)
  t645 = extract<39:32>(v9120)
  t646 = extract<31:24>(v9120)
  t647 = extract<23:16>(v9120)
  t648 = extract<15:8>(v9120)
  t649 = extract<63:56>(v9190)
  t650 = extract<55:48>(v9190)
  t651 = extract<47:40>(v9190)
  t652 = extract<39:32>(v9190)
  t653 = extract<31:24>(v9190)
  t654 = extract<23:16>(v9190)
  t655 = extract<15:8>(v9190)
  t656 = extract<63:56>(v9295)
  t657 = extract<55:48>(v9295)
  t658 = extract<47:40>(v9295)
  t659 = extract<39:32>(v9295)
  t660 = extract<31:24>(v9295)
  t661 = extract<23:16>(v9295)
  t662 = extract<15:8>(v9295)
  t663 = extract<63:56>(v9477)
  t664 = extract<55:48>(v9477)
  t665 = extract<47:40>(v9477)
  t666 = extract<39:32>(v9477)
  t667 = extract<31:24>(v9477)
  t668 = extract<23:16>(v9477)
  t669 = extract<15:8>(v9477)
  t670 = extract<63:56>(v10720)
  t671 = extract<55:48>(v10720)
  t672 = extract<47:40>(v10720)
  t673 = extract<39:32>(v10720)
  t674 = extract<31:24>(v10720)
  t675 = extract<23:16>(v10720)
  t676 = extract<15:8>(v10720)
  t677 = extract<63:56>(v10510)
  t678 = extract<55:48>(v10510)
  t679 = extract<47:40>(v10510)
  t680 = extract<39:32>(v10510)
  t681 = extract<31:24>(v10510)
  t682 = extract<23:16>(v10510)
  t683 = extract<15:8>(v10510)
  t684 = (v10986 - v10993)
  t685 = (0x1 & ((v10913 == 1) ? 0x1 : 0x0))
  t686 = zext<?>(v11014)
  t687 = (extract<31:0>(v11012) & v11015)
  t688 = extract<63:56>(v11059)
  t689 = extract<55:48>(v11059)
  t690 = extract<47:40>(v11059)
  t691 = extract<39:32>(v11059)
  t692 = extract<31:24>(v11058)
  t693 = extract<23:16>(v11058)
  t694 = extract<15:8>(v11058)
  t695 = extract<63:56>(v11119)
  t696 = extract<55:48>(v11119)
  t697 = extract<47:40>(v11119)
  t698 = extract<39:32>(v11119)
  t699 = extract<31:24>(v11119)
  t700 = extract<23:16>(v11119)
  t701 = extract<15:8>(v11119)
  t702 = extract<63:56>(v11769)
  t703 = extract<55:48>(v11769)
  t704 = extract<47:40>(v11769)
  t705 = extract<39:32>(v11769)
  t706 = extract<31:24>(v11769)
  t707 = extract<23:16>(v11769)
  t708 = extract<15:8>(v11769)
  t709 = extract<63:56>(v11782)
  t710 = extract<55:48>(v11782)
  t711 = extract<47:40>(v11782)
  t712 = extract<39:32>(v11782)
  t713 = extract<31:24>(v11782)
  t714 = extract<23:16>(v11782)
  t715 = extract<15:8>(v11782)
  t716 = extract<63:56>(v11795)
  t717 = extract<55:48>(v11795)
  t718 = extract<47:40>(v11795)
  t719 = extract<39:32>(v11795)
  t720 = extract<31:24>(v11795)
  t721 = extract<23:16>(v11795)
  t722 = extract<15:8>(v11795)
  t723 = extract<63:56>(v11808)
  t724 = extract<55:48>(v11808)
  t725 = extract<47:40>(v11808)
  t726 = extract<39:32>(v11808)
  t727 = extract<31:24>(v11808)
  t728 = extract<23:16>(v11808)
  t729 = extract<15:8>(v11808)
  t730 = extract<63:56>(v11821)
  t731 = extract<55:48>(v11821)
  t732 = extract<47:40>(v11821)
  t733 = extract<39:32>(v11821)
  t734 = extract<31:24>(v11821)
  t735 = extract<23:16>(v11821)
  t736 = extract<15:8>(v11821)
  t737 = extract<31:0>(v2055)
  t738 = extract<63:56>(v11835)
  t739 = extract<55:48>(v11835)
  t740 = extract<47:40>(v11835)
  t741 = extract<39:32>(v11835)
  t742 = extract<63:56>(v11861)
  t743 = extract<55:48>(v11861)
  t744 = extract<47:40>(v11861)
  t745 = extract<39:32>(v11861)
  t746 = extract<31:24>(v11861)
  t747 = extract<23:16>(v11861)
  t748 = extract<15:8>(v11861)
  t749 = extract<63:56>(v12295)
  t750 = extract<55:48>(v12295)
  t751 = extract<47:40>(v12295)
  t752 = extract<39:32>(v12295)
  t753 = extract<31:24>(v12295)
  t754 = extract<23:16>(v12295)
  t755 = extract<15:8>(v12295)
  t756 = extract<63:56>(v12437)
  t757 = extract<55:48>(v12437)
  t758 = extract<47:40>(v12437)
  t759 = extract<39:32>(v12437)
  t760 = extract<31:24>(v12437)
  t761 = extract<23:16>(v12437)
  t762 = extract<15:8>(v12437)
  t763 = extract<63:56>(v12519)
  t764 = extract<55:48>(v12519)
  t765 = extract<47:40>(v12519)
  t766 = extract<39:32>(v12519)
  t767 = extract<31:24>(v12519)
  t768 = extract<23:16>(v12519)
  t769 = extract<15:8>(v12519)
  t770 = extract<63:56>(v12742)
  t771 = extract<55:48>(v12742)
  t772 = extract<47:40>(v12742)
  t773 = extract<39:32>(v12742)
  t774 = extract<31:24>(v12742)
  t775 = extract<23:16>(v12742)
  t776 = extract<15:8>(v12742)
  t777 = extract<63:56>(v13279)
  t778 = extract<55:48>(v13279)
  t779 = extract<47:40>(v13279)
  t780 = extract<39:32>(v13279)
  t781 = extract<31:24>(v13279)
  t782 = extract<23:16>(v13279)
  t783 = extract<15:8>(v13279)
  t784 = extract<63:56>(v13340)
  t785 = extract<55:48>(v13340)
  t786 = extract<47:40>(v13340)
  t787 = extract<39:32>(v13340)
  t788 = extract<31:24>(v13340)
  t789 = extract<23:16>(v13340)
  t790 = extract<15:8>(v13340)
  t791 = extract<63:56>(v13359)
  t792 = extract<55:48>(v13359)
  t793 = extract<47:40>(v13359)
  t794 = extract<39:32>(v13359)
  t795 = extract<31:24>(v13359)
  t796 = extract<23:16>(v13359)
  t797 = extract<15:8>(v13359)
  t798 = extract<63:56>(v14102)
  t799 = extract<55:48>(v14102)
  t800 = extract<47:40>(v14102)
  t801 = extract<39:32>(v14102)
  t802 = extract<31:24>(v14102)
  t803 = extract<23:16>(v14102)
  t804 = extract<15:8>(v14102)
  t805 = extract<63:56>(v14115)
  t806 = extract<55:48>(v14115)
  t807 = extract<47:40>(v14115)
  t808 = extract<39:32>(v14115)
  t809 = extract<31:24>(v14115)
  t810 = extract<23:16>(v14115)
  t811 = extract<15:8>(v14115)
  t812 = extract<63:56>(v14128)
  t813 = extract<55:48>(v14128)
  t814 = extract<47:40>(v14128)
  t815 = extract<39:32>(v14128)
  t816 = extract<31:24>(v14128)
  t817 = extract<23:16>(v14128)
  t818 = extract<15:8>(v14128)
  t819 = extract<63:56>(v14141)
  t820 = extract<55:48>(v14141)
  t821 = extract<47:40>(v14141)
  t822 = extract<39:32>(v14141)
  t823 = extract<31:24>(v14141)
  t824 = extract<23:16>(v14141)
  t825 = extract<15:8>(v14141)
  t826 = extract<63:56>(v14154)
  t827 = extract<55:48>(v14154)
  t828 = extract<47:40>(v14154)
  t829 = extract<39:32>(v14154)
  t830 = extract<31:24>(v14154)
  t831 = extract<23:16>(v14154)
  t832 = extract<15:8>(v14154)
  t833 = extract<63:56>(v14167)
  t834 = extract<55:48>(v14167)
  t835 = extract<47:40>(v14167)
  t836 = extract<39:32>(v14167)
  t837 = extract<31:24>(v14167)
  t838 = extract<23:16>(v14167)
  t839 = extract<15:8>(v14167)
  t840 = extract<63:56>(v14180)
  t841 = extract<55:48>(v14180)
  t842 = extract<47:40>(v14180)
  t843 = extract<39:32>(v14180)
  t844 = extract<31:24>(v14180)
  t845 = extract<23:16>(v14180)
  t846 = extract<15:8>(v14180)
  t847 = extract<63:56>(v13399)
  t848 = extract<55:48>(v13399)
  t849 = extract<47:40>(v13399)
  t850 = extract<39:32>(v13399)
  t851 = extract<31:24>(v13399)
  t852 = extract<23:16>(v13399)
  t853 = extract<15:8>(v13399)
  t854 = extract<63:56>(v14458)
  t855 = extract<55:48>(v14458)
  t856 = extract<47:40>(v14458)
  t857 = extract<39:32>(v14458)
  t858 = extract<31:24>(v14458)
  t859 = extract<23:16>(v14458)
  t860 = extract<15:8>(v14458)
  t861 = extract<63:56>(v14661)
  t862 = extract<55:48>(v14661)
  t863 = extract<47:40>(v14661)
  t864 = extract<39:32>(v14661)
  t865 = extract<31:24>(v14661)
  t866 = extract<23:16>(v14661)
  t867 = extract<15:8>(v14661)
  t868 = extract<63:56>(v14682)
  t869 = extract<55:48>(v14682)
  t870 = extract<47:40>(v14682)
  t871 = extract<39:32>(v14682)
  t872 = extract<31:24>(v14682)
  t873 = extract<23:16>(v14682)
  t874 = extract<15:8>(v14682)
  t875 = extract<63:56>(v14947)
  t876 = extract<55:48>(v14947)
  t877 = extract<47:40>(v14947)
  t878 = extract<39:32>(v14947)
  t879 = extract<31:24>(v14947)
  t880 = extract<23:16>(v14947)
  t881 = extract<15:8>(v14947)
  t882 = extract<63:56>(v14951)
  t883 = extract<55:48>(v14951)
  t884 = extract<47:40>(v14951)
  t885 = extract<39:32>(v14951)
  t886 = extract<31:24>(v14951)
  t887 = extract<23:16>(v14951)
  t888 = extract<15:8>(v14951)
  t889 = extract<63:56>(v14971)
  t890 = extract<55:48>(v14971)
  t891 = extract<47:40>(v14971)
  t892 = extract<39:32>(v14971)
  t893 = extract<31:24>(v14971)
  t894 = extract<23:16>(v14971)
  t895 = extract<15:8>(v14971)
  t896 = extract<63:56>(v14967)
  t897 = extract<55:48>(v14967)
  t898 = extract<47:40>(v14967)
  t899 = extract<39:32>(v14967)
  t900 = extract<31:24>(v14967)
  t901 = extract<23:16>(v14967)
  t902 = extract<15:8>(v14967)
  t903 = extract<63:56>(v14925)
  t904 = extract<55:48>(v14925)
  t905 = extract<47:40>(v14925)
  t906 = extract<39:32>(v14925)
  t907 = extract<31:24>(v14925)
  t908 = extract<23:16>(v14925)
  t909 = extract<15:8>(v14925)
  t910 = extract<63:56>(v14981)
  t911 = extract<55:48>(v14981)
  t912 = extract<47:40>(v14981)
  t913 = extract<39:32>(v14981)
  t914 = extract<31:24>(v14981)
  t915 = extract<23:16>(v14981)
  t916 = extract<15:8>(v14981)
  t917 = extract<63:56>(v14959)
  t918 = extract<55:48>(v14959)
  t919 = extract<47:40>(v14959)
  t920 = extract<39:32>(v14959)
  t921 = extract<31:24>(v14959)
  t922 = extract<23:16>(v14959)
  t923 = extract<15:8>(v14959)
  t924 = extract<63:56>(v15167)
  t925 = extract<55:48>(v15167)
  t926 = extract<47:40>(v15167)
  t927 = extract<39:32>(v15167)
  t928 = extract<31:24>(v15167)
  t929 = extract<23:16>(v15167)
  t930 = extract<15:8>(v15167)
  t931 = extract<63:56>(v15135)
  t932 = extract<55:48>(v15135)
  t933 = extract<47:40>(v15135)
  t934 = extract<39:32>(v15135)
  t935 = extract<31:24>(v15135)
  t936 = extract<23:16>(v15135)
  t937 = extract<15:8>(v15135)
  t938 = extract<63:56>(v15161)
  t939 = extract<55:48>(v15161)
  t940 = extract<47:40>(v15161)
  t941 = extract<39:32>(v15161)
  t942 = extract<31:24>(v15161)
  t943 = extract<23:16>(v15161)
  t944 = extract<15:8>(v15161)
  t945 = extract<63:56>(v15128)
  t946 = extract<55:48>(v15128)
  t947 = extract<47:40>(v15128)
  t948 = extract<39:32>(v15128)
  t949 = extract<31:24>(v15128)
  t950 = extract<23:16>(v15128)
  t951 = extract<15:8>(v15128)
  t952 = extract<63:56>(v14941)
  t953 = extract<55:48>(v14941)
  t954 = extract<47:40>(v14941)
  t955 = extract<39:32>(v14941)
  t956 = extract<31:24>(v14941)
  t957 = extract<23:16>(v14941)
  t958 = extract<15:8>(v14941)
  t959 = extract<63:56>(v15182)
  t960 = extract<55:48>(v15182)
  t961 = extract<47:40>(v15182)
  t962 = extract<39:32>(v15182)
  t963 = extract<31:24>(v15182)
  t964 = extract<23:16>(v15182)
  t965 = extract<15:8>(v15182)
  t966 = extract<63:56>(v15179)
  t967 = extract<55:48>(v15179)
  t968 = extract<47:40>(v15179)
  t969 = extract<39:32>(v15179)
  t970 = extract<31:24>(v15179)
  t971 = extract<23:16>(v15179)
  t972 = extract<15:8>(v15179)
  t973 = extract<63:56>(v14953)
  t974 = extract<55:48>(v14953)
  t975 = extract<47:40>(v14953)
  t976 = extract<39:32>(v14953)
  t977 = extract<31:24>(v14953)
  t978 = extract<23:16>(v14953)
  t979 = extract<15:8>(v14953)
  t980 = extract<63:56>(v15374)
  t981 = extract<55:48>(v15374)
  t982 = extract<47:40>(v15374)
  t983 = extract<39:32>(v15374)
  t984 = extract<31:24>(v15374)
  t985 = extract<23:16>(v15374)
  t986 = extract<15:8>(v15374)
  t987 = extract<63:56>(v15170)
  t988 = extract<55:48>(v15170)
  t989 = extract<47:40>(v15170)
  t990 = extract<39:32>(v15170)
  t991 = extract<31:24>(v15170)
  t992 = extract<23:16>(v15170)
  t993 = extract<15:8>(v15170)
  t994 = extract<63:56>(v15176)
  t995 = extract<55:48>(v15176)
  t996 = extract<47:40>(v15176)
  t997 = extract<39:32>(v15176)
  t998 = extract<31:24>(v15176)
  t999 = extract<23:16>(v15176)
  t1000 = extract<15:8>(v15176)
  t1001 = extract<63:56>(v15164)
  t1002 = extract<55:48>(v15164)
  t1003 = extract<47:40>(v15164)
  t1004 = extract<39:32>(v15164)
  t1005 = extract<31:24>(v15164)
  t1006 = extract<23:16>(v15164)
  t1007 = extract<15:8>(v15164)
  t1008 = extract<63:56>(v16490)
  t1009 = extract<55:48>(v16490)
  t1010 = extract<47:40>(v16490)
  t1011 = extract<39:32>(v16490)
  t1012 = extract<31:24>(v16490)
  t1013 = extract<23:16>(v16490)
  t1014 = extract<15:8>(v16490)
  t1015 = extract<63:56>(v16979)
  t1016 = extract<55:48>(v16979)
  t1017 = extract<47:40>(v16979)
  t1018 = extract<39:32>(v16979)
  t1019 = extract<31:24>(v16979)
  t1020 = extract<23:16>(v16979)
  t1021 = extract<15:8>(v16979)
  t1022 = extract<63:56>(v16992)
  t1023 = extract<55:48>(v16992)
  t1024 = extract<47:40>(v16992)
  t1025 = extract<39:32>(v16992)
  t1026 = extract<31:24>(v16992)
  t1027 = extract<23:16>(v16992)
  t1028 = extract<15:8>(v16992)
  t1029 = extract<63:56>(v17005)
  t1030 = extract<55:48>(v17005)
  t1031 = extract<47:40>(v17005)
  t1032 = extract<39:32>(v17005)
  t1033 = extract<31:24>(v17005)
  t1034 = extract<23:16>(v17005)
  t1035 = extract<15:8>(v17005)
  t1036 = extract<63:56>(v17031)
  t1037 = extract<55:48>(v17031)
  t1038 = extract<47:40>(v17031)
  t1039 = extract<39:32>(v17031)
  t1040 = extract<31:24>(v17031)
  t1041 = extract<23:16>(v17031)
  t1042 = extract<15:8>(v17031)
  t1043 = extract<63:56>(v17044)
  t1044 = extract<55:48>(v17044)
  t1045 = extract<47:40>(v17044)
  t1046 = extract<39:32>(v17044)
  t1047 = extract<31:24>(v17044)
  t1048 = extract<23:16>(v17044)
  t1049 = extract<15:8>(v17044)
  t1050 = (v18014 - v18021)
  t1051 = extract<63:56>(v18796)
  t1052 = extract<55:48>(v18796)
  t1053 = extract<47:40>(v18796)
  t1054 = extract<39:32>(v18796)
  t1055 = extract<31:24>(v18796)
  t1056 = extract<23:16>(v18796)
  t1057 = extract<15:8>(v18796)
  t1058 = extract<63:56>(v18881)
  t1059 = extract<55:48>(v18881)
  t1060 = extract<47:40>(v18881)
  t1061 = extract<39:32>(v18881)
  t1062 = extract<31:24>(v18881)
  t1063 = extract<23:16>(v18881)
  t1064 = extract<15:8>(v18881)
  t1065 = extract<63:56>(v19009)
  t1066 = extract<55:48>(v19009)
  t1067 = extract<47:40>(v19009)
  t1068 = extract<39:32>(v19009)
  t1069 = extract<31:24>(v19009)
  t1070 = extract<23:16>(v19009)
  t1071 = extract<15:8>(v19009)
  t1072 = extract<63:56>(v19481)
  t1073 = extract<55:48>(v19481)
  t1074 = extract<47:40>(v19481)
  t1075 = extract<39:32>(v19481)
  t1076 = extract<31:24>(v19481)
  t1077 = extract<23:16>(v19481)
  t1078 = extract<15:8>(v19481)
  t1079 = extract<63:56>(v19485)
  t1080 = extract<55:48>(v19485)
  t1081 = extract<47:40>(v19485)
  t1082 = extract<39:32>(v19485)
  t1083 = extract<31:24>(v19485)
  t1084 = extract<23:16>(v19485)
  t1085 = extract<15:8>(v19485)
  t1086 = extract<63:56>(v19505)
  t1087 = extract<55:48>(v19505)
  t1088 = extract<47:40>(v19505)
  t1089 = extract<39:32>(v19505)
  t1090 = extract<31:24>(v19505)
  t1091 = extract<23:16>(v19505)
  t1092 = extract<15:8>(v19505)
  t1093 = extract<63:56>(v19501)
  t1094 = extract<55:48>(v19501)
  t1095 = extract<47:40>(v19501)
  t1096 = extract<39:32>(v19501)
  t1097 = extract<31:24>(v19501)
  t1098 = extract<23:16>(v19501)
  t1099 = extract<15:8>(v19501)
  t1100 = extract<63:56>(v19493)
  t1101 = extract<55:48>(v19493)
  t1102 = extract<47:40>(v19493)
  t1103 = extract<39:32>(v19493)
  t1104 = extract<31:24>(v19493)
  t1105 = extract<23:16>(v19493)
  t1106 = extract<15:8>(v19493)
  t1107 = extract<63:56>(v19683)
  t1108 = extract<55:48>(v19683)
  t1109 = extract<47:40>(v19683)
  t1110 = extract<39:32>(v19683)
  t1111 = extract<31:24>(v19683)
  t1112 = extract<23:16>(v19683)
  t1113 = extract<15:8>(v19683)
  t1114 = extract<63:56>(v19475)
  t1115 = extract<55:48>(v19475)
  t1116 = extract<47:40>(v19475)
  t1117 = extract<39:32>(v19475)
  t1118 = extract<31:24>(v19475)
  t1119 = extract<23:16>(v19475)
  t1120 = extract<15:8>(v19475)
  t1121 = extract<63:56>(v19701)
  t1122 = extract<55:48>(v19701)
  t1123 = extract<47:40>(v19701)
  t1124 = extract<39:32>(v19701)
  t1125 = extract<31:24>(v19701)
  t1126 = extract<23:16>(v19701)
  t1127 = extract<15:8>(v19701)
  t1128 = extract<63:56>(v19698)
  t1129 = extract<55:48>(v19698)
  t1130 = extract<47:40>(v19698)
  t1131 = extract<39:32>(v19698)
  t1132 = extract<31:24>(v19698)
  t1133 = extract<23:16>(v19698)
  t1134 = extract<15:8>(v19698)
  t1135 = extract<63:56>(v19487)
  t1136 = extract<55:48>(v19487)
  t1137 = extract<47:40>(v19487)
  t1138 = extract<39:32>(v19487)
  t1139 = extract<31:24>(v19487)
  t1140 = extract<23:16>(v19487)
  t1141 = extract<15:8>(v19487)
  t1142 = extract<63:56>(v19893)
  t1143 = extract<55:48>(v19893)
  t1144 = extract<47:40>(v19893)
  t1145 = extract<39:32>(v19893)
  t1146 = extract<31:24>(v19893)
  t1147 = extract<23:16>(v19893)
  t1148 = extract<15:8>(v19893)
  t1149 = extract<63:56>(v19689)
  t1150 = extract<55:48>(v19689)
  t1151 = extract<47:40>(v19689)
  t1152 = extract<39:32>(v19689)
  t1153 = extract<31:24>(v19689)
  t1154 = extract<23:16>(v19689)
  t1155 = extract<15:8>(v19689)
  t1156 = extract<63:56>(v19695)
  t1157 = extract<55:48>(v19695)
  t1158 = extract<47:40>(v19695)
  t1159 = extract<39:32>(v19695)
  t1160 = extract<31:24>(v19695)
  t1161 = extract<23:16>(v19695)
  t1162 = extract<15:8>(v19695)
  t1163 = extract<63:56>(v19515)
  t1164 = extract<55:48>(v19515)
  t1165 = extract<47:40>(v19515)
  t1166 = extract<39:32>(v19515)
  t1167 = extract<31:24>(v19515)
  t1168 = extract<23:16>(v19515)
  t1169 = extract<15:8>(v19515)
  t1170 = extract<63:56>(v20865)
  t1171 = extract<55:48>(v20865)
  t1172 = extract<47:40>(v20865)
  t1173 = extract<39:32>(v20865)
  t1174 = extract<31:24>(v20865)
  t1175 = extract<23:16>(v20865)
  t1176 = extract<15:8>(v20865)
  t1177 = (v21140 - v21147)
  t1178 = (0x1 & ((v21065 == 1) ? 0x1 : 0x0))
  t1179 = zext<?>(v21161)
  t1180 = (extract<31:0>(v21159) & v21162)
  t1181 = extract<63:56>(v21166)
  t1182 = extract<55:48>(v21166)
  t1183 = extract<47:40>(v21166)
  t1184 = extract<39:32>(v21166)
  t1185 = extract<31:24>(v21165)
  t1186 = extract<23:16>(v21165)
  t1187 = extract<15:8>(v21165)
  t1188 = extract<63:56>(v21248)
  t1189 = extract<55:48>(v21248)
  t1190 = extract<47:40>(v21248)
  t1191 = extract<39:32>(v21248)
  t1192 = extract<31:24>(v21248)
  t1193 = extract<23:16>(v21248)
  t1194 = extract<15:8>(v21248)
  t1195 = extract<63:56>(v22297)
  t1196 = extract<55:48>(v22297)
  t1197 = extract<47:40>(v22297)
  t1198 = extract<39:32>(v22297)
  t1199 = extract<31:24>(v22297)
  t1200 = extract<23:16>(v22297)
  t1201 = extract<15:8>(v22297)
  t1202 = extract<63:56>(v22320)
  t1203 = extract<55:48>(v22320)
  t1204 = extract<47:40>(v22320)
  t1205 = extract<39:32>(v22320)
  t1206 = extract<31:24>(v22320)
  t1207 = extract<23:16>(v22320)
  t1208 = extract<15:8>(v22320)
  t1209 = extract<63:56>(v22387)
  t1210 = extract<55:48>(v22387)
  t1211 = extract<47:40>(v22387)
  t1212 = extract<39:32>(v22387)
  t1213 = extract<31:24>(v22387)
  t1214 = extract<23:16>(v22387)
  t1215 = extract<15:8>(v22387)
  t1216 = extract<63:56>(v23000)
  t1217 = extract<55:48>(v23000)
  t1218 = extract<47:40>(v23000)
  t1219 = extract<39:32>(v23000)
  t1220 = extract<31:24>(v23000)
  t1221 = extract<23:16>(v23000)
  t1222 = extract<15:8>(v23000)
  t1223 = extract<63:56>(v23037)
  t1224 = extract<55:48>(v23037)
  t1225 = extract<47:40>(v23037)
  t1226 = extract<39:32>(v23037)
  t1227 = extract<31:24>(v23037)
  t1228 = extract<23:16>(v23037)
  t1229 = extract<15:8>(v23037)
  t1230 = extract<63:56>(v23068)
  t1231 = extract<55:48>(v23068)
  t1232 = extract<47:40>(v23068)
  t1233 = extract<39:32>(v23068)
  t1234 = extract<31:24>(v23068)
  t1235 = extract<23:16>(v23068)
  t1236 = extract<15:8>(v23068)
  t1237 = extract<63:56>(v23093)
  t1238 = extract<55:48>(v23093)
  t1239 = extract<47:40>(v23093)
  t1240 = extract<39:32>(v23093)
  t1241 = extract<31:24>(v23093)
  t1242 = extract<23:16>(v23093)
  t1243 = extract<15:8>(v23093)
  t1244 = extract<63:56>(v23138)
  t1245 = extract<55:48>(v23138)
  t1246 = extract<47:40>(v23138)
  t1247 = extract<39:32>(v23138)
  t1248 = extract<31:24>(v23138)
  t1249 = extract<23:16>(v23138)
  t1250 = extract<15:8>(v23138)
  t1251 = extract<63:56>(v23313)
  t1252 = extract<55:48>(v23313)
  t1253 = extract<47:40>(v23313)
  t1254 = extract<39:32>(v23313)
  t1255 = extract<31:24>(v23313)
  t1256 = extract<23:16>(v23313)
  t1257 = extract<15:8>(v23313)
  t1258 = extract<63:56>(v23317)
  t1259 = extract<55:48>(v23317)
  t1260 = extract<47:40>(v23317)
  t1261 = extract<39:32>(v23317)
  t1262 = extract<31:24>(v23317)
  t1263 = extract<23:16>(v23317)
  t1264 = extract<15:8>(v23317)
  t1265 = extract<63:56>(v23337)
  t1266 = extract<55:48>(v23337)
  t1267 = extract<47:40>(v23337)
  t1268 = extract<39:32>(v23337)
  t1269 = extract<31:24>(v23337)
  t1270 = extract<23:16>(v23337)
  t1271 = extract<15:8>(v23337)
  t1272 = extract<63:56>(v23333)
  t1273 = extract<55:48>(v23333)
  t1274 = extract<47:40>(v23333)
  t1275 = extract<39:32>(v23333)
  t1276 = extract<31:24>(v23333)
  t1277 = extract<23:16>(v23333)
  t1278 = extract<15:8>(v23333)
  t1279 = extract<63:56>(v23325)
  t1280 = extract<55:48>(v23325)
  t1281 = extract<47:40>(v23325)
  t1282 = extract<39:32>(v23325)
  t1283 = extract<31:24>(v23325)
  t1284 = extract<23:16>(v23325)
  t1285 = extract<15:8>(v23325)
  t1286 = extract<63:56>(v23515)
  t1287 = extract<55:48>(v23515)
  t1288 = extract<47:40>(v23515)
  t1289 = extract<39:32>(v23515)
  t1290 = extract<31:24>(v23515)
  t1291 = extract<23:16>(v23515)
  t1292 = extract<15:8>(v23515)
  t1293 = extract<63:56>(v23307)
  t1294 = extract<55:48>(v23307)
  t1295 = extract<47:40>(v23307)
  t1296 = extract<39:32>(v23307)
  t1297 = extract<31:24>(v23307)
  t1298 = extract<23:16>(v23307)
  t1299 = extract<15:8>(v23307)
  t1300 = extract<63:56>(v23533)
  t1301 = extract<55:48>(v23533)
  t1302 = extract<47:40>(v23533)
  t1303 = extract<39:32>(v23533)
  t1304 = extract<31:24>(v23533)
  t1305 = extract<23:16>(v23533)
  t1306 = extract<15:8>(v23533)
  t1307 = extract<63:56>(v23530)
  t1308 = extract<55:48>(v23530)
  t1309 = extract<47:40>(v23530)
  t1310 = extract<39:32>(v23530)
  t1311 = extract<31:24>(v23530)
  t1312 = extract<23:16>(v23530)
  t1313 = extract<15:8>(v23530)
  t1314 = extract<63:56>(v23319)
  t1315 = extract<55:48>(v23319)
  t1316 = extract<47:40>(v23319)
  t1317 = extract<39:32>(v23319)
  t1318 = extract<31:24>(v23319)
  t1319 = extract<23:16>(v23319)
  t1320 = extract<15:8>(v23319)
  t1321 = extract<63:56>(v23725)
  t1322 = extract<55:48>(v23725)
  t1323 = extract<47:40>(v23725)
  t1324 = extract<39:32>(v23725)
  t1325 = extract<31:24>(v23725)
  t1326 = extract<23:16>(v23725)
  t1327 = extract<15:8>(v23725)
  t1328 = extract<63:56>(v23521)
  t1329 = extract<55:48>(v23521)
  t1330 = extract<47:40>(v23521)
  t1331 = extract<39:32>(v23521)
  t1332 = extract<31:24>(v23521)
  t1333 = extract<23:16>(v23521)
  t1334 = extract<15:8>(v23521)
  t1335 = extract<63:56>(v23527)
  t1336 = extract<55:48>(v23527)
  t1337 = extract<47:40>(v23527)
  t1338 = extract<39:32>(v23527)
  t1339 = extract<31:24>(v23527)
  t1340 = extract<23:16>(v23527)
  t1341 = extract<15:8>(v23527)
  t1342 = extract<63:56>(v23347)
  t1343 = extract<55:48>(v23347)
  t1344 = extract<47:40>(v23347)
  t1345 = extract<39:32>(v23347)
  t1346 = extract<31:24>(v23347)
  t1347 = extract<23:16>(v23347)
  t1348 = extract<15:8>(v23347)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180179673: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18049a7ea: mov rbp, rsp
    rbp = v2770;

    // 0x18049a7f4: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x18049a7fc: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18049a80b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18049a841: mov rdi, rcx
    rdi = v2830;

    // 0x18049a844: mov r11, rcx
    r11 = v2830;

    // 0x18049a847: xor rdi, rsi
    rdi = v2832;

    // 0x18049a84e: mov rcx, rdi
    rcx = v2845;

    // 0x18049a855: mov r8, rdi
    r8 = v2845;

    // 0x18049a869: mov r9, r8
    r9 = v2889;

    // 0x18049a876: mov rdi, r11
    rdi = v2836;

    // 0x18049a879: mov rbx, r11
    rbx = v2836;

    // 0x18049a87c: xor rdi, rsi
    rdi = v2895;

    // 0x18049a883: mov rcx, rdi
    rcx = v2908;

    // 0x18049a88a: mov r8, rdi
    r8 = v2908;

    // 0x18049a89e: mov r11, r9
    r11 = v2893;

    // 0x18049a8b8: mov r8, rbx
    r8 = v2899;

    // 0x18049a8c2: xor r8, rsi
    r8 = v2966;

    // 0x18049a8c9: mov rcx, r8
    rcx = v2988;

    // 0x18049a8d0: mov r9, r8
    r9 = v2988;

    // 0x18049a8f7: or rcx, rdi
    rcx = v2959;

    // 0x18049a908: mov r8, rbx
    r8 = v2899;

    // 0x18049a90b: xor r8, rdi
    r8 = v3071;

    // 0x18049a912: mov rcx, r8
    rcx = v3082;

    // 0x18049a919: mov r9, r8
    r9 = v3082;

    // 0x18049a94b: imul rcx, r14
    rcx = v3139;

    // 0x18049a960: mov r11, r10
    r11 = v2807;

    // 0x18049a9a6: add rax, rdx
    rax = v3269;

    // 0x18049a9a9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18049a9b4: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18049a9bd: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18049a9c9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18049a9d5: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18049a9e1: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18049a9f0: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18049a9ff: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18049aa0e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18049aa2c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18049aa3b: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18049aa70: mov rdx, rcx
    rdx = v3460;

    // 0x18049aa73: mov r8, rcx
    r8 = v3460;

    // 0x18049aa76: xor rdx, rax
    rdx = v3462;

    // 0x18049aa7d: mov rcx, rdx
    rcx = v3475;

    // 0x18049aa84: mov rdi, rdx
    rdi = v3475;

    // 0x18049aa9b: mov rsi, r8
    rsi = v3466;

    // 0x18049aa9e: mov r9, r8
    r9 = v3466;

    // 0x18049aaa1: xor rsi, rdx
    rsi = v3511;

    // 0x18049aaa8: mov rcx, rsi
    rcx = v3524;

    // 0x18049aaaf: mov r8, rsi
    r8 = v3524;

    // 0x18049aae1: mov r10, r8
    r10 = v3564;

    // 0x18049ab07: mov r8, r9
    r8 = v3515;

    // 0x18049ab0a: mov rbx, r9
    rbx = v3515;

    // 0x18049ab14: xor r8, rdi
    r8 = v3625;

    // 0x18049ab1b: mov rcx, r8
    rcx = v3649;

    // 0x18049ab22: mov r9, r8
    r9 = v3649;

    // 0x18049ab36: mov r13, r10
    r13 = v3594;

    // 0x18049ab61: mov r9, rbx
    r9 = v3629;

    // 0x18049ab64: xor r9, r8
    r9 = v3738;

    // 0x18049ab6b: mov rcx, r9
    rcx = v3749;

    // 0x18049ab72: mov r10, r9
    r10 = v3749;

    // 0x18049ab9f: or rcx, rdi
    rcx = v3736;

    // 0x18049aba2: or rax, r14
    rax = v3145;

    // 0x18049aba5: or rax, rcx
    rax = v3832;

    // 0x18049abac: imul rcx, rax
    rcx = v3846;

    // 0x18049abb0: mov r14, qword ptr [rbp - 0x28]
    r14 = v3226;

    // 0x18049abba: mov r9, qword ptr [rbp - 0x10]
    r9 = v2792;

    // 0x18049abc4: mov rdi, qword ptr [rbp - 8]
    rdi = v3200;

    // 0x18049abcc: add rdx, rsi
    rdx = v3880;

    // 0x18049ac02: imul rsi, rax
    rsi = v3936;

    // 0x18049ac16: add rcx, rdx
    rcx = v3966;

    // 0x18049ac34: mov r12, r11
    r12 = v3169;

    // 0x18049ac4e: mov rsi, r8
    rsi = v3915;

    // 0x18049ac54: mov r9, rcx
    r9 = v3988;

    // 0x18049ac5d: mov r10, r8
    r10 = v3915;

    // 0x18049ac60: sub r10, rcx
    r10 = v4039;

    // 0x18049ac84: or r8, r10
    r8 = v4063;

    // 0x18049ac91: mov r10, r8
    r10 = v4117;

    // 0x18049ac94: xor r10, rsi
    r10 = v4124;

    // 0x18049ac9b: mov rcx, r10
    rcx = v4135;

    // 0x18049aca2: mov r9, r10
    r9 = v4135;

    // 0x18049acb9: mov rbx, r8
    rbx = v4117;

    // 0x18049acbc: mov r11, r8
    r11 = v4117;

    // 0x18049acbf: xor rbx, r10
    rbx = v4171;

    // 0x18049acc6: mov rcx, rbx
    rcx = v4184;

    // 0x18049accd: mov r8, rbx
    r8 = v4184;

    // 0x18049ad09: mov r10, r11
    r10 = v4175;

    // 0x18049ad10: xor r10, r9
    r10 = v4264;

    // 0x18049ad17: mov rcx, r10
    rcx = v4286;

    // 0x18049ad1e: mov rbx, r10
    rbx = v4286;

    // 0x18049ad28: or rsi, rax
    rsi = v3839;

    // 0x18049ad5c: mov r10, r11
    r10 = v4175;

    // 0x18049ad5f: xor r10, r9
    r10 = v4380;

    // 0x18049ad66: mov rcx, r10
    rcx = v4391;

    // 0x18049ad6d: mov rbx, r10
    rbx = v4391;

    // 0x18049ad99: or r13, rax
    r13 = v4378;

    // 0x18049ad9c: or r13, rsi
    r13 = v4315;

    // 0x18049ada3: imul rax, r13
    rax = v4481;

    // 0x18049adad: mov r9, qword ptr [rbp - 0x10]
    r9 = v2792;

    // 0x18049adb7: mov r8, qword ptr [rbp - 8]
    r8 = v3200;

    // 0x18049adbf: add rdx, rdi
    rdx = v4513;

    // 0x18049adda: mov rdx, r12
    rdx = v3999;

    // 0x18049adf5: imul rsi, r13
    rsi = v4571;

    // 0x18049ae02: mov r12, r9
    r12 = v4503;

    // 0x18049ae0c: add rax, rcx
    rax = v4603;

    // 0x18049ae37: mov rsi, rcx
    rsi = v4625;

    // 0x18049ae4a: mov rdi, rbx
    rdi = v4537;

    // 0x18049ae4d: sub rdi, rcx
    rdi = v4665;

    // 0x18049ae6e: or rbx, rdi
    rbx = v4689;

    // 0x18049ae7b: mov rdi, rbx
    rdi = v4743;

    // 0x18049ae7e: xor rdi, rsi
    rdi = v4750;

    // 0x18049ae85: mov rcx, rdi
    rcx = v4761;

    // 0x18049ae8c: mov rdx, rdi
    rdx = v4761;

    // 0x18049ae99: mov r8, rdx
    r8 = v4790;

    // 0x18049aea6: mov rdx, rbx
    rdx = v4743;

    // 0x18049aea9: xor rdx, rdi
    rdx = v4799;

    // 0x18049aeb0: mov rcx, rdx
    rcx = v4810;

    // 0x18049aeb7: mov r9, rdx
    r9 = v4810;

    // 0x18049aeef: mov rdi, rbx
    rdi = v4743;

    // 0x18049aef2: xor rdi, rsi
    rdi = v4890;

    // 0x18049aef9: mov rcx, rdi
    rcx = v4901;

    // 0x18049af00: mov r9, rdi
    r9 = v4901;

    // 0x18049af14: mov r11, r8
    r11 = v4839;

    // 0x18049af3f: mov r8, rbx
    r8 = v4743;

    // 0x18049af42: xor r8, rdi
    r8 = v4990;

    // 0x18049af49: mov rcx, r8
    rcx = v5001;

    // 0x18049af50: mov r9, r8
    r9 = v5001;

    // 0x18049af7a: or rcx, rsi
    rcx = v4988;

    // 0x18049af7d: or rdx, r13
    rdx = v4474;

    // 0x18049af80: or rdx, rcx
    rdx = v5084;

    // 0x18049af8a: imul rcx, rdx
    rcx = v5098;

    // 0x18049af91: mov rsi, r10
    rsi = v4629;

    // 0x18049af9a: mov r10, qword ptr [rbp - 8]
    r10 = v3200;

    // 0x18049afa2: add rsi, rax
    rsi = v5130;

    // 0x18049afb3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3999;

    // 0x18049afba: mov rax, r15
    rax = v2820;

    // 0x18049afcd: imul r12, rdx
    r12 = v5186;

    // 0x18049b040: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2794;

    // 0x18049b047: mov r8, rdi
    r8 = v5321;

    // 0x18049b04a: xor r8, rdx
    r8 = v5319;

    // 0x18049b051: mov rcx, r8
    rcx = v5332;

    // 0x18049b058: mov rsi, r8
    rsi = v5332;

    // 0x18049b080: mov r8, rdi
    r8 = v5321;

    // 0x18049b083: xor r8, rdx
    r8 = v5382;

    // 0x18049b08a: mov rcx, r8
    rcx = v5393;

    // 0x18049b091: mov r15, r8
    r15 = v5393;

    // 0x18049b0bc: mov rax, rdi
    rax = v5321;

    // 0x18049b0bf: xor rax, r8
    rax = v5449;

    // 0x18049b0c6: mov rcx, rax
    rcx = v5460;

    // 0x18049b0cd: mov r15, rax
    r15 = v5460;

    // 0x18049b109: xor rdi, rax
    rdi = v5543;

    // 0x18049b110: mov rcx, rdi
    rcx = v5552;

    // 0x18049b117: mov r8, rdi
    r8 = v5552;

    // 0x18049b142: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5144;

    // 0x18049b16b: add rax, r10
    rax = v5649;

    // 0x18049b16e: sub r9, r13
    r9 = v5637;

    // 0x18049b17b: add r14, r13
    r14 = v5683;

    // 0x18049b183: add r14, rax
    r14 = v5691;

    // 0x18049b19e: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3515;

    // 0x18049b1a5: xor rsi, rax
    rsi = v5715;

    // 0x18049b1ac: mov rcx, rsi
    rcx = v5726;

    // 0x18049b1b3: mov rdi, rsi
    rdi = v5726;

    // 0x18049b1c8: mov rax, rdx
    rax = v5613;

    // 0x18049b1d8: mov rsi, r15
    rsi = v5713;

    // 0x18049b1e1: mov rcx, rax
    rcx = v5773;

    // 0x18049b1e4: mov r9, rax
    r9 = v5773;

    // 0x18049b1ee: sub rcx, r15
    rcx = v5801;

    // 0x18049b1f4: mov r12, qword ptr [rbp - 0x30]
    r12 = v3999;

    // 0x18049b207: mov r8, r15
    r8 = v5713;

    // 0x18049b224: or r9, rcx
    r9 = v5824;

    // 0x18049b231: mov r8, r9
    r8 = v5913;

    // 0x18049b234: xor r8, rdx
    r8 = v5920;

    // 0x18049b23b: mov rcx, r8
    rcx = v5931;

    // 0x18049b242: mov rsi, r8
    rsi = v5931;

    // 0x18049b25d: mov r8, r9
    r8 = v5913;

    // 0x18049b260: xor r8, rdx
    r8 = v5971;

    // 0x18049b267: mov rcx, r8
    rcx = v5982;

    // 0x18049b26e: mov r11, r8
    r11 = v5982;

    // 0x18049b289: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4175;

    // 0x18049b28d: xor rdx, r14
    rdx = v6022;

    // 0x18049b294: mov rcx, rdx
    rcx = v6033;

    // 0x18049b29b: mov r10, rdx
    r10 = v6033;

    // 0x18049b2b2: xor rbx, rdx
    rbx = v6069;

    // 0x18049b2b9: mov rcx, rbx
    rcx = v6078;

    // 0x18049b2c0: mov r8, rbx
    r8 = v6078;

    // 0x18049b2f7: mov r10, r8
    r10 = v6173;

    // 0x18049b30b: mov r13, qword ptr [rbp - 0x48]
    r13 = v3302;

    // 0x18049b30f: mov rsi, r13
    rsi = v6196;

    // 0x18049b312: xor rsi, rdx
    rsi = t1;

    // 0x18049b315: imul rsi, rdx
    rsi = t2;

    // 0x18049b319: mov rcx, rsi
    rcx = v6207;

    // 0x18049b31c: shr rcx, 0x3c
    rcx = t3;

    // 0x18049b320: mov rax, rsi
    rax = v6207;

    // 0x18049b323: shr rax, 0x20
    rax = t4;

    // 0x18049b327: shr rax, cl
    rax = t5;

    // 0x18049b32a: xor rax, rsi
    rax = t6;

    // 0x18049b337: mov r8, r13
    r8 = v6196;

    // 0x18049b33a: xor r8, rdi
    r8 = t7;

    // 0x18049b33d: imul r8, rdi
    r8 = t8;

    // 0x18049b341: mov rcx, r8
    rcx = v6254;

    // 0x18049b344: shr rcx, 0x3c
    rcx = t9;

    // 0x18049b348: mov rsi, r8
    rsi = v6254;

    // 0x18049b34b: shr rsi, 0x20
    rsi = t10;

    // 0x18049b34f: shr rsi, cl
    rsi = t11;

    // 0x18049b352: imul rax, rdx
    rax = t12;

    // 0x18049b356: xor rsi, r8
    rsi = t13;

    // 0x18049b359: imul rsi, rdi
    rsi = t14;

    // 0x18049b35d: xor rsi, rax
    rsi = t15;

    // 0x18049b36a: mov rdi, r13
    rdi = v6196;

    // 0x18049b36d: xor rdi, rdx
    rdi = t16;

    // 0x18049b370: imul rdi, rdx
    rdi = t17;

    // 0x18049b374: mov rcx, rdi
    rcx = v6316;

    // 0x18049b377: shr rcx, 0x3c
    rcx = t18;

    // 0x18049b37b: mov r8, rdi
    r8 = v6316;

    // 0x18049b37e: shr r8, 0x20
    r8 = t19;

    // 0x18049b382: shr r8, cl
    r8 = t20;

    // 0x18049b38f: xor rcx, rsi
    rcx = t21;

    // 0x18049b392: xor r8, rdi
    r8 = t22;

    // 0x18049b395: imul r8, rdx
    r8 = t23;

    // 0x18049b399: xor r8, rax
    r8 = t24;

    // 0x18049b3a6: xor rdi, r8
    rdi = t25;

    // 0x18049b3b8: or rdi, rcx
    rdi = t26;

    // 0x18049b3bb: sete sil
    rsi = t27;

    // 0x18049b3c9: mov r8, r13
    r8 = v6196;

    // 0x18049b3cc: xor r8, rdi
    r8 = t28;

    // 0x18049b3cf: imul r8, rdi
    r8 = t29;

    // 0x18049b3d3: mov rcx, r8
    rcx = v6418;

    // 0x18049b3d6: shr rcx, 0x3c
    rcx = t30;

    // 0x18049b3da: mov r10, r8
    r10 = v6418;

    // 0x18049b3dd: shr r10, 0x20
    r10 = t31;

    // 0x18049b3e1: shr r10, cl
    r10 = t32;

    // 0x18049b3e4: xor r10, r8
    r10 = t33;

    // 0x18049b3e7: imul r10, rdi
    r10 = t34;

    // 0x18049b3eb: xor r10, rax
    r10 = t35;

    // 0x18049b3fd: sete al
    rax = t36;

    // 0x18049b400: and eax, esi
    rax = t37;

    // 0x18049b402: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3718;

    // 0x18049b409: or rbx, qword ptr [rbp - 0xa8]
    rbx = v3605;

    // 0x18049b410: or rbx, qword ptr [rbp - 0x98]
    rbx = v3805;

    // 0x18049b421: mov rdi, r9
    rdi = v5913;

    // 0x18049b424: xor rdi, rsi
    rdi = v6508;

    // 0x18049b42b: mov rcx, rdi
    rcx = v6519;

    // 0x18049b432: mov r8, rdi
    r8 = v6519;

    // 0x18049b45d: mov r8, r9
    r8 = v5913;

    // 0x18049b460: xor r8, rdi
    r8 = v6575;

    // 0x18049b467: mov rcx, r8
    rcx = v6586;

    // 0x18049b46e: mov r10, r8
    r10 = v6586;

    // 0x18049b499: xor r9, r8
    r9 = v6642;

    // 0x18049b4a0: mov rcx, r9
    rcx = v6651;

    // 0x18049b4a7: mov r10, r9
    r10 = v6651;

    // 0x18049b4cf: or rbx, qword ptr [rbp - 0x80]
    rbx = v4447;

    // 0x18049b4d3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4360;

    // 0x18049b4da: or rcx, qword ptr [rbp - 0x90]
    rcx = v4244;

    // 0x18049b4e1: or rcx, rbx
    rcx = v6717;

    // 0x18049b4e4: or rcx, qword ptr [rbp - 0x60]
    rcx = v5057;

    // 0x18049b4e8: mov r8, qword ptr [rbp - 0x68]
    r8 = v4970;

    // 0x18049b4ec: or r8, qword ptr [rbp - 0x78]
    r8 = v4870;

    // 0x18049b4f0: or r8, rcx
    r8 = v6740;

    // 0x18049b4f3: or r8, rsi
    r8 = v6568;

    // 0x18049b4f8: or r8, rdi
    r8 = v6635;

    // 0x18049b509: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2899;

    // 0x18049b510: xor r8, rdi
    r8 = v6786;

    // 0x18049b517: mov rcx, r8
    rcx = v6797;

    // 0x18049b51e: mov r10, r8
    r10 = v6797;

    // 0x18049b52b: or r9d, eax
    r9 = t38;

    // 0x18049b544: imul rdx, r9
    rdx = t39;

    // 0x18049b548: mov rcx, r10
    rcx = v6863;

    // 0x18049b54b: sub rcx, rdx
    rcx = t40;

    // 0x18049b558: add rax, rcx
    rax = t41;

    // 0x18049b55b: imul rax, qword ptr [rbp - 0xe0]
    rax = v6897;

    // 0x18049b563: add rax, rdx
    rax = t42;

    // 0x18049b570: mov r8, r15
    r8 = v5713;

    // 0x18049b573: xor r8, rdi
    r8 = v6917;

    // 0x18049b57a: mov rcx, r8
    rcx = v6928;

    // 0x18049b581: mov rsi, r8
    rsi = v6928;

    // 0x18049b595: mov r10, r15
    r10 = v5713;

    // 0x18049b598: mov r11, r15
    r11 = v5713;

    // 0x18049b59b: xor r10, r9
    r10 = v6957;

    // 0x18049b5a2: mov rcx, r10
    rcx = v6970;

    // 0x18049b5a9: mov rdx, r10
    rdx = v6970;

    // 0x18049b5d1: mov r10, rcx
    r10 = v7030;

    // 0x18049b5e5: mov rdi, r15
    rdi = v5713;

    // 0x18049b5e8: xor rdi, rsi
    rdi = v7050;

    // 0x18049b5ef: mov rcx, rdi
    rcx = v7061;

    // 0x18049b5f6: mov r8, rdi
    r8 = v7061;

    // 0x18049b61e: mov r15, r12
    r15 = v5831;

    // 0x18049b624: mov r9, qword ptr [rbp - 8]
    r9 = v3200;

    // 0x18049b639: sub rdi, rax
    rdi = t43;

    // 0x18049b640: mov r14, rdi
    r14 = v7162;

    // 0x18049b643: mov rcx, r10
    rcx = v7037;

    // 0x18049b656: mov rdi, r11
    rdi = v6961;

    // 0x18049b659: xor rdi, rsi
    rdi = v7179;

    // 0x18049b660: mov rcx, rdi
    rcx = v7190;

    // 0x18049b667: mov r8, rdi
    r8 = v7190;

    // 0x18049b678: mov rcx, r9
    rcx = v7132;

    // 0x18049b69f: mov r10, rsi
    r10 = v7272;

    // 0x18049b6b0: mov rdi, r11
    rdi = v6961;

    // 0x18049b6b3: xor rdi, rsi
    rdi = v7292;

    // 0x18049b6ba: mov rcx, rdi
    rcx = v7303;

    // 0x18049b6c1: mov r8, rdi
    r8 = v7303;

    // 0x18049b6d5: sub r8, rax
    r8 = t44;

    // 0x18049b6dc: sub r8, r14
    r8 = v7350;

    // 0x18049b6e9: add r9, r8
    r9 = t45;

    // 0x18049b6f8: add rcx, rax
    rcx = v6909;

    // 0x18049b705: sub r13, rcx
    r13 = t46;

    // 0x18049b712: mov r8, r11
    r8 = v6961;

    // 0x18049b715: mov r10, r11
    r10 = v6961;

    // 0x18049b718: xor r10, rsi
    r10 = v7422;

    // 0x18049b71f: mov rcx, r10
    rcx = v7435;

    // 0x18049b726: mov rdx, r10
    rdx = v7435;

    // 0x18049b73a: mov r14, r11
    r14 = v6961;

    // 0x18049b73d: xor r14, rbx
    r14 = v7464;

    // 0x18049b744: mov rcx, r14
    rcx = v7475;

    // 0x18049b74b: mov r12, r14
    r12 = v7475;

    // 0x18049b76f: mov r11, qword ptr [rbp - 0x18]
    r11 = v5289;

    // 0x18049b7a7: mov rbx, r8
    rbx = v7424;

    // 0x18049b7aa: xor rbx, r10
    rbx = v7603;

    // 0x18049b7b1: mov rcx, rbx
    rcx = v7614;

    // 0x18049b7b8: mov r12, rbx
    r12 = v7614;

    // 0x18049b7f8: mov rbx, r8
    rbx = v7424;

    // 0x18049b7ff: xor rbx, r10
    rbx = v7699;

    // 0x18049b806: mov rcx, rbx
    rcx = v7721;

    // 0x18049b80d: mov r12, rbx
    r12 = v7721;

    // 0x18049b859: xor r8, rbx
    r8 = v7818;

    // 0x18049b860: mov rcx, r8
    rcx = v7827;

    // 0x18049b867: mov rsi, r8
    rsi = v7827;

    // 0x18049b87f: mov rcx, rsi
    rcx = v7867;

    // 0x18049b882: sub rcx, rax
    rcx = t47;

    // 0x18049b885: mov r8, qword ptr [rbp - 0x50]
    r8 = v7166;

    // 0x18049b889: sub rcx, r8
    rcx = v7887;

    // 0x18049b88c: sub rcx, r9
    rcx = v7897;

    // 0x18049b88f: sub rcx, r13
    rcx = v7905;

    // 0x18049b89c: add r12, rcx
    r12 = t48;

    // 0x18049b89f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5619;

    // 0x18049b8b0: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2794;

    // 0x18049b8b7: mov rdx, r11
    rdx = v7942;

    // 0x18049b8ba: xor rdx, rbx
    rdx = v7940;

    // 0x18049b8c1: mov rcx, rdx
    rcx = v7953;

    // 0x18049b8c8: mov rdi, rdx
    rdi = v7953;

    // 0x18049b8e0: mov rcx, rdi
    rcx = v7993;

    // 0x18049b8e3: sub rcx, rax
    rcx = t49;

    // 0x18049b8e6: sub rcx, r8
    rcx = v8002;

    // 0x18049b8e9: sub rcx, r9
    rcx = v8010;

    // 0x18049b8f0: sub rcx, r13
    rcx = v8018;

    // 0x18049b8f3: sub rcx, r12
    rcx = v8030;

    // 0x18049b900: add rdx, rcx
    rdx = t50;

    // 0x18049b903: add rax, qword ptr [rbp - 0xd8]
    rax = t51;

    // 0x18049b90a: add rax, qword ptr [rbp - 0x60]
    rax = v8056;

    // 0x18049b90e: add rax, r13
    rax = v8064;

    // 0x18049b911: add rax, r12
    rax = v8072;

    // 0x18049b91e: add r8, rax
    r8 = t52;

    // 0x18049b925: add r8, rdx
    r8 = v8090;

    // 0x18049b936: mov rax, qword ptr [rbp - 0x48]
    rax = v3302;

    // 0x18049b93a: imul r9, rax
    r9 = t53;

    // 0x18049b942: add r9, rax
    r9 = v8123;

    // 0x18049b952: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3315;

    // 0x18049b959: sub rdx, rax
    rdx = t54;

    // 0x18049b966: add rcx, rdx
    rcx = t55;

    // 0x18049b984: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5259;

    // 0x18049b988: or rdx, rsi
    rdx = v8200;

    // 0x18049b98f: or rax, rdx
    rax = v8202;

    // 0x18049b992: mov r12, r14
    r12 = v7811;

    // 0x18049b995: or rax, r14
    rax = v8220;

    // 0x18049b998: imul rcx, rax
    rcx = v8162;

    // 0x18049b99c: add r10, rcx
    r10 = t56;

    // 0x18049b99f: mov rbx, qword ptr [rbp - 8]
    rbx = v7272;

    // 0x18049b9a3: or rbx, qword ptr [rbp - 0x78]
    rbx = v7134;

    // 0x18049b9b4: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3341;

    // 0x18049b9bb: mov r14, qword ptr [rbp - 0x120]
    r14 = v3367;

    // 0x18049b9c2: sub r14, rdx
    r14 = t57;

    // 0x18049b9c9: mov r15, rbx
    r15 = v8250;

    // 0x18049b9d0: sub rcx, rdx
    rcx = t58;

    // 0x18049b9d3: mov rbx, rdx
    rbx = v8266;

    // 0x18049b9d6: sub rcx, r14
    rcx = v8295;

    // 0x18049b9e3: add rdx, rcx
    rdx = t59;

    // 0x18049b9e6: mov r13, qword ptr [rbp - 0x38]
    r13 = v7550;

    // 0x18049b9ee: add rdx, r14
    rdx = v8278;

    // 0x18049b9fb: imul r14, rbx
    r14 = t60;

    // 0x18049b9ff: lea rcx, [rdx + rbx]
    rcx = v8303;

    // 0x18049ba03: sub r14, rdx
    r14 = v8339;

    // 0x18049ba11: add rcx, rdx
    rcx = v8343;

    // 0x18049ba14: sub r14, rdx
    r14 = v8345;

    // 0x18049ba1b: mov r8, rsi
    r8 = v7933;

    // 0x18049ba22: add r14, rcx
    r14 = v8376;

    // 0x18049ba25: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7424;

    // 0x18049ba29: mov rcx, rsi
    rcx = v8417;

    // 0x18049ba2c: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3354;

    // 0x18049ba33: sub rcx, rbx
    rcx = t61;

    // 0x18049ba3a: mov rdx, r11
    rdx = v7942;

    // 0x18049ba3d: sub rdx, rbx
    rdx = t61;

    // 0x18049ba40: sub rdx, rcx
    rdx = v8437;

    // 0x18049ba47: add rdx, rcx
    rdx = v8431;

    // 0x18049ba54: imul rcx, rbx
    rcx = t62;

    // 0x18049ba58: add rbx, rdx
    rbx = v8421;

    // 0x18049ba5b: sub rcx, rdx
    rcx = v8467;

    // 0x18049ba62: add rbx, rcx
    rbx = v8471;

    // 0x18049ba65: add rcx, rdx
    rcx = v8457;

    // 0x18049ba6f: add rcx, rbx
    rcx = v8491;

    // 0x18049ba72: mov r15, qword ptr [rbp - 0x138]
    r15 = v3380;

    // 0x18049ba79: sub r15, rsi
    r15 = v8527;

    // 0x18049ba7c: imul r15, rax
    r15 = v8529;

    // 0x18049ba80: mov r13, r11
    r13 = v7942;

    // 0x18049ba83: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3393;

    // 0x18049ba8a: sub rbx, r11
    rbx = v8543;

    // 0x18049ba8d: imul rbx, rax
    rbx = v8545;

    // 0x18049ba91: mov r12, rbx
    r12 = v8553;

    // 0x18049ba94: mov rax, qword ptr [rbp - 0x80]
    rax = v7248;

    // 0x18049ba9f: add r15, rsi
    r15 = v8537;

    // 0x18049baa2: add r12, r11
    r12 = v8557;

    // 0x18049bab3: mov bl, byte ptr [rbp - 0xd0]
    rbx = t63;

    // 0x18049bab9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8180;

    // 0x18049baca: mov rax, qword ptr [rbp - 0xf0]
    rax = v2673;

    // 0x18049bad1: mov r11, qword ptr [rbp - 0x18]
    r11 = v8102;

    // 0x18049bb1a: sub rax, r13
    rax = v8737;

    // 0x18049bb1d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6834;

    // 0x18049bb29: sub rbx, rax
    rbx = v8755;

    // 0x18049bb2c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3145;

    // 0x18049bb37: add rbx, rax
    rbx = v8751;

    // 0x18049bb4b: mov rax, rsi
    rax = v8749;

    // 0x18049bb4e: or rax, rcx
    rax = t64;

    // 0x18049bb51: imul r11, rax
    r11 = t65;

    // 0x18049bb55: mov rcx, rax
    rcx = v8793;

    // 0x18049bb5c: mov rax, qword ptr [rbp - 0x70]
    rax = v7867;

    // 0x18049bb60: sub rax, r11
    rax = t66;

    // 0x18049bb6d: add rsi, rax
    rsi = t67;

    // 0x18049bb70: mov r14, qword ptr [rbp - 0x58]
    r14 = v8227;

    // 0x18049bb7f: sub rdi, r11
    rdi = t68;

    // 0x18049bb82: sub rdi, rsi
    rdi = v8854;

    // 0x18049bb8f: add rax, rdi
    rax = t69;

    // 0x18049bba3: imul rax, rcx
    rax = t70;

    // 0x18049bbb1: add rsi, rax
    rsi = t71;

    // 0x18049bbb4: mov rcx, qword ptr [rbp - 8]
    rcx = v8250;

    // 0x18049bbbc: sub rax, rsi
    rax = v8893;

    // 0x18049bbc9: add r12, rax
    r12 = t72;

    // 0x18049bbcc: mov r8, qword ptr [rbp - 0x38]
    r8 = v7550;

    // 0x18049bbd4: sub rax, r12
    rax = v8913;

    // 0x18049bbe1: add r15, rax
    r15 = t73;

    // 0x18049bbe8: sub rax, r15
    rax = v8937;

    // 0x18049bbf5: add r9, rax
    r9 = t74;

    // 0x18049bc02: imul rdx, qword ptr [rbp - 0xf8]
    rdx = t75;

    // 0x18049bc0a: mov rax, qword ptr [rbp - 0x20]
    rax = v7933;

    // 0x18049bc24: or rcx, r8
    rcx = v8931;

    // 0x18049bc27: mov r13, r8
    r13 = v8931;

    // 0x18049bc2a: sub r10, rbx
    r10 = v8991;

    // 0x18049bc2d: mov r8, rbx
    r8 = v8773;

    // 0x18049bc37: sub r10, rcx
    r10 = v9006;

    // 0x18049bc3e: sub r8, rcx
    r8 = v9016;

    // 0x18049bc41: sub r8, r10
    r8 = v9040;

    // 0x18049bc48: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8872;

    // 0x18049bc57: or rax, r13
    rax = v9004;

    // 0x18049bc5a: or rax, r14
    rax = v8837;

    // 0x18049bc62: or rax, r13
    rax = v9084;

    // 0x18049bc65: mov r13, qword ptr [rbp - 0x100]
    r13 = v3406;

    // 0x18049bc6c: imul r13, rax
    r13 = v9093;

    // 0x18049bc70: add r13, qword ptr [rbp - 0x48]
    r13 = v9095;

    // 0x18049bc74: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2673;

    // 0x18049bc82: add rdx, qword ptr [rbp - 0xf8]
    rdx = v3419;

    // 0x18049bc90: add rdi, rcx
    rdi = v9024;

    // 0x18049bc93: add rdi, r10
    rdi = v9036;

    // 0x18049bc96: add r8, rdi
    r8 = v9147;

    // 0x18049bca0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3432;

    // 0x18049bca7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7424;

    // 0x18049bcab: sub rcx, rdx
    rcx = v9174;

    // 0x18049bcae: imul rcx, rax
    rcx = v9178;

    // 0x18049bcb2: add rcx, rdx
    rcx = v9186;

    // 0x18049bcbc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7677;

    // 0x18049bcca: mov rax, qword ptr [rbp - 0xa8]
    rax = v7590;

    // 0x18049bcd5: or rax, rcx
    rax = v9220;

    // 0x18049bcd8: mov rcx, rax
    rcx = v9227;

    // 0x18049bce5: imul rax, rcx
    rax = v9236;

    // 0x18049bd05: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3289;

    // 0x18049bd0c: add r11, rcx
    r11 = t76;

    // 0x18049bd0f: add r11, qword ptr [rbp - 0xd0]
    r11 = v9269;

    // 0x18049bd20: add rax, r11
    rax = t77;

    // 0x18049bd23: add rax, rbx
    rax = v9287;

    // 0x18049bd4f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6173;

    // 0x18049bd56: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6863;

    // 0x18049bd85: add rcx, rax
    rcx = v9376;

    // 0x18049bd99: imul rax, qword ptr [rbp - 0x10]
    rax = t78;

    // 0x18049bd9e: add rax, qword ptr [rbp - 0x150]
    rax = t79;

    // 0x18049bda5: add rsi, rax
    rsi = v9409;

    // 0x18049bda8: add rsi, r12
    rsi = v9417;

    // 0x18049bdab: add rsi, r15
    rsi = v9425;

    // 0x18049bdae: add rsi, r9
    rsi = v9433;

    // 0x18049bdbb: add rax, rsi
    rax = t80;

    // 0x18049bdbe: add rax, qword ptr [rbp - 0x18]
    rax = t81;

    // 0x18049bdc2: mov r12, r14
    r12 = v9107;

    // 0x18049bdcc: pop rbp
    rbp = v2057;

    // 0x1807139ad: mov rbp, rsp
    rbp = v9482;

    // 0x1807139b7: mov r13, r12
    r13 = v9467;

    // 0x1807139ba: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v9384;

    // 0x1807139e8: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180713a2f: mov r8, rcx
    r8 = v9623;

    // 0x180713aa8: mov r12, qword ptr [r12 + 0x170]
    r12 = v9155;

    // 0x180713aba: mov rdi, r12
    rdi = v9779;

    // 0x180713abd: xor rdi, rsi
    rdi = v9781;

    // 0x180713ac4: mov rcx, rdi
    rcx = v9792;

    // 0x180713acb: mov rax, rdi
    rax = v9792;

    // 0x180713adf: mov r9, r12
    r9 = v9779;

    // 0x180713ae2: xor r9, r8
    r9 = v9821;

    // 0x180713ae9: mov rcx, r9
    rcx = v9832;

    // 0x180713af0: mov r10, r9
    r10 = v9832;

    // 0x180713b22: mov r8, r12
    r8 = v9779;

    // 0x180713b25: xor r8, rsi
    r8 = v9899;

    // 0x180713b2c: mov rcx, r8
    rcx = v9910;

    // 0x180713b33: mov r9, r8
    r9 = v9910;

    // 0x180713b67: mov r8, r12
    r8 = v9779;

    // 0x180713b71: xor r8, rdi
    r8 = v9982;

    // 0x180713b78: mov rcx, r8
    rcx = v10004;

    // 0x180713b7f: mov r9, r8
    r9 = v10004;

    // 0x180713bb1: mov rcx, r14
    rcx = v9548;

    // 0x180713c66: mov rsi, rbx
    rsi = v9687;

    // 0x180713c9b: sub rdi, rsi
    rdi = v10336;

    // 0x180713cae: mov r11, r14
    r11 = v9548;

    // 0x180713cb8: add rdx, rsi
    rdx = v10362;

    // 0x180713cc0: add rdx, r8
    rdx = v10383;

    // 0x180713cee: mov rdi, r12
    rdi = v9779;

    // 0x180713cf1: xor rdi, rsi
    rdi = v10441;

    // 0x180713cf8: mov rcx, rdi
    rcx = v10452;

    // 0x180713cff: mov r12, rdi
    r12 = v10452;

    // 0x180713d1a: mov rbx, qword ptr [r13 + 0x120]
    rbx = v9120;

    // 0x180713d2b: mov rdi, rbx
    rdi = v10510;

    // 0x180713d2e: xor rdi, rsi
    rdi = t82;

    // 0x180713d31: imul rdi, rsi
    rdi = t83;

    // 0x180713d35: mov rcx, rdi
    rcx = v10523;

    // 0x180713d38: shr rcx, 0x3c
    rcx = t84;

    // 0x180713d3c: mov rax, rdi
    rax = v10523;

    // 0x180713d3f: shr rax, 0x20
    rax = t85;

    // 0x180713d43: shr rax, cl
    rax = t86;

    // 0x180713d46: xor rax, rdi
    rax = t87;

    // 0x180713d53: mov r9, rbx
    r9 = v10510;

    // 0x180713d56: xor r9, r8
    r9 = t88;

    // 0x180713d59: imul r9, r8
    r9 = t89;

    // 0x180713d5d: mov rcx, r9
    rcx = v10570;

    // 0x180713d60: shr rcx, 0x3c
    rcx = t90;

    // 0x180713d64: mov rdi, r9
    rdi = v10570;

    // 0x180713d67: shr rdi, 0x20
    rdi = t91;

    // 0x180713d6b: shr rdi, cl
    rdi = t92;

    // 0x180713d6e: imul rax, rsi
    rax = t93;

    // 0x180713d72: xor rdi, r9
    rdi = t94;

    // 0x180713d75: imul rdi, r8
    rdi = t95;

    // 0x180713d79: xor rdi, rax
    rdi = t96;

    // 0x180713d86: mov r8, rbx
    r8 = v10510;

    // 0x180713d89: xor r8, rsi
    r8 = t97;

    // 0x180713d8c: imul r8, rsi
    r8 = t98;

    // 0x180713d90: mov rcx, r8
    rcx = v10632;

    // 0x180713d93: shr rcx, 0x3c
    rcx = t99;

    // 0x180713d97: mov r9, r8
    r9 = v10632;

    // 0x180713d9a: shr r9, 0x20
    r9 = t100;

    // 0x180713d9e: shr r9, cl
    r9 = t101;

    // 0x180713dab: xor rcx, rdi
    rcx = t102;

    // 0x180713dae: xor r9, r8
    r9 = t103;

    // 0x180713db1: imul r9, rsi
    r9 = t104;

    // 0x180713db5: xor r9, rax
    r9 = t105;

    // 0x180713dc2: xor rsi, r9
    rsi = t106;

    // 0x180713dd6: mov rdi, qword ptr [r13 + 0xc8]
    rdi = v8568;

    // 0x180713ddd: add rdi, rdx
    rdi = t107;

    // 0x180713dee: mov r10, qword ptr [rbp - 0x88]
    r10 = v10065;

    // 0x180713df9: add rdi, qword ptr [r13 + 0x50]
    rdi = v2234;

    // 0x180713e04: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9623;

    // 0x180713e08: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10112;

    // 0x180713e14: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10180;

    // 0x180713e20: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10218;

    // 0x180713e71: sub r8, rdi
    r8 = v10894;

    // 0x180713e74: imul r8, r9
    r8 = v10896;

    // 0x180713e78: or rsi, rcx
    rsi = t108;

    // 0x180713e7b: sete sil
    rsi = t109;

    // 0x180713e89: mov r10, rbx
    r10 = v10510;

    // 0x180713e93: xor r10, r9
    r10 = t110;

    // 0x180713e96: imul r10, r9
    r10 = t111;

    // 0x180713e9a: mov rcx, r10
    rcx = v10939;

    // 0x180713e9d: shr rcx, 0x3c
    rcx = t112;

    // 0x180713ea1: mov r11, r10
    r11 = v10939;

    // 0x180713ea4: shr r11, 0x20
    r11 = t113;

    // 0x180713ea8: shr r11, cl
    r11 = t114;

    // 0x180713eab: xor r11, r10
    r11 = t115;

    // 0x180713eae: imul r11, r9
    r11 = t116;

    // 0x180713eb2: and dl, sil
    rdx = t117;

    // 0x180713eb5: xor r11, rax
    r11 = t118;

    // 0x180713ec7: sete sil
    rsi = t119;

    // 0x180713ecb: mov r11, rsi
    r11 = v11010;

    // 0x180713ece: movzx edx, dl
    rdx = t120;

    // 0x180713edb: mov r10, rbx
    r10 = v10510;

    // 0x180713ede: xor r10, rsi
    r10 = t121;

    // 0x180713ee1: imul r10, rsi
    r10 = t122;

    // 0x180713ee5: mov rcx, r10
    rcx = v11029;

    // 0x180713ee8: shr rcx, 0x3c
    rcx = t123;

    // 0x180713eec: mov r9, r10
    r9 = v11029;

    // 0x180713eef: shr r9, 0x20
    r9 = t124;

    // 0x180713ef3: shr r9, cl
    r9 = t125;

    // 0x180713ef6: and r11d, edx
    r11 = t126;

    // 0x180713ef9: mov rbx, r11
    rbx = v11059;

    // 0x180713f03: xor r9, r10
    r9 = t127;

    // 0x180713f06: imul r9, rsi
    r9 = t128;

    // 0x180713f0a: xor r9, rax
    r9 = t129;

    // 0x180713f0d: add r8, rdi
    r8 = v10904;

    // 0x180713f10: sub r9, r8
    r9 = t130;

    // 0x180713f13: mov rcx, qword ptr [r13 + 0x198]
    rcx = v9295;

    // 0x180713f24: mov rdi, rcx
    rdi = v11113;

    // 0x180713f27: mov r10, rcx
    r10 = v11113;

    // 0x180713f2a: xor rdi, rax
    rdi = t131;

    // 0x180713f2d: imul rdi, rax
    rdi = t132;

    // 0x180713f31: mov rcx, rdi
    rcx = v11128;

    // 0x180713f34: shr rcx, 0x3c
    rcx = t133;

    // 0x180713f38: mov rdx, rdi
    rdx = v11128;

    // 0x180713f3b: shr rdx, 0x20
    rdx = t134;

    // 0x180713f3f: shr rdx, cl
    rdx = t135;

    // 0x180713f4c: add rsi, r9
    rsi = t136;

    // 0x180713f4f: xor rdx, rdi
    rdx = t137;

    // 0x180713f52: imul rdx, rax
    rdx = t138;

    // 0x180713f60: mov rdi, r10
    rdi = v11119;

    // 0x180713f63: mov r11, r10
    r11 = v11119;

    // 0x180713f66: xor rdi, rax
    rdi = t139;

    // 0x180713f69: imul rdi, rax
    rdi = t140;

    // 0x180713f6d: mov rcx, rdi
    rcx = v11191;

    // 0x180713f70: shr rcx, 0x3c
    rcx = t141;

    // 0x180713f74: mov r9, rdi
    r9 = v11191;

    // 0x180713f77: shr r9, 0x20
    r9 = t142;

    // 0x180713f7b: shr r9, cl
    r9 = t143;

    // 0x180713f7e: xor r9, rdi
    r9 = t144;

    // 0x180713f81: imul r9, rax
    r9 = t145;

    // 0x180713f85: xor r9, rdx
    r9 = t146;

    // 0x180713f92: xor rax, r9
    rax = t147;

    // 0x180713fa6: xor r10, r9
    r10 = t148;

    // 0x180713fa9: imul r10, r9
    r10 = t149;

    // 0x180713fad: mov rcx, r10
    rcx = v11267;

    // 0x180713fb0: shr rcx, 0x3c
    rcx = t150;

    // 0x180713fb4: mov rdi, r10
    rdi = v11267;

    // 0x180713fb7: shr rdi, 0x20
    rdi = t151;

    // 0x180713fbb: shr rdi, cl
    rdi = t152;

    // 0x180713fbe: xor rdi, r10
    rdi = t153;

    // 0x180713fc1: imul rdi, r9
    rdi = t154;

    // 0x180713fc5: xor rdi, rdx
    rdi = t155;

    // 0x180713fd2: mov r10, r11
    r10 = v11182;

    // 0x180713fd5: xor r10, r9
    r10 = t156;

    // 0x180713fd8: imul r10, r9
    r10 = t157;

    // 0x180713fdc: mov rcx, r10
    rcx = v11325;

    // 0x180713fdf: shr rcx, 0x3c
    rcx = t158;

    // 0x180713fe3: mov r11, r10
    r11 = v11325;

    // 0x180713fe6: shr r11, 0x20
    r11 = t159;

    // 0x180713fea: shr r11, cl
    r11 = t160;

    // 0x180713ff7: xor rcx, rdi
    rcx = t161;

    // 0x180713ffa: or rcx, rax
    rcx = t162;

    // 0x180713ffd: xor r11, r10
    r11 = t163;

    // 0x180714000: imul r11, r9
    r11 = t164;

    // 0x180714004: xor r11, rdx
    r11 = t165;

    // 0x180714011: xor rax, r11
    rax = t166;

    // 0x180714014: imul rsi, rbx
    rsi = t167;

    // 0x180714018: or rax, rcx
    rax = t168;

    // 0x180714020: setne al
    rax = t169;

    // 0x180714023: add rsi, r8
    rsi = t170;

    // 0x18071403c: sub r14, rsi
    r14 = t171;

    // 0x18071404a: mov r12, r13
    r12 = v9504;

    // 0x18071405c: lea rcx, [rsi + r14]
    rcx = v11412;

    // 0x18071406a: sub r10, rcx
    r10 = t172;

    // 0x180714071: add rcx, r10
    rcx = v11485;

    // 0x18071407e: sub r15, rcx
    r15 = t173;

    // 0x18071408b: mov r13, qword ptr [rbp - 0x90]
    r13 = v9779;

    // 0x180714092: mov r11, r13
    r11 = v11521;

    // 0x180714095: xor r11, rdi
    r11 = v11519;

    // 0x18071409c: mov rcx, r11
    rcx = v11532;

    // 0x1807140a3: mov r9, r11
    r9 = v11532;

    // 0x1807140ba: mov rbx, r13
    rbx = v11521;

    // 0x1807140bd: mov rdx, r13
    rdx = v11521;

    // 0x1807140c0: xor rbx, r11
    rbx = v11568;

    // 0x1807140c7: mov rcx, rbx
    rcx = v11581;

    // 0x1807140ce: mov r13, rbx
    r13 = v11581;

    // 0x1807140ed: mov rax, qword ptr [rbp - 0x10]
    rax = v9506;

    // 0x1807140f1: mov r8, qword ptr [rbp - 0x40]
    r8 = v9623;

    // 0x180714139: mov rdi, rdx
    rdi = v11572;

    // 0x18071413c: mov r9, rdx
    r9 = v11572;

    // 0x18071413f: xor r9, rax
    r9 = v11712;

    // 0x180714146: mov rcx, r9
    rcx = v11725;

    // 0x18071414d: mov rdx, r12
    rdx = v11456;

    // 0x180714150: mov r12, r9
    r12 = v11725;

    // 0x180714164: mov rcx, qword ptr [rdx]
    rcx = v8634;

    // 0x18071416e: mov rcx, qword ptr [rdx + 8]
    rcx = v8133;

    // 0x180714179: mov rcx, qword ptr [rdx + 0x38]
    rcx = v8240;

    // 0x180714184: mov rcx, qword ptr [rdx + 0x78]
    rcx = v8409;

    // 0x18071418c: mov rcx, qword ptr [rdx + 0x80]
    rcx = v8519;

    // 0x18071419a: mov ecx, dword ptr [rdx + 0xa0]
    rcx = t174;

    // 0x1807141a7: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v9099;

    // 0x1807141b5: mov rcx, qword ptr [rdx + 0x138]
    rcx = v2053;

    // 0x1807141df: mov rcx, qword ptr [rdx + 0x1a0]
    rcx = v9314;

    // 0x1807141f4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9697;

    // 0x1807141fc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10770;

    // 0x180714200: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10142;

    // 0x180714208: mov rbx, rcx
    rbx = v11913;

    // 0x180714234: mov rax, rdi
    rax = v11714;

    // 0x180714237: xor rax, rdx
    rax = v11987;

    // 0x18071423e: mov rcx, rax
    rcx = v11998;

    // 0x180714245: mov r9, rax
    r9 = v11998;

    // 0x18071424f: mov rcx, rbx
    rcx = v11951;

    // 0x180714252: mov r11, qword ptr [rbp - 0x20]
    r11 = v10787;

    // 0x180714256: mov r11, qword ptr [r11 + rbx]
    r11 = v11938;

    // 0x180714261: mov r11, qword ptr [rbp - 0x30]
    r11 = v10804;

    // 0x180714265: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10256;

    // 0x180714274: mov rax, qword ptr [rbp - 0xb8]
    rax = v11699;

    // 0x1807142a7: xor rdi, r8
    rdi = v12123;

    // 0x1807142ae: mov rcx, rdi
    rcx = v12132;

    // 0x1807142b5: mov r9, rdi
    r9 = v12132;

    // 0x1807142c9: mov r11, qword ptr [rbp - 0x48]
    r11 = v10395;

    // 0x1807142df: sub r9, rsi
    r9 = t175;

    // 0x1807142e2: sub r9, r14
    r9 = v12196;

    // 0x1807142e5: sub r9, r10
    r9 = v12204;

    // 0x1807142e8: sub r9, r15
    r9 = v12212;

    // 0x1807142f5: add rax, r9
    rax = t176;

    // 0x1807142f8: add rsi, qword ptr [rbp - 0xc0]
    rsi = t177;

    // 0x1807142ff: add rsi, r14
    rsi = v12238;

    // 0x180714302: add rsi, r10
    rsi = v12246;

    // 0x180714305: add rsi, r15
    rsi = v12254;

    // 0x180714312: add rcx, rsi
    rcx = t178;

    // 0x18071431e: mov rdi, rdx
    rdi = v12282;

    // 0x180714321: add rcx, rax
    rcx = v12272;

    // 0x180714332: mov r8, qword ptr [rbp - 0x10]
    r8 = v9506;

    // 0x180714339: mov rax, qword ptr [rbp - 0xe0]
    rax = v11782;

    // 0x180714340: sub rax, rcx
    rax = t179;

    // 0x18071434d: add rdx, rax
    rdx = t180;

    // 0x18071435b: or r9, qword ptr [rbp - 0x60]
    r9 = v9593;

    // 0x180714379: or rax, rdi
    rax = v12382;

    // 0x18071437c: mov rbx, rdi
    rbx = v12293;

    // 0x180714383: imul rdx, rax
    rdx = v12337;

    // 0x180714387: mov rdi, rax
    rdi = v12400;

    // 0x18071438e: add rsi, rdx
    rsi = t181;

    // 0x1807143a2: mov rdx, qword ptr [rbp - 0x118]
    rdx = v9548;

    // 0x1807143a9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11795;

    // 0x1807143b0: sub rcx, rdx
    rcx = t182;

    // 0x1807143b3: sub rcx, rax
    rcx = t183;

    // 0x1807143b6: mov rsi, rcx
    rsi = v12477;

    // 0x1807143c3: add rcx, rsi
    rcx = t184;

    // 0x1807143d6: imul rcx, rdi
    rcx = v12489;

    // 0x1807143da: add rsi, rcx
    rsi = t185;

    // 0x1807143e1: mov r15, qword ptr [rbp - 0x18]
    r15 = v11808;

    // 0x1807143e5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11835;

    // 0x1807143ec: sub r15, rcx
    r15 = t186;

    // 0x1807143ef: mov rax, qword ptr [rbp - 0x88]
    rax = v10065;

    // 0x1807143fa: add rcx, rax
    rcx = v12540;

    // 0x1807143fd: mov rsi, r11
    rsi = v12165;

    // 0x180714400: sub rsi, rcx
    rsi = t187;

    // 0x180714403: imul rsi, qword ptr [rbp - 0xc8]
    rsi = v12566;

    // 0x18071440b: add rax, rsi
    rax = v12574;

    // 0x18071440e: sub r15, rax
    r15 = t188;

    // 0x18071442e: mov r8, rax
    r8 = v12612;

    // 0x180714431: mov rax, rdx
    rax = v12465;

    // 0x180714434: sub rax, rcx
    rax = t189;

    // 0x180714437: add rax, rdi
    rax = t190;

    // 0x18071443a: add rcx, rsi
    rcx = t191;

    // 0x18071443d: sub rax, rsi
    rax = t192;

    // 0x180714440: mov r11, qword ptr [rbp - 0x98]
    r11 = v11059;

    // 0x180714447: mov rsi, r11
    rsi = v12656;

    // 0x18071444a: mov r14, qword ptr [rbp - 0xa8]
    r14 = v11472;

    // 0x180714451: or rsi, r14
    rsi = v12658;

    // 0x180714454: mov r10, qword ptr [rbp - 0xa0]
    r10 = v11422;

    // 0x18071445b: or rsi, r10
    rsi = v12662;

    // 0x18071445e: imul rsi, r15
    rsi = t193;

    // 0x180714462: sub rax, rsi
    rax = t194;

    // 0x18071446f: add rdi, rax
    rdi = t195;

    // 0x180714472: add rcx, rsi
    rcx = t196;

    // 0x180714475: mov rax, r15
    rax = v12586;

    // 0x180714478: sub rax, rsi
    rax = t197;

    // 0x180714480: add rcx, rdi
    rcx = v12700;

    // 0x180714483: sub rax, rdi
    rax = v12710;

    // 0x18071448a: add rax, rcx
    rax = v12722;

    // 0x180714491: mov rax, qword ptr [rbp - 0xf8]
    rax = v11821;

    // 0x180714498: mov rdi, rax
    rdi = v12761;

    // 0x18071449b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v11900;

    // 0x1807144a2: sub rax, rcx
    rax = t198;

    // 0x1807144ad: add rax, rcx
    rax = v12765;

    // 0x1807144be: mov rax, r8
    rax = v12620;

    // 0x1807144c5: sub rdi, r8
    rdi = t199;

    // 0x1807144d2: add rdi, r8
    rdi = t200;

    // 0x1807144d5: or r9, r11
    r9 = v12656;

    // 0x1807144d8: imul r9, rdi
    r9 = t201;

    // 0x1807144dc: add rax, r9
    rax = t202;

    // 0x1807144df: sub r8, rax
    r8 = t203;

    // 0x1807144e2: add rdx, r8
    rdx = t204;

    // 0x1807144e9: add r9, rdx
    r9 = v12831;

    // 0x1807144ec: sub rdi, r9
    rdi = t205;

    // 0x1807144ef: mov r12, rdi
    r12 = v12871;

    // 0x1807144fb: mov r10, qword ptr [rbp - 0x100]
    r10 = v12031;

    // 0x18071452d: mov r14, r10
    r14 = v12887;

    // 0x18071453a: mov rbx, r10
    rbx = v12887;

    // 0x180714570: mov rsi, r10
    rsi = v12887;

    // 0x1807145ba: sub r8, rdx
    r8 = v12843;

    // 0x1807145bd: sub r8, r12
    r8 = v13193;

    // 0x1807145c0: add r8, rcx
    r8 = t206;

    // 0x1807145c3: add r9, qword ptr [rbp - 0x10]
    r9 = t207;

    // 0x1807145c7: sub rdi, r12
    rdi = v12871;

    // 0x1807145ca: add r9, r12
    r9 = v13217;

    // 0x1807145cd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11654;

    // 0x1807145d5: sub rdi, r8
    rdi = v13225;

    // 0x1807145d8: add r9, r8
    r9 = v13233;

    // 0x1807145e5: add rax, r9
    rax = t208;

    // 0x1807145e8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12293;

    // 0x1807145f0: add rax, rdi
    rax = v13265;

    // 0x1807145f7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10699;

    // 0x1807145fb: add rdi, qword ptr [rbp - 0x128]
    rdi = t209;

    // 0x180714602: mov rax, qword ptr [rbp - 0x158]
    rax = v9640;

    // 0x180714609: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10720;

    // 0x18071460d: sub rcx, rax
    rcx = t210;

    // 0x180714610: sub rdi, rax
    rdi = t211;

    // 0x180714613: mov rax, qword ptr [rbp - 0x48]
    rax = v12400;

    // 0x180714617: imul rcx, rax
    rcx = v13312;

    // 0x18071461b: imul rdi, rax
    rdi = v13320;

    // 0x18071461f: mov rax, qword ptr [rbp - 0x160]
    rax = v9668;

    // 0x180714626: add rcx, rax
    rcx = t212;

    // 0x18071462d: add rdi, rax
    rdi = t213;

    // 0x180714634: mov rax, rsi
    rax = v13273;

    // 0x180714637: or rax, rdx
    rax = v13241;

    // 0x180714644: mov rcx, qword ptr [rbp - 0x110]
    rcx = v11861;

    // 0x18071464b: imul rbx, rcx
    rbx = t214;

    // 0x180714653: add rbx, rcx
    rbx = v13389;

    // 0x180714656: mov r12, qword ptr [rbp - 0x90]
    r12 = v9779;

    // 0x18071465d: mov rcx, r12
    rcx = v13407;

    // 0x18071468c: mov r9, qword ptr [rbp - 0x120]
    r9 = v11848;

    // 0x180714693: mov rsi, r9
    rsi = v13487;

    // 0x1807146da: mov rdi, r9
    rdi = v13487;

    // 0x180714712: or rcx, rax
    rcx = v13697;

    // 0x180714730: mov rax, rcx
    rax = v13720;

    // 0x180714736: mov rdi, rax
    rdi = v13731;

    // 0x180714739: mov r8, rdx
    r8 = v13732;

    // 0x18071474f: mov rax, rsi
    rax = v13713;

    // 0x180714784: mov rdx, rax
    rdx = v13769;

    // 0x180714790: mov r8, rax
    r8 = v13769;

    // 0x1807147b1: mov rcx, qword ptr [rbp - 0x150]
    rcx = v10819;

    // 0x1807147bf: mov r11, qword ptr [rbp - 0x50]
    r11 = v12165;

    // 0x1807147dd: mov rdi, rax
    rdi = v13769;

    // 0x18071481f: mov r10, qword ptr [rbp - 0x130]
    r10 = v11738;

    // 0x180714826: mov r14, qword ptr [rbp - 0x68]
    r14 = v12295;

    // 0x18071482d: mov rax, qword ptr [rbp - 0x60]
    rax = v12437;

    // 0x180714835: mov rax, qword ptr [rbp - 0x58]
    rax = v12519;

    // 0x18071483d: mov rax, qword ptr [rbp - 0x18]
    rax = v12742;

    // 0x180714845: mov rax, qword ptr [rbp - 0x10]
    rax = v13279;

    // 0x180714850: mov rax, qword ptr [rbp - 0x80]
    rax = v13340;

    // 0x18071485b: mov rax, qword ptr [rbp - 0x78]
    rax = v13359;

    // 0x180714881: mov r9, qword ptr [rbp - 0x98]
    r9 = v11059;

    // 0x180714888: mov rdx, r9
    rdx = v14249;

    // 0x18071488b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10876;

    // 0x180714892: or rdx, rdi
    rdx = t215;

    // 0x1807148a6: imul rax, rdx
    rax = t216;

    // 0x1807148aa: add rax, rcx
    rax = t217;

    // 0x1807148ad: mov rsi, r12
    rsi = v13407;

    // 0x1807148b0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v11119;

    // 0x1807148b7: sub rsi, rcx
    rsi = t218;

    // 0x1807148c2: add rsi, rcx
    rsi = v14290;

    // 0x1807148cf: imul rcx, rsi
    rcx = t219;

    // 0x1807148dd: imul rdx, rsi
    rdx = t220;

    // 0x1807148e1: sub rcx, rax
    rcx = t221;

    // 0x1807148e4: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v11422;

    // 0x1807148ef: sub rdx, rax
    rdx = t222;

    // 0x1807148f2: sub r11, rax
    r11 = t223;

    // 0x1807148f5: mov rsi, r12
    rsi = v13407;

    // 0x1807148f8: sub rsi, rax
    rsi = t223;

    // 0x1807148fb: add rax, rcx
    rax = v14280;

    // 0x1807148fe: sub rdx, rcx
    rdx = v14338;

    // 0x180714901: sub r11, rcx
    r11 = v14346;

    // 0x180714904: mov r8, r11
    r8 = v14380;

    // 0x180714907: sub rsi, rcx
    rsi = v14356;

    // 0x18071490a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11472;

    // 0x180714915: add rax, rdx
    rax = v14364;

    // 0x180714918: mov rcx, r8
    rcx = v14388;

    // 0x18071491b: sub rcx, rdx
    rcx = v14412;

    // 0x18071491e: sub rsi, rdx
    rsi = v14390;

    // 0x180714921: mov r12, qword ptr [rbp - 0x28]
    r12 = v11654;

    // 0x180714929: add rax, rcx
    rax = v14404;

    // 0x18071492c: sub rsi, rcx
    rsi = v14422;

    // 0x18071492f: mov r15, qword ptr [rbp - 0x20]
    r15 = v12293;

    // 0x180714937: add rsi, rax
    rsi = v14436;

    // 0x18071493a: mov r8, qword ptr [rbp - 0x138]
    r8 = v11887;

    // 0x180714952: mov rdx, qword ptr [rbp - 0x140]
    rdx = v11874;

    // 0x18071496c: mov r8, rdx
    r8 = v14498;

    // 0x180714982: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11699;

    // 0x18071498b: or rdx, qword ptr [rbp - 0x70]
    rdx = v12382;

    // 0x18071498f: imul r8, rdx
    r8 = v14506;

    // 0x180714993: imul rdx, rcx
    rdx = v14490;

    // 0x1807149b3: mov rdx, qword ptr [rbp - 0x168]
    rdx = v10492;

    // 0x1807149ba: mov r8, qword ptr [rbp - 0xc0]
    r8 = v11769;

    // 0x1807149c1: lea rax, [r8 + rdx]
    rax = t224;

    // 0x1807149cf: sub rcx, rax
    rcx = t225;

    // 0x1807149d6: add rdx, rcx
    rdx = v14599;

    // 0x1807149d9: mov rsi, rdx
    rsi = v14619;

    // 0x1807149e9: add rcx, rax
    rcx = v14603;

    // 0x1807149f6: add rax, rcx
    rax = t226;

    // 0x1807149fd: add rax, rdx
    rax = v14649;

    // 0x180714a11: add rax, r8
    rax = t227;

    // 0x180714a37: add rax, rcx
    rax = v14707;

    // 0x180714a3a: imul rax, rdi
    rax = v14709;

    // 0x180714a4e: imul rdx, r9
    rdx = t228;

    // 0x180714a52: sub rcx, rdx
    rcx = t229;

    // 0x180714a5f: add rsi, rcx
    rsi = t230;

    // 0x180714a66: sub rcx, rsi
    rcx = v14743;

    // 0x180714a73: add rdi, rcx
    rdi = t231;

    // 0x180714a7a: sub rcx, rdi
    rcx = v14765;

    // 0x180714a87: add r8, rcx
    r8 = t232;

    // 0x180714a8e: sub rcx, r8
    rcx = v14787;

    // 0x180714a9b: add r9, rcx
    r9 = t233;

    // 0x180714aa9: add rax, rdx
    rax = t234;

    // 0x180714aac: add rax, rsi
    rax = v14839;

    // 0x180714aaf: add rax, rdi
    rax = v14847;

    // 0x180714ab2: add rax, r8
    rax = v14855;

    // 0x180714ab5: add rax, r9
    rax = v14863;

    // 0x180714ac2: add rcx, rax
    rcx = t235;

    // 0x180714ac5: add rcx, r14
    rcx = t236;

    // 0x180714ac8: mov r12, r10
    r12 = v14100;

    // 0x180714ad2: pop rbp
    rbp = v9477;

    // 0x1803c22d7: mov rsp, r12
    rsp = v14897;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14115;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14128;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14141;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14154;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14167;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8576;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9099;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14180;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13399;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14458;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9190;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9252;

    // 0x1802059a4: mov rdi, rcx
    rdi = v14939;

    // 0x1802059b1: mov r12, rcx
    r12 = v14939;

    // 0x1802059b4: imul r12, rax
    r12 = t237;

    // 0x1802059b8: mov r8, r12
    r8 = v15113;

    // 0x1802059bb: shr r8, 0x20
    r8 = t238;

    // 0x1802059bf: mov rcx, r12
    rcx = v15113;

    // 0x1802059c2: shr rcx, 0x3c
    rcx = t239;

    // 0x1802059c6: shr r8, cl
    r8 = t240;

    // 0x180205b52: pop rbx
    rbx = v14959;

    // 0x180205b53: pop rbp
    rbp = v14981;

    // 0x180205b54: pop rdi
    rdi = v14925;

    // 0x180205b55: pop rsi
    rsi = v14967;

    // 0x180205b56: pop r12
    r12 = v14961;

    // 0x180205b58: pop r13
    r13 = v14971;

    // 0x180205b5a: pop r14
    r14 = v14951;

    // 0x180205b5c: pop r15
    r15 = v14947;

    // 0x180390143: pop rax
    rax = v15109;

    // 0x18039025e: pop rbx
    rbx = v15161;

    // 0x18039025f: pop rax
    rax = v15250;

    // 0x1803901b4: pop rax
    rax = v15377;

    // 0x18017264b: mov rax, qword ptr [r12]
    rax = v15804;

    // 0x18078faf8: mov rbp, rsp
    rbp = v15936;

    // 0x18078fb02: mov r9, qword ptr [r12 + 0xc0]
    r9 = v15525;

    // 0x18078fb0a: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v15897;

    // 0x18078fb6d: mov rdx, rcx
    rdx = v16051;

    // 0x18078fb70: imul rdx, rsi
    rdx = v16059;

    // 0x18078fbb9: imul r8, r13
    r8 = v16125;

    // 0x18078fbcd: mov r11, qword ptr [r12 + 0x170]
    r11 = v15538;

    // 0x18078fbf0: add rax, rcx
    rax = v16205;

    // 0x18078fbfd: mov rdx, r11
    rdx = v16154;

    // 0x18078fc07: mov rcx, rdx
    rcx = v16232;

    // 0x18078fc0e: mov rdi, rdx
    rdi = v16232;

    // 0x18078fc25: mov r10, r11
    r10 = v16154;

    // 0x18078fc2f: mov rcx, r10
    rcx = v16279;

    // 0x18078fc36: mov rdx, r10
    rdx = v16279;

    // 0x18078fc58: mov r10, r11
    r10 = v16154;

    // 0x18078fc5b: mov r15, r11
    r15 = v16154;

    // 0x18078fc65: mov rcx, r10
    rcx = v16343;

    // 0x18078fc6c: mov r11, r10
    r11 = v16343;

    // 0x18078fca4: mov r10, r15
    r10 = v16334;

    // 0x18078fcb5: mov rcx, r10
    rcx = v16431;

    // 0x18078fcbc: mov r11, r10
    r11 = v16431;

    // 0x18078fccd: mov rcx, qword ptr [r12 + 0x50]
    rcx = v15361;

    // 0x18078fce4: add rdi, qword ptr [r12 + 0xa0]
    rdi = t241;

    // 0x18078fd16: mov r9, r15
    r9 = v16334;

    // 0x18078fd20: mov rcx, r9
    rcx = v16552;

    // 0x18078fd27: mov r10, r9
    r10 = v16552;

    // 0x18078fd52: mov r8, rcx
    r8 = v16613;

    // 0x18078fd59: mov rcx, qword ptr [r12 + 0x190]
    rcx = v14985;

    // 0x18078fd6b: mov r9, rcx
    r9 = v16633;

    // 0x18078fd6e: mov r15, rcx
    r15 = v16633;

    // 0x18078fd71: xor r9, rdi
    r9 = v16635;

    // 0x18078fd78: mov rcx, r9
    rcx = v16648;

    // 0x18078fd7f: mov rdx, r9
    rdx = v16648;

    // 0x18078fd96: mov r11, r15
    r11 = v16639;

    // 0x18078fd99: xor r11, r10
    r11 = v16684;

    // 0x18078fda0: mov rcx, r11
    rcx = v16695;

    // 0x18078fda7: mov r9, r11
    r9 = v16695;

    // 0x18078fdae: shr r9, cl
    r9 = v16710;

    // 0x18078fdc9: mov r10, r15
    r10 = v16639;

    // 0x18078fdcc: xor r10, rdi
    r10 = v16746;

    // 0x18078fdd3: mov rcx, r10
    rcx = v16757;

    // 0x18078fdda: mov r11, r10
    r11 = v16757;

    // 0x18078fe1c: sub r10, rbx
    r10 = v16835;

    // 0x18078fe27: imul r10, r8
    r10 = v16837;

    // 0x18078fe3c: mov r11, r15
    r11 = v16639;

    // 0x18078fe3f: mov r8, r15
    r8 = v16639;

    // 0x18078fe49: xor r11, r9
    r11 = v16871;

    // 0x18078fe50: mov rcx, r11
    rcx = v16895;

    // 0x18078fe57: mov r15, r11
    r15 = v16895;

    // 0x18078fe7d: mov rcx, qword ptr [r12]
    rcx = v15837;

    // 0x18078fe85: mov rcx, qword ptr [r12 + 8]
    rcx = v15167;

    // 0x18078fe8e: mov rcx, qword ptr [r12 + 0x78]
    rcx = v15128;

    // 0x18078fe9a: mov rcx, qword ptr [r12 + 0x80]
    rcx = v14941;

    // 0x18078fea9: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v15173;

    // 0x18078feb8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v15170;

    // 0x18078fec7: mov rcx, qword ptr [r12 + 0x178]
    rcx = v15164;

    // 0x18078fed3: mov rcx, qword ptr [r12 + 0x198]
    rcx = v15856;

    // 0x18078fee2: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v15869;

    // 0x18078ff0f: mov r9, rsi
    r9 = v17100;

    // 0x18078ff1c: mov rsi, r8
    rsi = v16875;

    // 0x18078ff1f: xor rsi, rax
    rsi = v17104;

    // 0x18078ff26: mov rcx, rsi
    rcx = v17115;

    // 0x18078ff2d: mov r8, rsi
    r8 = v17115;

    // 0x18078ff56: add r10, rbx
    r10 = v16858;

    // 0x18078ff59: mov rax, r8
    rax = v17175;

    // 0x18078ff70: add r11, r10
    r11 = v17193;

    // 0x18078ff7d: mov r8, r15
    r8 = v17098;

    // 0x18078ff80: xor r8, rdi
    r8 = v17233;

    // 0x18078ff87: mov rcx, r8
    rcx = v17244;

    // 0x18078ff8e: mov rdx, r8
    rdx = v17244;

    // 0x18078ffa2: mov r10, r15
    r10 = v17098;

    // 0x18078ffa5: xor r10, r9
    r10 = v17273;

    // 0x18078ffac: mov rcx, r10
    rcx = v17284;

    // 0x18078ffb3: mov rax, r10
    rax = v17284;

    // 0x18078ffdb: mov r8, rcx
    r8 = v17344;

    // 0x18078ffec: mov rdi, r15
    rdi = v17098;

    // 0x18078ffef: xor rdi, rdx
    rdi = v17364;

    // 0x18078fff6: mov rcx, rdi
    rcx = v17375;

    // 0x18078fffd: mov r9, rdi
    r9 = v17375;

    // 0x18079004c: imul r14, rcx
    r14 = v17477;

    // 0x180790050: mov rcx, r8
    rcx = v17351;

    // 0x180790066: mov r9, r15
    r9 = v17098;

    // 0x180790069: mov r8, r15
    r8 = v17098;

    // 0x180790070: xor r9, rdi
    r9 = v17520;

    // 0x180790077: mov rcx, r9
    rcx = v17544;

    // 0x18079007e: mov rbx, r9
    rbx = v17544;

    // 0x1807900b6: mov rdx, r8
    rdx = v17524;

    // 0x1807900c3: xor rdx, rsi
    rdx = v17626;

    // 0x1807900ca: mov rcx, rdx
    rcx = v17635;

    // 0x1807900d1: mov r9, rdx
    r9 = v17635;

    // 0x180790102: mov r8, qword ptr [rbp - 0x10]
    r8 = v17044;

    // 0x180790106: mov r9, r8
    r9 = v17710;

    // 0x180790109: xor r9, rdi
    r9 = t242;

    // 0x18079010c: imul r9, rdi
    r9 = t243;

    // 0x180790110: mov rcx, r9
    rcx = v17721;

    // 0x180790113: shr rcx, 0x3c
    rcx = t244;

    // 0x180790117: mov rbx, r9
    rbx = v17721;

    // 0x18079011a: shr rbx, 0x20
    rbx = t245;

    // 0x18079011e: shr rbx, cl
    rbx = t246;

    // 0x180790121: xor rbx, r9
    rbx = t247;

    // 0x18079012e: mov rax, r8
    rax = v17710;

    // 0x180790131: xor rax, rdx
    rax = t248;

    // 0x180790134: imul rax, rdx
    rax = t249;

    // 0x180790138: mov rcx, rax
    rcx = v17768;

    // 0x18079013b: shr rcx, 0x3c
    rcx = t250;

    // 0x18079013f: mov r9, rax
    r9 = v17768;

    // 0x180790142: shr r9, 0x20
    r9 = t251;

    // 0x180790146: shr r9, cl
    r9 = t252;

    // 0x180790149: imul rbx, rdi
    rbx = t253;

    // 0x18079014d: xor r9, rax
    r9 = t254;

    // 0x180790150: imul r9, rdx
    r9 = t255;

    // 0x180790154: xor r9, rbx
    r9 = t256;

    // 0x180790161: mov rdx, r8
    rdx = v17710;

    // 0x180790164: xor rdx, rax
    rdx = t257;

    // 0x180790167: imul rdx, rax
    rdx = t258;

    // 0x18079016b: mov rcx, rdx
    rcx = v17830;

    // 0x18079016e: shr rcx, 0x3c
    rcx = t259;

    // 0x180790172: mov rdi, rdx
    rdi = v17830;

    // 0x180790175: shr rdi, 0x20
    rdi = t260;

    // 0x180790179: shr rdi, cl
    rdi = t261;

    // 0x180790186: xor rcx, r9
    rcx = t262;

    // 0x180790189: xor rdi, rdx
    rdi = t263;

    // 0x18079018c: imul rdi, rax
    rdi = t264;

    // 0x180790190: xor rdi, rbx
    rdi = t265;

    // 0x18079019d: xor rdx, rdi
    rdx = t266;

    // 0x1807901a4: mov rax, qword ptr [rbp - 0x38]
    rax = v16156;

    // 0x1807901ae: lea r9, [r14 + r10]
    r9 = v17498;

    // 0x1807901ce: or rdx, rcx
    rdx = t267;

    // 0x1807901d1: sete dl
    rdx = t268;

    // 0x1807901d4: and dl, al
    rdx = t269;

    // 0x1807901e0: mov rax, r8
    rax = v17710;

    // 0x1807901e3: xor rax, rdi
    rax = t270;

    // 0x1807901e6: imul rax, rdi
    rax = t271;

    // 0x1807901ea: mov rcx, rax
    rcx = v17974;

    // 0x1807901ed: shr rcx, 0x3c
    rcx = t272;

    // 0x1807901f1: mov r13, rax
    r13 = v17974;

    // 0x1807901f4: shr r13, 0x20
    r13 = t273;

    // 0x1807901f8: shr r13, cl
    r13 = t274;

    // 0x1807901fb: xor r13, rax
    r13 = t275;

    // 0x1807901fe: imul r13, rdi
    r13 = t276;

    // 0x180790202: xor r13, rbx
    r13 = t277;

    // 0x180790217: sete cl
    rcx = t278;

    // 0x18079021f: mov r13, rcx
    r13 = v18037;

    // 0x18079022c: xor r8, rax
    r8 = t279;

    // 0x18079022f: imul r8, rax
    r8 = t280;

    // 0x180790233: mov rcx, r8
    rcx = v18055;

    // 0x180790236: shr rcx, 0x3c
    rcx = t281;

    // 0x18079023a: mov rdi, r8
    rdi = v18055;

    // 0x18079023d: shr rdi, 0x20
    rdi = t282;

    // 0x180790241: shr rdi, cl
    rdi = t283;

    // 0x180790244: xor rdi, r8
    rdi = t284;

    // 0x180790247: imul rdi, rax
    rdi = t285;

    // 0x18079024b: xor rdi, rbx
    rdi = t286;

    // 0x18079024e: sub rdi, r11
    rdi = t287;

    // 0x180790251: sub rdi, r14
    rdi = t288;

    // 0x180790254: sub rdi, r10
    rdi = v18110;

    // 0x180790257: sub rdi, rsi
    rdi = v18118;

    // 0x180790264: add rax, rdi
    rax = t289;

    // 0x18079026b: add r9, rsi
    r9 = v18144;

    // 0x180790283: add rcx, rax
    rcx = v18162;

    // 0x180790286: mov rsi, rcx
    rsi = v18185;

    // 0x180790291: mov r11, qword ptr [rbp - 0x20]
    r11 = v16979;

    // 0x180790295: mov rbx, qword ptr [rbp - 0x70]
    rbx = v17098;

    // 0x180790299: sub r11, rbx
    r11 = v18213;

    // 0x18079029c: mov r10, r12
    r10 = v15800;

    // 0x18079029f: mov r9, qword ptr [rbp - 0x50]
    r9 = v17930;

    // 0x1807902a3: or r13, r9
    r13 = v18227;

    // 0x1807902b7: mov dl, byte ptr [rbp - 0x40]
    rdx = t269;

    // 0x1807902c7: mov r8, qword ptr [rbp - 0x30]
    r8 = v16613;

    // 0x1807902ce: mov rdi, qword ptr [rbp - 0x28]
    rdi = v16845;

    // 0x1807902d4: mov r12, qword ptr [rbp - 0x88]
    r12 = v17146;

    // 0x1807902e3: or rcx, r13
    rcx = v18229;

    // 0x1807902ea: mov r11, r10
    r11 = v18225;

    // 0x1807902f0: add rcx, rbx
    rcx = v18215;

    // 0x1807902f7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v16992;

    // 0x1807902fe: sub rcx, rbx
    rcx = v18375;

    // 0x180790301: or rax, r13
    rax = v18229;

    // 0x180790308: add rax, rbx
    rax = v18215;

    // 0x18079030f: mov rax, qword ptr [rbp - 0x48]
    rax = v17083;

    // 0x18079031d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v17005;

    // 0x180790324: mov rdx, rcx
    rdx = v18442;

    // 0x180790327: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v17070;

    // 0x18079032e: sub rcx, rsi
    rcx = t290;

    // 0x180790335: add rcx, rsi
    rcx = v18446;

    // 0x180790346: mov rsi, rdi
    rsi = v18305;

    // 0x180790349: mov rax, rdi
    rax = v18305;

    // 0x18079034c: or rsi, r9
    rsi = v18474;

    // 0x18079034f: or rsi, r8
    rsi = v18478;

    // 0x180790352: mov rcx, r8
    rcx = v18301;

    // 0x180790371: mov r9, qword ptr [rbp - 0x10]
    r9 = v17044;

    // 0x180790375: sub rdx, r9
    rdx = t291;

    // 0x18079037c: add r9, rcx
    r9 = v18506;

    // 0x18079037f: sub r10, r9
    r10 = t292;

    // 0x180790382: imul r10, rax
    r10 = v18528;

    // 0x180790386: add rcx, r10
    rcx = v18536;

    // 0x180790389: sub rdx, rcx
    rdx = t293;

    // 0x180790396: add rcx, rdi
    rcx = v18556;

    // 0x180790399: imul rcx, rax
    rcx = v18558;

    // 0x1807903b9: sub rdi, rax
    rdi = v18581;

    // 0x1807903c9: mov rax, qword ptr [rbp - 0xb0]
    rax = v17485;

    // 0x1807903d0: imul rcx, rax
    rcx = v18624;

    // 0x1807903e8: mov r15, qword ptr [rbp - 0x90]
    r15 = v17606;

    // 0x1807903f7: or r15, rax
    r15 = v18632;

    // 0x180790404: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15960;

    // 0x18079040b: mov rax, qword ptr [rbp - 0xf0]
    rax = v15958;

    // 0x180790412: sub rax, r9
    rax = t294;

    // 0x180790415: add rax, r14
    rax = t295;

    // 0x180790418: lea r14, [r9 + r10]
    r14 = t296;

    // 0x18079041c: sub rax, r10
    rax = t297;

    // 0x18079041f: mov r10, rdx
    r10 = v18548;

    // 0x180790426: sub rax, r10
    rax = v18722;

    // 0x180790433: add r13, rax
    r13 = t298;

    // 0x180790436: add r14, r10
    r14 = v18720;

    // 0x180790439: sub rdx, r10
    rdx = v18548;

    // 0x18079043c: imul r13, r15
    r13 = v18746;

    // 0x180790440: add r14, r13
    r14 = t299;

    // 0x180790443: sub rdx, r13
    rdx = t300;

    // 0x180790446: mov r9, qword ptr [rbp - 0x18]
    r9 = v18229;

    // 0x18079044e: add rdx, r14
    rdx = v18774;

    // 0x180790462: add rax, qword ptr [rbp - 0xe0]
    rax = t301;

    // 0x180790469: mov r13, qword ptr [rbp - 0xf8]
    r13 = v15988;

    // 0x180790470: or r13, qword ptr [rbp - 0x20]
    r13 = v18251;

    // 0x180790490: or r13, r15
    r13 = v18684;

    // 0x180790493: mov rdx, r9
    rdx = v18790;

    // 0x180790496: or rdx, r12
    rdx = v18314;

    // 0x180790499: or rdx, r13
    rdx = v18850;

    // 0x18079049c: mov rbx, r13
    rbx = v18850;

    // 0x18079049f: imul rax, rdx
    rax = v18817;

    // 0x1807904a3: mov r13, rdx
    r13 = v18866;

    // 0x1807904a6: add r14, rax
    r14 = t302;

    // 0x1807904b0: mov r14, r11
    r14 = v18343;

    // 0x1807904b3: mov r11, qword ptr [rbp - 0x80]
    r11 = v18044;

    // 0x1807904b7: or rsi, r11
    rsi = v18485;

    // 0x1807904ba: or rsi, r12
    rsi = v18904;

    // 0x1807904bd: mov r9, r12
    r9 = v18314;

    // 0x1807904c3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v16334;

    // 0x1807904cc: mov r10, qword ptr [rbp - 0xb8]
    r10 = v17018;

    // 0x1807904d6: imul rsi, r10
    rsi = v18933;

    // 0x1807904dd: mov r12, r14
    r12 = v18900;

    // 0x1807904f4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v17031;

    // 0x1807904fb: sub r10, rax
    r10 = t303;

    // 0x180790508: add rsi, r10
    rsi = t304;

    // 0x180790518: imul rsi, r13
    rsi = v18987;

    // 0x18079051c: add r10, rsi
    r10 = t305;

    // 0x180790526: mov rax, rdx
    rax = v18927;

    // 0x180790529: mov r15, qword ptr [rbp - 0xc8]
    r15 = v17057;

    // 0x180790542: mov r10, r15
    r10 = v19030;

    // 0x18079054d: add rsi, r10
    rsi = v19048;

    // 0x180790565: add rax, r15
    rax = v19030;

    // 0x180790576: mov rax, rbx
    rax = v18873;

    // 0x180790579: mov rcx, r9
    rcx = v18918;

    // 0x18079057c: or rax, r9
    rax = v19094;

    // 0x18079057f: imul rax, r14
    rax = v19070;

    // 0x18079058c: mov r9, qword ptr [rbp - 0x50]
    r9 = v17930;

    // 0x180790594: sub r14, r10
    r14 = v19117;

    // 0x180790597: add rsi, r10
    rsi = v19125;

    // 0x18079059e: add rsi, r14
    rsi = v19147;

    // 0x1807905b3: imul rax, r13
    rax = v19178;

    // 0x1807905d4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v16966;

    // 0x1807905f6: sub rsi, rax
    rsi = v19233;

    // 0x1807905f9: add rax, rdx
    rax = v19209;

    // 0x18079060d: add r10, rsi
    r10 = v19253;

    // 0x180790634: mov rcx, qword ptr [rbp - 0x28]
    rcx = v18669;

    // 0x180790638: sub rdi, rcx
    rdi = v18649;

    // 0x18079064c: sub rdi, rax
    rdi = v19315;

    // 0x180790660: add r8, qword ptr [rbp - 0x68]
    r8 = v16471;

    // 0x180790668: add r8, qword ptr [rbp - 0x40]
    r8 = v19367;

    // 0x180790670: add r8, rcx
    r8 = v19383;

    // 0x180790673: add r8, rax
    r8 = v19391;

    // 0x180790676: add r8, rsi
    r8 = v19399;

    // 0x180790691: pop rbp
    rbp = v15164;

    // 0x1803c01c7: mov rsp, r12
    rsp = v18953;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v18356;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15135;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18396;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18796;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14943;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v18881;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15179;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14953;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15374;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v18945;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v19009;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15176;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v19159;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v15164;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v19194;

    // 0x180205b6f: mov rdi, rcx
    rdi = v19473;

    // 0x180205b7c: mov r15, rcx
    r15 = v19473;

    // 0x180205b83: mov r8, r15
    r8 = v19635;

    // 0x180205b8a: mov rcx, r15
    rcx = v19635;

    // 0x180205cd0: pop rbx
    rbx = v19493;

    // 0x180205cd1: pop rdi
    rdi = v19459;

    // 0x180205cd2: pop rsi
    rsi = v19501;

    // 0x180205cd3: pop r12
    r12 = v19495;

    // 0x180205cd5: pop r13
    r13 = v19505;

    // 0x180205cd7: pop r14
    r14 = v19485;

    // 0x180205cd9: pop r15
    r15 = v19481;

    // 0x180390143: pop rax
    rax = v19631;

    // 0x18039025e: pop rbx
    rbx = v19683;

    // 0x18039025f: pop rax
    rax = v19769;

    // 0x1803901b4: pop rax
    rax = v19896;

    // 0x18002861c: mov rax, qword ptr [r12]
    rax = v20323;

    // 0x18079fd5e: mov rcx, qword ptr [r12 + 8]
    rcx = v19686;

    // 0x18079fd6d: mov rdi, rcx
    rdi = v20436;

    // 0x18079fd70: mov r10, rcx
    r10 = v20436;

    // 0x18079fd73: xor rdi, rax
    rdi = v20438;

    // 0x18079fd7a: mov rcx, rdi
    rcx = v20451;

    // 0x18079fd81: mov rsi, rdi
    rsi = v20451;

    // 0x18079fd95: mov r9, r10
    r9 = v20442;

    // 0x18079fd98: xor r9, r8
    r9 = v20480;

    // 0x18079fd9f: mov rcx, r9
    rcx = v20491;

    // 0x18079fda6: mov rdx, r9
    rdx = v20491;

    // 0x18079fdd8: mov rdi, r10
    rdi = v20442;

    // 0x18079fddb: xor rdi, rsi
    rdi = v20559;

    // 0x18079fde2: mov rcx, rdi
    rcx = v20570;

    // 0x18079fde9: mov r8, rdi
    r8 = v20570;

    // 0x18079fe14: mov r8, r10
    r8 = v20442;

    // 0x18079fe1c: xor r8, rsi
    r8 = v20626;

    // 0x18079fe23: mov rcx, r8
    rcx = v20648;

    // 0x18079fe2a: mov r9, r8
    r9 = v20648;

    // 0x18079fe5e: mov r8, r10
    r8 = v20442;

    // 0x18079fe61: xor r8, rdi
    r8 = v20720;

    // 0x18079fe68: mov rcx, r8
    rcx = v20731;

    // 0x18079fe6f: mov r9, r8
    r9 = v20731;

    // 0x18079fe79: mov r14, qword ptr [r12 + 0x198]
    r14 = v20377;

    // 0x18079febd: mov rcx, qword ptr [r12 + 0x80]
    rcx = v19475;

    // 0x18079feca: mov r10, rsi
    r10 = v20839;

    // 0x18079fee6: mov r9, rcx
    r9 = v20835;

    // 0x18079fee9: mov r15, rcx
    r15 = v20835;

    // 0x18079feec: xor r9, rdi
    r9 = t306;

    // 0x18079feef: imul r9, rdi
    r9 = t307;

    // 0x18079fef3: mov rcx, r9
    rcx = v20874;

    // 0x18079fef6: shr rcx, 0x3c
    rcx = t308;

    // 0x18079fefa: mov r8, r9
    r8 = v20874;

    // 0x18079fefd: shr r8, 0x20
    r8 = t309;

    // 0x18079ff01: shr r8, cl
    r8 = t310;

    // 0x18079ff04: sub rsi, rax
    rsi = v20859;

    // 0x18079ff07: imul rsi, r10
    rsi = v20903;

    // 0x18079ff0b: xor r8, r9
    r8 = t311;

    // 0x18079ff0e: imul r8, rdi
    r8 = t312;

    // 0x18079ff1c: mov r10, r15
    r10 = v20865;

    // 0x18079ff1f: xor r10, r9
    r10 = t313;

    // 0x18079ff22: imul r10, r9
    r10 = t314;

    // 0x18079ff26: mov rcx, r10
    rcx = v20937;

    // 0x18079ff29: shr rcx, 0x3c
    rcx = t315;

    // 0x18079ff2d: mov rdi, r10
    rdi = v20937;

    // 0x18079ff30: shr rdi, 0x20
    rdi = t316;

    // 0x18079ff34: shr rdi, cl
    rdi = t317;

    // 0x18079ff37: xor rdi, r10
    rdi = t318;

    // 0x18079ff3a: imul rdi, r9
    rdi = t319;

    // 0x18079ff3e: xor r8, rdi
    r8 = t320;

    // 0x18079ff4b: mov r10, r15
    r10 = v20865;

    // 0x18079ff4e: xor r10, r9
    r10 = t321;

    // 0x18079ff51: imul r10, r9
    r10 = t322;

    // 0x18079ff55: mov rcx, r10
    rcx = v20995;

    // 0x18079ff58: shr rcx, 0x3c
    rcx = t323;

    // 0x18079ff5c: mov r11, r10
    r11 = v20995;

    // 0x18079ff5f: shr r11, 0x20
    r11 = t324;

    // 0x18079ff6d: shr r11, cl
    r11 = t325;

    // 0x18079ff70: xor rbx, r8
    rbx = t326;

    // 0x18079ff73: xor r11, r10
    r11 = t327;

    // 0x18079ff76: imul r11, r9
    r11 = t328;

    // 0x18079ff7a: xor r11, rdi
    r11 = t329;

    // 0x18079ff87: xor rcx, r11
    rcx = t330;

    // 0x18079ff8a: or rcx, rbx
    rcx = t331;

    // 0x18079ff8d: sete bl
    rbx = t332;

    // 0x18079ffa2: mov r9, r15
    r9 = v20865;

    // 0x18079ffa5: xor r9, r8
    r9 = t333;

    // 0x18079ffa8: imul r9, r8
    r9 = t334;

    // 0x18079ffac: mov rcx, r9
    rcx = v21091;

    // 0x18079ffaf: shr rcx, 0x3c
    rcx = t335;

    // 0x18079ffb3: mov r10, r9
    r10 = v21091;

    // 0x18079ffb6: shr r10, 0x20
    r10 = t336;

    // 0x18079ffba: shr r10, cl
    r10 = t337;

    // 0x18079ffbd: mov r13, qword ptr [r12 + 0x170]
    r13 = v20057;

    // 0x18079ffc5: and dl, bl
    rdx = t338;

    // 0x18079ffc7: xor r10, r9
    r10 = t339;

    // 0x18079ffca: imul r10, r8
    r10 = t340;

    // 0x18079ffce: xor r10, rdi
    r10 = t341;

    // 0x18079ffe4: sete r8b
    r8 = t342;

    // 0x18079ffe8: movzx ecx, dl
    rcx = t343;

    // 0x18079ffeb: and r8d, ecx
    r8 = t344;

    // 0x18079ffee: mov r9, r8
    r9 = v21166;

    // 0x1807a0003: mov r8, r15
    r8 = v20865;

    // 0x1807a0006: xor r8, rdx
    r8 = t345;

    // 0x1807a0009: imul r8, rdx
    r8 = t346;

    // 0x1807a000d: mov rcx, r8
    rcx = v21197;

    // 0x1807a0010: shr rcx, 0x3c
    rcx = t347;

    // 0x1807a0019: mov r10, r8
    r10 = v21197;

    // 0x1807a001c: shr r10, 0x20
    r10 = t348;

    // 0x1807a0020: shr r10, cl
    r10 = t349;

    // 0x1807a0023: xor r10, r8
    r10 = t350;

    // 0x1807a0026: imul r10, rdx
    r10 = t351;

    // 0x1807a002a: xor r10, rdi
    r10 = t352;

    // 0x1807a0032: add rsi, rax
    rsi = v20911;

    // 0x1807a0035: mov rax, r10
    rax = v21248;

    // 0x1807a0038: sub rax, rsi
    rax = t353;

    // 0x1807a0045: add r11, rax
    r11 = t354;

    // 0x1807a0048: imul r11, r9
    r11 = t355;

    // 0x1807a007a: mov r8, r13
    r8 = v21120;

    // 0x1807a0084: mov rcx, r8
    rcx = v21342;

    // 0x1807a008b: mov rax, r8
    rax = v21342;

    // 0x1807a0095: add r11, rsi
    r11 = t356;

    // 0x1807a00a9: mov rdi, r13
    rdi = v21120;

    // 0x1807a00b3: mov rcx, rdi
    rcx = v21401;

    // 0x1807a00ba: mov r8, rdi
    r8 = v21401;

    // 0x1807a00d8: mov rdi, r13
    rdi = v21120;

    // 0x1807a00e2: mov rcx, rdi
    rcx = v21459;

    // 0x1807a00e9: mov r9, rdi
    r9 = v21459;

    // 0x1807a0100: mov r8, rcx
    r8 = v21490;

    // 0x1807a0133: mov r12, rcx
    r12 = v21561;

    // 0x1807a0147: sub r10, r11
    r10 = t357;

    // 0x1807a014a: imul r10, rsi
    r10 = v21592;

    // 0x1807a014e: mov rcx, r8
    rcx = v21497;

    // 0x1807a0154: sete bl
    rbx = t358;

    // 0x1807a0161: mov rdi, r13
    rdi = v21120;

    // 0x1807a016b: mov rcx, rdi
    rcx = v21626;

    // 0x1807a0172: mov r8, rdi
    r8 = v21626;

    // 0x1807a019a: mov rdi, rcx
    rdi = v21696;

    // 0x1807a01ae: mov rcx, r13
    rcx = v21709;

    // 0x1807a01b5: mov r15, r13
    r15 = v21709;

    // 0x1807a01d3: mov rax, r15
    rax = v21769;

    // 0x1807a01d6: sub rax, r11
    rax = t359;

    // 0x1807a01d9: sub rax, r10
    rax = t360;

    // 0x1807a01e6: add r8, rax
    r8 = t361;

    // 0x1807a0209: mov r14, qword ptr [rsp + 0x48]
    r14 = v20442;

    // 0x1807a020e: mov rdx, r14
    rdx = v21829;

    // 0x1807a0211: xor rdx, r9
    rdx = v21827;

    // 0x1807a0218: mov rcx, rdx
    rcx = v21840;

    // 0x1807a021f: mov rdi, rdx
    rdi = v21840;

    // 0x1807a0233: mov rax, r14
    rax = v21829;

    // 0x1807a0236: xor rax, rsi
    rax = v21869;

    // 0x1807a023d: mov rcx, rax
    rcx = v21880;

    // 0x1807a0244: mov r13, rax
    r13 = v21880;

    // 0x1807a0276: mov rsi, r14
    rsi = v21829;

    // 0x1807a0279: xor rsi, rdx
    rsi = v21947;

    // 0x1807a0280: mov rcx, rsi
    rcx = v21958;

    // 0x1807a0287: mov r9, rsi
    r9 = v21958;

    // 0x1807a02b2: mov r9, r14
    r9 = v21829;

    // 0x1807a02b5: xor r9, rsi
    r9 = v22014;

    // 0x1807a02bc: mov rcx, r9
    rcx = v22025;

    // 0x1807a02c3: mov r13, r9
    r13 = v22025;

    // 0x1807a02ef: lea rax, [r10 + r8]
    rax = v21600;

    // 0x1807a02f3: add rax, r11
    rax = t362;

    // 0x1807a0300: sub rsi, rax
    rsi = t363;

    // 0x1807a0303: imul rsi, r12
    rsi = v22118;

    // 0x1807a0321: mov r9, r14
    r9 = v21829;

    // 0x1807a0324: mov r12, r14
    r12 = v21829;

    // 0x1807a0327: xor r9, rdx
    r9 = v22148;

    // 0x1807a032e: mov rcx, r9
    rcx = v22161;

    // 0x1807a0335: mov rbx, r9
    rbx = v22161;

    // 0x1807a0349: sub rbx, r11
    rbx = t364;

    // 0x1807a034c: sub rbx, r10
    rbx = t365;

    // 0x1807a034f: sub rbx, r8
    rbx = v22216;

    // 0x1807a0352: sub rbx, rsi
    rbx = t366;

    // 0x1807a035f: add rcx, rbx
    rcx = t367;

    // 0x1807a0362: mov rdi, qword ptr [rsp + 0x38]
    rdi = v20319;

    // 0x1807a0367: mov rdx, qword ptr [rdi]
    rdx = v20356;

    // 0x1807a036f: add rax, rdx
    rax = t368;

    // 0x1807a0372: add rax, rsi
    rax = t369;

    // 0x1807a037f: add r9, rax
    r9 = t370;

    // 0x1807a0382: mov r14, r13
    r14 = v22141;

    // 0x1807a0389: add r9, rcx
    r9 = v22283;

    // 0x1807a0391: mov rax, qword ptr [rsp + 0x20]
    rax = v20839;

    // 0x1807a0396: mov rbx, qword ptr [rsp + 0x80]
    rbx = v21166;

    // 0x1807a039e: or rax, rbx
    rax = t371;

    // 0x1807a03a6: or rax, qword ptr [rsp + 0x50]
    rax = v22320;

    // 0x1807a03ab: mov r8, qword ptr [rsp + 0x18]
    r8 = v22088;

    // 0x1807a03b0: mov rdx, r8
    rdx = v22345;

    // 0x1807a03b3: mov r13, qword ptr [rsp + 0x60]
    r13 = v21572;

    // 0x1807a03bb: or rdx, r14
    rdx = v22351;

    // 0x1807a03be: mov rsi, r14
    rsi = v22291;

    // 0x1807a03c6: mov r14, qword ptr [rsp + 0x58]
    r14 = v21740;

    // 0x1807a03cb: or rdx, r14
    rdx = v22358;

    // 0x1807a03ce: or rdx, rax
    rdx = t372;

    // 0x1807a03e0: imul rcx, rdx
    rcx = t373;

    // 0x1807a03ee: add rdx, rcx
    rdx = t374;

    // 0x1807a03f5: mov rcx, qword ptr [rsp + 0x40]
    rcx = v20760;

    // 0x1807a0400: or rsi, r8
    rsi = v22345;

    // 0x1807a0403: mov r11b, byte ptr [rsp + 0x10]
    r11 = t375;

    // 0x1807a0410: mov r12, qword ptr [rdi + 0x50]
    r12 = v19880;

    // 0x1807a0418: mov r10, qword ptr [rdi + 0x78]
    r10 = v19650;

    // 0x1807a041c: mov r8, qword ptr [rdi + 0xc0]
    r8 = v20044;

    // 0x1807a043a: or rdx, rsi
    rdx = v22436;

    // 0x1807a044c: imul rcx, rdx
    rcx = v22545;

    // 0x1807a0466: mov r9, rdi
    r9 = v22250;

    // 0x1807a0489: mov rcx, rax
    rcx = v22586;

    // 0x1807a0490: add rcx, rdx
    rcx = v22582;

    // 0x1807a049d: add rdi, qword ptr [rsp + 0x70]
    rdi = t376;

    // 0x1807a04a2: imul rdi, rbx
    rdi = t377;

    // 0x1807a04a6: add rdi, r12
    rdi = t378;

    // 0x1807a04b3: sub r11, rdi
    r11 = t379;

    // 0x1807a04b6: imul r11, r13
    r11 = v22630;

    // 0x1807a04ba: sub r15, rdi
    r15 = t380;

    // 0x1807a04bd: sub r15, r11
    r15 = t381;

    // 0x1807a04ca: add rbx, r15
    rbx = t382;

    // 0x1807a04cd: mov r15, r14
    r15 = v22378;

    // 0x1807a04d4: or r15, r13
    r15 = v22349;

    // 0x1807a04e3: add rdx, qword ptr [rsp + 0x48]
    rdx = v20442;

    // 0x1807a04fa: add rsi, rax
    rsi = v22681;

    // 0x1807a0501: sub rax, rsi
    rax = v22681;

    // 0x1807a0504: add rdx, rax
    rdx = v22721;

    // 0x1807a0507: add r10, rax
    r10 = v22721;

    // 0x1807a050a: add rsi, rcx
    rsi = v22598;

    // 0x1807a050d: mov r8, qword ptr [rsp + 0x18]
    r8 = v22088;

    // 0x1807a0516: sub r10, rdx
    r10 = v22737;

    // 0x1807a0519: add rsi, rdx
    rsi = v22755;

    // 0x1807a0522: add rsi, r10
    rsi = v22775;

    // 0x1807a0533: mov rcx, qword ptr [rsp + 0x40]
    rcx = v20760;

    // 0x1807a0548: mov rdx, qword ptr [rsp + 0x28]
    rdx = v22252;

    // 0x1807a055d: mov rax, qword ptr [rsp + 0x20]
    rax = v22320;

    // 0x1807a0562: imul r10, rax
    r10 = t383;

    // 0x1807a0570: mov r13, qword ptr [rsp + 0x50]
    r13 = v20794;

    // 0x1807a0583: add r9, rcx
    r9 = v22852;

    // 0x1807a0586: imul r9, rax
    r9 = t384;

    // 0x1807a058a: add r10, rdx
    r10 = t385;

    // 0x1807a0597: sub rdx, r10
    rdx = t386;

    // 0x1807a059a: imul rdx, r15
    rdx = v22876;

    // 0x1807a059e: sub rcx, r9
    rcx = t387;

    // 0x1807a05ab: add r14, rcx
    r14 = t388;

    // 0x1807a05ae: imul r14, r15
    r14 = v22898;

    // 0x1807a05b2: mov rax, qword ptr [rsp + 0x88]
    rax = v20865;

    // 0x1807a05ba: imul r15, rax
    r15 = v22910;

    // 0x1807a05c8: imul r12, r15
    r12 = t389;

    // 0x1807a05d6: imul rbp, r15
    rbp = t390;

    // 0x1807a05da: mov r15, rax
    r15 = v22910;

    // 0x1807a05dd: add r12, rax
    r12 = t391;

    // 0x1807a05e0: mov rax, qword ptr [rsp + 8]
    rax = v22474;

    // 0x1807a05e5: sub rax, r15
    rax = t392;

    // 0x1807a05e8: add rax, rsi
    rax = t393;

    // 0x1807a05f5: add rsi, rax
    rsi = t394;

    // 0x1807a05f8: add rsi, rbp
    rsi = t395;

    // 0x1807a05fb: imul rsi, r8
    rsi = v22966;

    // 0x1807a05ff: add r12, rsi
    r12 = t396;

    // 0x1807a0602: sub rbp, rsi
    rbp = t397;

    // 0x1807a0605: mov r15, qword ptr [rsp + 0x30]
    r15 = v22291;

    // 0x1807a060e: add rbp, r12
    rbp = v22978;

    // 0x1807a0611: mov r12, qword ptr [rsp + 0x38]
    r12 = v20319;

    // 0x1807a0628: imul rsi, qword ptr [rsp + 0x10]
    rsi = v23021;

    // 0x1807a063b: imul r8, qword ptr [r12 + 0xc8]
    r8 = v19487;

    // 0x1807a0656: imul rsi, qword ptr [rsp + 0x68]
    rsi = t398;

    // 0x1807a0666: add r8, rsi
    r8 = t399;

    // 0x1807a0669: imul r8, qword ptr [r12 + 0x120]
    r8 = t400;

    // 0x1807a0684: add rsi, r10
    rsi = t401;

    // 0x1807a0687: add rsi, rdx
    rsi = t402;

    // 0x1807a0692: add rdi, qword ptr [rsp + 0x28]
    rdi = t403;

    // 0x1807a0697: add rdi, r11
    rdi = t404;

    // 0x1807a06a4: add rax, rdi
    rax = t405;

    // 0x1807a06a7: add rax, rbx
    rax = v23130;

    // 0x1807a06c0: sub rcx, r14
    rcx = t406;

    // 0x1807a06cd: add rsi, rcx
    rsi = t407;

    // 0x1807a06d0: imul rsi, qword ptr [rsp + 0x18]
    rsi = v23173;

    // 0x1807a06d6: sub rcx, rsi
    rcx = t408;

    // 0x1807a06e3: add rdi, rcx
    rdi = t409;

    // 0x1807a06ea: add rax, qword ptr [rsp]
    rax = v22459;

    // 0x1807a06ee: add rax, r9
    rax = t410;

    // 0x1807a06f1: add rax, r14
    rax = t411;

    // 0x1807a06f4: add rax, rsi
    rax = t412;

    // 0x1807a06f7: add rax, rdi
    rax = v23231;

    // 0x1807a0704: add rcx, rax
    rcx = t413;

    // 0x1807a0707: add rcx, qword ptr [rsp + 0x78]
    rcx = t414;

    // 0x1807a0713: pop rbp
    rbp = v19515;

    // 0x1803bda5e: mov rsp, r12
    rsp = v23008;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v22432;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v22561;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v22779;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v23000;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v19477;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v19701;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v19698;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v23037;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v19893;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v19692;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v23068;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v19695;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v20057;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v19515;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v19519;

    // 0x180205b6f: mov rdi, rcx
    rdi = v23305;

    // 0x180205b7c: mov r15, rcx
    r15 = v23305;

    // 0x180205b83: mov r8, r15
    r8 = v23467;

    // 0x180205b8a: mov rcx, r15
    rcx = v23467;

    // 0x180205b91: shr r8, cl
    r8 = 0x0;

    // 0x180205cd0: pop rbx
    rbx = v23325;

    // 0x180205cd1: pop rdi
    rdi = v23291;

    // 0x180205cd2: pop rsi
    rsi = v23333;

    // 0x180205cd3: pop r12
    r12 = v23327;

    // 0x180205cd5: pop r13
    r13 = v23337;

    // 0x180205cd7: pop r14
    r14 = v23317;

    // 0x180205cd9: pop r15
    r15 = v23313;

    // 0x180390143: pop rax
    rax = v23463;

    // 0x18039025e: pop rbx
    rbx = v23515;

    // 0x18039025f: pop rax
    rax = v23601;

    // 0x1803901b4: pop rax
    rax = v23728;

    // 0x180390241: lea r12, [rsp + 8]
    r12 = 0x7fff001fee40;

    // 0x180ce69bf: mov rax, qword ptr [r12]
    rax = v24155;

    // 0x180ce69de: add rdx, rax
    rdx = 0xf172ae35b1fd80d9;

    // 0x180ce69e9: add rcx, qword ptr [r12 + 0x50]
    rcx = 0xf02e915f606de96e;

    // 0x180ce69f8: add rax, rcx
    rax = 0x1803c9606;

    // 0x180ccc384: mov rbp, rsp
    rbp = v24248;

    // 0x180ccc387: sub rsp, 0xc0
    rsp = 0x7fff001fed70;

    // 0x180ccc38e: mov r10, qword ptr [r12 + 0x198]
    r10 = v24209;

    // 0x180ccc3a0: xor r13, r10
    r13 = 0xa45fb5cb76ff0525;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t415;
    *(uint8_t*)0x7fff001fee4e = t416;
    *(uint8_t*)0x7fff001fee4d = t417;
    *(uint8_t*)0x7fff001fee4c = t418;
    *(uint8_t*)0x7fff001fee4b = t419;
    *(uint8_t*)0x7fff001fee4a = t420;
    *(uint8_t*)0x7fff001fee49 = t421;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t422;
    *(uint8_t*)0x7fff001fee7e = t423;
    *(uint8_t*)0x7fff001fee7d = t424;
    *(uint8_t*)0x7fff001fee7c = t425;
    *(uint8_t*)0x7fff001fee7b = t426;
    *(uint8_t*)0x7fff001fee7a = t427;
    *(uint8_t*)0x7fff001fee79 = t428;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t429;
    *(uint8_t*)0x7fff001fee26 = t430;
    *(uint8_t*)0x7fff001fee25 = t431;
    *(uint8_t*)0x7fff001fee24 = t432;
    *(uint8_t*)0x7fff001fee23 = t433;
    *(uint8_t*)0x7fff001fee22 = t434;
    *(uint8_t*)0x7fff001fee21 = t435;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t436;
    *(uint8_t*)0x7fff001feebe = t437;
    *(uint8_t*)0x7fff001feebd = t438;
    *(uint8_t*)0x7fff001feebc = t439;
    *(uint8_t*)0x7fff001feebb = t440;
    *(uint8_t*)0x7fff001feeba = t441;
    *(uint8_t*)0x7fff001feeb9 = t442;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t443;
    *(uint8_t*)0x7fff001feec6 = t444;
    *(uint8_t*)0x7fff001feec5 = t445;
    *(uint8_t*)0x7fff001feec4 = t446;
    *(uint8_t*)0x7fff001feec3 = t447;
    *(uint8_t*)0x7fff001feec2 = t448;
    *(uint8_t*)0x7fff001feec1 = t449;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t450;
    *(uint8_t*)0x7fff001feee6 = t451;
    *(uint8_t*)0x7fff001feee5 = t452;
    *(uint8_t*)0x7fff001feee4 = t453;
    *(uint8_t*)0x7fff001feee3 = t454;
    *(uint8_t*)0x7fff001feee2 = t455;
    *(uint8_t*)0x7fff001feee1 = t456;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t457;
    *(uint8_t*)0x7fff001feefe = t458;
    *(uint8_t*)0x7fff001feefd = t459;
    *(uint8_t*)0x7fff001feefc = t460;
    *(uint8_t*)0x7fff001feefb = t461;
    *(uint8_t*)0x7fff001feefa = t462;
    *(uint8_t*)0x7fff001feef9 = t463;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t464;
    *(uint8_t*)0x7fff001fef0e = t465;
    *(uint8_t*)0x7fff001fef0d = t466;
    *(uint8_t*)0x7fff001fef0c = t467;
    *(uint8_t*)0x7fff001fef0b = t468;
    *(uint8_t*)0x7fff001fef0a = t469;
    *(uint8_t*)0x7fff001fef09 = t470;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t471;
    *(uint8_t*)0x7fff001fef36 = t472;
    *(uint8_t*)0x7fff001fef35 = t473;
    *(uint8_t*)0x7fff001fef34 = t474;
    *(uint8_t*)0x7fff001fef33 = t475;
    *(uint8_t*)0x7fff001fef32 = t476;
    *(uint8_t*)0x7fff001fef31 = t477;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t478;
    *(uint8_t*)0x7fff001fef66 = t479;
    *(uint8_t*)0x7fff001fef65 = t480;
    *(uint8_t*)0x7fff001fef64 = t481;
    *(uint8_t*)0x7fff001fef63 = t482;
    *(uint8_t*)0x7fff001fef62 = t483;
    *(uint8_t*)0x7fff001fef61 = t484;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t485;
    *(uint8_t*)0x7fff001fef7e = t486;
    *(uint8_t*)0x7fff001fef7d = t487;
    *(uint8_t*)0x7fff001fef7c = t488;
    *(uint8_t*)0x7fff001fef7b = t489;
    *(uint8_t*)0x7fff001fef7a = t490;
    *(uint8_t*)0x7fff001fef79 = t491;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t492;
    *(uint8_t*)0x7fff001fefbe = t493;
    *(uint8_t*)0x7fff001fefbd = t494;
    *(uint8_t*)0x7fff001fefbc = t495;
    *(uint8_t*)0x7fff001fefbb = t496;
    *(uint8_t*)0x7fff001fefba = t497;
    *(uint8_t*)0x7fff001fefb9 = t498;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d82a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180179684: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180179695: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18049a7e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t492;
    *(uint8_t*)0x7fff001fee36 = t493;
    *(uint8_t*)0x7fff001fee35 = t494;
    *(uint8_t*)0x7fff001fee34 = t495;
    *(uint8_t*)0x7fff001fee33 = t496;
    *(uint8_t*)0x7fff001fee32 = t497;
    *(uint8_t*)0x7fff001fee31 = t498;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18049a804: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x18049a8bb: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v2899;

    // 0x18049a8e4: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2955;

    // 0x18049a937: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049a94f: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v3145;

    // 0x18049a963: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xb20156bd24439417;

    // 0x18049a979: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xb20156bd24439418;

    // 0x18049a980: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3200;

    // 0x18049a98b: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x18049a992: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3226;

    // 0x18049a9ad: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3289;

    // 0x18049a9b9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t499;
    *(uint8_t*)0x7fff001fedee = t500;
    *(uint8_t*)0x7fff001feded = t501;
    *(uint8_t*)0x7fff001fedec = t502;
    *(uint8_t*)0x7fff001fedeb = t503;
    *(uint8_t*)0x7fff001fedea = t504;
    *(uint8_t*)0x7fff001fede9 = t505;
    *(uint64_t*)0x7fff001fede8 = v3302;

    // 0x18049a9c2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t506;
    *(uint8_t*)0x7fff001fed76 = t507;
    *(uint8_t*)0x7fff001fed75 = t508;
    *(uint8_t*)0x7fff001fed74 = t509;
    *(uint8_t*)0x7fff001fed73 = t510;
    *(uint8_t*)0x7fff001fed72 = t511;
    *(uint8_t*)0x7fff001fed71 = t512;
    *(uint64_t*)0x7fff001fed70 = v3315;

    // 0x18049a9ce: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3328;

    // 0x18049a9da: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t513;
    *(uint8_t*)0x7fff001fed0e = t514;
    *(uint8_t*)0x7fff001fed0d = t515;
    *(uint8_t*)0x7fff001fed0c = t516;
    *(uint8_t*)0x7fff001fed0b = t517;
    *(uint8_t*)0x7fff001fed0a = t518;
    *(uint8_t*)0x7fff001fed09 = t519;
    *(uint64_t*)0x7fff001fed08 = v3341;

    // 0x18049a9e9: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t520;
    *(uint8_t*)0x7fff001fed06 = t521;
    *(uint8_t*)0x7fff001fed05 = t522;
    *(uint8_t*)0x7fff001fed04 = t523;
    *(uint8_t*)0x7fff001fed03 = t524;
    *(uint8_t*)0x7fff001fed02 = t525;
    *(uint8_t*)0x7fff001fed01 = t526;
    *(uint64_t*)0x7fff001fed00 = v3354;

    // 0x18049a9f8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t527;
    *(uint8_t*)0x7fff001fed16 = t528;
    *(uint8_t*)0x7fff001fed15 = t529;
    *(uint8_t*)0x7fff001fed14 = t530;
    *(uint8_t*)0x7fff001fed13 = t531;
    *(uint8_t*)0x7fff001fed12 = t532;
    *(uint8_t*)0x7fff001fed11 = t533;
    *(uint64_t*)0x7fff001fed10 = v3367;

    // 0x18049aa07: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t534;
    *(uint8_t*)0x7fff001fecfe = t535;
    *(uint8_t*)0x7fff001fecfd = t536;
    *(uint8_t*)0x7fff001fecfc = t537;
    *(uint8_t*)0x7fff001fecfb = t538;
    *(uint8_t*)0x7fff001fecfa = t539;
    *(uint8_t*)0x7fff001fecf9 = t540;
    *(uint64_t*)0x7fff001fecf8 = v3380;

    // 0x18049aa16: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t541;
    *(uint8_t*)0x7fff001fed6e = t542;
    *(uint8_t*)0x7fff001fed6d = t543;
    *(uint8_t*)0x7fff001fed6c = t544;
    *(uint8_t*)0x7fff001fed6b = t545;
    *(uint8_t*)0x7fff001fed6a = t546;
    *(uint8_t*)0x7fff001fed69 = t547;
    *(uint64_t*)0x7fff001fed68 = v3393;

    // 0x18049aa25: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3406;

    // 0x18049aa34: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t548;
    *(uint8_t*)0x7fff001fed3e = t549;
    *(uint8_t*)0x7fff001fed3d = t550;
    *(uint8_t*)0x7fff001fed3c = t551;
    *(uint8_t*)0x7fff001fed3b = t552;
    *(uint8_t*)0x7fff001fed3a = t553;
    *(uint8_t*)0x7fff001fed39 = t554;
    *(uint64_t*)0x7fff001fed38 = v3419;

    // 0x18049aa43: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t555;
    *(uint8_t*)0x7fff001fecf6 = t556;
    *(uint8_t*)0x7fff001fecf5 = t557;
    *(uint8_t*)0x7fff001fecf4 = t558;
    *(uint8_t*)0x7fff001fecf3 = t559;
    *(uint8_t*)0x7fff001fecf2 = t560;
    *(uint8_t*)0x7fff001fecf1 = t561;
    *(uint64_t*)0x7fff001fecf0 = v3432;

    // 0x18049aa52: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3445;

    // 0x18049aaf3: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3605;

    // 0x18049ab0d: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3515;

    // 0x18049ab39: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3594;

    // 0x18049ab4c: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3718;

    // 0x18049ab95: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3805;

    // 0x18049abd9: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x18049ac6e: cmp r10, rsi
    *(bytes<0>*)<sym> = v4063;

    // 0x18049ac75: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18049acf4: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4244;

    // 0x18049ad0c: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4175;

    // 0x18049ad35: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4224;

    // 0x18049ad48: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4360;

    // 0x18049ad91: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4447;

    // 0x18049addd: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3999;

    // 0x18049ae5b: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4689;

    // 0x18049ae61: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18049aede: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4870;

    // 0x18049af17: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v4839;

    // 0x18049af2d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4970;

    // 0x18049af73: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5057;

    // 0x18049afa5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5144;

    // 0x18049afe2: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5207;

    // 0x18049b006: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x555a371ded6ff00f;

    // 0x18049b00c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5259;

    // 0x18049b01c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x555a371ded6ff010;

    // 0x18049b022: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5289;

    // 0x18049b0de: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v5378;

    // 0x18049b135: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5c7077930c596a78;

    // 0x18049b155: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5619;

    // 0x18049b1e7: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5773;

    // 0x18049b20e: cmp rcx, rdx
    *(bytes<0>*)<sym> = v5824;

    // 0x18049b215: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18049b2fa: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v6173;

    // 0x18049b3fa: cmp r10, rcx
    *(bytes<0>*)<sym> = t562;

    // 0x18049b400: and eax, esi
    *(bytes<0>*)<sym> = t563;

    // 0x18049b4c8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049b52b: or r9d, eax
    *(bytes<0>*)<sym> = t564;

    // 0x18049b52e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t565;
    *(uint8_t*)0x7fff001fee26 = t566;
    *(uint8_t*)0x7fff001fee25 = t567;
    *(uint8_t*)0x7fff001fee24 = t568;
    *(uint8_t*)0x7fff001fee23 = t569;
    *(uint8_t*)0x7fff001fee22 = t570;
    *(uint8_t*)0x7fff001fee21 = t571;
    *(uint64_t*)0x7fff001fee20 = v6834;

    // 0x18049b53d: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v6863;

    // 0x18049b5d4: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7030;

    // 0x18049b617: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v7110;

    // 0x18049b62b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7134;

    // 0x18049b68d: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7248;

    // 0x18049b6a2: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7272;

    // 0x18049b6d8: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v7166;

    // 0x18049b6f4: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7391;

    // 0x18049b779: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7550;

    // 0x18049b796: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v7590;

    // 0x18049b7e0: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v7677;

    // 0x18049b7fb: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v7424;

    // 0x18049b830: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc288185dc2faff7b;

    // 0x18049b837: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v7792;

    // 0x18049b87b: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v7867;

    // 0x18049b928: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t572;
    *(uint8_t*)0x7fff001fee1e = t573;
    *(uint8_t*)0x7fff001fee1d = t574;
    *(uint8_t*)0x7fff001fee1c = t575;
    *(uint8_t*)0x7fff001fee1b = t576;
    *(uint8_t*)0x7fff001fee1a = t577;
    *(uint8_t*)0x7fff001fee19 = t578;
    *(uint64_t*)0x7fff001fee18 = v8102;

    // 0x18049b97a: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v8180;

    // 0x18049b98b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8202;

    // 0x18049b9cc: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v8250;

    // 0x18049ba0d: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v8227;

    // 0x18049ba1e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7933;

    // 0x18049baa8: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v8584;

    // 0x18049baac: sub qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v3406;

    // 0x18049bad5: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t579;
    *(uint8_t*)0x7fff001fee46 = t580;
    *(uint8_t*)0x7fff001fee45 = t581;
    *(uint8_t*)0x7fff001fee44 = t582;
    *(uint8_t*)0x7fff001fee43 = t583;
    *(uint8_t*)0x7fff001fee42 = t584;
    *(uint8_t*)0x7fff001fee41 = t585;
    *(uint64_t*)0x7fff001fee40 = v8634;

    // 0x18049bad8: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t586;
    *(uint8_t*)0x7fff001fee4e = t587;
    *(uint8_t*)0x7fff001fee4d = t588;
    *(uint8_t*)0x7fff001fee4c = t589;
    *(uint8_t*)0x7fff001fee4b = t590;
    *(uint8_t*)0x7fff001fee4a = t591;
    *(uint8_t*)0x7fff001fee49 = t592;
    *(uint64_t*)0x7fff001fee48 = v8133;

    // 0x18049badc: mov qword ptr [rax + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t593;
    *(uint8_t*)0x7fff001fee7e = t594;
    *(uint8_t*)0x7fff001fee7d = t595;
    *(uint8_t*)0x7fff001fee7c = t596;
    *(uint8_t*)0x7fff001fee7b = t597;
    *(uint8_t*)0x7fff001fee7a = t598;
    *(uint8_t*)0x7fff001fee79 = t599;
    *(uint64_t*)0x7fff001fee78 = v8240;

    // 0x18049bae0: mov qword ptr [rax + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t600;
    *(uint8_t*)0x7fff001feebe = t601;
    *(uint8_t*)0x7fff001feebd = t602;
    *(uint8_t*)0x7fff001feebc = t603;
    *(uint8_t*)0x7fff001feebb = t604;
    *(uint8_t*)0x7fff001feeba = t605;
    *(uint8_t*)0x7fff001feeb9 = t606;
    *(uint64_t*)0x7fff001feeb8 = v8409;

    // 0x18049bae4: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t607;
    *(uint8_t*)0x7fff001feec6 = t608;
    *(uint8_t*)0x7fff001feec5 = t609;
    *(uint8_t*)0x7fff001feec4 = t610;
    *(uint8_t*)0x7fff001feec3 = t611;
    *(uint8_t*)0x7fff001feec2 = t612;
    *(uint8_t*)0x7fff001feec1 = t613;
    *(uint64_t*)0x7fff001feec0 = v8519;

    // 0x18049baeb: mov qword ptr [rax + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t614;
    *(uint8_t*)0x7fff001fef0e = t615;
    *(uint8_t*)0x7fff001fef0d = t616;
    *(uint8_t*)0x7fff001fef0c = t617;
    *(uint8_t*)0x7fff001fef0b = t618;
    *(uint8_t*)0x7fff001fef0a = t619;
    *(uint8_t*)0x7fff001fef09 = t620;
    *(uint64_t*)0x7fff001fef08 = v8568;

    // 0x18049baf2: mov qword ptr [rax + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t621;
    *(uint8_t*)0x7fff001fef36 = t622;
    *(uint8_t*)0x7fff001fef35 = t623;
    *(uint8_t*)0x7fff001fef34 = t624;
    *(uint8_t*)0x7fff001fef33 = t625;
    *(uint8_t*)0x7fff001fef32 = t626;
    *(uint8_t*)0x7fff001fef31 = t627;
    *(uint64_t*)0x7fff001fef30 = v8576;

    // 0x18049bb58: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t628;
    *(uint8_t*)0x7fff001fee26 = t629;
    *(uint8_t*)0x7fff001fee25 = t630;
    *(uint8_t*)0x7fff001fee24 = t631;
    *(uint8_t*)0x7fff001fee23 = t632;
    *(uint8_t*)0x7fff001fee22 = t633;
    *(uint8_t*)0x7fff001fee21 = t634;
    *(uint64_t*)0x7fff001fee20 = v8793;

    // 0x18049bb78: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v8839;

    // 0x18049bb92: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t635;
    *(uint8_t*)0x7fff001fed6e = t636;
    *(uint8_t*)0x7fff001fed6d = t637;
    *(uint8_t*)0x7fff001fed6c = t638;
    *(uint8_t*)0x7fff001fed6b = t639;
    *(uint8_t*)0x7fff001fed6a = t640;
    *(uint8_t*)0x7fff001fed69 = t641;
    *(uint64_t*)0x7fff001fed68 = v8872;

    // 0x18049bc7b: mov qword ptr [r14 + 0xf8], r13
    *(uint64_t*)0x7fff001fef38 = v9099;

    // 0x18049bc89: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t642;
    *(uint8_t*)0x7fff001fef66 = t643;
    *(uint8_t*)0x7fff001fef65 = t644;
    *(uint8_t*)0x7fff001fef64 = t645;
    *(uint8_t*)0x7fff001fef63 = t646;
    *(uint8_t*)0x7fff001fef62 = t647;
    *(uint8_t*)0x7fff001fef61 = t648;
    *(uint64_t*)0x7fff001fef60 = v9120;

    // 0x18049bc99: mov qword ptr [r14 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v9155;

    // 0x18049bcb5: mov qword ptr [r14 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t649;
    *(uint8_t*)0x7fff001fefbe = t650;
    *(uint8_t*)0x7fff001fefbd = t651;
    *(uint8_t*)0x7fff001fefbc = t652;
    *(uint8_t*)0x7fff001fefbb = t653;
    *(uint8_t*)0x7fff001fefba = t654;
    *(uint8_t*)0x7fff001fefb9 = t655;
    *(uint64_t*)0x7fff001fefb8 = v9190;

    // 0x18049bcfe: mov qword ptr [r14 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v9252;

    // 0x18049bd26: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t656;
    *(uint8_t*)0x7fff001fefde = t657;
    *(uint8_t*)0x7fff001fefdd = t658;
    *(uint8_t*)0x7fff001fefdc = t659;
    *(uint8_t*)0x7fff001fefdb = t660;
    *(uint8_t*)0x7fff001fefda = t661;
    *(uint8_t*)0x7fff001fefd9 = t662;
    *(uint64_t*)0x7fff001fefd8 = v9295;

    // 0x18049bd37: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9314;

    // 0x18049bd48: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9327;

    // 0x18049bd88: mov qword ptr [r14 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v9384;

    // 0x1807139ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t663;
    *(uint8_t*)0x7fff001fee36 = t664;
    *(uint8_t*)0x7fff001fee35 = t665;
    *(uint8_t*)0x7fff001fee34 = t666;
    *(uint8_t*)0x7fff001fee33 = t667;
    *(uint8_t*)0x7fff001fee32 = t668;
    *(uint8_t*)0x7fff001fee31 = t669;
    *(uint64_t*)0x7fff001fee30 = v9477;

    // 0x1807139cc: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc999924b47d0461f;

    // 0x1807139df: cmp r15, rax
    *(bytes<0>*)<sym> = 0x34e45dd5f4b5fa2e;

    // 0x1807139e5: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1807139fc: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfcf8c45627287a2a;

    // 0x180713a02: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180713a12: cmp r15, rax
    *(bytes<0>*)<sym> = 0x34e45dd5f4b5fa2d;

    // 0x180713a19: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v9593;

    // 0x180713a29: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc999924b47d04620;

    // 0x180713a32: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9623;

    // 0x180713a43: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xe9;
    *(uint8_t*)0x7fff001fecde = 0x33;
    *(uint8_t*)0x7fff001fecdd = 0x92;
    *(uint8_t*)0x7fff001fecdc = 0xf8;
    *(uint8_t*)0x7fff001fecdb = 0xfb;
    *(uint8_t*)0x7fff001fecda = 0x51;
    *(uint8_t*)0x7fff001fecd9 = 0x23;
    *(uint64_t*)0x7fff001fecd8 = v9640;

    // 0x180713a5a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x62;
    *(uint8_t*)0x7fff001fecd6 = 0xfe;
    *(uint8_t*)0x7fff001fecd5 = 0x90;
    *(uint8_t*)0x7fff001fecd4 = 0x63;
    *(uint8_t*)0x7fff001fecd3 = 0x69;
    *(uint8_t*)0x7fff001fecd2 = 0xc7;
    *(uint8_t*)0x7fff001fecd1 = 0xe6;
    *(uint64_t*)0x7fff001fecd0 = v9668;

    // 0x180713a6f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9697;

    // 0x180713a80: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xe0;
    *(uint8_t*)0x7fff001fecbe = 0x39;
    *(uint8_t*)0x7fff001fecbd = 0x89;
    *(uint8_t*)0x7fff001fecbc = 0x10;
    *(uint8_t*)0x7fff001fecbb = 0x10;
    *(uint8_t*)0x7fff001fecba = 0x41;
    *(uint8_t*)0x7fff001fecb9 = 0xfc;
    *(uint64_t*)0x7fff001fecb8 = v9714;

    // 0x180713a96: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v9741;

    // 0x180713aa1: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v9760;

    // 0x180713b6a: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v9779;

    // 0x180713b9d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3abc893408250771;

    // 0x180713baa: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10065;

    // 0x180713bd4: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10112;

    // 0x180713bf2: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10142;

    // 0x180713c13: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10180;

    // 0x180713c34: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10218;

    // 0x180713c55: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v10256;

    // 0x180713cb1: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v9548;

    // 0x180713cc3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10395;

    // 0x180713d13: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0xaf;
    *(uint8_t*)0x7fff001fecce = 0x96;
    *(uint8_t*)0x7fff001feccd = 0x74;
    *(uint8_t*)0x7fff001feccc = 0x1f;
    *(uint8_t*)0x7fff001feccb = 0x75;
    *(uint8_t*)0x7fff001fecca = 0x30;
    *(uint8_t*)0x7fff001fecc9 = 0x9;
    *(uint64_t*)0x7fff001fecc8 = v10492;

    // 0x180713dd2: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v10699;

    // 0x180713de0: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t670;
    *(uint8_t*)0x7fff001fedb6 = t671;
    *(uint8_t*)0x7fff001fedb5 = t672;
    *(uint8_t*)0x7fff001fedb4 = t673;
    *(uint8_t*)0x7fff001fedb3 = t674;
    *(uint8_t*)0x7fff001fedb2 = t675;
    *(uint8_t*)0x7fff001fedb1 = t676;
    *(uint64_t*)0x7fff001fedb0 = v10720;

    // 0x180713dfd: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v10747;

    // 0x180713e10: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10770;

    // 0x180713e1c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10787;

    // 0x180713e28: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10804;

    // 0x180713e30: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10819;

    // 0x180713e48: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v9506;

    // 0x180713e60: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v10876;

    // 0x180713e8c: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t677;
    *(uint8_t*)0x7fff001fed0e = t678;
    *(uint8_t*)0x7fff001fed0d = t679;
    *(uint8_t*)0x7fff001fed0c = t680;
    *(uint8_t*)0x7fff001fed0b = t681;
    *(uint8_t*)0x7fff001fed0a = t682;
    *(uint8_t*)0x7fff001fed09 = t683;
    *(uint64_t*)0x7fff001fed08 = v10510;

    // 0x180713ec4: cmp r11, rcx
    *(bytes<0>*)<sym> = t684;

    // 0x180713ece: movzx edx, dl
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x180713ef6: and r11d, edx
    *(bytes<0>*)<sym> = t687;

    // 0x180713efc: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t688;
    *(uint8_t*)0x7fff001fed9e = t689;
    *(uint8_t*)0x7fff001fed9d = t690;
    *(uint8_t*)0x7fff001fed9c = t691;
    *(uint8_t*)0x7fff001fed9b = t692;
    *(uint8_t*)0x7fff001fed9a = t693;
    *(uint8_t*)0x7fff001fed99 = t694;
    *(uint64_t*)0x7fff001fed98 = v11059;

    // 0x180713f9f: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t695;
    *(uint8_t*)0x7fff001fecee = t696;
    *(uint8_t*)0x7fff001feced = t697;
    *(uint8_t*)0x7fff001fecec = t698;
    *(uint8_t*)0x7fff001feceb = t699;
    *(uint8_t*)0x7fff001fecea = t700;
    *(uint8_t*)0x7fff001fece9 = t701;
    *(uint64_t*)0x7fff001fece8 = v11119;

    // 0x18071402b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v11422;

    // 0x180714055: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v11472;

    // 0x1807140e6: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v11625;

    // 0x1807140fb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11654;

    // 0x180714112: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe5f5f47bb3f5d1d5;

    // 0x180714128: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v11699;

    // 0x18071415d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v11738;

    // 0x180714167: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t702;
    *(uint8_t*)0x7fff001fed76 = t703;
    *(uint8_t*)0x7fff001fed75 = t704;
    *(uint8_t*)0x7fff001fed74 = t705;
    *(uint8_t*)0x7fff001fed73 = t706;
    *(uint8_t*)0x7fff001fed72 = t707;
    *(uint8_t*)0x7fff001fed71 = t708;
    *(uint64_t*)0x7fff001fed70 = v11769;

    // 0x180714172: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t709;
    *(uint8_t*)0x7fff001fed56 = t710;
    *(uint8_t*)0x7fff001fed55 = t711;
    *(uint8_t*)0x7fff001fed54 = t712;
    *(uint8_t*)0x7fff001fed53 = t713;
    *(uint8_t*)0x7fff001fed52 = t714;
    *(uint8_t*)0x7fff001fed51 = t715;
    *(uint64_t*)0x7fff001fed50 = v11782;

    // 0x18071417d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t716;
    *(uint8_t*)0x7fff001fed4e = t717;
    *(uint8_t*)0x7fff001fed4d = t718;
    *(uint8_t*)0x7fff001fed4c = t719;
    *(uint8_t*)0x7fff001fed4b = t720;
    *(uint8_t*)0x7fff001fed4a = t721;
    *(uint8_t*)0x7fff001fed49 = t722;
    *(uint64_t*)0x7fff001fed48 = v11795;

    // 0x180714188: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t723;
    *(uint8_t*)0x7fff001fee1e = t724;
    *(uint8_t*)0x7fff001fee1d = t725;
    *(uint8_t*)0x7fff001fee1c = t726;
    *(uint8_t*)0x7fff001fee1b = t727;
    *(uint8_t*)0x7fff001fee1a = t728;
    *(uint8_t*)0x7fff001fee19 = t729;
    *(uint64_t*)0x7fff001fee18 = v11808;

    // 0x180714193: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t730;
    *(uint8_t*)0x7fff001fed3e = t731;
    *(uint8_t*)0x7fff001fed3d = t732;
    *(uint8_t*)0x7fff001fed3c = t733;
    *(uint8_t*)0x7fff001fed3b = t734;
    *(uint8_t*)0x7fff001fed3a = t735;
    *(uint8_t*)0x7fff001fed39 = t736;
    *(uint64_t*)0x7fff001fed38 = v11821;

    // 0x18071419a: mov ecx, dword ptr [rdx + 0xa0]
    *(bytes<0>*)<sym> = t737;

    // 0x1807141a0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t738;
    *(uint8_t*)0x7fff001fed46 = t739;
    *(uint8_t*)0x7fff001fed45 = t740;
    *(uint8_t*)0x7fff001fed44 = t741;
    *(uint8_t*)0x7fff001fed43 = t454;
    *(uint8_t*)0x7fff001fed42 = t455;
    *(uint8_t*)0x7fff001fed41 = t456;
    *(uint64_t*)0x7fff001fed40 = v11835;

    // 0x1807141ae: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v11848;

    // 0x1807141bc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t742;
    *(uint8_t*)0x7fff001fed26 = t743;
    *(uint8_t*)0x7fff001fed25 = t744;
    *(uint8_t*)0x7fff001fed24 = t745;
    *(uint8_t*)0x7fff001fed23 = t746;
    *(uint8_t*)0x7fff001fed22 = t747;
    *(uint8_t*)0x7fff001fed21 = t748;
    *(uint64_t*)0x7fff001fed20 = v11861;

    // 0x1807141ca: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11874;

    // 0x1807141d8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v11887;

    // 0x1807141e6: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x9d;
    *(uint8_t*)0x7fff001fed2e = 0x4a;
    *(uint8_t*)0x7fff001fed2d = 0xcd;
    *(uint8_t*)0x7fff001fed2c = 0x3c;
    *(uint8_t*)0x7fff001fed2b = 0x62;
    *(uint8_t*)0x7fff001fed2a = 0x4c;
    *(uint8_t*)0x7fff001fed29 = 0x29;
    *(uint64_t*)0x7fff001fed28 = v11900;

    // 0x1807141f8: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x50f9ef9395880a50;

    // 0x180714204: mov qword ptr [rdx + rcx], rbx
    *(uint64_t*)0x7fff001feca0 = v11938;

    // 0x18071421f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4ccbe423838c598f;

    // 0x18071425a: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x6b;
    *(uint8_t*)0x7fff001fed36 = 0x6;
    *(uint8_t*)0x7fff001fed35 = 0x10;
    *(uint8_t*)0x7fff001fed34 = 0x54;
    *(uint8_t*)0x7fff001fed33 = 0x29;
    *(uint8_t*)0x7fff001fed32 = 0x97;
    *(uint8_t*)0x7fff001fed31 = 0xf9;
    *(uint64_t*)0x7fff001fed30 = v12031;

    // 0x180714269: mov qword ptr [r11 + rcx], rbx
    *(uint64_t*)0x7fff001feca0 = v12046;

    // 0x180714292: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb9e507df67c61928;

    // 0x18071429a: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1807142d1: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v12165;

    // 0x180714324: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t749;
    *(uint8_t*)0x7fff001fedce = t750;
    *(uint8_t*)0x7fff001fedcd = t751;
    *(uint8_t*)0x7fff001fedcc = t752;
    *(uint8_t*)0x7fff001fedcb = t753;
    *(uint8_t*)0x7fff001fedca = t754;
    *(uint8_t*)0x7fff001fedc9 = t755;
    *(uint64_t*)0x7fff001fedc8 = v12295;

    // 0x180714375: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v12382;

    // 0x18071437f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v12293;

    // 0x18071438a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12400;

    // 0x180714391: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t756;
    *(uint8_t*)0x7fff001fedd6 = t757;
    *(uint8_t*)0x7fff001fedd5 = t758;
    *(uint8_t*)0x7fff001fedd4 = t759;
    *(uint8_t*)0x7fff001fedd3 = t760;
    *(uint8_t*)0x7fff001fedd2 = t761;
    *(uint8_t*)0x7fff001fedd1 = t762;
    *(uint64_t*)0x7fff001fedd0 = v12437;

    // 0x1807143dd: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t763;
    *(uint8_t*)0x7fff001fedde = t764;
    *(uint8_t*)0x7fff001feddd = t765;
    *(uint8_t*)0x7fff001feddc = t766;
    *(uint8_t*)0x7fff001feddb = t767;
    *(uint8_t*)0x7fff001fedda = t768;
    *(uint8_t*)0x7fff001fedd9 = t769;
    *(uint64_t*)0x7fff001fedd8 = v12519;

    // 0x18071448d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t770;
    *(uint8_t*)0x7fff001fee1e = t771;
    *(uint8_t*)0x7fff001fee1d = t772;
    *(uint8_t*)0x7fff001fee1c = t773;
    *(uint8_t*)0x7fff001fee1b = t774;
    *(uint8_t*)0x7fff001fee1a = t775;
    *(uint8_t*)0x7fff001fee19 = t776;
    *(uint64_t*)0x7fff001fee18 = v12742;

    // 0x1807144c1: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v12620;

    // 0x18071454a: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xcf03f60;

    // 0x180714551: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xf9efe67b;

    // 0x180714588: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xff9efabf;

    // 0x180714594: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xf371a3ed;

    // 0x1807145f3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t777;
    *(uint8_t*)0x7fff001fee26 = t778;
    *(uint8_t*)0x7fff001fee25 = t779;
    *(uint8_t*)0x7fff001fee24 = t780;
    *(uint8_t*)0x7fff001fee23 = t781;
    *(uint8_t*)0x7fff001fee22 = t782;
    *(uint8_t*)0x7fff001fee21 = t783;
    *(uint64_t*)0x7fff001fee20 = v13279;

    // 0x180714629: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t784;
    *(uint8_t*)0x7fff001fedb6 = t785;
    *(uint8_t*)0x7fff001fedb5 = t786;
    *(uint8_t*)0x7fff001fedb4 = t787;
    *(uint8_t*)0x7fff001fedb3 = t788;
    *(uint8_t*)0x7fff001fedb2 = t789;
    *(uint8_t*)0x7fff001fedb1 = t790;
    *(uint64_t*)0x7fff001fedb0 = v13340;

    // 0x180714630: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t791;
    *(uint8_t*)0x7fff001fedbe = t792;
    *(uint8_t*)0x7fff001fedbd = t793;
    *(uint8_t*)0x7fff001fedbc = t794;
    *(uint8_t*)0x7fff001fedbb = t795;
    *(uint8_t*)0x7fff001fedba = t796;
    *(uint8_t*)0x7fff001fedb9 = t797;
    *(uint64_t*)0x7fff001fedb8 = v13359;

    // 0x18071469e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807146ea: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807146f2: cmp esi, edx
    *(bytes<0>*)<sym> = 0xc0000;

    // 0x1807147a1: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xfff7e800;

    // 0x1807147a8: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x460cb9;

    // 0x1807147c3: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13924;

    // 0x1807147f9: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xfedaeff8;

    // 0x180714809: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x6daeff8;

    // 0x18071481d: cmp edx, esi
    *(bytes<0>*)<sym> = 0x69389c6;

    // 0x18071482a: mov qword ptr [r10], r14
    *(uint8_t*)0x7fff001fee47 = t798;
    *(uint8_t*)0x7fff001fee46 = t799;
    *(uint8_t*)0x7fff001fee45 = t800;
    *(uint8_t*)0x7fff001fee44 = t801;
    *(uint8_t*)0x7fff001fee43 = t802;
    *(uint8_t*)0x7fff001fee42 = t803;
    *(uint8_t*)0x7fff001fee41 = t804;
    *(uint64_t*)0x7fff001fee40 = v14102;

    // 0x180714831: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t805;
    *(uint8_t*)0x7fff001fee4e = t806;
    *(uint8_t*)0x7fff001fee4d = t807;
    *(uint8_t*)0x7fff001fee4c = t808;
    *(uint8_t*)0x7fff001fee4b = t809;
    *(uint8_t*)0x7fff001fee4a = t810;
    *(uint8_t*)0x7fff001fee49 = t811;
    *(uint64_t*)0x7fff001fee48 = v14115;

    // 0x180714839: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t812;
    *(uint8_t*)0x7fff001fee7e = t813;
    *(uint8_t*)0x7fff001fee7d = t814;
    *(uint8_t*)0x7fff001fee7c = t815;
    *(uint8_t*)0x7fff001fee7b = t816;
    *(uint8_t*)0x7fff001fee7a = t817;
    *(uint8_t*)0x7fff001fee79 = t818;
    *(uint64_t*)0x7fff001fee78 = v14128;

    // 0x180714841: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t819;
    *(uint8_t*)0x7fff001feebe = t820;
    *(uint8_t*)0x7fff001feebd = t821;
    *(uint8_t*)0x7fff001feebc = t822;
    *(uint8_t*)0x7fff001feebb = t823;
    *(uint8_t*)0x7fff001feeba = t824;
    *(uint8_t*)0x7fff001feeb9 = t825;
    *(uint64_t*)0x7fff001feeb8 = v14141;

    // 0x180714849: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t826;
    *(uint8_t*)0x7fff001feec6 = t827;
    *(uint8_t*)0x7fff001feec5 = t828;
    *(uint8_t*)0x7fff001feec4 = t829;
    *(uint8_t*)0x7fff001feec3 = t830;
    *(uint8_t*)0x7fff001feec2 = t831;
    *(uint8_t*)0x7fff001feec1 = t832;
    *(uint64_t*)0x7fff001feec0 = v14154;

    // 0x180714854: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t833;
    *(uint8_t*)0x7fff001fef0e = t834;
    *(uint8_t*)0x7fff001fef0d = t835;
    *(uint8_t*)0x7fff001fef0c = t836;
    *(uint8_t*)0x7fff001fef0b = t837;
    *(uint8_t*)0x7fff001fef0a = t838;
    *(uint8_t*)0x7fff001fef09 = t839;
    *(uint64_t*)0x7fff001fef08 = v14167;

    // 0x18071485f: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t840;
    *(uint8_t*)0x7fff001fef66 = t841;
    *(uint8_t*)0x7fff001fef65 = t842;
    *(uint8_t*)0x7fff001fef64 = t843;
    *(uint8_t*)0x7fff001fef63 = t844;
    *(uint8_t*)0x7fff001fef62 = t845;
    *(uint8_t*)0x7fff001fef61 = t846;
    *(uint64_t*)0x7fff001fef60 = v14180;

    // 0x180714866: mov qword ptr [r10 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t847;
    *(uint8_t*)0x7fff001fef7e = t848;
    *(uint8_t*)0x7fff001fef7d = t849;
    *(uint8_t*)0x7fff001fef7c = t850;
    *(uint8_t*)0x7fff001fef7b = t851;
    *(uint8_t*)0x7fff001fef7a = t852;
    *(uint8_t*)0x7fff001fef79 = t853;
    *(uint64_t*)0x7fff001fef78 = v13399;

    // 0x18071496f: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t854;
    *(uint8_t*)0x7fff001fefb6 = t855;
    *(uint8_t*)0x7fff001fefb5 = t856;
    *(uint8_t*)0x7fff001fefb4 = t857;
    *(uint8_t*)0x7fff001fefb3 = t858;
    *(uint8_t*)0x7fff001fefb2 = t859;
    *(uint8_t*)0x7fff001fefb1 = t860;
    *(uint64_t*)0x7fff001fefb0 = v14458;

    // 0x1807149a5: mov qword ptr [r10 + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v14569;

    // 0x1807149ac: mov qword ptr [r10 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v14561;

    // 0x180714a00: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t861;
    *(uint8_t*)0x7fff001fefde = t862;
    *(uint8_t*)0x7fff001fefdd = t863;
    *(uint8_t*)0x7fff001fefdc = t864;
    *(uint8_t*)0x7fff001fefdb = t865;
    *(uint8_t*)0x7fff001fefda = t866;
    *(uint8_t*)0x7fff001fefd9 = t867;
    *(uint64_t*)0x7fff001fefd8 = v14661;

    // 0x180714a14: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t868;
    *(uint8_t*)0x7fff001fefe6 = t869;
    *(uint8_t*)0x7fff001fefe5 = t870;
    *(uint8_t*)0x7fff001fefe4 = t871;
    *(uint8_t*)0x7fff001fefe3 = t872;
    *(uint8_t*)0x7fff001fefe2 = t873;
    *(uint8_t*)0x7fff001fefe1 = t874;
    *(uint64_t*)0x7fff001fefe0 = v14682;

    // 0x180205994: push r15
    *(uint8_t*)0x7fff001feff7 = t875;
    *(uint8_t*)0x7fff001feff6 = t876;
    *(uint8_t*)0x7fff001feff5 = t877;
    *(uint8_t*)0x7fff001feff4 = t878;
    *(uint8_t*)0x7fff001feff3 = t879;
    *(uint8_t*)0x7fff001feff2 = t880;
    *(uint8_t*)0x7fff001feff1 = t881;
    *(uint64_t*)0x7fff001feff0 = v14947;

    // 0x180205996: push r14
    *(uint8_t*)0x7fff001fefef = t882;
    *(uint8_t*)0x7fff001fefee = t883;
    *(uint8_t*)0x7fff001fefed = t884;
    *(uint8_t*)0x7fff001fefec = t885;
    *(uint8_t*)0x7fff001fefeb = t886;
    *(uint8_t*)0x7fff001fefea = t887;
    *(uint8_t*)0x7fff001fefe9 = t888;
    *(uint64_t*)0x7fff001fefe8 = v14951;

    // 0x180205998: push r13
    *(uint8_t*)0x7fff001fefe7 = t889;
    *(uint8_t*)0x7fff001fefe6 = t890;
    *(uint8_t*)0x7fff001fefe5 = t891;
    *(uint8_t*)0x7fff001fefe4 = t892;
    *(uint8_t*)0x7fff001fefe3 = t893;
    *(uint8_t*)0x7fff001fefe2 = t894;
    *(uint8_t*)0x7fff001fefe1 = t895;
    *(uint64_t*)0x7fff001fefe0 = v14971;

    // 0x18020599a: push r12
    *(uint64_t*)0x7fff001fefd8 = v14961;

    // 0x18020599c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t896;
    *(uint8_t*)0x7fff001fefd6 = t897;
    *(uint8_t*)0x7fff001fefd5 = t898;
    *(uint8_t*)0x7fff001fefd4 = t899;
    *(uint8_t*)0x7fff001fefd3 = t900;
    *(uint8_t*)0x7fff001fefd2 = t901;
    *(uint8_t*)0x7fff001fefd1 = t902;
    *(uint64_t*)0x7fff001fefd0 = v14967;

    // 0x18020599d: push rdi
    *(uint8_t*)0x7fff001fefcf = t903;
    *(uint8_t*)0x7fff001fefce = t904;
    *(uint8_t*)0x7fff001fefcd = t905;
    *(uint8_t*)0x7fff001fefcc = t906;
    *(uint8_t*)0x7fff001fefcb = t907;
    *(uint8_t*)0x7fff001fefca = t908;
    *(uint8_t*)0x7fff001fefc9 = t909;
    *(uint64_t*)0x7fff001fefc8 = v14925;

    // 0x18020599e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t910;
    *(uint8_t*)0x7fff001fefc6 = t911;
    *(uint8_t*)0x7fff001fefc5 = t912;
    *(uint8_t*)0x7fff001fefc4 = t913;
    *(uint8_t*)0x7fff001fefc3 = t914;
    *(uint8_t*)0x7fff001fefc2 = t915;
    *(uint8_t*)0x7fff001fefc1 = t916;
    *(uint64_t*)0x7fff001fefc0 = v14981;

    // 0x18020599f: push rbx
    *(uint8_t*)0x7fff001fefbf = t917;
    *(uint8_t*)0x7fff001fefbe = t918;
    *(uint8_t*)0x7fff001fefbd = t919;
    *(uint8_t*)0x7fff001fefbc = t920;
    *(uint8_t*)0x7fff001fefbb = t921;
    *(uint8_t*)0x7fff001fefba = t922;
    *(uint8_t*)0x7fff001fefb9 = t923;
    *(uint64_t*)0x7fff001fefb8 = v14959;

    // 0x1802059cc: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t924;
    *(uint8_t*)0x7fff001fee4e = t925;
    *(uint8_t*)0x7fff001fee4d = t926;
    *(uint8_t*)0x7fff001fee4c = t927;
    *(uint8_t*)0x7fff001fee4b = t928;
    *(uint8_t*)0x7fff001fee4a = t929;
    *(uint8_t*)0x7fff001fee49 = t930;
    *(uint64_t*)0x7fff001fee48 = v15167;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v15109;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v15236;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t931;
    *(uint8_t*)0x7fff001fee7e = t932;
    *(uint8_t*)0x7fff001fee7d = t933;
    *(uint8_t*)0x7fff001fee7c = t934;
    *(uint8_t*)0x7fff001fee7b = t935;
    *(uint8_t*)0x7fff001fee7a = t936;
    *(uint8_t*)0x7fff001fee79 = t937;
    *(uint64_t*)0x7fff001fee78 = v15135;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v15250;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t938;
    *(uint8_t*)0x7fff001fee26 = t939;
    *(uint8_t*)0x7fff001fee25 = t940;
    *(uint8_t*)0x7fff001fee24 = t941;
    *(uint8_t*)0x7fff001fee23 = t942;
    *(uint8_t*)0x7fff001fee22 = t943;
    *(uint8_t*)0x7fff001fee21 = t944;
    *(uint64_t*)0x7fff001fee20 = v15161;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v15361;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t945;
    *(uint8_t*)0x7fff001feebe = t946;
    *(uint8_t*)0x7fff001feebd = t947;
    *(uint8_t*)0x7fff001feebc = t948;
    *(uint8_t*)0x7fff001feebb = t949;
    *(uint8_t*)0x7fff001feeba = t950;
    *(uint8_t*)0x7fff001feeb9 = t951;
    *(uint64_t*)0x7fff001feeb8 = v15128;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t952;
    *(uint8_t*)0x7fff001feec6 = t953;
    *(uint8_t*)0x7fff001feec5 = t954;
    *(uint8_t*)0x7fff001feec4 = t955;
    *(uint8_t*)0x7fff001feec3 = t956;
    *(uint8_t*)0x7fff001feec2 = t957;
    *(uint8_t*)0x7fff001feec1 = t958;
    *(uint64_t*)0x7fff001feec0 = v14941;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v14943;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t959;
    *(uint8_t*)0x7fff001feee6 = t960;
    *(uint8_t*)0x7fff001feee5 = t961;
    *(uint8_t*)0x7fff001feee4 = t962;
    *(uint8_t*)0x7fff001feee3 = t963;
    *(uint8_t*)0x7fff001feee2 = t964;
    *(uint8_t*)0x7fff001feee1 = t965;
    *(uint64_t*)0x7fff001feee0 = v15182;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t966;
    *(uint8_t*)0x7fff001feefe = t967;
    *(uint8_t*)0x7fff001feefd = t968;
    *(uint8_t*)0x7fff001feefc = t969;
    *(uint8_t*)0x7fff001feefb = t970;
    *(uint8_t*)0x7fff001feefa = t971;
    *(uint8_t*)0x7fff001feef9 = t972;
    *(uint64_t*)0x7fff001feef8 = v15179;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v15377;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v15525;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t973;
    *(uint8_t*)0x7fff001fef0e = t974;
    *(uint8_t*)0x7fff001fef0d = t975;
    *(uint8_t*)0x7fff001fef0c = t976;
    *(uint8_t*)0x7fff001fef0b = t977;
    *(uint8_t*)0x7fff001fef0a = t978;
    *(uint8_t*)0x7fff001fef09 = t979;
    *(uint64_t*)0x7fff001fef08 = v14953;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t980;
    *(uint8_t*)0x7fff001fef36 = t981;
    *(uint8_t*)0x7fff001fef35 = t982;
    *(uint8_t*)0x7fff001fef34 = t983;
    *(uint8_t*)0x7fff001fef33 = t984;
    *(uint8_t*)0x7fff001fef32 = t985;
    *(uint8_t*)0x7fff001fef31 = t986;
    *(uint64_t*)0x7fff001fef30 = v15374;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v15173;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t987;
    *(uint8_t*)0x7fff001fef66 = t988;
    *(uint8_t*)0x7fff001fef65 = t989;
    *(uint8_t*)0x7fff001fef64 = t990;
    *(uint8_t*)0x7fff001fef63 = t991;
    *(uint8_t*)0x7fff001fef62 = t992;
    *(uint8_t*)0x7fff001fef61 = t993;
    *(uint64_t*)0x7fff001fef60 = v15170;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t994;
    *(uint8_t*)0x7fff001fef7e = t995;
    *(uint8_t*)0x7fff001fef7d = t996;
    *(uint8_t*)0x7fff001fef7c = t997;
    *(uint8_t*)0x7fff001fef7b = t998;
    *(uint8_t*)0x7fff001fef7a = t999;
    *(uint8_t*)0x7fff001fef79 = t1000;
    *(uint64_t*)0x7fff001fef78 = v15176;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v15538;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1001;
    *(uint8_t*)0x7fff001fefbe = t1002;
    *(uint8_t*)0x7fff001fefbd = t1003;
    *(uint8_t*)0x7fff001fefbc = t1004;
    *(uint8_t*)0x7fff001fefbb = t1005;
    *(uint8_t*)0x7fff001fefba = t1006;
    *(uint8_t*)0x7fff001fefb9 = t1007;
    *(uint64_t*)0x7fff001fefb8 = v15164;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v14985;

    // 0x1803c2303: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v15804;

    // 0x18017265c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v15837;

    // 0x18017266a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15856;

    // 0x18017267c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v15869;

    // 0x18017268e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v15882;

    // 0x1801726a3: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v15897;

    // 0x18078faf7: push rbp
    *(uint8_t*)0x7fff001fee37 = t1001;
    *(uint8_t*)0x7fff001fee36 = t1002;
    *(uint8_t*)0x7fff001fee35 = t1003;
    *(uint8_t*)0x7fff001fee34 = t1004;
    *(uint8_t*)0x7fff001fee33 = t1005;
    *(uint8_t*)0x7fff001fee32 = t1006;
    *(uint8_t*)0x7fff001fee31 = t1007;
    *(uint64_t*)0x7fff001fee30 = v15164;

    // 0x18078fb2b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9a4db3f20a568b8f;

    // 0x18078fb32: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15988;

    // 0x18078fb45: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9a4db3f20a568b90;

    // 0x18078fb56: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v15958;

    // 0x18078fb7e: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4f2455009d018aad;

    // 0x18078fb92: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4f2455009d018aae;

    // 0x18078fbca: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xf966aa84a0aade94;

    // 0x18078fbd9: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v16156;

    // 0x18078fca7: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x94;
    *(uint8_t*)0x7fff001fed4e = 0xd0;
    *(uint8_t*)0x7fff001fed4d = 0x49;
    *(uint8_t*)0x7fff001fed4c = 0xbb;
    *(uint8_t*)0x7fff001fed4b = 0x13;
    *(uint8_t*)0x7fff001fed4a = 0x31;
    *(uint8_t*)0x7fff001fed49 = 0x11;
    *(uint64_t*)0x7fff001fed48 = v16334;

    // 0x18078fcd2: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v16471;

    // 0x18078fcec: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t1008;
    *(uint8_t*)0x7fff001fed56 = t1009;
    *(uint8_t*)0x7fff001fed55 = t1010;
    *(uint8_t*)0x7fff001fed54 = t1011;
    *(uint8_t*)0x7fff001fed53 = t1012;
    *(uint8_t*)0x7fff001fed52 = t1013;
    *(uint8_t*)0x7fff001fed51 = t1014;
    *(uint64_t*)0x7fff001fed50 = v16490;

    // 0x18078fd45: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xed92ff1d5deea64c;

    // 0x18078fd55: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v16613;

    // 0x18078fe23: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v16845;

    // 0x18078fe42: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16639;

    // 0x18078fe7a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x84b6bd90dff2deb0;

    // 0x18078fe81: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v16966;

    // 0x18078fe8a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t1015;
    *(uint8_t*)0x7fff001fee16 = t1016;
    *(uint8_t*)0x7fff001fee15 = t1017;
    *(uint8_t*)0x7fff001fee14 = t1018;
    *(uint8_t*)0x7fff001fee13 = t1019;
    *(uint8_t*)0x7fff001fee12 = t1020;
    *(uint8_t*)0x7fff001fee11 = t1021;
    *(uint64_t*)0x7fff001fee10 = v16979;

    // 0x18078fe93: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t1022;
    *(uint8_t*)0x7fff001fed9e = t1023;
    *(uint8_t*)0x7fff001fed9d = t1024;
    *(uint8_t*)0x7fff001fed9c = t1025;
    *(uint8_t*)0x7fff001fed9b = t1026;
    *(uint8_t*)0x7fff001fed9a = t1027;
    *(uint8_t*)0x7fff001fed99 = t1028;
    *(uint64_t*)0x7fff001fed98 = v16992;

    // 0x18078fea2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t1029;
    *(uint8_t*)0x7fff001fed8e = t1030;
    *(uint8_t*)0x7fff001fed8d = t1031;
    *(uint8_t*)0x7fff001fed8c = t1032;
    *(uint8_t*)0x7fff001fed8b = t1033;
    *(uint8_t*)0x7fff001fed8a = t1034;
    *(uint8_t*)0x7fff001fed89 = t1035;
    *(uint64_t*)0x7fff001fed88 = v17005;

    // 0x18078feb1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v17018;

    // 0x18078fec0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t1036;
    *(uint8_t*)0x7fff001fed76 = t1037;
    *(uint8_t*)0x7fff001fed75 = t1038;
    *(uint8_t*)0x7fff001fed74 = t1039;
    *(uint8_t*)0x7fff001fed73 = t1040;
    *(uint8_t*)0x7fff001fed72 = t1041;
    *(uint8_t*)0x7fff001fed71 = t1042;
    *(uint64_t*)0x7fff001fed70 = v17031;

    // 0x18078fecf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1043;
    *(uint8_t*)0x7fff001fee26 = t1044;
    *(uint8_t*)0x7fff001fee25 = t1045;
    *(uint8_t*)0x7fff001fee24 = t1046;
    *(uint8_t*)0x7fff001fee23 = t1047;
    *(uint8_t*)0x7fff001fee22 = t1048;
    *(uint8_t*)0x7fff001fee21 = t1049;
    *(uint64_t*)0x7fff001fee20 = v17044;

    // 0x18078fedb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x1a;
    *(uint8_t*)0x7fff001fed6e = 0x4f;
    *(uint8_t*)0x7fff001fed6d = 0x53;
    *(uint8_t*)0x7fff001fed6c = 0xa4;
    *(uint8_t*)0x7fff001fed6b = 0x4b;
    *(uint8_t*)0x7fff001fed6a = 0x92;
    *(uint8_t*)0x7fff001fed69 = 0x4e;
    *(uint64_t*)0x7fff001fed68 = v17057;

    // 0x18078feea: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x71;
    *(uint8_t*)0x7fff001fed96 = 0x55;
    *(uint8_t*)0x7fff001fed95 = 0x46;
    *(uint8_t*)0x7fff001fed94 = 0x86;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0x29;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v17070;

    // 0x18078fef9: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v17083;

    // 0x18078ff3e: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v17146;

    // 0x18078ff4f: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xa6;
    *(uint8_t*)0x7fff001fed66 = 0xe1;
    *(uint8_t*)0x7fff001fed65 = 0x13;
    *(uint8_t*)0x7fff001fed64 = 0x89;
    *(uint8_t*)0x7fff001fed63 = 0x95;
    *(uint8_t*)0x7fff001fed62 = 0x2f;
    *(uint8_t*)0x7fff001fed61 = 0x9b;
    *(uint64_t*)0x7fff001fed60 = v17175;

    // 0x18078ffde: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v17344;

    // 0x18079001e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v17424;

    // 0x180790022: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v15960;

    // 0x180790045: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17485;

    // 0x18079006c: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v17098;

    // 0x1807900af: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v17606;

    // 0x1807901c6: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v17930;

    // 0x18079020f: cmp r13, rax
    *(bytes<0>*)<sym> = t1050;

    // 0x18079027b: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v18044;

    // 0x180790289: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v18185;

    // 0x1807902a6: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v18229;

    // 0x1807902b3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v18251;

    // 0x1807902ed: mov qword ptr [r10], rsi
    *(uint64_t*)0x7fff001fee40 = v18193;

    // 0x1807902f3: mov qword ptr [r10 + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v18356;

    // 0x18079030b: mov qword ptr [r10 + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v18396;

    // 0x180790319: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v18424;

    // 0x18079039d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v18566;

    // 0x1807903b5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v18599;

    // 0x1807903d4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v18634;

    // 0x1807903f3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v18669;

    // 0x180790451: mov qword ptr [r11 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t1051;
    *(uint8_t*)0x7fff001feec6 = t1052;
    *(uint8_t*)0x7fff001feec5 = t1053;
    *(uint8_t*)0x7fff001feec4 = t1054;
    *(uint8_t*)0x7fff001feec3 = t1055;
    *(uint8_t*)0x7fff001feec2 = t1056;
    *(uint8_t*)0x7fff001feec1 = t1057;
    *(uint64_t*)0x7fff001feec0 = v18796;

    // 0x1807904a9: mov qword ptr [r11 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t1058;
    *(uint8_t*)0x7fff001feee6 = t1059;
    *(uint8_t*)0x7fff001feee5 = t1060;
    *(uint8_t*)0x7fff001feee4 = t1061;
    *(uint8_t*)0x7fff001feee3 = t1062;
    *(uint8_t*)0x7fff001feee2 = t1063;
    *(uint8_t*)0x7fff001feee1 = t1064;
    *(uint64_t*)0x7fff001feee0 = v18881;

    // 0x1807904e0: mov qword ptr [r14 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v18945;

    // 0x18079051f: mov qword ptr [r14 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t1065;
    *(uint8_t*)0x7fff001fef66 = t1066;
    *(uint8_t*)0x7fff001fef65 = t1067;
    *(uint8_t*)0x7fff001fef64 = t1068;
    *(uint8_t*)0x7fff001fef63 = t1069;
    *(uint8_t*)0x7fff001fef62 = t1070;
    *(uint8_t*)0x7fff001fef61 = t1071;
    *(uint64_t*)0x7fff001fef60 = v19009;

    // 0x1807905a1: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v19159;

    // 0x1807905cc: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v19194;

    // 0x180790610: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v19265;

    // 0x18079062c: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v19294;

    // 0x180205b60: push r15
    *(uint8_t*)0x7fff001feff7 = t1072;
    *(uint8_t*)0x7fff001feff6 = t1073;
    *(uint8_t*)0x7fff001feff5 = t1074;
    *(uint8_t*)0x7fff001feff4 = t1075;
    *(uint8_t*)0x7fff001feff3 = t1076;
    *(uint8_t*)0x7fff001feff2 = t1077;
    *(uint8_t*)0x7fff001feff1 = t1078;
    *(uint64_t*)0x7fff001feff0 = v19481;

    // 0x180205b62: push r14
    *(uint8_t*)0x7fff001fefef = t1079;
    *(uint8_t*)0x7fff001fefee = t1080;
    *(uint8_t*)0x7fff001fefed = t1081;
    *(uint8_t*)0x7fff001fefec = t1082;
    *(uint8_t*)0x7fff001fefeb = t1083;
    *(uint8_t*)0x7fff001fefea = t1084;
    *(uint8_t*)0x7fff001fefe9 = t1085;
    *(uint64_t*)0x7fff001fefe8 = v19485;

    // 0x180205b64: push r13
    *(uint8_t*)0x7fff001fefe7 = t1086;
    *(uint8_t*)0x7fff001fefe6 = t1087;
    *(uint8_t*)0x7fff001fefe5 = t1088;
    *(uint8_t*)0x7fff001fefe4 = t1089;
    *(uint8_t*)0x7fff001fefe3 = t1090;
    *(uint8_t*)0x7fff001fefe2 = t1091;
    *(uint8_t*)0x7fff001fefe1 = t1092;
    *(uint64_t*)0x7fff001fefe0 = v19505;

    // 0x180205b66: push r12
    *(uint64_t*)0x7fff001fefd8 = v19495;

    // 0x180205b68: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1093;
    *(uint8_t*)0x7fff001fefd6 = t1094;
    *(uint8_t*)0x7fff001fefd5 = t1095;
    *(uint8_t*)0x7fff001fefd4 = t1096;
    *(uint8_t*)0x7fff001fefd3 = t1097;
    *(uint8_t*)0x7fff001fefd2 = t1098;
    *(uint8_t*)0x7fff001fefd1 = t1099;
    *(uint64_t*)0x7fff001fefd0 = v19501;

    // 0x180205b69: push rdi
    *(uint64_t*)0x7fff001fefc8 = v19459;

    // 0x180205b6a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1100;
    *(uint8_t*)0x7fff001fefc6 = t1101;
    *(uint8_t*)0x7fff001fefc5 = t1102;
    *(uint8_t*)0x7fff001fefc4 = t1103;
    *(uint8_t*)0x7fff001fefc3 = t1104;
    *(uint8_t*)0x7fff001fefc2 = t1105;
    *(uint8_t*)0x7fff001fefc1 = t1106;
    *(uint64_t*)0x7fff001fefc0 = v19493;

    // 0x180205b97: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint64_t*)0x7fff001fee48 = v19686;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v19631;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v19755;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fee78 = v19657;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v19769;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1107;
    *(uint8_t*)0x7fff001fee26 = t1108;
    *(uint8_t*)0x7fff001fee25 = t1109;
    *(uint8_t*)0x7fff001fee24 = t1110;
    *(uint8_t*)0x7fff001fee23 = t1111;
    *(uint8_t*)0x7fff001fee22 = t1112;
    *(uint8_t*)0x7fff001fee21 = t1113;
    *(uint64_t*)0x7fff001fee20 = v19683;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v19880;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001feeb8 = v19650;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t1114;
    *(uint8_t*)0x7fff001feec6 = t1115;
    *(uint8_t*)0x7fff001feec5 = t1116;
    *(uint8_t*)0x7fff001feec4 = t1117;
    *(uint8_t*)0x7fff001feec3 = t1118;
    *(uint8_t*)0x7fff001feec2 = t1119;
    *(uint8_t*)0x7fff001feec1 = t1120;
    *(uint64_t*)0x7fff001feec0 = v19475;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v19477;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t1121;
    *(uint8_t*)0x7fff001feee6 = t1122;
    *(uint8_t*)0x7fff001feee5 = t1123;
    *(uint8_t*)0x7fff001feee4 = t1124;
    *(uint8_t*)0x7fff001feee3 = t1125;
    *(uint8_t*)0x7fff001feee2 = t1126;
    *(uint8_t*)0x7fff001feee1 = t1127;
    *(uint64_t*)0x7fff001feee0 = v19701;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t1128;
    *(uint8_t*)0x7fff001feefe = t1129;
    *(uint8_t*)0x7fff001feefd = t1130;
    *(uint8_t*)0x7fff001feefc = t1131;
    *(uint8_t*)0x7fff001feefb = t1132;
    *(uint8_t*)0x7fff001feefa = t1133;
    *(uint8_t*)0x7fff001feef9 = t1134;
    *(uint64_t*)0x7fff001feef8 = v19698;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v19896;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v20044;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1135;
    *(uint8_t*)0x7fff001fef0e = t1136;
    *(uint8_t*)0x7fff001fef0d = t1137;
    *(uint8_t*)0x7fff001fef0c = t1138;
    *(uint8_t*)0x7fff001fef0b = t1139;
    *(uint8_t*)0x7fff001fef0a = t1140;
    *(uint8_t*)0x7fff001fef09 = t1141;
    *(uint64_t*)0x7fff001fef08 = v19487;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t1142;
    *(uint8_t*)0x7fff001fef36 = t1143;
    *(uint8_t*)0x7fff001fef35 = t1144;
    *(uint8_t*)0x7fff001fef34 = t1145;
    *(uint8_t*)0x7fff001fef33 = t1146;
    *(uint8_t*)0x7fff001fef32 = t1147;
    *(uint8_t*)0x7fff001fef31 = t1148;
    *(uint64_t*)0x7fff001fef30 = v19893;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v19692;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t1149;
    *(uint8_t*)0x7fff001fef66 = t1150;
    *(uint8_t*)0x7fff001fef65 = t1151;
    *(uint8_t*)0x7fff001fef64 = t1152;
    *(uint8_t*)0x7fff001fef63 = t1153;
    *(uint8_t*)0x7fff001fef62 = t1154;
    *(uint8_t*)0x7fff001fef61 = t1155;
    *(uint64_t*)0x7fff001fef60 = v19689;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t1156;
    *(uint8_t*)0x7fff001fef7e = t1157;
    *(uint8_t*)0x7fff001fef7d = t1158;
    *(uint8_t*)0x7fff001fef7c = t1159;
    *(uint8_t*)0x7fff001fef7b = t1160;
    *(uint8_t*)0x7fff001fef7a = t1161;
    *(uint8_t*)0x7fff001fef79 = t1162;
    *(uint64_t*)0x7fff001fef78 = v19695;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v20057;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1163;
    *(uint8_t*)0x7fff001fefbe = t1164;
    *(uint8_t*)0x7fff001fefbd = t1165;
    *(uint8_t*)0x7fff001fefbc = t1166;
    *(uint8_t*)0x7fff001fefbb = t1167;
    *(uint8_t*)0x7fff001fefba = t1168;
    *(uint8_t*)0x7fff001fefb9 = t1169;
    *(uint64_t*)0x7fff001fefb8 = v19515;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v19519;

    // 0x1803c01f3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v20323;

    // 0x18002862d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v20356;

    // 0x18002863e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v20377;

    // 0x18079fd56: push rbp
    *(uint8_t*)0x7fff001fee37 = t1163;
    *(uint8_t*)0x7fff001fee36 = t1164;
    *(uint8_t*)0x7fff001fee35 = t1165;
    *(uint8_t*)0x7fff001fee34 = t1166;
    *(uint8_t*)0x7fff001fee33 = t1167;
    *(uint8_t*)0x7fff001fee32 = t1168;
    *(uint8_t*)0x7fff001fee31 = t1169;
    *(uint64_t*)0x7fff001fee30 = v19515;

    // 0x18079fe17: mov qword ptr [rsp + 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20442;

    // 0x18079fe95: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1b386746d803b35c;

    // 0x18079fea2: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20794;

    // 0x18079feb7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8feecfa6183175a0;

    // 0x18079fecd: mov qword ptr [rsp + 0x20], rsi
    *(uint64_t*)0x7fff001fedc0 = v20839;

    // 0x18079ff9a: mov qword ptr [rsp + 0x88], r15
    *(uint8_t*)0x7fff001fee2f = t1170;
    *(uint8_t*)0x7fff001fee2e = t1171;
    *(uint8_t*)0x7fff001fee2d = t1172;
    *(uint8_t*)0x7fff001fee2c = t1173;
    *(uint8_t*)0x7fff001fee2b = t1174;
    *(uint8_t*)0x7fff001fee2a = t1175;
    *(uint8_t*)0x7fff001fee29 = t1176;
    *(uint64_t*)0x7fff001fee28 = v20865;

    // 0x18079ffdb: cmp r10, rcx
    *(bytes<0>*)<sym> = t1177;

    // 0x18079ffe8: movzx ecx, dl
    *(bytes<0>*)<sym> = t1178;
    *(bytes<0>*)<sym> = t1179;

    // 0x18079ffeb: and r8d, ecx
    *(bytes<0>*)<sym> = t1180;

    // 0x18079fff1: mov qword ptr [rsp + 0x80], r8
    *(uint8_t*)0x7fff001fee27 = t1181;
    *(uint8_t*)0x7fff001fee26 = t1182;
    *(uint8_t*)0x7fff001fee25 = t1183;
    *(uint8_t*)0x7fff001fee24 = t1184;
    *(uint8_t*)0x7fff001fee23 = t1185;
    *(uint8_t*)0x7fff001fee22 = t1186;
    *(uint8_t*)0x7fff001fee21 = t1187;
    *(uint64_t*)0x7fff001fee20 = v21166;

    // 0x1807a0014: mov qword ptr [rsp + 0x38], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v20319;

    // 0x1807a002d: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fee17 = t1188;
    *(uint8_t*)0x7fff001fee16 = t1189;
    *(uint8_t*)0x7fff001fee15 = t1190;
    *(uint8_t*)0x7fff001fee14 = t1191;
    *(uint8_t*)0x7fff001fee13 = t1192;
    *(uint8_t*)0x7fff001fee12 = t1193;
    *(uint8_t*)0x7fff001fee11 = t1194;
    *(uint64_t*)0x7fff001fee10 = v21248;

    // 0x1807a0056: cmp r14, rax
    *(bytes<0>*)<sym> = 0x158168a47331a37d;

    // 0x1807a006a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x158168a47331a37e;

    // 0x1807a0103: mov qword ptr [rsp], rcx
    *(uint64_t*)0x7fff001feda0 = v21490;

    // 0x1807a011e: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001feda8 = v21530;

    // 0x1807a0123: mov qword ptr [rsp + 0x40], r14
    *(uint8_t*)0x7fff001fede7 = 0xb1;
    *(uint8_t*)0x7fff001fede6 = 0x71;
    *(uint8_t*)0x7fff001fede5 = 0xc2;
    *(uint8_t*)0x7fff001fede4 = 0x34;
    *(uint8_t*)0x7fff001fede3 = 0xf8;
    *(uint8_t*)0x7fff001fede2 = 0xa2;
    *(uint8_t*)0x7fff001fede1 = 0x47;
    *(uint64_t*)0x7fff001fede0 = v20760;

    // 0x1807a0138: mov qword ptr [rsp + 0x60], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21572;

    // 0x1807a01c4: mov qword ptr [rsp + 0x58], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21740;

    // 0x1807a01f9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1017500d06eb7b10;

    // 0x1807a02ea: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22088;

    // 0x1807a036a: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fedcf = 0x47;
    *(uint8_t*)0x7fff001fedce = 0x92;
    *(uint8_t*)0x7fff001fedcd = 0xf2;
    *(uint8_t*)0x7fff001fedcc = 0x78;
    *(uint8_t*)0x7fff001fedcb = 0x85;
    *(uint8_t*)0x7fff001fedca = 0xc;
    *(uint8_t*)0x7fff001fedc9 = 0x2b;
    *(uint64_t*)0x7fff001fedc8 = v22252;

    // 0x1807a038c: mov qword ptr [rsp + 0x78], r9
    *(uint8_t*)0x7fff001fee1f = t1195;
    *(uint8_t*)0x7fff001fee1e = t1196;
    *(uint8_t*)0x7fff001fee1d = t1197;
    *(uint8_t*)0x7fff001fee1c = t1198;
    *(uint8_t*)0x7fff001fee1b = t1199;
    *(uint8_t*)0x7fff001fee1a = t1200;
    *(uint8_t*)0x7fff001fee19 = t1201;
    *(uint64_t*)0x7fff001fee18 = v22297;

    // 0x1807a03a1: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fedc7 = t1202;
    *(uint8_t*)0x7fff001fedc6 = t1203;
    *(uint8_t*)0x7fff001fedc5 = t1204;
    *(uint8_t*)0x7fff001fedc4 = t1205;
    *(uint8_t*)0x7fff001fedc3 = t1206;
    *(uint8_t*)0x7fff001fedc2 = t1207;
    *(uint8_t*)0x7fff001fedc1 = t1208;
    *(uint64_t*)0x7fff001fedc0 = v22320;

    // 0x1807a03c1: mov qword ptr [rsp + 0x30], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22291;

    // 0x1807a03d1: mov qword ptr [rsp + 0x68], rdx
    *(uint8_t*)0x7fff001fee0f = t1209;
    *(uint8_t*)0x7fff001fee0e = t1210;
    *(uint8_t*)0x7fff001fee0d = t1211;
    *(uint8_t*)0x7fff001fee0c = t1212;
    *(uint8_t*)0x7fff001fee0b = t1213;
    *(uint8_t*)0x7fff001fee0a = t1214;
    *(uint8_t*)0x7fff001fee09 = t1215;
    *(uint64_t*)0x7fff001fee08 = v22387;

    // 0x1807a0414: mov qword ptr [rsp], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v22459;

    // 0x1807a0423: mov qword ptr [rsp + 8], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v22474;

    // 0x1807a0428: mov qword ptr [rdi], r9
    *(uint8_t*)0x7fff001fee47 = t1195;
    *(uint8_t*)0x7fff001fee46 = t1196;
    *(uint8_t*)0x7fff001fee45 = t1197;
    *(uint8_t*)0x7fff001fee44 = t1198;
    *(uint8_t*)0x7fff001fee43 = t1199;
    *(uint8_t*)0x7fff001fee42 = t1200;
    *(uint8_t*)0x7fff001fee41 = t1201;
    *(uint64_t*)0x7fff001fee40 = v22297;

    // 0x1807a042b: mov qword ptr [rdi + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v22432;

    // 0x1807a043d: mov qword ptr [rsp + 0x10], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22527;

    // 0x1807a0462: mov qword ptr [rdi + 0x38], rdx
    *(uint64_t*)0x7fff001fee78 = v22561;

    // 0x1807a0525: mov qword ptr [r9 + 0x78], rsi
    *(uint64_t*)0x7fff001feeb8 = v22779;

    // 0x1807a0616: mov qword ptr [r12 + 0x80], rbp
    *(uint8_t*)0x7fff001feec7 = t1216;
    *(uint8_t*)0x7fff001feec6 = t1217;
    *(uint8_t*)0x7fff001feec5 = t1218;
    *(uint8_t*)0x7fff001feec4 = t1219;
    *(uint8_t*)0x7fff001feec3 = t1220;
    *(uint8_t*)0x7fff001feec2 = t1221;
    *(uint8_t*)0x7fff001feec1 = t1222;
    *(uint64_t*)0x7fff001feec0 = v23000;

    // 0x1807a0644: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t1223;
    *(uint8_t*)0x7fff001fef0e = t1224;
    *(uint8_t*)0x7fff001fef0d = t1225;
    *(uint8_t*)0x7fff001fef0c = t1226;
    *(uint8_t*)0x7fff001fef0b = t1227;
    *(uint8_t*)0x7fff001fef0a = t1228;
    *(uint8_t*)0x7fff001fef09 = t1229;
    *(uint64_t*)0x7fff001fef08 = v23037;

    // 0x1807a0672: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t1230;
    *(uint8_t*)0x7fff001fef66 = t1231;
    *(uint8_t*)0x7fff001fef65 = t1232;
    *(uint8_t*)0x7fff001fef64 = t1233;
    *(uint8_t*)0x7fff001fef63 = t1234;
    *(uint8_t*)0x7fff001fef62 = t1235;
    *(uint8_t*)0x7fff001fef61 = t1236;
    *(uint64_t*)0x7fff001fef60 = v23068;

    // 0x1807a068a: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1237;
    *(uint8_t*)0x7fff001fefde = t1238;
    *(uint8_t*)0x7fff001fefdd = t1239;
    *(uint8_t*)0x7fff001fefdc = t1240;
    *(uint8_t*)0x7fff001fefdb = t1241;
    *(uint8_t*)0x7fff001fefda = t1242;
    *(uint8_t*)0x7fff001fefd9 = t1243;
    *(uint64_t*)0x7fff001fefd8 = v23093;

    // 0x1807a06aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1244;
    *(uint8_t*)0x7fff001fefe6 = t1245;
    *(uint8_t*)0x7fff001fefe5 = t1246;
    *(uint8_t*)0x7fff001fefe4 = t1247;
    *(uint8_t*)0x7fff001fefe3 = t1248;
    *(uint8_t*)0x7fff001fefe2 = t1249;
    *(uint8_t*)0x7fff001fefe1 = t1250;
    *(uint64_t*)0x7fff001fefe0 = v23138;

    // 0x1803bda6e: call 0x180205b60
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x1803bda73;

    // 0x180205b60: push r15
    *(uint8_t*)0x7fff001feff7 = t1251;
    *(uint8_t*)0x7fff001feff6 = t1252;
    *(uint8_t*)0x7fff001feff5 = t1253;
    *(uint8_t*)0x7fff001feff4 = t1254;
    *(uint8_t*)0x7fff001feff3 = t1255;
    *(uint8_t*)0x7fff001feff2 = t1256;
    *(uint8_t*)0x7fff001feff1 = t1257;
    *(uint64_t*)0x7fff001feff0 = v23313;

    // 0x180205b62: push r14
    *(uint8_t*)0x7fff001fefef = t1258;
    *(uint8_t*)0x7fff001fefee = t1259;
    *(uint8_t*)0x7fff001fefed = t1260;
    *(uint8_t*)0x7fff001fefec = t1261;
    *(uint8_t*)0x7fff001fefeb = t1262;
    *(uint8_t*)0x7fff001fefea = t1263;
    *(uint8_t*)0x7fff001fefe9 = t1264;
    *(uint64_t*)0x7fff001fefe8 = v23317;

    // 0x180205b64: push r13
    *(uint8_t*)0x7fff001fefe7 = t1265;
    *(uint8_t*)0x7fff001fefe6 = t1266;
    *(uint8_t*)0x7fff001fefe5 = t1267;
    *(uint8_t*)0x7fff001fefe4 = t1268;
    *(uint8_t*)0x7fff001fefe3 = t1269;
    *(uint8_t*)0x7fff001fefe2 = t1270;
    *(uint8_t*)0x7fff001fefe1 = t1271;
    *(uint64_t*)0x7fff001fefe0 = v23337;

    // 0x180205b66: push r12
    *(uint64_t*)0x7fff001fefd8 = v23327;

    // 0x180205b68: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1272;
    *(uint8_t*)0x7fff001fefd6 = t1273;
    *(uint8_t*)0x7fff001fefd5 = t1274;
    *(uint8_t*)0x7fff001fefd4 = t1275;
    *(uint8_t*)0x7fff001fefd3 = t1276;
    *(uint8_t*)0x7fff001fefd2 = t1277;
    *(uint8_t*)0x7fff001fefd1 = t1278;
    *(uint64_t*)0x7fff001fefd0 = v23333;

    // 0x180205b69: push rdi
    *(uint64_t*)0x7fff001fefc8 = v23291;

    // 0x180205b6a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1279;
    *(uint8_t*)0x7fff001fefc6 = t1280;
    *(uint8_t*)0x7fff001fefc5 = t1281;
    *(uint8_t*)0x7fff001fefc4 = t1282;
    *(uint8_t*)0x7fff001fefc3 = t1283;
    *(uint8_t*)0x7fff001fefc2 = t1284;
    *(uint8_t*)0x7fff001fefc1 = t1285;
    *(uint64_t*)0x7fff001fefc0 = v23325;

    // 0x180205b97: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1803bda7b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x1803bda80;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v23518;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v23463;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v23587;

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
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v23489;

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
    *(uint8_t*)0x7fff001fee2b = 0x13;
    *(uint8_t*)0x7fff001fee2a = 0x31;
    *(uint8_t*)0x7fff001fee29 = 0x11;
    *(uint64_t*)0x7fff001fee28 = v23601;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1286;
    *(uint8_t*)0x7fff001fee26 = t1287;
    *(uint8_t*)0x7fff001fee25 = t1288;
    *(uint8_t*)0x7fff001fee24 = t1289;
    *(uint8_t*)0x7fff001fee23 = t1290;
    *(uint8_t*)0x7fff001fee22 = t1291;
    *(uint8_t*)0x7fff001fee21 = t1292;
    *(uint64_t*)0x7fff001fee20 = v23515;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v23712;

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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v23482;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t1293;
    *(uint8_t*)0x7fff001feec6 = t1294;
    *(uint8_t*)0x7fff001feec5 = t1295;
    *(uint8_t*)0x7fff001feec4 = t1296;
    *(uint8_t*)0x7fff001feec3 = t1297;
    *(uint8_t*)0x7fff001feec2 = t1298;
    *(uint8_t*)0x7fff001feec1 = t1299;
    *(uint64_t*)0x7fff001feec0 = v23307;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v23309;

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
    *(uint8_t*)0x7fff001feee7 = t1300;
    *(uint8_t*)0x7fff001feee6 = t1301;
    *(uint8_t*)0x7fff001feee5 = t1302;
    *(uint8_t*)0x7fff001feee4 = t1303;
    *(uint8_t*)0x7fff001feee3 = t1304;
    *(uint8_t*)0x7fff001feee2 = t1305;
    *(uint8_t*)0x7fff001feee1 = t1306;
    *(uint64_t*)0x7fff001feee0 = v23533;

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
    *(uint8_t*)0x7fff001feeff = t1307;
    *(uint8_t*)0x7fff001feefe = t1308;
    *(uint8_t*)0x7fff001feefd = t1309;
    *(uint8_t*)0x7fff001feefc = t1310;
    *(uint8_t*)0x7fff001feefb = t1311;
    *(uint8_t*)0x7fff001feefa = t1312;
    *(uint8_t*)0x7fff001feef9 = t1313;
    *(uint64_t*)0x7fff001feef8 = v23530;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v23728;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v23876;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1314;
    *(uint8_t*)0x7fff001fef0e = t1315;
    *(uint8_t*)0x7fff001fef0d = t1316;
    *(uint8_t*)0x7fff001fef0c = t1317;
    *(uint8_t*)0x7fff001fef0b = t1318;
    *(uint8_t*)0x7fff001fef0a = t1319;
    *(uint8_t*)0x7fff001fef09 = t1320;
    *(uint64_t*)0x7fff001fef08 = v23319;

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
    *(uint8_t*)0x7fff001fef37 = t1321;
    *(uint8_t*)0x7fff001fef36 = t1322;
    *(uint8_t*)0x7fff001fef35 = t1323;
    *(uint8_t*)0x7fff001fef34 = t1324;
    *(uint8_t*)0x7fff001fef33 = t1325;
    *(uint8_t*)0x7fff001fef32 = t1326;
    *(uint8_t*)0x7fff001fef31 = t1327;
    *(uint64_t*)0x7fff001fef30 = v23725;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v23524;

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
    *(uint8_t*)0x7fff001fef67 = t1328;
    *(uint8_t*)0x7fff001fef66 = t1329;
    *(uint8_t*)0x7fff001fef65 = t1330;
    *(uint8_t*)0x7fff001fef64 = t1331;
    *(uint8_t*)0x7fff001fef63 = t1332;
    *(uint8_t*)0x7fff001fef62 = t1333;
    *(uint8_t*)0x7fff001fef61 = t1334;
    *(uint64_t*)0x7fff001fef60 = v23521;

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
    *(uint8_t*)0x7fff001fef7f = t1335;
    *(uint8_t*)0x7fff001fef7e = t1336;
    *(uint8_t*)0x7fff001fef7d = t1337;
    *(uint8_t*)0x7fff001fef7c = t1338;
    *(uint8_t*)0x7fff001fef7b = t1339;
    *(uint8_t*)0x7fff001fef7a = t1340;
    *(uint8_t*)0x7fff001fef79 = t1341;
    *(uint64_t*)0x7fff001fef78 = v23527;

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
    *(uint64_t*)0x7fff001fefb0 = v23889;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1342;
    *(uint8_t*)0x7fff001fefbe = t1343;
    *(uint8_t*)0x7fff001fefbd = t1344;
    *(uint8_t*)0x7fff001fefbc = t1345;
    *(uint8_t*)0x7fff001fefbb = t1346;
    *(uint8_t*)0x7fff001fefba = t1347;
    *(uint8_t*)0x7fff001fefb9 = t1348;
    *(uint64_t*)0x7fff001fefb8 = v23347;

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
    *(uint64_t*)0x7fff001fefd0 = v23351;

    // 0x1803bda8a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v24155;

    // 0x180ce69d0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf0;
    *(uint8_t*)0x7fff001fee46 = 0x2e;
    *(uint8_t*)0x7fff001fee45 = 0x91;
    *(uint8_t*)0x7fff001fee44 = 0x5d;
    *(uint8_t*)0x7fff001fee43 = 0xe0;
    *(uint8_t*)0x7fff001fee42 = 0x6e;
    *(uint8_t*)0x7fff001fee41 = 0x33;
    *(uint64_t*)0x7fff001fee40 = v24188;

    // 0x180ce69e1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xf1;
    *(uint8_t*)0x7fff001fefde = 0x72;
    *(uint8_t*)0x7fff001fefdd = 0xae;
    *(uint8_t*)0x7fff001fefdc = 0x35;
    *(uint8_t*)0x7fff001fefdb = 0xb1;
    *(uint8_t*)0x7fff001fefda = 0xfd;
    *(uint8_t*)0x7fff001fefd9 = 0x80;
    *(uint64_t*)0x7fff001fefd8 = v24209;

    // 0x180ccc383: push rbp
    *(uint8_t*)0x7fff001fee37 = t1342;
    *(uint8_t*)0x7fff001fee36 = t1343;
    *(uint8_t*)0x7fff001fee35 = t1344;
    *(uint8_t*)0x7fff001fee34 = t1345;
    *(uint8_t*)0x7fff001fee33 = t1346;
    *(uint8_t*)0x7fff001fee32 = t1347;
    *(uint8_t*)0x7fff001fee31 = t1348;
    *(uint64_t*)0x7fff001fee30 = v23347;
```
