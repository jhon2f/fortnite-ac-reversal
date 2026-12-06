# Devirtualized pseudocode — chain bdll_18039f10c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039f10c` |
| seed | `0x98428db261f9a4a4` |
| insns_emulated | `4923` |
| expected_insns | `1300` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd47c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2385 |
| raw mem_writes | 6793 |
| stmts after lifting | 4744 |
| constant-only writes before fold | 2660 |
| constant-only writes after fold  | 2660 |
| byte-stores coalesced | 249 |
| stmts killed by DCE | 1973 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd47e
```

## CSE common sub-expressions

```
    t1 = -(v4226)
    t2 = -(zext<?>(v4241))
    t3 = -(v4224)
    t4 = -(zext<?>(v4405))
    t5 = (v4239 - v4438)
    t6 = (v4249 - (v4423 + zext<?>(v4455)))
    t7 = (v4472 + zext<?>(v4493))
    t8 = zext<?>(v6313)
    t9 = zext<?>(v6316)
   t10 = (v6324 >> 0x1e)
   t11 = concat(0x0, ((v6344 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v6352)
   t13 = (v6361 << 0x1e)
   t14 = (v6317 | v6363)
   t15 = (v6377 >> 0x3c)
   t16 = concat(extract<63:8>(v6353), ((v6391 == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, (((v6344 == 1) ? 0x1 : 0x0) & ((v6391 == 1) ? 0x1 : 0x0)))
   t18 = concat(0x0, ((((v6344 == 1) ? 0x1 : 0x0) & ((v6391 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6379)))
   t19 = (v6410 & v6370)
   t20 = zext<?>(v6420)
   t21 = (v6421 << 0x3c)
   t22 = (v6412 | v6423)
   t23 = -(v6430)
   t24 = -((v6326 + zext<?>(v6452)))
   t25 = (v6476 + v6430)
   t26 = ((v6488 + v6326) + zext<?>(v6482))
   t27 = -(v6500)
   t28 = -((v6326 + zext<?>(v6504)))
   t29 = (v6502 + v5639)
   t30 = (v6512 + zext<?>(v6524))
   t31 = (v6581 - v6478)
   t32 = (v6541 - (v6490 + zext<?>(v6585)))
   t33 = (v6492 + zext<?>(v6609))
   t34 = (v6627 ^ v6623)
   t35 = (v6629 * v6623)
   t36 = (v6640 >> 0x3c)
   t37 = (v6658 >> 0x24)
   t38 = zext<?>(v6669)
   t39 = (v6662 >> (zext<64>(extract<7:0>(v6642)) & 0x3f))
   t40 = (v6702 ^ v6700)
   t41 = (v6704 * v6700)
   t42 = (v6715 >> 0x3c)
   t43 = (v6724 >> 0x24)
   t44 = zext<?>(v6735)
   t45 = (v6728 >> (zext<64>(extract<7:0>(v6717)) & 0x3f))
   t46 = (v6672 ^ v6636)
   t47 = (v6745 * v6623)
   t48 = (v6738 ^ v6711)
   t49 = (v6756 * v6700)
   t50 = (v6752 ^ v6763)
   t51 = (v6776 ^ v6774)
   t52 = (v6778 * v6774)
   t53 = (v6789 >> 0x3c)
   t54 = (v6798 >> 0x24)
   t55 = zext<?>(v6809)
   t56 = (v6802 >> (zext<64>(extract<7:0>(v6791)) & 0x3f))
   t57 = (v6819 + v6767)
   t58 = (v6812 ^ v6785)
   t59 = (v6829 * v6774)
   t60 = (v6836 ^ v6763)
   t61 = (v6849 ^ v6847)
   t62 = (v6851 * v6847)
   t63 = (v6862 >> 0x3c)
   t64 = (v6871 >> 0x24)
   t65 = zext<?>(v6882)
   t66 = (v6875 >> (zext<64>(extract<7:0>(v6864)) & 0x3f))
   t67 = (v6892 ^ v6840)
   t68 = (v6885 ^ v6858)
   t69 = (v6901 * v6847)
   t70 = (v6908 ^ v6763)
   t71 = (v6919 ^ v6912)
   t72 = (v6921 | v6894)
   t73 = concat(0x0, ((v6940 == 1) ? 0x1 : 0x0))
   t74 = (v6946 ^ v6944)
   t75 = (v6948 * v6944)
   t76 = (v6959 >> 0x3c)
   t77 = (v6968 >> 0x24)
   t78 = zext<?>(v6981)
   t79 = (v6974 >> (zext<64>(extract<7:0>(v6961)) & 0x3f))
   t80 = (v6984 ^ v6970)
   t81 = (v6991 * v6944)
   t82 = (v6998 ^ v6763)
   t83 = concat(0x0, ((v7017 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v7023)
   t85 = concat(extract<63:8>(v7002), 0x20)
   t86 = zext<?>(v7074)
   t87 = zext<?>(v7130)
   t88 = (v6821 * v7031)
   t89 = (v7186 - v7160)
   t90 = concat(extract<63:8>(v7160), 0x1)
   t91 = zext<?>(v7272)
   t92 = zext<?>(v7291)
   t93 = zext<?>(v7294)
   t94 = zext<?>(v7335)
   t95 = zext<?>(v7370)
   t96 = zext<?>(v7522)
   t97 = (v7209 + v7160)
   t98 = (v7589 - v7581)
   t99 = (v7599 + v7591)
  t100 = (v7613 - v7581)
  t101 = (v7615 - v7609)
  t102 = (v8052 - v7581)
  t103 = (v8059 - v7609)
  t104 = (v8083 + v8075)
  t105 = (v7581 + v4278)
  t106 = (v8093 + v7609)
  t107 = (v8117 + v8109)
  t108 = (v8165 - v8163)
  t109 = (v8334 - v8326)
  t110 = (v8344 + v8336)
  t111 = (v8369 - v8356)
  t112 = (v8385 + v8377)
  t113 = (v8356 + v8326)
  t114 = (v8403 + v8395)
  t115 = -(v8438)
  t116 = (v8463 - v8438)
  t117 = (v8465 - v8457)
  t118 = (v8457 + v8438)
  t119 = -((v8461 + zext<?>(v8505)))
  t120 = extract<127:64>(zext<?>(v8503))
  t121 = (v8589 + v8584)
  t122 = (v8438 + v8588)
  t123 = ((v8609 + v8521) + zext<?>(v8603))
  t124 = (v8662 - v8588)
  t125 = (v8672 - (v8593 + zext<?>(v8666)))
  t126 = (v8611 + zext<?>(v8703))
  t127 = (v8839 + v4224)
  t128 = (v8849 + zext<?>(v8843))
  t129 = (v8841 + v8867)
  t130 = ((v8851 + v8861) + zext<?>(v8873))
  t131 = (v8918 + zext<?>(v8912))
  t132 = (v8910 - v8881)
  t133 = (v8920 - (v8893 + zext<?>(v8943)))
  t134 = (v8891 + zext<?>(v8978))
  t135 = (v9045 * v9047)
  t136 = (v9053 * v9047)
  t137 = (v9059 + v9055)
  t138 = (v9055 - v9069)
  t139 = (v9081 + v9073)
  t140 = (v9073 - v9091)
  t141 = (v9103 + v9095)
  t142 = (v9125 + v9117)
  t143 = (v9049 + v4291)
  t144 = (v9139 + v9069)
  t145 = (v9147 + v9091)
  t146 = (v9179 + v9171)
  t147 = (v9181 + v8144)
  t148 = -(v9991)
  t149 = (v11201 - v11150)
  t150 = (v11203 + v11190)
  t151 = (v11239 + v11231)
  t152 = zext<?>(v11288)
  t153 = zext<?>(v11291)
  t154 = (v11299 >> 0x1b)
  t155 = concat(0x0, ((v11317 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v11325)
  t157 = (v11334 << 0x1b)
  t158 = (v11292 | v11336)
  t159 = (v11350 >> 0x36)
  t160 = concat(0x0, ((v11371 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v11375)
  t162 = zext<?>(v11383)
  t163 = (v11392 & v11343)
  t164 = (v11384 << 0x36)
  t165 = (v11394 | v11401)
  t166 = -(v11415)
  t167 = -((v11199 + zext<?>(v11419)))
  t168 = (v11417 + v10823)
  t169 = (v11425 + zext<?>(v11435))
  t170 = (v11199 + zext<?>(v11485))
  t171 = (v11540 - v11491)
  t172 = (v11588 - (v11514 + zext<?>(v11582)))
  t173 = (v11590 - zext<?>(v11749))
  t174 = (v11506 + zext<?>(v11790))
  t175 = (v11830 ^ v11826)
  t176 = (v11832 * v11826)
  t177 = (v11843 >> 0x3c)
  t178 = (v11869 >> 0x20)
  t179 = zext<?>(v11880)
  t180 = (v11873 >> (zext<64>(extract<7:0>(v11845)) & 0x3f))
  t181 = (v11883 ^ v11839)
  t182 = (v11899 ^ v11897)
  t183 = (v11903 * v11897)
  t184 = (v11914 >> 0x3c)
  t185 = (v11923 >> 0x20)
  t186 = zext<?>(v11934)
  t187 = (v11927 >> (zext<64>(extract<7:0>(v11916)) & 0x3f))
  t188 = (v11890 * v11826)
  t189 = (v11950 ^ v11948)
  t190 = (v11952 * v11948)
  t191 = (v11963 >> 0x3c)
  t192 = (v11972 >> 0x20)
  t193 = zext<?>(v11983)
  t194 = (v11976 >> (zext<64>(extract<7:0>(v11965)) & 0x3f))
  t195 = (v11937 ^ v11910)
  t196 = (v11993 * v11897)
  t197 = (v11986 ^ v11959)
  t198 = (v12004 * v11948)
  t199 = (v11944 ^ v12000)
  t200 = (v12033 + v12015)
  t201 = (v12011 ^ v12000)
  t202 = concat(0x0, ((v12065 == 1) ? 0x1 : 0x0))
  t203 = (v12095 ^ v12082)
  t204 = (v12097 * v12082)
  t205 = (v12108 >> 0x3c)
  t206 = (v12117 >> 0x20)
  t207 = zext<?>(v12128)
  t208 = (v12121 >> (zext<64>(extract<7:0>(v12110)) & 0x3f))
  t209 = concat(extract<63:8>(v12110), 0x20)
  t210 = (v12131 ^ v12104)
  t211 = (v12146 * v12082)
  t212 = (v12153 ^ v12000)
  t213 = concat(0x0, ((v12179 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v12183)
  t215 = (v12195 ^ v12193)
  t216 = (v12197 * v12193)
  t217 = (v12208 >> 0x3c)
  t218 = (v12217 >> 0x20)
  t219 = zext<?>(v12228)
  t220 = (v12221 >> (zext<64>(extract<7:0>(v12210)) & 0x3f))
  t221 = (v12231 ^ v12204)
  t222 = (v12238 * v12193)
  t223 = (v12245 ^ v12000)
  t224 = zext<?>(v12256)
  t225 = concat(0x0, ((v12288 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v12292)
  t227 = concat(extract<63:8>(v11901), 0x80)
  t228 = zext<?>(v12332)
  t229 = zext<?>(v12388)
  t230 = zext<?>(v12420)
  t231 = (v12035 * v12421)
  t232 = (v12454 - v12439)
  t233 = zext<?>(v12552)
  t234 = zext<?>(v12659)
  t235 = zext<?>(v12766)
  t236 = (v12796 - v12803)
  t237 = (v12819 + v12811)
  t238 = (v13105 - v12918)
  t239 = zext<?>(v13154)
  t240 = zext<?>(v13157)
  t241 = zext<?>(v13160)
  t242 = (v13333 - v13107)
  t243 = (v13367 + v13348)
  t244 = (v13640 - v13632)
  t245 = (v13843 - v13630)
  t246 = (v13877 + v13869)
  t247 = (v13632 + v11600)
  t248 = (v13903 + v13895)
  t249 = zext<?>(v13964)
  t250 = zext<?>(v13972)
  t251 = (v13982 - v13980)
  t252 = zext<?>(v14054)
  t253 = zext<?>(v14062)
  t254 = (v14070 * v13984)
  t255 = (v14077 + v13980)
  t256 = (v14124 - v14117)
  t257 = (v14134 + v14126)
  t258 = (v14146 * v14136)
  t259 = (v14117 + v14148)
  t260 = (v14154 - v14161)
  t261 = (v14177 + v14169)
  t262 = (v14136 - v14193)
  t263 = (v14219 - v14161)
  t264 = (v14250 + v14242)
  t265 = (v14266 - v14161)
  t266 = (v14335 + v14327)
  t267 = (v14399 + v14391)
  t268 = (v14425 - v14427)
  t269 = (v14467 * v14429)
  t270 = zext<?>(v14478)
  t271 = concat(extract<63:8>(v14479), (((v12179 == 1) ? 0x1 : 0x0) & v12079))
  t272 = zext<?>(v14489)
  t273 = zext<?>(v14492)
  t274 = (v14474 + v14427)
  t275 = (v14528 - v14427)
  t276 = (v14538 - (v14423 + zext<?>(v14532)))
  t277 = (v14559 * v14540)
  t278 = (v14493 * v14530)
  t279 = (v14427 + v14565)
  t280 = ((v14577 + v14423) + zext<?>(v14571))
  t281 = (v14607 - v14565)
  t282 = (v14617 - (v14561 + zext<?>(v14611)))
  t283 = (v14579 + zext<?>(v14648))
  t284 = (v14530 - v14565)
  t285 = (v14778 - (v14561 + zext<?>(v14772)))
  t286 = (v14780 - zext<?>(v14790))
  t287 = (v14654 + zext<?>(v14827))
  t288 = -(v15023)
  t289 = -(zext<?>(v15027))
  t290 = (v15054 - v15021)
  t291 = (v15066 - zext<?>(v15058))
  t292 = (v15089 * v15068)
  t293 = (v15087 * v15056)
  t294 = -(v15114)
  t295 = -((v15091 + zext<?>(v15118)))
  t296 = (v15025 - v15097)
  t297 = (v15035 - (v15091 + zext<?>(v15134)))
  t298 = (v15156 + zext<?>(v15150))
  t299 = (v15124 - zext<?>(v15176))
  t300 = (v15174 + v15112)
  t301 = ((v15182 + v15095) + zext<?>(v15192))
  t302 = (v15208 + v15132)
  t303 = ((v15235 + v15140) + zext<?>(v15229))
  t304 = (v15237 - zext<?>(v15247))
  t305 = (v15253 - zext<?>(v15263))
  t306 = (v15277 + v15261)
  t307 = ((v15287 + v15269) + zext<?>(v15281))
  t308 = (v15313 - zext<?>(v15307))
  t309 = (v15315 - zext<?>(v15325))
  t310 = zext<?>(v15361)
  t311 = (v15359 + v15097)
  t312 = ((v15367 + v15091) + zext<?>(v15388))
  t313 = (v15394 + zext<?>(v15404))
  t314 = (v15410 + zext<?>(v15420))
  t315 = (v15426 + zext<?>(v15436))
  t316 = (v15474 - v15476)
  t317 = (v15492 - v15476)
  t318 = (v15512 + v15510)
  t319 = (v15476 + v11600)
  t320 = (v15538 + v15530)
  t321 = (v15573 * v15575)
  t322 = (v15581 * v15575)
  t323 = (v15587 + v15583)
  t324 = (v15609 + v15601)
  t325 = (v15631 + v15623)
  t326 = (v15653 + v15645)
  t327 = (v15675 + v15667)
  t328 = (v15697 + v15689)
  t329 = (v15577 + v10144)
  t330 = (v15767 + v15759)
  t331 = (v15769 + v13930)
  t332 = zext<?>(v15859)
  t333 = zext<?>(v15870)
  t334 = (v15977 * v15975)
  t335 = (v15983 >> 0x20)
  t336 = (v15992 >> 0x3c)
  t337 = (v15985 >> (zext<64>(extract<7:0>(v15994)) & 0x3f))
  t338 = (v16001 ^ v15979)
  t339 = (v16008 * v15975)
  t340 = (v16015 ^ v15973)
  t341 = (v16026 * v16019)
  t342 = -(v16028)
  t343 = (v16044 * v16019)
  t344 = -(v16046)
  t345 = (v16062 * v16019)
  t346 = -(v16064)
  t347 = (v16080 * v16019)
  t348 = -(v16082)
  t349 = (v16098 * v16019)
  t350 = (v16104 ^ v15973)
  t351 = (v16106 ^ v16100)
  t352 = (v16120 * v16019)
  t353 = (v16126 - v16122)
  t354 = extract<63:56>(v2059)
  t355 = extract<55:48>(v2059)
  t356 = extract<47:40>(v2059)
  t357 = extract<39:32>(v2059)
  t358 = extract<31:24>(v2059)
  t359 = extract<23:16>(v2059)
  t360 = extract<15:8>(v2059)
  t361 = extract<63:56>(v2050)
  t362 = extract<55:48>(v2050)
  t363 = extract<47:40>(v2050)
  t364 = extract<39:32>(v2050)
  t365 = extract<31:24>(v2050)
  t366 = extract<23:16>(v2050)
  t367 = extract<15:8>(v2050)
  t368 = extract<63:56>(v2056)
  t369 = extract<55:48>(v2056)
  t370 = extract<47:40>(v2056)
  t371 = extract<39:32>(v2056)
  t372 = extract<31:24>(v2056)
  t373 = extract<23:16>(v2056)
  t374 = extract<15:8>(v2056)
  t375 = extract<63:56>(v2048)
  t376 = extract<55:48>(v2048)
  t377 = extract<47:40>(v2048)
  t378 = extract<39:32>(v2048)
  t379 = extract<31:24>(v2048)
  t380 = extract<23:16>(v2048)
  t381 = extract<15:8>(v2048)
  t382 = extract<63:56>(v2049)
  t383 = extract<55:48>(v2049)
  t384 = extract<47:40>(v2049)
  t385 = extract<39:32>(v2049)
  t386 = extract<31:24>(v2049)
  t387 = extract<23:16>(v2049)
  t388 = extract<15:8>(v2049)
  t389 = extract<63:56>(v2055)
  t390 = extract<55:48>(v2055)
  t391 = extract<47:40>(v2055)
  t392 = extract<39:32>(v2055)
  t393 = extract<31:24>(v2055)
  t394 = extract<23:16>(v2055)
  t395 = extract<15:8>(v2055)
  t396 = extract<63:56>(v2054)
  t397 = extract<55:48>(v2054)
  t398 = extract<47:40>(v2054)
  t399 = extract<39:32>(v2054)
  t400 = extract<31:24>(v2054)
  t401 = extract<23:16>(v2054)
  t402 = extract<15:8>(v2054)
  t403 = extract<63:56>(v2051)
  t404 = extract<55:48>(v2051)
  t405 = extract<47:40>(v2051)
  t406 = extract<39:32>(v2051)
  t407 = extract<31:24>(v2051)
  t408 = extract<23:16>(v2051)
  t409 = extract<15:8>(v2051)
  t410 = extract<63:56>(v2247)
  t411 = extract<55:48>(v2247)
  t412 = extract<47:40>(v2247)
  t413 = extract<39:32>(v2247)
  t414 = extract<31:24>(v2247)
  t415 = extract<23:16>(v2247)
  t416 = extract<15:8>(v2247)
  t417 = extract<63:56>(v2058)
  t418 = extract<55:48>(v2058)
  t419 = extract<47:40>(v2058)
  t420 = extract<39:32>(v2058)
  t421 = extract<31:24>(v2058)
  t422 = extract<23:16>(v2058)
  t423 = extract<15:8>(v2058)
  t424 = extract<63:56>(v2053)
  t425 = extract<55:48>(v2053)
  t426 = extract<47:40>(v2053)
  t427 = extract<39:32>(v2053)
  t428 = extract<31:24>(v2053)
  t429 = extract<23:16>(v2053)
  t430 = extract<15:8>(v2053)
  t431 = extract<63:56>(v2057)
  t432 = extract<55:48>(v2057)
  t433 = extract<47:40>(v2057)
  t434 = extract<39:32>(v2057)
  t435 = extract<31:24>(v2057)
  t436 = extract<23:16>(v2057)
  t437 = extract<15:8>(v2057)
  t438 = extract<63:56>(v4224)
  t439 = extract<55:48>(v4224)
  t440 = extract<47:40>(v4224)
  t441 = extract<39:32>(v4224)
  t442 = extract<31:24>(v4224)
  t443 = extract<23:16>(v4224)
  t444 = extract<15:8>(v4224)
  t445 = extract<63:56>(v4304)
  t446 = extract<55:48>(v4304)
  t447 = extract<47:40>(v4304)
  t448 = extract<39:32>(v4304)
  t449 = extract<31:24>(v4304)
  t450 = extract<23:16>(v4304)
  t451 = extract<15:8>(v4304)
  t452 = extract<63:56>(v4317)
  t453 = extract<55:48>(v4317)
  t454 = extract<47:40>(v4317)
  t455 = extract<39:32>(v4317)
  t456 = extract<31:24>(v4317)
  t457 = extract<23:16>(v4317)
  t458 = extract<15:8>(v4317)
  t459 = extract<63:56>(v4330)
  t460 = extract<55:48>(v4330)
  t461 = extract<47:40>(v4330)
  t462 = extract<39:32>(v4330)
  t463 = extract<31:24>(v4330)
  t464 = extract<23:16>(v4330)
  t465 = extract<15:8>(v4330)
  t466 = extract<63:56>(v4343)
  t467 = extract<55:48>(v4343)
  t468 = extract<47:40>(v4343)
  t469 = extract<39:32>(v4343)
  t470 = extract<31:24>(v4343)
  t471 = extract<23:16>(v4343)
  t472 = extract<15:8>(v4343)
  t473 = extract<63:56>(v4382)
  t474 = extract<55:48>(v4382)
  t475 = extract<47:40>(v4382)
  t476 = extract<39:32>(v4382)
  t477 = extract<31:24>(v4382)
  t478 = extract<23:16>(v4382)
  t479 = extract<15:8>(v4382)
  t480 = extract<63:56>(v4423)
  t481 = extract<55:48>(v4423)
  t482 = extract<47:40>(v4423)
  t483 = extract<39:32>(v4423)
  t484 = extract<31:24>(v4423)
  t485 = extract<23:16>(v4423)
  t486 = extract<15:8>(v4423)
  t487 = extract<63:56>(v4438)
  t488 = extract<55:48>(v4438)
  t489 = extract<47:40>(v4438)
  t490 = extract<39:32>(v4438)
  t491 = extract<31:24>(v4438)
  t492 = extract<23:16>(v4438)
  t493 = extract<15:8>(v4438)
  t494 = extract<63:56>(v4453)
  t495 = extract<55:48>(v4453)
  t496 = extract<47:40>(v4453)
  t497 = extract<39:32>(v4453)
  t498 = extract<31:24>(v4453)
  t499 = extract<23:16>(v4453)
  t500 = extract<15:8>(v4453)
  t501 = extract<63:56>(v4472)
  t502 = extract<55:48>(v4472)
  t503 = extract<47:40>(v4472)
  t504 = extract<39:32>(v4472)
  t505 = extract<31:24>(v4472)
  t506 = extract<23:16>(v4472)
  t507 = extract<15:8>(v4472)
  t508 = extract<63:56>(v4491)
  t509 = extract<55:48>(v4491)
  t510 = extract<47:40>(v4491)
  t511 = extract<39:32>(v4491)
  t512 = extract<31:24>(v4491)
  t513 = extract<23:16>(v4491)
  t514 = extract<15:8>(v4491)
  t515 = extract<63:56>(v4510)
  t516 = extract<55:48>(v4510)
  t517 = extract<47:40>(v4510)
  t518 = extract<39:32>(v4510)
  t519 = extract<31:24>(v4510)
  t520 = extract<23:16>(v4510)
  t521 = extract<15:8>(v4510)
  t522 = extract<31:0>((0x10 + v6311))
  t523 = (v6313 & 0x3fffffff)
  t524 = (v6316 - 0x10)
  t525 = (extract<31:0>(v6328) + extract<31:0>(v6350))
  t526 = (v6352 & 0x3fffffff)
  t527 = ((((v6344 == 1) ? 0x1 : 0x0) & ((v6391 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6379))
  t528 = zext<?>(v6419)
  t529 = extract<63:56>(v6430)
  t530 = extract<55:48>(v6430)
  t531 = extract<47:40>(v6430)
  t532 = extract<39:32>(v6430)
  t533 = extract<31:24>(v6430)
  t534 = extract<23:16>(v6430)
  t535 = extract<15:8>(v6430)
  t536 = extract<63:56>(v6522)
  t537 = extract<55:48>(v6522)
  t538 = extract<47:40>(v6522)
  t539 = extract<39:32>(v6522)
  t540 = extract<31:24>(v6522)
  t541 = extract<23:16>(v6522)
  t542 = extract<15:8>(v6522)
  t543 = extract<63:56>(v6541)
  t544 = extract<55:48>(v6541)
  t545 = extract<47:40>(v6541)
  t546 = extract<39:32>(v6541)
  t547 = extract<31:24>(v6541)
  t548 = extract<23:16>(v6541)
  t549 = extract<15:8>(v6541)
  t550 = extract<31:0>(v6642)
  t551 = extract<31:0>(v6717)
  t552 = extract<31:0>(v6791)
  t553 = extract<31:0>(v6864)
  t554 = extract<31:0>(v6961)
  t555 = (v7002 - v7009)
  t556 = (extract<31:0>(v7021) & extract<31:0>(v6942))
  t557 = extract<63:56>(v7024)
  t558 = extract<55:48>(v7024)
  t559 = extract<47:40>(v7024)
  t560 = extract<39:32>(v7024)
  t561 = extract<31:24>(v7023)
  t562 = extract<23:16>(v7023)
  t563 = extract<15:8>(v7023)
  t564 = extract<31:0>(v7072)
  t565 = extract<63:56>(v7160)
  t566 = extract<55:48>(v7160)
  t567 = extract<47:40>(v7160)
  t568 = extract<39:32>(v7160)
  t569 = extract<31:24>(v7160)
  t570 = extract<23:16>(v7160)
  t571 = extract<15:8>(v7160)
  t572 = zext<?>(v6615)
  t573 = zext<?>(v6607)
  t574 = concat(v6615, v6607)
  t575 = extract<63:56>(v6615)
  t576 = extract<55:48>(v6615)
  t577 = extract<47:40>(v6615)
  t578 = extract<39:32>(v6615)
  t579 = extract<31:24>(v6615)
  t580 = extract<23:16>(v6615)
  t581 = extract<15:8>(v6615)
  t582 = extract<63:56>(v6607)
  t583 = extract<55:48>(v6607)
  t584 = extract<47:40>(v6607)
  t585 = extract<39:32>(v6607)
  t586 = extract<31:24>(v6607)
  t587 = extract<23:16>(v6607)
  t588 = extract<15:8>(v6607)
  t589 = extract<63:56>(v8144)
  t590 = extract<55:48>(v8144)
  t591 = extract<47:40>(v8144)
  t592 = extract<39:32>(v8144)
  t593 = extract<31:24>(v8144)
  t594 = extract<23:16>(v8144)
  t595 = extract<15:8>(v8144)
  t596 = extract<63:56>(v8250)
  t597 = extract<55:48>(v8250)
  t598 = extract<47:40>(v8250)
  t599 = extract<39:32>(v8250)
  t600 = extract<31:24>(v8250)
  t601 = extract<23:16>(v8250)
  t602 = extract<15:8>(v8250)
  t603 = extract<63:56>(v8417)
  t604 = extract<55:48>(v8417)
  t605 = extract<47:40>(v8417)
  t606 = extract<39:32>(v8417)
  t607 = extract<31:24>(v8417)
  t608 = extract<23:16>(v8417)
  t609 = extract<15:8>(v8417)
  t610 = extract<63:56>(v8493)
  t611 = extract<55:48>(v8493)
  t612 = extract<47:40>(v8493)
  t613 = extract<39:32>(v8493)
  t614 = extract<31:24>(v8493)
  t615 = extract<23:16>(v8493)
  t616 = extract<15:8>(v8493)
  t617 = extract<63:56>(v8701)
  t618 = extract<55:48>(v8701)
  t619 = extract<47:40>(v8701)
  t620 = extract<39:32>(v8701)
  t621 = extract<31:24>(v8701)
  t622 = extract<23:16>(v8701)
  t623 = extract<15:8>(v8701)
  t624 = extract<63:56>(v8728)
  t625 = extract<55:48>(v8728)
  t626 = extract<47:40>(v8728)
  t627 = extract<39:32>(v8728)
  t628 = extract<31:24>(v8728)
  t629 = extract<23:16>(v8728)
  t630 = extract<15:8>(v8728)
  t631 = extract<63:56>(v8928)
  t632 = extract<55:48>(v8928)
  t633 = extract<47:40>(v8928)
  t634 = extract<39:32>(v8928)
  t635 = extract<31:24>(v8928)
  t636 = extract<23:16>(v8928)
  t637 = extract<15:8>(v8928)
  t638 = extract<63:56>(v8984)
  t639 = extract<55:48>(v8984)
  t640 = extract<47:40>(v8984)
  t641 = extract<39:32>(v8984)
  t642 = extract<31:24>(v8984)
  t643 = extract<23:16>(v8984)
  t644 = extract<15:8>(v8984)
  t645 = extract<63:56>(v8976)
  t646 = extract<55:48>(v8976)
  t647 = extract<47:40>(v8976)
  t648 = extract<39:32>(v8976)
  t649 = extract<31:24>(v8976)
  t650 = extract<23:16>(v8976)
  t651 = extract<15:8>(v8976)
  t652 = extract<63:56>(v9205)
  t653 = extract<55:48>(v9205)
  t654 = extract<47:40>(v9205)
  t655 = extract<39:32>(v9205)
  t656 = extract<31:24>(v9205)
  t657 = extract<23:16>(v9205)
  t658 = extract<15:8>(v9205)
  t659 = extract<63:56>(v10020)
  t660 = extract<55:48>(v10020)
  t661 = extract<47:40>(v10020)
  t662 = extract<39:32>(v10020)
  t663 = extract<31:24>(v10020)
  t664 = extract<23:16>(v10020)
  t665 = extract<15:8>(v10020)
  t666 = extract<31:0>((0x10 + v11199))
  t667 = (v11288 & 0x7ffffff)
  t668 = (v11291 - 0x10)
  t669 = (extract<31:0>(v11301) + extract<31:0>(v11323))
  t670 = (v11325 & 0x7ffffff)
  t671 = (extract<31:0>(v11373) & extract<31:0>(v11323))
  t672 = (v11375 + extract<31:0>(v11352))
  t673 = extract<63:56>(v11433)
  t674 = extract<55:48>(v11433)
  t675 = extract<47:40>(v11433)
  t676 = extract<39:32>(v11433)
  t677 = extract<31:24>(v11433)
  t678 = extract<23:16>(v11433)
  t679 = extract<15:8>(v11433)
  t680 = extract<63:56>(v11452)
  t681 = extract<55:48>(v11452)
  t682 = extract<47:40>(v11452)
  t683 = extract<39:32>(v11452)
  t684 = extract<31:24>(v11452)
  t685 = extract<23:16>(v11452)
  t686 = extract<15:8>(v11452)
  t687 = extract<63:56>(v11408)
  t688 = extract<55:48>(v11408)
  t689 = extract<47:40>(v11408)
  t690 = extract<39:32>(v11408)
  t691 = extract<31:24>(v11408)
  t692 = extract<23:16>(v11408)
  t693 = extract<15:8>(v11408)
  t694 = extract<63:56>(v11600)
  t695 = extract<55:48>(v11600)
  t696 = extract<47:40>(v11600)
  t697 = extract<39:32>(v11600)
  t698 = extract<31:24>(v11600)
  t699 = extract<23:16>(v11600)
  t700 = extract<15:8>(v11600)
  t701 = extract<63:56>(v11613)
  t702 = extract<55:48>(v11613)
  t703 = extract<47:40>(v11613)
  t704 = extract<39:32>(v11613)
  t705 = extract<31:24>(v11613)
  t706 = extract<23:16>(v11613)
  t707 = extract<15:8>(v11613)
  t708 = extract<63:56>(v11626)
  t709 = extract<55:48>(v11626)
  t710 = extract<47:40>(v11626)
  t711 = extract<39:32>(v11626)
  t712 = extract<31:24>(v11626)
  t713 = extract<23:16>(v11626)
  t714 = extract<15:8>(v11626)
  t715 = extract<63:56>(v11639)
  t716 = extract<55:48>(v11639)
  t717 = extract<47:40>(v11639)
  t718 = extract<39:32>(v11639)
  t719 = extract<31:24>(v11639)
  t720 = extract<23:16>(v11639)
  t721 = extract<15:8>(v11639)
  t722 = extract<63:56>(v11652)
  t723 = extract<55:48>(v11652)
  t724 = extract<47:40>(v11652)
  t725 = extract<39:32>(v11652)
  t726 = extract<31:24>(v11652)
  t727 = extract<23:16>(v11652)
  t728 = extract<15:8>(v11652)
  t729 = extract<63:56>(v11665)
  t730 = extract<55:48>(v11665)
  t731 = extract<47:40>(v11665)
  t732 = extract<39:32>(v11665)
  t733 = extract<31:24>(v11665)
  t734 = extract<23:16>(v11665)
  t735 = extract<15:8>(v11665)
  t736 = extract<63:56>(v11704)
  t737 = extract<55:48>(v11704)
  t738 = extract<47:40>(v11704)
  t739 = extract<39:32>(v11704)
  t740 = extract<31:24>(v11704)
  t741 = extract<23:16>(v11704)
  t742 = extract<15:8>(v11704)
  t743 = extract<63:56>(v11717)
  t744 = extract<55:48>(v11717)
  t745 = extract<47:40>(v11717)
  t746 = extract<39:32>(v11717)
  t747 = extract<31:24>(v11717)
  t748 = extract<23:16>(v11717)
  t749 = extract<15:8>(v11717)
  t750 = extract<63:56>(v11730)
  t751 = extract<55:48>(v11730)
  t752 = extract<47:40>(v11730)
  t753 = extract<39:32>(v11730)
  t754 = extract<31:24>(v11730)
  t755 = extract<23:16>(v11730)
  t756 = extract<15:8>(v11730)
  t757 = extract<63:56>(v11788)
  t758 = extract<55:48>(v11788)
  t759 = extract<47:40>(v11788)
  t760 = extract<39:32>(v11788)
  t761 = extract<31:24>(v11788)
  t762 = extract<23:16>(v11788)
  t763 = extract<15:8>(v11788)
  t764 = extract<63:56>(v11807)
  t765 = extract<55:48>(v11807)
  t766 = extract<47:40>(v11807)
  t767 = extract<39:32>(v11807)
  t768 = extract<31:24>(v11807)
  t769 = extract<23:16>(v11807)
  t770 = extract<15:8>(v11807)
  t771 = extract<31:0>(v11845)
  t772 = extract<31:0>(v11916)
  t773 = extract<31:0>(v11965)
  t774 = extract<63:56>(v12015)
  t775 = extract<55:48>(v12015)
  t776 = extract<47:40>(v12015)
  t777 = extract<39:32>(v12015)
  t778 = extract<31:24>(v12015)
  t779 = extract<23:16>(v12015)
  t780 = extract<15:8>(v12015)
  t781 = (v12043 - v12050)
  t782 = extract<31:0>(v12073)
  t783 = extract<63:56>(v11901)
  t784 = extract<55:48>(v11901)
  t785 = extract<47:40>(v11901)
  t786 = extract<39:32>(v11901)
  t787 = extract<31:24>(v11901)
  t788 = extract<23:16>(v11901)
  t789 = extract<15:8>(v11901)
  t790 = extract<31:0>(v12110)
  t791 = (v12157 - v12164)
  t792 = extract<31:0>(v12181)
  t793 = extract<31:0>(v12210)
  t794 = (v12183 & extract<31:0>(v12073))
  t795 = extract<31:24>(v12256)
  t796 = extract<23:16>(v12256)
  t797 = extract<15:8>(v12256)
  t798 = (v12249 - v12273)
  t799 = extract<31:0>(v12290)
  t800 = extract<31:0>(v12330)
  t801 = (v12256 & v12292)
  t802 = extract<63:56>(v12421)
  t803 = extract<55:48>(v12421)
  t804 = extract<47:40>(v12421)
  t805 = extract<39:32>(v12421)
  t806 = extract<31:24>(v12420)
  t807 = extract<23:16>(v12420)
  t808 = extract<15:8>(v12420)
  t809 = extract<63:56>(v12918)
  t810 = extract<55:48>(v12918)
  t811 = extract<47:40>(v12918)
  t812 = extract<39:32>(v12918)
  t813 = extract<31:24>(v12918)
  t814 = extract<23:16>(v12918)
  t815 = extract<15:8>(v12918)
  t816 = concat(extract<127:64>(v7291), v11807)
  t817 = concat(v6615, v11788)
  t818 = concat(v11807, v11788)
  t819 = extract<7:0>(v11807)
  t820 = extract<63:56>(v13930)
  t821 = extract<55:48>(v13930)
  t822 = extract<47:40>(v13930)
  t823 = extract<39:32>(v13930)
  t824 = extract<31:24>(v13930)
  t825 = extract<23:16>(v13930)
  t826 = extract<15:8>(v13930)
  t827 = (0x87 & extract<31:0>(v12290))
  t828 = (v13964 & v12256)
  t829 = (v13972 & 0x87)
  t830 = (v14054 & 0x1)
  t831 = extract<63:56>(v13938)
  t832 = extract<55:48>(v13938)
  t833 = extract<47:40>(v13938)
  t834 = extract<39:32>(v13938)
  t835 = extract<31:24>(v13938)
  t836 = extract<23:16>(v13938)
  t837 = extract<15:8>(v13938)
  t838 = extract<63:56>(v14081)
  t839 = extract<55:48>(v14081)
  t840 = extract<47:40>(v14081)
  t841 = extract<39:32>(v14081)
  t842 = extract<31:24>(v14081)
  t843 = extract<23:16>(v14081)
  t844 = extract<15:8>(v14081)
  t845 = (((v12179 == 1) ? 0x1 : 0x0) & v12079)
  t846 = zext<?>(v14488)
  t847 = (v14489 & extract<31:0>(v12290))
  t848 = extract<63:56>(v14493)
  t849 = extract<55:48>(v14493)
  t850 = extract<47:40>(v14493)
  t851 = extract<39:32>(v14493)
  t852 = extract<31:24>(v14492)
  t853 = extract<23:16>(v14492)
  t854 = extract<15:8>(v14492)
  t855 = extract<63:56>(v14540)
  t856 = extract<55:48>(v14540)
  t857 = extract<47:40>(v14540)
  t858 = extract<39:32>(v14540)
  t859 = extract<31:24>(v14540)
  t860 = extract<23:16>(v14540)
  t861 = extract<15:8>(v14540)
  t862 = extract<63:56>(v14415)
  t863 = extract<55:48>(v14415)
  t864 = extract<47:40>(v14415)
  t865 = extract<39:32>(v14415)
  t866 = extract<31:24>(v14415)
  t867 = extract<23:16>(v14415)
  t868 = extract<15:8>(v14415)
  t869 = extract<63:56>(v14520)
  t870 = extract<55:48>(v14520)
  t871 = extract<47:40>(v14520)
  t872 = extract<39:32>(v14520)
  t873 = extract<31:24>(v14520)
  t874 = extract<23:16>(v14520)
  t875 = extract<15:8>(v14520)
  t876 = extract<63:56>(v14833)
  t877 = extract<55:48>(v14833)
  t878 = extract<47:40>(v14833)
  t879 = extract<39:32>(v14833)
  t880 = extract<31:24>(v14833)
  t881 = extract<23:16>(v14833)
  t882 = extract<15:8>(v14833)
  t883 = extract<63:56>(v14825)
  t884 = extract<55:48>(v14825)
  t885 = extract<47:40>(v14825)
  t886 = extract<39:32>(v14825)
  t887 = extract<31:24>(v14825)
  t888 = extract<23:16>(v14825)
  t889 = extract<15:8>(v14825)
  t890 = extract<63:56>(v15097)
  t891 = extract<55:48>(v15097)
  t892 = extract<47:40>(v15097)
  t893 = extract<39:32>(v15097)
  t894 = extract<31:24>(v15097)
  t895 = extract<23:16>(v15097)
  t896 = extract<15:8>(v15097)
  t897 = extract<63:56>(v15442)
  t898 = extract<55:48>(v15442)
  t899 = extract<47:40>(v15442)
  t900 = extract<39:32>(v15442)
  t901 = extract<31:24>(v15442)
  t902 = extract<23:16>(v15442)
  t903 = extract<15:8>(v15442)
  t904 = extract<63:56>(v15434)
  t905 = extract<55:48>(v15434)
  t906 = extract<47:40>(v15434)
  t907 = extract<39:32>(v15434)
  t908 = extract<31:24>(v15434)
  t909 = extract<23:16>(v15434)
  t910 = extract<15:8>(v15434)
  t911 = extract<63:56>(v15554)
  t912 = extract<55:48>(v15554)
  t913 = extract<47:40>(v15554)
  t914 = extract<39:32>(v15554)
  t915 = extract<31:24>(v15554)
  t916 = extract<23:16>(v15554)
  t917 = extract<15:8>(v15554)
  t918 = concat(v14853, v14854, v14855, v14856, v14857, v14858, v14859, v14860, v14864, v14865, v14866, v14867, v14868, v14869, v14870, v14871)
  t919 = concat(v15451, v15452, v15453, v15454, v15455, v15456, v15457, v15458, v15462, v15463, v15464, v15465, v15466, v15467, v15468, v15469)
  t920 = extract<63:56>(v15833)
  t921 = extract<55:48>(v15833)
  t922 = extract<47:40>(v15833)
  t923 = extract<39:32>(v15833)
  t924 = extract<31:24>(v15833)
  t925 = extract<23:16>(v15833)
  t926 = extract<15:8>(v15833)
  t927 = extract<63:56>(v15837)
  t928 = extract<55:48>(v15837)
  t929 = extract<47:40>(v15837)
  t930 = extract<39:32>(v15837)
  t931 = extract<31:24>(v15837)
  t932 = extract<23:16>(v15837)
  t933 = extract<15:8>(v15837)
  t934 = extract<63:56>(v15853)
  t935 = extract<55:48>(v15853)
  t936 = extract<47:40>(v15853)
  t937 = extract<39:32>(v15853)
  t938 = extract<31:24>(v15853)
  t939 = extract<23:16>(v15853)
  t940 = extract<15:8>(v15853)
  t941 = extract<63:56>(v15811)
  t942 = extract<55:48>(v15811)
  t943 = extract<47:40>(v15811)
  t944 = extract<39:32>(v15811)
  t945 = extract<31:24>(v15811)
  t946 = extract<23:16>(v15811)
  t947 = extract<15:8>(v15811)
  t948 = extract<63:56>(v15845)
  t949 = extract<55:48>(v15845)
  t950 = extract<47:40>(v15845)
  t951 = extract<39:32>(v15845)
  t952 = extract<31:24>(v15845)
  t953 = extract<23:16>(v15845)
  t954 = extract<15:8>(v15845)
  t955 = extract<7:0>(v16122)
  t956 = (0x2 * extract<7:0>(v16122))
  t957 = (0x3 * extract<7:0>(v16122))
  t958 = (0x4 * extract<7:0>(v16122))
  t959 = (0x5 * extract<7:0>(v16122))
  t960 = (0x6 * extract<7:0>(v16122))
  t961 = (0x7 * extract<7:0>(v16122))
  t962 = (0x8 * extract<7:0>(v16122))
  t963 = (0x9 * extract<7:0>(v16122))
  t964 = (0xa * extract<7:0>(v16122))
  t965 = (0xb * extract<7:0>(v16122))
  t966 = (0xc * extract<7:0>(v16122))
  t967 = (0xd * extract<7:0>(v16122))
  t968 = (0xe * extract<7:0>(v16122))
  t969 = (0xf * extract<7:0>(v16122))
  t970 = (0x10 * extract<7:0>(v16122))
  t971 = (0x11 * extract<7:0>(v16122))
  t972 = (0x12 * extract<7:0>(v16122))
  t973 = (0x13 * extract<7:0>(v16122))
  t974 = (0x14 * extract<7:0>(v16122))
  t975 = (0x15 * extract<7:0>(v16122))
  t976 = (0x16 * extract<7:0>(v16122))
  t977 = (0x17 * extract<7:0>(v16122))
  t978 = (0x18 * extract<7:0>(v16122))
  t979 = (0x19 * extract<7:0>(v16122))
  t980 = (0x1a * extract<7:0>(v16122))
  t981 = (0x1b * extract<7:0>(v16122))
  t982 = (0x1c * extract<7:0>(v16122))
  t983 = (0x1d * extract<7:0>(v16122))
  t984 = (0x1e * extract<7:0>(v16122))
  t985 = (0x1f * extract<7:0>(v16122))
  t986 = (0x20 * extract<7:0>(v16122))
  t987 = (0x21 * extract<7:0>(v16122))
  t988 = (0x22 * extract<7:0>(v16122))
  t989 = (0x23 * extract<7:0>(v16122))
  t990 = (0x24 * extract<7:0>(v16122))
  t991 = (0x25 * extract<7:0>(v16122))
  t992 = (0x26 * extract<7:0>(v16122))
  t993 = (0x27 * extract<7:0>(v16122))
  t994 = (0x28 * extract<7:0>(v16122))
  t995 = (0x29 * extract<7:0>(v16122))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809d8d57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1817300f9: mov rbp, rsp
    rbp = v2770;

    // 0x181730103: mov rsi, r12
    rsi = v2673;

    // 0x18173010d: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18173014a: mov r14, qword ptr [rsi + 0x170]
    r14 = v2411;

    // 0x181730167: mov rdx, r14
    rdx = v2878;

    // 0x181730184: mov rdx, rcx
    rdx = v2962;

    // 0x18173018b: or rdi, rdx
    rdi = v2902;

    // 0x18173018e: mov rdx, r14
    rdx = v2878;

    // 0x181730195: mov rsi, rdx
    rsi = v2982;

    // 0x1817301bc: or rdi, rdx
    rdi = v3042;

    // 0x1817301c9: mov r9, r14
    r9 = v2878;

    // 0x1817301cc: xor r9, r8
    r9 = v3056;

    // 0x1817301d3: mov rax, r9
    rax = v3067;

    // 0x1817301e5: mov rdx, r9
    rdx = v3067;

    // 0x181730204: mov r9, r14
    r9 = v2878;

    // 0x181730207: xor r9, r8
    r9 = v3128;

    // 0x18173020e: mov rax, r9
    rax = v3139;

    // 0x181730215: mov rsi, r9
    rsi = v3139;

    // 0x181730231: mov r8, rdi
    r8 = v3049;

    // 0x18173026c: mov r9, r14
    r9 = v2878;

    // 0x18173026f: xor r9, rdx
    r9 = v3250;

    // 0x181730276: mov rax, r9
    rax = v3261;

    // 0x18173027d: mov r11, r9
    r11 = v3261;

    // 0x1817302d1: mov r9, r14
    r9 = v2878;

    // 0x1817302d4: xor r9, rdx
    r9 = v3375;

    // 0x1817302db: mov rax, r9
    rax = v3386;

    // 0x1817302e2: mov r11, r9
    r11 = v3386;

    // 0x18173033b: imul r9, rcx
    r9 = v3494;

    // 0x181730342: imul r9, r12
    r9 = v3526;

    // 0x181730352: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x181730370: mov rax, r14
    rax = v2878;

    // 0x181730379: mov rdx, rax
    rdx = v3597;

    // 0x181730391: mov rdi, rcx
    rdi = v3650;

    // 0x181730398: or r10, rdi
    r10 = v3588;

    // 0x18173039b: mov rdx, r14
    rdx = v2878;

    // 0x1817303c7: mov r15, r14
    r15 = v2878;

    // 0x1817303ca: xor r15, rbx
    r15 = v3726;

    // 0x1817303d1: mov rax, r15
    rax = v3737;

    // 0x1817303dc: mov rdi, r15
    rdi = v3737;

    // 0x1817303f7: or r10, r11
    r10 = v3779;

    // 0x18173040b: mov rbx, r14
    rbx = v2878;

    // 0x18173040e: xor rbx, r11
    rbx = v3804;

    // 0x181730415: mov rax, rbx
    rax = v3815;

    // 0x18173041c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x181730423: mov r12, rbx
    r12 = v3815;

    // 0x181730452: mov rbx, r14
    rbx = v2878;

    // 0x181730455: xor rbx, r11
    rbx = v3877;

    // 0x18173045c: mov rax, rbx
    rax = v3888;

    // 0x181730463: mov r12, rbx
    r12 = v3888;

    // 0x18173048c: mov r11, r10
    r11 = v3786;

    // 0x1817304ab: mov r12, r14
    r12 = v2878;

    // 0x1817304ae: xor r12, r15
    r12 = v3980;

    // 0x1817304b5: mov rax, r12
    rax = v3991;

    // 0x1817304bc: mov r13, r12
    r13 = v3991;

    // 0x1817304fd: add rax, r11
    rax = v3956;

    // 0x181730512: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x181730520: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2398;

    // 0x18173054b: mov r10, rcx
    r10 = v4162;

    // 0x181730572: mov rsi, qword ptr [rdx + 0xb8]
    rsi = v2054;

    // 0x181730579: mov rbx, rsi
    rbx = v4224;

    // 0x181730583: neg rbx
    rbx = t1;

    // 0x18173058c: sbb r15, r15
    r15 = t2;

    // 0x1817305a0: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x1817305aa: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x1817305b5: mov r9, qword ptr [rdx + 0x78]
    r9 = v2048;

    // 0x1817305c0: mov r9, qword ptr [rdx + 0x80]
    r9 = v2049;

    // 0x1817305ce: mov r8, qword ptr [rdx + 0xc8]
    r8 = v2051;

    // 0x1817305dc: mov r11, qword ptr [rdx + 0x120]
    r11 = v2058;

    // 0x181730606: mov r11, qword ptr [rdx + 0x178]
    r11 = v2057;

    // 0x18173061b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4259;

    // 0x181730626: mov rdx, r10
    rdx = v4170;

    // 0x181730629: sub rdx, rsi
    rdx = t3;

    // 0x18173062c: mov rax, rdi
    rax = v4185;

    // 0x18173062f: sbb rax, 0
    rax = t4;

    // 0x181730633: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4206;

    // 0x18173063a: imul rax, rdi
    rax = v4413;

    // 0x181730645: imul rdx, rdi
    rdx = v4403;

    // 0x181730650: sub rbx, rdx
    rbx = t5;

    // 0x18173065a: sbb r15, rax
    r15 = t6;

    // 0x181730664: add r12, rbx
    r12 = v4453;

    // 0x18173066e: adc r13, r15
    r13 = t7;

    // 0x181730678: mov rsi, r14
    rsi = v2878;

    // 0x18173068c: mov rax, r8
    rax = v4541;

    // 0x18173068f: sub rax, r14
    rax = v4543;

    // 0x181730692: mov rdi, r14
    rdi = v2878;

    // 0x181730699: mov r9, qword ptr [rbp - 0x78]
    r9 = v3504;

    // 0x18173069d: mov r11, r9
    r11 = v4566;

    // 0x1817306a0: imul r11, rax
    r11 = v4545;

    // 0x1817306ac: add rax, rsi
    rax = v4533;

    // 0x1817306b9: mov r10, qword ptr [rbp - 0x20]
    r10 = v2805;

    // 0x1817306ed: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3557;

    // 0x1817306f5: add r13, r15
    r13 = v4642;

    // 0x1817306f8: mov r14, qword ptr [rbp - 0x50]
    r14 = v2865;

    // 0x1817306fc: imul r11, r14
    r11 = v4574;

    // 0x181730721: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2911;

    // 0x181730727: mov r15, rcx
    r15 = v4722;

    // 0x18173072e: or rbx, r15
    rbx = v4696;

    // 0x181730756: or rbx, r15
    rbx = v4786;

    // 0x181730759: mov rsi, r8
    rsi = v4541;

    // 0x18173075f: mov r15, rdx
    r15 = v4531;

    // 0x181730765: imul rsi, r9
    rsi = v4802;

    // 0x181730769: mov rdx, r9
    rdx = v4566;

    // 0x18173076f: imul rsi, r14
    rsi = v4826;

    // 0x181730780: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3597;

    // 0x18173078d: or r12, rcx
    r12 = v4840;

    // 0x181730798: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3670;

    // 0x1817307b4: or r12, rcx
    r12 = v4928;

    // 0x1817307b7: mov r11, r8
    r11 = v4541;

    // 0x1817307c5: add r11, r12
    r11 = v4952;

    // 0x1817307c8: mov rax, r10
    rax = v4596;

    // 0x1817307d6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3557;

    // 0x1817307e8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2878;

    // 0x181730802: mov r14, qword ptr [rbp - 0x10]
    r14 = v2911;

    // 0x18173080a: mov r13, r15
    r13 = v5074;

    // 0x181730811: or rbx, r13
    rbx = v5048;

    // 0x181730825: mov r9, qword ptr [rbp - 0x48]
    r9 = v2982;

    // 0x18173083d: or rbx, r13
    rbx = v5134;

    // 0x181730840: mov r13, r8
    r13 = v4541;

    // 0x181730850: imul r13, rdx
    r13 = v5150;

    // 0x181730854: mov r15, rdx
    r15 = v4824;

    // 0x18173085a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2865;

    // 0x18173085e: imul r13, rdx
    r13 = v5174;

    // 0x18173086e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3597;

    // 0x18173087b: or r12, rcx
    r12 = v5190;

    // 0x181730887: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3670;

    // 0x1817308a5: or r12, rsi
    r12 = v5273;

    // 0x1817308a8: mov rax, r8
    rax = v4541;

    // 0x1817308b1: mov r11, r10
    r11 = v5158;

    // 0x1817308b4: mov r8, qword ptr [rbp - 0x60]
    r8 = v4056;

    // 0x1817308bc: add rax, r12
    rax = v5297;

    // 0x1817308bf: mov r10, qword ptr [rbp - 0x20]
    r10 = v2805;

    // 0x1817308dd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3557;

    // 0x1817308f3: mov r13, r11
    r13 = v5305;

    // 0x1817308fd: mov r12, qword ptr [rbp - 0x58]
    r12 = v2878;

    // 0x18173091b: mov r11, rsi
    r11 = v5434;

    // 0x181730922: or rax, r11
    rax = v5410;

    // 0x181730949: or rax, r11
    rax = v5492;

    // 0x181730953: mov rsi, r9
    rsi = v5506;

    // 0x18173095c: mov r14, r13
    r14 = v5389;

    // 0x18173095f: imul rsi, r15
    rsi = v5510;

    // 0x181730966: imul rsi, rdx
    rsi = v5532;

    // 0x181730979: mov r13, qword ptr [rbp - 0x18]
    r13 = v3597;

    // 0x181730981: mov r11, rcx
    r11 = v5572;

    // 0x181730988: or rdi, r11
    rdi = v5546;

    // 0x18173099b: mov rdx, rbx
    rdx = v5248;

    // 0x1817309b2: or rdi, r11
    rdi = v5632;

    // 0x1817309bc: mov rax, rdi
    rax = v5639;

    // 0x1817309c2: mov r11, r9
    r11 = v5506;

    // 0x1817309cc: mov r9, r8
    r9 = v5307;

    // 0x1817309cf: add r11, rax
    r11 = v5659;

    // 0x181730a1a: mov r8, qword ptr [rbp - 0x28]
    r8 = v3557;

    // 0x181730a26: add rax, rdi
    rax = v5737;

    // 0x181730a29: mov rdi, r12
    rdi = v5402;

    // 0x181730a4c: or r15, rcx
    r15 = v5796;

    // 0x181730a57: mov r14, rdx
    r14 = v5613;

    // 0x181730a6e: or r15, rcx
    r15 = v5873;

    // 0x181730a89: add rbx, r15
    rbx = v5899;

    // 0x181730aae: mov r10, rdx
    r10 = v5897;

    // 0x181730ad1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3597;

    // 0x181730ad7: mov rsi, rdx
    rsi = v5997;

    // 0x181730ade: or rax, rsi
    rax = v5971;

    // 0x181730b03: or rax, rsi
    rax = v6054;

    // 0x181730b0d: mov r11, rdx
    r11 = v6075;

    // 0x181730b1a: add r11, rax
    r11 = v6091;

    // 0x181730b2d: mov rax, qword ptr [rbp - 0x10]
    rax = v2911;

    // 0x181730b3a: or r12, rax
    r12 = v6113;

    // 0x181730b4a: mov rax, qword ptr [rbp - 0x48]
    rax = v2982;

    // 0x181730b62: or r12, rax
    r12 = v6183;

    // 0x181730b65: mov rax, rdx
    rax = v6075;

    // 0x181730b6b: imul rax, qword ptr [rbp - 0x78]
    rax = v6206;

    // 0x181730b70: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4132;

    // 0x181730b94: mov r12, qword ptr [rbp - 0x20]
    r12 = v2805;

    // 0x181730ba2: mov r9, qword ptr [rbp - 0x50]
    r9 = v2865;

    // 0x181730ba6: imul rsi, r9
    rsi = v6238;

    // 0x181730bc1: mov r14, r8
    r14 = v5764;

    // 0x181730bc4: add rsi, rcx
    rsi = v6289;

    // 0x181730bc7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4224;

    // 0x181730bce: lea eax, [rcx + 0x10]
    rax = t8;

    // 0x181730bd1: and eax, 0x3fffffff
    rax = t9;

    // 0x181730bd6: mov rdx, rcx
    rdx = v6311;

    // 0x181730bd9: mov r8, rcx
    r8 = v6311;

    // 0x181730bdc: shr rdx, 0x1e
    rdx = t10;

    // 0x181730be5: setb cl
    rcx = t11;

    // 0x181730be8: add edx, ecx
    rdx = t12;

    // 0x181730bea: mov rdi, rdx
    rdi = v6353;

    // 0x181730bed: shl rdi, 0x1e
    rdi = t13;

    // 0x181730bf1: or rax, rdi
    rax = t14;

    // 0x181730bf4: mov rdi, r8
    rdi = v6326;

    // 0x181730bf7: shr rdi, 0x3c
    rdi = t15;

    // 0x181730c01: sete dl
    rdx = t16;

    // 0x181730c04: and cl, dl
    rcx = t17;

    // 0x181730c06: add cl, dil
    rcx = t18;

    // 0x181730c13: and rdi, rax
    rdi = t19;

    // 0x181730c16: movzx eax, cl
    rax = t20;

    // 0x181730c19: shl rax, 0x3c
    rax = t21;

    // 0x181730c1d: or rdi, rax
    rdi = t22;

    // 0x181730c24: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4162;

    // 0x181730c2b: sub rcx, rdi
    rcx = t23;

    // 0x181730c2e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4185;

    // 0x181730c35: sbb rdx, r8
    rdx = t24;

    // 0x181730c38: imul rdx, r9
    rdx = v6460;

    // 0x181730c3c: imul rcx, r9
    rcx = v6450;

    // 0x181730c40: mov rax, rcx
    rax = v6472;

    // 0x181730c43: mov r15, rcx
    r15 = v6472;

    // 0x181730c46: add rax, rdi
    rax = t25;

    // 0x181730c49: mov rcx, rdx
    rcx = v6468;

    // 0x181730c4c: mov r13, rdx
    r13 = v6468;

    // 0x181730c4f: adc rcx, r8
    rcx = t26;

    // 0x181730c52: mov rdx, rdi
    rdx = v6430;

    // 0x181730c55: neg rdx
    rdx = t27;

    // 0x181730c58: mov r10, qword ptr [rbp - 0x58]
    r10 = v2878;

    // 0x181730c5c: sbb r10, r8
    r10 = t28;

    // 0x181730c63: add rdx, qword ptr [rbp - 0x88]
    rdx = t29;

    // 0x181730c6e: adc r10, 0
    r10 = t30;

    // 0x181730c82: mov r8, rdx
    r8 = v6522;

    // 0x181730c85: sub r8, r15
    r8 = t31;

    // 0x181730c88: sbb r10, r13
    r10 = t32;

    // 0x181730c93: add r8, rax
    r8 = v6480;

    // 0x181730c96: adc r10, rcx
    r10 = t33;

    // 0x181730ca3: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4330;

    // 0x181730caa: mov r15, r9
    r15 = v6625;

    // 0x181730cad: xor r15, rbx
    r15 = t34;

    // 0x181730cb0: imul r15, rbx
    r15 = t35;

    // 0x181730cb4: mov rdi, r15
    rdi = v6636;

    // 0x181730cb7: shr rdi, 0x3c
    rdi = t36;

    // 0x181730cc0: mov r14, r15
    r14 = v6636;

    // 0x181730cc5: shr r14, cl
    r14 = t37;

    // 0x181730cc8: mov ecx, edi
    rcx = t38;

    // 0x181730cca: shr r14, cl
    r14 = t39;

    // 0x181730ce4: mov r13, r9
    r13 = v6625;

    // 0x181730ce7: xor r13, r11
    r13 = t40;

    // 0x181730cea: imul r13, r11
    r13 = t41;

    // 0x181730cee: mov rdi, r13
    rdi = v6711;

    // 0x181730cf1: shr rdi, 0x3c
    rdi = t42;

    // 0x181730cf5: mov rdx, r13
    rdx = v6711;

    // 0x181730cfa: shr rdx, cl
    rdx = t43;

    // 0x181730cfd: mov ecx, edi
    rcx = t44;

    // 0x181730cff: shr rdx, cl
    rdx = t45;

    // 0x181730d02: xor r14, r15
    r14 = t46;

    // 0x181730d05: imul r14, rbx
    r14 = t47;

    // 0x181730d09: xor rdx, r13
    rdx = t48;

    // 0x181730d0c: imul rdx, r11
    rdx = t49;

    // 0x181730d10: xor r14, rdx
    r14 = t50;

    // 0x181730d1d: mov r13, r9
    r13 = v6625;

    // 0x181730d20: xor r13, r15
    r13 = t51;

    // 0x181730d23: imul r13, r15
    r13 = t52;

    // 0x181730d27: mov rdi, r13
    rdi = v6785;

    // 0x181730d2a: shr rdi, 0x3c
    rdi = t53;

    // 0x181730d2e: mov r11, r13
    r11 = v6785;

    // 0x181730d33: shr r11, cl
    r11 = t54;

    // 0x181730d36: mov ecx, edi
    rcx = t55;

    // 0x181730d38: shr r11, cl
    r11 = t56;

    // 0x181730d45: add rbx, r14
    rbx = t57;

    // 0x181730d48: xor r11, r13
    r11 = t58;

    // 0x181730d4b: imul r11, r15
    r11 = t59;

    // 0x181730d4f: xor r11, rdx
    r11 = t60;

    // 0x181730d5c: mov r15, r9
    r15 = v6625;

    // 0x181730d5f: xor r15, r14
    r15 = t61;

    // 0x181730d62: imul r15, r14
    r15 = t62;

    // 0x181730d66: mov rdi, r15
    rdi = v6858;

    // 0x181730d69: shr rdi, 0x3c
    rdi = t63;

    // 0x181730d6d: mov r13, r15
    r13 = v6858;

    // 0x181730d72: shr r13, cl
    r13 = t64;

    // 0x181730d75: mov ecx, edi
    rcx = t65;

    // 0x181730d77: shr r13, cl
    r13 = t66;

    // 0x181730d84: xor rcx, r11
    rcx = t67;

    // 0x181730d87: xor r13, r15
    r13 = t68;

    // 0x181730d8a: imul r13, r14
    r13 = t69;

    // 0x181730d8e: xor r13, rdx
    r13 = t70;

    // 0x181730d9b: xor rdi, r13
    rdi = t71;

    // 0x181730da1: or rdi, rcx
    rdi = t72;

    // 0x181730da4: sete r11b
    r11 = t73;

    // 0x181730db2: mov rcx, r9
    rcx = v6625;

    // 0x181730db5: xor rcx, r14
    rcx = t74;

    // 0x181730db8: imul rcx, r14
    rcx = t75;

    // 0x181730dbc: mov rdi, rcx
    rdi = v6955;

    // 0x181730dbf: shr rdi, 0x3c
    rdi = t76;

    // 0x181730dc3: mov r15, rcx
    r15 = v6955;

    // 0x181730dc6: mov r9, rcx
    r9 = v6955;

    // 0x181730dcb: shr r15, cl
    r15 = t77;

    // 0x181730dce: mov ecx, edi
    rcx = t78;

    // 0x181730dd0: shr r15, cl
    r15 = t79;

    // 0x181730dd3: xor r15, r9
    r15 = t80;

    // 0x181730dd6: imul r15, r14
    r15 = t81;

    // 0x181730dda: xor r15, rdx
    r15 = t82;

    // 0x181730def: sete al
    rax = t83;

    // 0x181730df2: and eax, r11d
    rax = t84;

    // 0x181730df5: mov r14, rax
    r14 = v7024;

    // 0x181730e06: mov r13, qword ptr [rbp - 0x58]
    r13 = v2878;

    // 0x181730e0a: mov r9, r13
    r9 = v7046;

    // 0x181730e0d: xor r9, rdx
    r9 = v7044;

    // 0x181730e14: mov rax, r9
    rax = v7057;

    // 0x181730e1b: mov rdi, r9
    rdi = v7057;

    // 0x181730e1e: mov r15b, byte ptr [rbp - 0x34]
    r15 = t85;

    // 0x181730e22: mov ecx, r15d
    rcx = t86;

    // 0x181730e3e: mov r9, r13
    r9 = v7046;

    // 0x181730e41: xor r9, rdx
    r9 = v7104;

    // 0x181730e48: mov rax, r9
    rax = v7115;

    // 0x181730e4f: mov r11, r9
    r11 = v7115;

    // 0x181730e52: mov ecx, r15d
    rcx = t87;

    // 0x181730e64: imul rbx, r14
    rbx = t88;

    // 0x181730e6c: mov r12, qword ptr [rbp - 0x50]
    r12 = v2865;

    // 0x181730e80: sub rdx, rbx
    rdx = t89;

    // 0x181730e8a: imul rdx, rax
    rdx = v7188;

    // 0x181730ea5: setne bl
    rbx = t90;

    // 0x181730eb5: mov r11, r13
    r11 = v7046;

    // 0x181730eb8: xor r11, r9
    r11 = v7246;

    // 0x181730ebf: mov rax, r11
    rax = v7257;

    // 0x181730ec6: mov r14, r11
    r14 = v7257;

    // 0x181730ec9: mov ecx, r15d
    rcx = t91;

    // 0x181730ed4: movq xmm0, r10
    zmm0 = t92;

    // 0x181730ed9: movq xmm1, r8
    zmm1 = t93;

    // 0x181730efc: punpcklqdq xmm1, xmm0
    zmm1 = t94;

    // 0x181730f12: mov r9, r13
    r9 = v7046;

    // 0x181730f15: xor r9, r8
    r9 = v7344;

    // 0x181730f1c: mov rax, r9
    rax = v7355;

    // 0x181730f23: mov r10, r9
    r10 = v7355;

    // 0x181730f26: mov ecx, r15d
    rcx = t95;

    // 0x181730f88: mov r10, r13
    r10 = v7046;

    // 0x181730f8b: xor r10, r8
    r10 = v7496;

    // 0x181730f92: mov rax, r10
    rax = v7507;

    // 0x181730f99: mov r12, r10
    r12 = v7507;

    // 0x181730f9c: mov ecx, r15d
    rcx = t96;

    // 0x181730fad: mov rcx, rax
    rcx = v7543;

    // 0x181730fc2: add rdx, qword ptr [rbp - 0x10]
    rdx = t97;

    // 0x181730fc6: mov rax, r12
    rax = v7574;

    // 0x181730fc9: sub rax, rdx
    rax = t98;

    // 0x181730fd6: add r9, rax
    r9 = t99;

    // 0x181730fd9: imul r9, rcx
    r9 = v7601;

    // 0x181730fe7: sub r11, rdx
    r11 = t100;

    // 0x181730fea: sub r11, r9
    r11 = t101;

    // 0x181730ff7: mov rsi, r13
    rsi = v7046;

    // 0x181730ffa: xor rsi, rdi
    rsi = v7631;

    // 0x181731001: mov rax, rsi
    rax = v7642;

    // 0x181731008: mov r10, rsi
    r10 = v7642;

    // 0x181731027: mov r15, r13
    r15 = v7046;

    // 0x18173102a: xor r15, rbx
    r15 = v7684;

    // 0x181731031: mov rax, r15
    rax = v7695;

    // 0x181731038: mov rsi, r15
    rsi = v7695;

    // 0x181731051: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3557;

    // 0x18173108a: mov rbx, r13
    rbx = v7046;

    // 0x18173108d: xor rbx, r10
    rbx = v7806;

    // 0x181731094: mov rax, rbx
    rax = v7817;

    // 0x18173109b: mov r15, rbx
    r15 = v7817;

    // 0x1817310d5: mov rax, r13
    rax = v7046;

    // 0x1817310d8: mov r8, r13
    r8 = v7046;

    // 0x1817310db: xor rax, r15
    rax = v7896;

    // 0x1817310e2: mov rdi, rax
    rdi = v7909;

    // 0x1817310e9: mov r13, rax
    r13 = v7909;

    // 0x181731123: mov r15, rax
    r15 = v7990;

    // 0x181731130: xor r8, rdi
    r8 = v7999;

    // 0x181731137: mov rax, r8
    rax = v8008;

    // 0x18173113e: mov r13, r8
    r13 = v8008;

    // 0x181731156: sub r13, rdx
    r13 = t102;

    // 0x181731159: sub r13, r9
    r13 = t103;

    // 0x18173115c: sub r13, r11
    r13 = v8067;

    // 0x181731169: add rax, r13
    rax = t104;

    // 0x18173116c: add rdx, qword ptr [rbp - 0x118]
    rdx = t105;

    // 0x181731173: add rdx, r9
    rdx = t106;

    // 0x181731176: add rdx, r11
    rdx = v8101;

    // 0x181731183: add rcx, rdx
    rcx = t107;

    // 0x181731186: mov r8, r15
    r8 = v7997;

    // 0x181731194: add rcx, rax
    rcx = v8119;

    // 0x18173119e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4304;

    // 0x1817311a5: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4343;

    // 0x1817311ac: sub rsi, rdx
    rsi = t108;

    // 0x1817311b1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7317;

    // 0x1817311c2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7454;

    // 0x1817311cb: mov rax, qword ptr [rbp - 0x198]
    rax = v3226;

    // 0x1817311d2: or rax, qword ptr [rbp - 0x1a0]
    rax = v2824;

    // 0x1817311d9: or rax, qword ptr [rbp - 0x190]
    rax = v3351;

    // 0x1817311e0: or rax, qword ptr [rbp - 0x188]
    rax = v3468;

    // 0x1817311e7: or r8, qword ptr [rbp - 0x10]
    r8 = v7754;

    // 0x1817311eb: or rax, r8
    rax = v8225;

    // 0x1817311ee: or rax, rdi
    rax = v8195;

    // 0x1817311f5: add rax, rdx
    rax = v8163;

    // 0x1817311f8: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2673;

    // 0x181731211: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x181731235: mov r9, qword ptr [rbp - 0x48]
    r9 = v7196;

    // 0x181731239: imul rsi, r9
    rsi = v8312;

    // 0x181731240: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4317;

    // 0x181731247: sub rdx, rsi
    rdx = t109;

    // 0x181731254: add rax, rdx
    rax = t110;

    // 0x181731257: mov r10, qword ptr [rbp - 0x40]
    r10 = v7543;

    // 0x18173125b: imul rax, r10
    rax = v8346;

    // 0x18173126f: sub rdx, rax
    rdx = t111;

    // 0x18173127c: add rdi, rdx
    rdi = t112;

    // 0x18173127f: add rax, rsi
    rax = t113;

    // 0x18173128c: add rdx, rax
    rdx = t114;

    // 0x181731293: add rdx, rdi
    rdx = v8405;

    // 0x18173129d: mov rax, qword ptr [rbp - 0x58]
    rax = v2878;

    // 0x1817312a1: mov r15, qword ptr [rbp - 0x60]
    r15 = v6430;

    // 0x1817312a5: sub rax, r15
    rax = t115;

    // 0x1817312a8: mov rdx, r10
    rdx = v8354;

    // 0x1817312ae: imul rdx, rax
    rdx = v8440;

    // 0x1817312b2: mov rax, qword ptr [rbp - 0xd8]
    rax = v4224;

    // 0x1817312b9: mov r14, rax
    r14 = v8461;

    // 0x1817312bc: sub r14, r15
    r14 = t116;

    // 0x1817312bf: sub r14, rdx
    r14 = t117;

    // 0x1817312c2: add rdx, r15
    rdx = t118;

    // 0x1817312c9: add r14, rdx
    r14 = v8481;

    // 0x1817312cc: mov r9, qword ptr [rbp - 0x148]
    r9 = v4369;

    // 0x1817312d3: sub r9, r15
    r9 = t115;

    // 0x1817312d6: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4356;

    // 0x1817312dd: sbb rdi, rax
    rdi = t119;

    // 0x1817312e0: mov r11, rax
    r11 = v8461;

    // 0x181731308: mov rax, qword ptr [rbp - 0x110]
    rax = v4206;

    // 0x181731312: imul rdi, rax
    rdi = v8513;

    // 0x181731316: mul r9
    rax = v8503;
    rdx = t120;

    // 0x181731319: add rdx, rdi
    rdx = t121;

    // 0x18173131c: add r15, rax
    r15 = t122;

    // 0x18173131f: mov r10, rdx
    r10 = v8593;

    // 0x181731322: adc r10, r11
    r10 = t123;

    // 0x181731325: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3557;

    // 0x181731345: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6522;

    // 0x181731349: sub rcx, rax
    rcx = t124;

    // 0x18173134c: mov rax, qword ptr [rbp - 0x68]
    rax = v6541;

    // 0x181731350: sbb rax, rdx
    rax = t125;

    // 0x181731362: add rcx, r15
    rcx = v8601;

    // 0x181731369: adc rax, r10
    rax = t126;

    // 0x18173136c: mov rcx, rax
    rcx = v8720;

    // 0x181731379: mov r10, qword ptr [rbp - 0x58]
    r10 = v2878;

    // 0x18173138b: mov rax, r10
    rax = v8732;

    // 0x181731392: mov r11, qword ptr [rbp - 0x128]
    r11 = v5737;

    // 0x181731399: add r11, rax
    r11 = v8746;

    // 0x18173139c: mov r15, qword ptr [rbp - 0x48]
    r15 = v7196;

    // 0x1817313a0: imul r11, r15
    r11 = v8748;

    // 0x1817313a4: add rdx, r11
    rdx = v8758;

    // 0x1817313bb: mov r13, qword ptr [rbp - 0x40]
    r13 = v7543;

    // 0x1817313bf: imul r9, r13
    r9 = v8781;

    // 0x1817313cd: add rax, rdx
    rax = v8811;

    // 0x1817313d0: mov r9, qword ptr [rbp - 0x158]
    r9 = v4438;

    // 0x1817313d7: add r9, qword ptr [rbp - 0xd8]
    r9 = t127;

    // 0x1817313de: mov r11, qword ptr [rbp - 0x168]
    r11 = v4423;

    // 0x1817313e5: adc r11, 0
    r11 = t128;

    // 0x1817313e9: mov r8, qword ptr [rbp - 0x160]
    r8 = v4510;

    // 0x1817313f0: imul r8, rsi
    r8 = v8859;

    // 0x1817313f4: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4491;

    // 0x1817313fb: imul rdx, rsi
    rdx = v8865;

    // 0x1817313ff: add r9, rdx
    r9 = t129;

    // 0x181731402: mov r14, r9
    r14 = v8871;

    // 0x181731405: mov r9, rdx
    r9 = v8867;

    // 0x181731408: adc r11, r8
    r11 = t130;

    // 0x18173140b: mov rbx, r11
    rbx = v8883;

    // 0x18173140e: mov r11, r8
    r11 = v8861;

    // 0x181731411: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x18173141f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4453;

    // 0x181731426: add rsi, r10
    rsi = v8908;

    // 0x181731429: mov r8, qword ptr [rbp - 0x180]
    r8 = v4472;

    // 0x181731430: adc r8, 0
    r8 = t131;

    // 0x181731434: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8701;

    // 0x18173143f: sub rsi, r9
    rsi = t132;

    // 0x181731442: sbb r8, r11
    r8 = t133;

    // 0x181731454: add rsi, r14
    rsi = v8879;

    // 0x181731457: adc r8, rbx
    r8 = t134;

    // 0x181731483: mov r12, rdx
    r12 = v8895;

    // 0x181731490: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7024;

    // 0x181731494: imul rax, rcx
    rax = t135;

    // 0x1817314a2: imul rsi, rcx
    rsi = t136;

    // 0x1817314b0: add rdx, rsi
    rdx = t137;

    // 0x1817314b3: imul rdx, r15
    rdx = v9061;

    // 0x1817314b7: sub rsi, rdx
    rsi = t138;

    // 0x1817314c4: add rdi, rsi
    rdi = t139;

    // 0x1817314c7: imul rdi, r13
    rdi = v9083;

    // 0x1817314cb: sub rsi, rdi
    rsi = t140;

    // 0x1817314d8: add r8, rsi
    r8 = t141;

    // 0x1817314e0: sub rsi, r8
    rsi = v9095;

    // 0x1817314ed: add r9, rsi
    r9 = t142;

    // 0x1817314f8: add rax, qword ptr [rbp - 0x108]
    rax = t143;

    // 0x1817314ff: add rax, rdx
    rax = t144;

    // 0x181731502: add rax, rdi
    rax = t145;

    // 0x181731505: add rax, r8
    rax = v9155;

    // 0x181731508: add rax, r9
    rax = v9163;

    // 0x181731515: add rdx, rax
    rdx = t146;

    // 0x181731518: add rdx, qword ptr [rbp - 0xd0]
    rdx = t147;

    // 0x181731526: pop rbp
    rbp = v2057;

    // 0x18126442b: mov rbp, rsp
    rbp = v9210;

    // 0x181264435: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8831;

    // 0x18126443d: mov r13, qword ptr [r12 + 0x198]
    r13 = v9024;

    // 0x18126447c: mov rax, rdx
    rax = v9232;

    // 0x18126448b: mov rcx, rax
    rcx = v9298;

    // 0x18126448e: mov r14, rax
    r14 = v9298;

    // 0x1812644aa: mov rdi, rcx
    rdi = v9386;

    // 0x1812644b1: or rdx, rdi
    rdx = v9324;

    // 0x1812644b4: mov rsi, r14
    rsi = v9333;

    // 0x1812644ed: mov r11, r14
    r11 = v9333;

    // 0x1812644f0: xor r11, r10
    r11 = v9477;

    // 0x1812644f7: mov rax, r11
    rax = v9488;

    // 0x181264509: mov r9, r11
    r9 = v9488;

    // 0x18126450f: shr r9, cl
    r9 = v9518;

    // 0x181264517: or rdx, rdi
    rdx = v9470;

    // 0x181264524: mov r15, r14
    r15 = v9333;

    // 0x181264527: xor r15, rbx
    r15 = v9545;

    // 0x18126452e: mov rax, r15
    rax = v9556;

    // 0x181264535: mov rdi, r15
    rdi = v9556;

    // 0x18126453b: shr rdi, cl
    rdi = v9569;

    // 0x18126455e: mov r11, r14
    r11 = v9333;

    // 0x181264561: xor r11, r10
    r11 = v9618;

    // 0x181264568: mov rax, r11
    rax = v9629;

    // 0x18126456f: mov rbx, r11
    rbx = v9629;

    // 0x181264579: shr rbx, cl
    rbx = v9642;

    // 0x1812645ac: mov r10, rdx
    r10 = v9538;

    // 0x1812645c4: mov r15, r14
    r15 = v9333;

    // 0x1812645c7: xor r15, r11
    r15 = v9730;

    // 0x1812645ce: mov rax, r15
    rax = v9741;

    // 0x1812645d5: mov rsi, r12
    rsi = v9043;

    // 0x1812645d8: mov r12, r15
    r12 = v9741;

    // 0x1812645de: shr r12, cl
    r12 = v9756;

    // 0x18126460e: mov rdi, rax
    rdi = v9815;

    // 0x181264618: mov r9, rcx
    r9 = v9808;

    // 0x181264622: add rdi, r10
    rdi = v9706;

    // 0x181264625: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9283;

    // 0x181264644: mov r11, qword ptr [rsi + 0xc0]
    r11 = v2398;

    // 0x18126466d: sub r10, rdi
    r10 = v9909;

    // 0x181264681: add rdx, rdi
    rdx = v9854;

    // 0x1812646aa: mov rdi, qword ptr [rsi + 0x178]
    rdi = v2057;

    // 0x1812646b1: mov r15, rsi
    r15 = v9754;

    // 0x1812646bb: mov rsi, r14
    rsi = v9333;

    // 0x1812646be: sub rsi, rdi
    rsi = t148;

    // 0x1812646c5: add rsi, rdi
    rsi = v9991;

    // 0x1812646cc: mov rdi, r14
    rdi = v9333;

    // 0x1812646d2: mov r10, rax
    r10 = v9815;

    // 0x1812646d5: sub r10, r14
    r10 = v10049;

    // 0x1812646dc: add r10, rdi
    r10 = v10041;

    // 0x1812646fa: sub rdi, r10
    rdi = v10095;

    // 0x18126470e: mov r9, r8
    r9 = v9875;

    // 0x181264711: add rbx, r10
    rbx = v10071;

    // 0x181264721: mov rsi, qword ptr [r15 + 0x50]
    rsi = v2234;

    // 0x18126472c: mov r10, r14
    r10 = v9333;

    // 0x18126475d: add rsi, r15
    rsi = v10195;

    // 0x181264767: lea rsi, [rdx + rbp]
    rsi = v9222;

    // 0x181264785: lea rsi, [rbx + rbp]
    rsi = v9222;

    // 0x1812647b3: mov r13, qword ptr [rbp - 0x10]
    r13 = v9335;

    // 0x1812647bb: mov r12, r15
    r12 = v10355;

    // 0x1812647c2: or rsi, r12
    rsi = v10329;

    // 0x1812647d6: mov r10, qword ptr [rbp - 0x88]
    r10 = v9412;

    // 0x1812647f1: or rsi, r12
    rsi = v10415;

    // 0x1812647f4: mov rcx, rax
    rcx = v9815;

    // 0x181264801: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9808;

    // 0x18126480c: mov rdi, rcx
    rdi = v10452;

    // 0x181264816: mov r15, qword ptr [rbp - 0xf8]
    r15 = v9253;

    // 0x18126481d: or r15, r9
    r15 = v10469;

    // 0x181264827: mov rcx, r9
    rcx = v10478;

    // 0x18126482d: sub rcx, rdi
    rcx = v10482;

    // 0x181264830: imul rcx, r15
    rcx = v10490;

    // 0x181264838: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9234;

    // 0x18126485b: mov rcx, r13
    rcx = v10353;

    // 0x181264869: or rdi, r12
    rdi = v10540;

    // 0x181264876: mov r13, r10
    r13 = v10396;

    // 0x181264889: or rdi, r12
    rdi = v10619;

    // 0x181264890: mov r12, rax
    r12 = v9815;

    // 0x18126489e: mov r10, r9
    r10 = v10478;

    // 0x1812648a4: sub r10, r12
    r10 = v10671;

    // 0x1812648a7: imul r10, r15
    r10 = v10679;

    // 0x1812648d7: mov r12, rcx
    r12 = v10752;

    // 0x1812648de: or rdi, r12
    rdi = v10704;

    // 0x1812648f4: mov rcx, rdi
    rcx = v10769;

    // 0x1812648fe: or rcx, r12
    rcx = v10809;

    // 0x181264912: add rax, rcx
    rax = v10853;

    // 0x181264926: mov r10, qword ptr [rbp - 0x98]
    r10 = v9283;

    // 0x181264931: sub rcx, rax
    rcx = v10878;

    // 0x181264941: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9875;

    // 0x18126494c: add rdi, rax
    rdi = v10888;

    // 0x181264954: mov r15, r14
    r15 = v9333;

    // 0x181264957: lea rcx, [r14 + rax]
    rcx = v10924;

    // 0x181264968: lea rcx, [rdi + rbp]
    rcx = v9222;

    // 0x18126497d: mov r13, qword ptr [rbp - 0x28]
    r13 = v9989;

    // 0x181264999: mov r11, r14
    r11 = v9333;

    // 0x1812649ae: mov rdi, qword ptr [rbp - 0x128]
    rdi = v10144;

    // 0x1812649cc: add rax, r11
    rax = v11050;

    // 0x1812649e3: add rsi, rax
    rsi = v11083;

    // 0x181264a22: sub r9, rax
    r9 = v11162;

    // 0x181264a3f: mov r12, qword ptr [rbp - 0xf0]
    r12 = v9754;

    // 0x181264a46: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v8493;

    // 0x181264a4e: mov r9, rdi
    r9 = v11199;

    // 0x181264a51: sub r9, r11
    r9 = t149;

    // 0x181264a54: add r9, rsi
    r9 = t150;

    // 0x181264a5b: sub r9, rax
    r9 = v11211;

    // 0x181264a5e: sub r9, rcx
    r9 = v11223;

    // 0x181264a6b: add rsi, r9
    rsi = t151;

    // 0x181264a6e: add r11, rax
    r11 = v11150;

    // 0x181264a71: add r11, rcx
    r11 = v11249;

    // 0x181264a78: add r11, rsi
    r11 = v11257;

    // 0x181264a7f: lea eax, [rdi + 0x10]
    rax = t152;

    // 0x181264a82: and eax, 0x7ffffff
    rax = t153;

    // 0x181264a87: mov rcx, rdi
    rcx = v11199;

    // 0x181264a8a: shr rcx, 0x1b
    rcx = t154;

    // 0x181264a93: setb sil
    rsi = t155;

    // 0x181264a97: add ecx, esi
    rcx = t156;

    // 0x181264a99: mov r9, rcx
    r9 = v11326;

    // 0x181264a9c: shl r9, 0x1b
    r9 = t157;

    // 0x181264aa0: or rax, r9
    rax = t158;

    // 0x181264aa3: mov r9, rdi
    r9 = v11199;

    // 0x181264aa6: shr r9, 0x36
    r9 = t159;

    // 0x181264ab3: sete r11b
    r11 = t160;

    // 0x181264ab7: and r11d, esi
    r11 = t161;

    // 0x181264aba: add r11d, r9d
    r11 = t162;

    // 0x181264ac7: and rcx, rax
    rcx = t163;

    // 0x181264aca: shl r11, 0x36
    r11 = t164;

    // 0x181264ace: or rcx, r11
    rcx = t165;

    // 0x181264ad1: mov r11, rcx
    r11 = v11408;

    // 0x181264ad4: neg r11
    r11 = t166;

    // 0x181264ad7: sbb r15, rdi
    r15 = t167;

    // 0x181264ada: add r11, qword ptr [rbp - 0x120]
    r11 = t168;

    // 0x181264ae8: adc r15, 0
    r15 = t169;

    // 0x181264af0: mov rsi, r15
    rsi = v11452;

    // 0x181264afb: mov rax, r11
    rax = v11477;

    // 0x181264afe: add rax, rcx
    rax = v11408;

    // 0x181264b01: mov r8, rcx
    r8 = v11408;

    // 0x181264b0b: mov rcx, rsi
    rcx = v11473;

    // 0x181264b0e: adc rcx, rdi
    rcx = t170;

    // 0x181264b11: mov r9, rdi
    r9 = v11199;

    // 0x181264b21: mov r10, rdx
    r10 = v10513;

    // 0x181264b50: sub r15, r8
    r15 = t171;

    // 0x181264b53: mov r13, r14
    r13 = v11561;

    // 0x181264b56: sbb r13, r9
    r13 = t172;

    // 0x181264b59: mov rdi, r12
    rdi = v11197;

    // 0x181264b5c: mov r12, qword ptr [r12]
    r12 = v8144;

    // 0x181264b67: mov r8, qword ptr [rdi + 0x78]
    r8 = v8250;

    // 0x181264b6f: mov r8, qword ptr [rdi + 0x80]
    r8 = v8417;

    // 0x181264b7d: mov r8, qword ptr [rdi + 0x120]
    r8 = v2058;

    // 0x181264b8b: mov r14, qword ptr [rdi + 0x148]
    r14 = v8728;

    // 0x181264b96: mov r14, qword ptr [rdi + 0x140]
    r14 = v8928;

    // 0x181264bc0: mov r12, qword ptr [rdi + 0x188]
    r12 = v8984;

    // 0x181264bce: mov r12, qword ptr [rdi + 0x180]
    r12 = v8976;

    // 0x181264bdc: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10020;

    // 0x181264be0: mov r8, qword ptr [rbp - 0x38]
    r8 = v10239;

    // 0x181264be4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10277;

    // 0x181264bec: sub r15, r11
    r15 = v11580;

    // 0x181264bef: sbb r13, rsi
    r13 = t173;

    // 0x181264bf2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10218;

    // 0x181264bf9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10294;

    // 0x181264c04: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9989;

    // 0x181264c10: add r15, rax
    r15 = v11483;

    // 0x181264c17: adc r13, rcx
    r13 = t174;

    // 0x181264c28: mov rdi, r9
    rdi = v11514;

    // 0x181264c2b: mov rax, r9
    rax = v11514;

    // 0x181264c2e: xor rax, r12
    rax = t175;

    // 0x181264c31: imul rax, r12
    rax = t176;

    // 0x181264c35: mov rsi, rax
    rsi = v11839;

    // 0x181264c38: shr rsi, 0x3c
    rsi = t177;

    // 0x181264c45: mov r8, rax
    r8 = v11839;

    // 0x181264c4a: shr r8, cl
    r8 = t178;

    // 0x181264c4d: mov ecx, esi
    rcx = t179;

    // 0x181264c4f: shr r8, cl
    r8 = t180;

    // 0x181264c52: xor r8, rax
    r8 = t181;

    // 0x181264c5f: mov r11, rdi
    r11 = v11828;

    // 0x181264c62: mov r14, rdi
    r14 = v11828;

    // 0x181264c65: xor r11, r9
    r11 = t182;

    // 0x181264c68: imul r11, r9
    r11 = t183;

    // 0x181264c6c: mov rsi, r11
    rsi = v11910;

    // 0x181264c6f: shr rsi, 0x3c
    rsi = t184;

    // 0x181264c73: mov rdx, r11
    rdx = v11910;

    // 0x181264c78: shr rdx, cl
    rdx = t185;

    // 0x181264c7b: mov ecx, esi
    rcx = t186;

    // 0x181264c7d: shr rdx, cl
    rdx = t187;

    // 0x181264c80: imul r8, r12
    r8 = t188;

    // 0x181264c8e: mov rax, rdi
    rax = v11828;

    // 0x181264c91: xor rax, r12
    rax = t189;

    // 0x181264c94: imul rax, r12
    rax = t190;

    // 0x181264c98: mov rdi, rax
    rdi = v11959;

    // 0x181264c9b: shr rdi, 0x3c
    rdi = t191;

    // 0x181264c9f: mov rsi, rax
    rsi = v11959;

    // 0x181264ca4: shr rsi, cl
    rsi = t192;

    // 0x181264ca7: mov ecx, edi
    rcx = t193;

    // 0x181264ca9: shr rsi, cl
    rsi = t194;

    // 0x181264cac: xor rdx, r11
    rdx = t195;

    // 0x181264caf: imul rdx, r9
    rdx = t196;

    // 0x181264cb3: xor rsi, rax
    rsi = t197;

    // 0x181264cb6: imul rsi, r12
    rsi = t198;

    // 0x181264cba: xor r8, rdx
    r8 = t199;

    // 0x181264cce: add r15, r8
    r15 = t200;

    // 0x181264cd1: xor rsi, rdx
    rsi = t201;

    // 0x181264ce3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10422;

    // 0x181264cea: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10452;

    // 0x181264cf1: lea rdi, [rsi + rcx]
    rdi = v12067;

    // 0x181264cf5: sete al
    rax = t202;

    // 0x181264d0c: mov r11, r14
    r11 = v11901;

    // 0x181264d0f: xor r11, r8
    r11 = t203;

    // 0x181264d12: imul r11, r8
    r11 = t204;

    // 0x181264d16: mov rsi, r11
    rsi = v12104;

    // 0x181264d19: shr rsi, 0x3c
    rsi = t205;

    // 0x181264d1d: mov r12, r11
    r12 = v12104;

    // 0x181264d22: shr r12, cl
    r12 = t206;

    // 0x181264d25: mov ecx, esi
    rcx = t207;

    // 0x181264d27: shr r12, cl
    r12 = t208;

    // 0x181264d2a: mov rcx, qword ptr [rbp - 8]
    rcx = v10498;

    // 0x181264d2e: mov sil, byte ptr [rbp - 0x80]
    rsi = t209;

    // 0x181264d36: xor r12, r11
    r12 = t210;

    // 0x181264d39: imul r12, r8
    r12 = t211;

    // 0x181264d3d: xor r12, rdx
    r12 = t212;

    // 0x181264d4f: sete sil
    rsi = t213;

    // 0x181264d53: mov r9d, esi
    r9 = t214;

    // 0x181264d66: mov r8, r14
    r8 = v11901;

    // 0x181264d69: xor r8, rdi
    r8 = t215;

    // 0x181264d6c: imul r8, rdi
    r8 = t216;

    // 0x181264d70: mov rsi, r8
    rsi = v12204;

    // 0x181264d73: shr rsi, 0x3c
    rsi = t217;

    // 0x181264d77: mov r11, r8
    r11 = v12204;

    // 0x181264d7c: shr r11, cl
    r11 = t218;

    // 0x181264d7f: mov ecx, esi
    rcx = t219;

    // 0x181264d81: shr r11, cl
    r11 = t220;

    // 0x181264d84: xor r11, r8
    r11 = t221;

    // 0x181264d87: imul r11, rdi
    r11 = t222;

    // 0x181264d8b: xor r11, rdx
    r11 = t223;

    // 0x181264d8e: and r9d, eax
    r9 = t224;

    // 0x181264d91: mov r12d, r9d
    r12 = t224;

    // 0x181264daa: sete al
    rax = t225;

    // 0x181264dad: mov r9d, eax
    r9 = t226;

    // 0x181264dbd: mov r13, qword ptr [rbp - 0x118]
    r13 = v9333;

    // 0x181264dc4: mov rdi, r13
    rdi = v12304;

    // 0x181264dc7: xor rdi, rdx
    rdi = v12302;

    // 0x181264dce: mov rsi, rdi
    rsi = v12315;

    // 0x181264dd5: mov r11, rdi
    r11 = v12315;

    // 0x181264dd8: mov r14b, byte ptr [rbp - 0x20]
    r14 = t227;

    // 0x181264ddc: mov ecx, r14d
    rcx = t228;

    // 0x181264ddf: shr r11, cl
    r11 = v12328;

    // 0x181264df8: mov r8, r13
    r8 = v12304;

    // 0x181264dfb: xor r8, rdi
    r8 = v12362;

    // 0x181264e02: mov rsi, r8
    rsi = v12373;

    // 0x181264e09: mov rdx, r8
    rdx = v12373;

    // 0x181264e0c: mov ecx, r14d
    rcx = t229;

    // 0x181264e0f: shr rdx, cl
    rdx = v12386;

    // 0x181264e1e: mov eax, r12d
    rax = t224;

    // 0x181264e21: and eax, r9d
    rax = t230;

    // 0x181264e28: imul r15, rax
    r15 = t231;

    // 0x181264e2c: mov r9, qword ptr [rbp - 0x98]
    r9 = v9283;

    // 0x181264e43: sub rdi, r15
    rdi = t232;

    // 0x181264e63: mov rax, qword ptr [rbp - 0x50]
    rax = v10626;

    // 0x181264e67: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10654;

    // 0x181264e6b: lea r8, [rcx + rax]
    r8 = v12505;

    // 0x181264e73: mov rax, rsi
    rax = v12511;

    // 0x181264e84: mov rbx, r13
    rbx = v12304;

    // 0x181264e87: xor rbx, r11
    rbx = v12526;

    // 0x181264e8e: mov rsi, rbx
    rsi = v12537;

    // 0x181264e95: mov r12, rbx
    r12 = v12537;

    // 0x181264e98: mov ecx, r14d
    rcx = t233;

    // 0x181264e9b: shr r12, cl
    r12 = v12550;

    // 0x181264ea3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10687;

    // 0x181264eae: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10941;

    // 0x181264eb5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11095;

    // 0x181264ebc: mov r8, qword ptr [rbp - 0xa0]
    r8 = v10970;

    // 0x181264ef3: mov r10, r13
    r10 = v12304;

    // 0x181264ef6: xor r10, r8
    r10 = v12633;

    // 0x181264efd: mov rsi, r10
    rsi = v12644;

    // 0x181264f04: mov r11, r10
    r11 = v12644;

    // 0x181264f07: mov ecx, r14d
    rcx = t234;

    // 0x181264f0a: shr r11, cl
    r11 = v12657;

    // 0x181264f49: mov r10, r13
    r10 = v12304;

    // 0x181264f4c: xor r10, r8
    r10 = v12740;

    // 0x181264f53: mov rsi, r10
    rsi = v12751;

    // 0x181264f5a: mov r12, r10
    r12 = v12751;

    // 0x181264f5d: mov ecx, r14d
    rcx = t235;

    // 0x181264f60: shr r12, cl
    r12 = v12764;

    // 0x181264f72: add rdi, r15
    rdi = v12439;

    // 0x181264f75: sub r12, rdi
    r12 = t236;

    // 0x181264f82: add rcx, r12
    rcx = t237;

    // 0x181264f93: mov r11, rcx
    r11 = v12849;

    // 0x181264fa0: mov r10, r13
    r10 = v12304;

    // 0x181264fa3: xor r10, r8
    r10 = v12855;

    // 0x181264faa: mov rsi, r10
    rsi = v12866;

    // 0x181264fb1: mov r9, qword ptr [rbp - 0x90]
    r9 = v9234;

    // 0x181264fc1: mov rax, r10
    rax = v12866;

    // 0x181264fce: add r11, rdi
    r11 = v12803;

    // 0x181264fdb: mov r12, r13
    r12 = v12304;

    // 0x181264fde: xor r12, rbx
    r12 = v12926;

    // 0x181264fe5: mov rsi, r12
    rsi = v12937;

    // 0x181264fec: mov rdi, r12
    rdi = v12937;

    // 0x181265000: xor rdi, r12
    rdi = v12937;

    // 0x181265014: mov r10, r13
    r10 = v12304;

    // 0x181265017: xor r10, r8
    r10 = v12999;

    // 0x18126501e: mov rsi, r10
    rsi = v13010;

    // 0x181265025: mov rbx, r10
    rbx = v13010;

    // 0x181265056: mov rax, r9
    rax = v12879;

    // 0x181265066: mov r14, qword ptr [rbp - 0xe8]
    r14 = v9875;

    // 0x18126507a: mov r12, r11
    r12 = v12918;

    // 0x181265084: sub r9, r11
    r9 = t238;

    // 0x181265093: mov r11, r9
    r11 = v13141;

    // 0x181265099: movsd xmm0, qword ptr [rbp - 0x30]
    zmm0 = t239;

    // 0x18126509e: movsd xmm1, qword ptr [rbp - 0x38]
    zmm1 = t240;

    // 0x1812650a3: movlhps xmm1, xmm0
    zmm1 = t241;

    // 0x1812650b3: mov r9, r13
    r9 = v12304;

    // 0x1812650b6: xor r9, r8
    r9 = v13165;

    // 0x1812650bd: mov rsi, r9
    rsi = v13176;

    // 0x1812650c4: mov r10, r9
    r10 = v13176;

    // 0x1812650db: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11269;

    // 0x1812650e3: xor r10, r9
    r10 = v13176;

    // 0x181265103: mov r15, rsi
    r15 = v13274;

    // 0x181265110: mov r9, r13
    r9 = v12304;

    // 0x181265113: xor r9, r8
    r9 = v13278;

    // 0x18126511a: mov rsi, r9
    rsi = v13289;

    // 0x181265121: mov r10, r9
    r10 = v13289;

    // 0x18126512b: shr r10, cl
    r10 = v13306;

    // 0x181265138: sub r10, r12
    r10 = t242;

    // 0x18126513b: sub r10, r11
    r10 = v13340;

    // 0x18126514f: add r9, r10
    r9 = t243;

    // 0x181265158: mov r12, r15
    r12 = v13379;

    // 0x181265169: mov r8, r13
    r8 = v12304;

    // 0x18126516c: xor r8, rdi
    r8 = v13399;

    // 0x181265173: mov rsi, r8
    rsi = v13410;

    // 0x181265182: mov r15, r8
    r15 = v13410;

    // 0x1812651a0: mov r8, r13
    r8 = v12304;

    // 0x1812651a3: xor r8, rdi
    r8 = v13471;

    // 0x1812651aa: mov rsi, r8
    rsi = v13482;

    // 0x1812651b1: mov r10, r8
    r10 = v13482;

    // 0x1812651bb: shr r10, cl
    r10 = v13499;

    // 0x1812651df: mov r10, r13
    r10 = v12304;

    // 0x1812651e2: xor r10, rdi
    r10 = v13542;

    // 0x1812651e9: mov rsi, r10
    rsi = v13553;

    // 0x1812651f0: mov rbx, r10
    rbx = v13553;

    // 0x181265218: mov r14, qword ptr [rbp - 0x28]
    r14 = v9989;

    // 0x181265225: mov r11, qword ptr [rbp - 0x138]
    r11 = v12918;

    // 0x18126522c: add rdi, r11
    rdi = v13630;

    // 0x181265239: sub r12, rdi
    r12 = t244;

    // 0x181265258: mov rbx, r13
    rbx = v12304;

    // 0x18126525b: mov rax, r13
    rax = v12304;

    // 0x18126525e: xor rbx, r10
    rbx = v13676;

    // 0x181265265: mov rsi, rbx
    rsi = v13689;

    // 0x18126526c: mov r13, rbx
    r13 = v13689;

    // 0x1812652a2: mov rbx, rsi
    rbx = v13763;

    // 0x1812652af: xor rax, r8
    rax = v13772;

    // 0x1812652b6: mov rsi, rax
    rsi = v13781;

    // 0x1812652bd: mov r10, rax
    r10 = v13781;

    // 0x1812652d8: mov rcx, r10
    rcx = v13825;

    // 0x1812652db: sub rcx, r11
    rcx = t245;

    // 0x1812652de: sub rcx, qword ptr [rbp - 0x130]
    rcx = v13845;

    // 0x1812652e5: sub rcx, r9
    rcx = v13853;

    // 0x1812652e8: sub rcx, r12
    rcx = v13861;

    // 0x1812652f5: add rax, rcx
    rax = t246;

    // 0x1812652f8: add rdi, qword ptr [rbp - 0x88]
    rdi = t247;

    // 0x1812652ff: add rdi, r12
    rdi = v13887;

    // 0x18126530c: add rcx, rdi
    rcx = t248;

    // 0x18126530f: mov r9, rbx
    r9 = v13770;

    // 0x18126531a: add rcx, rax
    rcx = v13905;

    // 0x18126531d: mov rdi, rcx
    rdi = v13930;

    // 0x18126532c: mov rax, qword ptr [rbp - 0xf8]
    rax = v9253;

    // 0x181265339: and eax, dword ptr [rbp - 8]
    rax = t249;

    // 0x18126533c: and eax, dword ptr [rbp - 0xa8]
    rax = t250;

    // 0x181265342: mov rdx, qword ptr [rbp - 0x140]
    rdx = v11639;

    // 0x181265349: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11613;

    // 0x18126534d: sub rsi, rdx
    rsi = t251;

    // 0x181265350: mov rbx, qword ptr [rbp - 0x10]
    rbx = v13379;

    // 0x181265354: mov rcx, rbx
    rcx = v13992;

    // 0x181265357: mov r11, qword ptr [rbp - 0x70]
    r11 = v13128;

    // 0x18126535b: or rcx, r11
    rcx = v13996;

    // 0x181265362: mov r8, qword ptr [rbp - 0x48]
    r8 = v12831;

    // 0x181265366: or eax, r8d
    rax = t250;

    // 0x181265369: or eax, ecx
    rax = t250;

    // 0x18126537e: and eax, ecx
    rax = t252;

    // 0x181265380: and eax, 1
    rax = t253;

    // 0x181265383: or eax, r9d
    rax = t253;

    // 0x181265386: imul rax, rsi
    rax = t254;

    // 0x18126538a: add rax, rdx
    rax = t255;

    // 0x18126538d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9754;

    // 0x1812653a5: mov r14, qword ptr [rbp - 0x90]
    r14 = v9234;

    // 0x1812653af: mov rdx, qword ptr [rbp - 0x148]
    rdx = v11626;

    // 0x1812653b6: sub rdx, rcx
    rdx = t256;

    // 0x1812653c3: add rax, rdx
    rax = t257;

    // 0x1812653c6: mov r15, qword ptr [rbp - 0x78]
    r15 = v12421;

    // 0x1812653ca: mov rsi, r15
    rsi = v14144;

    // 0x1812653cd: imul rsi, rax
    rsi = t258;

    // 0x1812653de: add rcx, rsi
    rcx = t259;

    // 0x1812653e1: sub rdi, rcx
    rdi = t260;

    // 0x1812653ee: add rdx, rdi
    rdx = t261;

    // 0x1812653f1: mov r10, qword ptr [rbp - 0x80]
    r10 = v12464;

    // 0x1812653f9: add rsi, rdx
    rsi = v14148;

    // 0x1812653fc: sub rax, rsi
    rax = t262;

    // 0x1812653ff: mov rsi, rax
    rsi = v14201;

    // 0x181265406: mov r13, r8
    r13 = v14016;

    // 0x181265416: sub rdi, rcx
    rdi = t263;

    // 0x181265419: sub rdi, rdx
    rdi = v14226;

    // 0x18126541c: sub rdi, rsi
    rdi = v14234;

    // 0x181265429: add r8, rdi
    r8 = t264;

    // 0x18126543d: sub rdi, rcx
    rdi = t265;

    // 0x181265440: sub rdi, rdx
    rdi = v14273;

    // 0x181265443: sub rdi, rsi
    rdi = v14281;

    // 0x181265446: add rsi, r8
    rsi = v14260;

    // 0x181265449: sub rdi, r8
    rdi = v14289;

    // 0x18126544c: sub rax, rsi
    rax = v14201;

    // 0x18126544f: mov r8, rax
    r8 = v14313;

    // 0x181265456: sub rdi, r8
    rdi = v14305;

    // 0x181265463: add r11, rdi
    r11 = t266;

    // 0x181265466: add rdx, rcx
    rdx = v14161;

    // 0x181265469: add rdx, rsi
    rdx = v14345;

    // 0x18126546c: sub rax, r8
    rax = v14313;

    // 0x18126546f: add rdx, r8
    rdx = v14353;

    // 0x181265472: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13650;

    // 0x18126547a: sub rax, r11
    rax = v14361;

    // 0x18126547d: add rdx, r11
    rdx = v14369;

    // 0x18126548a: add rsi, rdx
    rsi = t267;

    // 0x18126548d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13770;

    // 0x181265495: add rsi, rax
    rsi = v14401;

    // 0x181265498: mov rbx, qword ptr [rbp - 0x58]
    rbx = v11901;

    // 0x18126549c: mov rax, rbx
    rax = v14423;

    // 0x18126549f: mov r11, qword ptr [rbp - 0x150]
    r11 = v11408;

    // 0x1812654a6: sub rax, r11
    rax = t268;

    // 0x1812654a9: mov rcx, r10
    rcx = v14187;

    // 0x1812654ac: or rcx, rdi
    rcx = v14377;

    // 0x1812654af: or rcx, r15
    rcx = v14144;

    // 0x1812654b2: or rcx, rdx
    rcx = v14446;

    // 0x1812654b5: or rcx, qword ptr [rbp - 0x18]
    rcx = v14453;

    // 0x1812654b9: or rcx, r13
    rcx = v14460;

    // 0x1812654bc: imul rcx, rax
    rcx = t269;

    // 0x1812654c0: mov eax, dword ptr [rbp - 0xc8]
    rax = t270;

    // 0x1812654c6: and al, byte ptr [rbp - 0xc0]
    rax = t271;

    // 0x1812654cc: movzx r8d, al
    r8 = t272;

    // 0x1812654d0: and r8d, dword ptr [rbp - 8]
    r8 = t273;

    // 0x1812654df: add rcx, r11
    rcx = t274;

    // 0x1812654e2: mov rdi, qword ptr [rbp - 0x158]
    rdi = v11665;

    // 0x1812654e9: sub rdi, r11
    rdi = t275;

    // 0x1812654ec: mov rax, qword ptr [rbp - 0x60]
    rax = v11652;

    // 0x1812654f0: sbb rax, rbx
    rax = t276;

    // 0x1812654f7: mov r9, r8
    r9 = v14493;

    // 0x1812654fa: imul r9, rax
    r9 = t277;

    // 0x1812654fe: imul r8, rdi
    r8 = t278;

    // 0x181265502: add r11, r8
    r11 = t279;

    // 0x181265505: mov r10, r9
    r10 = v14561;

    // 0x181265508: adc r10, rbx
    r10 = t280;

    // 0x181265512: mov rax, qword ptr [rbp - 0x98]
    rax = v9283;

    // 0x18126551f: mov rbx, qword ptr [rbp - 0x160]
    rbx = v11433;

    // 0x181265526: sub rbx, r8
    rbx = t281;

    // 0x181265529: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11452;

    // 0x18126552d: sbb rdx, r9
    rdx = t282;

    // 0x18126553c: add r11, rbx
    r11 = v14569;

    // 0x18126553f: adc r10, rdx
    r10 = t283;

    // 0x181265542: mov r13, qword ptr [rbp - 0xf0]
    r13 = v9754;

    // 0x181265550: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9989;

    // 0x181265572: mov rax, qword ptr [rbp - 0x50]
    rax = v12511;

    // 0x181265586: mov rsi, r12
    rsi = v14684;

    // 0x181265589: or rsi, rax
    rsi = v14711;

    // 0x18126558c: or rsi, rdx
    rsi = v14736;

    // 0x18126558f: sub rdi, r8
    rdi = t284;

    // 0x181265592: mov rdx, qword ptr [rbp - 0x60]
    rdx = v14540;

    // 0x181265596: sbb rdx, r9
    rdx = t285;

    // 0x181265599: sub rdi, rbx
    rdi = v14770;

    // 0x18126559c: sbb rdx, qword ptr [rbp - 0x68]
    rdx = t286;

    // 0x1812655a4: mov rbx, rdx
    rbx = v14804;

    // 0x1812655a7: mov rax, rdi
    rax = v14788;

    // 0x1812655ad: add rdx, rbx
    rdx = v14808;

    // 0x1812655b0: add rax, r11
    rax = v14646;

    // 0x1812655b3: adc rdx, r10
    rdx = t287;

    // 0x1812655cb: mov r10, r13
    r10 = v14662;

    // 0x1812655ce: mov rsi, qword ptr [rbp - 0x168]
    rsi = v11691;

    // 0x1812655e6: mov rdx, qword ptr [rbp - 0x170]
    rdx = v11678;

    // 0x181265600: mov r8, qword ptr [rbp - 0xe0]
    r8 = v14041;

    // 0x18126560b: mov rax, qword ptr [rbp - 0x20]
    rax = v13770;

    // 0x18126560f: or r8, rax
    r8 = v14918;

    // 0x181265616: imul r8, rcx
    r8 = v14900;

    // 0x181265628: mov rsi, rdx
    rsi = v14950;

    // 0x18126562b: or r15, qword ptr [rbp - 0xf8]
    r15 = v9253;

    // 0x181265632: or r15, qword ptr [rbp - 0x40]
    r15 = v14960;

    // 0x181265636: or r15, rax
    r15 = v14967;

    // 0x181265639: or r15, qword ptr [rbp - 0x18]
    r15 = v14974;

    // 0x18126563d: mov rbx, qword ptr [rbp - 0x118]
    rbx = v9333;

    // 0x181265644: mov rax, rbx
    rax = v14988;

    // 0x181265647: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10823;

    // 0x181265651: or r15, qword ptr [rbp - 0x48]
    r15 = v14981;

    // 0x181265655: imul r15, rax
    r15 = v14994;

    // 0x18126565c: mov rax, qword ptr [rbp - 0x58]
    rax = v11901;

    // 0x181265660: mov r13, rax
    r13 = v15021;

    // 0x181265663: neg r13
    r13 = t288;

    // 0x18126566b: sbb rdx, rdx
    rdx = t289;

    // 0x181265675: mov rdi, qword ptr [rbp - 0x190]
    rdi = v11717;

    // 0x18126567c: sub rdi, rax
    rdi = t290;

    // 0x181265684: mov rax, qword ptr [rbp - 0xd0]
    rax = v11704;

    // 0x18126568b: sbb rax, rsi
    rax = t291;

    // 0x181265695: mov r8, qword ptr [rbp - 8]
    r8 = v14493;

    // 0x181265699: mov r11, r8
    r11 = v15087;

    // 0x18126569c: imul r11, rax
    r11 = t292;

    // 0x1812656a0: mov rcx, rax
    rcx = v15068;

    // 0x1812656a3: imul r8, rdi
    r8 = t293;

    // 0x1812656ab: mov r9, rdi
    r9 = v15056;

    // 0x1812656ae: mov rax, r8
    rax = v15097;

    // 0x1812656b1: neg rax
    rax = t294;

    // 0x1812656b4: sbb rsi, r11
    rsi = t295;

    // 0x1812656b7: sub r13, r8
    r13 = t296;

    // 0x1812656ba: sbb rdx, r11
    rdx = t297;

    // 0x1812656bd: add rbx, r13
    rbx = v15132;

    // 0x1812656c0: mov rdi, rdx
    rdi = v15140;

    // 0x1812656c3: adc rdi, 0
    rdi = t298;

    // 0x1812656cf: sub rax, rbx
    rax = v15116;

    // 0x1812656d2: sbb rsi, rdi
    rsi = t299;

    // 0x1812656d5: add rax, r9
    rax = t300;

    // 0x1812656d8: adc rsi, rcx
    rsi = t301;

    // 0x1812656ec: mov rcx, rsi
    rcx = v15198;

    // 0x1812656ef: mov r14, qword ptr [rbp - 0x50]
    r14 = v14711;

    // 0x1812656fb: add r9, r13
    r9 = t302;

    // 0x181265708: adc r13, rdx
    r13 = t303;

    // 0x18126570b: sub r9, rbx
    r9 = v15227;

    // 0x18126570e: sbb r13, rdi
    r13 = t304;

    // 0x181265711: sub r9, r14
    r9 = v15245;

    // 0x181265714: sbb r13, rcx
    r13 = t305;

    // 0x181265721: add r8, r9
    r8 = t306;

    // 0x18126572e: adc r9, r13
    r9 = t307;

    // 0x181265739: sub rax, r14
    rax = v15190;

    // 0x18126573c: mov rdx, rsi
    rdx = v15198;

    // 0x18126573f: sbb rdx, rcx
    rdx = t308;

    // 0x181265742: sub rax, r8
    rax = v15305;

    // 0x181265745: sbb rdx, r9
    rdx = t309;

    // 0x181265748: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14736;

    // 0x181265750: mov r12, rdx
    r12 = v15341;

    // 0x181265756: or rdx, r12
    rdx = v15345;

    // 0x181265759: add rbx, qword ptr [rbp - 0x58]
    rbx = v11901;

    // 0x18126575d: adc rdi, 0
    rdi = t310;

    // 0x181265768: add rbx, qword ptr [rbp - 8]
    rbx = t311;

    // 0x18126576c: adc rdi, r11
    rdi = t312;

    // 0x18126576f: add rbx, r14
    rbx = v15386;

    // 0x181265772: adc rdi, rcx
    rdi = t313;

    // 0x181265775: add rbx, r8
    rbx = v15402;

    // 0x181265778: adc rdi, r9
    rdi = t314;

    // 0x18126577b: add rbx, rax
    rbx = v15418;

    // 0x18126577e: adc rdi, rdx
    rdi = t315;

    // 0x18126578f: mov r12, r10
    r12 = v14874;

    // 0x18126579c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v12015;

    // 0x1812657a3: sub rax, rdx
    rax = t316;

    // 0x1812657a6: mov r8, qword ptr [rbp - 0x70]
    r8 = v13128;

    // 0x1812657ae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13825;

    // 0x1812657b2: sub rcx, rdx
    rcx = t317;

    // 0x1812657b5: sub rcx, rax
    rcx = v15494;

    // 0x1812657b8: mov rsi, rcx
    rsi = v15502;

    // 0x1812657c5: add rcx, rsi
    rcx = t318;

    // 0x1812657c8: add rdx, qword ptr [rbp - 0x88]
    rdx = t319;

    // 0x1812657cf: add rdx, rax
    rdx = v15522;

    // 0x1812657dc: add rax, rdx
    rax = t320;

    // 0x1812657df: mov r11, qword ptr [rbp - 0x20]
    r11 = v13770;

    // 0x1812657e7: add rax, rcx
    rax = v15540;

    // 0x1812657fb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12421;

    // 0x1812657ff: imul rax, rcx
    rax = t321;

    // 0x18126580d: imul rdx, rcx
    rdx = t322;

    // 0x18126581b: add rcx, rdx
    rcx = t323;

    // 0x181265823: sub rdx, rcx
    rdx = v15583;

    // 0x181265830: add rsi, rdx
    rsi = t324;

    // 0x181265838: sub rdx, rsi
    rdx = v15601;

    // 0x181265845: add rdi, rdx
    rdi = t325;

    // 0x18126584c: sub rdx, rdi
    rdx = v15623;

    // 0x181265859: add r8, rdx
    r8 = t326;

    // 0x181265861: sub rdx, r8
    rdx = v15645;

    // 0x18126586e: add r9, rdx
    r9 = t327;

    // 0x181265876: sub rdx, r9
    rdx = v15667;

    // 0x181265883: add r10, rdx
    r10 = t328;

    // 0x18126588a: add rax, qword ptr [rbp - 0x128]
    rax = t329;

    // 0x181265891: add rax, rcx
    rax = v15711;

    // 0x181265894: add rax, rsi
    rax = v15719;

    // 0x181265897: add rax, rdi
    rax = v15727;

    // 0x18126589a: add rax, r8
    rax = v15735;

    // 0x18126589d: add rax, r9
    rax = v15743;

    // 0x1812658a0: add rax, r10
    rax = v15751;

    // 0x1812658ad: add rcx, rax
    rcx = t330;

    // 0x1812658b0: add rcx, qword ptr [rbp - 0x38]
    rcx = t331;

    // 0x1812658bb: pop rbp
    rbp = v9205;

    // 0x1803f1310: mov rsp, r12
    rsp = v15472;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14081;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14415;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14520;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t332;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15013;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t333;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v15827;

    // 0x180185aa0: mov rbx, rcx
    rbx = v15825;

    // 0x180185aad: mov rdx, rcx
    rdx = v15825;

    // 0x180185ab0: imul rdx, rax
    rdx = t334;

    // 0x180185ab4: mov r15, rdx
    r15 = v15979;

    // 0x180185ab7: shr r15, 0x20
    r15 = t335;

    // 0x180185abb: mov rcx, rdx
    rcx = v15979;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t336;

    // 0x180185ac2: shr r15, cl
    r15 = t337;

    // 0x180185ac5: xor r15, rdx
    r15 = t338;

    // 0x180185ac8: imul r15, rax
    r15 = t339;

    // 0x180185acc: xor r15, rbx
    r15 = t340;

    // 0x180185ad9: imul rax, r15
    rax = t341;

    // 0x180185ae4: neg rax
    rax = t342;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t343;

    // 0x180185b00: neg rax
    rax = t344;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t345;

    // 0x180185b1c: neg rax
    rax = t346;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t347;

    // 0x180185b38: neg rax
    rax = t348;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t349;

    // 0x180185b57: xor r8, rbx
    r8 = t350;

    // 0x180185b5a: xor r8, rax
    r8 = t351;

    // 0x180185b67: imul rax, r15
    rax = t352;

    // 0x180185b72: sub r9, rax
    r9 = t353;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t354;
    *(uint8_t*)0x7fff001fee4e = t355;
    *(uint8_t*)0x7fff001fee4d = t356;
    *(uint8_t*)0x7fff001fee4c = t357;
    *(uint8_t*)0x7fff001fee4b = t358;
    *(uint8_t*)0x7fff001fee4a = t359;
    *(uint8_t*)0x7fff001fee49 = t360;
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
    *(uint8_t*)0x7fff001fee7f = t361;
    *(uint8_t*)0x7fff001fee7e = t362;
    *(uint8_t*)0x7fff001fee7d = t363;
    *(uint8_t*)0x7fff001fee7c = t364;
    *(uint8_t*)0x7fff001fee7b = t365;
    *(uint8_t*)0x7fff001fee7a = t366;
    *(uint8_t*)0x7fff001fee79 = t367;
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
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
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
    *(uint8_t*)0x7fff001feebf = t375;
    *(uint8_t*)0x7fff001feebe = t376;
    *(uint8_t*)0x7fff001feebd = t377;
    *(uint8_t*)0x7fff001feebc = t378;
    *(uint8_t*)0x7fff001feebb = t379;
    *(uint8_t*)0x7fff001feeba = t380;
    *(uint8_t*)0x7fff001feeb9 = t381;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t382;
    *(uint8_t*)0x7fff001feec6 = t383;
    *(uint8_t*)0x7fff001feec5 = t384;
    *(uint8_t*)0x7fff001feec4 = t385;
    *(uint8_t*)0x7fff001feec3 = t386;
    *(uint8_t*)0x7fff001feec2 = t387;
    *(uint8_t*)0x7fff001feec1 = t388;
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
    *(uint8_t*)0x7fff001feee7 = t389;
    *(uint8_t*)0x7fff001feee6 = t390;
    *(uint8_t*)0x7fff001feee5 = t391;
    *(uint8_t*)0x7fff001feee4 = t392;
    *(uint8_t*)0x7fff001feee3 = t393;
    *(uint8_t*)0x7fff001feee2 = t394;
    *(uint8_t*)0x7fff001feee1 = t395;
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
    *(uint8_t*)0x7fff001feeff = t396;
    *(uint8_t*)0x7fff001feefe = t397;
    *(uint8_t*)0x7fff001feefd = t398;
    *(uint8_t*)0x7fff001feefc = t399;
    *(uint8_t*)0x7fff001feefb = t400;
    *(uint8_t*)0x7fff001feefa = t401;
    *(uint8_t*)0x7fff001feef9 = t402;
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
    *(uint8_t*)0x7fff001fef0f = t403;
    *(uint8_t*)0x7fff001fef0e = t404;
    *(uint8_t*)0x7fff001fef0d = t405;
    *(uint8_t*)0x7fff001fef0c = t406;
    *(uint8_t*)0x7fff001fef0b = t407;
    *(uint8_t*)0x7fff001fef0a = t408;
    *(uint8_t*)0x7fff001fef09 = t409;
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
    *(uint8_t*)0x7fff001fef37 = t410;
    *(uint8_t*)0x7fff001fef36 = t411;
    *(uint8_t*)0x7fff001fef35 = t412;
    *(uint8_t*)0x7fff001fef34 = t413;
    *(uint8_t*)0x7fff001fef33 = t414;
    *(uint8_t*)0x7fff001fef32 = t415;
    *(uint8_t*)0x7fff001fef31 = t416;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t417;
    *(uint8_t*)0x7fff001fef66 = t418;
    *(uint8_t*)0x7fff001fef65 = t419;
    *(uint8_t*)0x7fff001fef64 = t420;
    *(uint8_t*)0x7fff001fef63 = t421;
    *(uint8_t*)0x7fff001fef62 = t422;
    *(uint8_t*)0x7fff001fef61 = t423;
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
    *(uint8_t*)0x7fff001fef7f = t424;
    *(uint8_t*)0x7fff001fef7e = t425;
    *(uint8_t*)0x7fff001fef7d = t426;
    *(uint8_t*)0x7fff001fef7c = t427;
    *(uint8_t*)0x7fff001fef7b = t428;
    *(uint8_t*)0x7fff001fef7a = t429;
    *(uint8_t*)0x7fff001fef79 = t430;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t431;
    *(uint8_t*)0x7fff001fefbe = t432;
    *(uint8_t*)0x7fff001fefbd = t433;
    *(uint8_t*)0x7fff001fefbc = t434;
    *(uint8_t*)0x7fff001fefbb = t435;
    *(uint8_t*)0x7fff001fefba = t436;
    *(uint8_t*)0x7fff001fefb9 = t437;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039f123: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809d8d68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809d8d79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1817300f8: push rbp
    *(uint8_t*)0x7fff001fee37 = t431;
    *(uint8_t*)0x7fff001fee36 = t432;
    *(uint8_t*)0x7fff001fee35 = t433;
    *(uint8_t*)0x7fff001fee34 = t434;
    *(uint8_t*)0x7fff001fee33 = t435;
    *(uint8_t*)0x7fff001fee32 = t436;
    *(uint8_t*)0x7fff001fee31 = t437;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181730106: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x181730121: cmp r11, rax
    *(bytes<0>*)<sym> = 0x108c9461ebe9eb0d;

    // 0x181730127: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v2824;

    // 0x18173013b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x108c9461ebe9eb0e;

    // 0x18173013e: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x181730146: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2865;

    // 0x18173015b: mov dword ptr [rbp - 0x2c], ecx
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x181730170: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x181730176: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x18173017b: cmp edi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730198: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2982;

    // 0x18173019e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730249: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730250: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3226;

    // 0x18173025c: mov dword ptr [rbp - 0xe4], ecx
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x181730299: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3179;

    // 0x1817302ae: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817302b4: mov qword ptr [rbp - 0x190], rdx
    *(uint64_t*)0x7fff001feca0 = v3351;

    // 0x1817302c1: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x181730310: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730316: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3468;

    // 0x181730325: mov dword ptr [rbp - 0x6c], eax
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x181730337: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3504;

    // 0x181730356: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc4b7c4cb29fbd61e;

    // 0x18173035c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3557;

    // 0x18173037c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3597;

    // 0x181730387: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817303a2: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3670;

    // 0x1817303a9: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817304de: cmp r13, rax
    *(bytes<0>*)<sym> = 0x19fed9d76f6c0115;

    // 0x1817304eb: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4056;

    // 0x181730519: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4112;

    // 0x18173052a: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4132;

    // 0x18173054e: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4162;

    // 0x18173055e: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4185;

    // 0x18173056b: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4206;

    // 0x18173057c: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t438;
    *(uint8_t*)0x7fff001fed5e = t439;
    *(uint8_t*)0x7fff001fed5d = t440;
    *(uint8_t*)0x7fff001fed5c = t441;
    *(uint8_t*)0x7fff001fed5b = t442;
    *(uint8_t*)0x7fff001fed5a = t443;
    *(uint8_t*)0x7fff001fed59 = t444;
    *(uint64_t*)0x7fff001fed58 = v4224;

    // 0x181730599: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4259;

    // 0x1817305a3: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4278;

    // 0x1817305ae: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v4291;

    // 0x1817305b9: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t445;
    *(uint8_t*)0x7fff001fecfe = t446;
    *(uint8_t*)0x7fff001fecfd = t447;
    *(uint8_t*)0x7fff001fecfc = t448;
    *(uint8_t*)0x7fff001fecfb = t449;
    *(uint8_t*)0x7fff001fecfa = t450;
    *(uint8_t*)0x7fff001fecf9 = t451;
    *(uint64_t*)0x7fff001fecf8 = v4304;

    // 0x1817305c7: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t452;
    *(uint8_t*)0x7fff001fecf6 = t453;
    *(uint8_t*)0x7fff001fecf5 = t454;
    *(uint8_t*)0x7fff001fecf4 = t455;
    *(uint8_t*)0x7fff001fecf3 = t456;
    *(uint8_t*)0x7fff001fecf2 = t457;
    *(uint8_t*)0x7fff001fecf1 = t458;
    *(uint64_t*)0x7fff001fecf0 = v4317;

    // 0x1817305d5: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t459;
    *(uint8_t*)0x7fff001fed76 = t460;
    *(uint8_t*)0x7fff001fed75 = t461;
    *(uint8_t*)0x7fff001fed74 = t462;
    *(uint8_t*)0x7fff001fed73 = t463;
    *(uint8_t*)0x7fff001fed72 = t464;
    *(uint8_t*)0x7fff001fed71 = t465;
    *(uint64_t*)0x7fff001fed70 = v4330;

    // 0x1817305e3: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t466;
    *(uint8_t*)0x7fff001fed06 = t467;
    *(uint8_t*)0x7fff001fed05 = t468;
    *(uint8_t*)0x7fff001fed04 = t469;
    *(uint8_t*)0x7fff001fed03 = t470;
    *(uint8_t*)0x7fff001fed02 = t471;
    *(uint8_t*)0x7fff001fed01 = t472;
    *(uint64_t*)0x7fff001fed00 = v4343;

    // 0x1817305f1: mov qword ptr [rbp - 0x150], r11
    *(uint64_t*)0x7fff001fece0 = v4356;

    // 0x1817305ff: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v4369;

    // 0x181730622: mov qword ptr [rax + rdx], r11
    *(uint8_t*)0x7fff001fed37 = t473;
    *(uint8_t*)0x7fff001fed36 = t474;
    *(uint8_t*)0x7fff001fed35 = t475;
    *(uint8_t*)0x7fff001fed34 = t476;
    *(uint8_t*)0x7fff001fed33 = t477;
    *(uint8_t*)0x7fff001fed32 = t478;
    *(uint8_t*)0x7fff001fed31 = t479;
    *(uint64_t*)0x7fff001fed30 = v4382;

    // 0x18173063e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t480;
    *(uint8_t*)0x7fff001fecce = t481;
    *(uint8_t*)0x7fff001feccd = t482;
    *(uint8_t*)0x7fff001feccc = t483;
    *(uint8_t*)0x7fff001feccb = t484;
    *(uint8_t*)0x7fff001fecca = t485;
    *(uint8_t*)0x7fff001fecc9 = t486;
    *(uint64_t*)0x7fff001fecc8 = v4423;

    // 0x181730649: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t487;
    *(uint8_t*)0x7fff001fecde = t488;
    *(uint8_t*)0x7fff001fecdd = t489;
    *(uint8_t*)0x7fff001fecdc = t490;
    *(uint8_t*)0x7fff001fecdb = t491;
    *(uint8_t*)0x7fff001fecda = t492;
    *(uint8_t*)0x7fff001fecd9 = t493;
    *(uint64_t*)0x7fff001fecd8 = v4438;

    // 0x181730653: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t494;
    *(uint8_t*)0x7fff001fecbe = t495;
    *(uint8_t*)0x7fff001fecbd = t496;
    *(uint8_t*)0x7fff001fecbc = t497;
    *(uint8_t*)0x7fff001fecbb = t498;
    *(uint8_t*)0x7fff001fecba = t499;
    *(uint8_t*)0x7fff001fecb9 = t500;
    *(uint64_t*)0x7fff001fecb8 = v4453;

    // 0x18173065d: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = t501;
    *(uint8_t*)0x7fff001fecb6 = t502;
    *(uint8_t*)0x7fff001fecb5 = t503;
    *(uint8_t*)0x7fff001fecb4 = t504;
    *(uint8_t*)0x7fff001fecb3 = t505;
    *(uint8_t*)0x7fff001fecb2 = t506;
    *(uint8_t*)0x7fff001fecb1 = t507;
    *(uint64_t*)0x7fff001fecb0 = v4472;

    // 0x181730667: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = t508;
    *(uint8_t*)0x7fff001fecc6 = t509;
    *(uint8_t*)0x7fff001fecc5 = t510;
    *(uint8_t*)0x7fff001fecc4 = t511;
    *(uint8_t*)0x7fff001fecc3 = t512;
    *(uint8_t*)0x7fff001fecc2 = t513;
    *(uint8_t*)0x7fff001fecc1 = t514;
    *(uint64_t*)0x7fff001fecc0 = v4491;

    // 0x181730671: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t515;
    *(uint8_t*)0x7fff001fecd6 = t516;
    *(uint8_t*)0x7fff001fecd5 = t517;
    *(uint8_t*)0x7fff001fecd4 = t518;
    *(uint8_t*)0x7fff001fecd3 = t519;
    *(uint8_t*)0x7fff001fecd2 = t520;
    *(uint8_t*)0x7fff001fecd1 = t521;
    *(uint64_t*)0x7fff001fecd0 = v4510;

    // 0x181730695: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2878;

    // 0x18173071a: cmp ebx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730734: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173077c: cmp r12d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x18;

    // 0x181730796: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173079f: mov qword ptr [rax + r11], r13
    *(uint64_t*)0x7fff001fed30 = v4656;

    // 0x1817307fc: cmp ebx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730817: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173086a: cmp r12d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x181730880: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817308fa: mov dword ptr [rax + rsi], ecx
    *(uint32_t*)0x7fff001fed30 = 0x2f;

    // 0x181730911: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730928: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730973: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173098e: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817309b5: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v5639;

    // 0x181730a10: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v5737;

    // 0x181730a3c: cmp r15d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x20;

    // 0x181730a52: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730abb: mov qword ptr [r11 + rcx], rax
    *(uint64_t*)0x7fff001fed30 = v5774;

    // 0x181730acb: cmp eax, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730ae3: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730b29: cmp r12d, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = 0x20;

    // 0x181730b3d: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730bce: lea eax, [rcx + 0x10]
    *(bytes<0>*)<sym> = t522;

    // 0x181730bd1: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t523;

    // 0x181730be2: cmp eax, 0x10
    *(bytes<0>*)<sym> = t524;

    // 0x181730be8: add edx, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x181730bfb: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t526;

    // 0x181730c16: movzx eax, cl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x181730c20: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t529;
    *(uint8_t*)0x7fff001fedd6 = t530;
    *(uint8_t*)0x7fff001fedd5 = t531;
    *(uint8_t*)0x7fff001fedd4 = t532;
    *(uint8_t*)0x7fff001fedd3 = t533;
    *(uint8_t*)0x7fff001fedd2 = t534;
    *(uint8_t*)0x7fff001fedd1 = t535;
    *(uint64_t*)0x7fff001fedd0 = v6430;

    // 0x181730c6a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t536;
    *(uint8_t*)0x7fff001fee1e = t537;
    *(uint8_t*)0x7fff001fee1d = t538;
    *(uint8_t*)0x7fff001fee1c = t539;
    *(uint8_t*)0x7fff001fee1b = t540;
    *(uint8_t*)0x7fff001fee1a = t541;
    *(uint8_t*)0x7fff001fee19 = t542;
    *(uint64_t*)0x7fff001fee18 = v6522;

    // 0x181730c72: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t543;
    *(uint8_t*)0x7fff001fedce = t544;
    *(uint8_t*)0x7fff001fedcd = t545;
    *(uint8_t*)0x7fff001fedcc = t546;
    *(uint8_t*)0x7fff001fedcb = t547;
    *(uint8_t*)0x7fff001fedca = t548;
    *(uint8_t*)0x7fff001fedc9 = t549;
    *(uint64_t*)0x7fff001fedc8 = v6541;

    // 0x181730cc8: mov ecx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x181730cd4: movdqu xmmword ptr [r11 + rcx], xmm0
    *(uint128_t*)0x7fff001fed90 = 0x4f8cd8b5487377c2;

    // 0x181730cfd: mov ecx, edi
    *(bytes<0>*)<sym> = t551;

    // 0x181730d36: mov ecx, edi
    *(bytes<0>*)<sym> = t552;

    // 0x181730d75: mov ecx, edi
    *(bytes<0>*)<sym> = t553;

    // 0x181730dce: mov ecx, edi
    *(bytes<0>*)<sym> = t554;

    // 0x181730de7: cmp r15, rax
    *(bytes<0>*)<sym> = t555;

    // 0x181730df2: and eax, r11d
    *(bytes<0>*)<sym> = t556;

    // 0x181730df8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t557;
    *(uint8_t*)0x7fff001fedb6 = t558;
    *(uint8_t*)0x7fff001fedb5 = t559;
    *(uint8_t*)0x7fff001fedb4 = t560;
    *(uint8_t*)0x7fff001fedb3 = t561;
    *(uint8_t*)0x7fff001fedb2 = t562;
    *(uint8_t*)0x7fff001fedb1 = t563;
    *(uint64_t*)0x7fff001fedb0 = v7024;

    // 0x181730e22: mov ecx, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x181730e52: mov ecx, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x181730e68: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t565;
    *(uint8_t*)0x7fff001fee26 = t566;
    *(uint8_t*)0x7fff001fee25 = t567;
    *(uint8_t*)0x7fff001fee24 = t568;
    *(uint8_t*)0x7fff001fee23 = t569;
    *(uint8_t*)0x7fff001fee22 = t570;
    *(uint8_t*)0x7fff001fee21 = t571;
    *(uint64_t*)0x7fff001fee20 = v7160;

    // 0x181730e86: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7196;

    // 0x181730e9e: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v7222;

    // 0x181730ec9: mov ecx, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x181730ed4: movq xmm0, r10
    *(bytes<0>*)<sym> = t572;

    // 0x181730ed9: movq xmm1, r8
    *(bytes<0>*)<sym> = t573;

    // 0x181730ef5: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v7317;

    // 0x181730efc: punpcklqdq xmm1, xmm0
    *(bytes<0>*)<sym> = t574;

    // 0x181730f26: mov ecx, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x181730f3b: movdqu xmmword ptr [rax + rsi], xmm1
    *(uint8_t*)0x7fff001fed3f = t575;
    *(uint8_t*)0x7fff001fed3e = t576;
    *(uint8_t*)0x7fff001fed3d = t577;
    *(uint8_t*)0x7fff001fed3c = t578;
    *(uint8_t*)0x7fff001fed3b = t579;
    *(uint8_t*)0x7fff001fed3a = t580;
    *(uint8_t*)0x7fff001fed39 = t581;
    *(uint8_t*)0x7fff001fed37 = t582;
    *(uint8_t*)0x7fff001fed36 = t583;
    *(uint8_t*)0x7fff001fed35 = t584;
    *(uint8_t*)0x7fff001fed34 = t585;
    *(uint8_t*)0x7fff001fed33 = t586;
    *(uint8_t*)0x7fff001fed32 = t587;
    *(uint8_t*)0x7fff001fed31 = t588;
    *(uint128_t*)0x7fff001fed30 = v7335;

    // 0x181730f5c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xce3c05b8849d6208;

    // 0x181730f62: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7454;

    // 0x181730f9c: mov ecx, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x181730fb0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7543;

    // 0x18173105d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7754;

    // 0x181731074: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfdd468dc7a374890;

    // 0x18173107d: mov dword ptr [rbp - 0x34], ecx
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1817310c5: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb73686ec2fd3e585;

    // 0x18173110b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x390c1a856f79809;

    // 0x181731189: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v7997;

    // 0x181731197: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t589;
    *(uint8_t*)0x7fff001fed66 = t590;
    *(uint8_t*)0x7fff001fed65 = t591;
    *(uint8_t*)0x7fff001fed64 = t592;
    *(uint8_t*)0x7fff001fed63 = t593;
    *(uint8_t*)0x7fff001fed62 = t594;
    *(uint8_t*)0x7fff001fed61 = t595;
    *(uint64_t*)0x7fff001fed60 = v8144;

    // 0x1817311ff: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t589;
    *(uint8_t*)0x7fff001fee46 = t590;
    *(uint8_t*)0x7fff001fee45 = t591;
    *(uint8_t*)0x7fff001fee44 = t592;
    *(uint8_t*)0x7fff001fee43 = t593;
    *(uint8_t*)0x7fff001fee42 = t594;
    *(uint8_t*)0x7fff001fee41 = t595;
    *(uint64_t*)0x7fff001fee40 = v8144;

    // 0x181731203: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t596;
    *(uint8_t*)0x7fff001feebe = t597;
    *(uint8_t*)0x7fff001feebd = t598;
    *(uint8_t*)0x7fff001feebc = t599;
    *(uint8_t*)0x7fff001feebb = t600;
    *(uint8_t*)0x7fff001feeba = t601;
    *(uint8_t*)0x7fff001feeb9 = t602;
    *(uint64_t*)0x7fff001feeb8 = v8250;

    // 0x181731296: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t603;
    *(uint8_t*)0x7fff001feec6 = t604;
    *(uint8_t*)0x7fff001feec5 = t605;
    *(uint8_t*)0x7fff001feec4 = t606;
    *(uint8_t*)0x7fff001feec3 = t607;
    *(uint8_t*)0x7fff001feec2 = t608;
    *(uint8_t*)0x7fff001feec1 = t609;
    *(uint64_t*)0x7fff001feec0 = v8417;

    // 0x181731353: mov qword ptr [r13 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t610;
    *(uint8_t*)0x7fff001feefe = t611;
    *(uint8_t*)0x7fff001feefd = t612;
    *(uint8_t*)0x7fff001feefc = t613;
    *(uint8_t*)0x7fff001feefb = t614;
    *(uint8_t*)0x7fff001feefa = t615;
    *(uint8_t*)0x7fff001feef9 = t616;
    *(uint64_t*)0x7fff001feef8 = v8493;

    // 0x181731365: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t617;
    *(uint8_t*)0x7fff001fee1e = t618;
    *(uint8_t*)0x7fff001fee1d = t619;
    *(uint8_t*)0x7fff001fee1c = t620;
    *(uint8_t*)0x7fff001fee1b = t621;
    *(uint8_t*)0x7fff001fee1a = t622;
    *(uint8_t*)0x7fff001fee19 = t623;
    *(uint64_t*)0x7fff001fee18 = v8701;

    // 0x181731418: mov qword ptr [rdx + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = t624;
    *(uint8_t*)0x7fff001fef8e = t625;
    *(uint8_t*)0x7fff001fef8d = t626;
    *(uint8_t*)0x7fff001fef8c = t627;
    *(uint8_t*)0x7fff001fef8b = t628;
    *(uint8_t*)0x7fff001fef8a = t629;
    *(uint8_t*)0x7fff001fef89 = t630;
    *(uint64_t*)0x7fff001fef88 = v8728;

    // 0x181731438: mov qword ptr [rdx + 0x140], rcx
    *(uint8_t*)0x7fff001fef87 = t631;
    *(uint8_t*)0x7fff001fef86 = t632;
    *(uint8_t*)0x7fff001fef85 = t633;
    *(uint8_t*)0x7fff001fef84 = t634;
    *(uint8_t*)0x7fff001fef83 = t635;
    *(uint8_t*)0x7fff001fef82 = t636;
    *(uint8_t*)0x7fff001fef81 = t637;
    *(uint64_t*)0x7fff001fef80 = v8928;

    // 0x181731445: mov qword ptr [rdx + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8831;

    // 0x18173145a: mov qword ptr [rdx + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = t638;
    *(uint8_t*)0x7fff001fefce = t639;
    *(uint8_t*)0x7fff001fefcd = t640;
    *(uint8_t*)0x7fff001fefcc = t641;
    *(uint8_t*)0x7fff001fefcb = t642;
    *(uint8_t*)0x7fff001fefca = t643;
    *(uint8_t*)0x7fff001fefc9 = t644;
    *(uint64_t*)0x7fff001fefc8 = v8984;

    // 0x181731461: mov qword ptr [rdx + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = t645;
    *(uint8_t*)0x7fff001fefc6 = t646;
    *(uint8_t*)0x7fff001fefc5 = t647;
    *(uint8_t*)0x7fff001fefc4 = t648;
    *(uint8_t*)0x7fff001fefc3 = t649;
    *(uint8_t*)0x7fff001fefc2 = t650;
    *(uint8_t*)0x7fff001fefc1 = t651;
    *(uint64_t*)0x7fff001fefc0 = v8976;

    // 0x18173147c: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9024;

    // 0x18126442a: push rbp
    *(uint8_t*)0x7fff001fee37 = t652;
    *(uint8_t*)0x7fff001fee36 = t653;
    *(uint8_t*)0x7fff001fee35 = t654;
    *(uint8_t*)0x7fff001fee34 = t655;
    *(uint8_t*)0x7fff001fee33 = t656;
    *(uint8_t*)0x7fff001fee32 = t657;
    *(uint8_t*)0x7fff001fee31 = t658;
    *(uint64_t*)0x7fff001fee30 = v9205;

    // 0x181264451: cmp r13, rax
    *(bytes<0>*)<sym> = 0xed951b4b647a02c7;

    // 0x181264457: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9253;

    // 0x18126446a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xed951b4b647a02c8;

    // 0x181264470: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9283;

    // 0x181264483: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181264497: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9335;

    // 0x18126449d: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1812644a2: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812644bb: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v9412;

    // 0x1812644c4: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812645fa: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfe7654c593444b1d;

    // 0x18126461b: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v9808;

    // 0x18126463d: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe76034e384527c9e;

    // 0x18126464b: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v9877;

    // 0x181264669: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v9892;

    // 0x18126468e: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xa9a010546007c623;

    // 0x1812646a4: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xa9a010546007c624;

    // 0x1812646b4: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v9754;

    // 0x1812646c8: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t659;
    *(uint8_t*)0x7fff001fedbe = t660;
    *(uint8_t*)0x7fff001fedbd = t661;
    *(uint8_t*)0x7fff001fedbc = t662;
    *(uint8_t*)0x7fff001fedbb = t663;
    *(uint8_t*)0x7fff001fedba = t664;
    *(uint8_t*)0x7fff001fedb9 = t665;
    *(uint64_t*)0x7fff001fedb8 = v10020;

    // 0x1812646ed: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x7e;
    *(uint8_t*)0x7fff001feda6 = 0x4;
    *(uint8_t*)0x7fff001feda5 = 0xb;
    *(uint8_t*)0x7fff001feda4 = 0x76;
    *(uint8_t*)0x7fff001feda3 = 0xc1;
    *(uint8_t*)0x7fff001feda2 = 0x9a;
    *(uint8_t*)0x7fff001feda1 = 0x9c;
    *(uint64_t*)0x7fff001feda0 = v9234;

    // 0x181264725: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v10144;

    // 0x181264756: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9875;

    // 0x181264760: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v10218;

    // 0x181264772: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10239;

    // 0x181264779: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9989;

    // 0x181264781: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10277;

    // 0x181264790: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint64_t*)0x7fff001fed88 = v10294;

    // 0x1812647ac: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812647c8: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812647fa: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10422;

    // 0x18126480f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10452;

    // 0x181264834: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v10498;

    // 0x181264855: cmp edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18126486f: cmp r13d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126488c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10626;

    // 0x18126489a: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v10654;

    // 0x1812648ab: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v10687;

    // 0x1812648c6: mov dword ptr [rbp - 0x40], r10d
    *(uint32_t*)0x7fff001fedf0 = 0x1d3d31f0;

    // 0x1812648cd: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812648e4: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181264901: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10823;

    // 0x181264973: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xed;
    *(uint64_t*)0x7fff001fed78 = v10941;

    // 0x181264985: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10970;

    // 0x18126499c: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9333;

    // 0x1812649a7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812649e6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x1d;
    *(uint8_t*)0x7fff001fed86 = 0x4b;
    *(uint8_t*)0x7fff001fed85 = 0x2b;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11095;

    // 0x181264a7b: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v11269;

    // 0x181264a7f: lea eax, [rdi + 0x10]
    *(bytes<0>*)<sym> = t666;

    // 0x181264a82: and eax, 0x7ffffff
    *(bytes<0>*)<sym> = t667;

    // 0x181264a90: cmp eax, 0x10
    *(bytes<0>*)<sym> = t668;

    // 0x181264a97: add ecx, esi
    *(bytes<0>*)<sym> = t669;

    // 0x181264aad: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t670;

    // 0x181264ab7: and r11d, esi
    *(bytes<0>*)<sym> = t671;

    // 0x181264aba: add r11d, r9d
    *(bytes<0>*)<sym> = t672;

    // 0x181264ae1: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t673;
    *(uint8_t*)0x7fff001fecd6 = t674;
    *(uint8_t*)0x7fff001fecd5 = t675;
    *(uint8_t*)0x7fff001fecd4 = t676;
    *(uint8_t*)0x7fff001fecd3 = t677;
    *(uint8_t*)0x7fff001fecd2 = t678;
    *(uint8_t*)0x7fff001fecd1 = t679;
    *(uint64_t*)0x7fff001fecd0 = v11433;

    // 0x181264aec: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t680;
    *(uint8_t*)0x7fff001fedce = t681;
    *(uint8_t*)0x7fff001fedcd = t682;
    *(uint8_t*)0x7fff001fedcc = t683;
    *(uint8_t*)0x7fff001fedcb = t684;
    *(uint8_t*)0x7fff001fedca = t685;
    *(uint8_t*)0x7fff001fedc9 = t686;
    *(uint64_t*)0x7fff001fedc8 = v11452;

    // 0x181264b04: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t687;
    *(uint8_t*)0x7fff001fece6 = t688;
    *(uint8_t*)0x7fff001fece5 = t689;
    *(uint8_t*)0x7fff001fece4 = t690;
    *(uint8_t*)0x7fff001fece3 = t691;
    *(uint8_t*)0x7fff001fece2 = t692;
    *(uint8_t*)0x7fff001fece1 = t693;
    *(uint64_t*)0x7fff001fece0 = v11408;

    // 0x181264b24: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x29;
    *(uint8_t*)0x7fff001fecbe = 0xe0;
    *(uint8_t*)0x7fff001fecbd = 0xa;
    *(uint8_t*)0x7fff001fecbc = 0x86;
    *(uint8_t*)0x7fff001fecbb = 0xee;
    *(uint8_t*)0x7fff001fecba = 0x7;
    *(uint8_t*)0x7fff001fecb9 = 0xa8;
    *(uint64_t*)0x7fff001fecb8 = v11518;

    // 0x181264b38: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x9c;
    *(uint8_t*)0x7fff001fecae = 0xef;
    *(uint8_t*)0x7fff001fecad = 0x76;
    *(uint8_t*)0x7fff001fecac = 0x1c;
    *(uint8_t*)0x7fff001fecab = 0xf1;
    *(uint8_t*)0x7fff001fecaa = 0xc5;
    *(uint8_t*)0x7fff001feca9 = 0xde;
    *(uint64_t*)0x7fff001feca8 = v11540;

    // 0x181264b49: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0xff;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint64_t*)0x7fff001fecb0 = v11561;

    // 0x181264b60: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t694;
    *(uint8_t*)0x7fff001fedae = t695;
    *(uint8_t*)0x7fff001fedad = t696;
    *(uint8_t*)0x7fff001fedac = t697;
    *(uint8_t*)0x7fff001fedab = t698;
    *(uint8_t*)0x7fff001fedaa = t699;
    *(uint8_t*)0x7fff001feda9 = t700;
    *(uint64_t*)0x7fff001feda8 = v11600;

    // 0x181264b6b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t701;
    *(uint8_t*)0x7fff001fee1e = t702;
    *(uint8_t*)0x7fff001fee1d = t703;
    *(uint8_t*)0x7fff001fee1c = t704;
    *(uint8_t*)0x7fff001fee1b = t705;
    *(uint8_t*)0x7fff001fee1a = t706;
    *(uint8_t*)0x7fff001fee19 = t707;
    *(uint64_t*)0x7fff001fee18 = v11613;

    // 0x181264b76: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t708;
    *(uint8_t*)0x7fff001fecee = t709;
    *(uint8_t*)0x7fff001feced = t710;
    *(uint8_t*)0x7fff001fecec = t711;
    *(uint8_t*)0x7fff001feceb = t712;
    *(uint8_t*)0x7fff001fecea = t713;
    *(uint8_t*)0x7fff001fece9 = t714;
    *(uint64_t*)0x7fff001fece8 = v11626;

    // 0x181264b84: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t715;
    *(uint8_t*)0x7fff001fecf6 = t716;
    *(uint8_t*)0x7fff001fecf5 = t717;
    *(uint8_t*)0x7fff001fecf4 = t718;
    *(uint8_t*)0x7fff001fecf3 = t719;
    *(uint8_t*)0x7fff001fecf2 = t720;
    *(uint8_t*)0x7fff001fecf1 = t721;
    *(uint64_t*)0x7fff001fecf0 = v11639;

    // 0x181264b92: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t722;
    *(uint8_t*)0x7fff001fedd6 = t723;
    *(uint8_t*)0x7fff001fedd5 = t724;
    *(uint8_t*)0x7fff001fedd4 = t725;
    *(uint8_t*)0x7fff001fedd3 = t726;
    *(uint8_t*)0x7fff001fedd2 = t727;
    *(uint8_t*)0x7fff001fedd1 = t728;
    *(uint64_t*)0x7fff001fedd0 = v11652;

    // 0x181264b9d: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = t729;
    *(uint8_t*)0x7fff001fecde = t730;
    *(uint8_t*)0x7fff001fecdd = t731;
    *(uint8_t*)0x7fff001fecdc = t732;
    *(uint8_t*)0x7fff001fecdb = t733;
    *(uint8_t*)0x7fff001fecda = t734;
    *(uint8_t*)0x7fff001fecd9 = t735;
    *(uint64_t*)0x7fff001fecd8 = v11665;

    // 0x181264bab: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v11678;

    // 0x181264bb9: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11691;

    // 0x181264bc7: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t736;
    *(uint8_t*)0x7fff001fed66 = t737;
    *(uint8_t*)0x7fff001fed65 = t738;
    *(uint8_t*)0x7fff001fed64 = t739;
    *(uint8_t*)0x7fff001fed63 = t740;
    *(uint8_t*)0x7fff001fed62 = t741;
    *(uint8_t*)0x7fff001fed61 = t742;
    *(uint64_t*)0x7fff001fed60 = v11704;

    // 0x181264bd5: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = t743;
    *(uint8_t*)0x7fff001feca6 = t744;
    *(uint8_t*)0x7fff001feca5 = t745;
    *(uint8_t*)0x7fff001feca4 = t746;
    *(uint8_t*)0x7fff001feca3 = t747;
    *(uint8_t*)0x7fff001feca2 = t748;
    *(uint8_t*)0x7fff001feca1 = t749;
    *(uint64_t*)0x7fff001feca0 = v11717;

    // 0x181264be8: mov qword ptr [rdx + r8], rdi
    *(uint8_t*)0x7fff001fed27 = t750;
    *(uint8_t*)0x7fff001fed26 = t751;
    *(uint8_t*)0x7fff001fed25 = t752;
    *(uint8_t*)0x7fff001fed24 = t753;
    *(uint8_t*)0x7fff001fed23 = t754;
    *(uint8_t*)0x7fff001fed22 = t755;
    *(uint8_t*)0x7fff001fed21 = t756;
    *(uint64_t*)0x7fff001fed20 = v11730;

    // 0x181264c00: mov qword ptr [rbx + rsi], rdx
    *(uint64_t*)0x7fff001fed20 = v11763;

    // 0x181264c13: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t757;
    *(uint8_t*)0x7fff001fedfe = t758;
    *(uint8_t*)0x7fff001fedfd = t759;
    *(uint8_t*)0x7fff001fedfc = t760;
    *(uint8_t*)0x7fff001fedfb = t761;
    *(uint8_t*)0x7fff001fedfa = t762;
    *(uint8_t*)0x7fff001fedf9 = t763;
    *(uint64_t*)0x7fff001fedf8 = v11788;

    // 0x181264c1a: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t764;
    *(uint8_t*)0x7fff001fee06 = t765;
    *(uint8_t*)0x7fff001fee05 = t766;
    *(uint8_t*)0x7fff001fee04 = t767;
    *(uint8_t*)0x7fff001fee03 = t768;
    *(uint8_t*)0x7fff001fee02 = t769;
    *(uint8_t*)0x7fff001fee01 = t770;
    *(uint64_t*)0x7fff001fee00 = v11807;

    // 0x181264c4d: mov ecx, esi
    *(bytes<0>*)<sym> = t771;

    // 0x181264c7b: mov ecx, esi
    *(bytes<0>*)<sym> = t772;

    // 0x181264ca7: mov ecx, edi
    *(bytes<0>*)<sym> = t773;

    // 0x181264cbd: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t774;
    *(uint8_t*)0x7fff001fed5e = t775;
    *(uint8_t*)0x7fff001fed5d = t776;
    *(uint8_t*)0x7fff001fed5c = t777;
    *(uint8_t*)0x7fff001fed5b = t778;
    *(uint8_t*)0x7fff001fed5a = t779;
    *(uint8_t*)0x7fff001fed59 = t780;
    *(uint64_t*)0x7fff001fed58 = v12015;

    // 0x181264ce0: cmp rsi, rcx
    *(bytes<0>*)<sym> = t781;

    // 0x181264cf8: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = t782;

    // 0x181264d08: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t783;
    *(uint8_t*)0x7fff001fedde = t784;
    *(uint8_t*)0x7fff001feddd = t785;
    *(uint8_t*)0x7fff001feddc = t786;
    *(uint8_t*)0x7fff001feddb = t787;
    *(uint8_t*)0x7fff001fedda = t788;
    *(uint8_t*)0x7fff001fedd9 = t789;
    *(uint64_t*)0x7fff001fedd8 = v11901;

    // 0x181264d25: mov ecx, esi
    *(bytes<0>*)<sym> = t790;

    // 0x181264d4c: cmp r12, rcx
    *(bytes<0>*)<sym> = t791;

    // 0x181264d53: mov r9d, esi
    *(bytes<0>*)<sym> = t792;

    // 0x181264d56: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = t792;

    // 0x181264d7f: mov ecx, esi
    *(bytes<0>*)<sym> = t793;

    // 0x181264d8e: and r9d, eax
    *(bytes<0>*)<sym> = t794;

    // 0x181264d94: mov dword ptr [rbp - 0xa8], r9d
    *(uint8_t*)0x7fff001fed8b = t795;
    *(uint8_t*)0x7fff001fed8a = t796;
    *(uint8_t*)0x7fff001fed89 = t797;
    *(uint32_t*)0x7fff001fed88 = v12256;

    // 0x181264da7: cmp r11, rcx
    *(bytes<0>*)<sym> = t798;

    // 0x181264dad: mov r9d, eax
    *(bytes<0>*)<sym> = t799;

    // 0x181264db0: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = t799;

    // 0x181264ddc: mov ecx, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x181264e0c: mov ecx, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x181264e21: and eax, r9d
    *(bytes<0>*)<sym> = t801;

    // 0x181264e24: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t802;
    *(uint8_t*)0x7fff001fedbe = t803;
    *(uint8_t*)0x7fff001fedbd = t804;
    *(uint8_t*)0x7fff001fedbc = t805;
    *(uint8_t*)0x7fff001fedbb = t806;
    *(uint8_t*)0x7fff001fedba = t807;
    *(uint8_t*)0x7fff001fedb9 = t808;
    *(uint64_t*)0x7fff001fedb8 = v12421;

    // 0x181264e49: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12464;

    // 0x181264e60: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf4cd914542c9cadc;

    // 0x181264e76: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v12511;

    // 0x181264e98: mov ecx, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x181264eaa: mov dword ptr [rcx + r8], esi
    *(uint32_t*)0x7fff001fed20 = 0x1d3d31f0;

    // 0x181264ec3: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001fed27 = 0x1d;
    *(uint8_t*)0x7fff001fed26 = 0x4b;
    *(uint8_t*)0x7fff001fed25 = 0x2b;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x74;
    *(uint8_t*)0x7fff001fed22 = 0xf3;
    *(uint8_t*)0x7fff001fed21 = 0xd9;
    *(uint64_t*)0x7fff001fed20 = v12584;

    // 0x181264edb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa95a330318c023f;

    // 0x181264f07: mov ecx, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x181264f30: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4ccc0eebd059e4e1;

    // 0x181264f39: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181264f5d: mov ecx, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x181264f8b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12831;

    // 0x18126507d: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t809;
    *(uint8_t*)0x7fff001fecfe = t810;
    *(uint8_t*)0x7fff001fecfd = t811;
    *(uint8_t*)0x7fff001fecfc = t812;
    *(uint8_t*)0x7fff001fecfb = t813;
    *(uint8_t*)0x7fff001fecfa = t814;
    *(uint8_t*)0x7fff001fecf9 = t815;
    *(uint64_t*)0x7fff001fecf8 = v12918;

    // 0x18126508b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13128;

    // 0x181265099: movsd xmm0, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t816;

    // 0x18126509e: movsd xmm1, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t817;

    // 0x1812650a3: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t818;

    // 0x1812650df: movups xmmword ptr [rcx + rsi], xmm1
    *(uint8_t*)0x7fff001ff17f = t764;
    *(uint8_t*)0x7fff001ff17e = t765;
    *(uint8_t*)0x7fff001ff17d = t766;
    *(uint8_t*)0x7fff001ff17c = t767;
    *(uint8_t*)0x7fff001ff17b = t768;
    *(uint8_t*)0x7fff001ff17a = t769;
    *(uint8_t*)0x7fff001ff179 = t770;
    *(uint8_t*)0x7fff001ff178 = t819;
    *(uint8_t*)0x7fff001ff177 = t757;
    *(uint8_t*)0x7fff001ff176 = t758;
    *(uint8_t*)0x7fff001ff175 = t759;
    *(uint8_t*)0x7fff001ff174 = t760;
    *(uint8_t*)0x7fff001ff173 = t761;
    *(uint8_t*)0x7fff001ff172 = t762;
    *(uint8_t*)0x7fff001ff171 = t763;
    *(uint128_t*)0x7fff001ff170 = v13160;

    // 0x1812650fc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbdc2f2dba5fd4eab;

    // 0x18126513e: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13145;

    // 0x18126515b: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13379;

    // 0x18126523f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13650;

    // 0x181265290: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x810d0ac62ba905bc;

    // 0x1812652d4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x8c;
    *(uint8_t*)0x7fff001fee06 = 0xe8;
    *(uint8_t*)0x7fff001fee05 = 0xeb;
    *(uint8_t*)0x7fff001fee04 = 0x68;
    *(uint8_t*)0x7fff001fee03 = 0x67;
    *(uint8_t*)0x7fff001fee02 = 0xc7;
    *(uint8_t*)0x7fff001fee01 = 0x7;
    *(uint64_t*)0x7fff001fee00 = v13825;

    // 0x181265312: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13770;

    // 0x181265320: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t820;
    *(uint8_t*)0x7fff001fedfe = t821;
    *(uint8_t*)0x7fff001fedfd = t822;
    *(uint8_t*)0x7fff001fedfc = t823;
    *(uint8_t*)0x7fff001fedfb = t824;
    *(uint8_t*)0x7fff001fedfa = t825;
    *(uint8_t*)0x7fff001fedf9 = t826;
    *(uint64_t*)0x7fff001fedf8 = v13930;

    // 0x181265339: and eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t827;

    // 0x18126533c: and eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t828;

    // 0x18126535e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13998;

    // 0x181265377: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14041;

    // 0x18126537e: and eax, ecx
    *(bytes<0>*)<sym> = t829;

    // 0x181265380: and eax, 1
    *(bytes<0>*)<sym> = t830;

    // 0x181265394: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t831;
    *(uint8_t*)0x7fff001fee46 = t832;
    *(uint8_t*)0x7fff001fee45 = t833;
    *(uint8_t*)0x7fff001fee44 = t834;
    *(uint8_t*)0x7fff001fee43 = t835;
    *(uint8_t*)0x7fff001fee42 = t836;
    *(uint8_t*)0x7fff001fee41 = t837;
    *(uint64_t*)0x7fff001fee40 = v13938;

    // 0x181265397: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t838;
    *(uint8_t*)0x7fff001feebe = t839;
    *(uint8_t*)0x7fff001feebd = t840;
    *(uint8_t*)0x7fff001feebc = t841;
    *(uint8_t*)0x7fff001feebb = t842;
    *(uint8_t*)0x7fff001feeba = t843;
    *(uint8_t*)0x7fff001feeb9 = t844;
    *(uint64_t*)0x7fff001feeb8 = v14081;

    // 0x1812654c0: mov eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t792;

    // 0x1812654cc: movzx r8d, al
    *(bytes<0>*)<sym> = t845;
    *(bytes<0>*)<sym> = t846;

    // 0x1812654d0: and r8d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t847;

    // 0x1812654d4: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t848;
    *(uint8_t*)0x7fff001fee2e = t849;
    *(uint8_t*)0x7fff001fee2d = t850;
    *(uint8_t*)0x7fff001fee2c = t851;
    *(uint8_t*)0x7fff001fee2b = t852;
    *(uint8_t*)0x7fff001fee2a = t853;
    *(uint8_t*)0x7fff001fee29 = t854;
    *(uint64_t*)0x7fff001fee28 = v14493;

    // 0x1812654f3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t855;
    *(uint8_t*)0x7fff001fedd6 = t856;
    *(uint8_t*)0x7fff001fedd5 = t857;
    *(uint8_t*)0x7fff001fedd4 = t858;
    *(uint8_t*)0x7fff001fedd3 = t859;
    *(uint8_t*)0x7fff001fedd2 = t860;
    *(uint8_t*)0x7fff001fedd1 = t861;
    *(uint64_t*)0x7fff001fedd0 = v14540;

    // 0x181265534: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14627;

    // 0x181265549: mov qword ptr [r13 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t862;
    *(uint8_t*)0x7fff001feec6 = t863;
    *(uint8_t*)0x7fff001feec5 = t864;
    *(uint8_t*)0x7fff001feec4 = t865;
    *(uint8_t*)0x7fff001feec3 = t866;
    *(uint8_t*)0x7fff001feec2 = t867;
    *(uint8_t*)0x7fff001feec1 = t868;
    *(uint64_t*)0x7fff001feec0 = v14415;

    // 0x181265578: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14711;

    // 0x181265582: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14736;

    // 0x1812655b6: mov qword ptr [r13 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t869;
    *(uint8_t*)0x7fff001feefe = t870;
    *(uint8_t*)0x7fff001feefd = t871;
    *(uint8_t*)0x7fff001feefc = t872;
    *(uint8_t*)0x7fff001feefb = t873;
    *(uint8_t*)0x7fff001feefa = t874;
    *(uint8_t*)0x7fff001feef9 = t875;
    *(uint64_t*)0x7fff001feef8 = v14520;

    // 0x1812655bd: mov qword ptr [r13 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t876;
    *(uint8_t*)0x7fff001fef8e = t877;
    *(uint8_t*)0x7fff001fef8d = t878;
    *(uint8_t*)0x7fff001fef8c = t879;
    *(uint8_t*)0x7fff001fef8b = t880;
    *(uint8_t*)0x7fff001fef8a = t881;
    *(uint8_t*)0x7fff001fef89 = t882;
    *(uint64_t*)0x7fff001fef88 = v14833;

    // 0x1812655c4: mov qword ptr [r13 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t883;
    *(uint8_t*)0x7fff001fef86 = t884;
    *(uint8_t*)0x7fff001fef85 = t885;
    *(uint8_t*)0x7fff001fef84 = t886;
    *(uint8_t*)0x7fff001fef83 = t887;
    *(uint8_t*)0x7fff001fef82 = t888;
    *(uint8_t*)0x7fff001fef81 = t889;
    *(uint64_t*)0x7fff001fef80 = v14825;

    // 0x18126566e: mov qword ptr [r10 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v14958;

    // 0x18126568e: mov qword ptr [r10 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14942;

    // 0x1812656a7: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t890;
    *(uint8_t*)0x7fff001fee2e = t891;
    *(uint8_t*)0x7fff001fee2d = t892;
    *(uint8_t*)0x7fff001fee2c = t893;
    *(uint8_t*)0x7fff001fee2b = t894;
    *(uint8_t*)0x7fff001fee2a = t895;
    *(uint8_t*)0x7fff001fee29 = t896;
    *(uint64_t*)0x7fff001fee28 = v15097;

    // 0x181265761: mov qword ptr [r10 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15013;

    // 0x181265781: mov qword ptr [r10 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = t897;
    *(uint8_t*)0x7fff001fefce = t898;
    *(uint8_t*)0x7fff001fefcd = t899;
    *(uint8_t*)0x7fff001fefcc = t900;
    *(uint8_t*)0x7fff001fefcb = t901;
    *(uint8_t*)0x7fff001fefca = t902;
    *(uint8_t*)0x7fff001fefc9 = t903;
    *(uint64_t*)0x7fff001fefc8 = v15442;

    // 0x181265788: mov qword ptr [r10 + 0x180], rbx
    *(uint8_t*)0x7fff001fefc7 = t904;
    *(uint8_t*)0x7fff001fefc6 = t905;
    *(uint8_t*)0x7fff001fefc5 = t906;
    *(uint8_t*)0x7fff001fefc4 = t907;
    *(uint8_t*)0x7fff001fefc3 = t908;
    *(uint8_t*)0x7fff001fefc2 = t909;
    *(uint8_t*)0x7fff001fefc1 = t910;
    *(uint64_t*)0x7fff001fefc0 = v15434;

    // 0x1812657ea: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t911;
    *(uint8_t*)0x7fff001fefde = t912;
    *(uint8_t*)0x7fff001fefdd = t913;
    *(uint8_t*)0x7fff001fefdc = t914;
    *(uint8_t*)0x7fff001fefdb = t915;
    *(uint8_t*)0x7fff001fefda = t916;
    *(uint8_t*)0x7fff001fefd9 = t917;
    *(uint64_t*)0x7fff001fefd8 = v15554;

    // 0x1803f1313: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x1803f1318;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t918;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t919;

    // 0x1803f1320: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x1803f1325;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t920;
    *(uint8_t*)0x7fff001feff6 = t921;
    *(uint8_t*)0x7fff001feff5 = t922;
    *(uint8_t*)0x7fff001feff4 = t923;
    *(uint8_t*)0x7fff001feff3 = t924;
    *(uint8_t*)0x7fff001feff2 = t925;
    *(uint8_t*)0x7fff001feff1 = t926;
    *(uint64_t*)0x7fff001feff0 = v15833;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t927;
    *(uint8_t*)0x7fff001fefee = t928;
    *(uint8_t*)0x7fff001fefed = t929;
    *(uint8_t*)0x7fff001fefec = t930;
    *(uint8_t*)0x7fff001fefeb = t931;
    *(uint8_t*)0x7fff001fefea = t932;
    *(uint8_t*)0x7fff001fefe9 = t933;
    *(uint64_t*)0x7fff001fefe8 = v15837;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v15847;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t934;
    *(uint8_t*)0x7fff001fefde = t935;
    *(uint8_t*)0x7fff001fefdd = t936;
    *(uint8_t*)0x7fff001fefdc = t937;
    *(uint8_t*)0x7fff001fefdb = t938;
    *(uint8_t*)0x7fff001fefda = t939;
    *(uint8_t*)0x7fff001fefd9 = t940;
    *(uint64_t*)0x7fff001fefd8 = v15853;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t941;
    *(uint8_t*)0x7fff001fefd6 = t942;
    *(uint8_t*)0x7fff001fefd5 = t943;
    *(uint8_t*)0x7fff001fefd4 = t944;
    *(uint8_t*)0x7fff001fefd3 = t945;
    *(uint8_t*)0x7fff001fefd2 = t946;
    *(uint8_t*)0x7fff001fefd1 = t947;
    *(uint64_t*)0x7fff001fefd0 = v15811;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t948;
    *(uint8_t*)0x7fff001fefce = t949;
    *(uint8_t*)0x7fff001fefcd = t950;
    *(uint8_t*)0x7fff001fefcc = t951;
    *(uint8_t*)0x7fff001fefcb = t952;
    *(uint8_t*)0x7fff001fefca = t953;
    *(uint8_t*)0x7fff001fefc9 = t954;
    *(uint64_t*)0x7fff001fefc8 = v15845;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;
```
