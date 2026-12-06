# Devirtualized pseudocode — chain bdll_18039ffbf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039ffbf` |
| seed | `0xdee0276983cdf566` |
| insns_emulated | `10000` |
| expected_insns | `2911` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12c2f52c52b0b92c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2650 |
| raw mem_writes | 16914 |
| stmts after lifting | 19564 |
| constant-only writes before fold | 17188 |
| constant-only writes after fold  | 17188 |
| byte-stores coalesced | 322 |
| stmts killed by DCE | 16487 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.47 |

## Final register state (meta.final_regs)

```
   rax = 0x12c2f52c52b082b6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x12c2f52c52b0b92e
```

## CSE common sub-expressions

```
    t1 = (v2818 + v2822)
    t2 = (v2818 >> 0x22)
    t3 = (v2824 & v2833)
    t4 = zext<?>(v2850)
    t5 = (v2851 << 0x22)
    t6 = (v2859 | v2835)
    t7 = concat(extract<63:8>(v2835), 0x0)
    t8 = (v2998 - v2866)
    t9 = (v3242 + v3133)
   t10 = (v3133 >> 0x22)
   t11 = zext<?>(v3389)
   t12 = (v3335 & v3296)
   t13 = zext<?>(v3428)
   t14 = (v3445 << 0x22)
   t15 = (v3453 | v3413)
   t16 = (v4829 ^ v4825)
   t17 = (v4831 * v4825)
   t18 = (v4842 >> 0x3c)
   t19 = (v4851 >> 0x20)
   t20 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t21 = (v4869 ^ v4867)
   t22 = (v4873 * v4867)
   t23 = (v4884 >> 0x3c)
   t24 = (v4893 >> 0x20)
   t25 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
   t26 = (v4860 ^ v4838)
   t27 = (v4909 * v4825)
   t28 = (v4902 ^ v4880)
   t29 = (v4920 * v4867)
   t30 = (v4927 ^ v4916)
   t31 = (v4938 ^ v4931)
   t32 = (v4949 ^ v4947)
   t33 = (v4951 * v4947)
   t34 = (v4962 >> 0x3c)
   t35 = (v4971 >> 0x20)
   t36 = (v4973 >> (zext<64>(extract<7:0>(v4964)) & 0x3f))
   t37 = (v4980 ^ v4958)
   t38 = (v4987 * v4947)
   t39 = (v4994 ^ v4916)
   t40 = (v5005 ^ v4998)
   t41 = (v5016 ^ v5014)
   t42 = (v5018 * v5014)
   t43 = (v5029 >> 0x3c)
   t44 = (v5038 >> 0x20)
   t45 = (v5040 >> (zext<64>(extract<7:0>(v5031)) & 0x3f))
   t46 = (v5007 | v4940)
   t47 = (v5047 ^ v5025)
   t48 = (v5061 * v5014)
   t49 = (v5068 ^ v4916)
   t50 = (v5079 ^ v5072)
   t51 = (v5081 | v5054)
   t52 = concat(0x0, ((v5138 == 1) ? 0x1 : 0x0))
   t53 = (v5166 ^ v5164)
   t54 = (v5168 * v5164)
   t55 = (v5179 >> 0x3c)
   t56 = (v5188 >> 0x20)
   t57 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
   t58 = (v5197 ^ v5175)
   t59 = (v5204 * v5164)
   t60 = (v5211 ^ v4916)
   t61 = (v5215 - v4817)
   t62 = (v5238 + v5230)
   t63 = concat(extract<63:8>(v5240), 0x0)
   t64 = zext<?>(v5452)
   t65 = concat(extract<63:8>(v5453), 0x0)
   t66 = (v5908 - v5910)
   t67 = (v5956 + v5910)
   t68 = (v5992 - v5994)
   t69 = (v6004 + v5994)
   t70 = (v6029 - v6027)
   t71 = (v5629 - v6027)
   t72 = (v6054 - v6050)
   t73 = (v6031 - v6076)
   t74 = (v6076 + v6027)
   t75 = -(v6108)
   t76 = (v6177 - v6179)
   t77 = (v5650 - v6179)
   t78 = (v6195 - v6191)
   t79 = (v6179 + v6215)
   t80 = (v6181 - v6215)
   t81 = -(v6245)
   t82 = (v6027 - v6320)
   t83 = (v6330 + v6320)
   t84 = (v6469 - v6471)
   t85 = (v6481 + v6471)
   t86 = zext<?>(v6850)
   t87 = zext<?>(v6971)
   t88 = zext<?>(v7002)
   t89 = zext<?>(v7093)
   t90 = zext<?>(v7184)
   t91 = zext<?>(v7215)
   t92 = zext<?>(v7246)
   t93 = zext<?>(v7307)
   t94 = zext<?>(v7338)
   t95 = zext<?>(v7459)
   t96 = zext<?>(v7550)
   t97 = (v8819 - v8801)
   t98 = (v8829 + v8821)
   t99 = (v10545 >> 0x24)
  t100 = (v10543 + v10554)
  t101 = (v10556 & v10564)
  t102 = zext<?>(v10581)
  t103 = (v10582 << 0x24)
  t104 = (v10566 - v10612)
  t105 = (v10614 + v10605)
  t106 = (v11329 & v11325)
  t107 = (v10554 + v11327)
  t108 = (v11338 & v11325)
  t109 = (v11353 >> 0x28)
  t110 = zext<?>(v11370)
  t111 = zext<?>(v11373)
  t112 = (v11374 << 0x28)
  t113 = (v11382 | v11346)
  t114 = (v11398 - v11389)
  t115 = (v11443 - v11414)
  t116 = (v11433 + v11445)
  t117 = (v11526 - v11414)
  t118 = (v11727 - v11414)
  t119 = (v11729 + v11755)
  t120 = (0xd8 + v11327)
  t121 = (v11790 & v11792)
  t122 = zext<?>(v11809)
  t123 = (v11810 << 0x28)
  t124 = (v11818 | v11794)
  t125 = (v11834 - v11825)
  t126 = (v11879 - v11850)
  t127 = (v11869 + v11881)
  t128 = (v11939 - v11850)
  t129 = (v12115 - v11850)
  t130 = (v12117 + v12134)
  t131 = (v12868 ^ v12864)
  t132 = (v12870 * v12864)
  t133 = (v12881 >> 0x3c)
  t134 = (v12890 >> 0x20)
  t135 = (v12892 >> (zext<64>(extract<7:0>(v12883)) & 0x3f))
  t136 = (v12908 ^ v12906)
  t137 = (v12912 * v12906)
  t138 = (v12923 >> 0x3c)
  t139 = (v12932 >> 0x20)
  t140 = (v12934 >> (zext<64>(extract<7:0>(v12925)) & 0x3f))
  t141 = (v12899 ^ v12877)
  t142 = (v12948 * v12864)
  t143 = (v12941 ^ v12919)
  t144 = (v12961 * v12906)
  t145 = (v12974 ^ v12972)
  t146 = (v12976 * v12972)
  t147 = (v12987 >> 0x3c)
  t148 = (v12996 >> 0x20)
  t149 = (v12998 >> (zext<64>(extract<7:0>(v12989)) & 0x3f))
  t150 = (v13005 ^ v12983)
  t151 = (v13012 * v12972)
  t152 = (v13019 ^ v12968)
  t153 = (v13032 ^ v13030)
  t154 = (v13034 * v13030)
  t155 = (v13045 >> 0x3c)
  t156 = (v13054 >> 0x20)
  t157 = (v13056 >> (zext<64>(extract<7:0>(v13047)) & 0x3f))
  t158 = (v13070 ^ v13023)
  t159 = (v13063 ^ v13041)
  t160 = (v13079 * v13030)
  t161 = (v13086 ^ v12968)
  t162 = (v13097 ^ v13090)
  t163 = (v12959 ^ v12968)
  t164 = (v13161 + v13141)
  t165 = (v13099 | v13072)
  t166 = concat(0x0, ((v13191 == 1) ? 0x1 : 0x0))
  t167 = (v13197 ^ v13195)
  t168 = (v13199 * v13195)
  t169 = (v13210 >> 0x3c)
  t170 = (v13219 >> 0x20)
  t171 = (v13221 >> (zext<64>(extract<7:0>(v13212)) & 0x3f))
  t172 = (v13228 ^ v13206)
  t173 = (v13235 * v13195)
  t174 = (v13242 ^ v12968)
  t175 = concat(0x0, ((v13261 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v13267)
  t177 = (v13177 * v13275)
  t178 = -(v13499)
  t179 = (v13557 + v13549)
  t180 = (v13789 + v13781)
  t181 = (v13791 + v13764)
  t182 = (v14125 + v13883)
  t183 = (v14171 + v14163)
  t184 = (v13549 + v14302)
  t185 = (v14354 + v14346)
  t186 = (v14388 ^ v14384)
  t187 = (v14390 * v14384)
  t188 = (v14401 >> 0x3c)
  t189 = (v14410 >> 0x20)
  t190 = (v14412 >> (zext<64>(extract<7:0>(v14403)) & 0x3f))
  t191 = (v14426 + v14376)
  t192 = (v14419 ^ v14397)
  t193 = (v14436 * v14384)
  t194 = (v14449 ^ v14447)
  t195 = (v14451 * v14447)
  t196 = (v14462 >> 0x3c)
  t197 = (v14471 >> 0x20)
  t198 = (v14473 >> (zext<64>(extract<7:0>(v14464)) & 0x3f))
  t199 = (v14480 ^ v14458)
  t200 = (v14487 * v14447)
  t201 = (v14443 ^ v14494)
  t202 = (v14505 ^ v14498)
  t203 = (v14514 ^ v14518)
  t204 = (v14520 * v14518)
  t205 = (v14531 >> 0x3c)
  t206 = (v14540 >> 0x20)
  t207 = (v14542 >> (zext<64>(extract<7:0>(v14533)) & 0x3f))
  t208 = (v14549 ^ v14527)
  t209 = (v14556 * v14518)
  t210 = (v14563 ^ v14494)
  t211 = (v14574 ^ v14567)
  t212 = (v14576 | v14507)
  t213 = concat(0x5b932, ((v14618 == 1) ? 0x1 : 0x0))
  t214 = (v14631 ^ v14629)
  t215 = (v14635 * v14629)
  t216 = (v14646 >> 0x3c)
  t217 = (v14655 >> 0x20)
  t218 = (v14657 >> (zext<64>(extract<7:0>(v14648)) & 0x3f))
  t219 = (v14664 ^ v14642)
  t220 = (v14671 * v14629)
  t221 = (v14678 ^ v14494)
  t222 = concat(0x0, ((v14697 == 1) ? 0x1 : 0x0))
  t223 = (v14716 ^ v14714)
  t224 = (v14718 * v14714)
  t225 = (v14729 >> 0x3c)
  t226 = (v14738 >> 0x20)
  t227 = (v14740 >> (zext<64>(extract<7:0>(v14731)) & 0x3f))
  t228 = (v14747 ^ v14725)
  t229 = (v14754 * v14714)
  t230 = (v14761 ^ v14494)
  t231 = (v13549 + v14765)
  t232 = (v14843 + v14835)
  t233 = (v14855 + v13499)
  t234 = (v14911 + v14936)
  t235 = (v14992 - v14994)
  t236 = -(v15033)
  t237 = (v15033 + v14994)
  t238 = zext<?>(v15311)
  t239 = zext<?>(v15314)
  t240 = (v15315 + v15315)
  t241 = (v15330 + v15309)
  t242 = (v15332 - v15322)
  t243 = (v15350 & v15352)
  t244 = (v15340 & v15352)
  t245 = (v15342 & v15352)
  t246 = (v15418 - v15395)
  t247 = (v15441 * v15377)
  t248 = (v15447 >> 0x24)
  t249 = (v15456 >> 0x23)
  t250 = zext<?>(v15465)
  t251 = concat(0x0, (((~(v15482) & ~(v15486)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v15490)
  t253 = zext<?>(v15506)
  t254 = zext<?>(v15515)
  t255 = zext<?>(v15524)
  t256 = (v15525 << 0x24)
  t257 = (v15533 | v15368)
  t258 = (v15558 - v15443)
  t259 = (v15560 + v15540)
  t260 = (v15560 + v8010)
  t261 = (v15420 - v15576)
  t262 = (v15576 + v15428)
  t263 = (v15727 - v15718)
  t264 = (v15729 + v15737)
  t265 = (v15747 * v15749)
  t266 = (v15718 + v15751)
  t267 = -(v15755)
  t268 = (v15765 + v15737)
  t269 = (v15739 - v15751)
  t270 = (v15836 + v15828)
  t271 = (v15918 - v15911)
  t272 = (v15749 * v15920)
  t273 = (v15911 + v15928)
  t274 = (v15920 - v15928)
  t275 = -(v15932)
  t276 = (v16059 - v15725)
  t277 = concat(extract<63:8>(v16020), 0x1)
  t278 = (v16135 + v16057)
  t279 = (v16187 - v15309)
  t280 = -(v15309)
  t281 = (v16197 + v15309)
  t282 = (v16203 - v16197)
  t283 = (v16334 | v16312)
  t284 = (v16341 * v16348)
  t285 = (v16297 - v16350)
  t286 = (v16399 + v16407)
  t287 = (v16403 + v16407)
  t288 = (v16407 + v9395)
  t289 = (v16350 + v16291)
  t290 = (v17054 - v17006)
  t291 = (v17056 * v17052)
  t292 = (v17064 + v17006)
  t293 = (v17089 - v17087)
  t294 = (v17136 * v17138)
  t295 = (v17144 - v17140)
  t296 = (v17146 + v10952)
  t297 = (v17164 - v17140)
  t298 = (v17200 + v17184)
  t299 = (v17128 - v17184)
  t300 = (v17293 - v17295)
  t301 = (v17309 - v17295)
  t302 = (v17295 + v17305)
  t303 = (v17311 - v17305)
  t304 = (v17360 * v17362)
  t305 = (v16330 | v13268)
  t306 = (v17368 * v17362)
  t307 = (v17381 * v17379)
  t308 = (v17383 + v17364)
  t309 = (v17375 * v17358)
  t310 = (v17399 * v17362)
  t311 = (v17401 + v17395)
  t312 = (v17379 * v17362)
  t313 = (v17433 + v17429)
  t314 = (v17455 + v17405)
  t315 = (v17483 + v17481)
  t316 = (v17629 * v17138)
  t317 = (v17602 + v17633)
  t318 = (v17619 - v17637)
  t319 = (v17653 + v17645)
  t320 = (v17631 - v17669)
  t321 = (v17685 + v17645)
  t322 = zext<?>(v17695)
  t323 = (v17696 + v17645)
  t324 = (v17706 + v13141)
  t325 = (v17708 * v13268)
  t326 = (v17720 - v17716)
  t327 = (v17730 + v17722)
  t328 = (v17744 * v17138)
  t329 = (v17138 * v17767)
  t330 = (v17773 + v17769)
  t331 = (v17801 + v17793)
  t332 = (v17929 + v17921)
  t333 = (v17966 - v17964)
  t334 = -(v17980)
  t335 = (v18010 - v17980)
  t336 = (v18095 - v18087)
  t337 = (v18109 - v18087)
  t338 = (v18129 + v18127)
  t339 = -(v18087)
  t340 = (v18163 - v18161)
  t341 = (v18179 + v18171)
  t342 = (v18087 + v18161)
  t343 = (v18213 + v18205)
  t344 = (v18276 + v14765)
  t345 = (v18337 + v18329)
  t346 = (v18359 + v18351)
  t347 = (v18361 + 0x706d6)
  t348 = (v18389 + v18381)
  t349 = (v18403 + v18290)
  t350 = (v18453 + v18445)
  t351 = (v18455 + v14946)
  t352 = extract<63:56>(v2059)
  t353 = extract<55:48>(v2059)
  t354 = extract<47:40>(v2059)
  t355 = extract<39:32>(v2059)
  t356 = extract<31:24>(v2059)
  t357 = extract<23:16>(v2059)
  t358 = extract<15:8>(v2059)
  t359 = extract<63:56>(v2050)
  t360 = extract<55:48>(v2050)
  t361 = extract<47:40>(v2050)
  t362 = extract<39:32>(v2050)
  t363 = extract<31:24>(v2050)
  t364 = extract<23:16>(v2050)
  t365 = extract<15:8>(v2050)
  t366 = extract<63:56>(v2056)
  t367 = extract<55:48>(v2056)
  t368 = extract<47:40>(v2056)
  t369 = extract<39:32>(v2056)
  t370 = extract<31:24>(v2056)
  t371 = extract<23:16>(v2056)
  t372 = extract<15:8>(v2056)
  t373 = extract<63:56>(v2048)
  t374 = extract<55:48>(v2048)
  t375 = extract<47:40>(v2048)
  t376 = extract<39:32>(v2048)
  t377 = extract<31:24>(v2048)
  t378 = extract<23:16>(v2048)
  t379 = extract<15:8>(v2048)
  t380 = extract<63:56>(v2049)
  t381 = extract<55:48>(v2049)
  t382 = extract<47:40>(v2049)
  t383 = extract<39:32>(v2049)
  t384 = extract<31:24>(v2049)
  t385 = extract<23:16>(v2049)
  t386 = extract<15:8>(v2049)
  t387 = extract<63:56>(v2055)
  t388 = extract<55:48>(v2055)
  t389 = extract<47:40>(v2055)
  t390 = extract<39:32>(v2055)
  t391 = extract<31:24>(v2055)
  t392 = extract<23:16>(v2055)
  t393 = extract<15:8>(v2055)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2051)
  t402 = extract<55:48>(v2051)
  t403 = extract<47:40>(v2051)
  t404 = extract<39:32>(v2051)
  t405 = extract<31:24>(v2051)
  t406 = extract<23:16>(v2051)
  t407 = extract<15:8>(v2051)
  t408 = extract<63:56>(v2247)
  t409 = extract<55:48>(v2247)
  t410 = extract<47:40>(v2247)
  t411 = extract<39:32>(v2247)
  t412 = extract<31:24>(v2247)
  t413 = extract<23:16>(v2247)
  t414 = extract<15:8>(v2247)
  t415 = extract<63:56>(v2058)
  t416 = extract<55:48>(v2058)
  t417 = extract<47:40>(v2058)
  t418 = extract<39:32>(v2058)
  t419 = extract<31:24>(v2058)
  t420 = extract<23:16>(v2058)
  t421 = extract<15:8>(v2058)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2057)
  t430 = extract<55:48>(v2057)
  t431 = extract<47:40>(v2057)
  t432 = extract<39:32>(v2057)
  t433 = extract<31:24>(v2057)
  t434 = extract<23:16>(v2057)
  t435 = extract<15:8>(v2057)
  t436 = extract<63:56>(v2805)
  t437 = extract<55:48>(v2805)
  t438 = extract<47:40>(v2805)
  t439 = extract<39:32>(v2805)
  t440 = extract<31:24>(v2805)
  t441 = extract<23:16>(v2805)
  t442 = extract<15:8>(v2805)
  t443 = (v2835 - v2822)
  t444 = (extract<31:0>(v2826) + zext<?>(v2844))
  t445 = extract<63:56>(v3012)
  t446 = extract<55:48>(v3012)
  t447 = extract<47:40>(v3012)
  t448 = extract<39:32>(v3012)
  t449 = extract<31:24>(v3012)
  t450 = extract<23:16>(v3012)
  t451 = extract<15:8>(v3012)
  t452 = extract<63:56>(v3038)
  t453 = extract<55:48>(v3038)
  t454 = extract<47:40>(v3038)
  t455 = extract<39:32>(v3038)
  t456 = extract<31:24>(v3038)
  t457 = extract<23:16>(v3038)
  t458 = extract<15:8>(v3038)
  t459 = extract<63:56>(v3051)
  t460 = extract<55:48>(v3051)
  t461 = extract<47:40>(v3051)
  t462 = extract<39:32>(v3051)
  t463 = extract<31:24>(v3051)
  t464 = extract<23:16>(v3051)
  t465 = extract<15:8>(v3051)
  t466 = extract<63:56>(v3064)
  t467 = extract<55:48>(v3064)
  t468 = extract<47:40>(v3064)
  t469 = extract<39:32>(v3064)
  t470 = extract<31:24>(v3064)
  t471 = extract<23:16>(v3064)
  t472 = extract<15:8>(v3064)
  t473 = extract<63:56>(v3079)
  t474 = extract<55:48>(v3079)
  t475 = extract<47:40>(v3079)
  t476 = extract<39:32>(v3079)
  t477 = extract<31:24>(v3079)
  t478 = extract<23:16>(v3079)
  t479 = extract<15:8>(v3079)
  t480 = extract<63:56>(v3094)
  t481 = extract<55:48>(v3094)
  t482 = extract<47:40>(v3094)
  t483 = extract<39:32>(v3094)
  t484 = extract<31:24>(v3094)
  t485 = extract<23:16>(v3094)
  t486 = extract<15:8>(v3094)
  t487 = extract<63:56>(v3107)
  t488 = extract<55:48>(v3107)
  t489 = extract<47:40>(v3107)
  t490 = extract<39:32>(v3107)
  t491 = extract<31:24>(v3107)
  t492 = extract<23:16>(v3107)
  t493 = extract<15:8>(v3107)
  t494 = extract<63:56>(v3133)
  t495 = extract<55:48>(v3133)
  t496 = extract<47:40>(v3133)
  t497 = extract<39:32>(v3133)
  t498 = extract<31:24>(v3133)
  t499 = extract<23:16>(v3133)
  t500 = extract<15:8>(v3133)
  t501 = (0x1800 + extract<31:0>(v3343))
  t502 = (v3413 - v3406)
  t503 = (v3389 + zext<?>(v3422))
  t504 = extract<63:56>(v3460)
  t505 = extract<55:48>(v3460)
  t506 = extract<47:40>(v3460)
  t507 = extract<39:32>(v3460)
  t508 = extract<31:24>(v3460)
  t509 = extract<23:16>(v3460)
  t510 = extract<15:8>(v3460)
  t511 = extract<31:0>(v5450)
  t512 = extract<63:56>(v5960)
  t513 = extract<55:48>(v5960)
  t514 = extract<47:40>(v5960)
  t515 = extract<39:32>(v5960)
  t516 = extract<31:24>(v5960)
  t517 = extract<23:16>(v5960)
  t518 = extract<15:8>(v5960)
  t519 = extract<63:56>(v6008)
  t520 = extract<55:48>(v6008)
  t521 = extract<47:40>(v6008)
  t522 = extract<39:32>(v6008)
  t523 = extract<31:24>(v6008)
  t524 = extract<23:16>(v6008)
  t525 = extract<15:8>(v6008)
  t526 = extract<63:56>(v6158)
  t527 = extract<55:48>(v6158)
  t528 = extract<47:40>(v6158)
  t529 = extract<39:32>(v6158)
  t530 = extract<31:24>(v6158)
  t531 = extract<23:16>(v6158)
  t532 = extract<15:8>(v6158)
  t533 = extract<63:56>(v6301)
  t534 = extract<55:48>(v6301)
  t535 = extract<47:40>(v6301)
  t536 = extract<39:32>(v6301)
  t537 = extract<31:24>(v6301)
  t538 = extract<23:16>(v6301)
  t539 = extract<15:8>(v6301)
  t540 = extract<63:56>(v6334)
  t541 = extract<55:48>(v6334)
  t542 = extract<47:40>(v6334)
  t543 = extract<39:32>(v6334)
  t544 = extract<31:24>(v6334)
  t545 = extract<23:16>(v6334)
  t546 = extract<15:8>(v6334)
  t547 = extract<63:56>(v6415)
  t548 = extract<55:48>(v6415)
  t549 = extract<47:40>(v6415)
  t550 = extract<39:32>(v6415)
  t551 = extract<31:24>(v6415)
  t552 = extract<23:16>(v6415)
  t553 = extract<15:8>(v6415)
  t554 = extract<63:56>(v6485)
  t555 = extract<55:48>(v6485)
  t556 = extract<47:40>(v6485)
  t557 = extract<39:32>(v6485)
  t558 = extract<31:24>(v6485)
  t559 = extract<23:16>(v6485)
  t560 = extract<15:8>(v6485)
  t561 = concat(v6494, v6495, v6496, v6497, v6498, v6499, v6500, v6501, v6459, v6460, v6461, v6462, v6463, v6464, v6465, v6466)
  t562 = concat(v6424, v6425, v6426, v6427, v6428, v6429, v6430, v6431, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t563 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t564 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t565 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t566 = concat(v6343, v6344, v6345, v6346, v6347, v6348, v6349, v6350, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t567 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t568 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6310, v6311, v6312, v6313, v6314, v6315, v6316, v6317)
  t569 = concat(v6167, v6168, v6169, v6170, v6171, v6172, v6173, v6174, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t570 = concat(v6017, v6018, v6019, v6020, v6021, v6022, v6023, v6024, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t571 = concat(v5982, v5983, v5984, v5985, v5986, v5987, v5988, v5989, v5971, v5972, v5973, v5974, v5975, v5976, v5977, v5978)
  t572 = extract<63:56>(v6760)
  t573 = extract<55:48>(v6760)
  t574 = extract<47:40>(v6760)
  t575 = extract<39:32>(v6760)
  t576 = extract<31:24>(v6760)
  t577 = extract<23:16>(v6760)
  t578 = extract<15:8>(v6760)
  t579 = extract<63:56>(v7878)
  t580 = extract<55:48>(v7878)
  t581 = extract<47:40>(v7878)
  t582 = extract<39:32>(v7878)
  t583 = extract<31:24>(v7878)
  t584 = extract<23:16>(v7878)
  t585 = extract<15:8>(v7878)
  t586 = extract<63:56>(v7904)
  t587 = extract<55:48>(v7904)
  t588 = extract<47:40>(v7904)
  t589 = extract<39:32>(v7904)
  t590 = extract<31:24>(v7904)
  t591 = extract<23:16>(v7904)
  t592 = extract<15:8>(v7904)
  t593 = extract<63:56>(v7930)
  t594 = extract<55:48>(v7930)
  t595 = extract<47:40>(v7930)
  t596 = extract<39:32>(v7930)
  t597 = extract<31:24>(v7930)
  t598 = extract<23:16>(v7930)
  t599 = extract<15:8>(v7930)
  t600 = extract<63:56>(v7943)
  t601 = extract<55:48>(v7943)
  t602 = extract<47:40>(v7943)
  t603 = extract<39:32>(v7943)
  t604 = extract<31:24>(v7943)
  t605 = extract<23:16>(v7943)
  t606 = extract<15:8>(v7943)
  t607 = extract<63:56>(v7956)
  t608 = extract<55:48>(v7956)
  t609 = extract<47:40>(v7956)
  t610 = extract<39:32>(v7956)
  t611 = extract<31:24>(v7956)
  t612 = extract<23:16>(v7956)
  t613 = extract<15:8>(v7956)
  t614 = extract<63:56>(v7971)
  t615 = extract<55:48>(v7971)
  t616 = extract<47:40>(v7971)
  t617 = extract<39:32>(v7971)
  t618 = extract<31:24>(v7971)
  t619 = extract<23:16>(v7971)
  t620 = extract<15:8>(v7971)
  t621 = extract<63:56>(v7984)
  t622 = extract<55:48>(v7984)
  t623 = extract<47:40>(v7984)
  t624 = extract<39:32>(v7984)
  t625 = extract<31:24>(v7984)
  t626 = extract<23:16>(v7984)
  t627 = extract<15:8>(v7984)
  t628 = extract<63:56>(v8010)
  t629 = extract<55:48>(v8010)
  t630 = extract<47:40>(v8010)
  t631 = extract<39:32>(v8010)
  t632 = extract<31:24>(v8010)
  t633 = extract<23:16>(v8010)
  t634 = extract<15:8>(v8010)
  t635 = extract<63:56>(v8023)
  t636 = extract<55:48>(v8023)
  t637 = extract<47:40>(v8023)
  t638 = extract<39:32>(v8023)
  t639 = extract<31:24>(v8023)
  t640 = extract<23:16>(v8023)
  t641 = extract<15:8>(v8023)
  t642 = extract<63:56>(v8049)
  t643 = extract<55:48>(v8049)
  t644 = extract<47:40>(v8049)
  t645 = extract<39:32>(v8049)
  t646 = extract<31:24>(v8049)
  t647 = extract<23:16>(v8049)
  t648 = extract<15:8>(v8049)
  t649 = extract<63:56>(v7969)
  t650 = extract<55:48>(v7969)
  t651 = extract<47:40>(v7969)
  t652 = extract<39:32>(v7969)
  t653 = extract<31:24>(v7969)
  t654 = extract<23:16>(v7969)
  t655 = extract<15:8>(v7969)
  t656 = extract<63:56>(v8529)
  t657 = extract<55:48>(v8529)
  t658 = extract<47:40>(v8529)
  t659 = extract<39:32>(v8529)
  t660 = extract<31:24>(v8529)
  t661 = extract<23:16>(v8529)
  t662 = extract<15:8>(v8529)
  t663 = (v10566 - v10554)
  t664 = (extract<31:0>(v10547) + zext<?>(v10575))
  t665 = (v11346 - v11331)
  t666 = extract<31:0>(v11355)
  t667 = (v11370 + zext<?>(v11364))
  t668 = extract<63:56>(v11579)
  t669 = extract<55:48>(v11579)
  t670 = extract<47:40>(v11579)
  t671 = extract<39:32>(v11579)
  t672 = extract<31:24>(v11579)
  t673 = extract<23:16>(v11579)
  t674 = extract<15:8>(v11579)
  t675 = (v11794 - v11331)
  t676 = (extract<31:0>(v11355) + zext<?>(v11803))
  t677 = extract<63:56>(v13141)
  t678 = extract<55:48>(v13141)
  t679 = extract<47:40>(v13141)
  t680 = extract<39:32>(v13141)
  t681 = extract<31:24>(v13141)
  t682 = extract<23:16>(v13141)
  t683 = extract<15:8>(v13141)
  t684 = (v13246 - v13253)
  t685 = (extract<31:0>(v13265) & extract<31:0>(v13193))
  t686 = extract<63:56>(v13268)
  t687 = extract<55:48>(v13268)
  t688 = extract<47:40>(v13268)
  t689 = extract<39:32>(v13268)
  t690 = extract<31:24>(v13267)
  t691 = extract<23:16>(v13267)
  t692 = extract<15:8>(v13267)
  t693 = extract<63:56>(v13499)
  t694 = extract<55:48>(v13499)
  t695 = extract<47:40>(v13499)
  t696 = extract<39:32>(v13499)
  t697 = extract<31:24>(v13499)
  t698 = extract<23:16>(v13499)
  t699 = extract<15:8>(v13499)
  t700 = (v14682 - v14689)
  t701 = extract<63:56>(v14765)
  t702 = extract<55:48>(v14765)
  t703 = extract<47:40>(v14765)
  t704 = extract<39:32>(v14765)
  t705 = extract<31:24>(v14765)
  t706 = extract<23:16>(v14765)
  t707 = extract<15:8>(v14765)
  t708 = extract<63:56>(v14946)
  t709 = extract<55:48>(v14946)
  t710 = extract<47:40>(v14946)
  t711 = extract<39:32>(v14946)
  t712 = extract<31:24>(v14946)
  t713 = extract<23:16>(v14946)
  t714 = extract<15:8>(v14946)
  t715 = extract<63:56>(v15089)
  t716 = extract<55:48>(v15089)
  t717 = extract<47:40>(v15089)
  t718 = extract<39:32>(v15089)
  t719 = extract<31:24>(v15089)
  t720 = extract<23:16>(v15089)
  t721 = extract<15:8>(v15089)
  t722 = extract<31:0>(v15309)
  t723 = (v15311 & 0xfb754e52)
  t724 = extract<63:56>(v15377)
  t725 = extract<55:48>(v15377)
  t726 = extract<47:40>(v15377)
  t727 = extract<39:32>(v15377)
  t728 = (extract<31:0>(v15458) & 0xd2560d2)
  t729 = (v15368 - v15361)
  t730 = (extract<31:0>(v15488) | v15465)
  t731 = (v15361 - v15354)
  t732 = (extract<31:0>(v15449) + zext<?>(v15500))
  t733 = (v15506 - v15490)
  t734 = (v15515 + 0xe92b069)
  t735 = extract<63:56>(v15540)
  t736 = extract<55:48>(v15540)
  t737 = extract<47:40>(v15540)
  t738 = extract<39:32>(v15540)
  t739 = extract<31:24>(v15540)
  t740 = extract<23:16>(v15540)
  t741 = extract<15:8>(v15540)
  t742 = extract<63:56>(v15697)
  t743 = extract<55:48>(v15697)
  t744 = extract<47:40>(v15697)
  t745 = extract<39:32>(v15697)
  t746 = extract<31:24>(v15697)
  t747 = extract<23:16>(v15697)
  t748 = extract<15:8>(v15697)
  t749 = extract<63:56>(v15850)
  t750 = extract<55:48>(v15850)
  t751 = extract<47:40>(v15850)
  t752 = extract<39:32>(v15850)
  t753 = extract<31:24>(v15850)
  t754 = extract<23:16>(v15850)
  t755 = extract<15:8>(v15850)
  t756 = extract<63:56>(v16139)
  t757 = extract<55:48>(v16139)
  t758 = extract<47:40>(v16139)
  t759 = extract<39:32>(v16139)
  t760 = extract<31:24>(v16139)
  t761 = extract<23:16>(v16139)
  t762 = extract<15:8>(v16139)
  t763 = extract<63:56>(v16227)
  t764 = extract<55:48>(v16227)
  t765 = extract<47:40>(v16227)
  t766 = extract<39:32>(v16227)
  t767 = extract<31:24>(v16227)
  t768 = extract<23:16>(v16227)
  t769 = extract<15:8>(v16227)
  t770 = extract<63:56>(v16312)
  t771 = extract<55:48>(v16312)
  t772 = extract<47:40>(v16312)
  t773 = extract<39:32>(v16312)
  t774 = extract<63:56>(v16873)
  t775 = extract<55:48>(v16873)
  t776 = extract<47:40>(v16873)
  t777 = extract<39:32>(v16873)
  t778 = extract<31:24>(v16873)
  t779 = extract<23:16>(v16873)
  t780 = extract<15:8>(v16873)
  t781 = extract<63:56>(v16886)
  t782 = extract<55:48>(v16886)
  t783 = extract<47:40>(v16886)
  t784 = extract<39:32>(v16886)
  t785 = extract<31:24>(v16886)
  t786 = extract<23:16>(v16886)
  t787 = extract<15:8>(v16886)
  t788 = extract<63:56>(v16899)
  t789 = extract<55:48>(v16899)
  t790 = extract<47:40>(v16899)
  t791 = extract<39:32>(v16899)
  t792 = extract<31:24>(v16899)
  t793 = extract<23:16>(v16899)
  t794 = extract<15:8>(v16899)
  t795 = extract<63:56>(v16912)
  t796 = extract<55:48>(v16912)
  t797 = extract<47:40>(v16912)
  t798 = extract<39:32>(v16912)
  t799 = extract<31:24>(v16912)
  t800 = extract<23:16>(v16912)
  t801 = extract<15:8>(v16912)
  t802 = extract<63:56>(v16040)
  t803 = extract<55:48>(v16040)
  t804 = extract<47:40>(v16040)
  t805 = extract<39:32>(v16040)
  t806 = extract<31:24>(v16040)
  t807 = extract<23:16>(v16040)
  t808 = extract<15:8>(v16040)
  t809 = extract<63:56>(v16936)
  t810 = extract<55:48>(v16936)
  t811 = extract<47:40>(v16936)
  t812 = extract<39:32>(v16936)
  t813 = extract<31:24>(v16936)
  t814 = extract<23:16>(v16936)
  t815 = extract<15:8>(v16936)
  t816 = extract<63:56>(v16949)
  t817 = extract<55:48>(v16949)
  t818 = extract<47:40>(v16949)
  t819 = extract<39:32>(v16949)
  t820 = extract<31:24>(v16949)
  t821 = extract<23:16>(v16949)
  t822 = extract<15:8>(v16949)
  t823 = extract<63:56>(v16501)
  t824 = extract<55:48>(v16501)
  t825 = extract<47:40>(v16501)
  t826 = extract<39:32>(v16501)
  t827 = extract<31:24>(v16501)
  t828 = extract<23:16>(v16501)
  t829 = extract<15:8>(v16501)
  t830 = extract<63:56>(v17068)
  t831 = extract<55:48>(v17068)
  t832 = extract<47:40>(v17068)
  t833 = extract<39:32>(v17068)
  t834 = extract<31:24>(v17068)
  t835 = extract<23:16>(v17068)
  t836 = extract<15:8>(v17068)
  t837 = extract<63:56>(v17105)
  t838 = extract<55:48>(v17105)
  t839 = extract<47:40>(v17105)
  t840 = extract<39:32>(v17105)
  t841 = extract<31:24>(v17105)
  t842 = extract<23:16>(v17105)
  t843 = extract<15:8>(v17105)
  t844 = extract<63:56>(v17274)
  t845 = extract<55:48>(v17274)
  t846 = extract<47:40>(v17274)
  t847 = extract<39:32>(v17274)
  t848 = extract<31:24>(v17274)
  t849 = extract<23:16>(v17274)
  t850 = extract<15:8>(v17274)
  t851 = extract<63:56>(v17339)
  t852 = extract<55:48>(v17339)
  t853 = extract<47:40>(v17339)
  t854 = extract<39:32>(v17339)
  t855 = extract<31:24>(v17339)
  t856 = extract<23:16>(v17339)
  t857 = extract<15:8>(v17339)
  t858 = extract<63:56>(v17579)
  t859 = extract<55:48>(v17579)
  t860 = extract<47:40>(v17579)
  t861 = extract<39:32>(v17579)
  t862 = extract<31:24>(v17579)
  t863 = extract<23:16>(v17579)
  t864 = extract<15:8>(v17579)
  t865 = extract<31:0>(v17362)
  t866 = extract<63:56>(v17752)
  t867 = extract<55:48>(v17752)
  t868 = extract<47:40>(v17752)
  t869 = extract<39:32>(v17752)
  t870 = extract<31:24>(v17752)
  t871 = extract<23:16>(v17752)
  t872 = extract<15:8>(v17752)
  t873 = extract<63:56>(v17945)
  t874 = extract<55:48>(v17945)
  t875 = extract<47:40>(v17945)
  t876 = extract<39:32>(v17945)
  t877 = extract<31:24>(v17945)
  t878 = extract<23:16>(v17945)
  t879 = extract<15:8>(v17945)
  t880 = extract<63:56>(v18068)
  t881 = extract<55:48>(v18068)
  t882 = extract<47:40>(v18068)
  t883 = extract<39:32>(v18068)
  t884 = extract<31:24>(v18068)
  t885 = extract<23:16>(v18068)
  t886 = extract<15:8>(v18068)
  t887 = extract<63:56>(v18227)
  t888 = extract<55:48>(v18227)
  t889 = extract<47:40>(v18227)
  t890 = extract<39:32>(v18227)
  t891 = extract<31:24>(v18227)
  t892 = extract<23:16>(v18227)
  t893 = extract<15:8>(v18227)
  t894 = extract<63:56>(v18519)
  t895 = extract<55:48>(v18519)
  t896 = extract<47:40>(v18519)
  t897 = extract<39:32>(v18519)
  t898 = extract<31:24>(v18519)
  t899 = extract<23:16>(v18519)
  t900 = extract<15:8>(v18519)
  t901 = extract<63:56>(v18523)
  t902 = extract<55:48>(v18523)
  t903 = extract<47:40>(v18523)
  t904 = extract<39:32>(v18523)
  t905 = extract<31:24>(v18523)
  t906 = extract<23:16>(v18523)
  t907 = extract<15:8>(v18523)
  t908 = extract<63:56>(v18543)
  t909 = extract<55:48>(v18543)
  t910 = extract<47:40>(v18543)
  t911 = extract<39:32>(v18543)
  t912 = extract<31:24>(v18543)
  t913 = extract<23:16>(v18543)
  t914 = extract<15:8>(v18543)
  t915 = extract<63:56>(v18533)
  t916 = extract<55:48>(v18533)
  t917 = extract<47:40>(v18533)
  t918 = extract<39:32>(v18533)
  t919 = extract<31:24>(v18533)
  t920 = extract<23:16>(v18533)
  t921 = extract<15:8>(v18533)
  t922 = extract<63:56>(v18539)
  t923 = extract<55:48>(v18539)
  t924 = extract<47:40>(v18539)
  t925 = extract<39:32>(v18539)
  t926 = extract<31:24>(v18539)
  t927 = extract<23:16>(v18539)
  t928 = extract<15:8>(v18539)
  t929 = extract<63:56>(v18497)
  t930 = extract<55:48>(v18497)
  t931 = extract<47:40>(v18497)
  t932 = extract<39:32>(v18497)
  t933 = extract<31:24>(v18497)
  t934 = extract<23:16>(v18497)
  t935 = extract<15:8>(v18497)
  t936 = extract<63:56>(v18553)
  t937 = extract<55:48>(v18553)
  t938 = extract<47:40>(v18553)
  t939 = extract<39:32>(v18553)
  t940 = extract<31:24>(v18553)
  t941 = extract<23:16>(v18553)
  t942 = extract<15:8>(v18553)
  t943 = extract<63:56>(v18531)
  t944 = extract<55:48>(v18531)
  t945 = extract<47:40>(v18531)
  t946 = extract<39:32>(v18531)
  t947 = extract<31:24>(v18531)
  t948 = extract<23:16>(v18531)
  t949 = extract<15:8>(v18531)
  t950 = extract<63:56>(v18513)
  t951 = extract<55:48>(v18513)
  t952 = extract<47:40>(v18513)
  t953 = extract<39:32>(v18513)
  t954 = extract<31:24>(v18513)
  t955 = extract<23:16>(v18513)
  t956 = extract<15:8>(v18513)
  t957 = extract<31:24>(v18511)
  t958 = extract<23:16>(v18511)
  t959 = extract<15:8>(v18511)
  t960 = extract<7:0>(v18511)
  t961 = extract<31:0>(v18511)
  t962 = extract<63:56>(v18525)
  t963 = extract<55:48>(v18525)
  t964 = extract<47:40>(v18525)
  t965 = extract<39:32>(v18525)
  t966 = extract<31:24>(v18525)
  t967 = extract<23:16>(v18525)
  t968 = extract<15:8>(v18525)
  t969 = extract<63:56>(v18503)
  t970 = extract<55:48>(v18503)
  t971 = extract<47:40>(v18503)
  t972 = extract<39:32>(v18503)
  t973 = extract<31:24>(v18503)
  t974 = extract<23:16>(v18503)
  t975 = extract<15:8>(v18503)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d3bda1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c0c943: mov rbp, rsp
    rbp = v2770;

    // 0x180c0c94d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c0c958: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c0c964: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180c0c96c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x180c0c979: lea rdx, [rsi + rax]
    rdx = t1;

    // 0x180c0c97d: shr rsi, 0x22
    rsi = t2;

    // 0x180c0c98b: and rdx, r9
    rdx = t3;

    // 0x180c0c991: adc esi, 0
    rsi = t4;

    // 0x180c0c994: shl rsi, 0x22
    rsi = t5;

    // 0x180c0c998: or rsi, rdx
    rsi = t6;

    // 0x180c0c9bd: seta dl
    rdx = t7;

    // 0x180c0c9c3: mov rax, qword ptr [r12 + 0x10]
    rax = v2109;

    // 0x180c0ca0e: sub rax, rsi
    rax = t8;

    // 0x180c0ca11: imul rax, rcx
    rax = v3000;

    // 0x180c0ca15: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180c0ca21: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c0ca2d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180c0ca39: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180c0ca45: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180c0ca54: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180c0ca5c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180c0ca73: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180c0ca82: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180c0ca91: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180c0ca9d: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180c0cab0: mov rax, r10
    rax = v3077;

    // 0x180c0cab3: mov rsi, r9
    rsi = v2833;

    // 0x180c0cabd: mov r9, r10
    r9 = v3077;

    // 0x180c0cae0: mov r14, rdi
    r14 = v3135;

    // 0x180c0cae6: mov r15, rdi
    r15 = v3135;

    // 0x180c0cae9: lea r11, [rdi + r8]
    r11 = v3092;

    // 0x180c0caed: mov r13, rdi
    r13 = v3135;

    // 0x180c0caf4: mov rbx, r8
    rbx = v3092;

    // 0x180c0cb08: mov r12, qword ptr [rbp - 0x30]
    r12 = v2985;

    // 0x180c0cb0c: imul rdi, r12
    rdi = v3271;

    // 0x180c0cb14: mov rdi, rsi
    rdi = v3150;

    // 0x180c0cb1a: add r14, r14
    r14 = v3233;

    // 0x180c0cb1d: mov rdx, r11
    rdx = v3242;

    // 0x180c0cb2a: lea rax, [r11 + rcx]
    rax = t9;

    // 0x180c0cb2e: sub rax, r14
    rax = v3333;

    // 0x180c0cb31: shr rcx, 0x22
    rcx = t10;

    // 0x180c0cb46: sub r11, r14
    r11 = v3242;

    // 0x180c0cb49: add ebx, ecx
    rbx = t11;

    // 0x180c0cb4b: add ebx, r13d
    rbx = t11;

    // 0x180c0cb51: and rax, rdi
    rax = t12;

    // 0x180c0cb57: adc ebx, esi
    rbx = t13;

    // 0x180c0cb5c: sbb ebx, r8d
    rbx = t13;

    // 0x180c0cb5f: shl rbx, 0x22
    rbx = t14;

    // 0x180c0cb63: or rbx, rax
    rbx = t15;

    // 0x180c0cb8f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2820;

    // 0x180c0cbae: mov r11, r13
    r11 = v3551;

    // 0x180c0cbb4: imul r11, r12
    r11 = v3555;

    // 0x180c0cbbf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3152;

    // 0x180c0cbd7: mov rax, r13
    rax = v3551;

    // 0x180c0cbdd: imul rax, r12
    rax = v3623;

    // 0x180c0cbe1: mov r15, r12
    r15 = v3279;

    // 0x180c0cc01: mov rax, r13
    rax = v3551;

    // 0x180c0cc07: imul rax, r12
    rax = v3706;

    // 0x180c0cc0f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3025;

    // 0x180c0cc16: mov rax, rsi
    rax = v3729;

    // 0x180c0cc26: mov r12, rsi
    r12 = v3729;

    // 0x180c0cc3b: or r8, rcx
    r8 = v3742;

    // 0x180c0cc45: mov rcx, r13
    rcx = v3551;

    // 0x180c0cc4b: imul rcx, r15
    rcx = v3803;

    // 0x180c0cc6d: or rax, rcx
    rax = v3828;

    // 0x180c0cc70: mov r8, rax
    r8 = v3860;

    // 0x180c0cc86: mov rsi, r13
    rsi = v3551;

    // 0x180c0cc8c: imul rsi, r15
    rsi = v3893;

    // 0x180c0cca2: or r12, rcx
    r12 = v3884;

    // 0x180c0cca5: mov rax, r13
    rax = v3551;

    // 0x180c0ccab: imul rax, r15
    rax = v3948;

    // 0x180c0ccc0: mov r13, qword ptr [rbp - 0x78]
    r13 = v3120;

    // 0x180c0ccc4: mov r10, r13
    r10 = v3973;

    // 0x180c0ccc7: xor r10, rax
    r10 = v3971;

    // 0x180c0ccce: mov rcx, r10
    rcx = v3984;

    // 0x180c0ccd5: mov r9, r10
    r9 = v3984;

    // 0x180c0cce9: mov r8, r13
    r8 = v3973;

    // 0x180c0ccec: xor r8, rsi
    r8 = v4013;

    // 0x180c0ccf3: mov rcx, r8
    rcx = v4024;

    // 0x180c0ccfa: mov r15, r8
    r15 = v4024;

    // 0x180c0cd2c: mov rsi, r13
    rsi = v3973;

    // 0x180c0cd2f: xor rsi, rax
    rsi = v4092;

    // 0x180c0cd36: mov rcx, rsi
    rcx = v4103;

    // 0x180c0cd3d: mov r8, rsi
    r8 = v4103;

    // 0x180c0cd68: mov r8, r13
    r8 = v3973;

    // 0x180c0cd6b: xor r8, rsi
    r8 = v4159;

    // 0x180c0cd72: mov rcx, r8
    rcx = v4170;

    // 0x180c0cd79: mov r10, r8
    r10 = v4170;

    // 0x180c0cdae: mov rsi, r13
    rsi = v3973;

    // 0x180c0cdb1: xor rsi, rax
    rsi = v4242;

    // 0x180c0cdb8: mov rcx, rsi
    rcx = v4253;

    // 0x180c0cdbf: mov r8, rsi
    r8 = v4253;

    // 0x180c0cdc9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3213;

    // 0x180c0cdcd: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3281;

    // 0x180c0ce1c: mov r15, qword ptr [rbp - 0x28]
    r15 = v2914;

    // 0x180c0ce20: mov rdi, r15
    rdi = v4372;

    // 0x180c0ce2a: mov rcx, rdi
    rcx = v4383;

    // 0x180c0ce31: mov r8, rdi
    r8 = v4383;

    // 0x180c0ce48: mov r10, r15
    r10 = v4372;

    // 0x180c0ce52: mov rcx, r10
    rcx = v4430;

    // 0x180c0ce59: mov rdi, r10
    rdi = v4430;

    // 0x180c0ce7b: mov r9, r15
    r9 = v4372;

    // 0x180c0ce85: mov rcx, r9
    rcx = v4492;

    // 0x180c0ce8c: mov r10, r9
    r10 = v4492;

    // 0x180c0cec7: mov r8, r15
    r8 = v4372;

    // 0x180c0ced1: mov rcx, r8
    rcx = v4575;

    // 0x180c0ced8: mov r10, r8
    r10 = v4575;

    // 0x180c0cefb: mov r10, rdx
    r10 = v3521;

    // 0x180c0cf0e: sub r8, r14
    r8 = v4653;

    // 0x180c0cf11: imul r8, rcx
    r8 = v4655;

    // 0x180c0cf1d: mov r9, rcx
    r9 = v4681;

    // 0x180c0cf31: mov rcx, r15
    rcx = v4694;

    // 0x180c0cf38: mov rbx, r15
    rbx = v4694;

    // 0x180c0cf42: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3501;

    // 0x180c0cf49: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3532;

    // 0x180c0cf66: add r8, r14
    r8 = v4663;

    // 0x180c0cf69: mov rax, rbx
    rax = v4767;

    // 0x180c0cf80: add r14, r8
    r14 = v4785;

    // 0x180c0cf8d: mov r9, qword ptr [rbp - 0x80]
    r9 = v3051;

    // 0x180c0cf91: mov rsi, r9
    rsi = v4827;

    // 0x180c0cf94: xor rsi, rdx
    rsi = t16;

    // 0x180c0cf97: imul rsi, rdx
    rsi = t17;

    // 0x180c0cf9b: mov rcx, rsi
    rcx = v4838;

    // 0x180c0cf9e: shr rcx, 0x3c
    rcx = t18;

    // 0x180c0cfa2: mov rax, rsi
    rax = v4838;

    // 0x180c0cfa5: shr rax, 0x20
    rax = t19;

    // 0x180c0cfa9: shr rax, cl
    rax = t20;

    // 0x180c0cfb6: mov r8, r9
    r8 = v4827;

    // 0x180c0cfb9: mov r11, r9
    r11 = v4827;

    // 0x180c0cfbc: xor r8, rdi
    r8 = t21;

    // 0x180c0cfbf: imul r8, rdi
    r8 = t22;

    // 0x180c0cfc3: mov rcx, r8
    rcx = v4880;

    // 0x180c0cfc6: shr rcx, 0x3c
    rcx = t23;

    // 0x180c0cfca: mov r9, r8
    r9 = v4880;

    // 0x180c0cfcd: shr r9, 0x20
    r9 = t24;

    // 0x180c0cfd1: shr r9, cl
    r9 = t25;

    // 0x180c0cfd4: xor rax, rsi
    rax = t26;

    // 0x180c0cfd7: imul rax, rdx
    rax = t27;

    // 0x180c0cfdb: xor r9, r8
    r9 = t28;

    // 0x180c0cfde: imul r9, rdi
    r9 = t29;

    // 0x180c0cfe2: xor r9, rax
    r9 = t30;

    // 0x180c0cfef: xor rdx, r9
    rdx = t31;

    // 0x180c0cffc: mov rdi, r11
    rdi = v4871;

    // 0x180c0cfff: xor rdi, rsi
    rdi = t32;

    // 0x180c0d002: imul rdi, rsi
    rdi = t33;

    // 0x180c0d006: mov rcx, rdi
    rcx = v4958;

    // 0x180c0d009: shr rcx, 0x3c
    rcx = t34;

    // 0x180c0d00d: mov r8, rdi
    r8 = v4958;

    // 0x180c0d010: shr r8, 0x20
    r8 = t35;

    // 0x180c0d014: shr r8, cl
    r8 = t36;

    // 0x180c0d017: xor r8, rdi
    r8 = t37;

    // 0x180c0d01a: imul r8, rsi
    r8 = t38;

    // 0x180c0d01e: xor r8, rax
    r8 = t39;

    // 0x180c0d02b: xor rsi, r8
    rsi = t40;

    // 0x180c0d038: mov r8, r11
    r8 = v4871;

    // 0x180c0d03b: xor r8, rdi
    r8 = t41;

    // 0x180c0d03e: imul r8, rdi
    r8 = t42;

    // 0x180c0d042: mov rcx, r8
    rcx = v5025;

    // 0x180c0d045: shr rcx, 0x3c
    rcx = t43;

    // 0x180c0d049: mov r9, r8
    r9 = v5025;

    // 0x180c0d04c: shr r9, 0x20
    r9 = t44;

    // 0x180c0d050: shr r9, cl
    r9 = t45;

    // 0x180c0d053: or rsi, rdx
    rsi = t46;

    // 0x180c0d056: xor r9, r8
    r9 = t47;

    // 0x180c0d059: imul r9, rdi
    r9 = t48;

    // 0x180c0d05d: xor r9, rax
    r9 = t49;

    // 0x180c0d06a: xor rcx, r9
    rcx = t50;

    // 0x180c0d091: or rcx, rsi
    rcx = t51;

    // 0x180c0d099: sete cl
    rcx = t52;

    // 0x180c0d09e: mov r9, rcx
    r9 = v5144;

    // 0x180c0d0b2: mov rsi, r11
    rsi = v4871;

    // 0x180c0d0b5: xor rsi, rdx
    rsi = t53;

    // 0x180c0d0b8: imul rsi, rdx
    rsi = t54;

    // 0x180c0d0bc: mov rcx, rsi
    rcx = v5175;

    // 0x180c0d0bf: shr rcx, 0x3c
    rcx = t55;

    // 0x180c0d0c3: mov rdi, rsi
    rdi = v5175;

    // 0x180c0d0c6: shr rdi, 0x20
    rdi = t56;

    // 0x180c0d0ca: shr rdi, cl
    rdi = t57;

    // 0x180c0d0cd: xor rdi, rsi
    rdi = t58;

    // 0x180c0d0d0: imul rdi, rdx
    rdi = t59;

    // 0x180c0d0d4: xor rdi, rax
    rdi = t60;

    // 0x180c0d0d7: sub rdi, r14
    rdi = t61;

    // 0x180c0d0da: sub rdi, r15
    rdi = v5222;

    // 0x180c0d0e7: add r11, rdi
    r11 = t62;

    // 0x180c0d0f4: mov rsi, r13
    rsi = v3973;

    // 0x180c0d0f7: xor rsi, rdx
    rsi = v5248;

    // 0x180c0d0fe: mov rcx, rsi
    rcx = v5259;

    // 0x180c0d105: mov rax, rsi
    rax = v5259;

    // 0x180c0d11c: mov r8, r13
    r8 = v3973;

    // 0x180c0d11f: xor r8, rdi
    r8 = v5295;

    // 0x180c0d126: mov rcx, r8
    rcx = v5306;

    // 0x180c0d12d: mov rsi, r8
    rsi = v5306;

    // 0x180c0d14f: mov rdi, r13
    rdi = v3973;

    // 0x180c0d152: xor rdi, rdx
    rdi = v5357;

    // 0x180c0d159: mov rcx, rdi
    rcx = v5368;

    // 0x180c0d160: mov r8, rdi
    r8 = v5368;

    // 0x180c0d18e: mov rsi, r11
    rsi = v5240;

    // 0x180c0d19c: mov r11b, byte ptr [rbp - 0x60]
    r11 = t63;

    // 0x180c0d1a0: mov ebx, r11d
    rbx = t64;

    // 0x180c0d1a3: and bl, r10b
    rbx = t65;

    // 0x180c0d1aa: add r9, r14
    r9 = v4817;

    // 0x180c0d1e1: mov rdi, r13
    rdi = v3973;

    // 0x180c0d1e4: xor rdi, rdx
    rdi = v5516;

    // 0x180c0d1eb: mov rcx, rdi
    rcx = v5527;

    // 0x180c0d1f2: mov rbx, rdi
    rbx = v5527;

    // 0x180c0d216: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3603;

    // 0x180c0d21a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3631;

    // 0x180c0d21e: mov rcx, qword ptr [rdx + rcx]
    rcx = v4725;

    // 0x180c0d226: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3686;

    // 0x180c0d22a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3714;

    // 0x180c0d22e: mov rcx, qword ptr [rdx + rcx]
    rcx = v4725;

    // 0x180c0d236: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3783;

    // 0x180c0d23d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3811;

    // 0x180c0d244: mov rdx, qword ptr [rdx + rcx]
    rdx = v4725;

    // 0x180c0d248: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3860;

    // 0x180c0d24f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3901;

    // 0x180c0d256: mov rcx, qword ptr [rdi + rcx]
    rcx = v4725;

    // 0x180c0d25e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3956;

    // 0x180c0d265: mov rbx, qword ptr [rcx + r12]
    rbx = v4725;

    // 0x180c0d278: mov r11, rdi
    r11 = v5658;

    // 0x180c0d285: xor r13, rdi
    r13 = v5667;

    // 0x180c0d28c: mov rcx, r13
    rcx = v5676;

    // 0x180c0d293: mov rsi, r13
    rsi = v5676;

    // 0x180c0d2b1: mov rax, qword ptr [rbp - 0x18]
    rax = v2820;

    // 0x180c0d2bc: mov r12, qword ptr [rbp - 0x98]
    r12 = v2792;

    // 0x180c0d2c3: mov rcx, r12
    rcx = v5745;

    // 0x180c0d2e0: sub rsi, r15
    rsi = v5786;

    // 0x180c0d2e3: sub rsi, qword ptr [rbp - 0xb0]
    rsi = v5794;

    // 0x180c0d2ea: sub rsi, r8
    rsi = v5802;

    // 0x180c0d2fd: add r9, r8
    r9 = v5828;

    // 0x180c0d30d: mov rdi, r11
    rdi = v5665;

    // 0x180c0d314: add rcx, r14
    rcx = v5846;

    // 0x180c0d317: mov r12, rcx
    r12 = v5860;

    // 0x180c0d32f: or r8, qword ptr [rbp - 0x100]
    r8 = v2965;

    // 0x180c0d336: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2805;

    // 0x180c0d33d: mov rax, qword ptr [rbp - 0x50]
    rax = v5612;

    // 0x180c0d341: sub rcx, rax
    rcx = t66;

    // 0x180c0d344: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5144;

    // 0x180c0d34b: mov rsi, r11
    rsi = v5920;

    // 0x180c0d34e: or rsi, r10
    rsi = v5490;

    // 0x180c0d355: or r8, rdi
    r8 = v5901;

    // 0x180c0d358: or r8, rsi
    r8 = v5942;

    // 0x180c0d35b: imul rcx, r8
    rcx = v5912;

    // 0x180c0d35f: add rcx, rax
    rcx = t67;

    // 0x180c0d362: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2673;

    // 0x180c0d370: mov rax, qword ptr [rbp - 0x108]
    rax = v3012;

    // 0x180c0d377: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3094;

    // 0x180c0d37e: sub rax, rsi
    rax = t68;

    // 0x180c0d381: imul rax, r8
    rax = v5996;

    // 0x180c0d385: add rax, rsi
    rax = t69;

    // 0x180c0d38c: mov r15, qword ptr [rbp - 0x110]
    r15 = v3064;

    // 0x180c0d393: mov r14, qword ptr [rbp - 0x118]
    r14 = v3038;

    // 0x180c0d39a: sub r14, r15
    r14 = t70;

    // 0x180c0d39d: mov r13, qword ptr [rbp - 0x30]
    r13 = v4635;

    // 0x180c0d3a1: or r13, qword ptr [rbp - 0x28]
    r13 = v6039;

    // 0x180c0d3a5: mov r12, r13
    r12 = v6041;

    // 0x180c0d3a8: imul r12, r14
    r12 = v6031;

    // 0x180c0d3ac: sub rdx, r15
    rdx = t71;

    // 0x180c0d3af: sub rdx, r12
    rdx = t72;

    // 0x180c0d3b2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5116;

    // 0x180c0d3ba: add rdx, r12
    rdx = v6050;

    // 0x180c0d3bd: sub r14, rdx
    r14 = t73;

    // 0x180c0d3c0: mov rax, r14
    rax = v6084;

    // 0x180c0d3c7: lea r12, [rdx + r15]
    r12 = t74;

    // 0x180c0d3cb: add r12, rax
    r12 = v6098;

    // 0x180c0d3ce: add rdx, rax
    rdx = v6076;

    // 0x180c0d3d1: sub r14, rax
    r14 = v6084;

    // 0x180c0d3d4: neg rdx
    rdx = t75;

    // 0x180c0d3d7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5490;

    // 0x180c0d3e2: add r12, rdx
    r12 = v6100;

    // 0x180c0d3e5: sub r14, rdx
    r14 = v6116;

    // 0x180c0d3ec: add r14, r12
    r14 = v6138;

    // 0x180c0d3f3: mov r14, qword ptr [rbp - 0x80]
    r14 = v3051;

    // 0x180c0d3f7: mov r12, qword ptr [rbp - 0x120]
    r12 = v3079;

    // 0x180c0d3fe: sub r14, r12
    r14 = t76;

    // 0x180c0d401: mov rdx, r13
    rdx = v6041;

    // 0x180c0d404: imul rdx, r14
    rdx = v6181;

    // 0x180c0d408: sub rbx, r12
    rbx = t77;

    // 0x180c0d40b: sub rbx, rdx
    rbx = t78;

    // 0x180c0d412: add rbx, rdx
    rbx = v6191;

    // 0x180c0d415: add r12, rbx
    r12 = t79;

    // 0x180c0d418: sub r14, rbx
    r14 = t80;

    // 0x180c0d41b: mov rdx, r14
    rdx = v6231;

    // 0x180c0d422: add rbx, rdx
    rbx = v6215;

    // 0x180c0d425: neg rbx
    rbx = t81;

    // 0x180c0d42c: add r12, rdx
    r12 = v6223;

    // 0x180c0d42f: sub r14, rdx
    r14 = v6231;

    // 0x180c0d432: add r12, rbx
    r12 = v6265;

    // 0x180c0d435: sub r14, rbx
    r14 = v6273;

    // 0x180c0d43c: add r14, r12
    r14 = v6281;

    // 0x180c0d446: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5635;

    // 0x180c0d44a: sub r15, rcx
    r15 = t82;

    // 0x180c0d44d: imul r15, r8
    r15 = v6322;

    // 0x180c0d451: add r15, rcx
    r15 = t83;

    // 0x180c0d46d: mov rax, qword ptr [rbp - 0x78]
    rax = v3120;

    // 0x180c0d474: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3107;

    // 0x180c0d47b: sub rbx, r9
    rbx = v6387;

    // 0x180c0d483: imul rdx, rbx
    rdx = v6389;

    // 0x180c0d487: add rdx, r9
    rdx = v6411;

    // 0x180c0d491: mov rdx, rax
    rdx = v6383;

    // 0x180c0d494: mov rax, qword ptr [rbp - 0x88]
    rax = v3501;

    // 0x180c0d49e: imul rdx, r8
    rdx = v6438;

    // 0x180c0d4ac: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3133;

    // 0x180c0d4b3: mov rax, qword ptr [rbp - 0x60]
    rax = v5595;

    // 0x180c0d4b7: sub rdx, rax
    rdx = t84;

    // 0x180c0d4ba: imul rdx, r8
    rdx = v6473;

    // 0x180c0d4be: add rdx, rax
    rdx = t85;

    // 0x180c0d4d6: mov rax, qword ptr [rbp - 0x38]
    rax = v5767;

    // 0x180c0d4de: mov rbx, rdi
    rbx = v5854;

    // 0x180c0d4e1: add rdx, rax
    rdx = v6506;

    // 0x180c0d4fe: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2792;

    // 0x180c0d505: mov r9, qword ptr [rbp - 0x90]
    r9 = v3025;

    // 0x180c0d51c: add rdx, rax
    rdx = v6569;

    // 0x180c0d526: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4329;

    // 0x180c0d52a: mov rax, rsi
    rax = v6596;

    // 0x180c0d545: add rdx, rsi
    rdx = v6606;

    // 0x180c0d548: imul rdx, r13
    rdx = v6608;

    // 0x180c0d56f: sub rsi, rdi
    rsi = v6620;

    // 0x180c0d57a: sub rsi, r8
    rsi = v6648;

    // 0x180c0d57d: mov r11, rsi
    r11 = v6668;

    // 0x180c0d591: add rax, r9
    rax = v6557;

    // 0x180c0d597: add rax, rdi
    rax = v6700;

    // 0x180c0d59a: add rax, r8
    rax = v6708;

    // 0x180c0d59d: add rax, rsi
    rax = v6716;

    // 0x180c0d5b1: mov r12, r10
    r12 = v5968;

    // 0x180c0d5bb: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v6522;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v6577;

    // 0x18039059f: mov rsp, r12
    rsp = v6750;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t86;
    zmm0 = t87;
    zmm0 = t88;
    zmm0 = t89;
    zmm0 = t90;
    zmm0 = t91;
    zmm0 = t92;
    zmm0 = t93;
    zmm0 = t94;
    zmm0 = t95;
    zmm0 = t96;

    // 0x1803905d6: mov r12, rsp
    r12 = v7573;

    // 0x181782141: mov rbp, rsp
    rbp = v7665;

    // 0x18178214b: mov rax, qword ptr [r12]
    rax = v7605;

    // 0x18178215e: mov r13, qword ptr [r12 + 0x198]
    r13 = v7626;

    // 0x1817821db: mov rdx, rdi
    rdx = v7828;

    // 0x1817821f2: imul rsi, r9
    rsi = v7848;

    // 0x1817821fc: mov r14, qword ptr [r12 + 8]
    r14 = v5960;

    // 0x181782214: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6008;

    // 0x18178222c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6158;

    // 0x181782238: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6301;

    // 0x181782247: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x181782256: mov r10, qword ptr [r12 + 0xb8]
    r10 = v6334;

    // 0x18178225e: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18178226d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18178228b: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x18178229a: mov rsi, qword ptr [r12 + 0x138]
    rsi = v6415;

    // 0x1817822b8: mov r15, qword ptr [r12 + 0x178]
    r15 = v6485;

    // 0x1817822e2: mov rcx, rdi
    rcx = v7828;

    // 0x1817822f5: imul rdx, r9
    rdx = v8096;

    // 0x181782321: mov rcx, rdi
    rcx = v7828;

    // 0x181782334: imul rdx, r9
    rdx = v8169;

    // 0x181782359: mov rcx, rdi
    rcx = v7828;

    // 0x18178236c: imul rdx, r9
    rdx = v8231;

    // 0x181782391: mov rcx, rdi
    rcx = v7828;

    // 0x1817823a4: imul rdx, r9
    rdx = v8293;

    // 0x1817823c9: mov rcx, rdi
    rcx = v7828;

    // 0x1817823dc: imul rdx, r9
    rdx = v8355;

    // 0x181782401: mov rcx, rdi
    rcx = v7828;

    // 0x181782418: imul rdx, r9
    rdx = v8428;

    // 0x181782454: imul rdx, r9
    rdx = v8499;

    // 0x181782468: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7984;

    // 0x181782488: mov rax, rdi
    rax = v8562;

    // 0x1817824a5: mov rcx, rax
    rcx = v8595;

    // 0x1817824ab: mov rsi, rdi
    rsi = v8562;

    // 0x1817824ae: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7790;

    // 0x1817824c0: mov rdi, r8
    rdi = v7700;

    // 0x1817824d7: mov r9, rdi
    r9 = v8623;

    // 0x1817824e5: mov r11, r8
    r11 = v8636;

    // 0x1817824f6: mov rdx, qword ptr [rbp - 0x160]
    rdx = v8036;

    // 0x181782512: add rdi, r8
    rdi = v8736;

    // 0x181782515: sub rdi, rcx
    rdi = v8748;

    // 0x181782518: mov r15, qword ptr [rbp - 8]
    r15 = v7760;

    // 0x181782520: add rdi, rcx
    rdi = v8617;

    // 0x181782535: mov r9, rdx
    r9 = v8795;

    // 0x181782549: mov rdx, r10
    rdx = v7969;

    // 0x18178254c: sub rdx, rcx
    rdx = t97;

    // 0x181782559: add r8, rdx
    r8 = t98;

    // 0x18178256d: add r10, r8
    r10 = v8841;

    // 0x18178257d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7917;

    // 0x181782597: lea rdx, [rdi + rbp]
    rdx = v7677;

    // 0x1817825ad: mov rsi, r9
    rsi = v8797;

    // 0x1817825b8: mov r14, qword ptr [rbp - 0xa8]
    r14 = v7700;

    // 0x1817825d7: mov r13, r11
    r13 = v8680;

    // 0x1817825e1: mov r11, qword ptr [rbp - 0x80]
    r11 = v8654;

    // 0x1817825f7: mov r8, qword ptr [rbp - 0x10]
    r8 = v8708;

    // 0x181782606: add r11, r9
    r11 = v9035;

    // 0x181782609: sub r11, rcx
    r11 = v9043;

    // 0x181782610: add r11, rcx
    r11 = v8944;

    // 0x18178261d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7702;

    // 0x18178262b: mov r9, r14
    r9 = v8948;

    // 0x181782646: add r14, rax
    r14 = v8595;

    // 0x18178266d: lea rax, [r11 + rbp]
    rax = v7677;

    // 0x18178269f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8654;

    // 0x1817826a6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8900;

    // 0x1817826ca: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8566;

    // 0x1817826d1: sub rdx, rcx
    rdx = v9299;

    // 0x1817826d7: add rax, rsi
    rax = v9309;

    // 0x1817826da: add rcx, r15
    rcx = v9204;

    // 0x1817826dd: mov r15, qword ptr [rbp - 8]
    r15 = v7760;

    // 0x1817826e5: add rcx, rax
    rcx = v9325;

    // 0x181782714: mov r10, rcx
    r10 = v9360;

    // 0x181782717: mov r8, rcx
    r8 = v9360;

    // 0x181782745: mov r10, r8
    r10 = v9395;

    // 0x181782761: mov rbx, r10
    rbx = v9478;

    // 0x181782767: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9173;

    // 0x18178278e: mov rcx, r8
    rcx = v9395;

    // 0x181782795: mov r10, rcx
    r10 = v9572;

    // 0x1817827b3: sub rsi, rax
    rsi = v9618;

    // 0x1817827c0: mov r13, qword ptr [rbp - 0x28]
    r13 = v7702;

    // 0x1817827c7: mov rcx, qword ptr [rbp - 0x150]
    rcx = v9075;

    // 0x1817827f2: sub rcx, rdx
    rcx = v9678;

    // 0x181782802: add rdx, rax
    rdx = v9638;

    // 0x181782812: mov r13, qword ptr [rbp - 0x38]
    r13 = v8797;

    // 0x18178281a: add rax, rdi
    rax = v9714;

    // 0x18178283c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9397;

    // 0x181782843: mov rdx, rcx
    rdx = v9781;

    // 0x1817828b8: mov r14, rdi
    r14 = v9779;

    // 0x1817828bb: mov rdx, rcx
    rdx = v9956;

    // 0x181782908: mov rcx, r8
    rcx = v9395;

    // 0x181782928: mov r9, r14
    r9 = v9958;

    // 0x18178297e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7700;

    // 0x181782999: mov rax, qword ptr [rbp - 0x80]
    rax = v8654;

    // 0x1817829b6: add r15, rax
    r15 = v10332;

    // 0x1817829d4: mov rdx, rcx
    rdx = v10384;

    // 0x1817829eb: mov r10, rbx
    r10 = v9513;

    // 0x181782a19: mov rbx, qword ptr [rbp - 0x90]
    rbx = v8566;

    // 0x181782a20: mov rdx, rbx
    rdx = v10488;

    // 0x181782a23: sub rdx, r15
    rdx = v10490;

    // 0x181782a3d: mov rax, qword ptr [rbp - 0xe0]
    rax = v7930;

    // 0x181782a44: mov rcx, rax
    rcx = v10543;

    // 0x181782a47: shr rcx, 0x24
    rcx = t99;

    // 0x181782a51: add rax, r9
    rax = t100;

    // 0x181782a5e: and rax, rdi
    rax = t101;

    // 0x181782a64: adc ecx, 0
    rcx = t102;

    // 0x181782a67: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9339;

    // 0x181782a6e: mov r14, qword ptr [rbp - 0x88]
    r14 = v9728;

    // 0x181782a79: shl rcx, 0x24
    rcx = t103;

    // 0x181782a81: sub rax, rdi
    rax = t104;

    // 0x181782a84: add rax, rcx
    rax = t105;

    // 0x181782aa7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8654;

    // 0x181782ac1: sub rbx, rax
    rbx = v10488;

    // 0x181782ac7: add rsi, rcx
    rsi = v10699;

    // 0x181782aca: add rdi, rax
    rdi = v10612;

    // 0x181782ad2: add rdi, rsi
    rdi = v10715;

    // 0x181782ad5: mov rax, qword ptr [rbp - 0x98]
    rax = v9395;

    // 0x181782af0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9397;

    // 0x181782b2c: mov rax, qword ptr [r11 + rcx]
    rax = v10592;

    // 0x181782b37: mov rax, qword ptr [r12 + rcx]
    rax = v10592;

    // 0x181782b42: mov rax, qword ptr [r8 + rcx]
    rax = v10592;

    // 0x181782b4d: lea rax, [r15 + rcx]
    rax = v10847;

    // 0x181782b54: mov rax, qword ptr [rdx + rax]
    rax = v10592;

    // 0x181782b74: sub r14, rsi
    r14 = v10932;

    // 0x181782b7c: mov r8, qword ptr [r14 + rdi]
    r8 = v10592;

    // 0x181782b8a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7702;

    // 0x181782b91: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7828;

    // 0x181782ba5: imul rdx, qword ptr [rbp - 0xf0]
    rdx = v10977;

    // 0x181782bcc: mov rax, r8
    rax = v10952;

    // 0x181782be6: mov rsi, rax
    rsi = v11044;

    // 0x181782be9: mov rcx, rdx
    rcx = v11045;

    // 0x181782bf5: mov rax, r8
    rax = v10952;

    // 0x181782c30: mov rcx, r8
    rcx = v11133;

    // 0x181782c48: mov rsi, r11
    rsi = v11154;

    // 0x181782cb4: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7956;

    // 0x181782cbb: mov r15, r10
    r15 = v11327;

    // 0x181782cbe: and r15, rcx
    r15 = t106;

    // 0x181782cc1: add r9, r10
    r9 = t107;

    // 0x181782cc4: and r9, rcx
    r9 = t108;

    // 0x181782cc7: mov r8, r10
    r8 = v11327;

    // 0x181782cca: shr r8, 0x28
    r8 = t109;

    // 0x181782cd1: mov eax, r8d
    rax = t110;

    // 0x181782cd4: adc eax, 0
    rax = t111;

    // 0x181782cd7: shl rax, 0x28
    rax = t112;

    // 0x181782cdb: or rax, r9
    rax = t113;

    // 0x181782ce2: mov rdi, rdx
    rdi = v11396;

    // 0x181782ce5: sub rdi, rax
    rdi = t114;

    // 0x181782ce8: mov r9, qword ptr [rbp - 0x10]
    r9 = v8708;

    // 0x181782cf0: add rdi, rax
    rdi = v11389;

    // 0x181782d0d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7917;

    // 0x181782d14: mov rax, rsi
    rax = v11441;

    // 0x181782d17: sub rax, rdi
    rax = t115;

    // 0x181782d1a: add r12, rax
    r12 = t116;

    // 0x181782d22: mov rbx, rsi
    rbx = v11441;

    // 0x181782d4b: or r14, rcx
    r14 = v11487;

    // 0x181782d4e: mov rcx, rdx
    rcx = v11396;

    // 0x181782d58: sub r14, rdi
    r14 = t117;

    // 0x181782d5b: add r14, rcx
    r14 = v11547;

    // 0x181782d5e: sub r14, r12
    r14 = v11555;

    // 0x181782d61: mov rbx, qword ptr [rbp - 8]
    rbx = v7760;

    // 0x181782d69: lea rax, [rdi + r12]
    rax = v11414;

    // 0x181782d6d: add rax, r14
    rax = v11577;

    // 0x181782d7d: mov rax, qword ptr [rbp - 0x98]
    rax = v9395;

    // 0x181782d99: mov rax, qword ptr [rbp - 0x18]
    rax = v9397;

    // 0x181782da0: mov r9, rax
    r9 = v11632;

    // 0x181782de1: sub rdx, rdi
    rdx = t118;

    // 0x181782de7: mov r11, qword ptr [rbp - 0x30]
    r11 = v9579;

    // 0x181782df6: add rdx, rax
    rdx = t119;

    // 0x181782df9: sub rdx, r12
    rdx = v11762;

    // 0x181782dfc: sub rdx, r14
    rdx = v11770;

    // 0x181782e04: lea rax, [r10 + 0xd8]
    rax = t120;

    // 0x181782e15: and rax, rcx
    rax = t121;

    // 0x181782e1b: adc r8d, 0
    r8 = t122;

    // 0x181782e1f: shl r8, 0x28
    r8 = t123;

    // 0x181782e23: or r8, rax
    r8 = t124;

    // 0x181782e2a: mov r14, r10
    r14 = v11832;

    // 0x181782e2d: sub r14, r8
    r14 = t125;

    // 0x181782e30: mov r9, qword ptr [rbp - 0x10]
    r9 = v8708;

    // 0x181782e38: add r14, r8
    r14 = v11825;

    // 0x181782e56: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7917;

    // 0x181782e5d: mov rax, rcx
    rax = v11877;

    // 0x181782e60: sub rax, r14
    rax = t126;

    // 0x181782e63: add r15, rax
    r15 = t127;

    // 0x181782e8f: or r12, rdi
    r12 = v11907;

    // 0x181782e92: mov rax, r10
    rax = v11832;

    // 0x181782e9c: sub r12, r14
    r12 = t128;

    // 0x181782e9f: add r12, rax
    r12 = v11960;

    // 0x181782ea2: sub r12, r15
    r12 = v11968;

    // 0x181782ea9: lea rdi, [r14 + r15]
    rdi = v11850;

    // 0x181782ead: add rdi, r12
    rdi = v11988;

    // 0x181782eb0: mov r13, qword ptr [rbp - 0x98]
    r13 = v9395;

    // 0x181782eca: mov rax, qword ptr [rbp - 0x18]
    rax = v9397;

    // 0x181782ee7: mov rax, qword ptr [rbp - 0x78]
    rax = v9513;

    // 0x181782f14: sub r8, r14
    r8 = t129;

    // 0x181782f21: add r8, rax
    r8 = t130;

    // 0x181782f24: sub r8, r15
    r8 = v12141;

    // 0x181782f27: sub r8, r12
    r8 = v12149;

    // 0x181782f2a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8797;

    // 0x181782f32: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7700;

    // 0x181782f39: mov r10, r9
    r10 = v12171;

    // 0x181782f70: mov r14, rcx
    r14 = v12244;

    // 0x181782f76: mov r12, qword ptr [rbp - 0x10]
    r12 = v8708;

    // 0x181782f7e: add r14, rax
    r14 = v12237;

    // 0x181782f9c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7917;

    // 0x181782fa3: mov rax, r10
    rax = v12289;

    // 0x181782fac: mov r11, qword ptr [rbp - 0x20]
    r11 = v7790;

    // 0x181782fd6: or rsi, rax
    rsi = v12319;

    // 0x181782fe3: add rsi, rcx
    rsi = v12368;

    // 0x181782fe6: sub rsi, r15
    rsi = v12376;

    // 0x181782fee: lea rax, [r14 + r15]
    rax = v12262;

    // 0x181782ff2: add rax, rsi
    rax = v12396;

    // 0x181783008: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9397;

    // 0x181783025: mov r9, qword ptr [rbp - 0x78]
    r9 = v9513;

    // 0x181783047: mov r9, qword ptr [rbp - 0xf0]
    r9 = v11010;

    // 0x18178304e: mov r10, qword ptr [rbp - 0xe8]
    r10 = v11307;

    // 0x181783055: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10985;

    // 0x18178305d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11579;

    // 0x18178308c: sub r12, r15
    r12 = v12590;

    // 0x18178308f: sub r12, rsi
    r12 = v12598;

    // 0x1817830a4: mov rax, qword ptr [rbp - 0x60]
    rax = v8950;

    // 0x1817830af: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12175;

    // 0x1817830ce: add rcx, rcx
    rcx = v12665;

    // 0x1817830db: add rax, rdi
    rax = v12680;

    // 0x1817830de: mov rdx, rax
    rdx = v12682;

    // 0x1817830e1: sub rax, rcx
    rax = v12682;

    // 0x1817830eb: mov r12, qword ptr [rbp - 0x10]
    r12 = v8708;

    // 0x181783101: sub rsi, rcx
    rsi = v12729;

    // 0x18178310f: mov rcx, rdi
    rcx = v12618;

    // 0x181783118: mov r11, rdi
    r11 = v12618;

    // 0x18178311f: mov rsi, rdi
    rsi = v12618;

    // 0x181783122: mov r15, rdi
    r15 = v12618;

    // 0x181783157: mov rax, qword ptr [rbp - 0xf8]
    rax = v7904;

    // 0x18178315e: mov rsi, rax
    rsi = v12866;

    // 0x181783161: xor rsi, rdx
    rsi = t131;

    // 0x181783164: imul rsi, rdx
    rsi = t132;

    // 0x181783168: mov rcx, rsi
    rcx = v12877;

    // 0x18178316b: shr rcx, 0x3c
    rcx = t133;

    // 0x18178316f: mov r10, rsi
    r10 = v12877;

    // 0x181783172: shr r10, 0x20
    r10 = t134;

    // 0x181783176: shr r10, cl
    r10 = t135;

    // 0x181783183: mov r8, rax
    r8 = v12866;

    // 0x181783186: mov r14, rax
    r14 = v12866;

    // 0x181783189: xor r8, rdi
    r8 = t136;

    // 0x18178318c: imul r8, rdi
    r8 = t137;

    // 0x181783190: mov rcx, r8
    rcx = v12919;

    // 0x181783193: shr rcx, 0x3c
    rcx = t138;

    // 0x181783197: mov rax, r8
    rax = v12919;

    // 0x18178319a: shr rax, 0x20
    rax = t139;

    // 0x18178319e: shr rax, cl
    rax = t140;

    // 0x1817831a1: xor r10, rsi
    r10 = t141;

    // 0x1817831a4: imul r10, rdx
    r10 = t142;

    // 0x1817831a8: mov rbx, r10
    rbx = v12955;

    // 0x1817831ab: xor rax, r8
    rax = t143;

    // 0x1817831ae: imul rax, rdi
    rax = t144;

    // 0x1817831bc: mov rdi, r14
    rdi = v12910;

    // 0x1817831bf: xor rdi, rsi
    rdi = t145;

    // 0x1817831c2: imul rdi, rsi
    rdi = t146;

    // 0x1817831c6: mov rcx, rdi
    rcx = v12983;

    // 0x1817831c9: shr rcx, 0x3c
    rcx = t147;

    // 0x1817831cd: mov rdx, rdi
    rdx = v12983;

    // 0x1817831d0: shr rdx, 0x20
    rdx = t148;

    // 0x1817831d4: shr rdx, cl
    rdx = t149;

    // 0x1817831d7: xor rdx, rdi
    rdx = t150;

    // 0x1817831da: imul rdx, rsi
    rdx = t151;

    // 0x1817831de: xor rdx, rax
    rdx = t152;

    // 0x1817831eb: mov rsi, r14
    rsi = v12910;

    // 0x1817831ee: xor rsi, r10
    rsi = t153;

    // 0x1817831f1: imul rsi, r10
    rsi = t154;

    // 0x1817831f5: mov rcx, rsi
    rcx = v13041;

    // 0x1817831f8: shr rcx, 0x3c
    rcx = t155;

    // 0x1817831fc: mov rdi, rsi
    rdi = v13041;

    // 0x1817831ff: shr rdi, 0x20
    rdi = t156;

    // 0x181783203: shr rdi, cl
    rdi = t157;

    // 0x181783210: xor rcx, rdx
    rcx = t158;

    // 0x181783213: xor rdi, rsi
    rdi = t159;

    // 0x181783216: imul rdi, r10
    rdi = t160;

    // 0x18178321a: xor rdi, rax
    rdi = t161;

    // 0x181783227: xor r8, rdi
    r8 = t162;

    // 0x18178323c: mov rsi, r12
    rsi = v12710;

    // 0x181783255: xor rbx, rax
    rbx = t163;

    // 0x181783269: add rdx, rsi
    rdx = v13159;

    // 0x18178326c: add rdx, rbx
    rdx = t164;

    // 0x18178326f: mov r13, rdx
    r13 = v13169;

    // 0x181783274: or r8, rcx
    r8 = t165;

    // 0x181783277: sete dl
    rdx = t166;

    // 0x181783284: mov rbx, r14
    rbx = v12910;

    // 0x181783287: xor rbx, r8
    rbx = t167;

    // 0x18178328a: imul rbx, r8
    rbx = t168;

    // 0x18178328e: mov rcx, rbx
    rcx = v13206;

    // 0x181783291: shr rcx, 0x3c
    rcx = t169;

    // 0x181783295: mov r14, rbx
    r14 = v13206;

    // 0x181783298: shr r14, 0x20
    r14 = t170;

    // 0x18178329c: shr r14, cl
    r14 = t171;

    // 0x18178329f: xor r14, rbx
    r14 = t172;

    // 0x1817832a2: imul r14, r8
    r14 = t173;

    // 0x1817832a6: xor r14, rax
    r14 = t174;

    // 0x1817832bb: sete al
    rax = t175;

    // 0x1817832be: and eax, edx
    rax = t176;

    // 0x1817832c0: mov r12, rax
    r12 = v13268;

    // 0x1817832d1: mov rbx, r15
    rbx = v12787;

    // 0x1817832d4: xor rbx, r8
    rbx = v13288;

    // 0x1817832db: mov rcx, rbx
    rcx = v13299;

    // 0x1817832e2: mov rdx, rbx
    rdx = v13299;

    // 0x1817832f6: mov rdi, r15
    rdi = v12787;

    // 0x1817832f9: xor r15, r14
    r15 = v13328;

    // 0x181783300: mov rcx, r15
    rcx = v13339;

    // 0x181783307: mov rax, r15
    rax = v13339;

    // 0x18178332f: mov r14, rcx
    r14 = v13399;

    // 0x181783343: mov r8, rdi
    r8 = v13330;

    // 0x181783346: xor r8, rdx
    r8 = v13419;

    // 0x18178334d: mov rcx, r8
    rcx = v13430;

    // 0x181783354: mov rbx, r8
    rbx = v13430;

    // 0x181783375: mov rbx, rcx
    rbx = v13479;

    // 0x18178337f: imul r13, r12
    r13 = t177;

    // 0x18178338a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7702;

    // 0x181783399: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7790;

    // 0x1817833a6: sub rsi, r13
    rsi = t178;

    // 0x1817833b3: add r8, rsi
    r8 = t179;

    // 0x1817833ba: mov r12, r8
    r12 = v13567;

    // 0x1817833bd: mov rcx, r14
    rcx = v13406;

    // 0x1817833d0: mov r14, rdi
    r14 = v13330;

    // 0x1817833da: xor r14, r8
    r14 = v13584;

    // 0x1817833e1: mov rcx, r14
    rcx = v13606;

    // 0x1817833e8: mov r15, r14
    r15 = v13606;

    // 0x1817833f5: mov rcx, rdx
    rcx = v13529;

    // 0x181783430: mov r14, rdi
    r14 = v13330;

    // 0x181783433: xor r14, rbx
    r14 = v13706;

    // 0x18178343a: mov rcx, r14
    rcx = v13717;

    // 0x181783441: mov rdi, r14
    rdi = v13717;

    // 0x181783455: mov rax, rdi
    rax = v13757;

    // 0x18178345f: mov rcx, rsi
    rcx = v13549;

    // 0x181783462: mov r8, r12
    r8 = v13571;

    // 0x181783465: sub rcx, r12
    rcx = v13777;

    // 0x181783472: add rdi, rcx
    rdi = t180;

    // 0x181783475: add rdi, rax
    rdi = t181;

    // 0x181783480: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7891;

    // 0x181783487: mov r15, rdx
    r15 = v13822;

    // 0x181783491: mov rcx, r15
    rcx = v13833;

    // 0x181783498: mov r14, r15
    r14 = v13833;

    // 0x1817834a9: mov rbx, rsi
    rbx = v13549;

    // 0x1817834ac: sub rbx, r12
    rbx = v13873;

    // 0x1817834af: sub rbx, rdi
    rbx = v13875;

    // 0x1817834c3: mov r12, rdx
    r12 = v13822;

    // 0x1817834c6: mov rdi, rdx
    rdi = v13822;

    // 0x1817834d0: mov rcx, r12
    rcx = v13915;

    // 0x1817834d7: mov r15, r12
    r15 = v13915;

    // 0x1817834f5: mov r12, rdx
    r12 = v13822;

    // 0x1817834ff: mov rcx, r12
    rcx = v13973;

    // 0x181783506: mov r13, r12
    r13 = v13973;

    // 0x181783541: mov r12, rdx
    r12 = v13822;

    // 0x18178354b: mov rcx, r12
    rcx = v14056;

    // 0x181783552: mov r13, r12
    r13 = v14056;

    // 0x181783573: mov rax, qword ptr [rbp - 0x28]
    rax = v7702;

    // 0x18178357a: mov rax, qword ptr [rbp - 8]
    rax = v7760;

    // 0x18178358b: add r12, rbx
    r12 = t182;

    // 0x18178359d: mov rdx, rax
    rdx = v14116;

    // 0x1817835a4: sub rbx, r12
    rbx = v13883;

    // 0x1817835b1: add r10, rbx
    r10 = t183;

    // 0x1817835c6: mov rax, qword ptr [rbp - 0x118]
    rax = v12712;

    // 0x1817835cd: lea r9, [rax + r9]
    r9 = v12656;

    // 0x1817835d5: mov rax, r13
    rax = v14216;

    // 0x1817835e2: mov r13, rdi
    r13 = v13906;

    // 0x1817835ec: mov rcx, r13
    rcx = v14231;

    // 0x1817835f3: mov rdi, r13
    rdi = v14231;

    // 0x1817835fd: mov rcx, qword ptr [rbp - 0x120]
    rcx = v12745;

    // 0x18178361f: lea rcx, [rsi + rdi]
    rcx = t184;

    // 0x181783623: sub rcx, r8
    rcx = v14320;

    // 0x181783626: sub rcx, r12
    rcx = v14322;

    // 0x181783629: sub rcx, r10
    rcx = v14330;

    // 0x18178362c: sub rcx, qword ptr [rbp - 0x60]
    rcx = v14338;

    // 0x18178363a: add r9, rcx
    r9 = t185;

    // 0x181783641: sub rbx, r10
    rbx = v14163;

    // 0x181783644: sub rbx, r9
    rbx = v14368;

    // 0x181783651: mov rax, qword ptr [rbp - 0x130]
    rax = v7984;

    // 0x181783658: mov r13, rax
    r13 = v14386;

    // 0x18178365b: xor r13, r15
    r13 = t186;

    // 0x18178365e: imul r13, r15
    r13 = t187;

    // 0x181783662: mov rcx, r13
    rcx = v14397;

    // 0x181783665: shr rcx, 0x3c
    rcx = t188;

    // 0x181783669: mov r14, r13
    r14 = v14397;

    // 0x18178366c: shr r14, 0x20
    r14 = t189;

    // 0x181783670: shr r14, cl
    r14 = t190;

    // 0x18178367d: add r11, rbx
    r11 = t191;

    // 0x181783680: xor r14, r13
    r14 = t192;

    // 0x181783683: imul r14, r15
    r14 = t193;

    // 0x181783691: mov r13, rax
    r13 = v14386;

    // 0x181783694: xor r13, r15
    r13 = t194;

    // 0x181783697: imul r13, r15
    r13 = t195;

    // 0x18178369b: mov rcx, r13
    rcx = v14458;

    // 0x18178369e: shr rcx, 0x3c
    rcx = t196;

    // 0x1817836a2: mov rbx, r13
    rbx = v14458;

    // 0x1817836a5: shr rbx, 0x20
    rbx = t197;

    // 0x1817836a9: shr rbx, cl
    rbx = t198;

    // 0x1817836ac: xor rbx, r13
    rbx = t199;

    // 0x1817836af: imul rbx, r15
    rbx = t200;

    // 0x1817836b3: xor r14, rbx
    r14 = t201;

    // 0x1817836c0: xor r15, r14
    r15 = t202;

    // 0x1817836c3: mov r14, rax
    r14 = v14386;

    // 0x1817836c6: mov rdx, rax
    rdx = v14386;

    // 0x1817836d3: xor r14, rax
    r14 = t203;

    // 0x1817836d6: imul r14, rax
    r14 = t204;

    // 0x1817836da: mov rcx, r14
    rcx = v14527;

    // 0x1817836dd: shr rcx, 0x3c
    rcx = t205;

    // 0x1817836e1: mov r13, r14
    r13 = v14527;

    // 0x1817836e4: shr r13, 0x20
    r13 = t206;

    // 0x1817836e8: shr r13, cl
    r13 = t207;

    // 0x1817836eb: xor r13, r14
    r13 = t208;

    // 0x1817836ee: imul r13, rax
    r13 = t209;

    // 0x1817836f2: xor r13, rbx
    r13 = t210;

    // 0x1817836ff: xor rcx, r13
    rcx = t211;

    // 0x181783702: mov rax, qword ptr [rbp - 0x28]
    rax = v7702;

    // 0x181783709: mov rax, qword ptr [rbp - 0x38]
    rax = v8797;

    // 0x18178371f: or rcx, r15
    rcx = t212;

    // 0x181783722: sete r8b
    r8 = t213;

    // 0x181783733: mov r15, rdx
    r15 = v14516;

    // 0x181783736: mov rdi, rdx
    rdi = v14516;

    // 0x181783739: xor r15, r14
    r15 = t214;

    // 0x18178373c: imul r15, r14
    r15 = t215;

    // 0x181783740: mov rcx, r15
    rcx = v14642;

    // 0x181783743: shr rcx, 0x3c
    rcx = t216;

    // 0x181783747: mov r13, r15
    r13 = v14642;

    // 0x18178374a: shr r13, 0x20
    r13 = t217;

    // 0x18178374e: shr r13, cl
    r13 = t218;

    // 0x181783751: xor r13, r15
    r13 = t219;

    // 0x181783754: imul r13, r14
    r13 = t220;

    // 0x181783758: xor r13, rbx
    r13 = t221;

    // 0x18178376d: sete al
    rax = t222;

    // 0x181783776: mov rdx, rax
    rdx = v14705;

    // 0x181783783: mov r14, rdi
    r14 = v14633;

    // 0x181783786: xor r14, r8
    r14 = t223;

    // 0x181783789: imul r14, r8
    r14 = t224;

    // 0x18178378d: mov rcx, r14
    rcx = v14725;

    // 0x181783790: shr rcx, 0x3c
    rcx = t225;

    // 0x181783794: mov rax, r14
    rax = v14725;

    // 0x181783797: shr rax, 0x20
    rax = t226;

    // 0x18178379b: shr rax, cl
    rax = t227;

    // 0x18178379e: xor rax, r14
    rax = t228;

    // 0x1817837a1: imul rax, r8
    rax = t229;

    // 0x1817837a5: xor rax, rbx
    rax = t230;

    // 0x1817837af: add rsi, rax
    rsi = t231;

    // 0x1817837b2: mov rdi, qword ptr [rbp - 0x100]
    rdi = v13571;

    // 0x1817837b9: sub rsi, rdi
    rsi = v14783;

    // 0x1817837bc: sub rsi, r12
    rsi = v14793;

    // 0x1817837bf: sub rsi, r10
    rsi = v14801;

    // 0x1817837c2: sub rsi, r11
    rsi = v14809;

    // 0x1817837c5: mov r8, qword ptr [rbp - 0x60]
    r8 = v13807;

    // 0x1817837c9: sub rsi, r8
    rsi = v14817;

    // 0x1817837cc: sub rsi, r9
    rsi = v14827;

    // 0x1817837d9: add rcx, rsi
    rcx = t232;

    // 0x1817837dc: mov rax, qword ptr [rbp - 0x18]
    rax = v13120;

    // 0x1817837e0: add rax, qword ptr [rbp - 0x168]
    rax = v7687;

    // 0x1817837e7: add rax, qword ptr [rbp - 0x108]
    rax = t233;

    // 0x1817837ee: add rax, rdi
    rax = v14863;

    // 0x1817837f1: add rax, r12
    rax = v14871;

    // 0x1817837f4: add rax, r10
    rax = v14879;

    // 0x1817837f7: add rax, r8
    rax = v14887;

    // 0x1817837fa: add rax, r9
    rax = v14895;

    // 0x1817837fd: add rax, r11
    rax = v14903;

    // 0x181783800: mov rdi, rdx
    rdi = v14712;

    // 0x181783815: add rax, rdx
    rax = t234;

    // 0x181783818: add rax, rcx
    rax = v14938;

    // 0x181783830: or rcx, qword ptr [rbp - 0xa0]
    rcx = v7730;

    // 0x181783837: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7878;

    // 0x18178383e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v10892;

    // 0x181783845: sub rdx, rsi
    rdx = t235;

    // 0x181783848: mov rax, qword ptr [rbp - 8]
    rax = v14273;

    // 0x18178384c: mov r11, qword ptr [rbp - 0x30]
    r11 = v14181;

    // 0x181783850: or rax, r11
    rax = v15006;

    // 0x181783857: or rcx, rax
    rcx = v14985;

    // 0x18178385a: imul rcx, rdx
    rcx = v14996;

    // 0x18178385e: mov r8, rdi
    r8 = v14919;

    // 0x181783861: mov r15, qword ptr [rbp - 0xc0]
    r15 = v14596;

    // 0x181783868: or r8, r15
    r8 = v15039;

    // 0x181783872: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10875;

    // 0x18178387c: sub rdx, rcx
    rdx = t236;

    // 0x18178387f: add rcx, rsi
    rcx = t237;

    // 0x181783886: add rdx, rcx
    rdx = v15077;

    // 0x181783890: mov rdi, qword ptr [rbp - 0x50]
    rdi = v12548;

    // 0x181783894: mov rsi, rdi
    rsi = v15108;

    // 0x181783897: mov r8, qword ptr [rbp - 0x140]
    r8 = v7997;

    // 0x1817838a1: add rsi, rsi
    rsi = v15114;

    // 0x1817838a4: lea rdx, [rdi + r8]
    rdx = v15112;

    // 0x1817838a8: mov rax, rdi
    rax = v15108;

    // 0x1817838ab: mov rcx, rdx
    rcx = v15129;

    // 0x1817838ae: sub rdx, rsi
    rdx = v15129;

    // 0x1817838b5: mov rsi, r8
    rsi = v15112;

    // 0x1817838b8: mov r10, r8
    r10 = v15112;

    // 0x1817838c1: mov rdi, rax
    rdi = v15131;

    // 0x1817838e7: mov r9, rax
    r9 = v15131;

    // 0x1817838ee: mov rax, r10
    rax = v15152;

    // 0x181783916: mov r8, rax
    r8 = v15300;

    // 0x181783919: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v7943;

    // 0x181783920: mov edx, r14d
    rdx = t238;

    // 0x181783923: and edx, 0xfb754e52
    rdx = t239;

    // 0x181783929: add rdx, rdx
    rdx = t240;

    // 0x181783931: add rcx, r14
    rcx = t241;

    // 0x181783934: mov rsi, rcx
    rsi = v15332;

    // 0x181783937: sub rcx, rdx
    rcx = t242;

    // 0x18178393a: mov rdi, r14
    rdi = v15309;

    // 0x181783947: and rdi, rdx
    rdi = t243;

    // 0x18178394a: and rsi, rdx
    rsi = t244;

    // 0x18178394d: and rcx, rdx
    rcx = t245;

    // 0x181783950: mov rax, qword ptr [rbp - 0x10]
    rax = v8708;

    // 0x181783954: or rax, qword ptr [rbp - 0x48]
    rax = v13268;

    // 0x18178395f: mov rdx, r8
    rdx = v15307;

    // 0x181783965: mov r10, r8
    r10 = v15397;

    // 0x18178396f: mov r9, qword ptr [rbp - 0xf8]
    r9 = v7904;

    // 0x181783976: sub r9, rdx
    r9 = t246;

    // 0x181783979: mov r12, rdx
    r12 = v15395;

    // 0x181783983: mov rdx, r9
    rdx = v15420;

    // 0x181783986: imul rdx, rax
    rdx = t247;

    // 0x18178398a: mov rax, r14
    rax = v15309;

    // 0x18178398d: shr rax, 0x24
    rax = t248;

    // 0x181783991: mov r8, r14
    r8 = v15309;

    // 0x181783994: shr r8, 0x23
    r8 = t249;

    // 0x181783998: and r8d, 0xd2560d2
    r8 = t250;

    // 0x1817839a4: seta bl
    rbx = t251;

    // 0x1817839a7: or ebx, r8d
    rbx = t252;

    // 0x1817839ad: adc eax, 0
    rax = t253;

    // 0x1817839b0: sub eax, ebx
    rax = t254;

    // 0x1817839b2: add eax, 0xe92b069
    rax = t255;

    // 0x1817839b7: shl rax, 0x24
    rax = t256;

    // 0x1817839bb: or rax, rcx
    rax = t257;

    // 0x1817839c5: mov rcx, r10
    rcx = v15405;

    // 0x1817839c8: sub rcx, rdx
    rcx = t258;

    // 0x1817839cb: lea rsi, [rcx + rax]
    rsi = t259;

    // 0x1817839cf: mov r13, qword ptr [rbp - 0xc8]
    r13 = v13531;

    // 0x1817839da: add rdx, rsi
    rdx = v15443;

    // 0x1817839dd: add rcx, qword ptr [rbp - 0x158]
    rcx = t260;

    // 0x1817839e4: sub rcx, rsi
    rcx = v15584;

    // 0x1817839e7: sub r9, rdx
    r9 = t261;

    // 0x1817839ea: add rdx, r12
    rdx = t262;

    // 0x1817839ed: mov rsi, r9
    rsi = v15600;

    // 0x1817839f0: mov r10, qword ptr [rbp - 0x78]
    r10 = v13688;

    // 0x1817839f8: add rdx, rsi
    rdx = v15608;

    // 0x1817839fb: sub rcx, rsi
    rcx = v15592;

    // 0x1817839fe: sub r9, rsi
    r9 = v15600;

    // 0x181783a01: mov r12, qword ptr [rbp - 0x70]
    r12 = v14135;

    // 0x181783a09: add rdx, rcx
    rdx = v15624;

    // 0x181783a0c: sub r9, rcx
    r9 = v15640;

    // 0x181783a0f: or r15, r11
    r15 = v15006;

    // 0x181783a12: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14712;

    // 0x181783a16: or rcx, qword ptr [rbp - 8]
    rcx = v14273;

    // 0x181783a1a: or rcx, r15
    rcx = v15670;

    // 0x181783a21: add r9, rdx
    r9 = v15654;

    // 0x181783a39: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v7930;

    // 0x181783a40: mov rdx, rbx
    rdx = v15725;

    // 0x181783a43: sub rdx, rsi
    rdx = t263;

    // 0x181783a50: add rdx, r11
    rdx = t264;

    // 0x181783a53: mov r8, rdx
    r8 = v15739;

    // 0x181783a56: mov rax, qword ptr [rbp - 0xb8]
    rax = v15377;

    // 0x181783a5d: imul r8, rax
    r8 = t265;

    // 0x181783a61: add rsi, r8
    rsi = t266;

    // 0x181783a64: mov r9, qword ptr [rbp - 0x58]
    r9 = v12535;

    // 0x181783a68: sub r9, rsi
    r9 = t267;

    // 0x181783a6b: add r9, r11
    r9 = t268;

    // 0x181783a6e: mov r11, r10
    r11 = v15618;

    // 0x181783a71: or r11, r13
    r11 = v15570;

    // 0x181783a78: or r11, r12
    r11 = v15648;

    // 0x181783a7f: sub rdx, r8
    rdx = t269;

    // 0x181783a82: sub rdx, r9
    rdx = v15812;

    // 0x181783a85: add r9, rsi
    r9 = v15755;

    // 0x181783a92: add rsi, r9
    rsi = t270;

    // 0x181783a99: add rsi, rdx
    rsi = v15838;

    // 0x181783aa8: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7700;

    // 0x181783ac3: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12175;

    // 0x181783ad7: mov r11, r14
    r11 = v15309;

    // 0x181783ada: sub r11, rdx
    r11 = t271;

    // 0x181783add: imul rax, r11
    rax = t272;

    // 0x181783ae1: add rdx, rax
    rdx = t273;

    // 0x181783ae4: sub r11, rax
    r11 = t274;

    // 0x181783ae7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v13330;

    // 0x181783aee: sub rsi, rdx
    rsi = t275;

    // 0x181783af1: mov rdi, rsi
    rdi = v15950;

    // 0x181783af8: add rdx, rdi
    rdx = v15932;

    // 0x181783afb: sub r11, rdi
    r11 = v15940;

    // 0x181783afe: sub rsi, rdi
    rsi = v15950;

    // 0x181783b05: add rdx, r10
    rdx = v15964;

    // 0x181783b08: sub rsi, r10
    rsi = v15980;

    // 0x181783b0b: sub r11, r10
    r11 = v15972;

    // 0x181783b12: add rdx, rsi
    rdx = v15992;

    // 0x181783b15: sub r11, rsi
    r11 = v16008;

    // 0x181783b1c: add r11, rdx
    r11 = v16020;

    // 0x181783b1f: mov rax, qword ptr [rbp - 0x180]
    rax = v13664;

    // 0x181783b2d: mov rsi, rbx
    rsi = v15725;

    // 0x181783b30: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7956;

    // 0x181783b37: sub rdi, rbx
    rdi = t276;

    // 0x181783b3a: mov dl, byte ptr [rbp - 0x128]
    rdx = t277;

    // 0x181783b40: mov rbx, qword ptr [rbp - 0x178]
    rbx = v14965;

    // 0x181783b57: or r15, r12
    r15 = v15648;

    // 0x181783b5a: mov rbx, qword ptr [rbp - 8]
    rbx = v14273;

    // 0x181783b5e: or r15, rbx
    r15 = v16110;

    // 0x181783b61: or r15, qword ptr [rbp - 0x20]
    r15 = v14712;

    // 0x181783b68: or r15, rax
    r15 = v16126;

    // 0x181783b6b: imul r15, rdi
    r15 = v16061;

    // 0x181783b6f: add r15, rsi
    r15 = t278;

    // 0x181783b79: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15008;

    // 0x181783b7d: or rsi, r12
    rsi = v15648;

    // 0x181783b80: mov rdi, r12
    rdi = v15648;

    // 0x181783b83: or rsi, rax
    rsi = v16126;

    // 0x181783b8d: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v7969;

    // 0x181783b94: sub rcx, r14
    rcx = t279;

    // 0x181783b97: imul rcx, rsi
    rcx = v16189;

    // 0x181783b9b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12548;

    // 0x181783b9f: sub rdx, r14
    rdx = t280;

    // 0x181783ba2: lea rax, [rcx + r14]
    rax = t281;

    // 0x181783ba6: sub rdx, rcx
    rdx = t282;

    // 0x181783ba9: mov r14, qword ptr [rbp - 0xa0]
    r14 = v15041;

    // 0x181783bb4: add rdx, rax
    rdx = v16211;

    // 0x181783bd3: mov rcx, r9
    rcx = v15892;

    // 0x181783bfc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8708;

    // 0x181783c03: mov rsi, qword ptr [rbp - 0x60]
    rsi = v15783;

    // 0x181783c07: or rsi, qword ptr [rbp - 0x48]
    rsi = v13268;

    // 0x181783c16: mov rcx, r10
    rcx = v16330;

    // 0x181783c19: or rcx, rdi
    rcx = v16332;

    // 0x181783c1c: or rcx, rsi
    rcx = t283;

    // 0x181783c23: imul rcx, rsi
    rcx = t284;

    // 0x181783c3f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8654;

    // 0x181783c5f: sub rax, rcx
    rax = t285;

    // 0x181783c62: add rdi, rax
    rdi = t286;

    // 0x181783c65: add r8, rax
    r8 = t287;

    // 0x181783c68: add rax, qword ptr [rbp - 0x98]
    rax = t288;

    // 0x181783c6f: add rcx, rdx
    rcx = t289;

    // 0x181783c77: sub r8, rdi
    r8 = v16423;

    // 0x181783c7a: sub rax, rdi
    rax = v16431;

    // 0x181783c7d: add rcx, rdi
    rcx = v16439;

    // 0x181783c80: mov rdx, r8
    rdx = v16451;

    // 0x181783c87: sub rax, rdx
    rax = v16459;

    // 0x181783c8a: add rcx, rdx
    rcx = v16467;

    // 0x181783c91: add rcx, rax
    rcx = v16489;

    // 0x181783c99: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12535;

    // 0x181783c9d: mov rsi, rdx
    rsi = v16511;

    // 0x181783cb1: mov rax, rdi
    rax = v16536;

    // 0x181783cbf: mov r9, r8
    r9 = v16549;

    // 0x181783cd1: add r9, rbx
    r9 = v16562;

    // 0x181783cd4: mov rbx, r9
    rbx = v16577;

    // 0x181783cd7: add r9, rax
    r9 = v16542;

    // 0x181783ce4: add r14, r9
    r14 = v16595;

    // 0x181783d01: add r15, r9
    r15 = v16622;

    // 0x181783d04: mov r13, r15
    r13 = v16624;

    // 0x181783d33: mov r9, qword ptr [rbp - 0x58]
    r9 = v12535;

    // 0x181783d5c: mov rdx, rax
    rdx = v16651;

    // 0x181783da3: mov rax, qword ptr [rbp - 0x1b8]
    rax = v7582;

    // 0x181783daa: mov rdi, qword ptr [rbp - 0x18]
    rdi = v14946;

    // 0x181783db1: mov rdi, qword ptr [rbp - 0x90]
    rdi = v15089;

    // 0x181783dbc: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v15697;

    // 0x181783dc7: mov rdi, qword ptr [rbp - 0x170]
    rdi = v15850;

    // 0x181783dd9: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v16139;

    // 0x181783de7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v16227;

    // 0x181783dff: mov r12, rax
    r12 = v16871;

    // 0x181783e11: mov rax, qword ptr [rbp - 0x10]
    rax = v8708;

    // 0x181783e15: or rax, qword ptr [rbp - 0xc0]
    rax = v14596;

    // 0x181783e1c: mov r15, qword ptr [rbp - 0x70]
    r15 = v14135;

    // 0x181783e20: or rax, r15
    rax = v17022;

    // 0x181783e23: or rax, qword ptr [rbp - 8]
    rax = v14273;

    // 0x181783e27: or rax, qword ptr [rbp - 0x20]
    rax = v14712;

    // 0x181783e2b: or rax, qword ptr [rbp - 0xd0]
    rax = v16312;

    // 0x181783e32: mov rcx, rax
    rcx = v17045;

    // 0x181783e35: mov rax, qword ptr [rbp - 0x1e8]
    rax = v7971;

    // 0x181783e3c: sub rax, rdx
    rax = t290;

    // 0x181783e3f: imul rax, rcx
    rax = t291;

    // 0x181783e43: add rax, rdx
    rax = t292;

    // 0x181783e4e: mov rax, qword ptr [rbp - 0x130]
    rax = v7984;

    // 0x181783e55: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v10849;

    // 0x181783e5c: sub rcx, rax
    rcx = t293;

    // 0x181783e5f: mov r14, qword ptr [rbp - 0xa0]
    r14 = v15041;

    // 0x181783e6a: add rcx, rax
    rcx = v17087;

    // 0x181783e75: mov rcx, qword ptr [rbp - 0x140]
    rcx = v7997;

    // 0x181783e7c: mov r9, qword ptr [rbp - 0x100]
    r9 = v15395;

    // 0x181783e86: mov rax, rcx
    rax = v17128;

    // 0x181783e89: mov r13, qword ptr [rbp - 0xb8]
    r13 = v15377;

    // 0x181783e90: imul rax, r13
    rax = t294;

    // 0x181783e94: mov r8, qword ptr [rbp - 0x108]
    r8 = v15397;

    // 0x181783e9b: sub r8, rax
    r8 = t295;

    // 0x181783e9e: add r8, qword ptr [rbp - 0x1a8]
    r8 = t296;

    // 0x181783ea5: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v9152;

    // 0x181783eaf: sub rdx, rax
    rdx = t297;

    // 0x181783eb7: add rax, rdx
    rax = v17140;

    // 0x181783eba: sub r8, rdx
    r8 = v17154;

    // 0x181783ebd: mov rdx, r9
    rdx = v17126;

    // 0x181783ec0: add rdx, rax
    rdx = t298;

    // 0x181783ec3: sub rcx, rax
    rcx = t299;

    // 0x181783ec6: mov rax, r8
    rax = v17192;

    // 0x181783ecd: add rdx, rax
    rdx = v17202;

    // 0x181783ed0: sub rcx, rax
    rcx = v17210;

    // 0x181783ed3: sub r8, rax
    r8 = v17192;

    // 0x181783ed6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v15008;

    // 0x181783ede: add rdx, rcx
    rdx = v17224;

    // 0x181783ee1: sub r8, rcx
    r8 = v17240;

    // 0x181783ee8: add r8, rdx
    r8 = v17254;

    // 0x181783ef3: mov rcx, qword ptr [rbp - 0x158]
    rcx = v8010;

    // 0x181783efa: mov rax, qword ptr [rbp - 0x110]
    rax = v15540;

    // 0x181783f01: sub rcx, rax
    rcx = t300;

    // 0x181783f04: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v17297;

    // 0x181783f0c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10892;

    // 0x181783f13: sub rdx, rax
    rdx = t301;

    // 0x181783f16: add rax, rcx
    rax = t302;

    // 0x181783f19: sub rdx, rcx
    rdx = t303;

    // 0x181783f20: add rdx, rax
    rdx = v17319;

    // 0x181783f39: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v8023;

    // 0x181783f40: imul rdx, r9
    rdx = t304;

    // 0x181783f44: or r10, qword ptr [rbp - 0x48]
    r10 = t305;

    // 0x181783f48: imul r10, r9
    r10 = t306;

    // 0x181783f56: mov rax, r10
    rax = v17375;

    // 0x181783f59: imul rax, rsi
    rax = t307;

    // 0x181783f5d: add rax, rdx
    rax = t308;

    // 0x181783f60: imul r10, rcx
    r10 = t309;

    // 0x181783f68: imul rcx, r9
    rcx = t310;

    // 0x181783f6c: add rcx, r10
    rcx = t311;

    // 0x181783f6f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12548;

    // 0x181783f73: add rdx, rcx
    rdx = v17405;

    // 0x181783f76: mov r11, qword ptr [rbp - 0xc8]
    r11 = v13531;

    // 0x181783f81: imul rsi, r9
    rsi = t312;

    // 0x181783f85: sub r10, rdx
    r10 = v17395;

    // 0x181783f88: add r10, rsi
    r10 = t313;

    // 0x181783f8b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v13688;

    // 0x181783f93: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9075;

    // 0x181783f9a: add rdi, rcx
    rdi = t314;

    // 0x181783f9d: sub rdi, rdx
    rdi = v17457;

    // 0x181783fa0: sub rdi, rsi
    rdi = v17465;

    // 0x181783fa3: mov r8, rdi
    r8 = v17473;

    // 0x181783fb0: add rdi, r8
    rdi = t315;

    // 0x181783fb3: add rax, rdx
    rax = v17387;

    // 0x181783fbe: add rax, r8
    rax = v17493;

    // 0x181783fc1: sub r10, r8
    r10 = v17441;

    // 0x181783fc4: add rcx, qword ptr [rbp - 0x58]
    rcx = v17405;

    // 0x181783fc8: sub rcx, rdx
    rcx = v17523;

    // 0x181783fcb: sub rcx, rsi
    rcx = v17531;

    // 0x181783fce: sub rcx, rdi
    rcx = v17539;

    // 0x181783fd5: add rax, r10
    rax = v17507;

    // 0x181783fd8: sub rcx, r10
    rcx = v17547;

    // 0x181783fdf: add rcx, rax
    rcx = v17559;

    // 0x181783ff4: mov r15, qword ptr [rbp - 0x28]
    r15 = v7702;

    // 0x181783ffb: mov rsi, qword ptr [rbp - 0x160]
    rsi = v8036;

    // 0x181784012: mov rcx, rsi
    rcx = v17621;

    // 0x181784015: mov r10, rsi
    r10 = v17621;

    // 0x181784018: imul rcx, r13
    rcx = t316;

    // 0x18178401c: add rax, rcx
    rax = t317;

    // 0x18178401f: sub rdx, rax
    rdx = t318;

    // 0x181784022: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v11307;

    // 0x181784029: add rsi, rdx
    rsi = t319;

    // 0x181784030: mov r8, r11
    r8 = v17423;

    // 0x181784033: add rcx, rsi
    rcx = v17633;

    // 0x181784036: sub r10, rcx
    r10 = t320;

    // 0x181784039: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v9267;

    // 0x181784040: add r11, rdx
    r11 = t321;

    // 0x181784043: mov ecx, r9d
    rcx = t322;

    // 0x181784046: add rcx, rdx
    rcx = t323;

    // 0x181784053: add r15, qword ptr [rbp - 0x1a0]
    r15 = t324;

    // 0x18178405a: imul r15, qword ptr [rbp - 0x48]
    r15 = t325;

    // 0x18178405f: mov rdi, qword ptr [rbp - 0x198]
    rdi = v13757;

    // 0x181784066: sub rdi, r15
    rdi = t326;

    // 0x181784073: add rdx, rdi
    rdx = t327;

    // 0x181784088: imul r9, r13
    r9 = t328;

    // 0x18178409a: imul r13, rdi
    r13 = t329;

    // 0x1817840a8: add rdi, r13
    rdi = t330;

    // 0x1817840af: mov r9, qword ptr [rbp - 0x78]
    r9 = v13688;

    // 0x1817840b7: sub r13, rdi
    r13 = v17769;

    // 0x1817840c4: add r8, r13
    r8 = t331;

    // 0x1817840cf: sub r11, r9
    r11 = v17687;

    // 0x1817840d2: sub r11, rsi
    r11 = v17819;

    // 0x1817840d5: sub rcx, r9
    rcx = v17698;

    // 0x1817840d8: sub rcx, rsi
    rcx = v17835;

    // 0x1817840db: add rsi, rax
    rsi = v17637;

    // 0x1817840de: sub r10, r9
    r10 = v17677;

    // 0x1817840e1: add rsi, r9
    rsi = v17851;

    // 0x1817840e4: mov rax, r11
    rax = v17827;

    // 0x1817840e7: mov r14, qword ptr [rbp - 0x70]
    r14 = v14135;

    // 0x1817840ef: sub r10, rax
    r10 = v17859;

    // 0x1817840f2: sub rcx, rax
    rcx = v17843;

    // 0x1817840f5: add rsi, rax
    rsi = v17867;

    // 0x1817840f8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v15008;

    // 0x181784100: sub rcx, r10
    rcx = v17891;

    // 0x181784103: add rsi, r10
    rsi = v17899;

    // 0x181784110: add rax, rsi
    rax = t332;

    // 0x181784113: mov r11, qword ptr [rbp - 0xa0]
    r11 = v15041;

    // 0x18178411e: add rax, rcx
    rax = v17931;

    // 0x181784129: mov rax, qword ptr [rbp - 0x1f8]
    rax = v8049;

    // 0x181784130: mov r9, qword ptr [rbp - 0xf0]
    r9 = v11010;

    // 0x181784137: sub r9, rax
    r9 = t333;

    // 0x18178413f: add rax, r9
    rax = v17964;

    // 0x181784142: mov r10, qword ptr [rbp - 0x50]
    r10 = v12548;

    // 0x181784146: sub r10, rax
    r10 = t334;

    // 0x18178414d: add r9, r10
    r9 = v17998;

    // 0x181784150: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v10862;

    // 0x181784157: sub rcx, rax
    rcx = t335;

    // 0x18178415a: sub rcx, r10
    rcx = v18012;

    // 0x18178415d: add r10, rax
    r10 = v17980;

    // 0x181784167: sub rcx, r9
    rcx = v18020;

    // 0x18178416a: add r10, r9
    r10 = v18028;

    // 0x181784171: add r10, rcx
    r10 = v18056;

    // 0x18178417c: add rdx, r15
    rdx = v17716;

    // 0x181784189: sub rax, rdx
    rax = t336;

    // 0x181784191: mov rcx, qword ptr [rbp - 0x120]
    rcx = v14302;

    // 0x181784198: sub rcx, rdx
    rcx = t337;

    // 0x18178419b: sub rcx, rax
    rcx = v18111;

    // 0x18178419e: mov rsi, rcx
    rsi = v18119;

    // 0x1817841ab: add rcx, rsi
    rcx = t338;

    // 0x1817841b3: mov r10, qword ptr [rbp - 0x88]
    r10 = v13330;

    // 0x1817841ba: sub r10, rdx
    r10 = t339;

    // 0x1817841bd: sub r10, rax
    r10 = v18145;

    // 0x1817841c0: mov r9, qword ptr [rbp - 0x168]
    r9 = v7687;

    // 0x1817841c7: sub r10, rcx
    r10 = v18153;

    // 0x1817841ca: sub r10, r9
    r10 = t340;

    // 0x1817841d7: add rsi, r10
    rsi = t341;

    // 0x1817841da: add rdx, r9
    rdx = t342;

    // 0x1817841dd: add rdx, rax
    rdx = v18189;

    // 0x1817841e0: add rdx, rcx
    rdx = v18197;

    // 0x1817841ed: add rax, rdx
    rax = t343;

    // 0x1817841f4: add rax, rsi
    rax = v18215;

    // 0x18178422c: add rax, qword ptr [rbp - 0x118]
    rax = t344;

    // 0x181784238: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7917;

    // 0x18178424f: add rcx, rax
    rcx = v18302;

    // 0x18178425a: sub r13, r8
    r13 = v17793;

    // 0x181784267: add rax, r13
    rax = t345;

    // 0x18178426e: sub r13, rax
    r13 = v18329;

    // 0x18178427b: add rcx, r13
    rcx = t346;

    // 0x18178427e: add rcx, 0x706d6
    rcx = t347;

    // 0x181784289: sub r13, rcx
    r13 = v18351;

    // 0x181784296: add rdx, r13
    rdx = t348;

    // 0x18178429d: mov r9, qword ptr [rbp - 0x10]
    r9 = v17752;

    // 0x1817842a1: add r9, rsi
    r9 = t349;

    // 0x1817842a4: add r9, rdi
    r9 = v18405;

    // 0x1817842a7: add r9, r8
    r9 = v18413;

    // 0x1817842aa: add r9, rax
    r9 = v18421;

    // 0x1817842ad: add r9, rcx
    r9 = v18429;

    // 0x1817842b0: add r9, rdx
    r9 = v18437;

    // 0x1817842bd: add rax, r9
    rax = t350;

    // 0x1817842c0: add rax, qword ptr [rbp - 0x18]
    rax = t351;

    // 0x1817842cb: pop rbp
    rbp = v6760;

    // 0x18039be3f: mov rsp, r12
    rsp = v16981;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v16886;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16899;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16912;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16040;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v16936;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v16949;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v17068;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v17105;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v17274;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v17339;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v17579;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v17945;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v18068;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2ac8: mov rdi, qword ptr [rsp + 0x100]
    rdi = v12857;

    // 0x1801a2b02: mov rdx, rdi
    rdx = v18697;

    // 0x1801a2b09: mov rbp, rdx
    rbp = v18711;

    // 0x1801a2b10: mov rcx, rdx
    rcx = v18711;

    // 0x1801a2b21: xor rbp, rdi
    rbp = 0x6fbdb3804ce60146;

    // 0x1801a2b3f: neg r14
    r14 = 0xe9e2a364a32eb140;

    // 0x1801a2b42: mov rcx, qword ptr [rax + r14]
    rcx = 0x0;

    // 0x1801a2b51: neg rbx
    rbx = 0x50ea2bc009a41254;

    // 0x1801a2b54: mov r12, qword ptr [rax + rbx]
    r12 = 0x0;

    // 0x1801a2b7e: xor r8, rdx
    r8 = 0xe16fa7d4627eb3d2;

    // 0x1801a2b89: neg rsi
    rsi = 0xd92de2914b9ad574;

    // 0x1801a2b8c: mov rdx, qword ptr [rax + rsi]
    rdx = 0x0;

    // 0x1801a2b90: imul r10, rbp
    r10 = 0xa66a0ebdea23c8de;

    // 0x1801a2ba0: sub rax, r10
    rax = 0x12c2f52c52b082b6;

    // 0x1801a2ba3: movabs r15, 0xe483610821bd85be
    r15 = 0xe483610821bd85be;

    // 0x1801a2bb2: call rax
    rsp = 0x7fff001fef70;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t359;
    *(uint8_t*)0x7fff001fee7e = t360;
    *(uint8_t*)0x7fff001fee7d = t361;
    *(uint8_t*)0x7fff001fee7c = t362;
    *(uint8_t*)0x7fff001fee7b = t363;
    *(uint8_t*)0x7fff001fee7a = t364;
    *(uint8_t*)0x7fff001fee79 = t365;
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
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t373;
    *(uint8_t*)0x7fff001feebe = t374;
    *(uint8_t*)0x7fff001feebd = t375;
    *(uint8_t*)0x7fff001feebc = t376;
    *(uint8_t*)0x7fff001feebb = t377;
    *(uint8_t*)0x7fff001feeba = t378;
    *(uint8_t*)0x7fff001feeb9 = t379;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t380;
    *(uint8_t*)0x7fff001feec6 = t381;
    *(uint8_t*)0x7fff001feec5 = t382;
    *(uint8_t*)0x7fff001feec4 = t383;
    *(uint8_t*)0x7fff001feec3 = t384;
    *(uint8_t*)0x7fff001feec2 = t385;
    *(uint8_t*)0x7fff001feec1 = t386;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t387;
    *(uint8_t*)0x7fff001feee6 = t388;
    *(uint8_t*)0x7fff001feee5 = t389;
    *(uint8_t*)0x7fff001feee4 = t390;
    *(uint8_t*)0x7fff001feee3 = t391;
    *(uint8_t*)0x7fff001feee2 = t392;
    *(uint8_t*)0x7fff001feee1 = t393;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t394;
    *(uint8_t*)0x7fff001feefe = t395;
    *(uint8_t*)0x7fff001feefd = t396;
    *(uint8_t*)0x7fff001feefc = t397;
    *(uint8_t*)0x7fff001feefb = t398;
    *(uint8_t*)0x7fff001feefa = t399;
    *(uint8_t*)0x7fff001feef9 = t400;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t401;
    *(uint8_t*)0x7fff001fef0e = t402;
    *(uint8_t*)0x7fff001fef0d = t403;
    *(uint8_t*)0x7fff001fef0c = t404;
    *(uint8_t*)0x7fff001fef0b = t405;
    *(uint8_t*)0x7fff001fef0a = t406;
    *(uint8_t*)0x7fff001fef09 = t407;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t408;
    *(uint8_t*)0x7fff001fef36 = t409;
    *(uint8_t*)0x7fff001fef35 = t410;
    *(uint8_t*)0x7fff001fef34 = t411;
    *(uint8_t*)0x7fff001fef33 = t412;
    *(uint8_t*)0x7fff001fef32 = t413;
    *(uint8_t*)0x7fff001fef31 = t414;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t422;
    *(uint8_t*)0x7fff001fef7e = t423;
    *(uint8_t*)0x7fff001fef7d = t424;
    *(uint8_t*)0x7fff001fef7c = t425;
    *(uint8_t*)0x7fff001fef7b = t426;
    *(uint8_t*)0x7fff001fef7a = t427;
    *(uint8_t*)0x7fff001fef79 = t428;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t429;
    *(uint8_t*)0x7fff001fefbe = t430;
    *(uint8_t*)0x7fff001fefbd = t431;
    *(uint8_t*)0x7fff001fefbc = t432;
    *(uint8_t*)0x7fff001fefbb = t433;
    *(uint8_t*)0x7fff001fefba = t434;
    *(uint8_t*)0x7fff001fefb9 = t435;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039ffd6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d3bdb2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d3bdc3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c0c942: push rbp
    *(uint8_t*)0x7fff001fee37 = t429;
    *(uint8_t*)0x7fff001fee36 = t430;
    *(uint8_t*)0x7fff001fee35 = t431;
    *(uint8_t*)0x7fff001fee34 = t432;
    *(uint8_t*)0x7fff001fee33 = t433;
    *(uint8_t*)0x7fff001fee32 = t434;
    *(uint8_t*)0x7fff001fee31 = t435;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c0c951: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x180c0c95d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t436;
    *(uint8_t*)0x7fff001fed06 = t437;
    *(uint8_t*)0x7fff001fed05 = t438;
    *(uint8_t*)0x7fff001fed04 = t439;
    *(uint8_t*)0x7fff001fed03 = t440;
    *(uint8_t*)0x7fff001fed02 = t441;
    *(uint8_t*)0x7fff001fed01 = t442;
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x180c0c98e: cmp rdx, rax
    *(bytes<0>*)<sym> = t443;

    // 0x180c0c991: adc esi, 0
    *(bytes<0>*)<sym> = t444;

    // 0x180c0c9a5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x180c0c9a9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xc5655bdfb136afb1;

    // 0x180c0c9ba: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xc5655bdfb136afb2;

    // 0x180c0c9c8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2914;

    // 0x180c0c9d8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe4e464161cd9f1d0;

    // 0x180c0c9df: mov dword ptr [rbp - 0x58], edi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180c0c9ec: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe4e464161cd9f1cf;

    // 0x180c0c9f7: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v2965;

    // 0x180c0ca03: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2985;

    // 0x180c0ca1a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t445;
    *(uint8_t*)0x7fff001fed2e = t446;
    *(uint8_t*)0x7fff001fed2d = t447;
    *(uint8_t*)0x7fff001fed2c = t448;
    *(uint8_t*)0x7fff001fed2b = t449;
    *(uint8_t*)0x7fff001fed2a = t450;
    *(uint8_t*)0x7fff001fed29 = t451;
    *(uint64_t*)0x7fff001fed28 = v3012;

    // 0x180c0ca26: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3025;

    // 0x180c0ca32: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t452;
    *(uint8_t*)0x7fff001fed1e = t453;
    *(uint8_t*)0x7fff001fed1d = t454;
    *(uint8_t*)0x7fff001fed1c = t455;
    *(uint8_t*)0x7fff001fed1b = t456;
    *(uint8_t*)0x7fff001fed1a = t457;
    *(uint8_t*)0x7fff001fed19 = t458;
    *(uint64_t*)0x7fff001fed18 = v3038;

    // 0x180c0ca41: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t459;
    *(uint8_t*)0x7fff001fedb6 = t460;
    *(uint8_t*)0x7fff001fedb5 = t461;
    *(uint8_t*)0x7fff001fedb4 = t462;
    *(uint8_t*)0x7fff001fedb3 = t463;
    *(uint8_t*)0x7fff001fedb2 = t464;
    *(uint8_t*)0x7fff001fedb1 = t465;
    *(uint64_t*)0x7fff001fedb0 = v3051;

    // 0x180c0ca4d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t466;
    *(uint8_t*)0x7fff001fed26 = t467;
    *(uint8_t*)0x7fff001fed25 = t468;
    *(uint8_t*)0x7fff001fed24 = t469;
    *(uint8_t*)0x7fff001fed23 = t470;
    *(uint8_t*)0x7fff001fed22 = t471;
    *(uint8_t*)0x7fff001fed21 = t472;
    *(uint64_t*)0x7fff001fed20 = v3064;

    // 0x180c0ca64: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t473;
    *(uint8_t*)0x7fff001fed16 = t474;
    *(uint8_t*)0x7fff001fed15 = t475;
    *(uint8_t*)0x7fff001fed14 = t476;
    *(uint8_t*)0x7fff001fed13 = t477;
    *(uint8_t*)0x7fff001fed12 = t478;
    *(uint8_t*)0x7fff001fed11 = t479;
    *(uint64_t*)0x7fff001fed10 = v3079;

    // 0x180c0ca7b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t480;
    *(uint8_t*)0x7fff001fed46 = t481;
    *(uint8_t*)0x7fff001fed45 = t482;
    *(uint8_t*)0x7fff001fed44 = t483;
    *(uint8_t*)0x7fff001fed43 = t484;
    *(uint8_t*)0x7fff001fed42 = t485;
    *(uint8_t*)0x7fff001fed41 = t486;
    *(uint64_t*)0x7fff001fed40 = v3094;

    // 0x180c0ca8a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t487;
    *(uint8_t*)0x7fff001fed0e = t488;
    *(uint8_t*)0x7fff001fed0d = t489;
    *(uint8_t*)0x7fff001fed0c = t490;
    *(uint8_t*)0x7fff001fed0b = t491;
    *(uint8_t*)0x7fff001fed0a = t492;
    *(uint8_t*)0x7fff001fed09 = t493;
    *(uint64_t*)0x7fff001fed08 = v3107;

    // 0x180c0ca99: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3120;

    // 0x180c0caa9: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x180c0cab9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3152;

    // 0x180c0cacb: cmp rax, 0x38
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x180c0cadc: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3213;

    // 0x180c0cb10: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3281;

    // 0x180c0cb23: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t494;
    *(uint8_t*)0x7fff001fed3e = t495;
    *(uint8_t*)0x7fff001fed3d = t496;
    *(uint8_t*)0x7fff001fed3c = t497;
    *(uint8_t*)0x7fff001fed3b = t498;
    *(uint8_t*)0x7fff001fed3a = t499;
    *(uint8_t*)0x7fff001fed39 = t500;
    *(uint64_t*)0x7fff001fed38 = v3133;

    // 0x180c0cb3f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x180c0cb49: add ebx, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x180c0cb54: cmp rax, r11
    *(bytes<0>*)<sym> = t502;

    // 0x180c0cb57: adc ebx, esi
    *(bytes<0>*)<sym> = t503;

    // 0x180c0cb59: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c0cb6d: cmp rax, 0x30
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x180c0cb7e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3501;

    // 0x180c0cba3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3532;

    // 0x180c0cbc3: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x48;

    // 0x180c0cbd3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3603;

    // 0x180c0cbe4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3631;

    // 0x180c0cbef: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x40;

    // 0x180c0cbfd: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3686;

    // 0x180c0cc0b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3714;

    // 0x180c0cc2d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x32557f;

    // 0x180c0cc3e: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v3783;

    // 0x180c0cc4f: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3811;

    // 0x180c0cc60: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x325587;

    // 0x180c0cc73: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3860;

    // 0x180c0cc90: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3901;

    // 0x180c0cc97: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x180c0ccaf: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3956;

    // 0x180c0cdd1: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001fed97 = t504;
    *(uint8_t*)0x7fff001fed96 = t505;
    *(uint8_t*)0x7fff001fed95 = t506;
    *(uint8_t*)0x7fff001fed94 = t507;
    *(uint8_t*)0x7fff001fed93 = t508;
    *(uint8_t*)0x7fff001fed92 = t509;
    *(uint8_t*)0x7fff001fed91 = t510;
    *(uint64_t*)0x7fff001fed90 = v3460;

    // 0x180c0cde9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa13f68397dbb77ef;

    // 0x180c0cdf7: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4329;

    // 0x180c0ce0b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6184853aa45ec6e;

    // 0x180c0cf00: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4635;

    // 0x180c0cf4d: mov qword ptr [r11 + rcx], rdx
    *(uint64_t*)0x7fff001fed90 = v4725;

    // 0x180c0cf54: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4738;

    // 0x180c0cf62: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v4767;

    // 0x180c0d075: mov dword ptr [rbp - 0x6c], edi
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x180c0d089: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5116;

    // 0x180c0d0a1: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5144;

    // 0x180c0d195: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5435;

    // 0x180c0d1a0: mov ebx, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x180c0d1c9: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v5490;

    // 0x180c0d213: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa1af17a61c30aabe;

    // 0x180c0d222: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5595;

    // 0x180c0d232: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5612;

    // 0x180c0d25a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5635;

    // 0x180c0d2b8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5727;

    // 0x180c0d2d9: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5767;

    // 0x180c0d31a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5860;

    // 0x180c0d351: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5924;

    // 0x180c0d369: mov qword ptr [r10], r12
    *(uint64_t*)0x7fff001fee40 = v5868;

    // 0x180c0d36c: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v5960;

    // 0x180c0d388: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t519;
    *(uint8_t*)0x7fff001fee7e = t520;
    *(uint8_t*)0x7fff001fee7d = t521;
    *(uint8_t*)0x7fff001fee7c = t522;
    *(uint8_t*)0x7fff001fee7b = t523;
    *(uint8_t*)0x7fff001fee7a = t524;
    *(uint8_t*)0x7fff001fee79 = t525;
    *(uint64_t*)0x7fff001fee78 = v6008;

    // 0x180c0d3ef: mov qword ptr [r10 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t526;
    *(uint8_t*)0x7fff001feebe = t527;
    *(uint8_t*)0x7fff001feebd = t528;
    *(uint8_t*)0x7fff001feebc = t529;
    *(uint8_t*)0x7fff001feebb = t530;
    *(uint8_t*)0x7fff001feeba = t531;
    *(uint8_t*)0x7fff001feeb9 = t532;
    *(uint64_t*)0x7fff001feeb8 = v6158;

    // 0x180c0d43f: mov qword ptr [r10 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t533;
    *(uint8_t*)0x7fff001feec6 = t534;
    *(uint8_t*)0x7fff001feec5 = t535;
    *(uint8_t*)0x7fff001feec4 = t536;
    *(uint8_t*)0x7fff001feec3 = t537;
    *(uint8_t*)0x7fff001feec2 = t538;
    *(uint8_t*)0x7fff001feec1 = t539;
    *(uint64_t*)0x7fff001feec0 = v6301;

    // 0x180c0d454: mov qword ptr [r10 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t540;
    *(uint8_t*)0x7fff001feefe = t541;
    *(uint8_t*)0x7fff001feefd = t542;
    *(uint8_t*)0x7fff001feefc = t543;
    *(uint8_t*)0x7fff001feefb = t544;
    *(uint8_t*)0x7fff001feefa = t545;
    *(uint8_t*)0x7fff001feef9 = t546;
    *(uint64_t*)0x7fff001feef8 = v6334;

    // 0x180c0d48a: mov qword ptr [r10 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t547;
    *(uint8_t*)0x7fff001fef7e = t548;
    *(uint8_t*)0x7fff001fef7d = t549;
    *(uint8_t*)0x7fff001fef7c = t550;
    *(uint8_t*)0x7fff001fef7b = t551;
    *(uint8_t*)0x7fff001fef7a = t552;
    *(uint8_t*)0x7fff001fef79 = t553;
    *(uint64_t*)0x7fff001fef78 = v6415;

    // 0x180c0d4a5: mov qword ptr [r10 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v6450;

    // 0x180c0d4c1: mov qword ptr [r10 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t554;
    *(uint8_t*)0x7fff001fefbe = t555;
    *(uint8_t*)0x7fff001fefbd = t556;
    *(uint8_t*)0x7fff001fefbc = t557;
    *(uint8_t*)0x7fff001fefbb = t558;
    *(uint8_t*)0x7fff001fefba = t559;
    *(uint8_t*)0x7fff001fefb9 = t560;
    *(uint64_t*)0x7fff001fefb8 = v6485;

    // 0x180c0d4e4: mov qword ptr [r10 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6522;

    // 0x180c0d51f: mov qword ptr [r10 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6577;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v6764;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff001ff028 = 0x580000000000000000;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t561;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v6494;
    *(uint8_t*)0x7fff001ff016 = v6495;
    *(uint8_t*)0x7fff001ff015 = v6496;
    *(uint8_t*)0x7fff001ff014 = v6497;
    *(uint8_t*)0x7fff001ff013 = v6498;
    *(uint8_t*)0x7fff001ff012 = v6499;
    *(uint8_t*)0x7fff001ff011 = v6500;
    *(uint8_t*)0x7fff001ff00f = v6459;
    *(uint8_t*)0x7fff001ff00e = v6460;
    *(uint8_t*)0x7fff001ff00d = v6461;
    *(uint8_t*)0x7fff001ff00c = v6462;
    *(uint8_t*)0x7fff001ff00b = v6463;
    *(uint8_t*)0x7fff001ff00a = v6464;
    *(uint8_t*)0x7fff001ff009 = v6465;
    *(uint128_t*)0x7fff001ff008 = v6850;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t562;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v6424;
    *(uint8_t*)0x7fff001fefd6 = v6425;
    *(uint8_t*)0x7fff001fefd5 = v6426;
    *(uint8_t*)0x7fff001fefd4 = v6427;
    *(uint8_t*)0x7fff001fefd3 = v6428;
    *(uint8_t*)0x7fff001fefd2 = v6429;
    *(uint8_t*)0x7fff001fefd1 = v6430;
    *(uint8_t*)0x7fff001fefcf = v2535;
    *(uint8_t*)0x7fff001fefce = v2536;
    *(uint8_t*)0x7fff001fefcd = v2537;
    *(uint8_t*)0x7fff001fefcc = v2538;
    *(uint8_t*)0x7fff001fefcb = v2539;
    *(uint8_t*)0x7fff001fefca = v2540;
    *(uint8_t*)0x7fff001fefc9 = v2541;
    *(uint128_t*)0x7fff001fefc8 = v6971;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t563;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2543;
    *(uint8_t*)0x7fff001fefc6 = v2544;
    *(uint8_t*)0x7fff001fefc5 = v2545;
    *(uint8_t*)0x7fff001fefc4 = v2546;
    *(uint8_t*)0x7fff001fefc3 = v2547;
    *(uint8_t*)0x7fff001fefc2 = v2548;
    *(uint8_t*)0x7fff001fefc1 = v2549;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v7002;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t564;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2475;
    *(uint8_t*)0x7fff001fef96 = v2476;
    *(uint8_t*)0x7fff001fef95 = v2477;
    *(uint8_t*)0x7fff001fef94 = v2478;
    *(uint8_t*)0x7fff001fef93 = v2479;
    *(uint8_t*)0x7fff001fef92 = v2480;
    *(uint8_t*)0x7fff001fef91 = v2481;
    *(uint8_t*)0x7fff001fef8f = v2464;
    *(uint8_t*)0x7fff001fef8e = v2465;
    *(uint8_t*)0x7fff001fef8d = v2466;
    *(uint8_t*)0x7fff001fef8c = v2467;
    *(uint8_t*)0x7fff001fef8b = v2468;
    *(uint8_t*)0x7fff001fef8a = v2469;
    *(uint8_t*)0x7fff001fef89 = v2470;
    *(uint128_t*)0x7fff001fef88 = v7093;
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
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t565;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2415;
    *(uint8_t*)0x7fff001fef66 = v2416;
    *(uint8_t*)0x7fff001fef65 = v2417;
    *(uint8_t*)0x7fff001fef64 = v2418;
    *(uint8_t*)0x7fff001fef63 = v2419;
    *(uint8_t*)0x7fff001fef62 = v2420;
    *(uint8_t*)0x7fff001fef61 = v2421;
    *(uint8_t*)0x7fff001fef5f = v2401;
    *(uint8_t*)0x7fff001fef5e = v2402;
    *(uint8_t*)0x7fff001fef5d = v2403;
    *(uint8_t*)0x7fff001fef5c = v2404;
    *(uint8_t*)0x7fff001fef5b = v2405;
    *(uint8_t*)0x7fff001fef5a = v2406;
    *(uint8_t*)0x7fff001fef59 = v2407;
    *(uint128_t*)0x7fff001fef58 = v7184;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t566;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v6343;
    *(uint8_t*)0x7fff001fef56 = v6344;
    *(uint8_t*)0x7fff001fef55 = v6345;
    *(uint8_t*)0x7fff001fef54 = v6346;
    *(uint8_t*)0x7fff001fef53 = v6347;
    *(uint8_t*)0x7fff001fef52 = v6348;
    *(uint8_t*)0x7fff001fef51 = v6349;
    *(uint8_t*)0x7fff001fef4f = v2357;
    *(uint8_t*)0x7fff001fef4e = v2358;
    *(uint8_t*)0x7fff001fef4d = v2359;
    *(uint8_t*)0x7fff001fef4c = v2360;
    *(uint8_t*)0x7fff001fef4b = v2361;
    *(uint8_t*)0x7fff001fef4a = v2362;
    *(uint8_t*)0x7fff001fef49 = v2363;
    *(uint128_t*)0x7fff001fef48 = v7215;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t567;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2365;
    *(uint8_t*)0x7fff001fef46 = v2366;
    *(uint8_t*)0x7fff001fef45 = v2367;
    *(uint8_t*)0x7fff001fef44 = v2368;
    *(uint8_t*)0x7fff001fef43 = v2369;
    *(uint8_t*)0x7fff001fef42 = v2370;
    *(uint8_t*)0x7fff001fef41 = v2371;
    *(uint8_t*)0x7fff001fef3f = v2346;
    *(uint8_t*)0x7fff001fef3e = v2347;
    *(uint8_t*)0x7fff001fef3d = v2348;
    *(uint8_t*)0x7fff001fef3c = v2349;
    *(uint8_t*)0x7fff001fef3b = v2350;
    *(uint8_t*)0x7fff001fef3a = v2351;
    *(uint8_t*)0x7fff001fef39 = v2352;
    *(uint128_t*)0x7fff001fef38 = v7246;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t568;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2316;
    *(uint8_t*)0x7fff001fef26 = v2317;
    *(uint8_t*)0x7fff001fef25 = v2318;
    *(uint8_t*)0x7fff001fef24 = v2319;
    *(uint8_t*)0x7fff001fef23 = v2320;
    *(uint8_t*)0x7fff001fef22 = v2321;
    *(uint8_t*)0x7fff001fef21 = v2322;
    *(uint8_t*)0x7fff001fef1f = v6310;
    *(uint8_t*)0x7fff001fef1e = v6311;
    *(uint8_t*)0x7fff001fef1d = v6312;
    *(uint8_t*)0x7fff001fef1c = v6313;
    *(uint8_t*)0x7fff001fef1b = v6314;
    *(uint8_t*)0x7fff001fef1a = v6315;
    *(uint8_t*)0x7fff001fef19 = v6316;
    *(uint128_t*)0x7fff001fef18 = v7307;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t569;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v6167;
    *(uint8_t*)0x7fff001fef16 = v6168;
    *(uint8_t*)0x7fff001fef15 = v6169;
    *(uint8_t*)0x7fff001fef14 = v6170;
    *(uint8_t*)0x7fff001fef13 = v6171;
    *(uint8_t*)0x7fff001fef12 = v6172;
    *(uint8_t*)0x7fff001fef11 = v6173;
    *(uint8_t*)0x7fff001fef0f = v2275;
    *(uint8_t*)0x7fff001fef0e = v2276;
    *(uint8_t*)0x7fff001fef0d = v2277;
    *(uint8_t*)0x7fff001fef0c = v2278;
    *(uint8_t*)0x7fff001fef0b = v2279;
    *(uint8_t*)0x7fff001fef0a = v2280;
    *(uint8_t*)0x7fff001fef09 = v2281;
    *(uint128_t*)0x7fff001fef08 = v7338;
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
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x7f;
    *(uint8_t*)0x7fff001feeea = 0xff;
    *(uint8_t*)0x7fff001feee9 = 0xb6;
    *(uint128_t*)0x7fff001feee8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t570;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v6017;
    *(uint8_t*)0x7fff001feed6 = v6018;
    *(uint8_t*)0x7fff001feed5 = v6019;
    *(uint8_t*)0x7fff001feed4 = v6020;
    *(uint8_t*)0x7fff001feed3 = v6021;
    *(uint8_t*)0x7fff001feed2 = v6022;
    *(uint8_t*)0x7fff001feed1 = v6023;
    *(uint8_t*)0x7fff001feecf = v2146;
    *(uint8_t*)0x7fff001feece = v2147;
    *(uint8_t*)0x7fff001feecd = v2148;
    *(uint8_t*)0x7fff001feecc = v2149;
    *(uint8_t*)0x7fff001feecb = v2150;
    *(uint8_t*)0x7fff001feeca = v2151;
    *(uint8_t*)0x7fff001feec9 = v2152;
    *(uint128_t*)0x7fff001feec8 = v7459;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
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
    *(uint128_t*)0x7fff001feea8 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t571;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5982;
    *(uint8_t*)0x7fff001feea6 = v5983;
    *(uint8_t*)0x7fff001feea5 = v5984;
    *(uint8_t*)0x7fff001feea4 = v5985;
    *(uint8_t*)0x7fff001feea3 = v5986;
    *(uint8_t*)0x7fff001feea2 = v5987;
    *(uint8_t*)0x7fff001feea1 = v5988;
    *(uint8_t*)0x7fff001fee9f = v5971;
    *(uint8_t*)0x7fff001fee9e = v5972;
    *(uint8_t*)0x7fff001fee9d = v5973;
    *(uint8_t*)0x7fff001fee9c = v5974;
    *(uint8_t*)0x7fff001fee9b = v5975;
    *(uint8_t*)0x7fff001fee9a = v5976;
    *(uint8_t*)0x7fff001fee99 = v5977;
    *(uint128_t*)0x7fff001fee98 = v7550;

    // 0x18018b8a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee98 = v7605;

    // 0x18018b8b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff030 = v7626;

    // 0x181782140: push rbp
    *(uint8_t*)0x7fff001fee87 = t572;
    *(uint8_t*)0x7fff001fee86 = t573;
    *(uint8_t*)0x7fff001fee85 = t574;
    *(uint8_t*)0x7fff001fee84 = t575;
    *(uint8_t*)0x7fff001fee83 = t576;
    *(uint8_t*)0x7fff001fee82 = t577;
    *(uint8_t*)0x7fff001fee81 = t578;
    *(uint64_t*)0x7fff001fee80 = v6760;

    // 0x18178214f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001fed1f = 0x5;
    *(uint8_t*)0x7fff001fed1e = 0x3d;
    *(uint8_t*)0x7fff001fed1d = 0x66;
    *(uint8_t*)0x7fff001fed1c = 0x79;
    *(uint8_t*)0x7fff001fed1b = 0xb7;
    *(uint8_t*)0x7fff001fed1a = 0x91;
    *(uint8_t*)0x7fff001fed19 = 0x2f;
    *(uint64_t*)0x7fff001fed18 = v7687;

    // 0x18178217f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x84316ae9a25a0123;

    // 0x181782186: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fede0 = v7730;

    // 0x181782199: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x84316ae9a25a0124;

    // 0x1817821a0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee78 = v7760;

    // 0x1817821b0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcafa48dc1c6b9d68;

    // 0x1817821b7: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee60 = v7790;

    // 0x1817821c5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcafa48dc1c6b9d67;

    // 0x181782201: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fedcf = t579;
    *(uint8_t*)0x7fff001fedce = t580;
    *(uint8_t*)0x7fff001fedcd = t581;
    *(uint8_t*)0x7fff001fedcc = t582;
    *(uint8_t*)0x7fff001fedcb = t583;
    *(uint8_t*)0x7fff001fedca = t584;
    *(uint8_t*)0x7fff001fedc9 = t585;
    *(uint64_t*)0x7fff001fedc8 = v7878;

    // 0x18178220d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fedc0 = v7891;

    // 0x181782219: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed8f = t586;
    *(uint8_t*)0x7fff001fed8e = t587;
    *(uint8_t*)0x7fff001fed8d = t588;
    *(uint8_t*)0x7fff001fed8c = t589;
    *(uint8_t*)0x7fff001fed8b = t590;
    *(uint8_t*)0x7fff001fed8a = t591;
    *(uint8_t*)0x7fff001fed89 = t592;
    *(uint64_t*)0x7fff001fed88 = v7904;

    // 0x181782225: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v7917;

    // 0x181782231: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001feda7 = t593;
    *(uint8_t*)0x7fff001feda6 = t594;
    *(uint8_t*)0x7fff001feda5 = t595;
    *(uint8_t*)0x7fff001feda4 = t596;
    *(uint8_t*)0x7fff001feda3 = t597;
    *(uint8_t*)0x7fff001feda2 = t598;
    *(uint8_t*)0x7fff001feda1 = t599;
    *(uint64_t*)0x7fff001feda0 = v7930;

    // 0x181782240: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fecc7 = t600;
    *(uint8_t*)0x7fff001fecc6 = t601;
    *(uint8_t*)0x7fff001fecc5 = t602;
    *(uint8_t*)0x7fff001fecc4 = t603;
    *(uint8_t*)0x7fff001fecc3 = t604;
    *(uint8_t*)0x7fff001fecc2 = t605;
    *(uint8_t*)0x7fff001fecc1 = t606;
    *(uint64_t*)0x7fff001fecc0 = v7943;

    // 0x18178224f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fedaf = t607;
    *(uint8_t*)0x7fff001fedae = t608;
    *(uint8_t*)0x7fff001fedad = t609;
    *(uint8_t*)0x7fff001fedac = t610;
    *(uint8_t*)0x7fff001fedab = t611;
    *(uint8_t*)0x7fff001fedaa = t612;
    *(uint8_t*)0x7fff001feda9 = t613;
    *(uint64_t*)0x7fff001feda8 = v7956;

    // 0x181782266: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec9f = t614;
    *(uint8_t*)0x7fff001fec9e = t615;
    *(uint8_t*)0x7fff001fec9d = t616;
    *(uint8_t*)0x7fff001fec9c = t617;
    *(uint8_t*)0x7fff001fec9b = t618;
    *(uint8_t*)0x7fff001fec9a = t619;
    *(uint8_t*)0x7fff001fec99 = t620;
    *(uint64_t*)0x7fff001fec98 = v7971;

    // 0x181782275: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed57 = t621;
    *(uint8_t*)0x7fff001fed56 = t622;
    *(uint8_t*)0x7fff001fed55 = t623;
    *(uint8_t*)0x7fff001fed54 = t624;
    *(uint8_t*)0x7fff001fed53 = t625;
    *(uint8_t*)0x7fff001fed52 = t626;
    *(uint8_t*)0x7fff001fed51 = t627;
    *(uint64_t*)0x7fff001fed50 = v7984;

    // 0x181782284: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v7997;

    // 0x181782293: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fed2f = t628;
    *(uint8_t*)0x7fff001fed2e = t629;
    *(uint8_t*)0x7fff001fed2d = t630;
    *(uint8_t*)0x7fff001fed2c = t631;
    *(uint8_t*)0x7fff001fed2b = t632;
    *(uint8_t*)0x7fff001fed2a = t633;
    *(uint8_t*)0x7fff001fed29 = t634;
    *(uint64_t*)0x7fff001fed28 = v8010;

    // 0x1817822a2: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec97 = t635;
    *(uint8_t*)0x7fff001fec96 = t636;
    *(uint8_t*)0x7fff001fec95 = t637;
    *(uint8_t*)0x7fff001fec94 = t638;
    *(uint8_t*)0x7fff001fec93 = t639;
    *(uint8_t*)0x7fff001fec92 = t640;
    *(uint8_t*)0x7fff001fec91 = t641;
    *(uint64_t*)0x7fff001fec90 = v8023;

    // 0x1817822b1: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8036;

    // 0x1817822c0: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fec8f = t642;
    *(uint8_t*)0x7fff001fec8e = t643;
    *(uint8_t*)0x7fff001fec8d = t644;
    *(uint8_t*)0x7fff001fec8c = t645;
    *(uint8_t*)0x7fff001fec8b = t646;
    *(uint8_t*)0x7fff001fec8a = t647;
    *(uint8_t*)0x7fff001fec89 = t648;
    *(uint64_t*)0x7fff001fec88 = v8049;

    // 0x1817822d1: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fee47 = t607;
    *(uint8_t*)0x7fff001fee46 = t608;
    *(uint8_t*)0x7fff001fee45 = t609;
    *(uint8_t*)0x7fff001fee44 = t610;
    *(uint8_t*)0x7fff001fee43 = t611;
    *(uint8_t*)0x7fff001fee42 = t612;
    *(uint8_t*)0x7fff001fee41 = t613;
    *(uint64_t*)0x7fff001fee40 = v7956;

    // 0x181782309: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fee47 = t649;
    *(uint8_t*)0x7fff001fee46 = t650;
    *(uint8_t*)0x7fff001fee45 = t651;
    *(uint8_t*)0x7fff001fee44 = t652;
    *(uint8_t*)0x7fff001fee43 = t653;
    *(uint8_t*)0x7fff001fee42 = t654;
    *(uint8_t*)0x7fff001fee41 = t655;
    *(uint64_t*)0x7fff001fee40 = v7969;

    // 0x18178230d: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fecbf = t649;
    *(uint8_t*)0x7fff001fecbe = t650;
    *(uint8_t*)0x7fff001fecbd = t651;
    *(uint8_t*)0x7fff001fecbc = t652;
    *(uint8_t*)0x7fff001fecbb = t653;
    *(uint8_t*)0x7fff001fecba = t654;
    *(uint8_t*)0x7fff001fecb9 = t655;
    *(uint64_t*)0x7fff001fecb8 = v7969;

    // 0x181782348: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fee47 = t635;
    *(uint8_t*)0x7fff001fee46 = t636;
    *(uint8_t*)0x7fff001fee45 = t637;
    *(uint8_t*)0x7fff001fee44 = t638;
    *(uint8_t*)0x7fff001fee43 = t639;
    *(uint8_t*)0x7fff001fee42 = t640;
    *(uint8_t*)0x7fff001fee41 = t641;
    *(uint64_t*)0x7fff001fee40 = v8023;

    // 0x181782380: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fee40 = v7997;

    // 0x1817823b8: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fee47 = t628;
    *(uint8_t*)0x7fff001fee46 = t629;
    *(uint8_t*)0x7fff001fee45 = t630;
    *(uint8_t*)0x7fff001fee44 = t631;
    *(uint8_t*)0x7fff001fee43 = t632;
    *(uint8_t*)0x7fff001fee42 = t633;
    *(uint8_t*)0x7fff001fee41 = t634;
    *(uint64_t*)0x7fff001fee40 = v8010;

    // 0x1817823f0: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fee47 = t579;
    *(uint8_t*)0x7fff001fee46 = t580;
    *(uint8_t*)0x7fff001fee45 = t581;
    *(uint8_t*)0x7fff001fee44 = t582;
    *(uint8_t*)0x7fff001fee43 = t583;
    *(uint8_t*)0x7fff001fee42 = t584;
    *(uint8_t*)0x7fff001fee41 = t585;
    *(uint64_t*)0x7fff001fee40 = v7878;

    // 0x181782404: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fee10 = v7828;

    // 0x18178241c: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed90 = v7856;

    // 0x181782433: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fee47 = t642;
    *(uint8_t*)0x7fff001fee46 = t643;
    *(uint8_t*)0x7fff001fee45 = t644;
    *(uint8_t*)0x7fff001fee44 = t645;
    *(uint8_t*)0x7fff001fee43 = t646;
    *(uint8_t*)0x7fff001fee42 = t647;
    *(uint8_t*)0x7fff001fee41 = t648;
    *(uint64_t*)0x7fff001fee40 = v8049;

    // 0x18178246f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fee47 = t656;
    *(uint8_t*)0x7fff001fee46 = t657;
    *(uint8_t*)0x7fff001fee45 = t658;
    *(uint8_t*)0x7fff001fee44 = t659;
    *(uint8_t*)0x7fff001fee43 = t660;
    *(uint8_t*)0x7fff001fee42 = t661;
    *(uint8_t*)0x7fff001fee41 = t662;
    *(uint64_t*)0x7fff001fee40 = v8529;

    // 0x181782480: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee68 = v8544;

    // 0x18178248e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001fedf0 = v8566;

    // 0x1817824c3: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v7700;

    // 0x1817824de: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fee00 = v8654;

    // 0x1817824e2: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x90;

    // 0x181782500: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee70 = v8708;

    // 0x18178252f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4d558be5a63ea1c0;

    // 0x181782545: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee5f = 0x1a;
    *(uint8_t*)0x7fff001fee5e = 0xea;
    *(uint8_t*)0x7fff001fee5d = 0xbc;
    *(uint8_t*)0x7fff001fee5c = 0x9a;
    *(uint8_t*)0x7fff001fee5b = 0x5;
    *(uint8_t*)0x7fff001fee5a = 0xb9;
    *(uint8_t*)0x7fff001fee59 = 0x32;
    *(uint64_t*)0x7fff001fee58 = v7702;

    // 0x18178259f: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fede8 = v8900;

    // 0x1817825b0: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fee48 = v8797;

    // 0x1817825c3: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fee20 = v8950;

    // 0x1817825d4: cmp r9, r11
    *(bytes<0>*)<sym> = 0x78;

    // 0x1817825da: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x3f;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v8680;

    // 0x181782624: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fed37 = 0x2c;
    *(uint8_t*)0x7fff001fed36 = 0xc6;
    *(uint8_t*)0x7fff001fed35 = 0x51;
    *(uint8_t*)0x7fff001fed34 = 0x8f;
    *(uint8_t*)0x7fff001fed33 = 0x1a;
    *(uint8_t*)0x7fff001fed32 = 0x60;
    *(uint8_t*)0x7fff001fed31 = 0xcb;
    *(uint64_t*)0x7fff001fed30 = v9075;

    // 0x181782666: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fecaf = 0xa6;
    *(uint8_t*)0x7fff001fecae = 0x9d;
    *(uint8_t*)0x7fff001fecad = 0xeb;
    *(uint8_t*)0x7fff001fecac = 0x9e;
    *(uint8_t*)0x7fff001fecab = 0x61;
    *(uint8_t*)0x7fff001fecaa = 0xb5;
    *(uint8_t*)0x7fff001feca9 = 0xa6;
    *(uint64_t*)0x7fff001feca8 = v9152;

    // 0x181782675: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee50 = v9173;

    // 0x18178269c: cmp rax, r13
    *(bytes<0>*)<sym> = 0x70;

    // 0x1817826ad: mov qword ptr [rdi + rdx], r10
    *(uint64_t*)0x7fff001fee40 = v8853;

    // 0x1817826b8: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xf0;
    *(uint64_t*)0x7fff001feca0 = v9267;

    // 0x1817826e8: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed98 = v9339;

    // 0x181782709: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fee30 = 0x37000;

    // 0x18178271e: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee68 = v9397;

    // 0x181782729: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fee28 = 0x169e44;

    // 0x18178272c: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x80;

    // 0x181782752: mov dword ptr [rbp - 0x48], r9d
    *(uint32_t*)0x7fff001fee38 = 0x7c324;

    // 0x18178275c: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18178276b: mov qword ptr [r11 + rdi], r14
    *(uint64_t*)0x7fff001fee40 = v9125;

    // 0x181782798: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18178281d: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001fedf8 = v9728;

    // 0x181782836: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x37000;

    // 0x18178284f: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x169e44;

    // 0x181782872: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x17df64;

    // 0x18178289f: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v7582;

    // 0x1817828af: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x37000;

    // 0x1817828c7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x169e44;

    // 0x1817828e0: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x17df64;

    // 0x1817828ee: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee50 = v9579;

    // 0x18178290b: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fedef = 0x9f;
    *(uint8_t*)0x7fff001fedee = 0xc;
    *(uint8_t*)0x7fff001feded = 0x92;
    *(uint8_t*)0x7fff001fedec = 0xd3;
    *(uint8_t*)0x7fff001fedeb = 0xc8;
    *(uint8_t*)0x7fff001fedea = 0x83;
    *(uint8_t*)0x7fff001fede9 = 0x70;
    *(uint64_t*)0x7fff001fede8 = v9395;

    // 0x181782921: cmp r8d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x98;

    // 0x18178293f: cmp edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181782956: cmp dword ptr [rbp - 0x48], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181782996: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3f001ff000;

    // 0x1817829cb: cmp edi, edx
    *(bytes<0>*)<sym> = 0x37000;

    // 0x1817829e0: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x169e44;

    // 0x1817829ee: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fee08 = v9513;

    // 0x181782a0b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x17df64;

    // 0x181782a61: cmp rax, r9
    *(bytes<0>*)<sym> = t663;

    // 0x181782a64: adc ecx, 0
    *(bytes<0>*)<sym> = t664;

    // 0x181782a75: mov qword ptr [rsi + rdi], r14
    *(uint64_t*)0x7fff001fee40 = v10592;

    // 0x181782aa0: cmp rcx, qword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = 0x80;

    // 0x181782aec: cmp r14d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0xa8;

    // 0x181782b03: cmp eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181782b25: cmp dword ptr [rbp - 0x48], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181782b30: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fecd7 = 0x26;
    *(uint8_t*)0x7fff001fecd6 = 0x9a;
    *(uint8_t*)0x7fff001fecd5 = 0x8a;
    *(uint8_t*)0x7fff001fecd4 = 0x20;
    *(uint8_t*)0x7fff001fecd3 = 0x66;
    *(uint8_t*)0x7fff001fecd2 = 0x66;
    *(uint8_t*)0x7fff001fecd1 = 0x34;
    *(uint64_t*)0x7fff001fecd0 = v10849;

    // 0x181782b3b: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fecb7 = 0x26;
    *(uint8_t*)0x7fff001fecb6 = 0x9a;
    *(uint8_t*)0x7fff001fecb5 = 0x8a;
    *(uint8_t*)0x7fff001fecb4 = 0x20;
    *(uint8_t*)0x7fff001fecb3 = 0x66;
    *(uint8_t*)0x7fff001fecb2 = 0x66;
    *(uint8_t*)0x7fff001fecb1 = 0x34;
    *(uint64_t*)0x7fff001fecb0 = v10862;

    // 0x181782b46: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001fedf0 = v10875;

    // 0x181782b58: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fed4f = 0x26;
    *(uint8_t*)0x7fff001fed4e = 0x9a;
    *(uint8_t*)0x7fff001fed4d = 0x8a;
    *(uint8_t*)0x7fff001fed4c = 0x20;
    *(uint8_t*)0x7fff001fed4b = 0x66;
    *(uint8_t*)0x7fff001fed4a = 0x66;
    *(uint8_t*)0x7fff001fed49 = 0x34;
    *(uint64_t*)0x7fff001fed48 = v10892;

    // 0x181782bad: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fee10 = v10985;

    // 0x181782bc5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x17;
    *(uint8_t*)0x7fff001fed96 = 0x25;
    *(uint8_t*)0x7fff001fed95 = 0xec;
    *(uint8_t*)0x7fff001fed94 = 0xe0;
    *(uint8_t*)0x7fff001fed93 = 0x61;
    *(uint8_t*)0x7fff001fed92 = 0xba;
    *(uint8_t*)0x7fff001fed91 = 0x18;
    *(uint64_t*)0x7fff001fed90 = v11010;

    // 0x181782bee: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fecdf = 0x26;
    *(uint8_t*)0x7fff001fecde = 0x9a;
    *(uint8_t*)0x7fff001fecdd = 0x8a;
    *(uint8_t*)0x7fff001fecdc = 0x20;
    *(uint8_t*)0x7fff001fecdb = 0x66;
    *(uint8_t*)0x7fff001fecda = 0x66;
    *(uint8_t*)0x7fff001fecd9 = 0x34;
    *(uint64_t*)0x7fff001fecd8 = v10952;

    // 0x181782c69: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xfffffff86ce0375a;

    // 0x181782c85: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xffffffffdf6ffbee;

    // 0x181782c8f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x52ce03a9;

    // 0x181782ca3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed9f = 0x72;
    *(uint8_t*)0x7fff001fed9e = 0x66;
    *(uint8_t*)0x7fff001fed9d = 0x5d;
    *(uint8_t*)0x7fff001fed9c = 0xf2;
    *(uint8_t*)0x7fff001fed9b = 0x6f;
    *(uint8_t*)0x7fff001fed9a = 0x96;
    *(uint8_t*)0x7fff001fed99 = 0x79;
    *(uint64_t*)0x7fff001fed98 = v11307;

    // 0x181782cce: cmp r9, r15
    *(bytes<0>*)<sym> = t665;

    // 0x181782cd1: mov eax, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x181782cd4: adc eax, 0
    *(bytes<0>*)<sym> = t667;

    // 0x181782d28: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fedb8 = v11467;

    // 0x181782d3d: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x32557f;

    // 0x181782d70: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedff = t668;
    *(uint8_t*)0x7fff001fedfe = t669;
    *(uint8_t*)0x7fff001fedfd = t670;
    *(uint8_t*)0x7fff001fedfc = t671;
    *(uint8_t*)0x7fff001fedfb = t672;
    *(uint8_t*)0x7fff001fedfa = t673;
    *(uint8_t*)0x7fff001fedf9 = t674;
    *(uint64_t*)0x7fff001fedf8 = v11579;

    // 0x181782d92: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x37000;

    // 0x181782dad: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x169e44;

    // 0x181782dd4: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x17df64;

    // 0x181782e18: cmp rax, r15
    *(bytes<0>*)<sym> = t675;

    // 0x181782e1b: adc r8d, 0
    *(bytes<0>*)<sym> = t676;

    // 0x181782e81: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x181782ec6: cmp r8d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0xb8;

    // 0x181782ee3: cmp r9d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181782f08: cmp dword ptr [rbp - 0x48], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181782f40: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fedb0 = v12175;

    // 0x181782f5c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xff001ff000;

    // 0x181782fc8: cmp rax, qword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x3458ef;

    // 0x181783004: cmp r12d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0xc0;

    // 0x181783021: cmp r9d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181783044: cmp dword ptr [rbp - 0x48], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181783059: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001fee47 = 0x72;
    *(uint8_t*)0x7fff001fee46 = 0x66;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0xf2;
    *(uint8_t*)0x7fff001fee43 = 0x6f;
    *(uint8_t*)0x7fff001fee42 = 0x96;
    *(uint8_t*)0x7fff001fee41 = 0x79;
    *(uint64_t*)0x7fff001fee40 = v12518;

    // 0x181783068: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12535;

    // 0x181783070: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v12548;

    // 0x1817830ab: cmp rax, 0x78
    *(bytes<0>*)<sym> = 0xff001ff000;

    // 0x1817830f3: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed68 = v12712;

    // 0x181783108: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed60 = v12745;

    // 0x18178312f: cmp rdx, rcx
    *(bytes<0>*)<sym> = v12769;

    // 0x181783139: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181783243: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee68 = v13120;

    // 0x181783258: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fece7 = t677;
    *(uint8_t*)0x7fff001fece6 = t678;
    *(uint8_t*)0x7fff001fece5 = t679;
    *(uint8_t*)0x7fff001fece4 = t680;
    *(uint8_t*)0x7fff001fece3 = t681;
    *(uint8_t*)0x7fff001fece2 = t682;
    *(uint8_t*)0x7fff001fece1 = t683;
    *(uint64_t*)0x7fff001fece0 = v13141;

    // 0x1817832b3: cmp r14, rax
    *(bytes<0>*)<sym> = t684;

    // 0x1817832be: and eax, edx
    *(bytes<0>*)<sym> = t685;

    // 0x1817832c3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee3f = t686;
    *(uint8_t*)0x7fff001fee3e = t687;
    *(uint8_t*)0x7fff001fee3d = t688;
    *(uint8_t*)0x7fff001fee3c = t689;
    *(uint8_t*)0x7fff001fee3b = t690;
    *(uint8_t*)0x7fff001fee3a = t691;
    *(uint8_t*)0x7fff001fee39 = t692;
    *(uint64_t*)0x7fff001fee38 = v13268;

    // 0x181783332: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecff = 0xa5;
    *(uint8_t*)0x7fff001fecfe = 0xa8;
    *(uint8_t*)0x7fff001fecfd = 0x22;
    *(uint8_t*)0x7fff001fecfc = 0x34;
    *(uint8_t*)0x7fff001fecfb = 0xce;
    *(uint8_t*)0x7fff001fecfa = 0x27;
    *(uint8_t*)0x7fff001fecf9 = 0x78;
    *(uint64_t*)0x7fff001fecf8 = v13399;

    // 0x181783378: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x28;
    *(uint8_t*)0x7fff001fecf6 = 0xae;
    *(uint8_t*)0x7fff001fecf5 = 0x78;
    *(uint8_t*)0x7fff001fecf4 = 0x2f;
    *(uint8_t*)0x7fff001fecf3 = 0x64;
    *(uint8_t*)0x7fff001fecf2 = 0xa8;
    *(uint8_t*)0x7fff001fecf1 = 0x33;
    *(uint64_t*)0x7fff001fecf0 = v13479;

    // 0x181783383: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed7f = t693;
    *(uint8_t*)0x7fff001fed7e = t694;
    *(uint8_t*)0x7fff001fed7d = t695;
    *(uint8_t*)0x7fff001fed7c = t696;
    *(uint8_t*)0x7fff001fed7b = t697;
    *(uint8_t*)0x7fff001fed7a = t698;
    *(uint8_t*)0x7fff001fed79 = t699;
    *(uint64_t*)0x7fff001fed78 = v13499;

    // 0x18178339f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13531;

    // 0x1817833d3: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13330;

    // 0x18178340e: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fed07 = 0xb7;
    *(uint8_t*)0x7fff001fed06 = 0xb5;
    *(uint8_t*)0x7fff001fed05 = 0x4a;
    *(uint8_t*)0x7fff001fed04 = 0x4c;
    *(uint8_t*)0x7fff001fed03 = 0x6f;
    *(uint8_t*)0x7fff001fed02 = 0xa7;
    *(uint8_t*)0x7fff001fed01 = 0x3;
    *(uint64_t*)0x7fff001fed00 = v13664;

    // 0x181783422: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13688;

    // 0x181783458: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fecef = 0xd6;
    *(uint8_t*)0x7fff001fecee = 0x4c;
    *(uint8_t*)0x7fff001feced = 0xbd;
    *(uint8_t*)0x7fff001fecec = 0x36;
    *(uint8_t*)0x7fff001feceb = 0x73;
    *(uint8_t*)0x7fff001fecea = 0x6;
    *(uint8_t*)0x7fff001fece9 = 0x34;
    *(uint64_t*)0x7fff001fece8 = v13757;

    // 0x18178347c: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fee20 = v13807;

    // 0x1817834a2: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed80 = v13571;

    // 0x181783592: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14135;

    // 0x1817835b8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v14181;

    // 0x181783604: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001ff07f = 0x6f;
    *(uint8_t*)0x7fff001ff07e = 0x97;
    *(uint8_t*)0x7fff001ff07d = 0x8a;
    *(uint8_t*)0x7fff001ff07c = 0xbc;
    *(uint8_t*)0x7fff001ff07b = 0x76;
    *(uint8_t*)0x7fff001ff07a = 0xdc;
    *(uint8_t*)0x7fff001ff079 = 0x60;
    *(uint64_t*)0x7fff001ff078 = v12857;

    // 0x18178360a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v14273;

    // 0x181783618: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed67 = 0x5d;
    *(uint8_t*)0x7fff001fed66 = 0x5b;
    *(uint8_t*)0x7fff001fed65 = 0xb8;
    *(uint8_t*)0x7fff001fed64 = 0xd1;
    *(uint8_t*)0x7fff001fed63 = 0x5c;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x5d;
    *(uint64_t*)0x7fff001fed60 = v14302;

    // 0x181783714: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14596;

    // 0x181783765: cmp r13, rcx
    *(bytes<0>*)<sym> = t700;

    // 0x1817837a8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed6f = t701;
    *(uint8_t*)0x7fff001fed6e = t702;
    *(uint8_t*)0x7fff001fed6d = t703;
    *(uint8_t*)0x7fff001fed6c = t704;
    *(uint8_t*)0x7fff001fed6b = t705;
    *(uint8_t*)0x7fff001fed6a = t706;
    *(uint8_t*)0x7fff001fed69 = t707;
    *(uint64_t*)0x7fff001fed68 = v14765;

    // 0x181783803: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v14712;

    // 0x18178381b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee6f = t708;
    *(uint8_t*)0x7fff001fee6e = t709;
    *(uint8_t*)0x7fff001fee6d = t710;
    *(uint8_t*)0x7fff001fee6c = t711;
    *(uint8_t*)0x7fff001fee6b = t712;
    *(uint8_t*)0x7fff001fee6a = t713;
    *(uint8_t*)0x7fff001fee69 = t714;
    *(uint64_t*)0x7fff001fee68 = v14946;

    // 0x181783826: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v14965;

    // 0x181783853: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v15008;

    // 0x18178386b: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15041;

    // 0x181783889: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fedf7 = t715;
    *(uint8_t*)0x7fff001fedf6 = t716;
    *(uint8_t*)0x7fff001fedf5 = t717;
    *(uint8_t*)0x7fff001fedf4 = t718;
    *(uint8_t*)0x7fff001fedf3 = t719;
    *(uint8_t*)0x7fff001fedf2 = t720;
    *(uint8_t*)0x7fff001fedf1 = t721;
    *(uint64_t*)0x7fff001fedf0 = v15089;

    // 0x1817838f7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x181783900: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xeabba68be2;

    // 0x181783905: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181783920: mov edx, r14d
    *(bytes<0>*)<sym> = t722;

    // 0x181783923: and edx, 0xfb754e52
    *(bytes<0>*)<sym> = t723;

    // 0x181783958: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fedcf = t724;
    *(uint8_t*)0x7fff001fedce = t725;
    *(uint8_t*)0x7fff001fedcd = t726;
    *(uint8_t*)0x7fff001fedcc = t727;
    *(uint8_t*)0x7fff001fedcb = t690;
    *(uint8_t*)0x7fff001fedca = t691;
    *(uint8_t*)0x7fff001fedc9 = t692;
    *(uint64_t*)0x7fff001fedc8 = v15377;

    // 0x181783968: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed7f = 0x87;
    *(uint8_t*)0x7fff001fed7e = 0x44;
    *(uint8_t*)0x7fff001fed7d = 0x25;
    *(uint8_t*)0x7fff001fed7c = 0x15;
    *(uint8_t*)0x7fff001fed7b = 0x44;
    *(uint8_t*)0x7fff001fed7a = 0x59;
    *(uint8_t*)0x7fff001fed79 = 0x70;
    *(uint64_t*)0x7fff001fed78 = v15397;

    // 0x18178397c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed87 = 0x78;
    *(uint8_t*)0x7fff001fed86 = 0xbb;
    *(uint8_t*)0x7fff001fed85 = 0xda;
    *(uint8_t*)0x7fff001fed84 = 0xea;
    *(uint8_t*)0x7fff001fed83 = 0xbb;
    *(uint8_t*)0x7fff001fed82 = 0xa6;
    *(uint8_t*)0x7fff001fed81 = 0x8f;
    *(uint64_t*)0x7fff001fed80 = v15395;

    // 0x181783998: and r8d, 0xd2560d2
    *(bytes<0>*)<sym> = t728;

    // 0x1817839a1: cmp rcx, rsi
    *(bytes<0>*)<sym> = t729;

    // 0x1817839a7: or ebx, r8d
    *(bytes<0>*)<sym> = t730;

    // 0x1817839aa: cmp rsi, rdi
    *(bytes<0>*)<sym> = t731;

    // 0x1817839ad: adc eax, 0
    *(bytes<0>*)<sym> = t732;

    // 0x1817839b0: sub eax, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x1817839b2: add eax, 0xe92b069
    *(bytes<0>*)<sym> = t734;

    // 0x1817839be: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed77 = t735;
    *(uint8_t*)0x7fff001fed76 = t736;
    *(uint8_t*)0x7fff001fed75 = t737;
    *(uint8_t*)0x7fff001fed74 = t738;
    *(uint8_t*)0x7fff001fed73 = t739;
    *(uint8_t*)0x7fff001fed72 = t740;
    *(uint8_t*)0x7fff001fed71 = t741;
    *(uint64_t*)0x7fff001fed70 = v15540;

    // 0x181783a24: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed8f = t742;
    *(uint8_t*)0x7fff001fed8e = t743;
    *(uint8_t*)0x7fff001fed8d = t744;
    *(uint8_t*)0x7fff001fed8c = t745;
    *(uint8_t*)0x7fff001fed8b = t746;
    *(uint8_t*)0x7fff001fed8a = t747;
    *(uint8_t*)0x7fff001fed89 = t748;
    *(uint64_t*)0x7fff001fed88 = v15697;

    // 0x181783a74: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15783;

    // 0x181783a9c: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fed17 = t749;
    *(uint8_t*)0x7fff001fed16 = t750;
    *(uint8_t*)0x7fff001fed15 = t751;
    *(uint8_t*)0x7fff001fed14 = t752;
    *(uint8_t*)0x7fff001fed13 = t753;
    *(uint8_t*)0x7fff001fed12 = t754;
    *(uint8_t*)0x7fff001fed11 = t755;
    *(uint64_t*)0x7fff001fed10 = v15850;

    // 0x181783ac0: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xff001ff000;

    // 0x181783b72: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fedaf = t756;
    *(uint8_t*)0x7fff001fedae = t757;
    *(uint8_t*)0x7fff001fedad = t758;
    *(uint8_t*)0x7fff001fedac = t759;
    *(uint8_t*)0x7fff001fedab = t760;
    *(uint8_t*)0x7fff001fedaa = t761;
    *(uint8_t*)0x7fff001feda9 = t762;
    *(uint64_t*)0x7fff001feda8 = v16139;

    // 0x181783b86: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v16169;

    // 0x181783bb7: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed5f = t763;
    *(uint8_t*)0x7fff001fed5e = t764;
    *(uint8_t*)0x7fff001fed5d = t765;
    *(uint8_t*)0x7fff001fed5c = t766;
    *(uint8_t*)0x7fff001fed5b = t767;
    *(uint8_t*)0x7fff001fed5a = t768;
    *(uint8_t*)0x7fff001fed59 = t769;
    *(uint64_t*)0x7fff001fed58 = v16227;

    // 0x181783bcf: cmp rax, 0x58
    *(bytes<0>*)<sym> = 0xff001ff000;

    // 0x181783c0b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fedb7 = t770;
    *(uint8_t*)0x7fff001fedb6 = t771;
    *(uint8_t*)0x7fff001fedb5 = t772;
    *(uint8_t*)0x7fff001fedb4 = t773;
    *(uint8_t*)0x7fff001fedb3 = t690;
    *(uint8_t*)0x7fff001fedb2 = t691;
    *(uint8_t*)0x7fff001fedb1 = t692;
    *(uint64_t*)0x7fff001fedb0 = v16312;

    // 0x181783c38: cmp rsi, qword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = 0x40;

    // 0x181783ccd: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16562;

    // 0x181783d26: cmp r9, r14
    *(bytes<0>*)<sym> = 0xffffff162f87bd41;

    // 0x181783d65: cmp qword ptr [rbp - 0x80], rbx
    *(bytes<0>*)<sym> = v16562;

    // 0x181783d6d: cmp rax, rbx
    *(bytes<0>*)<sym> = v16651;

    // 0x181783d87: cmp r15, r13
    *(bytes<0>*)<sym> = 0xffffffff5f6ffaae;

    // 0x181783da0: cmp r13, r14
    *(bytes<0>*)<sym> = 0x1052ce03a9;

    // 0x181783dae: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee9f = t774;
    *(uint8_t*)0x7fff001fee9e = t775;
    *(uint8_t*)0x7fff001fee9d = t776;
    *(uint8_t*)0x7fff001fee9c = t777;
    *(uint8_t*)0x7fff001fee9b = t778;
    *(uint8_t*)0x7fff001fee9a = t779;
    *(uint8_t*)0x7fff001fee99 = t780;
    *(uint64_t*)0x7fff001fee98 = v16873;

    // 0x181783db8: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001feea7 = t781;
    *(uint8_t*)0x7fff001feea6 = t782;
    *(uint8_t*)0x7fff001feea5 = t783;
    *(uint8_t*)0x7fff001feea4 = t784;
    *(uint8_t*)0x7fff001feea3 = t785;
    *(uint8_t*)0x7fff001feea2 = t786;
    *(uint8_t*)0x7fff001feea1 = t787;
    *(uint64_t*)0x7fff001feea0 = v16886;

    // 0x181783dc3: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001feed7 = t788;
    *(uint8_t*)0x7fff001feed6 = t789;
    *(uint8_t*)0x7fff001feed5 = t790;
    *(uint8_t*)0x7fff001feed4 = t791;
    *(uint8_t*)0x7fff001feed3 = t792;
    *(uint8_t*)0x7fff001feed2 = t793;
    *(uint8_t*)0x7fff001feed1 = t794;
    *(uint64_t*)0x7fff001feed0 = v16899;

    // 0x181783dce: mov qword ptr [rax + 0x78], rdi
    *(uint8_t*)0x7fff001fef17 = t795;
    *(uint8_t*)0x7fff001fef16 = t796;
    *(uint8_t*)0x7fff001fef15 = t797;
    *(uint8_t*)0x7fff001fef14 = t798;
    *(uint8_t*)0x7fff001fef13 = t799;
    *(uint8_t*)0x7fff001fef12 = t800;
    *(uint8_t*)0x7fff001fef11 = t801;
    *(uint64_t*)0x7fff001fef10 = v16912;

    // 0x181783dd2: mov qword ptr [rax + 0x80], r11
    *(uint8_t*)0x7fff001fef1f = t802;
    *(uint8_t*)0x7fff001fef1e = t803;
    *(uint8_t*)0x7fff001fef1d = t804;
    *(uint8_t*)0x7fff001fef1c = t805;
    *(uint8_t*)0x7fff001fef1b = t806;
    *(uint8_t*)0x7fff001fef1a = t807;
    *(uint8_t*)0x7fff001fef19 = t808;
    *(uint64_t*)0x7fff001fef18 = v16040;

    // 0x181783de0: mov qword ptr [rax + 0xa0], rdi
    *(uint8_t*)0x7fff001fef3f = t809;
    *(uint8_t*)0x7fff001fef3e = t810;
    *(uint8_t*)0x7fff001fef3d = t811;
    *(uint8_t*)0x7fff001fef3c = t812;
    *(uint8_t*)0x7fff001fef3b = t813;
    *(uint8_t*)0x7fff001fef3a = t814;
    *(uint8_t*)0x7fff001fef39 = t815;
    *(uint64_t*)0x7fff001fef38 = v16936;

    // 0x181783dee: mov qword ptr [rax + 0xb8], rdi
    *(uint8_t*)0x7fff001fef57 = t816;
    *(uint8_t*)0x7fff001fef56 = t817;
    *(uint8_t*)0x7fff001fef55 = t818;
    *(uint8_t*)0x7fff001fef54 = t819;
    *(uint8_t*)0x7fff001fef53 = t820;
    *(uint8_t*)0x7fff001fef52 = t821;
    *(uint8_t*)0x7fff001fef51 = t822;
    *(uint64_t*)0x7fff001fef50 = v16949;

    // 0x181783df8: mov qword ptr [rax + 0xc0], rcx
    *(uint8_t*)0x7fff001fef5f = t823;
    *(uint8_t*)0x7fff001fef5e = t824;
    *(uint8_t*)0x7fff001fef5d = t825;
    *(uint8_t*)0x7fff001fef5c = t826;
    *(uint8_t*)0x7fff001fef5b = t827;
    *(uint8_t*)0x7fff001fef5a = t828;
    *(uint8_t*)0x7fff001fef59 = t829;
    *(uint64_t*)0x7fff001fef58 = v16501;

    // 0x181783e46: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef67 = t830;
    *(uint8_t*)0x7fff001fef66 = t831;
    *(uint8_t*)0x7fff001fef65 = t832;
    *(uint8_t*)0x7fff001fef64 = t833;
    *(uint8_t*)0x7fff001fef63 = t834;
    *(uint8_t*)0x7fff001fef62 = t835;
    *(uint8_t*)0x7fff001fef61 = t836;
    *(uint64_t*)0x7fff001fef60 = v17068;

    // 0x181783e6d: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef8f = t837;
    *(uint8_t*)0x7fff001fef8e = t838;
    *(uint8_t*)0x7fff001fef8d = t839;
    *(uint8_t*)0x7fff001fef8c = t840;
    *(uint8_t*)0x7fff001fef8b = t841;
    *(uint8_t*)0x7fff001fef8a = t842;
    *(uint8_t*)0x7fff001fef89 = t843;
    *(uint64_t*)0x7fff001fef88 = v17105;

    // 0x181783eeb: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef97 = t844;
    *(uint8_t*)0x7fff001fef96 = t845;
    *(uint8_t*)0x7fff001fef95 = t846;
    *(uint8_t*)0x7fff001fef94 = t847;
    *(uint8_t*)0x7fff001fef93 = t848;
    *(uint8_t*)0x7fff001fef92 = t849;
    *(uint8_t*)0x7fff001fef91 = t850;
    *(uint64_t*)0x7fff001fef90 = v17274;

    // 0x181783f23: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fefbf = t851;
    *(uint8_t*)0x7fff001fefbe = t852;
    *(uint8_t*)0x7fff001fefbd = t853;
    *(uint8_t*)0x7fff001fefbc = t854;
    *(uint8_t*)0x7fff001fefbb = t855;
    *(uint8_t*)0x7fff001fefba = t856;
    *(uint8_t*)0x7fff001fefb9 = t857;
    *(uint64_t*)0x7fff001fefb8 = v17339;

    // 0x181783fe2: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fefd7 = t858;
    *(uint8_t*)0x7fff001fefd6 = t859;
    *(uint8_t*)0x7fff001fefd5 = t860;
    *(uint8_t*)0x7fff001fefd4 = t861;
    *(uint8_t*)0x7fff001fefd3 = t862;
    *(uint8_t*)0x7fff001fefd2 = t863;
    *(uint8_t*)0x7fff001fefd1 = t864;
    *(uint64_t*)0x7fff001fefd0 = v17579;

    // 0x181784043: mov ecx, r9d
    *(bytes<0>*)<sym> = t865;

    // 0x18178408c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee77 = t866;
    *(uint8_t*)0x7fff001fee76 = t867;
    *(uint8_t*)0x7fff001fee75 = t868;
    *(uint8_t*)0x7fff001fee74 = t869;
    *(uint8_t*)0x7fff001fee73 = t870;
    *(uint8_t*)0x7fff001fee72 = t871;
    *(uint8_t*)0x7fff001fee71 = t872;
    *(uint64_t*)0x7fff001fee70 = v17752;

    // 0x181784121: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001ff00f = t873;
    *(uint8_t*)0x7fff001ff00e = t874;
    *(uint8_t*)0x7fff001ff00d = t875;
    *(uint8_t*)0x7fff001ff00c = t876;
    *(uint8_t*)0x7fff001ff00b = t877;
    *(uint8_t*)0x7fff001ff00a = t878;
    *(uint8_t*)0x7fff001ff009 = t879;
    *(uint64_t*)0x7fff001ff008 = v17945;

    // 0x181784174: mov qword ptr [r12 + 0x178], r10
    *(uint8_t*)0x7fff001ff017 = t880;
    *(uint8_t*)0x7fff001ff016 = t881;
    *(uint8_t*)0x7fff001ff015 = t882;
    *(uint8_t*)0x7fff001ff014 = t883;
    *(uint8_t*)0x7fff001ff013 = t884;
    *(uint8_t*)0x7fff001ff012 = t885;
    *(uint8_t*)0x7fff001ff011 = t886;
    *(uint64_t*)0x7fff001ff010 = v18068;

    // 0x1817841f7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff037 = t887;
    *(uint8_t*)0x7fff001ff036 = t888;
    *(uint8_t*)0x7fff001ff035 = t889;
    *(uint8_t*)0x7fff001ff034 = t890;
    *(uint8_t*)0x7fff001ff033 = t891;
    *(uint8_t*)0x7fff001ff032 = t892;
    *(uint8_t*)0x7fff001ff031 = t893;
    *(uint64_t*)0x7fff001ff030 = v18227;

    // 0x18178421a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001ff038 = v18257;

    // 0x181784252: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001ff040 = v18310;

    // 0x18039be42: call 0x180390039
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x80;
    *(uint8_t*)0x7fff001fee92 = 0x39;
    *(uint8_t*)0x7fff001fee91 = 0xbe;
    *(uint64_t*)0x7fff001fee90 = 0x18039be47;

    // 0x18039be4f: call 0x1801a2aac
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x1;
    *(uint8_t*)0x7fff001ff053 = 0x80;
    *(uint8_t*)0x7fff001ff052 = 0x39;
    *(uint8_t*)0x7fff001ff051 = 0xbe;
    *(uint64_t*)0x7fff001ff050 = 0x18039be54;

    // 0x1801a2aac: push r15
    *(uint8_t*)0x7fff001ff04f = t894;
    *(uint8_t*)0x7fff001ff04e = t895;
    *(uint8_t*)0x7fff001ff04d = t896;
    *(uint8_t*)0x7fff001ff04c = t897;
    *(uint8_t*)0x7fff001ff04b = t898;
    *(uint8_t*)0x7fff001ff04a = t899;
    *(uint8_t*)0x7fff001ff049 = t900;
    *(uint64_t*)0x7fff001ff048 = v18519;

    // 0x1801a2aae: push r14
    *(uint8_t*)0x7fff001ff047 = t901;
    *(uint8_t*)0x7fff001ff046 = t902;
    *(uint8_t*)0x7fff001ff045 = t903;
    *(uint8_t*)0x7fff001ff044 = t904;
    *(uint8_t*)0x7fff001ff043 = t905;
    *(uint8_t*)0x7fff001ff042 = t906;
    *(uint8_t*)0x7fff001ff041 = t907;
    *(uint64_t*)0x7fff001ff040 = v18523;

    // 0x1801a2ab0: push r13
    *(uint8_t*)0x7fff001ff03f = t908;
    *(uint8_t*)0x7fff001ff03e = t909;
    *(uint8_t*)0x7fff001ff03d = t910;
    *(uint8_t*)0x7fff001ff03c = t911;
    *(uint8_t*)0x7fff001ff03b = t912;
    *(uint8_t*)0x7fff001ff03a = t913;
    *(uint8_t*)0x7fff001ff039 = t914;
    *(uint64_t*)0x7fff001ff038 = v18543;

    // 0x1801a2ab2: push r12
    *(uint8_t*)0x7fff001ff037 = t915;
    *(uint8_t*)0x7fff001ff036 = t916;
    *(uint8_t*)0x7fff001ff035 = t917;
    *(uint8_t*)0x7fff001ff034 = t918;
    *(uint8_t*)0x7fff001ff033 = t919;
    *(uint8_t*)0x7fff001ff032 = t920;
    *(uint8_t*)0x7fff001ff031 = t921;
    *(uint64_t*)0x7fff001ff030 = v18533;

    // 0x1801a2ab4: push rsi
    *(uint8_t*)0x7fff001ff02f = t922;
    *(uint8_t*)0x7fff001ff02e = t923;
    *(uint8_t*)0x7fff001ff02d = t924;
    *(uint8_t*)0x7fff001ff02c = t925;
    *(uint8_t*)0x7fff001ff02b = t926;
    *(uint8_t*)0x7fff001ff02a = t927;
    *(uint8_t*)0x7fff001ff029 = t928;
    *(uint64_t*)0x7fff001ff028 = v18539;

    // 0x1801a2ab5: push rdi
    *(uint8_t*)0x7fff001ff027 = t929;
    *(uint8_t*)0x7fff001ff026 = t930;
    *(uint8_t*)0x7fff001ff025 = t931;
    *(uint8_t*)0x7fff001ff024 = t932;
    *(uint8_t*)0x7fff001ff023 = t933;
    *(uint8_t*)0x7fff001ff022 = t934;
    *(uint8_t*)0x7fff001ff021 = t935;
    *(uint64_t*)0x7fff001ff020 = v18497;

    // 0x1801a2ab6: push rbp
    *(uint8_t*)0x7fff001ff01f = t936;
    *(uint8_t*)0x7fff001ff01e = t937;
    *(uint8_t*)0x7fff001ff01d = t938;
    *(uint8_t*)0x7fff001ff01c = t939;
    *(uint8_t*)0x7fff001ff01b = t940;
    *(uint8_t*)0x7fff001ff01a = t941;
    *(uint8_t*)0x7fff001ff019 = t942;
    *(uint64_t*)0x7fff001ff018 = v18553;

    // 0x1801a2ab7: push rbx
    *(uint8_t*)0x7fff001ff017 = t943;
    *(uint8_t*)0x7fff001ff016 = t944;
    *(uint8_t*)0x7fff001ff015 = t945;
    *(uint8_t*)0x7fff001ff014 = t946;
    *(uint8_t*)0x7fff001ff013 = t947;
    *(uint8_t*)0x7fff001ff012 = t948;
    *(uint8_t*)0x7fff001ff011 = t949;
    *(uint64_t*)0x7fff001ff010 = v18531;

    // 0x1801a2abf: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001feff7 = t950;
    *(uint8_t*)0x7fff001feff6 = t951;
    *(uint8_t*)0x7fff001feff5 = t952;
    *(uint8_t*)0x7fff001feff4 = t953;
    *(uint8_t*)0x7fff001feff3 = t954;
    *(uint8_t*)0x7fff001feff2 = t955;
    *(uint8_t*)0x7fff001feff1 = t956;
    *(uint64_t*)0x7fff001feff0 = v18513;

    // 0x1801a2ac4: mov dword ptr [rsp + 0x3c], ecx
    *(uint8_t*)0x7fff001fefb7 = t957;
    *(uint8_t*)0x7fff001fefb6 = t958;
    *(uint8_t*)0x7fff001fefb5 = t959;
    *(uint8_t*)0x7fff001fefb4 = t960;
    *(uint32_t*)0x7fff001fefb4 = t961;

    // 0x1801a2b29: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fefe7 = t962;
    *(uint8_t*)0x7fff001fefe6 = t963;
    *(uint8_t*)0x7fff001fefe5 = t964;
    *(uint8_t*)0x7fff001fefe4 = t965;
    *(uint8_t*)0x7fff001fefe3 = t966;
    *(uint8_t*)0x7fff001fefe2 = t967;
    *(uint8_t*)0x7fff001fefe1 = t968;
    *(uint64_t*)0x7fff001fefe0 = v18525;

    // 0x1801a2b31: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fefdf = t969;
    *(uint8_t*)0x7fff001fefde = t970;
    *(uint8_t*)0x7fff001fefdd = t971;
    *(uint8_t*)0x7fff001fefdc = t972;
    *(uint8_t*)0x7fff001fefdb = t973;
    *(uint8_t*)0x7fff001fefda = t974;
    *(uint8_t*)0x7fff001fefd9 = t975;
    *(uint64_t*)0x7fff001fefd8 = v18503;

    // 0x1801a2b81: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001ff00f = 0x26;
    *(uint8_t*)0x7fff001ff00e = 0xd2;
    *(uint8_t*)0x7fff001ff00d = 0x1d;
    *(uint8_t*)0x7fff001ff00c = 0x6e;
    *(uint8_t*)0x7fff001ff00b = 0xb4;
    *(uint8_t*)0x7fff001ff00a = 0x65;
    *(uint8_t*)0x7fff001ff009 = 0x2a;
    *(uint64_t*)0x7fff001ff008 = v18816;

    // 0x1801a2b9b: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fefaf = 0xa6;
    *(uint8_t*)0x7fff001fefae = 0x6a;
    *(uint8_t*)0x7fff001fefad = 0xe;
    *(uint8_t*)0x7fff001fefac = 0xbd;
    *(uint8_t*)0x7fff001fefab = 0xea;
    *(uint8_t*)0x7fff001fefaa = 0x23;
    *(uint8_t*)0x7fff001fefa9 = 0xc8;
    *(uint64_t*)0x7fff001fefa8 = v18865;

    // 0x1801a2bad: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fefa7 = 0xe1;
    *(uint8_t*)0x7fff001fefa6 = 0x6f;
    *(uint8_t*)0x7fff001fefa5 = 0xa7;
    *(uint8_t*)0x7fff001fefa4 = 0xd4;
    *(uint8_t*)0x7fff001fefa3 = 0x62;
    *(uint8_t*)0x7fff001fefa2 = 0x7e;
    *(uint8_t*)0x7fff001fefa1 = 0xb3;
    *(uint64_t*)0x7fff001fefa0 = v18837;

    // 0x1801a2bb2: call rax
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x1;
    *(uint8_t*)0x7fff001fef73 = 0x80;
    *(uint8_t*)0x7fff001fef72 = 0x1a;
    *(uint8_t*)0x7fff001fef71 = 0x2b;
    *(uint64_t*)0x7fff001fef70 = 0x1801a2bb4;

    // 0x12c2f52c52b0b92c: add byte ptr [rax], al
    *(uint8_t*)0x12c2f52c52b082b6 = 0xa8;
```
