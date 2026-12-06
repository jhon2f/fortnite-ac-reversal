# Devirtualized pseudocode — chain driver_1403ceba8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ceba8` |
| seed | `0x559b4944511a05aa` |
| insns_emulated | `2590` |
| expected_insns | `922` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14049420b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2306 |
| raw mem_writes | 2475 |
| stmts after lifting | 4781 |
| constant-only writes before fold | 2750 |
| constant-only writes after fold  | 2750 |
| byte-stores coalesced | 254 |
| stmts killed by DCE | 2086 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0b0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3562 + v3405)
    t2 = (v3673 - v3665)
    t3 = (v3683 + v3675)
    t4 = (v3713 + v3665)
    t5 = concat(extract<63:8>(v3717), 0x0)
    t6 = (v5240 ^ v5236)
    t7 = (v5242 * v5236)
    t8 = (v5253 >> 0x3c)
    t9 = (v5262 >> 0x20)
   t10 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
   t11 = (v5271 ^ v5249)
   t12 = (v5288 * v5236)
   t13 = (v5301 ^ v5299)
   t14 = (v5303 * v5299)
   t15 = (v5314 >> 0x3c)
   t16 = (v5323 >> 0x20)
   t17 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
   t18 = (v5332 ^ v5310)
   t19 = (v5339 * v5299)
   t20 = (v5295 ^ v5346)
   t21 = (v5357 ^ v5350)
   t22 = (v5368 ^ v5366)
   t23 = (v5370 * v5366)
   t24 = (v5381 >> 0x3c)
   t25 = (v5390 >> 0x20)
   t26 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t27 = (v5399 ^ v5377)
   t28 = (v5406 * v5366)
   t29 = (v5413 ^ v5346)
   t30 = (v5426 ^ v5424)
   t31 = (v5428 * v5424)
   t32 = (v5439 >> 0x3c)
   t33 = (v5448 >> 0x20)
   t34 = (v5450 >> (zext<64>(extract<7:0>(v5441)) & 0x3f))
   t35 = (v5464 ^ v5417)
   t36 = (v5466 | v5359)
   t37 = (v5457 ^ v5435)
   t38 = (v5480 * v5424)
   t39 = (v5487 ^ v5346)
   t40 = (v5498 ^ v5491)
   t41 = (v5500 | v5473)
   t42 = concat(0x0, ((v5584 == 1) ? 0x1 : 0x0))
   t43 = (v5238 ^ v5590)
   t44 = (v5592 * v5590)
   t45 = (v5603 >> 0x3c)
   t46 = (v5612 >> 0x20)
   t47 = (v5614 >> (zext<64>(extract<7:0>(v5605)) & 0x3f))
   t48 = (v5621 ^ v5599)
   t49 = (v5635 * v5590)
   t50 = (v5642 ^ v5346)
   t51 = (v5646 - v4793)
   t52 = (v5685 + v5677)
   t53 = (v5773 * v5775)
   t54 = (v5781 * v5775)
   t55 = (v5809 - v5801)
   t56 = (v5787 - v5825)
   t57 = (v5849 - v5801)
   t58 = (v5880 + v5872)
   t59 = (v5777 - v5801)
   t60 = (v5783 - v5801)
   t61 = (v6227 & 0xffffffffffffff00)
   t62 = (v6236 | v6229)
   t63 = (v6260 | v6229)
   t64 = (v6269 * v6262)
   t65 = (v6293 - v6295)
   t66 = (v6271 - v6238)
   t67 = (v6382 - v6238)
   t68 = (v6384 - v6378)
   t69 = (v6415 + v6295)
   t70 = (v6473 + v6238)
   t71 = (v6578 & v6576)
   t72 = (v6566 & v6576)
   t73 = (v6555 >> 0x25)
   t74 = zext<?>(v6610)
   t75 = zext<?>(v6626)
   t76 = zext<?>(v6650)
   t77 = (v6651 << 0x25)
   t78 = (v6673 - v6666)
   t79 = (v6683 + v6666)
   t80 = (v6708 - v6745)
   t81 = (v6772 + v6764)
   t82 = (v6719 - v6786)
   t83 = concat(extract<63:8>(v7063), 0x0)
   t84 = (v7061 - v7067)
   t85 = (v7095 + v7067)
   t86 = (v7118 - v7120)
   t87 = (v9433 ^ v9431)
   t88 = (v9435 * v9431)
   t89 = (v9446 >> 0x3c)
   t90 = (v9455 >> 0x20)
   t91 = (v9457 >> (zext<64>(extract<7:0>(v9448)) & 0x3f))
   t92 = (v9464 ^ v9442)
   t93 = (v9480 ^ v9478)
   t94 = (v9482 * v9478)
   t95 = (v9493 >> 0x3c)
   t96 = (v9502 >> 0x20)
   t97 = (v9504 >> (zext<64>(extract<7:0>(v9495)) & 0x3f))
   t98 = (v9471 * v9431)
   t99 = (v9511 ^ v9489)
  t100 = (v9522 * v9478)
  t101 = (v9518 ^ v9529)
  t102 = (v9542 ^ v9540)
  t103 = (v9546 * v9540)
  t104 = (v9557 >> 0x3c)
  t105 = (v9566 >> 0x20)
  t106 = (v9568 >> (zext<64>(extract<7:0>(v9559)) & 0x3f))
  t107 = (v9582 + v9533)
  t108 = (v9575 ^ v9553)
  t109 = (v9592 * v9540)
  t110 = (v9599 ^ v9529)
  t111 = (v9610 ^ v9603)
  t112 = (v9621 ^ v9619)
  t113 = (v9634 * v9619)
  t114 = (v9645 >> 0x3c)
  t115 = (v9654 >> 0x20)
  t116 = (v9656 >> (zext<64>(extract<7:0>(v9647)) & 0x3f))
  t117 = (v9663 ^ v9641)
  t118 = (v9670 * v9619)
  t119 = (v9677 ^ v9529)
  t120 = (v9688 ^ v9681)
  t121 = (v9690 | v9612)
  t122 = concat(0x0, ((v9709 == 1) ? 0x1 : 0x0))
  t123 = (v9715 ^ v9713)
  t124 = (v9717 * v9713)
  t125 = (v9728 >> 0x3c)
  t126 = (v9737 >> 0x20)
  t127 = (v9739 >> (zext<64>(extract<7:0>(v9730)) & 0x3f))
  t128 = (v9746 ^ v9724)
  t129 = (v9753 * v9713)
  t130 = (v9760 ^ v9529)
  t131 = concat(0x0, ((v9786 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v9834)
  t133 = (v9835 * v9584)
  t134 = (v10037 - v9842)
  t135 = concat(extract<63:8>(v9544), 0x0)
  t136 = (v10047 + v9842)
  t137 = (v10268 - v10260)
  t138 = (v10278 + v10270)
  t139 = (v10500 - v10292)
  t140 = (v10691 - v10292)
  t141 = (v10714 + v10706)
  t142 = (v11010 - v11002)
  t143 = (v11176 - v10292)
  t144 = (v11215 + v11207)
  t145 = (v11002 + v8797)
  t146 = (v11241 + v11233)
  t147 = (v11302 - v11304)
  t148 = (v11324 - v11304)
  t149 = concat(extract<63:8>(v11374), 0x1)
  t150 = zext<?>(v11487)
  t151 = (v11538 - v11530)
  t152 = (v11560 - v11552)
  t153 = concat(extract<63:8>(v11374), 0x0)
  t154 = (v12136 + v11268)
  t155 = zext<?>(v12250)
  t156 = zext<?>(v12461)
  t157 = zext<?>(v12492)
  t158 = zext<?>(v12523)
  t159 = zext<?>(v12854)
  t160 = zext<?>(v12945)
  t161 = (v12998 + v12996)
  t162 = (v13019 + v12996)
  t163 = (v13000 + 0x140003dc3)
  t164 = (v13048 + v13040)
  t165 = concat(v12504, v12505, v12506, v12507, v12508, v12509, v12510, v12511)
  t166 = concat(0x0, (((~(v13113) & ~(v13117)) == 1) ? 0x1 : 0x0))
  t167 = (v13132 ^ v13086)
  t168 = (v13143 + v13134)
  t169 = (v13159 + v13151)
  t170 = (v13161 * v13119)
  t171 = (v13184 & v13084)
  t172 = (v13193 >> 0x27)
  t173 = (v13206 * v13204)
  t174 = extract<127:64>((zext<?>(v13206) * 0xf3e2118000000000))
  t175 = zext<?>(v13215)
  t176 = zext<?>(v13220)
  t177 = zext<?>(v13229)
  t178 = zext<?>(v13232)
  t179 = (v13242 * v13240)
  t180 = extract<127:64>((zext<?>(v13242) * 0xe08e0de8c5e7c423))
  t181 = zext<?>(v13249)
  t182 = zext<?>(v13258)
  t183 = (v13244 + v13213)
  t184 = zext<?>(v13277)
  t185 = (v13267 + v13275)
  t186 = (v13275 & v13267)
  t187 = (v13290 + v13290)
  t188 = (v13286 - v13297)
  t189 = zext<?>(v13315)
  t190 = (v13323 >> 0x28)
  t191 = zext<?>(v13332)
  t192 = (v13340 & v13288)
  t193 = (v13305 & v13288)
  t194 = (v13267 >> 0x27)
  t195 = zext<?>(v13363)
  t196 = (v13307 & v13288)
  t197 = concat(0x0, (((~(v13387) & ~(v13391)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v13395)
  t199 = zext<?>(v13411)
  t200 = zext<?>(v13422)
  t201 = zext<?>(v13431)
  t202 = (v13432 << 0x28)
  t203 = (v13440 | v13371)
  t204 = concat(0x0, (((~(v13835) & ~(v13839)) == 1) ? 0x1 : 0x0))
  t205 = (v13845 ^ v13843)
  t206 = (v13847 * v13843)
  t207 = (v13858 >> 0x3c)
  t208 = (v13867 >> 0x20)
  t209 = (v13869 >> (zext<64>(extract<7:0>(v13860)) & 0x3f))
  t210 = (v13876 ^ v13854)
  t211 = (v13883 * v13843)
  t212 = (v13896 ^ v13894)
  t213 = (v13900 * v13894)
  t214 = (v13911 >> 0x3c)
  t215 = (v13920 >> 0x20)
  t216 = (v13922 >> (zext<64>(extract<7:0>(v13913)) & 0x3f))
  t217 = (v13929 ^ v13907)
  t218 = (v13936 * v13894)
  t219 = (v13943 ^ v13890)
  t220 = (v13954 ^ v13947)
  t221 = (v13965 ^ v13963)
  t222 = (v13967 * v13963)
  t223 = (v13978 >> 0x3c)
  t224 = (v13987 >> 0x20)
  t225 = (v13989 >> (zext<64>(extract<7:0>(v13980)) & 0x3f))
  t226 = (v13996 ^ v13974)
  t227 = (v14003 * v13963)
  t228 = (v14010 ^ v13890)
  t229 = (v14023 ^ v14021)
  t230 = (v14036 * v14021)
  t231 = (v14047 >> 0x3c)
  t232 = (v14056 >> 0x20)
  t233 = (v14058 >> (zext<64>(extract<7:0>(v14049)) & 0x3f))
  t234 = (v14072 ^ v14014)
  t235 = (v14074 | v13956)
  t236 = (v14065 ^ v14043)
  t237 = (v14088 * v14021)
  t238 = (v14095 ^ v13890)
  t239 = (v14106 ^ v14099)
  t240 = zext<?>(v14117)
  t241 = zext<?>(v14120)
  t242 = (v14152 * v14121)
  t243 = (v14108 | v14081)
  t244 = concat(0x0, ((v14176 == 1) ? 0x1 : 0x0))
  t245 = (v13898 ^ v14182)
  t246 = (v14184 * v14182)
  t247 = (v14195 >> 0x3c)
  t248 = (v14204 >> 0x20)
  t249 = (v14206 >> (zext<64>(extract<7:0>(v14197)) & 0x3f))
  t250 = zext<?>(v14220)
  t251 = (v14213 ^ v14191)
  t252 = (v14239 * v14182)
  t253 = (v14246 ^ v13890)
  t254 = (v14276 - v14268)
  t255 = (v14286 + v14278)
  t256 = (v14288 * v14221)
  t257 = concat(0x0, (((~(v14311) & ~(v14315)) == 1) ? 0x1 : 0x0))
  t258 = (v14296 + v14268)
  t259 = (v14329 ^ v14327)
  t260 = (v14331 * v14327)
  t261 = (v14342 >> 0x3c)
  t262 = (v14351 >> 0x20)
  t263 = (v14353 >> (zext<64>(extract<7:0>(v14344)) & 0x3f))
  t264 = (v14369 ^ v14367)
  t265 = (v14371 * v14367)
  t266 = (v14382 >> 0x3c)
  t267 = (v14391 >> 0x20)
  t268 = (v14393 >> (zext<64>(extract<7:0>(v14384)) & 0x3f))
  t269 = (v14360 ^ v14338)
  t270 = (v14407 * v14327)
  t271 = (v14400 ^ v14378)
  t272 = (v14418 * v14367)
  t273 = (v14414 ^ v14425)
  t274 = (v14436 ^ v14429)
  t275 = (v14447 ^ v14445)
  t276 = (v14449 * v14445)
  t277 = (v14460 >> 0x3c)
  t278 = (v14469 >> 0x20)
  t279 = (v14471 >> (zext<64>(extract<7:0>(v14462)) & 0x3f))
  t280 = (v14478 ^ v14456)
  t281 = (v14485 * v14445)
  t282 = (v14492 ^ v14425)
  t283 = (v14503 ^ v14496)
  t284 = zext<?>(v14512)
  t285 = zext<?>(v14515)
  t286 = zext<?>(v14524)
  t287 = (v14538 - v14319)
  t288 = (v14540 * v14525)
  t289 = (v14505 | v14438)
  t290 = concat(extract<63:8>(v14378), ((v14559 == 1) ? 0x1 : 0x0))
  t291 = (v14565 ^ v14563)
  t292 = (v14578 * v14563)
  t293 = (v14589 >> 0x3c)
  t294 = (v14598 >> 0x20)
  t295 = (v14600 >> (zext<64>(extract<7:0>(v14591)) & 0x3f))
  t296 = (v14607 ^ v14585)
  t297 = (v14724 * v14563)
  t298 = concat(0x0, ((((~(v14311) & ~(v14315)) == 1) ? 0x1 : 0x0) & ((v14559 == 1) ? 0x1 : 0x0)))
  t299 = (v14731 ^ v14425)
  t300 = concat(0x0, ((v14757 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v14764)
  t302 = zext<?>(v14767)
  t303 = (v14790 ^ v14788)
  t304 = (v14792 * v14788)
  t305 = (v14803 >> 0x3c)
  t306 = (v14812 >> 0x20)
  t307 = (v14814 >> (zext<64>(extract<7:0>(v14805)) & 0x3f))
  t308 = (v14821 ^ v14799)
  t309 = (v14828 * v14788)
  t310 = (v14835 ^ v14425)
  t311 = (v14857 - v14319)
  t312 = (v14859 - v14552)
  t313 = (v14886 + v14867)
  t314 = (v14888 * v14775)
  t315 = zext<?>(v15161)
  t316 = concat(extract<63:8>(v15162), ((((~(v13113) & ~(v13117)) == 1) ? 0x1 : 0x0) & extract<7:0>(v14115)))
  t317 = (v14552 + v15155)
  t318 = (v15171 + v14319)
  t319 = (v15187 - v15179)
  t320 = zext<?>(v15198)
  t321 = (v15189 * v15199)
  t322 = (v15299 ^ v14115)
  t323 = (v15323 - v15303)
  t324 = (v15333 + v15325)
  t325 = (v15335 * v15343)
  t326 = (v15325 - v15345)
  t327 = (v15357 + v15349)
  t328 = (v15349 + v15292)
  t329 = (v15292 - v14319)
  t330 = (v15386 - v14552)
  t331 = (v15394 - v15155)
  t332 = (v15402 - v15212)
  t333 = (v15418 + v15410)
  t334 = (v15179 + v15321)
  t335 = (v15428 + v15212)
  t336 = (v15444 + v15436)
  t337 = (v15492 ^ v15301)
  t338 = (v15503 ^ v15301)
  t339 = zext<?>(v15523)
  t340 = concat(extract<63:8>(v15524), ~(extract<7:0>(v15494)))
  t341 = concat(extract<63:8>(v15524), (~(extract<7:0>(v15494)) | ((v13092 == 1) ? 0x1 : 0x0)))
  t342 = zext<?>(v15548)
  t343 = zext<?>(v15551)
  t344 = (v15539 * v15559)
  t345 = (v15602 - v15496)
  t346 = (v15612 + v15604)
  t347 = (v15622 + v15496)
  t348 = (v15614 * v15559)
  t349 = (v15624 + v15632)
  t350 = (v15655 - v15657)
  t351 = (v15659 * v15559)
  t352 = (v15667 + v15657)
  t353 = (v15690 | v14221)
  t354 = (v15701 * v15692)
  t355 = (v15713 + v15709)
  t356 = (v15715 * v15343)
  t357 = (v15709 - v15725)
  t358 = (v15729 + v15737)
  t359 = (v15739 * v15741)
  t360 = (v15729 - v15743)
  t361 = (v15755 + v15747)
  t362 = (v15757 * v15765)
  t363 = (v15765 | v15723)
  t364 = (v15792 | v15692)
  t365 = (v15799 | v15741)
  t366 = (v15806 * v15782)
  t367 = (v15836 - v15838)
  t368 = (v15848 + v15840)
  t369 = (v15850 * v15559)
  t370 = (v15862 + v15838)
  t371 = (v15864 + v15858)
  t372 = (v15891 + v14839)
  t373 = (v15893 * v15741)
  t374 = (v15378 - v15901)
  t375 = (v15915 + v15905)
  t376 = (v15345 + v15303)
  t377 = (v15925 + v15913)
  t378 = (v15941 + v15933)
  t379 = (v15974 + v14250)
  t380 = (v15976 * v14221)
  t381 = (v15990 + v15988)
  t382 = (v16000 + v15992)
  t383 = (v16002 + v15984)
  t384 = (v16029 * v15692)
  t385 = (v15747 - v15767)
  t386 = (v16035 + v16043)
  t387 = (v16031 + v15988)
  t388 = (v16057 + v15725)
  t389 = (v16065 + v15743)
  t390 = (v16073 + v15767)
  t391 = (v16097 + v16089)
  t392 = (v16099 + v15471)
  t393 = extract<63:56>(v2048)
  t394 = extract<55:48>(v2048)
  t395 = extract<47:40>(v2048)
  t396 = extract<39:32>(v2048)
  t397 = extract<31:24>(v2048)
  t398 = extract<23:16>(v2048)
  t399 = extract<15:8>(v2048)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2056)
  t422 = extract<55:48>(v2056)
  t423 = extract<47:40>(v2056)
  t424 = extract<39:32>(v2056)
  t425 = extract<31:24>(v2056)
  t426 = extract<23:16>(v2056)
  t427 = extract<15:8>(v2056)
  t428 = extract<63:56>(v2051)
  t429 = extract<55:48>(v2051)
  t430 = extract<47:40>(v2051)
  t431 = extract<39:32>(v2051)
  t432 = extract<31:24>(v2051)
  t433 = extract<23:16>(v2051)
  t434 = extract<15:8>(v2051)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2055)
  t443 = extract<55:48>(v2055)
  t444 = extract<47:40>(v2055)
  t445 = extract<39:32>(v2055)
  t446 = extract<31:24>(v2055)
  t447 = extract<23:16>(v2055)
  t448 = extract<15:8>(v2055)
  t449 = extract<63:56>(v2057)
  t450 = extract<55:48>(v2057)
  t451 = extract<47:40>(v2057)
  t452 = extract<39:32>(v2057)
  t453 = extract<31:24>(v2057)
  t454 = extract<23:16>(v2057)
  t455 = extract<15:8>(v2057)
  t456 = extract<63:56>(v2403)
  t457 = extract<55:48>(v2403)
  t458 = extract<47:40>(v2403)
  t459 = extract<39:32>(v2403)
  t460 = extract<31:24>(v2403)
  t461 = extract<23:16>(v2403)
  t462 = extract<15:8>(v2403)
  t463 = extract<63:56>(v2059)
  t464 = extract<55:48>(v2059)
  t465 = extract<47:40>(v2059)
  t466 = extract<39:32>(v2059)
  t467 = extract<31:24>(v2059)
  t468 = extract<23:16>(v2059)
  t469 = extract<15:8>(v2059)
  t470 = extract<63:56>(v2049)
  t471 = extract<55:48>(v2049)
  t472 = extract<47:40>(v2049)
  t473 = extract<39:32>(v2049)
  t474 = extract<31:24>(v2049)
  t475 = extract<23:16>(v2049)
  t476 = extract<15:8>(v2049)
  t477 = extract<63:56>(v3301)
  t478 = extract<55:48>(v3301)
  t479 = extract<47:40>(v3301)
  t480 = extract<39:32>(v3301)
  t481 = extract<31:24>(v3301)
  t482 = extract<23:16>(v3301)
  t483 = extract<15:8>(v3301)
  t484 = extract<63:56>(v3314)
  t485 = extract<55:48>(v3314)
  t486 = extract<47:40>(v3314)
  t487 = extract<39:32>(v3314)
  t488 = extract<31:24>(v3314)
  t489 = extract<23:16>(v3314)
  t490 = extract<15:8>(v3314)
  t491 = extract<63:56>(v3340)
  t492 = extract<55:48>(v3340)
  t493 = extract<47:40>(v3340)
  t494 = extract<39:32>(v3340)
  t495 = extract<31:24>(v3340)
  t496 = extract<23:16>(v3340)
  t497 = extract<15:8>(v3340)
  t498 = extract<63:56>(v3353)
  t499 = extract<55:48>(v3353)
  t500 = extract<47:40>(v3353)
  t501 = extract<39:32>(v3353)
  t502 = extract<31:24>(v3353)
  t503 = extract<23:16>(v3353)
  t504 = extract<15:8>(v3353)
  t505 = extract<63:56>(v3379)
  t506 = extract<55:48>(v3379)
  t507 = extract<47:40>(v3379)
  t508 = extract<39:32>(v3379)
  t509 = extract<31:24>(v3379)
  t510 = extract<23:16>(v3379)
  t511 = extract<15:8>(v3379)
  t512 = extract<63:56>(v3392)
  t513 = extract<55:48>(v3392)
  t514 = extract<47:40>(v3392)
  t515 = extract<39:32>(v3392)
  t516 = extract<31:24>(v3392)
  t517 = extract<23:16>(v3392)
  t518 = extract<15:8>(v3392)
  t519 = extract<63:56>(v3405)
  t520 = extract<55:48>(v3405)
  t521 = extract<47:40>(v3405)
  t522 = extract<39:32>(v3405)
  t523 = extract<31:24>(v3405)
  t524 = extract<23:16>(v3405)
  t525 = extract<15:8>(v3405)
  t526 = extract<63:56>(v3418)
  t527 = extract<55:48>(v3418)
  t528 = extract<47:40>(v3418)
  t529 = extract<39:32>(v3418)
  t530 = extract<31:24>(v3418)
  t531 = extract<23:16>(v3418)
  t532 = extract<15:8>(v3418)
  t533 = extract<63:56>(v3431)
  t534 = extract<55:48>(v3431)
  t535 = extract<47:40>(v3431)
  t536 = extract<39:32>(v3431)
  t537 = extract<31:24>(v3431)
  t538 = extract<23:16>(v3431)
  t539 = extract<15:8>(v3431)
  t540 = extract<63:56>(v3444)
  t541 = extract<55:48>(v3444)
  t542 = extract<47:40>(v3444)
  t543 = extract<39:32>(v3444)
  t544 = extract<31:24>(v3444)
  t545 = extract<23:16>(v3444)
  t546 = extract<15:8>(v3444)
  t547 = extract<63:56>(v6036)
  t548 = extract<55:48>(v6036)
  t549 = extract<47:40>(v6036)
  t550 = extract<39:32>(v6036)
  t551 = extract<31:24>(v6036)
  t552 = extract<23:16>(v6036)
  t553 = extract<15:8>(v6036)
  t554 = extract<63:56>(v6419)
  t555 = extract<55:48>(v6419)
  t556 = extract<47:40>(v6419)
  t557 = extract<39:32>(v6419)
  t558 = extract<31:24>(v6419)
  t559 = extract<23:16>(v6419)
  t560 = extract<15:8>(v6419)
  t561 = extract<63:56>(v6481)
  t562 = extract<55:48>(v6481)
  t563 = extract<47:40>(v6481)
  t564 = extract<39:32>(v6481)
  t565 = extract<31:24>(v6481)
  t566 = extract<23:16>(v6481)
  t567 = extract<15:8>(v6481)
  t568 = extract<31:0>(v6601)
  t569 = (v6587 - v6580)
  t570 = (extract<31:0>(v6601) + zext<?>(v6620))
  t571 = (v6626 - (v6610 + zext<?>(v6644)))
  t572 = extract<63:56>(v6687)
  t573 = extract<55:48>(v6687)
  t574 = extract<47:40>(v6687)
  t575 = extract<39:32>(v6687)
  t576 = extract<31:24>(v6687)
  t577 = extract<23:16>(v6687)
  t578 = extract<15:8>(v6687)
  t579 = extract<63:56>(v6745)
  t580 = extract<55:48>(v6745)
  t581 = extract<47:40>(v6745)
  t582 = extract<39:32>(v6745)
  t583 = extract<31:24>(v6745)
  t584 = extract<23:16>(v6745)
  t585 = extract<15:8>(v6745)
  t586 = extract<63:56>(v6794)
  t587 = extract<55:48>(v6794)
  t588 = extract<47:40>(v6794)
  t589 = extract<39:32>(v6794)
  t590 = extract<31:24>(v6794)
  t591 = extract<23:16>(v6794)
  t592 = extract<15:8>(v6794)
  t593 = extract<63:56>(v7099)
  t594 = extract<55:48>(v7099)
  t595 = extract<47:40>(v7099)
  t596 = extract<39:32>(v7099)
  t597 = extract<31:24>(v7099)
  t598 = extract<23:16>(v7099)
  t599 = extract<15:8>(v7099)
  t600 = extract<63:56>(v7205)
  t601 = extract<55:48>(v7205)
  t602 = extract<47:40>(v7205)
  t603 = extract<39:32>(v7205)
  t604 = extract<31:24>(v7205)
  t605 = extract<23:16>(v7205)
  t606 = extract<15:8>(v7205)
  t607 = extract<63:56>(v7399)
  t608 = extract<55:48>(v7399)
  t609 = extract<47:40>(v7399)
  t610 = extract<39:32>(v7399)
  t611 = extract<31:24>(v7399)
  t612 = extract<23:16>(v7399)
  t613 = extract<15:8>(v7399)
  t614 = extract<63:56>(v8810)
  t615 = extract<55:48>(v8810)
  t616 = extract<47:40>(v8810)
  t617 = extract<39:32>(v8810)
  t618 = extract<31:24>(v8810)
  t619 = extract<23:16>(v8810)
  t620 = extract<15:8>(v8810)
  t621 = extract<63:56>(v8825)
  t622 = extract<55:48>(v8825)
  t623 = extract<47:40>(v8825)
  t624 = extract<39:32>(v8825)
  t625 = extract<31:24>(v8825)
  t626 = extract<23:16>(v8825)
  t627 = extract<15:8>(v8825)
  t628 = extract<63:56>(v8838)
  t629 = extract<55:48>(v8838)
  t630 = extract<47:40>(v8838)
  t631 = extract<39:32>(v8838)
  t632 = extract<31:24>(v8838)
  t633 = extract<23:16>(v8838)
  t634 = extract<15:8>(v8838)
  t635 = extract<63:56>(v8853)
  t636 = extract<55:48>(v8853)
  t637 = extract<47:40>(v8853)
  t638 = extract<39:32>(v8853)
  t639 = extract<31:24>(v8853)
  t640 = extract<23:16>(v8853)
  t641 = extract<15:8>(v8853)
  t642 = extract<63:56>(v8866)
  t643 = extract<55:48>(v8866)
  t644 = extract<47:40>(v8866)
  t645 = extract<39:32>(v8866)
  t646 = extract<31:24>(v8866)
  t647 = extract<23:16>(v8866)
  t648 = extract<15:8>(v8866)
  t649 = extract<63:56>(v8879)
  t650 = extract<55:48>(v8879)
  t651 = extract<47:40>(v8879)
  t652 = extract<39:32>(v8879)
  t653 = extract<31:24>(v8879)
  t654 = extract<23:16>(v8879)
  t655 = extract<15:8>(v8879)
  t656 = extract<63:56>(v9544)
  t657 = extract<55:48>(v9544)
  t658 = extract<47:40>(v9544)
  t659 = extract<39:32>(v9544)
  t660 = extract<31:24>(v9544)
  t661 = extract<23:16>(v9544)
  t662 = extract<15:8>(v9544)
  t663 = (v9764 - v9771)
  t664 = (extract<31:0>(v9792) & extract<31:0>(v9711))
  t665 = extract<63:56>(v11268)
  t666 = extract<55:48>(v11268)
  t667 = extract<47:40>(v11268)
  t668 = extract<39:32>(v11268)
  t669 = extract<31:24>(v11268)
  t670 = extract<23:16>(v11268)
  t671 = extract<15:8>(v11268)
  t672 = extract<63:56>(v11374)
  t673 = extract<55:48>(v11374)
  t674 = extract<47:40>(v11374)
  t675 = extract<39:32>(v11374)
  t676 = extract<31:24>(v11374)
  t677 = extract<23:16>(v11374)
  t678 = extract<15:8>(v11374)
  t679 = (extract<31:0>(v11322) * 0x58d98e57)
  t680 = extract<63:56>(v11735)
  t681 = extract<55:48>(v11735)
  t682 = extract<47:40>(v11735)
  t683 = extract<39:32>(v11735)
  t684 = extract<31:24>(v11487)
  t685 = extract<23:16>(v11487)
  t686 = extract<15:8>(v11487)
  t687 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7214, v7215, v7216, v7217, v7218, v7219, v7220, v7221)
  t688 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v7108, v7109, v7110, v7111, v7112, v7113, v7114, v7115)
  t689 = concat(v11777, v11778, v11779, v11780, v11781, v11782, v11783, v11784, v11744, v11745, v11746, v11747, v11748, v11749, v11750, v11751)
  t690 = concat(v6696, v6697, v6698, v6699, v6700, v6701, v6702, v6703, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t691 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v6430, v6431, v6432, v6433, v6434, v6435, v6436, v6437)
  t692 = concat(v11475, v11476, v11477, v11478, v11479, v11480, v11481, v11482, v11464, v11465, v11466, v11467, v11468, v11469, v11470, v11471)
  t693 = extract<63:56>(v13000)
  t694 = extract<55:48>(v13000)
  t695 = extract<47:40>(v13000)
  t696 = extract<39:32>(v13000)
  t697 = extract<31:24>(v13000)
  t698 = extract<23:16>(v13000)
  t699 = extract<15:8>(v13000)
  t700 = extract<63:56>(v13021)
  t701 = extract<55:48>(v13021)
  t702 = extract<47:40>(v13021)
  t703 = extract<39:32>(v13021)
  t704 = extract<31:24>(v13021)
  t705 = extract<23:16>(v13021)
  t706 = extract<15:8>(v13021)
  t707 = extract<63:56>(v12160)
  t708 = extract<55:48>(v12160)
  t709 = extract<47:40>(v12160)
  t710 = extract<39:32>(v12160)
  t711 = extract<31:24>(v12160)
  t712 = extract<23:16>(v12160)
  t713 = extract<15:8>(v12160)
  t714 = (v13086 - v13088)
  t715 = ((v13092 == 1) ? 0x1 : 0x0)
  t716 = (v13086 - v13102)
  t717 = extract<63:56>(v13169)
  t718 = extract<55:48>(v13169)
  t719 = extract<47:40>(v13169)
  t720 = extract<39:32>(v13169)
  t721 = extract<31:24>(v13169)
  t722 = extract<23:16>(v13169)
  t723 = extract<15:8>(v13169)
  t724 = (extract<31:0>(v13197) * 0x3462)
  t725 = (v13215 + extract<95:64>((zext<?>(v13206) * 0xf3e2118000000000)))
  t726 = extract<31:0>(v13195)
  t727 = (v13229 << 0xe)
  t728 = (v13232 - extract<31:0>(v13195))
  t729 = (extract<95:64>((zext<?>(v13242) * 0xe08e0de8c5e7c423)) + v13249)
  t730 = ((v13258 + v13220) + zext<?>(v13269))
  t731 = (v13277 << 0x18)
  t732 = (extract<31:0>(v13325) | v13315)
  t733 = (extract<31:0>(v13356) & 0x850e42)
  t734 = (v13371 - v13349)
  t735 = (extract<31:0>(v13393) | v13363)
  t736 = (v13349 - v13342)
  t737 = (v13332 + zext<?>(v13405))
  t738 = (v13411 - v13395)
  t739 = (v13422 + 0x428721)
  t740 = extract<63:56>(v13487)
  t741 = extract<55:48>(v13487)
  t742 = extract<47:40>(v13487)
  t743 = extract<39:32>(v13487)
  t744 = extract<31:24>(v13487)
  t745 = extract<23:16>(v13487)
  t746 = extract<15:8>(v13487)
  t747 = (v13086 - v13824)
  t748 = extract<63:56>(v13898)
  t749 = extract<55:48>(v13898)
  t750 = extract<47:40>(v13898)
  t751 = extract<39:32>(v13898)
  t752 = extract<31:24>(v13898)
  t753 = extract<23:16>(v13898)
  t754 = extract<15:8>(v13898)
  t755 = extract<31:0>(v14115)
  t756 = (v14117 & extract<31:0>(v13841))
  t757 = extract<63:56>(v14121)
  t758 = extract<55:48>(v14121)
  t759 = extract<47:40>(v14121)
  t760 = extract<39:32>(v14121)
  t761 = extract<31:24>(v14120)
  t762 = extract<23:16>(v14120)
  t763 = extract<15:8>(v14120)
  t764 = (extract<31:0>(v14180) & extract<31:0>(v13841))
  t765 = extract<63:56>(v14221)
  t766 = extract<55:48>(v14221)
  t767 = extract<47:40>(v14221)
  t768 = extract<39:32>(v14221)
  t769 = extract<31:24>(v14220)
  t770 = extract<23:16>(v14220)
  t771 = extract<15:8>(v14220)
  t772 = extract<63:56>(v14250)
  t773 = extract<55:48>(v14250)
  t774 = extract<47:40>(v14250)
  t775 = extract<39:32>(v14250)
  t776 = extract<31:24>(v14250)
  t777 = extract<23:16>(v14250)
  t778 = extract<15:8>(v14250)
  t779 = (v14115 - v14300)
  t780 = (v14512 & extract<31:0>(v14317))
  t781 = extract<7:0>(v14515)
  t782 = zext<?>(v14523)
  t783 = extract<63:56>(v14525)
  t784 = extract<55:48>(v14525)
  t785 = extract<47:40>(v14525)
  t786 = extract<39:32>(v14525)
  t787 = extract<31:24>(v14524)
  t788 = extract<23:16>(v14524)
  t789 = extract<15:8>(v14524)
  t790 = extract<63:56>(v14616)
  t791 = extract<55:48>(v14616)
  t792 = extract<47:40>(v14616)
  t793 = extract<39:32>(v14616)
  t794 = extract<31:24>(v14616)
  t795 = extract<23:16>(v14616)
  t796 = extract<15:8>(v14616)
  t797 = extract<63:56>(v14629)
  t798 = extract<55:48>(v14629)
  t799 = extract<47:40>(v14629)
  t800 = extract<39:32>(v14629)
  t801 = extract<31:24>(v14629)
  t802 = extract<23:16>(v14629)
  t803 = extract<15:8>(v14629)
  t804 = extract<63:56>(v14670)
  t805 = extract<55:48>(v14670)
  t806 = extract<47:40>(v14670)
  t807 = extract<39:32>(v14670)
  t808 = extract<31:24>(v14670)
  t809 = extract<23:16>(v14670)
  t810 = extract<15:8>(v14670)
  t811 = extract<63:56>(v14683)
  t812 = extract<55:48>(v14683)
  t813 = extract<47:40>(v14683)
  t814 = extract<39:32>(v14683)
  t815 = extract<31:24>(v14683)
  t816 = extract<23:16>(v14683)
  t817 = extract<15:8>(v14683)
  t818 = extract<63:56>(v13494)
  t819 = extract<55:48>(v13494)
  t820 = extract<47:40>(v13494)
  t821 = extract<39:32>(v13494)
  t822 = extract<31:24>(v13494)
  t823 = extract<23:16>(v13494)
  t824 = extract<15:8>(v13494)
  t825 = (v14742 - v14749)
  t826 = ((((~(v14311) & ~(v14315)) == 1) ? 0x1 : 0x0) & ((v14559 == 1) ? 0x1 : 0x0))
  t827 = zext<?>(v14763)
  t828 = (extract<31:0>(v14761) & v14764)
  t829 = extract<63:56>(v14768)
  t830 = extract<55:48>(v14768)
  t831 = extract<47:40>(v14768)
  t832 = extract<39:32>(v14768)
  t833 = extract<31:24>(v14767)
  t834 = extract<23:16>(v14767)
  t835 = extract<15:8>(v14767)
  t836 = extract<63:56>(v14839)
  t837 = extract<55:48>(v14839)
  t838 = extract<47:40>(v14839)
  t839 = extract<39:32>(v14839)
  t840 = extract<31:24>(v14839)
  t841 = extract<23:16>(v14839)
  t842 = extract<15:8>(v14839)
  t843 = extract<63:56>(v14552)
  t844 = extract<55:48>(v14552)
  t845 = extract<47:40>(v14552)
  t846 = extract<39:32>(v14552)
  t847 = extract<31:24>(v14552)
  t848 = extract<23:16>(v14552)
  t849 = extract<15:8>(v14552)
  t850 = extract<31:0>(v15159)
  t851 = ((((~(v13113) & ~(v13117)) == 1) ? 0x1 : 0x0) & extract<7:0>(v14115))
  t852 = zext<?>(v15197)
  t853 = extract<63:56>(v15199)
  t854 = extract<55:48>(v15199)
  t855 = extract<47:40>(v15199)
  t856 = extract<39:32>(v15199)
  t857 = extract<31:24>(v15198)
  t858 = extract<23:16>(v15198)
  t859 = extract<15:8>(v15198)
  t860 = extract<63:56>(v15303)
  t861 = extract<55:48>(v15303)
  t862 = extract<47:40>(v15303)
  t863 = extract<39:32>(v15303)
  t864 = extract<31:24>(v15303)
  t865 = extract<23:16>(v15303)
  t866 = extract<15:8>(v15303)
  t867 = extract<63:56>(v15359)
  t868 = extract<55:48>(v15359)
  t869 = extract<47:40>(v15359)
  t870 = extract<39:32>(v15359)
  t871 = extract<31:24>(v15359)
  t872 = extract<23:16>(v15359)
  t873 = extract<15:8>(v15359)
  t874 = extract<63:56>(v15471)
  t875 = extract<55:48>(v15471)
  t876 = extract<47:40>(v15471)
  t877 = extract<39:32>(v15471)
  t878 = extract<31:24>(v15471)
  t879 = extract<23:16>(v15471)
  t880 = extract<15:8>(v15471)
  t881 = extract<63:56>(v15505)
  t882 = extract<55:48>(v15505)
  t883 = extract<47:40>(v15505)
  t884 = extract<39:32>(v15505)
  t885 = extract<31:24>(v15505)
  t886 = extract<23:16>(v15505)
  t887 = extract<15:8>(v15505)
  t888 = extract<31:0>(v15494)
  t889 = (~(extract<7:0>(v15494)) | ((v13092 == 1) ? 0x1 : 0x0))
  t890 = zext<?>(v15547)
  t891 = (v15548 & 0x1)
  t892 = extract<63:56>(v15479)
  t893 = extract<55:48>(v15479)
  t894 = extract<47:40>(v15479)
  t895 = extract<39:32>(v15479)
  t896 = extract<31:24>(v15479)
  t897 = extract<23:16>(v15479)
  t898 = extract<15:8>(v15479)
  t899 = extract<63:56>(v15570)
  t900 = extract<55:48>(v15570)
  t901 = extract<47:40>(v15570)
  t902 = extract<39:32>(v15570)
  t903 = extract<31:24>(v15570)
  t904 = extract<23:16>(v15570)
  t905 = extract<15:8>(v15570)
  t906 = extract<63:56>(v15636)
  t907 = extract<55:48>(v15636)
  t908 = extract<47:40>(v15636)
  t909 = extract<39:32>(v15636)
  t910 = extract<31:24>(v15636)
  t911 = extract<23:16>(v15636)
  t912 = extract<15:8>(v15636)
  t913 = extract<63:56>(v15671)
  t914 = extract<55:48>(v15671)
  t915 = extract<47:40>(v15671)
  t916 = extract<39:32>(v15671)
  t917 = extract<31:24>(v15671)
  t918 = extract<23:16>(v15671)
  t919 = extract<15:8>(v15671)
  t920 = extract<63:56>(v15817)
  t921 = extract<55:48>(v15817)
  t922 = extract<47:40>(v15817)
  t923 = extract<39:32>(v15817)
  t924 = extract<31:24>(v15817)
  t925 = extract<23:16>(v15817)
  t926 = extract<15:8>(v15817)
  t927 = extract<63:56>(v15872)
  t928 = extract<55:48>(v15872)
  t929 = extract<47:40>(v15872)
  t930 = extract<39:32>(v15872)
  t931 = extract<31:24>(v15872)
  t932 = extract<23:16>(v15872)
  t933 = extract<15:8>(v15872)
  t934 = extract<63:56>(v15955)
  t935 = extract<55:48>(v15955)
  t936 = extract<47:40>(v15955)
  t937 = extract<39:32>(v15955)
  t938 = extract<31:24>(v15955)
  t939 = extract<23:16>(v15955)
  t940 = extract<15:8>(v15955)
  t941 = extract<63:56>(v16010)
  t942 = extract<55:48>(v16010)
  t943 = extract<47:40>(v16010)
  t944 = extract<39:32>(v16010)
  t945 = extract<31:24>(v16010)
  t946 = extract<23:16>(v16010)
  t947 = extract<15:8>(v16010)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400225f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14174f5dd: mov rbp, rsp
    rbp = v2770;

    // 0x14174f5e7: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x14174f5ef: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14174f5f7: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14174f613: mov rax, r14
    rax = v2807;

    // 0x14174f630: mov r9, r13
    r9 = v2794;

    // 0x14174f633: xor r9, rdi
    r9 = v2829;

    // 0x14174f63a: mov rcx, r9
    rcx = v2840;

    // 0x14174f641: mov r8, r9
    r8 = v2840;

    // 0x14174f658: mov r11, r13
    r11 = v2794;

    // 0x14174f65b: xor r11, r9
    r11 = v2876;

    // 0x14174f662: mov rcx, r11
    rcx = v2887;

    // 0x14174f669: mov rbx, r11
    rbx = v2887;

    // 0x14174f6a1: mov r11, r13
    r11 = v2794;

    // 0x14174f6a4: xor r11, rdi
    r11 = v2967;

    // 0x14174f6ab: mov rcx, r11
    rcx = v2978;

    // 0x14174f6b2: mov rbx, r11
    rbx = v2978;

    // 0x14174f6e6: or rcx, r9
    rcx = v2947;

    // 0x14174f6f7: mov r11, r13
    r11 = v2794;

    // 0x14174f6fa: xor r11, r9
    r11 = v3081;

    // 0x14174f701: mov rcx, r11
    rcx = v3092;

    // 0x14174f708: mov rbx, r11
    rbx = v3092;

    // 0x14174f745: imul r11, rcx
    r11 = v3180;

    // 0x14174f749: mov rbx, rcx
    rbx = v3173;

    // 0x14174f778: mov rcx, r8
    rcx = v3221;

    // 0x14174f78e: add rdx, rsi
    rdx = v3257;

    // 0x14174f795: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14174f7a0: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14174f7a9: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14174f7be: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14174f7ca: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14174f7d9: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14174f7e5: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14174f7f4: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14174f803: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x14174f812: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14174f821: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14174f830: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14174f86e: imul rax, rbx
    rax = v3491;

    // 0x14174f878: mov r12, r15
    r12 = v2792;

    // 0x14174f889: add rdx, rsi
    rdx = v3540;

    // 0x14174f8e6: mov rsi, rdx
    rsi = v3650;

    // 0x14174f8f0: add rcx, r11
    rcx = t1;

    // 0x14174f8f3: mov rdx, r8
    rdx = v3221;

    // 0x14174f8f6: sub rdx, rcx
    rdx = t2;

    // 0x14174f903: add rax, rdx
    rax = t3;

    // 0x14174f906: mov rdx, rsi
    rdx = v3652;

    // 0x14174f909: or rdx, rdi
    rdx = v3693;

    // 0x14174f913: imul rax, rdx
    rax = v3685;

    // 0x14174f917: add rax, rcx
    rax = t4;

    // 0x14174f924: mov al, byte ptr [rcx + rax]
    rax = t5;

    // 0x14174f941: mov r11, qword ptr [rbp - 0x80]
    r11 = v3366;

    // 0x14174f94e: imul r14, rbx
    r14 = v3762;

    // 0x14174f952: mov r15, rbx
    r15 = v3186;

    // 0x14174f98a: mov rbx, r10
    rbx = v2796;

    // 0x14174f990: sub rax, rdx
    rax = v3837;

    // 0x14174f9a6: sub r8, rdx
    r8 = v3871;

    // 0x14174f9ac: add r14, rdx
    r14 = v3887;

    // 0x14174f9af: mov r10, qword ptr [rbp - 0x10]
    r10 = v3620;

    // 0x14174f9b7: sub r8, rsi
    r8 = v3879;

    // 0x14174f9ba: add r14, rsi
    r14 = v3895;

    // 0x14174f9c1: mov rcx, r13
    rcx = v2794;

    // 0x14174f9d2: mov rax, rcx
    rax = v3931;

    // 0x14174f9d8: mov rsi, rax
    rsi = v3942;

    // 0x14174f9db: add r14, r8
    r14 = v3917;

    // 0x14174fa0a: mov r8, rbx
    r8 = v3835;

    // 0x14174fa10: add rax, rsi
    rax = v3947;

    // 0x14174fa1f: lea rbx, [rax + rsi]
    rbx = v4012;

    // 0x14174fa30: add rsi, rsi
    rsi = v4018;

    // 0x14174fa33: mov rdi, rbx
    rdi = v4014;

    // 0x14174fa36: sub rbx, rsi
    rbx = v4014;

    // 0x14174fa39: mov rsi, rax
    rsi = v3996;

    // 0x14174fa4f: mov r11, rax
    r11 = v3996;

    // 0x14174fa87: mov rdi, rdx
    rdi = v4152;

    // 0x14174faa7: mov r12, r8
    r12 = v3987;

    // 0x14174fab1: sub rdx, rsi
    rdx = v4203;

    // 0x14174fac1: add rsi, rax
    rsi = v4170;

    // 0x14174fad5: add rax, rcx
    rax = v4243;

    // 0x14174faf0: mov rdx, r13
    rdx = v2794;

    // 0x14174fafa: xor rdx, rax
    rdx = v4276;

    // 0x14174fb01: mov rcx, rdx
    rcx = v4298;

    // 0x14174fb08: mov rsi, rdx
    rsi = v4298;

    // 0x14174fb0f: shr rsi, cl
    rsi = v4313;

    // 0x14174fb1d: mov rbx, rsi
    rbx = v4338;

    // 0x14174fb31: mov r11, qword ptr [rbp - 0x30]
    r11 = v3327;

    // 0x14174fb35: mov rsi, r11
    rsi = v4360;

    // 0x14174fb3f: mov rcx, rsi
    rcx = v4371;

    // 0x14174fb46: mov rax, rsi
    rax = v4371;

    // 0x14174fb5d: mov r8, r11
    r8 = v4360;

    // 0x14174fb67: mov rcx, r8
    rcx = v4418;

    // 0x14174fb6e: mov rsi, r8
    rsi = v4418;

    // 0x14174fb90: mov rdi, r11
    rdi = v4360;

    // 0x14174fb93: mov r10, r11
    r10 = v4360;

    // 0x14174fb9d: mov rcx, rdi
    rcx = v4482;

    // 0x14174fba4: mov r8, rdi
    r8 = v4482;

    // 0x14174fbdf: mov rsi, r10
    rsi = v4473;

    // 0x14174fbe9: mov rcx, rsi
    rcx = v4565;

    // 0x14174fbf0: mov rdi, rsi
    rdi = v4565;

    // 0x14174fbf7: shr rdi, cl
    rdi = v4580;

    // 0x14174fc1e: imul rsi, r15
    rsi = v4623;

    // 0x14174fc48: mov r8, rdx
    r8 = v4683;

    // 0x14174fc55: mov r11, r10
    r11 = v4473;

    // 0x14174fc5f: mov rcx, r11
    rcx = v4698;

    // 0x14174fc66: mov rbx, r11
    rbx = v4698;

    // 0x14174fc81: add rdi, rsi
    rdi = v4631;

    // 0x14174fc98: add r10, rdi
    r10 = v4763;

    // 0x14174fcb3: mov rdi, rax
    rdi = v4803;

    // 0x14174fcb6: mov rbx, rax
    rbx = v4803;

    // 0x14174fcb9: xor rdi, rdx
    rdi = v4807;

    // 0x14174fcc0: mov rcx, rdi
    rcx = v4820;

    // 0x14174fcc7: mov rax, rdi
    rax = v4820;

    // 0x14174fcce: shr rax, cl
    rax = v4835;

    // 0x14174fcdb: mov r11, rbx
    r11 = v4811;

    // 0x14174fcde: mov r15, rbx
    r15 = v4811;

    // 0x14174fce1: xor r11, r9
    r11 = v4849;

    // 0x14174fce8: mov rcx, r11
    rcx = v4862;

    // 0x14174fcef: mov rbx, r11
    rbx = v4862;

    // 0x14174fd21: mov r9, r15
    r9 = v4853;

    // 0x14174fd24: xor r9, rdi
    r9 = v4929;

    // 0x14174fd2b: mov rcx, r9
    rcx = v4940;

    // 0x14174fd32: mov r11, r9
    r11 = v4940;

    // 0x14174fd56: mov r14, r12
    r14 = v4201;

    // 0x14174fd59: mov r8, qword ptr [rbp - 0x10]
    r8 = v3620;

    // 0x14174fd8f: mov rdi, r15
    rdi = v4853;

    // 0x14174fd92: xor rdi, rdx
    rdi = v5045;

    // 0x14174fd99: mov rcx, rdi
    rcx = v5067;

    // 0x14174fda0: mov r9, rdi
    r9 = v5067;

    // 0x14174fdc9: mov rsi, rdx
    rsi = v5138;

    // 0x14174fdd6: mov rdi, r15
    rdi = v4853;

    // 0x14174fdd9: xor rdi, rdx
    rdi = v5142;

    // 0x14174fde0: mov rcx, rdi
    rcx = v5153;

    // 0x14174fde7: mov r9, rdi
    r9 = v5153;

    // 0x14174fe07: sub r9, r12
    r9 = v5220;

    // 0x14174fe14: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3340;

    // 0x14174fe1b: mov rdi, r8
    rdi = v5238;

    // 0x14174fe1e: xor rdi, rax
    rdi = t6;

    // 0x14174fe21: imul rdi, rax
    rdi = t7;

    // 0x14174fe25: mov rcx, rdi
    rcx = v5249;

    // 0x14174fe28: shr rcx, 0x3c
    rcx = t8;

    // 0x14174fe2c: mov rdx, rdi
    rdx = v5249;

    // 0x14174fe2f: shr rdx, 0x20
    rdx = t9;

    // 0x14174fe33: shr rdx, cl
    rdx = t10;

    // 0x14174fe43: xor rdx, rdi
    rdx = t11;

    // 0x14174fe46: imul rdx, rax
    rdx = t12;

    // 0x14174fe54: mov rdi, r8
    rdi = v5238;

    // 0x14174fe57: xor rdi, rax
    rdi = t13;

    // 0x14174fe5a: imul rdi, rax
    rdi = t14;

    // 0x14174fe5e: mov rcx, rdi
    rcx = v5310;

    // 0x14174fe61: shr rcx, 0x3c
    rcx = t15;

    // 0x14174fe65: mov r15, rdi
    r15 = v5310;

    // 0x14174fe68: shr r15, 0x20
    r15 = t16;

    // 0x14174fe6c: shr r15, cl
    r15 = t17;

    // 0x14174fe6f: xor r15, rdi
    r15 = t18;

    // 0x14174fe72: imul r15, rax
    r15 = t19;

    // 0x14174fe76: xor rdx, r15
    rdx = t20;

    // 0x14174fe83: xor rax, rdx
    rax = t21;

    // 0x14174fe90: mov r9, r8
    r9 = v5238;

    // 0x14174fe93: xor r9, rdi
    r9 = t22;

    // 0x14174fe96: imul r9, rdi
    r9 = t23;

    // 0x14174fe9a: mov rcx, r9
    rcx = v5377;

    // 0x14174fe9d: shr rcx, 0x3c
    rcx = t24;

    // 0x14174fea1: mov rdx, r9
    rdx = v5377;

    // 0x14174fea4: shr rdx, 0x20
    rdx = t25;

    // 0x14174fea8: shr rdx, cl
    rdx = t26;

    // 0x14174feab: xor rdx, r9
    rdx = t27;

    // 0x14174feae: imul rdx, rdi
    rdx = t28;

    // 0x14174feb2: xor rdx, r15
    rdx = t29;

    // 0x14174febf: mov r9, r8
    r9 = v5238;

    // 0x14174fec2: xor r9, rdi
    r9 = t30;

    // 0x14174fec5: imul r9, rdi
    r9 = t31;

    // 0x14174fec9: mov rcx, r9
    rcx = v5435;

    // 0x14174fecc: shr rcx, 0x3c
    rcx = t32;

    // 0x14174fed0: mov r11, r9
    r11 = v5435;

    // 0x14174fed3: shr r11, 0x20
    r11 = t33;

    // 0x14174fed7: shr r11, cl
    r11 = t34;

    // 0x14174fee4: xor rcx, rdx
    rcx = t35;

    // 0x14174fee7: or rcx, rax
    rcx = t36;

    // 0x14174feea: xor r11, r9
    r11 = t37;

    // 0x14174feed: imul r11, rdi
    r11 = t38;

    // 0x14174fef1: xor r11, r15
    r11 = t39;

    // 0x14174fefe: xor rdx, r11
    rdx = t40;

    // 0x14174ff0e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3586;

    // 0x14174ff1e: add rax, r10
    rax = v4793;

    // 0x14174ff3b: or rdx, rcx
    rdx = t41;

    // 0x14174ff3e: sete dil
    rdi = t42;

    // 0x14174ff42: mov rbx, rdi
    rbx = v5586;

    // 0x14174ff4f: xor r8, rdx
    r8 = t43;

    // 0x14174ff52: imul r8, rdx
    r8 = t44;

    // 0x14174ff56: mov rcx, r8
    rcx = v5599;

    // 0x14174ff59: shr rcx, 0x3c
    rcx = t45;

    // 0x14174ff5d: mov rdi, r8
    rdi = v5599;

    // 0x14174ff60: shr rdi, 0x20
    rdi = t46;

    // 0x14174ff64: shr rdi, cl
    rdi = t47;

    // 0x14174ff69: xor rdi, r8
    rdi = t48;

    // 0x14174ff6c: imul rdi, rdx
    rdi = t49;

    // 0x14174ff70: xor rdi, r15
    rdi = t50;

    // 0x14174ff73: sub rdi, r10
    rdi = t51;

    // 0x14174ff76: sub rdi, r12
    rdi = v5653;

    // 0x14174ff79: sub rdi, r13
    rdi = v5661;

    // 0x14174ff7c: sub rdi, r9
    rdi = v5669;

    // 0x14174ff89: add rdx, rdi
    rdx = t52;

    // 0x14174ff93: add rax, r9
    rax = v5695;

    // 0x14174ffa3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3459;

    // 0x14174ffae: mov r13, rbx
    r13 = v5628;

    // 0x14174ffb5: add rax, rdx
    rax = v5703;

    // 0x14174ffc2: mov r9, qword ptr [rbp - 0x20]
    r9 = v3301;

    // 0x14174ffc6: imul rcx, r9
    rcx = t53;

    // 0x14174ffd4: imul r11, r9
    r11 = t54;

    // 0x14174ffd8: sub r9, rsi
    r9 = v5775;

    // 0x14174ffdb: mov rdx, r9
    rdx = v5787;

    // 0x14174ffde: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5795;

    // 0x14174ffe3: add rsi, rdx
    rsi = v5797;

    // 0x14174ffe6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3327;

    // 0x14174ffea: sub rdi, rsi
    rdi = t55;

    // 0x14174ffed: mov r12, qword ptr [rbp - 0x90]
    r12 = v4637;

    // 0x14174fff8: add rdx, rdi
    rdx = v5797;

    // 0x14174fffb: sub r9, rdx
    r9 = t56;

    // 0x14174fffe: mov rbx, r9
    rbx = v5833;

    // 0x141750013: sub rdx, rsi
    rdx = t57;

    // 0x141750016: sub rdx, rdi
    rdx = v5856;

    // 0x141750019: sub rdx, rbx
    rdx = v5864;

    // 0x141750026: add r15, rdx
    r15 = t58;

    // 0x141750029: sub rcx, rsi
    rcx = t59;

    // 0x14175002c: sub r11, rsi
    r11 = t60;

    // 0x14175002f: lea rdx, [rsi + rdi]
    rdx = v5801;

    // 0x141750033: sub rcx, rdi
    rcx = v5890;

    // 0x141750036: sub r11, rdi
    r11 = v5898;

    // 0x141750039: mov r14, qword ptr [rbp - 0x18]
    r14 = v5019;

    // 0x141750041: sub rcx, rbx
    rcx = v5908;

    // 0x141750044: sub r11, rbx
    r11 = v5916;

    // 0x14175004b: sub rcx, r15
    rcx = v5930;

    // 0x14175004e: sub r11, r15
    r11 = v5938;

    // 0x141750051: add rdx, rsi
    rdx = v5906;

    // 0x141750054: sub r9, rsi
    r9 = v5833;

    // 0x141750057: mov r10, qword ptr [rbp - 0x50]
    r10 = v5184;

    // 0x14175005f: add rdx, rcx
    rdx = v5964;

    // 0x141750062: sub r11, rcx
    r11 = v5956;

    // 0x141750065: sub r9, rcx
    r9 = v5972;

    // 0x141750068: mov r8, qword ptr [rbp - 0x58]
    r8 = v5555;

    // 0x141750070: add rdx, r11
    rdx = v5986;

    // 0x141750073: sub r9, r11
    r9 = v6002;

    // 0x14175007a: add r9, rdx
    r9 = v6016;

    // 0x141750095: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x1417500aa: mov r13, qword ptr [rbp - 0x98]
    r13 = v2794;

    // 0x1417500b1: mov r9, r13
    r9 = v6099;

    // 0x1417500b4: xor r9, rax
    r9 = v6097;

    // 0x1417500bb: mov rcx, r9
    rcx = v6110;

    // 0x1417500c2: mov rdx, r9
    rdx = v6110;

    // 0x1417500d9: mov rsi, r13
    rsi = v6099;

    // 0x1417500dc: xor rsi, rdx
    rsi = v6146;

    // 0x1417500e3: mov rcx, rsi
    rcx = v6157;

    // 0x1417500ea: mov rdi, rsi
    rdi = v6157;

    // 0x1417500ff: mov rax, qword ptr [rbp - 0x60]
    rax = v4998;

    // 0x141750107: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3353;

    // 0x14175010e: mov rcx, rsi
    rcx = v6225;

    // 0x141750111: and rcx, 0xffffffffffffff00
    rcx = t61;

    // 0x14175011c: or r15, rcx
    r15 = t62;

    // 0x141750128: or rax, rcx
    rax = t63;

    // 0x141750135: imul r9, rax
    r9 = t64;

    // 0x141750139: mov rax, qword ptr [rbp - 0xe8]
    rax = v3156;

    // 0x141750140: or rax, qword ptr [rbp - 0xf8]
    rax = v3052;

    // 0x141750147: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2954;

    // 0x14175014b: or rdx, rax
    rdx = v6277;

    // 0x14175014e: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3314;

    // 0x141750155: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3431;

    // 0x14175015c: sub r11, rbx
    r11 = t65;

    // 0x14175015f: mov rax, r14
    rax = v5924;

    // 0x141750162: or rax, r12
    rax = v5819;

    // 0x141750165: mov r14, r12
    r14 = v5819;

    // 0x141750168: or rax, r8
    rax = v6010;

    // 0x14175016b: mov rcx, r10
    rcx = v5980;

    // 0x14175016e: or rcx, qword ptr [rbp - 0x10]
    rcx = v5628;

    // 0x141750172: or rdx, rax
    rdx = v6316;

    // 0x141750175: mov r8, qword ptr [rbp - 0x70]
    r8 = v4727;

    // 0x141750179: or rax, r8
    rax = v6339;

    // 0x14175017c: or rax, rcx
    rax = v6325;

    // 0x14175017f: mov r10, rcx
    r10 = v6325;

    // 0x141750186: sub r9, r15
    r9 = t66;

    // 0x141750189: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3186;

    // 0x14175018d: imul r9, rdi
    r9 = v6368;

    // 0x141750191: mov rcx, rsi
    rcx = v6225;

    // 0x141750194: sub rcx, r15
    rcx = t67;

    // 0x141750197: sub rcx, r9
    rcx = t68;

    // 0x14175019e: mov rsi, rcx
    rsi = v6400;

    // 0x1417501a1: or rax, rdi
    rax = v6376;

    // 0x1417501a4: mov rcx, r11
    rcx = v6297;

    // 0x1417501a7: imul rcx, rax
    rcx = v6413;

    // 0x1417501ab: add rcx, rbx
    rcx = t69;

    // 0x1417501ae: mov r11, qword ptr [rbp - 0x38]
    r11 = v2673;

    // 0x1417501b6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3327;

    // 0x1417501ba: sub rcx, r13
    rcx = v6440;

    // 0x1417501bd: imul rcx, rax
    rcx = v6442;

    // 0x1417501c1: add rcx, r13
    rcx = v6450;

    // 0x1417501c8: add rsi, r9
    rsi = v6378;

    // 0x1417501cb: add rsi, r15
    rsi = t70;

    // 0x1417501d5: mov rcx, rdx
    rcx = v6332;

    // 0x1417501d8: or rcx, r8
    rcx = v6339;

    // 0x1417501db: or rcx, r10
    rcx = v6355;

    // 0x1417501de: mov rdx, rcx
    rdx = v6509;

    // 0x1417501f9: add rdx, rcx
    rdx = v6524;

    // 0x141750208: mov r10, r11
    r10 = v6427;

    // 0x14175020b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3459;

    // 0x14175020f: mov rcx, r11
    rcx = v6551;

    // 0x141750212: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3418;

    // 0x141750219: or rcx, r15
    rcx = v6555;

    // 0x14175021c: lea rdx, [r11 + r15]
    rdx = v6555;

    // 0x141750220: mov rsi, rdx
    rsi = v6564;

    // 0x141750230: mov r9, r15
    r9 = v6555;

    // 0x141750233: and r9, rcx
    r9 = t71;

    // 0x141750236: and rsi, rcx
    rsi = t72;

    // 0x14175023d: shr r15, 0x25
    r15 = t73;

    // 0x141750244: or ebx, r15d
    rbx = t74;

    // 0x14175024a: adc r11d, r15d
    r11 = t75;

    // 0x141750253: sbb r11d, ebx
    r11 = t76;

    // 0x141750256: shl r11, 0x25
    r11 = t77;

    // 0x14175025a: or r11, rdx
    r11 = v6659;

    // 0x14175025d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3379;

    // 0x141750264: sub rcx, r11
    rcx = t78;

    // 0x141750267: imul rcx, rax
    rcx = v6675;

    // 0x14175026b: add rcx, r11
    rcx = t79;

    // 0x141750283: mov r11, qword ptr [rbp - 0x48]
    r11 = v3444;

    // 0x141750287: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3590;

    // 0x14175028b: sub r11, rdx
    r11 = v6715;

    // 0x141750298: mov rax, rdi
    rax = v6376;

    // 0x14175029b: imul r10, rdi
    r10 = v6727;

    // 0x1417502a9: imul r12, rdi
    r12 = v6735;

    // 0x1417502ad: imul rax, r11
    rax = v6719;

    // 0x1417502b1: add rdx, rax
    rdx = v6741;

    // 0x1417502b8: sub r15, rdx
    r15 = t80;

    // 0x1417502c5: add r9, r15
    r9 = t81;

    // 0x1417502cc: add rax, r9
    rax = v6741;

    // 0x1417502cf: sub r11, rax
    r11 = t82;

    // 0x1417502e5: mov rax, r8
    rax = v6339;

    // 0x1417502e8: or rdi, r8
    rdi = v6826;

    // 0x1417502ef: or rax, r14
    rax = v6314;

    // 0x141750311: mov rcx, r13
    rcx = v6099;

    // 0x141750314: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4152;

    // 0x14175031e: imul rdi, rcx
    rdi = v6877;

    // 0x141750325: sub r12, r15
    r12 = v6737;

    // 0x141750336: mov rax, qword ptr [rbp - 0x18]
    rax = v5019;

    // 0x14175033e: sub r12, r14
    r12 = v6897;

    // 0x14175034e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5184;

    // 0x141750356: or rsi, rax
    rsi = v6909;

    // 0x141750359: mov rax, qword ptr [rbp - 0xb0]
    rax = v4853;

    // 0x141750360: sub rax, r8
    rax = v6946;

    // 0x141750367: sub rdx, r8
    rdx = v6869;

    // 0x14175036a: add r8, rax
    r8 = v6956;

    // 0x14175036d: sub rdx, rax
    rdx = v6960;

    // 0x141750370: add rax, rdi
    rax = v6885;

    // 0x141750376: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5555;

    // 0x14175037e: add r8, rdx
    r8 = v7002;

    // 0x141750381: sub rcx, rdx
    rcx = v6992;

    // 0x141750389: add rcx, r8
    rcx = v7006;

    // 0x14175038c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2673;

    // 0x14175039a: or rbx, qword ptr [rbp - 0x108]
    rbx = v3650;

    // 0x1417503a1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3392;

    // 0x1417503a8: mov rax, rcx
    rax = v7061;

    // 0x1417503ae: mov al, dl
    rax = t83;

    // 0x1417503b0: sub rcx, rax
    rcx = t84;

    // 0x1417503b3: or rbx, rdi
    rbx = v7054;

    // 0x1417503b6: mov r8, rdi
    r8 = v7000;

    // 0x1417503b9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6325;

    // 0x1417503bd: or rbx, rdi
    rbx = v7077;

    // 0x1417503c0: imul rbx, rcx
    rbx = v7069;

    // 0x1417503c4: add rbx, rax
    rbx = t85;

    // 0x1417503ce: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3405;

    // 0x1417503d5: mov rax, qword ptr [rbp - 0x40]
    rax = v6745;

    // 0x1417503d9: sub rdx, rax
    rdx = t86;

    // 0x1417503dc: add rax, r9
    rax = v7120;

    // 0x1417503df: sub rdx, r9
    rdx = v7122;

    // 0x1417503e2: sub rdx, r11
    rdx = v7138;

    // 0x1417503ea: add rax, r11
    rax = v7130;

    // 0x1417503ed: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6794;

    // 0x1417503f1: sub rcx, r11
    rcx = v7166;

    // 0x1417503f4: add rax, rdx
    rax = v7158;

    // 0x1417503f7: sub rcx, rdx
    rcx = v7168;

    // 0x1417503fa: mov rdx, rdi
    rdx = v7086;

    // 0x1417503fd: or rdx, r8
    rdx = v7084;

    // 0x141750404: add rcx, rax
    rcx = v7176;

    // 0x141750418: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4338;

    // 0x141750429: mov rdx, rcx
    rdx = v7236;

    // 0x14175043d: add rcx, rax
    rcx = v7248;

    // 0x141750447: sub r12, r13
    r12 = v6915;

    // 0x14175045b: sub r12, rax
    r12 = v7279;

    // 0x141750477: add r10, r15
    r10 = v7323;

    // 0x14175047a: add r10, r14
    r10 = v7331;

    // 0x14175047d: add r10, r13
    r10 = v7339;

    // 0x141750480: add r10, rax
    r10 = v7347;

    // 0x141750483: add r10, r12
    r10 = v7355;

    // 0x141750497: mov r12, rsi
    r12 = v7034;

    // 0x1417504a1: pop rbp
    rbp = v2057;

    // 0x142bcada4: mov rbp, rsp
    rbp = v7404;

    // 0x142bcadae: mov r10, qword ptr [r12 + 0xa8]
    r10 = v6534;

    // 0x142bcadb6: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142bcadc5: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7260;

    // 0x142bcadcd: mov r9, r12
    r9 = v7389;

    // 0x142bcae01: mov r8, rdi
    r8 = v7485;

    // 0x142bcae15: mov rdi, rdx
    rdi = v7441;

    // 0x142bcae22: mov rdx, r10
    rdx = v7426;

    // 0x142bcae43: imul r12, r8
    r12 = v7548;

    // 0x142bcae93: mov r8, rdx
    r8 = v7646;

    // 0x142bcaeaa: sub rcx, rax
    rcx = v7670;

    // 0x142bcaec1: add r12, rax
    r12 = v7700;

    // 0x142bcaec4: add r12, rdx
    r12 = v7708;

    // 0x142bcaefc: mov rdx, rcx
    rdx = v7782;

    // 0x142bcaeff: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v7026;

    // 0x142bcaf06: mov r11, r9
    r11 = v7443;

    // 0x142bcaf0e: mov r14, rcx
    r14 = v7792;

    // 0x142bcaf14: mov r15, rcx
    r15 = v7792;

    // 0x142bcaf17: mov rbx, rcx
    rbx = v7792;

    // 0x142bcaf2c: mov rax, r8
    rax = v7836;

    // 0x142bcaf3a: mov rcx, r10
    rcx = v7849;

    // 0x142bcaf4c: add rcx, rsi
    rcx = v7862;

    // 0x142bcaf4f: mov r13, rcx
    r13 = v7877;

    // 0x142bcaf52: add rcx, rax
    rcx = v7842;

    // 0x142bcaf6f: mov rsi, rcx
    rsi = v7887;

    // 0x142bcaf79: mov rax, rcx
    rax = v7887;

    // 0x142bcaf7c: add rcx, r9
    rcx = v7911;

    // 0x142bcaf7f: add rsi, rsi
    rsi = v7915;

    // 0x142bcaf82: mov r9, rcx
    r9 = v7935;

    // 0x142bcaf85: sub rcx, rsi
    rcx = v7935;

    // 0x142bcaf9f: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7790;

    // 0x142bcafb2: mov rsi, rdi
    rsi = v7904;

    // 0x142bcafbd: mov rax, rbx
    rax = v7809;

    // 0x142bcb037: mov rdi, rsi
    rdi = v8247;

    // 0x142bcb03e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7792;

    // 0x142bcb04d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7509;

    // 0x142bcb05a: mov r8, qword ptr [rbp - 0x10]
    r8 = v7995;

    // 0x142bcb07a: add rdx, rax
    rdx = v8322;

    // 0x142bcb07d: add r11, rdx
    r11 = v8344;

    // 0x142bcb08d: lea rsi, [rcx + rdi]
    rsi = v8254;

    // 0x142bcb0c2: mov rdx, r11
    rdx = v8352;

    // 0x142bcb0c9: mov r13, r11
    r13 = v8352;

    // 0x142bcb0cc: mov rax, r11
    rax = v8352;

    // 0x142bcb10e: mov r15, rax
    r15 = v8442;

    // 0x142bcb115: mov r10, rax
    r10 = v8442;

    // 0x142bcb175: mov rdx, rax
    rdx = v8729;

    // 0x142bcb17f: sub rcx, rsi
    rcx = v8362;

    // 0x142bcb182: add rsi, qword ptr [rbp - 0x10]
    rsi = v8303;

    // 0x142bcb193: add rcx, rdx
    rcx = v8736;

    // 0x142bcb19b: add rax, rcx
    rax = v8783;

    // 0x142bcb19e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7794;

    // 0x142bcb1a2: mov rdx, qword ptr [rcx]
    rdx = v6054;

    // 0x142bcb1a9: mov rdx, qword ptr [rcx + 8]
    rdx = v6036;

    // 0x142bcb1b1: mov r13, qword ptr [rcx + 0x48]
    r13 = v6454;

    // 0x142bcb1b5: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x142bcb1c0: mov rdx, qword ptr [rcx + 0x88]
    rdx = v6481;

    // 0x142bcb1ce: mov r10, qword ptr [rcx + 0xf8]
    r10 = v2053;

    // 0x142bcb1d5: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x142bcb1e3: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x142bcb1f1: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x142bcb217: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7426;

    // 0x142bcb21e: mov rcx, rdi
    rcx = v8907;

    // 0x142bcb239: mov r15, qword ptr [rbp - 0x70]
    r15 = v7509;

    // 0x142bcb240: mov rdx, rcx
    rdx = v8917;

    // 0x142bcb267: mov r12, qword ptr [rbp - 0x18]
    r12 = v7577;

    // 0x142bcb278: add rax, rsi
    rax = v8986;

    // 0x142bcb288: mov rsi, rcx
    rsi = v8917;

    // 0x142bcb2a2: add r11, rdi
    r11 = v9035;

    // 0x142bcb2b6: mov rsi, rcx
    rsi = v8917;

    // 0x142bcb2d0: add r11, rdi
    r11 = v9095;

    // 0x142bcb2e4: mov rsi, rcx
    rsi = v8917;

    // 0x142bcb305: add r11, rdi
    r11 = v9166;

    // 0x142bcb319: mov rsi, rcx
    rsi = v8917;

    // 0x142bcb333: add r11, rdi
    r11 = v9226;

    // 0x142bcb34a: mov rsi, rcx
    rsi = v8917;

    // 0x142bcb364: add r11, rdi
    r11 = v9286;

    // 0x142bcb37b: mov rsi, rcx
    rsi = v8917;

    // 0x142bcb395: add r11, rdi
    r11 = v9346;

    // 0x142bcb3c3: add rdi, rsi
    rdi = v9404;

    // 0x142bcb3d7: mov rdx, r10
    rdx = v8851;

    // 0x142bcb3da: xor rdx, rsi
    rdx = t87;

    // 0x142bcb3dd: imul rdx, rsi
    rdx = t88;

    // 0x142bcb3e1: mov rcx, rdx
    rcx = v9442;

    // 0x142bcb3e4: shr rcx, 0x3c
    rcx = t89;

    // 0x142bcb3e8: mov rdi, rdx
    rdi = v9442;

    // 0x142bcb3eb: shr rdi, 0x20
    rdi = t90;

    // 0x142bcb3ef: shr rdi, cl
    rdi = t91;

    // 0x142bcb3f2: xor rdi, rdx
    rdi = t92;

    // 0x142bcb3ff: mov r9, r10
    r9 = v8851;

    // 0x142bcb402: xor r9, r8
    r9 = t93;

    // 0x142bcb405: imul r9, r8
    r9 = t94;

    // 0x142bcb409: mov rcx, r9
    rcx = v9489;

    // 0x142bcb40c: shr rcx, 0x3c
    rcx = t95;

    // 0x142bcb410: mov rdx, r9
    rdx = v9489;

    // 0x142bcb413: shr rdx, 0x20
    rdx = t96;

    // 0x142bcb417: shr rdx, cl
    rdx = t97;

    // 0x142bcb41a: imul rdi, rsi
    rdi = t98;

    // 0x142bcb41e: xor rdx, r9
    rdx = t99;

    // 0x142bcb421: imul rdx, r8
    rdx = t100;

    // 0x142bcb425: xor rdi, rdx
    rdi = t101;

    // 0x142bcb432: mov r9, r10
    r9 = v8851;

    // 0x142bcb435: mov r11, r10
    r11 = v8851;

    // 0x142bcb438: xor r9, r8
    r9 = t102;

    // 0x142bcb43b: imul r9, r8
    r9 = t103;

    // 0x142bcb43f: mov rcx, r9
    rcx = v9553;

    // 0x142bcb442: shr rcx, 0x3c
    rcx = t104;

    // 0x142bcb446: mov r10, r9
    r10 = v9553;

    // 0x142bcb449: shr r10, 0x20
    r10 = t105;

    // 0x142bcb44d: shr r10, cl
    r10 = t106;

    // 0x142bcb45a: add rsi, rdi
    rsi = t107;

    // 0x142bcb45d: xor r10, r9
    r10 = t108;

    // 0x142bcb460: imul r10, r8
    r10 = t109;

    // 0x142bcb464: xor r10, rdx
    r10 = t110;

    // 0x142bcb471: xor r8, r10
    r8 = t111;

    // 0x142bcb47e: mov r9, r11
    r9 = v9544;

    // 0x142bcb488: xor r9, rdi
    r9 = t112;

    // 0x142bcb48b: imul r9, rdi
    r9 = t113;

    // 0x142bcb48f: mov rcx, r9
    rcx = v9641;

    // 0x142bcb492: shr rcx, 0x3c
    rcx = t114;

    // 0x142bcb496: mov r10, r9
    r10 = v9641;

    // 0x142bcb499: shr r10, 0x20
    r10 = t115;

    // 0x142bcb49d: shr r10, cl
    r10 = t116;

    // 0x142bcb4a0: xor r10, r9
    r10 = t117;

    // 0x142bcb4a3: imul r10, rdi
    r10 = t118;

    // 0x142bcb4a7: xor r10, rdx
    r10 = t119;

    // 0x142bcb4b4: xor rcx, r10
    rcx = t120;

    // 0x142bcb4b9: or rcx, r8
    rcx = t121;

    // 0x142bcb4bc: sete dil
    rdi = t122;

    // 0x142bcb4ca: mov r9, r11
    r9 = v9544;

    // 0x142bcb4cd: xor r9, r8
    r9 = t123;

    // 0x142bcb4d0: imul r9, r8
    r9 = t124;

    // 0x142bcb4d4: mov rcx, r9
    rcx = v9724;

    // 0x142bcb4d7: shr rcx, 0x3c
    rcx = t125;

    // 0x142bcb4db: mov r10, r9
    r10 = v9724;

    // 0x142bcb4de: shr r10, 0x20
    r10 = t126;

    // 0x142bcb4e2: shr r10, cl
    r10 = t127;

    // 0x142bcb4e5: xor r10, r9
    r10 = t128;

    // 0x142bcb4e8: imul r10, r8
    r10 = t129;

    // 0x142bcb4ec: xor r10, rdx
    r10 = t130;

    // 0x142bcb50c: sete dl
    rdx = t131;

    // 0x142bcb519: mov r9, rbx
    r9 = v9790;

    // 0x142bcb51c: xor r9, r8
    r9 = v9794;

    // 0x142bcb523: mov rcx, r9
    rcx = v9805;

    // 0x142bcb52a: mov rax, r9
    rax = v9805;

    // 0x142bcb534: and edx, edi
    rdx = t132;

    // 0x142bcb536: imul rdx, rsi
    rdx = t133;

    // 0x142bcb54b: mov r8, rbx
    r8 = v9790;

    // 0x142bcb54e: xor r8, rdi
    r8 = v9857;

    // 0x142bcb555: mov rcx, r8
    rcx = v9868;

    // 0x142bcb55c: mov rsi, r8
    rsi = v9868;

    // 0x142bcb57a: mov r8, rbx
    r8 = v9790;

    // 0x142bcb57d: xor r8, rdi
    r8 = v9915;

    // 0x142bcb584: mov rcx, r8
    rcx = v9926;

    // 0x142bcb58b: mov r9, r8
    r9 = v9926;

    // 0x142bcb5a2: mov rsi, rcx
    rsi = v9957;

    // 0x142bcb5cd: mov r9, qword ptr [rbp - 0x20]
    r9 = v7485;

    // 0x142bcb5e2: sub rdi, rdx
    rdi = t134;

    // 0x142bcb5e5: imul rdi, rcx
    rdi = v10039;

    // 0x142bcb5e9: mov rcx, rsi
    rcx = v9964;

    // 0x142bcb5ef: sete r11b
    r11 = t135;

    // 0x142bcb5fd: mov r8, rbx
    r8 = v9790;

    // 0x142bcb607: xor r8, rsi
    r8 = v10062;

    // 0x142bcb60e: mov rcx, r8
    rcx = v10084;

    // 0x142bcb615: mov r10, r8
    r10 = v10084;

    // 0x142bcb626: mov rcx, r9
    rcx = v10017;

    // 0x142bcb649: mov r9, rsi
    r9 = v10167;

    // 0x142bcb659: xor rbx, r8
    rbx = v10173;

    // 0x142bcb660: mov rcx, rbx
    rcx = v10182;

    // 0x142bcb667: mov r10, rbx
    r10 = v10182;

    // 0x142bcb671: mov rcx, r9
    rcx = v10169;

    // 0x142bcb68e: add rdi, rdx
    rdi = t136;

    // 0x142bcb691: mov rax, r10
    rax = v10242;

    // 0x142bcb694: sub rax, rdi
    rax = t137;

    // 0x142bcb6a1: add r9, rax
    r9 = t138;

    // 0x142bcb6a8: add r9, rdi
    r9 = v10260;

    // 0x142bcb6b5: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7792;

    // 0x142bcb6b9: mov rax, rsi
    rax = v10302;

    // 0x142bcb6bc: xor rax, rdi
    rax = v10300;

    // 0x142bcb6c3: mov rcx, rax
    rcx = v10313;

    // 0x142bcb6ca: mov rdx, rax
    rdx = v10313;

    // 0x142bcb6e1: mov r11, rsi
    r11 = v10302;

    // 0x142bcb6e4: xor r11, r8
    r11 = v10349;

    // 0x142bcb6eb: mov rcx, r11
    rcx = v10360;

    // 0x142bcb6f2: mov rax, r11
    rax = v10360;

    // 0x142bcb714: mov r8, rsi
    r8 = v10302;

    // 0x142bcb717: mov r10, rsi
    r10 = v10302;

    // 0x142bcb71a: xor r8, rdi
    r8 = v10411;

    // 0x142bcb721: mov rcx, r8
    rcx = v10424;

    // 0x142bcb728: mov r11, r8
    r11 = v10424;

    // 0x142bcb72f: shr r11, cl
    r11 = v10439;

    // 0x142bcb756: mov rsi, r12
    rsi = v8971;

    // 0x142bcb768: sub rdi, r9
    rdi = t139;

    // 0x142bcb78a: mov r11, r10
    r11 = v10415;

    // 0x142bcb78d: xor r11, r8
    r11 = v10543;

    // 0x142bcb794: mov rcx, r11
    rcx = v10554;

    // 0x142bcb79b: mov rbx, r11
    rbx = v10554;

    // 0x142bcb7cd: mov r11, r10
    r11 = v10415;

    // 0x142bcb7d0: xor r11, r8
    r11 = v10620;

    // 0x142bcb7d7: mov rcx, r11
    rcx = v10631;

    // 0x142bcb7de: mov rbx, r11
    rbx = v10631;

    // 0x142bcb7fc: sub rbx, r9
    rbx = t140;

    // 0x142bcb7ff: sub rbx, rdi
    rbx = v10698;

    // 0x142bcb80c: add rsi, rbx
    rsi = t141;

    // 0x142bcb819: mov r10, r13
    r10 = v8823;

    // 0x142bcb81c: mov r11, r13
    r11 = v8823;

    // 0x142bcb826: mov rcx, r11
    rcx = v10737;

    // 0x142bcb82d: mov rdx, r11
    rdx = v10737;

    // 0x142bcb841: mov r12, r13
    r12 = v8823;

    // 0x142bcb84b: mov rcx, r12
    rcx = v10777;

    // 0x142bcb852: mov r13, r12
    r13 = v10777;

    // 0x142bcb884: mov rbx, r10
    rbx = v10726;

    // 0x142bcb88e: mov rcx, rbx
    rcx = v10855;

    // 0x142bcb895: mov r13, rbx
    r13 = v10855;

    // 0x142bcb8c0: mov rbx, r10
    rbx = v10726;

    // 0x142bcb8ca: mov rcx, rbx
    rcx = v10922;

    // 0x142bcb8d1: mov r13, rbx
    r13 = v10922;

    // 0x142bcb8f9: mov rax, qword ptr [rbp - 0x38]
    rax = v7646;

    // 0x142bcb907: add r11, r9
    r11 = v10292;

    // 0x142bcb914: sub rbx, r11
    rbx = t142;

    // 0x142bcb930: mov r14, qword ptr [rbp - 0x50]
    r14 = v9043;

    // 0x142bcb949: mov r14, qword ptr [rbp - 0x48]
    r14 = v9103;

    // 0x142bcb95f: mov r14, qword ptr [rbp - 0x40]
    r14 = v9174;

    // 0x142bcb975: mov r14, qword ptr [rbp - 0xc8]
    r14 = v9234;

    // 0x142bcb98e: mov r8, rcx
    r8 = v11116;

    // 0x142bcb99b: mov rax, r10
    rax = v10726;

    // 0x142bcb9a5: mov rcx, rax
    rcx = v11136;

    // 0x142bcb9ac: mov r13, rax
    r13 = v11136;

    // 0x142bcb9c0: sub r13, r9
    r13 = t143;

    // 0x142bcb9c3: sub r13, rdi
    r13 = v11183;

    // 0x142bcb9c6: sub r13, rsi
    r13 = v11191;

    // 0x142bcb9c9: sub r13, rbx
    r13 = v11199;

    // 0x142bcb9d6: add rcx, r13
    rcx = t144;

    // 0x142bcb9d9: add r11, qword ptr [rbp - 0x30]
    r11 = t145;

    // 0x142bcb9dd: add r11, rbx
    r11 = v11225;

    // 0x142bcb9ea: add r14, r11
    r14 = t146;

    // 0x142bcb9ed: mov rdi, r8
    rdi = v11123;

    // 0x142bcb9f8: add r14, rcx
    r14 = v11243;

    // 0x142bcba0a: mov rax, qword ptr [rbp - 0x60]
    rax = v8442;

    // 0x142bcba18: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8810;

    // 0x142bcba1c: sub r11, rdx
    r11 = t147;

    // 0x142bcba1f: add r11, rax
    r11 = v11306;

    // 0x142bcba22: mov rax, qword ptr [rbp - 0xf8]
    rax = v8838;

    // 0x142bcba29: mov rcx, rax
    rcx = v11322;

    // 0x142bcba2c: sub rcx, rdx
    rcx = t148;

    // 0x142bcba2f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10662;

    // 0x142bcba33: or rsi, qword ptr [rbp - 0x20]
    rsi = v10510;

    // 0x142bcba3b: add rdx, rcx
    rdx = v11304;

    // 0x142bcba3e: sub r11, rcx
    r11 = v11314;

    // 0x142bcba41: or rdi, qword ptr [rbp - 0x18]
    rdi = v11020;

    // 0x142bcba49: add r11, rdx
    r11 = v11347;

    // 0x142bcba4c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10149;

    // 0x142bcba60: mov r8, qword ptr [rbp - 0x40]
    r8 = v11099;

    // 0x142bcba64: sub r10, r8
    r10 = v10726;

    // 0x142bcba82: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9294;

    // 0x142bcba97: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9354;

    // 0x142bcbaac: mov r9, qword ptr [rbp - 0xd8]
    r9 = v9412;

    // 0x142bcbabb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7794;

    // 0x142bcbac6: setne r11b
    r11 = t149;

    // 0x142bcbaca: imul r9d, eax, 0x58d98e57
    r9 = t150;

    // 0x142bcbad1: mov rcx, rax
    rcx = v11322;

    // 0x142bcbad4: mov r12, qword ptr [rbp - 0x78]
    r12 = v7792;

    // 0x142bcbad8: sub r9, r12
    r9 = v11488;

    // 0x142bcbadb: mov rax, qword ptr [rbp - 0x10]
    rax = v10019;

    // 0x142bcbadf: mov r10, qword ptr [rbp - 0xa0]
    r10 = v10213;

    // 0x142bcbae6: or rax, r10
    rax = v11504;

    // 0x142bcbaed: imul r9, rax
    r9 = v11496;

    // 0x142bcbaf1: add r9, r12
    r9 = v11526;

    // 0x142bcbaf4: mov r12, qword ptr [rbp - 0x68]
    r12 = v8247;

    // 0x142bcbaf8: sub r12, r9
    r12 = t151;

    // 0x142bcbaff: add r12, r9
    r12 = v11530;

    // 0x142bcbb02: mov rax, qword ptr [rbp - 0x100]
    rax = v8729;

    // 0x142bcbb09: sub rax, r12
    rax = t152;

    // 0x142bcbb10: or rdi, rsi
    rdi = v11336;

    // 0x142bcbb13: or r11b, bl
    r11 = t149;

    // 0x142bcbb16: and r11b, r13b
    r11 = t153;

    // 0x142bcbb1d: or rdi, rsi
    rdi = v11595;

    // 0x142bcbb20: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11397;

    // 0x142bcbb28: add rsi, r8
    rsi = v11395;

    // 0x142bcbb2b: mov r9, qword ptr [rbp - 0x80]
    r9 = v7794;

    // 0x142bcbb33: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8825;

    // 0x142bcbb3a: sub rsi, r15
    rsi = v11631;

    // 0x142bcbb41: add rsi, r15
    rsi = v11442;

    // 0x142bcbb48: mov rsi, rcx
    rsi = v11492;

    // 0x142bcbb4b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11082;

    // 0x142bcbb4f: sub rsi, rcx
    rsi = v11664;

    // 0x142bcbb56: add rsi, rcx
    rsi = v11666;

    // 0x142bcbb79: add rcx, qword ptr [rbp - 0xf0]
    rcx = v8965;

    // 0x142bcbb87: add rax, r12
    rax = v11552;

    // 0x142bcbb91: mov rax, qword ptr [rbp - 0xd0]
    rax = v9544;

    // 0x142bcbb98: sub rax, rdx
    rax = v11754;

    // 0x142bcbb9f: add rax, rdx
    rax = v11436;

    // 0x142bcbba9: mov rax, qword ptr [rbp - 0x110]
    rax = v8853;

    // 0x142bcbbb0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11048;

    // 0x142bcbbb7: sub rax, rcx
    rax = v11787;

    // 0x142bcbbbe: add rax, rcx
    rax = v11789;

    // 0x142bcbbc8: mov rax, qword ptr [rbp - 0x118]
    rax = v8866;

    // 0x142bcbbcf: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9790;

    // 0x142bcbbd6: sub rax, rcx
    rax = v11822;

    // 0x142bcbbdd: add rax, rcx
    rax = v11824;

    // 0x142bcbbe7: mov rax, qword ptr [rbp - 0x120]
    rax = v8879;

    // 0x142bcbbee: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11065;

    // 0x142bcbbf2: sub rax, rcx
    rax = v11857;

    // 0x142bcbbf9: add rax, rcx
    rax = v11859;

    // 0x142bcbc03: mov rax, qword ptr [rbp - 0x60]
    rax = v11448;

    // 0x142bcbc30: mov r12, r9
    r12 = v11618;

    // 0x142bcbc48: mov r10, qword ptr [rbp - 0x128]
    r10 = v7428;

    // 0x142bcbc4f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8797;

    // 0x142bcbc63: add rdx, rcx
    rdx = v11965;

    // 0x142bcbc77: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11508;

    // 0x142bcbc7b: imul rcx, rdx
    rcx = v11992;

    // 0x142bcbc8f: imul rax, rdx
    rax = v12002;

    // 0x142bcbca5: sub rax, rdx
    rax = v12010;

    // 0x142bcbcba: sub rax, rsi
    rax = v12028;

    // 0x142bcbccf: sub rax, rdi
    rax = v12050;

    // 0x142bcbce7: add rcx, rdx
    rcx = v12094;

    // 0x142bcbcea: add rcx, rsi
    rcx = v12102;

    // 0x142bcbced: add rcx, rdi
    rcx = v12110;

    // 0x142bcbcf0: add rcx, r9
    rcx = v12118;

    // 0x142bcbd00: add rdx, r14
    rdx = t154;

    // 0x142bcbd0a: pop rbp
    rbp = v7399;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11916;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11973;

    // 0x14038d65a: mov rsp, r12
    rsp = v11935;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;

    // 0x14038d691: mov r12, rsp
    r12 = v12968;

    // 0x14173a96f: mov rax, qword ptr [r12]
    rax = v11268;

    // 0x14173a97d: add rcx, rax
    rcx = t161;

    // 0x14173a98e: add rdx, rax
    rdx = t162;

    // 0x14173a999: add rcx, qword ptr [r12 + 0xc0]
    rcx = t163;

    // 0x14173a9ab: add rax, rcx
    rax = t164;

    // 0x140eb627d: mov rbp, rsp
    rbp = v13060;

    // 0x140eb628f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = t165;

    // 0x140eb6297: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v13021;

    // 0x140eb62bf: seta dil
    rdi = t166;

    // 0x140eb62d1: xor rcx, r14
    rcx = t167;

    // 0x140eb62de: add rax, rcx
    rax = t168;

    // 0x140eb62eb: add rcx, rax
    rcx = t169;

    // 0x140eb62ee: imul rcx, rdi
    rcx = t170;

    // 0x140eb6300: and rsi, rdx
    rsi = t171;

    // 0x140eb6303: mov rdi, rdx
    rdi = v13084;

    // 0x140eb6306: mov r15, rdx
    r15 = v13084;

    // 0x140eb6309: shr rdi, 0x27
    rdi = t172;

    // 0x140eb6317: mov rax, rdi
    rax = v13197;

    // 0x140eb631a: mul rcx
    rax = t173;
    rdx = t174;

    // 0x140eb631d: mov rcx, rax
    rcx = v13208;

    // 0x140eb6320: imul edi, edi, 0x3462
    rdi = t175;

    // 0x140eb6326: add edi, edx
    rdi = t176;

    // 0x140eb6328: mov ebx, r15d
    rbx = t177;

    // 0x140eb632b: shl ebx, 0xe
    rbx = t178;

    // 0x140eb6338: mov rax, rsi
    rax = v13186;

    // 0x140eb633b: mul rdx
    rax = t179;
    rdx = t180;

    // 0x140eb633e: sub ebx, r15d
    rbx = t181;

    // 0x140eb6341: add edx, ebx
    rdx = t182;

    // 0x140eb6343: add rax, rcx
    rax = t183;

    // 0x140eb6350: adc edx, edi
    rdx = t184;

    // 0x140eb6352: lea rsi, [rax + rcx]
    rsi = t185;

    // 0x140eb6360: and rcx, rax
    rcx = t186;

    // 0x140eb6363: add rcx, rcx
    rcx = t187;

    // 0x140eb6366: mov r9, rsi
    r9 = v13286;

    // 0x140eb6369: sub rsi, rcx
    rsi = t188;

    // 0x140eb636c: shl edx, 0x18
    rdx = t189;

    // 0x140eb636f: mov r8, rax
    r8 = v13267;

    // 0x140eb6372: shr r8, 0x28
    r8 = t190;

    // 0x140eb6376: or r8d, edx
    r8 = t191;

    // 0x140eb6379: mov rcx, rax
    rcx = v13267;

    // 0x140eb637c: and rcx, rdi
    rcx = t192;

    // 0x140eb637f: and r9, rdi
    r9 = t193;

    // 0x140eb6382: shr rax, 0x27
    rax = t194;

    // 0x140eb6386: and eax, 0x850e42
    rax = t195;

    // 0x140eb638b: and rsi, rdi
    rsi = t196;

    // 0x140eb6393: seta dl
    rdx = t197;

    // 0x140eb6396: or edx, eax
    rdx = t198;

    // 0x140eb639b: adc r8d, 0
    r8 = t199;

    // 0x140eb63a7: sub r8d, edx
    r8 = t200;

    // 0x140eb63aa: add r8d, 0x428721
    r8 = t201;

    // 0x140eb63b1: shl r8, 0x28
    r8 = t202;

    // 0x140eb63bf: mov r9, rax
    r9 = v13420;

    // 0x140eb63c2: xor r9, rdx
    r9 = v13447;

    // 0x140eb63c9: mov rcx, r9
    rcx = v13458;

    // 0x140eb63d0: mov rdi, r9
    rdi = v13458;

    // 0x140eb63da: or r8, rsi
    r8 = t203;

    // 0x140eb63dd: mov r13, r8
    r13 = v13487;

    // 0x140eb63f8: mov r9, rax
    r9 = v13420;

    // 0x140eb63fb: xor r9, rdx
    r9 = v13518;

    // 0x140eb6402: mov rcx, r9
    rcx = v13529;

    // 0x140eb6409: mov rsi, r9
    rsi = v13529;

    // 0x140eb6434: mov r10, rax
    r10 = v13420;

    // 0x140eb6437: xor r10, r9
    r10 = v13586;

    // 0x140eb643e: mov rcx, r10
    rcx = v13597;

    // 0x140eb6445: mov rdi, r10
    rdi = v13597;

    // 0x140eb6463: mov r10, rax
    r10 = v13420;

    // 0x140eb6466: xor r10, r9
    r10 = v13644;

    // 0x140eb646d: mov rcx, r10
    rcx = v13655;

    // 0x140eb6474: mov r11, r10
    r11 = v13655;

    // 0x140eb64b5: xor rax, r9
    rax = v13736;

    // 0x140eb64bc: mov rcx, rax
    rcx = v13745;

    // 0x140eb64c3: mov r10, rax
    r10 = v13745;

    // 0x140eb64e6: mov r10, qword ptr [r12 + 8]
    r10 = v11374;

    // 0x140eb6504: seta r8b
    r8 = t204;

    // 0x140eb6512: mov r9, r10
    r9 = v13809;

    // 0x140eb6515: xor r9, rdi
    r9 = t205;

    // 0x140eb6518: imul r9, rdi
    r9 = t206;

    // 0x140eb651c: mov rcx, r9
    rcx = v13854;

    // 0x140eb651f: shr rcx, 0x3c
    rcx = t207;

    // 0x140eb6523: mov rsi, r9
    rsi = v13854;

    // 0x140eb6526: shr rsi, 0x20
    rsi = t208;

    // 0x140eb652a: shr rsi, cl
    rsi = t209;

    // 0x140eb652d: xor rsi, r9
    rsi = t210;

    // 0x140eb6530: imul rsi, rdi
    rsi = t211;

    // 0x140eb653e: mov r9, r10
    r9 = v13809;

    // 0x140eb6541: mov rdx, r10
    rdx = v13809;

    // 0x140eb6544: xor r9, rdi
    r9 = t212;

    // 0x140eb6547: imul r9, rdi
    r9 = t213;

    // 0x140eb654b: mov rcx, r9
    rcx = v13907;

    // 0x140eb654e: shr rcx, 0x3c
    rcx = t214;

    // 0x140eb6552: mov r10, r9
    r10 = v13907;

    // 0x140eb6555: shr r10, 0x20
    r10 = t215;

    // 0x140eb6559: shr r10, cl
    r10 = t216;

    // 0x140eb655c: xor r10, r9
    r10 = t217;

    // 0x140eb655f: imul r10, rdi
    r10 = t218;

    // 0x140eb6563: xor r10, rsi
    r10 = t219;

    // 0x140eb6570: xor rdi, r10
    rdi = t220;

    // 0x140eb657d: mov r11, rdx
    r11 = v13898;

    // 0x140eb6580: xor r11, r10
    r11 = t221;

    // 0x140eb6583: imul r11, r10
    r11 = t222;

    // 0x140eb6587: mov rcx, r11
    rcx = v13974;

    // 0x140eb658a: shr rcx, 0x3c
    rcx = t223;

    // 0x140eb658e: mov r9, r11
    r9 = v13974;

    // 0x140eb6591: shr r9, 0x20
    r9 = t224;

    // 0x140eb6595: shr r9, cl
    r9 = t225;

    // 0x140eb6598: xor r9, r11
    r9 = t226;

    // 0x140eb659b: imul r9, r10
    r9 = t227;

    // 0x140eb659f: xor r9, rsi
    r9 = t228;

    // 0x140eb65ac: mov r11, rdx
    r11 = v13898;

    // 0x140eb65b6: xor r11, r10
    r11 = t229;

    // 0x140eb65b9: imul r11, r10
    r11 = t230;

    // 0x140eb65bd: mov rcx, r11
    rcx = v14043;

    // 0x140eb65c0: shr rcx, 0x3c
    rcx = t231;

    // 0x140eb65c4: mov rbx, r11
    rbx = v14043;

    // 0x140eb65c7: shr rbx, 0x20
    rbx = t232;

    // 0x140eb65cb: shr rbx, cl
    rbx = t233;

    // 0x140eb65d8: xor rcx, r9
    rcx = t234;

    // 0x140eb65db: or rcx, rdi
    rcx = t235;

    // 0x140eb65de: xor rbx, r11
    rbx = t236;

    // 0x140eb65e1: imul rbx, r10
    rbx = t237;

    // 0x140eb65e5: xor rbx, rsi
    rbx = t238;

    // 0x140eb65f2: xor r9, rbx
    r9 = t239;

    // 0x140eb65f5: mov r11, r14
    r11 = v13086;

    // 0x140eb65f8: mov r10d, r11d
    r10 = t240;

    // 0x140eb65fb: and r10d, r8d
    r10 = t241;

    // 0x140eb6613: sub rdi, rax
    rdi = v14150;

    // 0x140eb6616: imul rdi, r10
    rdi = t242;

    // 0x140eb661d: or r9, rcx
    r9 = t243;

    // 0x140eb6620: sete r10b
    r10 = t244;

    // 0x140eb6624: mov rbx, r10
    rbx = v14178;

    // 0x140eb6631: xor rdx, r9
    rdx = t245;

    // 0x140eb6634: imul rdx, r9
    rdx = t246;

    // 0x140eb6638: mov rcx, rdx
    rcx = v14191;

    // 0x140eb663b: shr rcx, 0x3c
    rcx = t247;

    // 0x140eb663f: mov r14, rdx
    r14 = v14191;

    // 0x140eb6642: shr r14, 0x20
    r14 = t248;

    // 0x140eb6646: shr r14, cl
    r14 = t249;

    // 0x140eb6649: and ebx, r8d
    rbx = t250;

    // 0x140eb6650: xor r14, rdx
    r14 = t251;

    // 0x140eb6653: imul r14, r9
    r14 = t252;

    // 0x140eb6657: xor r14, rsi
    r14 = t253;

    // 0x140eb6661: add rdi, rax
    rdi = v14160;

    // 0x140eb6664: mov rax, r14
    rax = v14250;

    // 0x140eb6667: sub rax, rdi
    rax = t254;

    // 0x140eb6674: add r14, rax
    r14 = t255;

    // 0x140eb6677: imul r14, rbx
    r14 = t256;

    // 0x140eb668a: seta al
    rax = t257;

    // 0x140eb668d: add r14, rdi
    r14 = t258;

    // 0x140eb669a: mov r9, r15
    r9 = v13195;

    // 0x140eb669d: xor r9, rdi
    r9 = t259;

    // 0x140eb66a0: imul r9, rdi
    r9 = t260;

    // 0x140eb66a4: mov rcx, r9
    rcx = v14338;

    // 0x140eb66a7: shr rcx, 0x3c
    rcx = t261;

    // 0x140eb66ab: mov rsi, r9
    rsi = v14338;

    // 0x140eb66ae: shr rsi, 0x20
    rsi = t262;

    // 0x140eb66b2: shr rsi, cl
    rsi = t263;

    // 0x140eb66bf: mov rbx, r15
    rbx = v13195;

    // 0x140eb66c2: xor rbx, r10
    rbx = t264;

    // 0x140eb66c5: imul rbx, r10
    rbx = t265;

    // 0x140eb66c9: mov rcx, rbx
    rcx = v14378;

    // 0x140eb66cc: shr rcx, 0x3c
    rcx = t266;

    // 0x140eb66d0: mov rdx, rbx
    rdx = v14378;

    // 0x140eb66d3: shr rdx, 0x20
    rdx = t267;

    // 0x140eb66d7: shr rdx, cl
    rdx = t268;

    // 0x140eb66da: xor rsi, r9
    rsi = t269;

    // 0x140eb66dd: imul rsi, rdi
    rsi = t270;

    // 0x140eb66e1: xor rdx, rbx
    rdx = t271;

    // 0x140eb66e4: imul rdx, r10
    rdx = t272;

    // 0x140eb66e8: xor rsi, rdx
    rsi = t273;

    // 0x140eb66f5: xor rdi, rsi
    rdi = t274;

    // 0x140eb6702: mov r9, r15
    r9 = v13195;

    // 0x140eb6705: xor r9, rsi
    r9 = t275;

    // 0x140eb6708: imul r9, rsi
    r9 = t276;

    // 0x140eb670c: mov rcx, r9
    rcx = v14456;

    // 0x140eb670f: shr rcx, 0x3c
    rcx = t277;

    // 0x140eb6713: mov r10, r9
    r10 = v14456;

    // 0x140eb6716: shr r10, 0x20
    r10 = t278;

    // 0x140eb671a: shr r10, cl
    r10 = t279;

    // 0x140eb671d: xor r10, r9
    r10 = t280;

    // 0x140eb6720: imul r10, rsi
    r10 = t281;

    // 0x140eb6724: xor r10, rdx
    r10 = t282;

    // 0x140eb6731: xor rcx, r10
    rcx = t283;

    // 0x140eb6734: mov esi, r11d
    rsi = t284;

    // 0x140eb6737: and esi, eax
    rsi = t285;

    // 0x140eb6739: movzx esi, sil
    rsi = t286;

    // 0x140eb674b: sub r8, r14
    r8 = t287;

    // 0x140eb674e: imul r8, rsi
    r8 = t288;

    // 0x140eb6752: mov r12, r8
    r12 = v14548;

    // 0x140eb6755: or rcx, rdi
    rcx = t289;

    // 0x140eb6758: sete bl
    rbx = t290;

    // 0x140eb6765: mov rdi, r15
    rdi = v13195;

    // 0x140eb676c: xor rdi, rsi
    rdi = t291;

    // 0x140eb676f: imul rdi, rsi
    rdi = t292;

    // 0x140eb6773: mov rcx, rdi
    rcx = v14585;

    // 0x140eb6776: shr rcx, 0x3c
    rcx = t293;

    // 0x140eb677a: mov r9, rdi
    r9 = v14585;

    // 0x140eb677d: shr r9, 0x20
    r9 = t294;

    // 0x140eb6781: shr r9, cl
    r9 = t295;

    // 0x140eb6784: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12977;

    // 0x140eb6788: mov r8, qword ptr [rcx]
    r8 = v13000;

    // 0x140eb678f: mov r8, qword ptr [rcx + 0x30]
    r8 = v6419;

    // 0x140eb67b4: mov r8, qword ptr [rcx + 0x100]
    r8 = v7099;

    // 0x140eb67c2: mov r8, qword ptr [rcx + 0x170]
    r8 = v7205;

    // 0x140eb67e5: mov r8, qword ptr [rbp - 0x18]
    r8 = v13169;

    // 0x140eb67ed: xor r9, rdi
    r9 = t296;

    // 0x140eb67f0: imul r9, rsi
    r9 = t297;

    // 0x140eb67f4: and al, bl
    rax = t298;

    // 0x140eb67f6: xor r9, rdx
    r9 = t299;

    // 0x140eb680b: sete cl
    rcx = t300;

    // 0x140eb680e: movzx eax, al
    rax = t301;

    // 0x140eb6811: and ecx, eax
    rcx = t302;

    // 0x140eb6813: mov r9, rcx
    r9 = v14768;

    // 0x140eb6824: mov rsi, r15
    rsi = v13195;

    // 0x140eb6827: xor rsi, rax
    rsi = t303;

    // 0x140eb682a: imul rsi, rax
    rsi = t304;

    // 0x140eb682e: mov rcx, rsi
    rcx = v14799;

    // 0x140eb6831: shr rcx, 0x3c
    rcx = t305;

    // 0x140eb6835: mov rdi, rsi
    rdi = v14799;

    // 0x140eb6838: shr rdi, 0x20
    rdi = t306;

    // 0x140eb683c: shr rdi, cl
    rdi = t307;

    // 0x140eb683f: xor rdi, rsi
    rdi = t308;

    // 0x140eb6842: imul rdi, rax
    rdi = t309;

    // 0x140eb6846: xor rdi, rdx
    rdi = t310;

    // 0x140eb684d: mov rax, rdi
    rax = v14839;

    // 0x140eb6850: sub rax, r14
    rax = t311;

    // 0x140eb6853: sub rax, r12
    rax = t312;

    // 0x140eb6864: add r15, rax
    r15 = t313;

    // 0x140eb6871: mov rsi, r10
    rsi = v14655;

    // 0x140eb6874: xor rsi, rax
    rsi = v14896;

    // 0x140eb687b: mov rcx, rsi
    rcx = v14907;

    // 0x140eb6882: mov rdx, rsi
    rdx = v14907;

    // 0x140eb6899: mov r8, r10
    r8 = v14655;

    // 0x140eb689c: xor r8, rdi
    r8 = v14943;

    // 0x140eb68a3: mov rcx, r8
    rcx = v14954;

    // 0x140eb68aa: mov rsi, r8
    rsi = v14954;

    // 0x140eb68cc: mov rdi, r10
    rdi = v14655;

    // 0x140eb68cf: xor rdi, rax
    rdi = v15005;

    // 0x140eb68d6: mov rcx, rdi
    rcx = v15016;

    // 0x140eb68dd: mov r8, rdi
    r8 = v15016;

    // 0x140eb68e4: shr r8, cl
    r8 = v15031;

    // 0x140eb6918: mov rdi, r10
    rdi = v14655;

    // 0x140eb691b: xor rdi, rsi
    rdi = v15088;

    // 0x140eb6922: mov rcx, rdi
    rcx = v15099;

    // 0x140eb6929: mov r8, rdi
    r8 = v15099;

    // 0x140eb694a: imul r15, r9
    r15 = t314;

    // 0x140eb694e: mov r9, qword ptr [rbp - 0x20]
    r9 = v13119;

    // 0x140eb6952: mov esi, r9d
    rsi = t315;

    // 0x140eb6955: and sil, r11b
    rsi = t316;

    // 0x140eb6958: add r12, r15
    r12 = t317;

    // 0x140eb695b: add r12, r14
    r12 = t318;

    // 0x140eb6968: sub r8, r12
    r8 = t319;

    // 0x140eb696b: movzx esi, sil
    rsi = t320;

    // 0x140eb6973: imul r8, rsi
    r8 = t321;

    // 0x140eb6980: mov rdi, rsi
    rdi = v15230;

    // 0x140eb698d: xor r10, rsi
    r10 = v15234;

    // 0x140eb6994: mov rcx, r10
    rcx = v15243;

    // 0x140eb699b: mov rax, r10
    rax = v15243;

    // 0x140eb69a8: mov rcx, rdi
    rcx = v15272;

    // 0x140eb69bf: mov rsi, r11
    rsi = v14115;

    // 0x140eb69c2: xor r9, r11
    r9 = t322;

    // 0x140eb69c9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14616;

    // 0x140eb69cd: mov rdi, rdx
    rdi = v15321;

    // 0x140eb69d0: sub rdi, r9
    rdi = t323;

    // 0x140eb69dd: add r11, rdi
    r11 = t324;

    // 0x140eb69e0: mov r13, qword ptr [rbp - 0x68]
    r13 = v14525;

    // 0x140eb69e4: imul r11, r13
    r11 = t325;

    // 0x140eb69e8: sub rdi, r11
    rdi = t326;

    // 0x140eb69f5: add r9, rdi
    r9 = t327;

    // 0x140eb69fc: add rdi, rax
    rdi = t328;

    // 0x140eb69ff: sub rax, r14
    rax = t329;

    // 0x140eb6a02: sub rax, qword ptr [rbp - 0x10]
    rax = t330;

    // 0x140eb6a06: sub rax, r15
    rax = t331;

    // 0x140eb6a09: sub rax, r8
    rax = t332;

    // 0x140eb6a16: add r14, rax
    r14 = t333;

    // 0x140eb6a19: add r12, rdx
    r12 = t334;

    // 0x140eb6a1c: add r12, r8
    r12 = t335;

    // 0x140eb6a29: add rax, r12
    rax = t336;

    // 0x140eb6a2c: mov rdx, rcx
    rdx = v15279;

    // 0x140eb6a37: add rax, r14
    rax = v15446;

    // 0x140eb6a3a: mov r9, rax
    r9 = v15471;

    // 0x140eb6a4b: mov rax, rsi
    rax = v15301;

    // 0x140eb6a4e: xor r14, rsi
    r14 = t337;

    // 0x140eb6a5b: xor rcx, rsi
    rcx = t338;

    // 0x140eb6a62: mov r8d, eax
    r8 = t339;

    // 0x140eb6a65: not r8b
    r8 = t340;

    // 0x140eb6a68: or r8b, byte ptr [rbp - 1]
    r8 = t341;

    // 0x140eb6a6c: mov rax, qword ptr [rbp - 0xb0]
    rax = v13898;

    // 0x140eb6a73: mov rcx, qword ptr [rbp - 0x78]
    rcx = v14642;

    // 0x140eb6a77: sub rax, rcx
    rax = v15535;

    // 0x140eb6a7a: movzx r8d, r8b
    r8 = t342;

    // 0x140eb6a7e: and r8d, 1
    r8 = t343;

    // 0x140eb6a82: or r8, rdx
    r8 = v15552;

    // 0x140eb6a85: imul rax, r8
    rax = t344;

    // 0x140eb6a89: add rax, rcx
    rax = v15566;

    // 0x140eb6a8c: mov r12, qword ptr [rbp - 0x30]
    r12 = v12977;

    // 0x140eb6a99: mov rax, qword ptr [rbp - 0x80]
    rax = v14629;

    // 0x140eb6a9d: sub rax, r14
    rax = t345;

    // 0x140eb6aaa: add r15, rax
    r15 = t346;

    // 0x140eb6ab7: add rax, r14
    rax = t347;

    // 0x140eb6aba: imul r15, r8
    r15 = t348;

    // 0x140eb6abe: add rax, r15
    rax = t349;

    // 0x140eb6ac6: mov rax, qword ptr [rbp - 0x70]
    rax = v13195;

    // 0x140eb6aca: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13487;

    // 0x140eb6ad1: sub rax, rdx
    rax = t350;

    // 0x140eb6ad4: imul rax, r8
    rax = t351;

    // 0x140eb6ad8: add rax, rdx
    rax = t352;

    // 0x140eb6ae3: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v14121;

    // 0x140eb6aea: or rbx, qword ptr [rbp - 0x38]
    rbx = t353;

    // 0x140eb6aff: imul r9, rbx
    r9 = t354;

    // 0x140eb6b0d: add r14, r9
    r14 = t355;

    // 0x140eb6b10: mov rsi, r13
    rsi = v15343;

    // 0x140eb6b13: imul r14, r13
    r14 = t356;

    // 0x140eb6b17: sub r9, r14
    r9 = t357;

    // 0x140eb6b24: lea r15, [r9 + rax]
    r15 = t358;

    // 0x140eb6b28: mov rcx, qword ptr [rbp - 0x60]
    rcx = v14768;

    // 0x140eb6b2c: imul r15, rcx
    r15 = t359;

    // 0x140eb6b30: sub r9, r15
    r9 = t360;

    // 0x140eb6b3d: add r13, r9
    r13 = t361;

    // 0x140eb6b40: mov rax, qword ptr [rbp - 0x58]
    rax = v15199;

    // 0x140eb6b44: imul r13, rax
    r13 = t362;

    // 0x140eb6b48: or rax, rsi
    rax = t363;

    // 0x140eb6b4b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v14670;

    // 0x140eb6b52: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14696;

    // 0x140eb6b59: sub rsi, rdx
    rsi = v15778;

    // 0x140eb6b5c: mov r10, qword ptr [rbp - 0x48]
    r10 = v15279;

    // 0x140eb6b60: or rax, r10
    rax = v15771;

    // 0x140eb6b63: or rax, rbx
    rax = t364;

    // 0x140eb6b66: or rax, rcx
    rax = t365;

    // 0x140eb6b69: imul rax, rsi
    rax = t366;

    // 0x140eb6b6d: add rax, rdx
    rax = v15813;

    // 0x140eb6b78: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v14683;

    // 0x140eb6b7f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v15505;

    // 0x140eb6b83: sub rsi, rdx
    rsi = t367;

    // 0x140eb6b90: add rax, rsi
    rax = t368;

    // 0x140eb6b93: imul rax, r8
    rax = t369;

    // 0x140eb6ba1: add r8, rdx
    r8 = t370;

    // 0x140eb6ba4: add r8, rax
    r8 = t371;

    // 0x140eb6baf: mov rax, qword ptr [rbp - 0x40]
    rax = v15359;

    // 0x140eb6bb3: add rax, qword ptr [rbp - 0x18]
    rax = t372;

    // 0x140eb6bb7: imul rax, rcx
    rax = t373;

    // 0x140eb6bbb: sub rdi, rax
    rdi = t374;

    // 0x140eb6bbe: mov rcx, rax
    rcx = v15901;

    // 0x140eb6bcb: add rax, rdi
    rax = t375;

    // 0x140eb6bce: add r11, qword ptr [rbp - 0x20]
    r11 = t376;

    // 0x140eb6bd2: add r11, rcx
    r11 = t377;

    // 0x140eb6bdf: add rcx, r11
    rcx = t378;

    // 0x140eb6be6: add rcx, rax
    rcx = v15943;

    // 0x140eb6bfb: add rax, qword ptr [rbp - 0xc0]
    rax = t379;

    // 0x140eb6c02: imul rax, qword ptr [rbp - 0x38]
    rax = t380;

    // 0x140eb6c07: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v14657;

    // 0x140eb6c0e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14616;

    // 0x140eb6c12: add rdi, rsi
    rdi = t381;

    // 0x140eb6c1f: add rcx, rdi
    rcx = t382;

    // 0x140eb6c22: add rcx, rax
    rcx = t383;

    // 0x140eb6c37: imul rax, rbx
    rax = t384;

    // 0x140eb6c3b: sub r9, r13
    r9 = t385;

    // 0x140eb6c48: add r9, rcx
    r9 = t386;

    // 0x140eb6c4f: add rax, rsi
    rax = t387;

    // 0x140eb6c52: add rax, r14
    rax = t388;

    // 0x140eb6c55: add rax, r15
    rax = t389;

    // 0x140eb6c58: add rax, r13
    rax = t390;

    // 0x140eb6c5b: add rax, r9
    rax = v16081;

    // 0x140eb6c68: add rcx, rax
    rcx = t391;

    // 0x140eb6c6b: add rcx, qword ptr [rbp - 0x10]
    rcx = t392;

    // 0x140eb6c76: pop rbp
    rbp = v12160;

    // 0x1404941fb: mov rsp, r12
    rsp = v15578;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15570;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15636;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6687;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15671;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15817;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15872;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049420b: ret
    rsp = 0x7fff001ff0b0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t407;
    *(uint8_t*)0x7fff001fee96 = t408;
    *(uint8_t*)0x7fff001fee95 = t409;
    *(uint8_t*)0x7fff001fee94 = t410;
    *(uint8_t*)0x7fff001fee93 = t411;
    *(uint8_t*)0x7fff001fee92 = t412;
    *(uint8_t*)0x7fff001fee91 = t413;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t428;
    *(uint8_t*)0x7fff001fef2e = t429;
    *(uint8_t*)0x7fff001fef2d = t430;
    *(uint8_t*)0x7fff001fef2c = t431;
    *(uint8_t*)0x7fff001fef2b = t432;
    *(uint8_t*)0x7fff001fef2a = t433;
    *(uint8_t*)0x7fff001fef29 = t434;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t435;
    *(uint8_t*)0x7fff001fef3e = t436;
    *(uint8_t*)0x7fff001fef3d = t437;
    *(uint8_t*)0x7fff001fef3c = t438;
    *(uint8_t*)0x7fff001fef3b = t439;
    *(uint8_t*)0x7fff001fef3a = t440;
    *(uint8_t*)0x7fff001fef39 = t441;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t456;
    *(uint8_t*)0x7fff001fef96 = t457;
    *(uint8_t*)0x7fff001fef95 = t458;
    *(uint8_t*)0x7fff001fef94 = t459;
    *(uint8_t*)0x7fff001fef93 = t460;
    *(uint8_t*)0x7fff001fef92 = t461;
    *(uint8_t*)0x7fff001fef91 = t462;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t463;
    *(uint8_t*)0x7fff001fef9e = t464;
    *(uint8_t*)0x7fff001fef9d = t465;
    *(uint8_t*)0x7fff001fef9c = t466;
    *(uint8_t*)0x7fff001fef9b = t467;
    *(uint8_t*)0x7fff001fef9a = t468;
    *(uint8_t*)0x7fff001fef99 = t469;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403cebbf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140022601: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140022612: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14174f5dc: push rbp
    *(uint8_t*)0x7fff001fee37 = t449;
    *(uint8_t*)0x7fff001fee36 = t450;
    *(uint8_t*)0x7fff001fee35 = t451;
    *(uint8_t*)0x7fff001fee34 = t452;
    *(uint8_t*)0x7fff001fee33 = t453;
    *(uint8_t*)0x7fff001fee32 = t454;
    *(uint8_t*)0x7fff001fee31 = t455;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14174f693: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2954;

    // 0x14174f6c6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x14174f6dd: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v3052;

    // 0x14174f729: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14174f730: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3156;

    // 0x14174f756: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe50d07f06cfccd93;

    // 0x14174f76a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe50d07f06cfccd94;

    // 0x14174f791: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x14174f799: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3288;

    // 0x14174f7a5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t477;
    *(uint8_t*)0x7fff001fee16 = t478;
    *(uint8_t*)0x7fff001fee15 = t479;
    *(uint8_t*)0x7fff001fee14 = t480;
    *(uint8_t*)0x7fff001fee13 = t481;
    *(uint8_t*)0x7fff001fee12 = t482;
    *(uint8_t*)0x7fff001fee11 = t483;
    *(uint64_t*)0x7fff001fee10 = v3301;

    // 0x14174f7ae: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t484;
    *(uint8_t*)0x7fff001fed5e = t485;
    *(uint8_t*)0x7fff001fed5d = t486;
    *(uint8_t*)0x7fff001fed5c = t487;
    *(uint8_t*)0x7fff001fed5b = t488;
    *(uint8_t*)0x7fff001fed5a = t489;
    *(uint8_t*)0x7fff001fed59 = t490;
    *(uint64_t*)0x7fff001fed58 = v3314;

    // 0x14174f7ba: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3327;

    // 0x14174f7c3: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t491;
    *(uint8_t*)0x7fff001fed8e = t492;
    *(uint8_t*)0x7fff001fed8d = t493;
    *(uint8_t*)0x7fff001fed8c = t494;
    *(uint8_t*)0x7fff001fed8b = t495;
    *(uint8_t*)0x7fff001fed8a = t496;
    *(uint8_t*)0x7fff001fed89 = t497;
    *(uint64_t*)0x7fff001fed88 = v3340;

    // 0x14174f7d2: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t498;
    *(uint8_t*)0x7fff001fed6e = t499;
    *(uint8_t*)0x7fff001fed6d = t500;
    *(uint8_t*)0x7fff001fed6c = t501;
    *(uint8_t*)0x7fff001fed6b = t502;
    *(uint8_t*)0x7fff001fed6a = t503;
    *(uint8_t*)0x7fff001fed69 = t504;
    *(uint64_t*)0x7fff001fed68 = v3353;

    // 0x14174f7e1: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3366;

    // 0x14174f7ed: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t505;
    *(uint8_t*)0x7fff001fed36 = t506;
    *(uint8_t*)0x7fff001fed35 = t507;
    *(uint8_t*)0x7fff001fed34 = t508;
    *(uint8_t*)0x7fff001fed33 = t509;
    *(uint8_t*)0x7fff001fed32 = t510;
    *(uint8_t*)0x7fff001fed31 = t511;
    *(uint64_t*)0x7fff001fed30 = v3379;

    // 0x14174f7fc: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t512;
    *(uint8_t*)0x7fff001fed1e = t513;
    *(uint8_t*)0x7fff001fed1d = t514;
    *(uint8_t*)0x7fff001fed1c = t515;
    *(uint8_t*)0x7fff001fed1b = t516;
    *(uint8_t*)0x7fff001fed1a = t517;
    *(uint8_t*)0x7fff001fed19 = t518;
    *(uint64_t*)0x7fff001fed18 = v3392;

    // 0x14174f80b: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t519;
    *(uint8_t*)0x7fff001fed26 = t520;
    *(uint8_t*)0x7fff001fed25 = t521;
    *(uint8_t*)0x7fff001fed24 = t522;
    *(uint8_t*)0x7fff001fed23 = t523;
    *(uint8_t*)0x7fff001fed22 = t524;
    *(uint8_t*)0x7fff001fed21 = t525;
    *(uint64_t*)0x7fff001fed20 = v3405;

    // 0x14174f81a: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t526;
    *(uint8_t*)0x7fff001fed46 = t527;
    *(uint8_t*)0x7fff001fed45 = t528;
    *(uint8_t*)0x7fff001fed44 = t529;
    *(uint8_t*)0x7fff001fed43 = t530;
    *(uint8_t*)0x7fff001fed42 = t531;
    *(uint8_t*)0x7fff001fed41 = t532;
    *(uint64_t*)0x7fff001fed40 = v3418;

    // 0x14174f829: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t533;
    *(uint8_t*)0x7fff001fed66 = t534;
    *(uint8_t*)0x7fff001fed65 = t535;
    *(uint8_t*)0x7fff001fed64 = t536;
    *(uint8_t*)0x7fff001fed63 = t537;
    *(uint8_t*)0x7fff001fed62 = t538;
    *(uint8_t*)0x7fff001fed61 = t539;
    *(uint64_t*)0x7fff001fed60 = v3431;

    // 0x14174f838: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t540;
    *(uint8_t*)0x7fff001fedee = t541;
    *(uint8_t*)0x7fff001feded = t542;
    *(uint8_t*)0x7fff001fedec = t543;
    *(uint8_t*)0x7fff001fedeb = t544;
    *(uint8_t*)0x7fff001fedea = t545;
    *(uint8_t*)0x7fff001fede9 = t546;
    *(uint64_t*)0x7fff001fede8 = v3444;

    // 0x14174f84a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3459;

    // 0x14174f87b: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x14174f8a5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x96710c2c651846c6;

    // 0x14174f8ba: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3590;

    // 0x14174f8ca: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb8c85f56ca0ca498;

    // 0x14174f8d0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3620;

    // 0x14174f8e0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb8c85f56ca0ca497;

    // 0x14174f8e9: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3650;

    // 0x14174f90c: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3586;

    // 0x14174f955: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v3186;

    // 0x14174fa61: cmp rdi, r11
    *(bytes<0>*)<sym> = v4077;

    // 0x14174fa6a: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14174fa7c: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4152;

    // 0x14174fae2: mov qword ptr [rcx + r14], rax
    *(uint64_t*)0x7fff001fed10 = v4255;

    // 0x14174faf3: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x14174fb20: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4338;

    // 0x14174fc28: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4637;

    // 0x14174fc73: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4727;

    // 0x14174fd70: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5019;

    // 0x14174fd88: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v4853;

    // 0x14174fdc3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3387a91593a65190;

    // 0x14174fdf6: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5184;

    // 0x14174ff31: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5555;

    // 0x14174ff96: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4998;

    // 0x14174ffb1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5628;

    // 0x141750091: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6054;

    // 0x141750099: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v6054;

    // 0x14175009c: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
    *(uint64_t*)0x7fff001fee48 = v6036;

    // 0x141750182: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6325;

    // 0x1417501b2: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v6419;

    // 0x1417501c4: mov qword ptr [r11 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v6454;

    // 0x1417501ce: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t561;
    *(uint8_t*)0x7fff001feece = t562;
    *(uint8_t*)0x7fff001feecd = t563;
    *(uint8_t*)0x7fff001feecc = t564;
    *(uint8_t*)0x7fff001feecb = t565;
    *(uint8_t*)0x7fff001feeca = t566;
    *(uint8_t*)0x7fff001feec9 = t567;
    *(uint64_t*)0x7fff001feec8 = v6481;

    // 0x141750201: mov qword ptr [r11 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v6534;

    // 0x141750244: or ebx, r15d
    *(bytes<0>*)<sym> = t568;

    // 0x141750247: cmp rsi, r9
    *(bytes<0>*)<sym> = t569;

    // 0x14175024a: adc r11d, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x141750250: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6587;

    // 0x141750253: sbb r11d, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x14175026e: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t572;
    *(uint8_t*)0x7fff001fef2e = t573;
    *(uint8_t*)0x7fff001fef2d = t574;
    *(uint8_t*)0x7fff001fef2c = t575;
    *(uint8_t*)0x7fff001fef2b = t576;
    *(uint8_t*)0x7fff001fef2a = t577;
    *(uint8_t*)0x7fff001fef29 = t578;
    *(uint64_t*)0x7fff001fef28 = v6687;

    // 0x1417502b4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t579;
    *(uint8_t*)0x7fff001fedf6 = t580;
    *(uint8_t*)0x7fff001fedf5 = t581;
    *(uint8_t*)0x7fff001fedf4 = t582;
    *(uint8_t*)0x7fff001fedf3 = t583;
    *(uint8_t*)0x7fff001fedf2 = t584;
    *(uint8_t*)0x7fff001fedf1 = t585;
    *(uint64_t*)0x7fff001fedf0 = v6745;

    // 0x1417502d2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t586;
    *(uint8_t*)0x7fff001fedee = t587;
    *(uint8_t*)0x7fff001feded = t588;
    *(uint8_t*)0x7fff001fedec = t589;
    *(uint8_t*)0x7fff001fedeb = t590;
    *(uint8_t*)0x7fff001fedea = t591;
    *(uint8_t*)0x7fff001fede9 = t592;
    *(uint64_t*)0x7fff001fede8 = v6794;

    // 0x141750390: mov qword ptr [rsi + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7026;

    // 0x1417503c7: mov qword ptr [rsi + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t593;
    *(uint8_t*)0x7fff001fef46 = t594;
    *(uint8_t*)0x7fff001fef45 = t595;
    *(uint8_t*)0x7fff001fef44 = t596;
    *(uint8_t*)0x7fff001fef43 = t597;
    *(uint8_t*)0x7fff001fef42 = t598;
    *(uint8_t*)0x7fff001fef41 = t599;
    *(uint64_t*)0x7fff001fef40 = v7099;

    // 0x141750407: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t600;
    *(uint8_t*)0x7fff001fefb6 = t601;
    *(uint8_t*)0x7fff001fefb5 = t602;
    *(uint8_t*)0x7fff001fefb4 = t603;
    *(uint8_t*)0x7fff001fefb3 = t604;
    *(uint8_t*)0x7fff001fefb2 = t605;
    *(uint8_t*)0x7fff001fefb1 = t606;
    *(uint64_t*)0x7fff001fefb0 = v7205;

    // 0x141750440: mov qword ptr [rsi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7260;

    // 0x142bcada3: push rbp
    *(uint8_t*)0x7fff001fee37 = t607;
    *(uint8_t*)0x7fff001fee36 = t608;
    *(uint8_t*)0x7fff001fee35 = t609;
    *(uint8_t*)0x7fff001fee34 = t610;
    *(uint8_t*)0x7fff001fee33 = t611;
    *(uint8_t*)0x7fff001fee32 = t612;
    *(uint8_t*)0x7fff001fee31 = t613;
    *(uint64_t*)0x7fff001fee30 = v7399;

    // 0x142bcadbe: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v7428;

    // 0x142bcade7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3f0f426279d5a5e9;

    // 0x142bcadfa: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3f0f426279d5a5ea;

    // 0x142bcae04: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7485;

    // 0x142bcae25: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x81;
    *(uint8_t*)0x7fff001fedae = 0xbf;
    *(uint8_t*)0x7fff001fedad = 0x84;
    *(uint8_t*)0x7fff001fedac = 0x3c;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0x37;
    *(uint8_t*)0x7fff001feda9 = 0x70;
    *(uint64_t*)0x7fff001feda8 = v7426;

    // 0x142bcae53: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xce3efcb92879b4e4;

    // 0x142bcae59: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7577;

    // 0x142bcae8d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xae064672d0d98804;

    // 0x142bcae96: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7646;

    // 0x142bcaed1: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x63;
    *(uint8_t*)0x7fff001fedc6 = 0x48;
    *(uint8_t*)0x7fff001fedc5 = 0x18;
    *(uint8_t*)0x7fff001fedc4 = 0xe9;
    *(uint8_t*)0x7fff001fedc3 = 0x62;
    *(uint8_t*)0x7fff001fedc2 = 0xfe;
    *(uint8_t*)0x7fff001fedc1 = 0xcb;
    *(uint64_t*)0x7fff001fedc0 = v7509;

    // 0x142bcaee8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7753;

    // 0x142bcaf1a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7792;

    // 0x142bcaf48: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7862;

    // 0x142bcaf75: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v7794;

    // 0x142bcaf95: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7963;

    // 0x142bcafa4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7995;

    // 0x142bcafab: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcafdb: cmp qword ptr [rbp - 0x68], r13
    *(bytes<0>*)<sym> = v7862;

    // 0x142bcb005: cmp rdi, r13
    *(bytes<0>*)<sym> = v7904;

    // 0x142bcb022: cmp r9, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v7981;

    // 0x142bcb03a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x1;
    *(uint8_t*)0x7fff001fedce = 0x52;
    *(uint8_t*)0x7fff001fedcd = 0xab;
    *(uint8_t*)0x7fff001fedcc = 0xe7;
    *(uint8_t*)0x7fff001fedcb = 0x9d;
    *(uint8_t*)0x7fff001fedca = 0xb8;
    *(uint8_t*)0x7fff001fedc9 = 0xe8;
    *(uint64_t*)0x7fff001fedc8 = v8247;

    // 0x142bcb062: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8303;

    // 0x142bcb0dc: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcb0e5: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcb111: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8442;

    // 0x142bcb129: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcb136: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcb140: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcb178: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xaf;
    *(uint8_t*)0x7fff001fed36 = 0x80;
    *(uint8_t*)0x7fff001fed35 = 0x68;
    *(uint8_t*)0x7fff001fed34 = 0x9b;
    *(uint8_t*)0x7fff001fed33 = 0x3e;
    *(uint8_t*)0x7fff001fed32 = 0xaf;
    *(uint8_t*)0x7fff001fed31 = 0xcd;
    *(uint64_t*)0x7fff001fed30 = v8729;

    // 0x142bcb1a5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x67;
    *(uint8_t*)0x7fff001fee06 = 0xd9;
    *(uint8_t*)0x7fff001fee05 = 0x66;
    *(uint8_t*)0x7fff001fee04 = 0x4b;
    *(uint8_t*)0x7fff001fee03 = 0xa7;
    *(uint8_t*)0x7fff001fee02 = 0xd4;
    *(uint8_t*)0x7fff001fee01 = 0xbe;
    *(uint64_t*)0x7fff001fee00 = v8797;

    // 0x142bcb1ad: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t614;
    *(uint8_t*)0x7fff001fedde = t615;
    *(uint8_t*)0x7fff001feddd = t616;
    *(uint8_t*)0x7fff001feddc = t617;
    *(uint8_t*)0x7fff001feddb = t618;
    *(uint8_t*)0x7fff001fedda = t619;
    *(uint8_t*)0x7fff001fedd9 = t620;
    *(uint64_t*)0x7fff001fedd8 = v8810;

    // 0x142bcb1b9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t621;
    *(uint8_t*)0x7fff001fed2e = t622;
    *(uint8_t*)0x7fff001fed2d = t623;
    *(uint8_t*)0x7fff001fed2c = t624;
    *(uint8_t*)0x7fff001fed2b = t625;
    *(uint8_t*)0x7fff001fed2a = t626;
    *(uint8_t*)0x7fff001fed29 = t627;
    *(uint64_t*)0x7fff001fed28 = v8825;

    // 0x142bcb1c7: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t628;
    *(uint8_t*)0x7fff001fed3e = t629;
    *(uint8_t*)0x7fff001fed3d = t630;
    *(uint8_t*)0x7fff001fed3c = t631;
    *(uint8_t*)0x7fff001fed3b = t632;
    *(uint8_t*)0x7fff001fed3a = t633;
    *(uint8_t*)0x7fff001fed39 = t634;
    *(uint64_t*)0x7fff001fed38 = v8838;

    // 0x142bcb1dc: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t635;
    *(uint8_t*)0x7fff001fed26 = t636;
    *(uint8_t*)0x7fff001fed25 = t637;
    *(uint8_t*)0x7fff001fed24 = t638;
    *(uint8_t*)0x7fff001fed23 = t639;
    *(uint8_t*)0x7fff001fed22 = t640;
    *(uint8_t*)0x7fff001fed21 = t641;
    *(uint64_t*)0x7fff001fed20 = v8853;

    // 0x142bcb1ea: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t642;
    *(uint8_t*)0x7fff001fed1e = t643;
    *(uint8_t*)0x7fff001fed1d = t644;
    *(uint8_t*)0x7fff001fed1c = t645;
    *(uint8_t*)0x7fff001fed1b = t646;
    *(uint8_t*)0x7fff001fed1a = t647;
    *(uint8_t*)0x7fff001fed19 = t648;
    *(uint64_t*)0x7fff001fed18 = v8866;

    // 0x142bcb1f8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t649;
    *(uint8_t*)0x7fff001fed16 = t650;
    *(uint8_t*)0x7fff001fed15 = t651;
    *(uint8_t*)0x7fff001fed14 = t652;
    *(uint8_t*)0x7fff001fed13 = t653;
    *(uint8_t*)0x7fff001fed12 = t654;
    *(uint8_t*)0x7fff001fed11 = t655;
    *(uint64_t*)0x7fff001fed10 = v8879;

    // 0x142bcb209: mov qword ptr [rcx + r12], rax
    *(uint64_t*)0x7fff001ff060 = v8787;

    // 0x142bcb2a5: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v9043;

    // 0x142bcb2d3: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v9103;

    // 0x142bcb2fb: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v8965;

    // 0x142bcb308: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v9174;

    // 0x142bcb336: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x92;
    *(uint8_t*)0x7fff001fed6e = 0x7f;
    *(uint8_t*)0x7fff001fed6d = 0x19;
    *(uint8_t*)0x7fff001fed6c = 0xce;
    *(uint8_t*)0x7fff001fed6b = 0xeb;
    *(uint8_t*)0x7fff001fed6a = 0x5c;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v9234;

    // 0x142bcb367: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x4c;
    *(uint8_t*)0x7fff001fed4e = 0x28;
    *(uint8_t*)0x7fff001fed4d = 0x72;
    *(uint8_t*)0x7fff001fed4c = 0xed;
    *(uint8_t*)0x7fff001fed4b = 0x64;
    *(uint8_t*)0x7fff001fed4a = 0x33;
    *(uint8_t*)0x7fff001fed49 = 0x5f;
    *(uint64_t*)0x7fff001fed48 = v9294;

    // 0x142bcb398: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x11;
    *(uint8_t*)0x7fff001fed56 = 0x2a;
    *(uint8_t*)0x7fff001fed55 = 0xf7;
    *(uint8_t*)0x7fff001fed54 = 0xed;
    *(uint8_t*)0x7fff001fed53 = 0x48;
    *(uint8_t*)0x7fff001fed52 = 0x9e;
    *(uint8_t*)0x7fff001fed51 = 0x86;
    *(uint64_t*)0x7fff001fed50 = v9354;

    // 0x142bcb3c6: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x4;
    *(uint8_t*)0x7fff001fed5e = 0x2;
    *(uint8_t*)0x7fff001fed5d = 0xd6;
    *(uint8_t*)0x7fff001fed5c = 0xd6;
    *(uint8_t*)0x7fff001fed5b = 0xbc;
    *(uint8_t*)0x7fff001fed5a = 0x45;
    *(uint8_t*)0x7fff001fed59 = 0x5e;
    *(uint64_t*)0x7fff001fed58 = v9412;

    // 0x142bcb481: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t656;
    *(uint8_t*)0x7fff001fed66 = t657;
    *(uint8_t*)0x7fff001fed65 = t658;
    *(uint8_t*)0x7fff001fed64 = t659;
    *(uint8_t*)0x7fff001fed63 = t660;
    *(uint8_t*)0x7fff001fed62 = t661;
    *(uint8_t*)0x7fff001fed61 = t662;
    *(uint64_t*)0x7fff001fed60 = v9544;

    // 0x142bcb4fb: cmp r10, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x142bcb534: and edx, edi
    *(bytes<0>*)<sym> = t664;

    // 0x142bcb5a5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc1;
    *(uint8_t*)0x7fff001fed86 = 0x7e;
    *(uint8_t*)0x7fff001fed85 = 0x14;
    *(uint8_t*)0x7fff001fed84 = 0x1c;
    *(uint8_t*)0x7fff001fed83 = 0x1e;
    *(uint8_t*)0x7fff001fed82 = 0xa6;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v9957;

    // 0x142bcb5c3: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xbb;
    *(uint8_t*)0x7fff001fed8e = 0xb9;
    *(uint8_t*)0x7fff001fed8d = 0x88;
    *(uint8_t*)0x7fff001fed8c = 0x87;
    *(uint8_t*)0x7fff001fed8b = 0x19;
    *(uint8_t*)0x7fff001fed8a = 0x32;
    *(uint8_t*)0x7fff001fed89 = 0x84;
    *(uint64_t*)0x7fff001fed88 = v9997;

    // 0x142bcb5d4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10019;

    // 0x142bcb600: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9790;

    // 0x142bcb63e: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x96;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0x6a;
    *(uint8_t*)0x7fff001fed9c = 0x3c;
    *(uint8_t*)0x7fff001fed9b = 0xdf;
    *(uint8_t*)0x7fff001fed9a = 0x10;
    *(uint8_t*)0x7fff001fed99 = 0x9c;
    *(uint64_t*)0x7fff001fed98 = v10149;

    // 0x142bcb676: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10213;

    // 0x142bcb687: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x81;
    *(uint8_t*)0x7fff001fed76 = 0xa1;
    *(uint8_t*)0x7fff001fed75 = 0x7a;
    *(uint8_t*)0x7fff001fed74 = 0x16;
    *(uint8_t*)0x7fff001fed73 = 0xe8;
    *(uint8_t*)0x7fff001fed72 = 0x44;
    *(uint8_t*)0x7fff001fed71 = 0xd1;
    *(uint64_t*)0x7fff001fed70 = v10242;

    // 0x142bcb76f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10510;

    // 0x142bcb7bc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x15820bcb68e89873;

    // 0x142bcb7ee: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v10662;

    // 0x142bcb91b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v11020;

    // 0x142bcb938: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11048;

    // 0x142bcb951: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11065;

    // 0x142bcb967: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11082;

    // 0x142bcb980: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11099;

    // 0x142bcb9f0: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11123;

    // 0x142bcba67: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v11397;

    // 0x142bcbab7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11448;

    // 0x142bcbabf: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = t665;
    *(uint8_t*)0x7fff001fee46 = t666;
    *(uint8_t*)0x7fff001fee45 = t667;
    *(uint8_t*)0x7fff001fee44 = t668;
    *(uint8_t*)0x7fff001fee43 = t669;
    *(uint8_t*)0x7fff001fee42 = t670;
    *(uint8_t*)0x7fff001fee41 = t671;
    *(uint64_t*)0x7fff001fee40 = v11268;

    // 0x142bcbac2: mov qword ptr [rcx + 8], r11
    *(uint8_t*)0x7fff001fee4f = t672;
    *(uint8_t*)0x7fff001fee4e = t673;
    *(uint8_t*)0x7fff001fee4d = t674;
    *(uint8_t*)0x7fff001fee4c = t675;
    *(uint8_t*)0x7fff001fee4b = t676;
    *(uint8_t*)0x7fff001fee4a = t677;
    *(uint8_t*)0x7fff001fee49 = t678;
    *(uint64_t*)0x7fff001fee48 = v11374;

    // 0x142bcbaca: imul r9d, eax, 0x58d98e57
    *(bytes<0>*)<sym> = t679;

    // 0x142bcbae9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11508;

    // 0x142bcbb2f: mov qword ptr [r9 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v11610;

    // 0x142bcbb44: mov qword ptr [r9 + 0x50], rsi
    *(uint64_t*)0x7fff001fee90 = v11645;

    // 0x142bcbb59: mov qword ptr [r9 + 0x88], rsi
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11680;

    // 0x142bcbb80: mov qword ptr [r9 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v11716;

    // 0x142bcbb8a: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t680;
    *(uint8_t*)0x7fff001fef36 = t681;
    *(uint8_t*)0x7fff001fef35 = t682;
    *(uint8_t*)0x7fff001fef34 = t683;
    *(uint8_t*)0x7fff001fef33 = t684;
    *(uint8_t*)0x7fff001fef32 = t685;
    *(uint8_t*)0x7fff001fef31 = t686;
    *(uint64_t*)0x7fff001fef30 = v11735;

    // 0x142bcbba2: mov qword ptr [r9 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v11768;

    // 0x142bcbbc1: mov qword ptr [r9 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v11803;

    // 0x142bcbbe0: mov qword ptr [r9 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v11838;

    // 0x142bcbbfc: mov qword ptr [r9 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v11873;

    // 0x142bcbc07: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11892;

    // 0x142bcbc29: mov qword ptr [r9 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v11916;

    // 0x142bcbc66: mov qword ptr [r9 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v11973;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v12164;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t687;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2644;
    *(uint8_t*)0x7fff001ff066 = v2645;
    *(uint8_t*)0x7fff001ff065 = v2646;
    *(uint8_t*)0x7fff001ff064 = v2647;
    *(uint8_t*)0x7fff001ff063 = v2648;
    *(uint8_t*)0x7fff001ff062 = v2649;
    *(uint8_t*)0x7fff001ff061 = v2650;
    *(uint8_t*)0x7fff001ff05f = v7214;
    *(uint8_t*)0x7fff001ff05e = v7215;
    *(uint8_t*)0x7fff001ff05d = v7216;
    *(uint8_t*)0x7fff001ff05c = v7217;
    *(uint8_t*)0x7fff001ff05b = v7218;
    *(uint8_t*)0x7fff001ff05a = v7219;
    *(uint8_t*)0x7fff001ff059 = v7220;
    *(uint128_t*)0x7fff001ff058 = v12250;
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
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t688;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2494;
    *(uint8_t*)0x7fff001feff6 = v2495;
    *(uint8_t*)0x7fff001feff5 = v2496;
    *(uint8_t*)0x7fff001feff4 = v2497;
    *(uint8_t*)0x7fff001feff3 = v2498;
    *(uint8_t*)0x7fff001feff2 = v2499;
    *(uint8_t*)0x7fff001feff1 = v2500;
    *(uint8_t*)0x7fff001feff0 = v2501;
    *(uint8_t*)0x7fff001fefef = v7108;
    *(uint8_t*)0x7fff001fefee = v7109;
    *(uint8_t*)0x7fff001fefed = v7110;
    *(uint8_t*)0x7fff001fefec = v7111;
    *(uint8_t*)0x7fff001fefeb = v7112;
    *(uint8_t*)0x7fff001fefea = v7113;
    *(uint8_t*)0x7fff001fefe9 = v7114;
    *(uint128_t*)0x7fff001fefe8 = v12461;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t689;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v11777;
    *(uint8_t*)0x7fff001fefe6 = v11778;
    *(uint8_t*)0x7fff001fefe5 = v11779;
    *(uint8_t*)0x7fff001fefe4 = v11780;
    *(uint8_t*)0x7fff001fefe3 = v11781;
    *(uint8_t*)0x7fff001fefe2 = v11782;
    *(uint8_t*)0x7fff001fefe1 = v11783;
    *(uint8_t*)0x7fff001fefdf = v11744;
    *(uint8_t*)0x7fff001fefde = v11745;
    *(uint8_t*)0x7fff001fefdd = v11746;
    *(uint8_t*)0x7fff001fefdc = v11747;
    *(uint8_t*)0x7fff001fefdb = v11748;
    *(uint8_t*)0x7fff001fefda = v11749;
    *(uint8_t*)0x7fff001fefd9 = v11750;
    *(uint128_t*)0x7fff001fefd8 = v12492;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t690;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v6696;
    *(uint8_t*)0x7fff001fefd6 = v6697;
    *(uint8_t*)0x7fff001fefd5 = v6698;
    *(uint8_t*)0x7fff001fefd4 = v6699;
    *(uint8_t*)0x7fff001fefd3 = v6700;
    *(uint8_t*)0x7fff001fefd2 = v6701;
    *(uint8_t*)0x7fff001fefd1 = v6702;
    *(uint8_t*)0x7fff001fefd0 = v6703;
    *(uint8_t*)0x7fff001fefcf = v2431;
    *(uint8_t*)0x7fff001fefce = v2432;
    *(uint8_t*)0x7fff001fefcd = v2433;
    *(uint8_t*)0x7fff001fefcc = v2434;
    *(uint8_t*)0x7fff001fefcb = v2435;
    *(uint8_t*)0x7fff001fefca = v2436;
    *(uint8_t*)0x7fff001fefc9 = v2437;
    *(uint128_t*)0x7fff001fefc8 = v12523;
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
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x3d;
    *(uint128_t*)0x7fff001fefa8 = 0x140003dc3;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef78 = 0x2;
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
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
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
    *(bytes<0>*)<sym> = t691;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2143;
    *(uint8_t*)0x7fff001fef26 = v2144;
    *(uint8_t*)0x7fff001fef25 = v2145;
    *(uint8_t*)0x7fff001fef24 = v2146;
    *(uint8_t*)0x7fff001fef23 = v2147;
    *(uint8_t*)0x7fff001fef22 = v2148;
    *(uint8_t*)0x7fff001fef21 = v2149;
    *(uint8_t*)0x7fff001fef20 = v2150;
    *(uint8_t*)0x7fff001fef1f = v6430;
    *(uint8_t*)0x7fff001fef1e = v6431;
    *(uint8_t*)0x7fff001fef1d = v6432;
    *(uint8_t*)0x7fff001fef1c = v6433;
    *(uint8_t*)0x7fff001fef1b = v6434;
    *(uint8_t*)0x7fff001fef1a = v6435;
    *(uint8_t*)0x7fff001fef19 = v6436;
    *(uint128_t*)0x7fff001fef18 = v12854;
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
    *(bytes<0>*)<sym> = t692;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v11475;
    *(uint8_t*)0x7fff001feef6 = v11476;
    *(uint8_t*)0x7fff001feef5 = v11477;
    *(uint8_t*)0x7fff001feef4 = v11478;
    *(uint8_t*)0x7fff001feef3 = v11479;
    *(uint8_t*)0x7fff001feef2 = v11480;
    *(uint8_t*)0x7fff001feef1 = v11481;
    *(uint8_t*)0x7fff001feeef = v11464;
    *(uint8_t*)0x7fff001feeee = v11465;
    *(uint8_t*)0x7fff001feeed = v11466;
    *(uint8_t*)0x7fff001feeec = v11467;
    *(uint8_t*)0x7fff001feeeb = v11468;
    *(uint8_t*)0x7fff001feeea = v11469;
    *(uint8_t*)0x7fff001feee9 = v11470;
    *(uint128_t*)0x7fff001feee8 = v12945;

    // 0x14173a980: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeef = t693;
    *(uint8_t*)0x7fff001feeee = t694;
    *(uint8_t*)0x7fff001feeed = t695;
    *(uint8_t*)0x7fff001feeec = t696;
    *(uint8_t*)0x7fff001feeeb = t697;
    *(uint8_t*)0x7fff001feeea = t698;
    *(uint8_t*)0x7fff001feee9 = t699;
    *(uint64_t*)0x7fff001feee8 = v13000;

    // 0x14173a991: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff08f = t700;
    *(uint8_t*)0x7fff001ff08e = t701;
    *(uint8_t*)0x7fff001ff08d = t702;
    *(uint8_t*)0x7fff001ff08c = t703;
    *(uint8_t*)0x7fff001ff08b = t704;
    *(uint8_t*)0x7fff001ff08a = t705;
    *(uint8_t*)0x7fff001ff089 = t706;
    *(uint64_t*)0x7fff001ff088 = v13021;

    // 0x140eb627c: push rbp
    *(uint8_t*)0x7fff001feed7 = t707;
    *(uint8_t*)0x7fff001feed6 = t708;
    *(uint8_t*)0x7fff001feed5 = t709;
    *(uint8_t*)0x7fff001feed4 = t710;
    *(uint8_t*)0x7fff001feed3 = t711;
    *(uint8_t*)0x7fff001feed2 = t712;
    *(uint8_t*)0x7fff001feed1 = t713;
    *(uint64_t*)0x7fff001feed0 = v12160;

    // 0x140eb62a9: cmp r14, rcx
    *(bytes<0>*)<sym> = t714;

    // 0x140eb62ac: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001feecf = t715;
    *(uint8_t*)0x7fff001feecf = t715;

    // 0x140eb62bc: cmp r14, rcx
    *(bytes<0>*)<sym> = t716;

    // 0x140eb62c3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001feeb0 = v13119;

    // 0x140eb62f2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feebf = t717;
    *(uint8_t*)0x7fff001feebe = t718;
    *(uint8_t*)0x7fff001feebd = t719;
    *(uint8_t*)0x7fff001feebc = t720;
    *(uint8_t*)0x7fff001feebb = t721;
    *(uint8_t*)0x7fff001feeba = t722;
    *(uint8_t*)0x7fff001feeb9 = t723;
    *(uint64_t*)0x7fff001feeb8 = v13169;

    // 0x140eb6320: imul edi, edi, 0x3462
    *(bytes<0>*)<sym> = t724;

    // 0x140eb6326: add edi, edx
    *(bytes<0>*)<sym> = t725;

    // 0x140eb6328: mov ebx, r15d
    *(bytes<0>*)<sym> = t726;

    // 0x140eb632b: shl ebx, 0xe
    *(bytes<0>*)<sym> = t727;

    // 0x140eb633e: sub ebx, r15d
    *(bytes<0>*)<sym> = t728;

    // 0x140eb6341: add edx, ebx
    *(bytes<0>*)<sym> = t729;

    // 0x140eb6350: adc edx, edi
    *(bytes<0>*)<sym> = t730;

    // 0x140eb636c: shl edx, 0x18
    *(bytes<0>*)<sym> = t731;

    // 0x140eb6376: or r8d, edx
    *(bytes<0>*)<sym> = t732;

    // 0x140eb6386: and eax, 0x850e42
    *(bytes<0>*)<sym> = t733;

    // 0x140eb6390: cmp rsi, r9
    *(bytes<0>*)<sym> = t734;

    // 0x140eb6396: or edx, eax
    *(bytes<0>*)<sym> = t735;

    // 0x140eb6398: cmp r9, rcx
    *(bytes<0>*)<sym> = t736;

    // 0x140eb639b: adc r8d, 0
    *(bytes<0>*)<sym> = t737;

    // 0x140eb63a7: sub r8d, edx
    *(bytes<0>*)<sym> = t738;

    // 0x140eb63aa: add r8d, 0x428721
    *(bytes<0>*)<sym> = t739;

    // 0x140eb63e0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fee4f = t740;
    *(uint8_t*)0x7fff001fee4e = t741;
    *(uint8_t*)0x7fff001fee4d = t742;
    *(uint8_t*)0x7fff001fee4c = t743;
    *(uint8_t*)0x7fff001fee4b = t744;
    *(uint8_t*)0x7fff001fee4a = t745;
    *(uint8_t*)0x7fff001fee49 = t746;
    *(uint64_t*)0x7fff001fee48 = v13487;

    // 0x140eb64e3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe609a079d72f4886;

    // 0x140eb6501: cmp r14, rcx
    *(bytes<0>*)<sym> = t747;

    // 0x140eb65af: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fee27 = t748;
    *(uint8_t*)0x7fff001fee26 = t749;
    *(uint8_t*)0x7fff001fee25 = t750;
    *(uint8_t*)0x7fff001fee24 = t751;
    *(uint8_t*)0x7fff001fee23 = t752;
    *(uint8_t*)0x7fff001fee22 = t753;
    *(uint8_t*)0x7fff001fee21 = t754;
    *(uint64_t*)0x7fff001fee20 = v13898;

    // 0x140eb65f8: mov r10d, r11d
    *(bytes<0>*)<sym> = t755;

    // 0x140eb65fb: and r10d, r8d
    *(bytes<0>*)<sym> = t756;

    // 0x140eb65fe: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fee1f = t757;
    *(uint8_t*)0x7fff001fee1e = t758;
    *(uint8_t*)0x7fff001fee1d = t759;
    *(uint8_t*)0x7fff001fee1c = t760;
    *(uint8_t*)0x7fff001fee1b = t761;
    *(uint8_t*)0x7fff001fee1a = t762;
    *(uint8_t*)0x7fff001fee19 = t763;
    *(uint64_t*)0x7fff001fee18 = v14121;

    // 0x140eb6605: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x7f;
    *(uint8_t*)0x7fff001feea4 = 0xff;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x1f;
    *(uint8_t*)0x7fff001feea1 = 0xee;
    *(uint64_t*)0x7fff001feea0 = v12977;

    // 0x140eb6649: and ebx, r8d
    *(bytes<0>*)<sym> = t764;

    // 0x140eb664c: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fee9f = t765;
    *(uint8_t*)0x7fff001fee9e = t766;
    *(uint8_t*)0x7fff001fee9d = t767;
    *(uint8_t*)0x7fff001fee9c = t768;
    *(uint8_t*)0x7fff001fee9b = t769;
    *(uint8_t*)0x7fff001fee9a = t770;
    *(uint8_t*)0x7fff001fee99 = t771;
    *(uint64_t*)0x7fff001fee98 = v14221;

    // 0x140eb665a: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fee17 = t772;
    *(uint8_t*)0x7fff001fee16 = t773;
    *(uint8_t*)0x7fff001fee15 = t774;
    *(uint8_t*)0x7fff001fee14 = t775;
    *(uint8_t*)0x7fff001fee13 = t776;
    *(uint8_t*)0x7fff001fee12 = t777;
    *(uint8_t*)0x7fff001fee11 = t778;
    *(uint64_t*)0x7fff001fee10 = v14250;

    // 0x140eb6687: cmp r11, rcx
    *(bytes<0>*)<sym> = t779;

    // 0x140eb6734: mov esi, r11d
    *(bytes<0>*)<sym> = t755;

    // 0x140eb6737: and esi, eax
    *(bytes<0>*)<sym> = t780;

    // 0x140eb6739: movzx esi, sil
    *(bytes<0>*)<sym> = t781;
    *(bytes<0>*)<sym> = t782;

    // 0x140eb673d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fee6f = t783;
    *(uint8_t*)0x7fff001fee6e = t784;
    *(uint8_t*)0x7fff001fee6d = t785;
    *(uint8_t*)0x7fff001fee6c = t786;
    *(uint8_t*)0x7fff001fee6b = t787;
    *(uint8_t*)0x7fff001fee6a = t788;
    *(uint8_t*)0x7fff001fee69 = t789;
    *(uint64_t*)0x7fff001fee68 = v14525;

    // 0x140eb6768: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fee67 = v12504;
    *(uint8_t*)0x7fff001fee66 = v12505;
    *(uint8_t*)0x7fff001fee65 = v12506;
    *(uint8_t*)0x7fff001fee64 = v12507;
    *(uint8_t*)0x7fff001fee63 = v12508;
    *(uint8_t*)0x7fff001fee62 = v12509;
    *(uint8_t*)0x7fff001fee61 = v12510;
    *(uint64_t*)0x7fff001fee60 = v13195;

    // 0x140eb678b: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001feeaf = t790;
    *(uint8_t*)0x7fff001feeae = t791;
    *(uint8_t*)0x7fff001feead = t792;
    *(uint8_t*)0x7fff001feeac = t793;
    *(uint8_t*)0x7fff001feeab = t794;
    *(uint8_t*)0x7fff001feeaa = t795;
    *(uint8_t*)0x7fff001feea9 = t796;
    *(uint64_t*)0x7fff001feea8 = v14616;

    // 0x140eb6793: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fee57 = t797;
    *(uint8_t*)0x7fff001fee56 = t798;
    *(uint8_t*)0x7fff001fee55 = t799;
    *(uint8_t*)0x7fff001fee54 = t800;
    *(uint8_t*)0x7fff001fee53 = t801;
    *(uint8_t*)0x7fff001fee52 = t802;
    *(uint8_t*)0x7fff001fee51 = t803;
    *(uint64_t*)0x7fff001fee50 = v14629;

    // 0x140eb679b: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v14642;

    // 0x140eb67ad: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint64_t*)0x7fff001fee28 = v14657;

    // 0x140eb67bb: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fee3f = t804;
    *(uint8_t*)0x7fff001fee3e = t805;
    *(uint8_t*)0x7fff001fee3d = t806;
    *(uint8_t*)0x7fff001fee3c = t807;
    *(uint8_t*)0x7fff001fee3b = t808;
    *(uint8_t*)0x7fff001fee3a = t809;
    *(uint8_t*)0x7fff001fee39 = t810;
    *(uint64_t*)0x7fff001fee38 = v14670;

    // 0x140eb67c9: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fee37 = t811;
    *(uint8_t*)0x7fff001fee36 = t812;
    *(uint8_t*)0x7fff001fee35 = t813;
    *(uint8_t*)0x7fff001fee34 = t814;
    *(uint8_t*)0x7fff001fee33 = t815;
    *(uint8_t*)0x7fff001fee32 = t816;
    *(uint8_t*)0x7fff001fee31 = t817;
    *(uint64_t*)0x7fff001fee30 = v14683;

    // 0x140eb67d7: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v14696;

    // 0x140eb67e9: mov qword ptr [r8 + rcx], r13
    *(uint8_t*)0x7fff001fee0f = t818;
    *(uint8_t*)0x7fff001fee0e = t819;
    *(uint8_t*)0x7fff001fee0d = t820;
    *(uint8_t*)0x7fff001fee0c = t821;
    *(uint8_t*)0x7fff001fee0b = t822;
    *(uint8_t*)0x7fff001fee0a = t823;
    *(uint8_t*)0x7fff001fee09 = t824;
    *(uint64_t*)0x7fff001fee08 = v13494;

    // 0x140eb6803: cmp r9, rcx
    *(bytes<0>*)<sym> = t825;

    // 0x140eb680e: movzx eax, al
    *(bytes<0>*)<sym> = t826;
    *(bytes<0>*)<sym> = t827;

    // 0x140eb6811: and ecx, eax
    *(bytes<0>*)<sym> = t828;

    // 0x140eb6816: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee77 = t829;
    *(uint8_t*)0x7fff001fee76 = t830;
    *(uint8_t*)0x7fff001fee75 = t831;
    *(uint8_t*)0x7fff001fee74 = t832;
    *(uint8_t*)0x7fff001fee73 = t833;
    *(uint8_t*)0x7fff001fee72 = t834;
    *(uint8_t*)0x7fff001fee71 = t835;
    *(uint64_t*)0x7fff001fee70 = v14768;

    // 0x140eb6849: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001feebf = t836;
    *(uint8_t*)0x7fff001feebe = t837;
    *(uint8_t*)0x7fff001feebd = t838;
    *(uint8_t*)0x7fff001feebc = t839;
    *(uint8_t*)0x7fff001feebb = t840;
    *(uint8_t*)0x7fff001feeba = t841;
    *(uint8_t*)0x7fff001feeb9 = t842;
    *(uint64_t*)0x7fff001feeb8 = v14839;

    // 0x140eb6856: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001feec7 = t843;
    *(uint8_t*)0x7fff001feec6 = t844;
    *(uint8_t*)0x7fff001feec5 = t845;
    *(uint8_t*)0x7fff001feec4 = t846;
    *(uint8_t*)0x7fff001feec3 = t847;
    *(uint8_t*)0x7fff001feec2 = t848;
    *(uint8_t*)0x7fff001feec1 = t849;
    *(uint64_t*)0x7fff001feec0 = v14552;

    // 0x140eb6952: mov esi, r9d
    *(bytes<0>*)<sym> = t850;

    // 0x140eb696b: movzx esi, sil
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x140eb696f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fee7f = t853;
    *(uint8_t*)0x7fff001fee7e = t854;
    *(uint8_t*)0x7fff001fee7d = t855;
    *(uint8_t*)0x7fff001fee7c = t856;
    *(uint8_t*)0x7fff001fee7b = t857;
    *(uint8_t*)0x7fff001fee7a = t858;
    *(uint8_t*)0x7fff001fee79 = t859;
    *(uint64_t*)0x7fff001fee78 = v15199;

    // 0x140eb69c5: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001feeb7 = t860;
    *(uint8_t*)0x7fff001feeb6 = t861;
    *(uint8_t*)0x7fff001feeb5 = t862;
    *(uint8_t*)0x7fff001feeb4 = t863;
    *(uint8_t*)0x7fff001feeb3 = t864;
    *(uint8_t*)0x7fff001feeb2 = t865;
    *(uint8_t*)0x7fff001feeb1 = t866;
    *(uint64_t*)0x7fff001feeb0 = v15303;

    // 0x140eb69f8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fee97 = t867;
    *(uint8_t*)0x7fff001fee96 = t868;
    *(uint8_t*)0x7fff001fee95 = t869;
    *(uint8_t*)0x7fff001fee94 = t870;
    *(uint8_t*)0x7fff001fee93 = t871;
    *(uint8_t*)0x7fff001fee92 = t872;
    *(uint8_t*)0x7fff001fee91 = t873;
    *(uint64_t*)0x7fff001fee90 = v15359;

    // 0x140eb6a2f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v15279;

    // 0x140eb6a3d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feec7 = t874;
    *(uint8_t*)0x7fff001feec6 = t875;
    *(uint8_t*)0x7fff001feec5 = t876;
    *(uint8_t*)0x7fff001feec4 = t877;
    *(uint8_t*)0x7fff001feec3 = t878;
    *(uint8_t*)0x7fff001feec2 = t879;
    *(uint8_t*)0x7fff001feec1 = t880;
    *(uint64_t*)0x7fff001feec0 = v15471;

    // 0x140eb6a5e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee87 = t881;
    *(uint8_t*)0x7fff001fee86 = t882;
    *(uint8_t*)0x7fff001fee85 = t883;
    *(uint8_t*)0x7fff001fee84 = t884;
    *(uint8_t*)0x7fff001fee83 = t885;
    *(uint8_t*)0x7fff001fee82 = t886;
    *(uint8_t*)0x7fff001fee81 = t887;
    *(uint64_t*)0x7fff001fee80 = v15505;

    // 0x140eb6a62: mov r8d, eax
    *(bytes<0>*)<sym> = t888;

    // 0x140eb6a7a: movzx r8d, r8b
    *(bytes<0>*)<sym> = t889;
    *(bytes<0>*)<sym> = t890;

    // 0x140eb6a7e: and r8d, 1
    *(bytes<0>*)<sym> = t891;

    // 0x140eb6a90: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001feeef = t892;
    *(uint8_t*)0x7fff001feeee = t893;
    *(uint8_t*)0x7fff001feeed = t894;
    *(uint8_t*)0x7fff001feeec = t895;
    *(uint8_t*)0x7fff001feeeb = t896;
    *(uint8_t*)0x7fff001feeea = t897;
    *(uint8_t*)0x7fff001feee9 = t898;
    *(uint64_t*)0x7fff001feee8 = v15479;

    // 0x140eb6a94: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001feef7 = t899;
    *(uint8_t*)0x7fff001feef6 = t900;
    *(uint8_t*)0x7fff001feef5 = t901;
    *(uint8_t*)0x7fff001feef4 = t902;
    *(uint8_t*)0x7fff001feef3 = t903;
    *(uint8_t*)0x7fff001feef2 = t904;
    *(uint8_t*)0x7fff001feef1 = t905;
    *(uint64_t*)0x7fff001feef0 = v15570;

    // 0x140eb6ac1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fef1f = t906;
    *(uint8_t*)0x7fff001fef1e = t907;
    *(uint8_t*)0x7fff001fef1d = t908;
    *(uint8_t*)0x7fff001fef1c = t909;
    *(uint8_t*)0x7fff001fef1b = t910;
    *(uint8_t*)0x7fff001fef1a = t911;
    *(uint8_t*)0x7fff001fef19 = t912;
    *(uint64_t*)0x7fff001fef18 = v15636;

    // 0x140eb6adb: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fefdf = t913;
    *(uint8_t*)0x7fff001fefde = t914;
    *(uint8_t*)0x7fff001fefdd = t915;
    *(uint8_t*)0x7fff001fefdc = t916;
    *(uint8_t*)0x7fff001fefdb = t917;
    *(uint8_t*)0x7fff001fefda = t918;
    *(uint8_t*)0x7fff001fefd9 = t919;
    *(uint64_t*)0x7fff001fefd8 = v15671;

    // 0x140eb6b70: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fefef = t920;
    *(uint8_t*)0x7fff001fefee = t921;
    *(uint8_t*)0x7fff001fefed = t922;
    *(uint8_t*)0x7fff001fefec = t923;
    *(uint8_t*)0x7fff001fefeb = t924;
    *(uint8_t*)0x7fff001fefea = t925;
    *(uint8_t*)0x7fff001fefe9 = t926;
    *(uint64_t*)0x7fff001fefe8 = v15817;

    // 0x140eb6ba7: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001ff05f = t927;
    *(uint8_t*)0x7fff001ff05e = t928;
    *(uint8_t*)0x7fff001ff05d = t929;
    *(uint8_t*)0x7fff001ff05c = t930;
    *(uint8_t*)0x7fff001ff05b = t931;
    *(uint8_t*)0x7fff001ff05a = t932;
    *(uint8_t*)0x7fff001ff059 = t933;
    *(uint64_t*)0x7fff001ff058 = v15872;

    // 0x140eb6be9: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff087 = t934;
    *(uint8_t*)0x7fff001ff086 = t935;
    *(uint8_t*)0x7fff001ff085 = t936;
    *(uint8_t*)0x7fff001ff084 = t937;
    *(uint8_t*)0x7fff001ff083 = t938;
    *(uint8_t*)0x7fff001ff082 = t939;
    *(uint8_t*)0x7fff001ff081 = t940;
    *(uint64_t*)0x7fff001ff080 = v15955;

    // 0x140eb6c25: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff08f = t941;
    *(uint8_t*)0x7fff001ff08e = t942;
    *(uint8_t*)0x7fff001ff08d = t943;
    *(uint8_t*)0x7fff001ff08c = t944;
    *(uint8_t*)0x7fff001ff08b = t945;
    *(uint8_t*)0x7fff001ff08a = t946;
    *(uint8_t*)0x7fff001ff089 = t947;
    *(uint64_t*)0x7fff001ff088 = v16010;

    // 0x1404941fe: call 0x14038d18e
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x1;
    *(uint8_t*)0x7fff001feee3 = 0x40;
    *(uint8_t*)0x7fff001feee2 = 0x49;
    *(uint8_t*)0x7fff001feee1 = 0x42;
    *(uint64_t*)0x7fff001feee0 = 0x140494203;
```
