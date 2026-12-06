# Devirtualized pseudocode — chain bdll_1803f3dcf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f3dcf` |
| seed | `0x7978dbfd8418d020` |
| insns_emulated | `4000` |
| expected_insns | `1733` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dcc9e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2480 |
| raw mem_writes | 4722 |
| stmts after lifting | 4782 |
| constant-only writes before fold | 2943 |
| constant-only writes after fold  | 2943 |
| byte-stores coalesced | 234 |
| stmts killed by DCE | 2146 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dcca0
```

## CSE common sub-expressions

```
    t1 = (v5930 + v2054)
    t2 = (v9697 - v9704)
    t3 = (v9714 + v9706)
    t4 = (v9730 - v9704)
    t5 = (v9732 - v9726)
    t6 = (v9792 + v9776)
    t7 = -(v9776)
    t8 = (v9794 + v9812)
    t9 = (v9784 - v9812)
   t10 = (v9834 + v9816)
   t11 = (v9857 - v9850)
   t12 = (v9867 + v9859)
   t13 = (v9910 - v9897)
   t14 = (v9926 + v9918)
   t15 = (v9869 - v9897)
   t16 = (v9897 + v9850)
   t17 = (v9936 - v9952)
   t18 = (v9944 + v9952)
   t19 = (v9972 + v9964)
   t20 = (v9974 + v9982)
   t21 = (v10063 + v9996)
   t22 = -(v10088)
   t23 = concat(extract<63:8>(v10151), 0x1)
   t24 = (v10191 + v10088)
   t25 = zext<?>(v12136)
   t26 = (v12306 - v12108)
   t27 = (v12316 - v12299)
   t28 = (v12326 + v12318)
   t29 = (v12299 + v12108)
   t30 = (v12340 + v12336)
   t31 = (v12378 - v12371)
   t32 = (v12388 + v12380)
   t33 = (v12371 + v12108)
   t34 = (v12415 + v12411)
   t35 = (v12440 - v12433)
   t36 = (v12433 + v12108)
   t37 = (v12442 + v12460)
   t38 = (v12093 - v12458)
   t39 = (v12529 + v12522)
   t40 = (v12548 - v12472)
   t41 = (v12564 + v12556)
   t42 = (v12462 - v12472)
   t43 = (v12621 - v12574)
   t44 = (v12637 + v12458)
   t45 = (v12472 + v12639)
   t46 = (v12658 + v12574)
   t47 = zext<?>(v12682)
   t48 = zext<?>(v12685)
   t49 = zext<?>(v12693)
   t50 = zext<?>(v12696)
   t51 = (v12704 >> 0x1c)
   t52 = zext<?>(v12713)
   t53 = zext<?>(v12716)
   t54 = zext<?>(v12732)
   t55 = zext<?>(v12741)
   t56 = (v12733 << 0x1c)
   t57 = (v12697 | v12749)
   t58 = (v12763 >> 0x38)
   t59 = concat(extract<63:8>(v12765), (extract<7:0>(v12765) + zext<?>(v12774)))
   t60 = (v12788 & v12756)
   t61 = zext<?>(v12798)
   t62 = (v12799 << 0x38)
   t63 = (v12790 | v12801)
   t64 = (v12836 - zext<?>(v12830))
   t65 = (v12848 + zext<?>(v12860))
   t66 = zext<?>(v12874)
   t67 = zext<?>(v12877)
   t68 = zext<?>(v12880)
   t69 = (v12911 - v12904)
   t70 = (v12921 + v12913)
   t71 = (v12904 + v12680)
   t72 = (v12937 + v12933)
   t73 = (v12990 - v12680)
   t74 = (v12992 + v12970)
   t75 = (v13000 - v13010)
   t76 = (v13025 + v13017)
   t77 = (v13039 - v13010)
   t78 = (v13041 - v13035)
   t79 = (v13057 + v13049)
   t80 = (v13010 + v12680)
   t81 = (v13067 + v13035)
   t82 = (v13088 + v13107)
   t83 = (v12308 - v13160)
   t84 = (v13175 + v13167)
   t85 = (v13160 + v13075)
   t86 = (v13189 + v13185)
   t87 = (v13207 + v12977)
   t88 = (v13222 - v13214)
   t89 = (v13232 + v13224)
   t90 = concat(extract<63:8>(v13224), 0x0)
   t91 = concat(extract<63:8>(v13224), 0x1)
   t92 = concat(extract<63:8>(v13253), 0x7c)
   t93 = (v13257 + v13214)
   t94 = (v13850 ^ v13846)
   t95 = (v13852 * v13846)
   t96 = (v13863 >> 0x3c)
   t97 = (v13900 >> 0x20)
   t98 = zext<?>(v13911)
   t99 = (v13904 >> (zext<64>(extract<7:0>(v13865)) & 0x3f))
  t100 = (v13914 ^ v13859)
  t101 = (v13921 * v13846)
  t102 = (v13934 ^ v13932)
  t103 = (v13936 * v13932)
  t104 = (v13947 >> 0x3c)
  t105 = (v13956 >> 0x20)
  t106 = zext<?>(v13967)
  t107 = (v13960 >> (zext<64>(extract<7:0>(v13949)) & 0x3f))
  t108 = (v13970 ^ v13943)
  t109 = (v13977 * v13932)
  t110 = (v13928 ^ v13984)
  t111 = (v14035 ^ v14028)
  t112 = (v14050 ^ v14048)
  t113 = (v14052 * v14048)
  t114 = (v14063 >> 0x3c)
  t115 = (v14072 >> 0x20)
  t116 = zext<?>(v14083)
  t117 = (v14076 >> (zext<64>(extract<7:0>(v14065)) & 0x3f))
  t118 = (v14086 ^ v14059)
  t119 = (v14104 * v14048)
  t120 = (v14111 ^ v13984)
  t121 = (v14122 ^ v14115)
  t122 = (v14124 | v14037)
  t123 = concat(0x5daa2695cb56c8, ((v14140 == 1) ? 0x1 : 0x0))
  t124 = (v14146 ^ v14144)
  t125 = (v14148 * v14144)
  t126 = (v14159 >> 0x3c)
  t127 = (v14168 >> 0x20)
  t128 = zext<?>(v14179)
  t129 = (v14172 >> (zext<64>(extract<7:0>(v14161)) & 0x3f))
  t130 = concat(0x5daa2695cb56c8, (((v14140 == 1) ? 0x1 : 0x0) & 0x1))
  t131 = (v14182 ^ v14155)
  t132 = (v14196 * v14144)
  t133 = (v14203 ^ v13984)
  t134 = concat(0x0, ((v14229 == 1) ? 0x1 : 0x0))
  t135 = (v14241 ^ v14239)
  t136 = (v14243 * v14239)
  t137 = (v14254 >> 0x3c)
  t138 = (v14263 >> 0x20)
  t139 = zext<?>(v14274)
  t140 = (v14267 >> (zext<64>(extract<7:0>(v14256)) & 0x3f))
  t141 = zext<?>(v14285)
  t142 = zext<?>(v14288)
  t143 = (v14277 ^ v14250)
  t144 = (v14307 * v14239)
  t145 = (v14314 ^ v13984)
  t146 = (v14336 - v13844)
  t147 = (v14338 - v14026)
  t148 = (v14380 + v14372)
  t149 = (v14382 * v14289)
  t150 = (v14359 + v14521)
  t151 = (v14536 + v14346)
  t152 = (v14546 - v14538)
  t153 = concat(extract<63:8>(v14660), 0x0)
  t154 = (v14878 - v14521)
  t155 = (v14902 + v14894)
  t156 = (v14538 + v12013)
  t157 = (v14928 + v14920)
  t158 = (v15044 | v14289)
  t159 = (v14998 * v15051)
  t160 = (v15111 - v15104)
  t161 = (v15113 + v15121)
  t162 = (v15145 - v15137)
  t163 = (v15094 + v15147)
  t164 = (v15176 - v15137)
  t165 = (v15178 - v15172)
  t166 = (v15186 + v15121)
  t167 = (v15204 - v15172)
  t168 = (v15172 + v15137)
  t169 = (v15230 | v15013)
  t170 = (v15202 * v15232)
  t171 = (v15212 - v15239)
  t172 = (v15220 + v15239)
  t173 = (v15259 + v15251)
  t174 = (v15303 - v15296)
  t175 = (v15305 + v15313)
  t176 = (v15337 - v15329)
  t177 = (v15339 + v15313)
  t178 = (v15368 - v15355)
  t179 = (v15384 + v15376)
  t180 = (v15386 * v15232)
  t181 = (v15398 - v15355)
  t182 = (v15355 + v15329)
  t183 = (v15406 - v15394)
  t184 = (v15414 + v15394)
  t185 = (v15438 + v15430)
  t186 = (v15471 - v12458)
  t187 = (v15473 + v15481)
  t188 = (v15483 * v15051)
  t189 = (v15491 + v12639)
  t190 = concat(0x0, ((v14229 == 0) ? 0x1 : 0x0))
  t191 = concat(0x0, (((v14229 == 0) ? 0x1 : 0x0) | ((v14042 == 0) ? 0x1 : 0x0)))
  t192 = concat(extract<63:8>(v15495), ((v14129 == 0) ? 0x1 : 0x0))
  t193 = concat(0x0, ((((v14229 == 0) ? 0x1 : 0x0) | ((v14042 == 0) ? 0x1 : 0x0)) | ((v14129 == 0) ? 0x1 : 0x0)))
  t194 = concat(extract<63:8>(v15495), 0x56)
  t195 = concat(extract<63:8>(v15495), (0x56 & ((((v14229 == 0) ? 0x1 : 0x0) | ((v14042 == 0) ? 0x1 : 0x0)) | ((v14129 == 0) ? 0x1 : 0x0))))
  t196 = (v15559 - v15561)
  t197 = zext<?>(v15572)
  t198 = (v15563 * v15575)
  t199 = (v15582 + v15561)
  t200 = -(v15561)
  t201 = -((v15557 + zext<?>(v15609)))
  t202 = (v15617 * v15661)
  t203 = (v15674 * v15607)
  t204 = extract<127:64>((zext<?>(v15674) * zext<?>(v15607)))
  t205 = (v15677 | v15672)
  t206 = (v15676 + v15561)
  t207 = ((v15681 + v15557) + zext<?>(v15690))
  t208 = (v15726 * v15575)
  t209 = (v15732 + v15728)
  t210 = -(v15557)
  t211 = -(zext<?>(v15761))
  t212 = (v15769 * v15661)
  t213 = (v15759 * v15661)
  t214 = (v15781 + v15557)
  t215 = (v15777 + zext<?>(v15787))
  t216 = (v15825 - v15823)
  t217 = (v15835 + v15827)
  t218 = (v15837 * v15228)
  t219 = (v15845 + v15823)
  t220 = (v15857 - v15849)
  t221 = (v14861 - v15849)
  t222 = (v15887 + v15879)
  t223 = (v15849 + v12013)
  t224 = (v15913 + v15905)
  t225 = (v16022 * v15228)
  t226 = (v16012 - v16030)
  t227 = (v16042 + v16034)
  t228 = (v16064 + v16056)
  t229 = (v16094 + v16030)
  t230 = (v16126 + v16118)
  t231 = (v16128 + v14962)
  t232 = zext<?>(v16220)
  t233 = zext<?>(v16231)
  t234 = (v16338 * v16336)
  t235 = (v16344 >> 0x20)
  t236 = (v16353 >> 0x3c)
  t237 = (v16346 >> (zext<64>(extract<7:0>(v16355)) & 0x3f))
  t238 = (v16362 ^ v16340)
  t239 = (v16369 * v16336)
  t240 = (v16376 ^ v16334)
  t241 = (v16387 * v16380)
  t242 = -(v16389)
  t243 = (v16405 * v16380)
  t244 = -(v16407)
  t245 = (v16423 * v16380)
  t246 = -(v16425)
  t247 = (v16441 * v16380)
  t248 = -(v16443)
  t249 = (v16459 * v16380)
  t250 = (v16465 ^ v16334)
  t251 = (v16467 ^ v16461)
  t252 = (v16481 * v16380)
  t253 = (v16487 - v16483)
  t254 = extract<63:56>(v2059)
  t255 = extract<55:48>(v2059)
  t256 = extract<47:40>(v2059)
  t257 = extract<39:32>(v2059)
  t258 = extract<31:24>(v2059)
  t259 = extract<23:16>(v2059)
  t260 = extract<15:8>(v2059)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2054)
  t297 = extract<55:48>(v2054)
  t298 = extract<47:40>(v2054)
  t299 = extract<39:32>(v2054)
  t300 = extract<31:24>(v2054)
  t301 = extract<23:16>(v2054)
  t302 = extract<15:8>(v2054)
  t303 = extract<63:56>(v2051)
  t304 = extract<55:48>(v2051)
  t305 = extract<47:40>(v2051)
  t306 = extract<39:32>(v2051)
  t307 = extract<31:24>(v2051)
  t308 = extract<23:16>(v2051)
  t309 = extract<15:8>(v2051)
  t310 = extract<63:56>(v2247)
  t311 = extract<55:48>(v2247)
  t312 = extract<47:40>(v2247)
  t313 = extract<39:32>(v2247)
  t314 = extract<31:24>(v2247)
  t315 = extract<23:16>(v2247)
  t316 = extract<15:8>(v2247)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2053)
  t325 = extract<55:48>(v2053)
  t326 = extract<47:40>(v2053)
  t327 = extract<39:32>(v2053)
  t328 = extract<31:24>(v2053)
  t329 = extract<23:16>(v2053)
  t330 = extract<15:8>(v2053)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v5936)
  t339 = extract<55:48>(v5936)
  t340 = extract<47:40>(v5936)
  t341 = extract<39:32>(v5936)
  t342 = extract<31:24>(v5936)
  t343 = extract<23:16>(v5936)
  t344 = extract<15:8>(v5936)
  t345 = extract<63:56>(v5965)
  t346 = extract<55:48>(v5965)
  t347 = extract<47:40>(v5965)
  t348 = extract<39:32>(v5965)
  t349 = extract<31:24>(v5965)
  t350 = extract<23:16>(v5965)
  t351 = extract<15:8>(v5965)
  t352 = extract<63:56>(v6006)
  t353 = extract<55:48>(v6006)
  t354 = extract<47:40>(v6006)
  t355 = extract<39:32>(v6006)
  t356 = extract<31:24>(v6006)
  t357 = extract<23:16>(v6006)
  t358 = extract<15:8>(v6006)
  t359 = extract<63:56>(v6019)
  t360 = extract<55:48>(v6019)
  t361 = extract<47:40>(v6019)
  t362 = extract<39:32>(v6019)
  t363 = extract<31:24>(v6019)
  t364 = extract<23:16>(v6019)
  t365 = extract<15:8>(v6019)
  t366 = extract<63:56>(v6032)
  t367 = extract<55:48>(v6032)
  t368 = extract<47:40>(v6032)
  t369 = extract<39:32>(v6032)
  t370 = extract<31:24>(v6032)
  t371 = extract<23:16>(v6032)
  t372 = extract<15:8>(v6032)
  t373 = extract<63:56>(v6045)
  t374 = extract<55:48>(v6045)
  t375 = extract<47:40>(v6045)
  t376 = extract<39:32>(v6045)
  t377 = extract<31:24>(v6045)
  t378 = extract<23:16>(v6045)
  t379 = extract<15:8>(v6045)
  t380 = extract<63:56>(v6110)
  t381 = extract<55:48>(v6110)
  t382 = extract<47:40>(v6110)
  t383 = extract<39:32>(v6110)
  t384 = extract<31:24>(v6110)
  t385 = extract<23:16>(v6110)
  t386 = extract<15:8>(v6110)
  t387 = extract<63:56>(v9838)
  t388 = extract<55:48>(v9838)
  t389 = extract<47:40>(v9838)
  t390 = extract<39:32>(v9838)
  t391 = extract<31:24>(v9838)
  t392 = extract<23:16>(v9838)
  t393 = extract<15:8>(v9838)
  t394 = extract<63:56>(v9986)
  t395 = extract<55:48>(v9986)
  t396 = extract<47:40>(v9986)
  t397 = extract<39:32>(v9986)
  t398 = extract<31:24>(v9986)
  t399 = extract<23:16>(v9986)
  t400 = extract<15:8>(v9986)
  t401 = extract<63:56>(v10067)
  t402 = extract<55:48>(v10067)
  t403 = extract<47:40>(v10067)
  t404 = extract<39:32>(v10067)
  t405 = extract<31:24>(v10067)
  t406 = extract<23:16>(v10067)
  t407 = extract<15:8>(v10067)
  t408 = extract<63:56>(v10151)
  t409 = extract<55:48>(v10151)
  t410 = extract<47:40>(v10151)
  t411 = extract<39:32>(v10151)
  t412 = extract<31:24>(v10151)
  t413 = extract<23:16>(v10151)
  t414 = extract<15:8>(v10151)
  t415 = extract<63:56>(v10195)
  t416 = extract<55:48>(v10195)
  t417 = extract<47:40>(v10195)
  t418 = extract<39:32>(v10195)
  t419 = extract<31:24>(v10195)
  t420 = extract<23:16>(v10195)
  t421 = extract<15:8>(v10195)
  t422 = extract<63:56>(v11488)
  t423 = extract<55:48>(v11488)
  t424 = extract<47:40>(v11488)
  t425 = extract<39:32>(v11488)
  t426 = extract<31:24>(v11488)
  t427 = extract<23:16>(v11488)
  t428 = extract<15:8>(v11488)
  t429 = extract<63:56>(v12026)
  t430 = extract<55:48>(v12026)
  t431 = extract<47:40>(v12026)
  t432 = extract<39:32>(v12026)
  t433 = extract<31:24>(v12026)
  t434 = extract<23:16>(v12026)
  t435 = extract<15:8>(v12026)
  t436 = extract<63:56>(v12039)
  t437 = extract<55:48>(v12039)
  t438 = extract<47:40>(v12039)
  t439 = extract<39:32>(v12039)
  t440 = extract<31:24>(v12039)
  t441 = extract<23:16>(v12039)
  t442 = extract<15:8>(v12039)
  t443 = extract<63:56>(v12052)
  t444 = extract<55:48>(v12052)
  t445 = extract<47:40>(v12052)
  t446 = extract<39:32>(v12052)
  t447 = extract<31:24>(v12052)
  t448 = extract<23:16>(v12052)
  t449 = extract<15:8>(v12052)
  t450 = extract<63:56>(v12065)
  t451 = extract<55:48>(v12065)
  t452 = extract<47:40>(v12065)
  t453 = extract<39:32>(v12065)
  t454 = extract<31:24>(v12065)
  t455 = extract<23:16>(v12065)
  t456 = extract<15:8>(v12065)
  t457 = extract<63:56>(v12078)
  t458 = extract<55:48>(v12078)
  t459 = extract<47:40>(v12078)
  t460 = extract<39:32>(v12078)
  t461 = extract<31:24>(v12078)
  t462 = extract<23:16>(v12078)
  t463 = extract<15:8>(v12078)
  t464 = extract<63:56>(v12095)
  t465 = extract<55:48>(v12095)
  t466 = extract<47:40>(v12095)
  t467 = extract<39:32>(v12095)
  t468 = extract<31:24>(v12095)
  t469 = extract<23:16>(v12095)
  t470 = extract<15:8>(v12095)
  t471 = extract<63:56>(v12123)
  t472 = extract<55:48>(v12123)
  t473 = extract<47:40>(v12123)
  t474 = extract<39:32>(v12123)
  t475 = extract<31:24>(v12123)
  t476 = extract<23:16>(v12123)
  t477 = extract<15:8>(v12123)
  t478 = extract<31:0>(v2053)
  t479 = extract<63:56>(v12458)
  t480 = extract<55:48>(v12458)
  t481 = extract<47:40>(v12458)
  t482 = extract<39:32>(v12458)
  t483 = extract<31:24>(v12458)
  t484 = extract<23:16>(v12458)
  t485 = extract<15:8>(v12458)
  t486 = extract<63:56>(v12091)
  t487 = extract<55:48>(v12091)
  t488 = extract<47:40>(v12091)
  t489 = extract<39:32>(v12091)
  t490 = extract<31:24>(v12091)
  t491 = extract<23:16>(v12091)
  t492 = extract<15:8>(v12091)
  t493 = extract<63:56>(v12639)
  t494 = extract<55:48>(v12639)
  t495 = extract<47:40>(v12639)
  t496 = extract<39:32>(v12639)
  t497 = extract<31:24>(v12639)
  t498 = extract<23:16>(v12639)
  t499 = extract<15:8>(v12639)
  t500 = extract<31:0>(v12680)
  t501 = (v12682 & 0xfffffff)
  t502 = extract<31:0>((0x10 + v12108))
  t503 = (v12693 & 0xfffffff)
  t504 = extract<31:0>(v12706)
  t505 = (v12713 & 0xfffffff)
  t506 = (v12696 - v12685)
  t507 = (extract<31:0>(v12706) + zext<?>(v12726))
  t508 = (0xfffffff & v12732)
  t509 = (v12741 - v12716)
  t510 = (extract<7:0>(v12765) + zext<?>(v12774))
  t511 = zext<?>(v12797)
  t512 = extract<63:56>(v12808)
  t513 = extract<55:48>(v12808)
  t514 = extract<47:40>(v12808)
  t515 = extract<39:32>(v12808)
  t516 = extract<31:24>(v12808)
  t517 = extract<23:16>(v12808)
  t518 = extract<15:8>(v12808)
  t519 = zext<?>(v12866)
  t520 = zext<?>(v12858)
  t521 = concat(v12866, v12858)
  t522 = extract<63:56>(v12866)
  t523 = extract<55:48>(v12866)
  t524 = extract<47:40>(v12866)
  t525 = extract<39:32>(v12866)
  t526 = extract<31:24>(v12866)
  t527 = extract<23:16>(v12866)
  t528 = extract<15:8>(v12866)
  t529 = extract<7:0>(v12866)
  t530 = extract<63:56>(v12858)
  t531 = extract<55:48>(v12858)
  t532 = extract<47:40>(v12858)
  t533 = extract<39:32>(v12858)
  t534 = extract<31:24>(v12858)
  t535 = extract<23:16>(v12858)
  t536 = extract<15:8>(v12858)
  t537 = extract<63:56>(v12955)
  t538 = extract<55:48>(v12955)
  t539 = extract<47:40>(v12955)
  t540 = extract<39:32>(v12955)
  t541 = extract<31:24>(v12955)
  t542 = extract<23:16>(v12955)
  t543 = extract<15:8>(v12955)
  t544 = extract<63:56>(v12680)
  t545 = extract<55:48>(v12680)
  t546 = extract<47:40>(v12680)
  t547 = extract<39:32>(v12680)
  t548 = extract<31:24>(v12680)
  t549 = extract<23:16>(v12680)
  t550 = extract<15:8>(v12680)
  t551 = extract<63:56>(v13305)
  t552 = extract<55:48>(v13305)
  t553 = extract<47:40>(v13305)
  t554 = extract<39:32>(v13305)
  t555 = extract<31:24>(v13305)
  t556 = extract<23:16>(v13305)
  t557 = extract<15:8>(v13305)
  t558 = extract<31:0>(v13865)
  t559 = extract<31:0>(v13949)
  t560 = ((v14042 == 0) ? 0x1 : 0x0)
  t561 = extract<31:0>(v14065)
  t562 = ((v14129 == 0) ? 0x1 : 0x0)
  t563 = extract<31:0>(v14161)
  t564 = (v14207 - v14214)
  t565 = ((v14229 == 0) ? 0x1 : 0x0)
  t566 = extract<31:0>(v14256)
  t567 = (((v14140 == 1) ? 0x1 : 0x0) & 0x1)
  t568 = zext<?>(v14284)
  t569 = (extract<31:0>(v14233) & v14285)
  t570 = extract<63:56>(v14289)
  t571 = extract<55:48>(v14289)
  t572 = extract<47:40>(v14289)
  t573 = extract<39:32>(v14289)
  t574 = extract<31:24>(v14288)
  t575 = extract<23:16>(v14288)
  t576 = extract<15:8>(v14288)
  t577 = extract<63:56>(v14318)
  t578 = extract<55:48>(v14318)
  t579 = extract<47:40>(v14318)
  t580 = extract<39:32>(v14318)
  t581 = extract<31:24>(v14318)
  t582 = extract<23:16>(v14318)
  t583 = extract<15:8>(v14318)
  t584 = extract<63:56>(v14962)
  t585 = extract<55:48>(v14962)
  t586 = extract<47:40>(v14962)
  t587 = extract<39:32>(v14962)
  t588 = extract<31:24>(v14962)
  t589 = extract<23:16>(v14962)
  t590 = extract<15:8>(v14962)
  t591 = extract<63:56>(v15062)
  t592 = extract<55:48>(v15062)
  t593 = extract<47:40>(v15062)
  t594 = extract<39:32>(v15062)
  t595 = extract<31:24>(v15062)
  t596 = extract<23:16>(v15062)
  t597 = extract<15:8>(v15062)
  t598 = extract<63:56>(v15273)
  t599 = extract<55:48>(v15273)
  t600 = extract<47:40>(v15273)
  t601 = extract<39:32>(v15273)
  t602 = extract<31:24>(v15273)
  t603 = extract<23:16>(v15273)
  t604 = extract<15:8>(v15273)
  t605 = extract<63:56>(v15452)
  t606 = extract<55:48>(v15452)
  t607 = extract<47:40>(v15452)
  t608 = extract<39:32>(v15452)
  t609 = extract<31:24>(v15452)
  t610 = extract<23:16>(v15452)
  t611 = extract<15:8>(v15452)
  t612 = extract<63:56>(v15495)
  t613 = extract<55:48>(v15495)
  t614 = extract<47:40>(v15495)
  t615 = extract<39:32>(v15495)
  t616 = extract<31:24>(v15495)
  t617 = extract<23:16>(v15495)
  t618 = extract<15:8>(v15495)
  t619 = (0x56 & ((((v14229 == 0) ? 0x1 : 0x0) | ((v14042 == 0) ? 0x1 : 0x0)) | ((v14129 == 0) ? 0x1 : 0x0)))
  t620 = zext<?>(v15571)
  t621 = extract<63:56>(v15586)
  t622 = extract<55:48>(v15586)
  t623 = extract<47:40>(v15586)
  t624 = extract<39:32>(v15586)
  t625 = extract<31:24>(v15586)
  t626 = extract<23:16>(v15586)
  t627 = extract<15:8>(v15586)
  t628 = extract<63:56>(v15696)
  t629 = extract<55:48>(v15696)
  t630 = extract<47:40>(v15696)
  t631 = extract<39:32>(v15696)
  t632 = extract<31:24>(v15696)
  t633 = extract<23:16>(v15696)
  t634 = extract<15:8>(v15696)
  t635 = extract<63:56>(v15688)
  t636 = extract<55:48>(v15688)
  t637 = extract<47:40>(v15688)
  t638 = extract<39:32>(v15688)
  t639 = extract<31:24>(v15688)
  t640 = extract<23:16>(v15688)
  t641 = extract<15:8>(v15688)
  t642 = extract<63:56>(v15793)
  t643 = extract<55:48>(v15793)
  t644 = extract<47:40>(v15793)
  t645 = extract<39:32>(v15793)
  t646 = extract<31:24>(v15793)
  t647 = extract<23:16>(v15793)
  t648 = extract<15:8>(v15793)
  t649 = extract<63:56>(v15785)
  t650 = extract<55:48>(v15785)
  t651 = extract<47:40>(v15785)
  t652 = extract<39:32>(v15785)
  t653 = extract<31:24>(v15785)
  t654 = extract<23:16>(v15785)
  t655 = extract<15:8>(v15785)
  t656 = extract<63:56>(v15929)
  t657 = extract<55:48>(v15929)
  t658 = extract<47:40>(v15929)
  t659 = extract<39:32>(v15929)
  t660 = extract<31:24>(v15929)
  t661 = extract<23:16>(v15929)
  t662 = extract<15:8>(v15929)
  t663 = concat(v15705, v15706, v15707, v15708, v15709, v15710, v15711, v15712, v15716, v15717, v15718, v15719, v15720, v15721, v15722, v15723)
  t664 = concat(v15802, v15803, v15804, v15805, v15806, v15807, v15808, v15809, v15813, v15814, v15815, v15816, v15817, v15818, v15819, v15820)
  t665 = extract<63:56>(v16194)
  t666 = extract<55:48>(v16194)
  t667 = extract<47:40>(v16194)
  t668 = extract<39:32>(v16194)
  t669 = extract<31:24>(v16194)
  t670 = extract<23:16>(v16194)
  t671 = extract<15:8>(v16194)
  t672 = extract<63:56>(v16198)
  t673 = extract<55:48>(v16198)
  t674 = extract<47:40>(v16198)
  t675 = extract<39:32>(v16198)
  t676 = extract<31:24>(v16198)
  t677 = extract<23:16>(v16198)
  t678 = extract<15:8>(v16198)
  t679 = extract<63:56>(v16214)
  t680 = extract<55:48>(v16214)
  t681 = extract<47:40>(v16214)
  t682 = extract<39:32>(v16214)
  t683 = extract<31:24>(v16214)
  t684 = extract<23:16>(v16214)
  t685 = extract<15:8>(v16214)
  t686 = extract<63:56>(v16172)
  t687 = extract<55:48>(v16172)
  t688 = extract<47:40>(v16172)
  t689 = extract<39:32>(v16172)
  t690 = extract<31:24>(v16172)
  t691 = extract<23:16>(v16172)
  t692 = extract<15:8>(v16172)
  t693 = extract<63:56>(v16206)
  t694 = extract<55:48>(v16206)
  t695 = extract<47:40>(v16206)
  t696 = extract<39:32>(v16206)
  t697 = extract<31:24>(v16206)
  t698 = extract<23:16>(v16206)
  t699 = extract<15:8>(v16206)
  t700 = extract<7:0>(v16483)
  t701 = (0x2 * extract<7:0>(v16483))
  t702 = (0x3 * extract<7:0>(v16483))
  t703 = (0x4 * extract<7:0>(v16483))
  t704 = (0x5 * extract<7:0>(v16483))
  t705 = (0x6 * extract<7:0>(v16483))
  t706 = (0x7 * extract<7:0>(v16483))
  t707 = (0x8 * extract<7:0>(v16483))
  t708 = (0x9 * extract<7:0>(v16483))
  t709 = (0xa * extract<7:0>(v16483))
  t710 = (0xb * extract<7:0>(v16483))
  t711 = (0xc * extract<7:0>(v16483))
  t712 = (0xd * extract<7:0>(v16483))
  t713 = (0xe * extract<7:0>(v16483))
  t714 = (0xf * extract<7:0>(v16483))
  t715 = (0x10 * extract<7:0>(v16483))
  t716 = (0x11 * extract<7:0>(v16483))
  t717 = (0x12 * extract<7:0>(v16483))
  t718 = (0x13 * extract<7:0>(v16483))
  t719 = (0x14 * extract<7:0>(v16483))
  t720 = (0x15 * extract<7:0>(v16483))
  t721 = (0x16 * extract<7:0>(v16483))
  t722 = (0x17 * extract<7:0>(v16483))
  t723 = (0x18 * extract<7:0>(v16483))
  t724 = (0x19 * extract<7:0>(v16483))
  t725 = (0x1a * extract<7:0>(v16483))
  t726 = (0x1b * extract<7:0>(v16483))
  t727 = (0x1c * extract<7:0>(v16483))
  t728 = (0x1d * extract<7:0>(v16483))
  t729 = (0x1e * extract<7:0>(v16483))
  t730 = (0x1f * extract<7:0>(v16483))
  t731 = (0x20 * extract<7:0>(v16483))
  t732 = (0x21 * extract<7:0>(v16483))
  t733 = (0x22 * extract<7:0>(v16483))
  t734 = (0x23 * extract<7:0>(v16483))
  t735 = (0x24 * extract<7:0>(v16483))
  t736 = (0x25 * extract<7:0>(v16483))
  t737 = (0x26 * extract<7:0>(v16483))
  t738 = (0x27 * extract<7:0>(v16483))
  t739 = (0x28 * extract<7:0>(v16483))
  t740 = (0x29 * extract<7:0>(v16483))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18103cf35: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181026a23: mov rbp, rsp
    rbp = v2770;

    // 0x181026a2d: mov rdi, r12
    rdi = v2673;

    // 0x181026a37: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x181026a49: mov rcx, r15
    rcx = v2805;

    // 0x181026a56: mov rsi, r15
    rsi = v2805;

    // 0x181026a68: mov r10, r12
    r10 = v2849;

    // 0x181026a83: mov r8, r15
    r8 = v2805;

    // 0x181026a86: xor r8, rdx
    r8 = v2883;

    // 0x181026a8d: mov rax, r8
    rax = v2894;

    // 0x181026a94: mov r9, qword ptr [rdi + 0x198]
    r9 = v2731;

    // 0x181026aa6: mov rdi, r8
    rdi = v2894;

    // 0x181026ab4: or rsi, r10
    rsi = v2853;

    // 0x181026ac1: mov rbx, r15
    rbx = v2805;

    // 0x181026ac4: xor rbx, r11
    rbx = v2953;

    // 0x181026acb: mov rax, rbx
    rax = v2964;

    // 0x181026ad2: mov r10, rbx
    r10 = v2964;

    // 0x181026afb: mov r8, r15
    r8 = v2805;

    // 0x181026afe: xor r8, rdx
    r8 = v3026;

    // 0x181026b05: mov rax, r8
    rax = v3037;

    // 0x181026b0c: mov r11, r8
    r11 = v3037;

    // 0x181026b66: mov r11, r15
    r11 = v2805;

    // 0x181026b69: xor r11, r10
    r11 = v3138;

    // 0x181026b70: mov rax, r11
    rax = v3149;

    // 0x181026b77: mov r14, r11
    r14 = v3149;

    // 0x181026bae: add rdx, rsi
    rdx = v2946;

    // 0x181026bff: mov rcx, r15
    rcx = v2805;

    // 0x181026c23: or rsi, rax
    rsi = v3348;

    // 0x181026c28: mov rax, r15
    rax = v2805;

    // 0x181026c4d: or rsi, rax
    rsi = v3481;

    // 0x181026c5a: mov r10, r15
    r10 = v2805;

    // 0x181026c5d: xor r10, rdx
    r10 = v3495;

    // 0x181026c64: mov rax, r10
    rax = v3506;

    // 0x181026c74: mov r8, r10
    r8 = v3506;

    // 0x181026c92: mov r10, r15
    r10 = v2805;

    // 0x181026c95: xor r10, rdi
    r10 = v3567;

    // 0x181026c9c: mov rax, r10
    rax = v3578;

    // 0x181026ca3: mov rdx, r10
    rdx = v3578;

    // 0x181026ce9: mov r10, r15
    r10 = v2805;

    // 0x181026cec: xor r10, r8
    r10 = v3665;

    // 0x181026cf3: mov rax, r10
    rax = v3676;

    // 0x181026cfa: mov r11, r10
    r11 = v3676;

    // 0x181026d40: mov r10, r15
    r10 = v2805;

    // 0x181026d43: xor r10, r8
    r10 = v3770;

    // 0x181026d4a: mov rax, r10
    rax = v3781;

    // 0x181026d51: mov r11, r10
    r11 = v3781;

    // 0x181026d96: mov r8, qword ptr [rbp - 0x28]
    r8 = v3236;

    // 0x181026d9d: add rsi, rdi
    rsi = v3882;

    // 0x181026db4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2907;

    // 0x181026dd7: mov r13, rcx
    r13 = v3968;

    // 0x181026de8: mov rcx, r15
    rcx = v2805;

    // 0x181026df5: mov rbx, r15
    rbx = v2805;

    // 0x181026e0e: or rbx, r12
    rbx = v4025;

    // 0x181026e1b: mov r11, r15
    r11 = v2805;

    // 0x181026e1e: xor r11, r9
    r11 = v4062;

    // 0x181026e25: mov rax, r11
    rax = v4073;

    // 0x181026e33: mov r10, r11
    r10 = v4073;

    // 0x181026e52: mov r11, r15
    r11 = v2805;

    // 0x181026e55: xor r11, r9
    r11 = v4126;

    // 0x181026e5c: mov rax, r11
    rax = v4137;

    // 0x181026e63: mov rdx, r11
    rdx = v4137;

    // 0x181026e85: mov rdi, rdx
    rdi = v4177;

    // 0x181026eab: mov r11, r15
    r11 = v2805;

    // 0x181026eae: xor r11, r10
    r11 = v4226;

    // 0x181026eb5: mov rax, r11
    rax = v4237;

    // 0x181026ebc: mov r12, r11
    r12 = v4237;

    // 0x181026ef4: mov r14, rcx
    r14 = v4322;

    // 0x181026f08: mov r11, r15
    r11 = v2805;

    // 0x181026f0b: xor r11, r10
    r11 = v4337;

    // 0x181026f12: mov rax, r11
    rax = v4348;

    // 0x181026f19: mov r12, r11
    r12 = v4348;

    // 0x181026f51: imul r9, r14
    r9 = v4183;

    // 0x181026f5c: add rbx, r9
    rbx = v4434;

    // 0x181026f5f: sub rbx, qword ptr [rbp - 0x50]
    rbx = v4457;

    // 0x181026f63: imul rbx, r13
    rbx = v4465;

    // 0x181026f75: mov rdx, rax
    rdx = v4481;

    // 0x181026f78: mov rax, qword ptr [rbp - 0x10]
    rax = v3357;

    // 0x181026f85: or rdx, rax
    rdx = v4496;

    // 0x181026f8d: mov rax, qword ptr [rbp - 0x30]
    rax = v3436;

    // 0x181026faa: mov rdi, rdx
    rdi = v4560;

    // 0x181026fb7: mov r10, r15
    r10 = v2805;

    // 0x181026fba: xor r10, r9
    r10 = v4569;

    // 0x181026fc1: mov rax, r10
    rax = v4580;

    // 0x181026fc8: mov rsi, r10
    rsi = v4580;

    // 0x181026fdb: or rdi, r11
    rdi = v4567;

    // 0x181026fec: mov r12, r15
    r12 = v2805;

    // 0x181026fef: xor r12, r11
    r12 = v4633;

    // 0x181026ff6: mov rax, r12
    rax = v4644;

    // 0x181026ffd: mov r13, r12
    r13 = v4644;

    // 0x181027022: mov r8, qword ptr [rbp - 0x18]
    r8 = v2907;

    // 0x181027029: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x18102705f: mov r12, r15
    r12 = v2805;

    // 0x181027062: xor r12, r10
    r12 = v4756;

    // 0x181027069: mov rax, r12
    rax = v4767;

    // 0x181027070: mov r13, r12
    r13 = v4767;

    // 0x18102707a: shr r13, cl
    r13 = v4784;

    // 0x1810270bb: mov rax, r15
    rax = v2805;

    // 0x1810270be: xor rax, r11
    rax = v4874;

    // 0x1810270c5: mov r10, rax
    r10 = v4885;

    // 0x1810270cc: mov r13, rax
    r13 = v4885;

    // 0x181027119: mov r10, r15
    r10 = v2805;

    // 0x18102711c: xor r10, r13
    r10 = v4988;

    // 0x181027123: mov rax, r10
    rax = v4999;

    // 0x18102712a: mov r12, r10
    r12 = v4999;

    // 0x181027149: mov rax, r15
    rax = v2805;

    // 0x18102714c: xor rax, r10
    rax = v5041;

    // 0x181027153: mov rdx, rax
    rdx = v5052;

    // 0x18102715a: mov rsi, rax
    rsi = v5052;

    // 0x181027176: mov rax, qword ptr [rbp - 0x20]
    rax = v3313;

    // 0x181027183: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3864;

    // 0x181027190: mov rdi, rax
    rdi = v5102;

    // 0x1810271c2: mov r10, r15
    r10 = v2805;

    // 0x1810271c5: xor r10, rdx
    r10 = v5189;

    // 0x1810271cc: mov rax, r10
    rax = v5200;

    // 0x1810271d3: mov r13, r10
    r13 = v5200;

    // 0x181027220: mov r10, r15
    r10 = v2805;

    // 0x181027223: xor r10, rdx
    r10 = v5307;

    // 0x18102722a: mov rax, r10
    rax = v5318;

    // 0x181027231: mov r13, r10
    r13 = v5318;

    // 0x181027283: mov rdx, r15
    rdx = v2805;

    // 0x181027286: xor rdx, r12
    rdx = v5427;

    // 0x18102728d: mov rax, rdx
    rax = v5438;

    // 0x181027294: mov r13, rdx
    r13 = v5438;

    // 0x1810272b3: mov r10, r15
    r10 = v2805;

    // 0x1810272b6: xor r10, rdi
    r10 = v5480;

    // 0x1810272bd: mov rax, r10
    rax = v5491;

    // 0x1810272c4: mov rsi, r10
    rsi = v5491;

    // 0x1810272d2: shr rsi, cl
    rsi = v5510;

    // 0x1810272e0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3968;

    // 0x1810272ed: mov r8, rcx
    r8 = v5541;

    // 0x18102731f: mov r13, r15
    r13 = v2805;

    // 0x181027322: xor r13, rdi
    r13 = v5607;

    // 0x181027329: mov rax, r13
    rax = v5618;

    // 0x181027330: mov r10, r13
    r10 = v5618;

    // 0x181027377: mov rax, r15
    rax = v2805;

    // 0x18102737a: xor rax, r8
    rax = v5715;

    // 0x181027381: mov r11, rax
    r11 = v5726;

    // 0x181027388: mov r10, rax
    r10 = v5726;

    // 0x1810273ad: mov rax, qword ptr [rbp - 0x28]
    rax = v3236;

    // 0x1810273b1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3904;

    // 0x1810273b5: lea rax, [rax + rcx]
    rax = v5787;

    // 0x1810273d6: or r9, qword ptr [rbp - 0xb8]
    r9 = v4754;

    // 0x1810273e4: or r9, qword ptr [rbp - 0x98]
    r9 = v5838;

    // 0x1810273eb: or r14, rcx
    r14 = v5552;

    // 0x181027407: or r9, qword ptr [rbp - 0xc0]
    r9 = v5845;

    // 0x18102740e: or r9, qword ptr [rbp - 0xd0]
    r9 = v5901;

    // 0x181027422: imul rcx, r9
    rcx = v5922;

    // 0x181027435: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2673;

    // 0x18102743c: add rsi, qword ptr [rdx + 0xb8]
    rsi = t1;

    // 0x181027457: imul rsi, qword ptr [rdx + 0xc8]
    rsi = v2051;

    // 0x181027466: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x181027470: mov r12, qword ptr [rdx + 0x50]
    r12 = v2234;

    // 0x181027478: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x181027483: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x181027491: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2247;

    // 0x18102749f: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2058;

    // 0x1810274e5: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x1810274fe: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4970;

    // 0x18102751a: mov rax, rsi
    rax = v6129;

    // 0x18102752e: add rdx, rcx
    rdx = v6155;

    // 0x181027531: sub rax, r15
    rax = v6148;

    // 0x18102753b: sbb rdx, 0
    rdx = v6159;

    // 0x181027546: add rdi, rax
    rdi = v6167;

    // 0x181027561: mov rax, r8
    rax = v6243;

    // 0x181027564: sub rax, r15
    rax = v6245;

    // 0x181027567: mov rsi, r15
    rsi = v2805;

    // 0x18102756a: mov r11, qword ptr [rbp - 0x60]
    r11 = v3214;

    // 0x18102756e: mov rcx, r11
    rcx = v6257;

    // 0x181027575: mov r15, qword ptr [rbp - 0x58]
    r15 = v3864;

    // 0x181027579: mov rdx, r15
    rdx = v6265;

    // 0x181027580: sub rdx, rcx
    rdx = v6269;

    // 0x181027583: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4427;

    // 0x181027587: imul rax, rdi
    rax = v6247;

    // 0x18102758b: sub rax, rcx
    rax = v6283;

    // 0x18102758e: add rcx, rsi
    rcx = v6255;

    // 0x181027591: mov rbx, rsi
    rbx = v6255;

    // 0x181027594: mov r10, qword ptr [rbp - 0x20]
    r10 = v3313;

    // 0x18102759c: add rcx, rdx
    rcx = v6307;

    // 0x18102759f: sub rax, rdx
    rax = v6287;

    // 0x1810275ac: mov r14, qword ptr [rbp - 0x18]
    r14 = v2907;

    // 0x1810275d0: imul r9, r10
    r9 = v6357;

    // 0x181027607: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3968;

    // 0x18102760b: imul r10, rdx
    r10 = v6396;

    // 0x181027612: imul rax, rdx
    rax = v6319;

    // 0x181027622: mov rcx, rax
    rcx = v6470;

    // 0x181027639: mov r12, qword ptr [rbp - 0x88]
    r12 = v2831;

    // 0x18102764a: or rdx, rcx
    rdx = v6476;

    // 0x18102764d: mov r10, r8
    r10 = v6243;

    // 0x181027650: mov rsi, r8
    rsi = v6243;

    // 0x18102765a: add rsi, rdx
    rsi = v6510;

    // 0x181027670: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3357;

    // 0x18102767d: or r9, rcx
    r9 = v6545;

    // 0x181027689: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3436;

    // 0x1810276a5: or r9, rcx
    r9 = v6626;

    // 0x1810276a8: mov r11, r10
    r11 = v6517;

    // 0x1810276ab: mov rcx, r10
    rcx = v6517;

    // 0x1810276b8: add r9, rcx
    r9 = v6652;

    // 0x1810276bb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3313;

    // 0x1810276d0: mov r15, qword ptr [rbp - 0x120]
    r15 = v3987;

    // 0x1810276da: mov r10, qword ptr [rbp - 0x78]
    r10 = v4007;

    // 0x1810276e6: or r10, rax
    r10 = v6680;

    // 0x1810276e9: mov rax, r11
    rax = v6640;

    // 0x1810276ef: imul rax, rdi
    rax = v6723;

    // 0x1810276f6: add r10, rax
    r10 = v6731;

    // 0x181027723: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3968;

    // 0x18102772c: sub r10, r9
    r10 = v6743;

    // 0x18102772f: imul r10, rcx
    r10 = v6848;

    // 0x181027737: mov rax, qword ptr [rbp - 0x68]
    rax = v6303;

    // 0x18102773f: mov rcx, rdx
    rcx = v6870;

    // 0x18102775e: or r14, rcx
    r14 = v6876;

    // 0x181027768: mov rcx, rbx
    rcx = v6915;

    // 0x181027773: add rcx, r14
    rcx = v6908;

    // 0x181027785: mov r14, qword ptr [rbp - 0x10]
    r14 = v3357;

    // 0x181027794: or r12, r14
    r12 = v6943;

    // 0x18102779d: mov rax, qword ptr [rbp - 0x30]
    rax = v3436;

    // 0x1810277a9: add r9, rsi
    r9 = v6533;

    // 0x1810277c1: or r12, rsi
    r12 = v7030;

    // 0x1810277c4: mov rsi, rbx
    rsi = v6915;

    // 0x1810277ca: mov r13, qword ptr [rbp - 0x58]
    r13 = v3864;

    // 0x1810277d5: add r12, rsi
    r12 = v7056;

    // 0x1810277d8: mov r14, qword ptr [rbp - 0x20]
    r14 = v3313;

    // 0x1810277f0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4007;

    // 0x1810277ff: or rsi, rdx
    rsi = v7084;

    // 0x181027802: mov rax, rbx
    rax = v6915;

    // 0x181027805: mov r15, rbx
    r15 = v6915;

    // 0x18102780b: imul rax, qword ptr [rbp - 0x70]
    rax = v7131;

    // 0x181027813: add rsi, rax
    rsi = v7139;

    // 0x181027816: lea rax, [rcx + r12]
    rax = v6931;

    // 0x18102781a: sub rsi, r12
    rsi = v7151;

    // 0x18102781d: mov r8, qword ptr [rbp - 0x18]
    r8 = v2907;

    // 0x18102785c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3968;

    // 0x18102786e: imul rsi, rdx
    rsi = v7161;

    // 0x181027872: mov r10, rdx
    r10 = v7250;

    // 0x181027896: mov r9, rbx
    r9 = v6915;

    // 0x181027899: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4615;

    // 0x1810278a4: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3272;

    // 0x1810278ab: or rsi, r10
    rsi = v7270;

    // 0x1810278b5: mov r10, rax
    r10 = v7331;

    // 0x1810278bb: sub r10, r9
    r10 = v7335;

    // 0x1810278be: add r9, rdx
    r9 = v7308;

    // 0x1810278c1: imul r10, rsi
    r10 = v7343;

    // 0x1810278c9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6303;

    // 0x1810278e1: mov r14, qword ptr [rbp - 0x10]
    r14 = v3357;

    // 0x1810278e9: mov r11, r10
    r11 = v7406;

    // 0x1810278f0: or rcx, r11
    rcx = v7380;

    // 0x181027904: mov r12, qword ptr [rbp - 0x30]
    r12 = v3436;

    // 0x18102791c: or rcx, r11
    rcx = v7466;

    // 0x18102791f: mov r9, r15
    r9 = v7129;

    // 0x181027929: mov r10, rax
    r10 = v7331;

    // 0x18102792f: add rcx, r9
    rcx = v7473;

    // 0x181027932: sub r10, r9
    r10 = v7496;

    // 0x181027935: imul r10, rsi
    r10 = v7512;

    // 0x181027941: mov rdi, rbx
    rdi = v7374;

    // 0x181027960: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2831;

    // 0x181027970: or rcx, rdx
    rcx = v7553;

    // 0x18102797a: mov rdx, r15
    rdx = v7129;

    // 0x18102797d: mov rax, r15
    rax = v7129;

    // 0x181027983: mov r15, qword ptr [rbp - 0x60]
    r15 = v3214;

    // 0x18102798b: add rdx, rcx
    rdx = v7587;

    // 0x1810279a9: mov r14, r11
    r14 = v7659;

    // 0x1810279b0: or r9, r14
    r9 = v7635;

    // 0x1810279d8: or r9, r14
    r9 = v7717;

    // 0x1810279db: mov r10, rax
    r10 = v7607;

    // 0x1810279e8: add r9, r10
    r9 = v7745;

    // 0x1810279eb: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3313;

    // 0x1810279ef: imul r9, rdi
    r9 = v7753;

    // 0x1810279fa: mov r10, rax
    r10 = v7767;

    // 0x181027a20: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5993;

    // 0x181027a47: imul r14, rdi
    r14 = v7833;

    // 0x181027a4e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3968;

    // 0x181027a52: imul r10, rdi
    r10 = v7787;

    // 0x181027a8c: sub rdx, r10
    rdx = v7931;

    // 0x181027a8f: imul rdx, rsi
    rdx = v7939;

    // 0x181027a96: add r9, r10
    r9 = v7951;

    // 0x181027a9c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6303;

    // 0x181027ab8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2811;

    // 0x181027acd: or r10, rsi
    r10 = v7992;

    // 0x181027ad0: mov rsi, r14
    rsi = v7907;

    // 0x181027ad3: mov rbx, r14
    rbx = v7907;

    // 0x181027add: add rsi, r10
    rsi = v8026;

    // 0x181027af1: mov r11, qword ptr [rbp - 0x10]
    r11 = v3357;

    // 0x181027b00: or r10, r11
    r10 = v8061;

    // 0x181027b37: or r10, r9
    r10 = v8142;

    // 0x181027b3a: mov r9, rbx
    r9 = v8035;

    // 0x181027b47: add r10, r9
    r10 = v8170;

    // 0x181027b4a: mov r15, qword ptr [rbp - 0x20]
    r15 = v3313;

    // 0x181027b4e: imul r10, r15
    r10 = v8178;

    // 0x181027b52: mov r9, rax
    r9 = v7767;

    // 0x181027b63: imul r9, rdi
    r9 = v8210;

    // 0x181027b74: mov rbx, r8
    rbx = v7169;

    // 0x181027bad: imul r13, r15
    r13 = v8281;

    // 0x181027bb4: adc r12, r14
    r12 = v8269;

    // 0x181027be5: mov r13, rdx
    r13 = v7975;

    // 0x181027bfc: mov r10, qword ptr [rbp - 0x88]
    r10 = v2831;

    // 0x181027c0b: or r10, rsi
    r10 = v8372;

    // 0x181027c15: mov r9, r11
    r9 = v8411;

    // 0x181027c20: add r9, r10
    r9 = v8404;

    // 0x181027c26: imul rax, r15
    rax = v8435;

    // 0x181027c2a: mov rdx, rax
    rdx = v8443;

    // 0x181027c2d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7538;

    // 0x181027c48: mov r8, qword ptr [rbp - 0x78]
    r8 = v4007;

    // 0x181027c56: or rsi, rcx
    rsi = v8453;

    // 0x181027c59: mov rcx, r11
    rcx = v8411;

    // 0x181027c5c: mov rax, r11
    rax = v8411;

    // 0x181027c62: mov r14, qword ptr [rbp - 0x70]
    r14 = v4427;

    // 0x181027c66: imul rcx, r14
    rcx = v8498;

    // 0x181027c90: mov r15, rbx
    r15 = v8233;

    // 0x181027cb8: mov r12, qword ptr [rbp - 0x38]
    r12 = v3968;

    // 0x181027cbc: imul r10, r12
    r10 = v8593;

    // 0x181027cce: imul rsi, r12
    rsi = v8528;

    // 0x181027cdc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3357;

    // 0x181027ce3: mov r11, rbx
    r11 = v8659;

    // 0x181027cea: or rcx, r11
    rcx = v8629;

    // 0x181027d12: or rcx, r11
    rcx = v8716;

    // 0x181027d15: mov rdi, rax
    rdi = v8496;

    // 0x181027d18: mov r10, rax
    r10 = v8496;

    // 0x181027d2d: mov rbx, qword ptr [rbp - 0x180]
    rbx = v4712;

    // 0x181027d3a: add rcx, r10
    rcx = v8765;

    // 0x181027d3d: mov rax, qword ptr [rbp - 0x140]
    rax = v7977;

    // 0x181027d51: mov r10, qword ptr [rbp - 0x20]
    r10 = v3313;

    // 0x181027d55: imul rcx, r10
    rcx = v8773;

    // 0x181027d69: or r8, rax
    r8 = v8785;

    // 0x181027d6f: imul rdi, r14
    rdi = v8839;

    // 0x181027d7f: imul r8, r12
    r8 = v8867;

    // 0x181027d86: mov rax, qword ptr [rbp - 0x48]
    rax = v8235;

    // 0x181027d8a: mov rbx, qword ptr [rbp - 0x118]
    rbx = v7587;

    // 0x181027d94: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8256;

    // 0x181027d98: sbb rdx, r13
    rdx = v8907;

    // 0x181027d9f: imul rax, r10
    rax = v8899;

    // 0x181027da3: mov rsi, rax
    rsi = v8921;

    // 0x181027da9: mov r8, rdx
    r8 = v8917;

    // 0x181027de1: mov r10, rdi
    r10 = v8993;

    // 0x181027dea: sbb r10, rdx
    r10 = v9022;

    // 0x181027ded: imul r10, r12
    r10 = v9038;

    // 0x181027df1: imul r9, r12
    r9 = v9030;

    // 0x181027e22: mov rsi, r13
    rsi = v8366;

    // 0x181027e25: xor rsi, rdx
    rsi = v9097;

    // 0x181027e2c: mov rax, rsi
    rax = v9108;

    // 0x181027e33: mov rdi, rsi
    rdi = v9108;

    // 0x181027e4b: mov r8, rdi
    r8 = v9148;

    // 0x181027e58: mov rsi, r13
    rsi = v8366;

    // 0x181027e5b: xor rsi, rdx
    rsi = v9154;

    // 0x181027e62: mov rax, rsi
    rax = v9165;

    // 0x181027e69: mov r9, rsi
    r9 = v9165;

    // 0x181027eb6: sub r8, rax
    r8 = v9261;

    // 0x181027eb9: imul r8, qword ptr [rbp - 0xb8]
    r8 = v9263;

    // 0x181027ec1: add r8, rax
    r8 = v9271;

    // 0x181027ed1: mov rbx, r13
    rbx = v8366;

    // 0x181027ed4: xor rbx, r10
    rbx = v9291;

    // 0x181027edb: mov rax, rbx
    rax = v9302;

    // 0x181027ee2: mov rsi, rbx
    rsi = v9302;

    // 0x181027f12: add rdx, r8
    rdx = v9275;

    // 0x181027f22: mov r10, r13
    r10 = v8366;

    // 0x181027f25: xor r10, r9
    r10 = v9383;

    // 0x181027f2c: mov rax, r10
    rax = v9394;

    // 0x181027f33: mov r14, r10
    r14 = v9394;

    // 0x181027f67: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5409;

    // 0x181027f72: lea r9, [rdx + rbx]
    r9 = v9367;

    // 0x181027f83: mov r11, qword ptr [rbp - 0x50]
    r11 = v5870;

    // 0x181027f87: imul r10, r11
    r10 = v9478;

    // 0x181027f8e: sub r14, rbx
    r14 = v9492;

    // 0x181027f9e: xor r13, rsi
    r13 = v9516;

    // 0x181027fa5: mov rax, r13
    rax = v9525;

    // 0x181027fac: mov r15, r13
    r15 = v9525;

    // 0x181027fd5: mov rcx, r15
    rcx = v9579;

    // 0x181027fdb: sub rcx, rbx
    rcx = v9588;

    // 0x181027fde: imul rax, qword ptr [rbp - 0x128]
    rax = v9560;

    // 0x18102801b: add rax, rdx
    rax = v9660;

    // 0x18102801e: mov r13, rax
    r13 = v9672;

    // 0x18102802f: mov r8, qword ptr [rbp - 0x18]
    r8 = v2907;

    // 0x181028036: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6045;

    // 0x18102803d: sub rcx, rsi
    rcx = t2;

    // 0x18102804a: add rax, rcx
    rax = t3;

    // 0x18102804d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5104;

    // 0x181028054: imul rax, r9
    rax = v9716;

    // 0x181028058: mov r12, qword ptr [rbp - 0x158]
    r12 = v6006;

    // 0x18102805f: sub r12, rsi
    r12 = t4;

    // 0x181028062: sub r12, rax
    r12 = t5;

    // 0x181028065: mov r10, rdi
    r10 = v9468;

    // 0x181028068: mov rcx, rdi
    rcx = v9468;

    // 0x18102806b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5124;

    // 0x181028072: or rcx, rdx
    rcx = v9752;

    // 0x181028080: add rax, rcx
    rax = v9726;

    // 0x181028083: sub r12, rcx
    r12 = v9740;

    // 0x181028086: mov rcx, rsi
    rcx = v9704;

    // 0x181028089: add rcx, rax
    rcx = t6;

    // 0x18102808c: neg rax
    rax = t7;

    // 0x18102808f: mov rdi, r11
    rdi = v9486;

    // 0x181028092: imul rax, r11
    rax = v9802;

    // 0x181028096: add rcx, rax
    rcx = t8;

    // 0x181028099: sub r12, rax
    r12 = t9;

    // 0x18102809c: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5852;

    // 0x1810280a3: imul r12, rsi
    r12 = v9824;

    // 0x1810280a7: add r12, rcx
    r12 = t10;

    // 0x1810280b4: mov r11, r8
    r11 = v9695;

    // 0x1810280ba: mov rbx, qword ptr [rbp - 0x168]
    rbx = v6019;

    // 0x1810280c1: sub rbx, rax
    rbx = t11;

    // 0x1810280ce: add rcx, rbx
    rcx = t12;

    // 0x1810280d1: mov rbx, rdx
    rbx = v9752;

    // 0x1810280d4: mov r8, rdx
    r8 = v9752;

    // 0x1810280d7: or rbx, r9
    rbx = v9724;

    // 0x1810280da: mov rdx, rbx
    rdx = v9881;

    // 0x1810280dd: or rdx, r10
    rdx = v9888;

    // 0x1810280e0: imul rdx, rcx
    rdx = v9869;

    // 0x1810280f4: sub r9, rdx
    r9 = t13;

    // 0x181028101: add r14, r9
    r14 = t14;

    // 0x181028104: sub rcx, rdx
    rcx = t15;

    // 0x181028107: add rdx, rax
    rdx = t16;

    // 0x18102810a: imul r14, rdi
    r14 = v9928;

    // 0x18102810e: sub rcx, r14
    rcx = t17;

    // 0x181028111: add rdx, r14
    rdx = t18;

    // 0x18102811e: add rax, rdx
    rax = t19;

    // 0x181028121: imul rcx, rsi
    rcx = v9956;

    // 0x181028125: add rax, rcx
    rax = t20;

    // 0x181028148: mov r9, qword ptr [rbp - 0x138]
    r9 = v3272;

    // 0x18102814f: mov rdx, r9
    rdx = v10024;

    // 0x181028152: or rdx, r11
    rdx = v10006;

    // 0x181028155: or rdx, rdi
    rdx = v9810;

    // 0x181028158: or rdx, r8
    rdx = v10035;

    // 0x18102815e: or rdx, r10
    rdx = v10049;

    // 0x181028161: imul rdx, qword ptr [rbp - 0x188]
    rdx = v5936;

    // 0x181028169: add rdx, rcx
    rdx = t21;

    // 0x18102816c: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v5278;

    // 0x18102817a: mov r8, qword ptr [rbp - 0x68]
    r8 = v6303;

    // 0x18102817e: mov rcx, r8
    rcx = v10084;

    // 0x181028181: mov rsi, qword ptr [rbp - 0x190]
    rsi = v6032;

    // 0x181028188: sub rcx, rsi
    rcx = t22;

    // 0x181028192: mov r14, qword ptr [rbp - 0x90]
    r14 = v2673;

    // 0x1810281ae: mov rax, qword ptr [rbp - 0x198]
    rax = v5965;

    // 0x1810281bc: setne al
    rax = t23;

    // 0x1810281bf: mov rdx, r9
    rdx = v10024;

    // 0x1810281c9: or rbx, qword ptr [rbp - 0x1a0]
    rbx = v10177;

    // 0x1810281d0: imul rbx, rcx
    rbx = v10090;

    // 0x1810281d4: add rbx, rsi
    rbx = t24;

    // 0x1810281d7: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4970;

    // 0x1810281de: mov r11, qword ptr [rbp - 0x118]
    r11 = v7587;

    // 0x181028201: mov rax, rsi
    rax = v10207;

    // 0x181028207: mov r10, rax
    r10 = v10221;

    // 0x18102820a: add rdx, rdi
    rdx = v10213;

    // 0x18102820d: mov r9, qword ptr [rbp - 0x98]
    r9 = v6129;

    // 0x181028218: add r12, rdx
    r12 = v10228;

    // 0x18102821b: add r10, r11
    r10 = v10205;

    // 0x181028228: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v6071;

    // 0x181028232: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v6058;

    // 0x181028254: mov rax, rsi
    rax = v10207;

    // 0x18102825a: mov rbx, rax
    rbx = v10307;

    // 0x18102825d: add rdx, rdi
    rdx = v10299;

    // 0x181028264: add r13, rdx
    r13 = v10314;

    // 0x181028267: add rbx, r14
    rbx = v10279;

    // 0x18102826a: adc r13, rcx
    r13 = v10289;

    // 0x18102827f: mov r14, qword ptr [rbp - 0x20]
    r14 = v3313;

    // 0x181028288: mov r9, qword ptr [rbp - 0x18]
    r9 = v2907;

    // 0x181028296: mov rax, qword ptr [rbp - 0x38]
    rax = v3968;

    // 0x1810282ac: mov r8, r9
    r8 = v10420;

    // 0x1810282de: mov r9, qword ptr [rbp - 0x218]
    r9 = v4322;

    // 0x1810282fa: mov r14, rdi
    r14 = v10515;

    // 0x1810282fd: or r14, r8
    r14 = v10522;

    // 0x181028300: mov rax, r14
    rax = v10524;

    // 0x181028303: mul rbx
    rax = v10334;

    // 0x181028306: mov rbx, rax
    rbx = v10533;

    // 0x181028309: imul r13, r14
    r13 = v10342;

    // 0x18102830d: add rdx, r13
    rdx = v10540;

    // 0x181028316: mov r8, qword ptr [rbp - 0x90]
    r8 = v2673;

    // 0x181028324: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v6097;

    // 0x181028339: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v6084;

    // 0x181028353: mov rax, qword ptr [rbp - 0x220]
    rax = v3938;

    // 0x18102835a: or rax, qword ptr [rbp - 0x80]
    rax = v10006;

    // 0x18102835e: or rax, r9
    rax = v10499;

    // 0x181028368: or rdx, rcx
    rdx = v10637;

    // 0x18102836b: add rax, qword ptr [rbp - 0x88]
    rax = v8974;

    // 0x1810283a7: add rax, r11
    rax = v10205;

    // 0x1810283ba: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5104;

    // 0x1810283c1: imul rcx, r8
    rcx = v10732;

    // 0x1810283c5: mov r11, qword ptr [rbp - 0x68]
    r11 = v6303;

    // 0x1810283c9: lea rbx, [rdx + r11]
    rbx = v10722;

    // 0x1810283d0: mov r9, qword ptr [rbp - 0xa0]
    r9 = v9754;

    // 0x1810283db: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8564;

    // 0x1810283e5: sub rsi, r9
    rsi = v10774;

    // 0x1810283e8: mov r10, r9
    r10 = v10760;

    // 0x181028406: add r14, rdx
    r14 = v10722;

    // 0x18102840f: imul r9, qword ptr [rbp - 0x50]
    r9 = v10794;

    // 0x181028414: sub r14, r10
    r14 = v10824;

    // 0x181028417: lea rcx, [r10 + r9]
    rcx = v10832;

    // 0x181028424: mov r11, qword ptr [rbp - 0x128]
    r11 = v5552;

    // 0x18102842b: imul r14, r11
    r14 = v10846;

    // 0x181028435: mov r14, qword ptr [rbp - 0x130]
    r14 = v5813;

    // 0x181028440: add rbx, rax
    rbx = v10876;

    // 0x18102844d: mov rax, qword ptr [rbp - 0x98]
    rax = v6129;

    // 0x181028465: mov r9, rax
    r9 = v10916;

    // 0x181028468: mov rcx, rdx
    rcx = v10917;

    // 0x18102846b: add rcx, r10
    rcx = v10910;

    // 0x18102846e: mov rax, qword ptr [rbp - 0x1e0]
    rax = v6167;

    // 0x181028475: add rax, qword ptr [rbp - 0x48]
    rax = v8235;

    // 0x181028479: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v6186;

    // 0x181028484: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10420;

    // 0x18102848c: imul rax, rsi
    rax = v10935;

    // 0x181028490: mov r13, qword ptr [rbp - 0x1f0]
    r13 = v6205;

    // 0x18102849a: mov r10, rax
    r10 = v10959;

    // 0x18102849d: mov rax, qword ptr [rbp - 0x1f8]
    rax = v6224;

    // 0x1810284a7: mov r12, rdx
    r12 = v10955;

    // 0x1810284aa: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2673;

    // 0x1810284b8: imul rax, rdi
    rax = v10977;

    // 0x1810284bc: mov rbx, rax
    rbx = v11000;

    // 0x1810284bf: mov rax, rdi
    rax = v10515;

    // 0x1810284c2: mul r13
    rax = v10965;

    // 0x1810284c5: add rdx, rbx
    rdx = v11004;

    // 0x1810284c8: add r10, qword ptr [rbp - 0x68]
    r10 = v10973;

    // 0x1810284d0: add r10, r9
    r10 = v11021;

    // 0x1810284ea: mov r12, rsi
    r12 = v10987;

    // 0x1810284f7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9200;

    // 0x1810284fe: imul rax, r8
    rax = v11097;

    // 0x181028505: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9229;

    // 0x181028519: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5124;

    // 0x181028524: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9450;

    // 0x18102852e: sub rdx, rcx
    rdx = v11145;

    // 0x181028531: mov rdi, rdx
    rdi = v11153;

    // 0x181028541: imul rdx, r11
    rdx = v11165;

    // 0x181028548: sub r15, rcx
    r15 = v11177;

    // 0x181028562: add rax, rcx
    rax = v11211;

    // 0x181028579: add rcx, rdi
    rcx = v11237;

    // 0x18102858d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4970;

    // 0x1810285b0: add rcx, rdx
    rcx = v11282;

    // 0x1810285b3: imul rcx, r8
    rcx = v11284;

    // 0x1810285cb: sub rdx, rsi
    rdx = v11296;

    // 0x1810285e3: sub rdx, rdi
    rdx = v11318;

    // 0x1810285f3: imul r8, qword ptr [rbp - 0x50]
    r8 = v11350;

    // 0x181028608: imul r9, r11
    r9 = v11372;

    // 0x181028620: add rax, qword ptr [rbp - 0x28]
    rax = v5993;

    // 0x181028627: add rax, rsi
    rax = v11414;

    // 0x18102862a: add rax, rdi
    rax = v11422;

    // 0x181028633: add rax, r10
    rax = v11446;

    // 0x18102864e: pop rbp
    rbp = v2057;

    // 0x1813f8dfb: mov rbp, rsp
    rbp = v11493;

    // 0x1813f8e05: mov r15, qword ptr [r12 + 0x170]
    r15 = v10898;

    // 0x1813f8e0d: mov r13, qword ptr [r12 + 0x198]
    r13 = v11249;

    // 0x1813f8e3f: sub rsi, r15
    rsi = v11552;

    // 0x1813f8e42: imul rsi, rcx
    rsi = v11554;

    // 0x1813f8e46: mov rbx, rcx
    rbx = v11550;

    // 0x1813f8e5a: mov r8, r15
    r8 = v11515;

    // 0x1813f8e5d: xor r8, rdi
    r8 = v11585;

    // 0x1813f8e64: mov rdx, r8
    rdx = v11596;

    // 0x1813f8e6b: mov r14, r8
    r14 = v11596;

    // 0x1813f8e78: xor r14, r8
    r14 = v11596;

    // 0x1813f8e85: mov r10, r15
    r10 = v11515;

    // 0x1813f8e88: xor r10, r9
    r10 = v11636;

    // 0x1813f8e8f: mov rdx, r10
    rdx = v11647;

    // 0x1813f8e96: mov r8, r10
    r8 = v11647;

    // 0x1813f8ea7: xor r8, r10
    r8 = v11647;

    // 0x1813f8ebb: mov r9, r15
    r9 = v11515;

    // 0x1813f8ebe: xor r9, rdi
    r9 = v11702;

    // 0x1813f8ec5: mov rdx, r9
    rdx = v11713;

    // 0x1813f8ecc: mov r10, r9
    r10 = v11713;

    // 0x1813f8ee9: xor r10, r9
    r10 = v11713;

    // 0x1813f8f13: mov r9, r15
    r9 = v11515;

    // 0x1813f8f16: xor r9, r8
    r9 = v11802;

    // 0x1813f8f1d: mov rdx, r9
    rdx = v11813;

    // 0x1813f8f24: mov r10, r9
    r10 = v11813;

    // 0x1813f8f31: xor r10, r9
    r10 = v11813;

    // 0x1813f8f67: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1813f8f83: mov r8, r15
    r8 = v11515;

    // 0x1813f8f9d: or rdx, r8
    rdx = v11934;

    // 0x1813f8fa0: mov r9, r15
    r9 = v11515;

    // 0x1813f8faa: mov rax, qword ptr [r12]
    rax = v9680;

    // 0x1813f8fb5: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1813f8fc1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1813f8fcd: mov rax, qword ptr [r12 + 0x78]
    rax = v9838;

    // 0x1813f8fd9: mov rax, qword ptr [r12 + 0x80]
    rax = v9986;

    // 0x1813f8fe8: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1813f8ff4: mov r8, qword ptr [r12 + 0xb8]
    r8 = v10067;

    // 0x1813f8ffc: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1813f9004: mov rax, qword ptr [r12 + 0xc8]
    rax = v10151;

    // 0x1813f9013: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v10195;

    // 0x1813f9027: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1813f9036: mov eax, dword ptr [r12 + 0x138]
    rax = t25;

    // 0x1813f9041: mov rax, qword ptr [r12 + 0x148]
    rax = v10560;

    // 0x1813f9050: mov rax, qword ptr [r12 + 0x140]
    rax = v10552;

    // 0x1813f905f: mov rax, qword ptr [r12 + 0x158]
    rax = v10661;

    // 0x1813f906b: mov rdi, qword ptr [r12 + 0x150]
    rdi = v10653;

    // 0x1813f9073: mov rax, qword ptr [r12 + 0x188]
    rax = v11061;

    // 0x1813f9082: mov rax, qword ptr [r12 + 0x180]
    rax = v11053;

    // 0x1813f90af: or rsi, rdx
    rsi = v12234;

    // 0x1813f90b9: mov rdx, r9
    rdx = v12257;

    // 0x1813f90bf: mov rax, rbx
    rax = v11566;

    // 0x1813f90c2: imul rdx, rbx
    rdx = v12261;

    // 0x1813f90db: mov rbx, r9
    rbx = v12257;

    // 0x1813f90de: sub rbx, rcx
    rbx = t26;

    // 0x1813f90e1: mov r9, rbx
    r9 = v12308;

    // 0x1813f90e4: sub r9, rsi
    r9 = t27;

    // 0x1813f90f1: add r10, r9
    r10 = t28;

    // 0x1813f90f4: imul r10, rax
    r10 = v12328;

    // 0x1813f90f8: add rsi, rcx
    rsi = t29;

    // 0x1813f90fb: add rsi, r10
    rsi = t30;

    // 0x1813f9119: mov rsi, rbx
    rsi = v12308;

    // 0x1813f911c: sub rsi, r15
    rsi = t31;

    // 0x1813f9129: add r9, rsi
    r9 = t32;

    // 0x1813f912c: mov rsi, rax
    rsi = v12269;

    // 0x1813f9133: imul r9, rax
    r9 = v12390;

    // 0x1813f9137: add r15, rcx
    r15 = t33;

    // 0x1813f913a: add r15, r9
    r15 = t34;

    // 0x1813f914a: mov r9, rbx
    r9 = v12308;

    // 0x1813f914d: sub r9, rax
    r9 = t35;

    // 0x1813f9150: add rax, rcx
    rax = t36;

    // 0x1813f9153: mov rdx, rax
    rdx = v12450;

    // 0x1813f9160: add r9, rax
    r9 = t37;

    // 0x1813f9163: mov r10, r9
    r10 = v12462;

    // 0x1813f9166: imul r10, rsi
    r10 = v12470;

    // 0x1813f919f: sub r11, rdx
    r11 = t38;

    // 0x1813f91a9: add r11, r12
    r11 = t39;

    // 0x1813f91ac: sub r11, r10
    r11 = t40;

    // 0x1813f91b9: add r12, r11
    r12 = t41;

    // 0x1813f91bc: imul r12, rsi
    r12 = v12566;

    // 0x1813f91e4: sub r9, r10
    r9 = t42;

    // 0x1813f91e7: sub r9, r12
    r9 = t43;

    // 0x1813f91f4: add r11, rdx
    r11 = t44;

    // 0x1813f91fe: add r10, r11
    r10 = t45;

    // 0x1813f9201: add r10, r12
    r10 = t46;

    // 0x1813f920e: mov rdx, rcx
    rdx = v12108;

    // 0x1813f9211: mov r12d, edx
    r12 = t47;

    // 0x1813f9214: and r12d, r15d
    r12 = t48;

    // 0x1813f9217: lea r11d, [rcx + 0x10]
    r11 = t49;

    // 0x1813f921b: and r11d, r15d
    r11 = t50;

    // 0x1813f921e: mov rax, rcx
    rax = v12108;

    // 0x1813f9221: shr rax, 0x1c
    rax = t51;

    // 0x1813f9225: mov ecx, eax
    rcx = t52;

    // 0x1813f9227: and ecx, r15d
    rcx = t53;

    // 0x1813f922d: adc eax, 0
    rax = t54;

    // 0x1813f9230: and r15d, eax
    r15 = t55;

    // 0x1813f9233: shl rax, 0x1c
    rax = t56;

    // 0x1813f9237: or r11, rax
    r11 = t57;

    // 0x1813f923a: mov rax, rdx
    rax = v12680;

    // 0x1813f923d: shr rax, 0x38
    rax = t58;

    // 0x1813f9244: adc al, 0
    rax = t59;

    // 0x1813f9250: and rcx, r11
    rcx = t60;

    // 0x1813f9253: movzx eax, al
    rax = t61;

    // 0x1813f9256: shl rax, 0x38
    rax = t62;

    // 0x1813f925a: or rcx, rax
    rcx = t63;

    // 0x1813f9264: mov rax, rcx
    rax = v12808;

    // 0x1813f9267: sub rax, rdi
    rax = v12826;

    // 0x1813f926a: mov rcx, rdx
    rcx = v12680;

    // 0x1813f926d: mov r15, qword ptr [rbp - 0x50]
    r15 = v12172;

    // 0x1813f9271: sbb rcx, r15
    rcx = t64;

    // 0x1813f9274: imul rcx, rsi
    rcx = v12840;

    // 0x1813f9278: imul rax, rsi
    rax = v12828;

    // 0x1813f927c: mov r11, rsi
    r11 = v12518;

    // 0x1813f927f: add rax, rdi
    rax = v12852;

    // 0x1813f9282: adc rcx, r15
    rcx = t65;

    // 0x1813f9285: movq xmm0, rcx
    zmm0 = t66;

    // 0x1813f928a: movq xmm1, rax
    zmm1 = t67;

    // 0x1813f928f: punpcklqdq xmm1, xmm0
    zmm1 = t68;

    // 0x1813f92a6: mov rcx, rbx
    rcx = v12308;

    // 0x1813f92a9: sub rcx, rax
    rcx = t69;

    // 0x1813f92b6: add rdi, rcx
    rdi = t70;

    // 0x1813f92b9: mov r9, qword ptr [rbp - 0x10]
    r9 = v12269;

    // 0x1813f92bd: imul rdi, r9
    rdi = v12923;

    // 0x1813f92c1: add rax, rdx
    rax = t71;

    // 0x1813f92c4: add rax, rdi
    rax = t72;

    // 0x1813f92d1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12078;

    // 0x1813f92e6: mov r10, r8
    r10 = v12091;

    // 0x1813f92f0: mov rcx, r8
    rcx = v12091;

    // 0x1813f92f3: sub rcx, rdx
    rcx = t73;

    // 0x1813f92f6: add rcx, rax
    rcx = t74;

    // 0x1813f9306: sub rcx, rdi
    rcx = t75;

    // 0x1813f9313: add rax, rcx
    rax = t76;

    // 0x1813f9316: imul rax, r9
    rax = v13027;

    // 0x1813f931a: mov rcx, rbx
    rcx = v12308;

    // 0x1813f931d: sub rcx, rdi
    rcx = t77;

    // 0x1813f9320: sub rcx, rax
    rcx = t78;

    // 0x1813f932d: add r8, rcx
    r8 = t79;

    // 0x1813f9330: add rdi, rdx
    rdi = t80;

    // 0x1813f9333: mov rsi, rdx
    rsi = v12680;

    // 0x1813f933a: add rdi, rax
    rdi = t81;

    // 0x1813f9341: imul r8, r11
    r8 = v13059;

    // 0x1813f9345: add rdi, r8
    rdi = t82;

    // 0x1813f9348: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11515;

    // 0x1813f934c: mov rax, rdx
    rax = v13119;

    // 0x1813f934f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12110;

    // 0x1813f9356: imul rax, r9
    rax = v13125;

    // 0x1813f9378: sub rbx, r8
    rbx = t83;

    // 0x1813f9385: add rax, rbx
    rax = t84;

    // 0x1813f9388: imul rax, r9
    rax = v13177;

    // 0x1813f938c: add r8, rsi
    r8 = t85;

    // 0x1813f938f: add r8, rax
    r8 = t86;

    // 0x1813f939f: add r9, r10
    r9 = t87;

    // 0x1813f93a9: sub rcx, r9
    rcx = t88;

    // 0x1813f93b6: add rax, rcx
    rax = t89;

    // 0x1813f93b9: mov cl, byte ptr [rbp - 0x30]
    rcx = t90;

    // 0x1813f93bc: or cl, r11b
    rcx = t91;

    // 0x1813f93c2: imul rcx, rax
    rcx = v13234;

    // 0x1813f93c6: mov r11, rcx
    r11 = v13253;

    // 0x1813f93d3: mov rax, rdx
    rax = v13119;

    // 0x1813f93d6: mov rsi, rdx
    rsi = v13119;

    // 0x1813f93d9: xor rax, rdi
    rax = v13259;

    // 0x1813f93e0: mov rdx, rax
    rdx = v13272;

    // 0x1813f93e7: mov r10, rax
    r10 = v13272;

    // 0x1813f93ea: mov cl, byte ptr [rbp - 0x28]
    rcx = t92;

    // 0x1813f93f5: add r11, r9
    r11 = t93;

    // 0x1813f93fc: xor r10, rax
    r10 = v13272;

    // 0x1813f93ff: mov rbx, r10
    rbx = v13324;

    // 0x1813f940c: mov r11, rsi
    r11 = v13263;

    // 0x1813f940f: xor r11, r10
    r11 = v13333;

    // 0x1813f9416: mov rdx, r11
    rdx = v13344;

    // 0x1813f9424: mov r9, r11
    r9 = v13344;

    // 0x1813f944d: mov r11, rsi
    r11 = v13263;

    // 0x1813f9450: xor r11, r10
    r11 = v13427;

    // 0x1813f9457: mov rdx, r11
    rdx = v13438;

    // 0x1813f945e: mov rdi, r11
    rdi = v13438;

    // 0x1813f948c: mov r10, rsi
    r10 = v13263;

    // 0x1813f948f: xor r10, r9
    r10 = v13498;

    // 0x1813f9496: mov rdx, r10
    rdx = v13509;

    // 0x1813f949d: mov r14, r10
    r14 = v13509;

    // 0x1813f94e2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12269;

    // 0x1813f94f6: sub r9, r10
    r9 = v13618;

    // 0x1813f94f9: imul r9, rdx
    r9 = v13620;

    // 0x1813f950e: mov r15, rsi
    r15 = v13263;

    // 0x1813f9511: xor r15, r14
    r15 = v13641;

    // 0x1813f9518: mov rdx, r15
    rdx = v13652;

    // 0x1813f951f: mov r12, r15
    r12 = v13652;

    // 0x1813f9553: mov r15, rdx
    r15 = v13726;

    // 0x1813f9564: xor rsi, r11
    rsi = v13746;

    // 0x1813f956b: mov rdx, rsi
    rdx = v13755;

    // 0x1813f9572: mov r14, rsi
    r14 = v13755;

    // 0x1813f9589: add r9, r10
    r9 = v13628;

    // 0x1813f95a0: add rax, r9
    rax = v13806;

    // 0x1813f95a3: mov r15, rax
    r15 = v13836;

    // 0x1813f95b0: mov rbx, qword ptr [rbp - 0x70]
    rbx = v12680;

    // 0x1813f95b4: mov r10, rbx
    r10 = v13848;

    // 0x1813f95b7: xor r10, r9
    r10 = t94;

    // 0x1813f95ba: imul r10, r9
    r10 = t95;

    // 0x1813f95be: mov rdx, r10
    rdx = v13859;

    // 0x1813f95c1: shr rdx, 0x3c
    rdx = t96;

    // 0x1813f95d0: mov rdi, r10
    rdi = v13859;

    // 0x1813f95d5: shr rdi, cl
    rdi = t97;

    // 0x1813f95d8: mov ecx, edx
    rcx = t98;

    // 0x1813f95da: shr rdi, cl
    rdi = t99;

    // 0x1813f95dd: xor rdi, r10
    rdi = t100;

    // 0x1813f95e0: imul rdi, r9
    rdi = t101;

    // 0x1813f95ee: mov r11, rbx
    r11 = v13848;

    // 0x1813f95f1: xor r11, r10
    r11 = t102;

    // 0x1813f95f4: imul r11, r10
    r11 = t103;

    // 0x1813f95f8: mov rdx, r11
    rdx = v13943;

    // 0x1813f95fb: shr rdx, 0x3c
    rdx = t104;

    // 0x1813f95ff: mov r9, r11
    r9 = v13943;

    // 0x1813f9604: shr r9, cl
    r9 = t105;

    // 0x1813f9607: mov ecx, edx
    rcx = t106;

    // 0x1813f9609: shr r9, cl
    r9 = t107;

    // 0x1813f960c: xor r9, r11
    r9 = t108;

    // 0x1813f960f: imul r9, r10
    r9 = t109;

    // 0x1813f9616: mov r12, qword ptr [rbp - 0x48]
    r12 = v12856;

    // 0x1813f9631: imul rdx, rcx
    rdx = v14001;

    // 0x1813f9635: mov r13, rdx
    r13 = v14022;

    // 0x1813f9638: xor rdi, r9
    rdi = t110;

    // 0x1813f9645: xor r10, rdi
    r10 = t111;

    // 0x1813f9656: mov r11, rbx
    r11 = v13848;

    // 0x1813f9659: xor r11, rdi
    r11 = t112;

    // 0x1813f965c: imul r11, rdi
    r11 = t113;

    // 0x1813f9660: mov rdx, r11
    rdx = v14059;

    // 0x1813f9663: shr rdx, 0x3c
    rdx = t114;

    // 0x1813f9667: mov r14, r11
    r14 = v14059;

    // 0x1813f966c: shr r14, cl
    r14 = t115;

    // 0x1813f966f: mov ecx, edx
    rcx = t116;

    // 0x1813f9671: shr r14, cl
    r14 = t117;

    // 0x1813f967e: mov edx, dword ptr [rbp - 0x18]
    rdx = t25;

    // 0x1813f9685: xor r14, r11
    r14 = t118;

    // 0x1813f9688: imul r14, rdi
    r14 = t119;

    // 0x1813f968c: xor r14, r9
    r14 = t120;

    // 0x1813f9699: xor rcx, r14
    rcx = t121;

    // 0x1813f96a0: or rcx, r10
    rcx = t122;

    // 0x1813f96a3: sete dil
    rdi = t123;

    // 0x1813f96b1: mov r10, rbx
    r10 = v13848;

    // 0x1813f96b4: xor r10, r8
    r10 = t124;

    // 0x1813f96b7: imul r10, r8
    r10 = t125;

    // 0x1813f96bb: mov rdx, r10
    rdx = v14155;

    // 0x1813f96be: shr rdx, 0x3c
    rdx = t126;

    // 0x1813f96c2: mov r11, r10
    r11 = v14155;

    // 0x1813f96c7: shr r11, cl
    r11 = t127;

    // 0x1813f96ca: mov ecx, edx
    rcx = t128;

    // 0x1813f96cc: shr r11, cl
    r11 = t129;

    // 0x1813f96cf: and dil, r12b
    rdi = t130;

    // 0x1813f96d2: xor r11, r10
    r11 = t131;

    // 0x1813f96d5: imul r11, r8
    r11 = t132;

    // 0x1813f96d9: xor r11, r9
    r11 = t133;

    // 0x1813f96eb: sete dl
    rdx = t134;

    // 0x1813f96ee: mov r8, rdx
    r8 = v14231;

    // 0x1813f96ff: mov r10, rbx
    r10 = v13848;

    // 0x1813f9702: xor r10, rsi
    r10 = t135;

    // 0x1813f9705: imul r10, rsi
    r10 = t136;

    // 0x1813f9709: mov rdx, r10
    rdx = v14250;

    // 0x1813f970c: shr rdx, 0x3c
    rdx = t137;

    // 0x1813f9710: mov r11, r10
    r11 = v14250;

    // 0x1813f9715: shr r11, cl
    r11 = t138;

    // 0x1813f9718: mov ecx, edx
    rcx = t139;

    // 0x1813f971a: shr r11, cl
    r11 = t140;

    // 0x1813f971d: movzx eax, dil
    rax = t141;

    // 0x1813f9721: and r8d, eax
    r8 = t142;

    // 0x1813f9728: xor r11, r10
    r11 = t143;

    // 0x1813f972b: imul r11, rsi
    r11 = t144;

    // 0x1813f972f: xor r11, r9
    r11 = t145;

    // 0x1813f9736: mov rax, r11
    rax = v14318;

    // 0x1813f9739: sub rax, r15
    rax = t146;

    // 0x1813f973c: mov rdi, r15
    rdi = v13844;

    // 0x1813f9746: mov r12, r13
    r12 = v14026;

    // 0x1813f9750: sub rax, r13
    rax = t147;

    // 0x1813f975d: add r13, rax
    r13 = t148;

    // 0x1813f976a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v11515;

    // 0x1813f976e: mov r9, rbx
    r9 = v14392;

    // 0x1813f9771: xor r9, r14
    r9 = v14390;

    // 0x1813f9778: mov rdx, r9
    rdx = v14403;

    // 0x1813f977f: mov r15, qword ptr [rbp - 0x68]
    r15 = v11517;

    // 0x1813f978a: mov rsi, r9
    rsi = v14403;

    // 0x1813f97a4: mov r10, rbx
    r10 = v14392;

    // 0x1813f97a7: xor r10, r9
    r10 = v14462;

    // 0x1813f97ae: mov rdx, r10
    rdx = v14473;

    // 0x1813f97b5: mov r11, r10
    r11 = v14473;

    // 0x1813f97cd: imul r13, qword ptr [rbp - 0x10]
    r13 = t149;

    // 0x1813f97d2: mov r8, qword ptr [rbp - 0x78]
    r8 = v12595;

    // 0x1813f97dc: lea r14, [r12 + r13]
    r14 = t150;

    // 0x1813f97e0: add r14, rdi
    r14 = t151;

    // 0x1813f97ed: sub rdi, r14
    rdi = t152;

    // 0x1813f9810: mov r12, rdx
    r12 = v14597;

    // 0x1813f9824: mov r10, rbx
    r10 = v14392;

    // 0x1813f9827: xor r10, rsi
    r10 = v14612;

    // 0x1813f982e: mov rdx, r10
    rdx = v14623;

    // 0x1813f9835: mov r15, r10
    r15 = v14623;

    // 0x1813f984c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12078;

    // 0x1813f9850: mov r9, qword ptr [rbp - 0x40]
    r9 = v13305;

    // 0x1813f986f: sete r9b
    r9 = t153;

    // 0x1813f9881: mov r15, rbx
    r15 = v14392;

    // 0x1813f9884: xor r15, rsi
    r15 = v14700;

    // 0x1813f988b: mov rdx, r15
    rdx = v14711;

    // 0x1813f9892: mov r10, r15
    r10 = v14711;

    // 0x1813f98d4: mov rdx, rbx
    rdx = v14392;

    // 0x1813f98d7: xor rdx, r8
    rdx = v14806;

    // 0x1813f98de: mov rsi, rdx
    rsi = v14817;

    // 0x1813f98e5: mov r12, rdx
    r12 = v14817;

    // 0x1813f98fc: mov rax, r12
    rax = v14861;

    // 0x1813f990d: sub rax, r13
    rax = t154;

    // 0x1813f9910: sub rax, rdi
    rax = v14886;

    // 0x1813f991d: add rcx, rax
    rcx = t155;

    // 0x1813f9920: add r14, qword ptr [rbp - 0x90]
    r14 = t156;

    // 0x1813f9927: add r14, rdi
    r14 = v14912;

    // 0x1813f9934: add rax, r14
    rax = t157;

    // 0x1813f9946: add rax, rcx
    rax = v14930;

    // 0x1813f994d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v11091;

    // 0x1813f9954: mov rcx, rbx
    rcx = v14392;

    // 0x1813f9957: mov rax, qword ptr [rbp - 0xc0]
    rax = v12039;

    // 0x1813f995e: sub rax, rbx
    rax = v14996;

    // 0x1813f9961: or r14, qword ptr [rbp - 0x18]
    r14 = v14556;

    // 0x1813f9965: mov rbx, qword ptr [rbp - 0x20]
    rbx = v14009;

    // 0x1813f9969: mov r9, rbx
    r9 = v15013;

    // 0x1813f996c: mov r10, qword ptr [rbp - 0x30]
    r10 = v13600;

    // 0x1813f9973: mov r15, qword ptr [rbp - 0x88]
    r15 = v11878;

    // 0x1813f997a: or r9, r15
    r9 = v15019;

    // 0x1813f997d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v13726;

    // 0x1813f9981: or r9, rsi
    r9 = v15028;

    // 0x1813f9984: or r9, r14
    r9 = v15037;

    // 0x1813f9987: or r9, qword ptr [rbp - 0x10]
    r9 = t158;

    // 0x1813f998b: imul rax, r9
    rax = t159;

    // 0x1813f998f: add rax, rcx
    rax = v15058;

    // 0x1813f99a0: mov r13, qword ptr [rbp - 0x68]
    r13 = v11517;

    // 0x1813f99c1: mov rax, qword ptr [rbp - 0xd8]
    rax = v12052;

    // 0x1813f99c8: sub rax, rdi
    rax = t160;

    // 0x1813f99d5: add rax, r11
    rax = t161;

    // 0x1813f99d8: mov r8, r15
    r8 = v15026;

    // 0x1813f99df: add rdi, r8
    rdi = v15104;

    // 0x1813f99e2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12091;

    // 0x1813f99e9: sub rcx, rdi
    rcx = t162;

    // 0x1813f99ec: add rdx, rcx
    rdx = t163;

    // 0x1813f99ef: mov rcx, rsi
    rcx = v15035;

    // 0x1813f99f2: or rcx, r10
    rcx = v15017;

    // 0x1813f99f5: imul rdx, rcx
    rdx = v15155;

    // 0x1813f99f9: mov r10, qword ptr [rbp - 0xe0]
    r10 = v12123;

    // 0x1813f9a00: sub r10, rdi
    r10 = t164;

    // 0x1813f9a03: sub r10, rdx
    r10 = t165;

    // 0x1813f9a06: add r10, r11
    r10 = t166;

    // 0x1813f9a09: mov rsi, r10
    rsi = v15194;

    // 0x1813f9a0c: sub rax, r8
    rax = v15123;

    // 0x1813f9a0f: sub rax, rdx
    rax = t167;

    // 0x1813f9a12: add rdx, rdi
    rdx = t168;

    // 0x1813f9a15: mov r11, qword ptr [rbp - 0x10]
    r11 = v14289;

    // 0x1813f9a19: mov r10, r11
    r10 = v15228;

    // 0x1813f9a1c: or r10, rbx
    r10 = t169;

    // 0x1813f9a1f: imul rsi, r10
    rsi = t170;

    // 0x1813f9a23: sub rax, rsi
    rax = t171;

    // 0x1813f9a26: add rdx, rsi
    rdx = t172;

    // 0x1813f9a33: add rsi, rdx
    rsi = t173;

    // 0x1813f9a3a: add rsi, rax
    rsi = v15261;

    // 0x1813f9a3d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v11091;

    // 0x1813f9a52: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v12065;

    // 0x1813f9a59: sub rdx, rdi
    rdx = t174;

    // 0x1813f9a66: add rdx, rsi
    rdx = t175;

    // 0x1813f9a69: mov r8, r15
    r8 = v15026;

    // 0x1813f9a70: add rdi, r8
    rdi = v15296;

    // 0x1813f9a73: mov rax, qword ptr [rbp - 0xf0]
    rax = v12026;

    // 0x1813f9a7a: sub rax, rdi
    rax = t176;

    // 0x1813f9a7d: add rax, rsi
    rax = t177;

    // 0x1813f9a80: imul rax, rcx
    rax = v15347;

    // 0x1813f9a94: sub rcx, rax
    rcx = t178;

    // 0x1813f9aa1: add rsi, rcx
    rsi = t179;

    // 0x1813f9aa4: imul rsi, r10
    rsi = t180;

    // 0x1813f9aa8: sub rdx, r8
    rdx = v15315;

    // 0x1813f9aab: sub rdx, rax
    rdx = t181;

    // 0x1813f9aae: add rax, rdi
    rax = t182;

    // 0x1813f9ab1: sub rdx, rsi
    rdx = t183;

    // 0x1813f9ab4: add rax, rsi
    rax = t184;

    // 0x1813f9ac1: add rcx, rax
    rcx = t185;

    // 0x1813f9ac8: add rcx, rdx
    rcx = v15440;

    // 0x1813f9ad2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v12095;

    // 0x1813f9ad9: sub rcx, qword ptr [rbp - 0xc8]
    rcx = t186;

    // 0x1813f9aea: add rcx, rax
    rcx = t187;

    // 0x1813f9aed: imul rcx, r9
    rcx = t188;

    // 0x1813f9af1: add rcx, qword ptr [rbp - 0xd0]
    rcx = t189;

    // 0x1813f9aff: mov dl, byte ptr [rbp - 2]
    rdx = t190;

    // 0x1813f9b02: or dl, byte ptr [rbp - 4]
    rdx = t191;

    // 0x1813f9b08: mov cl, byte ptr [rbp - 3]
    rcx = t192;

    // 0x1813f9b0b: or cl, al
    rcx = t192;

    // 0x1813f9b0d: or dl, cl
    rdx = t193;

    // 0x1813f9b0f: mov cl, byte ptr [rbp - 5]
    rcx = t194;

    // 0x1813f9b12: or cl, al
    rcx = t194;

    // 0x1813f9b14: and cl, dl
    rcx = t195;

    // 0x1813f9b16: mov r10, qword ptr [rbp - 0x70]
    r10 = v12680;

    // 0x1813f9b1a: mov rax, r10
    rax = v15557;

    // 0x1813f9b1d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v12808;

    // 0x1813f9b24: sub rax, r9
    rax = t196;

    // 0x1813f9b27: movzx ecx, cl
    rcx = t197;

    // 0x1813f9b2a: or r14, rcx
    r14 = v15573;

    // 0x1813f9b2d: imul rax, r14
    rax = t198;

    // 0x1813f9b31: add rax, r9
    rax = t199;

    // 0x1813f9b3b: mov rdi, qword ptr [rbp - 0x100]
    rdi = v12159;

    // 0x1813f9b42: sub rdi, r9
    rdi = t200;

    // 0x1813f9b45: mov rdx, qword ptr [rbp - 0x108]
    rdx = v12146;

    // 0x1813f9b4c: sbb rdx, r10
    rdx = t201;

    // 0x1813f9b5b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v14597;

    // 0x1813f9b64: mov r13, qword ptr [rbp - 0x18]
    r13 = v14556;

    // 0x1813f9b68: or rsi, r13
    rsi = v15652;

    // 0x1813f9b6b: or rcx, rsi
    rcx = v15573;

    // 0x1813f9b6e: imul rdx, rcx
    rdx = t202;

    // 0x1813f9b72: mov rsi, rdx
    rsi = v15668;

    // 0x1813f9b75: mov rax, rcx
    rax = v15661;

    // 0x1813f9b78: mul rdi
    rax = t203;
    rdx = t204;

    // 0x1813f9b7b: or rdx, rsi
    rdx = t205;

    // 0x1813f9b7e: add rax, r9
    rax = t206;

    // 0x1813f9b81: adc rdx, r10
    rdx = t207;

    // 0x1813f9b9c: imul rax, r14
    rax = t208;

    // 0x1813f9baa: add rdx, rax
    rdx = t209;

    // 0x1813f9bb9: mov rdx, qword ptr [rbp - 0x110]
    rdx = v12200;

    // 0x1813f9bc0: sub rdx, r10
    rdx = t210;

    // 0x1813f9bc3: mov rax, qword ptr [rbp - 0x118]
    rax = v12187;

    // 0x1813f9bca: sbb rax, 0
    rax = t211;

    // 0x1813f9bce: imul rax, rcx
    rax = t212;

    // 0x1813f9bd2: imul rdx, rcx
    rdx = t213;

    // 0x1813f9bd6: add rdx, r10
    rdx = t214;

    // 0x1813f9bd9: adc rax, 0
    rax = t215;

    // 0x1813f9beb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13398;

    // 0x1813f9bef: mov rdx, qword ptr [rbp - 0x48]
    rdx = v14318;

    // 0x1813f9bf3: sub rdx, rcx
    rdx = t216;

    // 0x1813f9c00: add rax, rdx
    rax = t217;

    // 0x1813f9c03: imul rax, r11
    rax = t218;

    // 0x1813f9c07: add rax, rcx
    rax = t219;

    // 0x1813f9c14: sub rcx, rax
    rcx = t220;

    // 0x1813f9c1b: sub r12, rax
    r12 = t221;

    // 0x1813f9c1e: sub r12, rcx
    r12 = v15871;

    // 0x1813f9c2b: add rdx, r12
    rdx = t222;

    // 0x1813f9c2e: add rax, qword ptr [rbp - 0x90]
    rax = t223;

    // 0x1813f9c35: add rax, rcx
    rax = v15897;

    // 0x1813f9c42: add rcx, rax
    rcx = t224;

    // 0x1813f9c45: mov r10, qword ptr [rbp - 0x40]
    r10 = v14940;

    // 0x1813f9c4d: add rcx, rdx
    rcx = v15915;

    // 0x1813f9c6f: add rax, rcx
    rax = v15954;

    // 0x1813f9c72: imul rax, qword ptr [rbp - 0x30]
    rax = v15956;

    // 0x1813f9c8c: sub rcx, rdx
    rcx = v15968;

    // 0x1813f9c9c: imul rsi, qword ptr [rbp - 0x20]
    rsi = v16000;

    // 0x1813f9cb1: imul rdi, r11
    rdi = t225;

    // 0x1813f9cb5: sub rcx, rdi
    rcx = t226;

    // 0x1813f9cc2: add r8, rcx
    r8 = t227;

    // 0x1813f9cc9: sub rcx, r8
    rcx = v16034;

    // 0x1813f9cd6: add r9, rcx
    r9 = t228;

    // 0x1813f9ce4: add rax, rdx
    rax = v16078;

    // 0x1813f9cea: add rax, rdi
    rax = t229;

    // 0x1813f9ced: add rax, r8
    rax = v16102;

    // 0x1813f9cf0: add rax, r9
    rax = v16110;

    // 0x1813f9cfd: add rcx, rax
    rcx = t230;

    // 0x1813f9d00: add rcx, qword ptr [rbp - 0x38]
    rcx = t231;

    // 0x1813f9d04: mov r12, rbx
    r12 = v15281;

    // 0x1813f9d0e: pop rbp
    rbp = v11488;

    // 0x18040888e: mov rsp, r12
    rsp = v16144;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15062;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15273;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15452;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10067;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15495;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15586;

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
    zmm1 = t232;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15742;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t233;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v16188;

    // 0x180185aa0: mov rbx, rcx
    rbx = v16186;

    // 0x180185aad: mov rdx, rcx
    rdx = v16186;

    // 0x180185ab0: imul rdx, rax
    rdx = t234;

    // 0x180185ab4: mov r15, rdx
    r15 = v16340;

    // 0x180185ab7: shr r15, 0x20
    r15 = t235;

    // 0x180185abb: mov rcx, rdx
    rcx = v16340;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t236;

    // 0x180185ac2: shr r15, cl
    r15 = t237;

    // 0x180185ac5: xor r15, rdx
    r15 = t238;

    // 0x180185ac8: imul r15, rax
    r15 = t239;

    // 0x180185acc: xor r15, rbx
    r15 = t240;

    // 0x180185ad9: imul rax, r15
    rax = t241;

    // 0x180185ae4: neg rax
    rax = t242;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t243;

    // 0x180185b00: neg rax
    rax = t244;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t245;

    // 0x180185b1c: neg rax
    rax = t246;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t247;

    // 0x180185b38: neg rax
    rax = t248;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t249;

    // 0x180185b57: xor r8, rbx
    r8 = t250;

    // 0x180185b5a: xor r8, rax
    r8 = t251;

    // 0x180185b67: imul rax, r15
    rax = t252;

    // 0x180185b72: sub r9, rax
    r9 = t253;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee7f = t261;
    *(uint8_t*)0x7fff001fee7e = t262;
    *(uint8_t*)0x7fff001fee7d = t263;
    *(uint8_t*)0x7fff001fee7c = t264;
    *(uint8_t*)0x7fff001fee7b = t265;
    *(uint8_t*)0x7fff001fee7a = t266;
    *(uint8_t*)0x7fff001fee79 = t267;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001feebf = t275;
    *(uint8_t*)0x7fff001feebe = t276;
    *(uint8_t*)0x7fff001feebd = t277;
    *(uint8_t*)0x7fff001feebc = t278;
    *(uint8_t*)0x7fff001feebb = t279;
    *(uint8_t*)0x7fff001feeba = t280;
    *(uint8_t*)0x7fff001feeb9 = t281;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t282;
    *(uint8_t*)0x7fff001feec6 = t283;
    *(uint8_t*)0x7fff001feec5 = t284;
    *(uint8_t*)0x7fff001feec4 = t285;
    *(uint8_t*)0x7fff001feec3 = t286;
    *(uint8_t*)0x7fff001feec2 = t287;
    *(uint8_t*)0x7fff001feec1 = t288;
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
    *(uint8_t*)0x7fff001feee7 = t289;
    *(uint8_t*)0x7fff001feee6 = t290;
    *(uint8_t*)0x7fff001feee5 = t291;
    *(uint8_t*)0x7fff001feee4 = t292;
    *(uint8_t*)0x7fff001feee3 = t293;
    *(uint8_t*)0x7fff001feee2 = t294;
    *(uint8_t*)0x7fff001feee1 = t295;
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
    *(uint8_t*)0x7fff001feeff = t296;
    *(uint8_t*)0x7fff001feefe = t297;
    *(uint8_t*)0x7fff001feefd = t298;
    *(uint8_t*)0x7fff001feefc = t299;
    *(uint8_t*)0x7fff001feefb = t300;
    *(uint8_t*)0x7fff001feefa = t301;
    *(uint8_t*)0x7fff001feef9 = t302;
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
    *(uint8_t*)0x7fff001fef0f = t303;
    *(uint8_t*)0x7fff001fef0e = t304;
    *(uint8_t*)0x7fff001fef0d = t305;
    *(uint8_t*)0x7fff001fef0c = t306;
    *(uint8_t*)0x7fff001fef0b = t307;
    *(uint8_t*)0x7fff001fef0a = t308;
    *(uint8_t*)0x7fff001fef09 = t309;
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
    *(uint8_t*)0x7fff001fef37 = t310;
    *(uint8_t*)0x7fff001fef36 = t311;
    *(uint8_t*)0x7fff001fef35 = t312;
    *(uint8_t*)0x7fff001fef34 = t313;
    *(uint8_t*)0x7fff001fef33 = t314;
    *(uint8_t*)0x7fff001fef32 = t315;
    *(uint8_t*)0x7fff001fef31 = t316;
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
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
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
    *(uint8_t*)0x7fff001fef7f = t324;
    *(uint8_t*)0x7fff001fef7e = t325;
    *(uint8_t*)0x7fff001fef7d = t326;
    *(uint8_t*)0x7fff001fef7c = t327;
    *(uint8_t*)0x7fff001fef7b = t328;
    *(uint8_t*)0x7fff001fef7a = t329;
    *(uint8_t*)0x7fff001fef79 = t330;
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
    *(uint8_t*)0x7fff001fefbf = t331;
    *(uint8_t*)0x7fff001fefbe = t332;
    *(uint8_t*)0x7fff001fefbd = t333;
    *(uint8_t*)0x7fff001fefbc = t334;
    *(uint8_t*)0x7fff001fefbb = t335;
    *(uint8_t*)0x7fff001fefba = t336;
    *(uint8_t*)0x7fff001fefb9 = t337;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f3de6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18103cf46: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18103cf57: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181026a22: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181026a30: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x181026a4f: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2811;

    // 0x181026a5d: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x181026a6e: cmp r10, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026b98: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9080096a4c9ac4a5;

    // 0x181026ba6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3214;

    // 0x181026bb1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3236;

    // 0x181026bc1: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb9c7c6d43ae62eb7;

    // 0x181026bc7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3272;

    // 0x181026bdb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb9c7c6d43ae62eb8;

    // 0x181026bde: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x181026be6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3313;

    // 0x181026bf6: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181026c06: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3357;

    // 0x181026c0e: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181026c16: cmp esi, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x181026c2f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3436;

    // 0x181026c33: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026cd1: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc93e94558f923c7f;

    // 0x181026cd8: mov dword ptr [rbp - 0xfc], r9d
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x181026d14: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0xa3;
    *(uint8_t*)0x7fff001fec26 = 0xad;
    *(uint8_t*)0x7fff001fec25 = 0x31;
    *(uint8_t*)0x7fff001fec24 = 0x39;
    *(uint8_t*)0x7fff001fec23 = 0x2d;
    *(uint8_t*)0x7fff001fec22 = 0x3e;
    *(uint8_t*)0x7fff001fec21 = 0x90;
    *(uint64_t*)0x7fff001fec20 = v3618;

    // 0x181026d27: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa44fc6f089a11cca;

    // 0x181026d30: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181026d78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfc20ead829bd96a6;

    // 0x181026d83: mov dword ptr [rbp - 0xf4], ecx
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x181026d8e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3864;

    // 0x181026da4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3904;

    // 0x181026db8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xaefb81cf017a9f;

    // 0x181026dbe: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3938;

    // 0x181026dd1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xaefb81cf017aa0;

    // 0x181026dda: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3968;

    // 0x181026dee: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3987;

    // 0x181026dfc: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4007;

    // 0x181026e03: cmp r12, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026e94: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026e9b: mov dword ptr [rbp - 0xec], esi
    *(uint32_t*)0x7fff001fed44 = 0x1;

    // 0x181026edb: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0xff;
    *(uint8_t*)0x7fff001fec2e = 0xd5;
    *(uint8_t*)0x7fff001fec2d = 0xf2;
    *(uint8_t*)0x7fff001fec2c = 0x33;
    *(uint8_t*)0x7fff001fec2b = 0xe2;
    *(uint8_t*)0x7fff001fec2a = 0xc1;
    *(uint8_t*)0x7fff001fec29 = 0x45;
    *(uint64_t*)0x7fff001fec28 = v4198;

    // 0x181026eee: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026ef7: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4322;

    // 0x181026f3d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026f48: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x181026f55: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v4427;

    // 0x181026f72: cmp eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x10;

    // 0x181026f8a: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026fde: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4615;

    // 0x181027037: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x51;
    *(uint8_t*)0x7fff001fecb6 = 0x23;
    *(uint8_t*)0x7fff001fecb5 = 0x8a;
    *(uint8_t*)0x7fff001fecb4 = 0xca;
    *(uint8_t*)0x7fff001fecb3 = 0xf6;
    *(uint8_t*)0x7fff001fecb2 = 0xb;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v4712;

    // 0x181027087: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x67;
    *(uint8_t*)0x7fff001fec8e = 0x99;
    *(uint8_t*)0x7fff001fec8d = 0x72;
    *(uint8_t*)0x7fff001fec8c = 0xb6;
    *(uint8_t*)0x7fff001fec8b = 0x90;
    *(uint8_t*)0x7fff001fec8a = 0xd5;
    *(uint8_t*)0x7fff001fec89 = 0xc;
    *(uint64_t*)0x7fff001fec88 = v4684;

    // 0x1810270a0: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4845;

    // 0x1810270f0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4a98eda44067a1f7;

    // 0x1810270f6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4953;

    // 0x181027108: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4970;

    // 0x18102717c: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5104;

    // 0x181027189: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5124;

    // 0x1810271a5: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x28;
    *(uint8_t*)0x7fff001fec36 = 0x1a;
    *(uint8_t*)0x7fff001fec35 = 0xfe;
    *(uint8_t*)0x7fff001fec34 = 0xa8;
    *(uint8_t*)0x7fff001fec33 = 0xee;
    *(uint8_t*)0x7fff001fec32 = 0xad;
    *(uint8_t*)0x7fff001fec31 = 0xad;
    *(uint64_t*)0x7fff001fec30 = v5160;

    // 0x1810271b2: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1810271ee: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xb;
    *(uint8_t*)0x7fff001fecbe = 0x52;
    *(uint8_t*)0x7fff001fecbd = 0xb4;
    *(uint8_t*)0x7fff001fecbc = 0x10;
    *(uint8_t*)0x7fff001fecbb = 0x28;
    *(uint8_t*)0x7fff001fecba = 0x22;
    *(uint8_t*)0x7fff001fecb9 = 0x87;
    *(uint64_t*)0x7fff001fecb8 = v5096;

    // 0x181027204: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0xfd;
    *(uint8_t*)0x7fff001fec5e = 0xdc;
    *(uint8_t*)0x7fff001fec5d = 0x1;
    *(uint8_t*)0x7fff001fec5c = 0x35;
    *(uint8_t*)0x7fff001fec5b = 0x47;
    *(uint8_t*)0x7fff001fec5a = 0xee;
    *(uint8_t*)0x7fff001fec59 = 0x34;
    *(uint64_t*)0x7fff001fec58 = v5278;

    // 0x181027210: mov dword ptr [rbp - 0xe4], eax
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x181027256: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0xd8;
    *(uint8_t*)0x7fff001fec66 = 0xbc;
    *(uint8_t*)0x7fff001fec65 = 0x53;
    *(uint8_t*)0x7fff001fec64 = 0x7d;
    *(uint8_t*)0x7fff001fec63 = 0xe4;
    *(uint8_t*)0x7fff001fec62 = 0xed;
    *(uint8_t*)0x7fff001fec61 = 0x1d;
    *(uint64_t*)0x7fff001fec60 = v5371;

    // 0x181027265: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x181027272: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5409;

    // 0x1810272f0: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5552;

    // 0x181027306: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc869a4d9077977cd;

    // 0x18102730f: mov dword ptr [rbp - 0xdc], ecx
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x18102734d: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x6a;
    *(uint8_t*)0x7fff001fecd6 = 0x9f;
    *(uint8_t*)0x7fff001fecd5 = 0xc6;
    *(uint8_t*)0x7fff001fecd4 = 0x70;
    *(uint8_t*)0x7fff001fecd3 = 0x6e;
    *(uint8_t*)0x7fff001fecd2 = 0x9d;
    *(uint8_t*)0x7fff001fecd1 = 0x77;
    *(uint64_t*)0x7fff001fecd0 = v5537;

    // 0x181027360: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8bbb6d0f5ad7cce3;

    // 0x181027367: mov dword ptr [rbp - 0xd4], edi
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1810273aa: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3a7bab1ae07af7cc;

    // 0x1810273c2: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1810273cf: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v5813;

    // 0x1810273ee: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5852;

    // 0x1810273f9: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5870;

    // 0x181027400: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5883;

    // 0x181027443: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t338;
    *(uint8_t*)0x7fff001fecae = t339;
    *(uint8_t*)0x7fff001fecad = t340;
    *(uint8_t*)0x7fff001fecac = t341;
    *(uint8_t*)0x7fff001fecab = t342;
    *(uint8_t*)0x7fff001fecaa = t343;
    *(uint8_t*)0x7fff001feca9 = t344;
    *(uint64_t*)0x7fff001feca8 = v5936;

    // 0x18102745f: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t345;
    *(uint8_t*)0x7fff001fec9e = t346;
    *(uint8_t*)0x7fff001fec9d = t347;
    *(uint8_t*)0x7fff001fec9c = t348;
    *(uint8_t*)0x7fff001fec9b = t349;
    *(uint8_t*)0x7fff001fec9a = t350;
    *(uint8_t*)0x7fff001fec99 = t351;
    *(uint64_t*)0x7fff001fec98 = v5965;

    // 0x181027469: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5980;

    // 0x181027474: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v5993;

    // 0x18102747c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t352;
    *(uint8_t*)0x7fff001fecde = t353;
    *(uint8_t*)0x7fff001fecdd = t354;
    *(uint8_t*)0x7fff001fecdc = t355;
    *(uint8_t*)0x7fff001fecdb = t356;
    *(uint8_t*)0x7fff001fecda = t357;
    *(uint8_t*)0x7fff001fecd9 = t358;
    *(uint64_t*)0x7fff001fecd8 = v6006;

    // 0x18102748a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t359;
    *(uint8_t*)0x7fff001fecce = t360;
    *(uint8_t*)0x7fff001feccd = t361;
    *(uint8_t*)0x7fff001feccc = t362;
    *(uint8_t*)0x7fff001feccb = t363;
    *(uint8_t*)0x7fff001fecca = t364;
    *(uint8_t*)0x7fff001fecc9 = t365;
    *(uint64_t*)0x7fff001fecc8 = v6019;

    // 0x181027498: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t366;
    *(uint8_t*)0x7fff001feca6 = t367;
    *(uint8_t*)0x7fff001feca5 = t368;
    *(uint8_t*)0x7fff001feca4 = t369;
    *(uint8_t*)0x7fff001feca3 = t370;
    *(uint8_t*)0x7fff001feca2 = t371;
    *(uint8_t*)0x7fff001feca1 = t372;
    *(uint64_t*)0x7fff001feca0 = v6032;

    // 0x1810274a6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t373;
    *(uint8_t*)0x7fff001fece6 = t374;
    *(uint8_t*)0x7fff001fece5 = t375;
    *(uint8_t*)0x7fff001fece4 = t376;
    *(uint8_t*)0x7fff001fece3 = t377;
    *(uint8_t*)0x7fff001fece2 = t378;
    *(uint8_t*)0x7fff001fece1 = t379;
    *(uint64_t*)0x7fff001fece0 = v6045;

    // 0x1810274b4: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v6058;

    // 0x1810274c2: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v6071;

    // 0x1810274d0: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6084;

    // 0x1810274de: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6097;

    // 0x1810274fa: mov qword ptr [rbx + rax], rcx
    *(uint8_t*)0x7fff001fed27 = t380;
    *(uint8_t*)0x7fff001fed26 = t381;
    *(uint8_t*)0x7fff001fed25 = t382;
    *(uint8_t*)0x7fff001fed24 = t383;
    *(uint8_t*)0x7fff001fed23 = t384;
    *(uint8_t*)0x7fff001fed22 = t385;
    *(uint8_t*)0x7fff001fed21 = t386;
    *(uint64_t*)0x7fff001fed20 = v6110;

    // 0x181027509: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6129;

    // 0x181027534: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v6167;

    // 0x18102753f: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v6186;

    // 0x181027549: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6205;

    // 0x181027553: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6224;

    // 0x181027616: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fed20 = v6436;

    // 0x18102761a: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v6303;

    // 0x181027632: cmp rcx, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v6476;

    // 0x18102766d: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x18;

    // 0x181027686: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810276d7: cmp rax, r15
    *(bytes<0>*)<sym> = v6680;

    // 0x18102774f: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027782: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18102779a: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810277ed: cmp rdx, r15
    *(bytes<0>*)<sym> = v7084;

    // 0x181027875: mov dword ptr [rsi + rax], ecx
    *(uint32_t*)0x7fff001fed20 = 0x1f;

    // 0x1810278c5: mov qword ptr [r10 + r9], rcx
    *(uint64_t*)0x7fff001fec00 = v7298;

    // 0x1810278da: cmp ecx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810278f6: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027948: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7538;

    // 0x18102795c: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027973: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v7587;

    // 0x18102799d: cmp r9d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810279b6: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027a56: mov qword ptr [r10 + rdx], r11
    *(uint64_t*)0x7fff001fec00 = v7863;

    // 0x181027aa4: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7977;

    // 0x181027abf: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7992;

    // 0x181027aed: cmp r10d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x30;

    // 0x181027b06: cmp r14d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027b7c: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v8235;

    // 0x181027b88: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v8256;

    // 0x181027bdf: movdqu xmmword ptr [r9 + rsi], xmm1
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint8_t*)0x7fff001fec07 = 0x4b;
    *(uint8_t*)0x7fff001fec06 = 0x84;
    *(uint8_t*)0x7fff001fec05 = 0xe6;
    *(uint8_t*)0x7fff001fec04 = 0x1d;
    *(uint8_t*)0x7fff001fec03 = 0xc5;
    *(uint8_t*)0x7fff001fec02 = 0x43;
    *(uint8_t*)0x7fff001fec01 = 0xda;
    *(uint128_t*)0x7fff001fec00 = 0x4b84e61dc543dac8;

    // 0x181027bf9: cmp rsi, rcx
    *(bytes<0>*)<sym> = v8372;

    // 0x181027c41: cmp rcx, qword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = v8453;

    // 0x181027c97: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd3 = 0x9e;
    *(uint8_t*)0x7fff001fedd2 = 0x64;
    *(uint8_t*)0x7fff001fedd1 = 0xa1;
    *(uint64_t*)0x7fff001fedd0 = v8564;

    // 0x181027cd5: cmp ecx, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027cf0: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027d59: cmp rax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027d61: mov qword ptr [rsi + rdx], r9
    *(uint64_t*)0x7fff001fed20 = v8617;

    // 0x181027dbc: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v8947;

    // 0x181027dcf: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v8974;

    // 0x181027dda: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8993;

    // 0x181027e13: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x181027e81: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9200;

    // 0x181027e93: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v9229;

    // 0x181027f60: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v9450;

    // 0x181028021: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9672;

    // 0x181028075: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v9754;

    // 0x181028144: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v10006;

    // 0x181028199: mov qword ptr [r14], r13
    *(uint64_t*)0x7fff001fee40 = v9680;

    // 0x18102819c: mov qword ptr [r14 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t387;
    *(uint8_t*)0x7fff001feebe = t388;
    *(uint8_t*)0x7fff001feebd = t389;
    *(uint8_t*)0x7fff001feebc = t390;
    *(uint8_t*)0x7fff001feebb = t391;
    *(uint8_t*)0x7fff001feeba = t392;
    *(uint8_t*)0x7fff001feeb9 = t393;
    *(uint64_t*)0x7fff001feeb8 = v9838;

    // 0x1810281a0: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t394;
    *(uint8_t*)0x7fff001feec6 = t395;
    *(uint8_t*)0x7fff001feec5 = t396;
    *(uint8_t*)0x7fff001feec4 = t397;
    *(uint8_t*)0x7fff001feec3 = t398;
    *(uint8_t*)0x7fff001feec2 = t399;
    *(uint8_t*)0x7fff001feec1 = t400;
    *(uint64_t*)0x7fff001feec0 = v9986;

    // 0x1810281a7: mov qword ptr [r14 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t401;
    *(uint8_t*)0x7fff001feefe = t402;
    *(uint8_t*)0x7fff001feefd = t403;
    *(uint8_t*)0x7fff001feefc = t404;
    *(uint8_t*)0x7fff001feefb = t405;
    *(uint8_t*)0x7fff001feefa = t406;
    *(uint8_t*)0x7fff001feef9 = t407;
    *(uint64_t*)0x7fff001feef8 = v10067;

    // 0x1810281b5: mov qword ptr [r14 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t408;
    *(uint8_t*)0x7fff001fef0e = t409;
    *(uint8_t*)0x7fff001fef0d = t410;
    *(uint8_t*)0x7fff001fef0c = t411;
    *(uint8_t*)0x7fff001fef0b = t412;
    *(uint8_t*)0x7fff001fef0a = t413;
    *(uint8_t*)0x7fff001fef09 = t414;
    *(uint64_t*)0x7fff001fef08 = v10151;

    // 0x181028221: mov qword ptr [r14 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t415;
    *(uint8_t*)0x7fff001fef36 = t416;
    *(uint8_t*)0x7fff001fef35 = t417;
    *(uint8_t*)0x7fff001fef34 = t418;
    *(uint8_t*)0x7fff001fef33 = t419;
    *(uint8_t*)0x7fff001fef32 = t420;
    *(uint8_t*)0x7fff001fef31 = t421;
    *(uint64_t*)0x7fff001fef30 = v10195;

    // 0x1810282af: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v10420;

    // 0x18102831d: mov qword ptr [r8 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v10560;

    // 0x181028376: mov qword ptr [r8 + 0x140], rbx
    *(uint64_t*)0x7fff001fef80 = v10552;

    // 0x18102837d: mov qword ptr [r8 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v10661;

    // 0x181028384: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10653;

    // 0x1810284b1: mov qword ptr [rsi + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v10898;

    // 0x1810284dc: mov qword ptr [rsi + 0x188], r12
    *(uint64_t*)0x7fff001fefc8 = v11061;

    // 0x1810284e3: mov qword ptr [rsi + 0x180], r10
    *(uint64_t*)0x7fff001fefc0 = v11053;

    // 0x18102857c: mov qword ptr [rsi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11249;

    // 0x1813f8dfa: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v11488;

    // 0x1813f8e1f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5e070596bd80728d;

    // 0x1813f8e32: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5e070596bd80728e;

    // 0x1813f8f45: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xebdb3b0b6749c841;

    // 0x1813f8f52: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11878;

    // 0x1813f8f6c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v11902;

    // 0x1813f8f90: cmp edx, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1813f8fa7: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813f8fae: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc3;
    *(uint8_t*)0x7fff001feda6 = 0x43;
    *(uint8_t*)0x7fff001feda5 = 0x79;
    *(uint8_t*)0x7fff001feda4 = 0x34;
    *(uint8_t*)0x7fff001feda3 = 0x8d;
    *(uint8_t*)0x7fff001feda2 = 0xeb;
    *(uint8_t*)0x7fff001feda1 = 0xd7;
    *(uint64_t*)0x7fff001feda0 = v12013;

    // 0x1813f8fba: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t429;
    *(uint8_t*)0x7fff001fed46 = t430;
    *(uint8_t*)0x7fff001fed45 = t431;
    *(uint8_t*)0x7fff001fed44 = t432;
    *(uint8_t*)0x7fff001fed43 = t433;
    *(uint8_t*)0x7fff001fed42 = t434;
    *(uint8_t*)0x7fff001fed41 = t435;
    *(uint64_t*)0x7fff001fed40 = v12026;

    // 0x1813f8fc6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t436;
    *(uint8_t*)0x7fff001fed76 = t437;
    *(uint8_t*)0x7fff001fed75 = t438;
    *(uint8_t*)0x7fff001fed74 = t439;
    *(uint8_t*)0x7fff001fed73 = t440;
    *(uint8_t*)0x7fff001fed72 = t441;
    *(uint8_t*)0x7fff001fed71 = t442;
    *(uint64_t*)0x7fff001fed70 = v12039;

    // 0x1813f8fd2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t443;
    *(uint8_t*)0x7fff001fed5e = t444;
    *(uint8_t*)0x7fff001fed5d = t445;
    *(uint8_t*)0x7fff001fed5c = t446;
    *(uint8_t*)0x7fff001fed5b = t447;
    *(uint8_t*)0x7fff001fed5a = t448;
    *(uint8_t*)0x7fff001fed59 = t449;
    *(uint64_t*)0x7fff001fed58 = v12052;

    // 0x1813f8fe1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t450;
    *(uint8_t*)0x7fff001fed4e = t451;
    *(uint8_t*)0x7fff001fed4d = t452;
    *(uint8_t*)0x7fff001fed4c = t453;
    *(uint8_t*)0x7fff001fed4b = t454;
    *(uint8_t*)0x7fff001fed4a = t455;
    *(uint8_t*)0x7fff001fed49 = t456;
    *(uint64_t*)0x7fff001fed48 = v12065;

    // 0x1813f8ff0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t457;
    *(uint8_t*)0x7fff001fedfe = t458;
    *(uint8_t*)0x7fff001fedfd = t459;
    *(uint8_t*)0x7fff001fedfc = t460;
    *(uint8_t*)0x7fff001fedfb = t461;
    *(uint8_t*)0x7fff001fedfa = t462;
    *(uint8_t*)0x7fff001fedf9 = t463;
    *(uint64_t*)0x7fff001fedf8 = v12078;

    // 0x1813f900c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t464;
    *(uint8_t*)0x7fff001fed3e = t465;
    *(uint8_t*)0x7fff001fed3d = t466;
    *(uint8_t*)0x7fff001fed3c = t467;
    *(uint8_t*)0x7fff001fed3b = t468;
    *(uint8_t*)0x7fff001fed3a = t469;
    *(uint8_t*)0x7fff001fed39 = t470;
    *(uint64_t*)0x7fff001fed38 = v12095;

    // 0x1813f9023: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12110;

    // 0x1813f902f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t471;
    *(uint8_t*)0x7fff001fed56 = t472;
    *(uint8_t*)0x7fff001fed55 = t473;
    *(uint8_t*)0x7fff001fed54 = t474;
    *(uint8_t*)0x7fff001fed53 = t475;
    *(uint8_t*)0x7fff001fed52 = t476;
    *(uint8_t*)0x7fff001fed51 = t477;
    *(uint64_t*)0x7fff001fed50 = v12123;

    // 0x1813f9036: mov eax, dword ptr [r12 + 0x138]
    *(bytes<0>*)<sym> = t478;

    // 0x1813f903e: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t328;
    *(uint8_t*)0x7fff001fee1a = t329;
    *(uint8_t*)0x7fff001fee19 = t330;
    *(uint32_t*)0x7fff001fee18 = v12136;

    // 0x1813f9049: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12146;

    // 0x1813f9058: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12159;

    // 0x1813f9067: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v12172;

    // 0x1813f907b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12187;

    // 0x1813f908a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12200;

    // 0x1813f9091: mov qword ptr [rsi + r15], r15
    *(uint64_t*)0x7fff001fed00 = v11515;

    // 0x1813f90c6: mov qword ptr [rdx + rsi], r15
    *(uint64_t*)0x7fff001fed00 = v11515;

    // 0x1813f90ca: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11515;

    // 0x1813f9108: mov qword ptr [r9 + rsi], r15
    *(uint64_t*)0x7fff001fed00 = v11515;

    // 0x1813f912f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12269;

    // 0x1813f9174: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xb93d810f0887ddb;

    // 0x1813f9177: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1813f917b: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v11091;

    // 0x1813f918b: cmp r13, r12
    *(bytes<0>*)<sym> = 0xb93d810f0887ddc;

    // 0x1813f91a2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t479;
    *(uint8_t*)0x7fff001fed6e = t480;
    *(uint8_t*)0x7fff001fed6d = t481;
    *(uint8_t*)0x7fff001fed6c = t482;
    *(uint8_t*)0x7fff001fed6b = t483;
    *(uint8_t*)0x7fff001fed6a = t484;
    *(uint8_t*)0x7fff001fed69 = t485;
    *(uint64_t*)0x7fff001fed68 = v12458;

    // 0x1813f91cc: cmp r13, r11
    *(bytes<0>*)<sym> = 0xf25ca51cc7396f02;

    // 0x1813f91d2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12595;

    // 0x1813f91e0: mov qword ptr [r11 + r15], r8
    *(uint8_t*)0x7fff001fed07 = t486;
    *(uint8_t*)0x7fff001fed06 = t487;
    *(uint8_t*)0x7fff001fed05 = t488;
    *(uint8_t*)0x7fff001fed04 = t489;
    *(uint8_t*)0x7fff001fed03 = t490;
    *(uint8_t*)0x7fff001fed02 = t491;
    *(uint8_t*)0x7fff001fed01 = t492;
    *(uint64_t*)0x7fff001fed00 = v12091;

    // 0x1813f91f7: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t493;
    *(uint8_t*)0x7fff001fed66 = t494;
    *(uint8_t*)0x7fff001fed65 = t495;
    *(uint8_t*)0x7fff001fed64 = t496;
    *(uint8_t*)0x7fff001fed63 = t497;
    *(uint8_t*)0x7fff001fed62 = t498;
    *(uint8_t*)0x7fff001fed61 = t499;
    *(uint64_t*)0x7fff001fed60 = v12639;

    // 0x1813f9211: mov r12d, edx
    *(bytes<0>*)<sym> = t500;

    // 0x1813f9214: and r12d, r15d
    *(bytes<0>*)<sym> = t501;

    // 0x1813f9217: lea r11d, [rcx + 0x10]
    *(bytes<0>*)<sym> = t502;

    // 0x1813f921b: and r11d, r15d
    *(bytes<0>*)<sym> = t503;

    // 0x1813f9225: mov ecx, eax
    *(bytes<0>*)<sym> = t504;

    // 0x1813f9227: and ecx, r15d
    *(bytes<0>*)<sym> = t505;

    // 0x1813f922a: cmp r11d, r12d
    *(bytes<0>*)<sym> = t506;

    // 0x1813f922d: adc eax, 0
    *(bytes<0>*)<sym> = t507;

    // 0x1813f9230: and r15d, eax
    *(bytes<0>*)<sym> = t508;

    // 0x1813f9241: cmp r15d, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x1813f9253: movzx eax, al
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x1813f925d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t512;
    *(uint8_t*)0x7fff001fed7e = t513;
    *(uint8_t*)0x7fff001fed7d = t514;
    *(uint8_t*)0x7fff001fed7c = t515;
    *(uint8_t*)0x7fff001fed7b = t516;
    *(uint8_t*)0x7fff001fed7a = t517;
    *(uint8_t*)0x7fff001fed79 = t518;
    *(uint64_t*)0x7fff001fed78 = v12808;

    // 0x1813f9285: movq xmm0, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x1813f928a: movq xmm1, rax
    *(bytes<0>*)<sym> = t520;

    // 0x1813f928f: punpcklqdq xmm1, xmm0
    *(bytes<0>*)<sym> = t521;

    // 0x1813f9293: movdqu xmmword ptr [r9 + r10], xmm1
    *(uint8_t*)0x7fff001ff34f = t522;
    *(uint8_t*)0x7fff001ff34e = t523;
    *(uint8_t*)0x7fff001ff34d = t524;
    *(uint8_t*)0x7fff001ff34c = t525;
    *(uint8_t*)0x7fff001ff34b = t526;
    *(uint8_t*)0x7fff001ff34a = t527;
    *(uint8_t*)0x7fff001ff349 = t528;
    *(uint8_t*)0x7fff001ff348 = t529;
    *(uint8_t*)0x7fff001ff347 = t530;
    *(uint8_t*)0x7fff001ff346 = t531;
    *(uint8_t*)0x7fff001ff345 = t532;
    *(uint8_t*)0x7fff001ff344 = t533;
    *(uint8_t*)0x7fff001ff343 = t534;
    *(uint8_t*)0x7fff001ff342 = t535;
    *(uint8_t*)0x7fff001ff341 = t536;
    *(uint128_t*)0x7fff001ff340 = v12880;

    // 0x1813f92d5: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fed07 = t537;
    *(uint8_t*)0x7fff001fed06 = t538;
    *(uint8_t*)0x7fff001fed05 = t539;
    *(uint8_t*)0x7fff001fed04 = t540;
    *(uint8_t*)0x7fff001fed03 = t541;
    *(uint8_t*)0x7fff001fed02 = t542;
    *(uint8_t*)0x7fff001fed01 = t543;
    *(uint64_t*)0x7fff001fed00 = v12955;

    // 0x1813f92e9: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t486;
    *(uint8_t*)0x7fff001fed86 = t487;
    *(uint8_t*)0x7fff001fed85 = t488;
    *(uint8_t*)0x7fff001fed84 = t489;
    *(uint8_t*)0x7fff001fed83 = t490;
    *(uint8_t*)0x7fff001fed82 = t491;
    *(uint8_t*)0x7fff001fed81 = t492;
    *(uint64_t*)0x7fff001fed80 = v12091;

    // 0x1813f9336: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t544;
    *(uint8_t*)0x7fff001fedc6 = t545;
    *(uint8_t*)0x7fff001fedc5 = t546;
    *(uint8_t*)0x7fff001fedc4 = t547;
    *(uint8_t*)0x7fff001fedc3 = t548;
    *(uint8_t*)0x7fff001fedc2 = t549;
    *(uint8_t*)0x7fff001fedc1 = t550;
    *(uint64_t*)0x7fff001fedc0 = v12680;

    // 0x1813f933d: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v12856;

    // 0x1813f9367: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13137;

    // 0x1813f93f8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t551;
    *(uint8_t*)0x7fff001fedf6 = t552;
    *(uint8_t*)0x7fff001fedf5 = t553;
    *(uint8_t*)0x7fff001fedf4 = t554;
    *(uint8_t*)0x7fff001fedf3 = t555;
    *(uint8_t*)0x7fff001fedf2 = t556;
    *(uint8_t*)0x7fff001fedf1 = t557;
    *(uint64_t*)0x7fff001fedf0 = v13305;

    // 0x1813f9438: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x89;
    *(uint8_t*)0x7fff001fede6 = 0x88;
    *(uint8_t*)0x7fff001fede5 = 0x22;
    *(uint8_t*)0x7fff001fede4 = 0xf4;
    *(uint8_t*)0x7fff001fede3 = 0x5d;
    *(uint8_t*)0x7fff001fede2 = 0x39;
    *(uint8_t*)0x7fff001fede1 = 0x63;
    *(uint64_t*)0x7fff001fede0 = v13398;

    // 0x1813f94dc: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x56;

    // 0x1813f94e8: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13600;

    // 0x1813f9543: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x276dbd0df27286eb;

    // 0x1813f9556: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13726;

    // 0x1813f95c5: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xb4;
    *(uint8_t*)0x7fff001fedce = 0x5d;
    *(uint8_t*)0x7fff001fedcd = 0x63;
    *(uint8_t*)0x7fff001fedcc = 0xa4;
    *(uint8_t*)0x7fff001fedcb = 0xf3;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0xa9;
    *(uint64_t*)0x7fff001fedc8 = v11517;

    // 0x1813f95d8: mov ecx, edx
    *(bytes<0>*)<sym> = t558;

    // 0x1813f9607: mov ecx, edx
    *(bytes<0>*)<sym> = t559;

    // 0x1813f962d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14009;

    // 0x1813f9648: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t560;
    *(uint8_t*)0x7fff001fee2c = t560;

    // 0x1813f966f: mov ecx, edx
    *(bytes<0>*)<sym> = t561;

    // 0x1813f9681: mov dword ptr [rcx + r8], edx
    *(uint8_t*)0x7fff001fed03 = t328;
    *(uint8_t*)0x7fff001fed02 = t329;
    *(uint8_t*)0x7fff001fed01 = t330;
    *(uint32_t*)0x7fff001fed00 = v12136;

    // 0x1813f969c: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t562;
    *(uint8_t*)0x7fff001fee2d = t562;

    // 0x1813f96ca: mov ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x1813f96e8: cmp r11, rcx
    *(bytes<0>*)<sym> = t564;

    // 0x1813f96f1: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t565;
    *(uint8_t*)0x7fff001fee2e = t565;

    // 0x1813f9718: mov ecx, edx
    *(bytes<0>*)<sym> = t566;

    // 0x1813f971d: movzx eax, dil
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x1813f9721: and r8d, eax
    *(bytes<0>*)<sym> = t569;

    // 0x1813f9724: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t570;
    *(uint8_t*)0x7fff001fee26 = t571;
    *(uint8_t*)0x7fff001fee25 = t572;
    *(uint8_t*)0x7fff001fee24 = t573;
    *(uint8_t*)0x7fff001fee23 = t574;
    *(uint8_t*)0x7fff001fee22 = t575;
    *(uint8_t*)0x7fff001fee21 = t576;
    *(uint64_t*)0x7fff001fee20 = v14289;

    // 0x1813f9732: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t577;
    *(uint8_t*)0x7fff001fedee = t578;
    *(uint8_t*)0x7fff001feded = t579;
    *(uint8_t*)0x7fff001fedec = t580;
    *(uint8_t*)0x7fff001fedeb = t581;
    *(uint8_t*)0x7fff001fedea = t582;
    *(uint8_t*)0x7fff001fede9 = t583;
    *(uint64_t*)0x7fff001fede8 = v14318;

    // 0x1813f973f: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xa5;
    *(uint8_t*)0x7fff001fed9e = 0x28;
    *(uint8_t*)0x7fff001fed9d = 0x1e;
    *(uint8_t*)0x7fff001fed9c = 0x49;
    *(uint8_t*)0x7fff001fed9b = 0xaa;
    *(uint8_t*)0x7fff001fed9a = 0x7d;
    *(uint8_t*)0x7fff001fed99 = 0x34;
    *(uint64_t*)0x7fff001fed98 = v13844;

    // 0x1813f9749: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x23;
    *(uint8_t*)0x7fff001fed96 = 0x45;
    *(uint8_t*)0x7fff001fed95 = 0xf4;
    *(uint8_t*)0x7fff001fed94 = 0x42;
    *(uint8_t*)0x7fff001fed93 = 0x58;
    *(uint8_t*)0x7fff001fed92 = 0x20;
    *(uint8_t*)0x7fff001fed91 = 0xa2;
    *(uint64_t*)0x7fff001fed90 = v14026;

    // 0x1813f97f3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14556;

    // 0x1813f980a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x523dc5fd9dc1e901;

    // 0x1813f9813: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v14597;

    // 0x1813f986c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9e780f5ab3446bb5;

    // 0x1813f9873: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1813f98be: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb6b5ab05ace512;

    // 0x1813f98c7: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1813f993e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14940;

    // 0x1813f9949: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t584;
    *(uint8_t*)0x7fff001fedfe = t585;
    *(uint8_t*)0x7fff001fedfd = t586;
    *(uint8_t*)0x7fff001fedfc = t587;
    *(uint8_t*)0x7fff001fedfb = t588;
    *(uint8_t*)0x7fff001fedfa = t589;
    *(uint8_t*)0x7fff001fedf9 = t590;
    *(uint64_t*)0x7fff001fedf8 = v14962;

    // 0x1813f9951: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t584;
    *(uint8_t*)0x7fff001fee46 = t585;
    *(uint8_t*)0x7fff001fee45 = t586;
    *(uint8_t*)0x7fff001fee44 = t587;
    *(uint8_t*)0x7fff001fee43 = t588;
    *(uint8_t*)0x7fff001fee42 = t589;
    *(uint8_t*)0x7fff001fee41 = t590;
    *(uint64_t*)0x7fff001fee40 = v14962;

    // 0x1813f9992: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t591;
    *(uint8_t*)0x7fff001fee7e = t592;
    *(uint8_t*)0x7fff001fee7d = t593;
    *(uint8_t*)0x7fff001fee7c = t594;
    *(uint8_t*)0x7fff001fee7b = t595;
    *(uint8_t*)0x7fff001fee7a = t596;
    *(uint8_t*)0x7fff001fee79 = t597;
    *(uint64_t*)0x7fff001fee78 = v15062;

    // 0x1813f9a41: mov qword ptr [rbx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t598;
    *(uint8_t*)0x7fff001feebe = t599;
    *(uint8_t*)0x7fff001feebd = t600;
    *(uint8_t*)0x7fff001feebc = t601;
    *(uint8_t*)0x7fff001feebb = t602;
    *(uint8_t*)0x7fff001feeba = t603;
    *(uint8_t*)0x7fff001feeb9 = t604;
    *(uint64_t*)0x7fff001feeb8 = v15273;

    // 0x1813f9acb: mov qword ptr [rbx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t605;
    *(uint8_t*)0x7fff001feec6 = t606;
    *(uint8_t*)0x7fff001feec5 = t607;
    *(uint8_t*)0x7fff001feec4 = t608;
    *(uint8_t*)0x7fff001feec3 = t609;
    *(uint8_t*)0x7fff001feec2 = t610;
    *(uint8_t*)0x7fff001feec1 = t611;
    *(uint64_t*)0x7fff001feec0 = v15452;

    // 0x1813f9af8: mov qword ptr [rbx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t612;
    *(uint8_t*)0x7fff001fef0e = t613;
    *(uint8_t*)0x7fff001fef0d = t614;
    *(uint8_t*)0x7fff001fef0c = t615;
    *(uint8_t*)0x7fff001fef0b = t616;
    *(uint8_t*)0x7fff001fef0a = t617;
    *(uint8_t*)0x7fff001fef09 = t618;
    *(uint64_t*)0x7fff001fef08 = v15495;

    // 0x1813f9b27: movzx ecx, cl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x1813f9b34: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t621;
    *(uint8_t*)0x7fff001fef36 = t622;
    *(uint8_t*)0x7fff001fef35 = t623;
    *(uint8_t*)0x7fff001fef34 = t624;
    *(uint8_t*)0x7fff001fef33 = t625;
    *(uint8_t*)0x7fff001fef32 = t626;
    *(uint8_t*)0x7fff001fef31 = t627;
    *(uint64_t*)0x7fff001fef30 = v15586;

    // 0x1813f9b84: mov qword ptr [rbx + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t628;
    *(uint8_t*)0x7fff001fef8e = t629;
    *(uint8_t*)0x7fff001fef8d = t630;
    *(uint8_t*)0x7fff001fef8c = t631;
    *(uint8_t*)0x7fff001fef8b = t632;
    *(uint8_t*)0x7fff001fef8a = t633;
    *(uint8_t*)0x7fff001fef89 = t634;
    *(uint64_t*)0x7fff001fef88 = v15696;

    // 0x1813f9b8b: mov qword ptr [rbx + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t635;
    *(uint8_t*)0x7fff001fef86 = t636;
    *(uint8_t*)0x7fff001fef85 = t637;
    *(uint8_t*)0x7fff001fef84 = t638;
    *(uint8_t*)0x7fff001fef83 = t639;
    *(uint8_t*)0x7fff001fef82 = t640;
    *(uint8_t*)0x7fff001fef81 = t641;
    *(uint64_t*)0x7fff001fef80 = v15688;

    // 0x1813f9bb2: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15742;

    // 0x1813f9bdd: mov qword ptr [rbx + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t642;
    *(uint8_t*)0x7fff001fefce = t643;
    *(uint8_t*)0x7fff001fefcd = t644;
    *(uint8_t*)0x7fff001fefcc = t645;
    *(uint8_t*)0x7fff001fefcb = t646;
    *(uint8_t*)0x7fff001fefca = t647;
    *(uint8_t*)0x7fff001fefc9 = t648;
    *(uint64_t*)0x7fff001fefc8 = v15793;

    // 0x1813f9be4: mov qword ptr [rbx + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t649;
    *(uint8_t*)0x7fff001fefc6 = t650;
    *(uint8_t*)0x7fff001fefc5 = t651;
    *(uint8_t*)0x7fff001fefc4 = t652;
    *(uint8_t*)0x7fff001fefc3 = t653;
    *(uint8_t*)0x7fff001fefc2 = t654;
    *(uint8_t*)0x7fff001fefc1 = t655;
    *(uint64_t*)0x7fff001fefc0 = v15785;

    // 0x1813f9c50: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t656;
    *(uint8_t*)0x7fff001fefde = t657;
    *(uint8_t*)0x7fff001fefdd = t658;
    *(uint8_t*)0x7fff001fefdc = t659;
    *(uint8_t*)0x7fff001fefdb = t660;
    *(uint8_t*)0x7fff001fefda = t661;
    *(uint8_t*)0x7fff001fefd9 = t662;
    *(uint64_t*)0x7fff001fefd8 = v15929;

    // 0x180408891: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x88;
    *(uint64_t*)0x7fff001fee38 = 0x180408896;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t663;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t664;

    // 0x18040889e: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x88;
    *(uint64_t*)0x7fff001feff8 = 0x1804088a3;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t665;
    *(uint8_t*)0x7fff001feff6 = t666;
    *(uint8_t*)0x7fff001feff5 = t667;
    *(uint8_t*)0x7fff001feff4 = t668;
    *(uint8_t*)0x7fff001feff3 = t669;
    *(uint8_t*)0x7fff001feff2 = t670;
    *(uint8_t*)0x7fff001feff1 = t671;
    *(uint64_t*)0x7fff001feff0 = v16194;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t672;
    *(uint8_t*)0x7fff001fefee = t673;
    *(uint8_t*)0x7fff001fefed = t674;
    *(uint8_t*)0x7fff001fefec = t675;
    *(uint8_t*)0x7fff001fefeb = t676;
    *(uint8_t*)0x7fff001fefea = t677;
    *(uint8_t*)0x7fff001fefe9 = t678;
    *(uint64_t*)0x7fff001fefe8 = v16198;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v16208;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v16214;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t686;
    *(uint8_t*)0x7fff001fefd6 = t687;
    *(uint8_t*)0x7fff001fefd5 = t688;
    *(uint8_t*)0x7fff001fefd4 = t689;
    *(uint8_t*)0x7fff001fefd3 = t690;
    *(uint8_t*)0x7fff001fefd2 = t691;
    *(uint8_t*)0x7fff001fefd1 = t692;
    *(uint64_t*)0x7fff001fefd0 = v16172;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t693;
    *(uint8_t*)0x7fff001fefce = t694;
    *(uint8_t*)0x7fff001fefcd = t695;
    *(uint8_t*)0x7fff001fefcc = t696;
    *(uint8_t*)0x7fff001fefcb = t697;
    *(uint8_t*)0x7fff001fefca = t698;
    *(uint8_t*)0x7fff001fefc9 = t699;
    *(uint64_t*)0x7fff001fefc8 = v16206;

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
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;
```
