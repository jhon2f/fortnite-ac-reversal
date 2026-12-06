# Devirtualized pseudocode — chain driver_1403c1cb3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c1cb3` |
| seed | `0x85ec48ee4ee2f474` |
| insns_emulated | `4000` |
| expected_insns | `1876` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1775 |
| raw mem_writes | 6011 |
| stmts after lifting | 7786 |
| constant-only writes before fold | 6219 |
| constant-only writes after fold  | 6219 |
| byte-stores coalesced | 202 |
| stmts killed by DCE | 5508 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255e6
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x0)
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
   t40 = concat(extract<63:8>(v2058), 0x5c)
   t41 = (v3645 * v2057)
   t42 = (v3295 * v3668)
   t43 = (v3670 + v2390)
   t44 = (v3695 - v3693)
   t45 = (v3872 - v3865)
   t46 = (v3882 + v3874)
   t47 = (v3865 + v3693)
   t48 = (v3896 + v3892)
   t49 = (v3942 - v3935)
   t50 = (v3952 + v3944)
   t51 = (v3935 + v3693)
   t52 = (v3966 + v3962)
   t53 = (v4012 - v4005)
   t54 = (v4022 + v4014)
   t55 = (v4005 + v3693)
   t56 = (v4036 + v4032)
   t57 = (v4082 - v4075)
   t58 = (v4092 + v4084)
   t59 = (v4075 + v3693)
   t60 = (v4106 + v4102)
   t61 = (v4152 - v4145)
   t62 = (v4162 + v4154)
   t63 = (v4145 + v3693)
   t64 = (v4176 + v4172)
   t65 = (v3697 - v4222)
   t66 = (v4237 + v4229)
   t67 = (v4222 + v3693)
   t68 = (v4251 + v4247)
   t69 = (v4996 ^ v5083)
   t70 = (v5085 * v5083)
   t71 = (v5096 >> 0x3c)
   t72 = (v5105 >> 0x20)
   t73 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t74 = (v5114 ^ v5092)
   t75 = (v5140 * v5083)
   t76 = (v5147 ^ v3017)
   t77 = (v5200 + v5151)
   t78 = (v5202 * v3295)
   t79 = (v5403 - v5379)
   t80 = (v5413 + v5379)
   t81 = (v5595 - v5602)
   t82 = (v5618 + v5610)
   t83 = (v5836 - v5672)
   t84 = (v6020 - v5672)
   t85 = (v6022 - v5848)
   t86 = (v6038 + v6030)
   t87 = (v6121 + v5672)
   t88 = (v6131 - v5672)
   t89 = (v6133 - v5848)
   t90 = (v6168 - v6123)
   t91 = (v6149 - v6178)
   t92 = (v6203 + v6195)
   t93 = (v6123 + v3771)
   t94 = (v6213 + v6178)
   t95 = (v6229 + v6221)
   t96 = (v6286 - v6288)
   t97 = (v6290 - v6266)
   t98 = (v6308 + v6306)
   t99 = (v6328 + v6399)
  t100 = zext<?>(v6422)
  t101 = zext<?>(v6431)
  t102 = (v6440 * v6432)
  t103 = (v6446 * v6432)
  t104 = (v6452 - v6420)
  t105 = (v6462 + v6420)
  t106 = (v6448 + v6420)
  t107 = zext<?>(v6513)
  t108 = zext<?>(v6522)
  t109 = zext<?>(v6530)
  t110 = zext<?>(v6533)
  t111 = concat(0x0, (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v6558)
  t113 = zext<?>(v6569)
  t114 = zext<?>(v6577)
  t115 = zext<?>(v6585)
  t116 = zext<?>(v6588)
  t117 = concat(extract<63:8>(v6559), ((v6601 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, ((((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0) & ((v6601 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, (((((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0) & ((v6601 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6588)))
  t120 = zext<?>(v6621)
  t121 = zext<?>(v6624)
  t122 = zext<?>(v6632)
  t123 = zext<?>(v6640)
  t124 = (v6648 * v6641)
  t125 = (v6654 * v6641)
  t126 = (v6656 + v6511)
  t127 = (v6691 * v6693)
  t128 = zext<?>(v6721)
  t129 = (v6818 * v6816)
  t130 = (v6820 + v6695)
  t131 = (v6812 * v6832)
  t132 = (v6838 * v6693)
  t133 = (v6693 * v6816)
  t134 = (v6840 + v6834)
  t135 = (v6844 + v6834)
  t136 = (v6824 + v6866)
  t137 = (v6856 - v6866)
  t138 = (v6924 * v6722)
  t139 = (v6926 - v6930)
  t140 = (v6722 - v6930)
  t141 = (v6946 - v6942)
  t142 = (v6930 + v6968)
  t143 = -(v6968)
  t144 = (v6992 + v6976)
  t145 = (v7024 - v7017)
  t146 = (v7034 + v7026)
  t147 = (v7050 + v7044)
  t148 = (v7220 * v3295)
  t149 = (v7226 + v7222)
  t150 = (v7222 - v7236)
  t151 = (v7248 + v7240)
  t152 = (v7272 + v7262)
  t153 = (v7262 - v7282)
  t154 = (v7294 + v7286)
  t155 = (v7316 + v7308)
  t156 = (v7236 + v3674)
  t157 = (v7338 + v7282)
  t158 = (v7354 + v7326)
  t159 = (v7370 + v7362)
  t160 = (v7372 + v6245)
  t161 = (v7932 ^ v7930)
  t162 = (v7936 * v7930)
  t163 = (v7947 >> 0x3c)
  t164 = (v7956 >> 0x20)
  t165 = (v7958 >> (zext<64>(extract<7:0>(v7949)) & 0x3f))
  t166 = (v7965 ^ v7943)
  t167 = (v7981 ^ v7979)
  t168 = (v7983 * v7979)
  t169 = (v7994 >> 0x3c)
  t170 = (v8003 >> 0x20)
  t171 = (v8005 >> (zext<64>(extract<7:0>(v7996)) & 0x3f))
  t172 = (v7972 * v7930)
  t173 = (v8012 ^ v7990)
  t174 = (v8023 * v7979)
  t175 = (v8019 ^ v8030)
  t176 = (v8043 ^ v8041)
  t177 = (v8056 * v8041)
  t178 = (v8067 >> 0x3c)
  t179 = (v8076 >> 0x20)
  t180 = (v8078 >> (zext<64>(extract<7:0>(v8069)) & 0x3f))
  t181 = (v8092 ^ v8034)
  t182 = (v8085 ^ v8063)
  t183 = (v8101 * v8041)
  t184 = (v8108 ^ v8030)
  t185 = (v8130 ^ v8112)
  t186 = (v8132 | v8094)
  t187 = (v8148 ^ v8146)
  t188 = (v8150 * v8146)
  t189 = (v8161 >> 0x3c)
  t190 = (v8170 >> 0x20)
  t191 = (v8172 >> (zext<64>(extract<7:0>(v8163)) & 0x3f))
  t192 = (v8179 ^ v8157)
  t193 = (v8186 * v8146)
  t194 = (v8193 ^ v8030)
  t195 = (v8204 ^ v8197)
  t196 = (v8206 | v8139)
  t197 = concat(0x0, ((v8256 == 1) ? 0x1 : 0x0))
  t198 = (v8748 * v6499)
  t199 = (v8764 * v6911)
  t200 = (v9422 * v9409)
  t201 = (v9430 ^ v9428)
  t202 = (v9434 * v9428)
  t203 = (v9445 >> 0x3c)
  t204 = (v9454 >> 0x20)
  t205 = (v9456 >> (zext<64>(extract<7:0>(v9447)) & 0x3f))
  t206 = (v9463 ^ v9441)
  t207 = (v9481 ^ v9479)
  t208 = (v9483 * v9479)
  t209 = (v9494 >> 0x3c)
  t210 = (v9503 >> 0x20)
  t211 = (v9505 >> (zext<64>(extract<7:0>(v9496)) & 0x3f))
  t212 = (v9477 * v9428)
  t213 = (v9512 ^ v9490)
  t214 = (v9523 * v9479)
  t215 = (v9536 ^ v9534)
  t216 = (v9540 * v9534)
  t217 = (v9551 >> 0x3c)
  t218 = (v9560 >> 0x20)
  t219 = (v9562 >> (zext<64>(extract<7:0>(v9553)) & 0x3f))
  t220 = (v9569 ^ v9547)
  t221 = (v9576 * v9534)
  t222 = (v9583 ^ v9530)
  t223 = (v9594 ^ v9587)
  t224 = (v9605 ^ v9603)
  t225 = (v9618 * v9603)
  t226 = (v9629 >> 0x3c)
  t227 = (v9638 >> 0x20)
  t228 = (v9640 >> (zext<64>(extract<7:0>(v9631)) & 0x3f))
  t229 = (v9647 ^ v9625)
  t230 = (v9654 * v9603)
  t231 = (v9661 ^ v9530)
  t232 = (v9672 ^ v9665)
  t233 = (v9519 ^ v9530)
  t234 = (v9699 + v9681)
  t235 = (v9674 | v9596)
  t236 = concat(0x0, ((v9721 == 1) ? 0x1 : 0x0))
  t237 = (v9727 ^ v9725)
  t238 = (v9729 * v9725)
  t239 = (v9740 >> 0x3c)
  t240 = (v9749 >> 0x20)
  t241 = (v9751 >> (zext<64>(extract<7:0>(v9742)) & 0x3f))
  t242 = (v9758 ^ v9736)
  t243 = (v9765 * v9725)
  t244 = (v9772 ^ v9530)
  t245 = concat(0x0, ((v9791 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v9959)
  t247 = (v9701 * v9967)
  t248 = (v10057 - v10040)
  t249 = (v10027 - v10071)
  t250 = (v10087 + v10079)
  t251 = (v10099 ^ v10097)
  t252 = (v10101 * v10097)
  t253 = (v10112 >> 0x3c)
  t254 = (v10121 >> 0x20)
  t255 = (v10123 >> (zext<64>(extract<7:0>(v10114)) & 0x3f))
  t256 = (v10130 ^ v10108)
  t257 = (v10149 * v10097)
  t258 = (v10156 ^ v8030)
  t259 = (v10178 - v10141)
  t260 = (v10192 - v10141)
  t261 = (v10252 + v10202)
  t262 = (v10305 - v10141)
  t263 = (v10331 - v10297)
  t264 = (v10353 + v10345)
  t265 = (v10297 + v9793)
  t266 = (v10379 + v10371)
  t267 = (v11027 & v11029)
  t268 = (v11031 + v11031)
  t269 = (v11029 + v11046)
  t270 = (v11048 - v11038)
  t271 = (v11050 & v11114)
  t272 = (v11123 >> 0x24)
  t273 = (v11029 >> 0x23)
  t274 = zext<?>(v11139)
  t275 = zext<?>(v11155)
  t276 = (v11052 & v11114)
  t277 = zext<?>(v11179)
  t278 = zext<?>(v11234)
  t279 = (v11235 << 0x24)
  t280 = (v11243 + v11164)
  t281 = -(v11354)
  t282 = (v11368 - v11354)
  t283 = (v11710 * v9409)
  t284 = (v11741 * v11743)
  t285 = (v11786 * v11743)
  t286 = (v11766 * v11743)
  t287 = (v11892 * v11872)
  t288 = (v12241 - v12239)
  t289 = (v12251 + v12243)
  t290 = (v12273 - v12265)
  t291 = (v12283 + v12275)
  t292 = (v12297 - v12265)
  t293 = (v12323 - v12307)
  t294 = (v12347 + v12345)
  t295 = (v12307 + v9793)
  t296 = (v12377 + v12369)
  t297 = (v12406 * v12408)
  t298 = (v12414 * v12408)
  t299 = (v12420 + v12416)
  t300 = (v12442 + v12434)
  t301 = (v12464 + v12456)
  t302 = (v12478 + v12486)
  t303 = (v12502 + v12494)
  t304 = (v12516 + v12486)
  t305 = (v12410 + v8781)
  t306 = (v12592 + v12584)
  t307 = (v12594 + v10393)
  t308 = (v12776 * v12774)
  t309 = (v12782 >> 0x20)
  t310 = (v12791 >> 0x3c)
  t311 = (v12784 >> (zext<64>(extract<7:0>(v12793)) & 0x3f))
  t312 = (v12800 ^ v12778)
  t313 = (v12809 * v12774)
  t314 = (v12816 ^ v12770)
  t315 = (v12841 * v12820)
  t316 = -(v12843)
  t317 = (v12859 * v12820)
  t318 = (v12865 ^ v12770)
  t319 = (v12867 ^ v12861)
  t320 = (v12881 * v12820)
  t321 = (v12887 - v12883)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2050)
  t330 = extract<55:48>(v2050)
  t331 = extract<47:40>(v2050)
  t332 = extract<39:32>(v2050)
  t333 = extract<31:24>(v2050)
  t334 = extract<23:16>(v2050)
  t335 = extract<15:8>(v2050)
  t336 = extract<63:56>(v2054)
  t337 = extract<55:48>(v2054)
  t338 = extract<47:40>(v2054)
  t339 = extract<39:32>(v2054)
  t340 = extract<31:24>(v2054)
  t341 = extract<23:16>(v2054)
  t342 = extract<15:8>(v2054)
  t343 = extract<63:56>(v2058)
  t344 = extract<55:48>(v2058)
  t345 = extract<47:40>(v2058)
  t346 = extract<39:32>(v2058)
  t347 = extract<31:24>(v2058)
  t348 = extract<23:16>(v2058)
  t349 = extract<15:8>(v2058)
  t350 = extract<63:56>(v2056)
  t351 = extract<55:48>(v2056)
  t352 = extract<47:40>(v2056)
  t353 = extract<39:32>(v2056)
  t354 = extract<31:24>(v2056)
  t355 = extract<23:16>(v2056)
  t356 = extract<15:8>(v2056)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2053)
  t365 = extract<55:48>(v2053)
  t366 = extract<47:40>(v2053)
  t367 = extract<39:32>(v2053)
  t368 = extract<31:24>(v2053)
  t369 = extract<23:16>(v2053)
  t370 = extract<15:8>(v2053)
  t371 = extract<63:56>(v2055)
  t372 = extract<55:48>(v2055)
  t373 = extract<47:40>(v2055)
  t374 = extract<39:32>(v2055)
  t375 = extract<31:24>(v2055)
  t376 = extract<23:16>(v2055)
  t377 = extract<15:8>(v2055)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2403)
  t386 = extract<55:48>(v2403)
  t387 = extract<47:40>(v2403)
  t388 = extract<39:32>(v2403)
  t389 = extract<31:24>(v2403)
  t390 = extract<23:16>(v2403)
  t391 = extract<15:8>(v2403)
  t392 = extract<63:56>(v2059)
  t393 = extract<55:48>(v2059)
  t394 = extract<47:40>(v2059)
  t395 = extract<39:32>(v2059)
  t396 = extract<31:24>(v2059)
  t397 = extract<23:16>(v2059)
  t398 = extract<15:8>(v2059)
  t399 = extract<63:56>(v2049)
  t400 = extract<55:48>(v2049)
  t401 = extract<47:40>(v2049)
  t402 = extract<39:32>(v2049)
  t403 = extract<31:24>(v2049)
  t404 = extract<23:16>(v2049)
  t405 = extract<15:8>(v2049)
  t406 = extract<63:56>(v2972)
  t407 = extract<55:48>(v2972)
  t408 = extract<47:40>(v2972)
  t409 = extract<39:32>(v2972)
  t410 = extract<31:24>(v2972)
  t411 = extract<23:16>(v2972)
  t412 = extract<15:8>(v2972)
  t413 = extract<63:56>(v3108)
  t414 = extract<55:48>(v3108)
  t415 = extract<47:40>(v3108)
  t416 = extract<39:32>(v3108)
  t417 = extract<31:24>(v3108)
  t418 = extract<23:16>(v3108)
  t419 = extract<15:8>(v3108)
  t420 = (v3224 - v3231)
  t421 = (extract<31:0>(v3248) & extract<31:0>(v3171))
  t422 = extract<63:56>(v3295)
  t423 = extract<55:48>(v3295)
  t424 = extract<47:40>(v3295)
  t425 = extract<39:32>(v3295)
  t426 = extract<31:24>(v3294)
  t427 = extract<23:16>(v3294)
  t428 = extract<15:8>(v3294)
  t429 = extract<63:56>(v3653)
  t430 = extract<55:48>(v3653)
  t431 = extract<47:40>(v3653)
  t432 = extract<39:32>(v3653)
  t433 = extract<31:24>(v3653)
  t434 = extract<23:16>(v3653)
  t435 = extract<15:8>(v3653)
  t436 = extract<63:56>(v3674)
  t437 = extract<55:48>(v3674)
  t438 = extract<47:40>(v3674)
  t439 = extract<39:32>(v3674)
  t440 = extract<31:24>(v3674)
  t441 = extract<23:16>(v3674)
  t442 = extract<15:8>(v3674)
  t443 = extract<63:56>(v3784)
  t444 = extract<55:48>(v3784)
  t445 = extract<47:40>(v3784)
  t446 = extract<39:32>(v3784)
  t447 = extract<31:24>(v3784)
  t448 = extract<23:16>(v3784)
  t449 = extract<15:8>(v3784)
  t450 = extract<63:56>(v3797)
  t451 = extract<55:48>(v3797)
  t452 = extract<47:40>(v3797)
  t453 = extract<39:32>(v3797)
  t454 = extract<31:24>(v3797)
  t455 = extract<23:16>(v3797)
  t456 = extract<15:8>(v3797)
  t457 = extract<63:56>(v3812)
  t458 = extract<55:48>(v3812)
  t459 = extract<47:40>(v3812)
  t460 = extract<39:32>(v3812)
  t461 = extract<31:24>(v3812)
  t462 = extract<23:16>(v3812)
  t463 = extract<15:8>(v3812)
  t464 = extract<63:56>(v3825)
  t465 = extract<55:48>(v3825)
  t466 = extract<47:40>(v3825)
  t467 = extract<39:32>(v3825)
  t468 = extract<31:24>(v3825)
  t469 = extract<23:16>(v3825)
  t470 = extract<15:8>(v3825)
  t471 = extract<63:56>(v3693)
  t472 = extract<55:48>(v3693)
  t473 = extract<47:40>(v3693)
  t474 = extract<39:32>(v3693)
  t475 = extract<31:24>(v3693)
  t476 = extract<23:16>(v3693)
  t477 = extract<15:8>(v3693)
  t478 = extract<63:56>(v4205)
  t479 = extract<55:48>(v4205)
  t480 = extract<47:40>(v4205)
  t481 = extract<39:32>(v4205)
  t482 = extract<31:24>(v4205)
  t483 = extract<23:16>(v4205)
  t484 = extract<15:8>(v4205)
  t485 = extract<63:56>(v5012)
  t486 = extract<55:48>(v5012)
  t487 = extract<47:40>(v5012)
  t488 = extract<39:32>(v5012)
  t489 = extract<31:24>(v5012)
  t490 = extract<23:16>(v5012)
  t491 = extract<15:8>(v5012)
  t492 = extract<63:56>(v6245)
  t493 = extract<55:48>(v6245)
  t494 = extract<47:40>(v6245)
  t495 = extract<39:32>(v6245)
  t496 = extract<31:24>(v6245)
  t497 = extract<23:16>(v6245)
  t498 = extract<15:8>(v6245)
  t499 = (0x678c0d4f + extract<31:0>(v6420))
  t500 = (v6422 + 0x9873f2b2)
  t501 = extract<63:56>(v6466)
  t502 = extract<55:48>(v6466)
  t503 = extract<47:40>(v6466)
  t504 = extract<39:32>(v6466)
  t505 = extract<31:24>(v6466)
  t506 = extract<23:16>(v6466)
  t507 = extract<15:8>(v6466)
  t508 = extract<31:0>(v6511)
  t509 = (v6513 & 0x7fff)
  t510 = (v6530 >> 0xf)
  t511 = -(extract<15:0>(v6522))
  t512 = (v6533 + extract<31:0>(v6556))
  t513 = (v6558 << 0xf)
  t514 = (v6569 | v6522)
  t515 = (v6585 >> 0x1e)
  t516 = (v6558 & 0x7fff)
  t517 = (((((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0) & ((v6601 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6588))
  t518 = zext<?>(v6620)
  t519 = (v6621 << 0x1e)
  t520 = (v6577 & 0x3fffffff)
  t521 = (v6632 | v6624)
  t522 = extract<31:0>(v5012)
  t523 = extract<63:56>(v6726)
  t524 = extract<55:48>(v6726)
  t525 = extract<47:40>(v6726)
  t526 = extract<39:32>(v6726)
  t527 = extract<31:24>(v6726)
  t528 = extract<23:16>(v6726)
  t529 = extract<15:8>(v6726)
  t530 = extract<63:56>(v6403)
  t531 = extract<55:48>(v6403)
  t532 = extract<47:40>(v6403)
  t533 = extract<39:32>(v6403)
  t534 = extract<31:24>(v6403)
  t535 = extract<23:16>(v6403)
  t536 = extract<15:8>(v6403)
  t537 = extract<63:56>(v6750)
  t538 = extract<55:48>(v6750)
  t539 = extract<47:40>(v6750)
  t540 = extract<39:32>(v6750)
  t541 = extract<31:24>(v6750)
  t542 = extract<23:16>(v6750)
  t543 = extract<15:8>(v6750)
  t544 = extract<63:56>(v6499)
  t545 = extract<55:48>(v6499)
  t546 = extract<47:40>(v6499)
  t547 = extract<39:32>(v6499)
  t548 = extract<31:24>(v6499)
  t549 = extract<23:16>(v6499)
  t550 = extract<15:8>(v6499)
  t551 = extract<63:56>(v6672)
  t552 = extract<55:48>(v6672)
  t553 = extract<47:40>(v6672)
  t554 = extract<39:32>(v6672)
  t555 = extract<31:24>(v6672)
  t556 = extract<23:16>(v6672)
  t557 = extract<15:8>(v6672)
  t558 = extract<63:56>(v6892)
  t559 = extract<55:48>(v6892)
  t560 = extract<47:40>(v6892)
  t561 = extract<39:32>(v6892)
  t562 = extract<31:24>(v6892)
  t563 = extract<23:16>(v6892)
  t564 = extract<15:8>(v6892)
  t565 = extract<63:56>(v6911)
  t566 = extract<55:48>(v6911)
  t567 = extract<47:40>(v6911)
  t568 = extract<39:32>(v6911)
  t569 = extract<31:24>(v6911)
  t570 = extract<23:16>(v6911)
  t571 = extract<15:8>(v6911)
  t572 = extract<63:56>(v6996)
  t573 = extract<55:48>(v6996)
  t574 = extract<47:40>(v6996)
  t575 = extract<39:32>(v6996)
  t576 = extract<31:24>(v6996)
  t577 = extract<23:16>(v6996)
  t578 = extract<15:8>(v6996)
  t579 = extract<63:56>(v7058)
  t580 = extract<55:48>(v7058)
  t581 = extract<47:40>(v7058)
  t582 = extract<39:32>(v7058)
  t583 = extract<31:24>(v7058)
  t584 = extract<23:16>(v7058)
  t585 = extract<15:8>(v7058)
  t586 = extract<63:56>(v7398)
  t587 = extract<55:48>(v7398)
  t588 = extract<47:40>(v7398)
  t589 = extract<39:32>(v7398)
  t590 = extract<31:24>(v7398)
  t591 = extract<23:16>(v7398)
  t592 = extract<15:8>(v7398)
  t593 = extract<63:56>(v7934)
  t594 = extract<55:48>(v7934)
  t595 = extract<47:40>(v7934)
  t596 = extract<39:32>(v7934)
  t597 = extract<31:24>(v7934)
  t598 = extract<23:16>(v7934)
  t599 = extract<15:8>(v7934)
  t600 = extract<63:56>(v8030)
  t601 = extract<55:48>(v8030)
  t602 = extract<47:40>(v8030)
  t603 = extract<39:32>(v8030)
  t604 = extract<31:24>(v8030)
  t605 = extract<23:16>(v8030)
  t606 = extract<15:8>(v8030)
  t607 = extract<63:56>(v9284)
  t608 = extract<55:48>(v9284)
  t609 = extract<47:40>(v9284)
  t610 = extract<39:32>(v9284)
  t611 = extract<31:24>(v9284)
  t612 = extract<23:16>(v9284)
  t613 = extract<15:8>(v9284)
  t614 = extract<63:56>(v9299)
  t615 = extract<55:48>(v9299)
  t616 = extract<47:40>(v9299)
  t617 = extract<39:32>(v9299)
  t618 = extract<31:24>(v9299)
  t619 = extract<23:16>(v9299)
  t620 = extract<15:8>(v9299)
  t621 = extract<63:56>(v9409)
  t622 = extract<55:48>(v9409)
  t623 = extract<47:40>(v9409)
  t624 = extract<39:32>(v9409)
  t625 = extract<31:24>(v9409)
  t626 = extract<23:16>(v9409)
  t627 = extract<15:8>(v9409)
  t628 = extract<63:56>(v9538)
  t629 = extract<55:48>(v9538)
  t630 = extract<47:40>(v9538)
  t631 = extract<39:32>(v9538)
  t632 = extract<31:24>(v9538)
  t633 = extract<23:16>(v9538)
  t634 = extract<15:8>(v9538)
  t635 = extract<63:56>(v9681)
  t636 = extract<55:48>(v9681)
  t637 = extract<47:40>(v9681)
  t638 = extract<39:32>(v9681)
  t639 = extract<31:24>(v9681)
  t640 = extract<23:16>(v9681)
  t641 = extract<15:8>(v9681)
  t642 = (v9776 - v9783)
  t643 = extract<63:56>(v9793)
  t644 = extract<55:48>(v9793)
  t645 = extract<47:40>(v9793)
  t646 = extract<39:32>(v9793)
  t647 = extract<31:24>(v9793)
  t648 = extract<23:16>(v9793)
  t649 = extract<15:8>(v9793)
  t650 = extract<63:56>(v9806)
  t651 = extract<55:48>(v9806)
  t652 = extract<47:40>(v9806)
  t653 = extract<39:32>(v9806)
  t654 = extract<31:24>(v9806)
  t655 = extract<23:16>(v9806)
  t656 = extract<15:8>(v9806)
  t657 = extract<63:56>(v9819)
  t658 = extract<55:48>(v9819)
  t659 = extract<47:40>(v9819)
  t660 = extract<39:32>(v9819)
  t661 = extract<31:24>(v9819)
  t662 = extract<23:16>(v9819)
  t663 = extract<15:8>(v9819)
  t664 = extract<63:56>(v9832)
  t665 = extract<55:48>(v9832)
  t666 = extract<47:40>(v9832)
  t667 = extract<39:32>(v9832)
  t668 = extract<31:24>(v9832)
  t669 = extract<23:16>(v9832)
  t670 = extract<15:8>(v9832)
  t671 = extract<63:56>(v9845)
  t672 = extract<55:48>(v9845)
  t673 = extract<47:40>(v9845)
  t674 = extract<39:32>(v9845)
  t675 = extract<31:24>(v9845)
  t676 = extract<23:16>(v9845)
  t677 = extract<15:8>(v9845)
  t678 = extract<63:56>(v9858)
  t679 = extract<55:48>(v9858)
  t680 = extract<47:40>(v9858)
  t681 = extract<39:32>(v9858)
  t682 = extract<31:24>(v9858)
  t683 = extract<23:16>(v9858)
  t684 = extract<15:8>(v9858)
  t685 = extract<63:56>(v9871)
  t686 = extract<55:48>(v9871)
  t687 = extract<47:40>(v9871)
  t688 = extract<39:32>(v9871)
  t689 = extract<31:24>(v9871)
  t690 = extract<23:16>(v9871)
  t691 = extract<15:8>(v9871)
  t692 = extract<63:56>(v9910)
  t693 = extract<55:48>(v9910)
  t694 = extract<47:40>(v9910)
  t695 = extract<39:32>(v9910)
  t696 = extract<31:24>(v9910)
  t697 = extract<23:16>(v9910)
  t698 = extract<15:8>(v9910)
  t699 = (extract<31:0>(v9957) & extract<31:0>(v9723))
  t700 = extract<63:56>(v9967)
  t701 = extract<55:48>(v9967)
  t702 = extract<47:40>(v9967)
  t703 = extract<39:32>(v9967)
  t704 = extract<31:24>(v9959)
  t705 = extract<23:16>(v9959)
  t706 = extract<15:8>(v9959)
  t707 = extract<63:56>(v10160)
  t708 = extract<55:48>(v10160)
  t709 = extract<47:40>(v10160)
  t710 = extract<39:32>(v10160)
  t711 = extract<31:24>(v10160)
  t712 = extract<23:16>(v10160)
  t713 = extract<15:8>(v10160)
  t714 = extract<63:56>(v10393)
  t715 = extract<55:48>(v10393)
  t716 = extract<47:40>(v10393)
  t717 = extract<39:32>(v10393)
  t718 = extract<31:24>(v10393)
  t719 = extract<23:16>(v10393)
  t720 = extract<15:8>(v10393)
  t721 = (extract<31:0>(v11132) & 0x12a2513)
  t722 = (v11116 - v11046)
  t723 = (extract<31:0>(v11125) + zext<?>(v11149))
  t724 = (v11116 - v11164)
  t725 = (v11155 - (v11139 + zext<?>(v11173)))
  t726 = (v11179 + 0x8951289)
  t727 = extract<63:56>(v11328)
  t728 = extract<55:48>(v11328)
  t729 = extract<47:40>(v11328)
  t730 = extract<39:32>(v11328)
  t731 = extract<31:24>(v11328)
  t732 = extract<23:16>(v11328)
  t733 = extract<15:8>(v11328)
  t734 = extract<63:56>(v11407)
  t735 = extract<55:48>(v11407)
  t736 = extract<47:40>(v11407)
  t737 = extract<39:32>(v11407)
  t738 = extract<31:24>(v11407)
  t739 = extract<23:16>(v11407)
  t740 = extract<15:8>(v11407)
  t741 = extract<63:56>(v11426)
  t742 = extract<55:48>(v11426)
  t743 = extract<47:40>(v11426)
  t744 = extract<39:32>(v11426)
  t745 = extract<31:24>(v11426)
  t746 = extract<23:16>(v11426)
  t747 = extract<15:8>(v11426)
  t748 = extract<63:56>(v11720)
  t749 = extract<55:48>(v11720)
  t750 = extract<47:40>(v11720)
  t751 = extract<39:32>(v11720)
  t752 = extract<31:24>(v11720)
  t753 = extract<23:16>(v11720)
  t754 = extract<15:8>(v11720)
  t755 = extract<63:56>(v11840)
  t756 = extract<55:48>(v11840)
  t757 = extract<47:40>(v11840)
  t758 = extract<39:32>(v11840)
  t759 = extract<31:24>(v11840)
  t760 = extract<23:16>(v11840)
  t761 = extract<15:8>(v11840)
  t762 = extract<63:56>(v11859)
  t763 = extract<55:48>(v11859)
  t764 = extract<47:40>(v11859)
  t765 = extract<39:32>(v11859)
  t766 = extract<31:24>(v11859)
  t767 = extract<23:16>(v11859)
  t768 = extract<15:8>(v11859)
  t769 = extract<63:56>(v12387)
  t770 = extract<55:48>(v12387)
  t771 = extract<47:40>(v12387)
  t772 = extract<39:32>(v12387)
  t773 = extract<31:24>(v12387)
  t774 = extract<23:16>(v12387)
  t775 = extract<15:8>(v12387)
  t776 = extract<63:56>(v12648)
  t777 = extract<55:48>(v12648)
  t778 = extract<47:40>(v12648)
  t779 = extract<39:32>(v12648)
  t780 = extract<31:24>(v12648)
  t781 = extract<23:16>(v12648)
  t782 = extract<15:8>(v12648)
  t783 = extract<63:56>(v12656)
  t784 = extract<55:48>(v12656)
  t785 = extract<47:40>(v12656)
  t786 = extract<39:32>(v12656)
  t787 = extract<31:24>(v12656)
  t788 = extract<23:16>(v12656)
  t789 = extract<15:8>(v12656)
  t790 = extract<63:56>(v12686)
  t791 = extract<55:48>(v12686)
  t792 = extract<47:40>(v12686)
  t793 = extract<39:32>(v12686)
  t794 = extract<31:24>(v12686)
  t795 = extract<23:16>(v12686)
  t796 = extract<15:8>(v12686)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426dab98: mov rax, qword ptr [r12]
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
    rax = v3572;

    // 0x140fc0572: add rsi, rcx
    rsi = v3643;

    // 0x140fc0575: imul rsi, qword ptr [r11 + 0x120]
    rsi = t41;

    // 0x140fc058e: imul rdi, rsi
    rdi = t42;

    // 0x140fc0592: add rdi, qword ptr [r11 + 0xc0]
    rdi = t43;

    // 0x140fc05a0: mov rdx, qword ptr [r11 + 0x50]
    rdx = v2054;

    // 0x140fc05a4: mov rsi, rbx
    rsi = v3141;

    // 0x140fc05a7: sub rsi, rdx
    rsi = t44;

    // 0x140fc05b3: mov r8, rdi
    r8 = v3714;

    // 0x140fc05b6: imul r8, rsi
    r8 = v3697;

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
    r9 = t45;

    // 0x140fc0655: add r14, r9
    r14 = t46;

    // 0x140fc0658: imul r14, rdi
    r14 = v3884;

    // 0x140fc065c: add r8, rdx
    r8 = t47;

    // 0x140fc065f: add r8, r14
    r8 = t48;

    // 0x140fc067f: mov r9, rsi
    r9 = v3697;

    // 0x140fc0682: sub r9, r8
    r9 = t49;

    // 0x140fc068f: add r14, r9
    r14 = t50;

    // 0x140fc0692: imul r14, rdi
    r14 = v3954;

    // 0x140fc0696: add r8, rdx
    r8 = t51;

    // 0x140fc0699: add r8, r14
    r8 = t52;

    // 0x140fc06b9: mov r9, rsi
    r9 = v3697;

    // 0x140fc06bc: sub r9, r8
    r9 = t53;

    // 0x140fc06c9: add r14, r9
    r14 = t54;

    // 0x140fc06cc: imul r14, rdi
    r14 = v4024;

    // 0x140fc06d0: add r8, rdx
    r8 = t55;

    // 0x140fc06d3: add r8, r14
    r8 = t56;

    // 0x140fc06f3: mov r9, rsi
    r9 = v3697;

    // 0x140fc06f6: sub r9, r8
    r9 = t57;

    // 0x140fc0703: add r14, r9
    r14 = t58;

    // 0x140fc0706: imul r14, rdi
    r14 = v4094;

    // 0x140fc070a: add r8, rdx
    r8 = t59;

    // 0x140fc070d: add r8, r14
    r8 = t60;

    // 0x140fc072d: mov r9, rsi
    r9 = v3697;

    // 0x140fc0730: sub r9, r8
    r9 = t61;

    // 0x140fc073d: add r14, r9
    r14 = t62;

    // 0x140fc0740: imul r14, rdi
    r14 = v4164;

    // 0x140fc0744: add r8, rdx
    r8 = t63;

    // 0x140fc074e: add r8, r14
    r8 = t64;

    // 0x140fc075b: mov r11, qword ptr [rbp - 0x48]
    r11 = v2972;

    // 0x140fc076d: mov r10, r15
    r10 = v2794;

    // 0x140fc0773: sub rsi, r8
    rsi = t65;

    // 0x140fc0780: add r9, rsi
    r9 = t66;

    // 0x140fc0783: imul r9, rdi
    r9 = v4239;

    // 0x140fc0787: add r8, rdx
    r8 = t67;

    // 0x140fc078a: add r8, r9
    r8 = t68;

    // 0x140fc07b7: mov rdx, rcx
    rdx = v3810;

    // 0x140fc07bd: mov r8, rbx
    r8 = v4304;

    // 0x140fc07d0: imul r9, rdi
    r9 = v4324;

    // 0x140fc07f7: mov r8, rbx
    r8 = v4304;

    // 0x140fc080a: imul r9, rdi
    r9 = v4394;

    // 0x140fc0831: mov r8, rbx
    r8 = v4304;

    // 0x140fc0844: imul r9, rdi
    r9 = v4464;

    // 0x140fc086b: mov r8, rbx
    r8 = v4304;

    // 0x140fc087e: imul r9, rdi
    r9 = v4534;

    // 0x140fc08a5: mov r8, rbx
    r8 = v4304;

    // 0x140fc08b8: imul r9, rdi
    r9 = v4604;

    // 0x140fc08dd: mov r8, rbx
    r8 = v4304;

    // 0x140fc08f0: imul r9, rdi
    r9 = v4666;

    // 0x140fc0917: mov r8, rbx
    r8 = v4304;

    // 0x140fc092a: imul r9, rdi
    r9 = v4736;

    // 0x140fc0951: mov r8, rbx
    r8 = v4304;

    // 0x140fc0964: imul r9, rdi
    r9 = v4806;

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

    // 0x140fc09e6: imul rdi, qword ptr [rbp - 0x10]
    rdi = v4968;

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
    r9 = t69;

    // 0x140fc0a46: imul r9, r8
    r9 = t70;

    // 0x140fc0a4a: mov rcx, r9
    rcx = v5092;

    // 0x140fc0a4d: shr rcx, 0x3c
    rcx = t71;

    // 0x140fc0a51: mov rsi, r9
    rsi = v5092;

    // 0x140fc0a54: shr rsi, 0x20
    rsi = t72;

    // 0x140fc0a58: shr rsi, cl
    rsi = t73;

    // 0x140fc0a65: xor rsi, r9
    rsi = t74;

    // 0x140fc0a68: imul rsi, r8
    rsi = t75;

    // 0x140fc0a6c: xor rsi, r13
    rsi = t76;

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
    rax = t77;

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
    rax = t78;

    // 0x140fc0b51: sub rdi, rax
    rdi = t79;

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
    rdi = t80;

    // 0x140fc0bec: sub rbx, rdi
    rbx = t81;

    // 0x140fc0bf9: add rax, rbx
    rax = t82;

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
    rdi = t83;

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
    rcx = t84;

    // 0x140fc0d58: sub rcx, rdi
    rcx = t85;

    // 0x140fc0d65: add r9, rcx
    r9 = t86;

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
    rcx = t87;

    // 0x140fc0da7: mov rdx, r8
    rdx = v6099;

    // 0x140fc0daa: sub rdx, rax
    rdx = t88;

    // 0x140fc0dad: sub rdx, rdi
    rdx = t89;

    // 0x140fc0db0: sub rdx, r9
    rdx = v6141;

    // 0x140fc0db3: mov rax, qword ptr [rbp - 0x10]
    rax = v2883;

    // 0x140fc0dc7: sub rax, rcx
    rax = t90;

    // 0x140fc0dca: imul rax, rsi
    rax = v6170;

    // 0x140fc0dce: mov r9, rsi
    r9 = v6166;

    // 0x140fc0dd5: sub rdx, rax
    rdx = t91;

    // 0x140fc0de2: add rdi, rdx
    rdi = t92;

    // 0x140fc0de5: add rcx, qword ptr [rbp - 0x60]
    rcx = t93;

    // 0x140fc0de9: add rcx, rax
    rcx = t94;

    // 0x140fc0df6: add rax, rcx
    rax = t95;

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
    rax = t96;

    // 0x140fc0e2a: sub rax, rcx
    rax = t97;

    // 0x140fc0e2d: mov rsi, rax
    rsi = v6298;

    // 0x140fc0e3a: add rax, rsi
    rax = t98;

    // 0x140fc0e4d: or r15, r13
    r15 = v5852;

    // 0x140fc0e50: mov rcx, r9
    rcx = v6182;

    // 0x140fc0e53: or rcx, rdx
    rcx = v6343;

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
    rdi = t99;

    // 0x140fc0e7d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3693;

    // 0x140fc0e84: add eax, ecx
    rax = t100;

    // 0x140fc0e86: add eax, 0x9873f2b2
    rax = t101;

    // 0x140fc0e95: imul r9, rax
    r9 = t102;

    // 0x140fc0ea3: imul rdx, rax
    rdx = t103;

    // 0x140fc0ea7: mov rax, qword ptr [rbp - 0x18]
    rax = v3797;

    // 0x140fc0eab: sub rax, rcx
    rax = t104;

    // 0x140fc0eae: imul rax, r10
    rax = v6454;

    // 0x140fc0eb2: add rax, rcx
    rax = t105;

    // 0x140fc0eb9: add rdx, rcx
    rdx = t106;

    // 0x140fc0ebc: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3619;

    // 0x140fc0ec7: add rdx, r9
    rdx = v6442;

    // 0x140fc0ed1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3812;

    // 0x140fc0ed8: add r9d, esi
    r9 = t107;

    // 0x140fc0edb: and r9d, 0x7fff
    r9 = t108;

    // 0x140fc0ee2: mov r14d, esi
    r14 = t109;

    // 0x140fc0ee5: shr r14d, 0xf
    r14 = t110;

    // 0x140fc0ef0: seta r13b
    r13 = t111;

    // 0x140fc0ef4: add r14d, r13d
    r14 = t112;

    // 0x140fc0ef7: mov eax, r14d
    rax = t112;

    // 0x140fc0efa: shl eax, 0xf
    rax = t113;

    // 0x140fc0efd: or eax, r9d
    rax = t114;

    // 0x140fc0f00: mov r9d, esi
    r9 = t115;

    // 0x140fc0f03: shr r9d, 0x1e
    r9 = t116;

    // 0x140fc0f0e: sete r14b
    r14 = t117;

    // 0x140fc0f12: and r13b, r14b
    r13 = t118;

    // 0x140fc0f15: add r13b, r9b
    r13 = t119;

    // 0x140fc0f18: movzx r9d, r13b
    r9 = t120;

    // 0x140fc0f1c: shl r9d, 0x1e
    r9 = t121;

    // 0x140fc0f20: and eax, 0x3fffffff
    rax = t122;

    // 0x140fc0f25: or eax, r9d
    rax = t123;

    // 0x140fc0f32: imul r9, rax
    r9 = t124;

    // 0x140fc0f40: imul r13, rax
    r13 = t125;

    // 0x140fc0f44: add r13, rsi
    r13 = t126;

    // 0x140fc0f4b: add r13, r9
    r13 = v6650;

    // 0x140fc0f4e: mov rax, qword ptr [rbp - 0x88]
    rax = v5502;

    // 0x140fc0f6a: mov r12, qword ptr [rbp - 0x68]
    r12 = v3108;

    // 0x140fc0f6e: imul rsi, r12
    rsi = t127;

    // 0x140fc0f8b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5121;

    // 0x140fc0f92: mov r14d, dword ptr [rax + r14]
    r14 = t128;

    // 0x140fc0f96: mov rax, qword ptr [rbp - 0xd0]
    rax = v3254;

    // 0x140fc0f9d: mov r9, qword ptr [rbp - 0x10]
    r9 = v6245;

    // 0x140fc0fa8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6466;

    // 0x140fc0fbb: mov r13, rax
    r13 = v6724;

    // 0x140fc0fc8: or rcx, r15
    rcx = v6336;

    // 0x140fc0fcb: imul rcx, r12
    rcx = v6693;

    // 0x140fc0fd9: mov rax, rcx
    rax = v6812;

    // 0x140fc0fdc: imul rax, rdi
    rax = t129;

    // 0x140fc0fe0: add rax, rsi
    rax = t130;

    // 0x140fc0fed: imul rcx, rdx
    rcx = t131;

    // 0x140fc0ffb: imul rdx, r12
    rdx = t132;

    // 0x140fc0fff: imul r12, rdi
    r12 = t133;

    // 0x140fc1003: add rdx, rcx
    rdx = t134;

    // 0x140fc1006: add r12, rcx
    r12 = t135;

    // 0x140fc1009: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6166;

    // 0x140fc100d: imul rdx, rsi
    rdx = v6848;

    // 0x140fc1011: add rax, rdx
    rax = t136;

    // 0x140fc1014: sub r12, rdx
    r12 = t137;

    // 0x140fc1017: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3572;

    // 0x140fc101f: add r12, rax
    r12 = v6870;

    // 0x140fc1029: mov rax, qword ptr [rbp - 0xe0]
    rax = v3653;

    // 0x140fc1041: imul rax, r14
    rax = t138;

    // 0x140fc1045: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2972;

    // 0x140fc1049: sub rax, rcx
    rax = t139;

    // 0x140fc104c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5385;

    // 0x140fc1050: imul rax, rdi
    rax = v6932;

    // 0x140fc1054: sub r14, rcx
    r14 = t140;

    // 0x140fc1057: sub r14, rax
    r14 = t141;

    // 0x140fc105a: mov r9, qword ptr [rbp - 0x20]
    r9 = v5566;

    // 0x140fc1062: add r14, rax
    r14 = v6942;

    // 0x140fc1065: add rcx, r14
    rcx = t142;

    // 0x140fc1068: neg r14
    r14 = t143;

    // 0x140fc106b: imul r14, qword ptr [rbp - 0x30]
    r14 = v6984;

    // 0x140fc1070: add r14, rcx
    r14 = t144;

    // 0x140fc1088: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3825;

    // 0x140fc108f: sub rdx, rax
    rdx = t145;

    // 0x140fc109c: add rcx, rdx
    rcx = t146;

    // 0x140fc109f: imul rcx, r10
    rcx = v7036;

    // 0x140fc10b0: add rdx, rcx
    rdx = t147;

    // 0x140fc10c4: mov r10, qword ptr [rbp - 0x80]
    r10 = v5846;

    // 0x140fc10c8: imul rax, r10
    rax = v7077;

    // 0x140fc10dc: mov r11, qword ptr [rbp - 0x28]
    r11 = v5955;

    // 0x140fc10e4: sub rax, rcx
    rax = v7081;

    // 0x140fc10f4: imul rdx, rsi
    rdx = v7119;

    // 0x140fc1119: imul rax, r10
    rax = v7161;

    // 0x140fc1121: add rax, rcx
    rax = v7167;

    // 0x140fc1134: add rcx, rsi
    rcx = v7193;

    // 0x140fc1148: imul rcx, qword ptr [rbp - 0x50]
    rcx = t148;

    // 0x140fc1157: add rax, rcx
    rax = t149;

    // 0x140fc115a: imul rax, rdi
    rax = v7228;

    // 0x140fc115e: sub rcx, rax
    rcx = t150;

    // 0x140fc116b: add rdx, rcx
    rdx = t151;

    // 0x140fc1172: sub rcx, rdx
    rcx = v7240;

    // 0x140fc1175: mov r8, rdx
    r8 = v7258;

    // 0x140fc1182: add rdx, rcx
    rdx = t152;

    // 0x140fc1185: imul rdx, r10
    rdx = v7274;

    // 0x140fc1189: sub rcx, rdx
    rcx = t153;

    // 0x140fc1196: add rsi, rcx
    rsi = t154;

    // 0x140fc119d: sub rcx, rsi
    rcx = v7286;

    // 0x140fc11aa: add rdi, rcx
    rdi = t155;

    // 0x140fc11ad: imul rdi, qword ptr [rbp - 0x38]
    rdi = v7318;

    // 0x140fc11b2: add rax, qword ptr [rbp - 0xe8]
    rax = t156;

    // 0x140fc11b9: add rax, r8
    rax = v7330;

    // 0x140fc11bc: add rax, rdx
    rax = t157;

    // 0x140fc11bf: add rax, rsi
    rax = v7346;

    // 0x140fc11c2: add rax, rdi
    rax = t158;

    // 0x140fc11cf: add rcx, rax
    rcx = t159;

    // 0x140fc11d2: add rcx, qword ptr [rbp - 0x10]
    rcx = t160;

    // 0x140fc11d6: mov r12, r13
    r12 = v6785;

    // 0x140fc11e0: pop rbp
    rbp = v2057;

    // 0x140ed0ca2: mov rbp, rsp
    rbp = v7403;

    // 0x140ed0cb1: mov r14, qword ptr [r12 + 0x198]
    r14 = v7201;

    // 0x140ed0ce0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140ed0cfe: mov rbx, rdx
    rbx = v7503;

    // 0x140ed0d13: mov rsi, rdx
    rsi = v7524;

    // 0x140ed0d48: add rdx, rcx
    rdx = v7580;

    // 0x140ed0d59: mov rdx, r10
    rdx = v7425;

    // 0x140ed0d63: mov rcx, rdx
    rcx = v7618;

    // 0x140ed0d6a: mov r8, rdx
    r8 = v7618;

    // 0x140ed0d77: mov r11, r8
    r11 = v7647;

    // 0x140ed0d84: mov r9, r10
    r9 = v7425;

    // 0x140ed0d8e: mov rcx, r9
    rcx = v7667;

    // 0x140ed0d95: mov rdx, r9
    rdx = v7667;

    // 0x140ed0d9c: shr rdx, cl
    rdx = v7682;

    // 0x140ed0dbb: mov r8, r10
    r8 = v7425;

    // 0x140ed0dc5: mov rcx, r8
    rcx = v7740;

    // 0x140ed0dcc: mov r9, r8
    r9 = v7740;

    // 0x140ed0dd3: shr r9, cl
    r9 = v7755;

    // 0x140ed0e0b: mov r8, r10
    r8 = v7425;

    // 0x140ed0e15: mov rcx, r8
    rcx = v7834;

    // 0x140ed0e1c: mov r9, r8
    r9 = v7834;

    // 0x140ed0e4e: mov r9, rdx
    r9 = v7924;

    // 0x140ed0e51: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140ed0e63: mov r8, rax
    r8 = v7928;

    // 0x140ed0e66: mov r11, rax
    r11 = v7928;

    // 0x140ed0e69: xor r8, rdx
    r8 = t161;

    // 0x140ed0e6c: imul r8, rdx
    r8 = t162;

    // 0x140ed0e70: mov rcx, r8
    rcx = v7943;

    // 0x140ed0e73: shr rcx, 0x3c
    rcx = t163;

    // 0x140ed0e77: mov rax, r8
    rax = v7943;

    // 0x140ed0e7a: shr rax, 0x20
    rax = t164;

    // 0x140ed0e7e: shr rax, cl
    rax = t165;

    // 0x140ed0e81: xor rax, r8
    rax = t166;

    // 0x140ed0e8e: mov r15, r11
    r15 = v7934;

    // 0x140ed0e91: xor r15, r8
    r15 = t167;

    // 0x140ed0e94: imul r15, r8
    r15 = t168;

    // 0x140ed0e98: mov rcx, r15
    rcx = v7990;

    // 0x140ed0e9b: shr rcx, 0x3c
    rcx = t169;

    // 0x140ed0e9f: mov rdi, r15
    rdi = v7990;

    // 0x140ed0ea2: shr rdi, 0x20
    rdi = t170;

    // 0x140ed0ea6: shr rdi, cl
    rdi = t171;

    // 0x140ed0ea9: imul rax, rdx
    rax = t172;

    // 0x140ed0ead: xor rdi, r15
    rdi = t173;

    // 0x140ed0eb0: imul rdi, r8
    rdi = t174;

    // 0x140ed0eb4: xor rax, rdi
    rax = t175;

    // 0x140ed0ec1: mov r8, r11
    r8 = v7934;

    // 0x140ed0ecb: xor r8, rdx
    r8 = t176;

    // 0x140ed0ece: imul r8, rdx
    r8 = t177;

    // 0x140ed0ed2: mov rcx, r8
    rcx = v8063;

    // 0x140ed0ed5: shr rcx, 0x3c
    rcx = t178;

    // 0x140ed0ed9: mov r15, r8
    r15 = v8063;

    // 0x140ed0edc: shr r15, 0x20
    r15 = t179;

    // 0x140ed0ee0: shr r15, cl
    r15 = t180;

    // 0x140ed0eed: xor rcx, rax
    rcx = t181;

    // 0x140ed0ef0: xor r15, r8
    r15 = t182;

    // 0x140ed0ef3: imul r15, rdx
    r15 = t183;

    // 0x140ed0ef7: xor r15, rdi
    r15 = t184;

    // 0x140ed0f08: xor rax, r15
    rax = t185;

    // 0x140ed0f0b: or rax, rcx
    rax = t186;

    // 0x140ed0f18: mov r8, r11
    r8 = v7934;

    // 0x140ed0f1b: xor r8, rdx
    r8 = t187;

    // 0x140ed0f1e: imul r8, rdx
    r8 = t188;

    // 0x140ed0f22: mov rcx, r8
    rcx = v8157;

    // 0x140ed0f25: shr rcx, 0x3c
    rcx = t189;

    // 0x140ed0f29: mov r15, r8
    r15 = v8157;

    // 0x140ed0f2c: shr r15, 0x20
    r15 = t190;

    // 0x140ed0f30: shr r15, cl
    r15 = t191;

    // 0x140ed0f33: xor r15, r8
    r15 = t192;

    // 0x140ed0f36: imul r15, rdx
    r15 = t193;

    // 0x140ed0f3a: xor r15, rdi
    r15 = t194;

    // 0x140ed0f47: xor rcx, r15
    rcx = t195;

    // 0x140ed0f4d: mov rdi, rsi
    rdi = v7526;

    // 0x140ed0f50: mov r10, r9
    r10 = v8213;

    // 0x140ed0f5e: or rcx, rax
    rcx = t196;

    // 0x140ed0f61: sete sil
    rsi = t197;

    // 0x140ed0f69: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140ed0f7b: mov rsi, r12
    rsi = v7388;

    // 0x140ed0f82: mov r12, rcx
    r12 = v8271;

    // 0x140ed0f85: mov r9, rcx
    r9 = v8271;

    // 0x140ed0f88: xor r12, rax
    r12 = v8273;

    // 0x140ed0f8f: mov rcx, r12
    rcx = v8299;

    // 0x140ed0f96: mov r15, r12
    r15 = v8299;

    // 0x140ed0faa: mov r8, r9
    r8 = v8290;

    // 0x140ed0fad: xor r8, r13
    r8 = v8328;

    // 0x140ed0fb4: mov rcx, r8
    rcx = v8339;

    // 0x140ed0fbb: mov r11, r8
    r11 = v8339;

    // 0x140ed0fed: mov r15, r9
    r15 = v8290;

    // 0x140ed0ff4: xor r15, r8
    r15 = v8406;

    // 0x140ed0ffb: mov rcx, r15
    rcx = v8428;

    // 0x140ed1002: mov r12, r15
    r12 = v8428;

    // 0x140ed1031: mov r12, r9
    r12 = v8290;

    // 0x140ed1034: xor r12, r8
    r12 = v8495;

    // 0x140ed103b: mov rcx, r12
    rcx = v8506;

    // 0x140ed1042: mov r13, r12
    r13 = v8506;

    // 0x140ed1066: mov r8, qword ptr [rbp - 0x40]
    r8 = v8258;

    // 0x140ed106d: mov r13, rbx
    r13 = v7505;

    // 0x140ed1074: mov r9, qword ptr [rbp - 0x18]
    r9 = v7460;

    // 0x140ed1089: mov r15, r10
    r15 = v8222;

    // 0x140ed108c: or r15, qword ptr [rbp - 0x38]
    r15 = v7892;

    // 0x140ed109e: mov r10, r15
    r10 = v8615;

    // 0x140ed10a1: or r10, rdx
    r10 = v8633;

    // 0x140ed10bf: or rcx, rax
    rcx = v8666;

    // 0x140ed10c2: or rcx, r8
    rcx = v8571;

    // 0x140ed10c9: or r10, rcx
    r10 = v8704;

    // 0x140ed10eb: add r12, rax
    r12 = v8746;

    // 0x140ed1106: add r11, rax
    r11 = v8762;

    // 0x140ed1116: mov r15, qword ptr [rsi + 0xc0]
    r15 = v2390;

    // 0x140ed1127: mov rdx, rcx
    rdx = v8785;

    // 0x140ed1141: add rbx, r8
    rbx = v8817;

    // 0x140ed1151: mov r10, qword ptr [rbp - 0x20]
    r10 = v7473;

    // 0x140ed1155: mov r8, r10
    r8 = v8842;

    // 0x140ed1182: sub rcx, rdx
    rcx = v8893;

    // 0x140ed119c: add rax, rdx
    rax = v8919;

    // 0x140ed11a3: add rax, r8
    rax = v8938;

    // 0x140ed11db: add rax, rcx
    rax = v8971;

    // 0x140ed11ff: mov r8, r13
    r8 = v8578;

    // 0x140ed1202: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7539;

    // 0x140ed1209: sub rcx, rdx
    rcx = v9052;

    // 0x140ed120c: mov rsi, rcx
    rsi = v9060;

    // 0x140ed121f: add rax, rdx
    rax = v9080;

    // 0x140ed1222: mov r13, qword ptr [rbp - 0x18]
    r13 = v7460;

    // 0x140ed122a: add rax, rcx
    rax = v9088;

    // 0x140ed1272: sub rdx, rsi
    rdx = v9170;

    // 0x140ed1289: add rcx, rsi
    rcx = v9200;

    // 0x140ed1299: add rax, rdi
    rax = v9218;

    // 0x140ed12ca: mov r9, qword ptr [rbp - 0x78]
    r9 = v7388;

    // 0x140ed12ce: imul r12, qword ptr [r9 + 0x50]
    r12 = t198;

    // 0x140ed12da: imul r11, qword ptr [r9 + 0x120]
    r11 = t199;

    // 0x140ed1308: mov r15, r14
    r15 = v7427;

    // 0x140ed132d: mov rcx, qword ptr [r9 + 0xf8]
    rcx = v6672;

    // 0x140ed1345: imul rdi, rcx
    rdi = t200;

    // 0x140ed1353: mov rdx, rdi
    rdx = v9424;

    // 0x140ed1356: mov r10, rdi
    r10 = v9424;

    // 0x140ed1359: xor rdx, rsi
    rdx = t201;

    // 0x140ed135c: imul rdx, rsi
    rdx = t202;

    // 0x140ed1360: mov rcx, rdx
    rcx = v9441;

    // 0x140ed1363: shr rcx, 0x3c
    rcx = t203;

    // 0x140ed1367: mov rdi, rdx
    rdi = v9441;

    // 0x140ed136a: shr rdi, 0x20
    rdi = t204;

    // 0x140ed136e: shr rdi, cl
    rdi = t205;

    // 0x140ed1371: xor rdi, rdx
    rdi = t206;

    // 0x140ed1374: mov r14, rdi
    r14 = v9470;

    // 0x140ed1381: mov r8, r10
    r8 = v9432;

    // 0x140ed1384: xor r8, rdi
    r8 = t207;

    // 0x140ed1387: imul r8, rdi
    r8 = t208;

    // 0x140ed138b: mov rcx, r8
    rcx = v9490;

    // 0x140ed138e: shr rcx, 0x3c
    rcx = t209;

    // 0x140ed1392: mov rdx, r8
    rdx = v9490;

    // 0x140ed1395: shr rdx, 0x20
    rdx = t210;

    // 0x140ed1399: shr rdx, cl
    rdx = t211;

    // 0x140ed139c: imul r14, rsi
    r14 = t212;

    // 0x140ed13a0: xor rdx, r8
    rdx = t213;

    // 0x140ed13a3: imul rdx, rdi
    rdx = t214;

    // 0x140ed13b1: mov rdi, r10
    rdi = v9432;

    // 0x140ed13b4: mov r11, r10
    r11 = v9432;

    // 0x140ed13b7: xor rdi, rsi
    rdi = t215;

    // 0x140ed13ba: imul rdi, rsi
    rdi = t216;

    // 0x140ed13be: mov rcx, rdi
    rcx = v9547;

    // 0x140ed13c1: shr rcx, 0x3c
    rcx = t217;

    // 0x140ed13c5: mov r8, rdi
    r8 = v9547;

    // 0x140ed13c8: shr r8, 0x20
    r8 = t218;

    // 0x140ed13cc: shr r8, cl
    r8 = t219;

    // 0x140ed13cf: xor r8, rdi
    r8 = t220;

    // 0x140ed13d2: imul r8, rsi
    r8 = t221;

    // 0x140ed13d6: xor r8, rdx
    r8 = t222;

    // 0x140ed13e3: xor r10, r8
    r10 = t223;

    // 0x140ed13f0: mov rdi, r11
    rdi = v9538;

    // 0x140ed13fa: xor rdi, rsi
    rdi = t224;

    // 0x140ed13fd: imul rdi, rsi
    rdi = t225;

    // 0x140ed1401: mov rcx, rdi
    rcx = v9625;

    // 0x140ed1404: shr rcx, 0x3c
    rcx = t226;

    // 0x140ed1408: mov r8, rdi
    r8 = v9625;

    // 0x140ed140b: shr r8, 0x20
    r8 = t227;

    // 0x140ed140f: shr r8, cl
    r8 = t228;

    // 0x140ed1412: xor r8, rdi
    r8 = t229;

    // 0x140ed1415: imul r8, rsi
    r8 = t230;

    // 0x140ed1419: xor r8, rdx
    r8 = t231;

    // 0x140ed1426: xor rcx, r8
    rcx = t232;

    // 0x140ed1429: xor r14, rdx
    r14 = t233;

    // 0x140ed143d: add rsi, r14
    rsi = t234;

    // 0x140ed1442: or rcx, r10
    rcx = t235;

    // 0x140ed1445: sete dil
    rdi = t236;

    // 0x140ed1453: mov r10, r11
    r10 = v9538;

    // 0x140ed1456: xor r10, r8
    r10 = t237;

    // 0x140ed1459: imul r10, r8
    r10 = t238;

    // 0x140ed145d: mov rcx, r10
    rcx = v9736;

    // 0x140ed1460: shr rcx, 0x3c
    rcx = t239;

    // 0x140ed1464: mov r14, r10
    r14 = v9736;

    // 0x140ed1467: shr r14, 0x20
    r14 = t240;

    // 0x140ed146b: shr r14, cl
    r14 = t241;

    // 0x140ed146e: xor r14, r10
    r14 = t242;

    // 0x140ed1471: imul r14, r8
    r14 = t243;

    // 0x140ed1475: xor r14, rdx
    r14 = t244;

    // 0x140ed1485: mov r10, qword ptr [r9]
    r10 = v6726;

    // 0x140ed148f: mov rax, qword ptr [r9 + 8]
    rax = v6403;

    // 0x140ed149a: mov rax, qword ptr [r9 + 0x30]
    rax = v6750;

    // 0x140ed14a5: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x140ed14b3: mov rax, qword ptr [r9 + 0x100]
    rax = v6892;

    // 0x140ed14c1: mov rax, qword ptr [r9 + 0x150]
    rax = v2403;

    // 0x140ed14cf: mov rax, qword ptr [r9 + 0x158]
    rax = v6996;

    // 0x140ed14f9: mov rdx, qword ptr [r9 + 0x170]
    rdx = v7058;

    // 0x140ed1511: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7588;

    // 0x140ed153a: sete al
    rax = t245;

    // 0x140ed153d: and eax, edi
    rax = t246;

    // 0x140ed153f: mov rdi, rax
    rdi = v9960;

    // 0x140ed154c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7425;

    // 0x140ed1557: mov rcx, rdx
    rcx = v9980;

    // 0x140ed155e: mov r8, rdx
    r8 = v9980;

    // 0x140ed1573: mov rcx, r8
    rcx = v10020;

    // 0x140ed157a: imul rsi, rdi
    rsi = t247;

    // 0x140ed157e: mov r11, rdi
    r11 = v9967;

    // 0x140ed158f: sub rdx, rsi
    rdx = t248;

    // 0x140ed1597: add rdx, rsi
    rdx = v10040;

    // 0x140ed159a: sub rcx, rdx
    rcx = t249;

    // 0x140ed15a7: add rax, rcx
    rax = t250;

    // 0x140ed15b4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7934;

    // 0x140ed15bb: xor rdi, rsi
    rdi = t251;

    // 0x140ed15be: imul rdi, rsi
    rdi = t252;

    // 0x140ed15c2: mov rcx, rdi
    rcx = v10108;

    // 0x140ed15c5: shr rcx, 0x3c
    rcx = t253;

    // 0x140ed15c9: mov r8, rdi
    r8 = v10108;

    // 0x140ed15cc: shr r8, 0x20
    r8 = t254;

    // 0x140ed15d0: shr r8, cl
    r8 = t255;

    // 0x140ed15d8: add rax, rdx
    rax = v10071;

    // 0x140ed15db: xor r8, rdi
    r8 = t256;

    // 0x140ed15de: imul r8, rsi
    r8 = t257;

    // 0x140ed15e2: xor r8, qword ptr [rbp - 0x50]
    r8 = t258;

    // 0x140ed15f4: sub rdx, rax
    rdx = t259;

    // 0x140ed15fc: mov rsi, r8
    rsi = v10160;

    // 0x140ed15ff: sub rsi, rax
    rsi = t260;

    // 0x140ed1602: sub rsi, rdx
    rsi = v10194;

    // 0x140ed160f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8290;

    // 0x140ed1613: mov r8, rbx
    r8 = v10212;

    // 0x140ed1616: xor r8, rdi
    r8 = v10210;

    // 0x140ed161d: mov rcx, r8
    rcx = v10223;

    // 0x140ed1624: mov r9, r8
    r9 = v10223;

    // 0x140ed1638: add rcx, rsi
    rcx = t261;

    // 0x140ed1653: add rsi, rax
    rsi = v10141;

    // 0x140ed1656: mov rdi, r9
    rdi = v10273;

    // 0x140ed1659: sub rdi, rax
    rdi = t262;

    // 0x140ed165c: sub rdi, rdx
    rdi = v10307;

    // 0x140ed165f: sub rdi, rcx
    rdi = v10315;

    // 0x140ed166c: sub rax, rsi
    rax = t263;

    // 0x140ed1677: sub rdi, rax
    rdi = v10323;

    // 0x140ed1684: add rcx, rdi
    rcx = t264;

    // 0x140ed1687: add rsi, r10
    rsi = t265;

    // 0x140ed168a: add rsi, rax
    rsi = v10363;

    // 0x140ed1697: add rax, rsi
    rax = t266;

    // 0x140ed16a2: add rax, rcx
    rax = v10381;

    // 0x140ed16b2: mov rax, r14
    rax = v9942;

    // 0x140ed16b8: mov rcx, r11
    rcx = v10044;

    // 0x140ed16db: add rdx, rax
    rdx = v10431;

    // 0x140ed16e5: sub rsi, rax
    rsi = v10452;

    // 0x140ed16f4: mov rsi, rbx
    rsi = v10212;

    // 0x140ed16f7: mov rcx, rbx
    rcx = v10212;

    // 0x140ed1716: mov rcx, rdi
    rcx = v10536;

    // 0x140ed1724: mov r15, r11
    r15 = v10549;

    // 0x140ed172b: add r15, rax
    r15 = v10521;

    // 0x140ed172e: mov r12, r15
    r12 = v10562;

    // 0x140ed1731: add r15, rcx
    r15 = v10542;

    // 0x140ed1741: mov r9, r15
    r9 = v10572;

    // 0x140ed1778: mov r10, r9
    r10 = v10591;

    // 0x140ed17b6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8290;

    // 0x140ed1824: mov rdx, qword ptr [rbp - 0x118]
    rdx = v8950;

    // 0x140ed185c: mov r12, qword ptr [rbp - 0x88]
    r12 = v7934;

    // 0x140ed1863: and rcx, r12
    rcx = t267;

    // 0x140ed1866: add rcx, rcx
    rcx = t268;

    // 0x140ed1873: lea rdx, [r12 + r9]
    rdx = t269;

    // 0x140ed1877: mov r10, rdx
    r10 = v11048;

    // 0x140ed187a: sub rdx, rcx
    rdx = t270;

    // 0x140ed187d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v10475;

    // 0x140ed1884: lea rdi, [rbx + r14]
    rdi = v11020;

    // 0x140ed188d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10456;

    // 0x140ed1894: add r8, rdi
    r8 = v11064;

    // 0x140ed1897: mov rax, qword ptr [rbp - 0xd8]
    rax = v9806;

    // 0x140ed189e: add rax, rbx
    rax = v11078;

    // 0x140ed18a1: sub rax, rdi
    rax = v11080;

    // 0x140ed18a4: mov rcx, rax
    rcx = v11088;

    // 0x140ed18a7: mov r13, rax
    r13 = v11088;

    // 0x140ed18aa: mov r15, qword ptr [rbp - 0x68]
    r15 = v8213;

    // 0x140ed18b2: add r8, rcx
    r8 = v11102;

    // 0x140ed18bf: and r10, r11
    r10 = t271;

    // 0x140ed18c2: mov rsi, r12
    rsi = v11029;

    // 0x140ed18c5: shr rsi, 0x24
    rsi = t272;

    // 0x140ed18c9: shr r12, 0x23
    r12 = t273;

    // 0x140ed18cd: and r12d, 0x12a2513
    r12 = t274;

    // 0x140ed18d7: adc esi, 0
    rsi = t275;

    // 0x140ed18da: and rdx, r11
    rdx = t276;

    // 0x140ed18e0: sbb esi, r12d
    rsi = t277;

    // 0x140ed18ed: mov rax, qword ptr [rbp - 0x138]
    rax = v9102;

    // 0x140ed18f4: mov r10, qword ptr [rbp - 0x108]
    r10 = v9226;

    // 0x140ed1913: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9314;

    // 0x140ed191f: add esi, 0x8951289
    rsi = t278;

    // 0x140ed1925: shl rsi, 0x24
    rsi = t279;

    // 0x140ed1929: add rsi, rdx
    rsi = t280;

    // 0x140ed192c: add rsi, rbx
    rsi = v11250;

    // 0x140ed192f: sub rsi, rdi
    rsi = v11258;

    // 0x140ed1932: sub rsi, rcx
    rsi = v11266;

    // 0x140ed1935: sub r13, rcx
    r13 = v11098;

    // 0x140ed1938: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8633;

    // 0x140ed1940: add r8, rsi
    r8 = v11292;

    // 0x140ed1943: sub r13, rsi
    r13 = v11282;

    // 0x140ed1946: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8704;

    // 0x140ed194e: add r13, r8
    r13 = v11296;

    // 0x140ed1951: mov r12, qword ptr [rbp - 0x78]
    r12 = v7388;

    // 0x140ed1955: mov rax, qword ptr [rbp - 0x28]
    rax = v10393;

    // 0x140ed1962: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10973;

    // 0x140ed1966: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9858;

    // 0x140ed196d: sub rcx, rdx
    rcx = t281;

    // 0x140ed1978: mov rax, qword ptr [rbp - 0xe8]
    rax = v9819;

    // 0x140ed197f: sub rax, rdx
    rax = t282;

    // 0x140ed1982: add rdx, rcx
    rdx = v11354;

    // 0x140ed1985: sub rax, rcx
    rax = v11370;

    // 0x140ed1988: mov rcx, rsi
    rcx = v11312;

    // 0x140ed198b: or rcx, rdi
    rcx = v11290;

    // 0x140ed1992: add rax, rdx
    rax = v11378;

    // 0x140ed199a: mov rax, qword ptr [rbp - 0x140]
    rax = v9284;

    // 0x140ed19a6: mov rax, qword ptr [rbp - 0xc8]
    rax = v9942;

    // 0x140ed19ad: mov rdx, rax
    rdx = v11439;

    // 0x140ed19cb: and r9, r10
    r9 = v11463;

    // 0x140ed19eb: or r11, rax
    r11 = v11497;

    // 0x140ed19ee: mov rdx, r11
    rdx = v11535;

    // 0x140ed1a04: add rsi, r11
    rsi = v11535;

    // 0x140ed1a07: mov rax, qword ptr [rbp - 0xf0]
    rax = v9832;

    // 0x140ed1a0e: sub rax, r11
    rax = v11562;

    // 0x140ed1a1f: add rdi, rax
    rdi = v11564;

    // 0x140ed1a22: mov r11, qword ptr [rbp - 0x188]
    r11 = v8722;

    // 0x140ed1a2d: add rdi, rsi
    rdi = v11554;

    // 0x140ed1a42: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7427;

    // 0x140ed1a5c: add rsi, qword ptr [rbp - 0x60]
    rsi = v11624;

    // 0x140ed1a60: mov r10, qword ptr [rbp - 0x38]
    r10 = v7892;

    // 0x140ed1a68: or rcx, r15
    rcx = v11100;

    // 0x140ed1a6b: sub rsi, r14
    rsi = v11640;

    // 0x140ed1a72: add r14, rdx
    r14 = v11615;

    // 0x140ed1a82: add rcx, rsi
    rcx = v11683;

    // 0x140ed1a97: imul rcx, qword ptr [rbp - 0x158]
    rcx = t283;

    // 0x140ed1aa3: add rcx, qword ptr [rbp - 0x110]
    rcx = v9538;

    // 0x140ed1ac0: mov rax, qword ptr [rbp - 0x100]
    rax = v9845;

    // 0x140ed1ac7: imul rsi, rax
    rsi = t284;

    // 0x140ed1acb: mov r11, qword ptr [rbp - 0x40]
    r11 = v8571;

    // 0x140ed1acf: mov rdi, r11
    rdi = v11749;

    // 0x140ed1ad2: mov r15, qword ptr [rbp - 0x190]
    r15 = v8648;

    // 0x140ed1ad9: or rdi, r15
    rdi = v11753;

    // 0x140ed1aea: mov r8, rdi
    r8 = v11762;

    // 0x140ed1af1: add r8, rsi
    r8 = v11745;

    // 0x140ed1b02: imul rdx, rax
    rdx = t285;

    // 0x140ed1b06: add rdx, rdi
    rdx = v11788;

    // 0x140ed1b09: imul rcx, rax
    rcx = t286;

    // 0x140ed1b0d: add rcx, rdi
    rcx = v11800;

    // 0x140ed1b10: mov rbx, qword ptr [rbp - 0x90]
    rbx = v8684;

    // 0x140ed1b1b: add r8, rdx
    r8 = v11774;

    // 0x140ed1b1e: sub rcx, rdx
    rcx = v11804;

    // 0x140ed1b21: mov r13, qword ptr [rbp - 0x98]
    r13 = v8666;

    // 0x140ed1b2c: add rcx, r8
    rcx = v11818;

    // 0x140ed1b37: mov rcx, qword ptr [rbp - 0x170]
    rcx = v9299;

    // 0x140ed1b46: mov r8, qword ptr [rbp - 0x130]
    r8 = v9871;

    // 0x140ed1b4d: mov rdx, r8
    rdx = v11872;

    // 0x140ed1b50: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9927;

    // 0x140ed1b57: sub rdx, rsi
    rdx = v11874;

    // 0x140ed1b5a: mov rdi, r15
    rdi = v11753;

    // 0x140ed1b6b: imul rcx, r8
    rcx = t287;

    // 0x140ed1b6f: sub rcx, rsi
    rcx = v11894;

    // 0x140ed1b72: add rsi, rdi
    rsi = v11888;

    // 0x140ed1b75: sub rcx, rdi
    rcx = v11898;

    // 0x140ed1b78: sub rdx, rdi
    rdx = v11878;

    // 0x140ed1b7b: mov rdi, rcx
    rdi = v11914;

    // 0x140ed1b82: mov r15, r11
    r15 = v11749;

    // 0x140ed1b85: add rsi, rdi
    rsi = v11932;

    // 0x140ed1b88: sub rdx, rdi
    rdx = v11922;

    // 0x140ed1b8b: sub rcx, rdi
    rcx = v11914;

    // 0x140ed1b92: add rsi, rdx
    rsi = v11962;

    // 0x140ed1b95: sub rcx, rdx
    rcx = v11954;

    // 0x140ed1b98: mov r11, r13
    r11 = v11834;

    // 0x140ed1b9f: add rcx, rsi
    rcx = v11966;

    // 0x140ed1ba2: mov r13, qword ptr [rbp - 0x148]
    r13 = v9897;

    // 0x140ed1bba: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9884;

    // 0x140ed1bea: or rcx, r11
    rcx = v12060;

    // 0x140ed1bf1: imul rcx, rsi
    rcx = v12020;

    // 0x140ed1c0d: mov rcx, rax
    rcx = v11743;

    // 0x140ed1c10: mov rax, qword ptr [rbp - 0x10]
    rax = v10973;

    // 0x140ed1c14: sub rcx, rax
    rcx = v12120;

    // 0x140ed1c1b: add rcx, rax
    rcx = v12122;

    // 0x140ed1c1e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v9910;

    // 0x140ed1c25: sub rdx, rcx
    rdx = v12144;

    // 0x140ed1c28: mov rax, rdx
    rax = v12146;

    // 0x140ed1c2b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8213;

    // 0x140ed1c33: sub r8, rcx
    r8 = v11872;

    // 0x140ed1c36: add rcx, rax
    rcx = v12158;

    // 0x140ed1c39: sub r8, rax
    r8 = v12162;

    // 0x140ed1c3c: sub rdx, rax
    rdx = v12146;

    // 0x140ed1c3f: mov r9, qword ptr [rbp - 0x70]
    r9 = v8633;

    // 0x140ed1c47: add rcx, r8
    rcx = v12196;

    // 0x140ed1c4a: sub rdx, r8
    rdx = v12186;

    // 0x140ed1c52: add rdx, rcx
    rdx = v12200;

    // 0x140ed1c5d: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9681;

    // 0x140ed1c64: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10020;

    // 0x140ed1c68: sub rdx, rcx
    rdx = t288;

    // 0x140ed1c75: add rax, rdx
    rax = t289;

    // 0x140ed1c7c: add rax, rcx
    rax = v12239;

    // 0x140ed1c7f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10160;

    // 0x140ed1c83: sub rdx, rax
    rdx = t290;

    // 0x140ed1c90: add rcx, rdx
    rcx = t291;

    // 0x140ed1c97: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10273;

    // 0x140ed1c9b: sub rdx, rax
    rdx = t292;

    // 0x140ed1c9e: add rax, rcx
    rax = v12265;

    // 0x140ed1ca1: sub rdx, rcx
    rdx = v12299;

    // 0x140ed1cae: sub rcx, rax
    rcx = t293;

    // 0x140ed1cb5: sub rdx, rcx
    rdx = v12315;

    // 0x140ed1cb8: mov r8, rdx
    r8 = v12337;

    // 0x140ed1cc5: add rdx, r8
    rdx = t294;

    // 0x140ed1cc8: add rax, qword ptr [rbp - 0x120]
    rax = t295;

    // 0x140ed1cd3: add rax, rcx
    rax = v12357;

    // 0x140ed1ce0: add rcx, rax
    rcx = t296;

    // 0x140ed1ce3: add rcx, rdx
    rcx = v12379;

    // 0x140ed1cf8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9967;

    // 0x140ed1cfc: imul rax, rdx
    rax = t297;

    // 0x140ed1d0a: imul rcx, rdx
    rcx = t298;

    // 0x140ed1d18: add rdx, rcx
    rdx = t299;

    // 0x140ed1d1f: sub rcx, rdx
    rcx = v12416;

    // 0x140ed1d2c: add rsi, rcx
    rsi = t300;

    // 0x140ed1d33: sub rcx, rsi
    rcx = v12434;

    // 0x140ed1d40: add rdi, rcx
    rdi = t301;

    // 0x140ed1d47: sub rcx, rdi
    rcx = v12456;

    // 0x140ed1d54: lea r9, [rcx + r8]
    r9 = t302;

    // 0x140ed1d5c: sub rcx, r9
    rcx = v12478;

    // 0x140ed1d69: add r10, rcx
    r10 = t303;

    // 0x140ed1d70: sub rcx, r10
    rcx = v12494;

    // 0x140ed1d73: add rcx, r8
    rcx = t304;

    // 0x140ed1d7a: add rax, qword ptr [rbp - 0x198]
    rax = t305;

    // 0x140ed1d81: add rax, rdx
    rax = v12536;

    // 0x140ed1d84: add rax, rsi
    rax = v12544;

    // 0x140ed1d87: add rax, rdi
    rax = v12552;

    // 0x140ed1d8a: add rax, r9
    rax = v12560;

    // 0x140ed1d8d: add rax, r10
    rax = v12568;

    // 0x140ed1d90: add rax, rcx
    rax = v12576;

    // 0x140ed1d9d: add rcx, rax
    rcx = t306;

    // 0x140ed1da0: add rcx, qword ptr [rbp - 0x28]
    rcx = t307;

    // 0x140ed1dab: pop rbp
    rbp = v7398;

    // 0x1403d5291: mov rsp, r12
    rsp = v11326;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11318;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11407;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11426;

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
    r9 = v11592;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11691;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11720;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11840;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11859;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11988;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12220;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12642;

    // 0x14014ff7b: mov rax, rcx
    rax = v12636;

    // 0x14014ff88: mov r10, rsi
    r10 = v12770;

    // 0x14014ff8b: imul r10, r8
    r10 = t308;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12778;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t309;

    // 0x14014ff96: mov rcx, r10
    rcx = v12778;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t310;

    // 0x14014ff9d: shr rbx, cl
    rbx = t311;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12692;

    // 0x14014ffa3: xor rbx, r10
    rbx = t312;

    // 0x14014ffa6: imul rbx, r8
    rbx = t313;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t314;

    // 0x14014ffb1: or rax, r9
    rax = v12666;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t315;

    // 0x14014ffc9: neg rcx
    rcx = t316;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t317;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t318;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t319;

    // 0x14014fff8: imul rdx, rbx
    rdx = t320;

    // 0x140150003: sub r9, rdx
    r9 = t321;

    // 0x140150006: mov rdx, rax
    rdx = v12834;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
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
    *(uint8_t*)0x7fff001fee77 = t329;
    *(uint8_t*)0x7fff001fee76 = t330;
    *(uint8_t*)0x7fff001fee75 = t331;
    *(uint8_t*)0x7fff001fee74 = t332;
    *(uint8_t*)0x7fff001fee73 = t333;
    *(uint8_t*)0x7fff001fee72 = t334;
    *(uint8_t*)0x7fff001fee71 = t335;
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
    *(uint8_t*)0x7fff001fee97 = t336;
    *(uint8_t*)0x7fff001fee96 = t337;
    *(uint8_t*)0x7fff001fee95 = t338;
    *(uint8_t*)0x7fff001fee94 = t339;
    *(uint8_t*)0x7fff001fee93 = t340;
    *(uint8_t*)0x7fff001fee92 = t341;
    *(uint8_t*)0x7fff001fee91 = t342;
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
    *(uint8_t*)0x7fff001feecf = t343;
    *(uint8_t*)0x7fff001feece = t344;
    *(uint8_t*)0x7fff001feecd = t345;
    *(uint8_t*)0x7fff001feecc = t346;
    *(uint8_t*)0x7fff001feecb = t347;
    *(uint8_t*)0x7fff001feeca = t348;
    *(uint8_t*)0x7fff001feec9 = t349;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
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
    *(uint8_t*)0x7fff001fef2f = t357;
    *(uint8_t*)0x7fff001fef2e = t358;
    *(uint8_t*)0x7fff001fef2d = t359;
    *(uint8_t*)0x7fff001fef2c = t360;
    *(uint8_t*)0x7fff001fef2b = t361;
    *(uint8_t*)0x7fff001fef2a = t362;
    *(uint8_t*)0x7fff001fef29 = t363;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t364;
    *(uint8_t*)0x7fff001fef3e = t365;
    *(uint8_t*)0x7fff001fef3d = t366;
    *(uint8_t*)0x7fff001fef3c = t367;
    *(uint8_t*)0x7fff001fef3b = t368;
    *(uint8_t*)0x7fff001fef3a = t369;
    *(uint8_t*)0x7fff001fef39 = t370;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t371;
    *(uint8_t*)0x7fff001fef46 = t372;
    *(uint8_t*)0x7fff001fef45 = t373;
    *(uint8_t*)0x7fff001fef44 = t374;
    *(uint8_t*)0x7fff001fef43 = t375;
    *(uint8_t*)0x7fff001fef42 = t376;
    *(uint8_t*)0x7fff001fef41 = t377;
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
    *(uint8_t*)0x7fff001fef67 = t378;
    *(uint8_t*)0x7fff001fef66 = t379;
    *(uint8_t*)0x7fff001fef65 = t380;
    *(uint8_t*)0x7fff001fef64 = t381;
    *(uint8_t*)0x7fff001fef63 = t382;
    *(uint8_t*)0x7fff001fef62 = t383;
    *(uint8_t*)0x7fff001fef61 = t384;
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
    *(uint8_t*)0x7fff001fef97 = t385;
    *(uint8_t*)0x7fff001fef96 = t386;
    *(uint8_t*)0x7fff001fef95 = t387;
    *(uint8_t*)0x7fff001fef94 = t388;
    *(uint8_t*)0x7fff001fef93 = t389;
    *(uint8_t*)0x7fff001fef92 = t390;
    *(uint8_t*)0x7fff001fef91 = t391;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t392;
    *(uint8_t*)0x7fff001fef9e = t393;
    *(uint8_t*)0x7fff001fef9d = t394;
    *(uint8_t*)0x7fff001fef9c = t395;
    *(uint8_t*)0x7fff001fef9b = t396;
    *(uint8_t*)0x7fff001fef9a = t397;
    *(uint8_t*)0x7fff001fef99 = t398;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t399;
    *(uint8_t*)0x7fff001fefb6 = t400;
    *(uint8_t*)0x7fff001fefb5 = t401;
    *(uint8_t*)0x7fff001fefb4 = t402;
    *(uint8_t*)0x7fff001fefb3 = t403;
    *(uint8_t*)0x7fff001fefb2 = t404;
    *(uint8_t*)0x7fff001fefb1 = t405;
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

    // 0x1403c1cca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426daba9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426dabba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fc0273: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fc0298: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbc570601b5118c73;

    // 0x140fc02ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa2ec4fd351ab3b7a;

    // 0x140fc02b1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x140fc02bf: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa2ec4fd351ab3b79;

    // 0x140fc02d0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x18156974db262f25;

    // 0x140fc02e3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x18156974db262f26;

    // 0x140fc02e9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2883;

    // 0x140fc02f9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbc570601b5118c74;

    // 0x140fc0302: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2913;

    // 0x140fc0381: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t406;
    *(uint8_t*)0x7fff001fedee = t407;
    *(uint8_t*)0x7fff001feded = t408;
    *(uint8_t*)0x7fff001fedec = t409;
    *(uint8_t*)0x7fff001fedeb = t410;
    *(uint8_t*)0x7fff001fedea = t411;
    *(uint8_t*)0x7fff001fede9 = t412;
    *(uint64_t*)0x7fff001fede8 = v2972;

    // 0x140fc03a8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t413;
    *(uint8_t*)0x7fff001fedce = t414;
    *(uint8_t*)0x7fff001fedcd = t415;
    *(uint8_t*)0x7fff001fedcc = t416;
    *(uint8_t*)0x7fff001fedcb = t417;
    *(uint8_t*)0x7fff001fedca = t418;
    *(uint8_t*)0x7fff001fedc9 = t419;
    *(uint64_t*)0x7fff001fedc8 = v3108;

    // 0x140fc0416: cmp r14, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x140fc044d: and edi, r10d
    *(bytes<0>*)<sym> = t421;

    // 0x140fc0450: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t422;
    *(uint8_t*)0x7fff001fede6 = t423;
    *(uint8_t*)0x7fff001fede5 = t424;
    *(uint8_t*)0x7fff001fede4 = t425;
    *(uint8_t*)0x7fff001fede3 = t426;
    *(uint8_t*)0x7fff001fede2 = t427;
    *(uint8_t*)0x7fff001fede1 = t428;
    *(uint64_t*)0x7fff001fede0 = v3295;

    // 0x140fc0490: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3250;

    // 0x140fc04d0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3324;

    // 0x140fc0525: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xda4018ac5a445498;

    // 0x140fc0539: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3572;

    // 0x140fc0543: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x5c;

    // 0x140fc0553: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3619;

    // 0x140fc057d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t429;
    *(uint8_t*)0x7fff001fed56 = t430;
    *(uint8_t*)0x7fff001fed55 = t431;
    *(uint8_t*)0x7fff001fed54 = t432;
    *(uint8_t*)0x7fff001fed53 = t433;
    *(uint8_t*)0x7fff001fed52 = t434;
    *(uint8_t*)0x7fff001fed51 = t435;
    *(uint64_t*)0x7fff001fed50 = v3653;

    // 0x140fc0599: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t436;
    *(uint8_t*)0x7fff001fed4e = t437;
    *(uint8_t*)0x7fff001fed4d = t438;
    *(uint8_t*)0x7fff001fed4c = t439;
    *(uint8_t*)0x7fff001fed4b = t440;
    *(uint8_t*)0x7fff001fed4a = t441;
    *(uint8_t*)0x7fff001fed49 = t442;
    *(uint64_t*)0x7fff001fed48 = v3674;

    // 0x140fc05e5: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3254;

    // 0x140fc05ef: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3771;

    // 0x140fc05f7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t443;
    *(uint8_t*)0x7fff001fee06 = t444;
    *(uint8_t*)0x7fff001fee05 = t445;
    *(uint8_t*)0x7fff001fee04 = t446;
    *(uint8_t*)0x7fff001fee03 = t447;
    *(uint8_t*)0x7fff001fee02 = t448;
    *(uint8_t*)0x7fff001fee01 = t449;
    *(uint64_t*)0x7fff001fee00 = v3784;

    // 0x140fc05ff: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t450;
    *(uint8_t*)0x7fff001fee1e = t451;
    *(uint8_t*)0x7fff001fee1d = t452;
    *(uint8_t*)0x7fff001fee1c = t453;
    *(uint8_t*)0x7fff001fee1b = t454;
    *(uint8_t*)0x7fff001fee1a = t455;
    *(uint8_t*)0x7fff001fee19 = t456;
    *(uint64_t*)0x7fff001fee18 = v3797;

    // 0x140fc0611: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t457;
    *(uint8_t*)0x7fff001fed76 = t458;
    *(uint8_t*)0x7fff001fed75 = t459;
    *(uint8_t*)0x7fff001fed74 = t460;
    *(uint8_t*)0x7fff001fed73 = t461;
    *(uint8_t*)0x7fff001fed72 = t462;
    *(uint8_t*)0x7fff001fed71 = t463;
    *(uint64_t*)0x7fff001fed70 = v3812;

    // 0x140fc061f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t464;
    *(uint8_t*)0x7fff001fed5e = t465;
    *(uint8_t*)0x7fff001fed5d = t466;
    *(uint8_t*)0x7fff001fed5c = t467;
    *(uint8_t*)0x7fff001fed5b = t468;
    *(uint8_t*)0x7fff001fed5a = t469;
    *(uint8_t*)0x7fff001fed59 = t470;
    *(uint64_t*)0x7fff001fed58 = v3825;

    // 0x140fc0747: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t471;
    *(uint8_t*)0x7fff001fed7e = t472;
    *(uint8_t*)0x7fff001fed7d = t473;
    *(uint8_t*)0x7fff001fed7c = t474;
    *(uint8_t*)0x7fff001fed7b = t475;
    *(uint8_t*)0x7fff001fed7a = t476;
    *(uint8_t*)0x7fff001fed79 = t477;
    *(uint64_t*)0x7fff001fed78 = v3693;

    // 0x140fc075f: mov qword ptr [r9 + r8], r11
    *(uint8_t*)0x7fff001fed37 = t478;
    *(uint8_t*)0x7fff001fed36 = t479;
    *(uint8_t*)0x7fff001fed35 = t480;
    *(uint8_t*)0x7fff001fed34 = t481;
    *(uint8_t*)0x7fff001fed33 = t482;
    *(uint8_t*)0x7fff001fed32 = t483;
    *(uint8_t*)0x7fff001fed31 = t484;
    *(uint64_t*)0x7fff001fed30 = v4205;

    // 0x140fc07a6: mov dword ptr [r9 + r8], esi
    *(uint32_t*)0x7fff001fed30 = 0x8ecaa148;

    // 0x140fc08cc: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x7fff001fed37 = t478;
    *(uint8_t*)0x7fff001fed36 = t479;
    *(uint8_t*)0x7fff001fed35 = t480;
    *(uint8_t*)0x7fff001fed34 = t481;
    *(uint8_t*)0x7fff001fed33 = t482;
    *(uint8_t*)0x7fff001fed32 = t483;
    *(uint8_t*)0x7fff001fed31 = t484;
    *(uint64_t*)0x7fff001fed30 = v4205;

    // 0x140fc0978: movdqu xmmword ptr [rdi + rsi], xmm0
    *(uint128_t*)0x7fff001fed30 = 0xffffffffffffffff7b421bbb0f4adec8;

    // 0x140fc09ce: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3810;

    // 0x140fc0a08: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001fed37 = t485;
    *(uint8_t*)0x7fff001fed36 = t486;
    *(uint8_t*)0x7fff001fed35 = t487;
    *(uint8_t*)0x7fff001fed34 = t488;
    *(uint8_t*)0x7fff001fed33 = t489;
    *(uint8_t*)0x7fff001fed32 = t490;
    *(uint8_t*)0x7fff001fed31 = t491;
    *(uint64_t*)0x7fff001fed30 = v5012;

    // 0x140fc0a5e: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5121;

    // 0x140fc0b13: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5321;

    // 0x140fc0b31: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x85;
    *(uint8_t*)0x7fff001fed96 = 0x41;
    *(uint8_t*)0x7fff001fed95 = 0xcb;
    *(uint8_t*)0x7fff001fed94 = 0xfc;
    *(uint8_t*)0x7fff001fed93 = 0xfe;
    *(uint8_t*)0x7fff001fed92 = 0xd6;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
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
    *(uint8_t*)0x7fff001fee27 = t492;
    *(uint8_t*)0x7fff001fee26 = t493;
    *(uint8_t*)0x7fff001fee25 = t494;
    *(uint8_t*)0x7fff001fee24 = t495;
    *(uint8_t*)0x7fff001fee23 = t496;
    *(uint8_t*)0x7fff001fee22 = t497;
    *(uint8_t*)0x7fff001fee21 = t498;
    *(uint64_t*)0x7fff001fee20 = v6245;

    // 0x140fc0e18: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4220;

    // 0x140fc0e56: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6345;

    // 0x140fc0e60: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6365;

    // 0x140fc0e84: add eax, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x140fc0e86: add eax, 0x9873f2b2
    *(bytes<0>*)<sym> = t500;

    // 0x140fc0eb5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t501;
    *(uint8_t*)0x7fff001fee1e = t502;
    *(uint8_t*)0x7fff001fee1d = t503;
    *(uint8_t*)0x7fff001fee1c = t504;
    *(uint8_t*)0x7fff001fee1b = t505;
    *(uint8_t*)0x7fff001fee1a = t506;
    *(uint8_t*)0x7fff001fee19 = t507;
    *(uint64_t*)0x7fff001fee18 = v6466;

    // 0x140fc0ed8: add r9d, esi
    *(bytes<0>*)<sym> = t508;

    // 0x140fc0edb: and r9d, 0x7fff
    *(bytes<0>*)<sym> = t509;

    // 0x140fc0ee2: mov r14d, esi
    *(bytes<0>*)<sym> = t508;

    // 0x140fc0ee5: shr r14d, 0xf
    *(bytes<0>*)<sym> = t510;

    // 0x140fc0eec: cmp ax, r9w
    *(bytes<0>*)<sym> = t511;

    // 0x140fc0ef4: add r14d, r13d
    *(bytes<0>*)<sym> = t512;

    // 0x140fc0efa: shl eax, 0xf
    *(bytes<0>*)<sym> = t513;

    // 0x140fc0efd: or eax, r9d
    *(bytes<0>*)<sym> = t514;

    // 0x140fc0f00: mov r9d, esi
    *(bytes<0>*)<sym> = t508;

    // 0x140fc0f03: shr r9d, 0x1e
    *(bytes<0>*)<sym> = t515;

    // 0x140fc0f07: test r14d, 0x7fff
    *(bytes<0>*)<sym> = t516;

    // 0x140fc0f18: movzx r9d, r13b
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x140fc0f1c: shl r9d, 0x1e
    *(bytes<0>*)<sym> = t519;

    // 0x140fc0f20: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t520;

    // 0x140fc0f25: or eax, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x140fc0f92: mov r14d, dword ptr [rax + r14]
    *(bytes<0>*)<sym> = t522;

    // 0x140fc0fa1: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t523;
    *(uint8_t*)0x7fff001fee46 = t524;
    *(uint8_t*)0x7fff001fee45 = t525;
    *(uint8_t*)0x7fff001fee44 = t526;
    *(uint8_t*)0x7fff001fee43 = t527;
    *(uint8_t*)0x7fff001fee42 = t528;
    *(uint8_t*)0x7fff001fee41 = t529;
    *(uint64_t*)0x7fff001fee40 = v6726;

    // 0x140fc0fa4: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t530;
    *(uint8_t*)0x7fff001fee4e = t531;
    *(uint8_t*)0x7fff001fee4d = t532;
    *(uint8_t*)0x7fff001fee4c = t533;
    *(uint8_t*)0x7fff001fee4b = t534;
    *(uint8_t*)0x7fff001fee4a = t535;
    *(uint8_t*)0x7fff001fee49 = t536;
    *(uint64_t*)0x7fff001fee48 = v6403;

    // 0x140fc0fac: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t537;
    *(uint8_t*)0x7fff001fee76 = t538;
    *(uint8_t*)0x7fff001fee75 = t539;
    *(uint8_t*)0x7fff001fee74 = t540;
    *(uint8_t*)0x7fff001fee73 = t541;
    *(uint8_t*)0x7fff001fee72 = t542;
    *(uint8_t*)0x7fff001fee71 = t543;
    *(uint64_t*)0x7fff001fee70 = v6750;

    // 0x140fc0fb0: mov qword ptr [rax + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t544;
    *(uint8_t*)0x7fff001fee96 = t545;
    *(uint8_t*)0x7fff001fee95 = t546;
    *(uint8_t*)0x7fff001fee94 = t547;
    *(uint8_t*)0x7fff001fee93 = t548;
    *(uint8_t*)0x7fff001fee92 = t549;
    *(uint8_t*)0x7fff001fee91 = t550;
    *(uint64_t*)0x7fff001fee90 = v6499;

    // 0x140fc0fb4: mov qword ptr [rax + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t551;
    *(uint8_t*)0x7fff001fef3e = t552;
    *(uint8_t*)0x7fff001fef3d = t553;
    *(uint8_t*)0x7fff001fef3c = t554;
    *(uint8_t*)0x7fff001fef3b = t555;
    *(uint8_t*)0x7fff001fef3a = t556;
    *(uint8_t*)0x7fff001fef39 = t557;
    *(uint64_t*)0x7fff001fef38 = v6672;

    // 0x140fc1022: mov qword ptr [r13 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t558;
    *(uint8_t*)0x7fff001fef46 = t559;
    *(uint8_t*)0x7fff001fef45 = t560;
    *(uint8_t*)0x7fff001fef44 = t561;
    *(uint8_t*)0x7fff001fef43 = t562;
    *(uint8_t*)0x7fff001fef42 = t563;
    *(uint8_t*)0x7fff001fef41 = t564;
    *(uint64_t*)0x7fff001fef40 = v6892;

    // 0x140fc1030: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t565;
    *(uint8_t*)0x7fff001fef66 = t566;
    *(uint8_t*)0x7fff001fef65 = t567;
    *(uint8_t*)0x7fff001fef64 = t568;
    *(uint8_t*)0x7fff001fef63 = t569;
    *(uint8_t*)0x7fff001fef62 = t570;
    *(uint8_t*)0x7fff001fef61 = t571;
    *(uint64_t*)0x7fff001fef60 = v6911;

    // 0x140fc1073: mov qword ptr [r13 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t572;
    *(uint8_t*)0x7fff001fef9e = t573;
    *(uint8_t*)0x7fff001fef9d = t574;
    *(uint8_t*)0x7fff001fef9c = t575;
    *(uint8_t*)0x7fff001fef9b = t576;
    *(uint8_t*)0x7fff001fef9a = t577;
    *(uint8_t*)0x7fff001fef99 = t578;
    *(uint64_t*)0x7fff001fef98 = v6996;

    // 0x140fc10b3: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t579;
    *(uint8_t*)0x7fff001fefb6 = t580;
    *(uint8_t*)0x7fff001fefb5 = t581;
    *(uint8_t*)0x7fff001fefb4 = t582;
    *(uint8_t*)0x7fff001fefb3 = t583;
    *(uint8_t*)0x7fff001fefb2 = t584;
    *(uint8_t*)0x7fff001fefb1 = t585;
    *(uint64_t*)0x7fff001fefb0 = v7058;

    // 0x140fc1137: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7201;

    // 0x140ed0ca1: push rbp
    *(uint8_t*)0x7fff001fee37 = t586;
    *(uint8_t*)0x7fff001fee36 = t587;
    *(uint8_t*)0x7fff001fee35 = t588;
    *(uint8_t*)0x7fff001fee34 = t589;
    *(uint8_t*)0x7fff001fee33 = t590;
    *(uint8_t*)0x7fff001fee32 = t591;
    *(uint8_t*)0x7fff001fee31 = t592;
    *(uint64_t*)0x7fff001fee30 = v7398;

    // 0x140ed0cc3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x698a2096ad1d2285;

    // 0x140ed0cc6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140ed0cd6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x698a2096ad1d2286;

    // 0x140ed0cdc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7460;

    // 0x140ed0ce8: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7473;

    // 0x140ed0cf8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb565e843752833a4;

    // 0x140ed0d0d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf8476ba02b276fb4;

    // 0x140ed0d2d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7539;

    // 0x140ed0d4b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7588;

    // 0x140ed0db7: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v7425;

    // 0x140ed0ded: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v7696;

    // 0x140ed0e42: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7892;

    // 0x140ed0ec4: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t593;
    *(uint8_t*)0x7fff001fedae = t594;
    *(uint8_t*)0x7fff001fedad = t595;
    *(uint8_t*)0x7fff001fedac = t596;
    *(uint8_t*)0x7fff001fedab = t597;
    *(uint8_t*)0x7fff001fedaa = t598;
    *(uint8_t*)0x7fff001feda9 = t599;
    *(uint64_t*)0x7fff001feda8 = v7934;

    // 0x140ed0efa: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t600;
    *(uint8_t*)0x7fff001fede6 = t601;
    *(uint8_t*)0x7fff001fede5 = t602;
    *(uint8_t*)0x7fff001fede4 = t603;
    *(uint8_t*)0x7fff001fede3 = t604;
    *(uint8_t*)0x7fff001fede2 = t605;
    *(uint8_t*)0x7fff001fede1 = t606;
    *(uint64_t*)0x7fff001fede0 = v8030;

    // 0x140ed0f53: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8213;

    // 0x140ed0f65: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8258;

    // 0x140ed0f7e: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v7388;

    // 0x140ed0ff0: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8290;

    // 0x140ed1016: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v8386;

    // 0x140ed1070: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8571;

    // 0x140ed1090: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8615;

    // 0x140ed109a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8633;

    // 0x140ed10a4: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v8648;

    // 0x140ed10ae: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8666;

    // 0x140ed10b8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8684;

    // 0x140ed10c5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8704;

    // 0x140ed10cc: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v8722;

    // 0x140ed1195: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v8781;

    // 0x140ed11a6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x2a;
    *(uint8_t*)0x7fff001fed1e = 0x45;
    *(uint8_t*)0x7fff001fed1d = 0x25;
    *(uint8_t*)0x7fff001fed1c = 0x25;
    *(uint8_t*)0x7fff001fed1b = 0x28;
    *(uint8_t*)0x7fff001fed1a = 0x2e;
    *(uint8_t*)0x7fff001fed19 = 0x1e;
    *(uint64_t*)0x7fff001fed18 = v8950;

    // 0x140ed122d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xc;
    *(uint8_t*)0x7fff001fecfe = 0x8f;
    *(uint8_t*)0x7fff001fecfd = 0x81;
    *(uint8_t*)0x7fff001fecfc = 0x34;
    *(uint8_t*)0x7fff001fecfb = 0xe2;
    *(uint8_t*)0x7fff001fecfa = 0xe8;
    *(uint8_t*)0x7fff001fecf9 = 0xb9;
    *(uint64_t*)0x7fff001fecf8 = v9102;

    // 0x140ed129c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v9226;

    // 0x140ed12d3: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = t607;
    *(uint8_t*)0x7fff001fecf6 = t608;
    *(uint8_t*)0x7fff001fecf5 = t609;
    *(uint8_t*)0x7fff001fecf4 = t610;
    *(uint8_t*)0x7fff001fecf3 = t611;
    *(uint8_t*)0x7fff001fecf2 = t612;
    *(uint8_t*)0x7fff001fecf1 = t613;
    *(uint64_t*)0x7fff001fecf0 = v9284;

    // 0x140ed12e2: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t614;
    *(uint8_t*)0x7fff001fecc6 = t615;
    *(uint8_t*)0x7fff001fecc5 = t616;
    *(uint8_t*)0x7fff001fecc4 = t617;
    *(uint8_t*)0x7fff001fecc3 = t618;
    *(uint8_t*)0x7fff001fecc2 = t619;
    *(uint8_t*)0x7fff001fecc1 = t620;
    *(uint64_t*)0x7fff001fecc0 = v9299;

    // 0x140ed12ed: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9314;

    // 0x140ed1301: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x13;
    *(uint8_t*)0x7fff001fecbe = 0xfc;
    *(uint8_t*)0x7fff001fecbd = 0x20;
    *(uint8_t*)0x7fff001fecbc = 0x2d;
    *(uint8_t*)0x7fff001fecbb = 0xc6;
    *(uint8_t*)0x7fff001fecba = 0x2e;
    *(uint8_t*)0x7fff001fecb9 = 0xf8;
    *(uint64_t*)0x7fff001fecb8 = v9331;

    // 0x140ed130b: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x59;
    *(uint8_t*)0x7fff001fed66 = 0x73;
    *(uint8_t*)0x7fff001fed65 = 0xda;
    *(uint8_t*)0x7fff001fed64 = 0x32;
    *(uint8_t*)0x7fff001fed63 = 0x50;
    *(uint8_t*)0x7fff001fed62 = 0x15;
    *(uint8_t*)0x7fff001fed61 = 0x6c;
    *(uint64_t*)0x7fff001fed60 = v7427;

    // 0x140ed1321: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x5b;
    *(uint8_t*)0x7fff001fee1e = 0xdb;
    *(uint8_t*)0x7fff001fee1d = 0x55;
    *(uint8_t*)0x7fff001fee1c = 0x82;
    *(uint8_t*)0x7fff001fee1b = 0x64;
    *(uint8_t*)0x7fff001fee1a = 0xec;
    *(uint8_t*)0x7fff001fee19 = 0x3d;
    *(uint64_t*)0x7fff001fee18 = v9371;

    // 0x140ed1329: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v9390;

    // 0x140ed1334: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t621;
    *(uint8_t*)0x7fff001fecde = t622;
    *(uint8_t*)0x7fff001fecdd = t623;
    *(uint8_t*)0x7fff001fecdc = t624;
    *(uint8_t*)0x7fff001fecdb = t625;
    *(uint8_t*)0x7fff001fecda = t626;
    *(uint8_t*)0x7fff001fecd9 = t627;
    *(uint64_t*)0x7fff001fecd8 = v9409;

    // 0x140ed13f3: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t628;
    *(uint8_t*)0x7fff001fed26 = t629;
    *(uint8_t*)0x7fff001fed25 = t630;
    *(uint8_t*)0x7fff001fed24 = t631;
    *(uint8_t*)0x7fff001fed23 = t632;
    *(uint8_t*)0x7fff001fed22 = t633;
    *(uint8_t*)0x7fff001fed21 = t634;
    *(uint64_t*)0x7fff001fed20 = v9538;

    // 0x140ed142c: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = t635;
    *(uint8_t*)0x7fff001fecce = t636;
    *(uint8_t*)0x7fff001feccd = t637;
    *(uint8_t*)0x7fff001feccc = t638;
    *(uint8_t*)0x7fff001feccb = t639;
    *(uint8_t*)0x7fff001fecca = t640;
    *(uint8_t*)0x7fff001fecc9 = t641;
    *(uint64_t*)0x7fff001fecc8 = v9681;

    // 0x140ed1482: cmp r14, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x140ed1488: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t643;
    *(uint8_t*)0x7fff001fed16 = t644;
    *(uint8_t*)0x7fff001fed15 = t645;
    *(uint8_t*)0x7fff001fed14 = t646;
    *(uint8_t*)0x7fff001fed13 = t647;
    *(uint8_t*)0x7fff001fed12 = t648;
    *(uint8_t*)0x7fff001fed11 = t649;
    *(uint64_t*)0x7fff001fed10 = v9793;

    // 0x140ed1493: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t650;
    *(uint8_t*)0x7fff001fed5e = t651;
    *(uint8_t*)0x7fff001fed5d = t652;
    *(uint8_t*)0x7fff001fed5c = t653;
    *(uint8_t*)0x7fff001fed5b = t654;
    *(uint8_t*)0x7fff001fed5a = t655;
    *(uint8_t*)0x7fff001fed59 = t656;
    *(uint64_t*)0x7fff001fed58 = v9806;

    // 0x140ed149e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t657;
    *(uint8_t*)0x7fff001fed4e = t658;
    *(uint8_t*)0x7fff001fed4d = t659;
    *(uint8_t*)0x7fff001fed4c = t660;
    *(uint8_t*)0x7fff001fed4b = t661;
    *(uint8_t*)0x7fff001fed4a = t662;
    *(uint8_t*)0x7fff001fed49 = t663;
    *(uint64_t*)0x7fff001fed48 = v9819;

    // 0x140ed14ac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t664;
    *(uint8_t*)0x7fff001fed46 = t665;
    *(uint8_t*)0x7fff001fed45 = t666;
    *(uint8_t*)0x7fff001fed44 = t667;
    *(uint8_t*)0x7fff001fed43 = t668;
    *(uint8_t*)0x7fff001fed42 = t669;
    *(uint8_t*)0x7fff001fed41 = t670;
    *(uint64_t*)0x7fff001fed40 = v9832;

    // 0x140ed14ba: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t671;
    *(uint8_t*)0x7fff001fed36 = t672;
    *(uint8_t*)0x7fff001fed35 = t673;
    *(uint8_t*)0x7fff001fed34 = t674;
    *(uint8_t*)0x7fff001fed33 = t675;
    *(uint8_t*)0x7fff001fed32 = t676;
    *(uint8_t*)0x7fff001fed31 = t677;
    *(uint64_t*)0x7fff001fed30 = v9845;

    // 0x140ed14c8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t678;
    *(uint8_t*)0x7fff001fed56 = t679;
    *(uint8_t*)0x7fff001fed55 = t680;
    *(uint8_t*)0x7fff001fed54 = t681;
    *(uint8_t*)0x7fff001fed53 = t682;
    *(uint8_t*)0x7fff001fed52 = t683;
    *(uint8_t*)0x7fff001fed51 = t684;
    *(uint64_t*)0x7fff001fed50 = v9858;

    // 0x140ed14d6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t685;
    *(uint8_t*)0x7fff001fed06 = t686;
    *(uint8_t*)0x7fff001fed05 = t687;
    *(uint8_t*)0x7fff001fed04 = t688;
    *(uint8_t*)0x7fff001fed03 = t689;
    *(uint8_t*)0x7fff001fed02 = t690;
    *(uint8_t*)0x7fff001fed01 = t691;
    *(uint64_t*)0x7fff001fed00 = v9871;

    // 0x140ed14e4: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9884;

    // 0x140ed14f2: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9897;

    // 0x140ed1500: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t692;
    *(uint8_t*)0x7fff001fecd6 = t693;
    *(uint8_t*)0x7fff001fecd5 = t694;
    *(uint8_t*)0x7fff001fecd4 = t695;
    *(uint8_t*)0x7fff001fecd3 = t696;
    *(uint8_t*)0x7fff001fecd2 = t697;
    *(uint8_t*)0x7fff001fecd1 = t698;
    *(uint64_t*)0x7fff001fecd0 = v9910;

    // 0x140ed1519: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9927;

    // 0x140ed152e: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9942;

    // 0x140ed153d: and eax, edi
    *(bytes<0>*)<sym> = t699;

    // 0x140ed1576: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xf0;
    *(uint8_t*)0x7fff001fedde = 0x13;
    *(uint8_t*)0x7fff001feddd = 0x74;
    *(uint8_t*)0x7fff001feddc = 0xc;
    *(uint8_t*)0x7fff001feddb = 0xb3;
    *(uint8_t*)0x7fff001fedda = 0x70;
    *(uint8_t*)0x7fff001fedd9 = 0xfa;
    *(uint64_t*)0x7fff001fedd8 = v10020;

    // 0x140ed1581: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t700;
    *(uint8_t*)0x7fff001fee16 = t701;
    *(uint8_t*)0x7fff001fee15 = t702;
    *(uint8_t*)0x7fff001fee14 = t703;
    *(uint8_t*)0x7fff001fee13 = t704;
    *(uint8_t*)0x7fff001fee12 = t705;
    *(uint8_t*)0x7fff001fee11 = t706;
    *(uint64_t*)0x7fff001fee10 = v9967;

    // 0x140ed15e6: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t707;
    *(uint8_t*)0x7fff001fede6 = t708;
    *(uint8_t*)0x7fff001fede5 = t709;
    *(uint8_t*)0x7fff001fede4 = t710;
    *(uint8_t*)0x7fff001fede3 = t711;
    *(uint8_t*)0x7fff001fede2 = t712;
    *(uint8_t*)0x7fff001fede1 = t713;
    *(uint64_t*)0x7fff001fede0 = v10160;

    // 0x140ed1646: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x1d;
    *(uint8_t*)0x7fff001fedee = 0xf9;
    *(uint8_t*)0x7fff001feded = 0x80;
    *(uint8_t*)0x7fff001fedec = 0xc7;
    *(uint8_t*)0x7fff001fedeb = 0x9c;
    *(uint8_t*)0x7fff001fedea = 0xca;
    *(uint8_t*)0x7fff001fede9 = 0xbf;
    *(uint64_t*)0x7fff001fede8 = v10273;

    // 0x140ed16a5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t714;
    *(uint8_t*)0x7fff001fee0e = t715;
    *(uint8_t*)0x7fff001fee0d = t716;
    *(uint8_t*)0x7fff001fee0c = t717;
    *(uint8_t*)0x7fff001fee0b = t718;
    *(uint8_t*)0x7fff001fee0a = t719;
    *(uint8_t*)0x7fff001fee09 = t720;
    *(uint64_t*)0x7fff001fee08 = v10393;

    // 0x140ed16de: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10456;

    // 0x140ed16e8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10475;

    // 0x140ed170b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10521;

    // 0x140ed178d: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed1794: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x704208fa;

    // 0x140ed17e6: cmp qword ptr [rbp - 0x10], r12
    *(bytes<0>*)<sym> = v10521;

    // 0x140ed17f2: cmp r12, r9
    *(bytes<0>*)<sym> = v10582;

    // 0x140ed17ff: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed1813: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x4b34ecf2;

    // 0x140ed182f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10973;

    // 0x140ed18cd: and r12d, 0x12a2513
    *(bytes<0>*)<sym> = t721;

    // 0x140ed18d4: cmp r10, r9
    *(bytes<0>*)<sym> = t722;

    // 0x140ed18d7: adc esi, 0
    *(bytes<0>*)<sym> = t723;

    // 0x140ed18dd: cmp r10, rdx
    *(bytes<0>*)<sym> = t724;

    // 0x140ed18e0: sbb esi, r12d
    *(bytes<0>*)<sym> = t725;

    // 0x140ed18fb: mov qword ptr [r9 + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11192;

    // 0x140ed191a: movups xmmword ptr [r9 + rax], xmm0
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint8_t*)0x7fff001fed87 = 0x5b;
    *(uint8_t*)0x7fff001fed86 = 0xdb;
    *(uint8_t*)0x7fff001fed85 = 0x55;
    *(uint8_t*)0x7fff001fed84 = 0x82;
    *(uint8_t*)0x7fff001fed83 = 0x64;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint128_t*)0x7fff001fed80 = 0xffffffffffffffff5bdb558264ec3d96;

    // 0x140ed191f: add esi, 0x8951289
    *(bytes<0>*)<sym> = t726;

    // 0x140ed1959: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t727;
    *(uint8_t*)0x7fff001fee46 = t728;
    *(uint8_t*)0x7fff001fee45 = t729;
    *(uint8_t*)0x7fff001fee44 = t730;
    *(uint8_t*)0x7fff001fee43 = t731;
    *(uint8_t*)0x7fff001fee42 = t732;
    *(uint8_t*)0x7fff001fee41 = t733;
    *(uint64_t*)0x7fff001fee40 = v11328;

    // 0x140ed195d: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11318;

    // 0x140ed1995: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t734;
    *(uint8_t*)0x7fff001fee76 = t735;
    *(uint8_t*)0x7fff001fee75 = t736;
    *(uint8_t*)0x7fff001fee74 = t737;
    *(uint8_t*)0x7fff001fee73 = t738;
    *(uint8_t*)0x7fff001fee72 = t739;
    *(uint8_t*)0x7fff001fee71 = t740;
    *(uint64_t*)0x7fff001fee70 = v11407;

    // 0x140ed19a1: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t741;
    *(uint8_t*)0x7fff001fee96 = t742;
    *(uint8_t*)0x7fff001fee95 = t743;
    *(uint8_t*)0x7fff001fee94 = t744;
    *(uint8_t*)0x7fff001fee93 = t745;
    *(uint8_t*)0x7fff001fee92 = t746;
    *(uint8_t*)0x7fff001fee91 = t747;
    *(uint64_t*)0x7fff001fee90 = v11426;

    // 0x140ed19d1: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed19de: cmp r9, rax
    *(bytes<0>*)<sym> = v11465;

    // 0x140ed1a30: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11592;

    // 0x140ed1a85: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v11691;

    // 0x140ed1aaa: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t748;
    *(uint8_t*)0x7fff001fef3e = t749;
    *(uint8_t*)0x7fff001fef3d = t750;
    *(uint8_t*)0x7fff001fef3c = t751;
    *(uint8_t*)0x7fff001fef3b = t752;
    *(uint8_t*)0x7fff001fef3a = t753;
    *(uint8_t*)0x7fff001fef39 = t754;
    *(uint64_t*)0x7fff001fef38 = v11720;

    // 0x140ed1b2f: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t755;
    *(uint8_t*)0x7fff001fef46 = t756;
    *(uint8_t*)0x7fff001fef45 = t757;
    *(uint8_t*)0x7fff001fef44 = t758;
    *(uint8_t*)0x7fff001fef43 = t759;
    *(uint8_t*)0x7fff001fef42 = t760;
    *(uint8_t*)0x7fff001fef41 = t761;
    *(uint64_t*)0x7fff001fef40 = v11840;

    // 0x140ed1b3e: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t762;
    *(uint8_t*)0x7fff001fef66 = t763;
    *(uint8_t*)0x7fff001fef65 = t764;
    *(uint8_t*)0x7fff001fef64 = t765;
    *(uint8_t*)0x7fff001fef63 = t766;
    *(uint8_t*)0x7fff001fef62 = t767;
    *(uint8_t*)0x7fff001fef61 = t768;
    *(uint64_t*)0x7fff001fef60 = v11859;

    // 0x140ed1bd4: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v11988;

    // 0x140ed1bfd: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v12090;

    // 0x140ed1c05: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12082;

    // 0x140ed1c55: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12220;

    // 0x140ed1ce6: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t769;
    *(uint8_t*)0x7fff001fefde = t770;
    *(uint8_t*)0x7fff001fefdd = t771;
    *(uint8_t*)0x7fff001fefdc = t772;
    *(uint8_t*)0x7fff001fefdb = t773;
    *(uint8_t*)0x7fff001fefda = t774;
    *(uint8_t*)0x7fff001fefd9 = t775;
    *(uint64_t*)0x7fff001fefd8 = v12387;

    // 0x1403d5294: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x1403d5299;

    // 0x1403d52a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x1403d52a5;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t776;
    *(uint8_t*)0x7fff001feff6 = t777;
    *(uint8_t*)0x7fff001feff5 = t778;
    *(uint8_t*)0x7fff001feff4 = t779;
    *(uint8_t*)0x7fff001feff3 = t780;
    *(uint8_t*)0x7fff001feff2 = t781;
    *(uint8_t*)0x7fff001feff1 = t782;
    *(uint64_t*)0x7fff001feff0 = v12648;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t783;
    *(uint8_t*)0x7fff001fefee = t784;
    *(uint8_t*)0x7fff001fefed = t785;
    *(uint8_t*)0x7fff001fefec = t786;
    *(uint8_t*)0x7fff001fefeb = t787;
    *(uint8_t*)0x7fff001fefea = t788;
    *(uint8_t*)0x7fff001fefe9 = t789;
    *(uint64_t*)0x7fff001fefe8 = v12656;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v12688;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t790;
    *(uint8_t*)0x7fff001fefde = t791;
    *(uint8_t*)0x7fff001fefdd = t792;
    *(uint8_t*)0x7fff001fefdc = t793;
    *(uint8_t*)0x7fff001fefdb = t794;
    *(uint8_t*)0x7fff001fefda = t795;
    *(uint8_t*)0x7fff001fefd9 = t796;
    *(uint64_t*)0x7fff001fefd8 = v12686;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd255e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
