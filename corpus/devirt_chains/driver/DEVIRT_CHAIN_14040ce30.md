# Devirtualized pseudocode — chain driver_14040ce30

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040ce30` |
| seed | `0x22f3534d200d7437` |
| insns_emulated | `3841` |
| expected_insns | `1165` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a34` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1120 |
| raw mem_writes | 6526 |
| stmts after lifting | 2576 |
| constant-only writes before fold | 1607 |
| constant-only writes after fold  | 1607 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 853 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a36
```

## CSE common sub-expressions

```
    t1 = (v2960 >> 0x23)
    t2 = (v2992 & v2943)
    t3 = (v3001 & v2877)
    t4 = (v3117 >> 0x23)
    t5 = (v3084 & v2943)
    t6 = (v3147 >> 0x24)
    t7 = zext<?>(v3164)
    t8 = (v3086 & v2943)
    t9 = (v3188 << 0x24)
   t10 = (v3196 | v3173)
   t11 = (v3221 - v3203)
   t12 = (v5220 - v5222)
   t13 = (v6660 & v6662)
   t14 = (v6664 + v6664)
   t15 = (v6658 + v6662)
   t16 = (v6679 - v6671)
   t17 = (v6658 >> 0x28)
   t18 = zext<?>(v6711)
   t19 = (v6719 * v6721)
   t20 = (v6739 * v6721)
   t21 = (v6691 & v6777)
   t22 = (v6681 & v6777)
   t23 = (v6693 >> 0x29)
   t24 = zext<?>(v6817)
   t25 = (v6683 & v6777)
   t26 = zext<?>(v6841)
   t27 = (v6842 << 0x29)
   t28 = (v6857 + v6850)
   t29 = (v7020 - v7022)
   t30 = zext<?>(v7244)
   t31 = zext<?>(v7252)
   t32 = zext<?>(v7267)
   t33 = zext<?>(v7270)
   t34 = zext<?>(v7278)
   t35 = (v7304 >> 0x1e)
   t36 = zext<?>(v7313)
   t37 = zext<?>(v7316)
   t38 = zext<?>(v7324)
   t39 = zext<?>(v7327)
   t40 = concat(0x0, (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v7379)
   t42 = zext<?>(v7395)
   t43 = zext<?>(v7404)
   t44 = (v7396 << 0x1e)
   t45 = (v7242 >> 0x3c)
   t46 = concat(0x0, extract<7:0>(v7435))
   t47 = concat(extract<63:8>(v7317), 0x0)
   t48 = concat(extract<63:8>(v7545), (((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v7573)
   t50 = zext<?>(v7582)
   t51 = concat(0x0, ((v7596 == 1) ? 0x1 : 0x0))
   t52 = concat(0x0, ((((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0) & ((v7596 == 1) ? 0x1 : 0x0)))
   t53 = concat(0x0, (((((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0) & ((v7596 == 1) ? 0x1 : 0x0)) | (((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0)))
   t54 = concat(0x0, ((((((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0) & ((v7596 == 1) ? 0x1 : 0x0)) | (((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7435)))
   t55 = concat(0x0, (extract<7:0>(v7435) - ((((((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0) & ((v7596 == 1) ? 0x1 : 0x0)) | (((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7435))))
   t56 = (v7646 & v7419)
   t57 = zext<?>(v7656)
   t58 = (v7657 << 0x3c)
   t59 = (v7648 | v7659)
   t60 = (v7698 & v7700)
   t61 = (v7688 & v7700)
   t62 = (v7723 >> 0x24)
   t63 = zext<?>(v7734)
   t64 = zext<?>(v7750)
   t65 = zext<?>(v7774)
   t66 = (v7775 << 0x24)
   t67 = (v7803 - v7666)
   t68 = (v7820 + v7666)
   t69 = (v7851 - v7824)
   t70 = (v7834 - v7824)
   t71 = (v7881 + v7873)
   t72 = -(v7968)
   t73 = (v8006 - v7994)
   t74 = -(v7994)
   t75 = (v8056 + v8048)
   t76 = (v8125 - v7677)
   t77 = (v8316 * v8318)
   t78 = (v8958 * v8956)
   t79 = (v8964 >> 0x20)
   t80 = (v8973 >> 0x3c)
   t81 = (v8966 >> (zext<64>(extract<7:0>(v8975)) & 0x3f))
   t82 = (v8982 ^ v8960)
   t83 = (v8991 * v8956)
   t84 = (v8998 ^ v8952)
   t85 = (v9023 * v9002)
   t86 = -(v9025)
   t87 = (v9041 * v9002)
   t88 = (v9047 ^ v8952)
   t89 = (v9049 ^ v9043)
   t90 = (v9063 * v9002)
   t91 = (v9069 - v9065)
   t92 = extract<63:56>(v2048)
   t93 = extract<55:48>(v2048)
   t94 = extract<47:40>(v2048)
   t95 = extract<39:32>(v2048)
   t96 = extract<31:24>(v2048)
   t97 = extract<23:16>(v2048)
   t98 = extract<15:8>(v2048)
   t99 = extract<63:56>(v2050)
  t100 = extract<55:48>(v2050)
  t101 = extract<47:40>(v2050)
  t102 = extract<39:32>(v2050)
  t103 = extract<31:24>(v2050)
  t104 = extract<23:16>(v2050)
  t105 = extract<15:8>(v2050)
  t106 = extract<63:56>(v2054)
  t107 = extract<55:48>(v2054)
  t108 = extract<47:40>(v2054)
  t109 = extract<39:32>(v2054)
  t110 = extract<31:24>(v2054)
  t111 = extract<23:16>(v2054)
  t112 = extract<15:8>(v2054)
  t113 = extract<63:56>(v2058)
  t114 = extract<55:48>(v2058)
  t115 = extract<47:40>(v2058)
  t116 = extract<39:32>(v2058)
  t117 = extract<31:24>(v2058)
  t118 = extract<23:16>(v2058)
  t119 = extract<15:8>(v2058)
  t120 = extract<63:56>(v2056)
  t121 = extract<55:48>(v2056)
  t122 = extract<47:40>(v2056)
  t123 = extract<39:32>(v2056)
  t124 = extract<31:24>(v2056)
  t125 = extract<23:16>(v2056)
  t126 = extract<15:8>(v2056)
  t127 = extract<63:56>(v2051)
  t128 = extract<55:48>(v2051)
  t129 = extract<47:40>(v2051)
  t130 = extract<39:32>(v2051)
  t131 = extract<31:24>(v2051)
  t132 = extract<23:16>(v2051)
  t133 = extract<15:8>(v2051)
  t134 = extract<63:56>(v2053)
  t135 = extract<55:48>(v2053)
  t136 = extract<47:40>(v2053)
  t137 = extract<39:32>(v2053)
  t138 = extract<31:24>(v2053)
  t139 = extract<23:16>(v2053)
  t140 = extract<15:8>(v2053)
  t141 = extract<63:56>(v2055)
  t142 = extract<55:48>(v2055)
  t143 = extract<47:40>(v2055)
  t144 = extract<39:32>(v2055)
  t145 = extract<31:24>(v2055)
  t146 = extract<23:16>(v2055)
  t147 = extract<15:8>(v2055)
  t148 = extract<63:56>(v2057)
  t149 = extract<55:48>(v2057)
  t150 = extract<47:40>(v2057)
  t151 = extract<39:32>(v2057)
  t152 = extract<31:24>(v2057)
  t153 = extract<23:16>(v2057)
  t154 = extract<15:8>(v2057)
  t155 = extract<63:56>(v2403)
  t156 = extract<55:48>(v2403)
  t157 = extract<47:40>(v2403)
  t158 = extract<39:32>(v2403)
  t159 = extract<31:24>(v2403)
  t160 = extract<23:16>(v2403)
  t161 = extract<15:8>(v2403)
  t162 = extract<63:56>(v2059)
  t163 = extract<55:48>(v2059)
  t164 = extract<47:40>(v2059)
  t165 = extract<39:32>(v2059)
  t166 = extract<31:24>(v2059)
  t167 = extract<23:16>(v2059)
  t168 = extract<15:8>(v2059)
  t169 = extract<63:56>(v2049)
  t170 = extract<55:48>(v2049)
  t171 = extract<47:40>(v2049)
  t172 = extract<39:32>(v2049)
  t173 = extract<31:24>(v2049)
  t174 = extract<23:16>(v2049)
  t175 = extract<15:8>(v2049)
  t176 = extract<63:56>(v2877)
  t177 = extract<55:48>(v2877)
  t178 = extract<47:40>(v2877)
  t179 = extract<39:32>(v2877)
  t180 = extract<31:24>(v2877)
  t181 = extract<23:16>(v2877)
  t182 = extract<15:8>(v2877)
  t183 = extract<63:56>(v2794)
  t184 = extract<55:48>(v2794)
  t185 = extract<47:40>(v2794)
  t186 = extract<39:32>(v2794)
  t187 = extract<31:24>(v2794)
  t188 = extract<23:16>(v2794)
  t189 = extract<15:8>(v2794)
  t190 = (v3140 - v2994)
  t191 = (extract<31:0>(v3149) + zext<?>(v3158))
  t192 = extract<63:56>(v3203)
  t193 = extract<55:48>(v3203)
  t194 = extract<47:40>(v3203)
  t195 = extract<39:32>(v3203)
  t196 = extract<31:24>(v3203)
  t197 = extract<23:16>(v3203)
  t198 = extract<15:8>(v3203)
  t199 = extract<63:56>(v3393)
  t200 = extract<55:48>(v3393)
  t201 = extract<47:40>(v3393)
  t202 = extract<39:32>(v3393)
  t203 = extract<31:24>(v3393)
  t204 = extract<23:16>(v3393)
  t205 = extract<15:8>(v3393)
  t206 = extract<63:56>(v3406)
  t207 = extract<55:48>(v3406)
  t208 = extract<47:40>(v3406)
  t209 = extract<39:32>(v3406)
  t210 = extract<31:24>(v3406)
  t211 = extract<23:16>(v3406)
  t212 = extract<15:8>(v3406)
  t213 = extract<63:56>(v3432)
  t214 = extract<55:48>(v3432)
  t215 = extract<47:40>(v3432)
  t216 = extract<39:32>(v3432)
  t217 = extract<31:24>(v3432)
  t218 = extract<23:16>(v3432)
  t219 = extract<15:8>(v3432)
  t220 = extract<63:56>(v3445)
  t221 = extract<55:48>(v3445)
  t222 = extract<47:40>(v3445)
  t223 = extract<39:32>(v3445)
  t224 = extract<31:24>(v3445)
  t225 = extract<23:16>(v3445)
  t226 = extract<15:8>(v3445)
  t227 = extract<63:56>(v3460)
  t228 = extract<55:48>(v3460)
  t229 = extract<47:40>(v3460)
  t230 = extract<39:32>(v3460)
  t231 = extract<31:24>(v3460)
  t232 = extract<23:16>(v3460)
  t233 = extract<15:8>(v3460)
  t234 = extract<63:56>(v3473)
  t235 = extract<55:48>(v3473)
  t236 = extract<47:40>(v3473)
  t237 = extract<39:32>(v3473)
  t238 = extract<31:24>(v3473)
  t239 = extract<23:16>(v3473)
  t240 = extract<15:8>(v3473)
  t241 = extract<63:56>(v3486)
  t242 = extract<55:48>(v3486)
  t243 = extract<47:40>(v3486)
  t244 = extract<39:32>(v3486)
  t245 = extract<31:24>(v3486)
  t246 = extract<23:16>(v3486)
  t247 = extract<15:8>(v3486)
  t248 = extract<63:56>(v3499)
  t249 = extract<55:48>(v3499)
  t250 = extract<47:40>(v3499)
  t251 = extract<39:32>(v3499)
  t252 = extract<31:24>(v3499)
  t253 = extract<23:16>(v3499)
  t254 = extract<15:8>(v3499)
  t255 = extract<63:56>(v3538)
  t256 = extract<55:48>(v3538)
  t257 = extract<47:40>(v3538)
  t258 = extract<39:32>(v3538)
  t259 = extract<31:24>(v3538)
  t260 = extract<23:16>(v3538)
  t261 = extract<15:8>(v3538)
  t262 = (extract<31:0>(v6695) & 0x60)
  t263 = (v6786 - v6779)
  t264 = ((extract<31:0>(v6802) + 0x30) + zext<?>(v6811))
  t265 = (v6786 - v6826)
  t266 = (v6817 - (v6711 + zext<?>(v6835)))
  t267 = extract<63:56>(v7081)
  t268 = extract<55:48>(v7081)
  t269 = extract<47:40>(v7081)
  t270 = extract<39:32>(v7081)
  t271 = extract<31:24>(v7081)
  t272 = extract<23:16>(v7081)
  t273 = extract<15:8>(v7081)
  t274 = extract<31:0>(v7242)
  t275 = (v7267 & 0x3fffffff)
  t276 = (v7252 & 0x3fffffff)
  t277 = extract<31:0>(v7306)
  t278 = (v7313 & 0x3fffffff)
  t279 = -(v7278)
  t280 = (v7324 & 0x3fffffff)
  t281 = -(extract<31:0>(v7367))
  t282 = (0x3fffffff & v7395)
  t283 = (v7404 - v7379)
  t284 = extract<63:56>(v7545)
  t285 = extract<55:48>(v7545)
  t286 = extract<47:40>(v7545)
  t287 = extract<39:32>(v7545)
  t288 = extract<31:24>(v7545)
  t289 = extract<23:16>(v7545)
  t290 = extract<15:8>(v7545)
  t291 = (v7327 + extract<31:0>(v7367))
  t292 = -(v7573)
  t293 = (v7582 & 0x3fffffff)
  t294 = (extract<7:0>(v7435) - ((((((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0) & ((v7596 == 1) ? 0x1 : 0x0)) | (((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7435)))
  t295 = zext<?>(v7655)
  t296 = extract<31:0>(v7725)
  t297 = (v7709 - v7702)
  t298 = (extract<31:0>(v7725) + zext<?>(v7744))
  t299 = (v7750 - (v7734 + zext<?>(v7768)))
  t300 = extract<63:56>(v7937)
  t301 = extract<55:48>(v7937)
  t302 = extract<47:40>(v7937)
  t303 = extract<39:32>(v7937)
  t304 = extract<31:24>(v7937)
  t305 = extract<23:16>(v7937)
  t306 = extract<15:8>(v7937)
  t307 = extract<63:56>(v8106)
  t308 = extract<55:48>(v8106)
  t309 = extract<47:40>(v8106)
  t310 = extract<39:32>(v8106)
  t311 = extract<31:24>(v8106)
  t312 = extract<23:16>(v8106)
  t313 = extract<15:8>(v8106)
  t314 = extract<63:56>(v8139)
  t315 = extract<55:48>(v8139)
  t316 = extract<47:40>(v8139)
  t317 = extract<39:32>(v8139)
  t318 = extract<31:24>(v8139)
  t319 = extract<23:16>(v8139)
  t320 = extract<15:8>(v8139)
  t321 = extract<63:56>(v8838)
  t322 = extract<55:48>(v8838)
  t323 = extract<47:40>(v8838)
  t324 = extract<39:32>(v8838)
  t325 = extract<31:24>(v8838)
  t326 = extract<23:16>(v8838)
  t327 = extract<15:8>(v8838)
  t328 = extract<63:56>(v8870)
  t329 = extract<55:48>(v8870)
  t330 = extract<47:40>(v8870)
  t331 = extract<39:32>(v8870)
  t332 = extract<31:24>(v8870)
  t333 = extract<23:16>(v8870)
  t334 = extract<15:8>(v8870)
  t335 = extract<63:56>(v8868)
  t336 = extract<55:48>(v8868)
  t337 = extract<47:40>(v8868)
  t338 = extract<39:32>(v8868)
  t339 = extract<31:24>(v8868)
  t340 = extract<23:16>(v8868)
  t341 = extract<15:8>(v8868)
  t342 = extract<7:0>(v9016)
  t343 = (0x2 * extract<7:0>(v9016))
  t344 = (0x3 * extract<7:0>(v9016))
  t345 = (0x4 * extract<7:0>(v9016))
  t346 = (0x5 * extract<7:0>(v9016))
  t347 = (0x6 * extract<7:0>(v9016))
  t348 = (0x7 * extract<7:0>(v9016))
  t349 = (0x8 * extract<7:0>(v9016))
  t350 = (0x9 * extract<7:0>(v9016))
  t351 = (0xa * extract<7:0>(v9016))
  t352 = (0xb * extract<7:0>(v9016))
  t353 = (0xc * extract<7:0>(v9016))
  t354 = (0xd * extract<7:0>(v9016))
  t355 = (0xe * extract<7:0>(v9016))
  t356 = (0xf * extract<7:0>(v9016))
  t357 = (0x10 * extract<7:0>(v9016))
  t358 = (0x11 * extract<7:0>(v9016))
  t359 = (0x12 * extract<7:0>(v9016))
  t360 = (0x13 * extract<7:0>(v9016))
  t361 = (0x14 * extract<7:0>(v9016))
  t362 = (0x15 * extract<7:0>(v9016))
  t363 = (0x16 * extract<7:0>(v9016))
  t364 = (0x17 * extract<7:0>(v9016))
  t365 = (0x18 * extract<7:0>(v9016))
  t366 = (0x19 * extract<7:0>(v9016))
  t367 = (0x1a * extract<7:0>(v9016))
  t368 = (0x1b * extract<7:0>(v9016))
  t369 = (0x1c * extract<7:0>(v9016))
  t370 = (0x1d * extract<7:0>(v9016))
  t371 = (0x1e * extract<7:0>(v9016))
  t372 = (0x1f * extract<7:0>(v9016))
  t373 = (0x20 * extract<7:0>(v9016))
  t374 = (0x21 * extract<7:0>(v9016))
  t375 = (0x22 * extract<7:0>(v9016))
  t376 = (0x23 * extract<7:0>(v9016))
  t377 = (0x24 * extract<7:0>(v9016))
  t378 = (0x25 * extract<7:0>(v9016))
  t379 = (0x26 * extract<7:0>(v9016))
  t380 = (0x27 * extract<7:0>(v9016))
  t381 = (0x28 * extract<7:0>(v9016))
  t382 = (0x29 * extract<7:0>(v9016))
  t383 = (0x2a * extract<7:0>(v9016))
  t384 = (0x2b * extract<7:0>(v9016))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142038f72: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417e96d8: mov rbp, rsp
    rbp = v2770;

    // 0x1417e96e2: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1417e96ea: mov r13, qword ptr [r12 + 0x100]
    r13 = v2055;

    // 0x1417e96f2: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1417e9744: mov r15, rdx
    r15 = v2873;

    // 0x1417e9747: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1417e9768: mov rbx, rdx
    rbx = v2907;

    // 0x1417e9784: mov r14, rdx
    r14 = v2939;

    // 0x1417e9791: mov rdx, rsi
    rdx = v2792;

    // 0x1417e9794: mov rax, rsi
    rax = v2792;

    // 0x1417e979f: mov rsi, r8
    rsi = v2877;

    // 0x1417e97a2: shr rsi, 0x23
    rsi = t1;

    // 0x1417e97b1: add rsi, rax
    rsi = v2956;

    // 0x1417e97b4: mov rdi, r13
    rdi = v2794;

    // 0x1417e97b7: and rdi, r10
    rdi = t2;

    // 0x1417e97c7: and rax, r8
    rax = t3;

    // 0x1417e97cd: mov r8, rsi
    r8 = v2984;

    // 0x1417e97d8: add rsi, rax
    rsi = v3017;

    // 0x1417e97de: mov r9, rsi
    r9 = v3038;

    // 0x1417e97e4: add r9, r9
    r9 = v3056;

    // 0x1417e97e7: lea rax, [rsi + r13]
    rax = v2794;

    // 0x1417e97ef: mov rdx, rax
    rdx = v3071;

    // 0x1417e97f2: sub rax, r9
    rax = v3071;

    // 0x1417e97f9: mov r9, rsi
    r9 = v3038;

    // 0x1417e9803: mov r8, r13
    r8 = v2794;

    // 0x1417e9806: shr r8, 0x23
    r8 = t4;

    // 0x1417e9811: and rdx, r10
    rdx = t5;

    // 0x1417e9814: mov r8, r13
    r8 = v2794;

    // 0x1417e9817: shr r8, 0x24
    r8 = t6;

    // 0x1417e981e: adc r9d, r8d
    r9 = t7;

    // 0x1417e9821: and rax, r10
    rax = t8;

    // 0x1417e9827: sbb r9d, esi
    r9 = t7;

    // 0x1417e982a: shl r9, 0x24
    r9 = t9;

    // 0x1417e982e: or r9, rax
    r9 = t10;

    // 0x1417e9831: mov rax, rbx
    rax = v2909;

    // 0x1417e9834: or rax, r14
    rax = v2941;

    // 0x1417e983e: mov rdx, rsi
    rdx = v3219;

    // 0x1417e9841: mov rbx, rsi
    rbx = v3219;

    // 0x1417e9844: sub rdx, r9
    rdx = t11;

    // 0x1417e9847: mov r10, r9
    r10 = v3203;

    // 0x1417e9883: imul rdi, r15
    rdi = v3278;

    // 0x1417e9887: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1417e988f: mov rax, rbx
    rax = v3223;

    // 0x1417e9895: mov r8, rax
    r8 = v3305;

    // 0x1417e98b9: add rsi, r9
    rsi = v3349;

    // 0x1417e98bc: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1417e98c7: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1417e98d3: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1417e98eb: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1417e98f7: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1417e9903: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1417e990b: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1417e991a: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1417e9929: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1417e9938: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1417e9965: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1417e99bb: imul rdi, r15
    rdi = v3607;

    // 0x1417e99bf: mov r13, rbx
    r13 = v3223;

    // 0x1417e99c2: mov rdx, r8
    rdx = v3458;

    // 0x1417e99cf: mov r8, r13
    r8 = v3634;

    // 0x1417e99ef: add rsi, r9
    rsi = v3678;

    // 0x1417e9a34: imul rax, rdi
    rax = v3743;

    // 0x1417e9a38: mov rdx, rcx
    rdx = v3301;

    // 0x1417e9a95: mov rax, rdx
    rax = v3766;

    // 0x1417e9ab9: mov rsi, r14
    rsi = v3797;

    // 0x1417e9abc: xor rsi, r15
    rsi = v3885;

    // 0x1417e9ac3: mov rcx, rsi
    rcx = v3896;

    // 0x1417e9aca: mov r8, rsi
    r8 = v3896;

    // 0x1417e9ade: mov rax, r14
    rax = v3797;

    // 0x1417e9ae1: xor rax, rdx
    rax = v3925;

    // 0x1417e9ae8: mov rcx, rax
    rcx = v3936;

    // 0x1417e9aef: mov rdi, rax
    rdi = v3936;

    // 0x1417e9b0a: mov rdx, rdi
    rdx = v3983;

    // 0x1417e9b24: mov rdi, r14
    rdi = v3797;

    // 0x1417e9b2b: xor rdi, rsi
    rdi = v4005;

    // 0x1417e9b32: mov rcx, rdi
    rcx = v4027;

    // 0x1417e9b39: mov r8, rdi
    r8 = v4027;

    // 0x1417e9b5e: imul r9, qword ptr [rbp - 0x28]
    r9 = v3827;

    // 0x1417e9b77: xor r14, rax
    r14 = v4114;

    // 0x1417e9b7e: mov rcx, r14
    rcx = v4123;

    // 0x1417e9b85: mov rdi, r14
    rdi = v4123;

    // 0x1417e9bca: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3458;

    // 0x1417e9bd7: add rax, r10
    rax = v4228;

    // 0x1417e9be6: mov r15, qword ptr [rbp - 0x20]
    r15 = v2941;

    // 0x1417e9bee: sub rcx, rax
    rcx = v4252;

    // 0x1417e9bf1: add r12, rax
    r12 = v4268;

    // 0x1417e9bf4: mov r14, qword ptr [rbp - 0x30]
    r14 = v2843;

    // 0x1417e9bfc: add r12, rcx
    r12 = v4290;

    // 0x1417e9c10: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3301;

    // 0x1417e9c17: mov rdx, rdi
    rdx = v4332;

    // 0x1417e9c34: mov r10, rcx
    r10 = v4356;

    // 0x1417e9c47: mov r9, rdi
    r9 = v4332;

    // 0x1417e9c4a: mov rax, rcx
    rax = v4375;

    // 0x1417e9c5d: mov r12, r14
    r12 = v4298;

    // 0x1417e9cf7: mov rdi, rsi
    rdi = v4218;

    // 0x1417e9d4c: mov r13, qword ptr [rbp - 0x28]
    r13 = v2875;

    // 0x1417e9d50: imul r8, r13
    r8 = v4629;

    // 0x1417e9d6f: add rax, rsi
    rax = v4696;

    // 0x1417e9d86: sub rdx, rax
    rdx = v4729;

    // 0x1417e9d99: add r8, rax
    r8 = v4755;

    // 0x1417e9da0: add r8, rsi
    r8 = v4763;

    // 0x1417e9dd4: imul rax, r13
    rax = v4822;

    // 0x1417e9e02: sub rcx, rsi
    rcx = v4881;

    // 0x1417e9e12: add rax, rsi
    rax = v4873;

    // 0x1417e9e22: mov r8, rcx
    r8 = v4917;

    // 0x1417e9e33: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2945;

    // 0x1417e9e3a: mov rsi, r15
    rsi = v4933;

    // 0x1417e9e3d: xor rsi, rax
    rsi = v4931;

    // 0x1417e9e44: mov rcx, rsi
    rcx = v4944;

    // 0x1417e9e4b: mov rdx, rsi
    rdx = v4944;

    // 0x1417e9e55: add r8, rdi
    r8 = v4925;

    // 0x1417e9e70: mov rsi, r15
    rsi = v4933;

    // 0x1417e9e73: xor rsi, rax
    rsi = v5003;

    // 0x1417e9e7a: mov rcx, rsi
    rcx = v5014;

    // 0x1417e9e81: mov rdi, rsi
    rdi = v5014;

    // 0x1417e9eac: mov r8, r15
    r8 = v4933;

    // 0x1417e9eaf: xor r8, rdi
    r8 = v5071;

    // 0x1417e9eb6: mov rcx, r8
    rcx = v5082;

    // 0x1417e9ebd: mov rsi, r8
    rsi = v5082;

    // 0x1417e9edb: mov r8, r15
    r8 = v4933;

    // 0x1417e9ede: xor r8, rdi
    r8 = v5129;

    // 0x1417e9ee5: mov rcx, r8
    rcx = v5140;

    // 0x1417e9eec: mov r9, r8
    r9 = v5140;

    // 0x1417e9f25: mov r9, qword ptr [rbp - 0x10]
    r9 = v2794;

    // 0x1417e9f30: sub r9, r8
    r9 = t12;

    // 0x1417e9f4d: mov rdi, r15
    rdi = v4933;

    // 0x1417e9f50: xor rdi, rsi
    rdi = v5263;

    // 0x1417e9f57: mov rcx, rdi
    rcx = v5274;

    // 0x1417e9f5e: mov r8, rdi
    r8 = v5274;

    // 0x1417e9f84: mov r8, rdx
    r8 = v5338;

    // 0x1417e9f91: mov r9, qword ptr [rbp - 0x50]
    r9 = v3566;

    // 0x1417e9f95: mov rdi, r9
    rdi = v5344;

    // 0x1417e9f98: xor rdi, rsi
    rdi = v5342;

    // 0x1417e9f9f: mov rcx, rdi
    rcx = v5355;

    // 0x1417e9fa6: mov rdx, rdi
    rdx = v5355;

    // 0x1417e9fb3: mov r10, r8
    r10 = v5384;

    // 0x1417e9fce: mov r8, r9
    r8 = v5344;

    // 0x1417e9fd1: xor r8, rdi
    r8 = v5415;

    // 0x1417e9fd8: mov rcx, r8
    rcx = v5426;

    // 0x1417e9fdf: mov rsi, r8
    rsi = v5426;

    // 0x1417e9ffd: mov r8, r9
    r8 = v5344;

    // 0x1417ea000: mov r14, r9
    r14 = v5344;

    // 0x1417ea003: xor r8, rdi
    r8 = v5473;

    // 0x1417ea00a: mov rcx, r8
    rcx = v5486;

    // 0x1417ea011: mov r9, r8
    r9 = v5486;

    // 0x1417ea04f: mov r10, r13
    r10 = v4664;

    // 0x1417ea063: sub r8, rax
    r8 = v5590;

    // 0x1417ea066: imul r8, rdi
    r8 = v5592;

    // 0x1417ea07a: mov rdi, r14
    rdi = v5477;

    // 0x1417ea07d: xor rdi, rsi
    rdi = v5613;

    // 0x1417ea084: mov rcx, rdi
    rcx = v5624;

    // 0x1417ea08b: mov r9, rdi
    r9 = v5624;

    // 0x1417ea09c: mov rdi, r13
    rdi = v4664;

    // 0x1417ea0c1: mov r10, rsi
    r10 = v5696;

    // 0x1417ea0d2: mov rdi, r14
    rdi = v5477;

    // 0x1417ea0d5: xor rdi, rsi
    rdi = v5716;

    // 0x1417ea0dc: mov rcx, rdi
    rcx = v5727;

    // 0x1417ea0e3: mov r9, rdi
    r9 = v5727;

    // 0x1417ea0fe: add r8, rax
    r8 = v5600;

    // 0x1417ea101: mov rax, r9
    rax = v5767;

    // 0x1417ea122: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3797;

    // 0x1417ea126: xor rsi, rax
    rsi = v5817;

    // 0x1417ea12d: mov rcx, rsi
    rcx = v5828;

    // 0x1417ea134: mov rdx, rsi
    rdx = v5828;

    // 0x1417ea13e: add r13, r8
    r13 = v5785;

    // 0x1417ea14c: mov rax, qword ptr [rbp - 0x20]
    rax = v2941;

    // 0x1417ea150: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4184;

    // 0x1417ea15a: mov r14, r11
    r14 = v2796;

    // 0x1417ea182: sub rdx, r8
    rdx = v5952;

    // 0x1417ea19c: mov rsi, r15
    rsi = v4933;

    // 0x1417ea19f: xor rsi, rdx
    rsi = v5978;

    // 0x1417ea1a6: mov rcx, rsi
    rcx = v5989;

    // 0x1417ea1ad: mov rax, rsi
    rax = v5989;

    // 0x1417ea1c4: mov r9, r15
    r9 = v4933;

    // 0x1417ea1c7: xor r9, rsi
    r9 = v6025;

    // 0x1417ea1ce: mov rcx, r9
    rcx = v6036;

    // 0x1417ea1d5: mov rbx, r9
    rbx = v6036;

    // 0x1417ea1f8: add rdx, r13
    rdx = v5857;

    // 0x1417ea231: mov rbx, r15
    rbx = v4933;

    // 0x1417ea234: xor rbx, r9
    rbx = v6151;

    // 0x1417ea23b: mov rcx, rbx
    rcx = v6162;

    // 0x1417ea242: mov r14, rbx
    r14 = v6162;

    // 0x1417ea26d: mov r9, qword ptr [rbp - 0x48]
    r9 = v4304;

    // 0x1417ea27c: mov rcx, r15
    rcx = v4933;

    // 0x1417ea286: mov r10, qword ptr [rbp - 0x70]
    r10 = v4407;

    // 0x1417ea2a1: mov r10, qword ptr [rbp - 0x78]
    r10 = v4422;

    // 0x1417ea2aa: mov r10, qword ptr [rbp - 0x60]
    r10 = v4542;

    // 0x1417ea2ae: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5205;

    // 0x1417ea2cb: mov rbx, rcx
    rbx = v6236;

    // 0x1417ea2ce: mov rsi, rcx
    rsi = v6236;

    // 0x1417ea2d1: xor rbx, r9
    rbx = v6297;

    // 0x1417ea2d8: mov rcx, rbx
    rcx = v6310;

    // 0x1417ea2df: mov r14, rbx
    r14 = v6310;

    // 0x1417ea2e9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4582;

    // 0x1417ea2ed: mov r10, qword ptr [rbp - 0x10]
    r10 = v5232;

    // 0x1417ea325: xor rsi, r9
    rsi = v6390;

    // 0x1417ea32c: mov rcx, rsi
    rcx = v6399;

    // 0x1417ea333: mov r10, rsi
    r10 = v6399;

    // 0x1417ea34b: mov rax, r10
    rax = v6439;

    // 0x1417ea351: sub rax, r8
    rax = v6459;

    // 0x1417ea354: sub rax, r11
    rax = v6467;

    // 0x1417ea357: sub rax, rdi
    rax = v6475;

    // 0x1417ea36e: add rdx, rdi
    rdx = v6501;

    // 0x1417ea394: add rsi, rcx
    rsi = v6519;

    // 0x1417ea39b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2796;

    // 0x1417ea3aa: mov rax, qword ptr [rbp - 0x88]
    rax = v3711;

    // 0x1417ea3b1: mov rdx, rax
    rdx = v6603;

    // 0x1417ea3b7: mov rcx, rsi
    rcx = v6584;

    // 0x1417ea3c3: sub rax, rdx
    rax = v6631;

    // 0x1417ea3cb: add rax, rdx
    rax = v6607;

    // 0x1417ea3ce: mov r15, qword ptr [rbp - 0x80]
    r15 = v3445;

    // 0x1417ea3d2: mov rdx, r15
    rdx = v6658;

    // 0x1417ea3d5: mov r13, qword ptr [rbp - 0x90]
    r13 = v3419;

    // 0x1417ea3dc: and rdx, r13
    rdx = t13;

    // 0x1417ea3df: add rdx, rdx
    rdx = t14;

    // 0x1417ea3e2: lea rcx, [r15 + r13]
    rcx = t15;

    // 0x1417ea3e6: mov r11, rcx
    r11 = v6679;

    // 0x1417ea3e9: sub rcx, rdx
    rcx = t16;

    // 0x1417ea3ec: mov r9, r15
    r9 = v6658;

    // 0x1417ea3ef: mov r8, r15
    r8 = v6658;

    // 0x1417ea3f2: shr r15, 0x28
    r15 = t17;

    // 0x1417ea3f6: mov rdx, r13
    rdx = v6662;

    // 0x1417ea3fd: and r15d, edx
    r15 = t18;

    // 0x1417ea40a: mov r12, qword ptr [rbp - 0x98]
    r12 = v3393;

    // 0x1417ea411: imul rsi, r12
    rsi = t19;

    // 0x1417ea415: sub rsi, rax
    rsi = v6723;

    // 0x1417ea427: imul rdi, r12
    rdi = t20;

    // 0x1417ea42b: sub rdi, rax
    rdi = v6741;

    // 0x1417ea42e: sub rdi, rsi
    rdi = v6745;

    // 0x1417ea431: mov r10, qword ptr [rbp - 0x38]
    r10 = v5935;

    // 0x1417ea43d: add rdx, rdi
    rdx = v6763;

    // 0x1417ea44a: and r9, rbx
    r9 = t21;

    // 0x1417ea44d: and r11, rbx
    r11 = t22;

    // 0x1417ea450: mov r14, r13
    r14 = v6662;

    // 0x1417ea457: shr r8, 0x29
    r8 = t23;

    // 0x1417ea45e: adc r8d, r14d
    r8 = t24;

    // 0x1417ea461: and rcx, rbx
    rcx = t25;

    // 0x1417ea467: sbb r8d, r15d
    r8 = t26;

    // 0x1417ea46a: shl r8, 0x29
    r8 = t27;

    // 0x1417ea46e: sub rcx, rax
    rcx = v6826;

    // 0x1417ea471: add rcx, r8
    rcx = t28;

    // 0x1417ea474: mov r9, qword ptr [rbp - 0x60]
    r9 = v4542;

    // 0x1417ea478: sub r9, rax
    r9 = v6873;

    // 0x1417ea47b: mov r8, r12
    r8 = v6721;

    // 0x1417ea47e: sub r8, rax
    r8 = v6883;

    // 0x1417ea481: sub rcx, rsi
    rcx = v6865;

    // 0x1417ea484: mov rax, r9
    rax = v6875;

    // 0x1417ea487: sub rax, rsi
    rax = v6901;

    // 0x1417ea48a: sub r8, rsi
    r8 = v6885;

    // 0x1417ea48d: sub rcx, rdi
    rcx = v6893;

    // 0x1417ea490: sub rax, rdi
    rax = v6903;

    // 0x1417ea493: sub r8, rdi
    r8 = v6911;

    // 0x1417ea496: mov r9, qword ptr [rbp - 0x18]
    r9 = v5887;

    // 0x1417ea49e: add rdx, rcx
    rdx = v6945;

    // 0x1417ea4a1: sub rax, rcx
    rax = v6927;

    // 0x1417ea4a4: sub r8, rcx
    r8 = v6935;

    // 0x1417ea4a7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6113;

    // 0x1417ea4af: add rdx, rax
    rdx = v6975;

    // 0x1417ea4b2: sub r8, rax
    r8 = v6965;

    // 0x1417ea4b5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6543;

    // 0x1417ea4bd: add r8, rdx
    r8 = v6979;

    // 0x1417ea4c7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3406;

    // 0x1417ea4ce: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3473;

    // 0x1417ea4d5: sub rcx, rdx
    rcx = t29;

    // 0x1417ea4d8: or r9, r10
    r9 = v6761;

    // 0x1417ea4db: mov rax, rsi
    rax = v6973;

    // 0x1417ea4de: mov r8, rsi
    r8 = v6973;

    // 0x1417ea4e1: or rax, rdi
    rax = v6995;

    // 0x1417ea4e4: or rax, r9
    rax = v7032;

    // 0x1417ea4eb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5696;

    // 0x1417ea4ef: or rax, rsi
    rax = v7068;

    // 0x1417ea4f6: add rcx, rdx
    rcx = v7022;

    // 0x1417ea500: mov rcx, r13
    rcx = v6662;

    // 0x1417ea503: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3566;

    // 0x1417ea507: sub rcx, rdx
    rcx = v7100;

    // 0x1417ea50e: add rcx, rdx
    rcx = v7102;

    // 0x1417ea525: or rdx, qword ptr [rbp - 0x150]
    rdx = v2907;

    // 0x1417ea52c: mov rax, qword ptr [rbp - 0xa8]
    rax = v3432;

    // 0x1417ea533: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3551;

    // 0x1417ea53a: sub rax, rcx
    rax = v7164;

    // 0x1417ea53d: or rdx, r8
    rdx = v7041;

    // 0x1417ea540: or rdx, rdi
    rdx = v6995;

    // 0x1417ea543: or rdx, r9
    rdx = v7032;

    // 0x1417ea546: or rdx, rsi
    rdx = v7068;

    // 0x1417ea551: add rax, rcx
    rax = v7166;

    // 0x1417ea55b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3711;

    // 0x1417ea564: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3499;

    // 0x1417ea56b: or eax, edi
    rax = t30;

    // 0x1417ea56d: lea ecx, [rdx + rdi]
    rcx = t31;

    // 0x1417ea570: mov ebx, ecx
    rbx = t31;

    // 0x1417ea57a: mov eax, edi
    rax = t32;

    // 0x1417ea57c: and eax, r11d
    rax = t33;

    // 0x1417ea57f: and ebx, r11d
    rbx = t34;

    // 0x1417ea585: mov r15, rdx
    r15 = v7238;

    // 0x1417ea588: mov r9, rdx
    r9 = v7238;

    // 0x1417ea58f: mov r10, rdi
    r10 = v7242;

    // 0x1417ea592: shr r10, 0x1e
    r10 = t35;

    // 0x1417ea596: mov esi, r10d
    rsi = t36;

    // 0x1417ea599: and esi, r11d
    rsi = t37;

    // 0x1417ea59c: lea r14d, [r15 + r10]
    r14 = t38;

    // 0x1417ea5a0: or r10d, r15d
    r10 = t39;

    // 0x1417ea5af: seta r8b
    r8 = t40;

    // 0x1417ea5b3: add r14d, edx
    r14 = t38;

    // 0x1417ea5b6: mov eax, r14d
    rax = t38;

    // 0x1417ea5b9: and eax, r11d
    rax = t41;

    // 0x1417ea5bf: sub r14d, r8d
    r14 = t42;

    // 0x1417ea5c2: and r11d, r14d
    r11 = t43;

    // 0x1417ea5c5: shl r14, 0x1e
    r14 = t44;

    // 0x1417ea5c9: or rcx, r14
    rcx = v7412;

    // 0x1417ea5cc: mov r14, r9
    r14 = v7295;

    // 0x1417ea5d3: shr rdi, 0x3c
    rdi = t45;

    // 0x1417ea5da: or bl, dil
    rbx = t46;

    // 0x1417ea5df: seta sil
    rsi = t47;

    // 0x1417ea5ed: mov r12, qword ptr [rbp - 0x118]
    r12 = v4775;

    // 0x1417ea5f4: mov r9, qword ptr [rbp - 0x110]
    r9 = v4973;

    // 0x1417ea617: mov r15, qword ptr [rbp - 0x158]
    r15 = v2673;

    // 0x1417ea61e: mov rax, qword ptr [rbp - 0x48]
    rax = v6565;

    // 0x1417ea625: mov rax, qword ptr [rbp - 0x98]
    rax = v7001;

    // 0x1417ea630: mov rax, qword ptr [rbp - 0xa0]
    rax = v7081;

    // 0x1417ea63b: seta al
    rax = t48;

    // 0x1417ea63e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7116;

    // 0x1417ea649: add r10d, r8d
    r10 = t49;

    // 0x1417ea64c: neg r10d
    r10 = t50;

    // 0x1417ea656: sete sil
    rsi = t51;

    // 0x1417ea65a: add r14b, dil
    r14 = t46;

    // 0x1417ea65d: add r14b, dl
    r14 = t46;

    // 0x1417ea660: and r8b, sil
    r8 = t52;

    // 0x1417ea663: or r8b, al
    r8 = t53;

    // 0x1417ea666: add r8b, bl
    r8 = t54;

    // 0x1417ea669: sub r14b, r8b
    r14 = t55;

    // 0x1417ea676: and rdx, rcx
    rdx = t56;

    // 0x1417ea679: movzx eax, r14b
    rax = t57;

    // 0x1417ea67d: shl rax, 0x3c
    rax = t58;

    // 0x1417ea681: or rdx, rax
    rdx = t59;

    // 0x1417ea684: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3711;

    // 0x1417ea68b: mov rax, rdi
    rax = v7673;

    // 0x1417ea68e: mov r11, qword ptr [rbp - 0x160]
    r11 = v3486;

    // 0x1417ea695: or rax, r11
    rax = v7677;

    // 0x1417ea698: lea rcx, [rdi + r11]
    rcx = v7677;

    // 0x1417ea69c: mov rsi, rcx
    rsi = v7686;

    // 0x1417ea6a2: mov rax, r11
    rax = v7677;

    // 0x1417ea6af: and rax, r10
    rax = t60;

    // 0x1417ea6b2: and rsi, r10
    rsi = t61;

    // 0x1417ea6b9: mov r8, r11
    r8 = v7677;

    // 0x1417ea6bc: shr r8, 0x24
    r8 = t62;

    // 0x1417ea6c2: or ebx, r8d
    rbx = t63;

    // 0x1417ea6c8: adc edi, r8d
    rdi = t64;

    // 0x1417ea6d1: sbb edi, ebx
    rdi = t65;

    // 0x1417ea6d3: mov rax, qword ptr [rbp - 0xa8]
    rax = v7219;

    // 0x1417ea6de: shl rdi, 0x24
    rdi = t66;

    // 0x1417ea6e2: or rdi, rcx
    rdi = v7796;

    // 0x1417ea6e5: sub rdi, rdx
    rdi = t67;

    // 0x1417ea6e8: mov r8, qword ptr [rbp - 0x58]
    r8 = v5572;

    // 0x1417ea6ec: imul rdi, r8
    rdi = v7810;

    // 0x1417ea6f0: add rdi, rdx
    rdi = t68;

    // 0x1417ea705: mov r14, qword ptr [rbp - 0x80]
    r14 = v7032;

    // 0x1417ea709: mov rcx, r14
    rcx = v7838;

    // 0x1417ea70c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5696;

    // 0x1417ea710: or rcx, rbx
    rcx = v7842;

    // 0x1417ea713: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3460;

    // 0x1417ea71a: sub rsi, rdi
    rsi = t69;

    // 0x1417ea721: sub rax, rdi
    rax = t70;

    // 0x1417ea724: sub rax, rcx
    rax = v7865;

    // 0x1417ea731: add rdx, rax
    rdx = t71;

    // 0x1417ea734: add rdi, rcx
    rdi = v7824;

    // 0x1417ea737: mov rax, rsi
    rax = v7853;

    // 0x1417ea73a: sub rax, rcx
    rax = v7899;

    // 0x1417ea73d: mov r10, qword ptr [rbp - 0x20]
    r10 = v6113;

    // 0x1417ea745: add rdi, rdx
    rdi = v7891;

    // 0x1417ea748: sub rax, rdx
    rax = v7901;

    // 0x1417ea74b: mov r9, qword ptr [rbp - 0x10]
    r9 = v6543;

    // 0x1417ea753: add rax, rdi
    rax = v7915;

    // 0x1417ea75d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2945;

    // 0x1417ea764: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3203;

    // 0x1417ea76b: sub rsi, rdx
    rsi = v7958;

    // 0x1417ea76e: imul rsi, r8
    rsi = v7960;

    // 0x1417ea772: mov rdi, r8
    rdi = v7818;

    // 0x1417ea783: sub rax, rsi
    rax = t72;

    // 0x1417ea78a: mov r8, rbx
    r8 = v7842;

    // 0x1417ea78d: add rax, rsi
    rax = v7968;

    // 0x1417ea79a: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3458;

    // 0x1417ea7a5: sub rcx, rax
    rcx = t73;

    // 0x1417ea7a8: sub rcx, rdx
    rcx = v8010;

    // 0x1417ea7ab: add rdx, rax
    rdx = v7994;

    // 0x1417ea7ae: neg rax
    rax = t74;

    // 0x1417ea7b1: mov rbx, r14
    rbx = v7838;

    // 0x1417ea7b8: sub rcx, rbx
    rcx = v8018;

    // 0x1417ea7c5: add rsi, rcx
    rsi = t75;

    // 0x1417ea7c8: add rdx, rbx
    rdx = v8026;

    // 0x1417ea7cb: sub rax, rbx
    rax = v8034;

    // 0x1417ea7d2: add rdx, rsi
    rdx = v8066;

    // 0x1417ea7d5: sub rax, rsi
    rax = v8074;

    // 0x1417ea7dc: add rax, rdx
    rax = v8086;

    // 0x1417ea7e6: mov rax, qword ptr [rbp - 0x188]
    rax = v2877;

    // 0x1417ea7ed: sub rax, r11
    rax = t76;

    // 0x1417ea7f5: add rax, r11
    rax = v7677;

    // 0x1417ea7ff: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3525;

    // 0x1417ea817: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3512;

    // 0x1417ea840: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7135;

    // 0x1417ea84d: or rcx, rdx
    rcx = v8234;

    // 0x1417ea850: imul rsi, rcx
    rsi = v8190;

    // 0x1417ea854: imul rcx, rax
    rcx = v8182;

    // 0x1417ea87e: mov r14, qword ptr [rbp - 0x128]
    r14 = v5384;

    // 0x1417ea893: add rax, rcx
    rax = v8302;

    // 0x1417ea896: imul rax, rdi
    rax = v8304;

    // 0x1417ea8a4: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3538;

    // 0x1417ea8ab: imul rsi, rdi
    rsi = t77;

    // 0x1417ea8af: mov r11, qword ptr [rbp - 0x108]
    r11 = v6223;

    // 0x1417ea8b6: sub rdi, r11
    rdi = v8318;

    // 0x1417ea8d5: sub rsi, r9
    rsi = v8320;

    // 0x1417ea8d8: mov r12, qword ptr [rbp - 0x38]
    r12 = v5935;

    // 0x1417ea8e0: add r8, rsi
    r8 = v8372;

    // 0x1417ea8e3: sub rdi, r8
    rdi = v8326;

    // 0x1417ea8e9: mov r10, r8
    r10 = v8392;

    // 0x1417ea8ec: sub r8, r11
    r8 = v8392;

    // 0x1417ea8ef: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5887;

    // 0x1417ea8f7: sub r8, r10
    r8 = v8402;

    // 0x1417ea904: add r11, r8
    r11 = v8424;

    // 0x1417ea907: add rsi, r9
    rsi = v8360;

    // 0x1417ea90a: sub rdi, r10
    rdi = v8384;

    // 0x1417ea90d: add rsi, r10
    rsi = v8412;

    // 0x1417ea910: mov r10, qword ptr [rbp - 0x20]
    r10 = v6113;

    // 0x1417ea918: sub rdi, r11
    rdi = v8442;

    // 0x1417ea91b: add rsi, r11
    rsi = v8460;

    // 0x1417ea91e: mov r11, qword ptr [rbp - 0x10]
    r11 = v6543;

    // 0x1417ea926: add rsi, rdi
    rsi = v8482;

    // 0x1417ea93a: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5767;

    // 0x1417ea948: add rsi, rdi
    rsi = v8507;

    // 0x1417ea95c: mov r8, qword ptr [rbp - 0x78]
    r8 = v6439;

    // 0x1417ea963: sub r8, rdi
    r8 = v8545;

    // 0x1417ea966: mov r9, r8
    r9 = v8553;

    // 0x1417ea97d: add rsi, rdi
    rsi = v8573;

    // 0x1417ea991: add rdi, r8
    rdi = v8591;

    // 0x1417ea9a9: sub rcx, rdx
    rcx = v8334;

    // 0x1417ea9bd: sub rcx, rdi
    rcx = v8628;

    // 0x1417ea9d1: sub rcx, r8
    rcx = v8650;

    // 0x1417ea9e5: sub rcx, r9
    rcx = v8672;

    // 0x1417ea9f9: add rsi, r13
    rsi = v8004;

    // 0x1417ea9ff: add rsi, rdx
    rsi = v8724;

    // 0x1417eaa02: add rsi, rdi
    rsi = v8732;

    // 0x1417eaa05: add rsi, r8
    rsi = v8740;

    // 0x1417eaa08: add rsi, r9
    rsi = v8748;

    // 0x1417eaa0b: add rsi, r10
    rsi = v8756;

    // 0x1417eaa1f: mov r12, r15
    r12 = v7517;

    // 0x1417eaa29: pop rbp
    rbp = v2057;

    // 0x1403cd937: mov rsp, r12
    rsp = v8790;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7532;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7545;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7560;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7783;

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
    r9 = v7937;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8106;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8139;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8486;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8824;

    // 0x14014ff7b: mov rax, rcx
    rax = v8818;

    // 0x14014ff88: mov r10, rsi
    r10 = v8952;

    // 0x14014ff8b: imul r10, r8
    r10 = t78;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8960;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t79;

    // 0x14014ff96: mov rcx, r10
    rcx = v8960;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t80;

    // 0x14014ff9d: shr rbx, cl
    rbx = t81;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8874;

    // 0x14014ffa3: xor rbx, r10
    rbx = t82;

    // 0x14014ffa6: imul rbx, r8
    rbx = t83;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t84;

    // 0x14014ffb1: or rax, r9
    rax = v8848;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t85;

    // 0x14014ffc9: neg rcx
    rcx = t86;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t87;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t88;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t89;

    // 0x14014fff8: imul rdx, rbx
    rdx = t90;

    // 0x140150003: sub r9, rdx
    r9 = t91;

    // 0x140150006: mov rdx, rax
    rdx = v9016;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t92;
    *(uint8_t*)0x7fff001fee4e = t93;
    *(uint8_t*)0x7fff001fee4d = t94;
    *(uint8_t*)0x7fff001fee4c = t95;
    *(uint8_t*)0x7fff001fee4b = t96;
    *(uint8_t*)0x7fff001fee4a = t97;
    *(uint8_t*)0x7fff001fee49 = t98;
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
    *(uint8_t*)0x7fff001fee77 = t99;
    *(uint8_t*)0x7fff001fee76 = t100;
    *(uint8_t*)0x7fff001fee75 = t101;
    *(uint8_t*)0x7fff001fee74 = t102;
    *(uint8_t*)0x7fff001fee73 = t103;
    *(uint8_t*)0x7fff001fee72 = t104;
    *(uint8_t*)0x7fff001fee71 = t105;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t106;
    *(uint8_t*)0x7fff001fee96 = t107;
    *(uint8_t*)0x7fff001fee95 = t108;
    *(uint8_t*)0x7fff001fee94 = t109;
    *(uint8_t*)0x7fff001fee93 = t110;
    *(uint8_t*)0x7fff001fee92 = t111;
    *(uint8_t*)0x7fff001fee91 = t112;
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
    *(uint8_t*)0x7fff001feecf = t113;
    *(uint8_t*)0x7fff001feece = t114;
    *(uint8_t*)0x7fff001feecd = t115;
    *(uint8_t*)0x7fff001feecc = t116;
    *(uint8_t*)0x7fff001feecb = t117;
    *(uint8_t*)0x7fff001feeca = t118;
    *(uint8_t*)0x7fff001feec9 = t119;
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
    *(uint8_t*)0x7fff001fee27 = t120;
    *(uint8_t*)0x7fff001fee26 = t121;
    *(uint8_t*)0x7fff001fee25 = t122;
    *(uint8_t*)0x7fff001fee24 = t123;
    *(uint8_t*)0x7fff001fee23 = t124;
    *(uint8_t*)0x7fff001fee22 = t125;
    *(uint8_t*)0x7fff001fee21 = t126;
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
    *(uint8_t*)0x7fff001fef2f = t127;
    *(uint8_t*)0x7fff001fef2e = t128;
    *(uint8_t*)0x7fff001fef2d = t129;
    *(uint8_t*)0x7fff001fef2c = t130;
    *(uint8_t*)0x7fff001fef2b = t131;
    *(uint8_t*)0x7fff001fef2a = t132;
    *(uint8_t*)0x7fff001fef29 = t133;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t134;
    *(uint8_t*)0x7fff001fef3e = t135;
    *(uint8_t*)0x7fff001fef3d = t136;
    *(uint8_t*)0x7fff001fef3c = t137;
    *(uint8_t*)0x7fff001fef3b = t138;
    *(uint8_t*)0x7fff001fef3a = t139;
    *(uint8_t*)0x7fff001fef39 = t140;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t141;
    *(uint8_t*)0x7fff001fef46 = t142;
    *(uint8_t*)0x7fff001fef45 = t143;
    *(uint8_t*)0x7fff001fef44 = t144;
    *(uint8_t*)0x7fff001fef43 = t145;
    *(uint8_t*)0x7fff001fef42 = t146;
    *(uint8_t*)0x7fff001fef41 = t147;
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
    *(uint8_t*)0x7fff001fef67 = t148;
    *(uint8_t*)0x7fff001fef66 = t149;
    *(uint8_t*)0x7fff001fef65 = t150;
    *(uint8_t*)0x7fff001fef64 = t151;
    *(uint8_t*)0x7fff001fef63 = t152;
    *(uint8_t*)0x7fff001fef62 = t153;
    *(uint8_t*)0x7fff001fef61 = t154;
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
    *(uint8_t*)0x7fff001fef97 = t155;
    *(uint8_t*)0x7fff001fef96 = t156;
    *(uint8_t*)0x7fff001fef95 = t157;
    *(uint8_t*)0x7fff001fef94 = t158;
    *(uint8_t*)0x7fff001fef93 = t159;
    *(uint8_t*)0x7fff001fef92 = t160;
    *(uint8_t*)0x7fff001fef91 = t161;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t162;
    *(uint8_t*)0x7fff001fef9e = t163;
    *(uint8_t*)0x7fff001fef9d = t164;
    *(uint8_t*)0x7fff001fef9c = t165;
    *(uint8_t*)0x7fff001fef9b = t166;
    *(uint8_t*)0x7fff001fef9a = t167;
    *(uint8_t*)0x7fff001fef99 = t168;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t169;
    *(uint8_t*)0x7fff001fefb6 = t170;
    *(uint8_t*)0x7fff001fefb5 = t171;
    *(uint8_t*)0x7fff001fefb4 = t172;
    *(uint8_t*)0x7fff001fefb3 = t173;
    *(uint8_t*)0x7fff001fefb2 = t174;
    *(uint8_t*)0x7fff001fefb1 = t175;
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

    // 0x14040ce47: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142038f83: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142038f94: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417e96d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t148;
    *(uint8_t*)0x7fff001fee36 = t149;
    *(uint8_t*)0x7fff001fee35 = t150;
    *(uint8_t*)0x7fff001fee34 = t151;
    *(uint8_t*)0x7fff001fee33 = t152;
    *(uint8_t*)0x7fff001fee32 = t153;
    *(uint8_t*)0x7fff001fee31 = t154;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417e9704: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc8867d8c4a428b5b;

    // 0x1417e9707: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1417e9715: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe1e8b6430bfb2c15;

    // 0x1417e9728: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc8867d8c4a428b5c;

    // 0x1417e972e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2843;

    // 0x1417e973e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1453bb8d24b25046;

    // 0x1417e974f: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t176;
    *(uint8_t*)0x7fff001fecae = t177;
    *(uint8_t*)0x7fff001fecad = t178;
    *(uint8_t*)0x7fff001fecac = t179;
    *(uint8_t*)0x7fff001fecab = t180;
    *(uint8_t*)0x7fff001fecaa = t181;
    *(uint8_t*)0x7fff001feca9 = t182;
    *(uint64_t*)0x7fff001feca8 = v2877;

    // 0x1417e9762: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1453bb8d24b25045;

    // 0x1417e976b: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2907;

    // 0x1417e977e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe1e8b6430bfb2c16;

    // 0x1417e97aa: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2945;

    // 0x1417e97eb: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1417e981b: cmp rdx, rdi
    *(bytes<0>*)<sym> = t190;

    // 0x1417e981e: adc r9d, r8d
    *(bytes<0>*)<sym> = t191;

    // 0x1417e9824: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e984a: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t192;
    *(uint8_t*)0x7fff001fecc6 = t193;
    *(uint8_t*)0x7fff001fecc5 = t194;
    *(uint8_t*)0x7fff001fecc4 = t195;
    *(uint8_t*)0x7fff001fecc3 = t196;
    *(uint8_t*)0x7fff001fecc2 = t197;
    *(uint8_t*)0x7fff001fecc1 = t198;
    *(uint64_t*)0x7fff001fecc0 = v3203;

    // 0x1417e987f: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2875;

    // 0x1417e98b5: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2941;

    // 0x1417e98c0: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x3f;
    *(uint8_t*)0x7fff001fed5e = 0x53;
    *(uint8_t*)0x7fff001fed5d = 0xa4;
    *(uint8_t*)0x7fff001fed5c = 0x8b;
    *(uint8_t*)0x7fff001fed5b = 0x19;
    *(uint8_t*)0x7fff001fed5a = 0x7c;
    *(uint8_t*)0x7fff001fed59 = 0xa3;
    *(uint64_t*)0x7fff001fed58 = v3380;

    // 0x1417e98cc: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t199;
    *(uint8_t*)0x7fff001fed9e = t200;
    *(uint8_t*)0x7fff001fed9d = t201;
    *(uint8_t*)0x7fff001fed9c = t202;
    *(uint8_t*)0x7fff001fed9b = t203;
    *(uint8_t*)0x7fff001fed9a = t204;
    *(uint8_t*)0x7fff001fed99 = t205;
    *(uint64_t*)0x7fff001fed98 = v3393;

    // 0x1417e98d8: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t206;
    *(uint8_t*)0x7fff001fed96 = t207;
    *(uint8_t*)0x7fff001fed95 = t208;
    *(uint8_t*)0x7fff001fed94 = t209;
    *(uint8_t*)0x7fff001fed93 = t210;
    *(uint8_t*)0x7fff001fed92 = t211;
    *(uint8_t*)0x7fff001fed91 = t212;
    *(uint64_t*)0x7fff001fed90 = v3406;

    // 0x1417e98e4: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3419;

    // 0x1417e98f0: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t213;
    *(uint8_t*)0x7fff001fed8e = t214;
    *(uint8_t*)0x7fff001fed8d = t215;
    *(uint8_t*)0x7fff001fed8c = t216;
    *(uint8_t*)0x7fff001fed8b = t217;
    *(uint8_t*)0x7fff001fed8a = t218;
    *(uint8_t*)0x7fff001fed89 = t219;
    *(uint64_t*)0x7fff001fed88 = v3432;

    // 0x1417e98ff: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t220;
    *(uint8_t*)0x7fff001fedb6 = t221;
    *(uint8_t*)0x7fff001fedb5 = t222;
    *(uint8_t*)0x7fff001fedb4 = t223;
    *(uint8_t*)0x7fff001fedb3 = t224;
    *(uint8_t*)0x7fff001fedb2 = t225;
    *(uint8_t*)0x7fff001fedb1 = t226;
    *(uint64_t*)0x7fff001fedb0 = v3445;

    // 0x1417e9913: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t227;
    *(uint8_t*)0x7fff001fecce = t228;
    *(uint8_t*)0x7fff001feccd = t229;
    *(uint8_t*)0x7fff001feccc = t230;
    *(uint8_t*)0x7fff001feccb = t231;
    *(uint8_t*)0x7fff001fecca = t232;
    *(uint8_t*)0x7fff001fecc9 = t233;
    *(uint64_t*)0x7fff001fecc8 = v3460;

    // 0x1417e9922: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t234;
    *(uint8_t*)0x7fff001fed06 = t235;
    *(uint8_t*)0x7fff001fed05 = t236;
    *(uint8_t*)0x7fff001fed04 = t237;
    *(uint8_t*)0x7fff001fed03 = t238;
    *(uint8_t*)0x7fff001fed02 = t239;
    *(uint8_t*)0x7fff001fed01 = t240;
    *(uint64_t*)0x7fff001fed00 = v3473;

    // 0x1417e9931: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t241;
    *(uint8_t*)0x7fff001fecd6 = t242;
    *(uint8_t*)0x7fff001fecd5 = t243;
    *(uint8_t*)0x7fff001fecd4 = t244;
    *(uint8_t*)0x7fff001fecd3 = t245;
    *(uint8_t*)0x7fff001fecd2 = t246;
    *(uint8_t*)0x7fff001fecd1 = t247;
    *(uint64_t*)0x7fff001fecd0 = v3486;

    // 0x1417e9940: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t248;
    *(uint8_t*)0x7fff001fecee = t249;
    *(uint8_t*)0x7fff001feced = t250;
    *(uint8_t*)0x7fff001fecec = t251;
    *(uint8_t*)0x7fff001feceb = t252;
    *(uint8_t*)0x7fff001fecea = t253;
    *(uint8_t*)0x7fff001fece9 = t254;
    *(uint64_t*)0x7fff001fece8 = v3499;

    // 0x1417e994f: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3512;

    // 0x1417e995e: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3525;

    // 0x1417e996d: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t255;
    *(uint8_t*)0x7fff001feca6 = t256;
    *(uint8_t*)0x7fff001feca5 = t257;
    *(uint8_t*)0x7fff001feca4 = t258;
    *(uint8_t*)0x7fff001feca3 = t259;
    *(uint8_t*)0x7fff001feca2 = t260;
    *(uint8_t*)0x7fff001feca1 = t261;
    *(uint64_t*)0x7fff001feca0 = v3538;

    // 0x1417e9978: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3551;

    // 0x1417e998d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3566;

    // 0x1417e99c5: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3458;

    // 0x1417e99fc: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1417e9a07: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3711;

    // 0x1417e9a3b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3301;

    // 0x1417e9a9b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3848;

    // 0x1417e9b27: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3797;

    // 0x1417e9b4a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xbe;
    *(uint8_t*)0x7fff001fedf6 = 0xde;
    *(uint8_t*)0x7fff001fedf5 = 0x28;
    *(uint8_t*)0x7fff001fedf4 = 0xd0;
    *(uint8_t*)0x7fff001fedf3 = 0xed;
    *(uint8_t*)0x7fff001fedf2 = 0x7e;
    *(uint8_t*)0x7fff001fedf1 = 0xd4;
    *(uint64_t*)0x7fff001fedf0 = v3994;

    // 0x1417e9ba3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x98a70480ac11e90b;

    // 0x1417e9bb1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4184;

    // 0x1417e9bff: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v4304;

    // 0x1417e9c64: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4407;

    // 0x1417e9c6c: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4422;

    // 0x1417e9c7d: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xe9;
    *(uint8_t*)0x7fff001fecf6 = 0x55;
    *(uint8_t*)0x7fff001fecf5 = 0x37;
    *(uint8_t*)0x7fff001fecf4 = 0xb1;
    *(uint8_t*)0x7fff001fecf3 = 0x1;
    *(uint8_t*)0x7fff001fecf2 = 0xb0;
    *(uint8_t*)0x7fff001fecf1 = 0x5;
    *(uint64_t*)0x7fff001fecf0 = v4439;

    // 0x1417e9c93: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x6a;
    *(uint8_t*)0x7fff001fed6e = 0x46;
    *(uint8_t*)0x7fff001fed6d = 0xcb;
    *(uint8_t*)0x7fff001fed6c = 0x6b;
    *(uint8_t*)0x7fff001fed6b = 0x85;
    *(uint8_t*)0x7fff001fed6a = 0x53;
    *(uint8_t*)0x7fff001fed69 = 0x2d;
    *(uint64_t*)0x7fff001fed68 = v4466;

    // 0x1417e9c9e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4485;

    // 0x1417e9cdc: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4542;

    // 0x1417e9d00: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x89;
    *(uint8_t*)0x7fff001fedce = 0xa7;
    *(uint8_t*)0x7fff001fedcd = 0x25;
    *(uint8_t*)0x7fff001fedcc = 0x35;
    *(uint8_t*)0x7fff001fedcb = 0xb3;
    *(uint8_t*)0x7fff001fedca = 0x5c;
    *(uint8_t*)0x7fff001fedc9 = 0x5a;
    *(uint64_t*)0x7fff001fedc8 = v4582;

    // 0x1417e9da3: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x36;
    *(uint8_t*)0x7fff001fed1e = 0xbd;
    *(uint8_t*)0x7fff001fed1d = 0xfc;
    *(uint8_t*)0x7fff001fed1c = 0xd;
    *(uint8_t*)0x7fff001fed1b = 0xcb;
    *(uint8_t*)0x7fff001fed1a = 0xdd;
    *(uint8_t*)0x7fff001fed19 = 0x1e;
    *(uint64_t*)0x7fff001fed18 = v4775;

    // 0x1417e9e58: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v4973;

    // 0x1417e9f1e: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5205;

    // 0x1417e9f37: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5232;

    // 0x1417e9f7e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb62057fb17292acd;

    // 0x1417e9fb6: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5384;

    // 0x1417ea049: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x54;

    // 0x1417ea055: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5572;

    // 0x1417ea0af: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2cc6527cb151c1a1;

    // 0x1417ea0c4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5696;

    // 0x1417ea0f7: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x5a;
    *(uint8_t*)0x7fff001fed16 = 0x54;
    *(uint8_t*)0x7fff001fed15 = 0x6d;
    *(uint8_t*)0x7fff001fed14 = 0x89;
    *(uint8_t*)0x7fff001fed13 = 0xb9;
    *(uint8_t*)0x7fff001fed12 = 0x96;
    *(uint8_t*)0x7fff001fed11 = 0xa1;
    *(uint64_t*)0x7fff001fed10 = v5767;

    // 0x1417ea156: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5887;

    // 0x1417ea15d: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x67;
    *(uint8_t*)0x7fff001fed3e = 0x70;
    *(uint8_t*)0x7fff001fed3d = 0xe2;
    *(uint8_t*)0x7fff001fed3c = 0xf7;
    *(uint8_t*)0x7fff001fed3b = 0xc4;
    *(uint8_t*)0x7fff001fed3a = 0xb5;
    *(uint8_t*)0x7fff001fed39 = 0x55;
    *(uint64_t*)0x7fff001fed38 = v2796;

    // 0x1417ea177: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5935;

    // 0x1417ea20b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6113;

    // 0x1417ea220: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x32ae40316e1d549c;

    // 0x1417ea260: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe833521aff301769;

    // 0x1417ea275: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6223;

    // 0x1417ea28a: mov dword ptr [r10 + r9], ecx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1417ea2a5: movups xmmword ptr [r10 + r9], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x6a46cb6b85532d58;

    // 0x1417ea2b5: mov qword ptr [rsi + r9], r10
    *(uint64_t*)0x7fff001fed40 = v6276;

    // 0x1417ea2f8: mov qword ptr [r10 + r12], rcx
    *(uint8_t*)0x7fff001fed47 = 0x89;
    *(uint8_t*)0x7fff001fed46 = 0xa7;
    *(uint8_t*)0x7fff001fed45 = 0x25;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0xb3;
    *(uint8_t*)0x7fff001fed42 = 0x5c;
    *(uint8_t*)0x7fff001fed41 = 0x5a;
    *(uint64_t*)0x7fff001fed40 = v6339;

    // 0x1417ea310: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x68bf4ea6f1d4137b;

    // 0x1417ea347: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x79;
    *(uint8_t*)0x7fff001fedbe = 0xb8;
    *(uint8_t*)0x7fff001fedbd = 0x8d;
    *(uint8_t*)0x7fff001fedbc = 0x22;
    *(uint8_t*)0x7fff001fedbb = 0xce;
    *(uint8_t*)0x7fff001fedba = 0x4d;
    *(uint8_t*)0x7fff001fedb9 = 0xba;
    *(uint64_t*)0x7fff001fedb8 = v6439;

    // 0x1417ea38c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6543;

    // 0x1417ea397: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x83;
    *(uint8_t*)0x7fff001fedee = 0x22;
    *(uint8_t*)0x7fff001feded = 0x46;
    *(uint8_t*)0x7fff001fedec = 0x9f;
    *(uint8_t*)0x7fff001fedeb = 0x33;
    *(uint8_t*)0x7fff001fedea = 0xf4;
    *(uint8_t*)0x7fff001fede9 = 0xf2;
    *(uint64_t*)0x7fff001fede8 = v6565;

    // 0x1417ea3fd: and r15d, edx
    *(bytes<0>*)<sym> = t262;

    // 0x1417ea45b: cmp r11, r9
    *(bytes<0>*)<sym> = t263;

    // 0x1417ea45e: adc r8d, r14d
    *(bytes<0>*)<sym> = t264;

    // 0x1417ea464: cmp r11, rcx
    *(bytes<0>*)<sym> = t265;

    // 0x1417ea467: sbb r8d, r15d
    *(bytes<0>*)<sym> = t266;

    // 0x1417ea4c0: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7001;

    // 0x1417ea4e7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7032;

    // 0x1417ea4f9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t267;
    *(uint8_t*)0x7fff001fed96 = t268;
    *(uint8_t*)0x7fff001fed95 = t269;
    *(uint8_t*)0x7fff001fed94 = t270;
    *(uint8_t*)0x7fff001fed93 = t271;
    *(uint8_t*)0x7fff001fed92 = t272;
    *(uint8_t*)0x7fff001fed91 = t273;
    *(uint64_t*)0x7fff001fed90 = v7081;

    // 0x1417ea511: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7116;

    // 0x1417ea51c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7135;

    // 0x1417ea549: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7197;

    // 0x1417ea554: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7219;

    // 0x1417ea56b: or eax, edi
    *(bytes<0>*)<sym> = t274;

    // 0x1417ea56d: lea ecx, [rdx + rdi]
    *(bytes<0>*)<sym> = t274;

    // 0x1417ea57a: mov eax, edi
    *(bytes<0>*)<sym> = t274;

    // 0x1417ea57c: and eax, r11d
    *(bytes<0>*)<sym> = t275;

    // 0x1417ea57f: and ebx, r11d
    *(bytes<0>*)<sym> = t276;

    // 0x1417ea596: mov esi, r10d
    *(bytes<0>*)<sym> = t277;

    // 0x1417ea599: and esi, r11d
    *(bytes<0>*)<sym> = t278;

    // 0x1417ea59c: lea r14d, [r15 + r10]
    *(bytes<0>*)<sym> = t277;

    // 0x1417ea5a0: or r10d, r15d
    *(bytes<0>*)<sym> = t277;

    // 0x1417ea5a5: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417ea5ad: cmp ecx, ebx
    *(bytes<0>*)<sym> = t279;

    // 0x1417ea5b9: and eax, r11d
    *(bytes<0>*)<sym> = t280;

    // 0x1417ea5bf: sub r14d, r8d
    *(bytes<0>*)<sym> = t281;

    // 0x1417ea5c2: and r11d, r14d
    *(bytes<0>*)<sym> = t282;

    // 0x1417ea5dd: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417ea5fb: mov qword ptr [r13 + r12], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7465;

    // 0x1417ea603: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417ea614: cmp r11d, eax
    *(bytes<0>*)<sym> = t283;

    // 0x1417ea622: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = 0x83;
    *(uint8_t*)0x7fff001fee46 = 0x22;
    *(uint8_t*)0x7fff001fee45 = 0x46;
    *(uint8_t*)0x7fff001fee44 = 0x9f;
    *(uint8_t*)0x7fff001fee43 = 0x33;
    *(uint8_t*)0x7fff001fee42 = 0xf4;
    *(uint8_t*)0x7fff001fee41 = 0xf2;
    *(uint64_t*)0x7fff001fee40 = v7519;

    // 0x1417ea62c: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7532;

    // 0x1417ea637: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
    *(uint64_t*)0x7fff001fee70 = v7545;

    // 0x1417ea645: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7560;

    // 0x1417ea649: add r10d, r8d
    *(bytes<0>*)<sym> = t291;

    // 0x1417ea64c: neg r10d
    *(bytes<0>*)<sym> = t292;

    // 0x1417ea64f: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t293;

    // 0x1417ea679: movzx eax, r14b
    *(bytes<0>*)<sym> = t294;
    *(bytes<0>*)<sym> = t295;

    // 0x1417ea6c2: or ebx, r8d
    *(bytes<0>*)<sym> = t296;

    // 0x1417ea6c5: cmp rsi, rax
    *(bytes<0>*)<sym> = t297;

    // 0x1417ea6c8: adc edi, r8d
    *(bytes<0>*)<sym> = t298;

    // 0x1417ea6ce: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7709;

    // 0x1417ea6d1: sbb edi, ebx
    *(bytes<0>*)<sym> = t299;

    // 0x1417ea6da: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7783;

    // 0x1417ea756: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v7937;

    // 0x1417ea7df: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t307;
    *(uint8_t*)0x7fff001fef36 = t308;
    *(uint8_t*)0x7fff001fef35 = t309;
    *(uint8_t*)0x7fff001fef34 = t310;
    *(uint8_t*)0x7fff001fef33 = t311;
    *(uint8_t*)0x7fff001fef32 = t312;
    *(uint8_t*)0x7fff001fef31 = t313;
    *(uint64_t*)0x7fff001fef30 = v8106;

    // 0x1417ea7f8: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
    *(uint64_t*)0x7fff001fef60 = v8139;

    // 0x1417ea866: mov qword ptr [r15 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v8264;

    // 0x1417ea86d: mov qword ptr [r15 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8256;

    // 0x1417ea929: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8486;

    // 0x1417ea994: mov qword ptr [r15 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v8603;

    // 0x1403cd93a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1403cd93f;

    // 0x1403cd947: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1403cd94b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8830;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t321;
    *(uint8_t*)0x7fff001fefee = t322;
    *(uint8_t*)0x7fff001fefed = t323;
    *(uint8_t*)0x7fff001fefec = t324;
    *(uint8_t*)0x7fff001fefeb = t325;
    *(uint8_t*)0x7fff001fefea = t326;
    *(uint8_t*)0x7fff001fefe9 = t327;
    *(uint64_t*)0x7fff001fefe8 = v8838;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t328;
    *(uint8_t*)0x7fff001fefe6 = t329;
    *(uint8_t*)0x7fff001fefe5 = t330;
    *(uint8_t*)0x7fff001fefe4 = t331;
    *(uint8_t*)0x7fff001fefe3 = t332;
    *(uint8_t*)0x7fff001fefe2 = t333;
    *(uint8_t*)0x7fff001fefe1 = t334;
    *(uint64_t*)0x7fff001fefe0 = v8870;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t335;
    *(uint8_t*)0x7fff001fefde = t336;
    *(uint8_t*)0x7fff001fefdd = t337;
    *(uint8_t*)0x7fff001fefdc = t338;
    *(uint8_t*)0x7fff001fefdb = t339;
    *(uint8_t*)0x7fff001fefda = t340;
    *(uint8_t*)0x7fff001fefd9 = t341;
    *(uint64_t*)0x7fff001fefd8 = v8868;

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
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;
```
