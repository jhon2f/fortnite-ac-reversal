# Devirtualized pseudocode — chain bdll_1803db2d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803db2d9` |
| seed | `0x57b7e2a83e0ff5d3` |
| insns_emulated | `4000` |
| expected_insns | `1156` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1806700b6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3619 |
| raw mem_writes | 3295 |
| stmts after lifting | 6914 |
| constant-only writes before fold | 4264 |
| constant-only writes after fold  | 4264 |
| byte-stores coalesced | 336 |
| stmts killed by DCE | 3575 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1
   rdx = 0x0
   r12 = 0x0
   r13 = 0xffaac7c0e18a1c8b
   rsp = 0x7fff001fecd0
   rip = 0x1806700b9
```

## CSE common sub-expressions

```
    t1 = (v2794 - v2798)
    t2 = (v2821 + v2800)
    t3 = (v2847 + v2839)
    t4 = (v3230 - v3195)
    t5 = (v3195 + v2798)
    t6 = (v3805 * v3807)
    t7 = (v3809 - v2798)
    t8 = (v3925 + v3797)
    t9 = (v4003 + v4010)
   t10 = (v4020 + v4012)
   t11 = (v4038 - v4034)
   t12 = (v4077 + v4010)
   t13 = (v4092 + v4084)
   t14 = (v4142 + v3797)
   t15 = (v4316 * v3807)
   t16 = (v4984 + v2800)
   t17 = (v4999 + v4991)
   t18 = (v5071 + v4503)
   t19 = (v5075 - v5027)
   t20 = (v5870 ^ v5866)
   t21 = (v5872 * v5866)
   t22 = (v5883 >> 0x3c)
   t23 = (v5892 >> 0x20)
   t24 = (v5894 >> (zext<64>(extract<7:0>(v5885)) & 0x3f))
   t25 = (v5908 + v5910)
   t26 = (v5935 ^ v5937)
   t27 = (v5939 * v5937)
   t28 = (v5950 >> 0x3c)
   t29 = (v5959 >> 0x20)
   t30 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
   t31 = (v5901 ^ v5879)
   t32 = (v5975 * v5866)
   t33 = (v5968 ^ v5946)
   t34 = (v5986 * v5937)
   t35 = (v5993 ^ v5982)
   t36 = (v6004 ^ v5997)
   t37 = (v6015 ^ v6013)
   t38 = (v6017 * v6013)
   t39 = (v6028 >> 0x3c)
   t40 = (v6037 >> 0x20)
   t41 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
   t42 = (v6046 ^ v6024)
   t43 = (v6053 * v6013)
   t44 = (v6060 ^ v5982)
   t45 = (v6071 ^ v6064)
   t46 = (v6073 | v6006)
   t47 = (v6089 ^ v6087)
   t48 = (v6091 * v6087)
   t49 = (v6102 >> 0x3c)
   t50 = (v6111 >> 0x20)
   t51 = (v6113 >> (zext<64>(extract<7:0>(v6104)) & 0x3f))
   t52 = (v6120 ^ v6098)
   t53 = (v6127 * v6087)
   t54 = (v6134 ^ v5982)
   t55 = (v6145 ^ v6138)
   t56 = (v6147 | v6080)
   t57 = concat(extract<63:8>(v6154), ((v6159 == 0) ? 0x1 : 0x0))
   t58 = concat(extract<63:8>(v6154), 0x0)
   t59 = (v7250 - v7252)
   t60 = (v7276 - v7274)
   t61 = (v7359 - v7357)
   t62 = (v7243 - v7380)
   t63 = concat(extract<63:8>(v7439), 0x0)
   t64 = -(v8037)
   t65 = (v8053 - v8037)
   t66 = (v8055 - v8049)
   t67 = (v8071 + v8049)
   t68 = (v8037 + v8075)
   t69 = -(v8075)
   t70 = -(v8122)
   t71 = (v8289 + v4423)
   t72 = (v8736 * v8734)
   t73 = (v8742 >> 0x20)
   t74 = (v8751 >> 0x3c)
   t75 = (v8744 >> (zext<64>(extract<7:0>(v8753)) & 0x3f))
   t76 = (v9646 - v9644)
   t77 = (v9648 - v9588)
   t78 = (v9664 + v9656)
   t79 = (v9588 + v9644)
   t80 = (v9720 + v9674)
   t81 = (v9833 ^ v9831)
   t82 = (v9835 * v9831)
   t83 = (v9846 >> 0x3c)
   t84 = (v9855 >> 0x20)
   t85 = (v9857 >> (zext<64>(extract<7:0>(v9848)) & 0x3f))
   t86 = (v9864 ^ v9842)
   t87 = (v9893 * v9831)
   t88 = (v9906 ^ v9904)
   t89 = (v9908 * v9904)
   t90 = (v9919 >> 0x3c)
   t91 = (v9928 >> 0x20)
   t92 = (v9930 >> (zext<64>(extract<7:0>(v9921)) & 0x3f))
   t93 = (v9937 ^ v9915)
   t94 = (v9944 * v9904)
   t95 = (v9900 ^ v9951)
   t96 = (v9964 ^ v9962)
   t97 = (v9966 * v9962)
   t98 = (v9977 >> 0x3c)
   t99 = (v9986 >> 0x20)
  t100 = (v9988 >> (zext<64>(extract<7:0>(v9979)) & 0x3f))
  t101 = (v10002 + v9955)
  t102 = (v9995 ^ v9973)
  t103 = (v10012 * v9962)
  t104 = (v10019 ^ v9951)
  t105 = (v10032 ^ v10030)
  t106 = (v10034 * v10030)
  t107 = (v10045 >> 0x3c)
  t108 = (v10054 >> 0x20)
  t109 = (v10056 >> (zext<64>(extract<7:0>(v10047)) & 0x3f))
  t110 = (v10070 ^ v10023)
  t111 = (v10063 ^ v10041)
  t112 = (v10079 * v10030)
  t113 = (v10090 - v9728)
  t114 = (v10100 + v10092)
  t115 = (v10123 + v8616)
  t116 = (v10092 + v8792)
  t117 = (v10086 ^ v9951)
  t118 = (v10172 ^ v10165)
  t119 = (v10174 | v10072)
  t120 = concat(0x0, ((v10193 == 1) ? 0x1 : 0x0))
  t121 = (v10199 ^ v10197)
  t122 = (v10201 * v10197)
  t123 = (v10212 >> 0x3c)
  t124 = (v10221 >> 0x20)
  t125 = (v10223 >> (zext<64>(extract<7:0>(v10214)) & 0x3f))
  t126 = (v10230 ^ v10208)
  t127 = (v10237 * v10197)
  t128 = (v10244 ^ v9951)
  t129 = concat(0x0, ((v10263 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v10269)
  t131 = (v10004 * v10277)
  t132 = (v10416 - v10392)
  t133 = (v10426 + v10392)
  t134 = (v10767 - v10759)
  t135 = (v10779 ^ v10777)
  t136 = (v10781 * v10777)
  t137 = (v10792 >> 0x3c)
  t138 = (v10801 >> 0x20)
  t139 = (v10803 >> (zext<64>(extract<7:0>(v10794)) & 0x3f))
  t140 = (v10817 + v10769)
  t141 = (v10810 ^ v10788)
  t142 = (v10827 * v10777)
  t143 = (v10840 ^ v10838)
  t144 = (v10842 * v10838)
  t145 = (v10853 >> 0x3c)
  t146 = (v10862 >> 0x20)
  t147 = (v10864 >> (zext<64>(extract<7:0>(v10855)) & 0x3f))
  t148 = (v10871 ^ v10849)
  t149 = (v10878 * v10838)
  t150 = (v10834 ^ v10885)
  t151 = (v10898 ^ v10896)
  t152 = (v10900 * v10896)
  t153 = (v10911 >> 0x3c)
  t154 = (v10920 >> 0x20)
  t155 = (v10922 >> (zext<64>(extract<7:0>(v10913)) & 0x3f))
  t156 = (v10936 ^ v10889)
  t157 = (v10929 ^ v10907)
  t158 = (v10945 * v10896)
  t159 = (v10952 ^ v10885)
  t160 = (v10963 ^ v10956)
  t161 = (v10965 | v10938)
  t162 = (v10981 ^ v10979)
  t163 = (v10994 * v10979)
  t164 = (v11005 >> 0x3c)
  t165 = (v11014 >> 0x20)
  t166 = (v11016 >> (zext<64>(extract<7:0>(v11007)) & 0x3f))
  t167 = (v11023 ^ v11001)
  t168 = (v11030 * v10979)
  t169 = (v11037 ^ v10885)
  t170 = (v11048 ^ v11041)
  t171 = (v11050 | v10972)
  t172 = concat(0x0, ((v11073 == 1) ? 0x1 : 0x0))
  t173 = (v11081 ^ v11079)
  t174 = (v11083 * v11079)
  t175 = (v11094 >> 0x3c)
  t176 = (v11103 >> 0x20)
  t177 = (v11105 >> (zext<64>(extract<7:0>(v11096)) & 0x3f))
  t178 = zext<?>(v11119)
  t179 = (v11112 ^ v11090)
  t180 = (v11138 * v11079)
  t181 = (v11145 ^ v10885)
  t182 = (v11057 + v10759)
  t183 = (v11149 - v11156)
  t184 = (v11172 + v11164)
  t185 = (v11174 * v11120)
  t186 = concat(extract<63:8>(v11120), 0x0)
  t187 = (v11156 + v11186)
  t188 = (v11395 - v11358)
  t189 = (v11744 - v11156)
  t190 = (v11746 - v11360)
  t191 = (v11810 + v11762)
  t192 = (v12230 - v11156)
  t193 = (v12232 - v11186)
  t194 = (v12266 + v12258)
  t195 = (v11358 + v12075)
  t196 = (v12300 + v12292)
  t197 = (v12392 | v11120)
  t198 = (v12394 | v10710)
  t199 = (v12357 * v12408)
  t200 = (v12451 - v12444)
  t201 = (v12453 * v12408)
  t202 = (v12465 + v9644)
  t203 = (v12467 + v12444)
  t204 = (v12461 + v12475)
  t205 = (v12101 - v12641)
  t206 = (v12648 * v12408)
  t207 = (v12656 + v12641)
  t208 = (v12704 * v12408)
  t209 = (v12714 + v12722)
  t210 = (v12753 + v10127)
  t211 = (v12795 * v12755)
  t212 = (v12835 - v12444)
  t213 = (v12837 * v12408)
  t214 = (v12845 + v12475)
  t215 = (v12872 - v12870)
  t216 = (v12900 + v12870)
  t217 = (v13010 + v9644)
  t218 = (v13017 - v13027)
  t219 = (v13039 + v13031)
  t220 = (v13407 * v13409)
  t221 = (v13415 * v13409)
  t222 = (v13421 + v13417)
  t223 = (v13417 - v13431)
  t224 = (v13443 + v13435)
  t225 = (v13435 - v13453)
  t226 = (v13465 + v13457)
  t227 = (v13467 * v11120)
  t228 = (v13457 - v13475)
  t229 = (v13487 + v13479)
  t230 = (v13509 + v13501)
  t231 = (v13411 + v13150)
  t232 = (v13523 + v13431)
  t233 = (v13531 + v13453)
  t234 = (v13539 + v13475)
  t235 = (v13571 + v13563)
  t236 = (v13573 + v12325)
  t237 = (v13697 & v13695)
  t238 = (0x8c8 + v13693)
  t239 = (v13717 & v13695)
  t240 = (v13726 >> 0x21)
  t241 = zext<?>(v13754)
  t242 = zext<?>(v13757)
  t243 = (v13654 + v13693)
  t244 = (v13719 - v13766)
  t245 = (v13782 + v13774)
  t246 = (v13758 << 0x21)
  t247 = (v13784 + v13805)
  t248 = (v14182 - v13693)
  t249 = (v14216 + v14184)
  t250 = (0x8b0 + v13693)
  t251 = (v14468 & v14470)
  t252 = zext<?>(v14489)
  t253 = (v14490 << 0x21)
  t254 = (v14538 | v14472)
  t255 = (v14773 - v14545)
  t256 = (v14216 - v14984)
  t257 = (v14986 + v14545)
  t258 = (v14994 + v15022)
  t259 = (v15026 - v14464)
  t260 = (v14175 + v14984)
  t261 = (v15042 + v14464)
  t262 = (v16662 + v16654)
  t263 = (0x920 + v16676)
  t264 = (v16678 & v16433)
  t265 = zext<?>(v16697)
  t266 = (v16698 << 0x21)
  t267 = (v16708 | v16680)
  t268 = (v16722 - v16715)
  t269 = (v16654 - v16676)
  t270 = (v16732 + v16715)
  t271 = (v16740 + v16748)
  t272 = (v16645 + v16676)
  t273 = (v16752 - v16672)
  t274 = (v16760 + v16672)
  t275 = (v17198 + v16949)
  t276 = (v17194 + v17200)
  t277 = (v17771 + v17237)
  t278 = (v17803 + v17795)
  t279 = (v17981 - v17937)
  t280 = -(v18133)
  t281 = (v18123 - v18133)
  t282 = (v18300 + v18133)
  t283 = (v18597 - v18565)
  t284 = (v18565 + v18633)
  t285 = -(v18633)
  t286 = (v18872 - v18865)
  t287 = (v18874 - v18934)
  t288 = (v19013 - v18952)
  t289 = (v18942 - v18952)
  t290 = (v19086 - v18952)
  t291 = (v19076 + v18952)
  t292 = (v19252 * v13858)
  t293 = (v19305 - v19298)
  t294 = -(v19397)
  t295 = (v19387 - v19397)
  t296 = (v19530 + v19397)
  t297 = (v19777 + v19779)
  t298 = (v19779 - v19789)
  t299 = (v19801 + v19793)
  t300 = (v19793 + v17709)
  t301 = (v19833 + v19831)
  t302 = (v19851 + v19843)
  t303 = (v19884 + v17200)
  t304 = (v19999 + v17828)
  t305 = (v20067 ^ v20065)
  t306 = (v20076 - v20063)
  t307 = (v20108 - v20069)
  t308 = (v20179 + v20110)
  t309 = concat(0x0, (((~(v21163) & ~(v21167)) == 1) ? 0x1 : 0x0))
  t310 = (v21184 ^ v20065)
  t311 = (v21186 - v20069)
  t312 = (v21195 - v21148)
  t313 = (v21211 + v21203)
  t314 = (v20069 + v20063)
  t315 = (v21221 + v21148)
  t316 = (v21213 * v21171)
  t317 = (v21229 + v21237)
  t318 = (v21416 ^ v21193)
  t319 = (v21429 - v21420)
  t320 = (v21439 + v21431)
  t321 = (v21449 ^ v21193)
  t322 = (v21458 - v21451)
  t323 = (v21468 + v21460)
  t324 = zext<?>(v21890)
  t325 = concat(extract<63:8>(v21891), (extract<7:0>(v21418) ^ 0x1))
  t326 = concat(extract<63:8>(v21891), ((extract<7:0>(v21418) ^ 0x1) ^ 0x1))
  t327 = concat(extract<63:8>(v21891), 0x0)
  t328 = (v21451 - v21420)
  t329 = (v21918 - v21739)
  t330 = (v21934 + v21926)
  t331 = concat(extract<63:8>(v21891), 0x1)
  t332 = (v21936 + v21964)
  t333 = (v21420 + v20063)
  t334 = (v21976 + v21739)
  t335 = (v21968 * v21992)
  t336 = (v21984 + v21994)
  t337 = (v22036 ^ v21418)
  t338 = (v22024 - v22049)
  t339 = (v22028 - v22049)
  t340 = (v22049 + v22012)
  t341 = (v22064 - v22080)
  t342 = (v22072 + v22080)
  t343 = (v22084 * v21992)
  t344 = (v22092 + v22100)
  t345 = (v22112 ^ v21418)
  t346 = (v22132 - v22114)
  t347 = (v22162 + v22134)
  t348 = concat(0x0, (extract<7:0>(v21418) ^ 0x1))
  t349 = concat(0x0, ((extract<7:0>(v21418) ^ 0x1) ^ 0x1))
  t350 = (v23256 - v23254)
  t351 = (v23258 + v22254)
  t352 = (v23266 - v23274)
  t353 = (v23276 + v23250)
  t354 = (v23292 + v23254)
  t355 = (v23294 + v23274)
  t356 = (v23284 * v23310)
  t357 = (v23302 + v23312)
  t358 = (v23335 ^ v23337)
  t359 = (v23348 - v23339)
  t360 = (v23358 + v23350)
  t361 = (v23372 ^ v23337)
  t362 = (v23346 - v23374)
  t363 = (v23389 + v23381)
  t364 = (v23374 - v23339)
  t365 = (v23399 - v23368)
  t366 = (v23415 + v23407)
  t367 = (v23417 + v23425)
  t368 = (v23339 + v23254)
  t369 = (v23437 + v23368)
  t370 = (v23429 * v23310)
  t371 = (v23445 + v23453)
  t372 = extract<63:56>(v2059)
  t373 = extract<55:48>(v2059)
  t374 = extract<47:40>(v2059)
  t375 = extract<39:32>(v2059)
  t376 = extract<31:24>(v2059)
  t377 = extract<23:16>(v2059)
  t378 = extract<15:8>(v2059)
  t379 = extract<63:56>(v2050)
  t380 = extract<55:48>(v2050)
  t381 = extract<47:40>(v2050)
  t382 = extract<39:32>(v2050)
  t383 = extract<31:24>(v2050)
  t384 = extract<23:16>(v2050)
  t385 = extract<15:8>(v2050)
  t386 = extract<63:56>(v2056)
  t387 = extract<55:48>(v2056)
  t388 = extract<47:40>(v2056)
  t389 = extract<39:32>(v2056)
  t390 = extract<31:24>(v2056)
  t391 = extract<23:16>(v2056)
  t392 = extract<15:8>(v2056)
  t393 = extract<63:56>(v2048)
  t394 = extract<55:48>(v2048)
  t395 = extract<47:40>(v2048)
  t396 = extract<39:32>(v2048)
  t397 = extract<31:24>(v2048)
  t398 = extract<23:16>(v2048)
  t399 = extract<15:8>(v2048)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v2055)
  t408 = extract<55:48>(v2055)
  t409 = extract<47:40>(v2055)
  t410 = extract<39:32>(v2055)
  t411 = extract<31:24>(v2055)
  t412 = extract<23:16>(v2055)
  t413 = extract<15:8>(v2055)
  t414 = extract<63:56>(v2054)
  t415 = extract<55:48>(v2054)
  t416 = extract<47:40>(v2054)
  t417 = extract<39:32>(v2054)
  t418 = extract<31:24>(v2054)
  t419 = extract<23:16>(v2054)
  t420 = extract<15:8>(v2054)
  t421 = extract<63:56>(v2051)
  t422 = extract<55:48>(v2051)
  t423 = extract<47:40>(v2051)
  t424 = extract<39:32>(v2051)
  t425 = extract<31:24>(v2051)
  t426 = extract<23:16>(v2051)
  t427 = extract<15:8>(v2051)
  t428 = extract<63:56>(v2247)
  t429 = extract<55:48>(v2247)
  t430 = extract<47:40>(v2247)
  t431 = extract<39:32>(v2247)
  t432 = extract<31:24>(v2247)
  t433 = extract<23:16>(v2247)
  t434 = extract<15:8>(v2247)
  t435 = extract<63:56>(v2058)
  t436 = extract<55:48>(v2058)
  t437 = extract<47:40>(v2058)
  t438 = extract<39:32>(v2058)
  t439 = extract<31:24>(v2058)
  t440 = extract<23:16>(v2058)
  t441 = extract<15:8>(v2058)
  t442 = extract<63:56>(v2053)
  t443 = extract<55:48>(v2053)
  t444 = extract<47:40>(v2053)
  t445 = extract<39:32>(v2053)
  t446 = extract<31:24>(v2053)
  t447 = extract<23:16>(v2053)
  t448 = extract<15:8>(v2053)
  t449 = extract<63:56>(v2057)
  t450 = extract<55:48>(v2057)
  t451 = extract<47:40>(v2057)
  t452 = extract<39:32>(v2057)
  t453 = extract<31:24>(v2057)
  t454 = extract<23:16>(v2057)
  t455 = extract<15:8>(v2057)
  t456 = extract<63:56>(v2800)
  t457 = extract<55:48>(v2800)
  t458 = extract<47:40>(v2800)
  t459 = extract<39:32>(v2800)
  t460 = extract<31:24>(v2800)
  t461 = extract<23:16>(v2800)
  t462 = extract<15:8>(v2800)
  t463 = extract<63:56>(v3301)
  t464 = extract<55:48>(v3301)
  t465 = extract<47:40>(v3301)
  t466 = extract<39:32>(v3301)
  t467 = extract<31:24>(v3301)
  t468 = extract<23:16>(v3301)
  t469 = extract<15:8>(v3301)
  t470 = extract<63:56>(v3314)
  t471 = extract<55:48>(v3314)
  t472 = extract<47:40>(v3314)
  t473 = extract<39:32>(v3314)
  t474 = extract<31:24>(v3314)
  t475 = extract<23:16>(v3314)
  t476 = extract<15:8>(v3314)
  t477 = extract<63:56>(v3327)
  t478 = extract<55:48>(v3327)
  t479 = extract<47:40>(v3327)
  t480 = extract<39:32>(v3327)
  t481 = extract<31:24>(v3327)
  t482 = extract<23:16>(v3327)
  t483 = extract<15:8>(v3327)
  t484 = extract<63:56>(v3340)
  t485 = extract<55:48>(v3340)
  t486 = extract<47:40>(v3340)
  t487 = extract<39:32>(v3340)
  t488 = extract<31:24>(v3340)
  t489 = extract<23:16>(v3340)
  t490 = extract<15:8>(v3340)
  t491 = extract<63:56>(v3353)
  t492 = extract<55:48>(v3353)
  t493 = extract<47:40>(v3353)
  t494 = extract<39:32>(v3353)
  t495 = extract<31:24>(v3353)
  t496 = extract<23:16>(v3353)
  t497 = extract<15:8>(v3353)
  t498 = extract<63:56>(v3366)
  t499 = extract<55:48>(v3366)
  t500 = extract<47:40>(v3366)
  t501 = extract<39:32>(v3366)
  t502 = extract<31:24>(v3366)
  t503 = extract<23:16>(v3366)
  t504 = extract<15:8>(v3366)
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
  t519 = extract<63:56>(v3809)
  t520 = extract<55:48>(v3809)
  t521 = extract<47:40>(v3809)
  t522 = extract<39:32>(v3809)
  t523 = extract<31:24>(v3809)
  t524 = extract<23:16>(v3809)
  t525 = extract<15:8>(v3809)
  t526 = extract<63:56>(v4423)
  t527 = extract<55:48>(v4423)
  t528 = extract<47:40>(v4423)
  t529 = extract<39:32>(v4423)
  t530 = extract<31:24>(v4423)
  t531 = extract<23:16>(v4423)
  t532 = extract<15:8>(v4423)
  t533 = extract<63:56>(v5912)
  t534 = extract<55:48>(v5912)
  t535 = extract<47:40>(v5912)
  t536 = extract<39:32>(v5912)
  t537 = extract<31:24>(v5912)
  t538 = extract<23:16>(v5912)
  t539 = extract<15:8>(v5912)
  t540 = extract<63:56>(v7266)
  t541 = extract<55:48>(v7266)
  t542 = extract<47:40>(v7266)
  t543 = extract<39:32>(v7266)
  t544 = extract<31:24>(v7266)
  t545 = extract<23:16>(v7266)
  t546 = extract<15:8>(v7266)
  t547 = extract<63:56>(v7439)
  t548 = extract<55:48>(v7439)
  t549 = extract<47:40>(v7439)
  t550 = extract<39:32>(v7439)
  t551 = extract<31:24>(v7439)
  t552 = extract<23:16>(v7439)
  t553 = extract<15:8>(v7439)
  t554 = extract<63:56>(v7400)
  t555 = extract<55:48>(v7400)
  t556 = extract<47:40>(v7400)
  t557 = extract<39:32>(v7400)
  t558 = extract<31:24>(v7400)
  t559 = extract<23:16>(v7400)
  t560 = extract<15:8>(v7400)
  t561 = extract<63:56>(v8103)
  t562 = extract<55:48>(v8103)
  t563 = extract<47:40>(v8103)
  t564 = extract<39:32>(v8103)
  t565 = extract<31:24>(v8103)
  t566 = extract<23:16>(v8103)
  t567 = extract<15:8>(v8103)
  t568 = extract<63:56>(v8138)
  t569 = extract<55:48>(v8138)
  t570 = extract<47:40>(v8138)
  t571 = extract<39:32>(v8138)
  t572 = extract<31:24>(v8138)
  t573 = extract<23:16>(v8138)
  t574 = extract<15:8>(v8138)
  t575 = extract<63:56>(v8620)
  t576 = extract<55:48>(v8620)
  t577 = extract<47:40>(v8620)
  t578 = extract<39:32>(v8620)
  t579 = extract<31:24>(v8620)
  t580 = extract<23:16>(v8620)
  t581 = extract<15:8>(v8620)
  t582 = extract<63:56>(v8636)
  t583 = extract<55:48>(v8636)
  t584 = extract<47:40>(v8636)
  t585 = extract<39:32>(v8636)
  t586 = extract<31:24>(v8636)
  t587 = extract<23:16>(v8636)
  t588 = extract<15:8>(v8636)
  t589 = extract<63:56>(v8594)
  t590 = extract<55:48>(v8594)
  t591 = extract<47:40>(v8594)
  t592 = extract<39:32>(v8594)
  t593 = extract<31:24>(v8594)
  t594 = extract<23:16>(v8594)
  t595 = extract<15:8>(v8594)
  t596 = extract<63:56>(v8650)
  t597 = extract<55:48>(v8650)
  t598 = extract<47:40>(v8650)
  t599 = extract<39:32>(v8650)
  t600 = extract<31:24>(v8650)
  t601 = extract<23:16>(v8650)
  t602 = extract<15:8>(v8650)
  t603 = extract<63:56>(v8628)
  t604 = extract<55:48>(v8628)
  t605 = extract<47:40>(v8628)
  t606 = extract<39:32>(v8628)
  t607 = extract<31:24>(v8628)
  t608 = extract<23:16>(v8628)
  t609 = extract<15:8>(v8628)
  t610 = extract<63:56>(v8789)
  t611 = extract<55:48>(v8789)
  t612 = extract<47:40>(v8789)
  t613 = extract<39:32>(v8789)
  t614 = extract<31:24>(v8789)
  t615 = extract<23:16>(v8789)
  t616 = extract<15:8>(v8789)
  t617 = extract<63:56>(v8600)
  t618 = extract<55:48>(v8600)
  t619 = extract<47:40>(v8600)
  t620 = extract<39:32>(v8600)
  t621 = extract<31:24>(v8600)
  t622 = extract<23:16>(v8600)
  t623 = extract<15:8>(v8600)
  t624 = extract<63:56>(v8783)
  t625 = extract<55:48>(v8783)
  t626 = extract<47:40>(v8783)
  t627 = extract<39:32>(v8783)
  t628 = extract<31:24>(v8783)
  t629 = extract<23:16>(v8783)
  t630 = extract<15:8>(v8783)
  t631 = extract<63:56>(v8753)
  t632 = extract<55:48>(v8753)
  t633 = extract<47:40>(v8753)
  t634 = extract<39:32>(v8753)
  t635 = extract<31:24>(v8753)
  t636 = extract<23:16>(v8753)
  t637 = extract<15:8>(v8753)
  t638 = extract<63:56>(v8738)
  t639 = extract<55:48>(v8738)
  t640 = extract<47:40>(v8738)
  t641 = extract<39:32>(v8738)
  t642 = extract<31:24>(v8738)
  t643 = extract<23:16>(v8738)
  t644 = extract<15:8>(v8738)
  t645 = extract<63:56>(v8616)
  t646 = extract<55:48>(v8616)
  t647 = extract<47:40>(v8616)
  t648 = extract<39:32>(v8616)
  t649 = extract<31:24>(v8616)
  t650 = extract<23:16>(v8616)
  t651 = extract<15:8>(v8616)
  t652 = extract<63:56>(v8795)
  t653 = extract<55:48>(v8795)
  t654 = extract<47:40>(v8795)
  t655 = extract<39:32>(v8795)
  t656 = extract<31:24>(v8795)
  t657 = extract<23:16>(v8795)
  t658 = extract<15:8>(v8795)
  t659 = extract<63:56>(v8622)
  t660 = extract<55:48>(v8622)
  t661 = extract<47:40>(v8622)
  t662 = extract<39:32>(v8622)
  t663 = extract<31:24>(v8622)
  t664 = extract<23:16>(v8622)
  t665 = extract<15:8>(v8622)
  t666 = extract<63:56>(v8987)
  t667 = extract<55:48>(v8987)
  t668 = extract<47:40>(v8987)
  t669 = extract<39:32>(v8987)
  t670 = extract<31:24>(v8987)
  t671 = extract<23:16>(v8987)
  t672 = extract<15:8>(v8987)
  t673 = extract<63:56>(v8792)
  t674 = extract<55:48>(v8792)
  t675 = extract<47:40>(v8792)
  t676 = extract<39:32>(v8792)
  t677 = extract<31:24>(v8792)
  t678 = extract<23:16>(v8792)
  t679 = extract<15:8>(v8792)
  t680 = extract<63:56>(v8640)
  t681 = extract<55:48>(v8640)
  t682 = extract<47:40>(v8640)
  t683 = extract<39:32>(v8640)
  t684 = extract<31:24>(v8640)
  t685 = extract<23:16>(v8640)
  t686 = extract<15:8>(v8640)
  t687 = extract<63:56>(v8786)
  t688 = extract<55:48>(v8786)
  t689 = extract<47:40>(v8786)
  t690 = extract<39:32>(v8786)
  t691 = extract<31:24>(v8786)
  t692 = extract<23:16>(v8786)
  t693 = extract<15:8>(v8786)
  t694 = extract<63:56>(v9644)
  t695 = extract<55:48>(v9644)
  t696 = extract<47:40>(v9644)
  t697 = extract<39:32>(v9644)
  t698 = extract<31:24>(v9644)
  t699 = extract<23:16>(v9644)
  t700 = extract<15:8>(v9644)
  t701 = extract<63:56>(v9741)
  t702 = extract<55:48>(v9741)
  t703 = extract<47:40>(v9741)
  t704 = extract<39:32>(v9741)
  t705 = extract<31:24>(v9741)
  t706 = extract<23:16>(v9741)
  t707 = extract<15:8>(v9741)
  t708 = extract<63:56>(v10102)
  t709 = extract<55:48>(v10102)
  t710 = extract<47:40>(v10102)
  t711 = extract<39:32>(v10102)
  t712 = extract<31:24>(v10102)
  t713 = extract<23:16>(v10102)
  t714 = extract<15:8>(v10102)
  t715 = extract<63:56>(v10127)
  t716 = extract<55:48>(v10127)
  t717 = extract<47:40>(v10127)
  t718 = extract<39:32>(v10127)
  t719 = extract<31:24>(v10127)
  t720 = extract<23:16>(v10127)
  t721 = extract<15:8>(v10127)
  t722 = extract<63:56>(v10146)
  t723 = extract<55:48>(v10146)
  t724 = extract<47:40>(v10146)
  t725 = extract<39:32>(v10146)
  t726 = extract<31:24>(v10146)
  t727 = extract<23:16>(v10146)
  t728 = extract<15:8>(v10146)
  t729 = (v10248 - v10255)
  t730 = (extract<31:0>(v10267) & extract<31:0>(v10195))
  t731 = extract<63:56>(v10270)
  t732 = extract<55:48>(v10270)
  t733 = extract<47:40>(v10270)
  t734 = extract<39:32>(v10270)
  t735 = extract<31:24>(v10269)
  t736 = extract<23:16>(v10269)
  t737 = extract<15:8>(v10269)
  t738 = extract<63:56>(v9811)
  t739 = extract<55:48>(v9811)
  t740 = extract<47:40>(v9811)
  t741 = extract<39:32>(v9811)
  t742 = extract<31:24>(v9811)
  t743 = extract<23:16>(v9811)
  t744 = extract<15:8>(v9811)
  t745 = (extract<31:0>(v11077) & 0x1)
  t746 = extract<63:56>(v11120)
  t747 = extract<55:48>(v11120)
  t748 = extract<47:40>(v11120)
  t749 = extract<39:32>(v11120)
  t750 = extract<31:24>(v11119)
  t751 = extract<23:16>(v11119)
  t752 = extract<15:8>(v11119)
  t753 = extract<63:56>(v11186)
  t754 = extract<55:48>(v11186)
  t755 = extract<47:40>(v11186)
  t756 = extract<39:32>(v11186)
  t757 = extract<31:24>(v11186)
  t758 = extract<23:16>(v11186)
  t759 = extract<15:8>(v11186)
  t760 = extract<63:56>(v11156)
  t761 = extract<55:48>(v11156)
  t762 = extract<47:40>(v11156)
  t763 = extract<39:32>(v11156)
  t764 = extract<31:24>(v11156)
  t765 = extract<23:16>(v11156)
  t766 = extract<15:8>(v11156)
  t767 = extract<63:56>(v12116)
  t768 = extract<55:48>(v12116)
  t769 = extract<47:40>(v12116)
  t770 = extract<39:32>(v12116)
  t771 = extract<31:24>(v12116)
  t772 = extract<23:16>(v12116)
  t773 = extract<15:8>(v12116)
  t774 = extract<63:56>(v12325)
  t775 = extract<55:48>(v12325)
  t776 = extract<47:40>(v12325)
  t777 = extract<39:32>(v12325)
  t778 = extract<31:24>(v12325)
  t779 = extract<23:16>(v12325)
  t780 = extract<15:8>(v12325)
  t781 = extract<63:56>(v12419)
  t782 = extract<55:48>(v12419)
  t783 = extract<47:40>(v12419)
  t784 = extract<39:32>(v12419)
  t785 = extract<31:24>(v12419)
  t786 = extract<23:16>(v12419)
  t787 = extract<15:8>(v12419)
  t788 = extract<63:56>(v12483)
  t789 = extract<55:48>(v12483)
  t790 = extract<47:40>(v12483)
  t791 = extract<39:32>(v12483)
  t792 = extract<31:24>(v12483)
  t793 = extract<23:16>(v12483)
  t794 = extract<15:8>(v12483)
  t795 = extract<63:56>(v12660)
  t796 = extract<55:48>(v12660)
  t797 = extract<47:40>(v12660)
  t798 = extract<39:32>(v12660)
  t799 = extract<31:24>(v12660)
  t800 = extract<23:16>(v12660)
  t801 = extract<15:8>(v12660)
  t802 = extract<63:56>(v12726)
  t803 = extract<55:48>(v12726)
  t804 = extract<47:40>(v12726)
  t805 = extract<39:32>(v12726)
  t806 = extract<31:24>(v12726)
  t807 = extract<23:16>(v12726)
  t808 = extract<15:8>(v12726)
  t809 = extract<63:56>(v12816)
  t810 = extract<55:48>(v12816)
  t811 = extract<47:40>(v12816)
  t812 = extract<39:32>(v12816)
  t813 = extract<31:24>(v12816)
  t814 = extract<23:16>(v12816)
  t815 = extract<15:8>(v12816)
  t816 = extract<63:56>(v12849)
  t817 = extract<55:48>(v12849)
  t818 = extract<47:40>(v12849)
  t819 = extract<39:32>(v12849)
  t820 = extract<31:24>(v12849)
  t821 = extract<23:16>(v12849)
  t822 = extract<15:8>(v12849)
  t823 = extract<63:56>(v12904)
  t824 = extract<55:48>(v12904)
  t825 = extract<47:40>(v12904)
  t826 = extract<39:32>(v12904)
  t827 = extract<31:24>(v12904)
  t828 = extract<23:16>(v12904)
  t829 = extract<15:8>(v12904)
  t830 = extract<63:56>(v13597)
  t831 = extract<55:48>(v13597)
  t832 = extract<47:40>(v13597)
  t833 = extract<39:32>(v13597)
  t834 = extract<31:24>(v13597)
  t835 = extract<23:16>(v13597)
  t836 = extract<15:8>(v13597)
  t837 = extract<63:56>(v13624)
  t838 = extract<55:48>(v13624)
  t839 = extract<47:40>(v13624)
  t840 = extract<39:32>(v13624)
  t841 = extract<31:24>(v13624)
  t842 = extract<23:16>(v13624)
  t843 = extract<15:8>(v13624)
  t844 = extract<63:56>(v13637)
  t845 = extract<55:48>(v13637)
  t846 = extract<47:40>(v13637)
  t847 = extract<39:32>(v13637)
  t848 = extract<31:24>(v13637)
  t849 = extract<23:16>(v13637)
  t850 = extract<15:8>(v13637)
  t851 = extract<63:56>(v13699)
  t852 = extract<55:48>(v13699)
  t853 = extract<47:40>(v13699)
  t854 = extract<39:32>(v13699)
  t855 = extract<31:24>(v13699)
  t856 = extract<23:16>(v13699)
  t857 = extract<15:8>(v13699)
  t858 = extract<63:56>(v13728)
  t859 = extract<55:48>(v13728)
  t860 = extract<47:40>(v13728)
  t861 = extract<39:32>(v13728)
  t862 = extract<31:24>(v13728)
  t863 = extract<23:16>(v13728)
  t864 = extract<15:8>(v13728)
  t865 = (v13719 - v13699)
  t866 = extract<31:0>(v13728)
  t867 = (v13754 + zext<?>(v13748))
  t868 = extract<63:56>(v13820)
  t869 = extract<55:48>(v13820)
  t870 = extract<47:40>(v13820)
  t871 = extract<39:32>(v13820)
  t872 = extract<31:24>(v13820)
  t873 = extract<23:16>(v13820)
  t874 = extract<15:8>(v13820)
  t875 = extract<63:56>(v13845)
  t876 = extract<55:48>(v13845)
  t877 = extract<47:40>(v13845)
  t878 = extract<39:32>(v13845)
  t879 = extract<31:24>(v13845)
  t880 = extract<23:16>(v13845)
  t881 = extract<15:8>(v13845)
  t882 = extract<63:56>(v13858)
  t883 = extract<55:48>(v13858)
  t884 = extract<47:40>(v13858)
  t885 = extract<39:32>(v13858)
  t886 = extract<31:24>(v13858)
  t887 = extract<23:16>(v13858)
  t888 = extract<15:8>(v13858)
  t889 = extract<63:56>(v13871)
  t890 = extract<55:48>(v13871)
  t891 = extract<47:40>(v13871)
  t892 = extract<39:32>(v13871)
  t893 = extract<31:24>(v13871)
  t894 = extract<23:16>(v13871)
  t895 = extract<15:8>(v13871)
  t896 = extract<63:56>(v13693)
  t897 = extract<55:48>(v13693)
  t898 = extract<47:40>(v13693)
  t899 = extract<39:32>(v13693)
  t900 = extract<31:24>(v13693)
  t901 = extract<23:16>(v13693)
  t902 = extract<15:8>(v13693)
  t903 = extract<63:56>(v14184)
  t904 = extract<55:48>(v14184)
  t905 = extract<47:40>(v14184)
  t906 = extract<39:32>(v14184)
  t907 = extract<31:24>(v14184)
  t908 = extract<23:16>(v14184)
  t909 = extract<15:8>(v14184)
  t910 = (v14472 - v13699)
  t911 = (extract<31:0>(v14487) + zext<?>(v14481))
  t912 = (v16680 - v13699)
  t913 = (extract<31:0>(v16695) + zext<?>(v16689))
  t914 = extract<63:56>(v17200)
  t915 = extract<55:48>(v17200)
  t916 = extract<47:40>(v17200)
  t917 = extract<39:32>(v17200)
  t918 = extract<31:24>(v17200)
  t919 = extract<23:16>(v17200)
  t920 = extract<15:8>(v17200)
  t921 = extract<63:56>(v17828)
  t922 = extract<55:48>(v17828)
  t923 = extract<47:40>(v17828)
  t924 = extract<39:32>(v17828)
  t925 = extract<31:24>(v17828)
  t926 = extract<23:16>(v17828)
  t927 = extract<15:8>(v17828)
  t928 = extract<63:56>(v18510)
  t929 = extract<55:48>(v18510)
  t930 = extract<47:40>(v18510)
  t931 = extract<39:32>(v18510)
  t932 = extract<31:24>(v18510)
  t933 = extract<23:16>(v18510)
  t934 = extract<15:8>(v18510)
  t935 = extract<63:56>(v18378)
  t936 = extract<55:48>(v18378)
  t937 = extract<47:40>(v18378)
  t938 = extract<39:32>(v18378)
  t939 = extract<31:24>(v18378)
  t940 = extract<23:16>(v18378)
  t941 = extract<15:8>(v18378)
  t942 = extract<63:56>(v18790)
  t943 = extract<55:48>(v18790)
  t944 = extract<47:40>(v18790)
  t945 = extract<39:32>(v18790)
  t946 = extract<31:24>(v18790)
  t947 = extract<23:16>(v18790)
  t948 = extract<15:8>(v18790)
  t949 = extract<63:56>(v19161)
  t950 = extract<55:48>(v19161)
  t951 = extract<47:40>(v19161)
  t952 = extract<39:32>(v19161)
  t953 = extract<31:24>(v19161)
  t954 = extract<23:16>(v19161)
  t955 = extract<15:8>(v19161)
  t956 = extract<63:56>(v19260)
  t957 = extract<55:48>(v19260)
  t958 = extract<47:40>(v19260)
  t959 = extract<39:32>(v19260)
  t960 = extract<31:24>(v19260)
  t961 = extract<23:16>(v19260)
  t962 = extract<15:8>(v19260)
  t963 = extract<63:56>(v19562)
  t964 = extract<55:48>(v19562)
  t965 = extract<47:40>(v19562)
  t966 = extract<39:32>(v19562)
  t967 = extract<31:24>(v19562)
  t968 = extract<23:16>(v19562)
  t969 = extract<15:8>(v19562)
  t970 = extract<63:56>(v19865)
  t971 = extract<55:48>(v19865)
  t972 = extract<47:40>(v19865)
  t973 = extract<39:32>(v19865)
  t974 = extract<31:24>(v19865)
  t975 = extract<23:16>(v19865)
  t976 = extract<15:8>(v19865)
  t977 = extract<63:56>(v19886)
  t978 = extract<55:48>(v19886)
  t979 = extract<47:40>(v19886)
  t980 = extract<39:32>(v19886)
  t981 = extract<31:24>(v19886)
  t982 = extract<23:16>(v19886)
  t983 = extract<15:8>(v19886)
  t984 = extract<63:56>(v20023)
  t985 = extract<55:48>(v20023)
  t986 = extract<47:40>(v20023)
  t987 = extract<39:32>(v20023)
  t988 = extract<31:24>(v20023)
  t989 = extract<23:16>(v20023)
  t990 = extract<15:8>(v20023)
  t991 = extract<63:56>(v20078)
  t992 = extract<55:48>(v20078)
  t993 = extract<47:40>(v20078)
  t994 = extract<39:32>(v20078)
  t995 = extract<31:24>(v20078)
  t996 = extract<23:16>(v20078)
  t997 = extract<15:8>(v20078)
  t998 = extract<63:56>(v20063)
  t999 = extract<55:48>(v20063)
  t1000 = extract<47:40>(v20063)
  t1001 = extract<39:32>(v20063)
  t1002 = extract<31:24>(v20063)
  t1003 = extract<23:16>(v20063)
  t1004 = extract<15:8>(v20063)
  t1005 = (v20065 - v21152)
  t1006 = extract<63:56>(v21308)
  t1007 = extract<55:48>(v21308)
  t1008 = extract<47:40>(v21308)
  t1009 = extract<39:32>(v21308)
  t1010 = extract<31:24>(v21308)
  t1011 = extract<23:16>(v21308)
  t1012 = extract<15:8>(v21308)
  t1013 = extract<63:56>(v21321)
  t1014 = extract<55:48>(v21321)
  t1015 = extract<47:40>(v21321)
  t1016 = extract<39:32>(v21321)
  t1017 = extract<31:24>(v21321)
  t1018 = extract<23:16>(v21321)
  t1019 = extract<15:8>(v21321)
  t1020 = extract<63:56>(v21334)
  t1021 = extract<55:48>(v21334)
  t1022 = extract<47:40>(v21334)
  t1023 = extract<39:32>(v21334)
  t1024 = extract<31:24>(v21334)
  t1025 = extract<23:16>(v21334)
  t1026 = extract<15:8>(v21334)
  t1027 = extract<63:56>(v21347)
  t1028 = extract<55:48>(v21347)
  t1029 = extract<47:40>(v21347)
  t1030 = extract<39:32>(v21347)
  t1031 = extract<31:24>(v21347)
  t1032 = extract<23:16>(v21347)
  t1033 = extract<15:8>(v21347)
  t1034 = extract<63:56>(v21360)
  t1035 = extract<55:48>(v21360)
  t1036 = extract<47:40>(v21360)
  t1037 = extract<39:32>(v21360)
  t1038 = extract<31:24>(v21360)
  t1039 = extract<23:16>(v21360)
  t1040 = extract<15:8>(v21360)
  t1041 = extract<63:56>(v21386)
  t1042 = extract<55:48>(v21386)
  t1043 = extract<47:40>(v21386)
  t1044 = extract<39:32>(v21386)
  t1045 = extract<31:24>(v21386)
  t1046 = extract<23:16>(v21386)
  t1047 = extract<15:8>(v21386)
  t1048 = extract<31:0>(v21418)
  t1049 = extract<63:56>(v21418)
  t1050 = extract<55:48>(v21418)
  t1051 = extract<47:40>(v21418)
  t1052 = extract<39:32>(v21418)
  t1053 = extract<31:24>(v21418)
  t1054 = extract<23:16>(v21418)
  t1055 = extract<15:8>(v21418)
  t1056 = extract<63:56>(v22114)
  t1057 = extract<55:48>(v22114)
  t1058 = extract<47:40>(v22114)
  t1059 = extract<39:32>(v22114)
  t1060 = extract<31:24>(v22114)
  t1061 = extract<23:16>(v22114)
  t1062 = extract<15:8>(v22114)
  t1063 = extract<63:56>(v22134)
  t1064 = extract<55:48>(v22134)
  t1065 = extract<47:40>(v22134)
  t1066 = extract<39:32>(v22134)
  t1067 = extract<31:24>(v22134)
  t1068 = extract<23:16>(v22134)
  t1069 = extract<15:8>(v22134)
  t1070 = extract<63:56>(v22172)
  t1071 = extract<55:48>(v22172)
  t1072 = extract<47:40>(v22172)
  t1073 = extract<39:32>(v22172)
  t1074 = extract<31:24>(v22172)
  t1075 = extract<23:16>(v22172)
  t1076 = extract<15:8>(v22172)
  t1077 = extract<63:56>(v23316)
  t1078 = extract<55:48>(v23316)
  t1079 = extract<47:40>(v23316)
  t1080 = extract<39:32>(v23316)
  t1081 = extract<31:24>(v23316)
  t1082 = extract<23:16>(v23316)
  t1083 = extract<15:8>(v23316)
  t1084 = extract<63:56>(v23457)
  t1085 = extract<55:48>(v23457)
  t1086 = extract<47:40>(v23457)
  t1087 = extract<39:32>(v23457)
  t1088 = extract<31:24>(v23457)
  t1089 = extract<23:16>(v23457)
  t1090 = extract<15:8>(v23457)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181093d60: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180608131: mov rbp, rsp
    rbp = v2770;

    // 0x18060813b: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180608143: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x18060814b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18060815a: sub rsi, r14
    rsi = t1;

    // 0x180608172: add rax, rsi
    rax = t2;

    // 0x18060817f: add rdi, rax
    rdi = t3;

    // 0x180608197: mov r10, rdx
    r10 = v2857;

    // 0x18060819a: mov rsi, rdx
    rsi = v2857;

    // 0x18060819d: xor r10, r8
    r10 = v2870;

    // 0x1806081a4: mov rcx, r10
    rcx = v2883;

    // 0x1806081ab: mov rdx, r10
    rdx = v2883;

    // 0x1806081bf: mov rbx, rsi
    rbx = v2874;

    // 0x1806081c2: xor rbx, r11
    rbx = v2912;

    // 0x1806081c9: mov rcx, rbx
    rcx = v2923;

    // 0x1806081d0: mov r13, rbx
    r13 = v2923;

    // 0x18060820a: mov r8, rsi
    r8 = v2874;

    // 0x18060820d: xor r8, rdx
    r8 = v3001;

    // 0x180608214: mov rcx, r8
    rcx = v3023;

    // 0x18060821b: mov r10, r8
    r10 = v3023;

    // 0x180608243: or rcx, rax
    rcx = v2983;

    // 0x180608254: mov r10, rsi
    r10 = v2874;

    // 0x180608257: xor r10, rdx
    r10 = v3106;

    // 0x18060825e: mov rcx, r10
    rcx = v3117;

    // 0x180608265: mov r11, r10
    r11 = v3117;

    // 0x180608295: imul rdi, rax
    rdi = v2849;

    // 0x1806082b3: mov rcx, r15
    rcx = v3218;

    // 0x1806082b9: mov r8, rcx
    r8 = v3222;

    // 0x1806082bc: sub r8, rdi
    r8 = t4;

    // 0x1806082bf: add rdi, r14
    rdi = t5;

    // 0x1806082d0: imul r10, rax
    r10 = v3252;

    // 0x1806082e4: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x1806082ef: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1806082fb: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180608304: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180608310: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18060831c: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x18060832b: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180608337: mov r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x180608346: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x18060836a: mov rdi, r10
    rdi = v3405;

    // 0x180608370: mov rbx, r10
    rbx = v3405;

    // 0x18060837d: add r10, r8
    r10 = v3438;

    // 0x180608394: add r10, r8
    r10 = v3480;

    // 0x180608397: imul r10, rax
    r10 = v3488;

    // 0x1806083c9: mov r9, r15
    r9 = v3218;

    // 0x1806083e2: mov r10, rsi
    r10 = v3575;

    // 0x1806083e5: xor r10, rdx
    r10 = v3577;

    // 0x1806083ec: mov rcx, r10
    rcx = v3588;

    // 0x1806083f3: mov r8, r10
    r8 = v3588;

    // 0x18060840a: mov r11, rsi
    r11 = v3575;

    // 0x18060840d: xor r11, r10
    r11 = v3624;

    // 0x180608414: mov rcx, r11
    rcx = v3635;

    // 0x18060841b: mov rax, r11
    rax = v3635;

    // 0x18060843d: mov r11, rsi
    r11 = v3575;

    // 0x180608447: xor r11, r10
    r11 = v3686;

    // 0x18060844e: mov rcx, r11
    rcx = v3708;

    // 0x180608455: mov r15, r11
    r15 = v3708;

    // 0x18060845c: shr r15, cl
    r15 = v3723;

    // 0x180608491: mov r11, r14
    r11 = v2798;

    // 0x1806084a1: mov r9, qword ptr [rbp - 0x48]
    r9 = v3340;

    // 0x1806084a5: imul r8, r9
    r8 = t6;

    // 0x1806084b0: sub r8, r14
    r8 = t7;

    // 0x1806084b6: or r12, rcx
    r12 = v3739;

    // 0x1806084c7: xor rsi, r15
    rsi = v3848;

    // 0x1806084ce: mov rcx, rsi
    rcx = v3857;

    // 0x1806084d5: mov r12, rsi
    r12 = v3857;

    // 0x180608501: imul r8, rax
    r8 = v3824;

    // 0x180608505: mov rdx, rax
    rdx = v3918;

    // 0x180608508: add r8, r11
    r8 = t8;

    // 0x18060850b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3216;

    // 0x180608513: mov rax, qword ptr [rbp - 0x88]
    rax = v3405;

    // 0x18060853d: add rcx, rax
    rcx = v3983;

    // 0x18060854a: mov r12, qword ptr [rbp - 0x18]
    r12 = v2796;

    // 0x180608551: mov r15, qword ptr [rbp - 0x10]
    r15 = v2800;

    // 0x180608555: add rax, r15
    rax = t9;

    // 0x180608562: add rdi, rax
    rdi = t10;

    // 0x180608571: imul rcx, qword ptr [rbp - 0x80]
    rcx = v3991;

    // 0x180608576: imul rdi, rdx
    rdi = v4022;

    // 0x18060857e: sub rdi, rcx
    rdi = t11;

    // 0x180608599: add rax, r15
    rax = t12;

    // 0x1806085a6: add r12, rax
    r12 = t13;

    // 0x1806085b3: mov r15, r10
    r15 = v4032;

    // 0x1806085b6: xor r15, rax
    r15 = v4102;

    // 0x1806085bd: mov rcx, r15
    rcx = v4113;

    // 0x1806085c4: mov r8, r15
    r8 = v4113;

    // 0x1806085ce: imul r12, rdx
    r12 = v4094;

    // 0x1806085d2: add r12, r11
    r12 = t14;

    // 0x1806085d5: mov rdx, r12
    rdx = v4146;

    // 0x1806085e9: mov r15, r10
    r15 = v4032;

    // 0x1806085ec: xor r15, rax
    r15 = v4167;

    // 0x1806085f3: mov rcx, r15
    rcx = v4178;

    // 0x1806085fa: mov r11, r15
    r11 = v4178;

    // 0x180608618: mov r15, r10
    r15 = v4032;

    // 0x18060861b: xor r15, rax
    r15 = v4225;

    // 0x180608622: mov rcx, r15
    rcx = v4236;

    // 0x180608629: mov r12, r15
    r12 = v4236;

    // 0x180608669: imul r11, r9
    r11 = t15;

    // 0x18060866d: add r11, rdi
    r11 = v4318;

    // 0x180608673: or rax, rcx
    rax = v4267;

    // 0x180608684: xor r10, rax
    r10 = v4346;

    // 0x18060868b: mov rcx, r10
    rcx = v4355;

    // 0x180608692: mov r12, r10
    r12 = v4355;

    // 0x1806086be: imul rax, r11
    rax = v4322;

    // 0x1806086ce: mov r15, qword ptr [rbp - 0x88]
    r15 = v3405;

    // 0x1806086d5: lea rcx, [r15 + rax]
    rcx = v4438;

    // 0x1806086f0: or rbx, rcx
    rbx = v4446;

    // 0x1806086fa: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3166;

    // 0x1806086fe: or rcx, qword ptr [rbp - 0x30]
    rcx = v2983;

    // 0x180608707: or rcx, qword ptr [rbp - 0x38]
    rcx = v3072;

    // 0x18060870e: mov r9, rax
    r9 = v4525;

    // 0x18060871f: mov r8, rdi
    r8 = v4073;

    // 0x180608722: xor r8, rax
    r8 = v4540;

    // 0x180608729: mov rcx, r8
    rcx = v4551;

    // 0x180608730: mov rdx, r8
    rdx = v4551;

    // 0x18060874b: mov r8, rdi
    r8 = v4073;

    // 0x18060874e: xor r8, rax
    r8 = v4591;

    // 0x180608755: mov rcx, r8
    rcx = v4602;

    // 0x18060875c: mov r10, r8
    r10 = v4602;

    // 0x180608787: mov r11, rdi
    r11 = v4073;

    // 0x18060878a: xor r11, rax
    r11 = v4658;

    // 0x180608791: mov rcx, r11
    rcx = v4669;

    // 0x180608798: mov r10, r11
    r10 = v4669;

    // 0x1806087b6: mov r11, rdi
    r11 = v4073;

    // 0x1806087b9: xor r11, rax
    r11 = v4716;

    // 0x1806087c0: mov rcx, r11
    rcx = v4727;

    // 0x1806087c7: mov rbx, r11
    rbx = v4727;

    // 0x1806087fe: mov rax, rdi
    rax = v4073;

    // 0x18060880c: sub rdx, rdi
    rdx = v4825;

    // 0x180608812: mov r8, rdi
    r8 = v4073;

    // 0x18060884c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2796;

    // 0x18060886e: add rax, qword ptr [rbp - 0x10]
    rax = t16;

    // 0x18060887c: add rdx, rax
    rdx = t17;

    // 0x18060888b: imul rbx, r14
    rbx = v4503;

    // 0x180608899: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2874;

    // 0x18060889d: xor rsi, rax
    rsi = v5031;

    // 0x1806088a4: mov rcx, rsi
    rcx = v5042;

    // 0x1806088ab: mov r8, rsi
    r8 = v5042;

    // 0x1806088b5: imul rdx, qword ptr [rbp - 0x50]
    rdx = v5001;

    // 0x1806088ba: add rdx, r14
    rdx = t18;

    // 0x1806088de: mov r9, r15
    r9 = v4440;

    // 0x1806088e1: xor r9, r8
    r9 = v5111;

    // 0x1806088e8: mov rcx, r9
    rcx = v5122;

    // 0x1806088ef: mov rsi, r9
    rsi = v5122;

    // 0x180608906: mov r14, r15
    r14 = v4440;

    // 0x180608909: xor r14, r10
    r14 = v5158;

    // 0x180608910: mov rcx, r14
    rcx = v5169;

    // 0x180608917: mov r9, r14
    r9 = v5169;

    // 0x180608939: mov r10, r15
    r10 = v4440;

    // 0x18060893c: xor r10, r8
    r10 = v5220;

    // 0x180608943: mov rcx, r10
    rcx = v5231;

    // 0x18060894a: mov r14, r10
    r14 = v5231;

    // 0x180608978: sub rdx, rbx
    rdx = t19;

    // 0x180608986: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3216;

    // 0x180608992: mov r10, qword ptr [rbp - 0x80]
    r10 = v3188;

    // 0x18060899d: imul rax, r10
    rax = v5103;

    // 0x1806089b5: mov r10, r15
    r10 = v4440;

    // 0x1806089b8: xor r10, r9
    r10 = v5371;

    // 0x1806089bf: mov rcx, r10
    rcx = v5382;

    // 0x1806089c6: mov r11, r10
    r11 = v5382;

    // 0x1806089ee: mov r14, r9
    r14 = v5446;

    // 0x1806089fb: mov r10, r15
    r10 = v4440;

    // 0x1806089fe: xor r10, r9
    r10 = v5450;

    // 0x180608a05: mov rcx, r10
    rcx = v5461;

    // 0x180608a0c: mov r11, r10
    r11 = v5461;

    // 0x180608a41: mov r10, qword ptr [rbp - 0x90]
    r10 = v3575;

    // 0x180608a48: mov r9, r10
    r9 = v5546;

    // 0x180608a4b: xor r9, r8
    r9 = v5544;

    // 0x180608a52: mov rcx, r9
    rcx = v5557;

    // 0x180608a59: mov rsi, r9
    rsi = v5557;

    // 0x180608a67: add rbx, rax
    rbx = v5351;

    // 0x180608a7b: mov r8, r10
    r8 = v5546;

    // 0x180608a7e: xor r8, rax
    r8 = v5609;

    // 0x180608a85: mov rcx, r8
    rcx = v5620;

    // 0x180608a8c: mov r9, r8
    r9 = v5620;

    // 0x180608ad8: mov r8, r10
    r8 = v5546;

    // 0x180608adb: xor r10, rsi
    r10 = v5717;

    // 0x180608ae2: mov rcx, r10
    rcx = v5728;

    // 0x180608ae9: mov r11, r10
    r11 = v5728;

    // 0x180608b18: mov r11, r8
    r11 = v5719;

    // 0x180608b1b: xor r11, r10
    r11 = v5789;

    // 0x180608b22: mov rcx, r11
    rcx = v5800;

    // 0x180608b29: mov r14, r11
    r14 = v5800;

    // 0x180608b5a: mov r13, qword ptr [rbp - 0x28]
    r13 = v3366;

    // 0x180608b5e: mov r15, r13
    r15 = v5868;

    // 0x180608b61: xor r15, r11
    r15 = t20;

    // 0x180608b64: imul r15, r11
    r15 = t21;

    // 0x180608b68: mov rcx, r15
    rcx = v5879;

    // 0x180608b6b: shr rcx, 0x3c
    rcx = t22;

    // 0x180608b6f: mov r10, r15
    r10 = v5879;

    // 0x180608b72: shr r10, 0x20
    r10 = t23;

    // 0x180608b76: shr r10, cl
    r10 = t24;

    // 0x180608b79: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3809;

    // 0x180608b80: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4423;

    // 0x180608b87: add rcx, r14
    rcx = t25;

    // 0x180608b91: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4301;

    // 0x180608b99: mov rdi, r13
    rdi = v5868;

    // 0x180608ba6: xor rdi, rax
    rdi = t26;

    // 0x180608ba9: imul rdi, rax
    rdi = t27;

    // 0x180608bad: mov rcx, rdi
    rcx = v5946;

    // 0x180608bb0: shr rcx, 0x3c
    rcx = t28;

    // 0x180608bb4: mov r14, rdi
    r14 = v5946;

    // 0x180608bb7: shr r14, 0x20
    r14 = t29;

    // 0x180608bbb: shr r14, cl
    r14 = t30;

    // 0x180608bbe: xor r10, r15
    r10 = t31;

    // 0x180608bc1: imul r10, r11
    r10 = t32;

    // 0x180608bc5: xor r14, rdi
    r14 = t33;

    // 0x180608bc8: imul r14, rax
    r14 = t34;

    // 0x180608bcc: xor r14, r10
    r14 = t35;

    // 0x180608bd9: xor rdi, r14
    rdi = t36;

    // 0x180608be6: mov r14, r13
    r14 = v5868;

    // 0x180608be9: xor r14, r11
    r14 = t37;

    // 0x180608bec: imul r14, r11
    r14 = t38;

    // 0x180608bf0: mov rcx, r14
    rcx = v6024;

    // 0x180608bf3: shr rcx, 0x3c
    rcx = t39;

    // 0x180608bf7: mov r15, r14
    r15 = v6024;

    // 0x180608bfa: shr r15, 0x20
    r15 = t40;

    // 0x180608bfe: shr r15, cl
    r15 = t41;

    // 0x180608c01: xor r15, r14
    r15 = t42;

    // 0x180608c04: imul r15, r11
    r15 = t43;

    // 0x180608c08: xor r15, r10
    r15 = t44;

    // 0x180608c15: xor r11, r15
    r11 = t45;

    // 0x180608c18: or r11, rdi
    r11 = t46;

    // 0x180608c25: mov r15, r13
    r15 = v5868;

    // 0x180608c28: xor r15, rdi
    r15 = t47;

    // 0x180608c2b: imul r15, rdi
    r15 = t48;

    // 0x180608c2f: mov rcx, r15
    rcx = v6098;

    // 0x180608c32: shr rcx, 0x3c
    rcx = t49;

    // 0x180608c36: mov r14, r15
    r14 = v6098;

    // 0x180608c39: shr r14, 0x20
    r14 = t50;

    // 0x180608c3d: shr r14, cl
    r14 = t51;

    // 0x180608c40: xor r14, r15
    r14 = t52;

    // 0x180608c43: imul r14, rdi
    r14 = t53;

    // 0x180608c47: xor r14, r10
    r14 = t54;

    // 0x180608c54: xor rcx, r14
    rcx = t55;

    // 0x180608c57: or rcx, r11
    rcx = t56;

    // 0x180608c5a: setne cl
    rcx = t57;

    // 0x180608c5d: mov r13, qword ptr [rbp - 0x20]
    r13 = v3216;

    // 0x180608c61: and cl, r13b
    rcx = t58;

    // 0x180608c64: and cl, byte ptr [rbp - 0x60]
    rcx = t58;

    // 0x180608c67: and cl, byte ptr [rbp - 0x58]
    rcx = t58;

    // 0x180608c6d: mov r15, rsi
    r15 = v5864;

    // 0x180608c81: mov rdi, r8
    rdi = v5719;

    // 0x180608c84: xor rdi, rsi
    rdi = v6208;

    // 0x180608c8b: mov rcx, rdi
    rcx = v6219;

    // 0x180608c92: mov rax, rdi
    rax = v6219;

    // 0x180608caa: mov rcx, rax
    rcx = v6259;

    // 0x180608cb0: sub rcx, r12
    rcx = v6279;

    // 0x180608cca: mov rax, r8
    rax = v5719;

    // 0x180608ccd: xor r8, rdi
    r8 = v6305;

    // 0x180608cd4: mov rcx, r8
    rcx = v6316;

    // 0x180608cdb: mov rsi, r8
    rsi = v6316;

    // 0x180608cef: mov r11, rax
    r11 = v6307;

    // 0x180608cf2: xor r11, r10
    r11 = v6345;

    // 0x180608cf9: mov rcx, r11
    rcx = v6356;

    // 0x180608d00: mov r14, r11
    r14 = v6356;

    // 0x180608d32: mov r10, rax
    r10 = v6307;

    // 0x180608d35: xor r10, r8
    r10 = v6423;

    // 0x180608d3c: mov rcx, r10
    rcx = v6434;

    // 0x180608d43: mov r11, r10
    r11 = v6434;

    // 0x180608d79: mov r10, rax
    r10 = v6307;

    // 0x180608d7c: mov r15, rax
    r15 = v6307;

    // 0x180608d7f: xor r10, r8
    r10 = v6503;

    // 0x180608d86: mov rcx, r10
    rcx = v6516;

    // 0x180608d8d: mov r11, r10
    r11 = v6516;

    // 0x180608d9e: mov r10, r13
    r10 = v6163;

    // 0x180608db6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5304;

    // 0x180608dcb: mov r8, r15
    r8 = v6507;

    // 0x180608dce: mov r13, r15
    r13 = v6507;

    // 0x180608dd1: xor r8, rdx
    r8 = v6595;

    // 0x180608dd8: mov rcx, r8
    rcx = v6608;

    // 0x180608ddf: mov r11, r8
    r11 = v6608;

    // 0x180608e01: mov rcx, r11
    rcx = v6668;

    // 0x180608e07: sub rcx, r12
    rcx = v6688;

    // 0x180608e0a: sub rcx, r9
    rcx = v6696;

    // 0x180608e1a: mov r15, qword ptr [rbp - 0x50]
    r15 = v3929;

    // 0x180608e2b: mov rdi, r13
    rdi = v6599;

    // 0x180608e2e: xor rdi, rsi
    rdi = v6731;

    // 0x180608e35: mov rcx, rdi
    rcx = v6742;

    // 0x180608e3c: mov r8, rdi
    r8 = v6742;

    // 0x180608e43: shr r8, cl
    r8 = v6757;

    // 0x180608e5b: sub r8, r12
    r8 = v6793;

    // 0x180608e5e: sub r8, r9
    r8 = v6801;

    // 0x180608e61: sub r8, rdx
    r8 = v6809;

    // 0x180608e78: add rbx, r12
    rbx = v6835;

    // 0x180608e7b: add rbx, r9
    rbx = v6843;

    // 0x180608e7e: add rbx, rdx
    rbx = v6851;

    // 0x180608e85: add rbx, rcx
    rbx = v6859;

    // 0x180608e8c: mov rdx, r14
    rdx = v6591;

    // 0x180608ec2: mov rsi, rdx
    rsi = v6890;

    // 0x180608ec9: mov rcx, rdx
    rcx = v6890;

    // 0x180608ecc: mov r10, rdx
    r10 = v6890;

    // 0x180608f11: mov r8, r10
    r8 = v6961;

    // 0x180608f20: mov r11, qword ptr [rbp - 0x18]
    r11 = v2796;

    // 0x180608f79: mov r12, r13
    r12 = v7243;

    // 0x180608f7c: mov rax, qword ptr [rbp - 0xe0]
    rax = v3301;

    // 0x180608f83: sub r12, rax
    r12 = t59;

    // 0x180608f8a: add r12, rax
    r12 = v7252;

    // 0x180608f8d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3392;

    // 0x180608f94: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3314;

    // 0x180608f98: sub rdi, rdx
    rdi = t60;

    // 0x180608f9b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5490;

    // 0x180608f9f: or rcx, qword ptr [rbp - 0x38]
    rcx = v5679;

    // 0x180608fa3: mov r11, qword ptr [rbp - 0x28]
    r11 = v6190;

    // 0x180608fa7: mov rax, r11
    rax = v7295;

    // 0x180608faa: or rax, qword ptr [rbp - 0x10]
    rax = v6639;

    // 0x180608fae: or rax, rcx
    rax = v7288;

    // 0x180608fb1: mov rbx, rax
    rbx = v7306;

    // 0x180608fb4: or rbx, r15
    rbx = v6724;

    // 0x180608fbf: mov r8, qword ptr [rbp - 0x30]
    r8 = v4525;

    // 0x180608fc3: or rbx, r8
    rbx = v7344;

    // 0x180608fca: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3353;

    // 0x180608fd1: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3327;

    // 0x180608fd8: sub rdi, rsi
    rdi = t61;

    // 0x180608fdb: or rax, r8
    rax = v7344;

    // 0x180608fe2: add rax, rsi
    rax = v7357;

    // 0x180608fe5: sub r13, rax
    r13 = t62;

    // 0x180608fec: add r13, rax
    r13 = v7380;

    // 0x180608fef: mov rax, qword ptr [rbp - 0x48]
    rax = v3340;

    // 0x180608ff3: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3531;

    // 0x180608ffa: sub rax, rsi
    rax = v7408;

    // 0x180608ffd: or rcx, r8
    rcx = v7344;

    // 0x180609004: add rcx, rsi
    rcx = v7410;

    // 0x180609007: add rbx, rdx
    rbx = v7274;

    // 0x18060900a: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3546;

    // 0x180609021: mov rsi, r15
    rsi = v7447;

    // 0x180609040: or r10, rax
    r10 = v7467;

    // 0x18060905b: or r10, rax
    r10 = v7576;

    // 0x180609068: mov rdi, r10
    rdi = v7583;

    // 0x18060906f: sub rdi, rcx
    rdi = v7594;

    // 0x180609076: add rdi, rcx
    rdi = v7431;

    // 0x180609083: mov rax, qword ptr [rbp - 0x90]
    rax = v3575;

    // 0x18060908a: mov rdx, rax
    rdx = v7620;

    // 0x18060908d: xor rdx, r11
    rdx = v7618;

    // 0x180609094: mov rcx, rdx
    rcx = v7631;

    // 0x18060909b: mov r8, rdx
    r8 = v7631;

    // 0x1806090b6: xor rax, r11
    rax = v7671;

    // 0x1806090bd: mov rcx, rax
    rcx = v7680;

    // 0x1806090c4: mov rdx, rax
    rdx = v7680;

    // 0x1806090f2: mov rax, qword ptr [rbp - 0xa8]
    rax = v3546;

    // 0x180609100: mov rdx, rcx
    rdx = v7738;

    // 0x180609133: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6871;

    // 0x180609143: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2673;

    // 0x180609159: mov r12, rsi
    r12 = v7860;

    // 0x18060915c: seta bl
    rbx = t63;

    // 0x180609189: sub r9, rdi
    r9 = v7966;

    // 0x180609191: mov rax, qword ptr [rbp - 0xd8]
    rax = v4073;

    // 0x180609198: sub rax, rdi
    rax = v7982;

    // 0x18060919b: add rdi, r9
    rdi = v7978;

    // 0x18060919e: sub rax, r9
    rax = v7984;

    // 0x1806091a1: mov r14, qword ptr [rbp - 0x50]
    r14 = v6724;

    // 0x1806091a9: add rax, rdi
    rax = v7992;

    // 0x1806091b3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6961;

    // 0x1806091b7: mov rax, rsi
    rax = v8033;

    // 0x1806091ba: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3379;

    // 0x1806091c1: sub rax, rcx
    rax = t64;

    // 0x1806091c4: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3188;

    // 0x1806091c8: imul rax, rdi
    rax = v8039;

    // 0x1806091cc: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4476;

    // 0x1806091d3: sub rdx, rcx
    rdx = t65;

    // 0x1806091d6: sub rdx, rax
    rdx = t66;

    // 0x1806091d9: imul rdx, qword ptr [rbp - 0x70]
    rdx = v8063;

    // 0x1806091de: add rdx, rax
    rdx = t67;

    // 0x1806091e1: add rcx, rdx
    rcx = t68;

    // 0x1806091e4: neg rdx
    rdx = t69;

    // 0x1806091ec: add rdx, rcx
    rdx = v8083;

    // 0x1806091f7: mov rax, qword ptr [rbp - 0xa0]
    rax = v3392;

    // 0x1806091fe: mov rcx, rsi
    rcx = v8033;

    // 0x180609201: sub rcx, rax
    rcx = t70;

    // 0x180609208: add rcx, rax
    rcx = v8122;

    // 0x18060921d: imul rsi, rdi
    rsi = v8157;

    // 0x18060922e: mov r9, qword ptr [rbp - 0x40]
    r9 = v5490;

    // 0x180609236: or r9, qword ptr [rbp - 0x30]
    r9 = v4525;

    // 0x18060923a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2792;

    // 0x180609241: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3405;

    // 0x180609248: sub rcx, rdx
    rcx = v8186;

    // 0x18060924f: add r9, rdx
    r9 = v8188;

    // 0x18060925c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3288;

    // 0x180609266: mov r13, qword ptr [rbp - 0x38]
    r13 = v5679;

    // 0x18060927b: sub r11, rdx
    r11 = v8212;

    // 0x18060928f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6190;

    // 0x180609297: or rdi, r13
    rdi = v8222;

    // 0x1806092ac: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3809;

    // 0x1806092b3: sub r13, r9
    r13 = v8287;

    // 0x1806092b6: add r13, qword ptr [rbp - 0xb0]
    r13 = t71;

    // 0x1806092bd: sub r10, r9
    r10 = v8279;

    // 0x1806092c4: add r9, r10
    r9 = v8313;

    // 0x1806092c7: sub r13, r10
    r13 = v8297;

    // 0x1806092ca: sub r8, r9
    r8 = v8283;

    // 0x1806092cd: mov r10, qword ptr [rbp - 0x10]
    r10 = v6639;

    // 0x1806092d5: add r9, r8
    r9 = v8343;

    // 0x1806092d8: sub r13, r8
    r13 = v8325;

    // 0x1806092df: add r13, r9
    r13 = v8347;

    // 0x1806092ee: sub r11, rbx
    r11 = v8386;

    // 0x1806092fe: add rbx, rdx
    rbx = v8224;

    // 0x18060930b: add rdx, rbx
    rdx = v8420;

    // 0x180609312: add rdx, r8
    rdx = v8422;

    // 0x180609337: or rdi, r10
    rdi = v8341;

    // 0x18060933a: sub rsi, rax
    rsi = v8159;

    // 0x180609344: sub rsi, r15
    rsi = v8484;

    // 0x180609358: add rax, qword ptr [rbp - 0x118]
    rax = v3269;

    // 0x18060935f: add rax, r15
    rax = v8526;

    // 0x180609362: add rax, rcx
    rax = v8534;

    // 0x18060937d: pop rbp
    rbp = v2057;

    // 0x1803bc487: mov rsp, r12
    rsp = v7906;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7266;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7439;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7400;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8014;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8103;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8138;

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
    rax = v8367;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801247b9: mov rax, rcx
    rax = v8608;

    // 0x1801247c6: mov r11, rcx
    r11 = v8608;

    // 0x1801247c9: imul r11, r10
    r11 = t72;

    // 0x1801247cd: mov rsi, r11
    rsi = v8738;

    // 0x1801247d0: shr rsi, 0x20
    rsi = t73;

    // 0x1801247d4: mov rcx, r11
    rcx = v8738;

    // 0x1801247d7: shr rcx, 0x3c
    rcx = t74;

    // 0x1801247db: shr rsi, cl
    rsi = t75;

    // 0x1801248dd: pop rbx
    rbx = v8628;

    // 0x1801248de: pop rbp
    rbp = v8650;

    // 0x1801248df: pop rdi
    rdi = v8594;

    // 0x1801248e0: pop rsi
    rsi = v8636;

    // 0x1801248e1: pop r14
    r14 = v8620;

    // 0x180390143: pop rax
    rax = v8775;

    // 0x18039025e: pop rbx
    rbx = v8783;

    // 0x18039025f: pop rax
    rax = v8863;

    // 0x1803901b4: pop rax
    rax = v8990;

    // 0x180bdb42d: mov rax, qword ptr [r12]
    rax = v9417;

    // 0x18174a5f6: mov rbp, rsp
    rbp = v9549;

    // 0x18174a600: mov rdi, qword ptr [r12 + 0x170]
    rdi = v9151;

    // 0x18174a60f: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v9510;

    // 0x18174a64f: mov r10, qword ptr [r12 + 0x178]
    r10 = v8786;

    // 0x18174a65e: sub rcx, r10
    rcx = t76;

    // 0x18174a661: sub rcx, r11
    rcx = t77;

    // 0x18174a66e: add rsi, rcx
    rsi = t78;

    // 0x18174a671: imul rsi, rax
    rsi = v9666;

    // 0x18174a683: mov r9, rdx
    r9 = v9678;

    // 0x18174a686: xor r9, r8
    r9 = v9680;

    // 0x18174a68d: mov rcx, r9
    rcx = v9691;

    // 0x18174a694: mov rdi, r9
    rdi = v9691;

    // 0x18174a69e: add r11, r10
    r11 = t79;

    // 0x18174a6a1: mov rbx, r10
    rbx = v9644;

    // 0x18174a6a8: add r11, rsi
    r11 = t80;

    // 0x18174a6c0: mov r9, rdx
    r9 = v9678;

    // 0x18174a6c3: xor r9, r8
    r9 = v9771;

    // 0x18174a6ca: mov rcx, r9
    rcx = v9782;

    // 0x18174a6d1: mov rsi, r9
    rsi = v9782;

    // 0x18174a6d8: shr rsi, cl
    rsi = v9797;

    // 0x18174a6db: mov r13, qword ptr [r12 + 8]
    r13 = v8789;

    // 0x18174a6f4: mov r9, r13
    r9 = v9811;

    // 0x18174a6f7: xor r9, rdi
    r9 = t81;

    // 0x18174a6fa: imul r9, rdi
    r9 = t82;

    // 0x18174a6fe: mov rcx, r9
    rcx = v9842;

    // 0x18174a701: shr rcx, 0x3c
    rcx = t83;

    // 0x18174a705: mov r8, r9
    r8 = v9842;

    // 0x18174a708: shr r8, 0x20
    r8 = t84;

    // 0x18174a70c: shr r8, cl
    r8 = t85;

    // 0x18174a71c: mov r14, rcx
    r14 = v9873;

    // 0x18174a726: xor r8, r9
    r8 = t86;

    // 0x18174a729: imul r8, rdi
    r8 = t87;

    // 0x18174a737: mov r9, r13
    r9 = v9811;

    // 0x18174a73a: xor r9, rsi
    r9 = t88;

    // 0x18174a73d: imul r9, rsi
    r9 = t89;

    // 0x18174a741: mov rcx, r9
    rcx = v9915;

    // 0x18174a744: shr rcx, 0x3c
    rcx = t90;

    // 0x18174a748: mov rdi, r9
    rdi = v9915;

    // 0x18174a74b: shr rdi, 0x20
    rdi = t91;

    // 0x18174a74f: shr rdi, cl
    rdi = t92;

    // 0x18174a752: xor rdi, r9
    rdi = t93;

    // 0x18174a755: imul rdi, rsi
    rdi = t94;

    // 0x18174a759: xor r8, rdi
    r8 = t95;

    // 0x18174a766: mov r11, r13
    r11 = v9811;

    // 0x18174a769: xor r11, r10
    r11 = t96;

    // 0x18174a76c: imul r11, r10
    r11 = t97;

    // 0x18174a770: mov rcx, r11
    rcx = v9973;

    // 0x18174a773: shr rcx, 0x3c
    rcx = t98;

    // 0x18174a777: mov r9, r11
    r9 = v9973;

    // 0x18174a77a: shr r9, 0x20
    r9 = t99;

    // 0x18174a77e: shr r9, cl
    r9 = t100;

    // 0x18174a78b: add rsi, r8
    rsi = t101;

    // 0x18174a78e: xor r9, r11
    r9 = t102;

    // 0x18174a791: imul r9, r10
    r9 = t103;

    // 0x18174a795: xor r9, rdi
    r9 = t104;

    // 0x18174a7a2: mov r10, r13
    r10 = v9811;

    // 0x18174a7a5: xor r10, r8
    r10 = t105;

    // 0x18174a7a8: imul r10, r8
    r10 = t106;

    // 0x18174a7ac: mov rcx, r10
    rcx = v10041;

    // 0x18174a7af: shr rcx, 0x3c
    rcx = t107;

    // 0x18174a7b3: mov r11, r10
    r11 = v10041;

    // 0x18174a7b6: shr r11, 0x20
    r11 = t108;

    // 0x18174a7ba: shr r11, cl
    r11 = t109;

    // 0x18174a7c7: xor rcx, r9
    rcx = t110;

    // 0x18174a7ca: xor r11, r10
    r11 = t111;

    // 0x18174a7cd: imul r11, r8
    r11 = t112;

    // 0x18174a7db: sub r8, rbx
    r8 = t113;

    // 0x18174a7de: mov r9, qword ptr [r12 + 0x38]
    r9 = v8600;

    // 0x18174a7e3: add r9, r8
    r9 = t114;

    // 0x18174a7fb: add r9, qword ptr [r12 + 0xa0]
    r9 = t115;

    // 0x18174a80a: add r8, qword ptr [r12 + 0x120]
    r8 = t116;

    // 0x18174a819: xor r11, rdi
    r11 = t117;

    // 0x18174a826: xor r8, r11
    r8 = t118;

    // 0x18174a82b: or r8, rcx
    r8 = t119;

    // 0x18174a82e: sete bl
    rbx = t120;

    // 0x18174a83b: mov r9, r13
    r9 = v9811;

    // 0x18174a83e: xor r9, r8
    r9 = t121;

    // 0x18174a841: imul r9, r8
    r9 = t122;

    // 0x18174a845: mov rcx, r9
    rcx = v10208;

    // 0x18174a848: shr rcx, 0x3c
    rcx = t123;

    // 0x18174a84c: mov r10, r9
    r10 = v10208;

    // 0x18174a84f: shr r10, 0x20
    r10 = t124;

    // 0x18174a853: shr r10, cl
    r10 = t125;

    // 0x18174a856: xor r10, r9
    r10 = t126;

    // 0x18174a859: imul r10, r8
    r10 = t127;

    // 0x18174a85d: xor r10, rdi
    r10 = t128;

    // 0x18174a872: sete cl
    rcx = t129;

    // 0x18174a875: and ecx, ebx
    rcx = t130;

    // 0x18174a877: mov r14, rcx
    r14 = v10270;

    // 0x18174a88b: mov r9, rdx
    r9 = v9678;

    // 0x18174a88e: xor r9, rdi
    r9 = v10290;

    // 0x18174a895: mov rcx, r9
    rcx = v10301;

    // 0x18174a89c: mov r8, r9
    r8 = v10301;

    // 0x18174a8a3: shr r8, cl
    r8 = v10316;

    // 0x18174a8b0: mov r11, rdx
    r11 = v9678;

    // 0x18174a8b3: xor r11, r10
    r11 = v10330;

    // 0x18174a8ba: mov rcx, r11
    rcx = v10341;

    // 0x18174a8c1: mov rbx, r11
    rbx = v10341;

    // 0x18174a8d9: imul rsi, r14
    rsi = t131;

    // 0x18174a8f0: sub rdi, rsi
    rdi = t132;

    // 0x18174a8f3: imul rdi, rcx
    rdi = v10418;

    // 0x18174a91d: mov r11, rdx
    r11 = v9678;

    // 0x18174a920: xor r11, r10
    r11 = v10466;

    // 0x18174a927: mov rcx, r11
    rcx = v10477;

    // 0x18174a92e: mov rbx, r11
    rbx = v10477;

    // 0x18174a95d: or rcx, r9
    rcx = v10446;

    // 0x18174a96e: mov r11, rdx
    r11 = v9678;

    // 0x18174a971: xor r11, r10
    r11 = v10562;

    // 0x18174a978: mov rcx, r11
    rcx = v10573;

    // 0x18174a97f: mov r14, r11
    r14 = v10573;

    // 0x18174a9ba: mov r10, r9
    r10 = v10666;

    // 0x18174a9c7: xor rdx, r9
    rdx = v10670;

    // 0x18174a9ce: mov rcx, rdx
    rcx = v10679;

    // 0x18174a9d5: mov r14, rdx
    r14 = v10679;

    // 0x18174a9e5: mov r11, r10
    r11 = v10710;

    // 0x18174a9fd: add rdi, rsi
    rdi = t133;

    // 0x18174aa00: mov rdx, r14
    rdx = v10741;

    // 0x18174aa03: sub rdx, rdi
    rdx = t134;

    // 0x18174aa10: mov r9, r13
    r9 = v9811;

    // 0x18174aa13: xor r9, r8
    r9 = t135;

    // 0x18174aa16: imul r9, r8
    r9 = t136;

    // 0x18174aa1a: mov rcx, r9
    rcx = v10788;

    // 0x18174aa1d: shr rcx, 0x3c
    rcx = t137;

    // 0x18174aa21: mov rsi, r9
    rsi = v10788;

    // 0x18174aa24: shr rsi, 0x20
    rsi = t138;

    // 0x18174aa28: shr rsi, cl
    rsi = t139;

    // 0x18174aa35: add rbx, rdx
    rbx = t140;

    // 0x18174aa38: xor rsi, r9
    rsi = t141;

    // 0x18174aa3b: imul rsi, r8
    rsi = t142;

    // 0x18174aa49: mov r9, r13
    r9 = v9811;

    // 0x18174aa4c: xor r9, r8
    r9 = t143;

    // 0x18174aa4f: imul r9, r8
    r9 = t144;

    // 0x18174aa53: mov rcx, r9
    rcx = v10849;

    // 0x18174aa56: shr rcx, 0x3c
    rcx = t145;

    // 0x18174aa5a: mov rdx, r9
    rdx = v10849;

    // 0x18174aa5d: shr rdx, 0x20
    rdx = t146;

    // 0x18174aa61: shr rdx, cl
    rdx = t147;

    // 0x18174aa64: xor rdx, r9
    rdx = t148;

    // 0x18174aa67: imul rdx, r8
    rdx = t149;

    // 0x18174aa6b: xor rsi, rdx
    rsi = t150;

    // 0x18174aa78: mov r9, r13
    r9 = v9811;

    // 0x18174aa7b: xor r9, r8
    r9 = t151;

    // 0x18174aa7e: imul r9, r8
    r9 = t152;

    // 0x18174aa82: mov rcx, r9
    rcx = v10907;

    // 0x18174aa85: shr rcx, 0x3c
    rcx = t153;

    // 0x18174aa89: mov r10, r9
    r10 = v10907;

    // 0x18174aa8c: shr r10, 0x20
    r10 = t154;

    // 0x18174aa90: shr r10, cl
    r10 = t155;

    // 0x18174aa9d: xor rcx, rsi
    rcx = t156;

    // 0x18174aaa0: xor r10, r9
    r10 = t157;

    // 0x18174aaa3: imul r10, r8
    r10 = t158;

    // 0x18174aaa7: xor r10, rdx
    r10 = t159;

    // 0x18174aab4: xor rsi, r10
    rsi = t160;

    // 0x18174aab7: or rsi, rcx
    rsi = t161;

    // 0x18174aac4: mov r9, r13
    r9 = v9811;

    // 0x18174aacb: xor r9, r8
    r9 = t162;

    // 0x18174aace: imul r9, r8
    r9 = t163;

    // 0x18174aad2: mov rcx, r9
    rcx = v11001;

    // 0x18174aad5: shr rcx, 0x3c
    rcx = t164;

    // 0x18174aad9: mov r10, r9
    r10 = v11001;

    // 0x18174aadc: shr r10, 0x20
    r10 = t165;

    // 0x18174aae0: shr r10, cl
    r10 = t166;

    // 0x18174aae3: xor r10, r9
    r10 = t167;

    // 0x18174aae6: imul r10, r8
    r10 = t168;

    // 0x18174aaea: xor r10, rdx
    r10 = t169;

    // 0x18174aaf7: xor rcx, r10
    rcx = t170;

    // 0x18174aafa: imul rbx, r11
    rbx = v10819;

    // 0x18174ab01: or rcx, rsi
    rcx = t171;

    // 0x18174ab04: sete r8b
    r8 = t172;

    // 0x18174ab08: mov r10, r8
    r10 = v11075;

    // 0x18174ab15: mov r8, r13
    r8 = v9811;

    // 0x18174ab18: xor r8, rsi
    r8 = t173;

    // 0x18174ab1b: imul r8, rsi
    r8 = t174;

    // 0x18174ab1f: mov rcx, r8
    rcx = v11090;

    // 0x18174ab22: shr rcx, 0x3c
    rcx = t175;

    // 0x18174ab26: mov r9, r8
    r9 = v11090;

    // 0x18174ab29: shr r9, 0x20
    r9 = t176;

    // 0x18174ab2d: shr r9, cl
    r9 = t177;

    // 0x18174ab30: and r10d, eax
    r10 = t178;

    // 0x18174ab37: xor r9, r8
    r9 = t179;

    // 0x18174ab3a: imul r9, rsi
    r9 = t180;

    // 0x18174ab3e: xor r9, rdx
    r9 = t181;

    // 0x18174ab41: add rbx, rdi
    rbx = t182;

    // 0x18174ab44: sub r9, rbx
    r9 = t183;

    // 0x18174ab51: add rax, r9
    rax = t184;

    // 0x18174ab54: imul rax, r10
    rax = t185;

    // 0x18174ab58: mov r14, rax
    r14 = v11182;

    // 0x18174ab85: seta r10b
    r10 = t186;

    // 0x18174ab89: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v9495;

    // 0x18174ab9b: mov rax, rcx
    rax = v11241;

    // 0x18174ab9e: mov r9, rcx
    r9 = v11241;

    // 0x18174aba8: mov rcx, rax
    rcx = v11256;

    // 0x18174abaf: mov rdx, rax
    rdx = v11256;

    // 0x18174abc6: mov r8, r9
    r8 = v11247;

    // 0x18174abc9: mov r11, r9
    r11 = v11247;

    // 0x18174abd3: mov rcx, r8
    rcx = v11305;

    // 0x18174abda: mov rax, r8
    rax = v11305;

    // 0x18174abf5: lea r15, [rbx + r14]
    r15 = t187;

    // 0x18174abf9: mov r13, r14
    r13 = v11186;

    // 0x18174ac12: sub rsi, r15
    rsi = t188;

    // 0x18174ac20: mov r12, rsi
    r12 = v11418;

    // 0x18174ac4d: mov rdi, r9
    rdi = v11247;

    // 0x18174ac57: mov rcx, rdi
    rcx = v11482;

    // 0x18174ac5e: mov r8, rdi
    r8 = v11482;

    // 0x18174ac9b: mov rdi, r9
    rdi = v11247;

    // 0x18174aca5: mov rcx, rdi
    rcx = v11578;

    // 0x18174acac: mov r8, rdi
    r8 = v11578;

    // 0x18174acf5: mov rsi, r11
    rsi = v11296;

    // 0x18174acff: mov rcx, rsi
    rcx = v11686;

    // 0x18174ad06: mov rdi, rsi
    rdi = v11686;

    // 0x18174ad21: mov rax, rdi
    rax = v11726;

    // 0x18174ad24: sub rax, rbx
    rax = t189;

    // 0x18174ad27: sub rax, r13
    rax = t190;

    // 0x18174ad2a: sub rax, r12
    rax = v11754;

    // 0x18174ad37: mov r8, r11
    r8 = v11296;

    // 0x18174ad41: mov rcx, r8
    rcx = v11781;

    // 0x18174ad48: mov rdx, r8
    rdx = v11781;

    // 0x18174ad5c: add rdi, rax
    rdi = t191;

    // 0x18174ad70: mov r8, r11
    r8 = v11296;

    // 0x18174ad7a: mov rcx, r8
    rcx = v11842;

    // 0x18174ad81: mov rax, r8
    rax = v11842;

    // 0x18174adac: mov r8, r11
    r8 = v11296;

    // 0x18174adb6: mov rcx, r8
    rcx = v11909;

    // 0x18174adbd: mov r13, r8
    r13 = v11909;

    // 0x18174adf2: mov r8, r11
    r8 = v11296;

    // 0x18174adf5: mov rbx, r11
    rbx = v11296;

    // 0x18174ae06: mov rcx, r8
    rcx = v12002;

    // 0x18174ae0d: mov r13, r8
    r13 = v12002;

    // 0x18174ae34: mov r12, qword ptr [rbp - 0x20]
    r12 = v9413;

    // 0x18174ae38: mov r13, qword ptr [r12]
    r13 = v9450;

    // 0x18174ae40: mov rcx, qword ptr [r12 + 0x50]
    rcx = v8974;

    // 0x18174ae4c: mov r11, qword ptr [r12 + 0x78]
    r11 = v8753;

    // 0x18174ae51: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8610;

    // 0x18174ae5d: mov rcx, qword ptr [r12 + 0x138]
    rcx = v8640;

    // 0x18174ae6c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v9469;

    // 0x18174ae7b: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v9482;

    // 0x18174ae94: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9741;

    // 0x18174aeaa: mov r10, rbx
    r10 = v11982;

    // 0x18174aeb4: mov rcx, r10
    rcx = v12174;

    // 0x18174aebb: mov rbx, r10
    rbx = v12174;

    // 0x18174aed5: mov rax, rbx
    rax = v12223;

    // 0x18174aed8: sub rax, qword ptr [rbp - 0x60]
    rax = t192;

    // 0x18174aedc: sub rax, qword ptr [rbp - 0x68]
    rax = t193;

    // 0x18174aee0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11418;

    // 0x18174aee4: sub rax, rcx
    rax = v12240;

    // 0x18174aee7: sub rax, rdi
    rax = v12250;

    // 0x18174aef4: add rdx, rax
    rdx = t194;

    // 0x18174aef7: add r15, r13
    r15 = t195;

    // 0x18174aefa: add r15, rcx
    r15 = v12276;

    // 0x18174aefd: add r15, rdi
    r15 = v12284;

    // 0x18174af0a: add rax, r15
    rax = t196;

    // 0x18174af15: add rax, rdx
    rax = v12302;

    // 0x18174af20: mov rax, qword ptr [rbp - 8]
    rax = v9811;

    // 0x18174af24: sub rax, r9
    rax = v12355;

    // 0x18174af27: mov rdx, r8
    rdx = v12205;

    // 0x18174af2a: or rdx, qword ptr [rbp - 0x30]
    rdx = v11657;

    // 0x18174af32: or rdx, qword ptr [rbp - 0x38]
    rdx = v11405;

    // 0x18174af36: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10398;

    // 0x18174af3a: or rcx, qword ptr [rbp - 0x18]
    rcx = t197;

    // 0x18174af3e: or rcx, qword ptr [rbp - 0x40]
    rcx = t198;

    // 0x18174af42: or rcx, rdx
    rcx = v12401;

    // 0x18174af45: imul rax, rcx
    rax = t199;

    // 0x18174af49: add rax, r9
    rax = v12415;

    // 0x18174af4c: mov rdi, r12
    rdi = v12073;

    // 0x18174af5e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9584;

    // 0x18174af65: mov rax, qword ptr [rbp - 0xf0]
    rax = v10102;

    // 0x18174af6c: sub rax, r15
    rax = t200;

    // 0x18174af6f: imul rax, rcx
    rax = t201;

    // 0x18174af7d: add r12, qword ptr [rbp - 0x48]
    r12 = t202;

    // 0x18174af81: add r12, r15
    r12 = t203;

    // 0x18174af84: add rax, r12
    rax = t204;

    // 0x18174afac: add rdi, r9
    rdi = v12526;

    // 0x18174afaf: mov r10, rdi
    r10 = v12528;

    // 0x18174afb2: sub rdi, rsi
    rdi = v12528;

    // 0x18174afbf: mov r13, r9
    r13 = v12159;

    // 0x18174afc8: mov r8, r9
    r8 = v12159;

    // 0x18174aff8: sub r11, r8
    r11 = t205;

    // 0x18174affb: imul r11, rcx
    r11 = t206;

    // 0x18174afff: add r11, r8
    r11 = t207;

    // 0x18174b002: mov r9, qword ptr [rbp - 0x20]
    r9 = v9413;

    // 0x18174b014: mov r10, qword ptr [rbp - 0x28]
    r10 = v9584;

    // 0x18174b01b: mov r8, qword ptr [rbp - 0x70]
    r8 = v12103;

    // 0x18174b03c: imul rdi, rcx
    rdi = t208;

    // 0x18174b040: add r8, rdi
    r8 = t209;

    // 0x18174b04a: mov r11, r9
    r11 = v12668;

    // 0x18174b069: add rdi, qword ptr [rbp - 0x100]
    rdi = t210;

    // 0x18174b070: mov r9, qword ptr [rbp - 0xd8]
    r9 = v10540;

    // 0x18174b077: or r9, qword ptr [rbp - 0xe8]
    r9 = v10453;

    // 0x18174b07e: mov r8, qword ptr [rbp - 0x118]
    r8 = v9612;

    // 0x18174b085: or r8, qword ptr [rbp - 0x18]
    r8 = v11120;

    // 0x18174b089: or r8, qword ptr [rbp - 0xd0]
    r8 = v12774;

    // 0x18174b090: or r8, rdx
    r8 = v12781;

    // 0x18174b093: or r8, r9
    r8 = v12788;

    // 0x18174b096: imul r8, rdi
    r8 = t211;

    // 0x18174b0a7: add rdx, r8
    rdx = v12802;

    // 0x18174b0b1: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10146;

    // 0x18174b0b8: sub rdx, r15
    rdx = t212;

    // 0x18174b0bb: imul rdx, rcx
    rdx = t213;

    // 0x18174b0bf: add rdx, r12
    rdx = t214;

    // 0x18174b0c9: mov r12, r11
    r12 = v12745;

    // 0x18174b0cc: mov r11, qword ptr [rbp - 0x88]
    r11 = v12129;

    // 0x18174b0d3: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12116;

    // 0x18174b0da: sub rdx, r11
    rdx = t215;

    // 0x18174b0dd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11205;

    // 0x18174b0e4: or rax, rcx
    rax = v12882;

    // 0x18174b0e7: mov r15, qword ptr [rbp - 8]
    r15 = v12367;

    // 0x18174b0eb: or rax, r15
    rax = v12884;

    // 0x18174b0ee: imul rax, rdx
    rax = v12874;

    // 0x18174b0f2: add rax, r11
    rax = t216;

    // 0x18174b100: or r14, qword ptr [rbp - 0xb0]
    r14 = v12923;

    // 0x18174b10e: mov rax, qword ptr [rbp - 0x120]
    rax = v9571;

    // 0x18174b115: mov r13, qword ptr [rbp - 0x98]
    r13 = v12142;

    // 0x18174b11f: mov r8, qword ptr [rbp - 0x78]
    r8 = v12205;

    // 0x18174b123: or r14, r8
    r14 = v12937;

    // 0x18174b126: imul r14, rax
    r14 = v12948;

    // 0x18174b13f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12075;

    // 0x18174b15a: add rcx, qword ptr [rbp - 0x48]
    rcx = t217;

    // 0x18174b15e: mov r10, qword ptr [rbp - 0x40]
    r10 = v10710;

    // 0x18174b162: imul rax, r10
    rax = v13000;

    // 0x18174b166: sub rcx, rax
    rcx = t218;

    // 0x18174b173: add rdx, rcx
    rdx = t219;

    // 0x18174b176: mov r9, qword ptr [rbp - 0x38]
    r9 = v11405;

    // 0x18174b17e: add rdx, rax
    rdx = v13027;

    // 0x18174b18e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11657;

    // 0x18174b196: mov rcx, r11
    rcx = v12870;

    // 0x18174b19c: sub rcx, rax
    rcx = v13081;

    // 0x18174b19f: mov r11, rcx
    r11 = v13089;

    // 0x18174b1af: add rax, rdx
    rax = v13055;

    // 0x18174b1c3: add rdx, rcx
    rdx = v13119;

    // 0x18174b1ce: mov r11, qword ptr [rbp - 0xa0]
    r11 = v12088;

    // 0x18174b1f3: sub rax, rcx
    rax = v13174;

    // 0x18174b1fa: mov rdx, r13
    rdx = v12946;

    // 0x18174b1fd: sub rdx, rcx
    rdx = v13188;

    // 0x18174b200: sub rdx, rax
    rdx = v13190;

    // 0x18174b203: mov r14, rdx
    r14 = v13198;

    // 0x18174b213: add rax, rcx
    rax = v13170;

    // 0x18174b220: add rcx, rax
    rcx = v13226;

    // 0x18174b227: add rcx, rdx
    rcx = v13228;

    // 0x18174b243: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11296;

    // 0x18174b24d: sub rcx, rax
    rcx = v13275;

    // 0x18174b250: mov rdx, rcx
    rdx = v13283;

    // 0x18174b260: add rax, rdi
    rax = v12990;

    // 0x18174b274: add rdx, rcx
    rdx = v13313;

    // 0x18174b27f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v11726;

    // 0x18174b29d: mov rdx, rcx
    rdx = v13368;

    // 0x18174b2ad: add rcx, rax
    rcx = v13380;

    // 0x18174b2c2: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10270;

    // 0x18174b2c9: imul rax, rcx
    rax = t220;

    // 0x18174b2d7: imul rsi, rcx
    rsi = t221;

    // 0x18174b2e5: add rdx, rsi
    rdx = t222;

    // 0x18174b2e8: imul rdx, qword ptr [rbp - 0x50]
    rdx = v13423;

    // 0x18174b2ed: sub rsi, rdx
    rsi = t223;

    // 0x18174b2fa: add rdi, rsi
    rdi = t224;

    // 0x18174b2fd: imul rdi, r10
    rdi = v13445;

    // 0x18174b301: sub rsi, rdi
    rsi = t225;

    // 0x18174b30e: add rcx, rsi
    rcx = t226;

    // 0x18174b311: imul rcx, qword ptr [rbp - 0x18]
    rcx = t227;

    // 0x18174b316: sub rsi, rcx
    rsi = t228;

    // 0x18174b323: add r8, rsi
    r8 = t229;

    // 0x18174b32a: sub rsi, r8
    rsi = v13479;

    // 0x18174b337: add r9, rsi
    r9 = t230;

    // 0x18174b33e: add rax, r11
    rax = t231;

    // 0x18174b341: add rax, rdx
    rax = t232;

    // 0x18174b344: add rax, rdi
    rax = t233;

    // 0x18174b347: add rax, rcx
    rax = t234;

    // 0x18174b34a: add rax, r8
    rax = v13547;

    // 0x18174b34d: add rax, r9
    rax = v13555;

    // 0x18174b35a: add rcx, rax
    rcx = t235;

    // 0x18174b35d: add rcx, qword ptr [rbp - 0x10]
    rcx = t236;

    // 0x18174b368: pop rbp
    rbp = v8786;

    // 0x18145d9e4: mov rbp, rsp
    rbp = v13602;

    // 0x18145d9ee: mov rax, qword ptr [r12]
    rax = v12325;

    // 0x18145d9f9: mov rax, qword ptr [r12 + 0x38]
    rax = v12483;

    // 0x18145da02: mov r10, qword ptr [r12 + 0x198]
    r10 = v13131;

    // 0x18145da2a: mov r8, rsi
    r8 = v13678;

    // 0x18145da31: mov rbx, qword ptr [r12 + 0x178]
    rbx = v8786;

    // 0x18145da43: mov rsi, rbx
    rsi = v13693;

    // 0x18145da46: and rsi, rdi
    rsi = t237;

    // 0x18145da4d: lea rcx, [rbx + 0x8c8]
    rcx = t238;

    // 0x18145da54: and rcx, rdi
    rcx = t239;

    // 0x18145da57: mov rdi, rbx
    rdi = v13693;

    // 0x18145da5a: shr rdi, 0x21
    rdi = t240;

    // 0x18145da65: mov edx, edi
    rdx = t241;

    // 0x18145da67: adc edx, 0
    rdx = t242;

    // 0x18145da6a: add rax, rbx
    rax = t243;

    // 0x18145da6d: sub rcx, rax
    rcx = t244;

    // 0x18145da7a: add rsi, rcx
    rsi = t245;

    // 0x18145da7d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v8974;

    // 0x18145da89: shl rdx, 0x21
    rdx = t246;

    // 0x18145da8d: add rsi, rdx
    rsi = t247;

    // 0x18145da90: mov rcx, qword ptr [r12 + 0x78]
    rcx = v12660;

    // 0x18145daa0: add rsi, rax
    rsi = v13766;

    // 0x18145daa3: mov rax, qword ptr [r12 + 0x80]
    rax = v12726;

    // 0x18145dab2: mov rax, qword ptr [r12 + 0xa0]
    rax = v12816;

    // 0x18145dac1: mov rax, qword ptr [r12 + 0xc8]
    rax = v8622;

    // 0x18145dad0: mov rax, qword ptr [r12 + 0x170]
    rax = v12969;

    // 0x18145daf4: mov rdx, r11
    rdx = v13899;

    // 0x18145daf7: xor rdx, rax
    rdx = v13901;

    // 0x18145dafe: mov rcx, rdx
    rcx = v13912;

    // 0x18145db05: mov rsi, rdx
    rsi = v13912;

    // 0x18145db20: mov rdi, r11
    rdi = v13899;

    // 0x18145db23: xor rdi, rdx
    rdi = v13952;

    // 0x18145db2a: mov rcx, rdi
    rcx = v13963;

    // 0x18145db31: mov rax, rdi
    rax = v13963;

    // 0x18145db5c: mov r8, r11
    r8 = v13899;

    // 0x18145db5f: xor r8, rdi
    r8 = v14019;

    // 0x18145db66: mov rcx, r8
    rcx = v14030;

    // 0x18145db6d: mov rsi, r8
    rsi = v14030;

    // 0x18145db8b: mov r8, r11
    r8 = v13899;

    // 0x18145db8e: xor r8, rdi
    r8 = v14077;

    // 0x18145db95: mov rcx, r8
    rcx = v14088;

    // 0x18145db9c: mov r9, r8
    r9 = v14088;

    // 0x18145dbd7: mov rdi, r10
    rdi = v13650;

    // 0x18145dbeb: sub r8, rbx
    r8 = t248;

    // 0x18145dc0a: mov rax, r11
    rax = v13899;

    // 0x18145dc1f: mov rcx, r11
    rcx = v13899;

    // 0x18145dc29: mov rcx, r11
    rcx = v13899;

    // 0x18145dc3b: sub rdx, r11
    rdx = v14303;

    // 0x18145dc3e: mov r15, r11
    r15 = v13899;

    // 0x18145dc83: lea r13, [r10 + r8]
    r13 = t249;

    // 0x18145dc87: imul r13, rax
    r13 = v14462;

    // 0x18145dc8b: lea rax, [rbx + 0x8b0]
    rax = t250;

    // 0x18145dc9c: and rax, r8
    rax = t251;

    // 0x18145dca3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v13728;

    // 0x18145dca7: adc ebx, 0
    rbx = t252;

    // 0x18145dcb4: mov rdi, r15
    rdi = v14313;

    // 0x18145dcb7: xor rdi, rsi
    rdi = v14498;

    // 0x18145dcbe: mov rcx, rdi
    rcx = v14509;

    // 0x18145dcc5: mov rdx, rdi
    rdx = v14509;

    // 0x18145dccf: shl rbx, 0x21
    rbx = t253;

    // 0x18145dcd3: or rbx, rax
    rbx = t254;

    // 0x18145dce7: mov rdi, r15
    rdi = v14313;

    // 0x18145dcea: xor rdi, rsi
    rdi = v14563;

    // 0x18145dcf1: mov rcx, rdi
    rcx = v14574;

    // 0x18145dcf8: mov rax, rdi
    rax = v14574;

    // 0x18145dd16: mov rdi, r15
    rdi = v14313;

    // 0x18145dd19: xor rdi, rsi
    rdi = v14621;

    // 0x18145dd20: mov rcx, rdi
    rcx = v14632;

    // 0x18145dd27: mov r14, rdi
    r14 = v14632;

    // 0x18145dd62: mov rdi, r15
    rdi = v14313;

    // 0x18145dd65: xor rdi, rsi
    rdi = v14704;

    // 0x18145dd6c: mov rcx, rdi
    rcx = v14715;

    // 0x18145dd73: mov r14, rdi
    r14 = v14715;

    // 0x18145dd9b: mov rcx, r14
    rcx = v14771;

    // 0x18145dd9e: sub rcx, rbx
    rcx = t255;

    // 0x18145dda7: mov rdx, r15
    rdx = v14313;

    // 0x18145ddae: mov rdi, rdx
    rdi = v14794;

    // 0x18145ddb5: mov rdx, r15
    rdx = v14313;

    // 0x18145ddb8: mov rsi, r8
    rsi = v14470;

    // 0x18145ddc2: mov r8, qword ptr [rbp - 8]
    r8 = v14277;

    // 0x18145ddd2: sub rdx, r15
    rdx = v14856;

    // 0x18145de10: mov rdx, qword ptr [rbp - 0x30]
    rdx = v13693;

    // 0x18145de14: sub r10, rdx
    r10 = t256;

    // 0x18145de17: add r10, rbx
    r10 = t257;

    // 0x18145de24: imul rcx, rax
    rcx = v14775;

    // 0x18145de28: add r10, rcx
    r10 = t258;

    // 0x18145de2b: sub r10, r13
    r10 = t259;

    // 0x18145de2e: add r9, rdx
    r9 = t260;

    // 0x18145de31: add r9, r13
    r9 = t261;

    // 0x18145de39: add r9, r10
    r9 = v15050;

    // 0x18145de46: mov rcx, qword ptr [rax + r9]
    rcx = v12088;

    // 0x18145de58: mov rsi, rcx
    rsi = v15072;

    // 0x18145de83: or rsi, rcx
    rsi = v15117;

    // 0x18145de86: mov rdx, rsi
    rdx = v15147;

    // 0x18145de8d: mov r12, r15
    r12 = v14313;

    // 0x18145de9a: mov r10, r13
    r10 = v15171;

    // 0x18145dea1: mov r9, r10
    r9 = v15180;

    // 0x18145dea4: sub r9, r13
    r9 = v15187;

    // 0x18145dea7: sub r9, r13
    r9 = v15189;

    // 0x18145deaa: mov r11, qword ptr [rbp - 0x10]
    r11 = v14257;

    // 0x18145debf: mov rsi, r8
    rsi = v15216;

    // 0x18145dec2: sub rsi, r11
    rsi = v15223;

    // 0x18145dec5: sub rsi, r11
    rsi = v15225;

    // 0x18145ded2: sub r10, r13
    r10 = v15180;

    // 0x18145ded5: mov rdi, r10
    rdi = v15260;

    // 0x18145dedc: add rdi, r9
    rdi = v15197;

    // 0x18145dedf: mov rcx, rsi
    rcx = v15233;

    // 0x18145df08: sub r8, r11
    r8 = v15216;

    // 0x18145df0b: mov rcx, r10
    rcx = v15260;

    // 0x18145df16: add r10, r8
    r10 = v15329;

    // 0x18145df1d: mov r15, qword ptr [rbp - 0x48]
    r15 = v14235;

    // 0x18145df37: add rax, r10
    rax = v15353;

    // 0x18145df3a: add rax, rcx
    rax = v15339;

    // 0x18145df3d: add r8, rsi
    r8 = v15346;

    // 0x18145df40: add r8, rax
    r8 = v15406;

    // 0x18145df43: mov rax, r12
    rax = v15167;

    // 0x18145df4f: sub r8, rax
    r8 = v15422;

    // 0x18145df52: mov rcx, rax
    rcx = v15439;

    // 0x18145df59: sub r8, rax
    r8 = v15446;

    // 0x18145df9d: mov rdx, rax
    rdx = v15558;

    // 0x18145dfa7: mov rax, qword ptr [rbp - 0x10]
    rax = v14257;

    // 0x18145dfe9: or r8, r14
    r8 = v15315;

    // 0x18145e001: mov rdi, r8
    rdi = v15692;

    // 0x18145e004: xor rdi, rdx
    rdi = v15722;

    // 0x18145e00b: mov rcx, rdi
    rcx = v15733;

    // 0x18145e012: mov rsi, rdi
    rsi = v15733;

    // 0x18145e030: mov r9, r8
    r9 = v15692;

    // 0x18145e033: xor r9, rdx
    r9 = v15780;

    // 0x18145e03a: mov rcx, r9
    rcx = v15791;

    // 0x18145e041: mov rdi, r9
    rdi = v15791;

    // 0x18145e06c: mov r9, r8
    r9 = v15692;

    // 0x18145e06f: xor r9, rsi
    r9 = v15847;

    // 0x18145e076: mov rcx, r9
    rcx = v15858;

    // 0x18145e07d: mov r10, r9
    r10 = v15858;

    // 0x18145e0a8: xor r8, r9
    r8 = v15914;

    // 0x18145e0af: mov rcx, r8
    rcx = v15923;

    // 0x18145e0b6: mov r10, r8
    r10 = v15923;

    // 0x18145e0bd: shr r10, cl
    r10 = v15938;

    // 0x18145e0f7: mov r11, qword ptr [rbp - 0x50]
    r11 = v14449;

    // 0x18145e0fe: imul r8, qword ptr [rbp - 0x88]
    r8 = v15241;

    // 0x18145e110: mov rdi, qword ptr [rbp - 0x98]
    rdi = v15072;

    // 0x18145e12b: mov rax, rdx
    rax = v16076;

    // 0x18145e144: mov r9, r12
    r9 = v15167;

    // 0x18145e147: xor r9, rsi
    r9 = v16108;

    // 0x18145e14e: mov rcx, r9
    rcx = v16119;

    // 0x18145e155: mov rax, r9
    rax = v16119;

    // 0x18145e163: or rdi, rdx
    rdi = v16076;

    // 0x18145e177: mov r9, r12
    r9 = v15167;

    // 0x18145e17a: mov r14, r12
    r14 = v15167;

    // 0x18145e17d: xor r9, rsi
    r9 = v16173;

    // 0x18145e184: mov rcx, r9
    rcx = v16186;

    // 0x18145e18b: mov rdx, r9
    rdx = v16186;

    // 0x18145e1a9: mov r9, r12
    r9 = v15167;

    // 0x18145e1ac: xor r9, rsi
    r9 = v16233;

    // 0x18145e1b3: mov rcx, r9
    rcx = v16244;

    // 0x18145e1ba: mov r10, r9
    r10 = v16244;

    // 0x18145e1f5: mov r9, r12
    r9 = v15167;

    // 0x18145e1f8: xor r9, rsi
    r9 = v16316;

    // 0x18145e1ff: mov rcx, r9
    rcx = v16327;

    // 0x18145e206: mov r10, r9
    r10 = v16327;

    // 0x18145e231: mov r12, qword ptr [rbp - 0x60]
    r12 = v15147;

    // 0x18145e24a: sub rdx, r14
    rdx = v16412;

    // 0x18145e24d: mov r9, r15
    r9 = v16074;

    // 0x18145e27d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v14794;

    // 0x18145e2ac: mov r10, qword ptr [rbp - 0x20]
    r10 = v15009;

    // 0x18145e2b6: imul rsi, rcx
    rsi = v16385;

    // 0x18145e2ba: add rsi, rdi
    rsi = v16613;

    // 0x18145e2c4: mov r15, qword ptr [rbp - 0x28]
    r15 = v13678;

    // 0x18145e2d6: mov r12, qword ptr [rbp - 0xb0]
    r12 = v13650;

    // 0x18145e2ed: mov r14, qword ptr [rbp - 0x70]
    r14 = v14184;

    // 0x18145e2f1: add r14, rdx
    r14 = t262;

    // 0x18145e2f4: imul r14, r11
    r14 = v16664;

    // 0x18145e2f8: mov r11, qword ptr [rbp - 0x30]
    r11 = v13693;

    // 0x18145e2fc: lea rdi, [r11 + 0x920]
    rdi = t263;

    // 0x18145e303: and rdi, r9
    rdi = t264;

    // 0x18145e30a: mov r8, qword ptr [rbp - 0x18]
    r8 = v13728;

    // 0x18145e30e: adc r8d, 0
    r8 = t265;

    // 0x18145e312: mov r9, qword ptr [rsi + rcx]
    r9 = v12088;

    // 0x18145e316: shl r8, 0x21
    r8 = t266;

    // 0x18145e31a: or r8, rdi
    r8 = t267;

    // 0x18145e324: sub rcx, r8
    rcx = t268;

    // 0x18145e327: sub rdx, r11
    rdx = t269;

    // 0x18145e32a: add rdx, r8
    rdx = t270;

    // 0x18145e32d: imul rcx, r10
    rcx = v16724;

    // 0x18145e331: add rdx, rcx
    rdx = t271;

    // 0x18145e334: add rbx, r11
    rbx = t272;

    // 0x18145e337: sub rdx, r14
    rdx = t273;

    // 0x18145e33a: add rbx, r14
    rbx = t274;

    // 0x18145e34b: mov r8, r9
    r8 = v16706;

    // 0x18145e355: mov rcx, r8
    rcx = v16799;

    // 0x18145e35c: mov rsi, r8
    rsi = v16799;

    // 0x18145e366: add rbx, rdx
    rbx = v16776;

    // 0x18145e37a: mov rdx, r9
    rdx = v16706;

    // 0x18145e37d: mov r8, r9
    r8 = v16706;

    // 0x18145e387: mov rcx, r8
    rcx = v16860;

    // 0x18145e38e: mov r11, r8
    r11 = v16860;

    // 0x18145e3ac: mov rcx, r9
    rcx = v16905;

    // 0x18145e3b3: mov r10, r9
    r10 = v16905;

    // 0x18145e3fb: mov r9, rdx
    r9 = v16849;

    // 0x18145e409: mov rcx, r9
    rcx = v17024;

    // 0x18145e410: mov r10, r9
    r10 = v17024;

    // 0x18145e43b: mov r10, rdx
    r10 = v16849;

    // 0x18145e445: mov rcx, r10
    rcx = v17091;

    // 0x18145e44c: mov r14, r10
    r14 = v17091;

    // 0x18145e487: imul r13, rcx
    r13 = v16958;

    // 0x18145e48b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v13624;

    // 0x18145e492: add rcx, r11
    rcx = t275;

    // 0x18145e4a9: imul r9, qword ptr [rbp - 0x50]
    r9 = v17229;

    // 0x18145e4bf: mov rdx, rax
    rdx = v17266;

    // 0x18145e4c2: or rdx, r12
    rdx = v17241;

    // 0x18145e4de: add rax, r8
    rax = v17299;

    // 0x18145e4eb: mov rsi, qword ptr [rbp - 0x78]
    rsi = v13884;

    // 0x18145e4ef: mov r12, rsi
    r12 = v17325;

    // 0x18145e4f2: xor r12, r14
    r12 = v17323;

    // 0x18145e4f9: mov rcx, r12
    rcx = v17336;

    // 0x18145e500: mov r10, r12
    r10 = v17336;

    // 0x18145e507: shr r10, cl
    r10 = v17351;

    // 0x18145e528: mov r12, rsi
    r12 = v17325;

    // 0x18145e52b: xor r12, r14
    r12 = v17386;

    // 0x18145e532: mov rcx, r12
    rcx = v17397;

    // 0x18145e539: mov rdx, r12
    rdx = v17397;

    // 0x18145e564: mov rax, rsi
    rax = v17325;

    // 0x18145e567: xor rax, r10
    rax = v17453;

    // 0x18145e56e: mov rcx, rax
    rcx = v17464;

    // 0x18145e575: mov r12, rax
    r12 = v17464;

    // 0x18145e596: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15009;

    // 0x18145e5bc: mov r14, rsi
    r14 = v17325;

    // 0x18145e5bf: mov r15, rsi
    r15 = v17325;

    // 0x18145e5c2: xor r14, rax
    r14 = v17562;

    // 0x18145e5c9: mov rcx, r14
    rcx = v17575;

    // 0x18145e5d0: mov r12, r14
    r12 = v17575;

    // 0x18145e5fd: mov r12, qword ptr [rax + rbx]
    r12 = v12088;

    // 0x18145e604: mov rsi, rcx
    rsi = v17643;

    // 0x18145e611: mov rbx, r15
    rbx = v17566;

    // 0x18145e614: xor rbx, rax
    rbx = v17647;

    // 0x18145e61b: mov rcx, rbx
    rcx = v17658;

    // 0x18145e622: mov r14, rbx
    r14 = v17658;

    // 0x18145e630: mov r15, rsi
    r15 = v17645;

    // 0x18145e647: mov rax, r14
    rax = v17709;

    // 0x18145e650: sub rax, r8
    rax = v17737;

    // 0x18145e653: sub rax, rdi
    rax = v17745;

    // 0x18145e663: add r13, qword ptr [rbp - 0x30]
    r13 = t276;

    // 0x18145e667: add r13, r9
    r13 = t277;

    // 0x18145e66a: add r13, r8
    r13 = v17779;

    // 0x18145e66d: add r13, rdi
    r13 = v17787;

    // 0x18145e67a: add rax, r13
    rax = t278;

    // 0x18145e688: add rax, rcx
    rax = v17805;

    // 0x18145e6a4: mov rdx, rax
    rdx = v17847;

    // 0x18145e6c0: mov rdi, rax
    rdi = v17895;

    // 0x18145e6d0: or rdi, rcx
    rdi = v17930;

    // 0x18145e6e0: mov rdx, qword ptr [rbp - 8]
    rdx = v16989;

    // 0x18145e6ea: mov rbx, qword ptr [rbp - 0x58]
    rbx = v13637;

    // 0x18145e6ee: sub rbx, rdi
    rbx = t279;

    // 0x18145e6f1: mov r14, rbx
    r14 = v17983;

    // 0x18145e6f8: add rdi, r14
    rdi = v17937;

    // 0x18145e702: mov rcx, r9
    rcx = v18005;

    // 0x18145e72f: mov rcx, rsi
    rcx = v18026;

    // 0x18145e738: add rcx, r11
    rcx = v18077;

    // 0x18145e73b: mov r11, qword ptr [rbp - 0x10]
    r11 = v16029;

    // 0x18145e743: add r14, rcx
    r14 = v18111;

    // 0x18145e746: sub rbx, r14
    rbx = v17983;

    // 0x18145e749: mov r13, rbx
    r13 = v18123;

    // 0x18145e74c: imul r13, qword ptr [rbp - 0x50]
    r13 = v18131;

    // 0x18145e776: add rax, r11
    rax = v18179;

    // 0x18145e779: sub rax, r13
    rax = t280;

    // 0x18145e77c: sub rax, rcx
    rax = v18202;

    // 0x18145e794: add rsi, rdx
    rsi = v18245;

    // 0x18145e797: sub rbx, r13
    rbx = t281;

    // 0x18145e79a: sub rbx, rax
    rbx = v18268;

    // 0x18145e79d: sub rsi, r13
    rsi = t280;

    // 0x18145e7a0: sub rsi, rcx
    rsi = v18284;

    // 0x18145e7a3: add rcx, rdi
    rcx = v17997;

    // 0x18145e7a6: add rcx, r13
    rcx = t282;

    // 0x18145e7a9: sub rsi, rax
    rsi = v18292;

    // 0x18145e7ac: add rcx, rax
    rcx = v18308;

    // 0x18145e7af: mov r13, qword ptr [rbp - 0x60]
    r13 = v17266;

    // 0x18145e7b7: sub rbx, rsi
    rbx = v18276;

    // 0x18145e7ba: add rcx, rsi
    rcx = v18324;

    // 0x18145e7bd: mov rax, qword ptr [rbp - 0x20]
    rax = v17529;

    // 0x18145e7c1: or rax, r15
    rax = v17691;

    // 0x18145e7cc: add rcx, rbx
    rcx = v18346;

    // 0x18145e7d9: mov rdx, r12
    rdx = v17641;

    // 0x18145e7ed: mov r8, rdi
    r8 = v18408;

    // 0x18145e7f3: mov r9, r12
    r9 = v17641;

    // 0x18145e806: mov rdx, r12
    rdx = v17641;

    // 0x18145e80d: mov r10, r12
    r10 = v17641;

    // 0x18145e82c: mov rax, qword ptr [rbp - 0xb8]
    rax = v12868;

    // 0x18145e833: mov r9, qword ptr [rbp - 0x28]
    r9 = v17828;

    // 0x18145e86b: mov r9, rdi
    r9 = v18585;

    // 0x18145e871: mov r11, qword ptr [rbp - 0x110]
    r11 = v13820;

    // 0x18145e878: sub r11, rdx
    r11 = t283;

    // 0x18145e87b: mov r14, qword ptr [rbp - 0x10]
    r14 = v16029;

    // 0x18145e887: mov r15, qword ptr [rbp - 8]
    r15 = v17963;

    // 0x18145e88e: mov r10, qword ptr [rbp - 0x50]
    r10 = v14449;

    // 0x18145e892: or rcx, r10
    rcx = v18624;

    // 0x18145e895: imul rcx, r11
    rcx = v18599;

    // 0x18145e8a6: mov rsi, r12
    rsi = v17641;

    // 0x18145e8d7: add rdx, rcx
    rdx = t284;

    // 0x18145e8da: sub rsi, rcx
    rsi = t285;

    // 0x18145e8dd: mov rdi, r11
    rdi = v18599;

    // 0x18145e8e8: add rdx, rsi
    rdx = v18738;

    // 0x18145e8eb: sub rdi, rsi
    rdi = v18756;

    // 0x18145e8ee: mov r11, qword ptr [rbp - 0x58]
    r11 = v18356;

    // 0x18145e8f6: add rdi, rdx
    rdi = v18768;

    // 0x18145e8f9: mov r12, rax
    r12 = v18508;

    // 0x18145e900: mov rcx, qword ptr [rbp - 0x100]
    rcx = v15508;

    // 0x18145e907: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v15500;

    // 0x18145e90e: add rcx, rdx
    rcx = v18813;

    // 0x18145e929: mov rax, qword ptr [rbp - 0x48]
    rax = v15589;

    // 0x18145e937: or rax, rcx
    rax = v18833;

    // 0x18145e93a: mov r8, qword ptr [rbp - 0x118]
    r8 = v13845;

    // 0x18145e941: sub r8, rax
    r8 = t286;

    // 0x18145e944: mov rsi, r8
    rsi = v18874;

    // 0x18145e94b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v15666;

    // 0x18145e956: lea rcx, [rsi + rax]
    rcx = v18865;

    // 0x18145e95a: mov r15, rax
    r15 = v18865;

    // 0x18145e95d: mov rax, qword ptr [rbp - 0x108]
    rax = v15558;

    // 0x18145e967: add rax, rdx
    rax = v18903;

    // 0x18145e96a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v16177;

    // 0x18145e978: imul rax, r14
    rax = v18911;

    // 0x18145e97c: add rsi, rax
    rsi = v18930;

    // 0x18145e97f: sub r8, rsi
    r8 = t287;

    // 0x18145e982: mov rdx, r8
    rdx = v18942;

    // 0x18145e985: imul rdx, r10
    rdx = v18950;

    // 0x18145e989: mov rbx, r10
    rbx = v18624;

    // 0x18145e990: mov r9, qword ptr [rbp - 0x80]
    r9 = v14794;

    // 0x18145e99c: or r9, rdi
    r9 = v18923;

    // 0x18145e9a6: mov r10, r15
    r10 = v18899;

    // 0x18145e9a9: mov rdi, r9
    rdi = v18990;

    // 0x18145e9af: mov r9, qword ptr [rbp - 0x90]
    r9 = v16486;

    // 0x18145e9b9: mov rsi, qword ptr [rbp - 0x88]
    rsi = v16514;

    // 0x18145e9c4: add r9, rsi
    r9 = v19023;

    // 0x18145e9c7: sub rdi, rdx
    rdi = t288;

    // 0x18145e9cf: sub r8, rdx
    r8 = t289;

    // 0x18145e9d2: sub r8, rdi
    r8 = v19060;

    // 0x18145e9d8: mov rcx, r9
    rcx = v19040;

    // 0x18145e9e2: sub rcx, rdx
    rcx = t290;

    // 0x18145e9e5: add rax, rdx
    rax = t291;

    // 0x18145e9e8: sub rcx, rdi
    rcx = v19105;

    // 0x18145e9eb: add rax, rdi
    rax = v19113;

    // 0x18145e9f2: sub r8, rcx
    r8 = v19068;

    // 0x18145e9f5: add rax, rcx
    rax = v19129;

    // 0x18145e9fc: add rax, r8
    rax = v19149;

    // 0x18145ea11: imul rsi, qword ptr [rbp - 0x38]
    rsi = v19180;

    // 0x18145ea23: mov r14, rbx
    r14 = v18956;

    // 0x18145ea26: imul rdx, rbx
    rdx = v19188;

    // 0x18145ea3a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v17281;

    // 0x18145ea46: or rcx, r11
    rcx = v18784;

    // 0x18145ea61: add rcx, r8
    rcx = v19250;

    // 0x18145ea64: imul rcx, qword ptr [rbp - 0x120]
    rcx = t292;

    // 0x18145ea74: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v13650;

    // 0x18145ea83: mov rdi, qword ptr [rbp - 0x70]
    rdi = v16849;

    // 0x18145ea87: mov r9, rdi
    r9 = v19294;

    // 0x18145ea8d: mov r15, qword ptr [rbp - 0x128]
    r15 = v13871;

    // 0x18145ea94: sub r15, r9
    r15 = t293;

    // 0x18145ea97: mov r8, qword ptr [rbp - 0x78]
    r8 = v13884;

    // 0x18145eaa2: mov r11, qword ptr [rbp - 8]
    r11 = v17963;

    // 0x18145eaae: add r9, r11
    r9 = v19298;

    // 0x18145eab1: mov rax, qword ptr [rbp - 0x98]
    rax = v15072;

    // 0x18145eab8: mov r10, rax
    r10 = v19354;

    // 0x18145eac1: mov r13, qword ptr [rbp - 0x10]
    r13 = v16029;

    // 0x18145eac9: add r11, r10
    r11 = v19375;

    // 0x18145eacc: sub r15, r11
    r15 = v19307;

    // 0x18145eacf: mov r11, r15
    r11 = v19387;

    // 0x18145ead2: imul r11, r14
    r11 = v19395;

    // 0x18145ead6: mov rcx, rbx
    rcx = v19275;

    // 0x18145eae5: sub rdi, r11
    rdi = t294;

    // 0x18145eae8: sub rdi, r10
    rdi = v19433;

    // 0x18145eaeb: mov r14, qword ptr [rbp - 0x18]
    r14 = v17241;

    // 0x18145eaf6: mov rbx, rdi
    rbx = v19451;

    // 0x18145eaf9: sub r15, r11
    r15 = t295;

    // 0x18145eafc: sub r15, rdi
    r15 = v19464;

    // 0x18145eb02: sub rax, r11
    rax = t294;

    // 0x18145eb05: sub rax, r10
    rax = v19488;

    // 0x18145eb08: sub rax, rdi
    rax = v19496;

    // 0x18145eb0b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v17266;

    // 0x18145eb13: sub r15, rax
    r15 = v19472;

    // 0x18145eb1b: add r10, r9
    r10 = v19346;

    // 0x18145eb1e: add r10, r11
    r10 = t296;

    // 0x18145eb21: add r10, rbx
    r10 = v19538;

    // 0x18145eb24: add r10, rax
    r10 = v19546;

    // 0x18145eb27: add r10, r15
    r10 = v19554;

    // 0x18145eb2a: mov r15, qword ptr [rbp - 0xb8]
    r15 = v12868;

    // 0x18145eb38: mov r10, qword ptr [rbp - 0xc0]
    r10 = v16177;

    // 0x18145eb3f: mov rax, qword ptr [rbp - 0x48]
    rax = v18899;

    // 0x18145eb46: lea r12, [r8 + rax]
    r12 = v19585;

    // 0x18145eb4a: sub r10, r8
    r10 = v19587;

    // 0x18145eb4d: imul r13, r10
    r13 = v19597;

    // 0x18145eb51: add r8, r13
    r8 = v19605;

    // 0x18145eb54: mov r9, qword ptr [rbp - 0x78]
    r9 = v19317;

    // 0x18145eb5b: mov rax, qword ptr [rbp - 0x80]
    rax = v18990;

    // 0x18145eb62: mov rcx, r9
    rcx = v19619;

    // 0x18145eb65: mov r11, qword ptr [rbp - 0x50]
    r11 = v14449;

    // 0x18145eb6d: sub rax, rcx
    rax = v19629;

    // 0x18145eb77: sub r10, rcx
    r10 = v19657;

    // 0x18145eb7a: mov r14, qword ptr [rbp - 0x20]
    r14 = v17529;

    // 0x18145eb7e: or rdi, r14
    rdi = v19673;

    // 0x18145eb81: sub r10, rax
    r10 = v19665;

    // 0x18145eb88: sub r9, rcx
    r9 = v19619;

    // 0x18145eb8b: sub r9, rax
    r9 = v19694;

    // 0x18145eb91: add r13, rcx
    r13 = v19641;

    // 0x18145eb94: add r13, rax
    r13 = v19653;

    // 0x18145eb97: sub r9, r10
    r9 = v19702;

    // 0x18145eb9a: add r13, r10
    r13 = v19690;

    // 0x18145eb9d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v17691;

    // 0x18145eba8: add r13, r9
    r13 = v19752;

    // 0x18145ebb2: mov r12, r15
    r12 = v19570;

    // 0x18145ebbf: mov r8, qword ptr [rbp - 0xc8]
    r8 = v13624;

    // 0x18145ebc6: add rax, r8
    rax = t297;

    // 0x18145ebc9: imul rax, r11
    rax = v19781;

    // 0x18145ebcd: sub r8, rax
    r8 = t298;

    // 0x18145ebda: add rcx, r8
    rcx = t299;

    // 0x18145ebdd: add r8, qword ptr [rbp - 0xe0]
    r8 = t300;

    // 0x18145ebe8: sub r8, rcx
    r8 = v19811;

    // 0x18145ebeb: mov r9, r8
    r9 = v19823;

    // 0x18145ebf8: add r8, r9
    r8 = t301;

    // 0x18145ebfb: add rcx, rax
    rcx = v19789;

    // 0x18145ec08: add rax, rcx
    rax = t302;

    // 0x18145ec0f: add rax, r8
    rax = v19853;

    // 0x18145ec23: add rax, qword ptr [rbp - 0x30]
    rax = t303;

    // 0x18145ec38: imul rax, qword ptr [rbp - 0x38]
    rax = v19905;

    // 0x18145ec44: mov r9, qword ptr [rbp - 0x40]
    r9 = v19222;

    // 0x18145ec48: sub rsi, r9
    rsi = v19202;

    // 0x18145ec5c: sub rsi, rcx
    rsi = v19921;

    // 0x18145ec73: add rdx, r9
    rdx = v19965;

    // 0x18145ec76: add rdx, rcx
    rdx = v19973;

    // 0x18145ec79: add rdx, r8
    rdx = v19981;

    // 0x18145ec89: add rax, qword ptr [rbp - 0x28]
    rax = t304;

    // 0x18145ec94: pop rbp
    rbp = v13597;

    // 0x18066f44a: mov rbp, rsp
    rbp = v20028;

    // 0x18066f44d: sub rsp, 0x160
    rsp = 0x7fff001fecd0;

    // 0x18066f454: mov rax, qword ptr [r12 + 0x170]
    rax = v19756;

    // 0x18066f463: mov r13, qword ptr [r12 + 0x178]
    r13 = v8786;

    // 0x18066f46b: mov r15, qword ptr [r12 + 0x198]
    r15 = v19865;

    // 0x18066f47d: xor r10, r15
    r10 = t305;

    // 0x18066f487: sub rcx, r13
    rcx = t306;

    // 0x18066f492: mov rdx, rcx
    rdx = v20078;

    // 0x18066f495: sub rdx, r10
    rdx = t307;

    // 0x18066f4b9: mov r8, rax
    r8 = v20135;

    // 0x18066f4bc: mov rbx, rax
    rbx = v20135;

    // 0x18066f4bf: xor r8, rdi
    r8 = v20137;

    // 0x18066f4c6: mov rcx, r8
    rcx = v20150;

    // 0x18066f4cd: mov rax, r8
    rax = v20150;

    // 0x18066f4e1: add r14, rdx
    r14 = t308;

    // 0x18066f4f5: mov rdi, rbx
    rdi = v20141;

    // 0x18066f4f8: xor rdi, rdx
    rdi = v20200;

    // 0x18066f4ff: mov rcx, rdi
    rcx = v20211;

    // 0x18066f506: mov r8, rdi
    r8 = v20211;

    // 0x18066f51a: mov r9, r8
    r9 = v20247;

    // 0x18066f534: mov rdi, rbx
    rdi = v20141;

    // 0x18066f537: xor rdi, rax
    rdi = v20269;

    // 0x18066f53e: mov rcx, rdi
    rcx = v20280;

    // 0x18066f545: mov r8, rdi
    r8 = v20280;

    // 0x18066f56f: or rcx, rdx
    rcx = v20262;

    // 0x18066f586: mov rdi, rbx
    rdi = v20141;

    // 0x18066f589: xor rdi, rdx
    rdi = v20374;

    // 0x18066f590: mov rcx, rdi
    rcx = v20385;

    // 0x18066f597: mov r8, rdi
    r8 = v20385;

    // 0x18066f5d0: mov rdi, rbx
    rdi = v20141;

    // 0x18066f5d3: xor rdi, rdx
    rdi = v20461;

    // 0x18066f5da: mov rcx, rdi
    rcx = v20472;

    // 0x18066f5e1: mov r9, rdi
    r9 = v20472;

    // 0x18066f603: mov rdx, rbx
    rdx = v20141;

    // 0x18066f606: xor rdx, rax
    rdx = v20530;

    // 0x18066f60d: mov rcx, rdx
    rcx = v20541;

    // 0x18066f614: mov rdi, rdx
    rdi = v20541;

    // 0x18066f628: mov rax, r9
    rax = v20526;

    // 0x18066f642: mov rdi, rbx
    rdi = v20141;

    // 0x18066f645: xor rdi, rdx
    rdi = v20599;

    // 0x18066f64c: mov rcx, rdi
    rcx = v20610;

    // 0x18066f653: mov r8, rdi
    r8 = v20610;

    // 0x18066f68e: mov r8, rbx
    r8 = v20141;

    // 0x18066f691: xor r8, rdi
    r8 = v20697;

    // 0x18066f698: mov rcx, r8
    rcx = v20708;

    // 0x18066f69f: mov r9, r8
    r9 = v20708;

    // 0x18066f6d2: mov r9, rcx
    r9 = v20796;

    // 0x18066f6e3: mov rdi, rbx
    rdi = v20141;

    // 0x18066f6e6: xor rdi, rdx
    rdi = v20811;

    // 0x18066f6ed: mov rcx, rdi
    rcx = v20822;

    // 0x18066f6f4: mov rax, rdi
    rax = v20822;

    // 0x18066f70f: mov rdi, rbx
    rdi = v20141;

    // 0x18066f712: xor rdi, rdx
    rdi = v20862;

    // 0x18066f719: mov rcx, rdi
    rcx = v20873;

    // 0x18066f720: mov rsi, rdi
    rsi = v20873;

    // 0x18066f73e: mov rdi, rbx
    rdi = v20141;

    // 0x18066f745: xor rdi, rdx
    rdi = v20920;

    // 0x18066f74c: mov rcx, rdi
    rcx = v20942;

    // 0x18066f753: mov r8, rdi
    r8 = v20942;

    // 0x18066f795: mov rdi, rbx
    rdi = v20141;

    // 0x18066f798: xor rdi, rdx
    rdi = v21025;

    // 0x18066f79f: mov rcx, rdi
    rcx = v21036;

    // 0x18066f7a6: mov r8, rdi
    r8 = v21036;

    // 0x18066f7e2: or rcx, r11
    rcx = v21112;

    // 0x18066f7e9: imul r14, rcx
    r14 = v20181;

    // 0x18066f7fc: seta dl
    rdx = t309;

    // 0x18066f7ff: mov rsi, rdx
    rsi = v21169;

    // 0x18066f810: xor rcx, r15
    rcx = t310;

    // 0x18066f813: mov r11, r15
    r11 = v20065;

    // 0x18066f816: sub rcx, r10
    rcx = t311;

    // 0x18066f819: sub rcx, r14
    rcx = t312;

    // 0x18066f826: add rdx, rcx
    rdx = t313;

    // 0x18066f829: add r10, r13
    r10 = t314;

    // 0x18066f82c: add r10, r14
    r10 = t315;

    // 0x18066f82f: imul rdx, rsi
    rdx = t316;

    // 0x18066f833: add r10, rdx
    r10 = t317;

    // 0x18066f852: add rax, qword ptr [r12 + 0x50]
    rax = v8974;

    // 0x18066f85e: mov rax, qword ptr [r12]
    rax = v18510;

    // 0x18066f869: mov rax, qword ptr [r12 + 0x38]
    rax = v18378;

    // 0x18066f872: mov rax, qword ptr [r12 + 0x78]
    rax = v18790;

    // 0x18066f87e: mov rax, qword ptr [r12 + 0x80]
    rax = v19161;

    // 0x18066f88d: mov rax, qword ptr [r12 + 0xb8]
    rax = v8795;

    // 0x18066f89c: mov rax, qword ptr [r12 + 0xc0]
    rax = v9138;

    // 0x18066f8a8: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v19562;

    // 0x18066f8b7: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v8630;

    // 0x18066f8de: mov rax, r11
    rax = v21193;

    // 0x18066f8e1: xor rsi, r11
    rsi = t318;

    // 0x18066f8e4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v20078;

    // 0x18066f8e8: mov rcx, rdx
    rcx = v21427;

    // 0x18066f8eb: sub rcx, rsi
    rcx = t319;

    // 0x18066f8f8: add r9, rcx
    r9 = t320;

    // 0x18066f905: xor r14, r11
    r14 = t321;

    // 0x18066f908: mov rcx, rdx
    rcx = v21427;

    // 0x18066f90b: sub rcx, r14
    rcx = t322;

    // 0x18066f918: add r10, rcx
    r10 = t323;

    // 0x18066f925: mov rdx, r15
    rdx = v21414;

    // 0x18066f928: xor rdx, r8
    rdx = v21478;

    // 0x18066f92f: mov rcx, rdx
    rcx = v21489;

    // 0x18066f936: mov rdi, rdx
    rdi = v21489;

    // 0x18066f94d: mov rbx, r15
    rbx = v21414;

    // 0x18066f950: xor rbx, r11
    rbx = v21525;

    // 0x18066f957: mov rcx, rbx
    rcx = v21536;

    // 0x18066f95e: mov rdx, rbx
    rdx = v21536;

    // 0x18066f980: mov r11, r15
    r11 = v21414;

    // 0x18066f983: xor r11, r8
    r11 = v21587;

    // 0x18066f98a: mov rcx, r11
    rcx = v21598;

    // 0x18066f991: mov rbx, r11
    rbx = v21598;

    // 0x18066f9cc: mov r11, r15
    r11 = v21414;

    // 0x18066f9cf: xor r11, r8
    r11 = v21670;

    // 0x18066f9d6: mov rcx, r11
    rcx = v21681;

    // 0x18066f9dd: mov rbx, r11
    rbx = v21681;

    // 0x18066f9fe: mov r13, qword ptr [rbp - 0x40]
    r13 = v21130;

    // 0x18066fa02: imul r9, r13
    r9 = v21441;

    // 0x18066fa0c: mov rdx, r15
    rdx = v21414;

    // 0x18066fa13: mov rdi, r15
    rdi = v21414;

    // 0x18066fa2c: sub r8, r15
    r8 = v21780;

    // 0x18066fa47: mov rdi, r15
    rdi = v21414;

    // 0x18066fa59: mov ecx, eax
    rcx = t324;

    // 0x18066fa5b: xor cl, 1
    rcx = t325;

    // 0x18066fa61: xor cl, bl
    rcx = t326;

    // 0x18066fa63: and cl, dil
    rcx = t327;

    // 0x18066fa66: sub r14, rsi
    r14 = t328;

    // 0x18066fa69: sub r14, r9
    r14 = t329;

    // 0x18066fa76: add rdx, r14
    rdx = t330;

    // 0x18066fa79: xor cl, bl
    rcx = t331;

    // 0x18066fa82: imul r10, rcx
    r10 = v21470;

    // 0x18066fa86: add rdx, r10
    rdx = t332;

    // 0x18066fa89: add rsi, qword ptr [rbp - 0x48]
    rsi = t333;

    // 0x18066fa8d: add rsi, r9
    rsi = t334;

    // 0x18066fa90: mov r9, qword ptr [rbp - 8]
    r9 = v21169;

    // 0x18066fa94: imul rdx, r9
    rdx = t335;

    // 0x18066fa98: add rsi, rdx
    rsi = t336;

    // 0x18066fab3: mov r10, qword ptr [rbp - 0x20]
    r10 = v21373;

    // 0x18066fae0: xor rcx, rax
    rcx = t337;

    // 0x18066fae3: sub rsi, rcx
    rsi = t338;

    // 0x18066fae6: sub rdx, rcx
    rdx = t339;

    // 0x18066fae9: add rcx, r10
    rcx = t340;

    // 0x18066faec: imul rsi, r13
    rsi = v22056;

    // 0x18066faf0: sub rdx, rsi
    rdx = t341;

    // 0x18066faf3: add rcx, rsi
    rcx = t342;

    // 0x18066faf6: imul rdx, r9
    rdx = t343;

    // 0x18066fafa: add rcx, rdx
    rcx = t344;

    // 0x18066fb07: xor rdx, rax
    rdx = t345;

    // 0x18066fb18: sub rsi, rdx
    rsi = t346;

    // 0x18066fb22: mov rdx, qword ptr [rbp - 0x10]
    rdx = v20796;

    // 0x18066fb2a: mov rax, qword ptr [rbp - 0x18]
    rax = v20078;

    // 0x18066fb2e: add rax, rsi
    rax = t347;

    // 0x18066fb31: imul rdx, rax
    rdx = v22164;

    // 0x18066fb40: mov rsi, rdi
    rsi = v22008;

    // 0x18066fb51: lea rdx, [rdi + rax]
    rdx = v22207;

    // 0x18066fb73: mov rdx, rsi
    rdx = v22254;

    // 0x18066fb92: mov rcx, rax
    rcx = v22287;

    // 0x18066fba6: mov rsi, r14
    rsi = v22316;

    // 0x18066fba9: mov rdi, rcx
    rdi = v22307;

    // 0x18066fbb3: sub r14, rcx
    r14 = v22316;

    // 0x18066fbb6: sub r14, rcx
    r14 = v22338;

    // 0x18066fbc3: mov rcx, r10
    rcx = v22356;

    // 0x18066fbca: mov r9, rcx
    r9 = v22365;

    // 0x18066fbcd: sub rcx, r10
    rcx = v22365;

    // 0x18066fbd0: sub rcx, r10
    rcx = v22374;

    // 0x18066fbda: sub r9, r10
    r9 = v22372;

    // 0x18066fbdd: sub rsi, rdi
    rsi = v22323;

    // 0x18066fbe0: mov r11, r9
    r11 = v22409;

    // 0x18066fbe7: mov r13, r15
    r13 = v21414;

    // 0x18066fbfc: mov rdi, r14
    rdi = v22346;

    // 0x18066fc03: mov rax, rsi
    rax = v22417;

    // 0x18066fc0a: mov r8, r9
    r8 = v22409;

    // 0x18066fc11: add r8, rcx
    r8 = v22382;

    // 0x18066fc1e: mov rdx, r8
    rdx = v22488;

    // 0x18066fc37: add r14, r8
    r14 = v22488;

    // 0x18066fc3a: add rsi, r9
    rsi = v22409;

    // 0x18066fc3d: add rsi, r12
    rsi = v22507;

    // 0x18066fc40: add rsi, r11
    rsi = v22427;

    // 0x18066fc43: add rax, rdi
    rax = v22463;

    // 0x18066fc46: add rax, rsi
    rax = v22559;

    // 0x18066fc54: sub rax, r15
    rax = v22575;

    // 0x18066fc5f: sub rax, rcx
    rax = v22597;

    // 0x18066fc6c: and r14, r9
    r14 = 0x0;

    // 0x18066fc96: mov rdi, rsi
    rdi = v22649;

    // 0x18066fca5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v22287;

    // 0x18066fcb7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v22307;

    // 0x18066fcc2: or rdx, r10
    rdx = v22720;

    // 0x18066fd0a: mov rax, r9
    rax = v22792;

    // 0x18066fd3e: mov rdx, rsi
    rdx = v22649;

    // 0x18066fd41: xor rdx, rax
    rdx = v22939;

    // 0x18066fd48: mov rcx, rdx
    rcx = v22950;

    // 0x18066fd4f: mov r13, rdx
    r13 = v22950;

    // 0x18066fd63: mov r8, rsi
    r8 = v22649;

    // 0x18066fd66: xor r8, rdi
    r8 = v22979;

    // 0x18066fd6d: mov rcx, r8
    rcx = v22990;

    // 0x18066fd74: mov r9, r8
    r9 = v22990;

    // 0x18066fda6: mov rdi, rsi
    rdi = v22649;

    // 0x18066fda9: xor rdi, rdx
    rdi = v23057;

    // 0x18066fdb0: mov rcx, rdi
    rcx = v23068;

    // 0x18066fdb7: mov r8, rdi
    r8 = v23068;

    // 0x18066fde5: xor rsi, rax
    rsi = v23131;

    // 0x18066fdec: mov rcx, rsi
    rcx = v23140;

    // 0x18066fdf3: mov rdi, rsi
    rdi = v23140;

    // 0x18066fe20: mov r10b, byte ptr [rbp - 0x68]
    r10 = t348;

    // 0x18066fe24: xor r10b, al
    r10 = t349;

    // 0x18066fe2a: xor r10b, al
    r10 = 0x1;

    // 0x18066fe30: mov r8, qword ptr [rbp - 0x30]
    r8 = v21951;

    // 0x18066fe3a: imul rax, qword ptr [rbp - 0x78]
    rax = v22390;

    // 0x18066fe3f: mov r12, qword ptr [rbp - 0x48]
    r12 = v20063;

    // 0x18066fe43: mov rcx, qword ptr [rbp - 0x88]
    rcx = v22134;

    // 0x18066fe4a: sub rcx, r12
    rcx = t350;

    // 0x18066fe4d: add rcx, qword ptr [rbp - 0x80]
    rcx = t351;

    // 0x18066fe51: mov rdx, qword ptr [rbp - 0x10]
    rdx = v22172;

    // 0x18066fe55: sub rcx, rdx
    rcx = t352;

    // 0x18066fe58: add rcx, rax
    rcx = t353;

    // 0x18066fe5b: mov rax, qword ptr [rbp - 0x28]
    rax = v22114;

    // 0x18066fe5f: add rax, r12
    rax = t354;

    // 0x18066fe62: add rax, rdx
    rax = t355;

    // 0x18066fe65: mov r9, qword ptr [rbp - 8]
    r9 = v21169;

    // 0x18066fe69: imul rcx, r9
    rcx = t356;

    // 0x18066fe6d: add rax, rcx
    rax = t357;

    // 0x18066fe7e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v21418;

    // 0x18066fe85: xor rdi, r13
    rdi = t358;

    // 0x18066fe88: mov rsi, qword ptr [rbp - 0x18]
    rsi = v20078;

    // 0x18066fe8c: mov rcx, rsi
    rcx = v23346;

    // 0x18066fe8f: sub rcx, rdi
    rcx = t359;

    // 0x18066fe9c: add rax, rcx
    rax = t360;

    // 0x18066fe9f: imul rax, qword ptr [rbp - 0x40]
    rax = v23360;

    // 0x18066feae: xor rcx, r13
    rcx = t361;

    // 0x18066feb1: sub rsi, rcx
    rsi = t362;

    // 0x18066febe: add rdx, rsi
    rdx = t363;

    // 0x18066fec1: sub rcx, rdi
    rcx = t364;

    // 0x18066fec4: sub rcx, rax
    rcx = t365;

    // 0x18066fed1: add rsi, rcx
    rsi = t366;

    // 0x18066fed4: imul rdx, r8
    rdx = v23391;

    // 0x18066fed8: add rsi, rdx
    rsi = t367;

    // 0x18066fedb: add rdi, r12
    rdi = t368;

    // 0x18066fede: add rdi, rax
    rdi = t369;

    // 0x18066fee1: imul rsi, r9
    rsi = t370;

    // 0x18066fee5: add rdi, rsi
    rdi = t371;

    // 0x18066fef9: mov r12, qword ptr [rbp - 0x60]
    r12 = v20141;

    // 0x18066fefd: mov rdx, r12
    rdx = v23478;

    // 0x18066ff00: xor rdx, rax
    rdx = v23476;

    // 0x18066ff07: mov rcx, rdx
    rcx = v23489;

    // 0x18066ff0e: mov rsi, rdx
    rsi = v23489;

    // 0x18066ff33: imul rax, qword ptr [rbp - 0x50]
    rax = 0x0;

    // 0x18066ff4f: mov rdi, r12
    rdi = v23478;

    // 0x18066ff52: xor rdi, rsi
    rdi = v23567;

    // 0x18066ff59: mov rcx, rdi
    rcx = v23578;

    // 0x18066ff60: mov r8, rdi
    r8 = v23578;

    // 0x18066ff6a: mov r15, qword ptr [rbp - 0x58]
    r15 = v20684;

    // 0x18066ff6e: and r15d, edx
    r15 = 0x0;

    // 0x18066ff7f: sub r8, rax
    r8 = v23627;

    // 0x18066ff99: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v20120;

    // 0x18066ffa0: mov r8, rbx
    r8 = v23654;

    // 0x18066ffa3: xor r8, rdi
    r8 = v23652;

    // 0x18066ffaa: mov rcx, r8
    rcx = v23665;

    // 0x18066ffb1: mov rsi, r8
    rsi = v23665;

    // 0x18066ffc8: mov r11, rbx
    r11 = v23654;

    // 0x18066ffcb: xor r11, r9
    r11 = v23701;

    // 0x18066ffd2: mov rcx, r11
    rcx = v23712;

    // 0x18066ffd9: mov r8, r11
    r8 = v23712;

    // 0x18066fffb: mov r9, rbx
    r9 = v23654;

    // 0x18066fffe: xor r9, rdi
    r9 = v23763;

    // 0x180670005: mov rcx, r9
    rcx = v23774;

    // 0x18067000c: mov r11, r9
    r11 = v23774;

    // 0x18067003a: imul rdx, r15
    rdx = 0x0;

    // 0x180670052: movabs r8, 0xee9488e24c759471
    r8 = 0xee9488e24c759471;

    // 0x18067005c: mov r9, rbx
    r9 = v23654;

    // 0x18067005f: xor r9, r8
    r9 = v23881;

    // 0x180670066: mov rcx, r9
    rcx = v23892;

    // 0x18067006d: mov r11, r9
    r11 = v23892;

    // 0x18067007e: xor r11, rsi
    r11 = 0xc530801a4823fa64;

    // 0x18067009f: or ecx, dword ptr [rbp - 0x38]
    rcx = 0x1;

    // 0x1806700a2: mov r9, rcx
    r9 = v23970;

    // 0x1806700a9: movabs rsi, 0xbaeec9cead4964cb
    rsi = 0xbaeec9cead4964cb;

    // 0x1806700b3: mov rdi, r12
    rdi = v23478;

    // 0x1806700b6: xor rdi, rsi
    rdi = v23990;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t379;
    *(uint8_t*)0x7fff001fee7e = t380;
    *(uint8_t*)0x7fff001fee7d = t381;
    *(uint8_t*)0x7fff001fee7c = t382;
    *(uint8_t*)0x7fff001fee7b = t383;
    *(uint8_t*)0x7fff001fee7a = t384;
    *(uint8_t*)0x7fff001fee79 = t385;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t386;
    *(uint8_t*)0x7fff001fee26 = t387;
    *(uint8_t*)0x7fff001fee25 = t388;
    *(uint8_t*)0x7fff001fee24 = t389;
    *(uint8_t*)0x7fff001fee23 = t390;
    *(uint8_t*)0x7fff001fee22 = t391;
    *(uint8_t*)0x7fff001fee21 = t392;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t393;
    *(uint8_t*)0x7fff001feebe = t394;
    *(uint8_t*)0x7fff001feebd = t395;
    *(uint8_t*)0x7fff001feebc = t396;
    *(uint8_t*)0x7fff001feebb = t397;
    *(uint8_t*)0x7fff001feeba = t398;
    *(uint8_t*)0x7fff001feeb9 = t399;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t400;
    *(uint8_t*)0x7fff001feec6 = t401;
    *(uint8_t*)0x7fff001feec5 = t402;
    *(uint8_t*)0x7fff001feec4 = t403;
    *(uint8_t*)0x7fff001feec3 = t404;
    *(uint8_t*)0x7fff001feec2 = t405;
    *(uint8_t*)0x7fff001feec1 = t406;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t407;
    *(uint8_t*)0x7fff001feee6 = t408;
    *(uint8_t*)0x7fff001feee5 = t409;
    *(uint8_t*)0x7fff001feee4 = t410;
    *(uint8_t*)0x7fff001feee3 = t411;
    *(uint8_t*)0x7fff001feee2 = t412;
    *(uint8_t*)0x7fff001feee1 = t413;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t414;
    *(uint8_t*)0x7fff001feefe = t415;
    *(uint8_t*)0x7fff001feefd = t416;
    *(uint8_t*)0x7fff001feefc = t417;
    *(uint8_t*)0x7fff001feefb = t418;
    *(uint8_t*)0x7fff001feefa = t419;
    *(uint8_t*)0x7fff001feef9 = t420;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t421;
    *(uint8_t*)0x7fff001fef0e = t422;
    *(uint8_t*)0x7fff001fef0d = t423;
    *(uint8_t*)0x7fff001fef0c = t424;
    *(uint8_t*)0x7fff001fef0b = t425;
    *(uint8_t*)0x7fff001fef0a = t426;
    *(uint8_t*)0x7fff001fef09 = t427;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t428;
    *(uint8_t*)0x7fff001fef36 = t429;
    *(uint8_t*)0x7fff001fef35 = t430;
    *(uint8_t*)0x7fff001fef34 = t431;
    *(uint8_t*)0x7fff001fef33 = t432;
    *(uint8_t*)0x7fff001fef32 = t433;
    *(uint8_t*)0x7fff001fef31 = t434;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t435;
    *(uint8_t*)0x7fff001fef66 = t436;
    *(uint8_t*)0x7fff001fef65 = t437;
    *(uint8_t*)0x7fff001fef64 = t438;
    *(uint8_t*)0x7fff001fef63 = t439;
    *(uint8_t*)0x7fff001fef62 = t440;
    *(uint8_t*)0x7fff001fef61 = t441;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t442;
    *(uint8_t*)0x7fff001fef7e = t443;
    *(uint8_t*)0x7fff001fef7d = t444;
    *(uint8_t*)0x7fff001fef7c = t445;
    *(uint8_t*)0x7fff001fef7b = t446;
    *(uint8_t*)0x7fff001fef7a = t447;
    *(uint8_t*)0x7fff001fef79 = t448;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t449;
    *(uint8_t*)0x7fff001fefbe = t450;
    *(uint8_t*)0x7fff001fefbd = t451;
    *(uint8_t*)0x7fff001fefbc = t452;
    *(uint8_t*)0x7fff001fefbb = t453;
    *(uint8_t*)0x7fff001fefba = t454;
    *(uint8_t*)0x7fff001fefb9 = t455;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803db2f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181093d71: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181093d82: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180608130: push rbp
    *(uint8_t*)0x7fff001fee37 = t449;
    *(uint8_t*)0x7fff001fee36 = t450;
    *(uint8_t*)0x7fff001fee35 = t451;
    *(uint8_t*)0x7fff001fee34 = t452;
    *(uint8_t*)0x7fff001fee33 = t453;
    *(uint8_t*)0x7fff001fee32 = t454;
    *(uint8_t*)0x7fff001fee31 = t455;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18060815d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
    *(uint64_t*)0x7fff001fee20 = v2800;

    // 0x18060816e: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x180608186: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x1806081f8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2983;

    // 0x180608206: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2874;

    // 0x18060823c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3072;

    // 0x180608286: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3166;

    // 0x1806082a5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9fa167b97653d6d4;

    // 0x1806082d4: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3188;

    // 0x1806082dd: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v3269;

    // 0x1806082e8: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v3288;

    // 0x1806082f4: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t463;
    *(uint8_t*)0x7fff001fed56 = t464;
    *(uint8_t*)0x7fff001fed55 = t465;
    *(uint8_t*)0x7fff001fed54 = t466;
    *(uint8_t*)0x7fff001fed53 = t467;
    *(uint8_t*)0x7fff001fed52 = t468;
    *(uint8_t*)0x7fff001fed51 = t469;
    *(uint64_t*)0x7fff001fed50 = v3301;

    // 0x180608300: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t470;
    *(uint8_t*)0x7fff001fedbe = t471;
    *(uint8_t*)0x7fff001fedbd = t472;
    *(uint8_t*)0x7fff001fedbc = t473;
    *(uint8_t*)0x7fff001fedbb = t474;
    *(uint8_t*)0x7fff001fedba = t475;
    *(uint8_t*)0x7fff001fedb9 = t476;
    *(uint64_t*)0x7fff001fedb8 = v3314;

    // 0x180608309: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t477;
    *(uint8_t*)0x7fff001fed3e = t478;
    *(uint8_t*)0x7fff001fed3d = t479;
    *(uint8_t*)0x7fff001fed3c = t480;
    *(uint8_t*)0x7fff001fed3b = t481;
    *(uint8_t*)0x7fff001fed3a = t482;
    *(uint8_t*)0x7fff001fed39 = t483;
    *(uint64_t*)0x7fff001fed38 = v3327;

    // 0x180608318: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t484;
    *(uint8_t*)0x7fff001fedee = t485;
    *(uint8_t*)0x7fff001feded = t486;
    *(uint8_t*)0x7fff001fedec = t487;
    *(uint8_t*)0x7fff001fedeb = t488;
    *(uint8_t*)0x7fff001fedea = t489;
    *(uint8_t*)0x7fff001fede9 = t490;
    *(uint64_t*)0x7fff001fede8 = v3340;

    // 0x180608324: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t491;
    *(uint8_t*)0x7fff001fed46 = t492;
    *(uint8_t*)0x7fff001fed45 = t493;
    *(uint8_t*)0x7fff001fed44 = t494;
    *(uint8_t*)0x7fff001fed43 = t495;
    *(uint8_t*)0x7fff001fed42 = t496;
    *(uint8_t*)0x7fff001fed41 = t497;
    *(uint64_t*)0x7fff001fed40 = v3353;

    // 0x180608333: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t498;
    *(uint8_t*)0x7fff001fee0e = t499;
    *(uint8_t*)0x7fff001fee0d = t500;
    *(uint8_t*)0x7fff001fee0c = t501;
    *(uint8_t*)0x7fff001fee0b = t502;
    *(uint8_t*)0x7fff001fee0a = t503;
    *(uint8_t*)0x7fff001fee09 = t504;
    *(uint64_t*)0x7fff001fee08 = v3366;

    // 0x18060833f: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t505;
    *(uint8_t*)0x7fff001fed2e = t506;
    *(uint8_t*)0x7fff001fed2d = t507;
    *(uint8_t*)0x7fff001fed2c = t508;
    *(uint8_t*)0x7fff001fed2b = t509;
    *(uint8_t*)0x7fff001fed2a = t510;
    *(uint8_t*)0x7fff001fed29 = t511;
    *(uint64_t*)0x7fff001fed28 = v3379;

    // 0x18060834e: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t512;
    *(uint8_t*)0x7fff001fed96 = t513;
    *(uint8_t*)0x7fff001fed95 = t514;
    *(uint8_t*)0x7fff001fed94 = t515;
    *(uint8_t*)0x7fff001fed93 = t516;
    *(uint8_t*)0x7fff001fed92 = t517;
    *(uint8_t*)0x7fff001fed91 = t518;
    *(uint64_t*)0x7fff001fed90 = v3392;

    // 0x180608359: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3405;

    // 0x180608383: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806083a1: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3216;

    // 0x1806083ad: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3531;

    // 0x1806083c2: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3546;

    // 0x180608440: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3575;

    // 0x180608476: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3671;

    // 0x18060847d: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1806084a9: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t519;
    *(uint8_t*)0x7fff001fed7e = t520;
    *(uint8_t*)0x7fff001fed7d = t521;
    *(uint8_t*)0x7fff001fed7c = t522;
    *(uint8_t*)0x7fff001fed7b = t523;
    *(uint8_t*)0x7fff001fed7a = t524;
    *(uint8_t*)0x7fff001fed79 = t525;
    *(uint64_t*)0x7fff001fed78 = v3809;

    // 0x1806084f3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060852e: cmp rcx, rdi
    *(bytes<0>*)<sym> = v3951;

    // 0x18060857a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3929;

    // 0x18060865b: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4301;

    // 0x1806086b0: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806086c2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t526;
    *(uint8_t*)0x7fff001fed86 = t527;
    *(uint8_t*)0x7fff001fed85 = t528;
    *(uint8_t*)0x7fff001fed84 = t529;
    *(uint8_t*)0x7fff001fed83 = t530;
    *(uint8_t*)0x7fff001fed82 = t531;
    *(uint8_t*)0x7fff001fed81 = t532;
    *(uint64_t*)0x7fff001fed80 = v4423;

    // 0x1806086e6: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806086f3: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4476;

    // 0x180608711: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4525;

    // 0x180608815: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v4073;

    // 0x180608820: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180608828: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180608982: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5304;

    // 0x180608999: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5333;

    // 0x1806089e7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x38f0ef2f261ff0d;

    // 0x180608a19: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v5490;

    // 0x180608ab2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5679;

    // 0x180608ac7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x559788cee90b9395;

    // 0x180608b07: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb10e2d08b8885f16;

    // 0x180608b49: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5c586d8b4ac5a92d;

    // 0x180608b95: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fed6f = t533;
    *(uint8_t*)0x7fff001fed6e = t534;
    *(uint8_t*)0x7fff001fed6d = t535;
    *(uint8_t*)0x7fff001fed6c = t536;
    *(uint8_t*)0x7fff001fed6b = t537;
    *(uint8_t*)0x7fff001fed6a = t538;
    *(uint8_t*)0x7fff001fed69 = t539;
    *(uint64_t*)0x7fff001fed68 = v5912;

    // 0x180608c73: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6190;

    // 0x180608ca6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6259;

    // 0x180608db3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xda0fa5e81ebc5443;

    // 0x180608def: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6639;

    // 0x180608dfd: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v6668;

    // 0x180608e88: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6871;

    // 0x180608edb: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180608ee2: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180608f0d: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v6961;

    // 0x180608f2c: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180608f39: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180608f43: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180608fb7: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v7315;

    // 0x180608fbb: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v6724;

    // 0x180609017: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18060902f: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180609032: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x2;

    // 0x18060904a: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180609109: cmp dword ptr [rbp - 0x48], r8d
    *(bytes<0>*)<sym> = 0xf91b9398;

    // 0x180609125: cmp dword ptr [rbp - 0x18], r14d
    *(bytes<0>*)<sym> = 0xfbea4ae9;

    // 0x18060913f: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7847;

    // 0x18060914a: mov qword ptr [rsi], r11
    *(uint64_t*)0x7fff001fee40 = v7847;

    // 0x18060914d: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t540;
    *(uint8_t*)0x7fff001fee4e = t541;
    *(uint8_t*)0x7fff001fee4d = t542;
    *(uint8_t*)0x7fff001fee4c = t543;
    *(uint8_t*)0x7fff001fee4b = t544;
    *(uint8_t*)0x7fff001fee4a = t545;
    *(uint8_t*)0x7fff001fee49 = t546;
    *(uint64_t*)0x7fff001fee48 = v7266;

    // 0x180609151: mov qword ptr [rsi + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t547;
    *(uint8_t*)0x7fff001fee7e = t548;
    *(uint8_t*)0x7fff001fee7d = t549;
    *(uint8_t*)0x7fff001fee7c = t550;
    *(uint8_t*)0x7fff001fee7b = t551;
    *(uint8_t*)0x7fff001fee7a = t552;
    *(uint8_t*)0x7fff001fee79 = t553;
    *(uint64_t*)0x7fff001fee78 = v7439;

    // 0x180609155: mov qword ptr [rsi + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t554;
    *(uint8_t*)0x7fff001feebe = t555;
    *(uint8_t*)0x7fff001feebd = t556;
    *(uint8_t*)0x7fff001feebc = t557;
    *(uint8_t*)0x7fff001feebb = t558;
    *(uint8_t*)0x7fff001feeba = t559;
    *(uint8_t*)0x7fff001feeb9 = t560;
    *(uint64_t*)0x7fff001feeb8 = v7400;

    // 0x18060915f: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x415b517;

    // 0x1806091ac: mov qword ptr [rsi + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v8014;

    // 0x1806091ef: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t561;
    *(uint8_t*)0x7fff001fef0e = t562;
    *(uint8_t*)0x7fff001fef0d = t563;
    *(uint8_t*)0x7fff001fef0c = t564;
    *(uint8_t*)0x7fff001fef0b = t565;
    *(uint8_t*)0x7fff001fef0a = t566;
    *(uint8_t*)0x7fff001fef09 = t567;
    *(uint64_t*)0x7fff001fef08 = v8103;

    // 0x18060920b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t568;
    *(uint8_t*)0x7fff001fef66 = t569;
    *(uint8_t*)0x7fff001fef65 = t570;
    *(uint8_t*)0x7fff001fef64 = t571;
    *(uint8_t*)0x7fff001fef63 = t572;
    *(uint8_t*)0x7fff001fef62 = t573;
    *(uint8_t*)0x7fff001fef61 = t574;
    *(uint64_t*)0x7fff001fef60 = v8138;

    // 0x1806092e2: mov qword ptr [r12 + 0x170], r13
    *(uint64_t*)0x7fff001fefb0 = v8367;

    // 0x180609315: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8434;

    // 0x180609327: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8453;

    // 0x18060932f: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8230;

    // 0x1803bc497: call 0x1801247b3
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1803bc49c;

    // 0x1801247b3: push r14
    *(uint8_t*)0x7fff001feff7 = t575;
    *(uint8_t*)0x7fff001feff6 = t576;
    *(uint8_t*)0x7fff001feff5 = t577;
    *(uint8_t*)0x7fff001feff4 = t578;
    *(uint8_t*)0x7fff001feff3 = t579;
    *(uint8_t*)0x7fff001feff2 = t580;
    *(uint8_t*)0x7fff001feff1 = t581;
    *(uint64_t*)0x7fff001feff0 = v8620;

    // 0x1801247b5: push rsi
    *(uint8_t*)0x7fff001fefef = t582;
    *(uint8_t*)0x7fff001fefee = t583;
    *(uint8_t*)0x7fff001fefed = t584;
    *(uint8_t*)0x7fff001fefec = t585;
    *(uint8_t*)0x7fff001fefeb = t586;
    *(uint8_t*)0x7fff001fefea = t587;
    *(uint8_t*)0x7fff001fefe9 = t588;
    *(uint64_t*)0x7fff001fefe8 = v8636;

    // 0x1801247b6: push rdi
    *(uint8_t*)0x7fff001fefe7 = t589;
    *(uint8_t*)0x7fff001fefe6 = t590;
    *(uint8_t*)0x7fff001fefe5 = t591;
    *(uint8_t*)0x7fff001fefe4 = t592;
    *(uint8_t*)0x7fff001fefe3 = t593;
    *(uint8_t*)0x7fff001fefe2 = t594;
    *(uint8_t*)0x7fff001fefe1 = t595;
    *(uint64_t*)0x7fff001fefe0 = v8594;

    // 0x1801247b7: push rbp
    *(uint8_t*)0x7fff001fefdf = t596;
    *(uint8_t*)0x7fff001fefde = t597;
    *(uint8_t*)0x7fff001fefdd = t598;
    *(uint8_t*)0x7fff001fefdc = t599;
    *(uint8_t*)0x7fff001fefdb = t600;
    *(uint8_t*)0x7fff001fefda = t601;
    *(uint8_t*)0x7fff001fefd9 = t602;
    *(uint64_t*)0x7fff001fefd8 = v8650;

    // 0x1801247b8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t603;
    *(uint8_t*)0x7fff001fefd6 = t604;
    *(uint8_t*)0x7fff001fefd5 = t605;
    *(uint8_t*)0x7fff001fefd4 = t606;
    *(uint8_t*)0x7fff001fefd3 = t607;
    *(uint8_t*)0x7fff001fefd2 = t608;
    *(uint8_t*)0x7fff001fefd1 = t609;
    *(uint64_t*)0x7fff001fefd0 = v8628;

    // 0x1801247de: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1803bc4a4: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1803bc4a9;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t610;
    *(uint8_t*)0x7fff001fee4e = t611;
    *(uint8_t*)0x7fff001fee4d = t612;
    *(uint8_t*)0x7fff001fee4c = t613;
    *(uint8_t*)0x7fff001fee4b = t614;
    *(uint8_t*)0x7fff001fee4a = t615;
    *(uint8_t*)0x7fff001fee49 = t616;
    *(uint64_t*)0x7fff001fee48 = v8789;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8775;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8849;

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
    *(uint8_t*)0x7fff001fee7f = t617;
    *(uint8_t*)0x7fff001fee7e = t618;
    *(uint8_t*)0x7fff001fee7d = t619;
    *(uint8_t*)0x7fff001fee7c = t620;
    *(uint8_t*)0x7fff001fee7b = t621;
    *(uint8_t*)0x7fff001fee7a = t622;
    *(uint8_t*)0x7fff001fee79 = t623;
    *(uint64_t*)0x7fff001fee78 = v8600;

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
    *(uint64_t*)0x7fff001fee28 = v8863;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t624;
    *(uint8_t*)0x7fff001fee26 = t625;
    *(uint8_t*)0x7fff001fee25 = t626;
    *(uint8_t*)0x7fff001fee24 = t627;
    *(uint8_t*)0x7fff001fee23 = t628;
    *(uint8_t*)0x7fff001fee22 = t629;
    *(uint8_t*)0x7fff001fee21 = t630;
    *(uint64_t*)0x7fff001fee20 = v8783;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8974;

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
    *(uint8_t*)0x7fff001feebf = t631;
    *(uint8_t*)0x7fff001feebe = t632;
    *(uint8_t*)0x7fff001feebd = t633;
    *(uint8_t*)0x7fff001feebc = t634;
    *(uint8_t*)0x7fff001feebb = t635;
    *(uint8_t*)0x7fff001feeba = t636;
    *(uint8_t*)0x7fff001feeb9 = t637;
    *(uint64_t*)0x7fff001feeb8 = v8753;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8610;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t638;
    *(uint8_t*)0x7fff001feece = t639;
    *(uint8_t*)0x7fff001feecd = t640;
    *(uint8_t*)0x7fff001feecc = t641;
    *(uint8_t*)0x7fff001feecb = t642;
    *(uint8_t*)0x7fff001feeca = t643;
    *(uint8_t*)0x7fff001feec9 = t644;
    *(uint64_t*)0x7fff001feec8 = v8738;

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
    *(uint8_t*)0x7fff001feee7 = t645;
    *(uint8_t*)0x7fff001feee6 = t646;
    *(uint8_t*)0x7fff001feee5 = t647;
    *(uint8_t*)0x7fff001feee4 = t648;
    *(uint8_t*)0x7fff001feee3 = t649;
    *(uint8_t*)0x7fff001feee2 = t650;
    *(uint8_t*)0x7fff001feee1 = t651;
    *(uint64_t*)0x7fff001feee0 = v8616;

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
    *(uint8_t*)0x7fff001feeff = t652;
    *(uint8_t*)0x7fff001feefe = t653;
    *(uint8_t*)0x7fff001feefd = t654;
    *(uint8_t*)0x7fff001feefc = t655;
    *(uint8_t*)0x7fff001feefb = t656;
    *(uint8_t*)0x7fff001feefa = t657;
    *(uint8_t*)0x7fff001feef9 = t658;
    *(uint64_t*)0x7fff001feef8 = v8795;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8990;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9138;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t659;
    *(uint8_t*)0x7fff001fef0e = t660;
    *(uint8_t*)0x7fff001fef0d = t661;
    *(uint8_t*)0x7fff001fef0c = t662;
    *(uint8_t*)0x7fff001fef0b = t663;
    *(uint8_t*)0x7fff001fef0a = t664;
    *(uint8_t*)0x7fff001fef09 = t665;
    *(uint64_t*)0x7fff001fef08 = v8622;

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
    *(uint8_t*)0x7fff001fef37 = t666;
    *(uint8_t*)0x7fff001fef36 = t667;
    *(uint8_t*)0x7fff001fef35 = t668;
    *(uint8_t*)0x7fff001fef34 = t669;
    *(uint8_t*)0x7fff001fef33 = t670;
    *(uint8_t*)0x7fff001fef32 = t671;
    *(uint8_t*)0x7fff001fef31 = t672;
    *(uint64_t*)0x7fff001fef30 = v8987;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8630;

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
    *(uint8_t*)0x7fff001fef67 = t673;
    *(uint8_t*)0x7fff001fef66 = t674;
    *(uint8_t*)0x7fff001fef65 = t675;
    *(uint8_t*)0x7fff001fef64 = t676;
    *(uint8_t*)0x7fff001fef63 = t677;
    *(uint8_t*)0x7fff001fef62 = t678;
    *(uint8_t*)0x7fff001fef61 = t679;
    *(uint64_t*)0x7fff001fef60 = v8792;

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
    *(uint8_t*)0x7fff001fef7f = t680;
    *(uint8_t*)0x7fff001fef7e = t681;
    *(uint8_t*)0x7fff001fef7d = t682;
    *(uint8_t*)0x7fff001fef7c = t683;
    *(uint8_t*)0x7fff001fef7b = t684;
    *(uint8_t*)0x7fff001fef7a = t685;
    *(uint8_t*)0x7fff001fef79 = t686;
    *(uint64_t*)0x7fff001fef78 = v8640;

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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint64_t*)0x7fff001fefb0 = v9151;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t687;
    *(uint8_t*)0x7fff001fefbe = t688;
    *(uint8_t*)0x7fff001fefbd = t689;
    *(uint8_t*)0x7fff001fefbc = t690;
    *(uint8_t*)0x7fff001fefbb = t691;
    *(uint8_t*)0x7fff001fefba = t692;
    *(uint8_t*)0x7fff001fefb9 = t693;
    *(uint64_t*)0x7fff001fefb8 = v8786;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x94;
    *(uint8_t*)0x7fff001fefd6 = 0xd0;
    *(uint8_t*)0x7fff001fefd5 = 0x49;
    *(uint8_t*)0x7fff001fefd4 = 0xbb;
    *(uint8_t*)0x7fff001fefd3 = 0x13;
    *(uint8_t*)0x7fff001fefd2 = 0x31;
    *(uint8_t*)0x7fff001fefd1 = 0x11;
    *(uint64_t*)0x7fff001fefd0 = v8734;

    // 0x1803bc4b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9417;

    // 0x180bdb43e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9450;

    // 0x180bdb44c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9469;

    // 0x180bdb45e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9482;

    // 0x180bdb470: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9495;

    // 0x180bdb485: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v9510;

    // 0x18174a5f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t687;
    *(uint8_t*)0x7fff001fee36 = t688;
    *(uint8_t*)0x7fff001fee35 = t689;
    *(uint8_t*)0x7fff001fee34 = t690;
    *(uint8_t*)0x7fff001fee33 = t691;
    *(uint8_t*)0x7fff001fee32 = t692;
    *(uint8_t*)0x7fff001fee31 = t693;
    *(uint64_t*)0x7fff001fee30 = v8786;

    // 0x18174a608: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v9571;

    // 0x18174a630: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1702f6cfe36c29a9;

    // 0x18174a636: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v9612;

    // 0x18174a649: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1702f6cfe36c29aa;

    // 0x18174a6a4: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t694;
    *(uint8_t*)0x7fff001fedee = t695;
    *(uint8_t*)0x7fff001feded = t696;
    *(uint8_t*)0x7fff001fedec = t697;
    *(uint8_t*)0x7fff001fedeb = t698;
    *(uint8_t*)0x7fff001fedea = t699;
    *(uint8_t*)0x7fff001fede9 = t700;
    *(uint64_t*)0x7fff001fede8 = v9644;

    // 0x18174a6ab: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t701;
    *(uint8_t*)0x7fff001fee26 = t702;
    *(uint8_t*)0x7fff001fee25 = t703;
    *(uint8_t*)0x7fff001fee24 = t704;
    *(uint8_t*)0x7fff001fee23 = t705;
    *(uint8_t*)0x7fff001fee22 = t706;
    *(uint8_t*)0x7fff001fee21 = t707;
    *(uint64_t*)0x7fff001fee20 = v9741;

    // 0x18174a71f: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v9873;

    // 0x18174a7e6: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t708;
    *(uint8_t*)0x7fff001fed46 = t709;
    *(uint8_t*)0x7fff001fed45 = t710;
    *(uint8_t*)0x7fff001fed44 = t711;
    *(uint8_t*)0x7fff001fed43 = t712;
    *(uint8_t*)0x7fff001fed42 = t713;
    *(uint8_t*)0x7fff001fed41 = t714;
    *(uint64_t*)0x7fff001fed40 = v10102;

    // 0x18174a803: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t715;
    *(uint8_t*)0x7fff001fed36 = t716;
    *(uint8_t*)0x7fff001fed35 = t717;
    *(uint8_t*)0x7fff001fed34 = t718;
    *(uint8_t*)0x7fff001fed33 = t719;
    *(uint8_t*)0x7fff001fed32 = t720;
    *(uint8_t*)0x7fff001fed31 = t721;
    *(uint64_t*)0x7fff001fed30 = v10127;

    // 0x18174a812: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t722;
    *(uint8_t*)0x7fff001fed2e = t723;
    *(uint8_t*)0x7fff001fed2d = t724;
    *(uint8_t*)0x7fff001fed2c = t725;
    *(uint8_t*)0x7fff001fed2b = t726;
    *(uint8_t*)0x7fff001fed2a = t727;
    *(uint8_t*)0x7fff001fed29 = t728;
    *(uint64_t*)0x7fff001fed28 = v10146;

    // 0x18174a86a: cmp r10, rcx
    *(bytes<0>*)<sym> = t729;

    // 0x18174a875: and ecx, ebx
    *(bytes<0>*)<sym> = t730;

    // 0x18174a87a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t731;
    *(uint8_t*)0x7fff001fed26 = t732;
    *(uint8_t*)0x7fff001fed25 = t733;
    *(uint8_t*)0x7fff001fed24 = t734;
    *(uint8_t*)0x7fff001fed23 = t735;
    *(uint8_t*)0x7fff001fed22 = t736;
    *(uint8_t*)0x7fff001fed21 = t737;
    *(uint64_t*)0x7fff001fed20 = v10270;

    // 0x18174a8e2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10398;

    // 0x18174a90c: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v10453;

    // 0x18174a956: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v10540;

    // 0x18174a9a8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174a9af: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v10653;

    // 0x18174a9e8: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v10710;

    // 0x18174a9f6: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v10741;

    // 0x18174aac7: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t738;
    *(uint8_t*)0x7fff001fee2e = t739;
    *(uint8_t*)0x7fff001fee2d = t740;
    *(uint8_t*)0x7fff001fee2c = t741;
    *(uint8_t*)0x7fff001fee2b = t742;
    *(uint8_t*)0x7fff001fee2a = t743;
    *(uint8_t*)0x7fff001fee29 = t744;
    *(uint64_t*)0x7fff001fee28 = v9811;

    // 0x18174ab30: and r10d, eax
    *(bytes<0>*)<sym> = t745;

    // 0x18174ab33: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t746;
    *(uint8_t*)0x7fff001fee1e = t747;
    *(uint8_t*)0x7fff001fee1d = t748;
    *(uint8_t*)0x7fff001fee1c = t749;
    *(uint8_t*)0x7fff001fee1b = t750;
    *(uint8_t*)0x7fff001fee1a = t751;
    *(uint8_t*)0x7fff001fee19 = t752;
    *(uint64_t*)0x7fff001fee18 = v11120;

    // 0x18174ab67: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd2aeb3a03a89001d;

    // 0x18174ab6d: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v11205;

    // 0x18174ab7e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd2aeb3a03a89001e;

    // 0x18174ab81: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v9584;

    // 0x18174abfc: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t753;
    *(uint8_t*)0x7fff001fedce = t754;
    *(uint8_t*)0x7fff001fedcd = t755;
    *(uint8_t*)0x7fff001fedcc = t756;
    *(uint8_t*)0x7fff001fedcb = t757;
    *(uint8_t*)0x7fff001fedca = t758;
    *(uint8_t*)0x7fff001fedc9 = t759;
    *(uint64_t*)0x7fff001fedc8 = v11186;

    // 0x18174ac00: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t760;
    *(uint8_t*)0x7fff001fedd6 = t761;
    *(uint8_t*)0x7fff001fedd5 = t762;
    *(uint8_t*)0x7fff001fedd4 = t763;
    *(uint8_t*)0x7fff001fedd3 = t764;
    *(uint8_t*)0x7fff001fedd2 = t765;
    *(uint8_t*)0x7fff001fedd1 = t766;
    *(uint64_t*)0x7fff001fedd0 = v11156;

    // 0x18174ac04: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v9413;

    // 0x18174ac18: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11405;

    // 0x18174ac23: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v11418;

    // 0x18174ac3c: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v11458;

    // 0x18174ac84: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v11545;

    // 0x18174acd0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x46eb3d1cfc3484b8;

    // 0x18174ace7: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v11657;

    // 0x18174ad1a: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v11726;

    // 0x18174adf8: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v11296;

    // 0x18174ae31: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x312cb470ac5bb1ae;

    // 0x18174ae3c: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v12075;

    // 0x18174ae45: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v12088;

    // 0x18174ae59: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v12103;

    // 0x18174ae65: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t767;
    *(uint8_t*)0x7fff001feda6 = t768;
    *(uint8_t*)0x7fff001feda5 = t769;
    *(uint8_t*)0x7fff001feda4 = t770;
    *(uint8_t*)0x7fff001feda3 = t771;
    *(uint8_t*)0x7fff001feda2 = t772;
    *(uint8_t*)0x7fff001feda1 = t773;
    *(uint64_t*)0x7fff001feda0 = v12116;

    // 0x18174ae74: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v12129;

    // 0x18174ae83: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v12142;

    // 0x18174af0d: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v12205;

    // 0x18174af18: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t774;
    *(uint8_t*)0x7fff001fee26 = t775;
    *(uint8_t*)0x7fff001fee25 = t776;
    *(uint8_t*)0x7fff001fee24 = t777;
    *(uint8_t*)0x7fff001fee23 = t778;
    *(uint8_t*)0x7fff001fee22 = t779;
    *(uint8_t*)0x7fff001fee21 = t780;
    *(uint64_t*)0x7fff001fee20 = v12325;

    // 0x18174af1c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t774;
    *(uint8_t*)0x7fff001fee46 = t775;
    *(uint8_t*)0x7fff001fee45 = t776;
    *(uint8_t*)0x7fff001fee44 = t777;
    *(uint8_t*)0x7fff001fee43 = t778;
    *(uint8_t*)0x7fff001fee42 = t779;
    *(uint8_t*)0x7fff001fee41 = t780;
    *(uint64_t*)0x7fff001fee40 = v12325;

    // 0x18174af2e: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v12367;

    // 0x18174af4f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t781;
    *(uint8_t*)0x7fff001fee4e = t782;
    *(uint8_t*)0x7fff001fee4d = t783;
    *(uint8_t*)0x7fff001fee4c = t784;
    *(uint8_t*)0x7fff001fee4b = t785;
    *(uint8_t*)0x7fff001fee4a = t786;
    *(uint8_t*)0x7fff001fee49 = t787;
    *(uint64_t*)0x7fff001fee48 = v12419;

    // 0x18174af87: mov qword ptr [rdi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t788;
    *(uint8_t*)0x7fff001fee7e = t789;
    *(uint8_t*)0x7fff001fee7d = t790;
    *(uint8_t*)0x7fff001fee7c = t791;
    *(uint8_t*)0x7fff001fee7b = t792;
    *(uint8_t*)0x7fff001fee7a = t793;
    *(uint8_t*)0x7fff001fee79 = t794;
    *(uint64_t*)0x7fff001fee78 = v12483;

    // 0x18174afda: cmp r10, r13
    *(bytes<0>*)<sym> = v12557;

    // 0x18174afe4: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174b006: mov qword ptr [r9 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t795;
    *(uint8_t*)0x7fff001feebe = t796;
    *(uint8_t*)0x7fff001feebd = t797;
    *(uint8_t*)0x7fff001feebc = t798;
    *(uint8_t*)0x7fff001feebb = t799;
    *(uint8_t*)0x7fff001feeba = t800;
    *(uint8_t*)0x7fff001feeb9 = t801;
    *(uint64_t*)0x7fff001feeb8 = v12660;

    // 0x18174b043: mov qword ptr [r9 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t802;
    *(uint8_t*)0x7fff001feec6 = t803;
    *(uint8_t*)0x7fff001feec5 = t804;
    *(uint8_t*)0x7fff001feec4 = t805;
    *(uint8_t*)0x7fff001feec3 = t806;
    *(uint8_t*)0x7fff001feec2 = t807;
    *(uint8_t*)0x7fff001feec1 = t808;
    *(uint64_t*)0x7fff001feec0 = v12726;

    // 0x18174b0aa: mov qword ptr [r11 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t809;
    *(uint8_t*)0x7fff001feee6 = t810;
    *(uint8_t*)0x7fff001feee5 = t811;
    *(uint8_t*)0x7fff001feee4 = t812;
    *(uint8_t*)0x7fff001feee3 = t813;
    *(uint8_t*)0x7fff001feee2 = t814;
    *(uint8_t*)0x7fff001feee1 = t815;
    *(uint64_t*)0x7fff001feee0 = v12816;

    // 0x18174b0c2: mov qword ptr [r11 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t816;
    *(uint8_t*)0x7fff001fef66 = t817;
    *(uint8_t*)0x7fff001fef65 = t818;
    *(uint8_t*)0x7fff001fef64 = t819;
    *(uint8_t*)0x7fff001fef63 = t820;
    *(uint8_t*)0x7fff001fef62 = t821;
    *(uint8_t*)0x7fff001fef61 = t822;
    *(uint64_t*)0x7fff001fef60 = v12849;

    // 0x18174b0f5: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t823;
    *(uint8_t*)0x7fff001fef7e = t824;
    *(uint8_t*)0x7fff001fef7d = t825;
    *(uint8_t*)0x7fff001fef7c = t826;
    *(uint8_t*)0x7fff001fef7b = t827;
    *(uint8_t*)0x7fff001fef7a = t828;
    *(uint8_t*)0x7fff001fef79 = t829;
    *(uint64_t*)0x7fff001fef78 = v12904;

    // 0x18174b12d: mov qword ptr [r12 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v12969;

    // 0x18174b1c6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13131;

    // 0x18174b22a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13240;

    // 0x18174b277: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x19;
    *(uint8_t*)0x7fff001fefee = 0x91;
    *(uint8_t*)0x7fff001fefed = 0x51;
    *(uint8_t*)0x7fff001fefec = 0xd9;
    *(uint8_t*)0x7fff001fefeb = 0xbe;
    *(uint8_t*)0x7fff001fefea = 0x5;
    *(uint8_t*)0x7fff001fefe9 = 0x9c;
    *(uint64_t*)0x7fff001fefe8 = v13325;

    // 0x18174b2b0: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0xa3;
    *(uint8_t*)0x7fff001feff6 = 0x37;
    *(uint8_t*)0x7fff001feff5 = 0x10;
    *(uint8_t*)0x7fff001feff4 = 0xad;
    *(uint8_t*)0x7fff001feff3 = 0x6a;
    *(uint8_t*)0x7fff001feff2 = 0x8e;
    *(uint8_t*)0x7fff001feff1 = 0x59;
    *(uint64_t*)0x7fff001feff0 = v13388;

    // 0x18145d9e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t830;
    *(uint8_t*)0x7fff001fee36 = t831;
    *(uint8_t*)0x7fff001fee35 = t832;
    *(uint8_t*)0x7fff001fee34 = t833;
    *(uint8_t*)0x7fff001fee33 = t834;
    *(uint8_t*)0x7fff001fee32 = t835;
    *(uint8_t*)0x7fff001fee31 = t836;
    *(uint64_t*)0x7fff001fee30 = v13597;

    // 0x18145d9f2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t837;
    *(uint8_t*)0x7fff001fed6e = t838;
    *(uint8_t*)0x7fff001fed6d = t839;
    *(uint8_t*)0x7fff001fed6c = t840;
    *(uint8_t*)0x7fff001fed6b = t841;
    *(uint8_t*)0x7fff001fed6a = t842;
    *(uint8_t*)0x7fff001fed69 = t843;
    *(uint64_t*)0x7fff001fed68 = v13624;

    // 0x18145d9fe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t844;
    *(uint8_t*)0x7fff001fedde = t845;
    *(uint8_t*)0x7fff001feddd = t846;
    *(uint8_t*)0x7fff001feddc = t847;
    *(uint8_t*)0x7fff001feddb = t848;
    *(uint8_t*)0x7fff001fedda = t849;
    *(uint8_t*)0x7fff001fedd9 = t850;
    *(uint64_t*)0x7fff001fedd8 = v13637;

    // 0x18145da23: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf0712ba3c2d64898;

    // 0x18145da2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v13678;

    // 0x18145da49: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t851;
    *(uint8_t*)0x7fff001fedfe = t852;
    *(uint8_t*)0x7fff001fedfd = t853;
    *(uint8_t*)0x7fff001fedfc = t854;
    *(uint8_t*)0x7fff001fedfb = t855;
    *(uint8_t*)0x7fff001fedfa = t856;
    *(uint8_t*)0x7fff001fedf9 = t857;
    *(uint64_t*)0x7fff001fedf8 = v13699;

    // 0x18145da5e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t858;
    *(uint8_t*)0x7fff001fee1e = t859;
    *(uint8_t*)0x7fff001fee1d = t860;
    *(uint8_t*)0x7fff001fee1c = t861;
    *(uint8_t*)0x7fff001fee1b = t862;
    *(uint8_t*)0x7fff001fee1a = t863;
    *(uint8_t*)0x7fff001fee19 = t864;
    *(uint64_t*)0x7fff001fee18 = v13728;

    // 0x18145da62: cmp rcx, rsi
    *(bytes<0>*)<sym> = t865;

    // 0x18145da65: mov edx, edi
    *(bytes<0>*)<sym> = t866;

    // 0x18145da67: adc edx, 0
    *(bytes<0>*)<sym> = t867;

    // 0x18145da82: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v13792;

    // 0x18145da95: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t868;
    *(uint8_t*)0x7fff001fed26 = t869;
    *(uint8_t*)0x7fff001fed25 = t870;
    *(uint8_t*)0x7fff001fed24 = t871;
    *(uint8_t*)0x7fff001fed23 = t872;
    *(uint8_t*)0x7fff001fed22 = t873;
    *(uint8_t*)0x7fff001fed21 = t874;
    *(uint64_t*)0x7fff001fed20 = v13820;

    // 0x18145daab: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t875;
    *(uint8_t*)0x7fff001fed1e = t876;
    *(uint8_t*)0x7fff001fed1d = t877;
    *(uint8_t*)0x7fff001fed1c = t878;
    *(uint8_t*)0x7fff001fed1b = t879;
    *(uint8_t*)0x7fff001fed1a = t880;
    *(uint8_t*)0x7fff001fed19 = t881;
    *(uint64_t*)0x7fff001fed18 = v13845;

    // 0x18145daba: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t882;
    *(uint8_t*)0x7fff001fed16 = t883;
    *(uint8_t*)0x7fff001fed15 = t884;
    *(uint8_t*)0x7fff001fed14 = t885;
    *(uint8_t*)0x7fff001fed13 = t886;
    *(uint8_t*)0x7fff001fed12 = t887;
    *(uint8_t*)0x7fff001fed11 = t888;
    *(uint64_t*)0x7fff001fed10 = v13858;

    // 0x18145dac9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t889;
    *(uint8_t*)0x7fff001fed0e = t890;
    *(uint8_t*)0x7fff001fed0d = t891;
    *(uint8_t*)0x7fff001fed0c = t892;
    *(uint8_t*)0x7fff001fed0b = t893;
    *(uint8_t*)0x7fff001fed0a = t894;
    *(uint8_t*)0x7fff001fed09 = t895;
    *(uint64_t*)0x7fff001fed08 = v13871;

    // 0x18145dad8: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v13884;

    // 0x18145dbda: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v13650;

    // 0x18145dbee: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t896;
    *(uint8_t*)0x7fff001fee06 = t897;
    *(uint8_t*)0x7fff001fee05 = t898;
    *(uint8_t*)0x7fff001fee04 = t899;
    *(uint8_t*)0x7fff001fee03 = t900;
    *(uint8_t*)0x7fff001fee02 = t901;
    *(uint8_t*)0x7fff001fee01 = t902;
    *(uint64_t*)0x7fff001fee00 = v13693;

    // 0x18145dbf2: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t903;
    *(uint8_t*)0x7fff001fedc6 = t904;
    *(uint8_t*)0x7fff001fedc5 = t905;
    *(uint8_t*)0x7fff001fedc4 = t906;
    *(uint8_t*)0x7fff001fedc3 = t907;
    *(uint8_t*)0x7fff001fedc2 = t908;
    *(uint8_t*)0x7fff001fedc1 = t909;
    *(uint64_t*)0x7fff001fedc0 = v14184;

    // 0x18145dc11: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14235;

    // 0x18145dc25: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v14257;

    // 0x18145dc2f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v14277;

    // 0x18145dc44: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18145dc4d: cmp rdx, rcx
    *(bytes<0>*)<sym> = v14315;

    // 0x18145dc7f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v14449;

    // 0x18145dc9f: cmp rax, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t910;

    // 0x18145dca7: adc ebx, 0
    *(bytes<0>*)<sym> = t911;

    // 0x18145ddb1: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v14794;

    // 0x18145ddbe: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v14818;

    // 0x18145ddc9: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v14838;

    // 0x18145ddd8: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18145dde1: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18145dde7: cmp rdx, r8
    *(bytes<0>*)<sym> = v14866;

    // 0x18145de20: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15009;

    // 0x18145de4a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v15072;

    // 0x18145de51: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v12868;

    // 0x18145de79: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xffffffc17fffb669;

    // 0x18145de89: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v15147;

    // 0x18145decb: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v15241;

    // 0x18145df31: cmp r9, rdi
    *(bytes<0>*)<sym> = v15197;

    // 0x18145df5c: cmp r14, rdi
    *(bytes<0>*)<sym> = v15315;

    // 0x18145df62: cmp rbx, r14
    *(bytes<0>*)<sym> = v15322;

    // 0x18145df73: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v15508;

    // 0x18145df93: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v15500;

    // 0x18145dfa0: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v15558;

    // 0x18145dfb5: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v15589;

    // 0x18145dfc3: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v15530;

    // 0x18145dfca: cmp r13, rsi
    *(bytes<0>*)<sym> = v15500;

    // 0x18145dfd1: mov dword ptr [rbp - 0xa4], edi
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x18145dfd7: cmp rdx, rsi
    *(bytes<0>*)<sym> = v15565;

    // 0x18145dfde: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v15666;

    // 0x18145e0f3: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v16029;

    // 0x18145e132: cmp eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0xeffff6cd;

    // 0x18145e243: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v16177;

    // 0x18145e253: cmp rdx, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v16435;

    // 0x18145e272: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v16486;

    // 0x18145e279: cmp rdx, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = v16486;

    // 0x18145e284: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v16514;

    // 0x18145e306: cmp rdi, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t912;

    // 0x18145e30e: adc r8d, 0
    *(bytes<0>*)<sym> = t913;

    // 0x18145e3ed: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v16989;

    // 0x18145e3fe: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v16849;

    // 0x18145e470: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v17147;

    // 0x18145e483: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v17181;

    // 0x18145e495: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t914;
    *(uint8_t*)0x7fff001fee06 = t915;
    *(uint8_t*)0x7fff001fee05 = t916;
    *(uint8_t*)0x7fff001fee04 = t917;
    *(uint8_t*)0x7fff001fee03 = t918;
    *(uint8_t*)0x7fff001fee02 = t919;
    *(uint8_t*)0x7fff001fee01 = t920;
    *(uint64_t*)0x7fff001fee00 = v17200;

    // 0x18145e4b1: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v17241;

    // 0x18145e4bb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v17266;

    // 0x18145e4c5: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17281;

    // 0x18145e5a0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v17529;

    // 0x18145e5f0: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbbf2c3f6615d44bc;

    // 0x18145e640: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v17709;

    // 0x18145e681: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v17691;

    // 0x18145e68b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t921;
    *(uint8_t*)0x7fff001fee0e = t922;
    *(uint8_t*)0x7fff001fee0d = t923;
    *(uint8_t*)0x7fff001fee0c = t924;
    *(uint8_t*)0x7fff001fee0b = t925;
    *(uint8_t*)0x7fff001fee0a = t926;
    *(uint8_t*)0x7fff001fee09 = t927;
    *(uint64_t*)0x7fff001fee08 = v17828;

    // 0x18145e69e: cmp rax, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x18145e6b6: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7fffb7ff;

    // 0x18145e6d5: cmp qword ptr [rbp - 0xd0], 0
    *(bytes<0>*)<sym> = v17147;

    // 0x18145e6e6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v17963;

    // 0x18145e71b: cmp r9, r10
    *(bytes<0>*)<sym> = 0x7fffb669;

    // 0x18145e721: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x7fffb7ff;

    // 0x18145e754: cmp r8, r10
    *(bytes<0>*)<sym> = 0x7fffb669;

    // 0x18145e768: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7fffb7ff;

    // 0x18145e787: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x7fffb7ff;

    // 0x18145e7c4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v18356;

    // 0x18145e820: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xfffffffd5ddfd3be;

    // 0x18145e829: cmp r8, r9
    *(bytes<0>*)<sym> = 0x3d1101fb7;

    // 0x18145e837: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t928;
    *(uint8_t*)0x7fff001fee46 = t929;
    *(uint8_t*)0x7fff001fee45 = t930;
    *(uint8_t*)0x7fff001fee44 = t931;
    *(uint8_t*)0x7fff001fee43 = t932;
    *(uint8_t*)0x7fff001fee42 = t933;
    *(uint8_t*)0x7fff001fee41 = t934;
    *(uint64_t*)0x7fff001fee40 = v18510;

    // 0x18145e83a: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t935;
    *(uint8_t*)0x7fff001fee7e = t936;
    *(uint8_t*)0x7fff001fee7d = t937;
    *(uint8_t*)0x7fff001fee7c = t938;
    *(uint8_t*)0x7fff001fee7b = t939;
    *(uint8_t*)0x7fff001fee7a = t940;
    *(uint8_t*)0x7fff001fee79 = t941;
    *(uint64_t*)0x7fff001fee78 = v18378;

    // 0x18145e8b8: cmp r9, r8
    *(bytes<0>*)<sym> = 0xffffffff7fffb669;

    // 0x18145e8c1: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xa2202c42;

    // 0x18145e8fc: mov qword ptr [rax + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t942;
    *(uint8_t*)0x7fff001feebe = t943;
    *(uint8_t*)0x7fff001feebd = t944;
    *(uint8_t*)0x7fff001feebc = t945;
    *(uint8_t*)0x7fff001feebb = t946;
    *(uint8_t*)0x7fff001feeba = t947;
    *(uint8_t*)0x7fff001feeb9 = t948;
    *(uint64_t*)0x7fff001feeb8 = v18790;

    // 0x18145e922: cmp rcx, qword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = v18833;

    // 0x18145e98c: cmp rdi, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145e9a2: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v18990;

    // 0x18145e9de: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v18899;

    // 0x18145e9ff: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t949;
    *(uint8_t*)0x7fff001feec6 = t950;
    *(uint8_t*)0x7fff001feec5 = t951;
    *(uint8_t*)0x7fff001feec4 = t952;
    *(uint8_t*)0x7fff001feec3 = t953;
    *(uint8_t*)0x7fff001feec2 = t954;
    *(uint8_t*)0x7fff001feec1 = t955;
    *(uint64_t*)0x7fff001feec0 = v19161;

    // 0x18145ea42: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v19222;

    // 0x18145ea6c: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t956;
    *(uint8_t*)0x7fff001feee6 = t957;
    *(uint8_t*)0x7fff001feee5 = t958;
    *(uint8_t*)0x7fff001feee4 = t959;
    *(uint8_t*)0x7fff001feee3 = t960;
    *(uint8_t*)0x7fff001feee2 = t961;
    *(uint8_t*)0x7fff001feee1 = t962;
    *(uint64_t*)0x7fff001feee0 = v19260;

    // 0x18145ea9e: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v19317;

    // 0x18145eb31: mov qword ptr [r15 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t963;
    *(uint8_t*)0x7fff001fef0e = t964;
    *(uint8_t*)0x7fff001fef0d = t965;
    *(uint8_t*)0x7fff001fef0c = t966;
    *(uint8_t*)0x7fff001fef0b = t967;
    *(uint8_t*)0x7fff001fef0a = t968;
    *(uint8_t*)0x7fff001fef09 = t969;
    *(uint64_t*)0x7fff001fef08 = v19562;

    // 0x18145ebab: mov qword ptr [r15 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19756;

    // 0x18145ec12: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t970;
    *(uint8_t*)0x7fff001fefde = t971;
    *(uint8_t*)0x7fff001fefdd = t972;
    *(uint8_t*)0x7fff001fefdc = t973;
    *(uint8_t*)0x7fff001fefdb = t974;
    *(uint8_t*)0x7fff001fefda = t975;
    *(uint8_t*)0x7fff001fefd9 = t976;
    *(uint64_t*)0x7fff001fefd8 = v19865;

    // 0x18145ec27: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t977;
    *(uint8_t*)0x7fff001fefe6 = t978;
    *(uint8_t*)0x7fff001fefe5 = t979;
    *(uint8_t*)0x7fff001fefe4 = t980;
    *(uint8_t*)0x7fff001fefe3 = t981;
    *(uint8_t*)0x7fff001fefe2 = t982;
    *(uint8_t*)0x7fff001fefe1 = t983;
    *(uint64_t*)0x7fff001fefe0 = v19886;

    // 0x18066f449: push rbp
    *(uint8_t*)0x7fff001fee37 = t984;
    *(uint8_t*)0x7fff001fee36 = t985;
    *(uint8_t*)0x7fff001fee35 = t986;
    *(uint8_t*)0x7fff001fee34 = t987;
    *(uint8_t*)0x7fff001fee33 = t988;
    *(uint8_t*)0x7fff001fee32 = t989;
    *(uint8_t*)0x7fff001fee31 = t990;
    *(uint64_t*)0x7fff001fee30 = v20023;

    // 0x18066f45c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v20050;

    // 0x18066f48a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t991;
    *(uint8_t*)0x7fff001fee1e = t992;
    *(uint8_t*)0x7fff001fee1d = t993;
    *(uint8_t*)0x7fff001fee1c = t994;
    *(uint8_t*)0x7fff001fee1b = t995;
    *(uint8_t*)0x7fff001fee1a = t996;
    *(uint8_t*)0x7fff001fee19 = t997;
    *(uint64_t*)0x7fff001fee18 = v20078;

    // 0x18066f48e: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t998;
    *(uint8_t*)0x7fff001fedee = t999;
    *(uint8_t*)0x7fff001feded = t1000;
    *(uint8_t*)0x7fff001fedec = t1001;
    *(uint8_t*)0x7fff001fedeb = t1002;
    *(uint8_t*)0x7fff001fedea = t1003;
    *(uint8_t*)0x7fff001fede9 = t1004;
    *(uint64_t*)0x7fff001fede8 = v20063;

    // 0x18066f4a6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v20120;

    // 0x18066f559: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x8a;
    *(uint8_t*)0x7fff001fed8e = 0x61;
    *(uint8_t*)0x7fff001fed8d = 0xd5;
    *(uint8_t*)0x7fff001fed8c = 0x31;
    *(uint8_t*)0x7fff001fed8b = 0xa6;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0x70;
    *(uint64_t*)0x7fff001fed88 = v20258;

    // 0x18066f572: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v20354;

    // 0x18066f5bb: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v20441;

    // 0x18066f5ee: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v20501;

    // 0x18066f667: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v20526;

    // 0x18066f680: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v20684;

    // 0x18066f6c3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v20764;

    // 0x18066f6d5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v20796;

    // 0x18066f741: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20141;

    // 0x18066f774: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xa;
    *(uint8_t*)0x7fff001feda6 = 0x1b;
    *(uint8_t*)0x7fff001feda5 = 0x50;
    *(uint8_t*)0x7fff001feda4 = 0xc1;
    *(uint8_t*)0x7fff001feda3 = 0xe9;
    *(uint8_t*)0x7fff001feda2 = 0xcf;
    *(uint8_t*)0x7fff001feda1 = 0xd7;
    *(uint64_t*)0x7fff001feda0 = v20909;

    // 0x18066f7db: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v21112;

    // 0x18066f7e5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21130;

    // 0x18066f7f9: cmp r15, rcx
    *(bytes<0>*)<sym> = t1005;

    // 0x18066f802: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v21169;

    // 0x18066f838: test rax, rax
    *(bytes<0>*)<sym> = v21018;

    // 0x18066f840: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21265;

    // 0x18066f857: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v21289;

    // 0x18066f862: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t1006;
    *(uint8_t*)0x7fff001fed56 = t1007;
    *(uint8_t*)0x7fff001fed55 = t1008;
    *(uint8_t*)0x7fff001fed54 = t1009;
    *(uint8_t*)0x7fff001fed53 = t1010;
    *(uint8_t*)0x7fff001fed52 = t1011;
    *(uint8_t*)0x7fff001fed51 = t1012;
    *(uint64_t*)0x7fff001fed50 = v21308;

    // 0x18066f86e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t1013;
    *(uint8_t*)0x7fff001fedc6 = t1014;
    *(uint8_t*)0x7fff001fedc5 = t1015;
    *(uint8_t*)0x7fff001fedc4 = t1016;
    *(uint8_t*)0x7fff001fedc3 = t1017;
    *(uint8_t*)0x7fff001fedc2 = t1018;
    *(uint8_t*)0x7fff001fedc1 = t1019;
    *(uint64_t*)0x7fff001fedc0 = v21321;

    // 0x18066f877: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1020;
    *(uint8_t*)0x7fff001fed2e = t1021;
    *(uint8_t*)0x7fff001fed2d = t1022;
    *(uint8_t*)0x7fff001fed2c = t1023;
    *(uint8_t*)0x7fff001fed2b = t1024;
    *(uint8_t*)0x7fff001fed2a = t1025;
    *(uint8_t*)0x7fff001fed29 = t1026;
    *(uint64_t*)0x7fff001fed28 = v21334;

    // 0x18066f886: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1027;
    *(uint8_t*)0x7fff001fed26 = t1028;
    *(uint8_t*)0x7fff001fed25 = t1029;
    *(uint8_t*)0x7fff001fed24 = t1030;
    *(uint8_t*)0x7fff001fed23 = t1031;
    *(uint8_t*)0x7fff001fed22 = t1032;
    *(uint8_t*)0x7fff001fed21 = t1033;
    *(uint64_t*)0x7fff001fed20 = v21347;

    // 0x18066f895: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1034;
    *(uint8_t*)0x7fff001fed6e = t1035;
    *(uint8_t*)0x7fff001fed6d = t1036;
    *(uint8_t*)0x7fff001fed6c = t1037;
    *(uint8_t*)0x7fff001fed6b = t1038;
    *(uint8_t*)0x7fff001fed6a = t1039;
    *(uint8_t*)0x7fff001fed69 = t1040;
    *(uint64_t*)0x7fff001fed68 = v21360;

    // 0x18066f8a4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v21373;

    // 0x18066f8b0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t1041;
    *(uint8_t*)0x7fff001fed16 = t1042;
    *(uint8_t*)0x7fff001fed15 = t1043;
    *(uint8_t*)0x7fff001fed14 = t1044;
    *(uint8_t*)0x7fff001fed13 = t1045;
    *(uint8_t*)0x7fff001fed12 = t1046;
    *(uint8_t*)0x7fff001fed11 = t1047;
    *(uint64_t*)0x7fff001fed10 = v21386;

    // 0x18066f8bf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v21399;

    // 0x18066fa32: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18066fa39: cmp r8, rdi
    *(bytes<0>*)<sym> = v21790;

    // 0x18066fa59: mov ecx, eax
    *(bytes<0>*)<sym> = t1048;

    // 0x18066fa7e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21951;

    // 0x18066fad9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1049;
    *(uint8_t*)0x7fff001fed86 = t1050;
    *(uint8_t*)0x7fff001fed85 = t1051;
    *(uint8_t*)0x7fff001fed84 = t1052;
    *(uint8_t*)0x7fff001fed83 = t1053;
    *(uint8_t*)0x7fff001fed82 = t1054;
    *(uint8_t*)0x7fff001fed81 = t1055;
    *(uint64_t*)0x7fff001fed80 = v21418;

    // 0x18066fb0a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t1056;
    *(uint8_t*)0x7fff001fee0e = t1057;
    *(uint8_t*)0x7fff001fee0d = t1058;
    *(uint8_t*)0x7fff001fee0c = t1059;
    *(uint8_t*)0x7fff001fee0b = t1060;
    *(uint8_t*)0x7fff001fee0a = t1061;
    *(uint8_t*)0x7fff001fee09 = t1062;
    *(uint64_t*)0x7fff001fee08 = v22114;

    // 0x18066fb1b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t1063;
    *(uint8_t*)0x7fff001fedae = t1064;
    *(uint8_t*)0x7fff001fedad = t1065;
    *(uint8_t*)0x7fff001fedac = t1066;
    *(uint8_t*)0x7fff001fedab = t1067;
    *(uint8_t*)0x7fff001fedaa = t1068;
    *(uint8_t*)0x7fff001feda9 = t1069;
    *(uint64_t*)0x7fff001feda8 = v22134;

    // 0x18066fb35: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1070;
    *(uint8_t*)0x7fff001fee26 = t1071;
    *(uint8_t*)0x7fff001fee25 = t1072;
    *(uint8_t*)0x7fff001fee24 = t1073;
    *(uint8_t*)0x7fff001fee23 = t1074;
    *(uint8_t*)0x7fff001fee22 = t1075;
    *(uint8_t*)0x7fff001fee21 = t1076;
    *(uint64_t*)0x7fff001fee20 = v22172;

    // 0x18066fb39: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22008;

    // 0x18066fb58: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18066fb68: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v22008;

    // 0x18066fb76: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v22254;

    // 0x18066fb7a: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v19775;

    // 0x18066fb8e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v22287;

    // 0x18066fbac: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v22307;

    // 0x18066fbd6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xec;
    *(uint64_t*)0x7fff001fedb8 = v22390;

    // 0x18066fbea: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21414;

    // 0x18066fc2d: cmp rcx, rdx
    *(bytes<0>*)<sym> = v22382;

    // 0x18066fc6f: cmp r14, rdx
    *(bytes<0>*)<sym> = v22617;

    // 0x18066fc9f: cmp rdx, rdi
    *(bytes<0>*)<sym> = v22679;

    // 0x18066fcc8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22744;

    // 0x18066fcd5: cmp rdx, r10
    *(bytes<0>*)<sym> = v22744;

    // 0x18066fce3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v22794;

    // 0x18066fcf1: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22814;

    // 0x18066fd03: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v22842;

    // 0x18066fd0f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22862;

    // 0x18066fd13: cmp rdi, r10
    *(bytes<0>*)<sym> = v22842;

    // 0x18066fd19: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22888;

    // 0x18066fe70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1077;
    *(uint8_t*)0x7fff001fee0e = t1078;
    *(uint8_t*)0x7fff001fee0d = t1079;
    *(uint8_t*)0x7fff001fee0c = t1080;
    *(uint8_t*)0x7fff001fee0b = t1081;
    *(uint8_t*)0x7fff001fee0a = t1082;
    *(uint8_t*)0x7fff001fee09 = t1083;
    *(uint64_t*)0x7fff001fee08 = v23316;

    // 0x18066fee8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t1084;
    *(uint8_t*)0x7fff001fedae = t1085;
    *(uint8_t*)0x7fff001fedad = t1086;
    *(uint8_t*)0x7fff001fedac = t1087;
    *(uint8_t*)0x7fff001fedab = t1088;
    *(uint8_t*)0x7fff001fedaa = t1089;
    *(uint8_t*)0x7fff001feda9 = t1090;
    *(uint64_t*)0x7fff001feda8 = v23457;

    // 0x18066ff3a: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v20764;

    // 0x18067003e: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23609;

    // 0x180670047: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xfb;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0xee;
    *(uint8_t*)0x7fff001fed94 = 0xec;
    *(uint8_t*)0x7fff001fed93 = 0xd3;
    *(uint8_t*)0x7fff001fed92 = 0xfb;
    *(uint8_t*)0x7fff001fed91 = 0xde;
    *(uint64_t*)0x7fff001fed90 = v23861;

    // 0x18067008e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xf2;
    *(uint8_t*)0x7fff001fed9e = 0x28;
    *(uint8_t*)0x7fff001fed9d = 0x9;
    *(uint8_t*)0x7fff001fed9c = 0xd7;
    *(uint8_t*)0x7fff001fed9b = 0xc;
    *(uint8_t*)0x7fff001fed9a = 0xbb;
    *(uint8_t*)0x7fff001fed99 = 0xe0;
    *(uint64_t*)0x7fff001fed98 = v23941;

    // 0x1806700a5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23970;
```
