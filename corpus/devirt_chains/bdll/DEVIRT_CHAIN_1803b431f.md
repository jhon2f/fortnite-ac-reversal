# Devirtualized pseudocode — chain bdll_1803b431f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b431f` |
| seed | `0x2110c59852fc5565` |
| insns_emulated | `1015` |
| expected_insns | `923` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 902 |
| raw mem_writes | 1174 |
| stmts after lifting | 2076 |
| constant-only writes before fold | 1188 |
| constant-only writes after fold  | 1188 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 590 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x36ec83f058309543
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2831)
    t2 = concat(extract<63:8>(v2050), 0x0)
    t3 = (v2965 ^ v2963)
    t4 = (v2967 * v2963)
    t5 = (v2978 >> 0x3c)
    t6 = (v2987 >> 0x20)
    t7 = (v2989 >> (zext<64>(extract<7:0>(v2980)) & 0x3f))
    t8 = (v2996 ^ v2974)
    t9 = (v3003 * v2963)
   t10 = (v3016 ^ v3014)
   t11 = (v3018 * v3014)
   t12 = (v3029 >> 0x3c)
   t13 = (v3038 >> 0x20)
   t14 = (v3040 >> (zext<64>(extract<7:0>(v3031)) & 0x3f))
   t15 = (v3047 ^ v3025)
   t16 = (v3054 * v3014)
   t17 = (v3061 ^ v3010)
   t18 = (v3072 ^ v3065)
   t19 = (v3083 ^ v3081)
   t20 = (v3085 * v3081)
   t21 = (v3096 >> 0x3c)
   t22 = (v3105 >> 0x20)
   t23 = (v3107 >> (zext<64>(extract<7:0>(v3098)) & 0x3f))
   t24 = (v3114 ^ v3092)
   t25 = (v3121 * v3081)
   t26 = (v3128 ^ v3010)
   t27 = (v3139 ^ v3132)
   t28 = zext<?>(v3148)
   t29 = concat(extract<63:8>(v3149), 0x0)
   t30 = (v3141 | v3074)
   t31 = concat(0x0, ((v3187 == 1) ? 0x1 : 0x0))
   t32 = (v3193 ^ v3191)
   t33 = (v3195 * v3191)
   t34 = (v3206 >> 0x3c)
   t35 = (v3215 >> 0x20)
   t36 = (v3217 >> (zext<64>(extract<7:0>(v3208)) & 0x3f))
   t37 = (v3224 ^ v3202)
   t38 = (v3231 * v3191)
   t39 = (v3238 ^ v3010)
   t40 = concat(0x0, ((v3257 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3263)
   t42 = (v3457 + v3498)
   t43 = (v3502 + v3510)
   t44 = (v3531 * v3512)
   t45 = (v3498 - v3533)
   t46 = (v3459 + v3548)
   t47 = (v3700 - v3338)
   t48 = (v2857 - v4072)
   t49 = (v4074 - v4090)
   t50 = (v4107 + v4099)
   t51 = (v4090 + v4072)
   t52 = (v2945 ^ v4154)
   t53 = (v4156 * v4154)
   t54 = (v4167 >> 0x3c)
   t55 = (v4176 >> 0x20)
   t56 = (v4178 >> (zext<64>(extract<7:0>(v4169)) & 0x3f))
   t57 = (v4185 ^ v4163)
   t58 = (v4192 * v4154)
   t59 = (v4199 ^ v3010)
   t60 = (v4408 + v4210)
   t61 = (v4410 * v3264)
   t62 = (v4431 - v4418)
   t63 = (v4454 + v4418)
   t64 = (v4639 - v4646)
   t65 = (v4662 + v4654)
   t66 = (v4882 - v4718)
   t67 = (v5070 - v4718)
   t68 = (v5093 + v5085)
   t69 = (v5330 - v5322)
   t70 = (v5497 - v4718)
   t71 = (v5536 + v5528)
   t72 = (v5322 + v3284)
   t73 = (v5562 + v5554)
   t74 = (v5601 + v3548)
   t75 = (v5623 + v5619)
   t76 = (v5633 - v5619)
   t77 = (v5643 - v5625)
   t78 = (v5661 + v5597)
   t79 = (v5625 + v5861)
   t80 = (v5941 + v5933)
   t81 = (v5989 - v5987)
   t82 = concat(extract<63:8>(v5955), 0x0)
   t83 = concat(extract<63:8>(v5955), 0xe)
   t84 = (v6032 - v5987)
   t85 = (v6066 + v6034)
   t86 = (v6106 + v6116)
   t87 = (v6163 + v6155)
   t88 = (v6246 - v6248)
   t89 = (v6244 + v6264)
   t90 = (v6288 * v6280)
   t91 = -(v6290)
   t92 = (v6302 + v6294)
   t93 = (v6304 + v6264)
   t94 = (v6320 + v6294)
   t95 = (v6290 + v6336)
   t96 = (v6328 + v6352)
   t97 = (v6359 - v6336)
   t98 = (v6328 + v6371)
   t99 = (v6378 - v6336)
  t100 = (v6280 - v6340)
  t101 = (v6408 + v6416)
  t102 = (v6472 + v6464)
  t103 = (v6492 + v6340)
  t104 = (v6547 - v6545)
  t105 = (v6549 - v6352)
  t106 = (v6565 + v6557)
  t107 = concat(extract<63:8>(v6557), 0xe)
  t108 = concat(extract<63:8>(v6557), 0xf)
  t109 = (v6606 - v6602)
  t110 = (v6622 + v6614)
  t111 = (v6632 + v6602)
  t112 = (v6642 + v6650)
  t113 = (v6683 - v6685)
  t114 = (v6699 - v6685)
  t115 = (v6806 - v6640)
  t116 = (v6808 - v6816)
  t117 = (v6828 + v6826)
  t118 = (v6842 - v6838)
  t119 = (v6858 + v6850)
  t120 = (v6868 + v6838)
  t121 = (v6984 + v4203)
  t122 = (v6996 | v6998)
  t123 = (v7009 * v6998)
  t124 = (v6976 * v6998)
  t125 = (v7025 * v6998)
  t126 = (v6986 * v6998)
  t127 = (v6998 * v6955)
  t128 = (v6966 - v7035)
  t129 = (v7047 + v7039)
  t130 = (v7100 - v7035)
  t131 = (v7102 - v7087)
  t132 = (v7134 + v7035)
  t133 = (v7138 + v7087)
  t134 = (v7204 * v7196)
  t135 = (v7217 + v7211)
  t136 = (v7244 + v7017)
  t137 = (v7265 + v7021)
  t138 = (v7286 + v7027)
  t139 = (v7309 + v7031)
  t140 = (v7394 + v5576)
  t141 = (v7556 * v7554)
  t142 = (v7562 >> 0x20)
  t143 = (v7571 >> 0x3c)
  t144 = (v7564 >> (zext<64>(extract<7:0>(v7573)) & 0x3f))
  t145 = (v7580 ^ v7558)
  t146 = (v7587 * v7554)
  t147 = (v7594 ^ v7552)
  t148 = (v7605 * v7598)
  t149 = (v7611 ^ v7607)
  t150 = (v7598 * v7628)
  t151 = (v7634 ^ v7630)
  t152 = (v7653 * v7550)
  t153 = extract<127:64>((zext<?>(v7653) * zext<?>(v7550)))
  t154 = extract<63:0>(bvudiv(concat(v7656, v7655), zext<?>(v7442)))
  t155 = extract<63:0>(bvurem(concat(v7656, v7655), zext<?>(v7442)))
  t156 = extract<63:56>(v2059)
  t157 = extract<55:48>(v2059)
  t158 = extract<47:40>(v2059)
  t159 = extract<39:32>(v2059)
  t160 = extract<31:24>(v2059)
  t161 = extract<23:16>(v2059)
  t162 = extract<15:8>(v2059)
  t163 = extract<63:56>(v2050)
  t164 = extract<55:48>(v2050)
  t165 = extract<47:40>(v2050)
  t166 = extract<39:32>(v2050)
  t167 = extract<31:24>(v2050)
  t168 = extract<23:16>(v2050)
  t169 = extract<15:8>(v2050)
  t170 = extract<63:56>(v2056)
  t171 = extract<55:48>(v2056)
  t172 = extract<47:40>(v2056)
  t173 = extract<39:32>(v2056)
  t174 = extract<31:24>(v2056)
  t175 = extract<23:16>(v2056)
  t176 = extract<15:8>(v2056)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v2055)
  t192 = extract<55:48>(v2055)
  t193 = extract<47:40>(v2055)
  t194 = extract<39:32>(v2055)
  t195 = extract<31:24>(v2055)
  t196 = extract<23:16>(v2055)
  t197 = extract<15:8>(v2055)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2247)
  t213 = extract<55:48>(v2247)
  t214 = extract<47:40>(v2247)
  t215 = extract<39:32>(v2247)
  t216 = extract<31:24>(v2247)
  t217 = extract<23:16>(v2247)
  t218 = extract<15:8>(v2247)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2053)
  t227 = extract<55:48>(v2053)
  t228 = extract<47:40>(v2053)
  t229 = extract<39:32>(v2053)
  t230 = extract<31:24>(v2053)
  t231 = extract<23:16>(v2053)
  t232 = extract<15:8>(v2053)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2831)
  t241 = extract<55:48>(v2831)
  t242 = extract<47:40>(v2831)
  t243 = extract<39:32>(v2831)
  t244 = extract<31:24>(v2831)
  t245 = extract<23:16>(v2831)
  t246 = extract<15:8>(v2831)
  t247 = extract<31:0>(v2957)
  t248 = (v3242 - v3249)
  t249 = (extract<31:0>(v3261) & extract<31:0>(v3189))
  t250 = extract<63:56>(v3264)
  t251 = extract<55:48>(v3264)
  t252 = extract<47:40>(v3264)
  t253 = extract<39:32>(v3264)
  t254 = extract<31:24>(v3263)
  t255 = extract<23:16>(v3263)
  t256 = extract<15:8>(v3263)
  t257 = extract<63:56>(v3297)
  t258 = extract<55:48>(v3297)
  t259 = extract<47:40>(v3297)
  t260 = extract<39:32>(v3297)
  t261 = extract<31:24>(v3297)
  t262 = extract<23:16>(v3297)
  t263 = extract<15:8>(v3297)
  t264 = extract<63:56>(v3312)
  t265 = extract<55:48>(v3312)
  t266 = extract<47:40>(v3312)
  t267 = extract<39:32>(v3312)
  t268 = extract<31:24>(v3312)
  t269 = extract<23:16>(v3312)
  t270 = extract<15:8>(v3312)
  t271 = extract<63:56>(v3325)
  t272 = extract<55:48>(v3325)
  t273 = extract<47:40>(v3325)
  t274 = extract<39:32>(v3325)
  t275 = extract<31:24>(v3325)
  t276 = extract<23:16>(v3325)
  t277 = extract<15:8>(v3325)
  t278 = extract<63:56>(v3353)
  t279 = extract<55:48>(v3353)
  t280 = extract<47:40>(v3353)
  t281 = extract<39:32>(v3353)
  t282 = extract<31:24>(v3353)
  t283 = extract<23:16>(v3353)
  t284 = extract<15:8>(v3353)
  t285 = extract<63:56>(v3366)
  t286 = extract<55:48>(v3366)
  t287 = extract<47:40>(v3366)
  t288 = extract<39:32>(v3366)
  t289 = extract<31:24>(v3366)
  t290 = extract<23:16>(v3366)
  t291 = extract<15:8>(v3366)
  t292 = extract<63:56>(v3392)
  t293 = extract<55:48>(v3392)
  t294 = extract<47:40>(v3392)
  t295 = extract<39:32>(v3392)
  t296 = extract<31:24>(v3392)
  t297 = extract<23:16>(v3392)
  t298 = extract<15:8>(v3392)
  t299 = extract<63:56>(v3512)
  t300 = extract<55:48>(v3512)
  t301 = extract<47:40>(v3512)
  t302 = extract<39:32>(v3512)
  t303 = extract<31:24>(v3512)
  t304 = extract<23:16>(v3512)
  t305 = extract<15:8>(v3512)
  t306 = extract<63:56>(v3533)
  t307 = extract<55:48>(v3533)
  t308 = extract<47:40>(v3533)
  t309 = extract<39:32>(v3533)
  t310 = extract<31:24>(v3533)
  t311 = extract<23:16>(v3533)
  t312 = extract<15:8>(v3533)
  t313 = extract<63:56>(v3548)
  t314 = extract<55:48>(v3548)
  t315 = extract<47:40>(v3548)
  t316 = extract<39:32>(v3548)
  t317 = extract<31:24>(v3548)
  t318 = extract<23:16>(v3548)
  t319 = extract<15:8>(v3548)
  t320 = extract<63:56>(v3567)
  t321 = extract<55:48>(v3567)
  t322 = extract<47:40>(v3567)
  t323 = extract<39:32>(v3567)
  t324 = extract<31:24>(v3567)
  t325 = extract<23:16>(v3567)
  t326 = extract<15:8>(v3567)
  t327 = extract<63:56>(v3338)
  t328 = extract<55:48>(v3338)
  t329 = extract<47:40>(v3338)
  t330 = extract<39:32>(v3338)
  t331 = extract<31:24>(v3338)
  t332 = extract<23:16>(v3338)
  t333 = extract<15:8>(v3338)
  t334 = extract<63:56>(v4203)
  t335 = extract<55:48>(v4203)
  t336 = extract<47:40>(v4203)
  t337 = extract<39:32>(v4203)
  t338 = extract<31:24>(v4203)
  t339 = extract<23:16>(v4203)
  t340 = extract<15:8>(v4203)
  t341 = extract<63:56>(v5576)
  t342 = extract<55:48>(v5576)
  t343 = extract<47:40>(v5576)
  t344 = extract<39:32>(v5576)
  t345 = extract<31:24>(v5576)
  t346 = extract<23:16>(v5576)
  t347 = extract<15:8>(v5576)
  t348 = extract<63:56>(v5584)
  t349 = extract<55:48>(v5584)
  t350 = extract<47:40>(v5584)
  t351 = extract<39:32>(v5584)
  t352 = extract<31:24>(v5584)
  t353 = extract<23:16>(v5584)
  t354 = extract<15:8>(v5584)
  t355 = extract<63:56>(v5955)
  t356 = extract<55:48>(v5955)
  t357 = extract<47:40>(v5955)
  t358 = extract<39:32>(v5955)
  t359 = extract<31:24>(v5955)
  t360 = extract<23:16>(v5955)
  t361 = extract<15:8>(v5955)
  t362 = extract<63:56>(v6177)
  t363 = extract<55:48>(v6177)
  t364 = extract<47:40>(v6177)
  t365 = extract<39:32>(v6177)
  t366 = extract<31:24>(v6177)
  t367 = extract<23:16>(v6177)
  t368 = extract<15:8>(v6177)
  t369 = extract<63:56>(v6524)
  t370 = extract<55:48>(v6524)
  t371 = extract<47:40>(v6524)
  t372 = extract<39:32>(v6524)
  t373 = extract<31:24>(v6524)
  t374 = extract<23:16>(v6524)
  t375 = extract<15:8>(v6524)
  t376 = extract<63:56>(v6664)
  t377 = extract<55:48>(v6664)
  t378 = extract<47:40>(v6664)
  t379 = extract<39:32>(v6664)
  t380 = extract<31:24>(v6664)
  t381 = extract<23:16>(v6664)
  t382 = extract<15:8>(v6664)
  t383 = extract<63:56>(v6888)
  t384 = extract<55:48>(v6888)
  t385 = extract<47:40>(v6888)
  t386 = extract<39:32>(v6888)
  t387 = extract<31:24>(v6888)
  t388 = extract<23:16>(v6888)
  t389 = extract<15:8>(v6888)
  t390 = extract<63:56>(v7154)
  t391 = extract<55:48>(v7154)
  t392 = extract<47:40>(v7154)
  t393 = extract<39:32>(v7154)
  t394 = extract<31:24>(v7154)
  t395 = extract<23:16>(v7154)
  t396 = extract<15:8>(v7154)
  t397 = extract<63:56>(v7225)
  t398 = extract<55:48>(v7225)
  t399 = extract<47:40>(v7225)
  t400 = extract<39:32>(v7225)
  t401 = extract<31:24>(v7225)
  t402 = extract<23:16>(v7225)
  t403 = extract<15:8>(v7225)
  t404 = extract<63:56>(v7246)
  t405 = extract<55:48>(v7246)
  t406 = extract<47:40>(v7246)
  t407 = extract<39:32>(v7246)
  t408 = extract<31:24>(v7246)
  t409 = extract<23:16>(v7246)
  t410 = extract<15:8>(v7246)
  t411 = extract<63:56>(v7267)
  t412 = extract<55:48>(v7267)
  t413 = extract<47:40>(v7267)
  t414 = extract<39:32>(v7267)
  t415 = extract<31:24>(v7267)
  t416 = extract<23:16>(v7267)
  t417 = extract<15:8>(v7267)
  t418 = extract<63:56>(v7288)
  t419 = extract<55:48>(v7288)
  t420 = extract<47:40>(v7288)
  t421 = extract<39:32>(v7288)
  t422 = extract<31:24>(v7288)
  t423 = extract<23:16>(v7288)
  t424 = extract<15:8>(v7288)
  t425 = extract<63:56>(v7317)
  t426 = extract<55:48>(v7317)
  t427 = extract<47:40>(v7317)
  t428 = extract<39:32>(v7317)
  t429 = extract<31:24>(v7317)
  t430 = extract<23:16>(v7317)
  t431 = extract<15:8>(v7317)
  t432 = extract<63:56>(v7478)
  t433 = extract<55:48>(v7478)
  t434 = extract<47:40>(v7478)
  t435 = extract<39:32>(v7478)
  t436 = extract<31:24>(v7478)
  t437 = extract<23:16>(v7478)
  t438 = extract<15:8>(v7478)
  t439 = extract<63:56>(v7436)
  t440 = extract<55:48>(v7436)
  t441 = extract<47:40>(v7436)
  t442 = extract<39:32>(v7436)
  t443 = extract<31:24>(v7436)
  t444 = extract<23:16>(v7436)
  t445 = extract<15:8>(v7436)
  t446 = extract<63:56>(v7470)
  t447 = extract<55:48>(v7470)
  t448 = extract<47:40>(v7470)
  t449 = extract<39:32>(v7470)
  t450 = extract<31:24>(v7470)
  t451 = extract<23:16>(v7470)
  t452 = extract<15:8>(v7470)
  t453 = (v7464 & v7613)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814dcd08: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18046c52a: mov rbp, rsp
    rbp = v2809;

    // 0x18046c534: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18046c543: mov rcx, qword ptr [r12 + 0x1b0]
    rcx = v2770;

    // 0x18046c556: mov r9, rsi
    r9 = v2857;

    // 0x18046c559: sub r9, rax
    r9 = t1;

    // 0x18046c57f: mov r14, rdx
    r14 = v2900;

    // 0x18046c59c: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x18046c5b1: setb r8b
    r8 = t2;

    // 0x18046c5c3: mov r10, r15
    r10 = v2945;

    // 0x18046c5c6: xor r10, rdi
    r10 = t3;

    // 0x18046c5c9: imul r10, rdi
    r10 = t4;

    // 0x18046c5cd: mov rcx, r10
    rcx = v2974;

    // 0x18046c5d0: shr rcx, 0x3c
    rcx = t5;

    // 0x18046c5d4: mov rdx, r10
    rdx = v2974;

    // 0x18046c5d7: shr rdx, 0x20
    rdx = t6;

    // 0x18046c5db: shr rdx, cl
    rdx = t7;

    // 0x18046c5de: xor rdx, r10
    rdx = t8;

    // 0x18046c5e1: imul rdx, rdi
    rdx = t9;

    // 0x18046c5ef: mov r10, r15
    r10 = v2945;

    // 0x18046c5f2: xor r10, rdi
    r10 = t10;

    // 0x18046c5f5: imul r10, rdi
    r10 = t11;

    // 0x18046c5f9: mov rcx, r10
    rcx = v3025;

    // 0x18046c5fc: shr rcx, 0x3c
    rcx = t12;

    // 0x18046c600: mov r11, r10
    r11 = v3025;

    // 0x18046c603: shr r11, 0x20
    r11 = t13;

    // 0x18046c607: shr r11, cl
    r11 = t14;

    // 0x18046c60a: xor r11, r10
    r11 = t15;

    // 0x18046c60d: imul r11, rdi
    r11 = t16;

    // 0x18046c611: xor r11, rdx
    r11 = t17;

    // 0x18046c61e: xor r10, r11
    r10 = t18;

    // 0x18046c62b: mov r11, r15
    r11 = v2945;

    // 0x18046c62e: xor r11, rdi
    r11 = t19;

    // 0x18046c631: imul r11, rdi
    r11 = t20;

    // 0x18046c635: mov rcx, r11
    rcx = v3092;

    // 0x18046c638: shr rcx, 0x3c
    rcx = t21;

    // 0x18046c63c: mov rbx, r11
    rbx = v3092;

    // 0x18046c63f: shr rbx, 0x20
    rbx = t22;

    // 0x18046c643: shr rbx, cl
    rbx = t23;

    // 0x18046c646: xor rbx, r11
    rbx = t24;

    // 0x18046c649: imul rbx, rdi
    rbx = t25;

    // 0x18046c64d: xor rbx, rdx
    rbx = t26;

    // 0x18046c65a: xor rcx, rbx
    rcx = t27;

    // 0x18046c65d: mov ebx, r8d
    rbx = t28;

    // 0x18046c660: or bl, r14b
    rbx = t29;

    // 0x18046c670: or rcx, r10
    rcx = t30;

    // 0x18046c673: sete bl
    rbx = t31;

    // 0x18046c680: mov r11, r15
    r11 = v2945;

    // 0x18046c683: xor r11, r10
    r11 = t32;

    // 0x18046c686: imul r11, r10
    r11 = t33;

    // 0x18046c68a: mov rcx, r11
    rcx = v3202;

    // 0x18046c68d: shr rcx, 0x3c
    rcx = t34;

    // 0x18046c691: mov r14, r11
    r14 = v3202;

    // 0x18046c694: shr r14, 0x20
    r14 = t35;

    // 0x18046c698: shr r14, cl
    r14 = t36;

    // 0x18046c69b: xor r14, r11
    r14 = t37;

    // 0x18046c69e: imul r14, r10
    r14 = t38;

    // 0x18046c6a2: xor r14, rdx
    r14 = t39;

    // 0x18046c6b7: sete cl
    rcx = t40;

    // 0x18046c6ba: and ecx, ebx
    rcx = t41;

    // 0x18046c6bc: mov r14, rcx
    r14 = v3264;

    // 0x18046c6c3: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18046c6ce: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18046c6da: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18046c6df: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x18046c6e8: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x18046c6f7: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x18046c6ff: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18046c70e: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x18046c71d: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x18046c72c: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18046c738: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18046c753: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x18046c762: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2742;

    // 0x18046c771: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2755;

    // 0x18046c77d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18046c78a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2831;

    // 0x18046c79f: mov rbx, r10
    rbx = v3463;

    // 0x18046c7c1: add rax, r9
    rax = t42;

    // 0x18046c7ce: add rax, r11
    rax = t43;

    // 0x18046c7d5: mov r11, r14
    r11 = v3271;

    // 0x18046c7d8: imul r11, rax
    r11 = t44;

    // 0x18046c7e0: sub r9, r11
    r9 = t45;

    // 0x18046c7e7: add rcx, r9
    rcx = t46;

    // 0x18046c7fd: or r10, r12
    r10 = v3489;

    // 0x18046c80a: mov rax, qword ptr [rbp - 0x30]
    rax = v2844;

    // 0x18046c81b: mov rcx, rdi
    rcx = v3310;

    // 0x18046c824: mov r11, rsi
    r11 = v2857;

    // 0x18046c82a: mov r8, qword ptr [rbp - 0x18]
    r8 = v3158;

    // 0x18046c850: mov r10, rsi
    r10 = v2857;

    // 0x18046c85a: sub r10, r13
    r10 = t47;

    // 0x18046c872: mov rdi, rax
    rdi = v3625;

    // 0x18046c87f: mov rbx, rsi
    rbx = v2857;

    // 0x18046c896: add r11, r10
    r11 = v3747;

    // 0x18046c8ba: mov rbx, rcx
    rbx = v3636;

    // 0x18046c8f7: mov r14, qword ptr [rbp - 0x28]
    r14 = v2932;

    // 0x18046c8fb: imul r10, r14
    r10 = v3857;

    // 0x18046c908: mov rax, qword ptr [rbp - 0x10]
    rax = v2900;

    // 0x18046c910: add r10, r13
    r10 = v3898;

    // 0x18046c949: sub rcx, r13
    rcx = v3980;

    // 0x18046c966: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3379;

    // 0x18046c98b: add rbx, r13
    rbx = v4037;

    // 0x18046c996: mov rax, qword ptr [rbp - 0x20]
    rax = v3392;

    // 0x18046c99a: sub rsi, rax
    rsi = t48;

    // 0x18046c99d: mov rcx, r8
    rcx = v3664;

    // 0x18046c9b1: mov r12, rdi
    r12 = v3745;

    // 0x18046c9b4: sub rsi, r10
    rsi = t49;

    // 0x18046c9c1: add r11, rsi
    r11 = t50;

    // 0x18046c9c8: mov rcx, qword ptr [rcx + rax]
    rcx = v3692;

    // 0x18046c9d3: add r10, rax
    r10 = t51;

    // 0x18046c9d6: add r10, r11
    r10 = v4134;

    // 0x18046c9f1: xor r15, rsi
    r15 = t52;

    // 0x18046c9f4: imul r15, rsi
    r15 = t53;

    // 0x18046c9f8: mov rcx, r15
    rcx = v4163;

    // 0x18046c9fb: shr rcx, 0x3c
    rcx = t54;

    // 0x18046c9ff: mov rdi, r15
    rdi = v4163;

    // 0x18046ca02: shr rdi, 0x20
    rdi = t55;

    // 0x18046ca06: shr rdi, cl
    rdi = t56;

    // 0x18046ca09: xor rdi, r15
    rdi = t57;

    // 0x18046ca0c: imul rdi, rsi
    rdi = t58;

    // 0x18046ca10: xor rdi, rdx
    rdi = t59;

    // 0x18046ca13: mov r9, rdi
    r9 = v4203;

    // 0x18046ca27: mov rax, r10
    rax = v4152;

    // 0x18046ca2a: xor rax, rsi
    rax = v4223;

    // 0x18046ca31: mov rcx, rax
    rcx = v4234;

    // 0x18046ca38: mov rdx, rax
    rdx = v4234;

    // 0x18046ca4f: mov r8, r10
    r8 = v4152;

    // 0x18046ca52: xor r8, rdi
    r8 = v4270;

    // 0x18046ca59: mov rcx, r8
    rcx = v4281;

    // 0x18046ca60: mov rax, r8
    rax = v4281;

    // 0x18046ca82: mov rdi, r10
    rdi = v4152;

    // 0x18046ca85: xor rdi, rsi
    rdi = v4332;

    // 0x18046ca8c: mov rcx, rdi
    rcx = v4343;

    // 0x18046ca93: mov r8, rdi
    r8 = v4343;

    // 0x18046cacb: add rsi, r9
    rsi = t60;

    // 0x18046cace: imul rsi, qword ptr [rbp - 0x80]
    rsi = t61;

    // 0x18046cae3: sub rdx, rsi
    rdx = t62;

    // 0x18046caee: imul rdx, r8
    rdx = v4433;

    // 0x18046cb06: mov r9, r10
    r9 = v4152;

    // 0x18046cb09: mov rbx, r10
    rbx = v4152;

    // 0x18046cb13: xor r9, r8
    r9 = v4474;

    // 0x18046cb1a: mov rcx, r9
    rcx = v4498;

    // 0x18046cb21: mov r10, r9
    r10 = v4498;

    // 0x18046cb49: mov r11, r8
    r11 = v4562;

    // 0x18046cb56: mov r9, rbx
    r9 = v4478;

    // 0x18046cb59: xor r9, r8
    r9 = v4566;

    // 0x18046cb60: mov rcx, r9
    rcx = v4577;

    // 0x18046cb67: mov r10, r9
    r10 = v4577;

    // 0x18046cb78: mov rbx, r11
    rbx = v4608;

    // 0x18046cb89: add rdx, rsi
    rdx = t63;

    // 0x18046cb8c: sub r10, rdx
    r10 = t64;

    // 0x18046cb99: add r11, r10
    r11 = t65;

    // 0x18046cba6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3379;

    // 0x18046cbaa: mov r8, rsi
    r8 = v4674;

    // 0x18046cbad: xor r8, rdi
    r8 = v4672;

    // 0x18046cbb4: mov rcx, r8
    rcx = v4685;

    // 0x18046cbbb: mov rax, r8
    rax = v4685;

    // 0x18046cbc2: shr rax, cl
    rax = v4700;

    // 0x18046cbc9: add r11, rdx
    r11 = v4646;

    // 0x18046cbdd: mov rdi, rsi
    rdi = v4674;

    // 0x18046cbe0: xor rdi, rdx
    rdi = v4737;

    // 0x18046cbe7: mov rcx, rdi
    rcx = v4748;

    // 0x18046cbee: mov r9, rdi
    r9 = v4748;

    // 0x18046cc0c: mov rdi, rsi
    rdi = v4674;

    // 0x18046cc0f: xor rdi, rdx
    rdi = v4795;

    // 0x18046cc16: mov rcx, rdi
    rcx = v4806;

    // 0x18046cc1d: mov r8, rdi
    r8 = v4806;

    // 0x18046cc4e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2900;

    // 0x18046cc5f: sub r14, r11
    r14 = t66;

    // 0x18046cc80: mov r8, rsi
    r8 = v4674;

    // 0x18046cc83: xor r8, rdx
    r8 = v4925;

    // 0x18046cc8a: mov rcx, r8
    rcx = v4936;

    // 0x18046cc91: mov r10, r8
    r10 = v4936;

    // 0x18046ccbf: mov rbx, rcx
    rbx = v4999;

    // 0x18046ccd0: mov rdx, rsi
    rdx = v4674;

    // 0x18046ccd3: xor rdx, rax
    rdx = v5019;

    // 0x18046ccda: mov rcx, rdx
    rcx = v5030;

    // 0x18046cce1: mov r10, rdx
    r10 = v5030;

    // 0x18046ccf5: sub r10, r11
    r10 = t67;

    // 0x18046ccf8: sub r10, r14
    r10 = v5077;

    // 0x18046cd05: add r8, r10
    r8 = t68;

    // 0x18046cd12: mov rdi, rsi
    rdi = v4674;

    // 0x18046cd15: mov r9, rsi
    r9 = v4674;

    // 0x18046cd18: xor r9, rdx
    r9 = v5103;

    // 0x18046cd1f: mov rcx, r9
    rcx = v5116;

    // 0x18046cd26: mov rax, r9
    rax = v5116;

    // 0x18046cd3d: mov r13, rsi
    r13 = v4674;

    // 0x18046cd40: xor r13, r10
    r13 = v5152;

    // 0x18046cd47: mov rcx, r13
    rcx = v5163;

    // 0x18046cd4e: mov r9, r13
    r9 = v5163;

    // 0x18046cd70: mov r10, rsi
    r10 = v4674;

    // 0x18046cd73: xor r10, rdx
    r10 = v5214;

    // 0x18046cd7a: mov rcx, r10
    rcx = v5225;

    // 0x18046cd81: mov r13, r10
    r13 = v5225;

    // 0x18046cdb3: mov rax, r12
    rax = v4097;

    // 0x18046cdc1: mov r12, qword ptr [rbp - 0x38]
    r12 = v3945;

    // 0x18046cdcc: add r10, r11
    r10 = v4718;

    // 0x18046cdd9: sub rsi, r10
    rsi = t69;

    // 0x18046cdf4: mov rdx, rdi
    rdx = v5105;

    // 0x18046cdf7: xor rdx, r13
    rdx = v5355;

    // 0x18046cdfe: mov rcx, rdx
    rcx = v5366;

    // 0x18046ce05: mov rax, rdx
    rax = v5366;

    // 0x18046ce3a: xor rdi, rax
    rdi = v5439;

    // 0x18046ce41: mov rcx, rdi
    rcx = v5448;

    // 0x18046ce48: mov r12, rdi
    r12 = v5448;

    // 0x18046ce62: sub r12, r11
    r12 = t70;

    // 0x18046ce65: sub r12, r14
    r12 = v5504;

    // 0x18046ce68: sub r12, r8
    r12 = v5512;

    // 0x18046ce6b: sub r12, rsi
    r12 = v5520;

    // 0x18046ce78: add rax, r12
    rax = t71;

    // 0x18046ce7b: add r10, qword ptr [rbp - 0xb0]
    r10 = t72;

    // 0x18046ce82: add r10, rsi
    r10 = v5546;

    // 0x18046ce8f: add rcx, r10
    rcx = t73;

    // 0x18046ce96: add rcx, rax
    rcx = v5564;

    // 0x18046ce99: mov r14, rcx
    r14 = v5576;

    // 0x18046cead: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4152;

    // 0x18046ceb4: add rcx, rdi
    rcx = v5597;

    // 0x18046ceb7: add rcx, qword ptr [rbp - 0x40]
    rcx = t74;

    // 0x18046cebb: mov rax, qword ptr [rbp - 0x20]
    rax = v4441;

    // 0x18046cebf: imul rcx, rax
    rcx = v5609;

    // 0x18046cec3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3533;

    // 0x18046cec7: add rsi, rcx
    rsi = t75;

    // 0x18046ceca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3567;

    // 0x18046cece: sub rdx, rcx
    rdx = t76;

    // 0x18046ced1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3512;

    // 0x18046ced5: sub rcx, rsi
    rcx = t77;

    // 0x18046ced8: mov r9, qword ptr [rbp - 0x18]
    r9 = v4608;

    // 0x18046cedc: mov rbx, r9
    rbx = v5653;

    // 0x18046cee3: sub rdx, rbx
    rdx = v5635;

    // 0x18046cee6: add rdx, rdi
    rdx = t78;

    // 0x18046cefa: imul r10, rax
    r10 = v5679;

    // 0x18046cf13: sub r10, rax
    r10 = v5687;

    // 0x18046cf23: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4892;

    // 0x18046cf2f: sub r10, rax
    r10 = v5716;

    // 0x18046cf3f: mov r11, qword ptr [rbp - 0x10]
    r11 = v4999;

    // 0x18046cf4b: sub r10, rax
    r10 = v5751;

    // 0x18046cf63: sub r10, rax
    r10 = v5786;

    // 0x18046cf7b: or r13, r15
    r13 = v5340;

    // 0x18046cf90: add rsi, rax
    rsi = t79;

    // 0x18046cf93: sub rcx, rbx
    rcx = v5645;

    // 0x18046cf96: add rsi, rbx
    rsi = v5865;

    // 0x18046cf99: mov rax, rdx
    rax = v5669;

    // 0x18046cfa0: mov r15, rdi
    r15 = v5734;

    // 0x18046cfa3: sub rcx, rax
    rcx = v5873;

    // 0x18046cfa6: sub rdx, rax
    rdx = v5669;

    // 0x18046cfa9: add rsi, rax
    rsi = v5881;

    // 0x18046cfb0: sub rdx, rcx
    rdx = v5905;

    // 0x18046cfb3: add rsi, rcx
    rsi = v5913;

    // 0x18046cfc0: add rax, rsi
    rax = t80;

    // 0x18046cfc7: add rax, rdx
    rax = v5943;

    // 0x18046cfca: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x18046cfda: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3366;

    // 0x18046cfe1: mov r8, qword ptr [rbp - 0x60]
    r8 = v3312;

    // 0x18046cfe5: sub r8, rdi
    r8 = t81;

    // 0x18046cfe8: mov al, byte ptr [rbp - 0x70]
    rax = t82;

    // 0x18046cfeb: or al, byte ptr [rbp - 1]
    rax = t83;

    // 0x18046cff4: or rbx, r9
    rbx = v5653;

    // 0x18046cff7: mov rax, rbx
    rax = v6017;

    // 0x18046cffe: mov r10, qword ptr [rbp - 0x98]
    r10 = v3340;

    // 0x18046d005: mov rcx, r10
    rcx = v6030;

    // 0x18046d008: sub rcx, rdi
    rcx = t84;

    // 0x18046d015: mov r9, qword ptr [rbp - 0x30]
    r9 = v2844;

    // 0x18046d02d: lea rdx, [r14 + rcx]
    rdx = t85;

    // 0x18046d031: sub rdx, rax
    rdx = v6074;

    // 0x18046d03c: add rdi, rsi
    rdi = v5987;

    // 0x18046d03f: sub r8, rsi
    r8 = v5991;

    // 0x18046d042: sub rcx, rax
    rcx = v6034;

    // 0x18046d052: mov rsi, r9
    rsi = v6044;

    // 0x18046d055: add rcx, r15
    rcx = t86;

    // 0x18046d058: sub rcx, rdx
    rcx = v6125;

    // 0x18046d05b: mov rax, r8
    rax = v6098;

    // 0x18046d062: add rdi, rax
    rdi = v6090;

    // 0x18046d065: sub rcx, rax
    rcx = v6133;

    // 0x18046d072: add rax, rcx
    rax = t87;

    // 0x18046d079: add rax, rdi
    rax = v6147;

    // 0x18046d08b: mov r12, qword ptr [rbp - 0x68]
    r12 = v3444;

    // 0x18046d0a2: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3325;

    // 0x18046d0a9: mov r8, r9
    r8 = v6244;

    // 0x18046d0ac: mov rax, qword ptr [rbp - 0x90]
    rax = v3431;

    // 0x18046d0b3: sub r8, rax
    r8 = t88;

    // 0x18046d0cc: add r9, rax
    r9 = t89;

    // 0x18046d0cf: add r9, rcx
    r9 = v6272;

    // 0x18046d0d2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3264;

    // 0x18046d0d6: imul rdi, r9
    rdi = t90;

    // 0x18046d0da: sub rcx, rdi
    rcx = t91;

    // 0x18046d0dd: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3809;

    // 0x18046d0e4: add rdx, rcx
    rdx = t92;

    // 0x18046d0e7: add rdx, rax
    rdx = t93;

    // 0x18046d0ed: add rax, rcx
    rax = t94;

    // 0x18046d0f0: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6312;

    // 0x18046d0f5: add rdi, rdx
    rdi = t95;

    // 0x18046d102: mov r10, rsi
    r10 = v6123;

    // 0x18046d108: lea rcx, [rax + r11]
    rcx = t96;

    // 0x18046d10c: sub rcx, rdx
    rcx = t97;

    // 0x18046d11c: add rax, rsi
    rax = t98;

    // 0x18046d11f: sub rax, rdx
    rax = t99;

    // 0x18046d122: sub r9, rdi
    r9 = t100;

    // 0x18046d125: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4608;

    // 0x18046d12d: sub rcx, rdx
    rcx = v6361;

    // 0x18046d13a: add rcx, r10
    rcx = t101;

    // 0x18046d13d: mov r12, qword ptr [rbp - 0x28]
    r12 = v4892;

    // 0x18046d145: sub rax, rdx
    rax = v6386;

    // 0x18046d14c: sub rax, rcx
    rax = v6432;

    // 0x18046d14f: sub r9, r10
    r9 = v6394;

    // 0x18046d152: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4999;

    // 0x18046d15a: sub rax, r9
    rax = v6442;

    // 0x18046d167: add rcx, rax
    rcx = t102;

    // 0x18046d16a: add r8, qword ptr [rbp - 0x90]
    r8 = v3431;

    // 0x18046d17f: add rax, rdi
    rax = t103;

    // 0x18046d182: add rax, r10
    rax = v6496;

    // 0x18046d185: add rax, r9
    rax = v6504;

    // 0x18046d18c: add rax, rcx
    rax = v6512;

    // 0x18046d18f: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x18046d19d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3340;

    // 0x18046d1a4: mov rax, qword ptr [rbp - 0xe8]
    rax = v3338;

    // 0x18046d1ab: sub rax, rdi
    rax = t104;

    // 0x18046d1ae: sub rax, r11
    rax = t105;

    // 0x18046d1bb: add rcx, rax
    rcx = t106;

    // 0x18046d1be: mov al, byte ptr [rbp - 1]
    rax = t107;

    // 0x18046d1c1: or al, byte ptr [rbp - 2]
    rax = t108;

    // 0x18046d1ca: or rax, rdx
    rax = v6586;

    // 0x18046d1cd: mov r10, rdx
    r10 = v6458;

    // 0x18046d1d0: imul rcx, rax
    rcx = v6567;

    // 0x18046d1d7: sub rsi, rcx
    rsi = t109;

    // 0x18046d1e4: add rdx, rsi
    rdx = t110;

    // 0x18046d1ea: mov rsi, rdi
    rsi = v6545;

    // 0x18046d1ed: add r11, rcx
    r11 = t111;

    // 0x18046d1fa: add r11, rcx
    r11 = t112;

    // 0x18046d201: add r11, rdx
    r11 = v6652;

    // 0x18046d20b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3353;

    // 0x18046d212: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4121;

    // 0x18046d219: sub r8, rcx
    r8 = t113;

    // 0x18046d220: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3297;

    // 0x18046d227: sub rdi, rcx
    rdi = t114;

    // 0x18046d22a: add rcx, rbx
    rcx = v6685;

    // 0x18046d22d: sub rdi, rbx
    rdi = v6701;

    // 0x18046d230: sub r8, rbx
    r8 = v6687;

    // 0x18046d233: mov rdx, rdi
    rdx = v6717;

    // 0x18046d23a: add rcx, rdx
    rcx = v6709;

    // 0x18046d23d: sub r8, rdx
    r8 = v6725;

    // 0x18046d240: sub rdi, rdx
    rdi = v6717;

    // 0x18046d247: add rcx, r8
    rcx = v6739;

    // 0x18046d24a: sub rdi, r8
    rdi = v6755;

    // 0x18046d251: add rdi, rcx
    rdi = v6767;

    // 0x18046d25b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2831;

    // 0x18046d262: sub rcx, rsi
    rcx = t115;

    // 0x18046d265: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6046;

    // 0x18046d269: sub rcx, rdi
    rcx = t116;

    // 0x18046d26c: mov rdx, rcx
    rdx = v6818;

    // 0x18046d279: add rcx, rdx
    rcx = t117;

    // 0x18046d27c: imul rcx, rax
    rcx = v6830;

    // 0x18046d283: sub r15, rcx
    r15 = t118;

    // 0x18046d290: add rax, r15
    rax = t119;

    // 0x18046d296: add r14, rcx
    r14 = t120;

    // 0x18046d29d: add r14, rax
    r14 = v6876;

    // 0x18046d2a7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3379;

    // 0x18046d2ab: mov r11, rsi
    r11 = v6907;

    // 0x18046d2ae: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3418;

    // 0x18046d2c7: mov rcx, rdx
    rcx = v6911;

    // 0x18046d2ca: mov rbx, rdx
    rbx = v6911;

    // 0x18046d2d5: add rax, rcx
    rax = v6931;

    // 0x18046d2d8: add rsi, rax
    rsi = v6939;

    // 0x18046d2db: mov r10, rsi
    r10 = v6947;

    // 0x18046d30a: add rax, qword ptr [rbp - 0xc8]
    rax = t121;

    // 0x18046d311: mov r14, qword ptr [rbp - 0x20]
    r14 = v4441;

    // 0x18046d315: mov rsi, r14
    rsi = v6994;

    // 0x18046d318: mov r8, qword ptr [rbp - 0x80]
    r8 = v3264;

    // 0x18046d31c: or rsi, r8
    rsi = t122;

    // 0x18046d32c: imul rdx, r8
    rdx = t123;

    // 0x18046d330: imul rcx, r8
    rcx = t124;

    // 0x18046d334: mov r12, qword ptr [rbp - 0x70]
    r12 = v6200;

    // 0x18046d338: imul r12, r8
    r12 = t125;

    // 0x18046d33c: imul rax, r8
    rax = t126;

    // 0x18046d340: imul r8, r10
    r8 = t127;

    // 0x18046d344: sub rdi, r8
    rdi = t128;

    // 0x18046d351: add r9, rdi
    r9 = t129;

    // 0x18046d354: or r13, qword ptr [rbp - 0x28]
    r13 = v4892;

    // 0x18046d358: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4999;

    // 0x18046d35c: or rsi, rdi
    rsi = v7000;

    // 0x18046d35f: or rsi, r13
    rsi = v7066;

    // 0x18046d362: or r13, rdi
    r13 = v7064;

    // 0x18046d365: imul r9, r14
    r9 = v7049;

    // 0x18046d369: mov r15, qword ptr [rbp - 0x18]
    r15 = v4608;

    // 0x18046d36d: or r13, r15
    r13 = v7091;

    // 0x18046d370: mov rdi, r10
    rdi = v6955;

    // 0x18046d373: sub rdi, r8
    rdi = t130;

    // 0x18046d376: sub rdi, r9
    rdi = t131;

    // 0x18046d37d: mov r10, rdi
    r10 = v7118;

    // 0x18046d380: add r11, rbx
    r11 = v6929;

    // 0x18046d391: add rdi, r8
    rdi = t132;

    // 0x18046d394: add rdi, r9
    rdi = t133;

    // 0x18046d397: add rdi, r10
    rdi = v7146;

    // 0x18046d39a: mov r10, qword ptr [rbp - 0x88]
    r10 = v2673;

    // 0x18046d3b6: mov r9, qword ptr [rbp - 0x110]
    r9 = v3405;

    // 0x18046d3cd: or rsi, r15
    rsi = v7073;

    // 0x18046d3d0: imul rsi, r8
    rsi = t134;

    // 0x18046d3e1: add r8, rsi
    r8 = t135;

    // 0x18046d3f5: add rsi, rdx
    rsi = t136;

    // 0x18046d409: add rdx, rcx
    rdx = t137;

    // 0x18046d41d: add rcx, r12
    rcx = t138;

    // 0x18046d438: add rcx, rax
    rcx = t139;

    // 0x18046d442: mov r12, r10
    r12 = v7162;

    // 0x18046d44f: imul rax, r14
    rax = v7338;

    // 0x18046d45a: add rax, qword ptr [rbp - 0x58]
    rax = v7344;

    // 0x18046d45e: add rax, qword ptr [rbp - 0x50]
    rax = v7352;

    // 0x18046d462: add rax, qword ptr [rbp - 0x48]
    rax = v7360;

    // 0x18046d466: add rax, qword ptr [rbp - 0x40]
    rax = v7368;

    // 0x18046d46a: add rax, qword ptr [rbp - 0x38]
    rax = v7376;

    // 0x18046d47b: add rcx, qword ptr [rbp - 0xb8]
    rcx = t140;

    // 0x18046d489: pop rbp
    rbp = v2057;

    // 0x180405187: mov rsp, r12
    rsp = v7336;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5955;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6177;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6524;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6664;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6787;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6888;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v7154;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7225;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7452;

    // 0x18014a178: mov rax, rcx
    rax = v7450;

    // 0x18014a185: mov rsi, rcx
    rsi = v7450;

    // 0x18014a188: imul rsi, r11
    rsi = t141;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7558;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t142;

    // 0x18014a193: mov rcx, rsi
    rcx = v7558;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t143;

    // 0x18014a19a: shr rdx, cl
    rdx = t144;

    // 0x18014a19d: xor rdx, rsi
    rdx = t145;

    // 0x18014a1a0: imul rdx, r11
    rdx = t146;

    // 0x18014a1a4: xor rdx, rax
    rdx = t147;

    // 0x18014a1b1: imul rax, rdx
    rax = t148;

    // 0x18014a1bf: xor rcx, rax
    rcx = t149;

    // 0x18014a1d1: imul rdx, rax
    rdx = t150;

    // 0x18014a1df: xor rsi, rdx
    rsi = t151;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7613;

    // 0x18014a1ea: mov rax, r11
    rax = v7643;

    // 0x18014a1ed: mul r10
    rax = t152;
    rdx = t153;

    // 0x18014a1f0: div r8
    rax = t154;
    rdx = t155;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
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
    *(uint8_t*)0x7fff001fee7f = t163;
    *(uint8_t*)0x7fff001fee7e = t164;
    *(uint8_t*)0x7fff001fee7d = t165;
    *(uint8_t*)0x7fff001fee7c = t166;
    *(uint8_t*)0x7fff001fee7b = t167;
    *(uint8_t*)0x7fff001fee7a = t168;
    *(uint8_t*)0x7fff001fee79 = t169;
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
    *(uint8_t*)0x7fff001fee27 = t170;
    *(uint8_t*)0x7fff001fee26 = t171;
    *(uint8_t*)0x7fff001fee25 = t172;
    *(uint8_t*)0x7fff001fee24 = t173;
    *(uint8_t*)0x7fff001fee23 = t174;
    *(uint8_t*)0x7fff001fee22 = t175;
    *(uint8_t*)0x7fff001fee21 = t176;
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
    *(uint8_t*)0x7fff001feebf = t177;
    *(uint8_t*)0x7fff001feebe = t178;
    *(uint8_t*)0x7fff001feebd = t179;
    *(uint8_t*)0x7fff001feebc = t180;
    *(uint8_t*)0x7fff001feebb = t181;
    *(uint8_t*)0x7fff001feeba = t182;
    *(uint8_t*)0x7fff001feeb9 = t183;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t184;
    *(uint8_t*)0x7fff001feec6 = t185;
    *(uint8_t*)0x7fff001feec5 = t186;
    *(uint8_t*)0x7fff001feec4 = t187;
    *(uint8_t*)0x7fff001feec3 = t188;
    *(uint8_t*)0x7fff001feec2 = t189;
    *(uint8_t*)0x7fff001feec1 = t190;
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
    *(uint8_t*)0x7fff001feee7 = t191;
    *(uint8_t*)0x7fff001feee6 = t192;
    *(uint8_t*)0x7fff001feee5 = t193;
    *(uint8_t*)0x7fff001feee4 = t194;
    *(uint8_t*)0x7fff001feee3 = t195;
    *(uint8_t*)0x7fff001feee2 = t196;
    *(uint8_t*)0x7fff001feee1 = t197;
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
    *(uint8_t*)0x7fff001feeff = t198;
    *(uint8_t*)0x7fff001feefe = t199;
    *(uint8_t*)0x7fff001feefd = t200;
    *(uint8_t*)0x7fff001feefc = t201;
    *(uint8_t*)0x7fff001feefb = t202;
    *(uint8_t*)0x7fff001feefa = t203;
    *(uint8_t*)0x7fff001feef9 = t204;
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
    *(uint8_t*)0x7fff001fef0f = t205;
    *(uint8_t*)0x7fff001fef0e = t206;
    *(uint8_t*)0x7fff001fef0d = t207;
    *(uint8_t*)0x7fff001fef0c = t208;
    *(uint8_t*)0x7fff001fef0b = t209;
    *(uint8_t*)0x7fff001fef0a = t210;
    *(uint8_t*)0x7fff001fef09 = t211;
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
    *(uint8_t*)0x7fff001fef37 = t212;
    *(uint8_t*)0x7fff001fef36 = t213;
    *(uint8_t*)0x7fff001fef35 = t214;
    *(uint8_t*)0x7fff001fef34 = t215;
    *(uint8_t*)0x7fff001fef33 = t216;
    *(uint8_t*)0x7fff001fef32 = t217;
    *(uint8_t*)0x7fff001fef31 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef7f = t226;
    *(uint8_t*)0x7fff001fef7e = t227;
    *(uint8_t*)0x7fff001fef7d = t228;
    *(uint8_t*)0x7fff001fef7c = t229;
    *(uint8_t*)0x7fff001fef7b = t230;
    *(uint8_t*)0x7fff001fef7a = t231;
    *(uint8_t*)0x7fff001fef79 = t232;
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
    *(uint8_t*)0x7fff001fefbf = t233;
    *(uint8_t*)0x7fff001fefbe = t234;
    *(uint8_t*)0x7fff001fefbd = t235;
    *(uint8_t*)0x7fff001fefbc = t236;
    *(uint8_t*)0x7fff001fefbb = t237;
    *(uint8_t*)0x7fff001fefba = t238;
    *(uint8_t*)0x7fff001fefb9 = t239;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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

    // 0x1803b4336: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814dcd19: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814dcd27: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1814dcd39: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1814dcd4b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1814dcd60: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18046c529: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18046c53c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t240;
    *(uint8_t*)0x7fff001fed96 = t241;
    *(uint8_t*)0x7fff001fed95 = t242;
    *(uint8_t*)0x7fff001fed94 = t243;
    *(uint8_t*)0x7fff001fed93 = t244;
    *(uint8_t*)0x7fff001fed92 = t245;
    *(uint8_t*)0x7fff001fed91 = t246;
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x18046c54b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x59;
    *(uint8_t*)0x7fff001fee06 = 0xb7;
    *(uint8_t*)0x7fff001fee05 = 0x48;
    *(uint8_t*)0x7fff001fee04 = 0xda;
    *(uint8_t*)0x7fff001fee03 = 0x3;
    *(uint8_t*)0x7fff001fee02 = 0x19;
    *(uint8_t*)0x7fff001fee01 = 0x89;
    *(uint64_t*)0x7fff001fee00 = v2844;

    // 0x18046c566: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfb18ff13e814e789;

    // 0x18046c569: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18046c579: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfb18ff13e814e78a;

    // 0x18046c582: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x18046c592: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x506524e4e7b2474;

    // 0x18046c598: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2932;

    // 0x18046c5ae: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x506524e4e7b2473;

    // 0x18046c65d: mov ebx, r8d
    *(bytes<0>*)<sym> = t247;

    // 0x18046c666: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3158;

    // 0x18046c6af: cmp r14, rcx
    *(bytes<0>*)<sym> = t248;

    // 0x18046c6ba: and ecx, ebx
    *(bytes<0>*)<sym> = t249;

    // 0x18046c6bf: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t250;
    *(uint8_t*)0x7fff001fedb6 = t251;
    *(uint8_t*)0x7fff001fedb5 = t252;
    *(uint8_t*)0x7fff001fedb4 = t253;
    *(uint8_t*)0x7fff001fedb3 = t254;
    *(uint8_t*)0x7fff001fedb2 = t255;
    *(uint8_t*)0x7fff001fedb1 = t256;
    *(uint64_t*)0x7fff001fedb0 = v3264;

    // 0x18046c6c7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x57;
    *(uint8_t*)0x7fff001fed86 = 0x3a;
    *(uint8_t*)0x7fff001fed85 = 0x94;
    *(uint8_t*)0x7fff001fed84 = 0x5b;
    *(uint8_t*)0x7fff001fed83 = 0x5a;
    *(uint8_t*)0x7fff001fed82 = 0x8b;
    *(uint8_t*)0x7fff001fed81 = 0x9;
    *(uint64_t*)0x7fff001fed80 = v3284;

    // 0x18046c6d3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t257;
    *(uint8_t*)0x7fff001fed36 = t258;
    *(uint8_t*)0x7fff001fed35 = t259;
    *(uint8_t*)0x7fff001fed34 = t260;
    *(uint8_t*)0x7fff001fed33 = t261;
    *(uint8_t*)0x7fff001fed32 = t262;
    *(uint8_t*)0x7fff001fed31 = t263;
    *(uint64_t*)0x7fff001fed30 = v3297;

    // 0x18046c6e4: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t264;
    *(uint8_t*)0x7fff001fedd6 = t265;
    *(uint8_t*)0x7fff001fedd5 = t266;
    *(uint8_t*)0x7fff001fedd4 = t267;
    *(uint8_t*)0x7fff001fedd3 = t268;
    *(uint8_t*)0x7fff001fedd2 = t269;
    *(uint8_t*)0x7fff001fedd1 = t270;
    *(uint64_t*)0x7fff001fedd0 = v3312;

    // 0x18046c6f0: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t271;
    *(uint8_t*)0x7fff001fed46 = t272;
    *(uint8_t*)0x7fff001fed45 = t273;
    *(uint8_t*)0x7fff001fed44 = t274;
    *(uint8_t*)0x7fff001fed43 = t275;
    *(uint8_t*)0x7fff001fed42 = t276;
    *(uint8_t*)0x7fff001fed41 = t277;
    *(uint64_t*)0x7fff001fed40 = v3325;

    // 0x18046c707: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3340;

    // 0x18046c716: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t278;
    *(uint8_t*)0x7fff001fed3e = t279;
    *(uint8_t*)0x7fff001fed3d = t280;
    *(uint8_t*)0x7fff001fed3c = t281;
    *(uint8_t*)0x7fff001fed3b = t282;
    *(uint8_t*)0x7fff001fed3a = t283;
    *(uint8_t*)0x7fff001fed39 = t284;
    *(uint64_t*)0x7fff001fed38 = v3353;

    // 0x18046c725: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t285;
    *(uint8_t*)0x7fff001fed56 = t286;
    *(uint8_t*)0x7fff001fed55 = t287;
    *(uint8_t*)0x7fff001fed54 = t288;
    *(uint8_t*)0x7fff001fed53 = t289;
    *(uint8_t*)0x7fff001fed52 = t290;
    *(uint8_t*)0x7fff001fed51 = t291;
    *(uint64_t*)0x7fff001fed50 = v3366;

    // 0x18046c734: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3379;

    // 0x18046c740: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t292;
    *(uint8_t*)0x7fff001fee16 = t293;
    *(uint8_t*)0x7fff001fee15 = t294;
    *(uint8_t*)0x7fff001fee14 = t295;
    *(uint8_t*)0x7fff001fee13 = t296;
    *(uint8_t*)0x7fff001fee12 = t297;
    *(uint8_t*)0x7fff001fee11 = t298;
    *(uint64_t*)0x7fff001fee10 = v3392;

    // 0x18046c74c: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3405;

    // 0x18046c75b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x62;
    *(uint8_t*)0x7fff001fed2e = 0xf0;
    *(uint8_t*)0x7fff001fed2d = 0x75;
    *(uint8_t*)0x7fff001fed2c = 0xfc;
    *(uint8_t*)0x7fff001fed2b = 0xa2;
    *(uint8_t*)0x7fff001fed2a = 0x11;
    *(uint8_t*)0x7fff001fed29 = 0x7c;
    *(uint64_t*)0x7fff001fed28 = v3418;

    // 0x18046c76a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xcb;
    *(uint8_t*)0x7fff001feda6 = 0xf3;
    *(uint8_t*)0x7fff001feda5 = 0xcd;
    *(uint8_t*)0x7fff001feda4 = 0x5;
    *(uint8_t*)0x7fff001feda3 = 0xb1;
    *(uint8_t*)0x7fff001feda2 = 0x32;
    *(uint8_t*)0x7fff001feda1 = 0x14;
    *(uint64_t*)0x7fff001feda0 = v3431;

    // 0x18046c779: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3444;

    // 0x18046c7a5: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x18046c7d1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t299;
    *(uint8_t*)0x7fff001fedde = t300;
    *(uint8_t*)0x7fff001feddd = t301;
    *(uint8_t*)0x7fff001feddc = t302;
    *(uint8_t*)0x7fff001feddb = t303;
    *(uint8_t*)0x7fff001fedda = t304;
    *(uint8_t*)0x7fff001fedd9 = t305;
    *(uint64_t*)0x7fff001fedd8 = v3512;

    // 0x18046c7dc: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t306;
    *(uint8_t*)0x7fff001fedee = t307;
    *(uint8_t*)0x7fff001feded = t308;
    *(uint8_t*)0x7fff001fedec = t309;
    *(uint8_t*)0x7fff001fedeb = t310;
    *(uint8_t*)0x7fff001fedea = t311;
    *(uint8_t*)0x7fff001fede9 = t312;
    *(uint64_t*)0x7fff001fede8 = v3533;

    // 0x18046c7e3: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t313;
    *(uint8_t*)0x7fff001fedf6 = t314;
    *(uint8_t*)0x7fff001fedf5 = t315;
    *(uint8_t*)0x7fff001fedf4 = t316;
    *(uint8_t*)0x7fff001fedf3 = t317;
    *(uint8_t*)0x7fff001fedf2 = t318;
    *(uint8_t*)0x7fff001fedf1 = t319;
    *(uint64_t*)0x7fff001fedf0 = v3548;

    // 0x18046c7ea: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t320;
    *(uint8_t*)0x7fff001fede6 = t321;
    *(uint8_t*)0x7fff001fede5 = t322;
    *(uint8_t*)0x7fff001fede4 = t323;
    *(uint8_t*)0x7fff001fede3 = t324;
    *(uint8_t*)0x7fff001fede2 = t325;
    *(uint8_t*)0x7fff001fede1 = t326;
    *(uint64_t*)0x7fff001fede0 = v3567;

    // 0x18046c7f2: cmp r12, rbx
    *(bytes<0>*)<sym> = v3489;

    // 0x18046c832: mov qword ptr [r11 + r10], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x8;
    *(uint64_t*)0x18 = v3646;

    // 0x18046c853: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t327;
    *(uint8_t*)0x7fff001fed4e = t328;
    *(uint8_t*)0x7fff001fed4d = t329;
    *(uint8_t*)0x7fff001fed4c = t330;
    *(uint8_t*)0x7fff001fed4b = t331;
    *(uint8_t*)0x7fff001fed4a = t332;
    *(uint8_t*)0x7fff001fed49 = t333;
    *(uint64_t*)0x7fff001fed48 = v3338;

    // 0x18046c861: mov qword ptr [r10 + r13], r11
    *(uint8_t*)0x7 = 0x3c;
    *(uint8_t*)0x6 = 0x57;
    *(uint8_t*)0x5 = 0xe9;
    *(uint8_t*)0x4 = 0xdc;
    *(uint8_t*)0x3 = 0x25;
    *(uint8_t*)0x2 = 0xeb;
    *(uint8_t*)0x1 = 0xee;
    *(uint64_t*)0x0 = v3692;

    // 0x18046c878: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v3636;

    // 0x18046c8b3: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xf5;
    *(uint8_t*)0x7fff001fed62 = 0xb8;
    *(uint8_t*)0x7fff001fed61 = 0xea;
    *(uint64_t*)0x7fff001fed60 = v3809;

    // 0x18046c920: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xac53e203c0176924;

    // 0x18046c927: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3945;

    // 0x18046c935: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x180320c7f = 0x0;
    *(uint8_t*)0x180320c7e = 0x0;
    *(uint8_t*)0x180320c7d = 0x0;
    *(uint8_t*)0x180320c7c = 0x0;
    *(uint8_t*)0x180320c7b = 0xf5;
    *(uint8_t*)0x180320c7a = 0xb8;
    *(uint8_t*)0x180320c79 = 0xea;
    *(uint64_t*)0x180320c78 = v3809;

    // 0x18046c992: mov qword ptr [r11 + r10], rbx
    *(uint8_t*)0x180320c87 = 0x0;
    *(uint8_t*)0x180320c86 = 0x0;
    *(uint8_t*)0x180320c85 = 0x0;
    *(uint8_t*)0x180320c84 = 0x0;
    *(uint8_t*)0x180320c83 = 0x3c;
    *(uint8_t*)0x180320c82 = 0x55;
    *(uint8_t*)0x180320c81 = 0x46;
    *(uint64_t*)0x180320c80 = v4049;

    // 0x18046c9cc: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x3c;
    *(uint8_t*)0x7fff001fed5e = 0x57;
    *(uint8_t*)0x7fff001fed5d = 0xe9;
    *(uint8_t*)0x7fff001fed5c = 0xdc;
    *(uint8_t*)0x7fff001fed5b = 0x25;
    *(uint8_t*)0x7fff001fed5a = 0xeb;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v4121;

    // 0x18046ca16: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t334;
    *(uint8_t*)0x7fff001fed6e = t335;
    *(uint8_t*)0x7fff001fed6d = t336;
    *(uint8_t*)0x7fff001fed6c = t337;
    *(uint8_t*)0x7fff001fed6b = t338;
    *(uint8_t*)0x7fff001fed6a = t339;
    *(uint8_t*)0x7fff001fed69 = t340;
    *(uint64_t*)0x7fff001fed68 = v4203;

    // 0x18046caea: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4441;

    // 0x18046cb0c: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4152;

    // 0x18046cb42: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x831e91d7c07289f4;

    // 0x18046cb7b: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4608;

    // 0x18046cc65: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4892;

    // 0x18046ccaf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb350d677dd3129bd;

    // 0x18046ccc2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4999;

    // 0x18046cdbb: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe;

    // 0x18046ce29: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x50fa6a40fb61076b;

    // 0x18046ce9c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t341;
    *(uint8_t*)0x7fff001fed7e = t342;
    *(uint8_t*)0x7fff001fed7d = t343;
    *(uint8_t*)0x7fff001fed7c = t344;
    *(uint8_t*)0x7fff001fed7b = t345;
    *(uint8_t*)0x7fff001fed7a = t346;
    *(uint8_t*)0x7fff001fed79 = t347;
    *(uint64_t*)0x7fff001fed78 = v5576;

    // 0x18046cf0f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5701;

    // 0x18046cf2b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5736;

    // 0x18046cf47: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5771;

    // 0x18046cf5f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5804;

    // 0x18046cf77: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5837;

    // 0x18046cfd1: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t348;
    *(uint8_t*)0x7fff001fee46 = t349;
    *(uint8_t*)0x7fff001fee45 = t350;
    *(uint8_t*)0x7fff001fee44 = t351;
    *(uint8_t*)0x7fff001fee43 = t352;
    *(uint8_t*)0x7fff001fee42 = t353;
    *(uint8_t*)0x7fff001fee41 = t354;
    *(uint64_t*)0x7fff001fee40 = v5584;

    // 0x18046cfd5: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t355;
    *(uint8_t*)0x7fff001fee7e = t356;
    *(uint8_t*)0x7fff001fee7d = t357;
    *(uint8_t*)0x7fff001fee7c = t358;
    *(uint8_t*)0x7fff001fee7b = t359;
    *(uint8_t*)0x7fff001fee7a = t360;
    *(uint8_t*)0x7fff001fee79 = t361;
    *(uint64_t*)0x7fff001fee78 = v5955;

    // 0x18046d01c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xc3;
    *(uint8_t*)0x7fff001fedd6 = 0x7e;
    *(uint8_t*)0x7fff001fedd5 = 0xa7;
    *(uint8_t*)0x7fff001fedd4 = 0x3b;
    *(uint8_t*)0x7fff001fedd3 = 0x94;
    *(uint8_t*)0x7fff001fedd2 = 0xb0;
    *(uint8_t*)0x7fff001fedd1 = 0xf1;
    *(uint64_t*)0x7fff001fedd0 = v6046;

    // 0x18046d07c: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t362;
    *(uint8_t*)0x7fff001feebe = t363;
    *(uint8_t*)0x7fff001feebd = t364;
    *(uint8_t*)0x7fff001feebc = t365;
    *(uint8_t*)0x7fff001feebb = t366;
    *(uint8_t*)0x7fff001feeba = t367;
    *(uint8_t*)0x7fff001feeb9 = t368;
    *(uint64_t*)0x7fff001feeb8 = v6177;

    // 0x18046d092: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xf7;
    *(uint8_t*)0x7fff001fedc6 = 0xa7;
    *(uint8_t*)0x7fff001fedc5 = 0xd;
    *(uint8_t*)0x7fff001fedc4 = 0xd3;
    *(uint8_t*)0x7fff001fedc3 = 0xaf;
    *(uint8_t*)0x7fff001fedc2 = 0xa5;
    *(uint8_t*)0x7fff001fedc1 = 0x8c;
    *(uint64_t*)0x7fff001fedc0 = v6200;

    // 0x18046d09e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6226;

    // 0x18046d196: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t369;
    *(uint8_t*)0x7fff001feec6 = t370;
    *(uint8_t*)0x7fff001feec5 = t371;
    *(uint8_t*)0x7fff001feec4 = t372;
    *(uint8_t*)0x7fff001feec3 = t373;
    *(uint8_t*)0x7fff001feec2 = t374;
    *(uint8_t*)0x7fff001feec1 = t375;
    *(uint64_t*)0x7fff001feec0 = v6524;

    // 0x18046d204: mov qword ptr [r9 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t376;
    *(uint8_t*)0x7fff001feee6 = t377;
    *(uint8_t*)0x7fff001feee5 = t378;
    *(uint8_t*)0x7fff001feee4 = t379;
    *(uint8_t*)0x7fff001feee3 = t380;
    *(uint8_t*)0x7fff001feee2 = t381;
    *(uint8_t*)0x7fff001feee1 = t382;
    *(uint64_t*)0x7fff001feee0 = v6664;

    // 0x18046d254: mov qword ptr [r9 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = 0x3c;
    *(uint8_t*)0x7fff001fef0e = 0x57;
    *(uint8_t*)0x7fff001fef0d = 0xe9;
    *(uint8_t*)0x7fff001fef0c = 0xdc;
    *(uint8_t*)0x7fff001fef0b = 0x25;
    *(uint8_t*)0x7fff001fef0a = 0xeb;
    *(uint8_t*)0x7fff001fef09 = 0xee;
    *(uint64_t*)0x7fff001fef08 = v6787;

    // 0x18046d2a0: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t383;
    *(uint8_t*)0x7fff001fef36 = t384;
    *(uint8_t*)0x7fff001fef35 = t385;
    *(uint8_t*)0x7fff001fef34 = t386;
    *(uint8_t*)0x7fff001fef33 = t387;
    *(uint8_t*)0x7fff001fef32 = t388;
    *(uint8_t*)0x7fff001fef31 = t389;
    *(uint64_t*)0x7fff001fef30 = v6888;

    // 0x18046d3a1: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
    *(uint64_t*)0x7fff001fefb0 = v7154;

    // 0x18046d3e4: mov qword ptr [r10 + 0x190], r8
    *(uint8_t*)0x7fff001fefd7 = t397;
    *(uint8_t*)0x7fff001fefd6 = t398;
    *(uint8_t*)0x7fff001fefd5 = t399;
    *(uint8_t*)0x7fff001fefd4 = t400;
    *(uint8_t*)0x7fff001fefd3 = t401;
    *(uint8_t*)0x7fff001fefd2 = t402;
    *(uint8_t*)0x7fff001fefd1 = t403;
    *(uint64_t*)0x7fff001fefd0 = v7225;

    // 0x18046d3f8: mov qword ptr [r10 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t404;
    *(uint8_t*)0x7fff001fefde = t405;
    *(uint8_t*)0x7fff001fefdd = t406;
    *(uint8_t*)0x7fff001fefdc = t407;
    *(uint8_t*)0x7fff001fefdb = t408;
    *(uint8_t*)0x7fff001fefda = t409;
    *(uint8_t*)0x7fff001fefd9 = t410;
    *(uint64_t*)0x7fff001fefd8 = v7246;

    // 0x18046d40c: mov qword ptr [r10 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t411;
    *(uint8_t*)0x7fff001fefe6 = t412;
    *(uint8_t*)0x7fff001fefe5 = t413;
    *(uint8_t*)0x7fff001fefe4 = t414;
    *(uint8_t*)0x7fff001fefe3 = t415;
    *(uint8_t*)0x7fff001fefe2 = t416;
    *(uint8_t*)0x7fff001fefe1 = t417;
    *(uint64_t*)0x7fff001fefe0 = v7267;

    // 0x18046d420: mov qword ptr [r10 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t418;
    *(uint8_t*)0x7fff001fefee = t419;
    *(uint8_t*)0x7fff001fefed = t420;
    *(uint8_t*)0x7fff001fefec = t421;
    *(uint8_t*)0x7fff001fefeb = t422;
    *(uint8_t*)0x7fff001fefea = t423;
    *(uint8_t*)0x7fff001fefe9 = t424;
    *(uint64_t*)0x7fff001fefe8 = v7288;

    // 0x18046d43b: mov qword ptr [r10 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t425;
    *(uint8_t*)0x7fff001feff6 = t426;
    *(uint8_t*)0x7fff001feff5 = t427;
    *(uint8_t*)0x7fff001feff4 = t428;
    *(uint8_t*)0x7fff001feff3 = t429;
    *(uint8_t*)0x7fff001feff2 = t430;
    *(uint8_t*)0x7fff001feff1 = t431;
    *(uint64_t*)0x7fff001feff0 = v7317;

    // 0x18040518a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = 0x18040518f;

    // 0x180405197: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x51;
    *(uint64_t*)0x7fff001feff8 = 0x18040519c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t432;
    *(uint8_t*)0x7fff001feff6 = t433;
    *(uint8_t*)0x7fff001feff5 = t434;
    *(uint8_t*)0x7fff001feff4 = t435;
    *(uint8_t*)0x7fff001feff3 = t436;
    *(uint8_t*)0x7fff001feff2 = t437;
    *(uint8_t*)0x7fff001feff1 = t438;
    *(uint64_t*)0x7fff001feff0 = v7478;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t439;
    *(uint8_t*)0x7fff001fefee = t440;
    *(uint8_t*)0x7fff001fefed = t441;
    *(uint8_t*)0x7fff001fefec = t442;
    *(uint8_t*)0x7fff001fefeb = t443;
    *(uint8_t*)0x7fff001fefea = t444;
    *(uint8_t*)0x7fff001fefe9 = t445;
    *(uint64_t*)0x7fff001fefe8 = v7436;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t446;
    *(uint8_t*)0x7fff001fefe6 = t447;
    *(uint8_t*)0x7fff001fefe5 = t448;
    *(uint8_t*)0x7fff001fefe4 = t449;
    *(uint8_t*)0x7fff001fefe3 = t450;
    *(uint8_t*)0x7fff001fefe2 = t451;
    *(uint8_t*)0x7fff001fefe1 = t452;
    *(uint64_t*)0x7fff001fefe0 = v7470;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7464;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t453;
```
