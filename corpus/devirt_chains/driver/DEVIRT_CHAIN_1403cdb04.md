# Devirtualized pseudocode — chain driver_1403cdb04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cdb04` |
| seed | `0x5e2a89b10f0f6f92` |
| insns_emulated | `4000` |
| expected_insns | `2392` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafd931` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2136 |
| raw mem_writes | 5431 |
| stmts after lifting | 7567 |
| constant-only writes before fold | 5809 |
| constant-only writes after fold  | 5809 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 4780 |
| CSE duplicate RHS avoided | 139 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafd933
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v5552 >> 0x2)
    t3 = zext<?>(v5580)
    t4 = zext<?>(v5697)
    t5 = zext<?>(v5712)
    t6 = zext<?>(v5724)
    t7 = zext<?>(v5732)
    t8 = zext<?>(v5741)
    t9 = zext<?>(v5750)
   t10 = zext<?>(v5753)
   t11 = zext<?>(v5762)
   t12 = zext<?>(v5765)
   t13 = zext<?>(v5773)
   t14 = zext<?>(v5799)
   t15 = zext<?>(v5836)
   t16 = concat(extract<63:16>(v5882), (extract<15:0>(v5799) + zext<?>(v5876)))
   t17 = zext<?>(v5892)
   t18 = zext<?>(v5903)
   t19 = zext<?>(v5911)
   t20 = zext<?>(v5914)
   t21 = zext<?>(v5922)
   t22 = concat(extract<63:16>(v5915), (extract<15:0>(v5914) + zext<?>(v5943)))
   t23 = concat(extract<63:16>(v5893), ((extract<15:0>(v5799) + zext<?>(v5876)) + zext<?>(v5959)))
   t24 = zext<?>(v5973)
   t25 = zext<?>(v5982)
   t26 = zext<?>(v7565)
   t27 = concat(extract<63:8>(v7566), extract<7:0>(v7565))
   t28 = zext<?>(v7636)
   t29 = zext<?>(v7644)
   t30 = zext<?>(v7655)
   t31 = zext<?>(v7677)
   t32 = zext<?>(v7730)
   t33 = concat(extract<63:8>(v7731), (extract<7:0>(v7565) & 0xd))
   t34 = concat(extract<63:8>(v7731), (0x2 * (extract<7:0>(v7565) & 0xd)))
   t35 = concat(extract<63:8>(v7566), (extract<7:0>(v7565) - (0x2 * (extract<7:0>(v7565) & 0xd))))
   t36 = zext<?>(v7942)
   t37 = zext<?>(v7963)
   t38 = concat(extract<63:8>(v7566), ((extract<7:0>(v7565) - (0x2 * (extract<7:0>(v7565) & 0xd))) + 0xe))
   t39 = zext<?>(v7997)
   t40 = zext<?>(v8668)
   t41 = zext<?>(v8872)
   t42 = concat(extract<63:16>(v8862), extract<15:0>(v5799))
   t43 = zext<?>(v9050)
   t44 = concat(extract<63:16>(v9051), extract<15:0>(v5799))
   t45 = zext<?>(v9167)
   t46 = zext<?>(v9175)
   t47 = zext<?>(v9185)
   t48 = zext<?>(v9198)
   t49 = zext<?>(v9206)
   t50 = zext<?>(v9213)
   t51 = zext<?>(v9225)
   t52 = concat(extract<63:16>(v9214), (extract<15:0>(v9213) + zext<?>(v9237)))
   t53 = concat(extract<63:16>(v9261), (extract<15:0>(v5799) + zext<?>(v9255)))
   t54 = zext<?>(v9271)
   t55 = zext<?>(v9280)
   t56 = zext<?>(v9288)
   t57 = zext<?>(v9297)
   t58 = zext<?>(v9308)
   t59 = zext<?>(v9318)
   t60 = zext<?>(v9321)
   t61 = zext<?>(v9329)
   t62 = zext<?>(v9340)
   t63 = zext<?>(v9351)
   t64 = zext<?>(v9359)
   t65 = zext<?>(v9369)
   t66 = zext<?>(v9379)
   t67 = zext<?>(v9389)
   t68 = zext<?>(v9400)
   t69 = zext<?>(v9408)
   t70 = zext<?>(v9417)
   t71 = zext<?>(v9425)
   t72 = zext<?>(v9434)
   t73 = concat(extract<63:16>(v9360), (extract<15:0>(v9359) + zext<?>(v9444)))
   t74 = zext<?>(v9466)
   t75 = concat(extract<63:16>(v9435), ((extract<15:0>(v9434) + extract<15:0>(v5799)) + zext<?>(v9460)))
   t76 = zext<?>(v9477)
   t77 = zext<?>(v9488)
   t78 = zext<?>(v9496)
   t79 = zext<?>(v9499)
   t80 = zext<?>(v9507)
   t81 = concat(extract<63:16>(v9500), (extract<15:0>(v9499) + zext<?>(v9517)))
   t82 = concat(extract<63:16>(v9478), (extract<15:0>(v9477) + zext<?>(v9533)))
   t83 = zext<?>(v9547)
   t84 = zext<?>(v9556)
   t85 = zext<?>(v9567)
   t86 = zext<?>(v9575)
   t87 = zext<?>(v9587)
   t88 = zext<?>(v9597)
   t89 = zext<?>(v9605)
   t90 = zext<?>(v9613)
   t91 = zext<?>(v9620)
   t92 = zext<?>(v9628)
   t93 = zext<?>(v9635)
   t94 = zext<?>(v9643)
   t95 = zext<?>(v9648)
   t96 = zext<?>(v9659)
   t97 = zext<?>(v9668)
   t98 = zext<?>(v9676)
   t99 = zext<?>(v9684)
  t100 = zext<?>(v9689)
  t101 = zext<?>(v9694)
  t102 = zext<?>(v9703)
  t103 = zext<?>(v9708)
  t104 = zext<?>(v9717)
  t105 = zext<?>(v9725)
  t106 = zext<?>(v9734)
  t107 = zext<?>(v9742)
  t108 = zext<?>(v9753)
  t109 = zext<?>(v9763)
  t110 = zext<?>(v9775)
  t111 = zext<?>(v9785)
  t112 = zext<?>(v9790)
  t113 = zext<?>(v9800)
  t114 = zext<?>(v9810)
  t115 = concat(0x0, (((~(v9827) & ~(v9831)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v9835)
  t117 = concat(0x0, (((~(v9853) & ~(v9857)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v9861)
  t119 = zext<?>(v9870)
  t120 = concat(extract<63:16>(v9811), (extract<15:0>(v9810) + zext<?>(v9880)))
  t121 = zext<?>(v9894)
  t122 = zext<?>(v9905)
  t123 = zext<?>(v9910)
  t124 = zext<?>(v9918)
  t125 = zext<?>(v9927)
  t126 = zext<?>(v9935)
  t127 = zext<?>(v9945)
  t128 = zext<?>(v9955)
  t129 = zext<?>(v9963)
  t130 = zext<?>(v9966)
  t131 = zext<?>(v9977)
  t132 = zext<?>(v9985)
  t133 = zext<?>(v9993)
  t134 = zext<?>(v10002)
  t135 = zext<?>(v10011)
  t136 = zext<?>(v10022)
  t137 = zext<?>(v10031)
  t138 = zext<?>(v10041)
  t139 = zext<?>(v10051)
  t140 = concat(extract<63:16>(v9986), (extract<15:0>(v9985) + zext<?>(v10063)))
  t141 = concat(extract<63:16>(v10032), ((extract<15:0>(v10031) + extract<15:0>(v9894)) + zext<?>(v10096)))
  t142 = zext<?>(v10110)
  t143 = zext<?>(v10121)
  t144 = zext<?>(v10129)
  t145 = zext<?>(v10132)
  t146 = zext<?>(v10141)
  t147 = zext<?>(v10149)
  t148 = zext<?>(v10158)
  t149 = zext<?>(v10169)
  t150 = zext<?>(v10178)
  t151 = zext<?>(v10186)
  t152 = zext<?>(v10196)
  t153 = zext<?>(v10204)
  t154 = zext<?>(v10213)
  t155 = zext<?>(v10224)
  t156 = zext<?>(v10233)
  t157 = concat(extract<63:16>(v10159), ((extract<15:0>(v10158) + 0xda7) + zext<?>(v10243)))
  t158 = zext<?>(v10257)
  t159 = concat(extract<63:16>(v10159), (((extract<15:0>(v10158) + 0xda7) + zext<?>(v10243)) - zext<?>(v10267)))
  t160 = zext<?>(v10281)
  t161 = zext<?>(v10284)
  t162 = zext<?>(v10292)
  t163 = zext<?>(v10300)
  t164 = zext<?>(v10308)
  t165 = zext<?>(v10316)
  t166 = zext<?>(v10321)
  t167 = zext<?>(v10329)
  t168 = zext<?>(v10334)
  t169 = zext<?>(v10342)
  t170 = zext<?>(v10350)
  t171 = zext<?>(v10357)
  t172 = zext<?>(v10365)
  t173 = zext<?>(v10376)
  t174 = zext<?>(v10385)
  t175 = zext<?>(v10388)
  t176 = zext<?>(v10396)
  t177 = zext<?>(v10404)
  t178 = zext<?>(v10412)
  t179 = zext<?>(v10417)
  t180 = zext<?>(v10426)
  t181 = zext<?>(v10434)
  t182 = zext<?>(v10443)
  t183 = zext<?>(v10451)
  t184 = zext<?>(v10462)
  t185 = zext<?>(v10472)
  t186 = zext<?>(v10482)
  t187 = zext<?>(v10493)
  t188 = zext<?>(v10503)
  t189 = zext<?>(v10513)
  t190 = concat(0x0, (((~(v10530) & ~(v10534)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v10551)
  t192 = concat(0x0, (((~(v10569) & ~(v10573)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v10577)
  t194 = zext<?>(v10586)
  t195 = concat(extract<63:16>(v10514), (extract<15:0>(v10513) + zext<?>(v10596)))
  t196 = zext<?>(v10610)
  t197 = zext<?>(v10613)
  t198 = zext<?>(v10624)
  t199 = zext<?>(v10632)
  t200 = concat(extract<63:8>(v10640), (extract<7:0>(v10632) & 0x1))
  t201 = concat(extract<63:8>(v10640), (0x2 * (extract<7:0>(v10632) & 0x1)))
  t202 = zext<?>(v10657)
  t203 = concat(extract<63:8>(v10658), (extract<7:0>((0x1 + v10633)) - (0x2 * (extract<7:0>(v10632) & 0x1))))
  t204 = zext<?>(v10670)
  t205 = zext<?>(v10675)
  t206 = concat(extract<63:8>(v10660), (extract<7:0>((0x1 + v10633)) & 0x1f))
  t207 = concat(extract<63:8>(v10692), (extract<7:0>(v10632) >> 0x5))
  t208 = concat(extract<63:8>(v10692), ((extract<7:0>(v10632) >> 0x5) + zext<?>(v10703)))
  t209 = concat(extract<63:8>(v10658), ((extract<7:0>((0x1 + v10633)) - (0x2 * (extract<7:0>(v10632) & 0x1))) & 0x1f))
  t210 = concat(extract<63:8>(v10692), (((extract<7:0>(v10632) >> 0x5) + zext<?>(v10703)) - zext<?>(v10726)))
  t211 = concat(extract<63:8>(v10692), ((((extract<7:0>(v10632) >> 0x5) + zext<?>(v10703)) - zext<?>(v10726)) << 0x5))
  t212 = concat(extract<63:8>(v10692), (((((extract<7:0>(v10632) >> 0x5) + zext<?>(v10703)) - zext<?>(v10726)) << 0x5) | ((extract<7:0>((0x1 + v10633)) - (0x2 * (extract<7:0>(v10632) & 0x1))) & 0x1f)))
  t213 = zext<?>(v10826)
  t214 = zext<?>(v10835)
  t215 = zext<?>(v10845)
  t216 = zext<?>(v10853)
  t217 = zext<?>(v10861)
  t218 = zext<?>(v10877)
  t219 = concat(0x0, (((~(v10906) & ~(v10910)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v10914)
  t221 = zext<?>(v10922)
  t222 = zext<?>(v10930)
  t223 = zext<?>(v10938)
  t224 = zext<?>(v10948)
  t225 = concat(extract<63:16>(v10939), ((extract<15:0>(v10938) + extract<15:0>(v10912)) + zext<?>(v10966)))
  t226 = zext<?>(v10980)
  t227 = concat(extract<63:16>(v10939), (((extract<15:0>(v10938) + extract<15:0>(v10912)) + zext<?>(v10966)) - zext<?>(v10990)))
  t228 = zext<?>(v11024)
  t229 = zext<?>(v11032)
  t230 = (v11569 ^ v11565)
  t231 = (v11571 * v11565)
  t232 = (v11582 >> 0x3c)
  t233 = (v11591 >> 0x20)
  t234 = (v11593 >> (zext<64>(extract<7:0>(v11584)) & 0x3f))
  t235 = (v11600 ^ v11578)
  t236 = (v11625 * v11565)
  t237 = (v11638 ^ v11636)
  t238 = (v11640 * v11636)
  t239 = (v11651 >> 0x3c)
  t240 = (v11660 >> 0x20)
  t241 = (v11662 >> (zext<64>(extract<7:0>(v11653)) & 0x3f))
  t242 = (v11669 ^ v11647)
  t243 = (v11676 * v11636)
  t244 = (v11632 ^ v11683)
  t245 = (v11694 ^ v11687)
  t246 = (v11718 ^ v11716)
  t247 = (v11720 * v11716)
  t248 = (v11731 >> 0x3c)
  t249 = (v11740 >> 0x20)
  t250 = (v11742 >> (zext<64>(extract<7:0>(v11733)) & 0x3f))
  t251 = (v11749 ^ v11727)
  t252 = (v11756 * v11716)
  t253 = (v11763 ^ v11683)
  t254 = (v11774 ^ v11767)
  t255 = (v11851 | v11776)
  t256 = concat(extract<63:8>(v11703), ((v11858 == 1) ? 0x1 : 0x0))
  t257 = (v11864 ^ v11862)
  t258 = (v11866 * v11862)
  t259 = (v11877 >> 0x3c)
  t260 = (v11886 >> 0x20)
  t261 = (v11888 >> (zext<64>(extract<7:0>(v11879)) & 0x3f))
  t262 = (v11895 ^ v11873)
  t263 = (v11902 * v11862)
  t264 = (v11909 ^ v11683)
  t265 = (v11927 ^ v11920)
  t266 = concat(0x0, ((v11941 == 1) ? 0x1 : 0x0))
  t267 = (v11960 ^ v11958)
  t268 = (v11962 * v11958)
  t269 = (v11973 >> 0x3c)
  t270 = (v11982 >> 0x20)
  t271 = (v11984 >> (zext<64>(extract<7:0>(v11975)) & 0x3f))
  t272 = (v11991 ^ v11969)
  t273 = (v12018 * v11958)
  t274 = (v12025 ^ v11683)
  t275 = (v12052 + v12044)
  t276 = (v12621 ^ v12617)
  t277 = (v12623 * v12617)
  t278 = (v12634 >> 0x3c)
  t279 = (v12643 >> 0x20)
  t280 = (v12645 >> (zext<64>(extract<7:0>(v12636)) & 0x3f))
  t281 = (v12652 ^ v12630)
  t282 = (v12669 * v12617)
  t283 = (v12682 ^ v12680)
  t284 = (v12684 * v12680)
  t285 = (v12695 >> 0x3c)
  t286 = (v12704 >> 0x20)
  t287 = (v12706 >> (zext<64>(extract<7:0>(v12697)) & 0x3f))
  t288 = (v12713 ^ v12691)
  t289 = (v12720 * v12680)
  t290 = (v12676 ^ v12727)
  t291 = (v12740 ^ v12738)
  t292 = (v12742 * v12738)
  t293 = (v12753 >> 0x3c)
  t294 = (v12762 >> 0x20)
  t295 = (v12764 >> (zext<64>(extract<7:0>(v12755)) & 0x3f))
  t296 = (v12778 ^ v12731)
  t297 = (v12771 ^ v12749)
  t298 = (v12787 * v12738)
  t299 = (v12794 ^ v12727)
  t300 = (v12805 ^ v12798)
  t301 = (v12807 | v12780)
  t302 = (v12823 ^ v12821)
  t303 = (v12825 * v12821)
  t304 = (v12836 >> 0x3c)
  t305 = (v12845 >> 0x20)
  t306 = (v12847 >> (zext<64>(extract<7:0>(v12838)) & 0x3f))
  t307 = (v12854 ^ v12832)
  t308 = (v12861 * v12821)
  t309 = (v12868 ^ v12727)
  t310 = (v12879 ^ v12872)
  t311 = (v12881 | v12814)
  t312 = concat(0x0, ((v12954 == 1) ? 0x1 : 0x0))
  t313 = (v12960 ^ v12958)
  t314 = (v12962 * v12958)
  t315 = (v12973 >> 0x3c)
  t316 = (v12982 >> 0x20)
  t317 = (v12984 >> (zext<64>(extract<7:0>(v12975)) & 0x3f))
  t318 = (v12991 ^ v12969)
  t319 = (v13025 * v12958)
  t320 = (v13032 ^ v12727)
  t321 = (v13088 + v13080)
  t322 = (v13229 * v12619)
  t323 = (v13240 * v12619)
  t324 = (v13221 + v12619)
  t325 = (v13236 + v13221)
  t326 = (v13242 + v13221)
  t327 = -(v13471)
  t328 = (v13461 + v13485)
  t329 = zext<?>(v13505)
  t330 = zext<?>(v13515)
  t331 = zext<?>(v13518)
  t332 = zext<?>(v13521)
  t333 = zext<?>(v13531)
  t334 = (v13550 * v13471)
  t335 = zext<?>(v13578)
  t336 = zext<?>(v13586)
  t337 = zext<?>(v13596)
  t338 = zext<?>(v13604)
  t339 = zext<?>(v13612)
  t340 = zext<?>(v13632)
  t341 = zext<?>(v13651)
  t342 = (v13671 << 0x1c)
  t343 = (v13587 | v13673)
  t344 = concat(extract<63:8>(v13605), (((~(v13689) & ~(v13693)) == 1) ? 0x1 : 0x0))
  t345 = concat(extract<63:8>(v13605), ((((~(v13689) & ~(v13693)) == 1) ? 0x1 : 0x0) - zext<?>(v13699)))
  t346 = zext<?>(v13714)
  t347 = (v13715 << 0x38)
  t348 = (v13680 & v13724)
  t349 = (v13726 | v13717)
  t350 = (v13740 * v13733)
  t351 = (v13761 + v13747)
  t352 = (v13777 * v13471)
  t353 = (v13893 * v13895)
  t354 = (v13895 - v13886)
  t355 = (v13901 + v13909)
  t356 = (v13897 - v13961)
  t357 = (v13965 - v13886)
  t358 = (v13973 + v13909)
  t359 = (v13911 - v13961)
  t360 = (v13961 + v13886)
  t361 = (v14025 + v14017)
  t362 = zext<?>(v14567)
  t363 = concat(0x0, (((((extract<7:0>(v10632) >> 0x5) + zext<?>(v10703)) - zext<?>(v10726)) << 0x5) | ((extract<7:0>((0x1 + v10633)) - (0x2 * (extract<7:0>(v10632) & 0x1))) & 0x1f)))
  t364 = (v15113 * v15109)
  t365 = (v15123 * v15119)
  t366 = (v15119 * v15129)
  t367 = (v15131 + v15115)
  t368 = (v15162 >> 0x3a)
  t369 = (v15164 - v15111)
  t370 = (v15171 * v15109)
  t371 = (v15111 * v15129)
  t372 = (v15179 + v15125)
  t373 = (v15183 + v15125)
  t374 = (v15246 | v11776)
  t375 = (v15248 | v11696)
  t376 = concat(extract<63:8>(v14835), ((v15260 == 0) ? 0x1 : 0x0))
  t377 = concat(extract<63:8>(v14835), (((v15260 == 0) ? 0x1 : 0x0) | 0x1))
  t378 = concat(extract<63:8>(v14835), ((((v15260 == 0) ? 0x1 : 0x0) | 0x1) & 0x43))
  t379 = zext<?>(v15563)
  t380 = (v15580 * v15573)
  t381 = (v15586 + v15582)
  t382 = (v15588 * v3059)
  t383 = (v15666 + v13036)
  t384 = (v15722 + v15714)
  t385 = extract<63:56>(v2048)
  t386 = extract<55:48>(v2048)
  t387 = extract<47:40>(v2048)
  t388 = extract<39:32>(v2048)
  t389 = extract<31:24>(v2048)
  t390 = extract<23:16>(v2048)
  t391 = extract<15:8>(v2048)
  t392 = extract<63:56>(v2050)
  t393 = extract<55:48>(v2050)
  t394 = extract<47:40>(v2050)
  t395 = extract<39:32>(v2050)
  t396 = extract<31:24>(v2050)
  t397 = extract<23:16>(v2050)
  t398 = extract<15:8>(v2050)
  t399 = extract<63:56>(v2054)
  t400 = extract<55:48>(v2054)
  t401 = extract<47:40>(v2054)
  t402 = extract<39:32>(v2054)
  t403 = extract<31:24>(v2054)
  t404 = extract<23:16>(v2054)
  t405 = extract<15:8>(v2054)
  t406 = extract<63:56>(v2058)
  t407 = extract<55:48>(v2058)
  t408 = extract<47:40>(v2058)
  t409 = extract<39:32>(v2058)
  t410 = extract<31:24>(v2058)
  t411 = extract<23:16>(v2058)
  t412 = extract<15:8>(v2058)
  t413 = extract<63:56>(v2056)
  t414 = extract<55:48>(v2056)
  t415 = extract<47:40>(v2056)
  t416 = extract<39:32>(v2056)
  t417 = extract<31:24>(v2056)
  t418 = extract<23:16>(v2056)
  t419 = extract<15:8>(v2056)
  t420 = extract<63:56>(v2051)
  t421 = extract<55:48>(v2051)
  t422 = extract<47:40>(v2051)
  t423 = extract<39:32>(v2051)
  t424 = extract<31:24>(v2051)
  t425 = extract<23:16>(v2051)
  t426 = extract<15:8>(v2051)
  t427 = extract<63:56>(v2053)
  t428 = extract<55:48>(v2053)
  t429 = extract<47:40>(v2053)
  t430 = extract<39:32>(v2053)
  t431 = extract<31:24>(v2053)
  t432 = extract<23:16>(v2053)
  t433 = extract<15:8>(v2053)
  t434 = extract<63:56>(v2055)
  t435 = extract<55:48>(v2055)
  t436 = extract<47:40>(v2055)
  t437 = extract<39:32>(v2055)
  t438 = extract<31:24>(v2055)
  t439 = extract<23:16>(v2055)
  t440 = extract<15:8>(v2055)
  t441 = extract<63:56>(v2057)
  t442 = extract<55:48>(v2057)
  t443 = extract<47:40>(v2057)
  t444 = extract<39:32>(v2057)
  t445 = extract<31:24>(v2057)
  t446 = extract<23:16>(v2057)
  t447 = extract<15:8>(v2057)
  t448 = extract<63:56>(v2403)
  t449 = extract<55:48>(v2403)
  t450 = extract<47:40>(v2403)
  t451 = extract<39:32>(v2403)
  t452 = extract<31:24>(v2403)
  t453 = extract<23:16>(v2403)
  t454 = extract<15:8>(v2403)
  t455 = extract<63:56>(v2059)
  t456 = extract<55:48>(v2059)
  t457 = extract<47:40>(v2059)
  t458 = extract<39:32>(v2059)
  t459 = extract<31:24>(v2059)
  t460 = extract<23:16>(v2059)
  t461 = extract<15:8>(v2059)
  t462 = extract<63:56>(v2049)
  t463 = extract<55:48>(v2049)
  t464 = extract<47:40>(v2049)
  t465 = extract<39:32>(v2049)
  t466 = extract<31:24>(v2049)
  t467 = extract<23:16>(v2049)
  t468 = extract<15:8>(v2049)
  t469 = extract<63:56>(v2805)
  t470 = extract<55:48>(v2805)
  t471 = extract<47:40>(v2805)
  t472 = extract<39:32>(v2805)
  t473 = extract<31:24>(v2805)
  t474 = extract<23:16>(v2805)
  t475 = extract<15:8>(v2805)
  t476 = extract<63:56>(v2818)
  t477 = extract<55:48>(v2818)
  t478 = extract<47:40>(v2818)
  t479 = extract<39:32>(v2818)
  t480 = extract<31:24>(v2818)
  t481 = extract<23:16>(v2818)
  t482 = extract<15:8>(v2818)
  t483 = extract<63:56>(v3005)
  t484 = extract<55:48>(v3005)
  t485 = extract<47:40>(v3005)
  t486 = extract<39:32>(v3005)
  t487 = extract<31:24>(v3005)
  t488 = extract<23:16>(v3005)
  t489 = extract<15:8>(v3005)
  t490 = extract<63:56>(v3046)
  t491 = extract<55:48>(v3046)
  t492 = extract<47:40>(v3046)
  t493 = extract<39:32>(v3046)
  t494 = extract<31:24>(v3046)
  t495 = extract<23:16>(v3046)
  t496 = extract<15:8>(v3046)
  t497 = extract<63:56>(v3059)
  t498 = extract<55:48>(v3059)
  t499 = extract<47:40>(v3059)
  t500 = extract<39:32>(v3059)
  t501 = extract<31:24>(v3059)
  t502 = extract<23:16>(v3059)
  t503 = extract<15:8>(v3059)
  t504 = (extract<31:0>(v5554) * 0x25a9182d)
  t505 = extract<63:56>(v5589)
  t506 = extract<55:48>(v5589)
  t507 = extract<47:40>(v5589)
  t508 = extract<39:32>(v5589)
  t509 = extract<31:24>(v5580)
  t510 = extract<23:16>(v5580)
  t511 = extract<15:8>(v5580)
  t512 = (v5580 & 0x3ffff)
  t513 = extract<31:24>(v5697)
  t514 = extract<23:16>(v5697)
  t515 = extract<15:8>(v5697)
  t516 = extract<7:0>(v5697)
  t517 = (v5580 & 0xd037)
  t518 = (v5724 + v5724)
  t519 = -(v5732)
  t520 = extract<31:0>((v5616 + v5742))
  t521 = (v5750 + 0x2d037)
  t522 = extract<31:0>((0x2d037 + v5616))
  t523 = (v5762 & 0x3ffff)
  t524 = (v5580 >> 0x12)
  t525 = extract<63:56>(v5800)
  t526 = extract<55:48>(v5800)
  t527 = extract<47:40>(v5800)
  t528 = extract<39:32>(v5800)
  t529 = extract<31:24>(v5799)
  t530 = extract<23:16>(v5799)
  t531 = extract<15:8>(v5799)
  t532 = (v5580 >> 0x11)
  t533 = extract<31:24>(v5836)
  t534 = extract<23:16>(v5836)
  t535 = extract<15:8>(v5836)
  t536 = extract<7:0>(v5836)
  t537 = extract<31:0>(v5884)
  t538 = (v5765 >> 0x11)
  t539 = extract<31:0>((v5904 + (v5893 * 0x2)))
  t540 = (v5911 & 0xf27)
  t541 = (v5753 & 0x3ffff)
  t542 = extract<63:56>(v5923)
  t543 = extract<55:48>(v5923)
  t544 = extract<47:40>(v5923)
  t545 = extract<39:32>(v5923)
  t546 = extract<31:24>(v5922)
  t547 = extract<23:16>(v5922)
  t548 = extract<15:8>(v5922)
  t549 = (v5773 - v5922)
  t550 = (v5773 - v5765)
  t551 = (extract<31:0>(v5965) - extract<31:0>(v5949))
  t552 = (v5973 << 0x12)
  t553 = extract<63:56>(v5983)
  t554 = extract<55:48>(v5983)
  t555 = extract<47:40>(v5983)
  t556 = extract<39:32>(v5983)
  t557 = extract<31:24>(v5982)
  t558 = extract<23:16>(v5982)
  t559 = extract<15:8>(v5982)
  t560 = extract<63:56>(v7207)
  t561 = extract<55:48>(v7207)
  t562 = extract<47:40>(v7207)
  t563 = extract<39:32>(v7207)
  t564 = extract<7:0>(v5580)
  t565 = (v5580 >> 0x1c)
  t566 = (v5580 & 0x9f56)
  t567 = (v7636 + v7636)
  t568 = (0x29f56 + v5580)
  t569 = extract<63:56>(v7250)
  t570 = extract<55:48>(v7250)
  t571 = extract<47:40>(v7250)
  t572 = extract<39:32>(v7250)
  t573 = (v7655 - v7644)
  t574 = extract<63:56>(v7678)
  t575 = extract<55:48>(v7678)
  t576 = extract<47:40>(v7678)
  t577 = extract<39:32>(v7678)
  t578 = extract<31:24>(v7677)
  t579 = extract<23:16>(v7677)
  t580 = extract<15:8>(v7677)
  t581 = extract<31:0>(v7722)
  t582 = extract<31:24>((v5580 & 0x3ffff))
  t583 = extract<23:16>((v5580 & 0x3ffff))
  t584 = extract<15:8>((v5580 & 0x3ffff))
  t585 = extract<7:0>((v5580 & 0x3ffff))
  t586 = extract<63:56>(v7943)
  t587 = extract<55:48>(v7943)
  t588 = extract<47:40>(v7943)
  t589 = extract<39:32>(v7943)
  t590 = extract<31:24>(v7942)
  t591 = extract<23:16>(v7942)
  t592 = extract<15:8>(v7942)
  t593 = extract<31:24>(v7963)
  t594 = extract<23:16>(v7963)
  t595 = extract<15:8>(v7963)
  t596 = extract<63:56>(v7566)
  t597 = extract<55:48>(v7566)
  t598 = extract<47:40>(v7566)
  t599 = extract<39:32>(v7566)
  t600 = extract<31:24>(v7565)
  t601 = extract<23:16>(v7565)
  t602 = extract<15:8>(v7565)
  t603 = (v7655 & 0x3ffff)
  t604 = extract<31:24>(v7997)
  t605 = extract<23:16>(v7997)
  t606 = extract<15:8>(v7997)
  t607 = extract<7:0>(v7997)
  t608 = extract<63:56>(v8292)
  t609 = extract<55:48>(v8292)
  t610 = extract<47:40>(v8292)
  t611 = extract<39:32>(v8292)
  t612 = extract<31:0>(v8883)
  t613 = (v7942 >> 0x11)
  t614 = extract<31:0>((v9168 + (v9159 * 0x2)))
  t615 = extract<31:0>(v9069)
  t616 = (v7963 >> 0x11)
  t617 = extract<31:0>((v9199 + (v9186 * 0x2)))
  t618 = (v9206 & 0x2f0f)
  t619 = (v7677 & 0x3ffff)
  t620 = (v7997 - v9225)
  t621 = (v7997 - v7963)
  t622 = (extract<31:0>(v9263) - extract<31:0>(v9245))
  t623 = (v9271 << 0x12)
  t624 = (v9225 + v9280)
  t625 = (v9288 + 0xde1c0000)
  t626 = (v9297 >> (zext<32>(((extract<7:0>(v7565) - (0x2 * (extract<7:0>(v7565) & 0xd))) + 0xe)) & 0x1f))
  t627 = extract<31:0>((v9309 + v9316))
  t628 = (v5580 & v9308)
  t629 = (v9321 + v9321)
  t630 = (v9318 - v9329)
  t631 = (v9308 >> 0x11)
  t632 = (v9351 & v9206)
  t633 = (v9318 & 0x3ffff)
  t634 = (0x9f56 & v9340)
  t635 = (0x29f56 + v9340)
  t636 = (v9340 & 0x3ffff)
  t637 = (v9379 + v9379)
  t638 = (v9389 & 0x3ffff)
  t639 = -(v9408)
  t640 = (v9308 >> 0x12)
  t641 = (v9369 - v9400)
  t642 = (v9369 - v7963)
  t643 = extract<31:0>((0x29f56 + (v9341 + v9426)))
  t644 = (extract<31:0>(v9469) - extract<31:0>(v9450))
  t645 = (v9400 >> 0x11)
  t646 = extract<31:0>((v9489 + (v9478 * 0x2)))
  t647 = (v9496 & 0x2f0f)
  t648 = (v9466 & 0x3ffff)
  t649 = (v9417 - v9507)
  t650 = (v9417 - v9400)
  t651 = (extract<31:0>(v9539) - extract<31:0>(v9523))
  t652 = (v9547 + 0x3787)
  t653 = (v9556 << 0x12)
  t654 = (v9567 | v9507)
  t655 = (v9575 & 0xfffc000)
  t656 = (v9575 & 0x3fff)
  t657 = (v9587 >> 0xe)
  t658 = (v9605 * 0x3737)
  t659 = (v9613 << 0xe)
  t660 = (v9597 * 0x1762)
  t661 = (v9628 << 0xe)
  t662 = (v9597 * 0x3737)
  t663 = (v9635 + v9643)
  t664 = (v9648 + v9620)
  t665 = (v9556 >> 0xa)
  t666 = (v9668 & 0xf)
  t667 = (v9676 * 0x3737)
  t668 = (v9597 * 0x3ffa)
  t669 = (v9689 + v9684)
  t670 = (v9605 * 0x1762)
  t671 = (v9694 + v9703)
  t672 = (v9613 >> 0xe)
  t673 = (v9717 + v9708)
  t674 = (v9628 >> 0xe)
  t675 = (v9734 + v9725)
  t676 = (v9648 & 0xfffffff)
  t677 = (v9659 & 0xfffffff)
  t678 = (v9659 & 0x3ffff)
  t679 = extract<31:0>((v9660 + v9783))
  t680 = (v9785 & 0x3ffff)
  t681 = (v9790 >> 0xc)
  t682 = (v9763 >> 0x12)
  t683 = (v9643 - v9753)
  t684 = (extract<31:0>(v9833) + v9742)
  t685 = (v9753 - v9763)
  t686 = (extract<31:0>(v9859) + v9835)
  t687 = (v9861 << 0xa)
  t688 = (v9790 - v9775)
  t689 = (extract<31:0>(v9886) + v9870)
  t690 = extract<31:0>((v9895 + v9903))
  t691 = (v9905 << 0x6)
  t692 = (v9659 + v9800)
  t693 = (v9800 | v9910)
  t694 = (v9927 & v9785)
  t695 = (v9905 & 0x3fff)
  t696 = (v9790 >> 0x11)
  t697 = extract<31:0>((v9956 + (v9895 * 0x2)))
  t698 = (v9963 + 0x1b4e)
  t699 = (v9945 >> 0xb)
  t700 = (v9977 & v9966)
  t701 = (v9918 + 0x300bd)
  t702 = (v9993 + v9910)
  t703 = (v9935 + v9935)
  t704 = (v10002 - v10011)
  t705 = (v9945 >> 0xc)
  t706 = (v10002 & 0x3ffff)
  t707 = (v10022 & 0x3ffff)
  t708 = (v10041 - v10051)
  t709 = (v10041 - v9790)
  t710 = (extract<31:0>(v10102) - extract<31:0>(v10069))
  t711 = (v10022 << 0x7)
  t712 = extract<31:0>((v10111 + v10122))
  t713 = (v10110 + 0xda7)
  t714 = (v10132 & v10121)
  t715 = (v10141 + v10141)
  t716 = (v10129 - v10149)
  t717 = (v10158 + 0xda7)
  t718 = (v10169 >> 0x9)
  t719 = (v10178 & 0x1f)
  t720 = (v10186 & v10022)
  t721 = (v10186 + v10022)
  t722 = (v10196 + v10196)
  t723 = (v10204 - v10213)
  t724 = (v10204 & 0x3ffff)
  t725 = (v10233 - v10051)
  t726 = (v10224 & 0x3ffff)
  t727 = (v10233 - v10257)
  t728 = extract<31:0>(v10273)
  t729 = (v10281 << 0x12)
  t730 = (v10284 | v10257)
  t731 = (0xfffc000 & v10292)
  t732 = (v10292 & 0x3fff)
  t733 = (v10308 * 0x2c5)
  t734 = (v10308 << 0x8)
  t735 = extract<31:0>((v10322 + (v10322 * 0x2)))
  t736 = (v10329 << 0xe)
  t737 = (v10300 >> 0xe)
  t738 = (v10342 * 0x2c5)
  t739 = (v10350 << 0xe)
  t740 = (v10357 + v10316)
  t741 = (v10365 + v10334)
  t742 = extract<31:0>((v10343 + (v10343 * 0x2)))
  t743 = (v10385 << 0x8)
  t744 = (extract<31:0>(v10273) >> 0xa)
  t745 = (v10396 & 0xf)
  t746 = (v10404 * 0x2c5)
  t747 = (v10412 + v10388)
  t748 = (v10329 >> 0xe)
  t749 = (v10426 + v10417)
  t750 = (v10350 >> 0xe)
  t751 = (v10443 + v10434)
  t752 = (v10365 & 0xfffffff)
  t753 = (v10376 & 0xfffffff)
  t754 = (v10376 + 0x37737)
  t755 = (v10482 & 0x3ffff)
  t756 = (v10482 << 0xd)
  t757 = (v10472 >> 0x12)
  t758 = (v10316 - v10462)
  t759 = (extract<31:0>(v10536) + v10451)
  t760 = (v10462 - v10472)
  t761 = (extract<31:0>(v10575) + v10551)
  t762 = (v10577 << 0xa)
  t763 = (v10493 - 0x37737)
  t764 = extract<31:0>((v10602 + v10587))
  t765 = (v10610 + 0x11ab)
  t766 = (v10613 & 0x3ffe)
  t767 = (v10624 >> 0x1)
  t768 = extract<31:0>((0x1 + v10633))
  t769 = extract<31:0>((v10633 + v10504))
  t770 = (v10670 & 0x3ffff)
  t771 = ((extract<7:0>((0x1 + v10633)) & 0x1f) - 0x1)
  t772 = ((extract<7:0>((0x1 + v10633)) & 0x1f) - ((extract<7:0>((0x1 + v10633)) - (0x2 * (extract<7:0>(v10632) & 0x1))) & 0x1f))
  t773 = (v10503 + v10632)
  t774 = (v10826 + 0x1)
  t775 = (v10835 & 0x3ffff)
  t776 = (v10670 & 0x1)
  t777 = (v10853 + v10853)
  t778 = extract<31:24>(v10861)
  t779 = extract<23:16>(v10861)
  t780 = extract<15:8>(v10861)
  t781 = (v10835 - v10861)
  t782 = extract<63:56>(v10683)
  t783 = extract<55:48>(v10683)
  t784 = extract<47:40>(v10683)
  t785 = extract<39:32>(v10683)
  t786 = extract<31:24>(v10675)
  t787 = extract<23:16>(v10675)
  t788 = extract<15:8>(v10675)
  t789 = (v10632 - v10675)
  t790 = (v10482 >> 0x5)
  t791 = (v10914 & 0x1fff)
  t792 = (v10613 << 0xd)
  t793 = (v10930 | v10922)
  t794 = (v10938 + extract<31:0>(v10912))
  t795 = extract<31:24>(v10948)
  t796 = extract<23:16>(v10948)
  t797 = extract<15:8>(v10948)
  t798 = extract<7:0>(v10948)
  t799 = (v10845 - v10675)
  t800 = (v10877 & 0x3ffff)
  t801 = (v10845 - v10980)
  t802 = (extract<31:0>(v10996) << 0x12)
  t803 = (v11024 | v10980)
  t804 = extract<31:24>(v11032)
  t805 = extract<23:16>(v11032)
  t806 = extract<15:8>(v11032)
  t807 = extract<7:0>(v11032)
  t808 = extract<63:56>(v11696)
  t809 = extract<55:48>(v11696)
  t810 = extract<47:40>(v11696)
  t811 = extract<39:32>(v11696)
  t812 = extract<31:24>(v11696)
  t813 = extract<23:16>(v11696)
  t814 = extract<15:8>(v11696)
  t815 = extract<63:56>(v11776)
  t816 = extract<55:48>(v11776)
  t817 = extract<47:40>(v11776)
  t818 = extract<39:32>(v11776)
  t819 = extract<31:24>(v11776)
  t820 = extract<23:16>(v11776)
  t821 = extract<15:8>(v11776)
  t822 = extract<63:56>(v11936)
  t823 = extract<55:48>(v11936)
  t824 = extract<47:40>(v11936)
  t825 = extract<39:32>(v11936)
  t826 = extract<31:24>(v11936)
  t827 = extract<23:16>(v11936)
  t828 = extract<15:8>(v11936)
  t829 = extract<63:56>(v13036)
  t830 = extract<55:48>(v13036)
  t831 = extract<47:40>(v13036)
  t832 = extract<39:32>(v13036)
  t833 = extract<31:24>(v13036)
  t834 = extract<23:16>(v13036)
  t835 = extract<15:8>(v13036)
  t836 = (v10948 << 0x12)
  t837 = extract<31:0>((v13506 + v13513))
  t838 = (v13518 + 0x1)
  t839 = (v13521 - v10861)
  t840 = (v13515 & 0xfffffff)
  t841 = (v13531 & 0xfffffff)
  t842 = (v10948 >> 0xa)
  t843 = (v13596 & 0xf)
  t844 = (v13521 & 0xfffffff)
  t845 = (v13612 - v13578)
  t846 = (v13604 + zext<?>(v13624))
  t847 = (v13612 - v13586)
  t848 = (v13632 - zext<?>(v13643))
  t849 = (v13604 - v13632)
  t850 = (v13632 - v13651)
  t851 = ((((~(v13689) & ~(v13693)) == 1) ? 0x1 : 0x0) - zext<?>(v13699))
  t852 = zext<?>(v13713)
  t853 = extract<63:56>(v13865)
  t854 = extract<55:48>(v13865)
  t855 = extract<47:40>(v13865)
  t856 = extract<39:32>(v13865)
  t857 = extract<31:24>(v13865)
  t858 = extract<23:16>(v13865)
  t859 = extract<15:8>(v13865)
  t860 = extract<63:56>(v14041)
  t861 = extract<55:48>(v14041)
  t862 = extract<47:40>(v14041)
  t863 = extract<39:32>(v14041)
  t864 = extract<31:24>(v14041)
  t865 = extract<23:16>(v14041)
  t866 = extract<15:8>(v14041)
  t867 = extract<31:0>((0x1e4c0000 + (v14565 + v14563)))
  t868 = extract<31:24>((0x1e4c0000 + (v14565 + v14563)))
  t869 = extract<23:16>((0x1e4c0000 + (v14565 + v14563)))
  t870 = extract<15:8>((0x1e4c0000 + (v14565 + v14563)))
  t871 = extract<63:56>(v15290)
  t872 = extract<55:48>(v15290)
  t873 = extract<47:40>(v15290)
  t874 = extract<39:32>(v15290)
  t875 = extract<31:24>(v15290)
  t876 = extract<23:16>(v15290)
  t877 = extract<15:8>(v15290)
  t878 = extract<63:56>(v15303)
  t879 = extract<55:48>(v15303)
  t880 = extract<47:40>(v15303)
  t881 = extract<39:32>(v15303)
  t882 = extract<31:24>(v15303)
  t883 = extract<23:16>(v15303)
  t884 = extract<15:8>(v15303)
  t885 = extract<63:56>(v15238)
  t886 = extract<55:48>(v15238)
  t887 = extract<47:40>(v15238)
  t888 = extract<39:32>(v15238)
  t889 = extract<31:24>(v15238)
  t890 = extract<23:16>(v15238)
  t891 = extract<15:8>(v15238)
  t892 = ((((v15260 == 0) ? 0x1 : 0x0) | 0x1) & 0x43)
  t893 = zext<?>(v15562)
  t894 = extract<63:56>(v15596)
  t895 = extract<55:48>(v15596)
  t896 = extract<47:40>(v15596)
  t897 = extract<39:32>(v15596)
  t898 = extract<31:24>(v15596)
  t899 = extract<23:16>(v15596)
  t900 = extract<15:8>(v15596)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411e4f57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142024c42: mov rbp, rsp
    rbp = v2770;

    // 0x142024c4c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142024c57: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142024c63: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142024c6f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142024c7e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142024c97: mov rdx, rax
    rdx = v2855;

    // 0x142024c9a: mov r8, rax
    r8 = v2855;

    // 0x142024cc0: mov rdi, rsi
    rdi = v2896;

    // 0x142024cfe: or rsi, rdi
    rsi = v2958;

    // 0x142024d01: imul rax, rsi
    rax = v2871;

    // 0x142024d05: mov rdi, rsi
    rdi = v2971;

    // 0x142024d0b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142024d1a: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142024d29: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x142024d4f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142024d5e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142024d8b: mov rsi, r8
    rsi = v2859;

    // 0x142024d8e: mov rcx, r8
    rcx = v2859;

    // 0x142024da1: imul rdx, rdi
    rdx = v3110;

    // 0x142024dc9: mov rcx, r8
    rcx = v2859;

    // 0x142024ddc: imul rdx, rdi
    rdx = v3166;

    // 0x142024e01: mov r8, r10
    r8 = v2844;

    // 0x142024e07: mov rcx, rsi
    rcx = v3096;

    // 0x142024e1a: imul r15, rdi
    r15 = v3224;

    // 0x142024e2e: mov rcx, rsi
    rcx = v3096;

    // 0x142024e41: imul rdx, rdi
    rdx = v3265;

    // 0x142024e59: mov rsi, rcx
    rsi = v3253;

    // 0x142024e5c: mov r9, rcx
    r9 = v3253;

    // 0x142024e6f: imul rcx, rdi
    rcx = v3319;

    // 0x142024ea2: mov rax, r9
    rax = v3307;

    // 0x142024ea5: mov r10, r11
    r10 = v3018;

    // 0x142024ea8: sub rax, r11
    rax = v3391;

    // 0x142024eab: imul rax, rdi
    rax = v3395;

    // 0x142024eb6: mov rcx, rdi
    rcx = v2982;

    // 0x142024ed0: mov rsi, r10
    rsi = v3393;

    // 0x142024ed9: mov rdi, rsi
    rdi = v3457;

    // 0x142024eef: mov rdx, rdi
    rdx = v3466;

    // 0x142024ef6: mov rdi, rsi
    rdi = v3501;

    // 0x142024efd: or r11, rdi
    r11 = v3448;

    // 0x142024f00: mov rdi, r10
    rdi = v3393;

    // 0x142024f0d: sete bl
    rbx = t1;

    // 0x142024f2d: or r11, rax
    r11 = v3593;

    // 0x142024f3e: imul rax, rcx
    rax = v3620;

    // 0x142024f49: mov rbx, rcx
    rbx = v3418;

    // 0x142024f7a: or rcx, rax
    rcx = v3673;

    // 0x142024f91: or rcx, rax
    rcx = v3748;

    // 0x142024f9b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3188;

    // 0x142024fa5: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3132;

    // 0x142025008: imul rax, rbx
    rax = v3925;

    // 0x14202500c: mov r13, rbx
    r13 = v3643;

    // 0x1420250c4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3466;

    // 0x1420250cb: mov rsi, rdx
    rsi = v4217;

    // 0x1420250d2: or r8, rsi
    r8 = v4191;

    // 0x1420250f7: or r8, rax
    r8 = v4270;

    // 0x1420250fa: mov r15, r8
    r15 = v4277;

    // 0x142025173: imul rsi, r13
    rsi = v4450;

    // 0x1420251e9: mov r14, qword ptr [rbp - 0x30]
    r14 = v3393;

    // 0x14202523f: mov rdx, rax
    rdx = v4748;

    // 0x142025269: mov rcx, rsi
    rcx = v4600;

    // 0x142025285: mov r9, r12
    r9 = v4708;

    // 0x1420252af: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3277;

    // 0x1420252c3: mov rax, qword ptr [rbp - 0x30]
    rax = v3393;

    // 0x1420252d9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3466;

    // 0x1420252df: mov rdx, rcx
    rdx = v4991;

    // 0x1420252e6: or rsi, rdx
    rsi = v4965;

    // 0x1420252f4: mov r13, qword ptr [rbp - 0x10]
    r13 = v3540;

    // 0x14202530f: or rsi, rax
    rsi = v5052;

    // 0x142025312: mov rcx, rsi
    rcx = v5059;

    // 0x14202531f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3074;

    // 0x142025336: mov r15, qword ptr [rbp - 0x78]
    r15 = v3643;

    // 0x14202533a: imul rax, r15
    rax = v5112;

    // 0x142025347: mov r11, rdx
    r11 = v5081;

    // 0x1420253fd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3331;

    // 0x142025414: mov rax, qword ptr [rbp - 0x30]
    rax = v3393;

    // 0x142025429: mov r12, qword ptr [rbp - 0x18]
    r12 = v3466;

    // 0x142025439: or rdx, rax
    rdx = v5444;

    // 0x14202545a: or rdx, rax
    rdx = v5525;

    // 0x14202545d: mov rdi, rdx
    rdi = v5532;

    // 0x142025467: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3046;

    // 0x14202546e: shr rdx, 2
    rdx = t2;

    // 0x142025472: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2844;

    // 0x142025486: imul edx, eax
    rdx = t3;

    // 0x142025489: mov r9, rsi
    r9 = v5402;

    // 0x14202548f: mov rax, rdx
    rax = v5581;

    // 0x142025496: add edx, esi
    rdx = t3;

    // 0x142025498: mov esi, edx
    rsi = t3;

    // 0x14202549a: sub edx, ecx
    rdx = t3;

    // 0x1420254a3: imul rcx, r15
    rcx = v5626;

    // 0x1420254b1: mov r15, r9
    r15 = v5585;

    // 0x1420254cb: mov ecx, eax
    rcx = t3;

    // 0x1420254cd: mov rbx, rax
    rbx = v5589;

    // 0x1420254d4: and ecx, edi
    rcx = t4;

    // 0x1420254dc: and esi, edi
    rsi = t5;

    // 0x1420254e4: mov ecx, edx
    rcx = t3;

    // 0x1420254e6: and ecx, 0xd037
    rcx = t6;

    // 0x1420254ec: add ecx, ecx
    rcx = t7;

    // 0x1420254ee: neg ecx
    rcx = t8;

    // 0x1420254f0: lea r11d, [rdx + rcx]
    r11 = t9;

    // 0x1420254f4: add r11d, 0x2d037
    r11 = t10;

    // 0x1420254fb: lea ecx, [rdx + 0x2d037]
    rcx = t11;

    // 0x142025501: and edx, r8d
    rdx = t12;

    // 0x142025504: and ecx, r8d
    rcx = t13;

    // 0x142025513: mov edi, ebx
    rdi = t3;

    // 0x142025515: shr edi, 0x12
    rdi = t14;

    // 0x142025518: mov r9, rdi
    r9 = v5800;

    // 0x14202552b: shr ebx, 0x11
    rbx = t15;

    // 0x14202553f: mov ebx, r9d
    rbx = t14;

    // 0x142025542: adc bx, ax
    rbx = t16;

    // 0x142025545: sub ebx, edi
    rbx = t17;

    // 0x142025547: mov eax, edx
    rax = t12;

    // 0x142025549: shr eax, 0x11
    rax = t18;

    // 0x14202554c: lea eax, [rax + rbx*2]
    rax = t19;

    // 0x14202554f: and eax, 0xf27
    rax = t20;

    // 0x142025554: and r11d, r8d
    r11 = t21;

    // 0x142025561: adc ax, 0
    rax = t22;

    // 0x142025567: adc bx, 0
    rbx = t23;

    // 0x14202556b: sub ebx, eax
    rbx = t24;

    // 0x14202556d: shl ebx, 0x12
    rbx = t25;

    // 0x1420255a7: mov rdi, rcx
    rdi = v6041;

    // 0x1420255be: mov r13, r10
    r13 = v5561;

    // 0x1420255d5: mov r10, qword ptr [rbp - 0x30]
    r10 = v3393;

    // 0x1420255f3: or rcx, rdx
    rcx = v6095;

    // 0x1420255fb: mov r14, qword ptr [rbp - 0x10]
    r14 = v3540;

    // 0x14202561f: mov rdx, r11
    rdx = v6174;

    // 0x142025622: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2831;

    // 0x142025636: add rdx, rcx
    rdx = v6194;

    // 0x142025639: sub rdx, rax
    rdx = v6211;

    // 0x14202564d: sub r11, rax
    r11 = v6248;

    // 0x142025653: add r15, rax
    r15 = v6264;

    // 0x142025656: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2928;

    // 0x142025661: sub r11, rdx
    r11 = v6256;

    // 0x142025664: add r15, rdx
    r15 = v6272;

    // 0x14202566f: mov rdi, r10
    rdi = v6089;

    // 0x142025680: mov rax, rdi
    rax = v6308;

    // 0x142025686: mov rcx, rax
    rcx = v6319;

    // 0x142025689: add r15, r11
    r15 = v6294;

    // 0x1420256b1: mov r15, r10
    r15 = v6089;

    // 0x1420256c3: mov r11, rax
    r11 = v6387;

    // 0x1420256c6: add r11, rcx
    r11 = v6324;

    // 0x1420256d5: lea rax, [r11 + rdi]
    rax = v6418;

    // 0x1420256dc: add rdi, rdi
    rdi = v6422;

    // 0x1420256df: mov rcx, rax
    rcx = v6420;

    // 0x1420256e2: sub rax, rdi
    rax = v6420;

    // 0x1420256e8: mov r10, r11
    r10 = v6402;

    // 0x1420256fc: mov rdi, r11
    rdi = v6402;

    // 0x14202570f: mov rdx, r11
    rdx = v6402;

    // 0x142025781: sub rax, rcx
    rax = v6651;

    // 0x142025791: add rcx, r10
    rcx = v6585;

    // 0x142025798: add rdx, rcx
    rdx = v6677;

    // 0x1420257b6: or rcx, r12
    rcx = v6710;

    // 0x1420257be: mov rax, r14
    rax = v6151;

    // 0x1420257cd: or rcx, rax
    rcx = v6783;

    // 0x1420257d7: mov rax, qword ptr [rbp - 0x120]
    rax = v5585;

    // 0x1420257e1: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3132;

    // 0x1420257eb: mov r15, qword ptr [rbp - 0x68]
    r15 = v3074;

    // 0x1420257f3: mov rsi, rax
    rsi = v6808;

    // 0x1420257f6: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3797;

    // 0x142025801: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4149;

    // 0x14202580c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4931;

    // 0x142025843: mov r9, r15
    r9 = v6821;

    // 0x142025864: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3188;

    // 0x142025885: mov r12, qword ptr [rbp - 0x20]
    r12 = v5589;

    // 0x142025889: add eax, r12d
    rax = t3;

    // 0x14202588c: sub eax, r11d
    rax = t3;

    // 0x142025896: mov r11, r8
    r11 = v6831;

    // 0x1420258a8: sub eax, edi
    rax = t3;

    // 0x1420258b0: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4931;

    // 0x1420258c1: sub eax, ecx
    rax = t3;

    // 0x1420258ce: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4400;

    // 0x1420258d5: lea edi, [rax + rcx]
    rdi = t3;

    // 0x1420258d8: sub edi, edx
    rdi = t3;

    // 0x1420258e0: sub eax, edx
    rax = t3;

    // 0x1420258e2: mov edx, eax
    rdx = t3;

    // 0x1420258ef: sub edi, eax
    rdi = t3;

    // 0x1420258f1: mov r8, rdi
    r8 = v7242;

    // 0x1420258fa: mov rdx, rax
    rdx = v7254;

    // 0x142025901: mov rcx, r13
    rcx = v6812;

    // 0x14202590d: mov rdi, rcx
    rdi = v7272;

    // 0x14202591b: mov r10, rdx
    r10 = v7261;

    // 0x142025943: mov rdx, r9
    rdx = v6920;

    // 0x142025993: shr r12d, 0x1c
    r12 = t26;

    // 0x1420259a0: sub r12b, al
    r12 = t27;

    // 0x1420259a3: add r12b, r10b
    r12 = t27;

    // 0x1420259a6: sub r12b, cl
    r12 = t27;

    // 0x1420259a9: sub r12b, dil
    r12 = t27;

    // 0x1420259ac: mov r11, r12
    r11 = v7620;

    // 0x1420259b4: mov r12, r8
    r12 = v7250;

    // 0x1420259b7: mov eax, r12d
    rax = t3;

    // 0x1420259ba: and eax, ecx
    rax = t28;

    // 0x1420259bc: add eax, eax
    rax = t29;

    // 0x1420259c3: add ecx, r8d
    rcx = t30;

    // 0x1420259cd: mov ebx, ecx
    rbx = t30;

    // 0x1420259cf: sub ecx, eax
    rcx = t31;

    // 0x1420259e1: sub r11b, sil
    r11 = t27;

    // 0x1420259e6: sub r11b, dl
    r11 = t27;

    // 0x1420259e9: mov eax, r11d
    rax = t32;

    // 0x1420259ec: and al, 0xd
    rax = t33;

    // 0x1420259ee: add al, al
    rax = t34;

    // 0x1420259f0: sub r11b, al
    r11 = t35;

    // 0x1420259fe: imul rax, qword ptr [rbp - 0x78]
    rax = v7758;

    // 0x142025a17: mov r8, qword ptr [rbp - 0x118]
    r8 = v6900;

    // 0x142025a2b: mov r14, qword ptr [rbp - 0x200]
    r14 = v6955;

    // 0x142025a40: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7038;

    // 0x142025a54: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7099;

    // 0x142025a61: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7152;

    // 0x142025a74: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7207;

    // 0x142025a78: and ecx, eax
    rcx = t36;

    // 0x142025a7e: mov ecx, r12d
    rcx = t3;

    // 0x142025a81: and ecx, eax
    rcx = t37;

    // 0x142025a89: add r11b, 0xe
    r11 = t38;

    // 0x142025a91: and ebx, eax
    rbx = t39;

    // 0x142025a99: mov rax, qword ptr [rbp - 0x50]
    rax = v3857;

    // 0x142025aa7: mov r12, qword ptr [rbp - 0x40]
    r12 = v5217;

    // 0x142025b07: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3839;

    // 0x142025b2d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5800;

    // 0x142025b34: add r9d, r12d
    r9 = t14;

    // 0x142025b37: add r9d, r11d
    r9 = t14;

    // 0x142025b3d: add r9d, eax
    r9 = t14;

    // 0x142025b40: sub r9d, esi
    r9 = t14;

    // 0x142025b46: add r9d, edi
    r9 = t14;

    // 0x142025b49: sub r9d, ecx
    r9 = t14;

    // 0x142025b68: mov r8, qword ptr [rbp - 0x210]
    r8 = v4748;

    // 0x142025b72: add r8d, r9d
    r8 = t14;

    // 0x142025b77: mov r12, qword ptr [rbp - 0x10]
    r12 = v7837;

    // 0x142025b83: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5237;

    // 0x142025ba9: sub r8d, edi
    r8 = t14;

    // 0x142025baf: sub r8d, edx
    r8 = t14;

    // 0x142025bb5: mov r14, qword ptr [rbp - 0x28]
    r14 = v7866;

    // 0x142025bcb: add r8d, edx
    r8 = t14;

    // 0x142025bd3: mov rdx, r14
    rdx = v8458;

    // 0x142025bdd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8014;

    // 0x142025c2a: sub r8d, esi
    r8 = t14;

    // 0x142025c2d: sub r8d, eax
    r8 = t14;

    // 0x142025c3a: mov r12d, dword ptr [rbp - 0xd0]
    r12 = t40;

    // 0x142025c4e: add r8d, eax
    r8 = t14;

    // 0x142025c60: mov rax, qword ptr [rbp - 0x50]
    rax = v8510;

    // 0x142025c69: mov rcx, rdx
    rcx = v8502;

    // 0x142025cad: sub r8d, edi
    r8 = t14;

    // 0x142025cb0: sub r8d, eax
    r8 = t14;

    // 0x142025cb3: mov r11, qword ptr [rbp - 0x38]
    r11 = v7943;

    // 0x142025cb7: mov r9d, dword ptr [rbp - 0x54]
    r9 = t41;

    // 0x142025cbe: adc r8w, 0
    r8 = t42;

    // 0x142025ccc: mov r12, qword ptr [rbp - 0x40]
    r12 = v8061;

    // 0x142025cea: mov r10, qword ptr [rbp - 0x18]
    r10 = v7898;

    // 0x142025d2e: sub r8d, esi
    r8 = t43;

    // 0x142025d31: mov r10d, dword ptr [rbp - 0x120]
    r10 = t37;

    // 0x142025d3b: sbb r8w, bx
    r8 = t44;

    // 0x142025d3f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8292;

    // 0x142025d46: add r9d, dword ptr [rbp - 0x68]
    r9 = t14;

    // 0x142025d4a: sub r9d, edi
    r9 = t14;

    // 0x142025d4d: sub r9d, r13d
    r9 = t14;

    // 0x142025d50: add r9d, ecx
    r9 = t14;

    // 0x142025d53: sub r9d, r14d
    r9 = t14;

    // 0x142025d56: sub r9d, edx
    r9 = t14;

    // 0x142025d59: add r9d, dword ptr [rbp - 0x10]
    r9 = t14;

    // 0x142025d5d: sub r9d, r15d
    r9 = t14;

    // 0x142025d60: sub r9d, eax
    r9 = t14;

    // 0x142025d63: sub r9d, esi
    r9 = t14;

    // 0x142025d66: sub r9d, ebx
    r9 = t14;

    // 0x142025d69: shr r11d, 0x11
    r11 = t45;

    // 0x142025d6d: lea eax, [r11 + r9*2]
    rax = t46;

    // 0x142025d77: sub r8d, eax
    r8 = t47;

    // 0x142025d7a: mov r14d, r10d
    r14 = t37;

    // 0x142025d7d: mov eax, r10d
    rax = t37;

    // 0x142025d80: shr eax, 0x11
    rax = t48;

    // 0x142025d83: lea esi, [rax + r8*2]
    rsi = t49;

    // 0x142025d8c: mov ecx, esi
    rcx = t49;

    // 0x142025d8e: and ecx, eax
    rcx = t50;

    // 0x142025d90: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7678;

    // 0x142025d9c: and edx, edi
    rdx = t51;

    // 0x142025d9e: mov ebx, dword ptr [rbp - 0x8c]
    rbx = t39;

    // 0x142025da6: mov rdi, rdx
    rdi = v9226;

    // 0x142025da9: adc cx, 0
    rcx = t52;

    // 0x142025db0: mov edx, r8d
    rdx = t47;

    // 0x142025db3: adc dx, 0
    rdx = t53;

    // 0x142025db7: sub edx, ecx
    rdx = t54;

    // 0x142025db9: shl edx, 0x12
    rdx = t55;

    // 0x142025dbc: add edi, edx
    rdi = t56;

    // 0x142025dbe: add edi, 0xde1c0000
    rdi = t57;

    // 0x142025dc4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7978;

    // 0x142025dc8: shr edi, cl
    rdi = t58;

    // 0x142025dca: mov rdx, qword ptr [rbp - 0x208]
    rdx = v7250;

    // 0x142025dd1: lea ecx, [rdi + rdx]
    rcx = t59;

    // 0x142025dd4: and edx, edi
    rdx = t60;

    // 0x142025dd6: add edx, edx
    rdx = t61;

    // 0x142025dd8: mov ebx, ecx
    rbx = t59;

    // 0x142025dda: sub ecx, edx
    rcx = t62;

    // 0x142025ddc: mov edx, edi
    rdx = t58;

    // 0x142025dde: shr edi, 0x11
    rdi = t63;

    // 0x142025de1: and edi, esi
    rdi = t64;

    // 0x142025de9: and ebx, r11d
    rbx = t65;

    // 0x142025df2: and r10d, ecx
    r10 = t66;

    // 0x142025dfb: add r9d, ecx
    r9 = t67;

    // 0x142025dfe: mov esi, ecx
    rsi = t62;

    // 0x142025e00: and esi, r11d
    rsi = t68;

    // 0x142025e03: add r10d, r10d
    r10 = t69;

    // 0x142025e06: and r9d, r11d
    r9 = t70;

    // 0x142025e09: neg r10d
    r10 = t71;

    // 0x142025e0c: shr edx, 0x12
    rdx = t72;

    // 0x142025e11: adc di, 0
    rdi = t73;

    // 0x142025e18: lea ecx, [rcx + r10 + 0x29f56]
    rcx = t74;

    // 0x142025e20: adc dx, r8w
    rdx = t75;

    // 0x142025e24: sub edx, edi
    rdx = t76;

    // 0x142025e26: mov edi, esi
    rdi = t68;

    // 0x142025e28: shr edi, 0x11
    rdi = t77;

    // 0x142025e2b: lea edi, [rdi + rdx*2]
    rdi = t78;

    // 0x142025e2e: and edi, eax
    rdi = t79;

    // 0x142025e30: and ecx, r11d
    rcx = t80;

    // 0x142025e36: adc di, 0
    rdi = t81;

    // 0x142025e3d: adc dx, 0
    rdx = t82;

    // 0x142025e41: sub edx, edi
    rdx = t83;

    // 0x142025e43: add edx, 0x3787
    rdx = t84;

    // 0x142025e49: mov ebx, edx
    rbx = t84;

    // 0x142025e4b: shl ebx, 0x12
    rbx = t85;

    // 0x142025e4e: or ebx, ecx
    rbx = t86;

    // 0x142025e55: mov r8d, ebx
    r8 = t86;

    // 0x142025e58: and r8d, eax
    r8 = t87;

    // 0x142025e60: and ebx, ecx
    rbx = t88;

    // 0x142025e62: shr r8d, 0xe
    r8 = t89;

    // 0x142025e66: imul esi, r8d, 0x3737
    rsi = t90;

    // 0x142025e6d: mov r11d, esi
    r11 = t90;

    // 0x142025e70: shl r11d, 0xe
    r11 = t91;

    // 0x142025e74: imul edi, ebx, 0x1762
    rdi = t92;

    // 0x142025e7a: mov ecx, edi
    rcx = t92;

    // 0x142025e7c: shl ecx, 0xe
    rcx = t93;

    // 0x142025e7f: imul r10d, ebx, 0x3737
    r10 = t94;

    // 0x142025e86: add ecx, r10d
    rcx = t95;

    // 0x142025e89: mov r9d, ecx
    r9 = t95;

    // 0x142025e8c: add ecx, r11d
    rcx = t96;

    // 0x142025e8f: shr edx, 0xa
    rdx = t97;

    // 0x142025e92: and edx, 0xf
    rdx = t98;

    // 0x142025e95: imul edx, edx, 0x3737
    rdx = t99;

    // 0x142025e9b: imul ebx, ebx, 0x3ffa
    rbx = t100;

    // 0x142025ea1: add ebx, edx
    rbx = t101;

    // 0x142025ea3: imul edx, r8d, 0x1762
    rdx = t102;

    // 0x142025eaa: add ebx, edx
    rbx = t103;

    // 0x142025eac: shr esi, 0xe
    rsi = t104;

    // 0x142025eaf: add esi, ebx
    rsi = t105;

    // 0x142025eb1: shr edi, 0xe
    rdi = t106;

    // 0x142025eb4: add edi, esi
    rdi = t107;

    // 0x142025ebb: and r9d, edx
    r9 = t108;

    // 0x142025ebe: mov r14d, ecx
    r14 = t96;

    // 0x142025ec1: and r14d, edx
    r14 = t109;

    // 0x142025ec4: mov r15d, ecx
    r15 = t96;

    // 0x142025ecc: and r15d, esi
    r15 = t110;

    // 0x142025ed5: lea r11d, [rcx + r8]
    r11 = t111;

    // 0x142025ed9: mov edx, r11d
    rdx = t111;

    // 0x142025edc: and edx, esi
    rdx = t112;

    // 0x142025ede: mov ebx, edx
    rbx = t112;

    // 0x142025ee0: shr ebx, 0xc
    rbx = t113;

    // 0x142025ee3: mov esi, r14d
    rsi = t109;

    // 0x142025ee6: shr esi, 0x12
    rsi = t114;

    // 0x142025eef: seta r12b
    r12 = t115;

    // 0x142025ef3: add r12d, edi
    r12 = t116;

    // 0x142025efb: seta dil
    rdi = t117;

    // 0x142025eff: add edi, r12d
    rdi = t118;

    // 0x142025f02: shl edi, 0xa
    rdi = t119;

    // 0x142025f08: adc si, 0
    rsi = t120;

    // 0x142025f0c: add esi, edi
    rsi = t121;

    // 0x142025f13: lea r14d, [rsi + rdi]
    r14 = t122;

    // 0x142025f17: mov r9d, r14d
    r9 = t122;

    // 0x142025f1a: shl r14d, 6
    r14 = t123;

    // 0x142025f1e: add ecx, ebx
    rcx = t124;

    // 0x142025f20: or ebx, r14d
    rbx = t125;

    // 0x142025f23: and ebx, r11d
    rbx = t126;

    // 0x142025f2c: and r9d, r15d
    r9 = t127;

    // 0x142025f2f: mov r10d, edx
    r10 = t112;

    // 0x142025f32: shr r10d, 0x11
    r10 = t128;

    // 0x142025f36: lea r11d, [r10 + rsi*2]
    r11 = t129;

    // 0x142025f3a: add r11d, 0x1b4e
    r11 = t130;

    // 0x142025f41: mov r10d, r9d
    r10 = t127;

    // 0x142025f44: shr r9d, 0xb
    r9 = t131;

    // 0x142025f48: and r9d, r11d
    r9 = t132;

    // 0x142025f4b: add ecx, r8d
    rcx = t133;

    // 0x142025f4e: add ecx, r14d
    rcx = t134;

    // 0x142025f51: add ebx, ebx
    rbx = t135;

    // 0x142025f53: mov r8d, ecx
    r8 = t134;

    // 0x142025f56: sub ecx, ebx
    rcx = t136;

    // 0x142025f58: shr r10d, 0xc
    r10 = t137;

    // 0x142025f62: and r8d, r11d
    r8 = t138;

    // 0x142025f65: mov ebx, ecx
    rbx = t136;

    // 0x142025f67: and ebx, r11d
    rbx = t139;

    // 0x142025f73: adc r9w, 0
    r9 = t140;

    // 0x142025f78: mov r11, qword ptr [rbp - 0x228]
    r11 = v3372;

    // 0x142025f7f: mov r14, qword ptr [rbp - 0x220]
    r14 = v3403;

    // 0x142025f86: mov r13, qword ptr [rbp - 0x30]
    r13 = v3393;

    // 0x142025f91: adc r10w, si
    r10 = t141;

    // 0x142025f95: sub r10d, r9d
    r10 = t142;

    // 0x142025f98: mov esi, ecx
    rsi = t136;

    // 0x142025f9a: shl esi, 7
    rsi = t143;

    // 0x142025f9d: lea edx, [r10 + rsi]
    rdx = t144;

    // 0x142025fa1: add r10d, edi
    r10 = t145;

    // 0x142025fa4: and r10d, esi
    r10 = t146;

    // 0x142025fa7: add r10d, r10d
    r10 = t147;

    // 0x142025faa: sub edx, r10d
    rdx = t148;

    // 0x142025fad: mov esi, edx
    rsi = t148;

    // 0x142025faf: add esi, edi
    rsi = t149;

    // 0x142025fb1: shr esi, 9
    rsi = t150;

    // 0x142025fb4: and esi, 0x1f
    rsi = t151;

    // 0x142025fb7: mov edi, esi
    rdi = t151;

    // 0x142025fb9: and edi, ecx
    rdi = t152;

    // 0x142025fbb: add esi, ecx
    rsi = t153;

    // 0x142025fbd: add edi, edi
    rdi = t154;

    // 0x142025fbf: mov ecx, esi
    rcx = t153;

    // 0x142025fc1: sub esi, edi
    rsi = t155;

    // 0x142025fc3: and ecx, r12d
    rcx = t156;

    // 0x142025fc8: adc dx, 0xda7
    rdx = t157;

    // 0x142025fcd: and esi, r12d
    rsi = t158;

    // 0x142025fd2: sbb dx, 0
    rdx = t159;

    // 0x142025fd6: mov ecx, edx
    rcx = t160;

    // 0x142025fd8: shl ecx, 0x12
    rcx = t161;

    // 0x142025fdb: or ecx, esi
    rcx = t162;

    // 0x142025fdd: and eax, ecx
    rax = t163;

    // 0x142025fdf: and ecx, r15d
    rcx = t164;

    // 0x142025fe2: imul esi, ecx, 0x2c5
    rsi = t165;

    // 0x142025fe8: shl ecx, 8
    rcx = t166;

    // 0x142025feb: lea r8d, [rcx + rcx*2]
    r8 = t167;

    // 0x142025fef: mov r9d, r8d
    r9 = t167;

    // 0x142025ff2: shl r9d, 0xe
    r9 = t168;

    // 0x142025ff6: shr eax, 0xe
    rax = t169;

    // 0x142025ff9: imul edi, eax, 0x2c5
    rdi = t170;

    // 0x142025fff: mov ecx, edi
    rcx = t170;

    // 0x142026001: shl ecx, 0xe
    rcx = t171;

    // 0x142026004: add ecx, esi
    rcx = t172;

    // 0x142026006: mov ebx, ecx
    rbx = t172;

    // 0x142026008: add ecx, r9d
    rcx = t173;

    // 0x14202600b: lea eax, [rax + rax*2]
    rax = t174;

    // 0x14202600e: shl eax, 8
    rax = t175;

    // 0x142026011: shr edx, 0xa
    rdx = t176;

    // 0x142026014: and edx, 0xf
    rdx = t177;

    // 0x142026017: imul edx, edx, 0x2c5
    rdx = t178;

    // 0x14202601d: add edx, eax
    rdx = t179;

    // 0x14202601f: shr r8d, 0xe
    r8 = t180;

    // 0x142026023: add r8d, edx
    r8 = t181;

    // 0x142026026: shr edi, 0xe
    rdi = t182;

    // 0x142026029: add edi, r8d
    rdi = t183;

    // 0x142026031: and ebx, eax
    rbx = t184;

    // 0x142026033: mov edx, ecx
    rdx = t173;

    // 0x142026035: and edx, eax
    rdx = t185;

    // 0x14202603d: add ecx, r8d
    rcx = t186;

    // 0x142026040: mov r9d, ecx
    r9 = t186;

    // 0x142026043: and r9d, r12d
    r9 = t187;

    // 0x142026046: mov eax, ecx
    rax = t186;

    // 0x142026048: shl eax, 0xd
    rax = t188;

    // 0x14202604b: mov r10d, edx
    r10 = t185;

    // 0x14202604e: shr r10d, 0x12
    r10 = t189;

    // 0x142026057: seta r11b
    r11 = t190;

    // 0x14202605b: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3600;

    // 0x142026062: mov r14, qword ptr [rbp - 0x138]
    r14 = v3628;

    // 0x142026074: add r11d, edi
    r11 = t191;

    // 0x14202607b: seta sil
    rsi = t192;

    // 0x14202607f: add esi, r11d
    rsi = t193;

    // 0x142026082: shl esi, 0xa
    rsi = t194;

    // 0x142026088: adc r10w, 0
    r10 = t195;

    // 0x14202608d: lea r11d, [r10 + rsi]
    r11 = t196;

    // 0x142026091: add r11d, 0x11ab
    r11 = t197;

    // 0x142026098: mov edx, r11d
    rdx = t197;

    // 0x14202609b: and edx, 0x3ffe
    rdx = t198;

    // 0x1420260a1: shr edx, 1
    rdx = t199;

    // 0x1420260a3: mov ebx, edx
    rbx = t199;

    // 0x1420260a5: and bl, 1
    rbx = t200;

    // 0x1420260a8: add bl, bl
    rbx = t201;

    // 0x1420260aa: lea esi, [rdx + 1]
    rsi = t202;

    // 0x1420260ad: mov edi, esi
    rdi = t202;

    // 0x1420260af: sub sil, bl
    rsi = t203;

    // 0x1420260b2: lea r15d, [rdx + rax]
    r15 = t204;

    // 0x1420260b6: mov r8d, r15d
    r8 = t204;

    // 0x1420260b9: and r8d, r12d
    r8 = t205;

    // 0x1420260bc: mov r13, r8
    r13 = v10676;

    // 0x1420260bf: and dil, 0x1f
    rdi = t206;

    // 0x1420260c3: mov ebx, edx
    rbx = t199;

    // 0x1420260c5: shr bl, 5
    rbx = t207;

    // 0x1420260cc: adc bl, 0
    rbx = t208;

    // 0x1420260cf: and sil, 0x1f
    rsi = t209;

    // 0x1420260d6: sbb bl, 0
    rbx = t210;

    // 0x1420260d9: shl bl, 5
    rbx = t211;

    // 0x1420260dc: or bl, sil
    rbx = t212;

    // 0x1420260ef: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2844;

    // 0x1420260f9: mov r9, qword ptr [rbp - 0x218]
    r9 = v6229;

    // 0x142026100: mov rsi, r9
    rsi = v10769;

    // 0x142026113: mov r8, qword ptr [rbp - 0x78]
    r8 = v3643;

    // 0x142026117: imul rdi, r8
    rdi = v10783;

    // 0x14202611b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2831;

    // 0x14202612c: add eax, edx
    rax = t213;

    // 0x14202612e: inc eax
    rax = t214;

    // 0x142026130: mov esi, eax
    rsi = t214;

    // 0x142026132: and esi, r12d
    rsi = t215;

    // 0x142026135: and r15d, 1
    r15 = t216;

    // 0x142026139: add r15d, r15d
    r15 = t217;

    // 0x142026143: sub eax, r15d
    rax = t218;

    // 0x142026152: seta dil
    rdi = t219;

    // 0x142026156: shr ecx, 5
    rcx = t220;

    // 0x142026159: and ecx, 0x1fff
    rcx = t221;

    // 0x14202615f: shl r11d, 0xd
    r11 = t222;

    // 0x142026163: or r11d, ecx
    r11 = t223;

    // 0x142026166: mov ecx, r11d
    rcx = t223;

    // 0x142026169: add ecx, edi
    rcx = t224;

    // 0x142026174: adc r11w, di
    r11 = t225;

    // 0x142026178: and eax, r12d
    rax = t226;

    // 0x14202617d: sbb r11w, 0
    r11 = t227;

    // 0x142026182: mov rcx, qword ptr [rbp - 0x240]
    rcx = v4104;

    // 0x142026189: mov rsi, qword ptr [rbp - 0x230]
    rsi = v4169;

    // 0x142026198: shl r11d, 0x12
    r11 = t228;

    // 0x14202619c: or r11d, eax
    r11 = t229;

    // 0x1420261b0: mov rcx, r9
    rcx = v10769;

    // 0x1420261c3: imul rax, r8
    rax = v11068;

    // 0x1420261de: mov r10, qword ptr [rbp - 0x30]
    r10 = v3393;

    // 0x1420261e2: mov rdi, r10
    rdi = v11109;

    // 0x1420261e5: xor rdi, rax
    rdi = v11107;

    // 0x1420261ec: mov rcx, rdi
    rcx = v11120;

    // 0x1420261f3: mov r8, rdi
    r8 = v11120;

    // 0x142026200: mov r11, r8
    r11 = v11149;

    // 0x14202620d: mov r9, r10
    r9 = v11109;

    // 0x142026210: xor r9, r8
    r9 = v11158;

    // 0x142026217: mov rcx, r9
    rcx = v11169;

    // 0x14202621e: mov rdi, r9
    rdi = v11169;

    // 0x14202623d: mov r8, r10
    r8 = v11109;

    // 0x142026240: mov rdx, r10
    rdx = v11109;

    // 0x142026243: xor r8, rax
    r8 = v11213;

    // 0x14202624a: mov rcx, r8
    rcx = v11226;

    // 0x142026251: mov r9, r8
    r9 = v11226;

    // 0x1420262ac: xor r10, r9
    r10 = v11354;

    // 0x1420262b3: mov rcx, r10
    rcx = v11363;

    // 0x1420262ba: mov r11, r10
    r11 = v11363;

    // 0x1420262c4: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3755;

    // 0x1420262cb: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3933;

    // 0x14202630c: mov r9, rdx
    r9 = v11217;

    // 0x14202630f: xor r9, r8
    r9 = v11466;

    // 0x142026316: mov rcx, r9
    rcx = v11477;

    // 0x14202631d: mov r10, r9
    r10 = v11477;

    // 0x14202634f: mov r10, rdi
    r10 = v11561;

    // 0x14202635c: mov r12, qword ptr [rbp - 0x108]
    r12 = v3005;

    // 0x142026363: mov r9, r12
    r9 = v11567;

    // 0x142026366: xor r9, r8
    r9 = t230;

    // 0x142026369: imul r9, r8
    r9 = t231;

    // 0x14202636d: mov rcx, r9
    rcx = v11578;

    // 0x142026370: shr rcx, 0x3c
    rcx = t232;

    // 0x142026374: mov rdi, r9
    rdi = v11578;

    // 0x142026377: shr rdi, 0x20
    rdi = t233;

    // 0x14202637b: shr rdi, cl
    rdi = t234;

    // 0x142026385: xor rdi, r9
    rdi = t235;

    // 0x142026388: imul rdi, r8
    rdi = t236;

    // 0x142026396: mov r9, r12
    r9 = v11567;

    // 0x142026399: xor r9, r8
    r9 = t237;

    // 0x14202639c: imul r9, r8
    r9 = t238;

    // 0x1420263a0: mov rcx, r9
    rcx = v11647;

    // 0x1420263a3: shr rcx, 0x3c
    rcx = t239;

    // 0x1420263a7: mov rsi, r9
    rsi = v11647;

    // 0x1420263aa: shr rsi, 0x20
    rsi = t240;

    // 0x1420263ae: shr rsi, cl
    rsi = t241;

    // 0x1420263b1: xor rsi, r9
    rsi = t242;

    // 0x1420263b4: imul rsi, r8
    rsi = t243;

    // 0x1420263b8: xor rdi, rsi
    rdi = t244;

    // 0x1420263c5: xor rcx, rdi
    rcx = t245;

    // 0x1420263c8: mov rbx, rcx
    rbx = v11696;

    // 0x1420263dc: mov r8, r12
    r8 = v11567;

    // 0x1420263df: xor r8, rdi
    r8 = t246;

    // 0x1420263e2: imul r8, rdi
    r8 = t247;

    // 0x1420263e6: mov rcx, r8
    rcx = v11727;

    // 0x1420263e9: shr rcx, 0x3c
    rcx = t248;

    // 0x1420263ed: mov r9, r8
    r9 = v11727;

    // 0x1420263f0: shr r9, 0x20
    r9 = t249;

    // 0x1420263f4: shr r9, cl
    r9 = t250;

    // 0x1420263f7: xor r9, r8
    r9 = t251;

    // 0x1420263fa: imul r9, rdi
    r9 = t252;

    // 0x1420263fe: xor r9, rsi
    r9 = t253;

    // 0x14202640b: xor r15, r9
    r15 = t254;

    // 0x142026419: mov rcx, r14
    rcx = v10760;

    // 0x142026426: mov r13, r14
    r13 = v10760;

    // 0x142026429: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6041;

    // 0x142026441: sub rdi, rax
    rdi = v11837;

    // 0x142026448: mov rcx, rbx
    rcx = v11703;

    // 0x14202644b: or rcx, r15
    rcx = t255;

    // 0x14202644e: sete bl
    rbx = t256;

    // 0x14202645b: mov r9, r12
    r9 = v11567;

    // 0x14202645e: xor r9, r8
    r9 = t257;

    // 0x142026461: imul r9, r8
    r9 = t258;

    // 0x142026465: mov rcx, r9
    rcx = v11873;

    // 0x142026468: shr rcx, 0x3c
    rcx = t259;

    // 0x14202646c: mov r10, r9
    r10 = v11873;

    // 0x14202646f: shr r10, 0x20
    r10 = t260;

    // 0x142026473: shr r10, cl
    r10 = t261;

    // 0x142026476: xor r10, r9
    r10 = t262;

    // 0x142026479: imul r10, r8
    r10 = t263;

    // 0x142026480: xor r10, rsi
    r10 = t264;

    // 0x14202648f: xor r8, r10
    r8 = t265;

    // 0x142026499: sete cl
    rcx = t266;

    // 0x14202649c: mov rdx, rcx
    rdx = v11954;

    // 0x1420264a9: mov r9, r12
    r9 = v11567;

    // 0x1420264ac: xor r9, r8
    r9 = t267;

    // 0x1420264af: imul r9, r8
    r9 = t268;

    // 0x1420264b3: mov rcx, r9
    rcx = v11969;

    // 0x1420264b6: shr rcx, 0x3c
    rcx = t269;

    // 0x1420264ba: mov r10, r9
    r10 = v11969;

    // 0x1420264bd: shr r10, 0x20
    r10 = t270;

    // 0x1420264c1: shr r10, cl
    r10 = t271;

    // 0x1420264ce: xor r10, r9
    r10 = t272;

    // 0x1420264d1: imul r10, r8
    r10 = t273;

    // 0x1420264d5: xor r10, rsi
    r10 = t274;

    // 0x1420264d8: add rdi, rax
    rdi = v11794;

    // 0x1420264db: sub r10, rdi
    r10 = v12029;

    // 0x1420264e8: add rax, r10
    rax = t275;

    // 0x1420264ef: add rax, rdi
    rax = v12036;

    // 0x1420264fc: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4149;

    // 0x142026503: mov r8, r15
    r8 = v12076;

    // 0x142026506: xor r8, rsi
    r8 = v12074;

    // 0x14202650d: mov rcx, r8
    rcx = v12087;

    // 0x142026514: mov rdi, r8
    rdi = v12087;

    // 0x14202652b: mov r9, r15
    r9 = v12076;

    // 0x14202652e: xor r9, r8
    r9 = v12123;

    // 0x142026535: mov rcx, r9
    rcx = v12134;

    // 0x14202653c: mov r10, r9
    r10 = v12134;

    // 0x142026551: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2928;

    // 0x142026568: sub rsi, rax
    rsi = v12189;

    // 0x14202656b: mov r12, rax
    r12 = v12066;

    // 0x1420265a6: mov r10, r15
    r10 = v12076;

    // 0x1420265a9: xor r10, r9
    r10 = v12262;

    // 0x1420265b0: mov rcx, r10
    rcx = v12273;

    // 0x1420265b7: mov r11, r10
    r11 = v12273;

    // 0x1420265c1: mov rcx, qword ptr [rbp - 0x250]
    rcx = v4877;

    // 0x1420265c8: mov rbx, qword ptr [rbp - 0x248]
    rbx = v4941;

    // 0x1420265d7: mov rbx, qword ptr [rbp - 0x168]
    rbx = v4277;

    // 0x1420265de: mov r13, qword ptr [rbp - 0x160]
    r13 = v4458;

    // 0x142026620: mov r9, r15
    r9 = v12076;

    // 0x142026623: xor r9, r8
    r9 = v12396;

    // 0x14202662a: mov rcx, r9
    rcx = v12407;

    // 0x142026631: mov r10, r9
    r10 = v12407;

    // 0x142026665: mov r10, r8
    r10 = v12491;

    // 0x142026672: mov r9, r15
    r9 = v12076;

    // 0x142026675: xor r9, r8
    r9 = v12495;

    // 0x14202667c: mov rcx, r9
    rcx = v12506;

    // 0x142026683: mov rax, r9
    rax = v12506;

    // 0x142026693: mov rdx, r10
    rdx = v12537;

    // 0x1420266ab: mov r9, rax
    r9 = v12568;

    // 0x1420266ae: mov rax, r12
    rax = v12199;

    // 0x1420266b5: sub r9, r12
    r9 = v12586;

    // 0x1420266b8: sub r9, rsi
    r9 = v12601;

    // 0x1420266c5: mov r15, qword ptr [rbp - 0x180]
    r15 = v2805;

    // 0x1420266cc: mov r11, r15
    r11 = v12619;

    // 0x1420266cf: xor r11, r10
    r11 = t276;

    // 0x1420266d2: imul r11, r10
    r11 = t277;

    // 0x1420266d6: mov rcx, r11
    rcx = v12630;

    // 0x1420266d9: shr rcx, 0x3c
    rcx = t278;

    // 0x1420266dd: mov rdi, r11
    rdi = v12630;

    // 0x1420266e0: shr rdi, 0x20
    rdi = t279;

    // 0x1420266e4: shr rdi, cl
    rdi = t280;

    // 0x1420266f4: xor rdi, r11
    rdi = t281;

    // 0x1420266f7: imul rdi, r10
    rdi = t282;

    // 0x142026705: mov r11, r15
    r11 = v12619;

    // 0x142026708: xor r11, r10
    r11 = t283;

    // 0x14202670b: imul r11, r10
    r11 = t284;

    // 0x14202670f: mov rcx, r11
    rcx = v12691;

    // 0x142026712: shr rcx, 0x3c
    rcx = t285;

    // 0x142026716: mov r9, r11
    r9 = v12691;

    // 0x142026719: shr r9, 0x20
    r9 = t286;

    // 0x14202671d: shr r9, cl
    r9 = t287;

    // 0x142026720: xor r9, r11
    r9 = t288;

    // 0x142026723: imul r9, r10
    r9 = t289;

    // 0x142026727: xor rdi, r9
    rdi = t290;

    // 0x142026734: mov r11, r15
    r11 = v12619;

    // 0x142026737: xor r11, r10
    r11 = t291;

    // 0x14202673a: imul r11, r10
    r11 = t292;

    // 0x14202673e: mov rcx, r11
    rcx = v12749;

    // 0x142026741: shr rcx, 0x3c
    rcx = t293;

    // 0x142026745: mov rbx, r11
    rbx = v12749;

    // 0x142026748: shr rbx, 0x20
    rbx = t294;

    // 0x14202674c: shr rbx, cl
    rbx = t295;

    // 0x142026759: xor rcx, rdi
    rcx = t296;

    // 0x14202675c: xor rbx, r11
    rbx = t297;

    // 0x14202675f: imul rbx, r10
    rbx = t298;

    // 0x142026763: xor rbx, r9
    rbx = t299;

    // 0x142026770: xor rdi, rbx
    rdi = t300;

    // 0x142026773: or rdi, rcx
    rdi = t301;

    // 0x142026780: mov r11, r15
    r11 = v12619;

    // 0x142026783: xor r11, r10
    r11 = t302;

    // 0x142026786: imul r11, r10
    r11 = t303;

    // 0x14202678a: mov rcx, r11
    rcx = v12832;

    // 0x14202678d: shr rcx, 0x3c
    rcx = t304;

    // 0x142026791: mov rbx, r11
    rbx = v12832;

    // 0x142026794: shr rbx, 0x20
    rbx = t305;

    // 0x142026798: shr rbx, cl
    rbx = t306;

    // 0x14202679b: xor rbx, r11
    rbx = t307;

    // 0x14202679e: imul rbx, r10
    rbx = t308;

    // 0x1420267a2: xor rbx, r9
    rbx = t309;

    // 0x1420267af: xor rcx, rbx
    rcx = t310;

    // 0x1420267b6: mov r13, qword ptr [rbp - 0x110]
    r13 = v2896;

    // 0x1420267c0: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2844;

    // 0x1420267ce: add r10, rax
    r10 = v12588;

    // 0x1420267db: sub r11, r10
    r11 = v12915;

    // 0x1420267eb: or rcx, rdi
    rcx = t311;

    // 0x1420267ee: sete dl
    rdx = t312;

    // 0x1420267fb: mov r14, r15
    r14 = v12619;

    // 0x1420267fe: xor r14, rbx
    r14 = t313;

    // 0x142026801: imul r14, rbx
    r14 = t314;

    // 0x142026805: mov rcx, r14
    rcx = v12969;

    // 0x142026808: shr rcx, 0x3c
    rcx = t315;

    // 0x14202680c: mov rax, r14
    rax = v12969;

    // 0x14202680f: shr rax, 0x20
    rax = t316;

    // 0x142026813: shr rax, cl
    rax = t317;

    // 0x142026816: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5356;

    // 0x14202681d: mov rdi, qword ptr [rbp - 0x260]
    rdi = v5420;

    // 0x14202682f: xor rax, r14
    rax = t318;

    // 0x142026832: imul rax, rbx
    rax = t319;

    // 0x142026836: xor rax, r9
    rax = t320;

    // 0x142026840: mov rcx, rax
    rcx = v13036;

    // 0x142026843: sub rcx, qword ptr [rbp - 0x20]
    rcx = v13054;

    // 0x142026847: sub rcx, rsi
    rcx = v13056;

    // 0x14202684a: sub rcx, r8
    rcx = v13064;

    // 0x14202684d: sub rcx, r11
    rcx = v13072;

    // 0x14202685a: add rax, rcx
    rax = t321;

    // 0x14202685d: add r10, qword ptr [rbp - 0x1a8]
    r10 = v2792;

    // 0x142026864: add r10, r11
    r10 = v13098;

    // 0x14202687f: add rcx, rax
    rcx = v13116;

    // 0x142026893: mov rsi, qword ptr [rbp - 0x238]
    rsi = v6402;

    // 0x1420268a4: or rcx, rsi
    rcx = v13184;

    // 0x1420268a7: mov r11, qword ptr [rbp - 0x40]
    r11 = v11607;

    // 0x1420268ab: mov rax, r11
    rax = v13193;

    // 0x1420268ce: add rax, rcx
    rax = v13186;

    // 0x1420268d7: imul rsi, r15
    rsi = t322;

    // 0x1420268e5: imul r9, r15
    r9 = t323;

    // 0x1420268e9: lea rbx, [r8 + r15]
    rbx = t324;

    // 0x142026906: add r10, r8
    r10 = v13221;

    // 0x142026909: add rsi, r8
    rsi = t325;

    // 0x14202690c: add r9, r8
    r9 = t326;

    // 0x14202690f: mov r14, qword ptr [rbp - 0x18]
    r14 = v11819;

    // 0x142026917: add rax, r10
    rax = v13213;

    // 0x14202691a: sub rbx, r10
    rbx = v13246;

    // 0x14202691d: sub rsi, r10
    rsi = v13275;

    // 0x142026920: sub r9, r10
    r9 = v13283;

    // 0x142026923: mov r8, rbx
    r8 = v13305;

    // 0x142026926: mov r13, qword ptr [rbp - 0x48]
    r13 = v12000;

    // 0x14202692e: sub rsi, r8
    rsi = v13313;

    // 0x142026936: sub r9, r8
    r9 = v13321;

    // 0x142026939: add r8, rsi
    r8 = v13345;

    // 0x14202693c: sub r9, rsi
    r9 = v13349;

    // 0x14202693f: add rax, r8
    rax = v13297;

    // 0x142026942: sub rbx, r8
    rbx = v13305;

    // 0x14202694a: add rax, r9
    rax = v13373;

    // 0x14202694d: sub rbx, r9
    rbx = v13381;

    // 0x142026950: or rdx, qword ptr [rbp - 0x10]
    rdx = v12925;

    // 0x14202695c: add rbx, rax
    rbx = v13393;

    // 0x142026980: mov rcx, r11
    rcx = v13193;

    // 0x142026983: mov r15, qword ptr [rbp - 0x188]
    r15 = v2818;

    // 0x14202699c: mov r9, rax
    r9 = v13479;

    // 0x14202699f: sub r9, r15
    r9 = t327;

    // 0x1420269a2: add rsi, r9
    rsi = t328;

    // 0x1420269a5: mov r12d, dword ptr [rbp - 0x98]
    r12 = t224;

    // 0x1420269ac: mov r9d, r12d
    r9 = t224;

    // 0x1420269af: shl r9d, 0x12
    r9 = t329;

    // 0x1420269b3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10683;

    // 0x1420269ba: lea ebx, [r9 + rdx]
    rbx = t330;

    // 0x1420269be: lea r11d, [r9 + rdx]
    r11 = t331;

    // 0x1420269c2: inc r11d
    r11 = t332;

    // 0x1420269c5: mov r10d, r11d
    r10 = t332;

    // 0x1420269c8: sub r10d, dword ptr [rbp - 0x140]
    r10 = t333;

    // 0x1420269eb: imul r8, r15
    r8 = t334;

    // 0x1420269ef: sub rax, rsi
    rax = v13479;

    // 0x1420269f2: add r8, rax
    r8 = v13552;

    // 0x1420269ff: and ebx, r14d
    rbx = t335;

    // 0x142026a02: and r10d, r14d
    r10 = t336;

    // 0x142026a05: mov edx, r12d
    rdx = t224;

    // 0x142026a08: shr edx, 0xa
    rdx = t337;

    // 0x142026a0b: and edx, 0xf
    rdx = t338;

    // 0x142026a0e: and r11d, r14d
    r11 = t339;

    // 0x142026a1a: mov ebx, edx
    rbx = t338;

    // 0x142026a1c: adc ebx, 0
    rbx = t340;

    // 0x142026a22: mov r11d, ebx
    r11 = t340;

    // 0x142026a25: sbb r11d, 0
    r11 = t341;

    // 0x142026a29: mov r14, qword ptr [rbp - 0x178]
    r14 = v5059;

    // 0x142026a30: mov r13, qword ptr [rbp - 0x170]
    r13 = v5122;

    // 0x142026a3c: mov rdi, r11
    rdi = v13652;

    // 0x142026a3f: shl rdi, 0x1c
    rdi = t342;

    // 0x142026a43: or r10, rdi
    r10 = t343;

    // 0x142026a48: seta dl
    rdx = t344;

    // 0x142026a4e: sbb dl, 0
    rdx = t345;

    // 0x142026a51: movzx edx, dl
    rdx = t346;

    // 0x142026a54: shl rdx, 0x38
    rdx = t347;

    // 0x142026a62: and r10, rdi
    r10 = t348;

    // 0x142026a65: or r10, rdx
    r10 = t349;

    // 0x142026a6b: imul r9, r10
    r9 = t350;

    // 0x142026a6f: sub rax, r8
    rax = v13556;

    // 0x142026a72: mov rdx, rax
    rdx = v13751;

    // 0x142026a75: sub rdx, r15
    rdx = t327;

    // 0x142026a78: add rdx, r9
    rdx = t351;

    // 0x142026a85: imul rdi, r15
    rdi = t352;

    // 0x142026a89: add rcx, r15
    rcx = v13471;

    // 0x142026a8c: add rcx, rsi
    rcx = v13783;

    // 0x142026a8f: add rcx, r8
    rcx = v13791;

    // 0x142026a92: mov r9, qword ptr [rbp - 0x78]
    r9 = v12209;

    // 0x142026a9a: sub rax, rdx
    rax = v13751;

    // 0x142026a9d: add rcx, rdx
    rcx = v13799;

    // 0x142026aa0: add rdi, rax
    rdi = v13779;

    // 0x142026aa3: mov r10, qword ptr [rbp - 0x28]
    r10 = v12537;

    // 0x142026aab: sub rax, rdi
    rax = v13813;

    // 0x142026aae: add rcx, rdi
    rcx = v13821;

    // 0x142026ab1: mov r14, qword ptr [rbp - 0x20]
    r14 = v13409;

    // 0x142026ab9: add rcx, rax
    rcx = v13851;

    // 0x142026ade: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3005;

    // 0x142026ae5: imul rsi, rdx
    rsi = t353;

    // 0x142026ae9: sub rdx, rax
    rdx = t354;

    // 0x142026af6: add rdx, rdi
    rdx = t355;

    // 0x142026b08: mov r11, r9
    r11 = v13807;

    // 0x142026b16: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12000;

    // 0x142026b1a: or r8, rcx
    r8 = v13945;

    // 0x142026b1d: imul r8, rdx
    r8 = v13911;

    // 0x142026b21: sub rsi, r8
    rsi = t356;

    // 0x142026b24: sub rsi, rax
    rsi = t357;

    // 0x142026b27: add rsi, rdi
    rsi = t358;

    // 0x142026b2a: sub rdx, r8
    rdx = t359;

    // 0x142026b2d: add r8, rax
    r8 = t360;

    // 0x142026b34: sub rdx, rsi
    rdx = v13989;

    // 0x142026b37: add r8, rsi
    r8 = v13997;

    // 0x142026b44: add rax, r8
    rax = t361;

    // 0x142026b4b: mov rbx, r14
    rbx = v13859;

    // 0x142026b4e: add rax, rdx
    rax = v14027;

    // 0x142026b58: mov rsi, qword ptr [rbp - 0x258]
    rsi = v6585;

    // 0x142026b5f: mov rax, rsi
    rax = v14060;

    // 0x142026b62: mov r14, qword ptr [rbp - 0x40]
    r14 = v11607;

    // 0x142026b86: add rax, rsi
    rax = v14060;

    // 0x142026b8c: mov r8, qword ptr [rbp - 0x158]
    r8 = v13250;

    // 0x142026b93: add r8, r9
    r8 = v14090;

    // 0x142026b99: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3393;

    // 0x142026ba1: add rdx, r9
    rdx = v14090;

    // 0x142026bb2: add rsi, r9
    rsi = v14090;

    // 0x142026bb5: add r9, rdi
    r9 = v14090;

    // 0x142026bb8: mov rdi, rcx
    rdi = v13952;

    // 0x142026bbb: or rdi, qword ptr [rbp - 0x18]
    rdi = v11819;

    // 0x142026bbf: mov rcx, r8
    rcx = v14100;

    // 0x142026bcd: add rax, rcx
    rax = v14082;

    // 0x142026bd0: sub rdx, rcx
    rdx = v14121;

    // 0x142026bd3: sub rsi, rcx
    rsi = v14135;

    // 0x142026bd6: sub r9, rcx
    r9 = v14143;

    // 0x142026bdd: add rax, rdx
    rax = v14177;

    // 0x142026be0: sub rsi, rdx
    rsi = v14193;

    // 0x142026be3: sub r9, rdx
    r9 = v14201;

    // 0x142026bea: add rax, rsi
    rax = v14213;

    // 0x142026bed: sub r9, rsi
    r9 = v14229;

    // 0x142026bf4: add r9, rax
    r9 = v14241;

    // 0x142026bfb: mov rdx, qword ptr [rbp - 0x160]
    rdx = v12478;

    // 0x142026c09: mov rax, qword ptr [rbp - 0x190]
    rax = v2958;

    // 0x142026c10: or rax, rbx
    rax = v14289;

    // 0x142026c1a: or rax, rdx
    rax = v14298;

    // 0x142026c1d: mov rcx, rax
    rcx = v14305;

    // 0x142026c2a: imul rax, rcx
    rax = v14314;

    // 0x142026c4a: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3033;

    // 0x142026c78: add r14, rax
    r14 = v14345;

    // 0x142026c89: add rdx, rcx
    rdx = v14353;

    // 0x142026c97: add r14, rdx
    r14 = v14396;

    // 0x142026c9a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3188;

    // 0x142026ca4: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v3797;

    // 0x142026cb3: mov rdx, qword ptr [rbp - 0x298]
    rdx = v3820;

    // 0x142026ce2: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3779;

    // 0x142026cfe: mov rcx, qword ptr [rbp - 0x280]
    rcx = v5923;

    // 0x142026d05: mov rsi, qword ptr [rbp - 0x278]
    rsi = v5983;

    // 0x142026d0c: lea ecx, [rsi + rcx + 0x1e4c0000]
    rcx = t362;

    // 0x142026d17: mov rsi, qword ptr [rbp - 0x290]
    rsi = v5532;

    // 0x142026d1e: mov r8, qword ptr [rbp - 0x288]
    r8 = v5634;

    // 0x142026d29: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7272;

    // 0x142026d30: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7261;

    // 0x142026d68: mov r10, qword ptr [rbp - 0x270]
    r10 = v6326;

    // 0x142026d6f: mov r13, qword ptr [rbp - 0x268]
    r13 = v6689;

    // 0x142026dac: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v6790;

    // 0x142026db3: mov r12, qword ptr [rbp - 0xd8]
    r12 = v7766;

    // 0x142026dba: mov r15b, byte ptr [rbp - 0xb0]
    r15 = t363;

    // 0x142026dc5: mov r13, qword ptr [rbp - 0xc8]
    r13 = v7272;

    // 0x142026dfb: mov r11, qword ptr [rbp - 0x70]
    r11 = v10807;

    // 0x142026dff: mov r15d, dword ptr [rbp - 0x58]
    r15 = t229;

    // 0x142026e07: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v14513;

    // 0x142026e36: mov r8, qword ptr [rbp - 0xe8]
    r8 = v11088;

    // 0x142026e63: or r9, rax
    r9 = v14934;

    // 0x142026e77: mov rcx, rax
    rcx = v14974;

    // 0x142026e7a: mov rdx, qword ptr [rbp - 0x190]
    rdx = v14353;

    // 0x142026e81: sub rdx, qword ptr [rbp - 0x170]
    rdx = v14980;

    // 0x142026e88: mov rax, rdx
    rax = v14982;

    // 0x142026e8b: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v3033;

    // 0x142026e92: sub rax, rsi
    rax = v14990;

    // 0x142026e95: add rax, rcx
    rax = v14978;

    // 0x142026ea6: mov rbx, qword ptr [rbp - 0x78]
    rbx = v12209;

    // 0x142026eae: add r14, rax
    r14 = v15018;

    // 0x142026eb1: sub rdx, rax
    rdx = v14982;

    // 0x142026eb4: add rcx, rdx
    rcx = v15030;

    // 0x142026eb7: mov r12, qword ptr [rbp - 0x28]
    r12 = v12537;

    // 0x142026ebf: add r14, rcx
    r14 = v15048;

    // 0x142026ec2: sub rdx, rcx
    rdx = v15030;

    // 0x142026ec5: mov r11, qword ptr [rbp - 0x20]
    r11 = v13409;

    // 0x142026ecd: add rdx, r14
    rdx = v15052;

    // 0x142026ed0: mov r14, rdx
    r14 = v15074;

    // 0x142026ed3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11437;

    // 0x142026ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v11341;

    // 0x142026ee8: or rax, qword ptr [rbp - 0x178]
    rax = v15095;

    // 0x142026ef9: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v3046;

    // 0x142026f00: mov rcx, r9
    rcx = v15111;

    // 0x142026f03: imul rcx, rdx
    rcx = t364;

    // 0x142026f07: imul rax, r9
    rax = v15111;

    // 0x142026f0f: imul rsi, rax
    rsi = t365;

    // 0x142026f1d: imul rax, rdi
    rax = t366;

    // 0x142026f21: add rax, rcx
    rax = t367;

    // 0x142026f24: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2844;

    // 0x142026f34: mov r8, r9
    r8 = v15111;

    // 0x142026f37: shr r8, cl
    r8 = t368;

    // 0x142026f3a: sub r8, r9
    r8 = t369;

    // 0x142026f3d: imul r8, rdx
    r8 = t370;

    // 0x142026f41: imul r9, rdi
    r9 = t371;

    // 0x142026f45: add r8, rsi
    r8 = t372;

    // 0x142026f48: add r9, rsi
    r9 = t373;

    // 0x142026f4f: add rax, r8
    rax = v15135;

    // 0x142026f52: sub r9, r8
    r9 = v15195;

    // 0x142026f55: mov rcx, r12
    rcx = v15046;

    // 0x142026f58: or rcx, r11
    rcx = v15068;

    // 0x142026f5b: mov rdx, r9
    rdx = v15215;

    // 0x142026f62: add rdx, rax
    rdx = v15207;

    // 0x142026f65: mov rax, qword ptr [rbp - 0xf0]
    rax = v11936;

    // 0x142026f6c: or rax, qword ptr [rbp - 0x150]
    rax = t374;

    // 0x142026f73: or rax, qword ptr [rbp - 0xd0]
    rax = t375;

    // 0x142026f7a: mov r13, qword ptr [rbp - 0x2a0]
    r13 = v2673;

    // 0x142026f81: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13139;

    // 0x142026f89: mov rcx, qword ptr [rbp - 0x180]
    rcx = v13431;

    // 0x142026f94: mov rcx, qword ptr [rbp - 0x188]
    rcx = v13865;

    // 0x142026f9f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v14041;

    // 0x142026fad: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14261;

    // 0x142026fb8: mov rcx, qword ptr [rbp - 0x198]
    rcx = v14330;

    // 0x142026fd4: setne r15b
    r15 = t376;

    // 0x142027001: sub rsi, rcx
    rsi = v15386;

    // 0x142027011: mov r11, qword ptr [rbp - 0x40]
    r11 = v11607;

    // 0x142027015: mov rsi, r11
    rsi = v15415;

    // 0x142027030: add rdi, r11
    rdi = v15425;

    // 0x142027038: sub r11, rdi
    r11 = v15421;

    // 0x142027045: add r8, r11
    r8 = v15447;

    // 0x14202705b: sub r11, r8
    r11 = v15439;

    // 0x14202705e: add r9, r11
    r9 = v15461;

    // 0x142027061: mov rdx, rbx
    rdx = v15016;

    // 0x142027068: sub r11, r9
    r11 = v15467;

    // 0x142027075: add r10, r11
    r10 = v15497;

    // 0x14202707c: sub r11, r10
    r11 = v15489;

    // 0x14202707f: mov rbx, r11
    rbx = v15511;

    // 0x14202708c: add r11, rbx
    r11 = v15521;

    // 0x14202708f: or r15b, byte ptr [rbp - 1]
    r15 = t377;

    // 0x142027093: and r15b, byte ptr [rbp - 0x50]
    r15 = t378;

    // 0x142027097: mov rbx, qword ptr [rbp - 0x20]
    rbx = v13409;

    // 0x1420270a3: or rbx, rdx
    rbx = v15483;

    // 0x1420270a6: movzx eax, r15b
    rax = t379;

    // 0x1420270aa: or rbx, rax
    rbx = v15564;

    // 0x1420270ad: or rbx, r12
    rbx = v15566;

    // 0x1420270ba: imul rax, rbx
    rax = t380;

    // 0x1420270c8: add rbx, rax
    rbx = t381;

    // 0x1420270cb: imul rbx, qword ptr [rbp - 0x2a8]
    rbx = t382;

    // 0x1420270e4: add rax, rcx
    rax = v15611;

    // 0x1420270e7: add rax, r14
    rax = v15613;

    // 0x1420270fb: mov r15, qword ptr [rbp - 0x60]
    r15 = v11290;

    // 0x142027106: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v2992;

    // 0x14202710d: add rsi, rcx
    rsi = v15656;

    // 0x142027113: mov rdx, rcx
    rdx = v15666;

    // 0x142027116: sub rdx, rax
    rdx = v15674;

    // 0x14202712b: add rcx, qword ptr [rbp - 0x110]
    rcx = t383;

    // 0x142027132: sub rcx, rax
    rcx = v15698;

    // 0x142027135: sub rcx, rbx
    rcx = v15706;

    // 0x142027142: add rdx, rcx
    rdx = t384;

    // 0x14202714d: mov rcx, r15
    rcx = v15642;

    // 0x142027157: add rcx, rax
    rcx = v15738;

    // 0x14202715a: add rcx, rbx
    rcx = v15746;

    // 0x14202716a: add rax, rdx
    rax = v15764;

    // 0x142027174: add rsi, rdi
    rsi = v15658;

    // 0x142027177: add rsi, r8
    rsi = v15791;

    // 0x14202717a: add rsi, r9
    rsi = v15799;

    // 0x14202717d: add rsi, r10
    rsi = v15807;

    // 0x142027180: add rsi, r11
    rsi = v15815;

    // 0x142027194: mov r12, r13
    r12 = v15262;

    // 0x14202719e: pop rbp
    rbp = v2057;

    // 0x1403d96de: mov rsp, r12
    rsp = v15849;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15277;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15290;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15303;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15316;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v15329;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15082;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15238;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15596;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d96ee: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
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
    *(uint8_t*)0x7fff001fee77 = t392;
    *(uint8_t*)0x7fff001fee76 = t393;
    *(uint8_t*)0x7fff001fee75 = t394;
    *(uint8_t*)0x7fff001fee74 = t395;
    *(uint8_t*)0x7fff001fee73 = t396;
    *(uint8_t*)0x7fff001fee72 = t397;
    *(uint8_t*)0x7fff001fee71 = t398;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t399;
    *(uint8_t*)0x7fff001fee96 = t400;
    *(uint8_t*)0x7fff001fee95 = t401;
    *(uint8_t*)0x7fff001fee94 = t402;
    *(uint8_t*)0x7fff001fee93 = t403;
    *(uint8_t*)0x7fff001fee92 = t404;
    *(uint8_t*)0x7fff001fee91 = t405;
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
    *(uint8_t*)0x7fff001feecf = t406;
    *(uint8_t*)0x7fff001feece = t407;
    *(uint8_t*)0x7fff001feecd = t408;
    *(uint8_t*)0x7fff001feecc = t409;
    *(uint8_t*)0x7fff001feecb = t410;
    *(uint8_t*)0x7fff001feeca = t411;
    *(uint8_t*)0x7fff001feec9 = t412;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t413;
    *(uint8_t*)0x7fff001fee26 = t414;
    *(uint8_t*)0x7fff001fee25 = t415;
    *(uint8_t*)0x7fff001fee24 = t416;
    *(uint8_t*)0x7fff001fee23 = t417;
    *(uint8_t*)0x7fff001fee22 = t418;
    *(uint8_t*)0x7fff001fee21 = t419;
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
    *(uint8_t*)0x7fff001fef2f = t420;
    *(uint8_t*)0x7fff001fef2e = t421;
    *(uint8_t*)0x7fff001fef2d = t422;
    *(uint8_t*)0x7fff001fef2c = t423;
    *(uint8_t*)0x7fff001fef2b = t424;
    *(uint8_t*)0x7fff001fef2a = t425;
    *(uint8_t*)0x7fff001fef29 = t426;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t427;
    *(uint8_t*)0x7fff001fef3e = t428;
    *(uint8_t*)0x7fff001fef3d = t429;
    *(uint8_t*)0x7fff001fef3c = t430;
    *(uint8_t*)0x7fff001fef3b = t431;
    *(uint8_t*)0x7fff001fef3a = t432;
    *(uint8_t*)0x7fff001fef39 = t433;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t434;
    *(uint8_t*)0x7fff001fef46 = t435;
    *(uint8_t*)0x7fff001fef45 = t436;
    *(uint8_t*)0x7fff001fef44 = t437;
    *(uint8_t*)0x7fff001fef43 = t438;
    *(uint8_t*)0x7fff001fef42 = t439;
    *(uint8_t*)0x7fff001fef41 = t440;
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
    *(uint8_t*)0x7fff001fef67 = t441;
    *(uint8_t*)0x7fff001fef66 = t442;
    *(uint8_t*)0x7fff001fef65 = t443;
    *(uint8_t*)0x7fff001fef64 = t444;
    *(uint8_t*)0x7fff001fef63 = t445;
    *(uint8_t*)0x7fff001fef62 = t446;
    *(uint8_t*)0x7fff001fef61 = t447;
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
    *(uint8_t*)0x7fff001fef97 = t448;
    *(uint8_t*)0x7fff001fef96 = t449;
    *(uint8_t*)0x7fff001fef95 = t450;
    *(uint8_t*)0x7fff001fef94 = t451;
    *(uint8_t*)0x7fff001fef93 = t452;
    *(uint8_t*)0x7fff001fef92 = t453;
    *(uint8_t*)0x7fff001fef91 = t454;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t455;
    *(uint8_t*)0x7fff001fef9e = t456;
    *(uint8_t*)0x7fff001fef9d = t457;
    *(uint8_t*)0x7fff001fef9c = t458;
    *(uint8_t*)0x7fff001fef9b = t459;
    *(uint8_t*)0x7fff001fef9a = t460;
    *(uint8_t*)0x7fff001fef99 = t461;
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
    *(uint8_t*)0x7fff001fefb7 = t462;
    *(uint8_t*)0x7fff001fefb6 = t463;
    *(uint8_t*)0x7fff001fefb5 = t464;
    *(uint8_t*)0x7fff001fefb4 = t465;
    *(uint8_t*)0x7fff001fefb3 = t466;
    *(uint8_t*)0x7fff001fefb2 = t467;
    *(uint8_t*)0x7fff001fefb1 = t468;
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

    // 0x1403cdb1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411e4f68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411e4f79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142024c41: push rbp
    *(uint8_t*)0x7fff001fee37 = t441;
    *(uint8_t*)0x7fff001fee36 = t442;
    *(uint8_t*)0x7fff001fee35 = t443;
    *(uint8_t*)0x7fff001fee34 = t444;
    *(uint8_t*)0x7fff001fee33 = t445;
    *(uint8_t*)0x7fff001fee32 = t446;
    *(uint8_t*)0x7fff001fee31 = t447;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142024c50: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x3d;
    *(uint8_t*)0x7fff001fec8e = 0x11;
    *(uint8_t*)0x7fff001fec8d = 0x12;
    *(uint8_t*)0x7fff001fec8c = 0x44;
    *(uint8_t*)0x7fff001fec8b = 0x53;
    *(uint8_t*)0x7fff001fec8a = 0x65;
    *(uint8_t*)0x7fff001fec89 = 0x33;
    *(uint64_t*)0x7fff001fec88 = v2792;

    // 0x142024c5c: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t469;
    *(uint8_t*)0x7fff001fecb6 = t470;
    *(uint8_t*)0x7fff001fecb5 = t471;
    *(uint8_t*)0x7fff001fecb4 = t472;
    *(uint8_t*)0x7fff001fecb3 = t473;
    *(uint8_t*)0x7fff001fecb2 = t474;
    *(uint8_t*)0x7fff001fecb1 = t475;
    *(uint64_t*)0x7fff001fecb0 = v2805;

    // 0x142024c68: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t476;
    *(uint8_t*)0x7fff001fecae = t477;
    *(uint8_t*)0x7fff001fecad = t478;
    *(uint8_t*)0x7fff001fecac = t479;
    *(uint8_t*)0x7fff001fecab = t480;
    *(uint8_t*)0x7fff001fecaa = t481;
    *(uint8_t*)0x7fff001feca9 = t482;
    *(uint64_t*)0x7fff001feca8 = v2818;

    // 0x142024c77: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x142024cb9: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x62d7f4fb3c001322;

    // 0x142024cc3: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v2896;

    // 0x142024cd6: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x9554becdbe194f42;

    // 0x142024cdd: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v2928;

    // 0x142024cf0: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x9554becdbe194f41;

    // 0x142024cf7: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v2958;

    // 0x142024d13: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x40;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x3d;
    *(uint64_t*)0x7fff001fec38 = v2992;

    // 0x142024d22: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t483;
    *(uint8_t*)0x7fff001fed2e = t484;
    *(uint8_t*)0x7fff001fed2d = t485;
    *(uint8_t*)0x7fff001fed2c = t486;
    *(uint8_t*)0x7fff001fed2b = t487;
    *(uint8_t*)0x7fff001fed2a = t488;
    *(uint8_t*)0x7fff001fed29 = t489;
    *(uint64_t*)0x7fff001fed28 = v3005;

    // 0x142024d39: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3020;

    // 0x142024d48: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3033;

    // 0x142024d57: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t490;
    *(uint8_t*)0x7fff001fec46 = t491;
    *(uint8_t*)0x7fff001fec45 = t492;
    *(uint8_t*)0x7fff001fec44 = t493;
    *(uint8_t*)0x7fff001fec43 = t494;
    *(uint8_t*)0x7fff001fec42 = t495;
    *(uint8_t*)0x7fff001fec41 = t496;
    *(uint64_t*)0x7fff001fec40 = v3046;

    // 0x142024d66: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = t497;
    *(uint8_t*)0x7fff001feb8e = t498;
    *(uint8_t*)0x7fff001feb8d = t499;
    *(uint8_t*)0x7fff001feb8c = t500;
    *(uint8_t*)0x7fff001feb8b = t501;
    *(uint8_t*)0x7fff001feb8a = t502;
    *(uint8_t*)0x7fff001feb89 = t503;
    *(uint64_t*)0x7fff001feb88 = v3059;

    // 0x142024d7a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3074;

    // 0x142024db5: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3132;

    // 0x142024df0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3188;

    // 0x142024e48: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3277;

    // 0x142024e76: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3331;

    // 0x142024e87: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x28;
    *(uint8_t*)0x7fff001fed76 = 0x55;
    *(uint8_t*)0x7fff001fed75 = 0xcd;
    *(uint8_t*)0x7fff001fed74 = 0x51;
    *(uint8_t*)0x7fff001fed73 = 0x82;
    *(uint8_t*)0x7fff001fed72 = 0x97;
    *(uint8_t*)0x7fff001fed71 = 0xf3;
    *(uint64_t*)0x7fff001fed70 = v2844;

    // 0x142024e9b: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0xfd;
    *(uint8_t*)0x7fff001fec0e = 0x31;
    *(uint8_t*)0x7fff001fec0d = 0x63;
    *(uint8_t*)0x7fff001fec0c = 0x81;
    *(uint8_t*)0x7fff001fec0b = 0x43;
    *(uint8_t*)0x7fff001fec0a = 0x4;
    *(uint8_t*)0x7fff001fec09 = 0x1c;
    *(uint64_t*)0x7fff001fec08 = v3372;

    // 0x142024eaf: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x7f;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x1f;
    *(uint8_t*)0x7fff001fec11 = 0xed;
    *(uint64_t*)0x7fff001fec10 = v3403;

    // 0x142024ec6: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142024ee1: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142024ee6: cmp r11d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142024ef2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3466;

    // 0x142024f07: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142024f15: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3540;

    // 0x142024f30: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3600;

    // 0x142024f42: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3628;

    // 0x142024f6c: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xc;

    // 0x142024f80: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142024f94: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3755;

    // 0x142024faf: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v3779;

    // 0x142024fbf: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3797;

    // 0x142024fd6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3839;

    // 0x142024fe0: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3857;

    // 0x14202500f: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3643;

    // 0x142025013: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3933;

    // 0x14202504e: mov qword ptr [rbp - 0x298], r11
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v3820;

    // 0x14202505a: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025061: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14202507a: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x1;
    *(uint8_t*)0x7fff001febf1 = 0xc3;
    *(uint64_t*)0x7fff001febf0 = v4104;

    // 0x142025083: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025089: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x1c3c4;

    // 0x1420250a8: mov qword ptr [rbp - 0x230], r14
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4169;

    // 0x1420250bd: cmp r8d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420250d5: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420250fd: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v4277;

    // 0x142025104: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3393;

    // 0x142025123: mov qword ptr [rbp - 0x2a0], r12
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x7f;
    *(uint8_t*)0x7fff001feb94 = 0xff;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x1f;
    *(uint8_t*)0x7fff001feb91 = 0xee;
    *(uint64_t*)0x7fff001feb90 = v2673;

    // 0x142025149: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142025160: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v4400;

    // 0x142025177: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v4458;

    // 0x142025189: mov dword ptr [rbp - 0x1c4], eax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x1420251c5: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v4149;

    // 0x1420251d2: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025216: cmp dword ptr [rbp - 0x20], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025229: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025232: mov dword ptr [rbp - 0x128], r14d
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x142025242: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v4748;

    // 0x142025256: mov dword ptr [rbp - 0x1cc], eax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x142025261: mov dword ptr [rbp - 0x1c8], ecx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x142025276: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025290: mov qword ptr [rbp - 0x250], r9
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x3;
    *(uint8_t*)0x7fff001febe1 = 0xb2;
    *(uint64_t*)0x7fff001febe0 = v4877;

    // 0x142025297: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14202529e: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x3b203;

    // 0x1420252bc: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v4941;

    // 0x1420252d3: cmp esi, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420252e9: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025315: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v5059;

    // 0x14202533e: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v5122;

    // 0x142025378: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v4931;

    // 0x142025385: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5217;

    // 0x142025390: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v5237;

    // 0x14202539e: mov dword ptr [rbp - 0x1b8], r14d
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1420253ac: mov dword ptr [rbp - 0x1c0], r11d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1420253b6: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420253bd: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420253e3: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v5356;

    // 0x1420253ea: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420253f0: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14202540d: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v5420;

    // 0x142025426: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x18;

    // 0x14202543e: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025460: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v5532;

    // 0x142025486: imul edx, eax
    *(bytes<0>*)<sym> = t504;

    // 0x1420254a7: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x7f;
    *(uint8_t*)0x7fff001febac = 0xff;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x1f;
    *(uint8_t*)0x7fff001feba9 = 0xed;
    *(uint64_t*)0x7fff001feba8 = v5634;

    // 0x1420254b4: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5585;

    // 0x1420254d0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t505;
    *(uint8_t*)0x7fff001fee16 = t506;
    *(uint8_t*)0x7fff001fee15 = t507;
    *(uint8_t*)0x7fff001fee14 = t508;
    *(uint8_t*)0x7fff001fee13 = t509;
    *(uint8_t*)0x7fff001fee12 = t510;
    *(uint8_t*)0x7fff001fee11 = t511;
    *(uint64_t*)0x7fff001fee10 = v5589;

    // 0x1420254d4: and ecx, edi
    *(bytes<0>*)<sym> = t512;

    // 0x1420254d6: mov dword ptr [rbp - 0x1b4], ecx
    *(uint8_t*)0x7fff001fec7f = t513;
    *(uint8_t*)0x7fff001fec7e = t514;
    *(uint8_t*)0x7fff001fec7d = t515;
    *(uint8_t*)0x7fff001fec7c = t516;
    *(uint32_t*)0x7fff001fec7c = v5697;

    // 0x1420254dc: and esi, edi
    *(bytes<0>*)<sym> = t512;

    // 0x1420254e6: and ecx, 0xd037
    *(bytes<0>*)<sym> = t517;

    // 0x1420254ec: add ecx, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x1420254ee: neg ecx
    *(bytes<0>*)<sym> = t519;

    // 0x1420254f0: lea r11d, [rdx + rcx]
    *(bytes<0>*)<sym> = t520;

    // 0x1420254f4: add r11d, 0x2d037
    *(bytes<0>*)<sym> = t521;

    // 0x1420254fb: lea ecx, [rdx + 0x2d037]
    *(bytes<0>*)<sym> = t522;

    // 0x142025501: and edx, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x142025504: and ecx, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x142025515: shr edi, 0x12
    *(bytes<0>*)<sym> = t524;

    // 0x14202551b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t525;
    *(uint8_t*)0x7fff001fed86 = t526;
    *(uint8_t*)0x7fff001fed85 = t527;
    *(uint8_t*)0x7fff001fed84 = t528;
    *(uint8_t*)0x7fff001fed83 = t529;
    *(uint8_t*)0x7fff001fed82 = t530;
    *(uint8_t*)0x7fff001fed81 = t531;
    *(uint64_t*)0x7fff001fed80 = v5800;

    // 0x14202552b: shr ebx, 0x11
    *(bytes<0>*)<sym> = t532;

    // 0x14202552e: mov dword ptr [rbp - 0x1bc], ebx
    *(uint8_t*)0x7fff001fec77 = t533;
    *(uint8_t*)0x7fff001fec76 = t534;
    *(uint8_t*)0x7fff001fec75 = t535;
    *(uint8_t*)0x7fff001fec74 = t536;
    *(uint32_t*)0x7fff001fec74 = v5836;

    // 0x142025536: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14202553c: cmp esi, r13d
    *(bytes<0>*)<sym> = v5712;

    // 0x142025545: sub ebx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x142025549: shr eax, 0x11
    *(bytes<0>*)<sym> = t538;

    // 0x14202554c: lea eax, [rax + rbx*2]
    *(bytes<0>*)<sym> = t539;

    // 0x14202554f: and eax, 0xf27
    *(bytes<0>*)<sym> = t540;

    // 0x142025554: and r11d, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x142025557: mov qword ptr [rbp - 0x280], r11
    *(uint8_t*)0x7fff001febb7 = t542;
    *(uint8_t*)0x7fff001febb6 = t543;
    *(uint8_t*)0x7fff001febb5 = t544;
    *(uint8_t*)0x7fff001febb4 = t545;
    *(uint8_t*)0x7fff001febb3 = t546;
    *(uint8_t*)0x7fff001febb2 = t547;
    *(uint8_t*)0x7fff001febb1 = t548;
    *(uint64_t*)0x7fff001febb0 = v5923;

    // 0x14202555e: cmp ecx, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x142025565: cmp ecx, edx
    *(bytes<0>*)<sym> = t550;

    // 0x14202556b: sub ebx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x14202556d: shl ebx, 0x12
    *(bytes<0>*)<sym> = t552;

    // 0x142025570: mov qword ptr [rbp - 0x278], rbx
    *(uint8_t*)0x7fff001febbf = t553;
    *(uint8_t*)0x7fff001febbe = t554;
    *(uint8_t*)0x7fff001febbd = t555;
    *(uint8_t*)0x7fff001febbc = t556;
    *(uint8_t*)0x7fff001febbb = t557;
    *(uint8_t*)0x7fff001febba = t558;
    *(uint8_t*)0x7fff001febb9 = t559;
    *(uint64_t*)0x7fff001febb8 = v5983;

    // 0x14202558e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xacf26ef4c71b2e61;

    // 0x142025591: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1420255a1: cmp r10, rax
    *(bytes<0>*)<sym> = 0xacf26ef4c71b2e62;

    // 0x1420255aa: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6041;

    // 0x1420255e4: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1420255f8: cmp edi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025643: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0xff;
    *(uint8_t*)0x7fff001fec1e = 0xff;
    *(uint8_t*)0x7fff001fec1d = 0xff;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0xff;
    *(uint8_t*)0x7fff001fec1a = 0xff;
    *(uint8_t*)0x7fff001fec19 = 0xfd;
    *(uint64_t*)0x7fff001fec18 = v6229;

    // 0x14202568c: mov qword ptr [rbp - 0x270], r15
    *(uint8_t*)0x7fff001febc7 = 0xd2;
    *(uint8_t*)0x7fff001febc6 = 0x86;
    *(uint8_t*)0x7fff001febc5 = 0x55;
    *(uint8_t*)0x7fff001febc4 = 0x32;
    *(uint8_t*)0x7fff001febc3 = 0x32;
    *(uint8_t*)0x7fff001febc2 = 0x49;
    *(uint8_t*)0x7fff001febc1 = 0x1f;
    *(uint64_t*)0x7fff001febc0 = v6326;

    // 0x1420256ff: mov qword ptr [rbp - 0x238], r11
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v6402;

    // 0x14202571e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025726: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6492;

    // 0x14202573e: mov qword ptr [rbp - 0x258], r10
    *(uint8_t*)0x7fff001febdf = 0xaf;
    *(uint8_t*)0x7fff001febde = 0x80;
    *(uint8_t*)0x7fff001febdd = 0x68;
    *(uint8_t*)0x7fff001febdc = 0x9b;
    *(uint8_t*)0x7fff001febdb = 0x3e;
    *(uint8_t*)0x7fff001febda = 0xaf;
    *(uint8_t*)0x7fff001febd9 = 0xcd;
    *(uint64_t*)0x7fff001febd8 = v6585;

    // 0x14202579b: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0xaf;
    *(uint8_t*)0x7fff001febce = 0x80;
    *(uint8_t*)0x7fff001febcd = 0x68;
    *(uint8_t*)0x7fff001febcc = 0x9b;
    *(uint8_t*)0x7fff001febcb = 0x3e;
    *(uint8_t*)0x7fff001febca = 0xaf;
    *(uint8_t*)0x7fff001febc9 = 0xcd;
    *(uint64_t*)0x7fff001febc8 = v6689;

    // 0x1420257a8: cmp ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x24;

    // 0x1420257bb: cmp eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420257d0: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6790;

    // 0x142025839: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6900;

    // 0x14202584a: mov dword ptr [rbp - 0x1b0], r11d
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x14202585d: mov qword ptr [rbp - 0x200], rbx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v6955;

    // 0x142025892: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v7038;

    // 0x14202589e: mov dword ptr [rbp - 0x1ac], ecx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x1420258ac: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7099;

    // 0x1420258c5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7152;

    // 0x1420258da: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t509;
    *(uint8_t*)0x7fff001fed62 = t510;
    *(uint8_t*)0x7fff001fed61 = t511;
    *(uint32_t*)0x7fff001fed60 = v5580;

    // 0x1420258e4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t560;
    *(uint8_t*)0x7fff001fedfe = t561;
    *(uint8_t*)0x7fff001fedfd = t562;
    *(uint8_t*)0x7fff001fedfc = t563;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v7207;

    // 0x1420258ec: mov dword ptr [rbp - 0x54], edi
    *(uint8_t*)0x7fff001feddf = t509;
    *(uint8_t*)0x7fff001fedde = t510;
    *(uint8_t*)0x7fff001feddd = t511;
    *(uint8_t*)0x7fff001feddc = t564;
    *(uint32_t*)0x7fff001feddc = v5580;

    // 0x142025910: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7272;

    // 0x14202591e: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7261;

    // 0x142025993: shr r12d, 0x1c
    *(bytes<0>*)<sym> = t565;

    // 0x1420259ba: and eax, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x1420259bc: add eax, eax
    *(bytes<0>*)<sym> = t567;

    // 0x1420259c3: add ecx, r8d
    *(bytes<0>*)<sym> = t568;

    // 0x1420259c6: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = t569;
    *(uint8_t*)0x7fff001fec2e = t570;
    *(uint8_t*)0x7fff001fec2d = t571;
    *(uint8_t*)0x7fff001fec2c = t572;
    *(uint8_t*)0x7fff001fec2b = t509;
    *(uint8_t*)0x7fff001fec2a = t510;
    *(uint8_t*)0x7fff001fec29 = t511;
    *(uint64_t*)0x7fff001fec28 = v7250;

    // 0x1420259cf: sub ecx, eax
    *(bytes<0>*)<sym> = t573;

    // 0x1420259d1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t574;
    *(uint8_t*)0x7fff001fed0e = t575;
    *(uint8_t*)0x7fff001fed0d = t576;
    *(uint8_t*)0x7fff001fed0c = t577;
    *(uint8_t*)0x7fff001fed0b = t578;
    *(uint8_t*)0x7fff001fed0a = t579;
    *(uint8_t*)0x7fff001fed09 = t580;
    *(uint64_t*)0x7fff001fed08 = v7678;

    // 0x1420259e9: mov eax, r11d
    *(bytes<0>*)<sym> = t581;

    // 0x142025a03: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xed;
    *(uint64_t*)0x7fff001fed58 = v7766;

    // 0x142025a46: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7837;

    // 0x142025a5a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7866;

    // 0x142025a67: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7898;

    // 0x142025a6b: and dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = t582;
    *(uint8_t*)0x7fff001fedde = t583;
    *(uint8_t*)0x7fff001feddd = t584;
    *(uint8_t*)0x7fff001feddc = t585;
    *(uint32_t*)0x7fff001feddc = t512;

    // 0x142025a6e: and dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t582;
    *(uint8_t*)0x7fff001fed62 = t583;
    *(uint8_t*)0x7fff001fed61 = t584;
    *(uint32_t*)0x7fff001fed60 = t512;

    // 0x142025a78: and ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x142025a7a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t586;
    *(uint8_t*)0x7fff001fedfe = t587;
    *(uint8_t*)0x7fff001fedfd = t588;
    *(uint8_t*)0x7fff001fedfc = t589;
    *(uint8_t*)0x7fff001fedfb = t590;
    *(uint8_t*)0x7fff001fedfa = t591;
    *(uint8_t*)0x7fff001fedf9 = t592;
    *(uint64_t*)0x7fff001fedf8 = v7943;

    // 0x142025a81: and ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x142025a83: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed13 = t593;
    *(uint8_t*)0x7fff001fed12 = t594;
    *(uint8_t*)0x7fff001fed11 = t595;
    *(uint32_t*)0x7fff001fed10 = v7963;

    // 0x142025a8d: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t596;
    *(uint8_t*)0x7fff001fee16 = t597;
    *(uint8_t*)0x7fff001fee15 = t598;
    *(uint8_t*)0x7fff001fee14 = t599;
    *(uint8_t*)0x7fff001fee13 = t600;
    *(uint8_t*)0x7fff001fee12 = t601;
    *(uint8_t*)0x7fff001fee11 = t602;
    *(uint64_t*)0x7fff001fee10 = v7978;

    // 0x142025a91: and ebx, eax
    *(bytes<0>*)<sym> = t603;

    // 0x142025a93: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = t604;
    *(uint8_t*)0x7fff001feda6 = t605;
    *(uint8_t*)0x7fff001feda5 = t606;
    *(uint8_t*)0x7fff001feda4 = t607;
    *(uint32_t*)0x7fff001feda4 = v7997;

    // 0x142025aa3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8014;

    // 0x142025abe: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v8061;

    // 0x142025ac5: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142025aca: cmp dword ptr [rbp - 0x88], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025ad5: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x142025ade: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025ae7: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025aed: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142025af5: cmp dword ptr [rbp - 0x90], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025b27: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025b4e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t608;
    *(uint8_t*)0x7fff001fed86 = t609;
    *(uint8_t*)0x7fff001fed85 = t610;
    *(uint8_t*)0x7fff001fed84 = t611;
    *(uint8_t*)0x7fff001fed83 = t529;
    *(uint8_t*)0x7fff001fed82 = t530;
    *(uint8_t*)0x7fff001fed81 = t531;
    *(uint64_t*)0x7fff001fed80 = v8292;

    // 0x142025b57: cmp dword ptr [rbp - 0x1c4], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025b65: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x142025b7b: cmp r12d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025b96: mov dword ptr [rbp - 0x90], r11d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142025bac: mov dword ptr [rbp - 0x60], edi
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142025bb9: cmp r14d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025bc5: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142025bd0: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025be7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8510;

    // 0x142025bf9: mov dword ptr [rbp - 0x118], r15d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x142025c09: mov dword ptr [rbp - 0x130], ebx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x142025c19: mov dword ptr [rbp - 0x94], r13d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x142025c32: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142025c3a: mov r12d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t512;

    // 0x142025c41: cmp dword ptr [rbp - 0x1b4], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025c4b: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x142025c56: cmp dword ptr [rbp - 0x18], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025c5d: mov dword ptr [rbp - 0x70], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142025cb7: mov r9d, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t512;

    // 0x142025cbb: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025cc5: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025d2e: sub r8d, esi
    *(bytes<0>*)<sym> = t612;

    // 0x142025d38: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142025d69: shr r11d, 0x11
    *(bytes<0>*)<sym> = t613;

    // 0x142025d6d: lea eax, [r11 + r9*2]
    *(bytes<0>*)<sym> = t614;

    // 0x142025d77: sub r8d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x142025d80: shr eax, 0x11
    *(bytes<0>*)<sym> = t616;

    // 0x142025d83: lea esi, [rax + r8*2]
    *(bytes<0>*)<sym> = t617;

    // 0x142025d8e: and ecx, eax
    *(bytes<0>*)<sym> = t618;

    // 0x142025d9c: and edx, edi
    *(bytes<0>*)<sym> = t619;

    // 0x142025da4: cmp ebx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x142025dad: cmp ebx, r10d
    *(bytes<0>*)<sym> = t621;

    // 0x142025db7: sub edx, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x142025db9: shl edx, 0x12
    *(bytes<0>*)<sym> = t623;

    // 0x142025dbc: add edi, edx
    *(bytes<0>*)<sym> = t624;

    // 0x142025dbe: add edi, 0xde1c0000
    *(bytes<0>*)<sym> = t625;

    // 0x142025dc8: shr edi, cl
    *(bytes<0>*)<sym> = t626;

    // 0x142025dd1: lea ecx, [rdi + rdx]
    *(bytes<0>*)<sym> = t627;

    // 0x142025dd4: and edx, edi
    *(bytes<0>*)<sym> = t628;

    // 0x142025dd6: add edx, edx
    *(bytes<0>*)<sym> = t629;

    // 0x142025dda: sub ecx, edx
    *(bytes<0>*)<sym> = t630;

    // 0x142025dde: shr edi, 0x11
    *(bytes<0>*)<sym> = t631;

    // 0x142025de1: and edi, esi
    *(bytes<0>*)<sym> = t632;

    // 0x142025de9: and ebx, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x142025df2: and r10d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x142025dfb: add r9d, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x142025e00: and esi, r11d
    *(bytes<0>*)<sym> = t636;

    // 0x142025e03: add r10d, r10d
    *(bytes<0>*)<sym> = t637;

    // 0x142025e06: and r9d, r11d
    *(bytes<0>*)<sym> = t638;

    // 0x142025e09: neg r10d
    *(bytes<0>*)<sym> = t639;

    // 0x142025e0c: shr edx, 0x12
    *(bytes<0>*)<sym> = t640;

    // 0x142025e0f: cmp ebx, esi
    *(bytes<0>*)<sym> = t641;

    // 0x142025e15: cmp ebx, r14d
    *(bytes<0>*)<sym> = t642;

    // 0x142025e18: lea ecx, [rcx + r10 + 0x29f56]
    *(bytes<0>*)<sym> = t643;

    // 0x142025e24: sub edx, edi
    *(bytes<0>*)<sym> = t644;

    // 0x142025e28: shr edi, 0x11
    *(bytes<0>*)<sym> = t645;

    // 0x142025e2b: lea edi, [rdi + rdx*2]
    *(bytes<0>*)<sym> = t646;

    // 0x142025e2e: and edi, eax
    *(bytes<0>*)<sym> = t647;

    // 0x142025e30: and ecx, r11d
    *(bytes<0>*)<sym> = t648;

    // 0x142025e33: cmp r9d, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x142025e3a: cmp r9d, esi
    *(bytes<0>*)<sym> = t650;

    // 0x142025e41: sub edx, edi
    *(bytes<0>*)<sym> = t651;

    // 0x142025e43: add edx, 0x3787
    *(bytes<0>*)<sym> = t652;

    // 0x142025e4b: shl ebx, 0x12
    *(bytes<0>*)<sym> = t653;

    // 0x142025e4e: or ebx, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x142025e58: and r8d, eax
    *(bytes<0>*)<sym> = t655;

    // 0x142025e60: and ebx, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x142025e62: shr r8d, 0xe
    *(bytes<0>*)<sym> = t657;

    // 0x142025e66: imul esi, r8d, 0x3737
    *(bytes<0>*)<sym> = t658;

    // 0x142025e70: shl r11d, 0xe
    *(bytes<0>*)<sym> = t659;

    // 0x142025e74: imul edi, ebx, 0x1762
    *(bytes<0>*)<sym> = t660;

    // 0x142025e7c: shl ecx, 0xe
    *(bytes<0>*)<sym> = t661;

    // 0x142025e7f: imul r10d, ebx, 0x3737
    *(bytes<0>*)<sym> = t662;

    // 0x142025e86: add ecx, r10d
    *(bytes<0>*)<sym> = t663;

    // 0x142025e8c: add ecx, r11d
    *(bytes<0>*)<sym> = t664;

    // 0x142025e8f: shr edx, 0xa
    *(bytes<0>*)<sym> = t665;

    // 0x142025e92: and edx, 0xf
    *(bytes<0>*)<sym> = t666;

    // 0x142025e95: imul edx, edx, 0x3737
    *(bytes<0>*)<sym> = t667;

    // 0x142025e9b: imul ebx, ebx, 0x3ffa
    *(bytes<0>*)<sym> = t668;

    // 0x142025ea1: add ebx, edx
    *(bytes<0>*)<sym> = t669;

    // 0x142025ea3: imul edx, r8d, 0x1762
    *(bytes<0>*)<sym> = t670;

    // 0x142025eaa: add ebx, edx
    *(bytes<0>*)<sym> = t671;

    // 0x142025eac: shr esi, 0xe
    *(bytes<0>*)<sym> = t672;

    // 0x142025eaf: add esi, ebx
    *(bytes<0>*)<sym> = t673;

    // 0x142025eb1: shr edi, 0xe
    *(bytes<0>*)<sym> = t674;

    // 0x142025eb4: add edi, esi
    *(bytes<0>*)<sym> = t675;

    // 0x142025ebb: and r9d, edx
    *(bytes<0>*)<sym> = t676;

    // 0x142025ec1: and r14d, edx
    *(bytes<0>*)<sym> = t677;

    // 0x142025ecc: and r15d, esi
    *(bytes<0>*)<sym> = t678;

    // 0x142025ed5: lea r11d, [rcx + r8]
    *(bytes<0>*)<sym> = t679;

    // 0x142025edc: and edx, esi
    *(bytes<0>*)<sym> = t680;

    // 0x142025ee0: shr ebx, 0xc
    *(bytes<0>*)<sym> = t681;

    // 0x142025ee6: shr esi, 0x12
    *(bytes<0>*)<sym> = t682;

    // 0x142025eec: cmp r10d, r9d
    *(bytes<0>*)<sym> = t683;

    // 0x142025ef3: add r12d, edi
    *(bytes<0>*)<sym> = t684;

    // 0x142025ef8: cmp r9d, r14d
    *(bytes<0>*)<sym> = t685;

    // 0x142025eff: add edi, r12d
    *(bytes<0>*)<sym> = t686;

    // 0x142025f02: shl edi, 0xa
    *(bytes<0>*)<sym> = t687;

    // 0x142025f05: cmp edx, r15d
    *(bytes<0>*)<sym> = t688;

    // 0x142025f0c: add esi, edi
    *(bytes<0>*)<sym> = t689;

    // 0x142025f13: lea r14d, [rsi + rdi]
    *(bytes<0>*)<sym> = t690;

    // 0x142025f1a: shl r14d, 6
    *(bytes<0>*)<sym> = t691;

    // 0x142025f1e: add ecx, ebx
    *(bytes<0>*)<sym> = t692;

    // 0x142025f20: or ebx, r14d
    *(bytes<0>*)<sym> = t693;

    // 0x142025f23: and ebx, r11d
    *(bytes<0>*)<sym> = t694;

    // 0x142025f2c: and r9d, r15d
    *(bytes<0>*)<sym> = t695;

    // 0x142025f32: shr r10d, 0x11
    *(bytes<0>*)<sym> = t696;

    // 0x142025f36: lea r11d, [r10 + rsi*2]
    *(bytes<0>*)<sym> = t697;

    // 0x142025f3a: add r11d, 0x1b4e
    *(bytes<0>*)<sym> = t698;

    // 0x142025f44: shr r9d, 0xb
    *(bytes<0>*)<sym> = t699;

    // 0x142025f48: and r9d, r11d
    *(bytes<0>*)<sym> = t700;

    // 0x142025f4b: add ecx, r8d
    *(bytes<0>*)<sym> = t701;

    // 0x142025f4e: add ecx, r14d
    *(bytes<0>*)<sym> = t702;

    // 0x142025f51: add ebx, ebx
    *(bytes<0>*)<sym> = t703;

    // 0x142025f56: sub ecx, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x142025f58: shr r10d, 0xc
    *(bytes<0>*)<sym> = t705;

    // 0x142025f62: and r8d, r11d
    *(bytes<0>*)<sym> = t706;

    // 0x142025f67: and ebx, r11d
    *(bytes<0>*)<sym> = t707;

    // 0x142025f70: cmp r8d, ebx
    *(bytes<0>*)<sym> = t708;

    // 0x142025f8a: mov qword ptr [r14 + r13], r11
    *(uint8_t*)0x7fff001fedb7 = 0xfd;
    *(uint8_t*)0x7fff001fedb6 = 0x31;
    *(uint8_t*)0x7fff001fedb5 = 0x63;
    *(uint8_t*)0x7fff001fedb4 = 0x81;
    *(uint64_t*)0x7fff001fedb0 = v10077;

    // 0x142025f8e: cmp r8d, edx
    *(bytes<0>*)<sym> = t709;

    // 0x142025f95: sub r10d, r9d
    *(bytes<0>*)<sym> = t710;

    // 0x142025f9a: shl esi, 7
    *(bytes<0>*)<sym> = t711;

    // 0x142025f9d: lea edx, [r10 + rsi]
    *(bytes<0>*)<sym> = t712;

    // 0x142025fa1: add r10d, edi
    *(bytes<0>*)<sym> = t713;

    // 0x142025fa4: and r10d, esi
    *(bytes<0>*)<sym> = t714;

    // 0x142025fa7: add r10d, r10d
    *(bytes<0>*)<sym> = t715;

    // 0x142025faa: sub edx, r10d
    *(bytes<0>*)<sym> = t716;

    // 0x142025faf: add esi, edi
    *(bytes<0>*)<sym> = t717;

    // 0x142025fb1: shr esi, 9
    *(bytes<0>*)<sym> = t718;

    // 0x142025fb4: and esi, 0x1f
    *(bytes<0>*)<sym> = t719;

    // 0x142025fb9: and edi, ecx
    *(bytes<0>*)<sym> = t720;

    // 0x142025fbb: add esi, ecx
    *(bytes<0>*)<sym> = t721;

    // 0x142025fbd: add edi, edi
    *(bytes<0>*)<sym> = t722;

    // 0x142025fc1: sub esi, edi
    *(bytes<0>*)<sym> = t723;

    // 0x142025fc3: and ecx, r12d
    *(bytes<0>*)<sym> = t724;

    // 0x142025fc6: cmp ecx, ebx
    *(bytes<0>*)<sym> = t725;

    // 0x142025fcd: and esi, r12d
    *(bytes<0>*)<sym> = t726;

    // 0x142025fd0: cmp ecx, esi
    *(bytes<0>*)<sym> = t727;

    // 0x142025fd6: mov ecx, edx
    *(bytes<0>*)<sym> = t728;

    // 0x142025fd8: shl ecx, 0x12
    *(bytes<0>*)<sym> = t729;

    // 0x142025fdb: or ecx, esi
    *(bytes<0>*)<sym> = t730;

    // 0x142025fdd: and eax, ecx
    *(bytes<0>*)<sym> = t731;

    // 0x142025fdf: and ecx, r15d
    *(bytes<0>*)<sym> = t732;

    // 0x142025fe2: imul esi, ecx, 0x2c5
    *(bytes<0>*)<sym> = t733;

    // 0x142025fe8: shl ecx, 8
    *(bytes<0>*)<sym> = t734;

    // 0x142025feb: lea r8d, [rcx + rcx*2]
    *(bytes<0>*)<sym> = t735;

    // 0x142025ff2: shl r9d, 0xe
    *(bytes<0>*)<sym> = t736;

    // 0x142025ff6: shr eax, 0xe
    *(bytes<0>*)<sym> = t737;

    // 0x142025ff9: imul edi, eax, 0x2c5
    *(bytes<0>*)<sym> = t738;

    // 0x142026001: shl ecx, 0xe
    *(bytes<0>*)<sym> = t739;

    // 0x142026004: add ecx, esi
    *(bytes<0>*)<sym> = t740;

    // 0x142026008: add ecx, r9d
    *(bytes<0>*)<sym> = t741;

    // 0x14202600b: lea eax, [rax + rax*2]
    *(bytes<0>*)<sym> = t742;

    // 0x14202600e: shl eax, 8
    *(bytes<0>*)<sym> = t743;

    // 0x142026011: shr edx, 0xa
    *(bytes<0>*)<sym> = t744;

    // 0x142026014: and edx, 0xf
    *(bytes<0>*)<sym> = t745;

    // 0x142026017: imul edx, edx, 0x2c5
    *(bytes<0>*)<sym> = t746;

    // 0x14202601d: add edx, eax
    *(bytes<0>*)<sym> = t747;

    // 0x14202601f: shr r8d, 0xe
    *(bytes<0>*)<sym> = t748;

    // 0x142026023: add r8d, edx
    *(bytes<0>*)<sym> = t749;

    // 0x142026026: shr edi, 0xe
    *(bytes<0>*)<sym> = t750;

    // 0x142026029: add edi, r8d
    *(bytes<0>*)<sym> = t751;

    // 0x142026031: and ebx, eax
    *(bytes<0>*)<sym> = t752;

    // 0x142026035: and edx, eax
    *(bytes<0>*)<sym> = t753;

    // 0x14202603d: add ecx, r8d
    *(bytes<0>*)<sym> = t754;

    // 0x142026043: and r9d, r12d
    *(bytes<0>*)<sym> = t755;

    // 0x142026048: shl eax, 0xd
    *(bytes<0>*)<sym> = t756;

    // 0x14202604e: shr r10d, 0x12
    *(bytes<0>*)<sym> = t757;

    // 0x142026055: cmp esi, ebx
    *(bytes<0>*)<sym> = t758;

    // 0x142026074: add r11d, edi
    *(bytes<0>*)<sym> = t759;

    // 0x142026079: cmp ebx, edx
    *(bytes<0>*)<sym> = t760;

    // 0x14202607f: add esi, r11d
    *(bytes<0>*)<sym> = t761;

    // 0x142026082: shl esi, 0xa
    *(bytes<0>*)<sym> = t762;

    // 0x142026085: cmp r9d, r8d
    *(bytes<0>*)<sym> = t763;

    // 0x14202608d: lea r11d, [r10 + rsi]
    *(bytes<0>*)<sym> = t764;

    // 0x142026091: add r11d, 0x11ab
    *(bytes<0>*)<sym> = t765;

    // 0x14202609b: and edx, 0x3ffe
    *(bytes<0>*)<sym> = t766;

    // 0x1420260a1: shr edx, 1
    *(bytes<0>*)<sym> = t767;

    // 0x1420260aa: lea esi, [rdx + 1]
    *(bytes<0>*)<sym> = t768;

    // 0x1420260b2: lea r15d, [rdx + rax]
    *(bytes<0>*)<sym> = t769;

    // 0x1420260b9: and r8d, r12d
    *(bytes<0>*)<sym> = t770;

    // 0x1420260c8: cmp dil, 1
    *(bytes<0>*)<sym> = t771;

    // 0x1420260d3: cmp dil, sil
    *(bytes<0>*)<sym> = t772;

    // 0x142026128: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x92;
    *(uint8_t*)0x7fff001fedc6 = 0xa7;
    *(uint8_t*)0x7fff001fedc5 = 0x46;
    *(uint8_t*)0x7fff001fedc4 = 0x42;
    *(uint8_t*)0x7fff001fedc3 = 0xbd;
    *(uint8_t*)0x7fff001fedc2 = 0x67;
    *(uint8_t*)0x7fff001fedc1 = 0xad;
    *(uint64_t*)0x7fff001fedc0 = v10807;

    // 0x14202612c: add eax, edx
    *(bytes<0>*)<sym> = t773;

    // 0x14202612e: inc eax
    *(bytes<0>*)<sym> = t774;

    // 0x142026132: and esi, r12d
    *(bytes<0>*)<sym> = t775;

    // 0x142026135: and r15d, 1
    *(bytes<0>*)<sym> = t776;

    // 0x142026139: add r15d, r15d
    *(bytes<0>*)<sym> = t777;

    // 0x14202613c: mov dword ptr [rbp - 0x140], r15d
    *(uint8_t*)0x7fff001fecf3 = t778;
    *(uint8_t*)0x7fff001fecf2 = t779;
    *(uint8_t*)0x7fff001fecf1 = t780;
    *(uint32_t*)0x7fff001fecf0 = v10861;

    // 0x142026143: sub eax, r15d
    *(bytes<0>*)<sym> = t781;

    // 0x142026148: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t782;
    *(uint8_t*)0x7fff001fecfe = t783;
    *(uint8_t*)0x7fff001fecfd = t784;
    *(uint8_t*)0x7fff001fecfc = t785;
    *(uint8_t*)0x7fff001fecfb = t786;
    *(uint8_t*)0x7fff001fecfa = t787;
    *(uint8_t*)0x7fff001fecf9 = t788;
    *(uint64_t*)0x7fff001fecf8 = v10683;

    // 0x14202614f: cmp edx, r13d
    *(bytes<0>*)<sym> = t789;

    // 0x142026156: shr ecx, 5
    *(bytes<0>*)<sym> = t790;

    // 0x142026159: and ecx, 0x1fff
    *(bytes<0>*)<sym> = t791;

    // 0x14202615f: shl r11d, 0xd
    *(bytes<0>*)<sym> = t792;

    // 0x142026163: or r11d, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x142026169: add ecx, edi
    *(bytes<0>*)<sym> = t794;

    // 0x14202616b: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t795;
    *(uint8_t*)0x7fff001fed9a = t796;
    *(uint8_t*)0x7fff001fed99 = t797;
    *(uint8_t*)0x7fff001fed98 = t798;
    *(uint32_t*)0x7fff001fed98 = v10948;

    // 0x142026171: cmp esi, r13d
    *(bytes<0>*)<sym> = t799;

    // 0x142026178: and eax, r12d
    *(bytes<0>*)<sym> = t800;

    // 0x14202617b: cmp esi, eax
    *(bytes<0>*)<sym> = t801;

    // 0x142026198: shl r11d, 0x12
    *(bytes<0>*)<sym> = t802;

    // 0x14202619c: or r11d, eax
    *(bytes<0>*)<sym> = t803;

    // 0x14202619f: mov dword ptr [rbp - 0x58], r11d
    *(uint8_t*)0x7fff001feddb = t804;
    *(uint8_t*)0x7fff001fedda = t805;
    *(uint8_t*)0x7fff001fedd9 = t806;
    *(uint8_t*)0x7fff001fedd8 = t807;
    *(uint32_t*)0x7fff001fedd8 = v11032;

    // 0x1420261cd: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xa4;
    *(uint8_t*)0x7fff001fed4e = 0x92;
    *(uint8_t*)0x7fff001fed4d = 0x2e;
    *(uint8_t*)0x7fff001fed4c = 0x2a;
    *(uint8_t*)0x7fff001fed4b = 0x4e;
    *(uint8_t*)0x7fff001fed4a = 0xde;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v11088;

    // 0x14202626f: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x31;
    *(uint8_t*)0x7fff001fedde = 0xb5;
    *(uint8_t*)0x7fff001feddd = 0xde;
    *(uint8_t*)0x7fff001feddc = 0xcd;
    *(uint32_t*)0x7fff001feddc = 0x31b5decd;

    // 0x142026275: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x92;
    *(uint8_t*)0x7fff001fedd6 = 0xbb;
    *(uint8_t*)0x7fff001fedd5 = 0xd2;
    *(uint8_t*)0x7fff001fedd4 = 0x84;
    *(uint8_t*)0x7fff001fedd3 = 0x4f;
    *(uint8_t*)0x7fff001fedd2 = 0x42;
    *(uint8_t*)0x7fff001fedd1 = 0xe0;
    *(uint64_t*)0x7fff001fedd0 = v11290;

    // 0x14202629b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11341;

    // 0x1420262f2: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11437;

    // 0x142026340: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc13ac085c1f65d85;

    // 0x142026347: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11548;

    // 0x142026381: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11607;

    // 0x1420263cb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t808;
    *(uint8_t*)0x7fff001fed66 = t809;
    *(uint8_t*)0x7fff001fed65 = t810;
    *(uint8_t*)0x7fff001fed64 = t811;
    *(uint8_t*)0x7fff001fed63 = t812;
    *(uint8_t*)0x7fff001fed62 = t813;
    *(uint8_t*)0x7fff001fed61 = t814;
    *(uint64_t*)0x7fff001fed60 = v11696;

    // 0x14202640e: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = t815;
    *(uint8_t*)0x7fff001fece6 = t816;
    *(uint8_t*)0x7fff001fece5 = t817;
    *(uint8_t*)0x7fff001fece4 = t818;
    *(uint8_t*)0x7fff001fece3 = t819;
    *(uint8_t*)0x7fff001fece2 = t820;
    *(uint8_t*)0x7fff001fece1 = t821;
    *(uint64_t*)0x7fff001fece0 = v11776;

    // 0x142026433: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11819;

    // 0x142026492: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t822;
    *(uint8_t*)0x7fff001fed46 = t823;
    *(uint8_t*)0x7fff001fed45 = t824;
    *(uint8_t*)0x7fff001fed44 = t825;
    *(uint8_t*)0x7fff001fed43 = t826;
    *(uint8_t*)0x7fff001fed42 = t827;
    *(uint8_t*)0x7fff001fed41 = t828;
    *(uint64_t*)0x7fff001fed40 = v11936;

    // 0x1420264ca: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12000;

    // 0x142026578: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12209;

    // 0x142026595: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12249;

    // 0x142026606: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12367;

    // 0x142026654: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc08b3fb2dc2dc31f;

    // 0x14202665a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12478;

    // 0x142026696: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12537;

    // 0x1420266a4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x78;
    *(uint8_t*)0x7fff001fed3e = 0x83;
    *(uint8_t*)0x7fff001fed3d = 0x48;
    *(uint8_t*)0x7fff001fed3c = 0xaf;
    *(uint8_t*)0x7fff001fed3b = 0xab;
    *(uint8_t*)0x7fff001fed3a = 0x54;
    *(uint8_t*)0x7fff001fed39 = 0xa0;
    *(uint64_t*)0x7fff001fed38 = v12568;

    // 0x1420266b1: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v12199;

    // 0x1420267e1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12925;

    // 0x142026839: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t829;
    *(uint8_t*)0x7fff001fed26 = t830;
    *(uint8_t*)0x7fff001fed25 = t831;
    *(uint8_t*)0x7fff001fed24 = t832;
    *(uint8_t*)0x7fff001fed23 = t833;
    *(uint8_t*)0x7fff001fed22 = t834;
    *(uint8_t*)0x7fff001fed21 = t835;
    *(uint64_t*)0x7fff001fed20 = v13036;

    // 0x142026878: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13018;

    // 0x142026882: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xc2;
    *(uint8_t*)0x7fff001fedfe = 0xd;
    *(uint8_t*)0x7fff001fedfd = 0x7a;
    *(uint8_t*)0x7fff001fedfc = 0x1b;
    *(uint8_t*)0x7fff001fedfb = 0x5a;
    *(uint8_t*)0x7fff001fedfa = 0x8c;
    *(uint8_t*)0x7fff001fedf9 = 0x2a;
    *(uint64_t*)0x7fff001fedf8 = v13139;

    // 0x1420268fc: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13250;

    // 0x142026954: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13409;

    // 0x14202695f: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint64_t*)0x7fff001fecb0 = v13431;

    // 0x1420269af: shl r9d, 0x12
    *(bytes<0>*)<sym> = t836;

    // 0x1420269ba: lea ebx, [r9 + rdx]
    *(bytes<0>*)<sym> = t837;

    // 0x1420269be: lea r11d, [r9 + rdx]
    *(bytes<0>*)<sym> = t837;

    // 0x1420269c2: inc r11d
    *(bytes<0>*)<sym> = t838;

    // 0x1420269c8: sub r10d, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t839;

    // 0x1420269ff: and ebx, r14d
    *(bytes<0>*)<sym> = t840;

    // 0x142026a02: and r10d, r14d
    *(bytes<0>*)<sym> = t841;

    // 0x142026a08: shr edx, 0xa
    *(bytes<0>*)<sym> = t842;

    // 0x142026a0b: and edx, 0xf
    *(bytes<0>*)<sym> = t843;

    // 0x142026a0e: and r11d, r14d
    *(bytes<0>*)<sym> = t844;

    // 0x142026a17: cmp r11d, ebx
    *(bytes<0>*)<sym> = t845;

    // 0x142026a1c: adc ebx, 0
    *(bytes<0>*)<sym> = t846;

    // 0x142026a1f: cmp r11d, r10d
    *(bytes<0>*)<sym> = t847;

    // 0x142026a25: sbb r11d, 0
    *(bytes<0>*)<sym> = t848;

    // 0x142026a46: cmp edx, ebx
    *(bytes<0>*)<sym> = t849;

    // 0x142026a4b: cmp ebx, r11d
    *(bytes<0>*)<sym> = t850;

    // 0x142026a51: movzx edx, dl
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x142026abc: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t853;
    *(uint8_t*)0x7fff001fecae = t854;
    *(uint8_t*)0x7fff001fecad = t855;
    *(uint8_t*)0x7fff001fecac = t856;
    *(uint8_t*)0x7fff001fecab = t857;
    *(uint8_t*)0x7fff001fecaa = t858;
    *(uint8_t*)0x7fff001feca9 = t859;
    *(uint64_t*)0x7fff001feca8 = v13865;

    // 0x142026b51: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t860;
    *(uint8_t*)0x7fff001fed2e = t861;
    *(uint8_t*)0x7fff001fed2d = t862;
    *(uint8_t*)0x7fff001fed2c = t863;
    *(uint8_t*)0x7fff001fed2b = t864;
    *(uint8_t*)0x7fff001fed2a = t865;
    *(uint8_t*)0x7fff001fed29 = t866;
    *(uint64_t*)0x7fff001fed28 = v14041;

    // 0x142026bc6: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v14153;

    // 0x142026bf7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xaf;
    *(uint8_t*)0x7fff001fee06 = 0x80;
    *(uint8_t*)0x7fff001fee05 = 0x68;
    *(uint8_t*)0x7fff001fee04 = 0x9b;
    *(uint8_t*)0x7fff001fee03 = 0x3e;
    *(uint8_t*)0x7fff001fee02 = 0xaf;
    *(uint8_t*)0x7fff001fee01 = 0xcd;
    *(uint64_t*)0x7fff001fee00 = v14261;

    // 0x142026c43: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14330;

    // 0x142026c63: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14353;

    // 0x142026c90: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v14396;

    // 0x142026cec: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v14513;

    // 0x142026cf5: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142026cfc: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142026d0c: lea ecx, [rsi + rcx + 0x1e4c0000]
    *(bytes<0>*)<sym> = t867;

    // 0x142026d25: mov dword ptr [r8 + rsi], ecx
    *(uint8_t*)0x7fff001fedb3 = t868;
    *(uint8_t*)0x7fff001fedb2 = t869;
    *(uint8_t*)0x7fff001fedb1 = t870;
    *(uint32_t*)0x7fff001fedb0 = v14567;

    // 0x142026d47: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142026d57: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142026d76: mov qword ptr [rax + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v14662;

    // 0x142026d94: mov dword ptr [rbp - 0xb8], r15d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0xe;

    // 0x142026da2: cmp dword ptr [rbp - 0x100], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142026ddb: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142026de2: cmp r10d, 0xe
    *(bytes<0>*)<sym> = 0x0;

    // 0x142026deb: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142026e03: mov dword ptr [rdx + r11], r15d
    *(uint8_t*)0x7fff001fedb3 = t804;
    *(uint8_t*)0x7fff001fedb2 = t805;
    *(uint8_t*)0x7fff001fedb1 = t806;
    *(uint32_t*)0x7fff001fedb0 = v11032;

    // 0x142026e22: cmp dword ptr [rbp - 0xb8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142026e41: mov dword ptr [rdx + r8], r10d
    *(uint8_t*)0x7fff001fedb3 = 0x31;
    *(uint8_t*)0x7fff001fedb2 = 0xb5;
    *(uint8_t*)0x7fff001fedb1 = 0xde;
    *(uint32_t*)0x7fff001fedb0 = 0x31b5decd;

    // 0x142026f85: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc2;
    *(uint8_t*)0x7fff001fee46 = 0xd;
    *(uint8_t*)0x7fff001fee45 = 0x7a;
    *(uint8_t*)0x7fff001fee44 = 0x1b;
    *(uint8_t*)0x7fff001fee43 = 0x5a;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0x2a;
    *(uint64_t*)0x7fff001fee40 = v15264;

    // 0x142026f90: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0xff;
    *(uint64_t*)0x7fff001fee48 = v15277;

    // 0x142026f9b: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t871;
    *(uint8_t*)0x7fff001fee76 = t872;
    *(uint8_t*)0x7fff001fee75 = t873;
    *(uint8_t*)0x7fff001fee74 = t874;
    *(uint8_t*)0x7fff001fee73 = t875;
    *(uint8_t*)0x7fff001fee72 = t876;
    *(uint8_t*)0x7fff001fee71 = t877;
    *(uint64_t*)0x7fff001fee70 = v15290;

    // 0x142026fa6: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t878;
    *(uint8_t*)0x7fff001fef2e = t879;
    *(uint8_t*)0x7fff001fef2d = t880;
    *(uint8_t*)0x7fff001fef2c = t881;
    *(uint8_t*)0x7fff001fef2b = t882;
    *(uint8_t*)0x7fff001fef2a = t883;
    *(uint8_t*)0x7fff001fef29 = t884;
    *(uint64_t*)0x7fff001fef28 = v15303;

    // 0x142026fb1: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xaf;
    *(uint8_t*)0x7fff001fef36 = 0x80;
    *(uint8_t*)0x7fff001fef35 = 0x68;
    *(uint8_t*)0x7fff001fef34 = 0x9b;
    *(uint8_t*)0x7fff001fef33 = 0x3e;
    *(uint8_t*)0x7fff001fef32 = 0xaf;
    *(uint8_t*)0x7fff001fef31 = 0xcd;
    *(uint64_t*)0x7fff001fef30 = v15316;

    // 0x142026fbf: mov qword ptr [r13 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v15329;

    // 0x142026fc6: mov qword ptr [r13 + 0x128], r14
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15082;

    // 0x142026fcd: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t885;
    *(uint8_t*)0x7fff001fef96 = t886;
    *(uint8_t*)0x7fff001fef95 = t887;
    *(uint8_t*)0x7fff001fef94 = t888;
    *(uint8_t*)0x7fff001fef93 = t889;
    *(uint8_t*)0x7fff001fef92 = t890;
    *(uint8_t*)0x7fff001fef91 = t891;
    *(uint64_t*)0x7fff001fef90 = v15238;

    // 0x1420270a6: movzx eax, r15b
    *(bytes<0>*)<sym> = t892;
    *(bytes<0>*)<sym> = t893;

    // 0x1420270d3: mov qword ptr [r13 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t894;
    *(uint8_t*)0x7fff001fefb6 = t895;
    *(uint8_t*)0x7fff001fefb5 = t896;
    *(uint8_t*)0x7fff001fefb4 = t897;
    *(uint8_t*)0x7fff001fefb3 = t898;
    *(uint8_t*)0x7fff001fefb2 = t899;
    *(uint8_t*)0x7fff001fefb1 = t900;
    *(uint64_t*)0x7fff001fefb0 = v15596;

    // 0x1420270ea: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x8f;
    *(uint8_t*)0x7fff001fefde = 0x49;
    *(uint8_t*)0x7fff001fefdd = 0xab;
    *(uint8_t*)0x7fff001fefdc = 0x29;
    *(uint8_t*)0x7fff001fefdb = 0x90;
    *(uint8_t*)0x7fff001fefda = 0x79;
    *(uint8_t*)0x7fff001fefd9 = 0x1a;
    *(uint64_t*)0x7fff001fefd8 = v15621;

    // 0x14202716d: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xca;
    *(uint8_t*)0x7fff001fefe6 = 0x9a;
    *(uint8_t*)0x7fff001fefe5 = 0x29;
    *(uint8_t*)0x7fff001fefe4 = 0x3;
    *(uint8_t*)0x7fff001fefe3 = 0xab;
    *(uint8_t*)0x7fff001fefe2 = 0x25;
    *(uint8_t*)0x7fff001fefe1 = 0x2f;
    *(uint64_t*)0x7fff001fefe0 = v15772;

    // 0x1403d96e1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1403d96e6;

    // 0x1403d96ee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1403d96f2;

    // 0xaf80689b3eafd931: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = 0x3f;
```
