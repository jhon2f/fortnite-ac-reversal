# Devirtualized pseudocode — chain driver_14041d758

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041d758` |
| seed | `0x9646e4e224ae49ca` |
| insns_emulated | `4000` |
| expected_insns | `3421` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141410828` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3437 |
| raw mem_writes | 3268 |
| stmts after lifting | 6705 |
| constant-only writes before fold | 5041 |
| constant-only writes after fold  | 5041 |
| byte-stores coalesced | 349 |
| stmts killed by DCE | 3723 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x47e6ba43cc5a52f2
   rcx = 0xe
   rdx = 0xfbce895a2762ee47
   r12 = 0xc9062866371e9330
   r13 = 0x0
   rsp = 0x7fff001fecf8
   rip = 0x14141082b
```

## CSE common sub-expressions

```
    t1 = (v15687 * v3580)
    t2 = (v15695 ^ v15693)
    t3 = (v15699 * v15693)
    t4 = (v15710 >> 0x3c)
    t5 = (v15719 >> 0x20)
    t6 = (v15721 >> (zext<64>(extract<7:0>(v15712)) & 0x3f))
    t7 = (v15737 ^ v15735)
    t8 = (v15739 * v15735)
    t9 = (v15750 >> 0x3c)
   t10 = (v15759 >> 0x20)
   t11 = (v15761 >> (zext<64>(extract<7:0>(v15752)) & 0x3f))
   t12 = (v15728 ^ v15706)
   t13 = (v15775 * v15693)
   t14 = (v15768 ^ v15746)
   t15 = (v15786 * v15735)
   t16 = (v15782 ^ v15793)
   t17 = (v15804 + v15797)
   t18 = (v15816 ^ v15814)
   t19 = (v15818 * v15814)
   t20 = (v15829 >> 0x3c)
   t21 = (v15838 >> 0x20)
   t22 = (v15840 >> (zext<64>(extract<7:0>(v15831)) & 0x3f))
   t23 = (v15847 ^ v15825)
   t24 = (v15854 * v15814)
   t25 = (v15861 ^ v15793)
   t26 = (v15872 ^ v15865)
   t27 = (v15883 ^ v15881)
   t28 = (v15896 * v15881)
   t29 = (v15907 >> 0x3c)
   t30 = (v15916 >> 0x20)
   t31 = (v15918 >> (zext<64>(extract<7:0>(v15909)) & 0x3f))
   t32 = (v15925 ^ v15903)
   t33 = (v15932 * v15881)
   t34 = (v15939 ^ v15793)
   t35 = (v15950 ^ v15943)
   t36 = (v15952 | v15874)
   t37 = concat(0x0, ((v16010 == 1) ? 0x1 : 0x0))
   t38 = (v16016 ^ v16014)
   t39 = (v16018 * v16014)
   t40 = (v16029 >> 0x3c)
   t41 = (v16038 >> 0x20)
   t42 = (v16040 >> (zext<64>(extract<7:0>(v16031)) & 0x3f))
   t43 = (v16047 ^ v16025)
   t44 = (v16054 * v16014)
   t45 = (v16061 ^ v15793)
   t46 = concat(0x0, ((v16080 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v16086)
   t48 = (v15806 * v16094)
   t49 = (v16385 - v16370)
   t50 = (v16408 + v16370)
   t51 = (v16541 - v16533)
   t52 = (v16551 + v16543)
   t53 = (v16561 + v16533)
   t54 = (v16573 * v3567)
   t55 = (v16581 ^ v16579)
   t56 = (v16583 * v16579)
   t57 = (v16594 >> 0x3c)
   t58 = (v16603 >> 0x20)
   t59 = (v16605 >> (zext<64>(extract<7:0>(v16596)) & 0x3f))
   t60 = (v16612 ^ v16590)
   t61 = (v16628 ^ v16626)
   t62 = (v16630 * v16626)
   t63 = (v16641 >> 0x3c)
   t64 = (v16650 >> 0x20)
   t65 = (v16652 >> (zext<64>(extract<7:0>(v16643)) & 0x3f))
   t66 = (v16619 * v16579)
   t67 = (v16659 ^ v16637)
   t68 = (v16670 * v16626)
   t69 = (v16666 ^ v16677)
   t70 = (v16690 ^ v16688)
   t71 = (v16692 * v16688)
   t72 = (v16703 >> 0x3c)
   t73 = (v16712 >> 0x20)
   t74 = (v16714 >> (zext<64>(extract<7:0>(v16705)) & 0x3f))
   t75 = (v16728 ^ v16681)
   t76 = (v16721 ^ v16699)
   t77 = (v16737 * v16688)
   t78 = (v16744 ^ v16677)
   t79 = (v16755 ^ v16748)
   t80 = (v16757 | v16730)
   t81 = (v16773 ^ v16771)
   t82 = (v16775 * v16771)
   t83 = (v16786 >> 0x3c)
   t84 = (v16795 >> 0x20)
   t85 = (v16797 >> (zext<64>(extract<7:0>(v16788)) & 0x3f))
   t86 = (v16804 ^ v16782)
   t87 = (v16811 * v16771)
   t88 = (v16818 ^ v16677)
   t89 = (v16829 ^ v16822)
   t90 = (v16849 - v16565)
   t91 = (v16831 | v16764)
   t92 = concat(0x0, ((v16881 == 1) ? 0x1 : 0x0))
   t93 = (v16907 ^ v16905)
   t94 = (v16909 * v16905)
   t95 = (v16920 >> 0x3c)
   t96 = (v16929 >> 0x20)
   t97 = (v16931 >> (zext<64>(extract<7:0>(v16922)) & 0x3f))
   t98 = (v16938 ^ v16916)
   t99 = (v16945 * v16905)
  t100 = (v16952 ^ v16677)
  t101 = (v16974 - v16565)
  t102 = (v16992 + v16984)
  t103 = (v17006 ^ v17002)
  t104 = (v17008 * v17002)
  t105 = (v17019 >> 0x3c)
  t106 = (v17028 >> 0x20)
  t107 = (v17030 >> (zext<64>(extract<7:0>(v17021)) & 0x3f))
  t108 = (v17037 ^ v17015)
  t109 = (v17053 ^ v17051)
  t110 = (v17055 * v17051)
  t111 = (v17066 >> 0x3c)
  t112 = (v17075 >> 0x20)
  t113 = (v17077 >> (zext<64>(extract<7:0>(v17068)) & 0x3f))
  t114 = (v17044 * v17002)
  t115 = (v17084 ^ v17062)
  t116 = (v17095 * v17051)
  t117 = (v17102 ^ v17091)
  t118 = (v17115 ^ v17113)
  t119 = (v17117 * v17113)
  t120 = (v17128 >> 0x3c)
  t121 = (v17137 >> 0x20)
  t122 = (v17139 >> (zext<64>(extract<7:0>(v17130)) & 0x3f))
  t123 = (v17153 ^ v17106)
  t124 = (v17146 ^ v17124)
  t125 = (v17162 * v17113)
  t126 = (v17169 ^ v17091)
  t127 = (v17180 ^ v17173)
  t128 = (v17182 | v17155)
  t129 = (v17198 ^ v17196)
  t130 = (v17200 * v17196)
  t131 = (v17211 >> 0x3c)
  t132 = (v17220 >> 0x20)
  t133 = (v17222 >> (zext<64>(extract<7:0>(v17213)) & 0x3f))
  t134 = (v17229 ^ v17207)
  t135 = (v17236 * v17196)
  t136 = (v17243 ^ v17091)
  t137 = (v17254 ^ v17247)
  t138 = (v17288 - v17269)
  t139 = (v17269 + v3554)
  t140 = (v17256 | v17189)
  t141 = concat(0x0, ((v17336 == 1) ? 0x1 : 0x0))
  t142 = (v17004 ^ v17349)
  t143 = (v17351 * v17349)
  t144 = (v17362 >> 0x3c)
  t145 = (v17371 >> 0x20)
  t146 = (v17373 >> (zext<64>(extract<7:0>(v17364)) & 0x3f))
  t147 = (v17380 ^ v17358)
  t148 = (v17387 * v17349)
  t149 = (v17394 ^ v17091)
  t150 = (v17416 - v16565)
  t151 = (v17450 + v17442)
  t152 = (v17496 * v3632)
  t153 = zext<?>(v17518)
  t154 = (v17521 * v17519)
  t155 = (v17527 * v17519)
  t156 = (v17529 + v17552)
  t157 = (v17556 * v17554)
  t158 = (v17529 - v17558)
  t159 = (v17544 + v17562)
  t160 = (v17558 + v17580)
  t161 = (v17523 + v17584)
  t162 = (v17554 - v17584)
  t163 = (v16575 + v17562)
  t164 = (v17636 - v17580)
  t165 = (v17644 - v17612)
  t166 = (v17592 + v17664)
  t167 = (v17600 - v17664)
  t168 = (v17682 * v17552)
  t169 = (v17684 + v17562)
  t170 = (v17688 - v17580)
  t171 = (v17696 - v17612)
  t172 = (v17785 * v17791)
  t173 = (v17797 * v17787)
  t174 = (v17787 * v17819)
  t175 = (v17821 + v17793)
  t176 = (v17855 + v18422)
  t177 = (v19098 + v19108)
  t178 = (v19104 + v19108)
  t179 = (v19126 + v15697)
  t180 = (v19318 * v19324)
  t181 = (v19330 * v19320)
  t182 = (v19320 * v19352)
  t183 = (v19354 + v19326)
  t184 = (v19377 + v19358)
  t185 = (v19713 + v19562)
  t186 = (v19719 + v19562)
  t187 = (v19739 + v17503)
  t188 = (v20615 * v20617)
  t189 = (v20641 * v20623)
  t190 = (v20647 * v20623)
  t191 = (v20623 * v20617)
  t192 = (v20657 * v20653)
  t193 = (v20659 + v20619)
  t194 = (v20694 + v20692)
  t195 = (v20696 ^ v20684)
  t196 = (v20715 * v20711)
  t197 = (v20704 + v20717)
  t198 = (v20729 * v20653)
  t199 = (v20721 + v20731)
  t200 = (v20663 + v20745)
  t201 = (v20731 - v20745)
  t202 = (v20765 * v20617)
  t203 = (v20776 * v20713)
  t204 = (v20772 + v20757)
  t205 = (v20778 + v20757)
  t206 = (v20808 + v20649)
  t207 = (v20649 - v20818)
  t208 = (v20836 + v20828)
  t209 = (v20749 + v20850)
  t210 = (v20790 - v20850)
  t211 = (v20782 - v20850)
  t212 = (v20934 - v20927)
  t213 = (v20944 + v20936)
  t214 = (v20960 + v20954)
  t215 = (v20989 * v20991)
  t216 = (v17765 | v20623)
  t217 = (v20997 * v20991)
  t218 = (v21005 * v21003)
  t219 = (v21007 + v20993)
  t220 = (v20999 * v20987)
  t221 = (v21023 * v20991)
  t222 = (v21025 + v21019)
  t223 = (v20991 * v21003)
  t224 = (v21041 + v21019)
  t225 = (v21092 - v20824)
  t226 = (v21102 + v21094)
  t227 = (v21140 - v21118)
  t228 = (v21164 + v21156)
  t229 = (v20828 - v20846)
  t230 = (v21262 + v21254)
  t231 = (v21284 + v21276)
  t232 = (v21306 + v21298)
  t233 = (v21328 + v21320)
  t234 = (v20643 + v3619)
  t235 = (v21342 + v20818)
  t236 = (v21350 + v20846)
  t237 = (v21398 + v21390)
  t238 = (v21400 + v17475)
  t239 = (v22380 * v21659)
  t240 = (v22355 + v22382)
  t241 = (v22386 & v22369)
  t242 = (v22382 >> 0x26)
  t243 = zext<?>(v22428)
  t244 = (v22429 << 0x26)
  t245 = (v22399 - v22361)
  t246 = (v22444 + v22437)
  t247 = (v23266 ^ v23262)
  t248 = (v23268 * v23262)
  t249 = (v23279 >> 0x3c)
  t250 = (v23288 >> 0x20)
  t251 = (v23290 >> (zext<64>(extract<7:0>(v23281)) & 0x3f))
  t252 = (v23306 ^ v23304)
  t253 = (v23310 * v23304)
  t254 = (v23321 >> 0x3c)
  t255 = (v23330 >> 0x20)
  t256 = (v23332 >> (zext<64>(extract<7:0>(v23323)) & 0x3f))
  t257 = (v23297 ^ v23275)
  t258 = (v23346 * v23262)
  t259 = (v23339 ^ v23317)
  t260 = (v23357 * v23304)
  t261 = (v23364 ^ v23353)
  t262 = (v23375 + v23368)
  t263 = (v23387 ^ v23385)
  t264 = (v23389 * v23385)
  t265 = (v23400 >> 0x3c)
  t266 = (v23409 >> 0x20)
  t267 = (v23411 >> (zext<64>(extract<7:0>(v23402)) & 0x3f))
  t268 = (v23418 ^ v23396)
  t269 = (v23425 * v23385)
  t270 = (v23432 ^ v23353)
  t271 = (v23443 ^ v23436)
  t272 = (v23454 ^ v23452)
  t273 = (v23456 * v23452)
  t274 = (v23467 >> 0x3c)
  t275 = (v23476 >> 0x20)
  t276 = (v23478 >> (zext<64>(extract<7:0>(v23469)) & 0x3f))
  t277 = (v23485 ^ v23463)
  t278 = (v23492 * v23452)
  t279 = (v23499 ^ v23353)
  t280 = (v23510 ^ v23503)
  t281 = (v23512 | v23445)
  t282 = concat(0x0, ((v23531 == 1) ? 0x1 : 0x0))
  t283 = (v23537 ^ v23535)
  t284 = (v23539 * v23535)
  t285 = (v23550 >> 0x3c)
  t286 = (v23559 >> 0x20)
  t287 = (v23561 >> (zext<64>(extract<7:0>(v23552)) & 0x3f))
  t288 = (v23568 ^ v23546)
  t289 = (v23575 * v23535)
  t290 = (v23582 ^ v23353)
  t291 = concat(0x0, ((v23608 == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v23612)
  t293 = (v23613 * v23377)
  t294 = (v23835 - v23620)
  t295 = (v23837 + 0x4cc50)
  t296 = (v24046 - v24038)
  t297 = (v24056 + v24048)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2403)
  t362 = extract<55:48>(v2403)
  t363 = extract<47:40>(v2403)
  t364 = extract<39:32>(v2403)
  t365 = extract<31:24>(v2403)
  t366 = extract<23:16>(v2403)
  t367 = extract<15:8>(v2403)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<63:56>(v3567)
  t383 = extract<55:48>(v3567)
  t384 = extract<47:40>(v3567)
  t385 = extract<39:32>(v3567)
  t386 = extract<31:24>(v3567)
  t387 = extract<23:16>(v3567)
  t388 = extract<15:8>(v3567)
  t389 = extract<63:56>(v3580)
  t390 = extract<55:48>(v3580)
  t391 = extract<47:40>(v3580)
  t392 = extract<39:32>(v3580)
  t393 = extract<31:24>(v3580)
  t394 = extract<23:16>(v3580)
  t395 = extract<15:8>(v3580)
  t396 = extract<63:56>(v3606)
  t397 = extract<55:48>(v3606)
  t398 = extract<47:40>(v3606)
  t399 = extract<39:32>(v3606)
  t400 = extract<31:24>(v3606)
  t401 = extract<23:16>(v3606)
  t402 = extract<15:8>(v3606)
  t403 = extract<63:56>(v3632)
  t404 = extract<55:48>(v3632)
  t405 = extract<47:40>(v3632)
  t406 = extract<39:32>(v3632)
  t407 = extract<31:24>(v3632)
  t408 = extract<23:16>(v3632)
  t409 = extract<15:8>(v3632)
  t410 = extract<63:56>(v3671)
  t411 = extract<55:48>(v3671)
  t412 = extract<47:40>(v3671)
  t413 = extract<39:32>(v3671)
  t414 = extract<31:24>(v3671)
  t415 = extract<23:16>(v3671)
  t416 = extract<15:8>(v3671)
  t417 = extract<63:56>(v3684)
  t418 = extract<55:48>(v3684)
  t419 = extract<47:40>(v3684)
  t420 = extract<39:32>(v3684)
  t421 = extract<31:24>(v3684)
  t422 = extract<23:16>(v3684)
  t423 = extract<15:8>(v3684)
  t424 = extract<63:56>(v3697)
  t425 = extract<55:48>(v3697)
  t426 = extract<47:40>(v3697)
  t427 = extract<39:32>(v3697)
  t428 = extract<31:24>(v3697)
  t429 = extract<23:16>(v3697)
  t430 = extract<15:8>(v3697)
  t431 = extract<63:56>(v15697)
  t432 = extract<55:48>(v15697)
  t433 = extract<47:40>(v15697)
  t434 = extract<39:32>(v15697)
  t435 = extract<31:24>(v15697)
  t436 = extract<23:16>(v15697)
  t437 = extract<15:8>(v15697)
  t438 = (v16065 - v16072)
  t439 = (extract<31:0>(v16084) & extract<31:0>(v16012))
  t440 = extract<63:56>(v16087)
  t441 = extract<55:48>(v16087)
  t442 = extract<47:40>(v16087)
  t443 = extract<39:32>(v16087)
  t444 = extract<31:24>(v16086)
  t445 = extract<23:16>(v16086)
  t446 = extract<15:8>(v16086)
  t447 = extract<63:56>(v16956)
  t448 = extract<55:48>(v16956)
  t449 = extract<47:40>(v16956)
  t450 = extract<39:32>(v16956)
  t451 = extract<31:24>(v16956)
  t452 = extract<23:16>(v16956)
  t453 = extract<15:8>(v16956)
  t454 = extract<63:56>(v17398)
  t455 = extract<55:48>(v17398)
  t456 = extract<47:40>(v17398)
  t457 = extract<39:32>(v17398)
  t458 = extract<31:24>(v17398)
  t459 = extract<23:16>(v17398)
  t460 = extract<15:8>(v17398)
  t461 = extract<63:56>(v17475)
  t462 = extract<55:48>(v17475)
  t463 = extract<47:40>(v17475)
  t464 = extract<39:32>(v17475)
  t465 = extract<31:24>(v17475)
  t466 = extract<23:16>(v17475)
  t467 = extract<15:8>(v17475)
  t468 = extract<63:56>(v17503)
  t469 = extract<55:48>(v17503)
  t470 = extract<47:40>(v17503)
  t471 = extract<39:32>(v17503)
  t472 = extract<31:24>(v17503)
  t473 = extract<23:16>(v17503)
  t474 = extract<15:8>(v17503)
  t475 = extract<31:0>(v17503)
  t476 = extract<63:56>(v17744)
  t477 = extract<55:48>(v17744)
  t478 = extract<47:40>(v17744)
  t479 = extract<39:32>(v17744)
  t480 = extract<31:24>(v17744)
  t481 = extract<23:16>(v17744)
  t482 = extract<15:8>(v17744)
  t483 = extract<63:56>(v17804)
  t484 = extract<55:48>(v17804)
  t485 = extract<47:40>(v17804)
  t486 = extract<39:32>(v17804)
  t487 = extract<31:24>(v17804)
  t488 = extract<23:16>(v17804)
  t489 = extract<15:8>(v17804)
  t490 = extract<63:56>(v17825)
  t491 = extract<55:48>(v17825)
  t492 = extract<47:40>(v17825)
  t493 = extract<39:32>(v17825)
  t494 = extract<31:24>(v17825)
  t495 = extract<23:16>(v17825)
  t496 = extract<15:8>(v17825)
  t497 = extract<63:56>(v18447)
  t498 = extract<55:48>(v18447)
  t499 = extract<47:40>(v18447)
  t500 = extract<39:32>(v18447)
  t501 = extract<31:24>(v18447)
  t502 = extract<23:16>(v18447)
  t503 = extract<15:8>(v18447)
  t504 = extract<63:56>(v19204)
  t505 = extract<55:48>(v19204)
  t506 = extract<47:40>(v19204)
  t507 = extract<39:32>(v19204)
  t508 = extract<31:24>(v19204)
  t509 = extract<23:16>(v19204)
  t510 = extract<15:8>(v19204)
  t511 = extract<63:56>(v19337)
  t512 = extract<55:48>(v19337)
  t513 = extract<47:40>(v19337)
  t514 = extract<39:32>(v19337)
  t515 = extract<31:24>(v19337)
  t516 = extract<23:16>(v19337)
  t517 = extract<15:8>(v19337)
  t518 = extract<63:56>(v19531)
  t519 = extract<55:48>(v19531)
  t520 = extract<47:40>(v19531)
  t521 = extract<39:32>(v19531)
  t522 = extract<31:24>(v19531)
  t523 = extract<23:16>(v19531)
  t524 = extract<15:8>(v19531)
  t525 = extract<63:56>(v19781)
  t526 = extract<55:48>(v19781)
  t527 = extract<47:40>(v19781)
  t528 = extract<39:32>(v19781)
  t529 = extract<31:24>(v19781)
  t530 = extract<23:16>(v19781)
  t531 = extract<15:8>(v19781)
  t532 = extract<63:56>(v20398)
  t533 = extract<55:48>(v20398)
  t534 = extract<47:40>(v20398)
  t535 = extract<39:32>(v20398)
  t536 = extract<31:24>(v20398)
  t537 = extract<23:16>(v20398)
  t538 = extract<15:8>(v20398)
  t539 = extract<63:56>(v20411)
  t540 = extract<55:48>(v20411)
  t541 = extract<47:40>(v20411)
  t542 = extract<39:32>(v20411)
  t543 = extract<31:24>(v20411)
  t544 = extract<23:16>(v20411)
  t545 = extract<15:8>(v20411)
  t546 = extract<63:56>(v20424)
  t547 = extract<55:48>(v20424)
  t548 = extract<47:40>(v20424)
  t549 = extract<39:32>(v20424)
  t550 = extract<31:24>(v20424)
  t551 = extract<23:16>(v20424)
  t552 = extract<15:8>(v20424)
  t553 = extract<63:56>(v20450)
  t554 = extract<55:48>(v20450)
  t555 = extract<47:40>(v20450)
  t556 = extract<39:32>(v20450)
  t557 = extract<31:24>(v20450)
  t558 = extract<23:16>(v20450)
  t559 = extract<15:8>(v20450)
  t560 = extract<63:56>(v20463)
  t561 = extract<55:48>(v20463)
  t562 = extract<47:40>(v20463)
  t563 = extract<39:32>(v20463)
  t564 = extract<31:24>(v20463)
  t565 = extract<23:16>(v20463)
  t566 = extract<15:8>(v20463)
  t567 = extract<63:56>((v17765 | v20623))
  t568 = extract<55:48>((v17765 | v20623))
  t569 = extract<47:40>((v17765 | v20623))
  t570 = extract<39:32>((v17765 | v20623))
  t571 = extract<31:24>((v17765 | v20623))
  t572 = extract<23:16>((v17765 | v20623))
  t573 = extract<15:8>((v17765 | v20623))
  t574 = extract<63:56>(v20906)
  t575 = extract<55:48>(v20906)
  t576 = extract<47:40>(v20906)
  t577 = extract<39:32>(v20906)
  t578 = extract<31:24>(v20906)
  t579 = extract<23:16>(v20906)
  t580 = extract<15:8>(v20906)
  t581 = extract<63:56>(v20968)
  t582 = extract<55:48>(v20968)
  t583 = extract<47:40>(v20968)
  t584 = extract<39:32>(v20968)
  t585 = extract<31:24>(v20968)
  t586 = extract<23:16>(v20968)
  t587 = extract<15:8>(v20968)
  t588 = extract<63:56>(v21073)
  t589 = extract<55:48>(v21073)
  t590 = extract<47:40>(v21073)
  t591 = extract<39:32>(v21073)
  t592 = extract<31:24>(v21073)
  t593 = extract<23:16>(v21073)
  t594 = extract<15:8>(v21073)
  t595 = extract<63:56>(v21424)
  t596 = extract<55:48>(v21424)
  t597 = extract<47:40>(v21424)
  t598 = extract<39:32>(v21424)
  t599 = extract<31:24>(v21424)
  t600 = extract<23:16>(v21424)
  t601 = extract<15:8>(v21424)
  t602 = extract<63:56>(v21451)
  t603 = extract<55:48>(v21451)
  t604 = extract<47:40>(v21451)
  t605 = extract<39:32>(v21451)
  t606 = extract<31:24>(v21451)
  t607 = extract<23:16>(v21451)
  t608 = extract<15:8>(v21451)
  t609 = extract<63:56>(v21464)
  t610 = extract<55:48>(v21464)
  t611 = extract<47:40>(v21464)
  t612 = extract<39:32>(v21464)
  t613 = extract<31:24>(v21464)
  t614 = extract<23:16>(v21464)
  t615 = extract<15:8>(v21464)
  t616 = extract<63:56>(v21646)
  t617 = extract<55:48>(v21646)
  t618 = extract<47:40>(v21646)
  t619 = extract<39:32>(v21646)
  t620 = extract<31:24>(v21646)
  t621 = extract<23:16>(v21646)
  t622 = extract<15:8>(v21646)
  t623 = extract<63:56>(v21659)
  t624 = extract<55:48>(v21659)
  t625 = extract<47:40>(v21659)
  t626 = extract<39:32>(v21659)
  t627 = extract<31:24>(v21659)
  t628 = extract<23:16>(v21659)
  t629 = extract<15:8>(v21659)
  t630 = extract<63:56>(v21711)
  t631 = extract<55:48>(v21711)
  t632 = extract<47:40>(v21711)
  t633 = extract<39:32>(v21711)
  t634 = extract<31:24>(v21711)
  t635 = extract<23:16>(v21711)
  t636 = extract<15:8>(v21711)
  t637 = extract<63:56>(v21724)
  t638 = extract<55:48>(v21724)
  t639 = extract<47:40>(v21724)
  t640 = extract<39:32>(v21724)
  t641 = extract<31:24>(v21724)
  t642 = extract<23:16>(v21724)
  t643 = extract<15:8>(v21724)
  t644 = (v22399 - v22373)
  t645 = ((extract<31:0>(v22413) + 0x198ded3) + zext<?>(v22422))
  t646 = (v23586 - v23593)
  t647 = (extract<31:0>(v23610) & extract<31:0>(v23533))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421615bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410af011: mov rbp, rsp
    rbp = v2770;

    // 0x1410af01b: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1410af02a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1410af10e: mov rcx, rsi
    rcx = v2835;

    // 0x1410af121: imul rdi, rdx
    rdi = v3041;

    // 0x1410af125: mov r11, rdx
    r11 = v3019;

    // 0x1410af156: add rdi, rdx
    rdi = v3101;

    // 0x1410af15d: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1410af16f: mov rcx, rdi
    rcx = v3132;

    // 0x1410af183: mov rdx, rdi
    rdx = v3132;

    // 0x1410af194: or rdx, rax
    rdx = v3158;

    // 0x1410af197: mov rcx, rsi
    rcx = v2835;

    // 0x1410af19d: imul rcx, r11
    rcx = v3206;

    // 0x1410af1c8: mov rdx, rcx
    rdx = v3256;

    // 0x1410af1fe: mov rax, rdi
    rax = v3132;

    // 0x1410af219: mov rcx, rdi
    rcx = v3132;

    // 0x1410af21f: mov r15, rcx
    r15 = v3351;

    // 0x1410af226: mov r11, rdi
    r11 = v3132;

    // 0x1410af250: add rcx, rax
    rcx = v3436;

    // 0x1410af28c: add rcx, rax
    rcx = v3536;

    // 0x1410af28f: mov rdi, rcx
    rdi = v3544;

    // 0x1410af292: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410af29d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1410af2a9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410af2c1: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410af2d0: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1410af2df: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1410af30c: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1410af31b: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1410af32a: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1410af34c: mov rdx, rcx
    rdx = v3725;

    // 0x1410af35c: mov r9, rdx
    r9 = v3727;

    // 0x1410af35f: mov r8, rax
    r8 = v3723;

    // 0x1410af3cd: mov r10, rdx
    r10 = v3912;

    // 0x1410af49a: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3757;

    // 0x1410af4ad: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3723;

    // 0x1410af4fe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3912;

    // 0x1410af5a9: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3132;

    // 0x1410af5c1: mov r8, qword ptr [rbp - 0x10]
    r8 = v3351;

    // 0x1410af5c8: mov rax, qword ptr [rbp - 8]
    rax = v3373;

    // 0x1410af5dd: add rdx, rax
    rdx = v4709;

    // 0x1410af5e0: mov rsi, rdx
    rsi = v4717;

    // 0x1410af5fe: mov rax, r8
    rax = v4680;

    // 0x1410af60c: add rdx, rax
    rdx = v4760;

    // 0x1410af60f: mov rax, qword ptr [rbp - 0x18]
    rax = v2948;

    // 0x1410af61a: mov rax, rdx
    rax = v4764;

    // 0x1410af624: mov r8, rax
    r8 = v4778;

    // 0x1410af641: mov rcx, r8
    rcx = v4803;

    // 0x1410af681: mov r10, rdi
    r10 = v4930;

    // 0x1410af759: mov r13, qword ptr [rbp - 0x170]
    r13 = v4843;

    // 0x1410af760: mov rcx, r13
    rcx = v5279;

    // 0x1410af792: mov r13, qword ptr [rbp - 0x100]
    r13 = v4979;

    // 0x1410af7c5: mov rax, qword ptr [rbp - 0x198]
    rax = v5261;

    // 0x1410af81e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3113;

    // 0x1410af853: mov rax, qword ptr [rbp - 0xe8]
    rax = v3132;

    // 0x1410af86f: mov rax, qword ptr [rbp - 8]
    rax = v3373;

    // 0x1410af884: add rcx, rax
    rcx = v5672;

    // 0x1410af887: mov rsi, rcx
    rsi = v5680;

    // 0x1410af88a: mov rax, rdi
    rax = v5556;

    // 0x1410af88f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3710;

    // 0x1410af89c: mov r8, rax
    r8 = v5690;

    // 0x1410af8b1: mov r9, rdx
    r9 = v5694;

    // 0x1410af907: mov r13, rcx
    r13 = v5859;

    // 0x1410af9bf: mov r15, qword ptr [rbp - 0x78]
    r15 = v5719;

    // 0x1410af9d0: mov rax, qword ptr [rbp - 0xa8]
    rax = v3710;

    // 0x1410afa23: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5897;

    // 0x1410afabf: mov rax, qword ptr [rbp - 0xe8]
    rax = v3132;

    // 0x1410afadb: mov rax, qword ptr [rbp - 8]
    rax = v3373;

    // 0x1410afae6: mov rcx, qword ptr [rbp - 0x288]
    rcx = v3218;

    // 0x1410afaf0: add rdx, rax
    rdx = v6584;

    // 0x1410afaf3: mov rdi, rdx
    rdi = v6592;

    // 0x1410afaf6: mov rax, qword ptr [rbp - 0xb0]
    rax = v3307;

    // 0x1410afb04: mov r9, qword ptr [rbp - 0x78]
    r9 = v5719;

    // 0x1410afb78: mov rax, qword ptr [rbp - 0x298]
    rax = v3593;

    // 0x1410afb99: mov rdi, rdx
    rdi = v6795;

    // 0x1410afba5: mov r10, r8
    r10 = v6604;

    // 0x1410afbf2: mov rsi, rcx
    rsi = v6946;

    // 0x1410afcae: mov rax, qword ptr [rbp - 0xb0]
    rax = v6604;

    // 0x1410afcc1: mov rdx, qword ptr [rbp - 0x178]
    rdx = v6821;

    // 0x1410afcfa: mov r15, qword ptr [rbp - 0x150]
    r15 = v6990;

    // 0x1410afd2d: mov rax, qword ptr [rbp - 0x148]
    rax = v7263;

    // 0x1410afdae: mov r13, qword ptr [rbp - 0x68]
    r13 = v2824;

    // 0x1410afdca: mov r12, qword ptr [rbp - 0x110]
    r12 = v2805;

    // 0x1410afddb: mov r15, qword ptr [rbp - 0x168]
    r15 = v2792;

    // 0x1410afdff: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3132;

    // 0x1410afe06: mov rdi, r9
    rdi = v7708;

    // 0x1410afe09: xor rdi, rdx
    rdi = v7706;

    // 0x1410afe10: mov rcx, rdi
    rcx = v7719;

    // 0x1410afe17: mov r8, rdi
    r8 = v7719;

    // 0x1410afe1e: shr r8, cl
    r8 = v7734;

    // 0x1410afe24: mov r10, r8
    r10 = v7748;

    // 0x1410afe31: mov r8, r9
    r8 = v7708;

    // 0x1410afe34: mov r11, r9
    r11 = v7708;

    // 0x1410afe37: xor r8, rdi
    r8 = v7757;

    // 0x1410afe3e: mov rcx, r8
    rcx = v7770;

    // 0x1410afe45: mov r9, r8
    r9 = v7770;

    // 0x1410afe79: mov r8, r11
    r8 = v7761;

    // 0x1410afe7c: xor r8, rdi
    r8 = v7840;

    // 0x1410afe83: mov rcx, r8
    rcx = v7851;

    // 0x1410afe8a: mov r9, r8
    r9 = v7851;

    // 0x1410afec4: mov r8, r11
    r8 = v7761;

    // 0x1410afec7: mov r14, r11
    r14 = v7761;

    // 0x1410afeca: xor r8, rdi
    r8 = v7930;

    // 0x1410afed1: mov rcx, r8
    rcx = v7943;

    // 0x1410afed8: mov r9, r8
    r9 = v7943;

    // 0x1410aff13: imul rdx, rsi
    rdx = v7698;

    // 0x1410aff1e: mov rcx, r15
    rcx = v7678;

    // 0x1410aff27: mov r8, rcx
    r8 = v8042;

    // 0x1410aff41: imul rcx, qword ptr [rbp - 0x1a8]
    rcx = v8081;

    // 0x1410aff5b: mov rsi, rdx
    rsi = v8110;

    // 0x1410aff82: mov r11, rsi
    r11 = v8112;

    // 0x1410aff90: add rax, rdx
    rax = v8166;

    // 0x1410aff9a: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3145;

    // 0x1410affb2: mov r15, qword ptr [rbp - 8]
    r15 = v3373;

    // 0x1410affc3: add rsi, rax
    rsi = v8225;

    // 0x1410affc9: sub rsi, rdx
    rsi = v8241;

    // 0x1410affcc: mov r9, rsi
    r9 = v8249;

    // 0x1410b000d: mov rdi, qword ptr [rbp - 0x290]
    rdi = v3619;

    // 0x1410b0014: sub rcx, rdx
    rcx = v8308;

    // 0x1410b002a: add rax, rdx
    rax = v8344;

    // 0x1410b003e: add rcx, rsi
    rcx = v8362;

    // 0x1410b005e: mov rcx, r15
    rcx = v8206;

    // 0x1410b006b: add rax, rcx
    rax = v8442;

    // 0x1410b0075: mov rsi, qword ptr [rbp - 0x270]
    rsi = v4774;

    // 0x1410b007e: mov rax, qword ptr [rbp - 0x140]
    rax = v3723;

    // 0x1410b0089: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3757;

    // 0x1410b0096: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3710;

    // 0x1410b00a9: mov r14, rsi
    r14 = v8469;

    // 0x1410b00b0: mov rax, qword ptr [rbp - 0x78]
    rax = v5719;

    // 0x1410b00c5: mov rsi, rax
    rsi = v8533;

    // 0x1410b00ff: mov r12, rcx
    r12 = v8490;

    // 0x1410b0105: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6604;

    // 0x1410b0117: mov r15, rsi
    r15 = v8565;

    // 0x1410b011c: mov rax, qword ptr [rbp - 0x178]
    rax = v6821;

    // 0x1410b0137: mov rsi, rcx
    rsi = v8667;

    // 0x1410b0154: mov rcx, rdi
    rcx = v8502;

    // 0x1410b0171: mov r8, rax
    r8 = v8711;

    // 0x1410b0176: mov rax, qword ptr [rbp - 0x278]
    rax = v4803;

    // 0x1410b0198: mov rdi, rax
    rdi = v8875;

    // 0x1410b01a8: mov rbx, r9
    rbx = v8939;

    // 0x1410b01ec: mov r14, qword ptr [rbp - 0x140]
    r14 = v3723;

    // 0x1410b027f: mov rcx, rbx
    rcx = v8947;

    // 0x1410b02bd: mov rax, qword ptr [rbp - 0x1d0]
    rax = v8450;

    // 0x1410b02dc: mov r13, qword ptr [rbp - 0x20]
    r13 = v8545;

    // 0x1410b02ed: mov rdx, qword ptr [rbp - 8]
    rdx = v8610;

    // 0x1410b02ff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8731;

    // 0x1410b030c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8792;

    // 0x1410b0322: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8845;

    // 0x1410b0338: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8902;

    // 0x1410b0365: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4049;

    // 0x1410b0369: mov rax, qword ptr [rbp - 0x260]
    rax = v4930;

    // 0x1410b0372: mov r9, qword ptr [rbp - 0x250]
    r9 = v5859;

    // 0x1410b0386: mov r14, qword ptr [rbp - 0x28]
    r14 = v5897;

    // 0x1410b03aa: mov rdx, rcx
    rdx = v9834;

    // 0x1410b03af: mov r11, r13
    r11 = v9508;

    // 0x1410b03b9: mov r10, rcx
    r10 = v9855;

    // 0x1410b03ed: mov r10, rsi
    r10 = v9949;

    // 0x1410b03f4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3912;

    // 0x1410b0404: mov r8, rsi
    r8 = v9980;

    // 0x1410b0418: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4979;

    // 0x1410b044b: mov rsi, qword ptr [rbp - 8]
    rsi = v9526;

    // 0x1410b0456: mov rdi, rax
    rdi = v10088;

    // 0x1410b045b: mov r12, qword ptr [rbp - 0x18]
    r12 = v9555;

    // 0x1410b0476: mov r14, rax
    r14 = v10135;

    // 0x1410b0486: mov r13, rbx
    r13 = v10009;

    // 0x1410b0493: mov rbx, rdi
    rbx = v10090;

    // 0x1410b04e0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9587;

    // 0x1410b04f2: mov rax, qword ptr [rbp - 0x190]
    rax = v3961;

    // 0x1410b04fc: mov r11, r10
    r11 = v9951;

    // 0x1410b0508: mov r10, rbx
    r10 = v10185;

    // 0x1410b0514: mov r13, rdx
    r13 = v10210;

    // 0x1410b0552: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9619;

    // 0x1410b0573: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9836;

    // 0x1410b0585: mov rax, qword ptr [rbp - 0x10]
    rax = v9855;

    // 0x1410b0595: mov r9, r11
    r9 = v10330;

    // 0x1410b05a2: mov r12, qword ptr [rbp - 0x90]
    r12 = v10009;

    // 0x1410b05bb: mov r13, r15
    r13 = v10414;

    // 0x1410b05c5: mov r11, qword ptr [rbp - 8]
    r11 = v10307;

    // 0x1410b0605: mov r11, qword ptr [rbp - 0x60]
    r11 = v9663;

    // 0x1410b0632: mov r14, qword ptr [rbp - 0x28]
    r14 = v9798;

    // 0x1410b063c: mov r11, qword ptr [rbp - 0x58]
    r11 = v9619;

    // 0x1410b0644: mov r15, qword ptr [rbp - 0x38]
    r15 = v10185;

    // 0x1410b0654: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10137;

    // 0x1410b065b: mov r10, qword ptr [rbp - 0x188]
    r10 = v10210;

    // 0x1410b066c: mov rsi, qword ptr [rbp - 8]
    rsi = v10307;

    // 0x1410b0679: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10507;

    // 0x1410b067d: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10667;

    // 0x1410b06c0: mov r11, qword ptr [rbp - 0xf8]
    r11 = v10020;

    // 0x1410b06d7: mov r15, rdi
    r15 = v10847;

    // 0x1410b06e6: mov r9, rsi
    r9 = v10877;

    // 0x1410b06fc: mov rax, rbx
    rax = v10897;

    // 0x1410b06ff: mov r12, qword ptr [rbp - 0xf0]
    r12 = v10667;

    // 0x1410b0784: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9663;

    // 0x1410b0813: mov rax, qword ptr [rbp - 0xd8]
    rax = v11170;

    // 0x1410b0848: mov r10, qword ptr [rbp - 0x198]
    r10 = v5261;

    // 0x1410b0868: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4266;

    // 0x1410b087d: mov rax, qword ptr [rbp - 0x158]
    rax = v6197;

    // 0x1410b0899: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7285;

    // 0x1410b08bd: mov r8, qword ptr [rbp - 0x260]
    r8 = v4930;

    // 0x1410b08c4: mov rax, qword ptr [rbp - 0x20]
    rax = v9836;

    // 0x1410b08f5: mov r8, qword ptr [rbp - 0x250]
    r8 = v5859;

    // 0x1410b08fc: mov r14, qword ptr [rbp - 0x10]
    r14 = v9855;

    // 0x1410b093b: mov r9, r10
    r9 = v11557;

    // 0x1410b0983: mov r13, qword ptr [rbp - 0x38]
    r13 = v10185;

    // 0x1410b09a4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10330;

    // 0x1410b09a8: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v10189;

    // 0x1410b09d7: mov rcx, qword ptr [rbp - 0x258]
    rcx = v6946;

    // 0x1410b0a14: mov rcx, qword ptr [rbp - 0x268]
    rcx = v6175;

    // 0x1410b0a46: mov r10, qword ptr [rbp - 0x30]
    r10 = v10137;

    // 0x1410b0a50: mov r13, r10
    r13 = v12189;

    // 0x1410b0aaa: mov r11, qword ptr [rbp - 0x38]
    r11 = v11936;

    // 0x1410b0ad7: mov rbx, qword ptr [rbp - 8]
    rbx = v10307;

    // 0x1410b0ae3: mov rax, qword ptr [rbp - 0x150]
    rax = v6990;

    // 0x1410b0b6b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10507;

    // 0x1410b0b87: mov r8, qword ptr [rbp - 0x100]
    r8 = v4979;

    // 0x1410b0bca: mov rcx, qword ptr [rbp - 0x158]
    rcx = v11640;

    // 0x1410b0bd1: mov r14, qword ptr [rbp - 0x20]
    r14 = v11720;

    // 0x1410b0bd8: mov r10, qword ptr [rbp - 0x10]
    r10 = v11780;

    // 0x1410b0bf3: mov rax, r11
    rax = v12310;

    // 0x1410b0bf8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11994;

    // 0x1410b0c01: mov r11, qword ptr [rbp - 0x30]
    r11 = v12196;

    // 0x1410b0c11: mov r8, qword ptr [rbp - 8]
    r8 = v12399;

    // 0x1410b0c38: mov r9, qword ptr [rbp - 0x160]
    r9 = v5283;

    // 0x1410b0c7b: mov r11, qword ptr [rbp - 0x18]
    r11 = v12595;

    // 0x1410b0ca7: mov rcx, r9
    rcx = v13027;

    // 0x1410b0cc9: mov r14, qword ptr [rbp - 0xd8]
    r14 = v11170;

    // 0x1410b0d09: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11720;

    // 0x1410b0d65: mov rsi, rcx
    rsi = v13310;

    // 0x1410b0d99: mov rax, r14
    rax = v13071;

    // 0x1410b0dae: mov r10, qword ptr [rbp - 0x28]
    r10 = v11528;

    // 0x1410b0dc1: mov rax, qword ptr [rbp - 0x2b8]
    rax = v8947;

    // 0x1410b0dcf: mov rsi, r10
    rsi = v13457;

    // 0x1410b0e28: mov r10, qword ptr [rbp - 0xf8]
    r10 = v11369;

    // 0x1410b0e5d: mov rcx, r10
    rcx = v13680;

    // 0x1410b0e83: mov r12, rcx
    r12 = v13741;

    // 0x1410b0e8d: mov rcx, r11
    rcx = v13586;

    // 0x1410b0e97: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13457;

    // 0x1410b0fa0: mov rdx, qword ptr [rbp - 8]
    rdx = v13853;

    // 0x1410b109a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2805;

    // 0x1410b1278: mov r13, qword ptr [rbp - 0x110]
    r13 = v2805;

    // 0x1410b1282: mov r11, qword ptr [rbp - 0x168]
    r11 = v8042;

    // 0x1410b1299: mov r10, qword ptr [rbp - 0x68]
    r10 = v2824;

    // 0x1410b12e1: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v3288;

    // 0x1410b12e8: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v3332;

    // 0x1410b1381: mov r11, rcx
    r11 = v15675;

    // 0x1410b1392: imul rcx, qword ptr [rbp - 0x280]
    rcx = t1;

    // 0x1410b13a4: mov rdi, rcx
    rdi = v15689;

    // 0x1410b13a7: mov rbx, rcx
    rbx = v15689;

    // 0x1410b13aa: xor rdi, rax
    rdi = t2;

    // 0x1410b13ad: imul rdi, rax
    rdi = t3;

    // 0x1410b13b1: mov rcx, rdi
    rcx = v15706;

    // 0x1410b13b4: shr rcx, 0x3c
    rcx = t4;

    // 0x1410b13b8: mov rsi, rdi
    rsi = v15706;

    // 0x1410b13bb: shr rsi, 0x20
    rsi = t5;

    // 0x1410b13bf: shr rsi, cl
    rsi = t6;

    // 0x1410b13cc: mov r9, rbx
    r9 = v15697;

    // 0x1410b13cf: xor r9, r8
    r9 = t7;

    // 0x1410b13d2: imul r9, r8
    r9 = t8;

    // 0x1410b13d6: mov rcx, r9
    rcx = v15746;

    // 0x1410b13d9: shr rcx, 0x3c
    rcx = t9;

    // 0x1410b13dd: mov rdx, r9
    rdx = v15746;

    // 0x1410b13e0: shr rdx, 0x20
    rdx = t10;

    // 0x1410b13e4: shr rdx, cl
    rdx = t11;

    // 0x1410b13e7: xor rsi, rdi
    rsi = t12;

    // 0x1410b13ea: imul rsi, rax
    rsi = t13;

    // 0x1410b13ee: xor rdx, r9
    rdx = t14;

    // 0x1410b13f1: imul rdx, r8
    rdx = t15;

    // 0x1410b13f5: xor rsi, rdx
    rsi = t16;

    // 0x1410b1402: add rax, rsi
    rax = t17;

    // 0x1410b140f: mov rdi, rbx
    rdi = v15697;

    // 0x1410b1412: xor rdi, rsi
    rdi = t18;

    // 0x1410b1415: imul rdi, rsi
    rdi = t19;

    // 0x1410b1419: mov rcx, rdi
    rcx = v15825;

    // 0x1410b141c: shr rcx, 0x3c
    rcx = t20;

    // 0x1410b1420: mov r8, rdi
    r8 = v15825;

    // 0x1410b1423: shr r8, 0x20
    r8 = t21;

    // 0x1410b1427: shr r8, cl
    r8 = t22;

    // 0x1410b142a: xor r8, rdi
    r8 = t23;

    // 0x1410b142d: imul r8, rsi
    r8 = t24;

    // 0x1410b1431: xor r8, rdx
    r8 = t25;

    // 0x1410b143e: xor rdi, r8
    rdi = t26;

    // 0x1410b144b: mov r8, rbx
    r8 = v15697;

    // 0x1410b1455: xor r8, rsi
    r8 = t27;

    // 0x1410b1458: imul r8, rsi
    r8 = t28;

    // 0x1410b145c: mov rcx, r8
    rcx = v15903;

    // 0x1410b145f: shr rcx, 0x3c
    rcx = t29;

    // 0x1410b1463: mov r9, r8
    r9 = v15903;

    // 0x1410b1466: shr r9, 0x20
    r9 = t30;

    // 0x1410b146a: shr r9, cl
    r9 = t31;

    // 0x1410b146d: xor r9, r8
    r9 = t32;

    // 0x1410b1470: imul r9, rsi
    r9 = t33;

    // 0x1410b1474: xor r9, rdx
    r9 = t34;

    // 0x1410b1481: xor rcx, r9
    rcx = t35;

    // 0x1410b14a6: or rcx, rdi
    rcx = t36;

    // 0x1410b14a9: sete sil
    rsi = t37;

    // 0x1410b14b7: mov r8, rbx
    r8 = v15697;

    // 0x1410b14ba: xor r8, rdi
    r8 = t38;

    // 0x1410b14bd: imul r8, rdi
    r8 = t39;

    // 0x1410b14c1: mov rcx, r8
    rcx = v16025;

    // 0x1410b14c4: shr rcx, 0x3c
    rcx = t40;

    // 0x1410b14c8: mov r9, r8
    r9 = v16025;

    // 0x1410b14cb: shr r9, 0x20
    r9 = t41;

    // 0x1410b14cf: shr r9, cl
    r9 = t42;

    // 0x1410b14d2: xor r9, r8
    r9 = t43;

    // 0x1410b14d5: imul r9, rdi
    r9 = t44;

    // 0x1410b14d9: xor r9, rdx
    r9 = t45;

    // 0x1410b14ee: sete cl
    rcx = t46;

    // 0x1410b14f1: and ecx, esi
    rcx = t47;

    // 0x1410b14f3: mov r11, rcx
    r11 = v16087;

    // 0x1410b1507: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3132;

    // 0x1410b150e: mov rdi, r10
    rdi = v16109;

    // 0x1410b1511: xor rdi, rsi
    rdi = v16107;

    // 0x1410b1518: mov rcx, rdi
    rcx = v16120;

    // 0x1410b151f: mov rdx, rdi
    rdx = v16120;

    // 0x1410b1533: mov r9, r10
    r9 = v16109;

    // 0x1410b1536: mov rbx, r10
    rbx = v16109;

    // 0x1410b1539: xor r9, r8
    r9 = v16149;

    // 0x1410b1540: mov rcx, r9
    rcx = v16162;

    // 0x1410b1547: mov r10, r9
    r10 = v16162;

    // 0x1410b1579: mov r8, rbx
    r8 = v16153;

    // 0x1410b157c: xor r8, rdi
    r8 = v16229;

    // 0x1410b1583: mov rcx, r8
    rcx = v16240;

    // 0x1410b158a: mov r9, r8
    r9 = v16240;

    // 0x1410b15b5: mov r9, rbx
    r9 = v16153;

    // 0x1410b15b8: xor r9, r8
    r9 = v16296;

    // 0x1410b15bf: mov rcx, r9
    rcx = v16307;

    // 0x1410b15c6: mov r10, r9
    r10 = v16307;

    // 0x1410b15ea: imul rax, r11
    rax = t48;

    // 0x1410b15ee: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3019;

    // 0x1410b1605: sub rsi, rax
    rsi = t49;

    // 0x1410b160f: imul rsi, rdx
    rsi = v16387;

    // 0x1410b161b: mov rcx, r8
    rcx = v16374;

    // 0x1410b162c: mov r9, rdx
    r9 = v16444;

    // 0x1410b163d: mov rdi, rbx
    rdi = v16153;

    // 0x1410b1640: xor rdi, rdx
    rdi = v16464;

    // 0x1410b1647: mov rcx, rdi
    rcx = v16475;

    // 0x1410b164e: mov r8, rdi
    r8 = v16475;

    // 0x1410b166d: add rsi, rax
    rsi = t50;

    // 0x1410b1670: mov rax, r8
    rax = v16515;

    // 0x1410b1673: sub rax, rsi
    rax = t51;

    // 0x1410b1680: add rdx, rax
    rdx = t52;

    // 0x1410b1683: imul rdx, r9
    rdx = v16553;

    // 0x1410b1687: add rdx, rsi
    rdx = t53;

    // 0x1410b1694: imul rax, qword ptr [rbp - 0x1a0]
    rax = t54;

    // 0x1410b16a6: mov rdi, rax
    rdi = v16575;

    // 0x1410b16a9: xor rdi, r8
    rdi = t55;

    // 0x1410b16ac: imul rdi, r8
    rdi = t56;

    // 0x1410b16b0: mov rcx, rdi
    rcx = v16590;

    // 0x1410b16b3: shr rcx, 0x3c
    rcx = t57;

    // 0x1410b16b7: mov rsi, rdi
    rsi = v16590;

    // 0x1410b16ba: shr rsi, 0x20
    rsi = t58;

    // 0x1410b16be: shr rsi, cl
    rsi = t59;

    // 0x1410b16c1: xor rsi, rdi
    rsi = t60;

    // 0x1410b16ce: mov r10, rax
    r10 = v16575;

    // 0x1410b16d1: xor r10, r9
    r10 = t61;

    // 0x1410b16d4: imul r10, r9
    r10 = t62;

    // 0x1410b16d8: mov rcx, r10
    rcx = v16637;

    // 0x1410b16db: shr rcx, 0x3c
    rcx = t63;

    // 0x1410b16df: mov rdi, r10
    rdi = v16637;

    // 0x1410b16e2: shr rdi, 0x20
    rdi = t64;

    // 0x1410b16e6: shr rdi, cl
    rdi = t65;

    // 0x1410b16e9: imul rsi, r8
    rsi = t66;

    // 0x1410b16ed: xor rdi, r10
    rdi = t67;

    // 0x1410b16f0: imul rdi, r9
    rdi = t68;

    // 0x1410b16f4: xor rsi, rdi
    rsi = t69;

    // 0x1410b1701: mov r9, rax
    r9 = v16575;

    // 0x1410b1704: xor r9, r8
    r9 = t70;

    // 0x1410b1707: imul r9, r8
    r9 = t71;

    // 0x1410b170b: mov rcx, r9
    rcx = v16699;

    // 0x1410b170e: shr rcx, 0x3c
    rcx = t72;

    // 0x1410b1712: mov r10, r9
    r10 = v16699;

    // 0x1410b1715: shr r10, 0x20
    r10 = t73;

    // 0x1410b1719: shr r10, cl
    r10 = t74;

    // 0x1410b1726: xor rcx, rsi
    rcx = t75;

    // 0x1410b1729: xor r10, r9
    r10 = t76;

    // 0x1410b172c: imul r10, r8
    r10 = t77;

    // 0x1410b1730: xor r10, rdi
    r10 = t78;

    // 0x1410b173d: xor r8, r10
    r8 = t79;

    // 0x1410b1740: or r8, rcx
    r8 = t80;

    // 0x1410b174d: mov r9, rax
    r9 = v16575;

    // 0x1410b1750: xor r9, rsi
    r9 = t81;

    // 0x1410b1753: imul r9, rsi
    r9 = t82;

    // 0x1410b1757: mov rcx, r9
    rcx = v16782;

    // 0x1410b175a: shr rcx, 0x3c
    rcx = t83;

    // 0x1410b175e: mov r10, r9
    r10 = v16782;

    // 0x1410b1761: shr r10, 0x20
    r10 = t84;

    // 0x1410b1765: shr r10, cl
    r10 = t85;

    // 0x1410b1768: xor r10, r9
    r10 = t86;

    // 0x1410b176b: imul r10, rsi
    r10 = t87;

    // 0x1410b176f: xor r10, rdi
    r10 = t88;

    // 0x1410b177c: xor rcx, r10
    rcx = t89;

    // 0x1410b177f: mov r9, qword ptr [rbp - 0x2c8]
    r9 = v8112;

    // 0x1410b1796: sub rsi, rdx
    rsi = t90;

    // 0x1410b17a5: or rcx, r8
    rcx = t91;

    // 0x1410b17ae: sete r12b
    r12 = t92;

    // 0x1410b17c3: mov r9, rax
    r9 = v16575;

    // 0x1410b17c6: xor r9, r8
    r9 = t93;

    // 0x1410b17c9: imul r9, r8
    r9 = t94;

    // 0x1410b17cd: mov rcx, r9
    rcx = v16916;

    // 0x1410b17d0: shr rcx, 0x3c
    rcx = t95;

    // 0x1410b17d4: mov r10, r9
    r10 = v16916;

    // 0x1410b17d7: shr r10, 0x20
    r10 = t96;

    // 0x1410b17db: shr r10, cl
    r10 = t97;

    // 0x1410b17de: xor r10, r9
    r10 = t98;

    // 0x1410b17e1: imul r10, r8
    r10 = t99;

    // 0x1410b17e5: xor r10, rdi
    r10 = t100;

    // 0x1410b17ef: mov rcx, r10
    rcx = v16956;

    // 0x1410b17f2: sub rcx, rdx
    rcx = t101;

    // 0x1410b17f5: sub rcx, rsi
    rcx = v16976;

    // 0x1410b1802: add rdi, rcx
    rdi = t102;

    // 0x1410b180f: mov r15, qword ptr [rbp - 0x1b8]
    r15 = v3606;

    // 0x1410b1816: mov r10, r15
    r10 = v17004;

    // 0x1410b1819: xor r10, r9
    r10 = t103;

    // 0x1410b181c: imul r10, r9
    r10 = t104;

    // 0x1410b1820: mov rcx, r10
    rcx = v17015;

    // 0x1410b1823: shr rcx, 0x3c
    rcx = t105;

    // 0x1410b1827: mov r8, r10
    r8 = v17015;

    // 0x1410b182a: shr r8, 0x20
    r8 = t106;

    // 0x1410b182e: shr r8, cl
    r8 = t107;

    // 0x1410b1831: xor r8, r10
    r8 = t108;

    // 0x1410b183e: mov rbx, r15
    rbx = v17004;

    // 0x1410b1841: xor rbx, r11
    rbx = t109;

    // 0x1410b1844: imul rbx, r11
    rbx = t110;

    // 0x1410b1848: mov rcx, rbx
    rcx = v17062;

    // 0x1410b184b: shr rcx, 0x3c
    rcx = t111;

    // 0x1410b184f: mov r10, rbx
    r10 = v17062;

    // 0x1410b1852: shr r10, 0x20
    r10 = t112;

    // 0x1410b1856: shr r10, cl
    r10 = t113;

    // 0x1410b1859: imul r8, r9
    r8 = t114;

    // 0x1410b185d: xor r10, rbx
    r10 = t115;

    // 0x1410b1860: imul r10, r11
    r10 = t116;

    // 0x1410b1864: xor r10, r8
    r10 = t117;

    // 0x1410b1871: mov r11, r15
    r11 = v17004;

    // 0x1410b1874: xor r11, r9
    r11 = t118;

    // 0x1410b1877: imul r11, r9
    r11 = t119;

    // 0x1410b187b: mov rcx, r11
    rcx = v17124;

    // 0x1410b187e: shr rcx, 0x3c
    rcx = t120;

    // 0x1410b1882: mov rbx, r11
    rbx = v17124;

    // 0x1410b1885: shr rbx, 0x20
    rbx = t121;

    // 0x1410b1889: shr rbx, cl
    rbx = t122;

    // 0x1410b1896: xor rcx, r10
    rcx = t123;

    // 0x1410b1899: xor rbx, r11
    rbx = t124;

    // 0x1410b189c: imul rbx, r9
    rbx = t125;

    // 0x1410b18a0: xor rbx, r8
    rbx = t126;

    // 0x1410b18ad: xor r11, rbx
    r11 = t127;

    // 0x1410b18b0: or r11, rcx
    r11 = t128;

    // 0x1410b18bd: mov r10, r15
    r10 = v17004;

    // 0x1410b18c0: xor r10, r9
    r10 = t129;

    // 0x1410b18c3: imul r10, r9
    r10 = t130;

    // 0x1410b18c7: mov rcx, r10
    rcx = v17207;

    // 0x1410b18ca: shr rcx, 0x3c
    rcx = t131;

    // 0x1410b18ce: mov rbx, r10
    rbx = v17207;

    // 0x1410b18d1: shr rbx, 0x20
    rbx = t132;

    // 0x1410b18d5: shr rbx, cl
    rbx = t133;

    // 0x1410b18d8: xor rbx, r10
    rbx = t134;

    // 0x1410b18db: imul rbx, r9
    rbx = t135;

    // 0x1410b18df: xor rbx, r8
    rbx = t136;

    // 0x1410b18ec: xor rcx, rbx
    rcx = t137;

    // 0x1410b18f7: add r9, rdx
    r9 = v16565;

    // 0x1410b18fa: mov r14, qword ptr [rbp - 0x68]
    r14 = v2824;

    // 0x1410b190e: sub r10, r9
    r10 = t138;

    // 0x1410b1911: add r9, qword ptr [rbp - 0x2a8]
    r9 = t139;

    // 0x1410b1923: add r9, r10
    r9 = v17298;

    // 0x1410b1926: or rcx, r11
    rcx = t140;

    // 0x1410b192f: sete r12b
    r12 = t141;

    // 0x1410b1940: xor r15, r11
    r15 = t142;

    // 0x1410b1943: imul r15, r11
    r15 = t143;

    // 0x1410b1947: mov rcx, r15
    rcx = v17358;

    // 0x1410b194a: shr rcx, 0x3c
    rcx = t144;

    // 0x1410b194e: mov r14, r15
    r14 = v17358;

    // 0x1410b1951: shr r14, 0x20
    r14 = t145;

    // 0x1410b1955: shr r14, cl
    r14 = t146;

    // 0x1410b1958: xor r14, r15
    r14 = t147;

    // 0x1410b195b: imul r14, r11
    r14 = t148;

    // 0x1410b195f: xor r14, r8
    r14 = t149;

    // 0x1410b1969: mov rcx, r14
    rcx = v17398;

    // 0x1410b196c: sub rcx, rdx
    rcx = t150;

    // 0x1410b196f: sub rcx, rsi
    rcx = v17418;

    // 0x1410b1972: sub rcx, rdi
    rcx = v17426;

    // 0x1410b1975: sub rcx, r10
    rcx = v17434;

    // 0x1410b1982: add rdx, rcx
    rdx = t151;

    // 0x1410b198d: add rdx, r9
    rdx = v17323;

    // 0x1410b19a4: imul rcx, qword ptr [rbp - 0x2a0]
    rcx = t152;

    // 0x1410b19b3: mov esi, ecx
    rsi = t153;

    // 0x1410b19bf: imul rcx, rsi
    rcx = t154;

    // 0x1410b19cd: imul rdx, rsi
    rdx = t155;

    // 0x1410b19eb: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3567;

    // 0x1410b19f2: lea rsi, [rdx + r10]
    rsi = t156;

    // 0x1410b19f6: mov r8, qword ptr [rbp - 0x88]
    r8 = v16087;

    // 0x1410b19fd: imul r8, rsi
    r8 = t157;

    // 0x1410b1a01: sub rdx, r8
    rdx = t158;

    // 0x1410b1a04: add rdi, rdx
    rdi = t159;

    // 0x1410b1a07: mov r11, qword ptr [rbp - 0x18]
    r11 = v16395;

    // 0x1410b1a0b: imul rdi, r11
    rdi = v17570;

    // 0x1410b1a0f: add r8, rdi
    r8 = t160;

    // 0x1410b1a12: add rcx, r8
    rcx = t161;

    // 0x1410b1a15: sub rsi, r8
    rsi = t162;

    // 0x1410b1a18: mov r14, qword ptr [rbp - 0x10]
    r14 = v16444;

    // 0x1410b1a1c: mov r8, r14
    r8 = v17608;

    // 0x1410b1a1f: imul r8, rsi
    r8 = v17600;

    // 0x1410b1a23: mov r9, qword ptr [rbp - 0x48]
    r9 = v16887;

    // 0x1410b1a27: or r9, qword ptr [rbp - 0x38]
    r9 = v16859;

    // 0x1410b1a2f: add rax, rdx
    rax = t163;

    // 0x1410b1a32: sub rax, rdi
    rax = t164;

    // 0x1410b1a35: sub rax, r8
    rax = t165;

    // 0x1410b1a3c: lea r9, [r8 + rax]
    r9 = v17612;

    // 0x1410b1a40: add rcx, r9
    rcx = t166;

    // 0x1410b1a43: sub rsi, r9
    rsi = t167;

    // 0x1410b1a50: imul r9, r10
    r9 = t168;

    // 0x1410b1a54: add r9, rdx
    r9 = t169;

    // 0x1410b1a57: sub r9, rdi
    r9 = t170;

    // 0x1410b1a5a: sub r9, r8
    r9 = t171;

    // 0x1410b1a5d: sub r9, rax
    r9 = v17704;

    // 0x1410b1a65: add rcx, rsi
    rcx = v17666;

    // 0x1410b1a68: sub r9, rsi
    r9 = v17712;

    // 0x1410b1a6f: add r9, rcx
    r9 = v17724;

    // 0x1410b1a79: mov rax, r14
    rax = v17608;

    // 0x1410b1a83: mov rdx, rax
    rdx = v17765;

    // 0x1410b1a86: mov rcx, qword ptr [rbp - 0x280]
    rcx = v3580;

    // 0x1410b1a8d: imul rdx, rcx
    rdx = v17785;

    // 0x1410b1a9b: imul rcx, rax
    rcx = t172;

    // 0x1410b1aa2: imul rax, rdx
    rax = t173;

    // 0x1410b1ab4: imul rdx, rax
    rdx = t174;

    // 0x1410b1ab8: add rdx, rcx
    rdx = t175;

    // 0x1410b1ad9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6604;

    // 0x1410b1ae3: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3757;

    // 0x1410b1aec: add rcx, rcx
    rcx = v17869;

    // 0x1410b1aef: mov rax, rdx
    rax = v17867;

    // 0x1410b1af2: sub rax, rcx
    rax = v17884;

    // 0x1410b1b00: sub r13, rcx
    r13 = v17894;

    // 0x1410b1b03: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3710;

    // 0x1410b1b0a: mov rsi, r9
    rsi = v17915;

    // 0x1410b1b0d: mov rcx, qword ptr [rbp - 0x270]
    rcx = v4774;

    // 0x1410b1b14: add rsi, rcx
    rsi = v17919;

    // 0x1410b1b17: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3723;

    // 0x1410b1b22: add rsi, rdx
    rsi = v17931;

    // 0x1410b1b25: add rsi, rax
    rsi = v17886;

    // 0x1410b1b32: add rax, rcx
    rax = v17919;

    // 0x1410b1b39: add rax, rdx
    rax = v17931;

    // 0x1410b1b3c: add r13, r13
    r13 = v17960;

    // 0x1410b1b43: sub rcx, r13
    rcx = v17975;

    // 0x1410b1b4f: sub rax, r13
    rax = v17977;

    // 0x1410b1b5a: sub rax, rdi
    rax = v18030;

    // 0x1410b1b67: mov r8, qword ptr [rbp - 0x78]
    r8 = v5719;

    // 0x1410b1b6b: mov rdx, r8
    rdx = v18077;

    // 0x1410b1b6e: add rdx, rsi
    rdx = v17941;

    // 0x1410b1b71: sub rsi, r13
    rsi = v17941;

    // 0x1410b1b74: sub rsi, rdi
    rsi = v18089;

    // 0x1410b1b77: add rax, rax
    rax = v18070;

    // 0x1410b1b81: sub rsi, rax
    rsi = v18097;

    // 0x1410b1b92: mov r12, rdx
    r12 = v18081;

    // 0x1410b1b95: sub r12, r13
    r12 = v18152;

    // 0x1410b1b98: mov r8, qword ptr [rbp - 0x278]
    r8 = v4803;

    // 0x1410b1ba2: sub rax, rcx
    rax = v18164;

    // 0x1410b1ba5: mov rdi, qword ptr [rbp - 0x178]
    rdi = v6821;

    // 0x1410b1bb3: add rdx, r9
    rdx = v18176;

    // 0x1410b1bb6: add rdx, rax
    rdx = v18189;

    // 0x1410b1bb9: add rax, r12
    rax = v18154;

    // 0x1410b1bbc: sub r12, rcx
    r12 = v18154;

    // 0x1410b1bbf: add rsi, rsi
    rsi = v18143;

    // 0x1410b1bc2: mov r14, r12
    r14 = v18213;

    // 0x1410b1bc5: sub r14, rsi
    r14 = v18229;

    // 0x1410b1bce: sub rdx, r13
    rdx = v18197;

    // 0x1410b1bd1: sub rdx, rsi
    rdx = v18248;

    // 0x1410b1bd4: sub rax, rsi
    rax = v18205;

    // 0x1410b1bd7: add rcx, rcx
    rcx = v18241;

    // 0x1410b1bda: sub rdx, rcx
    rdx = v18256;

    // 0x1410b1be4: sub rax, rcx
    rax = v18264;

    // 0x1410b1bed: add rax, rax
    rax = v18318;

    // 0x1410b1bf0: mov r11, rdx
    r11 = v18280;

    // 0x1410b1bf3: sub rdx, rax
    rdx = v18280;

    // 0x1410b1bfa: mov rax, qword ptr [rbp - 0x28]
    rax = v13457;

    // 0x1410b1c07: mov r15, r9
    r15 = v18356;

    // 0x1410b1c28: mov rcx, r13
    rcx = v18404;

    // 0x1410b1c2e: mov rax, qword ptr [rbp - 0x20]
    rax = v17825;

    // 0x1410b1c32: add rbx, rax
    rbx = t176;

    // 0x1410b1c41: sub rax, rbx
    rax = v18422;

    // 0x1410b1c52: mov rbx, qword ptr [rbp - 0x90]
    rbx = v17907;

    // 0x1410b1c5c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v17975;

    // 0x1410b1c63: mov r8, qword ptr [rbp - 0xb8]
    r8 = v18004;

    // 0x1410b1c71: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v18051;

    // 0x1410b1c82: mov r10, qword ptr [rbp - 0xf8]
    r10 = v18097;

    // 0x1410b1c8c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v18124;

    // 0x1410b1cb4: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v18264;

    // 0x1410b1cdc: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v17894;

    // 0x1410b1cf5: mov r12, rbx
    r12 = v18470;

    // 0x1410b1d50: mov r12, qword ptr [rbp - 0x318]
    r12 = v3452;

    // 0x1410b1d6f: mov rbx, qword ptr [rbp - 0x310]
    rbx = v3779;

    // 0x1410b1d81: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v18560;

    // 0x1410b1d8d: mov rdi, qword ptr [rbp - 0x308]
    rdi = v4815;

    // 0x1410b1d9e: mov rbx, qword ptr [rbp - 0x90]
    rbx = v18585;

    // 0x1410b1db8: mov r14, qword ptr [rbp - 0xf8]
    r14 = v18669;

    // 0x1410b1dc4: mov rdx, qword ptr [rbp - 0x300]
    rdx = v5731;

    // 0x1410b1de2: mov rdx, qword ptr [rbp - 0x288]
    rdx = v3218;

    // 0x1410b1de9: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v6637;

    // 0x1410b1e03: mov r12, qword ptr [rbp - 0x78]
    r12 = v18176;

    // 0x1410b1e1a: or rax, r13
    rax = v18959;

    // 0x1410b1e39: mov rax, qword ptr [rbp - 0x20]
    rax = v18447;

    // 0x1410b1e3d: add rcx, rax
    rcx = t177;

    // 0x1410b1e40: add rdx, rax
    rdx = t178;

    // 0x1410b1e43: mov rax, qword ptr [rbp - 0x30]
    rax = v17804;

    // 0x1410b1e47: add rax, qword ptr [rbp - 0x150]
    rax = t179;

    // 0x1410b1e4e: add rax, qword ptr [rbp - 0x178]
    rax = v19128;

    // 0x1410b1e55: mov r15, qword ptr [rbp - 8]
    r15 = v17306;

    // 0x1410b1e5d: sub rdx, rcx
    rdx = v19118;

    // 0x1410b1e60: add rax, rcx
    rax = v19136;

    // 0x1410b1e63: mov r9, rax
    r9 = v19158;

    // 0x1410b1e66: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2805;

    // 0x1410b1e75: mov rsi, qword ptr [rbp - 0x298]
    rsi = v3593;

    // 0x1410b1e7c: mov rax, rsi
    rax = v19187;

    // 0x1410b1e82: mov r13, qword ptr [rbp - 0x80]
    r13 = v17342;

    // 0x1410b1e8a: add r9, rdx
    r9 = v19166;

    // 0x1410b1eb7: sub r9, rdx
    r9 = v19247;

    // 0x1410b1ebe: add r9, rdx
    r9 = v19243;

    // 0x1410b1ec1: add r9, rsi
    r9 = v19187;

    // 0x1410b1ed5: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v2989;

    // 0x1410b1edc: or r10, rax
    r10 = v19300;

    // 0x1410b1edf: mov rdx, qword ptr [rbp - 0x68]
    rdx = v17765;

    // 0x1410b1ee3: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v3632;

    // 0x1410b1eea: imul rdx, rcx
    rdx = v19318;

    // 0x1410b1ef8: imul rcx, rax
    rcx = t180;

    // 0x1410b1eff: imul rax, rdx
    rax = t181;

    // 0x1410b1f11: imul rdx, rax
    rdx = t182;

    // 0x1410b1f15: add rdx, rcx
    rdx = t183;

    // 0x1410b1f32: mov rax, qword ptr [rbp - 0xb0]
    rax = v6604;

    // 0x1410b1f39: add rax, r12
    rax = v19040;

    // 0x1410b1f3c: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v6801;

    // 0x1410b1f43: add rsi, rsi
    rsi = v19395;

    // 0x1410b1f46: mov r8, rax
    r8 = v19387;

    // 0x1410b1f49: mov r14, rax
    r14 = v19387;

    // 0x1410b1f4c: sub r8, rsi
    r8 = v19405;

    // 0x1410b1f5a: mov r9, r8
    r9 = v19409;

    // 0x1410b1f64: mov r11, r8
    r11 = v19436;

    // 0x1410b1f6a: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3606;

    // 0x1410b1f71: mov rax, qword ptr [rbp - 0xe8]
    rax = v3132;

    // 0x1410b1f78: sub rsi, rax
    rsi = v19454;

    // 0x1410b1f7b: mov rcx, r13
    rcx = v19198;

    // 0x1410b1f7e: or rcx, r15
    rcx = v19144;

    // 0x1410b1f88: mov r12, r15
    r12 = v19144;

    // 0x1410b1f8b: or r10, qword ptr [rbp - 0x38]
    r10 = v16859;

    // 0x1410b1f8f: or r10, rcx
    r10 = v19468;

    // 0x1410b1f92: or r10, qword ptr [rbp - 0x10]
    r10 = v16444;

    // 0x1410b1f96: or r10, qword ptr [rbp - 0x48]
    r10 = v19502;

    // 0x1410b1fa1: imul rsi, r10
    rsi = v19458;

    // 0x1410b1fa5: add rsi, rax
    rsi = v19527;

    // 0x1410b1faf: add rdi, rdx
    rdi = t184;

    // 0x1410b1fb7: sub rdx, rdi
    rdx = v19358;

    // 0x1410b1fdf: mov rsi, qword ptr [rbp - 0x2d8]
    rsi = v8168;

    // 0x1410b1fe6: mov r11, qword ptr [rbp - 0x2d0]
    r11 = v8374;

    // 0x1410b1fed: mov r15, qword ptr [rbp - 0x1d8]
    r15 = v8393;

    // 0x1410b2003: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v9480;

    // 0x1410b201e: mov rcx, qword ptr [rbp - 0x158]
    rcx = v15339;

    // 0x1410b2033: or r10, r8
    r10 = v19603;

    // 0x1410b2052: add r8, rdx
    r8 = t185;

    // 0x1410b2055: add r9, rdx
    r9 = t186;

    // 0x1410b2058: mov rcx, qword ptr [rbp - 0x28]
    rcx = v19337;

    // 0x1410b205c: add rcx, qword ptr [rbp - 0xd8]
    rcx = t187;

    // 0x1410b2063: add rcx, rdi
    rcx = v19741;

    // 0x1410b206a: sub r9, r8
    r9 = v19731;

    // 0x1410b206d: add rcx, r8
    rcx = v19749;

    // 0x1410b2074: add rcx, r9
    rcx = v19769;

    // 0x1410b208d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v16087;

    // 0x1410b2094: mov rdi, rsi
    rdi = v19808;

    // 0x1410b20a5: mov rdx, rdi
    rdx = v19812;

    // 0x1410b20ac: add rdx, r10
    rdx = v19804;

    // 0x1410b20dd: add r9, rcx
    r9 = v19847;

    // 0x1410b20e0: add r9, rdi
    r9 = v19872;

    // 0x1410b20e3: imul r9, qword ptr [rbp - 0x18]
    r9 = v19880;

    // 0x1410b20e8: add rdx, r9
    rdx = v19888;

    // 0x1410b2100: add r8, rdi
    r8 = v19900;

    // 0x1410b2103: add r9, rdi
    r9 = v19900;

    // 0x1410b2106: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16444;

    // 0x1410b210a: imul rdi, r8
    rdi = v19918;

    // 0x1410b2117: mov r13, qword ptr [rbp - 0x40]
    r13 = v17618;

    // 0x1410b211f: add rdx, r9
    rdx = v19966;

    // 0x1410b2122: sub r8, r9
    r8 = v19956;

    // 0x1410b2125: mov r11, qword ptr [rbp - 0xb0]
    r11 = v19468;

    // 0x1410b2130: add r8, rdx
    r8 = v19970;

    // 0x1410b213d: mov rax, qword ptr [rbp - 0x320]
    rax = v3645;

    // 0x1410b2148: mov r9, rsi
    r9 = v19808;

    // 0x1410b214b: mov rbx, rsi
    rbx = v19808;

    // 0x1410b2160: add rdi, rdx
    rdi = v20004;

    // 0x1410b218d: add rdx, r10
    rdx = v20032;

    // 0x1410b2190: add r9, r10
    r9 = v20032;

    // 0x1410b2193: mov rax, qword ptr [rbp - 0x68]
    rax = v17765;

    // 0x1410b2197: mov r10, rax
    r10 = v20064;

    // 0x1410b219e: add rdi, r10
    rdi = v20068;

    // 0x1410b21a1: sub r9, r10
    r9 = v20056;

    // 0x1410b21a4: sub rdx, r10
    rdx = v20048;

    // 0x1410b21ab: add rdi, r9
    rdi = v20096;

    // 0x1410b21ae: sub rdx, r9
    rdx = v20088;

    // 0x1410b21b5: add rdx, rdi
    rdx = v20100;

    // 0x1410b21c2: mov rsi, qword ptr [rbp - 0x330]
    rsi = v3658;

    // 0x1410b21cd: mov r10, rbx
    r10 = v20010;

    // 0x1410b21e2: add rcx, r9
    rcx = v20132;

    // 0x1410b221e: add r9, r11
    r9 = v20169;

    // 0x1410b2225: sub r11, r9
    r11 = v20169;

    // 0x1410b2228: add r10, r11
    r10 = v20203;

    // 0x1410b222b: add rsi, r11
    rsi = v20203;

    // 0x1410b222e: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3723;

    // 0x1410b2235: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3757;

    // 0x1410b223c: add rdi, rax
    rdi = v20229;

    // 0x1410b223f: mov r15, qword ptr [rbp - 0x338]
    r15 = v3731;

    // 0x1410b2246: add r15, r15
    r15 = v20239;

    // 0x1410b2249: mov r11, rdi
    r11 = v20231;

    // 0x1410b224c: sub r11, r15
    r11 = v20249;

    // 0x1410b224f: mov r15, r11
    r15 = v20251;

    // 0x1410b225a: add r11, rcx
    r11 = v20263;

    // 0x1410b2264: add r14, r14
    r14 = v20273;

    // 0x1410b2267: mov r12, r11
    r12 = v20265;

    // 0x1410b226a: sub r11, r14
    r11 = v20265;

    // 0x1410b2298: mov r12, qword ptr [rbp - 0xe0]
    r12 = v15959;

    // 0x1410b22ba: mov r12, qword ptr [rbp - 0x328]
    r12 = v2673;

    // 0x1410b22c1: mov rax, qword ptr [rbp - 0xc0]
    rax = v17475;

    // 0x1410b22cc: mov rax, qword ptr [rbp - 0x148]
    rax = v17744;

    // 0x1410b22d8: mov rax, qword ptr [rbp - 0x30]
    rax = v19204;

    // 0x1410b22e1: mov rax, qword ptr [rbp - 0xa8]
    rax = v19275;

    // 0x1410b22ed: mov rax, qword ptr [rbp - 0x1b8]
    rax = v19531;

    // 0x1410b22fc: mov rax, qword ptr [rbp - 0x28]
    rax = v19781;

    // 0x1410b231f: or r14, r11
    r14 = v20335;

    // 0x1410b233e: sub rsi, r10
    rsi = v20219;

    // 0x1410b2341: add rax, rsi
    rax = v20522;

    // 0x1410b2344: add rcx, rsi
    rcx = v20528;

    // 0x1410b2347: add r9, qword ptr [rbp - 0xe8]
    r9 = v20148;

    // 0x1410b234e: add r9, r10
    r9 = v20298;

    // 0x1410b2356: sub rcx, rax
    rcx = v20548;

    // 0x1410b2359: add r9, rax
    r9 = v20572;

    // 0x1410b2361: add r9, rcx
    r9 = v20592;

    // 0x1410b2376: mov r11, qword ptr [rbp - 0x340]
    r11 = v3671;

    // 0x1410b237d: imul rax, r11
    rax = t188;

    // 0x1410b2381: mov rdi, qword ptr [rbp - 0x88]
    rdi = v16087;

    // 0x1410b2396: imul rcx, rdi
    rcx = t189;

    // 0x1410b23a4: imul rdx, rdi
    rdx = t190;

    // 0x1410b23a8: imul rdi, r11
    rdi = t191;

    // 0x1410b23b6: imul r9, rdi
    r9 = t192;

    // 0x1410b23ba: add r9, rax
    r9 = t193;

    // 0x1410b23c7: mov r13, qword ptr [rbp - 0x110]
    r13 = v2805;

    // 0x1410b23de: mov r14, qword ptr [rbp - 0x348]
    r14 = v3684;

    // 0x1410b23e5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v19847;

    // 0x1410b23e9: add rbx, r14
    rbx = t194;

    // 0x1410b23ec: xor rbx, r8
    rbx = t195;

    // 0x1410b23f9: mov r8, r11
    r8 = v20617;

    // 0x1410b23fc: mov rax, r11
    rax = v20617;

    // 0x1410b23ff: imul rax, r10
    rax = t196;

    // 0x1410b2403: add rbx, rax
    rbx = t197;

    // 0x1410b2410: imul rax, rdi
    rax = t198;

    // 0x1410b2414: add rbx, rax
    rbx = t199;

    // 0x1410b2417: mov rsi, qword ptr [rbp - 0x18]
    rsi = v16395;

    // 0x1410b241b: imul rbx, rsi
    rbx = v20735;

    // 0x1410b241f: add r9, rbx
    r9 = t200;

    // 0x1410b2422: sub rax, rbx
    rax = t201;

    // 0x1410b2428: imul r10, r11
    r10 = t202;

    // 0x1410b2436: imul r11, r8
    r11 = t203;

    // 0x1410b243a: add r10, rax
    r10 = t204;

    // 0x1410b243d: add r11, rax
    r11 = t205;

    // 0x1410b245b: add r15, rdx
    r15 = t206;

    // 0x1410b245e: imul r15, rsi
    r15 = v20810;

    // 0x1410b2462: mov rbx, qword ptr [rbp - 0x10]
    rbx = v16444;

    // 0x1410b2466: imul r8, rbx
    r8 = v20800;

    // 0x1410b246a: sub rdx, r15
    rdx = t207;

    // 0x1410b2477: add rdi, rdx
    rdi = t208;

    // 0x1410b247a: imul rdi, rbx
    rdi = v20838;

    // 0x1410b247e: imul rbx, r10
    rbx = v20782;

    // 0x1410b2482: add r9, rbx
    r9 = t209;

    // 0x1410b2485: sub r11, rbx
    r11 = t210;

    // 0x1410b2488: sub r10, rbx
    r10 = t211;

    // 0x1410b248b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v17618;

    // 0x1410b2493: add r9, r11
    r9 = v20854;

    // 0x1410b2496: sub r10, r11
    r10 = v20870;

    // 0x1410b2499: mov rax, qword ptr [rbp - 0xb0]
    rax = v19468;

    // 0x1410b24a4: add r10, r9
    r10 = v20884;

    // 0x1410b24bc: mov r11, r14
    r11 = v20692;

    // 0x1410b24bf: sub r11, r9
    r11 = t212;

    // 0x1410b24cc: add r10, r11
    r10 = t213;

    // 0x1410b24cf: imul r10, qword ptr [rbp - 0x1e0]
    r10 = v20946;

    // 0x1410b24e4: add r11, r10
    r11 = t214;

    // 0x1410b24fd: mov r14, qword ptr [rbp - 0x350]
    r14 = v3697;

    // 0x1410b2504: imul r10, r14
    r10 = t215;

    // 0x1410b2508: mov r13, qword ptr [rbp - 0x68]
    r13 = t216;

    // 0x1410b250c: imul r13, r14
    r13 = t217;

    // 0x1410b251a: mov rbx, r13
    rbx = v20999;

    // 0x1410b251d: imul rbx, r11
    rbx = t218;

    // 0x1410b2521: add rbx, r10
    rbx = t219;

    // 0x1410b2524: imul r13, r9
    r13 = t220;

    // 0x1410b2532: imul r9, r14
    r9 = t221;

    // 0x1410b2536: add r9, r13
    r9 = t222;

    // 0x1410b253d: imul r14, r11
    r14 = t223;

    // 0x1410b2541: add r14, r13
    r14 = t224;

    // 0x1410b2544: add rbx, r9
    rbx = v21011;

    // 0x1410b2547: sub r14, r9
    r14 = v21045;

    // 0x1410b254e: add r14, rbx
    r14 = v21053;

    // 0x1410b2559: mov r9, qword ptr [rbp - 0x108]
    r9 = v16956;

    // 0x1410b2560: sub r9, r8
    r9 = t225;

    // 0x1410b256d: add rsi, r9
    rsi = t226;

    // 0x1410b2570: mov r14, qword ptr [rbp - 0x48]
    r14 = v16887;

    // 0x1410b2578: lea r9, [r8 + rsi]
    r9 = v20824;

    // 0x1410b257c: mov rbx, qword ptr [rbp - 0x2a8]
    rbx = v3554;

    // 0x1410b2593: mov r10, qword ptr [rbp - 0x168]
    r10 = v17398;

    // 0x1410b259a: sub r10, r9
    r10 = t227;

    // 0x1410b259d: mov r13, qword ptr [rbp - 8]
    r13 = v17306;

    // 0x1410b25a5: sub r10, r11
    r10 = v21142;

    // 0x1410b25b2: add r9, r10
    r9 = t228;

    // 0x1410b25b8: add r8, rsi
    r8 = v21174;

    // 0x1410b25bb: add r8, r11
    r8 = v21182;

    // 0x1410b25cb: mov r11, qword ptr [rbp - 0x80]
    r11 = v17342;

    // 0x1410b25d3: add rsi, r9
    rsi = v21200;

    // 0x1410b25f3: sub rdx, rdi
    rdx = t229;

    // 0x1410b2600: add rsi, rdx
    rsi = t230;

    // 0x1410b2608: sub rdx, rsi
    rdx = v21254;

    // 0x1410b2615: add r8, rdx
    r8 = t231;

    // 0x1410b261c: sub rdx, r8
    rdx = v21276;

    // 0x1410b2629: add r9, rdx
    r9 = t232;

    // 0x1410b2630: sub rdx, r9
    rdx = v21298;

    // 0x1410b263d: add r10, rdx
    r10 = t233;

    // 0x1410b2644: add rcx, qword ptr [rbp - 0x290]
    rcx = t234;

    // 0x1410b264b: add rcx, r15
    rcx = t235;

    // 0x1410b264e: add rcx, rdi
    rcx = t236;

    // 0x1410b2651: add rcx, rsi
    rcx = v21358;

    // 0x1410b2654: add rcx, r8
    rcx = v21366;

    // 0x1410b2657: add rcx, r9
    rcx = v21374;

    // 0x1410b265a: add rcx, r10
    rcx = v21382;

    // 0x1410b2667: add rax, rcx
    rax = t237;

    // 0x1410b266a: add rax, qword ptr [rbp - 0xc0]
    rax = t238;

    // 0x1410b2678: pop rbp
    rbp = v2057;

    // 0x14140fede: mov rbp, rsp
    rbp = v21429;

    // 0x14140fee1: sub rsp, 0x138
    rsp = 0x7fff001fecf8;

    // 0x14140fee8: mov rax, qword ptr [r12]
    rax = v20398;

    // 0x14140fef3: mov rax, qword ptr [r12 + 8]
    rax = v20411;

    // 0x14140fefc: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14140ff04: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14140ff13: mov r11, qword ptr [r12 + 0x198]
    r11 = v21214;

    // 0x14140ff3a: mov rdi, rdx
    rdi = v21520;

    // 0x14140ff56: mov r9, rdx
    r9 = v21552;

    // 0x14140ff67: mov rcx, rdx
    rcx = v21569;

    // 0x14140ff6a: mov r10, rdx
    r10 = v21569;

    // 0x14140ff84: add rax, rdx
    rax = v21603;

    // 0x14140ffa4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v20424;

    // 0x14140ffad: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v20463;

    // 0x14140ffb9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v19992;

    // 0x14140ffc5: mov rcx, qword ptr [r12 + 0x108]
    rcx = v20120;

    // 0x14140ffd4: mov rcx, qword ptr [r12 + 0x128]
    rcx = v20596;

    // 0x14140ffe3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v20906;

    // 0x14140fff2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v21073;

    // 0x14141001c: mov rcx, r10
    rcx = v21579;

    // 0x141410065: mov rcx, rdi
    rcx = v21522;

    // 0x141410068: or rcx, r9
    rcx = v21850;

    // 0x14141006b: imul rcx, rdx
    rcx = v21782;

    // 0x14141009f: mov rax, r10
    rax = v21579;

    // 0x1414100c8: or rsi, rdx
    rsi = v21807;

    // 0x1414100cf: imul rcx, rsi
    rcx = v21935;

    // 0x1414101a1: mov rdx, rbx
    rdx = v21477;

    // 0x1414101d2: mov r14, qword ptr [rbp - 0x18]
    r14 = v21579;

    // 0x1414101d6: mov rdx, r14
    rdx = v22298;

    // 0x1414101ed: mov r9, qword ptr [rbp - 0x10]
    r9 = v21973;

    // 0x1414101f1: imul rdx, r9
    rdx = v22312;

    // 0x141410202: add r12, r13
    r12 = 0xc9062866371e9330;

    // 0x14141020e: add r8, rsi
    r8 = v22250;

    // 0x14141021b: mov rbx, r15
    rbx = v22355;

    // 0x14141022b: imul rax, qword ptr [rbp - 0x80]
    rax = t239;

    // 0x141410230: lea rdx, [r15 + rax]
    rdx = t240;

    // 0x141410238: and rdx, rcx
    rdx = t241;

    // 0x14141023f: shr rax, 0x26
    rax = t242;

    // 0x141410246: adc eax, r15d
    rax = t243;

    // 0x141410249: shl rax, 0x26
    rax = t244;

    // 0x14141024d: sub rdx, r8
    rdx = t245;

    // 0x141410250: add rdx, rax
    rdx = t246;

    // 0x141410253: mov rbx, qword ptr [rbp - 0x28]
    rbx = v21837;

    // 0x14141025b: add r8, rdx
    r8 = v22361;

    // 0x14141025e: add rdx, rsi
    rdx = v22357;

    // 0x1414102a6: imul rcx, r9
    rcx = v22571;

    // 0x1414102aa: mov r11, qword ptr [rbp - 0x38]
    r11 = v21477;

    // 0x141410334: mov r11, r10
    r11 = v22760;

    // 0x14141033b: mov rcx, r8
    rcx = v22712;

    // 0x141410341: mov rdx, rcx
    rdx = v22775;

    // 0x141410359: mov rcx, r10
    rcx = v22760;

    // 0x14141038f: mov r14, r11
    r14 = v22852;

    // 0x141410399: mov rcx, r14
    rcx = v22900;

    // 0x1414103a0: mov rdx, r14
    rdx = v22900;

    // 0x1414103c1: mov r8, r11
    r8 = v22852;

    // 0x1414103cb: mov rcx, r8
    rcx = v22965;

    // 0x1414103d2: mov r14, r8
    r14 = v22965;

    // 0x1414103f0: mov r15, r11
    r15 = v22852;

    // 0x1414103fa: mov rcx, r15
    rcx = v23023;

    // 0x141410401: mov r8, r15
    r8 = v23023;

    // 0x141410408: shr r8, cl
    r8 = v23038;

    // 0x141410433: mov rcx, r11
    rcx = v23088;

    // 0x14141043a: mov rdi, r11
    rdi = v23088;

    // 0x14141048a: mov rcx, qword ptr [rbp - 8]
    rcx = v22312;

    // 0x14141048e: sub rcx, rsi
    rcx = v23218;

    // 0x141410491: imul rcx, r9
    rcx = v23220;

    // 0x141410499: add rsi, r12
    rsi = v22347;

    // 0x1414104aa: mov r11, qword ptr [rbp - 0x98]
    r11 = v21724;

    // 0x1414104b1: mov rdi, r11
    rdi = v23264;

    // 0x1414104b4: xor rdi, rdx
    rdi = t247;

    // 0x1414104b7: imul rdi, rdx
    rdi = t248;

    // 0x1414104bb: mov rcx, rdi
    rcx = v23275;

    // 0x1414104be: shr rcx, 0x3c
    rcx = t249;

    // 0x1414104c2: mov r8, rdi
    r8 = v23275;

    // 0x1414104c5: shr r8, 0x20
    r8 = t250;

    // 0x1414104c9: shr r8, cl
    r8 = t251;

    // 0x1414104d6: mov r10, r11
    r10 = v23264;

    // 0x1414104d9: mov rbx, r11
    rbx = v23264;

    // 0x1414104dc: xor r10, r9
    r10 = t252;

    // 0x1414104df: imul r10, r9
    r10 = t253;

    // 0x1414104e3: mov rcx, r10
    rcx = v23317;

    // 0x1414104e6: shr rcx, 0x3c
    rcx = t254;

    // 0x1414104ea: mov r11, r10
    r11 = v23317;

    // 0x1414104ed: shr r11, 0x20
    r11 = t255;

    // 0x1414104f1: shr r11, cl
    r11 = t256;

    // 0x1414104f4: xor r8, rdi
    r8 = t257;

    // 0x1414104f7: imul r8, rdx
    r8 = t258;

    // 0x1414104fb: xor r11, r10
    r11 = t259;

    // 0x1414104fe: imul r11, r9
    r11 = t260;

    // 0x141410502: xor r11, r8
    r11 = t261;

    // 0x14141050f: add r9, r11
    r9 = t262;

    // 0x14141051c: mov rdi, rbx
    rdi = v23308;

    // 0x14141051f: xor rdi, rdx
    rdi = t263;

    // 0x141410522: imul rdi, rdx
    rdi = t264;

    // 0x141410526: mov rcx, rdi
    rcx = v23396;

    // 0x141410529: shr rcx, 0x3c
    rcx = t265;

    // 0x14141052d: mov r10, rdi
    r10 = v23396;

    // 0x141410530: shr r10, 0x20
    r10 = t266;

    // 0x141410534: shr r10, cl
    r10 = t267;

    // 0x141410537: xor r10, rdi
    r10 = t268;

    // 0x14141053a: imul r10, rdx
    r10 = t269;

    // 0x14141053e: xor r10, r8
    r10 = t270;

    // 0x14141054b: xor rdi, r10
    rdi = t271;

    // 0x141410558: mov r10, rbx
    r10 = v23308;

    // 0x14141055b: xor r10, rdx
    r10 = t272;

    // 0x14141055e: imul r10, rdx
    r10 = t273;

    // 0x141410562: mov rcx, r10
    rcx = v23463;

    // 0x141410565: shr rcx, 0x3c
    rcx = t274;

    // 0x141410569: mov r11, r10
    r11 = v23463;

    // 0x14141056c: shr r11, 0x20
    r11 = t275;

    // 0x141410570: shr r11, cl
    r11 = t276;

    // 0x141410573: xor r11, r10
    r11 = t277;

    // 0x141410576: imul r11, rdx
    r11 = t278;

    // 0x14141057a: xor r11, r8
    r11 = t279;

    // 0x141410587: xor rcx, r11
    rcx = t280;

    // 0x14141058c: or rcx, rdi
    rcx = t281;

    // 0x14141058f: sete dl
    rdx = t282;

    // 0x14141059c: mov r10, rbx
    r10 = v23308;

    // 0x14141059f: xor r10, rdi
    r10 = t283;

    // 0x1414105a2: imul r10, rdi
    r10 = t284;

    // 0x1414105a6: mov rcx, r10
    rcx = v23546;

    // 0x1414105a9: shr rcx, 0x3c
    rcx = t285;

    // 0x1414105ad: mov r11, r10
    r11 = v23546;

    // 0x1414105b0: shr r11, 0x20
    r11 = t286;

    // 0x1414105b4: shr r11, cl
    r11 = t287;

    // 0x1414105b7: xor r11, r10
    r11 = t288;

    // 0x1414105ba: imul r11, rdi
    r11 = t289;

    // 0x1414105be: xor r11, r8
    r11 = t290;

    // 0x1414105d1: sete r8b
    r8 = t291;

    // 0x1414105d5: and r8d, edx
    r8 = t292;

    // 0x1414105d8: imul r8, r9
    r8 = t293;

    // 0x1414105e6: mov r13, qword ptr [rbp - 0x70]
    r13 = v21672;

    // 0x1414105ea: mov rdi, r13
    rdi = v23626;

    // 0x1414105ed: xor rdi, rdx
    rdi = v23624;

    // 0x1414105f4: mov rcx, rdi
    rcx = v23637;

    // 0x1414105fb: mov r9, rdi
    r9 = v23637;

    // 0x141410612: mov r11, r13
    r11 = v23626;

    // 0x141410615: xor r11, r10
    r11 = v23673;

    // 0x14141061c: mov rcx, r11
    rcx = v23684;

    // 0x141410623: mov rdi, r11
    rdi = v23684;

    // 0x141410645: mov r10, r13
    r10 = v23626;

    // 0x141410648: xor r10, rdx
    r10 = v23735;

    // 0x14141064f: mov rcx, r10
    rcx = v23746;

    // 0x141410656: mov r11, r10
    r11 = v23746;

    // 0x141410684: mov r15, qword ptr [rbp - 0x90]
    r15 = v21492;

    // 0x14141068e: mov r14, qword ptr [rbp - 0x30]
    r14 = v21552;

    // 0x1414106a3: sub r10, r8
    r10 = t294;

    // 0x1414106a6: add r10, 0x4cc50
    r10 = t295;

    // 0x1414106c1: mov r11, r13
    r11 = v23626;

    // 0x1414106c4: xor r11, rdi
    r11 = v23866;

    // 0x1414106c7: imul r11, rdi
    r11 = 0xb96d81cd37818591;

    // 0x1414106cb: mov rcx, r11
    rcx = v23877;

    // 0x1414106d2: mov rbx, r11
    rbx = v23877;

    // 0x1414106e6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v22712;

    // 0x1414106f4: mov rsi, r14
    rsi = v23815;

    // 0x141410718: mov rdi, rcx
    rdi = v23960;

    // 0x141410729: mov rdx, r13
    rdx = v23626;

    // 0x14141072c: xor rdx, rax
    rdx = v23980;

    // 0x141410733: mov rcx, rdx
    rcx = v23991;

    // 0x14141073a: mov r14, rdx
    r14 = v23991;

    // 0x14141074b: xor r14, r9
    r14 = 0x776a316c4e6dc14f;

    // 0x14141074e: add r10, r8
    r10 = v23620;

    // 0x141410751: mov rax, r14
    rax = v24031;

    // 0x141410754: sub rax, r10
    rax = t296;

    // 0x141410761: add rbx, rax
    rbx = t297;

    // 0x14141076e: mov r8, qword ptr [rbp - 0x60]
    r8 = v22355;

    // 0x141410772: mov rsi, r8
    rsi = v24068;

    // 0x14141077c: mov rcx, rsi
    rcx = v24079;

    // 0x141410783: mov rax, rsi
    rax = v24079;

    // 0x141410791: add rbx, r10
    rbx = v24038;

    // 0x141410797: imul rax, rdx
    rax = 0x47e6ba43cc5a52f2;

    // 0x1414107a5: mov rdi, r8
    rdi = v24068;

    // 0x1414107a8: mov r10, r8
    r10 = v24068;

    // 0x1414107b2: mov rcx, rdi
    rcx = v24144;

    // 0x1414107b9: mov rsi, rdi
    rsi = v24144;

    // 0x1414107de: mov rcx, r8
    rcx = v24200;

    // 0x1414107e5: mov rdx, r8
    rdx = v24200;

    // 0x1414107f9: xor r9, rsi
    r9 = 0xe944dcf04a2fa07c;

    // 0x141410803: xor rdx, rax
    rdx = 0xfbce895a2762ee47;

    // 0x141410806: movabs rsi, 0x8ccb351b2b1dd74d
    rsi = 0x8ccb351b2b1dd74d;

    // 0x141410810: mov r8, r10
    r8 = v24135;

    // 0x141410816: imul r8, rsi
    r8 = 0xea8913da3c69aa70;

    // 0x14141081a: mov rcx, r8
    rcx = v24267;

    // 0x14141081d: shr rcx, 0x3c
    rcx = 0xe;

    // 0x141410821: mov rdi, r8
    rdi = v24267;

    // 0x141410828: shr rdi, cl
    rdi = 0x3aa24;

    // 0x14041d760: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x14041d765;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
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
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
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
    *(uint8_t*)0x7fff001feecf = t319;
    *(uint8_t*)0x7fff001feece = t320;
    *(uint8_t*)0x7fff001feecd = t321;
    *(uint8_t*)0x7fff001feecc = t322;
    *(uint8_t*)0x7fff001feecb = t323;
    *(uint8_t*)0x7fff001feeca = t324;
    *(uint8_t*)0x7fff001feec9 = t325;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001fef2f = t333;
    *(uint8_t*)0x7fff001fef2e = t334;
    *(uint8_t*)0x7fff001fef2d = t335;
    *(uint8_t*)0x7fff001fef2c = t336;
    *(uint8_t*)0x7fff001fef2b = t337;
    *(uint8_t*)0x7fff001fef2a = t338;
    *(uint8_t*)0x7fff001fef29 = t339;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t340;
    *(uint8_t*)0x7fff001fef3e = t341;
    *(uint8_t*)0x7fff001fef3d = t342;
    *(uint8_t*)0x7fff001fef3c = t343;
    *(uint8_t*)0x7fff001fef3b = t344;
    *(uint8_t*)0x7fff001fef3a = t345;
    *(uint8_t*)0x7fff001fef39 = t346;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t347;
    *(uint8_t*)0x7fff001fef46 = t348;
    *(uint8_t*)0x7fff001fef45 = t349;
    *(uint8_t*)0x7fff001fef44 = t350;
    *(uint8_t*)0x7fff001fef43 = t351;
    *(uint8_t*)0x7fff001fef42 = t352;
    *(uint8_t*)0x7fff001fef41 = t353;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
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
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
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

    // 0x14041d76f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421615ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421615df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410af010: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410af023: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x1410af03e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x85cef6ddcb36ef6e;

    // 0x1410af0cf: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2948;

    // 0x1410af0ec: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1c0c26f1d237c61d;

    // 0x1410af0f2: mov qword ptr [rbp - 0x1e0], rdx
    *(uint64_t*)0x7fff001fec50 = v2989;

    // 0x1410af105: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1c0c26f1d237c61e;

    // 0x1410af128: mov qword ptr [rbp - 0x1a8], rdx
    *(uint64_t*)0x7fff001fec88 = v3019;

    // 0x1410af159: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3113;

    // 0x1410af179: mov qword ptr [rbp - 0x1d8], rdx
    *(uint64_t*)0x7fff001fec58 = v3145;

    // 0x1410af18a: cmp rax, rcx
    *(bytes<0>*)<sym> = v3158;

    // 0x1410af1a4: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x7f;
    *(uint8_t*)0x7fff001febac = 0xff;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x1f;
    *(uint8_t*)0x7fff001feba9 = 0xed;
    *(uint64_t*)0x7fff001feba8 = v3218;

    // 0x1410af1d8: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x1410af1ec: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0xd8;
    *(uint8_t*)0x7fff001feb4e = 0xbe;
    *(uint8_t*)0x7fff001feb4d = 0x27;
    *(uint8_t*)0x7fff001feb4c = 0x45;
    *(uint8_t*)0x7fff001feb4b = 0x87;
    *(uint8_t*)0x7fff001feb4a = 0x79;
    *(uint8_t*)0x7fff001feb49 = 0x17;
    *(uint64_t*)0x7fff001feb48 = v3288;

    // 0x1410af1f7: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3307;

    // 0x1410af208: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v3332;

    // 0x1410af222: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3351;

    // 0x1410af231: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3132;

    // 0x1410af23b: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af242: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3373;

    // 0x1410af257: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v2824;

    // 0x1410af25b: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v3452;

    // 0x1410af26f: mov dword ptr [rbp - 0x244], eax
    *(uint8_t*)0x7fff001febef = 0xe6;
    *(uint8_t*)0x7fff001febee = 0x3d;
    *(uint8_t*)0x7fff001febed = 0x53;
    *(uint8_t*)0x7fff001febec = 0x34;
    *(uint32_t*)0x7fff001febec = 0xe63d5334;

    // 0x1410af27c: cmp rcx, r15
    *(bytes<0>*)<sym> = v3504;

    // 0x1410af296: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x7;
    *(uint8_t*)0x7fff001feb8e = 0xac;
    *(uint8_t*)0x7fff001feb8d = 0x52;
    *(uint8_t*)0x7fff001feb8c = 0xed;
    *(uint8_t*)0x7fff001feb8b = 0xec;
    *(uint8_t*)0x7fff001feb8a = 0xba;
    *(uint8_t*)0x7fff001feb89 = 0xa3;
    *(uint64_t*)0x7fff001feb88 = v3554;

    // 0x1410af2a2: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t382;
    *(uint8_t*)0x7fff001fec96 = t383;
    *(uint8_t*)0x7fff001fec95 = t384;
    *(uint8_t*)0x7fff001fec94 = t385;
    *(uint8_t*)0x7fff001fec93 = t386;
    *(uint8_t*)0x7fff001fec92 = t387;
    *(uint8_t*)0x7fff001fec91 = t388;
    *(uint64_t*)0x7fff001fec90 = v3567;

    // 0x1410af2ae: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = t389;
    *(uint8_t*)0x7fff001febb6 = t390;
    *(uint8_t*)0x7fff001febb5 = t391;
    *(uint8_t*)0x7fff001febb4 = t392;
    *(uint8_t*)0x7fff001febb3 = t393;
    *(uint8_t*)0x7fff001febb2 = t394;
    *(uint8_t*)0x7fff001febb1 = t395;
    *(uint64_t*)0x7fff001febb0 = v3580;

    // 0x1410af2ba: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x60;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x4;
    *(uint64_t*)0x7fff001feb98 = v3593;

    // 0x1410af2c9: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t396;
    *(uint8_t*)0x7fff001fec7e = t397;
    *(uint8_t*)0x7fff001fec7d = t398;
    *(uint8_t*)0x7fff001fec7c = t399;
    *(uint8_t*)0x7fff001fec7b = t400;
    *(uint8_t*)0x7fff001fec7a = t401;
    *(uint8_t*)0x7fff001fec79 = t402;
    *(uint64_t*)0x7fff001fec78 = v3606;

    // 0x1410af2d8: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x1;
    *(uint8_t*)0x7fff001feba3 = 0x40;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x3d;
    *(uint64_t*)0x7fff001feba0 = v3619;

    // 0x1410af2e7: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = t403;
    *(uint8_t*)0x7fff001feb96 = t404;
    *(uint8_t*)0x7fff001feb95 = t405;
    *(uint8_t*)0x7fff001feb94 = t406;
    *(uint8_t*)0x7fff001feb93 = t407;
    *(uint8_t*)0x7fff001feb92 = t408;
    *(uint8_t*)0x7fff001feb91 = t409;
    *(uint64_t*)0x7fff001feb90 = v3632;

    // 0x1410af2f6: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3645;

    // 0x1410af305: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3658;

    // 0x1410af314: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = t410;
    *(uint8_t*)0x7fff001feaf6 = t411;
    *(uint8_t*)0x7fff001feaf5 = t412;
    *(uint8_t*)0x7fff001feaf4 = t413;
    *(uint8_t*)0x7fff001feaf3 = t414;
    *(uint8_t*)0x7fff001feaf2 = t415;
    *(uint8_t*)0x7fff001feaf1 = t416;
    *(uint64_t*)0x7fff001feaf0 = v3671;

    // 0x1410af323: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = t417;
    *(uint8_t*)0x7fff001feaee = t418;
    *(uint8_t*)0x7fff001feaed = t419;
    *(uint8_t*)0x7fff001feaec = t420;
    *(uint8_t*)0x7fff001feaeb = t421;
    *(uint8_t*)0x7fff001feaea = t422;
    *(uint8_t*)0x7fff001feae9 = t423;
    *(uint64_t*)0x7fff001feae8 = v3684;

    // 0x1410af332: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = t424;
    *(uint8_t*)0x7fff001feae6 = t425;
    *(uint8_t*)0x7fff001feae5 = t426;
    *(uint8_t*)0x7fff001feae4 = t427;
    *(uint8_t*)0x7fff001feae3 = t428;
    *(uint8_t*)0x7fff001feae2 = t429;
    *(uint8_t*)0x7fff001feae1 = t430;
    *(uint64_t*)0x7fff001feae0 = v3697;

    // 0x1410af33d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3710;

    // 0x1410af353: mov qword ptr [rbp - 0x338], rsi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3731;

    // 0x1410af36d: mov qword ptr [rbp - 0x310], rdi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3779;

    // 0x1410af379: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3723;

    // 0x1410af3d0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3912;

    // 0x1410af3d7: mov dword ptr [rbp - 0x230], esi
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1410af3dd: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3757;

    // 0x1410af3ec: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3961;

    // 0x1410af3f6: mov dword ptr [rbp - 0x180], esi
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1410af416: cmp bx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af421: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4049;

    // 0x1410af429: mov qword ptr [rbp - 0x328], r12
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x7f;
    *(uint8_t*)0x7fff001feb0c = 0xff;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x1f;
    *(uint8_t*)0x7fff001feb09 = 0xee;
    *(uint64_t*)0x7fff001feb08 = v2673;

    // 0x1410af43f: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af449: cmp cx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af474: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af4a6: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v4266;

    // 0x1410af4b9: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4288;

    // 0x1410af4c7: mov dword ptr [rbp - 0x234], r13d
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x1410af4d3: mov dword ptr [rbp - 0x22c], eax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x1410af4ed: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x3419;

    // 0x1410af4f3: cmp word ptr [rbp - 0x180], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af506: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af51e: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af525: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af534: cmp word ptr [rbp - 0x20], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af541: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af563: cmp word ptr [rbp - 0x78], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af570: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af5c5: cmp rdx, r8
    *(bytes<0>*)<sym> = v4673;

    // 0x1410af630: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v4815;

    // 0x1410af647: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4843;

    // 0x1410af684: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v4930;

    // 0x1410af692: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v4803;

    // 0x1410af69f: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4979;

    // 0x1410af6b8: mov dword ptr [rbp - 0x1c0], r8d
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1410af6c5: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af6ce: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af6f2: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af70f: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af745: mov qword ptr [rbp - 0x270], r15
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v4774;

    // 0x1410af752: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5261;

    // 0x1410af767: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v5283;

    // 0x1410af775: mov dword ptr [rbp - 0x228], r12d
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x1410af780: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5317;

    // 0x1410af78a: cmp word ptr [rbp - 0x18], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af79c: test r13d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af7ad: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af7ba: test r11d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af7e1: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af7e7: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af802: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af80f: cmp word ptr [rbp - 0x30], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af84d: mov dword ptr [rbp - 0x12c], ecx
    *(uint8_t*)0x7fff001fed07 = 0x66;
    *(uint8_t*)0x7fff001fed06 = 0x37;
    *(uint8_t*)0x7fff001fed05 = 0xb4;
    *(uint8_t*)0x7fff001fed04 = 0xcb;
    *(uint32_t*)0x7fff001fed04 = 0x6637b4cb;

    // 0x1410af86b: cmp rcx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v5638;

    // 0x1410af8a8: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v5731;

    // 0x1410af8c4: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5719;

    // 0x1410af90a: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v5859;

    // 0x1410af921: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5897;

    // 0x1410af928: mov dword ptr [rbp - 0x224], ecx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x1410af932: mov dword ptr [rbp - 0x30], r8d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1410af947: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af94f: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af962: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1410af97a: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af998: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410af9c9: mov qword ptr [rbp - 0x268], rdi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6175;

    // 0x1410af9dc: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v6197;

    // 0x1410af9ea: mov dword ptr [rbp - 0x220], r14d
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x1410af9f7: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1410afa1a: cmp word ptr [rbp - 0x18], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afa2b: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afa3e: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afa50: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afa5a: cmp word ptr [rbp - 0x20], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afa68: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afa83: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afa90: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afab9: mov dword ptr [rbp - 0x128], ecx
    *(uint32_t*)0x7fff001fed08 = 0x570afb65;

    // 0x1410afad7: cmp rdx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v6550;

    // 0x1410afb1a: mov qword ptr [rbp - 0x2f0], rdi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v6637;

    // 0x1410afb45: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afb4b: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afb57: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1410afb8e: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v6801;

    // 0x1410afba8: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v6604;

    // 0x1410afbf5: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v6946;

    // 0x1410afc05: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v6821;

    // 0x1410afc11: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v6990;

    // 0x1410afc35: cmp ax, bx
    *(bytes<0>*)<sym> = 0xff00;

    // 0x1410afc4b: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x100;

    // 0x1410afc54: cmp r15w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afc6d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7148;

    // 0x1410afc7c: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afcaa: mov dword ptr [rbp - 0x20], r14d
    *(uint32_t*)0x7fff001fee10 = 0x3501;

    // 0x1410afcba: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v7263;

    // 0x1410afccf: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v7285;

    // 0x1410afcd9: mov dword ptr [rbp - 0x214], eax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x1410afce6: mov dword ptr [rbp - 0x218], r15d
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x8;
    *(uint32_t*)0x7fff001fec18 = 0x8;

    // 0x1410afcf2: cmp r13w, di
    *(bytes<0>*)<sym> = 0xfcda;

    // 0x1410afd04: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x326;

    // 0x1410afd15: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afd22: test r11d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afd4e: cmp edi, edx
    *(bytes<0>*)<sym> = 0x326;

    // 0x1410afd53: test dword ptr [rbp - 0x60], 0x3fff
    *(bytes<0>*)<sym> = 0x326;

    // 0x1410afd70: cmp word ptr [rbp - 0x20], di
    *(bytes<0>*)<sym> = 0xfbb4;

    // 0x1410afd7c: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x3bb4;

    // 0x1410afdb9: mov dword ptr [rbp - 0x240], r12d
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1410afe69: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afe9e: mov qword ptr [rbp - 0x2c0], r10
    *(uint8_t*)0x7fff001feb77 = 0xef;
    *(uint8_t*)0x7fff001feb76 = 0x60;
    *(uint8_t*)0x7fff001feb75 = 0x14;
    *(uint8_t*)0x7fff001feb74 = 0x1a;
    *(uint8_t*)0x7fff001feb73 = 0x7c;
    *(uint8_t*)0x7fff001feb72 = 0xf;
    *(uint8_t*)0x7fff001feb71 = 0x23;
    *(uint64_t*)0x7fff001feb70 = v7799;

    // 0x1410afeb1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410afee4: mov dword ptr [rbp - 0x23c], ebx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x1;
    *(uint32_t*)0x7fff001febf4 = 0x1;

    // 0x1410afefe: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aff09: mov dword ptr [rbp - 0x238], ecx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x1;
    *(uint32_t*)0x7fff001febf8 = 0x1;

    // 0x1410aff2a: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v8042;

    // 0x1410aff55: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe66c5cc50c4f4016;

    // 0x1410aff85: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v8112;

    // 0x1410aff93: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x7f;
    *(uint8_t*)0x7fff001feb5c = 0xff;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x1f;
    *(uint8_t*)0x7fff001feb59 = 0xea;
    *(uint64_t*)0x7fff001feb58 = v8168;

    // 0x1410affae: cmp rsi, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v8191;

    // 0x1410b0041: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x1;
    *(uint8_t*)0x7fff001feb63 = 0x40;
    *(uint8_t*)0x7fff001feb62 = 0xc;
    *(uint8_t*)0x7fff001feb61 = 0xb7;
    *(uint64_t*)0x7fff001feb60 = v8374;

    // 0x1410b004c: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v8393;

    // 0x1410b005a: cmp rax, 0x24
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b006e: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v8450;

    // 0x1410b00be: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8545;

    // 0x1410b00e5: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8610;

    // 0x1410b0130: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8731;

    // 0x1410b014d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8792;

    // 0x1410b016b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8845;

    // 0x1410b0191: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v8902;

    // 0x1410b028f: mov qword ptr [rbp - 0x2b8], rbx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x40;
    *(uint8_t*)0x7fff001feb7a = 0xc9;
    *(uint8_t*)0x7fff001feb79 = 0x81;
    *(uint64_t*)0x7fff001feb78 = v8947;

    // 0x1410b02c9: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v9480;

    // 0x1410b02f3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9526;

    // 0x1410b0305: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9555;

    // 0x1410b0315: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v9587;

    // 0x1410b0328: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v9619;

    // 0x1410b032c: and dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x100;

    // 0x1410b033e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v9663;

    // 0x1410b0344: mov dword ptr [rbp - 0x17c], ecx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x1;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x100;

    // 0x1410b034e: mov dword ptr [rbp - 0x210], r11d
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0xb;
    *(uint32_t*)0x7fff001fec20 = 0xb;

    // 0x1410b035f: mov dword ptr [rbp - 0x20c], edi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x3b;
    *(uint8_t*)0x7fff001fec24 = 0x2d;
    *(uint32_t*)0x7fff001fec24 = 0x3b2d;

    // 0x1410b0382: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v9760;

    // 0x1410b0390: mov dword ptr [rbp - 0xc0], r15d
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1410b039a: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v9798;

    // 0x1410b03a3: cmp word ptr [rbp - 0x40], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b03b2: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b03bc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9855;

    // 0x1410b03c3: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b03cb: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9836;

    // 0x1410b03e2: cmp word ptr [rbp - 0x48], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0425: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v10020;

    // 0x1410b0434: mov dword ptr [rbp - 0x204], r15d
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x1410b044f: cmp si, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0463: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b046f: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0489: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v10009;

    // 0x1410b049b: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v10189;

    // 0x1410b04ae: mov dword ptr [rbp - 0x1f8], esi
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x1410b04b6: mov dword ptr [rbp - 0x208], eax
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1410b04d0: cmp word ptr [rbp - 0x138], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b04e7: cmp si, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b04ee: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10307;

    // 0x1410b050b: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v10185;

    // 0x1410b0517: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10210;

    // 0x1410b051e: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v10137;

    // 0x1410b053c: mov dword ptr [rbp - 0x1fc], edi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1410b0544: mov dword ptr [rbp - 0x11c], ebx
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1410b0556: cmp dx, word ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0xff00;

    // 0x1410b0560: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1410b0568: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b056f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10507;

    // 0x1410b0598: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v10330;

    // 0x1410b05be: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10414;

    // 0x1410b05d8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10667;

    // 0x1410b05e8: mov dword ptr [rbp - 0x1f0], ebx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x1410b05f1: mov dword ptr [rbp - 0x200], r15d
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1410b0609: cmp r11w, word ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b061a: cmp r11w, word ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0626: mov dword ptr [rbp - 0xd0], esi
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1410b069e: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1410b06a7: mov dword ptr [rbp - 0x120], r9d
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1410b06ba: mov dword ptr [rbp - 0x1f4], eax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x1410b0720: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0x326;

    // 0x1410b072b: cmp bx, word ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0736: mov dword ptr [rbp - 0x124], esi
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x1410b0747: cmp dword ptr [rbp - 0xc4], r14d
    *(bytes<0>*)<sym> = 0x100;

    // 0x1410b0752: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v11170;

    // 0x1410b079c: mov dword ptr [rbp - 0x188], edi
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1410b07a9: mov dword ptr [rbp - 0x1e4], eax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x3;
    *(uint8_t*)0x7fff001fec4c = 0x26;
    *(uint32_t*)0x7fff001fec4c = 0x326;

    // 0x1410b07b2: mov dword ptr [rbp - 0x1ec], r13d
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x1410b07bd: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x326;

    // 0x1410b07c9: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v11369;

    // 0x1410b07d2: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x326;

    // 0x1410b07e4: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x2;
    *(uint8_t*)0x7fff001fed41 = 0x6;
    *(uint32_t*)0x7fff001fed40 = 0x2064c;

    // 0x1410b07f3: mov dword ptr [rbp - 0x138], edi
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x44;

    // 0x1410b0801: cmp si, word ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b080d: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1410b081d: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1;
    *(uint8_t*)0x7fff001fec71 = 0x3;
    *(uint64_t*)0x7fff001fec70 = v11472;

    // 0x1410b0838: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11528;

    // 0x1410b0859: mov dword ptr [rbp - 0x1c8], eax
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x27;
    *(uint32_t*)0x7fff001fec68 = 0x2790;

    // 0x1410b0862: mov dword ptr [rbp - 0x198], ebx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x27;
    *(uint32_t*)0x7fff001fec98 = 0x274c;

    // 0x1410b0876: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v11595;

    // 0x1410b0892: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v11640;

    // 0x1410b08a3: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v11661;

    // 0x1410b08b1: cmp word ptr [rbp - 0x230], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b08cb: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b08dc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11720;

    // 0x1410b08ed: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0903: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0914: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0930: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0961: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1410b096d: cmp bx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0975: test dword ptr [rbp - 0x208], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b098d: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v11936;

    // 0x1410b0998: cmp word ptr [rbp - 0x180], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b09b1: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b09c1: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v11994;

    // 0x1410b09cf: cmp si, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b09e5: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b09fb: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0a03: test dword ptr [rbp - 0x11c], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0a1e: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v11780;

    // 0x1410b0a28: mov dword ptr [rbp - 0xe0], r11d
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1410b0a5a: cmp word ptr [rbp - 0x224], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0a6b: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0a79: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1410b0a83: cmp r15w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0a8a: test dword ptr [rbp - 0x200], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0abb: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v12196;

    // 0x1410b0ad4: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1410b0adf: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v12399;

    // 0x1410b0af2: test eax, 0x3fff
    *(bytes<0>*)<sym> = 0x326;

    // 0x1410b0b08: cmp ax, dx
    *(bytes<0>*)<sym> = 0xfcda;

    // 0x1410b0b19: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0b21: test dword ptr [rbp - 0x120], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0b65: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1410b0b75: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12595;

    // 0x1410b0b7f: cmp cx, word ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0b94: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0ba5: mov dword ptr [rbp - 0x70], ebx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1410b0ba8: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0bb2: test dword ptr [rbp - 0x1ec], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0cb5: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x326;

    // 0x1410b0cbb: test dword ptr [rbp - 0x1c0], 0x3fff
    *(bytes<0>*)<sym> = 0x326;

    // 0x1410b0cda: cmp r9w, word ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0cf6: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0d68: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13310;

    // 0x1410b0d8b: cmp word ptr [rbp - 0x198], bx
    *(bytes<0>*)<sym> = 0xffbc;

    // 0x1410b0dd2: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v13457;

    // 0x1410b0e34: cmp word ptr [rbp - 0x17c], cx
    *(bytes<0>*)<sym> = 0xc599;

    // 0x1410b0e41: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b0e66: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xfffffb67;

    // 0x1410b0e7c: mov dword ptr [rbp - 0x38], r13d
    *(uint32_t*)0x7fff001fedf8 = 0xd5;

    // 0x1410b0e86: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v13741;

    // 0x1410b0e90: cmp cx, dx
    *(bytes<0>*)<sym> = 0xcbb6;

    // 0x1410b0ec5: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fedf0 = 0x2700;

    // 0x1410b0ed0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v13853;

    // 0x1410b0ede: cmp word ptr [rbp - 0x60], cx
    *(bytes<0>*)<sym> = 0xffb4;

    // 0x1410b0ee8: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x4c;

    // 0x1410b0ef8: cmp si, cx
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x1410b0f03: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x3ff8;

    // 0x1410b0f23: test dword ptr [rbp - 0x48], 0x3fff
    *(bytes<0>*)<sym> = 0x36b;

    // 0x1410b0f35: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x36b;

    // 0x1410b0f5d: cmp word ptr [rbp - 0x40], r9w
    *(bytes<0>*)<sym> = 0xff2b;

    // 0x1410b0fe3: cmp bx, cx
    *(bytes<0>*)<sym> = 0xeec1;

    // 0x1410b1023: cmp r14w, ax
    *(bytes<0>*)<sym> = 0xca3f;

    // 0x1410b1041: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0xc;

    // 0x1410b104d: cmp dx, cx
    *(bytes<0>*)<sym> = 0xe9bd;

    // 0x1410b1093: cmp ax, cx
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x1410b10e6: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1000;

    // 0x1410b1107: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xa04;

    // 0x1410b1121: cmp word ptr [rbp - 8], r15w
    *(bytes<0>*)<sym> = 0xf5fc;

    // 0x1410b1141: cmp ax, r15w
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x1410b1148: test r14w, r14w
    *(bytes<0>*)<sym> = 0x8;

    // 0x1410b117a: cmp r12w, word ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xa08;

    // 0x1410b1182: cmp r12w, si
    *(bytes<0>*)<sym> = 0x10;

    // 0x1410b11b7: cmp dx, si
    *(bytes<0>*)<sym> = 0xc1ae;

    // 0x1410b11cc: cmp si, ax
    *(bytes<0>*)<sym> = 0x24;

    // 0x1410b11e9: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xffffd9f8;

    // 0x1410b11f4: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b1251: cmp r8b, 1
    *(bytes<0>*)<sym> = 0x16;

    // 0x1410b125c: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b12a1: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v15339;

    // 0x1410b12cc: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xffffdc40;

    // 0x1410b12d4: cmp r8w, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410b12f6: mov qword ptr [rsi + r9], rcx
    *(uint64_t*)0x7fff001fed18 = v15455;

    // 0x1410b1300: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b131d: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x1f80;

    // 0x1410b1335: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xffffdf80;

    // 0x1410b133e: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b1343: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b135d: mov dword ptr [rbp - 0x100], r14d
    *(uint8_t*)0x7fff001fed33 = 0x14;
    *(uint8_t*)0x7fff001fed32 = 0x74;
    *(uint8_t*)0x7fff001fed31 = 0xc;
    *(uint32_t*)0x7fff001fed30 = 0x14740c57;

    // 0x1410b144e: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t431;
    *(uint8_t*)0x7fff001fece6 = t432;
    *(uint8_t*)0x7fff001fece5 = t433;
    *(uint8_t*)0x7fff001fece4 = t434;
    *(uint8_t*)0x7fff001fece3 = t435;
    *(uint8_t*)0x7fff001fece2 = t436;
    *(uint8_t*)0x7fff001fece1 = t437;
    *(uint64_t*)0x7fff001fece0 = v15697;

    // 0x1410b1488: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v15959;

    // 0x1410b149e: mov dword ptr [rbp - 0x170], esi
    *(uint8_t*)0x7fff001fecc3 = 0x63;
    *(uint8_t*)0x7fff001fecc2 = 0x34;
    *(uint8_t*)0x7fff001fecc1 = 0x43;
    *(uint32_t*)0x7fff001fecc0 = 0x6334430d;

    // 0x1410b14e6: cmp r9, rcx
    *(bytes<0>*)<sym> = t438;

    // 0x1410b14f1: and ecx, esi
    *(bytes<0>*)<sym> = t439;

    // 0x1410b14f6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t440;
    *(uint8_t*)0x7fff001fedae = t441;
    *(uint8_t*)0x7fff001fedad = t442;
    *(uint8_t*)0x7fff001fedac = t443;
    *(uint8_t*)0x7fff001fedab = t444;
    *(uint8_t*)0x7fff001fedaa = t445;
    *(uint8_t*)0x7fff001feda9 = t446;
    *(uint64_t*)0x7fff001feda8 = v16087;

    // 0x1410b160b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v16395;

    // 0x1410b162f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v16444;

    // 0x1410b1666: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v16515;

    // 0x1410b179d: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v16859;

    // 0x1410b17b5: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v16887;

    // 0x1410b17e8: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t447;
    *(uint8_t*)0x7fff001fed2e = t448;
    *(uint8_t*)0x7fff001fed2d = t449;
    *(uint8_t*)0x7fff001fed2c = t450;
    *(uint8_t*)0x7fff001fed2b = t451;
    *(uint8_t*)0x7fff001fed2a = t452;
    *(uint8_t*)0x7fff001fed29 = t453;
    *(uint64_t*)0x7fff001fed28 = v16956;

    // 0x1410b191b: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v17306;

    // 0x1410b1962: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = t454;
    *(uint8_t*)0x7fff001fecce = t455;
    *(uint8_t*)0x7fff001feccd = t456;
    *(uint8_t*)0x7fff001feccc = t457;
    *(uint8_t*)0x7fff001feccb = t458;
    *(uint8_t*)0x7fff001fecca = t459;
    *(uint8_t*)0x7fff001fecc9 = t460;
    *(uint64_t*)0x7fff001fecc8 = v17398;

    // 0x1410b1985: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v17342;

    // 0x1410b1990: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t461;
    *(uint8_t*)0x7fff001fed76 = t462;
    *(uint8_t*)0x7fff001fed75 = t463;
    *(uint8_t*)0x7fff001fed74 = t464;
    *(uint8_t*)0x7fff001fed73 = t465;
    *(uint8_t*)0x7fff001fed72 = t466;
    *(uint8_t*)0x7fff001fed71 = t467;
    *(uint64_t*)0x7fff001fed70 = v17475;

    // 0x1410b19ac: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t468;
    *(uint8_t*)0x7fff001fed5e = t469;
    *(uint8_t*)0x7fff001fed5d = t470;
    *(uint8_t*)0x7fff001fed5c = t471;
    *(uint8_t*)0x7fff001fed5b = t472;
    *(uint8_t*)0x7fff001fed5a = t473;
    *(uint8_t*)0x7fff001fed59 = t474;
    *(uint64_t*)0x7fff001fed58 = v17503;

    // 0x1410b19b3: mov esi, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x1410b1a2b: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v17618;

    // 0x1410b1a72: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t476;
    *(uint8_t*)0x7fff001fecee = t477;
    *(uint8_t*)0x7fff001feced = t478;
    *(uint8_t*)0x7fff001fecec = t479;
    *(uint8_t*)0x7fff001feceb = t480;
    *(uint8_t*)0x7fff001fecea = t481;
    *(uint8_t*)0x7fff001fece9 = t482;
    *(uint64_t*)0x7fff001fece8 = v17744;

    // 0x1410b1a7f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v17765;

    // 0x1410b1aa6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t483;
    *(uint8_t*)0x7fff001fee06 = t484;
    *(uint8_t*)0x7fff001fee05 = t485;
    *(uint8_t*)0x7fff001fee04 = t486;
    *(uint8_t*)0x7fff001fee03 = t487;
    *(uint8_t*)0x7fff001fee02 = t488;
    *(uint8_t*)0x7fff001fee01 = t489;
    *(uint64_t*)0x7fff001fee00 = v17804;

    // 0x1410b1abb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t490;
    *(uint8_t*)0x7fff001fee16 = t491;
    *(uint8_t*)0x7fff001fee15 = t492;
    *(uint8_t*)0x7fff001fee14 = t493;
    *(uint8_t*)0x7fff001fee13 = t494;
    *(uint8_t*)0x7fff001fee12 = t495;
    *(uint8_t*)0x7fff001fee11 = t496;
    *(uint64_t*)0x7fff001fee10 = v17825;

    // 0x1410b1af9: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v17894;

    // 0x1410b1b28: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v17907;

    // 0x1410b1b3f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v17975;

    // 0x1410b1b46: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v18004;

    // 0x1410b1b56: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v18030;

    // 0x1410b1b5d: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v18051;

    // 0x1410b1b7a: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v18097;

    // 0x1410b1b84: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v18124;

    // 0x1410b1baf: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v18176;

    // 0x1410b1bdd: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v18264;

    // 0x1410b1be7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v18299;

    // 0x1410b1bf6: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v18335;

    // 0x1410b1c3a: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v18432;

    // 0x1410b1c44: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t497;
    *(uint8_t*)0x7fff001fee16 = t498;
    *(uint8_t*)0x7fff001fee15 = t499;
    *(uint8_t*)0x7fff001fee14 = t500;
    *(uint8_t*)0x7fff001fee13 = t501;
    *(uint8_t*)0x7fff001fee12 = t502;
    *(uint8_t*)0x7fff001fee11 = t503;
    *(uint64_t*)0x7fff001fee10 = v18447;

    // 0x1410b1c7b: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v18513;

    // 0x1410b1c96: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v18542;

    // 0x1410b1ca0: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v18560;

    // 0x1410b1cad: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v18585;

    // 0x1410b1cbe: and qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = 0x0;

    // 0x1410b1ccc: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v18651;

    // 0x1410b1cd3: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x19;
    *(uint8_t*)0x7fff001fed3a = 0xf5;
    *(uint8_t*)0x7fff001fed39 = 0x75;
    *(uint64_t*)0x7fff001fed38 = v18669;

    // 0x1410b1ce3: cmp qword ptr [rbp - 0xb0], rcx
    *(bytes<0>*)<sym> = v6604;

    // 0x1410b1ced: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1410b1cf8: cmp rbx, rdi
    *(bytes<0>*)<sym> = v18470;

    // 0x1410b1d00: cmp r12, rcx
    *(bytes<0>*)<sym> = v18720;

    // 0x1410b1d08: cmp r8, rdi
    *(bytes<0>*)<sym> = v18488;

    // 0x1410b1d11: cmp rsi, r10
    *(bytes<0>*)<sym> = v18513;

    // 0x1410b1d1a: cmp rdx, r10
    *(bytes<0>*)<sym> = v18542;

    // 0x1410b1d24: cmp r14, r11
    *(bytes<0>*)<sym> = v18578;

    // 0x1410b1d2d: cmp qword ptr [rbp - 0x58], r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b1d38: cmp qword ptr [rbp - 0x28], r15
    *(bytes<0>*)<sym> = 0xffffffffbf367f00;

    // 0x1410b1d42: cmp qword ptr [rbp - 0x50], r15
    *(bytes<0>*)<sym> = 0xfffffffffffe0000;

    // 0x1410b1d66: cmp r12, qword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = v18881;

    // 0x1410b1d88: cmp r15, r14
    *(bytes<0>*)<sym> = v18910;

    // 0x1410b1da5: cmp rbx, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b1dbf: cmp r14, r13
    *(bytes<0>*)<sym> = 0x8035744a;

    // 0x1410b1dd5: cmp r12, qword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = v18881;

    // 0x1410b1df9: cmp r15, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v18910;

    // 0x1410b1e07: cmp rbx, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b1e0d: cmp r14, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0xd91aba2d;

    // 0x1410b1e8d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t504;
    *(uint8_t*)0x7fff001fee06 = t505;
    *(uint8_t*)0x7fff001fee05 = t506;
    *(uint8_t*)0x7fff001fee04 = t507;
    *(uint8_t*)0x7fff001fee03 = t508;
    *(uint8_t*)0x7fff001fee02 = t509;
    *(uint8_t*)0x7fff001fee01 = t510;
    *(uint64_t*)0x7fff001fee00 = v19204;

    // 0x1410b1ec4: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v19275;

    // 0x1410b1f03: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v19337;

    // 0x1410b1f81: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v19468;

    // 0x1410b1f9a: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v19509;

    // 0x1410b1fa8: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t518;
    *(uint8_t*)0x7fff001fec7e = t519;
    *(uint8_t*)0x7fff001fec7d = t520;
    *(uint8_t*)0x7fff001fec7c = t521;
    *(uint8_t*)0x7fff001fec7b = t522;
    *(uint8_t*)0x7fff001fec7a = t523;
    *(uint8_t*)0x7fff001fec79 = t524;
    *(uint64_t*)0x7fff001fec78 = v19531;

    // 0x1410b1fcd: cmp r9, r11
    *(bytes<0>*)<sym> = 0xffffffff9276250a;

    // 0x1410b1fd9: cmp r8, r11
    *(bytes<0>*)<sym> = 0xffffffff7eed0000;

    // 0x1410b1ff4: mov qword ptr [r15 + rsi], r11
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x1;
    *(uint8_t*)0x7fff001feadb = 0x40;
    *(uint8_t*)0x7fff001feada = 0xc;
    *(uint8_t*)0x7fff001fead9 = 0xb7;
    *(uint64_t*)0x7fff001fead8 = v19629;

    // 0x1410b1ff8: cmp r14, qword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b2000: cmp r14, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b2077: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t525;
    *(uint8_t*)0x7fff001fee0e = t526;
    *(uint8_t*)0x7fff001fee0d = t527;
    *(uint8_t*)0x7fff001fee0c = t528;
    *(uint8_t*)0x7fff001fee0b = t529;
    *(uint8_t*)0x7fff001fee0a = t530;
    *(uint8_t*)0x7fff001fee09 = t531;
    *(uint64_t*)0x7fff001fee08 = v19781;

    // 0x1410b20d1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v19847;

    // 0x1410b21e5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20148;

    // 0x1410b2284: cmp r15, r12
    *(bytes<0>*)<sym> = 0xffffffff32f993cd;

    // 0x1410b2291: cmp r11, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b22ac: mov dword ptr [r12 + rbx], ecx
    *(uint32_t*)0x7fff001fed18 = 0x6334430d;

    // 0x1410b22b0: cmp rdi, rax
    *(bytes<0>*)<sym> = v20231;

    // 0x1410b22b7: cmp rdi, r15
    *(bytes<0>*)<sym> = v20231;

    // 0x1410b22c8: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t532;
    *(uint8_t*)0x7fff001fee46 = t533;
    *(uint8_t*)0x7fff001fee45 = t534;
    *(uint8_t*)0x7fff001fee44 = t535;
    *(uint8_t*)0x7fff001fee43 = t536;
    *(uint8_t*)0x7fff001fee42 = t537;
    *(uint8_t*)0x7fff001fee41 = t538;
    *(uint64_t*)0x7fff001fee40 = v20398;

    // 0x1410b22d3: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t539;
    *(uint8_t*)0x7fff001fee4e = t540;
    *(uint8_t*)0x7fff001fee4d = t541;
    *(uint8_t*)0x7fff001fee4c = t542;
    *(uint8_t*)0x7fff001fee4b = t543;
    *(uint8_t*)0x7fff001fee4a = t544;
    *(uint8_t*)0x7fff001fee49 = t545;
    *(uint64_t*)0x7fff001fee48 = v20411;

    // 0x1410b22dc: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t546;
    *(uint8_t*)0x7fff001fee76 = t547;
    *(uint8_t*)0x7fff001fee75 = t548;
    *(uint8_t*)0x7fff001fee74 = t549;
    *(uint8_t*)0x7fff001fee73 = t550;
    *(uint8_t*)0x7fff001fee72 = t551;
    *(uint8_t*)0x7fff001fee71 = t552;
    *(uint64_t*)0x7fff001fee70 = v20424;

    // 0x1410b22e8: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v20437;

    // 0x1410b22f4: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t553;
    *(uint8_t*)0x7fff001feece = t554;
    *(uint8_t*)0x7fff001feecd = t555;
    *(uint8_t*)0x7fff001feecc = t556;
    *(uint8_t*)0x7fff001feecb = t557;
    *(uint8_t*)0x7fff001feeca = t558;
    *(uint8_t*)0x7fff001feec9 = t559;
    *(uint64_t*)0x7fff001feec8 = v20450;

    // 0x1410b2300: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t560;
    *(uint8_t*)0x7fff001fef2e = t561;
    *(uint8_t*)0x7fff001fef2d = t562;
    *(uint8_t*)0x7fff001fef2c = t563;
    *(uint8_t*)0x7fff001fef2b = t564;
    *(uint8_t*)0x7fff001fef2a = t565;
    *(uint8_t*)0x7fff001fef29 = t566;
    *(uint64_t*)0x7fff001fef28 = v20463;

    // 0x1410b2308: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19992;

    // 0x1410b2310: mov qword ptr [r12 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v20120;

    // 0x1410b2364: mov qword ptr [r12 + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v20596;

    // 0x1410b2388: or qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t567;
    *(uint8_t*)0x7fff001fedce = t568;
    *(uint8_t*)0x7fff001fedcd = t569;
    *(uint8_t*)0x7fff001fedcc = t570;
    *(uint8_t*)0x7fff001fedcb = t571;
    *(uint8_t*)0x7fff001fedca = t572;
    *(uint8_t*)0x7fff001fedc9 = t573;
    *(uint64_t*)0x7fff001fedc8 = t216;

    // 0x1410b24a7: mov qword ptr [r12 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t574;
    *(uint8_t*)0x7fff001fef96 = t575;
    *(uint8_t*)0x7fff001fef95 = t576;
    *(uint8_t*)0x7fff001fef94 = t577;
    *(uint8_t*)0x7fff001fef93 = t578;
    *(uint8_t*)0x7fff001fef92 = t579;
    *(uint8_t*)0x7fff001fef91 = t580;
    *(uint64_t*)0x7fff001fef90 = v20906;

    // 0x1410b24e7: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t581;
    *(uint8_t*)0x7fff001fef9e = t582;
    *(uint8_t*)0x7fff001fef9d = t583;
    *(uint8_t*)0x7fff001fef9c = t584;
    *(uint8_t*)0x7fff001fef9b = t585;
    *(uint8_t*)0x7fff001fef9a = t586;
    *(uint8_t*)0x7fff001fef99 = t587;
    *(uint64_t*)0x7fff001fef98 = v20968;

    // 0x1410b2551: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t588;
    *(uint8_t*)0x7fff001fefb6 = t589;
    *(uint8_t*)0x7fff001fefb5 = t590;
    *(uint8_t*)0x7fff001fefb4 = t591;
    *(uint8_t*)0x7fff001fefb3 = t592;
    *(uint8_t*)0x7fff001fefb2 = t593;
    *(uint8_t*)0x7fff001fefb1 = t594;
    *(uint64_t*)0x7fff001fefb0 = v21073;

    // 0x1410b25d6: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x85;
    *(uint8_t*)0x7fff001fefde = 0xef;
    *(uint8_t*)0x7fff001fefdd = 0xfa;
    *(uint8_t*)0x7fff001fefdc = 0x8c;
    *(uint8_t*)0x7fff001fefdb = 0x7b;
    *(uint8_t*)0x7fff001fefda = 0xdd;
    *(uint8_t*)0x7fff001fefd9 = 0x61;
    *(uint64_t*)0x7fff001fefd8 = v21214;

    // 0x1410b25eb: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xd;
    *(uint8_t*)0x7fff001fefe6 = 0x9d;
    *(uint8_t*)0x7fff001fefe5 = 0xe6;
    *(uint8_t*)0x7fff001fefe4 = 0x6a;
    *(uint8_t*)0x7fff001fefe3 = 0xbd;
    *(uint8_t*)0x7fff001fefe2 = 0x15;
    *(uint8_t*)0x7fff001fefe1 = 0x1b;
    *(uint64_t*)0x7fff001fefe0 = v21235;

    // 0x14140fedd: push rbp
    *(uint8_t*)0x7fff001fee37 = t595;
    *(uint8_t*)0x7fff001fee36 = t596;
    *(uint8_t*)0x7fff001fee35 = t597;
    *(uint8_t*)0x7fff001fee34 = t598;
    *(uint8_t*)0x7fff001fee33 = t599;
    *(uint8_t*)0x7fff001fee32 = t600;
    *(uint8_t*)0x7fff001fee31 = t601;
    *(uint64_t*)0x7fff001fee30 = v21424;

    // 0x14140feec: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t602;
    *(uint8_t*)0x7fff001fed8e = t603;
    *(uint8_t*)0x7fff001fed8d = t604;
    *(uint8_t*)0x7fff001fed8c = t605;
    *(uint8_t*)0x7fff001fed8b = t606;
    *(uint8_t*)0x7fff001fed8a = t607;
    *(uint8_t*)0x7fff001fed89 = t608;
    *(uint64_t*)0x7fff001fed88 = v21451;

    // 0x14140fef8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t609;
    *(uint8_t*)0x7fff001fedbe = t610;
    *(uint8_t*)0x7fff001fedbd = t611;
    *(uint8_t*)0x7fff001fedbc = t612;
    *(uint8_t*)0x7fff001fedbb = t613;
    *(uint8_t*)0x7fff001fedba = t614;
    *(uint8_t*)0x7fff001fedb9 = t615;
    *(uint64_t*)0x7fff001fedb8 = v21464;

    // 0x14140ff0c: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v21479;

    // 0x14140ff34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf32500d205eda3d9;

    // 0x14140ff3d: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v21520;

    // 0x14140ff50: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf32500d205eda3da;

    // 0x14140ff59: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21552;

    // 0x14140ffa9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t616;
    *(uint8_t*)0x7fff001fedf6 = t617;
    *(uint8_t*)0x7fff001fedf5 = t618;
    *(uint8_t*)0x7fff001fedf4 = t619;
    *(uint8_t*)0x7fff001fedf3 = t620;
    *(uint8_t*)0x7fff001fedf2 = t621;
    *(uint8_t*)0x7fff001fedf1 = t622;
    *(uint64_t*)0x7fff001fedf0 = v21646;

    // 0x14140ffb5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t623;
    *(uint8_t*)0x7fff001fedb6 = t624;
    *(uint8_t*)0x7fff001fedb5 = t625;
    *(uint8_t*)0x7fff001fedb4 = t626;
    *(uint8_t*)0x7fff001fedb3 = t627;
    *(uint8_t*)0x7fff001fedb2 = t628;
    *(uint8_t*)0x7fff001fedb1 = t629;
    *(uint64_t*)0x7fff001fedb0 = v21659;

    // 0x14140ffc1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21672;

    // 0x14140ffcd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21685;

    // 0x14140ffdc: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21698;

    // 0x14140ffeb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t630;
    *(uint8_t*)0x7fff001fed16 = t631;
    *(uint8_t*)0x7fff001fed15 = t632;
    *(uint8_t*)0x7fff001fed14 = t633;
    *(uint8_t*)0x7fff001fed13 = t634;
    *(uint8_t*)0x7fff001fed12 = t635;
    *(uint8_t*)0x7fff001fed11 = t636;
    *(uint64_t*)0x7fff001fed10 = v21711;

    // 0x14140fffa: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t637;
    *(uint8_t*)0x7fff001fed9e = t638;
    *(uint8_t*)0x7fff001fed9d = t639;
    *(uint8_t*)0x7fff001fed9c = t640;
    *(uint8_t*)0x7fff001fed9b = t641;
    *(uint8_t*)0x7fff001fed9a = t642;
    *(uint8_t*)0x7fff001fed99 = t643;
    *(uint64_t*)0x7fff001fed98 = v21724;

    // 0x14141000b: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0x5a;
    *(uint64_t*)0x7fff001ff008 = v21638;

    // 0x14141001f: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v21579;

    // 0x14141003f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb65fee505c52cd41;

    // 0x141410046: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v21807;

    // 0x14141005a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb65fee505c52cd42;

    // 0x141410061: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21837;

    // 0x14141007b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v21881;

    // 0x141410082: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x7bdd61f6;

    // 0x1414100be: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa3c1d24209dbe116;

    // 0x1414100c4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21960;

    // 0x1414100cb: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v21973;

    // 0x14141011d: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v20396;

    // 0x141410138: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xfffff2c6;

    // 0x14141015b: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xffffd624;

    // 0x141410161: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x1624;

    // 0x14141019d: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v21477;

    // 0x1414101cb: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x85;
    *(uint8_t*)0x7fff001feda6 = 0xef;
    *(uint8_t*)0x7fff001feda5 = 0xfa;
    *(uint8_t*)0x7fff001feda4 = 0x8c;
    *(uint8_t*)0x7fff001feda3 = 0x7b;
    *(uint8_t*)0x7fff001feda2 = 0xdd;
    *(uint8_t*)0x7fff001feda1 = 0x61;
    *(uint64_t*)0x7fff001feda0 = v21492;

    // 0x1414101e9: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v22312;

    // 0x141410234: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x66;
    *(uint8_t*)0x7fff001fedd6 = 0x37;
    *(uint8_t*)0x7fff001fedd5 = 0xb4;
    *(uint8_t*)0x7fff001fedd4 = 0xcb;
    *(uint8_t*)0x7fff001fedd3 = 0x23;
    *(uint8_t*)0x7fff001fedd2 = 0xb5;
    *(uint8_t*)0x7fff001fedd1 = 0xab;
    *(uint64_t*)0x7fff001fedd0 = v22355;

    // 0x141410243: cmp rdx, rbx
    *(bytes<0>*)<sym> = t644;

    // 0x141410246: adc eax, r15d
    *(bytes<0>*)<sym> = t645;

    // 0x1414102d4: cmp di, 1
    *(bytes<0>*)<sym> = 0x2bf6;

    // 0x1414102ec: cmp dx, 1
    *(bytes<0>*)<sym> = 0x2ff6;

    // 0x141410304: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x23;
    *(uint8_t*)0x7fff001fedea = 0xb5;
    *(uint8_t*)0x7fff001fede9 = 0xab;
    *(uint64_t*)0x7fff001fede8 = v22712;

    // 0x141410351: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffdc4a5408;

    // 0x141410362: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141410482: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23201;

    // 0x141410495: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x36;
    *(uint8_t*)0x7fff001fee2e = 0xfa;
    *(uint8_t*)0x7fff001fee2d = 0x57;
    *(uint8_t*)0x7fff001fee2c = 0x98;
    *(uint8_t*)0x7fff001fee2b = 0xc9;
    *(uint8_t*)0x7fff001fee2a = 0x1;
    *(uint8_t*)0x7fff001fee29 = 0x59;
    *(uint64_t*)0x7fff001fee28 = v23228;

    // 0x14141049c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0xc9;
    *(uint8_t*)0x7fff001fee26 = 0x6;
    *(uint8_t*)0x7fff001fee25 = 0x28;
    *(uint8_t*)0x7fff001fee24 = 0x66;
    *(uint8_t*)0x7fff001fee23 = 0x37;
    *(uint8_t*)0x7fff001fee22 = 0x1e;
    *(uint8_t*)0x7fff001fee21 = 0x93;
    *(uint64_t*)0x7fff001fee20 = v23243;

    // 0x1414105ce: cmp r11, rcx
    *(bytes<0>*)<sym> = t646;

    // 0x1414105d5: and r8d, edx
    *(bytes<0>*)<sym> = t647;

    // 0x141410695: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23817;

    // 0x1414106ea: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001fed03 = 0x23;
    *(uint8_t*)0x7fff001fed02 = 0xb5;
    *(uint8_t*)0x7fff001fed01 = 0xab;
    *(uint8_t*)0x7fff001fed00 = 0xf7;
    *(uint32_t*)0x7fff001fed00 = 0x23b5abf7;

    // 0x141410707: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc34ed5fae3b83818;

    // 0x14141071b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23960;
```
