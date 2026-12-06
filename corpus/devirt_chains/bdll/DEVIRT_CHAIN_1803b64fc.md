# Devirtualized pseudocode — chain bdll_1803b64fc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b64fc` |
| seed | `0x4677a967a02a652e` |
| insns_emulated | `1909` |
| expected_insns | `1848` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f54e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1658 |
| raw mem_writes | 2233 |
| stmts after lifting | 3891 |
| constant-only writes before fold | 2509 |
| constant-only writes after fold  | 2509 |
| byte-stores coalesced | 242 |
| stmts killed by DCE | 1773 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3259 - v3002)
    t2 = (v3252 + v3274)
    t3 = (v3301 + v3293)
    t4 = (v3315 - v3002)
    t5 = (v3317 - v3311)
    t6 = (v3311 + v3002)
    t7 = (v3416 + v3017)
    t8 = (v3431 - v3423)
    t9 = (v3542 - v3423)
   t10 = (v3557 + v3535)
   t11 = (v3433 + v3575)
   t12 = (v3565 - v3579)
   t13 = (v3604 + v3596)
   t14 = (v3433 + v3614)
   t15 = (v3616 - v3579)
   t16 = (v3579 + v3423)
   t17 = (v3624 - v3640)
   t18 = (v3632 + v3640)
   t19 = (v3709 - v3614)
   t20 = (v3711 + v3689)
   t21 = (v3727 + v3719)
   t22 = (v3696 - v3575)
   t23 = (v3743 + v3836)
   t24 = (v3891 + v3843)
   t25 = (v5960 ^ v5962)
   t26 = (v5971 - v5951)
   t27 = (v5973 + v5981)
   t28 = (v6002 + v5951)
   t29 = (v6072 - v6006)
   t30 = (v6074 + v5981)
   t31 = (v6092 ^ v5962)
   t32 = (v5964 - v5962)
   t33 = (v6167 - v6161)
   t34 = (v6055 ^ v5962)
   t35 = (v6198 + v6143)
   t36 = -(v6207)
   t37 = (v6353 - v6006)
   t38 = (v6355 - v6349)
   t39 = (v6363 + v6371)
   t40 = (v6090 - v6349)
   t41 = (v6418 - v6006)
   t42 = (v6420 + v6411)
   t43 = (v6428 - v6349)
   t44 = (v6460 + v6452)
   t45 = (v6349 + v6006)
   t46 = (v6494 + v6486)
   t47 = (v6161 + v6194)
   t48 = (v6543 - v6535)
   t49 = (v6533 + v6559)
   t50 = (v6575 - v6559)
   t51 = (v6593 - v6535)
   t52 = (v6411 + v3274)
   t53 = (v6662 + v6654)
   t54 = (v6868 - v6870)
   t55 = (v6872 - v6880)
   t56 = (v6143 + v6880)
   t57 = (v6880 + v6870)
   t58 = -(v6912)
   t59 = zext<?>(v7380)
   t60 = zext<?>(v7501)
   t61 = zext<?>(v7532)
   t62 = zext<?>(v7713)
   t63 = zext<?>(v7774)
   t64 = zext<?>(v7835)
   t65 = zext<?>(v7866)
   t66 = zext<?>(v7987)
   t67 = (v8582 + v8942)
   t68 = (v8584 + v8942)
   t69 = (v9753 ^ v9749)
   t70 = (v9755 * v9749)
   t71 = (v9766 >> 0x3c)
   t72 = (v9775 >> 0x20)
   t73 = (v9777 >> (zext<64>(extract<7:0>(v9768)) & 0x3f))
   t74 = (v9784 ^ v9762)
   t75 = (v9800 ^ v9798)
   t76 = (v9802 * v9798)
   t77 = (v9813 >> 0x3c)
   t78 = (v9822 >> 0x20)
   t79 = (v9824 >> (zext<64>(extract<7:0>(v9815)) & 0x3f))
   t80 = (v9791 * v9749)
   t81 = (v9831 ^ v9809)
   t82 = (v9842 * v9798)
   t83 = (v9838 ^ v9849)
   t84 = (v9862 ^ v9860)
   t85 = (v9864 * v9860)
   t86 = (v9875 >> 0x3c)
   t87 = (v9884 >> 0x20)
   t88 = (v9886 >> (zext<64>(extract<7:0>(v9877)) & 0x3f))
   t89 = (v9900 ^ v9853)
   t90 = (v9893 ^ v9871)
   t91 = (v9909 * v9860)
   t92 = (v9916 ^ v9849)
   t93 = (v9927 ^ v9920)
   t94 = (v9929 | v9902)
   t95 = (v9945 ^ v9943)
   t96 = (v9947 * v9943)
   t97 = (v9958 >> 0x3c)
   t98 = (v9967 >> 0x20)
   t99 = (v9969 >> (zext<64>(extract<7:0>(v9960)) & 0x3f))
  t100 = (v9976 ^ v9954)
  t101 = (v9983 * v9943)
  t102 = (v9990 ^ v9849)
  t103 = (v10001 ^ v9994)
  t104 = (v10003 | v9936)
  t105 = concat(0x0, ((v10062 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v10068)
  t107 = (v10091 ^ v10089)
  t108 = (v10093 * v10089)
  t109 = (v10104 >> 0x3c)
  t110 = (v10113 >> 0x20)
  t111 = (v10115 >> (zext<64>(extract<7:0>(v10106)) & 0x3f))
  t112 = (v10122 ^ v10100)
  t113 = (v10129 * v10089)
  t114 = (v10136 ^ v9849)
  t115 = (v10166 - v10158)
  t116 = (v10176 + v10168)
  t117 = (v10178 * v10076)
  t118 = (v10190 + v10158)
  t119 = concat(extract<63:8>(v10140), 0x1)
  t120 = (v10330 - v10242)
  t121 = (v10631 - v10340)
  t122 = (v10651 - v10359)
  t123 = (v10680 + v10672)
  t124 = (v10829 + v10638)
  t125 = (v10839 - v10831)
  t126 = (v11168 - v10340)
  t127 = (v11175 - v10359)
  t128 = (v11191 - v10862)
  t129 = (v11207 + v11199)
  t130 = (v10831 + v8450)
  t131 = (v11217 + v10862)
  t132 = (v11233 + v11225)
  t133 = (v11312 - v11298)
  t134 = (v11376 + v11298)
  t135 = (v11660 | v10069)
  t136 = (v11687 * v11689)
  t137 = (v11744 - v11691)
  t138 = (v11786 - v11691)
  t139 = (v11788 - v11782)
  t140 = (v11691 + v11772)
  t141 = (v11804 + v11782)
  t142 = (v11812 + v11831)
  t143 = (v11894 * v11886)
  t144 = (v11900 - v11896)
  t145 = (v11886 - v11896)
  t146 = (v11908 + v11932)
  t147 = (v11924 - v11932)
  t148 = (v11952 + v11936)
  t149 = (v11680 | v11780)
  t150 = (v11982 * v8980)
  t151 = (v11995 - v11991)
  t152 = (v11991 + v11772)
  t153 = (v12005 + v12013)
  t154 = (v12036 - v12038)
  t155 = (v12048 + v12038)
  t156 = (v12378 + v10140)
  t157 = (v12380 * v10069)
  t158 = (v12406 + v12388)
  t159 = (v12443 * v11662)
  t160 = -(v12451)
  t161 = (v12463 + v12455)
  t162 = (v12455 - v12473)
  t163 = (v12477 + v12483)
  t164 = (v12511 + v12503)
  t165 = (v12525 + v12451)
  t166 = (v12533 + v12473)
  t167 = (v12549 + v12521)
  t168 = (v12565 + v12557)
  t169 = (v12567 + v11256)
  t170 = extract<63:56>(v2059)
  t171 = extract<55:48>(v2059)
  t172 = extract<47:40>(v2059)
  t173 = extract<39:32>(v2059)
  t174 = extract<31:24>(v2059)
  t175 = extract<23:16>(v2059)
  t176 = extract<15:8>(v2059)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2049)
  t199 = extract<55:48>(v2049)
  t200 = extract<47:40>(v2049)
  t201 = extract<39:32>(v2049)
  t202 = extract<31:24>(v2049)
  t203 = extract<23:16>(v2049)
  t204 = extract<15:8>(v2049)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2247)
  t227 = extract<55:48>(v2247)
  t228 = extract<47:40>(v2247)
  t229 = extract<39:32>(v2247)
  t230 = extract<31:24>(v2247)
  t231 = extract<23:16>(v2247)
  t232 = extract<15:8>(v2247)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = extract<63:56>(v2950)
  t255 = extract<55:48>(v2950)
  t256 = extract<47:40>(v2950)
  t257 = extract<39:32>(v2950)
  t258 = extract<31:24>(v2950)
  t259 = extract<23:16>(v2950)
  t260 = extract<15:8>(v2950)
  t261 = extract<63:56>(v2976)
  t262 = extract<55:48>(v2976)
  t263 = extract<47:40>(v2976)
  t264 = extract<39:32>(v2976)
  t265 = extract<31:24>(v2976)
  t266 = extract<23:16>(v2976)
  t267 = extract<15:8>(v2976)
  t268 = extract<63:56>(v2989)
  t269 = extract<55:48>(v2989)
  t270 = extract<47:40>(v2989)
  t271 = extract<39:32>(v2989)
  t272 = extract<31:24>(v2989)
  t273 = extract<23:16>(v2989)
  t274 = extract<15:8>(v2989)
  t275 = extract<63:56>(v3004)
  t276 = extract<55:48>(v3004)
  t277 = extract<47:40>(v3004)
  t278 = extract<39:32>(v3004)
  t279 = extract<31:24>(v3004)
  t280 = extract<23:16>(v3004)
  t281 = extract<15:8>(v3004)
  t282 = extract<63:56>(v3021)
  t283 = extract<55:48>(v3021)
  t284 = extract<47:40>(v3021)
  t285 = extract<39:32>(v3021)
  t286 = extract<31:24>(v3021)
  t287 = extract<23:16>(v3021)
  t288 = extract<15:8>(v3021)
  t289 = extract<63:56>(v3002)
  t290 = extract<55:48>(v3002)
  t291 = extract<47:40>(v3002)
  t292 = extract<39:32>(v3002)
  t293 = extract<31:24>(v3002)
  t294 = extract<23:16>(v3002)
  t295 = extract<15:8>(v3002)
  t296 = extract<63:56>(v3274)
  t297 = extract<55:48>(v3274)
  t298 = extract<47:40>(v3274)
  t299 = extract<39:32>(v3274)
  t300 = extract<31:24>(v3274)
  t301 = extract<23:16>(v3274)
  t302 = extract<15:8>(v3274)
  t303 = extract<63:56>(v3017)
  t304 = extract<55:48>(v3017)
  t305 = extract<47:40>(v3017)
  t306 = extract<39:32>(v3017)
  t307 = extract<31:24>(v3017)
  t308 = extract<23:16>(v3017)
  t309 = extract<15:8>(v3017)
  t310 = extract<63:56>(v6094)
  t311 = extract<55:48>(v6094)
  t312 = extract<47:40>(v6094)
  t313 = extract<39:32>(v6094)
  t314 = extract<31:24>(v6094)
  t315 = extract<23:16>(v6094)
  t316 = extract<15:8>(v6094)
  t317 = extract<63:56>(v6116)
  t318 = extract<55:48>(v6116)
  t319 = extract<47:40>(v6116)
  t320 = extract<39:32>(v6116)
  t321 = extract<31:24>(v6116)
  t322 = extract<23:16>(v6116)
  t323 = extract<15:8>(v6116)
  t324 = extract<63:56>(v6175)
  t325 = extract<55:48>(v6175)
  t326 = extract<47:40>(v6175)
  t327 = extract<39:32>(v6175)
  t328 = extract<31:24>(v6175)
  t329 = extract<23:16>(v6175)
  t330 = extract<15:8>(v6175)
  t331 = extract<63:56>(v6207)
  t332 = extract<55:48>(v6207)
  t333 = extract<47:40>(v6207)
  t334 = extract<39:32>(v6207)
  t335 = extract<31:24>(v6207)
  t336 = extract<23:16>(v6207)
  t337 = extract<15:8>(v6207)
  t338 = extract<63:56>(v6236)
  t339 = extract<55:48>(v6236)
  t340 = extract<47:40>(v6236)
  t341 = extract<39:32>(v6236)
  t342 = extract<31:24>(v6236)
  t343 = extract<23:16>(v6236)
  t344 = extract<15:8>(v6236)
  t345 = extract<63:56>(v6510)
  t346 = extract<55:48>(v6510)
  t347 = extract<47:40>(v6510)
  t348 = extract<39:32>(v6510)
  t349 = extract<31:24>(v6510)
  t350 = extract<23:16>(v6510)
  t351 = extract<15:8>(v6510)
  t352 = extract<63:56>(v6635)
  t353 = extract<55:48>(v6635)
  t354 = extract<47:40>(v6635)
  t355 = extract<39:32>(v6635)
  t356 = extract<31:24>(v6635)
  t357 = extract<23:16>(v6635)
  t358 = extract<15:8>(v6635)
  t359 = extract<63:56>(v6676)
  t360 = extract<55:48>(v6676)
  t361 = extract<47:40>(v6676)
  t362 = extract<39:32>(v6676)
  t363 = extract<31:24>(v6676)
  t364 = extract<23:16>(v6676)
  t365 = extract<15:8>(v6676)
  t366 = extract<63:56>(v6940)
  t367 = extract<55:48>(v6940)
  t368 = extract<47:40>(v6940)
  t369 = extract<39:32>(v6940)
  t370 = extract<31:24>(v6940)
  t371 = extract<23:16>(v6940)
  t372 = extract<15:8>(v6940)
  t373 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v7040, v7041, v7042, v7043, v7044, v7045, v7046, v7047)
  t374 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t375 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v6949, v6950, v6951, v6952, v6953, v6954, v6955, v6956)
  t376 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t377 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v6685, v6686, v6687, v6688, v6689, v6690, v6691, v6692)
  t378 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6644, v6645, v6646, v6647, v6648, v6649, v6650, v6651)
  t379 = concat(v6521, v6522, v6523, v6524, v6525, v6526, v6527, v6528, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t380 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t381 = extract<63:56>(v7290)
  t382 = extract<55:48>(v7290)
  t383 = extract<47:40>(v7290)
  t384 = extract<39:32>(v7290)
  t385 = extract<31:24>(v7290)
  t386 = extract<23:16>(v7290)
  t387 = extract<15:8>(v7290)
  t388 = extract<63:56>(v8463)
  t389 = extract<55:48>(v8463)
  t390 = extract<47:40>(v8463)
  t391 = extract<39:32>(v8463)
  t392 = extract<31:24>(v8463)
  t393 = extract<23:16>(v8463)
  t394 = extract<15:8>(v8463)
  t395 = extract<63:56>(v8489)
  t396 = extract<55:48>(v8489)
  t397 = extract<47:40>(v8489)
  t398 = extract<39:32>(v8489)
  t399 = extract<31:24>(v8489)
  t400 = extract<23:16>(v8489)
  t401 = extract<15:8>(v8489)
  t402 = extract<63:56>(v8515)
  t403 = extract<55:48>(v8515)
  t404 = extract<47:40>(v8515)
  t405 = extract<39:32>(v8515)
  t406 = extract<31:24>(v8515)
  t407 = extract<23:16>(v8515)
  t408 = extract<15:8>(v8515)
  t409 = extract<63:56>(v8961)
  t410 = extract<55:48>(v8961)
  t411 = extract<47:40>(v8961)
  t412 = extract<39:32>(v8961)
  t413 = extract<31:24>(v8961)
  t414 = extract<23:16>(v8961)
  t415 = extract<15:8>(v8961)
  t416 = extract<63:56>(v8980)
  t417 = extract<55:48>(v8980)
  t418 = extract<47:40>(v8980)
  t419 = extract<39:32>(v8980)
  t420 = extract<31:24>(v8980)
  t421 = extract<23:16>(v8980)
  t422 = extract<15:8>(v8980)
  t423 = (extract<31:0>(v10066) & 0x1)
  t424 = extract<63:56>(v10069)
  t425 = extract<55:48>(v10069)
  t426 = extract<47:40>(v10069)
  t427 = extract<39:32>(v10069)
  t428 = extract<31:24>(v10068)
  t429 = extract<23:16>(v10068)
  t430 = extract<15:8>(v10068)
  t431 = extract<63:56>(v10140)
  t432 = extract<55:48>(v10140)
  t433 = extract<47:40>(v10140)
  t434 = extract<39:32>(v10140)
  t435 = extract<31:24>(v10140)
  t436 = extract<23:16>(v10140)
  t437 = extract<15:8>(v10140)
  t438 = extract<63:56>(v10340)
  t439 = extract<55:48>(v10340)
  t440 = extract<47:40>(v10340)
  t441 = extract<39:32>(v10340)
  t442 = extract<31:24>(v10340)
  t443 = extract<23:16>(v10340)
  t444 = extract<15:8>(v10340)
  t445 = extract<63:56>(v10359)
  t446 = extract<55:48>(v10359)
  t447 = extract<47:40>(v10359)
  t448 = extract<39:32>(v10359)
  t449 = extract<31:24>(v10359)
  t450 = extract<23:16>(v10359)
  t451 = extract<15:8>(v10359)
  t452 = extract<63:56>(v11256)
  t453 = extract<55:48>(v11256)
  t454 = extract<47:40>(v11256)
  t455 = extract<39:32>(v11256)
  t456 = extract<31:24>(v11256)
  t457 = extract<23:16>(v11256)
  t458 = extract<15:8>(v11256)
  t459 = extract<63:56>(v11380)
  t460 = extract<55:48>(v11380)
  t461 = extract<47:40>(v11380)
  t462 = extract<39:32>(v11380)
  t463 = extract<31:24>(v11380)
  t464 = extract<23:16>(v11380)
  t465 = extract<15:8>(v11380)
  t466 = extract<63:56>(v11662)
  t467 = extract<55:48>(v11662)
  t468 = extract<47:40>(v11662)
  t469 = extract<39:32>(v11662)
  t470 = extract<31:24>(v11662)
  t471 = extract<23:16>(v11662)
  t472 = extract<15:8>(v11662)
  t473 = extract<63:56>(v11264)
  t474 = extract<55:48>(v11264)
  t475 = extract<47:40>(v11264)
  t476 = extract<39:32>(v11264)
  t477 = extract<31:24>(v11264)
  t478 = extract<23:16>(v11264)
  t479 = extract<15:8>(v11264)
  t480 = extract<63:56>(v11722)
  t481 = extract<55:48>(v11722)
  t482 = extract<47:40>(v11722)
  t483 = extract<39:32>(v11722)
  t484 = extract<31:24>(v11722)
  t485 = extract<23:16>(v11722)
  t486 = extract<15:8>(v11722)
  t487 = extract<63:56>(v11835)
  t488 = extract<55:48>(v11835)
  t489 = extract<47:40>(v11835)
  t490 = extract<39:32>(v11835)
  t491 = extract<31:24>(v11835)
  t492 = extract<23:16>(v11835)
  t493 = extract<15:8>(v11835)
  t494 = extract<63:56>(v11956)
  t495 = extract<55:48>(v11956)
  t496 = extract<47:40>(v11956)
  t497 = extract<39:32>(v11956)
  t498 = extract<31:24>(v11956)
  t499 = extract<23:16>(v11956)
  t500 = extract<15:8>(v11956)
  t501 = extract<63:56>(v12017)
  t502 = extract<55:48>(v12017)
  t503 = extract<47:40>(v12017)
  t504 = extract<39:32>(v12017)
  t505 = extract<31:24>(v12017)
  t506 = extract<23:16>(v12017)
  t507 = extract<15:8>(v12017)
  t508 = extract<63:56>(v12052)
  t509 = extract<55:48>(v12052)
  t510 = extract<47:40>(v12052)
  t511 = extract<39:32>(v12052)
  t512 = extract<31:24>(v12052)
  t513 = extract<23:16>(v12052)
  t514 = extract<15:8>(v12052)
  t515 = extract<63:56>(v12414)
  t516 = extract<55:48>(v12414)
  t517 = extract<47:40>(v12414)
  t518 = extract<39:32>(v12414)
  t519 = extract<31:24>(v12414)
  t520 = extract<23:16>(v12414)
  t521 = extract<15:8>(v12414)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c1ee9a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a80dd2: mov rbp, rsp
    rbp = v2770;

    // 0x180a80ddc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a80de7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180a80def: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180a80e0e: mov rdx, rcx
    rdx = v2820;

    // 0x180a80e69: add rsi, rdi
    rsi = v2915;

    // 0x180a80e86: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a80e8f: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180a80e9b: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180a80ea4: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180a80eb3: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x180a80ebb: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180a80ec7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180a80ed7: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180a80ee3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180a80f0a: mov rdi, rcx
    rdi = v2820;

    // 0x180a80f24: add rsi, r8
    rsi = v3093;

    // 0x180a80f49: mov rdi, rcx
    rdi = v2820;

    // 0x180a80f63: add rsi, r8
    rsi = v3157;

    // 0x180a80f9c: add rsi, rdi
    rsi = v3219;

    // 0x180a80fc1: mov rdx, r10
    rdx = v2805;

    // 0x180a80fc4: mov r14, r10
    r14 = v2805;

    // 0x180a80fce: sub rdx, rbx
    rdx = t1;

    // 0x180a80fd8: add rcx, rdx
    rcx = t2;

    // 0x180a80fe5: add rdx, rcx
    rdx = t3;

    // 0x180a80fe8: imul rdx, r13
    rdx = v3303;

    // 0x180a80ff3: sub rcx, rbx
    rcx = t4;

    // 0x180a80ff6: sub rcx, rdx
    rcx = t5;

    // 0x180a80ff9: add rdx, rbx
    rdx = t6;

    // 0x180a81030: mov rdi, rsi
    rdi = v3345;

    // 0x180a81036: lea r8, [rsi + rcx]
    r8 = v3377;

    // 0x180a8103a: mov rbx, rsi
    rbx = v3345;

    // 0x180a81054: add rsi, rax
    rsi = t7;

    // 0x180a81061: sub rdx, rsi
    rdx = t8;

    // 0x180a81064: mov r10, rbx
    r10 = v3394;

    // 0x180a8107b: mov rdi, r9
    rdi = v3019;

    // 0x180a81082: mov r8, rbx
    r8 = v3394;

    // 0x180a810a2: mov rdi, r14
    rdi = v3261;

    // 0x180a810a5: mov r9, r14
    r9 = v3261;

    // 0x180a810af: sub rdi, rsi
    rdi = t9;

    // 0x180a810b2: add rdi, rcx
    rdi = t10;

    // 0x180a810c0: lea r8, [rdx + rcx]
    r8 = t11;

    // 0x180a810c4: imul r8, r10
    r8 = v3577;

    // 0x180a810c8: mov rbx, r10
    rbx = v3573;

    // 0x180a810cf: sub rdi, r8
    rdi = t12;

    // 0x180a810dc: add r10, rdi
    r10 = t13;

    // 0x180a810e6: add rdx, rdi
    rdx = t14;

    // 0x180a810e9: sub rdx, r8
    rdx = t15;

    // 0x180a810ec: add r8, rsi
    r8 = t16;

    // 0x180a810ef: imul r10, r13
    r10 = v3606;

    // 0x180a810f3: sub rdx, r10
    rdx = t17;

    // 0x180a810f6: add r8, r10
    r8 = t18;

    // 0x180a81101: add r8, rdx
    r8 = v3652;

    // 0x180a8111f: mov r10, rax
    r10 = v3017;

    // 0x180a81129: mov rsi, rax
    rsi = v3017;

    // 0x180a8112c: sub rsi, rdi
    rsi = t19;

    // 0x180a8112f: add rsi, rdx
    rsi = t20;

    // 0x180a8113c: add rdx, rsi
    rdx = t21;

    // 0x180a81147: sub r10, rcx
    r10 = t22;

    // 0x180a8114a: mov rax, rcx
    rax = v3575;

    // 0x180a8114d: sub rax, r14
    rax = v3751;

    // 0x180a81150: mov rdx, rbx
    rdx = v3583;

    // 0x180a81153: imul rdx, rax
    rdx = v3753;

    // 0x180a8116b: sub rcx, r14
    rcx = v3787;

    // 0x180a8116e: mov r9, r14
    r9 = v3685;

    // 0x180a81195: add r10, rcx
    r10 = t23;

    // 0x180a811a2: mov r14, r8
    r14 = v3741;

    // 0x180a811a5: xor r14, rbx
    r14 = v3851;

    // 0x180a811ac: mov rcx, r14
    rcx = v3862;

    // 0x180a811b3: mov r11, r14
    r11 = v3862;

    // 0x180a811c7: add rdi, r10
    rdi = t24;

    // 0x180a811db: mov r14, r8
    r14 = v3741;

    // 0x180a811de: xor r14, rbx
    r14 = v3912;

    // 0x180a811e5: mov rcx, r14
    rcx = v3923;

    // 0x180a811ec: mov r10, r14
    r10 = v3923;

    // 0x180a8120a: mov r14, r8
    r14 = v3741;

    // 0x180a81214: xor r14, rbx
    r14 = v3970;

    // 0x180a8121b: mov rcx, r14
    rcx = v3992;

    // 0x180a81222: mov r15, r14
    r15 = v3992;

    // 0x180a81254: imul rsi, r13
    rsi = v3826;

    // 0x180a81258: lea r10, [rdx + r9]
    r10 = v3763;

    // 0x180a81271: mov r15, r8
    r15 = v3741;

    // 0x180a81274: xor r15, r14
    r15 = v4098;

    // 0x180a8127b: mov rcx, r15
    rcx = v4109;

    // 0x180a81289: mov r12, r15
    r12 = v4109;

    // 0x180a812bf: add rax, rdi
    rax = v4207;

    // 0x180a812d8: mov rdi, r11
    rdi = v4231;

    // 0x180a812db: xor rdi, rax
    rdi = v4233;

    // 0x180a812e2: mov rcx, rdi
    rcx = v4244;

    // 0x180a812e9: mov rsi, rdi
    rsi = v4244;

    // 0x180a812f0: shr rsi, cl
    rsi = v4259;

    // 0x180a812fd: mov rbx, r11
    rbx = v4231;

    // 0x180a81300: xor rbx, r10
    rbx = v4273;

    // 0x180a81307: mov rcx, rbx
    rcx = v4284;

    // 0x180a8130e: mov rdx, rbx
    rdx = v4284;

    // 0x180a81340: mov rdi, r11
    rdi = v4231;

    // 0x180a81343: xor rdi, rsi
    rdi = v4352;

    // 0x180a8134a: mov rcx, rdi
    rcx = v4363;

    // 0x180a81351: mov r10, rdi
    r10 = v4363;

    // 0x180a8137c: mov r10, r11
    r10 = v4231;

    // 0x180a8137f: xor r10, rsi
    r10 = v4419;

    // 0x180a81386: mov rcx, r10
    rcx = v4430;

    // 0x180a8138d: mov rbx, r10
    rbx = v4430;

    // 0x180a813c1: mov r10, r11
    r10 = v4231;

    // 0x180a813c4: xor r10, rdi
    r10 = v4502;

    // 0x180a813cb: mov rcx, r10
    rcx = v4513;

    // 0x180a813d2: mov rbx, r10
    rbx = v4513;

    // 0x180a8140f: sub r15, rax
    r15 = v4596;

    // 0x180a81412: imul r15, qword ptr [rbp - 0x60]
    r15 = v4598;

    // 0x180a81417: add r15, rax
    r15 = v4606;

    // 0x180a81424: mov r9, qword ptr [rbp - 0x18]
    r9 = v3034;

    // 0x180a81428: mov rdx, r9
    rdx = v4620;

    // 0x180a8142b: xor rdx, rdi
    rdx = v4618;

    // 0x180a81432: mov rcx, rdx
    rcx = v4631;

    // 0x180a81439: mov rax, rdx
    rax = v4631;

    // 0x180a81450: mov r14, r9
    r14 = v4620;

    // 0x180a81453: xor r14, rbx
    r14 = v4667;

    // 0x180a8145a: mov rcx, r14
    rcx = v4678;

    // 0x180a81461: mov rdx, r14
    rdx = v4678;

    // 0x180a81483: mov rbx, r9
    rbx = v4620;

    // 0x180a81486: xor rbx, rdi
    rbx = v4729;

    // 0x180a8148d: mov rcx, rbx
    rcx = v4740;

    // 0x180a81494: mov r14, rbx
    r14 = v4740;

    // 0x180a814cd: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x180a814e5: imul r8, rax
    r8 = v4849;

    // 0x180a814f9: mov r14, r9
    r14 = v4620;

    // 0x180a814fc: xor r14, rdi
    r14 = v4870;

    // 0x180a81503: mov rcx, r14
    rcx = v4881;

    // 0x180a8150a: mov r12, r14
    r12 = v4881;

    // 0x180a81541: xor r9, rdi
    r9 = v4955;

    // 0x180a81548: mov rcx, r9
    rcx = v4964;

    // 0x180a8154f: mov r12, r9
    r12 = v4964;

    // 0x180a81573: mov r9, r12
    r9 = v5022;

    // 0x180a81586: mov rdx, r11
    rdx = v4231;

    // 0x180a81589: mov r12, r11
    r12 = v4231;

    // 0x180a8158c: xor r12, r14
    r12 = v5058;

    // 0x180a81593: mov rcx, r12
    rcx = v5071;

    // 0x180a8159a: mov rbx, r12
    rbx = v5071;

    // 0x180a815c2: mov r12, r11
    r12 = v4231;

    // 0x180a815c5: xor r12, r9
    r12 = v5121;

    // 0x180a815cc: mov rcx, r12
    rcx = v5132;

    // 0x180a815d3: mov r14, r12
    r14 = v5132;

    // 0x180a815fe: mov r12, r11
    r12 = v4231;

    // 0x180a81601: xor r12, rbx
    r12 = v5188;

    // 0x180a81608: mov rcx, r12
    rcx = v5199;

    // 0x180a8160f: mov r13, r12
    r13 = v5199;

    // 0x180a81634: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x180a8163a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2865;

    // 0x180a81641: lea r12, [r8 + rsi]
    r12 = v4857;

    // 0x180a81673: mov rax, r11
    rax = v4231;

    // 0x180a8167d: xor rax, r9
    rax = v5318;

    // 0x180a81684: mov rcx, rax
    rcx = v5340;

    // 0x180a8168b: mov r11, rax
    r11 = v5340;

    // 0x180a816cd: xor rdx, rax
    rdx = v5428;

    // 0x180a816d4: mov rcx, rdx
    rcx = v5437;

    // 0x180a816db: mov r9, rdx
    r9 = v5437;

    // 0x180a816f6: mov rax, r9
    rax = v5477;

    // 0x180a816ff: sub rax, rsi
    rax = v5505;

    // 0x180a81702: sub rax, r13
    rax = v5513;

    // 0x180a81712: mov r9, qword ptr [rbp - 0x58]
    r9 = v4181;

    // 0x180a81723: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3741;

    // 0x180a8172a: xor r11, rax
    r11 = v5548;

    // 0x180a81731: mov rcx, r11
    rcx = v5559;

    // 0x180a81738: mov rbx, r11
    rbx = v5559;

    // 0x180a81753: sub rbx, rsi
    rbx = v5614;

    // 0x180a81756: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5410;

    // 0x180a81761: sub rbx, r13
    rbx = v5622;

    // 0x180a81764: sub rbx, r14
    rbx = v5636;

    // 0x180a8177b: add r12, r13
    r12 = v5662;

    // 0x180a8177e: add r12, r14
    r12 = v5670;

    // 0x180a81792: mov r11, r9
    r11 = v5541;

    // 0x180a81799: add rcx, rax
    rcx = v5688;

    // 0x180a8179c: mov rdi, rcx
    rdi = v5713;

    // 0x180a817aa: mov r13, qword ptr [rbp - 8]
    r13 = v2807;

    // 0x180a817b3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2950;

    // 0x180a817b7: mov rax, rbx
    rax = v5747;

    // 0x180a817ba: mov r8, qword ptr [rbp - 0x40]
    r8 = v3175;

    // 0x180a817be: sub rax, r8
    rax = v5749;

    // 0x180a817c1: or rdx, qword ptr [rbp - 0xa8]
    rdx = v5292;

    // 0x180a817c8: mov r9, rdx
    r9 = v5761;

    // 0x180a817e5: or rsi, r9
    rsi = v5768;

    // 0x180a817e8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3004;

    // 0x180a817ec: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3685;

    // 0x180a817f3: sub rcx, r14
    rcx = v5822;

    // 0x180a817fe: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3019;

    // 0x180a81802: sub rcx, qword ptr [rbp - 0xd0]
    rcx = v5849;

    // 0x180a81811: or rsi, r11
    rsi = v5700;

    // 0x180a8181c: add rax, r8
    rax = v5751;

    // 0x180a8181f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x180a81837: mov rcx, r13
    rcx = v5741;

    // 0x180a81857: mov rdx, rcx
    rdx = v5930;

    // 0x180a8185a: mov r10, r13
    r10 = v5941;

    // 0x180a8185d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3021;

    // 0x180a81861: xor r10, rcx
    r10 = t25;

    // 0x180a81864: mov r9, r10
    r9 = v5964;

    // 0x180a81867: sub r9, rax
    r9 = t26;

    // 0x180a81874: add r9, r12
    r9 = t27;

    // 0x180a81877: mov r11, qword ptr [rbp - 0x60]
    r11 = v3573;

    // 0x180a8187b: mov r15, qword ptr [rbp - 0x38]
    r15 = v4574;

    // 0x180a8187f: or r15, r11
    r15 = v5991;

    // 0x180a81882: imul r9, r15
    r9 = v5983;

    // 0x180a81886: add r9, rax
    r9 = t28;

    // 0x180a818c1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4829;

    // 0x180a818c5: or rsi, qword ptr [rbp - 0xb0]
    rsi = v6063;

    // 0x180a818cc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2976;

    // 0x180a818d0: sub rdx, r9
    rdx = t29;

    // 0x180a818d3: add rdx, r12
    rdx = t30;

    // 0x180a818d6: mov r12, rdx
    r12 = v6082;

    // 0x180a818d9: mov rdx, rax
    rdx = v6025;

    // 0x180a818dc: xor rdx, rcx
    rdx = t31;

    // 0x180a818e3: mov rax, rbx
    rax = v5747;

    // 0x180a818e6: mov r8, r14
    r8 = v5824;

    // 0x180a818e9: sub rax, r14
    rax = v6112;

    // 0x180a818f0: sub r10, rcx
    r10 = t32;

    // 0x180a818f3: imul r10, r15
    r10 = v6135;

    // 0x180a818f7: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4231;

    // 0x180a818fe: sub r13, rbx
    r13 = v5941;

    // 0x180a81901: imul r13, r15
    r13 = v6149;

    // 0x180a81905: imul r15, rax
    r15 = v6116;

    // 0x180a81909: mov r14, qword ptr [rbp - 0x90]
    r14 = v2989;

    // 0x180a81910: sub r14, r8
    r14 = v6165;

    // 0x180a81913: sub r14, r15
    r14 = t33;

    // 0x180a8191d: imul r14, rsi
    r14 = v6175;

    // 0x180a81921: mov rax, rcx
    rax = v5962;

    // 0x180a81924: xor rdi, rcx
    rdi = t34;

    // 0x180a81927: add rax, r10
    rax = t35;

    // 0x180a8192e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3237;

    // 0x180a81935: sub rcx, rax
    rcx = t36;

    // 0x180a81938: imul rcx, rsi
    rcx = v6228;

    // 0x180a81943: add r13, rbx
    r13 = v6157;

    // 0x180a8194a: mov rax, qword ptr [rbp - 0x18]
    rax = v3034;

    // 0x180a81951: imul rax, rsi
    rax = v6272;

    // 0x180a81959: mov rcx, rsi
    rcx = v6065;

    // 0x180a8196c: imul rax, r11
    rax = v6299;

    // 0x180a81981: imul rsi, rcx
    rsi = v6324;

    // 0x180a81989: mov r11, rcx
    r11 = v6295;

    // 0x180a8198c: imul r11, r12
    r11 = v6090;

    // 0x180a81990: mov r8, rdx
    r8 = v6094;

    // 0x180a81993: sub r8, r9
    r8 = t37;

    // 0x180a81996: sub r8, r11
    r8 = t38;

    // 0x180a819a3: add r8, rcx
    r8 = t39;

    // 0x180a819a6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5292;

    // 0x180a819b1: sub r12, r11
    r12 = t40;

    // 0x180a819b4: sub r12, r8
    r12 = v6387;

    // 0x180a819b7: mov r13, qword ptr [rbp - 0x98]
    r13 = v5410;

    // 0x180a819d0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3261;

    // 0x180a819d7: sub rdx, r9
    rdx = t41;

    // 0x180a819da: add rdx, rbx
    rdx = t42;

    // 0x180a819dd: sub rdx, r11
    rdx = t43;

    // 0x180a819e0: sub rdx, r8
    rdx = v6436;

    // 0x180a819e3: sub rdx, r12
    rdx = v6444;

    // 0x180a819f0: add rax, rdx
    rax = t44;

    // 0x180a819f3: add r11, r9
    r11 = t45;

    // 0x180a819f6: add r11, r8
    r11 = v6470;

    // 0x180a819f9: add r11, r12
    r11 = v6478;

    // 0x180a81a06: add rdx, r11
    rdx = t46;

    // 0x180a81a09: mov r9, qword ptr [rbp - 0x58]
    r9 = v5541;

    // 0x180a81a11: add rdx, rax
    rdx = v6496;

    // 0x180a81a14: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180a81a20: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3685;

    // 0x180a81a27: lea rax, [r15 + r8]
    rax = v6161;

    // 0x180a81a2b: add r15, r14
    r15 = t47;

    // 0x180a81a2e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6116;

    // 0x180a81a32: sub rcx, r15
    rcx = t48;

    // 0x180a81a39: mov r11, rsi
    r11 = v6381;

    // 0x180a81a3c: add r14, rcx
    r14 = v6194;

    // 0x180a81a3f: add rax, r14
    rax = t49;

    // 0x180a81a42: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6175;

    // 0x180a81a49: sub rsi, r14
    rsi = t50;

    // 0x180a81a4c: sub rdi, r8
    rdi = v6200;

    // 0x180a81a4f: mov rdx, rdi
    rdx = v6585;

    // 0x180a81a52: sub rdx, r15
    rdx = t51;

    // 0x180a81a55: sub rdx, rcx
    rdx = v6595;

    // 0x180a81a5c: add rax, rsi
    rax = v6567;

    // 0x180a81a5f: sub rdx, rsi
    rdx = v6603;

    // 0x180a81a66: add rdx, rax
    rdx = v6615;

    // 0x180a81a71: add rbx, qword ptr [rbp - 0x118]
    rbx = t52;

    // 0x180a81a82: add rax, rbx
    rax = t53;

    // 0x180a81a89: add rax, qword ptr [rbp - 0x110]
    rax = v3002;

    // 0x180a81a98: mov rax, qword ptr [rbp - 0x78]
    rax = v5834;

    // 0x180a81a9c: add r8, rax
    r8 = v6695;

    // 0x180a81a9f: sub rdi, rax
    rdi = v6585;

    // 0x180a81aa6: add rdi, r8
    rdi = v6697;

    // 0x180a81ab1: mov rax, qword ptr [rbp - 0x108]
    rax = v3017;

    // 0x180a81ab8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3111;

    // 0x180a81abf: sub rax, rcx
    rax = v6736;

    // 0x180a81ac7: add rax, rcx
    rax = v6738;

    // 0x180a81ad2: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2792;

    // 0x180a81ad9: mov rcx, r8
    rcx = v6771;

    // 0x180a81adc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4231;

    // 0x180a81ae3: sub rcx, rdx
    rcx = v6773;

    // 0x180a81afe: add rax, rdx
    rax = v6775;

    // 0x180a81b01: mov rcx, rdx
    rcx = v6775;

    // 0x180a81b04: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3345;

    // 0x180a81b0b: sub rcx, rdx
    rcx = v6815;

    // 0x180a81b0e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5859;

    // 0x180a81b12: add rdx, rsi
    rdx = v6827;

    // 0x180a81b15: sub rcx, rsi
    rcx = v6819;

    // 0x180a81b1c: add rcx, rdx
    rcx = v6829;

    // 0x180a81b27: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6094;

    // 0x180a81b2b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6207;

    // 0x180a81b2f: sub rsi, rdx
    rsi = t54;

    // 0x180a81b32: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6236;

    // 0x180a81b39: sub rsi, rcx
    rsi = t55;

    // 0x180a81b3c: add r10, rcx
    r10 = t56;

    // 0x180a81b3f: add rcx, rdx
    rcx = t57;

    // 0x180a81b42: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5761;

    // 0x180a81b4a: add r10, rsi
    r10 = v6890;

    // 0x180a81b4d: add rcx, rsi
    rcx = v6898;

    // 0x180a81b50: neg r10
    r10 = t58;

    // 0x180a81b57: add rcx, r10
    rcx = v6920;

    // 0x180a81b62: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6025;

    // 0x180a81b66: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6251;

    // 0x180a81b6d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6280;

    // 0x180a81b78: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3741;

    // 0x180a81b88: sub rdx, rsi
    rdx = v6995;

    // 0x180a81b8b: add rcx, rsi
    rcx = v6981;

    // 0x180a81b92: add rcx, rdx
    rcx = v7027;

    // 0x180a81be1: mov rdx, r8
    rdx = v6771;

    // 0x180a81be4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2963;

    // 0x180a81bfb: add rcx, rax
    rcx = v7119;

    // 0x180a81c10: mov rax, qword ptr [rbp - 0x60]
    rax = v3573;

    // 0x180a81c14: imul rax, rcx
    rax = v7146;

    // 0x180a81c18: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6307;

    // 0x180a81c1c: mov r10, qword ptr [rbp - 0x30]
    r10 = v6332;

    // 0x180a81c2a: sub rsi, rcx
    rsi = v7158;

    // 0x180a81c3e: sub rsi, rdx
    rsi = v7178;

    // 0x180a81c41: mov r8, rsi
    r8 = v7200;

    // 0x180a81c5b: add rax, rcx
    rax = v7232;

    // 0x180a81c5e: add rax, rdx
    rax = v7240;

    // 0x180a81c61: add rax, rsi
    rax = v7248;

    // 0x180a81c7c: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7072;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7127;

    // 0x180390c4e: mov rsp, r12
    rsp = v6518;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t59;
    zmm0 = t60;
    zmm0 = t61;
    zmm0 = t62;
    zmm0 = t63;
    zmm0 = t64;
    zmm0 = t65;
    zmm0 = t66;

    // 0x180390c85: mov r12, rsp
    r12 = v8100;

    // 0x180969bd3: mov rbp, rsp
    rbp = v8192;

    // 0x180969bdd: mov r13, r12
    r13 = v8109;

    // 0x180969be0: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v8153;

    // 0x180969c4b: mov r8, r12
    r8 = v8310;

    // 0x180969c51: mov rdi, r8
    rdi = v8314;

    // 0x180969c64: imul rax, rsi
    rax = v8334;

    // 0x180969c78: mov r10, rdi
    r10 = v8356;

    // 0x180969cc2: mov rdx, qword ptr [r13]
    rdx = v8132;

    // 0x180969ccd: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x180969ce0: mov rcx, qword ptr [r13 + 0x80]
    rcx = v6635;

    // 0x180969cfc: mov rdx, qword ptr [r13 + 0xc8]
    rdx = v2051;

    // 0x180969d46: mov r11, qword ptr [r13 + 0x78]
    r11 = v6510;

    // 0x180969d4a: mov rbx, qword ptr [r13 + 0xa0]
    rbx = v6676;

    // 0x180969d6b: mov rdx, r8
    rdx = v8314;

    // 0x180969d7e: imul rdi, rsi
    rdi = v8628;

    // 0x180969dbd: mov rdx, r8
    rdx = v8314;

    // 0x180969de4: imul rdi, rsi
    rdi = v8709;

    // 0x180969e05: mov rdx, r12
    rdx = v8310;

    // 0x180969e08: mov r10, r9
    r10 = v8528;

    // 0x180969e0b: sub rdx, r9
    rdx = v8783;

    // 0x180969e0e: mov rdi, rdx
    rdi = v8787;

    // 0x180969e21: imul r9, rsi
    r9 = v8807;

    // 0x180969e25: add rax, r10
    rax = v8776;

    // 0x180969e5a: imul rdi, rsi
    rdi = v8869;

    // 0x180969e5e: add rax, r10
    rax = v8852;

    // 0x180969ea3: add r11, rdx
    r11 = t67;

    // 0x180969ead: add rbx, rdx
    rbx = t68;

    // 0x180969eb7: add rcx, rdx
    rcx = v8942;

    // 0x180969ec1: mov rax, r12
    rax = v8310;

    // 0x180969ecb: imul rax, rsi
    rax = v9031;

    // 0x180969ee1: mov r9, rax
    r9 = v9043;

    // 0x180969f20: mov rdi, rcx
    rdi = v9161;

    // 0x180969f34: mov rax, r8
    rax = v8314;

    // 0x180969f47: imul rdx, rsi
    rdx = v9202;

    // 0x180969f78: imul r12, rsi
    r12 = v9268;

    // 0x180969f80: imul rax, rsi
    rax = v9260;

    // 0x180969f98: mov r9, qword ptr [rbp - 0x68]
    r9 = v8530;

    // 0x180969f9c: mov rsi, r9
    rsi = v9324;

    // 0x180969f9f: xor rsi, rdx
    rsi = v9322;

    // 0x180969fa6: mov rcx, rsi
    rcx = v9335;

    // 0x180969fad: mov rax, rsi
    rax = v9335;

    // 0x180969fc1: mov r8, r9
    r8 = v9324;

    // 0x180969fc4: mov r10, r9
    r10 = v9324;

    // 0x180969fc7: xor r8, rdi
    r8 = v9364;

    // 0x180969fce: mov rcx, r8
    rcx = v9377;

    // 0x180969fd5: mov r9, r8
    r9 = v9377;

    // 0x18096a007: mov rdi, r10
    rdi = v9368;

    // 0x18096a00a: xor rdi, rdx
    rdi = v9445;

    // 0x18096a011: mov rcx, rdi
    rcx = v9456;

    // 0x18096a018: mov r8, rdi
    r8 = v9456;

    // 0x18096a01f: shr r8, cl
    r8 = v9471;

    // 0x18096a043: mov r8, r10
    r8 = v9368;

    // 0x18096a046: xor r8, rdx
    r8 = v9512;

    // 0x18096a04d: mov rcx, r8
    rcx = v9523;

    // 0x18096a054: mov r9, r8
    r9 = v9523;

    // 0x18096a05b: shr r9, cl
    r9 = v9538;

    // 0x18096a0ac: mov r8, r10
    r8 = v9368;

    // 0x18096a0af: xor r8, rdi
    r8 = v9636;

    // 0x18096a0b6: mov rcx, r8
    rcx = v9647;

    // 0x18096a0bd: mov r9, r8
    r9 = v9647;

    // 0x18096a10c: mov r11, qword ptr [rbp - 0x10]
    r11 = v8463;

    // 0x18096a110: mov rdx, r11
    rdx = v9751;

    // 0x18096a113: xor rdx, r8
    rdx = t69;

    // 0x18096a116: imul rdx, r8
    rdx = t70;

    // 0x18096a11a: mov rcx, rdx
    rcx = v9762;

    // 0x18096a11d: shr rcx, 0x3c
    rcx = t71;

    // 0x18096a121: mov rdi, rdx
    rdi = v9762;

    // 0x18096a124: shr rdi, 0x20
    rdi = t72;

    // 0x18096a128: shr rdi, cl
    rdi = t73;

    // 0x18096a12b: xor rdi, rdx
    rdi = t74;

    // 0x18096a138: mov r10, r11
    r10 = v9751;

    // 0x18096a13b: xor r10, r9
    r10 = t75;

    // 0x18096a13e: imul r10, r9
    r10 = t76;

    // 0x18096a142: mov rcx, r10
    rcx = v9809;

    // 0x18096a145: shr rcx, 0x3c
    rcx = t77;

    // 0x18096a149: mov rdx, r10
    rdx = v9809;

    // 0x18096a14c: shr rdx, 0x20
    rdx = t78;

    // 0x18096a150: shr rdx, cl
    rdx = t79;

    // 0x18096a153: imul rdi, r8
    rdi = t80;

    // 0x18096a157: xor rdx, r10
    rdx = t81;

    // 0x18096a15a: imul rdx, r9
    rdx = t82;

    // 0x18096a15e: xor rdi, rdx
    rdi = t83;

    // 0x18096a16b: mov r9, r11
    r9 = v9751;

    // 0x18096a16e: xor r9, r8
    r9 = t84;

    // 0x18096a171: imul r9, r8
    r9 = t85;

    // 0x18096a175: mov rcx, r9
    rcx = v9871;

    // 0x18096a178: shr rcx, 0x3c
    rcx = t86;

    // 0x18096a17c: mov r10, r9
    r10 = v9871;

    // 0x18096a17f: shr r10, 0x20
    r10 = t87;

    // 0x18096a183: shr r10, cl
    r10 = t88;

    // 0x18096a190: xor rcx, rdi
    rcx = t89;

    // 0x18096a193: xor r10, r9
    r10 = t90;

    // 0x18096a196: imul r10, r8
    r10 = t91;

    // 0x18096a19a: xor r10, rdx
    r10 = t92;

    // 0x18096a1a7: xor rdi, r10
    rdi = t93;

    // 0x18096a1aa: or rdi, rcx
    rdi = t94;

    // 0x18096a1b7: mov r9, r11
    r9 = v9751;

    // 0x18096a1ba: xor r9, r8
    r9 = t95;

    // 0x18096a1bd: imul r9, r8
    r9 = t96;

    // 0x18096a1c1: mov rcx, r9
    rcx = v9954;

    // 0x18096a1c4: shr rcx, 0x3c
    rcx = t97;

    // 0x18096a1c8: mov r10, r9
    r10 = v9954;

    // 0x18096a1cb: shr r10, 0x20
    r10 = t98;

    // 0x18096a1cf: shr r10, cl
    r10 = t99;

    // 0x18096a1d2: xor r10, r9
    r10 = t100;

    // 0x18096a1d5: imul r10, r8
    r10 = t101;

    // 0x18096a1d9: xor r10, rdx
    r10 = t102;

    // 0x18096a1e6: xor rcx, r10
    rcx = t103;

    // 0x18096a205: sub r9, rsi
    r9 = v10043;

    // 0x18096a208: imul r9, r8
    r9 = v10045;

    // 0x18096a20c: or rcx, rdi
    rcx = t104;

    // 0x18096a214: sete cl
    rcx = t105;

    // 0x18096a217: and ecx, eax
    rcx = t106;

    // 0x18096a219: mov r8, rcx
    r8 = v10069;

    // 0x18096a22a: mov rdi, r11
    rdi = v9751;

    // 0x18096a22d: xor rdi, rax
    rdi = t107;

    // 0x18096a230: imul rdi, rax
    rdi = t108;

    // 0x18096a234: mov rcx, rdi
    rcx = v10100;

    // 0x18096a237: shr rcx, 0x3c
    rcx = t109;

    // 0x18096a23b: mov r10, rdi
    r10 = v10100;

    // 0x18096a23e: shr r10, 0x20
    r10 = t110;

    // 0x18096a242: shr r10, cl
    r10 = t111;

    // 0x18096a245: xor r10, rdi
    r10 = t112;

    // 0x18096a248: imul r10, rax
    r10 = t113;

    // 0x18096a24c: xor r10, rdx
    r10 = t114;

    // 0x18096a256: add r9, rsi
    r9 = v10053;

    // 0x18096a259: mov rax, r10
    rax = v10140;

    // 0x18096a25c: sub rax, r9
    rax = t115;

    // 0x18096a269: add rcx, rax
    rcx = t116;

    // 0x18096a26c: imul rcx, r8
    rcx = t117;

    // 0x18096a270: mov rdi, rcx
    rdi = v10186;

    // 0x18096a27d: mov r8, qword ptr [rbp - 0x58]
    r8 = v8848;

    // 0x18096a281: mov rsi, r8
    rsi = v10194;

    // 0x18096a28b: mov rcx, rsi
    rcx = v10205;

    // 0x18096a292: mov rdx, rsi
    rdx = v10205;

    // 0x18096a29c: add rdi, r9
    rdi = t118;

    // 0x18096a29f: mov r11, rdi
    r11 = v10234;

    // 0x18096a2b3: mov rdi, r8
    rdi = v10194;

    // 0x18096a2b6: mov r9, r8
    r9 = v10194;

    // 0x18096a2c0: mov rcx, rdi
    rcx = v10268;

    // 0x18096a2c7: mov rax, rdi
    rax = v10268;

    // 0x18096a2db: mov r10b, byte ptr [rbp - 1]
    r10 = t119;

    // 0x18096a2f3: sub rsi, r11
    rsi = t120;

    // 0x18096a2f6: mov r12, r11
    r12 = v10242;

    // 0x18096a303: imul rsi, rcx
    rsi = v10332;

    // 0x18096a307: mov r11, rsi
    r11 = v10355;

    // 0x18096a320: mov r8, rsi
    r8 = v10385;

    // 0x18096a334: mov rsi, r9
    rsi = v10259;

    // 0x18096a337: mov rbx, r9
    rbx = v10259;

    // 0x18096a341: mov rcx, rsi
    rcx = v10413;

    // 0x18096a348: mov rdi, rsi
    rdi = v10413;

    // 0x18096a37b: mov rsi, rbx
    rsi = v10404;

    // 0x18096a37e: mov r15, rbx
    r15 = v10404;

    // 0x18096a388: mov rcx, rsi
    rcx = v10489;

    // 0x18096a38f: mov rdi, rsi
    rdi = v10489;

    // 0x18096a396: shr rdi, cl
    rdi = v10504;

    // 0x18096a3ce: mov rdi, r15
    rdi = v10480;

    // 0x18096a3d8: mov rcx, rdi
    rcx = v10591;

    // 0x18096a3df: mov r10, rdi
    r10 = v10591;

    // 0x18096a3f3: mov r15, r12
    r15 = v10340;

    // 0x18096a3fd: sub r10, r12
    r10 = t121;

    // 0x18096a400: mov rdi, r11
    rdi = v10359;

    // 0x18096a40a: sub r10, r11
    r10 = t122;

    // 0x18096a417: add r11, r10
    r11 = t123;

    // 0x18096a424: mov r12, qword ptr [rbp - 0x30]
    r12 = v8785;

    // 0x18096a428: mov r10, r12
    r10 = v10692;

    // 0x18096a42b: xor r10, r8
    r10 = v10690;

    // 0x18096a432: mov rcx, r10
    rcx = v10703;

    // 0x18096a439: mov rax, r10
    rax = v10703;

    // 0x18096a450: mov r10, r12
    r10 = v10692;

    // 0x18096a453: xor r10, rsi
    r10 = v10739;

    // 0x18096a45a: mov rcx, r10
    rcx = v10750;

    // 0x18096a461: mov rdx, r10
    rdx = v10750;

    // 0x18096a491: lea r8, [rdi + r11]
    r8 = v10659;

    // 0x18096a495: add r8, r15
    r8 = t124;

    // 0x18096a4a2: sub rdi, r8
    rdi = t125;

    // 0x18096a4af: imul rdi, rcx
    rdi = v10841;

    // 0x18096a4c3: mov rax, qword ptr [rbp - 0x20]
    rax = v9161;

    // 0x18096a4c7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9276;

    // 0x18096a4e5: mov r10, r12
    r10 = v10692;

    // 0x18096a4e8: xor r10, rax
    r10 = v10906;

    // 0x18096a4ef: mov rcx, r10
    rcx = v10917;

    // 0x18096a4f6: mov rbx, r10
    rbx = v10917;

    // 0x18096a50a: mov r13, qword ptr [rbp - 0x38]
    r13 = v8727;

    // 0x18096a50e: mov r15, qword ptr [rbp - 0xd0]
    r15 = v9222;

    // 0x18096a544: mov rbx, r12
    rbx = v10692;

    // 0x18096a547: xor rbx, rax
    rbx = v11011;

    // 0x18096a54e: mov rcx, rbx
    rcx = v11022;

    // 0x18096a555: mov r10, rbx
    r10 = v11022;

    // 0x18096a569: mov r13, qword ptr [rbp - 0x70]
    r13 = v9601;

    // 0x18096a56d: mov r15, qword ptr [rbp - 0x28]
    r15 = v9303;

    // 0x18096a5a1: xor r12, r10
    r12 = v11119;

    // 0x18096a5a8: mov rcx, r12
    rcx = v11128;

    // 0x18096a5af: mov r14, r12
    r14 = v11128;

    // 0x18096a5c3: sub r14, qword ptr [rbp - 0x98]
    r14 = t126;

    // 0x18096a5ca: sub r14, qword ptr [rbp - 0xa0]
    r14 = t127;

    // 0x18096a5d1: sub r14, r11
    r14 = v11183;

    // 0x18096a5d4: sub r14, rdi
    r14 = t128;

    // 0x18096a5e1: add rcx, r14
    rcx = t129;

    // 0x18096a5e4: add r8, qword ptr [rbp - 0x90]
    r8 = t130;

    // 0x18096a5eb: add r8, rdi
    r8 = t131;

    // 0x18096a5f8: add rdx, r8
    rdx = t132;

    // 0x18096a606: add rdx, rcx
    rdx = v11235;

    // 0x18096a609: mov rsi, rdx
    rsi = v11256;

    // 0x18096a610: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8216;

    // 0x18096a61c: mov rax, qword ptr [rbp - 0x80]
    rax = v8356;

    // 0x18096a623: or r10, qword ptr [rbp - 0xa8]
    r10 = v10849;

    // 0x18096a62a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8463;

    // 0x18096a62e: sub rdx, rax
    rdx = t133;

    // 0x18096a642: or r9, qword ptr [rbp - 0x88]
    r9 = v8286;

    // 0x18096a649: or r9, r10
    r9 = v11305;

    // 0x18096a64c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10796;

    // 0x18096a653: or r9, r15
    r9 = v11358;

    // 0x18096a656: mov rcx, rdx
    rcx = v11314;

    // 0x18096a659: imul rcx, r9
    rcx = v11374;

    // 0x18096a65d: add rcx, rax
    rcx = t134;

    // 0x18096a66e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8899;

    // 0x18096a675: mov r14, rdi
    r14 = v11401;

    // 0x18096a67f: mov rcx, r14
    rcx = v11412;

    // 0x18096a686: mov r8, r14
    r8 = v11412;

    // 0x18096a69a: mov r13, rdi
    r13 = v11401;

    // 0x18096a6a4: mov rcx, r13
    rcx = v11452;

    // 0x18096a6ab: mov rax, r13
    rax = v11452;

    // 0x18096a6dd: mov r11, rdi
    r11 = v11401;

    // 0x18096a6e7: mov rcx, r11
    rcx = v11530;

    // 0x18096a6ee: mov r14, r11
    r14 = v11530;

    // 0x18096a6f5: shr r14, cl
    r14 = v11545;

    // 0x18096a719: mov r14, rdi
    r14 = v11401;

    // 0x18096a723: mov rcx, r14
    rcx = v11597;

    // 0x18096a72a: mov r13, r14
    r13 = v11597;

    // 0x18096a74e: mov rax, qword ptr [rbp - 0x48]
    rax = v10030;

    // 0x18096a752: or rax, qword ptr [rbp - 0x60]
    rax = t135;

    // 0x18096a75a: or rax, qword ptr [rbp - 0x78]
    rax = v11662;

    // 0x18096a75e: mov rdx, rax
    rdx = v11680;

    // 0x18096a761: mov r14, qword ptr [rbp - 0xf0]
    r14 = v8961;

    // 0x18096a768: imul rdx, r14
    rdx = t136;

    // 0x18096a772: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8214;

    // 0x18096a77d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11380;

    // 0x18096a797: sub rdi, rdx
    rdi = t137;

    // 0x18096a79a: add rdi, r11
    rdi = v11752;

    // 0x18096a79d: mov r8, rdi
    r8 = v11760;

    // 0x18096a7b1: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v10342;

    // 0x18096a7b8: imul r8, rdi
    r8 = v11768;

    // 0x18096a7bc: mov r11, r14
    r11 = v11689;

    // 0x18096a7bf: sub r11, rdx
    r11 = t138;

    // 0x18096a7c2: sub r11, r8
    r11 = t139;

    // 0x18096a7c5: add rdx, rsi
    rdx = t140;

    // 0x18096a7c8: add rdx, r8
    rdx = t141;

    // 0x18096a7cb: mov r8, r10
    r8 = v11305;

    // 0x18096a7ce: mov rcx, r15
    rcx = v11365;

    // 0x18096a7d1: or r8, r15
    r8 = v11820;

    // 0x18096a7d4: imul r11, r8
    r11 = v11796;

    // 0x18096a7d8: add rdx, r11
    rdx = t142;

    // 0x18096a7e0: mov r15, qword ptr [rbp - 0x40]
    r15 = v8216;

    // 0x18096a7f3: mov r14, qword ptr [rbp - 0x80]
    r14 = v8356;

    // 0x18096a7fa: mov r13, qword ptr [rbp - 0x120]
    r13 = v8489;

    // 0x18096a801: mov r11, qword ptr [rbp - 0x118]
    r11 = v8502;

    // 0x18096a808: sub r13, r11
    r13 = v11882;

    // 0x18096a80b: mov rdx, rax
    rdx = v11680;

    // 0x18096a80e: imul rdx, r13
    rdx = t143;

    // 0x18096a812: sub r14, r11
    r14 = v11875;

    // 0x18096a815: add r11, rdx
    r11 = v11896;

    // 0x18096a818: sub r14, rdx
    r14 = t144;

    // 0x18096a81b: sub r13, rdx
    r13 = t145;

    // 0x18096a81e: imul r14, rdi
    r14 = v11916;

    // 0x18096a822: add r11, r14
    r11 = t146;

    // 0x18096a825: sub r13, r14
    r13 = t147;

    // 0x18096a828: imul r13, r8
    r13 = v11944;

    // 0x18096a82c: add r13, r11
    r13 = t148;

    // 0x18096a837: or rax, rdi
    rax = t149;

    // 0x18096a83a: or rax, rcx
    rax = v11975;

    // 0x18096a83d: mov r14, rcx
    r14 = v11822;

    // 0x18096a840: imul rax, qword ptr [rbp - 0x108]
    rax = t150;

    // 0x18096a848: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8999;

    // 0x18096a84f: sub rdx, rax
    rdx = t151;

    // 0x18096a852: add rax, rsi
    rax = t152;

    // 0x18096a855: imul rdx, r10
    rdx = v11997;

    // 0x18096a859: add rax, rdx
    rax = t153;

    // 0x18096a864: mov rax, qword ptr [rbp - 0x128]
    rax = v8515;

    // 0x18096a86b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8848;

    // 0x18096a86f: sub rax, rcx
    rax = t154;

    // 0x18096a872: imul rax, r9
    rax = v12040;

    // 0x18096a876: add rax, rcx
    rax = t155;

    // 0x18096a881: mov rax, qword ptr [rbp - 0x68]
    rax = v8530;

    // 0x18096a899: imul rcx, r9
    rcx = v12083;

    // 0x18096a8a1: mov r8, qword ptr [rbp - 0x130]
    r8 = v8556;

    // 0x18096a8b9: mov r11, qword ptr [rbp - 0x138]
    r11 = v8543;

    // 0x18096a8d6: mov r13, r15
    r13 = v11854;

    // 0x18096a8e7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10998;

    // 0x18096a8f9: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v10385;

    // 0x18096a902: mov rax, qword ptr [rbp - 0x30]
    rax = v11331;

    // 0x18096a912: or rax, r8
    rax = v12156;

    // 0x18096a915: or rax, rsi
    rax = v12226;

    // 0x18096a918: or rax, rbx
    rax = v12233;

    // 0x18096a91f: mul rdx
    rax = v12127;

    // 0x18096a922: add rdx, r11
    rdx = v12247;

    // 0x18096a94b: mov rax, qword ptr [rbp - 0x148]
    rax = v8569;

    // 0x18096a952: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10887;

    // 0x18096a959: imul rax, r9
    rax = v12317;

    // 0x18096a994: add rax, qword ptr [rbp - 0xd8]
    rax = t156;

    // 0x18096a99b: imul rax, qword ptr [rbp - 0x60]
    rax = t157;

    // 0x18096a9a0: mov r11, qword ptr [rbp - 0x160]
    r11 = v8476;

    // 0x18096a9a7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8450;

    // 0x18096a9be: add rcx, rax
    rcx = t158;

    // 0x18096a9d3: mov r8, qword ptr [rbp - 0x78]
    r8 = v9708;

    // 0x18096a9e5: add rax, rcx
    rax = v12441;

    // 0x18096a9e8: imul rax, qword ptr [rbp - 0x48]
    rax = t159;

    // 0x18096a9ed: sub rcx, rax
    rcx = t160;

    // 0x18096a9fa: add rdx, rcx
    rdx = t161;

    // 0x18096a9fd: imul rdx, rdi
    rdx = v12465;

    // 0x18096aa0f: sub rcx, rdx
    rcx = t162;

    // 0x18096aa12: add rsi, rcx
    rsi = t163;

    // 0x18096aa19: sub rcx, rsi
    rcx = v12483;

    // 0x18096aa26: add r9, rcx
    r9 = t164;

    // 0x18096aa29: imul r9, r10
    r9 = v12513;

    // 0x18096aa2d: add r8, r11
    r8 = v12392;

    // 0x18096aa30: add r8, rax
    r8 = t165;

    // 0x18096aa33: add r8, rdx
    r8 = t166;

    // 0x18096aa36: add r8, rsi
    r8 = v12541;

    // 0x18096aa39: add r8, r9
    r8 = t167;

    // 0x18096aa46: add rax, r8
    rax = t168;

    // 0x18096aa49: add rax, qword ptr [rbp - 0x28]
    rax = t169;

    // 0x18096aa54: pop rbp
    rbp = v7290;

    // 0x1803f54d8: mov rsp, r12
    rsp = v11709;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11722;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11835;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11956;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12017;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12052;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6940;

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
    rax = v12095;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12329;

    // 0x1803f54e8: ret
    rsp = 0x7fff001ff0c0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t177;
    *(uint8_t*)0x7fff001fee7e = t178;
    *(uint8_t*)0x7fff001fee7d = t179;
    *(uint8_t*)0x7fff001fee7c = t180;
    *(uint8_t*)0x7fff001fee7b = t181;
    *(uint8_t*)0x7fff001fee7a = t182;
    *(uint8_t*)0x7fff001fee79 = t183;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t191;
    *(uint8_t*)0x7fff001feebe = t192;
    *(uint8_t*)0x7fff001feebd = t193;
    *(uint8_t*)0x7fff001feebc = t194;
    *(uint8_t*)0x7fff001feebb = t195;
    *(uint8_t*)0x7fff001feeba = t196;
    *(uint8_t*)0x7fff001feeb9 = t197;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t198;
    *(uint8_t*)0x7fff001feec6 = t199;
    *(uint8_t*)0x7fff001feec5 = t200;
    *(uint8_t*)0x7fff001feec4 = t201;
    *(uint8_t*)0x7fff001feec3 = t202;
    *(uint8_t*)0x7fff001feec2 = t203;
    *(uint8_t*)0x7fff001feec1 = t204;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t205;
    *(uint8_t*)0x7fff001feee6 = t206;
    *(uint8_t*)0x7fff001feee5 = t207;
    *(uint8_t*)0x7fff001feee4 = t208;
    *(uint8_t*)0x7fff001feee3 = t209;
    *(uint8_t*)0x7fff001feee2 = t210;
    *(uint8_t*)0x7fff001feee1 = t211;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t212;
    *(uint8_t*)0x7fff001feefe = t213;
    *(uint8_t*)0x7fff001feefd = t214;
    *(uint8_t*)0x7fff001feefc = t215;
    *(uint8_t*)0x7fff001feefb = t216;
    *(uint8_t*)0x7fff001feefa = t217;
    *(uint8_t*)0x7fff001feef9 = t218;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t219;
    *(uint8_t*)0x7fff001fef0e = t220;
    *(uint8_t*)0x7fff001fef0d = t221;
    *(uint8_t*)0x7fff001fef0c = t222;
    *(uint8_t*)0x7fff001fef0b = t223;
    *(uint8_t*)0x7fff001fef0a = t224;
    *(uint8_t*)0x7fff001fef09 = t225;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t226;
    *(uint8_t*)0x7fff001fef36 = t227;
    *(uint8_t*)0x7fff001fef35 = t228;
    *(uint8_t*)0x7fff001fef34 = t229;
    *(uint8_t*)0x7fff001fef33 = t230;
    *(uint8_t*)0x7fff001fef32 = t231;
    *(uint8_t*)0x7fff001fef31 = t232;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t240;
    *(uint8_t*)0x7fff001fef7e = t241;
    *(uint8_t*)0x7fff001fef7d = t242;
    *(uint8_t*)0x7fff001fef7c = t243;
    *(uint8_t*)0x7fff001fef7b = t244;
    *(uint8_t*)0x7fff001fef7a = t245;
    *(uint8_t*)0x7fff001fef79 = t246;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t247;
    *(uint8_t*)0x7fff001fefbe = t248;
    *(uint8_t*)0x7fff001fefbd = t249;
    *(uint8_t*)0x7fff001fefbc = t250;
    *(uint8_t*)0x7fff001fefbb = t251;
    *(uint8_t*)0x7fff001fefba = t252;
    *(uint8_t*)0x7fff001fefb9 = t253;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b6513: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c1eeab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c1eebc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a80dd1: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a80de0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xaf;
    *(uint8_t*)0x7fff001fed5e = 0x1d;
    *(uint8_t*)0x7fff001fed5d = 0xdc;
    *(uint8_t*)0x7fff001fed5c = 0x15;
    *(uint8_t*)0x7fff001fed5b = 0xf8;
    *(uint8_t*)0x7fff001fed5a = 0xe;
    *(uint8_t*)0x7fff001fed59 = 0xb9;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x180a80e2e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe7b78f55ba183e40;

    // 0x180a80e42: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5ca3a704863f03fa;

    // 0x180a80e53: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5ca3a704863f03f9;

    // 0x180a80e8b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t254;
    *(uint8_t*)0x7fff001fedce = t255;
    *(uint8_t*)0x7fff001fedcd = t256;
    *(uint8_t*)0x7fff001fedcc = t257;
    *(uint8_t*)0x7fff001fedcb = t258;
    *(uint8_t*)0x7fff001fedca = t259;
    *(uint8_t*)0x7fff001fedc9 = t260;
    *(uint64_t*)0x7fff001fedc8 = v2950;

    // 0x180a80e94: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v2963;

    // 0x180a80ea0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t261;
    *(uint8_t*)0x7fff001fede6 = t262;
    *(uint8_t*)0x7fff001fede5 = t263;
    *(uint8_t*)0x7fff001fede4 = t264;
    *(uint8_t*)0x7fff001fede3 = t265;
    *(uint8_t*)0x7fff001fede2 = t266;
    *(uint8_t*)0x7fff001fede1 = t267;
    *(uint64_t*)0x7fff001fede0 = v2976;

    // 0x180a80eac: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t268;
    *(uint8_t*)0x7fff001feda6 = t269;
    *(uint8_t*)0x7fff001feda5 = t270;
    *(uint8_t*)0x7fff001feda4 = t271;
    *(uint8_t*)0x7fff001feda3 = t272;
    *(uint8_t*)0x7fff001feda2 = t273;
    *(uint8_t*)0x7fff001feda1 = t274;
    *(uint64_t*)0x7fff001feda0 = v2989;

    // 0x180a80ec3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t275;
    *(uint8_t*)0x7fff001fedbe = t276;
    *(uint8_t*)0x7fff001fedbd = t277;
    *(uint8_t*)0x7fff001fedbc = t278;
    *(uint8_t*)0x7fff001fedbb = t279;
    *(uint8_t*)0x7fff001fedba = t280;
    *(uint8_t*)0x7fff001fedb9 = t281;
    *(uint64_t*)0x7fff001fedb8 = v3004;

    // 0x180a80edf: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t282;
    *(uint8_t*)0x7fff001fedb6 = t283;
    *(uint8_t*)0x7fff001fedb5 = t284;
    *(uint8_t*)0x7fff001fedb4 = t285;
    *(uint8_t*)0x7fff001fedb3 = t286;
    *(uint8_t*)0x7fff001fedb2 = t287;
    *(uint8_t*)0x7fff001fedb1 = t288;
    *(uint64_t*)0x7fff001fedb0 = v3021;

    // 0x180a80eeb: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3034;

    // 0x180a80ef9: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001ff080 = v2942;

    // 0x180a80f35: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3111;

    // 0x180a80f74: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3175;

    // 0x180a80fad: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3237;

    // 0x180a80fc7: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t289;
    *(uint8_t*)0x7fff001fed26 = t290;
    *(uint8_t*)0x7fff001fed25 = t291;
    *(uint8_t*)0x7fff001fed24 = t292;
    *(uint8_t*)0x7fff001fed23 = t293;
    *(uint8_t*)0x7fff001fed22 = t294;
    *(uint8_t*)0x7fff001fed21 = t295;
    *(uint64_t*)0x7fff001fed20 = v3002;

    // 0x180a80fd1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t296;
    *(uint8_t*)0x7fff001fed1e = t297;
    *(uint8_t*)0x7fff001fed1d = t298;
    *(uint8_t*)0x7fff001fed1c = t299;
    *(uint8_t*)0x7fff001fed1b = t300;
    *(uint8_t*)0x7fff001fed1a = t301;
    *(uint8_t*)0x7fff001fed19 = t302;
    *(uint64_t*)0x7fff001fed18 = v3274;

    // 0x180a8101e: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3019;

    // 0x180a8103d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3345;

    // 0x180a8106f: cmp r8, rdi
    *(bytes<0>*)<sym> = v3407;

    // 0x180a810a8: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3261;

    // 0x180a810cb: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3573;

    // 0x180a810f9: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x180a81122: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t303;
    *(uint8_t*)0x7fff001fed2e = t304;
    *(uint8_t*)0x7fff001fed2d = t305;
    *(uint8_t*)0x7fff001fed2c = t306;
    *(uint8_t*)0x7fff001fed2b = t307;
    *(uint8_t*)0x7fff001fed2a = t308;
    *(uint8_t*)0x7fff001fed29 = t309;
    *(uint64_t*)0x7fff001fed28 = v3017;

    // 0x180a81161: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x180a81171: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v3685;

    // 0x180a8120d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3741;

    // 0x180a81243: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3908;

    // 0x180a81282: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180a812a7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3f3348363bc5d33f;

    // 0x180a812b4: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4181;

    // 0x180a813f0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xee713c2cbc0885ba;

    // 0x180a813fd: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4574;

    // 0x180a814ab: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x22;
    *(uint8_t*)0x7fff001fed4e = 0xdc;
    *(uint8_t*)0x7fff001fed4d = 0xc1;
    *(uint8_t*)0x7fff001fed4c = 0xf;
    *(uint8_t*)0x7fff001fed4b = 0x55;
    *(uint8_t*)0x7fff001fed4a = 0xe;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v4771;

    // 0x180a814c9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4809;

    // 0x180a814d4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4829;

    // 0x180a8155b: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4993;

    // 0x180a8156c: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x7b;
    *(uint8_t*)0x7fff001fed3e = 0xd0;
    *(uint8_t*)0x7fff001fed3d = 0x86;
    *(uint8_t*)0x7fff001fed3c = 0xd1;
    *(uint8_t*)0x7fff001fed3b = 0xf0;
    *(uint8_t*)0x7fff001fed3a = 0x44;
    *(uint8_t*)0x7fff001fed39 = 0xfb;
    *(uint64_t*)0x7fff001fed38 = v5022;

    // 0x180a81658: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5292;

    // 0x180a81676: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4231;

    // 0x180a816ac: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4b78293ea25169f3;

    // 0x180a816bc: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5410;

    // 0x180a816ef: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xc3;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xd9;
    *(uint8_t*)0x7fff001fed44 = 0xc;
    *(uint8_t*)0x7fff001fed43 = 0x4e;
    *(uint8_t*)0x7fff001fed42 = 0x29;
    *(uint8_t*)0x7fff001fed41 = 0xc9;
    *(uint64_t*)0x7fff001fed40 = v5477;

    // 0x180a81795: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5541;

    // 0x180a8179f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5713;

    // 0x180a817cb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5761;

    // 0x180a817fa: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5834;

    // 0x180a8180d: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5859;

    // 0x180a81814: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5874;

    // 0x180a81826: mov qword ptr [rcx], rdi
    *(uint64_t*)0x7fff001fee40 = v5721;

    // 0x180a81829: mov qword ptr [rcx + 8], rax
    *(uint64_t*)0x7fff001fee48 = v5896;

    // 0x180a818a3: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6025;

    // 0x180a818df: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t310;
    *(uint8_t*)0x7fff001fee16 = t311;
    *(uint8_t*)0x7fff001fee15 = t312;
    *(uint8_t*)0x7fff001fee14 = t313;
    *(uint8_t*)0x7fff001fee13 = t314;
    *(uint8_t*)0x7fff001fee12 = t315;
    *(uint8_t*)0x7fff001fee11 = t316;
    *(uint64_t*)0x7fff001fee10 = v6094;

    // 0x180a818ec: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t317;
    *(uint8_t*)0x7fff001fedce = t318;
    *(uint8_t*)0x7fff001fedcd = t319;
    *(uint8_t*)0x7fff001fedcc = t320;
    *(uint8_t*)0x7fff001fedcb = t321;
    *(uint8_t*)0x7fff001fedca = t322;
    *(uint8_t*)0x7fff001fedc9 = t323;
    *(uint64_t*)0x7fff001fedc8 = v6116;

    // 0x180a81916: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t324;
    *(uint8_t*)0x7fff001feda6 = t325;
    *(uint8_t*)0x7fff001feda5 = t326;
    *(uint8_t*)0x7fff001feda4 = t327;
    *(uint8_t*)0x7fff001feda3 = t328;
    *(uint8_t*)0x7fff001feda2 = t329;
    *(uint8_t*)0x7fff001feda1 = t330;
    *(uint64_t*)0x7fff001feda0 = v6175;

    // 0x180a8192a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t331;
    *(uint8_t*)0x7fff001fedb6 = t332;
    *(uint8_t*)0x7fff001fedb5 = t333;
    *(uint8_t*)0x7fff001fedb4 = t334;
    *(uint8_t*)0x7fff001fedb3 = t335;
    *(uint8_t*)0x7fff001fedb2 = t336;
    *(uint8_t*)0x7fff001fedb1 = t337;
    *(uint64_t*)0x7fff001fedb0 = v6207;

    // 0x180a8193c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t338;
    *(uint8_t*)0x7fff001fedae = t339;
    *(uint8_t*)0x7fff001fedad = t340;
    *(uint8_t*)0x7fff001fedac = t341;
    *(uint8_t*)0x7fff001fedab = t342;
    *(uint8_t*)0x7fff001fedaa = t343;
    *(uint8_t*)0x7fff001feda9 = t344;
    *(uint64_t*)0x7fff001feda8 = v6236;

    // 0x180a81946: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v6251;

    // 0x180a81955: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6280;

    // 0x180a81970: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6307;

    // 0x180a81985: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6332;

    // 0x180a81a1b: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t345;
    *(uint8_t*)0x7fff001feebe = t346;
    *(uint8_t*)0x7fff001feebd = t347;
    *(uint8_t*)0x7fff001feebc = t348;
    *(uint8_t*)0x7fff001feebb = t349;
    *(uint8_t*)0x7fff001feeba = t350;
    *(uint8_t*)0x7fff001feeb9 = t351;
    *(uint64_t*)0x7fff001feeb8 = v6510;

    // 0x180a81a69: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t352;
    *(uint8_t*)0x7fff001feec6 = t353;
    *(uint8_t*)0x7fff001feec5 = t354;
    *(uint8_t*)0x7fff001feec4 = t355;
    *(uint8_t*)0x7fff001feec3 = t356;
    *(uint8_t*)0x7fff001feec2 = t357;
    *(uint8_t*)0x7fff001feec1 = t358;
    *(uint64_t*)0x7fff001feec0 = v6635;

    // 0x180a81a90: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t359;
    *(uint8_t*)0x7fff001feee6 = t360;
    *(uint8_t*)0x7fff001feee5 = t361;
    *(uint8_t*)0x7fff001feee4 = t362;
    *(uint8_t*)0x7fff001feee3 = t363;
    *(uint8_t*)0x7fff001feee2 = t364;
    *(uint8_t*)0x7fff001feee1 = t365;
    *(uint64_t*)0x7fff001feee0 = v6676;

    // 0x180a81aa9: mov qword ptr [r12 + 0xb8], rdi
    *(uint64_t*)0x7fff001feef8 = v6717;

    // 0x180a81aca: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6752;

    // 0x180a81b1f: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v6849;

    // 0x180a81b5a: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t366;
    *(uint8_t*)0x7fff001fef66 = t367;
    *(uint8_t*)0x7fff001fef65 = t368;
    *(uint8_t*)0x7fff001fef64 = t369;
    *(uint8_t*)0x7fff001fef63 = t370;
    *(uint8_t*)0x7fff001fef62 = t371;
    *(uint8_t*)0x7fff001fef61 = t372;
    *(uint64_t*)0x7fff001fef60 = v6940;

    // 0x180a81b95: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7031;

    // 0x180a81b9d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6807;

    // 0x180a81bc0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7072;

    // 0x180a81bfe: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7127;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v7294;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t373;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2633;
    *(uint8_t*)0x7fff001ff076 = v2634;
    *(uint8_t*)0x7fff001ff075 = v2635;
    *(uint8_t*)0x7fff001ff074 = v2636;
    *(uint8_t*)0x7fff001ff073 = v2637;
    *(uint8_t*)0x7fff001ff072 = v2638;
    *(uint8_t*)0x7fff001ff071 = v2639;
    *(uint8_t*)0x7fff001ff070 = v2640;
    *(uint8_t*)0x7fff001ff06f = v7040;
    *(uint8_t*)0x7fff001ff06e = v7041;
    *(uint8_t*)0x7fff001ff06d = v7042;
    *(uint8_t*)0x7fff001ff06c = v7043;
    *(uint8_t*)0x7fff001ff06b = v7044;
    *(uint8_t*)0x7fff001ff06a = v7045;
    *(uint8_t*)0x7fff001ff069 = v7046;
    *(uint128_t*)0x7fff001ff068 = v7380;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t374;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2554;
    *(uint8_t*)0x7fff001ff036 = v2555;
    *(uint8_t*)0x7fff001ff035 = v2556;
    *(uint8_t*)0x7fff001ff034 = v2557;
    *(uint8_t*)0x7fff001ff033 = v2558;
    *(uint8_t*)0x7fff001ff032 = v2559;
    *(uint8_t*)0x7fff001ff031 = v2560;
    *(uint8_t*)0x7fff001ff030 = v2561;
    *(uint8_t*)0x7fff001ff02f = v2535;
    *(uint8_t*)0x7fff001ff02e = v2536;
    *(uint8_t*)0x7fff001ff02d = v2537;
    *(uint8_t*)0x7fff001ff02c = v2538;
    *(uint8_t*)0x7fff001ff02b = v2539;
    *(uint8_t*)0x7fff001ff02a = v2540;
    *(uint8_t*)0x7fff001ff029 = v2541;
    *(uint128_t*)0x7fff001ff028 = v7501;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t375;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2543;
    *(uint8_t*)0x7fff001ff026 = v2544;
    *(uint8_t*)0x7fff001ff025 = v2545;
    *(uint8_t*)0x7fff001ff024 = v2546;
    *(uint8_t*)0x7fff001ff023 = v2547;
    *(uint8_t*)0x7fff001ff022 = v2548;
    *(uint8_t*)0x7fff001ff021 = v2549;
    *(uint8_t*)0x7fff001ff020 = v2550;
    *(uint8_t*)0x7fff001ff01f = v6949;
    *(uint8_t*)0x7fff001ff01e = v6950;
    *(uint8_t*)0x7fff001ff01d = v6951;
    *(uint8_t*)0x7fff001ff01c = v6952;
    *(uint8_t*)0x7fff001ff01b = v6953;
    *(uint8_t*)0x7fff001ff01a = v6954;
    *(uint8_t*)0x7fff001ff019 = v6955;
    *(uint128_t*)0x7fff001ff018 = v7532;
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
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t376;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2415;
    *(uint8_t*)0x7fff001fefc6 = v2416;
    *(uint8_t*)0x7fff001fefc5 = v2417;
    *(uint8_t*)0x7fff001fefc4 = v2418;
    *(uint8_t*)0x7fff001fefc3 = v2419;
    *(uint8_t*)0x7fff001fefc2 = v2420;
    *(uint8_t*)0x7fff001fefc1 = v2421;
    *(uint8_t*)0x7fff001fefbf = v2401;
    *(uint8_t*)0x7fff001fefbe = v2402;
    *(uint8_t*)0x7fff001fefbd = v2403;
    *(uint8_t*)0x7fff001fefbc = v2404;
    *(uint8_t*)0x7fff001fefbb = v2405;
    *(uint8_t*)0x7fff001fefba = v2406;
    *(uint8_t*)0x7fff001fefb9 = v2407;
    *(uint128_t*)0x7fff001fefb8 = v7713;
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
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t377;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2365;
    *(uint8_t*)0x7fff001fefa6 = v2366;
    *(uint8_t*)0x7fff001fefa5 = v2367;
    *(uint8_t*)0x7fff001fefa4 = v2368;
    *(uint8_t*)0x7fff001fefa3 = v2369;
    *(uint8_t*)0x7fff001fefa2 = v2370;
    *(uint8_t*)0x7fff001fefa1 = v2371;
    *(uint8_t*)0x7fff001fef9f = v6685;
    *(uint8_t*)0x7fff001fef9e = v6686;
    *(uint8_t*)0x7fff001fef9d = v6687;
    *(uint8_t*)0x7fff001fef9c = v6688;
    *(uint8_t*)0x7fff001fef9b = v6689;
    *(uint8_t*)0x7fff001fef9a = v6690;
    *(uint8_t*)0x7fff001fef99 = v6691;
    *(uint128_t*)0x7fff001fef98 = v7774;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t378;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2316;
    *(uint8_t*)0x7fff001fef86 = v2317;
    *(uint8_t*)0x7fff001fef85 = v2318;
    *(uint8_t*)0x7fff001fef84 = v2319;
    *(uint8_t*)0x7fff001fef83 = v2320;
    *(uint8_t*)0x7fff001fef82 = v2321;
    *(uint8_t*)0x7fff001fef81 = v2322;
    *(uint8_t*)0x7fff001fef7f = v6644;
    *(uint8_t*)0x7fff001fef7e = v6645;
    *(uint8_t*)0x7fff001fef7d = v6646;
    *(uint8_t*)0x7fff001fef7c = v6647;
    *(uint8_t*)0x7fff001fef7b = v6648;
    *(uint8_t*)0x7fff001fef7a = v6649;
    *(uint8_t*)0x7fff001fef79 = v6650;
    *(uint128_t*)0x7fff001fef78 = v7835;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t379;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v6521;
    *(uint8_t*)0x7fff001fef76 = v6522;
    *(uint8_t*)0x7fff001fef75 = v6523;
    *(uint8_t*)0x7fff001fef74 = v6524;
    *(uint8_t*)0x7fff001fef73 = v6525;
    *(uint8_t*)0x7fff001fef72 = v6526;
    *(uint8_t*)0x7fff001fef71 = v6527;
    *(uint8_t*)0x7fff001fef6f = v2275;
    *(uint8_t*)0x7fff001fef6e = v2276;
    *(uint8_t*)0x7fff001fef6d = v2277;
    *(uint8_t*)0x7fff001fef6c = v2278;
    *(uint8_t*)0x7fff001fef6b = v2279;
    *(uint8_t*)0x7fff001fef6a = v2280;
    *(uint8_t*)0x7fff001fef69 = v2281;
    *(uint128_t*)0x7fff001fef68 = v7866;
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
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x7f;
    *(uint8_t*)0x7fff001fef4a = 0xff;
    *(uint8_t*)0x7fff001fef49 = 0xb6;
    *(uint128_t*)0x7fff001fef48 = 0x17fffb669;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t380;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2165;
    *(uint8_t*)0x7fff001fef36 = v2166;
    *(uint8_t*)0x7fff001fef35 = v2167;
    *(uint8_t*)0x7fff001fef34 = v2168;
    *(uint8_t*)0x7fff001fef33 = v2169;
    *(uint8_t*)0x7fff001fef32 = v2170;
    *(uint8_t*)0x7fff001fef31 = v2171;
    *(uint8_t*)0x7fff001fef2f = v2146;
    *(uint8_t*)0x7fff001fef2e = v2147;
    *(uint8_t*)0x7fff001fef2d = v2148;
    *(uint8_t*)0x7fff001fef2c = v2149;
    *(uint8_t*)0x7fff001fef2b = v2150;
    *(uint8_t*)0x7fff001fef2a = v2151;
    *(uint8_t*)0x7fff001fef29 = v2152;
    *(uint128_t*)0x7fff001fef28 = v7987;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x2;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0xb9978815a9d0e756;

    // 0x1813234d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feef8 = v8132;

    // 0x1813234e3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff098 = v8153;

    // 0x180969bd2: push rbp
    *(uint8_t*)0x7fff001feee7 = t381;
    *(uint8_t*)0x7fff001feee6 = t382;
    *(uint8_t*)0x7fff001feee5 = t383;
    *(uint8_t*)0x7fff001feee4 = t384;
    *(uint8_t*)0x7fff001feee3 = t385;
    *(uint8_t*)0x7fff001feee2 = t386;
    *(uint8_t*)0x7fff001feee1 = t387;
    *(uint64_t*)0x7fff001feee0 = v7290;

    // 0x180969c01: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf3473ecd215f4e;

    // 0x180969c07: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x1;
    *(uint32_t*)0x7fff001feed8 = 0x1;

    // 0x180969c14: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7eb371dad4257dc0;

    // 0x180969c17: seta byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001feedf = 0x1;

    // 0x180969c2f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7eb371dad4257dbf;

    // 0x180969c36: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8286;

    // 0x180969c7b: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fee67 = 0x23;
    *(uint8_t*)0x7fff001fee66 = 0xd0;
    *(uint8_t*)0x7fff001fee65 = 0x34;
    *(uint8_t*)0x7fff001fee64 = 0x20;
    *(uint8_t*)0x7fff001fee63 = 0x4b;
    *(uint8_t*)0x7fff001fee62 = 0x51;
    *(uint8_t*)0x7fff001fee61 = 0x65;
    *(uint64_t*)0x7fff001fee60 = v8356;

    // 0x180969c8c: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001feda7 = 0x40;
    *(uint8_t*)0x7fff001feda6 = 0x2b;
    *(uint8_t*)0x7fff001feda5 = 0x68;
    *(uint8_t*)0x7fff001feda4 = 0xf6;
    *(uint8_t*)0x7fff001feda3 = 0xe;
    *(uint8_t*)0x7fff001feda2 = 0xcc;
    *(uint8_t*)0x7fff001feda1 = 0x43;
    *(uint64_t*)0x7fff001feda0 = v8379;

    // 0x180969ca2: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fed97 = 0xdc;
    *(uint8_t*)0x7fff001fed96 = 0x10;
    *(uint8_t*)0x7fff001fed95 = 0xac;
    *(uint8_t*)0x7fff001fed94 = 0xe0;
    *(uint8_t*)0x7fff001fed93 = 0xcb;
    *(uint8_t*)0x7fff001fed92 = 0x2c;
    *(uint8_t*)0x7fff001fed91 = 0x6d;
    *(uint64_t*)0x7fff001fed90 = v8406;

    // 0x180969cad: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v8425;

    // 0x180969cc6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fee57 = 0xb1;
    *(uint8_t*)0x7fff001fee56 = 0xf1;
    *(uint8_t*)0x7fff001fee55 = 0x3e;
    *(uint8_t*)0x7fff001fee54 = 0x36;
    *(uint8_t*)0x7fff001fee53 = 0x69;
    *(uint8_t*)0x7fff001fee52 = 0xf1;
    *(uint8_t*)0x7fff001fee51 = 0x66;
    *(uint64_t*)0x7fff001fee50 = v8450;

    // 0x180969cd1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001feed7 = t388;
    *(uint8_t*)0x7fff001feed6 = t389;
    *(uint8_t*)0x7fff001feed5 = t390;
    *(uint8_t*)0x7fff001feed4 = t391;
    *(uint8_t*)0x7fff001feed3 = t392;
    *(uint8_t*)0x7fff001feed2 = t393;
    *(uint8_t*)0x7fff001feed1 = t394;
    *(uint64_t*)0x7fff001feed0 = v8463;

    // 0x180969cd9: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v8476;

    // 0x180969ce7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fedc7 = t395;
    *(uint8_t*)0x7fff001fedc6 = t396;
    *(uint8_t*)0x7fff001fedc5 = t397;
    *(uint8_t*)0x7fff001fedc4 = t398;
    *(uint8_t*)0x7fff001fedc3 = t399;
    *(uint8_t*)0x7fff001fedc2 = t400;
    *(uint8_t*)0x7fff001fedc1 = t401;
    *(uint64_t*)0x7fff001fedc0 = v8489;

    // 0x180969cf5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8502;

    // 0x180969d03: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fedbf = t402;
    *(uint8_t*)0x7fff001fedbe = t403;
    *(uint8_t*)0x7fff001fedbd = t404;
    *(uint8_t*)0x7fff001fedbc = t405;
    *(uint8_t*)0x7fff001fedbb = t406;
    *(uint8_t*)0x7fff001fedba = t407;
    *(uint8_t*)0x7fff001fedb9 = t408;
    *(uint64_t*)0x7fff001fedb8 = v8515;

    // 0x180969d18: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8530;

    // 0x180969d23: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8543;

    // 0x180969d31: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8556;

    // 0x180969d3f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8569;

    // 0x180969d58: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint128_t*)0x7fff001fed70 = 0xffffffffffffffffdc10ace0cb2c6d1c;

    // 0x180969dac: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001fed70 = v8667;

    // 0x180969de0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001feea8 = v8727;

    // 0x180969df5: mov dword ptr [rdi + rdx], eax
    *(uint32_t*)0x7fff001fed70 = 0xc34d6adc;

    // 0x180969e28: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001feeb0 = v8785;

    // 0x180969e71: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0xc3;
    *(uint8_t*)0x7fff001fee02 = 0x4d;
    *(uint8_t*)0x7fff001fee01 = 0x6a;
    *(uint64_t*)0x7fff001fee00 = v8899;

    // 0x180969e88: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fede7 = 0xf5;
    *(uint8_t*)0x7fff001fede6 = 0xe2;
    *(uint8_t*)0x7fff001fede5 = 0x9b;
    *(uint8_t*)0x7fff001fede4 = 0xc2;
    *(uint8_t*)0x7fff001fede3 = 0x22;
    *(uint8_t*)0x7fff001fede2 = 0xc1;
    *(uint8_t*)0x7fff001fede1 = 0x2c;
    *(uint64_t*)0x7fff001fede0 = v8921;

    // 0x180969e9c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fedef = 0x39;
    *(uint8_t*)0x7fff001fedee = 0xdd;
    *(uint8_t*)0x7fff001feded = 0xde;
    *(uint8_t*)0x7fff001fedec = 0xef;
    *(uint8_t*)0x7fff001fedeb = 0xe4;
    *(uint8_t*)0x7fff001fedea = 0x90;
    *(uint8_t*)0x7fff001fede9 = 0x4d;
    *(uint64_t*)0x7fff001fede8 = v8942;

    // 0x180969ea6: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fedf7 = t409;
    *(uint8_t*)0x7fff001fedf6 = t410;
    *(uint8_t*)0x7fff001fedf5 = t411;
    *(uint8_t*)0x7fff001fedf4 = t412;
    *(uint8_t*)0x7fff001fedf3 = t413;
    *(uint8_t*)0x7fff001fedf2 = t414;
    *(uint8_t*)0x7fff001fedf1 = t415;
    *(uint64_t*)0x7fff001fedf0 = v8961;

    // 0x180969eb0: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001feddf = t416;
    *(uint8_t*)0x7fff001fedde = t417;
    *(uint8_t*)0x7fff001feddd = t418;
    *(uint8_t*)0x7fff001feddc = t419;
    *(uint8_t*)0x7fff001feddb = t420;
    *(uint8_t*)0x7fff001fedda = t421;
    *(uint8_t*)0x7fff001fedd9 = t422;
    *(uint64_t*)0x7fff001fedd8 = v8980;

    // 0x180969eba: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x39;
    *(uint8_t*)0x7fff001fedd6 = 0xdd;
    *(uint8_t*)0x7fff001fedd5 = 0xde;
    *(uint8_t*)0x7fff001fedd4 = 0xef;
    *(uint8_t*)0x7fff001fedd3 = 0xe4;
    *(uint8_t*)0x7fff001fedd2 = 0x90;
    *(uint8_t*)0x7fff001fedd1 = 0x4d;
    *(uint64_t*)0x7fff001fedd0 = v8999;

    // 0x180969ec4: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001fee8f = 0xdb;
    *(uint8_t*)0x7fff001fee8e = 0xef;
    *(uint8_t*)0x7fff001fee8d = 0x2c;
    *(uint8_t*)0x7fff001fee8c = 0x60;
    *(uint8_t*)0x7fff001fee8b = 0xc3;
    *(uint8_t*)0x7fff001fee8a = 0x4d;
    *(uint8_t*)0x7fff001fee89 = 0x6a;
    *(uint64_t*)0x7fff001fee88 = v8848;

    // 0x180969eee: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x30;

    // 0x180969f02: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180969f23: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001feec0 = v9161;

    // 0x180969f51: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fee17 = 0x28;
    *(uint8_t*)0x7fff001fee16 = 0x6c;
    *(uint8_t*)0x7fff001fee15 = 0x6c;
    *(uint8_t*)0x7fff001fee14 = 0x96;
    *(uint8_t*)0x7fff001fee13 = 0x70;
    *(uint8_t*)0x7fff001fee12 = 0x78;
    *(uint8_t*)0x7fff001fee11 = 0x90;
    *(uint64_t*)0x7fff001fee10 = v9222;

    // 0x180969f7c: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001feecf = 0x24;
    *(uint8_t*)0x7fff001feece = 0x11;
    *(uint8_t*)0x7fff001feecd = 0x53;
    *(uint8_t*)0x7fff001feecc = 0x9e;
    *(uint8_t*)0x7fff001feecb = 0x3c;
    *(uint8_t*)0x7fff001feeca = 0xd2;
    *(uint8_t*)0x7fff001feec9 = 0x82;
    *(uint64_t*)0x7fff001feec8 = v9276;

    // 0x180969f8a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001feeb8 = v9303;

    // 0x18096a082: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fedff = 0x1f;
    *(uint8_t*)0x7fff001fedfe = 0xc8;
    *(uint8_t*)0x7fff001fedfd = 0x4b;
    *(uint8_t*)0x7fff001fedfc = 0x8;
    *(uint8_t*)0x7fff001fedfb = 0xe4;
    *(uint8_t*)0x7fff001fedfa = 0xed;
    *(uint8_t*)0x7fff001fedf9 = 0x60;
    *(uint64_t*)0x7fff001fedf8 = v9581;

    // 0x18096a096: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fee77 = 0x78;
    *(uint8_t*)0x7fff001fee76 = 0xa6;
    *(uint8_t*)0x7fff001fee75 = 0xe9;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x7a;
    *(uint8_t*)0x7fff001fee72 = 0xaf;
    *(uint8_t*)0x7fff001fee71 = 0xf;
    *(uint64_t*)0x7fff001fee70 = v9601;

    // 0x18096a0db: cmp r9, rax
    *(bytes<0>*)<sym> = 0x75b48a9fed554a31;

    // 0x18096a0e8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v9708;

    // 0x18096a0fc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbed1be8dfdf13028;

    // 0x18096a1ec: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001feea7 = 0xfd;
    *(uint8_t*)0x7fff001feea6 = 0x71;
    *(uint8_t*)0x7fff001feea5 = 0xf1;
    *(uint8_t*)0x7fff001feea4 = 0x51;
    *(uint8_t*)0x7fff001feea3 = 0x75;
    *(uint8_t*)0x7fff001feea2 = 0x46;
    *(uint8_t*)0x7fff001feea1 = 0x86;
    *(uint64_t*)0x7fff001feea0 = v8216;

    // 0x18096a1f7: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fee98 = v10030;

    // 0x18096a217: and ecx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x18096a21c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee87 = t424;
    *(uint8_t*)0x7fff001fee86 = t425;
    *(uint8_t*)0x7fff001fee85 = t426;
    *(uint8_t*)0x7fff001fee84 = t427;
    *(uint8_t*)0x7fff001fee83 = t428;
    *(uint8_t*)0x7fff001fee82 = t429;
    *(uint8_t*)0x7fff001fee81 = t430;
    *(uint64_t*)0x7fff001fee80 = v10069;

    // 0x18096a24f: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fee0f = t431;
    *(uint8_t*)0x7fff001fee0e = t432;
    *(uint8_t*)0x7fff001fee0d = t433;
    *(uint8_t*)0x7fff001fee0c = t434;
    *(uint8_t*)0x7fff001fee0b = t435;
    *(uint8_t*)0x7fff001fee0a = t436;
    *(uint8_t*)0x7fff001fee09 = t437;
    *(uint64_t*)0x7fff001fee08 = v10140;

    // 0x18096a2e2: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xee;
    *(uint64_t*)0x7fff001fee28 = v8214;

    // 0x18096a2fc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10342;

    // 0x18096a319: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x793dfab2e2da4c88;

    // 0x18096a323: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10385;

    // 0x18096a366: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa41cf89d5e666b9f;

    // 0x18096a36d: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001feede = 0x0;

    // 0x18096a3b8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1ec86c4de343b995;

    // 0x18096a3c1: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint32_t*)0x7fff001fee94 = 0x0;

    // 0x18096a3f6: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v10340;

    // 0x18096a403: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fee47 = t445;
    *(uint8_t*)0x7fff001fee46 = t446;
    *(uint8_t*)0x7fff001fee45 = t447;
    *(uint8_t*)0x7fff001fee44 = t448;
    *(uint8_t*)0x7fff001fee43 = t449;
    *(uint8_t*)0x7fff001fee42 = t450;
    *(uint8_t*)0x7fff001fee41 = t451;
    *(uint64_t*)0x7fff001fee40 = v10359;

    // 0x18096a47c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v10796;

    // 0x18096a4a8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v10849;

    // 0x18096a4c0: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb69f7f3e7cc0112a;

    // 0x18096a4cf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001feec7 = 0xdb;
    *(uint8_t*)0x7fff001feec6 = 0xef;
    *(uint8_t*)0x7fff001feec5 = 0x2c;
    *(uint8_t*)0x7fff001feec4 = 0x60;
    *(uint8_t*)0x7fff001feec3 = 0xc3;
    *(uint8_t*)0x7fff001feec2 = 0x4d;
    *(uint8_t*)0x7fff001feec1 = 0x6a;
    *(uint64_t*)0x7fff001feec0 = v10887;

    // 0x18096a515: mov qword ptr [rcx + r15], r13
    *(uint64_t*)0x7fff001fed70 = v10948;

    // 0x18096a52f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x39c618726a3cdb04;

    // 0x18096a536: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v10998;

    // 0x18096a571: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001fed77 = 0x78;
    *(uint8_t*)0x7fff001fed76 = 0xa6;
    *(uint8_t*)0x7fff001fed75 = 0xe9;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x7a;
    *(uint8_t*)0x7fff001fed72 = 0xaf;
    *(uint8_t*)0x7fff001fed71 = 0xf;
    *(uint64_t*)0x7fff001fed70 = v11053;

    // 0x18096a591: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2c372686e833b664;

    // 0x18096a60c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001feebf = t452;
    *(uint8_t*)0x7fff001feebe = t453;
    *(uint8_t*)0x7fff001feebd = t454;
    *(uint8_t*)0x7fff001feebc = t455;
    *(uint8_t*)0x7fff001feebb = t456;
    *(uint8_t*)0x7fff001feeba = t457;
    *(uint8_t*)0x7fff001feeb9 = t458;
    *(uint64_t*)0x7fff001feeb8 = v11256;

    // 0x18096a63a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v11331;

    // 0x18096a660: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001feed7 = t459;
    *(uint8_t*)0x7fff001feed6 = t460;
    *(uint8_t*)0x7fff001feed5 = t461;
    *(uint8_t*)0x7fff001feed4 = t462;
    *(uint8_t*)0x7fff001feed3 = t463;
    *(uint8_t*)0x7fff001feed2 = t464;
    *(uint8_t*)0x7fff001feed1 = t465;
    *(uint64_t*)0x7fff001feed0 = v11380;

    // 0x18096a756: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee9f = t466;
    *(uint8_t*)0x7fff001fee9e = t467;
    *(uint8_t*)0x7fff001fee9d = t468;
    *(uint8_t*)0x7fff001fee9c = t469;
    *(uint8_t*)0x7fff001fee9b = t470;
    *(uint8_t*)0x7fff001fee9a = t471;
    *(uint8_t*)0x7fff001fee99 = t472;
    *(uint64_t*)0x7fff001fee98 = v11662;

    // 0x18096a779: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001feeff = t473;
    *(uint8_t*)0x7fff001feefe = t474;
    *(uint8_t*)0x7fff001feefd = t475;
    *(uint8_t*)0x7fff001feefc = t476;
    *(uint8_t*)0x7fff001feefb = t477;
    *(uint8_t*)0x7fff001feefa = t478;
    *(uint8_t*)0x7fff001feef9 = t479;
    *(uint64_t*)0x7fff001feef8 = v11264;

    // 0x18096a781: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
    *(uint64_t*)0x7fff001fef30 = v11722;

    // 0x18096a7db: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001fef77 = t487;
    *(uint8_t*)0x7fff001fef76 = t488;
    *(uint8_t*)0x7fff001fef75 = t489;
    *(uint8_t*)0x7fff001fef74 = t490;
    *(uint8_t*)0x7fff001fef73 = t491;
    *(uint8_t*)0x7fff001fef72 = t492;
    *(uint8_t*)0x7fff001fef71 = t493;
    *(uint64_t*)0x7fff001fef70 = v11835;

    // 0x18096a82f: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001fef7f = t494;
    *(uint8_t*)0x7fff001fef7e = t495;
    *(uint8_t*)0x7fff001fef7d = t496;
    *(uint8_t*)0x7fff001fef7c = t497;
    *(uint8_t*)0x7fff001fef7b = t498;
    *(uint8_t*)0x7fff001fef7a = t499;
    *(uint8_t*)0x7fff001fef79 = t500;
    *(uint64_t*)0x7fff001fef78 = v11956;

    // 0x18096a85c: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001fef9f = t501;
    *(uint8_t*)0x7fff001fef9e = t502;
    *(uint8_t*)0x7fff001fef9d = t503;
    *(uint8_t*)0x7fff001fef9c = t504;
    *(uint8_t*)0x7fff001fef9b = t505;
    *(uint8_t*)0x7fff001fef9a = t506;
    *(uint8_t*)0x7fff001fef99 = t507;
    *(uint64_t*)0x7fff001fef98 = v12017;

    // 0x18096a879: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fefc7 = t508;
    *(uint8_t*)0x7fff001fefc6 = t509;
    *(uint8_t*)0x7fff001fefc5 = t510;
    *(uint8_t*)0x7fff001fefc4 = t511;
    *(uint8_t*)0x7fff001fefc3 = t512;
    *(uint8_t*)0x7fff001fefc2 = t513;
    *(uint8_t*)0x7fff001fefc1 = t514;
    *(uint64_t*)0x7fff001fefc0 = v12052;

    // 0x18096a933: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v12095;

    // 0x18096a93b: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v12272;

    // 0x18096a943: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v12264;

    // 0x18096a960: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v12329;

    // 0x18096a982: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff097 = 0x88;
    *(uint8_t*)0x7fff001ff096 = 0xef;
    *(uint8_t*)0x7fff001ff095 = 0xcd;
    *(uint8_t*)0x7fff001ff094 = 0xfd;
    *(uint8_t*)0x7fff001ff093 = 0x53;
    *(uint8_t*)0x7fff001ff092 = 0xb7;
    *(uint8_t*)0x7fff001ff091 = 0x39;
    *(uint64_t*)0x7fff001ff090 = v12359;

    // 0x18096a9c1: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff09f = t515;
    *(uint8_t*)0x7fff001ff09e = t516;
    *(uint8_t*)0x7fff001ff09d = t517;
    *(uint8_t*)0x7fff001ff09c = t518;
    *(uint8_t*)0x7fff001ff09b = t519;
    *(uint8_t*)0x7fff001ff09a = t520;
    *(uint8_t*)0x7fff001ff099 = t521;
    *(uint64_t*)0x7fff001ff098 = v12414;

    // 0x1803f54db: call 0x180390039
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x80;
    *(uint8_t*)0x7fff001feef2 = 0x3f;
    *(uint8_t*)0x7fff001feef1 = 0x54;
    *(uint64_t*)0x7fff001feef0 = 0x1803f54e0;
```
