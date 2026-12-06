# Devirtualized pseudocode — chain bdll_1803be912

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803be912` |
| seed | `0x98ab8f66cca87506` |
| insns_emulated | `4000` |
| expected_insns | `1925` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbba979a36a66c8a9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1844 |
| raw mem_writes | 5606 |
| stmts after lifting | 3604 |
| constant-only writes before fold | 2222 |
| constant-only writes after fold  | 2222 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1628 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.72 |

## Final register state (meta.final_regs)

```
   rax = 0xc730f8c4a170987
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xbba979a36a66c8ab
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v3098 - v3087)
    t3 = (v3100 + v3091)
    t4 = (v3171 + v3108)
    t5 = (v3506 + v3243)
    t6 = (v5624 ^ v5173)
    t7 = (v5639 * v5632)
    t8 = (v5632 - v5645)
    t9 = (v5641 - v5645)
   t10 = (v5661 - v5657)
   t11 = -(v5691)
   t12 = (v5173 - v5691)
   t13 = (v5716 - v5712)
   t14 = (v5736 + v5712)
   t15 = -(v5748)
   t16 = (v5132 - v5748)
   t17 = (v5764 - v5760)
   t18 = (v5780 + v5760)
   t19 = (v5645 + v5683)
   t20 = -(v5683)
   t21 = (v5724 + v5740)
   t22 = -(v5740)
   t23 = (v5748 + v5784)
   t24 = -(v5784)
   t25 = (v5873 + v5792)
   t26 = (v5842 + v5826)
   t27 = (v5862 + v5846)
   t28 = concat(extract<63:8>(v5885), 0x1)
   t29 = concat(extract<63:8>(v5885), 0x0)
   t30 = (v6135 + v2832)
   t31 = (v6137 + v6147)
   t32 = zext<?>(v6217)
   t33 = zext<?>(v6220)
   t34 = zext<?>(v6233)
   t35 = zext<?>(v6244)
   t36 = zext<?>(v6253)
   t37 = zext<?>(v6266)
   t38 = (v6154 >> 0x20)
   t39 = zext<?>(v6345)
   t40 = zext<?>(v6358)
   t41 = zext<?>(v6369)
   t42 = zext<?>(v6378)
   t43 = zext<?>(v6391)
   t44 = (v6937 - v6935)
   t45 = (v6949 + v6939)
   t46 = (v6964 + v6956)
   t47 = concat(v6492, v6493, v6494, v6495, v6401, v6402, v6403, v6404)
   t48 = (v7215 + v6939)
   t49 = (v7222 - v7230)
   t50 = (v7242 + v7234)
   t51 = zext<?>(v7342)
   t52 = (v9464 ^ v9460)
   t53 = (v9466 * v9460)
   t54 = (v9477 >> 0x3c)
   t55 = (v9486 >> 0x20)
   t56 = (v9488 >> (zext<64>(extract<7:0>(v9479)) & 0x3f))
   t57 = (v9495 ^ v9473)
   t58 = (v9510 * v9460)
   t59 = (v9523 ^ v9521)
   t60 = (v9525 * v9521)
   t61 = (v9536 >> 0x3c)
   t62 = (v9545 >> 0x20)
   t63 = (v9547 >> (zext<64>(extract<7:0>(v9538)) & 0x3f))
   t64 = (v9554 ^ v9532)
   t65 = (v9561 * v9521)
   t66 = (v9517 ^ v9568)
   t67 = (v9579 ^ v9572)
   t68 = (v9603 ^ v9601)
   t69 = (v9605 * v9601)
   t70 = (v9616 >> 0x3c)
   t71 = (v9625 >> 0x20)
   t72 = (v9627 >> (zext<64>(extract<7:0>(v9618)) & 0x3f))
   t73 = (v9634 ^ v9612)
   t74 = (v9641 * v9601)
   t75 = (v9648 ^ v9568)
   t76 = (v9661 ^ v9659)
   t77 = (v9663 * v9659)
   t78 = (v9674 >> 0x3c)
   t79 = (v9683 >> 0x20)
   t80 = (v9685 >> (zext<64>(extract<7:0>(v9676)) & 0x3f))
   t81 = (v9699 ^ v9652)
   t82 = (v9692 ^ v9670)
   t83 = (v9721 * v9659)
   t84 = (v9728 ^ v9568)
   t85 = (v9739 ^ v9732)
   t86 = (v9813 | v9708)
   t87 = (v9815 | v9748)
   t88 = concat(extract<63:8>(v9822), ((v9827 == 0) ? 0x1 : 0x0))
   t89 = concat(extract<63:8>(v9822), (((v9827 == 0) ? 0x1 : 0x0) & 0x1))
   t90 = concat(extract<63:8>(v9822), 0x0)
   t91 = (v9874 ^ v9870)
   t92 = (v9876 * v9870)
   t93 = (v9887 >> 0x3c)
   t94 = (v9896 >> 0x20)
   t95 = (v9898 >> (zext<64>(extract<7:0>(v9889)) & 0x3f))
   t96 = (v9905 ^ v9883)
   t97 = (v9922 * v9870)
   t98 = (v9935 ^ v9933)
   t99 = (v9937 * v9933)
  t100 = (v9948 >> 0x3c)
  t101 = (v9957 >> 0x20)
  t102 = (v9959 >> (zext<64>(extract<7:0>(v9950)) & 0x3f))
  t103 = (v9966 ^ v9944)
  t104 = (v9973 * v9933)
  t105 = (v9980 ^ v9929)
  t106 = (v9993 ^ v9991)
  t107 = (v9995 * v9991)
  t108 = (v10006 >> 0x3c)
  t109 = (v10015 >> 0x20)
  t110 = (v10017 >> (zext<64>(extract<7:0>(v10008)) & 0x3f))
  t111 = (v10031 ^ v9984)
  t112 = (v10024 ^ v10002)
  t113 = (v10040 * v9991)
  t114 = (v10047 ^ v9929)
  t115 = (v10058 ^ v10051)
  t116 = (v10060 | v10033)
  t117 = (v10076 ^ v10074)
  t118 = (v10078 * v10074)
  t119 = (v10089 >> 0x3c)
  t120 = (v10098 >> 0x20)
  t121 = (v10100 >> (zext<64>(extract<7:0>(v10091)) & 0x3f))
  t122 = (v10107 ^ v10085)
  t123 = (v10114 * v10074)
  t124 = (v10121 ^ v9929)
  t125 = (v10132 ^ v10125)
  t126 = (v10134 | v10067)
  t127 = concat(0x0, ((v10174 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v10180)
  t129 = (v10192 ^ v10190)
  t130 = (v10194 * v10190)
  t131 = (v10205 >> 0x3c)
  t132 = (v10214 >> 0x20)
  t133 = (v10216 >> (zext<64>(extract<7:0>(v10207)) & 0x3f))
  t134 = (v10223 ^ v10201)
  t135 = (v10230 * v10190)
  t136 = (v10237 ^ v9929)
  t137 = (v10259 - v9502)
  t138 = (v10261 - v9797)
  t139 = (v10277 - v10165)
  t140 = (v10293 + v10285)
  t141 = (v10295 * v10188)
  t142 = (v10337 + v10345)
  t143 = (v10368 * v10370)
  t144 = (v10372 * v10188)
  t145 = (v10376 + v10370)
  t146 = zext<?>(v10656)
  t147 = concat(extract<63:8>(v10657), 0x0)
  t148 = (v10789 - v10755)
  t149 = (v10791 * v10780)
  t150 = (v10799 + v10755)
  t151 = (v10852 + v6885)
  t152 = (v10854 + v10845)
  t153 = (v10896 * v7049)
  t154 = (v10900 + v10862)
  t155 = zext<?>(v10912)
  t156 = zext<?>(v10915)
  t157 = zext<?>(v10933)
  t158 = zext<?>(v10955)
  t159 = (v10956 | v10835)
  t160 = (v10963 - v10970)
  t161 = (v10986 * v10970)
  t162 = (v10970 + v10982)
  t163 = (v10988 - v10982)
  t164 = (v11000 * v10787)
  t165 = (v11008 + v10992)
  t166 = (v11098 | v11032)
  t167 = (v11107 * v11100)
  t168 = (v11113 + v11109)
  t169 = (v11115 * v7036)
  t170 = (v11143 * v11145)
  t171 = (v10898 * v11151)
  t172 = (v11155 + v11147)
  t173 = (v11151 * v11141)
  t174 = (v11171 * v11145)
  t175 = (v10904 + v11167)
  t176 = (v11173 + v11167)
  t177 = (v11159 + v11193)
  t178 = (v11185 - v11193)
  t179 = (v11205 * v11213)
  t180 = (v11215 + v11197)
  t181 = (v11227 * v7088)
  t182 = -(v11253)
  t183 = (v11262 + v10657)
  t184 = (v11301 - v11253)
  t185 = -(v11333)
  t186 = (v11317 + v11349)
  t187 = (v11341 - v11349)
  t188 = (v11297 - v11353)
  t189 = (v10916 - v11353)
  t190 = (v11389 + v11415)
  t191 = (v11405 - v11415)
  t192 = (v11427 * v11213)
  t193 = (v11435 + v11419)
  t194 = (v11447 | v9581)
  t195 = (v11456 | v11413)
  t196 = (v11449 | v9701)
  t197 = concat(0x7fff001fee, ((v11481 == 1) ? 0x1 : 0x0))
  t198 = (v11624 * v11617)
  t199 = (v11630 + v11626)
  t200 = (v11632 * v6885)
  t201 = (v11846 + v10241)
  t202 = zext<?>(v11866)
  t203 = zext<?>(v11869)
  t204 = zext<?>(v11886)
  t205 = zext<?>(v11929)
  t206 = zext<?>(v11934)
  t207 = (v11854 >> 0x20)
  t208 = zext<?>(v12037)
  t209 = zext<?>(v12048)
  t210 = zext<?>(v12089)
  t211 = zext<?>(v12094)
  t212 = (v12544 * v11927)
  t213 = (v12596 + v12552)
  t214 = (v12604 + v10349)
  t215 = (v12620 + v12612)
  t216 = (v12820 * v12818)
  t217 = (v12826 >> 0x20)
  t218 = (v12835 >> 0x3c)
  t219 = (v12828 >> (zext<64>(extract<7:0>(v12837)) & 0x3f))
  t220 = (v12844 ^ v12822)
  t221 = (v12851 * v12818)
  t222 = (v12858 ^ v12816)
  t223 = (v12869 * v12862)
  t224 = -(v12871)
  t225 = (v12887 * v12862)
  t226 = -(v12889)
  t227 = (v12905 * v12862)
  t228 = -(v12907)
  t229 = (v12923 * v12862)
  t230 = -(v12925)
  t231 = (v12941 * v12862)
  t232 = (v12947 ^ v12816)
  t233 = (v12949 ^ v12943)
  t234 = (v12963 * v12862)
  t235 = (v12969 - v12965)
  t236 = extract<63:56>(v2059)
  t237 = extract<55:48>(v2059)
  t238 = extract<47:40>(v2059)
  t239 = extract<39:32>(v2059)
  t240 = extract<31:24>(v2059)
  t241 = extract<23:16>(v2059)
  t242 = extract<15:8>(v2059)
  t243 = extract<63:56>(v2050)
  t244 = extract<55:48>(v2050)
  t245 = extract<47:40>(v2050)
  t246 = extract<39:32>(v2050)
  t247 = extract<31:24>(v2050)
  t248 = extract<23:16>(v2050)
  t249 = extract<15:8>(v2050)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2049)
  t265 = extract<55:48>(v2049)
  t266 = extract<47:40>(v2049)
  t267 = extract<39:32>(v2049)
  t268 = extract<31:24>(v2049)
  t269 = extract<23:16>(v2049)
  t270 = extract<15:8>(v2049)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2051)
  t286 = extract<55:48>(v2051)
  t287 = extract<47:40>(v2051)
  t288 = extract<39:32>(v2051)
  t289 = extract<31:24>(v2051)
  t290 = extract<23:16>(v2051)
  t291 = extract<15:8>(v2051)
  t292 = extract<63:56>(v2247)
  t293 = extract<55:48>(v2247)
  t294 = extract<47:40>(v2247)
  t295 = extract<39:32>(v2247)
  t296 = extract<31:24>(v2247)
  t297 = extract<23:16>(v2247)
  t298 = extract<15:8>(v2247)
  t299 = extract<63:56>(v2058)
  t300 = extract<55:48>(v2058)
  t301 = extract<47:40>(v2058)
  t302 = extract<39:32>(v2058)
  t303 = extract<31:24>(v2058)
  t304 = extract<23:16>(v2058)
  t305 = extract<15:8>(v2058)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v2832)
  t321 = extract<55:48>(v2832)
  t322 = extract<47:40>(v2832)
  t323 = extract<39:32>(v2832)
  t324 = extract<31:24>(v2832)
  t325 = extract<23:16>(v2832)
  t326 = extract<15:8>(v2832)
  t327 = extract<63:56>(v3771)
  t328 = extract<55:48>(v3771)
  t329 = extract<47:40>(v3771)
  t330 = extract<39:32>(v3771)
  t331 = extract<31:24>(v3771)
  t332 = extract<23:16>(v3771)
  t333 = extract<15:8>(v3771)
  t334 = extract<63:56>(v5134)
  t335 = extract<55:48>(v5134)
  t336 = extract<47:40>(v5134)
  t337 = extract<39:32>(v5134)
  t338 = extract<31:24>(v5134)
  t339 = extract<23:16>(v5134)
  t340 = extract<15:8>(v5134)
  t341 = extract<63:56>(v5147)
  t342 = extract<55:48>(v5147)
  t343 = extract<47:40>(v5147)
  t344 = extract<39:32>(v5147)
  t345 = extract<31:24>(v5147)
  t346 = extract<23:16>(v5147)
  t347 = extract<15:8>(v5147)
  t348 = extract<63:56>(v5160)
  t349 = extract<55:48>(v5160)
  t350 = extract<47:40>(v5160)
  t351 = extract<39:32>(v5160)
  t352 = extract<31:24>(v5160)
  t353 = extract<23:16>(v5160)
  t354 = extract<15:8>(v5160)
  t355 = extract<63:56>(v5175)
  t356 = extract<55:48>(v5175)
  t357 = extract<47:40>(v5175)
  t358 = extract<39:32>(v5175)
  t359 = extract<31:24>(v5175)
  t360 = extract<23:16>(v5175)
  t361 = extract<15:8>(v5175)
  t362 = extract<63:56>(v5877)
  t363 = extract<55:48>(v5877)
  t364 = extract<47:40>(v5877)
  t365 = extract<39:32>(v5877)
  t366 = extract<31:24>(v5877)
  t367 = extract<23:16>(v5877)
  t368 = extract<15:8>(v5877)
  t369 = extract<63:56>(v5885)
  t370 = extract<55:48>(v5885)
  t371 = extract<47:40>(v5885)
  t372 = extract<39:32>(v5885)
  t373 = extract<31:24>(v5885)
  t374 = extract<23:16>(v5885)
  t375 = extract<15:8>(v5885)
  t376 = extract<63:56>(v5893)
  t377 = extract<55:48>(v5893)
  t378 = extract<47:40>(v5893)
  t379 = extract<39:32>(v5893)
  t380 = extract<31:24>(v5893)
  t381 = extract<23:16>(v5893)
  t382 = extract<15:8>(v5893)
  t383 = extract<63:56>(v6017)
  t384 = extract<55:48>(v6017)
  t385 = extract<47:40>(v6017)
  t386 = extract<39:32>(v6017)
  t387 = extract<31:24>(v6017)
  t388 = extract<23:16>(v6017)
  t389 = extract<15:8>(v6017)
  t390 = extract<31:0>(v6154)
  t391 = (v6217 - 0x64fa7e1)
  t392 = extract<31:0>((v6127 + v6229))
  t393 = (0xf9b0581f - v6220)
  t394 = (v6244 + 0x37829011)
  t395 = (v6253 + v6233)
  t396 = extract<31:24>(v6266)
  t397 = extract<23:16>(v6266)
  t398 = extract<15:8>(v6266)
  t399 = (extract<31:0>(v6338) - 0x720cc364)
  t400 = extract<31:0>((v6330 + v6354))
  t401 = (0x8df33c9c - v6345)
  t402 = (v6369 + 0x7b1d0e85)
  t403 = (v6378 + v6358)
  t404 = extract<31:24>(v6391)
  t405 = extract<23:16>(v6391)
  t406 = extract<15:8>(v6391)
  t407 = extract<7:0>(v6391)
  t408 = extract<63:56>(v6819)
  t409 = extract<55:48>(v6819)
  t410 = extract<47:40>(v6819)
  t411 = extract<39:32>(v6819)
  t412 = extract<31:24>(v6819)
  t413 = extract<23:16>(v6819)
  t414 = extract<15:8>(v6819)
  t415 = extract<63:56>(v6859)
  t416 = extract<55:48>(v6859)
  t417 = extract<47:40>(v6859)
  t418 = extract<39:32>(v6859)
  t419 = extract<31:24>(v6859)
  t420 = extract<23:16>(v6859)
  t421 = extract<15:8>(v6859)
  t422 = extract<63:56>(v6885)
  t423 = extract<55:48>(v6885)
  t424 = extract<47:40>(v6885)
  t425 = extract<39:32>(v6885)
  t426 = extract<31:24>(v6885)
  t427 = extract<23:16>(v6885)
  t428 = extract<15:8>(v6885)
  t429 = extract<63:56>(v6993)
  t430 = extract<55:48>(v6993)
  t431 = extract<47:40>(v6993)
  t432 = extract<39:32>(v6993)
  t433 = extract<31:24>(v6993)
  t434 = extract<23:16>(v6993)
  t435 = extract<15:8>(v6993)
  t436 = extract<63:56>(v7010)
  t437 = extract<55:48>(v7010)
  t438 = extract<47:40>(v7010)
  t439 = extract<39:32>(v7010)
  t440 = extract<31:24>(v7010)
  t441 = extract<23:16>(v7010)
  t442 = extract<15:8>(v7010)
  t443 = extract<63:56>(v7036)
  t444 = extract<55:48>(v7036)
  t445 = extract<47:40>(v7036)
  t446 = extract<39:32>(v7036)
  t447 = extract<31:24>(v7036)
  t448 = extract<23:16>(v7036)
  t449 = extract<15:8>(v7036)
  t450 = extract<63:56>(v7049)
  t451 = extract<55:48>(v7049)
  t452 = extract<47:40>(v7049)
  t453 = extract<39:32>(v7049)
  t454 = extract<31:24>(v7049)
  t455 = extract<23:16>(v7049)
  t456 = extract<15:8>(v7049)
  t457 = extract<63:56>(v7088)
  t458 = extract<55:48>(v7088)
  t459 = extract<47:40>(v7088)
  t460 = extract<39:32>(v7088)
  t461 = extract<31:0>(v2832)
  t462 = extract<63:56>(v9581)
  t463 = extract<55:48>(v9581)
  t464 = extract<47:40>(v9581)
  t465 = extract<39:32>(v9581)
  t466 = extract<31:24>(v9581)
  t467 = extract<23:16>(v9581)
  t468 = extract<15:8>(v9581)
  t469 = extract<63:56>(v9701)
  t470 = extract<55:48>(v9701)
  t471 = extract<47:40>(v9701)
  t472 = extract<39:32>(v9701)
  t473 = extract<31:24>(v9701)
  t474 = extract<23:16>(v9701)
  t475 = extract<15:8>(v9701)
  t476 = extract<63:56>(v9741)
  t477 = extract<55:48>(v9741)
  t478 = extract<47:40>(v9741)
  t479 = extract<39:32>(v9741)
  t480 = extract<31:24>(v9741)
  t481 = extract<23:16>(v9741)
  t482 = extract<15:8>(v9741)
  t483 = (extract<31:0>(v10178) & 0x1)
  t484 = extract<63:56>(v10241)
  t485 = extract<55:48>(v10241)
  t486 = extract<47:40>(v10241)
  t487 = extract<39:32>(v10241)
  t488 = extract<31:24>(v10241)
  t489 = extract<23:16>(v10241)
  t490 = extract<15:8>(v10241)
  t491 = extract<63:56>(v10349)
  t492 = extract<55:48>(v10349)
  t493 = extract<47:40>(v10349)
  t494 = extract<39:32>(v10349)
  t495 = extract<31:24>(v10349)
  t496 = extract<23:16>(v10349)
  t497 = extract<15:8>(v10349)
  t498 = extract<63:56>(v10382)
  t499 = extract<55:48>(v10382)
  t500 = extract<47:40>(v10382)
  t501 = extract<39:32>(v10382)
  t502 = extract<31:24>(v10382)
  t503 = extract<23:16>(v10382)
  t504 = extract<15:8>(v10382)
  t505 = zext<?>(v2842)
  t506 = extract<63:56>(v10657)
  t507 = extract<55:48>(v10657)
  t508 = extract<47:40>(v10657)
  t509 = extract<39:32>(v10657)
  t510 = extract<31:24>(v10656)
  t511 = extract<23:16>(v10656)
  t512 = extract<15:8>(v10656)
  t513 = extract<63:56>(v10803)
  t514 = extract<55:48>(v10803)
  t515 = extract<47:40>(v10803)
  t516 = extract<39:32>(v10803)
  t517 = extract<31:24>(v10803)
  t518 = extract<23:16>(v10803)
  t519 = extract<15:8>(v10803)
  t520 = extract<31:0>(v10862)
  t521 = (v10912 >> 0x4)
  t522 = (v10915 * 0x3c8f)
  t523 = (v10933 & 0x3ffc)
  t524 = extract<63:56>(v10787)
  t525 = extract<55:48>(v10787)
  t526 = extract<47:40>(v10787)
  t527 = extract<39:32>(v10787)
  t528 = extract<31:24>(v10180)
  t529 = extract<23:16>(v10180)
  t530 = extract<15:8>(v10180)
  t531 = extract<63:56>(v11485)
  t532 = extract<55:48>(v11485)
  t533 = extract<47:40>(v11485)
  t534 = extract<39:32>(v11485)
  t535 = extract<31:24>(v11485)
  t536 = extract<23:16>(v11485)
  t537 = extract<15:8>(v11485)
  t538 = extract<63:56>(v11498)
  t539 = extract<55:48>(v11498)
  t540 = extract<47:40>(v11498)
  t541 = extract<39:32>(v11498)
  t542 = extract<31:24>(v11498)
  t543 = extract<23:16>(v11498)
  t544 = extract<15:8>(v11498)
  t545 = extract<63:56>(v11511)
  t546 = extract<55:48>(v11511)
  t547 = extract<47:40>(v11511)
  t548 = extract<39:32>(v11511)
  t549 = extract<31:24>(v11511)
  t550 = extract<23:16>(v11511)
  t551 = extract<15:8>(v11511)
  t552 = extract<63:56>(v11012)
  t553 = extract<55:48>(v11012)
  t554 = extract<47:40>(v11012)
  t555 = extract<39:32>(v11012)
  t556 = extract<31:24>(v11012)
  t557 = extract<23:16>(v11012)
  t558 = extract<15:8>(v11012)
  t559 = extract<63:56>(v11123)
  t560 = extract<55:48>(v11123)
  t561 = extract<47:40>(v11123)
  t562 = extract<39:32>(v11123)
  t563 = extract<31:24>(v11123)
  t564 = extract<23:16>(v11123)
  t565 = extract<15:8>(v11123)
  t566 = extract<63:56>(v11219)
  t567 = extract<55:48>(v11219)
  t568 = extract<47:40>(v11219)
  t569 = extract<39:32>(v11219)
  t570 = extract<31:24>(v11219)
  t571 = extract<23:16>(v11219)
  t572 = extract<15:8>(v11219)
  t573 = extract<63:56>(v11439)
  t574 = extract<55:48>(v11439)
  t575 = extract<47:40>(v11439)
  t576 = extract<39:32>(v11439)
  t577 = extract<31:24>(v11439)
  t578 = extract<23:16>(v11439)
  t579 = extract<15:8>(v11439)
  t580 = extract<63:56>(v11640)
  t581 = extract<55:48>(v11640)
  t582 = extract<47:40>(v11640)
  t583 = extract<39:32>(v11640)
  t584 = extract<31:24>(v11640)
  t585 = extract<23:16>(v11640)
  t586 = extract<15:8>(v11640)
  t587 = extract<31:0>(v11854)
  t588 = (v11866 - 0xdd4fa02a)
  t589 = (v11869 - 0x826468d2)
  t590 = (v11886 * v10180)
  t591 = (v11929 + 0x5fb408fc)
  t592 = extract<31:24>(v11934)
  t593 = extract<23:16>(v11934)
  t594 = extract<15:8>(v11934)
  t595 = (extract<31:0>(v12030) - 0x59fb9efc)
  t596 = (v12037 - 0x961ed6df)
  t597 = (v12048 * v10180)
  t598 = (v12089 + 0xf01a75db)
  t599 = extract<31:24>(v12094)
  t600 = extract<23:16>(v12094)
  t601 = extract<15:8>(v12094)
  t602 = extract<7:0>(v12094)
  t603 = extract<63:56>(v12678)
  t604 = extract<55:48>(v12678)
  t605 = extract<47:40>(v12678)
  t606 = extract<39:32>(v12678)
  t607 = extract<31:24>(v12678)
  t608 = extract<23:16>(v12678)
  t609 = extract<15:8>(v12678)
  t610 = extract<63:56>(v12682)
  t611 = extract<55:48>(v12682)
  t612 = extract<47:40>(v12682)
  t613 = extract<31:24>(v12682)
  t614 = extract<23:16>(v12682)
  t615 = extract<15:8>(v12682)
  t616 = extract<63:56>(v12698)
  t617 = extract<55:48>(v12698)
  t618 = extract<47:40>(v12698)
  t619 = extract<39:32>(v12698)
  t620 = extract<31:24>(v12698)
  t621 = extract<23:16>(v12698)
  t622 = extract<15:8>(v12698)
  t623 = extract<63:56>(v12656)
  t624 = extract<55:48>(v12656)
  t625 = extract<47:40>(v12656)
  t626 = extract<39:32>(v12656)
  t627 = extract<31:24>(v12656)
  t628 = extract<23:16>(v12656)
  t629 = extract<15:8>(v12656)
  t630 = extract<63:56>(v12690)
  t631 = extract<55:48>(v12690)
  t632 = extract<47:40>(v12690)
  t633 = extract<39:32>(v12690)
  t634 = extract<31:24>(v12690)
  t635 = extract<23:16>(v12690)
  t636 = extract<15:8>(v12690)
  t637 = extract<7:0>(v12965)
  t638 = (0x2 * extract<7:0>(v12965))
  t639 = (0x3 * extract<7:0>(v12965))
  t640 = (0x4 * extract<7:0>(v12965))
  t641 = (0x5 * extract<7:0>(v12965))
  t642 = (0x6 * extract<7:0>(v12965))
  t643 = (0x7 * extract<7:0>(v12965))
  t644 = (0x8 * extract<7:0>(v12965))
  t645 = (0x9 * extract<7:0>(v12965))
  t646 = (0xa * extract<7:0>(v12965))
  t647 = (0xb * extract<7:0>(v12965))
  t648 = (0xc * extract<7:0>(v12965))
  t649 = (0xd * extract<7:0>(v12965))
  t650 = (0xe * extract<7:0>(v12965))
  t651 = (0xf * extract<7:0>(v12965))
  t652 = (0x10 * extract<7:0>(v12965))
  t653 = (0x11 * extract<7:0>(v12965))
  t654 = (0x12 * extract<7:0>(v12965))
  t655 = (0x13 * extract<7:0>(v12965))
  t656 = (0x14 * extract<7:0>(v12965))
  t657 = (0x15 * extract<7:0>(v12965))
  t658 = (0x16 * extract<7:0>(v12965))
  t659 = (0x17 * extract<7:0>(v12965))
  t660 = (0x18 * extract<7:0>(v12965))
  t661 = (0x19 * extract<7:0>(v12965))
  t662 = (0x1a * extract<7:0>(v12965))
  t663 = (0x1b * extract<7:0>(v12965))
  t664 = (0x1c * extract<7:0>(v12965))
  t665 = (0x1d * extract<7:0>(v12965))
  t666 = (0x1e * extract<7:0>(v12965))
  t667 = (0x1f * extract<7:0>(v12965))
  t668 = (0x20 * extract<7:0>(v12965))
  t669 = (0x21 * extract<7:0>(v12965))
  t670 = (0x22 * extract<7:0>(v12965))
  t671 = (0x23 * extract<7:0>(v12965))
  t672 = (0x24 * extract<7:0>(v12965))
  t673 = (0x25 * extract<7:0>(v12965))
  t674 = (0x26 * extract<7:0>(v12965))
  t675 = (0x27 * extract<7:0>(v12965))
  t676 = (0x28 * extract<7:0>(v12965))
  t677 = (0x29 * extract<7:0>(v12965))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021b8db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809d4bfb: mov rbp, rsp
    rbp = v2770;

    // 0x1809d4c05: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1809d4c11: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1809d4c33: seta bl
    rbx = t1;

    // 0x1809d4c39: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x1809d4c7c: mov rcx, rdx
    rcx = v2896;

    // 0x1809d4c7f: mov r13, rdx
    r13 = v2896;

    // 0x1809d4c85: mov rdx, rcx
    rdx = v2902;

    // 0x1809d4c98: imul rsi, rax
    rsi = v2922;

    // 0x1809d4caf: mov rdx, rcx
    rdx = v2902;

    // 0x1809d4cc2: imul rsi, rax
    rsi = v2971;

    // 0x1809d4ced: imul rdx, rax
    rdx = v3029;

    // 0x1809d4d1e: mov rsi, r9
    rsi = v2832;

    // 0x1809d4d21: sub rsi, r11
    rsi = t2;

    // 0x1809d4d24: add rsi, rcx
    rsi = t3;

    // 0x1809d4d2b: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x1809d4d41: mov r8, rax
    r8 = v3129;

    // 0x1809d4d44: xor r8, rdi
    r8 = v3131;

    // 0x1809d4d4b: mov rcx, r8
    rcx = v3142;

    // 0x1809d4d52: mov rdx, r8
    rdx = v3142;

    // 0x1809d4d66: add r10, rsi
    r10 = t4;

    // 0x1809d4d7a: mov rdi, rax
    rdi = v3129;

    // 0x1809d4d7d: xor rdi, rsi
    rdi = v3192;

    // 0x1809d4d84: mov rcx, rdi
    rcx = v3203;

    // 0x1809d4d8b: mov r8, rdi
    r8 = v3203;

    // 0x1809d4da2: mov r9, r8
    r9 = v3239;

    // 0x1809d4dc8: mov rsi, rax
    rsi = v3129;

    // 0x1809d4dcb: mov r13, rax
    r13 = v3129;

    // 0x1809d4dd2: xor rsi, rdx
    rsi = v3288;

    // 0x1809d4dd9: mov rcx, rsi
    rcx = v3312;

    // 0x1809d4de0: mov rdi, rsi
    rdi = v3312;

    // 0x1809d4df4: mov rax, r9
    rax = v3258;

    // 0x1809d4e20: mov rsi, r13
    rsi = v3292;

    // 0x1809d4e23: xor rsi, rdx
    rsi = v3400;

    // 0x1809d4e2a: mov rcx, rsi
    rcx = v3411;

    // 0x1809d4e31: mov rdi, rsi
    rdi = v3411;

    // 0x1809d4e6c: imul r10, rdx
    r10 = v3173;

    // 0x1809d4e70: add r10, r11
    r10 = t5;

    // 0x1809d4e7d: mov rsi, r12
    rsi = v3127;

    // 0x1809d4e80: xor rsi, rax
    rsi = v3518;

    // 0x1809d4e87: mov rcx, rsi
    rcx = v3529;

    // 0x1809d4e8e: mov rdx, rsi
    rdx = v3529;

    // 0x1809d4ea5: mov r8, r12
    r8 = v3127;

    // 0x1809d4ea8: xor r8, rdi
    r8 = v3565;

    // 0x1809d4eaf: mov rcx, r8
    rcx = v3576;

    // 0x1809d4eb6: mov rsi, r8
    rsi = v3576;

    // 0x1809d4ed8: mov r8, r12
    r8 = v3127;

    // 0x1809d4edb: xor r8, rdi
    r8 = v3627;

    // 0x1809d4ee2: mov rcx, r8
    rcx = v3638;

    // 0x1809d4ee9: mov r9, r8
    r9 = v3638;

    // 0x1809d4ef0: shr r9, cl
    r9 = v3653;

    // 0x1809d4f21: mov r8, r12
    r8 = v3127;

    // 0x1809d4f24: xor r8, rsi
    r8 = v3704;

    // 0x1809d4f2b: mov rcx, r8
    rcx = v3715;

    // 0x1809d4f32: mov r9, r8
    r9 = v3715;

    // 0x1809d4f53: imul r10, rbx
    r10 = v3510;

    // 0x1809d4f5e: mov r13, rbx
    r13 = v3085;

    // 0x1809d4f84: mov r8, r12
    r8 = v3127;

    // 0x1809d4f87: xor r8, rdi
    r8 = v3836;

    // 0x1809d4f8e: mov rcx, r8
    rcx = v3847;

    // 0x1809d4f95: mov r9, r8
    r9 = v3847;

    // 0x1809d4fc0: mov r10, rcx
    r10 = v3908;

    // 0x1809d4fd4: mov rsi, r12
    rsi = v3127;

    // 0x1809d4fd7: xor rsi, rdx
    rsi = v3928;

    // 0x1809d4fde: mov rcx, rsi
    rcx = v3939;

    // 0x1809d4fe5: mov rdi, rsi
    rdi = v3939;

    // 0x1809d4ffc: mov r9, r12
    r9 = v3127;

    // 0x1809d4fff: xor r9, r8
    r9 = v3975;

    // 0x1809d5006: mov rcx, r9
    rcx = v3986;

    // 0x1809d500d: mov rsi, r9
    rsi = v3986;

    // 0x1809d5026: mov r10, r14
    r10 = v2805;

    // 0x1809d5042: sub rdx, rax
    rdx = v4060;

    // 0x1809d5045: imul rdx, rcx
    rdx = v4062;

    // 0x1809d5075: mov r8, r12
    r8 = v3127;

    // 0x1809d5078: xor r8, rdi
    r8 = v4119;

    // 0x1809d507f: mov rcx, r8
    rcx = v4130;

    // 0x1809d5086: mov r9, r8
    r9 = v4130;

    // 0x1809d508d: shr r9, cl
    r9 = v4145;

    // 0x1809d50c7: mov r9, r12
    r9 = v3127;

    // 0x1809d50ca: xor r9, r8
    r9 = v4224;

    // 0x1809d50d1: mov rcx, r9
    rcx = v4235;

    // 0x1809d50d8: mov r11, r9
    r11 = v4235;

    // 0x1809d5115: mov r9, r12
    r9 = v3127;

    // 0x1809d5118: xor r9, r8
    r9 = v4320;

    // 0x1809d511f: mov rcx, r9
    rcx = v4331;

    // 0x1809d5126: mov r14, r9
    r14 = v4331;

    // 0x1809d514c: add rdx, rax
    rdx = v4070;

    // 0x1809d514f: mov rax, r14
    rax = v4398;

    // 0x1809d5166: add rsi, rdx
    rsi = v4416;

    // 0x1809d5169: mov r11, rsi
    r11 = v4448;

    // 0x1809d5176: mov rsi, r12
    rsi = v3127;

    // 0x1809d5179: xor rsi, rdx
    rsi = v4458;

    // 0x1809d5180: mov rcx, rsi
    rcx = v4469;

    // 0x1809d5187: mov rax, rsi
    rax = v4469;

    // 0x1809d519b: mov r8, r12
    r8 = v3127;

    // 0x1809d519e: xor r8, rdi
    r8 = v4498;

    // 0x1809d51a5: mov rcx, r8
    rcx = v4509;

    // 0x1809d51ac: mov r9, r8
    r9 = v4509;

    // 0x1809d51de: mov rdi, r12
    rdi = v3127;

    // 0x1809d51e1: xor rdi, rsi
    rdi = v4576;

    // 0x1809d51e8: mov rcx, rdi
    rcx = v4587;

    // 0x1809d51ef: mov r8, rdi
    r8 = v4587;

    // 0x1809d51f6: shr r8, cl
    r8 = v4602;

    // 0x1809d521a: mov r14, r10
    r14 = v4034;

    // 0x1809d5238: imul rdi, rsi
    rdi = v4669;

    // 0x1809d523c: mov r10, rdi
    r10 = v4690;

    // 0x1809d524f: mov rdi, r12
    rdi = v3127;

    // 0x1809d5252: xor rdi, rsi
    rdi = v4705;

    // 0x1809d5259: mov rcx, rdi
    rcx = v4716;

    // 0x1809d5260: mov r8, rdi
    r8 = v4716;

    // 0x1809d528a: mov r8, rsi
    r8 = v4787;

    // 0x1809d5297: mov rdi, r12
    rdi = v3127;

    // 0x1809d529a: xor rdi, rsi
    rdi = v4791;

    // 0x1809d52a1: mov rcx, rdi
    rcx = v4802;

    // 0x1809d52a8: mov r9, rdi
    r9 = v4802;

    // 0x1809d52d0: mov rax, r9
    rax = v4862;

    // 0x1809d52f1: mov rsi, r12
    rsi = v3127;

    // 0x1809d52f4: xor rsi, rdx
    rsi = v4920;

    // 0x1809d52fb: mov rcx, rsi
    rcx = v4931;

    // 0x1809d5302: mov rbx, rsi
    rbx = v4931;

    // 0x1809d532a: mov rdx, r12
    rdx = v3127;

    // 0x1809d532d: xor rdx, rax
    rdx = v4981;

    // 0x1809d5334: mov rcx, rdx
    rcx = v4992;

    // 0x1809d533b: mov r9, rdx
    r9 = v4992;

    // 0x1809d535d: lea rsi, [r10 + rdi]
    rsi = v4694;

    // 0x1809d5378: imul rdi, rax
    rdi = v5068;

    // 0x1809d538f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1809d5393: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1809d539a: mov r10, qword ptr [rcx + 8]
    r10 = v2059;

    // 0x1809d539e: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1809d53a9: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x1809d53b4: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x1809d53c2: mov rax, qword ptr [rcx + 0xf0]
    rax = v2247;

    // 0x1809d53c9: mov rcx, qword ptr [rcx + 0x120]
    rcx = v2058;

    // 0x1809d53f6: mov r8, qword ptr [rbp - 0x30]
    r8 = v2991;

    // 0x1809d541a: mov r15, r12
    r15 = v3127;

    // 0x1809d541d: xor r15, r8
    r15 = v5231;

    // 0x1809d5424: mov rcx, r15
    rcx = v5242;

    // 0x1809d542b: mov r14, r15
    r14 = v5242;

    // 0x1809d543f: mov r13, qword ptr [rbp - 0x28]
    r13 = v3049;

    // 0x1809d5455: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3771;

    // 0x1809d5493: xor r12, r8
    r12 = v5344;

    // 0x1809d549a: mov rcx, r12
    rcx = v5353;

    // 0x1809d54a1: mov r15, r12
    r15 = v5353;

    // 0x1809d54d9: mov r12, qword ptr [rbp - 0x20]
    r12 = v3129;

    // 0x1809d54dd: xor r12, r8
    r12 = v5428;

    // 0x1809d54e4: mov rcx, r12
    rcx = v5439;

    // 0x1809d54eb: mov r15, r12
    r15 = v5439;

    // 0x1809d54f2: shr r15, cl
    r15 = v5454;

    // 0x1809d550c: mov rcx, r15
    rcx = v5493;

    // 0x1809d551d: sub rcx, qword ptr [rbp - 0x98]
    rcx = v5510;

    // 0x1809d554b: imul r8, rdx
    r8 = v5536;

    // 0x1809d5564: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4034;

    // 0x1809d557b: xor rdi, rax
    rdi = t6;

    // 0x1809d5588: imul rsi, rdi
    rsi = t7;

    // 0x1809d558c: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5134;

    // 0x1809d5593: sub rdi, rbx
    rdi = t8;

    // 0x1809d5596: mov r9, qword ptr [rbp - 0x70]
    r9 = v4047;

    // 0x1809d559a: imul rdi, r9
    rdi = v5647;

    // 0x1809d559e: sub rsi, rbx
    rsi = t9;

    // 0x1809d55a1: sub rsi, rdi
    rsi = t10;

    // 0x1809d55a4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4369;

    // 0x1809d55ac: add rsi, rdi
    rsi = v5657;

    // 0x1809d55af: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5147;

    // 0x1809d55b6: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5190;

    // 0x1809d55bd: sub r13, r11
    r13 = t11;

    // 0x1809d55c0: mov rdi, rcx
    rdi = v5677;

    // 0x1809d55c3: or rdi, r9
    rdi = v5655;

    // 0x1809d55c6: imul r13, rdi
    r13 = v5695;

    // 0x1809d55ca: sub rax, r11
    rax = t12;

    // 0x1809d55cd: mov r9, r11
    r9 = v5691;

    // 0x1809d55d0: sub rax, r13
    rax = t13;

    // 0x1809d55d3: mov r11, qword ptr [rbp - 0x60]
    r11 = v4677;

    // 0x1809d55d7: imul rax, r11
    rax = v5726;

    // 0x1809d55db: add rax, r13
    rax = t14;

    // 0x1809d55de: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5160;

    // 0x1809d55e5: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5275;

    // 0x1809d55ec: sub r13, rcx
    r13 = t15;

    // 0x1809d55ef: imul r13, rdi
    r13 = v5752;

    // 0x1809d55f3: sub r10, rcx
    r10 = t16;

    // 0x1809d55f6: sub r10, r13
    r10 = t17;

    // 0x1809d55f9: imul r10, r11
    r10 = v5772;

    // 0x1809d55fd: add r10, r13
    r10 = t18;

    // 0x1809d5600: add rbx, rsi
    rbx = t19;

    // 0x1809d5603: neg rsi
    rsi = t20;

    // 0x1809d5606: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4833;

    // 0x1809d560d: mov rdi, r13
    rdi = v5808;

    // 0x1809d5610: or rdi, qword ptr [rbp - 0x78]
    rdi = v5076;

    // 0x1809d5617: add r9, rax
    r9 = t21;

    // 0x1809d561a: neg rax
    rax = t22;

    // 0x1809d561d: imul rax, rdi
    rax = v5834;

    // 0x1809d5621: add rcx, r10
    rcx = t23;

    // 0x1809d5624: neg r10
    r10 = t24;

    // 0x1809d5627: imul r10, rdi
    r10 = v5854;

    // 0x1809d562e: imul rsi, rdi
    rsi = v5800;

    // 0x1809d5632: add rsi, rbx
    rsi = t25;

    // 0x1809d5635: add rax, r9
    rax = t26;

    // 0x1809d5638: add r10, rcx
    r10 = t27;

    // 0x1809d563b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4291;

    // 0x1809d5649: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5175;

    // 0x1809d5650: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5207;

    // 0x1809d5657: sub rdx, r9
    rdx = v5910;

    // 0x1809d565a: mov rbx, r8
    rbx = v5613;

    // 0x1809d566e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1809d5684: setne al
    rax = t28;

    // 0x1809d5687: or al, r11b
    rax = t28;

    // 0x1809d568a: and al, r8b
    rax = t29;

    // 0x1809d5690: or rax, rdi
    rax = v5866;

    // 0x1809d5693: imul rax, rdx
    rax = v5914;

    // 0x1809d5697: add rax, r9
    rax = v6013;

    // 0x1809d56ab: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5119;

    // 0x1809d56fb: add rsi, qword ptr [rbp - 0x130]
    rsi = t30;

    // 0x1809d570f: add rsi, rdx
    rsi = t31;

    // 0x1809d572b: mov r9, qword ptr [rbp - 0x58]
    r9 = v3085;

    // 0x1809d5735: mov r9d, esi
    r9 = t32;

    // 0x1809d5738: sub r9d, r8d
    r9 = t33;

    // 0x1809d573b: imul r9d, edx
    r9 = t33;

    // 0x1809d573f: lea ebx, [r8 + r9]
    rbx = t34;

    // 0x1809d5746: sub r8d, r9d
    r8 = t35;

    // 0x1809d5749: add r8d, 0x37829011
    r8 = t36;

    // 0x1809d5750: imul r8d, r11d
    r8 = t36;

    // 0x1809d5754: add r8d, ebx
    r8 = t37;

    // 0x1809d577b: shr rsi, 0x20
    rsi = t38;

    // 0x1809d577f: sub esi, edi
    rsi = t39;

    // 0x1809d5781: imul esi, edx
    rsi = t39;

    // 0x1809d5784: lea eax, [rdi + rsi]
    rax = t40;

    // 0x1809d5789: sub edi, esi
    rdi = t41;

    // 0x1809d578b: add edi, 0x7b1d0e85
    rdi = t42;

    // 0x1809d5791: imul edi, r11d
    rdi = t42;

    // 0x1809d5795: add edi, eax
    rdi = t43;

    // 0x1809d57a7: mov r8, qword ptr [rbp - 0x10]
    r8 = v5119;

    // 0x1809d57b5: mov r12, qword ptr [rbp - 0x138]
    r12 = v2792;

    // 0x1809d5835: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3908;

    // 0x1809d5858: add rdx, rsi
    rdx = v6611;

    // 0x1809d585b: imul rdx, qword ptr [rbp - 0x70]
    rdx = v6613;

    // 0x1809d5875: sub rsi, rdi
    rsi = v6625;

    // 0x1809d5885: imul r8, qword ptr [rbp - 0x60]
    r8 = v6657;

    // 0x1809d589e: sub rsi, r9
    rsi = v6669;

    // 0x1809d58ae: imul r10, qword ptr [rbp - 0x78]
    r10 = v6701;

    // 0x1809d58c3: imul r11, qword ptr [rbp - 0x20]
    r11 = v6723;

    // 0x1809d58c8: add rax, r12
    rax = v6427;

    // 0x1809d58ce: add rax, rdi
    rax = v6743;

    // 0x1809d58d4: add rax, r9
    rax = v6759;

    // 0x1809d58ee: mov r12, rcx
    r12 = v5942;

    // 0x1809d58f8: pop rbp
    rbp = v2057;

    // 0x1816a0041: mov rbp, rsp
    rbp = v6824;

    // 0x1816a004b: mov rax, qword ptr [r12]
    rax = v5592;

    // 0x1816a0056: mov rax, qword ptr [r12 + 0x38]
    rax = v5877;

    // 0x1816a005f: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1816a006b: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1816a007a: mov r10, qword ptr [r12 + 0x1ac]
    r10 = v6578;

    // 0x1816a00a5: mov rdi, rdx
    rdi = v6931;

    // 0x1816a00af: mov rax, rcx
    rax = v6885;

    // 0x1816a00b2: sub rax, r9
    rax = t44;

    // 0x1816a00c2: add rcx, rax
    rcx = t45;

    // 0x1816a00cf: add rdx, rcx
    rdx = t46;

    // 0x1816a00ec: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5885;

    // 0x1816a00f5: imul rdx, rdi
    rdx = v6966;

    // 0x1816a00f9: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5893;

    // 0x1816a0117: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816a0126: mov rcx, qword ptr [r12 + 0x120]
    rcx = v6017;

    // 0x1816a0135: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1816a0150: mov ecx, dword ptr [r12 + 0x198]
    rcx = t37;

    // 0x1816a015f: mov rcx, qword ptr [r12 + 0x19c]
    rcx = t47;

    // 0x1816a01a3: mov rsi, rdx
    rsi = v7171;

    // 0x1816a01d7: add rcx, rax
    rcx = t48;

    // 0x1816a01da: imul rdx, rsi
    rdx = v7205;

    // 0x1816a01de: sub rcx, rdx
    rcx = t49;

    // 0x1816a01eb: add rax, rcx
    rax = t50;

    // 0x1816a01f5: imul rax, rdi
    rax = v7244;

    // 0x1816a020a: mov rcx, r9
    rcx = v6935;

    // 0x1816a0229: imul rdx, rcx
    rdx = v7298;

    // 0x1816a023a: mov eax, dword ptr [rax + rdx]
    rax = t51;

    // 0x1816a0278: mov rcx, rsi
    rcx = v7275;

    // 0x1816a0294: mov r12, rcx
    r12 = v7447;

    // 0x1816a029f: add r12, rax
    r12 = v7451;

    // 0x1816a02a4: mov rsi, r12
    rsi = v7483;

    // 0x1816a03c4: mov rdi, rdx
    rdi = v7883;

    // 0x1816a03c7: xor rdi, rax
    rdi = v7921;

    // 0x1816a03ce: mov rcx, rdi
    rcx = v7932;

    // 0x1816a03d5: mov r15, rdi
    r15 = v7932;

    // 0x1816a03f6: mov rsi, rdx
    rsi = v7883;

    // 0x1816a03f9: xor rsi, rax
    rsi = v7986;

    // 0x1816a0400: mov rcx, rsi
    rcx = v7997;

    // 0x1816a0407: mov rdi, rsi
    rdi = v7997;

    // 0x1816a0425: mov r9, rdx
    r9 = v7883;

    // 0x1816a0428: xor r9, rax
    r9 = v8044;

    // 0x1816a042f: mov rcx, r9
    rcx = v8055;

    // 0x1816a0436: mov rsi, r9
    rsi = v8055;

    // 0x1816a0461: xor rdx, rax
    rdx = v8111;

    // 0x1816a0468: mov rcx, rdx
    rcx = v8120;

    // 0x1816a046f: mov rdi, rdx
    rdi = v8120;

    // 0x1816a04cf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7378;

    // 0x1816a04d6: sub rdx, rax
    rdx = v8261;

    // 0x1816a04d9: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8269;

    // 0x1816a04de: add rax, qword ptr [rbp - 0x28]
    rax = v7347;

    // 0x1816a04f6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7062;

    // 0x1816a04fa: mov rdi, rdx
    rdi = v8310;

    // 0x1816a04fd: xor rdi, rax
    rdi = v8308;

    // 0x1816a0504: mov rcx, rdi
    rcx = v8321;

    // 0x1816a050b: mov rsi, rdi
    rsi = v8321;

    // 0x1816a051f: mov r9, rdx
    r9 = v8310;

    // 0x1816a0522: mov r10, rdx
    r10 = v8310;

    // 0x1816a0525: xor r9, r8
    r9 = v8350;

    // 0x1816a052c: mov rcx, r9
    rcx = v8363;

    // 0x1816a0533: mov rdx, r9
    rdx = v8363;

    // 0x1816a0565: mov rdi, r10
    rdi = v8354;

    // 0x1816a0568: xor rdi, rsi
    rdi = v8431;

    // 0x1816a056f: mov rcx, rdi
    rcx = v8442;

    // 0x1816a0576: mov r8, rdi
    r8 = v8442;

    // 0x1816a05a1: mov r8, r10
    r8 = v8354;

    // 0x1816a05a4: xor r8, rsi
    r8 = v8498;

    // 0x1816a05ab: mov rcx, r8
    rcx = v8509;

    // 0x1816a05b2: mov r9, r8
    r9 = v8509;

    // 0x1816a05e6: mov r8, r10
    r8 = v8354;

    // 0x1816a05e9: mov r15, r10
    r15 = v8354;

    // 0x1816a05ec: xor r8, rdi
    r8 = v8581;

    // 0x1816a05f3: mov rcx, r8
    rcx = v8594;

    // 0x1816a05fa: mov r9, r8
    r9 = v8594;

    // 0x1816a063a: mov rax, qword ptr [rbp - 0x58]
    rax = v6898;

    // 0x1816a064f: mov r13, qword ptr [rbp - 0x30]
    r13 = v7114;

    // 0x1816a0653: mov rdi, r13
    rdi = v8700;

    // 0x1816a065d: mov rcx, rdi
    rcx = v8711;

    // 0x1816a0664: mov rsi, rdi
    rsi = v8711;

    // 0x1816a0678: mov r9, r13
    r9 = v8700;

    // 0x1816a0682: mov rcx, r9
    rcx = v8751;

    // 0x1816a0689: mov r10, r9
    r10 = v8751;

    // 0x1816a0690: shr r10, cl
    r10 = v8766;

    // 0x1816a06a1: mov rcx, rax
    rcx = v8686;

    // 0x1816a06c0: sub rdx, r12
    rdx = v8842;

    // 0x1816a06c3: imul rdx, rax
    rdx = v8844;

    // 0x1816a06e7: mov r9, r13
    r9 = v8700;

    // 0x1816a06f1: mov rcx, r9
    rcx = v8893;

    // 0x1816a06f8: mov r10, r9
    r10 = v8893;

    // 0x1816a072a: mov r10, r13
    r10 = v8700;

    // 0x1816a0734: mov rcx, r10
    rcx = v8970;

    // 0x1816a073b: mov r11, r10
    r11 = v8970;

    // 0x1816a076f: mov rax, r15
    rax = v8585;

    // 0x1816a0772: mov r11, r15
    r11 = v8585;

    // 0x1816a0775: xor r11, r10
    r11 = v9047;

    // 0x1816a077c: mov rcx, r11
    rcx = v9060;

    // 0x1816a0783: mov r9, r11
    r9 = v9060;

    // 0x1816a079a: xor r15, rbx
    r15 = v9096;

    // 0x1816a07a1: mov rcx, r15
    rcx = v9105;

    // 0x1816a07a8: mov r11, r15
    r11 = v9105;

    // 0x1816a07ca: mov rbx, rax
    rbx = v9049;

    // 0x1816a07cd: xor rbx, r10
    rbx = v9156;

    // 0x1816a07d4: mov rcx, rbx
    rcx = v9167;

    // 0x1816a07db: mov r15, rbx
    r15 = v9167;

    // 0x1816a0816: xor rax, r11
    rax = v9239;

    // 0x1816a081d: mov rcx, rax
    rcx = v9248;

    // 0x1816a0824: mov r15, rax
    r15 = v9248;

    // 0x1816a0856: mov r9, qword ptr [rbp - 0x18]
    r9 = v9034;

    // 0x1816a0872: mov rcx, r13
    rcx = v9370;

    // 0x1816a0879: mov r8, r13
    r8 = v9370;

    // 0x1816a0894: add rdx, r12
    rdx = v8852;

    // 0x1816a0897: mov rax, r8
    rax = v9410;

    // 0x1816a08b8: mov r9, qword ptr [rbp - 0x88]
    r9 = v7010;

    // 0x1816a08bf: mov r8, r9
    r8 = v9462;

    // 0x1816a08c2: xor r8, rax
    r8 = t52;

    // 0x1816a08c5: imul r8, rax
    r8 = t53;

    // 0x1816a08c9: mov rcx, r8
    rcx = v9473;

    // 0x1816a08cc: shr rcx, 0x3c
    rcx = t54;

    // 0x1816a08d0: mov rdi, r8
    rdi = v9473;

    // 0x1816a08d3: shr rdi, 0x20
    rdi = t55;

    // 0x1816a08d7: shr rdi, cl
    rdi = t56;

    // 0x1816a08da: add rsi, rdx
    rsi = v9428;

    // 0x1816a08dd: xor rdi, r8
    rdi = t57;

    // 0x1816a08e0: imul rdi, rax
    rdi = t58;

    // 0x1816a08ee: mov r8, r9
    r8 = v9462;

    // 0x1816a08f1: xor r8, rdx
    r8 = t59;

    // 0x1816a08f4: imul r8, rdx
    r8 = t60;

    // 0x1816a08f8: mov rcx, r8
    rcx = v9532;

    // 0x1816a08fb: shr rcx, 0x3c
    rcx = t61;

    // 0x1816a08ff: mov rax, r8
    rax = v9532;

    // 0x1816a0902: shr rax, 0x20
    rax = t62;

    // 0x1816a0906: shr rax, cl
    rax = t63;

    // 0x1816a0909: xor rax, r8
    rax = t64;

    // 0x1816a090c: imul rax, rdx
    rax = t65;

    // 0x1816a0910: xor rdi, rax
    rdi = t66;

    // 0x1816a091d: xor rcx, rdi
    rcx = t67;

    // 0x1816a0920: mov r10, rcx
    r10 = v9581;

    // 0x1816a0934: mov r8, r9
    r8 = v9462;

    // 0x1816a0937: xor r8, rdi
    r8 = t68;

    // 0x1816a093a: imul r8, rdi
    r8 = t69;

    // 0x1816a093e: mov rcx, r8
    rcx = v9612;

    // 0x1816a0941: shr rcx, 0x3c
    rcx = t70;

    // 0x1816a0945: mov rdx, r8
    rdx = v9612;

    // 0x1816a0948: shr rdx, 0x20
    rdx = t71;

    // 0x1816a094c: shr rdx, cl
    rdx = t72;

    // 0x1816a094f: xor rdx, r8
    rdx = t73;

    // 0x1816a0952: imul rdx, rdi
    rdx = t74;

    // 0x1816a0956: xor rdx, rax
    rdx = t75;

    // 0x1816a0963: mov r8, r9
    r8 = v9462;

    // 0x1816a0966: xor r8, rdi
    r8 = t76;

    // 0x1816a0969: imul r8, rdi
    r8 = t77;

    // 0x1816a096d: mov rcx, r8
    rcx = v9670;

    // 0x1816a0970: shr rcx, 0x3c
    rcx = t78;

    // 0x1816a0974: mov r9, r8
    r9 = v9670;

    // 0x1816a0977: shr r9, 0x20
    r9 = t79;

    // 0x1816a097b: shr r9, cl
    r9 = t80;

    // 0x1816a0988: xor rcx, rdx
    rcx = t81;

    // 0x1816a098b: mov r11, rcx
    r11 = v9701;

    // 0x1816a0995: xor r9, r8
    r9 = t82;

    // 0x1816a0998: imul r9, rdi
    r9 = t83;

    // 0x1816a099c: xor r9, rax
    r9 = t84;

    // 0x1816a09a9: xor rax, r9
    rax = t85;

    // 0x1816a09ac: mov r9, rax
    r9 = v9741;

    // 0x1816a09b6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7171;

    // 0x1816a09bf: mov r15, qword ptr [rbp - 0x58]
    r15 = v6898;

    // 0x1816a09da: imul rdi, rax
    rdi = v9776;

    // 0x1816a09ef: mov rcx, r10
    rcx = v9588;

    // 0x1816a09f2: or rcx, r11
    rcx = t86;

    // 0x1816a09f5: or rcx, r9
    rcx = t87;

    // 0x1816a09f8: setne cl
    rcx = t88;

    // 0x1816a09fb: and cl, dl
    rcx = t89;

    // 0x1816a09fd: and cl, byte ptr [rbp - 0x98]
    rcx = t90;

    // 0x1816a0a0e: add r8, rax
    r8 = v9801;

    // 0x1816a0a1b: mov r14, qword ptr [rbp - 0x60]
    r14 = v6993;

    // 0x1816a0a1f: mov r11, r14
    r11 = v9872;

    // 0x1816a0a22: xor r11, r9
    r11 = t91;

    // 0x1816a0a25: imul r11, r9
    r11 = t92;

    // 0x1816a0a29: mov rcx, r11
    rcx = v9883;

    // 0x1816a0a2c: shr rcx, 0x3c
    rcx = t93;

    // 0x1816a0a30: mov r10, r11
    r10 = v9883;

    // 0x1816a0a33: shr r10, 0x20
    r10 = t94;

    // 0x1816a0a37: shr r10, cl
    r10 = t95;

    // 0x1816a0a47: xor r10, r11
    r10 = t96;

    // 0x1816a0a4a: imul r10, r9
    r10 = t97;

    // 0x1816a0a58: mov r11, r14
    r11 = v9872;

    // 0x1816a0a5b: xor r11, r9
    r11 = t98;

    // 0x1816a0a5e: imul r11, r9
    r11 = t99;

    // 0x1816a0a62: mov rcx, r11
    rcx = v9944;

    // 0x1816a0a65: shr rcx, 0x3c
    rcx = t100;

    // 0x1816a0a69: mov r8, r11
    r8 = v9944;

    // 0x1816a0a6c: shr r8, 0x20
    r8 = t101;

    // 0x1816a0a70: shr r8, cl
    r8 = t102;

    // 0x1816a0a73: xor r8, r11
    r8 = t103;

    // 0x1816a0a76: imul r8, r9
    r8 = t104;

    // 0x1816a0a7a: xor r8, r10
    r8 = t105;

    // 0x1816a0a87: mov r11, r14
    r11 = v9872;

    // 0x1816a0a8a: xor r11, r9
    r11 = t106;

    // 0x1816a0a8d: imul r11, r9
    r11 = t107;

    // 0x1816a0a91: mov rcx, r11
    rcx = v10002;

    // 0x1816a0a94: shr rcx, 0x3c
    rcx = t108;

    // 0x1816a0a98: mov rbx, r11
    rbx = v10002;

    // 0x1816a0a9b: shr rbx, 0x20
    rbx = t109;

    // 0x1816a0a9f: shr rbx, cl
    rbx = t110;

    // 0x1816a0aac: xor rcx, r8
    rcx = t111;

    // 0x1816a0aaf: xor rbx, r11
    rbx = t112;

    // 0x1816a0ab2: imul rbx, r9
    rbx = t113;

    // 0x1816a0ab6: xor rbx, r10
    rbx = t114;

    // 0x1816a0ac3: xor r8, rbx
    r8 = t115;

    // 0x1816a0ac6: or r8, rcx
    r8 = t116;

    // 0x1816a0ad3: mov r11, r14
    r11 = v9872;

    // 0x1816a0ad6: xor r11, r9
    r11 = t117;

    // 0x1816a0ad9: imul r11, r9
    r11 = t118;

    // 0x1816a0add: mov rcx, r11
    rcx = v10085;

    // 0x1816a0ae0: shr rcx, 0x3c
    rcx = t119;

    // 0x1816a0ae4: mov rbx, r11
    rbx = v10085;

    // 0x1816a0ae7: shr rbx, 0x20
    rbx = t120;

    // 0x1816a0aeb: shr rbx, cl
    rbx = t121;

    // 0x1816a0aee: xor rbx, r11
    rbx = t122;

    // 0x1816a0af1: imul rbx, r9
    rbx = t123;

    // 0x1816a0af5: xor rbx, r10
    rbx = t124;

    // 0x1816a0b02: xor rcx, rbx
    rcx = t125;

    // 0x1816a0b08: mov r9, qword ptr [rbp - 0x38]
    r9 = v6933;

    // 0x1816a0b17: imul rdx, r11
    rdx = v9914;

    // 0x1816a0b1b: or rcx, r8
    rcx = t126;

    // 0x1816a0b23: sete cl
    rcx = t127;

    // 0x1816a0b26: and ecx, r9d
    rcx = t128;

    // 0x1816a0b29: mov r9, rcx
    r9 = v10181;

    // 0x1816a0b36: mov rbx, r14
    rbx = v9872;

    // 0x1816a0b39: xor rbx, r11
    rbx = t129;

    // 0x1816a0b3c: imul rbx, r11
    rbx = t130;

    // 0x1816a0b40: mov rcx, rbx
    rcx = v10201;

    // 0x1816a0b43: shr rcx, 0x3c
    rcx = t131;

    // 0x1816a0b47: mov r8, rbx
    r8 = v10201;

    // 0x1816a0b4a: shr r8, 0x20
    r8 = t132;

    // 0x1816a0b4e: shr r8, cl
    r8 = t133;

    // 0x1816a0b51: xor r8, rbx
    r8 = t134;

    // 0x1816a0b54: imul r8, r11
    r8 = t135;

    // 0x1816a0b58: xor r8, r10
    r8 = t136;

    // 0x1816a0b62: mov rcx, r8
    rcx = v10241;

    // 0x1816a0b65: sub rcx, rsi
    rcx = t137;

    // 0x1816a0b68: sub rcx, rdi
    rcx = t138;

    // 0x1816a0b6b: sub rcx, rax
    rcx = v10269;

    // 0x1816a0b6e: sub rcx, rdx
    rcx = t139;

    // 0x1816a0b7b: add r10, rcx
    r10 = t140;

    // 0x1816a0b88: add rsi, rax
    rsi = v10311;

    // 0x1816a0b9b: imul r10, r9
    r10 = t141;

    // 0x1816a0b9f: add rax, r10
    rax = t142;

    // 0x1816a0bb0: mov rax, qword ptr [rbp - 0x50]
    rax = v6859;

    // 0x1816a0bb4: imul rcx, rax
    rcx = t143;

    // 0x1816a0bb8: imul rcx, r9
    rcx = t144;

    // 0x1816a0bbc: mov r10, r9
    r10 = v10188;

    // 0x1816a0bbf: add rcx, rax
    rcx = t145;

    // 0x1816a0bc6: mov r8, qword ptr [rbp - 0x48]
    r8 = v7275;

    // 0x1816a0c01: mov rbx, r8
    rbx = v10401;

    // 0x1816a0c08: mov rsi, r8
    rsi = v10401;

    // 0x1816a0c48: mov r11, r8
    r11 = v10401;

    // 0x1816a0c75: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8289;

    // 0x1816a0c7c: movzx edx, byte ptr [rdx + rdi]
    rdx = t146;

    // 0x1816a0c84: seta dl
    rdx = t147;

    // 0x1816a0cc7: or rax, r10
    rax = v10380;

    // 0x1816a0cca: mov r8, r10
    r8 = v10380;

    // 0x1816a0ccd: mov rcx, r14
    rcx = v9872;

    // 0x1816a0cd0: sub rcx, rdx
    rcx = t148;

    // 0x1816a0cd3: imul rcx, rax
    rcx = t149;

    // 0x1816a0cd7: add rcx, rdx
    rcx = t150;

    // 0x1816a0ce8: mov rdi, r15
    rdi = v9765;

    // 0x1816a0d12: add rdx, qword ptr [rbp - 0xa8]
    rdx = t151;

    // 0x1816a0d19: add rdx, rcx
    rdx = t152;

    // 0x1816a0d3a: imul rbx, qword ptr [rbp - 0xa0]
    rbx = t153;

    // 0x1816a0d42: add rbx, rdx
    rbx = t154;

    // 0x1816a0d45: mov r9d, edx
    r9 = t155;

    // 0x1816a0d48: shr r9d, cl
    r9 = t156;

    // 0x1816a0d51: mov ecx, r9d
    rcx = t156;

    // 0x1816a0d54: imul ecx, esi
    rcx = t157;

    // 0x1816a0d65: and ecx, esi
    rcx = t158;

    // 0x1816a0d67: or rcx, rax
    rcx = t159;

    // 0x1816a0d6a: mov rax, qword ptr [rbp - 0x88]
    rax = v7010;

    // 0x1816a0d71: sub rcx, rax
    rcx = t160;

    // 0x1816a0d74: mov r15, qword ptr [rbp - 0x20]
    r15 = v10152;

    // 0x1816a0d78: imul rcx, r15
    rcx = v10972;

    // 0x1816a0d86: imul r10, rax
    r10 = t161;

    // 0x1816a0d8a: add rax, rcx
    rax = t162;

    // 0x1816a0d8d: sub r10, rcx
    r10 = t163;

    // 0x1816a0d90: imul r10, r8
    r10 = t164;

    // 0x1816a0d94: add r10, rax
    r10 = t165;

    // 0x1816a0da1: mov rax, qword ptr [rbp - 0xf8]
    rax = v7023;

    // 0x1816a0db0: mov rsi, r8
    rsi = v10787;

    // 0x1816a0db7: add r13, rax
    r13 = v11022;

    // 0x1816a0dba: mov r14, qword ptr [rbp - 0x80]
    r14 = v8817;

    // 0x1816a0dbe: mov r11, r14
    r11 = v11053;

    // 0x1816a0dc5: mov r8, r11
    r8 = v11057;

    // 0x1816a0dc8: or r8, r15
    r8 = v11064;

    // 0x1816a0dcb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8655;

    // 0x1816a0dcf: or r8, rdx
    r8 = v11066;

    // 0x1816a0dd2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9845;

    // 0x1816a0dd6: or rcx, qword ptr [rbp - 0x18]
    rcx = v9343;

    // 0x1816a0dda: or r8, rcx
    r8 = v11075;

    // 0x1816a0ddd: mov rdi, r8
    rdi = v11091;

    // 0x1816a0de0: or rdi, rsi
    rdi = t166;

    // 0x1816a0ded: imul rax, rdi
    rax = t167;

    // 0x1816a0dfb: add rdi, rax
    rdi = t168;

    // 0x1816a0dfe: imul rdi, qword ptr [rbp - 0x100]
    rdi = t169;

    // 0x1816a0e06: or r11, rdx
    r11 = v11057;

    // 0x1816a0e09: or r11, rcx
    r11 = v11127;

    // 0x1816a0e1a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7049;

    // 0x1816a0e21: imul rcx, rdx
    rcx = t170;

    // 0x1816a0e25: imul r11, rdx
    r11 = v11145;

    // 0x1816a0e29: imul r12, r11
    r12 = t171;

    // 0x1816a0e2d: add r12, rcx
    r12 = t172;

    // 0x1816a0e30: imul r11, rax
    r11 = t173;

    // 0x1816a0e3e: imul rsi, rdx
    rsi = t174;

    // 0x1816a0e42: add rbx, r11
    rbx = t175;

    // 0x1816a0e45: add rsi, r11
    rsi = t176;

    // 0x1816a0e48: imul rbx, r15
    rbx = v11177;

    // 0x1816a0e4c: add r12, rbx
    r12 = t177;

    // 0x1816a0e4f: sub rsi, rbx
    rsi = t178;

    // 0x1816a0e52: mov r15, qword ptr [rbp - 0x70]
    r15 = v10787;

    // 0x1816a0e56: imul rsi, r15
    rsi = t179;

    // 0x1816a0e5a: add rsi, r12
    rsi = t180;

    // 0x1816a0e67: imul rbx, qword ptr [rbp - 0x108]
    rbx = t181;

    // 0x1816a0e6f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7062;

    // 0x1816a0e73: sub rbx, rcx
    rbx = v11229;

    // 0x1816a0e76: imul rbx, r14
    rbx = v11235;

    // 0x1816a0e88: lea r11, [rbx + rcx]
    r11 = v11243;

    // 0x1816a0e93: sub rcx, r11
    rcx = t182;

    // 0x1816a0e96: add rcx, qword ptr [rbp - 0x48]
    rcx = t183;

    // 0x1816a0e9a: mov rax, qword ptr [rbp - 0xe8]
    rax = v7838;

    // 0x1816a0eb8: mov rax, qword ptr [rbp - 0x118]
    rax = v7101;

    // 0x1816a0ebf: sub rax, r11
    rax = t184;

    // 0x1816a0ec2: mov r14, qword ptr [rbp - 0x18]
    r14 = v9343;

    // 0x1816a0eca: add r11, rax
    r11 = v11253;

    // 0x1816a0ecd: sub rcx, rax
    rcx = v11270;

    // 0x1816a0ed0: add rax, rbx
    rax = v11243;

    // 0x1816a0ed3: sub r12, rax
    r12 = t185;

    // 0x1816a0ed6: imul rcx, qword ptr [rbp - 0x30]
    rcx = v11325;

    // 0x1816a0edb: add r11, rcx
    r11 = t186;

    // 0x1816a0ede: sub r12, rcx
    r12 = t187;

    // 0x1816a0ee1: sub rdx, r11
    rdx = t188;

    // 0x1816a0ee9: sub r9, r11
    r9 = t189;

    // 0x1816a0eec: add r11, rdx
    r11 = v11353;

    // 0x1816a0eef: sub r9, rdx
    r9 = v11381;

    // 0x1816a0ef2: sub r12, rdx
    r12 = v11361;

    // 0x1816a0ef5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10152;

    // 0x1816a0ef9: imul r9, rbx
    r9 = v11397;

    // 0x1816a0efd: add r11, r9
    r11 = t190;

    // 0x1816a0f00: sub r12, r9
    r12 = t191;

    // 0x1816a0f03: imul r12, r15
    r12 = t192;

    // 0x1816a0f07: add r12, r11
    r12 = t193;

    // 0x1816a0f0a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9741;

    // 0x1816a0f11: or rcx, qword ptr [rbp - 0xc8]
    rcx = t194;

    // 0x1816a0f18: mov rax, r15
    rax = v11213;

    // 0x1816a0f1b: or rax, rbx
    rax = t195;

    // 0x1816a0f28: or rcx, qword ptr [rbp - 0xd0]
    rcx = t196;

    // 0x1816a0f2f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6809;

    // 0x1816a0f36: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10349;

    // 0x1816a0f3d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10382;

    // 0x1816a0f45: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10803;

    // 0x1816a0f70: mov r12, rcx
    r12 = v11483;

    // 0x1816a0f73: sete cl
    rcx = t197;

    // 0x1816a0f76: or cl, bl
    rcx = t197;

    // 0x1816a0f78: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8233;

    // 0x1816a0f8c: or rcx, rax
    rcx = v11458;

    // 0x1816a0f99: imul rax, rcx
    rax = t198;

    // 0x1816a0fa7: add rcx, rax
    rcx = t199;

    // 0x1816a0faa: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t200;

    // 0x1816a0fc8: mov rdi, qword ptr [rbp - 0x120]
    rdi = v7075;

    // 0x1816a0fe5: add rsi, rcx
    rsi = v11661;

    // 0x1816a0ffa: add r8, rcx
    r8 = v11685;

    // 0x1816a1001: add r8, rsi
    r8 = v11675;

    // 0x1816a1016: mov rax, qword ptr [rbp - 0x58]
    rax = v6898;

    // 0x1816a1044: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6846;

    // 0x1816a1062: mov r15, r14
    r15 = v11311;

    // 0x1816a1081: add rdx, qword ptr [rbp - 0xb8]
    rdx = t201;

    // 0x1816a108c: mov ebx, edx
    rbx = t202;

    // 0x1816a108e: sub ebx, edi
    rbx = t203;

    // 0x1816a1093: sub ebx, r10d
    rbx = t204;

    // 0x1816a109f: mov r13, qword ptr [rbp - 0x28]
    r13 = v9845;

    // 0x1816a10aa: sub ebx, r8d
    rbx = t204;

    // 0x1816a10ad: mov r14, qword ptr [rbp - 0x70]
    r14 = v10787;

    // 0x1816a10b1: imul ebx, r14d
    rbx = t205;

    // 0x1816a10b5: add ebx, edi
    rbx = t206;

    // 0x1816a10db: mov r10, r15
    r10 = v11812;

    // 0x1816a10eb: shr rdx, 0x20
    rdx = t207;

    // 0x1816a10ef: sub edx, edi
    rdx = t208;

    // 0x1816a10f4: sub edx, ecx
    rdx = t209;

    // 0x1816a10fd: mov rbx, r13
    rbx = v11905;

    // 0x1816a1105: sub edx, ecx
    rdx = t209;

    // 0x1816a1107: imul edx, r14d
    rdx = t210;

    // 0x1816a110b: add edx, esi
    rdx = t211;

    // 0x1816a1115: mov r11, qword ptr [rbp - 0x128]
    r11 = v6872;

    // 0x1816a111c: mov r8, r9
    r8 = v11770;

    // 0x1816a115c: mov r9, r13
    r9 = v11905;

    // 0x1816a1211: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8655;

    // 0x1816a1231: add rcx, rdx
    rcx = v12432;

    // 0x1816a1234: imul rcx, qword ptr [rbp - 0x80]
    rcx = v12434;

    // 0x1816a124d: sub rdx, rsi
    rdx = v12446;

    // 0x1816a125d: imul rdi, qword ptr [rbp - 0x30]
    rdi = v12478;

    // 0x1816a1276: sub rdx, r8
    rdx = v12490;

    // 0x1816a1286: imul r9, qword ptr [rbp - 0x20]
    r9 = v12522;

    // 0x1816a129b: imul r10, r14
    r10 = t212;

    // 0x1816a129f: add rax, r11
    rax = v12110;

    // 0x1816a12a5: add rax, rsi
    rax = v12564;

    // 0x1816a12ab: add rax, r8
    rax = v12580;

    // 0x1816a12b1: add rax, r10
    rax = t213;

    // 0x1816a12b4: add rax, qword ptr [rbp - 0x38]
    rax = t214;

    // 0x1816a12c2: add rcx, rax
    rcx = t215;

    // 0x1816a12cc: pop rbp
    rbp = v6819;

    // 0x180401c06: mov rsp, r12
    rsp = v11579;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11498;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11511;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11012;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v11045;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11123;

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
    rsi = v11219;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11439;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11640;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11705;

    // 0x180185a9d: mov rsi, rdx
    rsi = v12672;

    // 0x180185aa0: mov rbx, rcx
    rbx = v12670;

    // 0x180185aad: mov rdx, rcx
    rdx = v12670;

    // 0x180185ab0: imul rdx, rax
    rdx = t216;

    // 0x180185ab4: mov r15, rdx
    r15 = v12822;

    // 0x180185ab7: shr r15, 0x20
    r15 = t217;

    // 0x180185abb: mov rcx, rdx
    rcx = v12822;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t218;

    // 0x180185ac2: shr r15, cl
    r15 = t219;

    // 0x180185ac5: xor r15, rdx
    r15 = t220;

    // 0x180185ac8: imul r15, rax
    r15 = t221;

    // 0x180185acc: xor r15, rbx
    r15 = t222;

    // 0x180185ad9: imul rax, r15
    rax = t223;

    // 0x180185ae4: neg rax
    rax = t224;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t225;

    // 0x180185b00: neg rax
    rax = t226;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t227;

    // 0x180185b1c: neg rax
    rax = t228;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t229;

    // 0x180185b38: neg rax
    rax = t230;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t231;

    // 0x180185b57: xor r8, rbx
    r8 = t232;

    // 0x180185b5a: xor r8, rax
    r8 = t233;

    // 0x180185b67: imul rax, r15
    rax = t234;

    // 0x180185b72: sub r9, rax
    r9 = t235;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t236;
    *(uint8_t*)0x7fff001fee4e = t237;
    *(uint8_t*)0x7fff001fee4d = t238;
    *(uint8_t*)0x7fff001fee4c = t239;
    *(uint8_t*)0x7fff001fee4b = t240;
    *(uint8_t*)0x7fff001fee4a = t241;
    *(uint8_t*)0x7fff001fee49 = t242;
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
    *(uint8_t*)0x7fff001fee7f = t243;
    *(uint8_t*)0x7fff001fee7e = t244;
    *(uint8_t*)0x7fff001fee7d = t245;
    *(uint8_t*)0x7fff001fee7c = t246;
    *(uint8_t*)0x7fff001fee7b = t247;
    *(uint8_t*)0x7fff001fee7a = t248;
    *(uint8_t*)0x7fff001fee79 = t249;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001feebf = t257;
    *(uint8_t*)0x7fff001feebe = t258;
    *(uint8_t*)0x7fff001feebd = t259;
    *(uint8_t*)0x7fff001feebc = t260;
    *(uint8_t*)0x7fff001feebb = t261;
    *(uint8_t*)0x7fff001feeba = t262;
    *(uint8_t*)0x7fff001feeb9 = t263;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t264;
    *(uint8_t*)0x7fff001feec6 = t265;
    *(uint8_t*)0x7fff001feec5 = t266;
    *(uint8_t*)0x7fff001feec4 = t267;
    *(uint8_t*)0x7fff001feec3 = t268;
    *(uint8_t*)0x7fff001feec2 = t269;
    *(uint8_t*)0x7fff001feec1 = t270;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t271;
    *(uint8_t*)0x7fff001feee6 = t272;
    *(uint8_t*)0x7fff001feee5 = t273;
    *(uint8_t*)0x7fff001feee4 = t274;
    *(uint8_t*)0x7fff001feee3 = t275;
    *(uint8_t*)0x7fff001feee2 = t276;
    *(uint8_t*)0x7fff001feee1 = t277;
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
    *(uint8_t*)0x7fff001feeff = t278;
    *(uint8_t*)0x7fff001feefe = t279;
    *(uint8_t*)0x7fff001feefd = t280;
    *(uint8_t*)0x7fff001feefc = t281;
    *(uint8_t*)0x7fff001feefb = t282;
    *(uint8_t*)0x7fff001feefa = t283;
    *(uint8_t*)0x7fff001feef9 = t284;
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
    *(uint8_t*)0x7fff001fef0f = t285;
    *(uint8_t*)0x7fff001fef0e = t286;
    *(uint8_t*)0x7fff001fef0d = t287;
    *(uint8_t*)0x7fff001fef0c = t288;
    *(uint8_t*)0x7fff001fef0b = t289;
    *(uint8_t*)0x7fff001fef0a = t290;
    *(uint8_t*)0x7fff001fef09 = t291;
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
    *(uint8_t*)0x7fff001fef37 = t292;
    *(uint8_t*)0x7fff001fef36 = t293;
    *(uint8_t*)0x7fff001fef35 = t294;
    *(uint8_t*)0x7fff001fef34 = t295;
    *(uint8_t*)0x7fff001fef33 = t296;
    *(uint8_t*)0x7fff001fef32 = t297;
    *(uint8_t*)0x7fff001fef31 = t298;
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
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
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
    *(uint8_t*)0x7fff001fef7f = t306;
    *(uint8_t*)0x7fff001fef7e = t307;
    *(uint8_t*)0x7fff001fef7d = t308;
    *(uint8_t*)0x7fff001fef7c = t309;
    *(uint8_t*)0x7fff001fef7b = t310;
    *(uint8_t*)0x7fff001fef7a = t311;
    *(uint8_t*)0x7fff001fef79 = t312;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t313;
    *(uint8_t*)0x7fff001fefbe = t314;
    *(uint8_t*)0x7fff001fefbd = t315;
    *(uint8_t*)0x7fff001fefbc = t316;
    *(uint8_t*)0x7fff001fefbb = t317;
    *(uint8_t*)0x7fff001fefba = t318;
    *(uint8_t*)0x7fff001fefb9 = t319;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803be929: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021b8ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021b8fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809d4bfa: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809d4c0a: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1809d4c30: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5bf629c67954ab80;

    // 0x1809d4c41: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t320;
    *(uint8_t*)0x7fff001fed06 = t321;
    *(uint8_t*)0x7fff001fed05 = t322;
    *(uint8_t*)0x7fff001fed04 = t323;
    *(uint8_t*)0x7fff001fed03 = t324;
    *(uint8_t*)0x7fff001fed02 = t325;
    *(uint8_t*)0x7fff001fed01 = t326;
    *(uint64_t*)0x7fff001fed00 = v2832;

    // 0x1809d4c54: cmp r14, rax
    *(bytes<0>*)<sym> = 0xaf1672908d836a90;

    // 0x1809d4c5a: mov dword ptr [rbp - 0x14], edx
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x1809d4c67: cmp r14, rax
    *(bytes<0>*)<sym> = 0xaf1672908d836a8f;

    // 0x1809d4ccc: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2991;

    // 0x1809d4cf7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x1809d4d07: cmp r14, rax
    *(bytes<0>*)<sym> = 0xed2d20a002fa108;

    // 0x1809d4d27: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1809d4db1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d4dbb: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1809d4dce: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3129;

    // 0x1809d4df7: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3258;

    // 0x1809d4e0a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d4e13: mov dword ptr [rbp - 0x4c], edx
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1809d4e55: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d4e60: mov dword ptr [rbp - 0x44], ecx
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x1809d4e65: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3488;

    // 0x1809d4f57: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t327;
    *(uint8_t*)0x7fff001fed4e = t328;
    *(uint8_t*)0x7fff001fed4d = t329;
    *(uint8_t*)0x7fff001fed4c = t330;
    *(uint8_t*)0x7fff001fed4b = t331;
    *(uint8_t*)0x7fff001fed4a = t332;
    *(uint8_t*)0x7fff001fed49 = t333;
    *(uint64_t*)0x7fff001fed48 = v3771;

    // 0x1809d4f61: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3085;

    // 0x1809d4fb3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdb34597204f2b598;

    // 0x1809d4fc3: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3908;

    // 0x1809d5034: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4047;

    // 0x1809d505b: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v4090;

    // 0x1809d5068: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1809d50ae: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v4195;

    // 0x1809d50ba: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1809d50fb: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v4291;

    // 0x1809d5108: mov dword ptr [rbp - 0x3c], ecx
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1809d5137: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4369;

    // 0x1809d5145: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v4398;

    // 0x1809d521d: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4034;

    // 0x1809d5234: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4677;

    // 0x1809d5283: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x240f71d729d230bf;

    // 0x1809d52b8: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4833;

    // 0x1809d52c9: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v4862;

    // 0x1809d52d3: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v4456;

    // 0x1809d52dd: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4694;

    // 0x1809d5350: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5032;

    // 0x1809d5374: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5076;

    // 0x1809d538c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xaa83879d9d5e01d3;

    // 0x1809d5396: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x21;
    *(uint8_t*)0x7fff001fee26 = 0xc;
    *(uint8_t*)0x7fff001fee25 = 0xac;
    *(uint8_t*)0x7fff001fee24 = 0x28;
    *(uint8_t*)0x7fff001fee23 = 0xe8;
    *(uint8_t*)0x7fff001fee22 = 0x46;
    *(uint8_t*)0x7fff001fee21 = 0x87;
    *(uint64_t*)0x7fff001fee20 = v5119;

    // 0x1809d53a2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t334;
    *(uint8_t*)0x7fff001fed8e = t335;
    *(uint8_t*)0x7fff001fed8d = t336;
    *(uint8_t*)0x7fff001fed8c = t337;
    *(uint8_t*)0x7fff001fed8b = t338;
    *(uint8_t*)0x7fff001fed8a = t339;
    *(uint8_t*)0x7fff001fed89 = t340;
    *(uint64_t*)0x7fff001fed88 = v5134;

    // 0x1809d53ad: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t341;
    *(uint8_t*)0x7fff001fed7e = t342;
    *(uint8_t*)0x7fff001fed7d = t343;
    *(uint8_t*)0x7fff001fed7c = t344;
    *(uint8_t*)0x7fff001fed7b = t345;
    *(uint8_t*)0x7fff001fed7a = t346;
    *(uint8_t*)0x7fff001fed79 = t347;
    *(uint64_t*)0x7fff001fed78 = v5147;

    // 0x1809d53bb: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t348;
    *(uint8_t*)0x7fff001fed6e = t349;
    *(uint8_t*)0x7fff001fed6d = t350;
    *(uint8_t*)0x7fff001fed6c = t351;
    *(uint8_t*)0x7fff001fed6b = t352;
    *(uint8_t*)0x7fff001fed6a = t353;
    *(uint8_t*)0x7fff001fed69 = t354;
    *(uint64_t*)0x7fff001fed68 = v5160;

    // 0x1809d53d0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t355;
    *(uint8_t*)0x7fff001fed56 = t356;
    *(uint8_t*)0x7fff001fed55 = t357;
    *(uint8_t*)0x7fff001fed54 = t358;
    *(uint8_t*)0x7fff001fed53 = t359;
    *(uint8_t*)0x7fff001fed52 = t360;
    *(uint8_t*)0x7fff001fed51 = t361;
    *(uint64_t*)0x7fff001fed50 = v5175;

    // 0x1809d53e5: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5190;

    // 0x1809d53fe: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5207;

    // 0x1809d540c: mov dword ptr [rbp - 0x34], r11d
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1809d5447: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5275;

    // 0x1809d5460: mov byte ptr [r11 + rcx], r13b
    *(uint8_t*)0x93e = 0x0;

    // 0x1809d547b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3dfe6a5ff2047bdc;

    // 0x1809d5485: mov dword ptr [rbp - 0x28], r8d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1809d54c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7102b5948105be53;

    // 0x1809d554f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5570;

    // 0x1809d5556: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5592;

    // 0x1809d5672: mov qword ptr [rcx], r12
    *(uint64_t*)0x7fff001fee40 = v5592;

    // 0x1809d5675: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t362;
    *(uint8_t*)0x7fff001fee7e = t363;
    *(uint8_t*)0x7fff001fee7d = t364;
    *(uint8_t*)0x7fff001fee7c = t365;
    *(uint8_t*)0x7fff001fee7b = t366;
    *(uint8_t*)0x7fff001fee7a = t367;
    *(uint8_t*)0x7fff001fee79 = t368;
    *(uint64_t*)0x7fff001fee78 = v5877;

    // 0x1809d5679: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t369;
    *(uint8_t*)0x7fff001feebe = t370;
    *(uint8_t*)0x7fff001feebd = t371;
    *(uint8_t*)0x7fff001feebc = t372;
    *(uint8_t*)0x7fff001feebb = t373;
    *(uint8_t*)0x7fff001feeba = t374;
    *(uint8_t*)0x7fff001feeb9 = t375;
    *(uint64_t*)0x7fff001feeb8 = v5885;

    // 0x1809d567d: mov qword ptr [rcx + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t376;
    *(uint8_t*)0x7fff001feec6 = t377;
    *(uint8_t*)0x7fff001feec5 = t378;
    *(uint8_t*)0x7fff001feec4 = t379;
    *(uint8_t*)0x7fff001feec3 = t380;
    *(uint8_t*)0x7fff001feec2 = t381;
    *(uint8_t*)0x7fff001feec1 = t382;
    *(uint64_t*)0x7fff001feec0 = v5893;

    // 0x1809d569a: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
    *(uint64_t*)0x7fff001fef60 = v6017;

    // 0x1809d5735: mov r9d, esi
    *(bytes<0>*)<sym> = t390;

    // 0x1809d5738: sub r9d, r8d
    *(bytes<0>*)<sym> = t391;

    // 0x1809d573f: lea ebx, [r8 + r9]
    *(bytes<0>*)<sym> = t392;

    // 0x1809d5746: sub r8d, r9d
    *(bytes<0>*)<sym> = t393;

    // 0x1809d5749: add r8d, 0x37829011
    *(bytes<0>*)<sym> = t394;

    // 0x1809d5754: add r8d, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x1809d5757: mov dword ptr [rcx + 0x198], r8d
    *(uint8_t*)0x7fff001fefdb = t396;
    *(uint8_t*)0x7fff001fefda = t397;
    *(uint8_t*)0x7fff001fefd9 = t398;
    *(uint32_t*)0x7fff001fefd8 = v6266;

    // 0x1809d577f: sub esi, edi
    *(bytes<0>*)<sym> = t399;

    // 0x1809d5784: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t400;

    // 0x1809d5789: sub edi, esi
    *(bytes<0>*)<sym> = t401;

    // 0x1809d578b: add edi, 0x7b1d0e85
    *(bytes<0>*)<sym> = t402;

    // 0x1809d5795: add edi, eax
    *(bytes<0>*)<sym> = t403;

    // 0x1809d5797: mov dword ptr [rcx + 0x19c], edi
    *(uint8_t*)0x7fff001fefdf = t404;
    *(uint8_t*)0x7fff001fefde = t405;
    *(uint8_t*)0x7fff001fefdd = t406;
    *(uint8_t*)0x7fff001fefdc = t407;
    *(uint32_t*)0x7fff001fefdc = v6391;

    // 0x1809d5824: mov qword ptr [rcx + 0x1ac], rax
    *(uint64_t*)0x7fff001fefec = v6578;

    // 0x1816a0040: push rbp
    *(uint8_t*)0x7fff001fee37 = t408;
    *(uint8_t*)0x7fff001fee36 = t409;
    *(uint8_t*)0x7fff001fee35 = t410;
    *(uint8_t*)0x7fff001fee34 = t411;
    *(uint8_t*)0x7fff001fee33 = t412;
    *(uint8_t*)0x7fff001fee32 = t413;
    *(uint8_t*)0x7fff001fee31 = t414;
    *(uint64_t*)0x7fff001fee30 = v6819;

    // 0x1816a004f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x7f;
    *(uint8_t*)0x7fff001fed86 = 0xfd;
    *(uint8_t*)0x7fff001fed85 = 0xc3;
    *(uint8_t*)0x7fff001fed84 = 0xc5;
    *(uint8_t*)0x7fff001fed83 = 0x1;
    *(uint8_t*)0x7fff001fed82 = 0xe4;
    *(uint8_t*)0x7fff001fed81 = 0x85;
    *(uint64_t*)0x7fff001fed80 = v6846;

    // 0x1816a005b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t415;
    *(uint8_t*)0x7fff001fede6 = t416;
    *(uint8_t*)0x7fff001fede5 = t417;
    *(uint8_t*)0x7fff001fede4 = t418;
    *(uint8_t*)0x7fff001fede3 = t419;
    *(uint8_t*)0x7fff001fede2 = t420;
    *(uint8_t*)0x7fff001fede1 = t421;
    *(uint64_t*)0x7fff001fede0 = v6859;

    // 0x1816a0064: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v6872;

    // 0x1816a0073: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t422;
    *(uint8_t*)0x7fff001fed8e = t423;
    *(uint8_t*)0x7fff001fed8d = t424;
    *(uint8_t*)0x7fff001fed8c = t425;
    *(uint8_t*)0x7fff001fed8b = t426;
    *(uint8_t*)0x7fff001fed8a = t427;
    *(uint8_t*)0x7fff001fed89 = t428;
    *(uint64_t*)0x7fff001fed88 = v6885;

    // 0x1816a008c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb1b66c3d386b6b9;

    // 0x1816a008f: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816a009f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb1b66c3d386b6ba;

    // 0x1816a00f1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t429;
    *(uint8_t*)0x7fff001fedd6 = t430;
    *(uint8_t*)0x7fff001fedd5 = t431;
    *(uint8_t*)0x7fff001fedd4 = t432;
    *(uint8_t*)0x7fff001fedd3 = t433;
    *(uint8_t*)0x7fff001fedd2 = t434;
    *(uint8_t*)0x7fff001fedd1 = t435;
    *(uint64_t*)0x7fff001fedd0 = v6993;

    // 0x1816a0101: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t436;
    *(uint8_t*)0x7fff001fedae = t437;
    *(uint8_t*)0x7fff001fedad = t438;
    *(uint8_t*)0x7fff001fedac = t439;
    *(uint8_t*)0x7fff001fedab = t440;
    *(uint8_t*)0x7fff001fedaa = t441;
    *(uint8_t*)0x7fff001feda9 = t442;
    *(uint64_t*)0x7fff001feda8 = v7010;

    // 0x1816a0110: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7023;

    // 0x1816a011f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t443;
    *(uint8_t*)0x7fff001fed36 = t444;
    *(uint8_t*)0x7fff001fed35 = t445;
    *(uint8_t*)0x7fff001fed34 = t446;
    *(uint8_t*)0x7fff001fed33 = t447;
    *(uint8_t*)0x7fff001fed32 = t448;
    *(uint8_t*)0x7fff001fed31 = t449;
    *(uint64_t*)0x7fff001fed30 = v7036;

    // 0x1816a012e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t450;
    *(uint8_t*)0x7fff001fed96 = t451;
    *(uint8_t*)0x7fff001fed95 = t452;
    *(uint8_t*)0x7fff001fed94 = t453;
    *(uint8_t*)0x7fff001fed93 = t454;
    *(uint8_t*)0x7fff001fed92 = t455;
    *(uint8_t*)0x7fff001fed91 = t456;
    *(uint64_t*)0x7fff001fed90 = v7049;

    // 0x1816a013d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7062;

    // 0x1816a0149: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7075;

    // 0x1816a0158: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t457;
    *(uint8_t*)0x7fff001fed2e = t458;
    *(uint8_t*)0x7fff001fed2d = t459;
    *(uint8_t*)0x7fff001fed2c = t460;
    *(uint8_t*)0x7fff001fed2b = t396;
    *(uint8_t*)0x7fff001fed2a = t397;
    *(uint8_t*)0x7fff001fed29 = t398;
    *(uint64_t*)0x7fff001fed28 = v7088;

    // 0x1816a0167: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = v6492;
    *(uint8_t*)0x7fff001fed1e = v6493;
    *(uint8_t*)0x7fff001fed1d = v6494;
    *(uint8_t*)0x7fff001fed1c = v6495;
    *(uint8_t*)0x7fff001fed1b = v6401;
    *(uint8_t*)0x7fff001fed1a = v6402;
    *(uint8_t*)0x7fff001fed19 = v6403;
    *(uint64_t*)0x7fff001fed18 = v7101;

    // 0x1816a0176: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7114;

    // 0x1816a017a: mov qword ptr [rdx + r9], rsi
    *(uint8_t*)0x937 = 0x0;
    *(uint8_t*)0x936 = 0x0;
    *(uint8_t*)0x935 = 0x0;
    *(uint8_t*)0x934 = 0x0;
    *(uint8_t*)0x933 = 0x0;
    *(uint8_t*)0x932 = 0x0;
    *(uint8_t*)0x931 = 0x0;
    *(uint64_t*)0x930 = v6985;

    // 0x1816a0188: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x39feeb3083cc33f5;

    // 0x1816a018e: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1816a019d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x39feeb3083cc33f6;

    // 0x1816a01a6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7171;

    // 0x1816a01f1: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6933;

    // 0x1816a0225: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7315;

    // 0x1816a023a: mov eax, dword ptr [rax + rdx]
    *(bytes<0>*)<sym> = t461;

    // 0x1816a024a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7347;

    // 0x1816a024e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0xf5;
    *(uint8_t*)0x7fff001fedde = 0xdf;
    *(uint8_t*)0x7fff001feddd = 0xd4;
    *(uint8_t*)0x7fff001feddc = 0xaf;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0xad;
    *(uint8_t*)0x7fff001fedd9 = 0xd9;
    *(uint64_t*)0x7fff001fedd8 = v6898;

    // 0x1816a025f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7378;

    // 0x1816a026a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7399;

    // 0x1816a027b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v7275;

    // 0x1816a028d: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v6809;

    // 0x1816a0322: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7671;

    // 0x1816a0357: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a037f: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a038d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7838;

    // 0x1816a0399: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a04b9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8233;

    // 0x1816a04e5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x67;
    *(uint8_t*)0x7fff001fed5e = 0x7c;
    *(uint8_t*)0x7fff001fed5d = 0x6e;
    *(uint8_t*)0x7fff001fed5c = 0x75;
    *(uint8_t*)0x7fff001fed5b = 0x32;
    *(uint8_t*)0x7fff001fed5a = 0x6b;
    *(uint8_t*)0x7fff001fed59 = 0x90;
    *(uint64_t*)0x7fff001fed58 = v8289;

    // 0x1816a0618: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf5aa8a52f01a1c5c;

    // 0x1816a0625: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8655;

    // 0x1816a063e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6d526b8adea4c0a8;

    // 0x1816a06ae: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8817;

    // 0x1816a06b2: mov dword ptr [rbp - 0x64], r14d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x1816a06d6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x607c31c1915243f4;

    // 0x1816a0719: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8deced0663be2ed8;

    // 0x1816a075b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x178b509e7a47886e;

    // 0x1816a0761: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9034;

    // 0x1816a085d: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9343;

    // 0x1816a088d: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x94;
    *(uint8_t*)0x7fff001fed56 = 0xc2;
    *(uint8_t*)0x7fff001fed55 = 0x28;
    *(uint8_t*)0x7fff001fed54 = 0x25;
    *(uint8_t*)0x7fff001fed53 = 0xc2;
    *(uint8_t*)0x7fff001fed52 = 0xe9;
    *(uint8_t*)0x7fff001fed51 = 0x13;
    *(uint64_t*)0x7fff001fed50 = v9410;

    // 0x1816a0923: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t462;
    *(uint8_t*)0x7fff001fed6e = t463;
    *(uint8_t*)0x7fff001fed6d = t464;
    *(uint8_t*)0x7fff001fed6c = t465;
    *(uint8_t*)0x7fff001fed6b = t466;
    *(uint8_t*)0x7fff001fed6a = t467;
    *(uint8_t*)0x7fff001fed69 = t468;
    *(uint64_t*)0x7fff001fed68 = v9581;

    // 0x1816a098e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t469;
    *(uint8_t*)0x7fff001fed66 = t470;
    *(uint8_t*)0x7fff001fed65 = t471;
    *(uint8_t*)0x7fff001fed64 = t472;
    *(uint8_t*)0x7fff001fed63 = t473;
    *(uint8_t*)0x7fff001fed62 = t474;
    *(uint8_t*)0x7fff001fed61 = t475;
    *(uint64_t*)0x7fff001fed60 = v9701;

    // 0x1816a09af: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t476;
    *(uint8_t*)0x7fff001fed76 = t477;
    *(uint8_t*)0x7fff001fed75 = t478;
    *(uint8_t*)0x7fff001fed74 = t479;
    *(uint8_t*)0x7fff001fed73 = t480;
    *(uint8_t*)0x7fff001fed72 = t481;
    *(uint8_t*)0x7fff001fed71 = t482;
    *(uint64_t*)0x7fff001fed70 = v9741;

    // 0x1816a09d6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9784;

    // 0x1816a0a06: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9845;

    // 0x1816a0b13: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10152;

    // 0x1816a0b26: and ecx, r9d
    *(bytes<0>*)<sym> = t483;

    // 0x1816a0b5b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t484;
    *(uint8_t*)0x7fff001fed7e = t485;
    *(uint8_t*)0x7fff001fed7d = t486;
    *(uint8_t*)0x7fff001fed7c = t487;
    *(uint8_t*)0x7fff001fed7b = t488;
    *(uint8_t*)0x7fff001fed7a = t489;
    *(uint8_t*)0x7fff001fed79 = t490;
    *(uint64_t*)0x7fff001fed78 = v10241;

    // 0x1816a0ba2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t491;
    *(uint8_t*)0x7fff001fedfe = t492;
    *(uint8_t*)0x7fff001fedfd = t493;
    *(uint8_t*)0x7fff001fedfc = t494;
    *(uint8_t*)0x7fff001fedfb = t495;
    *(uint8_t*)0x7fff001fedfa = t496;
    *(uint8_t*)0x7fff001fedf9 = t497;
    *(uint64_t*)0x7fff001fedf8 = v10349;

    // 0x1816a0bc2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t498;
    *(uint8_t*)0x7fff001fede6 = t499;
    *(uint8_t*)0x7fff001fede5 = t500;
    *(uint8_t*)0x7fff001fede4 = t501;
    *(uint8_t*)0x7fff001fede3 = t502;
    *(uint8_t*)0x7fff001fede2 = t503;
    *(uint8_t*)0x7fff001fede1 = t504;
    *(uint64_t*)0x7fff001fede0 = v10382;

    // 0x1816a0bdb: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x98;

    // 0x1816a0c17: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a0c20: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a0c53: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a0c5f: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a0c68: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a0c7c: movzx edx, byte ptr [rdx + rdi]
    *(bytes<0>*)<sym> = t505;

    // 0x1816a0c80: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t506;
    *(uint8_t*)0x7fff001fedee = t507;
    *(uint8_t*)0x7fff001feded = t508;
    *(uint8_t*)0x7fff001fedec = t509;
    *(uint8_t*)0x7fff001fedeb = t510;
    *(uint8_t*)0x7fff001fedea = t511;
    *(uint8_t*)0x7fff001fede9 = t512;
    *(uint64_t*)0x7fff001fede8 = v10657;

    // 0x1816a0c8b: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a0cda: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t513;
    *(uint8_t*)0x7fff001fedd6 = t514;
    *(uint8_t*)0x7fff001fedd5 = t515;
    *(uint8_t*)0x7fff001fedd4 = t516;
    *(uint8_t*)0x7fff001fedd3 = t517;
    *(uint8_t*)0x7fff001fedd2 = t518;
    *(uint8_t*)0x7fff001fedd1 = t519;
    *(uint64_t*)0x7fff001fedd0 = v10803;

    // 0x1816a0d45: mov r9d, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1816a0d48: shr r9d, cl
    *(bytes<0>*)<sym> = t521;

    // 0x1816a0d54: imul ecx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x1816a0d65: and ecx, esi
    *(bytes<0>*)<sym> = t523;

    // 0x1816a0db3: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t524;
    *(uint8_t*)0x7fff001fedc6 = t525;
    *(uint8_t*)0x7fff001fedc5 = t526;
    *(uint8_t*)0x7fff001fedc4 = t527;
    *(uint8_t*)0x7fff001fedc3 = t528;
    *(uint8_t*)0x7fff001fedc2 = t529;
    *(uint8_t*)0x7fff001fedc1 = t530;
    *(uint64_t*)0x7fff001fedc0 = v10787;

    // 0x1816a0f3a: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t531;
    *(uint8_t*)0x7fff001fee46 = t532;
    *(uint8_t*)0x7fff001fee45 = t533;
    *(uint8_t*)0x7fff001fee44 = t534;
    *(uint8_t*)0x7fff001fee43 = t535;
    *(uint8_t*)0x7fff001fee42 = t536;
    *(uint8_t*)0x7fff001fee41 = t537;
    *(uint64_t*)0x7fff001fee40 = v11485;

    // 0x1816a0f41: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t538;
    *(uint8_t*)0x7fff001fee7e = t539;
    *(uint8_t*)0x7fff001fee7d = t540;
    *(uint8_t*)0x7fff001fee7c = t541;
    *(uint8_t*)0x7fff001fee7b = t542;
    *(uint8_t*)0x7fff001fee7a = t543;
    *(uint8_t*)0x7fff001fee79 = t544;
    *(uint64_t*)0x7fff001fee78 = v11498;

    // 0x1816a0f49: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t545;
    *(uint8_t*)0x7fff001feebe = t546;
    *(uint8_t*)0x7fff001feebd = t547;
    *(uint8_t*)0x7fff001feebc = t548;
    *(uint8_t*)0x7fff001feebb = t549;
    *(uint8_t*)0x7fff001feeba = t550;
    *(uint8_t*)0x7fff001feeb9 = t551;
    *(uint64_t*)0x7fff001feeb8 = v11511;

    // 0x1816a0f4d: mov qword ptr [rcx + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t552;
    *(uint8_t*)0x7fff001feec6 = t553;
    *(uint8_t*)0x7fff001feec5 = t554;
    *(uint8_t*)0x7fff001feec4 = t555;
    *(uint8_t*)0x7fff001feec3 = t556;
    *(uint8_t*)0x7fff001feec2 = t557;
    *(uint8_t*)0x7fff001feec1 = t558;
    *(uint64_t*)0x7fff001feec0 = v11012;

    // 0x1816a0f54: mov qword ptr [rcx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11045;

    // 0x1816a0f5b: mov qword ptr [rcx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t559;
    *(uint8_t*)0x7fff001fef0e = t560;
    *(uint8_t*)0x7fff001fef0d = t561;
    *(uint8_t*)0x7fff001fef0c = t562;
    *(uint8_t*)0x7fff001fef0b = t563;
    *(uint8_t*)0x7fff001fef0a = t564;
    *(uint8_t*)0x7fff001fef09 = t565;
    *(uint64_t*)0x7fff001fef08 = v11123;

    // 0x1816a0f62: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t566;
    *(uint8_t*)0x7fff001fef66 = t567;
    *(uint8_t*)0x7fff001fef65 = t568;
    *(uint8_t*)0x7fff001fef64 = t569;
    *(uint8_t*)0x7fff001fef63 = t570;
    *(uint8_t*)0x7fff001fef62 = t571;
    *(uint8_t*)0x7fff001fef61 = t572;
    *(uint64_t*)0x7fff001fef60 = v11219;

    // 0x1816a0f69: mov qword ptr [rcx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t573;
    *(uint8_t*)0x7fff001fefb6 = t574;
    *(uint8_t*)0x7fff001fefb5 = t575;
    *(uint8_t*)0x7fff001fefb4 = t576;
    *(uint8_t*)0x7fff001fefb3 = t577;
    *(uint8_t*)0x7fff001fefb2 = t578;
    *(uint8_t*)0x7fff001fefb1 = t579;
    *(uint64_t*)0x7fff001fefb0 = v11439;

    // 0x1816a0fb2: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t580;
    *(uint8_t*)0x7fff001fefbe = t581;
    *(uint8_t*)0x7fff001fefbd = t582;
    *(uint8_t*)0x7fff001fefbc = t583;
    *(uint8_t*)0x7fff001fefbb = t584;
    *(uint8_t*)0x7fff001fefba = t585;
    *(uint8_t*)0x7fff001fefb9 = t586;
    *(uint64_t*)0x7fff001fefb8 = v11640;

    // 0x1816a1004: mov qword ptr [r12 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v11705;

    // 0x1816a108c: mov ebx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1816a108e: sub ebx, edi
    *(bytes<0>*)<sym> = t588;

    // 0x1816a1093: sub ebx, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x1816a10b1: imul ebx, r14d
    *(bytes<0>*)<sym> = t590;

    // 0x1816a10b5: add ebx, edi
    *(bytes<0>*)<sym> = t591;

    // 0x1816a10b7: mov dword ptr [r12 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t592;
    *(uint8_t*)0x7fff001fefda = t593;
    *(uint8_t*)0x7fff001fefd9 = t594;
    *(uint32_t*)0x7fff001fefd8 = v11934;

    // 0x1816a10ef: sub edx, edi
    *(bytes<0>*)<sym> = t595;

    // 0x1816a10f4: sub edx, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x1816a1107: imul edx, r14d
    *(bytes<0>*)<sym> = t597;

    // 0x1816a110b: add edx, esi
    *(bytes<0>*)<sym> = t598;

    // 0x1816a110d: mov dword ptr [r12 + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t599;
    *(uint8_t*)0x7fff001fefde = t600;
    *(uint8_t*)0x7fff001fefdd = t601;
    *(uint8_t*)0x7fff001fefdc = t602;
    *(uint32_t*)0x7fff001fefdc = v12094;

    // 0x1816a1161: mov dword ptr [r12 + 0x1a0], esi
    *(uint32_t*)0x7fff001fefe0 = 0x803fba88;

    // 0x1816a1192: mov dword ptr [r12 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x1;

    // 0x1816a11a6: mov dword ptr [r12 + 0x1a8], eax
    *(uint32_t*)0x7fff001fefe8 = 0x242b4658;

    // 0x1816a11cb: mov dword ptr [r12 + 0x1ac], ecx
    *(uint32_t*)0x7fff001fefec = 0xe3b7b457;

    // 0x1816a11f3: mov dword ptr [r12 + 0x1b0], eax
    *(uint32_t*)0x7fff001feff0 = 0xd8cae52;

    // 0x1816a11ff: mov dword ptr [r12 + 0x1b4], ecx
    *(uint32_t*)0x7fff001feff4 = 0xa26e6509;

    // 0x180401c09: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x180401c0e;

    // 0x180401c16: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x180401c1b;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t603;
    *(uint8_t*)0x7fff001feff6 = t604;
    *(uint8_t*)0x7fff001feff5 = t605;
    *(uint8_t*)0x7fff001feff4 = t606;
    *(uint8_t*)0x7fff001feff3 = t607;
    *(uint8_t*)0x7fff001feff2 = t608;
    *(uint8_t*)0x7fff001feff1 = t609;
    *(uint64_t*)0x7fff001feff0 = v12678;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t610;
    *(uint8_t*)0x7fff001fefee = t611;
    *(uint8_t*)0x7fff001fefed = t612;
    *(uint8_t*)0x7fff001fefeb = t613;
    *(uint8_t*)0x7fff001fefea = t614;
    *(uint8_t*)0x7fff001fefe9 = t615;
    *(uint64_t*)0x7fff001fefe8 = v12682;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v12692;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v12698;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t623;
    *(uint8_t*)0x7fff001fefd6 = t624;
    *(uint8_t*)0x7fff001fefd5 = t625;
    *(uint8_t*)0x7fff001fefd4 = t626;
    *(uint8_t*)0x7fff001fefd3 = t627;
    *(uint8_t*)0x7fff001fefd2 = t628;
    *(uint8_t*)0x7fff001fefd1 = t629;
    *(uint64_t*)0x7fff001fefd0 = v12656;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t630;
    *(uint8_t*)0x7fff001fefce = t631;
    *(uint8_t*)0x7fff001fefcd = t632;
    *(uint8_t*)0x7fff001fefcc = t633;
    *(uint8_t*)0x7fff001fefcb = t634;
    *(uint8_t*)0x7fff001fefca = t635;
    *(uint8_t*)0x7fff001fefc9 = t636;
    *(uint64_t*)0x7fff001fefc8 = v12690;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xbba979a36a66b953: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t637;
    *(uint8_t*)0xc730f8c4a170987 = t637;

    // 0xbba979a36a66b955: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t638;
    *(uint8_t*)0xc730f8c4a170987 = t638;

    // 0xbba979a36a66b957: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t639;
    *(uint8_t*)0xc730f8c4a170987 = t639;

    // 0xbba979a36a66b959: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t640;
    *(uint8_t*)0xc730f8c4a170987 = t640;

    // 0xbba979a36a66b95b: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t641;
    *(uint8_t*)0xc730f8c4a170987 = t641;

    // 0xbba979a36a66b95d: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t642;
    *(uint8_t*)0xc730f8c4a170987 = t642;

    // 0xbba979a36a66b95f: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t643;
    *(uint8_t*)0xc730f8c4a170987 = t643;

    // 0xbba979a36a66b961: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t644;
    *(uint8_t*)0xc730f8c4a170987 = t644;

    // 0xbba979a36a66b963: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t645;
    *(uint8_t*)0xc730f8c4a170987 = t645;

    // 0xbba979a36a66b965: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t646;
    *(uint8_t*)0xc730f8c4a170987 = t646;

    // 0xbba979a36a66b967: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t647;
    *(uint8_t*)0xc730f8c4a170987 = t647;

    // 0xbba979a36a66b969: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t648;
    *(uint8_t*)0xc730f8c4a170987 = t648;

    // 0xbba979a36a66b96b: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t649;
    *(uint8_t*)0xc730f8c4a170987 = t649;

    // 0xbba979a36a66b96d: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t650;
    *(uint8_t*)0xc730f8c4a170987 = t650;

    // 0xbba979a36a66b96f: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t651;
    *(uint8_t*)0xc730f8c4a170987 = t651;

    // 0xbba979a36a66b971: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t652;
    *(uint8_t*)0xc730f8c4a170987 = t652;

    // 0xbba979a36a66b973: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t653;
    *(uint8_t*)0xc730f8c4a170987 = t653;

    // 0xbba979a36a66b975: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t654;
    *(uint8_t*)0xc730f8c4a170987 = t654;

    // 0xbba979a36a66b977: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t655;
    *(uint8_t*)0xc730f8c4a170987 = t655;

    // 0xbba979a36a66b979: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t656;
    *(uint8_t*)0xc730f8c4a170987 = t656;

    // 0xbba979a36a66b97b: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t657;
    *(uint8_t*)0xc730f8c4a170987 = t657;

    // 0xbba979a36a66b97d: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t658;
    *(uint8_t*)0xc730f8c4a170987 = t658;

    // 0xbba979a36a66b97f: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t659;
    *(uint8_t*)0xc730f8c4a170987 = t659;

    // 0xbba979a36a66b981: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t660;
    *(uint8_t*)0xc730f8c4a170987 = t660;

    // 0xbba979a36a66b983: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t661;
    *(uint8_t*)0xc730f8c4a170987 = t661;

    // 0xbba979a36a66b985: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t662;
    *(uint8_t*)0xc730f8c4a170987 = t662;

    // 0xbba979a36a66b987: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t663;
    *(uint8_t*)0xc730f8c4a170987 = t663;

    // 0xbba979a36a66b989: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t664;
    *(uint8_t*)0xc730f8c4a170987 = t664;

    // 0xbba979a36a66b98b: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t665;
    *(uint8_t*)0xc730f8c4a170987 = t665;

    // 0xbba979a36a66b98d: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t666;
    *(uint8_t*)0xc730f8c4a170987 = t666;

    // 0xbba979a36a66b98f: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t667;
    *(uint8_t*)0xc730f8c4a170987 = t667;

    // 0xbba979a36a66b991: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t668;
    *(uint8_t*)0xc730f8c4a170987 = t668;

    // 0xbba979a36a66b993: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t669;
    *(uint8_t*)0xc730f8c4a170987 = t669;

    // 0xbba979a36a66b995: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t670;
    *(uint8_t*)0xc730f8c4a170987 = t670;

    // 0xbba979a36a66b997: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t671;
    *(uint8_t*)0xc730f8c4a170987 = t671;

    // 0xbba979a36a66b999: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t672;
    *(uint8_t*)0xc730f8c4a170987 = t672;

    // 0xbba979a36a66b99b: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t673;
    *(uint8_t*)0xc730f8c4a170987 = t673;

    // 0xbba979a36a66b99d: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t674;
    *(uint8_t*)0xc730f8c4a170987 = t674;

    // 0xbba979a36a66b99f: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t675;
    *(uint8_t*)0xc730f8c4a170987 = t675;

    // 0xbba979a36a66b9a1: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t676;
    *(uint8_t*)0xc730f8c4a170987 = t676;

    // 0xbba979a36a66b9a3: add byte ptr [rax], al
    *(uint8_t*)0xc730f8c4a170987 = t677;
    *(uint8_t*)0xc730f8c4a170987 = t677;
```
