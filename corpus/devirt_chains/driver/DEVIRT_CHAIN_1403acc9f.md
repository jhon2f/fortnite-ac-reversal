# Devirtualized pseudocode — chain driver_1403acc9f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403acc9f` |
| seed | `0xd9a5a4f3e7789c5a` |
| insns_emulated | `1786` |
| expected_insns | `1725` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14040a17f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1569 |
| raw mem_writes | 1920 |
| stmts after lifting | 3489 |
| constant-only writes before fold | 2343 |
| constant-only writes after fold  | 2343 |
| byte-stores coalesced | 198 |
| stmts killed by DCE | 1485 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3968 >> 0x35)
    t2 = zext<?>(v4043)
    t3 = zext<?>(v4046)
    t4 = (v5525 ^ v5521)
    t5 = (v5527 * v5521)
    t6 = (v5538 >> 0x3c)
    t7 = (v5547 >> 0x20)
    t8 = (v5549 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
    t9 = (v5565 ^ v5563)
   t10 = (v5567 * v5563)
   t11 = (v5578 >> 0x3c)
   t12 = (v5587 >> 0x20)
   t13 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
   t14 = (v5556 ^ v5534)
   t15 = (v5603 * v5521)
   t16 = (v5596 ^ v5574)
   t17 = (v5614 * v5563)
   t18 = (v5610 ^ v5621)
   t19 = (v5632 ^ v5625)
   t20 = (v5643 ^ v5641)
   t21 = (v5645 * v5641)
   t22 = (v5656 >> 0x3c)
   t23 = (v5665 >> 0x20)
   t24 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
   t25 = (v5674 ^ v5652)
   t26 = (v5681 * v5641)
   t27 = (v5688 ^ v5621)
   t28 = (v5699 ^ v5692)
   t29 = (v5710 ^ v5708)
   t30 = (v5712 * v5708)
   t31 = (v5723 >> 0x3c)
   t32 = (v5732 >> 0x20)
   t33 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
   t34 = (v5701 | v5634)
   t35 = (v5741 ^ v5719)
   t36 = (v5755 * v5708)
   t37 = (v5762 ^ v5621)
   t38 = (v5773 ^ v5766)
   t39 = (v5775 | v5748)
   t40 = concat(0x0, ((v5848 == 1) ? 0x1 : 0x0))
   t41 = (v5863 ^ v5861)
   t42 = (v5865 * v5861)
   t43 = (v5876 >> 0x3c)
   t44 = (v5885 >> 0x20)
   t45 = (v5887 >> (zext<64>(extract<7:0>(v5878)) & 0x3f))
   t46 = (v5894 ^ v5872)
   t47 = (v5901 * v5861)
   t48 = (v5908 ^ v5621)
   t49 = (v5919 - v5066)
   t50 = (v5953 + v5945)
   t51 = (v5993 - v5991)
   t52 = (v6043 - v5991)
   t53 = (v6045 - v6037)
   t54 = (v5995 - v6037)
   t55 = (v6037 + v5991)
   t56 = (v6131 - v6041)
   t57 = (v6133 + v6124)
   t58 = (v6149 - v6041)
   t59 = (v6141 - v6161)
   t60 = (v6173 + v6165)
   t61 = (v6161 + v6041)
   t62 = concat(extract<63:8>(v6205), 0xac)
   t63 = concat(extract<63:8>(v6151), 0x0)
   t64 = concat(extract<63:8>(v6227), 0x1)
   t65 = concat(extract<63:8>(v6227), 0x0)
   t66 = (v6477 - v6470)
   t67 = (v6487 + v6479)
   t68 = (v6499 + v6543)
   t69 = -(v6568)
   t70 = (v6578 + v6568)
   t71 = (v6818 & v6429)
   t72 = (v6822 + v6822)
   t73 = (v6810 + v6429)
   t74 = (v6839 - v6829)
   t75 = (v6866 - v6859)
   t76 = (v6868 + v6876)
   t77 = (v6847 & v6890)
   t78 = (v6915 >> 0x27)
   t79 = (v6820 >> 0x26)
   t80 = zext<?>(v6980)
   t81 = zext<?>(v6996)
   t82 = (v6849 & v6890)
   t83 = zext<?>(v7020)
   t84 = (v7021 << 0x27)
   t85 = (v7029 | v7005)
   t86 = (v7043 & v7036)
   t87 = (v7036 >> 0x23)
   t88 = (v7059 * v7052)
   t89 = (v7065 * v7045)
   t90 = (v7067 + v7061)
   t91 = (v6859 + v6886)
   t92 = (v7071 - v7079)
   t93 = (v7087 + v7095)
   t94 = (v6878 - v6886)
   t95 = (v7135 + v7127)
   t96 = (v5912 - v7245)
   t97 = (v7295 + v7287)
   t98 = zext<?>(v7721)
   t99 = zext<?>(v7932)
  t100 = zext<?>(v7963)
  t101 = zext<?>(v7994)
  t102 = zext<?>(v8325)
  t103 = zext<?>(v8416)
  t104 = (v11120 - v11113)
  t105 = (v11130 + v11122)
  t106 = (v11195 - v11182)
  t107 = (v11211 + v11203)
  t108 = (v11132 - v11182)
  t109 = (v11182 + v11113)
  t110 = (v11259 + v11251)
  t111 = (v11285 * v11281)
  t112 = (v11299 * v11283)
  t113 = (v11305 * v11283)
  t114 = (v11301 + v11316)
  t115 = (v11312 - v11316)
  t116 = (v11361 + v11320)
  t117 = concat(extract<63:8>(v11283), 0x0)
  t118 = concat(extract<63:8>(v11365), 0x1)
  t119 = concat(extract<63:8>(v11365), 0x0)
  t120 = (v11503 - v11501)
  t121 = (v11505 - v11494)
  t122 = (v11521 + v11513)
  t123 = (v11552 + v11538)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2054)
  t139 = extract<55:48>(v2054)
  t140 = extract<47:40>(v2054)
  t141 = extract<39:32>(v2054)
  t142 = extract<31:24>(v2054)
  t143 = extract<23:16>(v2054)
  t144 = extract<15:8>(v2054)
  t145 = extract<63:56>(v2058)
  t146 = extract<55:48>(v2058)
  t147 = extract<47:40>(v2058)
  t148 = extract<39:32>(v2058)
  t149 = extract<31:24>(v2058)
  t150 = extract<23:16>(v2058)
  t151 = extract<15:8>(v2058)
  t152 = extract<63:56>(v2056)
  t153 = extract<55:48>(v2056)
  t154 = extract<47:40>(v2056)
  t155 = extract<39:32>(v2056)
  t156 = extract<31:24>(v2056)
  t157 = extract<23:16>(v2056)
  t158 = extract<15:8>(v2056)
  t159 = extract<63:56>(v2051)
  t160 = extract<55:48>(v2051)
  t161 = extract<47:40>(v2051)
  t162 = extract<39:32>(v2051)
  t163 = extract<31:24>(v2051)
  t164 = extract<23:16>(v2051)
  t165 = extract<15:8>(v2051)
  t166 = extract<63:56>(v2053)
  t167 = extract<55:48>(v2053)
  t168 = extract<47:40>(v2053)
  t169 = extract<39:32>(v2053)
  t170 = extract<31:24>(v2053)
  t171 = extract<23:16>(v2053)
  t172 = extract<15:8>(v2053)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v2403)
  t188 = extract<55:48>(v2403)
  t189 = extract<47:40>(v2403)
  t190 = extract<39:32>(v2403)
  t191 = extract<31:24>(v2403)
  t192 = extract<23:16>(v2403)
  t193 = extract<15:8>(v2403)
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v3063)
  t209 = extract<55:48>(v3063)
  t210 = extract<47:40>(v3063)
  t211 = extract<39:32>(v3063)
  t212 = extract<31:24>(v3063)
  t213 = extract<23:16>(v3063)
  t214 = extract<15:8>(v3063)
  t215 = extract<63:56>(v3076)
  t216 = extract<55:48>(v3076)
  t217 = extract<47:40>(v3076)
  t218 = extract<39:32>(v3076)
  t219 = extract<31:24>(v3076)
  t220 = extract<23:16>(v3076)
  t221 = extract<15:8>(v3076)
  t222 = extract<63:56>(v3102)
  t223 = extract<55:48>(v3102)
  t224 = extract<47:40>(v3102)
  t225 = extract<39:32>(v3102)
  t226 = extract<31:24>(v3102)
  t227 = extract<23:16>(v3102)
  t228 = extract<15:8>(v3102)
  t229 = extract<63:56>(v3115)
  t230 = extract<55:48>(v3115)
  t231 = extract<47:40>(v3115)
  t232 = extract<39:32>(v3115)
  t233 = extract<31:24>(v3115)
  t234 = extract<23:16>(v3115)
  t235 = extract<15:8>(v3115)
  t236 = extract<63:56>(v3128)
  t237 = extract<55:48>(v3128)
  t238 = extract<47:40>(v3128)
  t239 = extract<39:32>(v3128)
  t240 = extract<31:24>(v3128)
  t241 = extract<23:16>(v3128)
  t242 = extract<15:8>(v3128)
  t243 = extract<63:56>(v3154)
  t244 = extract<55:48>(v3154)
  t245 = extract<47:40>(v3154)
  t246 = extract<39:32>(v3154)
  t247 = extract<31:24>(v3154)
  t248 = extract<23:16>(v3154)
  t249 = extract<15:8>(v3154)
  t250 = extract<63:56>(v3167)
  t251 = extract<55:48>(v3167)
  t252 = extract<47:40>(v3167)
  t253 = extract<39:32>(v3167)
  t254 = extract<31:24>(v3167)
  t255 = extract<23:16>(v3167)
  t256 = extract<15:8>(v3167)
  t257 = extract<63:56>(v3180)
  t258 = extract<55:48>(v3180)
  t259 = extract<47:40>(v3180)
  t260 = extract<39:32>(v3180)
  t261 = extract<31:24>(v3180)
  t262 = extract<23:16>(v3180)
  t263 = extract<15:8>(v3180)
  t264 = extract<63:56>(v3193)
  t265 = extract<55:48>(v3193)
  t266 = extract<47:40>(v3193)
  t267 = extract<39:32>(v3193)
  t268 = extract<31:24>(v3193)
  t269 = extract<23:16>(v3193)
  t270 = extract<15:8>(v3193)
  t271 = extract<63:56>(v3206)
  t272 = extract<55:48>(v3206)
  t273 = extract<47:40>(v3206)
  t274 = extract<39:32>(v3206)
  t275 = extract<31:24>(v3206)
  t276 = extract<23:16>(v3206)
  t277 = extract<15:8>(v3206)
  t278 = extract<63:56>(v3970)
  t279 = extract<55:48>(v3970)
  t280 = extract<47:40>(v3970)
  t281 = extract<39:32>(v3970)
  t282 = extract<31:24>(v3970)
  t283 = extract<23:16>(v3970)
  t284 = extract<15:8>(v3970)
  t285 = extract<31:0>(v3966)
  t286 = (v4043 & 0x5ce06669)
  t287 = extract<63:56>(v4047)
  t288 = extract<55:48>(v4047)
  t289 = extract<47:40>(v4047)
  t290 = extract<39:32>(v4047)
  t291 = extract<31:24>(v4046)
  t292 = extract<23:16>(v4046)
  t293 = extract<15:8>(v4046)
  t294 = extract<63:56>(v6103)
  t295 = extract<55:48>(v6103)
  t296 = extract<47:40>(v6103)
  t297 = extract<39:32>(v6103)
  t298 = extract<31:24>(v6103)
  t299 = extract<23:16>(v6103)
  t300 = extract<15:8>(v6103)
  t301 = extract<63:56>(v6302)
  t302 = extract<55:48>(v6302)
  t303 = extract<47:40>(v6302)
  t304 = extract<39:32>(v6302)
  t305 = extract<31:24>(v6302)
  t306 = extract<23:16>(v6302)
  t307 = extract<15:8>(v6302)
  t308 = extract<63:56>(v6227)
  t309 = extract<55:48>(v6227)
  t310 = extract<47:40>(v6227)
  t311 = extract<39:32>(v6227)
  t312 = extract<31:24>(v6227)
  t313 = extract<23:16>(v6227)
  t314 = extract<15:8>(v6227)
  t315 = extract<63:56>(v6547)
  t316 = extract<55:48>(v6547)
  t317 = extract<47:40>(v6547)
  t318 = extract<39:32>(v6547)
  t319 = extract<31:24>(v6547)
  t320 = extract<23:16>(v6547)
  t321 = extract<15:8>(v6547)
  t322 = extract<63:56>(v6582)
  t323 = extract<55:48>(v6582)
  t324 = extract<47:40>(v6582)
  t325 = extract<39:32>(v6582)
  t326 = extract<31:24>(v6582)
  t327 = extract<23:16>(v6582)
  t328 = extract<15:8>(v6582)
  t329 = (0x1208101 & extract<31:0>(v6933))
  t330 = (v6908 - v6901)
  t331 = ((0x904080 + extract<31:0>(v6917)) + zext<?>(v6990))
  t332 = (v6908 - v7005)
  t333 = (v6996 - (v6980 + zext<?>(v7014)))
  t334 = extract<63:56>(v7151)
  t335 = extract<55:48>(v7151)
  t336 = extract<47:40>(v7151)
  t337 = extract<39:32>(v7151)
  t338 = extract<31:24>(v7151)
  t339 = extract<23:16>(v7151)
  t340 = extract<15:8>(v7151)
  t341 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7160, v7161, v7162, v7163, v7164, v7165, v7166, v7167)
  t342 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t343 = concat(v6626, v6627, v6628, v6629, v6630, v6631, v6632, v6633, v6591, v6592, v6593, v6594, v6595, v6596, v6597, v6598)
  t344 = concat(v6556, v6557, v6558, v6559, v6560, v6561, v6562, v6563, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t345 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v6316, v6317, v6318, v6319, v6320, v6321, v6322, v6323)
  t346 = concat(v6305, v6306, v6307, v6308, v6309, v6310, v6311, v6312, v6292, v6293, v6294, v6295, v6296, v6297, v6298, v6299)
  t347 = extract<63:56>(v7631)
  t348 = extract<55:48>(v7631)
  t349 = extract<47:40>(v7631)
  t350 = extract<39:32>(v7631)
  t351 = extract<31:24>(v7631)
  t352 = extract<23:16>(v7631)
  t353 = extract<15:8>(v7631)
  t354 = extract<63:56>(v8566)
  t355 = extract<55:48>(v8566)
  t356 = extract<47:40>(v8566)
  t357 = extract<39:32>(v8566)
  t358 = extract<31:24>(v8566)
  t359 = extract<23:16>(v8566)
  t360 = extract<15:8>(v8566)
  t361 = extract<63:56>(v8773)
  t362 = extract<55:48>(v8773)
  t363 = extract<47:40>(v8773)
  t364 = extract<39:32>(v8773)
  t365 = extract<31:24>(v8773)
  t366 = extract<23:16>(v8773)
  t367 = extract<15:8>(v8773)
  t368 = extract<63:56>(v8786)
  t369 = extract<55:48>(v8786)
  t370 = extract<47:40>(v8786)
  t371 = extract<39:32>(v8786)
  t372 = extract<31:24>(v8786)
  t373 = extract<23:16>(v8786)
  t374 = extract<15:8>(v8786)
  t375 = extract<63:56>(v8801)
  t376 = extract<55:48>(v8801)
  t377 = extract<47:40>(v8801)
  t378 = extract<39:32>(v8801)
  t379 = extract<31:24>(v8801)
  t380 = extract<23:16>(v8801)
  t381 = extract<15:8>(v8801)
  t382 = extract<63:56>(v11273)
  t383 = extract<55:48>(v11273)
  t384 = extract<47:40>(v11273)
  t385 = extract<39:32>(v11273)
  t386 = extract<31:24>(v11273)
  t387 = extract<23:16>(v11273)
  t388 = extract<15:8>(v11273)
  t389 = extract<63:56>(v11365)
  t390 = extract<55:48>(v11365)
  t391 = extract<47:40>(v11365)
  t392 = extract<39:32>(v11365)
  t393 = extract<31:24>(v11365)
  t394 = extract<23:16>(v11365)
  t395 = extract<15:8>(v11365)
  t396 = extract<63:56>(v11560)
  t397 = extract<55:48>(v11560)
  t398 = extract<47:40>(v11560)
  t399 = extract<39:32>(v11560)
  t400 = extract<31:24>(v11560)
  t401 = extract<23:16>(v11560)
  t402 = extract<15:8>(v11560)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140131e33: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408b4566: mov rbp, rsp
    rbp = v2770;

    // 0x1408b4570: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1408b4578: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x1408b4580: mov r11, r12
    r11 = v2673;

    // 0x1408b4583: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1408b45dc: imul r8, r12
    r8 = v2863;

    // 0x1408b45fb: mov rcx, rdx
    rcx = v2894;

    // 0x1408b4601: mov r9, rcx
    r9 = v2898;

    // 0x1408b4625: add rdi, r10
    rdi = v2957;

    // 0x1408b4662: mov r8, qword ptr [r11]
    r8 = v2710;

    // 0x1408b4669: imul r10, r12
    r10 = v3009;

    // 0x1408b4677: mov r8, qword ptr [r11 + 8]
    r8 = v2048;

    // 0x1408b467f: mov r8, qword ptr [r11 + 0x30]
    r8 = v2050;

    // 0x1408b4692: mov r8, qword ptr [r11 + 0x50]
    r8 = v2054;

    // 0x1408b469d: mov r8, qword ptr [r11 + 0x88]
    r8 = v2058;

    // 0x1408b46ab: mov r8, qword ptr [r11 + 0xe8]
    r8 = v2051;

    // 0x1408b46b9: mov r8, qword ptr [r11 + 0xf0]
    r8 = v2406;

    // 0x1408b46c4: mov r8, qword ptr [r11 + 0xf8]
    r8 = v2053;

    // 0x1408b46d2: mov r8, qword ptr [r11 + 0x120]
    r8 = v2057;

    // 0x1408b46e0: mov r8, qword ptr [r11 + 0x150]
    r8 = v2403;

    // 0x1408b46ee: mov r8, qword ptr [r11 + 0x158]
    r8 = v2059;

    // 0x1408b46f9: mov r8, qword ptr [r11 + 0x170]
    r8 = v2049;

    // 0x1408b4722: mov rdi, rcx
    rdi = v2898;

    // 0x1408b4742: add r8, r9
    r8 = v3274;

    // 0x1408b4767: mov r9, rcx
    r9 = v2898;

    // 0x1408b4781: add r8, r10
    r8 = v3338;

    // 0x1408b47a6: mov r9, rcx
    r9 = v2898;

    // 0x1408b47c0: add r8, r10
    r8 = v3402;

    // 0x1408b47e5: mov r9, rcx
    r9 = v2898;

    // 0x1408b47ff: add r8, r10
    r8 = v3466;

    // 0x1408b481d: mov r9, rcx
    r9 = v2898;

    // 0x1408b4837: add r8, r10
    r8 = v3519;

    // 0x1408b485c: mov r9, rcx
    r9 = v2898;

    // 0x1408b4876: add r8, r10
    r8 = v3583;

    // 0x1408b489b: mov r9, rcx
    r9 = v2898;

    // 0x1408b48b5: add r8, r10
    r8 = v3647;

    // 0x1408b4924: mov rdi, r13
    rdi = v2794;

    // 0x1408b4930: sub rdi, r9
    rdi = v3780;

    // 0x1408b4943: add r8, r9
    r8 = v3806;

    // 0x1408b494a: add r8, rcx
    r8 = v3814;

    // 0x1408b49cb: mov rax, qword ptr [rbp - 0x10]
    rax = v3193;

    // 0x1408b49cf: mov r8, rax
    r8 = v3966;

    // 0x1408b49d2: shr r8, cl
    r8 = t1;

    // 0x1408b4a0c: mov r8d, eax
    r8 = t2;

    // 0x1408b4a0f: and r8d, ecx
    r8 = t3;

    // 0x1408b4aa0: mov rax, qword ptr [rbp - 0x20]
    rax = v3089;

    // 0x1408b4aa4: mov rsi, rax
    rsi = v4206;

    // 0x1408b4aae: mov rcx, rsi
    rcx = v4217;

    // 0x1408b4ab5: mov rdi, rsi
    rdi = v4217;

    // 0x1408b4ac2: mov r10, rdi
    r10 = v4246;

    // 0x1408b4acf: mov r8, rax
    r8 = v4206;

    // 0x1408b4ad9: mov rcx, r8
    rcx = v4266;

    // 0x1408b4ae0: mov rsi, r8
    rsi = v4266;

    // 0x1408b4aff: mov rdi, rax
    rdi = v4206;

    // 0x1408b4b09: mov rcx, rdi
    rcx = v4321;

    // 0x1408b4b10: mov r9, rdi
    r9 = v4321;

    // 0x1408b4b3b: mov rdi, rax
    rdi = v4206;

    // 0x1408b4b45: mov rcx, rdi
    rcx = v4388;

    // 0x1408b4b4c: mov r9, rdi
    r9 = v4388;

    // 0x1408b4b97: mov r9, rax
    r9 = v4206;

    // 0x1408b4ba1: mov rcx, r9
    rcx = v4499;

    // 0x1408b4ba8: mov r10, r9
    r10 = v4499;

    // 0x1408b4bd3: mov r14, rax
    r14 = v4560;

    // 0x1408b4be4: mov rsi, rbx
    rsi = v3484;

    // 0x1408b4be7: xor rsi, r8
    rsi = v4580;

    // 0x1408b4bee: mov rcx, rsi
    rcx = v4591;

    // 0x1408b4bf5: mov rdi, rsi
    rdi = v4591;

    // 0x1408b4c0c: mov r10, rbx
    r10 = v3484;

    // 0x1408b4c0f: xor r10, r9
    r10 = v4627;

    // 0x1408b4c16: mov rcx, r10
    rcx = v4638;

    // 0x1408b4c1d: mov rsi, r10
    rsi = v4638;

    // 0x1408b4c3f: mov r9, rbx
    r9 = v3484;

    // 0x1408b4c42: mov r13, rbx
    r13 = v3484;

    // 0x1408b4c45: xor r9, r8
    r9 = v4689;

    // 0x1408b4c4c: mov rcx, r9
    rcx = v4702;

    // 0x1408b4c53: mov r10, r9
    r10 = v4702;

    // 0x1408b4c5a: shr r10, cl
    r10 = v4717;

    // 0x1408b4c6a: mov rcx, rax
    rcx = v4733;

    // 0x1408b4caa: sub r8, rdx
    r8 = v4815;

    // 0x1408b4cad: imul r8, rax
    r8 = v4817;

    // 0x1408b4cc1: mov r9, r13
    r9 = v4693;

    // 0x1408b4ccb: xor r9, rdi
    r9 = v4838;

    // 0x1408b4cd2: mov rcx, r9
    rcx = v4860;

    // 0x1408b4cd9: mov r10, r9
    r10 = v4860;

    // 0x1408b4d09: mov r10, rax
    r10 = v4941;

    // 0x1408b4d16: mov r9, r13
    r9 = v4693;

    // 0x1408b4d19: xor r9, rdi
    r9 = v4945;

    // 0x1408b4d20: mov rcx, r9
    rcx = v4956;

    // 0x1408b4d27: mov rbx, r9
    rbx = v4956;

    // 0x1408b4d4d: add r8, rdx
    r8 = v4825;

    // 0x1408b4d50: mov rax, rbx
    rax = v5016;

    // 0x1408b4d67: add r14, r8
    r14 = v5034;

    // 0x1408b4d74: mov rax, qword ptr [rbp - 0x38]
    rax = v3141;

    // 0x1408b4d78: mov rdi, rax
    rdi = v5076;

    // 0x1408b4d7b: xor rdi, rdx
    rdi = v5074;

    // 0x1408b4d82: mov rcx, rdi
    rcx = v5087;

    // 0x1408b4d89: mov rsi, rdi
    rsi = v5087;

    // 0x1408b4d9d: mov r10, rax
    r10 = v5076;

    // 0x1408b4da0: mov r9, rax
    r9 = v5076;

    // 0x1408b4da3: xor r10, r8
    r10 = v5116;

    // 0x1408b4daa: mov rcx, r10
    rcx = v5129;

    // 0x1408b4db1: mov rax, r10
    rax = v5129;

    // 0x1408b4de3: mov rdi, r9
    rdi = v5120;

    // 0x1408b4de6: xor rdi, rsi
    rdi = v5196;

    // 0x1408b4ded: mov rcx, rdi
    rcx = v5207;

    // 0x1408b4df4: mov r8, rdi
    r8 = v5207;

    // 0x1408b4e25: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2892;

    // 0x1408b4e57: mov rdi, r9
    rdi = v5120;

    // 0x1408b4e5a: xor rdi, rsi
    rdi = v5341;

    // 0x1408b4e61: mov rcx, rdi
    rcx = v5352;

    // 0x1408b4e68: mov r8, rdi
    r8 = v5352;

    // 0x1408b4e97: mov rbx, rsi
    rbx = v5415;

    // 0x1408b4ea4: mov rsi, r9
    rsi = v5120;

    // 0x1408b4ea7: xor rsi, rdx
    rsi = v5424;

    // 0x1408b4eae: mov rcx, rsi
    rcx = v5435;

    // 0x1408b4eb5: mov rdi, rsi
    rdi = v5435;

    // 0x1408b4ed0: mov rax, rdi
    rax = v5475;

    // 0x1408b4ed6: sub rax, r10
    rax = v5495;

    // 0x1408b4ef0: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3102;

    // 0x1408b4ef7: mov rdi, r12
    rdi = v5523;

    // 0x1408b4efa: xor rdi, r9
    rdi = t4;

    // 0x1408b4efd: imul rdi, r9
    rdi = t5;

    // 0x1408b4f01: mov rcx, rdi
    rcx = v5534;

    // 0x1408b4f04: shr rcx, 0x3c
    rcx = t6;

    // 0x1408b4f08: mov rsi, rdi
    rsi = v5534;

    // 0x1408b4f0b: shr rsi, 0x20
    rsi = t7;

    // 0x1408b4f0f: shr rsi, cl
    rsi = t8;

    // 0x1408b4f1c: mov rax, r12
    rax = v5523;

    // 0x1408b4f1f: xor rax, r15
    rax = t9;

    // 0x1408b4f22: imul rax, r15
    rax = t10;

    // 0x1408b4f26: mov rcx, rax
    rcx = v5574;

    // 0x1408b4f29: shr rcx, 0x3c
    rcx = t11;

    // 0x1408b4f2d: mov rdx, rax
    rdx = v5574;

    // 0x1408b4f30: shr rdx, 0x20
    rdx = t12;

    // 0x1408b4f34: shr rdx, cl
    rdx = t13;

    // 0x1408b4f37: xor rsi, rdi
    rsi = t14;

    // 0x1408b4f3a: imul rsi, r9
    rsi = t15;

    // 0x1408b4f3e: xor rdx, rax
    rdx = t16;

    // 0x1408b4f41: imul rdx, r15
    rdx = t17;

    // 0x1408b4f45: xor rsi, rdx
    rsi = t18;

    // 0x1408b4f52: xor rax, rsi
    rax = t19;

    // 0x1408b4f5f: mov rdi, r12
    rdi = v5523;

    // 0x1408b4f62: xor rdi, rsi
    rdi = t20;

    // 0x1408b4f65: imul rdi, rsi
    rdi = t21;

    // 0x1408b4f69: mov rcx, rdi
    rcx = v5652;

    // 0x1408b4f6c: shr rcx, 0x3c
    rcx = t22;

    // 0x1408b4f70: mov r9, rdi
    r9 = v5652;

    // 0x1408b4f73: shr r9, 0x20
    r9 = t23;

    // 0x1408b4f77: shr r9, cl
    r9 = t24;

    // 0x1408b4f7a: xor r9, rdi
    r9 = t25;

    // 0x1408b4f7d: imul r9, rsi
    r9 = t26;

    // 0x1408b4f81: xor r9, rdx
    r9 = t27;

    // 0x1408b4f8e: xor rsi, r9
    rsi = t28;

    // 0x1408b4f9b: mov r9, r12
    r9 = v5523;

    // 0x1408b4f9e: xor r9, rdi
    r9 = t29;

    // 0x1408b4fa1: imul r9, rdi
    r9 = t30;

    // 0x1408b4fa5: mov rcx, r9
    rcx = v5719;

    // 0x1408b4fa8: shr rcx, 0x3c
    rcx = t31;

    // 0x1408b4fac: mov r15, r9
    r15 = v5719;

    // 0x1408b4faf: shr r15, 0x20
    r15 = t32;

    // 0x1408b4fb3: shr r15, cl
    r15 = t33;

    // 0x1408b4fb6: or rsi, rax
    rsi = t34;

    // 0x1408b4fb9: xor r15, r9
    r15 = t35;

    // 0x1408b4fbc: imul r15, rdi
    r15 = t36;

    // 0x1408b4fc0: xor r15, rdx
    r15 = t37;

    // 0x1408b4fcd: xor rcx, r15
    rcx = t38;

    // 0x1408b4fe3: add rdi, r14
    rdi = v5066;

    // 0x1408b4fff: or rcx, rsi
    rcx = t39;

    // 0x1408b5008: sete r13b
    r13 = t40;

    // 0x1408b5019: mov r9, r12
    r9 = v5523;

    // 0x1408b501c: xor r9, rsi
    r9 = t41;

    // 0x1408b501f: imul r9, rsi
    r9 = t42;

    // 0x1408b5023: mov rcx, r9
    rcx = v5872;

    // 0x1408b5026: shr rcx, 0x3c
    rcx = t43;

    // 0x1408b502a: mov r11, r9
    r11 = v5872;

    // 0x1408b502d: shr r11, 0x20
    r11 = t44;

    // 0x1408b5031: shr r11, cl
    r11 = t45;

    // 0x1408b5034: xor r11, r9
    r11 = t46;

    // 0x1408b5037: imul r11, rsi
    r11 = t47;

    // 0x1408b503b: xor r11, rdx
    r11 = t48;

    // 0x1408b503e: mov rcx, r11
    rcx = v5912;

    // 0x1408b5041: sub rcx, r14
    rcx = t49;

    // 0x1408b5044: sub rcx, r10
    rcx = v5921;

    // 0x1408b5047: sub rcx, r8
    rcx = v5929;

    // 0x1408b504a: sub rcx, rax
    rcx = v5937;

    // 0x1408b5057: add rdx, rcx
    rdx = t50;

    // 0x1408b505e: add rdi, rax
    rdi = v5963;

    // 0x1408b5065: add rdi, rdx
    rdi = v5971;

    // 0x1408b5068: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3193;

    // 0x1408b506c: mov r9, qword ptr [rbp - 0x30]
    r9 = v3063;

    // 0x1408b5070: sub r9, rsi
    r9 = t51;

    // 0x1408b5073: mov rax, rbx
    rax = v5422;

    // 0x1408b5076: or rax, qword ptr [rbp - 0x40]
    rax = v5308;

    // 0x1408b507a: mov r15, qword ptr [rbp - 0x58]
    r15 = v4560;

    // 0x1408b507e: or r15, qword ptr [rbp - 0x50]
    r15 = v4797;

    // 0x1408b5082: or r15, rax
    r15 = v6014;

    // 0x1408b5085: or r15, qword ptr [rbp - 0x48]
    r15 = v6021;

    // 0x1408b5089: mov rcx, r15
    rcx = v6028;

    // 0x1408b508c: imul rcx, r9
    rcx = v5995;

    // 0x1408b5090: mov r8, r12
    r8 = v5523;

    // 0x1408b5093: mov rdx, r12
    rdx = v5523;

    // 0x1408b5096: sub rdx, rsi
    rdx = t52;

    // 0x1408b5099: sub rdx, rcx
    rdx = t53;

    // 0x1408b509c: sub r9, rcx
    r9 = t54;

    // 0x1408b509f: add rcx, rsi
    rcx = t55;

    // 0x1408b50a2: mov r10, qword ptr [rbp - 0x18]
    r10 = v5826;

    // 0x1408b50aa: add rcx, rdx
    rcx = v6069;

    // 0x1408b50ad: sub r9, rdx
    r9 = v6061;

    // 0x1408b50b4: add r9, rcx
    r9 = v6083;

    // 0x1408b50c9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2794;

    // 0x1408b50cd: sub rdx, r8
    rdx = t56;

    // 0x1408b50d0: add rdx, rcx
    rdx = t57;

    // 0x1408b50d3: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3076;

    // 0x1408b50da: sub rbx, r8
    rbx = t58;

    // 0x1408b50dd: mov rcx, r15
    rcx = v6028;

    // 0x1408b50e0: imul rcx, rbx
    rcx = v6151;

    // 0x1408b50e4: sub rdx, rcx
    rdx = t59;

    // 0x1408b50f1: add rsi, rdx
    rsi = t60;

    // 0x1408b50f4: mov rdx, rbx
    rdx = v6151;

    // 0x1408b50fa: add rcx, r8
    rcx = t61;

    // 0x1408b5101: add rcx, rsi
    rcx = v6193;

    // 0x1408b5104: sub rdx, rsi
    rdx = v6185;

    // 0x1408b510b: mov r9, r13
    r9 = v5854;

    // 0x1408b510e: add rdx, rcx
    rdx = v6205;

    // 0x1408b5111: mov r12, qword ptr [rbp - 0x88]
    r12 = v4923;

    // 0x1408b511f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3537;

    // 0x1408b5126: mov r14, qword ptr [rbp - 0x20]
    r14 = v3089;

    // 0x1408b512a: sub r14, rsi
    r14 = v6246;

    // 0x1408b512d: mov cl, byte ptr [rbp - 1]
    rcx = t62;

    // 0x1408b5130: mov bl, byte ptr [rbp - 3]
    rbx = t63;

    // 0x1408b5133: or cl, bl
    rcx = t62;

    // 0x1408b5152: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2796;

    // 0x1408b515d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6103;

    // 0x1408b516b: setne dl
    rdx = t64;

    // 0x1408b516e: or dl, bl
    rdx = t64;

    // 0x1408b5170: and dl, cl
    rdx = t65;

    // 0x1408b5172: mov r13, r10
    r13 = v6077;

    // 0x1408b5175: mov rdi, r10
    rdi = v6077;

    // 0x1408b5178: or rdi, r9
    rdi = v6225;

    // 0x1408b517b: or rdi, rax
    rdi = v6005;

    // 0x1408b5181: or rdi, rdx
    rdi = v6360;

    // 0x1408b5184: mov rcx, r14
    rcx = v6248;

    // 0x1408b518b: add rcx, rsi
    rcx = v6244;

    // 0x1408b5193: mov rcx, r8
    rcx = v6041;

    // 0x1408b5196: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3665;

    // 0x1408b519d: sub rcx, rsi
    rcx = v6394;

    // 0x1408b51a4: add rcx, rsi
    rcx = v6396;

    // 0x1408b51ac: mov r8, qword ptr [rbp - 0x100]
    r8 = v3115;

    // 0x1408b51b3: mov rcx, r8
    rcx = v6429;

    // 0x1408b51b6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4693;

    // 0x1408b51bd: sub rcx, rsi
    rcx = v6431;

    // 0x1408b51c4: add rcx, rsi
    rcx = v6433;

    // 0x1408b51d9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2798;

    // 0x1408b51e0: mov r10, qword ptr [rbp - 0x118]
    r10 = v3128;

    // 0x1408b51e7: sub r10, rcx
    r10 = t66;

    // 0x1408b51f4: add rsi, r10
    rsi = t67;

    // 0x1408b5214: or rcx, r9
    rcx = v6518;

    // 0x1408b5217: imul rsi, rcx
    rsi = v6489;

    // 0x1408b521b: add r10, rsi
    r10 = t68;

    // 0x1408b5226: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3141;

    // 0x1408b522a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4047;

    // 0x1408b5231: sub rsi, r10
    rsi = t69;

    // 0x1408b5234: imul rsi, rcx
    rsi = v6570;

    // 0x1408b5238: add rsi, r10
    rsi = t70;

    // 0x1408b5243: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3154;

    // 0x1408b524a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3601;

    // 0x1408b5251: sub rcx, rsi
    rcx = v6601;

    // 0x1408b5258: add rcx, rsi
    rcx = v6603;

    // 0x1408b5263: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3167;

    // 0x1408b526a: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3356;

    // 0x1408b5271: sub rcx, rsi
    rcx = v6636;

    // 0x1408b5278: add rcx, rsi
    rcx = v6638;

    // 0x1408b5283: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3180;

    // 0x1408b528a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3292;

    // 0x1408b5291: sub rcx, rsi
    rcx = v6671;

    // 0x1408b5298: add rcx, rsi
    rcx = v6673;

    // 0x1408b52a3: or rax, rdx
    rax = v6360;

    // 0x1408b52a6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3193;

    // 0x1408b52aa: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3420;

    // 0x1408b52b1: sub rdx, rcx
    rdx = v6713;

    // 0x1408b52b8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3970;

    // 0x1408b52bf: sub rsi, rcx
    rsi = v6729;

    // 0x1408b52c2: add rcx, rax
    rcx = v6725;

    // 0x1408b52c5: sub rsi, rax
    rsi = v6731;

    // 0x1408b52c8: sub rdx, rax
    rdx = v6717;

    // 0x1408b52cf: add rcx, rsi
    rcx = v6763;

    // 0x1408b52d2: sub rdx, rsi
    rdx = v6755;

    // 0x1408b52d9: add rdx, rcx
    rdx = v6767;

    // 0x1408b52ea: mov r10, qword ptr [rbp - 0x60]
    r10 = v3836;

    // 0x1408b52ee: add rdi, r10
    rdi = v6806;

    // 0x1408b52f1: mov rax, rdi
    rax = v6810;

    // 0x1408b52f4: mov rsi, r8
    rsi = v6429;

    // 0x1408b52f7: and rax, r8
    rax = t71;

    // 0x1408b52fa: add rax, rax
    rax = t72;

    // 0x1408b52fd: mov rcx, rdi
    rcx = v6810;

    // 0x1408b5300: add rdi, r8
    rdi = t73;

    // 0x1408b5303: mov r9, rdi
    r9 = v6839;

    // 0x1408b5306: sub rdi, rax
    rdi = t74;

    // 0x1408b5316: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3206;

    // 0x1408b531d: sub rdx, r8
    rdx = t75;

    // 0x1408b532a: add rdx, rax
    rdx = t76;

    // 0x1408b532d: imul r15, rdx
    r15 = v6878;

    // 0x1408b533b: mov r14, r10
    r14 = v6808;

    // 0x1408b5344: and r9, rbx
    r9 = t77;

    // 0x1408b5347: mov r13, rsi
    r13 = v6820;

    // 0x1408b534a: shr r13, 0x27
    r13 = t78;

    // 0x1408b534e: mov rax, r10
    rax = v6808;

    // 0x1408b5355: shr rsi, 0x26
    rsi = t79;

    // 0x1408b5359: mov r10, rcx
    r10 = v6901;

    // 0x1408b5368: mov r14, qword ptr [rbp - 0x10]
    r14 = v6787;

    // 0x1408b5378: and r10d, esi
    r10 = t80;

    // 0x1408b537e: adc eax, r13d
    rax = t81;

    // 0x1408b5381: and rdi, rbx
    rdi = t82;

    // 0x1408b5387: sbb eax, r10d
    rax = t83;

    // 0x1408b538a: shl rax, 0x27
    rax = t84;

    // 0x1408b538e: or rax, rdi
    rax = t85;

    // 0x1408b539b: and rcx, rax
    rcx = t86;

    // 0x1408b539e: shr rax, 0x23
    rax = t87;

    // 0x1408b53ac: imul rsi, rax
    rsi = t88;

    // 0x1408b53ba: imul rax, rcx
    rax = t89;

    // 0x1408b53be: add rax, rsi
    rax = t90;

    // 0x1408b53c1: add r8, r15
    r8 = t91;

    // 0x1408b53c4: sub rax, r8
    rax = t92;

    // 0x1408b53d1: add rax, rcx
    rax = t93;

    // 0x1408b53d4: sub rdx, r15
    rdx = t94;

    // 0x1408b53d7: mov r13, qword ptr [rbp - 0x18]
    r13 = v5826;

    // 0x1408b53df: sub rdx, rax
    rdx = v7105;

    // 0x1408b53e2: add rax, r8
    rax = v7079;

    // 0x1408b53ef: add rcx, rax
    rcx = t95;

    // 0x1408b53f2: mov r15, qword ptr [rbp - 0x78]
    r15 = v6225;

    // 0x1408b53fa: add rcx, rdx
    rcx = v7137;

    // 0x1408b5405: mov r8, qword ptr [rbp - 0x70]
    r8 = v3027;

    // 0x1408b5409: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4444;

    // 0x1408b5414: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3836;

    // 0x1408b5428: mov r10, qword ptr [rbp - 0x50]
    r10 = v4797;

    // 0x1408b542c: mov r9, qword ptr [rbp - 0x48]
    r9 = v4987;

    // 0x1408b5430: or r10, r9
    r10 = v7196;

    // 0x1408b5433: imul rax, r10
    rax = v7188;

    // 0x1408b5447: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5308;

    // 0x1408b544f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5475;

    // 0x1408b5459: mov rdi, rsi
    rdi = v7211;

    // 0x1408b545c: sub r14, rcx
    r14 = v7237;

    // 0x1408b546c: sub r11, rdi
    r11 = t96;

    // 0x1408b546f: mov r14, qword ptr [rbp - 0x80]
    r14 = v5422;

    // 0x1408b5477: sub r11, rcx
    r11 = v7265;

    // 0x1408b547a: sub r11, rsi
    r11 = v7279;

    // 0x1408b5487: add rdi, r11
    rdi = t97;

    // 0x1408b548d: add rax, rcx
    rax = v7305;

    // 0x1408b5490: add rax, rsi
    rax = v7313;

    // 0x1408b54a4: add rcx, rdi
    rcx = v7339;

    // 0x1408b54e7: mov r9, qword ptr [rbp - 0x68]
    r9 = v2794;

    // 0x1408b54eb: mov rdx, r8
    rdx = v7170;

    // 0x1408b54fe: add rcx, rax
    rcx = v7420;

    // 0x1408b5513: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4560;

    // 0x1408b5533: add rcx, rdx
    rcx = v7461;

    // 0x1408b5536: imul rcx, r10
    rcx = v7463;

    // 0x1408b554f: sub rdx, rdi
    rdx = v7475;

    // 0x1408b5563: sub rdx, r8
    rdx = v7491;

    // 0x1408b5566: mov r10, r8
    r10 = v7509;

    // 0x1408b557a: sub rdx, r8
    rdx = v7513;

    // 0x1408b5584: add rax, r9
    rax = v7406;

    // 0x1408b558a: add rax, rdi
    rax = v7565;

    // 0x1408b558d: add rax, r10
    rax = v7573;

    // 0x1408b5590: add rax, r8
    rax = v7581;

    // 0x1408b5593: add rax, rdx
    rax = v7589;

    // 0x1408b55ae: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7373;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7428;

    // 0x14038d65a: mov rsp, r12
    rsp = v6289;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t98;
    zmm0 = t99;
    zmm0 = t100;
    zmm0 = t101;
    zmm0 = t102;
    zmm0 = t103;

    // 0x14038d691: mov r12, rsp
    r12 = v8439;

    // 0x141940360: mov rbp, rsp
    rbp = v8531;

    // 0x14194036a: mov rax, qword ptr [r12]
    rax = v8471;

    // 0x141940372: mov rax, qword ptr [r12 + 8]
    rax = v6302;

    // 0x14194037e: mov r9, r12
    r9 = v8448;

    // 0x14194038d: mov r11, qword ptr [r9 + 0x1a0]
    r11 = v8492;

    // 0x1419403ab: mov rax, rdi
    rax = v8598;

    // 0x1419403e2: mov rbx, rsi
    rbx = v8657;

    // 0x14194040a: mov r13, rbx
    r13 = v8659;

    // 0x141940415: imul r8, rdx
    r8 = v8618;

    // 0x141940427: mov r14, r10
    r14 = v8583;

    // 0x14194043f: mov rdx, qword ptr [r9 + 0xf0]
    rdx = v6582;

    // 0x14194044a: mov rdx, qword ptr [r9 + 0x100]
    rdx = v2055;

    // 0x14194045f: mov r8, qword ptr [r9 + 0x170]
    r8 = v7151;

    // 0x141940493: mov rdx, r11
    rdx = v8585;

    // 0x1419404b6: imul r8, rsi
    r8 = v8861;

    // 0x1419404ba: mov rbx, rsi
    rbx = v8678;

    // 0x1419404d4: imul r9, r13
    r9 = v8904;

    // 0x141940519: add r8, r10
    r8 = v8978;

    // 0x141940574: mov r13, r14
    r13 = v9133;

    // 0x14194057b: or r9, r13
    r9 = v9143;

    // 0x1419405ba: or r11, rcx
    r11 = v9243;

    // 0x1419405c1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8760;

    // 0x1419405c8: mov r9, r11
    r9 = v9250;

    // 0x1419405eb: imul r10, rbx
    r10 = v9290;

    // 0x141940613: add r9, rdi
    r9 = v9355;

    // 0x141940620: mov r10, rax
    r10 = v8729;

    // 0x141940623: xor r10, rdi
    r10 = v9367;

    // 0x14194062a: mov rcx, r10
    rcx = v9378;

    // 0x141940631: mov r11, r10
    r11 = v9378;

    // 0x141940645: mov r13, rax
    r13 = v8729;

    // 0x141940648: xor r13, r14
    r13 = v9407;

    // 0x14194064f: mov rcx, r13
    rcx = v9418;

    // 0x141940656: mov rbx, r13
    rbx = v9418;

    // 0x141940678: mov r14, rax
    r14 = v8729;

    // 0x14194067b: xor r14, r10
    r14 = v9469;

    // 0x141940682: mov rcx, r14
    rcx = v9480;

    // 0x141940689: mov rdi, r14
    rdi = v9480;

    // 0x1419406a7: mov r14, rax
    r14 = v8729;

    // 0x1419406aa: xor r14, r10
    r14 = v9527;

    // 0x1419406b1: mov rcx, r14
    rcx = v9538;

    // 0x1419406b8: mov r13, r14
    r13 = v9538;

    // 0x14194070e: xor rax, r10
    rax = v9647;

    // 0x141940715: mov rcx, rax
    rcx = v9656;

    // 0x14194071c: mov r13, rax
    r13 = v9656;

    // 0x141940750: mov rdx, rcx
    rdx = v9733;

    // 0x14194075d: mov r8, r12
    r8 = v8581;

    // 0x141940760: xor r8, rax
    r8 = v9737;

    // 0x141940767: mov rcx, r8
    rcx = v9748;

    // 0x14194076e: mov r9, r8
    r9 = v9748;

    // 0x141940790: mov r10, r12
    r10 = v8581;

    // 0x141940793: xor r10, r8
    r10 = v9806;

    // 0x14194079a: mov rcx, r10
    rcx = v9817;

    // 0x1419407a1: mov rax, r10
    rax = v9817;

    // 0x1419407cc: mov r11, r12
    r11 = v8581;

    // 0x1419407cf: xor r11, r10
    r11 = v9873;

    // 0x1419407d6: mov rcx, r11
    rcx = v9884;

    // 0x1419407dd: mov r9, r11
    r9 = v9884;

    // 0x1419407fb: mov r11, r12
    r11 = v8581;

    // 0x1419407fe: xor r11, r10
    r11 = v9931;

    // 0x141940805: mov rcx, r11
    rcx = v9942;

    // 0x14194080c: mov r14, r11
    r14 = v9942;

    // 0x141940841: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8585;

    // 0x141940847: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8678;

    // 0x14194085b: sub r8, rdi
    r8 = v10042;

    // 0x14194085e: imul r8, rdx
    r8 = v10044;

    // 0x141940874: mov r10, r12
    r10 = v8581;

    // 0x141940877: xor r10, r9
    r10 = v10072;

    // 0x14194087e: mov rcx, r10
    rcx = v10083;

    // 0x141940885: mov r11, r10
    r11 = v10083;

    // 0x14194089f: add r8, rdi
    r8 = v10052;

    // 0x1419408bc: mov rdi, r15
    rdi = v8799;

    // 0x1419408bf: xor rdi, rax
    rdi = v10174;

    // 0x1419408c6: mov rcx, rdi
    rcx = v10185;

    // 0x1419408cd: mov rsi, rdi
    rsi = v10185;

    // 0x1419408db: add r10, r8
    r10 = v10148;

    // 0x1419408ef: mov r8, r15
    r8 = v8799;

    // 0x1419408f2: xor r8, rdi
    r8 = v10237;

    // 0x1419408f9: mov rcx, r8
    rcx = v10248;

    // 0x141940900: mov rax, r8
    rax = v10248;

    // 0x141940907: shr rax, cl
    rax = v10263;

    // 0x14194091e: mov r8, r15
    r8 = v8799;

    // 0x141940921: xor r8, rdi
    r8 = v10295;

    // 0x141940928: mov rcx, r8
    rcx = v10306;

    // 0x14194092f: mov r9, r8
    r9 = v10306;

    // 0x14194095d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8659;

    // 0x14194097b: imul r11, rsi
    r11 = v10384;

    // 0x141940997: mov r9, r15
    r9 = v8799;

    // 0x14194099a: xor r9, rdi
    r9 = v10436;

    // 0x1419409a1: mov rcx, r9
    rcx = v10447;

    // 0x1419409a8: mov r14, r9
    r14 = v10447;

    // 0x1419409db: mov r13, rdx
    r13 = v10520;

    // 0x1419409ec: xor r15, rsi
    r15 = v10540;

    // 0x1419409f3: mov rcx, r15
    rcx = v10549;

    // 0x1419409fa: mov r9, r15
    r9 = v10549;

    // 0x141940a1e: mov r8, r12
    r8 = v8581;

    // 0x141940a21: mov rdx, r12
    rdx = v8581;

    // 0x141940a24: xor rdx, rax
    rdx = v10612;

    // 0x141940a2b: mov rcx, rdx
    rcx = v10625;

    // 0x141940a32: mov rsi, rdx
    rsi = v10625;

    // 0x141940a5a: mov r9, r12
    r9 = v8581;

    // 0x141940a5d: xor r9, rdx
    r9 = v10675;

    // 0x141940a64: mov rcx, r9
    rcx = v10686;

    // 0x141940a6b: mov rax, r9
    rax = v10686;

    // 0x141940a89: mov r9, r12
    r9 = v8581;

    // 0x141940a8c: xor r9, rdx
    r9 = v10733;

    // 0x141940a93: mov rcx, r9
    rcx = v10744;

    // 0x141940a9a: mov r14, r9
    r14 = v10744;

    // 0x141940ad5: mov rdx, r12
    rdx = v8581;

    // 0x141940ad8: xor rdx, rax
    rdx = v10816;

    // 0x141940adf: mov rcx, rdx
    rcx = v10827;

    // 0x141940ae6: mov r9, rdx
    r9 = v10827;

    // 0x141940b0b: mov r14, qword ptr [rbp - 0x20]
    r14 = v8933;

    // 0x141940b15: mov r12, rbx
    r12 = v10018;

    // 0x141940b18: lea rax, [r11 + rdi]
    rax = v10405;

    // 0x141940b4d: xor r8, r13
    r8 = v10960;

    // 0x141940b54: mov rcx, r8
    rcx = v10969;

    // 0x141940b5b: mov r15, r8
    r15 = v10969;

    // 0x141940b6f: mov rcx, r15
    rcx = v11009;

    // 0x141940b78: sub rcx, rdi
    rcx = v11026;

    // 0x141940b7b: sub rcx, rdx
    rcx = v11034;

    // 0x141940b8f: add rax, rdx
    rax = v11060;

    // 0x141940ba3: add rcx, rsi
    rcx = v11078;

    // 0x141940bb4: mov r13, r12
    r13 = v10898;

    // 0x141940bba: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8566;

    // 0x141940bc1: sub rcx, rdx
    rcx = t104;

    // 0x141940bce: add rax, rcx
    rax = t105;

    // 0x141940bd1: mov r14, qword ptr [rbp - 0x10]
    r14 = v10520;

    // 0x141940bd5: or r14, qword ptr [rbp - 0x48]
    r14 = v10392;

    // 0x141940bd9: mov r11, r14
    r11 = v11142;

    // 0x141940be0: mov r9, qword ptr [rbp - 0x30]
    r9 = v10024;

    // 0x141940be7: mov rsi, r11
    rsi = v11164;

    // 0x141940bea: mov r12, qword ptr [rbp - 0x18]
    r12 = v10112;

    // 0x141940bee: or rsi, r12
    rsi = v11171;

    // 0x141940bf1: imul rsi, rax
    rsi = v11132;

    // 0x141940c05: sub rdi, rsi
    rdi = t106;

    // 0x141940c12: add r10, rdi
    r10 = t107;

    // 0x141940c15: sub rax, rsi
    rax = t108;

    // 0x141940c18: add rsi, rdx
    rsi = t109;

    // 0x141940c1b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10920;

    // 0x141940c23: sub rax, r10
    rax = v11221;

    // 0x141940c26: add rsi, r10
    rsi = v11229;

    // 0x141940c33: add r8, rsi
    r8 = t110;

    // 0x141940c3a: add r8, rax
    r8 = v11261;

    // 0x141940c47: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8773;

    // 0x141940c4b: mov rsi, rcx
    rsi = v11283;

    // 0x141940c4e: imul rsi, rax
    rsi = t111;

    // 0x141940c52: add rsi, qword ptr [rbp - 0x78]
    rsi = v11287;

    // 0x141940c60: imul r10, rcx
    r10 = t112;

    // 0x141940c67: imul rax, rcx
    rax = t113;

    // 0x141940c6b: imul rsi, r9
    rsi = v11291;

    // 0x141940c6f: add r10, rsi
    r10 = t114;

    // 0x141940c72: sub rax, rsi
    rax = t115;

    // 0x141940c75: mov rsi, rdx
    rsi = v11237;

    // 0x141940c78: or rsi, rbx
    rsi = v10953;

    // 0x141940c7b: mov rdi, rsi
    rdi = v11338;

    // 0x141940c7e: or rdi, r12
    rdi = v11173;

    // 0x141940c81: or r14, rdi
    r14 = v11142;

    // 0x141940c84: imul rax, r14
    rax = v11328;

    // 0x141940c88: add rax, r10
    rax = t116;

    // 0x141940c8b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8786;

    // 0x141940c92: mov r9, qword ptr [rbp - 0x98]
    r9 = v8814;

    // 0x141940c99: sub rdx, r9
    rdx = v11373;

    // 0x141940ca2: mov cl, byte ptr [rbp - 1]
    rcx = t117;

    // 0x141940ca8: mov r12, qword ptr [rbp - 0x58]
    r12 = v10496;

    // 0x141940cb0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8579;

    // 0x141940cb7: mov r14, qword ptr [rbp - 0x20]
    r14 = v11090;

    // 0x141940ccc: setne al
    rax = t118;

    // 0x141940ccf: or al, cl
    rax = t118;

    // 0x141940cd1: and al, r10b
    rax = t119;

    // 0x141940cd7: or rax, rsi
    rax = v11338;

    // 0x141940cde: add rax, r9
    rax = v11375;

    // 0x141940cf6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8583;

    // 0x141940cfd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8801;

    // 0x141940d04: sub rcx, rsi
    rcx = t120;

    // 0x141940d07: sub rcx, rax
    rcx = t121;

    // 0x141940d14: add rdx, rcx
    rdx = t122;

    // 0x141940d17: or rdi, r11
    rdi = v11164;

    // 0x141940d1a: imul rdi, rdx
    rdi = v11523;

    // 0x141940d2e: add rcx, rdi
    rcx = t123;

    // 0x141940d39: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9603;

    // 0x141940d51: mov rdx, rcx
    rdx = v11599;

    // 0x141940d65: add rcx, rax
    rcx = v11611;

    // 0x141940d7a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9777;

    // 0x141940d9a: add rcx, rdx
    rcx = v11656;

    // 0x141940d9d: imul rcx, qword ptr [rbp - 0x30]
    rcx = v11658;

    // 0x141940db7: sub rdx, rsi
    rdx = v11670;

    // 0x141940dc7: imul rdi, qword ptr [rbp - 0x10]
    rdi = v11702;

    // 0x141940de1: sub rdx, r10
    rdx = v11714;

    // 0x141940df5: add rax, qword ptr [rbp - 0x38]
    rax = v8760;

    // 0x141940dfc: add rax, rsi
    rax = v11766;

    // 0x141940e02: add rax, r10
    rax = v11782;

    // 0x141940e05: add rax, r11
    rax = v11790;

    // 0x141940e1f: pop rbp
    rbp = v7631;

    // 0x14040a16f: mov rsp, r12
    rsp = v11407;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11273;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6227;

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
    r9 = v6547;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11365;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11473;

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
    rdx = v11560;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040a17f: ret
    rsp = 0x7fff001ff0f0;

    // 0x1403acca7: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x1403accac;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t131;
    *(uint8_t*)0x7fff001fee76 = t132;
    *(uint8_t*)0x7fff001fee75 = t133;
    *(uint8_t*)0x7fff001fee74 = t134;
    *(uint8_t*)0x7fff001fee73 = t135;
    *(uint8_t*)0x7fff001fee72 = t136;
    *(uint8_t*)0x7fff001fee71 = t137;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t138;
    *(uint8_t*)0x7fff001fee96 = t139;
    *(uint8_t*)0x7fff001fee95 = t140;
    *(uint8_t*)0x7fff001fee94 = t141;
    *(uint8_t*)0x7fff001fee93 = t142;
    *(uint8_t*)0x7fff001fee92 = t143;
    *(uint8_t*)0x7fff001fee91 = t144;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t145;
    *(uint8_t*)0x7fff001feece = t146;
    *(uint8_t*)0x7fff001feecd = t147;
    *(uint8_t*)0x7fff001feecc = t148;
    *(uint8_t*)0x7fff001feecb = t149;
    *(uint8_t*)0x7fff001feeca = t150;
    *(uint8_t*)0x7fff001feec9 = t151;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t152;
    *(uint8_t*)0x7fff001fee26 = t153;
    *(uint8_t*)0x7fff001fee25 = t154;
    *(uint8_t*)0x7fff001fee24 = t155;
    *(uint8_t*)0x7fff001fee23 = t156;
    *(uint8_t*)0x7fff001fee22 = t157;
    *(uint8_t*)0x7fff001fee21 = t158;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t159;
    *(uint8_t*)0x7fff001fef2e = t160;
    *(uint8_t*)0x7fff001fef2d = t161;
    *(uint8_t*)0x7fff001fef2c = t162;
    *(uint8_t*)0x7fff001fef2b = t163;
    *(uint8_t*)0x7fff001fef2a = t164;
    *(uint8_t*)0x7fff001fef29 = t165;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t166;
    *(uint8_t*)0x7fff001fef3e = t167;
    *(uint8_t*)0x7fff001fef3d = t168;
    *(uint8_t*)0x7fff001fef3c = t169;
    *(uint8_t*)0x7fff001fef3b = t170;
    *(uint8_t*)0x7fff001fef3a = t171;
    *(uint8_t*)0x7fff001fef39 = t172;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t173;
    *(uint8_t*)0x7fff001fef46 = t174;
    *(uint8_t*)0x7fff001fef45 = t175;
    *(uint8_t*)0x7fff001fef44 = t176;
    *(uint8_t*)0x7fff001fef43 = t177;
    *(uint8_t*)0x7fff001fef42 = t178;
    *(uint8_t*)0x7fff001fef41 = t179;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t187;
    *(uint8_t*)0x7fff001fef96 = t188;
    *(uint8_t*)0x7fff001fef95 = t189;
    *(uint8_t*)0x7fff001fef94 = t190;
    *(uint8_t*)0x7fff001fef93 = t191;
    *(uint8_t*)0x7fff001fef92 = t192;
    *(uint8_t*)0x7fff001fef91 = t193;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t194;
    *(uint8_t*)0x7fff001fef9e = t195;
    *(uint8_t*)0x7fff001fef9d = t196;
    *(uint8_t*)0x7fff001fef9c = t197;
    *(uint8_t*)0x7fff001fef9b = t198;
    *(uint8_t*)0x7fff001fef9a = t199;
    *(uint8_t*)0x7fff001fef99 = t200;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t201;
    *(uint8_t*)0x7fff001fefb6 = t202;
    *(uint8_t*)0x7fff001fefb5 = t203;
    *(uint8_t*)0x7fff001fefb4 = t204;
    *(uint8_t*)0x7fff001fefb3 = t205;
    *(uint8_t*)0x7fff001fefb2 = t206;
    *(uint8_t*)0x7fff001fefb1 = t207;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403accb6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140131e44: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140131e55: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408b4565: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408b45a2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x169fe32bd906c6c9;

    // 0x1408b45a8: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1408b45b8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x169fe32bd906c6ca;

    // 0x1408b45ed: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfe9e9da20ac36f8c;

    // 0x1408b461b: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x1408b4665: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0xc9;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0x3a;
    *(uint8_t*)0x7fff001fedc4 = 0x34;
    *(uint8_t*)0x7fff001fedc3 = 0x89;
    *(uint8_t*)0x7fff001fedc2 = 0x6f;
    *(uint8_t*)0x7fff001fedc1 = 0x61;
    *(uint64_t*)0x7fff001fedc0 = v3027;

    // 0x1408b4670: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2796;

    // 0x1408b467b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t208;
    *(uint8_t*)0x7fff001fee06 = t209;
    *(uint8_t*)0x7fff001fee05 = t210;
    *(uint8_t*)0x7fff001fee04 = t211;
    *(uint8_t*)0x7fff001fee03 = t212;
    *(uint8_t*)0x7fff001fee02 = t213;
    *(uint8_t*)0x7fff001fee01 = t214;
    *(uint64_t*)0x7fff001fee00 = v3063;

    // 0x1408b4683: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t215;
    *(uint8_t*)0x7fff001fed46 = t216;
    *(uint8_t*)0x7fff001fed45 = t217;
    *(uint8_t*)0x7fff001fed44 = t218;
    *(uint8_t*)0x7fff001fed43 = t219;
    *(uint8_t*)0x7fff001fed42 = t220;
    *(uint8_t*)0x7fff001fed41 = t221;
    *(uint64_t*)0x7fff001fed40 = v3076;

    // 0x1408b468e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3089;

    // 0x1408b4696: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t222;
    *(uint8_t*)0x7fff001fed86 = t223;
    *(uint8_t*)0x7fff001fed85 = t224;
    *(uint8_t*)0x7fff001fed84 = t225;
    *(uint8_t*)0x7fff001fed83 = t226;
    *(uint8_t*)0x7fff001fed82 = t227;
    *(uint8_t*)0x7fff001fed81 = t228;
    *(uint64_t*)0x7fff001fed80 = v3102;

    // 0x1408b46a4: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t229;
    *(uint8_t*)0x7fff001fed36 = t230;
    *(uint8_t*)0x7fff001fed35 = t231;
    *(uint8_t*)0x7fff001fed34 = t232;
    *(uint8_t*)0x7fff001fed33 = t233;
    *(uint8_t*)0x7fff001fed32 = t234;
    *(uint8_t*)0x7fff001fed31 = t235;
    *(uint64_t*)0x7fff001fed30 = v3115;

    // 0x1408b46b2: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t236;
    *(uint8_t*)0x7fff001fed1e = t237;
    *(uint8_t*)0x7fff001fed1d = t238;
    *(uint8_t*)0x7fff001fed1c = t239;
    *(uint8_t*)0x7fff001fed1b = t240;
    *(uint8_t*)0x7fff001fed1a = t241;
    *(uint8_t*)0x7fff001fed19 = t242;
    *(uint64_t*)0x7fff001fed18 = v3128;

    // 0x1408b46c0: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3141;

    // 0x1408b46cb: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t243;
    *(uint8_t*)0x7fff001fed0e = t244;
    *(uint8_t*)0x7fff001fed0d = t245;
    *(uint8_t*)0x7fff001fed0c = t246;
    *(uint8_t*)0x7fff001fed0b = t247;
    *(uint8_t*)0x7fff001fed0a = t248;
    *(uint8_t*)0x7fff001fed09 = t249;
    *(uint64_t*)0x7fff001fed08 = v3154;

    // 0x1408b46d9: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t250;
    *(uint8_t*)0x7fff001fed06 = t251;
    *(uint8_t*)0x7fff001fed05 = t252;
    *(uint8_t*)0x7fff001fed04 = t253;
    *(uint8_t*)0x7fff001fed03 = t254;
    *(uint8_t*)0x7fff001fed02 = t255;
    *(uint8_t*)0x7fff001fed01 = t256;
    *(uint64_t*)0x7fff001fed00 = v3167;

    // 0x1408b46e7: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t257;
    *(uint8_t*)0x7fff001fecfe = t258;
    *(uint8_t*)0x7fff001fecfd = t259;
    *(uint8_t*)0x7fff001fecfc = t260;
    *(uint8_t*)0x7fff001fecfb = t261;
    *(uint8_t*)0x7fff001fecfa = t262;
    *(uint8_t*)0x7fff001fecf9 = t263;
    *(uint64_t*)0x7fff001fecf8 = v3180;

    // 0x1408b46f5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
    *(uint64_t*)0x7fff001fee20 = v3193;

    // 0x1408b4700: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t271;
    *(uint8_t*)0x7fff001fecf6 = t272;
    *(uint8_t*)0x7fff001fecf5 = t273;
    *(uint8_t*)0x7fff001fecf4 = t274;
    *(uint8_t*)0x7fff001fecf3 = t275;
    *(uint8_t*)0x7fff001fecf2 = t276;
    *(uint8_t*)0x7fff001fecf1 = t277;
    *(uint64_t*)0x7fff001fecf0 = v3206;

    // 0x1408b4711: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001ff0a0 = v3044;

    // 0x1408b4753: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3292;

    // 0x1408b4792: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3356;

    // 0x1408b47d1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3420;

    // 0x1408b4848: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3537;

    // 0x1408b4887: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3601;

    // 0x1408b48c6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3665;

    // 0x1408b48f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe2517ec5afdf3bed;

    // 0x1408b48fb: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1408b490c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe2517ec5afdf3bee;

    // 0x1408b4920: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1408b495b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3836;

    // 0x1408b499d: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fece8 = v3895;

    // 0x1408b49d5: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t278;
    *(uint8_t*)0x7fff001fed66 = t279;
    *(uint8_t*)0x7fff001fed65 = t280;
    *(uint8_t*)0x7fff001fed64 = t281;
    *(uint8_t*)0x7fff001fed63 = t282;
    *(uint8_t*)0x7fff001fed62 = t283;
    *(uint8_t*)0x7fff001fed61 = t284;
    *(uint64_t*)0x7fff001fed60 = v3970;

    // 0x1408b49dc: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fecef = t278;
    *(uint8_t*)0x7fff001fecee = t279;
    *(uint8_t*)0x7fff001feced = t280;
    *(uint8_t*)0x7fff001fecec = t281;
    *(uint8_t*)0x7fff001feceb = t282;
    *(uint8_t*)0x7fff001fecea = t283;
    *(uint8_t*)0x7fff001fece9 = t284;
    *(uint64_t*)0x7fff001fece8 = v3970;

    // 0x1408b4a0c: mov r8d, eax
    *(bytes<0>*)<sym> = t285;

    // 0x1408b4a0f: and r8d, ecx
    *(bytes<0>*)<sym> = t286;

    // 0x1408b4a12: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t287;
    *(uint8_t*)0x7fff001fed76 = t288;
    *(uint8_t*)0x7fff001fed75 = t289;
    *(uint8_t*)0x7fff001fed74 = t290;
    *(uint8_t*)0x7fff001fed73 = t291;
    *(uint8_t*)0x7fff001fed72 = t292;
    *(uint8_t*)0x7fff001fed71 = t293;
    *(uint64_t*)0x7fff001fed70 = v4047;

    // 0x1408b4a1d: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fecef = t287;
    *(uint8_t*)0x7fff001fecee = t288;
    *(uint8_t*)0x7fff001feced = t289;
    *(uint8_t*)0x7fff001fecec = t290;
    *(uint8_t*)0x7fff001feceb = t291;
    *(uint8_t*)0x7fff001fecea = t292;
    *(uint8_t*)0x7fff001fece9 = t293;
    *(uint64_t*)0x7fff001fece8 = v4047;

    // 0x1408b4a51: mov dword ptr [rdi + rdx], ecx
    *(uint32_t*)0x7fff001fece8 = 0xbce09a5a;

    // 0x1408b4a92: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fecef = 0xda;
    *(uint8_t*)0x7fff001fecee = 0xaf;
    *(uint8_t*)0x7fff001feced = 0x64;
    *(uint8_t*)0x7fff001fecec = 0xd9;
    *(uint8_t*)0x7fff001feceb = 0xb2;
    *(uint8_t*)0x7fff001fecea = 0xbc;
    *(uint8_t*)0x7fff001fece9 = 0xa6;
    *(uint64_t*)0x7fff001fece8 = v4181;

    // 0x1408b4b70: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x6c;
    *(uint8_t*)0x7fff001fed6e = 0x42;
    *(uint8_t*)0x7fff001fed6d = 0xc8;
    *(uint8_t*)0x7fff001fed6c = 0xd0;
    *(uint8_t*)0x7fff001fed6b = 0xfa;
    *(uint8_t*)0x7fff001fed6a = 0x92;
    *(uint8_t*)0x7fff001fed69 = 0x46;
    *(uint64_t*)0x7fff001fed68 = v4444;

    // 0x1408b4bc6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbf9e2ae86aefc522;

    // 0x1408b4bd6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4560;

    // 0x1408b4c6d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xbc;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0xd3;
    *(uint8_t*)0x7fff001fed9c = 0x42;
    *(uint8_t*)0x7fff001fed9b = 0xd3;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0xeb;
    *(uint64_t*)0x7fff001fed98 = v4733;

    // 0x1408b4c8b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x56;
    *(uint8_t*)0x7fff001fed96 = 0xb8;
    *(uint8_t*)0x7fff001fed95 = 0x1d;
    *(uint8_t*)0x7fff001fed94 = 0x28;
    *(uint8_t*)0x7fff001fed93 = 0x65;
    *(uint8_t*)0x7fff001fed92 = 0xaa;
    *(uint8_t*)0x7fff001fed91 = 0x2a;
    *(uint64_t*)0x7fff001fed90 = v4773;

    // 0x1408b4c9c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4797;

    // 0x1408b4cc4: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4693;

    // 0x1408b4cff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x8c;
    *(uint8_t*)0x7fff001fedae = 0x71;
    *(uint8_t*)0x7fff001fedad = 0x7d;
    *(uint8_t*)0x7fff001fedac = 0x91;
    *(uint8_t*)0x7fff001fedab = 0xe7;
    *(uint8_t*)0x7fff001fedaa = 0x4f;
    *(uint8_t*)0x7fff001feda9 = 0xf;
    *(uint64_t*)0x7fff001feda8 = v4923;

    // 0x1408b4d38: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4987;

    // 0x1408b4d46: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x53;
    *(uint8_t*)0x7fff001fed7e = 0xc7;
    *(uint8_t*)0x7fff001fed7d = 0x59;
    *(uint8_t*)0x7fff001fed7c = 0x93;
    *(uint8_t*)0x7fff001fed7b = 0x71;
    *(uint8_t*)0x7fff001fed7a = 0xda;
    *(uint8_t*)0x7fff001fed79 = 0x17;
    *(uint64_t*)0x7fff001fed78 = v5016;

    // 0x1408b4e15: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0x76;
    *(uint8_t*)0x7fff001fee0d = 0x92;
    *(uint8_t*)0x7fff001fee0c = 0x62;
    *(uint8_t*)0x7fff001fee0b = 0xd6;
    *(uint8_t*)0x7fff001fee0a = 0xa1;
    *(uint8_t*)0x7fff001fee09 = 0xde;
    *(uint64_t*)0x7fff001fee08 = v2798;

    // 0x1408b4e1f: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xac;

    // 0x1408b4e3c: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5308;

    // 0x1408b4e86: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2b561a4d2fb598bd;

    // 0x1408b4ec9: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x28;
    *(uint8_t*)0x7fff001fed8e = 0xa0;
    *(uint8_t*)0x7fff001fed8d = 0x11;
    *(uint8_t*)0x7fff001fed8c = 0xca;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0x73;
    *(uint8_t*)0x7fff001fed89 = 0xa;
    *(uint64_t*)0x7fff001fed88 = v5475;

    // 0x1408b4fd0: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5422;

    // 0x1408b4ff7: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5826;

    // 0x1408b50b7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t294;
    *(uint8_t*)0x7fff001fee06 = t295;
    *(uint8_t*)0x7fff001fee05 = t296;
    *(uint8_t*)0x7fff001fee04 = t297;
    *(uint8_t*)0x7fff001fee03 = t298;
    *(uint8_t*)0x7fff001fee02 = t299;
    *(uint8_t*)0x7fff001fee01 = t300;
    *(uint64_t*)0x7fff001fee00 = v6103;

    // 0x1408b514e: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xb9;
    *(uint8_t*)0x7fff001fee16 = 0x39;
    *(uint8_t*)0x7fff001fee15 = 0xbf;
    *(uint8_t*)0x7fff001fee14 = 0x83;
    *(uint8_t*)0x7fff001fee13 = 0xef;
    *(uint8_t*)0x7fff001fee12 = 0xd4;
    *(uint8_t*)0x7fff001fee11 = 0x93;
    *(uint64_t*)0x7fff001fee10 = v6276;

    // 0x1408b5159: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0xb9;
    *(uint8_t*)0x7fff001fee46 = 0x39;
    *(uint8_t*)0x7fff001fee45 = 0xbf;
    *(uint8_t*)0x7fff001fee44 = 0x83;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0xd4;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v6276;

    // 0x1408b5161: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
    *(uint64_t*)0x7fff001fee48 = v6302;

    // 0x1408b5166: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t308;
    *(uint8_t*)0x7fff001fee76 = t309;
    *(uint8_t*)0x7fff001fee75 = t310;
    *(uint8_t*)0x7fff001fee74 = t311;
    *(uint8_t*)0x7fff001fee73 = t312;
    *(uint8_t*)0x7fff001fee72 = t313;
    *(uint8_t*)0x7fff001fee71 = t314;
    *(uint64_t*)0x7fff001fee70 = v6227;

    // 0x1408b518e: mov qword ptr [r12 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v6375;

    // 0x1408b51a7: mov qword ptr [r12 + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v6410;

    // 0x1408b51c7: mov qword ptr [r12 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v6447;

    // 0x1408b5210: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6225;

    // 0x1408b521e: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t315;
    *(uint8_t*)0x7fff001fef2e = t316;
    *(uint8_t*)0x7fff001fef2d = t317;
    *(uint8_t*)0x7fff001fef2c = t318;
    *(uint8_t*)0x7fff001fef2b = t319;
    *(uint8_t*)0x7fff001fef2a = t320;
    *(uint8_t*)0x7fff001fef29 = t321;
    *(uint64_t*)0x7fff001fef28 = v6547;

    // 0x1408b523b: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t322;
    *(uint8_t*)0x7fff001fef36 = t323;
    *(uint8_t*)0x7fff001fef35 = t324;
    *(uint8_t*)0x7fff001fef34 = t325;
    *(uint8_t*)0x7fff001fef33 = t326;
    *(uint8_t*)0x7fff001fef32 = t327;
    *(uint8_t*)0x7fff001fef31 = t328;
    *(uint64_t*)0x7fff001fef30 = v6582;

    // 0x1408b525b: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v6617;

    // 0x1408b527b: mov qword ptr [r12 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v6652;

    // 0x1408b529b: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v6687;

    // 0x1408b52dc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6787;

    // 0x1408b5360: cmp rcx, r14
    *(bytes<0>*)<sym> = v6901;

    // 0x1408b536c: mov qword ptr [r12 + 0x158], r14
    *(uint64_t*)0x7fff001fef98 = v6965;

    // 0x1408b5378: and r10d, esi
    *(bytes<0>*)<sym> = t329;

    // 0x1408b537b: cmp r9, rcx
    *(bytes<0>*)<sym> = t330;

    // 0x1408b537e: adc eax, r13d
    *(bytes<0>*)<sym> = t331;

    // 0x1408b5384: cmp r9, rdi
    *(bytes<0>*)<sym> = t332;

    // 0x1408b5387: sbb eax, r10d
    *(bytes<0>*)<sym> = t333;

    // 0x1408b53fd: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v7151;

    // 0x1408b54a7: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7343;

    // 0x1408b54ca: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7373;

    // 0x1408b5501: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7428;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v7635;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t341;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2644;
    *(uint8_t*)0x7fff001ff0a6 = v2645;
    *(uint8_t*)0x7fff001ff0a5 = v2646;
    *(uint8_t*)0x7fff001ff0a4 = v2647;
    *(uint8_t*)0x7fff001ff0a3 = v2648;
    *(uint8_t*)0x7fff001ff0a2 = v2649;
    *(uint8_t*)0x7fff001ff0a1 = v2650;
    *(uint8_t*)0x7fff001ff09f = v7160;
    *(uint8_t*)0x7fff001ff09e = v7161;
    *(uint8_t*)0x7fff001ff09d = v7162;
    *(uint8_t*)0x7fff001ff09c = v7163;
    *(uint8_t*)0x7fff001ff09b = v7164;
    *(uint8_t*)0x7fff001ff09a = v7165;
    *(uint8_t*)0x7fff001ff099 = v7166;
    *(uint128_t*)0x7fff001ff098 = v7721;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t342;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2494;
    *(uint8_t*)0x7fff001ff036 = v2495;
    *(uint8_t*)0x7fff001ff035 = v2496;
    *(uint8_t*)0x7fff001ff034 = v2497;
    *(uint8_t*)0x7fff001ff033 = v2498;
    *(uint8_t*)0x7fff001ff032 = v2499;
    *(uint8_t*)0x7fff001ff031 = v2500;
    *(uint8_t*)0x7fff001ff030 = v2501;
    *(uint8_t*)0x7fff001ff02f = v2483;
    *(uint8_t*)0x7fff001ff02e = v2484;
    *(uint8_t*)0x7fff001ff02d = v2485;
    *(uint8_t*)0x7fff001ff02c = v2486;
    *(uint8_t*)0x7fff001ff02b = v2487;
    *(uint8_t*)0x7fff001ff02a = v2488;
    *(uint8_t*)0x7fff001ff029 = v2489;
    *(uint128_t*)0x7fff001ff028 = v7932;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t343;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v6626;
    *(uint8_t*)0x7fff001ff026 = v6627;
    *(uint8_t*)0x7fff001ff025 = v6628;
    *(uint8_t*)0x7fff001ff024 = v6629;
    *(uint8_t*)0x7fff001ff023 = v6630;
    *(uint8_t*)0x7fff001ff022 = v6631;
    *(uint8_t*)0x7fff001ff021 = v6632;
    *(uint8_t*)0x7fff001ff020 = v6633;
    *(uint8_t*)0x7fff001ff01f = v6591;
    *(uint8_t*)0x7fff001ff01e = v6592;
    *(uint8_t*)0x7fff001ff01d = v6593;
    *(uint8_t*)0x7fff001ff01c = v6594;
    *(uint8_t*)0x7fff001ff01b = v6595;
    *(uint8_t*)0x7fff001ff01a = v6596;
    *(uint8_t*)0x7fff001ff019 = v6597;
    *(uint128_t*)0x7fff001ff018 = v7963;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t344;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v6556;
    *(uint8_t*)0x7fff001ff016 = v6557;
    *(uint8_t*)0x7fff001ff015 = v6558;
    *(uint8_t*)0x7fff001ff014 = v6559;
    *(uint8_t*)0x7fff001ff013 = v6560;
    *(uint8_t*)0x7fff001ff012 = v6561;
    *(uint8_t*)0x7fff001ff011 = v6562;
    *(uint8_t*)0x7fff001ff010 = v6563;
    *(uint8_t*)0x7fff001ff00f = v2431;
    *(uint8_t*)0x7fff001ff00e = v2432;
    *(uint8_t*)0x7fff001ff00d = v2433;
    *(uint8_t*)0x7fff001ff00c = v2434;
    *(uint8_t*)0x7fff001ff00b = v2435;
    *(uint8_t*)0x7fff001ff00a = v2436;
    *(uint8_t*)0x7fff001ff009 = v2437;
    *(uint128_t*)0x7fff001ff008 = v7994;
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
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x3d;
    *(uint128_t*)0x7fff001fefe8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fefb8 = 0x2;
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
    *(uint128_t*)0x7fff001fef78 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t345;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2143;
    *(uint8_t*)0x7fff001fef66 = v2144;
    *(uint8_t*)0x7fff001fef65 = v2145;
    *(uint8_t*)0x7fff001fef64 = v2146;
    *(uint8_t*)0x7fff001fef63 = v2147;
    *(uint8_t*)0x7fff001fef62 = v2148;
    *(uint8_t*)0x7fff001fef61 = v2149;
    *(uint8_t*)0x7fff001fef5f = v6316;
    *(uint8_t*)0x7fff001fef5e = v6317;
    *(uint8_t*)0x7fff001fef5d = v6318;
    *(uint8_t*)0x7fff001fef5c = v6319;
    *(uint8_t*)0x7fff001fef5b = v6320;
    *(uint8_t*)0x7fff001fef5a = v6321;
    *(uint8_t*)0x7fff001fef59 = v6322;
    *(uint128_t*)0x7fff001fef58 = v8325;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t346;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v6305;
    *(uint8_t*)0x7fff001fef36 = v6306;
    *(uint8_t*)0x7fff001fef35 = v6307;
    *(uint8_t*)0x7fff001fef34 = v6308;
    *(uint8_t*)0x7fff001fef33 = v6309;
    *(uint8_t*)0x7fff001fef32 = v6310;
    *(uint8_t*)0x7fff001fef31 = v6311;
    *(uint8_t*)0x7fff001fef2f = v6292;
    *(uint8_t*)0x7fff001fef2e = v6293;
    *(uint8_t*)0x7fff001fef2d = v6294;
    *(uint8_t*)0x7fff001fef2c = v6295;
    *(uint8_t*)0x7fff001fef2b = v6296;
    *(uint8_t*)0x7fff001fef2a = v6297;
    *(uint8_t*)0x7fff001fef29 = v6298;
    *(uint128_t*)0x7fff001fef28 = v8416;

    // 0x141e70856: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef28 = v8471;

    // 0x141e70867: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0cf = 0xb1;
    *(uint8_t*)0x7fff001ff0ce = 0x8d;
    *(uint8_t*)0x7fff001ff0cd = 0x90;
    *(uint8_t*)0x7fff001ff0cc = 0xa8;
    *(uint8_t*)0x7fff001ff0cb = 0x51;
    *(uint8_t*)0x7fff001ff0ca = 0x71;
    *(uint8_t*)0x7fff001ff0c9 = 0x24;
    *(uint64_t*)0x7fff001ff0c8 = v8492;

    // 0x14194035f: push rbp
    *(uint8_t*)0x7fff001fef17 = t347;
    *(uint8_t*)0x7fff001fef16 = t348;
    *(uint8_t*)0x7fff001fef15 = t349;
    *(uint8_t*)0x7fff001fef14 = t350;
    *(uint8_t*)0x7fff001fef13 = t351;
    *(uint8_t*)0x7fff001fef12 = t352;
    *(uint8_t*)0x7fff001fef11 = t353;
    *(uint64_t*)0x7fff001fef10 = v7631;

    // 0x14194036e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001feed7 = 0xd;
    *(uint8_t*)0x7fff001feed6 = 0xbc;
    *(uint8_t*)0x7fff001feed5 = 0xba;
    *(uint8_t*)0x7fff001feed4 = 0xd8;
    *(uint8_t*)0x7fff001feed3 = 0x4b;
    *(uint8_t*)0x7fff001feed2 = 0x25;
    *(uint8_t*)0x7fff001feed1 = 0xd4;
    *(uint64_t*)0x7fff001feed0 = v8553;

    // 0x141940377: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fee8f = t354;
    *(uint8_t*)0x7fff001fee8e = t355;
    *(uint8_t*)0x7fff001fee8d = t356;
    *(uint8_t*)0x7fff001fee8c = t357;
    *(uint8_t*)0x7fff001fee8b = t358;
    *(uint8_t*)0x7fff001fee8a = t359;
    *(uint8_t*)0x7fff001fee89 = t360;
    *(uint64_t*)0x7fff001fee88 = v8566;

    // 0x1419403c8: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa4b81fc45f2ecd7;

    // 0x1419403cb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef0f = 0x0;

    // 0x1419403db: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa4b81fc45f2ecd8;

    // 0x1419403f1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6a199fc48f961b12;

    // 0x141940402: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6a199fc48f961b11;

    // 0x14194040d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fef00 = v8659;

    // 0x141940419: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xef;
    *(uint64_t*)0x7fff001fee68 = v8579;

    // 0x14194042a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xf0;
    *(uint64_t*)0x7fff001fee80 = v8583;

    // 0x14194043b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x3d;
    *(uint64_t*)0x7fff001feed8 = v8760;

    // 0x141940446: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fee97 = t361;
    *(uint8_t*)0x7fff001fee96 = t362;
    *(uint8_t*)0x7fff001fee95 = t363;
    *(uint8_t*)0x7fff001fee94 = t364;
    *(uint8_t*)0x7fff001fee93 = t365;
    *(uint8_t*)0x7fff001fee92 = t366;
    *(uint8_t*)0x7fff001fee91 = t367;
    *(uint64_t*)0x7fff001fee90 = v8773;

    // 0x141940451: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fee77 = t368;
    *(uint8_t*)0x7fff001fee76 = t369;
    *(uint8_t*)0x7fff001fee75 = t370;
    *(uint8_t*)0x7fff001fee74 = t371;
    *(uint8_t*)0x7fff001fee73 = t372;
    *(uint8_t*)0x7fff001fee72 = t373;
    *(uint8_t*)0x7fff001fee71 = t374;
    *(uint64_t*)0x7fff001fee70 = v8786;

    // 0x141940466: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fee67 = t375;
    *(uint8_t*)0x7fff001fee66 = t376;
    *(uint8_t*)0x7fff001fee65 = t377;
    *(uint8_t*)0x7fff001fee64 = t378;
    *(uint8_t*)0x7fff001fee63 = t379;
    *(uint8_t*)0x7fff001fee62 = t380;
    *(uint8_t*)0x7fff001fee61 = t381;
    *(uint64_t*)0x7fff001fee60 = v8801;

    // 0x141940474: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8814;

    // 0x1419404bd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feef8 = v8678;

    // 0x1419404e4: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xfc331504835f6ee6;

    // 0x141940515: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001feef0 = v8933;

    // 0x141940556: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001feec7 = 0xb1;
    *(uint8_t*)0x7fff001feec6 = 0x8d;
    *(uint8_t*)0x7fff001feec5 = 0x90;
    *(uint8_t*)0x7fff001feec4 = 0xa8;
    *(uint8_t*)0x7fff001feec3 = 0x51;
    *(uint8_t*)0x7fff001feec2 = 0x71;
    *(uint8_t*)0x7fff001feec1 = 0x24;
    *(uint64_t*)0x7fff001feec0 = v8585;

    // 0x14194055d: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x141940567: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x141940584: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14194059b: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419405bd: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v9250;

    // 0x1419406e9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001feea7 = 0x8e;
    *(uint8_t*)0x7fff001feea6 = 0xbb;
    *(uint8_t*)0x7fff001feea5 = 0xdc;
    *(uint8_t*)0x7fff001feea4 = 0xa5;
    *(uint8_t*)0x7fff001feea3 = 0x14;
    *(uint8_t*)0x7fff001feea2 = 0xd3;
    *(uint8_t*)0x7fff001feea1 = 0xc4;
    *(uint64_t*)0x7fff001feea0 = v9603;

    // 0x141940730: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9359;

    // 0x14194074a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbbcfae5b3d5cff6a;

    // 0x14194077b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9777;

    // 0x14194084d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v10024;

    // 0x141940891: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v10112;

    // 0x141940977: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10392;

    // 0x141940982: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001feeb7 = 0xef;
    *(uint8_t*)0x7fff001feeb6 = 0xbd;
    *(uint8_t*)0x7fff001feeb5 = 0xff;
    *(uint8_t*)0x7fff001feeb4 = 0x71;
    *(uint8_t*)0x7fff001feeb3 = 0xbb;
    *(uint8_t*)0x7fff001feeb2 = 0xbe;
    *(uint8_t*)0x7fff001feeb1 = 0xfe;
    *(uint64_t*)0x7fff001feeb0 = v10409;

    // 0x1419409c9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feebf = 0x5e;
    *(uint8_t*)0x7fff001feebe = 0xb9;
    *(uint8_t*)0x7fff001feebd = 0xcb;
    *(uint8_t*)0x7fff001feebc = 0x54;
    *(uint8_t*)0x7fff001feebb = 0x2e;
    *(uint8_t*)0x7fff001feeba = 0xfc;
    *(uint8_t*)0x7fff001feeb9 = 0x3a;
    *(uint64_t*)0x7fff001feeb8 = v10496;

    // 0x1419409de: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fef00 = v10520;

    // 0x141940b30: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v10920;

    // 0x141940ba6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feef7 = 0x2;
    *(uint8_t*)0x7fff001feef6 = 0xbd;
    *(uint8_t*)0x7fff001feef5 = 0x91;
    *(uint8_t*)0x7fff001feef4 = 0x8c;
    *(uint8_t*)0x7fff001feef3 = 0x97;
    *(uint8_t*)0x7fff001feef2 = 0x33;
    *(uint8_t*)0x7fff001feef1 = 0x81;
    *(uint64_t*)0x7fff001feef0 = v11090;

    // 0x141940bdc: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v11142;

    // 0x141940cbb: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fef2f = 0x2;
    *(uint8_t*)0x7fff001fef2e = 0xbd;
    *(uint8_t*)0x7fff001fef2d = 0x91;
    *(uint8_t*)0x7fff001fef2c = 0x8c;
    *(uint8_t*)0x7fff001fef2b = 0x97;
    *(uint8_t*)0x7fff001fef2a = 0x33;
    *(uint8_t*)0x7fff001fef29 = 0x81;
    *(uint64_t*)0x7fff001fef28 = v11409;

    // 0x141940cbf: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fef37 = t382;
    *(uint8_t*)0x7fff001fef36 = t383;
    *(uint8_t*)0x7fff001fef35 = t384;
    *(uint8_t*)0x7fff001fef34 = t385;
    *(uint8_t*)0x7fff001fef33 = t386;
    *(uint8_t*)0x7fff001fef32 = t387;
    *(uint8_t*)0x7fff001fef31 = t388;
    *(uint64_t*)0x7fff001fef30 = v11273;

    // 0x141940cc4: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001ff01f = t389;
    *(uint8_t*)0x7fff001ff01e = t390;
    *(uint8_t*)0x7fff001ff01d = t391;
    *(uint8_t*)0x7fff001ff01c = t392;
    *(uint8_t*)0x7fff001ff01b = t393;
    *(uint8_t*)0x7fff001ff01a = t394;
    *(uint8_t*)0x7fff001ff019 = t395;
    *(uint64_t*)0x7fff001ff018 = v11365;

    // 0x141940ce1: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v11473;

    // 0x141940d31: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001ff09f = t396;
    *(uint8_t*)0x7fff001ff09e = t397;
    *(uint8_t*)0x7fff001ff09d = t398;
    *(uint8_t*)0x7fff001ff09c = t399;
    *(uint8_t*)0x7fff001ff09b = t400;
    *(uint8_t*)0x7fff001ff09a = t401;
    *(uint8_t*)0x7fff001ff099 = t402;
    *(uint64_t*)0x7fff001ff098 = v11560;

    // 0x141940d68: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff0c7 = 0x6;
    *(uint8_t*)0x7fff001ff0c6 = 0xbc;
    *(uint8_t*)0x7fff001ff0c5 = 0x8e;
    *(uint8_t*)0x7fff001ff0c4 = 0xfd;
    *(uint8_t*)0x7fff001ff0c3 = 0xd;
    *(uint8_t*)0x7fff001ff0c2 = 0x11;
    *(uint8_t*)0x7fff001ff0c1 = 0xa5;
    *(uint64_t*)0x7fff001ff0c0 = v11623;

    // 0x14040a172: call 0x14038d18e
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x40;
    *(uint8_t*)0x7fff001fef21 = 0xa1;
    *(uint64_t*)0x7fff001fef20 = 0x14040a177;
```
