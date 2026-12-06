# Devirtualized pseudocode — chain driver_14042d33f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d33f` |
| seed | `0xf73c4c619ed7dd1c` |
| insns_emulated | `4000` |
| expected_insns | `1591` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2581e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1517 |
| raw mem_writes | 6123 |
| stmts after lifting | 3100 |
| constant-only writes before fold | 1967 |
| constant-only writes after fold  | 1967 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 1243 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25820
```

## CSE common sub-expressions

```
    t1 = (v6236 - v6232)
    t2 = (v6271 + v6263)
    t3 = zext<?>(v6396)
    t4 = concat(extract<63:16>(v6397), zext<16>(extract<7:0>(v6388)))
    t5 = concat(extract<63:8>(v6399), extract<7:0>(v6388))
    t6 = (v7103 - v7105)
    t7 = (v7107 - v7096)
    t8 = (v7123 + v7115)
    t9 = (v7148 - v7133)
   t10 = (v7164 + v7156)
   t11 = (v7174 + v7133)
   t12 = (v7190 + v7182)
   t13 = (v7200 + v7202)
   t14 = -(v8591)
   t15 = (v8587 - v8615)
   t16 = -(v8615)
   t17 = (v8665 + v8699)
   t18 = (v8667 - v8699)
   t19 = (v8735 + v8703)
   t20 = (v8771 - v8773)
   t21 = (v8787 * v8773)
   t22 = (v8789 - v8783)
   t23 = (v8783 + v8773)
   t24 = -(v8807)
   t25 = (v8825 - v8773)
   t26 = (v8837 + v8829)
   t27 = (v8849 + v8829)
   t28 = (v8856 - v8864)
   t29 = (v8876 + v8868)
   t30 = (v8827 - v8864)
   t31 = (v8886 + v8864)
   t32 = (v8924 + v8932)
   t33 = (v8980 & v8978)
   t34 = (v8968 & v8978)
   t35 = (v9005 >> 0x26)
   t36 = zext<?>(v9016)
   t37 = zext<?>(v9032)
   t38 = zext<?>(v9056)
   t39 = (v9057 << 0x26)
   t40 = (v9094 - v9087)
   t41 = (v9112 * v9087)
   t42 = (v9114 - v9108)
   t43 = (v9106 - v9108)
   t44 = (v9108 + v9087)
   t45 = (v9205 + v9146)
   t46 = (v9228 - v9087)
   t47 = (v9244 * v9087)
   t48 = (v9246 - v9240)
   t49 = zext<?>(v9272)
   t50 = zext<?>(v9280)
   t51 = (v9293 - v9262)
   t52 = (v9262 + v9087)
   t53 = (v9318 + v9303)
   t54 = zext<?>(v9339)
   t55 = zext<?>(v9344)
   t56 = zext<?>(v9352)
   t57 = (v9367 >> 0x1d)
   t58 = zext<?>(v9376)
   t59 = zext<?>(v9379)
   t60 = zext<?>(v9398)
   t61 = zext<?>(v9401)
   t62 = concat(0x0, (((~(v9435) & ~(v9439)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v9453)
   t64 = zext<?>(v9469)
   t65 = zext<?>(v9478)
   t66 = (v9470 << 0x1d)
   t67 = (v8957 >> 0x3a)
   t68 = concat(0x0, extract<7:0>(v9507))
   t69 = concat(extract<63:8>(v9380), 0x0)
   t70 = concat(extract<63:8>(v9454), (((~(v9566) & ~(v9570)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v9574)
   t72 = zext<?>(v9583)
   t73 = concat(extract<63:8>(v9584), ((v9597 == 1) ? 0x1 : 0x0))
   t74 = concat(0x0, ((((~(v9435) & ~(v9439)) == 1) ? 0x1 : 0x0) & ((v9597 == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, (((((~(v9435) & ~(v9439)) == 1) ? 0x1 : 0x0) & ((v9597 == 1) ? 0x1 : 0x0)) | (((~(v9566) & ~(v9570)) == 1) ? 0x1 : 0x0)))
   t76 = concat(0x0, ((((((~(v9435) & ~(v9439)) == 1) ? 0x1 : 0x0) & ((v9597 == 1) ? 0x1 : 0x0)) | (((~(v9566) & ~(v9570)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9507)))
   t77 = concat(0x0, (extract<7:0>(v9507) - ((((((~(v9435) & ~(v9439)) == 1) ? 0x1 : 0x0) & ((v9597 == 1) ? 0x1 : 0x0)) | (((~(v9566) & ~(v9570)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9507))))
   t78 = (v9493 & v9647)
   t79 = (v9649 - v9262)
   t80 = (v9656 - v9087)
   t81 = zext<?>(v9673)
   t82 = (v9674 << 0x3a)
   t83 = (v9664 + v9676)
   t84 = (v9683 - v9303)
   t85 = (v9699 + v9320)
   t86 = (v10002 * v10004)
   t87 = (v10030 * v10028)
   t88 = (v10032 + v10006)
   t89 = (v10063 & 0xffffffffffffff00)
   t90 = (v10072 + v10065)
   t91 = (v10024 * v10000)
   t92 = (v10086 * v10004)
   t93 = (v10088 + v10082)
   t94 = (v10074 + v10092)
   t95 = (v10114 + v10092)
   t96 = (v10121 - v10108)
   t97 = (v10137 + v10129)
   t98 = (v10004 * v10028)
   t99 = (v10082 - v10108)
  t100 = (v10155 + v10151)
  t101 = (v10163 - v10147)
  t102 = (v10108 + v10036)
  t103 = (v10183 + v10147)
  t104 = (v10191 + v10179)
  t105 = concat(extract<63:8>(v10129), 0x1)
  t106 = concat(extract<63:8>(v10129), 0x0)
  t107 = -(v10303)
  t108 = (v10468 - v10303)
  t109 = (v10506 + v10498)
  t110 = (v10520 + v10516)
  t111 = (v10530 - v10516)
  t112 = (v10548 + v10532)
  t113 = (v11164 * v11162)
  t114 = (v11170 >> 0x20)
  t115 = (v11179 >> 0x3c)
  t116 = (v11172 >> (zext<64>(extract<7:0>(v11181)) & 0x3f))
  t117 = (v11188 ^ v11166)
  t118 = (v11197 * v11162)
  t119 = (v11204 ^ v11158)
  t120 = (v11160 << 0x30)
  t121 = (v11215 | v11054)
  t122 = (v11229 * v11208)
  t123 = -(v11231)
  t124 = (v11247 * v11208)
  t125 = (v11253 ^ v11158)
  t126 = (v11255 ^ v11249)
  t127 = (v11269 * v11208)
  t128 = (v11275 - v11271)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2050)
  t137 = extract<55:48>(v2050)
  t138 = extract<47:40>(v2050)
  t139 = extract<39:32>(v2050)
  t140 = extract<31:24>(v2050)
  t141 = extract<23:16>(v2050)
  t142 = extract<15:8>(v2050)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2403)
  t193 = extract<55:48>(v2403)
  t194 = extract<47:40>(v2403)
  t195 = extract<39:32>(v2403)
  t196 = extract<31:24>(v2403)
  t197 = extract<23:16>(v2403)
  t198 = extract<15:8>(v2403)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v3746)
  t214 = extract<55:48>(v3746)
  t215 = extract<47:40>(v3746)
  t216 = extract<39:32>(v3746)
  t217 = extract<31:24>(v3746)
  t218 = extract<23:16>(v3746)
  t219 = extract<15:8>(v3746)
  t220 = extract<63:56>(v3759)
  t221 = extract<55:48>(v3759)
  t222 = extract<47:40>(v3759)
  t223 = extract<39:32>(v3759)
  t224 = extract<31:24>(v3759)
  t225 = extract<23:16>(v3759)
  t226 = extract<15:8>(v3759)
  t227 = extract<63:56>(v3772)
  t228 = extract<55:48>(v3772)
  t229 = extract<47:40>(v3772)
  t230 = extract<39:32>(v3772)
  t231 = extract<31:24>(v3772)
  t232 = extract<23:16>(v3772)
  t233 = extract<15:8>(v3772)
  t234 = extract<63:56>(v3800)
  t235 = extract<55:48>(v3800)
  t236 = extract<47:40>(v3800)
  t237 = extract<39:32>(v3800)
  t238 = extract<31:24>(v3800)
  t239 = extract<23:16>(v3800)
  t240 = extract<15:8>(v3800)
  t241 = extract<63:56>(v3813)
  t242 = extract<55:48>(v3813)
  t243 = extract<47:40>(v3813)
  t244 = extract<39:32>(v3813)
  t245 = extract<31:24>(v3813)
  t246 = extract<23:16>(v3813)
  t247 = extract<15:8>(v3813)
  t248 = extract<63:56>(v3826)
  t249 = extract<55:48>(v3826)
  t250 = extract<47:40>(v3826)
  t251 = extract<39:32>(v3826)
  t252 = extract<31:24>(v3826)
  t253 = extract<23:16>(v3826)
  t254 = extract<15:8>(v3826)
  t255 = extract<63:56>(v3852)
  t256 = extract<55:48>(v3852)
  t257 = extract<47:40>(v3852)
  t258 = extract<39:32>(v3852)
  t259 = extract<31:24>(v3852)
  t260 = extract<23:16>(v3852)
  t261 = extract<15:8>(v3852)
  t262 = extract<63:56>(v3878)
  t263 = extract<55:48>(v3878)
  t264 = extract<47:40>(v3878)
  t265 = extract<39:32>(v3878)
  t266 = extract<31:24>(v3878)
  t267 = extract<23:16>(v3878)
  t268 = extract<15:8>(v3878)
  t269 = extract<63:56>(v3891)
  t270 = extract<55:48>(v3891)
  t271 = extract<47:40>(v3891)
  t272 = extract<39:32>(v3891)
  t273 = extract<31:24>(v3891)
  t274 = extract<23:16>(v3891)
  t275 = extract<15:8>(v3891)
  t276 = extract<63:56>(v6277)
  t277 = extract<55:48>(v6277)
  t278 = extract<47:40>(v6277)
  t279 = extract<39:32>(v6277)
  t280 = extract<31:24>(v6277)
  t281 = extract<23:16>(v6277)
  t282 = extract<15:8>(v6277)
  t283 = extract<31:0>(v6388)
  t284 = extract<7:0>(v6388)
  t285 = extract<63:56>(v7246)
  t286 = extract<55:48>(v7246)
  t287 = extract<47:40>(v7246)
  t288 = extract<39:32>(v7246)
  t289 = extract<31:24>(v7246)
  t290 = extract<23:16>(v7246)
  t291 = extract<15:8>(v7246)
  t292 = extract<63:56>(v8752)
  t293 = extract<55:48>(v8752)
  t294 = extract<47:40>(v8752)
  t295 = extract<39:32>(v8752)
  t296 = extract<31:24>(v8752)
  t297 = extract<23:16>(v8752)
  t298 = extract<15:8>(v8752)
  t299 = extract<63:56>(v8936)
  t300 = extract<55:48>(v8936)
  t301 = extract<47:40>(v8936)
  t302 = extract<39:32>(v8936)
  t303 = extract<31:24>(v8936)
  t304 = extract<23:16>(v8936)
  t305 = extract<15:8>(v8936)
  t306 = extract<31:0>(v9007)
  t307 = (v8989 - v8982)
  t308 = (extract<31:0>(v9007) + zext<?>(v9026))
  t309 = (v9032 - (v9016 + zext<?>(v9050)))
  t310 = extract<63:56>(v9067)
  t311 = extract<55:48>(v9067)
  t312 = extract<47:40>(v9067)
  t313 = extract<39:32>(v9067)
  t314 = extract<31:24>(v9067)
  t315 = extract<23:16>(v9067)
  t316 = extract<15:8>(v9067)
  t317 = extract<63:56>(v9209)
  t318 = extract<55:48>(v9209)
  t319 = extract<47:40>(v9209)
  t320 = extract<39:32>(v9209)
  t321 = extract<31:24>(v9209)
  t322 = extract<23:16>(v9209)
  t323 = extract<15:8>(v9209)
  t324 = extract<31:0>(v8957)
  t325 = extract<63:56>(v9303)
  t326 = extract<55:48>(v9303)
  t327 = extract<47:40>(v9303)
  t328 = extract<39:32>(v9303)
  t329 = extract<31:24>(v9303)
  t330 = extract<23:16>(v9303)
  t331 = extract<15:8>(v9303)
  t332 = extract<63:56>(v9320)
  t333 = extract<55:48>(v9320)
  t334 = extract<47:40>(v9320)
  t335 = extract<39:32>(v9320)
  t336 = extract<31:24>(v9320)
  t337 = extract<23:16>(v9320)
  t338 = extract<15:8>(v9320)
  t339 = (v9339 & 0x1fffffff)
  t340 = (v9280 & 0x1fffffff)
  t341 = extract<31:0>(v9369)
  t342 = (v9376 & 0x1fffffff)
  t343 = -(v9352)
  t344 = (v9398 & 0x1fffffff)
  t345 = -(extract<31:0>(v9441))
  t346 = (0x1fffffff & v9469)
  t347 = (v9478 - v9453)
  t348 = (v9401 + extract<31:0>(v9441))
  t349 = -(v9574)
  t350 = (v9583 & 0x1fffffff)
  t351 = (extract<7:0>(v9507) - ((((((~(v9435) & ~(v9439)) == 1) ? 0x1 : 0x0) & ((v9597 == 1) ? 0x1 : 0x0)) | (((~(v9566) & ~(v9570)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9507)))
  t352 = zext<?>(v9672)
  t353 = extract<63:56>(v10346)
  t354 = extract<55:48>(v10346)
  t355 = extract<47:40>(v10346)
  t356 = extract<39:32>(v10346)
  t357 = extract<31:24>(v10346)
  t358 = extract<23:16>(v10346)
  t359 = extract<15:8>(v10346)
  t360 = extract<63:56>(v10359)
  t361 = extract<55:48>(v10359)
  t362 = extract<47:40>(v10359)
  t363 = extract<39:32>(v10359)
  t364 = extract<31:24>(v10359)
  t365 = extract<23:16>(v10359)
  t366 = extract<15:8>(v10359)
  t367 = extract<63:56>(v10372)
  t368 = extract<55:48>(v10372)
  t369 = extract<47:40>(v10372)
  t370 = extract<39:32>(v10372)
  t371 = extract<31:24>(v10372)
  t372 = extract<23:16>(v10372)
  t373 = extract<15:8>(v10372)
  t374 = extract<63:56>(v9703)
  t375 = extract<55:48>(v9703)
  t376 = extract<47:40>(v9703)
  t377 = extract<39:32>(v9703)
  t378 = extract<31:24>(v9703)
  t379 = extract<23:16>(v9703)
  t380 = extract<15:8>(v9703)
  t381 = extract<63:56>(v9943)
  t382 = extract<55:48>(v9943)
  t383 = extract<47:40>(v9943)
  t384 = extract<39:32>(v9943)
  t385 = extract<31:24>(v9943)
  t386 = extract<23:16>(v9943)
  t387 = extract<15:8>(v9943)
  t388 = extract<63:56>(v10199)
  t389 = extract<55:48>(v10199)
  t390 = extract<47:40>(v10199)
  t391 = extract<39:32>(v10199)
  t392 = extract<31:24>(v10199)
  t393 = extract<23:16>(v10199)
  t394 = extract<15:8>(v10199)
  t395 = extract<63:56>(v10299)
  t396 = extract<55:48>(v10299)
  t397 = extract<47:40>(v10299)
  t398 = extract<39:32>(v10299)
  t399 = extract<31:24>(v10299)
  t400 = extract<23:16>(v10299)
  t401 = extract<15:8>(v10299)
  t402 = extract<63:56>(v10552)
  t403 = extract<55:48>(v10552)
  t404 = extract<47:40>(v10552)
  t405 = extract<39:32>(v10552)
  t406 = extract<31:24>(v10552)
  t407 = extract<23:16>(v10552)
  t408 = extract<15:8>(v10552)
  t409 = extract<63:56>(v11036)
  t410 = extract<55:48>(v11036)
  t411 = extract<47:40>(v11036)
  t412 = extract<39:32>(v11036)
  t413 = extract<31:24>(v11036)
  t414 = extract<23:16>(v11036)
  t415 = extract<15:8>(v11036)
  t416 = extract<63:56>(v11044)
  t417 = extract<55:48>(v11044)
  t418 = extract<47:40>(v11044)
  t419 = extract<39:32>(v11044)
  t420 = extract<31:24>(v11044)
  t421 = extract<23:16>(v11044)
  t422 = extract<15:8>(v11044)
  t423 = extract<63:56>(v11076)
  t424 = extract<55:48>(v11076)
  t425 = extract<47:40>(v11076)
  t426 = extract<39:32>(v11076)
  t427 = extract<31:24>(v11076)
  t428 = extract<23:16>(v11076)
  t429 = extract<15:8>(v11076)
  t430 = extract<63:56>(v11074)
  t431 = extract<55:48>(v11074)
  t432 = extract<47:40>(v11074)
  t433 = extract<39:32>(v11074)
  t434 = extract<31:24>(v11074)
  t435 = extract<23:16>(v11074)
  t436 = extract<15:8>(v11074)
  t437 = extract<7:0>(v11222)
  t438 = (0x2 * extract<7:0>(v11222))
  t439 = (0x3 * extract<7:0>(v11222))
  t440 = (0x4 * extract<7:0>(v11222))
  t441 = (0x5 * extract<7:0>(v11222))
  t442 = (0x6 * extract<7:0>(v11222))
  t443 = (0x7 * extract<7:0>(v11222))
  t444 = (0x8 * extract<7:0>(v11222))
  t445 = (0x9 * extract<7:0>(v11222))
  t446 = (0xa * extract<7:0>(v11222))
  t447 = (0xb * extract<7:0>(v11222))
  t448 = (0xc * extract<7:0>(v11222))
  t449 = (0xd * extract<7:0>(v11222))
  t450 = (0xe * extract<7:0>(v11222))
  t451 = (0xf * extract<7:0>(v11222))
  t452 = (0x10 * extract<7:0>(v11222))
  t453 = (0x11 * extract<7:0>(v11222))
  t454 = (0x12 * extract<7:0>(v11222))
  t455 = (0x13 * extract<7:0>(v11222))
  t456 = (0x14 * extract<7:0>(v11222))
  t457 = (0x15 * extract<7:0>(v11222))
  t458 = (0x16 * extract<7:0>(v11222))
  t459 = (0x17 * extract<7:0>(v11222))
  t460 = (0x18 * extract<7:0>(v11222))
  t461 = (0x19 * extract<7:0>(v11222))
  t462 = (0x1a * extract<7:0>(v11222))
  t463 = (0x1b * extract<7:0>(v11222))
  t464 = (0x1c * extract<7:0>(v11222))
  t465 = (0x1d * extract<7:0>(v11222))
  t466 = (0x1e * extract<7:0>(v11222))
  t467 = (0x1f * extract<7:0>(v11222))
  t468 = (0x20 * extract<7:0>(v11222))
  t469 = (0x21 * extract<7:0>(v11222))
  t470 = (0x22 * extract<7:0>(v11222))
  t471 = (0x23 * extract<7:0>(v11222))
  t472 = (0x24 * extract<7:0>(v11222))
  t473 = (0x25 * extract<7:0>(v11222))
  t474 = (0x26 * extract<7:0>(v11222))
  t475 = (0x27 * extract<7:0>(v11222))
  t476 = (0x28 * extract<7:0>(v11222))
  t477 = (0x29 * extract<7:0>(v11222))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018368a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428a6edb: mov rbp, rsp
    rbp = v2770;

    // 0x1428a6ee5: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1428a6ef1: mov rax, rcx
    rax = v2794;

    // 0x1428a6ef4: mov r15, rcx
    r15 = v2794;

    // 0x1428a6f01: mov rdi, r10
    rdi = v2792;

    // 0x1428a6f04: xor rdi, rsi
    rdi = v2800;

    // 0x1428a6f0b: mov rcx, rdi
    rcx = v2811;

    // 0x1428a6f12: mov rdx, rdi
    rdx = v2811;

    // 0x1428a6f1c: sub rax, r10
    rax = v2796;

    // 0x1428a6f30: mov rdi, r10
    rdi = v2792;

    // 0x1428a6f33: xor rdi, rsi
    rdi = v2859;

    // 0x1428a6f3a: mov rcx, rdi
    rcx = v2870;

    // 0x1428a6f41: mov r8, rdi
    r8 = v2870;

    // 0x1428a6f55: mov r9, r8
    r9 = v2906;

    // 0x1428a6f6f: mov rdi, r10
    rdi = v2792;

    // 0x1428a6f72: xor rdi, rdx
    rdi = v2928;

    // 0x1428a6f79: mov rcx, rdi
    rcx = v2939;

    // 0x1428a6f80: mov r8, rdi
    r8 = v2939;

    // 0x1428a6faa: or rcx, rsi
    rcx = v2921;

    // 0x1428a6fc1: mov rdi, r10
    rdi = v2792;

    // 0x1428a6fc4: xor rdi, rsi
    rdi = v3033;

    // 0x1428a6fcb: mov rcx, rdi
    rcx = v3044;

    // 0x1428a6fd2: mov r8, rdi
    r8 = v3044;

    // 0x1428a6fdc: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1428a7010: imul rax, rcx
    rax = v2840;

    // 0x1428a7043: mov rdx, rcx
    rdx = v3183;

    // 0x1428a7046: mov r13, rcx
    r13 = v3183;

    // 0x1428a7049: sub rdx, r10
    rdx = v3185;

    // 0x1428a704f: imul rdx, rsi
    rdx = v3197;

    // 0x1428a7084: mov rcx, r10
    rcx = v2792;

    // 0x1428a708d: mov r8, rcx
    r8 = v3279;

    // 0x1428a70a8: mov r8, rdi
    r8 = v3332;

    // 0x1428a70af: or rsi, r8
    rsi = v3270;

    // 0x1428a70b2: mov r8, r10
    r8 = v2792;

    // 0x1428a70df: or rsi, rcx
    rsi = v3405;

    // 0x1428a70ec: mov r11, r10
    r11 = v2792;

    // 0x1428a70ef: mov r8, r10
    r8 = v2792;

    // 0x1428a70f2: xor r8, rdi
    r8 = v3419;

    // 0x1428a70f9: mov rcx, r8
    rcx = v3432;

    // 0x1428a7100: mov r9, r8
    r9 = v3432;

    // 0x1428a710d: mov rbx, r9
    rbx = v3461;

    // 0x1428a711a: xor r10, r9
    r10 = v3470;

    // 0x1428a7121: mov rcx, r10
    rcx = v3479;

    // 0x1428a7128: mov r8, r10
    r8 = v3479;

    // 0x1428a714a: mov r9, r11
    r9 = v3421;

    // 0x1428a714d: xor r9, rdi
    r9 = v3530;

    // 0x1428a7154: mov rcx, r9
    rcx = v3541;

    // 0x1428a715b: mov r10, r9
    r10 = v3541;

    // 0x1428a7190: mov rdi, rsi
    rdi = v3412;

    // 0x1428a7199: or r8, rcx
    r8 = v3572;

    // 0x1428a71b4: mov r9, r11
    r9 = v3421;

    // 0x1428a71bb: xor r9, r8
    r9 = v3652;

    // 0x1428a71c2: mov rcx, r9
    rcx = v3674;

    // 0x1428a71c9: mov r10, r9
    r10 = v3674;

    // 0x1428a71ea: lea rax, [rax + r11]
    rax = v3135;

    // 0x1428a71ee: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1428a71f9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1428a7202: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1428a720e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1428a721a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1428a7222: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1428a7231: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1428a7240: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1428a724f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1428a726d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1428a728b: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1428a729a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1428a72bf: mov rax, r15
    rax = v2798;

    // 0x1428a72ce: imul rax, rcx
    rax = v3930;

    // 0x1428a72e2: mov rcx, r15
    rcx = v2798;

    // 0x1428a7307: imul rax, qword ptr [rbp - 0x50]
    rax = v3962;

    // 0x1428a73c3: mov r11, rdx
    r11 = v4314;

    // 0x1428a73d7: mov rax, r13
    rax = v4046;

    // 0x1428a73da: xor rax, r14
    rax = v4334;

    // 0x1428a73e1: mov rcx, rax
    rcx = v4345;

    // 0x1428a73e8: mov r15, rax
    r15 = v4345;

    // 0x1428a73ff: mov r10, r13
    r10 = v4046;

    // 0x1428a7402: xor r10, rdx
    r10 = v4381;

    // 0x1428a7409: mov rcx, r10
    rcx = v4392;

    // 0x1428a7410: mov rax, r10
    rax = v4392;

    // 0x1428a7432: mov r14, r13
    r14 = v4046;

    // 0x1428a7435: xor r14, rdx
    r14 = v4443;

    // 0x1428a743c: mov rcx, r14
    rcx = v4454;

    // 0x1428a7443: mov r10, r14
    r10 = v4454;

    // 0x1428a747e: mov r10, r13
    r10 = v4046;

    // 0x1428a7481: xor r10, rdx
    r10 = v4526;

    // 0x1428a7488: mov rcx, r10
    rcx = v4537;

    // 0x1428a748f: mov r14, r10
    r14 = v4537;

    // 0x1428a751c: mov r14, qword ptr [rbp - 0x20]
    r14 = v4048;

    // 0x1428a7552: or rcx, qword ptr [rbp - 0x60]
    rcx = v4870;

    // 0x1428a7556: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4021;

    // 0x1428a755a: imul rdx, rcx
    rdx = v4890;

    // 0x1428a755e: mov r15, rcx
    r15 = v4883;

    // 0x1428a7579: mov r11, qword ptr [rbp - 0x50]
    r11 = v3237;

    // 0x1428a757d: imul rax, r11
    rax = v4898;

    // 0x1428a758c: mov r10, qword ptr [rbp - 0x58]
    r10 = v3421;

    // 0x1428a75a3: mov r13, qword ptr [rbp - 0x30]
    r13 = v3279;

    // 0x1428a75ab: mov rdi, rsi
    rdi = v4991;

    // 0x1428a75b2: or rax, rdi
    rax = v4965;

    // 0x1428a75d7: or rax, rdx
    rax = v5044;

    // 0x1428a75e4: mov rbx, r9
    rbx = v4950;

    // 0x1428a75ee: imul r8, r15
    r8 = v5060;

    // 0x1428a75ff: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3073;

    // 0x1428a7609: mov r9, r14
    r9 = v4802;

    // 0x1428a7629: mov r14, rdx
    r14 = v5103;

    // 0x1428a762c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3992;

    // 0x1428a7630: mov rdx, rcx
    rdx = v5143;

    // 0x1428a7643: imul rsi, qword ptr [rbp - 0x80]
    rsi = v5124;

    // 0x1428a765b: imul rdi, r15
    rdi = v5157;

    // 0x1428a7662: imul r8, r11
    r8 = v5093;

    // 0x1428a7669: imul r9, r11
    r9 = v5199;

    // 0x1428a7691: mov r15, r10
    r15 = v4959;

    // 0x1428a76ae: or r8, r10
    r8 = v5273;

    // 0x1428a76c5: mov r12, qword ptr [rbp - 0x38]
    r12 = v3352;

    // 0x1428a76e7: or r8, rsi
    r8 = v5363;

    // 0x1428a76fb: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4896;

    // 0x1428a7702: imul rsi, rbx
    rsi = v5379;

    // 0x1428a7726: mov rax, qword ptr [rbp - 0x20]
    rax = v4048;

    // 0x1428a773a: imul r9, rbx
    r9 = v5430;

    // 0x1428a773e: mov rcx, rbx
    rcx = v5397;

    // 0x1428a7744: imul rsi, r11
    rsi = v5403;

    // 0x1428a774d: imul r8, r11
    r8 = v5464;

    // 0x1428a7766: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3279;

    // 0x1428a7773: or r8, rsi
    r8 = v5491;

    // 0x1428a7795: or r8, rsi
    r8 = v5568;

    // 0x1428a77a2: mov r13, r10
    r13 = v5387;

    // 0x1428a77a5: imul rsi, rcx
    rsi = v5584;

    // 0x1428a77d6: mov r12, r14
    r12 = v5141;

    // 0x1428a77d9: mov r14, qword ptr [rbp - 0x28]
    r14 = v3992;

    // 0x1428a77dd: mov r9, r14
    r9 = v5652;

    // 0x1428a77f0: imul r8, qword ptr [rbp - 0x80]
    r8 = v5633;

    // 0x1428a7808: imul rsi, r11
    rsi = v5606;

    // 0x1428a7810: imul r10, rcx
    r10 = v5666;

    // 0x1428a781b: mov rax, qword ptr [rbp - 0x18]
    rax = v5225;

    // 0x1428a7829: imul r9, r11
    r9 = v5720;

    // 0x1428a783e: mov rax, r13
    rax = v5600;

    // 0x1428a7841: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3785;

    // 0x1428a7894: imul r8, rax
    r8 = v5811;

    // 0x1428a78be: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3279;

    // 0x1428a78c4: mov r9, rdx
    r9 = v5942;

    // 0x1428a78cb: or r8, r9
    r8 = v5916;

    // 0x1428a78f0: or r8, rax
    r8 = v6001;

    // 0x1428a78fd: imul rax, rcx
    rax = v6017;

    // 0x1428a7911: mov r10, r14
    r10 = v5652;

    // 0x1428a7924: imul r9, qword ptr [rbp - 0x70]
    r9 = v6066;

    // 0x1428a7939: mov r10, r8
    r10 = v6088;

    // 0x1428a7969: imul r15, rcx
    r15 = v6134;

    // 0x1428a796d: mov r14, qword ptr [rbp - 0x80]
    r14 = v3170;

    // 0x1428a7971: imul rbx, r14
    rbx = v6107;

    // 0x1428a7991: imul rcx, r11
    rcx = v6178;

    // 0x1428a7998: imul rax, r11
    rax = v6037;

    // 0x1428a79a0: mov rax, qword ptr [rbp - 0x40]
    rax = v3746;

    // 0x1428a79a4: mov r10, qword ptr [rbp - 0x108]
    r10 = v3904;

    // 0x1428a79ab: sub rax, r10
    rax = v6220;

    // 0x1428a79ae: imul rax, r14
    rax = v6224;

    // 0x1428a79b2: sub rcx, r10
    rcx = v6218;

    // 0x1428a79bc: sub rcx, rax
    rcx = t1;

    // 0x1428a79bf: add rax, r10
    rax = v6232;

    // 0x1428a79c2: imul rcx, r11
    rcx = v6255;

    // 0x1428a79c6: mov r15, r11
    r15 = v4944;

    // 0x1428a79c9: add rcx, rax
    rcx = t2;

    // 0x1428a79f8: mov rax, qword ptr [rbp - 0xa8]
    rax = v4314;

    // 0x1428a7a09: mov r10, rax
    r10 = v6327;

    // 0x1428a7a0f: mov rax, qword ptr [rbp - 0xb0]
    rax = v4843;

    // 0x1428a7a21: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3852;

    // 0x1428a7a28: sub cl, r10b
    rcx = v6376;

    // 0x1428a7a2f: sub cl, al
    rcx = v6378;

    // 0x1428a7a31: mov eax, ecx
    rax = t3;

    // 0x1428a7a33: mul dl
    rax = t4;

    // 0x1428a7a35: add al, bl
    rax = t5;

    // 0x1428a7a37: imul r9, r11
    r9 = v6317;

    // 0x1428a7a59: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3787;

    // 0x1428a7a67: mov r8, r9
    r8 = v6442;

    // 0x1428a7a6a: mov r13, r9
    r13 = v6442;

    // 0x1428a7a7d: mov r10, qword ptr [rbp - 0x70]
    r10 = v3117;

    // 0x1428a7a81: imul r9, r10
    r9 = v6464;

    // 0x1428a7aac: mov r11, r14
    r11 = v6146;

    // 0x1428a7aaf: imul r8, r14
    r8 = v6498;

    // 0x1428a7ac6: imul r9, r15
    r9 = v6539;

    // 0x1428a7ae5: mov r8, r12
    r8 = v5650;

    // 0x1428a7afb: imul rcx, r10
    rcx = v6592;

    // 0x1428a7aff: mov r13, r10
    r13 = v6472;

    // 0x1428a7b05: mov r12, rdi
    r12 = v5780;

    // 0x1428a7b08: mov rdx, rdi
    rdx = v5780;

    // 0x1428a7b14: imul rax, r14
    rax = v6634;

    // 0x1428a7b25: mov r10, r8
    r10 = v6573;

    // 0x1428a7b41: imul r8, r15
    r8 = v6675;

    // 0x1428a7b4f: mov rax, r9
    rax = v6711;

    // 0x1428a7b59: sub rax, rsi
    rax = v6713;

    // 0x1428a7b5c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5874;

    // 0x1428a7b60: imul rax, rdi
    rax = v6726;

    // 0x1428a7b9d: sub r9, r14
    r9 = v6711;

    // 0x1428a7ba0: imul r9, rdi
    r9 = v6807;

    // 0x1428a7be1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5782;

    // 0x1428a7bf5: imul rcx, rdi
    rcx = v6927;

    // 0x1428a7bf9: mov rdi, r12
    rdi = v6614;

    // 0x1428a7c0f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3992;

    // 0x1428a7c23: imul r12, r13
    r12 = v6978;

    // 0x1428a7c47: imul rdx, r11
    rdx = v7017;

    // 0x1428a7c71: mov rbx, r15
    rbx = v6275;

    // 0x1428a7c74: imul rsi, r15
    rsi = v7056;

    // 0x1428a7c88: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3746;

    // 0x1428a7c8c: mov r9, qword ptr [rbp - 0x88]
    r9 = v3787;

    // 0x1428a7c93: sub rdx, r9
    rdx = t6;

    // 0x1428a7c96: sub rdx, rcx
    rdx = t7;

    // 0x1428a7ca3: add rsi, rdx
    rsi = t8;

    // 0x1428a7ca6: imul rsi, r11
    rsi = v7125;

    // 0x1428a7caa: mov r15, r11
    r15 = v6523;

    // 0x1428a7cbd: sub rdi, rsi
    rdi = t9;

    // 0x1428a7cca: add rdx, rdi
    rdx = t10;

    // 0x1428a7cd0: add rcx, rsi
    rcx = t11;

    // 0x1428a7cdd: add rsi, rcx
    rsi = t12;

    // 0x1428a7ce0: mov r9, rsi
    r9 = v7192;

    // 0x1428a7ce3: imul rdx, rbx
    rdx = v7166;

    // 0x1428a7cf1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3421;

    // 0x1428a7cf5: xor rdi, rsi
    rdi = v7206;

    // 0x1428a7cfc: mov rcx, rdi
    rcx = v7217;

    // 0x1428a7d03: mov r8, rdi
    r8 = v7217;

    // 0x1428a7d0d: add r9, rdx
    r9 = t13;

    // 0x1428a7d25: mov rbx, r8
    rbx = v7276;

    // 0x1428a7d2f: mov rdx, r14
    rdx = v6744;

    // 0x1428a7d3c: xor rdx, r11
    rdx = v7298;

    // 0x1428a7d43: mov rcx, rdx
    rcx = v7307;

    // 0x1428a7d4a: mov rsi, rdx
    rsi = v7307;

    // 0x1428a7d61: mov r8, r14
    r8 = v6744;

    // 0x1428a7d64: xor r8, rdi
    r8 = v7343;

    // 0x1428a7d6b: mov rcx, r8
    rcx = v7354;

    // 0x1428a7d72: mov rdx, r8
    rdx = v7354;

    // 0x1428a7d94: imul rdi, r13
    rdi = v7400;

    // 0x1428a7dc0: mov r9, r14
    r9 = v6744;

    // 0x1428a7dc3: xor r9, rsi
    r9 = v7448;

    // 0x1428a7dca: mov rcx, r9
    rcx = v7459;

    // 0x1428a7dd1: mov r11, r9
    r11 = v7459;

    // 0x1428a7dd8: shr r11, cl
    r11 = v7474;

    // 0x1428a7e0d: mov r11, r14
    r11 = v6744;

    // 0x1428a7e10: xor r11, r9
    r11 = v7545;

    // 0x1428a7e17: mov rcx, r11
    rcx = v7556;

    // 0x1428a7e1e: mov rbx, r11
    rbx = v7556;

    // 0x1428a7e4e: mov rbx, rcx
    rbx = v7637;

    // 0x1428a7e5b: mov r9, r14
    r9 = v6744;

    // 0x1428a7e5e: xor r9, rsi
    r9 = v7641;

    // 0x1428a7e65: mov rcx, r9
    rcx = v7652;

    // 0x1428a7e6c: mov r11, r9
    r11 = v7652;

    // 0x1428a7e8e: mov rcx, r11
    rcx = v7710;

    // 0x1428a7eab: mov r9, r14
    r9 = v6744;

    // 0x1428a7eae: xor r9, r8
    r9 = v7748;

    // 0x1428a7eb5: mov rcx, r9
    rcx = v7759;

    // 0x1428a7ebc: mov rsi, r9
    rsi = v7759;

    // 0x1428a7eca: add rdx, rdi
    rdx = v7408;

    // 0x1428a7ede: mov r9, r14
    r9 = v6744;

    // 0x1428a7ee1: xor r9, rdi
    r9 = v7811;

    // 0x1428a7ee8: mov rcx, r9
    rcx = v7822;

    // 0x1428a7eef: mov r8, r9
    r8 = v7822;

    // 0x1428a7f17: imul rdi, rcx
    rdi = v7884;

    // 0x1428a7f46: mov r9, r14
    r9 = v6744;

    // 0x1428a7f49: xor r9, rsi
    r9 = v7941;

    // 0x1428a7f50: mov rcx, r9
    rcx = v7952;

    // 0x1428a7f57: mov r11, r9
    r11 = v7952;

    // 0x1428a7f5e: shr r11, cl
    r11 = v7967;

    // 0x1428a7f6b: mov r13, qword ptr [rbp - 0x10]
    r13 = v5838;

    // 0x1428a7fb4: mov r9, r14
    r9 = v6744;

    // 0x1428a7fb7: xor r9, rsi
    r9 = v8061;

    // 0x1428a7fbe: mov rcx, r9
    rcx = v8083;

    // 0x1428a7fc5: mov r11, r9
    r11 = v8083;

    // 0x1428a8000: mov r11, rcx
    r11 = v8163;

    // 0x1428a800d: xor r14, rsi
    r14 = v8172;

    // 0x1428a8014: mov rcx, r14
    rcx = v8181;

    // 0x1428a801b: mov rbx, r14
    rbx = v8181;

    // 0x1428a803a: mov rcx, rbx
    rcx = v8239;

    // 0x1428a8054: lea rsi, [rdi + rax]
    rsi = v7892;

    // 0x1428a806b: mov r9, qword ptr [rbp - 0x50]
    r9 = v3237;

    // 0x1428a8072: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4870;

    // 0x1428a8087: mov rcx, r11
    rcx = v8329;

    // 0x1428a808d: mov r13, rbx
    r13 = v8342;

    // 0x1428a8094: imul r8, rcx
    r8 = v8301;

    // 0x1428a8098: mov r14, qword ptr [rbp - 0x60]
    r14 = v3940;

    // 0x1428a80a9: mov r11, qword ptr [rbp - 0x58]
    r11 = v3421;

    // 0x1428a80ad: xor r11, r9
    r11 = v8379;

    // 0x1428a80b4: mov rcx, r11
    rcx = v8390;

    // 0x1428a80bb: mov rbx, r11
    rbx = v8390;

    // 0x1428a80c2: shr rbx, cl
    rbx = v8405;

    // 0x1428a80d9: sub rbx, rax
    rbx = v8445;

    // 0x1428a810e: add rcx, rax
    rcx = v8505;

    // 0x1428a8121: mov r15, qword ptr [rbp - 0x128]
    r15 = v6569;

    // 0x1428a8128: mov rax, r15
    rax = v8564;

    // 0x1428a812e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3746;

    // 0x1428a8132: sub rdx, rax
    rdx = v8575;

    // 0x1428a8135: mov rcx, rdx
    rcx = v8577;

    // 0x1428a8138: mov rsi, rdx
    rsi = v8577;

    // 0x1428a813b: mov r9, qword ptr [rbp - 0x70]
    r9 = v3117;

    // 0x1428a813f: imul rcx, r9
    rcx = v8585;

    // 0x1428a8151: sub rdx, rcx
    rdx = t14;

    // 0x1428a8154: mov r11, qword ptr [rbp - 0x28]
    r11 = v7681;

    // 0x1428a815c: add rdx, rcx
    rdx = v8591;

    // 0x1428a815f: sub rsi, rdx
    rsi = t15;

    // 0x1428a816b: mov rdi, r15
    rdi = v8564;

    // 0x1428a8171: sub rdi, rdx
    rdi = t16;

    // 0x1428a8174: lea rcx, [rdx + rax]
    rcx = v8615;

    // 0x1428a8178: sub rdi, rax
    rdi = v8657;

    // 0x1428a817b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8210;

    // 0x1428a817f: mov rax, rbx
    rax = v8675;

    // 0x1428a8182: mov r8, qword ptr [rbp - 0x38]
    r8 = v7864;

    // 0x1428a8186: or rax, r8
    rax = v8679;

    // 0x1428a818d: imul rsi, rax
    rsi = v8623;

    // 0x1428a8191: add rcx, rsi
    rcx = t17;

    // 0x1428a8194: sub rdi, rsi
    rdi = t18;

    // 0x1428a8197: mov rax, r14
    rax = v8372;

    // 0x1428a819a: or rax, r13
    rax = v8719;

    // 0x1428a81a1: imul rdi, rax
    rdi = v8711;

    // 0x1428a81a5: mov r13, rax
    r13 = v8728;

    // 0x1428a81ac: add rdi, rcx
    rdi = t19;

    // 0x1428a81b6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3759;

    // 0x1428a81bd: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3826;

    // 0x1428a81c4: sub rdx, rsi
    rdx = t20;

    // 0x1428a81c7: imul rdx, r9
    rdx = v8775;

    // 0x1428a81d5: imul rdi, rsi
    rdi = t21;

    // 0x1428a81d9: sub rdi, rdx
    rdi = t22;

    // 0x1428a81e0: lea rax, [rdx + rsi]
    rax = t23;

    // 0x1428a81e4: add rdx, rdi
    rdx = v8783;

    // 0x1428a81e7: mov r14, rdi
    r14 = v8801;

    // 0x1428a81ea: neg rdx
    rdx = t24;

    // 0x1428a81ed: mov rcx, rdx
    rcx = v8817;

    // 0x1428a81f0: mov rdi, rdx
    rdi = v8817;

    // 0x1428a81f3: sub rcx, rsi
    rcx = t25;

    // 0x1428a8200: add rdx, rcx
    rdx = t26;

    // 0x1428a8210: add rsi, rcx
    rsi = t27;

    // 0x1428a8213: imul rdx, r8
    rdx = v8839;

    // 0x1428a8217: sub rsi, rdx
    rsi = t28;

    // 0x1428a8224: add rcx, rsi
    rcx = t29;

    // 0x1428a8227: add r14, rax
    r14 = v8805;

    // 0x1428a822a: sub rdi, rdx
    rdi = t30;

    // 0x1428a822d: add r14, rdx
    r14 = t31;

    // 0x1428a8234: mov r10, rbx
    r10 = v8675;

    // 0x1428a8237: sub rdi, rcx
    rdi = v8894;

    // 0x1428a823a: add r14, rcx
    r14 = v8902;

    // 0x1428a823d: imul rdi, r13
    rdi = v8916;

    // 0x1428a8241: add r14, rdi
    r14 = t32;

    // 0x1428a824b: mov rcx, r15
    rcx = v8564;

    // 0x1428a824e: mov r14, qword ptr [rbp - 0x150]
    r14 = v3772;

    // 0x1428a8255: or rcx, r14
    rcx = v8957;

    // 0x1428a8258: lea rax, [r15 + r14]
    rax = v8957;

    // 0x1428a825c: mov rdx, rax
    rdx = v8966;

    // 0x1428a826c: mov rsi, r14
    rsi = v8957;

    // 0x1428a826f: and rsi, rcx
    rsi = t33;

    // 0x1428a8272: and rdx, rcx
    rdx = t34;

    // 0x1428a8275: mov r13, r15
    r13 = v8564;

    // 0x1428a827c: mov rdi, r14
    rdi = v8957;

    // 0x1428a827f: shr rdi, 0x26
    rdi = t35;

    // 0x1428a8286: or ebx, edi
    rbx = t36;

    // 0x1428a828b: adc r13d, edi
    r13 = t37;

    // 0x1428a8294: sbb r13d, ebx
    r13 = t38;

    // 0x1428a82a1: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7246;

    // 0x1428a82ac: shl r13, 0x26
    r13 = t39;

    // 0x1428a82b0: or r13, rax
    r13 = v9080;

    // 0x1428a82b3: mov rcx, r14
    rcx = v8957;

    // 0x1428a82b6: sub rcx, r13
    rcx = t40;

    // 0x1428a82b9: mov rax, rcx
    rax = v9096;

    // 0x1428a82bc: mov rdi, rcx
    rdi = v9096;

    // 0x1428a82bf: imul rax, r9
    rax = v9104;

    // 0x1428a82cd: imul rcx, r13
    rcx = t41;

    // 0x1428a82d1: sub rcx, rax
    rcx = t42;

    // 0x1428a82d4: sub rdi, rax
    rdi = t43;

    // 0x1428a82d7: add rax, r13
    rax = t44;

    // 0x1428a82de: add rax, rcx
    rax = v9134;

    // 0x1428a82e1: sub rdi, rcx
    rdi = v9126;

    // 0x1428a82e4: mov r12, r8
    r12 = v8679;

    // 0x1428a82eb: or r12, qword ptr [rbp - 0x60]
    r12 = v9164;

    // 0x1428a82ef: mov rcx, r12
    rcx = v9171;

    // 0x1428a82f6: or rcx, r10
    rcx = v9180;

    // 0x1428a8300: imul rdi, rcx
    rdi = v9154;

    // 0x1428a8304: add rdi, rax
    rdi = t45;

    // 0x1428a830e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3800;

    // 0x1428a8315: sub rcx, r13
    rcx = t46;

    // 0x1428a8318: mov rax, rcx
    rax = v9230;

    // 0x1428a831b: imul rax, r9
    rax = v9238;

    // 0x1428a8329: imul rdi, r13
    rdi = t47;

    // 0x1428a832d: sub rdi, rax
    rdi = t48;

    // 0x1428a8334: add rdi, rax
    rdi = v9240;

    // 0x1428a833a: or eax, r14d
    rax = t49;

    // 0x1428a833d: lea r10d, [r15 + r14]
    r10 = t50;

    // 0x1428a8341: mov esi, r10d
    rsi = t50;

    // 0x1428a8347: mov rax, rcx
    rax = v9230;

    // 0x1428a834a: sub rax, rdi
    rax = t51;

    // 0x1428a834d: imul rax, qword ptr [rbp - 0x40]
    rax = v9295;

    // 0x1428a8359: lea rcx, [rdi + r13]
    rcx = t52;

    // 0x1428a835d: add rcx, rax
    rcx = t53;

    // 0x1428a8367: mov ecx, r14d
    rcx = t54;

    // 0x1428a836f: and ecx, edx
    rcx = t55;

    // 0x1428a8371: and esi, edx
    rsi = t56;

    // 0x1428a8376: mov rax, r14
    rax = v8957;

    // 0x1428a8379: shr rax, 0x1d
    rax = t57;

    // 0x1428a837d: mov r8d, eax
    r8 = t58;

    // 0x1428a8380: and r8d, edx
    r8 = t59;

    // 0x1428a8389: mov r9, r15
    r9 = v8564;

    // 0x1428a8390: lea ebx, [r9 + rax]
    rbx = t60;

    // 0x1428a8394: or eax, r9d
    rax = t61;

    // 0x1428a83a3: seta cl
    rcx = t62;

    // 0x1428a83a6: add ebx, edx
    rbx = t60;

    // 0x1428a83a8: mov esi, ebx
    rsi = t60;

    // 0x1428a83aa: and esi, r11d
    rsi = t63;

    // 0x1428a83af: sub ebx, ecx
    rbx = t64;

    // 0x1428a83b1: and r11d, ebx
    r11 = t65;

    // 0x1428a83b4: shl rbx, 0x1d
    rbx = t66;

    // 0x1428a83b8: or r10, rbx
    r10 = v9486;

    // 0x1428a83bf: shr r14, 0x3a
    r14 = t67;

    // 0x1428a83c6: or bl, r14b
    rbx = t68;

    // 0x1428a83cc: seta r8b
    r8 = t69;

    // 0x1428a83e7: seta sil
    rsi = t70;

    // 0x1428a83eb: add eax, ecx
    rax = t71;

    // 0x1428a83ed: neg eax
    rax = t72;

    // 0x1428a83f4: sete al
    rax = t73;

    // 0x1428a83f7: add r15b, r14b
    r15 = t68;

    // 0x1428a83fa: add r15b, dl
    r15 = t68;

    // 0x1428a83fd: and cl, al
    rcx = t74;

    // 0x1428a83ff: or cl, sil
    rcx = t75;

    // 0x1428a8402: add cl, bl
    rcx = t76;

    // 0x1428a8404: sub r15b, cl
    r15 = t77;

    // 0x1428a8411: and r10, rax
    r10 = t78;

    // 0x1428a8414: sub r10, rdi
    r10 = t79;

    // 0x1428a8417: sub r10, r13
    r10 = t80;

    // 0x1428a841a: movzx eax, r15b
    rax = t81;

    // 0x1428a841e: shl rax, 0x3a
    rax = t82;

    // 0x1428a8422: add r10, rax
    r10 = t83;

    // 0x1428a8425: sub r10, qword ptr [rbp - 0xf8]
    r10 = t84;

    // 0x1428a842c: imul r10, qword ptr [rbp - 0x50]
    r10 = v9691;

    // 0x1428a8431: add r10, qword ptr [rbp - 0x120]
    r10 = t85;

    // 0x1428a8438: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3421;

    // 0x1428a843c: mov rax, rdi
    rax = v9711;

    // 0x1428a843f: mov r8, qword ptr [rbp - 0x108]
    r8 = v3904;

    // 0x1428a8446: sub rax, r8
    rax = v9713;

    // 0x1428a8449: mov r13, qword ptr [rbp - 0x70]
    r13 = v3117;

    // 0x1428a844d: mov rdx, r13
    rdx = v9725;

    // 0x1428a8462: sub rcx, rdx
    rcx = v9735;

    // 0x1428a846a: add rcx, rdx
    rcx = v9729;

    // 0x1428a847b: sub rsi, rcx
    rsi = v9761;

    // 0x1428a847e: sub rsi, r8
    rsi = v9765;

    // 0x1428a8485: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6236;

    // 0x1428a848c: sub r8, rcx
    r8 = v9783;

    // 0x1428a848f: sub rax, rcx
    rax = v9717;

    // 0x1428a8497: add rdx, rsi
    rdx = v9801;

    // 0x1428a849a: mov rcx, r8
    rcx = v9785;

    // 0x1428a849d: sub rcx, rsi
    rcx = v9813;

    // 0x1428a84a0: sub rax, rsi
    rax = v9793;

    // 0x1428a84a3: imul rcx, qword ptr [rbp - 0x30]
    rcx = v9815;

    // 0x1428a84a8: add rdx, rcx
    rdx = v9831;

    // 0x1428a84ae: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8329;

    // 0x1428a84b2: mov r9, rsi
    r9 = v9851;

    // 0x1428a84b9: imul r9, rax
    r9 = v9843;

    // 0x1428a84c0: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3813;

    // 0x1428a84c7: sub rcx, rdi
    rcx = v9874;

    // 0x1428a84cc: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7619;

    // 0x1428a84dd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7530;

    // 0x1428a84e1: or r12, rdx
    r12 = v9171;

    // 0x1428a84f4: imul r13, rcx
    r13 = v9876;

    // 0x1428a84f8: add r13, rdi
    r13 = v9939;

    // 0x1428a84fe: mov r11, rsi
    r11 = v9851;

    // 0x1428a8501: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8210;

    // 0x1428a8505: or r12, rsi
    r12 = v9951;

    // 0x1428a8512: imul rdx, r12
    rdx = v9969;

    // 0x1428a853d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3852;

    // 0x1428a8544: imul r8, rcx
    r8 = t86;

    // 0x1428a8548: or rax, qword ptr [rbp - 0x38]
    rax = v9918;

    // 0x1428a854c: or rax, rsi
    rax = v10010;

    // 0x1428a854f: imul rax, rcx
    rax = v10004;

    // 0x1428a855d: mov rdx, rax
    rdx = v10024;

    // 0x1428a8560: imul rdx, rsi
    rdx = t87;

    // 0x1428a8564: add rdx, r8
    rdx = t88;

    // 0x1428a8567: mov r14, qword ptr [rbp - 0x100]
    r14 = v3073;

    // 0x1428a8577: mov r15, rcx
    r15 = v10004;

    // 0x1428a857a: and r15, 0xffffffffffffff00
    r15 = t89;

    // 0x1428a8585: add r8, r15
    r8 = t90;

    // 0x1428a8588: imul rax, rdi
    rax = t91;

    // 0x1428a8590: imul rdi, rcx
    rdi = t92;

    // 0x1428a8594: add rdi, rax
    rdi = t93;

    // 0x1428a8597: add r8, rdi
    r8 = t94;

    // 0x1428a859a: imul r8, qword ptr [rbp - 0x30]
    r8 = v10100;

    // 0x1428a85ac: add rbx, rdi
    rbx = t95;

    // 0x1428a85af: sub rbx, r8
    rbx = t96;

    // 0x1428a85bc: add rdi, rbx
    rdi = t97;

    // 0x1428a85bf: imul rdi, r11
    rdi = v10139;

    // 0x1428a85c3: imul rcx, rsi
    rcx = t98;

    // 0x1428a85c7: sub rax, r8
    rax = t99;

    // 0x1428a85ca: add rax, rcx
    rax = t100;

    // 0x1428a85cd: sub rax, rdi
    rax = t101;

    // 0x1428a85d0: imul rax, qword ptr [rbp - 0x60]
    rax = v10171;

    // 0x1428a85d5: add r8, rdx
    r8 = t102;

    // 0x1428a85d8: add r8, rdi
    r8 = t103;

    // 0x1428a85db: add r8, rax
    r8 = t104;

    // 0x1428a85e8: imul rdx, r12
    rdx = v10207;

    // 0x1428a8601: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8132;

    // 0x1428a8622: setne bl
    rbx = t105;

    // 0x1428a8625: or bl, sil
    rbx = t105;

    // 0x1428a8628: and bl, dl
    rbx = t106;

    // 0x1428a862d: mov r11, qword ptr [rbp - 0x50]
    r11 = v8728;

    // 0x1428a8631: or rdx, r11
    rdx = v10274;

    // 0x1428a863e: imul rsi, rdx
    rsi = v10283;

    // 0x1428a864f: imul rdi, qword ptr [rbp - 0x178]
    rdi = v3878;

    // 0x1428a8657: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3891;

    // 0x1428a865e: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6744;

    // 0x1428a8665: sub rcx, rbx
    rcx = t107;

    // 0x1428a866a: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3095;

    // 0x1428a8671: or rsi, qword ptr [rbp - 0x190]
    rsi = v3013;

    // 0x1428a8678: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x1428a867f: mov r15, qword ptr [rbp - 0xe0]
    r15 = v8528;

    // 0x1428a868a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8752;

    // 0x1428a8696: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8936;

    // 0x1428a86a2: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9209;

    // 0x1428a86c6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9985;

    // 0x1428a86fa: mov r14, qword ptr [rbp - 0x28]
    r14 = v7681;

    // 0x1428a86fe: or rdx, r14
    rdx = v10475;

    // 0x1428a8701: mov rdi, rcx
    rdi = v10307;

    // 0x1428a8708: sub rax, rbx
    rax = t108;

    // 0x1428a870b: sub rax, rdx
    rax = v10490;

    // 0x1428a8718: add rcx, rax
    rcx = t109;

    // 0x1428a871b: imul rcx, qword ptr [rbp - 0x40]
    rcx = v10508;

    // 0x1428a8720: lea rax, [rdx + rbx]
    rax = v10303;

    // 0x1428a8724: sub rdi, rdx
    rdi = v10484;

    // 0x1428a8727: mov rdx, rdi
    rdx = v10522;

    // 0x1428a872a: add rax, rcx
    rax = t110;

    // 0x1428a872d: sub rdx, rcx
    rdx = t111;

    // 0x1428a8730: imul rdx, r11
    rdx = v10540;

    // 0x1428a8734: add rdx, rax
    rdx = t112;

    // 0x1428a8749: mov r8, qword ptr [rbp - 0x118]
    r8 = v3733;

    // 0x1428a87a7: mov r9, qword ptr [rbp - 0x38]
    r9 = v7864;

    // 0x1428a881f: mov rcx, r14
    rcx = v10475;

    // 0x1428a8822: or rcx, qword ptr [rbp - 0x70]
    rcx = v3117;

    // 0x1428a8830: imul rax, rcx
    rax = v10876;

    // 0x1428a8834: mov rdx, rcx
    rdx = v10869;

    // 0x1428a8841: imul rcx, rdx
    rcx = v10884;

    // 0x1428a8852: imul rdx, r9
    rdx = v10892;

    // 0x1428a886b: sub rcx, rsi
    rcx = v10904;

    // 0x1428a887b: imul rdi, r11
    rdi = v10936;

    // 0x1428a8889: add rax, rsi
    rax = v10956;

    // 0x1428a88a6: pop rbp
    rbp = v2057;

    // 0x14039e544: mov rsp, r12
    rsp = v10331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10346;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10359;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10372;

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
    r9 = v9703;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9866;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9943;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10418;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10199;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10223;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10299;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10552;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11030;

    // 0x14014ff7b: mov rax, rcx
    rax = v11024;

    // 0x14014ff88: mov r10, rsi
    r10 = v11158;

    // 0x14014ff8b: imul r10, r8
    r10 = t113;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11166;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t114;

    // 0x14014ff96: mov rcx, r10
    rcx = v11166;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t115;

    // 0x14014ff9d: shr rbx, cl
    rbx = t116;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11080;

    // 0x14014ffa3: xor rbx, r10
    rbx = t117;

    // 0x14014ffa6: imul rbx, r8
    rbx = t118;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t119;

    // 0x14014ffad: shl rax, 0x30
    rax = t120;

    // 0x14014ffb1: or rax, r9
    rax = t121;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t122;

    // 0x14014ffc9: neg rcx
    rcx = t123;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t124;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t125;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t126;

    // 0x14014fff8: imul rdx, rbx
    rdx = t127;

    // 0x140150003: sub r9, rdx
    r9 = t128;

    // 0x140150006: mov rdx, rax
    rdx = v11222;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t129;
    *(uint8_t*)0x7fff001fee4e = t130;
    *(uint8_t*)0x7fff001fee4d = t131;
    *(uint8_t*)0x7fff001fee4c = t132;
    *(uint8_t*)0x7fff001fee4b = t133;
    *(uint8_t*)0x7fff001fee4a = t134;
    *(uint8_t*)0x7fff001fee49 = t135;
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
    *(uint8_t*)0x7fff001fee77 = t136;
    *(uint8_t*)0x7fff001fee76 = t137;
    *(uint8_t*)0x7fff001fee75 = t138;
    *(uint8_t*)0x7fff001fee74 = t139;
    *(uint8_t*)0x7fff001fee73 = t140;
    *(uint8_t*)0x7fff001fee72 = t141;
    *(uint8_t*)0x7fff001fee71 = t142;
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
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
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
    *(uint8_t*)0x7fff001feecf = t150;
    *(uint8_t*)0x7fff001feece = t151;
    *(uint8_t*)0x7fff001feecd = t152;
    *(uint8_t*)0x7fff001feecc = t153;
    *(uint8_t*)0x7fff001feecb = t154;
    *(uint8_t*)0x7fff001feeca = t155;
    *(uint8_t*)0x7fff001feec9 = t156;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t171;
    *(uint8_t*)0x7fff001fef3e = t172;
    *(uint8_t*)0x7fff001fef3d = t173;
    *(uint8_t*)0x7fff001fef3c = t174;
    *(uint8_t*)0x7fff001fef3b = t175;
    *(uint8_t*)0x7fff001fef3a = t176;
    *(uint8_t*)0x7fff001fef39 = t177;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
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
    *(uint8_t*)0x7fff001fef67 = t185;
    *(uint8_t*)0x7fff001fef66 = t186;
    *(uint8_t*)0x7fff001fef65 = t187;
    *(uint8_t*)0x7fff001fef64 = t188;
    *(uint8_t*)0x7fff001fef63 = t189;
    *(uint8_t*)0x7fff001fef62 = t190;
    *(uint8_t*)0x7fff001fef61 = t191;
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
    *(uint8_t*)0x7fff001fef97 = t192;
    *(uint8_t*)0x7fff001fef96 = t193;
    *(uint8_t*)0x7fff001fef95 = t194;
    *(uint8_t*)0x7fff001fef94 = t195;
    *(uint8_t*)0x7fff001fef93 = t196;
    *(uint8_t*)0x7fff001fef92 = t197;
    *(uint8_t*)0x7fff001fef91 = t198;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t199;
    *(uint8_t*)0x7fff001fef9e = t200;
    *(uint8_t*)0x7fff001fef9d = t201;
    *(uint8_t*)0x7fff001fef9c = t202;
    *(uint8_t*)0x7fff001fef9b = t203;
    *(uint8_t*)0x7fff001fef9a = t204;
    *(uint8_t*)0x7fff001fef99 = t205;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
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

    // 0x14042d356: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018369b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401836ac: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428a6eda: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428a6f94: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v2917;

    // 0x1428a6fad: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3013;

    // 0x1428a6ffb: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3095;

    // 0x1428a700c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3117;

    // 0x1428a701e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5c72176bb2cb9901;

    // 0x1428a7021: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1428a7031: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5c72176bb2cb9902;

    // 0x1428a7038: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3170;

    // 0x1428a705f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x26850a8da42e33b4;

    // 0x1428a7062: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0xc7;
    *(uint8_t*)0x7fff001fed36 = 0x12;
    *(uint8_t*)0x7fff001fed35 = 0x88;
    *(uint8_t*)0x7fff001fed34 = 0xee;
    *(uint8_t*)0x7fff001fed33 = 0xe2;
    *(uint8_t*)0x7fff001fed32 = 0x80;
    *(uint8_t*)0x7fff001fed31 = 0xf6;
    *(uint64_t*)0x7fff001fed30 = v3073;

    // 0x1428a706d: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3237;

    // 0x1428a707b: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1428a7090: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3279;

    // 0x1428a7096: mov dword ptr [rbp - 0xd0], ebx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1428a709e: cmp esi, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a70b9: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3352;

    // 0x1428a70bd: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a717c: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v3508;

    // 0x1428a71a3: mov dword ptr [rbp - 0xc0], r9d
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x1428a71b7: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3421;

    // 0x1428a71e7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a71f2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xdc;
    *(uint8_t*)0x7fff001fed1e = 0x28;
    *(uint8_t*)0x7fff001fed1d = 0x3a;
    *(uint8_t*)0x7fff001fed1c = 0x38;
    *(uint8_t*)0x7fff001fed1b = 0x65;
    *(uint8_t*)0x7fff001fed1a = 0x57;
    *(uint8_t*)0x7fff001fed19 = 0x61;
    *(uint64_t*)0x7fff001fed18 = v3733;

    // 0x1428a71fe: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t213;
    *(uint8_t*)0x7fff001fedf6 = t214;
    *(uint8_t*)0x7fff001fedf5 = t215;
    *(uint8_t*)0x7fff001fedf4 = t216;
    *(uint8_t*)0x7fff001fedf3 = t217;
    *(uint8_t*)0x7fff001fedf2 = t218;
    *(uint8_t*)0x7fff001fedf1 = t219;
    *(uint64_t*)0x7fff001fedf0 = v3746;

    // 0x1428a7207: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t220;
    *(uint8_t*)0x7fff001fed46 = t221;
    *(uint8_t*)0x7fff001fed45 = t222;
    *(uint8_t*)0x7fff001fed44 = t223;
    *(uint8_t*)0x7fff001fed43 = t224;
    *(uint8_t*)0x7fff001fed42 = t225;
    *(uint8_t*)0x7fff001fed41 = t226;
    *(uint64_t*)0x7fff001fed40 = v3759;

    // 0x1428a7213: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t227;
    *(uint8_t*)0x7fff001fece6 = t228;
    *(uint8_t*)0x7fff001fece5 = t229;
    *(uint8_t*)0x7fff001fece4 = t230;
    *(uint8_t*)0x7fff001fece3 = t231;
    *(uint8_t*)0x7fff001fece2 = t232;
    *(uint8_t*)0x7fff001fece1 = t233;
    *(uint64_t*)0x7fff001fece0 = v3772;

    // 0x1428a722a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3787;

    // 0x1428a7239: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t234;
    *(uint8_t*)0x7fff001fed3e = t235;
    *(uint8_t*)0x7fff001fed3d = t236;
    *(uint8_t*)0x7fff001fed3c = t237;
    *(uint8_t*)0x7fff001fed3b = t238;
    *(uint8_t*)0x7fff001fed3a = t239;
    *(uint8_t*)0x7fff001fed39 = t240;
    *(uint64_t*)0x7fff001fed38 = v3800;

    // 0x1428a7248: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t241;
    *(uint8_t*)0x7fff001fecde = t242;
    *(uint8_t*)0x7fff001fecdd = t243;
    *(uint8_t*)0x7fff001fecdc = t244;
    *(uint8_t*)0x7fff001fecdb = t245;
    *(uint8_t*)0x7fff001fecda = t246;
    *(uint8_t*)0x7fff001fecd9 = t247;
    *(uint64_t*)0x7fff001fecd8 = v3813;

    // 0x1428a7257: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t248;
    *(uint8_t*)0x7fff001fed4e = t249;
    *(uint8_t*)0x7fff001fed4d = t250;
    *(uint8_t*)0x7fff001fed4c = t251;
    *(uint8_t*)0x7fff001fed4b = t252;
    *(uint8_t*)0x7fff001fed4a = t253;
    *(uint8_t*)0x7fff001fed49 = t254;
    *(uint64_t*)0x7fff001fed48 = v3826;

    // 0x1428a7266: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3839;

    // 0x1428a7275: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t255;
    *(uint8_t*)0x7fff001fed26 = t256;
    *(uint8_t*)0x7fff001fed25 = t257;
    *(uint8_t*)0x7fff001fed24 = t258;
    *(uint8_t*)0x7fff001fed23 = t259;
    *(uint8_t*)0x7fff001fed22 = t260;
    *(uint8_t*)0x7fff001fed21 = t261;
    *(uint64_t*)0x7fff001fed20 = v3852;

    // 0x1428a7284: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3865;

    // 0x1428a7293: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t262;
    *(uint8_t*)0x7fff001fecbe = t263;
    *(uint8_t*)0x7fff001fecbd = t264;
    *(uint8_t*)0x7fff001fecbc = t265;
    *(uint8_t*)0x7fff001fecbb = t266;
    *(uint8_t*)0x7fff001fecba = t267;
    *(uint8_t*)0x7fff001fecb9 = t268;
    *(uint64_t*)0x7fff001fecb8 = v3878;

    // 0x1428a72a2: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t269;
    *(uint8_t*)0x7fff001fecb6 = t270;
    *(uint8_t*)0x7fff001fecb5 = t271;
    *(uint8_t*)0x7fff001fecb4 = t272;
    *(uint8_t*)0x7fff001fecb3 = t273;
    *(uint8_t*)0x7fff001fecb2 = t274;
    *(uint8_t*)0x7fff001fecb1 = t275;
    *(uint64_t*)0x7fff001fecb0 = v3891;

    // 0x1428a72ad: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3904;

    // 0x1428a72ca: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3940;

    // 0x1428a72e5: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint64_t*)0x7fff001fed78 = v3785;

    // 0x1428a72ef: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3992;

    // 0x1428a7303: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4021;

    // 0x1428a731a: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4048;

    // 0x1428a733c: cmp ax, dx
    *(bytes<0>*)<sym> = 0xc028;

    // 0x1428a7355: cmp ax, dx
    *(bytes<0>*)<sym> = 0xc001;

    // 0x1428a7376: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x3fdc;

    // 0x1428a7379: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x1428a7383: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a7397: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a73a2: test eax, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a73c6: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4314;

    // 0x1428a74cc: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a74de: cmp dx, ax
    *(bytes<0>*)<sym> = 0x25;

    // 0x1428a74ea: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a74fc: cmp si, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a753b: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4843;

    // 0x1428a754b: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4870;

    // 0x1428a759d: cmp eax, 0x24
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a75b5: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a75e7: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v4896;

    // 0x1428a767f: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v5225;

    // 0x1428a769c: cmp r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xe;

    // 0x1428a76ba: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a7751: mov word ptr [r8 + r10], si
    *(uint16_t*)0x7fff001fedb8 = 0xffdc;

    // 0x1428a7762: cmp r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xa;

    // 0x1428a7778: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a782d: mov dword ptr [r9 + r8], eax
    *(uint32_t*)0x7fff001fedb8 = 0xffffffdc;

    // 0x1428a784b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5782;

    // 0x1428a7880: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5838;

    // 0x1428a7890: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5874;

    // 0x1428a78a5: mov qword ptr [rax + r8], r9
    *(uint64_t*)0x7fff001feda0 = v5838;

    // 0x1428a78b7: cmp r8d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a78ce: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a79b5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v6236;

    // 0x1428a79d6: mov qword ptr [rax + r9], rcx
    *(uint8_t*)0x7fff001fedbf = t276;
    *(uint8_t*)0x7fff001fedbe = t277;
    *(uint8_t*)0x7fff001fedbd = t278;
    *(uint8_t*)0x7fff001fedbc = t279;
    *(uint8_t*)0x7fff001fedbb = t280;
    *(uint8_t*)0x7fff001fedba = t281;
    *(uint8_t*)0x7fff001fedb9 = t282;
    *(uint64_t*)0x7fff001fedb8 = v6277;

    // 0x1428a7a31: mov eax, ecx
    *(bytes<0>*)<sym> = t283;

    // 0x1428a7a3b: mov byte ptr [r9 + r13], al
    *(uint8_t*)0x7fff001ff070 = t284;
    *(uint8_t*)0x7fff001ff070 = t284;

    // 0x1428a7b52: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6569;

    // 0x1428a7bb3: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfff81530;

    // 0x1428a7bb9: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xfff60b9e;

    // 0x1428a7bd0: mov dword ptr [r9 + r14], eax
    *(uint32_t*)0x7fff001feda0 = 0x887b6506;

    // 0x1428a7d10: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t285;
    *(uint8_t*)0x7fff001fed9e = t286;
    *(uint8_t*)0x7fff001fed9d = t287;
    *(uint8_t*)0x7fff001fed9c = t288;
    *(uint8_t*)0x7fff001fed9b = t289;
    *(uint8_t*)0x7fff001fed9a = t290;
    *(uint8_t*)0x7fff001fed99 = t291;
    *(uint64_t*)0x7fff001fed98 = v7246;

    // 0x1428a7d28: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xe3;
    *(uint8_t*)0x7fff001fed5e = 0xd1;
    *(uint8_t*)0x7fff001fed5d = 0xca;
    *(uint8_t*)0x7fff001fed5c = 0x63;
    *(uint8_t*)0x7fff001fed5b = 0x67;
    *(uint8_t*)0x7fff001fed5a = 0x19;
    *(uint8_t*)0x7fff001fed59 = 0xf;
    *(uint64_t*)0x7fff001fed58 = v7276;

    // 0x1428a7dab: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xc2;
    *(uint8_t*)0x7fff001fed8e = 0x55;
    *(uint8_t*)0x7fff001fed8d = 0x7;
    *(uint8_t*)0x7fff001fed8c = 0x78;
    *(uint8_t*)0x7fff001fed8b = 0x95;
    *(uint8_t*)0x7fff001fed8a = 0x37;
    *(uint8_t*)0x7fff001fed89 = 0x29;
    *(uint64_t*)0x7fff001fed88 = v7428;

    // 0x1428a7df4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf1abc7cf2ba12afd;

    // 0x1428a7dfb: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7530;

    // 0x1428a7e44: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x49;
    *(uint8_t*)0x7fff001fecee = 0x14;
    *(uint8_t*)0x7fff001feced = 0x7a;
    *(uint8_t*)0x7fff001fecec = 0xd2;
    *(uint8_t*)0x7fff001feceb = 0xa8;
    *(uint8_t*)0x7fff001fecea = 0x37;
    *(uint8_t*)0x7fff001fece9 = 0xaf;
    *(uint64_t*)0x7fff001fece8 = v7619;

    // 0x1428a7e79: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7681;

    // 0x1428a7e87: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xad;
    *(uint8_t*)0x7fff001fed76 = 0xfd;
    *(uint8_t*)0x7fff001fed75 = 0xed;
    *(uint8_t*)0x7fff001fed74 = 0x51;
    *(uint8_t*)0x7fff001fed73 = 0xfd;
    *(uint8_t*)0x7fff001fed72 = 0x47;
    *(uint8_t*)0x7fff001fed71 = 0x52;
    *(uint64_t*)0x7fff001fed70 = v7710;

    // 0x1428a7f06: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7864;

    // 0x1428a7f2d: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x17;
    *(uint8_t*)0x7fff001fed96 = 0x18;
    *(uint8_t*)0x7fff001fed95 = 0xd1;
    *(uint8_t*)0x7fff001fed94 = 0x8d;
    *(uint8_t*)0x7fff001fed93 = 0x63;
    *(uint8_t*)0x7fff001fed92 = 0xd5;
    *(uint8_t*)0x7fff001fed91 = 0xf6;
    *(uint64_t*)0x7fff001fed90 = v7912;

    // 0x1428a7f39: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1428a7f6f: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001feda7 = 0x5b;
    *(uint8_t*)0x7fff001feda6 = 0xfd;
    *(uint8_t*)0x7fff001feda5 = 0xfa;
    *(uint8_t*)0x7fff001feda4 = 0x4;
    *(uint8_t*)0x7fff001feda3 = 0x1e;
    *(uint8_t*)0x7fff001feda2 = 0x26;
    *(uint8_t*)0x7fff001feda1 = 0xb;
    *(uint64_t*)0x7fff001feda0 = v7983;

    // 0x1428a7f91: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x33;
    *(uint8_t*)0x7fff001fecf6 = 0x67;
    *(uint8_t*)0x7fff001fecf5 = 0x86;
    *(uint8_t*)0x7fff001fecf4 = 0x1a;
    *(uint8_t*)0x7fff001fecf3 = 0x38;
    *(uint8_t*)0x7fff001fecf2 = 0xe2;
    *(uint8_t*)0x7fff001fecf1 = 0x75;
    *(uint64_t*)0x7fff001fecf0 = v8032;

    // 0x1428a7f9d: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1428a7fad: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6744;

    // 0x1428a7fe6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x19;
    *(uint8_t*)0x7fff001fed06 = 0xf3;
    *(uint8_t*)0x7fff001fed05 = 0x2c;
    *(uint8_t*)0x7fff001fed04 = 0x61;
    *(uint8_t*)0x7fff001fed03 = 0xec;
    *(uint8_t*)0x7fff001fed02 = 0x45;
    *(uint8_t*)0x7fff001fed01 = 0xab;
    *(uint64_t*)0x7fff001fed00 = v8132;

    // 0x1428a7ff6: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1428a8028: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8210;

    // 0x1428a8036: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0xe4;
    *(uint8_t*)0x7fff001fee1e = 0x48;
    *(uint8_t*)0x7fff001fee1d = 0xcc;
    *(uint8_t*)0x7fff001fee1c = 0xfc;
    *(uint8_t*)0x7fff001fee1b = 0xc1;
    *(uint8_t*)0x7fff001fee1a = 0x87;
    *(uint8_t*)0x7fff001fee19 = 0xd;
    *(uint64_t*)0x7fff001fee18 = v8239;

    // 0x1428a8080: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8329;

    // 0x1428a8090: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8342;

    // 0x1428a810a: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8372;

    // 0x1428a8111: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xdc;
    *(uint8_t*)0x7fff001fed56 = 0xa5;
    *(uint8_t*)0x7fff001fed55 = 0x3f;
    *(uint8_t*)0x7fff001fed54 = 0xbd;
    *(uint8_t*)0x7fff001fed53 = 0xfe;
    *(uint8_t*)0x7fff001fed52 = 0xdd;
    *(uint8_t*)0x7fff001fed51 = 0x6f;
    *(uint64_t*)0x7fff001fed50 = v8528;

    // 0x1428a8189: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8681;

    // 0x1428a81a8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8728;

    // 0x1428a81af: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t292;
    *(uint8_t*)0x7fff001fed6e = t293;
    *(uint8_t*)0x7fff001fed6d = t294;
    *(uint8_t*)0x7fff001fed6c = t295;
    *(uint8_t*)0x7fff001fed6b = t296;
    *(uint8_t*)0x7fff001fed6a = t297;
    *(uint8_t*)0x7fff001fed69 = t298;
    *(uint64_t*)0x7fff001fed68 = v8752;

    // 0x1428a8244: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t299;
    *(uint8_t*)0x7fff001fed46 = t300;
    *(uint8_t*)0x7fff001fed45 = t301;
    *(uint8_t*)0x7fff001fed44 = t302;
    *(uint8_t*)0x7fff001fed43 = t303;
    *(uint8_t*)0x7fff001fed42 = t304;
    *(uint8_t*)0x7fff001fed41 = t305;
    *(uint64_t*)0x7fff001fed40 = v8936;

    // 0x1428a8286: or ebx, edi
    *(bytes<0>*)<sym> = t306;

    // 0x1428a8288: cmp rdx, rsi
    *(bytes<0>*)<sym> = t307;

    // 0x1428a828b: adc r13d, edi
    *(bytes<0>*)<sym> = t308;

    // 0x1428a8291: cmp rdx, rax
    *(bytes<0>*)<sym> = v8989;

    // 0x1428a8294: sbb r13d, ebx
    *(bytes<0>*)<sym> = t309;

    // 0x1428a82a8: mov qword ptr [rcx + r12], rdx
    *(uint8_t*)0x7fff001ff00f = t310;
    *(uint8_t*)0x7fff001ff00e = t311;
    *(uint8_t*)0x7fff001ff00d = t312;
    *(uint8_t*)0x7fff001ff00c = t313;
    *(uint8_t*)0x7fff001ff00b = t314;
    *(uint8_t*)0x7fff001ff00a = t315;
    *(uint8_t*)0x7fff001ff009 = t316;
    *(uint64_t*)0x7fff001ff008 = v9067;

    // 0x1428a82f9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9187;

    // 0x1428a8307: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t317;
    *(uint8_t*)0x7fff001fed4e = t318;
    *(uint8_t*)0x7fff001fed4d = t319;
    *(uint8_t*)0x7fff001fed4c = t320;
    *(uint8_t*)0x7fff001fed4b = t321;
    *(uint8_t*)0x7fff001fed4a = t322;
    *(uint8_t*)0x7fff001fed49 = t323;
    *(uint64_t*)0x7fff001fed48 = v9209;

    // 0x1428a833a: or eax, r14d
    *(bytes<0>*)<sym> = t324;

    // 0x1428a833d: lea r10d, [r15 + r14]
    *(bytes<0>*)<sym> = t324;

    // 0x1428a8352: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t325;
    *(uint8_t*)0x7fff001fed3e = t326;
    *(uint8_t*)0x7fff001fed3d = t327;
    *(uint8_t*)0x7fff001fed3c = t328;
    *(uint8_t*)0x7fff001fed3b = t329;
    *(uint8_t*)0x7fff001fed3a = t330;
    *(uint8_t*)0x7fff001fed39 = t331;
    *(uint64_t*)0x7fff001fed38 = v9303;

    // 0x1428a8360: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t332;
    *(uint8_t*)0x7fff001fed16 = t333;
    *(uint8_t*)0x7fff001fed15 = t334;
    *(uint8_t*)0x7fff001fed14 = t335;
    *(uint8_t*)0x7fff001fed13 = t336;
    *(uint8_t*)0x7fff001fed12 = t337;
    *(uint8_t*)0x7fff001fed11 = t338;
    *(uint64_t*)0x7fff001fed10 = v9320;

    // 0x1428a8367: mov ecx, r14d
    *(bytes<0>*)<sym> = t324;

    // 0x1428a836f: and ecx, edx
    *(bytes<0>*)<sym> = t339;

    // 0x1428a8371: and esi, edx
    *(bytes<0>*)<sym> = t340;

    // 0x1428a837d: mov r8d, eax
    *(bytes<0>*)<sym> = t341;

    // 0x1428a8380: and r8d, edx
    *(bytes<0>*)<sym> = t342;

    // 0x1428a8390: lea ebx, [r9 + rax]
    *(bytes<0>*)<sym> = t341;

    // 0x1428a8394: or eax, r9d
    *(bytes<0>*)<sym> = t341;

    // 0x1428a8399: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a83a0: cmp r10d, esi
    *(bytes<0>*)<sym> = t343;

    // 0x1428a83aa: and esi, r11d
    *(bytes<0>*)<sym> = t344;

    // 0x1428a83af: sub ebx, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x1428a83b1: and r11d, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x1428a83c9: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a83d3: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a83e4: cmp r11d, esi
    *(bytes<0>*)<sym> = t347;

    // 0x1428a83eb: add eax, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x1428a83ed: neg eax
    *(bytes<0>*)<sym> = t349;

    // 0x1428a83ef: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t350;

    // 0x1428a841a: movzx eax, r15b
    *(bytes<0>*)<sym> = t351;
    *(bytes<0>*)<sym> = t352;

    // 0x1428a852b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9985;

    // 0x1428a8686: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0xdc;
    *(uint8_t*)0x7fff001fee46 = 0xa5;
    *(uint8_t*)0x7fff001fee45 = 0x3f;
    *(uint8_t*)0x7fff001fee44 = 0xbd;
    *(uint8_t*)0x7fff001fee43 = 0xfe;
    *(uint8_t*)0x7fff001fee42 = 0xdd;
    *(uint8_t*)0x7fff001fee41 = 0x6f;
    *(uint64_t*)0x7fff001fee40 = v10333;

    // 0x1428a8691: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t353;
    *(uint8_t*)0x7fff001fee4e = t354;
    *(uint8_t*)0x7fff001fee4d = t355;
    *(uint8_t*)0x7fff001fee4c = t356;
    *(uint8_t*)0x7fff001fee4b = t357;
    *(uint8_t*)0x7fff001fee4a = t358;
    *(uint8_t*)0x7fff001fee49 = t359;
    *(uint64_t*)0x7fff001fee48 = v10346;

    // 0x1428a869d: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t360;
    *(uint8_t*)0x7fff001fee76 = t361;
    *(uint8_t*)0x7fff001fee75 = t362;
    *(uint8_t*)0x7fff001fee74 = t363;
    *(uint8_t*)0x7fff001fee73 = t364;
    *(uint8_t*)0x7fff001fee72 = t365;
    *(uint8_t*)0x7fff001fee71 = t366;
    *(uint64_t*)0x7fff001fee70 = v10359;

    // 0x1428a86a9: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t367;
    *(uint8_t*)0x7fff001fee96 = t368;
    *(uint8_t*)0x7fff001fee95 = t369;
    *(uint8_t*)0x7fff001fee94 = t370;
    *(uint8_t*)0x7fff001fee93 = t371;
    *(uint8_t*)0x7fff001fee92 = t372;
    *(uint8_t*)0x7fff001fee91 = t373;
    *(uint64_t*)0x7fff001fee90 = v10372;

    // 0x1428a86ae: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t374;
    *(uint8_t*)0x7fff001fef2e = t375;
    *(uint8_t*)0x7fff001fef2d = t376;
    *(uint8_t*)0x7fff001fef2c = t377;
    *(uint8_t*)0x7fff001fef2b = t378;
    *(uint8_t*)0x7fff001fef2a = t379;
    *(uint8_t*)0x7fff001fef29 = t380;
    *(uint64_t*)0x7fff001fef28 = v9703;

    // 0x1428a86b6: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9866;

    // 0x1428a86be: mov qword ptr [r12 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t381;
    *(uint8_t*)0x7fff001fef3e = t382;
    *(uint8_t*)0x7fff001fef3d = t383;
    *(uint8_t*)0x7fff001fef3c = t384;
    *(uint8_t*)0x7fff001fef3b = t385;
    *(uint8_t*)0x7fff001fef3a = t386;
    *(uint8_t*)0x7fff001fef39 = t387;
    *(uint64_t*)0x7fff001fef38 = v9943;

    // 0x1428a86ca: mov qword ptr [r12 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10418;

    // 0x1428a86d2: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t388;
    *(uint8_t*)0x7fff001fef66 = t389;
    *(uint8_t*)0x7fff001fef65 = t390;
    *(uint8_t*)0x7fff001fef64 = t391;
    *(uint8_t*)0x7fff001fef63 = t392;
    *(uint8_t*)0x7fff001fef62 = t393;
    *(uint8_t*)0x7fff001fef61 = t394;
    *(uint64_t*)0x7fff001fef60 = v10199;

    // 0x1428a86da: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10223;

    // 0x1428a86e2: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t395;
    *(uint8_t*)0x7fff001fef96 = t396;
    *(uint8_t*)0x7fff001fef95 = t397;
    *(uint8_t*)0x7fff001fef94 = t398;
    *(uint8_t*)0x7fff001fef93 = t399;
    *(uint8_t*)0x7fff001fef92 = t400;
    *(uint8_t*)0x7fff001fef91 = t401;
    *(uint64_t*)0x7fff001fef90 = v10299;

    // 0x1428a8737: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t402;
    *(uint8_t*)0x7fff001fefb6 = t403;
    *(uint8_t*)0x7fff001fefb5 = t404;
    *(uint8_t*)0x7fff001fefb4 = t405;
    *(uint8_t*)0x7fff001fefb3 = t406;
    *(uint8_t*)0x7fff001fefb2 = t407;
    *(uint8_t*)0x7fff001fefb1 = t408;
    *(uint64_t*)0x7fff001fefb0 = v10552;

    // 0x1428a87bd: mov dword ptr [r12 + 0x198], ebx
    *(uint32_t*)0x7fff001fefd8 = 0xc9903822;

    // 0x1428a87f0: mov dword ptr [r12 + 0x19c], edx
    *(uint32_t*)0x7fff001fefdc = 0x5143348b;

    // 0x1428a8802: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10833;

    // 0x1428a8817: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10848;

    // 0x14039e547: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x14039e54c;

    // 0x14039e554: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x14039e558;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t409;
    *(uint8_t*)0x7fff001feff6 = t410;
    *(uint8_t*)0x7fff001feff5 = t411;
    *(uint8_t*)0x7fff001feff4 = t412;
    *(uint8_t*)0x7fff001feff3 = t413;
    *(uint8_t*)0x7fff001feff2 = t414;
    *(uint8_t*)0x7fff001feff1 = t415;
    *(uint64_t*)0x7fff001feff0 = v11036;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t416;
    *(uint8_t*)0x7fff001fefee = t417;
    *(uint8_t*)0x7fff001fefed = t418;
    *(uint8_t*)0x7fff001fefec = t419;
    *(uint8_t*)0x7fff001fefeb = t420;
    *(uint8_t*)0x7fff001fefea = t421;
    *(uint8_t*)0x7fff001fefe9 = t422;
    *(uint64_t*)0x7fff001fefe8 = v11044;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t423;
    *(uint8_t*)0x7fff001fefe6 = t424;
    *(uint8_t*)0x7fff001fefe5 = t425;
    *(uint8_t*)0x7fff001fefe4 = t426;
    *(uint8_t*)0x7fff001fefe3 = t427;
    *(uint8_t*)0x7fff001fefe2 = t428;
    *(uint8_t*)0x7fff001fefe1 = t429;
    *(uint64_t*)0x7fff001fefe0 = v11076;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t430;
    *(uint8_t*)0x7fff001fefde = t431;
    *(uint8_t*)0x7fff001fefdd = t432;
    *(uint8_t*)0x7fff001fefdc = t433;
    *(uint8_t*)0x7fff001fefdb = t434;
    *(uint8_t*)0x7fff001fefda = t435;
    *(uint8_t*)0x7fff001fefd9 = t436;
    *(uint64_t*)0x7fff001fefd8 = v11074;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;
```
