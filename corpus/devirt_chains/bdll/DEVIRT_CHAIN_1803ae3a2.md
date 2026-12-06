# Devirtualized pseudocode — chain bdll_1803ae3a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ae3a2` |
| seed | `0x974f8d049053f63d` |
| insns_emulated | `3978` |
| expected_insns | `1513` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x37cd79789aa9edb4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1456 |
| raw mem_writes | 6170 |
| stmts after lifting | 3008 |
| constant-only writes before fold | 1783 |
| constant-only writes after fold  | 1783 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 1076 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x37cd79789aa9db5a
   rcx = 0x5835a1d3a6ea00ce
   rdx = 0x9c39b314798f2a34
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x37cd79789aa9edb6
```

## CSE common sub-expressions

```
    t1 = (v2809 * v2794)
    t2 = (v2848 * v2794)
    t3 = (v2850 + v2854)
    t4 = zext<?>(v2881)
    t5 = zext<?>(v2884)
    t6 = zext<?>(v2899)
    t7 = zext<?>(v2902)
    t8 = (v2910 >> 0x1d)
    t9 = zext<?>(v2921)
   t10 = zext<?>(v2926)
   t11 = concat(0x0, ((v2943 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v2951)
   t13 = (v2967 << 0x1d)
   t14 = (v2903 | v2969)
   t15 = (v2983 >> 0x3a)
   t16 = concat(extract<63:8>(v2912), ((v2999 == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, (((v2943 == 1) ? 0x1 : 0x0) & ((v2999 == 1) ? 0x1 : 0x0)))
   t18 = concat(0x0, ((((v2943 == 1) ? 0x1 : 0x0) & ((v2999 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2987)))
   t19 = zext<?>(v3019)
   t20 = (v3020 << 0x3a)
   t21 = (v2976 & v3029)
   t22 = (v3031 | v3022)
   t23 = (v3056 >> 0x26)
   t24 = (0x10 + v2794)
   t25 = (v3065 & v3067)
   t26 = zext<?>(v3084)
   t27 = (v3085 << 0x26)
   t28 = (v3093 | v3069)
   t29 = (v3100 - v3038)
   t30 = zext<?>(v3130)
   t31 = zext<?>(v3146)
   t32 = zext<?>(v3162)
   t33 = zext<?>(v3165)
   t34 = (v3166 << 0x1d)
   t35 = (v3147 | v3176)
   t36 = zext<?>(v3190)
   t37 = concat(extract<63:8>(v2987), (extract<7:0>(v2987) + zext<?>(v3200)))
   t38 = zext<?>(v3215)
   t39 = (v3216 << 0x3a)
   t40 = (v3183 & v3029)
   t41 = (v3225 | v3218)
   t42 = (v4015 - v3232)
   t43 = (v3761 - v3232)
   t44 = (v4149 + v4145)
   t45 = (v3232 + v4025)
   t46 = (v4157 - v4025)
   t47 = (v4181 + v4173)
   t48 = (v7319 - v7307)
   t49 = (v7347 + v7311)
   t50 = zext<?>(v7954)
   t51 = zext<?>(v7962)
   t52 = zext<?>(v7967)
   t53 = zext<?>(v7988)
   t54 = zext<?>(v7996)
   t55 = zext<?>(v8006)
   t56 = concat(0x0, (((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, (((~(v8056) & ~(v8060)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v8068)
   t59 = zext<?>(v8079)
   t60 = zext<?>(v8088)
   t61 = (v8089 << 0x1d)
   t62 = (v7997 | v8099)
   t63 = zext<?>(v8115)
   t64 = zext<?>(v8123)
   t65 = concat(extract<63:8>(v8099), (((~(v8133) & ~(v8137)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v8141)
   t67 = concat(extract<63:8>(v8142), ((v8155 == 1) ? 0x1 : 0x0))
   t68 = concat(0x0, ((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) & ((v8155 == 1) ? 0x1 : 0x0)))
   t69 = concat(0x0, (((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) & ((v8155 == 1) ? 0x1 : 0x0)) | (((~(v8133) & ~(v8137)) == 1) ? 0x1 : 0x0)))
   t70 = concat(extract<63:8>(v8116), (((~(v8175) & ~(v8179)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v8183)
   t72 = zext<?>(v8192)
   t73 = concat(extract<63:8>(v8124), ((v8206 == 1) ? 0x1 : 0x0))
   t74 = concat(0x0, ((((~(v8056) & ~(v8060)) == 1) ? 0x1 : 0x0) & ((v8206 == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, (((((~(v8056) & ~(v8060)) == 1) ? 0x1 : 0x0) & ((v8206 == 1) ? 0x1 : 0x0)) | (((~(v8175) & ~(v8179)) == 1) ? 0x1 : 0x0)))
   t76 = concat(0x0, ((((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) & ((v8155 == 1) ? 0x1 : 0x0)) | (((~(v8133) & ~(v8137)) == 1) ? 0x1 : 0x0)) - (((((~(v8056) & ~(v8060)) == 1) ? 0x1 : 0x0) & ((v8206 == 1) ? 0x1 : 0x0)) | (((~(v8175) & ~(v8179)) == 1) ? 0x1 : 0x0))))
   t77 = zext<?>(v8241)
   t78 = (v8242 << 0x3a)
   t79 = (v8106 & v8251)
   t80 = (v8260 + v8244)
   t81 = (v8282 * v8284)
   t82 = (v8290 - v8278)
   t83 = -(v8278)
   t84 = (v8546 - v8278)
   t85 = (v8570 - v8432)
   t86 = (v8578 - v8432)
   t87 = (v8586 + v8432)
   t88 = (v8602 - v8620)
   t89 = (v8610 + v8620)
   t90 = (v8632 + v8640)
   t91 = (v8652 * v8654)
   t92 = (v8664 * v8660)
   t93 = (v8656 + v8666)
   t94 = (v8690 + v8682)
   t95 = (v8682 + v8654)
   t96 = (v8708 * v8662)
   t97 = (v8725 * v8662)
   t98 = (v8757 + v8765)
   t99 = (v8692 - v8765)
  t100 = (v8700 - v8765)
  t101 = (v8769 + v8793)
  t102 = (v8785 - v8793)
  t103 = (v9035 * v3304)
  t104 = (v9037 - v9041)
  t105 = (v9304 & v9306)
  t106 = (v9308 * 0x2)
  t107 = (v9296 + v9306)
  t108 = (v9326 - v9324)
  t109 = (v9338 >> 0x25)
  t110 = zext<?>(v9367)
  t111 = (v9407 & v9409)
  t112 = (v9328 & v9409)
  t113 = (v9425 >> 0x26)
  t114 = zext<?>(v9449)
  t115 = (v9330 & v9409)
  t116 = zext<?>(v9473)
  t117 = (v9474 << 0x26)
  t118 = (v9482 | v9458)
  t119 = (v9496 - v9498)
  t120 = (v9516 - v9498)
  t121 = (v9508 - v9383)
  t122 = (v9526 - v9383)
  t123 = (v9542 - v9403)
  t124 = (v9550 - v9403)
  t125 = (v9574 - v9590)
  t126 = (v9306 - v9489)
  t127 = (v9806 + v9712)
  t128 = (v9854 >> 0x9)
  t129 = (v9887 - v9881)
  t130 = -(v9881)
  t131 = (v9990 - v9963)
  t132 = (v10026 - v9963)
  t133 = (v9895 - v10042)
  t134 = (v10050 + v10042)
  t135 = (v10034 - v10006)
  t136 = (v10058 - v10006)
  t137 = (v10066 + v10006)
  t138 = (v10082 - v10098)
  t139 = (v10090 + v10098)
  t140 = (v10145 * v10147)
  t141 = (v10149 - v10153)
  t142 = (v10147 - v10153)
  t143 = (v10167 - v10163)
  t144 = (v10185 + v10163)
  t145 = (v10189 + v10153)
  t146 = (v10346 - v9856)
  t147 = (v10360 - v9856)
  t148 = (v10382 + v9856)
  t149 = (v10932 * v10930)
  t150 = (v10938 >> 0x20)
  t151 = (v10947 >> 0x3c)
  t152 = (v10940 >> (zext<64>(extract<7:0>(v10949)) & 0x3f))
  t153 = (v10956 ^ v10934)
  t154 = (v10963 * v10930)
  t155 = (v10970 ^ v10772)
  t156 = (v10998 * v10974)
  t157 = (v11004 ^ v10772)
  t158 = (v11006 ^ v11000)
  t159 = (v11020 * v10974)
  t160 = (v11026 ^ v11022)
  t161 = (v10974 * v10928)
  t162 = (v11065 - v11061)
  t163 = extract<63:56>(v2059)
  t164 = extract<55:48>(v2059)
  t165 = extract<47:40>(v2059)
  t166 = extract<39:32>(v2059)
  t167 = extract<31:24>(v2059)
  t168 = extract<23:16>(v2059)
  t169 = extract<15:8>(v2059)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2247)
  t220 = extract<55:48>(v2247)
  t221 = extract<47:40>(v2247)
  t222 = extract<39:32>(v2247)
  t223 = extract<31:24>(v2247)
  t224 = extract<23:16>(v2247)
  t225 = extract<15:8>(v2247)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<31:0>(v2811)
  t248 = (v2881 & 0x1fffffff)
  t249 = extract<31:24>(v2884)
  t250 = extract<23:16>(v2884)
  t251 = extract<15:8>(v2884)
  t252 = extract<31:0>((0x18 + v2811))
  t253 = (v2899 & 0x1fffffff)
  t254 = extract<31:0>(v2914)
  t255 = (v2921 & 0x1fffffff)
  t256 = (v2902 - 0x18)
  t257 = extract<31:0>((v2949 + v2924))
  t258 = extract<63:56>(v2924)
  t259 = extract<55:48>(v2924)
  t260 = extract<47:40>(v2924)
  t261 = extract<39:32>(v2924)
  t262 = extract<31:24>(v2924)
  t263 = extract<23:16>(v2924)
  t264 = extract<15:8>(v2924)
  t265 = (v2951 & 0x1fffffff)
  t266 = ((((v2943 == 1) ? 0x1 : 0x0) & ((v2999 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2987))
  t267 = zext<?>(v3018)
  t268 = extract<63:56>(v2794)
  t269 = extract<55:48>(v2794)
  t270 = extract<47:40>(v2794)
  t271 = extract<39:32>(v2794)
  t272 = extract<31:24>(v2794)
  t273 = extract<23:16>(v2794)
  t274 = extract<15:8>(v2794)
  t275 = (v3069 - 0x10)
  t276 = (extract<31:0>(v3058) + zext<?>(v3078))
  t277 = extract<63:56>(v3038)
  t278 = extract<55:48>(v3038)
  t279 = extract<47:40>(v3038)
  t280 = extract<39:32>(v3038)
  t281 = extract<31:24>(v3038)
  t282 = extract<23:16>(v3038)
  t283 = extract<15:8>(v3038)
  t284 = extract<31:0>((0x28 + v2985))
  t285 = extract<63:56>(v2985)
  t286 = extract<55:48>(v2985)
  t287 = extract<47:40>(v2985)
  t288 = extract<39:32>(v2985)
  t289 = extract<31:24>(v2985)
  t290 = extract<23:16>(v2985)
  t291 = extract<15:8>(v2985)
  t292 = (v3130 & 0x1fffffff)
  t293 = (v3146 - v2884)
  t294 = extract<31:0>(v2954)
  t295 = (v3162 + zext<?>(v3156))
  t296 = (v3165 & 0x1fffffff)
  t297 = (v3190 - v2926)
  t298 = (extract<7:0>(v2987) + zext<?>(v3200))
  t299 = zext<?>(v3214)
  t300 = extract<63:56>(v3252)
  t301 = extract<55:48>(v3252)
  t302 = extract<47:40>(v3252)
  t303 = extract<39:32>(v3252)
  t304 = extract<31:24>(v3252)
  t305 = extract<23:16>(v3252)
  t306 = extract<15:8>(v3252)
  t307 = extract<63:56>(v3265)
  t308 = extract<55:48>(v3265)
  t309 = extract<47:40>(v3265)
  t310 = extract<39:32>(v3265)
  t311 = extract<31:24>(v3265)
  t312 = extract<23:16>(v3265)
  t313 = extract<15:8>(v3265)
  t314 = extract<63:56>(v3291)
  t315 = extract<55:48>(v3291)
  t316 = extract<47:40>(v3291)
  t317 = extract<39:32>(v3291)
  t318 = extract<31:24>(v3291)
  t319 = extract<23:16>(v3291)
  t320 = extract<15:8>(v3291)
  t321 = extract<63:56>(v3304)
  t322 = extract<55:48>(v3304)
  t323 = extract<47:40>(v3304)
  t324 = extract<39:32>(v3304)
  t325 = extract<31:24>(v3304)
  t326 = extract<23:16>(v3304)
  t327 = extract<15:8>(v3304)
  t328 = extract<63:56>(v3317)
  t329 = extract<55:48>(v3317)
  t330 = extract<47:40>(v3317)
  t331 = extract<39:32>(v3317)
  t332 = extract<31:24>(v3317)
  t333 = extract<23:16>(v3317)
  t334 = extract<15:8>(v3317)
  t335 = extract<63:56>(v3330)
  t336 = extract<55:48>(v3330)
  t337 = extract<47:40>(v3330)
  t338 = extract<39:32>(v3330)
  t339 = extract<31:24>(v3330)
  t340 = extract<23:16>(v3330)
  t341 = extract<15:8>(v3330)
  t342 = extract<63:56>(v3356)
  t343 = extract<55:48>(v3356)
  t344 = extract<47:40>(v3356)
  t345 = extract<39:32>(v3356)
  t346 = extract<31:24>(v3356)
  t347 = extract<23:16>(v3356)
  t348 = extract<15:8>(v3356)
  t349 = extract<63:56>(v3369)
  t350 = extract<55:48>(v3369)
  t351 = extract<47:40>(v3369)
  t352 = extract<39:32>(v3369)
  t353 = extract<31:24>(v3369)
  t354 = extract<23:16>(v3369)
  t355 = extract<15:8>(v3369)
  t356 = extract<63:56>(v7351)
  t357 = extract<55:48>(v7351)
  t358 = extract<47:40>(v7351)
  t359 = extract<39:32>(v7351)
  t360 = extract<31:24>(v7351)
  t361 = extract<23:16>(v7351)
  t362 = extract<15:8>(v7351)
  t363 = (0x1ff | extract<31:0>(v7952))
  t364 = extract<31:0>((v7942 + v7952))
  t365 = (v7962 - v7954)
  t366 = (v7962 & 0x1fffffff)
  t367 = (v7967 & 0x1fffffff)
  t368 = (extract<31:0>(v8004) & 0x7)
  t369 = (v2884 - v7988)
  t370 = (v7996 - v7988)
  t371 = (v8006 + extract<31:0>(v8045))
  t372 = (v8068 - v8006)
  t373 = (v8079 - extract<31:0>(v8062))
  t374 = (v8068 & 0x1fffffff)
  t375 = (v8088 & 0x1fffffff)
  t376 = (v8006 - v8115)
  t377 = extract<31:0>(v8045)
  t378 = (v8141 & 0x1fffffff)
  t379 = (v8123 - v8115)
  t380 = (v8006 + extract<31:0>(v8062))
  t381 = -(v8183)
  t382 = (v8192 & 0x1fffffff)
  t383 = ((((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) & ((v8155 == 1) ? 0x1 : 0x0)) | (((~(v8133) & ~(v8137)) == 1) ? 0x1 : 0x0)) - (((((~(v8056) & ~(v8060)) == 1) ? 0x1 : 0x0) & ((v8206 == 1) ? 0x1 : 0x0)) | (((~(v8175) & ~(v8179)) == 1) ? 0x1 : 0x0)))
  t384 = zext<?>(v8240)
  t385 = extract<63:56>(v8710)
  t386 = extract<55:48>(v8710)
  t387 = extract<47:40>(v8710)
  t388 = extract<39:32>(v8710)
  t389 = extract<31:24>(v8710)
  t390 = extract<23:16>(v8710)
  t391 = extract<15:8>(v8710)
  t392 = extract<63:56>(v8732)
  t393 = extract<55:48>(v8732)
  t394 = extract<47:40>(v8732)
  t395 = extract<39:32>(v8732)
  t396 = extract<31:24>(v8732)
  t397 = extract<23:16>(v8732)
  t398 = extract<15:8>(v8732)
  t399 = extract<63:56>(v8817)
  t400 = extract<55:48>(v8817)
  t401 = extract<47:40>(v8817)
  t402 = extract<39:32>(v8817)
  t403 = extract<31:24>(v8817)
  t404 = extract<23:16>(v8817)
  t405 = extract<15:8>(v8817)
  t406 = (extract<31:0>(v9340) & 0x5de1121)
  t407 = (v9418 - v9411)
  t408 = ((0x2ef0890 + extract<31:0>(v9427)) + zext<?>(v9443))
  t409 = (v9418 - v9458)
  t410 = (v9449 - (v9367 + zext<?>(v9467)))
  t411 = extract<63:56>(v9681)
  t412 = extract<55:48>(v9681)
  t413 = extract<47:40>(v9681)
  t414 = extract<39:32>(v9681)
  t415 = extract<31:24>(v9681)
  t416 = extract<23:16>(v9681)
  t417 = extract<15:8>(v9681)
  t418 = extract<63:56>(v10243)
  t419 = extract<55:48>(v10243)
  t420 = extract<47:40>(v10243)
  t421 = extract<39:32>(v10243)
  t422 = extract<31:24>(v10243)
  t423 = extract<23:16>(v10243)
  t424 = extract<15:8>(v10243)
  t425 = extract<63:56>(v8644)
  t426 = extract<55:48>(v8644)
  t427 = extract<47:40>(v8644)
  t428 = extract<39:32>(v8644)
  t429 = extract<31:24>(v8644)
  t430 = extract<23:16>(v8644)
  t431 = extract<15:8>(v8644)
  t432 = extract<63:56>(v10267)
  t433 = extract<55:48>(v10267)
  t434 = extract<47:40>(v10267)
  t435 = extract<39:32>(v10267)
  t436 = extract<31:24>(v10267)
  t437 = extract<23:16>(v10267)
  t438 = extract<15:8>(v10267)
  t439 = extract<63:56>(v9616)
  t440 = extract<55:48>(v9616)
  t441 = extract<47:40>(v9616)
  t442 = extract<39:32>(v9616)
  t443 = extract<31:24>(v9616)
  t444 = extract<23:16>(v9616)
  t445 = extract<15:8>(v9616)
  t446 = extract<63:56>(v10291)
  t447 = extract<55:48>(v10291)
  t448 = extract<47:40>(v10291)
  t449 = extract<39:32>(v10291)
  t450 = extract<31:24>(v10291)
  t451 = extract<23:16>(v10291)
  t452 = extract<15:8>(v10291)
  t453 = extract<63:56>(v9810)
  t454 = extract<55:48>(v9810)
  t455 = extract<47:40>(v9810)
  t456 = extract<39:32>(v9810)
  t457 = extract<31:24>(v9810)
  t458 = extract<23:16>(v9810)
  t459 = extract<15:8>(v9810)
  t460 = extract<63:56>(v10124)
  t461 = extract<55:48>(v10124)
  t462 = extract<47:40>(v10124)
  t463 = extract<39:32>(v10124)
  t464 = extract<31:24>(v10124)
  t465 = extract<23:16>(v10124)
  t466 = extract<15:8>(v10124)
  t467 = extract<63:56>(v10197)
  t468 = extract<55:48>(v10197)
  t469 = extract<47:40>(v10197)
  t470 = extract<39:32>(v10197)
  t471 = extract<31:24>(v10197)
  t472 = extract<23:16>(v10197)
  t473 = extract<15:8>(v10197)
  t474 = extract<63:56>(v10390)
  t475 = extract<55:48>(v10390)
  t476 = extract<47:40>(v10390)
  t477 = extract<39:32>(v10390)
  t478 = extract<31:24>(v10390)
  t479 = extract<23:16>(v10390)
  t480 = extract<15:8>(v10390)
  t481 = extract<63:56>(v10778)
  t482 = extract<55:48>(v10778)
  t483 = extract<47:40>(v10778)
  t484 = extract<39:32>(v10778)
  t485 = extract<31:24>(v10778)
  t486 = extract<23:16>(v10778)
  t487 = extract<15:8>(v10778)
  t488 = extract<63:56>(v10782)
  t489 = extract<55:48>(v10782)
  t490 = extract<47:40>(v10782)
  t491 = extract<39:32>(v10782)
  t492 = extract<31:24>(v10782)
  t493 = extract<23:16>(v10782)
  t494 = extract<15:8>(v10782)
  t495 = extract<63:56>(v10802)
  t496 = extract<55:48>(v10802)
  t497 = extract<47:40>(v10802)
  t498 = extract<39:32>(v10802)
  t499 = extract<31:24>(v10802)
  t500 = extract<23:16>(v10802)
  t501 = extract<15:8>(v10802)
  t502 = extract<63:56>(v10798)
  t503 = extract<55:48>(v10798)
  t504 = extract<47:40>(v10798)
  t505 = extract<39:32>(v10798)
  t506 = extract<31:24>(v10798)
  t507 = extract<23:16>(v10798)
  t508 = extract<15:8>(v10798)
  t509 = extract<63:56>(v10756)
  t510 = extract<55:48>(v10756)
  t511 = extract<47:40>(v10756)
  t512 = extract<39:32>(v10756)
  t513 = extract<31:24>(v10756)
  t514 = extract<23:16>(v10756)
  t515 = extract<15:8>(v10756)
  t516 = extract<63:56>(v10790)
  t517 = extract<55:48>(v10790)
  t518 = extract<47:40>(v10790)
  t519 = extract<39:32>(v10790)
  t520 = extract<31:24>(v10790)
  t521 = extract<23:16>(v10790)
  t522 = extract<15:8>(v10790)
  t523 = extract<7:0>(v11067)
  t524 = (0x2 * extract<7:0>(v11067))
  t525 = (0x3 * extract<7:0>(v11067))
  t526 = (0x4 * extract<7:0>(v11067))
  t527 = (0x5 * extract<7:0>(v11067))
  t528 = (0x6 * extract<7:0>(v11067))
  t529 = (0x7 * extract<7:0>(v11067))
  t530 = (0x8 * extract<7:0>(v11067))
  t531 = (0x9 * extract<7:0>(v11067))
  t532 = (0xa * extract<7:0>(v11067))
  t533 = (0xb * extract<7:0>(v11067))
  t534 = (0xc * extract<7:0>(v11067))
  t535 = (0xd * extract<7:0>(v11067))
  t536 = (0xe * extract<7:0>(v11067))
  t537 = (0xf * extract<7:0>(v11067))
  t538 = (0x10 * extract<7:0>(v11067))
  t539 = (0x11 * extract<7:0>(v11067))
  t540 = (0x12 * extract<7:0>(v11067))
  t541 = (0x13 * extract<7:0>(v11067))
  t542 = (0x14 * extract<7:0>(v11067))
  t543 = (0x15 * extract<7:0>(v11067))
  t544 = (0x16 * extract<7:0>(v11067))
  t545 = (0x17 * extract<7:0>(v11067))
  t546 = (0x18 * extract<7:0>(v11067))
  t547 = (0x19 * extract<7:0>(v11067))
  t548 = (0x1a * extract<7:0>(v11067))
  t549 = (0x1b * extract<7:0>(v11067))
  t550 = (0x1c * extract<7:0>(v11067))
  t551 = (0x1d * extract<7:0>(v11067))
  t552 = (0x1e * extract<7:0>(v11067))
  t553 = (0x1f * extract<7:0>(v11067))
  t554 = (0x20 * extract<7:0>(v11067))
  t555 = (0x21 * extract<7:0>(v11067))
  t556 = (0x22 * extract<7:0>(v11067))
  t557 = (0x23 * extract<7:0>(v11067))
  t558 = (0x24 * extract<7:0>(v11067))
  t559 = (0x25 * extract<7:0>(v11067))
  t560 = (0x26 * extract<7:0>(v11067))
  t561 = (0x27 * extract<7:0>(v11067))
  t562 = (0x28 * extract<7:0>(v11067))
  t563 = (0x29 * extract<7:0>(v11067))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1817775b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810ac7ac: mov rbp, rsp
    rbp = v2770;

    // 0x1810ac7b6: mov r13, r12
    r13 = v2673;

    // 0x1810ac7b9: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1810ac7c1: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1810ac7d7: imul rdx, r8
    rdx = t1;

    // 0x1810ac80a: imul rcx, r8
    rcx = t2;

    // 0x1810ac815: add rcx, rax
    rcx = t3;

    // 0x1810ac818: imul rcx, r10
    rcx = v2856;

    // 0x1810ac825: mov r11d, edx
    r11 = t4;

    // 0x1810ac828: and r11d, esi
    r11 = t5;

    // 0x1810ac832: lea r9d, [rdx + 0x18]
    r9 = t6;

    // 0x1810ac836: and r9d, esi
    r9 = t7;

    // 0x1810ac839: mov rax, rdx
    rax = v2811;

    // 0x1810ac83c: mov rbx, rdx
    rbx = v2811;

    // 0x1810ac83f: shr rax, 0x1d
    rax = t8;

    // 0x1810ac843: mov edx, eax
    rdx = t9;

    // 0x1810ac845: mov rdi, rax
    rdi = v2914;

    // 0x1810ac848: and edx, esi
    rdx = t10;

    // 0x1810ac850: setb al
    rax = t11;

    // 0x1810ac853: lea esi, [rax + rdi]
    rsi = t12;

    // 0x1810ac856: mov r14, rdi
    r14 = v2924;

    // 0x1810ac860: mov rdi, rsi
    rdi = v2952;

    // 0x1810ac863: shl rdi, 0x1d
    rdi = t13;

    // 0x1810ac867: or r9, rdi
    r9 = t14;

    // 0x1810ac86a: mov rdi, rbx
    rdi = v2912;

    // 0x1810ac86d: mov r15, rbx
    r15 = v2912;

    // 0x1810ac870: shr rdi, 0x3a
    rdi = t15;

    // 0x1810ac87a: sete bl
    rbx = t16;

    // 0x1810ac87d: and al, bl
    rax = t17;

    // 0x1810ac87f: add al, dil
    rax = t18;

    // 0x1810ac882: movzx eax, al
    rax = t19;

    // 0x1810ac885: shl rax, 0x3a
    rax = t20;

    // 0x1810ac893: and r9, r12
    r9 = t21;

    // 0x1810ac896: or r9, rax
    r9 = t22;

    // 0x1810ac8a0: mov rsi, r8
    rsi = v2794;

    // 0x1810ac8a3: shr rsi, 0x26
    rsi = t23;

    // 0x1810ac8a7: lea rax, [r8 + 0x10]
    rax = t24;

    // 0x1810ac8b5: and rax, r8
    rax = t25;

    // 0x1810ac8bc: adc esi, 0
    rsi = t26;

    // 0x1810ac8bf: shl rsi, 0x26
    rsi = t27;

    // 0x1810ac8c3: or rsi, rax
    rsi = t28;

    // 0x1810ac8c6: sub rsi, r9
    rsi = t29;

    // 0x1810ac8d0: imul rsi, r10
    rsi = v3107;

    // 0x1810ac8d4: lea eax, [r15 + 0x28]
    rax = t30;

    // 0x1810ac8e5: and eax, r10d
    rax = t31;

    // 0x1810ac8eb: mov r8d, r14d
    r8 = t32;

    // 0x1810ac8ee: adc r8d, 0
    r8 = t33;

    // 0x1810ac8f2: mov ebx, r8d
    rbx = t33;

    // 0x1810ac8f5: shl r8, 0x1d
    r8 = t34;

    // 0x1810ac8f9: or rax, r8
    rax = t35;

    // 0x1810ac8fc: and ebx, r10d
    rbx = t36;

    // 0x1810ac901: adc dil, 0
    rdi = t37;

    // 0x1810ac905: movzx edx, dil
    rdx = t38;

    // 0x1810ac909: shl rdx, 0x3a
    rdx = t39;

    // 0x1810ac90d: and rax, r12
    rax = t40;

    // 0x1810ac910: or rax, rdx
    rax = t41;

    // 0x1810ac913: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x1810ac91e: mov rdx, qword ptr [r13 + 8]
    rdx = v2059;

    // 0x1810ac929: mov rdx, qword ptr [r13 + 0x38]
    rdx = v2050;

    // 0x1810ac934: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2234;

    // 0x1810ac93f: mov rdx, qword ptr [r13 + 0x78]
    rdx = v2048;

    // 0x1810ac94a: mov rdx, qword ptr [r13 + 0x80]
    rdx = v2049;

    // 0x1810ac955: mov rdx, qword ptr [r13 + 0xa0]
    rdx = v2055;

    // 0x1810ac963: mov rdx, qword ptr [r13 + 0xb8]
    rdx = v2054;

    // 0x1810ac971: mov r11, qword ptr [r13 + 0xc0]
    r11 = v2398;

    // 0x1810ac97c: mov rdx, qword ptr [r13 + 0xc8]
    rdx = v2051;

    // 0x1810ac98a: mov rdx, qword ptr [r13 + 0xf0]
    rdx = v2247;

    // 0x1810ac998: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2411;

    // 0x1810ac9bc: mov rdi, r12
    rdi = v3408;

    // 0x1810ac9bf: xor rdi, rsi
    rdi = v3410;

    // 0x1810ac9c6: mov rcx, rdi
    rcx = v3421;

    // 0x1810ac9cd: mov rdx, rdi
    rdx = v3421;

    // 0x1810ac9e1: mov r10, r12
    r10 = v3408;

    // 0x1810ac9e4: xor r10, r9
    r10 = v3450;

    // 0x1810ac9eb: mov rcx, r10
    rcx = v3461;

    // 0x1810ac9f2: mov r8, r10
    r8 = v3461;

    // 0x1810aca0d: mov r9, r8
    r9 = v3508;

    // 0x1810aca1d: mov r8, rcx
    r8 = v3523;

    // 0x1810aca31: mov rsi, r12
    rsi = v3408;

    // 0x1810aca34: xor rsi, rdx
    rsi = v3543;

    // 0x1810aca3b: mov rcx, rsi
    rcx = v3554;

    // 0x1810aca42: mov rdi, rsi
    rdi = v3554;

    // 0x1810aca49: shr rdi, cl
    rdi = v3569;

    // 0x1810aca56: mov r10, r9
    r10 = v3519;

    // 0x1810aca73: or rcx, r8
    rcx = v3530;

    // 0x1810aca83: mov rdi, r12
    rdi = v3408;

    // 0x1810aca86: xor rdi, rsi
    rdi = v3650;

    // 0x1810aca8d: mov rcx, rdi
    rcx = v3661;

    // 0x1810aca94: mov r9, rdi
    r9 = v3661;

    // 0x1810aca9b: shr r9, cl
    r9 = v3676;

    // 0x1810acac6: mov r8, rcx
    r8 = v3732;

    // 0x1810acae5: mov rdi, rcx
    rdi = v3769;

    // 0x1810acae8: mov r14, rcx
    r14 = v3769;

    // 0x1810acaf8: mov rbx, r12
    rbx = v3408;

    // 0x1810acafb: xor rbx, r11
    rbx = v3783;

    // 0x1810acb02: mov rcx, rbx
    rcx = v3794;

    // 0x1810acb09: mov r9, rbx
    r9 = v3794;

    // 0x1810acb31: mov r11, r12
    r11 = v3408;

    // 0x1810acb34: xor r11, rdi
    r11 = v3844;

    // 0x1810acb3b: mov rcx, r11
    rcx = v3855;

    // 0x1810acb42: mov rbx, r11
    rbx = v3855;

    // 0x1810acb56: mov r10, r9
    r10 = v3840;

    // 0x1810acb66: mov r9, rcx
    r9 = v3906;

    // 0x1810acb7a: mov r11, r12
    r11 = v3408;

    // 0x1810acb7d: xor r11, rdi
    r11 = v3926;

    // 0x1810acb84: mov rcx, r11
    rcx = v3937;

    // 0x1810acb8b: mov rbx, r11
    rbx = v3937;

    // 0x1810acbb7: mov rdi, r14
    rdi = v3773;

    // 0x1810acbba: sub rdi, rax
    rdi = t42;

    // 0x1810acbbd: imul rdi, r8
    rdi = v4017;

    // 0x1810acbc3: or rcx, r9
    rcx = v3913;

    // 0x1810acbd3: mov r14, r12
    r14 = v3408;

    // 0x1810acbd6: xor r14, r11
    r14 = v4045;

    // 0x1810acbdd: mov rcx, r14
    rcx = v4056;

    // 0x1810acbe4: mov r15, r14
    r15 = v4056;

    // 0x1810acbeb: shr r15, cl
    r15 = v4071;

    // 0x1810acc1a: imul rsi, rcx
    rsi = v3825;

    // 0x1810acc1e: sub rdx, rax
    rdx = t43;

    // 0x1810acc21: add rdx, rsi
    rdx = t44;

    // 0x1810acc24: add rax, rdi
    rax = t45;

    // 0x1810acc27: sub rdx, rdi
    rdx = t46;

    // 0x1810acc34: add rcx, rdx
    rcx = t47;

    // 0x1810acc37: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4183;

    // 0x1810acc51: mov rdx, r12
    rdx = v3408;

    // 0x1810acc63: mov r8, rdx
    r8 = v4212;

    // 0x1810acc69: mov rsi, rdx
    rsi = v4240;

    // 0x1810acc73: mov r15, r12
    r15 = v3408;

    // 0x1810acc76: mov rsi, r12
    rsi = v3408;

    // 0x1810accca: mov rdx, rdi
    rdx = v4195;

    // 0x1810acccd: mov r12, rdi
    r12 = v4195;

    // 0x1810accf3: mov r11, rdi
    r11 = v4195;

    // 0x1810acd0b: mov r9, r8
    r9 = v4238;

    // 0x1810acd1f: mov r8, r11
    r8 = v4453;

    // 0x1810acd9b: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3408;

    // 0x1810acdd1: mov r9, qword ptr [rbp - 0x30]
    r9 = v4195;

    // 0x1810ace3a: or rdi, r14
    rdi = v4968;

    // 0x1810ace51: or rdi, rax
    rdi = v4984;

    // 0x1810ace6d: mov r9, rdi
    r9 = v5000;

    // 0x1810ace70: xor r9, r8
    r9 = v5032;

    // 0x1810ace77: mov rcx, r9
    rcx = v5043;

    // 0x1810ace7e: mov r14, r9
    r14 = v5043;

    // 0x1810ace85: shr r14, cl
    r14 = v5058;

    // 0x1810ace9b: mov r8, rdi
    r8 = v5000;

    // 0x1810ace9e: xor r8, rdx
    r8 = v5090;

    // 0x1810acea5: mov rcx, r8
    rcx = v5101;

    // 0x1810aceac: mov r9, r8
    r9 = v5101;

    // 0x1810aced7: mov r9, rdi
    r9 = v5000;

    // 0x1810aceda: xor r9, r8
    r9 = v5157;

    // 0x1810acee1: mov rcx, r9
    rcx = v5168;

    // 0x1810acee8: mov r15, r9
    r15 = v5168;

    // 0x1810acf13: xor rdi, r8
    rdi = v5224;

    // 0x1810acf1a: mov rcx, rdi
    rcx = v5233;

    // 0x1810acf21: mov r9, rdi
    r9 = v5233;

    // 0x1810acf4f: mov rax, qword ptr [rbp - 0x60]
    rax = v2796;

    // 0x1810acf66: mov rcx, rax
    rcx = v5348;

    // 0x1810acf6d: imul rcx, qword ptr [rbp - 0x48]
    rcx = v4367;

    // 0x1810acf76: mov rdi, r11
    rdi = v4743;

    // 0x1810acf90: add rdx, r11
    rdx = v5396;

    // 0x1810acf96: mov rcx, r11
    rcx = v4743;

    // 0x1810acf99: mov r13, r11
    r13 = v4743;

    // 0x1810acfbd: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4195;

    // 0x1810acfc1: mov rsi, rdx
    rsi = v5474;

    // 0x1810acfc8: mov r8, rdx
    r8 = v5474;

    // 0x1810acfd1: mov r9, r11
    r9 = v4743;

    // 0x1810acfd4: sub r9, rdx
    r9 = v5502;

    // 0x1810acfd7: mov rbx, rdx
    rbx = v5474;

    // 0x1810acfda: mov rdx, r9
    rdx = v5504;

    // 0x1810acffa: add r9, rdi
    r9 = v5565;

    // 0x1810ad012: mov rdi, r13
    rdi = v5415;

    // 0x1810ad01b: mov r9, rbx
    r9 = v5512;

    // 0x1810ad01e: sub r9, r13
    r9 = v5631;

    // 0x1810ad049: or r11, rdx
    r11 = v5516;

    // 0x1810ad05e: mov r9, r11
    r9 = v5728;

    // 0x1810ad061: xor r9, r8
    r9 = v5751;

    // 0x1810ad068: mov rcx, r9
    rcx = v5762;

    // 0x1810ad06f: mov r15, r9
    r15 = v5762;

    // 0x1810ad092: mov r9, r11
    r9 = v5728;

    // 0x1810ad095: xor r9, r8
    r9 = v5818;

    // 0x1810ad09c: mov rcx, r9
    rcx = v5829;

    // 0x1810ad0a3: mov r14, r9
    r14 = v5829;

    // 0x1810ad0c1: mov r9, r11
    r9 = v5728;

    // 0x1810ad0c4: xor r9, r8
    r9 = v5876;

    // 0x1810ad0cb: mov rcx, r9
    rcx = v5887;

    // 0x1810ad0d2: mov rbx, r9
    rbx = v5887;

    // 0x1810ad0fd: xor r11, r8
    r11 = v5943;

    // 0x1810ad104: mov rcx, r11
    rcx = v5952;

    // 0x1810ad10b: mov r9, r11
    r9 = v5952;

    // 0x1810ad154: mov r11, r12
    r11 = v6065;

    // 0x1810ad15b: imul r11, r10
    r11 = v5458;

    // 0x1810ad15f: add r11, rax
    r11 = v6076;

    // 0x1810ad16c: mov rdi, r13
    rdi = v5415;

    // 0x1810ad16f: xor rdi, rax
    rdi = v6088;

    // 0x1810ad176: mov rcx, rdi
    rcx = v6099;

    // 0x1810ad17d: mov rdx, rdi
    rdx = v6099;

    // 0x1810ad19c: mov r9, r13
    r9 = v5415;

    // 0x1810ad19f: xor r9, r8
    r9 = v6146;

    // 0x1810ad1a6: mov rcx, r9
    rcx = v6157;

    // 0x1810ad1ad: mov rdi, r9
    rdi = v6157;

    // 0x1810ad1d5: mov r9, r13
    r9 = v5415;

    // 0x1810ad1d8: xor r9, r8
    r9 = v6207;

    // 0x1810ad1df: mov rcx, r9
    rcx = v6218;

    // 0x1810ad1e6: mov rdx, r9
    rdx = v6218;

    // 0x1810ad211: mov r9, r13
    r9 = v5415;

    // 0x1810ad214: xor r9, rdi
    r9 = v6274;

    // 0x1810ad21b: mov rcx, r9
    rcx = v6285;

    // 0x1810ad222: mov rbx, r9
    rbx = v6285;

    // 0x1810ad247: mov r10, qword ptr [rbp - 0x10]
    r10 = v2846;

    // 0x1810ad24f: imul rax, qword ptr [rbp - 0x58]
    rax = v6188;

    // 0x1810ad267: mov r9, r13
    r9 = v5415;

    // 0x1810ad26a: xor r9, r8
    r9 = v6375;

    // 0x1810ad271: mov rcx, r9
    rcx = v6386;

    // 0x1810ad278: mov rbx, r9
    rbx = v6386;

    // 0x1810ad2a3: mov rsi, rcx
    rsi = v6447;

    // 0x1810ad2b4: mov r8, r13
    r8 = v5415;

    // 0x1810ad2b7: xor r8, rdi
    r8 = v6467;

    // 0x1810ad2be: mov rcx, r8
    rcx = v6478;

    // 0x1810ad2c5: mov r9, r8
    r9 = v6478;

    // 0x1810ad2e0: mov rcx, r9
    rcx = v6518;

    // 0x1810ad2f7: add r8, rax
    r8 = v6355;

    // 0x1810ad304: mov rdx, r13
    rdx = v5415;

    // 0x1810ad307: xor rdx, rax
    rdx = v6568;

    // 0x1810ad30e: mov rcx, rdx
    rcx = v6579;

    // 0x1810ad315: mov rdi, rdx
    rdi = v6579;

    // 0x1810ad337: mov r9, qword ptr [rbp - 0x60]
    r9 = v2796;

    // 0x1810ad33b: mov rsi, r10
    rsi = v6349;

    // 0x1810ad353: or rcx, r9
    rcx = v6665;

    // 0x1810ad35a: imul rax, rcx
    rax = v6628;

    // 0x1810ad37b: mov rbx, r13
    rbx = v5415;

    // 0x1810ad37e: xor rbx, rdx
    rbx = v6726;

    // 0x1810ad385: mov rcx, rbx
    rcx = v6737;

    // 0x1810ad38c: mov rdi, rbx
    rdi = v6737;

    // 0x1810ad3a0: mov r15, r13
    r15 = v5415;

    // 0x1810ad3a3: xor r15, r14
    r15 = v6766;

    // 0x1810ad3aa: mov rcx, r15
    rcx = v6777;

    // 0x1810ad3b1: mov r9, r15
    r9 = v6777;

    // 0x1810ad3c9: mov r12, qword ptr [rbp - 0x20]
    r12 = v4127;

    // 0x1810ad3d0: imul r10, r12
    r10 = v6718;

    // 0x1810ad3f9: mov rbx, r13
    rbx = v5415;

    // 0x1810ad3fc: xor rbx, rdi
    rbx = v6885;

    // 0x1810ad403: mov rcx, rbx
    rcx = v6896;

    // 0x1810ad40a: mov r15, rbx
    r15 = v6896;

    // 0x1810ad411: shr r15, cl
    r15 = v6911;

    // 0x1810ad43c: mov rbx, r13
    rbx = v5415;

    // 0x1810ad43f: xor rbx, rdi
    rbx = v6962;

    // 0x1810ad446: mov rcx, rbx
    rcx = v6973;

    // 0x1810ad44d: mov r15, rbx
    r15 = v6973;

    // 0x1810ad470: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4347;

    // 0x1810ad474: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5370;

    // 0x1810ad48e: mov rbx, r13
    rbx = v5415;

    // 0x1810ad491: xor rbx, rsi
    rbx = v7047;

    // 0x1810ad498: mov rcx, rbx
    rcx = v7058;

    // 0x1810ad49f: mov r11, rbx
    r11 = v7058;

    // 0x1810ad4bf: mov rcx, r11
    rcx = v7112;

    // 0x1810ad4f2: mov r8, rdi
    r8 = v7094;

    // 0x1810ad4fd: add rax, rdx
    rax = v7192;

    // 0x1810ad516: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3252;

    // 0x1810ad51d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3395;

    // 0x1810ad521: sub rsi, rdi
    rsi = v7253;

    // 0x1810ad524: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6447;

    // 0x1810ad52c: sub rax, rdi
    rax = v7245;

    // 0x1810ad52f: sub rax, rcx
    rax = v7271;

    // 0x1810ad543: sub rsi, rcx
    rsi = v7257;

    // 0x1810ad546: imul rdx, qword ptr [rbp - 0x50]
    rdx = v7289;

    // 0x1810ad54b: add rax, rdx
    rax = v7307;

    // 0x1810ad54e: mov rcx, rsi
    rcx = v7299;

    // 0x1810ad551: sub rcx, rdx
    rcx = t48;

    // 0x1810ad554: or r12, r8
    r12 = v6830;

    // 0x1810ad55b: imul rcx, r12
    rcx = v7321;

    // 0x1810ad55f: add rcx, rax
    rcx = t49;

    // 0x1810ad56e: mov rdi, r15
    rdi = v7043;

    // 0x1810ad5aa: mov r8, rsi
    r8 = v7466;

    // 0x1810ad5b1: or r10, r8
    r10 = v7476;

    // 0x1810ad5ed: or r10, rcx
    r10 = v7562;

    // 0x1810ad5f0: mov r14, r13
    r14 = v5415;

    // 0x1810ad628: mov r8, rdx
    r8 = v7670;

    // 0x1810ad62f: or rsi, r8
    rsi = v7680;

    // 0x1810ad632: mov r8, qword ptr [rbp - 0x70]
    r8 = v4238;

    // 0x1810ad63f: mov r9, r8
    r9 = v7696;

    // 0x1810ad664: or rsi, rax
    rsi = v7768;

    // 0x1810ad671: mov rdx, r13
    rdx = v5415;

    // 0x1810ad674: xor rdx, rax
    rdx = v7789;

    // 0x1810ad67b: mov rcx, rdx
    rcx = v7800;

    // 0x1810ad682: mov r8, rdx
    r8 = v7800;

    // 0x1810ad696: mov rbx, r13
    rbx = v5415;

    // 0x1810ad699: xor rbx, r9
    rbx = v7829;

    // 0x1810ad6a0: mov rcx, rbx
    rcx = v7840;

    // 0x1810ad6a7: mov r11, rbx
    r11 = v7840;

    // 0x1810ad6eb: mov rax, qword ptr [rbp - 0xb8]
    rax = v2985;

    // 0x1810ad6f2: or ecx, eax
    rcx = t50;

    // 0x1810ad6f4: lea r11d, [r9 + rax]
    r11 = t51;

    // 0x1810ad6f8: mov r12d, r11d
    r12 = t51;

    // 0x1810ad6fb: sub r11d, ecx
    r11 = t52;

    // 0x1810ad6fe: sub rsi, r10
    rsi = v7782;

    // 0x1810ad706: and r12d, edi
    r12 = t53;

    // 0x1810ad709: and r11d, edi
    r11 = t54;

    // 0x1810ad70c: mov rax, qword ptr [rbp - 0x90]
    rax = v2924;

    // 0x1810ad713: and eax, 7
    rax = t55;

    // 0x1810ad71d: or ebx, eax
    rbx = t55;

    // 0x1810ad728: seta cl
    rcx = t56;

    // 0x1810ad731: seta r15b
    r15 = t57;

    // 0x1810ad735: lea r12d, [r9 + rax]
    r12 = t55;

    // 0x1810ad739: mov r13, rax
    r13 = v8007;

    // 0x1810ad73c: add r12d, ecx
    r12 = t58;

    // 0x1810ad73f: mov eax, r12d
    rax = t58;

    // 0x1810ad742: sub r12d, ebx
    r12 = t59;

    // 0x1810ad745: sub r12d, r15d
    r12 = t60;

    // 0x1810ad748: mov edx, r12d
    rdx = t60;

    // 0x1810ad74b: shl r12, 0x1d
    r12 = t61;

    // 0x1810ad74f: or r11, r12
    r11 = t62;

    // 0x1810ad757: and eax, edi
    rax = t63;

    // 0x1810ad759: and edx, edi
    rdx = t64;

    // 0x1810ad75e: seta r12b
    r12 = t65;

    // 0x1810ad762: add r9d, ecx
    r9 = t66;

    // 0x1810ad76c: sete r9b
    r9 = t67;

    // 0x1810ad770: and cl, r9b
    rcx = t68;

    // 0x1810ad773: or cl, r12b
    rcx = t69;

    // 0x1810ad778: seta al
    rax = t70;

    // 0x1810ad77b: add ebx, r15d
    rbx = t71;

    // 0x1810ad77e: neg ebx
    rbx = t72;

    // 0x1810ad786: sete dl
    rdx = t73;

    // 0x1810ad789: and r15b, dl
    r15 = t74;

    // 0x1810ad78c: or r15b, al
    r15 = t75;

    // 0x1810ad78f: sub cl, r15b
    rcx = t76;

    // 0x1810ad792: add rsi, r10
    rsi = v7578;

    // 0x1810ad795: movzx eax, cl
    rax = t77;

    // 0x1810ad798: shl rax, 0x3a
    rax = t78;

    // 0x1810ad7a6: and r11, rcx
    r11 = t79;

    // 0x1810ad7a9: sub r11, rsi
    r11 = v8253;

    // 0x1810ad7ac: add r11, rax
    r11 = t80;

    // 0x1810ad7af: mov r8, qword ptr [rbp - 0x58]
    r8 = v3732;

    // 0x1810ad7b3: imul r11, r8
    r11 = v8268;

    // 0x1810ad7c1: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3265;

    // 0x1810ad7c8: imul rcx, r12
    rcx = t81;

    // 0x1810ad7cc: sub rcx, rsi
    rcx = v8286;

    // 0x1810ad7cf: sub rcx, r11
    rcx = t82;

    // 0x1810ad7d2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6447;

    // 0x1810ad7e5: mov rdx, rax
    rdx = v8312;

    // 0x1810ad7e8: or rdx, rbx
    rdx = v8314;

    // 0x1810ad7ee: lea r9, [rax + rdx]
    r9 = v8325;

    // 0x1810ad7f9: add rax, rbx
    rax = v8314;

    // 0x1810ad81b: sub r9, rsi
    r9 = v8393;

    // 0x1810ad81e: add r9, rdx
    r9 = v8384;

    // 0x1810ad821: sub r9, r11
    r9 = t83;

    // 0x1810ad824: sub r9, rcx
    r9 = v8416;

    // 0x1810ad827: imul r9, qword ptr [rbp - 0x48]
    r9 = v8424;

    // 0x1810ad82f: mov rdx, rax
    rdx = v8436;

    // 0x1810ad832: or rdx, rbx
    rdx = v8314;

    // 0x1810ad835: add rbx, rax
    rbx = v8314;

    // 0x1810ad845: lea r10, [rax + rdx]
    r10 = v8455;

    // 0x1810ad85e: sub r10, rsi
    r10 = v8513;

    // 0x1810ad861: add r10, r15
    r10 = v8506;

    // 0x1810ad864: sub r10, r11
    r10 = t83;

    // 0x1810ad867: mov rax, r12
    rax = v8284;

    // 0x1810ad86a: sub rax, rsi
    rax = v8544;

    // 0x1810ad86d: sub rax, r11
    rax = t84;

    // 0x1810ad870: add r11, rsi
    r11 = v8278;

    // 0x1810ad873: sub r10, rcx
    r10 = v8536;

    // 0x1810ad876: sub rax, rcx
    rax = v8554;

    // 0x1810ad879: add r11, rcx
    r11 = v8562;

    // 0x1810ad87c: sub r10, r9
    r10 = t85;

    // 0x1810ad87f: sub rax, r9
    rax = t86;

    // 0x1810ad882: add r11, r9
    r11 = t87;

    // 0x1810ad885: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6665;

    // 0x1810ad88c: imul r10, r12
    r10 = v8594;

    // 0x1810ad890: sub rax, r10
    rax = t88;

    // 0x1810ad893: add r11, r10
    r11 = t89;

    // 0x1810ad896: imul rax, qword ptr [rbp - 0x10]
    rax = v8624;

    // 0x1810ad89b: add r11, rax
    r11 = t90;

    // 0x1810ad8a8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3291;

    // 0x1810ad8af: imul rcx, rsi
    rcx = t91;

    // 0x1810ad8bd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3330;

    // 0x1810ad8c4: mov r9, rdx
    r9 = v8662;

    // 0x1810ad8c7: imul r9, rbx
    r9 = t92;

    // 0x1810ad8cb: add rcx, r9
    rcx = t93;

    // 0x1810ad8d2: sub r9, rcx
    r9 = v8666;

    // 0x1810ad8d5: mov rax, qword ptr [rbp - 0xf8]
    rax = v2794;

    // 0x1810ad8dc: add rax, r9
    rax = t94;

    // 0x1810ad8df: add r9, rsi
    r9 = t95;

    // 0x1810ad8ec: imul rsi, rdx
    rsi = t96;

    // 0x1810ad8fa: imul rbx, rdx
    rbx = t97;

    // 0x1810ad905: mov rdx, rbx
    rdx = v8732;

    // 0x1810ad908: sub rdx, rcx
    rdx = v8747;

    // 0x1810ad90b: add rcx, rsi
    rcx = v8710;

    // 0x1810ad90e: imul rdx, qword ptr [rbp - 0x50]
    rdx = v8749;

    // 0x1810ad913: add rcx, rdx
    rcx = t98;

    // 0x1810ad916: sub rax, rdx
    rax = t99;

    // 0x1810ad919: sub r9, rdx
    r9 = t100;

    // 0x1810ad91c: imul rax, qword ptr [rbp - 0x20]
    rax = v8777;

    // 0x1810ad921: add rcx, rax
    rcx = t101;

    // 0x1810ad924: sub r9, rax
    r9 = t102;

    // 0x1810ad92c: add r9, rcx
    r9 = v8797;

    // 0x1810ad936: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4810;

    // 0x1810ad94f: mov r9, qword ptr [rbp - 0x128]
    r9 = v4876;

    // 0x1810ad95a: mov rdx, rcx
    rdx = v8874;

    // 0x1810ad961: or rsi, rdx
    rsi = v8848;

    // 0x1810ad98b: or rsi, rax
    rsi = v8929;

    // 0x1810ad98e: mov rax, r9
    rax = v8872;

    // 0x1810ad995: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4831;

    // 0x1810ad99c: or rdx, rax
    rdx = v8945;

    // 0x1810ad9a9: or rdx, rax
    rdx = v8970;

    // 0x1810ad9bd: imul rdx, qword ptr [rbp - 0x40]
    rdx = v8993;

    // 0x1810ad9c5: sub rax, rdx
    rax = v8986;

    // 0x1810ad9d5: imul r15, r8
    r15 = v9023;

    // 0x1810ad9e3: imul r10, qword ptr [rbp - 0x68]
    r10 = t103;

    // 0x1810ad9e8: lea rax, [rdx + r15]
    rax = v9031;

    // 0x1810ad9f3: sub r10, rax
    r10 = t104;

    // 0x1810ad9fa: mov r9, qword ptr [rbp - 0x30]
    r9 = v5633;

    // 0x1810ada05: mov r8, qword ptr [rbp - 0x118]
    r8 = v5652;

    // 0x1810ada0f: mov rax, qword ptr [rbp - 0x110]
    rax = v5702;

    // 0x1810ada1f: sub r9, rdx
    r9 = v9076;

    // 0x1810ada22: add r9, rcx
    r9 = v9112;

    // 0x1810ada25: sub r8, rdx
    r8 = v9083;

    // 0x1810ada2c: add r8, rax
    r8 = v9136;

    // 0x1810ada3c: mov r13, r14
    r13 = v7585;

    // 0x1810ada3f: xor r13, rdx
    r13 = v9159;

    // 0x1810ada46: mov rcx, r13
    rcx = v9170;

    // 0x1810ada4d: mov rbx, r13
    rbx = v9170;

    // 0x1810ada54: shr rbx, cl
    rbx = v9185;

    // 0x1810ada6b: xor r14, rdx
    r14 = v9218;

    // 0x1810ada72: mov rcx, r14
    rcx = v9227;

    // 0x1810ada79: mov r13, r14
    r13 = v9227;

    // 0x1810adaab: mov rcx, rdi
    rcx = v9296;

    // 0x1810adaae: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3317;

    // 0x1810adab5: and rcx, r14
    rcx = t105;

    // 0x1810adabf: lea rcx, [rdx + rcx*2]
    rcx = t106;

    // 0x1810adac3: lea rbx, [rdi + r14]
    rbx = t107;

    // 0x1810adac7: mov r15, rbx
    r15 = v9326;

    // 0x1810adaca: sub rbx, rcx
    rbx = t108;

    // 0x1810adacd: mov rsi, r14
    rsi = v9306;

    // 0x1810adad0: shr rsi, 0x25
    rsi = t109;

    // 0x1810adad4: mov rcx, rdi
    rcx = v9296;

    // 0x1810adae2: and esi, ecx
    rsi = t110;

    // 0x1810adae4: sub r9, r10
    r9 = v9151;

    // 0x1810adae7: imul r9, qword ptr [rbp - 0x48]
    r9 = v9375;

    // 0x1810adaec: sub r8, r10
    r8 = v9199;

    // 0x1810adaf2: imul r8, r12
    r8 = v9395;

    // 0x1810adaf6: mov rdx, r14
    rdx = v9306;

    // 0x1810adb03: and rdx, r13
    rdx = t111;

    // 0x1810adb06: and r15, r13
    r15 = t112;

    // 0x1810adb09: mov rax, r14
    rax = v9306;

    // 0x1810adb0c: shr rax, 0x26
    rax = t113;

    // 0x1810adb17: adc edi, eax
    rdi = t114;

    // 0x1810adb19: and rbx, r13
    rbx = t115;

    // 0x1810adb1f: sbb edi, esi
    rdi = t116;

    // 0x1810adb21: shl rdi, 0x26
    rdi = t117;

    // 0x1810adb25: or rdi, rbx
    rdi = t118;

    // 0x1810adb28: mov rbx, rdi
    rbx = v9489;

    // 0x1810adb2b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9041;

    // 0x1810adb32: sub rbx, rdx
    rbx = t119;

    // 0x1810adb35: sub rbx, r10
    rbx = v9500;

    // 0x1810adb38: mov rax, qword ptr [rbp - 0x68]
    rax = v3304;

    // 0x1810adb3c: sub rax, rdx
    rax = t120;

    // 0x1810adb3f: sub rax, r10
    rax = v9518;

    // 0x1810adb42: add r10, rdx
    r10 = v9498;

    // 0x1810adb45: sub rbx, r9
    rbx = t121;

    // 0x1810adb48: sub rax, r9
    rax = t122;

    // 0x1810adb4e: sub rbx, r8
    rbx = t123;

    // 0x1810adb51: sub rax, r8
    rax = t124;

    // 0x1810adb57: imul rbx, qword ptr [rbp - 0x20]
    rbx = v9566;

    // 0x1810adb5c: sub rax, rbx
    rax = t125;

    // 0x1810adb5f: add r10, rbx
    r10 = v9590;

    // 0x1810adb62: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7094;

    // 0x1810adb6a: add r10, rax
    r10 = v9602;

    // 0x1810adb6d: mov rax, qword ptr [rbp - 0x138]
    rax = v4105;

    // 0x1810adb74: or rax, qword ptr [rbp - 0x140]
    rax = v3906;

    // 0x1810adb7b: or rax, qword ptr [rbp - 0x148]
    rax = v3997;

    // 0x1810adb8b: or rax, rdx
    rax = v9610;

    // 0x1810adb92: sub r14, rdi
    r14 = t126;

    // 0x1810adb99: add r14, rdi
    r14 = v9489;

    // 0x1810adba3: mov rax, qword ptr [rbp - 0xe8]
    rax = v3330;

    // 0x1810adbbd: add rbx, qword ptr [rbp - 0x98]
    rbx = v8710;

    // 0x1810adbd2: add rdi, qword ptr [rbp - 0xa0]
    rdi = v8732;

    // 0x1810adbd9: mov r15, qword ptr [rbp - 0x48]
    r15 = v6640;

    // 0x1810adbdd: mov r13, qword ptr [rbp - 0x10]
    r13 = v7329;

    // 0x1810adbe7: mov rsi, r13
    rsi = v9745;

    // 0x1810adbee: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2796;

    // 0x1810adbfa: mov r14, qword ptr [rbp - 0xe0]
    r14 = v7043;

    // 0x1810adc01: mov rax, r14
    rax = v9784;

    // 0x1810adc07: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3408;

    // 0x1810adc0e: mov r12, r13
    r12 = v9795;

    // 0x1810adc14: imul rdi, rsi
    rdi = v9726;

    // 0x1810adc18: add rdi, rbx
    rdi = t127;

    // 0x1810adc1b: sub r12, rax
    r12 = v9799;

    // 0x1810adc23: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7876;

    // 0x1810adc30: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2985;

    // 0x1810adc37: shr r9, cl
    r9 = t128;

    // 0x1810adc3a: add r12, rax
    r12 = v9788;

    // 0x1810adc3d: mov r8, r9
    r8 = v9856;

    // 0x1810adc40: sub r8, r12
    r8 = v9871;

    // 0x1810adc43: imul r8, qword ptr [rbp - 0x58]
    r8 = v9873;

    // 0x1810adc48: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3356;

    // 0x1810adc4f: sub rsi, r12
    rsi = v9885;

    // 0x1810adc52: sub rsi, r8
    rsi = t129;

    // 0x1810adc5d: mov rbx, r14
    rbx = v9784;

    // 0x1810adc63: mov r14, rsi
    r14 = v9895;

    // 0x1810adc6b: sub rbx, r12
    rbx = v9922;

    // 0x1810adc6e: sub rbx, r8
    rbx = t130;

    // 0x1810adc71: sub rbx, r14
    rbx = v9943;

    // 0x1810adc74: imul rbx, r15
    rbx = v9951;

    // 0x1810adc78: mov r15, rbx
    r15 = v9959;

    // 0x1810adc7b: mov rbx, r13
    rbx = v9795;

    // 0x1810adc81: sub rbx, r12
    rbx = v9967;

    // 0x1810adc84: sub rbx, r8
    rbx = t130;

    // 0x1810adc87: sub rbx, r14
    rbx = v9982;

    // 0x1810adc8a: sub rbx, r15
    rbx = t131;

    // 0x1810adc8d: imul rbx, qword ptr [rbp - 0xd8]
    rbx = v9998;

    // 0x1810adc95: sub r13, r12
    r13 = v9795;

    // 0x1810adc98: sub r13, r8
    r13 = t130;

    // 0x1810adc9b: sub r13, r14
    r13 = v10018;

    // 0x1810adc9e: sub r13, r15
    r13 = t132;

    // 0x1810adca1: add r15, r14
    r15 = v9963;

    // 0x1810adca4: add r8, r12
    r8 = v9881;

    // 0x1810adca7: sub rsi, r15
    rsi = t133;

    // 0x1810adcaa: add r8, r15
    r8 = t134;

    // 0x1810adcad: sub r13, rbx
    r13 = t135;

    // 0x1810adcb0: sub rsi, rbx
    rsi = t136;

    // 0x1810adcb3: add r8, rbx
    r8 = t137;

    // 0x1810adcb6: imul r13, qword ptr [rbp - 0x20]
    r13 = v10074;

    // 0x1810adcbb: sub rsi, r13
    rsi = t138;

    // 0x1810adcbe: add r8, r13
    r8 = t139;

    // 0x1810adcc1: mov r13, qword ptr [rbp - 0x28]
    r13 = v7094;

    // 0x1810adcc9: add r8, rsi
    r8 = v10110;

    // 0x1810adccc: mov r14, qword ptr [rbp - 0x18]
    r14 = v6447;

    // 0x1810adcd0: mov rax, r14
    rax = v10132;

    // 0x1810adcd3: mov r15, qword ptr [rbp - 0x58]
    r15 = v3732;

    // 0x1810adcd7: or rax, r15
    rax = v10136;

    // 0x1810adce4: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3369;

    // 0x1810adceb: imul rcx, rbx
    rcx = t140;

    // 0x1810adcef: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3038;

    // 0x1810adcf6: sub rcx, rdx
    rcx = t141;

    // 0x1810adcf9: imul rcx, rax
    rcx = v10155;

    // 0x1810adcfd: sub rbx, rdx
    rbx = t142;

    // 0x1810add00: sub rbx, rcx
    rbx = t143;

    // 0x1810add03: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9745;

    // 0x1810add07: imul rbx, rsi
    rbx = v10175;

    // 0x1810add0b: add rbx, rcx
    rbx = t144;

    // 0x1810add0e: add rbx, rdx
    rbx = t145;

    // 0x1810add11: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3710;

    // 0x1810add18: or rcx, qword ptr [rbp - 0x168]
    rcx = v3523;

    // 0x1810add21: or rcx, qword ptr [rbp - 0x170]
    rcx = v3616;

    // 0x1810add28: mov r12, qword ptr [rbp - 0x150]
    r12 = v2792;

    // 0x1810add2f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7217;

    // 0x1810add37: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7351;

    // 0x1810add48: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8817;

    // 0x1810add5c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9681;

    // 0x1810add86: or rax, r14
    rax = v10132;

    // 0x1810add89: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2985;

    // 0x1810add90: sub rdx, r9
    rdx = t146;

    // 0x1810add97: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2794;

    // 0x1810add9e: sub rcx, r9
    rcx = t147;

    // 0x1810adda1: sub rcx, rdx
    rcx = v10362;

    // 0x1810adda4: imul rcx, rsi
    rcx = v10370;

    // 0x1810adda8: add rcx, rdx
    rcx = v10378;

    // 0x1810addab: add rcx, r9
    rcx = t148;

    // 0x1810addb6: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3382;

    // 0x1810addd3: add rax, qword ptr [rbp - 0x90]
    rax = v9296;

    // 0x1810addfa: add rcx, rax
    rcx = v10458;

    // 0x1810ade1d: add rcx, rax
    rcx = v10485;

    // 0x1810ade32: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3239;

    // 0x1810ade51: add rcx, rax
    rcx = v10530;

    // 0x1810ade82: imul rcx, r15
    rcx = v10580;

    // 0x1810ade97: imul rdx, r15
    rdx = v10594;

    // 0x1810adeac: sub rdx, rax
    rdx = v10596;

    // 0x1810adebc: imul rsi, qword ptr [rbp - 0x50]
    rsi = v10624;

    // 0x1810aded1: imul rdi, qword ptr [rbp - 0x20]
    rdi = v10646;

    // 0x1810adeea: add rax, rcx
    rax = v10586;

    // 0x1810adef3: add rax, r8
    rax = v10696;

    // 0x1810adf0e: pop rbp
    rbp = v2057;

    // 0x1803c2017: mov rsp, r12
    rsp = v10228;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10243;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8644;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10267;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9616;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10291;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9810;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10124;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10197;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10390;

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
    rax = v10433;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v10770;

    // 0x18006d796: mov r8, rdx
    r8 = v10772;

    // 0x18006d799: imul r8, rax
    r8 = t149;

    // 0x18006d79d: mov r15, r8
    r15 = v10934;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t150;

    // 0x18006d7a4: mov rcx, r8
    rcx = v10934;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t151;

    // 0x18006d7ab: shr r15, cl
    r15 = t152;

    // 0x18006d7ae: xor r15, r8
    r15 = t153;

    // 0x18006d7b1: imul r15, rax
    r15 = t154;

    // 0x18006d7b5: xor r15, rdx
    r15 = t155;

    // 0x18006d7d3: imul rax, r15
    rax = t156;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t157;

    // 0x18006d7e4: xor rdi, rax
    rdi = t158;

    // 0x18006d7f1: imul rax, r15
    rax = t159;

    // 0x18006d7ff: xor rbx, rax
    rbx = t160;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t161;

    // 0x18006d855: sub rax, r15
    rax = t162;

    // 0x18006d858: mov rcx, rdi
    rcx = v11013;

    // 0x18006d85b: mov rdx, rbx
    rdx = v11028;

    // 0x18006d862: pop rbx
    rbx = v10790;

    // 0x18006d863: pop rdi
    rdi = v10756;

    // 0x18006d864: pop rsi
    rsi = v10798;

    // 0x18006d865: pop r12
    r12 = v10792;

    // 0x18006d867: pop r13
    r13 = v10802;

    // 0x18006d869: pop r14
    r14 = v10782;

    // 0x18006d86b: pop r15
    r15 = v10778;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee7f = t170;
    *(uint8_t*)0x7fff001fee7e = t171;
    *(uint8_t*)0x7fff001fee7d = t172;
    *(uint8_t*)0x7fff001fee7c = t173;
    *(uint8_t*)0x7fff001fee7b = t174;
    *(uint8_t*)0x7fff001fee7a = t175;
    *(uint8_t*)0x7fff001fee79 = t176;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001feebf = t184;
    *(uint8_t*)0x7fff001feebe = t185;
    *(uint8_t*)0x7fff001feebd = t186;
    *(uint8_t*)0x7fff001feebc = t187;
    *(uint8_t*)0x7fff001feebb = t188;
    *(uint8_t*)0x7fff001feeba = t189;
    *(uint8_t*)0x7fff001feeb9 = t190;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t191;
    *(uint8_t*)0x7fff001feec6 = t192;
    *(uint8_t*)0x7fff001feec5 = t193;
    *(uint8_t*)0x7fff001feec4 = t194;
    *(uint8_t*)0x7fff001feec3 = t195;
    *(uint8_t*)0x7fff001feec2 = t196;
    *(uint8_t*)0x7fff001feec1 = t197;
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
    *(uint8_t*)0x7fff001feee7 = t198;
    *(uint8_t*)0x7fff001feee6 = t199;
    *(uint8_t*)0x7fff001feee5 = t200;
    *(uint8_t*)0x7fff001feee4 = t201;
    *(uint8_t*)0x7fff001feee3 = t202;
    *(uint8_t*)0x7fff001feee2 = t203;
    *(uint8_t*)0x7fff001feee1 = t204;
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
    *(uint8_t*)0x7fff001feeff = t205;
    *(uint8_t*)0x7fff001feefe = t206;
    *(uint8_t*)0x7fff001feefd = t207;
    *(uint8_t*)0x7fff001feefc = t208;
    *(uint8_t*)0x7fff001feefb = t209;
    *(uint8_t*)0x7fff001feefa = t210;
    *(uint8_t*)0x7fff001feef9 = t211;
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
    *(uint8_t*)0x7fff001fef0f = t212;
    *(uint8_t*)0x7fff001fef0e = t213;
    *(uint8_t*)0x7fff001fef0d = t214;
    *(uint8_t*)0x7fff001fef0c = t215;
    *(uint8_t*)0x7fff001fef0b = t216;
    *(uint8_t*)0x7fff001fef0a = t217;
    *(uint8_t*)0x7fff001fef09 = t218;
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
    *(uint8_t*)0x7fff001fef37 = t219;
    *(uint8_t*)0x7fff001fef36 = t220;
    *(uint8_t*)0x7fff001fef35 = t221;
    *(uint8_t*)0x7fff001fef34 = t222;
    *(uint8_t*)0x7fff001fef33 = t223;
    *(uint8_t*)0x7fff001fef32 = t224;
    *(uint8_t*)0x7fff001fef31 = t225;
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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef7f = t233;
    *(uint8_t*)0x7fff001fef7e = t234;
    *(uint8_t*)0x7fff001fef7d = t235;
    *(uint8_t*)0x7fff001fef7c = t236;
    *(uint8_t*)0x7fff001fef7b = t237;
    *(uint8_t*)0x7fff001fef7a = t238;
    *(uint8_t*)0x7fff001fef79 = t239;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t240;
    *(uint8_t*)0x7fff001fefbe = t241;
    *(uint8_t*)0x7fff001fefbd = t242;
    *(uint8_t*)0x7fff001fefbc = t243;
    *(uint8_t*)0x7fff001fefbb = t244;
    *(uint8_t*)0x7fff001fefba = t245;
    *(uint8_t*)0x7fff001fefb9 = t246;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ae3b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1817775c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1817775d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810ac7ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810ac7c9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xc8;
    *(uint8_t*)0x7fff001fedd6 = 0xb0;
    *(uint8_t*)0x7fff001fedd5 = 0x6;
    *(uint8_t*)0x7fff001fedd4 = 0xc9;
    *(uint8_t*)0x7fff001fedd3 = 0xc6;
    *(uint8_t*)0x7fff001fedd2 = 0x10;
    *(uint8_t*)0x7fff001fedd1 = 0xea;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x1810ac7e5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3400c7576d38f3c3;

    // 0x1810ac7e8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1810ac7f9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3400c7576d38f3c4;

    // 0x1810ac81c: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x1810ac825: mov r11d, edx
    *(bytes<0>*)<sym> = t247;

    // 0x1810ac828: and r11d, esi
    *(bytes<0>*)<sym> = t248;

    // 0x1810ac82b: mov dword ptr [rbp - 0x98], r11d
    *(uint8_t*)0x7fff001fed9b = t249;
    *(uint8_t*)0x7fff001fed9a = t250;
    *(uint8_t*)0x7fff001fed99 = t251;
    *(uint32_t*)0x7fff001fed98 = v2884;

    // 0x1810ac832: lea r9d, [rdx + 0x18]
    *(bytes<0>*)<sym> = t252;

    // 0x1810ac836: and r9d, esi
    *(bytes<0>*)<sym> = t253;

    // 0x1810ac843: mov edx, eax
    *(bytes<0>*)<sym> = t254;

    // 0x1810ac848: and edx, esi
    *(bytes<0>*)<sym> = t255;

    // 0x1810ac84c: cmp r9d, 0x18
    *(bytes<0>*)<sym> = t256;

    // 0x1810ac853: lea esi, [rax + rdi]
    *(bytes<0>*)<sym> = t257;

    // 0x1810ac859: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t258;
    *(uint8_t*)0x7fff001feda6 = t259;
    *(uint8_t*)0x7fff001feda5 = t260;
    *(uint8_t*)0x7fff001feda4 = t261;
    *(uint8_t*)0x7fff001feda3 = t262;
    *(uint8_t*)0x7fff001feda2 = t263;
    *(uint8_t*)0x7fff001feda1 = t264;
    *(uint64_t*)0x7fff001feda0 = v2924;

    // 0x1810ac874: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t265;

    // 0x1810ac882: movzx eax, al
    *(bytes<0>*)<sym> = t266;
    *(bytes<0>*)<sym> = t267;

    // 0x1810ac899: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t268;
    *(uint8_t*)0x7fff001fed3e = t269;
    *(uint8_t*)0x7fff001fed3d = t270;
    *(uint8_t*)0x7fff001fed3c = t271;
    *(uint8_t*)0x7fff001fed3b = t272;
    *(uint8_t*)0x7fff001fed3a = t273;
    *(uint8_t*)0x7fff001fed39 = t274;
    *(uint64_t*)0x7fff001fed38 = v2794;

    // 0x1810ac8b8: cmp rax, 0x10
    *(bytes<0>*)<sym> = t275;

    // 0x1810ac8bc: adc esi, 0
    *(bytes<0>*)<sym> = t276;

    // 0x1810ac8c9: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t277;
    *(uint8_t*)0x7fff001fecbe = t278;
    *(uint8_t*)0x7fff001fecbd = t279;
    *(uint8_t*)0x7fff001fecbc = t280;
    *(uint8_t*)0x7fff001fecbb = t281;
    *(uint8_t*)0x7fff001fecba = t282;
    *(uint8_t*)0x7fff001fecb9 = t283;
    *(uint64_t*)0x7fff001fecb8 = v3038;

    // 0x1810ac8d4: lea eax, [r15 + 0x28]
    *(bytes<0>*)<sym> = t284;

    // 0x1810ac8d8: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t285;
    *(uint8_t*)0x7fff001fed7e = t286;
    *(uint8_t*)0x7fff001fed7d = t287;
    *(uint8_t*)0x7fff001fed7c = t288;
    *(uint8_t*)0x7fff001fed7b = t289;
    *(uint8_t*)0x7fff001fed7a = t290;
    *(uint8_t*)0x7fff001fed79 = t291;
    *(uint64_t*)0x7fff001fed78 = v2985;

    // 0x1810ac8e5: and eax, r10d
    *(bytes<0>*)<sym> = t292;

    // 0x1810ac8e8: cmp eax, r11d
    *(bytes<0>*)<sym> = t293;

    // 0x1810ac8eb: mov r8d, r14d
    *(bytes<0>*)<sym> = t294;

    // 0x1810ac8ee: adc r8d, 0
    *(bytes<0>*)<sym> = t295;

    // 0x1810ac8fc: and ebx, r10d
    *(bytes<0>*)<sym> = t296;

    // 0x1810ac8ff: cmp ebx, edx
    *(bytes<0>*)<sym> = t297;

    // 0x1810ac905: movzx edx, dil
    *(bytes<0>*)<sym> = t298;
    *(bytes<0>*)<sym> = t299;

    // 0x1810ac917: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x2c;
    *(uint8_t*)0x7fff001fed46 = 0xd6;
    *(uint8_t*)0x7fff001fed45 = 0x24;
    *(uint8_t*)0x7fff001fed44 = 0x82;
    *(uint8_t*)0x7fff001fed43 = 0xdd;
    *(uint8_t*)0x7fff001fed42 = 0xfd;
    *(uint8_t*)0x7fff001fed41 = 0x34;
    *(uint64_t*)0x7fff001fed40 = v3239;

    // 0x1810ac922: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t300;
    *(uint8_t*)0x7fff001fed86 = t301;
    *(uint8_t*)0x7fff001fed85 = t302;
    *(uint8_t*)0x7fff001fed84 = t303;
    *(uint8_t*)0x7fff001fed83 = t304;
    *(uint8_t*)0x7fff001fed82 = t305;
    *(uint8_t*)0x7fff001fed81 = t306;
    *(uint64_t*)0x7fff001fed80 = v3252;

    // 0x1810ac92d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t307;
    *(uint8_t*)0x7fff001fed96 = t308;
    *(uint8_t*)0x7fff001fed95 = t309;
    *(uint8_t*)0x7fff001fed94 = t310;
    *(uint8_t*)0x7fff001fed93 = t311;
    *(uint8_t*)0x7fff001fed92 = t312;
    *(uint8_t*)0x7fff001fed91 = t313;
    *(uint64_t*)0x7fff001fed90 = v3265;

    // 0x1810ac938: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v3278;

    // 0x1810ac943: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t314;
    *(uint8_t*)0x7fff001fed8e = t315;
    *(uint8_t*)0x7fff001fed8d = t316;
    *(uint8_t*)0x7fff001fed8c = t317;
    *(uint8_t*)0x7fff001fed8b = t318;
    *(uint8_t*)0x7fff001fed8a = t319;
    *(uint8_t*)0x7fff001fed89 = t320;
    *(uint64_t*)0x7fff001fed88 = v3291;

    // 0x1810ac951: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t321;
    *(uint8_t*)0x7fff001fedce = t322;
    *(uint8_t*)0x7fff001fedcd = t323;
    *(uint8_t*)0x7fff001fedcc = t324;
    *(uint8_t*)0x7fff001fedcb = t325;
    *(uint8_t*)0x7fff001fedca = t326;
    *(uint8_t*)0x7fff001fedc9 = t327;
    *(uint64_t*)0x7fff001fedc8 = v3304;

    // 0x1810ac95c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t328;
    *(uint8_t*)0x7fff001fed76 = t329;
    *(uint8_t*)0x7fff001fed75 = t330;
    *(uint8_t*)0x7fff001fed74 = t331;
    *(uint8_t*)0x7fff001fed73 = t332;
    *(uint8_t*)0x7fff001fed72 = t333;
    *(uint8_t*)0x7fff001fed71 = t334;
    *(uint64_t*)0x7fff001fed70 = v3317;

    // 0x1810ac96a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t335;
    *(uint8_t*)0x7fff001fed4e = t336;
    *(uint8_t*)0x7fff001fed4d = t337;
    *(uint8_t*)0x7fff001fed4c = t338;
    *(uint8_t*)0x7fff001fed4b = t339;
    *(uint8_t*)0x7fff001fed4a = t340;
    *(uint8_t*)0x7fff001fed49 = t341;
    *(uint64_t*)0x7fff001fed48 = v3330;

    // 0x1810ac978: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3343;

    // 0x1810ac983: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t342;
    *(uint8_t*)0x7fff001fecde = t343;
    *(uint8_t*)0x7fff001fecdd = t344;
    *(uint8_t*)0x7fff001fecdc = t345;
    *(uint8_t*)0x7fff001fecdb = t346;
    *(uint8_t*)0x7fff001fecda = t347;
    *(uint8_t*)0x7fff001fecd9 = t348;
    *(uint64_t*)0x7fff001fecd8 = v3356;

    // 0x1810ac991: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t349;
    *(uint8_t*)0x7fff001fecb6 = t350;
    *(uint8_t*)0x7fff001fecb5 = t351;
    *(uint8_t*)0x7fff001fecb4 = t352;
    *(uint8_t*)0x7fff001fecb3 = t353;
    *(uint8_t*)0x7fff001fecb2 = t354;
    *(uint8_t*)0x7fff001fecb1 = t355;
    *(uint64_t*)0x7fff001fecb0 = v3369;

    // 0x1810ac99f: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3382;

    // 0x1810ac9aa: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3395;

    // 0x1810aca20: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3523;

    // 0x1810aca59: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3519;

    // 0x1810aca6a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3616;

    // 0x1810acab5: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3710;

    // 0x1810acac9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3732;

    // 0x1810acb69: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3906;

    // 0x1810acb9f: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3902;

    // 0x1810acbb0: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3997;

    // 0x1810acc05: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4105;

    // 0x1810acc16: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4127;

    // 0x1810acc5a: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acc79: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3408;

    // 0x1810acc86: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acc8f: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810accb8: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4347;

    // 0x1810accc6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4367;

    // 0x1810accd4: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x1810acce4: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1810accf6: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4195;

    // 0x1810acd01: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acd0e: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4238;

    // 0x1810acd12: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acd34: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acd54: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acd5c: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acd7f: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acd89: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acda9: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acdbc: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810acdd8: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4810;

    // 0x1810acde8: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4831;

    // 0x1810acdf2: cmp dword ptr [rbp - 0x40], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ace03: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4876;

    // 0x1810ace10: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ace15: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ace2f: mov dword ptr [rbp - 0xc4], r13d
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1810acf55: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x34;

    // 0x1810acf62: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5348;

    // 0x1810acf72: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5370;

    // 0x1810acfa0: cmp rdx, rdi
    *(bytes<0>*)<sym> = v5406;

    // 0x1810acfe0: cmp rdx, rdi
    *(bytes<0>*)<sym> = v5516;

    // 0x1810acfea: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810ad000: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ad021: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5633;

    // 0x1810ad028: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5652;

    // 0x1810ad02f: cmp r9, rdi
    *(bytes<0>*)<sym> = v5652;

    // 0x1810ad035: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810ad03e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5702;

    // 0x1810ad296: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x598628da318243e9;

    // 0x1810ad2a6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6447;

    // 0x1810ad2d9: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x90;
    *(uint8_t*)0x7fff001fed16 = 0x72;
    *(uint8_t*)0x7fff001fed15 = 0x11;
    *(uint8_t*)0x7fff001fed14 = 0xb;
    *(uint8_t*)0x7fff001fed13 = 0xe2;
    *(uint8_t*)0x7fff001fed12 = 0x6;
    *(uint8_t*)0x7fff001fed11 = 0x2b;
    *(uint64_t*)0x7fff001fed10 = v6518;

    // 0x1810ad341: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6640;

    // 0x1810ad34c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6665;

    // 0x1810ad356: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6678;

    // 0x1810ad3d4: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6830;

    // 0x1810ad3e7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xee59868a41288464;

    // 0x1810ad42b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x21ece924a0710949;

    // 0x1810ad46d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd9fc6845fbaaa1e6;

    // 0x1810ad4b8: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0xd7;
    *(uint8_t*)0x7fff001fed2e = 0x33;
    *(uint8_t*)0x7fff001fed2d = 0x92;
    *(uint8_t*)0x7fff001fed2c = 0x19;
    *(uint8_t*)0x7fff001fed2b = 0x2f;
    *(uint8_t*)0x7fff001fed2a = 0xb4;
    *(uint8_t*)0x7fff001fed29 = 0xf9;
    *(uint64_t*)0x7fff001fed28 = v7112;

    // 0x1810ad4f5: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7094;

    // 0x1810ad500: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x1e;
    *(uint8_t*)0x7fff001fedfe = 0x96;
    *(uint8_t*)0x7fff001fedfd = 0xa6;
    *(uint8_t*)0x7fff001fedfc = 0x58;
    *(uint8_t*)0x7fff001fedfb = 0x22;
    *(uint8_t*)0x7fff001fedfa = 0x2e;
    *(uint8_t*)0x7fff001fedf9 = 0xfe;
    *(uint64_t*)0x7fff001fedf8 = v7217;

    // 0x1810ad557: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v7329;

    // 0x1810ad562: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t356;
    *(uint8_t*)0x7fff001fed86 = t357;
    *(uint8_t*)0x7fff001fed85 = t358;
    *(uint8_t*)0x7fff001fed84 = t359;
    *(uint8_t*)0x7fff001fed83 = t360;
    *(uint8_t*)0x7fff001fed82 = t361;
    *(uint8_t*)0x7fff001fed81 = t362;
    *(uint64_t*)0x7fff001fed80 = v7351;

    // 0x1810ad58d: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7043;

    // 0x1810ad599: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ad5a0: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810ad5c6: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ad618: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ad61f: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810ad649: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ad6b8: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xb2;
    *(uint8_t*)0x7fff001fedbe = 0xf;
    *(uint8_t*)0x7fff001fedbd = 0x2f;
    *(uint8_t*)0x7fff001fedbc = 0xa3;
    *(uint8_t*)0x7fff001fedbb = 0xd6;
    *(uint8_t*)0x7fff001fedba = 0xf1;
    *(uint8_t*)0x7fff001fedb9 = 0x8f;
    *(uint64_t*)0x7fff001fedb8 = v7876;

    // 0x1810ad6c3: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xbd;
    *(uint8_t*)0x7fff001fedb6 = 0xc;
    *(uint8_t*)0x7fff001fedb5 = 0x31;
    *(uint8_t*)0x7fff001fedb4 = 0x8a;
    *(uint8_t*)0x7fff001fedb3 = 0x75;
    *(uint8_t*)0x7fff001fedb2 = 0xf6;
    *(uint8_t*)0x7fff001fedb1 = 0xd9;
    *(uint64_t*)0x7fff001fedb0 = v7898;

    // 0x1810ad6ca: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xf;
    *(uint8_t*)0x7fff001fedc6 = 0x3;
    *(uint8_t*)0x7fff001fedc5 = 0x1e;
    *(uint8_t*)0x7fff001fedc4 = 0x29;
    *(uint8_t*)0x7fff001fedc3 = 0xa3;
    *(uint8_t*)0x7fff001fedc2 = 0x7;
    *(uint8_t*)0x7fff001fedc1 = 0x56;
    *(uint64_t*)0x7fff001fedc0 = v7913;

    // 0x1810ad6f2: or ecx, eax
    *(bytes<0>*)<sym> = t363;

    // 0x1810ad6f4: lea r11d, [r9 + rax]
    *(bytes<0>*)<sym> = t364;

    // 0x1810ad6fb: sub r11d, ecx
    *(bytes<0>*)<sym> = t365;

    // 0x1810ad706: and r12d, edi
    *(bytes<0>*)<sym> = t366;

    // 0x1810ad709: and r11d, edi
    *(bytes<0>*)<sym> = t367;

    // 0x1810ad713: and eax, 7
    *(bytes<0>*)<sym> = t368;

    // 0x1810ad721: cmp dword ptr [rbp - 0x98], r12d
    *(bytes<0>*)<sym> = t369;

    // 0x1810ad72e: cmp r11d, r12d
    *(bytes<0>*)<sym> = t370;

    // 0x1810ad73c: add r12d, ecx
    *(bytes<0>*)<sym> = t371;

    // 0x1810ad742: sub r12d, ebx
    *(bytes<0>*)<sym> = t372;

    // 0x1810ad745: sub r12d, r15d
    *(bytes<0>*)<sym> = t373;

    // 0x1810ad757: and eax, edi
    *(bytes<0>*)<sym> = t374;

    // 0x1810ad759: and edx, edi
    *(bytes<0>*)<sym> = t375;

    // 0x1810ad75b: cmp r13d, eax
    *(bytes<0>*)<sym> = t376;

    // 0x1810ad762: add r9d, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x1810ad765: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t378;

    // 0x1810ad776: cmp edx, eax
    *(bytes<0>*)<sym> = t379;

    // 0x1810ad77b: add ebx, r15d
    *(bytes<0>*)<sym> = t380;

    // 0x1810ad77e: neg ebx
    *(bytes<0>*)<sym> = t381;

    // 0x1810ad780: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t382;

    // 0x1810ad795: movzx eax, cl
    *(bytes<0>*)<sym> = t383;
    *(bytes<0>*)<sym> = t384;

    // 0x1810ad7fe: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ad804: cmp rax, r9
    *(bytes<0>*)<sym> = v8343;

    // 0x1810ad83e: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1810ad850: cmp rbx, r10
    *(bytes<0>*)<sym> = v8447;

    // 0x1810ad8f0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t385;
    *(uint8_t*)0x7fff001fed9e = t386;
    *(uint8_t*)0x7fff001fed9d = t387;
    *(uint8_t*)0x7fff001fed9c = t388;
    *(uint8_t*)0x7fff001fed9b = t389;
    *(uint8_t*)0x7fff001fed9a = t390;
    *(uint8_t*)0x7fff001fed99 = t391;
    *(uint64_t*)0x7fff001fed98 = v8710;

    // 0x1810ad8fe: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t392;
    *(uint8_t*)0x7fff001fed96 = t393;
    *(uint8_t*)0x7fff001fed95 = t394;
    *(uint8_t*)0x7fff001fed94 = t395;
    *(uint8_t*)0x7fff001fed93 = t396;
    *(uint8_t*)0x7fff001fed92 = t397;
    *(uint8_t*)0x7fff001fed91 = t398;
    *(uint64_t*)0x7fff001fed90 = v8732;

    // 0x1810ad92f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t399;
    *(uint8_t*)0x7fff001fed8e = t400;
    *(uint8_t*)0x7fff001fed8d = t401;
    *(uint8_t*)0x7fff001fed8c = t402;
    *(uint8_t*)0x7fff001fed8b = t403;
    *(uint8_t*)0x7fff001fed8a = t404;
    *(uint8_t*)0x7fff001fed89 = t405;
    *(uint64_t*)0x7fff001fed88 = v8817;

    // 0x1810ad949: cmp esi, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ad964: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ad9ec: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9041;

    // 0x1810ada0c: cmp r9, r8
    *(bytes<0>*)<sym> = v9076;

    // 0x1810ada9a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xe2;
    *(uint8_t*)0x7fff001fee06 = 0x89;
    *(uint8_t*)0x7fff001fee05 = 0xda;
    *(uint8_t*)0x7fff001fee04 = 0xc5;
    *(uint8_t*)0x7fff001fee03 = 0xb7;
    *(uint8_t*)0x7fff001fee02 = 0x32;
    *(uint8_t*)0x7fff001fee01 = 0xdc;
    *(uint64_t*)0x7fff001fee00 = v9276;

    // 0x1810adad7: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xbb;
    *(uint8_t*)0x7fff001feda6 = 0xc2;
    *(uint8_t*)0x7fff001feda5 = 0x24;
    *(uint8_t*)0x7fff001feda4 = 0x36;
    *(uint8_t*)0x7fff001feda3 = 0x56;
    *(uint8_t*)0x7fff001feda2 = 0x74;
    *(uint8_t*)0x7fff001feda1 = 0xc;
    *(uint64_t*)0x7fff001feda0 = v9296;

    // 0x1810adae2: and esi, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x1810adb14: cmp r15, rdx
    *(bytes<0>*)<sym> = t407;

    // 0x1810adb17: adc edi, eax
    *(bytes<0>*)<sym> = t408;

    // 0x1810adb1c: cmp r15, rbx
    *(bytes<0>*)<sym> = t409;

    // 0x1810adb1f: sbb edi, esi
    *(bytes<0>*)<sym> = t410;

    // 0x1810adb8e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9651;

    // 0x1810adb9c: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t411;
    *(uint8_t*)0x7fff001fed76 = t412;
    *(uint8_t*)0x7fff001fed75 = t413;
    *(uint8_t*)0x7fff001fed74 = t414;
    *(uint8_t*)0x7fff001fed73 = t415;
    *(uint8_t*)0x7fff001fed72 = t416;
    *(uint8_t*)0x7fff001fed71 = t417;
    *(uint64_t*)0x7fff001fed70 = v9681;

    // 0x1810adbea: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9745;

    // 0x1810add33: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1e;
    *(uint8_t*)0x7fff001fee46 = 0x96;
    *(uint8_t*)0x7fff001fee45 = 0xa6;
    *(uint8_t*)0x7fff001fee44 = 0x58;
    *(uint8_t*)0x7fff001fee43 = 0x22;
    *(uint8_t*)0x7fff001fee42 = 0x2e;
    *(uint8_t*)0x7fff001fee41 = 0xfe;
    *(uint64_t*)0x7fff001fee40 = v10230;

    // 0x1810add3e: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
    *(uint64_t*)0x7fff001fee48 = v10243;

    // 0x1810add43: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t425;
    *(uint8_t*)0x7fff001fee7e = t426;
    *(uint8_t*)0x7fff001fee7d = t427;
    *(uint8_t*)0x7fff001fee7c = t428;
    *(uint8_t*)0x7fff001fee7b = t429;
    *(uint8_t*)0x7fff001fee7a = t430;
    *(uint8_t*)0x7fff001fee79 = t431;
    *(uint64_t*)0x7fff001fee78 = v8644;

    // 0x1810add4f: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t432;
    *(uint8_t*)0x7fff001feebe = t433;
    *(uint8_t*)0x7fff001feebd = t434;
    *(uint8_t*)0x7fff001feebc = t435;
    *(uint8_t*)0x7fff001feebb = t436;
    *(uint8_t*)0x7fff001feeba = t437;
    *(uint8_t*)0x7fff001feeb9 = t438;
    *(uint64_t*)0x7fff001feeb8 = v10267;

    // 0x1810add54: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t439;
    *(uint8_t*)0x7fff001feec6 = t440;
    *(uint8_t*)0x7fff001feec5 = t441;
    *(uint8_t*)0x7fff001feec4 = t442;
    *(uint8_t*)0x7fff001feec3 = t443;
    *(uint8_t*)0x7fff001feec2 = t444;
    *(uint8_t*)0x7fff001feec1 = t445;
    *(uint64_t*)0x7fff001feec0 = v9616;

    // 0x1810add63: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t446;
    *(uint8_t*)0x7fff001feee6 = t447;
    *(uint8_t*)0x7fff001feee5 = t448;
    *(uint8_t*)0x7fff001feee4 = t449;
    *(uint8_t*)0x7fff001feee3 = t450;
    *(uint8_t*)0x7fff001feee2 = t451;
    *(uint8_t*)0x7fff001feee1 = t452;
    *(uint64_t*)0x7fff001feee0 = v10291;

    // 0x1810add6b: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t453;
    *(uint8_t*)0x7fff001feefe = t454;
    *(uint8_t*)0x7fff001feefd = t455;
    *(uint8_t*)0x7fff001feefc = t456;
    *(uint8_t*)0x7fff001feefb = t457;
    *(uint8_t*)0x7fff001feefa = t458;
    *(uint8_t*)0x7fff001feef9 = t459;
    *(uint64_t*)0x7fff001feef8 = v9810;

    // 0x1810add73: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t460;
    *(uint8_t*)0x7fff001fef0e = t461;
    *(uint8_t*)0x7fff001fef0d = t462;
    *(uint8_t*)0x7fff001fef0c = t463;
    *(uint8_t*)0x7fff001fef0b = t464;
    *(uint8_t*)0x7fff001fef0a = t465;
    *(uint8_t*)0x7fff001fef09 = t466;
    *(uint64_t*)0x7fff001fef08 = v10124;

    // 0x1810add7b: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t467;
    *(uint8_t*)0x7fff001fef36 = t468;
    *(uint8_t*)0x7fff001fef35 = t469;
    *(uint8_t*)0x7fff001fef34 = t470;
    *(uint8_t*)0x7fff001fef33 = t471;
    *(uint8_t*)0x7fff001fef32 = t472;
    *(uint8_t*)0x7fff001fef31 = t473;
    *(uint64_t*)0x7fff001fef30 = v10197;

    // 0x1810addae: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t474;
    *(uint8_t*)0x7fff001fef66 = t475;
    *(uint8_t*)0x7fff001fef65 = t476;
    *(uint8_t*)0x7fff001fef64 = t477;
    *(uint8_t*)0x7fff001fef63 = t478;
    *(uint8_t*)0x7fff001fef62 = t479;
    *(uint8_t*)0x7fff001fef61 = t480;
    *(uint64_t*)0x7fff001fef60 = v10390;

    // 0x1810addda: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0xbb;
    *(uint8_t*)0x7fff001fefb6 = 0xc2;
    *(uint8_t*)0x7fff001fefb5 = 0x24;
    *(uint8_t*)0x7fff001fefb4 = 0x36;
    *(uint8_t*)0x7fff001fefb3 = 0x56;
    *(uint8_t*)0x7fff001fefb2 = 0x74;
    *(uint8_t*)0x7fff001fefb1 = 0xc;
    *(uint64_t*)0x7fff001fefb0 = v10433;

    // 0x1810addfd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10460;

    // 0x1810ade20: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10487;

    // 0x1810ade54: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10532;

    // 0x1810ade70: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v10561;

    // 0x1803c201a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1803c201f;

    // 0x1803c2027: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x1803c202c;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t481;
    *(uint8_t*)0x7fff001feff6 = t482;
    *(uint8_t*)0x7fff001feff5 = t483;
    *(uint8_t*)0x7fff001feff4 = t484;
    *(uint8_t*)0x7fff001feff3 = t485;
    *(uint8_t*)0x7fff001feff2 = t486;
    *(uint8_t*)0x7fff001feff1 = t487;
    *(uint64_t*)0x7fff001feff0 = v10778;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t488;
    *(uint8_t*)0x7fff001fefee = t489;
    *(uint8_t*)0x7fff001fefed = t490;
    *(uint8_t*)0x7fff001fefec = t491;
    *(uint8_t*)0x7fff001fefeb = t492;
    *(uint8_t*)0x7fff001fefea = t493;
    *(uint8_t*)0x7fff001fefe9 = t494;
    *(uint64_t*)0x7fff001fefe8 = v10782;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t495;
    *(uint8_t*)0x7fff001fefe6 = t496;
    *(uint8_t*)0x7fff001fefe5 = t497;
    *(uint8_t*)0x7fff001fefe4 = t498;
    *(uint8_t*)0x7fff001fefe3 = t499;
    *(uint8_t*)0x7fff001fefe2 = t500;
    *(uint8_t*)0x7fff001fefe1 = t501;
    *(uint64_t*)0x7fff001fefe0 = v10802;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10792;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t502;
    *(uint8_t*)0x7fff001fefd6 = t503;
    *(uint8_t*)0x7fff001fefd5 = t504;
    *(uint8_t*)0x7fff001fefd4 = t505;
    *(uint8_t*)0x7fff001fefd3 = t506;
    *(uint8_t*)0x7fff001fefd2 = t507;
    *(uint8_t*)0x7fff001fefd1 = t508;
    *(uint64_t*)0x7fff001fefd0 = v10798;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t509;
    *(uint8_t*)0x7fff001fefce = t510;
    *(uint8_t*)0x7fff001fefcd = t511;
    *(uint8_t*)0x7fff001fefcc = t512;
    *(uint8_t*)0x7fff001fefcb = t513;
    *(uint8_t*)0x7fff001fefca = t514;
    *(uint8_t*)0x7fff001fefc9 = t515;
    *(uint64_t*)0x7fff001fefc8 = v10756;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t516;
    *(uint8_t*)0x7fff001fefc6 = t517;
    *(uint8_t*)0x7fff001fefc5 = t518;
    *(uint8_t*)0x7fff001fefc4 = t519;
    *(uint8_t*)0x7fff001fefc3 = t520;
    *(uint8_t*)0x7fff001fefc2 = t521;
    *(uint8_t*)0x7fff001fefc1 = t522;
    *(uint64_t*)0x7fff001fefc0 = v10790;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x37cd79789aa9db5a: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t523;
    *(uint8_t*)0x37cd79789aa9db5a = t523;

    // 0x37cd79789aa9db5c: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t524;
    *(uint8_t*)0x37cd79789aa9db5a = t524;

    // 0x37cd79789aa9db5e: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t525;
    *(uint8_t*)0x37cd79789aa9db5a = t525;

    // 0x37cd79789aa9db60: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t526;
    *(uint8_t*)0x37cd79789aa9db5a = t526;

    // 0x37cd79789aa9db62: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t527;
    *(uint8_t*)0x37cd79789aa9db5a = t527;

    // 0x37cd79789aa9db64: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t528;
    *(uint8_t*)0x37cd79789aa9db5a = t528;

    // 0x37cd79789aa9db66: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t529;
    *(uint8_t*)0x37cd79789aa9db5a = t529;

    // 0x37cd79789aa9db68: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t530;
    *(uint8_t*)0x37cd79789aa9db5a = t530;

    // 0x37cd79789aa9db6a: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t531;
    *(uint8_t*)0x37cd79789aa9db5a = t531;

    // 0x37cd79789aa9db6c: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t532;
    *(uint8_t*)0x37cd79789aa9db5a = t532;

    // 0x37cd79789aa9db6e: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t533;
    *(uint8_t*)0x37cd79789aa9db5a = t533;

    // 0x37cd79789aa9db70: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t534;
    *(uint8_t*)0x37cd79789aa9db5a = t534;

    // 0x37cd79789aa9db72: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t535;
    *(uint8_t*)0x37cd79789aa9db5a = t535;

    // 0x37cd79789aa9db74: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t536;
    *(uint8_t*)0x37cd79789aa9db5a = t536;

    // 0x37cd79789aa9db76: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t537;
    *(uint8_t*)0x37cd79789aa9db5a = t537;

    // 0x37cd79789aa9db78: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t538;
    *(uint8_t*)0x37cd79789aa9db5a = t538;

    // 0x37cd79789aa9db7a: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t539;
    *(uint8_t*)0x37cd79789aa9db5a = t539;

    // 0x37cd79789aa9db7c: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t540;
    *(uint8_t*)0x37cd79789aa9db5a = t540;

    // 0x37cd79789aa9db7e: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t541;
    *(uint8_t*)0x37cd79789aa9db5a = t541;

    // 0x37cd79789aa9db80: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t542;
    *(uint8_t*)0x37cd79789aa9db5a = t542;

    // 0x37cd79789aa9db82: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t543;
    *(uint8_t*)0x37cd79789aa9db5a = t543;

    // 0x37cd79789aa9db84: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t544;
    *(uint8_t*)0x37cd79789aa9db5a = t544;

    // 0x37cd79789aa9db86: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t545;
    *(uint8_t*)0x37cd79789aa9db5a = t545;

    // 0x37cd79789aa9db88: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t546;
    *(uint8_t*)0x37cd79789aa9db5a = t546;

    // 0x37cd79789aa9db8a: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t547;
    *(uint8_t*)0x37cd79789aa9db5a = t547;

    // 0x37cd79789aa9db8c: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t548;
    *(uint8_t*)0x37cd79789aa9db5a = t548;

    // 0x37cd79789aa9db8e: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t549;
    *(uint8_t*)0x37cd79789aa9db5a = t549;

    // 0x37cd79789aa9db90: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t550;
    *(uint8_t*)0x37cd79789aa9db5a = t550;

    // 0x37cd79789aa9db92: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t551;
    *(uint8_t*)0x37cd79789aa9db5a = t551;

    // 0x37cd79789aa9db94: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t552;
    *(uint8_t*)0x37cd79789aa9db5a = t552;

    // 0x37cd79789aa9db96: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t553;
    *(uint8_t*)0x37cd79789aa9db5a = t553;

    // 0x37cd79789aa9db98: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t554;
    *(uint8_t*)0x37cd79789aa9db5a = t554;

    // 0x37cd79789aa9db9a: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t555;
    *(uint8_t*)0x37cd79789aa9db5a = t555;

    // 0x37cd79789aa9db9c: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t556;
    *(uint8_t*)0x37cd79789aa9db5a = t556;

    // 0x37cd79789aa9db9e: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t557;
    *(uint8_t*)0x37cd79789aa9db5a = t557;

    // 0x37cd79789aa9dba0: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t558;
    *(uint8_t*)0x37cd79789aa9db5a = t558;

    // 0x37cd79789aa9dba2: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t559;
    *(uint8_t*)0x37cd79789aa9db5a = t559;

    // 0x37cd79789aa9dba4: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t560;
    *(uint8_t*)0x37cd79789aa9db5a = t560;

    // 0x37cd79789aa9dba6: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t561;
    *(uint8_t*)0x37cd79789aa9db5a = t561;

    // 0x37cd79789aa9dba8: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t562;
    *(uint8_t*)0x37cd79789aa9db5a = t562;

    // 0x37cd79789aa9dbaa: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t563;
    *(uint8_t*)0x37cd79789aa9db5a = t563;
```
