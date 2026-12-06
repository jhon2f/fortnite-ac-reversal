# Devirtualized pseudocode — chain driver_14039802e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039802e` |
| seed | `0xceb9194f74c7611f` |
| insns_emulated | `2007` |
| expected_insns | `1946` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14040f08c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1757 |
| raw mem_writes | 2289 |
| stmts after lifting | 4046 |
| constant-only writes before fold | 2194 |
| constant-only writes after fold  | 2194 |
| byte-stores coalesced | 244 |
| stmts killed by DCE | 1519 |
| CSE duplicate RHS avoided | 36 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0e0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4846 ^ v4842)
    t2 = (v4848 * v4842)
    t3 = (v4859 >> 0x3c)
    t4 = (v4868 >> 0x20)
    t5 = (v4870 >> (zext<64>(extract<7:0>(v4861)) & 0x3f))
    t6 = (v4877 ^ v4855)
    t7 = (v4907 * v4842)
    t8 = (v4920 ^ v4918)
    t9 = (v4924 * v4918)
   t10 = (v4935 >> 0x3c)
   t11 = (v4944 >> 0x20)
   t12 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
   t13 = (v4962 ^ v4960)
   t14 = (v4964 * v4960)
   t15 = (v4975 >> 0x3c)
   t16 = (v4984 >> 0x20)
   t17 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
   t18 = (v4953 ^ v4931)
   t19 = (v5000 * v4918)
   t20 = (v4993 ^ v4971)
   t21 = (v5011 * v4960)
   t22 = (v4914 ^ v5007)
   t23 = (v5064 + v5046)
   t24 = (v5018 ^ v5007)
   t25 = (v5083 ^ v5076)
   t26 = concat(0x0, ((v5097 == 0) ? 0x1 : 0x0))
   t27 = (v5114 ^ v5112)
   t28 = (v5116 * v5112)
   t29 = (v5127 >> 0x3c)
   t30 = (v5136 >> 0x20)
   t31 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
   t32 = (v5145 ^ v5123)
   t33 = (v5152 * v5112)
   t34 = (v5159 ^ v5007)
   t35 = (v5170 ^ v5163)
   t36 = concat(0x0, ((v5184 == 0) ? 0x1 : 0x0))
   t37 = (v5179 | v5092)
   t38 = concat(0x0, ((v5211 == 1) ? 0x1 : 0x0))
   t39 = (v4922 ^ v5215)
   t40 = (v5217 * v5215)
   t41 = (v5228 >> 0x3c)
   t42 = (v5237 >> 0x20)
   t43 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
   t44 = (v5246 ^ v5224)
   t45 = (v5253 * v5215)
   t46 = (v5260 ^ v5007)
   t47 = concat(0x0, ((v5286 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v5286 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5305)
   t50 = (v5515 * v5313)
   t51 = (v5567 - v5517)
   t52 = (v5569 + 0xfffffffffffbfd52)
   t53 = (v5587 + v5577)
   t54 = (v5816 - v5808)
   t55 = (v5826 + v5818)
   t56 = -(v6130)
   t57 = (v6268 - v5882)
   t58 = (v6286 + v6278)
   t59 = (v6325 ^ v6321)
   t60 = (v6327 * v6321)
   t61 = (v6338 >> 0x3c)
   t62 = (v6347 >> 0x20)
   t63 = (v6349 >> (zext<64>(extract<7:0>(v6340)) & 0x3f))
   t64 = (v6363 + v6313)
   t65 = (v6356 ^ v6334)
   t66 = (v6373 * v6321)
   t67 = (v6386 ^ v6384)
   t68 = (v6390 * v6384)
   t69 = (v6401 >> 0x3c)
   t70 = (v6410 >> 0x20)
   t71 = (v6412 >> (zext<64>(extract<7:0>(v6403)) & 0x3f))
   t72 = (v6419 ^ v6397)
   t73 = (v6426 * v6384)
   t74 = (v6380 ^ v6433)
   t75 = (v6444 ^ v6437)
   t76 = (v6455 ^ v6453)
   t77 = (v6457 * v6453)
   t78 = (v6468 >> 0x3c)
   t79 = (v6477 >> 0x20)
   t80 = (v6479 >> (zext<64>(extract<7:0>(v6470)) & 0x3f))
   t81 = (v6486 ^ v6464)
   t82 = (v6493 * v6453)
   t83 = (v6500 ^ v6433)
   t84 = (v6511 ^ v6504)
   t85 = (v6513 | v6446)
   t86 = concat(extract<63:8>(v6548), ((v6553 == 1) ? 0x1 : 0x0))
   t87 = concat(extract<63:8>(v6548), 0x0)
   t88 = (v6566 ^ v6564)
   t89 = (v6570 * v6564)
   t90 = (v6581 >> 0x3c)
   t91 = (v6590 >> 0x20)
   t92 = (v6592 >> (zext<64>(extract<7:0>(v6583)) & 0x3f))
   t93 = (v6599 ^ v6577)
   t94 = (v6606 * v6564)
   t95 = (v6613 ^ v6433)
   t96 = concat(0x0, ((v6639 == 1) ? 0x1 : 0x0))
   t97 = (v6647 ^ v6645)
   t98 = (v6649 * v6645)
   t99 = (v6660 >> 0x3c)
  t100 = (v6669 >> 0x20)
  t101 = (v6671 >> (zext<64>(extract<7:0>(v6662)) & 0x3f))
  t102 = (v6678 ^ v6656)
  t103 = (v6694 * v6645)
  t104 = (v6701 ^ v6433)
  t105 = (v6723 - v5882)
  t106 = (v6757 + v6749)
  t107 = (v5882 + v6767)
  t108 = (v6793 + v6785)
  t109 = concat(extract<63:8>(v6785), 0x1)
  t110 = concat(extract<63:8>(v6785), 0xb)
  t111 = zext<?>(v6919)
  t112 = zext<?>(v6929)
  t113 = zext<?>(v6959)
  t114 = (v6987 * v6989)
  t115 = (v6991 * v6967)
  t116 = (v6995 + v6989)
  t117 = (v7029 * v7031)
  t118 = (v7033 * v6967)
  t119 = (v7037 + v7031)
  t120 = (v7067 | v5288)
  t121 = (v7076 | v7069)
  t122 = (v7085 + v5046)
  t123 = (v7087 * v6917)
  t124 = (v6767 + v7095)
  t125 = -(v7099)
  t126 = (v7122 + v7114)
  t127 = (v7095 + v7184)
  t128 = (v7196 - v7188)
  t129 = (v7339 - v7337)
  t130 = (v7349 * v7351)
  t131 = (v7341 - v7353)
  t132 = (v7353 + v7337)
  t133 = -(v7365)
  t134 = (v7365 + v7385)
  t135 = (v7357 - v7385)
  t136 = (v7470 | v7383)
  t137 = (v7477 * v7444)
  t138 = (v7490 + v7484)
  t139 = (v7529 | v7383)
  t140 = (v7761 - v7759)
  t141 = (v7771 * v5306)
  t142 = (v7759 + v7773)
  t143 = -(v7777)
  t144 = (v7763 - v7773)
  t145 = (v7777 + v7795)
  t146 = (v7799 - v7795)
  t147 = (v7846 * v7848)
  t148 = (v7850 * v6967)
  t149 = (v7854 + v7848)
  t150 = (v7877 - v7188)
  t151 = (v7899 + v7897)
  t152 = (v7909 - v7188)
  t153 = (v7943 + v7941)
  t154 = (v7184 + v7099)
  t155 = (v7977 + v7969)
  t156 = (v8199 + v6807)
  t157 = zext<?>(v8255)
  t158 = zext<?>(v8316)
  t159 = zext<?>(v8377)
  t160 = zext<?>(v8528)
  t161 = zext<?>(v8589)
  t162 = zext<?>(v8710)
  t163 = zext<?>(v8771)
  t164 = zext<?>(v8922)
  t165 = zext<?>(v9013)
  t166 = (v9066 + v9064)
  t167 = (v9087 + v9064)
  t168 = (v9068 + 0x140003dc3)
  t169 = (v9116 + v9108)
  t170 = (v9167 ^ v9154)
  t171 = concat(0x0, (((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, (((~(v9219) & ~(v9223)) == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, ((v9249 == 1) ? 0x1 : 0x0))
  t174 = (v9255 | v9195)
  t175 = (v9288 - v9152)
  t176 = (v9311 - v9169)
  t177 = (v9321 + v9313)
  t178 = (v9323 * v9275)
  t179 = (v9169 + v9290)
  t180 = (v9335 + v9331)
  t181 = zext<?>(v9995)
  t182 = concat(extract<63:8>(v9996), ((((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9998)))
  t183 = zext<?>(v10024)
  t184 = (v10025 | v9255)
  t185 = (v9661 | v10038)
  t186 = (v10045 | v9476)
  t187 = (v10052 | v9585)
  t188 = zext<?>(v10104)
  t189 = concat(extract<63:8>(v10105), ~(extract<7:0>(v9998)))
  t190 = zext<?>(v10110)
  t191 = zext<?>(v10113)
  t192 = (v10038 | v10114)
  t193 = (v10146 * v10139)
  t194 = (v10152 + v10148)
  t195 = (v10171 * v10164)
  t196 = (v10179 + v10173)
  t197 = (v10204 * v10217)
  t198 = (v10219 + v7991)
  t199 = (v10376 ^ v9998)
  t200 = (v10385 - v10378)
  t201 = (v10395 + v10387)
  t202 = (v10397 * v10405)
  t203 = (v10378 + v10411)
  t204 = (v10413 + v10407)
  t205 = (v10444 ^ v9998)
  t206 = (v10453 - v10446)
  t207 = (v10463 + v10455)
  t208 = (v10465 * v10405)
  t209 = (v10446 + v10411)
  t210 = (v10477 + v10473)
  t211 = (v10508 ^ v9998)
  t212 = (v10517 ^ v9998)
  t213 = (v10519 - v10510)
  t214 = (v10534 + v10526)
  t215 = (v10536 * v9973)
  t216 = (v9303 - v10510)
  t217 = (v10548 - v10544)
  t218 = (v10564 + v10556)
  t219 = (v10566 * v10073)
  t220 = (v10510 + v10411)
  t221 = (v10578 + v10544)
  t222 = (v10586 + v10574)
  t223 = (v10608 ^ v10606)
  t224 = (v10610 * v10606)
  t225 = (v10621 >> 0x3c)
  t226 = (v10630 >> 0x20)
  t227 = (v10632 >> (zext<64>(extract<7:0>(v10623)) & 0x3f))
  t228 = (v10639 ^ v10617)
  t229 = (v10646 * v10606)
  t230 = (v10661 ^ v10659)
  t231 = (v10663 * v10659)
  t232 = (v10674 >> 0x3c)
  t233 = (v10683 >> 0x20)
  t234 = (v10685 >> (zext<64>(extract<7:0>(v10676)) & 0x3f))
  t235 = (v10701 ^ v10699)
  t236 = (v10703 * v10699)
  t237 = (v10714 >> 0x3c)
  t238 = (v10723 >> 0x20)
  t239 = (v10725 >> (zext<64>(extract<7:0>(v10716)) & 0x3f))
  t240 = (v10692 ^ v10670)
  t241 = (v10739 * v10659)
  t242 = (v10732 ^ v10710)
  t243 = (v10750 * v10699)
  t244 = (v10657 ^ v10746)
  t245 = (v10779 + v10761)
  t246 = (v10757 ^ v10746)
  t247 = (v10796 ^ v10789)
  t248 = concat(0x0, ((v10810 == 0) ? 0x1 : 0x0))
  t249 = (v10827 ^ v10825)
  t250 = (v10829 * v10825)
  t251 = (v10840 >> 0x3c)
  t252 = (v10849 >> 0x20)
  t253 = (v10851 >> (zext<64>(extract<7:0>(v10842)) & 0x3f))
  t254 = (v10858 ^ v10836)
  t255 = (v10865 * v10825)
  t256 = (v10872 ^ v10746)
  t257 = (v10883 ^ v10876)
  t258 = concat(0x0, ((v10897 == 0) ? 0x1 : 0x0))
  t259 = (v10892 | v10805)
  t260 = concat(0x0, ((v10924 == 1) ? 0x1 : 0x0))
  t261 = (v10930 ^ v10928)
  t262 = (v10932 * v10928)
  t263 = (v10943 >> 0x3c)
  t264 = (v10952 >> 0x20)
  t265 = (v10954 >> (zext<64>(extract<7:0>(v10945)) & 0x3f))
  t266 = (v10961 ^ v10939)
  t267 = (v10968 * v10928)
  t268 = (v10975 ^ v10746)
  t269 = concat(0x0, ((v11001 == 0) ? 0x1 : 0x0))
  t270 = concat(0x0, ((v11001 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v11020)
  t272 = (v10781 * v11028)
  t273 = (v11403 - v11228)
  t274 = (v11413 + v11405)
  t275 = (v11435 * v10177)
  t276 = (v11441 + v11437)
  t277 = concat(0x0, ((((~(v9219) & ~(v9223)) == 1) ? 0x1 : 0x0) & extract<7:0>(v11526)))
  t278 = zext<?>(v11536)
  t279 = (v11550 - v11427)
  t280 = (v11552 * v11537)
  t281 = (v11564 - v11427)
  t282 = (v11566 - v11560)
  t283 = (v11622 + v11574)
  t284 = (v11638 - v11636)
  t285 = (v11640 - v11427)
  t286 = (v11667 - v11427)
  t287 = (v11674 - v11560)
  t288 = (v11648 * v11698)
  t289 = (v11690 - v11700)
  t290 = (v11712 + v11704)
  t291 = (v11427 + v10257)
  t292 = (v11722 + v11636)
  t293 = (v11730 + v11700)
  t294 = (v11746 + v11738)
  t295 = (v11783 ^ v11526)
  t296 = (v11792 - v11785)
  t297 = (v11802 + v11794)
  t298 = (v11812 | v11821)
  t299 = (v11844 | v11837)
  t300 = (v11837 | v11021)
  t301 = (v11853 * v11804)
  t302 = (v11864 + v11785)
  t303 = (v11866 + v11860)
  t304 = (v11917 * v11919)
  t305 = (v11927 * v11821)
  t306 = (v11939 - v11935)
  t307 = -(v11961)
  t308 = (v11977 * v11814)
  t309 = (v11985 + v11969)
  t310 = (v12008 * v12012)
  t311 = (v12018 * v12014)
  t312 = (v12020 + v12012)
  t313 = (v12032 * v12012)
  t314 = (v12038 * v12014)
  t315 = (v12034 + v12040)
  t316 = (v12064 * v11814)
  t317 = (v12072 + v12056)
  t318 = (v12095 * v12097)
  t319 = (v12103 * v12097)
  t320 = (v12099 - v12109)
  t321 = (v12111 * v11821)
  t322 = (v12105 - v12109)
  t323 = (v12123 - v12119)
  t324 = (v12109 + v12143)
  t325 = -(v12143)
  t326 = (v12159 * v11814)
  t327 = (v12167 + v12151)
  t328 = (v12192 ^ v12190)
  t329 = (v12194 * v12190)
  t330 = (v12205 >> 0x3c)
  t331 = (v12214 >> 0x20)
  t332 = (v12216 >> (zext<64>(extract<7:0>(v12207)) & 0x3f))
  t333 = (v12223 ^ v12201)
  t334 = (v12239 ^ v12237)
  t335 = (v12241 * v12237)
  t336 = (v12252 >> 0x3c)
  t337 = (v12261 >> 0x20)
  t338 = (v12263 >> (zext<64>(extract<7:0>(v12254)) & 0x3f))
  t339 = (v12230 * v12190)
  t340 = (v12270 ^ v12248)
  t341 = (v12281 * v12237)
  t342 = (v12288 ^ v12277)
  t343 = (v12299 ^ v12292)
  t344 = -(v12301)
  t345 = (v12318 + v12310)
  t346 = (v12328 | v11003)
  t347 = (v12337 | v12330)
  t348 = (v12339 * v12320)
  t349 = (v12350 + v12301)
  t350 = (v12352 + v12346)
  t351 = (v12392 | v9255)
  t352 = (v12403 * v12405)
  t353 = (v12411 * v12405)
  t354 = (v12424 * v12418)
  t355 = (v12431 + v12407)
  t356 = (v12418 * v12401)
  t357 = (v12443 + v10223)
  t358 = (v12447 * v11814)
  t359 = (v12455 + v12435)
  t360 = (v12478 * v10604)
  t361 = (v12486 * v12010)
  t362 = (v12498 - v12494)
  t363 = -(v12518)
  t364 = (v12534 * v11814)
  t365 = (v12542 + v12526)
  t366 = (v12578 * v12580)
  t367 = (v12588 * v12010)
  t368 = (v12602 - v12596)
  t369 = -(v12622)
  t370 = (v12638 * v11814)
  t371 = (v12646 + v12630)
  t372 = (v12669 + v10761)
  t373 = (v12671 * v12679)
  t374 = (v12685 + v12681)
  t375 = (v11396 - v12687)
  t376 = (v12697 + v12689)
  t377 = (v12713 - v12687)
  t378 = (v11517 - v12687)
  t379 = (v12723 * v12600)
  t380 = (v12743 - v12739)
  t381 = (v12759 + v12751)
  t382 = (v12769 + v12685)
  t383 = (v12771 + v12681)
  t384 = (v12787 + v12739)
  t385 = (v12803 + v12795)
  t386 = (v12838 * v12679)
  t387 = (v12844 * v12679)
  t388 = (v12850 + v12846)
  t389 = (v12881 + v12873)
  t390 = (v12883 * v12871)
  t391 = (v12873 - v12891)
  t392 = (v12903 + v12895)
  t393 = (v12905 * v11814)
  t394 = (v12840 + v12685)
  t395 = (v12925 + v12891)
  t396 = (v12933 + v12913)
  t397 = (v12949 + v12941)
  t398 = (v12951 + v11762)
  t399 = extract<63:56>(v2048)
  t400 = extract<55:48>(v2048)
  t401 = extract<47:40>(v2048)
  t402 = extract<39:32>(v2048)
  t403 = extract<31:24>(v2048)
  t404 = extract<23:16>(v2048)
  t405 = extract<15:8>(v2048)
  t406 = extract<63:56>(v2050)
  t407 = extract<55:48>(v2050)
  t408 = extract<47:40>(v2050)
  t409 = extract<39:32>(v2050)
  t410 = extract<31:24>(v2050)
  t411 = extract<23:16>(v2050)
  t412 = extract<15:8>(v2050)
  t413 = extract<63:56>(v2054)
  t414 = extract<55:48>(v2054)
  t415 = extract<47:40>(v2054)
  t416 = extract<39:32>(v2054)
  t417 = extract<31:24>(v2054)
  t418 = extract<23:16>(v2054)
  t419 = extract<15:8>(v2054)
  t420 = extract<63:56>(v2058)
  t421 = extract<55:48>(v2058)
  t422 = extract<47:40>(v2058)
  t423 = extract<39:32>(v2058)
  t424 = extract<31:24>(v2058)
  t425 = extract<23:16>(v2058)
  t426 = extract<15:8>(v2058)
  t427 = extract<63:56>(v2056)
  t428 = extract<55:48>(v2056)
  t429 = extract<47:40>(v2056)
  t430 = extract<39:32>(v2056)
  t431 = extract<31:24>(v2056)
  t432 = extract<23:16>(v2056)
  t433 = extract<15:8>(v2056)
  t434 = extract<63:56>(v2051)
  t435 = extract<55:48>(v2051)
  t436 = extract<47:40>(v2051)
  t437 = extract<39:32>(v2051)
  t438 = extract<31:24>(v2051)
  t439 = extract<23:16>(v2051)
  t440 = extract<15:8>(v2051)
  t441 = extract<63:56>(v2053)
  t442 = extract<55:48>(v2053)
  t443 = extract<47:40>(v2053)
  t444 = extract<39:32>(v2053)
  t445 = extract<31:24>(v2053)
  t446 = extract<23:16>(v2053)
  t447 = extract<15:8>(v2053)
  t448 = extract<63:56>(v2055)
  t449 = extract<55:48>(v2055)
  t450 = extract<47:40>(v2055)
  t451 = extract<39:32>(v2055)
  t452 = extract<31:24>(v2055)
  t453 = extract<23:16>(v2055)
  t454 = extract<15:8>(v2055)
  t455 = extract<63:56>(v2057)
  t456 = extract<55:48>(v2057)
  t457 = extract<47:40>(v2057)
  t458 = extract<39:32>(v2057)
  t459 = extract<31:24>(v2057)
  t460 = extract<23:16>(v2057)
  t461 = extract<15:8>(v2057)
  t462 = extract<63:56>(v2403)
  t463 = extract<55:48>(v2403)
  t464 = extract<47:40>(v2403)
  t465 = extract<39:32>(v2403)
  t466 = extract<31:24>(v2403)
  t467 = extract<23:16>(v2403)
  t468 = extract<15:8>(v2403)
  t469 = extract<63:56>(v2059)
  t470 = extract<55:48>(v2059)
  t471 = extract<47:40>(v2059)
  t472 = extract<39:32>(v2059)
  t473 = extract<31:24>(v2059)
  t474 = extract<23:16>(v2059)
  t475 = extract<15:8>(v2059)
  t476 = extract<63:56>(v2049)
  t477 = extract<55:48>(v2049)
  t478 = extract<47:40>(v2049)
  t479 = extract<39:32>(v2049)
  t480 = extract<31:24>(v2049)
  t481 = extract<23:16>(v2049)
  t482 = extract<15:8>(v2049)
  t483 = extract<63:56>(v2805)
  t484 = extract<55:48>(v2805)
  t485 = extract<47:40>(v2805)
  t486 = extract<39:32>(v2805)
  t487 = extract<31:24>(v2805)
  t488 = extract<23:16>(v2805)
  t489 = extract<15:8>(v2805)
  t490 = extract<63:56>(v2818)
  t491 = extract<55:48>(v2818)
  t492 = extract<47:40>(v2818)
  t493 = extract<39:32>(v2818)
  t494 = extract<31:24>(v2818)
  t495 = extract<23:16>(v2818)
  t496 = extract<15:8>(v2818)
  t497 = extract<63:56>(v2955)
  t498 = extract<55:48>(v2955)
  t499 = extract<47:40>(v2955)
  t500 = extract<39:32>(v2955)
  t501 = extract<31:24>(v2955)
  t502 = extract<23:16>(v2955)
  t503 = extract<15:8>(v2955)
  t504 = extract<63:56>(v2968)
  t505 = extract<55:48>(v2968)
  t506 = extract<47:40>(v2968)
  t507 = extract<39:32>(v2968)
  t508 = extract<31:24>(v2968)
  t509 = extract<23:16>(v2968)
  t510 = extract<15:8>(v2968)
  t511 = extract<63:56>(v3007)
  t512 = extract<55:48>(v3007)
  t513 = extract<47:40>(v3007)
  t514 = extract<39:32>(v3007)
  t515 = extract<31:24>(v3007)
  t516 = extract<23:16>(v3007)
  t517 = extract<15:8>(v3007)
  t518 = extract<63:56>(v3022)
  t519 = extract<55:48>(v3022)
  t520 = extract<47:40>(v3022)
  t521 = extract<39:32>(v3022)
  t522 = extract<31:24>(v3022)
  t523 = extract<23:16>(v3022)
  t524 = extract<15:8>(v3022)
  t525 = extract<63:56>(v3035)
  t526 = extract<55:48>(v3035)
  t527 = extract<47:40>(v3035)
  t528 = extract<39:32>(v3035)
  t529 = extract<31:24>(v3035)
  t530 = extract<23:16>(v3035)
  t531 = extract<15:8>(v3035)
  t532 = extract<63:56>(v3048)
  t533 = extract<55:48>(v3048)
  t534 = extract<47:40>(v3048)
  t535 = extract<39:32>(v3048)
  t536 = extract<31:24>(v3048)
  t537 = extract<23:16>(v3048)
  t538 = extract<15:8>(v3048)
  t539 = extract<63:56>(v3061)
  t540 = extract<55:48>(v3061)
  t541 = extract<47:40>(v3061)
  t542 = extract<39:32>(v3061)
  t543 = extract<31:24>(v3061)
  t544 = extract<23:16>(v3061)
  t545 = extract<15:8>(v3061)
  t546 = extract<63:56>(v3020)
  t547 = extract<55:48>(v3020)
  t548 = extract<47:40>(v3020)
  t549 = extract<39:32>(v3020)
  t550 = extract<31:24>(v3020)
  t551 = extract<23:16>(v3020)
  t552 = extract<15:8>(v3020)
  t553 = extract<63:56>(v3448)
  t554 = extract<55:48>(v3448)
  t555 = extract<47:40>(v3448)
  t556 = extract<39:32>(v3448)
  t557 = extract<31:24>(v3448)
  t558 = extract<23:16>(v3448)
  t559 = extract<15:8>(v3448)
  t560 = extract<63:56>(v3512)
  t561 = extract<55:48>(v3512)
  t562 = extract<47:40>(v3512)
  t563 = extract<39:32>(v3512)
  t564 = extract<31:24>(v3512)
  t565 = extract<23:16>(v3512)
  t566 = extract<15:8>(v3512)
  t567 = extract<63:56>(v5046)
  t568 = extract<55:48>(v5046)
  t569 = extract<47:40>(v5046)
  t570 = extract<39:32>(v5046)
  t571 = extract<31:24>(v5046)
  t572 = extract<23:16>(v5046)
  t573 = extract<15:8>(v5046)
  t574 = (v5264 - v5271)
  t575 = (extract<31:0>(v5303) & extract<31:0>(v5213))
  t576 = extract<63:56>(v5306)
  t577 = extract<55:48>(v5306)
  t578 = extract<47:40>(v5306)
  t579 = extract<39:32>(v5306)
  t580 = extract<31:24>(v5305)
  t581 = extract<23:16>(v5305)
  t582 = extract<15:8>(v5305)
  t583 = (v6617 - v6624)
  t584 = extract<63:56>(v6705)
  t585 = extract<55:48>(v6705)
  t586 = extract<47:40>(v6705)
  t587 = extract<39:32>(v6705)
  t588 = extract<31:24>(v6705)
  t589 = extract<23:16>(v6705)
  t590 = extract<15:8>(v6705)
  t591 = extract<63:56>(v6807)
  t592 = extract<55:48>(v6807)
  t593 = extract<47:40>(v6807)
  t594 = extract<39:32>(v6807)
  t595 = extract<31:24>(v6807)
  t596 = extract<23:16>(v6807)
  t597 = extract<15:8>(v6807)
  t598 = (0xa & v5305)
  t599 = (0x1 & v6919)
  t600 = extract<63:56>(v6815)
  t601 = extract<55:48>(v6815)
  t602 = extract<47:40>(v6815)
  t603 = extract<39:32>(v6815)
  t604 = extract<31:24>(v6815)
  t605 = extract<23:16>(v6815)
  t606 = extract<15:8>(v6815)
  t607 = (v6929 & 0x1)
  t608 = extract<63:56>(v6967)
  t609 = extract<55:48>(v6967)
  t610 = extract<47:40>(v6967)
  t611 = extract<39:32>(v6967)
  t612 = extract<31:24>(v6959)
  t613 = extract<23:16>(v6959)
  t614 = extract<15:8>(v6959)
  t615 = extract<63:56>(v7010)
  t616 = extract<55:48>(v7010)
  t617 = extract<47:40>(v7010)
  t618 = extract<39:32>(v7010)
  t619 = extract<31:24>(v7010)
  t620 = extract<23:16>(v7010)
  t621 = extract<15:8>(v7010)
  t622 = extract<63:56>(v7041)
  t623 = extract<55:48>(v7041)
  t624 = extract<47:40>(v7041)
  t625 = extract<39:32>(v7041)
  t626 = extract<31:24>(v7041)
  t627 = extract<23:16>(v7041)
  t628 = extract<15:8>(v7041)
  t629 = extract<63:56>(v7099)
  t630 = extract<55:48>(v7099)
  t631 = extract<47:40>(v7099)
  t632 = extract<39:32>(v7099)
  t633 = extract<31:24>(v7099)
  t634 = extract<23:16>(v7099)
  t635 = extract<15:8>(v7099)
  t636 = extract<63:56>(v7166)
  t637 = extract<55:48>(v7166)
  t638 = extract<47:40>(v7166)
  t639 = extract<39:32>(v7166)
  t640 = extract<31:24>(v7166)
  t641 = extract<23:16>(v7166)
  t642 = extract<15:8>(v7166)
  t643 = extract<63:56>(v7409)
  t644 = extract<55:48>(v7409)
  t645 = extract<47:40>(v7409)
  t646 = extract<39:32>(v7409)
  t647 = extract<31:24>(v7409)
  t648 = extract<23:16>(v7409)
  t649 = extract<15:8>(v7409)
  t650 = extract<63:56>(v7498)
  t651 = extract<55:48>(v7498)
  t652 = extract<47:40>(v7498)
  t653 = extract<39:32>(v7498)
  t654 = extract<31:24>(v7498)
  t655 = extract<23:16>(v7498)
  t656 = extract<15:8>(v7498)
  t657 = extract<63:56>(v7827)
  t658 = extract<55:48>(v7827)
  t659 = extract<47:40>(v7827)
  t660 = extract<39:32>(v7827)
  t661 = extract<31:24>(v7827)
  t662 = extract<23:16>(v7827)
  t663 = extract<15:8>(v7827)
  t664 = extract<63:56>(v7858)
  t665 = extract<55:48>(v7858)
  t666 = extract<47:40>(v7858)
  t667 = extract<39:32>(v7858)
  t668 = extract<31:24>(v7858)
  t669 = extract<23:16>(v7858)
  t670 = extract<15:8>(v7858)
  t671 = extract<63:56>(v7991)
  t672 = extract<55:48>(v7991)
  t673 = extract<47:40>(v7991)
  t674 = extract<39:32>(v7991)
  t675 = extract<31:24>(v7991)
  t676 = extract<23:16>(v7991)
  t677 = extract<15:8>(v7991)
  t678 = concat(v8000, v8001, v8002, v8003, v8004, v8005, v8006, v8007, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t679 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7867, v7868, v7869, v7870, v7871, v7872, v7873, v7874)
  t680 = concat(v7836, v7837, v7838, v7839, v7840, v7841, v7842, v7843, v7749, v7750, v7751, v7752, v7753, v7754, v7755, v7756)
  t681 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t682 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t683 = concat(v7507, v7508, v7509, v7510, v7511, v7512, v7513, v7514, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t684 = concat(v7418, v7419, v7420, v7421, v7422, v7423, v7424, v7425, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t685 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7050, v7051, v7052, v7053, v7054, v7055, v7056, v7057)
  t686 = concat(v7019, v7020, v7021, v7022, v7023, v7024, v7025, v7026, v6947, v6948, v6949, v6950, v6951, v6952, v6953, v6954)
  t687 = extract<63:56>(v9068)
  t688 = extract<55:48>(v9068)
  t689 = extract<47:40>(v9068)
  t690 = extract<39:32>(v9068)
  t691 = extract<31:24>(v9068)
  t692 = extract<23:16>(v9068)
  t693 = extract<15:8>(v9068)
  t694 = extract<63:56>(v9089)
  t695 = extract<55:48>(v9089)
  t696 = extract<47:40>(v9089)
  t697 = extract<39:32>(v9089)
  t698 = extract<31:24>(v9089)
  t699 = extract<23:16>(v9089)
  t700 = extract<15:8>(v9089)
  t701 = extract<63:56>(v8225)
  t702 = extract<55:48>(v8225)
  t703 = extract<47:40>(v8225)
  t704 = extract<39:32>(v8225)
  t705 = extract<31:24>(v8225)
  t706 = extract<23:16>(v8225)
  t707 = extract<15:8>(v8225)
  t708 = extract<63:56>(v9154)
  t709 = extract<55:48>(v9154)
  t710 = extract<47:40>(v9154)
  t711 = extract<39:32>(v9154)
  t712 = extract<31:24>(v9154)
  t713 = extract<23:16>(v9154)
  t714 = extract<15:8>(v9154)
  t715 = (v9154 - v9176)
  t716 = (v9154 - v9208)
  t717 = (v9154 - v9238)
  t718 = extract<63:56>(v9268)
  t719 = extract<55:48>(v9268)
  t720 = extract<47:40>(v9268)
  t721 = extract<39:32>(v9268)
  t722 = extract<31:24>(v9268)
  t723 = extract<23:16>(v9268)
  t724 = extract<15:8>(v9268)
  t725 = extract<63:56>(v9152)
  t726 = extract<55:48>(v9152)
  t727 = extract<47:40>(v9152)
  t728 = extract<39:32>(v9152)
  t729 = extract<31:24>(v9152)
  t730 = extract<23:16>(v9152)
  t731 = extract<15:8>(v9152)
  t732 = extract<31:0>(v9993)
  t733 = ((((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9998))
  t734 = zext<?>(v10023)
  t735 = extract<63:56>(v10025)
  t736 = extract<55:48>(v10025)
  t737 = extract<47:40>(v10025)
  t738 = extract<39:32>(v10025)
  t739 = extract<31:24>(v10024)
  t740 = extract<23:16>(v10024)
  t741 = extract<15:8>(v10024)
  t742 = extract<31:0>(v9998)
  t743 = ~(extract<7:0>(v9998))
  t744 = zext<?>(v10109)
  t745 = (v10110 & 0x1)
  t746 = extract<63:56>(v10114)
  t747 = extract<55:48>(v10114)
  t748 = extract<47:40>(v10114)
  t749 = extract<39:32>(v10114)
  t750 = extract<31:24>(v10113)
  t751 = extract<23:16>(v10113)
  t752 = extract<15:8>(v10113)
  t753 = extract<63:56>(v10204)
  t754 = extract<55:48>(v10204)
  t755 = extract<47:40>(v10204)
  t756 = extract<39:32>(v10204)
  t757 = extract<31:24>(v10204)
  t758 = extract<23:16>(v10204)
  t759 = extract<15:8>(v10204)
  t760 = extract<63:56>(v10223)
  t761 = extract<55:48>(v10223)
  t762 = extract<47:40>(v10223)
  t763 = extract<39:32>(v10223)
  t764 = extract<31:24>(v10223)
  t765 = extract<23:16>(v10223)
  t766 = extract<15:8>(v10223)
  t767 = extract<63:56>(v10257)
  t768 = extract<55:48>(v10257)
  t769 = extract<47:40>(v10257)
  t770 = extract<39:32>(v10257)
  t771 = extract<31:24>(v10257)
  t772 = extract<23:16>(v10257)
  t773 = extract<15:8>(v10257)
  t774 = extract<63:56>(v10270)
  t775 = extract<55:48>(v10270)
  t776 = extract<47:40>(v10270)
  t777 = extract<39:32>(v10270)
  t778 = extract<31:24>(v10270)
  t779 = extract<23:16>(v10270)
  t780 = extract<15:8>(v10270)
  t781 = extract<63:56>(v10283)
  t782 = extract<55:48>(v10283)
  t783 = extract<47:40>(v10283)
  t784 = extract<39:32>(v10283)
  t785 = extract<31:24>(v10283)
  t786 = extract<23:16>(v10283)
  t787 = extract<15:8>(v10283)
  t788 = extract<63:56>(v10309)
  t789 = extract<55:48>(v10309)
  t790 = extract<47:40>(v10309)
  t791 = extract<39:32>(v10309)
  t792 = extract<31:24>(v10309)
  t793 = extract<23:16>(v10309)
  t794 = extract<15:8>(v10309)
  t795 = extract<63:56>(v10363)
  t796 = extract<55:48>(v10363)
  t797 = extract<47:40>(v10363)
  t798 = extract<39:32>(v10363)
  t799 = extract<31:24>(v10363)
  t800 = extract<23:16>(v10363)
  t801 = extract<15:8>(v10363)
  t802 = extract<63:56>(v10431)
  t803 = extract<55:48>(v10431)
  t804 = extract<47:40>(v10431)
  t805 = extract<39:32>(v10431)
  t806 = extract<31:24>(v10431)
  t807 = extract<23:16>(v10431)
  t808 = extract<15:8>(v10431)
  t809 = extract<63:56>(v10495)
  t810 = extract<55:48>(v10495)
  t811 = extract<47:40>(v10495)
  t812 = extract<39:32>(v10495)
  t813 = extract<31:24>(v10495)
  t814 = extract<23:16>(v10495)
  t815 = extract<15:8>(v10495)
  t816 = extract<63:56>(v10761)
  t817 = extract<55:48>(v10761)
  t818 = extract<47:40>(v10761)
  t819 = extract<39:32>(v10761)
  t820 = extract<31:24>(v10761)
  t821 = extract<23:16>(v10761)
  t822 = extract<15:8>(v10761)
  t823 = (v10979 - v10986)
  t824 = (extract<31:0>(v11018) & extract<31:0>(v10926))
  t825 = extract<63:56>(v11021)
  t826 = extract<55:48>(v11021)
  t827 = extract<47:40>(v11021)
  t828 = extract<39:32>(v11021)
  t829 = extract<31:24>(v11020)
  t830 = extract<23:16>(v11020)
  t831 = extract<15:8>(v11020)
  t832 = ((((~(v9219) & ~(v9223)) == 1) ? 0x1 : 0x0) & extract<7:0>(v11526))
  t833 = zext<?>(v11535)
  t834 = extract<63:56>(v11537)
  t835 = extract<55:48>(v11537)
  t836 = extract<47:40>(v11537)
  t837 = extract<39:32>(v11537)
  t838 = extract<31:24>(v11536)
  t839 = extract<23:16>(v11536)
  t840 = extract<15:8>(v11536)
  t841 = extract<63:56>(v11762)
  t842 = extract<55:48>(v11762)
  t843 = extract<47:40>(v11762)
  t844 = extract<39:32>(v11762)
  t845 = extract<31:24>(v11762)
  t846 = extract<23:16>(v11762)
  t847 = extract<15:8>(v11762)
  t848 = extract<63:56>(v11770)
  t849 = extract<55:48>(v11770)
  t850 = extract<47:40>(v11770)
  t851 = extract<39:32>(v11770)
  t852 = extract<31:24>(v11770)
  t853 = extract<23:16>(v11770)
  t854 = extract<15:8>(v11770)
  t855 = extract<63:56>(v11874)
  t856 = extract<55:48>(v11874)
  t857 = extract<47:40>(v11874)
  t858 = extract<39:32>(v11874)
  t859 = extract<31:24>(v11874)
  t860 = extract<23:16>(v11874)
  t861 = extract<15:8>(v11874)
  t862 = extract<63:56>(v11989)
  t863 = extract<55:48>(v11989)
  t864 = extract<47:40>(v11989)
  t865 = extract<39:32>(v11989)
  t866 = extract<31:24>(v11989)
  t867 = extract<23:16>(v11989)
  t868 = extract<15:8>(v11989)
  t869 = extract<63:56>(v12076)
  t870 = extract<55:48>(v12076)
  t871 = extract<47:40>(v12076)
  t872 = extract<39:32>(v12076)
  t873 = extract<31:24>(v12076)
  t874 = extract<23:16>(v12076)
  t875 = extract<15:8>(v12076)
  t876 = extract<63:56>(v12171)
  t877 = extract<55:48>(v12171)
  t878 = extract<47:40>(v12171)
  t879 = extract<39:32>(v12171)
  t880 = extract<31:24>(v12171)
  t881 = extract<23:16>(v12171)
  t882 = extract<15:8>(v12171)
  t883 = extract<63:56>(v12360)
  t884 = extract<55:48>(v12360)
  t885 = extract<47:40>(v12360)
  t886 = extract<39:32>(v12360)
  t887 = extract<31:24>(v12360)
  t888 = extract<23:16>(v12360)
  t889 = extract<15:8>(v12360)
  t890 = extract<63:56>(v12459)
  t891 = extract<55:48>(v12459)
  t892 = extract<47:40>(v12459)
  t893 = extract<39:32>(v12459)
  t894 = extract<31:24>(v12459)
  t895 = extract<23:16>(v12459)
  t896 = extract<15:8>(v12459)
  t897 = extract<63:56>(v12546)
  t898 = extract<55:48>(v12546)
  t899 = extract<47:40>(v12546)
  t900 = extract<39:32>(v12546)
  t901 = extract<31:24>(v12546)
  t902 = extract<23:16>(v12546)
  t903 = extract<15:8>(v12546)
  t904 = extract<63:56>(v12650)
  t905 = extract<55:48>(v12650)
  t906 = extract<47:40>(v12650)
  t907 = extract<39:32>(v12650)
  t908 = extract<31:24>(v12650)
  t909 = extract<23:16>(v12650)
  t910 = extract<15:8>(v12650)
  t911 = extract<63:56>(v12819)
  t912 = extract<55:48>(v12819)
  t913 = extract<47:40>(v12819)
  t914 = extract<39:32>(v12819)
  t915 = extract<31:24>(v12819)
  t916 = extract<23:16>(v12819)
  t917 = extract<15:8>(v12819)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414ec062: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f6508f: mov rbp, rsp
    rbp = v2770;

    // 0x141f65099: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f650a1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f650aa: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141f650b3: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141f650bb: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141f650f3: mov r14, rax
    r14 = v2875;

    // 0x141f650fd: mov rcx, r11
    rcx = v2879;

    // 0x141f65103: mov rdi, rcx
    rdi = v2883;

    // 0x141f65126: imul r8, rax
    r8 = v2903;

    // 0x141f65130: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141f6513c: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x141f6514b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141f6515a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141f65169: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141f65175: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141f6517d: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141f6518c: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141f6519b: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141f651aa: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141f651d4: mov rdi, rcx
    rdi = v2883;

    // 0x141f651e7: imul r8, r14
    r8 = v3108;

    // 0x141f6520c: mov rdi, rcx
    rdi = v2883;

    // 0x141f6521f: imul r8, r14
    r8 = v3170;

    // 0x141f65244: mov rdi, rcx
    rdi = v2883;

    // 0x141f65257: imul r8, r14
    r8 = v3232;

    // 0x141f6527c: mov rdi, rcx
    rdi = v2883;

    // 0x141f6528f: imul r8, r14
    r8 = v3294;

    // 0x141f652b4: mov rdi, rcx
    rdi = v2883;

    // 0x141f652c7: imul r8, r14
    r8 = v3356;

    // 0x141f652ec: mov rdi, rcx
    rdi = v2883;

    // 0x141f652ff: imul r8, r14
    r8 = v3418;

    // 0x141f65313: mov rax, qword ptr [rbp - 0x90]
    rax = v3022;

    // 0x141f6532b: mov rdi, rcx
    rdi = v2883;

    // 0x141f6533e: imul r8, r14
    r8 = v3482;

    // 0x141f65352: mov rax, qword ptr [rbp - 0x88]
    rax = v3035;

    // 0x141f6536a: mov rdi, rcx
    rdi = v2883;

    // 0x141f653a7: imul r8, r14
    r8 = v3546;

    // 0x141f653d3: imul r8, r14
    r8 = v3633;

    // 0x141f653f5: mov rsi, rcx
    rsi = v2883;

    // 0x141f65408: imul rdi, r14
    rdi = v3687;

    // 0x141f65447: mov rsi, rcx
    rsi = v2883;

    // 0x141f6545a: imul rdi, r14
    rdi = v3768;

    // 0x141f65499: mov rsi, rcx
    rsi = v2883;

    // 0x141f654ac: imul rdi, r14
    rdi = v3849;

    // 0x141f65508: imul rdi, r14
    rdi = v3937;

    // 0x141f6552f: mov rsi, rcx
    rsi = v2883;

    // 0x141f6554f: add rdx, r8
    rdx = v4018;

    // 0x141f65589: imul r8, r14
    r8 = v4066;

    // 0x141f655ab: mov rdx, rcx
    rdx = v2883;

    // 0x141f655c3: mov r9, rax
    r9 = v3980;

    // 0x141f655d4: add rsi, rdi
    rsi = v4166;

    // 0x141f655f9: mov rdi, rcx
    rdi = v2883;

    // 0x141f65613: add rsi, r8
    rsi = v4230;

    // 0x141f65638: mov rdi, rcx
    rdi = v2883;

    // 0x141f65652: add rsi, r8
    rsi = v4294;

    // 0x141f65677: mov rdi, rcx
    rdi = v2883;

    // 0x141f65691: add rsi, r8
    rsi = v4358;

    // 0x141f656b6: mov rdi, rcx
    rdi = v2883;

    // 0x141f656d0: add rsi, r8
    rsi = v4422;

    // 0x141f656f5: mov rdi, rcx
    rdi = v2883;

    // 0x141f6570f: add rsi, r8
    rsi = v4486;

    // 0x141f65731: mov rdi, rcx
    rdi = v2883;

    // 0x141f6574b: add rsi, r8
    rsi = v4550;

    // 0x141f6577d: mov r11, r14
    r11 = v2877;

    // 0x141f65784: imul rdx, r14
    rdx = v4592;

    // 0x141f65788: mov rsi, rcx
    rsi = v2883;

    // 0x141f65796: add rdi, rsi
    rdi = v4631;

    // 0x141f657d6: mov r8, r13
    r8 = v4685;

    // 0x141f657ed: sub r8, rsi
    r8 = v4725;

    // 0x141f657f4: mov rdx, rax
    rdx = v4672;

    // 0x141f6581c: imul rdi, r11
    rdi = v4779;

    // 0x141f65850: mov rax, qword ptr [rbp - 0x58]
    rax = v2805;

    // 0x141f65854: mov r8, rax
    r8 = v4844;

    // 0x141f65857: xor r8, rdi
    r8 = t1;

    // 0x141f6585a: imul r8, rdi
    r8 = t2;

    // 0x141f6585e: mov rcx, r8
    rcx = v4855;

    // 0x141f65861: shr rcx, 0x3c
    rcx = t3;

    // 0x141f65865: mov r12, r8
    r12 = v4855;

    // 0x141f65868: shr r12, 0x20
    r12 = t4;

    // 0x141f6586c: shr r12, cl
    r12 = t5;

    // 0x141f65877: add r14, rsi
    r14 = v4834;

    // 0x141f6587a: xor r12, r8
    r12 = t6;

    // 0x141f6587d: imul r12, rdi
    r12 = t7;

    // 0x141f6588b: mov r8, rax
    r8 = v4844;

    // 0x141f6588e: mov rsi, rax
    rsi = v4844;

    // 0x141f65891: xor r8, rbx
    r8 = t8;

    // 0x141f65894: imul r8, rbx
    r8 = t9;

    // 0x141f65898: mov rcx, r8
    rcx = v4931;

    // 0x141f6589b: shr rcx, 0x3c
    rcx = t10;

    // 0x141f6589f: mov rdi, r8
    rdi = v4931;

    // 0x141f658a2: shr rdi, 0x20
    rdi = t11;

    // 0x141f658a6: shr rdi, cl
    rdi = t12;

    // 0x141f658b3: mov r10, rax
    r10 = v4844;

    // 0x141f658b6: xor r10, r9
    r10 = t13;

    // 0x141f658b9: imul r10, r9
    r10 = t14;

    // 0x141f658bd: mov rcx, r10
    rcx = v4971;

    // 0x141f658c0: shr rcx, 0x3c
    rcx = t15;

    // 0x141f658c4: mov r11, r10
    r11 = v4971;

    // 0x141f658c7: shr r11, 0x20
    r11 = t16;

    // 0x141f658cb: shr r11, cl
    r11 = t17;

    // 0x141f658ce: xor rdi, r8
    rdi = t18;

    // 0x141f658d1: imul rdi, rbx
    rdi = t19;

    // 0x141f658d5: xor r11, r10
    r11 = t20;

    // 0x141f658d8: imul r11, r9
    r11 = t21;

    // 0x141f658dc: mov r9, r13
    r9 = v4685;

    // 0x141f658df: mov rax, qword ptr [rbp - 0x28]
    rax = v4747;

    // 0x141f658e3: sub r9, rax
    r9 = v5022;

    // 0x141f658ea: add r9, rax
    r9 = v5024;

    // 0x141f658ed: xor r12, rdi
    r12 = t22;

    // 0x141f65901: add rax, r12
    rax = t23;

    // 0x141f65904: mov rbx, rax
    rbx = v5066;

    // 0x141f65907: xor r11, rdi
    r11 = t24;

    // 0x141f65916: xor r10, r11
    r10 = t25;

    // 0x141f65919: setne al
    rax = t26;

    // 0x141f6592a: mov r11, rsi
    r11 = v4922;

    // 0x141f6592d: xor r11, r8
    r11 = t27;

    // 0x141f65930: imul r11, r8
    r11 = t28;

    // 0x141f65934: mov rcx, r11
    rcx = v5123;

    // 0x141f65937: shr rcx, 0x3c
    rcx = t29;

    // 0x141f6593b: mov r12, r11
    r12 = v5123;

    // 0x141f6593e: shr r12, 0x20
    r12 = t30;

    // 0x141f65942: shr r12, cl
    r12 = t31;

    // 0x141f65945: xor r12, r11
    r12 = t32;

    // 0x141f65948: imul r12, r8
    r12 = t33;

    // 0x141f6594c: xor r12, rdi
    r12 = t34;

    // 0x141f6595b: xor rcx, r12
    rcx = t35;

    // 0x141f6595e: setne al
    rax = t36;

    // 0x141f6596b: or rcx, r10
    rcx = t37;

    // 0x141f6596e: sete r8b
    r8 = t38;

    // 0x141f6597c: xor rsi, r10
    rsi = t39;

    // 0x141f6597f: imul rsi, r10
    rsi = t40;

    // 0x141f65983: mov rcx, rsi
    rcx = v5224;

    // 0x141f65986: shr rcx, 0x3c
    rcx = t41;

    // 0x141f6598a: mov r12, rsi
    r12 = v5224;

    // 0x141f6598d: shr r12, 0x20
    r12 = t42;

    // 0x141f65991: shr r12, cl
    r12 = t43;

    // 0x141f65994: xor r12, rsi
    r12 = t44;

    // 0x141f65997: imul r12, r10
    r12 = t45;

    // 0x141f6599b: xor r12, rdi
    r12 = t46;

    // 0x141f659ad: setne al
    rax = t47;

    // 0x141f659bc: sete al
    rax = t48;

    // 0x141f659bf: and eax, r8d
    rax = t49;

    // 0x141f659c2: mov rdx, rax
    rdx = v5306;

    // 0x141f659d3: mov rax, qword ptr [rbp - 0x70]
    rax = v4504;

    // 0x141f659d7: mov r11, rax
    r11 = v5328;

    // 0x141f659da: xor r11, r10
    r11 = v5326;

    // 0x141f659e1: mov rcx, r11
    rcx = v5339;

    // 0x141f659e8: mov r8, r11
    r8 = v5339;

    // 0x141f659fc: mov r13, rax
    r13 = v5328;

    // 0x141f659ff: xor r13, r12
    r13 = v5368;

    // 0x141f65a06: mov rcx, r13
    rcx = v5379;

    // 0x141f65a0d: mov rdi, r13
    rdi = v5379;

    // 0x141f65a3f: mov r11, rax
    r11 = v5328;

    // 0x141f65a42: xor r11, r8
    r11 = v5446;

    // 0x141f65a49: mov rcx, r11
    rcx = v5457;

    // 0x141f65a50: mov r12, r11
    r12 = v5457;

    // 0x141f65a71: mov rsi, rcx
    rsi = v5506;

    // 0x141f65a74: mov r11, rbx
    r11 = v5074;

    // 0x141f65a77: imul r11, rdx
    r11 = t50;

    // 0x141f65a8b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2877;

    // 0x141f65a9f: sub r8, r11
    r8 = t51;

    // 0x141f65aa2: mov r15, r11
    r15 = v5517;

    // 0x141f65aa5: add r8, -0x402ae
    r8 = t52;

    // 0x141f65aac: imul r8, rcx
    r8 = v5579;

    // 0x141f65ac8: mov r12, rax
    r12 = v5328;

    // 0x141f65acb: mov rbx, rax
    rbx = v5328;

    // 0x141f65ace: xor r12, r11
    r12 = v5611;

    // 0x141f65ad5: mov rcx, r12
    rcx = v5624;

    // 0x141f65adc: mov r13, r12
    r13 = v5624;

    // 0x141f65afb: mov rax, rdx
    rax = v5547;

    // 0x141f65b25: mov r10, rcx
    r10 = v5719;

    // 0x141f65b36: mov rdx, rbx
    rdx = v5615;

    // 0x141f65b39: xor rdx, rax
    rdx = v5739;

    // 0x141f65b40: mov rcx, rdx
    rcx = v5750;

    // 0x141f65b47: mov r9, rdx
    r9 = v5750;

    // 0x141f65b62: add r8, r15
    r8 = t53;

    // 0x141f65b65: mov rax, r9
    rax = v5790;

    // 0x141f65b68: sub rax, r8
    rax = t54;

    // 0x141f65b75: add rdi, rax
    rdi = t55;

    // 0x141f65b82: mov r9, qword ptr [rbp - 0x20]
    r9 = v2922;

    // 0x141f65b86: mov rdx, r9
    rdx = v5838;

    // 0x141f65b90: mov rcx, rdx
    rcx = v5849;

    // 0x141f65b97: mov rsi, rdx
    rsi = v5849;

    // 0x141f65ba5: add rdi, r8
    rdi = v5808;

    // 0x141f65bb9: mov r8, r9
    r8 = v5838;

    // 0x141f65bbc: mov r10, r9
    r10 = v5838;

    // 0x141f65bc6: mov rcx, r8
    rcx = v5914;

    // 0x141f65bcd: mov rdx, r8
    rdx = v5914;

    // 0x141f65bf2: mov rcx, r9
    rcx = v5970;

    // 0x141f65bf9: mov rax, r9
    rax = v5970;

    // 0x141f65c10: mov r12, r14
    r12 = v6001;

    // 0x141f65c2e: mov r8, r10
    r8 = v5905;

    // 0x141f65c31: mov r9, r10
    r9 = v5905;

    // 0x141f65c3b: mov rcx, r8
    rcx = v6052;

    // 0x141f65c42: mov r10, r8
    r10 = v6052;

    // 0x141f65c70: mov r15, qword ptr [rbp - 0x68]
    r15 = v2833;

    // 0x141f65c77: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3980;

    // 0x141f65c7d: mov r8, rdi
    r8 = v5882;

    // 0x141f65c80: neg r8
    r8 = t56;

    // 0x141f65c8d: mov rbx, r8
    rbx = v6132;

    // 0x141f65c94: mov rax, r14
    rax = v6083;

    // 0x141f65ca7: mov r10, rax
    r10 = v6179;

    // 0x141f65cb8: mov rsi, r9
    rsi = v6043;

    // 0x141f65cc2: mov rcx, rsi
    rcx = v6210;

    // 0x141f65cc9: mov r9, rsi
    r9 = v6210;

    // 0x141f65cd0: shr r9, cl
    r9 = v6225;

    // 0x141f65ce4: mov rax, r9
    rax = v6250;

    // 0x141f65ce7: sub rax, rdi
    rax = t57;

    // 0x141f65cea: sub rax, rbx
    rax = v6270;

    // 0x141f65cf7: add r9, rax
    r9 = t58;

    // 0x141f65d09: sub r8, rax
    r8 = v6132;

    // 0x141f65d16: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3007;

    // 0x141f65d1a: mov r13, rdx
    r13 = v6323;

    // 0x141f65d1d: xor r13, r12
    r13 = t59;

    // 0x141f65d20: imul r13, r12
    r13 = t60;

    // 0x141f65d24: mov rcx, r13
    rcx = v6334;

    // 0x141f65d27: shr rcx, 0x3c
    rcx = t61;

    // 0x141f65d2b: mov rax, r13
    rax = v6334;

    // 0x141f65d2e: shr rax, 0x20
    rax = t62;

    // 0x141f65d32: shr rax, cl
    rax = t63;

    // 0x141f65d3f: add rsi, r8
    rsi = t64;

    // 0x141f65d42: xor rax, r13
    rax = t65;

    // 0x141f65d45: imul rax, r12
    rax = t66;

    // 0x141f65d53: mov r12, rdx
    r12 = v6323;

    // 0x141f65d56: mov r10, rdx
    r10 = v6323;

    // 0x141f65d59: xor r12, r8
    r12 = t67;

    // 0x141f65d5c: imul r12, r8
    r12 = t68;

    // 0x141f65d60: mov rcx, r12
    rcx = v6397;

    // 0x141f65d63: shr rcx, 0x3c
    rcx = t69;

    // 0x141f65d67: mov r13, r12
    r13 = v6397;

    // 0x141f65d6a: shr r13, 0x20
    r13 = t70;

    // 0x141f65d6e: shr r13, cl
    r13 = t71;

    // 0x141f65d71: xor r13, r12
    r13 = t72;

    // 0x141f65d74: imul r13, r8
    r13 = t73;

    // 0x141f65d78: xor rax, r13
    rax = t74;

    // 0x141f65d85: xor r8, rax
    r8 = t75;

    // 0x141f65d92: mov rax, r10
    rax = v6388;

    // 0x141f65d95: xor rax, rdx
    rax = t76;

    // 0x141f65d98: imul rax, rdx
    rax = t77;

    // 0x141f65d9c: mov rcx, rax
    rcx = v6464;

    // 0x141f65d9f: shr rcx, 0x3c
    rcx = t78;

    // 0x141f65da3: mov r12, rax
    r12 = v6464;

    // 0x141f65da6: shr r12, 0x20
    r12 = t79;

    // 0x141f65daa: shr r12, cl
    r12 = t80;

    // 0x141f65dad: xor r12, rax
    r12 = t81;

    // 0x141f65db0: imul r12, rdx
    r12 = t82;

    // 0x141f65db4: xor r12, r13
    r12 = t83;

    // 0x141f65dc1: xor rax, r12
    rax = t84;

    // 0x141f65dc4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4745;

    // 0x141f65ddb: or rax, r8
    rax = t85;

    // 0x141f65dde: sete al
    rax = t86;

    // 0x141f65de1: and al, dl
    rax = t87;

    // 0x141f65ded: mov r12, r10
    r12 = v6388;

    // 0x141f65df0: mov r15, r10
    r15 = v6388;

    // 0x141f65df3: xor r12, rdx
    r12 = t88;

    // 0x141f65df6: imul r12, rdx
    r12 = t89;

    // 0x141f65dfa: mov rcx, r12
    rcx = v6577;

    // 0x141f65dfd: shr rcx, 0x3c
    rcx = t90;

    // 0x141f65e01: mov r8, r12
    r8 = v6577;

    // 0x141f65e04: shr r8, 0x20
    r8 = t91;

    // 0x141f65e08: shr r8, cl
    r8 = t92;

    // 0x141f65e0b: xor r8, r12
    r8 = t93;

    // 0x141f65e0e: imul r8, rdx
    r8 = t94;

    // 0x141f65e12: xor r8, r13
    r8 = t95;

    // 0x141f65e24: sete dl
    rdx = t96;

    // 0x141f65e27: mov r10, rdx
    r10 = v6641;

    // 0x141f65e34: mov r8, r15
    r8 = v6568;

    // 0x141f65e37: xor r8, rdx
    r8 = t97;

    // 0x141f65e3a: imul r8, rdx
    r8 = t98;

    // 0x141f65e3e: mov rcx, r8
    rcx = v6656;

    // 0x141f65e41: shr rcx, 0x3c
    rcx = t99;

    // 0x141f65e45: mov r15, r8
    r15 = v6656;

    // 0x141f65e48: shr r15, 0x20
    r15 = t100;

    // 0x141f65e4c: shr r15, cl
    r15 = t101;

    // 0x141f65e55: xor r15, r8
    r15 = t102;

    // 0x141f65e58: imul r15, rdx
    r15 = t103;

    // 0x141f65e5c: xor r15, r13
    r15 = t104;

    // 0x141f65e66: mov rax, r15
    rax = v6705;

    // 0x141f65e69: sub rax, rdi
    rax = t105;

    // 0x141f65e6c: sub rax, rbx
    rax = v6725;

    // 0x141f65e6f: sub rax, r9
    rax = v6733;

    // 0x141f65e72: sub rax, rsi
    rax = v6741;

    // 0x141f65e7f: add rcx, rax
    rcx = t106;

    // 0x141f65e82: mov r9, qword ptr [rbp - 0x80]
    r9 = v2792;

    // 0x141f65e86: add rdi, r9
    rdi = t107;

    // 0x141f65e89: add rdi, qword ptr [rbp - 0xb0]
    rdi = v6769;

    // 0x141f65e90: add rdi, rsi
    rdi = v6777;

    // 0x141f65e9d: add rax, rdi
    rax = t108;

    // 0x141f65ea4: add rax, rcx
    rax = v6795;

    // 0x141f65ea7: mov r8, rax
    r8 = v6807;

    // 0x141f65eb1: mov dil, byte ptr [rbp - 2]
    rdi = t109;

    // 0x141f65eb8: or dil, dl
    rdi = t110;

    // 0x141f65ed8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5695;

    // 0x141f65ef8: mov r11, rcx
    r11 = v6906;

    // 0x141f65efb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5306;

    // 0x141f65eff: and eax, edi
    rax = t111;

    // 0x141f65f05: and r15d, eax
    r15 = t112;

    // 0x141f65f0b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2673;

    // 0x141f65f18: and r15d, eax
    r15 = t113;

    // 0x141f65f1b: or r15d, r10d
    r15 = t113;

    // 0x141f65f1e: mov rbx, r10
    rbx = v6687;

    // 0x141f65f32: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2805;

    // 0x141f65f36: imul rdx, rcx
    rdx = t114;

    // 0x141f65f3a: imul rdx, r15
    rdx = t115;

    // 0x141f65f42: add rdx, rcx
    rdx = t116;

    // 0x141f65f53: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2818;

    // 0x141f65f57: imul rdx, rcx
    rdx = t117;

    // 0x141f65f5b: imul rdx, r15
    rdx = t118;

    // 0x141f65f5f: add rdx, rcx
    rdx = t119;

    // 0x141f65f69: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5186;

    // 0x141f65f70: or rcx, qword ptr [rbp - 0xf8]
    rcx = t120;

    // 0x141f65f77: mov rax, qword ptr [rbp - 0x60]
    rax = v5099;

    // 0x141f65f7b: or rax, rcx
    rax = t121;

    // 0x141f65f88: add r10, qword ptr [rbp - 0x110]
    r10 = t122;

    // 0x141f65f8f: imul r10, rdi
    r10 = t123;

    // 0x141f65f93: lea rdx, [r9 + r10]
    rdx = t124;

    // 0x141f65f9b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4747;

    // 0x141f65f9f: sub rcx, rdx
    rcx = t125;

    // 0x141f65fac: add rdi, rcx
    rdi = t126;

    // 0x141f65faf: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4440;

    // 0x141f65fb6: mov r8, qword ptr [rbp - 0x20]
    r8 = v2922;

    // 0x141f65fba: sub r8, rcx
    r8 = v7134;

    // 0x141f65fbd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5549;

    // 0x141f65fc1: or rdx, qword ptr [rbp - 0x18]
    rdx = v7144;

    // 0x141f65fc9: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6140;

    // 0x141f65fd0: or rax, r13
    rax = v7078;

    // 0x141f65fd7: imul rdi, rdx
    rdi = v7124;

    // 0x141f65fdb: add r10, rdi
    r10 = t127;

    // 0x141f65fe8: sub rax, r10
    rax = t128;

    // 0x141f65ff3: mov r15, r11
    r15 = v7060;

    // 0x141f65ff6: or r11, r13
    r11 = v7164;

    // 0x141f65ffd: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6531;

    // 0x141f66004: or r13, r12
    r13 = v7241;

    // 0x141f66007: mov r11, qword ptr [rbp - 0x10]
    r11 = v6179;

    // 0x141f6600b: mov r9, r11
    r9 = v7250;

    // 0x141f6600e: or r9, r13
    r9 = v7243;

    // 0x141f66011: or r9, rbx
    r9 = v6974;

    // 0x141f66014: or r15, r9
    r15 = v7261;

    // 0x141f66017: mov rax, r8
    rax = v7136;

    // 0x141f6601e: add rax, rcx
    rax = v7132;

    // 0x141f66021: mov r14, rsi
    r14 = v6944;

    // 0x141f66028: mov rax, qword ptr [rbp - 0x160]
    rax = v2955;

    // 0x141f6602f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4568;

    // 0x141f66036: sub rax, rcx
    rax = v7302;

    // 0x141f6603d: add rax, rcx
    rax = v7304;

    // 0x141f66044: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3061;

    // 0x141f6604b: mov rax, qword ptr [rbp - 0x158]
    rax = v2968;

    // 0x141f66052: sub rax, rcx
    rax = t129;

    // 0x141f66055: mov rbx, rax
    rbx = v7341;

    // 0x141f66058: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5306;

    // 0x141f6605c: imul rbx, rdx
    rbx = t130;

    // 0x141f66060: sub rax, rbx
    rax = t131;

    // 0x141f66063: add rbx, rcx
    rbx = t132;

    // 0x141f66066: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4376;

    // 0x141f6606d: sub rcx, rbx
    rcx = t133;

    // 0x141f66070: mov r8, qword ptr [rbp - 0x38]
    r8 = v7146;

    // 0x141f66074: imul rcx, r8
    rcx = v7375;

    // 0x141f66078: add rbx, rcx
    rbx = t134;

    // 0x141f6607b: sub rax, rcx
    rax = t135;

    // 0x141f66082: add rax, rbx
    rax = v7389;

    // 0x141f66096: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2831;

    // 0x141f660bc: or r13, rdx
    r13 = v7351;

    // 0x141f660bf: mov rsi, r11
    rsi = v7250;

    // 0x141f660c2: or r13, r11
    r13 = v7452;

    // 0x141f660c5: mov r11, qword ptr [rbp - 0xa8]
    r11 = v6687;

    // 0x141f660cc: or r13, r11
    r13 = v7461;

    // 0x141f660cf: or r13, r8
    r13 = t136;

    // 0x141f660d2: imul r13, rcx
    r13 = t137;

    // 0x141f660e3: add rax, r13
    rax = t138;

    // 0x141f660fb: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2994;

    // 0x141f66106: mov rax, qword ptr [rbp - 0x60]
    rax = v7166;

    // 0x141f6610a: or rax, rsi
    rax = v7527;

    // 0x141f6610d: or rax, r8
    rax = t139;

    // 0x141f66126: add r13, rcx
    r13 = v7523;

    // 0x141f6613b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4685;

    // 0x141f66142: add rcx, rdx
    rcx = v7573;

    // 0x141f66145: add rcx, rax
    rcx = v7575;

    // 0x141f66148: add rax, rdx
    rax = v7563;

    // 0x141f6614f: add r13, rcx
    r13 = v7599;

    // 0x141f66152: sub rax, rcx
    rax = v7591;

    // 0x141f66155: mov rcx, rax
    rcx = v7611;

    // 0x141f66162: add rax, rcx
    rax = v7621;

    // 0x141f66169: add rax, r13
    rax = v7603;

    // 0x141f66173: mov rax, qword ptr [rbp - 0x78]
    rax = v3007;

    // 0x141f66177: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4504;

    // 0x141f6617b: sub rax, rcx
    rax = v7654;

    // 0x141f66182: add rax, rcx
    rax = v7656;

    // 0x141f6618c: mov rax, qword ptr [rbp - 0x90]
    rax = v3022;

    // 0x141f66193: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4248;

    // 0x141f6619a: sub rax, rcx
    rax = v7689;

    // 0x141f661a1: add rax, rcx
    rax = v7691;

    // 0x141f661ab: mov rax, qword ptr [rbp - 0x88]
    rax = v3035;

    // 0x141f661b2: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4184;

    // 0x141f661b9: sub rax, rcx
    rax = v7724;

    // 0x141f661c0: add rax, rcx
    rax = v7726;

    // 0x141f661ca: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2805;

    // 0x141f661ce: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3048;

    // 0x141f661d5: sub rsi, rcx
    rsi = t140;

    // 0x141f661d8: mov rax, rsi
    rax = v7763;

    // 0x141f661db: imul rax, qword ptr [rbp - 0x50]
    rax = t141;

    // 0x141f661e0: add rcx, rax
    rcx = t142;

    // 0x141f661e3: mov r8, qword ptr [rbp - 0x140]
    r8 = v4312;

    // 0x141f661ea: sub r8, rcx
    r8 = t143;

    // 0x141f661ed: imul r8, qword ptr [rbp - 0x38]
    r8 = v7787;

    // 0x141f661f2: sub rsi, rax
    rsi = t144;

    // 0x141f661f5: add rcx, r8
    rcx = t145;

    // 0x141f661f8: sub rsi, r8
    rsi = t146;

    // 0x141f661ff: add rsi, rcx
    rsi = v7807;

    // 0x141f66213: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3061;

    // 0x141f6621a: imul rax, rcx
    rax = t147;

    // 0x141f6621e: imul rax, qword ptr [rbp - 0x30]
    rax = t148;

    // 0x141f66223: add rax, rcx
    rax = t149;

    // 0x141f6622d: mov rax, qword ptr [rbp - 0xf0]
    rax = v6250;

    // 0x141f66234: sub rax, r10
    rax = t150;

    // 0x141f66237: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7206;

    // 0x141f6623b: sub rax, rsi
    rax = v7879;

    // 0x141f6623e: mov rcx, rax
    rcx = v7889;

    // 0x141f6624b: add rax, rcx
    rax = t151;

    // 0x141f6624e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6705;

    // 0x141f66255: sub rcx, r10
    rcx = t152;

    // 0x141f66258: mov r8, qword ptr [rbp - 0x10]
    r8 = v6179;

    // 0x141f66260: sub rcx, rsi
    rcx = v7911;

    // 0x141f66263: sub rcx, rax
    rcx = v7925;

    // 0x141f66266: mov rdx, rcx
    rdx = v7933;

    // 0x141f66273: add rcx, rdx
    rcx = t153;

    // 0x141f66276: add rdi, qword ptr [rbp - 0x48]
    rdi = t154;

    // 0x141f6627a: add rdi, rsi
    rdi = v7953;

    // 0x141f6627d: add rdi, rax
    rdi = v7961;

    // 0x141f6628a: add rax, rdi
    rax = t155;

    // 0x141f66291: add rax, rcx
    rax = v7979;

    // 0x141f662d3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x141f662d7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2981;

    // 0x141f662ee: add rcx, rax
    rcx = v8068;

    // 0x141f66302: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7223;

    // 0x141f66314: add rcx, rax
    rcx = v8103;

    // 0x141f6631b: sub rax, rcx
    rax = v8099;

    // 0x141f66328: add rdx, rax
    rdx = v8125;

    // 0x141f6633d: sub rax, rdx
    rax = v8117;

    // 0x141f66340: add rax, r8
    rax = v8139;

    // 0x141f66347: add rsi, rdi
    rsi = v8056;

    // 0x141f6634a: add rsi, rcx
    rsi = v8165;

    // 0x141f6634d: add rsi, rdx
    rsi = v8173;

    // 0x141f66350: add rsi, rax
    rsi = v8181;

    // 0x141f66360: add rax, qword ptr [rbp - 0x40]
    rax = t156;

    // 0x141f66364: mov r12, r14
    r12 = v7289;

    // 0x141f6636e: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8021;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8076;

    // 0x14038d65a: mov rsp, r12
    rsp = v8215;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;

    // 0x14038d691: mov r12, rsp
    r12 = v9036;

    // 0x140191afb: mov rax, qword ptr [r12]
    rax = v6815;

    // 0x140191b09: add rcx, rax
    rcx = t166;

    // 0x140191b1a: add rdx, rax
    rdx = t167;

    // 0x140191b25: add rcx, qword ptr [r12 + 0xc0]
    rcx = t168;

    // 0x140191b37: add rax, rcx
    rax = t169;

    // 0x140c1d9d1: mov rbp, rsp
    rbp = v9128;

    // 0x140c1d9e0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v7498;

    // 0x140c1d9e8: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v9089;

    // 0x140c1d9fe: xor r14, rdx
    r14 = t170;

    // 0x140c1da10: seta cl
    rcx = t171;

    // 0x140c1da13: mov r8, rcx
    r8 = v9193;

    // 0x140c1da29: seta cl
    rcx = t172;

    // 0x140c1da3f: setb cl
    rcx = t173;

    // 0x140c1da46: or rcx, r8
    rcx = t174;

    // 0x140c1da49: mov rdx, rcx
    rdx = v9268;

    // 0x140c1da57: mov rax, rdi
    rax = v9152;

    // 0x140c1da5e: sub r11, rdi
    r11 = t175;

    // 0x140c1da61: mov rcx, r11
    rcx = v9303;

    // 0x140c1da64: sub rcx, r14
    rcx = t176;

    // 0x140c1da71: add rdi, rcx
    rdi = t177;

    // 0x140c1da74: imul rdi, rdx
    rdi = t178;

    // 0x140c1da78: add r14, rax
    r14 = t179;

    // 0x140c1da7b: add r14, rdi
    r14 = t180;

    // 0x140c1da88: mov r9, rsi
    r9 = v9150;

    // 0x140c1da8b: xor r9, rdi
    r9 = v9351;

    // 0x140c1da92: mov rcx, r9
    rcx = v9362;

    // 0x140c1da99: mov r8, r9
    r8 = v9362;

    // 0x140c1dab0: mov r10, rsi
    r10 = v9150;

    // 0x140c1dab3: xor r10, r9
    r10 = v9398;

    // 0x140c1daba: mov rcx, r10
    rcx = v9409;

    // 0x140c1dac1: mov rax, r10
    rax = v9409;

    // 0x140c1daf9: mov r9, rsi
    r9 = v9150;

    // 0x140c1db00: xor r9, r8
    r9 = v9489;

    // 0x140c1db07: mov rcx, r9
    rcx = v9511;

    // 0x140c1db0e: mov r15, r9
    r15 = v9511;

    // 0x140c1db44: mov r15, rsi
    r15 = v9150;

    // 0x140c1db47: xor r15, r8
    r15 = v9587;

    // 0x140c1db4e: mov rcx, r15
    rcx = v9598;

    // 0x140c1db55: mov r13, r15
    r13 = v9598;

    // 0x140c1db87: mov r8, rax
    r8 = v9684;

    // 0x140c1db99: mov r15, rdx
    r15 = v9688;

    // 0x140c1db9c: xor r15, r10
    r15 = v9690;

    // 0x140c1dba3: mov rcx, r15
    rcx = v9701;

    // 0x140c1dbaa: mov rbx, r15
    rbx = v9701;

    // 0x140c1dbbe: mov r13, rdx
    r13 = v9688;

    // 0x140c1dbc1: xor r13, rsi
    r13 = v9730;

    // 0x140c1dbc8: mov rcx, r13
    rcx = v9741;

    // 0x140c1dbcf: mov rax, r13
    rax = v9741;

    // 0x140c1dbea: mov rsi, rax
    rsi = v9788;

    // 0x140c1dc08: mov rbx, rdx
    rbx = v9688;

    // 0x140c1dc0b: xor rbx, rax
    rbx = v9810;

    // 0x140c1dc12: mov rcx, rbx
    rcx = v9832;

    // 0x140c1dc19: mov r15, rbx
    r15 = v9832;

    // 0x140c1dc4b: xor rdx, rax
    rdx = v9899;

    // 0x140c1dc52: mov rcx, rdx
    rcx = v9908;

    // 0x140c1dc59: mov r13, rdx
    r13 = v9908;

    // 0x140c1dc7d: mov rdx, r8
    rdx = v9686;

    // 0x140c1dc80: mov r10, qword ptr [rbp - 8]
    r10 = v9225;

    // 0x140c1dc8b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9193;

    // 0x140c1dc8f: mov ecx, esi
    rcx = t181;

    // 0x140c1dc91: mov r15, qword ptr [rbp - 0x38]
    r15 = v9154;

    // 0x140c1dc95: and cl, r15b
    rcx = t182;

    // 0x140c1dca2: movzx ecx, cl
    rcx = t183;

    // 0x140c1dcac: or rcx, qword ptr [rbp - 0x50]
    rcx = t184;

    // 0x140c1dcb0: or rdi, rcx
    rdi = t185;

    // 0x140c1dcb3: or rdi, qword ptr [rbp - 0x20]
    rdi = t186;

    // 0x140c1dcb7: or rdi, r9
    rdi = t187;

    // 0x140c1dcbd: mov r9, rsi
    r9 = v9993;

    // 0x140c1dcc0: or rdx, r8
    rdx = v10066;

    // 0x140c1dcce: mov eax, r15d
    rax = t188;

    // 0x140c1dcd1: not al
    rax = t189;

    // 0x140c1dcd3: movzx eax, al
    rax = t190;

    // 0x140c1dcd6: and eax, 1
    rax = t191;

    // 0x140c1dce0: or rcx, rax
    rcx = t192;

    // 0x140c1dce3: or rcx, rdx
    rcx = v10132;

    // 0x140c1dcf0: imul rax, rcx
    rax = t193;

    // 0x140c1dcfe: add rcx, rax
    rcx = t194;

    // 0x140c1dd01: mov rdx, rcx
    rdx = v10154;

    // 0x140c1dd04: or rdi, r8
    rdi = v10059;

    // 0x140c1dd11: imul rax, rdi
    rax = t195;

    // 0x140c1dd15: mov rbx, rdi
    rbx = v10164;

    // 0x140c1dd22: add rcx, rax
    rcx = t196;

    // 0x140c1dd35: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140c1dd4e: imul rax, rdx
    rax = t197;

    // 0x140c1dd52: add rax, qword ptr [r12 + 0x198]
    rax = t198;

    // 0x140c1dd71: mov rax, qword ptr [r12]
    rax = v9068;

    // 0x140c1dd79: mov rax, qword ptr [r12 + 8]
    rax = v7010;

    // 0x140c1dd82: mov rax, qword ptr [r12 + 0x88]
    rax = v7409;

    // 0x140c1dda0: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140c1dde6: mov rax, qword ptr [rax + r14]
    rax = v7099;

    // 0x140c1ddf8: xor rax, r15
    rax = t199;

    // 0x140c1ddfb: mov rcx, r11
    rcx = v9303;

    // 0x140c1ddfe: sub rcx, rax
    rcx = t200;

    // 0x140c1de0b: add rsi, rcx
    rsi = t201;

    // 0x140c1de0e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9268;

    // 0x140c1de12: imul rsi, rdi
    rsi = t202;

    // 0x140c1de16: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9152;

    // 0x140c1de1a: add rax, rdx
    rax = t203;

    // 0x140c1de1d: add rax, rsi
    rax = t204;

    // 0x140c1de2a: mov rax, qword ptr [rcx + rax]
    rax = v7099;

    // 0x140c1de3f: xor rax, r15
    rax = t205;

    // 0x140c1de42: mov rcx, r11
    rcx = v9303;

    // 0x140c1de45: sub rcx, rax
    rcx = t206;

    // 0x140c1de52: add rsi, rcx
    rsi = t207;

    // 0x140c1de55: imul rsi, rdi
    rsi = t208;

    // 0x140c1de59: add rax, rdx
    rax = t209;

    // 0x140c1de5c: add rax, rsi
    rax = t210;

    // 0x140c1de69: mov rax, qword ptr [rcx + rax]
    rax = v7099;

    // 0x140c1de7e: xor rax, r15
    rax = t211;

    // 0x140c1de8b: xor rcx, r15
    rcx = t212;

    // 0x140c1de8e: sub rcx, rax
    rcx = t213;

    // 0x140c1de9b: add rsi, rcx
    rsi = t214;

    // 0x140c1de9e: imul rsi, r10
    rsi = t215;

    // 0x140c1dea2: sub r11, rax
    r11 = t216;

    // 0x140c1dea5: sub r11, rsi
    r11 = t217;

    // 0x140c1deb2: add rcx, r11
    rcx = t218;

    // 0x140c1deb5: imul rcx, r9
    rcx = t219;

    // 0x140c1deb9: add rax, rdx
    rax = t220;

    // 0x140c1debc: add rax, rsi
    rax = t221;

    // 0x140c1debf: add rax, rcx
    rax = t222;

    // 0x140c1decc: mov r14, qword ptr [rcx + rax]
    r14 = v7099;

    // 0x140c1deda: mov rdx, r14
    rdx = v10604;

    // 0x140c1dedd: xor rdx, rax
    rdx = t223;

    // 0x140c1dee0: imul rdx, rax
    rdx = t224;

    // 0x140c1dee4: mov rcx, rdx
    rcx = v10617;

    // 0x140c1dee7: shr rcx, 0x3c
    rcx = t225;

    // 0x140c1deeb: mov rsi, rdx
    rsi = v10617;

    // 0x140c1deee: shr rsi, 0x20
    rsi = t226;

    // 0x140c1def2: shr rsi, cl
    rsi = t227;

    // 0x140c1def5: xor rsi, rdx
    rsi = t228;

    // 0x140c1def8: imul rsi, rax
    rsi = t229;

    // 0x140c1defc: mov r8, rsi
    r8 = v10653;

    // 0x140c1df09: mov rdi, r14
    rdi = v10604;

    // 0x140c1df0c: xor rdi, rdx
    rdi = t230;

    // 0x140c1df0f: imul rdi, rdx
    rdi = t231;

    // 0x140c1df13: mov rcx, rdi
    rcx = v10670;

    // 0x140c1df16: shr rcx, 0x3c
    rcx = t232;

    // 0x140c1df1a: mov rax, rdi
    rax = v10670;

    // 0x140c1df1d: shr rax, 0x20
    rax = t233;

    // 0x140c1df21: shr rax, cl
    rax = t234;

    // 0x140c1df2e: mov rsi, r14
    rsi = v10604;

    // 0x140c1df31: xor rsi, r9
    rsi = t235;

    // 0x140c1df34: imul rsi, r9
    rsi = t236;

    // 0x140c1df38: mov rcx, rsi
    rcx = v10710;

    // 0x140c1df3b: shr rcx, 0x3c
    rcx = t237;

    // 0x140c1df3f: mov r13, rsi
    r13 = v10710;

    // 0x140c1df42: shr r13, 0x20
    r13 = t238;

    // 0x140c1df46: shr r13, cl
    r13 = t239;

    // 0x140c1df49: xor rax, rdi
    rax = t240;

    // 0x140c1df4c: imul rax, rdx
    rax = t241;

    // 0x140c1df50: xor r13, rsi
    r13 = t242;

    // 0x140c1df53: imul r13, r9
    r13 = t243;

    // 0x140c1df57: xor r8, rax
    r8 = t244;

    // 0x140c1df68: add r10, r8
    r10 = t245;

    // 0x140c1df6b: xor r13, rax
    r13 = t246;

    // 0x140c1df7a: xor r9, r13
    r9 = t247;

    // 0x140c1df7d: setne cl
    rcx = t248;

    // 0x140c1df8e: mov rsi, r14
    rsi = v10604;

    // 0x140c1df91: xor rsi, rdx
    rsi = t249;

    // 0x140c1df94: imul rsi, rdx
    rsi = t250;

    // 0x140c1df98: mov rcx, rsi
    rcx = v10836;

    // 0x140c1df9b: shr rcx, 0x3c
    rcx = t251;

    // 0x140c1df9f: mov r13, rsi
    r13 = v10836;

    // 0x140c1dfa2: shr r13, 0x20
    r13 = t252;

    // 0x140c1dfa6: shr r13, cl
    r13 = t253;

    // 0x140c1dfa9: xor r13, rsi
    r13 = t254;

    // 0x140c1dfac: imul r13, rdx
    r13 = t255;

    // 0x140c1dfb0: xor r13, rax
    r13 = t256;

    // 0x140c1dfbf: xor rcx, r13
    rcx = t257;

    // 0x140c1dfc2: setne dl
    rdx = t258;

    // 0x140c1dfce: or rcx, r9
    rcx = t259;

    // 0x140c1dfd1: sete dl
    rdx = t260;

    // 0x140c1dfde: mov r9, r14
    r9 = v10604;

    // 0x140c1dfe1: xor r9, rsi
    r9 = t261;

    // 0x140c1dfe4: imul r9, rsi
    r9 = t262;

    // 0x140c1dfe8: mov rcx, r9
    rcx = v10939;

    // 0x140c1dfeb: shr rcx, 0x3c
    rcx = t263;

    // 0x140c1dfef: mov r13, r9
    r13 = v10939;

    // 0x140c1dff2: shr r13, 0x20
    r13 = t264;

    // 0x140c1dff6: shr r13, cl
    r13 = t265;

    // 0x140c1dff9: xor r13, r9
    r13 = t266;

    // 0x140c1dffc: imul r13, rsi
    r13 = t267;

    // 0x140c1e000: xor r13, rax
    r13 = t268;

    // 0x140c1e012: setne cl
    rcx = t269;

    // 0x140c1e021: sete al
    rax = t270;

    // 0x140c1e024: and eax, edx
    rax = t271;

    // 0x140c1e026: mov r8, rax
    r8 = v11021;

    // 0x140c1e037: mov r11, qword ptr [rbp - 0x60]
    r11 = v9150;

    // 0x140c1e03b: mov r9, r11
    r9 = v11043;

    // 0x140c1e03e: xor r9, rdi
    r9 = v11041;

    // 0x140c1e045: mov rcx, r9
    rcx = v11054;

    // 0x140c1e04c: mov rdx, r9
    rdx = v11054;

    // 0x140c1e060: mov rax, r11
    rax = v11043;

    // 0x140c1e063: xor rax, rsi
    rax = v11083;

    // 0x140c1e06a: mov rcx, rax
    rcx = v11094;

    // 0x140c1e071: mov r13, rax
    r13 = v11094;

    // 0x140c1e078: shr r13, cl
    r13 = v11109;

    // 0x140c1e0a3: mov rdi, r11
    rdi = v11043;

    // 0x140c1e0a6: xor rdi, rax
    rdi = v11161;

    // 0x140c1e0ad: mov rcx, rdi
    rcx = v11172;

    // 0x140c1e0b4: mov r9, rdi
    r9 = v11172;

    // 0x140c1e0d5: imul r10, r8
    r10 = t272;

    // 0x140c1e0eb: mov rdi, r11
    rdi = v11043;

    // 0x140c1e0ee: xor rdi, rsi
    rdi = v11248;

    // 0x140c1e0f5: mov rcx, rdi
    rcx = v11259;

    // 0x140c1e0fc: mov r9, rdi
    r9 = v11259;

    // 0x140c1e123: mov r9, rsi
    r9 = v11323;

    // 0x140c1e130: mov rdi, r11
    rdi = v11043;

    // 0x140c1e133: xor rdi, rsi
    rdi = v11327;

    // 0x140c1e13a: mov rcx, rdi
    rcx = v11338;

    // 0x140c1e141: mov r15, rdi
    r15 = v11338;

    // 0x140c1e15c: mov rcx, r15
    rcx = v11396;

    // 0x140c1e15f: sub rcx, r10
    rcx = t273;

    // 0x140c1e16c: add r8, rcx
    r8 = t274;

    // 0x140c1e173: add r8, r10
    r8 = v11228;

    // 0x140c1e180: imul rcx, rbx
    rcx = t275;

    // 0x140c1e18e: add rax, rcx
    rax = t276;

    // 0x140c1e191: mov rdx, r11
    rdx = v11043;

    // 0x140c1e1a6: xor rdx, rax
    rdx = v11468;

    // 0x140c1e1ad: mov rcx, rdx
    rcx = v11477;

    // 0x140c1e1b4: mov r11, rdx
    r11 = v11477;

    // 0x140c1e1c9: mov rax, qword ptr [rbp - 8]
    rax = v9225;

    // 0x140c1e1cd: mov rbx, qword ptr [rbp - 0x38]
    rbx = v9154;

    // 0x140c1e1d1: and al, bl
    rax = t277;

    // 0x140c1e1d3: movzx eax, al
    rax = t278;

    // 0x140c1e1e4: sub rdi, r8
    rdi = t279;

    // 0x140c1e1e7: imul rdi, rax
    rdi = t280;

    // 0x140c1e1eb: mov r13, r11
    r13 = v11517;

    // 0x140c1e1ee: sub r13, r8
    r13 = t281;

    // 0x140c1e1f1: sub r13, rdi
    r13 = t282;

    // 0x140c1e1fe: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9688;

    // 0x140c1e202: xor rdx, r10
    rdx = v11582;

    // 0x140c1e209: mov rcx, rdx
    rcx = v11593;

    // 0x140c1e210: mov rax, rdx
    rax = v11593;

    // 0x140c1e224: add rcx, r13
    rcx = t283;

    // 0x140c1e22c: lea r13, [rdi + rcx]
    r13 = v11560;

    // 0x140c1e23a: sub rsi, r13
    rsi = t284;

    // 0x140c1e23d: sub rsi, r8
    rsi = t285;

    // 0x140c1e24e: sub rax, r8
    rax = t286;

    // 0x140c1e251: sub rax, rdi
    rax = t287;

    // 0x140c1e254: sub rax, rcx
    rax = v11682;

    // 0x140c1e257: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10025;

    // 0x140c1e25e: imul rsi, rdi
    rsi = t288;

    // 0x140c1e262: sub rax, rsi
    rax = t289;

    // 0x140c1e26f: add rcx, rax
    rcx = t290;

    // 0x140c1e272: add r8, qword ptr [rbp - 0x20]
    r8 = t291;

    // 0x140c1e276: add r8, r13
    r8 = t292;

    // 0x140c1e279: add r8, rsi
    r8 = t293;

    // 0x140c1e286: add rax, r8
    rax = t294;

    // 0x140c1e289: mov r10, qword ptr [rbp - 0x80]
    r10 = v10066;

    // 0x140c1e291: add rax, rcx
    rax = v11748;

    // 0x140c1e294: mov rsi, rax
    rsi = v11762;

    // 0x140c1e2a5: xor rcx, rbx
    rcx = t295;

    // 0x140c1e2a8: mov rax, qword ptr [rbp - 0x70]
    rax = v10270;

    // 0x140c1e2ac: sub rax, rcx
    rax = t296;

    // 0x140c1e2b9: add rdx, rax
    rdx = t297;

    // 0x140c1e2bc: mov rax, rdi
    rax = v11698;

    // 0x140c1e2bf: or r10, rdi
    r10 = v11698;

    // 0x140c1e2c2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11537;

    // 0x140c1e2c6: or rax, rdi
    rax = t298;

    // 0x140c1e2c9: or rax, qword ptr [rbp - 0x10]
    rax = v11823;

    // 0x140c1e2cd: or rax, qword ptr [rbp - 0x98]
    rax = v11830;

    // 0x140c1e2d4: mov r13, qword ptr [rbp - 0x78]
    r13 = v10812;

    // 0x140c1e2d8: or r13, rax
    r13 = t299;

    // 0x140c1e2db: or rax, qword ptr [rbp - 0x18]
    rax = t300;

    // 0x140c1e2df: imul rax, rdx
    rax = t301;

    // 0x140c1e2ed: add rdx, rcx
    rdx = t302;

    // 0x140c1e2f0: add rdx, rax
    rdx = t303;

    // 0x140c1e2fc: mov rax, qword ptr [rbp - 0x58]
    rax = v11453;

    // 0x140c1e30f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10363;

    // 0x140c1e313: imul rax, rdx
    rax = t304;

    // 0x140c1e317: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9688;

    // 0x140c1e31b: sub rax, rcx
    rax = v11921;

    // 0x140c1e31e: imul rax, rdi
    rax = t305;

    // 0x140c1e322: sub rdx, rcx
    rdx = v11919;

    // 0x140c1e325: sub rdx, rax
    rdx = t306;

    // 0x140c1e328: mov r9, qword ptr [rbp - 0x40]
    r9 = v9975;

    // 0x140c1e330: add rdx, rax
    rdx = v11935;

    // 0x140c1e333: add rcx, rdx
    rcx = v11961;

    // 0x140c1e336: neg rdx
    rdx = t307;

    // 0x140c1e339: imul rdx, r10
    rdx = t308;

    // 0x140c1e33d: add rdx, rcx
    rdx = t309;

    // 0x140c1e345: mov rax, rdi
    rax = v11821;

    // 0x140c1e348: mov rbx, rdi
    rbx = v11821;

    // 0x140c1e34b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10283;

    // 0x140c1e352: imul rax, rsi
    rax = t310;

    // 0x140c1e360: imul rcx, rax
    rcx = t311;

    // 0x140c1e364: add rcx, rsi
    rcx = t312;

    // 0x140c1e371: imul rdx, rsi
    rdx = t313;

    // 0x140c1e37f: imul rsi, rax
    rsi = t314;

    // 0x140c1e383: add rdx, rsi
    rdx = t315;

    // 0x140c1e38a: add rcx, rdx
    rcx = v12024;

    // 0x140c1e38d: sub rsi, rdx
    rsi = v12040;

    // 0x140c1e390: imul rsi, r10
    rsi = t316;

    // 0x140c1e394: add rsi, rcx
    rsi = t317;

    // 0x140c1e3a9: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10495;

    // 0x140c1e3b0: imul rax, rdx
    rax = t318;

    // 0x140c1e3be: imul rcx, rdx
    rcx = t319;

    // 0x140c1e3c2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v10309;

    // 0x140c1e3c9: sub rax, rdx
    rax = t320;

    // 0x140c1e3cc: imul rax, rdi
    rax = t321;

    // 0x140c1e3d0: sub rcx, rdx
    rcx = t322;

    // 0x140c1e3d3: sub rcx, rax
    rcx = t323;

    // 0x140c1e3da: add rcx, rax
    rcx = v12119;

    // 0x140c1e3dd: add rdx, rcx
    rdx = t324;

    // 0x140c1e3e0: neg rcx
    rcx = t325;

    // 0x140c1e3e3: imul rcx, r10
    rcx = t326;

    // 0x140c1e3e7: add rcx, rdx
    rcx = t327;

    // 0x140c1e3fc: mov rdx, r14
    rdx = v10604;

    // 0x140c1e3ff: xor rdx, rax
    rdx = t328;

    // 0x140c1e402: imul rdx, rax
    rdx = t329;

    // 0x140c1e406: mov rcx, rdx
    rcx = v12201;

    // 0x140c1e409: shr rcx, 0x3c
    rcx = t330;

    // 0x140c1e40d: mov rsi, rdx
    rsi = v12201;

    // 0x140c1e410: shr rsi, 0x20
    rsi = t331;

    // 0x140c1e414: shr rsi, cl
    rsi = t332;

    // 0x140c1e417: xor rsi, rdx
    rsi = t333;

    // 0x140c1e424: mov rdi, r14
    rdi = v10604;

    // 0x140c1e427: xor rdi, rdx
    rdi = t334;

    // 0x140c1e42a: imul rdi, rdx
    rdi = t335;

    // 0x140c1e42e: mov rcx, rdi
    rcx = v12248;

    // 0x140c1e431: shr rcx, 0x3c
    rcx = t336;

    // 0x140c1e435: mov r8, rdi
    r8 = v12248;

    // 0x140c1e438: shr r8, 0x20
    r8 = t337;

    // 0x140c1e43c: shr r8, cl
    r8 = t338;

    // 0x140c1e43f: imul rsi, rax
    rsi = t339;

    // 0x140c1e443: xor r8, rdi
    r8 = t340;

    // 0x140c1e446: imul r8, rdx
    r8 = t341;

    // 0x140c1e44a: xor r8, rsi
    r8 = t342;

    // 0x140c1e457: xor rax, r8
    rax = t343;

    // 0x140c1e45a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10322;

    // 0x140c1e461: sub rdx, rax
    rdx = t344;

    // 0x140c1e46e: add rcx, rdx
    rcx = t345;

    // 0x140c1e471: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10899;

    // 0x140c1e478: or rsi, qword ptr [rbp - 0x88]
    rsi = t346;

    // 0x140c1e47f: mov rdx, r13
    rdx = v11846;

    // 0x140c1e482: or rdx, rsi
    rdx = t347;

    // 0x140c1e485: imul rdx, rcx
    rdx = t348;

    // 0x140c1e493: add rcx, rax
    rcx = t349;

    // 0x140c1e496: add rcx, rdx
    rcx = t350;

    // 0x140c1e4a1: mov rax, qword ptr [rbp - 0xd0]
    rax = v10189;

    // 0x140c1e4b0: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10114;

    // 0x140c1e4b7: or rdx, qword ptr [rbp - 0x50]
    rdx = t351;

    // 0x140c1e4c9: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v10204;

    // 0x140c1e4d0: imul rcx, rsi
    rcx = t352;

    // 0x140c1e4d4: or rdx, r9
    rdx = v12394;

    // 0x140c1e4d7: imul rdx, rsi
    rdx = t353;

    // 0x140c1e4e8: imul rsi, rdx
    rsi = t354;

    // 0x140c1e4ec: add rsi, rcx
    rsi = t355;

    // 0x140c1e4ef: imul rdx, rax
    rdx = t356;

    // 0x140c1e4f3: add rdx, qword ptr [rbp - 0xe0]
    rdx = t357;

    // 0x140c1e4fa: imul rdx, r10
    rdx = t358;

    // 0x140c1e4fe: add rdx, rsi
    rdx = t359;

    // 0x140c1e513: imul rax, r14
    rax = t360;

    // 0x140c1e517: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10335;

    // 0x140c1e51e: sub rax, rcx
    rax = v12480;

    // 0x140c1e521: imul rax, rbx
    rax = t361;

    // 0x140c1e525: sub r14, rcx
    r14 = v10604;

    // 0x140c1e528: sub r14, rax
    r14 = t362;

    // 0x140c1e52f: add r14, rax
    r14 = v12494;

    // 0x140c1e532: add rcx, r14
    rcx = v12518;

    // 0x140c1e535: neg r14
    r14 = t363;

    // 0x140c1e538: imul r14, r10
    r14 = t364;

    // 0x140c1e53c: add r14, rcx
    r14 = t365;

    // 0x140c1e547: mov rax, qword ptr [rbp - 0x108]
    rax = v10242;

    // 0x140c1e560: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10431;

    // 0x140c1e567: imul rax, rdx
    rax = t366;

    // 0x140c1e56b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10348;

    // 0x140c1e572: sub rax, rcx
    rax = v12582;

    // 0x140c1e575: imul rax, rbx
    rax = t367;

    // 0x140c1e579: mov r13, rbx
    r13 = v12010;

    // 0x140c1e57c: sub rdx, rcx
    rdx = v12580;

    // 0x140c1e57f: sub rdx, rax
    rdx = t368;

    // 0x140c1e586: add rdx, rax
    rdx = v12596;

    // 0x140c1e589: add rcx, rdx
    rcx = v12622;

    // 0x140c1e58c: neg rdx
    rdx = t369;

    // 0x140c1e58f: imul rdx, r10
    rdx = t370;

    // 0x140c1e593: add rdx, rcx
    rdx = t371;

    // 0x140c1e5a8: add rax, qword ptr [rbp - 0x30]
    rax = t372;

    // 0x140c1e5ac: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11021;

    // 0x140c1e5b0: imul rax, rbx
    rax = t373;

    // 0x140c1e5b4: mov r8, qword ptr [rbp - 0x110]
    r8 = v10296;

    // 0x140c1e5bb: lea rcx, [r8 + rax]
    rcx = t374;

    // 0x140c1e5bf: sub r15, rcx
    r15 = t375;

    // 0x140c1e5cc: add rdx, r15
    rdx = t376;

    // 0x140c1e5cf: mov r14, qword ptr [rbp - 0x10]
    r14 = v11367;

    // 0x140c1e5e1: sub rdi, rcx
    rdi = t377;

    // 0x140c1e5e4: sub rdi, rdx
    rdi = v12715;

    // 0x140c1e5e7: sub r11, rcx
    r11 = t378;

    // 0x140c1e5ea: imul rdi, r13
    rdi = t379;

    // 0x140c1e5ee: sub r11, rdx
    r11 = v12731;

    // 0x140c1e5f1: sub r11, rdi
    r11 = t380;

    // 0x140c1e5fe: add rcx, r11
    rcx = t381;

    // 0x140c1e601: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10257;

    // 0x140c1e605: add rsi, r8
    rsi = t382;

    // 0x140c1e608: add rsi, rax
    rsi = t383;

    // 0x140c1e60b: add rsi, rdx
    rsi = v12779;

    // 0x140c1e60e: add rsi, rdi
    rsi = t384;

    // 0x140c1e61b: add rax, rsi
    rax = t385;

    // 0x140c1e61e: mov rsi, r9
    rsi = v11955;

    // 0x140c1e625: add rax, rcx
    rax = v12805;

    // 0x140c1e63a: imul rax, rbx
    rax = t386;

    // 0x140c1e648: imul rcx, rbx
    rcx = t387;

    // 0x140c1e656: add rdx, rcx
    rdx = t388;

    // 0x140c1e65d: or rsi, r13
    rsi = v12600;

    // 0x140c1e660: mov rdi, rsi
    rdi = v12864;

    // 0x140c1e663: sub rcx, rdx
    rcx = v12846;

    // 0x140c1e670: add rsi, rcx
    rsi = t389;

    // 0x140c1e673: imul rsi, rdi
    rsi = t390;

    // 0x140c1e677: sub rcx, rsi
    rcx = t391;

    // 0x140c1e684: add rdi, rcx
    rdi = t392;

    // 0x140c1e687: imul rdi, r10
    rdi = t393;

    // 0x140c1e68b: add rax, r8
    rax = t394;

    // 0x140c1e68e: add rax, rdx
    rax = v12917;

    // 0x140c1e691: add rax, rsi
    rax = t395;

    // 0x140c1e694: add rax, rdi
    rax = t396;

    // 0x140c1e6a1: add rcx, rax
    rcx = t397;

    // 0x140c1e6a4: add rcx, qword ptr [rbp - 8]
    rcx = t398;

    // 0x140c1e6af: pop rbp
    rbp = v8225;

    // 0x14040f07c: mov rsp, r12
    rsp = v9045;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11874;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7041;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11904;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11989;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12076;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12171;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12360;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12379;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12459;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12546;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12565;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12650;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7827;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7858;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040f08c: ret
    rsp = 0x7fff001ff0e0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t413;
    *(uint8_t*)0x7fff001fee96 = t414;
    *(uint8_t*)0x7fff001fee95 = t415;
    *(uint8_t*)0x7fff001fee94 = t416;
    *(uint8_t*)0x7fff001fee93 = t417;
    *(uint8_t*)0x7fff001fee92 = t418;
    *(uint8_t*)0x7fff001fee91 = t419;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t427;
    *(uint8_t*)0x7fff001fee26 = t428;
    *(uint8_t*)0x7fff001fee25 = t429;
    *(uint8_t*)0x7fff001fee24 = t430;
    *(uint8_t*)0x7fff001fee23 = t431;
    *(uint8_t*)0x7fff001fee22 = t432;
    *(uint8_t*)0x7fff001fee21 = t433;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t434;
    *(uint8_t*)0x7fff001fef2e = t435;
    *(uint8_t*)0x7fff001fef2d = t436;
    *(uint8_t*)0x7fff001fef2c = t437;
    *(uint8_t*)0x7fff001fef2b = t438;
    *(uint8_t*)0x7fff001fef2a = t439;
    *(uint8_t*)0x7fff001fef29 = t440;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t441;
    *(uint8_t*)0x7fff001fef3e = t442;
    *(uint8_t*)0x7fff001fef3d = t443;
    *(uint8_t*)0x7fff001fef3c = t444;
    *(uint8_t*)0x7fff001fef3b = t445;
    *(uint8_t*)0x7fff001fef3a = t446;
    *(uint8_t*)0x7fff001fef39 = t447;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t448;
    *(uint8_t*)0x7fff001fef46 = t449;
    *(uint8_t*)0x7fff001fef45 = t450;
    *(uint8_t*)0x7fff001fef44 = t451;
    *(uint8_t*)0x7fff001fef43 = t452;
    *(uint8_t*)0x7fff001fef42 = t453;
    *(uint8_t*)0x7fff001fef41 = t454;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t455;
    *(uint8_t*)0x7fff001fef66 = t456;
    *(uint8_t*)0x7fff001fef65 = t457;
    *(uint8_t*)0x7fff001fef64 = t458;
    *(uint8_t*)0x7fff001fef63 = t459;
    *(uint8_t*)0x7fff001fef62 = t460;
    *(uint8_t*)0x7fff001fef61 = t461;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t469;
    *(uint8_t*)0x7fff001fef9e = t470;
    *(uint8_t*)0x7fff001fef9d = t471;
    *(uint8_t*)0x7fff001fef9c = t472;
    *(uint8_t*)0x7fff001fef9b = t473;
    *(uint8_t*)0x7fff001fef9a = t474;
    *(uint8_t*)0x7fff001fef99 = t475;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t476;
    *(uint8_t*)0x7fff001fefb6 = t477;
    *(uint8_t*)0x7fff001fefb5 = t478;
    *(uint8_t*)0x7fff001fefb4 = t479;
    *(uint8_t*)0x7fff001fefb3 = t480;
    *(uint8_t*)0x7fff001fefb2 = t481;
    *(uint8_t*)0x7fff001fefb1 = t482;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140398045: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414ec073: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414ec084: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f6508e: push rbp
    *(uint8_t*)0x7fff001fee37 = t455;
    *(uint8_t*)0x7fff001fee36 = t456;
    *(uint8_t*)0x7fff001fee35 = t457;
    *(uint8_t*)0x7fff001fee34 = t458;
    *(uint8_t*)0x7fff001fee33 = t459;
    *(uint8_t*)0x7fff001fee32 = t460;
    *(uint8_t*)0x7fff001fee31 = t461;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f6509d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xc5;
    *(uint8_t*)0x7fff001fedb6 = 0xce;
    *(uint8_t*)0x7fff001fedb5 = 0xae;
    *(uint8_t*)0x7fff001fedb4 = 0xb6;
    *(uint8_t*)0x7fff001fedb3 = 0x9a;
    *(uint8_t*)0x7fff001fedb2 = 0x52;
    *(uint8_t*)0x7fff001fedb1 = 0x6d;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x141f650a6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t483;
    *(uint8_t*)0x7fff001fedde = t484;
    *(uint8_t*)0x7fff001feddd = t485;
    *(uint8_t*)0x7fff001feddc = t486;
    *(uint8_t*)0x7fff001feddb = t487;
    *(uint8_t*)0x7fff001fedda = t488;
    *(uint8_t*)0x7fff001fedd9 = t489;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x141f650af: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t490;
    *(uint8_t*)0x7fff001fedee = t491;
    *(uint8_t*)0x7fff001feded = t492;
    *(uint8_t*)0x7fff001fedec = t493;
    *(uint8_t*)0x7fff001fedeb = t494;
    *(uint8_t*)0x7fff001fedea = t495;
    *(uint8_t*)0x7fff001fede9 = t496;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141f650da: cmp r15, rax
    *(bytes<0>*)<sym> = 0x31532305d430e94b;

    // 0x141f650ed: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x31532305d430e94c;

    // 0x141f65116: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141f65122: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2922;

    // 0x141f65135: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t497;
    *(uint8_t*)0x7fff001fecd6 = t498;
    *(uint8_t*)0x7fff001fecd5 = t499;
    *(uint8_t*)0x7fff001fecd4 = t500;
    *(uint8_t*)0x7fff001fecd3 = t501;
    *(uint8_t*)0x7fff001fecd2 = t502;
    *(uint8_t*)0x7fff001fecd1 = t503;
    *(uint64_t*)0x7fff001fecd0 = v2955;

    // 0x141f65144: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = t504;
    *(uint8_t*)0x7fff001fecde = t505;
    *(uint8_t*)0x7fff001fecdd = t506;
    *(uint8_t*)0x7fff001fecdc = t507;
    *(uint8_t*)0x7fff001fecdb = t508;
    *(uint8_t*)0x7fff001fecda = t509;
    *(uint8_t*)0x7fff001fecd9 = t510;
    *(uint64_t*)0x7fff001fecd8 = v2968;

    // 0x141f65153: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2981;

    // 0x141f65162: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2994;

    // 0x141f65171: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t511;
    *(uint8_t*)0x7fff001fedbe = t512;
    *(uint8_t*)0x7fff001fedbd = t513;
    *(uint8_t*)0x7fff001fedbc = t514;
    *(uint8_t*)0x7fff001fedbb = t515;
    *(uint8_t*)0x7fff001fedba = t516;
    *(uint8_t*)0x7fff001fedb9 = t517;
    *(uint64_t*)0x7fff001fedb8 = v3007;

    // 0x141f65185: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t518;
    *(uint8_t*)0x7fff001feda6 = t519;
    *(uint8_t*)0x7fff001feda5 = t520;
    *(uint8_t*)0x7fff001feda4 = t521;
    *(uint8_t*)0x7fff001feda3 = t522;
    *(uint8_t*)0x7fff001feda2 = t523;
    *(uint8_t*)0x7fff001feda1 = t524;
    *(uint64_t*)0x7fff001feda0 = v3022;

    // 0x141f65194: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t525;
    *(uint8_t*)0x7fff001fedae = t526;
    *(uint8_t*)0x7fff001fedad = t527;
    *(uint8_t*)0x7fff001fedac = t528;
    *(uint8_t*)0x7fff001fedab = t529;
    *(uint8_t*)0x7fff001fedaa = t530;
    *(uint8_t*)0x7fff001feda9 = t531;
    *(uint64_t*)0x7fff001feda8 = v3035;

    // 0x141f651a3: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t532;
    *(uint8_t*)0x7fff001fecce = t533;
    *(uint8_t*)0x7fff001feccd = t534;
    *(uint8_t*)0x7fff001feccc = t535;
    *(uint8_t*)0x7fff001feccb = t536;
    *(uint8_t*)0x7fff001fecca = t537;
    *(uint8_t*)0x7fff001fecc9 = t538;
    *(uint64_t*)0x7fff001fecc8 = v3048;

    // 0x141f651b2: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t539;
    *(uint8_t*)0x7fff001fed9e = t540;
    *(uint8_t*)0x7fff001fed9d = t541;
    *(uint8_t*)0x7fff001fed9c = t542;
    *(uint8_t*)0x7fff001fed9b = t543;
    *(uint8_t*)0x7fff001fed9a = t544;
    *(uint8_t*)0x7fff001fed99 = t545;
    *(uint64_t*)0x7fff001fed98 = v3061;

    // 0x141f651c3: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fecbf = t546;
    *(uint8_t*)0x7fff001fecbe = t547;
    *(uint8_t*)0x7fff001fecbd = t548;
    *(uint8_t*)0x7fff001fecbc = t549;
    *(uint8_t*)0x7fff001fecbb = t550;
    *(uint8_t*)0x7fff001fecba = t551;
    *(uint8_t*)0x7fff001fecb9 = t552;
    *(uint64_t*)0x7fff001fecb8 = v3020;

    // 0x141f651fb: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecbf = t497;
    *(uint8_t*)0x7fff001fecbe = t498;
    *(uint8_t*)0x7fff001fecbd = t499;
    *(uint8_t*)0x7fff001fecbc = t500;
    *(uint8_t*)0x7fff001fecbb = t501;
    *(uint8_t*)0x7fff001fecba = t502;
    *(uint8_t*)0x7fff001fecb9 = t503;
    *(uint64_t*)0x7fff001fecb8 = v2955;

    // 0x141f65233: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001fecbf = t511;
    *(uint8_t*)0x7fff001fecbe = t512;
    *(uint8_t*)0x7fff001fecbd = t513;
    *(uint8_t*)0x7fff001fecbc = t514;
    *(uint8_t*)0x7fff001fecbb = t515;
    *(uint8_t*)0x7fff001fecba = t516;
    *(uint8_t*)0x7fff001fecb9 = t517;
    *(uint64_t*)0x7fff001fecb8 = v3007;

    // 0x141f6526b: mov qword ptr [rdi + rsi], r9
    *(uint64_t*)0x7fff001fecb8 = v2922;

    // 0x141f652a3: mov qword ptr [rdi + rsi], r13
    *(uint8_t*)0x7fff001fecbf = t504;
    *(uint8_t*)0x7fff001fecbe = t505;
    *(uint8_t*)0x7fff001fecbd = t506;
    *(uint8_t*)0x7fff001fecbc = t507;
    *(uint8_t*)0x7fff001fecbb = t508;
    *(uint8_t*)0x7fff001fecba = t509;
    *(uint8_t*)0x7fff001fecb9 = t510;
    *(uint64_t*)0x7fff001fecb8 = v2968;

    // 0x141f652db: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7fff001fecbf = t532;
    *(uint8_t*)0x7fff001fecbe = t533;
    *(uint8_t*)0x7fff001fecbd = t534;
    *(uint8_t*)0x7fff001fecbc = t535;
    *(uint8_t*)0x7fff001fecbb = t536;
    *(uint8_t*)0x7fff001fecba = t537;
    *(uint8_t*)0x7fff001fecb9 = t538;
    *(uint64_t*)0x7fff001fecb8 = v3048;

    // 0x141f6531a: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecbf = t553;
    *(uint8_t*)0x7fff001fecbe = t554;
    *(uint8_t*)0x7fff001fecbd = t555;
    *(uint8_t*)0x7fff001fecbc = t556;
    *(uint8_t*)0x7fff001fecbb = t557;
    *(uint8_t*)0x7fff001fecba = t558;
    *(uint8_t*)0x7fff001fecb9 = t559;
    *(uint64_t*)0x7fff001fecb8 = v3448;

    // 0x141f65359: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecbf = t560;
    *(uint8_t*)0x7fff001fecbe = t561;
    *(uint8_t*)0x7fff001fecbd = t562;
    *(uint8_t*)0x7fff001fecbc = t563;
    *(uint8_t*)0x7fff001fecbb = t564;
    *(uint8_t*)0x7fff001fecba = t565;
    *(uint8_t*)0x7fff001fecb9 = t566;
    *(uint64_t*)0x7fff001fecb8 = v3512;

    // 0x141f653ab: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fecb8 = v3583;

    // 0x141f653e4: mov qword ptr [rdx + r8], rdi
    *(uint64_t*)0x7fff001fecb8 = v3564;

    // 0x141f65436: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fecb8 = v3726;

    // 0x141f65488: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fecb8 = v3807;

    // 0x141f654da: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fecb8 = v3888;

    // 0x141f65516: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xbc9bf32b3a784ee3;

    // 0x141f65529: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xbc9bf32b3a784ee4;

    // 0x141f6559a: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001ff090 = v4088;

    // 0x141f655c6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3980;

    // 0x141f655e5: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4184;

    // 0x141f65624: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4248;

    // 0x141f65663: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4312;

    // 0x141f656a2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4376;

    // 0x141f656e1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4440;

    // 0x141f65720: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4504;

    // 0x141f6575c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4568;

    // 0x141f65780: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x141f657a3: cmp r15, r8
    *(bytes<0>*)<sym> = 0xa7a579c9a86abdad;

    // 0x141f657b6: cmp r15, r8
    *(bytes<0>*)<sym> = 0xa7a579c9a86abdae;

    // 0x141f657d9: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x56;
    *(uint8_t*)0x7fff001fed1e = 0xf8;
    *(uint8_t*)0x7fff001fed1d = 0xe1;
    *(uint8_t*)0x7fff001fed1c = 0x73;
    *(uint8_t*)0x7fff001fed1b = 0x6a;
    *(uint8_t*)0x7fff001fed1a = 0x39;
    *(uint8_t*)0x7fff001fed19 = 0xc6;
    *(uint64_t*)0x7fff001fed18 = v4685;

    // 0x141f657e3: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x141f657fb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4747;

    // 0x141f65873: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4745;

    // 0x141f658f0: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t567;
    *(uint8_t*)0x7fff001fed26 = t568;
    *(uint8_t*)0x7fff001fed25 = t569;
    *(uint8_t*)0x7fff001fed24 = t570;
    *(uint8_t*)0x7fff001fed23 = t571;
    *(uint8_t*)0x7fff001fed22 = t572;
    *(uint8_t*)0x7fff001fed21 = t573;
    *(uint64_t*)0x7fff001fed20 = v5046;

    // 0x141f6591c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5099;

    // 0x141f65961: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5186;

    // 0x141f659aa: cmp r12, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x141f659b0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5288;

    // 0x141f659bf: and eax, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x141f659c5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t576;
    *(uint8_t*)0x7fff001fede6 = t577;
    *(uint8_t*)0x7fff001fede5 = t578;
    *(uint8_t*)0x7fff001fede4 = t579;
    *(uint8_t*)0x7fff001fede3 = t580;
    *(uint8_t*)0x7fff001fede2 = t581;
    *(uint8_t*)0x7fff001fede1 = t582;
    *(uint64_t*)0x7fff001fede0 = v5306;

    // 0x141f65a7b: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x5e;
    *(uint8_t*)0x7fff001fedce = 0x37;
    *(uint8_t*)0x7fff001fedcd = 0x77;
    *(uint8_t*)0x7fff001fedcc = 0xb3;
    *(uint8_t*)0x7fff001fedcb = 0x71;
    *(uint8_t*)0x7fff001fedca = 0x98;
    *(uint8_t*)0x7fff001fedc9 = 0xc1;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x141f65a91: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5549;

    // 0x141f65ab3: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x7f;
    *(uint8_t*)0x7fff001fed66 = 0xf7;
    *(uint8_t*)0x7fff001fed65 = 0x77;
    *(uint8_t*)0x7fff001fed64 = 0x42;
    *(uint8_t*)0x7fff001fed63 = 0xfd;
    *(uint8_t*)0x7fff001fed62 = 0xec;
    *(uint8_t*)0x7fff001fed61 = 0xf7;
    *(uint64_t*)0x7fff001fed60 = v5591;

    // 0x141f65af0: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5038;

    // 0x141f65b11: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x36;
    *(uint8_t*)0x7fff001fed76 = 0xc6;
    *(uint8_t*)0x7fff001fed75 = 0x91;
    *(uint8_t*)0x7fff001fed74 = 0x3f;
    *(uint8_t*)0x7fff001fed73 = 0x5e;
    *(uint8_t*)0x7fff001fed72 = 0x5d;
    *(uint8_t*)0x7fff001fed71 = 0x31;
    *(uint64_t*)0x7fff001fed70 = v5695;

    // 0x141f65b28: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5719;

    // 0x141f65b5b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0x36;
    *(uint8_t*)0x7fff001fed2d = 0xcd;
    *(uint8_t*)0x7fff001fed2c = 0x41;
    *(uint8_t*)0x7fff001fed2b = 0x10;
    *(uint8_t*)0x7fff001fed2a = 0x64;
    *(uint8_t*)0x7fff001fed29 = 0x36;
    *(uint64_t*)0x7fff001fed28 = v5790;

    // 0x141f65c13: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x83;
    *(uint8_t*)0x7fff001fed7e = 0x63;
    *(uint8_t*)0x7fff001fed7d = 0xd6;
    *(uint8_t*)0x7fff001fed7c = 0xd9;
    *(uint8_t*)0x7fff001fed7b = 0x3a;
    *(uint8_t*)0x7fff001fed7a = 0xa2;
    *(uint8_t*)0x7fff001fed79 = 0xbc;
    *(uint64_t*)0x7fff001fed78 = v6001;

    // 0x141f65c86: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6140;

    // 0x141f65caa: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6179;

    // 0x141f65cdd: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xfd;
    *(uint8_t*)0x7fff001fed46 = 0x3e;
    *(uint8_t*)0x7fff001fed45 = 0xf4;
    *(uint8_t*)0x7fff001fed44 = 0xd5;
    *(uint8_t*)0x7fff001fed43 = 0xfa;
    *(uint8_t*)0x7fff001fed42 = 0xf3;
    *(uint8_t*)0x7fff001fed41 = 0x43;
    *(uint64_t*)0x7fff001fed40 = v6250;

    // 0x141f65d02: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6300;

    // 0x141f65dd0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6531;

    // 0x141f65e21: cmp r8, rcx
    *(bytes<0>*)<sym> = t583;

    // 0x141f65e5f: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t584;
    *(uint8_t*)0x7fff001fed56 = t585;
    *(uint8_t*)0x7fff001fed55 = t586;
    *(uint8_t*)0x7fff001fed54 = t587;
    *(uint8_t*)0x7fff001fed53 = t588;
    *(uint8_t*)0x7fff001fed52 = t589;
    *(uint8_t*)0x7fff001fed51 = t590;
    *(uint64_t*)0x7fff001fed50 = v6705;

    // 0x141f65eaa: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t591;
    *(uint8_t*)0x7fff001fedf6 = t592;
    *(uint8_t*)0x7fff001fedf5 = t593;
    *(uint8_t*)0x7fff001fedf4 = t594;
    *(uint8_t*)0x7fff001fedf3 = t595;
    *(uint8_t*)0x7fff001fedf2 = t596;
    *(uint8_t*)0x7fff001fedf1 = t597;
    *(uint64_t*)0x7fff001fedf0 = v6807;

    // 0x141f65eff: and eax, edi
    *(bytes<0>*)<sym> = t598;

    // 0x141f65f05: and r15d, eax
    *(bytes<0>*)<sym> = t599;

    // 0x141f65f12: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t600;
    *(uint8_t*)0x7fff001fee46 = t601;
    *(uint8_t*)0x7fff001fee45 = t602;
    *(uint8_t*)0x7fff001fee44 = t603;
    *(uint8_t*)0x7fff001fee43 = t604;
    *(uint8_t*)0x7fff001fee42 = t605;
    *(uint8_t*)0x7fff001fee41 = t606;
    *(uint64_t*)0x7fff001fee40 = v6815;

    // 0x141f65f18: and r15d, eax
    *(bytes<0>*)<sym> = t607;

    // 0x141f65f21: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6687;

    // 0x141f65f3e: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t608;
    *(uint8_t*)0x7fff001fee06 = t609;
    *(uint8_t*)0x7fff001fee05 = t610;
    *(uint8_t*)0x7fff001fee04 = t611;
    *(uint8_t*)0x7fff001fee03 = t612;
    *(uint8_t*)0x7fff001fee02 = t613;
    *(uint8_t*)0x7fff001fee01 = t614;
    *(uint64_t*)0x7fff001fee00 = v6967;

    // 0x141f65f45: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t615;
    *(uint8_t*)0x7fff001fee4e = t616;
    *(uint8_t*)0x7fff001fee4d = t617;
    *(uint8_t*)0x7fff001fee4c = t618;
    *(uint8_t*)0x7fff001fee4b = t619;
    *(uint8_t*)0x7fff001fee4a = t620;
    *(uint8_t*)0x7fff001fee49 = t621;
    *(uint64_t*)0x7fff001fee48 = v7010;

    // 0x141f65f62: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t622;
    *(uint8_t*)0x7fff001fee76 = t623;
    *(uint8_t*)0x7fff001fee75 = t624;
    *(uint8_t*)0x7fff001fee74 = t625;
    *(uint8_t*)0x7fff001fee73 = t626;
    *(uint8_t*)0x7fff001fee72 = t627;
    *(uint8_t*)0x7fff001fee71 = t628;
    *(uint64_t*)0x7fff001fee70 = v7041;

    // 0x141f65f97: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t629;
    *(uint8_t*)0x7fff001fedee = t630;
    *(uint8_t*)0x7fff001feded = t631;
    *(uint8_t*)0x7fff001fedec = t632;
    *(uint8_t*)0x7fff001fedeb = t633;
    *(uint8_t*)0x7fff001fedea = t634;
    *(uint8_t*)0x7fff001fede9 = t635;
    *(uint64_t*)0x7fff001fede8 = v7099;

    // 0x141f65fc5: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7146;

    // 0x141f65fd3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t636;
    *(uint8_t*)0x7fff001fedd6 = t637;
    *(uint8_t*)0x7fff001fedd5 = t638;
    *(uint8_t*)0x7fff001fedd4 = t639;
    *(uint8_t*)0x7fff001fedd3 = t640;
    *(uint8_t*)0x7fff001fedd2 = t641;
    *(uint8_t*)0x7fff001fedd1 = t642;
    *(uint64_t*)0x7fff001fedd0 = v7166;

    // 0x141f65fef: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7206;

    // 0x141f65ff9: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7223;

    // 0x141f66024: mov qword ptr [rsi + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v7281;

    // 0x141f66040: mov qword ptr [rsi + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v7318;

    // 0x141f66085: mov qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t643;
    *(uint8_t*)0x7fff001feece = t644;
    *(uint8_t*)0x7fff001feecd = t645;
    *(uint8_t*)0x7fff001feecc = t646;
    *(uint8_t*)0x7fff001feecb = t647;
    *(uint8_t*)0x7fff001feeca = t648;
    *(uint8_t*)0x7fff001feec9 = t649;
    *(uint64_t*)0x7fff001feec8 = v7409;

    // 0x141f660e6: mov qword ptr [r14 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t650;
    *(uint8_t*)0x7fff001feeee = t651;
    *(uint8_t*)0x7fff001feeed = t652;
    *(uint8_t*)0x7fff001feeec = t653;
    *(uint8_t*)0x7fff001feeeb = t654;
    *(uint8_t*)0x7fff001feeea = t655;
    *(uint8_t*)0x7fff001feee9 = t656;
    *(uint64_t*)0x7fff001feee8 = v7498;

    // 0x141f6616c: mov qword ptr [r14 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7635;

    // 0x141f66185: mov qword ptr [r14 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v7670;

    // 0x141f661a4: mov qword ptr [r14 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v7705;

    // 0x141f661c3: mov qword ptr [r14 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v7740;

    // 0x141f66202: mov qword ptr [r14 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t657;
    *(uint8_t*)0x7fff001fef9e = t658;
    *(uint8_t*)0x7fff001fef9d = t659;
    *(uint8_t*)0x7fff001fef9c = t660;
    *(uint8_t*)0x7fff001fef9b = t661;
    *(uint8_t*)0x7fff001fef9a = t662;
    *(uint8_t*)0x7fff001fef99 = t663;
    *(uint64_t*)0x7fff001fef98 = v7827;

    // 0x141f66226: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t664;
    *(uint8_t*)0x7fff001fefb6 = t665;
    *(uint8_t*)0x7fff001fefb5 = t666;
    *(uint8_t*)0x7fff001fefb4 = t667;
    *(uint8_t*)0x7fff001fefb3 = t668;
    *(uint8_t*)0x7fff001fefb2 = t669;
    *(uint8_t*)0x7fff001fefb1 = t670;
    *(uint64_t*)0x7fff001fefb0 = v7858;

    // 0x141f66294: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t671;
    *(uint8_t*)0x7fff001fefde = t672;
    *(uint8_t*)0x7fff001fefdd = t673;
    *(uint8_t*)0x7fff001fefdc = t674;
    *(uint8_t*)0x7fff001fefdb = t675;
    *(uint8_t*)0x7fff001fefda = t676;
    *(uint8_t*)0x7fff001fefd9 = t677;
    *(uint64_t*)0x7fff001fefd8 = v7991;

    // 0x141f662b6: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8021;

    // 0x141f662f1: mov qword ptr [r14 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8076;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v8229;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t678;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v8000;
    *(uint8_t*)0x7fff001ff0b6 = v8001;
    *(uint8_t*)0x7fff001ff0b5 = v8002;
    *(uint8_t*)0x7fff001ff0b4 = v8003;
    *(uint8_t*)0x7fff001ff0b3 = v8004;
    *(uint8_t*)0x7fff001ff0b2 = v8005;
    *(uint8_t*)0x7fff001ff0b1 = v8006;
    *(uint8_t*)0x7fff001ff0af = v2655;
    *(uint8_t*)0x7fff001ff0ae = v2656;
    *(uint8_t*)0x7fff001ff0ad = v2657;
    *(uint8_t*)0x7fff001ff0ac = v2658;
    *(uint8_t*)0x7fff001ff0ab = v2659;
    *(uint8_t*)0x7fff001ff0aa = v2660;
    *(uint8_t*)0x7fff001ff0a9 = v2661;
    *(uint128_t*)0x7fff001ff0a8 = v8255;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t679;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2644;
    *(uint8_t*)0x7fff001ff096 = v2645;
    *(uint8_t*)0x7fff001ff095 = v2646;
    *(uint8_t*)0x7fff001ff094 = v2647;
    *(uint8_t*)0x7fff001ff093 = v2648;
    *(uint8_t*)0x7fff001ff092 = v2649;
    *(uint8_t*)0x7fff001ff091 = v2650;
    *(uint8_t*)0x7fff001ff08f = v7867;
    *(uint8_t*)0x7fff001ff08e = v7868;
    *(uint8_t*)0x7fff001ff08d = v7869;
    *(uint8_t*)0x7fff001ff08c = v7870;
    *(uint8_t*)0x7fff001ff08b = v7871;
    *(uint8_t*)0x7fff001ff08a = v7872;
    *(uint8_t*)0x7fff001ff089 = v7873;
    *(uint128_t*)0x7fff001ff088 = v8316;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t680;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v7836;
    *(uint8_t*)0x7fff001ff076 = v7837;
    *(uint8_t*)0x7fff001ff075 = v7838;
    *(uint8_t*)0x7fff001ff074 = v7839;
    *(uint8_t*)0x7fff001ff073 = v7840;
    *(uint8_t*)0x7fff001ff072 = v7841;
    *(uint8_t*)0x7fff001ff071 = v7842;
    *(uint8_t*)0x7fff001ff070 = v7843;
    *(uint8_t*)0x7fff001ff06f = v7749;
    *(uint8_t*)0x7fff001ff06e = v7750;
    *(uint8_t*)0x7fff001ff06d = v7751;
    *(uint8_t*)0x7fff001ff06c = v7752;
    *(uint8_t*)0x7fff001ff06b = v7753;
    *(uint8_t*)0x7fff001ff06a = v7754;
    *(uint8_t*)0x7fff001ff069 = v7755;
    *(uint128_t*)0x7fff001ff068 = v8377;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t681;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2494;
    *(uint8_t*)0x7fff001ff026 = v2495;
    *(uint8_t*)0x7fff001ff025 = v2496;
    *(uint8_t*)0x7fff001ff024 = v2497;
    *(uint8_t*)0x7fff001ff023 = v2498;
    *(uint8_t*)0x7fff001ff022 = v2499;
    *(uint8_t*)0x7fff001ff021 = v2500;
    *(uint8_t*)0x7fff001ff01f = v2483;
    *(uint8_t*)0x7fff001ff01e = v2484;
    *(uint8_t*)0x7fff001ff01d = v2485;
    *(uint8_t*)0x7fff001ff01c = v2486;
    *(uint8_t*)0x7fff001ff01b = v2487;
    *(uint8_t*)0x7fff001ff01a = v2488;
    *(uint8_t*)0x7fff001ff019 = v2489;
    *(uint128_t*)0x7fff001ff018 = v8528;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t682;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2450;
    *(uint8_t*)0x7fff001ff006 = v2451;
    *(uint8_t*)0x7fff001ff005 = v2452;
    *(uint8_t*)0x7fff001ff004 = v2453;
    *(uint8_t*)0x7fff001ff003 = v2454;
    *(uint8_t*)0x7fff001ff002 = v2455;
    *(uint8_t*)0x7fff001ff001 = v2456;
    *(uint8_t*)0x7fff001fefff = v2431;
    *(uint8_t*)0x7fff001feffe = v2432;
    *(uint8_t*)0x7fff001feffd = v2433;
    *(uint8_t*)0x7fff001feffc = v2434;
    *(uint8_t*)0x7fff001feffb = v2435;
    *(uint8_t*)0x7fff001feffa = v2436;
    *(uint8_t*)0x7fff001feff9 = v2437;
    *(uint128_t*)0x7fff001feff8 = v8589;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x3d;
    *(uint128_t*)0x7fff001fefd8 = 0x140003dc3;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t683;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v7507;
    *(uint8_t*)0x7fff001fefc6 = v7508;
    *(uint8_t*)0x7fff001fefc5 = v7509;
    *(uint8_t*)0x7fff001fefc4 = v7510;
    *(uint8_t*)0x7fff001fefc3 = v7511;
    *(uint8_t*)0x7fff001fefc2 = v7512;
    *(uint8_t*)0x7fff001fefc1 = v7513;
    *(uint8_t*)0x7fff001fefc0 = v7514;
    *(uint8_t*)0x7fff001fefbf = v2285;
    *(uint8_t*)0x7fff001fefbe = v2286;
    *(uint8_t*)0x7fff001fefbd = v2287;
    *(uint8_t*)0x7fff001fefbc = v2288;
    *(uint8_t*)0x7fff001fefbb = v2289;
    *(uint8_t*)0x7fff001fefba = v2290;
    *(uint8_t*)0x7fff001fefb9 = v2291;
    *(uint128_t*)0x7fff001fefb8 = v8710;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t684;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v7418;
    *(uint8_t*)0x7fff001fefa6 = v7419;
    *(uint8_t*)0x7fff001fefa5 = v7420;
    *(uint8_t*)0x7fff001fefa4 = v7421;
    *(uint8_t*)0x7fff001fefa3 = v7422;
    *(uint8_t*)0x7fff001fefa2 = v7423;
    *(uint8_t*)0x7fff001fefa1 = v7424;
    *(uint8_t*)0x7fff001fef9f = v2214;
    *(uint8_t*)0x7fff001fef9e = v2215;
    *(uint8_t*)0x7fff001fef9d = v2216;
    *(uint8_t*)0x7fff001fef9c = v2217;
    *(uint8_t*)0x7fff001fef9b = v2218;
    *(uint8_t*)0x7fff001fef9a = v2219;
    *(uint8_t*)0x7fff001fef99 = v2220;
    *(uint128_t*)0x7fff001fef98 = v8771;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t685;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2143;
    *(uint8_t*)0x7fff001fef56 = v2144;
    *(uint8_t*)0x7fff001fef55 = v2145;
    *(uint8_t*)0x7fff001fef54 = v2146;
    *(uint8_t*)0x7fff001fef53 = v2147;
    *(uint8_t*)0x7fff001fef52 = v2148;
    *(uint8_t*)0x7fff001fef51 = v2149;
    *(uint8_t*)0x7fff001fef4f = v7050;
    *(uint8_t*)0x7fff001fef4e = v7051;
    *(uint8_t*)0x7fff001fef4d = v7052;
    *(uint8_t*)0x7fff001fef4c = v7053;
    *(uint8_t*)0x7fff001fef4b = v7054;
    *(uint8_t*)0x7fff001fef4a = v7055;
    *(uint8_t*)0x7fff001fef49 = v7056;
    *(uint128_t*)0x7fff001fef48 = v8922;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t686;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v7019;
    *(uint8_t*)0x7fff001fef26 = v7020;
    *(uint8_t*)0x7fff001fef25 = v7021;
    *(uint8_t*)0x7fff001fef24 = v7022;
    *(uint8_t*)0x7fff001fef23 = v7023;
    *(uint8_t*)0x7fff001fef22 = v7024;
    *(uint8_t*)0x7fff001fef21 = v7025;
    *(uint8_t*)0x7fff001fef1f = v6947;
    *(uint8_t*)0x7fff001fef1e = v6948;
    *(uint8_t*)0x7fff001fef1d = v6949;
    *(uint8_t*)0x7fff001fef1c = v6950;
    *(uint8_t*)0x7fff001fef1b = v6951;
    *(uint8_t*)0x7fff001fef1a = v6952;
    *(uint8_t*)0x7fff001fef19 = v6953;
    *(uint128_t*)0x7fff001fef18 = v9013;

    // 0x140191b0c: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef1f = t687;
    *(uint8_t*)0x7fff001fef1e = t688;
    *(uint8_t*)0x7fff001fef1d = t689;
    *(uint8_t*)0x7fff001fef1c = t690;
    *(uint8_t*)0x7fff001fef1b = t691;
    *(uint8_t*)0x7fff001fef1a = t692;
    *(uint8_t*)0x7fff001fef19 = t693;
    *(uint64_t*)0x7fff001fef18 = v9068;

    // 0x140191b1d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0bf = t694;
    *(uint8_t*)0x7fff001ff0be = t695;
    *(uint8_t*)0x7fff001ff0bd = t696;
    *(uint8_t*)0x7fff001ff0bc = t697;
    *(uint8_t*)0x7fff001ff0bb = t698;
    *(uint8_t*)0x7fff001ff0ba = t699;
    *(uint8_t*)0x7fff001ff0b9 = t700;
    *(uint64_t*)0x7fff001ff0b8 = v9089;

    // 0x140c1d9d0: push rbp
    *(uint8_t*)0x7fff001fef07 = t701;
    *(uint8_t*)0x7fff001fef06 = t702;
    *(uint8_t*)0x7fff001fef05 = t703;
    *(uint8_t*)0x7fff001fef04 = t704;
    *(uint8_t*)0x7fff001fef03 = t705;
    *(uint8_t*)0x7fff001fef02 = t706;
    *(uint8_t*)0x7fff001fef01 = t707;
    *(uint64_t*)0x7fff001fef00 = v8225;

    // 0x140c1d9f0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001feecf = t708;
    *(uint8_t*)0x7fff001feece = t709;
    *(uint8_t*)0x7fff001feecd = t710;
    *(uint8_t*)0x7fff001feecc = t711;
    *(uint8_t*)0x7fff001feecb = t712;
    *(uint8_t*)0x7fff001feeca = t713;
    *(uint8_t*)0x7fff001feec9 = t714;
    *(uint64_t*)0x7fff001feec8 = v9154;

    // 0x140c1da0d: cmp rdx, rax
    *(bytes<0>*)<sym> = t715;

    // 0x140c1da16: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001feed0 = v9193;

    // 0x140c1da26: cmp rdx, rax
    *(bytes<0>*)<sym> = t716;

    // 0x140c1da2c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001feef8 = v9225;

    // 0x140c1da3c: cmp rdx, rax
    *(bytes<0>*)<sym> = t717;

    // 0x140c1da42: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v9255;

    // 0x140c1da4c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001feef7 = t718;
    *(uint8_t*)0x7fff001feef6 = t719;
    *(uint8_t*)0x7fff001feef5 = t720;
    *(uint8_t*)0x7fff001feef4 = t721;
    *(uint8_t*)0x7fff001feef3 = t722;
    *(uint8_t*)0x7fff001feef2 = t723;
    *(uint8_t*)0x7fff001feef1 = t724;
    *(uint64_t*)0x7fff001feef0 = v9268;

    // 0x140c1da5a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001feeef = t725;
    *(uint8_t*)0x7fff001feeee = t726;
    *(uint8_t*)0x7fff001feeed = t727;
    *(uint8_t*)0x7fff001feeec = t728;
    *(uint8_t*)0x7fff001feeeb = t729;
    *(uint8_t*)0x7fff001feeea = t730;
    *(uint8_t*)0x7fff001feee9 = t731;
    *(uint64_t*)0x7fff001feee8 = v9152;

    // 0x140c1daeb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001feee0 = v9476;

    // 0x140c1dafc: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v9150;

    // 0x140c1db22: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001feed8 = v9449;

    // 0x140c1dc04: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9688;

    // 0x140c1dc2d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fee5f = 0x84;
    *(uint8_t*)0x7fff001fee5e = 0x2;
    *(uint8_t*)0x7fff001fee5d = 0x5e;
    *(uint8_t*)0x7fff001fee5c = 0x8;
    *(uint8_t*)0x7fff001fee5b = 0x79;
    *(uint8_t*)0x7fff001fee5a = 0x9;
    *(uint8_t*)0x7fff001fee59 = 0x3;
    *(uint64_t*)0x7fff001fee58 = v9799;

    // 0x140c1dc87: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9975;

    // 0x140c1dc8f: mov ecx, esi
    *(bytes<0>*)<sym> = t732;

    // 0x140c1dca2: movzx ecx, cl
    *(bytes<0>*)<sym> = t733;
    *(bytes<0>*)<sym> = t734;

    // 0x140c1dca5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee77 = t735;
    *(uint8_t*)0x7fff001fee76 = t736;
    *(uint8_t*)0x7fff001fee75 = t737;
    *(uint8_t*)0x7fff001fee74 = t738;
    *(uint8_t*)0x7fff001fee73 = t739;
    *(uint8_t*)0x7fff001fee72 = t740;
    *(uint8_t*)0x7fff001fee71 = t741;
    *(uint64_t*)0x7fff001fee70 = v10025;

    // 0x140c1dcc3: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v10066;

    // 0x140c1dcc7: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v10075;

    // 0x140c1dcce: mov eax, r15d
    *(bytes<0>*)<sym> = t742;

    // 0x140c1dcd3: movzx eax, al
    *(bytes<0>*)<sym> = t743;
    *(bytes<0>*)<sym> = t744;

    // 0x140c1dcd6: and eax, 1
    *(bytes<0>*)<sym> = t745;

    // 0x140c1dcd9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fee0f = t746;
    *(uint8_t*)0x7fff001fee0e = t747;
    *(uint8_t*)0x7fff001fee0d = t748;
    *(uint8_t*)0x7fff001fee0c = t749;
    *(uint8_t*)0x7fff001fee0b = t750;
    *(uint8_t*)0x7fff001fee0a = t751;
    *(uint8_t*)0x7fff001fee09 = t752;
    *(uint64_t*)0x7fff001fee08 = v10114;

    // 0x140c1dd2e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v10189;

    // 0x140c1dd3d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fee2f = t753;
    *(uint8_t*)0x7fff001fee2e = t754;
    *(uint8_t*)0x7fff001fee2d = t755;
    *(uint8_t*)0x7fff001fee2c = t756;
    *(uint8_t*)0x7fff001fee2b = t757;
    *(uint8_t*)0x7fff001fee2a = t758;
    *(uint8_t*)0x7fff001fee29 = t759;
    *(uint64_t*)0x7fff001fee28 = v10204;

    // 0x140c1dd5a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fee27 = t760;
    *(uint8_t*)0x7fff001fee26 = t761;
    *(uint8_t*)0x7fff001fee25 = t762;
    *(uint8_t*)0x7fff001fee24 = t763;
    *(uint8_t*)0x7fff001fee23 = t764;
    *(uint8_t*)0x7fff001fee22 = t765;
    *(uint8_t*)0x7fff001fee21 = t766;
    *(uint64_t*)0x7fff001fee20 = v10223;

    // 0x140c1dd6a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10242;

    // 0x140c1dd75: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001feee7 = t767;
    *(uint8_t*)0x7fff001feee6 = t768;
    *(uint8_t*)0x7fff001feee5 = t769;
    *(uint8_t*)0x7fff001feee4 = t770;
    *(uint8_t*)0x7fff001feee3 = t771;
    *(uint8_t*)0x7fff001feee2 = t772;
    *(uint8_t*)0x7fff001feee1 = t773;
    *(uint64_t*)0x7fff001feee0 = v10257;

    // 0x140c1dd7e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee97 = t774;
    *(uint8_t*)0x7fff001fee96 = t775;
    *(uint8_t*)0x7fff001fee95 = t776;
    *(uint8_t*)0x7fff001fee94 = t777;
    *(uint8_t*)0x7fff001fee93 = t778;
    *(uint8_t*)0x7fff001fee92 = t779;
    *(uint8_t*)0x7fff001fee91 = t780;
    *(uint64_t*)0x7fff001fee90 = v10270;

    // 0x140c1dd8a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fee4f = t781;
    *(uint8_t*)0x7fff001fee4e = t782;
    *(uint8_t*)0x7fff001fee4d = t783;
    *(uint8_t*)0x7fff001fee4c = t784;
    *(uint8_t*)0x7fff001fee4b = t785;
    *(uint8_t*)0x7fff001fee4a = t786;
    *(uint8_t*)0x7fff001fee49 = t787;
    *(uint64_t*)0x7fff001fee48 = v10283;

    // 0x140c1dd99: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v10296;

    // 0x140c1dda8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fee47 = t788;
    *(uint8_t*)0x7fff001fee46 = t789;
    *(uint8_t*)0x7fff001fee45 = t790;
    *(uint8_t*)0x7fff001fee44 = t791;
    *(uint8_t*)0x7fff001fee43 = t792;
    *(uint8_t*)0x7fff001fee42 = t793;
    *(uint8_t*)0x7fff001fee41 = t794;
    *(uint64_t*)0x7fff001fee40 = v10309;

    // 0x140c1ddb7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v10322;

    // 0x140c1ddc6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10335;

    // 0x140c1ddd5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10348;

    // 0x140c1ddea: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee9f = t795;
    *(uint8_t*)0x7fff001fee9e = t796;
    *(uint8_t*)0x7fff001fee9d = t797;
    *(uint8_t*)0x7fff001fee9c = t798;
    *(uint8_t*)0x7fff001fee9b = t799;
    *(uint8_t*)0x7fff001fee9a = t800;
    *(uint8_t*)0x7fff001fee99 = t801;
    *(uint64_t*)0x7fff001fee98 = v10363;

    // 0x140c1de2e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fee17 = t802;
    *(uint8_t*)0x7fff001fee16 = t803;
    *(uint8_t*)0x7fff001fee15 = t804;
    *(uint8_t*)0x7fff001fee14 = t805;
    *(uint8_t*)0x7fff001fee13 = t806;
    *(uint8_t*)0x7fff001fee12 = t807;
    *(uint8_t*)0x7fff001fee11 = t808;
    *(uint64_t*)0x7fff001fee10 = v10431;

    // 0x140c1de6d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fee57 = t809;
    *(uint8_t*)0x7fff001fee56 = t810;
    *(uint8_t*)0x7fff001fee55 = t811;
    *(uint8_t*)0x7fff001fee54 = t812;
    *(uint8_t*)0x7fff001fee53 = t813;
    *(uint8_t*)0x7fff001fee52 = t814;
    *(uint8_t*)0x7fff001fee51 = t815;
    *(uint64_t*)0x7fff001fee50 = v10495;

    // 0x140c1df5a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001feed7 = t816;
    *(uint8_t*)0x7fff001feed6 = t817;
    *(uint8_t*)0x7fff001feed5 = t818;
    *(uint8_t*)0x7fff001feed4 = t819;
    *(uint8_t*)0x7fff001feed3 = t820;
    *(uint8_t*)0x7fff001feed2 = t821;
    *(uint8_t*)0x7fff001feed1 = t822;
    *(uint64_t*)0x7fff001feed0 = v10761;

    // 0x140c1df80: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10812;

    // 0x140c1dfc5: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v10899;

    // 0x140c1e00f: cmp r13, rax
    *(bytes<0>*)<sym> = t823;

    // 0x140c1e015: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v11003;

    // 0x140c1e024: and eax, edx
    *(bytes<0>*)<sym> = t824;

    // 0x140c1e029: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001feeef = t825;
    *(uint8_t*)0x7fff001feeee = t826;
    *(uint8_t*)0x7fff001feeed = t827;
    *(uint8_t*)0x7fff001feeec = t828;
    *(uint8_t*)0x7fff001feeeb = t829;
    *(uint8_t*)0x7fff001feeea = t830;
    *(uint8_t*)0x7fff001feee9 = t831;
    *(uint64_t*)0x7fff001feee8 = v11021;

    // 0x140c1e11c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xee40939f9ecbd636;

    // 0x140c1e14e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v11367;

    // 0x140c1e198: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v11453;

    // 0x140c1e1d3: movzx eax, al
    *(bytes<0>*)<sym> = t832;
    *(bytes<0>*)<sym> = t833;

    // 0x140c1e1d6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001feedf = t834;
    *(uint8_t*)0x7fff001feede = t835;
    *(uint8_t*)0x7fff001feedd = t836;
    *(uint8_t*)0x7fff001feedc = t837;
    *(uint8_t*)0x7fff001feedb = t838;
    *(uint8_t*)0x7fff001feeda = t839;
    *(uint8_t*)0x7fff001feed9 = t840;
    *(uint64_t*)0x7fff001feed8 = v11537;

    // 0x140c1e297: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001feeff = t841;
    *(uint8_t*)0x7fff001feefe = t842;
    *(uint8_t*)0x7fff001feefd = t843;
    *(uint8_t*)0x7fff001feefc = t844;
    *(uint8_t*)0x7fff001feefb = t845;
    *(uint8_t*)0x7fff001feefa = t846;
    *(uint8_t*)0x7fff001feef9 = t847;
    *(uint64_t*)0x7fff001feef8 = v11762;

    // 0x140c1e2f3: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fef1f = t848;
    *(uint8_t*)0x7fff001fef1e = t849;
    *(uint8_t*)0x7fff001fef1d = t850;
    *(uint8_t*)0x7fff001fef1c = t851;
    *(uint8_t*)0x7fff001fef1b = t852;
    *(uint8_t*)0x7fff001fef1a = t853;
    *(uint8_t*)0x7fff001fef19 = t854;
    *(uint64_t*)0x7fff001fef18 = v11770;

    // 0x140c1e2f7: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fef27 = t855;
    *(uint8_t*)0x7fff001fef26 = t856;
    *(uint8_t*)0x7fff001fef25 = t857;
    *(uint8_t*)0x7fff001fef24 = t858;
    *(uint8_t*)0x7fff001fef23 = t859;
    *(uint8_t*)0x7fff001fef22 = t860;
    *(uint8_t*)0x7fff001fef21 = t861;
    *(uint64_t*)0x7fff001fef20 = v11874;

    // 0x140c1e300: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v11904;

    // 0x140c1e340: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fef6f = t862;
    *(uint8_t*)0x7fff001fef6e = t863;
    *(uint8_t*)0x7fff001fef6d = t864;
    *(uint8_t*)0x7fff001fef6c = t865;
    *(uint8_t*)0x7fff001fef6b = t866;
    *(uint8_t*)0x7fff001fef6a = t867;
    *(uint8_t*)0x7fff001fef69 = t868;
    *(uint64_t*)0x7fff001fef68 = v11989;

    // 0x140c1e397: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001fefa7 = t869;
    *(uint8_t*)0x7fff001fefa6 = t870;
    *(uint8_t*)0x7fff001fefa5 = t871;
    *(uint8_t*)0x7fff001fefa4 = t872;
    *(uint8_t*)0x7fff001fefa3 = t873;
    *(uint8_t*)0x7fff001fefa2 = t874;
    *(uint8_t*)0x7fff001fefa1 = t875;
    *(uint64_t*)0x7fff001fefa0 = v12076;

    // 0x140c1e3ea: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001ff007 = t876;
    *(uint8_t*)0x7fff001ff006 = t877;
    *(uint8_t*)0x7fff001ff005 = t878;
    *(uint8_t*)0x7fff001ff004 = t879;
    *(uint8_t*)0x7fff001ff003 = t880;
    *(uint8_t*)0x7fff001ff002 = t881;
    *(uint8_t*)0x7fff001ff001 = t882;
    *(uint64_t*)0x7fff001ff000 = v12171;

    // 0x140c1e499: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001ff00f = t883;
    *(uint8_t*)0x7fff001ff00e = t884;
    *(uint8_t*)0x7fff001ff00d = t885;
    *(uint8_t*)0x7fff001ff00c = t886;
    *(uint8_t*)0x7fff001ff00b = t887;
    *(uint8_t*)0x7fff001ff00a = t888;
    *(uint8_t*)0x7fff001ff009 = t889;
    *(uint64_t*)0x7fff001ff008 = v12360;

    // 0x140c1e4a8: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v12379;

    // 0x140c1e501: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001ff01f = t890;
    *(uint8_t*)0x7fff001ff01e = t891;
    *(uint8_t*)0x7fff001ff01d = t892;
    *(uint8_t*)0x7fff001ff01c = t893;
    *(uint8_t*)0x7fff001ff01b = t894;
    *(uint8_t*)0x7fff001ff01a = t895;
    *(uint8_t*)0x7fff001ff019 = t896;
    *(uint64_t*)0x7fff001ff018 = v12459;

    // 0x140c1e53f: mov qword ptr [r12 + 0x108], r14
    *(uint8_t*)0x7fff001ff027 = t897;
    *(uint8_t*)0x7fff001ff026 = t898;
    *(uint8_t*)0x7fff001ff025 = t899;
    *(uint8_t*)0x7fff001ff024 = t900;
    *(uint8_t*)0x7fff001ff023 = t901;
    *(uint8_t*)0x7fff001ff022 = t902;
    *(uint8_t*)0x7fff001ff021 = t903;
    *(uint64_t*)0x7fff001ff020 = v12546;

    // 0x140c1e54e: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v12565;

    // 0x140c1e596: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001ff06f = t904;
    *(uint8_t*)0x7fff001ff06e = t905;
    *(uint8_t*)0x7fff001ff06d = t906;
    *(uint8_t*)0x7fff001ff06c = t907;
    *(uint8_t*)0x7fff001ff06b = t908;
    *(uint8_t*)0x7fff001ff06a = t909;
    *(uint8_t*)0x7fff001ff069 = t910;
    *(uint64_t*)0x7fff001ff068 = v12650;

    // 0x140c1e628: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff0b7 = t911;
    *(uint8_t*)0x7fff001ff0b6 = t912;
    *(uint8_t*)0x7fff001ff0b5 = t913;
    *(uint8_t*)0x7fff001ff0b4 = t914;
    *(uint8_t*)0x7fff001ff0b3 = t915;
    *(uint8_t*)0x7fff001ff0b2 = t916;
    *(uint8_t*)0x7fff001ff0b1 = t917;
    *(uint64_t*)0x7fff001ff0b0 = v12819;

    // 0x14040f07f: call 0x14038d18e
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x1;
    *(uint8_t*)0x7fff001fef13 = 0x40;
    *(uint8_t*)0x7fff001fef12 = 0x40;
    *(uint8_t*)0x7fff001fef11 = 0xf0;
    *(uint64_t*)0x7fff001fef10 = 0x14040f084;
```
