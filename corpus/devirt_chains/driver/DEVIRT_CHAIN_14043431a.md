# Devirtualized pseudocode — chain driver_14043431a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043431a` |
| seed | `0xcd17abdc3561bce` |
| insns_emulated | `2517` |
| expected_insns | `998` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x14004eb97)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14004eb97` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2268 |
| raw mem_writes | 2035 |
| stmts after lifting | 4303 |
| constant-only writes before fold | 2518 |
| constant-only writes after fold  | 2518 |
| byte-stores coalesced | 217 |
| stmts killed by DCE | 1848 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xfcb605e2eabda128
   rcx = 0x7a124ee1
   rdx = 0x72178e2c9f805a21
   r12 = 0xf3202a349dd49670
   r13 = 0x1faec14119d9347d
   rsp = 0x7fff001fef80
   rip = 0x14004eb97
```

## CSE common sub-expressions

```
    t1 = (v3364 + v3395)
    t2 = (v3366 + v3395)
    t3 = concat(v3701, v3702, v3703, v3704, v4003, v4004, v4005, v4898)
    t4 = (v5037 & v5035)
    t5 = (v5046 >> 0x19)
    t6 = (v5048 & v5035)
    t7 = (v5055 * 0x2fdf7)
    t8 = (v5066 << 0x19)
    t9 = (v5039 * 0x2fdf7)
   t10 = (v5068 + v5075)
   t11 = (v5039 * 0x12ffd97)
   t12 = (v5091 << 0x19)
   t13 = (v5093 + v5079)
   t14 = (v5079 & v5108)
   t15 = (v5100 & v5108)
   t16 = zext<?>(v5124)
   t17 = zext<?>(v5129)
   t18 = zext<?>(v5134)
   t19 = (v5087 >> 0x19)
   t20 = zext<?>(v5150)
   t21 = (v5062 >> 0x19)
   t22 = (v4945 >> 0x32)
   t23 = zext<?>(v5173)
   t24 = zext<?>(v5178)
   t25 = zext<?>(v5187)
   t26 = concat(0x0, (((~(v5259) & ~(v5263)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v5275)
   t28 = (v5276 << 0x32)
   t29 = (v5284 | v5117)
   t30 = (v5300 ^ v5298)
   t31 = (v5302 * v5298)
   t32 = (v5313 >> 0x3c)
   t33 = (v5322 >> 0x20)
   t34 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
   t35 = (v5331 ^ v5309)
   t36 = (v5338 * v5298)
   t37 = (v5351 ^ v5349)
   t38 = (v5353 * v5349)
   t39 = (v5364 >> 0x3c)
   t40 = (v5373 >> 0x20)
   t41 = (v5375 >> (zext<64>(extract<7:0>(v5366)) & 0x3f))
   t42 = (v5382 ^ v5360)
   t43 = (v5389 * v5349)
   t44 = (v5396 ^ v5345)
   t45 = (v5407 ^ v5400)
   t46 = (v5431 ^ v5429)
   t47 = (v5433 * v5429)
   t48 = (v5444 >> 0x3c)
   t49 = (v5453 >> 0x20)
   t50 = (v5455 >> (zext<64>(extract<7:0>(v5446)) & 0x3f))
   t51 = (v5462 ^ v5440)
   t52 = (v5469 * v5429)
   t53 = (v5476 ^ v5345)
   t54 = (v5487 ^ v5480)
   t55 = (v5507 | v5489)
   t56 = concat(extract<63:8>(v5489), ((v5514 == 1) ? 0x1 : 0x0))
   t57 = (v5520 ^ v5518)
   t58 = (v5522 * v5518)
   t59 = (v5533 >> 0x3c)
   t60 = (v5542 >> 0x20)
   t61 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
   t62 = (v5551 ^ v5529)
   t63 = (v5558 * v5518)
   t64 = concat(extract<63:8>(v5489), 0x0)
   t65 = (v5565 ^ v5345)
   t66 = (v5583 ^ v5576)
   t67 = concat(0x0, ((v5597 == 1) ? 0x1 : 0x0))
   t68 = (v5291 ^ v5612)
   t69 = (v5614 * v5612)
   t70 = (v5625 >> 0x3c)
   t71 = (v5634 >> 0x20)
   t72 = (v5636 >> (zext<64>(extract<7:0>(v5627)) & 0x3f))
   t73 = (v5643 ^ v5621)
   t74 = (v5659 * v5612)
   t75 = (v5666 ^ v5345)
   t76 = (v5696 - v5688)
   t77 = (v5708 * v3327)
   t78 = (v5716 ^ v5714)
   t79 = (v5718 * v5714)
   t80 = (v5729 >> 0x3c)
   t81 = (v5738 >> 0x20)
   t82 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
   t83 = (v5754 + v5698)
   t84 = (v5747 ^ v5725)
   t85 = (v5764 * v5714)
   t86 = (v5777 ^ v5775)
   t87 = (v5779 * v5775)
   t88 = (v5790 >> 0x3c)
   t89 = (v5799 >> 0x20)
   t90 = (v5801 >> (zext<64>(extract<7:0>(v5792)) & 0x3f))
   t91 = (v5808 ^ v5786)
   t92 = (v5815 * v5775)
   t93 = (v5771 ^ v5822)
   t94 = (v5833 ^ v5826)
   t95 = (v5844 ^ v5842)
   t96 = (v5846 * v5842)
   t97 = (v5857 >> 0x3c)
   t98 = (v5866 >> 0x20)
   t99 = (v5868 >> (zext<64>(extract<7:0>(v5859)) & 0x3f))
  t100 = (v5875 ^ v5853)
  t101 = (v5882 * v5842)
  t102 = (v5889 ^ v5822)
  t103 = (v5900 ^ v5893)
  t104 = (v5902 | v5835)
  t105 = concat(extract<63:8>(v5893), ((v5929 == 1) ? 0x1 : 0x0))
  t106 = (v5935 ^ v5933)
  t107 = (v5937 * v5933)
  t108 = (v5948 >> 0x3c)
  t109 = (v5957 >> 0x20)
  t110 = (v5959 >> (zext<64>(extract<7:0>(v5950)) & 0x3f))
  t111 = concat(extract<63:8>(v5893), 0x0)
  t112 = (v5966 ^ v5944)
  t113 = (v5980 * v5933)
  t114 = (v5987 ^ v5822)
  t115 = concat(0x0, ((v6013 == 1) ? 0x1 : 0x0))
  t116 = (v5710 ^ v6019)
  t117 = (v6021 * v6019)
  t118 = (v6032 >> 0x3c)
  t119 = (v6041 >> 0x20)
  t120 = (v6043 >> (zext<64>(extract<7:0>(v6034)) & 0x3f))
  t121 = (v6050 ^ v6028)
  t122 = (v6066 * v6019)
  t123 = (v6073 ^ v5822)
  t124 = (v6084 - v5213)
  t125 = (v6126 + v6118)
  t126 = (v6313 - v6306)
  t127 = (v6331 * v3340)
  t128 = (v6333 - v6306)
  t129 = (v6306 + v6327)
  t130 = (v6348 - v6327)
  t131 = (v6315 - v6327)
  t132 = (v6463 - v6465)
  t133 = (v6527 - v6521)
  t134 = (v6629 * v6465)
  t135 = (v6663 * v6661)
  t136 = (v6665 + v6631)
  t137 = (v6657 * v6627)
  t138 = (v6507 + v6465)
  t139 = (v6689 * v6465)
  t140 = (v6465 * v6661)
  t141 = (v6691 + v3340)
  t142 = (v6699 + v6677)
  t143 = (v6695 + v6677)
  t144 = (v6826 | v5489)
  t145 = (v6837 - v6835)
  t146 = (v6828 | v5409)
  t147 = concat(0x7fff001fee, ((v6861 == 0) ? 0x1 : 0x0))
  t148 = concat(0x7fff001fee, (((v6861 == 0) ? 0x1 : 0x0) | 0x1))
  t149 = concat(0x7fff001fee, ((((v6861 == 0) ? 0x1 : 0x0) | 0x1) & 0xbd))
  t150 = zext<?>(v6967)
  t151 = (v6988 * v6981)
  t152 = (v6990 + v6835)
  t153 = (v7019 * v6981)
  t154 = (v7052 * v7050)
  t155 = (v7081 + v3245)
  t156 = (v7083 - v7095)
  t157 = (v7093 - v7095)
  t158 = (v7095 + v7115)
  t159 = (v7178 + v7115)
  t160 = (v7205 - v7013)
  t161 = (v7215 - v7013)
  t162 = (v7203 + v7249)
  t163 = (v7217 - v7249)
  t164 = (v7207 - v7249)
  t165 = (v7439 - v7415)
  t166 = (v7457 + v7449)
  t167 = (v6077 - v7415)
  t168 = (v7497 + v7489)
  t169 = (v8678 + v8670)
  t170 = (v8670 + v7159)
  t171 = (v10438 ^ v10434)
  t172 = (v10440 * v10434)
  t173 = (v10451 >> 0x3c)
  t174 = (v10460 >> 0x20)
  t175 = (v10462 >> (zext<64>(extract<7:0>(v10453)) & 0x3f))
  t176 = (v10469 ^ v10447)
  t177 = (v10494 * v10434)
  t178 = (v10507 ^ v10505)
  t179 = (v10509 * v10505)
  t180 = (v10520 >> 0x3c)
  t181 = (v10529 >> 0x20)
  t182 = (v10531 >> (zext<64>(extract<7:0>(v10522)) & 0x3f))
  t183 = (v10538 ^ v10516)
  t184 = (v10545 * v10505)
  t185 = (v10552 ^ v10501)
  t186 = (v10563 ^ v10556)
  t187 = (v10574 ^ v10572)
  t188 = (v10576 * v10572)
  t189 = (v10587 >> 0x3c)
  t190 = (v10596 >> 0x20)
  t191 = (v10598 >> (zext<64>(extract<7:0>(v10589)) & 0x3f))
  t192 = (v10605 ^ v10583)
  t193 = (v10612 * v10572)
  t194 = (v10619 ^ v10501)
  t195 = (v10632 ^ v10630)
  t196 = (v10636 * v10630)
  t197 = (v10647 >> 0x3c)
  t198 = (v10656 >> 0x20)
  t199 = (v10658 >> (zext<64>(extract<7:0>(v10649)) & 0x3f))
  t200 = (v10672 ^ v10623)
  t201 = (v10674 | v10565)
  t202 = (v10665 ^ v10643)
  t203 = (v10688 * v10630)
  t204 = (v10695 ^ v10501)
  t205 = (v10706 ^ v10699)
  t206 = (v10708 | v10681)
  t207 = concat(0x0, ((v10775 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v10781)
  t209 = (v10804 ^ v10802)
  t210 = (v10806 * v10802)
  t211 = (v10817 >> 0x3c)
  t212 = (v10826 >> 0x20)
  t213 = (v10828 >> (zext<64>(extract<7:0>(v10819)) & 0x3f))
  t214 = (v10835 ^ v10813)
  t215 = (v10842 * v10802)
  t216 = (v10849 ^ v10501)
  t217 = (v10879 - v10871)
  t218 = (v10889 + v10881)
  t219 = (v10891 * v10789)
  t220 = (v10939 + v10871)
  t221 = (v11024 - v10943)
  t222 = (v11310 - v10943)
  t223 = (v11375 + v11325)
  t224 = (v11642 - v11634)
  t225 = (v11758 - v10943)
  t226 = (v11792 + v11784)
  t227 = (v11634 + v8718)
  t228 = (v11856 * v11858)
  t229 = (v11890 * v11858)
  t230 = (v11905 + v11892)
  t231 = (v11898 + v11907)
  t232 = (v11923 + v11915)
  t233 = (v11858 * v11870)
  t234 = (v11892 + v8798)
  t235 = (v11947 + v11907)
  t236 = -(v11972)
  t237 = (v11933 + v11976)
  t238 = (v11937 + v11976)
  t239 = (v11956 + v11976)
  t240 = (v12008 * v12010)
  t241 = (v11992 - v12012)
  t242 = (v12000 - v12012)
  t243 = (v12064 + v12056)
  t244 = (v11972 + v11878)
  t245 = (v12090 - v12074)
  t246 = (v12082 + v12074)
  t247 = (v12522 - v12490)
  t248 = (v12515 * v12524)
  t249 = (v12490 + v12532)
  t250 = (v12544 - v12536)
  t251 = (v12560 - v12536)
  t252 = (v12583 + v12575)
  t253 = (v12609 - v12601)
  t254 = (0x7817a + (v13827 + v13829))
  t255 = concat(extract<63:8>(v13870), 0x1)
  t256 = concat(extract<63:8>(v13870), 0xfd)
  t257 = (v13923 - v13241)
  t258 = (v13952 + v13956)
  t259 = (v14069 * v14088)
  t260 = (v14061 - v14090)
  t261 = (v14055 | v14088)
  t262 = (v14141 | v10306)
  t263 = (v14148 | v13985)
  t264 = (v14169 * v14162)
  t265 = (v14175 + v14171)
  t266 = (v14177 * v8441)
  t267 = concat(extract<63:8>(v14171), 0x1)
  t268 = concat(extract<63:8>(v14185), 0x0)
  t269 = concat(extract<63:8>(v14185), 0x1)
  t270 = (v14301 + v14305)
  t271 = (v14334 - v14090)
  t272 = (v14094 + v13241)
  t273 = (v14368 + v14090)
  t274 = (v14475 * v14162)
  t275 = (v14481 + v14477)
  t276 = (v14624 + v9569)
  t277 = (v14793 * v14795)
  t278 = (v14833 * v14831)
  t279 = (v14839 * v14795)
  t280 = (v14858 + v14850)
  t281 = -(v14868)
  t282 = (v14872 + v14846)
  t283 = (v14888 + v14850)
  t284 = (v14850 + v13261)
  t285 = (v14906 * v14579)
  t286 = (v14890 - v14868)
  t287 = (v14914 - v14910)
  t288 = (v14898 - v14868)
  t289 = (v14936 - v14910)
  t290 = (v14868 + v14817)
  t291 = (v14880 - v14960)
  t292 = (v14968 + v14960)
  t293 = (v15049 + v15041)
  t294 = (v15051 * v14908)
  t295 = (v15065 - v15059)
  t296 = (v15081 + v15073)
  t297 = (v15091 + v15059)
  t298 = (v15107 + v15099)
  t299 = (v15162 * v14908)
  t300 = (v15156 - v15170)
  t301 = (v15184 + v15174)
  t302 = (v15206 + v15198)
  t303 = (v15228 + v15220)
  t304 = (v15242 + v15182)
  t305 = (v15282 + v15274)
  t306 = (v15284 + v13831)
  t307 = (v15334 * v15520)
  t308 = (v15526 >> 0x20)
  t309 = (v15535 >> 0x3c)
  t310 = (v15528 >> (zext<64>(extract<7:0>(v15537)) & 0x3f))
  t311 = (v15544 ^ v15522)
  t312 = (v15551 * v15520)
  t313 = (v15558 ^ v15510)
  t314 = (v15516 * v15599)
  t315 = (v15518 ^ v15510)
  t316 = (v15605 ^ v15601)
  t317 = (v15619 * v15599)
  t318 = (v15625 ^ v15621)
  t319 = (v15645 * v15599)
  t320 = (v15651 ^ v15510)
  t321 = (v15653 ^ v15647)
  t322 = (v15514 * v15599)
  t323 = (v15671 - v15667)
  t324 = (v15681 * v15599)
  t325 = (v15689 - v15683)
  t326 = (v15699 - v15687)
  t327 = zext<?>(v15718)
  t328 = zext<?>(v15723)
  t329 = extract<63:56>(v2048)
  t330 = extract<55:48>(v2048)
  t331 = extract<47:40>(v2048)
  t332 = extract<39:32>(v2048)
  t333 = extract<31:24>(v2048)
  t334 = extract<23:16>(v2048)
  t335 = extract<15:8>(v2048)
  t336 = extract<63:56>(v2050)
  t337 = extract<55:48>(v2050)
  t338 = extract<47:40>(v2050)
  t339 = extract<39:32>(v2050)
  t340 = extract<31:24>(v2050)
  t341 = extract<23:16>(v2050)
  t342 = extract<15:8>(v2050)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2058)
  t351 = extract<55:48>(v2058)
  t352 = extract<47:40>(v2058)
  t353 = extract<39:32>(v2058)
  t354 = extract<31:24>(v2058)
  t355 = extract<23:16>(v2058)
  t356 = extract<15:8>(v2058)
  t357 = extract<63:56>(v2056)
  t358 = extract<55:48>(v2056)
  t359 = extract<47:40>(v2056)
  t360 = extract<39:32>(v2056)
  t361 = extract<31:24>(v2056)
  t362 = extract<23:16>(v2056)
  t363 = extract<15:8>(v2056)
  t364 = extract<63:56>(v2051)
  t365 = extract<55:48>(v2051)
  t366 = extract<47:40>(v2051)
  t367 = extract<39:32>(v2051)
  t368 = extract<31:24>(v2051)
  t369 = extract<23:16>(v2051)
  t370 = extract<15:8>(v2051)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2055)
  t379 = extract<55:48>(v2055)
  t380 = extract<47:40>(v2055)
  t381 = extract<39:32>(v2055)
  t382 = extract<31:24>(v2055)
  t383 = extract<23:16>(v2055)
  t384 = extract<15:8>(v2055)
  t385 = extract<63:56>(v2057)
  t386 = extract<55:48>(v2057)
  t387 = extract<47:40>(v2057)
  t388 = extract<39:32>(v2057)
  t389 = extract<31:24>(v2057)
  t390 = extract<23:16>(v2057)
  t391 = extract<15:8>(v2057)
  t392 = extract<63:56>(v2403)
  t393 = extract<55:48>(v2403)
  t394 = extract<47:40>(v2403)
  t395 = extract<39:32>(v2403)
  t396 = extract<31:24>(v2403)
  t397 = extract<23:16>(v2403)
  t398 = extract<15:8>(v2403)
  t399 = extract<63:56>(v2059)
  t400 = extract<55:48>(v2059)
  t401 = extract<47:40>(v2059)
  t402 = extract<39:32>(v2059)
  t403 = extract<31:24>(v2059)
  t404 = extract<23:16>(v2059)
  t405 = extract<15:8>(v2059)
  t406 = extract<63:56>(v2049)
  t407 = extract<55:48>(v2049)
  t408 = extract<47:40>(v2049)
  t409 = extract<39:32>(v2049)
  t410 = extract<31:24>(v2049)
  t411 = extract<23:16>(v2049)
  t412 = extract<15:8>(v2049)
  t413 = extract<63:56>(v3232)
  t414 = extract<55:48>(v3232)
  t415 = extract<47:40>(v3232)
  t416 = extract<39:32>(v3232)
  t417 = extract<31:24>(v3232)
  t418 = extract<23:16>(v3232)
  t419 = extract<15:8>(v3232)
  t420 = extract<63:56>(v3245)
  t421 = extract<55:48>(v3245)
  t422 = extract<47:40>(v3245)
  t423 = extract<39:32>(v3245)
  t424 = extract<31:24>(v3245)
  t425 = extract<23:16>(v3245)
  t426 = extract<15:8>(v3245)
  t427 = extract<63:56>(v3271)
  t428 = extract<55:48>(v3271)
  t429 = extract<47:40>(v3271)
  t430 = extract<39:32>(v3271)
  t431 = extract<31:24>(v3271)
  t432 = extract<23:16>(v3271)
  t433 = extract<15:8>(v3271)
  t434 = extract<63:56>(v3288)
  t435 = extract<55:48>(v3288)
  t436 = extract<47:40>(v3288)
  t437 = extract<39:32>(v3288)
  t438 = extract<31:24>(v3288)
  t439 = extract<23:16>(v3288)
  t440 = extract<15:8>(v3288)
  t441 = extract<63:56>(v3301)
  t442 = extract<55:48>(v3301)
  t443 = extract<47:40>(v3301)
  t444 = extract<39:32>(v3301)
  t445 = extract<31:24>(v3301)
  t446 = extract<23:16>(v3301)
  t447 = extract<15:8>(v3301)
  t448 = extract<63:56>(v3314)
  t449 = extract<55:48>(v3314)
  t450 = extract<47:40>(v3314)
  t451 = extract<39:32>(v3314)
  t452 = extract<31:24>(v3314)
  t453 = extract<23:16>(v3314)
  t454 = extract<15:8>(v3314)
  t455 = extract<63:56>(v3327)
  t456 = extract<55:48>(v3327)
  t457 = extract<47:40>(v3327)
  t458 = extract<39:32>(v3327)
  t459 = extract<31:24>(v3327)
  t460 = extract<23:16>(v3327)
  t461 = extract<15:8>(v3327)
  t462 = extract<63:56>(v3340)
  t463 = extract<55:48>(v3340)
  t464 = extract<47:40>(v3340)
  t465 = extract<39:32>(v3340)
  t466 = extract<31:24>(v3340)
  t467 = extract<23:16>(v3340)
  t468 = extract<15:8>(v3340)
  t469 = extract<63:56>(v3414)
  t470 = extract<55:48>(v3414)
  t471 = extract<47:40>(v3414)
  t472 = extract<39:32>(v3414)
  t473 = extract<31:24>(v3414)
  t474 = extract<23:16>(v3414)
  t475 = extract<15:8>(v3414)
  t476 = extract<63:56>(v3433)
  t477 = extract<55:48>(v3433)
  t478 = extract<47:40>(v3433)
  t479 = extract<39:32>(v3433)
  t480 = extract<31:24>(v3433)
  t481 = extract<23:16>(v3433)
  t482 = extract<15:8>(v3433)
  t483 = (extract<31:0>(v5055) * 0x12ffd97)
  t484 = (extract<31:0>(v5039) * 0x1fff64c)
  t485 = (v5129 + v5124)
  t486 = (extract<31:0>(v5143) + v5134)
  t487 = (extract<31:0>(v5166) * 0x2fdf7)
  t488 = (v5173 + extract<31:0>(v5159))
  t489 = (v5178 + v5150)
  t490 = (v5075 - v5110)
  t491 = (v5117 - v5110)
  t492 = ((extract<31:0>(v5265) + v5187) + zext<?>(v5269))
  t493 = extract<63:56>(v5409)
  t494 = extract<55:48>(v5409)
  t495 = extract<47:40>(v5409)
  t496 = extract<39:32>(v5409)
  t497 = extract<31:24>(v5409)
  t498 = extract<23:16>(v5409)
  t499 = extract<15:8>(v5409)
  t500 = extract<63:56>(v5489)
  t501 = extract<55:48>(v5489)
  t502 = extract<47:40>(v5489)
  t503 = extract<39:32>(v5489)
  t504 = extract<31:24>(v5489)
  t505 = extract<23:16>(v5489)
  t506 = extract<15:8>(v5489)
  t507 = extract<63:56>(v5592)
  t508 = extract<55:48>(v5592)
  t509 = extract<47:40>(v5592)
  t510 = extract<39:32>(v5592)
  t511 = extract<31:24>(v5592)
  t512 = extract<23:16>(v5592)
  t513 = extract<15:8>(v5592)
  t514 = extract<63:56>(v5670)
  t515 = extract<55:48>(v5670)
  t516 = extract<47:40>(v5670)
  t517 = extract<39:32>(v5670)
  t518 = extract<31:24>(v5670)
  t519 = extract<23:16>(v5670)
  t520 = extract<15:8>(v5670)
  t521 = (v5991 - v5998)
  t522 = extract<63:56>(v6333)
  t523 = extract<55:48>(v6333)
  t524 = extract<47:40>(v6333)
  t525 = extract<39:32>(v6333)
  t526 = extract<31:24>(v6333)
  t527 = extract<23:16>(v6333)
  t528 = extract<15:8>(v6333)
  t529 = extract<63:56>(v6749)
  t530 = extract<55:48>(v6749)
  t531 = extract<47:40>(v6749)
  t532 = extract<39:32>(v6749)
  t533 = extract<31:24>(v6749)
  t534 = extract<23:16>(v6749)
  t535 = extract<15:8>(v6749)
  t536 = extract<63:56>(v6455)
  t537 = extract<55:48>(v6455)
  t538 = extract<47:40>(v6455)
  t539 = extract<39:32>(v6455)
  t540 = extract<31:24>(v6455)
  t541 = extract<23:16>(v6455)
  t542 = extract<15:8>(v6455)
  t543 = extract<63:56>(v6681)
  t544 = extract<55:48>(v6681)
  t545 = extract<47:40>(v6681)
  t546 = extract<39:32>(v6681)
  t547 = extract<31:24>(v6681)
  t548 = extract<23:16>(v6681)
  t549 = extract<15:8>(v6681)
  t550 = extract<63:56>(v6913)
  t551 = extract<55:48>(v6913)
  t552 = extract<47:40>(v6913)
  t553 = extract<39:32>(v6913)
  t554 = extract<31:24>(v6913)
  t555 = extract<23:16>(v6913)
  t556 = extract<15:8>(v6913)
  t557 = ((((v6861 == 0) ? 0x1 : 0x0) | 0x1) & 0xbd)
  t558 = zext<?>(v6966)
  t559 = extract<63:56>(v6994)
  t560 = extract<55:48>(v6994)
  t561 = extract<47:40>(v6994)
  t562 = extract<39:32>(v6994)
  t563 = extract<31:24>(v6994)
  t564 = extract<23:16>(v6994)
  t565 = extract<15:8>(v6994)
  t566 = extract<63:56>(v7031)
  t567 = extract<55:48>(v7031)
  t568 = extract<47:40>(v7031)
  t569 = extract<39:32>(v7031)
  t570 = extract<31:24>(v7031)
  t571 = extract<23:16>(v7031)
  t572 = extract<15:8>(v7031)
  t573 = extract<63:56>(v7062)
  t574 = extract<55:48>(v7062)
  t575 = extract<47:40>(v7062)
  t576 = extract<39:32>(v7062)
  t577 = extract<31:24>(v7062)
  t578 = extract<23:16>(v7062)
  t579 = extract<15:8>(v7062)
  t580 = extract<63:56>(v7159)
  t581 = extract<55:48>(v7159)
  t582 = extract<47:40>(v7159)
  t583 = extract<39:32>(v7159)
  t584 = extract<31:24>(v7159)
  t585 = extract<23:16>(v7159)
  t586 = extract<15:8>(v7159)
  t587 = extract<63:56>(v7182)
  t588 = extract<55:48>(v7182)
  t589 = extract<47:40>(v7182)
  t590 = extract<39:32>(v7182)
  t591 = extract<31:24>(v7182)
  t592 = extract<23:16>(v7182)
  t593 = extract<15:8>(v7182)
  t594 = extract<63:56>(v7307)
  t595 = extract<55:48>(v7307)
  t596 = extract<47:40>(v7307)
  t597 = extract<39:32>(v7307)
  t598 = extract<31:24>(v7307)
  t599 = extract<23:16>(v7307)
  t600 = extract<15:8>(v7307)
  t601 = extract<63:56>(v7807)
  t602 = extract<55:48>(v7807)
  t603 = extract<47:40>(v7807)
  t604 = extract<39:32>(v7807)
  t605 = extract<31:24>(v7807)
  t606 = extract<23:16>(v7807)
  t607 = extract<15:8>(v7807)
  t608 = extract<63:56>(v8680)
  t609 = extract<55:48>(v8680)
  t610 = extract<47:40>(v8680)
  t611 = extract<39:32>(v8680)
  t612 = extract<31:24>(v8680)
  t613 = extract<23:16>(v8680)
  t614 = extract<15:8>(v8680)
  t615 = extract<63:56>(v8699)
  t616 = extract<55:48>(v8699)
  t617 = extract<47:40>(v8699)
  t618 = extract<39:32>(v8699)
  t619 = extract<31:24>(v8699)
  t620 = extract<23:16>(v8699)
  t621 = extract<15:8>(v8699)
  t622 = extract<63:56>(v8731)
  t623 = extract<55:48>(v8731)
  t624 = extract<47:40>(v8731)
  t625 = extract<39:32>(v8731)
  t626 = extract<31:24>(v8731)
  t627 = extract<23:16>(v8731)
  t628 = extract<15:8>(v8731)
  t629 = extract<63:56>(v8744)
  t630 = extract<55:48>(v8744)
  t631 = extract<47:40>(v8744)
  t632 = extract<39:32>(v8744)
  t633 = extract<31:24>(v8744)
  t634 = extract<23:16>(v8744)
  t635 = extract<15:8>(v8744)
  t636 = extract<63:56>(v8770)
  t637 = extract<55:48>(v8770)
  t638 = extract<47:40>(v8770)
  t639 = extract<39:32>(v8770)
  t640 = extract<31:24>(v8770)
  t641 = extract<23:16>(v8770)
  t642 = extract<15:8>(v8770)
  t643 = extract<63:56>(v8783)
  t644 = extract<55:48>(v8783)
  t645 = extract<47:40>(v8783)
  t646 = extract<39:32>(v8783)
  t647 = extract<31:24>(v8783)
  t648 = extract<23:16>(v8783)
  t649 = extract<15:8>(v8783)
  t650 = extract<63:56>(v8798)
  t651 = extract<55:48>(v8798)
  t652 = extract<47:40>(v8798)
  t653 = extract<39:32>(v8798)
  t654 = extract<31:24>(v8798)
  t655 = extract<23:16>(v8798)
  t656 = extract<15:8>(v8798)
  t657 = extract<63:56>(v8811)
  t658 = extract<55:48>(v8811)
  t659 = extract<47:40>(v8811)
  t660 = extract<39:32>(v8811)
  t661 = extract<31:24>(v8811)
  t662 = extract<23:16>(v8811)
  t663 = extract<15:8>(v8811)
  t664 = extract<63:56>(v8876)
  t665 = extract<55:48>(v8876)
  t666 = extract<47:40>(v8876)
  t667 = extract<39:32>(v8876)
  t668 = extract<31:24>(v8876)
  t669 = extract<23:16>(v8876)
  t670 = extract<15:8>(v8876)
  t671 = (extract<31:0>(v10779) & 0x1)
  t672 = extract<63:56>(v10782)
  t673 = extract<55:48>(v10782)
  t674 = extract<47:40>(v10782)
  t675 = extract<39:32>(v10782)
  t676 = extract<31:24>(v10781)
  t677 = extract<23:16>(v10781)
  t678 = extract<15:8>(v10781)
  t679 = extract<63:56>(v10853)
  t680 = extract<55:48>(v10853)
  t681 = extract<47:40>(v10853)
  t682 = extract<39:32>(v10853)
  t683 = extract<31:24>(v10853)
  t684 = extract<23:16>(v10853)
  t685 = extract<15:8>(v10853)
  t686 = extract<63:56>(v11835)
  t687 = extract<55:48>(v11835)
  t688 = extract<47:40>(v11835)
  t689 = extract<39:32>(v11835)
  t690 = extract<31:24>(v11835)
  t691 = extract<23:16>(v11835)
  t692 = extract<15:8>(v11835)
  t693 = extract<63:56>(v12134)
  t694 = extract<55:48>(v12134)
  t695 = extract<47:40>(v12134)
  t696 = extract<39:32>(v12134)
  t697 = extract<31:24>(v12134)
  t698 = extract<23:16>(v12134)
  t699 = extract<15:8>(v12134)
  t700 = extract<63:56>(v12643)
  t701 = extract<55:48>(v12643)
  t702 = extract<47:40>(v12643)
  t703 = extract<39:32>(v12643)
  t704 = extract<31:24>(v12643)
  t705 = extract<23:16>(v12643)
  t706 = extract<15:8>(v12643)
  t707 = extract<63:56>(v13831)
  t708 = extract<55:48>(v13831)
  t709 = extract<47:40>(v13831)
  t710 = extract<39:32>(v13831)
  t711 = extract<31:24>(v13831)
  t712 = extract<23:16>(v13831)
  t713 = extract<15:8>(v13831)
  t714 = extract<63:56>(v13857)
  t715 = extract<55:48>(v13857)
  t716 = extract<47:40>(v13857)
  t717 = extract<39:32>(v13857)
  t718 = extract<31:24>(v13857)
  t719 = extract<23:16>(v13857)
  t720 = extract<15:8>(v13857)
  t721 = extract<63:56>(v13870)
  t722 = extract<55:48>(v13870)
  t723 = extract<47:40>(v13870)
  t724 = extract<39:32>(v13870)
  t725 = extract<31:24>(v13870)
  t726 = extract<23:16>(v13870)
  t727 = extract<15:8>(v13870)
  t728 = extract<63:56>(v13964)
  t729 = extract<55:48>(v13964)
  t730 = extract<47:40>(v13964)
  t731 = extract<39:32>(v13964)
  t732 = extract<31:24>(v13964)
  t733 = extract<23:16>(v13964)
  t734 = extract<15:8>(v13964)
  t735 = extract<63:56>(v14185)
  t736 = extract<55:48>(v14185)
  t737 = extract<47:40>(v14185)
  t738 = extract<39:32>(v14185)
  t739 = extract<31:24>(v14185)
  t740 = extract<23:16>(v14185)
  t741 = extract<15:8>(v14185)
  t742 = extract<63:56>(v14307)
  t743 = extract<55:48>(v14307)
  t744 = extract<47:40>(v14307)
  t745 = extract<39:32>(v14307)
  t746 = extract<31:24>(v14307)
  t747 = extract<23:16>(v14307)
  t748 = extract<15:8>(v14307)
  t749 = extract<63:56>(v14456)
  t750 = extract<55:48>(v14456)
  t751 = extract<47:40>(v14456)
  t752 = extract<39:32>(v14456)
  t753 = extract<31:24>(v14456)
  t754 = extract<23:16>(v14456)
  t755 = extract<15:8>(v14456)
  t756 = extract<63:56>(v14628)
  t757 = extract<55:48>(v14628)
  t758 = extract<47:40>(v14628)
  t759 = extract<39:32>(v14628)
  t760 = extract<31:24>(v14628)
  t761 = extract<23:16>(v14628)
  t762 = extract<15:8>(v14628)
  t763 = extract<63:56>(v15020)
  t764 = extract<55:48>(v15020)
  t765 = extract<47:40>(v15020)
  t766 = extract<39:32>(v15020)
  t767 = extract<31:24>(v15020)
  t768 = extract<23:16>(v15020)
  t769 = extract<15:8>(v15020)
  t770 = extract<63:56>(v15121)
  t771 = extract<55:48>(v15121)
  t772 = extract<47:40>(v15121)
  t773 = extract<39:32>(v15121)
  t774 = extract<31:24>(v15121)
  t775 = extract<23:16>(v15121)
  t776 = extract<15:8>(v15121)
  t777 = extract<63:56>(v15364)
  t778 = extract<55:48>(v15364)
  t779 = extract<47:40>(v15364)
  t780 = extract<39:32>(v15364)
  t781 = extract<31:24>(v15364)
  t782 = extract<23:16>(v15364)
  t783 = extract<15:8>(v15364)
  t784 = extract<63:56>(v15340)
  t785 = extract<55:48>(v15340)
  t786 = extract<47:40>(v15340)
  t787 = extract<39:32>(v15340)
  t788 = extract<31:24>(v15340)
  t789 = extract<23:16>(v15340)
  t790 = extract<15:8>(v15340)
  t791 = extract<63:56>(v15362)
  t792 = extract<55:48>(v15362)
  t793 = extract<47:40>(v15362)
  t794 = extract<39:32>(v15362)
  t795 = extract<31:24>(v15362)
  t796 = extract<23:16>(v15362)
  t797 = extract<15:8>(v15362)
  t798 = extract<63:56>(v15348)
  t799 = extract<55:48>(v15348)
  t800 = extract<47:40>(v15348)
  t801 = extract<39:32>(v15348)
  t802 = extract<31:24>(v15348)
  t803 = extract<23:16>(v15348)
  t804 = extract<15:8>(v15348)
  t805 = extract<63:56>(v15380)
  t806 = extract<55:48>(v15380)
  t807 = extract<47:40>(v15380)
  t808 = extract<39:32>(v15380)
  t809 = extract<31:24>(v15380)
  t810 = extract<23:16>(v15380)
  t811 = extract<15:8>(v15380)
  t812 = extract<63:56>(v15370)
  t813 = extract<55:48>(v15370)
  t814 = extract<47:40>(v15370)
  t815 = extract<39:32>(v15370)
  t816 = extract<31:24>(v15370)
  t817 = extract<23:16>(v15370)
  t818 = extract<15:8>(v15370)
  t819 = extract<63:56>(v15378)
  t820 = extract<55:48>(v15378)
  t821 = extract<47:40>(v15378)
  t822 = extract<39:32>(v15378)
  t823 = extract<31:24>(v15378)
  t824 = extract<23:16>(v15378)
  t825 = extract<15:8>(v15378)
  t826 = extract<63:56>(v15562)
  t827 = extract<55:48>(v15562)
  t828 = extract<47:40>(v15562)
  t829 = extract<39:32>(v15562)
  t830 = extract<31:24>(v15562)
  t831 = extract<23:16>(v15562)
  t832 = extract<15:8>(v15562)
  t833 = -(v15512)
  t834 = extract<63:56>(v15627)
  t835 = extract<55:48>(v15627)
  t836 = extract<47:40>(v15627)
  t837 = extract<39:32>(v15627)
  t838 = extract<31:24>(v15627)
  t839 = extract<23:16>(v15627)
  t840 = extract<15:8>(v15627)
  t841 = (extract<31:0>(v15562) * 0x725ec43e)
  t842 = (v15718 ^ 0x6e38c555)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016b967: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e74dc8: mov rbp, rsp
    rbp = v2770;

    // 0x141e74dd2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e74ddd: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141e74dec: mov r8, rsi
    r8 = v2807;

    // 0x141e74df9: mov rdx, r9
    rdx = v2805;

    // 0x141e74dfc: xor rdx, rax
    rdx = v2811;

    // 0x141e74e03: mov rcx, rdx
    rcx = v2822;

    // 0x141e74e0a: mov rdi, rdx
    rdi = v2822;

    // 0x141e74e14: sub r8, r9
    r8 = v2809;

    // 0x141e74e28: mov rdx, r9
    rdx = v2805;

    // 0x141e74e2b: mov r11, r9
    r11 = v2805;

    // 0x141e74e2e: xor rdx, rax
    rdx = v2870;

    // 0x141e74e35: mov rcx, rdx
    rcx = v2883;

    // 0x141e74e3c: mov r9, rdx
    r9 = v2883;

    // 0x141e74e67: mov r9, r11
    r9 = v2874;

    // 0x141e74e6a: xor r9, rax
    r9 = v2939;

    // 0x141e74e71: mov rcx, r9
    rcx = v2950;

    // 0x141e74e78: mov r10, r9
    r10 = v2950;

    // 0x141e74e9f: or rcx, rdx
    rcx = v2932;

    // 0x141e74eaf: mov r9, r11
    r9 = v2874;

    // 0x141e74eb2: xor r9, rdx
    r9 = v3033;

    // 0x141e74eb9: mov rcx, r9
    rcx = v3044;

    // 0x141e74ec0: mov r10, r9
    r10 = v3044;

    // 0x141e74eca: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141e74ef4: imul r8, rdi
    r8 = v2851;

    // 0x141e74efc: lea rcx, [r8 + r11]
    rcx = v3114;

    // 0x141e74f33: mov r9, r13
    r9 = v3191;

    // 0x141e74f36: sub r9, r11
    r9 = v3193;

    // 0x141e74f4f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e74f58: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x141e74f6a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141e74f76: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141e74f7e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141e74f86: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141e74f95: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141e74fa4: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141e74fb3: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141e74fc2: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141e74fd2: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x141e74fda: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141e7500f: add r10, rcx
    r10 = t1;

    // 0x141e75019: add r8, rcx
    r8 = t2;

    // 0x141e75057: mov r8, r11
    r8 = v3284;

    // 0x141e75072: mov r11, rcx
    r11 = v3494;

    // 0x141e75084: mov r10, r11
    r10 = v3548;

    // 0x141e750ca: mov rcx, rax
    rcx = v3286;

    // 0x141e75114: mov r11, rax
    r11 = v3286;

    // 0x141e75134: imul rsi, rdi
    rsi = v3776;

    // 0x141e75138: mov r8, rdi
    r8 = v3107;

    // 0x141e7514d: sub r11, r10
    r11 = v3821;

    // 0x141e75160: add rsi, r10
    rsi = v3847;

    // 0x141e75167: add rsi, rbx
    rsi = v3855;

    // 0x141e751a8: add r10, r11
    r10 = v3921;

    // 0x141e75217: mov rax, r14
    rax = v3073;

    // 0x141e7522b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3258;

    // 0x141e7522f: mov r14, rdi
    r14 = v4068;

    // 0x141e75239: mov rcx, r14
    rcx = v4079;

    // 0x141e75240: mov r10, r14
    r10 = v4079;

    // 0x141e75268: mov rbx, rdi
    rbx = v4068;

    // 0x141e75272: mov rcx, rbx
    rcx = v4140;

    // 0x141e75279: mov r14, rbx
    r14 = v4140;

    // 0x141e75297: mov r13, rdi
    r13 = v4068;

    // 0x141e752a1: mov rcx, r13
    rcx = v4198;

    // 0x141e752a8: mov r11, r13
    r11 = v4198;

    // 0x141e752d3: mov r15, rdi
    r15 = v4068;

    // 0x141e752dd: mov rcx, r15
    rcx = v4266;

    // 0x141e752e4: mov r13, r15
    r13 = v4266;

    // 0x141e7533d: mov rax, rdi
    rax = v4068;

    // 0x141e75347: mov rcx, rax
    rcx = v4394;

    // 0x141e7534e: mov r13, rax
    r13 = v4394;

    // 0x141e7537a: mov r11, rax
    r11 = v4455;

    // 0x141e7538e: mov r10, qword ptr [rbp - 0x70]
    r10 = v2874;

    // 0x141e75392: xor r10, rax
    r10 = v4475;

    // 0x141e75399: mov rcx, r10
    rcx = v4486;

    // 0x141e753a0: mov r15, r10
    r15 = v4486;

    // 0x141e753c0: mov rax, r15
    rax = v4526;

    // 0x141e753c3: sub rax, rbx
    rax = v4548;

    // 0x141e753d3: imul rsi, r8
    rsi = v4560;

    // 0x141e753e1: mov rdx, rdi
    rdx = v4068;

    // 0x141e753eb: mov rcx, rdi
    rcx = v4583;

    // 0x141e753f2: mov r15, rdi
    r15 = v4583;

    // 0x141e753fc: add rsi, rbx
    rsi = v4568;

    // 0x141e75410: mov r10, rdx
    r10 = v4574;

    // 0x141e7541a: mov rcx, r10
    rcx = v4642;

    // 0x141e75421: mov rdi, r10
    rdi = v4642;

    // 0x141e7544c: mov r15, rdx
    r15 = v4574;

    // 0x141e75456: mov rcx, r15
    rcx = v4709;

    // 0x141e7545d: mov rbx, r15
    rbx = v4709;

    // 0x141e7547b: mov r15, rdx
    r15 = v4574;

    // 0x141e7547e: mov r11, rdx
    r11 = v4574;

    // 0x141e75488: mov rcx, r15
    rcx = v4769;

    // 0x141e7548f: mov r13, r15
    r13 = v4769;

    // 0x141e754c0: mov r8, qword ptr [rbp - 0x38]
    r8 = v3073;

    // 0x141e754c7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3178;

    // 0x141e754db: mov r15, rsi
    r15 = v4612;

    // 0x141e754f8: mov r14, rdx
    r14 = v4901;

    // 0x141e75505: mov r10, r11
    r10 = v4760;

    // 0x141e7550f: mov rcx, r10
    rcx = v4916;

    // 0x141e75516: mov rdx, r10
    rdx = v4916;

    // 0x141e75520: mov rax, qword ptr [r9 + rax]
    rax = t3;

    // 0x141e75527: mov r12, r14
    r12 = v4947;

    // 0x141e7553f: mov rcx, rdx
    rcx = v4978;

    // 0x141e75545: sub rcx, r13
    rcx = v4998;

    // 0x141e7555e: mov r10, rax
    r10 = v4945;

    // 0x141e75561: and r10, rcx
    r10 = t4;

    // 0x141e75564: mov rbx, rax
    rbx = v4945;

    // 0x141e75567: shr rbx, 0x19
    rbx = t5;

    // 0x141e7556b: and rbx, rcx
    rbx = t6;

    // 0x141e7556e: imul rdx, rbx, 0x2fdf7
    rdx = t7;

    // 0x141e75575: mov rdi, rdx
    rdi = v5062;

    // 0x141e75578: shl rdi, 0x19
    rdi = t8;

    // 0x141e7557c: imul rsi, r10, 0x2fdf7
    rsi = t9;

    // 0x141e75583: add rdi, rsi
    rdi = t10;

    // 0x141e75586: imul r9, r10, 0x12ffd97
    r9 = t11;

    // 0x141e7558d: mov rcx, r9
    rcx = v5087;

    // 0x141e75590: shl rcx, 0x19
    rcx = t12;

    // 0x141e75594: add rcx, rdi
    rcx = t13;

    // 0x141e755a1: and rdi, r14
    rdi = t14;

    // 0x141e755a4: and rcx, r14
    rcx = t15;

    // 0x141e755a7: imul ebx, ebx, 0x12ffd97
    rbx = t16;

    // 0x141e755ad: imul r10d, r10d, 0x1fff64c
    r10 = t17;

    // 0x141e755b4: add r10d, ebx
    r10 = t18;

    // 0x141e755b7: shr r9, 0x19
    r9 = t19;

    // 0x141e755bb: add r9d, r10d
    r9 = t20;

    // 0x141e755be: shr rdx, 0x19
    rdx = t21;

    // 0x141e755c2: shr rax, 0x32
    rax = t22;

    // 0x141e755c6: imul eax, eax, 0x2fdf7
    rax = t23;

    // 0x141e755cc: add eax, edx
    rax = t24;

    // 0x141e755ce: add eax, r9d
    rax = t25;

    // 0x141e755d5: mov r14, qword ptr [rbp - 0x10]
    r14 = v3483;

    // 0x141e755df: lea r12, [r15 + r13]
    r12 = v4867;

    // 0x141e755e3: mov r13, r15
    r13 = v4867;

    // 0x141e755e6: add r12, r11
    r12 = v5211;

    // 0x141e75606: seta dl
    rdx = t26;

    // 0x141e7560c: adc edx, eax
    rdx = t27;

    // 0x141e7560e: shl rdx, 0x32
    rdx = t28;

    // 0x141e75612: or rdx, rcx
    rdx = t29;

    // 0x141e7561f: mov rdi, rdx
    rdi = v5291;

    // 0x141e75622: xor rdi, rsi
    rdi = t30;

    // 0x141e75625: imul rdi, rsi
    rdi = t31;

    // 0x141e75629: mov rcx, rdi
    rcx = v5309;

    // 0x141e7562c: shr rcx, 0x3c
    rcx = t32;

    // 0x141e75630: mov rax, rdi
    rax = v5309;

    // 0x141e75633: shr rax, 0x20
    rax = t33;

    // 0x141e75637: shr rax, cl
    rax = t34;

    // 0x141e7563a: xor rax, rdi
    rax = t35;

    // 0x141e7563d: imul rax, rsi
    rax = t36;

    // 0x141e7564b: mov rdi, rdx
    rdi = v5291;

    // 0x141e7564e: xor rdi, rsi
    rdi = t37;

    // 0x141e75651: imul rdi, rsi
    rdi = t38;

    // 0x141e75655: mov rcx, rdi
    rcx = v5360;

    // 0x141e75658: shr rcx, 0x3c
    rcx = t39;

    // 0x141e7565c: mov r10, rdi
    r10 = v5360;

    // 0x141e7565f: shr r10, 0x20
    r10 = t40;

    // 0x141e75663: shr r10, cl
    r10 = t41;

    // 0x141e75666: xor r10, rdi
    r10 = t42;

    // 0x141e75669: imul r10, rsi
    r10 = t43;

    // 0x141e7566d: xor r10, rax
    r10 = t44;

    // 0x141e7567a: xor rcx, r10
    rcx = t45;

    // 0x141e7567d: mov r8, rcx
    r8 = v5409;

    // 0x141e75691: mov rdi, rdx
    rdi = v5291;

    // 0x141e75694: xor rdi, rsi
    rdi = t46;

    // 0x141e75697: imul rdi, rsi
    rdi = t47;

    // 0x141e7569b: mov rcx, rdi
    rcx = v5440;

    // 0x141e7569e: shr rcx, 0x3c
    rcx = t48;

    // 0x141e756a2: mov r10, rdi
    r10 = v5440;

    // 0x141e756a5: shr r10, 0x20
    r10 = t49;

    // 0x141e756a9: shr r10, cl
    r10 = t50;

    // 0x141e756ac: xor r10, rdi
    r10 = t51;

    // 0x141e756af: imul r10, rsi
    r10 = t52;

    // 0x141e756b3: xor r10, rax
    r10 = t53;

    // 0x141e756c0: xor rsi, r10
    rsi = t54;

    // 0x141e756ca: mov rcx, r8
    rcx = v5416;

    // 0x141e756cd: or rcx, rsi
    rcx = t55;

    // 0x141e756d0: sete sil
    rsi = t56;

    // 0x141e756de: mov r10, rdx
    r10 = v5291;

    // 0x141e756e1: xor r10, rdi
    r10 = t57;

    // 0x141e756e4: imul r10, rdi
    r10 = t58;

    // 0x141e756e8: mov rcx, r10
    rcx = v5529;

    // 0x141e756eb: shr rcx, 0x3c
    rcx = t59;

    // 0x141e756ef: mov rbx, r10
    rbx = v5529;

    // 0x141e756f2: shr rbx, 0x20
    rbx = t60;

    // 0x141e756f6: shr rbx, cl
    rbx = t61;

    // 0x141e756f9: xor rbx, r10
    rbx = t62;

    // 0x141e756fc: imul rbx, rdi
    rbx = t63;

    // 0x141e75700: and sil, r14b
    rsi = t64;

    // 0x141e75703: xor rbx, rax
    rbx = t65;

    // 0x141e75713: xor rdi, rbx
    rdi = t66;

    // 0x141e7571d: sete r15b
    r15 = t67;

    // 0x141e7572b: xor rdx, rdi
    rdx = t68;

    // 0x141e7572e: imul rdx, rdi
    rdx = t69;

    // 0x141e75732: mov rcx, rdx
    rcx = v5621;

    // 0x141e75735: shr rcx, 0x3c
    rcx = t70;

    // 0x141e75739: mov r10, rdx
    r10 = v5621;

    // 0x141e7573c: shr r10, 0x20
    r10 = t71;

    // 0x141e75740: shr r10, cl
    r10 = t72;

    // 0x141e7574a: xor r10, rdx
    r10 = t73;

    // 0x141e7574d: imul r10, rdi
    r10 = t74;

    // 0x141e75751: xor r10, rax
    r10 = t75;

    // 0x141e7575b: add r12, r9
    r12 = v5215;

    // 0x141e7575e: mov rax, r10
    rax = v5670;

    // 0x141e75761: sub rax, r12
    rax = t76;

    // 0x141e75772: imul rsi, qword ptr [rbp - 0x88]
    rsi = t77;

    // 0x141e75784: mov rdx, rsi
    rdx = v5710;

    // 0x141e75787: xor rdx, rbx
    rdx = t78;

    // 0x141e7578a: imul rdx, rbx
    rdx = t79;

    // 0x141e7578e: mov rcx, rdx
    rcx = v5725;

    // 0x141e75791: shr rcx, 0x3c
    rcx = t80;

    // 0x141e75795: mov rdi, rdx
    rdi = v5725;

    // 0x141e75798: shr rdi, 0x20
    rdi = t81;

    // 0x141e7579c: shr rdi, cl
    rdi = t82;

    // 0x141e757a9: add r8, rax
    r8 = t83;

    // 0x141e757ac: xor rdi, rdx
    rdi = t84;

    // 0x141e757af: imul rdi, rbx
    rdi = t85;

    // 0x141e757bd: mov r10, rsi
    r10 = v5710;

    // 0x141e757c0: xor r10, rdx
    r10 = t86;

    // 0x141e757c3: imul r10, rdx
    r10 = t87;

    // 0x141e757c7: mov rcx, r10
    rcx = v5786;

    // 0x141e757ca: shr rcx, 0x3c
    rcx = t88;

    // 0x141e757ce: mov rax, r10
    rax = v5786;

    // 0x141e757d1: shr rax, 0x20
    rax = t89;

    // 0x141e757d5: shr rax, cl
    rax = t90;

    // 0x141e757d8: xor rax, r10
    rax = t91;

    // 0x141e757db: imul rax, rdx
    rax = t92;

    // 0x141e757df: xor rdi, rax
    rdi = t93;

    // 0x141e757ec: xor rdx, rdi
    rdx = t94;

    // 0x141e757f9: mov r10, rsi
    r10 = v5710;

    // 0x141e757fc: xor r10, rdi
    r10 = t95;

    // 0x141e757ff: imul r10, rdi
    r10 = t96;

    // 0x141e75803: mov rcx, r10
    rcx = v5853;

    // 0x141e75806: shr rcx, 0x3c
    rcx = t97;

    // 0x141e7580a: mov rbx, r10
    rbx = v5853;

    // 0x141e7580d: shr rbx, 0x20
    rbx = t98;

    // 0x141e75811: shr rbx, cl
    rbx = t99;

    // 0x141e75814: xor rbx, r10
    rbx = t100;

    // 0x141e75817: imul rbx, rdi
    rbx = t101;

    // 0x141e7581b: xor rbx, rax
    rbx = t102;

    // 0x141e75828: xor rcx, rbx
    rcx = t103;

    // 0x141e75836: or rcx, rdx
    rcx = t104;

    // 0x141e75839: sete bl
    rbx = t105;

    // 0x141e75846: mov r10, rsi
    r10 = v5710;

    // 0x141e75849: xor r10, rdx
    r10 = t106;

    // 0x141e7584c: imul r10, rdx
    r10 = t107;

    // 0x141e75850: mov rcx, r10
    rcx = v5944;

    // 0x141e75853: shr rcx, 0x3c
    rcx = t108;

    // 0x141e75857: mov rdi, r10
    rdi = v5944;

    // 0x141e7585a: shr rdi, 0x20
    rdi = t109;

    // 0x141e7585e: shr rdi, cl
    rdi = t110;

    // 0x141e75861: and bl, byte ptr [rbp - 0x10]
    rbx = t111;

    // 0x141e75864: xor rdi, r10
    rdi = t112;

    // 0x141e75867: imul rdi, rdx
    rdi = t113;

    // 0x141e7586b: xor rdi, rax
    rdi = t114;

    // 0x141e7587d: sete dl
    rdx = t115;

    // 0x141e75880: mov rdi, rdx
    rdi = v6015;

    // 0x141e7588d: xor rsi, rdx
    rsi = t116;

    // 0x141e75890: imul rsi, rdx
    rsi = t117;

    // 0x141e75894: mov rcx, rsi
    rcx = v6028;

    // 0x141e75897: shr rcx, 0x3c
    rcx = t118;

    // 0x141e7589b: mov r14, rsi
    r14 = v6028;

    // 0x141e7589e: shr r14, 0x20
    r14 = t119;

    // 0x141e758a2: shr r14, cl
    r14 = t120;

    // 0x141e758aa: xor r14, rsi
    r14 = t121;

    // 0x141e758ad: imul r14, rdx
    r14 = t122;

    // 0x141e758b1: xor r14, rax
    r14 = t123;

    // 0x141e758b4: mov rax, r14
    rax = v6077;

    // 0x141e758b7: sub rax, r13
    rax = t124;

    // 0x141e758ba: sub rax, qword ptr [rbp - 0x28]
    rax = v6086;

    // 0x141e758be: sub rax, r11
    rax = v6094;

    // 0x141e758c1: sub rax, r9
    rax = v6102;

    // 0x141e758c4: sub rax, r8
    rax = v6110;

    // 0x141e758d1: add rcx, rax
    rcx = t125;

    // 0x141e758d4: mov r13, r12
    r13 = v5688;

    // 0x141e758de: add r13, r8
    r13 = v6138;

    // 0x141e758e5: mov r12, rdi
    r12 = v6059;

    // 0x141e758f5: add r13, rcx
    r13 = v6162;

    // 0x141e758fc: mov r13, qword ptr [rbp - 0x70]
    r13 = v2874;

    // 0x141e75909: mov rcx, r13
    rcx = v6189;

    // 0x141e7591a: mov rsi, rcx
    rsi = v6226;

    // 0x141e75921: or rax, rsi
    rax = v6193;

    // 0x141e75924: mov rsi, r13
    rsi = v6189;

    // 0x141e7594f: or rcx, r8
    rcx = v6292;

    // 0x141e75952: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3232;

    // 0x141e75956: sub rdi, rcx
    rdi = t126;

    // 0x141e75959: mov rsi, rdi
    rsi = v6315;

    // 0x141e7595c: mov rax, qword ptr [rbp - 0x68]
    rax = v3107;

    // 0x141e75960: imul rsi, rax
    rsi = v6323;

    // 0x141e7596e: imul r8, qword ptr [rbp - 0x40]
    r8 = t127;

    // 0x141e7597a: sub r8, rcx
    r8 = t128;

    // 0x141e7597d: add rcx, rsi
    rcx = t129;

    // 0x141e75980: sub r8, rsi
    r8 = t130;

    // 0x141e75983: sub rdi, rsi
    rdi = t131;

    // 0x141e75986: mov r9, qword ptr [rbp - 0x20]
    r9 = v4847;

    // 0x141e7598e: add rcx, r8
    rcx = v6356;

    // 0x141e75991: sub rdi, r8
    rdi = v6372;

    // 0x141e75994: mov rbx, r15
    rbx = v5652;

    // 0x141e75997: or rbx, qword ptr [rbp - 0x18]
    rbx = v5233;

    // 0x141e7599b: mov rsi, rbx
    rsi = v6404;

    // 0x141e7599e: or rsi, r12
    rsi = v6158;

    // 0x141e759a5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4947;

    // 0x141e759a9: or rsi, rdx
    rsi = v6431;

    // 0x141e759b7: add rdi, rcx
    rdi = v6386;

    // 0x141e759ba: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3245;

    // 0x141e759be: mov r15, qword ptr [rbp - 0x48]
    r15 = v3271;

    // 0x141e759c2: sub rsi, r15
    rsi = t132;

    // 0x141e759c5: mov r8, r9
    r8 = v6380;

    // 0x141e759c8: or r8, rax
    r8 = v6325;

    // 0x141e759cb: or r8, rdx
    r8 = v6477;

    // 0x141e759ce: mov r9, r8
    r9 = v6484;

    // 0x141e759d1: or r9, r12
    r9 = v6491;

    // 0x141e759d4: or r9, rbx
    r9 = v6493;

    // 0x141e759d7: imul r9, rsi
    r9 = v6467;

    // 0x141e759db: mov rax, qword ptr [rbp - 0x30]
    rax = v3258;

    // 0x141e759df: sub rax, r13
    rax = v6511;

    // 0x141e759e2: imul r8, rax
    r8 = v6513;

    // 0x141e759e6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3288;

    // 0x141e759ed: sub rcx, r13
    rcx = v6525;

    // 0x141e759f0: sub rcx, r8
    rcx = t133;

    // 0x141e759f6: lea rsi, [r8 + r13]
    rsi = v6521;

    // 0x141e759fe: add rsi, rcx
    rsi = v6551;

    // 0x141e75a01: sub rax, rcx
    rax = v6543;

    // 0x141e75a08: add rax, rsi
    rax = v6557;

    // 0x141e75a0f: mov rax, qword ptr [rbp - 0x38]
    rax = v3073;

    // 0x141e75a23: mov rax, qword ptr [rbp - 0x50]
    rax = v3148;

    // 0x141e75a27: or rax, rsi
    rax = v6618;

    // 0x141e75a38: imul rcx, r15
    rcx = t134;

    // 0x141e75a3c: or rax, rdx
    rax = v6620;

    // 0x141e75a3f: mov rsi, rax
    rsi = v6635;

    // 0x141e75a42: mov rdx, rax
    rdx = v6635;

    // 0x141e75a49: imul rsi, r15
    rsi = v6465;

    // 0x141e75a57: mov rax, rsi
    rax = v6657;

    // 0x141e75a5a: imul rax, r8
    rax = t135;

    // 0x141e75a5e: add rax, rcx
    rax = t136;

    // 0x141e75a61: imul rsi, r11
    rsi = t137;

    // 0x141e75a65: add r9, r15
    r9 = t138;

    // 0x141e75a6c: imul rcx, r15
    rcx = t139;

    // 0x141e75a70: imul r15, r8
    r15 = t140;

    // 0x141e75a74: add rcx, qword ptr [rbp - 0x40]
    rcx = t141;

    // 0x141e75a78: add rcx, rsi
    rcx = t142;

    // 0x141e75a7b: add r15, rsi
    r15 = t143;

    // 0x141e75a82: add rax, rcx
    rax = v6669;

    // 0x141e75a85: mov rsi, r15
    rsi = v6715;

    // 0x141e75a88: sub rsi, rcx
    rsi = v6735;

    // 0x141e75a8f: add rsi, rax
    rsi = v6727;

    // 0x141e75a96: mov rax, qword ptr [rbp - 0xf0]
    rax = v3284;

    // 0x141e75ab0: add r8, rax
    r8 = v6768;

    // 0x141e75ab3: mov rsi, rdx
    rsi = v6644;

    // 0x141e75ab6: or rsi, r12
    rsi = v6788;

    // 0x141e75ab9: mov r15, r12
    r15 = v6158;

    // 0x141e75abc: or rsi, rbx
    rsi = v6790;

    // 0x141e75ac9: imul rax, rsi
    rax = v6806;

    // 0x141e75ade: mov rax, qword ptr [rbp - 0xb8]
    rax = v5592;

    // 0x141e75ae5: or rax, qword ptr [rbp - 0xc0]
    rax = t144;

    // 0x141e75aec: mov r11, qword ptr [rbp - 0x80]
    r11 = v3232;

    // 0x141e75af0: mov r13, qword ptr [rbp - 0x108]
    r13 = v3301;

    // 0x141e75af7: sub r13, r11
    r13 = t145;

    // 0x141e75b00: or rax, qword ptr [rbp - 0xc8]
    rax = t146;

    // 0x141e75b07: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x141e75b0b: mov r12, qword ptr [rbp - 0x10]
    r12 = v6170;

    // 0x141e75b1a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6577;

    // 0x141e75b22: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6749;

    // 0x141e75b3b: mov r8, rax
    r8 = v6863;

    // 0x141e75b3e: setne al
    rax = t147;

    // 0x141e75b41: or al, dl
    rax = t148;

    // 0x141e75b43: and al, r10b
    rax = t149;

    // 0x141e75b46: movzx eax, al
    rax = t150;

    // 0x141e75b50: or eax, r15d
    rax = t150;

    // 0x141e75b53: mov rcx, r13
    rcx = v6839;

    // 0x141e75b56: imul rcx, rax
    rcx = t151;

    // 0x141e75b5a: add rcx, r11
    rcx = t152;

    // 0x141e75b64: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3314;

    // 0x141e75b6b: mov rcx, rdx
    rcx = v7013;

    // 0x141e75b6e: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3683;

    // 0x141e75b75: sub rcx, rdi
    rcx = v7015;

    // 0x141e75b78: imul rcx, rax
    rcx = t153;

    // 0x141e75b7c: add rcx, rdi
    rcx = v7027;

    // 0x141e75b86: mov rax, qword ptr [rbp - 0x88]
    rax = v3327;

    // 0x141e75b97: imul rcx, rax
    rcx = t154;

    // 0x141e75ba0: add rcx, rax
    rcx = v7050;

    // 0x141e75baa: mov rax, qword ptr [rbp - 0x110]
    rax = v3395;

    // 0x141e75bb1: add rax, qword ptr [rbp - 0x78]
    rax = t155;

    // 0x141e75bb5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6635;

    // 0x141e75bb9: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3414;

    // 0x141e75bc0: imul rcx, rdi
    rcx = v7093;

    // 0x141e75bc4: sub rax, rcx
    rax = t156;

    // 0x141e75bcb: mov r9, rax
    r9 = v7107;

    // 0x141e75bdf: sub rdi, rcx
    rdi = t157;

    // 0x141e75be2: sub rdi, r9
    rdi = v7123;

    // 0x141e75be5: add rcx, rax
    rcx = t158;

    // 0x141e75be8: add rcx, r9
    rcx = v7139;

    // 0x141e75bef: add rcx, rdi
    rcx = v7147;

    // 0x141e75bf9: imul rsi, qword ptr [rbp - 0x138]
    rsi = v3433;

    // 0x141e75c01: add rsi, rax
    rsi = t159;

    // 0x141e75c0b: mov r9, r8
    r9 = v6948;

    // 0x141e75c0e: mov rsi, rdx
    rsi = v7013;

    // 0x141e75c11: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3340;

    // 0x141e75c15: sub rdi, rdx
    rdi = t160;

    // 0x141e75c18: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6333;

    // 0x141e75c1f: sub r8, rdx
    r8 = t161;

    // 0x141e75c2c: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4455;

    // 0x141e75c41: add rax, rcx
    rax = v7233;

    // 0x141e75c44: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3107;

    // 0x141e75c48: imul rax, rdx
    rax = v7235;

    // 0x141e75c4c: imul rdx, rdi
    rdx = v7207;

    // 0x141e75c50: add rsi, rdx
    rsi = t162;

    // 0x141e75c53: sub r8, rdx
    r8 = t163;

    // 0x141e75c56: sub rdi, rdx
    rdi = t164;

    // 0x141e75c59: mov rdx, rdi
    rdx = v7269;

    // 0x141e75c5c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4847;

    // 0x141e75c60: mov rdi, r8
    rdi = v7261;

    // 0x141e75c67: add rsi, rdi
    rsi = v7253;

    // 0x141e75c6a: sub rdx, rdi
    rdx = v7277;

    // 0x141e75c75: add rdx, rsi
    rdx = v7287;

    // 0x141e75c8d: mov r11, qword ptr [rbp - 0x128]
    r11 = v3286;

    // 0x141e75c94: mov rsi, r11
    rsi = v7335;

    // 0x141e75c97: mov r9, qword ptr [rbp - 0x90]
    r9 = v2792;

    // 0x141e75ca4: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4526;

    // 0x141e75cbf: add rdx, rdi
    rdx = v7357;

    // 0x141e75cc2: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4978;

    // 0x141e75cd9: mov r13, qword ptr [rbp - 0x58]
    r13 = v4947;

    // 0x141e75ce1: add rsi, rdx
    rsi = v7381;

    // 0x141e75cf1: mov r15, qword ptr [rbp - 0x18]
    r15 = v5233;

    // 0x141e75cf9: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5670;

    // 0x141e75d00: sub r8, rsi
    r8 = t165;

    // 0x141e75d03: sub r8, rdx
    r8 = v7441;

    // 0x141e75d10: add rdi, r8
    rdi = t166;

    // 0x141e75d13: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5652;

    // 0x141e75d1e: sub r14, rsi
    r14 = t167;

    // 0x141e75d21: sub r14, rdx
    r14 = v7473;

    // 0x141e75d24: sub r14, rdi
    r14 = v7481;

    // 0x141e75d31: add r8, r14
    r8 = t168;

    // 0x141e75d37: add rsi, rdx
    rsi = v7507;

    // 0x141e75d3a: add rsi, rdi
    rsi = v7515;

    // 0x141e75d4a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6797;

    // 0x141e75d55: add rdx, r8
    rdx = v7533;

    // 0x141e75d58: mov r14, qword ptr [rbp - 0x60]
    r14 = v2673;

    // 0x141e75d63: mov rsi, r9
    rsi = v7339;

    // 0x141e75da0: sub rcx, rsi
    rcx = v7605;

    // 0x141e75dbb: sub rcx, rdi
    rcx = v7627;

    // 0x141e75dcf: sub rcx, r8
    rcx = v7657;

    // 0x141e75de3: sub rcx, r9
    rcx = v7679;

    // 0x141e75df7: add rdx, r11
    rdx = v7335;

    // 0x141e75dfd: add rdx, rsi
    rdx = v7731;

    // 0x141e75e00: add rdx, rdi
    rdx = v7739;

    // 0x141e75e03: add rdx, r8
    rdx = v7747;

    // 0x141e75e06: add rdx, r9
    rdx = v7755;

    // 0x141e75e09: add rdx, r10
    rdx = v7763;

    // 0x141e75e1d: mov r12, r14
    r12 = v7555;

    // 0x141e75e27: pop rbp
    rbp = v2057;

    // 0x140cffa2c: mov rbp, rsp
    rbp = v7812;

    // 0x140cffa36: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6822;

    // 0x140cffa3e: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7547;

    // 0x140cffa80: mov r8, rdx
    r8 = v7889;

    // 0x140cffaa4: imul rdx, r8
    rdx = v7923;

    // 0x140cffadb: mov r10, rcx
    r10 = v7834;

    // 0x140cffade: mov r9, rcx
    r9 = v7834;

    // 0x140cffaf1: mov r8, rcx
    r8 = v8018;

    // 0x140cffaf8: or rsi, r8
    rsi = v7983;

    // 0x140cffafb: mov r8, r9
    r8 = v7992;

    // 0x140cffb28: or rsi, rax
    rsi = v8091;

    // 0x140cffb35: mov r14, r9
    r14 = v7992;

    // 0x140cffb38: xor r9, r8
    r9 = v8105;

    // 0x140cffb3f: mov rcx, r9
    rcx = v8116;

    // 0x140cffb46: mov rax, r9
    rax = v8116;

    // 0x140cffb5d: mov r11, r14
    r11 = v8107;

    // 0x140cffb60: xor r11, r9
    r11 = v8152;

    // 0x140cffb67: mov rcx, r11
    rcx = v8163;

    // 0x140cffb6e: mov r15, r11
    r15 = v8163;

    // 0x140cffba1: mov r9, r14
    r9 = v8107;

    // 0x140cffba8: xor r9, rax
    r9 = v8227;

    // 0x140cffbaf: mov rcx, r9
    rcx = v8249;

    // 0x140cffbb6: mov r11, r9
    r11 = v8249;

    // 0x140cffbe1: or rcx, r8
    rcx = v8216;

    // 0x140cffbf1: mov r9, r14
    r9 = v8107;

    // 0x140cffbf4: xor r9, r8
    r9 = v8336;

    // 0x140cffbfb: mov rcx, r9
    rcx = v8347;

    // 0x140cffc02: mov r11, r9
    r11 = v8347;

    // 0x140cffc3b: mov r9, rax
    r9 = v8419;

    // 0x140cffc4e: mov r11, qword ptr [r12 + 0xa8]
    r11 = v6780;

    // 0x140cffc56: mov r8, rcx
    r8 = v8433;

    // 0x140cffc5f: imul r9, r13
    r9 = v8423;

    // 0x140cffc78: mov r14, qword ptr [rbp - 0x90]
    r14 = v7836;

    // 0x140cffc9a: mov rsi, r9
    rsi = v8518;

    // 0x140cffcbe: sub rcx, r8
    rcx = v8551;

    // 0x140cffcc1: add rdi, r8
    rdi = v8578;

    // 0x140cffcc8: mov r9, rsi
    r9 = v8520;

    // 0x140cffccf: add rdi, rcx
    rdi = v8594;

    // 0x140cffcf4: mov rcx, rdx
    rcx = v8649;

    // 0x140cffcfa: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140cffd02: add rdx, rcx
    rdx = t169;

    // 0x140cffd0c: add rcx, qword ptr [r12 + 0x150]
    rcx = t170;

    // 0x140cffd1b: mov rcx, qword ptr [r12]
    rcx = v6865;

    // 0x140cffd26: mov rcx, qword ptr [r12 + 8]
    rcx = v6455;

    // 0x140cffd2f: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6681;

    // 0x140cffd38: mov rcx, qword ptr [r12 + 0x48]
    rcx = v6900;

    // 0x140cffd41: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140cffd4d: mov rcx, qword ptr [r12 + 0x88]
    rcx = v6913;

    // 0x140cffd5c: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x140cffd64: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v6994;

    // 0x140cffd70: mov rcx, qword ptr [r12 + 0x100]
    rcx = v7031;

    // 0x140cffdbb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7307;

    // 0x140cffddf: mov rcx, rsi
    rcx = v8893;

    // 0x140cffde2: sub rcx, r8
    rcx = v8895;

    // 0x140cffde5: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8897;

    // 0x140cffdea: mov rdx, r14
    rdx = v8487;

    // 0x140cffe08: mov r11, rax
    r11 = v8419;

    // 0x140cffe26: imul rdi, r13
    rdi = v8972;

    // 0x140cffe2a: mov rcx, rsi
    rcx = v8893;

    // 0x140cffe39: mov rdx, r15
    rdx = v8796;

    // 0x140cffe4a: imul r12, rdi
    r12 = v8996;

    // 0x140cffe5f: mov r14, qword ptr [rbp - 0x28]
    r14 = v8107;

    // 0x140cffe78: mov r15, r10
    r15 = v9092;

    // 0x140cffe7f: or r14, r15
    r14 = v9068;

    // 0x140cffea9: or r14, r10
    r14 = v9151;

    // 0x140cffeaf: mov r15, r13
    r15 = v8412;

    // 0x140cffeb6: imul rax, r13
    rax = v9165;

    // 0x140cffec3: imul rsi, rdi
    rsi = v9206;

    // 0x140cffed5: mov r9, qword ptr [rbp - 0x90]
    r9 = v7836;

    // 0x140cffeef: imul r11, r15
    r11 = v9241;

    // 0x140cffeff: imul r10, rdi
    r10 = v9261;

    // 0x140cfff06: mov r12, r8
    r12 = v8891;

    // 0x140cfff15: mov r14, r8
    r14 = v8891;

    // 0x140cfff3c: or rsi, r14
    rsi = v9382;

    // 0x140cfff3f: mov r10, r8
    r10 = v8891;

    // 0x140cfff6f: or rsi, rax
    rsi = v9457;

    // 0x140cfff72: mov rbx, rsi
    rbx = v9464;

    // 0x140cfff86: mov r15, r9
    r15 = v9222;

    // 0x140cfff9c: imul rax, rdi
    rax = v9505;

    // 0x140cfffa3: mov r10, rdx
    r10 = v9012;

    // 0x140cfffbe: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8441;

    // 0x140cfffd0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8649;

    // 0x140cfffd4: mov rax, qword ptr [rbp - 0x38]
    rax = v8524;

    // 0x140cfffeb: mov r8, rax
    r8 = v9609;

    // 0x140cffffb: imul rdx, rdi
    rdx = v9592;

    // 0x140d00003: imul rax, rdi
    rax = v9621;

    // 0x140d00014: mov rax, rcx
    rax = v9559;

    // 0x140d0003e: imul rdx, qword ptr [rbp - 0x10]
    rdx = v9706;

    // 0x140d00073: mov rax, rdi
    rax = v9677;

    // 0x140d0007c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7966;

    // 0x140d00084: add rax, rsi
    rax = v9772;

    // 0x140d0008e: sub rcx, rsi
    rcx = v9780;

    // 0x140d0009e: mov r9, rax
    r9 = v9823;

    // 0x140d000df: sub rcx, rdx
    rcx = v9882;

    // 0x140d000f2: add rax, rdx
    rax = v9908;

    // 0x140d00102: mov r8, rcx
    r8 = v9926;

    // 0x140d00105: mov r11, qword ptr [rbp - 0x30]
    r11 = v8520;

    // 0x140d00117: mov rdi, r12
    rdi = v9297;

    // 0x140d0011a: xor rdi, rax
    rdi = v9942;

    // 0x140d00121: mov rcx, rdi
    rcx = v9953;

    // 0x140d00128: mov rdx, rdi
    rdx = v9953;

    // 0x140d00132: add r8, rsi
    r8 = v9934;

    // 0x140d0014d: mov rsi, r12
    rsi = v9297;

    // 0x140d00150: xor rsi, rax
    rsi = v10012;

    // 0x140d00157: mov rcx, rsi
    rcx = v10023;

    // 0x140d0015e: mov rdi, rsi
    rdi = v10023;

    // 0x140d0016b: mov r8, rdi
    r8 = v10052;

    // 0x140d00178: mov rdi, r12
    rdi = v9297;

    // 0x140d0017b: xor rdi, rsi
    rdi = v10061;

    // 0x140d00182: mov rcx, rdi
    rcx = v10072;

    // 0x140d00189: mov r10, rdi
    r10 = v10072;

    // 0x140d001f9: mov r10, r12
    r10 = v9297;

    // 0x140d001fc: xor r10, rsi
    r10 = v10219;

    // 0x140d00203: mov rcx, r10
    rcx = v10230;

    // 0x140d0020a: mov r11, r10
    r11 = v10230;

    // 0x140d00259: mov r10, r12
    r10 = v9297;

    // 0x140d0025c: xor r10, rdi
    r10 = v10335;

    // 0x140d00263: mov rcx, r10
    rcx = v10346;

    // 0x140d0026a: mov r11, r10
    r11 = v10346;

    // 0x140d0029d: mov r9, rdx
    r9 = v10430;

    // 0x140d002aa: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8783;

    // 0x140d002b1: mov r10, r8
    r10 = v10436;

    // 0x140d002b4: xor r10, rdi
    r10 = t171;

    // 0x140d002b7: imul r10, rdi
    r10 = t172;

    // 0x140d002bb: mov rcx, r10
    rcx = v10447;

    // 0x140d002be: shr rcx, 0x3c
    rcx = t173;

    // 0x140d002c2: mov rdx, r10
    rdx = v10447;

    // 0x140d002c5: shr rdx, 0x20
    rdx = t174;

    // 0x140d002c9: shr rdx, cl
    rdx = t175;

    // 0x140d002d6: xor rdx, r10
    rdx = t176;

    // 0x140d002d9: imul rdx, rdi
    rdx = t177;

    // 0x140d002e7: mov rdi, r8
    rdi = v10436;

    // 0x140d002ea: xor rdi, rsi
    rdi = t178;

    // 0x140d002ed: imul rdi, rsi
    rdi = t179;

    // 0x140d002f1: mov rcx, rdi
    rcx = v10516;

    // 0x140d002f4: shr rcx, 0x3c
    rcx = t180;

    // 0x140d002f8: mov r10, rdi
    r10 = v10516;

    // 0x140d002fb: shr r10, 0x20
    r10 = t181;

    // 0x140d002ff: shr r10, cl
    r10 = t182;

    // 0x140d00302: xor r10, rdi
    r10 = t183;

    // 0x140d00305: imul r10, rsi
    r10 = t184;

    // 0x140d00309: xor r10, rdx
    r10 = t185;

    // 0x140d00316: xor rsi, r10
    rsi = t186;

    // 0x140d00323: mov r11, r8
    r11 = v10436;

    // 0x140d00326: xor r11, r10
    r11 = t187;

    // 0x140d00329: imul r11, r10
    r11 = t188;

    // 0x140d0032d: mov rcx, r11
    rcx = v10583;

    // 0x140d00330: shr rcx, 0x3c
    rcx = t189;

    // 0x140d00334: mov rdi, r11
    rdi = v10583;

    // 0x140d00337: shr rdi, 0x20
    rdi = t190;

    // 0x140d0033b: shr rdi, cl
    rdi = t191;

    // 0x140d0033e: xor rdi, r11
    rdi = t192;

    // 0x140d00341: imul rdi, r10
    rdi = t193;

    // 0x140d00345: xor rdi, rdx
    rdi = t194;

    // 0x140d00352: mov r11, r8
    r11 = v10436;

    // 0x140d00355: mov r14, r8
    r14 = v10436;

    // 0x140d00358: xor r11, r10
    r11 = t195;

    // 0x140d0035b: imul r11, r10
    r11 = t196;

    // 0x140d0035f: mov rcx, r11
    rcx = v10643;

    // 0x140d00362: shr rcx, 0x3c
    rcx = t197;

    // 0x140d00366: mov rbx, r11
    rbx = v10643;

    // 0x140d00369: shr rbx, 0x20
    rbx = t198;

    // 0x140d0036d: shr rbx, cl
    rbx = t199;

    // 0x140d0037a: xor rcx, rdi
    rcx = t200;

    // 0x140d0037d: or rcx, rsi
    rcx = t201;

    // 0x140d00380: xor rbx, r11
    rbx = t202;

    // 0x140d00383: imul rbx, r10
    rbx = t203;

    // 0x140d00387: xor rbx, rdx
    rbx = t204;

    // 0x140d00394: xor rsi, rbx
    rsi = t205;

    // 0x140d003a7: mov r13, r15
    r13 = v9486;

    // 0x140d003aa: mov r10, qword ptr [rbp - 0x10]
    r10 = v7889;

    // 0x140d003bf: sub rdi, rax
    rdi = v10756;

    // 0x140d003c2: imul rdi, r8
    rdi = v10758;

    // 0x140d003c6: or rsi, rcx
    rsi = t206;

    // 0x140d003ce: sete cl
    rcx = t207;

    // 0x140d003d1: and ecx, r10d
    rcx = t208;

    // 0x140d003d4: mov r9, rcx
    r9 = v10782;

    // 0x140d003e8: mov r10, r14
    r10 = v10634;

    // 0x140d003eb: xor r10, rsi
    r10 = t209;

    // 0x140d003ee: imul r10, rsi
    r10 = t210;

    // 0x140d003f2: mov rcx, r10
    rcx = v10813;

    // 0x140d003f5: shr rcx, 0x3c
    rcx = t211;

    // 0x140d003f9: mov r8, r10
    r8 = v10813;

    // 0x140d003fc: shr r8, 0x20
    r8 = t212;

    // 0x140d00400: shr r8, cl
    r8 = t213;

    // 0x140d00403: xor r8, r10
    r8 = t214;

    // 0x140d00406: imul r8, rsi
    r8 = t215;

    // 0x140d0040a: xor r8, rdx
    r8 = t216;

    // 0x140d00414: add rdi, rax
    rdi = v10766;

    // 0x140d00417: mov rcx, r8
    rcx = v10853;

    // 0x140d0041a: sub rcx, rdi
    rcx = t217;

    // 0x140d00427: add rax, rcx
    rax = t218;

    // 0x140d00434: mov r10, r12
    r10 = v9297;

    // 0x140d00437: xor r10, rdx
    r10 = v10899;

    // 0x140d0043e: mov rcx, r10
    rcx = v10910;

    // 0x140d00445: mov rsi, r10
    rsi = v10910;

    // 0x140d0044f: imul rax, r9
    rax = t219;

    // 0x140d00453: add rax, rdi
    rax = t220;

    // 0x140d00467: mov rdi, r12
    rdi = v9297;

    // 0x140d0046a: xor rdi, rdx
    rdi = v10962;

    // 0x140d00471: mov rcx, rdi
    rcx = v10973;

    // 0x140d00478: mov r10, rdi
    r10 = v10973;

    // 0x140d00489: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7966;

    // 0x140d0049c: sub r9, rax
    r9 = t221;

    // 0x140d004cb: mov r10, r12
    r10 = v9297;

    // 0x140d004d5: xor r10, rdi
    r10 = v11071;

    // 0x140d004dc: mov rcx, r10
    rcx = v11093;

    // 0x140d004e3: mov rbx, r10
    rbx = v11093;

    // 0x140d00515: xor r12, r10
    r12 = v11160;

    // 0x140d0051c: mov rcx, r12
    rcx = v11169;

    // 0x140d00523: mov rbx, r12
    rbx = v11169;

    // 0x140d0055c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8107;

    // 0x140d00560: xor rdi, rsi
    rdi = v11245;

    // 0x140d00567: mov rcx, rdi
    rcx = v11256;

    // 0x140d0056e: mov r11, rdi
    r11 = v11256;

    // 0x140d0058a: sub r11, rax
    r11 = t222;

    // 0x140d0058d: sub r11, r9
    r11 = v11317;

    // 0x140d0059a: mov r12, qword ptr [rbp - 0x60]
    r12 = v8757;

    // 0x140d0059e: mov rbx, r12
    rbx = v11335;

    // 0x140d005a8: mov rcx, rbx
    rcx = v11346;

    // 0x140d005af: mov rdi, rbx
    rdi = v11346;

    // 0x140d005c3: add rsi, r11
    rsi = t223;

    // 0x140d005d7: mov r11, r12
    r11 = v11335;

    // 0x140d005e1: mov rcx, r11
    rcx = v11407;

    // 0x140d005e8: mov rbx, r11
    rbx = v11407;

    // 0x140d00613: mov r14, r12
    r14 = v11335;

    // 0x140d0061d: mov rcx, r14
    rcx = v11474;

    // 0x140d00624: mov r11, r14
    r11 = v11474;

    // 0x140d0062b: shr r11, cl
    r11 = v11489;

    // 0x140d00642: mov r14, r12
    r14 = v11335;

    // 0x140d0064c: mov rcx, r14
    rcx = v11532;

    // 0x140d00653: mov r15, r14
    r15 = v11532;

    // 0x140d00684: mov r14, r8
    r14 = v11292;

    // 0x140d0068f: mov r15, qword ptr [rbp - 0x30]
    r15 = v8520;

    // 0x140d0069d: add rdx, rax
    rdx = v10943;

    // 0x140d006aa: sub r10, rdx
    r10 = t224;

    // 0x140d006c7: mov r15, rcx
    r15 = v11680;

    // 0x140d006d4: mov rbx, r12
    rbx = v11335;

    // 0x140d006de: mov rcx, rbx
    rcx = v11700;

    // 0x140d006e5: mov r8, rbx
    r8 = v11700;

    // 0x140d006fd: mov rcx, r8
    rcx = v11740;

    // 0x140d00700: sub rcx, rax
    rcx = t225;

    // 0x140d00703: sub rcx, r9
    rcx = v11760;

    // 0x140d00706: sub rcx, rsi
    rcx = v11768;

    // 0x140d00709: sub rcx, r10
    rcx = v11776;

    // 0x140d00716: add rax, rcx
    rax = t226;

    // 0x140d00719: add rdx, qword ptr [rbp - 0xe0]
    rdx = t227;

    // 0x140d00720: add rdx, r10
    rdx = v11802;

    // 0x140d00727: mov r10, r15
    r10 = v11687;

    // 0x140d0072e: add rdx, rax
    rdx = v11810;

    // 0x140d00743: mov r8, qword ptr [rbp - 0x68]
    r8 = v8731;

    // 0x140d00747: imul rsi, r8
    rsi = t228;

    // 0x140d0074b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10476;

    // 0x140d00760: mov rax, rdx
    rax = v11866;

    // 0x140d00767: add rax, rsi
    rax = v11860;

    // 0x140d00772: imul rcx, r8
    rcx = t229;

    // 0x140d00783: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8441;

    // 0x140d0078a: add rsi, rcx
    rsi = t230;

    // 0x140d0078d: add r9, rsi
    r9 = t231;

    // 0x140d0079a: add r11, r9
    r11 = t232;

    // 0x140d0079d: imul r8, rdi
    r8 = t233;

    // 0x140d007a1: add rcx, qword ptr [rbp - 0x70]
    rcx = t234;

    // 0x140d007b2: mov r12, r13
    r12 = v10734;

    // 0x140d007b5: add rdi, rsi
    rdi = t235;

    // 0x140d007b8: add r11, rdx
    r11 = v11925;

    // 0x140d007bb: imul r11, qword ptr [rbp - 0x38]
    r11 = v11964;

    // 0x140d007c0: sub rdx, r11
    rdx = t236;

    // 0x140d007c3: add r8, rdx
    r8 = t237;

    // 0x140d007c6: add rcx, rdx
    rcx = t238;

    // 0x140d007c9: add rdi, rdx
    rdi = t239;

    // 0x140d007cc: mov rdx, r8
    rdx = v11984;

    // 0x140d007cf: mov r15, qword ptr [rbp - 0x98]
    r15 = v10782;

    // 0x140d007d6: imul rdx, r15
    rdx = t240;

    // 0x140d007da: mov rsi, r14
    rsi = v11604;

    // 0x140d007dd: or rsi, qword ptr [rbp - 0xc8]
    rsi = v11034;

    // 0x140d007e8: sub rcx, rdx
    rcx = t241;

    // 0x140d007ef: sub rdi, rdx
    rdi = t242;

    // 0x140d007f2: sub rdi, rcx
    rdi = v12048;

    // 0x140d007ff: add rsi, rdi
    rsi = t243;

    // 0x140d00802: add rcx, rdx
    rcx = v12012;

    // 0x140d00805: add r11, rax
    r11 = t244;

    // 0x140d00808: mov rax, r8
    rax = v11984;

    // 0x140d0080b: sub rax, rcx
    rax = t245;

    // 0x140d0080e: add r11, rcx
    r11 = t246;

    // 0x140d00811: mov r13, qword ptr [rbp - 0x18]
    r13 = v11652;

    // 0x140d00819: sub rax, rsi
    rax = v12092;

    // 0x140d0081c: add r11, rsi
    r11 = v12100;

    // 0x140d00823: add r11, rax
    r11 = v12122;

    // 0x140d0082a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9297;

    // 0x140d00854: mov r8, rdi
    r8 = v12153;

    // 0x140d0085b: mov rsi, rdi
    rsi = v12153;

    // 0x140d0085e: mov r14, rdi
    r14 = v12153;

    // 0x140d0089d: mov r9, r14
    r9 = v12227;

    // 0x140d0090c: or rax, r15
    rax = v12010;

    // 0x140d0090f: mov r8, qword ptr [rbp - 0x40]
    r8 = v8744;

    // 0x140d00913: sub r8, rcx
    r8 = t247;

    // 0x140d00916: imul rax, r8
    rax = t248;

    // 0x140d0091a: add rcx, rax
    rcx = t249;

    // 0x140d0091d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8783;

    // 0x140d00924: sub rdx, rcx
    rdx = t250;

    // 0x140d00939: sub rsi, rcx
    rsi = t251;

    // 0x140d0093c: sub rsi, rdx
    rsi = v12567;

    // 0x140d00949: add rdi, rsi
    rdi = t252;

    // 0x140d0094c: add rcx, rdx
    rcx = v12536;

    // 0x140d0094f: add rdx, rax
    rdx = v12532;

    // 0x140d00952: mov rax, r8
    rax = v12524;

    // 0x140d00955: sub rax, rdx
    rax = t253;

    // 0x140d0095c: add rcx, rdi
    rcx = v12593;

    // 0x140d0095f: sub rax, rdi
    rax = v12611;

    // 0x140d00967: add rax, rcx
    rax = v12623;

    // 0x140d00973: mov r8, qword ptr [rbp - 0x28]
    r8 = v8107;

    // 0x140d00977: mov rdx, r8
    rdx = v12664;

    // 0x140d0097d: mov rax, r8
    rax = v12664;

    // 0x140d0098e: mov r9, rcx
    r9 = v12691;

    // 0x140d0099c: add r9, r12
    r9 = v12704;

    // 0x140d009a6: mov r10, rsi
    r10 = v12716;

    // 0x140d009ad: add r10, r9
    r10 = v12708;

    // 0x140d00a2b: mov rcx, rdi
    rcx = v12746;

    // 0x140d00ac3: mov r9, qword ptr [rbp - 0x80]
    r9 = v9538;

    // 0x140d00b01: mov r11, qword ptr [rbp - 0x90]
    r11 = v7836;

    // 0x140d00b44: mov rax, qword ptr [rbp - 0x68]
    rax = v12782;

    // 0x140d00b4e: mov rdi, rdx
    rdi = v13307;

    // 0x140d00b92: mov rax, qword ptr [rbp - 0x50]
    rax = v9569;

    // 0x140d00b96: mov r9, qword ptr [rbp - 0x48]
    r9 = v9629;

    // 0x140d00bc6: mov r8, rsi
    r8 = v13516;

    // 0x140d00bd0: mov rcx, r8
    rcx = v13534;

    // 0x140d00bd7: mov rdi, r8
    rdi = v13534;

    // 0x140d00beb: mov rax, qword ptr [rbp - 0x108]
    rax = v9656;

    // 0x140d00c0e: mov r9, rsi
    r9 = v13516;

    // 0x140d00c18: mov rcx, r9
    rcx = v13598;

    // 0x140d00c1f: mov rdx, r9
    rdx = v13598;

    // 0x140d00c3d: mov r9, rsi
    r9 = v13516;

    // 0x140d00c47: mov rcx, r9
    rcx = v13656;

    // 0x140d00c4e: mov r10, r9
    r10 = v13656;

    // 0x140d00c96: mov rcx, rsi
    rcx = v13746;

    // 0x140d00c9d: mov r9, rsi
    r9 = v13746;

    // 0x140d00ca7: mov rax, qword ptr [rbp - 0x110]
    rax = v9794;

    // 0x140d00cae: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9982;

    // 0x140d00cb5: mov r10, qword ptr [rbp - 0xf0]
    r10 = v10140;

    // 0x140d00ce3: mov rax, qword ptr [rbp - 0x60]
    rax = v11835;

    // 0x140d00ce7: lea rax, [rcx + rax + 0x7817a]
    rax = t254;

    // 0x140d00cf3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7797;

    // 0x140d00cfd: mov rax, qword ptr [rbp - 0x70]
    rax = v12134;

    // 0x140d00d05: mov rax, qword ptr [rbp - 0x40]
    rax = v12643;

    // 0x140d00d17: mov al, byte ptr [rbp - 8]
    rax = t255;

    // 0x140d00d1a: or al, byte ptr [rbp - 0x20]
    rax = t256;

    // 0x140d00d23: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11687;

    // 0x140d00d27: or rdi, rcx
    rdi = v13907;

    // 0x140d00d2a: mov rax, qword ptr [rbp - 0xa8]
    rax = v8783;

    // 0x140d00d35: sub rax, r12
    rax = t257;

    // 0x140d00d38: sub rax, rsi
    rax = v13936;

    // 0x140d00d3b: imul rax, rdi
    rax = v13944;

    // 0x140d00d3f: add rsi, r12
    rsi = v13241;

    // 0x140d00d42: add rax, rsi
    rax = t258;

    // 0x140d00d4c: mov r15, qword ptr [rbp - 0x100]
    r15 = v10206;

    // 0x140d00d7e: mov r14, qword ptr [rbp - 0x28]
    r14 = v8107;

    // 0x140d00d90: mov r12, qword ptr [rbp - 0xc0]
    r12 = v9297;

    // 0x140d00d9b: add r9, r10
    r9 = v14023;

    // 0x140d00da6: sub r10, r9
    r10 = v14023;

    // 0x140d00da9: add r11, r10
    r11 = v14003;

    // 0x140d00dac: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10738;

    // 0x140d00db0: imul r11, rbx
    r11 = v14047;

    // 0x140d00db7: add r14, r10
    r14 = v14061;

    // 0x140d00dbe: mov rax, qword ptr [rbp - 0x98]
    rax = v10782;

    // 0x140d00dc5: imul r14, rax
    r14 = t259;

    // 0x140d00dc9: sub r10, r14
    r10 = t260;

    // 0x140d00dcc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v9464;

    // 0x140d00dd3: add rdx, r10
    rdx = v14094;

    // 0x140d00dd6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11034;

    // 0x140d00de1: mov r13, qword ptr [rbp - 0x18]
    r13 = v11652;

    // 0x140d00de5: or rdi, r13
    rdi = v14118;

    // 0x140d00de8: or rdi, rcx
    rdi = v13914;

    // 0x140d00deb: or rbx, rax
    rbx = t261;

    // 0x140d00dee: or rbx, rdi
    rbx = v14134;

    // 0x140d00df1: or rbx, qword ptr [rbp - 0x118]
    rbx = t262;

    // 0x140d00df8: or rbx, r15
    rbx = t263;

    // 0x140d00dfb: or rbx, qword ptr [rbp - 0x58]
    rbx = v14155;

    // 0x140d00e09: imul rsi, rbx
    rsi = t264;

    // 0x140d00e17: add r8, rsi
    r8 = t265;

    // 0x140d00e1a: imul r8, qword ptr [rbp - 0xa0]
    r8 = t266;

    // 0x140d00e22: mov rax, qword ptr [rbp - 0xd0]
    rax = v7797;

    // 0x140d00e30: mov sil, byte ptr [rbp - 3]
    rsi = t267;

    // 0x140d00e34: or sil, byte ptr [rbp - 2]
    rsi = t267;

    // 0x140d00e38: or sil, byte ptr [rbp - 4]
    rsi = t267;

    // 0x140d00e3c: mov r8b, byte ptr [rbp - 5]
    r8 = t268;

    // 0x140d00e40: or r8b, byte ptr [rbp - 6]
    r8 = t268;

    // 0x140d00e44: or r8b, byte ptr [rbp - 7]
    r8 = t268;

    // 0x140d00e48: and r8b, sil
    r8 = t268;

    // 0x140d00e4b: or rcx, r13
    rcx = v14118;

    // 0x140d00e52: mov rsi, r13
    rsi = v14118;

    // 0x140d00e59: or r8b, r13b
    r8 = t269;

    // 0x140d00e67: and r8b, r15b
    r8 = t269;

    // 0x140d00e6e: or r8, rcx
    r8 = v14290;

    // 0x140d00e71: mov r15, qword ptr [rbp - 0x138]
    r15 = v8680;

    // 0x140d00e78: imul r15, r8
    r15 = v14299;

    // 0x140d00e7c: mov r13, qword ptr [rbp - 0x50]
    r13 = v9569;

    // 0x140d00e80: add r15, r13
    r15 = t270;

    // 0x140d00e8a: mov r13, rax
    r13 = v14189;

    // 0x140d00e9b: mov rax, qword ptr [rbp - 0x28]
    rax = v14069;

    // 0x140d00e9f: sub rax, r14
    rax = t271;

    // 0x140d00ea2: sub rax, rdx
    rax = v14336;

    // 0x140d00ea5: add r10, qword ptr [rbp - 0x80]
    r10 = t272;

    // 0x140d00ea9: add r9, r15
    r9 = v14330;

    // 0x140d00eac: add r9, r11
    r9 = v14057;

    // 0x140d00eaf: add r9, r14
    r9 = t273;

    // 0x140d00eb2: mov r11, rax
    r11 = v14344;

    // 0x140d00eb5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11292;

    // 0x140d00ebd: sub r10, rax
    r10 = v14352;

    // 0x140d00ec0: sub r10, rdx
    r10 = v14392;

    // 0x140d00ec3: add r9, rdx
    r9 = v14376;

    // 0x140d00ec6: sub r11, rax
    r11 = v14384;

    // 0x140d00ec9: add r9, rax
    r9 = v14408;

    // 0x140d00ed0: sub r11, r10
    r11 = v14416;

    // 0x140d00ed3: add r9, r10
    r9 = v14424;

    // 0x140d00edb: add r9, r11
    r9 = v14444;

    // 0x140d00eef: imul rax, rbx
    rax = t274;

    // 0x140d00efd: add r9, rax
    r9 = t275;

    // 0x140d00f1d: mov r14, qword ptr [rbp - 0x148]
    r14 = v8837;

    // 0x140d00f28: mov r15, qword ptr [rbp - 0x38]
    r15 = v10738;

    // 0x140d00f2c: mov r11, r15
    r11 = v14516;

    // 0x140d00f3d: mov rax, r11
    rax = v14520;

    // 0x140d00f44: add rax, r10
    rax = v14512;

    // 0x140d00f4b: or rdi, rcx
    rdi = v14386;

    // 0x140d00f58: mov r10, r14
    r10 = v14510;

    // 0x140d00f63: add r9, r11
    r9 = v14540;

    // 0x140d00f66: add r10, r11
    r10 = v14540;

    // 0x140d00f69: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10782;

    // 0x140d00f74: add rax, r9
    rax = v14581;

    // 0x140d00f77: sub r10, r9
    r10 = v14571;

    // 0x140d00f7e: add r10, rax
    r10 = v14585;

    // 0x140d00f88: imul r8, qword ptr [rbp - 0x160]
    r8 = v8699;

    // 0x140d00f90: add r8, qword ptr [rbp - 0x50]
    r8 = t276;

    // 0x140d00fa5: mov r9, qword ptr [rbp - 0x150]
    r9 = v8863;

    // 0x140d00fac: sub r9, rax
    r9 = v14651;

    // 0x140d00fb4: mov r10, qword ptr [rbp - 0x158]
    r10 = v8850;

    // 0x140d00fbb: sbb r10, rdi
    r10 = v14663;

    // 0x140d00fdc: or r8, qword ptr [rbp - 0x40]
    r8 = v14726;

    // 0x140d00fe0: mov rcx, r10
    rcx = v14665;

    // 0x140d00feb: add r8, rax
    r8 = v14649;

    // 0x140d0101a: mov rcx, qword ptr [rbp - 0x168]
    rcx = v8876;

    // 0x140d01021: imul rsi, rcx
    rsi = t277;

    // 0x140d01025: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v10476;

    // 0x140d01042: add r8, rsi
    r8 = v14797;

    // 0x140d0105d: mov r9, rcx
    r9 = v14795;

    // 0x140d01060: imul r9, rdi
    r9 = t278;

    // 0x140d01067: imul rdi, rcx
    rdi = t279;

    // 0x140d0106b: add r9, rsi
    r9 = v14835;

    // 0x140d0106e: mov r10, qword ptr [rbp - 0x170]
    r10 = v8811;

    // 0x140d01075: add r10, r9
    r10 = t280;

    // 0x140d01078: imul r10, r15
    r10 = v14860;

    // 0x140d0107c: sub rsi, r10
    rsi = t281;

    // 0x140d0107f: add rsi, rdi
    rsi = t282;

    // 0x140d01082: mov r11, qword ptr [rbp - 0x178]
    r11 = v8770;

    // 0x140d01089: add r11, r9
    r11 = t283;

    // 0x140d0108c: add r9, qword ptr [rbp - 0x88]
    r9 = t284;

    // 0x140d01093: mov rdi, rsi
    rdi = v14880;

    // 0x140d01096: mov rbx, rdx
    rbx = v14579;

    // 0x140d01099: imul rdi, rdx
    rdi = t285;

    // 0x140d0109d: sub r11, r10
    r11 = t286;

    // 0x140d010a0: sub r11, rdi
    r11 = t287;

    // 0x140d010a3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12018;

    // 0x140d010ab: sub r9, r10
    r9 = t288;

    // 0x140d010ae: sub r9, rdi
    r9 = t289;

    // 0x140d010b1: sub r9, r11
    r9 = v14944;

    // 0x140d010b4: add r11, rdi
    r11 = v14910;

    // 0x140d010b7: add r10, r8
    r10 = t290;

    // 0x140d010ba: sub rsi, r11
    rsi = t291;

    // 0x140d010bd: add r10, r11
    r10 = t292;

    // 0x140d010c0: mov r11, qword ptr [rbp - 0x18]
    r11 = v11652;

    // 0x140d010c8: sub rsi, r9
    rsi = v14976;

    // 0x140d010cb: add r10, r9
    r10 = v14984;

    // 0x140d010ce: mov r9, qword ptr [rbp - 0x10]
    r9 = v11687;

    // 0x140d010d6: add r10, rsi
    r10 = v15006;

    // 0x140d010e0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10853;

    // 0x140d010e7: sub rcx, rax
    rcx = v15039;

    // 0x140d010f4: add rsi, rcx
    rsi = t293;

    // 0x140d010f7: imul rsi, rbx
    rsi = t294;

    // 0x140d010fb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11740;

    // 0x140d010ff: sub rcx, rax
    rcx = v15063;

    // 0x140d01102: sub rcx, rsi
    rcx = t295;

    // 0x140d0110f: add rdi, rcx
    rdi = t296;

    // 0x140d01112: add rax, qword ptr [rbp - 0xe0]
    rax = v8718;

    // 0x140d01119: add rax, rsi
    rax = t297;

    // 0x140d01126: add rsi, rax
    rsi = t298;

    // 0x140d0112d: add rsi, rdi
    rsi = v15109;

    // 0x140d01141: imul rax, r15
    rax = v15140;

    // 0x140d01156: imul rcx, r15
    rcx = v15148;

    // 0x140d01167: imul rsi, rbx
    rsi = t299;

    // 0x140d0116b: sub rcx, rsi
    rcx = t300;

    // 0x140d0116e: mov r10, rsi
    r10 = v15170;

    // 0x140d0117b: add rsi, rcx
    rsi = t301;

    // 0x140d01182: sub rcx, rsi
    rcx = v15174;

    // 0x140d0118f: add rdi, rcx
    rdi = t302;

    // 0x140d01196: sub rcx, rdi
    rcx = v15198;

    // 0x140d011a3: add r8, rcx
    r8 = t303;

    // 0x140d011b1: add rax, r10
    rax = t304;

    // 0x140d011b4: add rax, rsi
    rax = v15250;

    // 0x140d011b7: add rax, rdi
    rax = v15258;

    // 0x140d011ba: add rax, r8
    rax = v15266;

    // 0x140d011c7: add rcx, rax
    rcx = t305;

    // 0x140d011ca: add rcx, qword ptr [rbp - 0x48]
    rcx = t306;

    // 0x140d011ce: mov r12, r13
    r12 = v14326;

    // 0x140d011d8: pop rbp
    rbp = v7807;

    // 0x140429f94: mov rsp, r12
    rsp = v15300;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13857;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13870;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6900;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13964;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14307;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14456;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6994;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7031;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v14491;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7062;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14605;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14628;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7182;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15020;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14004ea1b: sub rsp, 0x38
    rsp = 0x7fff001fef80;

    // 0x14004ea1f: mov r12, r8
    r12 = v15334;

    // 0x14004ea22: mov rsi, rcx
    rsi = v15328;

    // 0x14004ea4d: imul r8, rax
    r8 = t307;

    // 0x14004ea51: mov rbx, r8
    rbx = v15522;

    // 0x14004ea54: shr rbx, 0x20
    rbx = t308;

    // 0x14004ea58: mov rcx, r8
    rcx = v15522;

    // 0x14004ea5b: shr rcx, 0x3c
    rcx = t309;

    // 0x14004ea5f: shr rbx, cl
    rbx = t310;

    // 0x14004ea62: xor rbx, r8
    rbx = t311;

    // 0x14004ea65: imul rbx, rax
    rbx = t312;

    // 0x14004ea69: xor rbx, r12
    rbx = t313;

    // 0x14004ea9a: mov rbx, qword ptr [rsi]
    rbx = 0x0;

    // 0x14004eaa6: mov rcx, qword ptr [rsp + 0x28]
    rcx = v15562;

    // 0x14004eaab: imul r14, rcx
    r14 = t314;

    // 0x14004eaaf: xor rdi, r12
    rdi = t315;

    // 0x14004eab2: xor rdi, r14
    rdi = t316;

    // 0x14004eabf: imul rax, rcx
    rax = t317;

    // 0x14004eacd: xor rdx, rax
    rdx = t318;

    // 0x14004eadf: imul rax, rcx
    rax = t319;

    // 0x14004eaed: xor r15, r12
    r15 = t320;

    // 0x14004eaf0: xor r15, rax
    r15 = t321;

    // 0x14004eaf3: imul r13, rcx
    r13 = t322;

    // 0x14004eafe: sub rbp, r13
    rbp = t323;

    // 0x14004eb0b: imul rax, rcx
    rax = t324;

    // 0x14004eb0f: mov rcx, r13
    rcx = v15667;

    // 0x14004eb19: sub r13, rax
    r13 = t325;

    // 0x14004eb23: sub r14, rcx
    r14 = t326;

    // 0x14004eb89: imul ecx, dword ptr [rsp + 0x28], 0x725ec43e
    rcx = t327;

    // 0x14004eb91: xor ecx, 0x6e38c555
    rcx = t328;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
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
    *(uint8_t*)0x7fff001fee77 = t336;
    *(uint8_t*)0x7fff001fee76 = t337;
    *(uint8_t*)0x7fff001fee75 = t338;
    *(uint8_t*)0x7fff001fee74 = t339;
    *(uint8_t*)0x7fff001fee73 = t340;
    *(uint8_t*)0x7fff001fee72 = t341;
    *(uint8_t*)0x7fff001fee71 = t342;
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
    *(uint8_t*)0x7fff001fee97 = t343;
    *(uint8_t*)0x7fff001fee96 = t344;
    *(uint8_t*)0x7fff001fee95 = t345;
    *(uint8_t*)0x7fff001fee94 = t346;
    *(uint8_t*)0x7fff001fee93 = t347;
    *(uint8_t*)0x7fff001fee92 = t348;
    *(uint8_t*)0x7fff001fee91 = t349;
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
    *(uint8_t*)0x7fff001feecf = t350;
    *(uint8_t*)0x7fff001feece = t351;
    *(uint8_t*)0x7fff001feecd = t352;
    *(uint8_t*)0x7fff001feecc = t353;
    *(uint8_t*)0x7fff001feecb = t354;
    *(uint8_t*)0x7fff001feeca = t355;
    *(uint8_t*)0x7fff001feec9 = t356;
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
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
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
    *(uint8_t*)0x7fff001fef2f = t364;
    *(uint8_t*)0x7fff001fef2e = t365;
    *(uint8_t*)0x7fff001fef2d = t366;
    *(uint8_t*)0x7fff001fef2c = t367;
    *(uint8_t*)0x7fff001fef2b = t368;
    *(uint8_t*)0x7fff001fef2a = t369;
    *(uint8_t*)0x7fff001fef29 = t370;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t371;
    *(uint8_t*)0x7fff001fef3e = t372;
    *(uint8_t*)0x7fff001fef3d = t373;
    *(uint8_t*)0x7fff001fef3c = t374;
    *(uint8_t*)0x7fff001fef3b = t375;
    *(uint8_t*)0x7fff001fef3a = t376;
    *(uint8_t*)0x7fff001fef39 = t377;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t378;
    *(uint8_t*)0x7fff001fef46 = t379;
    *(uint8_t*)0x7fff001fef45 = t380;
    *(uint8_t*)0x7fff001fef44 = t381;
    *(uint8_t*)0x7fff001fef43 = t382;
    *(uint8_t*)0x7fff001fef42 = t383;
    *(uint8_t*)0x7fff001fef41 = t384;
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
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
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
    *(uint8_t*)0x7fff001fef97 = t392;
    *(uint8_t*)0x7fff001fef96 = t393;
    *(uint8_t*)0x7fff001fef95 = t394;
    *(uint8_t*)0x7fff001fef94 = t395;
    *(uint8_t*)0x7fff001fef93 = t396;
    *(uint8_t*)0x7fff001fef92 = t397;
    *(uint8_t*)0x7fff001fef91 = t398;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t399;
    *(uint8_t*)0x7fff001fef9e = t400;
    *(uint8_t*)0x7fff001fef9d = t401;
    *(uint8_t*)0x7fff001fef9c = t402;
    *(uint8_t*)0x7fff001fef9b = t403;
    *(uint8_t*)0x7fff001fef9a = t404;
    *(uint8_t*)0x7fff001fef99 = t405;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140434331: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016b978: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016b989: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e74dc7: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e74dd6: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x141e74e8c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2866;

    // 0x141e74ee6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e74ef8: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2874;

    // 0x141e74f0c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdd0a4f6c5b7ca3ef;

    // 0x141e74f12: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3148;

    // 0x141e74f22: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdd0a4f6c5b7ca3f0;

    // 0x141e74f28: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3178;

    // 0x141e74f54: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t413;
    *(uint8_t*)0x7fff001fedb6 = t414;
    *(uint8_t*)0x7fff001fedb5 = t415;
    *(uint8_t*)0x7fff001fedb4 = t416;
    *(uint8_t*)0x7fff001fedb3 = t417;
    *(uint8_t*)0x7fff001fedb2 = t418;
    *(uint8_t*)0x7fff001fedb1 = t419;
    *(uint64_t*)0x7fff001fedb0 = v3232;

    // 0x141e74f5d: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t420;
    *(uint8_t*)0x7fff001fedbe = t421;
    *(uint8_t*)0x7fff001fedbd = t422;
    *(uint8_t*)0x7fff001fedbc = t423;
    *(uint8_t*)0x7fff001fedbb = t424;
    *(uint8_t*)0x7fff001fedba = t425;
    *(uint8_t*)0x7fff001fedb9 = t426;
    *(uint64_t*)0x7fff001fedb8 = v3245;

    // 0x141e74f66: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3258;

    // 0x141e74f72: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t427;
    *(uint8_t*)0x7fff001fedee = t428;
    *(uint8_t*)0x7fff001feded = t429;
    *(uint8_t*)0x7fff001fedec = t430;
    *(uint8_t*)0x7fff001fedeb = t431;
    *(uint8_t*)0x7fff001fedea = t432;
    *(uint8_t*)0x7fff001fede9 = t433;
    *(uint64_t*)0x7fff001fede8 = v3271;

    // 0x141e74f8e: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t434;
    *(uint8_t*)0x7fff001fed3e = t435;
    *(uint8_t*)0x7fff001fed3d = t436;
    *(uint8_t*)0x7fff001fed3c = t437;
    *(uint8_t*)0x7fff001fed3b = t438;
    *(uint8_t*)0x7fff001fed3a = t439;
    *(uint8_t*)0x7fff001fed39 = t440;
    *(uint64_t*)0x7fff001fed38 = v3288;

    // 0x141e74f9d: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t441;
    *(uint8_t*)0x7fff001fed2e = t442;
    *(uint8_t*)0x7fff001fed2d = t443;
    *(uint8_t*)0x7fff001fed2c = t444;
    *(uint8_t*)0x7fff001fed2b = t445;
    *(uint8_t*)0x7fff001fed2a = t446;
    *(uint8_t*)0x7fff001fed29 = t447;
    *(uint64_t*)0x7fff001fed28 = v3301;

    // 0x141e74fac: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t448;
    *(uint8_t*)0x7fff001fed16 = t449;
    *(uint8_t*)0x7fff001fed15 = t450;
    *(uint8_t*)0x7fff001fed14 = t451;
    *(uint8_t*)0x7fff001fed13 = t452;
    *(uint8_t*)0x7fff001fed12 = t453;
    *(uint8_t*)0x7fff001fed11 = t454;
    *(uint64_t*)0x7fff001fed10 = v3314;

    // 0x141e74fbb: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t455;
    *(uint8_t*)0x7fff001fedae = t456;
    *(uint8_t*)0x7fff001fedad = t457;
    *(uint8_t*)0x7fff001fedac = t458;
    *(uint8_t*)0x7fff001fedab = t459;
    *(uint8_t*)0x7fff001fedaa = t460;
    *(uint8_t*)0x7fff001feda9 = t461;
    *(uint64_t*)0x7fff001feda8 = v3327;

    // 0x141e74fca: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x141e74fce: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t462;
    *(uint8_t*)0x7fff001fedf6 = t463;
    *(uint8_t*)0x7fff001fedf5 = t464;
    *(uint8_t*)0x7fff001fedf4 = t465;
    *(uint8_t*)0x7fff001fedf3 = t466;
    *(uint8_t*)0x7fff001fedf2 = t467;
    *(uint8_t*)0x7fff001fedf1 = t468;
    *(uint64_t*)0x7fff001fedf0 = v3340;

    // 0x141e74fe2: mov word ptr [r9 + rcx], bx
    *(uint16_t*)0x7fff001fece8 = 0x103;

    // 0x141e74ff4: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3375;

    // 0x141e75008: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3395;

    // 0x141e75012: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t469;
    *(uint8_t*)0x7fff001fed1e = t470;
    *(uint8_t*)0x7fff001fed1d = t471;
    *(uint8_t*)0x7fff001fed1c = t472;
    *(uint8_t*)0x7fff001fed1b = t473;
    *(uint8_t*)0x7fff001fed1a = t474;
    *(uint8_t*)0x7fff001fed19 = t475;
    *(uint64_t*)0x7fff001fed18 = v3414;

    // 0x141e7501c: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t476;
    *(uint8_t*)0x7fff001fecfe = t477;
    *(uint8_t*)0x7fff001fecfd = t478;
    *(uint8_t*)0x7fff001fecfc = t479;
    *(uint8_t*)0x7fff001fecfb = t480;
    *(uint8_t*)0x7fff001fecfa = t481;
    *(uint8_t*)0x7fff001fecf9 = t482;
    *(uint64_t*)0x7fff001fecf8 = v3433;

    // 0x141e7502d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x65ad8f5112538793;

    // 0x141e75040: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x65ad8f5112538794;

    // 0x141e7505a: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v3284;

    // 0x141e7507b: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x1ce1000;

    // 0x141e75095: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0xc23288;

    // 0x141e750e8: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v3683;

    // 0x141e750f3: mov qword ptr [r11 + r13], r15
    *(uint8_t*)0x7fff001fecf7 = t420;
    *(uint8_t*)0x7fff001fecf6 = t421;
    *(uint8_t*)0x7fff001fecf5 = t422;
    *(uint8_t*)0x7fff001fecf4 = t423;
    *(uint8_t*)0x7fff001fecf3 = t424;
    *(uint8_t*)0x7fff001fecf2 = t425;
    *(uint8_t*)0x7fff001fecf1 = t426;
    *(uint64_t*)0x7fff001fecf0 = v3245;

    // 0x141e75117: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3286;

    // 0x141e7513b: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3107;

    // 0x141e751b5: mov qword ptr [r9 + rsi], r10
    *(uint64_t*)0x7fff001fece8 = v3933;

    // 0x141e751e9: mov dword ptr [r9 + r13], esi
    *(uint32_t*)0x7fff001fecf0 = 0x7585920e;

    // 0x141e7521a: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3073;

    // 0x141e75312: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3483;

    // 0x141e7536c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe2a903672e0a139e;

    // 0x141e7537d: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4455;

    // 0x141e753b5: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v4526;

    // 0x141e754cd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4847;

    // 0x141e7552a: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v4947;

    // 0x141e75538: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4978;

    // 0x141e75548: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4877;

    // 0x141e755a7: imul ebx, ebx, 0x12ffd97
    *(bytes<0>*)<sym> = t483;

    // 0x141e755ad: imul r10d, r10d, 0x1fff64c
    *(bytes<0>*)<sym> = t484;

    // 0x141e755b4: add r10d, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x141e755bb: add r9d, r10d
    *(bytes<0>*)<sym> = t486;

    // 0x141e755c6: imul eax, eax, 0x2fdf7
    *(bytes<0>*)<sym> = t487;

    // 0x141e755cc: add eax, edx
    *(bytes<0>*)<sym> = t488;

    // 0x141e755ce: add eax, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x141e755f9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5233;

    // 0x141e75603: cmp rsi, rdi
    *(bytes<0>*)<sym> = t490;

    // 0x141e75609: cmp rcx, rdi
    *(bytes<0>*)<sym> = t491;

    // 0x141e7560c: adc edx, eax
    *(bytes<0>*)<sym> = t492;

    // 0x141e75680: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t493;
    *(uint8_t*)0x7fff001fed6e = t494;
    *(uint8_t*)0x7fff001fed6d = t495;
    *(uint8_t*)0x7fff001fed6c = t496;
    *(uint8_t*)0x7fff001fed6b = t497;
    *(uint8_t*)0x7fff001fed6a = t498;
    *(uint8_t*)0x7fff001fed69 = t499;
    *(uint64_t*)0x7fff001fed68 = v5409;

    // 0x141e756c3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t500;
    *(uint8_t*)0x7fff001fed76 = t501;
    *(uint8_t*)0x7fff001fed75 = t502;
    *(uint8_t*)0x7fff001fed74 = t503;
    *(uint8_t*)0x7fff001fed73 = t504;
    *(uint8_t*)0x7fff001fed72 = t505;
    *(uint8_t*)0x7fff001fed71 = t506;
    *(uint64_t*)0x7fff001fed70 = v5489;

    // 0x141e75716: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t507;
    *(uint8_t*)0x7fff001fed7e = t508;
    *(uint8_t*)0x7fff001fed7d = t509;
    *(uint8_t*)0x7fff001fed7c = t510;
    *(uint8_t*)0x7fff001fed7b = t511;
    *(uint8_t*)0x7fff001fed7a = t512;
    *(uint8_t*)0x7fff001fed79 = t513;
    *(uint64_t*)0x7fff001fed78 = v5592;

    // 0x141e75754: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t514;
    *(uint8_t*)0x7fff001fed66 = t515;
    *(uint8_t*)0x7fff001fed65 = t516;
    *(uint8_t*)0x7fff001fed64 = t517;
    *(uint8_t*)0x7fff001fed63 = t518;
    *(uint8_t*)0x7fff001fed62 = t519;
    *(uint8_t*)0x7fff001fed61 = t520;
    *(uint64_t*)0x7fff001fed60 = v5670;

    // 0x141e7582f: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v5652;

    // 0x141e7587a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x141e758f8: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6170;

    // 0x141e75912: cmp eax, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7592e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e75973: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t522;
    *(uint8_t*)0x7fff001fed96 = t523;
    *(uint8_t*)0x7fff001fed95 = t524;
    *(uint8_t*)0x7fff001fed94 = t525;
    *(uint8_t*)0x7fff001fed93 = t526;
    *(uint8_t*)0x7fff001fed92 = t527;
    *(uint8_t*)0x7fff001fed91 = t528;
    *(uint64_t*)0x7fff001fed90 = v6333;

    // 0x141e759a1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6413;

    // 0x141e759ac: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v6433;

    // 0x141e75a0b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6577;

    // 0x141e75a45: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6635;

    // 0x141e75a92: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t529;
    *(uint8_t*)0x7fff001fedee = t530;
    *(uint8_t*)0x7fff001feded = t531;
    *(uint8_t*)0x7fff001fedec = t532;
    *(uint8_t*)0x7fff001fedeb = t533;
    *(uint8_t*)0x7fff001fedea = t534;
    *(uint8_t*)0x7fff001fede9 = t535;
    *(uint64_t*)0x7fff001fede8 = v6749;

    // 0x141e75b0f: mov qword ptr [rax], r12
    *(uint64_t*)0x7fff001fee40 = v6865;

    // 0x141e75b12: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t536;
    *(uint8_t*)0x7fff001fee4e = t537;
    *(uint8_t*)0x7fff001fee4d = t538;
    *(uint8_t*)0x7fff001fee4c = t539;
    *(uint8_t*)0x7fff001fee4b = t540;
    *(uint8_t*)0x7fff001fee4a = t541;
    *(uint8_t*)0x7fff001fee49 = t542;
    *(uint64_t*)0x7fff001fee48 = v6455;

    // 0x141e75b16: mov qword ptr [rax + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t543;
    *(uint8_t*)0x7fff001fee76 = t544;
    *(uint8_t*)0x7fff001fee75 = t545;
    *(uint8_t*)0x7fff001fee74 = t546;
    *(uint8_t*)0x7fff001fee73 = t547;
    *(uint8_t*)0x7fff001fee72 = t548;
    *(uint8_t*)0x7fff001fee71 = t549;
    *(uint64_t*)0x7fff001fee70 = v6681;

    // 0x141e75b1e: mov qword ptr [rax + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6900;

    // 0x141e75b26: mov qword ptr [rax + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t550;
    *(uint8_t*)0x7fff001feece = t551;
    *(uint8_t*)0x7fff001feecd = t552;
    *(uint8_t*)0x7fff001feecc = t553;
    *(uint8_t*)0x7fff001feecb = t554;
    *(uint8_t*)0x7fff001feeca = t555;
    *(uint8_t*)0x7fff001feec9 = t556;
    *(uint64_t*)0x7fff001feec8 = v6913;

    // 0x141e75b2d: mov qword ptr [rax + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v6780;

    // 0x141e75b34: mov qword ptr [rax + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6822;

    // 0x141e75b46: movzx eax, al
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x141e75b49: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v6797;

    // 0x141e75b5d: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t559;
    *(uint8_t*)0x7fff001fef3e = t560;
    *(uint8_t*)0x7fff001fef3d = t561;
    *(uint8_t*)0x7fff001fef3c = t562;
    *(uint8_t*)0x7fff001fef3b = t563;
    *(uint8_t*)0x7fff001fef3a = t564;
    *(uint8_t*)0x7fff001fef39 = t565;
    *(uint64_t*)0x7fff001fef38 = v6994;

    // 0x141e75b7f: mov qword ptr [r8 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t566;
    *(uint8_t*)0x7fff001fef46 = t567;
    *(uint8_t*)0x7fff001fef45 = t568;
    *(uint8_t*)0x7fff001fef44 = t569;
    *(uint8_t*)0x7fff001fef43 = t570;
    *(uint8_t*)0x7fff001fef42 = t571;
    *(uint8_t*)0x7fff001fef41 = t572;
    *(uint64_t*)0x7fff001fef40 = v7031;

    // 0x141e75ba3: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t573;
    *(uint8_t*)0x7fff001fef66 = t574;
    *(uint8_t*)0x7fff001fef65 = t575;
    *(uint8_t*)0x7fff001fef64 = t576;
    *(uint8_t*)0x7fff001fef63 = t577;
    *(uint8_t*)0x7fff001fef62 = t578;
    *(uint8_t*)0x7fff001fef61 = t579;
    *(uint64_t*)0x7fff001fef60 = v7062;

    // 0x141e75bf2: mov qword ptr [r8 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t580;
    *(uint8_t*)0x7fff001fef96 = t581;
    *(uint8_t*)0x7fff001fef95 = t582;
    *(uint8_t*)0x7fff001fef94 = t583;
    *(uint8_t*)0x7fff001fef93 = t584;
    *(uint8_t*)0x7fff001fef92 = t585;
    *(uint8_t*)0x7fff001fef91 = t586;
    *(uint64_t*)0x7fff001fef90 = v7159;

    // 0x141e75c04: mov qword ptr [r8 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t587;
    *(uint8_t*)0x7fff001fef9e = t588;
    *(uint8_t*)0x7fff001fef9d = t589;
    *(uint8_t*)0x7fff001fef9c = t590;
    *(uint8_t*)0x7fff001fef9b = t591;
    *(uint8_t*)0x7fff001fef9a = t592;
    *(uint8_t*)0x7fff001fef99 = t593;
    *(uint64_t*)0x7fff001fef98 = v7182;

    // 0x141e75c78: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t594;
    *(uint8_t*)0x7fff001fefb6 = t595;
    *(uint8_t*)0x7fff001fefb5 = t596;
    *(uint8_t*)0x7fff001fefb4 = t597;
    *(uint8_t*)0x7fff001fefb3 = t598;
    *(uint8_t*)0x7fff001fefb2 = t599;
    *(uint8_t*)0x7fff001fefb1 = t600;
    *(uint64_t*)0x7fff001fefb0 = v7307;

    // 0x141e75d5c: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7547;

    // 0x141e75d76: mov qword ptr [r14 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7580;

    // 0x140cffa2b: push rbp
    *(uint8_t*)0x7fff001fee37 = t601;
    *(uint8_t*)0x7fff001fee36 = t602;
    *(uint8_t*)0x7fff001fee35 = t603;
    *(uint8_t*)0x7fff001fee34 = t604;
    *(uint8_t*)0x7fff001fee33 = t605;
    *(uint8_t*)0x7fff001fee32 = t606;
    *(uint8_t*)0x7fff001fee31 = t607;
    *(uint64_t*)0x7fff001fee30 = v7807;

    // 0x140cffa46: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x57;
    *(uint8_t*)0x7fff001feda6 = 0x1a;
    *(uint8_t*)0x7fff001feda5 = 0x48;
    *(uint8_t*)0x7fff001feda4 = 0x8;
    *(uint8_t*)0x7fff001feda3 = 0xb6;
    *(uint8_t*)0x7fff001feda2 = 0xa3;
    *(uint8_t*)0x7fff001feda1 = 0x19;
    *(uint64_t*)0x7fff001feda0 = v7836;

    // 0x140cffa64: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x61515e94c417f3b;

    // 0x140cffa7a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x61515e94c417f3c;

    // 0x140cffa83: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7889;

    // 0x140cffab2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf1c7420aa9f5b24d;

    // 0x140cffab5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140cffac6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf1c7420aa9f5b24e;

    // 0x140cffacd: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7966;

    // 0x140cffae7: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cffb02: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8038;

    // 0x140cffb06: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cffb93: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140cffba4: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v8107;

    // 0x140cffbca: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v8203;

    // 0x140cffbdb: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140cffc20: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cffc2d: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140cffc7f: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x665da8b43e3f5d7d;

    // 0x140cffc93: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x665da8b43e3f5d7e;

    // 0x140cffca7: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v8524;

    // 0x140cffcb4: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v8441;

    // 0x140cffccb: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8520;

    // 0x140cffcdf: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8629;

    // 0x140cffcf0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8649;

    // 0x140cffd05: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t608;
    *(uint8_t*)0x7fff001fecfe = t609;
    *(uint8_t*)0x7fff001fecfd = t610;
    *(uint8_t*)0x7fff001fecfc = t611;
    *(uint8_t*)0x7fff001fecfb = t612;
    *(uint8_t*)0x7fff001fecfa = t613;
    *(uint8_t*)0x7fff001fecf9 = t614;
    *(uint64_t*)0x7fff001fecf8 = v8680;

    // 0x140cffd14: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t615;
    *(uint8_t*)0x7fff001fecd6 = t616;
    *(uint8_t*)0x7fff001fecd5 = t617;
    *(uint8_t*)0x7fff001fecd4 = t618;
    *(uint8_t*)0x7fff001fecd3 = t619;
    *(uint8_t*)0x7fff001fecd2 = t620;
    *(uint8_t*)0x7fff001fecd1 = t621;
    *(uint64_t*)0x7fff001fecd0 = v8699;

    // 0x140cffd1f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xfe;
    *(uint8_t*)0x7fff001fed56 = 0xa2;
    *(uint8_t*)0x7fff001fed55 = 0xd5;
    *(uint8_t*)0x7fff001fed54 = 0x3d;
    *(uint8_t*)0x7fff001fed53 = 0x91;
    *(uint8_t*)0x7fff001fed52 = 0xc8;
    *(uint8_t*)0x7fff001fed51 = 0x77;
    *(uint64_t*)0x7fff001fed50 = v8718;

    // 0x140cffd2b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t622;
    *(uint8_t*)0x7fff001fedce = t623;
    *(uint8_t*)0x7fff001fedcd = t624;
    *(uint8_t*)0x7fff001fedcc = t625;
    *(uint8_t*)0x7fff001fedcb = t626;
    *(uint8_t*)0x7fff001fedca = t627;
    *(uint8_t*)0x7fff001fedc9 = t628;
    *(uint64_t*)0x7fff001fedc8 = v8731;

    // 0x140cffd34: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t629;
    *(uint8_t*)0x7fff001fedf6 = t630;
    *(uint8_t*)0x7fff001fedf5 = t631;
    *(uint8_t*)0x7fff001fedf4 = t632;
    *(uint8_t*)0x7fff001fedf3 = t633;
    *(uint8_t*)0x7fff001fedf2 = t634;
    *(uint8_t*)0x7fff001fedf1 = t635;
    *(uint64_t*)0x7fff001fedf0 = v8744;

    // 0x140cffd3d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8757;

    // 0x140cffd46: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t636;
    *(uint8_t*)0x7fff001fecbe = t637;
    *(uint8_t*)0x7fff001fecbd = t638;
    *(uint8_t*)0x7fff001fecbc = t639;
    *(uint8_t*)0x7fff001fecbb = t640;
    *(uint8_t*)0x7fff001fecba = t641;
    *(uint8_t*)0x7fff001fecb9 = t642;
    *(uint64_t*)0x7fff001fecb8 = v8770;

    // 0x140cffd55: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t643;
    *(uint8_t*)0x7fff001fed8e = t644;
    *(uint8_t*)0x7fff001fed8d = t645;
    *(uint8_t*)0x7fff001fed8c = t646;
    *(uint8_t*)0x7fff001fed8b = t647;
    *(uint8_t*)0x7fff001fed8a = t648;
    *(uint8_t*)0x7fff001fed89 = t649;
    *(uint64_t*)0x7fff001fed88 = v8783;

    // 0x140cffd6c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t650;
    *(uint8_t*)0x7fff001fedc6 = t651;
    *(uint8_t*)0x7fff001fedc5 = t652;
    *(uint8_t*)0x7fff001fedc4 = t653;
    *(uint8_t*)0x7fff001fedc3 = t654;
    *(uint8_t*)0x7fff001fedc2 = t655;
    *(uint8_t*)0x7fff001fedc1 = t656;
    *(uint64_t*)0x7fff001fedc0 = v8798;

    // 0x140cffd78: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t657;
    *(uint8_t*)0x7fff001fecc6 = t658;
    *(uint8_t*)0x7fff001fecc5 = t659;
    *(uint8_t*)0x7fff001fecc4 = t660;
    *(uint8_t*)0x7fff001fecc3 = t661;
    *(uint8_t*)0x7fff001fecc2 = t662;
    *(uint8_t*)0x7fff001fecc1 = t663;
    *(uint64_t*)0x7fff001fecc0 = v8811;

    // 0x140cffd87: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8824;

    // 0x140cffd96: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8837;

    // 0x140cffda5: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8850;

    // 0x140cffdb4: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8863;

    // 0x140cffdc3: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t664;
    *(uint8_t*)0x7fff001fecce = t665;
    *(uint8_t*)0x7fff001feccd = t666;
    *(uint8_t*)0x7fff001feccc = t667;
    *(uint8_t*)0x7fff001feccb = t668;
    *(uint8_t*)0x7fff001fecca = t669;
    *(uint8_t*)0x7fff001fecc9 = t670;
    *(uint64_t*)0x7fff001fecc8 = v8876;

    // 0x140cffe0e: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v7797;

    // 0x140cffe5b: mov qword ptr [r12 + r14], r8
    *(uint64_t*)0x7fff001feca0 = v8891;

    // 0x140cffe6d: cmp r14d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cffe82: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cffeb2: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v8412;

    // 0x140cfff28: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cfff46: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cfff4c: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cfff75: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9464;

    // 0x140cfffa6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v9012;

    // 0x140cfffb0: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v9538;

    // 0x140cfffcc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x83;
    *(uint8_t*)0x7fff001fede6 = 0xb1;
    *(uint8_t*)0x7fff001fede5 = 0x5;
    *(uint8_t*)0x7fff001fede4 = 0x71;
    *(uint8_t*)0x7fff001fede3 = 0x33;
    *(uint8_t*)0x7fff001fede2 = 0x98;
    *(uint8_t*)0x7fff001fede1 = 0x28;
    *(uint64_t*)0x7fff001fede0 = v9569;

    // 0x140cfffff: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v9629;

    // 0x140d0000d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0xaf;
    *(uint8_t*)0x7fff001fed2e = 0xba;
    *(uint8_t*)0x7fff001fed2d = 0x59;
    *(uint8_t*)0x7fff001fed2c = 0xde;
    *(uint8_t*)0x7fff001fed2b = 0x78;
    *(uint8_t*)0x7fff001fed2a = 0x70;
    *(uint8_t*)0x7fff001fed29 = 0x73;
    *(uint64_t*)0x7fff001fed28 = v9656;

    // 0x140d00087: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v9794;

    // 0x140d00135: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x4;
    *(uint8_t*)0x7fff001fed39 = 0xea;
    *(uint64_t*)0x7fff001fed38 = v9982;

    // 0x140d001ab: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x2a;
    *(uint8_t*)0x7fff001fed7e = 0xe7;
    *(uint8_t*)0x7fff001fed7d = 0xe1;
    *(uint8_t*)0x7fff001fed7c = 0xd0;
    *(uint32_t*)0x7fff001fed7c = 0x2ae7e1d0;

    // 0x140d001b5: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10140;

    // 0x140d001bf: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x3c;
    *(uint8_t*)0x7fff001fed06 = 0x32;
    *(uint8_t*)0x7fff001fed05 = 0x30;
    *(uint8_t*)0x7fff001fed04 = 0xfc;
    *(uint8_t*)0x7fff001fed03 = 0x53;
    *(uint8_t*)0x7fff001fed02 = 0x4d;
    *(uint8_t*)0x7fff001fed01 = 0x63;
    *(uint64_t*)0x7fff001fed00 = v10155;

    // 0x140d001e8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10206;

    // 0x140d0021e: mov qword ptr [rcx + r13], rbx
    *(uint64_t*)0x7fff001feca0 = v9471;

    // 0x140d0023f: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10306;

    // 0x140d0028c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe477451addbb8569;

    // 0x140d00293: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10417;

    // 0x140d002cf: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10476;

    // 0x140d003b1: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10738;

    // 0x140d003d1: and ecx, r10d
    *(bytes<0>*)<sym> = t671;

    // 0x140d003d7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t672;
    *(uint8_t*)0x7fff001fed9e = t673;
    *(uint8_t*)0x7fff001fed9d = t674;
    *(uint8_t*)0x7fff001fed9c = t675;
    *(uint8_t*)0x7fff001fed9b = t676;
    *(uint8_t*)0x7fff001fed9a = t677;
    *(uint8_t*)0x7fff001fed99 = t678;
    *(uint64_t*)0x7fff001fed98 = v10782;

    // 0x140d0040d: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t679;
    *(uint8_t*)0x7fff001fed0e = t680;
    *(uint8_t*)0x7fff001fed0d = t681;
    *(uint8_t*)0x7fff001fed0c = t682;
    *(uint8_t*)0x7fff001fed0b = t683;
    *(uint8_t*)0x7fff001fed0a = t684;
    *(uint8_t*)0x7fff001fed09 = t685;
    *(uint64_t*)0x7fff001fed08 = v10853;

    // 0x140d004a2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11034;

    // 0x140d004bd: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140d004ce: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9297;

    // 0x140d00504: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140d00544: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140d00687: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11292;

    // 0x140d006b1: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11652;

    // 0x140d006f9: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x92;
    *(uint8_t*)0x7fff001fedbe = 0x6b;
    *(uint8_t*)0x7fff001fedbd = 0xb3;
    *(uint8_t*)0x7fff001fedbc = 0x69;
    *(uint8_t*)0x7fff001fedbb = 0xe5;
    *(uint8_t*)0x7fff001fedba = 0x68;
    *(uint8_t*)0x7fff001fedb9 = 0xa9;
    *(uint64_t*)0x7fff001fedb8 = v11740;

    // 0x140d0072a: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11687;

    // 0x140d00731: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t686;
    *(uint8_t*)0x7fff001fedd6 = t687;
    *(uint8_t*)0x7fff001fedd5 = t688;
    *(uint8_t*)0x7fff001fedd4 = t689;
    *(uint8_t*)0x7fff001fedd3 = t690;
    *(uint8_t*)0x7fff001fedd2 = t691;
    *(uint8_t*)0x7fff001fedd1 = t692;
    *(uint64_t*)0x7fff001fedd0 = v11835;

    // 0x140d007e4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12018;

    // 0x140d00826: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t693;
    *(uint8_t*)0x7fff001fedc6 = t694;
    *(uint8_t*)0x7fff001fedc5 = t695;
    *(uint8_t*)0x7fff001fedc4 = t696;
    *(uint8_t*)0x7fff001fedc3 = t697;
    *(uint8_t*)0x7fff001fedc2 = t698;
    *(uint8_t*)0x7fff001fedc1 = t699;
    *(uint64_t*)0x7fff001fedc0 = v12134;

    // 0x140d0086d: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d00875: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d008ac: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d008b9: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d008c2: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d008cc: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0096a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t700;
    *(uint8_t*)0x7fff001fedf6 = t701;
    *(uint8_t*)0x7fff001fedf5 = t702;
    *(uint8_t*)0x7fff001fedf4 = t703;
    *(uint8_t*)0x7fff001fedf3 = t704;
    *(uint8_t*)0x7fff001fedf2 = t705;
    *(uint8_t*)0x7fff001fedf1 = t706;
    *(uint64_t*)0x7fff001fedf0 = v12643;

    // 0x140d009db: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x1;
    *(uint8_t*)0x7fff001fedca = 0x46;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v12782;

    // 0x140d009f1: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d009fa: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d00a34: cmp r12, r9
    *(bytes<0>*)<sym> = v12704;

    // 0x140d00a3a: cmp rdi, r9
    *(bytes<0>*)<sym> = v12746;

    // 0x140d00a8b: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d00a9e: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d00aa8: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d00ab2: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d00b18: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0xa9;
    *(uint8_t*)0x7fff001fedae = 0xd2;
    *(uint8_t*)0x7fff001fedad = 0x6;
    *(uint8_t*)0x7fff001fedac = 0x6f;
    *(uint8_t*)0x7fff001fedab = 0xa9;
    *(uint8_t*)0x7fff001fedaa = 0x82;
    *(uint8_t*)0x7fff001feda9 = 0xe2;
    *(uint64_t*)0x7fff001feda8 = v13261;

    // 0x140d00b58: cmp r13d, esi
    *(bytes<0>*)<sym> = 0xfa744d15;

    // 0x140d00b80: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x3f6fa24;

    // 0x140d00b8f: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xfc0905dc;

    // 0x140d00b9a: movdqu xmmword ptr [r9 + rax], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x140d00bf9: mov dword ptr [rcx + rax], r9d
    *(uint8_t*)0x7fff001feca3 = 0x2a;
    *(uint8_t*)0x7fff001feca2 = 0xe7;
    *(uint8_t*)0x7fff001feca1 = 0xe1;
    *(uint32_t*)0x7fff001feca0 = 0x2ae7e1d0;

    // 0x140d00cbc: mov qword ptr [r10 + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xea;
    *(uint64_t*)0x7fff001ff008 = v13777;

    // 0x140d00cd6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xef9c4db94f84866a;

    // 0x140d00cef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t707;
    *(uint8_t*)0x7fff001fedee = t708;
    *(uint8_t*)0x7fff001feded = t709;
    *(uint8_t*)0x7fff001fedec = t710;
    *(uint8_t*)0x7fff001fedeb = t711;
    *(uint8_t*)0x7fff001fedea = t712;
    *(uint8_t*)0x7fff001fede9 = t713;
    *(uint64_t*)0x7fff001fede8 = v13831;

    // 0x140d00cfa: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t707;
    *(uint8_t*)0x7fff001fee46 = t708;
    *(uint8_t*)0x7fff001fee45 = t709;
    *(uint8_t*)0x7fff001fee44 = t710;
    *(uint8_t*)0x7fff001fee43 = t711;
    *(uint8_t*)0x7fff001fee42 = t712;
    *(uint8_t*)0x7fff001fee41 = t713;
    *(uint64_t*)0x7fff001fee40 = v13831;

    // 0x140d00d01: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t714;
    *(uint8_t*)0x7fff001fee4e = t715;
    *(uint8_t*)0x7fff001fee4d = t716;
    *(uint8_t*)0x7fff001fee4c = t717;
    *(uint8_t*)0x7fff001fee4b = t718;
    *(uint8_t*)0x7fff001fee4a = t719;
    *(uint8_t*)0x7fff001fee49 = t720;
    *(uint64_t*)0x7fff001fee48 = v13857;

    // 0x140d00d09: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t721;
    *(uint8_t*)0x7fff001fee76 = t722;
    *(uint8_t*)0x7fff001fee75 = t723;
    *(uint8_t*)0x7fff001fee74 = t724;
    *(uint8_t*)0x7fff001fee73 = t725;
    *(uint8_t*)0x7fff001fee72 = t726;
    *(uint8_t*)0x7fff001fee71 = t727;
    *(uint64_t*)0x7fff001fee70 = v13870;

    // 0x140d00d31: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xd6;
    *(uint8_t*)0x7fff001fedb6 = 0x85;
    *(uint8_t*)0x7fff001fedb5 = 0x8d;
    *(uint8_t*)0x7fff001fedb4 = 0x9f;
    *(uint8_t*)0x7fff001fedb3 = 0x11;
    *(uint8_t*)0x7fff001fedb2 = 0x46;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v13241;

    // 0x140d00d45: mov qword ptr [rdx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t728;
    *(uint8_t*)0x7fff001feece = t729;
    *(uint8_t*)0x7fff001feecd = t730;
    *(uint8_t*)0x7fff001feecc = t731;
    *(uint8_t*)0x7fff001feecb = t732;
    *(uint8_t*)0x7fff001feeca = t733;
    *(uint8_t*)0x7fff001feec9 = t734;
    *(uint64_t*)0x7fff001feec8 = v13964;

    // 0x140d00dba: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0xc;
    *(uint8_t*)0x7fff001fee0e = 0xdf;
    *(uint8_t*)0x7fff001fee0d = 0xd5;
    *(uint8_t*)0x7fff001fee0c = 0xcb;
    *(uint8_t*)0x7fff001fee0b = 0x62;
    *(uint8_t*)0x7fff001fee0a = 0x2b;
    *(uint8_t*)0x7fff001fee09 = 0x69;
    *(uint64_t*)0x7fff001fee08 = v14069;

    // 0x140d00e29: mov qword ptr [rax + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t735;
    *(uint8_t*)0x7fff001feeee = t736;
    *(uint8_t*)0x7fff001feeed = t737;
    *(uint8_t*)0x7fff001feeec = t738;
    *(uint8_t*)0x7fff001feeeb = t739;
    *(uint8_t*)0x7fff001feeea = t740;
    *(uint8_t*)0x7fff001feee9 = t741;
    *(uint64_t*)0x7fff001feee8 = v14185;

    // 0x140d00e4e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14241;

    // 0x140d00e83: mov qword ptr [rax + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t742;
    *(uint8_t*)0x7fff001fef2e = t743;
    *(uint8_t*)0x7fff001fef2d = t744;
    *(uint8_t*)0x7fff001fef2c = t745;
    *(uint8_t*)0x7fff001fef2b = t746;
    *(uint8_t*)0x7fff001fef2a = t747;
    *(uint8_t*)0x7fff001fef29 = t748;
    *(uint64_t*)0x7fff001fef28 = v14307;

    // 0x140d00ede: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t749;
    *(uint8_t*)0x7fff001fef36 = t750;
    *(uint8_t*)0x7fff001fef35 = t751;
    *(uint8_t*)0x7fff001fef34 = t752;
    *(uint8_t*)0x7fff001fef33 = t753;
    *(uint8_t*)0x7fff001fef32 = t754;
    *(uint8_t*)0x7fff001fef31 = t755;
    *(uint64_t*)0x7fff001fef30 = v14456;

    // 0x140d00f08: mov qword ptr [r13 + 0x108], r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v14491;

    // 0x140d00f81: mov qword ptr [r13 + 0x128], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14605;

    // 0x140d00f94: mov qword ptr [r13 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t756;
    *(uint8_t*)0x7fff001fef96 = t757;
    *(uint8_t*)0x7fff001fef95 = t758;
    *(uint8_t*)0x7fff001fef94 = t759;
    *(uint8_t*)0x7fff001fef93 = t760;
    *(uint8_t*)0x7fff001fef92 = t761;
    *(uint8_t*)0x7fff001fef91 = t762;
    *(uint64_t*)0x7fff001fef90 = v14628;

    // 0x140d00ff1: mov qword ptr [r13 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v14745;

    // 0x140d00ff8: mov qword ptr [r13 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v14753;

    // 0x140d010d9: mov qword ptr [r13 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t763;
    *(uint8_t*)0x7fff001fefb6 = t764;
    *(uint8_t*)0x7fff001fefb5 = t765;
    *(uint8_t*)0x7fff001fefb4 = t766;
    *(uint8_t*)0x7fff001fefb3 = t767;
    *(uint8_t*)0x7fff001fefb2 = t768;
    *(uint8_t*)0x7fff001fefb1 = t769;
    *(uint64_t*)0x7fff001fefb0 = v15020;

    // 0x140d01130: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t770;
    *(uint8_t*)0x7fff001fefde = t771;
    *(uint8_t*)0x7fff001fefdd = t772;
    *(uint8_t*)0x7fff001fefdc = t773;
    *(uint8_t*)0x7fff001fefdb = t774;
    *(uint8_t*)0x7fff001fefda = t775;
    *(uint8_t*)0x7fff001fefd9 = t776;
    *(uint64_t*)0x7fff001fefd8 = v15121;

    // 0x140429f97: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x140429f9c;

    // 0x140429fa4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x140429fa8;

    // 0x14004ea0f: push r15
    *(uint8_t*)0x7fff001feff7 = t777;
    *(uint8_t*)0x7fff001feff6 = t778;
    *(uint8_t*)0x7fff001feff5 = t779;
    *(uint8_t*)0x7fff001feff4 = t780;
    *(uint8_t*)0x7fff001feff3 = t781;
    *(uint8_t*)0x7fff001feff2 = t782;
    *(uint8_t*)0x7fff001feff1 = t783;
    *(uint64_t*)0x7fff001feff0 = v15364;

    // 0x14004ea11: push r14
    *(uint8_t*)0x7fff001fefef = t784;
    *(uint8_t*)0x7fff001fefee = t785;
    *(uint8_t*)0x7fff001fefed = t786;
    *(uint8_t*)0x7fff001fefec = t787;
    *(uint8_t*)0x7fff001fefeb = t788;
    *(uint8_t*)0x7fff001fefea = t789;
    *(uint8_t*)0x7fff001fefe9 = t790;
    *(uint64_t*)0x7fff001fefe8 = v15340;

    // 0x14004ea13: push r13
    *(uint8_t*)0x7fff001fefe7 = t791;
    *(uint8_t*)0x7fff001fefe6 = t792;
    *(uint8_t*)0x7fff001fefe5 = t793;
    *(uint8_t*)0x7fff001fefe4 = t794;
    *(uint8_t*)0x7fff001fefe3 = t795;
    *(uint8_t*)0x7fff001fefe2 = t796;
    *(uint8_t*)0x7fff001fefe1 = t797;
    *(uint64_t*)0x7fff001fefe0 = v15362;

    // 0x14004ea15: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v15338;

    // 0x14004ea17: push rsi
    *(uint8_t*)0x7fff001fefd7 = t798;
    *(uint8_t*)0x7fff001fefd6 = t799;
    *(uint8_t*)0x7fff001fefd5 = t800;
    *(uint8_t*)0x7fff001fefd4 = t801;
    *(uint8_t*)0x7fff001fefd3 = t802;
    *(uint8_t*)0x7fff001fefd2 = t803;
    *(uint8_t*)0x7fff001fefd1 = t804;
    *(uint64_t*)0x7fff001fefd0 = v15348;

    // 0x14004ea18: push rdi
    *(uint8_t*)0x7fff001fefcf = t805;
    *(uint8_t*)0x7fff001fefce = t806;
    *(uint8_t*)0x7fff001fefcd = t807;
    *(uint8_t*)0x7fff001fefcc = t808;
    *(uint8_t*)0x7fff001fefcb = t809;
    *(uint8_t*)0x7fff001fefca = t810;
    *(uint8_t*)0x7fff001fefc9 = t811;
    *(uint64_t*)0x7fff001fefc8 = v15380;

    // 0x14004ea19: push rbp
    *(uint8_t*)0x7fff001fefc7 = t812;
    *(uint8_t*)0x7fff001fefc6 = t813;
    *(uint8_t*)0x7fff001fefc5 = t814;
    *(uint8_t*)0x7fff001fefc4 = t815;
    *(uint8_t*)0x7fff001fefc3 = t816;
    *(uint8_t*)0x7fff001fefc2 = t817;
    *(uint8_t*)0x7fff001fefc1 = t818;
    *(uint64_t*)0x7fff001fefc0 = v15370;

    // 0x14004ea1a: push rbx
    *(uint8_t*)0x7fff001fefbf = t819;
    *(uint8_t*)0x7fff001fefbe = t820;
    *(uint8_t*)0x7fff001fefbd = t821;
    *(uint8_t*)0x7fff001fefbc = t822;
    *(uint8_t*)0x7fff001fefbb = t823;
    *(uint8_t*)0x7fff001fefba = t824;
    *(uint8_t*)0x7fff001fefb9 = t825;
    *(uint64_t*)0x7fff001fefb8 = v15378;

    // 0x14004ea6c: test rdx, rdx
    *(bytes<0>*)<sym> = v15384;

    // 0x14004ea95: mov qword ptr [rsp + 0x28], rbx
    *(uint8_t*)0x7fff001fefaf = t826;
    *(uint8_t*)0x7fff001fefae = t827;
    *(uint8_t*)0x7fff001fefad = t828;
    *(uint8_t*)0x7fff001fefac = t829;
    *(uint8_t*)0x7fff001fefab = t830;
    *(uint8_t*)0x7fff001fefaa = t831;
    *(uint8_t*)0x7fff001fefa9 = t832;
    *(uint64_t*)0x7fff001fefa8 = v15562;

    // 0x14004ea9d: cmp rbx, rsi
    *(bytes<0>*)<sym> = t833;

    // 0x14004ead0: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefb7 = t834;
    *(uint8_t*)0x7fff001fefb6 = t835;
    *(uint8_t*)0x7fff001fefb5 = t836;
    *(uint8_t*)0x7fff001fefb4 = t837;
    *(uint8_t*)0x7fff001fefb3 = t838;
    *(uint8_t*)0x7fff001fefb2 = t839;
    *(uint8_t*)0x7fff001fefb1 = t840;
    *(uint64_t*)0x7fff001fefb0 = v15627;

    // 0x14004eb26: cmp qword ptr [rbx + 8], rsi
    *(bytes<0>*)<sym> = t833;

    // 0x14004eb89: imul ecx, dword ptr [rsp + 0x28], 0x725ec43e
    *(bytes<0>*)<sym> = t841;

    // 0x14004eb91: xor ecx, 0x6e38c555
    *(bytes<0>*)<sym> = t842;
```
