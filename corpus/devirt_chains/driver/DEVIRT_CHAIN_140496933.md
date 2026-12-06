# Devirtualized pseudocode — chain driver_140496933

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140496933` |
| seed | `0xef4b825178fa4814` |
| insns_emulated | `4000` |
| expected_insns | `1916` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25594` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1823 |
| raw mem_writes | 5871 |
| stmts after lifting | 3804 |
| constant-only writes before fold | 2126 |
| constant-only writes after fold  | 2126 |
| byte-stores coalesced | 260 |
| stmts killed by DCE | 1283 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25596
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x1)
    t2 = (v2930 ^ v2928)
    t3 = (v2932 * v2928)
    t4 = (v2943 >> 0x3c)
    t5 = (v2952 >> 0x20)
    t6 = (v2954 >> (zext<64>(extract<7:0>(v2945)) & 0x3f))
    t7 = (v2970 ^ v2968)
    t8 = (v2974 * v2968)
    t9 = (v2985 >> 0x3c)
   t10 = (v2994 >> 0x20)
   t11 = (v2996 >> (zext<64>(extract<7:0>(v2987)) & 0x3f))
   t12 = (v2961 ^ v2939)
   t13 = (v3010 * v2928)
   t14 = (v3003 ^ v2981)
   t15 = (v3021 * v2968)
   t16 = (v3028 ^ v3017)
   t17 = (v3039 ^ v3032)
   t18 = (v3050 ^ v3048)
   t19 = (v3065 * v3048)
   t20 = (v3076 >> 0x3c)
   t21 = (v3085 >> 0x20)
   t22 = (v3087 >> (zext<64>(extract<7:0>(v3078)) & 0x3f))
   t23 = (v3094 ^ v3072)
   t24 = (v3101 * v3048)
   t25 = (v3121 ^ v3017)
   t26 = (v3132 ^ v3125)
   t27 = (v3143 - v3108)
   t28 = (v3134 | v3041)
   t29 = concat(0x0, ((v3169 == 1) ? 0x1 : 0x0))
   t30 = (v3175 ^ v3173)
   t31 = (v3177 * v3173)
   t32 = (v3188 >> 0x3c)
   t33 = (v3197 >> 0x20)
   t34 = (v3199 >> (zext<64>(extract<7:0>(v3190)) & 0x3f))
   t35 = (v3206 ^ v3184)
   t36 = (v3213 * v3173)
   t37 = (v3220 ^ v3017)
   t38 = concat(0x0, ((v3246 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3294)
   t40 = concat(extract<63:8>(v2058), 0x95)
   t41 = (v3295 * v3668)
   t42 = (v3670 + v2390)
   t43 = (v3695 - v3693)
   t44 = (v3872 - v3865)
   t45 = (v3882 + v3874)
   t46 = (v3865 + v3693)
   t47 = (v3942 - v3935)
   t48 = (v3952 + v3944)
   t49 = (v3935 + v3693)
   t50 = (v4012 - v4005)
   t51 = (v4022 + v4014)
   t52 = (v4005 + v3693)
   t53 = (v4082 - v4075)
   t54 = (v4092 + v4084)
   t55 = (v4075 + v3693)
   t56 = (v4152 - v4145)
   t57 = (v4162 + v4154)
   t58 = (v4145 + v3693)
   t59 = (v3697 - v4222)
   t60 = (v4237 + v4229)
   t61 = (v4222 + v3693)
   t62 = (v4996 ^ v5083)
   t63 = (v5085 * v5083)
   t64 = (v5096 >> 0x3c)
   t65 = (v5105 >> 0x20)
   t66 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t67 = (v5114 ^ v5092)
   t68 = (v5140 * v5083)
   t69 = (v5147 ^ v3017)
   t70 = (v5200 + v5151)
   t71 = (v5202 * v3295)
   t72 = (v5403 - v5379)
   t73 = (v5413 + v5379)
   t74 = (v5595 - v5602)
   t75 = (v5618 + v5610)
   t76 = (v5836 - v5672)
   t77 = (v6020 - v5672)
   t78 = (v6022 - v5848)
   t79 = (v6038 + v6030)
   t80 = (v6121 + v5672)
   t81 = (v6131 - v5672)
   t82 = (v6133 - v5848)
   t83 = (v6168 - v6123)
   t84 = (v6203 + v6195)
   t85 = (v6123 + v3771)
   t86 = (v6229 + v6221)
   t87 = (v6286 - v6288)
   t88 = (v6290 - v6266)
   t89 = (v6308 + v6306)
   t90 = (v6328 + v6399)
   t91 = zext<?>(v6422)
   t92 = zext<?>(v6431)
   t93 = (v6440 * v6432)
   t94 = (v6446 * v6432)
   t95 = (v6452 - v6420)
   t96 = (v6462 + v6420)
   t97 = (v6448 + v6420)
   t98 = (v6495 + v6442)
   t99 = zext<?>(v6513)
  t100 = zext<?>(v6522)
  t101 = zext<?>(v6530)
  t102 = zext<?>(v6533)
  t103 = concat(0x0, (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v6558)
  t105 = zext<?>(v6569)
  t106 = zext<?>(v6577)
  t107 = zext<?>(v6585)
  t108 = zext<?>(v6588)
  t109 = concat(extract<63:8>(v6559), ((v6601 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, ((((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0) & ((v6601 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, (((((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0) & ((v6601 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6588)))
  t112 = zext<?>(v6621)
  t113 = zext<?>(v6624)
  t114 = zext<?>(v6632)
  t115 = zext<?>(v6640)
  t116 = (v6648 * v6641)
  t117 = (v6654 * v6641)
  t118 = (v6656 + v6511)
  t119 = (v6668 + v6650)
  t120 = (v6691 * v6693)
  t121 = (v6817 * v6815)
  t122 = (v6819 + v6695)
  t123 = (v6811 * v6831)
  t124 = (v6837 * v6693)
  t125 = (v6693 * v6815)
  t126 = (v6839 + v6833)
  t127 = (v6843 + v6833)
  t128 = -(v6929)
  t129 = (v6945 - v6941)
  t130 = (v6929 + v6967)
  t131 = -(v6967)
  t132 = (v6991 + v6975)
  t133 = (v7023 - v7016)
  t134 = (v7033 + v7025)
  t135 = (v7049 + v7043)
  t136 = (v7219 * v3295)
  t137 = (v7225 + v7221)
  t138 = (v7221 - v7235)
  t139 = (v7247 + v7239)
  t140 = (v7271 + v7261)
  t141 = (v7261 - v7281)
  t142 = (v7293 + v7285)
  t143 = (v7315 + v7307)
  t144 = (v7235 + v3674)
  t145 = (v7337 + v7281)
  t146 = (v7369 + v7361)
  t147 = (v7371 + v6245)
  t148 = (v9166 - v9168)
  t149 = (v9135 + v9170)
  t150 = (v9186 + v9178)
  t151 = (v9210 + v9170)
  t152 = (v9249 - v9257)
  t153 = (v9269 + v9261)
  t154 = (v9257 + v9168)
  t155 = (v9923 ^ v9919)
  t156 = (v9925 * v9919)
  t157 = (v9936 >> 0x3c)
  t158 = (v9945 >> 0x20)
  t159 = (v9947 >> (zext<64>(extract<7:0>(v9938)) & 0x3f))
  t160 = (v9954 ^ v9932)
  t161 = (v9992 * v9919)
  t162 = (v10005 ^ v10003)
  t163 = (v10009 * v10003)
  t164 = (v10020 >> 0x3c)
  t165 = (v10029 >> 0x20)
  t166 = (v10031 >> (zext<64>(extract<7:0>(v10022)) & 0x3f))
  t167 = (v10038 ^ v10016)
  t168 = (v10045 * v10003)
  t169 = (v10052 ^ v9999)
  t170 = (v10065 ^ v10063)
  t171 = (v10067 * v10063)
  t172 = (v10078 >> 0x3c)
  t173 = (v10087 >> 0x20)
  t174 = (v10089 >> (zext<64>(extract<7:0>(v10080)) & 0x3f))
  t175 = (v10103 ^ v10056)
  t176 = (v10096 ^ v10074)
  t177 = (v10112 * v10063)
  t178 = (v10119 ^ v9999)
  t179 = (v10130 ^ v10123)
  t180 = (v10132 | v10105)
  t181 = (v10148 ^ v10146)
  t182 = (v10150 * v10146)
  t183 = (v10161 >> 0x3c)
  t184 = (v10170 >> 0x20)
  t185 = (v10172 >> (zext<64>(extract<7:0>(v10163)) & 0x3f))
  t186 = (v10179 ^ v10157)
  t187 = (v10186 * v10146)
  t188 = (v10193 ^ v9999)
  t189 = (v10204 ^ v10197)
  t190 = (v10206 | v10139)
  t191 = concat(0x0, ((v10276 == 1) ? 0x1 : 0x0))
  t192 = (v10282 ^ v10280)
  t193 = (v10284 * v10280)
  t194 = (v10295 >> 0x3c)
  t195 = (v10304 >> 0x20)
  t196 = (v10306 >> (zext<64>(extract<7:0>(v10297)) & 0x3f))
  t197 = (v10313 ^ v10291)
  t198 = (v10320 * v10280)
  t199 = (v10327 ^ v9999)
  t200 = (v10357 - v10349)
  t201 = (v10367 + v10359)
  t202 = zext<?>(v10379)
  t203 = (v10369 * v10380)
  t204 = (v10405 + v10349)
  t205 = (v10536 - v10409)
  t206 = (v10561 - v10559)
  t207 = (v10831 - v10409)
  t208 = (v10846 - v10584)
  t209 = (v10862 + v10854)
  t210 = (v10559 + v10584)
  t211 = (v10534 - v10897)
  t212 = (v10409 + v7424)
  t213 = (v10921 + v10584)
  t214 = (v10945 + v10937)
  t215 = -(v11006)
  t216 = (v11016 * v11018)
  t217 = (v11018 - v11004)
  t218 = (v11020 + v11072)
  t219 = (v11112 - v11130)
  t220 = (v11120 - v11130)
  t221 = (v11024 - v11134)
  t222 = (v11134 + v11032)
  t223 = (v11142 * v11174)
  t224 = (v11166 + v11192)
  t225 = (v11150 - v11192)
  t226 = (v11158 - v11192)
  t227 = (v11196 + v11222)
  t228 = (v11212 - v11222)
  t229 = concat(extract<63:8>(v10991), 0xda)
  t230 = zext<?>(v11300)
  t231 = zext<?>(v11310)
  t232 = (v11313 - v11315)
  t233 = concat(extract<63:8>(v11301), 0xda)
  t234 = zext<?>(v11368)
  t235 = zext<?>(v11376)
  t236 = (v11317 * v11384)
  t237 = (v11391 + v11315)
  t238 = -(v11424)
  t239 = (v11172 | v11128)
  t240 = (v11434 * v11426)
  t241 = (v11008 - v11441)
  t242 = (v11441 + v11424)
  t243 = -(v11467)
  t244 = (v11483 - v11424)
  t245 = (v11485 + v7613)
  t246 = (v11493 + v8003)
  t247 = (v11414 * v11424)
  t248 = (v11475 - v11521)
  t249 = (v11513 + v11521)
  t250 = (v11509 + v11525)
  t251 = (v11606 & v11608)
  t252 = (v11596 & v11608)
  t253 = (v11633 >> 0x23)
  t254 = zext<?>(v11644)
  t255 = zext<?>(v11660)
  t256 = zext<?>(v11684)
  t257 = (v11685 << 0x23)
  t258 = (v11707 - v11709)
  t259 = (v11723 * v11709)
  t260 = (v11725 - v11719)
  t261 = (v11729 * v11174)
  t262 = (v11737 + v11719)
  t263 = (v11741 + v11709)
  t264 = -(v11741)
  t265 = (v11857 - v11709)
  t266 = (v11847 + v11892)
  t267 = (v11849 - v11892)
  t268 = (v11935 * v11937)
  t269 = (v11943 * v11939)
  t270 = (v11945 + v11937)
  t271 = (v11957 * v11937)
  t272 = (v11963 * v11939)
  t273 = (v11959 + v11965)
  t274 = (v12008 + v12004)
  t275 = (v12016 - v12004)
  t276 = concat(extract<63:8>(v12024), 0x1)
  t277 = concat(extract<63:8>(v12046), 0x1)
  t278 = (v12115 * v12117)
  t279 = (v12146 * v12148)
  t280 = (v12148 - v11700)
  t281 = (v11341 * v12154)
  t282 = (v11700 + v12162)
  t283 = (v12150 - v12166)
  t284 = (v12198 - v12186)
  t285 = (v12213 + v12205)
  t286 = (v12154 - v12223)
  t287 = (v12231 - v12239)
  t288 = (v12186 + v12239)
  t289 = -(v12186)
  t290 = (v12253 - v12239)
  t291 = (v12289 + v12281)
  t292 = (v12430 * v11384)
  t293 = (v12493 * v10380)
  t294 = (v12507 + v12505)
  t295 = (v12517 - v12509)
  t296 = (v12483 - v12501)
  t297 = (v12529 + v12537)
  t298 = (v12558 + v12527)
  t299 = (v12587 + v12505)
  t300 = (v12622 + v12614)
  t301 = (v12614 - v12632)
  t302 = (v12644 + v12636)
  t303 = (v12658 + v12537)
  t304 = (v12686 + v12501)
  t305 = (v12702 + v12632)
  t306 = (v12726 + v10983)
  t307 = (v12742 + v12734)
  t308 = (v12920 * v12918)
  t309 = (v12926 >> 0x20)
  t310 = (v12935 >> 0x3c)
  t311 = (v12928 >> (zext<64>(extract<7:0>(v12937)) & 0x3f))
  t312 = (v12944 ^ v12922)
  t313 = (v12953 * v12918)
  t314 = (v12960 ^ v12914)
  t315 = (v12916 << 0x30)
  t316 = (v12971 | v12810)
  t317 = (v12985 * v12964)
  t318 = -(v12987)
  t319 = (v13003 * v12964)
  t320 = (v13009 ^ v12914)
  t321 = (v13011 ^ v13005)
  t322 = (v13025 * v12964)
  t323 = (v13031 - v13027)
  t324 = extract<63:56>(v2048)
  t325 = extract<55:48>(v2048)
  t326 = extract<47:40>(v2048)
  t327 = extract<39:32>(v2048)
  t328 = extract<31:24>(v2048)
  t329 = extract<23:16>(v2048)
  t330 = extract<15:8>(v2048)
  t331 = extract<63:56>(v2050)
  t332 = extract<55:48>(v2050)
  t333 = extract<47:40>(v2050)
  t334 = extract<39:32>(v2050)
  t335 = extract<31:24>(v2050)
  t336 = extract<23:16>(v2050)
  t337 = extract<15:8>(v2050)
  t338 = extract<63:56>(v2054)
  t339 = extract<55:48>(v2054)
  t340 = extract<47:40>(v2054)
  t341 = extract<39:32>(v2054)
  t342 = extract<31:24>(v2054)
  t343 = extract<23:16>(v2054)
  t344 = extract<15:8>(v2054)
  t345 = extract<63:56>(v2058)
  t346 = extract<55:48>(v2058)
  t347 = extract<47:40>(v2058)
  t348 = extract<39:32>(v2058)
  t349 = extract<31:24>(v2058)
  t350 = extract<23:16>(v2058)
  t351 = extract<15:8>(v2058)
  t352 = extract<63:56>(v2056)
  t353 = extract<55:48>(v2056)
  t354 = extract<47:40>(v2056)
  t355 = extract<39:32>(v2056)
  t356 = extract<31:24>(v2056)
  t357 = extract<23:16>(v2056)
  t358 = extract<15:8>(v2056)
  t359 = extract<63:56>(v2051)
  t360 = extract<55:48>(v2051)
  t361 = extract<47:40>(v2051)
  t362 = extract<39:32>(v2051)
  t363 = extract<31:24>(v2051)
  t364 = extract<23:16>(v2051)
  t365 = extract<15:8>(v2051)
  t366 = extract<63:56>(v2053)
  t367 = extract<55:48>(v2053)
  t368 = extract<47:40>(v2053)
  t369 = extract<39:32>(v2053)
  t370 = extract<31:24>(v2053)
  t371 = extract<23:16>(v2053)
  t372 = extract<15:8>(v2053)
  t373 = extract<63:56>(v2055)
  t374 = extract<55:48>(v2055)
  t375 = extract<47:40>(v2055)
  t376 = extract<39:32>(v2055)
  t377 = extract<31:24>(v2055)
  t378 = extract<23:16>(v2055)
  t379 = extract<15:8>(v2055)
  t380 = extract<63:56>(v2057)
  t381 = extract<55:48>(v2057)
  t382 = extract<47:40>(v2057)
  t383 = extract<39:32>(v2057)
  t384 = extract<31:24>(v2057)
  t385 = extract<23:16>(v2057)
  t386 = extract<15:8>(v2057)
  t387 = extract<63:56>(v2403)
  t388 = extract<55:48>(v2403)
  t389 = extract<47:40>(v2403)
  t390 = extract<39:32>(v2403)
  t391 = extract<31:24>(v2403)
  t392 = extract<23:16>(v2403)
  t393 = extract<15:8>(v2403)
  t394 = extract<63:56>(v2059)
  t395 = extract<55:48>(v2059)
  t396 = extract<47:40>(v2059)
  t397 = extract<39:32>(v2059)
  t398 = extract<31:24>(v2059)
  t399 = extract<23:16>(v2059)
  t400 = extract<15:8>(v2059)
  t401 = extract<63:56>(v2049)
  t402 = extract<55:48>(v2049)
  t403 = extract<47:40>(v2049)
  t404 = extract<39:32>(v2049)
  t405 = extract<31:24>(v2049)
  t406 = extract<23:16>(v2049)
  t407 = extract<15:8>(v2049)
  t408 = extract<63:56>(v2972)
  t409 = extract<55:48>(v2972)
  t410 = extract<47:40>(v2972)
  t411 = extract<39:32>(v2972)
  t412 = extract<31:24>(v2972)
  t413 = extract<23:16>(v2972)
  t414 = extract<15:8>(v2972)
  t415 = extract<63:56>(v3108)
  t416 = extract<55:48>(v3108)
  t417 = extract<47:40>(v3108)
  t418 = extract<39:32>(v3108)
  t419 = extract<31:24>(v3108)
  t420 = extract<23:16>(v3108)
  t421 = extract<15:8>(v3108)
  t422 = (v3224 - v3231)
  t423 = (extract<31:0>(v3248) & extract<31:0>(v3171))
  t424 = extract<63:56>(v3295)
  t425 = extract<55:48>(v3295)
  t426 = extract<47:40>(v3295)
  t427 = extract<39:32>(v3295)
  t428 = extract<31:24>(v3294)
  t429 = extract<23:16>(v3294)
  t430 = extract<15:8>(v3294)
  t431 = extract<63:56>(v3653)
  t432 = extract<55:48>(v3653)
  t433 = extract<47:40>(v3653)
  t434 = extract<39:32>(v3653)
  t435 = extract<31:24>(v3653)
  t436 = extract<23:16>(v3653)
  t437 = extract<15:8>(v3653)
  t438 = extract<63:56>(v3674)
  t439 = extract<55:48>(v3674)
  t440 = extract<47:40>(v3674)
  t441 = extract<39:32>(v3674)
  t442 = extract<31:24>(v3674)
  t443 = extract<23:16>(v3674)
  t444 = extract<15:8>(v3674)
  t445 = extract<63:56>(v3784)
  t446 = extract<55:48>(v3784)
  t447 = extract<47:40>(v3784)
  t448 = extract<39:32>(v3784)
  t449 = extract<31:24>(v3784)
  t450 = extract<23:16>(v3784)
  t451 = extract<15:8>(v3784)
  t452 = extract<63:56>(v3797)
  t453 = extract<55:48>(v3797)
  t454 = extract<47:40>(v3797)
  t455 = extract<39:32>(v3797)
  t456 = extract<31:24>(v3797)
  t457 = extract<23:16>(v3797)
  t458 = extract<15:8>(v3797)
  t459 = extract<63:56>(v3812)
  t460 = extract<55:48>(v3812)
  t461 = extract<47:40>(v3812)
  t462 = extract<39:32>(v3812)
  t463 = extract<31:24>(v3812)
  t464 = extract<23:16>(v3812)
  t465 = extract<15:8>(v3812)
  t466 = extract<63:56>(v3825)
  t467 = extract<55:48>(v3825)
  t468 = extract<47:40>(v3825)
  t469 = extract<39:32>(v3825)
  t470 = extract<31:24>(v3825)
  t471 = extract<23:16>(v3825)
  t472 = extract<15:8>(v3825)
  t473 = extract<63:56>(v3693)
  t474 = extract<55:48>(v3693)
  t475 = extract<47:40>(v3693)
  t476 = extract<39:32>(v3693)
  t477 = extract<31:24>(v3693)
  t478 = extract<23:16>(v3693)
  t479 = extract<15:8>(v3693)
  t480 = extract<63:56>(v4205)
  t481 = extract<55:48>(v4205)
  t482 = extract<47:40>(v4205)
  t483 = extract<39:32>(v4205)
  t484 = extract<31:24>(v4205)
  t485 = extract<23:16>(v4205)
  t486 = extract<15:8>(v4205)
  t487 = extract<63:56>(v5012)
  t488 = extract<55:48>(v5012)
  t489 = extract<47:40>(v5012)
  t490 = extract<39:32>(v5012)
  t491 = extract<31:24>(v5012)
  t492 = extract<23:16>(v5012)
  t493 = extract<15:8>(v5012)
  t494 = extract<63:56>(v6245)
  t495 = extract<55:48>(v6245)
  t496 = extract<47:40>(v6245)
  t497 = extract<39:32>(v6245)
  t498 = extract<31:24>(v6245)
  t499 = extract<23:16>(v6245)
  t500 = extract<15:8>(v6245)
  t501 = (0x14476f87 + extract<31:0>(v6420))
  t502 = (v6422 + 0x9873f2b2)
  t503 = extract<63:56>(v6466)
  t504 = extract<55:48>(v6466)
  t505 = extract<47:40>(v6466)
  t506 = extract<39:32>(v6466)
  t507 = extract<31:24>(v6466)
  t508 = extract<23:16>(v6466)
  t509 = extract<15:8>(v6466)
  t510 = extract<31:0>(v6511)
  t511 = (v6513 & 0x7fff)
  t512 = (v6530 >> 0xf)
  t513 = -(extract<15:0>(v6522))
  t514 = (v6533 + extract<31:0>(v6556))
  t515 = (v6558 << 0xf)
  t516 = (v6569 | v6522)
  t517 = (v6585 >> 0x1e)
  t518 = (v6558 & 0x7fff)
  t519 = (((((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0) & ((v6601 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6588))
  t520 = zext<?>(v6620)
  t521 = (v6621 << 0x1e)
  t522 = (v6577 & 0x3fffffff)
  t523 = (v6632 | v6624)
  t524 = extract<63:56>(v6725)
  t525 = extract<55:48>(v6725)
  t526 = extract<47:40>(v6725)
  t527 = extract<39:32>(v6725)
  t528 = extract<31:24>(v6725)
  t529 = extract<23:16>(v6725)
  t530 = extract<15:8>(v6725)
  t531 = extract<63:56>(v6403)
  t532 = extract<55:48>(v6403)
  t533 = extract<47:40>(v6403)
  t534 = extract<39:32>(v6403)
  t535 = extract<31:24>(v6403)
  t536 = extract<23:16>(v6403)
  t537 = extract<15:8>(v6403)
  t538 = extract<63:56>(v6749)
  t539 = extract<55:48>(v6749)
  t540 = extract<47:40>(v6749)
  t541 = extract<39:32>(v6749)
  t542 = extract<31:24>(v6749)
  t543 = extract<23:16>(v6749)
  t544 = extract<15:8>(v6749)
  t545 = extract<63:56>(v6499)
  t546 = extract<55:48>(v6499)
  t547 = extract<47:40>(v6499)
  t548 = extract<39:32>(v6499)
  t549 = extract<31:24>(v6499)
  t550 = extract<23:16>(v6499)
  t551 = extract<15:8>(v6499)
  t552 = extract<63:56>(v6672)
  t553 = extract<55:48>(v6672)
  t554 = extract<47:40>(v6672)
  t555 = extract<39:32>(v6672)
  t556 = extract<31:24>(v6672)
  t557 = extract<23:16>(v6672)
  t558 = extract<15:8>(v6672)
  t559 = extract<63:56>(v6891)
  t560 = extract<55:48>(v6891)
  t561 = extract<47:40>(v6891)
  t562 = extract<39:32>(v6891)
  t563 = extract<31:24>(v6891)
  t564 = extract<23:16>(v6891)
  t565 = extract<15:8>(v6891)
  t566 = extract<63:56>(v6910)
  t567 = extract<55:48>(v6910)
  t568 = extract<47:40>(v6910)
  t569 = extract<39:32>(v6910)
  t570 = extract<31:24>(v6910)
  t571 = extract<23:16>(v6910)
  t572 = extract<15:8>(v6910)
  t573 = extract<63:56>(v6995)
  t574 = extract<55:48>(v6995)
  t575 = extract<47:40>(v6995)
  t576 = extract<39:32>(v6995)
  t577 = extract<31:24>(v6995)
  t578 = extract<23:16>(v6995)
  t579 = extract<15:8>(v6995)
  t580 = extract<63:56>(v7057)
  t581 = extract<55:48>(v7057)
  t582 = extract<47:40>(v7057)
  t583 = extract<39:32>(v7057)
  t584 = extract<31:24>(v7057)
  t585 = extract<23:16>(v7057)
  t586 = extract<15:8>(v7057)
  t587 = extract<63:56>(v7397)
  t588 = extract<55:48>(v7397)
  t589 = extract<47:40>(v7397)
  t590 = extract<39:32>(v7397)
  t591 = extract<31:24>(v7397)
  t592 = extract<23:16>(v7397)
  t593 = extract<15:8>(v7397)
  t594 = extract<63:56>(v7424)
  t595 = extract<55:48>(v7424)
  t596 = extract<47:40>(v7424)
  t597 = extract<39:32>(v7424)
  t598 = extract<31:24>(v7424)
  t599 = extract<23:16>(v7424)
  t600 = extract<15:8>(v7424)
  t601 = extract<63:56>(v7437)
  t602 = extract<55:48>(v7437)
  t603 = extract<47:40>(v7437)
  t604 = extract<39:32>(v7437)
  t605 = extract<31:24>(v7437)
  t606 = extract<23:16>(v7437)
  t607 = extract<15:8>(v7437)
  t608 = extract<63:56>(v7450)
  t609 = extract<55:48>(v7450)
  t610 = extract<47:40>(v7450)
  t611 = extract<39:32>(v7450)
  t612 = extract<31:24>(v7450)
  t613 = extract<23:16>(v7450)
  t614 = extract<15:8>(v7450)
  t615 = extract<63:56>(v7600)
  t616 = extract<55:48>(v7600)
  t617 = extract<47:40>(v7600)
  t618 = extract<39:32>(v7600)
  t619 = extract<31:24>(v7600)
  t620 = extract<23:16>(v7600)
  t621 = extract<15:8>(v7600)
  t622 = extract<63:56>(v7631)
  t623 = extract<55:48>(v7631)
  t624 = extract<47:40>(v7631)
  t625 = extract<39:32>(v7631)
  t626 = extract<31:24>(v7631)
  t627 = extract<23:16>(v7631)
  t628 = extract<15:8>(v7631)
  t629 = extract<63:56>(v7646)
  t630 = extract<55:48>(v7646)
  t631 = extract<47:40>(v7646)
  t632 = extract<39:32>(v7646)
  t633 = extract<31:24>(v7646)
  t634 = extract<23:16>(v7646)
  t635 = extract<15:8>(v7646)
  t636 = extract<63:56>(v7672)
  t637 = extract<55:48>(v7672)
  t638 = extract<47:40>(v7672)
  t639 = extract<39:32>(v7672)
  t640 = extract<31:24>(v7672)
  t641 = extract<23:16>(v7672)
  t642 = extract<15:8>(v7672)
  t643 = extract<63:56>(v7685)
  t644 = extract<55:48>(v7685)
  t645 = extract<47:40>(v7685)
  t646 = extract<39:32>(v7685)
  t647 = extract<31:24>(v7685)
  t648 = extract<23:16>(v7685)
  t649 = extract<15:8>(v7685)
  t650 = extract<63:56>(v7698)
  t651 = extract<55:48>(v7698)
  t652 = extract<47:40>(v7698)
  t653 = extract<39:32>(v7698)
  t654 = extract<31:24>(v7698)
  t655 = extract<23:16>(v7698)
  t656 = extract<15:8>(v7698)
  t657 = extract<63:56>(v7711)
  t658 = extract<55:48>(v7711)
  t659 = extract<47:40>(v7711)
  t660 = extract<39:32>(v7711)
  t661 = extract<31:24>(v7711)
  t662 = extract<23:16>(v7711)
  t663 = extract<15:8>(v7711)
  t664 = extract<63:56>(v7750)
  t665 = extract<55:48>(v7750)
  t666 = extract<47:40>(v7750)
  t667 = extract<39:32>(v7750)
  t668 = extract<31:24>(v7750)
  t669 = extract<23:16>(v7750)
  t670 = extract<15:8>(v7750)
  t671 = extract<63:56>(v8927)
  t672 = extract<55:48>(v8927)
  t673 = extract<47:40>(v8927)
  t674 = extract<39:32>(v8927)
  t675 = extract<31:24>(v8927)
  t676 = extract<23:16>(v8927)
  t677 = extract<15:8>(v8927)
  t678 = extract<63:56>(v10331)
  t679 = extract<55:48>(v10331)
  t680 = extract<47:40>(v10331)
  t681 = extract<39:32>(v10331)
  t682 = extract<31:24>(v10331)
  t683 = extract<23:16>(v10331)
  t684 = extract<15:8>(v10331)
  t685 = (extract<31:0>(v10278) & 0x1)
  t686 = extract<63:56>(v10380)
  t687 = extract<55:48>(v10380)
  t688 = extract<47:40>(v10380)
  t689 = extract<39:32>(v10380)
  t690 = extract<31:24>(v10379)
  t691 = extract<23:16>(v10379)
  t692 = extract<15:8>(v10379)
  t693 = extract<63:56>(v10983)
  t694 = extract<55:48>(v10983)
  t695 = extract<47:40>(v10983)
  t696 = extract<39:32>(v10983)
  t697 = extract<31:24>(v10983)
  t698 = extract<23:16>(v10983)
  t699 = extract<15:8>(v10983)
  t700 = extract<63:56>(v11174)
  t701 = extract<55:48>(v11174)
  t702 = extract<47:40>(v11174)
  t703 = extract<39:32>(v11174)
  t704 = extract<63:56>(v10991)
  t705 = extract<55:48>(v10991)
  t706 = extract<47:40>(v10991)
  t707 = extract<39:32>(v10991)
  t708 = extract<31:24>(v10991)
  t709 = extract<23:16>(v10991)
  t710 = extract<15:8>(v10991)
  t711 = extract<63:56>(v11266)
  t712 = extract<55:48>(v11266)
  t713 = extract<47:40>(v11266)
  t714 = extract<39:32>(v11266)
  t715 = extract<31:24>(v11266)
  t716 = extract<23:16>(v11266)
  t717 = extract<15:8>(v11266)
  t718 = extract<31:0>(v11298)
  t719 = extract<31:0>(v11303)
  t720 = (v10379 & 0xda)
  t721 = (v11368 & 0x1)
  t722 = extract<63:56>(v11395)
  t723 = extract<55:48>(v11395)
  t724 = extract<47:40>(v11395)
  t725 = extract<39:32>(v11395)
  t726 = extract<31:24>(v11395)
  t727 = extract<23:16>(v11395)
  t728 = extract<15:8>(v11395)
  t729 = extract<31:0>(v11635)
  t730 = (v11617 - v11610)
  t731 = (extract<31:0>(v11635) + zext<?>(v11654))
  t732 = (v11660 - (v11644 + zext<?>(v11678)))
  t733 = extract<63:56>(v11573)
  t734 = extract<55:48>(v11573)
  t735 = extract<47:40>(v11573)
  t736 = extract<39:32>(v11573)
  t737 = extract<31:24>(v11573)
  t738 = extract<23:16>(v11573)
  t739 = extract<15:8>(v11573)
  t740 = extract<63:56>(v11916)
  t741 = extract<55:48>(v11916)
  t742 = extract<47:40>(v11916)
  t743 = extract<39:32>(v11916)
  t744 = extract<31:24>(v11916)
  t745 = extract<23:16>(v11916)
  t746 = extract<15:8>(v11916)
  t747 = extract<63:56>(v12046)
  t748 = extract<55:48>(v12046)
  t749 = extract<47:40>(v12046)
  t750 = extract<39:32>(v12046)
  t751 = extract<31:24>(v12046)
  t752 = extract<23:16>(v12046)
  t753 = extract<15:8>(v12046)
  t754 = extract<63:56>(v12127)
  t755 = extract<55:48>(v12127)
  t756 = extract<47:40>(v12127)
  t757 = extract<39:32>(v12127)
  t758 = extract<31:24>(v12127)
  t759 = extract<23:16>(v12127)
  t760 = extract<15:8>(v12127)
  t761 = extract<63:56>(v12303)
  t762 = extract<55:48>(v12303)
  t763 = extract<47:40>(v12303)
  t764 = extract<39:32>(v12303)
  t765 = extract<31:24>(v12303)
  t766 = extract<23:16>(v12303)
  t767 = extract<15:8>(v12303)
  t768 = extract<63:56>(v12442)
  t769 = extract<55:48>(v12442)
  t770 = extract<47:40>(v12442)
  t771 = extract<39:32>(v12442)
  t772 = extract<31:24>(v12442)
  t773 = extract<23:16>(v12442)
  t774 = extract<15:8>(v12442)
  t775 = extract<63:56>(v12568)
  t776 = extract<55:48>(v12568)
  t777 = extract<47:40>(v12568)
  t778 = extract<39:32>(v12568)
  t779 = extract<31:24>(v12568)
  t780 = extract<23:16>(v12568)
  t781 = extract<15:8>(v12568)
  t782 = extract<63:56>(v12589)
  t783 = extract<55:48>(v12589)
  t784 = extract<47:40>(v12589)
  t785 = extract<39:32>(v12589)
  t786 = extract<31:24>(v12589)
  t787 = extract<23:16>(v12589)
  t788 = extract<15:8>(v12589)
  t789 = extract<63:56>(v12792)
  t790 = extract<55:48>(v12792)
  t791 = extract<47:40>(v12792)
  t792 = extract<39:32>(v12792)
  t793 = extract<31:24>(v12792)
  t794 = extract<23:16>(v12792)
  t795 = extract<15:8>(v12792)
  t796 = extract<63:56>(v12800)
  t797 = extract<55:48>(v12800)
  t798 = extract<47:40>(v12800)
  t799 = extract<39:32>(v12800)
  t800 = extract<31:24>(v12800)
  t801 = extract<23:16>(v12800)
  t802 = extract<15:8>(v12800)
  t803 = extract<63:56>(v12832)
  t804 = extract<55:48>(v12832)
  t805 = extract<47:40>(v12832)
  t806 = extract<39:32>(v12832)
  t807 = extract<31:24>(v12832)
  t808 = extract<23:16>(v12832)
  t809 = extract<15:8>(v12832)
  t810 = extract<63:56>(v12830)
  t811 = extract<55:48>(v12830)
  t812 = extract<47:40>(v12830)
  t813 = extract<39:32>(v12830)
  t814 = extract<31:24>(v12830)
  t815 = extract<23:16>(v12830)
  t816 = extract<15:8>(v12830)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d278da: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fc0274: mov rbp, rsp
    rbp = v2770;

    // 0x140fc027e: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140fc0286: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140fc02d3: setb sil
    rsi = t1;

    // 0x140fc02ff: mov rdx, rcx
    rdx = v2913;

    // 0x140fc0310: mov r8, rbx
    r8 = v2792;

    // 0x140fc0313: xor r8, r9
    r8 = t2;

    // 0x140fc0316: imul r8, r9
    r8 = t3;

    // 0x140fc031a: mov rcx, r8
    rcx = v2939;

    // 0x140fc031d: shr rcx, 0x3c
    rcx = t4;

    // 0x140fc0321: mov r13, r8
    r13 = v2939;

    // 0x140fc0324: shr r13, 0x20
    r13 = t5;

    // 0x140fc0328: shr r13, cl
    r13 = t6;

    // 0x140fc0335: mov r11, rbx
    r11 = v2792;

    // 0x140fc0338: mov rax, rbx
    rax = v2792;

    // 0x140fc033b: xor r11, r10
    r11 = t7;

    // 0x140fc033e: imul r11, r10
    r11 = t8;

    // 0x140fc0342: mov rcx, r11
    rcx = v2981;

    // 0x140fc0345: shr rcx, 0x3c
    rcx = t9;

    // 0x140fc0349: mov rbx, r11
    rbx = v2981;

    // 0x140fc034c: shr rbx, 0x20
    rbx = t10;

    // 0x140fc0350: shr rbx, cl
    rbx = t11;

    // 0x140fc0353: xor r13, r8
    r13 = t12;

    // 0x140fc0356: imul r13, r9
    r13 = t13;

    // 0x140fc035a: xor rbx, r11
    rbx = t14;

    // 0x140fc035d: imul rbx, r10
    rbx = t15;

    // 0x140fc0361: xor rbx, r13
    rbx = t16;

    // 0x140fc036e: xor r11, rbx
    r11 = t17;

    // 0x140fc037b: mov r9, rax
    r9 = v2972;

    // 0x140fc037e: mov rdi, rax
    rdi = v2972;

    // 0x140fc0385: xor r9, r8
    r9 = t18;

    // 0x140fc0388: imul r9, r8
    r9 = t19;

    // 0x140fc038c: mov rcx, r9
    rcx = v3072;

    // 0x140fc038f: shr rcx, 0x3c
    rcx = t20;

    // 0x140fc0393: mov r10, r9
    r10 = v3072;

    // 0x140fc0396: shr r10, 0x20
    r10 = t21;

    // 0x140fc039a: shr r10, cl
    r10 = t22;

    // 0x140fc039d: xor r10, r9
    r10 = t23;

    // 0x140fc03a0: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140fc03ac: imul r10, r8
    r10 = t24;

    // 0x140fc03b0: xor r10, r13
    r10 = t25;

    // 0x140fc03bd: xor rcx, r10
    rcx = t26;

    // 0x140fc03c7: mov r9, rbx
    r9 = v3141;

    // 0x140fc03ca: sub r9, rax
    r9 = t27;

    // 0x140fc03cd: imul r9, rdx
    r9 = v3145;

    // 0x140fc03d4: or rcx, r11
    rcx = t28;

    // 0x140fc03d7: sete r10b
    r10 = t29;

    // 0x140fc03e5: mov r11, rdi
    r11 = v3052;

    // 0x140fc03e8: xor r11, r8
    r11 = t30;

    // 0x140fc03eb: imul r11, r8
    r11 = t31;

    // 0x140fc03ef: mov rcx, r11
    rcx = v3184;

    // 0x140fc03f2: shr rcx, 0x3c
    rcx = t32;

    // 0x140fc03f6: mov r14, r11
    r14 = v3184;

    // 0x140fc03f9: shr r14, 0x20
    r14 = t33;

    // 0x140fc03fd: shr r14, cl
    r14 = t34;

    // 0x140fc0400: xor r14, r11
    r14 = t35;

    // 0x140fc0403: imul r14, r8
    r14 = t36;

    // 0x140fc0407: xor r14, r13
    r14 = t37;

    // 0x140fc0419: sete dil
    rdi = t38;

    // 0x140fc041d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140fc042f: mov r11, r12
    r11 = v2673;

    // 0x140fc0432: mov rax, rdx
    rax = v3250;

    // 0x140fc0435: xor rax, r8
    rax = v3252;

    // 0x140fc043c: mov rcx, rax
    rcx = v3265;

    // 0x140fc0443: mov r12, rax
    r12 = v3265;

    // 0x140fc044d: and edi, r10d
    rdi = t39;

    // 0x140fc045b: mov rax, r12
    rax = v3320;

    // 0x140fc045e: mov r8, rdx
    r8 = v3250;

    // 0x140fc046b: xor r8, r12
    r8 = v3328;

    // 0x140fc0472: mov rcx, r8
    rcx = v3337;

    // 0x140fc0479: mov r10, r8
    r10 = v3337;

    // 0x140fc048d: mov r14, rdx
    r14 = v3250;

    // 0x140fc04a1: xor r14, r12
    r14 = v3397;

    // 0x140fc04a8: mov rcx, r14
    rcx = v3406;

    // 0x140fc04af: mov r8, r14
    r8 = v3406;

    // 0x140fc04f2: xor rdx, r14
    rdx = v3491;

    // 0x140fc04f9: mov rcx, rdx
    rcx = v3500;

    // 0x140fc0500: mov r12, rdx
    r12 = v3500;

    // 0x140fc0511: mov r14, qword ptr [rbp - 0x10]
    r14 = v2883;

    // 0x140fc0546: or sil, cl
    rsi = t40;

    // 0x140fc0550: or rax, r10
    rax = v3612;

    // 0x140fc0564: imul rcx, rax
    rcx = v3637;

    // 0x140fc0575: imul rsi, qword ptr [r11 + 0x120]
    rsi = v2057;

    // 0x140fc058e: imul rdi, rsi
    rdi = t41;

    // 0x140fc0592: add rdi, qword ptr [r11 + 0xc0]
    rdi = t42;

    // 0x140fc05a0: mov rdx, qword ptr [r11 + 0x50]
    rdx = v2054;

    // 0x140fc05a4: mov rsi, rbx
    rsi = v3141;

    // 0x140fc05a7: sub rsi, rdx
    rsi = t43;

    // 0x140fc05b3: mov r8, rdi
    r8 = v3714;

    // 0x140fc05ec: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x140fc05f3: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x140fc05fb: mov rax, qword ptr [r11 + 0x30]
    rax = v2050;

    // 0x140fc0603: mov rcx, qword ptr [r11 + 0xa8]
    rcx = v2315;

    // 0x140fc060a: mov rax, qword ptr [r11 + 0xf8]
    rax = v2053;

    // 0x140fc0618: mov rax, qword ptr [r11 + 0x170]
    rax = v2049;

    // 0x140fc0626: mov rax, qword ptr [rbp - 0x68]
    rax = v3108;

    // 0x140fc0645: mov r9, rsi
    r9 = v3697;

    // 0x140fc0648: sub r9, r8
    r9 = t44;

    // 0x140fc0655: add r14, r9
    r14 = t45;

    // 0x140fc065c: add r8, rdx
    r8 = t46;

    // 0x140fc065f: add r8, r14
    r8 = v3896;

    // 0x140fc067f: mov r9, rsi
    r9 = v3697;

    // 0x140fc0682: sub r9, r8
    r9 = t47;

    // 0x140fc068f: add r14, r9
    r14 = t48;

    // 0x140fc0696: add r8, rdx
    r8 = t49;

    // 0x140fc0699: add r8, r14
    r8 = v3966;

    // 0x140fc06b9: mov r9, rsi
    r9 = v3697;

    // 0x140fc06bc: sub r9, r8
    r9 = t50;

    // 0x140fc06c9: add r14, r9
    r14 = t51;

    // 0x140fc06d0: add r8, rdx
    r8 = t52;

    // 0x140fc06d3: add r8, r14
    r8 = v4036;

    // 0x140fc06f3: mov r9, rsi
    r9 = v3697;

    // 0x140fc06f6: sub r9, r8
    r9 = t53;

    // 0x140fc0703: add r14, r9
    r14 = t54;

    // 0x140fc070a: add r8, rdx
    r8 = t55;

    // 0x140fc070d: add r8, r14
    r8 = v4106;

    // 0x140fc072d: mov r9, rsi
    r9 = v3697;

    // 0x140fc0730: sub r9, r8
    r9 = t56;

    // 0x140fc073d: add r14, r9
    r14 = t57;

    // 0x140fc0744: add r8, rdx
    r8 = t58;

    // 0x140fc074e: add r8, r14
    r8 = v4176;

    // 0x140fc075b: mov r11, qword ptr [rbp - 0x48]
    r11 = v2972;

    // 0x140fc076d: mov r10, r15
    r10 = v2794;

    // 0x140fc0773: sub rsi, r8
    rsi = t59;

    // 0x140fc0780: add r9, rsi
    r9 = t60;

    // 0x140fc0787: add r8, rdx
    r8 = t61;

    // 0x140fc078a: add r8, r9
    r8 = v4251;

    // 0x140fc07b7: mov rdx, rcx
    rdx = v3810;

    // 0x140fc07bd: mov r8, rbx
    r8 = v4304;

    // 0x140fc07d7: add rsi, r9
    rsi = v4336;

    // 0x140fc07f7: mov r8, rbx
    r8 = v4304;

    // 0x140fc0811: add rsi, r9
    rsi = v4406;

    // 0x140fc0831: mov r8, rbx
    r8 = v4304;

    // 0x140fc084b: add rsi, r9
    rsi = v4476;

    // 0x140fc086b: mov r8, rbx
    r8 = v4304;

    // 0x140fc0885: add rsi, r9
    rsi = v4546;

    // 0x140fc08a5: mov r8, rbx
    r8 = v4304;

    // 0x140fc08bf: add rsi, r9
    rsi = v4616;

    // 0x140fc08dd: mov r8, rbx
    r8 = v4304;

    // 0x140fc08f7: add rsi, r9
    rsi = v4678;

    // 0x140fc0917: mov r8, rbx
    r8 = v4304;

    // 0x140fc0931: add rsi, r9
    rsi = v4748;

    // 0x140fc0951: mov r8, rbx
    r8 = v4304;

    // 0x140fc096b: add rsi, r9
    rsi = v4818;

    // 0x140fc098a: mov r8, rbx
    r8 = v4304;

    // 0x140fc099d: mov r8, rdi
    r8 = v4876;

    // 0x140fc09a0: mov r12, qword ptr [rbp - 0x20]
    r12 = v2913;

    // 0x140fc09a4: imul r8, r12
    r8 = v4884;

    // 0x140fc09d8: mov r15, qword ptr [rbp - 0x28]
    r15 = v2827;

    // 0x140fc09dc: imul r14, r15
    r14 = v4919;

    // 0x140fc09eb: add rsi, rdi
    rsi = v4976;

    // 0x140fc09ee: mov r9, r11
    r9 = v4205;

    // 0x140fc09f1: mov rdi, r11
    rdi = v4205;

    // 0x140fc09f4: sub rdi, rax
    rdi = v4998;

    // 0x140fc09f7: imul rdi, r15
    rdi = v5000;

    // 0x140fc09fb: add rdi, rax
    rdi = v5008;

    // 0x140fc0a32: imul rdi, rcx
    rdi = v5052;

    // 0x140fc0a43: xor r9, r8
    r9 = t62;

    // 0x140fc0a46: imul r9, r8
    r9 = t63;

    // 0x140fc0a4a: mov rcx, r9
    rcx = v5092;

    // 0x140fc0a4d: shr rcx, 0x3c
    rcx = t64;

    // 0x140fc0a51: mov rsi, r9
    rsi = v5092;

    // 0x140fc0a54: shr rsi, 0x20
    rsi = t65;

    // 0x140fc0a58: shr rsi, cl
    rsi = t66;

    // 0x140fc0a65: xor rsi, r9
    rsi = t67;

    // 0x140fc0a68: imul rsi, r8
    rsi = t68;

    // 0x140fc0a6c: xor rsi, r13
    rsi = t69;

    // 0x140fc0a6f: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3250;

    // 0x140fc0a76: mov r8, r13
    r8 = v5158;

    // 0x140fc0a83: xor r8, r9
    r8 = v5162;

    // 0x140fc0a8a: mov rcx, r8
    rcx = v5171;

    // 0x140fc0a91: mov rdi, r8
    rdi = v5171;

    // 0x140fc0a98: shr rdi, cl
    rdi = v5186;

    // 0x140fc0aa5: add rax, rsi
    rax = t70;

    // 0x140fc0aaf: mov r8, r13
    r8 = v5158;

    // 0x140fc0abc: xor r8, r9
    r8 = v5223;

    // 0x140fc0ac3: mov rcx, r8
    rcx = v5232;

    // 0x140fc0aca: mov rsi, r8
    rsi = v5232;

    // 0x140fc0ad1: shr rsi, cl
    rsi = v5247;

    // 0x140fc0ade: mov r8, r13
    r8 = v5158;

    // 0x140fc0aeb: xor r8, r9
    r8 = v5281;

    // 0x140fc0af2: mov rcx, r8
    rcx = v5290;

    // 0x140fc0af9: mov rbx, r8
    rbx = v5290;

    // 0x140fc0b10: mov r11, rcx
    r11 = v5321;

    // 0x140fc0b38: imul rax, qword ptr [rbp - 0x50]
    rax = t71;

    // 0x140fc0b51: sub rdi, rax
    rdi = t72;

    // 0x140fc0b54: imul rdi, rcx
    rdi = v5405;

    // 0x140fc0b58: mov rcx, r11
    rcx = v5328;

    // 0x140fc0b61: mov r8, r13
    r8 = v5158;

    // 0x140fc0b6e: xor r8, r9
    r8 = v5430;

    // 0x140fc0b75: mov rcx, r8
    rcx = v5439;

    // 0x140fc0b7c: mov r14, r8
    r14 = v5439;

    // 0x140fc0bac: mov r11, rdx
    r11 = v5520;

    // 0x140fc0bb3: mov r8, r13
    r8 = v5158;

    // 0x140fc0bc0: xor r8, r9
    r8 = v5528;

    // 0x140fc0bc7: mov rcx, r8
    rcx = v5537;

    // 0x140fc0bce: mov rbx, r8
    rbx = v5537;

    // 0x140fc0be9: add rdi, rax
    rdi = t73;

    // 0x140fc0bec: sub rbx, rdi
    rbx = t74;

    // 0x140fc0bf9: add rax, rbx
    rax = t75;

    // 0x140fc0bfc: mov rsi, r13
    rsi = v5158;

    // 0x140fc0c09: xor rsi, r8
    rsi = v5630;

    // 0x140fc0c10: mov rcx, rsi
    rcx = v5639;

    // 0x140fc0c17: mov rdx, rsi
    rdx = v5639;

    // 0x140fc0c25: add rax, rdi
    rax = v5602;

    // 0x140fc0c2f: mov rdi, r13
    rdi = v5158;

    // 0x140fc0c32: mov r12, r13
    r12 = v5158;

    // 0x140fc0c3f: xor rdi, r8
    rdi = v5695;

    // 0x140fc0c46: mov rcx, rdi
    rcx = v5704;

    // 0x140fc0c4d: mov rsi, rdi
    rsi = v5704;

    // 0x140fc0c61: mov rdi, r13
    rdi = v5158;

    // 0x140fc0c6e: xor rdi, r8
    rdi = v5753;

    // 0x140fc0c75: mov rcx, rdi
    rcx = v5762;

    // 0x140fc0c7c: mov r9, rdi
    r9 = v5762;

    // 0x140fc0cba: sub rdi, rax
    rdi = t76;

    // 0x140fc0cc1: imul rdi, r8
    rdi = v5838;

    // 0x140fc0cc5: mov r13, r8
    r13 = v5846;

    // 0x140fc0cd6: mov r8, r12
    r8 = v5693;

    // 0x140fc0ce3: xor r8, r9
    r8 = v5883;

    // 0x140fc0cea: mov rcx, r8
    rcx = v5892;

    // 0x140fc0cf1: mov r14, r8
    r14 = v5892;

    // 0x140fc0d23: mov rsi, r12
    rsi = v5693;

    // 0x140fc0d30: xor rsi, r9
    rsi = v5964;

    // 0x140fc0d37: mov rcx, rsi
    rcx = v5973;

    // 0x140fc0d3e: mov r11, rsi
    r11 = v5973;

    // 0x140fc0d52: mov rcx, r11
    rcx = v6013;

    // 0x140fc0d55: sub rcx, rax
    rcx = t77;

    // 0x140fc0d58: sub rcx, rdi
    rcx = t78;

    // 0x140fc0d65: add r9, rcx
    r9 = t79;

    // 0x140fc0d68: mov rdx, r12
    rdx = v5693;

    // 0x140fc0d75: xor rdx, r14
    rdx = v6050;

    // 0x140fc0d7c: mov rcx, rdx
    rcx = v6059;

    // 0x140fc0d83: mov r8, rdx
    r8 = v6059;

    // 0x140fc0da0: lea rcx, [rdi + r9]
    rcx = v5848;

    // 0x140fc0da4: add rcx, rax
    rcx = t80;

    // 0x140fc0da7: mov rdx, r8
    rdx = v6099;

    // 0x140fc0daa: sub rdx, rax
    rdx = t81;

    // 0x140fc0dad: sub rdx, rdi
    rdx = t82;

    // 0x140fc0db0: sub rdx, r9
    rdx = v6141;

    // 0x140fc0db3: mov rax, qword ptr [rbp - 0x10]
    rax = v2883;

    // 0x140fc0dc7: sub rax, rcx
    rax = t83;

    // 0x140fc0dce: mov r9, rsi
    r9 = v6166;

    // 0x140fc0dd5: sub rdx, rax
    rdx = v6149;

    // 0x140fc0de2: add rdi, rdx
    rdi = t84;

    // 0x140fc0de5: add rcx, qword ptr [rbp - 0x60]
    rcx = t85;

    // 0x140fc0de9: add rcx, rax
    rcx = v6213;

    // 0x140fc0df6: add rax, rcx
    rax = t86;

    // 0x140fc0df9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3572;

    // 0x140fc0e01: add rax, rdi
    rax = v6231;

    // 0x140fc0e15: mov rbx, r10
    rbx = v4220;

    // 0x140fc0e1c: mov rax, qword ptr [rbp - 0x30]
    rax = v3784;

    // 0x140fc0e20: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3810;

    // 0x140fc0e27: sub rax, rdi
    rax = t87;

    // 0x140fc0e2a: sub rax, rcx
    rax = t88;

    // 0x140fc0e2d: mov rsi, rax
    rsi = v6298;

    // 0x140fc0e3a: add rax, rsi
    rax = t89;

    // 0x140fc0e4d: or r15, r13
    r15 = v5852;

    // 0x140fc0e50: mov rcx, r9
    rcx = v6182;

    // 0x140fc0e53: or rcx, rdx
    rcx = v6239;

    // 0x140fc0e5a: mov rdx, r15
    rdx = v6336;

    // 0x140fc0e5d: or rdx, rcx
    rdx = v6363;

    // 0x140fc0e64: mov r10, qword ptr [rbp - 0x40]
    r10 = v5385;

    // 0x140fc0e68: or r10, qword ptr [rbp - 0x20]
    r10 = v6383;

    // 0x140fc0e6f: imul rax, r10
    rax = v6310;

    // 0x140fc0e73: add rdi, rax
    rdi = t90;

    // 0x140fc0e7d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3693;

    // 0x140fc0e84: add eax, ecx
    rax = t91;

    // 0x140fc0e86: add eax, 0x9873f2b2
    rax = t92;

    // 0x140fc0e95: imul r9, rax
    r9 = t93;

    // 0x140fc0ea3: imul rdx, rax
    rdx = t94;

    // 0x140fc0ea7: mov rax, qword ptr [rbp - 0x18]
    rax = v3797;

    // 0x140fc0eab: sub rax, rcx
    rax = t95;

    // 0x140fc0eae: imul rax, r10
    rax = v6454;

    // 0x140fc0eb2: add rax, rcx
    rax = t96;

    // 0x140fc0eb9: add rdx, rcx
    rdx = t97;

    // 0x140fc0ebc: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3619;

    // 0x140fc0ec3: imul rdx, rcx
    rdx = v6485;

    // 0x140fc0ec7: add rdx, r9
    rdx = t98;

    // 0x140fc0ed1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3812;

    // 0x140fc0ed8: add r9d, esi
    r9 = t99;

    // 0x140fc0edb: and r9d, 0x7fff
    r9 = t100;

    // 0x140fc0ee2: mov r14d, esi
    r14 = t101;

    // 0x140fc0ee5: shr r14d, 0xf
    r14 = t102;

    // 0x140fc0ef0: seta r13b
    r13 = t103;

    // 0x140fc0ef4: add r14d, r13d
    r14 = t104;

    // 0x140fc0ef7: mov eax, r14d
    rax = t104;

    // 0x140fc0efa: shl eax, 0xf
    rax = t105;

    // 0x140fc0efd: or eax, r9d
    rax = t106;

    // 0x140fc0f00: mov r9d, esi
    r9 = t107;

    // 0x140fc0f03: shr r9d, 0x1e
    r9 = t108;

    // 0x140fc0f0e: sete r14b
    r14 = t109;

    // 0x140fc0f12: and r13b, r14b
    r13 = t110;

    // 0x140fc0f15: add r13b, r9b
    r13 = t111;

    // 0x140fc0f18: movzx r9d, r13b
    r9 = t112;

    // 0x140fc0f1c: shl r9d, 0x1e
    r9 = t113;

    // 0x140fc0f20: and eax, 0x3fffffff
    rax = t114;

    // 0x140fc0f25: or eax, r9d
    rax = t115;

    // 0x140fc0f32: imul r9, rax
    r9 = t116;

    // 0x140fc0f40: imul r13, rax
    r13 = t117;

    // 0x140fc0f44: add r13, rsi
    r13 = t118;

    // 0x140fc0f47: imul r13, rcx
    r13 = v6660;

    // 0x140fc0f4b: add r13, r9
    r13 = t119;

    // 0x140fc0f4e: mov rax, qword ptr [rbp - 0x88]
    rax = v5502;

    // 0x140fc0f6a: mov r12, qword ptr [rbp - 0x68]
    r12 = v3108;

    // 0x140fc0f6e: imul rsi, r12
    rsi = t120;

    // 0x140fc0f8b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5121;

    // 0x140fc0f96: mov rax, qword ptr [rbp - 0xd0]
    rax = v3254;

    // 0x140fc0f9d: mov r9, qword ptr [rbp - 0x10]
    r9 = v6245;

    // 0x140fc0fa8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6466;

    // 0x140fc0fbb: mov r13, rax
    r13 = v6723;

    // 0x140fc0fc8: or rcx, r15
    rcx = v6336;

    // 0x140fc0fcb: imul rcx, r12
    rcx = v6693;

    // 0x140fc0fd9: mov rax, rcx
    rax = v6811;

    // 0x140fc0fdc: imul rax, rdi
    rax = t121;

    // 0x140fc0fe0: add rax, rsi
    rax = t122;

    // 0x140fc0fed: imul rcx, rdx
    rcx = t123;

    // 0x140fc0ffb: imul rdx, r12
    rdx = t124;

    // 0x140fc0fff: imul r12, rdi
    r12 = t125;

    // 0x140fc1003: add rdx, rcx
    rdx = t126;

    // 0x140fc1006: add r12, rcx
    r12 = t127;

    // 0x140fc1009: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6166;

    // 0x140fc1011: add rax, rdx
    rax = v6823;

    // 0x140fc1014: sub r12, rdx
    r12 = v6855;

    // 0x140fc1017: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3572;

    // 0x140fc101f: add r12, rax
    r12 = v6869;

    // 0x140fc1029: mov rax, qword ptr [rbp - 0xe0]
    rax = v3653;

    // 0x140fc1045: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2972;

    // 0x140fc1049: sub rax, rcx
    rax = t128;

    // 0x140fc104c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5385;

    // 0x140fc1050: imul rax, rdi
    rax = v6931;

    // 0x140fc1054: sub r14, rcx
    r14 = t128;

    // 0x140fc1057: sub r14, rax
    r14 = t129;

    // 0x140fc105a: mov r9, qword ptr [rbp - 0x20]
    r9 = v5566;

    // 0x140fc1062: add r14, rax
    r14 = v6941;

    // 0x140fc1065: add rcx, r14
    rcx = t130;

    // 0x140fc1068: neg r14
    r14 = t131;

    // 0x140fc106b: imul r14, qword ptr [rbp - 0x30]
    r14 = v6983;

    // 0x140fc1070: add r14, rcx
    r14 = t132;

    // 0x140fc1088: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3825;

    // 0x140fc108f: sub rdx, rax
    rdx = t133;

    // 0x140fc109c: add rcx, rdx
    rcx = t134;

    // 0x140fc109f: imul rcx, r10
    rcx = v7035;

    // 0x140fc10b0: add rdx, rcx
    rdx = t135;

    // 0x140fc10c4: mov r10, qword ptr [rbp - 0x80]
    r10 = v5846;

    // 0x140fc10c8: imul rax, r10
    rax = v7076;

    // 0x140fc10dc: mov r11, qword ptr [rbp - 0x28]
    r11 = v5955;

    // 0x140fc10e4: sub rax, rcx
    rax = v7080;

    // 0x140fc10fb: sub rax, rdx
    rax = v7130;

    // 0x140fc1119: imul rax, r10
    rax = v7160;

    // 0x140fc1121: add rax, rcx
    rax = v7166;

    // 0x140fc1124: add rax, rdx
    rax = v7174;

    // 0x140fc1134: add rcx, rsi
    rcx = v7192;

    // 0x140fc1148: imul rcx, qword ptr [rbp - 0x50]
    rcx = t136;

    // 0x140fc1157: add rax, rcx
    rax = t137;

    // 0x140fc115a: imul rax, rdi
    rax = v7227;

    // 0x140fc115e: sub rcx, rax
    rcx = t138;

    // 0x140fc116b: add rdx, rcx
    rdx = t139;

    // 0x140fc1172: sub rcx, rdx
    rcx = v7239;

    // 0x140fc1175: mov r8, rdx
    r8 = v7257;

    // 0x140fc1182: add rdx, rcx
    rdx = t140;

    // 0x140fc1185: imul rdx, r10
    rdx = v7273;

    // 0x140fc1189: sub rcx, rdx
    rcx = t141;

    // 0x140fc1196: add rsi, rcx
    rsi = t142;

    // 0x140fc119d: sub rcx, rsi
    rcx = v7285;

    // 0x140fc11aa: add rdi, rcx
    rdi = t143;

    // 0x140fc11b2: add rax, qword ptr [rbp - 0xe8]
    rax = t144;

    // 0x140fc11b9: add rax, r8
    rax = v7329;

    // 0x140fc11bc: add rax, rdx
    rax = t145;

    // 0x140fc11bf: add rax, rsi
    rax = v7345;

    // 0x140fc11c2: add rax, rdi
    rax = v7353;

    // 0x140fc11cf: add rcx, rax
    rcx = t146;

    // 0x140fc11d2: add rcx, qword ptr [rbp - 0x10]
    rcx = t147;

    // 0x140fc11d6: mov r12, r13
    r12 = v6784;

    // 0x140fc11e0: pop rbp
    rbp = v2057;

    // 0x142149736: mov rbp, rsp
    rbp = v7402;

    // 0x142149740: mov rax, qword ptr [r12]
    rax = v6725;

    // 0x14214974b: mov rax, qword ptr [r12 + 8]
    rax = v6403;

    // 0x142149754: mov rax, qword ptr [r12 + 0x30]
    rax = v6749;

    // 0x14214975d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142149765: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7200;

    // 0x142149781: mov rcx, r11
    rcx = v7476;

    // 0x1421497e1: mov r9, rsi
    r9 = v7465;

    // 0x1421497f0: imul rcx, rdx
    rcx = v7498;

    // 0x1421497f4: mov rdx, qword ptr [r12 + 0x50]
    rdx = v6499;

    // 0x142149800: mov rdx, rdi
    rdx = v7463;

    // 0x142149809: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142149815: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14214981d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14214982c: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x142149838: mov rcx, qword ptr [r12 + 0x100]
    rcx = v6891;

    // 0x142149847: mov rcx, qword ptr [r12 + 0x120]
    rcx = v6910;

    // 0x142149856: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142149865: mov rcx, qword ptr [r12 + 0x158]
    rcx = v6995;

    // 0x14214988f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7057;

    // 0x1421498b0: mov rcx, rdx
    rcx = v7613;

    // 0x1421498b3: mov r10, rdx
    r10 = v7613;

    // 0x1421498dd: imul rdx, r8
    rdx = v7820;

    // 0x142149943: imul rdx, r8
    rdx = v7927;

    // 0x142149961: mov rsi, r15
    rsi = v7967;

    // 0x142149967: mov rdx, rsi
    rdx = v7971;

    // 0x14214996a: mov r14, rsi
    r14 = v7971;

    // 0x14214999a: mov r10, rax
    r10 = v8024;

    // 0x14214999d: add rsi, rdx
    rsi = v8003;

    // 0x1421499a3: imul rsi, r8
    rsi = v8045;

    // 0x1421499c5: mov rdx, r14
    rdx = v7981;

    // 0x1421499ec: add rdx, rsi
    rdx = v8120;

    // 0x142149a09: imul rdx, r8
    rdx = v8132;

    // 0x142149a1e: mov rdx, r14
    rdx = v7981;

    // 0x142149a45: add rdx, rsi
    rdx = v8213;

    // 0x142149a48: imul rdx, r8
    rdx = v8225;

    // 0x142149a6a: mov r13, r9
    r13 = v7579;

    // 0x142149a6d: mov rdx, r14
    rdx = v7981;

    // 0x142149a70: mov rbx, r14
    rbx = v7981;

    // 0x142149a97: mov r9, r10
    r9 = v8035;

    // 0x142149aa2: add r14, rsi
    r14 = v8315;

    // 0x142149ab2: mov rdx, rbx
    rdx = v8274;

    // 0x142149ad9: add r10, rsi
    r10 = v8387;

    // 0x142149af4: mov rax, r15
    rax = v7967;

    // 0x142149b1d: imul r14, r8
    r14 = v8340;

    // 0x142149b21: imul r10, r8
    r10 = v8399;

    // 0x142149b2c: mov r8, qword ptr [rbp - 0x80]
    r8 = v7765;

    // 0x142149b30: mov rax, r8
    rax = v8537;

    // 0x142149b41: mov rcx, r8
    rcx = v8537;

    // 0x142149b5a: mov r15, r8
    r15 = v8537;

    // 0x142149b7b: mov rsi, r8
    rsi = v8537;

    // 0x142149b7e: xor rsi, r11
    rsi = v8639;

    // 0x142149b85: mov rcx, rsi
    rcx = v8650;

    // 0x142149b8c: mov rdi, rsi
    rdi = v8650;

    // 0x142149ba0: mov rdx, r8
    rdx = v8537;

    // 0x142149ba3: xor rdx, r9
    rdx = v8679;

    // 0x142149baa: mov rcx, rdx
    rcx = v8690;

    // 0x142149bb1: mov rax, rdx
    rax = v8690;

    // 0x142149be3: mov rdx, r8
    rdx = v8537;

    // 0x142149be6: mov r9, r8
    r9 = v8537;

    // 0x142149be9: xor rdx, rax
    rdx = v8757;

    // 0x142149bf0: mov rcx, rdx
    rcx = v8770;

    // 0x142149bf7: mov r8, rdx
    r8 = v8770;

    // 0x142149c22: mov r8, r9
    r8 = v8761;

    // 0x142149c25: xor r8, rdx
    r8 = v8826;

    // 0x142149c2c: mov rcx, r8
    rcx = v8837;

    // 0x142149c33: mov r11, r8
    r11 = v8837;

    // 0x142149c66: mov rax, qword ptr [rbp - 0xa0]
    rax = v7672;

    // 0x142149c81: mov r9, qword ptr [rbp - 0x50]
    r9 = v8518;

    // 0x142149c85: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8409;

    // 0x142149ca8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8480;

    // 0x142149cb0: add rax, rcx
    rax = v8977;

    // 0x142149cc0: mov r8, qword ptr [rbp - 0x48]
    r8 = v8440;

    // 0x142149cc4: mov rdx, r8
    rdx = v9038;

    // 0x142149cda: mov r11, qword ptr [rbp - 0x10]
    r11 = v8035;

    // 0x142149ce2: add rcx, rsi
    rcx = v9060;

    // 0x142149ce5: mov r15, qword ptr [rbp - 0x20]
    r15 = v7556;

    // 0x142149ce9: imul rax, r15
    rax = v9021;

    // 0x142149d00: mov r9, qword ptr [rbp - 0x78]
    r9 = v7537;

    // 0x142149d04: imul rax, r9
    rax = v9106;

    // 0x142149d1d: mov rax, r8
    rax = v9038;

    // 0x142149d20: mov rbx, r8
    rbx = v9038;

    // 0x142149d33: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7644;

    // 0x142149d3a: mov rsi, rdi
    rsi = v9164;

    // 0x142149d3d: mov r8, qword ptr [rbp - 0x68]
    r8 = v7711;

    // 0x142149d41: sub rsi, r8
    rsi = t148;

    // 0x142149d44: add rcx, rsi
    rcx = t149;

    // 0x142149d51: add rax, rcx
    rax = t150;

    // 0x142149d58: add rax, rdx
    rax = v9188;

    // 0x142149d78: add rcx, rsi
    rcx = t151;

    // 0x142149d7f: mov rbx, r11
    rbx = v9068;

    // 0x142149d82: add rcx, rdx
    rcx = v9235;

    // 0x142149d85: imul rax, r15
    rax = v9200;

    // 0x142149d89: sub rcx, rax
    rcx = t152;

    // 0x142149d96: add rdx, rcx
    rdx = t153;

    // 0x142149d99: add rax, r8
    rax = t154;

    // 0x142149d9c: imul rdx, r9
    rdx = v9271;

    // 0x142149da0: mov r11, r9
    r11 = v9114;

    // 0x142149db4: mov r14, qword ptr [rbp - 0x18]
    r14 = v7981;

    // 0x142149db8: mov rax, r14
    rax = v9304;

    // 0x142149dec: add rcx, rsi
    rcx = v9345;

    // 0x142149dfc: mov rax, r14
    rax = v9304;

    // 0x142149e16: add rdx, rsi
    rdx = v9398;

    // 0x142149e19: imul rcx, r15
    rcx = v9357;

    // 0x142149e37: imul rsi, r11
    rsi = v9428;

    // 0x142149e58: mov rcx, rdi
    rcx = v9164;

    // 0x142149e5f: sub rcx, r9
    rcx = v9483;

    // 0x142149e75: imul rsi, r15
    rsi = v9504;

    // 0x142149e89: add rsi, r9
    rsi = v9529;

    // 0x142149e8c: imul rdx, r11
    rdx = v9543;

    // 0x142149e9a: mov rax, qword ptr [rbp - 0x28]
    rax = v7659;

    // 0x142149e9e: mov r10, rax
    r10 = v9565;

    // 0x142149ea1: xor r10, r9
    r10 = v9563;

    // 0x142149ea8: mov rcx, r10
    rcx = v9576;

    // 0x142149eaf: mov rdi, r10
    rdi = v9576;

    // 0x142149ecd: mov r10, rax
    r10 = v9565;

    // 0x142149ed0: xor r10, r9
    r10 = v9624;

    // 0x142149ed7: mov rcx, r10
    rcx = v9635;

    // 0x142149ede: mov rsi, r10
    rsi = v9635;

    // 0x142149ee5: shr rsi, cl
    rsi = v9650;

    // 0x142149f09: mov rbx, rax
    rbx = v9565;

    // 0x142149f0c: xor rbx, r10
    rbx = v9692;

    // 0x142149f13: mov rcx, rbx
    rcx = v9703;

    // 0x142149f1a: mov rdi, rbx
    rdi = v9703;

    // 0x142149f38: mov rbx, rax
    rbx = v9565;

    // 0x142149f3b: xor rbx, r10
    rbx = v9750;

    // 0x142149f42: mov rcx, rbx
    rcx = v9761;

    // 0x142149f49: mov r14, rbx
    r14 = v9761;

    // 0x142149f8a: xor rax, r10
    rax = v9842;

    // 0x142149f91: mov rcx, rax
    rcx = v9851;

    // 0x142149f98: mov rbx, rax
    rbx = v9851;

    // 0x142149fbf: mov r14, rsi
    r14 = v9915;

    // 0x142149fcc: mov rax, qword ptr [rbp - 0x30]
    rax = v7631;

    // 0x142149fd0: mov rbx, rax
    rbx = v9921;

    // 0x142149fd3: xor rbx, r10
    rbx = t155;

    // 0x142149fd6: imul rbx, r10
    rbx = t156;

    // 0x142149fda: mov rcx, rbx
    rcx = v9932;

    // 0x142149fdd: shr rcx, 0x3c
    rcx = t157;

    // 0x142149fe1: mov rsi, rbx
    rsi = v9932;

    // 0x142149fe4: shr rsi, 0x20
    rsi = t158;

    // 0x142149fe8: shr rsi, cl
    rsi = t159;

    // 0x14214a000: xor rsi, rbx
    rsi = t160;

    // 0x14214a003: imul rsi, r10
    rsi = t161;

    // 0x14214a011: mov rdi, rax
    rdi = v9921;

    // 0x14214a014: mov rbx, rax
    rbx = v9921;

    // 0x14214a017: xor rdi, rdx
    rdi = t162;

    // 0x14214a01a: imul rdi, rdx
    rdi = t163;

    // 0x14214a01e: mov rcx, rdi
    rcx = v10016;

    // 0x14214a021: shr rcx, 0x3c
    rcx = t164;

    // 0x14214a025: mov rax, rdi
    rax = v10016;

    // 0x14214a028: shr rax, 0x20
    rax = t165;

    // 0x14214a02c: shr rax, cl
    rax = t166;

    // 0x14214a02f: xor rax, rdi
    rax = t167;

    // 0x14214a032: imul rax, rdx
    rax = t168;

    // 0x14214a036: xor rax, rsi
    rax = t169;

    // 0x14214a043: mov rdi, rbx
    rdi = v10007;

    // 0x14214a046: xor rdi, rdx
    rdi = t170;

    // 0x14214a049: imul rdi, rdx
    rdi = t171;

    // 0x14214a04d: mov rcx, rdi
    rcx = v10074;

    // 0x14214a050: shr rcx, 0x3c
    rcx = t172;

    // 0x14214a054: mov r10, rdi
    r10 = v10074;

    // 0x14214a057: shr r10, 0x20
    r10 = t173;

    // 0x14214a05b: shr r10, cl
    r10 = t174;

    // 0x14214a068: xor rcx, rax
    rcx = t175;

    // 0x14214a06b: xor r10, rdi
    r10 = t176;

    // 0x14214a06e: imul r10, rdx
    r10 = t177;

    // 0x14214a072: xor r10, rsi
    r10 = t178;

    // 0x14214a07f: xor rax, r10
    rax = t179;

    // 0x14214a082: or rax, rcx
    rax = t180;

    // 0x14214a08f: mov rdi, rbx
    rdi = v10007;

    // 0x14214a092: xor rdi, rdx
    rdi = t181;

    // 0x14214a095: imul rdi, rdx
    rdi = t182;

    // 0x14214a099: mov rcx, rdi
    rcx = v10157;

    // 0x14214a09c: shr rcx, 0x3c
    rcx = t183;

    // 0x14214a0a0: mov r10, rdi
    r10 = v10157;

    // 0x14214a0a3: shr r10, 0x20
    r10 = t184;

    // 0x14214a0a7: shr r10, cl
    r10 = t185;

    // 0x14214a0aa: xor r10, rdi
    r10 = t186;

    // 0x14214a0ad: imul r10, rdx
    r10 = t187;

    // 0x14214a0b1: xor r10, rsi
    r10 = t188;

    // 0x14214a0be: xor rcx, r10
    rcx = t189;

    // 0x14214a0c5: mov r14, r13
    r14 = v8270;

    // 0x14214a0e0: sub rdx, r9
    rdx = v10250;

    // 0x14214a0e3: imul rdx, rdi
    rdx = v10252;

    // 0x14214a0ea: or rcx, rax
    rcx = t190;

    // 0x14214a0ed: sete r8b
    r8 = t191;

    // 0x14214a0fb: mov rdi, rbx
    rdi = v10007;

    // 0x14214a0fe: xor rdi, rax
    rdi = t192;

    // 0x14214a101: imul rdi, rax
    rdi = t193;

    // 0x14214a105: mov rcx, rdi
    rcx = v10291;

    // 0x14214a108: shr rcx, 0x3c
    rcx = t194;

    // 0x14214a10c: mov r10, rdi
    r10 = v10291;

    // 0x14214a10f: shr r10, 0x20
    r10 = t195;

    // 0x14214a113: shr r10, cl
    r10 = t196;

    // 0x14214a116: xor r10, rdi
    r10 = t197;

    // 0x14214a119: imul r10, rax
    r10 = t198;

    // 0x14214a11d: xor r10, rsi
    r10 = t199;

    // 0x14214a127: add rdx, r9
    rdx = v10260;

    // 0x14214a12a: mov rcx, r10
    rcx = v10331;

    // 0x14214a12d: sub rcx, rdx
    rcx = t200;

    // 0x14214a13a: add rax, rcx
    rax = t201;

    // 0x14214a13d: mov rcx, r15
    rcx = v9082;

    // 0x14214a140: and r8d, ecx
    r8 = t202;

    // 0x14214a14a: imul rax, r8
    rax = t203;

    // 0x14214a14e: add rax, rdx
    rax = t204;

    // 0x14214a15b: mov r10, qword ptr [rbp - 0x38]
    r10 = v9120;

    // 0x14214a15f: mov rdi, r10
    rdi = v10419;

    // 0x14214a162: xor rdi, rdx
    rdi = v10417;

    // 0x14214a169: mov rcx, rdi
    rcx = v10430;

    // 0x14214a170: mov rsi, rdi
    rsi = v10430;

    // 0x14214a184: mov rbx, r10
    rbx = v10419;

    // 0x14214a187: xor rbx, r9
    rbx = v10459;

    // 0x14214a18e: mov rcx, rbx
    rcx = v10470;

    // 0x14214a195: mov r15, rbx
    r15 = v10470;

    // 0x14214a1bf: mov r8, r13
    r8 = v10534;

    // 0x14214a1c2: sub r8, rax
    r8 = t205;

    // 0x14214a1cf: lea r14, [rax + r8]
    r14 = v10409;

    // 0x14214a1dd: sub r9, r14
    r9 = t206;

    // 0x14214a1e7: imul r9, rcx
    r9 = v10563;

    // 0x14214a209: mov r15, r10
    r15 = v10419;

    // 0x14214a20c: mov rdx, r10
    rdx = v10419;

    // 0x14214a20f: xor r15, rbx
    r15 = v10608;

    // 0x14214a216: mov rcx, r15
    rcx = v10621;

    // 0x14214a21d: mov r12, r15
    r12 = v10621;

    // 0x14214a253: mov r15, r10
    r15 = v10419;

    // 0x14214a256: xor r15, rbx
    r15 = v10690;

    // 0x14214a25d: mov rcx, r15
    rcx = v10701;

    // 0x14214a264: mov r12, r15
    r12 = v10701;

    // 0x14214a2a7: xor rdx, rdi
    rdx = v10782;

    // 0x14214a2ae: mov rcx, rdx
    rcx = v10791;

    // 0x14214a2b5: mov r12, rdx
    r12 = v10791;

    // 0x14214a2c9: sub r12, rax
    r12 = t207;

    // 0x14214a2cc: sub r12, r8
    r12 = v10838;

    // 0x14214a2cf: sub r12, r9
    r12 = t208;

    // 0x14214a2dc: add rcx, r12
    rcx = t209;

    // 0x14214a2e3: mov r15, r10
    r15 = v10775;

    // 0x14214a2ea: add r14, r9
    r14 = t210;

    // 0x14214a2ed: add r14, rcx
    r14 = v10889;

    // 0x14214a2f0: sub r13, r14
    r13 = t211;

    // 0x14214a2f3: add rax, qword ptr [rbp - 0xa8]
    rax = t212;

    // 0x14214a2fa: add rax, r8
    rax = v10913;

    // 0x14214a2fd: add rax, r9
    rax = t213;

    // 0x14214a300: add rax, rcx
    rax = v10929;

    // 0x14214a30d: add rcx, rax
    rcx = t214;

    // 0x14214a310: mov rax, qword ptr [rbp - 0x10]
    rax = v8035;

    // 0x14214a31e: mov r12, rax
    r12 = v10964;

    // 0x14214a325: add rcx, r13
    rcx = v10947;

    // 0x14214a328: mov rax, rcx
    rax = v10983;

    // 0x14214a332: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7600;

    // 0x14214a339: mov r10, rbx
    r10 = v11004;

    // 0x14214a33c: neg r10
    r10 = t215;

    // 0x14214a349: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7437;

    // 0x14214a34d: imul rsi, rdx
    rsi = t216;

    // 0x14214a351: sub rdx, rbx
    rdx = t217;

    // 0x14214a354: mov r11, rbx
    r11 = v11004;

    // 0x14214a357: mov r13, qword ptr [rbp - 0x70]
    r13 = v8270;

    // 0x14214a364: mov r9, qword ptr [rbp - 0x38]
    r9 = v9120;

    // 0x14214a368: mov r8, r9
    r8 = v11053;

    // 0x14214a36e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9974;

    // 0x14214a376: mov r14, r10
    r14 = v11008;

    // 0x14214a379: sub r14, rdi
    r14 = v11070;

    // 0x14214a37c: add r8, r14
    r8 = v11072;

    // 0x14214a38b: add rsi, r14
    rsi = t218;

    // 0x14214a38e: add r9, r14
    r9 = v11072;

    // 0x14214a391: mov rbx, qword ptr [rbp - 0x40]
    rbx = v10232;

    // 0x14214a395: imul r8, rbx
    r8 = v11080;

    // 0x14214a399: add rdi, r8
    rdi = v11130;

    // 0x14214a39c: sub rsi, r8
    rsi = t219;

    // 0x14214a39f: sub r9, r8
    r9 = t220;

    // 0x14214a3a2: sub rdx, rdi
    rdx = t221;

    // 0x14214a3a5: lea rcx, [rdi + r11]
    rcx = t222;

    // 0x14214a3a9: mov r8, qword ptr [rbp - 0x18]
    r8 = v10521;

    // 0x14214a3ad: mov r11, r8
    r11 = v11168;

    // 0x14214a3b0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10380;

    // 0x14214a3b4: or r11, rdi
    r11 = v11172;

    // 0x14214a3be: imul rsi, r11
    rsi = t223;

    // 0x14214a3c2: add rcx, rsi
    rcx = t224;

    // 0x14214a3c5: sub r9, rsi
    r9 = t225;

    // 0x14214a3c8: sub rdx, rsi
    rdx = t226;

    // 0x14214a3cb: mov r14, qword ptr [rbp - 0x20]
    r14 = v10571;

    // 0x14214a3cf: imul r9, r14
    r9 = v11204;

    // 0x14214a3d3: add rcx, r9
    rcx = t227;

    // 0x14214a3d6: sub rdx, r9
    rdx = t228;

    // 0x14214a3d9: or r15, r12
    r15 = v10970;

    // 0x14214a3e0: mov r12, r15
    r12 = v11242;

    // 0x14214a3e7: add rdx, rcx
    rdx = v11226;

    // 0x14214a3ea: mov r13, qword ptr [rbp - 0xc8]
    r13 = v7387;

    // 0x14214a3f9: mov al, byte ptr [rbp - 5]
    rax = t229;

    // 0x14214a3fc: mov edx, eax
    rdx = t230;

    // 0x14214a3fe: or al, byte ptr [rbp - 6]
    rax = t229;

    // 0x14214a401: mov esi, eax
    rsi = t231;

    // 0x14214a403: mov rax, qword ptr [rbp - 0x60]
    rax = v7450;

    // 0x14214a407: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7698;

    // 0x14214a40e: sub rax, rcx
    rax = t232;

    // 0x14214a411: or dl, byte ptr [rbp - 1]
    rdx = t233;

    // 0x14214a41c: or r11, rdi
    r11 = v11172;

    // 0x14214a41f: mov r15d, r11d
    r15 = t202;

    // 0x14214a422: mov rsi, r8
    rsi = v11168;

    // 0x14214a425: or r15d, esi
    r15 = t202;

    // 0x14214a42e: and r15d, edx
    r15 = t234;

    // 0x14214a431: and r15d, 1
    r15 = t235;

    // 0x14214a435: or r15, r12
    r15 = v11377;

    // 0x14214a438: imul rax, r15
    rax = t236;

    // 0x14214a43c: add rax, rcx
    rax = t237;

    // 0x14214a451: mov r12, qword ptr [rbp - 0x80]
    r12 = v7765;

    // 0x14214a459: mov rax, qword ptr [rbp - 0x88]
    rax = v7600;

    // 0x14214a460: sub r12, rax
    r12 = t238;

    // 0x14214a463: or rdi, rbx
    rdi = t239;

    // 0x14214a466: imul rdi, r12
    rdi = t240;

    // 0x14214a46a: sub r10, rdi
    r10 = t241;

    // 0x14214a46d: add r10, r8
    r10 = v11445;

    // 0x14214a474: lea r8, [rdi + rax]
    r8 = t242;

    // 0x14214a478: add rdi, r10
    rdi = v11441;

    // 0x14214a47b: neg rdi
    rdi = t243;

    // 0x14214a47e: mov r12, rdi
    r12 = v11475;

    // 0x14214a481: sub r12, rax
    r12 = t244;

    // 0x14214a484: add r12, qword ptr [rbp - 0x98]
    r12 = t245;

    // 0x14214a48b: add r12, qword ptr [rbp - 0xd0]
    r12 = t246;

    // 0x14214a492: imul rdx, rax
    rdx = t247;

    // 0x14214a496: add r10, r8
    r10 = v11465;

    // 0x14214a499: imul r12, r14
    r12 = v11501;

    // 0x14214a49d: sub rdi, r12
    rdi = t248;

    // 0x14214a4a0: add r10, r12
    r10 = t249;

    // 0x14214a4a3: add rdx, rdi
    rdx = t250;

    // 0x14214a4ab: sub rdx, rdi
    rdx = v11541;

    // 0x14214a4ae: add r10, rdi
    r10 = v11533;

    // 0x14214a4b6: add r10, rdx
    r10 = v11561;

    // 0x14214a4b9: mov r9, qword ptr [rbp - 0x38]
    r9 = v9120;

    // 0x14214a4bd: mov rdx, r9
    rdx = v11581;

    // 0x14214a4c0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7711;

    // 0x14214a4c4: or rdx, rcx
    rdx = v11585;

    // 0x14214a4c7: lea rdi, [r9 + rcx]
    rdi = v11585;

    // 0x14214a4cb: mov r12, rdi
    r12 = v11594;

    // 0x14214a4d1: mov rdx, rcx
    rdx = v11585;

    // 0x14214a4de: and rdx, rsi
    rdx = t251;

    // 0x14214a4e1: and r12, rsi
    r12 = t252;

    // 0x14214a4e4: mov r8, r9
    r8 = v11581;

    // 0x14214a4eb: mov rax, rcx
    rax = v11585;

    // 0x14214a4ee: shr rax, 0x23
    rax = t253;

    // 0x14214a4f5: or ecx, eax
    rcx = t254;

    // 0x14214a4fa: adc r8d, eax
    r8 = t255;

    // 0x14214a503: sbb r8d, ecx
    r8 = t256;

    // 0x14214a506: shl r8, 0x23
    r8 = t257;

    // 0x14214a50a: or r8, rdi
    r8 = v11693;

    // 0x14214a50d: mov rax, r8
    rax = v11700;

    // 0x14214a510: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7646;

    // 0x14214a517: sub rax, rsi
    rax = t258;

    // 0x14214a51a: imul rax, rbx
    rax = v11711;

    // 0x14214a528: imul rdx, rsi
    rdx = t259;

    // 0x14214a52c: sub rdx, rax
    rdx = t260;

    // 0x14214a52f: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t261;

    // 0x14214a537: add rdx, rax
    rdx = t262;

    // 0x14214a53a: mov rax, r9
    rax = v11581;

    // 0x14214a55a: and r12, rcx
    r12 = v11771;

    // 0x14214a577: lea rax, [rdx + rsi]
    rax = t263;

    // 0x14214a57b: neg rdx
    rdx = t264;

    // 0x14214a57e: mov rcx, rdx
    rcx = v11849;

    // 0x14214a581: sub rcx, rsi
    rcx = t265;

    // 0x14214a588: add rdi, r9
    rdi = v11805;

    // 0x14214a58b: add rdi, rcx
    rdi = v11859;

    // 0x14214a58e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10571;

    // 0x14214a592: imul rdi, rbx
    rdi = v11882;

    // 0x14214a596: add rax, rdi
    rax = t266;

    // 0x14214a599: sub rdx, rdi
    rdx = t267;

    // 0x14214a5a1: add rdx, rax
    rdx = v11896;

    // 0x14214a5ab: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10380;

    // 0x14214a5af: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7672;

    // 0x14214a5b6: imul rcx, rdi
    rcx = t268;

    // 0x14214a5c4: imul rax, rcx
    rax = t269;

    // 0x14214a5c8: add rax, rdi
    rax = t270;

    // 0x14214a5d5: imul rdx, rdi
    rdx = t271;

    // 0x14214a5e3: imul rdi, rcx
    rdi = t272;

    // 0x14214a5e7: add rdx, rdi
    rdx = t273;

    // 0x14214a5ea: mov r9, qword ptr [rbp - 0x18]
    r9 = v10521;

    // 0x14214a5ee: mov rcx, r9
    rcx = v11977;

    // 0x14214a5f5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10775;

    // 0x14214a5f9: mov r10, rsi
    r10 = v11985;

    // 0x14214a5fc: or r10, rbx
    r10 = v11890;

    // 0x14214a5ff: sub rdi, rcx
    rdi = v11965;

    // 0x14214a602: imul rdi, r10
    rdi = v11996;

    // 0x14214a606: add rax, rcx
    rax = v11949;

    // 0x14214a609: sub rdx, rcx
    rdx = v11969;

    // 0x14214a60c: add rax, rdi
    rax = t274;

    // 0x14214a60f: sub rdx, rdi
    rdx = t275;

    // 0x14214a612: mov r14, qword ptr [rbp - 0x10]
    r14 = v10964;

    // 0x14214a61a: add rdx, rax
    rdx = v12024;

    // 0x14214a62a: mov al, byte ptr [rbp - 4]
    rax = t276;

    // 0x14214a62d: or al, byte ptr [rbp - 1]
    rax = t276;

    // 0x14214a630: mov dl, byte ptr [rbp - 2]
    rdx = t277;

    // 0x14214a633: or dl, byte ptr [rbp - 3]
    rdx = t277;

    // 0x14214a636: or dl, al
    rdx = t277;

    // 0x14214a63f: or rcx, r14
    rcx = v12040;

    // 0x14214a64c: mov rax, qword ptr [rbp - 0xe8]
    rax = v7685;

    // 0x14214a653: imul rdx, rax
    rdx = t278;

    // 0x14214a65b: add rdx, rax
    rdx = v12117;

    // 0x14214a66f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7711;

    // 0x14214a673: imul rcx, rdx
    rcx = t279;

    // 0x14214a677: sub rdx, r8
    rdx = t280;

    // 0x14214a67a: imul r11, rdx
    r11 = t281;

    // 0x14214a67e: add r8, r11
    r8 = t282;

    // 0x14214a681: sub rcx, r8
    rcx = t283;

    // 0x14214a688: add r8, rcx
    r8 = v12166;

    // 0x14214a695: mov r9, qword ptr [rbp - 0x70]
    r9 = v8270;

    // 0x14214a69c: sub rdi, r8
    rdi = t284;

    // 0x14214a6a9: add r10, rdi
    r10 = t285;

    // 0x14214a6ac: add rcx, r11
    rcx = v12162;

    // 0x14214a6af: sub rdx, rcx
    rdx = t286;

    // 0x14214a6b2: imul r10, rbx
    r10 = v12215;

    // 0x14214a6b6: sub rdx, r10
    rdx = t287;

    // 0x14214a6b9: lea rcx, [r8 + r10]
    rcx = t288;

    // 0x14214a6bd: neg r8
    r8 = t289;

    // 0x14214a6c0: sub r8, r10
    r8 = t290;

    // 0x14214a6c7: add rcx, rdx
    rcx = v12251;

    // 0x14214a6ca: sub r8, rdx
    r8 = v12261;

    // 0x14214a6d7: add rdx, r8
    rdx = t291;

    // 0x14214a6de: add rdx, rcx
    rdx = v12273;

    // 0x14214a6e8: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7737;

    // 0x14214a6ef: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7843;

    // 0x14214a6f6: sub r8, rsi
    r8 = v12324;

    // 0x14214a6f9: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7724;

    // 0x14214a700: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7864;

    // 0x14214a707: sbb rdx, rcx
    rdx = v12336;

    // 0x14214a70a: mov rax, qword ptr [rbp - 0x78]
    rax = v7537;

    // 0x14214a714: or rax, r14
    rax = v12355;

    // 0x14214a71b: mov rdi, rdx
    rdi = v12369;

    // 0x14214a721: add rdx, rdi
    rdx = v12373;

    // 0x14214a724: add rax, rsi
    rax = v12322;

    // 0x14214a738: mov rax, qword ptr [rbp - 0x110]
    rax = v7750;

    // 0x14214a73f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9293;

    // 0x14214a743: sub rax, rcx
    rax = v12426;

    // 0x14214a746: imul rax, r15
    rax = t292;

    // 0x14214a74a: add rax, rcx
    rax = v12438;

    // 0x14214a75e: mov r11, qword ptr [rbp - 0x48]
    r11 = v9974;

    // 0x14214a770: add rcx, rax
    rcx = v12469;

    // 0x14214a773: imul rcx, qword ptr [rbp - 0x40]
    rcx = v12471;

    // 0x14214a788: imul rdx, qword ptr [rbp - 0x30]
    rdx = t293;

    // 0x14214a78d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v7424;

    // 0x14214a794: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10331;

    // 0x14214a79b: add rsi, r10
    rsi = t294;

    // 0x14214a7a8: sub rdi, rsi
    rdi = t295;

    // 0x14214a7ab: mov rbx, rsi
    rbx = v12509;

    // 0x14214a7ae: sub rax, rdx
    rax = t296;

    // 0x14214a7bb: lea rsi, [rax + r8]
    rsi = t297;

    // 0x14214a7bf: mov r9, qword ptr [rbp - 0x18]
    r9 = v10521;

    // 0x14214a7c7: or r9, r14
    r9 = v12040;

    // 0x14214a7d8: add rdi, rbx
    rdi = t298;

    // 0x14214a7db: add rdi, r9
    rdi = v12560;

    // 0x14214a7ef: add rdi, r10
    rdi = t299;

    // 0x14214a807: sub rax, rsi
    rax = v12529;

    // 0x14214a814: add r9, rax
    r9 = t300;

    // 0x14214a817: imul r9, qword ptr [rbp - 0x20]
    r9 = v12624;

    // 0x14214a81c: sub rax, r9
    rax = t301;

    // 0x14214a829: add r10, rax
    r10 = t302;

    // 0x14214a831: sub rax, r10
    rax = v12636;

    // 0x14214a834: add rax, r8
    rax = t303;

    // 0x14214a83b: add rdi, qword ptr [rbp - 0x90]
    rdi = v7644;

    // 0x14214a845: add rdi, rdx
    rdi = t304;

    // 0x14214a848: add rdi, rsi
    rdi = v12694;

    // 0x14214a84b: add rdi, r9
    rdi = t305;

    // 0x14214a84e: add rdi, r10
    rdi = v12710;

    // 0x14214a851: add rdi, rax
    rdi = v12718;

    // 0x14214a854: add rdi, qword ptr [rbp - 0xb8]
    rdi = t306;

    // 0x14214a865: add rax, rdi
    rax = t307;

    // 0x14214a868: mov r12, r13
    r12 = v11274;

    // 0x14214a872: pop rbp
    rbp = v7397;

    // 0x140409c53: mov rsp, r12
    rsp = v12752;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11266;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11395;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11573;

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
    r9 = v11916;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6672;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12046;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12127;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12303;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12442;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12786;

    // 0x14014ff7b: mov rax, rcx
    rax = v12780;

    // 0x14014ff88: mov r10, rsi
    r10 = v12914;

    // 0x14014ff8b: imul r10, r8
    r10 = t308;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12922;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t309;

    // 0x14014ff96: mov rcx, r10
    rcx = v12922;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t310;

    // 0x14014ff9d: shr rbx, cl
    rbx = t311;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12836;

    // 0x14014ffa3: xor rbx, r10
    rbx = t312;

    // 0x14014ffa6: imul rbx, r8
    rbx = t313;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t314;

    // 0x14014ffad: shl rax, 0x30
    rax = t315;

    // 0x14014ffb1: or rax, r9
    rax = t316;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t317;

    // 0x14014ffc9: neg rcx
    rcx = t318;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t319;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t320;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t321;

    // 0x14014fff8: imul rdx, rbx
    rdx = t322;

    // 0x140150003: sub r9, rdx
    r9 = t323;

    // 0x140150006: mov rdx, rax
    rdx = v12978;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t324;
    *(uint8_t*)0x7fff001fee4e = t325;
    *(uint8_t*)0x7fff001fee4d = t326;
    *(uint8_t*)0x7fff001fee4c = t327;
    *(uint8_t*)0x7fff001fee4b = t328;
    *(uint8_t*)0x7fff001fee4a = t329;
    *(uint8_t*)0x7fff001fee49 = t330;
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
    *(uint8_t*)0x7fff001fee77 = t331;
    *(uint8_t*)0x7fff001fee76 = t332;
    *(uint8_t*)0x7fff001fee75 = t333;
    *(uint8_t*)0x7fff001fee74 = t334;
    *(uint8_t*)0x7fff001fee73 = t335;
    *(uint8_t*)0x7fff001fee72 = t336;
    *(uint8_t*)0x7fff001fee71 = t337;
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
    *(uint8_t*)0x7fff001fee97 = t338;
    *(uint8_t*)0x7fff001fee96 = t339;
    *(uint8_t*)0x7fff001fee95 = t340;
    *(uint8_t*)0x7fff001fee94 = t341;
    *(uint8_t*)0x7fff001fee93 = t342;
    *(uint8_t*)0x7fff001fee92 = t343;
    *(uint8_t*)0x7fff001fee91 = t344;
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
    *(uint8_t*)0x7fff001feecf = t345;
    *(uint8_t*)0x7fff001feece = t346;
    *(uint8_t*)0x7fff001feecd = t347;
    *(uint8_t*)0x7fff001feecc = t348;
    *(uint8_t*)0x7fff001feecb = t349;
    *(uint8_t*)0x7fff001feeca = t350;
    *(uint8_t*)0x7fff001feec9 = t351;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t352;
    *(uint8_t*)0x7fff001fee26 = t353;
    *(uint8_t*)0x7fff001fee25 = t354;
    *(uint8_t*)0x7fff001fee24 = t355;
    *(uint8_t*)0x7fff001fee23 = t356;
    *(uint8_t*)0x7fff001fee22 = t357;
    *(uint8_t*)0x7fff001fee21 = t358;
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
    *(uint8_t*)0x7fff001fef2f = t359;
    *(uint8_t*)0x7fff001fef2e = t360;
    *(uint8_t*)0x7fff001fef2d = t361;
    *(uint8_t*)0x7fff001fef2c = t362;
    *(uint8_t*)0x7fff001fef2b = t363;
    *(uint8_t*)0x7fff001fef2a = t364;
    *(uint8_t*)0x7fff001fef29 = t365;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t366;
    *(uint8_t*)0x7fff001fef3e = t367;
    *(uint8_t*)0x7fff001fef3d = t368;
    *(uint8_t*)0x7fff001fef3c = t369;
    *(uint8_t*)0x7fff001fef3b = t370;
    *(uint8_t*)0x7fff001fef3a = t371;
    *(uint8_t*)0x7fff001fef39 = t372;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t373;
    *(uint8_t*)0x7fff001fef46 = t374;
    *(uint8_t*)0x7fff001fef45 = t375;
    *(uint8_t*)0x7fff001fef44 = t376;
    *(uint8_t*)0x7fff001fef43 = t377;
    *(uint8_t*)0x7fff001fef42 = t378;
    *(uint8_t*)0x7fff001fef41 = t379;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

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
    *(uint8_t*)0x7fff001fef67 = t380;
    *(uint8_t*)0x7fff001fef66 = t381;
    *(uint8_t*)0x7fff001fef65 = t382;
    *(uint8_t*)0x7fff001fef64 = t383;
    *(uint8_t*)0x7fff001fef63 = t384;
    *(uint8_t*)0x7fff001fef62 = t385;
    *(uint8_t*)0x7fff001fef61 = t386;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t387;
    *(uint8_t*)0x7fff001fef96 = t388;
    *(uint8_t*)0x7fff001fef95 = t389;
    *(uint8_t*)0x7fff001fef94 = t390;
    *(uint8_t*)0x7fff001fef93 = t391;
    *(uint8_t*)0x7fff001fef92 = t392;
    *(uint8_t*)0x7fff001fef91 = t393;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t394;
    *(uint8_t*)0x7fff001fef9e = t395;
    *(uint8_t*)0x7fff001fef9d = t396;
    *(uint8_t*)0x7fff001fef9c = t397;
    *(uint8_t*)0x7fff001fef9b = t398;
    *(uint8_t*)0x7fff001fef9a = t399;
    *(uint8_t*)0x7fff001fef99 = t400;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t401;
    *(uint8_t*)0x7fff001fefb6 = t402;
    *(uint8_t*)0x7fff001fefb5 = t403;
    *(uint8_t*)0x7fff001fefb4 = t404;
    *(uint8_t*)0x7fff001fefb3 = t405;
    *(uint8_t*)0x7fff001fefb2 = t406;
    *(uint8_t*)0x7fff001fefb1 = t407;
    *(uint64_t*)0x7fff001fefb0 = v2049;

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

    // 0x14049694a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d278eb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d278fc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fc0273: push rbp
    *(uint8_t*)0x7fff001fee37 = t380;
    *(uint8_t*)0x7fff001fee36 = t381;
    *(uint8_t*)0x7fff001fee35 = t382;
    *(uint8_t*)0x7fff001fee34 = t383;
    *(uint8_t*)0x7fff001fee33 = t384;
    *(uint8_t*)0x7fff001fee32 = t385;
    *(uint8_t*)0x7fff001fee31 = t386;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fc0298: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4114e24ce256eeab;

    // 0x140fc02ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0x27aa2c1e7ef09db2;

    // 0x140fc02b1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x140fc02bf: cmp r15, rax
    *(bytes<0>*)<sym> = 0x27aa2c1e7ef09db1;

    // 0x140fc02d0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9cd345c0086b915d;

    // 0x140fc02e3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9cd345c0086b915e;

    // 0x140fc02e9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2883;

    // 0x140fc02f9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4114e24ce256eeac;

    // 0x140fc0302: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2913;

    // 0x140fc0381: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t408;
    *(uint8_t*)0x7fff001fedee = t409;
    *(uint8_t*)0x7fff001feded = t410;
    *(uint8_t*)0x7fff001fedec = t411;
    *(uint8_t*)0x7fff001fedeb = t412;
    *(uint8_t*)0x7fff001fedea = t413;
    *(uint8_t*)0x7fff001fede9 = t414;
    *(uint64_t*)0x7fff001fede8 = v2972;

    // 0x140fc03a8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t415;
    *(uint8_t*)0x7fff001fedce = t416;
    *(uint8_t*)0x7fff001fedcd = t417;
    *(uint8_t*)0x7fff001fedcc = t418;
    *(uint8_t*)0x7fff001fedcb = t419;
    *(uint8_t*)0x7fff001fedca = t420;
    *(uint8_t*)0x7fff001fedc9 = t421;
    *(uint64_t*)0x7fff001fedc8 = v3108;

    // 0x140fc0416: cmp r14, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x140fc044d: and edi, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x140fc0450: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t424;
    *(uint8_t*)0x7fff001fede6 = t425;
    *(uint8_t*)0x7fff001fede5 = t426;
    *(uint8_t*)0x7fff001fede4 = t427;
    *(uint8_t*)0x7fff001fede3 = t428;
    *(uint8_t*)0x7fff001fede2 = t429;
    *(uint8_t*)0x7fff001fede1 = t430;
    *(uint64_t*)0x7fff001fede0 = v3295;

    // 0x140fc0490: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3250;

    // 0x140fc04d0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3324;

    // 0x140fc0525: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xda4018ac5a445498;

    // 0x140fc0539: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3572;

    // 0x140fc0553: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3619;

    // 0x140fc057d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t431;
    *(uint8_t*)0x7fff001fed56 = t432;
    *(uint8_t*)0x7fff001fed55 = t433;
    *(uint8_t*)0x7fff001fed54 = t434;
    *(uint8_t*)0x7fff001fed53 = t435;
    *(uint8_t*)0x7fff001fed52 = t436;
    *(uint8_t*)0x7fff001fed51 = t437;
    *(uint64_t*)0x7fff001fed50 = v3653;

    // 0x140fc0599: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t438;
    *(uint8_t*)0x7fff001fed4e = t439;
    *(uint8_t*)0x7fff001fed4d = t440;
    *(uint8_t*)0x7fff001fed4c = t441;
    *(uint8_t*)0x7fff001fed4b = t442;
    *(uint8_t*)0x7fff001fed4a = t443;
    *(uint8_t*)0x7fff001fed49 = t444;
    *(uint64_t*)0x7fff001fed48 = v3674;

    // 0x140fc05e5: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3254;

    // 0x140fc05ef: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3771;

    // 0x140fc05f7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t445;
    *(uint8_t*)0x7fff001fee06 = t446;
    *(uint8_t*)0x7fff001fee05 = t447;
    *(uint8_t*)0x7fff001fee04 = t448;
    *(uint8_t*)0x7fff001fee03 = t449;
    *(uint8_t*)0x7fff001fee02 = t450;
    *(uint8_t*)0x7fff001fee01 = t451;
    *(uint64_t*)0x7fff001fee00 = v3784;

    // 0x140fc05ff: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t452;
    *(uint8_t*)0x7fff001fee1e = t453;
    *(uint8_t*)0x7fff001fee1d = t454;
    *(uint8_t*)0x7fff001fee1c = t455;
    *(uint8_t*)0x7fff001fee1b = t456;
    *(uint8_t*)0x7fff001fee1a = t457;
    *(uint8_t*)0x7fff001fee19 = t458;
    *(uint64_t*)0x7fff001fee18 = v3797;

    // 0x140fc0611: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t459;
    *(uint8_t*)0x7fff001fed76 = t460;
    *(uint8_t*)0x7fff001fed75 = t461;
    *(uint8_t*)0x7fff001fed74 = t462;
    *(uint8_t*)0x7fff001fed73 = t463;
    *(uint8_t*)0x7fff001fed72 = t464;
    *(uint8_t*)0x7fff001fed71 = t465;
    *(uint64_t*)0x7fff001fed70 = v3812;

    // 0x140fc061f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t466;
    *(uint8_t*)0x7fff001fed5e = t467;
    *(uint8_t*)0x7fff001fed5d = t468;
    *(uint8_t*)0x7fff001fed5c = t469;
    *(uint8_t*)0x7fff001fed5b = t470;
    *(uint8_t*)0x7fff001fed5a = t471;
    *(uint8_t*)0x7fff001fed59 = t472;
    *(uint64_t*)0x7fff001fed58 = v3825;

    // 0x140fc0632: movdqu xmmword ptr [r8 + rdx], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x140fc066c: movdqu xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x140fc06a6: movdqu xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x140fc06e0: movdqu xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x140fc071a: movdqu xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x0;
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint128_t*)0x40 = 0x0;

    // 0x140fc0747: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t473;
    *(uint8_t*)0x7fff001fed7e = t474;
    *(uint8_t*)0x7fff001fed7d = t475;
    *(uint8_t*)0x7fff001fed7c = t476;
    *(uint8_t*)0x7fff001fed7b = t477;
    *(uint8_t*)0x7fff001fed7a = t478;
    *(uint8_t*)0x7fff001fed79 = t479;
    *(uint64_t*)0x7fff001fed78 = v3693;

    // 0x140fc075f: mov qword ptr [r9 + r8], r11
    *(uint8_t*)0x57 = t480;
    *(uint8_t*)0x56 = t481;
    *(uint8_t*)0x55 = t482;
    *(uint8_t*)0x54 = t483;
    *(uint8_t*)0x53 = t484;
    *(uint8_t*)0x52 = t485;
    *(uint8_t*)0x51 = t486;
    *(uint64_t*)0x50 = v4205;

    // 0x140fc07a6: mov dword ptr [r9 + r8], esi
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint8_t*)0x58 = 0x0;
    *(uint32_t*)0x58 = 0x0;

    // 0x140fc07e4: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint8_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x0;

    // 0x140fc081e: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0x0;

    // 0x140fc0858: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x0;

    // 0x140fc0892: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x140fc08cc: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x7fff001ff0f7 = t480;
    *(uint8_t*)0x7fff001ff0f6 = t481;
    *(uint8_t*)0x7fff001ff0f5 = t482;
    *(uint8_t*)0x7fff001ff0f4 = t483;
    *(uint8_t*)0x7fff001ff0f3 = t484;
    *(uint8_t*)0x7fff001ff0f2 = t485;
    *(uint8_t*)0x7fff001ff0f1 = t486;
    *(uint64_t*)0x7fff001ff0f0 = v4205;

    // 0x140fc0904: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x140fc093e: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x140fc0978: movdqu xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x140fc09ce: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3810;

    // 0x140fc0a08: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff0a7 = t487;
    *(uint8_t*)0x7fff001ff0a6 = t488;
    *(uint8_t*)0x7fff001ff0a5 = t489;
    *(uint8_t*)0x7fff001ff0a4 = t490;
    *(uint8_t*)0x7fff001ff0a3 = t491;
    *(uint8_t*)0x7fff001ff0a2 = t492;
    *(uint8_t*)0x7fff001ff0a1 = t493;
    *(uint64_t*)0x7fff001ff0a0 = v5012;

    // 0x140fc0a5e: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5121;

    // 0x140fc0b13: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5321;

    // 0x140fc0b31: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5361;

    // 0x140fc0b43: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5385;

    // 0x140fc0ba2: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5502;

    // 0x140fc0bdb: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5566;

    // 0x140fc0cc8: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5846;

    // 0x140fc0d0f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7230858f92fc8143;

    // 0x140fc0d98: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v5955;

    // 0x140fc0dd1: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6166;

    // 0x140fc0e04: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t494;
    *(uint8_t*)0x7fff001fee26 = t495;
    *(uint8_t*)0x7fff001fee25 = t496;
    *(uint8_t*)0x7fff001fee24 = t497;
    *(uint8_t*)0x7fff001fee23 = t498;
    *(uint8_t*)0x7fff001fee22 = t499;
    *(uint8_t*)0x7fff001fee21 = t500;
    *(uint64_t*)0x7fff001fee20 = v6245;

    // 0x140fc0e18: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4220;

    // 0x140fc0e56: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6345;

    // 0x140fc0e60: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6365;

    // 0x140fc0e84: add eax, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x140fc0e86: add eax, 0x9873f2b2
    *(bytes<0>*)<sym> = t502;

    // 0x140fc0eb5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t503;
    *(uint8_t*)0x7fff001fee1e = t504;
    *(uint8_t*)0x7fff001fee1d = t505;
    *(uint8_t*)0x7fff001fee1c = t506;
    *(uint8_t*)0x7fff001fee1b = t507;
    *(uint8_t*)0x7fff001fee1a = t508;
    *(uint8_t*)0x7fff001fee19 = t509;
    *(uint64_t*)0x7fff001fee18 = v6466;

    // 0x140fc0ed8: add r9d, esi
    *(bytes<0>*)<sym> = t510;

    // 0x140fc0edb: and r9d, 0x7fff
    *(bytes<0>*)<sym> = t511;

    // 0x140fc0ee2: mov r14d, esi
    *(bytes<0>*)<sym> = t510;

    // 0x140fc0ee5: shr r14d, 0xf
    *(bytes<0>*)<sym> = t512;

    // 0x140fc0eec: cmp ax, r9w
    *(bytes<0>*)<sym> = t513;

    // 0x140fc0ef4: add r14d, r13d
    *(bytes<0>*)<sym> = t514;

    // 0x140fc0efa: shl eax, 0xf
    *(bytes<0>*)<sym> = t515;

    // 0x140fc0efd: or eax, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x140fc0f00: mov r9d, esi
    *(bytes<0>*)<sym> = t510;

    // 0x140fc0f03: shr r9d, 0x1e
    *(bytes<0>*)<sym> = t517;

    // 0x140fc0f07: test r14d, 0x7fff
    *(bytes<0>*)<sym> = t518;

    // 0x140fc0f18: movzx r9d, r13b
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x140fc0f1c: shl r9d, 0x1e
    *(bytes<0>*)<sym> = t521;

    // 0x140fc0f20: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t522;

    // 0x140fc0f25: or eax, r9d
    *(bytes<0>*)<sym> = t523;

    // 0x140fc0fa1: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t524;
    *(uint8_t*)0x7fff001fee46 = t525;
    *(uint8_t*)0x7fff001fee45 = t526;
    *(uint8_t*)0x7fff001fee44 = t527;
    *(uint8_t*)0x7fff001fee43 = t528;
    *(uint8_t*)0x7fff001fee42 = t529;
    *(uint8_t*)0x7fff001fee41 = t530;
    *(uint64_t*)0x7fff001fee40 = v6725;

    // 0x140fc0fa4: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t531;
    *(uint8_t*)0x7fff001fee4e = t532;
    *(uint8_t*)0x7fff001fee4d = t533;
    *(uint8_t*)0x7fff001fee4c = t534;
    *(uint8_t*)0x7fff001fee4b = t535;
    *(uint8_t*)0x7fff001fee4a = t536;
    *(uint8_t*)0x7fff001fee49 = t537;
    *(uint64_t*)0x7fff001fee48 = v6403;

    // 0x140fc0fac: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t538;
    *(uint8_t*)0x7fff001fee76 = t539;
    *(uint8_t*)0x7fff001fee75 = t540;
    *(uint8_t*)0x7fff001fee74 = t541;
    *(uint8_t*)0x7fff001fee73 = t542;
    *(uint8_t*)0x7fff001fee72 = t543;
    *(uint8_t*)0x7fff001fee71 = t544;
    *(uint64_t*)0x7fff001fee70 = v6749;

    // 0x140fc0fb0: mov qword ptr [rax + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t545;
    *(uint8_t*)0x7fff001fee96 = t546;
    *(uint8_t*)0x7fff001fee95 = t547;
    *(uint8_t*)0x7fff001fee94 = t548;
    *(uint8_t*)0x7fff001fee93 = t549;
    *(uint8_t*)0x7fff001fee92 = t550;
    *(uint8_t*)0x7fff001fee91 = t551;
    *(uint64_t*)0x7fff001fee90 = v6499;

    // 0x140fc0fb4: mov qword ptr [rax + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t552;
    *(uint8_t*)0x7fff001fef3e = t553;
    *(uint8_t*)0x7fff001fef3d = t554;
    *(uint8_t*)0x7fff001fef3c = t555;
    *(uint8_t*)0x7fff001fef3b = t556;
    *(uint8_t*)0x7fff001fef3a = t557;
    *(uint8_t*)0x7fff001fef39 = t558;
    *(uint64_t*)0x7fff001fef38 = v6672;

    // 0x140fc1022: mov qword ptr [r13 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t559;
    *(uint8_t*)0x7fff001fef46 = t560;
    *(uint8_t*)0x7fff001fef45 = t561;
    *(uint8_t*)0x7fff001fef44 = t562;
    *(uint8_t*)0x7fff001fef43 = t563;
    *(uint8_t*)0x7fff001fef42 = t564;
    *(uint8_t*)0x7fff001fef41 = t565;
    *(uint64_t*)0x7fff001fef40 = v6891;

    // 0x140fc1030: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t566;
    *(uint8_t*)0x7fff001fef66 = t567;
    *(uint8_t*)0x7fff001fef65 = t568;
    *(uint8_t*)0x7fff001fef64 = t569;
    *(uint8_t*)0x7fff001fef63 = t570;
    *(uint8_t*)0x7fff001fef62 = t571;
    *(uint8_t*)0x7fff001fef61 = t572;
    *(uint64_t*)0x7fff001fef60 = v6910;

    // 0x140fc1073: mov qword ptr [r13 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t573;
    *(uint8_t*)0x7fff001fef9e = t574;
    *(uint8_t*)0x7fff001fef9d = t575;
    *(uint8_t*)0x7fff001fef9c = t576;
    *(uint8_t*)0x7fff001fef9b = t577;
    *(uint8_t*)0x7fff001fef9a = t578;
    *(uint8_t*)0x7fff001fef99 = t579;
    *(uint64_t*)0x7fff001fef98 = v6995;

    // 0x140fc10b3: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t580;
    *(uint8_t*)0x7fff001fefb6 = t581;
    *(uint8_t*)0x7fff001fefb5 = t582;
    *(uint8_t*)0x7fff001fefb4 = t583;
    *(uint8_t*)0x7fff001fefb3 = t584;
    *(uint8_t*)0x7fff001fefb2 = t585;
    *(uint8_t*)0x7fff001fefb1 = t586;
    *(uint64_t*)0x7fff001fefb0 = v7057;

    // 0x140fc1137: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7200;

    // 0x142149735: push rbp
    *(uint8_t*)0x7fff001fee37 = t587;
    *(uint8_t*)0x7fff001fee36 = t588;
    *(uint8_t*)0x7fff001fee35 = t589;
    *(uint8_t*)0x7fff001fee34 = t590;
    *(uint8_t*)0x7fff001fee33 = t591;
    *(uint8_t*)0x7fff001fee32 = t592;
    *(uint8_t*)0x7fff001fee31 = t593;
    *(uint64_t*)0x7fff001fee30 = v7397;

    // 0x142149744: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t594;
    *(uint8_t*)0x7fff001fed8e = t595;
    *(uint8_t*)0x7fff001fed8d = t596;
    *(uint8_t*)0x7fff001fed8c = t597;
    *(uint8_t*)0x7fff001fed8b = t598;
    *(uint8_t*)0x7fff001fed8a = t599;
    *(uint8_t*)0x7fff001fed89 = t600;
    *(uint64_t*)0x7fff001fed88 = v7424;

    // 0x142149750: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t601;
    *(uint8_t*)0x7fff001fedde = t602;
    *(uint8_t*)0x7fff001feddd = t603;
    *(uint8_t*)0x7fff001feddc = t604;
    *(uint8_t*)0x7fff001feddb = t605;
    *(uint8_t*)0x7fff001fedda = t606;
    *(uint8_t*)0x7fff001fedd9 = t607;
    *(uint64_t*)0x7fff001fedd8 = v7437;

    // 0x142149759: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t608;
    *(uint8_t*)0x7fff001fedd6 = t609;
    *(uint8_t*)0x7fff001fedd5 = t610;
    *(uint8_t*)0x7fff001fedd4 = t611;
    *(uint8_t*)0x7fff001fedd3 = t612;
    *(uint8_t*)0x7fff001fedd2 = t613;
    *(uint8_t*)0x7fff001fedd1 = t614;
    *(uint64_t*)0x7fff001fedd0 = v7450;

    // 0x1421497a1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb4b0a452d50466f;

    // 0x1421497a4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1421497b5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb4b0a452d504670;

    // 0x1421497c9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6c78bfea32e46f3e;

    // 0x1421497d0: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7556;

    // 0x1421497de: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6c78bfea32e46f3d;

    // 0x1421497e7: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1421497f9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t615;
    *(uint8_t*)0x7fff001fedae = t616;
    *(uint8_t*)0x7fff001fedad = t617;
    *(uint8_t*)0x7fff001fedac = t618;
    *(uint8_t*)0x7fff001fedab = t619;
    *(uint8_t*)0x7fff001fedaa = t620;
    *(uint8_t*)0x7fff001feda9 = t621;
    *(uint64_t*)0x7fff001feda8 = v7600;

    // 0x142149811: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t622;
    *(uint8_t*)0x7fff001fee06 = t623;
    *(uint8_t*)0x7fff001fee05 = t624;
    *(uint8_t*)0x7fff001fee04 = t625;
    *(uint8_t*)0x7fff001fee03 = t626;
    *(uint8_t*)0x7fff001fee02 = t627;
    *(uint8_t*)0x7fff001fee01 = t628;
    *(uint64_t*)0x7fff001fee00 = v7631;

    // 0x142149825: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t629;
    *(uint8_t*)0x7fff001fed56 = t630;
    *(uint8_t*)0x7fff001fed55 = t631;
    *(uint8_t*)0x7fff001fed54 = t632;
    *(uint8_t*)0x7fff001fed53 = t633;
    *(uint8_t*)0x7fff001fed52 = t634;
    *(uint8_t*)0x7fff001fed51 = t635;
    *(uint64_t*)0x7fff001fed50 = v7646;

    // 0x142149834: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v7659;

    // 0x142149840: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t636;
    *(uint8_t*)0x7fff001fed96 = t637;
    *(uint8_t*)0x7fff001fed95 = t638;
    *(uint8_t*)0x7fff001fed94 = t639;
    *(uint8_t*)0x7fff001fed93 = t640;
    *(uint8_t*)0x7fff001fed92 = t641;
    *(uint8_t*)0x7fff001fed91 = t642;
    *(uint64_t*)0x7fff001fed90 = v7672;

    // 0x14214984f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t643;
    *(uint8_t*)0x7fff001fed4e = t644;
    *(uint8_t*)0x7fff001fed4d = t645;
    *(uint8_t*)0x7fff001fed4c = t646;
    *(uint8_t*)0x7fff001fed4b = t647;
    *(uint8_t*)0x7fff001fed4a = t648;
    *(uint8_t*)0x7fff001fed49 = t649;
    *(uint64_t*)0x7fff001fed48 = v7685;

    // 0x14214985e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t650;
    *(uint8_t*)0x7fff001fed5e = t651;
    *(uint8_t*)0x7fff001fed5d = t652;
    *(uint8_t*)0x7fff001fed5c = t653;
    *(uint8_t*)0x7fff001fed5b = t654;
    *(uint8_t*)0x7fff001fed5a = t655;
    *(uint8_t*)0x7fff001fed59 = t656;
    *(uint64_t*)0x7fff001fed58 = v7698;

    // 0x14214986d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t657;
    *(uint8_t*)0x7fff001fedce = t658;
    *(uint8_t*)0x7fff001fedcd = t659;
    *(uint8_t*)0x7fff001fedcc = t660;
    *(uint8_t*)0x7fff001fedcb = t661;
    *(uint8_t*)0x7fff001fedca = t662;
    *(uint8_t*)0x7fff001fedc9 = t663;
    *(uint64_t*)0x7fff001fedc8 = v7711;

    // 0x142149879: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7724;

    // 0x142149888: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7737;

    // 0x142149897: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t664;
    *(uint8_t*)0x7fff001fed26 = t665;
    *(uint8_t*)0x7fff001fed25 = t666;
    *(uint8_t*)0x7fff001fed24 = t667;
    *(uint8_t*)0x7fff001fed23 = t668;
    *(uint8_t*)0x7fff001fed22 = t669;
    *(uint8_t*)0x7fff001fed21 = t670;
    *(uint64_t*)0x7fff001fed20 = v7750;

    // 0x1421498ac: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7765;

    // 0x1421498b6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v7613;

    // 0x1421498fb: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7843;

    // 0x14214990b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7864;

    // 0x142149920: movdqu xmmword ptr [rdx + r11], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x142149947: movdqu xmmword ptr [rdx + r11], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x14214998a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x1;
    *(uint64_t*)0x7fff001fed60 = v8003;

    // 0x1421499b4: mov dword ptr [rsi + r11], eax
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x30;
    *(uint32_t*)0x7fff001ff130 = 0x30;

    // 0x142149a0d: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v8151;

    // 0x142149a59: mov dword ptr [rdx + r11], eax
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x2;
    *(uint8_t*)0x7fff001ff148 = 0x40;
    *(uint32_t*)0x7fff001ff148 = 0x240;

    // 0x142149a73: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7981;

    // 0x142149a9a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v8035;

    // 0x142149ae9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8409;

    // 0x142149aed: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v7644;

    // 0x142149afa: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8440;

    // 0x142149b01: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v7387;

    // 0x142149b15: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8480;

    // 0x142149b19: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7537;

    // 0x142149b28: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v8518;

    // 0x142149b4e: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8561;

    // 0x142149c5d: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0xda;

    // 0x142149c74: mov qword ptr [r14 + rdi], rax
    *(uint8_t*)0x7fff001ff147 = t671;
    *(uint8_t*)0x7fff001ff146 = t672;
    *(uint8_t*)0x7fff001ff145 = t673;
    *(uint8_t*)0x7fff001ff144 = t674;
    *(uint8_t*)0x7fff001ff143 = t675;
    *(uint8_t*)0x7fff001ff142 = t676;
    *(uint8_t*)0x7fff001ff141 = t677;
    *(uint64_t*)0x7fff001ff140 = v8927;

    // 0x142149c78: movdqu xmmword ptr [r10 + rdi], xmm0
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint8_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x142149d0c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9120;

    // 0x142149e5b: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9293;

    // 0x142149fb8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe975068371bd098;

    // 0x142149ff5: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9605;

    // 0x142149ffc: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9974;

    // 0x14214a0c8: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xec;
    *(uint8_t*)0x7fff001fedc6 = 0x65;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x7e;
    *(uint8_t*)0x7fff001fedc3 = 0x35;
    *(uint8_t*)0x7fff001fedc2 = 0xb9;
    *(uint8_t*)0x7fff001fedc1 = 0x16;
    *(uint64_t*)0x7fff001fedc0 = v8270;

    // 0x14214a0d2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10232;

    // 0x14214a120: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t678;
    *(uint8_t*)0x7fff001fed76 = t679;
    *(uint8_t*)0x7fff001fed75 = t680;
    *(uint8_t*)0x7fff001fed74 = t681;
    *(uint8_t*)0x7fff001fed73 = t682;
    *(uint8_t*)0x7fff001fed72 = t683;
    *(uint8_t*)0x7fff001fed71 = t684;
    *(uint64_t*)0x7fff001fed70 = v10331;

    // 0x14214a140: and r8d, ecx
    *(bytes<0>*)<sym> = t685;

    // 0x14214a143: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t686;
    *(uint8_t*)0x7fff001fee06 = t687;
    *(uint8_t*)0x7fff001fee05 = t688;
    *(uint8_t*)0x7fff001fee04 = t689;
    *(uint8_t*)0x7fff001fee03 = t690;
    *(uint8_t*)0x7fff001fee02 = t691;
    *(uint8_t*)0x7fff001fee01 = t692;
    *(uint64_t*)0x7fff001fee00 = v10380;

    // 0x14214a1b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10521;

    // 0x14214a1e3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10571;

    // 0x14214a1fb: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14214a23e: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14214a285: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8f0213a6faabba5f;

    // 0x14214a292: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14214a2e6: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10775;

    // 0x14214a321: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10964;

    // 0x14214a32b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t693;
    *(uint8_t*)0x7fff001fed7e = t694;
    *(uint8_t*)0x7fff001fed7d = t695;
    *(uint8_t*)0x7fff001fed7c = t696;
    *(uint8_t*)0x7fff001fed7b = t697;
    *(uint8_t*)0x7fff001fed7a = t698;
    *(uint8_t*)0x7fff001fed79 = t699;
    *(uint64_t*)0x7fff001fed78 = v10983;

    // 0x14214a3b7: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t700;
    *(uint8_t*)0x7fff001fed86 = t701;
    *(uint8_t*)0x7fff001fed85 = t702;
    *(uint8_t*)0x7fff001fed84 = t703;
    *(uint8_t*)0x7fff001fed83 = t690;
    *(uint8_t*)0x7fff001fed82 = t691;
    *(uint8_t*)0x7fff001fed81 = t692;
    *(uint64_t*)0x7fff001fed80 = v11174;

    // 0x14214a3e3: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11242;

    // 0x14214a3f1: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t704;
    *(uint8_t*)0x7fff001fee46 = t705;
    *(uint8_t*)0x7fff001fee45 = t706;
    *(uint8_t*)0x7fff001fee44 = t707;
    *(uint8_t*)0x7fff001fee43 = t708;
    *(uint8_t*)0x7fff001fee42 = t709;
    *(uint8_t*)0x7fff001fee41 = t710;
    *(uint64_t*)0x7fff001fee40 = v10991;

    // 0x14214a3f5: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t711;
    *(uint8_t*)0x7fff001fee4e = t712;
    *(uint8_t*)0x7fff001fee4d = t713;
    *(uint8_t*)0x7fff001fee4c = t714;
    *(uint8_t*)0x7fff001fee4b = t715;
    *(uint8_t*)0x7fff001fee4a = t716;
    *(uint8_t*)0x7fff001fee49 = t717;
    *(uint64_t*)0x7fff001fee48 = v11266;

    // 0x14214a3fc: mov edx, eax
    *(bytes<0>*)<sym> = t718;

    // 0x14214a401: mov esi, eax
    *(bytes<0>*)<sym> = t719;

    // 0x14214a42b: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0xda;

    // 0x14214a42e: and r15d, edx
    *(bytes<0>*)<sym> = t720;

    // 0x14214a431: and r15d, 1
    *(bytes<0>*)<sym> = t721;

    // 0x14214a43f: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t722;
    *(uint8_t*)0x7fff001fee76 = t723;
    *(uint8_t*)0x7fff001fee75 = t724;
    *(uint8_t*)0x7fff001fee74 = t725;
    *(uint8_t*)0x7fff001fee73 = t726;
    *(uint8_t*)0x7fff001fee72 = t727;
    *(uint8_t*)0x7fff001fee71 = t728;
    *(uint64_t*)0x7fff001fee70 = v11395;

    // 0x14214a4f5: or ecx, eax
    *(bytes<0>*)<sym> = t729;

    // 0x14214a4f7: cmp r12, rdx
    *(bytes<0>*)<sym> = t730;

    // 0x14214a4fa: adc r8d, eax
    *(bytes<0>*)<sym> = t731;

    // 0x14214a500: cmp r12, rdi
    *(bytes<0>*)<sym> = v11617;

    // 0x14214a503: sbb r8d, ecx
    *(bytes<0>*)<sym> = t732;

    // 0x14214a55f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14214a56b: cmp r12, r9
    *(bytes<0>*)<sym> = v11773;

    // 0x14214a571: mov qword ptr [r13 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t733;
    *(uint8_t*)0x7fff001fee96 = t734;
    *(uint8_t*)0x7fff001fee95 = t735;
    *(uint8_t*)0x7fff001fee94 = t736;
    *(uint8_t*)0x7fff001fee93 = t737;
    *(uint8_t*)0x7fff001fee92 = t738;
    *(uint8_t*)0x7fff001fee91 = t739;
    *(uint64_t*)0x7fff001fee90 = v11573;

    // 0x14214a5a4: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t740;
    *(uint8_t*)0x7fff001fef2e = t741;
    *(uint8_t*)0x7fff001fef2d = t742;
    *(uint8_t*)0x7fff001fef2c = t743;
    *(uint8_t*)0x7fff001fef2b = t744;
    *(uint8_t*)0x7fff001fef2a = t745;
    *(uint8_t*)0x7fff001fef29 = t746;
    *(uint64_t*)0x7fff001fef28 = v11916;

    // 0x14214a61d: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t747;
    *(uint8_t*)0x7fff001fef46 = t748;
    *(uint8_t*)0x7fff001fef45 = t749;
    *(uint8_t*)0x7fff001fef44 = t750;
    *(uint8_t*)0x7fff001fef43 = t751;
    *(uint8_t*)0x7fff001fef42 = t752;
    *(uint8_t*)0x7fff001fef41 = t753;
    *(uint64_t*)0x7fff001fef40 = v12046;

    // 0x14214a65e: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t754;
    *(uint8_t*)0x7fff001fef66 = t755;
    *(uint8_t*)0x7fff001fef65 = t756;
    *(uint8_t*)0x7fff001fef64 = t757;
    *(uint8_t*)0x7fff001fef63 = t758;
    *(uint8_t*)0x7fff001fef62 = t759;
    *(uint8_t*)0x7fff001fef61 = t760;
    *(uint64_t*)0x7fff001fef60 = v12127;

    // 0x14214a6e1: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t761;
    *(uint8_t*)0x7fff001fef9e = t762;
    *(uint8_t*)0x7fff001fef9d = t763;
    *(uint8_t*)0x7fff001fef9c = t764;
    *(uint8_t*)0x7fff001fef9b = t765;
    *(uint8_t*)0x7fff001fef9a = t766;
    *(uint8_t*)0x7fff001fef99 = t767;
    *(uint64_t*)0x7fff001fef98 = v12303;

    // 0x14214a72a: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12388;

    // 0x14214a731: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v12396;

    // 0x14214a74d: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t768;
    *(uint8_t*)0x7fff001fefb6 = t769;
    *(uint8_t*)0x7fff001fefb5 = t770;
    *(uint8_t*)0x7fff001fefb4 = t771;
    *(uint8_t*)0x7fff001fefb3 = t772;
    *(uint8_t*)0x7fff001fefb2 = t773;
    *(uint8_t*)0x7fff001fefb1 = t774;
    *(uint64_t*)0x7fff001fefb0 = v12442;

    // 0x14214a7de: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t775;
    *(uint8_t*)0x7fff001fefde = t776;
    *(uint8_t*)0x7fff001fefdd = t777;
    *(uint8_t*)0x7fff001fefdc = t778;
    *(uint8_t*)0x7fff001fefdb = t779;
    *(uint8_t*)0x7fff001fefda = t780;
    *(uint8_t*)0x7fff001fefd9 = t781;
    *(uint64_t*)0x7fff001fefd8 = v12568;

    // 0x14214a7f2: mov qword ptr [r13 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t782;
    *(uint8_t*)0x7fff001fefe6 = t783;
    *(uint8_t*)0x7fff001fefe5 = t784;
    *(uint8_t*)0x7fff001fefe4 = t785;
    *(uint8_t*)0x7fff001fefe3 = t786;
    *(uint8_t*)0x7fff001fefe2 = t787;
    *(uint8_t*)0x7fff001fefe1 = t788;
    *(uint64_t*)0x7fff001fefe0 = v12589;

    // 0x140409c56: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x140409c5b;

    // 0x140409c63: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x140409c67;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t789;
    *(uint8_t*)0x7fff001feff6 = t790;
    *(uint8_t*)0x7fff001feff5 = t791;
    *(uint8_t*)0x7fff001feff4 = t792;
    *(uint8_t*)0x7fff001feff3 = t793;
    *(uint8_t*)0x7fff001feff2 = t794;
    *(uint8_t*)0x7fff001feff1 = t795;
    *(uint64_t*)0x7fff001feff0 = v12792;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t796;
    *(uint8_t*)0x7fff001fefee = t797;
    *(uint8_t*)0x7fff001fefed = t798;
    *(uint8_t*)0x7fff001fefec = t799;
    *(uint8_t*)0x7fff001fefeb = t800;
    *(uint8_t*)0x7fff001fefea = t801;
    *(uint8_t*)0x7fff001fefe9 = t802;
    *(uint64_t*)0x7fff001fefe8 = v12800;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t803;
    *(uint8_t*)0x7fff001fefe6 = t804;
    *(uint8_t*)0x7fff001fefe5 = t805;
    *(uint8_t*)0x7fff001fefe4 = t806;
    *(uint8_t*)0x7fff001fefe3 = t807;
    *(uint8_t*)0x7fff001fefe2 = t808;
    *(uint8_t*)0x7fff001fefe1 = t809;
    *(uint64_t*)0x7fff001fefe0 = v12832;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t810;
    *(uint8_t*)0x7fff001fefde = t811;
    *(uint8_t*)0x7fff001fefdd = t812;
    *(uint8_t*)0x7fff001fefdc = t813;
    *(uint8_t*)0x7fff001fefdb = t814;
    *(uint8_t*)0x7fff001fefda = t815;
    *(uint8_t*)0x7fff001fefd9 = t816;
    *(uint64_t*)0x7fff001fefd8 = v12830;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
