# Devirtualized pseudocode — chain driver_14045ac91

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045ac91` |
| seed | `0xe4c30f8a19c7bc75` |
| insns_emulated | `2586` |
| expected_insns | `2525` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404417b1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2297 |
| raw mem_writes | 2377 |
| stmts after lifting | 4674 |
| constant-only writes before fold | 3063 |
| constant-only writes after fold  | 3063 |
| byte-stores coalesced | 243 |
| stmts killed by DCE | 2295 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5929 ^ v5925)
    t2 = (v5931 * v5925)
    t3 = (v5942 >> 0x3c)
    t4 = (v5951 >> 0x20)
    t5 = (v5953 >> (zext<64>(extract<7:0>(v5944)) & 0x3f))
    t6 = (v5960 ^ v5938)
    t7 = (v5977 * v5925)
    t8 = (v5990 ^ v5988)
    t9 = (v5992 * v5988)
   t10 = (v6003 >> 0x3c)
   t11 = (v6012 >> 0x20)
   t12 = (v6014 >> (zext<64>(extract<7:0>(v6005)) & 0x3f))
   t13 = (v6021 ^ v5999)
   t14 = (v6028 * v5988)
   t15 = (v5984 ^ v6035)
   t16 = (v6046 ^ v6039)
   t17 = (v6057 ^ v6055)
   t18 = (v6059 * v6055)
   t19 = (v6070 >> 0x3c)
   t20 = (v6079 >> 0x20)
   t21 = (v6081 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
   t22 = (v6088 ^ v6066)
   t23 = (v6095 * v6055)
   t24 = (v6102 ^ v6035)
   t25 = (v6115 ^ v6113)
   t26 = (v6117 * v6113)
   t27 = (v6128 >> 0x3c)
   t28 = (v6137 >> 0x20)
   t29 = (v6139 >> (zext<64>(extract<7:0>(v6130)) & 0x3f))
   t30 = (v6153 ^ v6106)
   t31 = (v6155 | v6048)
   t32 = (v6146 ^ v6124)
   t33 = (v6169 * v6113)
   t34 = (v6176 ^ v6035)
   t35 = (v6187 ^ v6180)
   t36 = (v6189 | v6162)
   t37 = concat(0x0, ((v6236 == 1) ? 0x1 : 0x0))
   t38 = (v6244 ^ v6242)
   t39 = (v6246 * v6242)
   t40 = (v6257 >> 0x3c)
   t41 = (v6266 >> 0x20)
   t42 = (v6268 >> (zext<64>(extract<7:0>(v6259)) & 0x3f))
   t43 = (v6275 ^ v6253)
   t44 = (v6289 * v6242)
   t45 = (v6296 ^ v6035)
   t46 = (v6307 - v5365)
   t47 = (v6349 + v6341)
   t48 = (v5927 - v6412)
   t49 = (v6412 + v6506)
   t50 = (v6512 - v6506)
   t51 = (v6442 - v6506)
   t52 = zext<?>(v6607)
   t53 = zext<?>(v6610)
   t54 = zext<?>(v6618)
   t55 = zext<?>(v6629)
   t56 = zext<?>(v6634)
   t57 = zext<?>(v6642)
   t58 = zext<?>(v6651)
   t59 = zext<?>(v6654)
   t60 = zext<?>(v6663)
   t61 = (v6671 >> 0x1d)
   t62 = (v6680 >> 0x1c)
   t63 = zext<?>(v6689)
   t64 = concat(0x0, ((v6706 == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, (((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v6731)
   t67 = zext<?>(v6742)
   t68 = zext<?>(v6747)
   t69 = zext<?>(v6756)
   t70 = (v6757 << 0x1d)
   t71 = (v6664 | v6767)
   t72 = zext<?>(v6783)
   t73 = zext<?>(v6791)
   t74 = (v6801 >> 0x3a)
   t75 = (v6810 >> 0x39)
   t76 = concat(extract<63:8>(v6812), (extract<7:0>(v6812) & 0x19))
   t77 = concat(0x13d932, ((v6828 == 1) ? 0x1 : 0x0))
   t78 = concat(extract<63:8>(v6732), ((v6841 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, (((v6706 == 1) ? 0x1 : 0x0) & ((v6841 == 1) ? 0x1 : 0x0)))
   t80 = concat(0x0, ((((v6706 == 1) ? 0x1 : 0x0) & ((v6841 == 1) ? 0x1 : 0x0)) | ((v6828 == 1) ? 0x1 : 0x0)))
   t81 = zext<?>(v6859)
   t82 = concat(extract<63:8>(v6732), ((v6866 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, ((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6866 == 1) ? 0x1 : 0x0)))
   t84 = concat(extract<63:8>(v6732), (((~(v6879) & ~(v6883)) == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v6732), ((((~(v6879) & ~(v6883)) == 1) ? 0x1 : 0x0) | ((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6866 == 1) ? 0x1 : 0x0))))
   t86 = concat(extract<63:8>(v6732), (((((~(v6879) & ~(v6883)) == 1) ? 0x1 : 0x0) | ((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6866 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6812) & 0x19)))
   t87 = concat(0x0, (((((v6706 == 1) ? 0x1 : 0x0) & ((v6841 == 1) ? 0x1 : 0x0)) | ((v6828 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6803)))
   t88 = concat(0x0, ((((((v6706 == 1) ? 0x1 : 0x0) & ((v6841 == 1) ? 0x1 : 0x0)) | ((v6828 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6803)) - (((((~(v6879) & ~(v6883)) == 1) ? 0x1 : 0x0) | ((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6866 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6812) & 0x19))))
   t89 = concat(0x0, (((((((v6706 == 1) ? 0x1 : 0x0) & ((v6841 == 1) ? 0x1 : 0x0)) | ((v6828 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6803)) - (((((~(v6879) & ~(v6883)) == 1) ? 0x1 : 0x0) | ((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6866 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6812) & 0x19))) + 0xc))
   t90 = zext<?>(v6944)
   t91 = (v6945 << 0x3a)
   t92 = (v6774 & v6954)
   t93 = (v6956 | v6947)
   t94 = (v7009 - v6963)
   t95 = (v7019 + v6963)
   t96 = (v7042 - v6963)
   t97 = (v7052 + v6963)
   t98 = concat(extract<63:8>(v7323), 0x0)
   t99 = (v7432 - v7425)
  t100 = (v7442 + v7425)
  t101 = (v7552 * v7554)
  t102 = (v7560 & v7562)
  t103 = (v7564 + v7564)
  t104 = (v7556 + v7562)
  t105 = (v7579 - v7571)
  t106 = (v7562 >> 0x24)
  t107 = (v7600 >> 0x24)
  t108 = zext<?>(v7609)
  t109 = (v7619 - v7621)
  t110 = (v7635 & v7637)
  t111 = (v7581 & v7637)
  t112 = (v7591 >> 0x25)
  t113 = (v7660 >> 0x25)
  t114 = zext<?>(v7677)
  t115 = (v7583 & v7637)
  t116 = zext<?>(v7701)
  t117 = (v7702 << 0x25)
  t118 = (v7721 | v7686)
  t119 = (v7631 + v7621)
  t120 = (v7743 - v7735)
  t121 = (v7556 - v7735)
  t122 = (v7840 - v7842)
  t123 = (v7728 - v7842)
  t124 = (v7842 + v7854)
  t125 = (v7858 - v7854)
  t126 = (v7844 - v7854)
  t127 = (v6300 - v7985)
  t128 = (v8033 + v8025)
  t129 = (v9533 ^ v9529)
  t130 = (v9535 * v9529)
  t131 = (v9546 >> 0x3c)
  t132 = (v9555 >> 0x20)
  t133 = (v9557 >> (zext<64>(extract<7:0>(v9548)) & 0x3f))
  t134 = (v9564 ^ v9542)
  t135 = (v9582 * v9529)
  t136 = (v9595 ^ v9593)
  t137 = (v9597 * v9593)
  t138 = (v9608 >> 0x3c)
  t139 = (v9617 >> 0x20)
  t140 = (v9619 >> (zext<64>(extract<7:0>(v9610)) & 0x3f))
  t141 = (v9626 ^ v9604)
  t142 = (v9633 * v9593)
  t143 = (v9589 ^ v9640)
  t144 = (v9653 ^ v9651)
  t145 = (v9655 * v9651)
  t146 = (v9666 >> 0x3c)
  t147 = (v9675 >> 0x20)
  t148 = (v9677 >> (zext<64>(extract<7:0>(v9668)) & 0x3f))
  t149 = (v9691 ^ v9644)
  t150 = (v9684 ^ v9662)
  t151 = (v9700 * v9651)
  t152 = (v9707 ^ v9640)
  t153 = (v9718 ^ v9711)
  t154 = (v9720 | v9693)
  t155 = concat(0x0, ((v9798 == 1) ? 0x1 : 0x0))
  t156 = (v9804 ^ v9802)
  t157 = (v9808 * v9802)
  t158 = (v9819 >> 0x3c)
  t159 = (v9828 >> 0x20)
  t160 = (v9830 >> (zext<64>(extract<7:0>(v9821)) & 0x3f))
  t161 = (v9837 ^ v9815)
  t162 = (v9844 * v9802)
  t163 = (v9851 ^ v9640)
  t164 = concat(0x0, ((v9884 == 1) ? 0x1 : 0x0))
  t165 = (v9892 ^ v9890)
  t166 = (v9894 * v9890)
  t167 = (v9905 >> 0x3c)
  t168 = (v9914 >> 0x20)
  t169 = (v9916 >> (zext<64>(extract<7:0>(v9907)) & 0x3f))
  t170 = (v9923 ^ v9901)
  t171 = (v9950 * v9890)
  t172 = (v9957 ^ v9640)
  t173 = (v9984 + v9976)
  t174 = (v10499 ^ v10495)
  t175 = (v10501 * v10495)
  t176 = (v10512 >> 0x3c)
  t177 = (v10521 >> 0x20)
  t178 = (v10523 >> (zext<64>(extract<7:0>(v10514)) & 0x3f))
  t179 = (v10530 ^ v10508)
  t180 = (v10546 ^ v10544)
  t181 = (v10548 * v10544)
  t182 = (v10559 >> 0x3c)
  t183 = (v10568 >> 0x20)
  t184 = (v10570 >> (zext<64>(extract<7:0>(v10561)) & 0x3f))
  t185 = (v10537 * v10495)
  t186 = (v10577 ^ v10555)
  t187 = (v10588 * v10544)
  t188 = (v10595 ^ v10584)
  t189 = concat(0x0, ((v10671 == 1) ? 0x1 : 0x0))
  t190 = (v10677 ^ v10675)
  t191 = (v10679 * v10675)
  t192 = (v10690 >> 0x3c)
  t193 = (v10699 >> 0x20)
  t194 = (v10701 >> (zext<64>(extract<7:0>(v10692)) & 0x3f))
  t195 = (v10708 ^ v10686)
  t196 = (v10715 * v10675)
  t197 = (v10722 ^ v10584)
  t198 = concat(0x0, ((v10741 == 1) ? 0x1 : 0x0))
  t199 = (v10751 ^ v10749)
  t200 = (v10753 * v10749)
  t201 = (v10764 >> 0x3c)
  t202 = (v10773 >> 0x20)
  t203 = (v10775 >> (zext<64>(extract<7:0>(v10766)) & 0x3f))
  t204 = (v10782 ^ v10760)
  t205 = (v10789 * v10749)
  t206 = zext<?>(v10800)
  t207 = concat(extract<63:8>(v10801), (((v10671 == 1) ? 0x1 : 0x0) & ((v10741 == 1) ? 0x1 : 0x0)))
  t208 = concat(extract<63:8>(v10801), 0x0)
  t209 = (v10796 ^ v10584)
  t210 = concat(0x0, ((v10839 == 1) ? 0x1 : 0x0))
  t211 = (v10845 ^ v10843)
  t212 = (v10847 * v10843)
  t213 = (v10858 >> 0x3c)
  t214 = (v10854 >> 0x20)
  t215 = (v10869 >> (zext<64>(extract<7:0>(v10862)) & 0x3f))
  t216 = (v10876 ^ v10860)
  t217 = (v10883 * v10843)
  t218 = (v10890 ^ v10584)
  t219 = (v10935 + v10927)
  t220 = (v11018 - v11020)
  t221 = (v11093 + v11020)
  t222 = concat(0x0, (((v10839 == 1) ? 0x1 : 0x0) & ((v10741 == 1) ? 0x1 : 0x0)))
  t223 = (v11510 + v10894)
  t224 = (v11548 + v11540)
  t225 = zext<?>(v11842)
  t226 = zext<?>(v11903)
  t227 = zext<?>(v11994)
  t228 = zext<?>(v12055)
  t229 = zext<?>(v12086)
  t230 = zext<?>(v12117)
  t231 = zext<?>(v12298)
  t232 = zext<?>(v12389)
  t233 = zext<?>(v12450)
  t234 = zext<?>(v12541)
  t235 = (v14805 ^ v14801)
  t236 = (v14807 * v14801)
  t237 = (v14818 >> 0x3c)
  t238 = (v14827 >> 0x20)
  t239 = (v14829 >> (zext<64>(extract<7:0>(v14820)) & 0x3f))
  t240 = (v14836 ^ v14814)
  t241 = (v14852 ^ v14850)
  t242 = (v14854 * v14850)
  t243 = (v14865 >> 0x3c)
  t244 = (v14874 >> 0x20)
  t245 = (v14876 >> (zext<64>(extract<7:0>(v14867)) & 0x3f))
  t246 = (v14843 * v14801)
  t247 = (v14883 ^ v14861)
  t248 = (v14894 * v14850)
  t249 = (v14901 ^ v14890)
  t250 = concat(0x0, ((v14977 == 1) ? 0x1 : 0x0))
  t251 = (v14983 ^ v14981)
  t252 = (v14985 * v14981)
  t253 = (v14996 >> 0x3c)
  t254 = (v15005 >> 0x20)
  t255 = (v15007 >> (zext<64>(extract<7:0>(v14998)) & 0x3f))
  t256 = (v15014 ^ v14992)
  t257 = (v15021 * v14981)
  t258 = (v15028 ^ v14890)
  t259 = concat(0x0, ((v15047 == 1) ? 0x1 : 0x0))
  t260 = (v15057 ^ v15055)
  t261 = (v15059 * v15055)
  t262 = (v15070 >> 0x3c)
  t263 = (v15079 >> 0x20)
  t264 = (v15081 >> (zext<64>(extract<7:0>(v15072)) & 0x3f))
  t265 = (v15088 ^ v15066)
  t266 = (v15095 * v15055)
  t267 = zext<?>(v15106)
  t268 = concat(extract<63:8>(v15107), (((v14977 == 1) ? 0x1 : 0x0) & ((v15047 == 1) ? 0x1 : 0x0)))
  t269 = concat(extract<63:8>(v15107), 0x0)
  t270 = (v15102 ^ v14890)
  t271 = concat(0x0, ((v15145 == 1) ? 0x1 : 0x0))
  t272 = (v15151 ^ v15149)
  t273 = (v15153 * v15149)
  t274 = (v15164 >> 0x3c)
  t275 = (v15160 >> 0x20)
  t276 = (v15175 >> (zext<64>(extract<7:0>(v15168)) & 0x3f))
  t277 = (v15182 ^ v15166)
  t278 = (v15189 * v15149)
  t279 = (v15196 ^ v14890)
  t280 = (v15207 - v14304)
  t281 = (v15209 - v14564)
  t282 = (v15241 + v15233)
  t283 = concat(0x0, (((v15145 == 1) ? 0x1 : 0x0) & ((v15047 == 1) ? 0x1 : 0x0)))
  t284 = (v15816 + v15200)
  t285 = (v15854 + v15846)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2056)
  t315 = extract<55:48>(v2056)
  t316 = extract<47:40>(v2056)
  t317 = extract<39:32>(v2056)
  t318 = extract<31:24>(v2056)
  t319 = extract<23:16>(v2056)
  t320 = extract<15:8>(v2056)
  t321 = extract<63:56>(v2051)
  t322 = extract<55:48>(v2051)
  t323 = extract<47:40>(v2051)
  t324 = extract<39:32>(v2051)
  t325 = extract<31:24>(v2051)
  t326 = extract<23:16>(v2051)
  t327 = extract<15:8>(v2051)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2055)
  t336 = extract<55:48>(v2055)
  t337 = extract<47:40>(v2055)
  t338 = extract<39:32>(v2055)
  t339 = extract<31:24>(v2055)
  t340 = extract<23:16>(v2055)
  t341 = extract<15:8>(v2055)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v2403)
  t350 = extract<55:48>(v2403)
  t351 = extract<47:40>(v2403)
  t352 = extract<39:32>(v2403)
  t353 = extract<31:24>(v2403)
  t354 = extract<23:16>(v2403)
  t355 = extract<15:8>(v2403)
  t356 = extract<63:56>(v2059)
  t357 = extract<55:48>(v2059)
  t358 = extract<47:40>(v2059)
  t359 = extract<39:32>(v2059)
  t360 = extract<31:24>(v2059)
  t361 = extract<23:16>(v2059)
  t362 = extract<15:8>(v2059)
  t363 = extract<63:56>(v2049)
  t364 = extract<55:48>(v2049)
  t365 = extract<47:40>(v2049)
  t366 = extract<39:32>(v2049)
  t367 = extract<31:24>(v2049)
  t368 = extract<23:16>(v2049)
  t369 = extract<15:8>(v2049)
  t370 = extract<63:56>(v2805)
  t371 = extract<55:48>(v2805)
  t372 = extract<47:40>(v2805)
  t373 = extract<39:32>(v2805)
  t374 = extract<31:24>(v2805)
  t375 = extract<23:16>(v2805)
  t376 = extract<15:8>(v2805)
  t377 = extract<63:56>(v2939)
  t378 = extract<55:48>(v2939)
  t379 = extract<47:40>(v2939)
  t380 = extract<39:32>(v2939)
  t381 = extract<31:24>(v2939)
  t382 = extract<23:16>(v2939)
  t383 = extract<15:8>(v2939)
  t384 = extract<63:56>(v2952)
  t385 = extract<55:48>(v2952)
  t386 = extract<47:40>(v2952)
  t387 = extract<39:32>(v2952)
  t388 = extract<31:24>(v2952)
  t389 = extract<23:16>(v2952)
  t390 = extract<15:8>(v2952)
  t391 = extract<63:56>(v2978)
  t392 = extract<55:48>(v2978)
  t393 = extract<47:40>(v2978)
  t394 = extract<39:32>(v2978)
  t395 = extract<31:24>(v2978)
  t396 = extract<23:16>(v2978)
  t397 = extract<15:8>(v2978)
  t398 = extract<63:56>(v3004)
  t399 = extract<55:48>(v3004)
  t400 = extract<47:40>(v3004)
  t401 = extract<39:32>(v3004)
  t402 = extract<31:24>(v3004)
  t403 = extract<23:16>(v3004)
  t404 = extract<15:8>(v3004)
  t405 = extract<63:56>(v3017)
  t406 = extract<55:48>(v3017)
  t407 = extract<47:40>(v3017)
  t408 = extract<39:32>(v3017)
  t409 = extract<31:24>(v3017)
  t410 = extract<23:16>(v3017)
  t411 = extract<15:8>(v3017)
  t412 = extract<63:56>(v6586)
  t413 = extract<55:48>(v6586)
  t414 = extract<47:40>(v6586)
  t415 = extract<39:32>(v6586)
  t416 = extract<31:24>(v6586)
  t417 = extract<23:16>(v6586)
  t418 = extract<15:8>(v6586)
  t419 = extract<31:0>(v6605)
  t420 = (v6607 & 0x37d7a8)
  t421 = (v6610 + v6610)
  t422 = extract<31:0>((v6605 + v6627))
  t423 = (v6629 & 0x1fffffff)
  t424 = -(v6618)
  t425 = extract<31:0>((v6605 + v6643))
  t426 = (v6651 + 0x1037d7a8)
  t427 = (v6654 & 0x1fffffff)
  t428 = (extract<31:0>(v6682) & 0x7b265dd)
  t429 = (v6634 - 0x1037d7a8)
  t430 = (v6663 - v6634)
  t431 = (extract<31:0>(v6673) + extract<31:0>(v6712))
  t432 = extract<31:0>((v6732 + v6740))
  t433 = (v6742 - v6689)
  t434 = (v6747 - extract<31:0>(v6729))
  t435 = (v6742 & 0x1fffffff)
  t436 = (v6756 & 0x1fffffff)
  t437 = (v6783 - 0x13d932ee)
  t438 = (v6731 & 0x1fffffff)
  t439 = (v6689 + extract<31:0>(v6729))
  t440 = (v6791 - v6783)
  t441 = (((((((v6706 == 1) ? 0x1 : 0x0) & ((v6841 == 1) ? 0x1 : 0x0)) | ((v6828 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6803)) - (((((~(v6879) & ~(v6883)) == 1) ? 0x1 : 0x0) | ((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6866 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6812) & 0x19))) + 0xc)
  t442 = zext<?>(v6943)
  t443 = extract<63:56>(v7023)
  t444 = extract<55:48>(v7023)
  t445 = extract<47:40>(v7023)
  t446 = extract<39:32>(v7023)
  t447 = extract<31:24>(v7023)
  t448 = extract<23:16>(v7023)
  t449 = extract<15:8>(v7023)
  t450 = extract<63:56>(v7310)
  t451 = extract<55:48>(v7310)
  t452 = extract<47:40>(v7310)
  t453 = extract<39:32>(v7310)
  t454 = extract<31:24>(v7310)
  t455 = extract<23:16>(v7310)
  t456 = extract<15:8>(v7310)
  t457 = extract<63:56>(v7323)
  t458 = extract<55:48>(v7323)
  t459 = extract<47:40>(v7323)
  t460 = extract<39:32>(v7323)
  t461 = extract<31:24>(v7323)
  t462 = extract<23:16>(v7323)
  t463 = extract<15:8>(v7323)
  t464 = extract<63:56>(v7056)
  t465 = extract<55:48>(v7056)
  t466 = extract<47:40>(v7056)
  t467 = extract<39:32>(v7056)
  t468 = extract<31:24>(v7056)
  t469 = extract<23:16>(v7056)
  t470 = extract<15:8>(v7056)
  t471 = extract<63:56>(v7446)
  t472 = extract<55:48>(v7446)
  t473 = extract<47:40>(v7446)
  t474 = extract<39:32>(v7446)
  t475 = extract<31:24>(v7446)
  t476 = extract<23:16>(v7446)
  t477 = extract<15:8>(v7446)
  t478 = (extract<31:0>(v7593) & extract<31:0>(v7602))
  t479 = (v7646 - v7639)
  t480 = ((extract<31:0>(v7662) + extract<31:0>(v7653)) + zext<?>(v7671))
  t481 = (v7646 - v7686)
  t482 = (v7677 - (v7609 + zext<?>(v7695)))
  t483 = extract<63:56>(v7821)
  t484 = extract<55:48>(v7821)
  t485 = extract<47:40>(v7821)
  t486 = extract<39:32>(v7821)
  t487 = extract<31:24>(v7821)
  t488 = extract<23:16>(v7821)
  t489 = extract<15:8>(v7821)
  t490 = extract<63:56>(v7944)
  t491 = extract<55:48>(v7944)
  t492 = extract<47:40>(v7944)
  t493 = extract<39:32>(v7944)
  t494 = extract<31:24>(v7944)
  t495 = extract<23:16>(v7944)
  t496 = extract<15:8>(v7944)
  t497 = extract<63:56>(v8345)
  t498 = extract<55:48>(v8345)
  t499 = extract<47:40>(v8345)
  t500 = extract<39:32>(v8345)
  t501 = extract<31:24>(v8345)
  t502 = extract<23:16>(v8345)
  t503 = extract<15:8>(v8345)
  t504 = extract<63:56>(v8387)
  t505 = extract<55:48>(v8387)
  t506 = extract<47:40>(v8387)
  t507 = extract<39:32>(v8387)
  t508 = extract<31:24>(v8387)
  t509 = extract<23:16>(v8387)
  t510 = extract<15:8>(v8387)
  t511 = extract<63:56>(v8572)
  t512 = extract<55:48>(v8572)
  t513 = extract<47:40>(v8572)
  t514 = extract<39:32>(v8572)
  t515 = extract<31:24>(v8572)
  t516 = extract<23:16>(v8572)
  t517 = extract<15:8>(v8572)
  t518 = extract<63:56>(v8611)
  t519 = extract<55:48>(v8611)
  t520 = extract<47:40>(v8611)
  t521 = extract<39:32>(v8611)
  t522 = extract<31:24>(v8611)
  t523 = extract<23:16>(v8611)
  t524 = extract<15:8>(v8611)
  t525 = (v9862 - v9869)
  t526 = (v10649 - v10656)
  t527 = (v10726 - v10733)
  t528 = ((v10741 == 1) ? 0x1 : 0x0)
  t529 = extract<31:0>(v10673)
  t530 = (v10817 - v10824)
  t531 = extract<63:56>(v11097)
  t532 = extract<55:48>(v11097)
  t533 = extract<47:40>(v11097)
  t534 = extract<39:32>(v11097)
  t535 = extract<31:24>(v11097)
  t536 = extract<23:16>(v11097)
  t537 = extract<15:8>(v11097)
  t538 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7953, v7954, v7955, v7956, v7957, v7958, v7959, v7960)
  t539 = concat(v11199, v11200, v11201, v11202, v11203, v11204, v11205, v11206, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t540 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t541 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t542 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v7711, v7712, v7713, v7714, v7715, v7716, v7717, v7718)
  t543 = concat(v7455, v7456, v7457, v7458, v7459, v7460, v7461, v7462, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t544 = concat(v11119, v11120, v11121, v11122, v11123, v11124, v11125, v11126, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t545 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t546 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7326, v7327, v7328, v7329, v7330, v7331, v7332, v7333)
  t547 = concat(v7313, v7314, v7315, v7316, v7317, v7318, v7319, v7320, v11108, v11109, v11110, v11111, v11112, v11113, v11114, v11115)
  t548 = extract<63:56>(v11752)
  t549 = extract<55:48>(v11752)
  t550 = extract<47:40>(v11752)
  t551 = extract<39:32>(v11752)
  t552 = extract<31:24>(v11752)
  t553 = extract<23:16>(v11752)
  t554 = extract<15:8>(v11752)
  t555 = extract<63:56>(v12693)
  t556 = extract<55:48>(v12693)
  t557 = extract<47:40>(v12693)
  t558 = extract<39:32>(v12693)
  t559 = extract<31:24>(v12693)
  t560 = extract<23:16>(v12693)
  t561 = extract<15:8>(v12693)
  t562 = extract<63:56>(v12917)
  t563 = extract<55:48>(v12917)
  t564 = extract<47:40>(v12917)
  t565 = extract<39:32>(v12917)
  t566 = extract<31:24>(v12917)
  t567 = extract<23:16>(v12917)
  t568 = extract<15:8>(v12917)
  t569 = (v14955 - v14962)
  t570 = (v15032 - v15039)
  t571 = ((v15047 == 1) ? 0x1 : 0x0)
  t572 = extract<31:0>(v14979)
  t573 = (v15123 - v15130)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14284f0d0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405b156f: mov rbp, rsp
    rbp = v2770;

    // 0x1405b1579: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1405b1584: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1405b158d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1405b1595: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1405b15aa: mov rsi, rax
    rsi = v2824;

    // 0x1405b15cd: mov r10, r11
    r10 = v2865;

    // 0x1405b15e4: mov rax, r10
    rax = v2896;

    // 0x1405b15e7: imul rax, rcx
    rax = v2904;

    // 0x1405b15ff: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1405b1608: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1405b1617: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1405b1623: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1405b1632: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1405b163e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1405b164d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1405b166a: mov rdx, rcx
    rdx = v3030;

    // 0x1405b166d: mov r9, rcx
    r9 = v3030;

    // 0x1405b1670: xor rdx, rax
    rdx = v3032;

    // 0x1405b1677: mov rcx, rdx
    rcx = v3045;

    // 0x1405b167e: mov rsi, rdx
    rsi = v3045;

    // 0x1405b1699: mov rdi, r9
    rdi = v3036;

    // 0x1405b169c: xor rdi, rdx
    rdi = v3085;

    // 0x1405b16a3: mov rcx, rdi
    rcx = v3096;

    // 0x1405b16aa: mov rax, rdi
    rax = v3096;

    // 0x1405b16c8: mov rdi, r9
    rdi = v3036;

    // 0x1405b16cf: xor rdi, rdx
    rdi = v3143;

    // 0x1405b16d6: mov rcx, rdi
    rcx = v3165;

    // 0x1405b16dd: mov rbx, rdi
    rbx = v3165;

    // 0x1405b16fb: mov rdi, rsi
    rdi = v3081;

    // 0x1405b1738: or rdx, rcx
    rdx = v3196;

    // 0x1405b1749: mov rax, r9
    rax = v3036;

    // 0x1405b174c: xor rax, rdx
    rax = v3288;

    // 0x1405b1753: mov rcx, rax
    rcx = v3299;

    // 0x1405b1761: mov r12, rax
    r12 = v3299;

    // 0x1405b1793: imul rax, r9
    rax = v3378;

    // 0x1405b17a3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2850;

    // 0x1405b17a7: imul r14, rdi
    r14 = v3392;

    // 0x1405b17c5: mov r12, r13
    r12 = v2820;

    // 0x1405b17e0: imul rsi, r9
    rsi = v3466;

    // 0x1405b17ed: mov r13, r8
    r13 = v2818;

    // 0x1405b17f3: mov r8, rdi
    r8 = v3416;

    // 0x1405b17f6: imul rdx, rdi
    rdx = v3480;

    // 0x1405b1812: mov rdx, rbx
    rdx = v3524;

    // 0x1405b1815: sub rdx, rax
    rdx = v3526;

    // 0x1405b1818: imul rdx, r9
    rdx = v3528;

    // 0x1405b1823: mov rsi, r14
    rsi = v3540;

    // 0x1405b1826: sub rsi, rax
    rsi = v3542;

    // 0x1405b1829: add rax, rdx
    rax = v3536;

    // 0x1405b182f: imul rsi, rdi
    rsi = v3560;

    // 0x1405b1854: imul rdx, r9
    rdx = v3598;

    // 0x1405b1864: imul rcx, rdi
    rcx = v3612;

    // 0x1405b1879: mov rdx, rbx
    rdx = v3524;

    // 0x1405b187c: sub rdx, rax
    rdx = v3652;

    // 0x1405b187f: imul rdx, r9
    rdx = v3654;

    // 0x1405b1883: mov rsi, r14
    rsi = v3540;

    // 0x1405b1886: sub rsi, rax
    rsi = v3666;

    // 0x1405b1889: lea rbx, [rdx + rax]
    rbx = v3662;

    // 0x1405b1890: imul rsi, rdi
    rsi = v3678;

    // 0x1405b18ff: mov rax, r15
    rax = v3254;

    // 0x1405b1913: imul rax, r9
    rax = v3856;

    // 0x1405b191e: imul r10, r8
    r10 = v3868;

    // 0x1405b1937: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2820;

    // 0x1405b194f: imul rdx, r9
    rdx = v3922;

    // 0x1405b195f: imul rcx, r8
    rcx = v3936;

    // 0x1405b1998: imul r15, r9
    r15 = v4006;

    // 0x1405b19a3: imul rcx, r8
    rcx = v4037;

    // 0x1405b19e4: mov r11, r13
    r11 = v3496;

    // 0x1405b19f5: add r15, rdx
    r15 = v4143;

    // 0x1405b1a06: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2965;

    // 0x1405b1a14: mov rax, rdx
    rax = v4167;

    // 0x1405b1a17: mov rdi, rdx
    rdi = v4167;

    // 0x1405b1a28: mov rsi, rax
    rsi = v4208;

    // 0x1405b1a32: mov rsi, rdi
    rsi = v4182;

    // 0x1405b1a5a: or rcx, rax
    rcx = v4276;

    // 0x1405b1a64: mov rsi, r13
    rsi = v4290;

    // 0x1405b1a6a: imul rsi, r9
    rsi = v4294;

    // 0x1405b1a7b: imul rax, r8
    rax = v4316;

    // 0x1405b1a7f: mov r14, rax
    r14 = v4324;

    // 0x1405b1a9e: mov rax, r8
    rax = v4334;

    // 0x1405b1abd: mov r15, r8
    r15 = v4388;

    // 0x1405b1aca: mov r8, rbx
    r8 = v4165;

    // 0x1405b1ad4: mov rcx, r8
    rcx = v4408;

    // 0x1405b1adb: mov rax, r8
    rax = v4408;

    // 0x1405b1aef: mov r10, rbx
    r10 = v4165;

    // 0x1405b1af9: mov rcx, r10
    rcx = v4448;

    // 0x1405b1b00: mov r9, r10
    r9 = v4448;

    // 0x1405b1b32: mov rdi, rbx
    rdi = v4165;

    // 0x1405b1b3c: mov rcx, rdi
    rcx = v4526;

    // 0x1405b1b43: mov r8, rdi
    r8 = v4526;

    // 0x1405b1b79: mov rdi, rbx
    rdi = v4165;

    // 0x1405b1b83: mov rcx, rdi
    rcx = v4617;

    // 0x1405b1b8a: mov r8, rdi
    r8 = v4617;

    // 0x1405b1bc3: add r15, r13
    r15 = v4708;

    // 0x1405b1bda: mov r14, qword ptr [rbp - 0x40]
    r14 = v2820;

    // 0x1405b1c0e: mov r11, qword ptr [rbp - 8]
    r11 = v4066;

    // 0x1405b1c16: add rcx, rdx
    rcx = v4791;

    // 0x1405b1c2a: mov rsi, rbx
    rsi = v4165;

    // 0x1405b1c34: mov rcx, rsi
    rcx = v4835;

    // 0x1405b1c3b: mov rdx, rsi
    rdx = v4835;

    // 0x1405b1c52: mov rdi, rbx
    rdi = v4165;

    // 0x1405b1c5c: mov rcx, rdi
    rcx = v4882;

    // 0x1405b1c63: mov r8, rdi
    r8 = v4882;

    // 0x1405b1c78: mov r10, r8
    r10 = v4922;

    // 0x1405b1c85: mov rsi, rbx
    rsi = v4165;

    // 0x1405b1c8f: mov rcx, rsi
    rcx = v4939;

    // 0x1405b1c96: mov r8, rsi
    r8 = v4939;

    // 0x1405b1cc1: mov rsi, rbx
    rsi = v4165;

    // 0x1405b1ccb: mov rcx, rsi
    rcx = v5006;

    // 0x1405b1cd2: mov r8, rsi
    r8 = v5006;

    // 0x1405b1d27: mov r8, rbx
    r8 = v4165;

    // 0x1405b1d2a: mov r13, rbx
    r13 = v4165;

    // 0x1405b1d38: mov rcx, r8
    rcx = v5145;

    // 0x1405b1d3f: mov r10, r8
    r10 = v5145;

    // 0x1405b1d6a: mov rdx, rcx
    rdx = v5206;

    // 0x1405b1d7b: mov r8, qword ptr [rbp - 0x38]
    r8 = v3036;

    // 0x1405b1d7f: xor r8, rax
    r8 = v5226;

    // 0x1405b1d86: mov rcx, r8
    rcx = v5237;

    // 0x1405b1d8d: mov rdi, r8
    rdi = v5237;

    // 0x1405b1dad: mov rax, rdi
    rax = v5277;

    // 0x1405b1db0: sub rax, rsi
    rax = v5299;

    // 0x1405b1dc0: imul r15, qword ptr [rbp - 0x20]
    r15 = v5311;

    // 0x1405b1dcf: mov r8, qword ptr [rbp - 0x70]
    r8 = v2991;

    // 0x1405b1dd3: mov rdi, r8
    rdi = v5325;

    // 0x1405b1dd6: xor rdi, rax
    rdi = v5323;

    // 0x1405b1ddd: mov rcx, rdi
    rcx = v5336;

    // 0x1405b1de4: mov rdx, rdi
    rdx = v5336;

    // 0x1405b1dee: add r15, rsi
    r15 = v5319;

    // 0x1405b1e02: mov rsi, r8
    rsi = v5325;

    // 0x1405b1e05: xor rsi, rax
    rsi = v5384;

    // 0x1405b1e0c: mov rcx, rsi
    rcx = v5395;

    // 0x1405b1e13: mov rdi, rsi
    rdi = v5395;

    // 0x1405b1e3e: mov rdi, r8
    rdi = v5325;

    // 0x1405b1e41: mov r10, r8
    r10 = v5325;

    // 0x1405b1e44: xor rdi, r12
    rdi = v5451;

    // 0x1405b1e4b: mov rcx, rdi
    rcx = v5464;

    // 0x1405b1e52: mov r8, rdi
    r8 = v5464;

    // 0x1405b1e76: mov rax, qword ptr [rbp - 0x10]
    rax = v2850;

    // 0x1405b1ea1: mov rdi, r10
    rdi = v5455;

    // 0x1405b1ea4: xor rdi, rsi
    rdi = v5565;

    // 0x1405b1eab: mov rcx, rdi
    rcx = v5576;

    // 0x1405b1eb2: mov r8, rdi
    r8 = v5576;

    // 0x1405b1ee3: mov r8, rsi
    r8 = v5646;

    // 0x1405b1ef4: mov rdi, r10
    rdi = v5455;

    // 0x1405b1ef7: xor rdi, rsi
    rdi = v5666;

    // 0x1405b1efe: mov rcx, rdi
    rcx = v5677;

    // 0x1405b1f05: mov r10, rdi
    r10 = v5677;

    // 0x1405b1f20: mov rcx, r10
    rcx = v5717;

    // 0x1405b1f26: sub rcx, r11
    rcx = v5737;

    // 0x1405b1f4c: sub rdi, rax
    rdi = v5780;

    // 0x1405b1f52: mov rdx, r13
    rdx = v5125;

    // 0x1405b1f5c: mov rcx, rdx
    rcx = v5807;

    // 0x1405b1f63: mov r8, rdx
    r8 = v5807;

    // 0x1405b1f7e: mov rax, qword ptr [rbp - 8]
    rax = v4066;

    // 0x1405b1f90: mov rax, r8
    rax = v5847;

    // 0x1405b1f96: sub rax, r11
    rax = v5893;

    // 0x1405b1f99: sub rax, rsi
    rax = v5901;

    // 0x1405b1f9c: sub rax, rdi
    rax = v5909;

    // 0x1405b1fa9: mov r13, qword ptr [rbp - 0x50]
    r13 = v2805;

    // 0x1405b1fad: mov r9, r13
    r9 = v5927;

    // 0x1405b1fb0: xor r9, r8
    r9 = t1;

    // 0x1405b1fb3: imul r9, r8
    r9 = t2;

    // 0x1405b1fb7: mov rcx, r9
    rcx = v5938;

    // 0x1405b1fba: shr rcx, 0x3c
    rcx = t3;

    // 0x1405b1fbe: mov r10, r9
    r10 = v5938;

    // 0x1405b1fc1: shr r10, 0x20
    r10 = t4;

    // 0x1405b1fc5: shr r10, cl
    r10 = t5;

    // 0x1405b1fd5: xor r10, r9
    r10 = t6;

    // 0x1405b1fd8: imul r10, r8
    r10 = t7;

    // 0x1405b1fe6: mov r9, r13
    r9 = v5927;

    // 0x1405b1fe9: xor r9, r8
    r9 = t8;

    // 0x1405b1fec: imul r9, r8
    r9 = t9;

    // 0x1405b1ff0: mov rcx, r9
    rcx = v5999;

    // 0x1405b1ff3: shr rcx, 0x3c
    rcx = t10;

    // 0x1405b1ff7: mov rax, r9
    rax = v5999;

    // 0x1405b1ffa: shr rax, 0x20
    rax = t11;

    // 0x1405b1ffe: shr rax, cl
    rax = t12;

    // 0x1405b2001: xor rax, r9
    rax = t13;

    // 0x1405b2004: imul rax, r8
    rax = t14;

    // 0x1405b2008: xor r10, rax
    r10 = t15;

    // 0x1405b2015: xor r9, r10
    r9 = t16;

    // 0x1405b2022: mov rbx, r13
    rbx = v5927;

    // 0x1405b2025: xor rbx, r8
    rbx = t17;

    // 0x1405b2028: imul rbx, r8
    rbx = t18;

    // 0x1405b202c: mov rcx, rbx
    rcx = v6066;

    // 0x1405b202f: shr rcx, 0x3c
    rcx = t19;

    // 0x1405b2033: mov r10, rbx
    r10 = v6066;

    // 0x1405b2036: shr r10, 0x20
    r10 = t20;

    // 0x1405b203a: shr r10, cl
    r10 = t21;

    // 0x1405b203d: xor r10, rbx
    r10 = t22;

    // 0x1405b2040: imul r10, r8
    r10 = t23;

    // 0x1405b2044: xor r10, rax
    r10 = t24;

    // 0x1405b2051: mov rbx, r13
    rbx = v5927;

    // 0x1405b2054: xor rbx, r8
    rbx = t25;

    // 0x1405b2057: imul rbx, r8
    rbx = t26;

    // 0x1405b205b: mov rcx, rbx
    rcx = v6124;

    // 0x1405b205e: shr rcx, 0x3c
    rcx = t27;

    // 0x1405b2062: mov r12, rbx
    r12 = v6124;

    // 0x1405b2065: shr r12, 0x20
    r12 = t28;

    // 0x1405b2069: shr r12, cl
    r12 = t29;

    // 0x1405b2076: xor rcx, r10
    rcx = t30;

    // 0x1405b2079: or rcx, r9
    rcx = t31;

    // 0x1405b207c: xor r12, rbx
    r12 = t32;

    // 0x1405b207f: imul r12, r8
    r12 = t33;

    // 0x1405b2083: xor r12, rax
    r12 = t34;

    // 0x1405b2090: xor r8, r12
    r8 = t35;

    // 0x1405b2093: mov r14, qword ptr [rbp - 0x18]
    r14 = v4678;

    // 0x1405b2097: mov r9, qword ptr [rbp - 8]
    r9 = v4066;

    // 0x1405b20a2: mov rbx, r14
    rbx = v6200;

    // 0x1405b20ac: or r8, rcx
    r8 = t36;

    // 0x1405b20af: sete r10b
    r10 = t37;

    // 0x1405b20b3: mov r12, r10
    r12 = v6238;

    // 0x1405b20c0: mov r10, r13
    r10 = v5927;

    // 0x1405b20c3: xor r10, r8
    r10 = t38;

    // 0x1405b20c6: imul r10, r8
    r10 = t39;

    // 0x1405b20ca: mov rcx, r10
    rcx = v6253;

    // 0x1405b20cd: shr rcx, 0x3c
    rcx = t40;

    // 0x1405b20d1: mov r14, r10
    r14 = v6253;

    // 0x1405b20d4: shr r14, 0x20
    r14 = t41;

    // 0x1405b20d8: shr r14, cl
    r14 = t42;

    // 0x1405b20de: xor r14, r10
    r14 = t43;

    // 0x1405b20e1: imul r14, r8
    r14 = t44;

    // 0x1405b20e5: xor r14, rax
    r14 = t45;

    // 0x1405b20e8: mov rax, r14
    rax = v6300;

    // 0x1405b20eb: sub rax, r15
    rax = t46;

    // 0x1405b20ee: sub rax, r11
    rax = v6309;

    // 0x1405b20f1: sub rax, rsi
    rax = v6317;

    // 0x1405b20f4: sub rax, rdi
    rax = v6325;

    // 0x1405b20f7: sub rax, rdx
    rax = v6333;

    // 0x1405b2104: add rsi, rax
    rsi = t47;

    // 0x1405b210e: add r15, qword ptr [rbp - 0x48]
    r15 = v6359;

    // 0x1405b2112: add r15, rdi
    r15 = v6367;

    // 0x1405b2115: add r15, rdx
    r15 = v6375;

    // 0x1405b2118: mov rax, qword ptr [rbp - 0x40]
    rax = v2820;

    // 0x1405b2124: mov rax, qword ptr [rbp - 0x80]
    rax = v3974;

    // 0x1405b2133: add r15, rsi
    r15 = v6383;

    // 0x1405b2136: sub r13, rax
    r13 = t48;

    // 0x1405b2139: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5646;

    // 0x1405b213d: or rcx, qword ptr [rbp - 0x38]
    rcx = v5524;

    // 0x1405b2150: or rcx, qword ptr [rbp - 0x28]
    rcx = v6470;

    // 0x1405b215b: imul rcx, r13
    rcx = v6442;

    // 0x1405b215f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4165;

    // 0x1405b2166: add rax, rcx
    rax = t49;

    // 0x1405b2169: sub rdx, rcx
    rdx = t50;

    // 0x1405b216c: sub r13, rcx
    r13 = t51;

    // 0x1405b216f: or rbx, qword ptr [rbp - 0x10]
    rbx = v5874;

    // 0x1405b217b: add rax, rdx
    rax = v6520;

    // 0x1405b217e: sub r13, rdx
    r13 = v6536;

    // 0x1405b2185: add r13, rax
    r13 = v6566;

    // 0x1405b218c: mov r10, qword ptr [rbp - 0x88]
    r10 = v2952;

    // 0x1405b2193: mov eax, r10d
    rax = t52;

    // 0x1405b2196: and eax, 0x37d7a8
    rax = t53;

    // 0x1405b219b: add eax, eax
    rax = t54;

    // 0x1405b21a3: lea ebx, [r10 + r8]
    rbx = t55;

    // 0x1405b21ac: and ebx, ecx
    rbx = t56;

    // 0x1405b21ae: neg eax
    rax = t57;

    // 0x1405b21b0: lea edx, [r10 + rax]
    rdx = t58;

    // 0x1405b21b4: add edx, 0x1037d7a8
    rdx = t59;

    // 0x1405b21ba: and edx, ecx
    rdx = t60;

    // 0x1405b21bc: mov rcx, r10
    rcx = v6605;

    // 0x1405b21bf: shr rcx, 0x1d
    rcx = t61;

    // 0x1405b21c3: mov rdi, r10
    rdi = v6605;

    // 0x1405b21c6: shr rdi, 0x1c
    rdi = t62;

    // 0x1405b21ca: and edi, 0x7b265dd
    rdi = t63;

    // 0x1405b21d5: setb sil
    rsi = t64;

    // 0x1405b21de: seta r13b
    r13 = t65;

    // 0x1405b21e2: add ecx, esi
    rcx = t66;

    // 0x1405b21ea: lea r8d, [rcx + r12]
    r8 = t67;

    // 0x1405b21ee: mov ebx, r8d
    rbx = t67;

    // 0x1405b21f1: sub r8d, edi
    r8 = t68;

    // 0x1405b21f4: sub r8d, r13d
    r8 = t69;

    // 0x1405b21f7: mov r9d, r8d
    r9 = t69;

    // 0x1405b21fa: shl r8, 0x1d
    r8 = t70;

    // 0x1405b21fe: or rdx, r8
    rdx = t71;

    // 0x1405b2206: and ebx, eax
    rbx = t72;

    // 0x1405b2208: and r9d, eax
    r9 = t73;

    // 0x1405b2211: mov r8, r10
    r8 = v6605;

    // 0x1405b2214: shr r8, 0x3a
    r8 = t74;

    // 0x1405b2218: mov rax, r10
    rax = v6605;

    // 0x1405b221b: shr rax, 0x39
    rax = t75;

    // 0x1405b221f: and al, 0x19
    rax = t76;

    // 0x1405b2224: setb r12b
    r12 = t77;

    // 0x1405b222e: sete cl
    rcx = t78;

    // 0x1405b2231: and sil, cl
    rsi = t79;

    // 0x1405b2234: or sil, r12b
    rsi = t80;

    // 0x1405b2237: add edi, r13d
    rdi = t81;

    // 0x1405b223a: sete cl
    rcx = t82;

    // 0x1405b223d: and r13b, cl
    r13 = t83;

    // 0x1405b2243: seta cl
    rcx = t84;

    // 0x1405b2246: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4724;

    // 0x1405b224d: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4805;

    // 0x1405b2254: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5062;

    // 0x1405b225f: or cl, r13b
    rcx = t85;

    // 0x1405b2262: add cl, al
    rcx = t86;

    // 0x1405b2264: add sil, r8b
    rsi = t87;

    // 0x1405b2267: sub sil, cl
    rsi = t88;

    // 0x1405b226a: add sil, 0xc
    rsi = t89;

    // 0x1405b226e: movzx eax, sil
    rax = t90;

    // 0x1405b2272: shl rax, 0x3a
    rax = t91;

    // 0x1405b2280: and rdx, rcx
    rdx = t92;

    // 0x1405b2283: or rdx, rax
    rdx = t93;

    // 0x1405b2286: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5874;

    // 0x1405b228a: mov rax, qword ptr [rbp - 0x60]
    rax = v6282;

    // 0x1405b228e: or rsi, rax
    rsi = v6972;

    // 0x1405b2291: or rsi, qword ptr [rbp - 0xa8]
    rsi = v6452;

    // 0x1405b229c: or rsi, qword ptr [rbp - 0x28]
    rsi = v6988;

    // 0x1405b22a0: or rsi, qword ptr [rbp - 0x18]
    rsi = v6995;

    // 0x1405b22a4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2939;

    // 0x1405b22a8: sub rcx, rdx
    rcx = t94;

    // 0x1405b22ab: imul rcx, rsi
    rcx = v7011;

    // 0x1405b22af: add rcx, rdx
    rcx = t95;

    // 0x1405b22b6: mov rdi, r10
    rdi = v6605;

    // 0x1405b22b9: sub rdi, rdx
    rdi = t96;

    // 0x1405b22bc: imul rdi, rsi
    rdi = v7044;

    // 0x1405b22c0: add rdi, rdx
    rdi = t97;

    // 0x1405b22c3: mov rcx, qword ptr [rbp - 8]
    rcx = v6544;

    // 0x1405b22c7: or rcx, rax
    rcx = v6972;

    // 0x1405b22d8: mov rax, qword ptr [rbp - 0x78]
    rax = v2965;

    // 0x1405b22e4: add r9, rax
    r9 = v7086;

    // 0x1405b22e7: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3974;

    // 0x1405b22f0: mov rcx, rdx
    rcx = v7104;

    // 0x1405b236e: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1405b2379: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6586;

    // 0x1405b2382: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7023;

    // 0x1405b2393: seta cl
    rcx = t98;

    // 0x1405b23ca: or rdx, rax
    rdx = v7409;

    // 0x1405b23cd: mov rax, qword ptr [rbp - 0x108]
    rax = v2978;

    // 0x1405b23d4: sub rax, rdx
    rax = t99;

    // 0x1405b23d7: imul rax, rsi
    rax = v7434;

    // 0x1405b23db: add rax, rdx
    rax = t100;

    // 0x1405b240b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2991;

    // 0x1405b2413: add rdi, rcx
    rdi = v7476;

    // 0x1405b2416: add rsi, rcx
    rsi = v7476;

    // 0x1405b2419: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6488;

    // 0x1405b2420: imul rdi, r13
    rdi = v7492;

    // 0x1405b243c: add r8, rsi
    r8 = v7522;

    // 0x1405b2449: mov r11, qword ptr [rbp - 0x110]
    r11 = v3004;

    // 0x1405b2450: imul rdi, r11
    rdi = t101;

    // 0x1405b2454: mov rax, rdi
    rax = v7556;

    // 0x1405b2457: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2952;

    // 0x1405b245e: and rax, rsi
    rax = t102;

    // 0x1405b2461: add rax, rax
    rax = t103;

    // 0x1405b2464: lea rcx, [rdi + rsi]
    rcx = t104;

    // 0x1405b2468: mov r10, rcx
    r10 = v7579;

    // 0x1405b246b: sub rcx, rax
    rcx = t105;

    // 0x1405b246e: mov r9, rsi
    r9 = v7562;

    // 0x1405b2471: shr rsi, 0x24
    rsi = t106;

    // 0x1405b2475: mov rax, rdi
    rax = v7556;

    // 0x1405b2478: shr rax, 0x24
    rax = t107;

    // 0x1405b247c: and esi, eax
    rsi = t108;

    // 0x1405b247e: mov rbx, rsi
    rbx = v7610;

    // 0x1405b2481: mov rax, r11
    rax = v7554;

    // 0x1405b2484: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3888;

    // 0x1405b248b: sub rax, r15
    rax = t109;

    // 0x1405b248e: imul rax, r13
    rax = v7623;

    // 0x1405b2492: mov r11, rdi
    r11 = v7556;

    // 0x1405b249f: and r11, rdx
    r11 = t110;

    // 0x1405b24a2: and r10, rdx
    r10 = t111;

    // 0x1405b24a5: shr r9, 0x25
    r9 = t112;

    // 0x1405b24a9: mov rsi, rdi
    rsi = v7556;

    // 0x1405b24ac: shr rsi, 0x25
    rsi = t113;

    // 0x1405b24b3: adc esi, r9d
    rsi = t114;

    // 0x1405b24b6: and rcx, rdx
    rcx = t115;

    // 0x1405b24bc: sbb esi, ebx
    rsi = t116;

    // 0x1405b24c6: shl rsi, 0x25
    rsi = t117;

    // 0x1405b24ca: or rsi, rcx
    rsi = t118;

    // 0x1405b24cd: add rax, r15
    rax = t119;

    // 0x1405b24d0: mov rcx, rsi
    rcx = v7728;

    // 0x1405b24d3: sub rcx, rax
    rcx = t120;

    // 0x1405b24d6: mov r8, rcx
    r8 = v7745;

    // 0x1405b24d9: mov r9, qword ptr [rbp - 0x10]
    r9 = v5874;

    // 0x1405b24e1: sub rdi, rax
    rdi = t121;

    // 0x1405b24e4: sub rdi, r8
    rdi = v7761;

    // 0x1405b24e7: sub rcx, r8
    rcx = v7745;

    // 0x1405b24ea: add r8, rax
    r8 = v7735;

    // 0x1405b24ed: mov r10, qword ptr [rbp - 0x18]
    r10 = v6200;

    // 0x1405b24f5: sub rcx, rdi
    rcx = v7777;

    // 0x1405b24f8: add r8, rdi
    r8 = v7785;

    // 0x1405b24fb: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6282;

    // 0x1405b2503: add r8, rcx
    r8 = v7807;

    // 0x1405b250e: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3017;

    // 0x1405b2515: mov rax, qword ptr [rbp - 0x68]
    rax = v4165;

    // 0x1405b2519: sub rdi, rax
    rdi = t122;

    // 0x1405b251c: mov rcx, r13
    rcx = v7508;

    // 0x1405b251f: imul rcx, rdi
    rcx = v7844;

    // 0x1405b2523: sub rsi, rax
    rsi = t123;

    // 0x1405b2526: add rax, rcx
    rax = t124;

    // 0x1405b2529: sub rsi, rcx
    rsi = t125;

    // 0x1405b252c: sub rdi, rcx
    rdi = t126;

    // 0x1405b252f: mov rcx, rsi
    rcx = v7874;

    // 0x1405b2536: add rax, rcx
    rax = v7866;

    // 0x1405b2539: sub rdi, rcx
    rdi = v7882;

    // 0x1405b253c: sub rsi, rcx
    rsi = v7874;

    // 0x1405b2543: add rax, rdi
    rax = v7896;

    // 0x1405b2546: sub rsi, rdi
    rsi = v7912;

    // 0x1405b254d: add rsi, rax
    rsi = v7924;

    // 0x1405b2558: mov r8, qword ptr [rbp - 0x90]
    r8 = v2792;

    // 0x1405b255f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5077;

    // 0x1405b2577: mov r11, qword ptr [rbp - 0x48]
    r11 = v6470;

    // 0x1405b257b: imul rax, r11
    rax = v7971;

    // 0x1405b2582: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5847;

    // 0x1405b2599: sub r14, rdx
    r14 = t127;

    // 0x1405b25a0: sub r14, rsi
    r14 = v8013;

    // 0x1405b25ad: add rdi, r14
    rdi = t128;

    // 0x1405b25b3: add rax, rsi
    rax = v8043;

    // 0x1405b25c7: add rcx, rdi
    rcx = v8061;

    // 0x1405b25dc: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5277;

    // 0x1405b25eb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5717;

    // 0x1405b25f5: sub rcx, rax
    rcx = v8110;

    // 0x1405b25f8: mov rsi, rcx
    rsi = v8118;

    // 0x1405b2610: add rdx, rax
    rdx = v8142;

    // 0x1405b2620: add rax, rcx
    rax = v8160;

    // 0x1405b2635: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5206;

    // 0x1405b2647: add rax, rcx
    rax = v8195;

    // 0x1405b264a: imul rax, r11
    rax = v8197;

    // 0x1405b2670: sub rcx, rsi
    rcx = v8209;

    // 0x1405b267a: sub rcx, rdx
    rcx = v8237;

    // 0x1405b268e: add rdi, qword ptr [rbp - 0xf0]
    rdi = v3496;

    // 0x1405b2698: add rdi, rsi
    rdi = v8287;

    // 0x1405b269b: add rdi, rdx
    rdi = v8295;

    // 0x1405b269e: add rdi, r8
    rdi = v8303;

    // 0x1405b26b9: pop rbp
    rbp = v2057;

    // 0x14220ac20: mov rbp, rsp
    rbp = v8350;

    // 0x14220ac2a: mov r11, r12
    r11 = v7297;

    // 0x14220ac2d: mov rax, qword ptr [r12]
    rax = v7284;

    // 0x14220ac35: mov rax, qword ptr [r12 + 0x88]
    rax = v7056;

    // 0x14220ac41: mov rax, qword ptr [r12 + 0xa8]
    rax = v7096;

    // 0x14220ac49: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v8168;

    // 0x14220ac72: mov r10, qword ptr [r11 + 0xc0]
    r10 = v2390;

    // 0x14220ac80: mov rdx, rcx
    rdx = v8434;

    // 0x14220ac86: mov rsi, rdx
    rsi = v8438;

    // 0x14220aca0: add rdi, r8
    rdi = v8470;

    // 0x14220aced: mov rsi, qword ptr [r11 + 0xf0]
    rsi = v7544;

    // 0x14220acf4: mov r8, qword ptr [r11 + 0x158]
    r8 = v7821;

    // 0x14220ad1b: mov r8, qword ptr [r11 + 0x170]
    r8 = v7944;

    // 0x14220ad26: mov r8, qword ptr [r11 + 0x198]
    r8 = v8073;

    // 0x14220ad51: mov r8, rdx
    r8 = v8438;

    // 0x14220ad6b: add rdi, r9
    rdi = v8691;

    // 0x14220ada2: mov r14, r10
    r14 = v8432;

    // 0x14220adac: add r9, rdi
    r9 = v8759;

    // 0x14220adc2: mov r8, rax
    r8 = v8400;

    // 0x14220adc8: mov rdx, rax
    rdx = v8400;

    // 0x14220ae3f: mov r9, rcx
    r9 = v8434;

    // 0x14220ae45: add r10, r14
    r10 = v8859;

    // 0x14220ae48: sub r9, r14
    r9 = v8946;

    // 0x14220ae86: add rbx, r14
    rbx = v9016;

    // 0x14220aea9: mov r9, rcx
    r9 = v8434;

    // 0x14220aee8: mov rdi, rcx
    rdi = v9168;

    // 0x14220aeeb: mov r11, rcx
    r11 = v9168;

    // 0x14220aeee: xor rdi, rax
    rdi = v9170;

    // 0x14220aef5: mov rcx, rdi
    rcx = v9183;

    // 0x14220aefc: mov rdx, rdi
    rdx = v9183;

    // 0x14220af10: mov r9, r11
    r9 = v9174;

    // 0x14220af13: xor r9, r8
    r9 = v9212;

    // 0x14220af1a: mov rcx, r9
    rcx = v9223;

    // 0x14220af21: mov r10, r9
    r10 = v9223;

    // 0x14220af53: mov r8, r11
    r8 = v9174;

    // 0x14220af56: xor r8, rdi
    r8 = v9291;

    // 0x14220af5d: mov rcx, r8
    rcx = v9302;

    // 0x14220af64: mov r9, r8
    r9 = v9302;

    // 0x14220af8f: mov r9, r11
    r9 = v9174;

    // 0x14220af99: xor r9, rdi
    r9 = v9358;

    // 0x14220afa0: mov rcx, r9
    rcx = v9380;

    // 0x14220afa7: mov r10, r9
    r10 = v9380;

    // 0x14220afdb: mov r9, r11
    r9 = v9174;

    // 0x14220afde: xor r9, r8
    r9 = v9452;

    // 0x14220afe5: mov rcx, r9
    rcx = v9463;

    // 0x14220afec: mov r10, r9
    r10 = v9463;

    // 0x14220b01e: mov r10, qword ptr [rbp - 0x30]
    r10 = v8572;

    // 0x14220b022: mov r9, r10
    r9 = v9531;

    // 0x14220b025: xor r9, r8
    r9 = t129;

    // 0x14220b028: imul r9, r8
    r9 = t130;

    // 0x14220b02c: mov rcx, r9
    rcx = v9542;

    // 0x14220b02f: shr rcx, 0x3c
    rcx = t131;

    // 0x14220b033: mov rdx, r9
    rdx = v9542;

    // 0x14220b036: shr rdx, 0x20
    rdx = t132;

    // 0x14220b03a: shr rdx, cl
    rdx = t133;

    // 0x14220b044: xor rdx, r9
    rdx = t134;

    // 0x14220b047: imul rdx, r8
    rdx = t135;

    // 0x14220b055: mov r8, r10
    r8 = v9531;

    // 0x14220b058: xor r8, rdi
    r8 = t136;

    // 0x14220b05b: imul r8, rdi
    r8 = t137;

    // 0x14220b05f: mov rcx, r8
    rcx = v9604;

    // 0x14220b062: shr rcx, 0x3c
    rcx = t138;

    // 0x14220b066: mov rax, r8
    rax = v9604;

    // 0x14220b069: shr rax, 0x20
    rax = t139;

    // 0x14220b06d: shr rax, cl
    rax = t140;

    // 0x14220b070: xor rax, r8
    rax = t141;

    // 0x14220b073: imul rax, rdi
    rax = t142;

    // 0x14220b077: xor rdx, rax
    rdx = t143;

    // 0x14220b084: mov r8, r10
    r8 = v9531;

    // 0x14220b087: xor r8, rdi
    r8 = t144;

    // 0x14220b08a: imul r8, rdi
    r8 = t145;

    // 0x14220b08e: mov rcx, r8
    rcx = v9662;

    // 0x14220b091: shr rcx, 0x3c
    rcx = t146;

    // 0x14220b095: mov r9, r8
    r9 = v9662;

    // 0x14220b098: shr r9, 0x20
    r9 = t147;

    // 0x14220b09c: shr r9, cl
    r9 = t148;

    // 0x14220b0a9: xor rcx, rdx
    rcx = t149;

    // 0x14220b0ac: xor r9, r8
    r9 = t150;

    // 0x14220b0af: imul r9, rdi
    r9 = t151;

    // 0x14220b0b3: xor r9, rax
    r9 = t152;

    // 0x14220b0c0: xor rdi, r9
    rdi = t153;

    // 0x14220b0de: sub rdx, r11
    rdx = v9747;

    // 0x14220b0f4: or rdi, rcx
    rdi = t154;

    // 0x14220b0f7: sete bl
    rbx = t155;

    // 0x14220b104: mov r8, r10
    r8 = v9531;

    // 0x14220b107: mov r14, r10
    r14 = v9531;

    // 0x14220b10a: xor r8, rdi
    r8 = t156;

    // 0x14220b10d: imul r8, rdi
    r8 = t157;

    // 0x14220b111: mov rcx, r8
    rcx = v9815;

    // 0x14220b114: shr rcx, 0x3c
    rcx = t158;

    // 0x14220b118: mov r9, r8
    r9 = v9815;

    // 0x14220b11b: shr r9, 0x20
    r9 = t159;

    // 0x14220b11f: shr r9, cl
    r9 = t160;

    // 0x14220b122: xor r9, r8
    r9 = t161;

    // 0x14220b125: imul r9, rdi
    r9 = t162;

    // 0x14220b12c: xor r9, rax
    r9 = t163;

    // 0x14220b13e: sete dil
    rdi = t164;

    // 0x14220b142: mov r10, rdi
    r10 = v9886;

    // 0x14220b14f: mov r8, r14
    r8 = v9806;

    // 0x14220b152: xor r8, rdi
    r8 = t165;

    // 0x14220b155: imul r8, rdi
    r8 = t166;

    // 0x14220b159: mov rcx, r8
    rcx = v9901;

    // 0x14220b15c: shr rcx, 0x3c
    rcx = t167;

    // 0x14220b160: mov r9, r8
    r9 = v9901;

    // 0x14220b163: shr r9, 0x20
    r9 = t168;

    // 0x14220b167: shr r9, cl
    r9 = t169;

    // 0x14220b174: xor r9, r8
    r9 = t170;

    // 0x14220b177: imul r9, rdi
    r9 = t171;

    // 0x14220b17b: xor r9, rax
    r9 = t172;

    // 0x14220b17e: add rdx, r11
    rdx = v9578;

    // 0x14220b181: sub r9, rdx
    r9 = v9961;

    // 0x14220b18e: add r14, r9
    r14 = t173;

    // 0x14220b195: add r14, rdx
    r14 = v9968;

    // 0x14220b1a2: mov rdi, rsi
    rdi = v8570;

    // 0x14220b1a5: xor rdi, rdx
    rdi = v10006;

    // 0x14220b1ac: mov rcx, rdi
    rcx = v10017;

    // 0x14220b1b3: mov rax, rdi
    rax = v10017;

    // 0x14220b1ba: shr rax, cl
    rax = v10032;

    // 0x14220b1ca: mov r9, rsi
    r9 = v8570;

    // 0x14220b1cd: xor r9, r8
    r9 = v10053;

    // 0x14220b1d4: mov rcx, r9
    rcx = v10064;

    // 0x14220b1db: mov rdi, r9
    rdi = v10064;

    // 0x14220b1fd: mov r8, rsi
    r8 = v8570;

    // 0x14220b200: xor r8, rdx
    r8 = v10115;

    // 0x14220b207: mov rcx, r8
    rcx = v10126;

    // 0x14220b20e: mov r9, r8
    r9 = v10126;

    // 0x14220b225: mov rdi, rcx
    rdi = v10157;

    // 0x14220b25b: sub r12, r14
    r12 = v10235;

    // 0x14220b269: mov rcx, rdi
    rcx = v10164;

    // 0x14220b27c: mov r8, rsi
    r8 = v8570;

    // 0x14220b27f: xor r8, rdi
    r8 = v10273;

    // 0x14220b286: mov rcx, r8
    rcx = v10284;

    // 0x14220b28d: mov r9, r8
    r9 = v10284;

    // 0x14220b2c3: mov r8, rdi
    r8 = v10364;

    // 0x14220b2d4: xor rsi, rdx
    rsi = v10384;

    // 0x14220b2db: mov rcx, rsi
    rcx = v10393;

    // 0x14220b2e2: mov rdi, rsi
    rdi = v10393;

    // 0x14220b2f6: sub rdi, r14
    rdi = v10433;

    // 0x14220b2f9: sub rdi, r12
    rdi = v10440;

    // 0x14220b317: mov r8, r15
    r8 = v8402;

    // 0x14220b32f: mov r13, qword ptr [rbp - 0x10]
    r13 = v8611;

    // 0x14220b333: mov rsi, r13
    rsi = v10497;

    // 0x14220b336: xor rsi, rdx
    rsi = t174;

    // 0x14220b339: imul rsi, rdx
    rsi = t175;

    // 0x14220b33d: mov rcx, rsi
    rcx = v10508;

    // 0x14220b340: shr rcx, 0x3c
    rcx = t176;

    // 0x14220b344: mov rax, rsi
    rax = v10508;

    // 0x14220b347: shr rax, 0x20
    rax = t177;

    // 0x14220b34b: shr rax, cl
    rax = t178;

    // 0x14220b34e: xor rax, rsi
    rax = t179;

    // 0x14220b35b: mov rdi, r13
    rdi = v10497;

    // 0x14220b35e: xor rdi, rsi
    rdi = t180;

    // 0x14220b361: imul rdi, rsi
    rdi = t181;

    // 0x14220b365: mov rcx, rdi
    rcx = v10555;

    // 0x14220b368: shr rcx, 0x3c
    rcx = t182;

    // 0x14220b36c: mov r15, rdi
    r15 = v10555;

    // 0x14220b36f: shr r15, 0x20
    r15 = t183;

    // 0x14220b373: shr r15, cl
    r15 = t184;

    // 0x14220b376: imul rax, rdx
    rax = t185;

    // 0x14220b37a: xor r15, rdi
    r15 = t186;

    // 0x14220b37d: imul r15, rsi
    r15 = t187;

    // 0x14220b38f: add rsi, r14
    rsi = v9998;

    // 0x14220b39c: sub r8, rsi
    r8 = v10622;

    // 0x14220b3aa: xor r15, rax
    r15 = t188;

    // 0x14220b3bd: sete r9b
    r9 = t189;

    // 0x14220b3cb: mov rdi, r13
    rdi = v10497;

    // 0x14220b3ce: xor rdi, rdx
    rdi = t190;

    // 0x14220b3d1: imul rdi, rdx
    rdi = t191;

    // 0x14220b3d5: mov rcx, rdi
    rcx = v10686;

    // 0x14220b3d8: shr rcx, 0x3c
    rcx = t192;

    // 0x14220b3dc: mov r15, rdi
    r15 = v10686;

    // 0x14220b3df: shr r15, 0x20
    r15 = t193;

    // 0x14220b3e3: shr r15, cl
    r15 = t194;

    // 0x14220b3e6: xor r15, rdi
    r15 = t195;

    // 0x14220b3e9: imul r15, rdx
    r15 = t196;

    // 0x14220b3ed: xor r15, rax
    r15 = t197;

    // 0x14220b3fd: sete bl
    rbx = t198;

    // 0x14220b40d: mov rdi, r13
    rdi = v10497;

    // 0x14220b410: xor rdi, rdx
    rdi = t199;

    // 0x14220b413: imul rdi, rdx
    rdi = t200;

    // 0x14220b417: mov rcx, rdi
    rcx = v10760;

    // 0x14220b41a: shr rcx, 0x3c
    rcx = t201;

    // 0x14220b41e: mov r15, rdi
    r15 = v10760;

    // 0x14220b421: shr r15, 0x20
    r15 = t202;

    // 0x14220b425: shr r15, cl
    r15 = t203;

    // 0x14220b428: xor r15, rdi
    r15 = t204;

    // 0x14220b42b: imul r15, rdx
    r15 = t205;

    // 0x14220b42f: mov edx, r9d
    rdx = t206;

    // 0x14220b432: and dl, bl
    rdx = t207;

    // 0x14220b434: and dl, r10b
    rdx = t208;

    // 0x14220b437: xor r15, rax
    r15 = t209;

    // 0x14220b449: sete dil
    rdi = t210;

    // 0x14220b457: mov r15, r13
    r15 = v10497;

    // 0x14220b45a: xor r15, r10
    r15 = t211;

    // 0x14220b45d: imul r15, r10
    r15 = t212;

    // 0x14220b461: mov rcx, r15
    rcx = v10854;

    // 0x14220b464: mov r13, r15
    r13 = v10854;

    // 0x14220b467: shr rcx, 0x3c
    rcx = t213;

    // 0x14220b46b: shr r15, 0x20
    r15 = t214;

    // 0x14220b46f: shr r15, cl
    r15 = t215;

    // 0x14220b472: xor r15, r13
    r15 = t216;

    // 0x14220b475: imul r15, r10
    r15 = t217;

    // 0x14220b479: xor r15, rax
    r15 = t218;

    // 0x14220b47c: mov rax, r15
    rax = v10894;

    // 0x14220b47f: sub rax, r14
    rax = v10901;

    // 0x14220b482: sub rax, r12
    rax = v10903;

    // 0x14220b485: sub rax, r11
    rax = v10911;

    // 0x14220b488: sub rax, r8
    rax = v10919;

    // 0x14220b495: add r10, rax
    r10 = t219;

    // 0x14220b498: add rsi, qword ptr [rbp - 0x38]
    rsi = v8374;

    // 0x14220b49c: add rsi, r8
    rsi = v10945;

    // 0x14220b4b7: add rax, r10
    rax = v10963;

    // 0x14220b4ba: mov rsi, rax
    rsi = v10984;

    // 0x14220b4c1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10340;

    // 0x14220b4c9: mov rax, qword ptr [rbp - 0x28]
    rax = v8402;

    // 0x14220b4cf: mov r8, qword ptr [rbp - 0x18]
    r8 = v8387;

    // 0x14220b4d3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v8624;

    // 0x14220b4da: sub r8, r10
    r8 = t220;

    // 0x14220b4dd: mov rcx, r13
    rcx = v10973;

    // 0x14220b4e0: mov r14, qword ptr [rbp - 0x20]
    r14 = v10632;

    // 0x14220b4e4: or rcx, r14
    rcx = v11032;

    // 0x14220b4fe: or rax, rcx
    rax = v11084;

    // 0x14220b501: imul rax, r8
    rax = v11022;

    // 0x14220b505: add rax, r10
    rax = t221;

    // 0x14220b508: mov r11, qword ptr [rbp - 0x90]
    r11 = v8372;

    // 0x14220b519: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9098;

    // 0x14220b520: mov r8, qword ptr [rbp - 0x30]
    r8 = v8572;

    // 0x14220b524: sub r8, rdx
    r8 = v11131;

    // 0x14220b527: mov r12, qword ptr [rbp - 0x60]
    r12 = v10245;

    // 0x14220b52b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10364;

    // 0x14220b52f: or r12, rsi
    r12 = v11143;

    // 0x14220b532: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9776;

    // 0x14220b536: mov rax, rbx
    rax = v11152;

    // 0x14220b539: or rax, r14
    rax = v11032;

    // 0x14220b53c: mov r14, qword ptr [rbp - 0x70]
    r14 = v9932;

    // 0x14220b540: or rax, r14
    rax = v11163;

    // 0x14220b543: or rax, r12
    rax = v11145;

    // 0x14220b546: or rax, r13
    rax = v10973;

    // 0x14220b54d: add rax, rdx
    rax = v11129;

    // 0x14220b557: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8598;

    // 0x14220b56f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8585;

    // 0x14220b589: mov r10, qword ptr [rbp - 0x68]
    r10 = v8936;

    // 0x14220b591: and dil, byte ptr [rbp - 1]
    rdi = t222;

    // 0x14220b5a2: mov rax, r10
    rax = v11251;

    // 0x14220b5aa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8402;

    // 0x14220b5b8: mov rax, r9
    rax = v11317;

    // 0x14220b5c2: add rdx, r8
    rdx = v11331;

    // 0x14220b5c5: add rax, qword ptr [rbp - 0xd0]
    rax = v8515;

    // 0x14220b5e1: mov r8, qword ptr [rbp - 0x38]
    r8 = v8374;

    // 0x14220b5e5: mov rax, r8
    rax = v11381;

    // 0x14220b5e8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9174;

    // 0x14220b5ef: sub rax, rdi
    rax = v11383;

    // 0x14220b60d: mov r9, rcx
    r9 = v11294;

    // 0x14220b613: sub rax, rdi
    rax = v11413;

    // 0x14220b616: add rdi, rdx
    rdi = v11405;

    // 0x14220b619: sub rax, rdx
    rax = v11420;

    // 0x14220b629: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11034;

    // 0x14220b631: add rdx, rdi
    rdx = v11428;

    // 0x14220b648: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8432;

    // 0x14220b652: mov rdi, r8
    rdi = v11490;

    // 0x14220b677: add rdi, r15
    rdi = t223;

    // 0x14220b67a: sub rdi, r8
    rdi = v11532;

    // 0x14220b687: add r9, rdi
    r9 = t224;

    // 0x14220b68e: add r8, rax
    r8 = v11481;

    // 0x14220b69e: add rax, r9
    rax = v11572;

    // 0x14220b6a8: add rdx, qword ptr [rbp - 0x88]
    rdx = v11502;

    // 0x14220b6c0: mov r8, rbx
    r8 = v11152;

    // 0x14220b6df: add rdx, r8
    rdx = v11632;

    // 0x14220b6e6: sub r8, rdx
    r8 = v11628;

    // 0x14220b6f3: add rdi, r8
    rdi = v11654;

    // 0x14220b6fa: sub r8, rdi
    r8 = v11646;

    // 0x14220b6fd: mov r9, r8
    r9 = v11668;

    // 0x14220b70a: add r8, r9
    r8 = v11678;

    // 0x14220b711: add rax, r10
    rax = v11488;

    // 0x14220b714: add rax, rdx
    rax = v11692;

    // 0x14220b717: add rax, rdi
    rax = v11700;

    // 0x14220b71a: add rax, r8
    rax = v11708;

    // 0x14220b72e: mov r12, r11
    r12 = v11105;

    // 0x14220b738: pop rbp
    rbp = v8345;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11580;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11599;

    // 0x14038d65a: mov rsp, r12
    rsp = v11742;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t225;
    zmm0 = t226;
    zmm0 = t227;
    zmm0 = t228;
    zmm0 = t229;
    zmm0 = t230;
    zmm0 = t231;
    zmm0 = t232;
    zmm0 = t233;
    zmm0 = t234;

    // 0x14038d691: mov r12, rsp
    r12 = v12564;

    // 0x14220ac20: mov rbp, rsp
    rbp = v12656;

    // 0x14220ac2a: mov r11, r12
    r11 = v12573;

    // 0x14220ac2d: mov rax, qword ptr [r12]
    rax = v12596;

    // 0x14220ac35: mov rax, qword ptr [r12 + 0x88]
    rax = v11097;

    // 0x14220ac49: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v12617;

    // 0x14220ac80: mov rdx, rcx
    rdx = v12740;

    // 0x14220ac86: mov rsi, rdx
    rsi = v12744;

    // 0x14220ac99: imul r8, r12
    r8 = v12764;

    // 0x14220ad1b: mov r8, qword ptr [r11 + 0x170]
    r8 = v7944;

    // 0x14220ad51: mov r8, rdx
    r8 = v12744;

    // 0x14220ad64: imul r9, r12
    r9 = v12985;

    // 0x14220ad9b: imul rdi, r12
    rdi = v13053;

    // 0x14220ada2: mov r14, r10
    r14 = v12738;

    // 0x14220adc2: mov r8, rax
    r8 = v12706;

    // 0x14220adc8: mov rdx, rax
    rdx = v12706;

    // 0x14220ae08: imul r14, r12
    r14 = v13199;

    // 0x14220ae3f: mov r9, rcx
    r9 = v12740;

    // 0x14220ae82: imul r14, r12
    r14 = v13304;

    // 0x14220ae89: imul r9, r13
    r9 = v13268;

    // 0x14220aea9: mov r9, rcx
    r9 = v12740;

    // 0x14220aeaf: imul r9, r12
    r9 = v13392;

    // 0x14220aeb3: mov r8, qword ptr [r9 + r8]
    r8 = v13326;

    // 0x14220aed6: imul rcx, r12
    rcx = v13462;

    // 0x14220aeda: mov rcx, qword ptr [rcx + rdx]
    rcx = v13326;

    // 0x14220aee8: mov rdi, rcx
    rdi = v13474;

    // 0x14220aeeb: mov r11, rcx
    r11 = v13474;

    // 0x14220aef5: mov rcx, rdi
    rcx = v13489;

    // 0x14220aefc: mov rdx, rdi
    rdx = v13489;

    // 0x14220af10: mov r9, r11
    r9 = v13480;

    // 0x14220af1a: mov rcx, r9
    rcx = v13529;

    // 0x14220af21: mov r10, r9
    r10 = v13529;

    // 0x14220af53: mov r8, r11
    r8 = v13480;

    // 0x14220af5d: mov rcx, r8
    rcx = v13608;

    // 0x14220af64: mov r9, r8
    r9 = v13608;

    // 0x14220af8f: mov r9, r11
    r9 = v13480;

    // 0x14220afa0: mov rcx, r9
    rcx = v13686;

    // 0x14220afa7: mov r10, r9
    r10 = v13686;

    // 0x14220afdb: mov r9, r11
    r9 = v13480;

    // 0x14220afe5: mov rcx, r9
    rcx = v13769;

    // 0x14220afec: mov r10, r9
    r10 = v13769;

    // 0x14220b01e: mov r10, qword ptr [rbp - 0x30]
    r10 = v12878;

    // 0x14220b022: mov r9, r10
    r9 = v13837;

    // 0x14220b025: xor r9, r8
    r9 = v13835;

    // 0x14220b02c: mov rcx, r9
    rcx = v13848;

    // 0x14220b033: mov rdx, r9
    rdx = v13848;

    // 0x14220b055: mov r8, r10
    r8 = v13837;

    // 0x14220b058: xor r8, rdi
    r8 = v13899;

    // 0x14220b05f: mov rcx, r8
    rcx = v13910;

    // 0x14220b066: mov rax, r8
    rax = v13910;

    // 0x14220b084: mov r8, r10
    r8 = v13837;

    // 0x14220b087: xor r8, rdi
    r8 = v13957;

    // 0x14220b08e: mov rcx, r8
    rcx = v13968;

    // 0x14220b095: mov r9, r8
    r9 = v13968;

    // 0x14220b0de: sub rdx, r11
    rdx = v14053;

    // 0x14220b0f0: imul rdx, r8
    rdx = v14074;

    // 0x14220b104: mov r8, r10
    r8 = v13837;

    // 0x14220b107: mov r14, r10
    r14 = v13837;

    // 0x14220b10a: xor r8, rdi
    r8 = v14108;

    // 0x14220b111: mov rcx, r8
    rcx = v14121;

    // 0x14220b118: mov r9, r8
    r9 = v14121;

    // 0x14220b142: mov r10, rdi
    r10 = v14192;

    // 0x14220b14f: mov r8, r14
    r8 = v14112;

    // 0x14220b152: xor r8, rdi
    r8 = v14196;

    // 0x14220b159: mov rcx, r8
    rcx = v14207;

    // 0x14220b160: mov r9, r8
    r9 = v14207;

    // 0x14220b17e: add rdx, r11
    rdx = v14095;

    // 0x14220b195: add r14, rdx
    r14 = v14274;

    // 0x14220b1a2: mov rdi, rsi
    rdi = v12876;

    // 0x14220b1a5: xor rdi, rdx
    rdi = v14312;

    // 0x14220b1ac: mov rcx, rdi
    rcx = v14323;

    // 0x14220b1b3: mov rax, rdi
    rax = v14323;

    // 0x14220b1ba: shr rax, cl
    rax = v14338;

    // 0x14220b1ca: mov r9, rsi
    r9 = v12876;

    // 0x14220b1cd: xor r9, r8
    r9 = v14359;

    // 0x14220b1d4: mov rcx, r9
    rcx = v14370;

    // 0x14220b1db: mov rdi, r9
    rdi = v14370;

    // 0x14220b1fd: mov r8, rsi
    r8 = v12876;

    // 0x14220b200: xor r8, rdx
    r8 = v14421;

    // 0x14220b207: mov rcx, r8
    rcx = v14432;

    // 0x14220b20e: mov r9, r8
    r9 = v14432;

    // 0x14220b225: mov rdi, rcx
    rdi = v14463;

    // 0x14220b265: imul r12, rcx
    r12 = v14543;

    // 0x14220b269: mov rcx, rdi
    rcx = v14470;

    // 0x14220b27c: mov r8, rsi
    r8 = v12876;

    // 0x14220b27f: xor r8, rdi
    r8 = v14579;

    // 0x14220b286: mov rcx, r8
    rcx = v14590;

    // 0x14220b28d: mov r9, r8
    r9 = v14590;

    // 0x14220b2c3: mov r8, rdi
    r8 = v14670;

    // 0x14220b2d4: xor rsi, rdx
    rsi = v14690;

    // 0x14220b2db: mov rcx, rsi
    rcx = v14699;

    // 0x14220b2e2: mov rdi, rsi
    rdi = v14699;

    // 0x14220b317: mov r8, r15
    r8 = v12708;

    // 0x14220b32f: mov r13, qword ptr [rbp - 0x10]
    r13 = v12917;

    // 0x14220b333: mov rsi, r13
    rsi = v14803;

    // 0x14220b336: xor rsi, rdx
    rsi = t235;

    // 0x14220b339: imul rsi, rdx
    rsi = t236;

    // 0x14220b33d: mov rcx, rsi
    rcx = v14814;

    // 0x14220b340: shr rcx, 0x3c
    rcx = t237;

    // 0x14220b344: mov rax, rsi
    rax = v14814;

    // 0x14220b347: shr rax, 0x20
    rax = t238;

    // 0x14220b34b: shr rax, cl
    rax = t239;

    // 0x14220b34e: xor rax, rsi
    rax = t240;

    // 0x14220b35b: mov rdi, r13
    rdi = v14803;

    // 0x14220b35e: xor rdi, rsi
    rdi = t241;

    // 0x14220b361: imul rdi, rsi
    rdi = t242;

    // 0x14220b365: mov rcx, rdi
    rcx = v14861;

    // 0x14220b368: shr rcx, 0x3c
    rcx = t243;

    // 0x14220b36c: mov r15, rdi
    r15 = v14861;

    // 0x14220b36f: shr r15, 0x20
    r15 = t244;

    // 0x14220b373: shr r15, cl
    r15 = t245;

    // 0x14220b376: imul rax, rdx
    rax = t246;

    // 0x14220b37a: xor r15, rdi
    r15 = t247;

    // 0x14220b37d: imul r15, rsi
    r15 = t248;

    // 0x14220b38b: lea rsi, [r12 + r11]
    rsi = v14564;

    // 0x14220b3aa: xor r15, rax
    r15 = t249;

    // 0x14220b3bd: sete r9b
    r9 = t250;

    // 0x14220b3cb: mov rdi, r13
    rdi = v14803;

    // 0x14220b3ce: xor rdi, rdx
    rdi = t251;

    // 0x14220b3d1: imul rdi, rdx
    rdi = t252;

    // 0x14220b3d5: mov rcx, rdi
    rcx = v14992;

    // 0x14220b3d8: shr rcx, 0x3c
    rcx = t253;

    // 0x14220b3dc: mov r15, rdi
    r15 = v14992;

    // 0x14220b3df: shr r15, 0x20
    r15 = t254;

    // 0x14220b3e3: shr r15, cl
    r15 = t255;

    // 0x14220b3e6: xor r15, rdi
    r15 = t256;

    // 0x14220b3e9: imul r15, rdx
    r15 = t257;

    // 0x14220b3ed: xor r15, rax
    r15 = t258;

    // 0x14220b3fd: sete bl
    rbx = t259;

    // 0x14220b40d: mov rdi, r13
    rdi = v14803;

    // 0x14220b410: xor rdi, rdx
    rdi = t260;

    // 0x14220b413: imul rdi, rdx
    rdi = t261;

    // 0x14220b417: mov rcx, rdi
    rcx = v15066;

    // 0x14220b41a: shr rcx, 0x3c
    rcx = t262;

    // 0x14220b41e: mov r15, rdi
    r15 = v15066;

    // 0x14220b421: shr r15, 0x20
    r15 = t263;

    // 0x14220b425: shr r15, cl
    r15 = t264;

    // 0x14220b428: xor r15, rdi
    r15 = t265;

    // 0x14220b42b: imul r15, rdx
    r15 = t266;

    // 0x14220b42f: mov edx, r9d
    rdx = t267;

    // 0x14220b432: and dl, bl
    rdx = t268;

    // 0x14220b434: and dl, r10b
    rdx = t269;

    // 0x14220b437: xor r15, rax
    r15 = t270;

    // 0x14220b449: sete dil
    rdi = t271;

    // 0x14220b457: mov r15, r13
    r15 = v14803;

    // 0x14220b45a: xor r15, r10
    r15 = t272;

    // 0x14220b45d: imul r15, r10
    r15 = t273;

    // 0x14220b461: mov rcx, r15
    rcx = v15160;

    // 0x14220b464: mov r13, r15
    r13 = v15160;

    // 0x14220b467: shr rcx, 0x3c
    rcx = t274;

    // 0x14220b46b: shr r15, 0x20
    r15 = t275;

    // 0x14220b46f: shr r15, cl
    r15 = t276;

    // 0x14220b472: xor r15, r13
    r15 = t277;

    // 0x14220b475: imul r15, r10
    r15 = t278;

    // 0x14220b479: xor r15, rax
    r15 = t279;

    // 0x14220b47c: mov rax, r15
    rax = v15200;

    // 0x14220b47f: sub rax, r14
    rax = t280;

    // 0x14220b482: sub rax, r12
    rax = t281;

    // 0x14220b485: sub rax, r11
    rax = v15217;

    // 0x14220b488: sub rax, r8
    rax = v15225;

    // 0x14220b495: add r10, rax
    r10 = t282;

    // 0x14220b49c: add rsi, r8
    rsi = v15251;

    // 0x14220b4b7: add rax, r10
    rax = v15269;

    // 0x14220b4ba: mov rsi, rax
    rsi = v15290;

    // 0x14220b4c1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v14646;

    // 0x14220b4c9: mov rax, qword ptr [rbp - 0x28]
    rax = v12708;

    // 0x14220b4cf: mov r8, qword ptr [rbp - 0x18]
    r8 = v12693;

    // 0x14220b4d3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v12930;

    // 0x14220b4da: sub r8, r10
    r8 = v15324;

    // 0x14220b4dd: mov rcx, r13
    rcx = v15279;

    // 0x14220b4e0: mov r14, qword ptr [rbp - 0x20]
    r14 = v14938;

    // 0x14220b4e4: or rcx, r14
    rcx = v15338;

    // 0x14220b4fe: or rax, rcx
    rax = v15340;

    // 0x14220b505: add rax, r10
    rax = v15326;

    // 0x14220b508: mov r11, qword ptr [rbp - 0x90]
    r11 = v12678;

    // 0x14220b519: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v13404;

    // 0x14220b520: mov r8, qword ptr [rbp - 0x30]
    r8 = v12878;

    // 0x14220b527: mov r12, qword ptr [rbp - 0x60]
    r12 = v14551;

    // 0x14220b52b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14670;

    // 0x14220b52f: or r12, rsi
    r12 = v15447;

    // 0x14220b532: mov rbx, qword ptr [rbp - 0x78]
    rbx = v14082;

    // 0x14220b536: mov rax, rbx
    rax = v15458;

    // 0x14220b539: or rax, r14
    rax = v15460;

    // 0x14220b53c: mov r14, qword ptr [rbp - 0x70]
    r14 = v14238;

    // 0x14220b540: or rax, r14
    rax = v15462;

    // 0x14220b546: or rax, r13
    rax = v15478;

    // 0x14220b549: imul rax, r8
    rax = v15439;

    // 0x14220b557: mov r10, qword ptr [rbp - 0xb0]
    r10 = v12904;

    // 0x14220b56f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v12891;

    // 0x14220b589: mov r10, qword ptr [rbp - 0x68]
    r10 = v13242;

    // 0x14220b591: and dil, byte ptr [rbp - 1]
    rdi = t283;

    // 0x14220b5a2: mov rax, r10
    rax = v15557;

    // 0x14220b5aa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12708;

    // 0x14220b5b8: mov rax, r9
    rax = v15623;

    // 0x14220b5bb: mul rdx
    rax = v15539;

    // 0x14220b5c2: add rdx, r8
    rdx = v15637;

    // 0x14220b5e1: mov r8, qword ptr [rbp - 0x38]
    r8 = v12680;

    // 0x14220b5e5: mov rax, r8
    rax = v15687;

    // 0x14220b5e8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v13480;

    // 0x14220b5ff: imul rdx, rbx
    rdx = v15703;

    // 0x14220b60d: mov r9, rcx
    r9 = v15600;

    // 0x14220b629: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15340;

    // 0x14220b631: add rdx, rdi
    rdx = v15734;

    // 0x14220b648: mov r10, qword ptr [rbp - 0xc8]
    r10 = v12738;

    // 0x14220b652: mov rdi, r8
    rdi = v15796;

    // 0x14220b677: add rdi, r15
    rdi = t284;

    // 0x14220b67a: sub rdi, r8
    rdi = v15838;

    // 0x14220b687: add r9, rdi
    r9 = t285;

    // 0x14220b68e: add r8, rax
    r8 = v15787;

    // 0x14220b69e: add rax, r9
    rax = v15878;

    // 0x14220b6a8: add rdx, qword ptr [rbp - 0x88]
    rdx = v15808;

    // 0x14220b6c0: mov r8, rbx
    r8 = v15458;

    // 0x14220b6c3: imul rax, rbx
    rax = v15924;

    // 0x14220b6d1: imul r8, rdx
    r8 = v15932;

    // 0x14220b6e6: sub r8, rdx
    r8 = v15934;

    // 0x14220b6f6: imul rdi, r12
    rdi = v15962;

    // 0x14220b6fd: mov r9, r8
    r9 = v15974;

    // 0x14220b714: add rax, rdx
    rax = v15998;

    // 0x14220b71a: add rax, r8
    rax = v16014;

    // 0x14220b72e: mov r12, r11
    r12 = v15411;

    // 0x14220b738: pop rbp
    rbp = v11752;

    // 0x1404417a1: mov rsp, r12
    rsp = v16048;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7310;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7323;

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
    rsi = v15403;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7446;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15496;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7944;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404417b1: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t321;
    *(uint8_t*)0x7fff001fef2e = t322;
    *(uint8_t*)0x7fff001fef2d = t323;
    *(uint8_t*)0x7fff001fef2c = t324;
    *(uint8_t*)0x7fff001fef2b = t325;
    *(uint8_t*)0x7fff001fef2a = t326;
    *(uint8_t*)0x7fff001fef29 = t327;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t328;
    *(uint8_t*)0x7fff001fef3e = t329;
    *(uint8_t*)0x7fff001fef3d = t330;
    *(uint8_t*)0x7fff001fef3c = t331;
    *(uint8_t*)0x7fff001fef3b = t332;
    *(uint8_t*)0x7fff001fef3a = t333;
    *(uint8_t*)0x7fff001fef39 = t334;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t335;
    *(uint8_t*)0x7fff001fef46 = t336;
    *(uint8_t*)0x7fff001fef45 = t337;
    *(uint8_t*)0x7fff001fef44 = t338;
    *(uint8_t*)0x7fff001fef43 = t339;
    *(uint8_t*)0x7fff001fef42 = t340;
    *(uint8_t*)0x7fff001fef41 = t341;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t349;
    *(uint8_t*)0x7fff001fef96 = t350;
    *(uint8_t*)0x7fff001fef95 = t351;
    *(uint8_t*)0x7fff001fef94 = t352;
    *(uint8_t*)0x7fff001fef93 = t353;
    *(uint8_t*)0x7fff001fef92 = t354;
    *(uint8_t*)0x7fff001fef91 = t355;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t356;
    *(uint8_t*)0x7fff001fef9e = t357;
    *(uint8_t*)0x7fff001fef9d = t358;
    *(uint8_t*)0x7fff001fef9c = t359;
    *(uint8_t*)0x7fff001fef9b = t360;
    *(uint8_t*)0x7fff001fef9a = t361;
    *(uint8_t*)0x7fff001fef99 = t362;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14045aca8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14284f0e1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14284f0f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405b156e: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405b157d: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1405b1589: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t370;
    *(uint8_t*)0x7fff001fede6 = t371;
    *(uint8_t*)0x7fff001fede5 = t372;
    *(uint8_t*)0x7fff001fede4 = t373;
    *(uint8_t*)0x7fff001fede3 = t374;
    *(uint8_t*)0x7fff001fede2 = t375;
    *(uint8_t*)0x7fff001fede1 = t376;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1405b15b9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x400d5327639d01d0;

    // 0x1405b15bf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2850;

    // 0x1405b15d0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x1405b15fb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2920;

    // 0x1405b1604: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t377;
    *(uint8_t*)0x7fff001fedde = t378;
    *(uint8_t*)0x7fff001feddd = t379;
    *(uint8_t*)0x7fff001feddc = t380;
    *(uint8_t*)0x7fff001feddb = t381;
    *(uint8_t*)0x7fff001fedda = t382;
    *(uint8_t*)0x7fff001fedd9 = t383;
    *(uint64_t*)0x7fff001fedd8 = v2939;

    // 0x1405b1610: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t384;
    *(uint8_t*)0x7fff001fedae = t385;
    *(uint8_t*)0x7fff001fedad = t386;
    *(uint8_t*)0x7fff001fedac = t387;
    *(uint8_t*)0x7fff001fedab = t388;
    *(uint8_t*)0x7fff001fedaa = t389;
    *(uint8_t*)0x7fff001feda9 = t390;
    *(uint64_t*)0x7fff001feda8 = v2952;

    // 0x1405b161f: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2965;

    // 0x1405b162b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t391;
    *(uint8_t*)0x7fff001fed2e = t392;
    *(uint8_t*)0x7fff001fed2d = t393;
    *(uint8_t*)0x7fff001fed2c = t394;
    *(uint8_t*)0x7fff001fed2b = t395;
    *(uint8_t*)0x7fff001fed2a = t396;
    *(uint8_t*)0x7fff001fed29 = t397;
    *(uint64_t*)0x7fff001fed28 = v2978;

    // 0x1405b163a: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2991;

    // 0x1405b1646: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t398;
    *(uint8_t*)0x7fff001fed26 = t399;
    *(uint8_t*)0x7fff001fed25 = t400;
    *(uint8_t*)0x7fff001fed24 = t401;
    *(uint8_t*)0x7fff001fed23 = t402;
    *(uint8_t*)0x7fff001fed22 = t403;
    *(uint8_t*)0x7fff001fed21 = t404;
    *(uint64_t*)0x7fff001fed20 = v3004;

    // 0x1405b1655: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t405;
    *(uint8_t*)0x7fff001fed1e = t406;
    *(uint8_t*)0x7fff001fed1d = t407;
    *(uint8_t*)0x7fff001fed1c = t408;
    *(uint8_t*)0x7fff001fed1b = t409;
    *(uint8_t*)0x7fff001fed1a = t410;
    *(uint8_t*)0x7fff001fed19 = t411;
    *(uint64_t*)0x7fff001fed18 = v3017;

    // 0x1405b16cb: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3036;

    // 0x1405b16fe: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3081;

    // 0x1405b175a: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1405b177f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405b17c8: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x1405b18ae: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405b18ce: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405b18d7: test r12d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405b18fb: mov dword ptr [rsi + rbx], r14d
    *(uint32_t*)0x7fff001fed90 = 0xffffffff;

    // 0x1405b1926: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v3888;

    // 0x1405b1974: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3974;

    // 0x1405b199c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3371;

    // 0x1405b19b3: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xef92464e2924dbb0;

    // 0x1405b19ba: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4066;

    // 0x1405b19e7: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3496;

    // 0x1405b1a20: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1405b1a39: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x1405b1aaf: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8;

    // 0x1405b1ba8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc1f06460298beb4c;

    // 0x1405b1bb5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4678;

    // 0x1405b1bc9: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v4724;

    // 0x1405b1c19: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4805;

    // 0x1405b1cf7: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v5062;

    // 0x1405b1d01: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x36;
    *(uint8_t*)0x7fff001fed4e = 0x9a;
    *(uint8_t*)0x7fff001fed4d = 0xd4;
    *(uint8_t*)0x7fff001fed4c = 0x4a;
    *(uint8_t*)0x7fff001fed4b = 0x1a;
    *(uint8_t*)0x7fff001fed4a = 0x6c;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v5077;

    // 0x1405b1d2d: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4165;

    // 0x1405b1d5d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x404a029036f72729;

    // 0x1405b1d6d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5206;

    // 0x1405b1da2: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xe9;
    *(uint8_t*)0x7fff001fed56 = 0x9f;
    *(uint8_t*)0x7fff001fed55 = 0x63;
    *(uint8_t*)0x7fff001fed54 = 0x10;
    *(uint8_t*)0x7fff001fed53 = 0x4e;
    *(uint8_t*)0x7fff001fed52 = 0xd;
    *(uint8_t*)0x7fff001fed51 = 0xb;
    *(uint64_t*)0x7fff001fed50 = v5277;

    // 0x1405b1e7c: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5524;

    // 0x1405b1ed2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x704d627f8f7e02f0;

    // 0x1405b1ee6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5646;

    // 0x1405b1f19: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v5717;

    // 0x1405b1f3e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5767;

    // 0x1405b1f77: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v5847;

    // 0x1405b1f88: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5874;

    // 0x1405b20a5: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v6200;

    // 0x1405b212b: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6282;

    // 0x1405b2141: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6452;

    // 0x1405b214c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6470;

    // 0x1405b2154: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v6488;

    // 0x1405b2173: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v6544;

    // 0x1405b2188: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t412;
    *(uint8_t*)0x7fff001fede6 = t413;
    *(uint8_t*)0x7fff001fede5 = t414;
    *(uint8_t*)0x7fff001fede4 = t415;
    *(uint8_t*)0x7fff001fede3 = t416;
    *(uint8_t*)0x7fff001fede2 = t417;
    *(uint8_t*)0x7fff001fede1 = t418;
    *(uint64_t*)0x7fff001fede0 = v6586;

    // 0x1405b2193: mov eax, r10d
    *(bytes<0>*)<sym> = t419;

    // 0x1405b2196: and eax, 0x37d7a8
    *(bytes<0>*)<sym> = t420;

    // 0x1405b219b: add eax, eax
    *(bytes<0>*)<sym> = t421;

    // 0x1405b21a3: lea ebx, [r10 + r8]
    *(bytes<0>*)<sym> = t422;

    // 0x1405b21ac: and ebx, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x1405b21ae: neg eax
    *(bytes<0>*)<sym> = t424;

    // 0x1405b21b0: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t425;

    // 0x1405b21b4: add edx, 0x1037d7a8
    *(bytes<0>*)<sym> = t426;

    // 0x1405b21ba: and edx, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x1405b21ca: and edi, 0x7b265dd
    *(bytes<0>*)<sym> = t428;

    // 0x1405b21d2: cmp ebx, r8d
    *(bytes<0>*)<sym> = t429;

    // 0x1405b21dc: cmp edx, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x1405b21e2: add ecx, esi
    *(bytes<0>*)<sym> = t431;

    // 0x1405b21ea: lea r8d, [rcx + r12]
    *(bytes<0>*)<sym> = t432;

    // 0x1405b21f1: sub r8d, edi
    *(bytes<0>*)<sym> = t433;

    // 0x1405b21f4: sub r8d, r13d
    *(bytes<0>*)<sym> = t434;

    // 0x1405b2206: and ebx, eax
    *(bytes<0>*)<sym> = t435;

    // 0x1405b2208: and r9d, eax
    *(bytes<0>*)<sym> = t436;

    // 0x1405b2221: cmp ebx, r12d
    *(bytes<0>*)<sym> = t437;

    // 0x1405b2228: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t438;

    // 0x1405b2237: add edi, r13d
    *(bytes<0>*)<sym> = t439;

    // 0x1405b2240: cmp r9d, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x1405b225b: mov qword ptr [rbx + rdi], r9
    *(uint64_t*)0x7fff001fed90 = v6889;

    // 0x1405b226e: movzx eax, sil
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x1405b22b2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t443;
    *(uint8_t*)0x7fff001fedde = t444;
    *(uint8_t*)0x7fff001feddd = t445;
    *(uint8_t*)0x7fff001feddc = t446;
    *(uint8_t*)0x7fff001feddb = t447;
    *(uint8_t*)0x7fff001fedda = t448;
    *(uint8_t*)0x7fff001fedd9 = t449;
    *(uint64_t*)0x7fff001fedd8 = v7023;

    // 0x1405b22ca: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7066;

    // 0x1405b230d: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1405b2316: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405b233f: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1405b2346: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x8;

    // 0x1405b2355: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0xfff80000;

    // 0x1405b236a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7284;

    // 0x1405b2375: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7284;

    // 0x1405b237d: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
    *(uint64_t*)0x7fff001fee48 = v7310;

    // 0x1405b2386: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
    *(uint64_t*)0x7fff001fee70 = v7323;

    // 0x1405b238b: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t464;
    *(uint8_t*)0x7fff001feece = t465;
    *(uint8_t*)0x7fff001feecd = t466;
    *(uint8_t*)0x7fff001feecc = t467;
    *(uint8_t*)0x7fff001feecb = t468;
    *(uint8_t*)0x7fff001feeca = t469;
    *(uint8_t*)0x7fff001feec9 = t470;
    *(uint64_t*)0x7fff001feec8 = v7056;

    // 0x1405b2396: mov qword ptr [r12 + 0xa8], r9
    *(uint64_t*)0x7fff001feee8 = v7096;

    // 0x1405b23a4: test r13d, 0x1ff80001
    *(bytes<0>*)<sym> = 0x1ff80000;

    // 0x1405b23de: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t471;
    *(uint8_t*)0x7fff001fef2e = t472;
    *(uint8_t*)0x7fff001fef2d = t473;
    *(uint8_t*)0x7fff001fef2c = t474;
    *(uint8_t*)0x7fff001fef2b = t475;
    *(uint8_t*)0x7fff001fef2a = t476;
    *(uint8_t*)0x7fff001fef29 = t477;
    *(uint64_t*)0x7fff001fef28 = v7446;

    // 0x1405b247c: and esi, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1405b24b0: cmp r10, r11
    *(bytes<0>*)<sym> = t479;

    // 0x1405b24b3: adc esi, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x1405b24b9: cmp r10, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x1405b24bc: sbb esi, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x1405b24be: mov qword ptr [r12 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v7544;

    // 0x1405b2506: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t483;
    *(uint8_t*)0x7fff001fef9e = t484;
    *(uint8_t*)0x7fff001fef9d = t485;
    *(uint8_t*)0x7fff001fef9c = t486;
    *(uint8_t*)0x7fff001fef9b = t487;
    *(uint8_t*)0x7fff001fef9a = t488;
    *(uint8_t*)0x7fff001fef99 = t489;
    *(uint64_t*)0x7fff001fef98 = v7821;

    // 0x1405b2550: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t490;
    *(uint8_t*)0x7fff001fefb6 = t491;
    *(uint8_t*)0x7fff001fefb5 = t492;
    *(uint8_t*)0x7fff001fefb4 = t493;
    *(uint8_t*)0x7fff001fefb3 = t494;
    *(uint8_t*)0x7fff001fefb2 = t495;
    *(uint8_t*)0x7fff001fefb1 = t496;
    *(uint64_t*)0x7fff001fefb0 = v7944;

    // 0x1405b25ca: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8073;

    // 0x1405b2623: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8168;

    // 0x14220ac1f: push rbp
    *(uint8_t*)0x7fff001fee37 = t497;
    *(uint8_t*)0x7fff001fee36 = t498;
    *(uint8_t*)0x7fff001fee35 = t499;
    *(uint8_t*)0x7fff001fee34 = t500;
    *(uint8_t*)0x7fff001fee33 = t501;
    *(uint8_t*)0x7fff001fee32 = t502;
    *(uint8_t*)0x7fff001fee31 = t503;
    *(uint64_t*)0x7fff001fee30 = v8345;

    // 0x14220ac31: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8374;

    // 0x14220ac3d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t504;
    *(uint8_t*)0x7fff001fee1e = t505;
    *(uint8_t*)0x7fff001fee1d = t506;
    *(uint8_t*)0x7fff001fee1c = t507;
    *(uint8_t*)0x7fff001fee1b = t508;
    *(uint8_t*)0x7fff001fee1a = t509;
    *(uint8_t*)0x7fff001fee19 = t510;
    *(uint64_t*)0x7fff001fee18 = v8387;

    // 0x14220ac6b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe2ef3ea456bf082c;

    // 0x14220acb0: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xe2;
    *(uint8_t*)0x7fff001fed76 = 0xa6;
    *(uint8_t*)0x7fff001fed75 = 0xb2;
    *(uint8_t*)0x7fff001fed74 = 0xbe;
    *(uint8_t*)0x7fff001fed73 = 0xea;
    *(uint8_t*)0x7fff001fed72 = 0xe3;
    *(uint8_t*)0x7fff001fed71 = 0xf3;
    *(uint64_t*)0x7fff001fed70 = v8488;

    // 0x14220acc6: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8515;

    // 0x14220acd1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8534;

    // 0x14220ace6: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v8372;

    // 0x14220acfb: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t511;
    *(uint8_t*)0x7fff001fee06 = t512;
    *(uint8_t*)0x7fff001fee05 = t513;
    *(uint8_t*)0x7fff001fee04 = t514;
    *(uint8_t*)0x7fff001fee03 = t515;
    *(uint8_t*)0x7fff001fee02 = t516;
    *(uint8_t*)0x7fff001fee01 = t517;
    *(uint64_t*)0x7fff001fee00 = v8572;

    // 0x14220ad06: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8585;

    // 0x14220ad14: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8598;

    // 0x14220ad22: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t518;
    *(uint8_t*)0x7fff001fee26 = t519;
    *(uint8_t*)0x7fff001fee25 = t520;
    *(uint8_t*)0x7fff001fee24 = t521;
    *(uint8_t*)0x7fff001fee23 = t522;
    *(uint8_t*)0x7fff001fee22 = t523;
    *(uint8_t*)0x7fff001fee21 = t524;
    *(uint64_t*)0x7fff001fee20 = v8611;

    // 0x14220ad2d: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xc2;
    *(uint8_t*)0x7fff001fed8e = 0x25;
    *(uint8_t*)0x7fff001fed8d = 0x93;
    *(uint8_t*)0x7fff001fed8c = 0xbb;
    *(uint8_t*)0x7fff001fed8b = 0x79;
    *(uint8_t*)0x7fff001fed8a = 0x73;
    *(uint8_t*)0x7fff001fed89 = 0x48;
    *(uint64_t*)0x7fff001fed88 = v8624;

    // 0x14220ad3e: movdqu xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x14032d257 = 0x0;
    *(uint8_t*)0x14032d256 = 0x0;
    *(uint8_t*)0x14032d255 = 0x0;
    *(uint8_t*)0x14032d254 = 0x0;
    *(uint8_t*)0x14032d253 = 0x0;
    *(uint8_t*)0x14032d252 = 0x0;
    *(uint8_t*)0x14032d251 = 0x0;
    *(uint8_t*)0x14032d250 = 0x0;
    *(uint8_t*)0x14032d24f = 0x0;
    *(uint8_t*)0x14032d24e = 0x0;
    *(uint8_t*)0x14032d24d = 0x0;
    *(uint8_t*)0x14032d24c = 0x0;
    *(uint8_t*)0x14032d24b = 0x0;
    *(uint8_t*)0x14032d24a = 0x0;
    *(uint8_t*)0x14032d249 = 0x0;
    *(uint128_t*)0x14032d248 = 0x0;

    // 0x14220ad78: movdqu xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x14032d247 = 0x0;
    *(uint8_t*)0x14032d246 = 0x0;
    *(uint8_t*)0x14032d245 = 0x0;
    *(uint8_t*)0x14032d244 = 0x0;
    *(uint8_t*)0x14032d243 = 0x0;
    *(uint8_t*)0x14032d242 = 0x0;
    *(uint8_t*)0x14032d241 = 0x0;
    *(uint8_t*)0x14032d240 = 0x0;
    *(uint8_t*)0x14032d23f = 0x0;
    *(uint8_t*)0x14032d23e = 0x0;
    *(uint8_t*)0x14032d23d = 0x0;
    *(uint8_t*)0x14032d23c = 0x0;
    *(uint8_t*)0x14032d23b = 0x0;
    *(uint8_t*)0x14032d23a = 0x0;
    *(uint8_t*)0x14032d239 = 0x0;
    *(uint128_t*)0x14032d238 = 0x0;

    // 0x14220ada5: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v8432;

    // 0x14220add6: cmp r11, 0x40
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x14220ae16: cmp r15, r11
    *(bytes<0>*)<sym> = 0xb8474164855bc7af;

    // 0x14220ae2a: cmp r15, r11
    *(bytes<0>*)<sym> = 0xb8474164855bc7b0;

    // 0x14220ae3b: mov byte ptr [r11 + r9], bl
    *(uint8_t*)0x14032d230 = 0x0;

    // 0x14220ae8d: mov qword ptr [r9 + r10], rbx
    *(uint64_t*)0x7fff001ff040 = v9020;

    // 0x14220ae98: cmp r9, r8
    *(bytes<0>*)<sym> = 0x48;

    // 0x14220aeb7: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v9098;

    // 0x14220aec5: cmp rax, 0x50
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x14220af92: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v9174;

    // 0x14220b00d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x18b07165dfdfca4e;

    // 0x14220b0c3: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v8430;

    // 0x14220b0d7: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v9578;

    // 0x14220b0ec: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v9776;

    // 0x14220b13b: cmp r9, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x14220b170: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v9932;

    // 0x14220b228: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v10157;

    // 0x14220b243: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v10197;

    // 0x14220b24a: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v8936;

    // 0x14220b261: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10245;

    // 0x14220b2b1: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10340;

    // 0x14220b2c6: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v10364;

    // 0x14220b31a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v8402;

    // 0x14220b31e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x56f6ee92ec60be9e;

    // 0x14220b3a2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10632;

    // 0x14220b3ba: cmp r15, rcx
    *(bytes<0>*)<sym> = t526;

    // 0x14220b3fa: cmp r15, rcx
    *(bytes<0>*)<sym> = t527;

    // 0x14220b400: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t528;
    *(uint8_t*)0x7fff001fee2f = t528;

    // 0x14220b42f: mov edx, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x14220b446: cmp r15, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x14220b4bd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10984;

    // 0x14220b4e7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11034;

    // 0x14220b50f: mov qword ptr [r11], rsi
    *(uint64_t*)0x7fff001fee40 = v10992;

    // 0x14220b512: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t531;
    *(uint8_t*)0x7fff001feece = t532;
    *(uint8_t*)0x7fff001feecd = t533;
    *(uint8_t*)0x7fff001feecc = t534;
    *(uint8_t*)0x7fff001feecb = t535;
    *(uint8_t*)0x7fff001feeca = t536;
    *(uint8_t*)0x7fff001feec9 = t537;
    *(uint64_t*)0x7fff001feec8 = v11097;

    // 0x14220b550: mov qword ptr [r11 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v11190;

    // 0x14220b5d3: mov qword ptr [r11 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v11343;

    // 0x14220b5da: mov qword ptr [r11 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v11351;

    // 0x14220b634: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11460;

    // 0x14220b6a1: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11580;

    // 0x14220b6af: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v11599;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11756;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t538;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v7953;
    *(uint8_t*)0x7fff001ff00e = v7954;
    *(uint8_t*)0x7fff001ff00d = v7955;
    *(uint8_t*)0x7fff001ff00c = v7956;
    *(uint8_t*)0x7fff001ff00b = v7957;
    *(uint8_t*)0x7fff001ff00a = v7958;
    *(uint8_t*)0x7fff001ff009 = v7959;
    *(uint128_t*)0x7fff001ff008 = v11842;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t539;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v11199;
    *(uint8_t*)0x7fff001feff6 = v11200;
    *(uint8_t*)0x7fff001feff5 = v11201;
    *(uint8_t*)0x7fff001feff4 = v11202;
    *(uint8_t*)0x7fff001feff3 = v11203;
    *(uint8_t*)0x7fff001feff2 = v11204;
    *(uint8_t*)0x7fff001feff1 = v11205;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v11903;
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
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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
    *(bytes<0>*)<sym> = t540;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v11994;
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
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t541;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v12055;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t542;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v7711;
    *(uint8_t*)0x7fff001fef8e = v7712;
    *(uint8_t*)0x7fff001fef8d = v7713;
    *(uint8_t*)0x7fff001fef8c = v7714;
    *(uint8_t*)0x7fff001fef8b = v7715;
    *(uint8_t*)0x7fff001fef8a = v7716;
    *(uint8_t*)0x7fff001fef89 = v7717;
    *(uint128_t*)0x7fff001fef88 = v12086;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t543;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v7455;
    *(uint8_t*)0x7fff001fef86 = v7456;
    *(uint8_t*)0x7fff001fef85 = v7457;
    *(uint8_t*)0x7fff001fef84 = v7458;
    *(uint8_t*)0x7fff001fef83 = v7459;
    *(uint8_t*)0x7fff001fef82 = v7460;
    *(uint8_t*)0x7fff001fef81 = v7461;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v12117;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v11119;
    *(uint8_t*)0x7fff001fef26 = v11120;
    *(uint8_t*)0x7fff001fef25 = v11121;
    *(uint8_t*)0x7fff001fef24 = v11122;
    *(uint8_t*)0x7fff001fef23 = v11123;
    *(uint8_t*)0x7fff001fef22 = v11124;
    *(uint8_t*)0x7fff001fef21 = v11125;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v12298;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t545;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v12389;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t546;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v7326;
    *(uint8_t*)0x7fff001feece = v7327;
    *(uint8_t*)0x7fff001feecd = v7328;
    *(uint8_t*)0x7fff001feecc = v7329;
    *(uint8_t*)0x7fff001feecb = v7330;
    *(uint8_t*)0x7fff001feeca = v7331;
    *(uint8_t*)0x7fff001feec9 = v7332;
    *(uint128_t*)0x7fff001feec8 = v12450;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t547;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v7313;
    *(uint8_t*)0x7fff001feea6 = v7314;
    *(uint8_t*)0x7fff001feea5 = v7315;
    *(uint8_t*)0x7fff001feea4 = v7316;
    *(uint8_t*)0x7fff001feea3 = v7317;
    *(uint8_t*)0x7fff001feea2 = v7318;
    *(uint8_t*)0x7fff001feea1 = v7319;
    *(uint8_t*)0x7fff001feea0 = v7320;
    *(uint8_t*)0x7fff001fee9f = v11108;
    *(uint8_t*)0x7fff001fee9e = v11109;
    *(uint8_t*)0x7fff001fee9d = v11110;
    *(uint8_t*)0x7fff001fee9c = v11111;
    *(uint8_t*)0x7fff001fee9b = v11112;
    *(uint8_t*)0x7fff001fee9a = v11113;
    *(uint8_t*)0x7fff001fee99 = v11114;
    *(uint128_t*)0x7fff001fee98 = v12541;

    // 0x141951ede: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee98 = v12596;

    // 0x141951eef: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff038 = v12617;

    // 0x14220ac1f: push rbp
    *(uint8_t*)0x7fff001fee87 = t548;
    *(uint8_t*)0x7fff001fee86 = t549;
    *(uint8_t*)0x7fff001fee85 = t550;
    *(uint8_t*)0x7fff001fee84 = t551;
    *(uint8_t*)0x7fff001fee83 = t552;
    *(uint8_t*)0x7fff001fee82 = t553;
    *(uint8_t*)0x7fff001fee81 = t554;
    *(uint64_t*)0x7fff001fee80 = v11752;

    // 0x14220ac31: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee4f = 0x58;
    *(uint8_t*)0x7fff001fee4e = 0xe8;
    *(uint8_t*)0x7fff001fee4d = 0xa5;
    *(uint8_t*)0x7fff001fee4c = 0x4c;
    *(uint8_t*)0x7fff001fee4b = 0xb5;
    *(uint8_t*)0x7fff001fee4a = 0xa3;
    *(uint8_t*)0x7fff001fee49 = 0x50;
    *(uint64_t*)0x7fff001fee48 = v12680;

    // 0x14220ac3d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee6f = t555;
    *(uint8_t*)0x7fff001fee6e = t556;
    *(uint8_t*)0x7fff001fee6d = t557;
    *(uint8_t*)0x7fff001fee6c = t558;
    *(uint8_t*)0x7fff001fee6b = t559;
    *(uint8_t*)0x7fff001fee6a = t560;
    *(uint8_t*)0x7fff001fee69 = t561;
    *(uint64_t*)0x7fff001fee68 = v12693;

    // 0x14220ac6b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x889eec51781ce14a;

    // 0x14220acb0: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fedc7 = 0x4;
    *(uint8_t*)0x7fff001fedc6 = 0x77;
    *(uint8_t*)0x7fff001fedc5 = 0x5c;
    *(uint8_t*)0x7fff001fedc4 = 0xd0;
    *(uint8_t*)0x7fff001fedc3 = 0xb;
    *(uint8_t*)0x7fff001fedc2 = 0x45;
    *(uint8_t*)0x7fff001fedc1 = 0xdc;
    *(uint64_t*)0x7fff001fedc0 = v12794;

    // 0x14220acc6: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fedb7 = 0x21;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0xaa;
    *(uint8_t*)0x7fff001fedb4 = 0x11;
    *(uint8_t*)0x7fff001fedb3 = 0x20;
    *(uint8_t*)0x7fff001fedb2 = 0x61;
    *(uint8_t*)0x7fff001fedb1 = 0xe9;
    *(uint64_t*)0x7fff001fedb0 = v12821;

    // 0x14220acd1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v12840;

    // 0x14220ace6: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v12678;

    // 0x14220acfb: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v12878;

    // 0x14220ad06: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12891;

    // 0x14220ad14: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12904;

    // 0x14220ad22: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee77 = t562;
    *(uint8_t*)0x7fff001fee76 = t563;
    *(uint8_t*)0x7fff001fee75 = t564;
    *(uint8_t*)0x7fff001fee74 = t565;
    *(uint8_t*)0x7fff001fee73 = t566;
    *(uint8_t*)0x7fff001fee72 = t567;
    *(uint8_t*)0x7fff001fee71 = t568;
    *(uint64_t*)0x7fff001fee70 = v12917;

    // 0x14220ad2d: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12930;

    // 0x14220ad78: movdqu xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0xff;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint128_t*)0x7fff001fed90 = 0xffffffffffffffff21d0aa112061e91a;

    // 0x14220ada5: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v12738;

    // 0x14220add6: cmp r11, 0x40
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x14220ae16: cmp r15, r11
    *(bytes<0>*)<sym> = 0x5df6ef11a6b9a0cd;

    // 0x14220ae19: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee7d = 0x0;

    // 0x14220ae2a: cmp r15, r11
    *(bytes<0>*)<sym> = 0x5df6ef11a6b9a0ce;

    // 0x14220ae8d: mov qword ptr [r9 + r10], rbx
    *(uint8_t*)0x7fff001fed97 = 0x83;
    *(uint8_t*)0x7fff001fed96 = 0xee;
    *(uint8_t*)0x7fff001fed95 = 0xb2;
    *(uint8_t*)0x7fff001fed94 = 0xba;
    *(uint8_t*)0x7fff001fed93 = 0x3e;
    *(uint8_t*)0x7fff001fed92 = 0xf3;
    *(uint8_t*)0x7fff001fed91 = 0x16;
    *(uint64_t*)0x7fff001fed90 = v13326;

    // 0x14220ae98: cmp r9, r8
    *(bytes<0>*)<sym> = 0x48;

    // 0x14220aeb7: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fede7 = 0x83;
    *(uint8_t*)0x7fff001fede6 = 0xee;
    *(uint8_t*)0x7fff001fede5 = 0xb2;
    *(uint8_t*)0x7fff001fede4 = 0xba;
    *(uint8_t*)0x7fff001fede3 = 0x3e;
    *(uint8_t*)0x7fff001fede2 = 0xf3;
    *(uint8_t*)0x7fff001fede1 = 0x16;
    *(uint64_t*)0x7fff001fede0 = v13404;

    // 0x14220aec5: cmp rax, 0x50
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x14220af92: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fedef = 0x83;
    *(uint8_t*)0x7fff001fedee = 0xee;
    *(uint8_t*)0x7fff001feded = 0xb2;
    *(uint8_t*)0x7fff001fedec = 0xba;
    *(uint8_t*)0x7fff001fedeb = 0x3e;
    *(uint8_t*)0x7fff001fedea = 0xf3;
    *(uint8_t*)0x7fff001fede9 = 0x16;
    *(uint64_t*)0x7fff001fede8 = v13480;

    // 0x14220b00d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbd2615c8cc0646e8;

    // 0x14220b0c3: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12736;

    // 0x14220b0d7: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13884;

    // 0x14220b0ec: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14082;

    // 0x14220b13b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbc254680b953e81;

    // 0x14220b170: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14238;

    // 0x14220b228: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee2f = 0xd2;
    *(uint8_t*)0x7fff001fee2e = 0x56;
    *(uint8_t*)0x7fff001fee2d = 0xc9;
    *(uint8_t*)0x7fff001fee2c = 0x35;
    *(uint8_t*)0x7fff001fee2b = 0x17;
    *(uint8_t*)0x7fff001fee2a = 0xed;
    *(uint8_t*)0x7fff001fee29 = 0x77;
    *(uint64_t*)0x7fff001fee28 = v14463;

    // 0x14220b243: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee37 = 0xf9;
    *(uint8_t*)0x7fff001fee36 = 0x58;
    *(uint8_t*)0x7fff001fee35 = 0xa4;
    *(uint8_t*)0x7fff001fee34 = 0xb1;
    *(uint8_t*)0x7fff001fee33 = 0x2c;
    *(uint8_t*)0x7fff001fee32 = 0xbe;
    *(uint8_t*)0x7fff001fee31 = 0xa0;
    *(uint64_t*)0x7fff001fee30 = v14503;

    // 0x14220b24a: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13242;

    // 0x14220b261: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14551;

    // 0x14220b2b1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee47 = 0x45;
    *(uint8_t*)0x7fff001fee46 = 0x4a;
    *(uint8_t*)0x7fff001fee45 = 0x48;
    *(uint8_t*)0x7fff001fee44 = 0x89;
    *(uint8_t*)0x7fff001fee43 = 0x1f;
    *(uint8_t*)0x7fff001fee42 = 0xdd;
    *(uint8_t*)0x7fff001fee41 = 0xc3;
    *(uint64_t*)0x7fff001fee40 = v14646;

    // 0x14220b2c6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v14670;

    // 0x14220b31a: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee5f = 0xd6;
    *(uint8_t*)0x7fff001fee5e = 0x46;
    *(uint8_t*)0x7fff001fee5d = 0xce;
    *(uint8_t*)0x7fff001fee5c = 0x9f;
    *(uint8_t*)0x7fff001fee5b = 0x9;
    *(uint8_t*)0x7fff001fee5a = 0xca;
    *(uint8_t*)0x7fff001fee59 = 0x84;
    *(uint64_t*)0x7fff001fee58 = v12708;

    // 0x14220b31e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfca69c400dbe97bc;

    // 0x14220b387: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee7e = 0x0;

    // 0x14220b3a2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v14938;

    // 0x14220b3ba: cmp r15, rcx
    *(bytes<0>*)<sym> = t569;

    // 0x14220b3fa: cmp r15, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x14220b400: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee7f = t571;
    *(uint8_t*)0x7fff001fee7f = t571;

    // 0x14220b42f: mov edx, r9d
    *(bytes<0>*)<sym> = t572;

    // 0x14220b446: cmp r15, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x14220b4bd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee77 = 0x7;
    *(uint8_t*)0x7fff001fee76 = 0xc4;
    *(uint8_t*)0x7fff001fee75 = 0x3e;
    *(uint8_t*)0x7fff001fee74 = 0xc1;
    *(uint8_t*)0x7fff001fee73 = 0xcf;
    *(uint8_t*)0x7fff001fee72 = 0x26;
    *(uint8_t*)0x7fff001fee71 = 0xbb;
    *(uint64_t*)0x7fff001fee70 = v15290;

    // 0x14220b4e7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v15340;

    // 0x14220b50f: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee9f = 0x7;
    *(uint8_t*)0x7fff001fee9e = 0xc4;
    *(uint8_t*)0x7fff001fee9d = 0x3e;
    *(uint8_t*)0x7fff001fee9c = 0xc1;
    *(uint8_t*)0x7fff001fee9b = 0xcf;
    *(uint8_t*)0x7fff001fee9a = 0x26;
    *(uint8_t*)0x7fff001fee99 = 0xbb;
    *(uint64_t*)0x7fff001fee98 = v15298;

    // 0x14220b512: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v15403;

    // 0x14220b550: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v15496;

    // 0x14220b5d3: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v15649;

    // 0x14220b5da: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v15657;

    // 0x14220b634: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001ff037 = 0x35;
    *(uint8_t*)0x7fff001ff036 = 0xa2;
    *(uint8_t*)0x7fff001ff035 = 0x6f;
    *(uint8_t*)0x7fff001ff034 = 0x8e;
    *(uint8_t*)0x7fff001ff033 = 0xfa;
    *(uint8_t*)0x7fff001ff032 = 0xf0;
    *(uint8_t*)0x7fff001ff031 = 0xe2;
    *(uint64_t*)0x7fff001ff030 = v15766;

    // 0x14220b6a1: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff03f = 0x59;
    *(uint8_t*)0x7fff001ff03e = 0x31;
    *(uint8_t*)0x7fff001ff03d = 0x92;
    *(uint8_t*)0x7fff001ff03c = 0x1e;
    *(uint8_t*)0x7fff001ff03b = 0x20;
    *(uint8_t*)0x7fff001ff03a = 0x5d;
    *(uint8_t*)0x7fff001ff039 = 0xda;
    *(uint64_t*)0x7fff001ff038 = v15886;

    // 0x14220b6af: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x1;
    *(uint8_t*)0x7fff001ff043 = 0x40;
    *(uint8_t*)0x7fff001ff042 = 0x42;
    *(uint8_t*)0x7fff001ff041 = 0x46;
    *(uint64_t*)0x7fff001ff040 = v15905;

    // 0x1404417a4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x44;
    *(uint8_t*)0x7fff001fee91 = 0x17;
    *(uint64_t*)0x7fff001fee90 = 0x1404417a9;
```
