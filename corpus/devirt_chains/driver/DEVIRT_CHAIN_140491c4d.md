# Devirtualized pseudocode — chain driver_140491c4d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140491c4d` |
| seed | `0x62e1291865fb705c` |
| insns_emulated | `2750` |
| expected_insns | `2605` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2393 |
| raw mem_writes | 2916 |
| stmts after lifting | 5309 |
| constant-only writes before fold | 3135 |
| constant-only writes after fold  | 3135 |
| byte-stores coalesced | 301 |
| stmts killed by DCE | 2328 |
| CSE duplicate RHS avoided | 88 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3913 ^ v3328)
    t2 = (v4022 ^ v3328)
    t3 = (v4030 - v3248)
    t4 = (v4159 ^ v3328)
    t5 = (v4179 - v4186)
    t6 = (v4296 ^ v3328)
    t7 = (v4316 - v4323)
    t8 = (v4449 - v4451)
    t9 = (v4561 ^ v3328)
   t10 = (v4581 - v4588)
   t11 = zext<?>(v4689)
   t12 = zext<?>(v4707)
   t13 = zext<?>(v4768)
   t14 = zext<?>(v4786)
   t15 = zext<?>(v4849)
   t16 = zext<?>(v4867)
   t17 = (v5010 - v5003)
   t18 = (v5020 + v5012)
   t19 = (v6638 >> 0x2)
   t20 = zext<?>(v6647)
   t21 = (v6630 * v6648)
   t22 = zext<?>(v6676)
   t23 = zext<?>(v6713)
   t24 = zext<?>(v6729)
   t25 = zext<?>(v6737)
   t26 = zext<?>(v6747)
   t27 = zext<?>(v6757)
   t28 = zext<?>(v6765)
   t29 = zext<?>(v6776)
   t30 = zext<?>(v6779)
   t31 = zext<?>(v6787)
   t32 = zext<?>(v6818)
   t33 = zext<?>(v6821)
   t34 = zext<?>(v6845)
   t35 = zext<?>(v6848)
   t36 = zext<?>(v6894)
   t37 = concat(extract<63:16>(v6897), extract<15:0>(v6821))
   t38 = zext<?>(v6907)
   t39 = zext<?>(v6916)
   t40 = zext<?>(v6924)
   t41 = zext<?>(v6927)
   t42 = zext<?>(v6937)
   t43 = concat(extract<63:16>(v6928), (extract<15:0>(v6927) + zext<?>(v6947)))
   t44 = concat(extract<63:16>(v6908), (extract<15:0>(v6821) + zext<?>(v6965)))
   t45 = zext<?>(v6979)
   t46 = zext<?>(v6988)
   t47 = zext<?>(v6996)
   t48 = zext<?>(v6999)
   t49 = (v7203 - v7196)
   t50 = (v7213 + v7205)
   t51 = zext<?>(v7604)
   t52 = zext<?>(v7821)
   t53 = zext<?>(v7829)
   t54 = zext<?>(v7840)
   t55 = zext<?>(v7851)
   t56 = zext<?>(v8036)
   t57 = zext<?>(v8063)
   t58 = zext<?>(v8082)
   t59 = zext<?>(v8097)
   t60 = zext<?>(v8639)
   t61 = concat(0x0, (((~(v8644) & ~(v8648)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v9085)
   t63 = zext<?>(v9088)
   t64 = concat(extract<63:16>(v9105), (extract<15:0>(v9088) + zext<?>(v9117)))
   t65 = zext<?>(v9133)
   t66 = concat(extract<63:16>(v9134), (extract<15:0>(v9088) + zext<?>(v9117)))
   t67 = zext<?>(v9238)
   t68 = zext<?>(v9281)
   t69 = zext<?>(v9289)
   t70 = zext<?>(v9299)
   t71 = zext<?>(v9312)
   t72 = zext<?>(v9322)
   t73 = concat(0x0, (((~(v9341) & ~(v9345)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v9361)
   t75 = concat(extract<63:16>(v9300), ((extract<15:0>(v9088) + zext<?>(v9117)) + zext<?>(v9355)))
   t76 = zext<?>(v9372)
   t77 = zext<?>(v9381)
   t78 = zext<?>(v9389)
   t79 = zext<?>(v9392)
   t80 = (v9826 - v9818)
   t81 = zext<?>(v9842)
   t82 = zext<?>(v9847)
   t83 = zext<?>(v9857)
   t84 = zext<?>(v9860)
   t85 = zext<?>(v9868)
   t86 = zext<?>(v9871)
   t87 = zext<?>(v9880)
   t88 = (v9888 >> 0x1a)
   t89 = zext<?>(v9899)
   t90 = zext<?>(v9902)
   t91 = (v9910 >> 0x1a)
   t92 = concat(0x0, (((~(v9928) & ~(v9932)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v9936)
   t94 = zext<?>(v9945)
   t95 = zext<?>(v9948)
   t96 = zext<?>(v9964)
   t97 = zext<?>(v9973)
   t98 = (v9965 << 0x1a)
   t99 = (v9881 | v9981)
  t100 = (v9855 >> 0x34)
  t101 = (v9890 >> 0x34)
  t102 = concat(extract<63:16>(v10002), ((extract<15:0>(v10002) + extract<15:0>(v9995)) + zext<?>(v10011)))
  t103 = concat(0x0, (((~(v10045) & ~(v10049)) == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, ((v10071 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v10075)
  t106 = zext<?>(v10083)
  t107 = zext<?>(v10091)
  t108 = (v9988 & v10100)
  t109 = (v10092 << 0x34)
  t110 = (v10102 | v10109)
  t111 = (v10116 - v9818)
  t112 = (v11611 ^ v11607)
  t113 = (v11613 * v11607)
  t114 = (v11624 >> 0x3c)
  t115 = (v11650 >> 0x3e)
  t116 = zext<?>(v11661)
  t117 = (v11654 >> (zext<64>(extract<7:0>(v11626)) & 0x3f))
  t118 = (v11664 ^ v11620)
  t119 = (v11671 * v11607)
  t120 = (v11684 ^ v11682)
  t121 = (v11686 * v11682)
  t122 = (v11697 >> 0x3c)
  t123 = (v11706 >> 0x3e)
  t124 = zext<?>(v11717)
  t125 = (v11710 >> (zext<64>(extract<7:0>(v11699)) & 0x3f))
  t126 = (v11720 ^ v11693)
  t127 = (v11727 * v11682)
  t128 = (v11678 ^ v11734)
  t129 = (v11745 ^ v11738)
  t130 = (v11756 ^ v11754)
  t131 = (v11760 * v11754)
  t132 = (v11771 >> 0x3c)
  t133 = (v11780 >> 0x3e)
  t134 = zext<?>(v11791)
  t135 = (v11784 >> (zext<64>(extract<7:0>(v11773)) & 0x3f))
  t136 = (v11794 ^ v11767)
  t137 = (v11801 * v11754)
  t138 = (v11808 ^ v11734)
  t139 = (v11819 ^ v11812)
  t140 = (v11821 | v11747)
  t141 = concat(0x4c597e36571aa9, ((v11888 == 1) ? 0x1 : 0x0))
  t142 = (v11901 ^ v11899)
  t143 = (v11903 * v11899)
  t144 = (v11914 >> 0x3c)
  t145 = (v11923 >> 0x3e)
  t146 = zext<?>(v11934)
  t147 = (v11927 >> (zext<64>(extract<7:0>(v11916)) & 0x3f))
  t148 = (v11937 ^ v11910)
  t149 = (v11944 * v11899)
  t150 = (v11951 ^ v11734)
  t151 = concat(0x0, ((v11970 == 1) ? 0x1 : 0x0))
  t152 = (v11998 ^ v11996)
  t153 = (v12000 * v11996)
  t154 = (v12011 >> 0x3c)
  t155 = (v12020 >> 0x3e)
  t156 = zext<?>(v12031)
  t157 = (v12024 >> (zext<64>(extract<7:0>(v12013)) & 0x3f))
  t158 = (v12034 ^ v12007)
  t159 = (v12041 * v11996)
  t160 = (v12048 ^ v11734)
  t161 = (v12070 - v11854)
  t162 = (v12118 ^ v12114)
  t163 = (v12120 * v12114)
  t164 = (v12131 >> 0x3c)
  t165 = (v12159 >> 0x28)
  t166 = zext<?>(v12170)
  t167 = (v12163 >> (zext<64>(extract<7:0>(v12133)) & 0x3f))
  t168 = (v12180 + v12093)
  t169 = (v12192 ^ v12190)
  t170 = (v12196 * v12190)
  t171 = (v12207 >> 0x3c)
  t172 = (v12216 >> 0x28)
  t173 = zext<?>(v12227)
  t174 = (v12220 >> (zext<64>(extract<7:0>(v12209)) & 0x3f))
  t175 = (v12173 ^ v12127)
  t176 = (v12237 * v12114)
  t177 = (v12230 ^ v12203)
  t178 = (v12248 * v12190)
  t179 = (v12244 ^ v12255)
  t180 = concat(0x4c597e36571aa9, ((v12326 == 1) ? 0x1 : 0x0))
  t181 = (v12336 ^ v12334)
  t182 = (v12340 * v12334)
  t183 = (v12351 >> 0x3c)
  t184 = (v12360 >> 0x28)
  t185 = zext<?>(v12371)
  t186 = (v12364 >> (zext<64>(extract<7:0>(v12353)) & 0x3f))
  t187 = (v12374 ^ v12347)
  t188 = (v12404 * v12334)
  t189 = (v12411 ^ v12255)
  t190 = concat(0x0, ((v12437 == 1) ? 0x1 : 0x0))
  t191 = (v12454 ^ v12452)
  t192 = (v12456 * v12452)
  t193 = (v12467 >> 0x3c)
  t194 = (v12476 >> 0x28)
  t195 = zext<?>(v12487)
  t196 = (v12480 >> (zext<64>(extract<7:0>(v12469)) & 0x3f))
  t197 = (v12490 ^ v12463)
  t198 = (v12520 * v12452)
  t199 = concat(0x4c597e36571aa9, (((v12326 == 1) ? 0x1 : 0x0) & ((v12437 == 1) ? 0x1 : 0x0)))
  t200 = (v12527 ^ v12255)
  t201 = concat(0x0, ((v12567 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v12571)
  t203 = (v12583 ^ v12581)
  t204 = (v12585 * v12581)
  t205 = (v12596 >> 0x3c)
  t206 = (v12605 >> 0x28)
  t207 = zext<?>(v12616)
  t208 = (v12609 >> (zext<64>(extract<7:0>(v12598)) & 0x3f))
  t209 = (v12619 ^ v12592)
  t210 = (v12626 * v12581)
  t211 = (v12633 ^ v12255)
  t212 = (v12655 - v11854)
  t213 = (v12689 + v12681)
  t214 = zext<?>(v13091)
  t215 = (v13148 & v13171)
  t216 = (v13479 & v13481)
  t217 = zext<?>(v13500)
  t218 = zext<?>(v13572)
  t219 = zext<?>(v13581)
  t220 = (v13582 << 0x23)
  t221 = (v13601 | v13483)
  t222 = (v13615 * v13608)
  t223 = (v13621 * v13608)
  t224 = (v13623 + v13627)
  t225 = (v13617 + v13663)
  t226 = (v13629 - v13663)
  t227 = (v13623 + v13683)
  t228 = (v13710 - v13659)
  t229 = zext<?>(v13836)
  t230 = extract<63:0>(v4867)
  t231 = -(v13839)
  t232 = extract<63:0>(v13836)
  t233 = -((v13851 + zext<?>(v13845)))
  t234 = zext<?>(v13863)
  t235 = concat(extract<63:8>(v13864), (((v12567 == 1) ? 0x1 : 0x0) & ((v12326 == 1) ? 0x1 : 0x0)))
  t236 = concat(extract<63:8>(v13864), 0x0)
  t237 = (v13922 + v13839)
  t238 = ((v13916 + v13851) + zext<?>(v13928))
  t239 = (v13978 + v13974)
  t240 = (v13974 + v3118)
  t241 = (v14002 + v14026)
  t242 = (v14018 - v14026)
  t243 = (v14131 * v14133)
  t244 = (v14133 * v14139)
  t245 = extract<127:64>((zext<?>(v14133) * 0x7b9af528b34fbcff))
  t246 = (v14150 + v14135)
  t247 = (v14162 * v14160)
  t248 = extract<127:64>((zext<?>(v14162) * 0x84650ad74cb04301))
  t249 = (v14169 * v14141)
  t250 = (v14165 + v14171)
  t251 = (v14175 + zext<?>(v14185))
  t252 = (v14226 + v14148)
  t253 = ((v14222 + v14152) + zext<?>(v14232))
  t254 = (v14270 - v14268)
  t255 = (v14325 + v14268)
  t256 = (v14359 - v14352)
  t257 = (v14369 + v14361)
  t258 = (v14401 + v14395)
  t259 = zext<?>(v14428)
  t260 = extract<63:0>(v4707)
  t261 = -(v14431)
  t262 = extract<63:0>(v14428)
  t263 = -((v14443 + zext<?>(v14437)))
  t264 = (v14459 + v14431)
  t265 = ((v14455 + v14443) + zext<?>(v14465))
  t266 = (v14558 * v14560)
  t267 = (v14560 * v14566)
  t268 = extract<127:64>((zext<?>(v14560) * 0xeb8d86bf73f9a2af))
  t269 = (v14577 + v14562)
  t270 = (v14589 * v14587)
  t271 = extract<127:64>((zext<?>(v14589) * 0x147279408c065d51))
  t272 = (v14600 * v14568)
  t273 = (v14598 + v14602)
  t274 = (v14606 + zext<?>(v14616))
  t275 = (v14634 + v14575)
  t276 = ((v14630 + v14579) + zext<?>(v14640))
  t277 = zext<?>(v14805)
  t278 = zext<?>(v14813)
  t279 = (v14795 + v14822)
  t280 = (v14824 - v14814)
  t281 = (v14826 & v14836)
  t282 = concat(0x0, ((v14854 == 1) ? 0x1 : 0x0))
  t283 = (v14828 & v14836)
  t284 = concat(0x0, (((~(v14878) & ~(v14882)) == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v14894)
  t286 = zext<?>(v14911)
  t287 = (v14912 << 0x23)
  t288 = (v14920 | v14862)
  t289 = (v14934 * v14927)
  t290 = (v14940 * v14927)
  t291 = (v14942 + v14962)
  t292 = (v14936 + v14966)
  t293 = (v14942 + v3343)
  t294 = (v14978 - v14966)
  t295 = (v14964 - v14966)
  t296 = (v15034 * v15036)
  t297 = (v15036 * v15042)
  t298 = extract<127:64>((zext<?>(v15036) * 0xcede7f5d40e31bf))
  t299 = (v15053 + v15038)
  t300 = (v15065 * v15063)
  t301 = extract<127:64>((zext<?>(v15065) * 0xf312180a2bf1ce41))
  t302 = (v15074 * v15044)
  t303 = (v15068 + v15076)
  t304 = (v15080 + zext<?>(v15090))
  t305 = (v15131 + v15051)
  t306 = ((v15127 + v15055) + zext<?>(v15137))
  t307 = zext<?>(v15649)
  t308 = extract<63:0>(v4786)
  t309 = -(v15652)
  t310 = extract<63:0>(v15649)
  t311 = -((v15664 + zext<?>(v15658)))
  t312 = (v15680 + v15652)
  t313 = ((v15676 + v15664) + zext<?>(v15686))
  t314 = (v15722 - v15724)
  t315 = (v15740 - v15724)
  t316 = (v15724 + v15736)
  t317 = (v15742 - v15736)
  t318 = (v15726 - v15736)
  t319 = (v15833 >> 0x1e)
  t320 = (v15853 * v15835)
  t321 = (v15859 * v15835)
  t322 = (v15865 * v10116)
  t323 = (v15831 + v15861)
  t324 = (v15867 + v15861)
  t325 = (v15855 + v15910)
  t326 = (v15879 - v15910)
  t327 = (v15871 - v15910)
  t328 = zext<?>(v15978)
  t329 = zext<?>(v15986)
  t330 = (v15974 + v15995)
  t331 = (v15997 - v15987)
  t332 = (v16005 & v16015)
  t333 = concat(0x0, ((v16033 == 1) ? 0x1 : 0x0))
  t334 = (v16007 & v16015)
  t335 = zext<?>(v16056)
  t336 = zext<?>(v16076)
  t337 = (v16077 << 0x23)
  t338 = (v16085 | v16041)
  t339 = (v16099 * v16092)
  t340 = (v16105 * v16092)
  t341 = (v16128 + v16107)
  t342 = (v16120 + v16107)
  t343 = (v16162 + v16154)
  t344 = (v16172 + v16190)
  t345 = (v16182 - v16190)
  t346 = (v16400 + v16392)
  t347 = (v16466 + v16464)
  t348 = zext<?>(v16773)
  t349 = zext<?>(v16778)
  t350 = zext<?>(v16787)
  t351 = zext<?>(v16796)
  t352 = zext<?>(v16813)
  t353 = zext<?>(v16822)
  t354 = (v17048 * v17046)
  t355 = (v17054 >> 0x20)
  t356 = (v17063 >> 0x3c)
  t357 = (v17056 >> (zext<64>(extract<7:0>(v17065)) & 0x3f))
  t358 = (v17072 ^ v17050)
  t359 = (v17081 * v17046)
  t360 = (v17088 ^ v17044)
  t361 = (v17099 * v17092)
  t362 = (v17105 ^ v17101)
  t363 = concat(extract<63:8>(v17107), 0x0)
  t364 = concat(extract<63:8>(v17107), 0x8)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2058)
  t387 = extract<55:48>(v2058)
  t388 = extract<47:40>(v2058)
  t389 = extract<39:32>(v2058)
  t390 = extract<31:24>(v2058)
  t391 = extract<23:16>(v2058)
  t392 = extract<15:8>(v2058)
  t393 = extract<63:56>(v2056)
  t394 = extract<55:48>(v2056)
  t395 = extract<47:40>(v2056)
  t396 = extract<39:32>(v2056)
  t397 = extract<31:24>(v2056)
  t398 = extract<23:16>(v2056)
  t399 = extract<15:8>(v2056)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v2403)
  t429 = extract<55:48>(v2403)
  t430 = extract<47:40>(v2403)
  t431 = extract<39:32>(v2403)
  t432 = extract<31:24>(v2403)
  t433 = extract<23:16>(v2403)
  t434 = extract<15:8>(v2403)
  t435 = extract<63:56>(v2059)
  t436 = extract<55:48>(v2059)
  t437 = extract<47:40>(v2059)
  t438 = extract<39:32>(v2059)
  t439 = extract<31:24>(v2059)
  t440 = extract<23:16>(v2059)
  t441 = extract<15:8>(v2059)
  t442 = extract<63:56>(v2049)
  t443 = extract<55:48>(v2049)
  t444 = extract<47:40>(v2049)
  t445 = extract<39:32>(v2049)
  t446 = extract<31:24>(v2049)
  t447 = extract<23:16>(v2049)
  t448 = extract<15:8>(v2049)
  t449 = extract<63:56>(v2971)
  t450 = extract<55:48>(v2971)
  t451 = extract<47:40>(v2971)
  t452 = extract<39:32>(v2971)
  t453 = extract<31:24>(v2971)
  t454 = extract<23:16>(v2971)
  t455 = extract<15:8>(v2971)
  t456 = extract<63:56>(v3038)
  t457 = extract<55:48>(v3038)
  t458 = extract<47:40>(v3038)
  t459 = extract<39:32>(v3038)
  t460 = extract<31:24>(v3038)
  t461 = extract<23:16>(v3038)
  t462 = extract<15:8>(v3038)
  t463 = extract<63:56>(v3079)
  t464 = extract<55:48>(v3079)
  t465 = extract<47:40>(v3079)
  t466 = extract<39:32>(v3079)
  t467 = extract<31:24>(v3079)
  t468 = extract<23:16>(v3079)
  t469 = extract<15:8>(v3079)
  t470 = extract<63:56>(v3118)
  t471 = extract<55:48>(v3118)
  t472 = extract<47:40>(v3118)
  t473 = extract<39:32>(v3118)
  t474 = extract<31:24>(v3118)
  t475 = extract<23:16>(v3118)
  t476 = extract<15:8>(v3118)
  t477 = extract<63:56>(v3209)
  t478 = extract<55:48>(v3209)
  t479 = extract<47:40>(v3209)
  t480 = extract<39:32>(v3209)
  t481 = extract<31:24>(v3209)
  t482 = extract<23:16>(v3209)
  t483 = extract<15:8>(v3209)
  t484 = extract<63:56>(v3235)
  t485 = extract<55:48>(v3235)
  t486 = extract<47:40>(v3235)
  t487 = extract<39:32>(v3235)
  t488 = extract<31:24>(v3235)
  t489 = extract<23:16>(v3235)
  t490 = extract<15:8>(v3235)
  t491 = extract<63:56>(v3276)
  t492 = extract<55:48>(v3276)
  t493 = extract<47:40>(v3276)
  t494 = extract<39:32>(v3276)
  t495 = extract<31:24>(v3276)
  t496 = extract<23:16>(v3276)
  t497 = extract<15:8>(v3276)
  t498 = extract<63:56>(v3330)
  t499 = extract<55:48>(v3330)
  t500 = extract<47:40>(v3330)
  t501 = extract<39:32>(v3330)
  t502 = extract<31:24>(v3330)
  t503 = extract<23:16>(v3330)
  t504 = extract<15:8>(v3330)
  t505 = extract<63:56>(v3343)
  t506 = extract<55:48>(v3343)
  t507 = extract<47:40>(v3343)
  t508 = extract<39:32>(v3343)
  t509 = extract<31:24>(v3343)
  t510 = extract<23:16>(v3343)
  t511 = extract<15:8>(v3343)
  t512 = extract<63:56>(v3925)
  t513 = extract<55:48>(v3925)
  t514 = extract<47:40>(v3925)
  t515 = extract<39:32>(v3925)
  t516 = extract<31:24>(v3925)
  t517 = extract<23:16>(v3925)
  t518 = extract<15:8>(v3925)
  t519 = extract<63:56>(v4049)
  t520 = extract<55:48>(v4049)
  t521 = extract<47:40>(v4049)
  t522 = extract<39:32>(v4049)
  t523 = extract<31:24>(v4049)
  t524 = extract<23:16>(v4049)
  t525 = extract<15:8>(v4049)
  t526 = extract<63:56>(v4200)
  t527 = extract<55:48>(v4200)
  t528 = extract<47:40>(v4200)
  t529 = extract<39:32>(v4200)
  t530 = extract<31:24>(v4200)
  t531 = extract<23:16>(v4200)
  t532 = extract<15:8>(v4200)
  t533 = extract<63:56>(v4337)
  t534 = extract<55:48>(v4337)
  t535 = extract<47:40>(v4337)
  t536 = extract<39:32>(v4337)
  t537 = extract<31:24>(v4337)
  t538 = extract<23:16>(v4337)
  t539 = extract<15:8>(v4337)
  t540 = extract<63:56>(v3328)
  t541 = extract<55:48>(v3328)
  t542 = extract<47:40>(v3328)
  t543 = extract<39:32>(v3328)
  t544 = extract<31:24>(v3328)
  t545 = extract<23:16>(v3328)
  t546 = extract<15:8>(v3328)
  t547 = extract<63:56>(v4602)
  t548 = extract<55:48>(v4602)
  t549 = extract<47:40>(v4602)
  t550 = extract<39:32>(v4602)
  t551 = extract<31:24>(v4602)
  t552 = extract<23:16>(v4602)
  t553 = extract<15:8>(v4602)
  t554 = extract<31:0>(v4602)
  t555 = extract<63:56>(v4690)
  t556 = extract<55:48>(v4690)
  t557 = extract<47:40>(v4690)
  t558 = extract<39:32>(v4690)
  t559 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v4611, v4612, v4613, v4614, v4615, v4616, v4617, v4618)
  t560 = extract<63:56>(v4769)
  t561 = extract<55:48>(v4769)
  t562 = extract<47:40>(v4769)
  t563 = extract<39:32>(v4769)
  t564 = extract<63:56>(v4850)
  t565 = extract<55:48>(v4850)
  t566 = extract<47:40>(v4850)
  t567 = extract<39:32>(v4850)
  t568 = extract<31:0>(v6640)
  t569 = extract<31:0>(v6650)
  t570 = extract<63:56>(v6650)
  t571 = extract<55:48>(v6650)
  t572 = extract<47:40>(v6650)
  t573 = extract<39:32>(v6650)
  t574 = extract<31:24>(v6650)
  t575 = extract<23:16>(v6650)
  t576 = extract<15:8>(v6650)
  t577 = (v6713 & 0x1ffff)
  t578 = (v6676 & 0x1ffff)
  t579 = (v6676 & 0x47d1)
  t580 = (v6757 + v6757)
  t581 = extract<31:0>((v6691 + v6774))
  t582 = (v6776 & 0x1ffff)
  t583 = -(v6765)
  t584 = (v6818 >> 0x11)
  t585 = (v6845 >> 0x10)
  t586 = extract<31:24>(v6848)
  t587 = extract<23:16>(v6848)
  t588 = extract<15:8>(v6848)
  t589 = extract<7:0>(v6848)
  t590 = extract<31:0>((0x147d1 + (v6691 + v6788)))
  t591 = extract<31:0>(v6899)
  t592 = (v6747 >> 0x10)
  t593 = extract<31:0>((v6917 + (v6908 * 0x2)))
  t594 = (v6924 & 0x77af)
  t595 = (v6894 & 0x1ffff)
  t596 = (v6779 - v6937)
  t597 = (v6779 - 0x147d1)
  t598 = (extract<31:0>(v6971) - extract<31:0>(v6953))
  t599 = (v6979 << 0x11)
  t600 = extract<31:0>((v6989 + v6938))
  t601 = (v6996 + 0x77ae0000)
  t602 = extract<31:24>(v6999)
  t603 = extract<23:16>(v6999)
  t604 = extract<15:8>(v6999)
  t605 = extract<31:0>(v7602)
  t606 = extract<31:24>(v7602)
  t607 = extract<23:16>(v7602)
  t608 = extract<15:8>(v7602)
  t609 = (v7604 & 0x4ebd)
  t610 = (v7821 + v7821)
  t611 = (v7604 + 0x4ebd)
  t612 = (v7840 - v7829)
  t613 = extract<63:56>(v7852)
  t614 = extract<55:48>(v7852)
  t615 = extract<47:40>(v7852)
  t616 = extract<39:32>(v7852)
  t617 = extract<31:24>(v7851)
  t618 = extract<23:16>(v7851)
  t619 = extract<15:8>(v7851)
  t620 = (v7604 & 0x1ffff)
  t621 = extract<31:24>(v8036)
  t622 = extract<23:16>(v8036)
  t623 = extract<15:8>(v8036)
  t624 = extract<31:24>((v7604 & 0x1ffff))
  t625 = extract<23:16>((v7604 & 0x1ffff))
  t626 = extract<15:8>((v7604 & 0x1ffff))
  t627 = extract<63:56>(v8064)
  t628 = extract<55:48>(v8064)
  t629 = extract<47:40>(v8064)
  t630 = extract<39:32>(v8064)
  t631 = extract<31:24>(v8063)
  t632 = extract<23:16>(v8063)
  t633 = extract<15:8>(v8063)
  t634 = extract<31:24>(v8082)
  t635 = extract<23:16>(v8082)
  t636 = extract<15:8>(v8082)
  t637 = (v7840 & 0x1ffff)
  t638 = extract<31:24>(v8097)
  t639 = extract<23:16>(v8097)
  t640 = extract<15:8>(v8097)
  t641 = extract<7:0>(v8097)
  t642 = -(v8639)
  t643 = extract<31:0>(v8650)
  t644 = (v6821 + v9085)
  t645 = extract<31:0>(v9123)
  t646 = (v8063 >> 0x10)
  t647 = extract<31:0>((v9282 + (v9271 * 0x2)))
  t648 = extract<31:0>(v9150)
  t649 = (v7851 & 0x1ffff)
  t650 = (v9299 & 0x3928)
  t651 = (v9312 - v8097)
  t652 = (v8097 - 0x4ebd)
  t653 = extract<31:0>((v9349 + (v9323 * 0x2)))
  t654 = (extract<31:0>(v9364) - v9361)
  t655 = (v9372 << 0x11)
  t656 = extract<31:0>((v9382 + v9347))
  t657 = (v9389 + 0x72500000)
  t658 = extract<31:24>(v9392)
  t659 = extract<23:16>(v9392)
  t660 = extract<15:8>(v9392)
  t661 = extract<31:0>(v9840)
  t662 = (v9842 & 0x3ffffff)
  t663 = extract<31:0>((v9855 + v9840))
  t664 = (v9857 & 0x3ffffff)
  t665 = extract<31:0>((v9840 + v9855))
  t666 = (v9868 + 0x18)
  t667 = (v9871 & 0x3ffffff)
  t668 = extract<31:0>(v9892)
  t669 = (v9899 & 0x3ffffff)
  t670 = (v9847 - v9860)
  t671 = (extract<31:0>(v9912) + extract<31:0>(v9934))
  t672 = extract<31:0>((v9937 + v9892))
  t673 = (v9945 & 0x3ffffff)
  t674 = (v9880 - v9860)
  t675 = ((extract<31:0>(v9892) + v9936) + zext<?>(v9958))
  t676 = (0x3ffffff & v9964)
  t677 = (v9973 - v9948)
  t678 = (v9902 - v9948)
  t679 = (v9936 & 0x3ffffff)
  t680 = (extract<31:0>(v10073) & extract<31:0>(v9934))
  t681 = (v10075 | extract<31:0>(v10057))
  t682 = (v10083 + extract<31:0>(v10017))
  t683 = extract<63:56>(v10116)
  t684 = extract<55:48>(v10116)
  t685 = extract<47:40>(v10116)
  t686 = extract<39:32>(v10116)
  t687 = extract<31:24>(v10116)
  t688 = extract<23:16>(v10116)
  t689 = extract<15:8>(v10116)
  t690 = extract<31:0>(v11626)
  t691 = extract<31:0>(v11699)
  t692 = extract<31:0>(v11773)
  t693 = extract<31:0>(v11916)
  t694 = (v11955 - v11962)
  t695 = extract<31:0>(v12013)
  t696 = extract<63:56>(v12052)
  t697 = extract<55:48>(v12052)
  t698 = extract<47:40>(v12052)
  t699 = extract<39:32>(v12052)
  t700 = extract<31:24>(v12052)
  t701 = extract<23:16>(v12052)
  t702 = extract<15:8>(v12052)
  t703 = extract<31:0>(v12133)
  t704 = extract<31:0>(v12209)
  t705 = (v12311 - v12318)
  t706 = ((v12326 == 1) ? 0x1 : 0x0)
  t707 = extract<31:0>(v12353)
  t708 = (v12415 - v12422)
  t709 = extract<31:0>(v12469)
  t710 = (v12545 - v12552)
  t711 = extract<31:0>(v12569)
  t712 = ((v12567 == 1) ? 0x1 : 0x0)
  t713 = extract<31:0>(v12598)
  t714 = extract<63:56>(v12637)
  t715 = extract<55:48>(v12637)
  t716 = extract<47:40>(v12637)
  t717 = extract<39:32>(v12637)
  t718 = extract<31:24>(v12637)
  t719 = extract<23:16>(v12637)
  t720 = extract<15:8>(v12637)
  t721 = extract<31:0>(v13089)
  t722 = extract<63:56>(v13092)
  t723 = extract<55:48>(v13092)
  t724 = extract<47:40>(v13092)
  t725 = extract<39:32>(v13092)
  t726 = extract<31:24>(v13089)
  t727 = extract<23:16>(v13089)
  t728 = extract<15:8>(v13089)
  t729 = extract<63:56>(v13150)
  t730 = extract<55:48>(v13150)
  t731 = extract<47:40>(v13150)
  t732 = extract<39:32>(v13150)
  t733 = extract<63:56>(v13264)
  t734 = extract<55:48>(v13264)
  t735 = extract<47:40>(v13264)
  t736 = extract<39:32>(v13264)
  t737 = extract<31:24>(v13264)
  t738 = extract<23:16>(v13264)
  t739 = extract<15:8>(v13264)
  t740 = (v13490 - v13483)
  t741 = zext<?>(v13494)
  t742 = (v13490 - v13092)
  t743 = zext<?>(v13566)
  t744 = (v13572 - v13500)
  t745 = extract<63:56>(v13582)
  t746 = extract<55:48>(v13582)
  t747 = extract<47:40>(v13582)
  t748 = extract<39:32>(v13582)
  t749 = extract<31:24>(v13581)
  t750 = extract<23:16>(v13581)
  t751 = extract<15:8>(v13581)
  t752 = extract<63:56>(v13817)
  t753 = extract<55:48>(v13817)
  t754 = extract<47:40>(v13817)
  t755 = extract<39:32>(v13817)
  t756 = extract<31:24>(v13817)
  t757 = extract<23:16>(v13817)
  t758 = extract<15:8>(v13817)
  t759 = concat(extract<31:0>((v4867 >> 0x60)), extract<31:0>((v4867 >> 0x40)), extract<31:0>((v4867 >> 0x60)), extract<31:0>((v4867 >> 0x40)))
  t760 = extract<63:56>(v13926)
  t761 = extract<55:48>(v13926)
  t762 = extract<47:40>(v13926)
  t763 = extract<39:32>(v13926)
  t764 = extract<31:24>(v13926)
  t765 = extract<23:16>(v13926)
  t766 = extract<15:8>(v13926)
  t767 = extract<63:56>(v13945)
  t768 = extract<55:48>(v13945)
  t769 = extract<47:40>(v13945)
  t770 = extract<39:32>(v13945)
  t771 = extract<31:24>(v13945)
  t772 = extract<23:16>(v13945)
  t773 = extract<15:8>(v13945)
  t774 = extract<63:56>(v14112)
  t775 = extract<55:48>(v14112)
  t776 = extract<47:40>(v14112)
  t777 = extract<39:32>(v14112)
  t778 = extract<31:24>(v14112)
  t779 = extract<23:16>(v14112)
  t780 = extract<15:8>(v14112)
  t781 = extract<63:56>(v14230)
  t782 = extract<55:48>(v14230)
  t783 = extract<47:40>(v14230)
  t784 = extract<39:32>(v14230)
  t785 = extract<31:24>(v14230)
  t786 = extract<23:16>(v14230)
  t787 = extract<15:8>(v14230)
  t788 = extract<63:56>(v14249)
  t789 = extract<55:48>(v14249)
  t790 = extract<47:40>(v14249)
  t791 = extract<39:32>(v14249)
  t792 = extract<31:24>(v14249)
  t793 = extract<23:16>(v14249)
  t794 = extract<15:8>(v14249)
  t795 = extract<63:56>(v14329)
  t796 = extract<55:48>(v14329)
  t797 = extract<47:40>(v14329)
  t798 = extract<39:32>(v14329)
  t799 = extract<31:24>(v14329)
  t800 = extract<23:16>(v14329)
  t801 = extract<15:8>(v14329)
  t802 = extract<63:56>(v14409)
  t803 = extract<55:48>(v14409)
  t804 = extract<47:40>(v14409)
  t805 = extract<39:32>(v14409)
  t806 = extract<31:24>(v14409)
  t807 = extract<23:16>(v14409)
  t808 = extract<15:8>(v14409)
  t809 = concat(extract<31:0>((v4707 >> 0x60)), extract<31:0>((v4707 >> 0x40)), extract<31:0>((v4707 >> 0x60)), extract<31:0>((v4707 >> 0x40)))
  t810 = extract<63:56>(v14463)
  t811 = extract<55:48>(v14463)
  t812 = extract<47:40>(v14463)
  t813 = extract<39:32>(v14463)
  t814 = extract<31:24>(v14463)
  t815 = extract<23:16>(v14463)
  t816 = extract<15:8>(v14463)
  t817 = extract<63:56>(v14482)
  t818 = extract<55:48>(v14482)
  t819 = extract<47:40>(v14482)
  t820 = extract<39:32>(v14482)
  t821 = extract<31:24>(v14482)
  t822 = extract<23:16>(v14482)
  t823 = extract<15:8>(v14482)
  t824 = (v13091 & 0x77af47d1)
  t825 = (v14805 + v14805)
  t826 = (v14838 - v14822)
  t827 = (v14862 - v14838)
  t828 = (v14793 - v14771)
  t829 = (extract<31:0>(v14860) + zext<?>(v14888))
  t830 = (v14793 - v14795)
  t831 = (v14894 - (extract<31:0>(v14884) + zext<?>(v14905)))
  t832 = extract<63:56>(v15331)
  t833 = extract<55:48>(v15331)
  t834 = extract<47:40>(v15331)
  t835 = extract<39:32>(v15331)
  t836 = extract<31:24>(v15331)
  t837 = extract<23:16>(v15331)
  t838 = extract<15:8>(v15331)
  t839 = extract<63:56>(v15344)
  t840 = extract<55:48>(v15344)
  t841 = extract<47:40>(v15344)
  t842 = extract<39:32>(v15344)
  t843 = extract<31:24>(v15344)
  t844 = extract<23:16>(v15344)
  t845 = extract<15:8>(v15344)
  t846 = extract<63:56>(v15357)
  t847 = extract<55:48>(v15357)
  t848 = extract<47:40>(v15357)
  t849 = extract<39:32>(v15357)
  t850 = extract<31:24>(v15357)
  t851 = extract<23:16>(v15357)
  t852 = extract<15:8>(v15357)
  t853 = extract<63:56>(v15370)
  t854 = extract<55:48>(v15370)
  t855 = extract<47:40>(v15370)
  t856 = extract<39:32>(v15370)
  t857 = extract<31:24>(v15370)
  t858 = extract<23:16>(v15370)
  t859 = extract<15:8>(v15370)
  t860 = extract<63:56>(v15383)
  t861 = extract<55:48>(v15383)
  t862 = extract<47:40>(v15383)
  t863 = extract<39:32>(v15383)
  t864 = extract<31:24>(v15383)
  t865 = extract<23:16>(v15383)
  t866 = extract<15:8>(v15383)
  t867 = extract<63:56>(v15396)
  t868 = extract<55:48>(v15396)
  t869 = extract<47:40>(v15396)
  t870 = extract<39:32>(v15396)
  t871 = extract<31:24>(v15396)
  t872 = extract<23:16>(v15396)
  t873 = extract<15:8>(v15396)
  t874 = extract<63:56>(v15409)
  t875 = extract<55:48>(v15409)
  t876 = extract<47:40>(v15409)
  t877 = extract<39:32>(v15409)
  t878 = extract<31:24>(v15409)
  t879 = extract<23:16>(v15409)
  t880 = extract<15:8>(v15409)
  t881 = extract<63:56>(v15422)
  t882 = extract<55:48>(v15422)
  t883 = extract<47:40>(v15422)
  t884 = extract<39:32>(v15422)
  t885 = extract<31:24>(v15422)
  t886 = extract<23:16>(v15422)
  t887 = extract<15:8>(v15422)
  t888 = extract<63:56>(v15435)
  t889 = extract<55:48>(v15435)
  t890 = extract<47:40>(v15435)
  t891 = extract<39:32>(v15435)
  t892 = extract<31:24>(v15435)
  t893 = extract<23:16>(v15435)
  t894 = extract<15:8>(v15435)
  t895 = extract<63:56>(v15448)
  t896 = extract<55:48>(v15448)
  t897 = extract<47:40>(v15448)
  t898 = extract<39:32>(v15448)
  t899 = extract<31:24>(v15448)
  t900 = extract<23:16>(v15448)
  t901 = extract<15:8>(v15448)
  t902 = extract<63:56>(v14646)
  t903 = extract<55:48>(v14646)
  t904 = extract<47:40>(v14646)
  t905 = extract<39:32>(v14646)
  t906 = extract<31:24>(v14646)
  t907 = extract<23:16>(v14646)
  t908 = extract<15:8>(v14646)
  t909 = extract<63:56>(v14638)
  t910 = extract<55:48>(v14638)
  t911 = extract<47:40>(v14638)
  t912 = extract<39:32>(v14638)
  t913 = extract<31:24>(v14638)
  t914 = extract<23:16>(v14638)
  t915 = extract<15:8>(v14638)
  t916 = extract<63:56>(v15026)
  t917 = extract<55:48>(v15026)
  t918 = extract<47:40>(v15026)
  t919 = extract<39:32>(v15026)
  t920 = extract<31:24>(v15026)
  t921 = extract<23:16>(v15026)
  t922 = extract<15:8>(v15026)
  t923 = extract<63:56>(v15143)
  t924 = extract<55:48>(v15143)
  t925 = extract<47:40>(v15143)
  t926 = extract<39:32>(v15143)
  t927 = extract<31:24>(v15143)
  t928 = extract<23:16>(v15143)
  t929 = extract<15:8>(v15143)
  t930 = extract<63:56>(v15135)
  t931 = extract<55:48>(v15135)
  t932 = extract<47:40>(v15135)
  t933 = extract<39:32>(v15135)
  t934 = extract<31:24>(v15135)
  t935 = extract<23:16>(v15135)
  t936 = extract<15:8>(v15135)
  t937 = concat(extract<31:0>((v4786 >> 0x60)), extract<31:0>((v4786 >> 0x40)), extract<31:0>((v4786 >> 0x60)), extract<31:0>((v4786 >> 0x40)))
  t938 = extract<63:56>(v15692)
  t939 = extract<55:48>(v15692)
  t940 = extract<47:40>(v15692)
  t941 = extract<39:32>(v15692)
  t942 = extract<31:24>(v15692)
  t943 = extract<23:16>(v15692)
  t944 = extract<15:8>(v15692)
  t945 = extract<63:56>(v15684)
  t946 = extract<55:48>(v15684)
  t947 = extract<47:40>(v15684)
  t948 = extract<39:32>(v15684)
  t949 = extract<31:24>(v15684)
  t950 = extract<23:16>(v15684)
  t951 = extract<15:8>(v15684)
  t952 = extract<63:56>(v15810)
  t953 = extract<55:48>(v15810)
  t954 = extract<47:40>(v15810)
  t955 = extract<39:32>(v15810)
  t956 = extract<31:24>(v15810)
  t957 = extract<23:16>(v15810)
  t958 = extract<15:8>(v15810)
  t959 = (v13091 & 0x72504ebd)
  t960 = (v15978 + v15978)
  t961 = (v16017 - v15995)
  t962 = (v16017 - v16041)
  t963 = (extract<31:0>(v16039) - zext<?>(v16050))
  t964 = extract<63:56>(v15972)
  t965 = extract<55:48>(v15972)
  t966 = extract<47:40>(v15972)
  t967 = extract<39:32>(v15972)
  t968 = extract<31:24>(v15972)
  t969 = extract<23:16>(v15972)
  t970 = extract<15:8>(v15972)
  t971 = (v16056 + v13581)
  t972 = extract<63:56>(v16222)
  t973 = extract<55:48>(v16222)
  t974 = extract<47:40>(v16222)
  t975 = extract<39:32>(v16222)
  t976 = extract<31:24>(v16222)
  t977 = extract<23:16>(v16222)
  t978 = extract<15:8>(v16222)
  t979 = concat(v15347, v15348, v15349, v15350, v15351, v15352, v15353, v15354, v15360, v15361, v15362, v15363, v15364, v15365, v15366, v15367)
  t980 = concat(v15386, v15387, v15388, v15389, v15390, v15391, v15392, v15393, v15399, v15400, v15401, v15402, v15403, v15404, v15405, v15406)
  t981 = concat(v15438, v15439, v15440, v15441, v15442, v15443, v15444, v15445, v15451, v15452, v15453, v15454, v15455, v15456, v15457, v15458)
  t982 = concat(v15475, v15476, v15477, v15478, v15479, v15480, v15481, v15482, v15486, v15487, v15488, v15489, v15490, v15491, v15492, v15493)
  t983 = concat(v15534, v15535, v15536, v15537, v15538, v15539, v15540, v15541, v15545, v15546, v15547, v15548, v15549, v15550, v15551, v15552)
  t984 = concat(v15701, v15702, v15703, v15704, v15705, v15706, v15707, v15708, v15712, v15713, v15714, v15715, v15716, v15717, v15718, v15719)
  t985 = extract<63:56>(v16809)
  t986 = extract<55:48>(v16809)
  t987 = extract<47:40>(v16809)
  t988 = extract<39:32>(v16809)
  t989 = extract<31:24>(v16809)
  t990 = extract<23:16>(v16809)
  t991 = extract<15:8>(v16809)
  t992 = extract<63:56>(v16783)
  t993 = extract<55:48>(v16783)
  t994 = extract<47:40>(v16783)
  t995 = extract<39:32>(v16783)
  t996 = extract<31:24>(v16783)
  t997 = extract<23:16>(v16783)
  t998 = extract<15:8>(v16783)
  t999 = extract<63:56>(v16807)
  t1000 = extract<55:48>(v16807)
  t1001 = extract<47:40>(v16807)
  t1002 = extract<39:32>(v16807)
  t1003 = extract<31:24>(v16807)
  t1004 = extract<23:16>(v16807)
  t1005 = extract<15:8>(v16807)
  t1006 = extract<63:56>(v16781)
  t1007 = extract<55:48>(v16781)
  t1008 = extract<47:40>(v16781)
  t1009 = extract<39:32>(v16781)
  t1010 = extract<31:24>(v16781)
  t1011 = extract<23:16>(v16781)
  t1012 = extract<15:8>(v16781)
  t1013 = extract<63:56>(v16792)
  t1014 = extract<55:48>(v16792)
  t1015 = extract<47:40>(v16792)
  t1016 = extract<39:32>(v16792)
  t1017 = extract<31:24>(v16792)
  t1018 = extract<23:16>(v16792)
  t1019 = extract<15:8>(v16792)
  t1020 = extract<63:56>(v16827)
  t1021 = extract<55:48>(v16827)
  t1022 = extract<47:40>(v16827)
  t1023 = extract<39:32>(v16827)
  t1024 = extract<31:24>(v16827)
  t1025 = extract<23:16>(v16827)
  t1026 = extract<15:8>(v16827)
  t1027 = extract<63:56>(v16825)
  t1028 = extract<55:48>(v16825)
  t1029 = extract<47:40>(v16825)
  t1030 = extract<39:32>(v16825)
  t1031 = extract<31:24>(v16825)
  t1032 = extract<23:16>(v16825)
  t1033 = extract<15:8>(v16825)
  t1034 = (v17107 - 0x40)
  t1035 = (v17107 - 0x320)
  t1036 = extract<63:56>(v17042)
  t1037 = extract<55:48>(v17042)
  t1038 = extract<47:40>(v17042)
  t1039 = extract<39:32>(v17042)
  t1040 = extract<31:24>(v17042)
  t1041 = extract<23:16>(v17042)
  t1042 = extract<15:8>(v17042)
  t1043 = extract<63:56>(v17107)
  t1044 = extract<55:48>(v17107)
  t1045 = extract<47:40>(v17107)
  t1046 = extract<39:32>(v17107)
  t1047 = extract<31:24>(v17107)
  t1048 = extract<23:16>(v17107)
  t1049 = extract<15:8>(v17107)
  t1050 = extract<63:56>(v17044)
  t1051 = extract<55:48>(v17044)
  t1052 = extract<47:40>(v17044)
  t1053 = extract<39:32>(v17044)
  t1054 = extract<31:24>(v17044)
  t1055 = extract<23:16>(v17044)
  t1056 = extract<15:8>(v17044)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fcdbfa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426d7f7d: mov rbp, rsp
    rbp = v2770;

    // 0x1426d7f87: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426d7f92: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1426d801a: mov r8, rcx
    r8 = v2936;

    // 0x1426d8031: mov rdx, r11
    rdx = v2949;

    // 0x1426d8044: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1426d8050: imul rax, r8
    rax = v2963;

    // 0x1426d80ae: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1426d80d7: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1426d80fb: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1426d810a: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1426d8137: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1426d8164: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1426d8173: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1426d817f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1426d818b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1426d81b1: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1426d81ea: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x1426d81f2: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1426d8201: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1426d824f: mov rdx, r11
    rdx = v2949;

    // 0x1426d8262: imul rdi, r8
    rdi = v3418;

    // 0x1426d828a: mov rdx, r11
    rdx = v2949;

    // 0x1426d829d: imul rdi, r8
    rdi = v3474;

    // 0x1426d82c5: mov rdx, r11
    rdx = v2949;

    // 0x1426d82d8: imul rdi, r8
    rdi = v3530;

    // 0x1426d8300: mov rdx, r11
    rdx = v2949;

    // 0x1426d8313: imul rdi, r8
    rdi = v3586;

    // 0x1426d833f: mov rdx, r11
    rdx = v2949;

    // 0x1426d8352: imul rdi, r8
    rdi = v3653;

    // 0x1426d836d: mov rax, r9
    rax = v3131;

    // 0x1426d839f: mov r8, r10
    r8 = v3077;

    // 0x1426d83b8: mov r9, r8
    r9 = v3777;

    // 0x1426d83c2: mov r9, r10
    r9 = v3077;

    // 0x1426d83ee: or rdi, r10
    rdi = v3850;

    // 0x1426d8430: xor r8, r14
    r8 = t1;

    // 0x1426d8437: mov r10, r11
    r10 = v2949;

    // 0x1426d846b: sub rdi, rdx
    rdi = v3985;

    // 0x1426d8495: xor r9, r14
    r9 = t2;

    // 0x1426d8498: sub r9, rcx
    r9 = t3;

    // 0x1426d849f: add r9, rcx
    r9 = v3248;

    // 0x1426d84a2: add rdx, r11
    rdx = v2949;

    // 0x1426d84ce: mov r9, r13
    r9 = v2898;

    // 0x1426d84e1: sub rdx, rcx
    rdx = v4122;

    // 0x1426d850b: add rcx, r11
    rcx = v2949;

    // 0x1426d8512: xor r8, r14
    r8 = t4;

    // 0x1426d8515: mov r13, qword ptr [rbp - 0x140]
    r13 = v3079;

    // 0x1426d851c: sub r8, r13
    r8 = t5;

    // 0x1426d8523: add r8, r13
    r8 = v4186;

    // 0x1426d855b: sub rdx, rcx
    rdx = v4259;

    // 0x1426d8585: add rcx, r11
    rcx = v2949;

    // 0x1426d858c: xor r8, r14
    r8 = t6;

    // 0x1426d858f: mov r11, qword ptr [rbp - 0x68]
    r11 = v3235;

    // 0x1426d8593: sub r8, r11
    r8 = t7;

    // 0x1426d859a: add r8, r11
    r8 = v4323;

    // 0x1426d85be: mov r8, r9
    r8 = v4111;

    // 0x1426d85d5: sub rcx, rdx
    rcx = v4398;

    // 0x1426d85e5: add rdx, r10
    rdx = v3943;

    // 0x1426d85e8: mov rbx, r15
    rbx = v2917;

    // 0x1426d85f6: mov rcx, r14
    rcx = v3328;

    // 0x1426d85f9: mov r15, qword ptr [rbp - 0x110]
    r15 = v3077;

    // 0x1426d8600: sub rcx, r15
    rcx = t8;

    // 0x1426d8607: add rcx, r15
    rcx = v4451;

    // 0x1426d863f: sub rdx, rcx
    rdx = v4520;

    // 0x1426d8669: add rcx, r10
    rcx = v3943;

    // 0x1426d8670: xor rdi, r14
    rdi = t9;

    // 0x1426d8673: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3118;

    // 0x1426d867a: sub rdi, rdx
    rdi = t10;

    // 0x1426d8681: add rdi, rdx
    rdi = v4588;

    // 0x1426d8688: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3170;

    // 0x1426d86d0: mov ecx, dword ptr [rdx + r10]
    rcx = t11;

    // 0x1426d86df: movdqu xmm5, xmmword ptr [rdi + r10]
    zmm5 = t12;

    // 0x1426d8723: mov ecx, dword ptr [rdx + r10]
    rcx = t13;

    // 0x1426d8732: movdqu xmm3, xmmword ptr [rdi + r10]
    zmm3 = t14;

    // 0x1426d8762: mov r9, rsi
    r9 = v2805;

    // 0x1426d8779: mov ecx, dword ptr [rdx + r10]
    rcx = t15;

    // 0x1426d8788: movdqu xmm8, xmmword ptr [rax + r10]
    zmm8 = t16;

    // 0x1426d87a8: mov rax, r10
    rax = v3943;

    // 0x1426d87ab: mov r15, qword ptr [rbp - 8]
    r15 = v3222;

    // 0x1426d87af: sub rax, r15
    rax = v4889;

    // 0x1426d87b2: mov r13, qword ptr [rbp - 0x30]
    r13 = v2938;

    // 0x1426d87b6: imul rax, r13
    rax = v4893;

    // 0x1426d87ba: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3131;

    // 0x1426d87c1: sub rdx, r15
    rdx = v4907;

    // 0x1426d87da: add rax, r15
    rax = v4903;

    // 0x1426d87dd: mov rsi, r8
    rsi = v4383;

    // 0x1426d87e8: add rax, rcx
    rax = v4950;

    // 0x1426d87eb: sub rdi, rcx
    rdi = v4942;

    // 0x1426d8808: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3330;

    // 0x1426d880f: sub rdi, rdx
    rdi = t17;

    // 0x1426d881c: add r8, rdi
    r8 = t18;

    // 0x1426d8830: mov r14, r9
    r14 = v4825;

    // 0x1426d8844: sub rdi, r8
    rdi = v5067;

    // 0x1426d8854: add r8, rdx
    r8 = v5003;

    // 0x1426d886c: add rdx, r9
    rdx = v5103;

    // 0x1426d8881: mov rdx, r15
    rdx = v4891;

    // 0x1426d8887: mov rdi, rdx
    rdi = v5153;

    // 0x1426d8895: mov rsi, r15
    rsi = v4891;

    // 0x1426d88b4: or rcx, rdx
    rcx = v5195;

    // 0x1426d88b7: mov rdx, r10
    rdx = v3943;

    // 0x1426d88bd: imul rdx, r13
    rdx = v5247;

    // 0x1426d88e3: or rdi, r8
    rdi = v5278;

    // 0x1426d88e6: mov r15, qword ptr [rbp - 0x118]
    r15 = v3496;

    // 0x1426d88f0: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3440;

    // 0x1426d8913: mov r10, rax
    r10 = v5363;

    // 0x1426d891a: mov r14, rsi
    r14 = v5321;

    // 0x1426d895d: imul r11, r13
    r11 = v5469;

    // 0x1426d89ed: mov r12, qword ptr [rbp - 8]
    r12 = v3222;

    // 0x1426d8a07: mov r11, qword ptr [rbp - 0x10]
    r11 = v5186;

    // 0x1426d8a16: or r8, rax
    r8 = v5694;

    // 0x1426d8a19: mov rax, r12
    rax = v5688;

    // 0x1426d8a42: add rsi, rcx
    rsi = v5753;

    // 0x1426d8a45: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3552;

    // 0x1426d8a4e: mov rcx, rsi
    rcx = v5777;

    // 0x1426d8a57: mov r14, rcx
    r14 = v5789;

    // 0x1426d8a68: imul rax, qword ptr [rbp - 0x30]
    rax = v5828;

    // 0x1426d8a73: mov r10, rdx
    r10 = v5785;

    // 0x1426d8acd: mov rax, r14
    rax = v5814;

    // 0x1426d8ad4: mov r15, rax
    r15 = v5980;

    // 0x1426d8b2b: mov rax, qword ptr [rbp - 8]
    rax = v3222;

    // 0x1426d8b4e: or rax, rcx
    rax = v6159;

    // 0x1426d8b51: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3619;

    // 0x1426d8b5a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3384;

    // 0x1426d8bb2: mov r15, qword ptr [rbp - 0x30]
    r15 = v2938;

    // 0x1426d8bb6: imul r13, r15
    r13 = v6330;

    // 0x1426d8c29: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5836;

    // 0x1426d8c46: mov rax, qword ptr [rbp - 8]
    rax = v3222;

    // 0x1426d8c5f: mov r12, qword ptr [rbp - 0x10]
    r12 = v5186;

    // 0x1426d8c6b: or r12, rax
    r12 = v6580;

    // 0x1426d8c8c: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3330;

    // 0x1426d8c93: shr rax, 2
    rax = t19;

    // 0x1426d8c97: mov eax, eax
    rax = t20;

    // 0x1426d8c99: imul rdx, rax
    rdx = t21;

    // 0x1426d8c9d: mov rax, qword ptr [rbp - 0xf0]
    rax = v3675;

    // 0x1426d8caf: lea r11d, [rax + rdx]
    r11 = t22;

    // 0x1426d8cb3: mov rsi, rax
    rsi = v6654;

    // 0x1426d8cb6: mov r14d, r11d
    r14 = t22;

    // 0x1426d8cb9: sub r11d, ecx
    r11 = t22;

    // 0x1426d8cbc: sub r11d, ecx
    r11 = t22;

    // 0x1426d8cc9: imul r9, r15
    r9 = v6701;

    // 0x1426d8ccd: mov r8d, edx
    r8 = t23;

    // 0x1426d8cdc: and r8d, eax
    r8 = t24;

    // 0x1426d8cdf: and r14d, eax
    r14 = t25;

    // 0x1426d8ce2: mov edi, r11d
    rdi = t22;

    // 0x1426d8ce5: and edi, eax
    rdi = t26;

    // 0x1426d8ce7: mov r10d, r11d
    r10 = t22;

    // 0x1426d8cea: and r10d, 0x47d1
    r10 = t27;

    // 0x1426d8cf1: add r10d, r10d
    r10 = t28;

    // 0x1426d8cf9: lea ebx, [r11 + rcx]
    rbx = t29;

    // 0x1426d8cfd: and ebx, eax
    rbx = t30;

    // 0x1426d8cff: neg r10d
    r10 = t31;

    // 0x1426d8d07: mov r13, rcx
    r13 = v6798;

    // 0x1426d8d0e: mov r15d, edx
    r15 = t32;

    // 0x1426d8d11: shr r15d, 0x11
    r15 = t33;

    // 0x1426d8d1d: mov eax, edx
    rax = t34;

    // 0x1426d8d1f: shr eax, 0x10
    rax = t35;

    // 0x1426d8d34: lea esi, [r11 + r10 + 0x147d1]
    rsi = t36;

    // 0x1426d8d3c: mov r10d, r15d
    r10 = t33;

    // 0x1426d8d3f: adc r10w, r13w
    r10 = t37;

    // 0x1426d8d43: sub r10d, ecx
    r10 = t38;

    // 0x1426d8d46: shr edi, 0x10
    rdi = t39;

    // 0x1426d8d49: lea eax, [rdi + r10*2]
    rax = t40;

    // 0x1426d8d4d: and eax, 0x77af
    rax = t41;

    // 0x1426d8d57: and esi, ecx
    rsi = t42;

    // 0x1426d8d5b: adc ax, 0
    rax = t43;

    // 0x1426d8d66: adc r10w, 0
    r10 = t44;

    // 0x1426d8d6b: sub r10d, eax
    r10 = t45;

    // 0x1426d8d6e: shl r10d, 0x11
    r10 = t46;

    // 0x1426d8d72: lea eax, [r10 + rsi]
    rax = t47;

    // 0x1426d8d76: add eax, 0x77ae0000
    rax = t48;

    // 0x1426d8d7f: mov rax, qword ptr [rbp - 8]
    rax = v3222;

    // 0x1426d8d98: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5186;

    // 0x1426d8da3: or rcx, rax
    rcx = v7027;

    // 0x1426d8dad: mov rax, rbx
    rax = v7066;

    // 0x1426d8db3: mov r12, rcx
    r12 = v7059;

    // 0x1426d8db6: mov r10, qword ptr [rbp - 0x30]
    r10 = v2938;

    // 0x1426d8dba: imul rax, r10
    rax = v7070;

    // 0x1426d8dc8: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4825;

    // 0x1426d8dd2: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3131;

    // 0x1426d8dd9: mov rsi, r11
    rsi = v7097;

    // 0x1426d8e09: mov r9, qword ptr [rbp - 0x70]
    r9 = v4383;

    // 0x1426d8e11: add rsi, rdi
    rsi = v7152;

    // 0x1426d8e14: sub r8, rdi
    r8 = v7154;

    // 0x1426d8e31: mov r8, qword ptr [rbp - 0x20]
    r8 = v3276;

    // 0x1426d8e35: sub r8, rax
    r8 = t49;

    // 0x1426d8e42: add rdi, r8
    rdi = t50;

    // 0x1426d8e49: mov r8, qword ptr [rbp - 0x138]
    r8 = v5036;

    // 0x1426d8e53: sub r8, rdi
    r8 = v7229;

    // 0x1426d8e63: add rdi, rax
    rdi = v7196;

    // 0x1426d8e73: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4432;

    // 0x1426d8e7b: add rax, r9
    rax = v7265;

    // 0x1426d8e93: mov rax, rbx
    rax = v7066;

    // 0x1426d8eb0: imul rcx, r10
    rcx = v7342;

    // 0x1426d8ec1: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3675;

    // 0x1426d8ecb: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3496;

    // 0x1426d8ee5: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3440;

    // 0x1426d8eec: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3384;

    // 0x1426d8ef7: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3552;

    // 0x1426d8f01: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3619;

    // 0x1426d8f2b: mov rcx, r10
    rcx = v7435;

    // 0x1426d8f57: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6650;

    // 0x1426d8f5e: lea r9d, [rdi + rcx]
    r9 = t51;

    // 0x1426d8f64: sub r9d, eax
    r9 = t51;

    // 0x1426d8f7d: sub r9d, r12d
    r9 = t51;

    // 0x1426d8f93: sub r9d, esi
    r9 = t51;

    // 0x1426d8fa0: mov rax, qword ptr [rbp - 0xc0]
    rax = v5814;

    // 0x1426d8fa7: lea edx, [r9 + rax]
    rdx = t51;

    // 0x1426d8fab: sub edx, edi
    rdx = t51;

    // 0x1426d8fb4: sub r9d, edi
    r9 = t51;

    // 0x1426d8fb7: mov r12d, r9d
    r12 = t51;

    // 0x1426d8fc0: mov r10d, edx
    r10 = t51;

    // 0x1426d8fc3: sub edx, r9d
    rdx = t51;

    // 0x1426d8fcb: mov rsi, rdx
    rsi = v7807;

    // 0x1426d8fce: mov eax, esi
    rax = t51;

    // 0x1426d8fd0: and eax, ecx
    rax = t52;

    // 0x1426d8fd2: add eax, eax
    rax = t53;

    // 0x1426d8fd4: mov ebx, esi
    rbx = t51;

    // 0x1426d8fd6: add esi, ecx
    rsi = t54;

    // 0x1426d8fd8: mov edx, esi
    rdx = t54;

    // 0x1426d8fda: sub esi, eax
    rsi = t55;

    // 0x1426d9009: mov r8, qword ptr [rbp - 0x178]
    r8 = v7479;

    // 0x1426d9018: mov r14, qword ptr [rbp - 0x170]
    r14 = v7531;

    // 0x1426d9029: mov r13, qword ptr [rbp - 0x10]
    r13 = v7623;

    // 0x1426d9037: mov r13, qword ptr [rbp - 0x20]
    r13 = v7682;

    // 0x1426d9048: mov r13, qword ptr [rbp - 8]
    r13 = v7733;

    // 0x1426d9053: and r10d, eax
    r10 = t56;

    // 0x1426d9063: and r12d, eax
    r12 = t57;

    // 0x1426d906d: and ebx, eax
    rbx = t58;

    // 0x1426d9075: and edx, eax
    rdx = t59;

    // 0x1426d907a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6260;

    // 0x1426d9089: mov r10, rdx
    r10 = v8131;

    // 0x1426d90a8: add r15d, r9d
    r15 = t33;

    // 0x1426d90af: add r15d, r10d
    r15 = t33;

    // 0x1426d90b2: add r15d, esi
    r15 = t33;

    // 0x1426d90d7: mov rdx, r14
    rdx = v7936;

    // 0x1426d90df: mov r13, qword ptr [rbp - 0x60]
    r13 = v6798;

    // 0x1426d9106: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7954;

    // 0x1426d9132: mov rax, rdx
    rax = v8277;

    // 0x1426d917e: mov r9, qword ptr [rbp - 0x20]
    r9 = v7986;

    // 0x1426d91cc: mov rcx, qword ptr [rbp - 8]
    rcx = v8018;

    // 0x1426d91d0: mov r10d, dword ptr [rbp - 0x120]
    r10 = t60;

    // 0x1426d91da: seta dl
    rdx = t61;

    // 0x1426d91ea: mov rax, qword ptr [rbp - 0x100]
    rax = v6242;

    // 0x1426d9259: mov rax, qword ptr [rbp - 0x38]
    rax = v8131;

    // 0x1426d9263: mov r10, qword ptr [rbp - 8]
    r10 = v8018;

    // 0x1426d92ad: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5980;

    // 0x1426d92b4: add esi, r15d
    rsi = t33;

    // 0x1426d92b7: add esi, r11d
    rsi = t33;

    // 0x1426d92ba: sub esi, r12d
    rsi = t33;

    // 0x1426d92bd: sub esi, r9d
    rsi = t33;

    // 0x1426d92c7: add esi, r8d
    rsi = t33;

    // 0x1426d92ca: sub esi, edi
    rsi = t33;

    // 0x1426d92d3: sub esi, r9d
    rsi = t33;

    // 0x1426d92d6: add esi, ecx
    rsi = t33;

    // 0x1426d92d8: sub esi, ebx
    rsi = t33;

    // 0x1426d92da: sub esi, r13d
    rsi = t33;

    // 0x1426d92dd: mov ecx, dword ptr [rbp - 0x48]
    rcx = t62;

    // 0x1426d92e0: add esi, ecx
    rsi = t63;

    // 0x1426d92e2: sub esi, edx
    rsi = t63;

    // 0x1426d92e4: sub esi, r14d
    rsi = t63;

    // 0x1426d92e7: mov eax, dword ptr [rbp - 0x170]
    rax = t56;

    // 0x1426d92f3: adc si, 0
    rsi = t64;

    // 0x1426d92fa: sub esi, edx
    rsi = t65;

    // 0x1426d9302: sbb si, r10w
    rsi = t66;

    // 0x1426d9306: sub r15d, dword ptr [rbp - 0xa0]
    r15 = t33;

    // 0x1426d930d: add r15d, r11d
    r15 = t33;

    // 0x1426d9310: sub r15d, r12d
    r15 = t33;

    // 0x1426d9313: sub r15d, dword ptr [rbp - 0x40]
    r15 = t33;

    // 0x1426d9317: add r15d, r8d
    r15 = t33;

    // 0x1426d931a: sub r15d, edi
    r15 = t33;

    // 0x1426d931d: sub r15d, r9d
    r15 = t33;

    // 0x1426d9320: add r15d, dword ptr [rbp - 0x60]
    r15 = t33;

    // 0x1426d9324: sub r15d, ebx
    r15 = t33;

    // 0x1426d9327: sub r15d, r13d
    r15 = t33;

    // 0x1426d932a: add r15d, ecx
    r15 = t67;

    // 0x1426d932d: sub r15d, dword ptr [rbp - 0x10]
    r15 = t67;

    // 0x1426d9331: sub r15d, r14d
    r15 = t67;

    // 0x1426d9334: sub r15d, edx
    r15 = t67;

    // 0x1426d9337: sub r15d, r10d
    r15 = t67;

    // 0x1426d933a: mov rax, qword ptr [rbp - 0xb8]
    rax = v8064;

    // 0x1426d9341: shr eax, 0x10
    rax = t68;

    // 0x1426d9344: lea eax, [rax + r15*2]
    rax = t69;

    // 0x1426d934e: sub esi, eax
    rsi = t70;

    // 0x1426d9355: mov rdx, qword ptr [rbp - 0x200]
    rdx = v7852;

    // 0x1426d935c: and edx, eax
    rdx = t71;

    // 0x1426d935e: mov eax, esi
    rax = t70;

    // 0x1426d9360: and eax, 0x3928
    rax = t72;

    // 0x1426d9367: mov edi, dword ptr [rbp - 0x80]
    rdi = t59;

    // 0x1426d936c: mov r8, rdx
    r8 = v9313;

    // 0x1426d936f: seta cl
    rcx = t73;

    // 0x1426d9379: lea eax, [rcx + rax*2]
    rax = t74;

    // 0x1426d937c: adc si, 0
    rsi = t75;

    // 0x1426d9380: sub esi, eax
    rsi = t76;

    // 0x1426d9382: shl esi, 0x11
    rsi = t77;

    // 0x1426d9385: lea eax, [rsi + r8]
    rax = t78;

    // 0x1426d9389: add eax, 0x72500000
    rax = t79;

    // 0x1426d9398: mov rdx, qword ptr [rbp - 0x208]
    rdx = v7362;

    // 0x1426d93ac: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4825;

    // 0x1426d93b6: mov rax, qword ptr [rbp - 0x130]
    rax = v7313;

    // 0x1426d93bd: mov rcx, rax
    rcx = v9423;

    // 0x1426d93d0: mov r9, qword ptr [rbp - 0x30]
    r9 = v2938;

    // 0x1426d93d4: imul rdx, r9
    rdx = v9437;

    // 0x1426d93d8: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3131;

    // 0x1426d93f6: mov rcx, rax
    rcx = v9423;

    // 0x1426d940f: mov rax, qword ptr [rbp - 0x70]
    rax = v4383;

    // 0x1426d941f: add rdx, rcx
    rdx = v9526;

    // 0x1426d9450: imul rcx, r9
    rcx = v9581;

    // 0x1426d9478: mov rdx, rax
    rdx = v9511;

    // 0x1426d948b: sub rsi, rdi
    rsi = v9643;

    // 0x1426d949e: add rcx, rdi
    rcx = v9669;

    // 0x1426d94a6: add rcx, r8
    rcx = v9677;

    // 0x1426d94a9: mov r10, r12
    r10 = v9414;

    // 0x1426d94ba: mov rax, qword ptr [rbp - 0x110]
    rax = v3077;

    // 0x1426d94c1: mov r8, rax
    r8 = v9714;

    // 0x1426d9506: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3170;

    // 0x1426d9513: imul rsi, r9
    rsi = v9806;

    // 0x1426d951a: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3328;

    // 0x1426d9521: sub rdi, rsi
    rdi = t80;

    // 0x1426d9528: mov r9, qword ptr [rbp - 0x68]
    r9 = v3235;

    // 0x1426d952c: mov r14d, r9d
    r14 = t81;

    // 0x1426d9534: and r14d, eax
    r14 = t82;

    // 0x1426d9537: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3118;

    // 0x1426d953e: lea r15d, [rdx + r9]
    r15 = t83;

    // 0x1426d9542: and r15d, eax
    r15 = t84;

    // 0x1426d9545: lea ebx, [r9 + rdx]
    rbx = t85;

    // 0x1426d9549: add ebx, 0x18
    rbx = t86;

    // 0x1426d954c: and ebx, eax
    rbx = t87;

    // 0x1426d954e: mov r11, r9
    r11 = v9840;

    // 0x1426d9551: mov r13, r9
    r13 = v9840;

    // 0x1426d9554: shr r11, 0x1a
    r11 = t88;

    // 0x1426d9558: mov r10d, r11d
    r10 = t89;

    // 0x1426d955b: and r10d, eax
    r10 = t90;

    // 0x1426d955e: mov r9, rdx
    r9 = v9855;

    // 0x1426d9561: shr r9, 0x1a
    r9 = t91;

    // 0x1426d956b: seta r8b
    r8 = t92;

    // 0x1426d956f: add r9d, r8d
    r9 = t93;

    // 0x1426d9572: lea r14d, [r9 + r11]
    r14 = t94;

    // 0x1426d9576: and r14d, eax
    r14 = t95;

    // 0x1426d957c: adc r11d, r9d
    r11 = t96;

    // 0x1426d957f: and eax, r11d
    rax = t97;

    // 0x1426d9582: shl r11, 0x1a
    r11 = t98;

    // 0x1426d9586: or rbx, r11
    rbx = t99;

    // 0x1426d9589: shr rdx, 0x34
    rdx = t100;

    // 0x1426d958d: shr r13, 0x34
    r13 = t101;

    // 0x1426d9594: adc r13w, dx
    r13 = t102;

    // 0x1426d95a2: mov rax, qword ptr [rbp - 8]
    rax = v9461;

    // 0x1426d95b9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9534;

    // 0x1426d95c1: seta al
    rax = t103;

    // 0x1426d95cd: sete dl
    rdx = t104;

    // 0x1426d95d0: and edx, r8d
    rdx = t105;

    // 0x1426d95d3: or edx, eax
    rdx = t106;

    // 0x1426d95d5: add edx, r13d
    rdx = t107;

    // 0x1426d95e2: and rbx, rax
    rbx = t108;

    // 0x1426d95e5: shl rdx, 0x34
    rdx = t109;

    // 0x1426d95e9: or rbx, rdx
    rbx = t110;

    // 0x1426d95f3: sub rbx, rsi
    rbx = t111;

    // 0x1426d95f6: sub rbx, rdi
    rbx = v10134;

    // 0x1426d95f9: add rdi, rsi
    rdi = v9818;

    // 0x1426d95fc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4432;

    // 0x1426d9604: add rdi, rbx
    rdi = v10150;

    // 0x1426d961f: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4825;

    // 0x1426d9629: mov r8, qword ptr [rbp - 0x130]
    r8 = v7313;

    // 0x1426d9630: mov rax, r8
    rax = v10196;

    // 0x1426d9643: mov rax, qword ptr [rbp - 0x168]
    rax = v2854;

    // 0x1426d964a: or rax, rsi
    rax = v10218;

    // 0x1426d964d: imul rdx, rax
    rdx = v10210;

    // 0x1426d9651: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3131;

    // 0x1426d967a: mov rdx, r8
    rdx = v10196;

    // 0x1426d968d: imul rsi, rax
    rsi = v10291;

    // 0x1426d96b3: mov rcx, r8
    rcx = v10196;

    // 0x1426d96c6: imul rdx, rax
    rdx = v10361;

    // 0x1426d96e1: mov rcx, r8
    rcx = v10196;

    // 0x1426d96f4: imul rdx, rax
    rdx = v10421;

    // 0x1426d970f: mov rcx, r8
    rcx = v10196;

    // 0x1426d9722: imul rdx, rax
    rdx = v10481;

    // 0x1426d9740: mov rcx, r8
    rcx = v10196;

    // 0x1426d9753: imul rdx, rax
    rdx = v10541;

    // 0x1426d9771: mov rcx, r8
    rcx = v10196;

    // 0x1426d9784: imul rdx, rax
    rdx = v10601;

    // 0x1426d97a2: mov rsi, r8
    rsi = v10196;

    // 0x1426d97b5: imul rcx, rax
    rcx = v10661;

    // 0x1426d97cd: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3675;

    // 0x1426d97d4: mov rdi, r9
    rdi = v10702;

    // 0x1426d97d7: xor rdi, rsi
    rdi = v10700;

    // 0x1426d97de: mov rdx, rdi
    rdx = v10713;

    // 0x1426d97ec: mov r8, rdi
    r8 = v10713;

    // 0x1426d97f9: xor r8, rdi
    r8 = v10713;

    // 0x1426d9800: mov r11, r8
    r11 = v10770;

    // 0x1426d980d: mov r8, r9
    r8 = v10702;

    // 0x1426d9810: mov rbx, r9
    rbx = v10702;

    // 0x1426d9813: xor r8, rdi
    r8 = v10776;

    // 0x1426d981a: mov rdx, r8
    rdx = v10789;

    // 0x1426d9821: mov rsi, r8
    rsi = v10789;

    // 0x1426d982e: xor rsi, r8
    rsi = v10789;

    // 0x1426d983b: mov r10, rbx
    r10 = v10780;

    // 0x1426d983e: xor r10, r9
    r10 = v10829;

    // 0x1426d9845: mov rdx, r10
    rdx = v10840;

    // 0x1426d984c: mov r8, r10
    r8 = v10840;

    // 0x1426d985d: xor r8, r10
    r8 = v10840;

    // 0x1426d9871: mov r9, rbx
    r9 = v10780;

    // 0x1426d9874: mov r14, rbx
    r14 = v10780;

    // 0x1426d9877: xor r9, rdi
    r9 = v10895;

    // 0x1426d987e: mov rdx, r9
    rdx = v10908;

    // 0x1426d9885: mov r10, r9
    r10 = v10908;

    // 0x1426d989f: xor r10, r9
    r10 = v10908;

    // 0x1426d98df: mov r9, r14
    r9 = v10899;

    // 0x1426d98e2: xor r9, r8
    r9 = v11021;

    // 0x1426d98e9: mov rdx, r9
    rdx = v11032;

    // 0x1426d98f0: mov r10, r9
    r10 = v11032;

    // 0x1426d98fd: xor r10, r9
    r10 = v11032;

    // 0x1426d9919: mov r10, rcx
    r10 = v11100;

    // 0x1426d9926: mov r8, r15
    r8 = v10055;

    // 0x1426d9929: xor r8, rsi
    r8 = v11104;

    // 0x1426d9930: mov rdx, r8
    rdx = v11115;

    // 0x1426d993e: mov r9, r8
    r9 = v11115;

    // 0x1426d994e: mov r14, r10
    r14 = v11165;

    // 0x1426d995f: mov rbx, r15
    rbx = v10055;

    // 0x1426d9962: xor rbx, r11
    rbx = v11185;

    // 0x1426d9969: mov rdx, rbx
    rdx = v11196;

    // 0x1426d9970: mov r10, rbx
    r10 = v11196;

    // 0x1426d9998: mov r8, r15
    r8 = v10055;

    // 0x1426d999b: xor r8, rsi
    r8 = v11258;

    // 0x1426d99a2: mov rdx, r8
    rdx = v11269;

    // 0x1426d99a9: mov r11, r8
    r11 = v11269;

    // 0x1426d99de: mov r8, qword ptr [rbp - 0x30]
    r8 = v2938;

    // 0x1426d99f2: sub rsi, rdi
    rsi = v11353;

    // 0x1426d99fd: imul rsi, r10
    rsi = v11355;

    // 0x1426d9a14: mov r10, r15
    r10 = v10055;

    // 0x1426d9a1e: xor r10, r8
    r10 = v11396;

    // 0x1426d9a25: mov rdx, r10
    rdx = v11418;

    // 0x1426d9a2c: mov r11, r10
    r11 = v11418;

    // 0x1426d9a5d: mov rbx, rdx
    rbx = v11485;

    // 0x1426d9a6e: mov r10, r15
    r10 = v10055;

    // 0x1426d9a71: xor r10, r8
    r10 = v11505;

    // 0x1426d9a78: mov rdx, r10
    rdx = v11516;

    // 0x1426d9a7f: mov r11, r10
    r11 = v11516;

    // 0x1426d9a89: shr r11, cl
    r11 = v11533;

    // 0x1426d9a96: add rsi, rdi
    rsi = v11376;

    // 0x1426d9aad: add rax, rsi
    rax = v11567;

    // 0x1426d9ab0: mov rbx, rax
    rbx = v11597;

    // 0x1426d9abd: mov r11, qword ptr [rbp - 0x190]
    r11 = v3343;

    // 0x1426d9ac4: mov r9, r11
    r9 = v11609;

    // 0x1426d9ac7: xor r9, rsi
    r9 = t112;

    // 0x1426d9aca: imul r9, rsi
    r9 = t113;

    // 0x1426d9ace: mov rdx, r9
    rdx = v11620;

    // 0x1426d9ad1: shr rdx, 0x3c
    rdx = t114;

    // 0x1426d9adc: mov r8, r9
    r8 = v11620;

    // 0x1426d9ae1: shr r8, cl
    r8 = t115;

    // 0x1426d9ae4: mov ecx, edx
    rcx = t116;

    // 0x1426d9ae6: shr r8, cl
    r8 = t117;

    // 0x1426d9ae9: xor r8, r9
    r8 = t118;

    // 0x1426d9aec: imul r8, rsi
    r8 = t119;

    // 0x1426d9afa: mov r10, r11
    r10 = v11609;

    // 0x1426d9afd: xor r10, r9
    r10 = t120;

    // 0x1426d9b00: imul r10, r9
    r10 = t121;

    // 0x1426d9b04: mov rdx, r10
    rdx = v11693;

    // 0x1426d9b07: shr rdx, 0x3c
    rdx = t122;

    // 0x1426d9b0b: mov rsi, r10
    rsi = v11693;

    // 0x1426d9b10: shr rsi, cl
    rsi = t123;

    // 0x1426d9b13: mov ecx, edx
    rcx = t124;

    // 0x1426d9b15: shr rsi, cl
    rsi = t125;

    // 0x1426d9b18: xor rsi, r10
    rsi = t126;

    // 0x1426d9b1b: imul rsi, r9
    rsi = t127;

    // 0x1426d9b1f: xor r8, rsi
    r8 = t128;

    // 0x1426d9b2c: xor r9, r8
    r9 = t129;

    // 0x1426d9b39: mov r10, r11
    r10 = v11609;

    // 0x1426d9b3c: mov r14, r11
    r14 = v11609;

    // 0x1426d9b3f: xor r10, r8
    r10 = t130;

    // 0x1426d9b42: imul r10, r8
    r10 = t131;

    // 0x1426d9b46: mov rdx, r10
    rdx = v11767;

    // 0x1426d9b49: shr rdx, 0x3c
    rdx = t132;

    // 0x1426d9b4d: mov r11, r10
    r11 = v11767;

    // 0x1426d9b52: shr r11, cl
    r11 = t133;

    // 0x1426d9b55: mov ecx, edx
    rcx = t134;

    // 0x1426d9b57: shr r11, cl
    r11 = t135;

    // 0x1426d9b5a: xor r11, r10
    r11 = t136;

    // 0x1426d9b5d: imul r11, r8
    r11 = t137;

    // 0x1426d9b61: xor r11, rsi
    r11 = t138;

    // 0x1426d9b6e: xor rcx, r11
    rcx = t139;

    // 0x1426d9b7d: mov r10, qword ptr [rbp - 0x70]
    r10 = v4383;

    // 0x1426d9b8e: mov r8, rbx
    r8 = v11605;

    // 0x1426d9b9f: mov r15, r11
    r15 = v11877;

    // 0x1426d9ba2: or rcx, r9
    rcx = t140;

    // 0x1426d9ba5: sete bl
    rbx = t141;

    // 0x1426d9bb5: mov r10, r14
    r10 = v11758;

    // 0x1426d9bb8: xor r10, r9
    r10 = t142;

    // 0x1426d9bbb: imul r10, r9
    r10 = t143;

    // 0x1426d9bbf: mov rdx, r10
    rdx = v11910;

    // 0x1426d9bc2: shr rdx, 0x3c
    rdx = t144;

    // 0x1426d9bc6: mov r11, r10
    r11 = v11910;

    // 0x1426d9bcb: shr r11, cl
    r11 = t145;

    // 0x1426d9bce: mov ecx, edx
    rcx = t146;

    // 0x1426d9bd0: shr r11, cl
    r11 = t147;

    // 0x1426d9bd3: xor r11, r10
    r11 = t148;

    // 0x1426d9bd6: imul r11, r9
    r11 = t149;

    // 0x1426d9bda: xor r11, rsi
    r11 = t150;

    // 0x1426d9bef: sete dl
    rdx = t151;

    // 0x1426d9c05: mov r10, r14
    r10 = v11758;

    // 0x1426d9c08: xor r10, r9
    r10 = t152;

    // 0x1426d9c0b: imul r10, r9
    r10 = t153;

    // 0x1426d9c0f: mov rdx, r10
    rdx = v12007;

    // 0x1426d9c12: shr rdx, 0x3c
    rdx = t154;

    // 0x1426d9c16: mov r11, r10
    r11 = v12007;

    // 0x1426d9c1b: shr r11, cl
    r11 = t155;

    // 0x1426d9c1e: mov ecx, edx
    rcx = t156;

    // 0x1426d9c20: shr r11, cl
    r11 = t157;

    // 0x1426d9c23: xor r11, r10
    r11 = t158;

    // 0x1426d9c26: imul r11, r9
    r11 = t159;

    // 0x1426d9c2a: xor r11, rsi
    r11 = t160;

    // 0x1426d9c34: mov rsi, r11
    rsi = v12052;

    // 0x1426d9c37: sub rsi, r8
    rsi = t161;

    // 0x1426d9c3a: mov r13, r8
    r13 = v11854;

    // 0x1426d9c41: sub rsi, r15
    rsi = v12072;

    // 0x1426d9c44: mov r11, r15
    r11 = v11881;

    // 0x1426d9c55: mov r15, qword ptr [rbp - 0x160]
    r15 = v3038;

    // 0x1426d9c5c: mov rbx, r15
    rbx = v12116;

    // 0x1426d9c5f: xor rbx, r8
    rbx = t162;

    // 0x1426d9c62: imul rbx, r8
    rbx = t163;

    // 0x1426d9c66: mov rdx, rbx
    rdx = v12127;

    // 0x1426d9c69: shr rdx, 0x3c
    rdx = t164;

    // 0x1426d9c6d: mov rdi, r12
    rdi = v10187;

    // 0x1426d9c76: mov r9, rbx
    r9 = v12127;

    // 0x1426d9c7b: shr r9, cl
    r9 = t165;

    // 0x1426d9c7e: mov ecx, edx
    rcx = t166;

    // 0x1426d9c80: shr r9, cl
    r9 = t167;

    // 0x1426d9c8d: add r10, rsi
    r10 = t168;

    // 0x1426d9c9a: mov r14, r15
    r14 = v12116;

    // 0x1426d9c9d: mov r12, r15
    r12 = v12116;

    // 0x1426d9ca0: xor r14, rsi
    r14 = t169;

    // 0x1426d9ca3: imul r14, rsi
    r14 = t170;

    // 0x1426d9ca7: mov rdx, r14
    rdx = v12203;

    // 0x1426d9caa: shr rdx, 0x3c
    rdx = t171;

    // 0x1426d9cae: mov r15, r14
    r15 = v12203;

    // 0x1426d9cb3: shr r15, cl
    r15 = t172;

    // 0x1426d9cb6: mov ecx, edx
    rcx = t173;

    // 0x1426d9cb8: shr r15, cl
    r15 = t174;

    // 0x1426d9cbb: xor r9, rbx
    r9 = t175;

    // 0x1426d9cbe: imul r9, r8
    r9 = t176;

    // 0x1426d9cc2: xor r15, r14
    r15 = t177;

    // 0x1426d9cc5: imul r15, rsi
    r15 = t178;

    // 0x1426d9cd0: mov r8, qword ptr [rbp - 0x78]
    r8 = v4432;

    // 0x1426d9cdb: add rsi, r13
    rsi = v12080;

    // 0x1426d9cf6: xor r9, r15
    r9 = t179;

    // 0x1426d9d06: sete r13b
    r13 = t180;

    // 0x1426d9d1b: mov r11, r12
    r11 = v12194;

    // 0x1426d9d1e: mov rdi, r12
    rdi = v12194;

    // 0x1426d9d21: xor r11, r9
    r11 = t181;

    // 0x1426d9d24: imul r11, r9
    r11 = t182;

    // 0x1426d9d28: mov rdx, r11
    rdx = v12347;

    // 0x1426d9d2b: shr rdx, 0x3c
    rdx = t183;

    // 0x1426d9d2f: mov rbx, r11
    rbx = v12347;

    // 0x1426d9d34: shr rbx, cl
    rbx = t184;

    // 0x1426d9d37: mov ecx, edx
    rcx = t185;

    // 0x1426d9d39: shr rbx, cl
    rbx = t186;

    // 0x1426d9d46: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10381;

    // 0x1426d9d4e: xor rbx, r11
    rbx = t187;

    // 0x1426d9d51: imul rbx, r9
    rbx = t188;

    // 0x1426d9d55: xor rbx, r15
    rbx = t189;

    // 0x1426d9d68: sete r9b
    r9 = t190;

    // 0x1426d9d7d: mov r11, r12
    r11 = v12194;

    // 0x1426d9d80: xor r11, rbx
    r11 = t191;

    // 0x1426d9d83: imul r11, rbx
    r11 = t192;

    // 0x1426d9d87: mov rdx, r11
    rdx = v12463;

    // 0x1426d9d8a: shr rdx, 0x3c
    rdx = t193;

    // 0x1426d9d8e: mov r12, r11
    r12 = v12463;

    // 0x1426d9d93: shr r12, cl
    r12 = t194;

    // 0x1426d9d96: mov ecx, edx
    rcx = t195;

    // 0x1426d9d98: shr r12, cl
    r12 = t196;

    // 0x1426d9da5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10441;

    // 0x1426d9dad: xor r12, r11
    r12 = t197;

    // 0x1426d9db0: imul r12, rbx
    r12 = t198;

    // 0x1426d9db4: and r13b, r9b
    r13 = t199;

    // 0x1426d9dba: xor r12, r15
    r12 = t200;

    // 0x1426d9dcc: sete dl
    rdx = t201;

    // 0x1426d9dcf: mov r8d, edx
    r8 = t202;

    // 0x1426d9de2: mov r11, rdi
    r11 = v12338;

    // 0x1426d9de5: xor r11, r9
    r11 = t203;

    // 0x1426d9de8: imul r11, r9
    r11 = t204;

    // 0x1426d9dec: mov rdx, r11
    rdx = v12592;

    // 0x1426d9def: shr rdx, 0x3c
    rdx = t205;

    // 0x1426d9df3: mov rdi, r11
    rdi = v12592;

    // 0x1426d9df8: shr rdi, cl
    rdi = t206;

    // 0x1426d9dfb: mov ecx, edx
    rcx = t207;

    // 0x1426d9dfd: shr rdi, cl
    rdi = t208;

    // 0x1426d9e00: xor rdi, r11
    rdi = t209;

    // 0x1426d9e03: imul rdi, r9
    rdi = t210;

    // 0x1426d9e07: xor rdi, r15
    rdi = t211;

    // 0x1426d9e11: mov rax, rdi
    rax = v12637;

    // 0x1426d9e14: sub rax, qword ptr [rbp - 0x58]
    rax = t212;

    // 0x1426d9e18: sub rax, qword ptr [rbp - 0x40]
    rax = v12657;

    // 0x1426d9e1c: sub rax, r10
    rax = v12665;

    // 0x1426d9e1f: sub rax, r14
    rax = v12673;

    // 0x1426d9e2c: add rcx, rax
    rcx = t213;

    // 0x1426d9e36: add rsi, r14
    rsi = v12699;

    // 0x1426d9e55: add rdx, rcx
    rdx = v12717;

    // 0x1426d9e5c: mov rax, qword ptr [rbp - 0xf0]
    rax = v3675;

    // 0x1426d9e65: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3619;

    // 0x1426d9e6f: mov rsi, r9
    rsi = v12772;

    // 0x1426d9e72: add rsi, rax
    rsi = v12768;

    // 0x1426d9e7c: add rcx, rcx
    rcx = v12774;

    // 0x1426d9e7f: mov r9, rsi
    r9 = v12783;

    // 0x1426d9e82: sub r9, rcx
    r9 = v12810;

    // 0x1426d9e88: mov rax, qword ptr [rbp - 0x158]
    rax = v3440;

    // 0x1426d9e95: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3384;

    // 0x1426d9ea0: sub rdi, rcx
    rdi = v12831;

    // 0x1426d9eab: sub rdi, r8
    rdi = v12837;

    // 0x1426d9eae: mov r10, qword ptr [rbp - 0x118]
    r10 = v3496;

    // 0x1426d9eb9: sub rsi, rcx
    rsi = v12835;

    // 0x1426d9ebc: sub rsi, r8
    rsi = v12870;

    // 0x1426d9ebf: mov r8, rdi
    r8 = v12858;

    // 0x1426d9ec5: add rdi, rdi
    rdi = v12888;

    // 0x1426d9ecc: sub rsi, rdi
    rsi = v12878;

    // 0x1426d9ed3: mov r15, rax
    r15 = v12868;

    // 0x1426d9ed6: sub r15, rcx
    r15 = v12924;

    // 0x1426d9ed9: sub rax, rdx
    rax = v12868;

    // 0x1426d9edc: sub rax, rcx
    rax = v12934;

    // 0x1426d9edf: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3552;

    // 0x1426d9ee6: add r15, rcx
    r15 = v12950;

    // 0x1426d9ee9: sub r15, rdx
    r15 = v12952;

    // 0x1426d9eec: mov rdi, rsi
    rdi = v12914;

    // 0x1426d9ef2: add rsi, rsi
    rsi = v12970;

    // 0x1426d9ef5: mov r14, rax
    r14 = v12942;

    // 0x1426d9ef8: sub rax, rsi
    rax = v12942;

    // 0x1426d9efb: sub r15, rsi
    r15 = v12960;

    // 0x1426d9f07: add rax, rax
    rax = v13014;

    // 0x1426d9f0a: mov r12, r15
    r12 = v12995;

    // 0x1426d9f0d: sub r12, rax
    r12 = v13029;

    // 0x1426d9f13: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5814;

    // 0x1426d9f25: mov r11, r15
    r11 = v12995;

    // 0x1426d9f28: add r15, rdx
    r15 = v13050;

    // 0x1426d9f2b: sub r15, rax
    r15 = v13065;

    // 0x1426d9f2e: add rcx, rcx
    rcx = v13043;

    // 0x1426d9f31: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6650;

    // 0x1426d9f38: mov eax, edx
    rax = t214;

    // 0x1426d9f3e: add rax, r15
    rax = v13092;

    // 0x1426d9f41: sub rax, rcx
    rax = v13105;

    // 0x1426d9f44: mov r13, r15
    r13 = v13073;

    // 0x1426d9f47: sub r15, rcx
    r15 = v13073;

    // 0x1426d9f4a: mov rsi, r15
    rsi = v13123;

    // 0x1426d9f50: add r15, r15
    r15 = v13133;

    // 0x1426d9f53: mov rcx, rax
    rcx = v13113;

    // 0x1426d9f56: sub rax, r15
    rax = v13113;

    // 0x1426d9f60: mov r10, r9
    r10 = v12812;

    // 0x1426d9f70: mov rax, qword ptr [rbp - 0x50]
    rax = v12837;

    // 0x1426d9f7a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v12878;

    // 0x1426d9f8b: mov rdi, qword ptr [rbp - 0x100]
    rdi = v12987;

    // 0x1426d9f9f: and rcx, rdx
    rcx = t215;

    // 0x1426d9fb9: mov rcx, qword ptr [rbp - 0x180]
    rcx = v12783;

    // 0x1426da020: mov r10, qword ptr [rbp - 0x58]
    r10 = v13239;

    // 0x1426da02a: mov rax, qword ptr [rbp - 0xd0]
    rax = v13150;

    // 0x1426da03b: and rax, rcx
    rax = t216;

    // 0x1426da03e: mov r11, qword ptr [rbp - 0xc8]
    r11 = v13264;

    // 0x1426da048: adc r9d, edi
    r9 = t217;

    // 0x1426da055: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v10501;

    // 0x1426da077: adc edx, r8d
    rdx = t218;

    // 0x1426da07a: sub edx, r9d
    rdx = t219;

    // 0x1426da084: shl rdx, 0x23
    rdx = t220;

    // 0x1426da088: or rdx, rax
    rdx = t221;

    // 0x1426da095: imul rax, rdx
    rax = t222;

    // 0x1426da0a3: imul rcx, rdx
    rcx = t223;

    // 0x1426da0a7: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2971;

    // 0x1426da0ae: lea r9, [rcx + rdx]
    r9 = t224;

    // 0x1426da0b2: mov rdx, r9
    rdx = v13629;

    // 0x1426da0b5: mov r8, qword ptr [rbp - 8]
    r8 = v11165;

    // 0x1426da0bd: mov rsi, rcx
    rsi = v13623;

    // 0x1426da0c0: sub rsi, rdx
    rsi = v13639;

    // 0x1426da0c3: add rsi, qword ptr [rbp - 0x98]
    rsi = v13641;

    // 0x1426da0ca: mov r14, qword ptr [rbp - 0x18]
    r14 = v11363;

    // 0x1426da0ce: imul rsi, r14
    rsi = v13649;

    // 0x1426da0d2: lea rdi, [rdx + rsi]
    rdi = v13659;

    // 0x1426da0d6: add rax, rdi
    rax = t225;

    // 0x1426da0d9: sub r9, rdi
    r9 = t226;

    // 0x1426da0f4: add rcx, rdi
    rcx = t227;

    // 0x1426da0f7: sub rcx, rdx
    rcx = v13702;

    // 0x1426da0fa: sub rcx, rsi
    rcx = t228;

    // 0x1426da0fd: mov r11, qword ptr [rbp - 0x70]
    r11 = v11978;

    // 0x1426da101: mov rdx, r11
    rdx = v13726;

    // 0x1426da104: mov rbx, qword ptr [rbp - 0x30]
    rbx = v11864;

    // 0x1426da108: or rdx, rbx
    rdx = v13730;

    // 0x1426da112: mov r15, qword ptr [rbp - 0x38]
    r15 = v11485;

    // 0x1426da116: or rdx, r15
    rdx = v13750;

    // 0x1426da119: mov rsi, r9
    rsi = v13673;

    // 0x1426da120: add rax, rdx
    rax = v13665;

    // 0x1426da123: sub rcx, rdx
    rcx = v13718;

    // 0x1426da126: sub rsi, rdx
    rsi = v13759;

    // 0x1426da129: mov r10, qword ptr [rbp - 0x10]
    r10 = v12294;

    // 0x1426da131: add rax, rcx
    rax = v13765;

    // 0x1426da134: sub rsi, rcx
    rsi = v13781;

    // 0x1426da137: mov r9, qword ptr [rbp - 0x68]
    r9 = v12727;

    // 0x1426da13f: add rsi, rax
    rsi = v13795;

    // 0x1426da149: pshufd xmm4, xmm8, 0xee
    zmm4 = t229;

    // 0x1426da14f: movq rax, xmm8
    rax = t230;

    // 0x1426da154: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v2996;

    // 0x1426da15b: sub rdi, rax
    rdi = t231;

    // 0x1426da15e: movq rcx, xmm4
    rcx = t232;

    // 0x1426da163: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3025;

    // 0x1426da16a: sbb rsi, rcx
    rsi = t233;

    // 0x1426da16d: mov edx, dword ptr [rbp - 0x8c]
    rdx = t234;

    // 0x1426da173: and dl, byte ptr [rbp - 0x90]
    rdx = t235;

    // 0x1426da179: and dl, byte ptr [rbp - 0x78]
    rdx = t236;

    // 0x1426da17f: mov r13, qword ptr [rbp - 0x188]
    r13 = v12439;

    // 0x1426da198: or r13, rdx
    r13 = v13902;

    // 0x1426da19b: imul rsi, r13
    rsi = v13855;

    // 0x1426da19f: mov rdx, rdi
    rdx = v13843;

    // 0x1426da1a2: imul rdx, r13
    rdx = v13920;

    // 0x1426da1a6: add rdx, rax
    rdx = t237;

    // 0x1426da1b0: adc rsi, rcx
    rsi = t238;

    // 0x1426da1c4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9759;

    // 0x1426da1da: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3038;

    // 0x1426da1e1: add rsi, rcx
    rsi = t239;

    // 0x1426da1e4: add rcx, qword ptr [rbp - 0x108]
    rcx = t240;

    // 0x1426da1eb: mov rdx, r8
    rdx = v13633;

    // 0x1426da1f2: add rax, rdx
    rax = v13968;

    // 0x1426da1f5: sub rcx, rdx
    rcx = v13988;

    // 0x1426da1f8: sub rsi, rdx
    rsi = v13980;

    // 0x1426da1fb: imul rcx, r14
    rcx = v14010;

    // 0x1426da1ff: add rax, rcx
    rax = t241;

    // 0x1426da202: sub rsi, rcx
    rsi = t242;

    // 0x1426da205: mov r8, r9
    r8 = v13811;

    // 0x1426da208: mov r14, r9
    r14 = v13811;

    // 0x1426da20b: or r8, r10
    r8 = v13789;

    // 0x1426da20e: mov rdi, r8
    rdi = v14050;

    // 0x1426da211: or rdi, r11
    rdi = v13726;

    // 0x1426da214: mov r9, r11
    r9 = v13726;

    // 0x1426da217: mov rdx, rdi
    rdx = v14059;

    // 0x1426da21a: or rdx, rbx
    rdx = v13730;

    // 0x1426da224: or rdx, r15
    rdx = v13750;

    // 0x1426da22b: mov rcx, rsi
    rcx = v14038;

    // 0x1426da232: add rcx, rax
    rcx = v14030;

    // 0x1426da246: mov rax, qword ptr [rbp - 0x218]
    rax = v4769;

    // 0x1426da24d: imul rcx, rax
    rcx = t243;

    // 0x1426da25b: mov rsi, rax
    rsi = v14133;

    // 0x1426da25e: mul rdx
    rax = t244;
    rdx = t245;

    // 0x1426da261: mov r11, rax
    r11 = v14143;

    // 0x1426da264: mov r10, rdx
    r10 = v14144;

    // 0x1426da267: add r10, rcx
    r10 = t246;

    // 0x1426da274: mov rax, rsi
    rax = v14141;

    // 0x1426da277: mul rcx
    rax = t247;
    rdx = t248;

    // 0x1426da284: imul rcx, rsi
    rcx = t249;

    // 0x1426da288: add rdx, rcx
    rdx = t250;

    // 0x1426da28b: add rax, qword ptr [rbp - 0x240]
    rax = v14164;

    // 0x1426da292: adc rdx, qword ptr [rbp - 0x248]
    rdx = t251;

    // 0x1426da2a3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10561;

    // 0x1426da2ae: imul rdx, r13
    rdx = v14191;

    // 0x1426da2b2: imul rax, r13
    rax = v14183;

    // 0x1426da2b6: add rax, r11
    rax = t252;

    // 0x1426da2c0: adc rdx, r10
    rdx = t253;

    // 0x1426da2c7: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2971;

    // 0x1426da2ce: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3077;

    // 0x1426da2d5: sub rsi, rdx
    rsi = t254;

    // 0x1426da2df: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2854;

    // 0x1426da2e6: or rcx, rax
    rcx = v14289;

    // 0x1426da2e9: or rcx, r9
    rcx = v14291;

    // 0x1426da2f3: or r8, rcx
    r8 = v14298;

    // 0x1426da2f6: mov rcx, rsi
    rcx = v14272;

    // 0x1426da2f9: imul rcx, r8
    rcx = v14323;

    // 0x1426da2fd: add rcx, rdx
    rcx = t255;

    // 0x1426da311: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4825;

    // 0x1426da31b: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3079;

    // 0x1426da322: sub rsi, rcx
    rsi = t256;

    // 0x1426da32f: add rdx, rsi
    rdx = t257;

    // 0x1426da332: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2824;

    // 0x1426da339: or rsi, rax
    rsi = v14379;

    // 0x1426da33c: or rsi, r14
    rsi = v14381;

    // 0x1426da33f: imul rsi, rdx
    rsi = v14371;

    // 0x1426da350: add rax, rsi
    rax = t258;

    // 0x1426da357: pshufd xmm2, xmm5, 0xee
    zmm2 = t259;

    // 0x1426da35c: movq rax, xmm5
    rax = t260;

    // 0x1426da361: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3092;

    // 0x1426da368: sub rdx, rax
    rdx = t261;

    // 0x1426da36b: movq rcx, xmm2
    rcx = t262;

    // 0x1426da370: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3105;

    // 0x1426da377: sbb rsi, rcx
    rsi = t263;

    // 0x1426da37a: imul rsi, r13
    rsi = v14447;

    // 0x1426da37e: imul rdx, r13
    rdx = v14435;

    // 0x1426da382: add rdx, rax
    rdx = t264;

    // 0x1426da38c: adc rsi, rcx
    rsi = t265;

    // 0x1426da3a0: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3131;

    // 0x1426da3b8: imul rcx, r8
    rcx = v14511;

    // 0x1426da3eb: mov rax, qword ptr [rbp - 0x220]
    rax = v4690;

    // 0x1426da3f2: imul rcx, rax
    rcx = t266;

    // 0x1426da400: mov rsi, rax
    rsi = v14560;

    // 0x1426da403: mul rdx
    rax = t267;
    rdx = t268;

    // 0x1426da406: mov rbx, rax
    rbx = v14570;

    // 0x1426da409: mov r11, rdx
    r11 = v14571;

    // 0x1426da40c: add r11, rcx
    r11 = t269;

    // 0x1426da419: mov rax, rsi
    rax = v14568;

    // 0x1426da41c: mul rcx
    rax = t270;
    rdx = t271;

    // 0x1426da41f: mov r15, rax
    r15 = v14591;

    // 0x1426da422: mov r14, rdx
    r14 = v14592;

    // 0x1426da42f: imul rax, rsi
    rax = t272;

    // 0x1426da433: add r14, rax
    r14 = t273;

    // 0x1426da436: add r15, qword ptr [rbp - 0x250]
    r15 = v14596;

    // 0x1426da43d: adc r14, qword ptr [rbp - 0x258]
    r14 = t274;

    // 0x1426da444: imul r14, r13
    r14 = v14622;

    // 0x1426da448: imul r15, r13
    r15 = v14614;

    // 0x1426da44c: add r15, rbx
    r15 = t275;

    // 0x1426da44f: adc r14, r11
    r14 = t276;

    // 0x1426da45f: mov r8, qword ptr [rbp - 0x260]
    r8 = v3183;

    // 0x1426da473: mov rsi, qword ptr [rbp - 0x268]
    rsi = v3196;

    // 0x1426da491: imul rdx, r13
    rdx = v14687;

    // 0x1426da498: adc rsi, rcx
    rsi = v14673;

    // 0x1426da4c3: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3675;

    // 0x1426da4ca: mov rbx, qword ptr [rbp - 0x20]
    rbx = v13092;

    // 0x1426da4ce: add rdx, rbx
    rdx = v14771;

    // 0x1426da4d1: mov rcx, qword ptr [rbp - 0x210]
    rcx = v6658;

    // 0x1426da4d8: add rcx, rcx
    rcx = v14781;

    // 0x1426da4db: mov rax, rdx
    rax = v14773;

    // 0x1426da4de: mov r8, rdx
    r8 = v14773;

    // 0x1426da4e1: sub rax, rcx
    rax = v14791;

    // 0x1426da4e4: mov ecx, eax
    rcx = t214;

    // 0x1426da4e6: and ecx, 0x77af47d1
    rcx = t277;

    // 0x1426da4ec: add ecx, ecx
    rcx = t278;

    // 0x1426da4f3: lea rsi, [rax + rdx]
    rsi = t279;

    // 0x1426da4f7: mov r11, rsi
    r11 = v14824;

    // 0x1426da4fa: sub rsi, rcx
    rsi = t280;

    // 0x1426da507: and r11, r10
    r11 = t281;

    // 0x1426da50f: setb cl
    rcx = t282;

    // 0x1426da512: and rsi, r10
    rsi = t283;

    // 0x1426da51a: seta dl
    rdx = t284;

    // 0x1426da520: adc ecx, 0
    rcx = t285;

    // 0x1426da526: sbb ecx, edx
    rcx = t286;

    // 0x1426da528: shl rcx, 0x23
    rcx = t287;

    // 0x1426da52c: or rcx, rsi
    rcx = t288;

    // 0x1426da539: imul rax, rcx
    rax = t289;

    // 0x1426da547: imul rdx, rcx
    rdx = t290;

    // 0x1426da54b: mov rsi, qword ptr [rbp - 8]
    rsi = v11165;

    // 0x1426da54f: or rsi, qword ptr [rbp - 0x18]
    rsi = v11363;

    // 0x1426da553: or rsi, qword ptr [rbp - 0x38]
    rsi = v14948;

    // 0x1426da557: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v3209;

    // 0x1426da55e: lea r8, [rdx + rcx]
    r8 = t291;

    // 0x1426da562: imul rsi, r8
    rsi = v14964;

    // 0x1426da566: add rax, rsi
    rax = t292;

    // 0x1426da569: add rdx, qword ptr [rbp - 0x190]
    rdx = t293;

    // 0x1426da570: sub rdx, rsi
    rdx = t294;

    // 0x1426da573: sub r8, rsi
    r8 = t295;

    // 0x1426da57b: add rax, rdx
    rax = v14970;

    // 0x1426da57e: sub r8, rdx
    r8 = v14994;

    // 0x1426da585: add r8, rax
    r8 = v15006;

    // 0x1426da592: mov rax, qword ptr [rbp - 0x238]
    rax = v4850;

    // 0x1426da599: imul rsi, rax
    rsi = t296;

    // 0x1426da5a7: mov r12, rax
    r12 = v15036;

    // 0x1426da5aa: mul rdx
    rax = t297;
    rdx = t298;

    // 0x1426da5ad: mov r11, rax
    r11 = v15046;

    // 0x1426da5b0: mov rdi, rdx
    rdi = v15047;

    // 0x1426da5b3: add rdi, rsi
    rdi = t299;

    // 0x1426da5c0: mov rax, r12
    rax = v15044;

    // 0x1426da5c3: mul rdx
    rax = t300;
    rdx = t301;

    // 0x1426da5c6: mov rcx, rax
    rcx = v15067;

    // 0x1426da5d3: imul rsi, r12
    rsi = t302;

    // 0x1426da5d7: add rdx, rsi
    rdx = t303;

    // 0x1426da5da: add rcx, qword ptr [rbp - 0x270]
    rcx = v15072;

    // 0x1426da5e1: adc rdx, qword ptr [rbp - 0x278]
    rdx = t304;

    // 0x1426da5f2: mov rax, qword ptr [rbp - 0x128]
    rax = v10621;

    // 0x1426da5fd: imul rdx, r13
    rdx = v15096;

    // 0x1426da601: imul rcx, r13
    rcx = v15088;

    // 0x1426da605: add rcx, r11
    rcx = t305;

    // 0x1426da608: adc rdx, rdi
    rdx = t306;

    // 0x1426da60b: mov r9, qword ptr [rbp - 0x158]
    r9 = v3440;

    // 0x1426da612: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3496;

    // 0x1426da619: add r9, rbx
    r9 = v15153;

    // 0x1426da61c: mov rax, qword ptr [rbp - 0x228]
    rax = v5323;

    // 0x1426da623: add rax, rax
    rax = v15163;

    // 0x1426da626: mov r12, r9
    r12 = v15155;

    // 0x1426da629: sub r12, rax
    r12 = v15173;

    // 0x1426da63f: mov r11, rax
    r11 = v15200;

    // 0x1426da642: sub rax, rsi
    rax = v15200;

    // 0x1426da645: mov rsi, r12
    rsi = v15175;

    // 0x1426da673: mov rbx, qword ptr [rbp - 0x60]
    rbx = v10681;

    // 0x1426da67f: mov r12, qword ptr [rbp - 0x230]
    r12 = v2673;

    // 0x1426da686: mov r11, qword ptr [rbp - 0x40]
    r11 = v12749;

    // 0x1426da68e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v13817;

    // 0x1426da69a: mov r9, qword ptr [rbp - 0x198]
    r9 = v13945;

    // 0x1426da6a6: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v13926;

    // 0x1426da6b2: mov r9, qword ptr [rbp - 0x160]
    r9 = v14112;

    // 0x1426da6be: mov r9, qword ptr [rbp - 0x48]
    r9 = v14249;

    // 0x1426da6c7: mov r9, qword ptr [rbp - 0xc0]
    r9 = v14230;

    // 0x1426da6d3: mov r9, qword ptr [rbp - 0x110]
    r9 = v14329;

    // 0x1426da6df: mov r9, qword ptr [rbp - 0x28]
    r9 = v14409;

    // 0x1426da6e8: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v14482;

    // 0x1426da6f4: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v14463;

    // 0x1426da700: mov r9, qword ptr [rbp - 0x150]
    r9 = v14539;

    // 0x1426da71f: mov r9, qword ptr [rbp - 0x140]
    r9 = v14750;

    // 0x1426da72e: mov r9, qword ptr [rbp - 0x148]
    r9 = v14729;

    // 0x1426da75b: or rdi, rax
    rdi = v15245;

    // 0x1426da77a: add rcx, qword ptr [rbp - 0x280]
    rcx = v15585;

    // 0x1426da781: mov r10, qword ptr [rbp - 0x18]
    r10 = v11363;

    // 0x1426da785: mov rdx, qword ptr [rbp - 0x108]
    rdx = v14070;

    // 0x1426da78c: or rdx, r10
    rdx = v15597;

    // 0x1426da78f: mov r9, qword ptr [rbp - 8]
    r9 = v11165;

    // 0x1426da793: or rdx, r9
    rdx = v15601;

    // 0x1426da796: mov r11, qword ptr [rbp - 0x38]
    r11 = v11485;

    // 0x1426da79a: or rdx, r11
    rdx = v15610;

    // 0x1426da79d: imul rcx, rdx
    rcx = v15589;

    // 0x1426da7ac: pshufd xmm0, xmm3, 0xee
    zmm0 = t307;

    // 0x1426da7b1: movq rax, xmm3
    rax = t308;

    // 0x1426da7b6: mov rdx, qword ptr [rbp - 0x288]
    rdx = v3302;

    // 0x1426da7bd: sub rdx, rax
    rdx = t309;

    // 0x1426da7c0: movq rcx, xmm0
    rcx = t310;

    // 0x1426da7c5: mov rsi, qword ptr [rbp - 0x290]
    rsi = v3315;

    // 0x1426da7cc: sbb rsi, rcx
    rsi = t311;

    // 0x1426da7cf: imul rsi, r13
    rsi = v15668;

    // 0x1426da7d3: imul rdx, r13
    rdx = v15656;

    // 0x1426da7d7: add rdx, rax
    rdx = t312;

    // 0x1426da7da: adc rsi, rcx
    rsi = t313;

    // 0x1426da7ed: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v3328;

    // 0x1426da7f4: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3209;

    // 0x1426da7fb: sub rcx, rax
    rcx = t314;

    // 0x1426da7fe: mov rsi, qword ptr [rbp - 0x168]
    rsi = v14298;

    // 0x1426da805: imul rsi, rcx
    rsi = v15726;

    // 0x1426da809: mov rdx, qword ptr [rbp - 0x138]
    rdx = v13683;

    // 0x1426da810: sub rdx, rax
    rdx = t315;

    // 0x1426da813: add rax, rsi
    rax = t316;

    // 0x1426da816: sub rdx, rsi
    rdx = t317;

    // 0x1426da819: sub rcx, rsi
    rcx = t318;

    // 0x1426da81c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12294;

    // 0x1426da824: add rax, rdx
    rax = v15750;

    // 0x1426da827: sub rcx, rdx
    rcx = v15766;

    // 0x1426da82a: mov r14, qword ptr [rbp - 0x68]
    r14 = v12727;

    // 0x1426da832: add rcx, rax
    rcx = v15780;

    // 0x1426da835: mov rax, rcx
    rax = v15802;

    // 0x1426da838: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4825;

    // 0x1426da848: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3330;

    // 0x1426da84f: mov rdx, rsi
    rdx = v15831;

    // 0x1426da852: shr rdx, cl
    rdx = t319;

    // 0x1426da867: imul rax, rdx
    rax = t320;

    // 0x1426da875: imul rcx, rdx
    rcx = t321;

    // 0x1426da883: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t322;

    // 0x1426da88b: add rsi, rcx
    rsi = t323;

    // 0x1426da88e: add rdx, rcx
    rdx = t324;

    // 0x1426da891: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v13732;

    // 0x1426da898: or rcx, r10
    rcx = v15597;

    // 0x1426da89b: or rcx, r9
    rcx = v15889;

    // 0x1426da89e: or rcx, r11
    rcx = v15896;

    // 0x1426da8a1: imul rcx, rsi
    rcx = v15871;

    // 0x1426da8a5: add rax, rcx
    rax = t325;

    // 0x1426da8a8: sub rdx, rcx
    rdx = t326;

    // 0x1426da8ab: sub rsi, rcx
    rsi = t327;

    // 0x1426da8b2: add rax, rdx
    rax = v15914;

    // 0x1426da8b5: sub rsi, rdx
    rsi = v15930;

    // 0x1426da8b8: mov rcx, rsi
    rcx = v15950;

    // 0x1426da8bf: add rcx, rax
    rcx = v15942;

    // 0x1426da8c2: mov rdi, rcx
    rdi = v15964;

    // 0x1426da8c5: mov r8, qword ptr [rbp - 0xd0]
    r8 = v13150;

    // 0x1426da8cc: mov eax, r8d
    rax = t214;

    // 0x1426da8cf: and eax, 0x72504ebd
    rax = t328;

    // 0x1426da8d4: add eax, eax
    rax = t329;

    // 0x1426da8db: add r8, rcx
    r8 = t330;

    // 0x1426da8de: mov rdx, r8
    rdx = v15997;

    // 0x1426da8e1: sub r8, rax
    r8 = t331;

    // 0x1426da8ee: and rdx, rax
    rdx = t332;

    // 0x1426da8f6: setb sil
    rsi = t333;

    // 0x1426da8fa: and r8, rax
    r8 = t334;

    // 0x1426da900: sbb esi, 0
    rsi = t335;

    // 0x1426da90b: add esi, dword ptr [rbp - 0xe0]
    rsi = t336;

    // 0x1426da911: shl rsi, 0x23
    rsi = t337;

    // 0x1426da915: or rsi, r8
    rsi = t338;

    // 0x1426da922: imul rax, rsi
    rax = t339;

    // 0x1426da930: imul rcx, rsi
    rcx = t340;

    // 0x1426da948: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3343;

    // 0x1426da94f: add rsi, rcx
    rsi = t341;

    // 0x1426da952: add rdx, rcx
    rdx = t342;

    // 0x1426da955: mov rcx, rsi
    rcx = v16130;

    // 0x1426da958: mov rdi, rsi
    rdi = v16130;

    // 0x1426da95f: sub rdx, rcx
    rdx = v16138;

    // 0x1426da96c: add rsi, rdx
    rsi = t343;

    // 0x1426da96f: add rax, rcx
    rax = v16101;

    // 0x1426da972: mov rdx, rdi
    rdx = v16148;

    // 0x1426da975: sub rdx, rcx
    rdx = v16180;

    // 0x1426da978: imul rsi, r10
    rsi = v16164;

    // 0x1426da97c: add rax, rsi
    rax = t344;

    // 0x1426da97f: sub rdx, rsi
    rdx = t345;

    // 0x1426da987: add rdx, rax
    rdx = v16194;

    // 0x1426da98a: mov rdi, rdx
    rdi = v16214;

    // 0x1426da99a: mov r8, qword ptr [rbp - 0x298]
    r8 = v3356;

    // 0x1426da9ae: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v3369;

    // 0x1426da9c8: imul rsi, r13
    rsi = v16265;

    // 0x1426da9cc: imul rdx, r13
    rdx = v16257;

    // 0x1426daa19: mov rdi, r9
    rdi = v15608;

    // 0x1426daa2a: sub rax, rcx
    rax = v16366;

    // 0x1426daa2d: mov r8, qword ptr [rbp - 0x30]
    r8 = v11864;

    // 0x1426daa35: add rax, rcx
    rax = v16362;

    // 0x1426daa38: mov rdx, qword ptr [rbp - 0x120]
    rdx = v12052;

    // 0x1426daa3f: sub rdx, rax
    rdx = v16390;

    // 0x1426daa4c: add rcx, rdx
    rcx = t346;

    // 0x1426daa4f: mov r9, qword ptr [rbp - 0x70]
    r9 = v11978;

    // 0x1426daa61: sub rsi, rax
    rsi = v16416;

    // 0x1426daa64: sub rsi, rcx
    rsi = v16418;

    // 0x1426daa6b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12637;

    // 0x1426daa72: sub rdx, rax
    rdx = v16438;

    // 0x1426daa75: sub rdx, rcx
    rdx = v16440;

    // 0x1426daa78: sub rdx, rsi
    rdx = v16448;

    // 0x1426daa7b: mov r15, rdx
    r15 = v16456;

    // 0x1426daa88: add rdx, r15
    rdx = t347;

    // 0x1426daa8b: add rax, qword ptr [rbp - 0x1f8]
    rax = v2792;

    // 0x1426daa92: add rax, rcx
    rax = v16476;

    // 0x1426daa95: add rax, rsi
    rax = v16484;

    // 0x1426daaa9: add rcx, rdx
    rcx = v16502;

    // 0x1426daada: add rcx, rdx
    rcx = v16545;

    // 0x1426daadd: imul rcx, r10
    rcx = v16547;

    // 0x1426daaf5: sub rdx, rsi
    rdx = v16559;

    // 0x1426dab09: sub rdx, rdi
    rdx = v16581;

    // 0x1426dab1d: sub rdx, r8
    rdx = v16603;

    // 0x1426dab31: sub rdx, r9
    rdx = v16625;

    // 0x1426dab45: add rax, qword ptr [rbp - 0x1c0]
    rax = v3170;

    // 0x1426dab4f: add rax, rsi
    rax = v16677;

    // 0x1426dab52: add rax, rdi
    rax = v16685;

    // 0x1426dab55: add rax, r8
    rax = v16693;

    // 0x1426dab58: add rax, r9
    rax = v16701;

    // 0x1426dab5b: add rax, r10
    rax = v16709;

    // 0x1426dab76: pop rbp
    rbp = v2057;

    // 0x1403abf2e: mov rsp, r12
    rsp = v15316;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15331;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = t348;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15370;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = t349;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v15409;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v15422;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = t350;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = t351;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15026;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = t352;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15630;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = t353;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15810;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15972;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16222;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v16776;

    // 0x140043b5b: mov rdi, rdx
    rdi = v16831;

    // 0x140043b5e: mov rbx, rcx
    rbx = v16769;

    // 0x140043b6b: mov rdx, rcx
    rdx = v16769;

    // 0x140043b6e: imul rdx, rax
    rdx = t354;

    // 0x140043b72: mov r15, rdx
    r15 = v17050;

    // 0x140043b75: shr r15, 0x20
    r15 = t355;

    // 0x140043b79: mov rcx, rdx
    rcx = v17050;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t356;

    // 0x140043b80: shr r15, cl
    r15 = t357;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t358;

    // 0x140043b90: imul r15, rax
    r15 = t359;

    // 0x140043b94: xor r15, rbx
    r15 = t360;

    // 0x140043ba1: imul rax, r15
    rax = t361;

    // 0x140043baf: xor r8, rax
    r8 = t362;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v17121;

    // 0x14027c200: mov rax, rcx
    rax = v17123;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t363;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t364;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t379;
    *(uint8_t*)0x7fff001fee96 = t380;
    *(uint8_t*)0x7fff001fee95 = t381;
    *(uint8_t*)0x7fff001fee94 = t382;
    *(uint8_t*)0x7fff001fee93 = t383;
    *(uint8_t*)0x7fff001fee92 = t384;
    *(uint8_t*)0x7fff001fee91 = t385;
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
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t400;
    *(uint8_t*)0x7fff001fef2e = t401;
    *(uint8_t*)0x7fff001fef2d = t402;
    *(uint8_t*)0x7fff001fef2c = t403;
    *(uint8_t*)0x7fff001fef2b = t404;
    *(uint8_t*)0x7fff001fef2a = t405;
    *(uint8_t*)0x7fff001fef29 = t406;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140491c64: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fcdc0b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fcdc1c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426d7f7c: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426d7f8b: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0xc0;
    *(uint8_t*)0x7fff001fec3e = 0x41;
    *(uint8_t*)0x7fff001fec3d = 0x1a;
    *(uint8_t*)0x7fff001fec3c = 0x56;
    *(uint8_t*)0x7fff001fec3b = 0x7a;
    *(uint8_t*)0x7fff001fec3a = 0xc;
    *(uint8_t*)0x7fff001fec39 = 0x38;
    *(uint64_t*)0x7fff001fec38 = v2792;

    // 0x1426d7fa6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9423020f66d4fb67;

    // 0x1426d7fac: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v2824;

    // 0x1426d7fbf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa24d5a3509c4cc4d;

    // 0x1426d7fc5: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v2854;

    // 0x1426d7fd6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x350898842ccd9f43;

    // 0x1426d7fed: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa24d5a3509c4cc4e;

    // 0x1426d8001: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9423020f66d4fb68;

    // 0x1426d8014: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x350898842ccd9f44;

    // 0x1426d8049: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t449;
    *(uint8_t*)0x7fff001fecee = t450;
    *(uint8_t*)0x7fff001feced = t451;
    *(uint8_t*)0x7fff001fecec = t452;
    *(uint8_t*)0x7fff001feceb = t453;
    *(uint8_t*)0x7fff001fecea = t454;
    *(uint8_t*)0x7fff001fece9 = t455;
    *(uint64_t*)0x7fff001fece8 = v2971;

    // 0x1426d805c: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v2996;

    // 0x1426d80a7: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3025;

    // 0x1426d80b3: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t456;
    *(uint8_t*)0x7fff001fecd6 = t457;
    *(uint8_t*)0x7fff001fecd5 = t458;
    *(uint8_t*)0x7fff001fecd4 = t459;
    *(uint8_t*)0x7fff001fecd3 = t460;
    *(uint8_t*)0x7fff001fecd2 = t461;
    *(uint8_t*)0x7fff001fecd1 = t462;
    *(uint64_t*)0x7fff001fecd0 = v3038;

    // 0x1426d80bf: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3051;

    // 0x1426d80cb: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3064;

    // 0x1426d80dc: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t463;
    *(uint8_t*)0x7fff001fecf6 = t464;
    *(uint8_t*)0x7fff001fecf5 = t465;
    *(uint8_t*)0x7fff001fecf4 = t466;
    *(uint8_t*)0x7fff001fecf3 = t467;
    *(uint8_t*)0x7fff001fecf2 = t468;
    *(uint8_t*)0x7fff001fecf1 = t469;
    *(uint64_t*)0x7fff001fecf0 = v3079;

    // 0x1426d80e8: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v3092;

    // 0x1426d80f4: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v3105;

    // 0x1426d8103: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t470;
    *(uint8_t*)0x7fff001fed2e = t471;
    *(uint8_t*)0x7fff001fed2d = t472;
    *(uint8_t*)0x7fff001fed2c = t473;
    *(uint8_t*)0x7fff001fed2b = t474;
    *(uint8_t*)0x7fff001fed2a = t475;
    *(uint8_t*)0x7fff001fed29 = t476;
    *(uint64_t*)0x7fff001fed28 = v3118;

    // 0x1426d8112: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3131;

    // 0x1426d8121: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3144;

    // 0x1426d8130: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3157;

    // 0x1426d813f: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x40;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x3d;
    *(uint64_t*)0x7fff001fec70 = v3170;

    // 0x1426d814e: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3183;

    // 0x1426d815d: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3196;

    // 0x1426d816c: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t477;
    *(uint8_t*)0x7fff001fec46 = t478;
    *(uint8_t*)0x7fff001fec45 = t479;
    *(uint8_t*)0x7fff001fec44 = t480;
    *(uint8_t*)0x7fff001fec43 = t481;
    *(uint8_t*)0x7fff001fec42 = t482;
    *(uint8_t*)0x7fff001fec41 = t483;
    *(uint64_t*)0x7fff001fec40 = v3209;

    // 0x1426d817b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3222;

    // 0x1426d8187: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t484;
    *(uint8_t*)0x7fff001fedce = t485;
    *(uint8_t*)0x7fff001fedcd = t486;
    *(uint8_t*)0x7fff001fedcc = t487;
    *(uint8_t*)0x7fff001fedcb = t488;
    *(uint8_t*)0x7fff001fedca = t489;
    *(uint8_t*)0x7fff001fedc9 = t490;
    *(uint64_t*)0x7fff001fedc8 = v3235;

    // 0x1426d819b: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v3250;

    // 0x1426d81aa: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3263;

    // 0x1426d81b9: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t491;
    *(uint8_t*)0x7fff001fee16 = t492;
    *(uint8_t*)0x7fff001fee15 = t493;
    *(uint8_t*)0x7fff001fee14 = t494;
    *(uint8_t*)0x7fff001fee13 = t495;
    *(uint8_t*)0x7fff001fee12 = t496;
    *(uint8_t*)0x7fff001fee11 = t497;
    *(uint64_t*)0x7fff001fee10 = v3276;

    // 0x1426d81c5: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3289;

    // 0x1426d81d4: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v3302;

    // 0x1426d81e3: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v3315;

    // 0x1426d81fa: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t498;
    *(uint8_t*)0x7fff001fec8e = t499;
    *(uint8_t*)0x7fff001fec8d = t500;
    *(uint8_t*)0x7fff001fec8c = t501;
    *(uint8_t*)0x7fff001fec8b = t502;
    *(uint8_t*)0x7fff001fec8a = t503;
    *(uint8_t*)0x7fff001fec89 = t504;
    *(uint64_t*)0x7fff001fec88 = v3330;

    // 0x1426d8209: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t505;
    *(uint8_t*)0x7fff001feca6 = t506;
    *(uint8_t*)0x7fff001feca5 = t507;
    *(uint8_t*)0x7fff001feca4 = t508;
    *(uint8_t*)0x7fff001feca3 = t509;
    *(uint8_t*)0x7fff001feca2 = t510;
    *(uint8_t*)0x7fff001feca1 = t511;
    *(uint64_t*)0x7fff001feca0 = v3343;

    // 0x1426d8218: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v3356;

    // 0x1426d8227: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v3369;

    // 0x1426d823b: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3384;

    // 0x1426d8276: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3440;

    // 0x1426d82b1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3496;

    // 0x1426d82ec: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3552;

    // 0x1426d8317: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2938;

    // 0x1426d832b: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3619;

    // 0x1426d8366: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3675;

    // 0x1426d83a2: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v3077;

    // 0x1426d83af: cmp edi, 0x28
    *(bytes<0>*)<sym> = 0x400;

    // 0x1426d83cc: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180000;

    // 0x1426d83f1: mov qword ptr [rdx + r11], rdi
    *(uint64_t*)0x7fff001fec50 = v3857;

    // 0x1426d8433: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fec57 = t512;
    *(uint8_t*)0x7fff001fec56 = t513;
    *(uint8_t*)0x7fff001fec55 = t514;
    *(uint8_t*)0x7fff001fec54 = t515;
    *(uint8_t*)0x7fff001fec53 = t516;
    *(uint8_t*)0x7fff001fec52 = t517;
    *(uint8_t*)0x7fff001fec51 = t518;
    *(uint64_t*)0x7fff001fec50 = v3925;

    // 0x1426d84a9: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7fff001fec57 = t519;
    *(uint8_t*)0x7fff001fec56 = t520;
    *(uint8_t*)0x7fff001fec55 = t521;
    *(uint8_t*)0x7fff001fec54 = t522;
    *(uint8_t*)0x7fff001fec53 = t523;
    *(uint8_t*)0x7fff001fec52 = t524;
    *(uint8_t*)0x7fff001fec51 = t525;
    *(uint64_t*)0x7fff001fec50 = v4049;

    // 0x1426d8526: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x7fff001fec57 = t526;
    *(uint8_t*)0x7fff001fec56 = t527;
    *(uint8_t*)0x7fff001fec55 = t528;
    *(uint8_t*)0x7fff001fec54 = t529;
    *(uint8_t*)0x7fff001fec53 = t530;
    *(uint8_t*)0x7fff001fec52 = t531;
    *(uint8_t*)0x7fff001fec51 = t532;
    *(uint64_t*)0x7fff001fec50 = v4200;

    // 0x1426d859d: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x7fff001fec57 = t533;
    *(uint8_t*)0x7fff001fec56 = t534;
    *(uint8_t*)0x7fff001fec55 = t535;
    *(uint8_t*)0x7fff001fec54 = t536;
    *(uint8_t*)0x7fff001fec53 = t537;
    *(uint8_t*)0x7fff001fec52 = t538;
    *(uint8_t*)0x7fff001fec51 = t539;
    *(uint64_t*)0x7fff001fec50 = v4337;

    // 0x1426d85ef: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = t540;
    *(uint8_t*)0x7fff001fec4e = t541;
    *(uint8_t*)0x7fff001fec4d = t542;
    *(uint8_t*)0x7fff001fec4c = t543;
    *(uint8_t*)0x7fff001fec4b = t544;
    *(uint8_t*)0x7fff001fec4a = t545;
    *(uint8_t*)0x7fff001fec49 = t546;
    *(uint64_t*)0x7fff001fec48 = v3328;

    // 0x1426d860a: mov qword ptr [rdi + rdx], rcx
    *(uint64_t*)0x7fff001fec50 = v4465;

    // 0x1426d8684: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fec57 = t547;
    *(uint8_t*)0x7fff001fec56 = t548;
    *(uint8_t*)0x7fff001fec55 = t549;
    *(uint8_t*)0x7fff001fec54 = t550;
    *(uint8_t*)0x7fff001fec53 = t551;
    *(uint8_t*)0x7fff001fec52 = t552;
    *(uint8_t*)0x7fff001fec51 = t553;
    *(uint64_t*)0x7fff001fec50 = v4602;

    // 0x1426d86d0: mov ecx, dword ptr [rdx + r10]
    *(bytes<0>*)<sym> = t554;

    // 0x1426d86d4: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t555;
    *(uint8_t*)0x7fff001fec16 = t556;
    *(uint8_t*)0x7fff001fec15 = t557;
    *(uint8_t*)0x7fff001fec14 = t558;
    *(uint8_t*)0x7fff001fec13 = t551;
    *(uint8_t*)0x7fff001fec12 = t552;
    *(uint8_t*)0x7fff001fec11 = t553;
    *(uint64_t*)0x7fff001fec10 = v4690;

    // 0x1426d86df: movdqu xmm5, xmmword ptr [rdi + r10]
    *(bytes<0>*)<sym> = t559;

    // 0x1426d8723: mov ecx, dword ptr [rdx + r10]
    *(bytes<0>*)<sym> = t554;

    // 0x1426d8727: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t560;
    *(uint8_t*)0x7fff001fec1e = t561;
    *(uint8_t*)0x7fff001fec1d = t562;
    *(uint8_t*)0x7fff001fec1c = t563;
    *(uint8_t*)0x7fff001fec1b = t551;
    *(uint8_t*)0x7fff001fec1a = t552;
    *(uint8_t*)0x7fff001fec19 = t553;
    *(uint64_t*)0x7fff001fec18 = v4769;

    // 0x1426d8732: movdqu xmm3, xmmword ptr [rdi + r10]
    *(bytes<0>*)<sym> = t559;

    // 0x1426d8779: mov ecx, dword ptr [rdx + r10]
    *(bytes<0>*)<sym> = t554;

    // 0x1426d877d: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t564;
    *(uint8_t*)0x7fff001febfe = t565;
    *(uint8_t*)0x7fff001febfd = t566;
    *(uint8_t*)0x7fff001febfc = t567;
    *(uint8_t*)0x7fff001febfb = t551;
    *(uint8_t*)0x7fff001febfa = t552;
    *(uint8_t*)0x7fff001febf9 = t553;
    *(uint64_t*)0x7fff001febf8 = v4850;

    // 0x1426d8788: movdqu xmm8, xmmword ptr [rax + r10]
    *(bytes<0>*)<sym> = t559;

    // 0x1426d87e0: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4383;

    // 0x1426d8833: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x43;
    *(uint8_t*)0x7fff001fed4e = 0x83;
    *(uint8_t*)0x7fff001fed4d = 0xe4;
    *(uint8_t*)0x7fff001fed4c = 0xe3;
    *(uint8_t*)0x7fff001fed4b = 0xa7;
    *(uint8_t*)0x7fff001fed4a = 0x2d;
    *(uint8_t*)0x7fff001fed49 = 0xe6;
    *(uint64_t*)0x7fff001fed48 = v4825;

    // 0x1426d883a: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v5036;

    // 0x1426d8864: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4432;

    // 0x1426d8873: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fec50 = v5126;

    // 0x1426d888a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5153;

    // 0x1426d888e: mov qword ptr [rbp - 0x230], r12
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x7f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xee;
    *(uint64_t*)0x7fff001fec00 = v2673;

    // 0x1426d88a3: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d88a9: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5186;

    // 0x1426d88d7: cmp r8, rdi
    *(bytes<0>*)<sym> = v5278;

    // 0x1426d88f9: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v5323;

    // 0x1426d8916: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5363;

    // 0x1426d8923: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5387;

    // 0x1426d8931: mov dword ptr [rbp - 0xb8], r11d
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1426d8999: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d89a8: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d89c6: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d89d1: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8a03: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8a6d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5836;

    // 0x1426d8ac6: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v5814;

    // 0x1426d8ad7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5980;

    // 0x1426d8aea: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1426d8af2: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8af8: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8b16: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8b1d: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x1ef03;

    // 0x1426d8b40: cmp rcx, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v6159;

    // 0x1426d8b79: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6242;

    // 0x1426d8b82: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6260;

    // 0x1426d8b8d: mov dword ptr [rbp - 0x180], r14d
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1426d8bc5: mov dword ptr [rbp - 0x1cc], ecx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x1426d8be9: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8c00: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8c14: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8c1a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x1be32;

    // 0x1426d8c5b: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8c97: mov eax, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1426d8ca8: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6658;

    // 0x1426d8caf: lea r11d, [rax + rdx]
    *(bytes<0>*)<sym> = t569;

    // 0x1426d8ccd: mov r8d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x1426d8cd0: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t570;
    *(uint8_t*)0x7fff001fed6e = t571;
    *(uint8_t*)0x7fff001fed6d = t572;
    *(uint8_t*)0x7fff001fed6c = t573;
    *(uint8_t*)0x7fff001fed6b = t574;
    *(uint8_t*)0x7fff001fed6a = t575;
    *(uint8_t*)0x7fff001fed69 = t576;
    *(uint64_t*)0x7fff001fed68 = v6650;

    // 0x1426d8cdc: and r8d, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1426d8cdf: and r14d, eax
    *(bytes<0>*)<sym> = t578;

    // 0x1426d8ce5: and edi, eax
    *(bytes<0>*)<sym> = t578;

    // 0x1426d8cea: and r10d, 0x47d1
    *(bytes<0>*)<sym> = t579;

    // 0x1426d8cf1: add r10d, r10d
    *(bytes<0>*)<sym> = t580;

    // 0x1426d8cf9: lea ebx, [r11 + rcx]
    *(bytes<0>*)<sym> = t581;

    // 0x1426d8cfd: and ebx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1426d8cff: neg r10d
    *(bytes<0>*)<sym> = t583;

    // 0x1426d8d0a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6798;

    // 0x1426d8d0e: mov r15d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x1426d8d11: shr r15d, 0x11
    *(bytes<0>*)<sym> = t584;

    // 0x1426d8d1d: mov eax, edx
    *(bytes<0>*)<sym> = t569;

    // 0x1426d8d1f: shr eax, 0x10
    *(bytes<0>*)<sym> = t585;

    // 0x1426d8d22: mov dword ptr [rbp - 0x1c8], eax
    *(uint8_t*)0x7fff001fec6b = t586;
    *(uint8_t*)0x7fff001fec6a = t587;
    *(uint8_t*)0x7fff001fec69 = t588;
    *(uint8_t*)0x7fff001fec68 = t589;
    *(uint32_t*)0x7fff001fec68 = v6848;

    // 0x1426d8d2a: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8d31: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8d34: lea esi, [r11 + r10 + 0x147d1]
    *(bytes<0>*)<sym> = t590;

    // 0x1426d8d43: sub r10d, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1426d8d46: shr edi, 0x10
    *(bytes<0>*)<sym> = t592;

    // 0x1426d8d49: lea eax, [rdi + r10*2]
    *(bytes<0>*)<sym> = t593;

    // 0x1426d8d4d: and eax, 0x77af
    *(bytes<0>*)<sym> = t594;

    // 0x1426d8d57: and esi, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x1426d8d59: cmp ebx, esi
    *(bytes<0>*)<sym> = t596;

    // 0x1426d8d64: cmp ebx, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x1426d8d6b: sub r10d, eax
    *(bytes<0>*)<sym> = t598;

    // 0x1426d8d6e: shl r10d, 0x11
    *(bytes<0>*)<sym> = t599;

    // 0x1426d8d72: lea eax, [r10 + rsi]
    *(bytes<0>*)<sym> = t600;

    // 0x1426d8d76: add eax, 0x77ae0000
    *(bytes<0>*)<sym> = t601;

    // 0x1426d8d7b: mov dword ptr [r9 + r12], eax
    *(uint8_t*)0x7fff001fec53 = t602;
    *(uint8_t*)0x7fff001fec52 = t603;
    *(uint8_t*)0x7fff001fec51 = t604;
    *(uint32_t*)0x7fff001fec50 = v6999;

    // 0x1426d8d94: cmp rax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d8e82: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fec50 = v7279;

    // 0x1426d8e99: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v7313;

    // 0x1426d8eba: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x92;
    *(uint8_t*)0x7fff001fec2e = 0x4c;
    *(uint8_t*)0x7fff001fec2d = 0xc3;
    *(uint8_t*)0x7fff001fec2c = 0x52;
    *(uint8_t*)0x7fff001fec2b = 0x9c;
    *(uint8_t*)0x7fff001fec2a = 0xb9;
    *(uint8_t*)0x7fff001fec29 = 0x1c;
    *(uint64_t*)0x7fff001fec28 = v7362;

    // 0x1426d8f14: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7479;

    // 0x1426d8f35: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7531;

    // 0x1426d8f5e: lea r9d, [rdi + rcx]
    *(bytes<0>*)<sym> = t605;

    // 0x1426d8f6a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7623;

    // 0x1426d8f82: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7682;

    // 0x1426d8f98: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7733;

    // 0x1426d8fad: mov dword ptr [rbp - 0x120], r9d
    *(uint8_t*)0x7fff001fed13 = t606;
    *(uint8_t*)0x7fff001fed12 = t607;
    *(uint8_t*)0x7fff001fed11 = t608;
    *(uint32_t*)0x7fff001fed10 = v7604;

    // 0x1426d8fd0: and eax, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x1426d8fd2: add eax, eax
    *(bytes<0>*)<sym> = t610;

    // 0x1426d8fd6: add esi, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x1426d8fda: sub esi, eax
    *(bytes<0>*)<sym> = t612;

    // 0x1426d8fdc: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t613;
    *(uint8_t*)0x7fff001fec36 = t614;
    *(uint8_t*)0x7fff001fec35 = t615;
    *(uint8_t*)0x7fff001fec34 = t616;
    *(uint8_t*)0x7fff001fec33 = t617;
    *(uint8_t*)0x7fff001fec32 = t618;
    *(uint8_t*)0x7fff001fec31 = t619;
    *(uint64_t*)0x7fff001fec30 = v7852;

    // 0x1426d9030: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v7954;

    // 0x1426d903e: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v7986;

    // 0x1426d9042: and dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1426d904f: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v8018;

    // 0x1426d9053: and r10d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x1426d9056: mov dword ptr [rbp - 0x170], r10d
    *(uint8_t*)0x7fff001fecc3 = t621;
    *(uint8_t*)0x7fff001fecc2 = t622;
    *(uint8_t*)0x7fff001fecc1 = t623;
    *(uint32_t*)0x7fff001fecc0 = v8036;

    // 0x1426d905d: and dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = t624;
    *(uint8_t*)0x7fff001fed12 = t625;
    *(uint8_t*)0x7fff001fed11 = t626;
    *(uint32_t*)0x7fff001fed10 = t620;

    // 0x1426d9063: and r12d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x1426d9066: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t627;
    *(uint8_t*)0x7fff001fed7e = t628;
    *(uint8_t*)0x7fff001fed7d = t629;
    *(uint8_t*)0x7fff001fed7c = t630;
    *(uint8_t*)0x7fff001fed7b = t631;
    *(uint8_t*)0x7fff001fed7a = t632;
    *(uint8_t*)0x7fff001fed79 = t633;
    *(uint64_t*)0x7fff001fed78 = v8064;

    // 0x1426d906d: and ebx, eax
    *(bytes<0>*)<sym> = t620;

    // 0x1426d906f: mov dword ptr [rbp - 0x178], ebx
    *(uint8_t*)0x7fff001fecbb = t634;
    *(uint8_t*)0x7fff001fecba = t635;
    *(uint8_t*)0x7fff001fecb9 = t636;
    *(uint32_t*)0x7fff001fecb8 = v8082;

    // 0x1426d9075: and edx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x1426d9077: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = t638;
    *(uint8_t*)0x7fff001fedb2 = t639;
    *(uint8_t*)0x7fff001fedb1 = t640;
    *(uint8_t*)0x7fff001fedb0 = t641;
    *(uint32_t*)0x7fff001fedb0 = v8097;

    // 0x1426d908c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8131;

    // 0x1426d9095: cmp dword ptr [rbp - 0xa8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d90a1: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d90ab: mov dword ptr [rbp - 0x7c], r9d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1426d90b9: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d90c2: cmp dword ptr [rbp - 0x88], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d90cc: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1426d90d4: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d910e: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d9114: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1426d911c: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d9125: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1426d9143: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1426d914e: mov dword ptr [rbp - 0x1c4], ecx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x1426d9157: mov dword ptr [rbp - 0x40], r10d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1426d9162: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1426d9170: cmp dword ptr [rbp - 0x1cc], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d9179: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1426d9182: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d9188: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1426d91c4: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1426d91d0: mov r10d, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t620;

    // 0x1426d91d7: cmp ecx, r10d
    *(bytes<0>*)<sym> = t642;

    // 0x1426d91dd: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = t643;

    // 0x1426d91e2: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d91e7: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1426d924c: cmp dword ptr [rbp - 0xb8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d9256: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1426d92dd: mov ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t643;

    // 0x1426d92e0: add esi, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x1426d92ed: cmp eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = v8036;

    // 0x1426d92fa: sub esi, edx
    *(bytes<0>*)<sym> = t645;

    // 0x1426d92fc: cmp eax, dword ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d932a: add r15d, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x1426d9341: shr eax, 0x10
    *(bytes<0>*)<sym> = t646;

    // 0x1426d9344: lea eax, [rax + r15*2]
    *(bytes<0>*)<sym> = t647;

    // 0x1426d934e: sub esi, eax
    *(bytes<0>*)<sym> = t648;

    // 0x1426d935c: and edx, eax
    *(bytes<0>*)<sym> = t649;

    // 0x1426d9360: and eax, 0x3928
    *(bytes<0>*)<sym> = t650;

    // 0x1426d936a: cmp edx, edi
    *(bytes<0>*)<sym> = t651;

    // 0x1426d9377: cmp edi, edx
    *(bytes<0>*)<sym> = t652;

    // 0x1426d9379: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t653;

    // 0x1426d9380: sub esi, eax
    *(bytes<0>*)<sym> = t654;

    // 0x1426d9382: shl esi, 0x11
    *(bytes<0>*)<sym> = t655;

    // 0x1426d9385: lea eax, [rsi + r8]
    *(bytes<0>*)<sym> = t656;

    // 0x1426d9389: add eax, 0x72500000
    *(bytes<0>*)<sym> = t657;

    // 0x1426d939f: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x7fff001fec53 = t658;
    *(uint8_t*)0x7fff001fec52 = t659;
    *(uint8_t*)0x7fff001fec51 = t660;
    *(uint32_t*)0x7fff001fec50 = v9392;

    // 0x1426d93e5: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v9461;

    // 0x1426d9422: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9534;

    // 0x1426d94d9: cmp rsi, 0x20
    *(bytes<0>*)<sym> = 0x400;

    // 0x1426d94e8: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v9759;

    // 0x1426d952c: mov r14d, r9d
    *(bytes<0>*)<sym> = t661;

    // 0x1426d9534: and r14d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x1426d953e: lea r15d, [rdx + r9]
    *(bytes<0>*)<sym> = t663;

    // 0x1426d9542: and r15d, eax
    *(bytes<0>*)<sym> = t664;

    // 0x1426d9545: lea ebx, [r9 + rdx]
    *(bytes<0>*)<sym> = t665;

    // 0x1426d9549: add ebx, 0x18
    *(bytes<0>*)<sym> = t666;

    // 0x1426d954c: and ebx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x1426d9558: mov r10d, r11d
    *(bytes<0>*)<sym> = t668;

    // 0x1426d955b: and r10d, eax
    *(bytes<0>*)<sym> = t669;

    // 0x1426d9568: cmp r14d, r15d
    *(bytes<0>*)<sym> = t670;

    // 0x1426d956f: add r9d, r8d
    *(bytes<0>*)<sym> = t671;

    // 0x1426d9572: lea r14d, [r9 + r11]
    *(bytes<0>*)<sym> = t672;

    // 0x1426d9576: and r14d, eax
    *(bytes<0>*)<sym> = t673;

    // 0x1426d9579: cmp ebx, r15d
    *(bytes<0>*)<sym> = t674;

    // 0x1426d957c: adc r11d, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x1426d957f: and eax, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x1426d9591: cmp eax, r14d
    *(bytes<0>*)<sym> = t677;

    // 0x1426d95a6: mov dword ptr [r11 + rax], r12d
    *(uint32_t*)0x7fff001fec50 = 0x4615e680;

    // 0x1426d95ac: cmp r10d, r14d
    *(bytes<0>*)<sym> = t678;

    // 0x1426d95c6: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t679;

    // 0x1426d95d0: and edx, r8d
    *(bytes<0>*)<sym> = t680;

    // 0x1426d95d3: or edx, eax
    *(bytes<0>*)<sym> = t681;

    // 0x1426d95d5: add edx, r13d
    *(bytes<0>*)<sym> = t682;

    // 0x1426d95ec: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t683;
    *(uint8_t*)0x7fff001fed7e = t684;
    *(uint8_t*)0x7fff001fed7d = t685;
    *(uint8_t*)0x7fff001fed7c = t686;
    *(uint8_t*)0x7fff001fed7b = t687;
    *(uint8_t*)0x7fff001fed7a = t688;
    *(uint8_t*)0x7fff001fed79 = t689;
    *(uint64_t*)0x7fff001fed78 = v10116;

    // 0x1426d9611: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v10164;

    // 0x1426d96d0: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v10381;

    // 0x1426d96fe: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v10441;

    // 0x1426d972c: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xff;
    *(uint8_t*)0x7fff001fed96 = 0xf5;
    *(uint8_t*)0x7fff001fed95 = 0x94;
    *(uint8_t*)0x7fff001fed94 = 0x48;
    *(uint8_t*)0x7fff001fed93 = 0xa6;
    *(uint8_t*)0x7fff001fed92 = 0xce;
    *(uint8_t*)0x7fff001fed91 = 0xa4;
    *(uint64_t*)0x7fff001fed90 = v10501;

    // 0x1426d975d: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xdd;
    *(uint8_t*)0x7fff001fed86 = 0x3d;
    *(uint8_t*)0x7fff001fed85 = 0x27;
    *(uint8_t*)0x7fff001fed84 = 0xf9;
    *(uint8_t*)0x7fff001fed83 = 0xb2;
    *(uint8_t*)0x7fff001fed82 = 0x6c;
    *(uint8_t*)0x7fff001fed81 = 0x65;
    *(uint64_t*)0x7fff001fed80 = v10561;

    // 0x1426d978e: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xc6;
    *(uint8_t*)0x7fff001fed0e = 0xaf;
    *(uint8_t*)0x7fff001fed0d = 0x8c;
    *(uint8_t*)0x7fff001fed0c = 0xa0;
    *(uint8_t*)0x7fff001fed0b = 0x53;
    *(uint8_t*)0x7fff001fed0a = 0x69;
    *(uint8_t*)0x7fff001fed09 = 0xad;
    *(uint64_t*)0x7fff001fed08 = v10621;

    // 0x1426d97bf: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xa1;
    *(uint8_t*)0x7fff001fedd6 = 0xf;
    *(uint8_t*)0x7fff001fedd5 = 0x8d;
    *(uint8_t*)0x7fff001fedd4 = 0x93;
    *(uint8_t*)0x7fff001fedd3 = 0x51;
    *(uint8_t*)0x7fff001fedd2 = 0x81;
    *(uint8_t*)0x7fff001fedd1 = 0xbf;
    *(uint64_t*)0x7fff001fedd0 = v10681;

    // 0x1426d98b9: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x5a;
    *(uint8_t*)0x7fff001fed06 = 0xbe;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0x8b;
    *(uint8_t*)0x7fff001fed03 = 0xda;
    *(uint8_t*)0x7fff001fed02 = 0x46;
    *(uint8_t*)0x7fff001fed01 = 0xdb;
    *(uint64_t*)0x7fff001fed00 = v10977;

    // 0x1426d9913: cmp r10, rax
    *(bytes<0>*)<sym> = 0x28c16202034c5e8f;

    // 0x1426d9951: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11165;

    // 0x1426d99f9: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v11363;

    // 0x1426d9a17: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10055;

    // 0x1426d9a4d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb3b579a8f9cfabc;

    // 0x1426d9a60: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11485;

    // 0x1426d9ae4: mov ecx, edx
    *(bytes<0>*)<sym> = t690;

    // 0x1426d9b13: mov ecx, edx
    *(bytes<0>*)<sym> = t691;

    // 0x1426d9b55: mov ecx, edx
    *(bytes<0>*)<sym> = t692;

    // 0x1426d9b97: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11864;

    // 0x1426d9bce: mov ecx, edx
    *(bytes<0>*)<sym> = t693;

    // 0x1426d9be7: cmp r11, rcx
    *(bytes<0>*)<sym> = t694;

    // 0x1426d9bf7: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11978;

    // 0x1426d9c1e: mov ecx, edx
    *(bytes<0>*)<sym> = t695;

    // 0x1426d9c2d: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t696;
    *(uint8_t*)0x7fff001fed16 = t697;
    *(uint8_t*)0x7fff001fed15 = t698;
    *(uint8_t*)0x7fff001fed14 = t699;
    *(uint8_t*)0x7fff001fed13 = t700;
    *(uint8_t*)0x7fff001fed12 = t701;
    *(uint8_t*)0x7fff001fed11 = t702;
    *(uint64_t*)0x7fff001fed10 = v12052;

    // 0x1426d9c3d: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v11854;

    // 0x1426d9c47: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v11881;

    // 0x1426d9c7e: mov ecx, edx
    *(bytes<0>*)<sym> = t703;

    // 0x1426d9cb6: mov ecx, edx
    *(bytes<0>*)<sym> = t704;

    // 0x1426d9cee: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12294;

    // 0x1426d9d03: cmp r9, rcx
    *(bytes<0>*)<sym> = t705;

    // 0x1426d9d0a: mov byte ptr [rbp - 0x90], r13b
    *(uint8_t*)0x7fff001feda0 = t706;
    *(uint8_t*)0x7fff001feda0 = t706;

    // 0x1426d9d37: mov ecx, edx
    *(bytes<0>*)<sym> = t707;

    // 0x1426d9d65: cmp rbx, rcx
    *(bytes<0>*)<sym> = t708;

    // 0x1426d9d6c: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v12439;

    // 0x1426d9d96: mov ecx, edx
    *(bytes<0>*)<sym> = t709;

    // 0x1426d9dc9: cmp r12, rcx
    *(bytes<0>*)<sym> = t710;

    // 0x1426d9dcf: mov r8d, edx
    *(bytes<0>*)<sym> = t711;

    // 0x1426d9dd2: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t712;
    *(uint32_t*)0x7fff001feda4 = t711;

    // 0x1426d9dfb: mov ecx, edx
    *(bytes<0>*)<sym> = t713;

    // 0x1426d9e0a: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t714;
    *(uint8_t*)0x7fff001fed8e = t715;
    *(uint8_t*)0x7fff001fed8d = t716;
    *(uint8_t*)0x7fff001fed8c = t717;
    *(uint8_t*)0x7fff001fed8b = t718;
    *(uint8_t*)0x7fff001fed8a = t719;
    *(uint8_t*)0x7fff001fed89 = t720;
    *(uint64_t*)0x7fff001fed88 = v12637;

    // 0x1426d9e4d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12727;

    // 0x1426d9e58: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x4e;
    *(uint8_t*)0x7fff001fedf6 = 0xb4;
    *(uint8_t*)0x7fff001fedf5 = 0x67;
    *(uint8_t*)0x7fff001fedf4 = 0x7a;
    *(uint8_t*)0x7fff001fedf3 = 0xcd;
    *(uint8_t*)0x7fff001fedf2 = 0xbd;
    *(uint8_t*)0x7fff001fedf1 = 0x62;
    *(uint64_t*)0x7fff001fedf0 = v12749;

    // 0x1426d9e75: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v12783;

    // 0x1426d9ea7: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v12837;

    // 0x1426d9ec8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v12878;

    // 0x1426d9efe: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v12987;

    // 0x1426d9f1e: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v13050;

    // 0x1426d9f38: mov eax, edx
    *(bytes<0>*)<sym> = t721;

    // 0x1426d9f3a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t722;
    *(uint8_t*)0x7fff001fee16 = t723;
    *(uint8_t*)0x7fff001fee15 = t724;
    *(uint8_t*)0x7fff001fee14 = t725;
    *(uint8_t*)0x7fff001fee13 = t726;
    *(uint8_t*)0x7fff001fee12 = t727;
    *(uint8_t*)0x7fff001fee11 = t728;
    *(uint64_t*)0x7fff001fee10 = v13092;

    // 0x1426d9f59: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t729;
    *(uint8_t*)0x7fff001fed66 = t730;
    *(uint8_t*)0x7fff001fed65 = t731;
    *(uint8_t*)0x7fff001fed64 = t732;
    *(uint8_t*)0x7fff001fed63 = t726;
    *(uint8_t*)0x7fff001fed62 = t727;
    *(uint8_t*)0x7fff001fed61 = t728;
    *(uint64_t*)0x7fff001fed60 = v13150;

    // 0x1426d9f84: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13205;

    // 0x1426d9f98: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13239;

    // 0x1426d9fa2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t733;
    *(uint8_t*)0x7fff001fed6e = t734;
    *(uint8_t*)0x7fff001fed6d = t735;
    *(uint8_t*)0x7fff001fed6c = t736;
    *(uint8_t*)0x7fff001fed6b = t737;
    *(uint8_t*)0x7fff001fed6a = t738;
    *(uint8_t*)0x7fff001fed69 = t739;
    *(uint64_t*)0x7fff001fed68 = v13264;

    // 0x1426d9faf: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13289;

    // 0x1426d9fc0: cmp qword ptr [rbp - 0xf0], rcx
    *(bytes<0>*)<sym> = v3675;

    // 0x1426d9fcd: cmp r10, rax
    *(bytes<0>*)<sym> = v13173;

    // 0x1426d9fd6: cmp r9, rcx
    *(bytes<0>*)<sym> = v12812;

    // 0x1426d9fe0: cmp r8, rax
    *(bytes<0>*)<sym> = v13189;

    // 0x1426d9fe9: cmp qword ptr [rbp - 0x118], r14
    *(bytes<0>*)<sym> = v3496;

    // 0x1426d9ff7: cmp rdi, r14
    *(bytes<0>*)<sym> = v13232;

    // 0x1426da001: cmp qword ptr [rbp - 0xc0], r13
    *(bytes<0>*)<sym> = v13050;

    // 0x1426da00e: cmp qword ptr [rbp - 0x100], r13
    *(bytes<0>*)<sym> = v13289;

    // 0x1426da019: cmp rbx, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v13198;

    // 0x1426da024: cmp r10, r12
    *(bytes<0>*)<sym> = v13461;

    // 0x1426da045: cmp r11, rax
    *(bytes<0>*)<sym> = t740;

    // 0x1426da048: adc r9d, edi
    *(bytes<0>*)<sym> = t741;

    // 0x1426da060: cmp rbx, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = v13198;

    // 0x1426da06a: cmp r10, qword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = v13461;

    // 0x1426da073: cmp r11, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t742;

    // 0x1426da077: adc edx, r8d
    *(bytes<0>*)<sym> = t743;

    // 0x1426da07a: sub edx, r9d
    *(bytes<0>*)<sym> = t744;

    // 0x1426da07d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t745;
    *(uint8_t*)0x7fff001fed56 = t746;
    *(uint8_t*)0x7fff001fed55 = t747;
    *(uint8_t*)0x7fff001fed54 = t748;
    *(uint8_t*)0x7fff001fed53 = t749;
    *(uint8_t*)0x7fff001fed52 = t750;
    *(uint8_t*)0x7fff001fed51 = t751;
    *(uint64_t*)0x7fff001fed50 = v13582;

    // 0x1426da0ed: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x85;
    *(uint8_t*)0x7fff001fecfe = 0xc8;
    *(uint8_t*)0x7fff001fecfd = 0x48;
    *(uint8_t*)0x7fff001fecfc = 0xf3;
    *(uint8_t*)0x7fff001fecfb = 0xb6;
    *(uint8_t*)0x7fff001fecfa = 0x20;
    *(uint8_t*)0x7fff001fecf9 = 0x4b;
    *(uint64_t*)0x7fff001fecf8 = v13683;

    // 0x1426da10b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13732;

    // 0x1426da142: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t752;
    *(uint8_t*)0x7fff001fed6e = t753;
    *(uint8_t*)0x7fff001fed6d = t754;
    *(uint8_t*)0x7fff001fed6c = t755;
    *(uint8_t*)0x7fff001fed6b = t756;
    *(uint8_t*)0x7fff001fed6a = t757;
    *(uint8_t*)0x7fff001fed69 = t758;
    *(uint64_t*)0x7fff001fed68 = v13817;

    // 0x1426da149: pshufd xmm4, xmm8, 0xee
    *(bytes<0>*)<sym> = t759;

    // 0x1426da16d: mov edx, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t711;

    // 0x1426da1a9: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t760;
    *(uint8_t*)0x7fff001fec96 = t761;
    *(uint8_t*)0x7fff001fec95 = t762;
    *(uint8_t*)0x7fff001fec94 = t763;
    *(uint8_t*)0x7fff001fec93 = t764;
    *(uint8_t*)0x7fff001fec92 = t765;
    *(uint8_t*)0x7fff001fec91 = t766;
    *(uint64_t*)0x7fff001fec90 = v13926;

    // 0x1426da1b3: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t767;
    *(uint8_t*)0x7fff001fec9e = t768;
    *(uint8_t*)0x7fff001fec9d = t769;
    *(uint8_t*)0x7fff001fec9c = t770;
    *(uint8_t*)0x7fff001fec9b = t771;
    *(uint8_t*)0x7fff001fec9a = t772;
    *(uint8_t*)0x7fff001fec99 = t773;
    *(uint64_t*)0x7fff001fec98 = v13945;

    // 0x1426da21d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v14070;

    // 0x1426da227: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14088;

    // 0x1426da235: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t774;
    *(uint8_t*)0x7fff001fecd6 = t775;
    *(uint8_t*)0x7fff001fecd5 = t776;
    *(uint8_t*)0x7fff001fecd4 = t777;
    *(uint8_t*)0x7fff001fecd3 = t778;
    *(uint8_t*)0x7fff001fecd2 = t779;
    *(uint8_t*)0x7fff001fecd1 = t780;
    *(uint64_t*)0x7fff001fecd0 = v14112;

    // 0x1426da2b9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t781;
    *(uint8_t*)0x7fff001fed76 = t782;
    *(uint8_t*)0x7fff001fed75 = t783;
    *(uint8_t*)0x7fff001fed74 = t784;
    *(uint8_t*)0x7fff001fed73 = t785;
    *(uint8_t*)0x7fff001fed72 = t786;
    *(uint8_t*)0x7fff001fed71 = t787;
    *(uint64_t*)0x7fff001fed70 = v14230;

    // 0x1426da2c3: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t788;
    *(uint8_t*)0x7fff001fedee = t789;
    *(uint8_t*)0x7fff001feded = t790;
    *(uint8_t*)0x7fff001fedec = t791;
    *(uint8_t*)0x7fff001fedeb = t792;
    *(uint8_t*)0x7fff001fedea = t793;
    *(uint8_t*)0x7fff001fede9 = t794;
    *(uint64_t*)0x7fff001fede8 = v14249;

    // 0x1426da2ec: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14298;

    // 0x1426da300: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t795;
    *(uint8_t*)0x7fff001fed26 = t796;
    *(uint8_t*)0x7fff001fed25 = t797;
    *(uint8_t*)0x7fff001fed24 = t798;
    *(uint8_t*)0x7fff001fed23 = t799;
    *(uint8_t*)0x7fff001fed22 = t800;
    *(uint8_t*)0x7fff001fed21 = t801;
    *(uint64_t*)0x7fff001fed20 = v14329;

    // 0x1426da353: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t802;
    *(uint8_t*)0x7fff001fee0e = t803;
    *(uint8_t*)0x7fff001fee0d = t804;
    *(uint8_t*)0x7fff001fee0c = t805;
    *(uint8_t*)0x7fff001fee0b = t806;
    *(uint8_t*)0x7fff001fee0a = t807;
    *(uint8_t*)0x7fff001fee09 = t808;
    *(uint64_t*)0x7fff001fee08 = v14409;

    // 0x1426da357: pshufd xmm2, xmm5, 0xee
    *(bytes<0>*)<sym> = t809;

    // 0x1426da385: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t810;
    *(uint8_t*)0x7fff001fec86 = t811;
    *(uint8_t*)0x7fff001fec85 = t812;
    *(uint8_t*)0x7fff001fec84 = t813;
    *(uint8_t*)0x7fff001fec83 = t814;
    *(uint8_t*)0x7fff001fec82 = t815;
    *(uint8_t*)0x7fff001fec81 = t816;
    *(uint64_t*)0x7fff001fec80 = v14463;

    // 0x1426da38f: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t817;
    *(uint8_t*)0x7fff001fec7e = t818;
    *(uint8_t*)0x7fff001fec7d = t819;
    *(uint8_t*)0x7fff001fec7c = t820;
    *(uint8_t*)0x7fff001fec7b = t821;
    *(uint8_t*)0x7fff001fec7a = t822;
    *(uint8_t*)0x7fff001fec79 = t823;
    *(uint64_t*)0x7fff001fec78 = v14482;

    // 0x1426da3da: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v14539;

    // 0x1426da4a8: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14729;

    // 0x1426da4bc: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v14750;

    // 0x1426da4e6: and ecx, 0x77af47d1
    *(bytes<0>*)<sym> = t824;

    // 0x1426da4ec: add ecx, ecx
    *(bytes<0>*)<sym> = t825;

    // 0x1426da50c: cmp r11, rdx
    *(bytes<0>*)<sym> = t826;

    // 0x1426da517: cmp rsi, r11
    *(bytes<0>*)<sym> = t827;

    // 0x1426da51d: cmp r8, rbx
    *(bytes<0>*)<sym> = t828;

    // 0x1426da520: adc ecx, 0
    *(bytes<0>*)<sym> = t829;

    // 0x1426da523: cmp r8, rax
    *(bytes<0>*)<sym> = t830;

    // 0x1426da526: sbb ecx, edx
    *(bytes<0>*)<sym> = t831;

    // 0x1426da650: cmp rsi, r11
    *(bytes<0>*)<sym> = 0xffffffffc9144727;

    // 0x1426da65c: cmp rax, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426da663: cmp r9, rbx
    *(bytes<0>*)<sym> = v15155;

    // 0x1426da677: movups xmmword ptr [r11 + rbx], xmm0
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint128_t*)0x7fff001fec50 = 0x0;

    // 0x1426da67c: cmp r9, r12
    *(bytes<0>*)<sym> = v15155;

    // 0x1426da68a: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v15318;

    // 0x1426da695: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t832;
    *(uint8_t*)0x7fff001fee4e = t833;
    *(uint8_t*)0x7fff001fee4d = t834;
    *(uint8_t*)0x7fff001fee4c = t835;
    *(uint8_t*)0x7fff001fee4b = t836;
    *(uint8_t*)0x7fff001fee4a = t837;
    *(uint8_t*)0x7fff001fee49 = t838;
    *(uint64_t*)0x7fff001fee48 = v15331;

    // 0x1426da6a1: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee6f = t839;
    *(uint8_t*)0x7fff001fee6e = t840;
    *(uint8_t*)0x7fff001fee6d = t841;
    *(uint8_t*)0x7fff001fee6c = t842;
    *(uint8_t*)0x7fff001fee6b = t843;
    *(uint8_t*)0x7fff001fee6a = t844;
    *(uint8_t*)0x7fff001fee69 = t845;
    *(uint64_t*)0x7fff001fee68 = v15344;

    // 0x1426da6ad: mov qword ptr [r12 + 0x20], r9
    *(uint8_t*)0x7fff001fee67 = t846;
    *(uint8_t*)0x7fff001fee66 = t847;
    *(uint8_t*)0x7fff001fee65 = t848;
    *(uint8_t*)0x7fff001fee64 = t849;
    *(uint8_t*)0x7fff001fee63 = t850;
    *(uint8_t*)0x7fff001fee62 = t851;
    *(uint8_t*)0x7fff001fee61 = t852;
    *(uint64_t*)0x7fff001fee60 = v15357;

    // 0x1426da6b9: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t853;
    *(uint8_t*)0x7fff001fee76 = t854;
    *(uint8_t*)0x7fff001fee75 = t855;
    *(uint8_t*)0x7fff001fee74 = t856;
    *(uint8_t*)0x7fff001fee73 = t857;
    *(uint8_t*)0x7fff001fee72 = t858;
    *(uint8_t*)0x7fff001fee71 = t859;
    *(uint64_t*)0x7fff001fee70 = v15370;

    // 0x1426da6c2: mov qword ptr [r12 + 0x40], r9
    *(uint8_t*)0x7fff001fee87 = t860;
    *(uint8_t*)0x7fff001fee86 = t861;
    *(uint8_t*)0x7fff001fee85 = t862;
    *(uint8_t*)0x7fff001fee84 = t863;
    *(uint8_t*)0x7fff001fee83 = t864;
    *(uint8_t*)0x7fff001fee82 = t865;
    *(uint8_t*)0x7fff001fee81 = t866;
    *(uint64_t*)0x7fff001fee80 = v15383;

    // 0x1426da6ce: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t867;
    *(uint8_t*)0x7fff001fee7e = t868;
    *(uint8_t*)0x7fff001fee7d = t869;
    *(uint8_t*)0x7fff001fee7c = t870;
    *(uint8_t*)0x7fff001fee7b = t871;
    *(uint8_t*)0x7fff001fee7a = t872;
    *(uint8_t*)0x7fff001fee79 = t873;
    *(uint64_t*)0x7fff001fee78 = v15396;

    // 0x1426da6da: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t874;
    *(uint8_t*)0x7fff001fee8e = t875;
    *(uint8_t*)0x7fff001fee8d = t876;
    *(uint8_t*)0x7fff001fee8c = t877;
    *(uint8_t*)0x7fff001fee8b = t878;
    *(uint8_t*)0x7fff001fee8a = t879;
    *(uint8_t*)0x7fff001fee89 = t880;
    *(uint64_t*)0x7fff001fee88 = v15409;

    // 0x1426da6e3: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t881;
    *(uint8_t*)0x7fff001fee96 = t882;
    *(uint8_t*)0x7fff001fee95 = t883;
    *(uint8_t*)0x7fff001fee94 = t884;
    *(uint8_t*)0x7fff001fee93 = t885;
    *(uint8_t*)0x7fff001fee92 = t886;
    *(uint8_t*)0x7fff001fee91 = t887;
    *(uint64_t*)0x7fff001fee90 = v15422;

    // 0x1426da6ef: mov qword ptr [r12 + 0x70], r9
    *(uint8_t*)0x7fff001feeb7 = t888;
    *(uint8_t*)0x7fff001feeb6 = t889;
    *(uint8_t*)0x7fff001feeb5 = t890;
    *(uint8_t*)0x7fff001feeb4 = t891;
    *(uint8_t*)0x7fff001feeb3 = t892;
    *(uint8_t*)0x7fff001feeb2 = t893;
    *(uint8_t*)0x7fff001feeb1 = t894;
    *(uint64_t*)0x7fff001feeb0 = v15435;

    // 0x1426da6fb: mov qword ptr [r12 + 0x68], r9
    *(uint8_t*)0x7fff001feeaf = t895;
    *(uint8_t*)0x7fff001feeae = t896;
    *(uint8_t*)0x7fff001feead = t897;
    *(uint8_t*)0x7fff001feeac = t898;
    *(uint8_t*)0x7fff001feeab = t899;
    *(uint8_t*)0x7fff001feeaa = t900;
    *(uint8_t*)0x7fff001feea9 = t901;
    *(uint64_t*)0x7fff001feea8 = v15448;

    // 0x1426da707: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v15461;

    // 0x1426da70f: mov qword ptr [r12 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t902;
    *(uint8_t*)0x7fff001feefe = t903;
    *(uint8_t*)0x7fff001feefd = t904;
    *(uint8_t*)0x7fff001feefc = t905;
    *(uint8_t*)0x7fff001feefb = t906;
    *(uint8_t*)0x7fff001feefa = t907;
    *(uint8_t*)0x7fff001feef9 = t908;
    *(uint64_t*)0x7fff001feef8 = v14646;

    // 0x1426da717: mov qword ptr [r12 + 0xb0], r15
    *(uint8_t*)0x7fff001feef7 = t909;
    *(uint8_t*)0x7fff001feef6 = t910;
    *(uint8_t*)0x7fff001feef5 = t911;
    *(uint8_t*)0x7fff001feef4 = t912;
    *(uint8_t*)0x7fff001feef3 = t913;
    *(uint8_t*)0x7fff001feef2 = t914;
    *(uint8_t*)0x7fff001feef1 = t915;
    *(uint64_t*)0x7fff001feef0 = v14638;

    // 0x1426da726: mov qword ptr [r12 + 0xe0], r9
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v15496;

    // 0x1426da735: mov qword ptr [r12 + 0xd8], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v15509;

    // 0x1426da73d: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t916;
    *(uint8_t*)0x7fff001fef2e = t917;
    *(uint8_t*)0x7fff001fef2d = t918;
    *(uint8_t*)0x7fff001fef2c = t919;
    *(uint8_t*)0x7fff001fef2b = t920;
    *(uint8_t*)0x7fff001fef2a = t921;
    *(uint8_t*)0x7fff001fef29 = t922;
    *(uint64_t*)0x7fff001fef28 = v15026;

    // 0x1426da745: mov qword ptr [r12 + 0x118], rdx
    *(uint8_t*)0x7fff001fef5f = t923;
    *(uint8_t*)0x7fff001fef5e = t924;
    *(uint8_t*)0x7fff001fef5d = t925;
    *(uint8_t*)0x7fff001fef5c = t926;
    *(uint8_t*)0x7fff001fef5b = t927;
    *(uint8_t*)0x7fff001fef5a = t928;
    *(uint8_t*)0x7fff001fef59 = t929;
    *(uint64_t*)0x7fff001fef58 = v15143;

    // 0x1426da74d: mov qword ptr [r12 + 0x110], rcx
    *(uint8_t*)0x7fff001fef57 = t930;
    *(uint8_t*)0x7fff001fef56 = t931;
    *(uint8_t*)0x7fff001fef55 = t932;
    *(uint8_t*)0x7fff001fef54 = t933;
    *(uint8_t*)0x7fff001fef53 = t934;
    *(uint8_t*)0x7fff001fef52 = t935;
    *(uint8_t*)0x7fff001fef51 = t936;
    *(uint64_t*)0x7fff001fef50 = v15135;

    // 0x1426da7a4: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15630;

    // 0x1426da7ac: pshufd xmm0, xmm3, 0xee
    *(bytes<0>*)<sym> = t937;

    // 0x1426da7dd: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = t938;
    *(uint8_t*)0x7fff001fef8e = t939;
    *(uint8_t*)0x7fff001fef8d = t940;
    *(uint8_t*)0x7fff001fef8c = t941;
    *(uint8_t*)0x7fff001fef8b = t942;
    *(uint8_t*)0x7fff001fef8a = t943;
    *(uint8_t*)0x7fff001fef89 = t944;
    *(uint64_t*)0x7fff001fef88 = v15692;

    // 0x1426da7e5: mov qword ptr [r12 + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = t945;
    *(uint8_t*)0x7fff001fef86 = t946;
    *(uint8_t*)0x7fff001fef85 = t947;
    *(uint8_t*)0x7fff001fef84 = t948;
    *(uint8_t*)0x7fff001fef83 = t949;
    *(uint8_t*)0x7fff001fef82 = t950;
    *(uint8_t*)0x7fff001fef81 = t951;
    *(uint64_t*)0x7fff001fef80 = v15684;

    // 0x1426da855: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t952;
    *(uint8_t*)0x7fff001fef96 = t953;
    *(uint8_t*)0x7fff001fef95 = t954;
    *(uint8_t*)0x7fff001fef94 = t955;
    *(uint8_t*)0x7fff001fef93 = t956;
    *(uint8_t*)0x7fff001fef92 = t957;
    *(uint8_t*)0x7fff001fef91 = t958;
    *(uint64_t*)0x7fff001fef90 = v15810;

    // 0x1426da8cf: and eax, 0x72504ebd
    *(bytes<0>*)<sym> = t959;

    // 0x1426da8d4: add eax, eax
    *(bytes<0>*)<sym> = t960;

    // 0x1426da8f3: cmp rdx, rcx
    *(bytes<0>*)<sym> = t961;

    // 0x1426da8fd: cmp rdx, r8
    *(bytes<0>*)<sym> = t962;

    // 0x1426da900: sbb esi, 0
    *(bytes<0>*)<sym> = t963;

    // 0x1426da903: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t964;
    *(uint8_t*)0x7fff001fef9e = t965;
    *(uint8_t*)0x7fff001fef9d = t966;
    *(uint8_t*)0x7fff001fef9c = t967;
    *(uint8_t*)0x7fff001fef9b = t968;
    *(uint8_t*)0x7fff001fef9a = t969;
    *(uint8_t*)0x7fff001fef99 = t970;
    *(uint64_t*)0x7fff001fef98 = v15972;

    // 0x1426da90b: add esi, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t971;

    // 0x1426da9d6: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t972;
    *(uint8_t*)0x7fff001fefb6 = t973;
    *(uint8_t*)0x7fff001fefb5 = t974;
    *(uint8_t*)0x7fff001fefb4 = t975;
    *(uint8_t*)0x7fff001fefb3 = t976;
    *(uint8_t*)0x7fff001fefb2 = t977;
    *(uint8_t*)0x7fff001fefb1 = t978;
    *(uint64_t*)0x7fff001fefb0 = v16222;

    // 0x1426da9f8: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v16320;

    // 0x1426daa00: mov qword ptr [r12 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v16310;

    // 0x1426daaac: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v16514;

    // 0x1403abf31: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x1403abf36;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    *(bytes<0>*)<sym> = t979;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    *(bytes<0>*)<sym> = t980;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    *(bytes<0>*)<sym> = t981;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    *(bytes<0>*)<sym> = t982;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    *(bytes<0>*)<sym> = t983;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t984;

    // 0x1403abf3e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x1403abf42;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t985;
    *(uint8_t*)0x7fff001feff6 = t986;
    *(uint8_t*)0x7fff001feff5 = t987;
    *(uint8_t*)0x7fff001feff4 = t988;
    *(uint8_t*)0x7fff001feff3 = t989;
    *(uint8_t*)0x7fff001feff2 = t990;
    *(uint8_t*)0x7fff001feff1 = t991;
    *(uint64_t*)0x7fff001feff0 = v16809;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t992;
    *(uint8_t*)0x7fff001fefee = t993;
    *(uint8_t*)0x7fff001fefed = t994;
    *(uint8_t*)0x7fff001fefec = t995;
    *(uint8_t*)0x7fff001fefeb = t996;
    *(uint8_t*)0x7fff001fefea = t997;
    *(uint8_t*)0x7fff001fefe9 = t998;
    *(uint64_t*)0x7fff001fefe8 = v16783;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t999;
    *(uint8_t*)0x7fff001fefe6 = t1000;
    *(uint8_t*)0x7fff001fefe5 = t1001;
    *(uint8_t*)0x7fff001fefe4 = t1002;
    *(uint8_t*)0x7fff001fefe3 = t1003;
    *(uint8_t*)0x7fff001fefe2 = t1004;
    *(uint8_t*)0x7fff001fefe1 = t1005;
    *(uint64_t*)0x7fff001fefe0 = v16807;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = t1006;
    *(uint8_t*)0x7fff001fefde = t1007;
    *(uint8_t*)0x7fff001fefdd = t1008;
    *(uint8_t*)0x7fff001fefdc = t1009;
    *(uint8_t*)0x7fff001fefdb = t1010;
    *(uint8_t*)0x7fff001fefda = t1011;
    *(uint8_t*)0x7fff001fefd9 = t1012;
    *(uint64_t*)0x7fff001fefd8 = v16781;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1013;
    *(uint8_t*)0x7fff001fefd6 = t1014;
    *(uint8_t*)0x7fff001fefd5 = t1015;
    *(uint8_t*)0x7fff001fefd4 = t1016;
    *(uint8_t*)0x7fff001fefd3 = t1017;
    *(uint8_t*)0x7fff001fefd2 = t1018;
    *(uint8_t*)0x7fff001fefd1 = t1019;
    *(uint64_t*)0x7fff001fefd0 = v16792;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t1020;
    *(uint8_t*)0x7fff001fefce = t1021;
    *(uint8_t*)0x7fff001fefcd = t1022;
    *(uint8_t*)0x7fff001fefcc = t1023;
    *(uint8_t*)0x7fff001fefcb = t1024;
    *(uint8_t*)0x7fff001fefca = t1025;
    *(uint8_t*)0x7fff001fefc9 = t1026;
    *(uint64_t*)0x7fff001fefc8 = v16827;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1027;
    *(uint8_t*)0x7fff001fefc6 = t1028;
    *(uint8_t*)0x7fff001fefc5 = t1029;
    *(uint8_t*)0x7fff001fefc4 = t1030;
    *(uint8_t*)0x7fff001fefc3 = t1031;
    *(uint8_t*)0x7fff001fefc2 = t1032;
    *(uint8_t*)0x7fff001fefc1 = t1033;
    *(uint64_t*)0x7fff001fefc0 = v16825;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = v15701;
    *(uint8_t*)0x7fff001fefbe = v15702;
    *(uint8_t*)0x7fff001fefbd = v15703;
    *(uint8_t*)0x7fff001fefbc = v15704;
    *(uint8_t*)0x7fff001fefbb = v15705;
    *(uint8_t*)0x7fff001fefba = v15706;
    *(uint8_t*)0x7fff001fefb9 = v15707;
    *(uint8_t*)0x7fff001fefb7 = v15712;
    *(uint8_t*)0x7fff001fefb6 = v15713;
    *(uint8_t*)0x7fff001fefb5 = v15714;
    *(uint8_t*)0x7fff001fefb4 = v15715;
    *(uint8_t*)0x7fff001fefb3 = v15716;
    *(uint8_t*)0x7fff001fefb2 = v15717;
    *(uint8_t*)0x7fff001fefb1 = v15718;
    *(uint128_t*)0x7fff001fefb0 = v16822;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
    *(uint8_t*)0x7fff001fefaf = v15386;
    *(uint8_t*)0x7fff001fefae = v15387;
    *(uint8_t*)0x7fff001fefad = v15388;
    *(uint8_t*)0x7fff001fefac = v15389;
    *(uint8_t*)0x7fff001fefab = v15390;
    *(uint8_t*)0x7fff001fefaa = v15391;
    *(uint8_t*)0x7fff001fefa9 = v15392;
    *(uint8_t*)0x7fff001fefa8 = v15393;
    *(uint8_t*)0x7fff001fefa7 = v15399;
    *(uint8_t*)0x7fff001fefa6 = v15400;
    *(uint8_t*)0x7fff001fefa5 = v15401;
    *(uint8_t*)0x7fff001fefa4 = v15402;
    *(uint8_t*)0x7fff001fefa3 = v15403;
    *(uint8_t*)0x7fff001fefa2 = v15404;
    *(uint8_t*)0x7fff001fefa1 = v15405;
    *(uint128_t*)0x7fff001fefa0 = v16778;

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = v15438;
    *(uint8_t*)0x7fff001fef9e = v15439;
    *(uint8_t*)0x7fff001fef9d = v15440;
    *(uint8_t*)0x7fff001fef9c = v15441;
    *(uint8_t*)0x7fff001fef9b = v15442;
    *(uint8_t*)0x7fff001fef9a = v15443;
    *(uint8_t*)0x7fff001fef99 = v15444;
    *(uint8_t*)0x7fff001fef97 = v15451;
    *(uint8_t*)0x7fff001fef96 = v15452;
    *(uint8_t*)0x7fff001fef95 = v15453;
    *(uint8_t*)0x7fff001fef94 = v15454;
    *(uint8_t*)0x7fff001fef93 = v15455;
    *(uint8_t*)0x7fff001fef92 = v15456;
    *(uint8_t*)0x7fff001fef91 = v15457;
    *(uint128_t*)0x7fff001fef90 = v16787;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
    *(uint8_t*)0x7fff001fef8f = v15475;
    *(uint8_t*)0x7fff001fef8e = v15476;
    *(uint8_t*)0x7fff001fef8d = v15477;
    *(uint8_t*)0x7fff001fef8c = v15478;
    *(uint8_t*)0x7fff001fef8b = v15479;
    *(uint8_t*)0x7fff001fef8a = v15480;
    *(uint8_t*)0x7fff001fef89 = v15481;
    *(uint8_t*)0x7fff001fef87 = v15486;
    *(uint8_t*)0x7fff001fef86 = v15487;
    *(uint8_t*)0x7fff001fef85 = v15488;
    *(uint8_t*)0x7fff001fef84 = v15489;
    *(uint8_t*)0x7fff001fef83 = v15490;
    *(uint8_t*)0x7fff001fef82 = v15491;
    *(uint8_t*)0x7fff001fef81 = v15492;
    *(uint128_t*)0x7fff001fef80 = v16796;

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1034;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1035;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t1036;
    *(uint8_t*)0x7fff001fee86 = t1037;
    *(uint8_t*)0x7fff001fee85 = t1038;
    *(uint8_t*)0x7fff001fee84 = t1039;
    *(uint8_t*)0x7fff001fee83 = t1040;
    *(uint8_t*)0x7fff001fee82 = t1041;
    *(uint8_t*)0x7fff001fee81 = t1042;
    *(uint64_t*)0x7fff001fee80 = v17042;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v17148;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t1043;
    *(uint8_t*)0x7fff001fee6e = t1044;
    *(uint8_t*)0x7fff001fee6d = t1045;
    *(uint8_t*)0x7fff001fee6c = t1046;
    *(uint8_t*)0x7fff001fee6b = t1047;
    *(uint8_t*)0x7fff001fee6a = t1048;
    *(uint8_t*)0x7fff001fee69 = t1049;
    *(uint64_t*)0x7fff001fee68 = v17107;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v17150;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v17123;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v17144;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t1050;
    *(uint8_t*)0x7fff001fee16 = t1051;
    *(uint8_t*)0x7fff001fee15 = t1052;
    *(uint8_t*)0x7fff001fee14 = t1053;
    *(uint8_t*)0x7fff001fee13 = t1054;
    *(uint8_t*)0x7fff001fee12 = t1055;
    *(uint8_t*)0x7fff001fee11 = t1056;
    *(uint64_t*)0x7fff001fee10 = v17044;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
