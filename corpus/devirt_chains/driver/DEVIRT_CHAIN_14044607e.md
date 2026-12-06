# Devirtualized pseudocode — chain driver_14044607e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044607e` |
| seed | `0xbf2e7e0ce7c8f979` |
| insns_emulated | `4000` |
| expected_insns | `1129` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x752966d3967fd50a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1499 |
| raw mem_writes | 8644 |
| stmts after lifting | 10143 |
| constant-only writes before fold | 8830 |
| constant-only writes after fold  | 8830 |
| byte-stores coalesced | 517 |
| stmts killed by DCE | 7769 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x1a46dd850f8d1574
   rcx = 0x3a3bb1add989b8cb
   rdx = 0x0
   r12 = 0x92196671c82da457
   r13 = 0x7fff001ff020
   rsp = 0x7fff001fedd8
   rip = 0x752966d3967fd50c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v4304 + v4285)
    t4 = (v6585 - v6558)
    t5 = (v6614 - v6601)
    t6 = (v7746 - v4367)
    t7 = (v7748 + v7756)
    t8 = zext<?>(v9536)
    t9 = zext<?>(v9613)
   t10 = zext<?>(v9766)
   t11 = zext<?>(v9995)
   t12 = zext<?>(v10034)
   t13 = zext<?>(v10111)
   t14 = zext<?>(v10226)
   t15 = zext<?>(v10265)
   t16 = zext<?>(v11519)
   t17 = zext<?>(v11748)
   t18 = zext<?>(v11977)
   t19 = zext<?>(v12092)
   t20 = zext<?>(v12207)
   t21 = zext<?>(v12246)
   t22 = zext<?>(v14064)
   t23 = zext<?>(v14179)
   t24 = extract<63:56>(v2048)
   t25 = extract<55:48>(v2048)
   t26 = extract<47:40>(v2048)
   t27 = extract<39:32>(v2048)
   t28 = extract<31:24>(v2048)
   t29 = extract<23:16>(v2048)
   t30 = extract<15:8>(v2048)
   t31 = extract<63:56>(v2050)
   t32 = extract<55:48>(v2050)
   t33 = extract<47:40>(v2050)
   t34 = extract<39:32>(v2050)
   t35 = extract<31:24>(v2050)
   t36 = extract<23:16>(v2050)
   t37 = extract<15:8>(v2050)
   t38 = extract<63:56>(v2054)
   t39 = extract<55:48>(v2054)
   t40 = extract<47:40>(v2054)
   t41 = extract<39:32>(v2054)
   t42 = extract<31:24>(v2054)
   t43 = extract<23:16>(v2054)
   t44 = extract<15:8>(v2054)
   t45 = extract<63:56>(v2058)
   t46 = extract<55:48>(v2058)
   t47 = extract<47:40>(v2058)
   t48 = extract<39:32>(v2058)
   t49 = extract<31:24>(v2058)
   t50 = extract<23:16>(v2058)
   t51 = extract<15:8>(v2058)
   t52 = extract<63:56>(v2056)
   t53 = extract<55:48>(v2056)
   t54 = extract<47:40>(v2056)
   t55 = extract<39:32>(v2056)
   t56 = extract<31:24>(v2056)
   t57 = extract<23:16>(v2056)
   t58 = extract<15:8>(v2056)
   t59 = extract<63:56>(v2051)
   t60 = extract<55:48>(v2051)
   t61 = extract<47:40>(v2051)
   t62 = extract<39:32>(v2051)
   t63 = extract<31:24>(v2051)
   t64 = extract<23:16>(v2051)
   t65 = extract<15:8>(v2051)
   t66 = extract<63:56>(v2053)
   t67 = extract<55:48>(v2053)
   t68 = extract<47:40>(v2053)
   t69 = extract<39:32>(v2053)
   t70 = extract<31:24>(v2053)
   t71 = extract<23:16>(v2053)
   t72 = extract<15:8>(v2053)
   t73 = extract<63:56>(v2055)
   t74 = extract<55:48>(v2055)
   t75 = extract<47:40>(v2055)
   t76 = extract<39:32>(v2055)
   t77 = extract<31:24>(v2055)
   t78 = extract<23:16>(v2055)
   t79 = extract<15:8>(v2055)
   t80 = extract<63:56>(v2057)
   t81 = extract<55:48>(v2057)
   t82 = extract<47:40>(v2057)
   t83 = extract<39:32>(v2057)
   t84 = extract<31:24>(v2057)
   t85 = extract<23:16>(v2057)
   t86 = extract<15:8>(v2057)
   t87 = extract<63:56>(v2403)
   t88 = extract<55:48>(v2403)
   t89 = extract<47:40>(v2403)
   t90 = extract<39:32>(v2403)
   t91 = extract<31:24>(v2403)
   t92 = extract<23:16>(v2403)
   t93 = extract<15:8>(v2403)
   t94 = extract<63:56>(v2059)
   t95 = extract<55:48>(v2059)
   t96 = extract<47:40>(v2059)
   t97 = extract<39:32>(v2059)
   t98 = extract<31:24>(v2059)
   t99 = extract<23:16>(v2059)
  t100 = extract<15:8>(v2059)
  t101 = extract<63:56>(v2049)
  t102 = extract<55:48>(v2049)
  t103 = extract<47:40>(v2049)
  t104 = extract<39:32>(v2049)
  t105 = extract<31:24>(v2049)
  t106 = extract<23:16>(v2049)
  t107 = extract<15:8>(v2049)
  t108 = extract<63:56>(v4306)
  t109 = extract<55:48>(v4306)
  t110 = extract<47:40>(v4306)
  t111 = extract<39:32>(v4306)
  t112 = extract<31:24>(v4306)
  t113 = extract<23:16>(v4306)
  t114 = extract<15:8>(v4306)
  t115 = extract<63:56>(v4325)
  t116 = extract<55:48>(v4325)
  t117 = extract<47:40>(v4325)
  t118 = extract<39:32>(v4325)
  t119 = extract<31:24>(v4325)
  t120 = extract<23:16>(v4325)
  t121 = extract<15:8>(v4325)
  t122 = extract<63:56>(v5042)
  t123 = extract<55:48>(v5042)
  t124 = extract<47:40>(v5042)
  t125 = extract<39:32>(v5042)
  t126 = extract<31:24>(v5042)
  t127 = extract<23:16>(v5042)
  t128 = extract<15:8>(v5042)
  t129 = extract<63:56>(v5055)
  t130 = extract<55:48>(v5055)
  t131 = extract<47:40>(v5055)
  t132 = extract<39:32>(v5055)
  t133 = extract<31:24>(v5055)
  t134 = extract<23:16>(v5055)
  t135 = extract<15:8>(v5055)
  t136 = extract<63:56>(v5094)
  t137 = extract<55:48>(v5094)
  t138 = extract<47:40>(v5094)
  t139 = extract<39:32>(v5094)
  t140 = extract<31:24>(v5094)
  t141 = extract<23:16>(v5094)
  t142 = extract<15:8>(v5094)
  t143 = extract<63:56>(v6491)
  t144 = extract<55:48>(v6491)
  t145 = extract<47:40>(v6491)
  t146 = extract<39:32>(v6491)
  t147 = extract<31:24>(v6491)
  t148 = extract<23:16>(v6491)
  t149 = extract<15:8>(v6491)
  t150 = extract<63:56>(v6647)
  t151 = extract<55:48>(v6647)
  t152 = extract<47:40>(v6647)
  t153 = extract<39:32>(v6647)
  t154 = extract<31:24>(v6647)
  t155 = extract<23:16>(v6647)
  t156 = extract<15:8>(v6647)
  t157 = extract<63:56>(v8083)
  t158 = extract<55:48>(v8083)
  t159 = extract<47:40>(v8083)
  t160 = extract<39:32>(v8083)
  t161 = extract<31:24>(v8083)
  t162 = extract<23:16>(v8083)
  t163 = extract<15:8>(v8083)
  t164 = extract<63:56>(v8686)
  t165 = extract<55:48>(v8686)
  t166 = extract<47:40>(v8686)
  t167 = extract<39:32>(v8686)
  t168 = extract<31:24>(v8686)
  t169 = extract<23:16>(v8686)
  t170 = extract<15:8>(v8686)
  t171 = extract<63:56>(v8692)
  t172 = extract<55:48>(v8692)
  t173 = extract<47:40>(v8692)
  t174 = extract<39:32>(v8692)
  t175 = extract<31:24>(v8692)
  t176 = extract<23:16>(v8692)
  t177 = extract<15:8>(v8692)
  t178 = extract<63:56>(v8700)
  t179 = extract<55:48>(v8700)
  t180 = extract<47:40>(v8700)
  t181 = extract<39:32>(v8700)
  t182 = extract<31:24>(v8700)
  t183 = extract<23:16>(v8700)
  t184 = extract<15:8>(v8700)
  t185 = extract<63:56>(v8730)
  t186 = extract<55:48>(v8730)
  t187 = extract<47:40>(v8730)
  t188 = extract<39:32>(v8730)
  t189 = extract<31:24>(v8730)
  t190 = extract<23:16>(v8730)
  t191 = extract<15:8>(v8730)
  t192 = extract<63:56>(v8710)
  t193 = extract<55:48>(v8710)
  t194 = extract<47:40>(v8710)
  t195 = extract<39:32>(v8710)
  t196 = extract<31:24>(v8710)
  t197 = extract<23:16>(v8710)
  t198 = extract<15:8>(v8710)
  t199 = extract<63:56>(v8716)
  t200 = extract<55:48>(v8716)
  t201 = extract<47:40>(v8716)
  t202 = extract<39:32>(v8716)
  t203 = extract<31:24>(v8716)
  t204 = extract<23:16>(v8716)
  t205 = extract<15:8>(v8716)
  t206 = extract<63:56>(v8722)
  t207 = extract<55:48>(v8722)
  t208 = extract<47:40>(v8722)
  t209 = extract<39:32>(v8722)
  t210 = extract<31:24>(v8722)
  t211 = extract<23:16>(v8722)
  t212 = extract<15:8>(v8722)
  t213 = extract<63:56>(v9102)
  t214 = extract<55:48>(v9102)
  t215 = extract<47:40>(v9102)
  t216 = extract<39:32>(v9102)
  t217 = extract<31:24>(v9102)
  t218 = extract<23:16>(v9102)
  t219 = extract<15:8>(v9102)
  t220 = extract<63:56>(v8732)
  t221 = extract<55:48>(v8732)
  t222 = extract<47:40>(v8732)
  t223 = extract<39:32>(v8732)
  t224 = extract<31:24>(v8732)
  t225 = extract<23:16>(v8732)
  t226 = extract<15:8>(v8732)
  t227 = concat(v8823, v8824, v8825, v8826, v8827, v8828, v8829, v8830, v8804, v8805, v8806, v8807, v8808, v8809, v8810, v8811)
  t228 = concat(v8864, v8865, v8866, v8867, v8868, v8869, v8870, v8871, v8853, v8854, v8855, v8856, v8857, v8858, v8859, v8860)
  t229 = concat(v8970, v8971, v8972, v8973, v8974, v8975, v8976, v8977, v8932, v8933, v8934, v8935, v8936, v8937, v8938, v8939)
  t230 = concat(v9160, v9161, v9162, v9163, v9164, v9165, v9166, v9167, v9149, v9150, v9151, v9152, v9153, v9154, v9155, v9156)
  t231 = concat(v9182, v9183, v9184, v9185, v9186, v9187, v9188, v9189, v9171, v9172, v9173, v9174, v9175, v9176, v9177, v9178)
  t232 = concat(v9223, v9224, v9225, v9226, v9227, v9228, v9229, v9230, v9204, v9205, v9206, v9207, v9208, v9209, v9210, v9211)
  t233 = concat(v9283, v9284, v9285, v9286, v9287, v9288, v9289, v9290, v9264, v9265, v9266, v9267, v9268, v9269, v9270, v9271)
  t234 = concat(v9313, v9314, v9315, v9316, v9317, v9318, v9319, v9320, v9294, v9295, v9296, v9297, v9298, v9299, v9300, v9301)
  t235 = extract<63:56>(v10449)
  t236 = extract<55:48>(v10449)
  t237 = extract<47:40>(v10449)
  t238 = extract<39:32>(v10449)
  t239 = extract<31:24>(v10449)
  t240 = extract<23:16>(v10449)
  t241 = extract<15:8>(v10449)
  t242 = extract<63:56>(v10441)
  t243 = extract<55:48>(v10441)
  t244 = extract<47:40>(v10441)
  t245 = extract<39:32>(v10441)
  t246 = extract<31:24>(v10441)
  t247 = extract<23:16>(v10441)
  t248 = extract<15:8>(v10441)
  t249 = extract<63:56>(v10443)
  t250 = extract<55:48>(v10443)
  t251 = extract<47:40>(v10443)
  t252 = extract<39:32>(v10443)
  t253 = extract<31:24>(v10443)
  t254 = extract<23:16>(v10443)
  t255 = extract<15:8>(v10443)
  t256 = extract<63:56>(v10453)
  t257 = extract<55:48>(v10453)
  t258 = extract<47:40>(v10453)
  t259 = extract<39:32>(v10453)
  t260 = extract<31:24>(v10453)
  t261 = extract<23:16>(v10453)
  t262 = extract<15:8>(v10453)
  t263 = extract<63:56>(v10451)
  t264 = extract<55:48>(v10451)
  t265 = extract<47:40>(v10451)
  t266 = extract<39:32>(v10451)
  t267 = extract<31:24>(v10451)
  t268 = extract<23:16>(v10451)
  t269 = extract<15:8>(v10451)
  t270 = extract<63:56>(v10669)
  t271 = extract<55:48>(v10669)
  t272 = extract<47:40>(v10669)
  t273 = extract<39:32>(v10669)
  t274 = extract<31:24>(v10669)
  t275 = extract<23:16>(v10669)
  t276 = extract<15:8>(v10669)
  t277 = extract<63:56>(v10683)
  t278 = extract<55:48>(v10683)
  t279 = extract<47:40>(v10683)
  t280 = extract<39:32>(v10683)
  t281 = extract<31:24>(v10683)
  t282 = extract<23:16>(v10683)
  t283 = extract<15:8>(v10683)
  t284 = extract<63:56>(v10713)
  t285 = extract<55:48>(v10713)
  t286 = extract<47:40>(v10713)
  t287 = extract<39:32>(v10713)
  t288 = extract<31:24>(v10713)
  t289 = extract<23:16>(v10713)
  t290 = extract<15:8>(v10713)
  t291 = extract<63:56>(v10693)
  t292 = extract<55:48>(v10693)
  t293 = extract<47:40>(v10693)
  t294 = extract<39:32>(v10693)
  t295 = extract<31:24>(v10693)
  t296 = extract<23:16>(v10693)
  t297 = extract<15:8>(v10693)
  t298 = extract<63:56>(v10705)
  t299 = extract<55:48>(v10705)
  t300 = extract<47:40>(v10705)
  t301 = extract<39:32>(v10705)
  t302 = extract<31:24>(v10705)
  t303 = extract<23:16>(v10705)
  t304 = extract<15:8>(v10705)
  t305 = extract<63:56>(v11085)
  t306 = extract<55:48>(v11085)
  t307 = extract<47:40>(v11085)
  t308 = extract<39:32>(v11085)
  t309 = extract<31:24>(v11085)
  t310 = extract<23:16>(v11085)
  t311 = extract<15:8>(v11085)
  t312 = extract<63:56>(v10715)
  t313 = extract<55:48>(v10715)
  t314 = extract<47:40>(v10715)
  t315 = extract<39:32>(v10715)
  t316 = extract<31:24>(v10715)
  t317 = extract<23:16>(v10715)
  t318 = extract<15:8>(v10715)
  t319 = concat(v10806, v10807, v10808, v10809, v10810, v10811, v10812, v10813, v10787, v10788, v10789, v10790, v10791, v10792, v10793, v10794)
  t320 = concat(v10953, v10954, v10955, v10956, v10957, v10958, v10959, v10960, v10915, v10916, v10917, v10918, v10919, v10920, v10921, v10922)
  t321 = concat(v11143, v11144, v11145, v11146, v11147, v11148, v11149, v11150, v11132, v11133, v11134, v11135, v11136, v11137, v11138, v11139)
  t322 = concat(v11206, v11207, v11208, v11209, v11210, v11211, v11212, v11213, v11187, v11188, v11189, v11190, v11191, v11192, v11193, v11194)
  t323 = concat(v11266, v11267, v11268, v11269, v11270, v11271, v11272, v11273, v11247, v11248, v11249, v11250, v11251, v11252, v11253, v11254)
  t324 = concat(v11296, v11297, v11298, v11299, v11300, v11301, v11302, v11303, v11277, v11278, v11279, v11280, v11281, v11282, v11283, v11284)
  t325 = extract<63:56>(v12418)
  t326 = extract<55:48>(v12418)
  t327 = extract<47:40>(v12418)
  t328 = extract<39:32>(v12418)
  t329 = extract<31:24>(v12418)
  t330 = extract<23:16>(v12418)
  t331 = extract<15:8>(v12418)
  t332 = extract<63:56>(v12424)
  t333 = extract<55:48>(v12424)
  t334 = extract<47:40>(v12424)
  t335 = extract<39:32>(v12424)
  t336 = extract<31:24>(v12424)
  t337 = extract<23:16>(v12424)
  t338 = extract<15:8>(v12424)
  t339 = extract<63:56>(v12688)
  t340 = extract<55:48>(v12688)
  t341 = extract<47:40>(v12688)
  t342 = extract<39:32>(v12688)
  t343 = extract<31:24>(v12688)
  t344 = extract<23:16>(v12688)
  t345 = extract<15:8>(v12688)
  t346 = extract<63:56>(v12680)
  t347 = extract<55:48>(v12680)
  t348 = extract<47:40>(v12680)
  t349 = extract<39:32>(v12680)
  t350 = extract<31:24>(v12680)
  t351 = extract<23:16>(v12680)
  t352 = extract<15:8>(v12680)
  t353 = extract<63:56>(v13060)
  t354 = extract<55:48>(v13060)
  t355 = extract<47:40>(v13060)
  t356 = extract<39:32>(v13060)
  t357 = extract<31:24>(v13060)
  t358 = extract<23:16>(v13060)
  t359 = extract<15:8>(v13060)
  t360 = concat(v13181, v13182, v13183, v13184, v13185, v13186, v13187, v13188, v13162, v13163, v13164, v13165, v13166, v13167, v13168, v13169)
  t361 = concat(v13241, v13242, v13243, v13244, v13245, v13246, v13247, v13248, v13222, v13223, v13224, v13225, v13226, v13227, v13228, v13229)
  t362 = extract<63:56>(v14421)
  t363 = extract<55:48>(v14421)
  t364 = extract<47:40>(v14421)
  t365 = extract<39:32>(v14421)
  t366 = extract<31:24>(v14421)
  t367 = extract<23:16>(v14421)
  t368 = extract<15:8>(v14421)
  t369 = extract<63:56>(v14423)
  t370 = extract<55:48>(v14423)
  t371 = extract<47:40>(v14423)
  t372 = extract<39:32>(v14423)
  t373 = extract<31:24>(v14423)
  t374 = extract<23:16>(v14423)
  t375 = extract<15:8>(v14423)
  t376 = extract<63:56>(v14709)
  t377 = extract<55:48>(v14709)
  t378 = extract<47:40>(v14709)
  t379 = extract<39:32>(v14709)
  t380 = extract<31:24>(v14709)
  t381 = extract<23:16>(v14709)
  t382 = extract<15:8>(v14709)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140012988: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c0f744: mov rbp, rsp
    rbp = v2770;

    // 0x140c0f74e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140c0f786: mov rax, rdx
    rax = v2834;

    // 0x140c0f790: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140c0f7c0: add r8, rdx
    r8 = v2894;

    // 0x140c0f81c: mov r14, rdx
    r14 = v3011;

    // 0x140c0f829: mov rdx, rax
    rdx = v3009;

    // 0x140c0f833: mov rcx, rdx
    rcx = v3026;

    // 0x140c0f83a: mov r11, rdx
    r11 = v3026;

    // 0x140c0f841: shr r11, cl
    r11 = v3041;

    // 0x140c0f851: mov r8, rax
    r8 = v3009;

    // 0x140c0f85b: mov rcx, r8
    rcx = v3073;

    // 0x140c0f862: mov rdx, r8
    rdx = v3073;

    // 0x140c0f881: mov r8, rax
    r8 = v3009;

    // 0x140c0f884: mov r9, rax
    r9 = v3009;

    // 0x140c0f895: mov rcx, r8
    rcx = v3141;

    // 0x140c0f89c: mov rsi, r8
    rsi = v3141;

    // 0x140c0f8ba: mov rcx, r9
    rcx = v3186;

    // 0x140c0f8c1: mov r10, r9
    r10 = v3186;

    // 0x140c0f91e: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140c0f930: mov rsi, r11
    rsi = v3323;

    // 0x140c0f933: xor rsi, rdx
    rsi = v3325;

    // 0x140c0f93a: mov rcx, rsi
    rcx = v3336;

    // 0x140c0f941: mov r8, rsi
    r8 = v3336;

    // 0x140c0f95c: mov rsi, r11
    rsi = v3323;

    // 0x140c0f95f: xor rsi, rdx
    rsi = v3376;

    // 0x140c0f966: mov rcx, rsi
    rcx = v3387;

    // 0x140c0f96d: mov rdi, rsi
    rdi = v3387;

    // 0x140c0f9b3: mov rsi, r11
    rsi = v3323;

    // 0x140c0f9b6: xor rsi, rdx
    rsi = v3482;

    // 0x140c0f9bd: mov rcx, rsi
    rcx = v3493;

    // 0x140c0f9c4: mov rdi, rsi
    rdi = v3493;

    // 0x140c0f9f9: mov rsi, r11
    rsi = v3323;

    // 0x140c0f9fc: xor rsi, rdx
    rsi = v3567;

    // 0x140c0fa03: mov rcx, rsi
    rcx = v3578;

    // 0x140c0fa0a: mov rdi, rsi
    rdi = v3578;

    // 0x140c0fa48: mov r9, r11
    r9 = v3323;

    // 0x140c0fa4b: xor r9, rdi
    r9 = v3667;

    // 0x140c0fa52: mov rcx, r9
    rcx = v3678;

    // 0x140c0fa59: mov rsi, r9
    rsi = v3678;

    // 0x140c0fa74: mov r12, r11
    r12 = v3323;

    // 0x140c0fa77: xor r12, r14
    r12 = v3707;

    // 0x140c0fa7e: mov rcx, r12
    rcx = v3729;

    // 0x140c0fa85: mov r8, r12
    r8 = v3729;

    // 0x140c0faa2: mov r12, rcx
    r12 = v3782;

    // 0x140c0faac: mov rax, qword ptr [rbp - 0xa8]
    rax = v2979;

    // 0x140c0fac6: sete bl
    rbx = t1;

    // 0x140c0fad6: mov rsi, r11
    rsi = v3323;

    // 0x140c0fad9: xor rsi, rdx
    rsi = v3836;

    // 0x140c0fae0: mov rcx, rsi
    rcx = v3847;

    // 0x140c0fae7: mov rdi, rsi
    rdi = v3847;

    // 0x140c0fb24: mov rsi, r11
    rsi = v3323;

    // 0x140c0fb27: xor rsi, rdx
    rsi = v3933;

    // 0x140c0fb2e: mov rcx, rsi
    rcx = v3944;

    // 0x140c0fb35: mov rdi, rsi
    rdi = v3944;

    // 0x140c0fb46: and bl, r9b
    rbx = t1;

    // 0x140c0fb49: and bl, al
    rbx = t1;

    // 0x140c0fb4b: mov r9, rax
    r9 = v3804;

    // 0x140c0fb86: or rcx, rsi
    rcx = v4064;

    // 0x140c0fb89: mov rax, rcx
    rax = v4077;

    // 0x140c0fb93: mov bl, byte ptr [rbp - 0x20]
    rbx = t2;

    // 0x140c0fbab: mov rsi, rax
    rsi = v4084;

    // 0x140c0fbae: or rsi, rdx
    rsi = v4129;

    // 0x140c0fbbb: or rax, r12
    rax = v4162;

    // 0x140c0fbbe: or rax, rsi
    rax = v4164;

    // 0x140c0fbcf: imul rcx, rax
    rcx = v4189;

    // 0x140c0fbe0: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x140c0fbe7: mov rdi, qword ptr [r10 + 0xa8]
    rdi = v2315;

    // 0x140c0fc05: mov rcx, rbx
    rcx = v4211;

    // 0x140c0fc18: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2834;

    // 0x140c0fc26: add rsi, rdx
    rsi = v4254;

    // 0x140c0fc2d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2943;

    // 0x140c0fc31: mov rdx, r8
    rdx = v4281;

    // 0x140c0fc3e: mov rsi, qword ptr [r10 + 0xf8]
    rsi = v2053;

    // 0x140c0fc45: add rsi, rdx
    rsi = t3;

    // 0x140c0fc4f: imul rax, qword ptr [r10 + 0x120]
    rax = v2057;

    // 0x140c0fc69: mov r10, rcx
    r10 = v4248;

    // 0x140c0fc6c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2923;

    // 0x140c0fc76: mov r8, rdi
    r8 = v4207;

    // 0x140c0fcc1: mov rdx, rbx
    rdx = v4211;

    // 0x140c0fcd4: mov rdi, r9
    rdi = v3998;

    // 0x140c0fcdd: imul rsi, rcx
    rsi = v4466;

    // 0x140c0fcff: mov rax, rbx
    rax = v4211;

    // 0x140c0fd16: add rsi, rcx
    rsi = v4529;

    // 0x140c0fd36: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3013;

    // 0x140c0fd4e: mov r13, r15
    r13 = v2792;

    // 0x140c0fd58: sub rax, rcx
    rax = v4623;

    // 0x140c0fd6b: add rsi, rcx
    rsi = v4649;

    // 0x140c0fd72: add rsi, rdx
    rsi = v4657;

    // 0x140c0fd81: mov rsi, r11
    rsi = v3323;

    // 0x140c0fd87: mov rax, r11
    rax = v3323;

    // 0x140c0fd98: mov rdi, rdx
    rdi = v4715;

    // 0x140c0fda6: add rdi, r12
    rdi = v4728;

    // 0x140c0fdb0: mov rcx, r14
    rcx = v4740;

    // 0x140c0fdb7: add rcx, rdi
    rcx = v4732;

    // 0x140c0fdd4: mov r8, rcx
    r8 = v4753;

    // 0x140c0fdda: add r8, r8
    r8 = v4781;

    // 0x140c0fddd: add rcx, r10
    rcx = v4777;

    // 0x140c0fde0: mov r15, rcx
    r15 = v4796;

    // 0x140c0fde3: sub rcx, r8
    rcx = v4796;

    // 0x140c0fe13: mov r13, r11
    r13 = v3323;

    // 0x140c0fe3b: mov rsi, rbx
    rsi = v4770;

    // 0x140c0fe76: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x140c0fe7d: mov rdi, qword ptr [rax]
    rdi = v2710;

    // 0x140c0fe87: mov rdi, qword ptr [rax + 8]
    rdi = v2048;

    // 0x140c0fe8f: mov rdi, qword ptr [rax + 0x100]
    rdi = v2055;

    // 0x140c0feb6: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x140c0fece: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2902;

    // 0x140c0feed: mov rax, qword ptr [rbp - 0xf0]
    rax = v2849;

    // 0x140c0fef7: mov rcx, rsi
    rcx = v5136;

    // 0x140c0ff14: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x140c0ff22: sub rcx, rdx
    rcx = v5195;

    // 0x140c0ff32: add rdx, rax
    rdx = v5156;

    // 0x140c0ff42: mov r8, rax
    r8 = v5235;

    // 0x140c0ff4f: mov rdx, r11
    rdx = v3323;

    // 0x140c0ff52: xor rdx, rax
    rdx = v5245;

    // 0x140c0ff59: mov rcx, rdx
    rcx = v5256;

    // 0x140c0ff60: mov r9, rdx
    r9 = v5256;

    // 0x140c0ff72: add r8, rsi
    r8 = v5243;

    // 0x140c0ff8d: mov rsi, r11
    rsi = v3323;

    // 0x140c0ff90: xor rsi, rdx
    rsi = v5319;

    // 0x140c0ff97: mov rcx, rsi
    rcx = v5330;

    // 0x140c0ff9e: mov r10, rsi
    r10 = v5330;

    // 0x140c0ffb2: mov rdi, r11
    rdi = v3323;

    // 0x140c0ffb5: xor rdi, rax
    rdi = v5359;

    // 0x140c0ffbc: mov rcx, rdi
    rcx = v5370;

    // 0x140c0ffc3: mov r8, rdi
    r8 = v5370;

    // 0x140c0fff5: mov rsi, r11
    rsi = v3323;

    // 0x140c0fff8: xor rsi, rax
    rsi = v5437;

    // 0x140c0ffff: mov rcx, rsi
    rcx = v5448;

    // 0x140c10006: mov rdi, rsi
    rdi = v5448;

    // 0x140c10027: mov rcx, r10
    rcx = v5406;

    // 0x140c10046: mov rax, qword ptr [rbp - 0xb0]
    rax = v4390;

    // 0x140c1004d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4348;

    // 0x140c10063: mov rdx, r11
    rdx = v3323;

    // 0x140c10066: xor rdx, rax
    rdx = v5573;

    // 0x140c1006d: mov rcx, rdx
    rcx = v5584;

    // 0x140c10074: mov rsi, rdx
    rsi = v5584;

    // 0x140c10088: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4262;

    // 0x140c100bb: mov r12, qword ptr [rbp - 0x98]
    r12 = v3009;

    // 0x140c100c2: mov rdx, r12
    rdx = v5665;

    // 0x140c100cc: mov rcx, rdx
    rcx = v5676;

    // 0x140c100d3: mov rsi, rdx
    rsi = v5676;

    // 0x140c100f6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2834;

    // 0x140c1010c: sub rcx, r10
    rcx = v5767;

    // 0x140c1011a: add rcx, r10
    rcx = v5752;

    // 0x140c1011d: mov rax, rsi
    rax = v5734;

    // 0x140c10120: sub rax, rcx
    rax = v5802;

    // 0x140c10146: add rsi, rcx
    rsi = v5794;

    // 0x140c1015a: mov rdx, r11
    rdx = v3323;

    // 0x140c1015d: xor rdx, rax
    rdx = v5870;

    // 0x140c10164: mov rcx, rdx
    rcx = v5892;

    // 0x140c1016b: mov rdi, rdx
    rdi = v5892;

    // 0x140c1018e: sub rdx, rsi
    rdx = v5950;

    // 0x140c10191: mov rax, qword ptr [rbp - 0x20]
    rax = v4129;

    // 0x140c10199: sub rdi, rsi
    rdi = v5932;

    // 0x140c1019c: sub rdi, rdx
    rdi = v5966;

    // 0x140c101a9: xor r11, rax
    r11 = v5982;

    // 0x140c101b0: mov rcx, r11
    rcx = v5991;

    // 0x140c101b7: mov r9, r11
    r9 = v5991;

    // 0x140c101dd: mov r13, qword ptr [rbp - 0x50]
    r13 = v3782;

    // 0x140c101e9: add rax, rsi
    rax = v5862;

    // 0x140c101ec: mov rdi, r9
    rdi = v6041;

    // 0x140c101ef: sub rdi, rsi
    rdi = v6075;

    // 0x140c101f2: sub rdi, rdx
    rdi = v6077;

    // 0x140c101f5: sub rdi, rcx
    rdi = v6085;

    // 0x140c10202: sub rcx, rax
    rcx = v6101;

    // 0x140c1020d: sub rdi, rcx
    rdi = v6093;

    // 0x140c1021d: add rax, qword ptr [rbp - 0xd8]
    rax = v5029;

    // 0x140c10224: add rax, rcx
    rax = v6133;

    // 0x140c10239: add rcx, rdx
    rcx = v6151;

    // 0x140c10268: mov r8, r12
    r8 = v5665;

    // 0x140c1026f: mov rsi, r12
    rsi = v5665;

    // 0x140c102af: mov r11, r12
    r11 = v5665;

    // 0x140c102b6: mov r14, r12
    r14 = v5665;

    // 0x140c10306: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4508;

    // 0x140c1030a: mov r9, qword ptr [rbp - 0x28]
    r9 = v5055;

    // 0x140c10338: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5840;

    // 0x140c1033c: or rdx, qword ptr [rbp - 0x40]
    rdx = v5777;

    // 0x140c10344: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5042;

    // 0x140c10348: sub rdi, r8
    rdi = t4;

    // 0x140c1034b: mov rax, rdi
    rax = v6587;

    // 0x140c10352: lea rcx, [rax + r8]
    rcx = v6558;

    // 0x140c1035d: mov rdx, r9
    rdx = v6491;

    // 0x140c10360: sub rdx, rcx
    rdx = t5;

    // 0x140c1036c: add rax, rdx
    rax = v6624;

    // 0x140c1036f: sub rdi, rax
    rdi = v6587;

    // 0x140c1037a: lea r9, [rcx + rdx]
    r9 = v6601;

    // 0x140c1037e: add r9, rdi
    r9 = v6670;

    // 0x140c10386: mov rcx, r12
    rcx = v5665;

    // 0x140c103ab: mov r13, r12
    r13 = v5665;

    // 0x140c103ba: mov rdx, r12
    rdx = v5665;

    // 0x140c104c5: add r10, r15
    r10 = v7175;

    // 0x140c104c8: sub r10, qword ptr [rbp - 0x28]
    r10 = v7190;

    // 0x140c104cc: sub r10, rdi
    r10 = v7198;

    // 0x140c104cf: mov rax, qword ptr [rbp - 0x18]
    rax = v6647;

    // 0x140c104d3: sub rax, rdi
    rax = v7214;

    // 0x140c104de: add r9, r10
    r9 = v6672;

    // 0x140c104e1: sub rax, r10
    rax = v7216;

    // 0x140c104e9: add rax, r9
    rax = v7228;

    // 0x140c104f0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6567;

    // 0x140c104f4: mov rbx, rsi
    rbx = v7267;

    // 0x140c104f7: mov r9, qword ptr [rbp - 0x50]
    r9 = v3782;

    // 0x140c104fb: or rbx, r9
    rbx = v7271;

    // 0x140c104fe: or rbx, qword ptr [rbp - 0x150]
    rbx = v4144;

    // 0x140c10505: mov rax, qword ptr [rbp - 0x98]
    rax = v3009;

    // 0x140c10513: add rax, r8
    rax = v6558;

    // 0x140c10524: imul rax, qword ptr [rbp - 0x80]
    rax = v7320;

    // 0x140c10536: imul rcx, qword ptr [rbp - 0x138]
    rcx = v4375;

    // 0x140c1054c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x140c1055d: mov rax, qword ptr [rbp - 0x110]
    rax = v3323;

    // 0x140c1057d: sub r8, r10
    r8 = v7378;

    // 0x140c10580: mov rsi, r8
    rsi = v7386;

    // 0x140c10586: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5136;

    // 0x140c10590: add rdx, rsi
    rdx = v7396;

    // 0x140c10596: mov rax, rdi
    rax = v7406;

    // 0x140c1059e: sub rdx, rax
    rdx = v7414;

    // 0x140c105a5: sub r8, rax
    r8 = v7422;

    // 0x140c105a8: sub r8, rdx
    r8 = v7448;

    // 0x140c105b3: add r10, rcx
    r10 = v7355;

    // 0x140c105b6: add r10, rax
    r10 = v7468;

    // 0x140c105b9: add r10, rdx
    r10 = v7476;

    // 0x140c105c9: add r15, r8
    r15 = v7494;

    // 0x140c105d9: add rbx, qword ptr [rbp - 0xb0]
    rbx = v4390;

    // 0x140c105e5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5081;

    // 0x140c105f4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5068;

    // 0x140c10607: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3013;

    // 0x140c10628: mov r9, qword ptr [rbp - 0x88]
    r9 = v2834;

    // 0x140c10632: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2979;

    // 0x140c10661: mov r9, r14
    r9 = v7353;

    // 0x140c1066c: mov rax, rcx
    rax = v7674;

    // 0x140c10672: mov r14, rax
    r14 = v7683;

    // 0x140c10679: add rdi, rdx
    rdi = v7684;

    // 0x140c1067c: add r14, r11
    r14 = v7524;

    // 0x140c1067f: adc rdi, r10
    rdi = v7536;

    // 0x140c10693: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4669;

    // 0x140c1069a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5289;

    // 0x140c106a5: mov r11, qword ptr [rbp - 0x140]
    r11 = v5094;

    // 0x140c106ac: sub r11, qword ptr [rbp - 0x170]
    r11 = t6;

    // 0x140c106bd: add r11, rax
    r11 = t7;

    // 0x140c106c0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6567;

    // 0x140c106d5: mov rax, qword ptr [rbp - 0xe8]
    rax = v2923;

    // 0x140c106dc: add rax, rdx
    rax = v7781;

    // 0x140c106f4: sub r11, rdx
    r11 = v7758;

    // 0x140c106f7: sub r11, rdi
    r11 = v7813;

    // 0x140c10715: mov r8, r11
    r8 = v7821;

    // 0x140c1071d: mov rax, r9
    rax = v7658;

    // 0x140c10728: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3009;

    // 0x140c1072f: mov r10, rcx
    r10 = v7897;

    // 0x140c10740: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6771;

    // 0x140c10751: mov r9, rsi
    r9 = v7934;

    // 0x140c1077b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x140c10782: mov r13, qword ptr [rbp - 0x118]
    r13 = v6163;

    // 0x140c1078c: mov rax, qword ptr [rbp - 0x18]
    rax = v7248;

    // 0x140c10794: mov rax, qword ptr [rbp - 0x28]
    rax = v7301;

    // 0x140c1079c: mov rax, qword ptr [rbp - 0x80]
    rax = v7336;

    // 0x140c107b5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4325;

    // 0x140c107ca: mov rax, qword ptr [rbp - 0x90]
    rax = v7710;

    // 0x140c107d8: mov rbx, rcx
    rbx = v8007;

    // 0x140c107fe: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7878;

    // 0x140c10805: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4285;

    // 0x140c1080c: sub rcx, rdi
    rcx = v8178;

    // 0x140c1080f: sub rcx, rdx
    rcx = v8180;

    // 0x140c10815: add rdx, qword ptr [rbp - 0xb0]
    rdx = v4390;

    // 0x140c1081c: add rdx, rdi
    rdx = v8204;

    // 0x140c1081f: sub rcx, r8
    rcx = v8196;

    // 0x140c10822: sub r11, r8
    r11 = v7821;

    // 0x140c10825: add rdx, r8
    rdx = v8212;

    // 0x140c10828: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4064;

    // 0x140c10833: sub r11, rcx
    r11 = v8228;

    // 0x140c10836: add rdx, rcx
    rdx = v8236;

    // 0x140c10839: mov r10, qword ptr [rbp - 0x30]
    r10 = v4046;

    // 0x140c10841: add rdx, r11
    rdx = v8258;

    // 0x140c10855: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5506;

    // 0x140c10864: add rax, rcx
    rax = v8293;

    // 0x140c10867: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5734;

    // 0x140c10880: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5932;

    // 0x140c10887: sub rdx, rcx
    rdx = v8341;

    // 0x140c1088a: mov rsi, rdx
    rsi = v8349;

    // 0x140c1089a: mov r11, qword ptr [rbp - 0x50]
    r11 = v3782;

    // 0x140c108a2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6041;

    // 0x140c108a9: sub rsi, rcx
    rsi = v8377;

    // 0x140c108ac: sub rsi, rdx
    rsi = v8385;

    // 0x140c108af: mov r8, rsi
    r8 = v8393;

    // 0x140c108c6: add rax, rcx
    rax = v8413;

    // 0x140c108c9: add rax, rdx
    rax = v8421;

    // 0x140c108dd: add rcx, rsi
    rcx = v8439;

    // 0x140c108f1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5705;

    // 0x140c10911: add rcx, rdx
    rcx = v8484;

    // 0x140c10919: sub rdx, rcx
    rdx = v8480;

    // 0x140c10926: add rsi, rdx
    rsi = v8506;

    // 0x140c1092e: sub rdx, rsi
    rdx = v8498;

    // 0x140c1093b: add rdi, rdx
    rdi = v8528;

    // 0x140c10942: sub rdx, rdi
    rdx = v8520;

    // 0x140c1094f: add r8, rdx
    r8 = v8550;

    // 0x140c10956: sub rdx, r8
    rdx = v8542;

    // 0x140c10963: add r9, rdx
    r9 = v8572;

    // 0x140c1096a: add rax, qword ptr [rbp - 0xf0]
    rax = v2849;

    // 0x140c10971: add rax, rcx
    rax = v8586;

    // 0x140c10974: add rax, rsi
    rax = v8594;

    // 0x140c10977: add rax, rdi
    rax = v8602;

    // 0x140c1097a: add rax, r8
    rax = v8610;

    // 0x140c1097d: add rax, r9
    rax = v8618;

    // 0x140c10990: mov r12, rbx
    r12 = v8120;

    // 0x140c1099a: pop rbp
    rbp = v2057;

    // 0x1403e42fd: mov rsp, r12
    rsp = v8652;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8022;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8035;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7502;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7516;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8083;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8272;

    // 0x14038d2f8: pop rax
    rax = v8712;

    // 0x14038d313: pop rax
    rax = v8980;

    // 0x14038d3d5: pop rbx
    rbx = v8730;

    // 0x14038d3d6: pop rax
    rax = v9027;

    // 0x1414e58c8: mov rax, qword ptr [r12 + 0xb8]
    rax = v9089;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9405;

    // 0x14038efcd: mov rsp, r12
    rsp = v9372;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t8;
    zmm0 = t9;
    zmm0 = t10;
    zmm0 = t11;
    zmm0 = t12;
    zmm0 = t13;
    zmm0 = t14;
    zmm0 = t15;

    // 0x14038f004: mov r12, rsp
    r12 = v9445;

    // 0x14274adbd: mov rsi, qword ptr [r12 + 0x48]
    rsi = v8692;

    // 0x14274adc2: mov rdi, qword ptr [r12 + 0x80]
    rdi = v8700;

    // 0x14274adda: mov r9, qword ptr [r12 + 0xf8]
    r9 = v8716;

    // 0x14274ade2: mov r10, qword ptr [r12 + 0x148]
    r10 = v9102;

    // 0x14274adea: mov r11, qword ptr [r12 + 0x150]
    r11 = v8732;

    // 0x14049046e: mov rsp, r12
    rsp = v10418;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10571;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8686;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10455;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v8700;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8710;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10523;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10437;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8722;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9102;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v8732;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10622;

    // 0x14038d2f8: pop rax
    rax = v10695;

    // 0x14038d313: pop rax
    rax = v10963;

    // 0x14038d3d5: pop rbx
    rbx = v10713;

    // 0x14038d3d6: pop rax
    rax = v11010;

    // 0x141f44a01: mov rax, qword ptr [r12 + 0xb8]
    rax = v11072;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11388;

    // 0x14038efcd: mov rsp, r12
    rsp = v11355;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t16;
    zmm0 = t17;
    zmm0 = t18;
    zmm0 = t19;
    zmm0 = t20;
    zmm0 = t21;

    // 0x14038f004: mov r12, rsp
    r12 = v11428;

    // 0x140063504: mov rcx, qword ptr [r12 + 0x80]
    rcx = v10683;

    // 0x14006351c: mov rsi, qword ptr [r12 + 0x150]
    rsi = v10715;

    // 0x140394d5d: mov rsp, r12
    rsp = v12399;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v12534;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12488;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12490;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12574;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10705;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11085;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v12464;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v12488;

    // 0x14038d2f8: pop rax
    rax = v12670;

    // 0x14038d313: pop rax
    rax = v12938;

    // 0x14038d3d5: pop rbx
    rbx = v12688;

    // 0x14038d3d6: pop rax
    rax = v12985;

    // 0x1400df799: mov rax, qword ptr [r12 + 0xb8]
    rax = v13047;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13363;

    // 0x14038efcd: mov rsp, r12
    rsp = v13330;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t22;
    zmm0 = t23;

    // 0x14038f004: mov r12, rsp
    r12 = v13403;

    // 0x1417c31cd: mov r14, qword ptr [r12 + 0x118]
    r14 = v12680;

    // 0x1417c31d5: mov r15, qword ptr [r12 + 0x148]
    r15 = v13060;

    // 0x1417c3275: pop rbp
    rbp = v12680;

    // 0x14044baf9: mov rsp, r12
    rsp = v14370;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v14571;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x92196671c82da457;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = 0x7fff001ff020;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v14403;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v14532;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x7fff001ff020;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = 0x92196671c82da457;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v14401;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v13060;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x94d5cbcc1f13b6080126ed2a589120a7;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14715;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14659;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14659;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14789;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14789;

    // 0x1401b08b4: xor rbx, rdi
    rbx = 0xf273988349dfed32;

    // 0x1401b08d2: xor rcx, rax
    rcx = 0x3a3bb1add989b8cb;

    // 0x1401b08ed: xor r8, rax
    r8 = 0xa8f84bb4b6ce203b;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x1a46dd850f8d1574;

    // 0x1401b0905: sub r9, rax
    r9 = 0x752966d3967fc5be;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedd8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t24;
    *(uint8_t*)0x7fff001fee4e = t25;
    *(uint8_t*)0x7fff001fee4d = t26;
    *(uint8_t*)0x7fff001fee4c = t27;
    *(uint8_t*)0x7fff001fee4b = t28;
    *(uint8_t*)0x7fff001fee4a = t29;
    *(uint8_t*)0x7fff001fee49 = t30;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t31;
    *(uint8_t*)0x7fff001fee76 = t32;
    *(uint8_t*)0x7fff001fee75 = t33;
    *(uint8_t*)0x7fff001fee74 = t34;
    *(uint8_t*)0x7fff001fee73 = t35;
    *(uint8_t*)0x7fff001fee72 = t36;
    *(uint8_t*)0x7fff001fee71 = t37;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t38;
    *(uint8_t*)0x7fff001fee96 = t39;
    *(uint8_t*)0x7fff001fee95 = t40;
    *(uint8_t*)0x7fff001fee94 = t41;
    *(uint8_t*)0x7fff001fee93 = t42;
    *(uint8_t*)0x7fff001fee92 = t43;
    *(uint8_t*)0x7fff001fee91 = t44;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t45;
    *(uint8_t*)0x7fff001feece = t46;
    *(uint8_t*)0x7fff001feecd = t47;
    *(uint8_t*)0x7fff001feecc = t48;
    *(uint8_t*)0x7fff001feecb = t49;
    *(uint8_t*)0x7fff001feeca = t50;
    *(uint8_t*)0x7fff001feec9 = t51;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t52;
    *(uint8_t*)0x7fff001fee26 = t53;
    *(uint8_t*)0x7fff001fee25 = t54;
    *(uint8_t*)0x7fff001fee24 = t55;
    *(uint8_t*)0x7fff001fee23 = t56;
    *(uint8_t*)0x7fff001fee22 = t57;
    *(uint8_t*)0x7fff001fee21 = t58;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t59;
    *(uint8_t*)0x7fff001fef2e = t60;
    *(uint8_t*)0x7fff001fef2d = t61;
    *(uint8_t*)0x7fff001fef2c = t62;
    *(uint8_t*)0x7fff001fef2b = t63;
    *(uint8_t*)0x7fff001fef2a = t64;
    *(uint8_t*)0x7fff001fef29 = t65;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t66;
    *(uint8_t*)0x7fff001fef3e = t67;
    *(uint8_t*)0x7fff001fef3d = t68;
    *(uint8_t*)0x7fff001fef3c = t69;
    *(uint8_t*)0x7fff001fef3b = t70;
    *(uint8_t*)0x7fff001fef3a = t71;
    *(uint8_t*)0x7fff001fef39 = t72;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t73;
    *(uint8_t*)0x7fff001fef46 = t74;
    *(uint8_t*)0x7fff001fef45 = t75;
    *(uint8_t*)0x7fff001fef44 = t76;
    *(uint8_t*)0x7fff001fef43 = t77;
    *(uint8_t*)0x7fff001fef42 = t78;
    *(uint8_t*)0x7fff001fef41 = t79;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t80;
    *(uint8_t*)0x7fff001fef66 = t81;
    *(uint8_t*)0x7fff001fef65 = t82;
    *(uint8_t*)0x7fff001fef64 = t83;
    *(uint8_t*)0x7fff001fef63 = t84;
    *(uint8_t*)0x7fff001fef62 = t85;
    *(uint8_t*)0x7fff001fef61 = t86;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t87;
    *(uint8_t*)0x7fff001fef96 = t88;
    *(uint8_t*)0x7fff001fef95 = t89;
    *(uint8_t*)0x7fff001fef94 = t90;
    *(uint8_t*)0x7fff001fef93 = t91;
    *(uint8_t*)0x7fff001fef92 = t92;
    *(uint8_t*)0x7fff001fef91 = t93;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t94;
    *(uint8_t*)0x7fff001fef9e = t95;
    *(uint8_t*)0x7fff001fef9d = t96;
    *(uint8_t*)0x7fff001fef9c = t97;
    *(uint8_t*)0x7fff001fef9b = t98;
    *(uint8_t*)0x7fff001fef9a = t99;
    *(uint8_t*)0x7fff001fef99 = t100;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t101;
    *(uint8_t*)0x7fff001fefb6 = t102;
    *(uint8_t*)0x7fff001fefb5 = t103;
    *(uint8_t*)0x7fff001fefb4 = t104;
    *(uint8_t*)0x7fff001fefb3 = t105;
    *(uint8_t*)0x7fff001fefb2 = t106;
    *(uint8_t*)0x7fff001fefb1 = t107;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140446095: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140012999: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400129aa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c0f743: push rbp
    *(uint8_t*)0x7fff001fee37 = t80;
    *(uint8_t*)0x7fff001fee36 = t81;
    *(uint8_t*)0x7fff001fee35 = t82;
    *(uint8_t*)0x7fff001fee34 = t83;
    *(uint8_t*)0x7fff001fee33 = t84;
    *(uint8_t*)0x7fff001fee32 = t85;
    *(uint8_t*)0x7fff001fee31 = t86;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c0f76d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfee5d246f2d4f459;

    // 0x140c0f780: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfee5d246f2d4f45a;

    // 0x140c0f789: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2834;

    // 0x140c0f798: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v2849;

    // 0x140c0f7c3: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2902;

    // 0x140c0f7d4: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2923;

    // 0x140c0f7e8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x140c0f7f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x472a5473bb688a86;

    // 0x140c0f7fe: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2979;

    // 0x140c0f811: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdb8ea5a9eb56e8a0;

    // 0x140c0f887: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3009;

    // 0x140c0f8d6: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3102;

    // 0x140c0f8f0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3264;

    // 0x140c0f916: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3301;

    // 0x140c0f981: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v3013;

    // 0x140c0f99a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2009b84f90cd8ea;

    // 0x140c0f9a3: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140c0f9d8: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3372;

    // 0x140c0f9e6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x285b7e50ae8d1f22;

    // 0x140c0fa32: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfbd3e3d74a19c1a2;

    // 0x140c0fa38: mov dword ptr [rbp - 0xcc], eax
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x140c0fa6d: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140c0faa5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3782;

    // 0x140c0fac3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9e5741f061dab9de;

    // 0x140c0fafb: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3776;

    // 0x140c0fb0b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2c8f7ac850ad5f7e;

    // 0x140c0fb14: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140c0fb5d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xd530d634b7f40c5d;

    // 0x140c0fb63: mov dword ptr [rbp - 0xc4], eax
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140c0fb77: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4046;

    // 0x140c0fb7f: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4064;

    // 0x140c0fb8c: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v4077;

    // 0x140c0fba7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4129;

    // 0x140c0fbb1: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v4144;

    // 0x140c0fbc1: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4171;

    // 0x140c0fc29: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4262;

    // 0x140c0fc37: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v4285;

    // 0x140c0fc48: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t108;
    *(uint8_t*)0x7fff001fecd6 = t109;
    *(uint8_t*)0x7fff001fecd5 = t110;
    *(uint8_t*)0x7fff001fecd4 = t111;
    *(uint8_t*)0x7fff001fecd3 = t112;
    *(uint8_t*)0x7fff001fecd2 = t113;
    *(uint8_t*)0x7fff001fecd1 = t114;
    *(uint64_t*)0x7fff001fecd0 = v4306;

    // 0x140c0fc57: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t115;
    *(uint8_t*)0x7fff001fecbe = t116;
    *(uint8_t*)0x7fff001fecbd = t117;
    *(uint8_t*)0x7fff001fecbc = t118;
    *(uint8_t*)0x7fff001fecbb = t119;
    *(uint8_t*)0x7fff001fecba = t120;
    *(uint8_t*)0x7fff001fecb9 = t121;
    *(uint64_t*)0x7fff001fecb8 = v4325;

    // 0x140c0fc65: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4348;

    // 0x140c0fc79: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4367;

    // 0x140c0fc8d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4390;

    // 0x140c0fca1: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x9dcbe3d5;

    // 0x140c0fcbb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdb8ea5a9eb56e89f;

    // 0x140c0fce4: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v4375;

    // 0x140c0fcee: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4508;

    // 0x140c0fd51: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140c0fd75: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v4669;

    // 0x140c0fe06: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0fe44: cmp r12, rdi
    *(bytes<0>*)<sym> = v4728;

    // 0x140c0fe4a: cmp rbx, rdi
    *(bytes<0>*)<sym> = v4770;

    // 0x140c0fe71: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0fe80: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5029;

    // 0x140c0fe8b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t122;
    *(uint8_t*)0x7fff001fee1e = t123;
    *(uint8_t*)0x7fff001fee1d = t124;
    *(uint8_t*)0x7fff001fee1c = t125;
    *(uint8_t*)0x7fff001fee1b = t126;
    *(uint8_t*)0x7fff001fee1a = t127;
    *(uint8_t*)0x7fff001fee19 = t128;
    *(uint64_t*)0x7fff001fee18 = v5042;

    // 0x140c0fe96: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t129;
    *(uint8_t*)0x7fff001fee0e = t130;
    *(uint8_t*)0x7fff001fee0d = t131;
    *(uint8_t*)0x7fff001fee0c = t132;
    *(uint8_t*)0x7fff001fee0b = t133;
    *(uint8_t*)0x7fff001fee0a = t134;
    *(uint8_t*)0x7fff001fee09 = t135;
    *(uint64_t*)0x7fff001fee08 = v5055;

    // 0x140c0fea1: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5068;

    // 0x140c0feaf: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v5081;

    // 0x140c0febd: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t136;
    *(uint8_t*)0x7fff001fecf6 = t137;
    *(uint8_t*)0x7fff001fecf5 = t138;
    *(uint8_t*)0x7fff001fecf4 = t139;
    *(uint8_t*)0x7fff001fecf3 = t140;
    *(uint8_t*)0x7fff001fecf2 = t141;
    *(uint8_t*)0x7fff001fecf1 = t142;
    *(uint64_t*)0x7fff001fecf0 = v5094;

    // 0x140c0fee6: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v5136;

    // 0x140c0ff75: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v5289;

    // 0x140c1002d: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v5506;

    // 0x140c10051: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x94;
    *(uint8_t*)0x7fff001ff02e = 0xd5;
    *(uint8_t*)0x7fff001ff02d = 0xcb;
    *(uint8_t*)0x7fff001ff02c = 0xcc;
    *(uint8_t*)0x7fff001ff02b = 0x1f;
    *(uint8_t*)0x7fff001ff02a = 0x13;
    *(uint8_t*)0x7fff001ff029 = 0xb6;
    *(uint8_t*)0x7fff001ff028 = 0x8;
    *(uint8_t*)0x7fff001ff027 = 0x1;
    *(uint8_t*)0x7fff001ff026 = 0x26;
    *(uint8_t*)0x7fff001ff025 = 0xed;
    *(uint8_t*)0x7fff001ff024 = 0x2a;
    *(uint8_t*)0x7fff001ff023 = 0x58;
    *(uint8_t*)0x7fff001ff022 = 0x91;
    *(uint8_t*)0x7fff001ff021 = 0x20;
    *(uint128_t*)0x7fff001ff020 = 0x94d5cbcc1f13b6080126ed2a589120a7;

    // 0x140c10090: mov dword ptr [rcx + rdi], r15d
    *(uint8_t*)0x7fff001ff033 = 0x9d;
    *(uint8_t*)0x7fff001ff032 = 0xcb;
    *(uint8_t*)0x7fff001ff031 = 0xe3;
    *(uint8_t*)0x7fff001ff030 = 0xd5;
    *(uint32_t*)0x7fff001ff030 = 0x9dcbe3d5;

    // 0x140c100aa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x180ccdfc7e62a746;

    // 0x140c100df: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5705;

    // 0x140c100ee: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5734;

    // 0x140c10112: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5777;

    // 0x140c1013e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5840;

    // 0x140c10153: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v3323;

    // 0x140c10180: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5932;

    // 0x140c101d9: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6041;

    // 0x140c1023c: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v6163;

    // 0x140c1027e: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x140c10286: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c102c7: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x300000;

    // 0x140c102d1: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x140c102e8: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c102f5: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c1030e: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001feca7 = t143;
    *(uint8_t*)0x7fff001feca6 = t144;
    *(uint8_t*)0x7fff001feca5 = t145;
    *(uint8_t*)0x7fff001feca4 = t146;
    *(uint8_t*)0x7fff001feca3 = t147;
    *(uint8_t*)0x7fff001feca2 = t148;
    *(uint8_t*)0x7fff001feca1 = t149;
    *(uint64_t*)0x7fff001feca0 = v6491;

    // 0x140c10340: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6567;

    // 0x140c10356: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v6601;

    // 0x140c10368: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6624;

    // 0x140c10372: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t150;
    *(uint8_t*)0x7fff001fee1e = t151;
    *(uint8_t*)0x7fff001fee1d = t152;
    *(uint8_t*)0x7fff001fee1c = t153;
    *(uint8_t*)0x7fff001fee1b = t154;
    *(uint8_t*)0x7fff001fee1a = t155;
    *(uint8_t*)0x7fff001fee19 = t156;
    *(uint64_t*)0x7fff001fee18 = v6647;

    // 0x140c103b7: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0xc0000;

    // 0x140c103c7: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v6771;

    // 0x140c103d2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x66f00c5;

    // 0x140c103f4: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfe6f04c5;

    // 0x140c103fd: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x140c10404: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c10407: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v6730;

    // 0x140c1041f: mov dword ptr [rbp - 0xbc], eax
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140c10437: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x6b74fb5;

    // 0x140c10475: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x6b74fb6;

    // 0x140c1047e: cmp esi, 0x144b04b
    *(bytes<0>*)<sym> = 0x6b74fb6;

    // 0x140c10490: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xf9488000;

    // 0x140c1049c: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x1488000;

    // 0x140c104ec: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7248;

    // 0x140c10516: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7301;

    // 0x140c1053e: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7336;

    // 0x140c10682: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v7710;

    // 0x140c106a1: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x70;
    *(uint64_t*)0x7fff001ff008 = v7733;

    // 0x140c10724: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7878;

    // 0x140c10756: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x7f00000;

    // 0x140c10766: cmp dword ptr [rbp - 0xc0], r13d
    *(bytes<0>*)<sym> = 0xfff00000;

    // 0x140c10777: cmp r13d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x6bb4fb5;

    // 0x140c10789: mov qword ptr [rcx], r13
    *(uint64_t*)0x7fff001fee40 = v8009;

    // 0x140c10790: mov qword ptr [rcx + 8], rax
    *(uint64_t*)0x7fff001fee48 = v8022;

    // 0x140c10798: mov qword ptr [rcx + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v8035;

    // 0x140c107a0: mov qword ptr [rcx + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v8048;

    // 0x140c107a7: mov qword ptr [rcx + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v7502;

    // 0x140c107ae: mov qword ptr [rcx + 0xf8], rbx
    *(uint64_t*)0x7fff001fef38 = v7516;

    // 0x140c107bc: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t157;
    *(uint8_t*)0x7fff001fef66 = t158;
    *(uint8_t*)0x7fff001fef65 = t159;
    *(uint8_t*)0x7fff001fef64 = t160;
    *(uint8_t*)0x7fff001fef63 = t161;
    *(uint8_t*)0x7fff001fef62 = t162;
    *(uint8_t*)0x7fff001fef61 = t163;
    *(uint64_t*)0x7fff001fef60 = v8083;

    // 0x140c107c3: mov qword ptr [rcx + 0x160], r14
    *(uint64_t*)0x7fff001fefa0 = v7702;

    // 0x140c107d1: mov qword ptr [rcx + 0x168], rax
    *(uint64_t*)0x7fff001fefa8 = v8107;

    // 0x140c10844: mov qword ptr [rbx + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8272;

    // 0x140c108e0: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8451;

    // 0x1403e430d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x1403e4311;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v8680;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t164;
    *(uint8_t*)0x7fff001fee66 = t165;
    *(uint8_t*)0x7fff001fee65 = t166;
    *(uint8_t*)0x7fff001fee64 = t167;
    *(uint8_t*)0x7fff001fee63 = t168;
    *(uint8_t*)0x7fff001fee62 = t169;
    *(uint8_t*)0x7fff001fee61 = t170;
    *(uint64_t*)0x7fff001fee60 = v8686;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8690;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t171;
    *(uint8_t*)0x7fff001fee86 = t172;
    *(uint8_t*)0x7fff001fee85 = t173;
    *(uint8_t*)0x7fff001fee84 = t174;
    *(uint8_t*)0x7fff001fee83 = t175;
    *(uint8_t*)0x7fff001fee82 = t176;
    *(uint8_t*)0x7fff001fee81 = t177;
    *(uint64_t*)0x7fff001fee80 = v8692;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t178;
    *(uint8_t*)0x7fff001feebe = t179;
    *(uint8_t*)0x7fff001feebd = t180;
    *(uint8_t*)0x7fff001feebc = t181;
    *(uint8_t*)0x7fff001feebb = t182;
    *(uint8_t*)0x7fff001feeba = t183;
    *(uint8_t*)0x7fff001feeb9 = t184;
    *(uint64_t*)0x7fff001feeb8 = v8700;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v8712;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v8966;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v8980;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9014;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9027;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t185;
    *(uint8_t*)0x7fff001fee1e = t186;
    *(uint8_t*)0x7fff001fee1d = t187;
    *(uint8_t*)0x7fff001fee1c = t188;
    *(uint8_t*)0x7fff001fee1b = t189;
    *(uint8_t*)0x7fff001fee1a = t190;
    *(uint8_t*)0x7fff001fee19 = t191;
    *(uint64_t*)0x7fff001fee18 = v8730;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9089;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t192;
    *(uint8_t*)0x7fff001fef1e = t193;
    *(uint8_t*)0x7fff001fef1d = t194;
    *(uint8_t*)0x7fff001fef1c = t195;
    *(uint8_t*)0x7fff001fef1b = t196;
    *(uint8_t*)0x7fff001fef1a = t197;
    *(uint8_t*)0x7fff001fef19 = t198;
    *(uint64_t*)0x7fff001fef18 = v8710;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9105;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v8714;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t199;
    *(uint8_t*)0x7fff001fef36 = t200;
    *(uint8_t*)0x7fff001fef35 = t201;
    *(uint8_t*)0x7fff001fef34 = t202;
    *(uint8_t*)0x7fff001fef33 = t203;
    *(uint8_t*)0x7fff001fef32 = t204;
    *(uint8_t*)0x7fff001fef31 = t205;
    *(uint64_t*)0x7fff001fef30 = v8716;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8718;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t206;
    *(uint8_t*)0x7fff001fef56 = t207;
    *(uint8_t*)0x7fff001fef55 = t208;
    *(uint8_t*)0x7fff001fef54 = t209;
    *(uint8_t*)0x7fff001fef53 = t210;
    *(uint8_t*)0x7fff001fef52 = t211;
    *(uint8_t*)0x7fff001fef51 = t212;
    *(uint64_t*)0x7fff001fef50 = v8722;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8724;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t213;
    *(uint8_t*)0x7fff001fef86 = t214;
    *(uint8_t*)0x7fff001fef85 = t215;
    *(uint8_t*)0x7fff001fef84 = t216;
    *(uint8_t*)0x7fff001fef83 = t217;
    *(uint8_t*)0x7fff001fef82 = t218;
    *(uint8_t*)0x7fff001fef81 = t219;
    *(uint64_t*)0x7fff001fef80 = v9102;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t220;
    *(uint8_t*)0x7fff001fef8e = t221;
    *(uint8_t*)0x7fff001fef8d = t222;
    *(uint8_t*)0x7fff001fef8c = t223;
    *(uint8_t*)0x7fff001fef8b = t224;
    *(uint8_t*)0x7fff001fef8a = t225;
    *(uint8_t*)0x7fff001fef89 = t226;
    *(uint64_t*)0x7fff001fef88 = v8732;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x94;
    *(uint8_t*)0x7fff001fef9e = 0xd5;
    *(uint8_t*)0x7fff001fef9d = 0xcb;
    *(uint8_t*)0x7fff001fef9c = 0xcc;
    *(uint8_t*)0x7fff001fef9b = 0x1f;
    *(uint8_t*)0x7fff001fef9a = 0x13;
    *(uint8_t*)0x7fff001fef99 = 0xb6;
    *(uint128_t*)0x7fff001fef90 = 0x94d5cbcc1f13b6080126ed2a589120a7;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x7f;
    *(uint8_t*)0x7fff001fefa4 = 0xff;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x1f;
    *(uint8_t*)0x7fff001fefa1 = 0xf0;
    *(uint64_t*)0x7fff001fefa0 = v8736;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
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

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x1414e58e3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9405;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9427;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t227;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v8823;
    *(uint8_t*)0x7fff001fedbe = v8824;
    *(uint8_t*)0x7fff001fedbd = v8825;
    *(uint8_t*)0x7fff001fedbc = v8826;
    *(uint8_t*)0x7fff001fedbb = v8827;
    *(uint8_t*)0x7fff001fedba = v8828;
    *(uint8_t*)0x7fff001fedb9 = v8829;
    *(uint8_t*)0x7fff001fedb7 = v8804;
    *(uint8_t*)0x7fff001fedb6 = v8805;
    *(uint8_t*)0x7fff001fedb5 = v8806;
    *(uint8_t*)0x7fff001fedb4 = v8807;
    *(uint8_t*)0x7fff001fedb3 = v8808;
    *(uint8_t*)0x7fff001fedb2 = v8809;
    *(uint8_t*)0x7fff001fedb1 = v8810;
    *(uint128_t*)0x7fff001fedb0 = v9536;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t228;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v8864;
    *(uint8_t*)0x7fff001fedde = v8865;
    *(uint8_t*)0x7fff001feddd = v8866;
    *(uint8_t*)0x7fff001feddc = v8867;
    *(uint8_t*)0x7fff001feddb = v8868;
    *(uint8_t*)0x7fff001fedda = v8869;
    *(uint8_t*)0x7fff001fedd9 = v8870;
    *(uint8_t*)0x7fff001fedd7 = v8853;
    *(uint8_t*)0x7fff001fedd6 = v8854;
    *(uint8_t*)0x7fff001fedd5 = v8855;
    *(uint8_t*)0x7fff001fedd4 = v8856;
    *(uint8_t*)0x7fff001fedd3 = v8857;
    *(uint8_t*)0x7fff001fedd2 = v8858;
    *(uint8_t*)0x7fff001fedd1 = v8859;
    *(uint128_t*)0x7fff001fedd0 = v9613;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t229;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v8970;
    *(uint8_t*)0x7fff001fee1e = v8971;
    *(uint8_t*)0x7fff001fee1d = v8972;
    *(uint8_t*)0x7fff001fee1c = v8973;
    *(uint8_t*)0x7fff001fee1b = v8974;
    *(uint8_t*)0x7fff001fee1a = v8975;
    *(uint8_t*)0x7fff001fee19 = v8976;
    *(uint8_t*)0x7fff001fee17 = v8932;
    *(uint8_t*)0x7fff001fee16 = v8933;
    *(uint8_t*)0x7fff001fee15 = v8934;
    *(uint8_t*)0x7fff001fee14 = v8935;
    *(uint8_t*)0x7fff001fee13 = v8936;
    *(uint8_t*)0x7fff001fee12 = v8937;
    *(uint8_t*)0x7fff001fee11 = v8938;
    *(uint128_t*)0x7fff001fee10 = v9766;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t230;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v9160;
    *(uint8_t*)0x7fff001fee7e = v9161;
    *(uint8_t*)0x7fff001fee7d = v9162;
    *(uint8_t*)0x7fff001fee7c = v9163;
    *(uint8_t*)0x7fff001fee7b = v9164;
    *(uint8_t*)0x7fff001fee7a = v9165;
    *(uint8_t*)0x7fff001fee79 = v9166;
    *(uint8_t*)0x7fff001fee77 = v9149;
    *(uint8_t*)0x7fff001fee76 = v9150;
    *(uint8_t*)0x7fff001fee75 = v9151;
    *(uint8_t*)0x7fff001fee74 = v9152;
    *(uint8_t*)0x7fff001fee73 = v9153;
    *(uint8_t*)0x7fff001fee72 = v9154;
    *(uint8_t*)0x7fff001fee71 = v9155;
    *(uint128_t*)0x7fff001fee70 = v9995;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t231;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v9182;
    *(uint8_t*)0x7fff001fee8e = v9183;
    *(uint8_t*)0x7fff001fee8d = v9184;
    *(uint8_t*)0x7fff001fee8c = v9185;
    *(uint8_t*)0x7fff001fee8b = v9186;
    *(uint8_t*)0x7fff001fee8a = v9187;
    *(uint8_t*)0x7fff001fee89 = v9188;
    *(uint8_t*)0x7fff001fee87 = v9171;
    *(uint8_t*)0x7fff001fee86 = v9172;
    *(uint8_t*)0x7fff001fee85 = v9173;
    *(uint8_t*)0x7fff001fee84 = v9174;
    *(uint8_t*)0x7fff001fee83 = v9175;
    *(uint8_t*)0x7fff001fee82 = v9176;
    *(uint8_t*)0x7fff001fee81 = v9177;
    *(uint128_t*)0x7fff001fee80 = v10034;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t232;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v9223;
    *(uint8_t*)0x7fff001feeae = v9224;
    *(uint8_t*)0x7fff001feead = v9225;
    *(uint8_t*)0x7fff001feeac = v9226;
    *(uint8_t*)0x7fff001feeab = v9227;
    *(uint8_t*)0x7fff001feeaa = v9228;
    *(uint8_t*)0x7fff001feea9 = v9229;
    *(uint8_t*)0x7fff001feea7 = v9204;
    *(uint8_t*)0x7fff001feea6 = v9205;
    *(uint8_t*)0x7fff001feea5 = v9206;
    *(uint8_t*)0x7fff001feea4 = v9207;
    *(uint8_t*)0x7fff001feea3 = v9208;
    *(uint8_t*)0x7fff001feea2 = v9209;
    *(uint8_t*)0x7fff001feea1 = v9210;
    *(uint128_t*)0x7fff001feea0 = v10111;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t233;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v9283;
    *(uint8_t*)0x7fff001feede = v9284;
    *(uint8_t*)0x7fff001feedd = v9285;
    *(uint8_t*)0x7fff001feedc = v9286;
    *(uint8_t*)0x7fff001feedb = v9287;
    *(uint8_t*)0x7fff001feeda = v9288;
    *(uint8_t*)0x7fff001feed9 = v9289;
    *(uint8_t*)0x7fff001feed7 = v9264;
    *(uint8_t*)0x7fff001feed6 = v9265;
    *(uint8_t*)0x7fff001feed5 = v9266;
    *(uint8_t*)0x7fff001feed4 = v9267;
    *(uint8_t*)0x7fff001feed3 = v9268;
    *(uint8_t*)0x7fff001feed2 = v9269;
    *(uint8_t*)0x7fff001feed1 = v9270;
    *(uint128_t*)0x7fff001feed0 = v10226;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t234;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9313;
    *(uint8_t*)0x7fff001feeee = v9314;
    *(uint8_t*)0x7fff001feeed = v9315;
    *(uint8_t*)0x7fff001feeec = v9316;
    *(uint8_t*)0x7fff001feeeb = v9317;
    *(uint8_t*)0x7fff001feeea = v9318;
    *(uint8_t*)0x7fff001feee9 = v9319;
    *(uint8_t*)0x7fff001feee7 = v9294;
    *(uint8_t*)0x7fff001feee6 = v9295;
    *(uint8_t*)0x7fff001feee5 = v9296;
    *(uint8_t*)0x7fff001feee4 = v9297;
    *(uint8_t*)0x7fff001feee3 = v9298;
    *(uint8_t*)0x7fff001feee2 = v9299;
    *(uint8_t*)0x7fff001feee1 = v9300;
    *(uint128_t*)0x7fff001feee0 = v10265;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feef0 = 0x7fff001ff02094d5cbcc1f13b608;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14274adfa: mov qword ptr [r8 - 8], r9
    *(uint8_t*)0x7fff001feff7 = t235;
    *(uint8_t*)0x7fff001feff6 = t236;
    *(uint8_t*)0x7fff001feff5 = t237;
    *(uint8_t*)0x7fff001feff4 = t238;
    *(uint8_t*)0x7fff001feff3 = t239;
    *(uint8_t*)0x7fff001feff2 = t240;
    *(uint8_t*)0x7fff001feff1 = t241;
    *(uint64_t*)0x7fff001feff0 = v10449;

    // 0x14274adfe: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t242;
    *(uint8_t*)0x7fff001fefee = t243;
    *(uint8_t*)0x7fff001fefed = t244;
    *(uint8_t*)0x7fff001fefec = t245;
    *(uint8_t*)0x7fff001fefeb = t246;
    *(uint8_t*)0x7fff001fefea = t247;
    *(uint8_t*)0x7fff001fefe9 = t248;
    *(uint64_t*)0x7fff001fefe8 = v10441;

    // 0x14274ae02: mov qword ptr [r8 - 0x18], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x92;
    *(uint8_t*)0x7fff001fefe6 = 0x19;
    *(uint8_t*)0x7fff001fefe5 = 0x66;
    *(uint8_t*)0x7fff001fefe4 = 0x71;
    *(uint8_t*)0x7fff001fefe3 = 0xc8;
    *(uint8_t*)0x7fff001fefe2 = 0x2d;
    *(uint8_t*)0x7fff001fefe1 = 0xa4;
    *(uint64_t*)0x7fff001fefe0 = v10439;

    // 0x14274ae06: mov qword ptr [r8 - 0x20], rdi
    *(uint8_t*)0x7fff001fefdf = t249;
    *(uint8_t*)0x7fff001fefde = t250;
    *(uint8_t*)0x7fff001fefdd = t251;
    *(uint8_t*)0x7fff001fefdc = t252;
    *(uint8_t*)0x7fff001fefdb = t253;
    *(uint8_t*)0x7fff001fefda = t254;
    *(uint8_t*)0x7fff001fefd9 = t255;
    *(uint64_t*)0x7fff001fefd8 = v10443;

    // 0x14274ae0a: mov qword ptr [r8 - 0x28], r11
    *(uint8_t*)0x7fff001fefd7 = t256;
    *(uint8_t*)0x7fff001fefd6 = t257;
    *(uint8_t*)0x7fff001fefd5 = t258;
    *(uint8_t*)0x7fff001fefd4 = t259;
    *(uint8_t*)0x7fff001fefd3 = t260;
    *(uint8_t*)0x7fff001fefd2 = t261;
    *(uint8_t*)0x7fff001fefd1 = t262;
    *(uint64_t*)0x7fff001fefd0 = v10453;

    // 0x14274ae0e: mov qword ptr [r8 - 0x30], r10
    *(uint8_t*)0x7fff001fefcf = t263;
    *(uint8_t*)0x7fff001fefce = t264;
    *(uint8_t*)0x7fff001fefcd = t265;
    *(uint8_t*)0x7fff001fefcc = t266;
    *(uint8_t*)0x7fff001fefcb = t267;
    *(uint8_t*)0x7fff001fefca = t268;
    *(uint8_t*)0x7fff001fefc9 = t269;
    *(uint64_t*)0x7fff001fefc8 = v10451;

    // 0x14274ae16: mov qword ptr [r8 - 0x68], 0xeacd96e
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0xe;
    *(uint8_t*)0x7fff001fef92 = 0xac;
    *(uint8_t*)0x7fff001fef91 = 0xd9;
    *(uint64_t*)0x7fff001fef90 = 0xeacd96e;

    // 0x14274ae1e: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v10523;

    // 0x14274ae2c: mov qword ptr [r8 - 0xa0], rsi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0xd;
    *(uint8_t*)0x7fff001fef59 = 0x21;
    *(uint64_t*)0x7fff001fef58 = v10547;

    // 0x14274ae4d: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fed90 = v10571;

    // 0x14274ae51: mov qword ptr [r12 + 0x48], rbx
    *(uint64_t*)0x7fff001fedd8 = v10455;

    // 0x14274ae56: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee78 = v10523;

    // 0x14274ae5e: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fee88 = v10437;

    // 0x14274ae6a: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001feef8 = v10622;

    // 0x14049047e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x49;
    *(uint8_t*)0x7fff001fef49 = 0x4;
    *(uint64_t*)0x7fff001fef48 = 0x140490482;

    // 0x140449044: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed80 = 0x140449049;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed88 = v10663;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fedb7 = t270;
    *(uint8_t*)0x7fff001fedb6 = t271;
    *(uint8_t*)0x7fff001fedb5 = t272;
    *(uint8_t*)0x7fff001fedb4 = t273;
    *(uint8_t*)0x7fff001fedb3 = t274;
    *(uint8_t*)0x7fff001fedb2 = t275;
    *(uint8_t*)0x7fff001fedb1 = t276;
    *(uint64_t*)0x7fff001fedb0 = v10669;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fedc8 = v10673;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fedd0 = v10675;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee0f = t277;
    *(uint8_t*)0x7fff001fee0e = t278;
    *(uint8_t*)0x7fff001fee0d = t279;
    *(uint8_t*)0x7fff001fee0c = t280;
    *(uint8_t*)0x7fff001fee0b = t281;
    *(uint8_t*)0x7fff001fee0a = t282;
    *(uint8_t*)0x7fff001fee09 = t283;
    *(uint64_t*)0x7fff001fee08 = v10683;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed78 = v10695;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee10 = v10949;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed78 = v10963;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee28 = v10997;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed70 = v11010;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed6f = t284;
    *(uint8_t*)0x7fff001fed6e = t285;
    *(uint8_t*)0x7fff001fed6d = t286;
    *(uint8_t*)0x7fff001fed6c = t287;
    *(uint8_t*)0x7fff001fed6b = t288;
    *(uint8_t*)0x7fff001fed6a = t289;
    *(uint8_t*)0x7fff001fed69 = t290;
    *(uint64_t*)0x7fff001fed68 = v10713;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee40 = v11072;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee6f = t291;
    *(uint8_t*)0x7fff001fee6e = t292;
    *(uint8_t*)0x7fff001fee6d = t293;
    *(uint8_t*)0x7fff001fee6c = t294;
    *(uint8_t*)0x7fff001fee6b = t295;
    *(uint8_t*)0x7fff001fee6a = t296;
    *(uint8_t*)0x7fff001fee69 = t297;
    *(uint64_t*)0x7fff001fee68 = v10693;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee70 = v11088;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint64_t*)0x7fff001fee78 = v10697;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint64_t*)0x7fff001fee80 = v10699;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee88 = v10701;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feea7 = t298;
    *(uint8_t*)0x7fff001feea6 = t299;
    *(uint8_t*)0x7fff001feea5 = t300;
    *(uint8_t*)0x7fff001feea4 = t301;
    *(uint8_t*)0x7fff001feea3 = t302;
    *(uint8_t*)0x7fff001feea2 = t303;
    *(uint8_t*)0x7fff001feea1 = t304;
    *(uint64_t*)0x7fff001feea0 = v10705;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001feea8 = v10707;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001feed7 = t305;
    *(uint8_t*)0x7fff001feed6 = t306;
    *(uint8_t*)0x7fff001feed5 = t307;
    *(uint8_t*)0x7fff001feed4 = t308;
    *(uint8_t*)0x7fff001feed3 = t309;
    *(uint8_t*)0x7fff001feed2 = t310;
    *(uint8_t*)0x7fff001feed1 = t311;
    *(uint64_t*)0x7fff001feed0 = v11085;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001feedf = t312;
    *(uint8_t*)0x7fff001feede = t313;
    *(uint8_t*)0x7fff001feedd = t314;
    *(uint8_t*)0x7fff001feedc = t315;
    *(uint8_t*)0x7fff001feedb = t316;
    *(uint8_t*)0x7fff001feeda = t317;
    *(uint8_t*)0x7fff001feed9 = t318;
    *(uint64_t*)0x7fff001feed8 = v10715;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x1;
    *(uint8_t*)0x7fff001feee6 = 0x26;
    *(uint8_t*)0x7fff001feee5 = 0xed;
    *(uint8_t*)0x7fff001feee4 = 0x2a;
    *(uint8_t*)0x7fff001feee3 = 0x58;
    *(uint8_t*)0x7fff001feee2 = 0x91;
    *(uint8_t*)0x7fff001feee1 = 0x20;
    *(uint128_t*)0x7fff001feee0 = 0x94d5cbcc1f13b6080126ed2a589120a7;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x1d;
    *(uint8_t*)0x7fff001feef1 = 0x4d;
    *(uint64_t*)0x7fff001feef0 = v10719;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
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

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x141f44a09: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fef1f = 0xff;
    *(uint8_t*)0x7fff001fef1e = 0xff;
    *(uint8_t*)0x7fff001fef1d = 0xff;
    *(uint8_t*)0x7fff001fef1c = 0xff;
    *(uint8_t*)0x7fff001fef1b = 0xff;
    *(uint8_t*)0x7fff001fef1a = 0xff;
    *(uint8_t*)0x7fff001fef19 = 0xff;
    *(uint64_t*)0x7fff001fef18 = 0xffffffffffffff98;

    // 0x141f44a1c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x39;
    *(uint8_t*)0x7fff001fef21 = 0x89;
    *(uint64_t*)0x7fff001fef20 = v11388;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11410;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t319;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = v10806;
    *(uint8_t*)0x7fff001fed4e = v10807;
    *(uint8_t*)0x7fff001fed4d = v10808;
    *(uint8_t*)0x7fff001fed4c = v10809;
    *(uint8_t*)0x7fff001fed4b = v10810;
    *(uint8_t*)0x7fff001fed4a = v10811;
    *(uint8_t*)0x7fff001fed49 = v10812;
    *(uint8_t*)0x7fff001fed47 = v10787;
    *(uint8_t*)0x7fff001fed46 = v10788;
    *(uint8_t*)0x7fff001fed45 = v10789;
    *(uint8_t*)0x7fff001fed44 = v10790;
    *(uint8_t*)0x7fff001fed43 = v10791;
    *(uint8_t*)0x7fff001fed42 = v10792;
    *(uint8_t*)0x7fff001fed41 = v10793;
    *(uint128_t*)0x7fff001fed40 = v11519;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t320;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v10953;
    *(uint8_t*)0x7fff001fedae = v10954;
    *(uint8_t*)0x7fff001fedad = v10955;
    *(uint8_t*)0x7fff001fedac = v10956;
    *(uint8_t*)0x7fff001fedab = v10957;
    *(uint8_t*)0x7fff001fedaa = v10958;
    *(uint8_t*)0x7fff001feda9 = v10959;
    *(uint8_t*)0x7fff001feda7 = v10915;
    *(uint8_t*)0x7fff001feda6 = v10916;
    *(uint8_t*)0x7fff001feda5 = v10917;
    *(uint8_t*)0x7fff001feda4 = v10918;
    *(uint8_t*)0x7fff001feda3 = v10919;
    *(uint8_t*)0x7fff001feda2 = v10920;
    *(uint8_t*)0x7fff001feda1 = v10921;
    *(uint128_t*)0x7fff001feda0 = v11748;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t321;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v11143;
    *(uint8_t*)0x7fff001fee0e = v11144;
    *(uint8_t*)0x7fff001fee0d = v11145;
    *(uint8_t*)0x7fff001fee0c = v11146;
    *(uint8_t*)0x7fff001fee0b = v11147;
    *(uint8_t*)0x7fff001fee0a = v11148;
    *(uint8_t*)0x7fff001fee09 = v11149;
    *(uint8_t*)0x7fff001fee07 = v11132;
    *(uint8_t*)0x7fff001fee06 = v11133;
    *(uint8_t*)0x7fff001fee05 = v11134;
    *(uint8_t*)0x7fff001fee04 = v11135;
    *(uint8_t*)0x7fff001fee03 = v11136;
    *(uint8_t*)0x7fff001fee02 = v11137;
    *(uint8_t*)0x7fff001fee01 = v11138;
    *(uint128_t*)0x7fff001fee00 = v11977;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x92196671c82da45700007fff001ff020;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t322;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v11206;
    *(uint8_t*)0x7fff001fee3e = v11207;
    *(uint8_t*)0x7fff001fee3d = v11208;
    *(uint8_t*)0x7fff001fee3c = v11209;
    *(uint8_t*)0x7fff001fee3b = v11210;
    *(uint8_t*)0x7fff001fee3a = v11211;
    *(uint8_t*)0x7fff001fee39 = v11212;
    *(uint8_t*)0x7fff001fee37 = v11187;
    *(uint8_t*)0x7fff001fee36 = v11188;
    *(uint8_t*)0x7fff001fee35 = v11189;
    *(uint8_t*)0x7fff001fee34 = v11190;
    *(uint8_t*)0x7fff001fee33 = v11191;
    *(uint8_t*)0x7fff001fee32 = v11192;
    *(uint8_t*)0x7fff001fee31 = v11193;
    *(uint128_t*)0x7fff001fee30 = v12092;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t323;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v11266;
    *(uint8_t*)0x7fff001fee6e = v11267;
    *(uint8_t*)0x7fff001fee6d = v11268;
    *(uint8_t*)0x7fff001fee6c = v11269;
    *(uint8_t*)0x7fff001fee6b = v11270;
    *(uint8_t*)0x7fff001fee6a = v11271;
    *(uint8_t*)0x7fff001fee69 = v11272;
    *(uint8_t*)0x7fff001fee67 = v11247;
    *(uint8_t*)0x7fff001fee66 = v11248;
    *(uint8_t*)0x7fff001fee65 = v11249;
    *(uint8_t*)0x7fff001fee64 = v11250;
    *(uint8_t*)0x7fff001fee63 = v11251;
    *(uint8_t*)0x7fff001fee62 = v11252;
    *(uint8_t*)0x7fff001fee61 = v11253;
    *(uint128_t*)0x7fff001fee60 = v12207;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t324;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v11296;
    *(uint8_t*)0x7fff001fee7e = v11297;
    *(uint8_t*)0x7fff001fee7d = v11298;
    *(uint8_t*)0x7fff001fee7c = v11299;
    *(uint8_t*)0x7fff001fee7b = v11300;
    *(uint8_t*)0x7fff001fee7a = v11301;
    *(uint8_t*)0x7fff001fee79 = v11302;
    *(uint8_t*)0x7fff001fee77 = v11277;
    *(uint8_t*)0x7fff001fee76 = v11278;
    *(uint8_t*)0x7fff001fee75 = v11279;
    *(uint8_t*)0x7fff001fee74 = v11280;
    *(uint8_t*)0x7fff001fee73 = v11281;
    *(uint8_t*)0x7fff001fee72 = v11282;
    *(uint8_t*)0x7fff001fee71 = v11283;
    *(uint128_t*)0x7fff001fee70 = v12246;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x1d4d6e94d5cbcc1f13b608;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140063534: mov qword ptr [rdx - 8], rcx
    *(uint8_t*)0x7fff001fef47 = t325;
    *(uint8_t*)0x7fff001fef46 = t326;
    *(uint8_t*)0x7fff001fef45 = t327;
    *(uint8_t*)0x7fff001fef44 = t328;
    *(uint8_t*)0x7fff001fef43 = t329;
    *(uint8_t*)0x7fff001fef42 = t330;
    *(uint8_t*)0x7fff001fef41 = t331;
    *(uint64_t*)0x7fff001fef40 = v12418;

    // 0x140063538: mov qword ptr [rdx - 0x10], rsi
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v12424;

    // 0x140063540: mov qword ptr [rdx - 0x18], 0xeacd857
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0xe;
    *(uint8_t*)0x7fff001fef32 = 0xac;
    *(uint8_t*)0x7fff001fef31 = 0xd8;
    *(uint64_t*)0x7fff001fef30 = 0xeacd857;

    // 0x140063548: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v12464;

    // 0x140063556: mov qword ptr [rdx - 0x40], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v12490;

    // 0x140063561: mov qword ptr [rdx - 0x60], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x40;
    *(uint8_t*)0x7fff001feeea = 0xd;
    *(uint8_t*)0x7fff001feee9 = 0x1f;
    *(uint64_t*)0x7fff001feee8 = v12508;

    // 0x140063565: mov qword ptr [r12], 1
    *(uint64_t*)0x7fff001fed20 = 0x1;

    // 0x14006357a: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed48 = v12534;

    // 0x14006357f: mov qword ptr [r12 + 0x80], rsi
    *(uint64_t*)0x7fff001feda0 = v12488;

    // 0x140063587: mov qword ptr [r12 + 0xe0], r8
    *(uint64_t*)0x7fff001fee00 = v12490;

    // 0x140063593: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee08 = v12574;

    // 0x14006359b: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fee70 = v12464;

    // 0x1400635a3: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fee88 = v12488;

    // 0x140394d6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x39;
    *(uint8_t*)0x7fff001feed9 = 0x4d;
    *(uint64_t*)0x7fff001feed8 = 0x140394d71;

    // 0x1403b050f: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed10 = 0x1403b0514;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed18 = v12638;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed40 = v12644;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed48 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed58 = v12648;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fed60 = v12650;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed68 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fed98 = v12658;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed08 = v12670;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feda0 = v12924;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed08 = v12938;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fedb8 = v12972;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed08 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed00 = v12985;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fecff = t339;
    *(uint8_t*)0x7fff001fecfe = t340;
    *(uint8_t*)0x7fff001fecfd = t341;
    *(uint8_t*)0x7fff001fecfc = t342;
    *(uint8_t*)0x7fff001fecfb = t343;
    *(uint8_t*)0x7fff001fecfa = t344;
    *(uint8_t*)0x7fff001fecf9 = t345;
    *(uint64_t*)0x7fff001fecf8 = v12688;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fedd0 = v13047;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12668;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee00 = v13063;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint64_t*)0x7fff001fee08 = v12672;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint64_t*)0x7fff001fee10 = v12674;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee18 = v12676;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v12680;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v12682;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee67 = t353;
    *(uint8_t*)0x7fff001fee66 = t354;
    *(uint8_t*)0x7fff001fee65 = t355;
    *(uint8_t*)0x7fff001fee64 = t356;
    *(uint8_t*)0x7fff001fee63 = t357;
    *(uint8_t*)0x7fff001fee62 = t358;
    *(uint8_t*)0x7fff001fee61 = t359;
    *(uint64_t*)0x7fff001fee60 = v13060;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee68 = v12690;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x94;
    *(uint8_t*)0x7fff001fee7e = 0xd5;
    *(uint8_t*)0x7fff001fee7d = 0xcb;
    *(uint8_t*)0x7fff001fee7c = 0xcc;
    *(uint8_t*)0x7fff001fee7b = 0x1f;
    *(uint8_t*)0x7fff001fee7a = 0x13;
    *(uint8_t*)0x7fff001fee79 = 0xb6;
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x26;
    *(uint8_t*)0x7fff001fee75 = 0xed;
    *(uint8_t*)0x7fff001fee74 = 0x2a;
    *(uint8_t*)0x7fff001fee73 = 0x58;
    *(uint8_t*)0x7fff001fee72 = 0x91;
    *(uint8_t*)0x7fff001fee71 = 0x20;
    *(uint128_t*)0x7fff001fee70 = 0x94d5cbcc1f13b6080126ed2a589120a7;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xef;
    *(uint64_t*)0x7fff001fee80 = v12694;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x1400df7b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feeb0 = v13363;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13385;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x1;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xe8;
    *(uint8_t*)0x7fff001fec8e = 0xd7;
    *(uint8_t*)0x7fff001fec8d = 0x61;
    *(uint8_t*)0x7fff001fec8c = 0x45;
    *(uint8_t*)0x7fff001fec8b = 0x43;
    *(uint8_t*)0x7fff001fec8a = 0xd8;
    *(uint8_t*)0x7fff001fec89 = 0x66;
    *(uint8_t*)0x7fff001fec88 = 0xc4;
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0xe8d7614543d866c40000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint8_t*)0x7fff001feca8 = 0x20;
    *(uint8_t*)0x7fff001feca7 = 0x92;
    *(uint8_t*)0x7fff001feca6 = 0x19;
    *(uint8_t*)0x7fff001feca5 = 0x66;
    *(uint8_t*)0x7fff001feca4 = 0x71;
    *(uint8_t*)0x7fff001feca3 = 0xc8;
    *(uint8_t*)0x7fff001feca2 = 0x2d;
    *(uint8_t*)0x7fff001feca1 = 0xa4;
    *(uint128_t*)0x7fff001feca0 = 0x7fff001ff02092196671c82da457;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x200007fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint128_t*)0x7fff001fed00 = 0x7fff001feed8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x7fff001fef100000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x92;
    *(uint8_t*)0x7fff001fed5e = 0x19;
    *(uint8_t*)0x7fff001fed5d = 0x66;
    *(uint8_t*)0x7fff001fed5c = 0x71;
    *(uint8_t*)0x7fff001fed5b = 0xc8;
    *(uint8_t*)0x7fff001fed5a = 0x2d;
    *(uint8_t*)0x7fff001fed59 = 0xa4;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint128_t*)0x7fff001fed50 = 0x92196671c82da45700007fff001ff020;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t360;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v13181;
    *(uint8_t*)0x7fff001fed7e = v13182;
    *(uint8_t*)0x7fff001fed7d = v13183;
    *(uint8_t*)0x7fff001fed7c = v13184;
    *(uint8_t*)0x7fff001fed7b = v13185;
    *(uint8_t*)0x7fff001fed7a = v13186;
    *(uint8_t*)0x7fff001fed79 = v13187;
    *(uint8_t*)0x7fff001fed77 = v13162;
    *(uint8_t*)0x7fff001fed76 = v13163;
    *(uint8_t*)0x7fff001fed75 = v13164;
    *(uint8_t*)0x7fff001fed74 = v13165;
    *(uint8_t*)0x7fff001fed73 = v13166;
    *(uint8_t*)0x7fff001fed72 = v13167;
    *(uint8_t*)0x7fff001fed71 = v13168;
    *(uint128_t*)0x7fff001fed70 = v14064;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t361;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v13241;
    *(uint8_t*)0x7fff001fedae = v13242;
    *(uint8_t*)0x7fff001fedad = v13243;
    *(uint8_t*)0x7fff001fedac = v13244;
    *(uint8_t*)0x7fff001fedab = v13245;
    *(uint8_t*)0x7fff001fedaa = v13246;
    *(uint8_t*)0x7fff001feda9 = v13247;
    *(uint8_t*)0x7fff001feda7 = v13222;
    *(uint8_t*)0x7fff001feda6 = v13223;
    *(uint8_t*)0x7fff001feda5 = v13224;
    *(uint8_t*)0x7fff001feda4 = v13225;
    *(uint8_t*)0x7fff001feda3 = v13226;
    *(uint8_t*)0x7fff001feda2 = v13227;
    *(uint8_t*)0x7fff001feda1 = v13228;
    *(uint128_t*)0x7fff001feda0 = v14179;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x1;
    *(uint8_t*)0x7fff001fedbe = 0x26;
    *(uint8_t*)0x7fff001fedbd = 0xed;
    *(uint8_t*)0x7fff001fedbc = 0x2a;
    *(uint8_t*)0x7fff001fedbb = 0x58;
    *(uint8_t*)0x7fff001fedba = 0x91;
    *(uint8_t*)0x7fff001fedb9 = 0x20;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint128_t*)0x7fff001fedb0 = 0x126ed2a589120a700007fff001fef30;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = 0x94;
    *(uint8_t*)0x7fff001fedc6 = 0xd5;
    *(uint8_t*)0x7fff001fedc5 = 0xcb;
    *(uint8_t*)0x7fff001fedc4 = 0xcc;
    *(uint8_t*)0x7fff001fedc3 = 0x1f;
    *(uint8_t*)0x7fff001fedc2 = 0x13;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint128_t*)0x7fff001fedc0 = 0x7fff001fef0894d5cbcc1f13b608;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417c3189: push rbp
    *(uint8_t*)0x7fff001fec57 = t346;
    *(uint8_t*)0x7fff001fec56 = t347;
    *(uint8_t*)0x7fff001fec55 = t348;
    *(uint8_t*)0x7fff001fec54 = t349;
    *(uint8_t*)0x7fff001fec53 = t350;
    *(uint8_t*)0x7fff001fec52 = t351;
    *(uint8_t*)0x7fff001fec51 = t352;
    *(uint64_t*)0x7fff001fec50 = v12680;

    // 0x1417c31ed: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001feed7 = 0x92;
    *(uint8_t*)0x7fff001feed6 = 0x19;
    *(uint8_t*)0x7fff001feed5 = 0x66;
    *(uint8_t*)0x7fff001feed4 = 0x71;
    *(uint8_t*)0x7fff001feed3 = 0xc8;
    *(uint8_t*)0x7fff001feed2 = 0x2d;
    *(uint8_t*)0x7fff001feed1 = 0xa4;
    *(uint64_t*)0x7fff001feed0 = v14419;

    // 0x1417c31f1: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xf0;
    *(uint64_t*)0x7fff001feec8 = v14407;

    // 0x1417c31f5: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v14417;

    // 0x1417c31f9: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001feebf = 0x92;
    *(uint8_t*)0x7fff001feebe = 0x19;
    *(uint8_t*)0x7fff001feebd = 0x66;
    *(uint8_t*)0x7fff001feebc = 0x71;
    *(uint8_t*)0x7fff001feebb = 0xc8;
    *(uint8_t*)0x7fff001feeba = 0x2d;
    *(uint8_t*)0x7fff001feeb9 = 0xa4;
    *(uint64_t*)0x7fff001feeb8 = v14405;

    // 0x1417c31fd: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x7f;
    *(uint8_t*)0x7fff001feeb4 = 0xff;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x1f;
    *(uint8_t*)0x7fff001feeb1 = 0xef;
    *(uint64_t*)0x7fff001feeb0 = v14409;

    // 0x1417c3201: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xef;
    *(uint64_t*)0x7fff001feea8 = v14425;

    // 0x1417c3205: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001feea7 = t362;
    *(uint8_t*)0x7fff001feea6 = t363;
    *(uint8_t*)0x7fff001feea5 = t364;
    *(uint8_t*)0x7fff001feea4 = t365;
    *(uint8_t*)0x7fff001feea3 = t366;
    *(uint8_t*)0x7fff001feea2 = t367;
    *(uint8_t*)0x7fff001feea1 = t368;
    *(uint64_t*)0x7fff001feea0 = v14421;

    // 0x1417c3209: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fee9f = t369;
    *(uint8_t*)0x7fff001fee9e = t370;
    *(uint8_t*)0x7fff001fee9d = t371;
    *(uint8_t*)0x7fff001fee9c = t372;
    *(uint8_t*)0x7fff001fee9b = t373;
    *(uint8_t*)0x7fff001fee9a = t374;
    *(uint8_t*)0x7fff001fee99 = t375;
    *(uint64_t*)0x7fff001fee98 = v14423;

    // 0x1417c320d: mov byte ptr [r9 - 0x81], bl
    *(uint8_t*)0x7fff001fee57 = 0x0;

    // 0x1417c3214: mov qword ptr [r9 - 0x70], rbp
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xef;
    *(uint64_t*)0x7fff001fee68 = v14427;

    // 0x1417c321c: mov qword ptr [r9 - 0x48], 0xeacc8e7
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0xe;
    *(uint8_t*)0x7fff001fee92 = 0xac;
    *(uint8_t*)0x7fff001fee91 = 0xc8;
    *(uint64_t*)0x7fff001fee90 = 0xeacc8e7;

    // 0x1417c3224: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v14532;

    // 0x1417c3232: mov qword ptr [r9 - 0xb0], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x1b;
    *(uint8_t*)0x7fff001fee29 = 0x8;
    *(uint64_t*)0x7fff001fee28 = v14556;

    // 0x1417c3246: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fec67 = 0xb5;
    *(uint8_t*)0x7fff001fec66 = 0xb5;
    *(uint8_t*)0x7fff001fec65 = 0xf9;
    *(uint8_t*)0x7fff001fec64 = 0xe3;
    *(uint8_t*)0x7fff001fec63 = 0xe1;
    *(uint8_t*)0x7fff001fec62 = 0x99;
    *(uint8_t*)0x7fff001fec61 = 0x78;
    *(uint64_t*)0x7fff001fec60 = v14571;

    // 0x1417c324a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fece7 = 0xe8;
    *(uint8_t*)0x7fff001fece6 = 0xd7;
    *(uint8_t*)0x7fff001fece5 = 0x61;
    *(uint8_t*)0x7fff001fece4 = 0x45;
    *(uint8_t*)0x7fff001fece3 = 0x43;
    *(uint8_t*)0x7fff001fece2 = 0xd8;
    *(uint8_t*)0x7fff001fece1 = 0x66;
    *(uint64_t*)0x7fff001fece0 = v14403;

    // 0x1417c3252: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v14532;

    // 0x1417c325a: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14401;

    // 0x1417c3262: mov qword ptr [r12 + 0x168], 0x13880
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1;
    *(uint8_t*)0x7fff001fedc9 = 0x38;
    *(uint64_t*)0x7fff001fedc8 = 0x13880;

    // 0x14044bafc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x44;
    *(uint8_t*)0x7fff001fec59 = 0xbb;
    *(uint64_t*)0x7fff001fec58 = 0x14044bb01;

    // 0x14044bb09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x44;
    *(uint8_t*)0x7fff001fee19 = 0xbb;
    *(uint64_t*)0x7fff001fee18 = 0x14044bb0d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee17 = 0xe8;
    *(uint8_t*)0x7fff001fee16 = 0xd7;
    *(uint8_t*)0x7fff001fee15 = 0x61;
    *(uint8_t*)0x7fff001fee14 = 0x45;
    *(uint8_t*)0x7fff001fee13 = 0x43;
    *(uint8_t*)0x7fff001fee12 = 0xd8;
    *(uint8_t*)0x7fff001fee11 = 0x66;
    *(uint64_t*)0x7fff001fee10 = v14679;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xef;
    *(uint64_t*)0x7fff001fee08 = v14711;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee07 = t376;
    *(uint8_t*)0x7fff001fee06 = t377;
    *(uint8_t*)0x7fff001fee05 = t378;
    *(uint8_t*)0x7fff001fee04 = t379;
    *(uint8_t*)0x7fff001fee03 = t380;
    *(uint8_t*)0x7fff001fee02 = t381;
    *(uint8_t*)0x7fff001fee01 = t382;
    *(uint64_t*)0x7fff001fee00 = v14709;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x1b;
    *(uint8_t*)0x7fff001fedd9 = 0x9;
    *(uint64_t*)0x7fff001fedd8 = 0x1401b090d;

    // 0x752966d3967fd50a: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = 0xac;
```
