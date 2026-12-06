# Devirtualized pseudocode — chain driver_140414441

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140414441` |
| seed | `0xeb3f0ef107bfbd36` |
| insns_emulated | `3533` |
| expected_insns | `1226` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14044125e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3138 |
| raw mem_writes | 3172 |
| stmts after lifting | 6310 |
| constant-only writes before fold | 3980 |
| constant-only writes after fold  | 3980 |
| byte-stores coalesced | 322 |
| stmts killed by DCE | 2829 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff1f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5295 * v3788)
    t2 = (v5297 - v5256)
    t3 = (v5301 + v5309)
    t4 = (v5276 - v5321)
    t5 = (v5023 + v5336)
    t6 = (v6709 * v6711)
    t7 = (v6711 - v6731)
    t8 = -(v6781)
    t9 = (v6981 - v6979)
   t10 = (v7015 - v6979)
   t11 = (v7017 - v7011)
   t12 = (v6983 - v7011)
   t13 = (v7011 + v6979)
   t14 = (v7291 | v7293)
   t15 = (v4505 + v7293)
   t16 = (v7304 - v7295)
   t17 = (v7324 & v7322)
   t18 = (v7333 & v7322)
   t19 = (v7342 >> 0x22)
   t20 = zext<?>(v7362)
   t21 = zext<?>(v7378)
   t22 = (v7322 & v7306)
   t23 = zext<?>(v7402)
   t24 = (v7403 << 0x22)
   t25 = (v7411 | v7387)
   t26 = (v7425 - v7418)
   t27 = (v7439 & v7441)
   t28 = (v7302 & v7441)
   t29 = (v7293 >> 0x2a)
   t30 = zext<?>(v7473)
   t31 = zext<?>(v7489)
   t32 = (v7306 & v7441)
   t33 = zext<?>(v7513)
   t34 = (v7514 << 0x2a)
   t35 = (v7535 | v7498)
   t36 = (v7542 - v7418)
   t37 = (v7435 + v7418)
   t38 = (v7549 - v7435)
   t39 = (v8068 + v8091)
   t40 = (v8091 & 0xffffffffffffff00)
   t41 = (v8104 | v8102)
   t42 = (v8113 * v8106)
   t43 = (v8115 + v8068)
   t44 = (v8135 + v3788)
   t45 = (v8137 + v8171)
   t46 = (v8306 + v8171)
   t47 = (v8334 + v8171)
   t48 = (v8363 + v8171)
   t49 = (v8415 + v8171)
   t50 = (v8786 - v8779)
   t51 = (v8788 + v8796)
   t52 = -(v8808)
   t53 = (v8814 - v8779)
   t54 = (v8822 + v8796)
   t55 = (v8798 - v8808)
   t56 = (v8808 + v8779)
   t57 = (v8878 + v8870)
   t58 = (v11861 ^ v11857)
   t59 = (v11863 * v11857)
   t60 = (v11874 >> 0x3c)
   t61 = (v11883 >> 0x20)
   t62 = (v11885 >> (zext<64>(extract<7:0>(v11876)) & 0x3f))
   t63 = (v11892 ^ v11870)
   t64 = (v11907 * v11857)
   t65 = (v11920 ^ v11918)
   t66 = (v11922 * v11918)
   t67 = (v11933 >> 0x3c)
   t68 = (v11942 >> 0x20)
   t69 = (v11944 >> (zext<64>(extract<7:0>(v11935)) & 0x3f))
   t70 = (v11951 ^ v11929)
   t71 = (v11958 * v11918)
   t72 = (v11914 ^ v11965)
   t73 = (v11976 ^ v11969)
   t74 = (v11987 ^ v11985)
   t75 = (v11991 * v11985)
   t76 = (v12002 >> 0x3c)
   t77 = (v12011 >> 0x20)
   t78 = (v12013 >> (zext<64>(extract<7:0>(v12004)) & 0x3f))
   t79 = (v12020 ^ v11998)
   t80 = (v12027 * v11985)
   t81 = (v12034 ^ v11965)
   t82 = (v12045 ^ v12038)
   t83 = (v12047 | v11978)
   t84 = concat(0x0, ((v12126 == 1) ? 0x1 : 0x0))
   t85 = (v12132 ^ v12130)
   t86 = (v12134 * v12130)
   t87 = (v12145 >> 0x3c)
   t88 = (v12154 >> 0x20)
   t89 = (v12156 >> (zext<64>(extract<7:0>(v12147)) & 0x3f))
   t90 = (v12163 ^ v12141)
   t91 = (v12170 * v12130)
   t92 = (v12177 ^ v11965)
   t93 = concat(0x0, ((v12203 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v12207)
   t95 = (v12268 ^ v12264)
   t96 = (v12270 * v12264)
   t97 = (v12281 >> 0x3c)
   t98 = (v12290 >> 0x20)
   t99 = (v12292 >> (zext<64>(extract<7:0>(v12283)) & 0x3f))
  t100 = (v12299 ^ v12277)
  t101 = (v12316 * v12264)
  t102 = (v12329 ^ v12327)
  t103 = (v12331 * v12327)
  t104 = (v12342 >> 0x3c)
  t105 = (v12351 >> 0x20)
  t106 = (v12353 >> (zext<64>(extract<7:0>(v12344)) & 0x3f))
  t107 = (v12360 ^ v12338)
  t108 = (v12367 * v12327)
  t109 = (v12323 ^ v12374)
  t110 = (v12385 ^ v12378)
  t111 = (v12396 ^ v12394)
  t112 = (v12398 * v12394)
  t113 = (v12409 >> 0x3c)
  t114 = (v12418 >> 0x20)
  t115 = (v12420 >> (zext<64>(extract<7:0>(v12411)) & 0x3f))
  t116 = (v12427 ^ v12405)
  t117 = (v12434 * v12394)
  t118 = (v12441 ^ v12374)
  t119 = (v12454 ^ v12452)
  t120 = (v12456 * v12452)
  t121 = (v12467 >> 0x3c)
  t122 = (v12476 >> 0x20)
  t123 = (v12478 >> (zext<64>(extract<7:0>(v12469)) & 0x3f))
  t124 = (v12492 ^ v12445)
  t125 = (v12494 | v12387)
  t126 = (v12485 ^ v12463)
  t127 = (v12508 * v12452)
  t128 = (v12515 ^ v12374)
  t129 = (v12526 ^ v12519)
  t130 = (v12528 | v12501)
  t131 = concat(0x0, ((v12579 == 1) ? 0x1 : 0x0))
  t132 = (v12593 ^ v12591)
  t133 = (v12595 * v12591)
  t134 = (v12606 >> 0x3c)
  t135 = (v12615 >> 0x20)
  t136 = (v12617 >> (zext<64>(extract<7:0>(v12608)) & 0x3f))
  t137 = (v12624 ^ v12602)
  t138 = (v12638 * v12591)
  t139 = (v12645 ^ v12374)
  t140 = (v12649 - v11899)
  t141 = (v12701 + v12693)
  t142 = (v12817 * v12819)
  t143 = (v12880 - v12861)
  t144 = (v12882 + v12871)
  t145 = (v12898 * v12819)
  t146 = (v12819 - v12861)
  t147 = (v12900 - v12861)
  t148 = (v12956 + v12948)
  t149 = (v13029 - v13027)
  t150 = (v13095 + v13027)
  t151 = concat(extract<63:8>(v13027), 0x0)
  t152 = zext<?>(v13268)
  t153 = zext<?>(v13276)
  t154 = zext<?>(v13313)
  t155 = zext<?>(v13316)
  t156 = zext<?>(v13324)
  t157 = (v13266 >> 0x1b)
  t158 = zext<?>(v13346)
  t159 = zext<?>(v13349)
  t160 = zext<?>(v13366)
  t161 = zext<?>(v13369)
  t162 = concat(0x0, (((~(v13403) & ~(v13407)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v13438)
  t164 = zext<?>(v13454)
  t165 = zext<?>(v13463)
  t166 = (v13455 << 0x1b)
  t167 = (v13492 >> 0x36)
  t168 = zext<?>(v13503)
  t169 = concat(0x0, (((~(v13575) & ~(v13579)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v13661)
  t171 = zext<?>(v13670)
  t172 = concat(0x0, ((v13691 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v13695)
  t174 = zext<?>(v13703)
  t175 = zext<?>(v13711)
  t176 = zext<?>(v13720)
  t177 = zext<?>(v13737)
  t178 = (v13746 & v13478)
  t179 = (v13738 << 0x36)
  t180 = (v13748 | v13755)
  t181 = (v13778 * v13780)
  t182 = (v13780 - v13762)
  t183 = (v13782 - v13762)
  t184 = (v13798 - v13794)
  t185 = (v13786 - v13794)
  t186 = (v13794 + v13762)
  t187 = -(v13762)
  t188 = (v13984 + v13762)
  t189 = (v13998 - v13990)
  t190 = (v14053 - v13990)
  t191 = (v14076 + v14068)
  t192 = (v14097 * v9439)
  t193 = (v14729 - v14117)
  t194 = (v14743 - v14117)
  t195 = (v12649 - v14191)
  t196 = (v14814 + v14812)
  t197 = zext<?>(v15214)
  t198 = zext<?>(v15275)
  t199 = zext<?>(v15426)
  t200 = zext<?>(v15487)
  t201 = zext<?>(v15818)
  t202 = zext<?>(v15909)
  t203 = (v16277 ^ v16275)
  t204 = (v16279 * v16275)
  t205 = (v16290 >> 0x3c)
  t206 = (v16299 >> 0x20)
  t207 = (v16301 >> (zext<64>(extract<7:0>(v16292)) & 0x3f))
  t208 = (v16317 ^ v16315)
  t209 = (v16321 * v16315)
  t210 = (v16332 >> 0x3c)
  t211 = (v16341 >> 0x20)
  t212 = (v16343 >> (zext<64>(extract<7:0>(v16334)) & 0x3f))
  t213 = (v16308 ^ v16286)
  t214 = (v16357 * v16275)
  t215 = (v16350 ^ v16328)
  t216 = (v16368 * v16315)
  t217 = (v16364 ^ v16375)
  t218 = (v16386 ^ v16379)
  t219 = (v16397 ^ v16395)
  t220 = (v16410 * v16395)
  t221 = (v16421 >> 0x3c)
  t222 = (v16430 >> 0x20)
  t223 = (v16432 >> (zext<64>(extract<7:0>(v16423)) & 0x3f))
  t224 = (v16439 ^ v16417)
  t225 = (v16446 * v16395)
  t226 = (v16453 ^ v16375)
  t227 = (v16477 ^ v16457)
  t228 = (v16479 | v16388)
  t229 = concat(extract<63:8>(v16375), ((v16513 == 1) ? 0x1 : 0x0))
  t230 = (v16519 ^ v16517)
  t231 = (v16521 * v16517)
  t232 = (v16532 >> 0x3c)
  t233 = (v16541 >> 0x20)
  t234 = (v16543 >> (zext<64>(extract<7:0>(v16534)) & 0x3f))
  t235 = (v16550 ^ v16528)
  t236 = (v16557 * v16517)
  t237 = concat(extract<63:8>(v16375), 0x0)
  t238 = (v16564 ^ v16464)
  t239 = concat(0x0, ((v16590 == 1) ? 0x1 : 0x0))
  t240 = (v18917 ^ v18913)
  t241 = (v18919 * v18913)
  t242 = (v18930 >> 0x3c)
  t243 = (v18939 >> 0x20)
  t244 = (v18941 >> (zext<64>(extract<7:0>(v18932)) & 0x3f))
  t245 = (v18948 ^ v18926)
  t246 = (v18964 ^ v18962)
  t247 = (v18966 * v18962)
  t248 = (v18977 >> 0x3c)
  t249 = (v18986 >> 0x20)
  t250 = (v18988 >> (zext<64>(extract<7:0>(v18979)) & 0x3f))
  t251 = (v18955 * v18913)
  t252 = (v18995 ^ v18973)
  t253 = (v19006 * v18962)
  t254 = (v19013 ^ v19002)
  t255 = (v19026 ^ v19024)
  t256 = (v19028 * v19024)
  t257 = (v19039 >> 0x3c)
  t258 = (v19048 >> 0x20)
  t259 = (v19050 >> (zext<64>(extract<7:0>(v19041)) & 0x3f))
  t260 = (v19064 + v19017)
  t261 = (v19057 ^ v19035)
  t262 = (v19074 * v19024)
  t263 = (v19081 ^ v19002)
  t264 = (v19092 ^ v19085)
  t265 = (v19103 ^ v19101)
  t266 = (v19105 * v19101)
  t267 = (v19116 >> 0x3c)
  t268 = (v19125 >> 0x20)
  t269 = (v19127 >> (zext<64>(extract<7:0>(v19118)) & 0x3f))
  t270 = (v19134 ^ v19112)
  t271 = (v19141 * v19101)
  t272 = (v19148 ^ v19002)
  t273 = (v19159 ^ v19152)
  t274 = (v19161 | v19094)
  t275 = concat(0x0, ((v19202 == 1) ? 0x1 : 0x0))
  t276 = (v19208 ^ v19206)
  t277 = (v19210 * v19206)
  t278 = (v19221 >> 0x3c)
  t279 = (v19230 >> 0x20)
  t280 = (v19232 >> (zext<64>(extract<7:0>(v19223)) & 0x3f))
  t281 = (v19239 ^ v19217)
  t282 = (v19246 * v19206)
  t283 = (v19253 ^ v19002)
  t284 = concat(0x0, ((v19279 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v19283)
  t286 = (v19284 * v19066)
  t287 = (v19506 - v19291)
  t288 = (v19749 - v19741)
  t289 = (v19759 + v19751)
  t290 = (v19777 ^ v19773)
  t291 = (v19779 * v19773)
  t292 = (v19790 >> 0x3c)
  t293 = (v19799 >> 0x20)
  t294 = (v19801 >> (zext<64>(extract<7:0>(v19792)) & 0x3f))
  t295 = (v19808 ^ v19786)
  t296 = (v19823 * v19773)
  t297 = (v19836 ^ v19834)
  t298 = (v19838 * v19834)
  t299 = (v19849 >> 0x3c)
  t300 = (v19858 >> 0x20)
  t301 = (v19860 >> (zext<64>(extract<7:0>(v19851)) & 0x3f))
  t302 = (v19867 ^ v19845)
  t303 = (v19874 * v19834)
  t304 = (v19881 ^ v19830)
  t305 = (v19892 ^ v19885)
  t306 = (v19901 ^ v19903)
  t307 = (v19905 * v19903)
  t308 = (v19916 >> 0x3c)
  t309 = (v19925 >> 0x20)
  t310 = (v19927 >> (zext<64>(extract<7:0>(v19918)) & 0x3f))
  t311 = (v19934 ^ v19912)
  t312 = (v19941 * v19903)
  t313 = (v19948 ^ v19830)
  t314 = (v19959 ^ v19952)
  t315 = (v19981 - v19815)
  t316 = (v19961 | v19894)
  t317 = concat(extract<63:8>(v19894), ((v20002 == 1) ? 0x1 : 0x0))
  t318 = (v20008 ^ v20006)
  t319 = (v20010 * v20006)
  t320 = (v20021 >> 0x3c)
  t321 = (v20030 >> 0x20)
  t322 = (v20032 >> (zext<64>(extract<7:0>(v20023)) & 0x3f))
  t323 = concat(extract<63:8>(v19894), 0x0)
  t324 = (v20039 ^ v20017)
  t325 = (v20053 * v20006)
  t326 = (v20060 ^ v19830)
  t327 = concat(0x0, ((v20079 == 1) ? 0x1 : 0x0))
  t328 = (v20115 ^ v20113)
  t329 = (v20117 * v20113)
  t330 = (v20128 >> 0x3c)
  t331 = (v20137 >> 0x20)
  t332 = (v20139 >> (zext<64>(extract<7:0>(v20130)) & 0x3f))
  t333 = (v20146 ^ v20124)
  t334 = (v20153 * v20113)
  t335 = (v20160 ^ v19830)
  t336 = (v20171 - v19815)
  t337 = (v20189 + v20181)
  t338 = (v20201 ^ v20199)
  t339 = (v20203 * v20199)
  t340 = (v20214 >> 0x3c)
  t341 = (v20223 >> 0x20)
  t342 = (v20225 >> (zext<64>(extract<7:0>(v20216)) & 0x3f))
  t343 = (v20232 ^ v20210)
  t344 = (v20239 * v20199)
  t345 = (v20246 ^ v16375)
  t346 = (v20282 - v19815)
  t347 = (v20319 - v20274)
  t348 = (v20354 + v20346)
  t349 = (v20274 + v16781)
  t350 = (v20380 + v20372)
  t351 = -(v20415)
  t352 = (v20453 * v20415)
  t353 = concat(extract<63:8>(v20923), 0x1)
  t354 = (v21050 + v21042)
  t355 = (v21106 + v21098)
  t356 = (v21327 + v20396)
  t357 = extract<63:56>(v2048)
  t358 = extract<55:48>(v2048)
  t359 = extract<47:40>(v2048)
  t360 = extract<39:32>(v2048)
  t361 = extract<31:24>(v2048)
  t362 = extract<23:16>(v2048)
  t363 = extract<15:8>(v2048)
  t364 = extract<63:56>(v2050)
  t365 = extract<55:48>(v2050)
  t366 = extract<47:40>(v2050)
  t367 = extract<39:32>(v2050)
  t368 = extract<31:24>(v2050)
  t369 = extract<23:16>(v2050)
  t370 = extract<15:8>(v2050)
  t371 = extract<63:56>(v2054)
  t372 = extract<55:48>(v2054)
  t373 = extract<47:40>(v2054)
  t374 = extract<39:32>(v2054)
  t375 = extract<31:24>(v2054)
  t376 = extract<23:16>(v2054)
  t377 = extract<15:8>(v2054)
  t378 = extract<63:56>(v2058)
  t379 = extract<55:48>(v2058)
  t380 = extract<47:40>(v2058)
  t381 = extract<39:32>(v2058)
  t382 = extract<31:24>(v2058)
  t383 = extract<23:16>(v2058)
  t384 = extract<15:8>(v2058)
  t385 = extract<63:56>(v2056)
  t386 = extract<55:48>(v2056)
  t387 = extract<47:40>(v2056)
  t388 = extract<39:32>(v2056)
  t389 = extract<31:24>(v2056)
  t390 = extract<23:16>(v2056)
  t391 = extract<15:8>(v2056)
  t392 = extract<63:56>(v2051)
  t393 = extract<55:48>(v2051)
  t394 = extract<47:40>(v2051)
  t395 = extract<39:32>(v2051)
  t396 = extract<31:24>(v2051)
  t397 = extract<23:16>(v2051)
  t398 = extract<15:8>(v2051)
  t399 = extract<63:56>(v2053)
  t400 = extract<55:48>(v2053)
  t401 = extract<47:40>(v2053)
  t402 = extract<39:32>(v2053)
  t403 = extract<31:24>(v2053)
  t404 = extract<23:16>(v2053)
  t405 = extract<15:8>(v2053)
  t406 = extract<63:56>(v2055)
  t407 = extract<55:48>(v2055)
  t408 = extract<47:40>(v2055)
  t409 = extract<39:32>(v2055)
  t410 = extract<31:24>(v2055)
  t411 = extract<23:16>(v2055)
  t412 = extract<15:8>(v2055)
  t413 = extract<63:56>(v2057)
  t414 = extract<55:48>(v2057)
  t415 = extract<47:40>(v2057)
  t416 = extract<39:32>(v2057)
  t417 = extract<31:24>(v2057)
  t418 = extract<23:16>(v2057)
  t419 = extract<15:8>(v2057)
  t420 = extract<63:56>(v2403)
  t421 = extract<55:48>(v2403)
  t422 = extract<47:40>(v2403)
  t423 = extract<39:32>(v2403)
  t424 = extract<31:24>(v2403)
  t425 = extract<23:16>(v2403)
  t426 = extract<15:8>(v2403)
  t427 = extract<63:56>(v2059)
  t428 = extract<55:48>(v2059)
  t429 = extract<47:40>(v2059)
  t430 = extract<39:32>(v2059)
  t431 = extract<31:24>(v2059)
  t432 = extract<23:16>(v2059)
  t433 = extract<15:8>(v2059)
  t434 = extract<63:56>(v2049)
  t435 = extract<55:48>(v2049)
  t436 = extract<47:40>(v2049)
  t437 = extract<39:32>(v2049)
  t438 = extract<31:24>(v2049)
  t439 = extract<23:16>(v2049)
  t440 = extract<15:8>(v2049)
  t441 = extract<63:56>(v3645)
  t442 = extract<55:48>(v3645)
  t443 = extract<47:40>(v3645)
  t444 = extract<39:32>(v3645)
  t445 = extract<31:24>(v3645)
  t446 = extract<23:16>(v3645)
  t447 = extract<15:8>(v3645)
  t448 = extract<63:56>(v3658)
  t449 = extract<55:48>(v3658)
  t450 = extract<47:40>(v3658)
  t451 = extract<39:32>(v3658)
  t452 = extract<31:24>(v3658)
  t453 = extract<23:16>(v3658)
  t454 = extract<15:8>(v3658)
  t455 = extract<63:56>(v3684)
  t456 = extract<55:48>(v3684)
  t457 = extract<47:40>(v3684)
  t458 = extract<39:32>(v3684)
  t459 = extract<31:24>(v3684)
  t460 = extract<23:16>(v3684)
  t461 = extract<15:8>(v3684)
  t462 = extract<63:56>(v3710)
  t463 = extract<55:48>(v3710)
  t464 = extract<47:40>(v3710)
  t465 = extract<39:32>(v3710)
  t466 = extract<31:24>(v3710)
  t467 = extract<23:16>(v3710)
  t468 = extract<15:8>(v3710)
  t469 = extract<63:56>(v3723)
  t470 = extract<55:48>(v3723)
  t471 = extract<47:40>(v3723)
  t472 = extract<39:32>(v3723)
  t473 = extract<31:24>(v3723)
  t474 = extract<23:16>(v3723)
  t475 = extract<15:8>(v3723)
  t476 = extract<63:56>(v3736)
  t477 = extract<55:48>(v3736)
  t478 = extract<47:40>(v3736)
  t479 = extract<39:32>(v3736)
  t480 = extract<31:24>(v3736)
  t481 = extract<23:16>(v3736)
  t482 = extract<15:8>(v3736)
  t483 = extract<63:56>(v3749)
  t484 = extract<55:48>(v3749)
  t485 = extract<47:40>(v3749)
  t486 = extract<39:32>(v3749)
  t487 = extract<31:24>(v3749)
  t488 = extract<23:16>(v3749)
  t489 = extract<15:8>(v3749)
  t490 = extract<63:56>(v3762)
  t491 = extract<55:48>(v3762)
  t492 = extract<47:40>(v3762)
  t493 = extract<39:32>(v3762)
  t494 = extract<31:24>(v3762)
  t495 = extract<23:16>(v3762)
  t496 = extract<15:8>(v3762)
  t497 = extract<63:56>(v3775)
  t498 = extract<55:48>(v3775)
  t499 = extract<47:40>(v3775)
  t500 = extract<39:32>(v3775)
  t501 = extract<31:24>(v3775)
  t502 = extract<23:16>(v3775)
  t503 = extract<15:8>(v3775)
  t504 = extract<63:56>(v3788)
  t505 = extract<55:48>(v3788)
  t506 = extract<47:40>(v3788)
  t507 = extract<39:32>(v3788)
  t508 = extract<31:24>(v3788)
  t509 = extract<23:16>(v3788)
  t510 = extract<15:8>(v3788)
  t511 = extract<63:56>(v5321)
  t512 = extract<55:48>(v5321)
  t513 = extract<47:40>(v5321)
  t514 = extract<39:32>(v5321)
  t515 = extract<31:24>(v5321)
  t516 = extract<23:16>(v5321)
  t517 = extract<15:8>(v5321)
  t518 = extract<63:56>(v5336)
  t519 = extract<55:48>(v5336)
  t520 = extract<47:40>(v5336)
  t521 = extract<39:32>(v5336)
  t522 = extract<31:24>(v5336)
  t523 = extract<23:16>(v5336)
  t524 = extract<15:8>(v5336)
  t525 = extract<63:56>(v5355)
  t526 = extract<55:48>(v5355)
  t527 = extract<47:40>(v5355)
  t528 = extract<39:32>(v5355)
  t529 = extract<31:24>(v5355)
  t530 = extract<23:16>(v5355)
  t531 = extract<15:8>(v5355)
  t532 = extract<63:56>(v6945)
  t533 = extract<55:48>(v6945)
  t534 = extract<47:40>(v6945)
  t535 = extract<39:32>(v6945)
  t536 = extract<31:24>(v6945)
  t537 = extract<23:16>(v6945)
  t538 = extract<15:8>(v6945)
  t539 = extract<63:56>(v7139)
  t540 = extract<55:48>(v7139)
  t541 = extract<47:40>(v7139)
  t542 = extract<39:32>(v7139)
  t543 = extract<31:24>(v7139)
  t544 = extract<23:16>(v7139)
  t545 = extract<15:8>(v7139)
  t546 = extract<31:0>(v7344)
  t547 = (v7335 - v7326)
  t548 = (extract<31:0>(v7344) + zext<?>(v7372))
  t549 = (v7335 - v7387)
  t550 = (v7378 - (v7362 + zext<?>(v7396)))
  t551 = extract<31:0>(v7457)
  t552 = (v7450 - v7443)
  t553 = (extract<31:0>(v7457) + zext<?>(v7483))
  t554 = (v7450 - v7498)
  t555 = (v7489 - (v7473 + zext<?>(v7507)))
  t556 = extract<63:56>(v7314)
  t557 = extract<55:48>(v7314)
  t558 = extract<47:40>(v7314)
  t559 = extract<39:32>(v7314)
  t560 = extract<31:24>(v7314)
  t561 = extract<23:16>(v7314)
  t562 = extract<15:8>(v7314)
  t563 = extract<63:56>(v7605)
  t564 = extract<55:48>(v7605)
  t565 = extract<47:40>(v7605)
  t566 = extract<39:32>(v7605)
  t567 = extract<31:24>(v7605)
  t568 = extract<23:16>(v7605)
  t569 = extract<15:8>(v7605)
  t570 = extract<63:56>(v8371)
  t571 = extract<55:48>(v8371)
  t572 = extract<47:40>(v8371)
  t573 = extract<39:32>(v8371)
  t574 = extract<31:24>(v8371)
  t575 = extract<23:16>(v8371)
  t576 = extract<15:8>(v8371)
  t577 = extract<63:56>(v7983)
  t578 = extract<55:48>(v7983)
  t579 = extract<47:40>(v7983)
  t580 = extract<39:32>(v7983)
  t581 = extract<31:24>(v7983)
  t582 = extract<23:16>(v7983)
  t583 = extract<15:8>(v7983)
  t584 = extract<63:56>(v8888)
  t585 = extract<55:48>(v8888)
  t586 = extract<47:40>(v8888)
  t587 = extract<39:32>(v8888)
  t588 = extract<31:24>(v8888)
  t589 = extract<23:16>(v8888)
  t590 = extract<15:8>(v8888)
  t591 = extract<63:56>(v8947)
  t592 = extract<55:48>(v8947)
  t593 = extract<47:40>(v8947)
  t594 = extract<39:32>(v8947)
  t595 = extract<31:24>(v8947)
  t596 = extract<23:16>(v8947)
  t597 = extract<15:8>(v8947)
  t598 = extract<63:56>(v9101)
  t599 = extract<55:48>(v9101)
  t600 = extract<47:40>(v9101)
  t601 = extract<39:32>(v9101)
  t602 = extract<31:24>(v9101)
  t603 = extract<23:16>(v9101)
  t604 = extract<15:8>(v9101)
  t605 = extract<63:56>(v9292)
  t606 = extract<55:48>(v9292)
  t607 = extract<47:40>(v9292)
  t608 = extract<39:32>(v9292)
  t609 = extract<31:24>(v9292)
  t610 = extract<23:16>(v9292)
  t611 = extract<15:8>(v9292)
  t612 = extract<63:56>(v9305)
  t613 = extract<55:48>(v9305)
  t614 = extract<47:40>(v9305)
  t615 = extract<39:32>(v9305)
  t616 = extract<31:24>(v9305)
  t617 = extract<23:16>(v9305)
  t618 = extract<15:8>(v9305)
  t619 = extract<63:56>(v9331)
  t620 = extract<55:48>(v9331)
  t621 = extract<47:40>(v9331)
  t622 = extract<39:32>(v9331)
  t623 = extract<31:24>(v9331)
  t624 = extract<23:16>(v9331)
  t625 = extract<15:8>(v9331)
  t626 = extract<63:56>(v9344)
  t627 = extract<55:48>(v9344)
  t628 = extract<47:40>(v9344)
  t629 = extract<39:32>(v9344)
  t630 = extract<31:24>(v9344)
  t631 = extract<23:16>(v9344)
  t632 = extract<15:8>(v9344)
  t633 = extract<63:56>(v9359)
  t634 = extract<55:48>(v9359)
  t635 = extract<47:40>(v9359)
  t636 = extract<39:32>(v9359)
  t637 = extract<31:24>(v9359)
  t638 = extract<23:16>(v9359)
  t639 = extract<15:8>(v9359)
  t640 = extract<63:56>(v9387)
  t641 = extract<55:48>(v9387)
  t642 = extract<47:40>(v9387)
  t643 = extract<39:32>(v9387)
  t644 = extract<31:24>(v9387)
  t645 = extract<23:16>(v9387)
  t646 = extract<15:8>(v9387)
  t647 = extract<63:56>(v9400)
  t648 = extract<55:48>(v9400)
  t649 = extract<47:40>(v9400)
  t650 = extract<39:32>(v9400)
  t651 = extract<31:24>(v9400)
  t652 = extract<23:16>(v9400)
  t653 = extract<15:8>(v9400)
  t654 = extract<63:56>(v9413)
  t655 = extract<55:48>(v9413)
  t656 = extract<47:40>(v9413)
  t657 = extract<39:32>(v9413)
  t658 = extract<31:24>(v9413)
  t659 = extract<23:16>(v9413)
  t660 = extract<15:8>(v9413)
  t661 = extract<63:56>(v9426)
  t662 = extract<55:48>(v9426)
  t663 = extract<47:40>(v9426)
  t664 = extract<39:32>(v9426)
  t665 = extract<31:24>(v9426)
  t666 = extract<23:16>(v9426)
  t667 = extract<15:8>(v9426)
  t668 = extract<63:56>(v9439)
  t669 = extract<55:48>(v9439)
  t670 = extract<47:40>(v9439)
  t671 = extract<39:32>(v9439)
  t672 = extract<31:24>(v9439)
  t673 = extract<23:16>(v9439)
  t674 = extract<15:8>(v9439)
  t675 = (v12181 - v12188)
  t676 = (extract<31:0>(v12205) & extract<31:0>(v12128))
  t677 = extract<63:56>(v12649)
  t678 = extract<55:48>(v12649)
  t679 = extract<47:40>(v12649)
  t680 = extract<39:32>(v12649)
  t681 = extract<31:24>(v12649)
  t682 = extract<23:16>(v12649)
  t683 = extract<15:8>(v12649)
  t684 = extract<63:56>(v13099)
  t685 = extract<55:48>(v13099)
  t686 = extract<47:40>(v13099)
  t687 = extract<39:32>(v13099)
  t688 = extract<31:24>(v13099)
  t689 = extract<23:16>(v13099)
  t690 = extract<15:8>(v13099)
  t691 = extract<31:0>(v13266)
  t692 = (v13313 & 0x7ffffff)
  t693 = (v13276 & 0x7ffffff)
  t694 = extract<31:0>(v13339)
  t695 = (v13346 & 0x7ffffff)
  t696 = -(v13324)
  t697 = (v13366 & 0x7ffffff)
  t698 = -(extract<31:0>(v13409))
  t699 = (0x7ffffff & v13454)
  t700 = extract<31:0>(v13494)
  t701 = (v13463 - v13438)
  t702 = extract<63:56>(v13006)
  t703 = extract<55:48>(v13006)
  t704 = extract<47:40>(v13006)
  t705 = extract<39:32>(v13006)
  t706 = extract<31:24>(v13006)
  t707 = extract<23:16>(v13006)
  t708 = extract<15:8>(v13006)
  t709 = extract<63:56>(v13607)
  t710 = extract<55:48>(v13607)
  t711 = extract<47:40>(v13607)
  t712 = extract<39:32>(v13607)
  t713 = extract<31:24>(v13607)
  t714 = extract<23:16>(v13607)
  t715 = extract<15:8>(v13607)
  t716 = (v13369 + extract<31:0>(v13409))
  t717 = -(v13661)
  t718 = (v13670 & 0x7ffffff)
  t719 = (extract<31:0>(v13693) & extract<31:0>(v13409))
  t720 = (v13695 | extract<31:0>(v13659))
  t721 = (v13703 + v13503)
  t722 = (v13720 - v13711)
  t723 = extract<63:56>(v13854)
  t724 = extract<55:48>(v13854)
  t725 = extract<47:40>(v13854)
  t726 = extract<39:32>(v13854)
  t727 = extract<31:24>(v13854)
  t728 = extract<23:16>(v13854)
  t729 = extract<15:8>(v13854)
  t730 = extract<63:56>(v14000)
  t731 = extract<55:48>(v14000)
  t732 = extract<47:40>(v14000)
  t733 = extract<39:32>(v14000)
  t734 = extract<31:24>(v14000)
  t735 = extract<23:16>(v14000)
  t736 = extract<15:8>(v14000)
  t737 = extract<63:56>(v13990)
  t738 = extract<55:48>(v13990)
  t739 = extract<47:40>(v13990)
  t740 = extract<39:32>(v13990)
  t741 = extract<31:24>(v13990)
  t742 = extract<23:16>(v13990)
  t743 = extract<15:8>(v13990)
  t744 = extract<63:56>(v14078)
  t745 = extract<55:48>(v14078)
  t746 = extract<47:40>(v14078)
  t747 = extract<39:32>(v14078)
  t748 = extract<31:24>(v14078)
  t749 = extract<23:16>(v14078)
  t750 = extract<15:8>(v14078)
  t751 = extract<63:56>((v12649 - v14191))
  t752 = extract<55:48>((v12649 - v14191))
  t753 = extract<47:40>((v12649 - v14191))
  t754 = extract<39:32>((v12649 - v14191))
  t755 = extract<31:24>((v12649 - v14191))
  t756 = extract<23:16>((v12649 - v14191))
  t757 = extract<15:8>((v12649 - v14191))
  t758 = extract<63:56>(v14579)
  t759 = extract<55:48>(v14579)
  t760 = extract<47:40>(v14579)
  t761 = extract<39:32>(v14579)
  t762 = extract<31:24>(v14579)
  t763 = extract<23:16>(v14579)
  t764 = extract<15:8>(v14579)
  t765 = extract<63:56>(v14710)
  t766 = extract<55:48>(v14710)
  t767 = extract<47:40>(v14710)
  t768 = extract<39:32>(v14710)
  t769 = extract<31:24>(v14710)
  t770 = extract<23:16>(v14710)
  t771 = extract<15:8>(v14710)
  t772 = extract<63:56>(v14773)
  t773 = extract<55:48>(v14773)
  t774 = extract<47:40>(v14773)
  t775 = extract<39:32>(v14773)
  t776 = extract<31:24>(v14773)
  t777 = extract<23:16>(v14773)
  t778 = extract<15:8>(v14773)
  t779 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v14782, v14783, v14784, v14785, v14786, v14787, v14788, v14789)
  t780 = concat(v14719, v14720, v14721, v14722, v14723, v14724, v14725, v14726, v14656, v14657, v14658, v14659, v14660, v14661, v14662, v14663)
  t781 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v14584, v14585, v14586, v14587, v14588, v14589, v14590, v14591)
  t782 = concat(v13863, v13864, v13865, v13866, v13867, v13868, v13869, v13870, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t783 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v13610, v13611, v13612, v13613, v13614, v13615, v13616, v13617)
  t784 = concat(v13597, v13598, v13599, v13600, v13601, v13602, v13603, v13604, v13586, v13587, v13588, v13589, v13590, v13591, v13592, v13593)
  t785 = extract<63:56>(v15124)
  t786 = extract<55:48>(v15124)
  t787 = extract<47:40>(v15124)
  t788 = extract<39:32>(v15124)
  t789 = extract<31:24>(v15124)
  t790 = extract<23:16>(v15124)
  t791 = extract<15:8>(v15124)
  t792 = extract<63:56>(v16319)
  t793 = extract<55:48>(v16319)
  t794 = extract<47:40>(v16319)
  t795 = extract<39:32>(v16319)
  t796 = extract<31:24>(v16319)
  t797 = extract<23:16>(v16319)
  t798 = extract<15:8>(v16319)
  t799 = extract<63:56>(v16375)
  t800 = extract<55:48>(v16375)
  t801 = extract<47:40>(v16375)
  t802 = extract<39:32>(v16375)
  t803 = extract<31:24>(v16375)
  t804 = extract<23:16>(v16375)
  t805 = extract<15:8>(v16375)
  t806 = (v16575 - v16582)
  t807 = extract<63:56>(v16710)
  t808 = extract<55:48>(v16710)
  t809 = extract<47:40>(v16710)
  t810 = extract<39:32>(v16710)
  t811 = extract<31:24>(v16710)
  t812 = extract<23:16>(v16710)
  t813 = extract<15:8>(v16710)
  t814 = extract<63:56>(v16741)
  t815 = extract<55:48>(v16741)
  t816 = extract<47:40>(v16741)
  t817 = extract<39:32>(v16741)
  t818 = extract<31:24>(v16741)
  t819 = extract<23:16>(v16741)
  t820 = extract<15:8>(v16741)
  t821 = extract<63:56>(v16794)
  t822 = extract<55:48>(v16794)
  t823 = extract<47:40>(v16794)
  t824 = extract<39:32>(v16794)
  t825 = extract<31:24>(v16794)
  t826 = extract<23:16>(v16794)
  t827 = extract<15:8>(v16794)
  t828 = extract<63:56>(v16835)
  t829 = extract<55:48>(v16835)
  t830 = extract<47:40>(v16835)
  t831 = extract<39:32>(v16835)
  t832 = extract<31:24>(v16835)
  t833 = extract<23:16>(v16835)
  t834 = extract<15:8>(v16835)
  t835 = (v19257 - v19264)
  t836 = (extract<31:0>(v19281) & extract<31:0>(v19204))
  t837 = (v20064 - v20071)
  t838 = extract<63:56>(v20396)
  t839 = extract<55:48>(v20396)
  t840 = extract<47:40>(v20396)
  t841 = extract<39:32>(v20396)
  t842 = extract<31:24>(v20396)
  t843 = extract<23:16>(v20396)
  t844 = extract<15:8>(v20396)
  t845 = extract<63:56>(v20875)
  t846 = extract<55:48>(v20875)
  t847 = extract<47:40>(v20875)
  t848 = extract<39:32>(v20875)
  t849 = extract<31:24>(v20875)
  t850 = extract<23:16>(v20875)
  t851 = extract<15:8>(v20875)
  t852 = extract<63:56>(v20499)
  t853 = extract<55:48>(v20499)
  t854 = extract<47:40>(v20499)
  t855 = extract<39:32>(v20499)
  t856 = extract<31:24>(v20499)
  t857 = extract<23:16>(v20499)
  t858 = extract<15:8>(v20499)
  t859 = extract<63:56>(v20923)
  t860 = extract<55:48>(v20923)
  t861 = extract<47:40>(v20923)
  t862 = extract<39:32>(v20923)
  t863 = extract<31:24>(v20923)
  t864 = extract<23:16>(v20923)
  t865 = extract<15:8>(v20923)
  t866 = extract<63:56>(v21013)
  t867 = extract<55:48>(v21013)
  t868 = extract<47:40>(v21013)
  t869 = extract<39:32>(v21013)
  t870 = extract<31:24>(v21013)
  t871 = extract<23:16>(v21013)
  t872 = extract<15:8>(v21013)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14119bdf3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141123e87: mov rbp, rsp
    rbp = v2770;

    // 0x141123e91: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141123e99: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141123ea1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141123ec0: mov r15, rax
    r15 = v2809;

    // 0x141123edb: mov r10, rsi
    r10 = v2794;

    // 0x141123ede: xor r10, r8
    r10 = v2832;

    // 0x141123ee5: mov rcx, r10
    rcx = v2843;

    // 0x141123eec: mov r9, r10
    r9 = v2843;

    // 0x141123f0a: mov rbx, rsi
    rbx = v2794;

    // 0x141123f0d: xor rbx, r10
    rbx = v2891;

    // 0x141123f14: mov rcx, rbx
    rcx = v2902;

    // 0x141123f1b: mov rax, rbx
    rax = v2902;

    // 0x141123f46: mov rbx, rsi
    rbx = v2794;

    // 0x141123f49: xor rbx, r9
    rbx = v2958;

    // 0x141123f50: mov rcx, rbx
    rcx = v2969;

    // 0x141123f57: mov r14, rbx
    r14 = v2969;

    // 0x141123f7e: or rcx, r10
    rcx = v2951;

    // 0x141123f8e: mov r10, rsi
    r10 = v2794;

    // 0x141123f91: xor r10, r9
    r10 = v3052;

    // 0x141123f98: mov rcx, r10
    rcx = v3063;

    // 0x141123f9f: mov r14, r10
    r14 = v3063;

    // 0x141123fd2: imul rcx, rax
    rcx = v3120;

    // 0x141124027: mov rbx, rsi
    rbx = v2794;

    // 0x14112402a: xor rbx, r10
    rbx = v3249;

    // 0x141124031: mov rcx, rbx
    rcx = v3260;

    // 0x141124038: mov r9, rbx
    r9 = v3260;

    // 0x141124042: add rdx, rdi
    rdx = v3237;

    // 0x141124056: mov r10, rsi
    r10 = v2794;

    // 0x141124059: xor r10, rdi
    r10 = v3308;

    // 0x141124060: mov rcx, r10
    rcx = v3319;

    // 0x141124067: mov r8, r10
    r8 = v3319;

    // 0x14112406e: shr r8, cl
    r8 = v3334;

    // 0x141124092: mov r9, rsi
    r9 = v2794;

    // 0x141124095: xor r9, rdi
    r9 = v3375;

    // 0x14112409c: mov rcx, r9
    rcx = v3386;

    // 0x1411240a3: mov r10, r9
    r10 = v3386;

    // 0x1411240e4: or rcx, r15
    rcx = v3368;

    // 0x1411240f5: mov r15, rsi
    r15 = v2794;

    // 0x1411240f8: xor r15, r9
    r15 = v3488;

    // 0x1411240ff: mov rcx, r15
    rcx = v3499;

    // 0x141124106: mov r11, r12
    r11 = v2673;

    // 0x141124109: mov r12, r15
    r12 = v3499;

    // 0x141124143: imul rdi, rax
    rdi = v3582;

    // 0x141124173: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x14112417d: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x141124188: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x14112419b: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x1411241a6: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x1411241b4: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x1411241c2: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x1411241d0: mov r9, qword ptr [r11 + 0x100]
    r9 = v2055;

    // 0x1411241de: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x1411241ec: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x1411241fa: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x141124208: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x141124237: imul rbx, rcx
    rbx = v3833;

    // 0x141124248: mov r10, rsi
    r10 = v2794;

    // 0x14112424b: xor r10, r9
    r10 = v3855;

    // 0x141124252: mov rcx, r10
    rcx = v3866;

    // 0x141124259: mov rdx, r10
    rdx = v3866;

    // 0x141124277: mov r10, rsi
    r10 = v2794;

    // 0x14112427a: xor r10, r9
    r10 = v3914;

    // 0x141124281: mov rcx, r10
    rcx = v3925;

    // 0x141124288: mov rax, r10
    rax = v3925;

    // 0x1411242b3: mov r10, rsi
    r10 = v2794;

    // 0x1411242b6: xor r10, rdx
    r10 = v3981;

    // 0x1411242bd: mov rcx, r10
    rcx = v3992;

    // 0x1411242c4: mov rbx, r10
    rbx = v3992;

    // 0x1411242ec: mov r10, rsi
    r10 = v2794;

    // 0x1411242f2: mov rdx, r8
    rdx = v3580;

    // 0x1411242f5: sub rdx, rsi
    rdx = v4069;

    // 0x1411242fa: or rcx, r9
    rcx = v3974;

    // 0x14112430a: mov r11, rsi
    r11 = v2794;

    // 0x14112430d: xor r11, r9
    r11 = v4095;

    // 0x141124314: mov rcx, r11
    rcx = v4106;

    // 0x14112431b: mov r15, r11
    r15 = v4106;

    // 0x14112435b: imul rdx, rax
    rdx = v4071;

    // 0x14112435f: mov r11, rax
    r11 = v4182;

    // 0x14112437c: mov rdi, rsi
    rdi = v2794;

    // 0x1411243a3: or rdi, r9
    rdi = v4248;

    // 0x1411243a6: mov rbx, r8
    rbx = v3580;

    // 0x1411243a9: mov rdx, r8
    rdx = v3580;

    // 0x1411243b2: imul rdx, r11
    rdx = v4296;

    // 0x1411243b6: mov rsi, r11
    rsi = v4193;

    // 0x1411243c4: mov r11, r12
    r11 = v3823;

    // 0x1411243d4: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3697;

    // 0x1411243de: mov rcx, rbx
    rcx = v4350;

    // 0x1411243f1: mov rcx, r12
    rcx = v4348;

    // 0x141124407: mov r15, qword ptr [rbp - 0x48]
    r15 = v3562;

    // 0x14112440b: imul r9, r15
    r9 = v4370;

    // 0x14112441f: mov r9, rbx
    r9 = v4350;

    // 0x141124432: imul r10, rsi
    r10 = v4441;

    // 0x14112443c: mov r8, qword ptr [rbp - 0x10]
    r8 = v3179;

    // 0x141124444: sub rdi, rdx
    rdi = v4461;

    // 0x141124454: add rdx, r11
    rdx = v4337;

    // 0x14112446c: mov rdi, rbx
    rdi = v4350;

    // 0x14112448f: imul r10, r15
    r10 = v4528;

    // 0x1411244b6: mov rax, rsi
    rax = v4316;

    // 0x1411244bd: imul rdx, rsi
    rdx = v4585;

    // 0x1411244c8: add r11, rdi
    r11 = v4337;

    // 0x1411244cb: sub r10, rdi
    r10 = v4618;

    // 0x1411244e8: mov r9, qword ptr [rbp - 0x70]
    r9 = v2809;

    // 0x1411244ec: mov rdi, r9
    rdi = v4665;

    // 0x14112450c: mov r10, r9
    r10 = v4665;

    // 0x14112451f: imul rsi, qword ptr [rbp - 0x40]
    rsi = v4679;

    // 0x141124527: imul rbx, r15
    rbx = v4708;

    // 0x14112455b: imul r10, rax
    r10 = v4777;

    // 0x141124569: sub rdi, rcx
    rdi = v4797;

    // 0x14112457d: add rsi, rcx
    rsi = v4827;

    // 0x141124584: add rsi, rax
    rsi = v4835;

    // 0x1411245c5: sub rax, rdi
    rax = v4904;

    // 0x1411245dc: add rcx, rdi
    rcx = v4930;

    // 0x1411245f7: add rax, r10
    rax = v4948;

    // 0x141124608: mov r10, qword ptr [rbp - 0x20]
    r10 = v2794;

    // 0x14112460c: xor r10, rdi
    r10 = v4983;

    // 0x141124613: mov rcx, r10
    rcx = v4994;

    // 0x14112461a: mov r9, r10
    r9 = v4994;

    // 0x141124641: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3671;

    // 0x141124645: mov r10, rdx
    r10 = v5056;

    // 0x14112464f: mov rcx, r10
    rcx = v5067;

    // 0x141124656: mov r8, r10
    r8 = v5067;

    // 0x14112466a: mov r15, rdx
    r15 = v5056;

    // 0x14112466d: mov r14, rdx
    r14 = v5056;

    // 0x141124677: mov rcx, r15
    rcx = v5109;

    // 0x14112467e: mov rdx, r15
    rdx = v5109;

    // 0x1411246b0: mov r8, r14
    r8 = v5100;

    // 0x1411246ba: mov rcx, r8
    rcx = v5187;

    // 0x1411246c1: mov rbx, r8
    rbx = v5187;

    // 0x1411246f7: mov rbx, rdi
    rbx = v5256;

    // 0x14112470e: imul r8, qword ptr [rbp - 0x78]
    r8 = t1;

    // 0x141124713: sub r8, rdi
    r8 = t2;

    // 0x141124720: add r8, rdi
    r8 = t3;

    // 0x141124723: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3126;

    // 0x141124727: imul r8, rdi
    r8 = v5311;

    // 0x141124732: sub rbx, r8
    rbx = t4;

    // 0x14112473c: add r11, rbx
    r11 = t5;

    // 0x141124750: imul r8, rdi
    r8 = v5376;

    // 0x141124766: mov r10, r14
    r10 = v5100;

    // 0x141124770: mov rcx, r10
    rcx = v5415;

    // 0x141124777: mov r15, r10
    r15 = v5415;

    // 0x1411247ab: mov rdi, rcx
    rdi = v5492;

    // 0x1411247b8: mov rsi, r14
    rsi = v5100;

    // 0x1411247c2: mov rcx, rsi
    rcx = v5507;

    // 0x1411247c9: mov r10, rsi
    r10 = v5507;

    // 0x1411247d3: mov rcx, rdi
    rcx = v5494;

    // 0x141124804: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x141124808: mov rdx, r9
    rdx = v5598;

    // 0x14112480b: xor rdx, rax
    rdx = v5596;

    // 0x141124812: mov rcx, rdx
    rcx = v5609;

    // 0x141124819: mov r10, rdx
    r10 = v5609;

    // 0x141124823: add rdi, r8
    rdi = v5384;

    // 0x141124837: mov rsi, r9
    rsi = v5598;

    // 0x14112483a: mov r14, r9
    r14 = v5598;

    // 0x14112483d: xor rsi, rax
    rsi = v5657;

    // 0x141124844: mov rcx, rsi
    rcx = v5670;

    // 0x14112484b: mov rdx, rsi
    rdx = v5670;

    // 0x14112485f: mov r11, qword ptr [rbp - 0x10]
    r11 = v3179;

    // 0x14112489b: mov r10, r9
    r10 = v5598;

    // 0x14112489e: xor r10, rax
    r10 = v5772;

    // 0x1411248a5: mov rcx, r10
    rcx = v5783;

    // 0x1411248ac: mov rbx, r10
    rbx = v5783;

    // 0x1411248df: mov rbx, r9
    rbx = v5598;

    // 0x1411248e2: xor rbx, r10
    rbx = v5856;

    // 0x1411248e9: mov rcx, rbx
    rcx = v5867;

    // 0x1411248f0: mov r15, rbx
    r15 = v5867;

    // 0x14112491d: mov r9, rcx
    r9 = v5935;

    // 0x141124931: mov rsi, r14
    rsi = v5661;

    // 0x141124934: xor rsi, rax
    rsi = v5955;

    // 0x14112493b: mov rcx, rsi
    rcx = v5966;

    // 0x141124942: mov r10, rsi
    r10 = v5966;

    // 0x14112495d: mov rax, r10
    rax = v6006;

    // 0x141124963: sub rax, r8
    rax = v6026;

    // 0x14112497d: mov rdx, r14
    rdx = v5661;

    // 0x141124980: xor rdx, rax
    rdx = v6052;

    // 0x141124987: mov rcx, rdx
    rcx = v6063;

    // 0x14112498e: mov r10, rdx
    r10 = v6063;

    // 0x141124998: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3562;

    // 0x1411249b9: mov rax, r10
    rax = v6123;

    // 0x1411249bf: sub rax, r8
    rax = v6147;

    // 0x1411249c2: sub rax, rsi
    rax = v6155;

    // 0x1411249da: lea rbx, [r10 + rdi]
    rbx = v5638;

    // 0x1411249de: add rbx, r14
    rbx = v6187;

    // 0x1411249eb: mov r13, r12
    r13 = v4505;

    // 0x1411249f5: mov rcx, r13
    rcx = v6208;

    // 0x1411249fc: mov rax, r13
    rax = v6208;

    // 0x141124a24: mov r13, r12
    r13 = v4505;

    // 0x141124a2e: mov rcx, r13
    rcx = v6269;

    // 0x141124a35: mov rbx, r13
    rbx = v6269;

    // 0x141124a60: mov r9, r12
    r9 = v4505;

    // 0x141124a6a: mov rcx, r9
    rcx = v6336;

    // 0x141124a71: mov rax, r9
    rax = v6336;

    // 0x141124a8f: mov r11, r12
    r11 = v4505;

    // 0x141124a99: mov rcx, r11
    rcx = v6394;

    // 0x141124aa0: mov r15, r11
    r15 = v6394;

    // 0x141124ad1: mov r11, qword ptr [rbp - 0x88]
    r11 = v3619;

    // 0x141124adb: mov r15, qword ptr [rbp - 0x80]
    r15 = v2796;

    // 0x141124b09: mov r13, qword ptr [rbp - 0x20]
    r13 = v2794;

    // 0x141124b0d: mov r9, r13
    r9 = v6523;

    // 0x141124b10: xor r9, rax
    r9 = v6521;

    // 0x141124b17: mov rcx, r9
    rcx = v6534;

    // 0x141124b1e: mov r11, r9
    r11 = v6534;

    // 0x141124b3d: mov rax, r11
    rax = v6574;

    // 0x141124b43: sub rax, r8
    rax = v6594;

    // 0x141124b46: sub rax, rsi
    rax = v6602;

    // 0x141124b49: sub rax, r14
    rax = v6610;

    // 0x141124b4c: sub rax, rdx
    rax = v6618;

    // 0x141124b63: add rdi, r10
    rdi = v6644;

    // 0x141124b66: add rdi, r14
    rdi = v6652;

    // 0x141124b69: add rdi, rdx
    rdi = v6660;

    // 0x141124b7d: add r14, rcx
    r14 = v6678;

    // 0x141124b91: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3645;

    // 0x141124b98: imul rax, r8
    rax = t6;

    // 0x141124b9c: sub rax, r13
    rax = v6713;

    // 0x141124b9f: mov r11, qword ptr [rbp - 0x40]
    r11 = v3126;

    // 0x141124ba3: imul rax, r11
    rax = v6717;

    // 0x141124ba7: add rax, r13
    rax = v6727;

    // 0x141124baa: sub r8, rax
    r8 = t7;

    // 0x141124bad: mov r10, qword ptr [rbp - 0x58]
    r10 = v5538;

    // 0x141124bb1: mov rsi, r10
    rsi = v6747;

    // 0x141124bc1: mov rdx, r12
    rdx = v4505;

    // 0x141124bc7: add rax, rsi
    rax = v6731;

    // 0x141124bca: sub rdx, rax
    rdx = t8;

    // 0x141124bcd: mov r9, qword ptr [rbp - 0x28]
    r9 = v5714;

    // 0x141124bd5: add rsi, rdx
    rsi = v6799;

    // 0x141124bd8: sub r8, rsi
    r8 = v6739;

    // 0x141124bdb: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5935;

    // 0x141124be2: or rsi, qword ptr [rbp - 0x48]
    rsi = v6094;

    // 0x141124bf7: mov rdi, r12
    rdi = v4505;

    // 0x141124bfd: sub rdi, rax
    rdi = t8;

    // 0x141124c00: sub rdi, rsi
    rdi = v6869;

    // 0x141124c03: sub rdi, rdx
    rdi = v6877;

    // 0x141124c06: add rdx, rax
    rdx = v6781;

    // 0x141124c09: mov rax, r8
    rax = v6811;

    // 0x141124c0c: sub rax, rsi
    rax = v6901;

    // 0x141124c0f: add rdx, rsi
    rdx = v6893;

    // 0x141124c12: mov r15, qword ptr [rbp - 0x38]
    r15 = v6479;

    // 0x141124c1a: sub rax, rdi
    rax = v6903;

    // 0x141124c1d: add rdx, rdi
    rdx = v6911;

    // 0x141124c24: add rdx, rax
    rdx = v6933;

    // 0x141124c27: mov rax, qword ptr [rbp - 0xb8]
    rax = v3512;

    // 0x141124c35: mov r14, rax
    r14 = v6953;

    // 0x141124c38: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3671;

    // 0x141124c3c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3658;

    // 0x141124c43: sub rdx, rdi
    rdx = t9;

    // 0x141124c46: mov rax, r11
    rax = v6725;

    // 0x141124c49: or rax, r10
    rax = v6991;

    // 0x141124c53: imul rax, rdx
    rax = v6983;

    // 0x141124c57: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3762;

    // 0x141124c5e: sub rsi, rdi
    rsi = t10;

    // 0x141124c61: sub rsi, rax
    rsi = t11;

    // 0x141124c64: sub rdx, rax
    rdx = t12;

    // 0x141124c67: add rax, rdi
    rax = t13;

    // 0x141124c6a: mov rcx, rsi
    rcx = v7025;

    // 0x141124c71: add rax, rcx
    rax = v7041;

    // 0x141124c74: sub rdx, rcx
    rdx = v7033;

    // 0x141124c77: sub rsi, rcx
    rsi = v7025;

    // 0x141124c7a: mov rcx, rdx
    rcx = v7063;

    // 0x141124c7d: mov r8, qword ptr [rbp - 0x10]
    r8 = v6821;

    // 0x141124c85: add rax, rcx
    rax = v7055;

    // 0x141124c88: sub rsi, rcx
    rsi = v7071;

    // 0x141124c8b: sub rdx, rcx
    rdx = v7063;

    // 0x141124c92: mov r9, r15
    r9 = v6919;

    // 0x141124c95: add rax, rsi
    rax = v7087;

    // 0x141124c98: mov rcx, rdx
    rcx = v7103;

    // 0x141124c9b: sub rcx, rsi
    rcx = v7125;

    // 0x141124ca2: add rcx, rax
    rcx = v7117;

    // 0x141124ca9: sub rdi, r13
    rdi = v6979;

    // 0x141124cac: mov rax, qword ptr [rbp - 0x80]
    rax = v2796;

    // 0x141124cc0: or rcx, r8
    rcx = v7188;

    // 0x141124cc3: mov r15, rcx
    r15 = v7195;

    // 0x141124cc6: or r15, r9
    r15 = v7202;

    // 0x141124cc9: mov rsi, rbx
    rsi = v6514;

    // 0x141124cd0: or rsi, r15
    rsi = v7204;

    // 0x141124cd3: imul rsi, rdi
    rsi = v7158;

    // 0x141124cd7: add rsi, r13
    rsi = v7231;

    // 0x141124ce1: mov rax, qword ptr [rbp - 0x108]
    rax = v3684;

    // 0x141124ce8: sub rax, r13
    rax = v7261;

    // 0x141124cf1: or rdx, rbx
    rdx = v7273;

    // 0x141124cf4: imul rdx, rax
    rdx = v7263;

    // 0x141124cf8: mov rdi, r12
    rdi = v4505;

    // 0x141124cfb: mov rax, qword ptr [rbp - 0x110]
    rax = v3775;

    // 0x141124d02: or rdi, rax
    rdi = t14;

    // 0x141124d05: lea r8, [r12 + rax]
    r8 = t15;

    // 0x141124d09: mov rsi, r8
    rsi = v7302;

    // 0x141124d0c: sub rsi, rdi
    rsi = t16;

    // 0x141124d0f: add rdx, r13
    rdx = v7287;

    // 0x141124d1c: mov r9, rax
    r9 = v7293;

    // 0x141124d1f: and r9, rdi
    r9 = t17;

    // 0x141124d22: mov r11, r8
    r11 = v7302;

    // 0x141124d25: and r11, rdi
    r11 = t18;

    // 0x141124d28: mov rbx, rax
    rbx = v7293;

    // 0x141124d2b: shr rbx, 0x22
    rbx = t19;

    // 0x141124d2f: mov r10, r12
    r10 = v4505;

    // 0x141124d39: or r14d, ebx
    r14 = t20;

    // 0x141124d3f: adc r10d, ebx
    r10 = t21;

    // 0x141124d42: and rdi, rsi
    rdi = t22;

    // 0x141124d48: sbb r10d, r14d
    r10 = t23;

    // 0x141124d4b: shl r10, 0x22
    r10 = t24;

    // 0x141124d4f: or r10, rdi
    r10 = t25;

    // 0x141124d52: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3710;

    // 0x141124d59: sub r9, r10
    r9 = t26;

    // 0x141124d5c: imul rcx, r9
    rcx = v7427;

    // 0x141124d60: mov rdi, rax
    rdi = v7293;

    // 0x141124d6d: and rdi, r11
    rdi = t27;

    // 0x141124d70: and r8, r11
    r8 = t28;

    // 0x141124d73: shr rax, 0x2a
    rax = t29;

    // 0x141124d7e: or ebx, eax
    rbx = t30;

    // 0x141124d83: adc r12d, eax
    r12 = t31;

    // 0x141124d86: and rsi, r11
    rsi = t32;

    // 0x141124d8c: sbb r12d, ebx
    r12 = t33;

    // 0x141124d8f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3512;

    // 0x141124d9a: shl r12, 0x2a
    r12 = t34;

    // 0x141124d9e: or r12, rsi
    r12 = t35;

    // 0x141124da1: sub r12, r10
    r12 = t36;

    // 0x141124da4: lea rdx, [rcx + r10]
    rdx = t37;

    // 0x141124da8: sub r12, rcx
    r12 = t38;

    // 0x141124dab: mov rsi, r9
    rsi = v7427;

    // 0x141124db1: mov r11, qword ptr [rbp - 0x38]
    r11 = v6479;

    // 0x141124db9: add rdx, r12
    rdx = v7557;

    // 0x141124dbc: sub rsi, r12
    rsi = v7569;

    // 0x141124dbf: mov r9, qword ptr [rbp - 0x50]
    r9 = v6514;

    // 0x141124dc7: add rsi, rdx
    rsi = v7583;

    // 0x141124dec: lea rsi, [rdx + r13]
    rsi = v7635;

    // 0x141124df0: imul rsi, r15
    rsi = v7643;

    // 0x141124e02: add rax, rdx
    rax = v7635;

    // 0x141124e1c: add rdx, rax
    rdx = v7689;

    // 0x141124e29: mov rdi, r13
    rdi = v6523;

    // 0x141124e2c: xor rdi, rsi
    rdi = v7701;

    // 0x141124e33: mov rcx, rdi
    rcx = v7712;

    // 0x141124e3a: mov rax, rdi
    rax = v7712;

    // 0x141124e52: mov rdx, r13
    rdx = v6523;

    // 0x141124e5f: xor rdx, rsi
    rdx = v7765;

    // 0x141124e66: mov rcx, rdx
    rcx = v7774;

    // 0x141124e6d: mov rdi, rdx
    rdi = v7774;

    // 0x141124eba: mov rdx, r13
    rdx = v6523;

    // 0x141124ec7: xor rdx, rax
    rdx = v7866;

    // 0x141124ece: mov rcx, rdx
    rcx = v7875;

    // 0x141124ed5: mov rsi, rdx
    rsi = v7875;

    // 0x141124ee4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3736;

    // 0x141124eeb: sub rcx, r13
    rcx = v7915;

    // 0x141124eee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6821;

    // 0x141124ef2: or rdx, r11
    rdx = v7577;

    // 0x141124ef9: mov r15, qword ptr [rbp - 0x58]
    r15 = v5538;

    // 0x141124efd: mov r12, r15
    r12 = v7945;

    // 0x141124f00: or r12, qword ptr [rbp - 0x28]
    r12 = v5714;

    // 0x141124f04: mov r8, qword ptr [rbp - 0x40]
    r8 = v3126;

    // 0x141124f08: or r12, r8
    r12 = v7956;

    // 0x141124f0b: or r12, rdx
    r12 = v7958;

    // 0x141124f0e: or r12, r9
    r12 = v7965;

    // 0x141124f11: imul r12, rcx
    r12 = v7917;

    // 0x141124f15: add r12, r13
    r12 = v7979;

    // 0x141124f18: mov rdx, r13
    rdx = v6523;

    // 0x141124f25: xor rdx, rsi
    rdx = v7993;

    // 0x141124f2c: mov rcx, rdx
    rcx = v8002;

    // 0x141124f33: mov rdi, rdx
    rdi = v8002;

    // 0x141124f4c: mov rdi, r8
    rdi = v7956;

    // 0x141124f4f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5276;

    // 0x141124f56: sub rdx, r10
    rdx = v8066;

    // 0x141124f61: mov rax, qword ptr [rbp - 0xb0]
    rax = v3723;

    // 0x141124f68: lea rbx, [rdx + rax]
    rbx = t39;

    // 0x141124f6c: and rax, 0xffffffffffffff00
    rax = t40;

    // 0x141124f72: mov rcx, rax
    rcx = v8095;

    // 0x141124f79: or rax, rcx
    rax = t41;

    // 0x141124f86: imul r11, rax
    r11 = t42;

    // 0x141124f8d: add r11, rdx
    r11 = t43;

    // 0x141124f90: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5336;

    // 0x141124f97: add r10, qword ptr [rbp - 0x78]
    r10 = t44;

    // 0x141124f9b: mov rax, qword ptr [rbp - 0xd8]
    rax = v6006;

    // 0x141124fb3: mov rcx, r15
    rcx = v7945;

    // 0x141124fc4: lea r15, [r10 + r8]
    r15 = t45;

    // 0x141124fd6: imul rax, rdi
    rax = v8179;

    // 0x141124fef: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5935;

    // 0x141124ffa: sub rax, rdx
    rax = v8181;

    // 0x14112500a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5714;

    // 0x141125016: sub rax, rdi
    rax = v8216;

    // 0x14112502a: mov r13, rdi
    r13 = v8269;

    // 0x141125034: mov rdi, rcx
    rdi = v8210;

    // 0x141125037: or rdi, rsi
    rdi = v8234;

    // 0x141125041: sub rbx, r14
    rbx = v8093;

    // 0x141125044: add rbx, r8
    rbx = t46;

    // 0x14112504b: sub r11, r14
    r11 = v8127;

    // 0x14112504e: sub r11, rdi
    r11 = v8326;

    // 0x141125051: add r11, r8
    r11 = t47;

    // 0x141125054: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5355;

    // 0x14112505f: sub rcx, r15
    rcx = v8350;

    // 0x141125062: add rcx, r8
    rcx = t48;

    // 0x141125071: mov rdx, r10
    rdx = v8137;

    // 0x141125074: sub rdx, r15
    rdx = v8405;

    // 0x141125077: sub rdx, rcx
    rdx = v8407;

    // 0x14112507a: add rdx, r8
    rdx = t49;

    // 0x14112507d: mov r8, rdx
    r8 = v8423;

    // 0x141125080: add r9, qword ptr [rbp - 0x68]
    r9 = v5036;

    // 0x141125084: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6123;

    // 0x14112509b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6094;

    // 0x1411250a3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6574;

    // 0x1411250ad: sub rcx, r10
    rcx = v8469;

    // 0x1411250c5: sub rax, r13
    rax = v8251;

    // 0x1411250d9: sub rax, r15
    rax = v8510;

    // 0x1411250e9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6479;

    // 0x1411250f1: sub rax, r14
    rax = v8532;

    // 0x141125101: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6514;

    // 0x141125109: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6821;

    // 0x141125115: mov rax, qword ptr [rbp - 0x18]
    rax = v8371;

    // 0x141125119: sub rax, qword ptr [rbp - 0x20]
    rax = v8609;

    // 0x14112511d: sub rax, rcx
    rax = v8611;

    // 0x141125128: sub r8, rcx
    r8 = v8431;

    // 0x14112512b: sub r8, rax
    r8 = v8642;

    // 0x14112512e: mov rax, rsi
    rax = v8574;

    // 0x141125135: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8487;

    // 0x141125141: or rax, rdx
    rax = v8550;

    // 0x141125144: sub rbx, rdi
    rbx = v8314;

    // 0x141125147: sub rbx, r11
    rbx = v8681;

    // 0x14112515c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8049;

    // 0x141125160: add rcx, rax
    rcx = v8703;

    // 0x141125163: add rcx, qword ptr [rbp - 0xa0]
    rcx = v8167;

    // 0x14112516a: add rcx, rdi
    rcx = v8322;

    // 0x14112516d: add rcx, r11
    rcx = v8506;

    // 0x141125170: add rcx, rbx
    rcx = v8697;

    // 0x141125173: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3512;

    // 0x141125196: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3749;

    // 0x14112519d: sub rbx, rcx
    rbx = t50;

    // 0x1411251aa: add rbx, rdi
    rbx = t51;

    // 0x1411251ad: mov r11, qword ptr [rbp - 0x98]
    r11 = v6993;

    // 0x1411251b4: imul r11, rbx
    r11 = v8798;

    // 0x1411251b8: mov r12, qword ptr [rbp - 0x120]
    r12 = v4165;

    // 0x1411251bf: sub r12, r11
    r12 = t52;

    // 0x1411251c2: sub r12, rcx
    r12 = t53;

    // 0x1411251c5: add r12, rdi
    r12 = t54;

    // 0x1411251cd: sub rbx, r11
    rbx = t55;

    // 0x1411251d0: sub rbx, r12
    rbx = v8842;

    // 0x1411251d8: add r11, rcx
    r11 = t56;

    // 0x1411251db: add r11, r12
    r11 = v8862;

    // 0x1411251e8: add rcx, r11
    rcx = t57;

    // 0x1411251eb: add rcx, rbx
    rcx = v8880;

    // 0x1411251f5: add rax, qword ptr [rbp - 0x118]
    rax = v5321;

    // 0x1411251fc: add rax, qword ptr [rbp - 0xa8]
    rax = v8907;

    // 0x141125203: add rax, qword ptr [rbp - 0x20]
    rax = v8915;

    // 0x141125207: add rax, qword ptr [rbp - 0x10]
    rax = v8923;

    // 0x14112520b: add rax, qword ptr [rbp - 0x18]
    rax = v8931;

    // 0x14112520f: add rax, r8
    rax = v8939;

    // 0x141125220: add r9, r10
    r9 = v8966;

    // 0x141125230: add rax, rsi
    rax = v8984;

    // 0x141125244: imul rax, qword ptr [rbp - 0x40]
    rax = v9011;

    // 0x141125250: add rax, qword ptr [rbp - 0x78]
    rax = v9017;

    // 0x141125254: add rax, qword ptr [rbp - 0x58]
    rax = v9025;

    // 0x141125258: add rax, qword ptr [rbp - 0xb0]
    rax = v9033;

    // 0x14112525f: add rax, r15
    rax = v9041;

    // 0x141125262: add rax, r14
    rax = v9049;

    // 0x141125265: add rax, r13
    rax = v9057;

    // 0x14112527c: mov r12, rdx
    r12 = v8753;

    // 0x141125286: pop rbp
    rbp = v2057;

    // 0x140bb4f4d: mov rbp, rsp
    rbp = v9106;

    // 0x140bb4f57: mov rax, qword ptr [r12]
    rax = v6690;

    // 0x140bb4f62: mov r10, qword ptr [r12 + 0x198]
    r10 = v8992;

    // 0x140bb4f9d: mov r13, rdi
    r13 = v9188;

    // 0x140bb4fa0: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140bb4fc1: mov r15, rsi
    r15 = v9169;

    // 0x140bb4fce: mov rcx, rsi
    rcx = v9221;

    // 0x140bb4fd4: mov rdi, rcx
    rdi = v9225;

    // 0x140bb4fee: add rdx, r8
    rdx = v9257;

    // 0x140bb500b: mov rdi, qword ptr [r12 + 8]
    rdi = v6945;

    // 0x140bb5014: mov rdi, qword ptr [r12 + 0x30]
    rdi = v7139;

    // 0x140bb501d: mov rdi, qword ptr [r12 + 0x48]
    rdi = v7235;

    // 0x140bb5026: mov rdi, qword ptr [r12 + 0x50]
    rdi = v7314;

    // 0x140bb5032: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140bb503e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140bb5046: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v7605;

    // 0x140bb5055: mov r14, qword ptr [r12 + 0xf0]
    r14 = v7693;

    // 0x140bb505d: mov r11, qword ptr [r12 + 0xf8]
    r11 = v8745;

    // 0x140bb506c: mov rdi, qword ptr [r12 + 0x100]
    rdi = v7983;

    // 0x140bb507b: mov rdi, qword ptr [r12 + 0x120]
    rdi = v8888;

    // 0x140bb508a: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140bb5099: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140bb50a5: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8947;

    // 0x140bb50cf: mov rdi, rcx
    rdi = v9225;

    // 0x140bb50e9: add rdx, r8
    rdx = v9498;

    // 0x140bb510e: mov rdi, rcx
    rdi = v9225;

    // 0x140bb5128: add rdx, r8
    rdx = v9562;

    // 0x140bb514d: mov rdi, rcx
    rdi = v9225;

    // 0x140bb5167: add rdx, r8
    rdx = v9626;

    // 0x140bb518c: mov rdi, rcx
    rdi = v9225;

    // 0x140bb51a6: add rdx, r8
    rdx = v9690;

    // 0x140bb51cb: mov rdi, rcx
    rdi = v9225;

    // 0x140bb51e5: add rdx, r8
    rdx = v9754;

    // 0x140bb520a: mov rdi, rcx
    rdi = v9225;

    // 0x140bb5224: add rdx, r8
    rdx = v9818;

    // 0x140bb5231: mov rdi, r11
    rdi = v9374;

    // 0x140bb525a: mov rax, rbx
    rax = v9192;

    // 0x140bb5287: imul rdi, r13
    rdi = v9920;

    // 0x140bb528e: mov rdx, rsi
    rdx = v9932;

    // 0x140bb52b9: add r11, r8
    r11 = v9987;

    // 0x140bb52f1: imul rax, r13
    rax = v10065;

    // 0x140bb5312: add rdi, rdx
    rdi = v10122;

    // 0x140bb5336: imul rax, r13
    rax = v10172;

    // 0x140bb534c: mov rdi, rdx
    rdi = v10201;

    // 0x140bb5384: add rsi, rdx
    rsi = v10270;

    // 0x140bb5393: mov r13, r14
    r13 = v9372;

    // 0x140bb539a: mov r9, r14
    r9 = v9372;

    // 0x140bb53d2: add r14, rax
    r14 = v10381;

    // 0x140bb53e3: mov rdx, r12
    rdx = v10415;

    // 0x140bb53ea: add rdx, r14
    rdx = v10396;

    // 0x140bb5427: mov r8, r10
    r8 = v10445;

    // 0x140bb5499: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10359;

    // 0x140bb54a1: mov r13, qword ptr [rbp - 0x58]
    r13 = v9372;

    // 0x140bb54a5: mov rax, r13
    rax = v10717;

    // 0x140bb54b7: mov r8, r10
    r8 = v10445;

    // 0x140bb5522: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10341;

    // 0x140bb552d: mov rax, rcx
    rax = v10918;

    // 0x140bb5552: add rax, rcx
    rax = v10968;

    // 0x140bb5566: mov r8, qword ptr [rbp - 8]
    r8 = v9318;

    // 0x140bb556a: mov rsi, r8
    rsi = v11001;

    // 0x140bb5574: mov rcx, rsi
    rcx = v11012;

    // 0x140bb557b: mov rdx, rsi
    rdx = v11012;

    // 0x140bb5592: mov rdi, r8
    rdi = v11001;

    // 0x140bb5595: mov r10, r8
    r10 = v11001;

    // 0x140bb559f: mov rcx, rdi
    rcx = v11061;

    // 0x140bb55a6: mov r8, rdi
    r8 = v11061;

    // 0x140bb55bb: mov r9, r8
    r9 = v11101;

    // 0x140bb55c8: mov rsi, r10
    rsi = v11052;

    // 0x140bb55d2: mov rcx, rsi
    rcx = v11118;

    // 0x140bb55d9: mov r8, rsi
    r8 = v11118;

    // 0x140bb5604: mov rsi, r10
    rsi = v11052;

    // 0x140bb560e: mov rcx, rsi
    rcx = v11185;

    // 0x140bb5615: mov r8, rsi
    r8 = v11185;

    // 0x140bb565f: mov r8, r10
    r8 = v11052;

    // 0x140bb5669: mov rcx, r8
    rcx = v11296;

    // 0x140bb5670: mov r9, r8
    r9 = v11296;

    // 0x140bb569b: mov r11, rcx
    r11 = v11357;

    // 0x140bb56ac: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9516;

    // 0x140bb56b3: mov rdx, r10
    rdx = v11379;

    // 0x140bb56b6: xor rdx, rax
    rdx = v11377;

    // 0x140bb56bd: mov rcx, rdx
    rcx = v11390;

    // 0x140bb56c4: mov r8, rdx
    r8 = v11390;

    // 0x140bb56db: mov r9, r10
    r9 = v11379;

    // 0x140bb56de: xor r9, rdi
    r9 = v11426;

    // 0x140bb56e5: mov rcx, r9
    rcx = v11437;

    // 0x140bb56ec: mov rdx, r9
    rdx = v11437;

    // 0x140bb570e: mov rdi, r10
    rdi = v11379;

    // 0x140bb5711: mov rbx, r10
    rbx = v11379;

    // 0x140bb5714: xor rdi, rax
    rdi = v11488;

    // 0x140bb571b: mov rcx, rdi
    rcx = v11501;

    // 0x140bb5722: mov r9, rdi
    r9 = v11501;

    // 0x140bb5739: mov rdx, rcx
    rdx = v11532;

    // 0x140bb5762: mov r12, qword ptr [rbp - 0x98]
    r12 = v9141;

    // 0x140bb576c: mov r11, qword ptr [rbp - 0x30]
    r11 = v9190;

    // 0x140bb5781: sub r10, rsi
    r10 = v11618;

    // 0x140bb5784: imul r10, rax
    r10 = v11620;

    // 0x140bb5788: mov rax, rdx
    rax = v11539;

    // 0x140bb579b: mov rdi, rbx
    rdi = v11492;

    // 0x140bb579e: xor rdi, rdx
    rdi = v11643;

    // 0x140bb57a5: mov rcx, rdi
    rcx = v11654;

    // 0x140bb57ac: mov r9, rdi
    r9 = v11654;

    // 0x140bb57bd: mov rdx, r11
    rdx = v11598;

    // 0x140bb57e6: mov rdx, rcx
    rdx = v11736;

    // 0x140bb57f7: mov rdi, rbx
    rdi = v11492;

    // 0x140bb57fa: xor rdi, rax
    rdi = v11756;

    // 0x140bb5801: mov rcx, rdi
    rcx = v11767;

    // 0x140bb5808: mov r11, rdi
    r11 = v11767;

    // 0x140bb5823: add r10, rsi
    r10 = v11628;

    // 0x140bb5826: mov rax, r11
    rax = v11807;

    // 0x140bb5847: mov r9, qword ptr [rbp - 0xa8]
    r9 = v9331;

    // 0x140bb584e: mov rdi, r9
    rdi = v11859;

    // 0x140bb5851: xor rdi, rax
    rdi = t58;

    // 0x140bb5854: imul rdi, rax
    rdi = t59;

    // 0x140bb5858: mov rcx, rdi
    rcx = v11870;

    // 0x140bb585b: shr rcx, 0x3c
    rcx = t60;

    // 0x140bb585f: mov rsi, rdi
    rsi = v11870;

    // 0x140bb5862: shr rsi, 0x20
    rsi = t61;

    // 0x140bb5866: shr rsi, cl
    rsi = t62;

    // 0x140bb5869: add r15, r10
    r15 = v11825;

    // 0x140bb586c: xor rsi, rdi
    rsi = t63;

    // 0x140bb586f: imul rsi, rax
    rsi = t64;

    // 0x140bb587d: mov r8, r9
    r8 = v11859;

    // 0x140bb5880: xor r8, rdi
    r8 = t65;

    // 0x140bb5883: imul r8, rdi
    r8 = t66;

    // 0x140bb5887: mov rcx, r8
    rcx = v11929;

    // 0x140bb588a: shr rcx, 0x3c
    rcx = t67;

    // 0x140bb588e: mov rax, r8
    rax = v11929;

    // 0x140bb5891: shr rax, 0x20
    rax = t68;

    // 0x140bb5895: shr rax, cl
    rax = t69;

    // 0x140bb5898: xor rax, r8
    rax = t70;

    // 0x140bb589b: imul rax, rdi
    rax = t71;

    // 0x140bb589f: xor rsi, rax
    rsi = t72;

    // 0x140bb58ac: xor rdi, rsi
    rdi = t73;

    // 0x140bb58b9: mov r8, r9
    r8 = v11859;

    // 0x140bb58bc: mov r10, r9
    r10 = v11859;

    // 0x140bb58bf: xor r8, rsi
    r8 = t74;

    // 0x140bb58c2: imul r8, rsi
    r8 = t75;

    // 0x140bb58c6: mov rcx, r8
    rcx = v11998;

    // 0x140bb58c9: shr rcx, 0x3c
    rcx = t76;

    // 0x140bb58cd: mov r9, r8
    r9 = v11998;

    // 0x140bb58d0: shr r9, 0x20
    r9 = t77;

    // 0x140bb58d4: shr r9, cl
    r9 = t78;

    // 0x140bb58d7: xor r9, r8
    r9 = t79;

    // 0x140bb58da: imul r9, rsi
    r9 = t80;

    // 0x140bb58de: xor r9, rax
    r9 = t81;

    // 0x140bb58eb: xor rcx, r9
    rcx = t82;

    // 0x140bb58f1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9217;

    // 0x140bb590f: mov r9, r8
    r9 = v12088;

    // 0x140bb591e: or rcx, rdi
    rcx = t83;

    // 0x140bb5921: sete bl
    rbx = t84;

    // 0x140bb592e: mov r8, r10
    r8 = v11989;

    // 0x140bb5931: xor r8, rdi
    r8 = t85;

    // 0x140bb5934: imul r8, rdi
    r8 = t86;

    // 0x140bb5938: mov rcx, r8
    rcx = v12141;

    // 0x140bb593b: shr rcx, 0x3c
    rcx = t87;

    // 0x140bb593f: mov r10, r8
    r10 = v12141;

    // 0x140bb5942: shr r10, 0x20
    r10 = t88;

    // 0x140bb5946: shr r10, cl
    r10 = t89;

    // 0x140bb5949: xor r10, r8
    r10 = t90;

    // 0x140bb594c: imul r10, rdi
    r10 = t91;

    // 0x140bb5950: xor r10, rax
    r10 = t92;

    // 0x140bb5962: sete cl
    rcx = t93;

    // 0x140bb5965: and ecx, ebx
    rcx = t94;

    // 0x140bb5967: or ecx, esi
    rcx = t94;

    // 0x140bb596f: lea rax, [r15 + r9]
    rax = v11899;

    // 0x140bb5984: add rax, rbx
    rax = v12240;

    // 0x140bb5991: mov r13, qword ptr [rbp - 0x38]
    r13 = v9344;

    // 0x140bb5995: mov r10, r13
    r10 = v12266;

    // 0x140bb5998: xor r10, r8
    r10 = t95;

    // 0x140bb599b: imul r10, r8
    r10 = t96;

    // 0x140bb599f: mov rcx, r10
    rcx = v12277;

    // 0x140bb59a2: shr rcx, 0x3c
    rcx = t97;

    // 0x140bb59a6: mov rdi, r10
    rdi = v12277;

    // 0x140bb59a9: shr rdi, 0x20
    rdi = t98;

    // 0x140bb59ad: shr rdi, cl
    rdi = t99;

    // 0x140bb59bd: xor rdi, r10
    rdi = t100;

    // 0x140bb59c0: imul rdi, r8
    rdi = t101;

    // 0x140bb59ce: mov r10, r13
    r10 = v12266;

    // 0x140bb59d1: xor r10, rax
    r10 = t102;

    // 0x140bb59d4: imul r10, rax
    r10 = t103;

    // 0x140bb59d8: mov rcx, r10
    rcx = v12338;

    // 0x140bb59db: shr rcx, 0x3c
    rcx = t104;

    // 0x140bb59df: mov r8, r10
    r8 = v12338;

    // 0x140bb59e2: shr r8, 0x20
    r8 = t105;

    // 0x140bb59e6: shr r8, cl
    r8 = t106;

    // 0x140bb59e9: xor r8, r10
    r8 = t107;

    // 0x140bb59ec: imul r8, rax
    r8 = t108;

    // 0x140bb59f0: xor rdi, r8
    rdi = t109;

    // 0x140bb59fd: xor rax, rdi
    rax = t110;

    // 0x140bb5a0a: mov r11, r13
    r11 = v12266;

    // 0x140bb5a0d: xor r11, r10
    r11 = t111;

    // 0x140bb5a10: imul r11, r10
    r11 = t112;

    // 0x140bb5a14: mov rcx, r11
    rcx = v12405;

    // 0x140bb5a17: shr rcx, 0x3c
    rcx = t113;

    // 0x140bb5a1b: mov rdi, r11
    rdi = v12405;

    // 0x140bb5a1e: shr rdi, 0x20
    rdi = t114;

    // 0x140bb5a22: shr rdi, cl
    rdi = t115;

    // 0x140bb5a25: xor rdi, r11
    rdi = t116;

    // 0x140bb5a28: imul rdi, r10
    rdi = t117;

    // 0x140bb5a2c: xor rdi, r8
    rdi = t118;

    // 0x140bb5a39: mov r11, r13
    r11 = v12266;

    // 0x140bb5a3c: xor r11, r10
    r11 = t119;

    // 0x140bb5a3f: imul r11, r10
    r11 = t120;

    // 0x140bb5a43: mov rcx, r11
    rcx = v12463;

    // 0x140bb5a46: shr rcx, 0x3c
    rcx = t121;

    // 0x140bb5a4a: mov r14, r11
    r14 = v12463;

    // 0x140bb5a4d: shr r14, 0x20
    r14 = t122;

    // 0x140bb5a51: shr r14, cl
    r14 = t123;

    // 0x140bb5a5e: xor rcx, rdi
    rcx = t124;

    // 0x140bb5a61: or rcx, rax
    rcx = t125;

    // 0x140bb5a64: xor r14, r11
    r14 = t126;

    // 0x140bb5a67: imul r14, r10
    r14 = t127;

    // 0x140bb5a6b: xor r14, r8
    r14 = t128;

    // 0x140bb5a78: xor rax, r14
    rax = t129;

    // 0x140bb5a7b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10201;

    // 0x140bb5a81: mov r10, r12
    r10 = v11594;

    // 0x140bb5a8f: mov r14, rdi
    r14 = v12548;

    // 0x140bb5a9b: or rax, rcx
    rax = t130;

    // 0x140bb5aa8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10010;

    // 0x140bb5ab0: sete dil
    rdi = t131;

    // 0x140bb5ab4: mov r11, rdi
    r11 = v12587;

    // 0x140bb5ac1: mov rax, r13
    rax = v12266;

    // 0x140bb5ac4: xor rax, rsi
    rax = t132;

    // 0x140bb5ac7: imul rax, rsi
    rax = t133;

    // 0x140bb5acb: mov rcx, rax
    rcx = v12602;

    // 0x140bb5ace: shr rcx, 0x3c
    rcx = t134;

    // 0x140bb5ad2: mov rdi, rax
    rdi = v12602;

    // 0x140bb5ad5: shr rdi, 0x20
    rdi = t135;

    // 0x140bb5ad9: shr rdi, cl
    rdi = t136;

    // 0x140bb5adf: xor rdi, rax
    rdi = t137;

    // 0x140bb5ae2: imul rdi, rsi
    rdi = t138;

    // 0x140bb5ae6: xor rdi, r8
    rdi = t139;

    // 0x140bb5aed: sub rdi, r15
    rdi = t140;

    // 0x140bb5af0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12088;

    // 0x140bb5af4: sub rdi, rdx
    rdi = v12667;

    // 0x140bb5af7: sub rdi, rbx
    rdi = v12677;

    // 0x140bb5afa: sub rdi, r9
    rdi = v12685;

    // 0x140bb5b07: add rcx, rdi
    rcx = t141;

    // 0x140bb5b11: add r15, rdx
    r15 = v12711;

    // 0x140bb5b14: add r15, rbx
    r15 = v12719;

    // 0x140bb5b17: add r15, r9
    r15 = v12727;

    // 0x140bb5b2b: mov rdx, r11
    rdx = v12631;

    // 0x140bb5b35: add rax, rcx
    rax = v12745;

    // 0x140bb5b3c: mov rdi, r10
    rdi = v12539;

    // 0x140bb5b47: mov rax, r12
    rax = v12585;

    // 0x140bb5b57: mov r10, qword ptr [rbp - 0x50]
    r10 = v9292;

    // 0x140bb5b5b: imul rsi, r10
    rsi = t142;

    // 0x140bb5b5f: sub rsi, rax
    rsi = v12821;

    // 0x140bb5b62: mov r9, qword ptr [rbp - 0x30]
    r9 = v11736;

    // 0x140bb5b66: mov rcx, r9
    rcx = v12833;

    // 0x140bb5b69: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11600;

    // 0x140bb5b6d: or rcx, rbx
    rcx = v12837;

    // 0x140bb5b74: imul rsi, rcx
    rsi = v12825;

    // 0x140bb5b78: add rsi, rax
    rsi = v12857;

    // 0x140bb5b88: mov rcx, rdi
    rcx = v12789;

    // 0x140bb5b8b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9357;

    // 0x140bb5b92: sub rdi, rsi
    rdi = t143;

    // 0x140bb5b95: add rdi, rax
    rdi = t144;

    // 0x140bb5ba2: imul rax, r10
    rax = t145;

    // 0x140bb5ba6: sub r10, rsi
    r10 = t146;

    // 0x140bb5ba9: mov r15, qword ptr [rbp - 0x20]
    r15 = v12075;

    // 0x140bb5bb1: sub rax, rsi
    rax = t147;

    // 0x140bb5bb4: sub rax, r10
    rax = v12918;

    // 0x140bb5bb7: mov r11, qword ptr [rbp - 0x28]
    r11 = v12222;

    // 0x140bb5bbf: sub rdi, r10
    rdi = v12890;

    // 0x140bb5bc2: sub rdi, rax
    rdi = v12940;

    // 0x140bb5bcf: add r8, rdi
    r8 = t148;

    // 0x140bb5bd2: add r10, rsi
    r10 = v12861;

    // 0x140bb5bd5: add r10, rax
    r10 = v12966;

    // 0x140bb5bd8: or rdx, r14
    rdx = v12554;

    // 0x140bb5bdf: mov rdi, rdx
    rdi = v12982;

    // 0x140bb5be6: add r10, r8
    r10 = v12974;

    // 0x140bb5be9: mov r14, qword ptr [rbp - 0xf0]
    r14 = v11712;

    // 0x140bb5bf8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9413;

    // 0x140bb5bff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9305;

    // 0x140bb5c03: sub rsi, rcx
    rsi = t149;

    // 0x140bb5c06: mov rdx, rbx
    rdx = v12837;

    // 0x140bb5c09: or rdx, r15
    rdx = v13039;

    // 0x140bb5c10: mov rbx, rdi
    rbx = v12993;

    // 0x140bb5c13: or rbx, r11
    rbx = v12934;

    // 0x140bb5c16: mov rdi, rbx
    rdi = v13061;

    // 0x140bb5c19: or rdi, rdx
    rdi = v13041;

    // 0x140bb5c1c: or rdi, r9
    rdi = v13070;

    // 0x140bb5c23: imul rsi, rdi
    rsi = v13031;

    // 0x140bb5c27: add rsi, rcx
    rsi = t150;

    // 0x140bb5c2e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9772;

    // 0x140bb5c35: mov r9, qword ptr [rbp - 8]
    r9 = v9318;

    // 0x140bb5c39: sub r9, rsi
    r9 = v13120;

    // 0x140bb5c3c: mov cl, byte ptr [rbp - 0x88]
    rcx = t151;

    // 0x140bb5c55: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10134;

    // 0x140bb5c68: or rbx, r15
    rbx = v12912;

    // 0x140bb5c6e: or rbx, rax
    rbx = v13186;

    // 0x140bb5c71: mov rax, r9
    rax = v13122;

    // 0x140bb5c78: add rax, rsi
    rax = v13118;

    // 0x140bb5c7f: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9708;

    // 0x140bb5c86: sub r13, rcx
    r13 = v12266;

    // 0x140bb5c94: add r13, rcx
    r13 = v13220;

    // 0x140bb5c9e: mov r8, qword ptr [rbp - 0x48]
    r8 = v9426;

    // 0x140bb5ca2: or esi, r8d
    rsi = t152;

    // 0x140bb5ca5: lea edx, [r12 + r8]
    rdx = t153;

    // 0x140bb5ca9: mov eax, edx
    rax = t153;

    // 0x140bb5cad: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9331;

    // 0x140bb5cb4: sub rsi, r12
    rsi = v13289;

    // 0x140bb5cbb: add rsi, r12
    rsi = v12585;

    // 0x140bb5cc4: mov r11d, r8d
    r11 = t154;

    // 0x140bb5cc7: and r11d, r9d
    r11 = t155;

    // 0x140bb5cca: and eax, r9d
    rax = t156;

    // 0x140bb5cd0: shr r8, 0x1b
    r8 = t157;

    // 0x140bb5cd4: mov ebx, r8d
    rbx = t158;

    // 0x140bb5cd7: and ebx, r9d
    rbx = t159;

    // 0x140bb5cda: mov r14, r12
    r14 = v12585;

    // 0x140bb5ce1: lea edi, [r14 + r8]
    rdi = t160;

    // 0x140bb5ce5: or r8d, r14d
    r8 = t161;

    // 0x140bb5cf7: seta r11b
    r11 = t162;

    // 0x140bb5d05: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10282;

    // 0x140bb5d0c: mov r13, qword ptr [rbp - 0x110]
    r13 = v10980;

    // 0x140bb5d17: add edi, r15d
    rdi = t160;

    // 0x140bb5d1a: mov ecx, edi
    rcx = t160;

    // 0x140bb5d1c: and ecx, r9d
    rcx = t163;

    // 0x140bb5d22: sub edi, r11d
    rdi = t164;

    // 0x140bb5d25: and r9d, edi
    r9 = t165;

    // 0x140bb5d28: shl rdi, 0x1b
    rdi = t166;

    // 0x140bb5d2c: or rdx, rdi
    rdx = v13471;

    // 0x140bb5d33: mov r13, qword ptr [rbp - 0x48]
    r13 = v9426;

    // 0x140bb5d37: shr r13, 0x36
    r13 = t167;

    // 0x140bb5d3e: or edi, r13d
    rdi = t168;

    // 0x140bb5d61: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9091;

    // 0x140bb5d68: mov r9, qword ptr [rbp - 0x18]
    r9 = v12770;

    // 0x140bb5d73: mov r9, qword ptr [rbp - 0x40]
    r9 = v13099;

    // 0x140bb5d7b: mov r9, qword ptr [rbp - 8]
    r9 = v13201;

    // 0x140bb5d87: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13245;

    // 0x140bb5d92: mov r9, rcx
    r9 = v13581;

    // 0x140bb5d95: seta al
    rax = t169;

    // 0x140bb5d98: add r8d, r11d
    r8 = t170;

    // 0x140bb5d9b: neg r8d
    r8 = t171;

    // 0x140bb5da7: sete cl
    rcx = t172;

    // 0x140bb5daa: and ecx, r11d
    rcx = t173;

    // 0x140bb5dad: or ecx, eax
    rcx = t174;

    // 0x140bb5daf: add ecx, edi
    rcx = t175;

    // 0x140bb5db1: add r12d, r13d
    r12 = t176;

    // 0x140bb5db4: add r12d, ebx
    r12 = t176;

    // 0x140bb5db7: sub r12d, ecx
    r12 = t177;

    // 0x140bb5dc4: and rcx, rdx
    rcx = t178;

    // 0x140bb5dc7: shl r12, 0x36
    r12 = t179;

    // 0x140bb5dcb: or rcx, r12
    rcx = t180;

    // 0x140bb5dce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13041;

    // 0x140bb5dd2: or rsi, qword ptr [rbp - 0x30]
    rsi = v13769;

    // 0x140bb5de0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9359;

    // 0x140bb5de7: imul rax, rdx
    rax = t181;

    // 0x140bb5deb: sub rdx, rcx
    rdx = t182;

    // 0x140bb5dee: imul rsi, rdx
    rsi = v13786;

    // 0x140bb5df2: sub rax, rcx
    rax = t183;

    // 0x140bb5df5: sub rax, rsi
    rax = t184;

    // 0x140bb5df8: sub rdx, rsi
    rdx = t185;

    // 0x140bb5dfb: add rsi, rcx
    rsi = t186;

    // 0x140bb5e03: add rsi, rax
    rsi = v13822;

    // 0x140bb5e06: sub rdx, rax
    rdx = v13814;

    // 0x140bb5e0e: add rdx, rsi
    rdx = v13834;

    // 0x140bb5e22: mov rax, qword ptr [rbp - 0x58]
    rax = v9372;

    // 0x140bb5e34: mov r11, rax
    r11 = v13875;

    // 0x140bb5e42: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9374;

    // 0x140bb5e50: add rax, r11
    rax = v13885;

    // 0x140bb5e53: mov r14, qword ptr [rbp - 0x70]
    r14 = v12839;

    // 0x140bb5e5b: add rdx, rax
    rdx = v13916;

    // 0x140bb5e62: sub rsi, rax
    rsi = v13896;

    // 0x140bb5e69: sub r11, rax
    r11 = v13885;

    // 0x140bb5e6c: add r11, qword ptr [rbp - 0x118]
    r11 = v10918;

    // 0x140bb5e73: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9644;

    // 0x140bb5e7a: sub rdx, rcx
    rdx = t187;

    // 0x140bb5e7d: imul rdx, r14
    rdx = v13976;

    // 0x140bb5e81: mov rsi, r14
    rsi = v13914;

    // 0x140bb5e84: add rdx, rcx
    rdx = t188;

    // 0x140bb5e87: mov rax, qword ptr [rbp - 0x48]
    rax = v9426;

    // 0x140bb5e8b: sub rax, rdx
    rax = t189;

    // 0x140bb5e99: mov rcx, rax
    rcx = v14000;

    // 0x140bb5e9c: mov r12, qword ptr [rbp - 0x20]
    r12 = v12075;

    // 0x140bb5eb2: mov r8, qword ptr [rbp - 0x98]
    r8 = v9141;

    // 0x140bb5ebc: sub rax, rdx
    rax = t190;

    // 0x140bb5ebf: sub rax, rcx
    rax = v14060;

    // 0x140bb5ecc: add rcx, rax
    rcx = t191;

    // 0x140bb5edd: imul rbx, qword ptr [rbp - 0xe8]
    rbx = t192;

    // 0x140bb5ee5: mov rax, qword ptr [rbp - 0x80]
    rax = v13150;

    // 0x140bb5ee9: sub rbx, rax
    rbx = v14099;

    // 0x140bb5eec: imul rbx, r14
    rbx = v14105;

    // 0x140bb5ef0: add rbx, rax
    rbx = v14113;

    // 0x140bb5ef3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9128;

    // 0x140bb5efa: mov rdx, qword ptr [rbp - 0x120]
    rdx = v11241;

    // 0x140bb5f3a: imul rdi, rsi
    rdi = v14152;

    // 0x140bb5f48: mov rax, rdx
    rax = v14216;

    // 0x140bb5f55: sub rdx, r14
    rdx = v14216;

    // 0x140bb5f65: mov r10, qword ptr [rbp - 0xb8]
    r10 = v9844;

    // 0x140bb5f89: add r13, r8
    r13 = v14276;

    // 0x140bb5f8c: imul r13, rsi
    r13 = v14278;

    // 0x140bb5fa8: sub rcx, r10
    rcx = v14299;

    // 0x140bb5fab: mov rsi, rcx
    rsi = v14314;

    // 0x140bb5fae: mov rdx, r12
    rdx = v14032;

    // 0x140bb5fc3: sub rax, r10
    rax = v14332;

    // 0x140bb5fc6: sub rax, rsi
    rax = v14336;

    // 0x140bb5fc9: mov r10, qword ptr [rbp - 0x28]
    r10 = v12222;

    // 0x140bb5fd1: mov r9, qword ptr [rbp - 8]
    r9 = v14078;

    // 0x140bb5ffc: sub r8, r12
    r8 = v14390;

    // 0x140bb6010: or r10, rdx
    r10 = v14324;

    // 0x140bb6013: mov r15, qword ptr [rbp - 0x58]
    r15 = v13939;

    // 0x140bb601b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13920;

    // 0x140bb601f: add rdx, r15
    rdx = v14443;

    // 0x140bb6022: sub r11, r15
    r11 = v13966;

    // 0x140bb6025: mov r15, qword ptr [rbp - 0x50]
    r15 = v12982;

    // 0x140bb602d: add r11, rdx
    r11 = v14449;

    // 0x140bb6030: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9091;

    // 0x140bb6050: add r11, qword ptr [rbp - 0xb8]
    r11 = v14266;

    // 0x140bb6057: add r11, rsi
    r11 = v14326;

    // 0x140bb605a: sub rcx, rsi
    rcx = v14314;

    // 0x140bb605d: add r11, rax
    r11 = v14354;

    // 0x140bb6060: sub rcx, rax
    rcx = v14514;

    // 0x140bb6067: add rcx, r11
    rcx = v14522;

    // 0x140bb606a: mov r11, rdx
    r11 = v14479;

    // 0x140bb607e: imul rax, qword ptr [rbp - 0x78]
    rax = v14563;

    // 0x140bb6090: imul rdx, qword ptr [rbp - 0x158]
    rdx = v9387;

    // 0x140bb609f: mov rax, qword ptr [rbp - 0x160]
    rax = v9400;

    // 0x140bb60a6: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9580;

    // 0x140bb60ad: sub rax, rdx
    rax = v14594;

    // 0x140bb60b0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13188;

    // 0x140bb60bb: add rax, rdx
    rax = v14596;

    // 0x140bb60c5: mov rax, qword ptr [rbp - 0xd8]
    rax = v9413;

    // 0x140bb60cc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9516;

    // 0x140bb60d3: sub rax, rdx
    rax = v14631;

    // 0x140bb60da: add rax, rdx
    rax = v14633;

    // 0x140bb60e4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v13990;

    // 0x140bb60eb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14034;

    // 0x140bb60ef: add rcx, rdx
    rcx = v14666;

    // 0x140bb60f2: mov rax, qword ptr [rbp - 0x48]
    rax = v14000;

    // 0x140bb60f6: sub rax, rdx
    rax = v14678;

    // 0x140bb60f9: mov rdx, qword ptr [rbp - 8]
    rdx = v14360;

    // 0x140bb60fd: add rcx, rdx
    rcx = v14670;

    // 0x140bb6100: sub rax, rdx
    rax = v14680;

    // 0x140bb6107: add rax, rcx
    rax = v14690;

    // 0x140bb6111: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9439;

    // 0x140bb6118: sub rdx, rbx
    rdx = t193;

    // 0x140bb611f: mov rax, qword ptr [rbp - 0xa8]
    rax = v9331;

    // 0x140bb6126: sub rax, rbx
    rax = t194;

    // 0x140bb6129: sub rax, rdx
    rax = v14745;

    // 0x140bb6130: add rdx, rbx
    rdx = v14117;

    // 0x140bb6133: add rdx, rax
    rdx = v14765;

    // 0x140bb613d: mov rax, qword ptr [rbp - 0x60]
    rax = t195;

    // 0x140bb6141: sub rax, r14
    rax = v14792;

    // 0x140bb6144: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14375;

    // 0x140bb614b: sub rax, rdx
    rax = v14794;

    // 0x140bb614e: mov rcx, rax
    rcx = v14804;

    // 0x140bb615b: add rax, rcx
    rax = t196;

    // 0x140bb6162: add rdi, r14
    rdi = v14824;

    // 0x140bb6165: add rdi, rdx
    rdi = v14832;

    // 0x140bb6175: mov r10, qword ptr [rbp - 0x100]
    r10 = v12631;

    // 0x140bb6180: add rdx, rax
    rdx = v14860;

    // 0x140bb619b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9128;

    // 0x140bb61a2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9357;

    // 0x140bb61db: add rsi, rdi
    rsi = v14938;

    // 0x140bb61fb: add rdx, rax
    rdx = v14906;

    // 0x140bb6214: sub r8, r9
    r8 = v14412;

    // 0x140bb622c: sub r8, rdx
    r8 = v15004;

    // 0x140bb6240: add rax, rcx
    rax = v14894;

    // 0x140bb6246: add rax, r12
    rax = v15056;

    // 0x140bb6249: add rax, r9
    rax = v15064;

    // 0x140bb624c: add rax, rdx
    rax = v15072;

    // 0x140bb625d: add rcx, rsi
    rcx = v15096;

    // 0x140bb6263: mov r12, r11
    r12 = v14550;

    // 0x140bb626d: pop rbp
    rbp = v9101;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14946;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14979;

    // 0x14038d65a: mov rsp, r12
    rsp = v15114;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t197;
    zmm0 = t198;
    zmm0 = t199;
    zmm0 = t200;
    zmm0 = t201;
    zmm0 = t202;

    // 0x14038d691: mov r12, rsp
    r12 = v15932;

    // 0x14211a305: mov rbp, rsp
    rbp = v16024;

    // 0x14211a317: mov rbx, qword ptr [r12 + 0x158]
    rbx = v14710;

    // 0x14211a31f: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v15985;

    // 0x14211a346: mov rcx, rdx
    rcx = v16063;

    // 0x14211a384: mov r15, r8
    r15 = v16160;

    // 0x14211a3a8: imul rdx, rcx
    rdx = v16105;

    // 0x14211a3d5: mov r11, rsi
    r11 = v16260;

    // 0x14211a3e6: mov r8, rbx
    r8 = v16048;

    // 0x14211a3e9: xor r8, rdi
    r8 = t203;

    // 0x14211a3ec: imul r8, rdi
    r8 = t204;

    // 0x14211a3f0: mov rcx, r8
    rcx = v16286;

    // 0x14211a3f3: shr rcx, 0x3c
    rcx = t205;

    // 0x14211a3f7: mov rsi, r8
    rsi = v16286;

    // 0x14211a3fa: shr rsi, 0x20
    rsi = t206;

    // 0x14211a3fe: shr rsi, cl
    rsi = t207;

    // 0x14211a40b: mov r10, rbx
    r10 = v16048;

    // 0x14211a40e: mov r14, rbx
    r14 = v16048;

    // 0x14211a411: xor r10, r9
    r10 = t208;

    // 0x14211a414: imul r10, r9
    r10 = t209;

    // 0x14211a418: mov rcx, r10
    rcx = v16328;

    // 0x14211a41b: shr rcx, 0x3c
    rcx = t210;

    // 0x14211a41f: mov rbx, r10
    rbx = v16328;

    // 0x14211a422: shr rbx, 0x20
    rbx = t211;

    // 0x14211a426: shr rbx, cl
    rbx = t212;

    // 0x14211a429: xor rsi, r8
    rsi = t213;

    // 0x14211a42c: imul rsi, rdi
    rsi = t214;

    // 0x14211a430: xor rbx, r10
    rbx = t215;

    // 0x14211a433: imul rbx, r9
    rbx = t216;

    // 0x14211a437: xor rsi, rbx
    rsi = t217;

    // 0x14211a444: xor rdi, rsi
    rdi = t218;

    // 0x14211a451: mov r8, r14
    r8 = v16319;

    // 0x14211a45b: xor r8, rsi
    r8 = t219;

    // 0x14211a45e: imul r8, rsi
    r8 = t220;

    // 0x14211a462: mov rcx, r8
    rcx = v16417;

    // 0x14211a465: shr rcx, 0x3c
    rcx = t221;

    // 0x14211a469: mov r9, r8
    r9 = v16417;

    // 0x14211a46c: shr r9, 0x20
    r9 = t222;

    // 0x14211a470: shr r9, cl
    r9 = t223;

    // 0x14211a473: xor r9, r8
    r9 = t224;

    // 0x14211a476: imul r9, rsi
    r9 = t225;

    // 0x14211a47a: xor r9, rbx
    r9 = t226;

    // 0x14211a47d: mov r10, rbx
    r10 = v16375;

    // 0x14211a491: xor rcx, r9
    rcx = t227;

    // 0x14211a49a: mov r9, rsi
    r9 = v16488;

    // 0x14211a4a1: or rcx, rdi
    rcx = t228;

    // 0x14211a4a4: sete bl
    rbx = t229;

    // 0x14211a4b1: mov rdi, r14
    rdi = v16319;

    // 0x14211a4b4: xor rdi, rsi
    rdi = t230;

    // 0x14211a4b7: imul rdi, rsi
    rdi = t231;

    // 0x14211a4bb: mov rcx, rdi
    rcx = v16528;

    // 0x14211a4be: shr rcx, 0x3c
    rcx = t232;

    // 0x14211a4c2: mov r8, rdi
    r8 = v16528;

    // 0x14211a4c5: shr r8, 0x20
    r8 = t233;

    // 0x14211a4c9: shr r8, cl
    r8 = t234;

    // 0x14211a4cc: xor r8, rdi
    r8 = t235;

    // 0x14211a4cf: imul r8, rsi
    r8 = t236;

    // 0x14211a4d3: and bl, r11b
    rbx = t237;

    // 0x14211a4d6: xor r8, r10
    r8 = t238;

    // 0x14211a4eb: sete sil
    rsi = t239;

    // 0x14211a50c: or rdi, rsi
    rdi = v16638;

    // 0x14211a519: imul rcx, rdi
    rcx = v16652;

    // 0x14211a534: imul rcx, rdi
    rcx = v16668;

    // 0x14211a559: imul rsi, qword ptr [r12 + 0xe8]
    rsi = v13854;

    // 0x14211a573: imul rcx, rdi
    rcx = v16725;

    // 0x14211a584: imul rdx, qword ptr [r12 + 0x170]
    rdx = v14773;

    // 0x14211a5b1: mov rcx, qword ptr [r12]
    rcx = v15964;

    // 0x14211a5bc: mov rcx, qword ptr [r12 + 8]
    rcx = v13006;

    // 0x14211a5ee: mov rcx, qword ptr [r12 + 0x100]
    rcx = v14579;

    // 0x14211a633: mov r9, r13
    r9 = v16050;

    // 0x14211a639: mov rsi, qword ptr [rbp - 0x40]
    rsi = v16063;

    // 0x14211a63d: mov rcx, rsi
    rcx = v16898;

    // 0x14211a650: mov r10, qword ptr [rbp - 0x38]
    r10 = v16198;

    // 0x14211a654: imul rdx, r10
    rdx = v16912;

    // 0x14211a658: mov r13, qword ptr [rbp - 0x10]
    r13 = v16046;

    // 0x14211a66c: mov rdx, qword ptr [rcx + rax]
    rdx = v16809;

    // 0x14211a67d: mov r14, r9
    r14 = v16889;

    // 0x14211a684: mov rax, rsi
    rax = v16898;

    // 0x14211a687: mov r9, rsi
    r9 = v16898;

    // 0x14211a69a: imul rcx, r10
    rcx = v16984;

    // 0x14211a6b4: mov rcx, rdx
    rcx = v16946;

    // 0x14211a6b7: mov rsi, rdx
    rsi = v16946;

    // 0x14211a6c9: mov rdx, rcx
    rdx = v17062;

    // 0x14211a6d0: or r11, rdx
    r11 = v17027;

    // 0x14211a6d3: mov rdx, rsi
    rdx = v17036;

    // 0x14211a6d6: mov r8, rsi
    r8 = v17036;

    // 0x14211a704: or r11, rsi
    r11 = v17155;

    // 0x14211a707: mov rdx, r8
    rdx = v17088;

    // 0x14211a722: btr r11, 0x3f
    r11 = v17162;

    // 0x14211a727: or r11, rax
    r11 = v17211;

    // 0x14211a73b: mov rax, r9
    rax = v16972;

    // 0x14211a74e: imul rcx, r10
    rcx = v17252;

    // 0x14211a75c: mov rsi, rdi
    rsi = v16807;

    // 0x14211a7a1: mov rax, rsi
    rax = v17291;

    // 0x14211a7a4: mov r8, rsi
    r8 = v17291;

    // 0x14211a803: mov rdi, r8
    rdi = v17398;

    // 0x14211a81b: mov rsi, r8
    rsi = v17398;

    // 0x14211a8a0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v17398;

    // 0x14211a8a4: mov rax, rdi
    rax = v17791;

    // 0x14211a903: btr r11, 0x3f
    r11 = v17768;

    // 0x14211a908: or r11, rax
    r11 = v17962;

    // 0x14211a90f: mov rax, qword ptr [rbp - 0x10]
    rax = v16046;

    // 0x14211a927: mov r12, qword ptr [rbp - 0x70]
    r12 = v16889;

    // 0x14211a953: sub rcx, rdx
    rcx = v18032;

    // 0x14211a963: mov rax, qword ptr [rbp - 0x18]
    rax = v16130;

    // 0x14211a96b: add r14, rdx
    r14 = v18040;

    // 0x14211a96e: lea rax, [r14 + rbp]
    rax = v16036;

    // 0x14211a97f: mov r15, qword ptr [rbp - 0x28]
    r15 = v16260;

    // 0x14211a98c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v17398;

    // 0x14211a9af: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v17400;

    // 0x14211a9ca: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v17362;

    // 0x14211a9d9: mov rdi, rdx
    rdi = v18210;

    // 0x14211a9f0: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v17586;

    // 0x14211aa0c: mov rdx, rsi
    rdx = v18176;

    // 0x14211aa13: mov rsi, rdx
    rsi = v18307;

    // 0x14211aa2d: mov r9, qword ptr [rbp - 0xd0]
    r9 = v17550;

    // 0x14211aa4e: mov r13, rbx
    r13 = v18265;

    // 0x14211aa61: mov r8, r9
    r8 = v18359;

    // 0x14211aa67: mov r9, qword ptr [rbp - 0xc8]
    r9 = v17802;

    // 0x14211aaa3: btr r11, 0x3f
    r11 = v18405;

    // 0x14211aab5: mov rax, qword ptr [rbp - 0xa8]
    rax = v16809;

    // 0x14211aad0: mov r8, rax
    r8 = v18563;

    // 0x14211aad3: mov rcx, rdx
    rcx = v18564;

    // 0x14211aae0: mov rax, rsi
    rax = v18547;

    // 0x14211aaec: add rax, r8
    rax = v18568;

    // 0x14211aafb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v17004;

    // 0x14211aaff: mov rdi, qword ptr [rbp - 0x48]
    rdi = v17213;

    // 0x14211ab14: add rdx, rax
    rdx = v18633;

    // 0x14211ab17: add rsi, rsi
    rsi = v18626;

    // 0x14211ab1a: mov rdi, rdx
    rdi = v18635;

    // 0x14211ab1d: sub rdx, rsi
    rdx = v18635;

    // 0x14211ab23: mov r8, rax
    r8 = v18591;

    // 0x14211ab46: mov rcx, rdi
    rcx = v18686;

    // 0x14211ab73: mov rbx, r8
    rbx = v18786;

    // 0x14211ab87: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16063;

    // 0x14211ab9b: imul rax, qword ptr [rbp - 0x38]
    rax = v18827;

    // 0x14211abcb: add rsi, rdx
    rsi = v18882;

    // 0x14211abdc: mov r12, qword ptr [rbp - 0xa0]
    r12 = v16794;

    // 0x14211abe3: mov rsi, r12
    rsi = v18915;

    // 0x14211abe6: xor rsi, rdx
    rsi = t240;

    // 0x14211abe9: imul rsi, rdx
    rsi = t241;

    // 0x14211abed: mov rcx, rsi
    rcx = v18926;

    // 0x14211abf0: shr rcx, 0x3c
    rcx = t242;

    // 0x14211abf4: mov rax, rsi
    rax = v18926;

    // 0x14211abf7: shr rax, 0x20
    rax = t243;

    // 0x14211abfb: shr rax, cl
    rax = t244;

    // 0x14211abfe: xor rax, rsi
    rax = t245;

    // 0x14211ac0b: mov r8, r12
    r8 = v18915;

    // 0x14211ac0e: xor r8, rsi
    r8 = t246;

    // 0x14211ac11: imul r8, rsi
    r8 = t247;

    // 0x14211ac15: mov rcx, r8
    rcx = v18973;

    // 0x14211ac18: shr rcx, 0x3c
    rcx = t248;

    // 0x14211ac1c: mov rdi, r8
    rdi = v18973;

    // 0x14211ac1f: shr rdi, 0x20
    rdi = t249;

    // 0x14211ac23: shr rdi, cl
    rdi = t250;

    // 0x14211ac26: imul rax, rdx
    rax = t251;

    // 0x14211ac2a: xor rdi, r8
    rdi = t252;

    // 0x14211ac2d: imul rdi, rsi
    rdi = t253;

    // 0x14211ac31: xor rdi, rax
    rdi = t254;

    // 0x14211ac3e: mov r8, r12
    r8 = v18915;

    // 0x14211ac41: xor r8, rdx
    r8 = t255;

    // 0x14211ac44: imul r8, rdx
    r8 = t256;

    // 0x14211ac48: mov rcx, r8
    rcx = v19035;

    // 0x14211ac4b: shr rcx, 0x3c
    rcx = t257;

    // 0x14211ac4f: mov r9, r8
    r9 = v19035;

    // 0x14211ac52: shr r9, 0x20
    r9 = t258;

    // 0x14211ac56: shr r9, cl
    r9 = t259;

    // 0x14211ac63: add rsi, rdi
    rsi = t260;

    // 0x14211ac66: xor r9, r8
    r9 = t261;

    // 0x14211ac69: imul r9, rdx
    r9 = t262;

    // 0x14211ac6d: xor r9, rax
    r9 = t263;

    // 0x14211ac7a: xor r8, r9
    r8 = t264;

    // 0x14211ac87: mov rdi, r12
    rdi = v18915;

    // 0x14211ac8a: xor rdi, rdx
    rdi = t265;

    // 0x14211ac8d: imul rdi, rdx
    rdi = t266;

    // 0x14211ac91: mov rcx, rdi
    rcx = v19112;

    // 0x14211ac94: shr rcx, 0x3c
    rcx = t267;

    // 0x14211ac98: mov r9, rdi
    r9 = v19112;

    // 0x14211ac9b: shr r9, 0x20
    r9 = t268;

    // 0x14211ac9f: shr r9, cl
    r9 = t269;

    // 0x14211aca2: xor r9, rdi
    r9 = t270;

    // 0x14211aca5: imul r9, rdx
    r9 = t271;

    // 0x14211aca9: xor r9, rax
    r9 = t272;

    // 0x14211acb6: xor rcx, r9
    rcx = t273;

    // 0x14211acb9: mov rdx, rbx
    rdx = v18793;

    // 0x14211acc4: add rdx, r11
    rdx = v18536;

    // 0x14211acc9: or rcx, r8
    rcx = t274;

    // 0x14211accc: sete dil
    rdi = t275;

    // 0x14211acda: mov r9, r12
    r9 = v18915;

    // 0x14211acdd: xor r9, r8
    r9 = t276;

    // 0x14211ace0: imul r9, r8
    r9 = t277;

    // 0x14211ace4: mov rcx, r9
    rcx = v19217;

    // 0x14211ace7: shr rcx, 0x3c
    rcx = t278;

    // 0x14211aceb: mov rbx, r9
    rbx = v19217;

    // 0x14211acee: shr rbx, 0x20
    rbx = t279;

    // 0x14211acf2: shr rbx, cl
    rbx = t280;

    // 0x14211acf5: xor rbx, r9
    rbx = t281;

    // 0x14211acf8: imul rbx, r8
    rbx = t282;

    // 0x14211acfc: xor rbx, rax
    rbx = t283;

    // 0x14211ad0f: sete r8b
    r8 = t284;

    // 0x14211ad13: and r8d, edi
    r8 = t285;

    // 0x14211ad16: imul r8, rsi
    r8 = t286;

    // 0x14211ad24: mov r10, qword ptr [rbp - 0x60]
    r10 = v17036;

    // 0x14211ad28: mov rdi, r10
    rdi = v19297;

    // 0x14211ad2b: xor rdi, rsi
    rdi = v19295;

    // 0x14211ad32: mov rcx, rdi
    rcx = v19308;

    // 0x14211ad39: mov rax, rdi
    rax = v19308;

    // 0x14211ad4d: mov r15, r10
    r15 = v19297;

    // 0x14211ad50: xor r15, r9
    r15 = v19337;

    // 0x14211ad57: mov rcx, r15
    rcx = v19348;

    // 0x14211ad5e: mov rbx, r15
    rbx = v19348;

    // 0x14211ad86: mov rax, rcx
    rax = v19408;

    // 0x14211ad97: mov rsi, r10
    rsi = v19297;

    // 0x14211ad9a: xor rsi, r9
    rsi = v19428;

    // 0x14211ada1: mov rcx, rsi
    rcx = v19439;

    // 0x14211ada8: mov rdi, rsi
    rdi = v19439;

    // 0x14211add7: sub rsi, r8
    rsi = t287;

    // 0x14211addf: mov rcx, rax
    rcx = v19415;

    // 0x14211adf3: mov rax, r10
    rax = v19297;

    // 0x14211adf6: xor rax, r15
    rax = v19531;

    // 0x14211adfd: mov rcx, rax
    rcx = v19542;

    // 0x14211ae04: mov r13, rax
    r13 = v19542;

    // 0x14211ae18: mov r9, qword ptr [rbp - 0x68]
    r9 = v17272;

    // 0x14211ae1c: mov r12, qword ptr [rbp - 0x20]
    r12 = v17964;

    // 0x14211ae24: mov rcx, qword ptr [rbp - 0x58]
    rcx = v18078;

    // 0x14211ae33: mov rax, qword ptr [rbp - 0x30]
    rax = v16160;

    // 0x14211ae5b: mov rdi, rcx
    rdi = v19654;

    // 0x14211ae6c: xor r10, rax
    r10 = v19674;

    // 0x14211ae73: mov rcx, r10
    rcx = v19683;

    // 0x14211ae7a: mov r9, r10
    r9 = v19683;

    // 0x14211ae92: add rsi, r8
    rsi = v19291;

    // 0x14211ae95: mov rax, r9
    rax = v19723;

    // 0x14211ae98: sub rax, rsi
    rax = t288;

    // 0x14211aea5: add r13, rax
    r13 = t289;

    // 0x14211aeb6: mov r14, qword ptr [rbp - 0xe8]
    r14 = v16319;

    // 0x14211aebd: mov rdx, r14
    rdx = v19775;

    // 0x14211aec0: xor rdx, rax
    rdx = t290;

    // 0x14211aec3: imul rdx, rax
    rdx = t291;

    // 0x14211aec7: mov rcx, rdx
    rcx = v19786;

    // 0x14211aeca: shr rcx, 0x3c
    rcx = t292;

    // 0x14211aece: mov r8, rdx
    r8 = v19786;

    // 0x14211aed1: shr r8, 0x20
    r8 = t293;

    // 0x14211aed5: shr r8, cl
    r8 = t294;

    // 0x14211aed8: add r13, rsi
    r13 = v19741;

    // 0x14211aedb: xor r8, rdx
    r8 = t295;

    // 0x14211aede: imul r8, rax
    r8 = t296;

    // 0x14211aeec: mov rdx, r14
    rdx = v19775;

    // 0x14211aeef: xor rdx, rax
    rdx = t297;

    // 0x14211aef2: imul rdx, rax
    rdx = t298;

    // 0x14211aef6: mov rcx, rdx
    rcx = v19845;

    // 0x14211aef9: shr rcx, 0x3c
    rcx = t299;

    // 0x14211aefd: mov rsi, rdx
    rsi = v19845;

    // 0x14211af00: shr rsi, 0x20
    rsi = t300;

    // 0x14211af04: shr rsi, cl
    rsi = t301;

    // 0x14211af07: xor rsi, rdx
    rsi = t302;

    // 0x14211af0a: imul rsi, rax
    rsi = t303;

    // 0x14211af0e: xor rsi, r8
    rsi = t304;

    // 0x14211af1b: xor rdx, rsi
    rdx = t305;

    // 0x14211af1e: mov rax, r14
    rax = v19775;

    // 0x14211af2b: xor rax, rdi
    rax = t306;

    // 0x14211af2e: imul rax, rdi
    rax = t307;

    // 0x14211af32: mov rcx, rax
    rcx = v19912;

    // 0x14211af35: shr rcx, 0x3c
    rcx = t308;

    // 0x14211af39: mov rsi, rax
    rsi = v19912;

    // 0x14211af3c: shr rsi, 0x20
    rsi = t309;

    // 0x14211af40: shr rsi, cl
    rsi = t310;

    // 0x14211af43: xor rsi, rax
    rsi = t311;

    // 0x14211af46: imul rsi, rdi
    rsi = t312;

    // 0x14211af4a: xor rsi, r8
    rsi = t313;

    // 0x14211af57: xor rcx, rsi
    rcx = t314;

    // 0x14211af5a: mov r9, qword ptr [rbp - 0x18]
    r9 = v16130;

    // 0x14211af61: mov r10, qword ptr [rbp - 0x70]
    r10 = v16889;

    // 0x14211af72: sub rax, r13
    rax = t315;

    // 0x14211af7d: or rcx, rdx
    rcx = t316;

    // 0x14211af80: sete dl
    rdx = t317;

    // 0x14211af8d: mov rdi, r14
    rdi = v19775;

    // 0x14211af90: xor rdi, rsi
    rdi = t318;

    // 0x14211af93: imul rdi, rsi
    rdi = t319;

    // 0x14211af97: mov rcx, rdi
    rcx = v20017;

    // 0x14211af9a: shr rcx, 0x3c
    rcx = t320;

    // 0x14211af9e: mov rbx, rdi
    rbx = v20017;

    // 0x14211afa1: shr rbx, 0x20
    rbx = t321;

    // 0x14211afa5: shr rbx, cl
    rbx = t322;

    // 0x14211afa8: and dl, r9b
    rdx = t323;

    // 0x14211afab: xor rbx, rdi
    rbx = t324;

    // 0x14211afae: imul rbx, rsi
    rbx = t325;

    // 0x14211afb2: xor rbx, r8
    rbx = t326;

    // 0x14211afcc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v18894;

    // 0x14211afd0: mov rcx, qword ptr [rcx + rsi]
    rcx = v19182;

    // 0x14211afdd: sete sil
    rsi = t327;

    // 0x14211afe6: mov rdi, rsi
    rdi = v20104;

    // 0x14211aff3: mov rbx, r14
    rbx = v19775;

    // 0x14211aff6: xor rbx, rsi
    rbx = t328;

    // 0x14211aff9: imul rbx, rsi
    rbx = t329;

    // 0x14211affd: mov rcx, rbx
    rcx = v20124;

    // 0x14211b000: shr rcx, 0x3c
    rcx = t330;

    // 0x14211b004: mov r9, rbx
    r9 = v20124;

    // 0x14211b007: shr r9, 0x20
    r9 = t331;

    // 0x14211b00b: shr r9, cl
    r9 = t332;

    // 0x14211b00e: xor r9, rbx
    r9 = t333;

    // 0x14211b011: imul r9, rsi
    r9 = t334;

    // 0x14211b015: xor r9, r8
    r9 = t335;

    // 0x14211b018: mov rcx, r9
    rcx = v20164;

    // 0x14211b01b: sub rcx, r13
    rcx = t336;

    // 0x14211b01e: sub rcx, rax
    rcx = v20173;

    // 0x14211b02b: add rsi, rcx
    rsi = t337;

    // 0x14211b038: mov rdx, r14
    rdx = v19775;

    // 0x14211b03b: xor rdx, r8
    rdx = t338;

    // 0x14211b03e: imul rdx, r8
    rdx = t339;

    // 0x14211b042: mov rcx, rdx
    rcx = v20210;

    // 0x14211b045: shr rcx, 0x3c
    rcx = t340;

    // 0x14211b049: mov r15, rdx
    r15 = v20210;

    // 0x14211b04c: shr r15, 0x20
    r15 = t341;

    // 0x14211b050: shr r15, cl
    r15 = t342;

    // 0x14211b053: xor r15, rdx
    r15 = t343;

    // 0x14211b056: imul r15, r8
    r15 = t344;

    // 0x14211b05a: xor r15, qword ptr [rbp - 0x100]
    r15 = t345;

    // 0x14211b06d: add rcx, r13
    rcx = v19815;

    // 0x14211b070: mov r8, r15
    r8 = v20250;

    // 0x14211b073: sub r8, r13
    r8 = t346;

    // 0x14211b076: sub r8, rax
    r8 = v20284;

    // 0x14211b079: sub r8, rsi
    r8 = v20292;

    // 0x14211b07c: mov rax, qword ptr [rbp - 0x28]
    rax = v16260;

    // 0x14211b090: sub rax, rcx
    rax = t347;

    // 0x14211b097: mov r10, rdx
    r10 = v20317;

    // 0x14211b09e: sub r8, rax
    r8 = v20300;

    // 0x14211b0ab: add rsi, r8
    rsi = t348;

    // 0x14211b0ae: add rcx, qword ptr [rbp - 0xb0]
    rcx = t349;

    // 0x14211b0b5: add rcx, rax
    rcx = v20364;

    // 0x14211b0c2: add rdx, rcx
    rdx = t350;

    // 0x14211b0c5: mov rax, qword ptr [rbp - 0x88]
    rax = v16598;

    // 0x14211b0d0: add rdx, rsi
    rdx = v20382;

    // 0x14211b0d7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v16794;

    // 0x14211b0de: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v16822;

    // 0x14211b0e5: sub rdx, rcx
    rdx = t351;

    // 0x14211b0e8: mov r13, rdi
    r13 = v20111;

    // 0x14211b0eb: mov rdi, r12
    rdi = v19991;

    // 0x14211b0f2: or r13, r12
    r13 = v19991;

    // 0x14211b103: imul rsi, rcx
    rsi = t352;

    // 0x14211b107: sub rsi, rdx
    rsi = v20455;

    // 0x14211b10e: add rsi, rdx
    rsi = v20449;

    // 0x14211b111: add rcx, rsi
    rcx = v20415;

    // 0x14211b11b: add rsi, rcx
    rsi = v20479;

    // 0x14211b128: imul rax, qword ptr [rbp - 0x108]
    rax = v20507;

    // 0x14211b150: mov r8, qword ptr [rbp - 0xa8]
    r8 = v16809;

    // 0x14211b157: sub rax, r8
    rax = v20529;

    // 0x14211b15a: mov r10, qword ptr [rbp - 0x80]
    r10 = v16488;

    // 0x14211b166: sub r11, rdx
    r11 = v18536;

    // 0x14211b169: mov rbx, qword ptr [rbp - 0x10]
    rbx = v19654;

    // 0x14211b171: add rdx, r11
    rdx = v20561;

    // 0x14211b174: add r11, rax
    r11 = v20545;

    // 0x14211b17a: mov r12, r11
    r12 = v20581;

    // 0x14211b17d: sub r12, r8
    r12 = v20589;

    // 0x14211b18a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v18786;

    // 0x14211b192: add rcx, r12
    rcx = v20601;

    // 0x14211b195: add rax, r12
    rax = v20603;

    // 0x14211b1aa: add rdx, rcx
    rdx = v20629;

    // 0x14211b1ad: sub rax, rcx
    rax = v20615;

    // 0x14211b1b0: sub r11, rcx
    r11 = v20581;

    // 0x14211b1b8: add rdx, rax
    rdx = v20657;

    // 0x14211b1bb: sub r11, rax
    r11 = v20649;

    // 0x14211b1be: add r12, r11
    r12 = v20669;

    // 0x14211b1c1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v20317;

    // 0x14211b1c9: add rdx, r12
    rdx = v20687;

    // 0x14211b1cc: sub r11, r12
    r11 = v20669;

    // 0x14211b1cf: mov r12, qword ptr [rbp - 0x88]
    r12 = v16598;

    // 0x14211b1da: add r11, rdx
    r11 = v20691;

    // 0x14211b1eb: mov rdx, qword ptr [rbp - 0x110]
    rdx = v16861;

    // 0x14211b1f2: sub rax, rdx
    rax = v20723;

    // 0x14211b202: mov rax, rbx
    rax = v20559;

    // 0x14211b205: or rax, r10
    rax = v20543;

    // 0x14211b20c: add rax, rdx
    rax = v20730;

    // 0x14211b20f: mov r10, qword ptr [rbp - 0x118]
    r10 = v16835;

    // 0x14211b216: sub r10, rax
    r10 = v20771;

    // 0x14211b21d: mov r8, qword ptr [rbp - 0x60]
    r8 = v20085;

    // 0x14211b221: mov rcx, r8
    rcx = v20785;

    // 0x14211b224: sub rcx, rax
    rcx = v20787;

    // 0x14211b227: sub rcx, r10
    rcx = v20789;

    // 0x14211b22a: add r10, rax
    r10 = v20763;

    // 0x14211b22d: mov rax, r12
    rax = v20707;

    // 0x14211b230: or rax, rdi
    rax = v20685;

    // 0x14211b237: add r10, rcx
    r10 = v20822;

    // 0x14211b23a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v19630;

    // 0x14211b242: mov rdi, qword ptr [rbp - 0x120]
    rdi = v16848;

    // 0x14211b24c: mov r12, r8
    r12 = v20785;

    // 0x14211b25b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v15941;

    // 0x14211b262: mov rcx, qword ptr [rbp - 0x18]
    rcx = v20396;

    // 0x14211b26d: mov rcx, qword ptr [rbp - 0x130]
    rcx = v16695;

    // 0x14211b27f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v16710;

    // 0x14211b29b: setne cl
    rcx = t353;

    // 0x14211b29e: or rax, r13
    rax = v20442;

    // 0x14211b2a1: or cl, bl
    rcx = t353;

    // 0x14211b2a3: and cl, dl
    rcx = t353;

    // 0x14211b2a8: or rax, rcx
    rax = v20981;

    // 0x14211b2ab: imul rax, rdi
    rax = v20845;

    // 0x14211b2b9: mov rax, qword ptr [rbp - 0x138]
    rax = v16741;

    // 0x14211b2d5: mov r11, qword ptr [rbp - 0x10]
    r11 = v19654;

    // 0x14211b2dd: sub r9, rax
    r9 = v20164;

    // 0x14211b2ea: add rcx, r9
    rcx = t354;

    // 0x14211b2ed: mov rsi, qword ptr [rbp - 0x30]
    rsi = v20111;

    // 0x14211b2f5: add rcx, rax
    rcx = v21038;

    // 0x14211b302: sub rax, rcx
    rax = v21074;

    // 0x14211b305: mov r9, qword ptr [rbp - 0x28]
    r9 = v20317;

    // 0x14211b30d: sub r15, rcx
    r15 = v20250;

    // 0x14211b310: sub r15, rax
    r15 = v21090;

    // 0x14211b31d: add rdx, r15
    rdx = t355;

    // 0x14211b320: add rcx, qword ptr [rbp - 0xb0]
    rcx = v16781;

    // 0x14211b327: add rcx, rax
    rcx = v21116;

    // 0x14211b337: mov r10, qword ptr [rbp - 0x88]
    r10 = v16598;

    // 0x14211b342: add rax, rdx
    rax = v21134;

    // 0x14211b36c: add rax, rdi
    rax = v21181;

    // 0x14211b373: sub rdi, rax
    rdi = v21177;

    // 0x14211b380: add rcx, rdi
    rcx = v21203;

    // 0x14211b388: sub rdi, rcx
    rdi = v21195;

    // 0x14211b395: add rdx, rdi
    rdx = v21225;

    // 0x14211b39c: sub rdi, rdx
    rdi = v21217;

    // 0x14211b3a9: add rsi, rdi
    rsi = v21247;

    // 0x14211b3b0: sub rdi, rsi
    rdi = v21239;

    // 0x14211b3b3: mov r9, rdi
    r9 = v21261;

    // 0x14211b3c0: add rdi, r9
    rdi = v21271;

    // 0x14211b3c7: add rax, qword ptr [rbp - 0x140]
    rax = v16762;

    // 0x14211b3ce: add rax, rcx
    rax = v21285;

    // 0x14211b3d1: add rax, rdx
    rax = v21293;

    // 0x14211b3d4: add rax, rsi
    rax = v21301;

    // 0x14211b3d7: add rax, rdi
    rax = v21309;

    // 0x14211b3e7: add rcx, qword ptr [rbp - 0x18]
    rcx = t356;

    // 0x14211b3eb: mov r12, r8
    r12 = v20873;

    // 0x14211b3f5: pop rbp
    rbp = v15124;

    // 0x14044124e: mov rsp, r12
    rsp = v21343;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v20499;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13607;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v20899;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v20523;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v20923;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20713;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v20826;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v20994;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14710;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v21013;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044125e: ret
    rsp = 0x7fff001ff1f0;

    // 0x140414449: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x14041444e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t357;
    *(uint8_t*)0x7fff001fee4e = t358;
    *(uint8_t*)0x7fff001fee4d = t359;
    *(uint8_t*)0x7fff001fee4c = t360;
    *(uint8_t*)0x7fff001fee4b = t361;
    *(uint8_t*)0x7fff001fee4a = t362;
    *(uint8_t*)0x7fff001fee49 = t363;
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
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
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
    *(uint8_t*)0x7fff001fee97 = t371;
    *(uint8_t*)0x7fff001fee96 = t372;
    *(uint8_t*)0x7fff001fee95 = t373;
    *(uint8_t*)0x7fff001fee94 = t374;
    *(uint8_t*)0x7fff001fee93 = t375;
    *(uint8_t*)0x7fff001fee92 = t376;
    *(uint8_t*)0x7fff001fee91 = t377;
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
    *(uint8_t*)0x7fff001feecf = t378;
    *(uint8_t*)0x7fff001feece = t379;
    *(uint8_t*)0x7fff001feecd = t380;
    *(uint8_t*)0x7fff001feecc = t381;
    *(uint8_t*)0x7fff001feecb = t382;
    *(uint8_t*)0x7fff001feeca = t383;
    *(uint8_t*)0x7fff001feec9 = t384;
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
    *(uint8_t*)0x7fff001fee27 = t385;
    *(uint8_t*)0x7fff001fee26 = t386;
    *(uint8_t*)0x7fff001fee25 = t387;
    *(uint8_t*)0x7fff001fee24 = t388;
    *(uint8_t*)0x7fff001fee23 = t389;
    *(uint8_t*)0x7fff001fee22 = t390;
    *(uint8_t*)0x7fff001fee21 = t391;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t392;
    *(uint8_t*)0x7fff001fef2e = t393;
    *(uint8_t*)0x7fff001fef2d = t394;
    *(uint8_t*)0x7fff001fef2c = t395;
    *(uint8_t*)0x7fff001fef2b = t396;
    *(uint8_t*)0x7fff001fef2a = t397;
    *(uint8_t*)0x7fff001fef29 = t398;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t399;
    *(uint8_t*)0x7fff001fef3e = t400;
    *(uint8_t*)0x7fff001fef3d = t401;
    *(uint8_t*)0x7fff001fef3c = t402;
    *(uint8_t*)0x7fff001fef3b = t403;
    *(uint8_t*)0x7fff001fef3a = t404;
    *(uint8_t*)0x7fff001fef39 = t405;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t406;
    *(uint8_t*)0x7fff001fef46 = t407;
    *(uint8_t*)0x7fff001fef45 = t408;
    *(uint8_t*)0x7fff001fef44 = t409;
    *(uint8_t*)0x7fff001fef43 = t410;
    *(uint8_t*)0x7fff001fef42 = t411;
    *(uint8_t*)0x7fff001fef41 = t412;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t413;
    *(uint8_t*)0x7fff001fef66 = t414;
    *(uint8_t*)0x7fff001fef65 = t415;
    *(uint8_t*)0x7fff001fef64 = t416;
    *(uint8_t*)0x7fff001fef63 = t417;
    *(uint8_t*)0x7fff001fef62 = t418;
    *(uint8_t*)0x7fff001fef61 = t419;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t420;
    *(uint8_t*)0x7fff001fef96 = t421;
    *(uint8_t*)0x7fff001fef95 = t422;
    *(uint8_t*)0x7fff001fef94 = t423;
    *(uint8_t*)0x7fff001fef93 = t424;
    *(uint8_t*)0x7fff001fef92 = t425;
    *(uint8_t*)0x7fff001fef91 = t426;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t427;
    *(uint8_t*)0x7fff001fef9e = t428;
    *(uint8_t*)0x7fff001fef9d = t429;
    *(uint8_t*)0x7fff001fef9c = t430;
    *(uint8_t*)0x7fff001fef9b = t431;
    *(uint8_t*)0x7fff001fef9a = t432;
    *(uint8_t*)0x7fff001fef99 = t433;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140414458: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14119be04: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14119be15: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141123e86: push rbp
    *(uint8_t*)0x7fff001fee37 = t413;
    *(uint8_t*)0x7fff001fee36 = t414;
    *(uint8_t*)0x7fff001fee35 = t415;
    *(uint8_t*)0x7fff001fee34 = t416;
    *(uint8_t*)0x7fff001fee33 = t417;
    *(uint8_t*)0x7fff001fee32 = t418;
    *(uint8_t*)0x7fff001fee31 = t419;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141123ec3: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2809;

    // 0x141123f6b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2938;

    // 0x141123fbd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141123fce: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3126;

    // 0x141123fe0: cmp r13, r9
    *(bytes<0>*)<sym> = 0xfd49e377010069f1;

    // 0x141123ff4: cmp r13, r9
    *(bytes<0>*)<sym> = 0xfd49e377010069f2;

    // 0x141123ffb: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3179;

    // 0x141124009: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1411240b7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3355;

    // 0x141124127: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141124134: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3562;

    // 0x141124151: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa7218723642bddff;

    // 0x141124165: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa7218723642bde00;

    // 0x14112416c: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3512;

    // 0x141124176: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3632;

    // 0x141124181: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t441;
    *(uint8_t*)0x7fff001fed46 = t442;
    *(uint8_t*)0x7fff001fed45 = t443;
    *(uint8_t*)0x7fff001fed44 = t444;
    *(uint8_t*)0x7fff001fed43 = t445;
    *(uint8_t*)0x7fff001fed42 = t446;
    *(uint8_t*)0x7fff001fed41 = t447;
    *(uint64_t*)0x7fff001fed40 = v3645;

    // 0x14112418c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t448;
    *(uint8_t*)0x7fff001fed9e = t449;
    *(uint8_t*)0x7fff001fed9d = t450;
    *(uint8_t*)0x7fff001fed9c = t451;
    *(uint8_t*)0x7fff001fed9b = t452;
    *(uint8_t*)0x7fff001fed9a = t453;
    *(uint8_t*)0x7fff001fed99 = t454;
    *(uint64_t*)0x7fff001fed98 = v3658;

    // 0x141124197: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3671;

    // 0x14112419f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t455;
    *(uint8_t*)0x7fff001fed2e = t456;
    *(uint8_t*)0x7fff001fed2d = t457;
    *(uint8_t*)0x7fff001fed2c = t458;
    *(uint8_t*)0x7fff001fed2b = t459;
    *(uint8_t*)0x7fff001fed2a = t460;
    *(uint8_t*)0x7fff001fed29 = t461;
    *(uint64_t*)0x7fff001fed28 = v3684;

    // 0x1411241ad: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3697;

    // 0x1411241bb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t462;
    *(uint8_t*)0x7fff001fed96 = t463;
    *(uint8_t*)0x7fff001fed95 = t464;
    *(uint8_t*)0x7fff001fed94 = t465;
    *(uint8_t*)0x7fff001fed93 = t466;
    *(uint8_t*)0x7fff001fed92 = t467;
    *(uint8_t*)0x7fff001fed91 = t468;
    *(uint64_t*)0x7fff001fed90 = v3710;

    // 0x1411241c9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t469;
    *(uint8_t*)0x7fff001fed86 = t470;
    *(uint8_t*)0x7fff001fed85 = t471;
    *(uint8_t*)0x7fff001fed84 = t472;
    *(uint8_t*)0x7fff001fed83 = t473;
    *(uint8_t*)0x7fff001fed82 = t474;
    *(uint8_t*)0x7fff001fed81 = t475;
    *(uint64_t*)0x7fff001fed80 = v3723;

    // 0x1411241d7: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t476;
    *(uint8_t*)0x7fff001fed8e = t477;
    *(uint8_t*)0x7fff001fed8d = t478;
    *(uint8_t*)0x7fff001fed8c = t479;
    *(uint8_t*)0x7fff001fed8b = t480;
    *(uint8_t*)0x7fff001fed8a = t481;
    *(uint8_t*)0x7fff001fed89 = t482;
    *(uint64_t*)0x7fff001fed88 = v3736;

    // 0x1411241e5: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t483;
    *(uint8_t*)0x7fff001fed0e = t484;
    *(uint8_t*)0x7fff001fed0d = t485;
    *(uint8_t*)0x7fff001fed0c = t486;
    *(uint8_t*)0x7fff001fed0b = t487;
    *(uint8_t*)0x7fff001fed0a = t488;
    *(uint8_t*)0x7fff001fed09 = t489;
    *(uint64_t*)0x7fff001fed08 = v3749;

    // 0x1411241f3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t490;
    *(uint8_t*)0x7fff001fed36 = t491;
    *(uint8_t*)0x7fff001fed35 = t492;
    *(uint8_t*)0x7fff001fed34 = t493;
    *(uint8_t*)0x7fff001fed33 = t494;
    *(uint8_t*)0x7fff001fed32 = t495;
    *(uint8_t*)0x7fff001fed31 = t496;
    *(uint64_t*)0x7fff001fed30 = v3762;

    // 0x141124201: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t497;
    *(uint8_t*)0x7fff001fed26 = t498;
    *(uint8_t*)0x7fff001fed25 = t499;
    *(uint8_t*)0x7fff001fed24 = t500;
    *(uint8_t*)0x7fff001fed23 = t501;
    *(uint8_t*)0x7fff001fed22 = t502;
    *(uint8_t*)0x7fff001fed21 = t503;
    *(uint64_t*)0x7fff001fed20 = v3775;

    // 0x14112420f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t504;
    *(uint8_t*)0x7fff001fedbe = t505;
    *(uint8_t*)0x7fff001fedbd = t506;
    *(uint8_t*)0x7fff001fedbc = t507;
    *(uint8_t*)0x7fff001fedbb = t508;
    *(uint8_t*)0x7fff001fedba = t509;
    *(uint8_t*)0x7fff001fedb9 = t510;
    *(uint64_t*)0x7fff001fedb8 = v3788;

    // 0x14112421d: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001fed07 = t476;
    *(uint8_t*)0x7fff001fed06 = t477;
    *(uint8_t*)0x7fff001fed05 = t478;
    *(uint8_t*)0x7fff001fed04 = t479;
    *(uint8_t*)0x7fff001fed03 = t480;
    *(uint8_t*)0x7fff001fed02 = t481;
    *(uint8_t*)0x7fff001fed01 = t482;
    *(uint64_t*)0x7fff001fed00 = v3736;

    // 0x1411242d8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3961;

    // 0x141124339: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112434a: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4165;

    // 0x141124378: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x141124394: cmp r9, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411243c0: mov dword ptr [rdx + r12], ecx
    *(uint32_t*)0x7fff001fecf8 = 0x89d2fdb0;

    // 0x1411244b9: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4316;

    // 0x1411245ec: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3619;

    // 0x141124633: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v5036;

    // 0x1411246ec: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x1411246f3: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5256;

    // 0x1411246fd: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v5276;

    // 0x14112472b: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t511;
    *(uint8_t*)0x7fff001fed1e = t512;
    *(uint8_t*)0x7fff001fed1d = t513;
    *(uint8_t*)0x7fff001fed1c = t514;
    *(uint8_t*)0x7fff001fed1b = t515;
    *(uint8_t*)0x7fff001fed1a = t516;
    *(uint8_t*)0x7fff001fed19 = t517;
    *(uint64_t*)0x7fff001fed18 = v5321;

    // 0x141124735: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t518;
    *(uint8_t*)0x7fff001fed3e = t519;
    *(uint8_t*)0x7fff001fed3d = t520;
    *(uint8_t*)0x7fff001fed3c = t521;
    *(uint8_t*)0x7fff001fed3b = t522;
    *(uint8_t*)0x7fff001fed3a = t523;
    *(uint8_t*)0x7fff001fed39 = t524;
    *(uint64_t*)0x7fff001fed38 = v5336;

    // 0x14112473f: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t525;
    *(uint8_t*)0x7fff001fee1e = t526;
    *(uint8_t*)0x7fff001fee1d = t527;
    *(uint8_t*)0x7fff001fee1c = t528;
    *(uint8_t*)0x7fff001fee1b = t529;
    *(uint8_t*)0x7fff001fee1a = t530;
    *(uint8_t*)0x7fff001fee19 = t531;
    *(uint64_t*)0x7fff001fee18 = v5355;

    // 0x14112478b: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed00 = v4971;

    // 0x1411247a5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x47510bc7f0cfb0fe;

    // 0x1411247d8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5538;

    // 0x141124866: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5714;

    // 0x14112488a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdd4bda24748c0d36;

    // 0x1411248cf: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfc8fee79afa311b5;

    // 0x14112490e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa0d93e76426635bb;

    // 0x141124920: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5935;

    // 0x141124956: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v6006;

    // 0x14112499f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6094;

    // 0x1411249ae: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v6123;

    // 0x141124ae6: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6479;

    // 0x141124b36: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v6574;

    // 0x141124b80: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v6690;

    // 0x141124be6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6821;

    // 0x141124c2e: mov qword ptr [rax], r14
    *(uint64_t*)0x7fff001fee40 = v6690;

    // 0x141124c31: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
    *(uint64_t*)0x7fff001fee48 = v6945;

    // 0x141124c4c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6993;

    // 0x141124ca5: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t539;
    *(uint8_t*)0x7fff001fee76 = t540;
    *(uint8_t*)0x7fff001fee75 = t541;
    *(uint8_t*)0x7fff001fee74 = t542;
    *(uint8_t*)0x7fff001fee73 = t543;
    *(uint8_t*)0x7fff001fee72 = t544;
    *(uint8_t*)0x7fff001fee71 = t545;
    *(uint64_t*)0x7fff001fee70 = v7139;

    // 0x141124ccc: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v6514;

    // 0x141124cda: mov qword ptr [r14 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v7235;

    // 0x141124d39: or r14d, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x141124d3c: cmp r11, r9
    *(bytes<0>*)<sym> = t547;

    // 0x141124d3f: adc r10d, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x141124d45: cmp r11, rdi
    *(bytes<0>*)<sym> = t549;

    // 0x141124d48: sbb r10d, r14d
    *(bytes<0>*)<sym> = t550;

    // 0x141124d7e: or ebx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x141124d80: cmp r8, rdi
    *(bytes<0>*)<sym> = t552;

    // 0x141124d83: adc r12d, eax
    *(bytes<0>*)<sym> = t553;

    // 0x141124d89: cmp r8, rsi
    *(bytes<0>*)<sym> = t554;

    // 0x141124d8c: sbb r12d, ebx
    *(bytes<0>*)<sym> = t555;

    // 0x141124d96: mov qword ptr [r8 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t556;
    *(uint8_t*)0x7fff001fee96 = t557;
    *(uint8_t*)0x7fff001fee95 = t558;
    *(uint8_t*)0x7fff001fee94 = t559;
    *(uint8_t*)0x7fff001fee93 = t560;
    *(uint8_t*)0x7fff001fee92 = t561;
    *(uint8_t*)0x7fff001fee91 = t562;
    *(uint64_t*)0x7fff001fee90 = v7314;

    // 0x141124dca: mov qword ptr [r8 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t563;
    *(uint8_t*)0x7fff001fef2e = t564;
    *(uint8_t*)0x7fff001fef2d = t565;
    *(uint8_t*)0x7fff001fef2c = t566;
    *(uint8_t*)0x7fff001fef2b = t567;
    *(uint8_t*)0x7fff001fef2a = t568;
    *(uint8_t*)0x7fff001fef29 = t569;
    *(uint64_t*)0x7fff001fef28 = v7605;

    // 0x141124e44: mov qword ptr [r8 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7693;

    // 0x141124ef5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7927;

    // 0x141124f48: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v8049;

    // 0x141124feb: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v8195;

    // 0x141125012: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8236;

    // 0x14112502d: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v8269;

    // 0x14112503a: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v8167;

    // 0x141125058: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v8175;

    // 0x141125065: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t570;
    *(uint8_t*)0x7fff001fee1e = t571;
    *(uint8_t*)0x7fff001fee1d = t572;
    *(uint8_t*)0x7fff001fee1c = t573;
    *(uint8_t*)0x7fff001fee1b = t574;
    *(uint8_t*)0x7fff001fee1a = t575;
    *(uint8_t*)0x7fff001fee19 = t576;
    *(uint64_t*)0x7fff001fee18 = v8371;

    // 0x14112506d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8390;

    // 0x1411250bd: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8487;

    // 0x141125105: or qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8574;

    // 0x141125111: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8594;

    // 0x141125124: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8627;

    // 0x14112517a: mov qword ptr [rdx + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v8745;

    // 0x141125181: mov qword ptr [rdx + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t577;
    *(uint8_t*)0x7fff001fef46 = t578;
    *(uint8_t*)0x7fff001fef45 = t579;
    *(uint8_t*)0x7fff001fef44 = t580;
    *(uint8_t*)0x7fff001fef43 = t581;
    *(uint8_t*)0x7fff001fef42 = t582;
    *(uint8_t*)0x7fff001fef41 = t583;
    *(uint64_t*)0x7fff001fef40 = v7983;

    // 0x1411251ee: mov qword ptr [rdx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t584;
    *(uint8_t*)0x7fff001fef66 = t585;
    *(uint8_t*)0x7fff001fef65 = t586;
    *(uint8_t*)0x7fff001fef64 = t587;
    *(uint8_t*)0x7fff001fef63 = t588;
    *(uint8_t*)0x7fff001fef62 = t589;
    *(uint8_t*)0x7fff001fef61 = t590;
    *(uint64_t*)0x7fff001fef60 = v8888;

    // 0x141125212: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t591;
    *(uint8_t*)0x7fff001fefb6 = t592;
    *(uint8_t*)0x7fff001fefb5 = t593;
    *(uint8_t*)0x7fff001fefb4 = t594;
    *(uint8_t*)0x7fff001fefb3 = t595;
    *(uint8_t*)0x7fff001fefb2 = t596;
    *(uint8_t*)0x7fff001fefb1 = t597;
    *(uint64_t*)0x7fff001fefb0 = v8947;

    // 0x141125233: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8992;

    // 0x140bb4f4c: push rbp
    *(uint8_t*)0x7fff001fee37 = t598;
    *(uint8_t*)0x7fff001fee36 = t599;
    *(uint8_t*)0x7fff001fee35 = t600;
    *(uint8_t*)0x7fff001fee34 = t601;
    *(uint8_t*)0x7fff001fee33 = t602;
    *(uint8_t*)0x7fff001fee32 = t603;
    *(uint8_t*)0x7fff001fee31 = t604;
    *(uint64_t*)0x7fff001fee30 = v9101;

    // 0x140bb4f5b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x6;
    *(uint8_t*)0x7fff001fed76 = 0xfe;
    *(uint8_t*)0x7fff001fed75 = 0xda;
    *(uint8_t*)0x7fff001fed74 = 0xae;
    *(uint8_t*)0x7fff001fed73 = 0x3b;
    *(uint8_t*)0x7fff001fed72 = 0x3e;
    *(uint8_t*)0x7fff001fed71 = 0x13;
    *(uint64_t*)0x7fff001fed70 = v9128;

    // 0x140bb4f83: cmp r10, rax
    *(bytes<0>*)<sym> = 0xead48cf09296a602;

    // 0x140bb4f96: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2b5f0108e5d67168;

    // 0x140bb4fb2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2b5f0108e5d67167;

    // 0x140bb5010: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t605;
    *(uint8_t*)0x7fff001fede6 = t606;
    *(uint8_t*)0x7fff001fede5 = t607;
    *(uint8_t*)0x7fff001fede4 = t608;
    *(uint8_t*)0x7fff001fede3 = t609;
    *(uint8_t*)0x7fff001fede2 = t610;
    *(uint8_t*)0x7fff001fede1 = t611;
    *(uint64_t*)0x7fff001fede0 = v9292;

    // 0x140bb5019: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t612;
    *(uint8_t*)0x7fff001fedf6 = t613;
    *(uint8_t*)0x7fff001fedf5 = t614;
    *(uint8_t*)0x7fff001fedf4 = t615;
    *(uint8_t*)0x7fff001fedf3 = t616;
    *(uint8_t*)0x7fff001fedf2 = t617;
    *(uint8_t*)0x7fff001fedf1 = t618;
    *(uint64_t*)0x7fff001fedf0 = v9305;

    // 0x140bb5022: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v9318;

    // 0x140bb502b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t619;
    *(uint8_t*)0x7fff001fed8e = t620;
    *(uint8_t*)0x7fff001fed8d = t621;
    *(uint8_t*)0x7fff001fed8c = t622;
    *(uint8_t*)0x7fff001fed8b = t623;
    *(uint8_t*)0x7fff001fed8a = t624;
    *(uint8_t*)0x7fff001fed89 = t625;
    *(uint64_t*)0x7fff001fed88 = v9331;

    // 0x140bb503a: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t626;
    *(uint8_t*)0x7fff001fedfe = t627;
    *(uint8_t*)0x7fff001fedfd = t628;
    *(uint8_t*)0x7fff001fedfc = t629;
    *(uint8_t*)0x7fff001fedfb = t630;
    *(uint8_t*)0x7fff001fedfa = t631;
    *(uint8_t*)0x7fff001fedf9 = t632;
    *(uint64_t*)0x7fff001fedf8 = v9344;

    // 0x140bb504e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t633;
    *(uint8_t*)0x7fff001feda6 = t634;
    *(uint8_t*)0x7fff001feda5 = t635;
    *(uint8_t*)0x7fff001feda4 = t636;
    *(uint8_t*)0x7fff001feda3 = t637;
    *(uint8_t*)0x7fff001feda2 = t638;
    *(uint8_t*)0x7fff001feda1 = t639;
    *(uint64_t*)0x7fff001feda0 = v9359;

    // 0x140bb5065: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9374;

    // 0x140bb5074: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t640;
    *(uint8_t*)0x7fff001fecde = t641;
    *(uint8_t*)0x7fff001fecdd = t642;
    *(uint8_t*)0x7fff001fecdc = t643;
    *(uint8_t*)0x7fff001fecdb = t644;
    *(uint8_t*)0x7fff001fecda = t645;
    *(uint8_t*)0x7fff001fecd9 = t646;
    *(uint64_t*)0x7fff001fecd8 = v9387;

    // 0x140bb5083: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t647;
    *(uint8_t*)0x7fff001fecd6 = t648;
    *(uint8_t*)0x7fff001fecd5 = t649;
    *(uint8_t*)0x7fff001fecd4 = t650;
    *(uint8_t*)0x7fff001fecd3 = t651;
    *(uint8_t*)0x7fff001fecd2 = t652;
    *(uint8_t*)0x7fff001fecd1 = t653;
    *(uint64_t*)0x7fff001fecd0 = v9400;

    // 0x140bb5092: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t654;
    *(uint8_t*)0x7fff001fed5e = t655;
    *(uint8_t*)0x7fff001fed5d = t656;
    *(uint8_t*)0x7fff001fed5c = t657;
    *(uint8_t*)0x7fff001fed5b = t658;
    *(uint8_t*)0x7fff001fed5a = t659;
    *(uint8_t*)0x7fff001fed59 = t660;
    *(uint64_t*)0x7fff001fed58 = v9413;

    // 0x140bb50a1: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t661;
    *(uint8_t*)0x7fff001fedee = t662;
    *(uint8_t*)0x7fff001feded = t663;
    *(uint8_t*)0x7fff001fedec = t664;
    *(uint8_t*)0x7fff001fedeb = t665;
    *(uint8_t*)0x7fff001fedea = t666;
    *(uint8_t*)0x7fff001fede9 = t667;
    *(uint64_t*)0x7fff001fede8 = v9426;

    // 0x140bb50ad: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t668;
    *(uint8_t*)0x7fff001fed4e = t669;
    *(uint8_t*)0x7fff001fed4d = t670;
    *(uint8_t*)0x7fff001fed4c = t671;
    *(uint8_t*)0x7fff001fed4b = t672;
    *(uint8_t*)0x7fff001fed4a = t673;
    *(uint8_t*)0x7fff001fed49 = t674;
    *(uint64_t*)0x7fff001fed48 = v9439;

    // 0x140bb50be: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001ff1a0 = v9284;

    // 0x140bb50fa: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9516;

    // 0x140bb5139: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9580;

    // 0x140bb5178: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v9644;

    // 0x140bb51b7: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9708;

    // 0x140bb51f6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9772;

    // 0x140bb5246: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v9844;

    // 0x140bb525d: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v9192;

    // 0x140bb52a7: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v9357;

    // 0x140bb52b1: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v9217;

    // 0x140bb52bc: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v10010;

    // 0x140bb52ed: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v9190;

    // 0x140bb5315: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v10134;

    // 0x140bb5346: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8c9287245ad20078;

    // 0x140bb534f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10201;

    // 0x140bb5360: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x65;
    *(uint8_t*)0x7fff001fed9e = 0xf0;
    *(uint8_t*)0x7fff001fed9d = 0xb5;
    *(uint8_t*)0x7fff001fed9c = 0xfd;
    *(uint8_t*)0x7fff001fed9b = 0xdc;
    *(uint8_t*)0x7fff001fed9a = 0xac;
    *(uint8_t*)0x7fff001fed99 = 0xd6;
    *(uint64_t*)0x7fff001fed98 = v9141;

    // 0x140bb5387: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x1f;
    *(uint8_t*)0x7fff001fed0e = 0xb9;
    *(uint8_t*)0x7fff001fed0d = 0x10;
    *(uint8_t*)0x7fff001fed0c = 0xf8;
    *(uint8_t*)0x7fff001fed0b = 0x3;
    *(uint8_t*)0x7fff001fed0a = 0x9b;
    *(uint8_t*)0x7fff001fed09 = 0x6d;
    *(uint64_t*)0x7fff001fed08 = v10282;

    // 0x140bb5396: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v9372;

    // 0x140bb53b4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10341;

    // 0x140bb53bf: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v10359;

    // 0x140bb53ce: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10381;

    // 0x140bb53d5: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v9091;

    // 0x140bb543a: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb5441: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb5467: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb547a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb54c0: cmp qword ptr [rbp - 0x20], r14
    *(bytes<0>*)<sym> = v10381;

    // 0x140bb54c7: cmp r10, r14
    *(bytes<0>*)<sym> = v10445;

    // 0x140bb54dc: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb54e9: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb551b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xa8;
    *(uint8_t*)0x7fff001fed1e = 0x38;
    *(uint8_t*)0x7fff001fed1d = 0xa0;
    *(uint8_t*)0x7fff001fed1c = 0x25;
    *(uint8_t*)0x7fff001fed1b = 0xb5;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0x7b;
    *(uint64_t*)0x7fff001fed18 = v10918;

    // 0x140bb5555: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x32;
    *(uint8_t*)0x7fff001fed26 = 0xdd;
    *(uint8_t*)0x7fff001fed25 = 0xaa;
    *(uint8_t*)0x7fff001fed24 = 0xc9;
    *(uint8_t*)0x7fff001fed23 = 0xae;
    *(uint8_t*)0x7fff001fed22 = 0x1c;
    *(uint8_t*)0x7fff001fed21 = 0xf2;
    *(uint64_t*)0x7fff001fed20 = v10980;

    // 0x140bb5639: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xf9;
    *(uint8_t*)0x7fff001fed16 = 0x51;
    *(uint8_t*)0x7fff001fed15 = 0x54;
    *(uint8_t*)0x7fff001fed14 = 0x58;
    *(uint8_t*)0x7fff001fed13 = 0xb2;
    *(uint8_t*)0x7fff001fed12 = 0x4;
    *(uint8_t*)0x7fff001fed11 = 0x91;
    *(uint64_t*)0x7fff001fed10 = v11241;

    // 0x140bb568e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8ae9eba5405c6545;

    // 0x140bb569e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11357;

    // 0x140bb573c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v11532;

    // 0x140bb5757: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x97;
    *(uint8_t*)0x7fff001fed3e = 0x71;
    *(uint8_t*)0x7fff001fed3d = 0xa6;
    *(uint8_t*)0x7fff001fed3c = 0xcc;
    *(uint8_t*)0x7fff001fed3b = 0x51;
    *(uint8_t*)0x7fff001fed3a = 0x3d;
    *(uint8_t*)0x7fff001fed39 = 0xd5;
    *(uint64_t*)0x7fff001fed38 = v11572;

    // 0x140bb5773: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11600;

    // 0x140bb57d2: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xf1;
    *(uint8_t*)0x7fff001fed46 = 0xfd;
    *(uint8_t*)0x7fff001fed45 = 0xf3;
    *(uint8_t*)0x7fff001fed44 = 0x65;
    *(uint8_t*)0x7fff001fed43 = 0x7;
    *(uint8_t*)0x7fff001fed42 = 0xf4;
    *(uint8_t*)0x7fff001fed41 = 0x83;
    *(uint64_t*)0x7fff001fed40 = v11712;

    // 0x140bb57e9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11736;

    // 0x140bb581c: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0xda;
    *(uint8_t*)0x7fff001fed06 = 0xf6;
    *(uint8_t*)0x7fff001fed05 = 0x43;
    *(uint8_t*)0x7fff001fed04 = 0xb9;
    *(uint8_t*)0x7fff001fed03 = 0x8;
    *(uint8_t*)0x7fff001fed02 = 0x24;
    *(uint8_t*)0x7fff001fed01 = 0x76;
    *(uint64_t*)0x7fff001fed00 = v11807;

    // 0x140bb5907: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12075;

    // 0x140bb5912: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v12088;

    // 0x140bb595f: cmp r10, rax
    *(bytes<0>*)<sym> = t675;

    // 0x140bb5965: and ecx, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x140bb596b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12222;

    // 0x140bb5a92: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12548;

    // 0x140bb5ae9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t677;
    *(uint8_t*)0x7fff001fedd6 = t678;
    *(uint8_t*)0x7fff001fedd5 = t679;
    *(uint8_t*)0x7fff001fedd4 = t680;
    *(uint8_t*)0x7fff001fedd3 = t681;
    *(uint8_t*)0x7fff001fedd2 = t682;
    *(uint8_t*)0x7fff001fedd1 = t683;
    *(uint64_t*)0x7fff001fedd0 = v12649;

    // 0x140bb5b2e: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12631;

    // 0x140bb5b38: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x9b;
    *(uint8_t*)0x7fff001fee1e = 0x3a;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0x4a;
    *(uint8_t*)0x7fff001fee1b = 0x2f;
    *(uint8_t*)0x7fff001fee1a = 0xa3;
    *(uint8_t*)0x7fff001fee19 = 0x12;
    *(uint64_t*)0x7fff001fee18 = v12770;

    // 0x140bb5b70: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12839;

    // 0x140bb5be2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12982;

    // 0x140bb5c0c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v13041;

    // 0x140bb5c1f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13077;

    // 0x140bb5c2a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t684;
    *(uint8_t*)0x7fff001fedf6 = t685;
    *(uint8_t*)0x7fff001fedf5 = t686;
    *(uint8_t*)0x7fff001fedf4 = t687;
    *(uint8_t*)0x7fff001fedf3 = t688;
    *(uint8_t*)0x7fff001fedf2 = t689;
    *(uint8_t*)0x7fff001fedf1 = t690;
    *(uint64_t*)0x7fff001fedf0 = v13099;

    // 0x140bb5c5d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13150;

    // 0x140bb5c7b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13201;

    // 0x140bb5c8d: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13188;

    // 0x140bb5c97: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v13245;

    // 0x140bb5ca2: or esi, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x140bb5ca5: lea edx, [r12 + r8]
    *(bytes<0>*)<sym> = t691;

    // 0x140bb5cc4: mov r11d, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x140bb5cc7: and r11d, r9d
    *(bytes<0>*)<sym> = t692;

    // 0x140bb5cca: and eax, r9d
    *(bytes<0>*)<sym> = t693;

    // 0x140bb5cd4: mov ebx, r8d
    *(bytes<0>*)<sym> = t694;

    // 0x140bb5cd7: and ebx, r9d
    *(bytes<0>*)<sym> = t695;

    // 0x140bb5ce1: lea edi, [r14 + r8]
    *(bytes<0>*)<sym> = t694;

    // 0x140bb5ce5: or r8d, r14d
    *(bytes<0>*)<sym> = t694;

    // 0x140bb5ceb: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb5cf5: cmp edx, eax
    *(bytes<0>*)<sym> = t696;

    // 0x140bb5d13: mov qword ptr [rax + rcx], r13
    *(uint8_t*)0x7fff001feccf = 0x32;
    *(uint8_t*)0x7fff001fecce = 0xdd;
    *(uint8_t*)0x7fff001feccd = 0xaa;
    *(uint8_t*)0x7fff001feccc = 0xc9;
    *(uint8_t*)0x7fff001feccb = 0xae;
    *(uint8_t*)0x7fff001fecca = 0x1c;
    *(uint8_t*)0x7fff001fecc9 = 0xf2;
    *(uint64_t*)0x7fff001fecc8 = v13415;

    // 0x140bb5d1c: and ecx, r9d
    *(bytes<0>*)<sym> = t697;

    // 0x140bb5d22: sub edi, r11d
    *(bytes<0>*)<sym> = t698;

    // 0x140bb5d25: and r9d, edi
    *(bytes<0>*)<sym> = t699;

    // 0x140bb5d3e: or edi, r13d
    *(bytes<0>*)<sym> = t700;

    // 0x140bb5d43: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb5d4d: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb5d5e: cmp r9d, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x140bb5d6c: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = 0x9b;
    *(uint8_t*)0x7fff001fee46 = 0x3a;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0x4a;
    *(uint8_t*)0x7fff001fee43 = 0x2f;
    *(uint8_t*)0x7fff001fee42 = 0xa3;
    *(uint8_t*)0x7fff001fee41 = 0x12;
    *(uint64_t*)0x7fff001fee40 = v13583;

    // 0x140bb5d6f: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t702;
    *(uint8_t*)0x7fff001fee4e = t703;
    *(uint8_t*)0x7fff001fee4d = t704;
    *(uint8_t*)0x7fff001fee4c = t705;
    *(uint8_t*)0x7fff001fee4b = t706;
    *(uint8_t*)0x7fff001fee4a = t707;
    *(uint8_t*)0x7fff001fee49 = t708;
    *(uint64_t*)0x7fff001fee48 = v13006;

    // 0x140bb5d77: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t709;
    *(uint8_t*)0x7fff001fee76 = t710;
    *(uint8_t*)0x7fff001fee75 = t711;
    *(uint8_t*)0x7fff001fee74 = t712;
    *(uint8_t*)0x7fff001fee73 = t713;
    *(uint8_t*)0x7fff001fee72 = t714;
    *(uint8_t*)0x7fff001fee71 = t715;
    *(uint64_t*)0x7fff001fee70 = v13607;

    // 0x140bb5d7f: mov qword ptr [rcx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v13620;

    // 0x140bb5d83: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v13303;

    // 0x140bb5d8b: mov qword ptr [rcx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v13644;

    // 0x140bb5d98: add r8d, r11d
    *(bytes<0>*)<sym> = t716;

    // 0x140bb5d9b: neg r8d
    *(bytes<0>*)<sym> = t717;

    // 0x140bb5da0: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t718;

    // 0x140bb5daa: and ecx, r11d
    *(bytes<0>*)<sym> = t719;

    // 0x140bb5dad: or ecx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x140bb5daf: add ecx, edi
    *(bytes<0>*)<sym> = t721;

    // 0x140bb5db1: add r12d, r13d
    *(bytes<0>*)<sym> = t700;

    // 0x140bb5db7: sub r12d, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x140bb5e11: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t723;
    *(uint8_t*)0x7fff001fef2e = t724;
    *(uint8_t*)0x7fff001fef2d = t725;
    *(uint8_t*)0x7fff001fef2c = t726;
    *(uint8_t*)0x7fff001fef2b = t727;
    *(uint8_t*)0x7fff001fef2a = t728;
    *(uint8_t*)0x7fff001fef29 = t729;
    *(uint64_t*)0x7fff001fef28 = v13854;

    // 0x140bb5e5e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13920;

    // 0x140bb5e65: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13939;

    // 0x140bb5e8e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t730;
    *(uint8_t*)0x7fff001fedee = t731;
    *(uint8_t*)0x7fff001feded = t732;
    *(uint8_t*)0x7fff001fedec = t733;
    *(uint8_t*)0x7fff001fedeb = t734;
    *(uint8_t*)0x7fff001fedea = t735;
    *(uint8_t*)0x7fff001fede9 = t736;
    *(uint64_t*)0x7fff001fede8 = v14000;

    // 0x140bb5e92: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t737;
    *(uint8_t*)0x7fff001fed86 = t738;
    *(uint8_t*)0x7fff001fed85 = t739;
    *(uint8_t*)0x7fff001fed84 = t740;
    *(uint8_t*)0x7fff001fed83 = t741;
    *(uint8_t*)0x7fff001fed82 = t742;
    *(uint8_t*)0x7fff001fed81 = t743;
    *(uint64_t*)0x7fff001fed80 = v13990;

    // 0x140bb5ea4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14034;

    // 0x140bb5ecf: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t744;
    *(uint8_t*)0x7fff001fee2e = t745;
    *(uint8_t*)0x7fff001fee2d = t746;
    *(uint8_t*)0x7fff001fee2c = t747;
    *(uint8_t*)0x7fff001fee2b = t748;
    *(uint8_t*)0x7fff001fee2a = t749;
    *(uint8_t*)0x7fff001fee29 = t750;
    *(uint64_t*)0x7fff001fee28 = v14078;

    // 0x140bb5f05: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x50;
    *(uint8_t*)0x7fff001fee25 = 0x2f;
    *(uint8_t*)0x7fff001fee24 = 0x6;
    *(uint8_t*)0x7fff001fee23 = 0xed;
    *(uint8_t*)0x7fff001fee22 = 0x42;
    *(uint8_t*)0x7fff001fee21 = 0xa4;
    *(uint64_t*)0x7fff001fee20 = v14129;

    // 0x140bb5f41: sub qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t751;
    *(uint8_t*)0x7fff001fedd6 = t752;
    *(uint8_t*)0x7fff001fedd5 = t753;
    *(uint8_t*)0x7fff001fedd4 = t754;
    *(uint8_t*)0x7fff001fedd3 = t755;
    *(uint8_t*)0x7fff001fedd2 = t756;
    *(uint8_t*)0x7fff001fedd1 = t757;
    *(uint64_t*)0x7fff001fedd0 = t195;

    // 0x140bb5fa1: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14266;

    // 0x140bb5fd9: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14360;

    // 0x140bb5fe1: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14375;

    // 0x140bb6037: mov qword ptr [rdx + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v14471;

    // 0x140bb606d: mov qword ptr [rdx + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v14542;

    // 0x140bb6098: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t758;
    *(uint8_t*)0x7fff001fef46 = t759;
    *(uint8_t*)0x7fff001fef45 = t760;
    *(uint8_t*)0x7fff001fef44 = t761;
    *(uint8_t*)0x7fff001fef43 = t762;
    *(uint8_t*)0x7fff001fef42 = t763;
    *(uint8_t*)0x7fff001fef41 = t764;
    *(uint64_t*)0x7fff001fef40 = v14579;

    // 0x140bb60be: mov qword ptr [r11 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v14612;

    // 0x140bb60dd: mov qword ptr [r11 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v14647;

    // 0x140bb610a: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t765;
    *(uint8_t*)0x7fff001fef9e = t766;
    *(uint8_t*)0x7fff001fef9d = t767;
    *(uint8_t*)0x7fff001fef9c = t768;
    *(uint8_t*)0x7fff001fef9b = t769;
    *(uint8_t*)0x7fff001fef9a = t770;
    *(uint8_t*)0x7fff001fef99 = t771;
    *(uint64_t*)0x7fff001fef98 = v14710;

    // 0x140bb6136: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t772;
    *(uint8_t*)0x7fff001fefb6 = t773;
    *(uint8_t*)0x7fff001fefb5 = t774;
    *(uint8_t*)0x7fff001fefb4 = t775;
    *(uint8_t*)0x7fff001fefb3 = t776;
    *(uint8_t*)0x7fff001fefb2 = t777;
    *(uint8_t*)0x7fff001fefb1 = t778;
    *(uint64_t*)0x7fff001fefb0 = v14773;

    // 0x140bb6183: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14864;

    // 0x140bb61de: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v14946;

    // 0x140bb61fe: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v14979;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v15128;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t779;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1a7 = v2644;
    *(uint8_t*)0x7fff001ff1a6 = v2645;
    *(uint8_t*)0x7fff001ff1a5 = v2646;
    *(uint8_t*)0x7fff001ff1a4 = v2647;
    *(uint8_t*)0x7fff001ff1a3 = v2648;
    *(uint8_t*)0x7fff001ff1a2 = v2649;
    *(uint8_t*)0x7fff001ff1a1 = v2650;
    *(uint8_t*)0x7fff001ff19f = v14782;
    *(uint8_t*)0x7fff001ff19e = v14783;
    *(uint8_t*)0x7fff001ff19d = v14784;
    *(uint8_t*)0x7fff001ff19c = v14785;
    *(uint8_t*)0x7fff001ff19b = v14786;
    *(uint8_t*)0x7fff001ff19a = v14787;
    *(uint8_t*)0x7fff001ff199 = v14788;
    *(uint128_t*)0x7fff001ff198 = v15214;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t780;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff187 = v14719;
    *(uint8_t*)0x7fff001ff186 = v14720;
    *(uint8_t*)0x7fff001ff185 = v14721;
    *(uint8_t*)0x7fff001ff184 = v14722;
    *(uint8_t*)0x7fff001ff183 = v14723;
    *(uint8_t*)0x7fff001ff182 = v14724;
    *(uint8_t*)0x7fff001ff181 = v14725;
    *(uint8_t*)0x7fff001ff180 = v14726;
    *(uint8_t*)0x7fff001ff17f = v14656;
    *(uint8_t*)0x7fff001ff17e = v14657;
    *(uint8_t*)0x7fff001ff17d = v14658;
    *(uint8_t*)0x7fff001ff17c = v14659;
    *(uint8_t*)0x7fff001ff17b = v14660;
    *(uint8_t*)0x7fff001ff17a = v14661;
    *(uint8_t*)0x7fff001ff179 = v14662;
    *(uint128_t*)0x7fff001ff178 = v15275;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t781;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff137 = v2494;
    *(uint8_t*)0x7fff001ff136 = v2495;
    *(uint8_t*)0x7fff001ff135 = v2496;
    *(uint8_t*)0x7fff001ff134 = v2497;
    *(uint8_t*)0x7fff001ff133 = v2498;
    *(uint8_t*)0x7fff001ff132 = v2499;
    *(uint8_t*)0x7fff001ff131 = v2500;
    *(uint8_t*)0x7fff001ff130 = v2501;
    *(uint8_t*)0x7fff001ff12f = v14584;
    *(uint8_t*)0x7fff001ff12e = v14585;
    *(uint8_t*)0x7fff001ff12d = v14586;
    *(uint8_t*)0x7fff001ff12c = v14587;
    *(uint8_t*)0x7fff001ff12b = v14588;
    *(uint8_t*)0x7fff001ff12a = v14589;
    *(uint8_t*)0x7fff001ff129 = v14590;
    *(uint128_t*)0x7fff001ff128 = v15426;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t782;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v13863;
    *(uint8_t*)0x7fff001ff116 = v13864;
    *(uint8_t*)0x7fff001ff115 = v13865;
    *(uint8_t*)0x7fff001ff114 = v13866;
    *(uint8_t*)0x7fff001ff113 = v13867;
    *(uint8_t*)0x7fff001ff112 = v13868;
    *(uint8_t*)0x7fff001ff111 = v13869;
    *(uint8_t*)0x7fff001ff10f = v2431;
    *(uint8_t*)0x7fff001ff10e = v2432;
    *(uint8_t*)0x7fff001ff10d = v2433;
    *(uint8_t*)0x7fff001ff10c = v2434;
    *(uint8_t*)0x7fff001ff10b = v2435;
    *(uint8_t*)0x7fff001ff10a = v2436;
    *(uint8_t*)0x7fff001ff109 = v2437;
    *(uint128_t*)0x7fff001ff108 = v15487;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x1;
    *(uint8_t*)0x7fff001ff0eb = 0x40;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x3d;
    *(uint128_t*)0x7fff001ff0e8 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x7f;
    *(uint8_t*)0x7fff001ff0d4 = 0xff;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x1f;
    *(uint8_t*)0x7fff001ff0d1 = 0xf0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x2;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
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
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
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
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t783;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2143;
    *(uint8_t*)0x7fff001ff066 = v2144;
    *(uint8_t*)0x7fff001ff065 = v2145;
    *(uint8_t*)0x7fff001ff064 = v2146;
    *(uint8_t*)0x7fff001ff063 = v2147;
    *(uint8_t*)0x7fff001ff062 = v2148;
    *(uint8_t*)0x7fff001ff061 = v2149;
    *(uint8_t*)0x7fff001ff060 = v2150;
    *(uint8_t*)0x7fff001ff05f = v13610;
    *(uint8_t*)0x7fff001ff05e = v13611;
    *(uint8_t*)0x7fff001ff05d = v13612;
    *(uint8_t*)0x7fff001ff05c = v13613;
    *(uint8_t*)0x7fff001ff05b = v13614;
    *(uint8_t*)0x7fff001ff05a = v13615;
    *(uint8_t*)0x7fff001ff059 = v13616;
    *(uint128_t*)0x7fff001ff058 = v15818;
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
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t784;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v13597;
    *(uint8_t*)0x7fff001ff036 = v13598;
    *(uint8_t*)0x7fff001ff035 = v13599;
    *(uint8_t*)0x7fff001ff034 = v13600;
    *(uint8_t*)0x7fff001ff033 = v13601;
    *(uint8_t*)0x7fff001ff032 = v13602;
    *(uint8_t*)0x7fff001ff031 = v13603;
    *(uint8_t*)0x7fff001ff02f = v13586;
    *(uint8_t*)0x7fff001ff02e = v13587;
    *(uint8_t*)0x7fff001ff02d = v13588;
    *(uint8_t*)0x7fff001ff02c = v13589;
    *(uint8_t*)0x7fff001ff02b = v13590;
    *(uint8_t*)0x7fff001ff02a = v13591;
    *(uint8_t*)0x7fff001ff029 = v13592;
    *(uint128_t*)0x7fff001ff028 = v15909;

    // 0x1420748eb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff028 = v15964;

    // 0x1420748fc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff1cf = 0x23;
    *(uint8_t*)0x7fff001ff1ce = 0xc0;
    *(uint8_t*)0x7fff001ff1cd = 0xa6;
    *(uint8_t*)0x7fff001ff1cc = 0xe0;
    *(uint8_t*)0x7fff001ff1cb = 0x3f;
    *(uint8_t*)0x7fff001ff1ca = 0x30;
    *(uint8_t*)0x7fff001ff1c9 = 0x76;
    *(uint64_t*)0x7fff001ff1c8 = v15985;

    // 0x14211a304: push rbp
    *(uint8_t*)0x7fff001ff017 = t785;
    *(uint8_t*)0x7fff001ff016 = t786;
    *(uint8_t*)0x7fff001ff015 = t787;
    *(uint8_t*)0x7fff001ff014 = t788;
    *(uint8_t*)0x7fff001ff013 = t789;
    *(uint8_t*)0x7fff001ff012 = t790;
    *(uint8_t*)0x7fff001ff011 = t791;
    *(uint64_t*)0x7fff001ff010 = v15124;

    // 0x14211a33e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fefd0 = v16063;

    // 0x14211a342: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001ff000 = v16046;

    // 0x14211a365: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x875593837a9298da;

    // 0x14211a36c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001feff8 = v16130;

    // 0x14211a37d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfb8a301b501e095a;

    // 0x14211a387: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fefe0 = v16160;

    // 0x14211a395: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfb8a301b501e0959;

    // 0x14211a39b: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001ff00e = 0x1;

    // 0x14211a3a4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fefd8 = v16198;

    // 0x14211a3bc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x49f1ce6ec324deeb;

    // 0x14211a3ce: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x49f1ce6ec324deec;

    // 0x14211a3d8: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fefe8 = v16260;

    // 0x14211a454: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t792;
    *(uint8_t*)0x7fff001fef2e = t793;
    *(uint8_t*)0x7fff001fef2d = t794;
    *(uint8_t*)0x7fff001fef2c = t795;
    *(uint8_t*)0x7fff001fef2b = t796;
    *(uint8_t*)0x7fff001fef2a = t797;
    *(uint8_t*)0x7fff001fef29 = t798;
    *(uint64_t*)0x7fff001fef28 = v16319;

    // 0x14211a480: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fef17 = t799;
    *(uint8_t*)0x7fff001fef16 = t800;
    *(uint8_t*)0x7fff001fef15 = t801;
    *(uint8_t*)0x7fff001fef14 = t802;
    *(uint8_t*)0x7fff001fef13 = t803;
    *(uint8_t*)0x7fff001fef12 = t804;
    *(uint8_t*)0x7fff001fef11 = t805;
    *(uint64_t*)0x7fff001fef10 = v16375;

    // 0x14211a49d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v16488;

    // 0x14211a4e3: cmp r8, rcx
    *(bytes<0>*)<sym> = t806;

    // 0x14211a4f4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v16598;

    // 0x14211a501: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001ff00f = 0x4a;

    // 0x14211a538: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v16645;

    // 0x14211a552: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v16695;

    // 0x14211a562: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001feeef = t807;
    *(uint8_t*)0x7fff001feeee = t808;
    *(uint8_t*)0x7fff001feeed = t809;
    *(uint8_t*)0x7fff001feeec = t810;
    *(uint8_t*)0x7fff001feeeb = t811;
    *(uint8_t*)0x7fff001feeea = t812;
    *(uint8_t*)0x7fff001feee9 = t813;
    *(uint64_t*)0x7fff001feee8 = v16710;

    // 0x14211a58d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001feedf = t814;
    *(uint8_t*)0x7fff001feede = t815;
    *(uint8_t*)0x7fff001feedd = t816;
    *(uint8_t*)0x7fff001feedc = t817;
    *(uint8_t*)0x7fff001feedb = t818;
    *(uint8_t*)0x7fff001feeda = t819;
    *(uint8_t*)0x7fff001feed9 = t820;
    *(uint64_t*)0x7fff001feed8 = v16741;

    // 0x14211a5aa: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x1;
    *(uint8_t*)0x7fff001feed3 = 0x40;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x3d;
    *(uint64_t*)0x7fff001feed0 = v16762;

    // 0x14211a5b5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fef67 = 0xc7;
    *(uint8_t*)0x7fff001fef66 = 0x8e;
    *(uint8_t*)0x7fff001fef65 = 0x90;
    *(uint8_t*)0x7fff001fef64 = 0xd0;
    *(uint8_t*)0x7fff001fef63 = 0x9d;
    *(uint8_t*)0x7fff001fef62 = 0x21;
    *(uint8_t*)0x7fff001fef61 = 0x1b;
    *(uint64_t*)0x7fff001fef60 = v16781;

    // 0x14211a5c1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fef77 = t821;
    *(uint8_t*)0x7fff001fef76 = t822;
    *(uint8_t*)0x7fff001fef75 = t823;
    *(uint8_t*)0x7fff001fef74 = t824;
    *(uint8_t*)0x7fff001fef73 = t825;
    *(uint8_t*)0x7fff001fef72 = t826;
    *(uint8_t*)0x7fff001fef71 = t827;
    *(uint64_t*)0x7fff001fef70 = v16794;

    // 0x14211a5d8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v16809;

    // 0x14211a5e7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v16822;

    // 0x14211a5f6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001feeff = t828;
    *(uint8_t*)0x7fff001feefe = t829;
    *(uint8_t*)0x7fff001feefd = t830;
    *(uint8_t*)0x7fff001feefc = t831;
    *(uint8_t*)0x7fff001feefb = t832;
    *(uint8_t*)0x7fff001feefa = t833;
    *(uint8_t*)0x7fff001feef9 = t834;
    *(uint64_t*)0x7fff001feef8 = v16835;

    // 0x14211a605: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v16848;

    // 0x14211a614: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v16861;

    // 0x14211a625: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fef58 = v16809;

    // 0x14211a680: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fefa7 = 0x23;
    *(uint8_t*)0x7fff001fefa6 = 0xc0;
    *(uint8_t*)0x7fff001fefa5 = 0xa6;
    *(uint8_t*)0x7fff001fefa4 = 0xe0;
    *(uint8_t*)0x7fff001fefa3 = 0x3f;
    *(uint8_t*)0x7fff001fefa2 = 0x30;
    *(uint8_t*)0x7fff001fefa1 = 0x76;
    *(uint64_t*)0x7fff001fefa0 = v16889;

    // 0x14211a6a4: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fefc0 = v17004;

    // 0x14211a6c0: cmp r11d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a6d9: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fefb0 = v17036;

    // 0x14211a6e3: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a70e: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a72a: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fefc8 = v17213;

    // 0x14211a758: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fefa8 = v17272;

    // 0x14211a763: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint32_t*)0x7fff001fef84 = 0x0;

    // 0x14211a792: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v17362;

    // 0x14211a79b: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint32_t*)0x7fff001fef7c = 0x0;

    // 0x14211a7ab: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v17400;

    // 0x14211a7b7: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint64_t*)0x7fff001fef20 = v15941;

    // 0x14211a7c1: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a7ca: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a7d6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001feff0 = v17451;

    // 0x14211a7ff: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v17398;

    // 0x14211a80c: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v17550;

    // 0x14211a815: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint32_t*)0x7fff001fef80 = 0x0;

    // 0x14211a822: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v17586;

    // 0x14211a836: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a83f: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a860: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a8af: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v17802;

    // 0x14211a8bd: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a8ca: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a8e6: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a8f2: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a90b: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001feff0 = v17964;

    // 0x14211a978: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fefb8 = v18078;

    // 0x14211a9be: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a9c4: cmp eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = 0x10bcc;

    // 0x14211aa07: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211aa18: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211aa27: cmp edi, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = 0x1b4490;

    // 0x14211aa71: cmp dword ptr [rbp - 0x90], r8d
    *(bytes<0>*)<sym> = 0xfffa6312;

    // 0x14211aa87: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211aa92: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211ab03: mov qword ptr [rdx + rsi], rdi
    *(uint64_t*)0x7fff001fef58 = v18611;

    // 0x14211ab4f: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211ab58: cmp ecx, 0xcf4f29b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211ab76: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fefc7 = 0x6f;
    *(uint8_t*)0x7fff001fefc6 = 0x9b;
    *(uint8_t*)0x7fff001fefc5 = 0x96;
    *(uint8_t*)0x7fff001fefc4 = 0x7c;
    *(uint8_t*)0x7fff001fefc3 = 0xcf;
    *(uint8_t*)0x7fff001fefc2 = 0x4f;
    *(uint8_t*)0x7fff001fefc1 = 0x29;
    *(uint64_t*)0x7fff001fefc0 = v18786;

    // 0x14211abce: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fefcf = 0x1b;
    *(uint8_t*)0x7fff001fefce = 0x95;
    *(uint8_t*)0x7fff001fefcd = 0xfa;
    *(uint8_t*)0x7fff001fefcc = 0x17;
    *(uint8_t*)0x7fff001fefcb = 0x75;
    *(uint8_t*)0x7fff001fefca = 0x3a;
    *(uint8_t*)0x7fff001fefc9 = 0x85;
    *(uint64_t*)0x7fff001fefc8 = v18894;

    // 0x14211ad0c: cmp rbx, rax
    *(bytes<0>*)<sym> = t835;

    // 0x14211ad13: and r8d, edi
    *(bytes<0>*)<sym> = t836;

    // 0x14211ad89: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fefd7 = 0xd7;
    *(uint8_t*)0x7fff001fefd6 = 0x4c;
    *(uint8_t*)0x7fff001fefd5 = 0xb6;
    *(uint8_t*)0x7fff001fefd4 = 0x33;
    *(uint8_t*)0x7fff001fefd3 = 0xa0;
    *(uint8_t*)0x7fff001fefd2 = 0x4e;
    *(uint8_t*)0x7fff001fefd1 = 0x8d;
    *(uint64_t*)0x7fff001fefd0 = v19408;

    // 0x14211adc9: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fefdf = 0x67;
    *(uint8_t*)0x7fff001fefde = 0x11;
    *(uint8_t*)0x7fff001fefdd = 0x6d;
    *(uint8_t*)0x7fff001fefdc = 0xf7;
    *(uint8_t*)0x7fff001fefdb = 0x82;
    *(uint8_t*)0x7fff001fefda = 0x83;
    *(uint8_t*)0x7fff001fefd9 = 0x40;
    *(uint64_t*)0x7fff001fefd8 = v19488;

    // 0x14211ae20: mov qword ptr [rcx + r9], r12
    *(uint64_t*)0x7fff001fef58 = v19575;

    // 0x14211ae28: mov qword ptr [r14 + rcx], rdx
    *(uint8_t*)0x7fff001fef5f = 0x96;
    *(uint8_t*)0x7fff001fef5e = 0x73;
    *(uint8_t*)0x7fff001fef5d = 0xbb;
    *(uint8_t*)0x7fff001fef5c = 0x68;
    *(uint8_t*)0x7fff001fef5b = 0x92;
    *(uint8_t*)0x7fff001fef5a = 0x1;
    *(uint8_t*)0x7fff001fef59 = 0xb;
    *(uint64_t*)0x7fff001fef58 = v19182;

    // 0x14211ae4a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feff7 = 0x10;
    *(uint8_t*)0x7fff001feff6 = 0x3c;
    *(uint8_t*)0x7fff001feff5 = 0x38;
    *(uint8_t*)0x7fff001feff4 = 0x84;
    *(uint8_t*)0x7fff001feff3 = 0xee;
    *(uint8_t*)0x7fff001feff2 = 0x52;
    *(uint8_t*)0x7fff001feff1 = 0xbe;
    *(uint64_t*)0x7fff001feff0 = v19630;

    // 0x14211ae5e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v19654;

    // 0x14211ae8e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fefaf = 0xd7;
    *(uint8_t*)0x7fff001fefae = 0xef;
    *(uint8_t*)0x7fff001fefad = 0x43;
    *(uint8_t*)0x7fff001fefac = 0xed;
    *(uint8_t*)0x7fff001fefab = 0x9b;
    *(uint8_t*)0x7fff001fefaa = 0x24;
    *(uint8_t*)0x7fff001fefa9 = 0xc7;
    *(uint64_t*)0x7fff001fefa8 = v19723;

    // 0x14211afbf: cmp rbx, rcx
    *(bytes<0>*)<sym> = t837;

    // 0x14211afd4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x96;
    *(uint8_t*)0x7fff001fefb6 = 0x73;
    *(uint8_t*)0x7fff001fefb5 = 0xbb;
    *(uint8_t*)0x7fff001fefb4 = 0x68;
    *(uint8_t*)0x7fff001fefb3 = 0x92;
    *(uint8_t*)0x7fff001fefb2 = 0x1;
    *(uint8_t*)0x7fff001fefb1 = 0xb;
    *(uint64_t*)0x7fff001fefb0 = v20085;

    // 0x14211b061: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v20111;

    // 0x14211b09a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v20317;

    // 0x14211b0d3: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fefff = t838;
    *(uint8_t*)0x7fff001feffe = t839;
    *(uint8_t*)0x7fff001feffd = t840;
    *(uint8_t*)0x7fff001feffc = t841;
    *(uint8_t*)0x7fff001feffb = t842;
    *(uint8_t*)0x7fff001feffa = t843;
    *(uint8_t*)0x7fff001feff9 = t844;
    *(uint64_t*)0x7fff001feff8 = v20396;

    // 0x14211b0ee: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v19991;

    // 0x14211b266: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001ff02f = t845;
    *(uint8_t*)0x7fff001ff02e = t846;
    *(uint8_t*)0x7fff001ff02d = t847;
    *(uint8_t*)0x7fff001ff02c = t848;
    *(uint8_t*)0x7fff001ff02b = t849;
    *(uint8_t*)0x7fff001ff02a = t850;
    *(uint8_t*)0x7fff001ff029 = t851;
    *(uint64_t*)0x7fff001ff028 = v20875;

    // 0x14211b269: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001ff037 = t852;
    *(uint8_t*)0x7fff001ff036 = t853;
    *(uint8_t*)0x7fff001ff035 = t854;
    *(uint8_t*)0x7fff001ff034 = t855;
    *(uint8_t*)0x7fff001ff033 = t856;
    *(uint8_t*)0x7fff001ff032 = t857;
    *(uint8_t*)0x7fff001ff031 = t858;
    *(uint64_t*)0x7fff001ff030 = v20499;

    // 0x14211b274: mov qword ptr [r8 + 0x48], rcx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v20899;

    // 0x14211b278: mov qword ptr [r8 + 0x88], r14
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v20523;

    // 0x14211b286: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001ff117 = t859;
    *(uint8_t*)0x7fff001ff116 = t860;
    *(uint8_t*)0x7fff001ff115 = t861;
    *(uint8_t*)0x7fff001ff114 = t862;
    *(uint8_t*)0x7fff001ff113 = t863;
    *(uint8_t*)0x7fff001ff112 = t864;
    *(uint8_t*)0x7fff001ff111 = t865;
    *(uint64_t*)0x7fff001ff110 = v20923;

    // 0x14211b28d: mov qword ptr [r8 + 0xf0], r11
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint64_t*)0x7fff001ff118 = v20713;

    // 0x14211b294: mov qword ptr [r8 + 0x100], r10
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v20826;

    // 0x14211b2b2: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint64_t*)0x7fff001ff148 = v20994;

    // 0x14211b2c0: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001ff19f = t866;
    *(uint8_t*)0x7fff001ff19e = t867;
    *(uint8_t*)0x7fff001ff19d = t868;
    *(uint8_t*)0x7fff001ff19c = t869;
    *(uint8_t*)0x7fff001ff19b = t870;
    *(uint8_t*)0x7fff001ff19a = t871;
    *(uint8_t*)0x7fff001ff199 = t872;
    *(uint64_t*)0x7fff001ff198 = v21013;

    // 0x14211b345: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001ff1c7 = 0xd4;
    *(uint8_t*)0x7fff001ff1c6 = 0x7b;
    *(uint8_t*)0x7fff001ff1c5 = 0x76;
    *(uint8_t*)0x7fff001ff1c4 = 0x9e;
    *(uint8_t*)0x7fff001ff1c3 = 0xad;
    *(uint8_t*)0x7fff001ff1c2 = 0x51;
    *(uint8_t*)0x7fff001ff1c1 = 0x18;
    *(uint64_t*)0x7fff001ff1c0 = v21148;

    // 0x140441251: call 0x14038d18e
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x1;
    *(uint8_t*)0x7fff001ff023 = 0x40;
    *(uint8_t*)0x7fff001ff022 = 0x44;
    *(uint8_t*)0x7fff001ff021 = 0x12;
    *(uint64_t*)0x7fff001ff020 = 0x140441256;
```
