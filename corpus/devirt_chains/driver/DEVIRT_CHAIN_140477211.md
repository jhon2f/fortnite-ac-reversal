# Devirtualized pseudocode — chain driver_140477211

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140477211` |
| seed | `0xcf21c7a066dfeaec` |
| insns_emulated | `4000` |
| expected_insns | `1404` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1408868be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3608 |
| raw mem_writes | 3278 |
| stmts after lifting | 6886 |
| constant-only writes before fold | 4363 |
| constant-only writes after fold  | 4363 |
| byte-stores coalesced | 327 |
| stmts killed by DCE | 3465 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x52f56e1a3d67b82d
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fec68
   rip = 0x1408868c1
```

## CSE common sub-expressions

```
    t1 = (v2874 + v2963)
    t2 = (v2980 + v2976)
    t3 = (v3284 - v3022)
    t4 = (v3294 - v3266)
    t5 = (v3296 + v3304)
    t6 = (v3286 - v3802)
    t7 = (v3859 + v3809)
    t8 = (v4594 + v4507)
    t9 = (v4598 - v4038)
   t10 = (v4620 + v4622)
   t11 = (v4624 + v3266)
   t12 = (v4038 + v4632)
   t13 = (v4622 - v4671)
   t14 = (v4683 + v4673)
   t15 = (v4698 + v4690)
   t16 = (v4710 + v4673)
   t17 = (v4725 + v4717)
   t18 = (v4737 + v4673)
   t19 = (v4752 + v4744)
   t20 = (v4764 + v4673)
   t21 = (v4779 + v4771)
   t22 = (v4857 - v4893)
   t23 = (v4893 + v4671)
   t24 = (v6503 - v3022)
   t25 = (v6505 - v3266)
   t26 = (v6513 + v6521)
   t27 = (v6608 - v6628)
   t28 = (v6618 + v6628)
   t29 = (v7270 - v7257)
   t30 = (v7272 + v7280)
   t31 = -(v8623)
   t32 = (v8722 + v8623)
   t33 = (v9168 - v9178)
   t34 = -(v9162)
   t35 = (v9242 + v9270)
   t36 = (v9260 - v9270)
   t37 = (v9252 - v9270)
   t38 = (v9357 - v9359)
   t39 = (v9377 + v9387)
   t40 = (v9591 - v9593)
   t41 = (v10944 & v10931)
   t42 = (v10942 + v10953)
   t43 = (v10903 >> 0x29)
   t44 = zext<?>(v10977)
   t45 = concat(0x0, (((~(v10995) & ~(v10999)) == 1) ? 0x1 : 0x0))
   t46 = (v10955 & v10931)
   t47 = zext<?>(v11018)
   t48 = (v11019 << 0x29)
   t49 = (v11027 | v11003)
   t50 = (v11228 - v11034)
   t51 = zext<?>(v11915)
   t52 = (v11740 - v11927)
   t53 = (v11937 - v11920)
   t54 = (v11947 + v11939)
   t55 = (v11920 + v11927)
   t56 = (v11961 + v11957)
   t57 = zext<?>(v11979)
   t58 = zext<?>(v11990)
   t59 = zext<?>(v11998)
   t60 = zext<?>(v12001)
   t61 = zext<?>(v12010)
   t62 = zext<?>(v12018)
   t63 = zext<?>(v12021)
   t64 = zext<?>(v12042)
   t65 = concat(0x0, (((~(v12059) & ~(v12063)) == 1) ? 0x1 : 0x0))
   t66 = concat(0x0, ((v12079 == 0) ? 0x1 : 0x0))
   t67 = zext<?>(v12083)
   t68 = zext<?>(v12094)
   t69 = zext<?>(v12103)
   t70 = zext<?>(v12114)
   t71 = zext<?>(v12122)
   t72 = zext<?>(v12130)
   t73 = zext<?>(v12138)
   t74 = zext<?>(v12146)
   t75 = concat(0x0, ((v12166 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v12170)
   t77 = zext<?>(v12178)
   t78 = zext<?>(v12187)
   t79 = zext<?>(v12196)
   t80 = concat(0x0, (((~(v12213) & ~(v12217)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v12221)
   t82 = concat(0x0, ((v12248 == 0) ? 0x1 : 0x0))
   t83 = concat(0x0, ((v12248 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v12254)
   t85 = zext<?>(v12262)
   t86 = zext<?>(v12270)
   t87 = zext<?>(v12279)
   t88 = zext<?>(v12288)
   t89 = zext<?>(v12297)
   t90 = zext<?>(v12305)
   t91 = zext<?>(v12313)
   t92 = (v12341 - v12334)
   t93 = (v12353 + v12345)
   t94 = (v12334 + v12367)
   t95 = (v12369 + v12363)
   t96 = concat(v5123, v5124, v5125, v5126, v12324, v12325, v12326, v12327)
   t97 = (v12391 ^ v12389)
   t98 = (v12393 * v12389)
   t99 = (v12404 >> 0x3c)
  t100 = (v12413 >> 0x20)
  t101 = (v12415 >> (zext<64>(extract<7:0>(v12406)) & 0x3f))
  t102 = (v12422 ^ v12400)
  t103 = (v12429 * v12389)
  t104 = (v12442 ^ v12440)
  t105 = (v12444 * v12440)
  t106 = (v12455 >> 0x3c)
  t107 = (v12464 >> 0x20)
  t108 = (v12466 >> (zext<64>(extract<7:0>(v12457)) & 0x3f))
  t109 = (v12473 ^ v12451)
  t110 = (v12480 * v12440)
  t111 = (v12436 ^ v12487)
  t112 = (v12500 ^ v12498)
  t113 = (v12502 * v12498)
  t114 = (v12513 >> 0x3c)
  t115 = (v12522 >> 0x20)
  t116 = (v12524 >> (zext<64>(extract<7:0>(v12515)) & 0x3f))
  t117 = (v12538 ^ v12491)
  t118 = (v12531 ^ v12509)
  t119 = (v12560 * v12498)
  t120 = (v12567 ^ v12487)
  t121 = (v12578 ^ v12571)
  t122 = (v12619 - v12367)
  t123 = (v12580 | v12547)
  t124 = concat(0x0, ((v12647 == 1) ? 0x1 : 0x0))
  t125 = (v12653 ^ v12651)
  t126 = (v12655 * v12651)
  t127 = (v12666 >> 0x3c)
  t128 = (v12675 >> 0x20)
  t129 = (v12677 >> (zext<64>(extract<7:0>(v12668)) & 0x3f))
  t130 = (v12684 ^ v12662)
  t131 = (v12691 * v12651)
  t132 = (v12698 ^ v12487)
  t133 = (v12709 ^ v12702)
  t134 = concat(0x0, ((v12723 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v12738)
  t136 = (v12609 + v12343)
  t137 = (v12627 * v12739)
  t138 = (v12746 - v12754)
  t139 = (v12600 + v12367)
  t140 = (v12770 + v12754)
  t141 = (v12778 + v12766)
  t142 = (v12387 ^ v13290)
  t143 = (v13292 * v13290)
  t144 = (v13303 >> 0x3c)
  t145 = (v13312 >> 0x20)
  t146 = (v13314 >> (zext<64>(extract<7:0>(v13305)) & 0x3f))
  t147 = (v13321 ^ v13299)
  t148 = (v13328 * v13290)
  t149 = (v13335 ^ v12487)
  t150 = (v13415 + v13405)
  t151 = (v13431 ^ v13427)
  t152 = (v13433 * v13427)
  t153 = (v13444 >> 0x3c)
  t154 = (v13453 >> 0x20)
  t155 = (v13455 >> (zext<64>(extract<7:0>(v13446)) & 0x3f))
  t156 = (v13471 ^ v13469)
  t157 = (v13473 * v13469)
  t158 = (v13484 >> 0x3c)
  t159 = (v13493 >> 0x20)
  t160 = (v13495 >> (zext<64>(extract<7:0>(v13486)) & 0x3f))
  t161 = (v13462 ^ v13440)
  t162 = (v13509 * v13427)
  t163 = (v13502 ^ v13480)
  t164 = (v13520 * v13469)
  t165 = (v13527 ^ v13516)
  t166 = (v13538 ^ v13531)
  t167 = (v13549 ^ v13547)
  t168 = (v13551 * v13547)
  t169 = (v13562 >> 0x3c)
  t170 = (v13571 >> 0x20)
  t171 = (v13573 >> (zext<64>(extract<7:0>(v13564)) & 0x3f))
  t172 = (v13580 ^ v13558)
  t173 = (v13587 * v13547)
  t174 = (v13594 ^ v13516)
  t175 = (v13605 ^ v13598)
  t176 = (v13616 ^ v13614)
  t177 = (v13618 * v13614)
  t178 = (v13629 >> 0x3c)
  t179 = (v13638 >> 0x20)
  t180 = (v13640 >> (zext<64>(extract<7:0>(v13631)) & 0x3f))
  t181 = (v13607 | v13540)
  t182 = (v13647 ^ v13625)
  t183 = (v13661 * v13614)
  t184 = (v13668 ^ v13516)
  t185 = (v13679 ^ v13672)
  t186 = (v13681 | v13654)
  t187 = concat(0x0, ((v13717 == 1) ? 0x1 : 0x0))
  t188 = (v13745 ^ v13743)
  t189 = (v13747 * v13743)
  t190 = (v13758 >> 0x3c)
  t191 = (v13767 >> 0x20)
  t192 = (v13769 >> (zext<64>(extract<7:0>(v13760)) & 0x3f))
  t193 = (v13776 ^ v13754)
  t194 = (v13783 * v13743)
  t195 = (v13790 ^ v13516)
  t196 = (v13857 ^ v13853)
  t197 = (v13859 * v13853)
  t198 = (v13870 >> 0x3c)
  t199 = (v13879 >> 0x20)
  t200 = (v13881 >> (zext<64>(extract<7:0>(v13872)) & 0x3f))
  t201 = (v13895 + v13843)
  t202 = (v13888 ^ v13866)
  t203 = (v13907 * v13853)
  t204 = (v13920 ^ v13918)
  t205 = (v13922 * v13918)
  t206 = (v13933 >> 0x3c)
  t207 = (v13942 >> 0x20)
  t208 = (v13944 >> (zext<64>(extract<7:0>(v13935)) & 0x3f))
  t209 = (v13951 ^ v13929)
  t210 = (v13958 * v13918)
  t211 = (v13914 ^ v13965)
  t212 = (v13976 ^ v13969)
  t213 = (v13987 ^ v13985)
  t214 = (v13989 * v13985)
  t215 = (v14000 >> 0x3c)
  t216 = (v14009 >> 0x20)
  t217 = (v14011 >> (zext<64>(extract<7:0>(v14002)) & 0x3f))
  t218 = (v14018 ^ v13996)
  t219 = (v14025 * v13985)
  t220 = (v14032 ^ v13965)
  t221 = (v14045 ^ v14043)
  t222 = (v14047 * v14043)
  t223 = (v14058 >> 0x3c)
  t224 = (v14067 >> 0x20)
  t225 = (v14069 >> (zext<64>(extract<7:0>(v14060)) & 0x3f))
  t226 = (v14083 ^ v14036)
  t227 = (v14085 | v13978)
  t228 = (v14076 ^ v14054)
  t229 = (v14099 * v14043)
  t230 = (v14106 ^ v13965)
  t231 = (v14117 ^ v14110)
  t232 = (v14119 | v14092)
  t233 = concat(0x0, ((v14144 == 0) ? 0x1 : 0x0))
  t234 = (v14663 & v14659)
  t235 = (v14665 + v14665)
  t236 = (v14661 + v14659)
  t237 = (v14680 - v14672)
  t238 = (v14682 & v14692)
  t239 = (v14684 & v14692)
  t240 = (v14708 >> 0x29)
  t241 = (v14661 >> 0x28)
  t242 = zext<?>(v14724)
  t243 = concat(0x0, (((~(v14741) & ~(v14745)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v14749)
  t245 = zext<?>(v14765)
  t246 = zext<?>(v14774)
  t247 = zext<?>(v14783)
  t248 = (v14784 << 0x29)
  t249 = (v14792 | v14701)
  t250 = (v14824 - v14799)
  t251 = (v14897 + v14799)
  t252 = (v15045 * v15019)
  t253 = (v15051 * v15019)
  t254 = (v15127 - v15134)
  t255 = (v15144 + v15136)
  t256 = (v15154 | v12540)
  t257 = (v15156 | v12580)
  t258 = concat(extract<63:8>(v15136), ((v15168 == 0) ? 0x1 : 0x0))
  t259 = concat(extract<63:8>(v15136), (((v15168 == 0) ? 0x1 : 0x0) | 0x1))
  t260 = zext<?>(v15180)
  t261 = (v15201 - v15134)
  t262 = (v15396 - v15398)
  t263 = (v15398 + v15410)
  t264 = (v15422 * v15281)
  t265 = (v15424 - v15414)
  t266 = (v15400 - v15442)
  t267 = (v15281 - v15414)
  t268 = (v15591 + v15583)
  t269 = (v15623 + v15615)
  t270 = (v15637 & v15633)
  t271 = (v15646 + v15635)
  t272 = (v15648 & v15633)
  t273 = (v15635 >> 0x24)
  t274 = zext<?>(v15684)
  t275 = (v15685 << 0x24)
  t276 = (v15656 - v15702)
  t277 = (v15704 + v15693)
  t278 = (v15736 + v15728)
  t279 = (v16206 - v16204)
  t280 = (v16208 + v16197)
  t281 = (v16224 + v16216)
  t282 = (v16410 + v16193)
  t283 = (v16412 + v16370)
  t284 = (v16569 - v16193)
  t285 = (v16582 - v16549)
  t286 = (v16601 + v16611)
  t287 = (v16875 - v16193)
  t288 = (v16877 - v16609)
  t289 = (v16907 + v16611)
  t290 = (v16951 - v16947)
  t291 = (v16965 + v16193)
  t292 = (v16967 + v16609)
  t293 = (v16947 + v16975)
  t294 = (v17006 + v16193)
  t295 = (v17015 + v17497)
  t296 = (v17015 + v16877)
  t297 = (v17507 - v17501)
  t298 = (v17415 + v17501)
  t299 = (v18757 - v18750)
  t300 = (v18809 + v18759)
  t301 = (v19129 + v19157)
  t302 = (v19161 - v18889)
  t303 = (v19179 + v19171)
  t304 = (v19189 + v18889)
  t305 = (v19199 - v19169)
  t306 = (v19312 + v19304)
  t307 = (v19304 + v16877)
  t308 = (v19326 - v19322)
  t309 = (v19322 + v16420)
  t310 = (v20805 ^ v20801)
  t311 = (v20807 * v20801)
  t312 = (v20818 >> 0x3c)
  t313 = (v20827 >> 0x20)
  t314 = (v20829 >> (zext<64>(extract<7:0>(v20820)) & 0x3f))
  t315 = (v20836 ^ v20814)
  t316 = (v20853 * v20801)
  t317 = (v20866 ^ v20864)
  t318 = (v20868 * v20864)
  t319 = (v20879 >> 0x3c)
  t320 = (v20888 >> 0x20)
  t321 = (v20890 >> (zext<64>(extract<7:0>(v20881)) & 0x3f))
  t322 = (v20897 ^ v20875)
  t323 = (v20904 * v20864)
  t324 = (v20860 ^ v20911)
  t325 = concat(0x0, ((v20967 == 1) ? 0x1 : 0x0))
  t326 = (v20973 ^ v20971)
  t327 = (v20975 * v20971)
  t328 = (v20986 >> 0x3c)
  t329 = (v20995 >> 0x20)
  t330 = (v20997 >> (zext<64>(extract<7:0>(v20988)) & 0x3f))
  t331 = (v21004 ^ v20982)
  t332 = (v21011 * v20971)
  t333 = (v21018 ^ v20911)
  t334 = concat(0x0, ((v21051 == 1) ? 0x1 : 0x0))
  t335 = (v21057 ^ v21055)
  t336 = (v21059 * v21055)
  t337 = (v21070 >> 0x3c)
  t338 = (v21079 >> 0x20)
  t339 = (v21081 >> (zext<64>(extract<7:0>(v21072)) & 0x3f))
  t340 = (v21088 ^ v21066)
  t341 = (v21095 * v21055)
  t342 = (v21102 ^ v20911)
  t343 = concat(0x0, ((v21121 == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v21127)
  t345 = (v20803 ^ v21137)
  t346 = (v21139 * v21137)
  t347 = (v21150 >> 0x3c)
  t348 = (v21159 >> 0x20)
  t349 = (v21161 >> (zext<64>(extract<7:0>(v21152)) & 0x3f))
  t350 = (v21168 ^ v21146)
  t351 = (v21182 * v21137)
  t352 = (v21189 ^ v20911)
  t353 = (v21243 + v21235)
  t354 = (v21339 & 0xffffffffffffff00)
  t355 = (v21348 + v21341)
  t356 = (v21360 * v21358)
  t357 = (v21450 * v21446)
  t358 = (v21452 + v21362)
  t359 = (v21483 | v21341)
  t360 = (v21492 * v21350)
  t361 = (v21498 * v21446)
  t362 = (v21500 + v21494)
  t363 = (v21358 * v21485)
  t364 = (v21512 + v21504)
  t365 = (v21485 * v21524)
  t366 = (v21526 + v21504)
  t367 = (v21524 * v21337)
  t368 = (v21538 + v21504)
  t369 = (v21504 + v21337)
  t370 = (v21602 + v21628)
  t371 = (v21618 - v21628)
  t372 = (v22159 * v16157)
  t373 = (v22282 * v22322)
  t374 = (v22336 * v22322)
  t375 = (v22350 * v22322)
  t376 = (v22364 * v22322)
  t377 = (v22408 - v22432)
  t378 = (v22416 - v22432)
  t379 = (v22424 - v22432)
  t380 = (v22641 * v22669)
  t381 = (v22671 + v22615)
  t382 = (v22734 - v22703)
  t383 = (v22750 + v22742)
  t384 = (v22615 + v22669)
  t385 = (v22784 - v22703)
  t386 = (v22792 + v22703)
  t387 = (v22931 * v22968)
  t388 = (v23022 - v23054)
  t389 = (v23030 - v23054)
  t390 = (v23038 - v23054)
  t391 = (v23046 + v23054)
  t392 = (v23138 + v23130)
  t393 = (v23409 + v21193)
  t394 = zext<?>(v23457)
  t395 = zext<?>(v23460)
  t396 = (v23417 >> 0x20)
  t397 = zext<?>(v23722)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2050)
  t406 = extract<55:48>(v2050)
  t407 = extract<47:40>(v2050)
  t408 = extract<39:32>(v2050)
  t409 = extract<31:24>(v2050)
  t410 = extract<23:16>(v2050)
  t411 = extract<15:8>(v2050)
  t412 = extract<63:56>(v2054)
  t413 = extract<55:48>(v2054)
  t414 = extract<47:40>(v2054)
  t415 = extract<39:32>(v2054)
  t416 = extract<31:24>(v2054)
  t417 = extract<23:16>(v2054)
  t418 = extract<15:8>(v2054)
  t419 = extract<63:56>(v2058)
  t420 = extract<55:48>(v2058)
  t421 = extract<47:40>(v2058)
  t422 = extract<39:32>(v2058)
  t423 = extract<31:24>(v2058)
  t424 = extract<23:16>(v2058)
  t425 = extract<15:8>(v2058)
  t426 = extract<63:56>(v2056)
  t427 = extract<55:48>(v2056)
  t428 = extract<47:40>(v2056)
  t429 = extract<39:32>(v2056)
  t430 = extract<31:24>(v2056)
  t431 = extract<23:16>(v2056)
  t432 = extract<15:8>(v2056)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2053)
  t441 = extract<55:48>(v2053)
  t442 = extract<47:40>(v2053)
  t443 = extract<39:32>(v2053)
  t444 = extract<31:24>(v2053)
  t445 = extract<23:16>(v2053)
  t446 = extract<15:8>(v2053)
  t447 = extract<63:56>(v2055)
  t448 = extract<55:48>(v2055)
  t449 = extract<47:40>(v2055)
  t450 = extract<39:32>(v2055)
  t451 = extract<31:24>(v2055)
  t452 = extract<23:16>(v2055)
  t453 = extract<15:8>(v2055)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<63:56>(v2403)
  t462 = extract<55:48>(v2403)
  t463 = extract<47:40>(v2403)
  t464 = extract<39:32>(v2403)
  t465 = extract<31:24>(v2403)
  t466 = extract<23:16>(v2403)
  t467 = extract<15:8>(v2403)
  t468 = extract<63:56>(v2059)
  t469 = extract<55:48>(v2059)
  t470 = extract<47:40>(v2059)
  t471 = extract<39:32>(v2059)
  t472 = extract<31:24>(v2059)
  t473 = extract<23:16>(v2059)
  t474 = extract<15:8>(v2059)
  t475 = extract<63:56>(v2049)
  t476 = extract<55:48>(v2049)
  t477 = extract<47:40>(v2049)
  t478 = extract<39:32>(v2049)
  t479 = extract<31:24>(v2049)
  t480 = extract<23:16>(v2049)
  t481 = extract<15:8>(v2049)
  t482 = extract<63:56>(v2805)
  t483 = extract<55:48>(v2805)
  t484 = extract<47:40>(v2805)
  t485 = extract<39:32>(v2805)
  t486 = extract<31:24>(v2805)
  t487 = extract<23:16>(v2805)
  t488 = extract<15:8>(v2805)
  t489 = extract<63:56>(v2818)
  t490 = extract<55:48>(v2818)
  t491 = extract<47:40>(v2818)
  t492 = extract<39:32>(v2818)
  t493 = extract<31:24>(v2818)
  t494 = extract<23:16>(v2818)
  t495 = extract<15:8>(v2818)
  t496 = extract<63:56>(v2831)
  t497 = extract<55:48>(v2831)
  t498 = extract<47:40>(v2831)
  t499 = extract<39:32>(v2831)
  t500 = extract<31:24>(v2831)
  t501 = extract<23:16>(v2831)
  t502 = extract<15:8>(v2831)
  t503 = extract<63:56>(v2963)
  t504 = extract<55:48>(v2963)
  t505 = extract<47:40>(v2963)
  t506 = extract<39:32>(v2963)
  t507 = extract<31:24>(v2963)
  t508 = extract<23:16>(v2963)
  t509 = extract<15:8>(v2963)
  t510 = extract<63:56>(v3009)
  t511 = extract<55:48>(v3009)
  t512 = extract<47:40>(v3009)
  t513 = extract<39:32>(v3009)
  t514 = extract<31:24>(v3009)
  t515 = extract<23:16>(v3009)
  t516 = extract<15:8>(v3009)
  t517 = extract<63:56>(v3022)
  t518 = extract<55:48>(v3022)
  t519 = extract<47:40>(v3022)
  t520 = extract<39:32>(v3022)
  t521 = extract<31:24>(v3022)
  t522 = extract<23:16>(v3022)
  t523 = extract<15:8>(v3022)
  t524 = extract<63:56>(v3035)
  t525 = extract<55:48>(v3035)
  t526 = extract<47:40>(v3035)
  t527 = extract<39:32>(v3035)
  t528 = extract<31:24>(v3035)
  t529 = extract<23:16>(v3035)
  t530 = extract<15:8>(v3035)
  t531 = extract<63:56>(v3048)
  t532 = extract<55:48>(v3048)
  t533 = extract<47:40>(v3048)
  t534 = extract<39:32>(v3048)
  t535 = extract<31:24>(v3048)
  t536 = extract<23:16>(v3048)
  t537 = extract<15:8>(v3048)
  t538 = extract<63:56>(v4632)
  t539 = extract<55:48>(v4632)
  t540 = extract<47:40>(v4632)
  t541 = extract<39:32>(v4632)
  t542 = extract<31:24>(v4632)
  t543 = extract<23:16>(v4632)
  t544 = extract<15:8>(v4632)
  t545 = extract<63:56>(v4905)
  t546 = extract<55:48>(v4905)
  t547 = extract<47:40>(v4905)
  t548 = extract<39:32>(v4905)
  t549 = extract<31:24>(v4905)
  t550 = extract<23:16>(v4905)
  t551 = extract<15:8>(v4905)
  t552 = extract<63:56>(v5118)
  t553 = extract<55:48>(v5118)
  t554 = extract<47:40>(v5118)
  t555 = extract<39:32>(v5118)
  t556 = extract<31:24>(v5118)
  t557 = extract<23:16>(v5118)
  t558 = extract<15:8>(v5118)
  t559 = extract<63:56>(v6700)
  t560 = extract<55:48>(v6700)
  t561 = extract<47:40>(v6700)
  t562 = extract<39:32>(v6700)
  t563 = extract<31:24>(v6700)
  t564 = extract<23:16>(v6700)
  t565 = extract<15:8>(v6700)
  t566 = extract<63:56>(v7282)
  t567 = extract<55:48>(v7282)
  t568 = extract<47:40>(v7282)
  t569 = extract<39:32>(v7282)
  t570 = extract<31:24>(v7282)
  t571 = extract<23:16>(v7282)
  t572 = extract<15:8>(v7282)
  t573 = extract<63:56>(v7695)
  t574 = extract<55:48>(v7695)
  t575 = extract<47:40>(v7695)
  t576 = extract<39:32>(v7695)
  t577 = extract<31:24>(v7695)
  t578 = extract<23:16>(v7695)
  t579 = extract<15:8>(v7695)
  t580 = extract<63:56>(v8664)
  t581 = extract<55:48>(v8664)
  t582 = extract<47:40>(v8664)
  t583 = extract<39:32>(v8664)
  t584 = extract<31:24>(v8664)
  t585 = extract<23:16>(v8664)
  t586 = extract<15:8>(v8664)
  t587 = extract<63:56>(v8726)
  t588 = extract<55:48>(v8726)
  t589 = extract<47:40>(v8726)
  t590 = extract<39:32>(v8726)
  t591 = extract<31:24>(v8726)
  t592 = extract<23:16>(v8726)
  t593 = extract<15:8>(v8726)
  t594 = extract<63:56>(v9322)
  t595 = extract<55:48>(v9322)
  t596 = extract<47:40>(v9322)
  t597 = extract<39:32>(v9322)
  t598 = extract<31:24>(v9322)
  t599 = extract<23:16>(v9322)
  t600 = extract<15:8>(v9322)
  t601 = extract<63:56>(v9711)
  t602 = extract<55:48>(v9711)
  t603 = extract<47:40>(v9711)
  t604 = extract<39:32>(v9711)
  t605 = extract<31:24>(v9711)
  t606 = extract<23:16>(v9711)
  t607 = extract<15:8>(v9711)
  t608 = extract<63:56>(v10018)
  t609 = extract<55:48>(v10018)
  t610 = extract<47:40>(v10018)
  t611 = extract<39:32>(v10018)
  t612 = extract<31:24>(v10018)
  t613 = extract<23:16>(v10018)
  t614 = extract<15:8>(v10018)
  t615 = extract<63:56>(v10030)
  t616 = extract<55:48>(v10030)
  t617 = extract<47:40>(v10030)
  t618 = extract<39:32>(v10030)
  t619 = extract<31:24>(v10030)
  t620 = extract<23:16>(v10030)
  t621 = extract<15:8>(v10030)
  t622 = extract<63:56>(v10038)
  t623 = extract<55:48>(v10038)
  t624 = extract<47:40>(v10038)
  t625 = extract<39:32>(v10038)
  t626 = extract<31:24>(v10038)
  t627 = extract<23:16>(v10038)
  t628 = extract<15:8>(v10038)
  t629 = extract<63:56>(v10096)
  t630 = extract<55:48>(v10096)
  t631 = extract<47:40>(v10096)
  t632 = extract<39:32>(v10096)
  t633 = extract<31:24>(v10096)
  t634 = extract<23:16>(v10096)
  t635 = extract<15:8>(v10096)
  t636 = extract<63:56>(v10338)
  t637 = extract<55:48>(v10338)
  t638 = extract<47:40>(v10338)
  t639 = extract<39:32>(v10338)
  t640 = extract<31:24>(v10338)
  t641 = extract<23:16>(v10338)
  t642 = extract<15:8>(v10338)
  t643 = extract<63:56>(v10385)
  t644 = extract<55:48>(v10385)
  t645 = extract<47:40>(v10385)
  t646 = extract<39:32>(v10385)
  t647 = extract<31:24>(v10385)
  t648 = extract<23:16>(v10385)
  t649 = extract<15:8>(v10385)
  t650 = extract<63:56>(v10068)
  t651 = extract<55:48>(v10068)
  t652 = extract<47:40>(v10068)
  t653 = extract<39:32>(v10068)
  t654 = extract<31:24>(v10068)
  t655 = extract<23:16>(v10068)
  t656 = extract<15:8>(v10068)
  t657 = extract<63:56>(v10048)
  t658 = extract<55:48>(v10048)
  t659 = extract<47:40>(v10048)
  t660 = extract<39:32>(v10048)
  t661 = extract<31:24>(v10048)
  t662 = extract<23:16>(v10048)
  t663 = extract<15:8>(v10048)
  t664 = extract<63:56>(v10463)
  t665 = extract<55:48>(v10463)
  t666 = extract<47:40>(v10463)
  t667 = extract<39:32>(v10463)
  t668 = extract<31:24>(v10463)
  t669 = extract<23:16>(v10463)
  t670 = extract<15:8>(v10463)
  t671 = extract<63:56>(v10052)
  t672 = extract<55:48>(v10052)
  t673 = extract<47:40>(v10052)
  t674 = extract<39:32>(v10052)
  t675 = extract<31:24>(v10052)
  t676 = extract<23:16>(v10052)
  t677 = extract<15:8>(v10052)
  t678 = extract<63:56>(v10060)
  t679 = extract<55:48>(v10060)
  t680 = extract<47:40>(v10060)
  t681 = extract<39:32>(v10060)
  t682 = extract<31:24>(v10060)
  t683 = extract<23:16>(v10060)
  t684 = extract<15:8>(v10060)
  t685 = extract<63:56>(v10460)
  t686 = extract<55:48>(v10460)
  t687 = extract<47:40>(v10460)
  t688 = extract<39:32>(v10460)
  t689 = extract<31:24>(v10460)
  t690 = extract<23:16>(v10460)
  t691 = extract<15:8>(v10460)
  t692 = extract<63:56>(v10074)
  t693 = extract<55:48>(v10074)
  t694 = extract<47:40>(v10074)
  t695 = extract<39:32>(v10074)
  t696 = extract<31:24>(v10074)
  t697 = extract<23:16>(v10074)
  t698 = extract<15:8>(v10074)
  t699 = extract<63:56>(v10903)
  t700 = extract<55:48>(v10903)
  t701 = extract<47:40>(v10903)
  t702 = extract<39:32>(v10903)
  t703 = extract<31:24>(v10903)
  t704 = extract<23:16>(v10903)
  t705 = extract<15:8>(v10903)
  t706 = extract<31:0>(v10963)
  t707 = -(v10946)
  t708 = (v11003 - v10953)
  t709 = ((extract<31:0>(v11001) + v10977) + zext<?>(v11012))
  t710 = extract<63:56>(v11374)
  t711 = extract<55:48>(v11374)
  t712 = extract<47:40>(v11374)
  t713 = extract<39:32>(v11374)
  t714 = extract<31:24>(v11374)
  t715 = extract<23:16>(v11374)
  t716 = extract<15:8>(v11374)
  t717 = extract<63:56>(v11400)
  t718 = extract<55:48>(v11400)
  t719 = extract<47:40>(v11400)
  t720 = extract<39:32>(v11400)
  t721 = extract<31:24>(v11400)
  t722 = extract<23:16>(v11400)
  t723 = extract<15:8>(v11400)
  t724 = extract<63:56>(v11413)
  t725 = extract<55:48>(v11413)
  t726 = extract<47:40>(v11413)
  t727 = extract<39:32>(v11413)
  t728 = extract<31:24>(v11413)
  t729 = extract<23:16>(v11413)
  t730 = extract<15:8>(v11413)
  t731 = extract<63:56>(v11428)
  t732 = extract<55:48>(v11428)
  t733 = extract<47:40>(v11428)
  t734 = extract<39:32>(v11428)
  t735 = extract<31:24>(v11428)
  t736 = extract<23:16>(v11428)
  t737 = extract<15:8>(v11428)
  t738 = extract<63:56>(v11441)
  t739 = extract<55:48>(v11441)
  t740 = extract<47:40>(v11441)
  t741 = extract<39:32>(v11441)
  t742 = extract<31:24>(v11441)
  t743 = extract<23:16>(v11441)
  t744 = extract<15:8>(v11441)
  t745 = extract<63:56>(v11454)
  t746 = extract<55:48>(v11454)
  t747 = extract<47:40>(v11454)
  t748 = extract<39:32>(v11454)
  t749 = extract<31:24>(v11454)
  t750 = extract<23:16>(v11454)
  t751 = extract<15:8>(v11454)
  t752 = extract<31:0>(v5118)
  t753 = -(v11915)
  t754 = (v11979 & 0x7ff)
  t755 = extract<31:0>(v11862)
  t756 = (v11998 - v11915)
  t757 = (v12001 & 0x7ff)
  t758 = (v12018 >> 0xb)
  t759 = (v11915 >> 0xb)
  t760 = (extract<15:0>(v11990) - extract<15:0>(v12010))
  t761 = (v12021 + extract<31:0>(v12065))
  t762 = (v12083 - v12042)
  t763 = (v12094 - extract<31:0>(v12081))
  t764 = (v12103 << 0xb)
  t765 = (v12114 | v12010)
  t766 = (v12103 & 0x7ff)
  t767 = (extract<31:0>(v11862) >> 0x16)
  t768 = (v11915 >> 0x16)
  t769 = (v12083 & 0x7ff)
  t770 = (extract<31:0>(v12168) & extract<31:0>(v12065))
  t771 = (v12042 + extract<31:0>(v12081))
  t772 = -(v12178)
  t773 = (v12187 & 0x7ff)
  t774 = (extract<15:0>(v12196) - extract<15:0>(v12130))
  t775 = (extract<31:0>(v12219) | v12170)
  t776 = (extract<31:0>(v12252) & extract<31:0>(v12081))
  t777 = (v12254 | extract<31:0>(v12250))
  t778 = (v12262 + v12146)
  t779 = (v12221 + v12138)
  t780 = (v12279 - v12270)
  t781 = (v12288 << 0x16)
  t782 = (v12122 & 0x3fffff)
  t783 = (v12305 | v12297)
  t784 = extract<31:24>(v12313)
  t785 = extract<23:16>(v12313)
  t786 = extract<15:8>(v12313)
  t787 = extract<63:56>(v12540)
  t788 = extract<55:48>(v12540)
  t789 = extract<47:40>(v12540)
  t790 = extract<39:32>(v12540)
  t791 = extract<31:24>(v12540)
  t792 = extract<23:16>(v12540)
  t793 = extract<15:8>(v12540)
  t794 = extract<63:56>(v12580)
  t795 = extract<55:48>(v12580)
  t796 = extract<47:40>(v12580)
  t797 = extract<39:32>(v12580)
  t798 = extract<31:24>(v12580)
  t799 = extract<23:16>(v12580)
  t800 = extract<15:8>(v12580)
  t801 = extract<63:56>(v12718)
  t802 = extract<55:48>(v12718)
  t803 = extract<47:40>(v12718)
  t804 = extract<39:32>(v12718)
  t805 = extract<31:24>(v12718)
  t806 = extract<23:16>(v12718)
  t807 = extract<15:8>(v12718)
  t808 = (extract<31:0>(v12736) & extract<31:0>(v12649))
  t809 = extract<63:56>(v12786)
  t810 = extract<55:48>(v12786)
  t811 = extract<47:40>(v12786)
  t812 = extract<39:32>(v12786)
  t813 = extract<31:24>(v12786)
  t814 = extract<23:16>(v12786)
  t815 = extract<15:8>(v12786)
  t816 = extract<63:56>(v13339)
  t817 = extract<55:48>(v13339)
  t818 = extract<47:40>(v13339)
  t819 = extract<39:32>(v13339)
  t820 = extract<31:24>(v13339)
  t821 = extract<23:16>(v13339)
  t822 = extract<15:8>(v13339)
  t823 = extract<63:56>(v13794)
  t824 = extract<55:48>(v13794)
  t825 = extract<47:40>(v13794)
  t826 = extract<39:32>(v13794)
  t827 = extract<31:24>(v13794)
  t828 = extract<23:16>(v13794)
  t829 = extract<15:8>(v13794)
  t830 = (extract<31:0>(v14717) & 0x719704)
  t831 = (v14701 - v14694)
  t832 = (extract<31:0>(v14747) | v14724)
  t833 = (v14694 - v14659)
  t834 = (extract<31:0>(v14710) + zext<?>(v14759))
  t835 = (v14765 - v14749)
  t836 = (v14774 + 0x38cb82)
  t837 = (((v15168 == 0) ? 0x1 : 0x0) | 0x1)
  t838 = zext<?>(v15179)
  t839 = extract<63:56>(v14901)
  t840 = extract<55:48>(v14901)
  t841 = extract<47:40>(v14901)
  t842 = extract<39:32>(v14901)
  t843 = extract<31:24>(v14901)
  t844 = extract<23:16>(v14901)
  t845 = extract<15:8>(v14901)
  t846 = extract<63:56>(v15117)
  t847 = extract<55:48>(v15117)
  t848 = extract<47:40>(v15117)
  t849 = extract<39:32>(v15117)
  t850 = extract<31:24>(v15117)
  t851 = extract<23:16>(v15117)
  t852 = extract<15:8>(v15117)
  t853 = extract<63:56>(v15259)
  t854 = extract<55:48>(v15259)
  t855 = extract<47:40>(v15259)
  t856 = extract<39:32>(v15259)
  t857 = extract<31:24>(v15259)
  t858 = extract<23:16>(v15259)
  t859 = extract<15:8>(v15259)
  t860 = extract<63:56>(v15532)
  t861 = extract<55:48>(v15532)
  t862 = extract<47:40>(v15532)
  t863 = extract<39:32>(v15532)
  t864 = extract<31:24>(v15532)
  t865 = extract<23:16>(v15532)
  t866 = extract<15:8>(v15532)
  t867 = (v15656 - v15639)
  t868 = ((extract<31:0>(v15669) + 0xffffffff) + zext<?>(v15678))
  t869 = extract<63:56>(v16078)
  t870 = extract<55:48>(v16078)
  t871 = extract<47:40>(v16078)
  t872 = extract<39:32>(v16078)
  t873 = extract<31:24>(v16078)
  t874 = extract<23:16>(v16078)
  t875 = extract<15:8>(v16078)
  t876 = extract<63:56>(v16118)
  t877 = extract<55:48>(v16118)
  t878 = extract<47:40>(v16118)
  t879 = extract<39:32>(v16118)
  t880 = extract<31:24>(v16118)
  t881 = extract<23:16>(v16118)
  t882 = extract<15:8>(v16118)
  t883 = extract<63:56>(v16157)
  t884 = extract<55:48>(v16157)
  t885 = extract<47:40>(v16157)
  t886 = extract<39:32>(v16157)
  t887 = extract<31:24>(v16157)
  t888 = extract<23:16>(v16157)
  t889 = extract<15:8>(v16157)
  t890 = extract<63:56>(v16266)
  t891 = extract<55:48>(v16266)
  t892 = extract<47:40>(v16266)
  t893 = extract<39:32>(v16266)
  t894 = extract<31:24>(v16266)
  t895 = extract<23:16>(v16266)
  t896 = extract<15:8>(v16266)
  t897 = extract<63:56>(v16279)
  t898 = extract<55:48>(v16279)
  t899 = extract<47:40>(v16279)
  t900 = extract<39:32>(v16279)
  t901 = extract<31:24>(v16279)
  t902 = extract<23:16>(v16279)
  t903 = extract<15:8>(v16279)
  t904 = extract<63:56>(v16318)
  t905 = extract<55:48>(v16318)
  t906 = extract<47:40>(v16318)
  t907 = extract<39:32>(v16318)
  t908 = extract<31:24>(v16318)
  t909 = extract<23:16>(v16318)
  t910 = extract<15:8>(v16318)
  t911 = extract<63:56>(v16420)
  t912 = extract<55:48>(v16420)
  t913 = extract<47:40>(v16420)
  t914 = extract<39:32>(v16420)
  t915 = extract<31:24>(v16420)
  t916 = extract<23:16>(v16420)
  t917 = extract<15:8>(v16420)
  t918 = extract<63:56>(v16582)
  t919 = extract<55:48>(v16582)
  t920 = extract<47:40>(v16582)
  t921 = extract<39:32>(v16582)
  t922 = extract<31:24>(v16582)
  t923 = extract<23:16>(v16582)
  t924 = extract<15:8>(v16582)
  t925 = extract<63:56>(v16613)
  t926 = extract<55:48>(v16613)
  t927 = extract<47:40>(v16613)
  t928 = extract<39:32>(v16613)
  t929 = extract<31:24>(v16613)
  t930 = extract<23:16>(v16613)
  t931 = extract<15:8>(v16613)
  t932 = extract<63:56>(v16877)
  t933 = extract<55:48>(v16877)
  t934 = extract<47:40>(v16877)
  t935 = extract<39:32>(v16877)
  t936 = extract<31:24>(v16877)
  t937 = extract<23:16>(v16877)
  t938 = extract<15:8>(v16877)
  t939 = extract<63:56>(v16915)
  t940 = extract<55:48>(v16915)
  t941 = extract<47:40>(v16915)
  t942 = extract<39:32>(v16915)
  t943 = extract<31:24>(v16915)
  t944 = extract<23:16>(v16915)
  t945 = extract<15:8>(v16915)
  t946 = extract<63:56>(v16975)
  t947 = extract<55:48>(v16975)
  t948 = extract<47:40>(v16975)
  t949 = extract<39:32>(v16975)
  t950 = extract<31:24>(v16975)
  t951 = extract<23:16>(v16975)
  t952 = extract<15:8>(v16975)
  t953 = (v20945 - v20952)
  t954 = (v21029 - v21036)
  t955 = (v21106 - v21113)
  t956 = (extract<31:0>(v21125) & extract<31:0>(v21053))
  t957 = extract<63:56>(v21193)
  t958 = extract<55:48>(v21193)
  t959 = extract<47:40>(v21193)
  t960 = extract<39:32>(v21193)
  t961 = extract<31:24>(v21193)
  t962 = extract<23:16>(v21193)
  t963 = extract<15:8>(v21193)
  t964 = extract<63:56>(v21674)
  t965 = extract<55:48>(v21674)
  t966 = extract<47:40>(v21674)
  t967 = extract<39:32>(v21674)
  t968 = extract<31:24>(v21674)
  t969 = extract<23:16>(v21674)
  t970 = extract<15:8>(v21674)
  t971 = extract<63:56>(v22167)
  t972 = extract<55:48>(v22167)
  t973 = extract<47:40>(v22167)
  t974 = extract<39:32>(v22167)
  t975 = extract<31:24>(v22167)
  t976 = extract<23:16>(v22167)
  t977 = extract<15:8>(v22167)
  t978 = extract<63:56>(v22522)
  t979 = extract<55:48>(v22522)
  t980 = extract<47:40>(v22522)
  t981 = extract<39:32>(v22522)
  t982 = extract<31:24>(v22522)
  t983 = extract<23:16>(v22522)
  t984 = extract<15:8>(v22522)
  t985 = extract<63:56>(v22874)
  t986 = extract<55:48>(v22874)
  t987 = extract<47:40>(v22874)
  t988 = extract<39:32>(v22874)
  t989 = extract<31:24>(v22874)
  t990 = extract<23:16>(v22874)
  t991 = extract<15:8>(v22874)
  t992 = extract<63:56>(v23152)
  t993 = extract<55:48>(v23152)
  t994 = extract<47:40>(v23152)
  t995 = extract<39:32>(v23152)
  t996 = extract<31:24>(v23152)
  t997 = extract<23:16>(v23152)
  t998 = extract<15:8>(v23152)
  t999 = extract<31:0>(v23417)
  t1000 = (v23457 - 0xab563855)
  t1001 = (extract<31:0>(v23715) - 0xf9ba788a)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422fe8b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a16085: mov rbp, rsp
    rbp = v2770;

    // 0x142a1608f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142a1609a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142a160a3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142a160ac: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142a160b8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142a160c4: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142a160d3: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142a16131: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142a16140: imul rdx, rsi
    rdx = v2955;

    // 0x142a16144: add rax, rcx
    rax = t1;

    // 0x142a16147: add rax, rdx
    rax = t2;

    // 0x142a1614a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142a16159: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142a16168: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x142a16174: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a16183: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142a161b5: mov rdx, rcx
    rdx = v3076;

    // 0x142a161b8: mov r11, rcx
    r11 = v3076;

    // 0x142a161bb: xor rdx, rax
    rdx = v3078;

    // 0x142a161c2: mov rcx, rdx
    rcx = v3091;

    // 0x142a161c9: mov r9, rdx
    r9 = v3091;

    // 0x142a161dd: mov rdi, r11
    rdi = v3082;

    // 0x142a161e0: xor rdi, rsi
    rdi = v3120;

    // 0x142a161e7: mov rcx, rdi
    rcx = v3131;

    // 0x142a161ee: mov r8, rdi
    r8 = v3131;

    // 0x142a16209: mov r10, r9
    r10 = v3167;

    // 0x142a16219: mov r9, rax
    r9 = v3193;

    // 0x142a1622a: mov rdx, r11
    rdx = v3082;

    // 0x142a1622d: xor rdx, rax
    rdx = v3213;

    // 0x142a16234: mov rcx, rdx
    rcx = v3224;

    // 0x142a1623b: mov rsi, rdx
    rsi = v3224;

    // 0x142a16264: sub rdi, rbx
    rdi = t3;

    // 0x142a16267: mov r13, rdi
    r13 = v3286;

    // 0x142a1626a: sub r13, rax
    r13 = t4;

    // 0x142a16277: add r13, rax
    r13 = t5;

    // 0x142a162a4: mov r8, r11
    r8 = v3082;

    // 0x142a162a7: xor r8, rsi
    r8 = v3361;

    // 0x142a162ae: mov rcx, r8
    rcx = v3372;

    // 0x142a162b5: mov r14, r8
    r14 = v3372;

    // 0x142a162ef: mov rsi, r11
    rsi = v3082;

    // 0x142a162f2: xor rsi, rax
    rsi = v3462;

    // 0x142a162f9: mov rcx, rsi
    rcx = v3473;

    // 0x142a16300: mov r9, rsi
    r9 = v3473;

    // 0x142a16314: mov r14, r11
    r14 = v3082;

    // 0x142a16317: xor r14, r8
    r14 = v3502;

    // 0x142a1631e: mov rcx, r14
    rcx = v3513;

    // 0x142a16325: mov r15, r14
    r15 = v3513;

    // 0x142a16340: mov r10, r9
    r10 = v3549;

    // 0x142a16350: mov r9, rax
    r9 = v3575;

    // 0x142a16361: mov rsi, r11
    rsi = v3082;

    // 0x142a16364: xor rsi, rax
    rsi = v3595;

    // 0x142a1636b: mov rcx, rsi
    rcx = v3606;

    // 0x142a16372: mov r8, rsi
    r8 = v3606;

    // 0x142a163b0: mov r8, r11
    r8 = v3082;

    // 0x142a163b3: xor r8, rsi
    r8 = v3700;

    // 0x142a163ba: mov rcx, r8
    rcx = v3711;

    // 0x142a163c1: mov r14, r8
    r14 = v3711;

    // 0x142a16408: sub rdi, rbx
    rdi = t6;

    // 0x142a16415: mov r9, r11
    r9 = v3082;

    // 0x142a16418: mov r14, r11
    r14 = v3082;

    // 0x142a1641b: xor r14, r8
    r14 = v3817;

    // 0x142a16422: mov rcx, r14
    rcx = v3830;

    // 0x142a16429: mov r11, r14
    r11 = v3830;

    // 0x142a1643d: add r15, rdi
    r15 = t7;

    // 0x142a16451: mov r14, r9
    r14 = v3819;

    // 0x142a16454: xor r14, r8
    r14 = v3880;

    // 0x142a1645b: mov rcx, r14
    rcx = v3891;

    // 0x142a16462: mov rdi, r14
    rdi = v3891;

    // 0x142a16480: mov r14, r9
    r14 = v3819;

    // 0x142a16483: xor r14, r8
    r14 = v3938;

    // 0x142a1648a: mov rcx, r14
    rcx = v3949;

    // 0x142a16498: mov r12, r14
    r12 = v3949;

    // 0x142a164bd: or rdx, r10
    rdx = v3460;

    // 0x142a164c7: imul r13, rdx
    r13 = v3306;

    // 0x142a164f2: mov r14, r9
    r14 = v3819;

    // 0x142a164f5: xor r14, r8
    r14 = v4086;

    // 0x142a164fc: mov rcx, r14
    rcx = v4097;

    // 0x142a16503: mov r12, r14
    r12 = v4097;

    // 0x142a16549: mov r8, r9
    r8 = v3819;

    // 0x142a1654c: mov r12, r9
    r12 = v3819;

    // 0x142a1654f: xor r12, r10
    r12 = v4198;

    // 0x142a16556: mov rcx, r12
    rcx = v4211;

    // 0x142a1655d: mov rsi, r12
    rsi = v4211;

    // 0x142a16571: mov rdx, r9
    rdx = v3819;

    // 0x142a16574: xor rdx, rdi
    rdx = v4240;

    // 0x142a1657b: mov rcx, rdx
    rcx = v4251;

    // 0x142a16582: mov rax, rdx
    rax = v4251;

    // 0x142a1659d: mov r9, rsi
    r9 = v4287;

    // 0x142a165b7: mov rsi, r8
    rsi = v4200;

    // 0x142a165ba: xor rsi, rax
    rsi = v4320;

    // 0x142a165c1: mov rcx, rsi
    rcx = v4331;

    // 0x142a165c8: mov rdi, rsi
    rdi = v4331;

    // 0x142a16600: mov rdx, r8
    rdx = v4200;

    // 0x142a16603: mov r12, r8
    r12 = v4200;

    // 0x142a16606: xor rdx, rax
    rdx = v4414;

    // 0x142a1660d: mov rcx, rdx
    rcx = v4427;

    // 0x142a16614: mov rsi, rdx
    rsi = v4427;

    // 0x142a1663f: mov rsi, rax
    rsi = v4488;

    // 0x142a1664f: mov rdi, rax
    rdi = v4499;

    // 0x142a16659: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2870;

    // 0x142a16664: mov r8, rdx
    r8 = v4520;

    // 0x142a1666d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2912;

    // 0x142a16675: mov rcx, r14
    rcx = v4185;

    // 0x142a16678: or rcx, rsi
    rcx = v4572;

    // 0x142a1667b: mov r10, rsi
    r10 = v4495;

    // 0x142a16685: imul r15, rcx
    r15 = v3861;

    // 0x142a16689: add r15, rdi
    r15 = t8;

    // 0x142a1668c: sub r15, r13
    r15 = t9;

    // 0x142a1668f: imul r15, rdx
    r15 = v4606;

    // 0x142a16693: mov rdi, rdx
    rdi = v4558;

    // 0x142a166a0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3022;

    // 0x142a166a4: add r9, rdx
    r9 = t10;

    // 0x142a166a7: add r9, qword ptr [rbp - 0x30]
    r9 = t11;

    // 0x142a166b2: add r13, r9
    r13 = t12;

    // 0x142a166c2: sub rdx, r13
    rdx = t13;

    // 0x142a166d2: add rsi, rdx
    rsi = t14;

    // 0x142a166df: add rax, rsi
    rax = t15;

    // 0x142a166ef: add rsi, rdx
    rsi = t16;

    // 0x142a166fc: add r15, rsi
    r15 = t17;

    // 0x142a1670c: add rsi, rdx
    rsi = t18;

    // 0x142a16719: add r9, rsi
    r9 = t19;

    // 0x142a16729: add rsi, rdx
    rsi = t20;

    // 0x142a16736: add rdx, rsi
    rdx = t21;

    // 0x142a16739: mov rbx, rdx
    rbx = v4781;

    // 0x142a16749: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2844;

    // 0x142a16753: mov r14, rsi
    r14 = v4802;

    // 0x142a16780: imul rbx, rcx
    rbx = v4789;

    // 0x142a16784: imul r14, rcx
    r14 = v4849;

    // 0x142a16791: sub r15, rax
    r15 = v4869;

    // 0x142a16794: mov rdx, r13
    rdx = v4671;

    // 0x142a16797: add rax, r13
    rax = v4671;

    // 0x142a1679a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4020;

    // 0x142a167a1: imul r9, rcx
    r9 = v4754;

    // 0x142a167a5: sub rbx, r9
    rbx = t22;

    // 0x142a167a8: add r9, r13
    r9 = t23;

    // 0x142a167b2: imul rsi, rcx
    rsi = v4822;

    // 0x142a16801: imul rsi, rdi
    rsi = v4983;

    // 0x142a16819: mov r9, r12
    r9 = v4418;

    // 0x142a16823: mov rsi, r12
    rsi = v4418;

    // 0x142a16826: xor rsi, rdx
    rsi = v5032;

    // 0x142a1682d: mov rcx, rsi
    rcx = v5056;

    // 0x142a16834: mov r8, rsi
    r8 = v5056;

    // 0x142a1683b: shr r8, cl
    r8 = v5071;

    // 0x142a16857: imul rbx, rdi
    rbx = v4897;

    // 0x142a16862: imul r14, rdi
    r14 = v4947;

    // 0x142a1687c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3421;

    // 0x142a16896: xor r9, rax
    r9 = v5178;

    // 0x142a1689d: mov rcx, r9
    rcx = v5187;

    // 0x142a168a4: mov r10, r9
    r10 = v5187;

    // 0x142a168ae: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3348;

    // 0x142a168ca: sub r10, rdx
    r10 = v5247;

    // 0x142a168e4: mov r13, r8
    r13 = v5174;

    // 0x142a168e7: xor r13, r12
    r13 = v5276;

    // 0x142a168ee: mov rcx, r13
    rcx = v5287;

    // 0x142a168f5: mov r15, r13
    r15 = v5287;

    // 0x142a16909: mov r10, r8
    r10 = v5174;

    // 0x142a1690c: mov r14, r8
    r14 = v5174;

    // 0x142a1690f: xor r10, rsi
    r10 = v5316;

    // 0x142a16916: mov rcx, r10
    rcx = v5329;

    // 0x142a1691d: mov r9, r10
    r9 = v5329;

    // 0x142a1694f: mov rbx, r8
    rbx = v5174;

    // 0x142a16952: xor rbx, r10
    rbx = v5396;

    // 0x142a16959: mov rcx, rbx
    rcx = v5407;

    // 0x142a16960: mov r15, rbx
    r15 = v5407;

    // 0x142a169a1: mov r10, r8
    r10 = v5174;

    // 0x142a169a4: xor r10, rsi
    r10 = v5494;

    // 0x142a169ab: mov rcx, r10
    rcx = v5505;

    // 0x142a169b2: mov rbx, r10
    rbx = v5505;

    // 0x142a169df: mov r8, rcx
    r8 = v5579;

    // 0x142a169ec: mov r10, r14
    r10 = v5320;

    // 0x142a169ef: xor r10, rsi
    r10 = v5583;

    // 0x142a169f6: mov rcx, r10
    rcx = v5594;

    // 0x142a169fd: mov rbx, r10
    rbx = v5594;

    // 0x142a16a04: shr rbx, cl
    rbx = v5609;

    // 0x142a16a18: add rdi, rdx
    rdi = v5254;

    // 0x142a16a1b: sub rbx, rdi
    rbx = v5652;

    // 0x142a16a2f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2870;

    // 0x142a16a33: mov rax, qword ptr [rbp - 0x50]
    rax = v2912;

    // 0x142a16a4b: sub r9, rdx
    r9 = v5713;

    // 0x142a16a4e: imul r9, rcx
    r9 = v5715;

    // 0x142a16a52: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4146;

    // 0x142a16a68: mov r13, qword ptr [rbp - 0x68]
    r13 = v4073;

    // 0x142a16a7d: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4418;

    // 0x142a16a84: xor r10, rsi
    r10 = v5767;

    // 0x142a16a8b: mov rcx, r10
    rcx = v5778;

    // 0x142a16a92: mov r8, r10
    r8 = v5778;

    // 0x142a16aad: mov r10, r8
    r10 = v5818;

    // 0x142a16ab0: sub r10, rdi
    r10 = v5836;

    // 0x142a16ab3: sub r10, r15
    r10 = v5838;

    // 0x142a16ac3: mov r8, r14
    r8 = v5320;

    // 0x142a16ac6: mov rbx, r14
    rbx = v5320;

    // 0x142a16ac9: xor rbx, r11
    rbx = v5862;

    // 0x142a16ad0: mov rcx, rbx
    rcx = v5875;

    // 0x142a16ad7: mov r14, rbx
    r14 = v5875;

    // 0x142a16aff: mov r11, r8
    r11 = v5864;

    // 0x142a16b02: xor r11, r10
    r11 = v5925;

    // 0x142a16b09: mov rcx, r11
    rcx = v5936;

    // 0x142a16b10: mov rbx, r11
    rbx = v5936;

    // 0x142a16b3b: mov rbx, r8
    rbx = v5864;

    // 0x142a16b3e: xor rbx, r11
    rbx = v5992;

    // 0x142a16b45: mov rcx, rbx
    rcx = v6003;

    // 0x142a16b4c: mov r12, rbx
    r12 = v6003;

    // 0x142a16b82: mov r11, r8
    r11 = v5864;

    // 0x142a16b85: mov r13, r8
    r13 = v5864;

    // 0x142a16b8c: xor r11, r10
    r11 = v6072;

    // 0x142a16b93: mov rcx, r11
    rcx = v6096;

    // 0x142a16b9a: mov rbx, r11
    rbx = v6096;

    // 0x142a16bcf: mov r11, r13
    r11 = v6076;

    // 0x142a16bd2: xor r11, r10
    r11 = v6169;

    // 0x142a16bd9: mov rcx, r11
    rcx = v6180;

    // 0x142a16be0: mov rbx, r11
    rbx = v6180;

    // 0x142a16c02: mov rcx, rbx
    rcx = v6229;

    // 0x142a16c05: sub rcx, rdi
    rcx = v6247;

    // 0x142a16c08: sub rcx, r15
    rcx = v6249;

    // 0x142a16c0e: sub rcx, rsi
    rcx = v6265;

    // 0x142a16c28: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4418;

    // 0x142a16c2f: mov r11, r13
    r11 = v6293;

    // 0x142a16c32: xor r11, r10
    r11 = v6291;

    // 0x142a16c39: mov rcx, r11
    rcx = v6304;

    // 0x142a16c40: mov rbx, r11
    rbx = v6304;

    // 0x142a16c4a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4495;

    // 0x142a16c5e: sub rbx, rdi
    rbx = v6353;

    // 0x142a16c61: sub rbx, r15
    rbx = v6360;

    // 0x142a16c72: sub rbx, rsi
    rbx = v6391;

    // 0x142a16c75: sub rbx, r14
    rbx = v6399;

    // 0x142a16c85: add rdx, qword ptr [rbp - 0x108]
    rdx = v2792;

    // 0x142a16c8f: add rdx, rsi
    rdx = v6433;

    // 0x142a16c92: add rdx, r14
    rdx = v6441;

    // 0x142a16ca6: mov rdx, rcx
    rdx = v6335;

    // 0x142a16cb0: add rsi, rax
    rsi = v6459;

    // 0x142a16cb7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2805;

    // 0x142a16cbb: sub rcx, qword ptr [rbp - 0x48]
    rcx = t24;

    // 0x142a16cbf: sub rcx, qword ptr [rbp - 0x30]
    rcx = t25;

    // 0x142a16ccd: add rcx, rax
    rcx = t26;

    // 0x142a16cd0: mov rax, qword ptr [rbp - 0xb0]
    rax = v3760;

    // 0x142a16ce9: mov rax, qword ptr [rbp - 0x70]
    rax = v5218;

    // 0x142a16cfd: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4499;

    // 0x142a16d04: sub rdi, rax
    rdi = v6598;

    // 0x142a16d07: sub rcx, rax
    rcx = v6523;

    // 0x142a16d0a: mov rsi, rax
    rsi = v6594;

    // 0x142a16d0d: add rsi, qword ptr [rbp - 0x98]
    rsi = v4632;

    // 0x142a16d14: mov rax, rdi
    rax = v6600;

    // 0x142a16d17: imul rax, qword ptr [rbp - 0x60]
    rax = v6626;

    // 0x142a16d1c: sub rcx, rax
    rcx = t27;

    // 0x142a16d22: add rsi, rax
    rsi = t28;

    // 0x142a16d2a: mov rax, rdi
    rax = v6640;

    // 0x142a16d2d: sub rax, rcx
    rax = v6660;

    // 0x142a16d30: add rsi, rcx
    rsi = v6648;

    // 0x142a16d33: or r8, rdx
    r8 = v6471;

    // 0x142a16d3e: add rsi, rax
    rsi = v6670;

    // 0x142a16d6f: mov rax, qword ptr [rbp - 0xe0]
    rax = v3063;

    // 0x142a16de9: lea rcx, [r12 + rax]
    rcx = v6741;

    // 0x142a16ded: imul rdx, rcx
    rdx = v6975;

    // 0x142a16df1: mov rax, rdx
    rax = v6977;

    // 0x142a16e05: mov r8, qword ptr [rbp - 0x58]
    r8 = v5864;

    // 0x142a16e09: mov r14, r8
    r14 = v6996;

    // 0x142a16e0c: xor r14, r9
    r14 = v6994;

    // 0x142a16e13: mov rcx, r14
    rcx = v7007;

    // 0x142a16e1a: mov rbx, r14
    rbx = v7007;

    // 0x142a16e2e: mov r15, r8
    r15 = v6996;

    // 0x142a16e31: xor r15, r10
    r15 = v7036;

    // 0x142a16e38: mov rcx, r15
    rcx = v7047;

    // 0x142a16e3f: mov rdx, r15
    rdx = v7047;

    // 0x142a16e71: mov rbx, r8
    rbx = v6996;

    // 0x142a16e74: xor rbx, r10
    rbx = v7114;

    // 0x142a16e7b: mov rcx, rbx
    rcx = v7125;

    // 0x142a16e82: mov r14, rbx
    r14 = v7125;

    // 0x142a16ead: mov r14, r8
    r14 = v6996;

    // 0x142a16eb0: xor r14, r10
    r14 = v7181;

    // 0x142a16eb7: mov rcx, r14
    rcx = v7192;

    // 0x142a16ebe: mov r15, r14
    r15 = v7192;

    // 0x142a16ee2: mov r13, qword ptr [rbp - 0x20]
    r13 = v6721;

    // 0x142a16eee: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x142a16ef2: sub rax, rdx
    rax = t29;

    // 0x142a16eff: add rax, rdx
    rax = t30;

    // 0x142a16f06: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5218;

    // 0x142a16f0e: mov rax, r8
    rax = v6996;

    // 0x142a16f11: add r12, r8
    r12 = v6741;

    // 0x142a16f1b: mov r9, r8
    r9 = v6996;

    // 0x142a16f22: mov rbx, r8
    rbx = v6996;

    // 0x142a16f39: mov rcx, r8
    rcx = v6996;

    // 0x142a16fcd: imul rax, r12
    rax = v7309;

    // 0x142a16fd1: mov rcx, rax
    rcx = v7606;

    // 0x142a16fde: mov rax, qword ptr [rbp - 0x18]
    rax = v2870;

    // 0x142a16ff5: mov r13, qword ptr [rbp - 0x118]
    r13 = v6977;

    // 0x142a17003: sub rcx, rdi
    rcx = v7643;

    // 0x142a17012: add rcx, rdi
    rcx = v7303;

    // 0x142a17015: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7282;

    // 0x142a17019: sub rdx, rcx
    rdx = v7693;

    // 0x142a17025: mov r9, rdx
    r9 = v7714;

    // 0x142a17068: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4905;

    // 0x142a1706f: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5118;

    // 0x142a17080: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4928;

    // 0x142a17087: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5013;

    // 0x142a1708e: mov r8, qword ptr [rbp - 0x138]
    r8 = v5133;

    // 0x142a170b3: mov rax, qword ptr [rbp - 0xe0]
    rax = v3063;

    // 0x142a170ba: add rax, rbx
    rax = v7625;

    // 0x142a170bd: imul r11, rax
    r11 = v7915;

    // 0x142a170c4: add rcx, r9
    rcx = v7718;

    // 0x142a170d1: sub r13, rcx
    r13 = v7943;

    // 0x142a170de: mov r9, qword ptr [rbp - 0x58]
    r9 = v5864;

    // 0x142a170e2: mov r10, r9
    r10 = v7955;

    // 0x142a170e5: xor r10, r15
    r10 = v7953;

    // 0x142a170ec: mov rcx, r10
    rcx = v7966;

    // 0x142a170f3: mov r8, r10
    r8 = v7966;

    // 0x142a17107: mov rax, r9
    rax = v7955;

    // 0x142a1710a: xor rax, rsi
    rax = v7995;

    // 0x142a17111: mov rcx, rax
    rcx = v8006;

    // 0x142a17118: mov rdx, rax
    rdx = v8006;

    // 0x142a1714a: mov rsi, r9
    rsi = v7955;

    // 0x142a1714d: xor rsi, rax
    rsi = v8073;

    // 0x142a17154: mov rcx, rsi
    rcx = v8084;

    // 0x142a1715b: mov r10, rsi
    r10 = v8084;

    // 0x142a17186: mov rsi, r9
    rsi = v7955;

    // 0x142a17189: xor rsi, rax
    rsi = v8140;

    // 0x142a17190: mov rcx, rsi
    rcx = v8151;

    // 0x142a17197: mov r10, rsi
    r10 = v8151;

    // 0x142a171ce: mov r15, qword ptr [rbp - 0x10]
    r15 = v7695;

    // 0x142a171d2: sub r15, qword ptr [rbp - 0x20]
    r15 = v8239;

    // 0x142a171d6: sub r15, rcx
    r15 = v8241;

    // 0x142a171de: mov rdx, r9
    rdx = v7955;

    // 0x142a171e1: mov r9, rbx
    r9 = v7625;

    // 0x142a171e4: add r9, rdx
    r9 = v8263;

    // 0x142a171ed: mov r8, rdx
    r8 = v8261;

    // 0x142a1725d: mov rsi, qword ptr [rbp - 0x120]
    rsi = v7542;

    // 0x142a1726f: mov rax, rsi
    rax = v8438;

    // 0x142a17279: imul rax, r9
    rax = v8265;

    // 0x142a1728e: mov r11, qword ptr [rbp - 0x78]
    r11 = v7257;

    // 0x142a1729c: add rdi, rdx
    rdi = v8515;

    // 0x142a1729f: add rdi, qword ptr [rbp - 0x128]
    rdi = v7670;

    // 0x142a172a6: add rdi, qword ptr [rbp - 0x20]
    rdi = v7714;

    // 0x142a172ad: sub r13, rcx
    r13 = v8558;

    // 0x142a172b0: add rdi, rcx
    rdi = v8235;

    // 0x142a172b3: sub r13, r15
    r13 = v8566;

    // 0x142a172b6: add rdi, r15
    rdi = v8257;

    // 0x142a172b9: mov r12, qword ptr [rbp - 0x48]
    r12 = v6678;

    // 0x142a172c1: add rdi, r13
    rdi = v8600;

    // 0x142a172c4: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4185;

    // 0x142a172cf: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7829;

    // 0x142a172d3: mov r9, qword ptr [rbp - 0x168]
    r9 = v2831;

    // 0x142a172da: sub rcx, r9
    rcx = t31;

    // 0x142a172df: mov rax, qword ptr [rbp - 0x148]
    rax = v5561;

    // 0x142a172ed: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2673;

    // 0x142a172f4: mov rax, qword ptr [rbp - 0x50]
    rax = v6484;

    // 0x142a172fb: mov rax, qword ptr [rbp - 0x98]
    rax = v6700;

    // 0x142a17317: mov r8, qword ptr [rbp - 0x60]
    r8 = v5693;

    // 0x142a17320: or rdx, r12
    rdx = v8708;

    // 0x142a17323: imul rdx, rcx
    rdx = v8625;

    // 0x142a17327: add rdx, r9
    rdx = t32;

    // 0x142a1734c: mov r10, qword ptr [rbp - 0x170]
    r10 = v2996;

    // 0x142a17353: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3063;

    // 0x142a1735a: sub r10, rbx
    r10 = v8772;

    // 0x142a1735d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5218;

    // 0x142a1736d: mov r14, qword ptr [rbp - 0x58]
    r14 = v5864;

    // 0x142a17371: sub r14, rbx
    r14 = v8810;

    // 0x142a17374: sub r14, rcx
    r14 = v8812;

    // 0x142a17377: mov rsi, r14
    rsi = v8820;

    // 0x142a1737a: mov r13, qword ptr [rbp - 0x80]
    r13 = v3782;

    // 0x142a17382: add rcx, rsi
    rcx = v8832;

    // 0x142a17385: add rbx, rcx
    rbx = v8836;

    // 0x142a17388: sub r10, rcx
    r10 = v8776;

    // 0x142a1738b: mov rdi, r10
    rdi = v8852;

    // 0x142a1738e: mov rax, qword ptr [rbp - 0x38]
    rax = v5623;

    // 0x142a17396: add rcx, rdi
    rcx = v8864;

    // 0x142a173a4: add rbx, r9
    rbx = v8888;

    // 0x142a173a7: sub r10, r9
    r10 = v8852;

    // 0x142a173aa: add rdi, rsi
    rdi = v8832;

    // 0x142a173ad: sub r14, rdi
    r14 = v8820;

    // 0x142a173b0: sub r14, rcx
    r14 = v8914;

    // 0x142a173b3: mov r15, qword ptr [rbp - 0x68]
    r15 = v5749;

    // 0x142a173bb: add rbx, r10
    rbx = v8932;

    // 0x142a173be: sub r14, r10
    r14 = v8922;

    // 0x142a173c1: mov rdx, r12
    rdx = v8598;

    // 0x142a173c8: add r14, rbx
    r14 = v8936;

    // 0x142a173cb: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x142a173e8: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4418;

    // 0x142a173f3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4020;

    // 0x142a17408: mov r10, rdi
    r10 = v8991;

    // 0x142a1740f: add r10, rsi
    r10 = v8985;

    // 0x142a1741a: add rsi, qword ptr [rbp - 0x178]
    rsi = v3009;

    // 0x142a17425: add rsi, rdi
    rsi = v9017;

    // 0x142a1742c: add r10, rsi
    r10 = v9037;

    // 0x142a1742f: sub rdi, rsi
    rdi = v9025;

    // 0x142a17444: add r9, rdi
    r9 = v9049;

    // 0x142a17447: add rcx, rdi
    rcx = v9049;

    // 0x142a1744a: mov rsi, r9
    rsi = v9067;

    // 0x142a1744d: mov r14, r8
    r14 = v8699;

    // 0x142a17454: add r10, rsi
    r10 = v9087;

    // 0x142a17457: sub rcx, rsi
    rcx = v9075;

    // 0x142a1745a: sub r9, rsi
    r9 = v9067;

    // 0x142a17461: add r10, rcx
    r10 = v9115;

    // 0x142a17464: sub r9, rcx
    r9 = v9107;

    // 0x142a17467: mov r8, rdx
    r8 = v8952;

    // 0x142a1746e: add r9, r10
    r9 = v9119;

    // 0x142a17471: mov rdx, r12
    rdx = v8966;

    // 0x142a1747c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2963;

    // 0x142a17483: mov rcx, rsi
    rcx = v9162;

    // 0x142a17486: mov r9, qword ptr [rbp - 0x28]
    r9 = v7829;

    // 0x142a1748a: sub rcx, r9
    rcx = v9164;

    // 0x142a1748d: mov rax, qword ptr [rbp - 0x30]
    rax = v6554;

    // 0x142a17491: imul rax, rcx
    rax = v9168;

    // 0x142a17495: sub rcx, rax
    rcx = t33;

    // 0x142a17498: lea rdi, [rax + r9]
    rdi = v9178;

    // 0x142a1749c: sub r9, rsi
    r9 = t34;

    // 0x142a1749f: mov rbx, r13
    rbx = v8830;

    // 0x142a174a6: mov rsi, r9
    rsi = v9192;

    // 0x142a174a9: lea r9, [rcx + rbx]
    r9 = v9182;

    // 0x142a174b1: add rdi, r9
    rdi = v9190;

    // 0x142a174b4: sub rcx, r9
    rcx = v9182;

    // 0x142a174bf: mov r9, rcx
    r9 = v9222;

    // 0x142a174c2: mov r12, qword ptr [rbp - 0x38]
    r12 = v5623;

    // 0x142a174ca: add rdi, r9
    rdi = v9214;

    // 0x142a174cd: lea r10, [rcx + rsi]
    r10 = v9222;

    // 0x142a174d1: sub r10, r9
    r10 = v9250;

    // 0x142a174d4: sub rcx, r9
    rcx = v9222;

    // 0x142a174d7: mov r9, r10
    r9 = v9252;

    // 0x142a174da: imul r9, r14
    r9 = v9268;

    // 0x142a174de: add rdi, r9
    rdi = t35;

    // 0x142a174e1: sub rcx, r9
    rcx = t36;

    // 0x142a174e4: sub r10, r9
    r10 = t37;

    // 0x142a174eb: add rdi, rcx
    rdi = v9274;

    // 0x142a174ee: sub r10, rcx
    r10 = v9290;

    // 0x142a174f5: add r10, rdi
    r10 = v9302;

    // 0x142a174ff: mov r10, rdx
    r10 = v9149;

    // 0x142a17502: mov rax, qword ptr [rbp - 0x40]
    rax = v7643;

    // 0x142a17506: sub rax, r11
    rax = v9343;

    // 0x142a1750d: mov r9, qword ptr [rbp - 0x180]
    r9 = v3035;

    // 0x142a17514: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7257;

    // 0x142a17518: sub r9, rdi
    r9 = t38;

    // 0x142a1751b: sub r9, r11
    r9 = v9361;

    // 0x142a1751e: sub r9, rax
    r9 = v9369;

    // 0x142a17521: mov r8, rax
    r8 = v9353;

    // 0x142a1752e: add r9, rax
    r9 = t39;

    // 0x142a17542: sub rcx, r11
    rcx = v9406;

    // 0x142a17549: sub rcx, r8
    rcx = v9414;

    // 0x142a17550: mov r11, r12
    r11 = v9236;

    // 0x142a1755d: sub r8, rdx
    r8 = v9438;

    // 0x142a17560: mov rax, qword ptr [rbp - 0xa8]
    rax = v8214;

    // 0x142a1756a: sub rax, r9
    rax = v9450;

    // 0x142a17571: sub rcx, r9
    rcx = v9424;

    // 0x142a17574: sub rcx, rax
    rcx = v9470;

    // 0x142a17588: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8515;

    // 0x142a1758f: add rcx, rdx
    rcx = v9422;

    // 0x142a17592: sub r8, r9
    r8 = v9496;

    // 0x142a17595: add rcx, r9
    rcx = v9432;

    // 0x142a17598: sub r8, rax
    r8 = v9514;

    // 0x142a1759b: add rcx, rax
    rcx = v9466;

    // 0x142a175a2: sub r8, rdi
    r8 = v9530;

    // 0x142a175a5: add rcx, rdi
    rcx = v9546;

    // 0x142a175a8: mov r9, qword ptr [rbp - 0x48]
    r9 = v6678;

    // 0x142a175b0: add rcx, r8
    rcx = v9568;

    // 0x142a175ba: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3048;

    // 0x142a175c1: mov rax, qword ptr [rbp - 0x100]
    rax = v2963;

    // 0x142a175c8: sub rdx, rax
    rdx = t40;

    // 0x142a175cb: add rax, rbx
    rax = v9593;

    // 0x142a175ce: sub rdx, rbx
    rdx = v9595;

    // 0x142a175d1: sub rsi, rbx
    rsi = v9230;

    // 0x142a175d4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6576;

    // 0x142a175df: add rax, rcx
    rax = v9603;

    // 0x142a175e2: sub rsi, rcx
    rsi = v9619;

    // 0x142a175e5: sub rdx, rcx
    rdx = v9611;

    // 0x142a175e8: mov rcx, rsi
    rcx = v9641;

    // 0x142a175ef: add rax, rcx
    rax = v9633;

    // 0x142a175f2: sub rdx, rcx
    rdx = v9649;

    // 0x142a175f5: sub rsi, rcx
    rsi = v9641;

    // 0x142a175fc: add rax, rdx
    rax = v9663;

    // 0x142a175ff: sub rsi, rdx
    rsi = v9679;

    // 0x142a17606: add rsi, rax
    rsi = v9691;

    // 0x142a17610: mov r12, r10
    r12 = v9341;

    // 0x142a17613: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5096;

    // 0x142a1761a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5818;

    // 0x142a17635: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6229;

    // 0x142a1763f: sub rcx, rax
    rcx = v9760;

    // 0x142a17642: mov rsi, rcx
    rsi = v9768;

    // 0x142a17659: add rdx, rax
    rdx = v9788;

    // 0x142a17669: mov r9, qword ptr [rbp - 0x158]
    r9 = v6211;

    // 0x142a17674: add rax, rcx
    rax = v9806;

    // 0x142a1767e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4020;

    // 0x142a17685: or rcx, r11
    rcx = v9839;

    // 0x142a17692: imul rax, rcx
    rax = v9848;

    // 0x142a17696: mov rdx, rcx
    rdx = v9841;

    // 0x142a176a3: imul rcx, rdx
    rcx = v9856;

    // 0x142a176b5: imul rsi, r14
    rsi = v9864;

    // 0x142a176cd: sub rcx, rdi
    rcx = v9870;

    // 0x142a176e1: sub rcx, r8
    rcx = v9892;

    // 0x142a176f9: add rax, rdi
    rax = v9942;

    // 0x142a176fc: add rax, r8
    rax = v9950;

    // 0x142a176ff: add rax, rcx
    rax = v9958;

    // 0x142a1771a: pop rbp
    rbp = v2057;

    // 0x140391e71: mov rsp, r12
    rsp = v9730;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8664;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8604;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8726;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8958;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9141;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9322;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9572;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9711;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027bf40: mov rax, rcx
    rax = v10018;

    // 0x14038d0ae: pop rax
    rax = v10096;

    // 0x14038d0c9: pop rax
    rax = v10338;

    // 0x14038d18b: pop rbx
    rbx = v10068;

    // 0x14038d18c: pop rax
    rax = v10385;

    // 0x1429324ee: mov rax, qword ptr [r12]
    rax = v10734;

    // 0x1425e32b0: mov rbp, rsp
    rbp = v10866;

    // 0x1425e32ba: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v10372;

    // 0x1425e32c2: mov r11, qword ptr [r12 + 0x100]
    r11 = v10054;

    // 0x1425e32d1: mov r8, qword ptr [r12 + 0x120]
    r8 = v10060;

    // 0x1425e32dd: mov r9, qword ptr [r12 + 0x158]
    r9 = v10070;

    // 0x1425e32e9: mov rbx, qword ptr [r12 + 0x1b0]
    rbx = v10827;

    // 0x1425e32fb: mov rax, r9
    rax = v10916;

    // 0x1425e3301: lea rdx, [r9 + r8]
    rdx = v10903;

    // 0x1425e3305: mov rsi, rdx
    rsi = v10942;

    // 0x1425e3308: and rsi, r14
    rsi = t41;

    // 0x1425e3310: add rdx, rdi
    rdx = t42;

    // 0x1425e3313: shr r8, 0x29
    r8 = t43;

    // 0x1425e331b: add r9d, r8d
    r9 = t44;

    // 0x1425e3324: seta r10b
    r10 = t45;

    // 0x1425e3328: and rdx, r14
    rdx = t46;

    // 0x1425e332e: adc r10d, r9d
    r10 = t47;

    // 0x1425e3331: shl r10, 0x29
    r10 = t48;

    // 0x1425e3335: or r10, rdx
    r10 = t49;

    // 0x1425e336a: mov rdi, rbx
    rdi = v10929;

    // 0x1425e3396: mov rdx, rsi
    rdx = v11124;

    // 0x1425e3399: xor rdx, rax
    rdx = v11126;

    // 0x1425e33a0: mov rcx, rdx
    rcx = v11137;

    // 0x1425e33a7: mov r8, rdx
    r8 = v11137;

    // 0x1425e33bb: mov rbx, rsi
    rbx = v11124;

    // 0x1425e33be: xor rbx, r11
    rbx = v11166;

    // 0x1425e33c5: mov rcx, rbx
    rcx = v11177;

    // 0x1425e33cc: mov r15, rbx
    r15 = v11177;

    // 0x1425e33eb: sub rbx, r10
    rbx = t50;

    // 0x1425e3404: mov rdi, r8
    rdi = v11213;

    // 0x1425e342a: mov r8, rsi
    r8 = v11124;

    // 0x1425e3431: mov rdx, rsi
    rdx = v11124;

    // 0x1425e3434: xor rdx, rax
    rdx = v11308;

    // 0x1425e343b: mov rcx, rdx
    rcx = v11332;

    // 0x1425e3442: mov r15, rdx
    r15 = v11332;

    // 0x1425e344c: mov rcx, qword ptr [r12]
    rcx = v10767;

    // 0x1425e3454: mov rcx, qword ptr [r12 + 8]
    rcx = v10018;

    // 0x1425e345d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v10024;

    // 0x1425e3469: mov rcx, qword ptr [r12 + 0x50]
    rcx = v10030;

    // 0x1425e3475: mov rcx, qword ptr [r12 + 0x88]
    rcx = v10038;

    // 0x1425e3481: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v10447;

    // 0x1425e3489: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v10048;

    // 0x1425e3498: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v10463;

    // 0x1425e34a7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10074;

    // 0x1425e34c5: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v10812;

    // 0x1425e350b: mov rdx, r8
    rdx = v11310;

    // 0x1425e350e: xor rdx, rax
    rdx = v11571;

    // 0x1425e3515: mov rcx, rdx
    rcx = v11582;

    // 0x1425e351c: mov r10, rdx
    r10 = v11582;

    // 0x1425e3553: mov r11, rax
    r11 = v11663;

    // 0x1425e3564: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10929;

    // 0x1425e3599: mov rdx, r8
    rdx = v11740;

    // 0x1425e35b0: mov rdx, r8
    rdx = v11740;

    // 0x1425e35ba: sub rdx, r9
    rdx = v11770;

    // 0x1425e35bd: add r9, rsi
    r9 = v11768;

    // 0x1425e35d0: mov rsi, rdi
    rsi = v11685;

    // 0x1425e35e9: imul r10, r11
    r10 = v11754;

    // 0x1425e35fa: mov rdi, qword ptr [rax + r10]
    rdi = v5118;

    // 0x1425e360b: add rax, qword ptr [rbp - 0x10]
    rax = v11866;

    // 0x1425e360f: mov rcx, r8
    rcx = v11740;

    // 0x1425e3622: imul r9, r11
    r9 = v11893;

    // 0x1425e3633: mov ebx, dword ptr [rax + r9]
    rbx = t51;

    // 0x1425e3644: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10903;

    // 0x1425e3648: sub r8, rdx
    r8 = t52;

    // 0x1425e364b: mov rax, r8
    rax = v11929;

    // 0x1425e364e: sub rax, r9
    rax = t53;

    // 0x1425e365b: add rcx, rax
    rcx = t54;

    // 0x1425e365e: imul rcx, r11
    rcx = v11949;

    // 0x1425e3662: add r9, rdx
    r9 = t55;

    // 0x1425e3665: add r9, rcx
    r9 = t56;

    // 0x1425e3668: mov r10d, ebx
    r10 = t51;

    // 0x1425e366b: neg r10d
    r10 = t57;

    // 0x1425e3674: and r10d, r14d
    r10 = t58;

    // 0x1425e3677: mov eax, edi
    rax = t59;

    // 0x1425e3679: sub eax, ebx
    rax = t60;

    // 0x1425e367b: and eax, r14d
    rax = t61;

    // 0x1425e367e: mov edx, edi
    rdx = t62;

    // 0x1425e3680: shr edx, 0xb
    rdx = t63;

    // 0x1425e368a: mov r12d, ebx
    r12 = t51;

    // 0x1425e368d: shr r12d, 0xb
    r12 = t64;

    // 0x1425e3698: seta r13b
    r13 = t65;

    // 0x1425e36a2: setne r15b
    r15 = t66;

    // 0x1425e36a6: add edx, r13d
    rdx = t67;

    // 0x1425e36a9: mov r10d, edx
    r10 = t67;

    // 0x1425e36ac: sub r10d, r12d
    r10 = t68;

    // 0x1425e36af: sub r10d, r15d
    r10 = t69;

    // 0x1425e36b2: mov esi, r10d
    rsi = t69;

    // 0x1425e36b5: shl r10d, 0xb
    r10 = t70;

    // 0x1425e36b9: or r10d, eax
    r10 = t71;

    // 0x1425e36bc: and esi, r14d
    rsi = t72;

    // 0x1425e36bf: shr edi, 0x16
    rdi = t73;

    // 0x1425e36c2: shr ebx, 0x16
    rbx = t74;

    // 0x1425e36cd: sete cl
    rcx = t75;

    // 0x1425e36d0: and ecx, r13d
    rcx = t76;

    // 0x1425e36d3: add r12d, r15d
    r12 = t77;

    // 0x1425e36d6: neg r12d
    r12 = t78;

    // 0x1425e36d9: and r12d, r14d
    r12 = t79;

    // 0x1425e36e2: seta al
    rax = t80;

    // 0x1425e36e5: or eax, ecx
    rax = t81;

    // 0x1425e36ee: setne cl
    rcx = t82;

    // 0x1425e36f1: sete dl
    rdx = t83;

    // 0x1425e36f4: and edx, r15d
    rdx = t84;

    // 0x1425e36f7: or edx, ecx
    rdx = t85;

    // 0x1425e36f9: add edx, ebx
    rdx = t86;

    // 0x1425e36fb: add eax, edi
    rax = t87;

    // 0x1425e36fd: sub eax, edx
    rax = t88;

    // 0x1425e36ff: shl eax, 0x16
    rax = t89;

    // 0x1425e3702: and r10d, 0x3fffff
    r10 = t90;

    // 0x1425e3709: or r10d, eax
    r10 = t91;

    // 0x1425e3724: mov r14, qword ptr [rbp - 0x30]
    r14 = v10929;

    // 0x1425e372b: mov rcx, r8
    rcx = v11929;

    // 0x1425e372e: mov r12, r8
    r12 = v11929;

    // 0x1425e3731: sub rcx, rax
    rcx = t92;

    // 0x1425e373e: add rdx, rcx
    rdx = t93;

    // 0x1425e3741: imul rdx, r11
    rdx = v12355;

    // 0x1425e3745: mov r8, qword ptr [rbp - 0x50]
    r8 = v10903;

    // 0x1425e3749: add rax, r8
    rax = t94;

    // 0x1425e374c: add rax, rdx
    rax = t95;

    // 0x1425e3759: mov r9, qword ptr [rcx + rax]
    r9 = t96;

    // 0x1425e3767: mov rdx, r9
    rdx = v12387;

    // 0x1425e376a: xor rdx, rax
    rdx = t97;

    // 0x1425e376d: imul rdx, rax
    rdx = t98;

    // 0x1425e3771: mov rcx, rdx
    rcx = v12400;

    // 0x1425e3774: shr rcx, 0x3c
    rcx = t99;

    // 0x1425e3778: mov rbx, rdx
    rbx = v12400;

    // 0x1425e377b: shr rbx, 0x20
    rbx = t100;

    // 0x1425e377f: shr rbx, cl
    rbx = t101;

    // 0x1425e3782: xor rbx, rdx
    rbx = t102;

    // 0x1425e3785: imul rbx, rax
    rbx = t103;

    // 0x1425e3793: mov rdx, r9
    rdx = v12387;

    // 0x1425e3796: xor rdx, rax
    rdx = t104;

    // 0x1425e3799: imul rdx, rax
    rdx = t105;

    // 0x1425e379d: mov rcx, rdx
    rcx = v12451;

    // 0x1425e37a0: shr rcx, 0x3c
    rcx = t106;

    // 0x1425e37a4: mov r10, rdx
    r10 = v12451;

    // 0x1425e37a7: shr r10, 0x20
    r10 = t107;

    // 0x1425e37ab: shr r10, cl
    r10 = t108;

    // 0x1425e37ae: xor r10, rdx
    r10 = t109;

    // 0x1425e37b1: imul r10, rax
    r10 = t110;

    // 0x1425e37b5: xor rbx, r10
    rbx = t111;

    // 0x1425e37c2: mov rdx, r9
    rdx = v12387;

    // 0x1425e37c5: xor rdx, rax
    rdx = t112;

    // 0x1425e37c8: imul rdx, rax
    rdx = t113;

    // 0x1425e37cc: mov rcx, rdx
    rcx = v12509;

    // 0x1425e37cf: shr rcx, 0x3c
    rcx = t114;

    // 0x1425e37d3: mov rsi, rdx
    rsi = v12509;

    // 0x1425e37d6: shr rsi, 0x20
    rsi = t115;

    // 0x1425e37da: shr rsi, cl
    rsi = t116;

    // 0x1425e37e7: xor rcx, rbx
    rcx = t117;

    // 0x1425e37ea: mov rbx, rcx
    rbx = v12540;

    // 0x1425e37f4: xor rsi, rdx
    rsi = t118;

    // 0x1425e37f7: imul rsi, rax
    rsi = t119;

    // 0x1425e37fb: xor rsi, r10
    rsi = t120;

    // 0x1425e3808: xor rcx, rsi
    rcx = t121;

    // 0x1425e3833: sub rax, r8
    rax = t122;

    // 0x1425e3838: or rcx, rbx
    rcx = t123;

    // 0x1425e383b: sete dil
    rdi = t124;

    // 0x1425e3849: mov rdx, r9
    rdx = v12387;

    // 0x1425e384c: xor rdx, rbx
    rdx = t125;

    // 0x1425e384f: imul rdx, rbx
    rdx = t126;

    // 0x1425e3853: mov rcx, rdx
    rcx = v12662;

    // 0x1425e3856: shr rcx, 0x3c
    rcx = t127;

    // 0x1425e385a: mov rsi, rdx
    rsi = v12662;

    // 0x1425e385d: shr rsi, 0x20
    rsi = t128;

    // 0x1425e3861: shr rsi, cl
    rsi = t129;

    // 0x1425e3864: xor rsi, rdx
    rsi = t130;

    // 0x1425e3867: imul rsi, rbx
    rsi = t131;

    // 0x1425e386b: xor rsi, r10
    rsi = t132;

    // 0x1425e387b: xor rcx, rsi
    rcx = t133;

    // 0x1425e3885: sete r13b
    r13 = t134;

    // 0x1425e3889: and r13d, edi
    r13 = t135;

    // 0x1425e388c: add r14, r12
    r14 = t136;

    // 0x1425e388f: imul rax, r13
    rax = t137;

    // 0x1425e3893: sub r14, rax
    r14 = t138;

    // 0x1425e3896: imul r14, r11
    r14 = v12758;

    // 0x1425e389a: add r15, r8
    r15 = t139;

    // 0x1425e389d: add r15, rax
    r15 = t140;

    // 0x1425e38a0: add r15, r14
    r15 = t141;

    // 0x1425e38b4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11124;

    // 0x1425e38b8: xor rsi, rdx
    rsi = v12805;

    // 0x1425e38bf: mov rcx, rsi
    rcx = v12816;

    // 0x1425e38c6: mov rax, rsi
    rax = v12816;

    // 0x1425e38e5: mov r14, qword ptr [rbp - 0x10]
    r14 = v10916;

    // 0x1425e38e9: mov r8, r14
    r8 = v12865;

    // 0x1425e38ec: xor r8, rdi
    r8 = v12863;

    // 0x1425e38f3: mov rcx, r8
    rcx = v12876;

    // 0x1425e38fa: mov rdx, r8
    rdx = v12876;

    // 0x1425e3922: mov rdi, r14
    rdi = v12865;

    // 0x1425e3925: xor rdi, rax
    rdi = v12926;

    // 0x1425e392c: mov rcx, rdi
    rcx = v12937;

    // 0x1425e3933: mov r8, rdi
    r8 = v12937;

    // 0x1425e395e: mov r8, r14
    r8 = v12865;

    // 0x1425e3961: xor r8, rax
    r8 = v12993;

    // 0x1425e3968: mov rcx, r8
    rcx = v13004;

    // 0x1425e396f: mov r11, r8
    r11 = v13004;

    // 0x1425e39a4: mov rdi, r14
    rdi = v12865;

    // 0x1425e39a7: xor rdi, rbx
    rdi = v12651;

    // 0x1425e39ae: mov rcx, rdi
    rcx = v13100;

    // 0x1425e39b5: mov r8, rdi
    r8 = v13100;

    // 0x1425e39e7: mov r8, rcx
    r8 = v13171;

    // 0x1425e39f8: mov rdi, r14
    rdi = v12865;

    // 0x1425e39fb: xor rdi, rax
    rdi = v13191;

    // 0x1425e3a02: mov rcx, rdi
    rcx = v13202;

    // 0x1425e3a05: mov r11, rdi
    r11 = v13202;

    // 0x1425e3a2e: sub r14, rsi
    r14 = v13251;

    // 0x1425e3a35: add r14, rsi
    r14 = v13060;

    // 0x1425e3a42: xor r9, rax
    r9 = t142;

    // 0x1425e3a45: imul r9, rax
    r9 = t143;

    // 0x1425e3a49: mov rcx, r9
    rcx = v13299;

    // 0x1425e3a4c: shr rcx, 0x3c
    rcx = t144;

    // 0x1425e3a50: mov rdx, r9
    rdx = v13299;

    // 0x1425e3a53: shr rdx, 0x20
    rdx = t145;

    // 0x1425e3a57: shr rdx, cl
    rdx = t146;

    // 0x1425e3a5a: xor rdx, r9
    rdx = t147;

    // 0x1425e3a5d: imul rdx, rax
    rdx = t148;

    // 0x1425e3a61: xor rdx, r10
    rdx = t149;

    // 0x1425e3a6b: mov r12, qword ptr [rbp - 0x30]
    r12 = v10929;

    // 0x1425e3a6f: mov r10, qword ptr [rbp - 0x40]
    r10 = v11072;

    // 0x1425e3a87: sub rcx, r14
    rcx = v13379;

    // 0x1425e3a8e: mov rax, rdx
    rax = v13339;

    // 0x1425e3a91: sub rax, r14
    rax = v13393;

    // 0x1425e3a94: mov r15, r14
    r15 = v13282;

    // 0x1425e3a97: sub rax, rcx
    rax = v13395;

    // 0x1425e3a9a: mov r14, rcx
    r14 = v13389;

    // 0x1425e3aa7: add rcx, rax
    rcx = t150;

    // 0x1425e3aaa: mov rbx, rcx
    rbx = v13417;

    // 0x1425e3ab7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11413;

    // 0x1425e3abb: mov rdx, rdi
    rdx = v13429;

    // 0x1425e3abe: xor rdx, rax
    rdx = t151;

    // 0x1425e3ac1: imul rdx, rax
    rdx = t152;

    // 0x1425e3ac5: mov rcx, rdx
    rcx = v13440;

    // 0x1425e3ac8: shr rcx, 0x3c
    rcx = t153;

    // 0x1425e3acc: mov rsi, rdx
    rsi = v13440;

    // 0x1425e3acf: shr rsi, 0x20
    rsi = t154;

    // 0x1425e3ad3: shr rsi, cl
    rsi = t155;

    // 0x1425e3ae0: mov r9, rdi
    r9 = v13429;

    // 0x1425e3ae3: xor r9, r8
    r9 = t156;

    // 0x1425e3ae6: imul r9, r8
    r9 = t157;

    // 0x1425e3aea: mov rcx, r9
    rcx = v13480;

    // 0x1425e3aed: shr rcx, 0x3c
    rcx = t158;

    // 0x1425e3af1: mov r11, r9
    r11 = v13480;

    // 0x1425e3af4: shr r11, 0x20
    r11 = t159;

    // 0x1425e3af8: shr r11, cl
    r11 = t160;

    // 0x1425e3afb: xor rsi, rdx
    rsi = t161;

    // 0x1425e3afe: imul rsi, rax
    rsi = t162;

    // 0x1425e3b02: xor r11, r9
    r11 = t163;

    // 0x1425e3b05: imul r11, r8
    r11 = t164;

    // 0x1425e3b09: xor r11, rsi
    r11 = t165;

    // 0x1425e3b16: xor rax, r11
    rax = t166;

    // 0x1425e3b23: mov r8, rdi
    r8 = v13429;

    // 0x1425e3b26: xor r8, rdx
    r8 = t167;

    // 0x1425e3b29: imul r8, rdx
    r8 = t168;

    // 0x1425e3b2d: mov rcx, r8
    rcx = v13558;

    // 0x1425e3b30: shr rcx, 0x3c
    rcx = t169;

    // 0x1425e3b34: mov r9, r8
    r9 = v13558;

    // 0x1425e3b37: shr r9, 0x20
    r9 = t170;

    // 0x1425e3b3b: shr r9, cl
    r9 = t171;

    // 0x1425e3b3e: xor r9, r8
    r9 = t172;

    // 0x1425e3b41: imul r9, rdx
    r9 = t173;

    // 0x1425e3b45: xor r9, rsi
    r9 = t174;

    // 0x1425e3b52: xor rdx, r9
    rdx = t175;

    // 0x1425e3b5f: mov r9, rdi
    r9 = v13429;

    // 0x1425e3b62: xor r9, r8
    r9 = t176;

    // 0x1425e3b65: imul r9, r8
    r9 = t177;

    // 0x1425e3b69: mov rcx, r9
    rcx = v13625;

    // 0x1425e3b6c: shr rcx, 0x3c
    rcx = t178;

    // 0x1425e3b70: mov r11, r9
    r11 = v13625;

    // 0x1425e3b73: shr r11, 0x20
    r11 = t179;

    // 0x1425e3b77: shr r11, cl
    r11 = t180;

    // 0x1425e3b7a: or rdx, rax
    rdx = t181;

    // 0x1425e3b7d: xor r11, r9
    r11 = t182;

    // 0x1425e3b80: imul r11, r8
    r11 = t183;

    // 0x1425e3b84: xor r11, rsi
    r11 = t184;

    // 0x1425e3b91: xor rax, r11
    rax = t185;

    // 0x1425e3b94: mov rcx, r10
    rcx = v13359;

    // 0x1425e3ba5: or rax, rdx
    rax = t186;

    // 0x1425e3bad: sete al
    rax = t187;

    // 0x1425e3bb2: mov r8, rax
    r8 = v13723;

    // 0x1425e3bc3: mov rdx, rdi
    rdx = v13429;

    // 0x1425e3bc6: xor rdx, rax
    rdx = t188;

    // 0x1425e3bc9: imul rdx, rax
    rdx = t189;

    // 0x1425e3bcd: mov rcx, rdx
    rcx = v13754;

    // 0x1425e3bd0: shr rcx, 0x3c
    rcx = t190;

    // 0x1425e3bd4: mov rdi, rdx
    rdi = v13754;

    // 0x1425e3bd7: shr rdi, 0x20
    rdi = t191;

    // 0x1425e3bdb: shr rdi, cl
    rdi = t192;

    // 0x1425e3bde: xor rdi, rdx
    rdi = t193;

    // 0x1425e3be1: imul rdi, rax
    rdi = t194;

    // 0x1425e3be5: xor rdi, rsi
    rdi = t195;

    // 0x1425e3bef: mov rax, rdi
    rax = v13794;

    // 0x1425e3bf2: sub rax, r15
    rax = v13812;

    // 0x1425e3bf9: sub rax, r14
    rax = v13814;

    // 0x1425e3bfc: mov r10, r14
    r10 = v13413;

    // 0x1425e3bff: sub rax, rbx
    rax = v13833;

    // 0x1425e3c02: mov r14, rbx
    r14 = v13708;

    // 0x1425e3c0f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11374;

    // 0x1425e3c13: mov r11, rdi
    r11 = v13855;

    // 0x1425e3c16: xor r11, rdx
    r11 = t196;

    // 0x1425e3c19: imul r11, rdx
    r11 = t197;

    // 0x1425e3c1d: mov rcx, r11
    rcx = v13866;

    // 0x1425e3c20: shr rcx, 0x3c
    rcx = t198;

    // 0x1425e3c24: mov rsi, r11
    rsi = v13866;

    // 0x1425e3c27: shr rsi, 0x20
    rsi = t199;

    // 0x1425e3c2b: shr rsi, cl
    rsi = t200;

    // 0x1425e3c38: add rcx, rax
    rcx = t201;

    // 0x1425e3c3b: mov r9, rcx
    r9 = v13897;

    // 0x1425e3c3e: xor rsi, r11
    rsi = t202;

    // 0x1425e3c41: imul rsi, rdx
    rsi = t203;

    // 0x1425e3c4f: mov r11, rdi
    r11 = v13855;

    // 0x1425e3c52: xor r11, rdx
    r11 = t204;

    // 0x1425e3c55: imul r11, rdx
    r11 = t205;

    // 0x1425e3c59: mov rcx, r11
    rcx = v13929;

    // 0x1425e3c5c: shr rcx, 0x3c
    rcx = t206;

    // 0x1425e3c60: mov rax, r11
    rax = v13929;

    // 0x1425e3c63: shr rax, 0x20
    rax = t207;

    // 0x1425e3c67: shr rax, cl
    rax = t208;

    // 0x1425e3c6a: xor rax, r11
    rax = t209;

    // 0x1425e3c6d: imul rax, rdx
    rax = t210;

    // 0x1425e3c71: xor rsi, rax
    rsi = t211;

    // 0x1425e3c7e: xor rdx, rsi
    rdx = t212;

    // 0x1425e3c8b: mov rbx, rdi
    rbx = v13855;

    // 0x1425e3c8e: xor rbx, r11
    rbx = t213;

    // 0x1425e3c91: imul rbx, r11
    rbx = t214;

    // 0x1425e3c95: mov rcx, rbx
    rcx = v13996;

    // 0x1425e3c98: shr rcx, 0x3c
    rcx = t215;

    // 0x1425e3c9c: mov rsi, rbx
    rsi = v13996;

    // 0x1425e3c9f: shr rsi, 0x20
    rsi = t216;

    // 0x1425e3ca3: shr rsi, cl
    rsi = t217;

    // 0x1425e3ca6: xor rsi, rbx
    rsi = t218;

    // 0x1425e3ca9: imul rsi, r11
    rsi = t219;

    // 0x1425e3cad: xor rsi, rax
    rsi = t220;

    // 0x1425e3cba: mov rbx, rdi
    rbx = v13855;

    // 0x1425e3cbd: xor rbx, r11
    rbx = t221;

    // 0x1425e3cc0: imul rbx, r11
    rbx = t222;

    // 0x1425e3cc4: mov rcx, rbx
    rcx = v14054;

    // 0x1425e3cc7: shr rcx, 0x3c
    rcx = t223;

    // 0x1425e3ccb: mov r13, rbx
    r13 = v14054;

    // 0x1425e3cce: shr r13, 0x20
    r13 = t224;

    // 0x1425e3cd2: shr r13, cl
    r13 = t225;

    // 0x1425e3cdf: xor rcx, rsi
    rcx = t226;

    // 0x1425e3ce2: or rcx, rdx
    rcx = t227;

    // 0x1425e3ce5: xor r13, rbx
    r13 = t228;

    // 0x1425e3ce8: imul r13, r11
    r13 = t229;

    // 0x1425e3cec: xor r13, rax
    r13 = t230;

    // 0x1425e3cf9: xor rax, r13
    rax = t231;

    // 0x1425e3d00: mov r12, r9
    r12 = v14126;

    // 0x1425e3d06: or rax, rcx
    rax = t232;

    // 0x1425e3d09: setne r13b
    r13 = t233;

    // 0x1425e3d17: mov r9, qword ptr [rbp - 0x20]
    r9 = v11480;

    // 0x1425e3d1b: mov rax, r9
    rax = v14150;

    // 0x1425e3d25: mov rcx, rax
    rcx = v14161;

    // 0x1425e3d2c: mov rdx, rax
    rdx = v14161;

    // 0x1425e3d43: mov rbx, r9
    rbx = v14150;

    // 0x1425e3d4d: mov rcx, rbx
    rcx = v14208;

    // 0x1425e3d54: mov rsi, rbx
    rsi = v14208;

    // 0x1425e3d76: mov r11, r9
    r11 = v14150;

    // 0x1425e3d80: mov rcx, r11
    rcx = v14270;

    // 0x1425e3d87: mov rbx, r11
    rbx = v14270;

    // 0x1425e3dc3: add rdx, r15
    rdx = v13403;

    // 0x1425e3dc6: mov r15, r12
    r15 = v14130;

    // 0x1425e3dc9: add rdx, r12
    rdx = v14130;

    // 0x1425e3dd6: sub r8, rdx
    r8 = v14375;

    // 0x1425e3ded: mov rax, r9
    rax = v14150;

    // 0x1425e3df7: mov rcx, rax
    rcx = v14409;

    // 0x1425e3dfe: mov r13, rax
    r13 = v14409;

    // 0x1425e3e3a: mov rcx, r9
    rcx = v14491;

    // 0x1425e3e41: mov rbx, r9
    rbx = v14491;

    // 0x1425e3e5c: mov rax, rbx
    rax = v14540;

    // 0x1425e3e5f: sub rax, qword ptr [rbp - 0x80]
    rax = v14547;

    // 0x1425e3e63: sub rax, r10
    rax = v14549;

    // 0x1425e3e66: sub rax, r14
    rax = v14557;

    // 0x1425e3e69: sub rax, r15
    rax = v14565;

    // 0x1425e3e6c: sub rax, r8
    rax = v14573;

    // 0x1425e3e7c: add rdx, qword ptr [rbp - 0x70]
    rdx = v11361;

    // 0x1425e3e80: add rdx, r8
    rdx = v14599;

    // 0x1425e3e98: add rax, rsi
    rax = v14617;

    // 0x1425e3ea9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11413;

    // 0x1425e3ead: mov rax, rcx
    rax = v14661;

    // 0x1425e3eb0: and rax, rsi
    rax = t234;

    // 0x1425e3eb3: add rax, rax
    rax = t235;

    // 0x1425e3eb6: lea rdx, [rcx + rsi]
    rdx = t236;

    // 0x1425e3eba: mov rdi, rdx
    rdi = v14680;

    // 0x1425e3ebd: sub rdx, rax
    rdx = t237;

    // 0x1425e3eca: and rdi, rax
    rdi = t238;

    // 0x1425e3ecd: and rdx, rax
    rdx = t239;

    // 0x1425e3ed0: mov rax, rcx
    rax = v14661;

    // 0x1425e3ed3: shr rax, 0x29
    rax = t240;

    // 0x1425e3ed7: shr rcx, 0x28
    rcx = t241;

    // 0x1425e3edb: and ecx, 0x719704
    rcx = t242;

    // 0x1425e3ee7: seta r9b
    r9 = t243;

    // 0x1425e3eeb: or r9d, ecx
    r9 = t244;

    // 0x1425e3ef1: adc eax, 0
    rax = t245;

    // 0x1425e3ef4: sub eax, r9d
    rax = t246;

    // 0x1425e3ef7: add eax, 0x38cb82
    rax = t247;

    // 0x1425e3efc: shl rax, 0x29
    rax = t248;

    // 0x1425e3f00: or rax, rdx
    rax = t249;

    // 0x1425e3f03: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11646;

    // 0x1425e3f11: mov r9, qword ptr [rbp - 0x38]
    r9 = v11542;

    // 0x1425e3f18: mov r8, qword ptr [rbp - 0x60]
    r8 = v11374;

    // 0x1425e3f1c: sub r8, rax
    r8 = t250;

    // 0x1425e3f1f: or r12, qword ptr [rbp - 0x10]
    r12 = v14337;

    // 0x1425e3f23: mov rdx, qword ptr [rbp - 0x98]
    rdx = v13361;

    // 0x1425e3f2a: mov rsi, rdx
    rsi = v14841;

    // 0x1425e3f2d: mov r11, qword ptr [rbp - 0x40]
    r11 = v13723;

    // 0x1425e3f31: or rsi, r11
    rsi = v14845;

    // 0x1425e3f34: or rsi, r12
    rsi = v14834;

    // 0x1425e3f37: or r9, qword ptr [rbp - 0x28]
    r9 = v14817;

    // 0x1425e3f3f: mov rdi, rsi
    rdi = v14854;

    // 0x1425e3f42: or rdi, r9
    rdi = v14861;

    // 0x1425e3f45: mov r13, qword ptr [rbp - 0x90]
    r13 = v13690;

    // 0x1425e3f4c: or rdi, r13
    rdi = v14881;

    // 0x1425e3f4f: imul rdi, r8
    rdi = v14826;

    // 0x1425e3f53: add rdi, rax
    rdi = t251;

    // 0x1425e3f56: mov r9, rdx
    r9 = v14841;

    // 0x1425e3f59: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11387;

    // 0x1425e3f80: add rax, rcx
    rax = v14911;

    // 0x1425e3f9f: add r9, r10
    r9 = v14925;

    // 0x1425e3fa6: sub r10, r9
    r10 = v14925;

    // 0x1425e3fa9: add r9, rax
    r9 = v14929;

    // 0x1425e3fac: add r14, r10
    r14 = v14961;

    // 0x1425e3fb3: sub r10, r14
    r10 = v14961;

    // 0x1425e3fb6: add r9, r14
    r9 = v14985;

    // 0x1425e3fbd: add r9, r10
    r9 = v15005;

    // 0x1425e3fc0: mov rax, rdx
    rax = v14841;

    // 0x1425e3fc3: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11428;

    // 0x1425e3fea: add r10, rcx
    r10 = v15019;

    // 0x1425e3ff7: imul rax, rcx
    rax = t252;

    // 0x1425e4005: imul r14, rcx
    r14 = t253;

    // 0x1425e4009: add rax, r15
    rax = v15047;

    // 0x1425e4010: sub r15, rax
    r15 = v15033;

    // 0x1425e4013: add rax, r10
    rax = v15037;

    // 0x1425e4016: add r14, r15
    r14 = v15053;

    // 0x1425e401d: sub r15, r14
    r15 = v15069;

    // 0x1425e4020: add rax, r14
    rax = v15077;

    // 0x1425e4027: add rax, r15
    rax = v15105;

    // 0x1425e4038: mov rcx, qword ptr [rbp - 0x100]
    rcx = v11441;

    // 0x1425e403f: sub r10, rcx
    r10 = t254;

    // 0x1425e404c: add r14, r10
    r14 = t255;

    // 0x1425e404f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v12718;

    // 0x1425e4056: or r8, qword ptr [rbp - 0xc8]
    r8 = t256;

    // 0x1425e405d: or r8, qword ptr [rbp - 0xd0]
    r8 = t257;

    // 0x1425e4064: setne r10b
    r10 = t258;

    // 0x1425e4068: or r10b, byte ptr [rbp - 1]
    r10 = t259;

    // 0x1425e406c: movzx r10d, r10b
    r10 = t260;

    // 0x1425e407a: mov r14, qword ptr [rbp - 0x108]
    r14 = v11467;

    // 0x1425e4081: sub r14, rcx
    r14 = t261;

    // 0x1425e4084: sub r14, r10
    r14 = v15203;

    // 0x1425e408c: add r14, r10
    r14 = v15197;

    // 0x1425e408f: add rcx, r14
    rcx = v15134;

    // 0x1425e409a: add r14, rcx
    r14 = v15231;

    // 0x1425e409d: mov rcx, r14
    rcx = v15251;

    // 0x1425e40a3: mov r8, qword ptr [rbp - 0xa0]
    r8 = v13149;

    // 0x1425e40bb: mov r8, qword ptr [rbp - 0xc0]
    r8 = v12786;

    // 0x1425e40c2: mov r10d, dword ptr [r10 + r8]
    r10 = t91;

    // 0x1425e40c6: mov r15, qword ptr [rbp - 0xe0]
    r15 = v10730;

    // 0x1425e40cd: mov r8, qword ptr [rbp - 0x20]
    r8 = v14640;

    // 0x1425e40f2: or r14, rsi
    r14 = v14854;

    // 0x1425e40f5: or r14, r13
    r14 = v14888;

    // 0x1425e4110: add rsi, rax
    rsi = v15371;

    // 0x1425e4122: mov rdi, qword ptr [rbp - 0x110]
    rdi = v11454;

    // 0x1425e4129: mov r9, qword ptr [rbp - 0x118]
    r9 = v11400;

    // 0x1425e4130: sub rdi, r9
    rdi = t262;

    // 0x1425e4133: mov rax, qword ptr [rbp - 0x38]
    rax = v14861;

    // 0x1425e4137: imul rax, rdi
    rax = v15400;

    // 0x1425e413b: add r9, rax
    r9 = t263;

    // 0x1425e4148: imul rsi, r10
    rsi = t264;

    // 0x1425e414c: sub rsi, r9
    rsi = t265;

    // 0x1425e414f: mov rcx, rdx
    rcx = v14841;

    // 0x1425e4156: add rax, rsi
    rax = v15410;

    // 0x1425e4159: sub rdi, rax
    rdi = t266;

    // 0x1425e415c: sub r10, r9
    r10 = t267;

    // 0x1425e415f: lea rax, [r9 + rsi]
    rax = v15414;

    // 0x1425e4163: sub r10, rsi
    r10 = v15458;

    // 0x1425e4166: mov rsi, r13
    rsi = v14888;

    // 0x1425e416d: add rax, rsi
    rax = v15466;

    // 0x1425e4170: sub r10, rsi
    r10 = v15468;

    // 0x1425e4173: sub rdi, rsi
    rdi = v15450;

    // 0x1425e417a: add rax, r10
    rax = v15482;

    // 0x1425e417d: mov rsi, rdi
    rsi = v15498;

    // 0x1425e4180: sub rsi, r10
    rsi = v15518;

    // 0x1425e4187: add rsi, rax
    rsi = v15510;

    // 0x1425e4191: mov rax, qword ptr [rbp - 0x48]
    rax = v13251;

    // 0x1425e41a4: sub rdx, rax
    rdx = v15557;

    // 0x1425e41ab: mov r12, rcx
    r12 = v15436;

    // 0x1425e41ae: add rdx, rax
    rdx = v15553;

    // 0x1425e41b1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13339;

    // 0x1425e41b8: sub rcx, rdx
    rcx = v15581;

    // 0x1425e41c5: add rax, rcx
    rax = t268;

    // 0x1425e41cc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13794;

    // 0x1425e41d3: sub rcx, rdx
    rcx = v15605;

    // 0x1425e41d6: sub rcx, rax
    rcx = v15607;

    // 0x1425e41e3: add rsi, rcx
    rsi = t269;

    // 0x1425e41f0: mov r10, qword ptr [rbp - 0x50]
    r10 = v10903;

    // 0x1425e41f4: mov r8, r10
    r8 = v15635;

    // 0x1425e41f7: and r8, rdi
    r8 = t270;

    // 0x1425e4204: add r9, r10
    r9 = t271;

    // 0x1425e4207: and r9, rdi
    r9 = t272;

    // 0x1425e420e: mov rcx, r11
    rcx = v14845;

    // 0x1425e4211: shr r10, 0x24
    r10 = t273;

    // 0x1425e4218: adc r10d, -1
    r10 = t274;

    // 0x1425e421c: shl r10, 0x24
    r10 = t275;

    // 0x1425e4220: mov r14, qword ptr [rbp - 0x70]
    r14 = v11361;

    // 0x1425e4224: lea rdi, [rdx + r14]
    rdi = v15700;

    // 0x1425e4228: sub r9, rdi
    r9 = t276;

    // 0x1425e422b: add r9, r10
    r9 = t277;

    // 0x1425e422e: sub r9, rax
    r9 = v15712;

    // 0x1425e4231: sub r9, rsi
    r9 = v15720;

    // 0x1425e423e: add r8, r9
    r8 = t278;

    // 0x1425e4241: sub rbx, rdx
    rbx = v14540;

    // 0x1425e4244: mov r10, qword ptr [rbp - 0x10]
    r10 = v14337;

    // 0x1425e424c: sub rbx, rax
    rbx = v15746;

    // 0x1425e424f: sub rbx, rsi
    rbx = v15760;

    // 0x1425e4252: sub rbx, r8
    rbx = v15768;

    // 0x1425e4262: add rax, rdi
    rax = v15702;

    // 0x1425e4265: add rax, rsi
    rax = v15794;

    // 0x1425e4268: add rax, r8
    rax = v15802;

    // 0x1425e4278: mov r11, qword ptr [rbp - 0x18]
    r11 = v14522;

    // 0x1425e4280: add rsi, rdx
    rsi = v15820;

    // 0x1425e428a: mov rdx, r14
    rdx = v15700;

    // 0x1425e428d: mov rbx, qword ptr [rbp - 0x120]
    rbx = v11426;

    // 0x1425e42b5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14861;

    // 0x1425e42b9: imul rax, rdx
    rax = v15886;

    // 0x1425e42c7: imul rsi, rdx
    rsi = v15894;

    // 0x1425e42dc: sub rsi, rdx
    rsi = v15896;

    // 0x1425e42f0: sub rsi, rdi
    rsi = v15914;

    // 0x1425e4304: sub rsi, r8
    rsi = v15936;

    // 0x1425e4318: sub rsi, r9
    rsi = v15958;

    // 0x1425e432f: add rax, rdx
    rax = v16002;

    // 0x1425e4332: add rax, rdi
    rax = v16010;

    // 0x1425e4335: add rax, r8
    rax = v16018;

    // 0x1425e4338: add rax, r9
    rax = v16026;

    // 0x1425e433b: add rax, r10
    rax = v16034;

    // 0x1425e434f: mov r12, r15
    r12 = v15283;

    // 0x1425e4359: pop rbp
    rbp = v10060;

    // 0x140885079: mov rbp, rsp
    rbp = v16083;

    // 0x14088507c: sub rsp, 0x1c8
    rsp = 0x7fff001fec68;

    // 0x140885083: mov rax, qword ptr [r12]
    rax = v15285;

    // 0x14088508e: mov rax, qword ptr [r12 + 8]
    rax = v14901;

    // 0x14088509a: mov rax, qword ptr [r12 + 0x30]
    rax = v15009;

    // 0x1408850a6: mov rdx, qword ptr [r12 + 0x48]
    rdx = v10028;

    // 0x1408850b2: mov rax, qword ptr [r12 + 0x50]
    rax = v10030;

    // 0x1408850be: mov rsi, qword ptr [r12 + 0x198]
    rsi = v15834;

    // 0x1408850d8: mov rdi, rcx
    rdi = v16189;

    // 0x1408850db: mov r14, qword ptr [r12 + 0x120]
    r14 = v10060;

    // 0x1408850f7: mov rcx, r14
    rcx = v16193;

    // 0x1408850fa: sub rcx, r9
    rcx = t279;

    // 0x1408850fd: add rcx, rax
    rcx = t280;

    // 0x14088510a: add rax, rcx
    rax = t281;

    // 0x140885111: mov r8, rdi
    r8 = v16191;

    // 0x140885125: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v10447;

    // 0x140885134: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v15117;

    // 0x140885143: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v15259;

    // 0x140885152: mov rdx, qword ptr [r12 + 0x100]
    rdx = v15381;

    // 0x140885161: mov rdx, qword ptr [r12 + 0x158]
    rdx = v10070;

    // 0x14088516d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v15532;

    // 0x14088519a: mov rdi, rsi
    rdi = v16170;

    // 0x1408851a0: mov rdx, rcx
    rdx = v16344;

    // 0x1408851b8: mov r15, r8
    r15 = v16238;

    // 0x1408851c9: add rax, r14
    rax = t282;

    // 0x1408851cc: add rax, rdx
    rax = t283;

    // 0x1408851e1: mov rsi, rcx
    rsi = v16439;

    // 0x1408851e4: mov r8, rcx
    r8 = v16439;

    // 0x1408851e7: xor rsi, rax
    rsi = v16441;

    // 0x1408851ee: mov rcx, rsi
    rcx = v16454;

    // 0x1408851f5: mov rdx, rsi
    rdx = v16454;

    // 0x140885210: mov rsi, r8
    rsi = v16445;

    // 0x140885213: mov r11, r8
    r11 = v16445;

    // 0x140885216: xor rsi, rax
    rsi = v16494;

    // 0x14088521d: mov rcx, rsi
    rcx = v16507;

    // 0x140885224: mov r8, rsi
    r8 = v16507;

    // 0x140885242: mov rbx, rdi
    rbx = v16360;

    // 0x140885257: sub r10, r14
    r10 = t284;

    // 0x14088525e: sub r10, rax
    r10 = t285;

    // 0x140885261: mov r13, rax
    r13 = v16549;

    // 0x14088526e: add r10, rax
    r10 = t286;

    // 0x1408852a4: mov rsi, r11
    rsi = v16498;

    // 0x1408852a7: xor rsi, rdx
    rsi = v16668;

    // 0x1408852ae: mov rcx, rsi
    rcx = v16690;

    // 0x1408852b5: mov rdi, rsi
    rdi = v16690;

    // 0x1408852f0: mov rdi, r11
    rdi = v16498;

    // 0x1408852f3: xor rdi, rsi
    rdi = v16777;

    // 0x1408852fa: mov rcx, rdi
    rcx = v16788;

    // 0x140885301: mov r11, rdi
    r11 = v16788;

    // 0x140885337: mov r9, rcx
    r9 = v16866;

    // 0x140885341: sub rdx, r14
    rdx = t287;

    // 0x14088534c: sub rdx, r13
    rdx = t288;

    // 0x14088534f: add rdx, rax
    rdx = t289;

    // 0x140885359: mov rax, rcx
    rax = v16866;

    // 0x140885363: imul rax, r10
    rax = v16613;

    // 0x140885367: mov rcx, rdx
    rcx = v16915;

    // 0x14088536a: sub rcx, rax
    rcx = t290;

    // 0x14088537b: add rdx, r14
    rdx = t291;

    // 0x14088537e: add rdx, r13
    rdx = t292;

    // 0x140885388: add rax, rdx
    rax = t293;

    // 0x1408853b2: add rax, rcx
    rax = v17023;

    // 0x1408853ca: mov rdi, rdx
    rdi = v17057;

    // 0x1408853d7: mov rdx, rcx
    rdx = v17002;

    // 0x1408853da: mov rsi, rcx
    rsi = v17002;

    // 0x1408853dd: xor rdx, rax
    rdx = v17061;

    // 0x1408853e4: mov rcx, rdx
    rcx = v17074;

    // 0x1408853eb: mov r15, rdx
    r15 = v17074;

    // 0x140885406: mov rdx, rsi
    rdx = v17065;

    // 0x140885409: mov r8, rsi
    r8 = v17065;

    // 0x14088540c: xor rdx, rax
    rdx = v17114;

    // 0x140885413: mov rcx, rdx
    rcx = v17127;

    // 0x14088541a: mov rsi, rdx
    rsi = v17127;

    // 0x140885431: mov r13, rdi
    r13 = v17167;

    // 0x140885460: mov rdx, r8
    rdx = v17118;

    // 0x14088546a: xor rdx, rax
    rdx = v17227;

    // 0x140885471: mov rcx, rdx
    rcx = v17249;

    // 0x140885478: mov rsi, rdx
    rsi = v17249;

    // 0x1408854b2: mov rdx, r8
    rdx = v17118;

    // 0x1408854b5: xor rdx, rax
    rdx = v17322;

    // 0x1408854bc: mov rcx, rdx
    rcx = v17333;

    // 0x1408854c3: mov rsi, rdx
    rsi = v17333;

    // 0x1408854f5: add r12, r14
    r12 = t294;

    // 0x14088551e: mov rcx, rax
    rcx = v17470;

    // 0x140885521: or rcx, r9
    rcx = v16873;

    // 0x140885524: mov r13, qword ptr [rbp - 0x38]
    r13 = v16582;

    // 0x140885528: lea rax, [r11 + r13]
    rax = t295;

    // 0x14088552c: imul rax, rcx
    rax = v17499;

    // 0x140885530: mov r14, rcx
    r14 = v17490;

    // 0x140885533: add r11, qword ptr [rbp - 0x18]
    r11 = t296;

    // 0x140885537: sub r11, rax
    r11 = t297;

    // 0x14088553a: add r12, rax
    r12 = t298;

    // 0x140885542: add r12, r11
    r12 = v17523;

    // 0x140885570: mov rcx, rax
    rcx = v17608;

    // 0x140885579: mov r9, rcx
    r9 = v17615;

    // 0x1408856ed: mov rsi, qword ptr [rbp - 0x68]
    rsi = v16498;

    // 0x1408856f1: mov rcx, rsi
    rcx = v18263;

    // 0x140885701: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v17118;

    // 0x14088570f: mov rax, rsi
    rax = v18263;

    // 0x140885720: or rax, rdx
    rax = v18280;

    // 0x14088572a: sub rcx, rax
    rcx = v18326;

    // 0x14088572d: imul rcx, r14
    rcx = v18328;

    // 0x140885731: mov r8, r14
    r8 = v17505;

    // 0x14088573b: sub r9, rax
    r9 = v18342;

    // 0x140885741: mov r14, rcx
    r14 = v18336;

    // 0x140885749: mov rbx, qword ptr [rbp - 0x10]
    rbx = v16305;

    // 0x140885798: add rax, r14
    rax = v18360;

    // 0x14088579d: mov rdi, rbx
    rdi = v18366;

    // 0x1408857e9: mov r9, rdi
    r9 = v18482;

    // 0x140885832: mov rax, r13
    rax = v17497;

    // 0x140885835: sub rax, rdx
    rax = t299;

    // 0x140885842: mov r11, qword ptr [rbp - 0x68]
    r11 = v16498;

    // 0x140885846: mov rdi, r11
    rdi = v18769;

    // 0x140885849: xor rdi, rsi
    rdi = v18767;

    // 0x140885850: mov rcx, rdi
    rcx = v18780;

    // 0x140885857: mov r9, rdi
    r9 = v18780;

    // 0x14088586b: add r15, rax
    r15 = t300;

    // 0x140885875: mov r14, r9
    r14 = v18826;

    // 0x140885882: mov rsi, r11
    rsi = v18769;

    // 0x140885885: mov r9, r11
    r9 = v18769;

    // 0x140885888: xor rsi, rax
    rsi = v18832;

    // 0x14088588f: mov rcx, rsi
    rcx = v18845;

    // 0x140885896: mov rdi, rsi
    rdi = v18845;

    // 0x1408858a7: mov r10, qword ptr [rbp - 0x98]
    r10 = v16613;

    // 0x1408858ae: mov r13, r8
    r13 = v18340;

    // 0x1408858b1: imul r10, r8
    r10 = v18885;

    // 0x1408858b8: mov r8, r14
    r8 = v18830;

    // 0x1408858e0: mov rsi, r9
    rsi = v18836;

    // 0x1408858e3: xor rsi, rax
    rsi = v18930;

    // 0x1408858ea: mov rcx, rsi
    rcx = v18941;

    // 0x1408858f1: mov rdi, rsi
    rdi = v18941;

    // 0x14088592e: mov rsi, r9
    rsi = v18836;

    // 0x140885931: xor rsi, rax
    rsi = v19027;

    // 0x140885938: mov rcx, rsi
    rcx = v19038;

    // 0x14088593f: mov rdi, rsi
    rdi = v19038;

    // 0x14088598d: imul r15, rax
    r15 = v18811;

    // 0x140885991: add rdx, r15
    rdx = t301;

    // 0x140885994: mov rcx, r10
    rcx = v18889;

    // 0x140885997: sub rdx, r10
    rdx = t302;

    // 0x1408859a4: add rax, rdx
    rax = t303;

    // 0x1408859a7: mov r11, qword ptr [rbp - 0x88]
    r11 = v16975;

    // 0x1408859ae: add r11, r10
    r11 = t304;

    // 0x1408859b1: mov r10, qword ptr [rbp - 0x90]
    r10 = v16915;

    // 0x1408859b8: sub r10, rcx
    r10 = t305;

    // 0x1408859bb: mov r8, qword ptr [rbp - 0x40]
    r8 = v16238;

    // 0x1408859ee: mov r9, rsi
    r9 = v19282;

    // 0x140885a06: mov r12, qword ptr [rbp - 0x38]
    r12 = v16582;

    // 0x140885a0a: add r12, rdx
    r12 = t306;

    // 0x140885a0d: imul r12, r13
    r12 = v19314;

    // 0x140885a11: add rdx, qword ptr [rbp - 0x18]
    rdx = t307;

    // 0x140885a15: sub rdx, r12
    rdx = t308;

    // 0x140885a22: mov r14, qword ptr [rbp - 0x10]
    r14 = v16305;

    // 0x140885a26: mov rsi, r14
    rsi = v19344;

    // 0x140885a29: xor rsi, rax
    rsi = v19342;

    // 0x140885a30: mov rcx, rsi
    rcx = v19355;

    // 0x140885a37: mov r15, rsi
    r15 = v19355;

    // 0x140885a41: add r12, qword ptr [rbp - 0x60]
    r12 = t309;

    // 0x140885a56: mov rsi, r14
    rsi = v19344;

    // 0x140885a59: xor rsi, rax
    rsi = v19403;

    // 0x140885a60: mov rcx, rsi
    rcx = v19414;

    // 0x140885a67: mov rdi, rsi
    rdi = v19414;

    // 0x140885aa7: mov rsi, r14
    rsi = v19344;

    // 0x140885aaa: xor rsi, rax
    rsi = v19497;

    // 0x140885ab1: mov rcx, rsi
    rcx = v19508;

    // 0x140885ab8: mov rdi, rsi
    rdi = v19508;

    // 0x140885af3: mov rsi, r14
    rsi = v19344;

    // 0x140885af6: xor rsi, rax
    rsi = v19587;

    // 0x140885afd: mov rcx, rsi
    rcx = v19598;

    // 0x140885b04: mov rdi, rsi
    rdi = v19598;

    // 0x140885b51: mov r8, rsi
    r8 = v19678;

    // 0x140885b5b: mov rcx, r8
    rcx = v19706;

    // 0x140885b62: mov rdi, r8
    rdi = v19706;

    // 0x140885b7d: mov r8, rsi
    r8 = v19678;

    // 0x140885b87: mov rcx, r8
    rcx = v19757;

    // 0x140885b8e: mov r9, r8
    r9 = v19757;

    // 0x140885bc7: mov r9, rsi
    r9 = v19678;

    // 0x140885bd1: mov rcx, r9
    rcx = v19847;

    // 0x140885bd8: mov r11, r9
    r11 = v19847;

    // 0x140885c11: mov rcx, rsi
    rcx = v19923;

    // 0x140885c18: mov r9, rsi
    r9 = v19923;

    // 0x140885c48: mov r8, rcx
    r8 = v19972;

    // 0x140885c4b: mov r11, rcx
    r11 = v19972;

    // 0x140885c4e: xor r8, rsi
    r8 = v19976;

    // 0x140885c55: mov rcx, r8
    rcx = v19989;

    // 0x140885c5c: mov rdi, r8
    rdi = v19989;

    // 0x140885c8b: mov r9, r11
    r9 = v19980;

    // 0x140885c8e: mov rax, r11
    rax = v19980;

    // 0x140885c91: xor r9, r8
    r9 = v20049;

    // 0x140885c98: mov rcx, r9
    rcx = v20062;

    // 0x140885c9f: mov rsi, r9
    rsi = v20062;

    // 0x140885cc4: xor r11, r8
    r11 = v20109;

    // 0x140885ccb: mov rcx, r11
    rcx = v20129;

    // 0x140885cd2: mov rbx, r11
    rbx = v20129;

    // 0x140885cd9: shr rbx, cl
    rbx = v20144;

    // 0x140885d13: xor rax, r8
    rax = v20214;

    // 0x140885d1a: mov rcx, rax
    rcx = v20223;

    // 0x140885d21: mov rbx, rax
    rbx = v20223;

    // 0x140885d75: mov rsi, rax
    rsi = v20359;

    // 0x140885d97: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16305;

    // 0x140885d9b: xor rdx, rax
    rdx = v20399;

    // 0x140885da2: mov rcx, rdx
    rcx = v20410;

    // 0x140885da9: mov rdi, rdx
    rdi = v20410;

    // 0x140885db0: shr rdi, cl
    rdi = v20425;

    // 0x140885db3: mov r13, qword ptr [rbp - 0x70]
    r13 = v17434;

    // 0x140885dc9: mov r8, rdi
    r8 = v20473;

    // 0x140885dd6: mov rdi, qword ptr [rbp - 0x68]
    rdi = v16498;

    // 0x140885dda: mov rdx, rdi
    rdx = v20481;

    // 0x140885ddd: xor rdx, rax
    rdx = v20479;

    // 0x140885de4: mov rcx, rdx
    rcx = v20492;

    // 0x140885deb: mov r11, rdx
    r11 = v20492;

    // 0x140885df5: mov r9, r8
    r9 = v20477;

    // 0x140885e49: add rax, r8
    rax = v20590;

    // 0x140885e54: sub r8, rax
    r8 = v20590;

    // 0x140885e64: add r9, r8
    r9 = v20638;

    // 0x140885e6f: mov rax, r8
    rax = v20638;

    // 0x140885e72: sub rax, r9
    rax = v20668;

    // 0x140885e7f: add r13, rax
    r13 = v20678;

    // 0x140885e8c: mov rsi, rdi
    rsi = v20481;

    // 0x140885e8f: xor rsi, rax
    rsi = v20688;

    // 0x140885e96: mov rcx, rsi
    rcx = v20699;

    // 0x140885e9d: mov rdx, rsi
    rdx = v20699;

    // 0x140885eb6: mov rax, qword ptr [rbp - 0x48]
    rax = v16360;

    // 0x140885eba: mov r11, qword ptr [rbp - 0x40]
    r11 = v16238;

    // 0x140885ec9: lea rax, [r8 + rdx]
    rax = v20739;

    // 0x140885ecd: sub rax, r9
    rax = v20783;

    // 0x140885ed0: sub rax, r13
    rax = v20785;

    // 0x140885edd: mov r12, qword ptr [rbp - 0xe8]
    r12 = v16279;

    // 0x140885ee4: mov rdi, r12
    rdi = v20803;

    // 0x140885ee7: xor rdi, rsi
    rdi = t310;

    // 0x140885eea: imul rdi, rsi
    rdi = t311;

    // 0x140885eee: mov rcx, rdi
    rcx = v20814;

    // 0x140885ef1: shr rcx, 0x3c
    rcx = t312;

    // 0x140885ef5: mov r15, rdi
    r15 = v20814;

    // 0x140885ef8: shr r15, 0x20
    r15 = t313;

    // 0x140885efc: shr r15, cl
    r15 = t314;

    // 0x140885f0c: xor r15, rdi
    r15 = t315;

    // 0x140885f0f: imul r15, rsi
    r15 = t316;

    // 0x140885f1d: mov rdi, r12
    rdi = v20803;

    // 0x140885f20: xor rdi, rax
    rdi = t317;

    // 0x140885f23: imul rdi, rax
    rdi = t318;

    // 0x140885f27: mov rcx, rdi
    rcx = v20875;

    // 0x140885f2a: shr rcx, 0x3c
    rcx = t319;

    // 0x140885f2e: mov rdx, rdi
    rdx = v20875;

    // 0x140885f31: shr rdx, 0x20
    rdx = t320;

    // 0x140885f35: shr rdx, cl
    rdx = t321;

    // 0x140885f38: xor rdx, rdi
    rdx = t322;

    // 0x140885f3b: imul rdx, rax
    rdx = t323;

    // 0x140885f4d: mov rax, qword ptr [rbp - 0x20]
    rax = v19139;

    // 0x140885f5c: xor r15, rdx
    r15 = t324;

    // 0x140885f6e: sete dil
    rdi = t325;

    // 0x140885f7c: mov rax, r12
    rax = v20803;

    // 0x140885f7f: xor rax, rbx
    rax = t326;

    // 0x140885f82: imul rax, rbx
    rax = t327;

    // 0x140885f86: mov rcx, rax
    rcx = v20982;

    // 0x140885f89: shr rcx, 0x3c
    rcx = t328;

    // 0x140885f8d: mov r15, rax
    r15 = v20982;

    // 0x140885f90: shr r15, 0x20
    r15 = t329;

    // 0x140885f94: shr r15, cl
    r15 = t330;

    // 0x140885f97: xor r15, rax
    r15 = t331;

    // 0x140885f9a: imul r15, rbx
    r15 = t332;

    // 0x140885fa1: xor r15, rdx
    r15 = t333;

    // 0x140885fb3: sete sil
    rsi = t334;

    // 0x140885fc1: mov rax, r12
    rax = v20803;

    // 0x140885fc4: xor rax, r11
    rax = t335;

    // 0x140885fc7: imul rax, r11
    rax = t336;

    // 0x140885fcb: mov rcx, rax
    rcx = v21066;

    // 0x140885fce: shr rcx, 0x3c
    rcx = t337;

    // 0x140885fd2: mov r15, rax
    r15 = v21066;

    // 0x140885fd5: shr r15, 0x20
    r15 = t338;

    // 0x140885fd9: shr r15, cl
    r15 = t339;

    // 0x140885fdc: xor r15, rax
    r15 = t340;

    // 0x140885fdf: imul r15, r11
    r15 = t341;

    // 0x140885fe3: xor r15, rdx
    r15 = t342;

    // 0x140885ff8: sete al
    rax = t343;

    // 0x140885ffb: and eax, esi
    rax = t344;

    // 0x140885ffd: mov r11, rax
    r11 = v21128;

    // 0x14088600a: xor r12, rax
    r12 = t345;

    // 0x14088600d: imul r12, rax
    r12 = t346;

    // 0x140886011: mov rcx, r12
    rcx = v21146;

    // 0x140886014: shr rcx, 0x3c
    rcx = t347;

    // 0x140886018: mov r15, r12
    r15 = v21146;

    // 0x14088601b: shr r15, 0x20
    r15 = t348;

    // 0x14088601f: shr r15, cl
    r15 = t349;

    // 0x140886025: xor r15, r12
    r15 = t350;

    // 0x140886028: imul r15, rax
    r15 = t351;

    // 0x14088602c: xor r15, rdx
    r15 = t352;

    // 0x140886036: add r8, r15
    r8 = v21193;

    // 0x140886039: sub r8, r9
    r8 = v21211;

    // 0x14088603c: sub r8, r13
    r8 = v21219;

    // 0x14088603f: sub r8, r14
    r8 = v21227;

    // 0x14088604c: add rax, r8
    rax = t353;

    // 0x14088604f: add r10, qword ptr [rbp - 0xc0]
    r10 = v16105;

    // 0x140886056: add r10, qword ptr [rbp - 0x30]
    r10 = v21253;

    // 0x14088605a: add r10, r9
    r10 = v21261;

    // 0x14088605d: add r10, r13
    r10 = v21269;

    // 0x140886060: add r10, r14
    r10 = v21277;

    // 0x140886078: add rcx, rax
    rcx = v21295;

    // 0x14088607f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v16118;

    // 0x140886086: mov r8, rcx
    r8 = v21337;

    // 0x140886089: and r8, 0xffffffffffffff00
    r8 = t354;

    // 0x140886090: mov rax, qword ptr [rbp - 0x58]
    rax = v20359;

    // 0x140886094: add rax, r8
    rax = t355;

    // 0x1408860a1: mov rdi, rax
    rdi = v21350;

    // 0x1408860a4: imul rdi, rdx
    rdi = t356;

    // 0x1408860aa: mov r9, qword ptr [rbp - 0x110]
    r9 = v20020;

    // 0x1408860d2: mov r10, qword ptr [rbp - 0x38]
    r10 = v20201;

    // 0x1408860e3: mov r9, r10
    r9 = v21426;

    // 0x1408860ea: imul r9, rax
    r9 = v21350;

    // 0x1408860f8: imul rsi, r9
    rsi = t357;

    // 0x1408860fc: add rsi, rdi
    rsi = t358;

    // 0x1408860ff: mov rdi, qword ptr [rbp - 0x48]
    rdi = v16360;

    // 0x14088610e: or rdi, r8
    rdi = t359;

    // 0x14088611b: imul r8, rax
    r8 = t360;

    // 0x140886129: imul rax, r9
    rax = t361;

    // 0x14088612d: add rax, r8
    rax = t362;

    // 0x140886130: imul rdx, rdi
    rdx = t363;

    // 0x140886134: add rdx, rax
    rdx = t364;

    // 0x140886141: imul rdi, r8
    rdi = t365;

    // 0x140886145: add rdi, rax
    rdi = t366;

    // 0x140886148: imul r8, rcx
    r8 = t367;

    // 0x14088614c: add r8, rax
    r8 = t368;

    // 0x14088614f: add rax, rcx
    rax = t369;

    // 0x140886152: mov r15, qword ptr [rbp - 0xb0]
    r15 = v17470;

    // 0x14088615d: add rsi, rdx
    rsi = v21456;

    // 0x140886160: sub rdi, rdx
    rdi = v21530;

    // 0x140886163: sub r8, rdx
    r8 = v21542;

    // 0x140886166: sub rax, rdx
    rax = v21550;

    // 0x140886169: mov r13, qword ptr [rbp - 0x70]
    r13 = v20448;

    // 0x140886171: add rsi, rdi
    rsi = v21564;

    // 0x140886174: sub r8, rdi
    r8 = v21580;

    // 0x140886177: sub rax, rdi
    rax = v21588;

    // 0x14088617a: mov r12, qword ptr [rbp - 0xb8]
    r12 = v16866;

    // 0x140886181: imul r8, r12
    r8 = v21610;

    // 0x140886185: add rsi, r8
    rsi = t370;

    // 0x140886188: sub rax, r8
    rax = t371;

    // 0x14088618b: mov rcx, r11
    rcx = v21175;

    // 0x14088618e: mov r11, qword ptr [rbp - 0x10]
    r11 = v20761;

    // 0x140886192: or rcx, r11
    rcx = v21650;

    // 0x140886195: mov rbx, qword ptr [rbp - 0x20]
    rbx = v20923;

    // 0x140886199: or rcx, rbx
    rcx = v21659;

    // 0x1408861a0: mov r14, rcx
    r14 = v21661;

    // 0x1408861a3: add rax, rsi
    rax = v21632;

    // 0x1408861a6: mov rcx, qword ptr [rbp - 0x150]
    rcx = v18454;

    // 0x1408861c8: mov r9, rdx
    r9 = v21693;

    // 0x1408861d9: imul r9, r10
    r9 = v21706;

    // 0x1408861ff: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v16131;

    // 0x14088620a: add rdi, rdx
    rdi = v21738;

    // 0x14088621b: add r8, rdx
    r8 = v21738;

    // 0x14088622c: add r9, rdx
    r9 = v21738;

    // 0x14088623d: add r10, rdx
    r10 = v21738;

    // 0x140886240: add rdx, rcx
    rdx = v21738;

    // 0x140886247: add rsi, rdi
    rsi = v21724;

    // 0x14088624a: sub r8, rdi
    r8 = v21766;

    // 0x14088624d: sub r9, rdi
    r9 = v21780;

    // 0x140886250: sub r10, rdi
    r10 = v21794;

    // 0x140886253: sub rdx, rdi
    rdx = v21802;

    // 0x140886256: or r13, r12
    r13 = v21626;

    // 0x140886259: imul r8, r13
    r8 = v21822;

    // 0x140886274: mov r15, r11
    r15 = v21650;

    // 0x140886277: add rsi, r9
    rsi = v21908;

    // 0x14088627a: sub r10, r9
    r10 = v21892;

    // 0x14088627d: sub rdx, r9
    rdx = v21900;

    // 0x140886280: mov r12, rbx
    r12 = v21659;

    // 0x140886287: add rsi, r10
    rsi = v21940;

    // 0x14088628a: sub rdx, r10
    rdx = v21930;

    // 0x14088628d: mov r11, qword ptr [rbp - 0x50]
    r11 = v21175;

    // 0x140886295: add rdx, rsi
    rdx = v21944;

    // 0x140886298: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v16144;

    // 0x1408862b8: add rsi, rcx
    rsi = v21974;

    // 0x1408862bb: mov r8, rsi
    r8 = v21997;

    // 0x1408862be: mov rcx, qword ptr [rbp - 0x190]
    rcx = v16757;

    // 0x1408862c5: or rcx, qword ptr [rbp - 0x198]
    rcx = v16648;

    // 0x1408862ce: or rcx, qword ptr [rbp - 0x188]
    rcx = v16844;

    // 0x1408862db: mov rcx, qword ptr [rbp - 0x178]
    rcx = v17391;

    // 0x1408862e9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v16068;

    // 0x1408862f0: mov r9, qword ptr [rbp - 0x30]
    r9 = v21318;

    // 0x140886322: or rsi, r14
    rsi = v21672;

    // 0x14088633d: add rdx, rax
    rdx = v22157;

    // 0x140886340: imul rdx, qword ptr [rbp - 0x1a8]
    rdx = t372;

    // 0x14088634c: mov r14, rcx
    r14 = v22048;

    // 0x14088634f: mov rcx, qword ptr [rbp - 0x170]
    rcx = v17545;

    // 0x140886356: mov rsi, qword ptr [rbp - 0x168]
    rsi = v17634;

    // 0x14088635d: add rcx, rsi
    rcx = v22186;

    // 0x140886360: mov rax, qword ptr [rbp - 0x160]
    rax = v17619;

    // 0x140886367: add rax, rax
    rax = v22196;

    // 0x14088636a: mov rdx, rcx
    rdx = v22188;

    // 0x14088636d: sub rdx, rax
    rdx = v22206;

    // 0x14088638f: or rax, rdx
    rax = v22235;

    // 0x1408863a0: mov r8, rax
    r8 = v22265;

    // 0x1408863a3: mov rdx, rax
    rdx = v22265;

    // 0x1408863b4: mov r10, qword ptr [rbp - 0x38]
    r10 = v21426;

    // 0x1408863ca: add rax, rdx
    rax = v22284;

    // 0x1408863db: add rdx, rdi
    rdx = v22274;

    // 0x1408863de: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v16266;

    // 0x1408863e5: imul rsi, rcx
    rsi = t373;

    // 0x1408863e9: add rsi, rdx
    rsi = v22324;

    // 0x1408863f6: imul rdi, rcx
    rdi = t374;

    // 0x1408863fa: add rdi, rdx
    rdi = v22338;

    // 0x140886407: imul r8, rcx
    r8 = t375;

    // 0x14088640b: add r8, rdx
    r8 = v22352;

    // 0x140886418: imul r9, rcx
    r9 = t376;

    // 0x14088641c: add r9, rdx
    r9 = v22366;

    // 0x14088641f: add rdx, rcx
    rdx = v22322;

    // 0x140886422: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v17470;

    // 0x14088642d: add rax, rsi
    rax = v22388;

    // 0x140886430: sub rdi, rsi
    rdi = v22342;

    // 0x140886433: sub r8, rsi
    r8 = v22356;

    // 0x140886436: sub r9, rsi
    r9 = v22370;

    // 0x140886439: sub rdx, rsi
    rdx = v22378;

    // 0x14088643c: imul rdi, r13
    rdi = v22400;

    // 0x140886440: add rax, rdi
    rax = v22432;

    // 0x140886443: sub r8, rdi
    r8 = t377;

    // 0x140886446: sub r9, rdi
    r9 = t378;

    // 0x140886449: sub rdx, rdi
    rdx = t379;

    // 0x140886450: add rax, r8
    rax = v22436;

    // 0x140886453: sub r9, r8
    r9 = v22452;

    // 0x140886456: sub rdx, r8
    rdx = v22460;

    // 0x14088645d: add rax, r9
    rax = v22472;

    // 0x140886460: sub rdx, r9
    rdx = v22488;

    // 0x140886467: mov r12, r11
    r12 = v21960;

    // 0x14088646a: add rdx, rax
    rdx = v22500;

    // 0x140886474: mov r13, r14
    r13 = v22182;

    // 0x140886477: mov r14, qword ptr [rbp - 0x78]
    r14 = v17167;

    // 0x14088648a: mov rdx, qword ptr [rbp - 0x158]
    rdx = v19282;

    // 0x140886491: imul r10, rdx
    r10 = v22577;

    // 0x1408864d3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v17118;

    // 0x1408864de: add rax, rdx
    rax = v22615;

    // 0x1408864f3: add rcx, rdx
    rcx = v22615;

    // 0x1408864f6: sub rcx, rax
    rcx = v22647;

    // 0x1408864f9: mov r10, qword ptr [rbp - 0x70]
    r10 = v20448;

    // 0x140886501: mov r11, qword ptr [rbp - 0xe8]
    r11 = v16279;

    // 0x140886508: imul rdi, r11
    rdi = t380;

    // 0x14088650c: add rdi, rdx
    rdi = t381;

    // 0x14088650f: sub rdi, rax
    rdi = v22675;

    // 0x140886512: sub rdi, rcx
    rdi = v22683;

    // 0x140886515: mov r15, rcx
    r15 = v22665;

    // 0x140886518: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v16866;

    // 0x14088651f: imul rdi, rbx
    rdi = v22691;

    // 0x14088652d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16360;

    // 0x140886537: sub r8, rax
    r8 = v22718;

    // 0x14088653a: sub r8, r15
    r8 = v22726;

    // 0x14088653d: sub r8, rdi
    r8 = t382;

    // 0x14088654a: add r9, r8
    r9 = t383;

    // 0x14088654d: add rdx, r11
    rdx = t384;

    // 0x140886550: sub rdx, rax
    rdx = v22760;

    // 0x140886553: add rax, rsi
    rax = v22601;

    // 0x140886556: sub rdx, r15
    rdx = v22768;

    // 0x140886559: add rax, r15
    rax = v22776;

    // 0x14088655c: sub rdx, rdi
    rdx = t385;

    // 0x14088655f: add rax, rdi
    rax = t386;

    // 0x140886562: mov rsi, r9
    rsi = v22752;

    // 0x140886565: mov r11, qword ptr [rbp - 0x10]
    r11 = v20761;

    // 0x14088656d: sub rdx, rsi
    rdx = v22800;

    // 0x140886570: sub r9, rsi
    r9 = v22752;

    // 0x140886573: add rax, rsi
    rax = v22808;

    // 0x140886576: mov r15, qword ptr [rbp - 0x20]
    r15 = v20923;

    // 0x14088657e: sub r9, rdx
    r9 = v22832;

    // 0x140886581: add rax, rdx
    rax = v22840;

    // 0x140886588: add rax, r9
    rax = v22862;

    // 0x1408865ac: add rax, qword ptr [rbp - 0x138]
    rax = v19980;

    // 0x1408865d1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v16498;

    // 0x1408865e6: add rcx, rax
    rcx = v22941;

    // 0x1408865e9: or r10, r14
    r10 = v22559;

    // 0x1408865f0: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v16318;

    // 0x1408865f7: imul rdx, rcx
    rdx = t387;

    // 0x1408865fb: add rdx, rax
    rdx = v22970;

    // 0x140886608: mov r8, qword ptr [rbp - 0x90]
    r8 = v19215;

    // 0x140886613: add rdi, rax
    rdi = v22986;

    // 0x140886616: add rcx, rax
    rcx = v22968;

    // 0x140886619: add rax, r8
    rax = v22984;

    // 0x14088661c: sub rdx, r10
    rdx = v22974;

    // 0x14088661f: sub rdi, r10
    rdi = v22990;

    // 0x140886622: sub rcx, r10
    rcx = v22998;

    // 0x140886625: sub rax, r10
    rax = v23006;

    // 0x140886628: add r10, rsi
    r10 = v22924;

    // 0x14088662b: imul rdx, rbx
    rdx = v23014;

    // 0x14088662f: sub rdi, rdx
    rdi = t388;

    // 0x140886632: sub rcx, rdx
    rcx = t389;

    // 0x140886635: sub rax, rdx
    rax = t390;

    // 0x140886638: add r10, rdx
    r10 = t391;

    // 0x14088663f: sub rcx, rdi
    rcx = v23066;

    // 0x140886642: sub rax, rdi
    rax = v23074;

    // 0x140886645: add r10, rdi
    r10 = v23082;

    // 0x14088664c: sub rax, rcx
    rax = v23102;

    // 0x14088664f: add r10, rcx
    r10 = v23110;

    // 0x14088665c: add rdx, r10
    rdx = t392;

    // 0x140886663: add rdx, rax
    rdx = v23140;

    // 0x1408866b6: mov r14, qword ptr [rbp - 0xc0]
    r14 = v16105;

    // 0x14088670f: mov r8, qword ptr [rbp - 0x40]
    r8 = v16238;

    // 0x14088673d: mov r13, r14
    r13 = v23269;

    // 0x140886743: add r8, qword ptr [rbp - 0x130]
    r8 = t393;

    // 0x14088675d: mov r15d, r8d
    r15 = t394;

    // 0x140886760: sub r15d, r10d
    r15 = t395;

    // 0x140886763: sub r15d, r14d
    r15 = t395;

    // 0x140886776: movzx r11d, r11b
    r11 = 0x0;

    // 0x14088677e: imul r13d, r11d
    r13 = 0x0;

    // 0x140886785: sub r15d, r13d
    r15 = t395;

    // 0x140886796: sub r15d, r12d
    r15 = t395;

    // 0x14088679c: mov r12, qword ptr [rbp - 0x50]
    r12 = v21175;

    // 0x1408867a4: add r14d, r15d
    r14 = 0xab563855;

    // 0x1408867a7: mov r15, qword ptr [rbp - 0xf8]
    r15 = v16068;

    // 0x1408867b5: shr r9, 0x20
    r9 = 0xf9ba788a;

    // 0x1408867e8: imul r10d, r11d
    r10 = 0x0;

    // 0x1408867f8: shr r8, 0x20
    r8 = t396;

    // 0x1408867fc: sub r8d, eax
    r8 = t397;

    // 0x1408867ff: sub r8d, edx
    r8 = t397;

    // 0x140886804: sub r8d, r10d
    r8 = t397;

    // 0x14088680a: sub r8d, esi
    r8 = t397;

    // 0x14088680f: mov rdi, r12
    rdi = v23555;

    // 0x140886812: imul r8d, edi
    r8 = 0x0;

    // 0x140886819: mov r12, r15
    r12 = v23569;

    // 0x140886861: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v21854;

    // 0x14088687e: imul rcx, rsi
    rcx = v23870;

    // 0x140886882: add rcx, qword ptr [rbp - 0x1c0]
    rcx = 0x52f56e1a3d67b82d;

    // 0x140886893: imul rsi, rax
    rsi = v23890;

    // 0x1408868a4: imul rax, qword ptr [rbp - 0x10]
    rax = 0x0;

    // 0x1408868a9: sub rsi, rax
    rsi = v23892;

    // 0x1408868b9: imul rdx, qword ptr [rbp - 0x20]
    rdx = 0x0;

    // 0x1408868be: sub rsi, rdx
    rsi = v23910;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t412;
    *(uint8_t*)0x7fff001fee96 = t413;
    *(uint8_t*)0x7fff001fee95 = t414;
    *(uint8_t*)0x7fff001fee94 = t415;
    *(uint8_t*)0x7fff001fee93 = t416;
    *(uint8_t*)0x7fff001fee92 = t417;
    *(uint8_t*)0x7fff001fee91 = t418;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t419;
    *(uint8_t*)0x7fff001feece = t420;
    *(uint8_t*)0x7fff001feecd = t421;
    *(uint8_t*)0x7fff001feecc = t422;
    *(uint8_t*)0x7fff001feecb = t423;
    *(uint8_t*)0x7fff001feeca = t424;
    *(uint8_t*)0x7fff001feec9 = t425;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t433;
    *(uint8_t*)0x7fff001fef2e = t434;
    *(uint8_t*)0x7fff001fef2d = t435;
    *(uint8_t*)0x7fff001fef2c = t436;
    *(uint8_t*)0x7fff001fef2b = t437;
    *(uint8_t*)0x7fff001fef2a = t438;
    *(uint8_t*)0x7fff001fef29 = t439;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t440;
    *(uint8_t*)0x7fff001fef3e = t441;
    *(uint8_t*)0x7fff001fef3d = t442;
    *(uint8_t*)0x7fff001fef3c = t443;
    *(uint8_t*)0x7fff001fef3b = t444;
    *(uint8_t*)0x7fff001fef3a = t445;
    *(uint8_t*)0x7fff001fef39 = t446;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t447;
    *(uint8_t*)0x7fff001fef46 = t448;
    *(uint8_t*)0x7fff001fef45 = t449;
    *(uint8_t*)0x7fff001fef44 = t450;
    *(uint8_t*)0x7fff001fef43 = t451;
    *(uint8_t*)0x7fff001fef42 = t452;
    *(uint8_t*)0x7fff001fef41 = t453;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t461;
    *(uint8_t*)0x7fff001fef96 = t462;
    *(uint8_t*)0x7fff001fef95 = t463;
    *(uint8_t*)0x7fff001fef94 = t464;
    *(uint8_t*)0x7fff001fef93 = t465;
    *(uint8_t*)0x7fff001fef92 = t466;
    *(uint8_t*)0x7fff001fef91 = t467;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t468;
    *(uint8_t*)0x7fff001fef9e = t469;
    *(uint8_t*)0x7fff001fef9d = t470;
    *(uint8_t*)0x7fff001fef9c = t471;
    *(uint8_t*)0x7fff001fef9b = t472;
    *(uint8_t*)0x7fff001fef9a = t473;
    *(uint8_t*)0x7fff001fef99 = t474;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140477228: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422fe8c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422fe8d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a16084: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a16093: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x142a1609f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t482;
    *(uint8_t*)0x7fff001fedbe = t483;
    *(uint8_t*)0x7fff001fedbd = t484;
    *(uint8_t*)0x7fff001fedbc = t485;
    *(uint8_t*)0x7fff001fedbb = t486;
    *(uint8_t*)0x7fff001fedba = t487;
    *(uint8_t*)0x7fff001fedb9 = t488;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x142a160a8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x142a160b1: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t496;
    *(uint8_t*)0x7fff001fecce = t497;
    *(uint8_t*)0x7fff001feccd = t498;
    *(uint8_t*)0x7fff001feccc = t499;
    *(uint8_t*)0x7fff001feccb = t500;
    *(uint8_t*)0x7fff001fecca = t501;
    *(uint8_t*)0x7fff001fecc9 = t502;
    *(uint64_t*)0x7fff001fecc8 = v2831;

    // 0x142a160c0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2844;

    // 0x142a160cc: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v2857;

    // 0x142a160f2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x91d72eb065723159;

    // 0x142a16105: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x91d72eb06572315a;

    // 0x142a1610c: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2912;

    // 0x142a1611d: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2870;

    // 0x142a16139: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t503;
    *(uint8_t*)0x7fff001fed36 = t504;
    *(uint8_t*)0x7fff001fed35 = t505;
    *(uint8_t*)0x7fff001fed34 = t506;
    *(uint8_t*)0x7fff001fed33 = t507;
    *(uint8_t*)0x7fff001fed32 = t508;
    *(uint8_t*)0x7fff001fed31 = t509;
    *(uint64_t*)0x7fff001fed30 = v2963;

    // 0x142a16152: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v2996;

    // 0x142a16161: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t510;
    *(uint8_t*)0x7fff001fecbe = t511;
    *(uint8_t*)0x7fff001fecbd = t512;
    *(uint8_t*)0x7fff001fecbc = t513;
    *(uint8_t*)0x7fff001fecbb = t514;
    *(uint8_t*)0x7fff001fecba = t515;
    *(uint8_t*)0x7fff001fecb9 = t516;
    *(uint64_t*)0x7fff001fecb8 = v3009;

    // 0x142a16170: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t517;
    *(uint8_t*)0x7fff001fedee = t518;
    *(uint8_t*)0x7fff001feded = t519;
    *(uint8_t*)0x7fff001fedec = t520;
    *(uint8_t*)0x7fff001fedeb = t521;
    *(uint8_t*)0x7fff001fedea = t522;
    *(uint8_t*)0x7fff001fede9 = t523;
    *(uint64_t*)0x7fff001fede8 = v3022;

    // 0x142a1617c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t524;
    *(uint8_t*)0x7fff001fecb6 = t525;
    *(uint8_t*)0x7fff001fecb5 = t526;
    *(uint8_t*)0x7fff001fecb4 = t527;
    *(uint8_t*)0x7fff001fecb3 = t528;
    *(uint8_t*)0x7fff001fecb2 = t529;
    *(uint8_t*)0x7fff001fecb1 = t530;
    *(uint64_t*)0x7fff001fecb0 = v3035;

    // 0x142a1618b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t531;
    *(uint8_t*)0x7fff001fecae = t532;
    *(uint8_t*)0x7fff001fecad = t533;
    *(uint8_t*)0x7fff001fecac = t534;
    *(uint8_t*)0x7fff001fecab = t535;
    *(uint8_t*)0x7fff001fecaa = t536;
    *(uint8_t*)0x7fff001feca9 = t537;
    *(uint64_t*)0x7fff001feca8 = v3048;

    // 0x142a161a1: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3063;

    // 0x142a1621c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3193;

    // 0x142a16259: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3266;

    // 0x142a1627a: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v3189;

    // 0x142a16296: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3348;

    // 0x142a162d6: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3421;

    // 0x142a16353: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3575;

    // 0x142a16383: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3571;

    // 0x142a1639a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3666;

    // 0x142a163e2: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3760;

    // 0x142a163f6: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3782;

    // 0x142a16491: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x142a164af: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3991;

    // 0x142a164c0: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4020;

    // 0x142a164e4: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4073;

    // 0x142a16524: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4146;

    // 0x142a16538: mov qword ptr [rbp - 0x160], r14
    *(uint64_t*)0x7fff001fecd0 = v4185;

    // 0x142a165dc: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4309;

    // 0x142a16632: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x528ca1b7478c04c3;

    // 0x142a16652: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4499;

    // 0x142a1667e: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4495;

    // 0x142a166ab: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t538;
    *(uint8_t*)0x7fff001fed9e = t539;
    *(uint8_t*)0x7fff001fed9d = t540;
    *(uint8_t*)0x7fff001fed9c = t541;
    *(uint8_t*)0x7fff001fed9b = t542;
    *(uint8_t*)0x7fff001fed9a = t543;
    *(uint8_t*)0x7fff001fed99 = t544;
    *(uint64_t*)0x7fff001fed98 = v4632;

    // 0x142a167ab: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t545;
    *(uint8_t*)0x7fff001fed96 = t546;
    *(uint8_t*)0x7fff001fed95 = t547;
    *(uint8_t*)0x7fff001fed94 = t548;
    *(uint8_t*)0x7fff001fed93 = t549;
    *(uint8_t*)0x7fff001fed92 = t550;
    *(uint8_t*)0x7fff001fed91 = t551;
    *(uint64_t*)0x7fff001fed90 = v4905;

    // 0x142a167b9: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4928;

    // 0x142a16808: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v5013;

    // 0x142a1681c: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v4418;

    // 0x142a1684c: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v5096;

    // 0x142a1685b: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t552;
    *(uint8_t*)0x7fff001fed06 = t553;
    *(uint8_t*)0x7fff001fed05 = t554;
    *(uint8_t*)0x7fff001fed04 = t555;
    *(uint8_t*)0x7fff001fed03 = t556;
    *(uint8_t*)0x7fff001fed02 = t557;
    *(uint8_t*)0x7fff001fed01 = t558;
    *(uint64_t*)0x7fff001fed00 = v5118;

    // 0x142a16866: mov qword ptr [rbp - 0x138], r14
    *(uint64_t*)0x7fff001fecf8 = v5133;

    // 0x142a168b4: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5218;

    // 0x142a1698c: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v5474;

    // 0x142a169d5: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v5561;

    // 0x142a16a0a: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5623;

    // 0x142a16a39: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5693;

    // 0x142a16a6f: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v5749;

    // 0x142a16aa6: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v5818;

    // 0x142a16b88: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5864;

    // 0x142a16bbe: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x19d984533c8688f8;

    // 0x142a16bfb: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v6229;

    // 0x142a16c68: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v6211;

    // 0x142a16ca9: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v6335;

    // 0x142a16cb3: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6484;

    // 0x142a16ce5: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6554;

    // 0x142a16cf2: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6576;

    // 0x142a16d36: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v6678;

    // 0x142a16d41: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t559;
    *(uint8_t*)0x7fff001fed9e = t560;
    *(uint8_t*)0x7fff001fed9d = t561;
    *(uint8_t*)0x7fff001fed9c = t562;
    *(uint8_t*)0x7fff001fed9b = t563;
    *(uint8_t*)0x7fff001fed9a = t564;
    *(uint8_t*)0x7fff001fed99 = t565;
    *(uint64_t*)0x7fff001fed98 = v6700;

    // 0x142a16d56: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6721;

    // 0x142a16d7a: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142a16da6: mov dword ptr [rbp - 0xe4], r8d
    *(uint32_t*)0x7fff001fed4c = 0xff;

    // 0x142a16db4: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a16dbd: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a16df4: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v6977;

    // 0x142a16eea: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7257;

    // 0x142a16f02: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t566;
    *(uint8_t*)0x7fff001fee26 = t567;
    *(uint8_t*)0x7fff001fee25 = t568;
    *(uint8_t*)0x7fff001fee24 = t569;
    *(uint8_t*)0x7fff001fee23 = t570;
    *(uint8_t*)0x7fff001fee22 = t571;
    *(uint8_t*)0x7fff001fee21 = t572;
    *(uint64_t*)0x7fff001fee20 = v7282;

    // 0x142a16f32: mov dword ptr [rbp - 0x90], r10d
    *(uint32_t*)0x7fff001feda0 = 0xff;

    // 0x142a16f3f: mov dword ptr [rbp - 0xe8], r8d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142a16f54: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a16f5d: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a16f76: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a16f89: test ebx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a16fb4: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v7542;

    // 0x142a16fff: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7643;

    // 0x142a1700b: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v7670;

    // 0x142a1701c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t573;
    *(uint8_t*)0x7fff001fee26 = t574;
    *(uint8_t*)0x7fff001fee25 = t575;
    *(uint8_t*)0x7fff001fee24 = t576;
    *(uint8_t*)0x7fff001fee23 = t577;
    *(uint8_t*)0x7fff001fee22 = t578;
    *(uint8_t*)0x7fff001fee21 = t579;
    *(uint64_t*)0x7fff001fee20 = v7695;

    // 0x142a17028: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7714;

    // 0x142a17043: cmp eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a1704d: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a17065: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a1707a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7829;

    // 0x142a17095: mov qword ptr [r8 + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xbf;
    *(uint64_t*)0x7fff001ff008 = v7852;

    // 0x142a171be: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v8214;

    // 0x142a171fa: test dword ptr [rbp - 0xe8], 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a1720d: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a17237: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a17244: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a17280: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8492;

    // 0x142a17295: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v8515;

    // 0x142a172f8: mov qword ptr [r14], rax
    *(uint64_t*)0x7fff001fee40 = v8651;

    // 0x142a17302: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v8664;

    // 0x142a17306: mov qword ptr [r14 + 0x30], rdi
    *(uint64_t*)0x7fff001fee70 = v8604;

    // 0x142a1732a: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t587;
    *(uint8_t*)0x7fff001fee96 = t588;
    *(uint8_t*)0x7fff001fee95 = t589;
    *(uint8_t*)0x7fff001fee94 = t590;
    *(uint8_t*)0x7fff001fee93 = t591;
    *(uint8_t*)0x7fff001fee92 = t592;
    *(uint8_t*)0x7fff001fee91 = t593;
    *(uint64_t*)0x7fff001fee90 = v8726;

    // 0x142a17361: or qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6554;

    // 0x142a173d2: mov qword ptr [r12 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v8958;

    // 0x142a17474: mov qword ptr [r12 + 0x100], r9
    *(uint64_t*)0x7fff001fef40 = v9141;

    // 0x142a174f8: mov qword ptr [rdx + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t594;
    *(uint8_t*)0x7fff001fef96 = t595;
    *(uint8_t*)0x7fff001fef95 = t596;
    *(uint8_t*)0x7fff001fef94 = t597;
    *(uint8_t*)0x7fff001fef93 = t598;
    *(uint8_t*)0x7fff001fef92 = t599;
    *(uint8_t*)0x7fff001fef91 = t600;
    *(uint64_t*)0x7fff001fef90 = v9322;

    // 0x142a175b3: mov qword ptr [r10 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v9572;

    // 0x142a17609: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v9711;

    // 0x142a17677: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9820;

    // 0x140391e81: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x140391e85;

    // 0x14027bf43: cmp r8, 8
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x14027bf80: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140391e8d: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x140391e92;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t608;
    *(uint8_t*)0x7fff001fee4e = t609;
    *(uint8_t*)0x7fff001fee4d = t610;
    *(uint8_t*)0x7fff001fee4c = t611;
    *(uint8_t*)0x7fff001fee4b = t612;
    *(uint8_t*)0x7fff001fee4a = t613;
    *(uint8_t*)0x7fff001fee49 = t614;
    *(uint64_t*)0x7fff001fee48 = v10018;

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
    *(uint64_t*)0x7fff001fee70 = v10024;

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
    *(uint64_t*)0x7fff001fee88 = v10028;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t615;
    *(uint8_t*)0x7fff001fee96 = t616;
    *(uint8_t*)0x7fff001fee95 = t617;
    *(uint8_t*)0x7fff001fee94 = t618;
    *(uint8_t*)0x7fff001fee93 = t619;
    *(uint8_t*)0x7fff001fee92 = t620;
    *(uint8_t*)0x7fff001fee91 = t621;
    *(uint64_t*)0x7fff001fee90 = v10030;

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
    *(uint8_t*)0x7fff001feecf = t622;
    *(uint8_t*)0x7fff001feece = t623;
    *(uint8_t*)0x7fff001feecd = t624;
    *(uint8_t*)0x7fff001feecc = t625;
    *(uint8_t*)0x7fff001feecb = t626;
    *(uint8_t*)0x7fff001feeca = t627;
    *(uint8_t*)0x7fff001feec9 = t628;
    *(uint64_t*)0x7fff001feec8 = v10038;

    // 0x14038d0a3: push rax
    *(uint8_t*)0x7fff001fee37 = t629;
    *(uint8_t*)0x7fff001fee36 = t630;
    *(uint8_t*)0x7fff001fee35 = t631;
    *(uint8_t*)0x7fff001fee34 = t632;
    *(uint8_t*)0x7fff001fee33 = t633;
    *(uint8_t*)0x7fff001fee32 = t634;
    *(uint8_t*)0x7fff001fee31 = t635;
    *(uint64_t*)0x7fff001fee30 = v10096;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10324;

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
    *(uint8_t*)0x7fff001fee37 = t636;
    *(uint8_t*)0x7fff001fee36 = t637;
    *(uint8_t*)0x7fff001fee35 = t638;
    *(uint8_t*)0x7fff001fee34 = t639;
    *(uint8_t*)0x7fff001fee33 = t640;
    *(uint8_t*)0x7fff001fee32 = t641;
    *(uint8_t*)0x7fff001fee31 = t642;
    *(uint64_t*)0x7fff001fee30 = v10338;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10372;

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
    *(uint8_t*)0x7fff001fee2f = t643;
    *(uint8_t*)0x7fff001fee2e = t644;
    *(uint8_t*)0x7fff001fee2d = t645;
    *(uint8_t*)0x7fff001fee2c = t646;
    *(uint8_t*)0x7fff001fee2b = t647;
    *(uint8_t*)0x7fff001fee2a = t648;
    *(uint8_t*)0x7fff001fee29 = t649;
    *(uint64_t*)0x7fff001fee28 = v10385;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t650;
    *(uint8_t*)0x7fff001fee26 = t651;
    *(uint8_t*)0x7fff001fee25 = t652;
    *(uint8_t*)0x7fff001fee24 = t653;
    *(uint8_t*)0x7fff001fee23 = t654;
    *(uint8_t*)0x7fff001fee22 = t655;
    *(uint8_t*)0x7fff001fee21 = t656;
    *(uint64_t*)0x7fff001fee20 = v10068;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v10447;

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
    *(uint8_t*)0x7fff001fef2f = t657;
    *(uint8_t*)0x7fff001fef2e = t658;
    *(uint8_t*)0x7fff001fef2d = t659;
    *(uint8_t*)0x7fff001fef2c = t660;
    *(uint8_t*)0x7fff001fef2b = t661;
    *(uint8_t*)0x7fff001fef2a = t662;
    *(uint8_t*)0x7fff001fef29 = t663;
    *(uint64_t*)0x7fff001fef28 = v10048;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t664;
    *(uint8_t*)0x7fff001fef36 = t665;
    *(uint8_t*)0x7fff001fef35 = t666;
    *(uint8_t*)0x7fff001fef34 = t667;
    *(uint8_t*)0x7fff001fef33 = t668;
    *(uint8_t*)0x7fff001fef32 = t669;
    *(uint8_t*)0x7fff001fef31 = t670;
    *(uint64_t*)0x7fff001fef30 = v10463;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t671;
    *(uint8_t*)0x7fff001fef3e = t672;
    *(uint8_t*)0x7fff001fef3d = t673;
    *(uint8_t*)0x7fff001fef3c = t674;
    *(uint8_t*)0x7fff001fef3b = t675;
    *(uint8_t*)0x7fff001fef3a = t676;
    *(uint8_t*)0x7fff001fef39 = t677;
    *(uint64_t*)0x7fff001fef38 = v10052;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint64_t*)0x7fff001fef40 = v10054;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10056;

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
    *(uint8_t*)0x7fff001fef67 = t678;
    *(uint8_t*)0x7fff001fef66 = t679;
    *(uint8_t*)0x7fff001fef65 = t680;
    *(uint8_t*)0x7fff001fef64 = t681;
    *(uint8_t*)0x7fff001fef63 = t682;
    *(uint8_t*)0x7fff001fef62 = t683;
    *(uint8_t*)0x7fff001fef61 = t684;
    *(uint64_t*)0x7fff001fef60 = v10060;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10062;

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
    *(uint8_t*)0x7fff001fef97 = t685;
    *(uint8_t*)0x7fff001fef96 = t686;
    *(uint8_t*)0x7fff001fef95 = t687;
    *(uint8_t*)0x7fff001fef94 = t688;
    *(uint8_t*)0x7fff001fef93 = t689;
    *(uint8_t*)0x7fff001fef92 = t690;
    *(uint8_t*)0x7fff001fef91 = t691;
    *(uint64_t*)0x7fff001fef90 = v10460;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10070;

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
    *(uint8_t*)0x7fff001fefb7 = t692;
    *(uint8_t*)0x7fff001fefb6 = t693;
    *(uint8_t*)0x7fff001fefb5 = t694;
    *(uint8_t*)0x7fff001fefb4 = t695;
    *(uint8_t*)0x7fff001fefb3 = t696;
    *(uint8_t*)0x7fff001fefb2 = t697;
    *(uint8_t*)0x7fff001fefb1 = t698;
    *(uint64_t*)0x7fff001fefb0 = v10074;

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

    // 0x140391e9c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10734;

    // 0x1429324ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10767;

    // 0x14293250d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10786;

    // 0x14293251f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10799;

    // 0x142932531: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10812;

    // 0x142932546: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v10827;

    // 0x1425e32af: push rbp
    *(uint8_t*)0x7fff001fee37 = t678;
    *(uint8_t*)0x7fff001fee36 = t679;
    *(uint8_t*)0x7fff001fee35 = t680;
    *(uint8_t*)0x7fff001fee34 = t681;
    *(uint8_t*)0x7fff001fee33 = t682;
    *(uint8_t*)0x7fff001fee32 = t683;
    *(uint8_t*)0x7fff001fee31 = t684;
    *(uint64_t*)0x7fff001fee30 = v10060;

    // 0x1425e32ca: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v10890;

    // 0x1425e32d9: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t699;
    *(uint8_t*)0x7fff001fede6 = t700;
    *(uint8_t*)0x7fff001fede5 = t701;
    *(uint8_t*)0x7fff001fede4 = t702;
    *(uint8_t*)0x7fff001fede3 = t703;
    *(uint8_t*)0x7fff001fede2 = t704;
    *(uint8_t*)0x7fff001fede1 = t705;
    *(uint64_t*)0x7fff001fede0 = v10903;

    // 0x1425e32e5: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v10916;

    // 0x1425e331b: add r9d, r8d
    *(bytes<0>*)<sym> = t706;

    // 0x1425e3321: cmp rax, rsi
    *(bytes<0>*)<sym> = t707;

    // 0x1425e332b: cmp rdx, rdi
    *(bytes<0>*)<sym> = t708;

    // 0x1425e332e: adc r10d, r9d
    *(bytes<0>*)<sym> = t709;

    // 0x1425e3342: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd3d2b446c71934ad;

    // 0x1425e3356: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd3d2b446c71934ae;

    // 0x1425e336d: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v10929;

    // 0x1425e33f2: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v11072;

    // 0x1425e3419: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v11295;

    // 0x1425e342d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v11124;

    // 0x1425e3450: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v11361;

    // 0x1425e3459: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t710;
    *(uint8_t*)0x7fff001fedd6 = t711;
    *(uint8_t*)0x7fff001fedd5 = t712;
    *(uint8_t*)0x7fff001fedd4 = t713;
    *(uint8_t*)0x7fff001fedd3 = t714;
    *(uint8_t*)0x7fff001fedd2 = t715;
    *(uint8_t*)0x7fff001fedd1 = t716;
    *(uint64_t*)0x7fff001fedd0 = v11374;

    // 0x1425e3462: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v11387;

    // 0x1425e346e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t717;
    *(uint8_t*)0x7fff001fed1e = t718;
    *(uint8_t*)0x7fff001fed1d = t719;
    *(uint8_t*)0x7fff001fed1c = t720;
    *(uint8_t*)0x7fff001fed1b = t721;
    *(uint8_t*)0x7fff001fed1a = t722;
    *(uint8_t*)0x7fff001fed19 = t723;
    *(uint64_t*)0x7fff001fed18 = v11400;

    // 0x1425e347d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t724;
    *(uint8_t*)0x7fff001fedde = t725;
    *(uint8_t*)0x7fff001feddd = t726;
    *(uint8_t*)0x7fff001feddc = t727;
    *(uint8_t*)0x7fff001feddb = t728;
    *(uint8_t*)0x7fff001fedda = t729;
    *(uint8_t*)0x7fff001fedd9 = t730;
    *(uint64_t*)0x7fff001fedd8 = v11413;

    // 0x1425e3491: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t731;
    *(uint8_t*)0x7fff001fed3e = t732;
    *(uint8_t*)0x7fff001fed3d = t733;
    *(uint8_t*)0x7fff001fed3c = t734;
    *(uint8_t*)0x7fff001fed3b = t735;
    *(uint8_t*)0x7fff001fed3a = t736;
    *(uint8_t*)0x7fff001fed39 = t737;
    *(uint64_t*)0x7fff001fed38 = v11428;

    // 0x1425e34a0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t738;
    *(uint8_t*)0x7fff001fed36 = t739;
    *(uint8_t*)0x7fff001fed35 = t740;
    *(uint8_t*)0x7fff001fed34 = t741;
    *(uint8_t*)0x7fff001fed33 = t742;
    *(uint8_t*)0x7fff001fed32 = t743;
    *(uint8_t*)0x7fff001fed31 = t744;
    *(uint64_t*)0x7fff001fed30 = v11441;

    // 0x1425e34af: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t745;
    *(uint8_t*)0x7fff001fed26 = t746;
    *(uint8_t*)0x7fff001fed25 = t747;
    *(uint8_t*)0x7fff001fed24 = t748;
    *(uint8_t*)0x7fff001fed23 = t749;
    *(uint8_t*)0x7fff001fed22 = t750;
    *(uint8_t*)0x7fff001fed21 = t751;
    *(uint64_t*)0x7fff001fed20 = v11454;

    // 0x1425e34be: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v11467;

    // 0x1425e34cd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v11480;

    // 0x1425e34d1: mov byte ptr [rbx + r10], r14b
    *(uint8_t*)0x1e0 = 0x0;

    // 0x1425e34dc: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v11277;

    // 0x1425e34f5: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11542;

    // 0x1425e353c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd5dd1afa22bfe87d;

    // 0x1425e3542: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v11646;

    // 0x1425e3556: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11663;

    // 0x1425e3575: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v11426;

    // 0x1425e35d3: cmp rdi, r11
    *(bytes<0>*)<sym> = 0xc18a418fc5ce9d70;

    // 0x1425e35dc: mov qword ptr [rdx + r9], rcx
    *(uint64_t*)0x7fff001fedb8 = v11715;

    // 0x1425e3633: mov ebx, dword ptr [rax + r9]
    *(bytes<0>*)<sym> = t752;

    // 0x1425e366b: neg r10d
    *(bytes<0>*)<sym> = t753;

    // 0x1425e3674: and r10d, r14d
    *(bytes<0>*)<sym> = t754;

    // 0x1425e3677: mov eax, edi
    *(bytes<0>*)<sym> = t755;

    // 0x1425e3679: sub eax, ebx
    *(bytes<0>*)<sym> = t756;

    // 0x1425e367b: and eax, r14d
    *(bytes<0>*)<sym> = t757;

    // 0x1425e367e: mov edx, edi
    *(bytes<0>*)<sym> = t755;

    // 0x1425e3680: shr edx, 0xb
    *(bytes<0>*)<sym> = t758;

    // 0x1425e3683: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v10730;

    // 0x1425e368d: shr r12d, 0xb
    *(bytes<0>*)<sym> = t759;

    // 0x1425e3694: cmp r10w, ax
    *(bytes<0>*)<sym> = t760;

    // 0x1425e369f: test r10d, r10d
    *(bytes<0>*)<sym> = v11990;

    // 0x1425e36a6: add edx, r13d
    *(bytes<0>*)<sym> = t761;

    // 0x1425e36ac: sub r10d, r12d
    *(bytes<0>*)<sym> = t762;

    // 0x1425e36af: sub r10d, r15d
    *(bytes<0>*)<sym> = t763;

    // 0x1425e36b5: shl r10d, 0xb
    *(bytes<0>*)<sym> = t764;

    // 0x1425e36b9: or r10d, eax
    *(bytes<0>*)<sym> = t765;

    // 0x1425e36bc: and esi, r14d
    *(bytes<0>*)<sym> = t766;

    // 0x1425e36bf: shr edi, 0x16
    *(bytes<0>*)<sym> = t767;

    // 0x1425e36c2: shr ebx, 0x16
    *(bytes<0>*)<sym> = t768;

    // 0x1425e36c7: test edx, 0x7ff
    *(bytes<0>*)<sym> = t769;

    // 0x1425e36d0: and ecx, r13d
    *(bytes<0>*)<sym> = t770;

    // 0x1425e36d3: add r12d, r15d
    *(bytes<0>*)<sym> = t771;

    // 0x1425e36d6: neg r12d
    *(bytes<0>*)<sym> = t772;

    // 0x1425e36d9: and r12d, r14d
    *(bytes<0>*)<sym> = t773;

    // 0x1425e36de: cmp r12w, si
    *(bytes<0>*)<sym> = t774;

    // 0x1425e36e5: or eax, ecx
    *(bytes<0>*)<sym> = t775;

    // 0x1425e36eb: test r12d, r12d
    *(bytes<0>*)<sym> = v12196;

    // 0x1425e36f4: and edx, r15d
    *(bytes<0>*)<sym> = t776;

    // 0x1425e36f7: or edx, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x1425e36f9: add edx, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x1425e36fb: add eax, edi
    *(bytes<0>*)<sym> = t779;

    // 0x1425e36fd: sub eax, edx
    *(bytes<0>*)<sym> = t780;

    // 0x1425e36ff: shl eax, 0x16
    *(bytes<0>*)<sym> = t781;

    // 0x1425e3702: and r10d, 0x3fffff
    *(bytes<0>*)<sym> = t782;

    // 0x1425e3709: or r10d, eax
    *(bytes<0>*)<sym> = t783;

    // 0x1425e3716: mov dword ptr [rax + r9], r10d
    *(uint8_t*)0x7fff001fed03 = t784;
    *(uint8_t*)0x7fff001fed02 = t785;
    *(uint8_t*)0x7fff001fed01 = t786;
    *(uint32_t*)0x7fff001fed00 = v12313;

    // 0x1425e37ed: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t787;
    *(uint8_t*)0x7fff001fed6e = t788;
    *(uint8_t*)0x7fff001fed6d = t789;
    *(uint8_t*)0x7fff001fed6c = t790;
    *(uint8_t*)0x7fff001fed6b = t791;
    *(uint8_t*)0x7fff001fed6a = t792;
    *(uint8_t*)0x7fff001fed69 = t793;
    *(uint64_t*)0x7fff001fed68 = v12540;

    // 0x1425e380b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t794;
    *(uint8_t*)0x7fff001fed66 = t795;
    *(uint8_t*)0x7fff001fed65 = t796;
    *(uint8_t*)0x7fff001fed64 = t797;
    *(uint8_t*)0x7fff001fed63 = t798;
    *(uint8_t*)0x7fff001fed62 = t799;
    *(uint8_t*)0x7fff001fed61 = t800;
    *(uint64_t*)0x7fff001fed60 = v12580;

    // 0x1425e387e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t801;
    *(uint8_t*)0x7fff001fed7e = t802;
    *(uint8_t*)0x7fff001fed7d = t803;
    *(uint8_t*)0x7fff001fed7c = t804;
    *(uint8_t*)0x7fff001fed7b = t805;
    *(uint8_t*)0x7fff001fed7a = t806;
    *(uint8_t*)0x7fff001fed79 = t807;
    *(uint64_t*)0x7fff001fed78 = v12718;

    // 0x1425e3889: and r13d, edi
    *(bytes<0>*)<sym> = t808;

    // 0x1425e38a3: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t809;
    *(uint8_t*)0x7fff001fed76 = t810;
    *(uint8_t*)0x7fff001fed75 = t811;
    *(uint8_t*)0x7fff001fed74 = t812;
    *(uint8_t*)0x7fff001fed73 = t813;
    *(uint8_t*)0x7fff001fed72 = t814;
    *(uint8_t*)0x7fff001fed71 = t815;
    *(uint64_t*)0x7fff001fed70 = v12786;

    // 0x1425e399a: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v13071;

    // 0x1425e39d6: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v13149;

    // 0x1425e39ea: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13171;

    // 0x1425e3a2a: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v13251;

    // 0x1425e3a64: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t816;
    *(uint8_t*)0x7fff001fed8e = t817;
    *(uint8_t*)0x7fff001fed8d = t818;
    *(uint8_t*)0x7fff001fed8c = t819;
    *(uint8_t*)0x7fff001fed8b = t820;
    *(uint8_t*)0x7fff001fed8a = t821;
    *(uint8_t*)0x7fff001fed89 = t822;
    *(uint64_t*)0x7fff001fed88 = v13339;

    // 0x1425e3a76: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v13361;

    // 0x1425e3b9a: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v13690;

    // 0x1425e3bb5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v13723;

    // 0x1425e3be8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t823;
    *(uint8_t*)0x7fff001fedae = t824;
    *(uint8_t*)0x7fff001fedad = t825;
    *(uint8_t*)0x7fff001fedac = t826;
    *(uint8_t*)0x7fff001fedab = t827;
    *(uint8_t*)0x7fff001fedaa = t828;
    *(uint8_t*)0x7fff001feda9 = t829;
    *(uint64_t*)0x7fff001feda8 = v13794;

    // 0x1425e3bf5: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v13403;

    // 0x1425e3dbb: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v14337;

    // 0x1425e3e22: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd7b36e0c5c013733;

    // 0x1425e3e94: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v14522;

    // 0x1425e3e9b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14640;

    // 0x1425e3edb: and ecx, 0x719704
    *(bytes<0>*)<sym> = t830;

    // 0x1425e3ee4: cmp rdx, rdi
    *(bytes<0>*)<sym> = t831;

    // 0x1425e3eeb: or r9d, ecx
    *(bytes<0>*)<sym> = t832;

    // 0x1425e3eee: cmp rdi, rsi
    *(bytes<0>*)<sym> = t833;

    // 0x1425e3ef1: adc eax, 0
    *(bytes<0>*)<sym> = t834;

    // 0x1425e3ef4: sub eax, r9d
    *(bytes<0>*)<sym> = t835;

    // 0x1425e3ef7: add eax, 0x38cb82
    *(bytes<0>*)<sym> = t836;

    // 0x1425e3f3b: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v14861;

    // 0x1425e406c: movzx r10d, r10b
    *(bytes<0>*)<sym> = t837;
    *(bytes<0>*)<sym> = t838;

    // 0x1425e40d1: mov qword ptr [r15], r8
    *(uint64_t*)0x7fff001fee40 = v15285;

    // 0x1425e40d4: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t839;
    *(uint8_t*)0x7fff001fee4e = t840;
    *(uint8_t*)0x7fff001fee4d = t841;
    *(uint8_t*)0x7fff001fee4c = t842;
    *(uint8_t*)0x7fff001fee4b = t843;
    *(uint8_t*)0x7fff001fee4a = t844;
    *(uint8_t*)0x7fff001fee49 = t845;
    *(uint64_t*)0x7fff001fee48 = v14901;

    // 0x1425e40d8: mov qword ptr [r15 + 0x30], r9
    *(uint64_t*)0x7fff001fee70 = v15009;

    // 0x1425e40dc: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t846;
    *(uint8_t*)0x7fff001fef2e = t847;
    *(uint8_t*)0x7fff001fef2d = t848;
    *(uint8_t*)0x7fff001fef2c = t849;
    *(uint8_t*)0x7fff001fef2b = t850;
    *(uint8_t*)0x7fff001fef2a = t851;
    *(uint8_t*)0x7fff001fef29 = t852;
    *(uint64_t*)0x7fff001fef28 = v15117;

    // 0x1425e40e3: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t853;
    *(uint8_t*)0x7fff001fef36 = t854;
    *(uint8_t*)0x7fff001fef35 = t855;
    *(uint8_t*)0x7fff001fef34 = t856;
    *(uint8_t*)0x7fff001fef33 = t857;
    *(uint8_t*)0x7fff001fef32 = t858;
    *(uint8_t*)0x7fff001fef31 = t859;
    *(uint64_t*)0x7fff001fef30 = v15259;

    // 0x1425e411b: mov qword ptr [r15 + 0x100], rsi
    *(uint64_t*)0x7fff001fef40 = v15381;

    // 0x1425e418a: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t860;
    *(uint8_t*)0x7fff001fefb6 = t861;
    *(uint8_t*)0x7fff001fefb5 = t862;
    *(uint8_t*)0x7fff001fefb4 = t863;
    *(uint8_t*)0x7fff001fefb3 = t864;
    *(uint8_t*)0x7fff001fefb2 = t865;
    *(uint8_t*)0x7fff001fefb1 = t866;
    *(uint64_t*)0x7fff001fefb0 = v15532;

    // 0x1425e4215: cmp r9, r8
    *(bytes<0>*)<sym> = t867;

    // 0x1425e4218: adc r10d, -1
    *(bytes<0>*)<sym> = t868;

    // 0x1425e4283: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v15834;

    // 0x1425e42a4: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15867;

    // 0x140885078: push rbp
    *(uint8_t*)0x7fff001fee37 = t869;
    *(uint8_t*)0x7fff001fee36 = t870;
    *(uint8_t*)0x7fff001fee35 = t871;
    *(uint8_t*)0x7fff001fee34 = t872;
    *(uint8_t*)0x7fff001fee33 = t873;
    *(uint8_t*)0x7fff001fee32 = t874;
    *(uint8_t*)0x7fff001fee31 = t875;
    *(uint64_t*)0x7fff001fee30 = v16078;

    // 0x140885087: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xa7;
    *(uint8_t*)0x7fff001fed76 = 0x4b;
    *(uint8_t*)0x7fff001fed75 = 0x17;
    *(uint8_t*)0x7fff001fed74 = 0x3b;
    *(uint8_t*)0x7fff001fed73 = 0xf9;
    *(uint8_t*)0x7fff001fed72 = 0x21;
    *(uint8_t*)0x7fff001fed71 = 0x7c;
    *(uint64_t*)0x7fff001fed70 = v16105;

    // 0x140885093: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t876;
    *(uint8_t*)0x7fff001fed96 = t877;
    *(uint8_t*)0x7fff001fed95 = t878;
    *(uint8_t*)0x7fff001fed94 = t879;
    *(uint8_t*)0x7fff001fed93 = t880;
    *(uint8_t*)0x7fff001fed92 = t881;
    *(uint8_t*)0x7fff001fed91 = t882;
    *(uint64_t*)0x7fff001fed90 = v16118;

    // 0x14088509f: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v16131;

    // 0x1408850ab: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v16144;

    // 0x1408850b7: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t883;
    *(uint8_t*)0x7fff001fec8e = t884;
    *(uint8_t*)0x7fff001fec8d = t885;
    *(uint8_t*)0x7fff001fec8c = t886;
    *(uint8_t*)0x7fff001fec8b = t887;
    *(uint8_t*)0x7fff001fec8a = t888;
    *(uint8_t*)0x7fff001fec89 = t889;
    *(uint64_t*)0x7fff001fec88 = v16157;

    // 0x1408850d2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xce73275fb6868bce;

    // 0x14088512d: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x40;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x3d;
    *(uint64_t*)0x7fff001fec70 = v16253;

    // 0x14088513c: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t890;
    *(uint8_t*)0x7fff001fec86 = t891;
    *(uint8_t*)0x7fff001fec85 = t892;
    *(uint8_t*)0x7fff001fec84 = t893;
    *(uint8_t*)0x7fff001fec83 = t894;
    *(uint8_t*)0x7fff001fec82 = t895;
    *(uint8_t*)0x7fff001fec81 = t896;
    *(uint64_t*)0x7fff001fec80 = v16266;

    // 0x14088514b: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t897;
    *(uint8_t*)0x7fff001fed4e = t898;
    *(uint8_t*)0x7fff001fed4d = t899;
    *(uint8_t*)0x7fff001fed4c = t900;
    *(uint8_t*)0x7fff001fed4b = t901;
    *(uint8_t*)0x7fff001fed4a = t902;
    *(uint8_t*)0x7fff001fed49 = t903;
    *(uint64_t*)0x7fff001fed48 = v16279;

    // 0x14088515a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16292;

    // 0x140885169: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v16305;

    // 0x140885175: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t904;
    *(uint8_t*)0x7fff001fec7e = t905;
    *(uint8_t*)0x7fff001fec7d = t906;
    *(uint8_t*)0x7fff001fec7c = t907;
    *(uint8_t*)0x7fff001fec7b = t908;
    *(uint8_t*)0x7fff001fec7a = t909;
    *(uint8_t*)0x7fff001fec79 = t910;
    *(uint64_t*)0x7fff001fec78 = v16318;

    // 0x14088517c: mov qword ptr [rax + r9], rcx
    *(uint8_t*)0x7fff001fed2f = 0x93;
    *(uint8_t*)0x7fff001fed2e = 0xa3;
    *(uint8_t*)0x7fff001fed2d = 0xf8;
    *(uint8_t*)0x7fff001fed2c = 0x3f;
    *(uint8_t*)0x7fff001fed2b = 0xf1;
    *(uint8_t*)0x7fff001fed2a = 0x7d;
    *(uint8_t*)0x7fff001fed29 = 0x4c;
    *(uint64_t*)0x7fff001fed28 = v16249;

    // 0x1408851a3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v16344;

    // 0x1408851bb: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16238;

    // 0x1408851cf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t911;
    *(uint8_t*)0x7fff001fedd6 = t912;
    *(uint8_t*)0x7fff001fedd5 = t913;
    *(uint8_t*)0x7fff001fedd4 = t914;
    *(uint8_t*)0x7fff001fedd3 = t915;
    *(uint8_t*)0x7fff001fedd2 = t916;
    *(uint8_t*)0x7fff001fedd1 = t917;
    *(uint64_t*)0x7fff001fedd0 = v16420;

    // 0x140885245: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x54;
    *(uint8_t*)0x7fff001fedee = 0x3f;
    *(uint8_t*)0x7fff001feded = 0x4a;
    *(uint8_t*)0x7fff001fedec = 0x6d;
    *(uint8_t*)0x7fff001fedeb = 0xe8;
    *(uint8_t*)0x7fff001fedea = 0xb6;
    *(uint8_t*)0x7fff001fede9 = 0x15;
    *(uint64_t*)0x7fff001fede8 = v16360;

    // 0x140885250: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v16068;

    // 0x14088525a: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t918;
    *(uint8_t*)0x7fff001fedfe = t919;
    *(uint8_t*)0x7fff001fedfd = t920;
    *(uint8_t*)0x7fff001fedfc = t921;
    *(uint8_t*)0x7fff001fedfb = t922;
    *(uint8_t*)0x7fff001fedfa = t923;
    *(uint8_t*)0x7fff001fedf9 = t924;
    *(uint64_t*)0x7fff001fedf8 = v16582;

    // 0x140885271: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t925;
    *(uint8_t*)0x7fff001fed9e = t926;
    *(uint8_t*)0x7fff001fed9d = t927;
    *(uint8_t*)0x7fff001fed9c = t928;
    *(uint8_t*)0x7fff001fed9b = t929;
    *(uint8_t*)0x7fff001fed9a = t930;
    *(uint8_t*)0x7fff001fed99 = t931;
    *(uint64_t*)0x7fff001fed98 = v16613;

    // 0x14088528b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v16648;

    // 0x1408852a0: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16498;

    // 0x1408852c9: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v16543;

    // 0x1408852dc: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v16757;

    // 0x140885325: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16844;

    // 0x140885344: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t932;
    *(uint8_t*)0x7fff001fee1e = t933;
    *(uint8_t*)0x7fff001fee1d = t934;
    *(uint8_t*)0x7fff001fee1c = t935;
    *(uint8_t*)0x7fff001fee1b = t936;
    *(uint8_t*)0x7fff001fee1a = t937;
    *(uint8_t*)0x7fff001fee19 = t938;
    *(uint64_t*)0x7fff001fee18 = v16877;

    // 0x140885348: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v16609;

    // 0x140885352: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t939;
    *(uint8_t*)0x7fff001feda6 = t940;
    *(uint8_t*)0x7fff001feda5 = t941;
    *(uint8_t*)0x7fff001feda4 = t942;
    *(uint8_t*)0x7fff001feda3 = t943;
    *(uint8_t*)0x7fff001feda2 = t944;
    *(uint8_t*)0x7fff001feda1 = t945;
    *(uint64_t*)0x7fff001feda0 = v16915;

    // 0x14088535c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16866;

    // 0x140885381: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t946;
    *(uint8_t*)0x7fff001fedae = t947;
    *(uint8_t*)0x7fff001fedad = t948;
    *(uint8_t*)0x7fff001fedac = t949;
    *(uint8_t*)0x7fff001fedab = t950;
    *(uint8_t*)0x7fff001fedaa = t951;
    *(uint8_t*)0x7fff001feda9 = t952;
    *(uint64_t*)0x7fff001feda8 = v16975;

    // 0x1408853c4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffe00007fff;

    // 0x140885434: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v17167;

    // 0x140885447: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6ca0760e24db4618;

    // 0x140885453: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140885463: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17118;

    // 0x140885499: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x78;
    *(uint8_t*)0x7fff001fecb6 = 0x37;
    *(uint8_t*)0x7fff001fecb5 = 0xff;
    *(uint8_t*)0x7fff001fecb4 = 0xd4;
    *(uint8_t*)0x7fff001fecb3 = 0x38;
    *(uint8_t*)0x7fff001fecb2 = 0xa5;
    *(uint8_t*)0x7fff001fecb1 = 0xb;
    *(uint64_t*)0x7fff001fecb0 = v17298;

    // 0x1408854a4: mov byte ptr [rbp - 6], dil
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1408854e8: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x6c;
    *(uint8_t*)0x7fff001fecbe = 0xaa;
    *(uint8_t*)0x7fff001fecbd = 0xe8;
    *(uint8_t*)0x7fff001fecbc = 0x3f;
    *(uint8_t*)0x7fff001fecbb = 0x3;
    *(uint8_t*)0x7fff001fecba = 0x89;
    *(uint8_t*)0x7fff001fecb9 = 0xbb;
    *(uint64_t*)0x7fff001fecb8 = v17391;

    // 0x1408854f2: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140885502: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v17434;

    // 0x140885509: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x140885512: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x140885517: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17470;

    // 0x14088555d: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe7;

    // 0x140885562: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x14088557c: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v17545;

    // 0x140885585: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v17619;

    // 0x140885596: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v17634;

    // 0x1408855ba: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408855c1: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088560b: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140885662: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x354ee;

    // 0x140885668: cmp eax, edi
    *(bytes<0>*)<sym> = 0x4889c;

    // 0x1408856a0: cmp edx, edi
    *(bytes<0>*)<sym> = 0xa;

    // 0x1408856ab: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408856e1: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xfffa9a13;

    // 0x140885716: cmp rdx, rcx
    *(bytes<0>*)<sym> = v18280;

    // 0x140885762: cmp sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088576c: cmp sil, dl
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140885791: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xa2;
    *(uint8_t*)0x7fff001fece2 = 0xc0;
    *(uint8_t*)0x7fff001fece1 = 0xe1;
    *(uint64_t*)0x7fff001fece0 = v18454;

    // 0x1408857c1: cmp bl, r15b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x1408857ca: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408857d6: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x9f;

    // 0x140885812: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140885818: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408858c7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408858d0: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x140885905: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v18830;

    // 0x140885915: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088591e: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x140885973: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088597a: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x140885989: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19139;

    // 0x1408859c7: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0xa2;
    *(uint8_t*)0x7fff001feda2 = 0xc0;
    *(uint8_t*)0x7fff001feda1 = 0xe1;
    *(uint64_t*)0x7fff001feda0 = v19215;

    // 0x1408859e3: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1408859f1: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xa2;
    *(uint8_t*)0x7fff001fecda = 0xc0;
    *(uint8_t*)0x7fff001fecd9 = 0xe1;
    *(uint64_t*)0x7fff001fecd8 = v19282;

    // 0x140885a8b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140885ad8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140885ade: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x140885ae5: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140885b0e: mov dword ptr [r10 + r11], r9d
    *(uint8_t*)0x7fff001fec6b = 0xa2;
    *(uint8_t*)0x7fff001fec6a = 0xc0;
    *(uint8_t*)0x7fff001fec69 = 0xe1;
    *(uint8_t*)0x7fff001fec68 = 0xa0;
    *(uint32_t*)0x7fff001fec68 = 0xa2c0e1a0;

    // 0x140885b2f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140885b3a: mov dword ptr [rbp - 0xd0], r13d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x140885b44: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140885bb7: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140885bf9: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x75;
    *(uint8_t*)0x7fff001fed1e = 0xd7;
    *(uint8_t*)0x7fff001fed1d = 0xc4;
    *(uint8_t*)0x7fff001fed1c = 0xdd;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0x70;
    *(uint8_t*)0x7fff001fed19 = 0x3e;
    *(uint64_t*)0x7fff001fed18 = v19896;

    // 0x140885c73: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0xec;
    *(uint8_t*)0x7fff001fed26 = 0x43;
    *(uint8_t*)0x7fff001fed25 = 0x66;
    *(uint8_t*)0x7fff001fed24 = 0x16;
    *(uint8_t*)0x7fff001fed23 = 0xd1;
    *(uint8_t*)0x7fff001fed22 = 0x40;
    *(uint8_t*)0x7fff001fed21 = 0xa1;
    *(uint64_t*)0x7fff001fed20 = v20020;

    // 0x140885cbd: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v19980;

    // 0x140885d05: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v20201;

    // 0x140885d45: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xdf;
    *(uint8_t*)0x7fff001fed16 = 0xde;
    *(uint8_t*)0x7fff001fed15 = 0xe2;
    *(uint8_t*)0x7fff001fed14 = 0xeb;
    *(uint8_t*)0x7fff001fed13 = 0xdf;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xf9;
    *(uint64_t*)0x7fff001fed10 = v20279;

    // 0x140885d54: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x140885d5e: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x140885d78: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20359;

    // 0x140885d87: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x140885dbe: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20448;

    // 0x140885dfb: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0xa9;
    *(uint8_t*)0x7fff001fecf6 = 0x8a;
    *(uint8_t*)0x7fff001fecf5 = 0xf2;
    *(uint8_t*)0x7fff001fecf4 = 0x88;
    *(uint8_t*)0x7fff001fecf3 = 0x5e;
    *(uint8_t*)0x7fff001fecf2 = 0x35;
    *(uint8_t*)0x7fff001fecf1 = 0x52;
    *(uint64_t*)0x7fff001fecf0 = v20523;

    // 0x140885e0d: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0xcb;
    *(uint8_t*)0x7fff001fecee = 0x84;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0x46;
    *(uint8_t*)0x7fff001feceb = 0x56;
    *(uint8_t*)0x7fff001fecea = 0x59;
    *(uint8_t*)0x7fff001fece9 = 0xce;
    *(uint64_t*)0x7fff001fece8 = v20552;

    // 0x140885e35: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v20577;

    // 0x140885e50: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v20623;

    // 0x140885eb2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x8c;
    *(uint8_t*)0x7fff001fedb6 = 0x8;
    *(uint8_t*)0x7fff001fedb5 = 0xdd;
    *(uint8_t*)0x7fff001fedb4 = 0x3d;
    *(uint8_t*)0x7fff001fedb3 = 0x63;
    *(uint8_t*)0x7fff001fedb2 = 0xd9;
    *(uint8_t*)0x7fff001fedb1 = 0x97;
    *(uint64_t*)0x7fff001fedb0 = v20739;

    // 0x140885ec1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20761;

    // 0x140885f54: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20923;

    // 0x140885f6b: cmp r15, rcx
    *(bytes<0>*)<sym> = t953;

    // 0x140885fb0: cmp r15, rax
    *(bytes<0>*)<sym> = t954;

    // 0x140885ff0: cmp r15, rax
    *(bytes<0>*)<sym> = t955;

    // 0x140885ffb: and eax, esi
    *(bytes<0>*)<sym> = t956;

    // 0x14088602f: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t957;
    *(uint8_t*)0x7fff001fed06 = t958;
    *(uint8_t*)0x7fff001fed05 = t959;
    *(uint8_t*)0x7fff001fed04 = t960;
    *(uint8_t*)0x7fff001fed03 = t961;
    *(uint8_t*)0x7fff001fed02 = t962;
    *(uint8_t*)0x7fff001fed01 = t963;
    *(uint64_t*)0x7fff001fed00 = v21193;

    // 0x140886074: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21175;

    // 0x14088607b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xcc;
    *(uint8_t*)0x7fff001fee06 = 0x50;
    *(uint8_t*)0x7fff001fee05 = 0x5f;
    *(uint8_t*)0x7fff001fee04 = 0x6;
    *(uint8_t*)0x7fff001fee03 = 0x1c;
    *(uint8_t*)0x7fff001fee02 = 0xa7;
    *(uint8_t*)0x7fff001fee01 = 0x63;
    *(uint64_t*)0x7fff001fee00 = v21318;

    // 0x1408860c6: cmp qword ptr [rbp - 0x120], 0
    *(bytes<0>*)<sym> = v20279;

    // 0x1408860e6: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21426;

    // 0x14088625d: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21854;

    // 0x1408862ad: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21672;

    // 0x1408862f4: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = 0xcc;
    *(uint8_t*)0x7fff001fee46 = 0x50;
    *(uint8_t*)0x7fff001fee45 = 0x5f;
    *(uint8_t*)0x7fff001fee44 = 0x6;
    *(uint8_t*)0x7fff001fee43 = 0x1c;
    *(uint8_t*)0x7fff001fee42 = 0xa7;
    *(uint8_t*)0x7fff001fee41 = 0x63;
    *(uint64_t*)0x7fff001fee40 = v22050;

    // 0x1408862f7: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t964;
    *(uint8_t*)0x7fff001fee4e = t965;
    *(uint8_t*)0x7fff001fee4d = t966;
    *(uint8_t*)0x7fff001fee4c = t967;
    *(uint8_t*)0x7fff001fee4b = t968;
    *(uint8_t*)0x7fff001fee4a = t969;
    *(uint8_t*)0x7fff001fee49 = t970;
    *(uint64_t*)0x7fff001fee48 = v21674;

    // 0x1408862fb: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v21966;

    // 0x1408862ff: mov qword ptr [rcx + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v22005;

    // 0x14088630c: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x140886348: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t971;
    *(uint8_t*)0x7fff001fee96 = t972;
    *(uint8_t*)0x7fff001fee95 = t973;
    *(uint8_t*)0x7fff001fee94 = t974;
    *(uint8_t*)0x7fff001fee93 = t975;
    *(uint8_t*)0x7fff001fee92 = t976;
    *(uint8_t*)0x7fff001fee91 = t977;
    *(uint64_t*)0x7fff001fee90 = v22167;

    // 0x140886372: cmp rsi, rcx
    *(bytes<0>*)<sym> = v22186;

    // 0x140886385: cmp rcx, rdx
    *(bytes<0>*)<sym> = v22188;

    // 0x14088646d: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t978;
    *(uint8_t*)0x7fff001fef2e = t979;
    *(uint8_t*)0x7fff001fef2d = t980;
    *(uint8_t*)0x7fff001fef2c = t981;
    *(uint8_t*)0x7fff001fef2b = t982;
    *(uint8_t*)0x7fff001fef2a = t983;
    *(uint8_t*)0x7fff001fef29 = t984;
    *(uint64_t*)0x7fff001fef28 = v22522;

    // 0x140886486: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22559;

    // 0x14088658b: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t985;
    *(uint8_t*)0x7fff001fef36 = t986;
    *(uint8_t*)0x7fff001fef35 = t987;
    *(uint8_t*)0x7fff001fef34 = t988;
    *(uint8_t*)0x7fff001fef33 = t989;
    *(uint8_t*)0x7fff001fef32 = t990;
    *(uint8_t*)0x7fff001fef31 = t991;
    *(uint64_t*)0x7fff001fef30 = v22874;

    // 0x1408865b3: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v22903;

    // 0x140886666: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t992;
    *(uint8_t*)0x7fff001fefb6 = t993;
    *(uint8_t*)0x7fff001fefb5 = t994;
    *(uint8_t*)0x7fff001fefb4 = t995;
    *(uint8_t*)0x7fff001fefb3 = t996;
    *(uint8_t*)0x7fff001fefb2 = t997;
    *(uint8_t*)0x7fff001fefb1 = t998;
    *(uint64_t*)0x7fff001fefb0 = v23152;

    // 0x1408866a9: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14088675d: mov r15d, r8d
    *(bytes<0>*)<sym> = t999;

    // 0x140886760: sub r15d, r10d
    *(bytes<0>*)<sym> = t1000;

    // 0x1408867ae: mov dword ptr [r15 + 0x198], r14d
    *(uint8_t*)0x7fff001fefdb = 0xab;
    *(uint8_t*)0x7fff001fefda = 0x56;
    *(uint8_t*)0x7fff001fefd9 = 0x38;
    *(uint32_t*)0x7fff001fefd8 = 0xab563855;

    // 0x1408867fc: sub r8d, eax
    *(bytes<0>*)<sym> = t1001;

    // 0x14088681c: mov dword ptr [r15 + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = 0xf9;
    *(uint8_t*)0x7fff001fefde = 0xba;
    *(uint8_t*)0x7fff001fefdd = 0x78;
    *(uint8_t*)0x7fff001fefdc = 0x8a;
    *(uint32_t*)0x7fff001fefdc = 0xf9ba788a;

    // 0x14088682d: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa;
    *(uint8_t*)0x7fff001fefe6 = 0x8e;
    *(uint8_t*)0x7fff001fefe5 = 0xd0;
    *(uint8_t*)0x7fff001fefe4 = 0xe0;
    *(uint8_t*)0x7fff001fefe3 = 0x47;
    *(uint8_t*)0x7fff001fefe2 = 0xa1;
    *(uint8_t*)0x7fff001fefe1 = 0x34;
    *(uint64_t*)0x7fff001fefe0 = v23802;

    // 0x14088683e: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x4c;
    *(uint8_t*)0x7fff001fefee = 0x18;
    *(uint8_t*)0x7fff001fefed = 0xc1;
    *(uint8_t*)0x7fff001fefec = 0xd;
    *(uint8_t*)0x7fff001fefeb = 0xd8;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0xad;
    *(uint64_t*)0x7fff001fefe8 = v23815;

    // 0x14088685a: mov qword ptr [r15 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xc7;
    *(uint8_t*)0x7fff001feff6 = 0x1e;
    *(uint8_t*)0x7fff001feff5 = 0x4d;
    *(uint8_t*)0x7fff001feff4 = 0x8a;
    *(uint8_t*)0x7fff001feff3 = 0xd2;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0x70;
    *(uint64_t*)0x7fff001feff0 = v23838;
```
