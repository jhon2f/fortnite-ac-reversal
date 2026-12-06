# Devirtualized pseudocode — chain bdll_1803bb9da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bb9da` |
| seed | `0x77ae7298472800bd` |
| insns_emulated | `3432` |
| expected_insns | `726` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808af4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 753 |
| raw mem_writes | 6250 |
| stmts after lifting | 1921 |
| constant-only writes before fold | 1085 |
| constant-only writes after fold  | 1085 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 552 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808af6
```

## CSE common sub-expressions

```
    t1 = (v2945 ^ v2057)
    t2 = (v3619 ^ v3617)
    t3 = (v3623 * v3617)
    t4 = (v3634 >> 0x3c)
    t5 = (v3643 >> 0x20)
    t6 = (v3645 >> (zext<64>(extract<7:0>(v3636)) & 0x3f))
    t7 = (v3652 ^ v3630)
    t8 = (v3670 ^ v3668)
    t9 = (v3672 * v3668)
   t10 = (v3683 >> 0x3c)
   t11 = (v3692 >> 0x20)
   t12 = (v3694 >> (zext<64>(extract<7:0>(v3685)) & 0x3f))
   t13 = (v3666 * v3617)
   t14 = (v3701 ^ v3679)
   t15 = (v3712 * v3668)
   t16 = (v3719 ^ v3708)
   t17 = (v3732 ^ v3730)
   t18 = (v3745 * v3730)
   t19 = (v3756 >> 0x3c)
   t20 = (v3765 >> 0x20)
   t21 = (v3767 >> (zext<64>(extract<7:0>(v3758)) & 0x3f))
   t22 = (v3781 ^ v3723)
   t23 = (v3774 ^ v3752)
   t24 = (v3790 * v3730)
   t25 = (v3797 ^ v3708)
   t26 = (v3819 ^ v3801)
   t27 = (v3821 | v3783)
   t28 = (v3837 ^ v3835)
   t29 = (v3839 * v3835)
   t30 = (v3850 >> 0x3c)
   t31 = (v3859 >> 0x20)
   t32 = (v3861 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
   t33 = (v3868 ^ v3846)
   t34 = (v3875 * v3835)
   t35 = (v3882 ^ v3708)
   t36 = (v3893 ^ v3886)
   t37 = (v3895 | v3828)
   t38 = concat(0x0, ((v3923 == 1) ? 0x1 : 0x0))
   t39 = (v4026 >> 0x9)
   t40 = -(v4039)
   t41 = (v4389 + v4370)
   t42 = (v5000 ^ v4996)
   t43 = (v5002 * v4996)
   t44 = (v5013 >> 0x3c)
   t45 = (v5022 >> 0x20)
   t46 = (v5024 >> (zext<64>(extract<7:0>(v5015)) & 0x3f))
   t47 = (v5031 ^ v5009)
   t48 = (v5042 * v4996)
   t49 = (v5049 ^ v3708)
   t50 = (v5060 + v5053)
   t51 = (v5113 + v5105)
   t52 = zext<?>(v5191)
   t53 = (v5267 * v4998)
   t54 = (v5230 & v5288)
   t55 = (v5288 >> 0xe)
   t56 = -(v5192)
   t57 = (v5304 + v4998)
   t58 = (v5297 + v5304)
   t59 = (v5269 + v5304)
   t60 = (v5578 - v5580)
   t61 = (v5602 * v5604)
   t62 = (v5604 - v5594)
   t63 = (v5606 - v5594)
   t64 = (v5290 + v5725)
   t65 = (v5745 * v5747)
   t66 = (v5747 - v5715)
   t67 = (v5761 + v5769)
   t68 = (v5749 + v5725)
   t69 = (v6059 - v6057)
   t70 = (v6559 * v6557)
   t71 = (v6565 >> 0x20)
   t72 = (v6574 >> 0x3c)
   t73 = zext<?>(v6585)
   t74 = (v6583 >> (zext<64>(extract<7:0>(v6576)) & 0x3f))
   t75 = (v6588 ^ v6561)
   t76 = (v6595 * v6557)
   t77 = (v6602 ^ v6555)
   t78 = (v6553 << 0x9)
   t79 = (v6613 | v6389)
   t80 = zext<?>(v6628)
   t81 = (v6567 >> (zext<64>(extract<7:0>(v6576)) & 0x3f))
   t82 = (v6561 ^ v6631)
   t83 = (v6638 * v6557)
   t84 = (v6645 ^ v6555)
   t85 = (v6656 * v6606)
   t86 = -(v6658)
   t87 = (v6674 * v6606)
   t88 = -(v6676)
   t89 = (v6692 * v6606)
   t90 = -(v6694)
   t91 = (v6710 * v6606)
   t92 = -(v6712)
   t93 = (v6728 * v6649)
   t94 = (v6734 ^ v6555)
   t95 = (v6736 ^ v6730)
   t96 = (v6750 * v6606)
   t97 = (v6756 - v6752)
   t98 = extract<63:56>(v2059)
   t99 = extract<55:48>(v2059)
  t100 = extract<47:40>(v2059)
  t101 = extract<39:32>(v2059)
  t102 = extract<31:24>(v2059)
  t103 = extract<23:16>(v2059)
  t104 = extract<15:8>(v2059)
  t105 = extract<63:56>(v2050)
  t106 = extract<55:48>(v2050)
  t107 = extract<47:40>(v2050)
  t108 = extract<39:32>(v2050)
  t109 = extract<31:24>(v2050)
  t110 = extract<23:16>(v2050)
  t111 = extract<15:8>(v2050)
  t112 = extract<63:56>(v2056)
  t113 = extract<55:48>(v2056)
  t114 = extract<47:40>(v2056)
  t115 = extract<39:32>(v2056)
  t116 = extract<31:24>(v2056)
  t117 = extract<23:16>(v2056)
  t118 = extract<15:8>(v2056)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2049)
  t127 = extract<55:48>(v2049)
  t128 = extract<47:40>(v2049)
  t129 = extract<39:32>(v2049)
  t130 = extract<31:24>(v2049)
  t131 = extract<23:16>(v2049)
  t132 = extract<15:8>(v2049)
  t133 = extract<63:56>(v2055)
  t134 = extract<55:48>(v2055)
  t135 = extract<47:40>(v2055)
  t136 = extract<39:32>(v2055)
  t137 = extract<31:24>(v2055)
  t138 = extract<23:16>(v2055)
  t139 = extract<15:8>(v2055)
  t140 = extract<63:56>(v2054)
  t141 = extract<55:48>(v2054)
  t142 = extract<47:40>(v2054)
  t143 = extract<39:32>(v2054)
  t144 = extract<31:24>(v2054)
  t145 = extract<23:16>(v2054)
  t146 = extract<15:8>(v2054)
  t147 = extract<63:56>(v2051)
  t148 = extract<55:48>(v2051)
  t149 = extract<47:40>(v2051)
  t150 = extract<39:32>(v2051)
  t151 = extract<31:24>(v2051)
  t152 = extract<23:16>(v2051)
  t153 = extract<15:8>(v2051)
  t154 = extract<63:56>(v2247)
  t155 = extract<55:48>(v2247)
  t156 = extract<47:40>(v2247)
  t157 = extract<39:32>(v2247)
  t158 = extract<31:24>(v2247)
  t159 = extract<23:16>(v2247)
  t160 = extract<15:8>(v2247)
  t161 = extract<63:56>(v2058)
  t162 = extract<55:48>(v2058)
  t163 = extract<47:40>(v2058)
  t164 = extract<39:32>(v2058)
  t165 = extract<31:24>(v2058)
  t166 = extract<23:16>(v2058)
  t167 = extract<15:8>(v2058)
  t168 = extract<63:56>(v2053)
  t169 = extract<55:48>(v2053)
  t170 = extract<47:40>(v2053)
  t171 = extract<39:32>(v2053)
  t172 = extract<31:24>(v2053)
  t173 = extract<23:16>(v2053)
  t174 = extract<15:8>(v2053)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2953)
  t183 = extract<55:48>(v2953)
  t184 = extract<47:40>(v2953)
  t185 = extract<39:32>(v2953)
  t186 = extract<31:24>(v2953)
  t187 = extract<23:16>(v2953)
  t188 = extract<15:8>(v2953)
  t189 = extract<63:56>(v3621)
  t190 = extract<55:48>(v3621)
  t191 = extract<47:40>(v3621)
  t192 = extract<39:32>(v3621)
  t193 = extract<31:24>(v3621)
  t194 = extract<23:16>(v3621)
  t195 = extract<15:8>(v3621)
  t196 = extract<63:56>(v3708)
  t197 = extract<55:48>(v3708)
  t198 = extract<47:40>(v3708)
  t199 = extract<39:32>(v3708)
  t200 = extract<31:24>(v3708)
  t201 = extract<23:16>(v3708)
  t202 = extract<15:8>(v3708)
  t203 = extract<63:56>(v4026)
  t204 = extract<55:48>(v4026)
  t205 = extract<47:40>(v4026)
  t206 = extract<39:32>(v4026)
  t207 = extract<31:24>(v4026)
  t208 = extract<23:16>(v4026)
  t209 = extract<15:8>(v4026)
  t210 = extract<63:56>(v4039)
  t211 = extract<55:48>(v4039)
  t212 = extract<47:40>(v4039)
  t213 = extract<39:32>(v4039)
  t214 = extract<31:24>(v4039)
  t215 = extract<23:16>(v4039)
  t216 = extract<15:8>(v4039)
  t217 = extract<63:56>(v4370)
  t218 = extract<55:48>(v4370)
  t219 = extract<47:40>(v4370)
  t220 = extract<39:32>(v4370)
  t221 = extract<31:24>(v4370)
  t222 = extract<23:16>(v4370)
  t223 = extract<15:8>(v4370)
  t224 = extract<63:56>(v4391)
  t225 = extract<55:48>(v4391)
  t226 = extract<47:40>(v4391)
  t227 = extract<39:32>(v4391)
  t228 = extract<31:24>(v4391)
  t229 = extract<23:16>(v4391)
  t230 = extract<15:8>(v4391)
  t231 = extract<63:56>(v4410)
  t232 = extract<55:48>(v4410)
  t233 = extract<47:40>(v4410)
  t234 = extract<39:32>(v4410)
  t235 = extract<31:24>(v4410)
  t236 = extract<23:16>(v4410)
  t237 = extract<15:8>(v4410)
  t238 = extract<63:56>(v4550)
  t239 = extract<55:48>(v4550)
  t240 = extract<47:40>(v4550)
  t241 = extract<39:32>(v4550)
  t242 = extract<31:24>(v4550)
  t243 = extract<23:16>(v4550)
  t244 = extract<15:8>(v4550)
  t245 = extract<63:56>(v4576)
  t246 = extract<55:48>(v4576)
  t247 = extract<47:40>(v4576)
  t248 = extract<39:32>(v4576)
  t249 = extract<31:24>(v4576)
  t250 = extract<23:16>(v4576)
  t251 = extract<15:8>(v4576)
  t252 = extract<63:56>(v4589)
  t253 = extract<55:48>(v4589)
  t254 = extract<47:40>(v4589)
  t255 = extract<39:32>(v4589)
  t256 = extract<31:24>(v4589)
  t257 = extract<23:16>(v4589)
  t258 = extract<15:8>(v4589)
  t259 = extract<63:56>(v4602)
  t260 = extract<55:48>(v4602)
  t261 = extract<47:40>(v4602)
  t262 = extract<39:32>(v4602)
  t263 = extract<31:24>(v4602)
  t264 = extract<23:16>(v4602)
  t265 = extract<15:8>(v4602)
  t266 = extract<63:56>(v4615)
  t267 = extract<55:48>(v4615)
  t268 = extract<47:40>(v4615)
  t269 = extract<39:32>(v4615)
  t270 = extract<31:24>(v4615)
  t271 = extract<23:16>(v4615)
  t272 = extract<15:8>(v4615)
  t273 = extract<63:56>(v4630)
  t274 = extract<55:48>(v4630)
  t275 = extract<47:40>(v4630)
  t276 = extract<39:32>(v4630)
  t277 = extract<31:24>(v4630)
  t278 = extract<23:16>(v4630)
  t279 = extract<15:8>(v4630)
  t280 = extract<63:56>(v5062)
  t281 = extract<55:48>(v5062)
  t282 = extract<47:40>(v5062)
  t283 = extract<39:32>(v5062)
  t284 = extract<31:24>(v5062)
  t285 = extract<23:16>(v5062)
  t286 = extract<15:8>(v5062)
  t287 = (0x1ff & extract<31:0>(v4026))
  t288 = extract<63:56>(v5544)
  t289 = extract<55:48>(v5544)
  t290 = extract<47:40>(v5544)
  t291 = extract<39:32>(v5544)
  t292 = extract<31:24>(v5191)
  t293 = extract<23:16>(v5191)
  t294 = extract<15:8>(v5191)
  t295 = extract<63:56>(v5680)
  t296 = extract<55:48>(v5680)
  t297 = extract<47:40>(v5680)
  t298 = extract<39:32>(v5680)
  t299 = extract<31:24>(v5680)
  t300 = extract<23:16>(v5680)
  t301 = extract<15:8>(v5680)
  t302 = extract<63:56>(v6080)
  t303 = extract<55:48>(v6080)
  t304 = extract<47:40>(v6080)
  t305 = extract<39:32>(v6080)
  t306 = extract<31:24>(v6080)
  t307 = extract<23:16>(v6080)
  t308 = extract<15:8>(v6080)
  t309 = extract<63:56>(v6152)
  t310 = extract<55:48>(v6152)
  t311 = extract<47:40>(v6152)
  t312 = extract<39:32>(v6152)
  t313 = extract<31:24>(v6152)
  t314 = extract<23:16>(v6152)
  t315 = extract<15:8>(v6152)
  t316 = extract<63:56>(v6171)
  t317 = extract<55:48>(v6171)
  t318 = extract<47:40>(v6171)
  t319 = extract<39:32>(v6171)
  t320 = extract<31:24>(v6171)
  t321 = extract<23:16>(v6171)
  t322 = extract<15:8>(v6171)
  t323 = extract<63:56>(v6405)
  t324 = extract<55:48>(v6405)
  t325 = extract<47:40>(v6405)
  t326 = extract<39:32>(v6405)
  t327 = extract<31:24>(v6405)
  t328 = extract<23:16>(v6405)
  t329 = extract<15:8>(v6405)
  t330 = extract<63:56>(v6409)
  t331 = extract<55:48>(v6409)
  t332 = extract<47:40>(v6409)
  t333 = extract<39:32>(v6409)
  t334 = extract<31:24>(v6409)
  t335 = extract<23:16>(v6409)
  t336 = extract<15:8>(v6409)
  t337 = extract<63:56>(v6429)
  t338 = extract<55:48>(v6429)
  t339 = extract<47:40>(v6429)
  t340 = extract<39:32>(v6429)
  t341 = extract<31:24>(v6429)
  t342 = extract<23:16>(v6429)
  t343 = extract<15:8>(v6429)
  t344 = extract<63:56>(v6425)
  t345 = extract<55:48>(v6425)
  t346 = extract<47:40>(v6425)
  t347 = extract<39:32>(v6425)
  t348 = extract<31:24>(v6425)
  t349 = extract<23:16>(v6425)
  t350 = extract<15:8>(v6425)
  t351 = extract<63:56>(v6383)
  t352 = extract<55:48>(v6383)
  t353 = extract<47:40>(v6383)
  t354 = extract<39:32>(v6383)
  t355 = extract<31:24>(v6383)
  t356 = extract<23:16>(v6383)
  t357 = extract<15:8>(v6383)
  t358 = extract<63:56>(v6417)
  t359 = extract<55:48>(v6417)
  t360 = extract<47:40>(v6417)
  t361 = extract<39:32>(v6417)
  t362 = extract<31:24>(v6417)
  t363 = extract<23:16>(v6417)
  t364 = extract<15:8>(v6417)
  t365 = extract<31:0>(v6576)
  t366 = extract<7:0>(v6752)
  t367 = (0x2 * extract<7:0>(v6752))
  t368 = (0x3 * extract<7:0>(v6752))
  t369 = (0x4 * extract<7:0>(v6752))
  t370 = (0x5 * extract<7:0>(v6752))
  t371 = (0x6 * extract<7:0>(v6752))
  t372 = (0x7 * extract<7:0>(v6752))
  t373 = (0x8 * extract<7:0>(v6752))
  t374 = (0x9 * extract<7:0>(v6752))
  t375 = (0xa * extract<7:0>(v6752))
  t376 = (0xb * extract<7:0>(v6752))
  t377 = (0xc * extract<7:0>(v6752))
  t378 = (0xd * extract<7:0>(v6752))
  t379 = (0xe * extract<7:0>(v6752))
  t380 = (0xf * extract<7:0>(v6752))
  t381 = (0x10 * extract<7:0>(v6752))
  t382 = (0x11 * extract<7:0>(v6752))
  t383 = (0x12 * extract<7:0>(v6752))
  t384 = (0x13 * extract<7:0>(v6752))
  t385 = (0x14 * extract<7:0>(v6752))
  t386 = (0x15 * extract<7:0>(v6752))
  t387 = (0x16 * extract<7:0>(v6752))
  t388 = (0x17 * extract<7:0>(v6752))
  t389 = (0x18 * extract<7:0>(v6752))
  t390 = (0x19 * extract<7:0>(v6752))
  t391 = (0x1a * extract<7:0>(v6752))
  t392 = (0x1b * extract<7:0>(v6752))
  t393 = (0x1c * extract<7:0>(v6752))
  t394 = (0x1d * extract<7:0>(v6752))
  t395 = (0x1e * extract<7:0>(v6752))
  t396 = (0x1f * extract<7:0>(v6752))
  t397 = (0x20 * extract<7:0>(v6752))
  t398 = (0x21 * extract<7:0>(v6752))
  t399 = (0x22 * extract<7:0>(v6752))
  t400 = (0x23 * extract<7:0>(v6752))
  t401 = (0x24 * extract<7:0>(v6752))
  t402 = (0x25 * extract<7:0>(v6752))
  t403 = (0x26 * extract<7:0>(v6752))
  t404 = (0x27 * extract<7:0>(v6752))
  t405 = (0x28 * extract<7:0>(v6752))
  t406 = (0x29 * extract<7:0>(v6752))
  t407 = (0x2a * extract<7:0>(v6752))
  t408 = (0x2b * extract<7:0>(v6752))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c760ea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1801acb58: mov rbp, rsp
    rbp = v2770;

    // 0x1801acb62: mov r14, r12
    r14 = v2673;

    // 0x1801acb65: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1801acba0: mov r13, qword ptr [r14 + 0x170]
    r13 = v2411;

    // 0x1801acbf5: imul rdi, rax
    rdi = v2922;

    // 0x1801acc13: xor rcx, qword ptr [r14 + 0x178]
    rcx = t1;

    // 0x1801acc28: mov r10, r13
    r10 = v2847;

    // 0x1801acc2b: xor r10, r9
    r10 = v2971;

    // 0x1801acc32: mov rcx, r10
    rcx = v2982;

    // 0x1801acc39: mov rax, r10
    rax = v2982;

    // 0x1801acc5b: mov r9, r13
    r9 = v2847;

    // 0x1801acc5e: xor r9, rsi
    r9 = v3041;

    // 0x1801acc65: mov rcx, r9
    rcx = v3052;

    // 0x1801acc6c: mov r10, r9
    r10 = v3052;

    // 0x1801acc97: mov r10, r13
    r10 = v2847;

    // 0x1801acc9a: xor r10, rsi
    r10 = v3108;

    // 0x1801acca1: mov rcx, r10
    rcx = v3119;

    // 0x1801acca8: mov r11, r10
    r11 = v3119;

    // 0x1801accdc: mov r10, r13
    r10 = v2847;

    // 0x1801accdf: xor r10, r9
    r10 = v3191;

    // 0x1801acce6: mov rcx, r10
    rcx = v3202;

    // 0x1801acced: mov r11, r10
    r11 = v3202;

    // 0x1801acd15: mov rdi, r9
    rdi = v3266;

    // 0x1801acd22: mov r11, r13
    r11 = v2847;

    // 0x1801acd25: xor r11, r10
    r11 = v3270;

    // 0x1801acd2c: mov rcx, r11
    rcx = v3281;

    // 0x1801acd33: mov r9, r11
    r9 = v3281;

    // 0x1801acd54: mov r10, r13
    r10 = v2847;

    // 0x1801acd57: xor r10, rsi
    r10 = v3339;

    // 0x1801acd5e: mov rcx, r10
    rcx = v3350;

    // 0x1801acd65: mov r11, r10
    r11 = v3350;

    // 0x1801acd79: mov rbx, r11
    rbx = v3386;

    // 0x1801acd93: mov r10, r13
    r10 = v2847;

    // 0x1801acd96: xor r10, r9
    r10 = v3408;

    // 0x1801acd9d: mov rcx, r10
    rcx = v3419;

    // 0x1801acda4: mov r11, r10
    r11 = v3419;

    // 0x1801acdb8: mov rdi, rbx
    rdi = v3397;

    // 0x1801acddc: mov r9, r13
    r9 = v2847;

    // 0x1801acddf: xor r9, rsi
    r9 = v3497;

    // 0x1801acde6: mov rcx, r9
    rcx = v3508;

    // 0x1801acded: mov r10, r9
    r10 = v3508;

    // 0x1801ace34: mov rcx, qword ptr [r14 + 0x38]
    rcx = v2050;

    // 0x1801ace42: mov r9, rcx
    r9 = v3615;

    // 0x1801ace45: mov r11, rcx
    r11 = v3615;

    // 0x1801ace48: xor r9, rsi
    r9 = t2;

    // 0x1801ace4b: imul r9, rsi
    r9 = t3;

    // 0x1801ace4f: mov rcx, r9
    rcx = v3630;

    // 0x1801ace52: shr rcx, 0x3c
    rcx = t4;

    // 0x1801ace56: mov r10, r9
    r10 = v3630;

    // 0x1801ace59: shr r10, 0x20
    r10 = t5;

    // 0x1801ace5d: shr r10, cl
    r10 = t6;

    // 0x1801ace60: xor r10, r9
    r10 = t7;

    // 0x1801ace63: mov r15, r10
    r15 = v3659;

    // 0x1801ace70: mov rbx, r11
    rbx = v3621;

    // 0x1801ace73: xor rbx, r10
    rbx = t8;

    // 0x1801ace76: imul rbx, r10
    rbx = t9;

    // 0x1801ace7a: mov rcx, rbx
    rcx = v3679;

    // 0x1801ace7d: shr rcx, 0x3c
    rcx = t10;

    // 0x1801ace81: mov r9, rbx
    r9 = v3679;

    // 0x1801ace84: shr r9, 0x20
    r9 = t11;

    // 0x1801ace88: shr r9, cl
    r9 = t12;

    // 0x1801ace8b: imul r15, rsi
    r15 = t13;

    // 0x1801ace8f: xor r9, rbx
    r9 = t14;

    // 0x1801ace92: imul r9, r10
    r9 = t15;

    // 0x1801ace96: xor r9, r15
    r9 = t16;

    // 0x1801acea3: mov r10, r11
    r10 = v3621;

    // 0x1801aceaa: xor r10, rsi
    r10 = t17;

    // 0x1801acead: imul r10, rsi
    r10 = t18;

    // 0x1801aceb1: mov rcx, r10
    rcx = v3752;

    // 0x1801aceb4: shr rcx, 0x3c
    rcx = t19;

    // 0x1801aceb8: mov rbx, r10
    rbx = v3752;

    // 0x1801acebb: shr rbx, 0x20
    rbx = t20;

    // 0x1801acebf: shr rbx, cl
    rbx = t21;

    // 0x1801acecc: xor rcx, r9
    rcx = t22;

    // 0x1801acecf: xor rbx, r10
    rbx = t23;

    // 0x1801aced2: imul rbx, rsi
    rbx = t24;

    // 0x1801aced6: xor rbx, r15
    rbx = t25;

    // 0x1801acee7: xor rsi, rbx
    rsi = t26;

    // 0x1801aceea: or rsi, rcx
    rsi = t27;

    // 0x1801acef7: mov r10, r11
    r10 = v3621;

    // 0x1801acefa: xor r10, r9
    r10 = t28;

    // 0x1801acefd: imul r10, r9
    r10 = t29;

    // 0x1801acf01: mov rcx, r10
    rcx = v3846;

    // 0x1801acf04: shr rcx, 0x3c
    rcx = t30;

    // 0x1801acf08: mov rbx, r10
    rbx = v3846;

    // 0x1801acf0b: shr rbx, 0x20
    rbx = t31;

    // 0x1801acf0f: shr rbx, cl
    rbx = t32;

    // 0x1801acf12: xor rbx, r10
    rbx = t33;

    // 0x1801acf15: imul rbx, r9
    rbx = t34;

    // 0x1801acf19: xor rbx, r15
    rbx = t35;

    // 0x1801acf26: xor r9, rbx
    r9 = t36;

    // 0x1801acf30: or r9, rsi
    r9 = t37;

    // 0x1801acf33: sete bl
    rbx = t38;

    // 0x1801acf49: or r8, qword ptr [rbp - 8]
    r8 = v2822;

    // 0x1801acf54: or rdx, rcx
    rdx = v3965;

    // 0x1801acf6b: mov r15, r14
    r15 = v2792;

    // 0x1801acf6e: mov rsi, qword ptr [r14 + 0xa0]
    rsi = v2055;

    // 0x1801acf79: shr rsi, cl
    rsi = t39;

    // 0x1801acf7c: or r8, rdi
    r8 = v3958;

    // 0x1801acf7f: or r8, rdx
    r8 = v4046;

    // 0x1801acf8c: imul rdx, r8
    rdx = v4060;

    // 0x1801acf9a: mov r10, r13
    r10 = v2847;

    // 0x1801acf9d: xor r10, r9
    r10 = v4066;

    // 0x1801acfa4: mov rcx, r10
    rcx = v4077;

    // 0x1801acfab: mov rbx, r10
    rbx = v4077;

    // 0x1801acfc2: mov r11, rcx
    r11 = v4108;

    // 0x1801acfd6: mov r10, r13
    r10 = v2847;

    // 0x1801acfd9: xor r10, r9
    r10 = v4129;

    // 0x1801acfe0: mov rcx, r10
    rcx = v4140;

    // 0x1801acfe7: mov rdx, r10
    rdx = v4140;

    // 0x1801acff4: mov rdi, rbx
    rdi = v4169;

    // 0x1801ad00f: mov r10, r13
    r10 = v2847;

    // 0x1801ad012: xor r10, r9
    r10 = v4200;

    // 0x1801ad019: mov rcx, r10
    rcx = v4211;

    // 0x1801ad020: mov rax, r10
    rax = v4211;

    // 0x1801ad04b: mov r9, r13
    r9 = v2847;

    // 0x1801ad04e: xor r9, rdx
    r9 = v4267;

    // 0x1801ad055: mov rcx, r9
    rcx = v4278;

    // 0x1801ad05c: mov rbx, r9
    rbx = v4278;

    // 0x1801ad07d: mov r14, qword ptr [rbp - 0x28]
    r14 = v3310;

    // 0x1801ad081: mov r9, r14
    r9 = v4334;

    // 0x1801ad0a4: sub rdx, rsi
    rdx = t40;

    // 0x1801ad0ab: mov rsi, qword ptr [r15 + 0xc8]
    rsi = v2051;

    // 0x1801ad0b2: add rsi, rdx
    rsi = t41;

    // 0x1801ad0bc: imul r11, qword ptr [r15 + 0x120]
    r11 = v2058;

    // 0x1801ad0c4: mov rdx, r15
    rdx = v4024;

    // 0x1801ad0f5: sub r15, r9
    r15 = v4463;

    // 0x1801ad10c: mov r14, r13
    r14 = v2847;

    // 0x1801ad10f: xor r14, r10
    r14 = v4486;

    // 0x1801ad116: mov rcx, r14
    rcx = v4497;

    // 0x1801ad11d: mov r12, r14
    r12 = v4497;

    // 0x1801ad124: shr r12, cl
    r12 = v4512;

    // 0x1801ad12e: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x1801ad135: mov rcx, qword ptr [rdx + 8]
    rcx = v2059;

    // 0x1801ad140: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x1801ad14b: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x1801ad156: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x1801ad164: mov rcx, qword ptr [rdx + 0xb8]
    rcx = v2054;

    // 0x1801ad172: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2247;

    // 0x1801ad18a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2953;

    // 0x1801ad18e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3011;

    // 0x1801ad1ce: mov r10, r13
    r10 = v2847;

    // 0x1801ad1d1: xor r10, rdi
    r10 = v4706;

    // 0x1801ad1d8: mov rcx, r10
    rcx = v4717;

    // 0x1801ad1df: mov rbx, r10
    rbx = v4717;

    // 0x1801ad1f3: add r15, r9
    r15 = v4437;

    // 0x1801ad1f6: sub rbx, r15
    rbx = v4757;

    // 0x1801ad210: imul rcx, r8
    rcx = v4790;

    // 0x1801ad237: xor r13, rsi
    r13 = v4838;

    // 0x1801ad23e: mov rcx, r13
    rcx = v4847;

    // 0x1801ad245: mov r11, r13
    r11 = v4847;

    // 0x1801ad253: add rax, r15
    rax = v4764;

    // 0x1801ad264: mov r15, qword ptr [rbp - 0x90]
    r15 = v2794;

    // 0x1801ad278: sub rdx, rax
    rdx = v4917;

    // 0x1801ad286: mov rcx, r11
    rcx = v4899;

    // 0x1801ad289: sub rcx, rax
    rcx = v4944;

    // 0x1801ad28c: sub rcx, rdx
    rcx = v4946;

    // 0x1801ad2a5: add rsi, rax
    rsi = v4880;

    // 0x1801ad2b2: sub r9, rsi
    r9 = v4986;

    // 0x1801ad2bf: mov r13, qword ptr [rbp - 0x10]
    r13 = v3621;

    // 0x1801ad2c3: mov r14, r13
    r14 = v4998;

    // 0x1801ad2c6: xor r14, rbx
    r14 = t42;

    // 0x1801ad2c9: imul r14, rbx
    r14 = t43;

    // 0x1801ad2cd: mov rcx, r14
    rcx = v5009;

    // 0x1801ad2d0: shr rcx, 0x3c
    rcx = t44;

    // 0x1801ad2d4: mov r8, r14
    r8 = v5009;

    // 0x1801ad2d7: shr r8, 0x20
    r8 = t45;

    // 0x1801ad2db: shr r8, cl
    r8 = t46;

    // 0x1801ad2e3: xor r8, r14
    r8 = t47;

    // 0x1801ad2e6: imul r8, rbx
    r8 = t48;

    // 0x1801ad2ea: xor r8, qword ptr [rbp - 0x48]
    r8 = t49;

    // 0x1801ad2f8: add rcx, r8
    rcx = t50;

    // 0x1801ad2ff: sub r8, rax
    r8 = v5053;

    // 0x1801ad302: sub r8, rdx
    r8 = v5081;

    // 0x1801ad305: sub r8, rdi
    r8 = v5089;

    // 0x1801ad308: sub r8, r9
    r8 = v5097;

    // 0x1801ad315: add rax, r8
    rax = t51;

    // 0x1801ad318: add rsi, qword ptr [rbp - 8]
    rsi = v4537;

    // 0x1801ad31c: add rsi, r9
    rsi = v5123;

    // 0x1801ad331: add rcx, rax
    rcx = v5141;

    // 0x1801ad338: mov rcx, r15
    rcx = v4908;

    // 0x1801ad349: and esi, dword ptr [rbp - 0x78]
    rsi = t52;

    // 0x1801ad34c: mov r14, qword ptr [rbp - 0x28]
    r14 = v3310;

    // 0x1801ad350: mov rax, r14
    rax = v5199;

    // 0x1801ad3b8: imul rax, r13
    rax = t53;

    // 0x1801ad3c2: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4615;

    // 0x1801ad3c9: and r9, rbx
    r9 = t54;

    // 0x1801ad3cc: shr rbx, cl
    rbx = t55;

    // 0x1801ad3cf: sub r8, rsi
    r8 = t56;

    // 0x1801ad3d2: lea rdx, [r8 + r13]
    rdx = t57;

    // 0x1801ad3d6: add rbx, r8
    rbx = t58;

    // 0x1801ad3d9: add rax, r8
    rax = t59;

    // 0x1801ad3dc: add rdi, rsi
    rdi = v5192;

    // 0x1801ad3df: mov r10, qword ptr [rbp - 0x58]
    r10 = v4445;

    // 0x1801ad3e7: sub rdx, rbx
    rdx = v5312;

    // 0x1801ad3ea: sub rax, rbx
    rax = v5322;

    // 0x1801ad3ed: add rdi, rbx
    rdi = v5330;

    // 0x1801ad3f0: mov r13, r10
    r13 = v5338;

    // 0x1801ad3f3: or r13, r14
    r13 = v5199;

    // 0x1801ad404: mov r12, qword ptr [rbp - 0x60]
    r12 = v3578;

    // 0x1801ad408: or r13, r12
    r13 = v5383;

    // 0x1801ad40b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4688;

    // 0x1801ad40f: or r13, rsi
    r13 = v5392;

    // 0x1801ad412: mov r14, r12
    r14 = v5383;

    // 0x1801ad415: or r14, rsi
    r14 = v5392;

    // 0x1801ad426: add rcx, r8
    rcx = v5421;

    // 0x1801ad431: mov r14, r10
    r14 = v5338;

    // 0x1801ad434: sub r8, rcx
    r8 = v5379;

    // 0x1801ad441: add rcx, r8
    rcx = v5456;

    // 0x1801ad44c: or rsi, qword ptr [rbp - 0x18]
    rsi = v4927;

    // 0x1801ad450: mov rcx, rdx
    rcx = v5344;

    // 0x1801ad457: sub rax, rcx
    rax = v5352;

    // 0x1801ad45a: sub rdx, rcx
    rdx = v5344;

    // 0x1801ad45d: add rdi, rcx
    rdi = v5360;

    // 0x1801ad464: sub rdx, rax
    rdx = v5502;

    // 0x1801ad467: add rdi, rax
    rdi = v5510;

    // 0x1801ad46a: mov r10, qword ptr [rbp - 0x70]
    r10 = v3978;

    // 0x1801ad472: add rdi, rdx
    rdi = v5530;

    // 0x1801ad475: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4414;

    // 0x1801ad47c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5153;

    // 0x1801ad487: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4550;

    // 0x1801ad48e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4602;

    // 0x1801ad495: sub rdi, rax
    rdi = t60;

    // 0x1801ad49c: add rdi, rax
    rdi = v5580;

    // 0x1801ad4a9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4576;

    // 0x1801ad4b0: imul rax, rcx
    rax = t61;

    // 0x1801ad4b4: sub rcx, rdi
    rcx = t62;

    // 0x1801ad4b7: mov rdx, rsi
    rdx = v5481;

    // 0x1801ad4be: sub rax, rdi
    rax = t63;

    // 0x1801ad4c1: add rdi, rdx
    rdi = v5594;

    // 0x1801ad4c4: sub rax, rdx
    rax = v5624;

    // 0x1801ad4c7: sub rcx, rdx
    rcx = v5610;

    // 0x1801ad4ce: add rdi, rax
    rdi = v5632;

    // 0x1801ad4d1: sub rcx, rax
    rcx = v5648;

    // 0x1801ad4d8: add rcx, rdi
    rcx = v5660;

    // 0x1801ad4e9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5240;

    // 0x1801ad4f8: add rax, rdx
    rax = v5701;

    // 0x1801ad508: add r9, rdx
    r9 = t64;

    // 0x1801ad519: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4589;

    // 0x1801ad520: imul rdi, r14
    rdi = t65;

    // 0x1801ad524: sub r14, rax
    r14 = t66;

    // 0x1801ad527: sub r14, r9
    r14 = v5753;

    // 0x1801ad534: add r14, rcx
    r14 = t67;

    // 0x1801ad537: add rdi, rdx
    rdi = t68;

    // 0x1801ad53a: sub rdi, r9
    rdi = v5779;

    // 0x1801ad53d: add r9, rax
    r9 = v5715;

    // 0x1801ad544: sub rdi, rsi
    rdi = v5787;

    // 0x1801ad547: sub r14, rsi
    r14 = v5771;

    // 0x1801ad54a: add r9, rsi
    r9 = v5795;

    // 0x1801ad551: sub r14, rdi
    r14 = v5815;

    // 0x1801ad554: add r9, rdi
    r9 = v5823;

    // 0x1801ad568: add rax, r14
    rax = v5853;

    // 0x1801ad572: mov r14, rbx
    r14 = v5552;

    // 0x1801ad57f: mov rax, qword ptr [rbp - 0xc8]
    rax = v4169;

    // 0x1801ad589: mov r9, qword ptr [rbp - 0x18]
    r9 = v4927;

    // 0x1801ad591: add rsi, rax
    rsi = v5888;

    // 0x1801ad5ab: mov rax, qword ptr [rbp - 8]
    rax = v4537;

    // 0x1801ad5af: add rax, rdi
    rax = v5942;

    // 0x1801ad5c2: mov rax, qword ptr [rbp - 0x28]
    rax = v3310;

    // 0x1801ad5d4: sub r8, qword ptr [rbp - 0x10]
    r8 = v5448;

    // 0x1801ad5e2: add rcx, r8
    rcx = v5986;

    // 0x1801ad5e9: mov r11, r9
    r11 = v5898;

    // 0x1801ad5ec: sub r8, rcx
    r8 = v5978;

    // 0x1801ad5ef: add rdx, r8
    rdx = v5972;

    // 0x1801ad5f6: sub r8, rdx
    r8 = v6002;

    // 0x1801ad603: add r9, r8
    r9 = v6030;

    // 0x1801ad606: mov r8, qword ptr [rbp - 0x70]
    r8 = v3978;

    // 0x1801ad612: or r8, r11
    r8 = v6000;

    // 0x1801ad615: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4039;

    // 0x1801ad61c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4026;

    // 0x1801ad620: sub rbx, r15
    rbx = t69;

    // 0x1801ad623: or r13, r8
    r13 = v6050;

    // 0x1801ad62a: add r13, r15
    r13 = v6057;

    // 0x1801ad62d: mov rbx, r14
    rbx = v5884;

    // 0x1801ad649: mov r14, qword ptr [rbp - 0x68]
    r14 = v4370;

    // 0x1801ad652: mov r12, qword ptr [rbp - 0x30]
    r12 = v5403;

    // 0x1801ad656: or r12, r8
    r12 = v6050;

    // 0x1801ad659: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4391;

    // 0x1801ad660: sub r8, r14
    r8 = v6122;

    // 0x1801ad667: add r11, r15
    r11 = v6057;

    // 0x1801ad66a: add r11, r14
    r11 = v6136;

    // 0x1801ad66d: add r11, r8
    r11 = v6144;

    // 0x1801ad677: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4410;

    // 0x1801ad685: mov r8, qword ptr [rbp - 0x40]
    r8 = v4823;

    // 0x1801ad690: mov r8, qword ptr [rbp - 8]
    r8 = v4537;

    // 0x1801ad697: add rsi, rdi
    rsi = v6199;

    // 0x1801ad6a7: add rdi, r10
    rdi = v6217;

    // 0x1801ad6b1: mov r10, qword ptr [rbp - 0x50]
    r10 = v5062;

    // 0x1801ad6ba: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4563;

    // 0x1801ad6d1: add rsi, r10
    rsi = v6262;

    // 0x1801ad6db: add rax, rdi
    rax = v6250;

    // 0x1801ad6de: add rax, qword ptr [rbp - 0x48]
    rax = v6289;

    // 0x1801ad6e2: add rax, qword ptr [rbp - 0x10]
    rax = v6297;

    // 0x1801ad6e6: add rax, rcx
    rax = v6305;

    // 0x1801ad6e9: add rax, rdx
    rax = v6313;

    // 0x1801ad6ec: add rax, r9
    rax = v6321;

    // 0x1801ad700: mov r12, rbx
    r12 = v6088;

    // 0x1801ad70a: pop rbp
    rbp = v2057;

    // 0x18039a4a7: mov rsp, r12
    rsp = v6355;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5544;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5680;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5865;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6080;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6152;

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
    rsi = v6171;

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
    rax = v6184;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v6411;

    // 0x180185f4a: mov rdi, rcx
    rdi = v6397;

    // 0x180185f57: mov r15, rcx
    r15 = v6397;

    // 0x180185f5a: imul r15, r14
    r15 = t70;

    // 0x180185f5e: mov r13, r15
    r13 = v6561;

    // 0x180185f61: shr r13, 0x20
    r13 = t71;

    // 0x180185f65: mov rbx, r15
    rbx = v6561;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t72;

    // 0x180185f6c: mov r12, r13
    r12 = v6567;

    // 0x180185f6f: mov ecx, ebx
    rcx = t73;

    // 0x180185f71: shr r12, cl
    r12 = t74;

    // 0x180185f74: xor r12, r15
    r12 = t75;

    // 0x180185f77: imul r12, r14
    r12 = t76;

    // 0x180185f7b: xor r12, rdi
    r12 = t77;

    // 0x180185f7e: shl rsi, 9
    rsi = t78;

    // 0x180185f82: or rsi, r8
    rsi = t79;

    // 0x180185f97: mov ecx, ebx
    rcx = t80;

    // 0x180185f99: shr r13, cl
    r13 = t81;

    // 0x180185f9c: xor r15, r13
    r15 = t82;

    // 0x180185f9f: imul r15, r14
    r15 = t83;

    // 0x180185fa3: xor r15, rdi
    r15 = t84;

    // 0x180185fb0: imul rax, r12
    rax = t85;

    // 0x180185fbb: neg rax
    rax = t86;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t87;

    // 0x180185fd7: neg rax
    rax = t88;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t89;

    // 0x180185ff3: neg rax
    rax = t90;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t91;

    // 0x18018600f: neg rax
    rax = t92;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t93;

    // 0x18018602e: xor r8, rdi
    r8 = t94;

    // 0x180186031: xor r8, rax
    r8 = t95;

    // 0x18018603e: imul rax, r12
    rax = t96;

    // 0x180186049: sub r9, rax
    r9 = t97;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t98;
    *(uint8_t*)0x7fff001fee4e = t99;
    *(uint8_t*)0x7fff001fee4d = t100;
    *(uint8_t*)0x7fff001fee4c = t101;
    *(uint8_t*)0x7fff001fee4b = t102;
    *(uint8_t*)0x7fff001fee4a = t103;
    *(uint8_t*)0x7fff001fee49 = t104;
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
    *(uint8_t*)0x7fff001fee7f = t105;
    *(uint8_t*)0x7fff001fee7e = t106;
    *(uint8_t*)0x7fff001fee7d = t107;
    *(uint8_t*)0x7fff001fee7c = t108;
    *(uint8_t*)0x7fff001fee7b = t109;
    *(uint8_t*)0x7fff001fee7a = t110;
    *(uint8_t*)0x7fff001fee79 = t111;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t112;
    *(uint8_t*)0x7fff001fee26 = t113;
    *(uint8_t*)0x7fff001fee25 = t114;
    *(uint8_t*)0x7fff001fee24 = t115;
    *(uint8_t*)0x7fff001fee23 = t116;
    *(uint8_t*)0x7fff001fee22 = t117;
    *(uint8_t*)0x7fff001fee21 = t118;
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
    *(uint8_t*)0x7fff001feebf = t119;
    *(uint8_t*)0x7fff001feebe = t120;
    *(uint8_t*)0x7fff001feebd = t121;
    *(uint8_t*)0x7fff001feebc = t122;
    *(uint8_t*)0x7fff001feebb = t123;
    *(uint8_t*)0x7fff001feeba = t124;
    *(uint8_t*)0x7fff001feeb9 = t125;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t126;
    *(uint8_t*)0x7fff001feec6 = t127;
    *(uint8_t*)0x7fff001feec5 = t128;
    *(uint8_t*)0x7fff001feec4 = t129;
    *(uint8_t*)0x7fff001feec3 = t130;
    *(uint8_t*)0x7fff001feec2 = t131;
    *(uint8_t*)0x7fff001feec1 = t132;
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
    *(uint8_t*)0x7fff001feee7 = t133;
    *(uint8_t*)0x7fff001feee6 = t134;
    *(uint8_t*)0x7fff001feee5 = t135;
    *(uint8_t*)0x7fff001feee4 = t136;
    *(uint8_t*)0x7fff001feee3 = t137;
    *(uint8_t*)0x7fff001feee2 = t138;
    *(uint8_t*)0x7fff001feee1 = t139;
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
    *(uint8_t*)0x7fff001feeff = t140;
    *(uint8_t*)0x7fff001feefe = t141;
    *(uint8_t*)0x7fff001feefd = t142;
    *(uint8_t*)0x7fff001feefc = t143;
    *(uint8_t*)0x7fff001feefb = t144;
    *(uint8_t*)0x7fff001feefa = t145;
    *(uint8_t*)0x7fff001feef9 = t146;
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
    *(uint8_t*)0x7fff001fef0f = t147;
    *(uint8_t*)0x7fff001fef0e = t148;
    *(uint8_t*)0x7fff001fef0d = t149;
    *(uint8_t*)0x7fff001fef0c = t150;
    *(uint8_t*)0x7fff001fef0b = t151;
    *(uint8_t*)0x7fff001fef0a = t152;
    *(uint8_t*)0x7fff001fef09 = t153;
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
    *(uint8_t*)0x7fff001fef37 = t154;
    *(uint8_t*)0x7fff001fef36 = t155;
    *(uint8_t*)0x7fff001fef35 = t156;
    *(uint8_t*)0x7fff001fef34 = t157;
    *(uint8_t*)0x7fff001fef33 = t158;
    *(uint8_t*)0x7fff001fef32 = t159;
    *(uint8_t*)0x7fff001fef31 = t160;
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
    *(uint8_t*)0x7fff001fef67 = t161;
    *(uint8_t*)0x7fff001fef66 = t162;
    *(uint8_t*)0x7fff001fef65 = t163;
    *(uint8_t*)0x7fff001fef64 = t164;
    *(uint8_t*)0x7fff001fef63 = t165;
    *(uint8_t*)0x7fff001fef62 = t166;
    *(uint8_t*)0x7fff001fef61 = t167;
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
    *(uint8_t*)0x7fff001fef7f = t168;
    *(uint8_t*)0x7fff001fef7e = t169;
    *(uint8_t*)0x7fff001fef7d = t170;
    *(uint8_t*)0x7fff001fef7c = t171;
    *(uint8_t*)0x7fff001fef7b = t172;
    *(uint8_t*)0x7fff001fef7a = t173;
    *(uint8_t*)0x7fff001fef79 = t174;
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
    *(uint8_t*)0x7fff001fefbf = t175;
    *(uint8_t*)0x7fff001fefbe = t176;
    *(uint8_t*)0x7fff001fefbd = t177;
    *(uint8_t*)0x7fff001fefbc = t178;
    *(uint8_t*)0x7fff001fefbb = t179;
    *(uint8_t*)0x7fff001fefba = t180;
    *(uint8_t*)0x7fff001fefb9 = t181;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bb9f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c760fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c7610c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1801acb57: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1801acb86: cmp r12, rax
    *(bytes<0>*)<sym> = 0xba00a5620b288205;

    // 0x1801acb8c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x1801acb9a: cmp r12, rax
    *(bytes<0>*)<sym> = 0xba00a5620b288206;

    // 0x1801acbb3: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfe12637f4a5c554a;

    // 0x1801acbba: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1801acbc7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfe12637f4a5c5549;

    // 0x1801acc1a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t182;
    *(uint8_t*)0x7fff001fedf6 = t183;
    *(uint8_t*)0x7fff001fedf5 = t184;
    *(uint8_t*)0x7fff001fedf4 = t185;
    *(uint8_t*)0x7fff001fedf3 = t186;
    *(uint8_t*)0x7fff001fedf2 = t187;
    *(uint8_t*)0x7fff001fedf1 = t188;
    *(uint64_t*)0x7fff001fedf0 = v2953;

    // 0x1801acc46: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3011;

    // 0x1801acd0e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1d45cbc598d20dc9;

    // 0x1801acd3f: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3310;

    // 0x1801acdbb: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3397;

    // 0x1801ace0d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x656f4c3516f4df07;

    // 0x1801ace1e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3578;

    // 0x1801ace2e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5a8eb0081d492f08;

    // 0x1801acea6: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t189;
    *(uint8_t*)0x7fff001fee26 = t190;
    *(uint8_t*)0x7fff001fee25 = t191;
    *(uint8_t*)0x7fff001fee24 = t192;
    *(uint8_t*)0x7fff001fee23 = t193;
    *(uint8_t*)0x7fff001fee22 = t194;
    *(uint8_t*)0x7fff001fee21 = t195;
    *(uint64_t*)0x7fff001fee20 = v3621;

    // 0x1801aced9: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t196;
    *(uint8_t*)0x7fff001fedee = t197;
    *(uint8_t*)0x7fff001feded = t198;
    *(uint8_t*)0x7fff001fedec = t199;
    *(uint8_t*)0x7fff001fedeb = t200;
    *(uint8_t*)0x7fff001fedea = t201;
    *(uint8_t*)0x7fff001fede9 = t202;
    *(uint64_t*)0x7fff001fede8 = v3708;

    // 0x1801acf38: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3927;

    // 0x1801acf50: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3965;

    // 0x1801acf57: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3978;

    // 0x1801acf5e: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x22;
    *(uint8_t*)0x7fff001feda6 = 0xc2;
    *(uint8_t*)0x7fff001feda5 = 0xff;
    *(uint8_t*)0x7fff001feda4 = 0x4d;
    *(uint8_t*)0x7fff001feda3 = 0x14;
    *(uint8_t*)0x7fff001feda2 = 0x98;
    *(uint8_t*)0x7fff001feda1 = 0x40;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x1801acf75: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t203;
    *(uint8_t*)0x7fff001fedbe = t204;
    *(uint8_t*)0x7fff001fedbd = t205;
    *(uint8_t*)0x7fff001fedbc = t206;
    *(uint8_t*)0x7fff001fedbb = t207;
    *(uint8_t*)0x7fff001fedba = t208;
    *(uint8_t*)0x7fff001fedb9 = t209;
    *(uint64_t*)0x7fff001fedb8 = v4026;

    // 0x1801acff7: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xbd;
    *(uint8_t*)0x7fff001fed6e = 0x37;
    *(uint8_t*)0x7fff001fed6d = 0xb6;
    *(uint8_t*)0x7fff001fed6c = 0x9b;
    *(uint8_t*)0x7fff001fed6b = 0x19;
    *(uint8_t*)0x7fff001fed6a = 0x5a;
    *(uint8_t*)0x7fff001fed69 = 0x8f;
    *(uint64_t*)0x7fff001fed68 = v4169;

    // 0x1801ad084: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t210;
    *(uint8_t*)0x7fff001fed5e = t211;
    *(uint8_t*)0x7fff001fed5d = t212;
    *(uint8_t*)0x7fff001fed5c = t213;
    *(uint8_t*)0x7fff001fed5b = t214;
    *(uint8_t*)0x7fff001fed5a = t215;
    *(uint8_t*)0x7fff001fed59 = t216;
    *(uint64_t*)0x7fff001fed58 = v4039;

    // 0x1801ad08f: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4349;

    // 0x1801ad0a7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t217;
    *(uint8_t*)0x7fff001fedce = t218;
    *(uint8_t*)0x7fff001fedcd = t219;
    *(uint8_t*)0x7fff001fedcc = t220;
    *(uint8_t*)0x7fff001fedcb = t221;
    *(uint8_t*)0x7fff001fedca = t222;
    *(uint8_t*)0x7fff001fedc9 = t223;
    *(uint64_t*)0x7fff001fedc8 = v4370;

    // 0x1801ad0b5: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t224;
    *(uint8_t*)0x7fff001fed56 = t225;
    *(uint8_t*)0x7fff001fed55 = t226;
    *(uint8_t*)0x7fff001fed54 = t227;
    *(uint8_t*)0x7fff001fed53 = t228;
    *(uint8_t*)0x7fff001fed52 = t229;
    *(uint8_t*)0x7fff001fed51 = t230;
    *(uint64_t*)0x7fff001fed50 = v4391;

    // 0x1801ad0c7: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t231;
    *(uint8_t*)0x7fff001fed46 = t232;
    *(uint8_t*)0x7fff001fed45 = t233;
    *(uint8_t*)0x7fff001fed44 = t234;
    *(uint8_t*)0x7fff001fed43 = t235;
    *(uint8_t*)0x7fff001fed42 = t236;
    *(uint8_t*)0x7fff001fed41 = t237;
    *(uint64_t*)0x7fff001fed40 = v4410;

    // 0x1801ad0e7: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4445;

    // 0x1801ad127: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v4414;

    // 0x1801ad131: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x28;
    *(uint8_t*)0x7fff001fee2e = 0x88;
    *(uint8_t*)0x7fff001fee2d = 0x4e;
    *(uint8_t*)0x7fff001fee2c = 0x32;
    *(uint8_t*)0x7fff001fee2b = 0x28;
    *(uint8_t*)0x7fff001fee2a = 0x1c;
    *(uint8_t*)0x7fff001fee29 = 0xe1;
    *(uint64_t*)0x7fff001fee28 = v4537;

    // 0x1801ad139: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t238;
    *(uint8_t*)0x7fff001fed86 = t239;
    *(uint8_t*)0x7fff001fed85 = t240;
    *(uint8_t*)0x7fff001fed84 = t241;
    *(uint8_t*)0x7fff001fed83 = t242;
    *(uint8_t*)0x7fff001fed82 = t243;
    *(uint8_t*)0x7fff001fed81 = t244;
    *(uint64_t*)0x7fff001fed80 = v4550;

    // 0x1801ad144: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v4563;

    // 0x1801ad14f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t245;
    *(uint8_t*)0x7fff001fed7e = t246;
    *(uint8_t*)0x7fff001fed7d = t247;
    *(uint8_t*)0x7fff001fed7c = t248;
    *(uint8_t*)0x7fff001fed7b = t249;
    *(uint8_t*)0x7fff001fed7a = t250;
    *(uint8_t*)0x7fff001fed79 = t251;
    *(uint64_t*)0x7fff001fed78 = v4576;

    // 0x1801ad15d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t252;
    *(uint8_t*)0x7fff001fed76 = t253;
    *(uint8_t*)0x7fff001fed75 = t254;
    *(uint8_t*)0x7fff001fed74 = t255;
    *(uint8_t*)0x7fff001fed73 = t256;
    *(uint8_t*)0x7fff001fed72 = t257;
    *(uint8_t*)0x7fff001fed71 = t258;
    *(uint64_t*)0x7fff001fed70 = v4589;

    // 0x1801ad16b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t259;
    *(uint8_t*)0x7fff001fed8e = t260;
    *(uint8_t*)0x7fff001fed8d = t261;
    *(uint8_t*)0x7fff001fed8c = t262;
    *(uint8_t*)0x7fff001fed8b = t263;
    *(uint8_t*)0x7fff001fed8a = t264;
    *(uint8_t*)0x7fff001fed89 = t265;
    *(uint64_t*)0x7fff001fed88 = v4602;

    // 0x1801ad179: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t266;
    *(uint8_t*)0x7fff001fed9e = t267;
    *(uint8_t*)0x7fff001fed9d = t268;
    *(uint8_t*)0x7fff001fed9c = t269;
    *(uint8_t*)0x7fff001fed9b = t270;
    *(uint8_t*)0x7fff001fed9a = t271;
    *(uint8_t*)0x7fff001fed99 = t272;
    *(uint64_t*)0x7fff001fed98 = v4615;

    // 0x1801ad192: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fed3f = t273;
    *(uint8_t*)0x7fff001fed3e = t274;
    *(uint8_t*)0x7fff001fed3d = t275;
    *(uint8_t*)0x7fff001fed3c = t276;
    *(uint8_t*)0x7fff001fed3b = t277;
    *(uint8_t*)0x7fff001fed3a = t278;
    *(uint8_t*)0x7fff001fed39 = t279;
    *(uint64_t*)0x7fff001fed38 = v4630;

    // 0x1801ad1af: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc6d82fdb42ee7833;

    // 0x1801ad1c0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4688;

    // 0x1801ad221: add qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t217;
    *(uint8_t*)0x7fff001fedce = t218;
    *(uint8_t*)0x7fff001fedcd = t219;
    *(uint8_t*)0x7fff001fedcc = t220;
    *(uint8_t*)0x7fff001fedcb = t221;
    *(uint8_t*)0x7fff001fedca = t222;
    *(uint8_t*)0x7fff001fedc9 = t223;
    *(uint64_t*)0x7fff001fedc8 = v4370;

    // 0x1801ad229: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4823;

    // 0x1801ad27e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4927;

    // 0x1801ad2fb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t280;
    *(uint8_t*)0x7fff001fede6 = t281;
    *(uint8_t*)0x7fff001fede5 = t282;
    *(uint8_t*)0x7fff001fede4 = t283;
    *(uint8_t*)0x7fff001fede3 = t284;
    *(uint8_t*)0x7fff001fede2 = t285;
    *(uint8_t*)0x7fff001fede1 = t286;
    *(uint64_t*)0x7fff001fede0 = v5062;

    // 0x1801ad334: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x3f;
    *(uint8_t*)0x7fff001fee16 = 0x7f;
    *(uint8_t*)0x7fff001fee15 = 0xbd;
    *(uint8_t*)0x7fff001fee14 = 0x4d;
    *(uint8_t*)0x7fff001fee13 = 0x7b;
    *(uint8_t*)0x7fff001fee12 = 0xe0;
    *(uint8_t*)0x7fff001fee11 = 0x94;
    *(uint64_t*)0x7fff001fee10 = v5153;

    // 0x1801ad349: and esi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t287;

    // 0x1801ad39a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd7;
    *(uint8_t*)0x7fff001fedae = 0x82;
    *(uint8_t*)0x7fff001fedad = 0xea;
    *(uint8_t*)0x7fff001fedac = 0xd0;
    *(uint8_t*)0x7fff001fedab = 0xdf;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0xb4;
    *(uint64_t*)0x7fff001feda8 = v5240;

    // 0x1801ad418: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5403;

    // 0x1801ad42d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5431;

    // 0x1801ad448: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5466;

    // 0x1801ad480: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = 0x3f;
    *(uint8_t*)0x7fff001fee46 = 0x7f;
    *(uint8_t*)0x7fff001fee45 = 0xbd;
    *(uint8_t*)0x7fff001fee44 = 0x4d;
    *(uint8_t*)0x7fff001fee43 = 0x7b;
    *(uint8_t*)0x7fff001fee42 = 0xe0;
    *(uint8_t*)0x7fff001fee41 = 0x94;
    *(uint64_t*)0x7fff001fee40 = v5554;

    // 0x1801ad483: mov qword ptr [rbx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t288;
    *(uint8_t*)0x7fff001fee7e = t289;
    *(uint8_t*)0x7fff001fee7d = t290;
    *(uint8_t*)0x7fff001fee7c = t291;
    *(uint8_t*)0x7fff001fee7b = t292;
    *(uint8_t*)0x7fff001fee7a = t293;
    *(uint8_t*)0x7fff001fee79 = t294;
    *(uint64_t*)0x7fff001fee78 = v5544;

    // 0x1801ad4db: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t295;
    *(uint8_t*)0x7fff001feebe = t296;
    *(uint8_t*)0x7fff001feebd = t297;
    *(uint8_t*)0x7fff001feebc = t298;
    *(uint8_t*)0x7fff001feebb = t299;
    *(uint8_t*)0x7fff001feeba = t300;
    *(uint8_t*)0x7fff001feeb9 = t301;
    *(uint64_t*)0x7fff001feeb8 = v5680;

    // 0x1801ad56b: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5865;

    // 0x1801ad630: mov qword ptr [r14 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t302;
    *(uint8_t*)0x7fff001feee6 = t303;
    *(uint8_t*)0x7fff001feee5 = t304;
    *(uint8_t*)0x7fff001feee4 = t305;
    *(uint8_t*)0x7fff001feee3 = t306;
    *(uint8_t*)0x7fff001feee2 = t307;
    *(uint8_t*)0x7fff001feee1 = t308;
    *(uint64_t*)0x7fff001feee0 = v6080;

    // 0x1801ad670: mov qword ptr [rbx + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t309;
    *(uint8_t*)0x7fff001fef0e = t310;
    *(uint8_t*)0x7fff001fef0d = t311;
    *(uint8_t*)0x7fff001fef0c = t312;
    *(uint8_t*)0x7fff001fef0b = t313;
    *(uint8_t*)0x7fff001fef0a = t314;
    *(uint8_t*)0x7fff001fef09 = t315;
    *(uint64_t*)0x7fff001fef08 = v6152;

    // 0x1801ad67e: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t316;
    *(uint8_t*)0x7fff001fef66 = t317;
    *(uint8_t*)0x7fff001fef65 = t318;
    *(uint8_t*)0x7fff001fef64 = t319;
    *(uint8_t*)0x7fff001fef63 = t320;
    *(uint8_t*)0x7fff001fef62 = t321;
    *(uint8_t*)0x7fff001fef61 = t322;
    *(uint64_t*)0x7fff001fef60 = v6171;

    // 0x1801ad689: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6184;

    // 0x1801ad6aa: mov qword ptr [rbx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6225;

    // 0x1801ad6d4: mov qword ptr [rbx + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6270;

    // 0x18039a4aa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x18039a4af;

    // 0x18039a4b7: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xa4;
    *(uint64_t*)0x7fff001feff8 = 0x18039a4bc;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t323;
    *(uint8_t*)0x7fff001feff6 = t324;
    *(uint8_t*)0x7fff001feff5 = t325;
    *(uint8_t*)0x7fff001feff4 = t326;
    *(uint8_t*)0x7fff001feff3 = t327;
    *(uint8_t*)0x7fff001feff2 = t328;
    *(uint8_t*)0x7fff001feff1 = t329;
    *(uint64_t*)0x7fff001feff0 = v6405;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t330;
    *(uint8_t*)0x7fff001fefee = t331;
    *(uint8_t*)0x7fff001fefed = t332;
    *(uint8_t*)0x7fff001fefec = t333;
    *(uint8_t*)0x7fff001fefeb = t334;
    *(uint8_t*)0x7fff001fefea = t335;
    *(uint8_t*)0x7fff001fefe9 = t336;
    *(uint64_t*)0x7fff001fefe8 = v6409;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t337;
    *(uint8_t*)0x7fff001fefe6 = t338;
    *(uint8_t*)0x7fff001fefe5 = t339;
    *(uint8_t*)0x7fff001fefe4 = t340;
    *(uint8_t*)0x7fff001fefe3 = t341;
    *(uint8_t*)0x7fff001fefe2 = t342;
    *(uint8_t*)0x7fff001fefe1 = t343;
    *(uint64_t*)0x7fff001fefe0 = v6429;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6419;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t344;
    *(uint8_t*)0x7fff001fefd6 = t345;
    *(uint8_t*)0x7fff001fefd5 = t346;
    *(uint8_t*)0x7fff001fefd4 = t347;
    *(uint8_t*)0x7fff001fefd3 = t348;
    *(uint8_t*)0x7fff001fefd2 = t349;
    *(uint8_t*)0x7fff001fefd1 = t350;
    *(uint64_t*)0x7fff001fefd0 = v6425;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t351;
    *(uint8_t*)0x7fff001fefce = t352;
    *(uint8_t*)0x7fff001fefcd = t353;
    *(uint8_t*)0x7fff001fefcc = t354;
    *(uint8_t*)0x7fff001fefcb = t355;
    *(uint8_t*)0x7fff001fefca = t356;
    *(uint8_t*)0x7fff001fefc9 = t357;
    *(uint64_t*)0x7fff001fefc8 = v6383;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t358;
    *(uint8_t*)0x7fff001fefc6 = t359;
    *(uint8_t*)0x7fff001fefc5 = t360;
    *(uint8_t*)0x7fff001fefc4 = t361;
    *(uint8_t*)0x7fff001fefc3 = t362;
    *(uint8_t*)0x7fff001fefc2 = t363;
    *(uint8_t*)0x7fff001fefc1 = t364;
    *(uint64_t*)0x7fff001fefc0 = v6417;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;
```
