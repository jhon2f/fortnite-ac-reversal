# Devirtualized pseudocode — chain driver_1403ba9e5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ba9e5` |
| seed | `0x7fe3391b43f8d2f3` |
| insns_emulated | `3693` |
| expected_insns | `1629` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c18dc8517cfac8f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1530 |
| raw mem_writes | 5443 |
| stmts after lifting | 3049 |
| constant-only writes before fold | 2028 |
| constant-only writes after fold  | 2028 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 1271 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x1c18dc8517cf9ceb
   rcx = 0x7fff001ff058
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c18dc8517cfac91
```

## CSE common sub-expressions

```
    t1 = (v4268 ^ v4266)
    t2 = (v4270 * v4266)
    t3 = (v4281 >> 0x3c)
    t4 = (v4290 >> 0x20)
    t5 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
    t6 = (v4299 ^ v4277)
    t7 = (v4326 * v4266)
    t8 = (v4339 ^ v4337)
    t9 = (v4341 * v4337)
   t10 = (v4352 >> 0x3c)
   t11 = (v4361 >> 0x20)
   t12 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t13 = (v4370 ^ v4348)
   t14 = (v4377 * v4337)
   t15 = (v4333 ^ v4384)
   t16 = (v4399 ^ v4397)
   t17 = (v4412 * v4397)
   t18 = (v4423 >> 0x3c)
   t19 = (v4432 >> 0x20)
   t20 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
   t21 = (v4448 ^ v4388)
   t22 = (v4441 ^ v4419)
   t23 = (v4457 * v4397)
   t24 = (v4464 ^ v4395)
   t25 = (v4486 ^ v4479)
   t26 = (v4488 | v4450)
   t27 = (v4504 ^ v4502)
   t28 = (v4506 * v4502)
   t29 = (v4517 >> 0x3c)
   t30 = (v4526 >> 0x20)
   t31 = (v4528 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
   t32 = (v4535 ^ v4513)
   t33 = (v4542 * v4502)
   t34 = (v4549 ^ v4395)
   t35 = (v4560 ^ v4553)
   t36 = (v4562 | v4495)
   t37 = concat(0x0, ((v4612 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4810)
   t39 = (v4811 | v4829)
   t40 = (v4860 * v4842)
   t41 = (v4866 + v4862)
   t42 = (v4878 * v2048)
   t43 = (v4895 * v2050)
   t44 = (v4998 * v2049)
   t45 = (v9204 ^ v9202)
   t46 = (v9206 * v9202)
   t47 = (v9217 >> 0x3c)
   t48 = (v9226 >> 0x20)
   t49 = (v9228 >> (zext<64>(extract<7:0>(v9219)) & 0x3f))
   t50 = (v9235 ^ v9213)
   t51 = (v9252 * v9202)
   t52 = (v9259 ^ v4395)
   t53 = (v9306 - v9294)
   t54 = (v9322 + v9314)
   t55 = (v9324 * v4811)
   t56 = (v9374 + v9382)
   t57 = (v9407 - v9409)
   t58 = (v9419 + v9411)
   t59 = (v9565 - v9540)
   t60 = (v9581 + v9573)
   t61 = (v9540 + v5170)
   t62 = (v9583 * v9599)
   t63 = (v9591 + v9601)
   t64 = (v9639 + v4897)
   t65 = (v9673 - v9669)
   t66 = (v9715 - v9689)
   t67 = (v9743 + v9699)
   t68 = (v9759 - v9689)
   t69 = (v9641 - v9689)
   t70 = (v9809 + v9801)
   t71 = (v9835 + v9827)
   t72 = (v9811 * v9599)
   t73 = (v9837 + v9845)
   t74 = (v9878 + v9874)
   t75 = (v9888 + v9880)
   t76 = (v9906 - v9900)
   t77 = (v9918 + v9910)
   t78 = (v9874 - v9932)
   t79 = (v9940 + v9717)
   t80 = (v9717 - v9956)
   t81 = (v9966 + v9958)
   t82 = (v9968 * v9599)
   t83 = (v9976 + v9956)
   t84 = (v10001 - v10008)
   t85 = (v10018 + v10010)
   t86 = (v10020 * v9599)
   t87 = (v10028 + v10008)
   t88 = (v10287 * v9599)
   t89 = (v10498 - v9932)
   t90 = (v10510 + v10502)
   t91 = (v9890 - v9932)
   t92 = (v10564 + v10556)
   t93 = (v10566 * v10574)
   t94 = (v10486 * v10580)
   t95 = (v10609 + v10587)
   t96 = (v9932 + v10653)
   t97 = (v10681 + v10673)
   t98 = (v10683 + v10576)
   t99 = (v11095 * v4811)
  t100 = (v11155 + v11103)
  t101 = (v11163 + v9386)
  t102 = (v11179 + v11171)
  t103 = extract<63:56>(v2048)
  t104 = extract<55:48>(v2048)
  t105 = extract<47:40>(v2048)
  t106 = extract<39:32>(v2048)
  t107 = extract<31:24>(v2048)
  t108 = extract<23:16>(v2048)
  t109 = extract<15:8>(v2048)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2054)
  t118 = extract<55:48>(v2054)
  t119 = extract<47:40>(v2054)
  t120 = extract<39:32>(v2054)
  t121 = extract<31:24>(v2054)
  t122 = extract<23:16>(v2054)
  t123 = extract<15:8>(v2054)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2051)
  t139 = extract<55:48>(v2051)
  t140 = extract<47:40>(v2051)
  t141 = extract<39:32>(v2051)
  t142 = extract<31:24>(v2051)
  t143 = extract<23:16>(v2051)
  t144 = extract<15:8>(v2051)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2057)
  t160 = extract<55:48>(v2057)
  t161 = extract<47:40>(v2057)
  t162 = extract<39:32>(v2057)
  t163 = extract<31:24>(v2057)
  t164 = extract<23:16>(v2057)
  t165 = extract<15:8>(v2057)
  t166 = extract<63:56>(v2403)
  t167 = extract<55:48>(v2403)
  t168 = extract<47:40>(v2403)
  t169 = extract<39:32>(v2403)
  t170 = extract<31:24>(v2403)
  t171 = extract<23:16>(v2403)
  t172 = extract<15:8>(v2403)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2049)
  t181 = extract<55:48>(v2049)
  t182 = extract<47:40>(v2049)
  t183 = extract<39:32>(v2049)
  t184 = extract<31:24>(v2049)
  t185 = extract<23:16>(v2049)
  t186 = extract<15:8>(v2049)
  t187 = extract<63:56>(v4264)
  t188 = extract<55:48>(v4264)
  t189 = extract<47:40>(v4264)
  t190 = extract<39:32>(v4264)
  t191 = extract<31:24>(v4264)
  t192 = extract<23:16>(v4264)
  t193 = extract<15:8>(v4264)
  t194 = extract<63:56>(v4395)
  t195 = extract<55:48>(v4395)
  t196 = extract<47:40>(v4395)
  t197 = extract<39:32>(v4395)
  t198 = extract<31:24>(v4395)
  t199 = extract<23:16>(v4395)
  t200 = extract<15:8>(v4395)
  t201 = (extract<31:0>(v4614) & 0x1)
  t202 = extract<63:56>(v4811)
  t203 = extract<55:48>(v4811)
  t204 = extract<47:40>(v4811)
  t205 = extract<39:32>(v4811)
  t206 = extract<31:24>(v4810)
  t207 = extract<23:16>(v4810)
  t208 = extract<15:8>(v4810)
  t209 = extract<63:56>(v4842)
  t210 = extract<55:48>(v4842)
  t211 = extract<47:40>(v4842)
  t212 = extract<39:32>(v4842)
  t213 = extract<31:24>(v4842)
  t214 = extract<23:16>(v4842)
  t215 = extract<15:8>(v4842)
  t216 = extract<63:56>(v4880)
  t217 = extract<55:48>(v4880)
  t218 = extract<47:40>(v4880)
  t219 = extract<39:32>(v4880)
  t220 = extract<31:24>(v4880)
  t221 = extract<23:16>(v4880)
  t222 = extract<15:8>(v4880)
  t223 = extract<63:56>(v4897)
  t224 = extract<55:48>(v4897)
  t225 = extract<47:40>(v4897)
  t226 = extract<39:32>(v4897)
  t227 = extract<31:24>(v4897)
  t228 = extract<23:16>(v4897)
  t229 = extract<15:8>(v4897)
  t230 = extract<63:56>(v5000)
  t231 = extract<55:48>(v5000)
  t232 = extract<47:40>(v5000)
  t233 = extract<39:32>(v5000)
  t234 = extract<31:24>(v5000)
  t235 = extract<23:16>(v5000)
  t236 = extract<15:8>(v5000)
  t237 = extract<63:56>(v5664)
  t238 = extract<55:48>(v5664)
  t239 = extract<47:40>(v5664)
  t240 = extract<39:32>(v5664)
  t241 = extract<31:24>(v5664)
  t242 = extract<23:16>(v5664)
  t243 = extract<15:8>(v5664)
  t244 = extract<63:56>(v5690)
  t245 = extract<55:48>(v5690)
  t246 = extract<47:40>(v5690)
  t247 = extract<39:32>(v5690)
  t248 = extract<31:24>(v5690)
  t249 = extract<23:16>(v5690)
  t250 = extract<15:8>(v5690)
  t251 = extract<63:56>(v9386)
  t252 = extract<55:48>(v9386)
  t253 = extract<47:40>(v9386)
  t254 = extract<39:32>(v9386)
  t255 = extract<31:24>(v9386)
  t256 = extract<23:16>(v9386)
  t257 = extract<15:8>(v9386)
  t258 = extract<63:56>(v9394)
  t259 = extract<55:48>(v9394)
  t260 = extract<47:40>(v9394)
  t261 = extract<39:32>(v9394)
  t262 = extract<31:24>(v9394)
  t263 = extract<23:16>(v9394)
  t264 = extract<15:8>(v9394)
  t265 = extract<63:56>(v9605)
  t266 = extract<55:48>(v9605)
  t267 = extract<47:40>(v9605)
  t268 = extract<39:32>(v9605)
  t269 = extract<31:24>(v9605)
  t270 = extract<23:16>(v9605)
  t271 = extract<15:8>(v9605)
  t272 = extract<63:56>(v9849)
  t273 = extract<55:48>(v9849)
  t274 = extract<47:40>(v9849)
  t275 = extract<39:32>(v9849)
  t276 = extract<31:24>(v9849)
  t277 = extract<23:16>(v9849)
  t278 = extract<15:8>(v9849)
  t279 = extract<63:56>(v9980)
  t280 = extract<55:48>(v9980)
  t281 = extract<47:40>(v9980)
  t282 = extract<39:32>(v9980)
  t283 = extract<31:24>(v9980)
  t284 = extract<23:16>(v9980)
  t285 = extract<15:8>(v9980)
  t286 = extract<63:56>(v10032)
  t287 = extract<55:48>(v10032)
  t288 = extract<47:40>(v10032)
  t289 = extract<39:32>(v10032)
  t290 = extract<31:24>(v10032)
  t291 = extract<23:16>(v10032)
  t292 = extract<15:8>(v10032)
  t293 = extract<63:56>(v10299)
  t294 = extract<55:48>(v10299)
  t295 = extract<47:40>(v10299)
  t296 = extract<39:32>(v10299)
  t297 = extract<31:24>(v10299)
  t298 = extract<23:16>(v10299)
  t299 = extract<15:8>(v10299)
  t300 = extract<63:56>(v10617)
  t301 = extract<55:48>(v10617)
  t302 = extract<47:40>(v10617)
  t303 = extract<39:32>(v10617)
  t304 = extract<31:24>(v10617)
  t305 = extract<23:16>(v10617)
  t306 = extract<15:8>(v10617)
  t307 = extract<63:56>(v10691)
  t308 = extract<55:48>(v10691)
  t309 = extract<47:40>(v10691)
  t310 = extract<39:32>(v10691)
  t311 = extract<31:24>(v10691)
  t312 = extract<23:16>(v10691)
  t313 = extract<15:8>(v10691)
  t314 = extract<7:0>(v11249)
  t315 = (0x2 * extract<7:0>(v11249))
  t316 = (0x3 * extract<7:0>(v11249))
  t317 = (0x4 * extract<7:0>(v11249))
  t318 = (0x5 * extract<7:0>(v11249))
  t319 = (0x6 * extract<7:0>(v11249))
  t320 = (0x7 * extract<7:0>(v11249))
  t321 = (0x8 * extract<7:0>(v11249))
  t322 = (0x9 * extract<7:0>(v11249))
  t323 = (0xa * extract<7:0>(v11249))
  t324 = (0xb * extract<7:0>(v11249))
  t325 = (0xc * extract<7:0>(v11249))
  t326 = (0xd * extract<7:0>(v11249))
  t327 = (0xe * extract<7:0>(v11249))
  t328 = (0xf * extract<7:0>(v11249))
  t329 = (0x10 * extract<7:0>(v11249))
  t330 = (0x11 * extract<7:0>(v11249))
  t331 = (0x12 * extract<7:0>(v11249))
  t332 = (0x13 * extract<7:0>(v11249))
  t333 = (0x14 * extract<7:0>(v11249))
  t334 = (0x15 * extract<7:0>(v11249))
  t335 = (0x16 * extract<7:0>(v11249))
  t336 = (0x17 * extract<7:0>(v11249))
  t337 = (0x18 * extract<7:0>(v11249))
  t338 = (0x19 * extract<7:0>(v11249))
  t339 = (0x1a * extract<7:0>(v11249))
  t340 = (0x1b * extract<7:0>(v11249))
  t341 = (0x1c * extract<7:0>(v11249))
  t342 = (0x1d * extract<7:0>(v11249))
  t343 = (0x1e * extract<7:0>(v11249))
  t344 = (0x1f * extract<7:0>(v11249))
  t345 = (0x20 * extract<7:0>(v11249))
  t346 = (0x21 * extract<7:0>(v11249))
  t347 = (0x22 * extract<7:0>(v11249))
  t348 = (0x23 * extract<7:0>(v11249))
  t349 = (0x24 * extract<7:0>(v11249))
  t350 = (0x25 * extract<7:0>(v11249))
  t351 = (0x26 * extract<7:0>(v11249))
  t352 = (0x27 * extract<7:0>(v11249))
  t353 = (0x28 * extract<7:0>(v11249))
  t354 = (0x29 * extract<7:0>(v11249))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016f0d5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14290e3c5: mov rbp, rsp
    rbp = v2770;

    // 0x14290e3d6: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14290e3de: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14290e3e6: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x14290e40c: mov rdx, r10
    rdx = v2829;

    // 0x14290e40f: xor rdx, rax
    rdx = v2831;

    // 0x14290e416: mov rcx, rdx
    rcx = v2842;

    // 0x14290e41d: mov rsi, rdx
    rsi = v2842;

    // 0x14290e432: mov rdi, rsi
    rdi = v2880;

    // 0x14290e43f: mov rdx, r10
    rdx = v2829;

    // 0x14290e442: xor rdx, rax
    rdx = v2886;

    // 0x14290e449: mov rcx, rdx
    rcx = v2897;

    // 0x14290e450: mov rsi, rdx
    rsi = v2897;

    // 0x14290e471: mov r11, rax
    r11 = v2946;

    // 0x14290e482: mov rax, r10
    rax = v2829;

    // 0x14290e485: xor rax, rdx
    rax = v2966;

    // 0x14290e48c: mov rcx, rax
    rcx = v2977;

    // 0x14290e493: mov rsi, rax
    rsi = v2977;

    // 0x14290e4bb: mov r8, rdi
    r8 = v2884;

    // 0x14290e4e5: mov rdi, r10
    rdi = v2829;

    // 0x14290e4e8: xor rdi, rsi
    rdi = v3095;

    // 0x14290e4ef: mov rcx, rdi
    rcx = v3106;

    // 0x14290e4f6: mov r9, rdi
    r9 = v3106;

    // 0x14290e526: mov r15, rcx
    r15 = v3194;

    // 0x14290e53a: mov rdi, r10
    rdi = v2829;

    // 0x14290e53d: xor rdi, rdx
    rdi = v3209;

    // 0x14290e544: mov rcx, rdi
    rcx = v3220;

    // 0x14290e54b: mov rsi, rdi
    rsi = v3220;

    // 0x14290e55f: mov r11, r10
    r11 = v2829;

    // 0x14290e562: xor r11, r9
    r11 = v3249;

    // 0x14290e569: mov rcx, r11
    rcx = v3260;

    // 0x14290e570: mov r8, r11
    r8 = v3260;

    // 0x14290e5a2: mov rdi, r10
    rdi = v2829;

    // 0x14290e5a5: xor rdi, rsi
    rdi = v3327;

    // 0x14290e5ac: mov rcx, rdi
    rcx = v3338;

    // 0x14290e5b3: mov r9, rdi
    r9 = v3338;

    // 0x14290e5c4: mov rdi, r8
    rdi = v3307;

    // 0x14290e5de: mov r8, rcx
    r8 = v3400;

    // 0x14290e5eb: mov r9, r10
    r9 = v2829;

    // 0x14290e5ee: xor r9, rsi
    r9 = v3409;

    // 0x14290e5f5: mov rcx, r9
    rcx = v3420;

    // 0x14290e5fc: mov r11, r9
    r11 = v3420;

    // 0x14290e638: mov rdi, rdx
    rdi = v3528;

    // 0x14290e642: mov r9, rbx
    r9 = v2805;

    // 0x14290e6ae: mov rdx, rcx
    rdx = v3730;

    // 0x14290e6b1: mov r8, rcx
    r8 = v3730;

    // 0x14290e6b8: or rdx, r15
    rdx = v3196;

    // 0x14290e6c3: imul rcx, rdx
    rcx = v3770;

    // 0x14290e6d3: mov r15, qword ptr [rbp - 0x70]
    r15 = v2807;

    // 0x14290e6de: mov rdi, rsi
    rdi = v3795;

    // 0x14290e709: imul rax, rdi
    rax = v3850;

    // 0x14290e71e: mov rsi, r10
    rsi = v2829;

    // 0x14290e721: xor rsi, rdx
    rsi = v3897;

    // 0x14290e728: mov rcx, rsi
    rcx = v3908;

    // 0x14290e72f: mov rax, rsi
    rax = v3908;

    // 0x14290e743: mov r11, r10
    r11 = v2829;

    // 0x14290e746: xor r11, r9
    r11 = v3937;

    // 0x14290e74d: mov rcx, r11
    rcx = v3948;

    // 0x14290e754: mov rdi, r11
    rdi = v3948;

    // 0x14290e776: mov r9, r10
    r9 = v2829;

    // 0x14290e779: xor r9, rsi
    r9 = v3999;

    // 0x14290e780: mov rcx, r9
    rcx = v4010;

    // 0x14290e787: mov rdx, r9
    rdx = v4010;

    // 0x14290e79b: mov rbx, r10
    rbx = v2829;

    // 0x14290e79e: xor rbx, r11
    rbx = v4039;

    // 0x14290e7a5: mov rcx, rbx
    rcx = v4050;

    // 0x14290e7ac: mov r14, rbx
    r14 = v4050;

    // 0x14290e7c7: mov r13, r15
    r13 = v3785;

    // 0x14290e808: mov r11, rdi
    r11 = v4192;

    // 0x14290e844: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x14290e84b: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14290e85d: mov r9, rdi
    r9 = v4264;

    // 0x14290e860: xor r9, rsi
    r9 = t1;

    // 0x14290e863: imul r9, rsi
    r9 = t2;

    // 0x14290e867: mov rcx, r9
    rcx = v4277;

    // 0x14290e86a: shr rcx, 0x3c
    rcx = t3;

    // 0x14290e86e: mov rax, r9
    rax = v4277;

    // 0x14290e871: shr rax, 0x20
    rax = t4;

    // 0x14290e875: shr rax, cl
    rax = t5;

    // 0x14290e87b: mov rbx, r11
    rbx = v4306;

    // 0x14290e882: xor rax, r9
    rax = t6;

    // 0x14290e885: imul rax, rsi
    rax = t7;

    // 0x14290e893: mov rsi, rdi
    rsi = v4264;

    // 0x14290e896: xor rsi, rdx
    rsi = t8;

    // 0x14290e899: imul rsi, rdx
    rsi = t9;

    // 0x14290e89d: mov rcx, rsi
    rcx = v4348;

    // 0x14290e8a0: shr rcx, 0x3c
    rcx = t10;

    // 0x14290e8a4: mov r9, rsi
    r9 = v4348;

    // 0x14290e8a7: shr r9, 0x20
    r9 = t11;

    // 0x14290e8ab: shr r9, cl
    r9 = t12;

    // 0x14290e8ae: xor r9, rsi
    r9 = t13;

    // 0x14290e8b1: imul r9, rdx
    r9 = t14;

    // 0x14290e8b5: xor rax, r9
    rax = t15;

    // 0x14290e8b8: mov r11, r9
    r11 = v4384;

    // 0x14290e8c5: mov rsi, rdi
    rsi = v4264;

    // 0x14290e8cf: xor rsi, rdx
    rsi = t16;

    // 0x14290e8d2: imul rsi, rdx
    rsi = t17;

    // 0x14290e8d6: mov rcx, rsi
    rcx = v4419;

    // 0x14290e8d9: shr rcx, 0x3c
    rcx = t18;

    // 0x14290e8dd: mov r9, rsi
    r9 = v4419;

    // 0x14290e8e0: shr r9, 0x20
    r9 = t19;

    // 0x14290e8e4: shr r9, cl
    r9 = t20;

    // 0x14290e8f1: xor rcx, rax
    rcx = t21;

    // 0x14290e8f4: xor r9, rsi
    r9 = t22;

    // 0x14290e8f7: imul r9, rdx
    r9 = t23;

    // 0x14290e902: xor r9, r11
    r9 = t24;

    // 0x14290e90f: xor rdx, r9
    rdx = t25;

    // 0x14290e912: or rdx, rcx
    rdx = t26;

    // 0x14290e91f: mov rsi, rdi
    rsi = v4264;

    // 0x14290e922: xor rsi, rax
    rsi = t27;

    // 0x14290e925: imul rsi, rax
    rsi = t28;

    // 0x14290e929: mov rcx, rsi
    rcx = v4513;

    // 0x14290e92c: shr rcx, 0x3c
    rcx = t29;

    // 0x14290e930: mov r9, rsi
    r9 = v4513;

    // 0x14290e933: shr r9, 0x20
    r9 = t30;

    // 0x14290e937: shr r9, cl
    r9 = t31;

    // 0x14290e93a: xor r9, rsi
    r9 = t32;

    // 0x14290e93d: imul r9, rax
    r9 = t33;

    // 0x14290e941: xor r9, r11
    r9 = t34;

    // 0x14290e94e: xor rcx, r9
    rcx = t35;

    // 0x14290e95d: mov r15, qword ptr [rbp - 0x38]
    r15 = v3795;

    // 0x14290e96a: or rcx, rdx
    rcx = t36;

    // 0x14290e96d: sete r14b
    r14 = t37;

    // 0x14290e97b: mov r9, r10
    r9 = v2829;

    // 0x14290e97e: xor r9, rdx
    r9 = v4616;

    // 0x14290e985: mov rcx, r9
    rcx = v4627;

    // 0x14290e98c: mov rsi, r9
    rsi = v4627;

    // 0x14290e9a3: mov r11, r10
    r11 = v2829;

    // 0x14290e9a6: xor r11, r9
    r11 = v4663;

    // 0x14290e9ad: mov rcx, r11
    rcx = v4674;

    // 0x14290e9b4: mov rbx, r11
    rbx = v4674;

    // 0x14290e9d9: mov rsi, rcx
    rsi = v4727;

    // 0x14290ea0e: mov r11, rcx
    r11 = v4768;

    // 0x14290ea11: mov r8, qword ptr [rbp - 0x28]
    r8 = v3752;

    // 0x14290ea15: mov rcx, r8
    rcx = v4782;

    // 0x14290ea18: or rcx, rdi
    rcx = v4784;

    // 0x14290ea1b: imul rcx, rdx
    rcx = v4772;

    // 0x14290ea1f: mov rdx, rcx
    rdx = v4793;

    // 0x14290ea29: and r14d, r15d
    r14 = t38;

    // 0x14290ea3d: or r14, rax
    r14 = t39;

    // 0x14290ea51: imul rax, r14
    rax = t40;

    // 0x14290ea5f: add rcx, rax
    rcx = t41;

    // 0x14290ea62: mov rsi, rcx
    rsi = v4868;

    // 0x14290ea6f: imul rax, qword ptr [r12 + 8]
    rax = t42;

    // 0x14290ea86: imul rax, qword ptr [r12 + 0x30]
    rax = t43;

    // 0x14290eaa0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2803;

    // 0x14290eaa7: mov rdi, rcx
    rdi = v4921;

    // 0x14290eae9: imul rax, qword ptr [r12 + 0x170]
    rax = t44;

    // 0x14290eb01: add rax, r11
    rax = v4964;

    // 0x14290eb2c: mov rdi, rax
    rdi = v5066;

    // 0x14290eb36: mov r11, rcx
    r11 = v4921;

    // 0x14290eb39: mov rax, qword ptr [rbp - 0x50]
    rax = v3006;

    // 0x14290eb40: imul rax, r8
    rax = v5091;

    // 0x14290eb44: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3823;

    // 0x14290eb52: imul rsi, r15
    rsi = v5107;

    // 0x14290eba2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3501;

    // 0x14290ebac: mov rcx, rdx
    rcx = v5208;

    // 0x14290ebb5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3155;

    // 0x14290ebc1: mov r14, qword ptr [rbp - 0x10]
    r14 = v3082;

    // 0x14290ec02: sub r8, rcx
    r8 = v5313;

    // 0x14290ec09: add r8, rcx
    r8 = v5228;

    // 0x14290ec16: mov rbx, r10
    rbx = v2829;

    // 0x14290ec19: xor rbx, r11
    rbx = v5352;

    // 0x14290ec20: mov rcx, rbx
    rcx = v5363;

    // 0x14290ec27: mov r13, rbx
    r13 = v5363;

    // 0x14290ec3e: mov r14, r10
    r14 = v2829;

    // 0x14290ec41: mov rdx, r10
    rdx = v2829;

    // 0x14290ec44: xor r14, rbx
    r14 = v5399;

    // 0x14290ec4b: mov rcx, r14
    rcx = v5412;

    // 0x14290ec52: mov r10, r12
    r10 = v4262;

    // 0x14290ec55: mov r12, r14
    r12 = v5412;

    // 0x14290ec8f: mov r14, rdx
    r14 = v5403;

    // 0x14290ec99: xor r14, r11
    r14 = v5490;

    // 0x14290eca0: mov rcx, r14
    rcx = v5512;

    // 0x14290eca7: mov r12, r14
    r12 = v5512;

    // 0x14290ecf1: mov r14, rdx
    r14 = v5403;

    // 0x14290ecf4: xor r14, rbx
    r14 = v5611;

    // 0x14290ecfb: mov rcx, r14
    rcx = v5622;

    // 0x14290ed02: mov r12, r14
    r12 = v5622;

    // 0x14290ed0c: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x14290ed16: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x14290ed21: mov rdx, qword ptr [r10 + 0xc0]
    rdx = v2390;

    // 0x14290ed2c: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x14290ed44: mov r10, qword ptr [rbp - 0x30]
    r10 = v3878;

    // 0x14290ed50: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5170;

    // 0x14290ed89: mov r15, qword ptr [rbp - 0x60]
    r15 = v4306;

    // 0x14290ed98: sub r9, r8
    r9 = v5802;

    // 0x14290eda9: mov rax, rdi
    rax = v5829;

    // 0x14290edb0: sub rax, r8
    rax = v5837;

    // 0x14290edb3: lea rcx, [r8 + rbp]
    rcx = v2782;

    // 0x14290edbb: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3730;

    // 0x14290edc3: add rcx, r9
    rcx = v5860;

    // 0x14290edc6: sub rax, r9
    rax = v5850;

    // 0x14290edd3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2807;

    // 0x14290ede4: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5150;

    // 0x14290edeb: mov r8, r10
    r8 = v5920;

    // 0x14290ee0b: mov r14, qword ptr [rbp - 0x28]
    r14 = v3752;

    // 0x14290ee0f: imul r9, r14
    r9 = v5934;

    // 0x14290ee16: mov r11, qword ptr [rbp - 0x38]
    r11 = v3795;

    // 0x14290ee1a: imul rax, r11
    rax = v5882;

    // 0x14290ee22: mov r9, qword ptr [rbp - 0x90]
    r9 = v5121;

    // 0x14290ee29: mov rax, r9
    rax = v5983;

    // 0x14290ee2f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5208;

    // 0x14290ee44: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4927;

    // 0x14290ee5f: sub rdx, rcx
    rdx = v6022;

    // 0x14290ee67: add rdx, rcx
    rdx = v5997;

    // 0x14290ee6e: sub rax, rdx
    rax = v6061;

    // 0x14290ee71: sub rdi, rdx
    rdi = v5829;

    // 0x14290ee74: add rdx, rbp
    rdx = v2782;

    // 0x14290ee7f: add rdx, rax
    rdx = v6089;

    // 0x14290ee82: sub rdi, rax
    rdi = v6073;

    // 0x14290ee85: mov rax, r10
    rax = v5920;

    // 0x14290ee9c: imul rdi, r11
    rdi = v6109;

    // 0x14290eea0: mov r8, r14
    r8 = v5952;

    // 0x14290eea3: imul rsi, r14
    rsi = v6129;

    // 0x14290eebf: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3006;

    // 0x14290eec7: imul r14, r8
    r14 = v6178;

    // 0x14290eecb: mov rbx, r8
    rbx = v6141;

    // 0x14290eece: mov r10, qword ptr [rbp - 0x88]
    r10 = v3823;

    // 0x14290eee2: mov r8, r11
    r8 = v5966;

    // 0x14290eee5: imul rax, r11
    rax = v6196;

    // 0x14290eef6: mov rax, qword ptr [rax + r14]
    rax = v6147;

    // 0x14290eefe: mov rcx, r11
    rcx = v6230;

    // 0x14290ef04: imul rcx, rbx
    rcx = v6234;

    // 0x14290ef0f: mov rdx, rsi
    rdx = v6246;

    // 0x14290ef1b: imul rdx, r8
    rdx = v6266;

    // 0x14290ef30: mov rcx, rdi
    rcx = v6176;

    // 0x14290ef39: imul rcx, rbx
    rcx = v6292;

    // 0x14290ef4a: imul rax, r8
    rax = v6312;

    // 0x14290ef51: mov rax, qword ptr [r13 + r12]
    rax = v6147;

    // 0x14290ef5d: mov r10, r11
    r10 = v6230;

    // 0x14290ef63: imul r10, rbx
    r10 = v6363;

    // 0x14290ef67: mov r11, rsi
    r11 = v6246;

    // 0x14290ef73: imul r11, r8
    r11 = v6385;

    // 0x14290f051: mov r8, rcx
    r8 = v6720;

    // 0x14290f093: mov rdi, r15
    rdi = v6847;

    // 0x14290f099: mov r13, qword ptr [rbp - 0x28]
    r13 = v3752;

    // 0x14290f09d: imul rdi, r13
    rdi = v6851;

    // 0x14290f0a8: mov r8, r14
    r8 = v6865;

    // 0x14290f0b4: mov r11, qword ptr [rbp - 0x38]
    r11 = v3795;

    // 0x14290f0b8: imul r8, r11
    r8 = v6885;

    // 0x14290f0d9: mov r9, r8
    r9 = v6903;

    // 0x14290f10f: mov rsi, r15
    rsi = v6847;

    // 0x14290f115: imul rsi, r13
    rsi = v7026;

    // 0x14290f11d: mov rcx, r14
    rcx = v6865;

    // 0x14290f126: imul rcx, r11
    rcx = v7059;

    // 0x14290f1e1: mov r10, qword ptr [rbp - 0x18]
    r10 = v5208;

    // 0x14290f1e5: mov rax, r10
    rax = v7378;

    // 0x14290f1e8: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5313;

    // 0x14290f1fd: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2807;

    // 0x14290f204: mov r14, qword ptr [rbp - 0x80]
    r14 = v4927;

    // 0x14290f20b: sub rcx, rax
    rcx = v7401;

    // 0x14290f21b: mov r11, qword ptr [rbp - 0x10]
    r11 = v5252;

    // 0x14290f223: add rdx, rax
    rdx = v7384;

    // 0x14290f226: mov rcx, r8
    rcx = v7382;

    // 0x14290f229: mov r15, qword ptr [rbp - 0x60]
    r15 = v5795;

    // 0x14290f231: sub rcx, rdx
    rcx = v7445;

    // 0x14290f234: mov rax, qword ptr [rbp - 0x30]
    rax = v5829;

    // 0x14290f238: sub rax, rdx
    rax = v7457;

    // 0x14290f23b: add rdx, rbp
    rdx = v2782;

    // 0x14290f242: mov r13, qword ptr [rbp - 0x78]
    r13 = v3730;

    // 0x14290f24a: add rdx, rcx
    rdx = v7475;

    // 0x14290f254: sub rax, rcx
    rax = v7459;

    // 0x14290f257: mov r12, rax
    r12 = v7508;

    // 0x14290f267: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5894;

    // 0x14290f2b0: add rdx, r9
    rdx = v7587;

    // 0x14290f2b7: sub rdx, rcx
    rdx = v7595;

    // 0x14290f2cb: add rax, rcx
    rax = v7625;

    // 0x14290f2df: add rcx, r8
    rcx = v7643;

    // 0x14290f2e9: mov rax, r10
    rax = v7378;

    // 0x14290f2ec: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6022;

    // 0x14290f307: sub rcx, rax
    rcx = v7691;

    // 0x14290f31b: add rdx, rax
    rdx = v7678;

    // 0x14290f32f: mov rcx, r14
    rcx = v7399;

    // 0x14290f332: sub rcx, rdx
    rcx = v7742;

    // 0x14290f338: mov rax, r10
    rax = v7729;

    // 0x14290f33b: sub rax, rdx
    rax = v7760;

    // 0x14290f33e: add rdx, rbp
    rdx = v2782;

    // 0x14290f349: mov r10, r13
    r10 = v7483;

    // 0x14290f34c: add rdx, rax
    rdx = v7778;

    // 0x14290f353: sub rcx, rax
    rcx = v7752;

    // 0x14290f356: mov r9, rcx
    r9 = v7811;

    // 0x14290f359: mov r8, qword ptr [rbp - 0x108]
    r8 = v3543;

    // 0x14290f360: mov rcx, r8
    rcx = v7821;

    // 0x14290f371: mov rax, rcx
    rax = v7825;

    // 0x14290f377: mov rbx, rax
    rbx = v7836;

    // 0x14290f387: mov r9, rax
    r9 = v7845;

    // 0x14290f392: mov r15, qword ptr [rbp - 0x38]
    r15 = v3795;

    // 0x14290f396: imul r12, r15
    r12 = v7516;

    // 0x14290f3b8: imul r9, r15
    r9 = v7853;

    // 0x14290f3c3: add rax, rbx
    rax = v7841;

    // 0x14290f3f7: mov rcx, rax
    rcx = v7915;

    // 0x14290f404: mov r11, rax
    r11 = v7915;

    // 0x14290f438: mov r14, rax
    r14 = v7915;

    // 0x14290f471: mov rax, qword ptr [rbp - 0x50]
    rax = v7034;

    // 0x14290f47d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7067;

    // 0x14290f4a1: mov rax, qword ptr [rbp - 0x68]
    rax = v5047;

    // 0x14290f4af: imul rax, r15
    rax = v8279;

    // 0x14290f4c8: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5403;

    // 0x14290f4cf: mov rdx, rdi
    rdx = v8312;

    // 0x14290f4d2: xor rdx, rax
    rdx = v8310;

    // 0x14290f4d9: mov rcx, rdx
    rcx = v8323;

    // 0x14290f4e0: mov rsi, rdx
    rsi = v8323;

    // 0x14290f4ed: mov r8, rsi
    r8 = v8352;

    // 0x14290f4fa: mov rsi, rdi
    rsi = v8312;

    // 0x14290f4fd: mov r9, rdi
    r9 = v8312;

    // 0x14290f500: xor rsi, rdx
    rsi = v8361;

    // 0x14290f507: mov rcx, rsi
    rcx = v8374;

    // 0x14290f50e: mov rdi, rsi
    rdi = v8374;

    // 0x14290f54b: mov rcx, rdi
    rcx = v8436;

    // 0x14290f54e: sub rcx, rax
    rcx = v8468;

    // 0x14290f568: mov r14, r9
    r14 = v8365;

    // 0x14290f56b: mov rdi, r9
    rdi = v8365;

    // 0x14290f56e: xor rdi, rdx
    rdi = v8488;

    // 0x14290f575: mov rcx, rdi
    rcx = v8501;

    // 0x14290f57c: mov rsi, rdi
    rsi = v8501;

    // 0x14290f58b: add r13, rax
    r13 = v8464;

    // 0x14290f5a0: mov r9, r13
    r9 = v8534;

    // 0x14290f5aa: mov rdx, rsi
    rdx = v8553;

    // 0x14290f5ad: sub rdx, r13
    rdx = v8585;

    // 0x14290f5b0: sub rdx, r9
    rdx = v8587;

    // 0x14290f5bd: xor r14, r11
    r14 = v8603;

    // 0x14290f5c4: mov rcx, r14
    rcx = v8612;

    // 0x14290f5cb: mov rax, r14
    rax = v8612;

    // 0x14290f5ff: mov rcx, rax
    rcx = v8662;

    // 0x14290f602: sub rcx, r13
    rcx = v8684;

    // 0x14290f605: sub rcx, r9
    rcx = v8686;

    // 0x14290f608: sub rcx, rdi
    rcx = v8694;

    // 0x14290f622: mov r8, qword ptr [rbp - 0x88]
    r8 = v6348;

    // 0x14290f629: mov r12, r8
    r12 = v8722;

    // 0x14290f633: mov rcx, r12
    rcx = v8733;

    // 0x14290f63a: mov rdx, r12
    rdx = v8733;

    // 0x14290f651: mov rax, r8
    rax = v8722;

    // 0x14290f65b: mov rcx, rax
    rcx = v8780;

    // 0x14290f662: mov r12, rax
    r12 = v8780;

    // 0x14290f684: mov rsi, r8
    rsi = v8722;

    // 0x14290f68e: mov rcx, rsi
    rcx = v8842;

    // 0x14290f695: mov r14, rsi
    r14 = v8842;

    // 0x14290f6c3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5775;

    // 0x14290f6e6: mov rsi, r8
    rsi = v8722;

    // 0x14290f6f0: mov rcx, rsi
    rcx = v8958;

    // 0x14290f6f7: mov r14, rsi
    r14 = v8958;

    // 0x14290f701: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7489;

    // 0x14290f708: mov r10, qword ptr [rbp - 0xa8]
    r10 = v7655;

    // 0x14290f70f: mov r15, qword ptr [rbp - 0x30]
    r15 = v7869;

    // 0x14290f717: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7792;

    // 0x14290f71b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7900;

    // 0x14290f722: mov r15, qword ptr [rbp - 0x68]
    r15 = v8291;

    // 0x14290f752: mov rsi, r8
    rsi = v8722;

    // 0x14290f75c: mov rcx, rsi
    rcx = v9069;

    // 0x14290f763: mov r8, rsi
    r8 = v9069;

    // 0x14290f77e: mov rax, r8
    rax = v9116;

    // 0x14290f781: sub rax, r13
    rax = v9134;

    // 0x14290f784: sub rax, r9
    rax = v9136;

    // 0x14290f787: sub rax, rdi
    rax = v9144;

    // 0x14290f78a: sub rax, r11
    rax = v9152;

    // 0x14290f7a6: add rax, r11
    rax = v8927;

    // 0x14290f7a9: add rax, rdx
    rax = v9178;

    // 0x14290f7b6: mov r10, qword ptr [rbp - 0x160]
    r10 = v4264;

    // 0x14290f7bd: xor r10, rsi
    r10 = t45;

    // 0x14290f7c0: imul r10, rsi
    r10 = t46;

    // 0x14290f7c4: mov rcx, r10
    rcx = v9213;

    // 0x14290f7c7: shr rcx, 0x3c
    rcx = t47;

    // 0x14290f7cb: mov r12, r10
    r12 = v9213;

    // 0x14290f7ce: shr r12, 0x20
    r12 = t48;

    // 0x14290f7d2: shr r12, cl
    r12 = t49;

    // 0x14290f7df: sub rcx, rax
    rcx = v9242;

    // 0x14290f7e2: xor r12, r10
    r12 = t50;

    // 0x14290f7e5: imul r12, rsi
    r12 = t51;

    // 0x14290f7e9: xor r12, qword ptr [rbp - 0x168]
    r12 = t52;

    // 0x14290f7f0: sub r12, r13
    r12 = v9263;

    // 0x14290f7f3: sub r12, r9
    r12 = v9270;

    // 0x14290f7f6: sub r12, rdi
    r12 = v9278;

    // 0x14290f7f9: imul rcx, qword ptr [rbp - 0x120]
    rcx = v9244;

    // 0x14290f801: sub r12, r11
    r12 = v9286;

    // 0x14290f804: sub r12, rdx
    r12 = v9298;

    // 0x14290f807: sub r12, rcx
    r12 = t53;

    // 0x14290f814: add rax, r12
    rax = t54;

    // 0x14290f817: add r13, qword ptr [rbp - 0x98]
    r13 = v5651;

    // 0x14290f81e: add r13, r14
    r13 = v9332;

    // 0x14290f821: add r13, r11
    r13 = v9340;

    // 0x14290f824: add r13, rdx
    r13 = v9348;

    // 0x14290f837: imul rax, qword ptr [rbp - 0x128]
    rax = t55;

    // 0x14290f83f: add rcx, rax
    rcx = t56;

    // 0x14290f842: mov r8, rcx
    r8 = v9386;

    // 0x14290f849: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4880;

    // 0x14290f850: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5150;

    // 0x14290f857: sub rcx, r9
    rcx = t57;

    // 0x14290f864: add rax, rcx
    rax = t58;

    // 0x14290f899: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3528;

    // 0x14290f8b7: imul rcx, rax
    rcx = v9421;

    // 0x14290f8c5: mov r11, qword ptr [rbp - 0x70]
    r11 = v2807;

    // 0x14290f8cc: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2803;

    // 0x14290f8d9: sub rax, rcx
    rax = t59;

    // 0x14290f8e6: add rdx, rax
    rdx = t60;

    // 0x14290f8e9: add rcx, qword ptr [rbp - 0x100]
    rcx = t61;

    // 0x14290f8f0: mov r10, qword ptr [rbp - 0x118]
    r10 = v4842;

    // 0x14290f8f7: imul rdx, r10
    rdx = t62;

    // 0x14290f8fb: add rcx, rdx
    rcx = t63;

    // 0x14290f8fe: mov rax, qword ptr [rbp - 0x110]
    rax = v2673;

    // 0x14290f90c: mov r8, rax
    r8 = v9613;

    // 0x14290f919: add rax, qword ptr [rbp - 0x170]
    rax = t64;

    // 0x14290f920: mov rcx, rsi
    rcx = v9495;

    // 0x14290f923: or rcx, qword ptr [rbp - 0x10]
    rcx = v9649;

    // 0x14290f92e: imul rcx, rax
    rcx = v9641;

    // 0x14290f93c: sub rdx, rcx
    rdx = t65;

    // 0x14290f93f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4571;

    // 0x14290f94a: add rdx, rcx
    rdx = v9669;

    // 0x14290f967: mov rsi, rdi
    rsi = v9555;

    // 0x14290f997: sub rsi, rdx
    rsi = t66;

    // 0x14290f99a: add rsi, r13
    rsi = t67;

    // 0x14290f9a7: sub rdi, rdx
    rdi = t68;

    // 0x14290f9af: sub rax, rdx
    rax = t69;

    // 0x14290f9b2: sub rax, rdi
    rax = v9773;

    // 0x14290f9b9: sub rsi, rdi
    rsi = v9751;

    // 0x14290f9bc: sub rsi, rax
    rsi = v9793;

    // 0x14290f9c9: add r13, rsi
    r13 = t70;

    // 0x14290f9cc: add rdi, rdx
    rdi = v9689;

    // 0x14290f9cf: add rdi, rax
    rdi = v9819;

    // 0x14290f9dc: add rax, rdi
    rax = t71;

    // 0x14290f9df: imul r13, r10
    r13 = t72;

    // 0x14290f9e3: add rax, r13
    rax = t73;

    // 0x14290f9ea: mov rdi, r8
    rdi = v9637;

    // 0x14290f9f7: mov rax, qword ptr [rbp - 0x58]
    rax = v5677;

    // 0x14290f9ff: mov rsi, qword ptr [rbp - 0x198]
    rsi = v5000;

    // 0x14290fa06: add rsi, r8
    rsi = t74;

    // 0x14290fa13: add r15, rsi
    r15 = t75;

    // 0x14290fa16: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9651;

    // 0x14290fa1d: imul rdx, r15
    rdx = v9890;

    // 0x14290fa2f: sub rsi, rdx
    rsi = t76;

    // 0x14290fa3c: add r13, rsi
    r13 = t77;

    // 0x14290fa43: add r13, rdx
    r13 = v9900;

    // 0x14290fa46: sub r8, r13
    r8 = t78;

    // 0x14290fa49: add r8, rcx
    r8 = t79;

    // 0x14290fa4c: mov rax, qword ptr [rbp - 0x180]
    rax = v5664;

    // 0x14290fa53: sub rcx, rax
    rcx = t80;

    // 0x14290fa60: add rsi, rcx
    rsi = t81;

    // 0x14290fa63: imul rsi, r10
    rsi = t82;

    // 0x14290fa67: add rsi, rax
    rsi = t83;

    // 0x14290fa7c: mov rax, qword ptr [rbp - 0x188]
    rax = v5690;

    // 0x14290fa83: sub rcx, rax
    rcx = t84;

    // 0x14290fa90: add rsi, rcx
    rsi = t85;

    // 0x14290fa93: imul rsi, r10
    rsi = t86;

    // 0x14290fa97: add rsi, rax
    rsi = t87;

    // 0x14290faa1: mov rdx, rdi
    rdx = v9868;

    // 0x14290faa4: mov rax, qword ptr [rbp - 0x108]
    rax = v3543;

    // 0x14290faab: sub r11, rax
    r11 = v9727;

    // 0x14290fac0: add rax, rcx
    rax = v10073;

    // 0x14290facd: sub rsi, rax
    rsi = v10085;

    // 0x14290fad5: add rcx, rsi
    rcx = v10095;

    // 0x14290fadb: mov rdi, rcx
    rdi = v10107;

    // 0x14290fae3: sub r14, rax
    r14 = v9733;

    // 0x14290fae6: sub r14, rsi
    r14 = v10121;

    // 0x14290fae9: sub r14, rdi
    r14 = v10129;

    // 0x14290faf9: sub r12, rax
    r12 = v9739;

    // 0x14290fb00: sub r12, rsi
    r12 = v10155;

    // 0x14290fb07: sub r12, rdi
    r12 = v10165;

    // 0x14290fb0a: sub r12, r11
    r12 = v10177;

    // 0x14290fb1e: sub rcx, r12
    rcx = v10107;

    // 0x14290fb21: add r12, r14
    r12 = v10163;

    // 0x14290fb24: add rdi, r14
    rdi = v10163;

    // 0x14290fb27: sub rbx, rdi
    rbx = v8262;

    // 0x14290fb2a: sub rbx, r11
    rbx = v10229;

    // 0x14290fb2d: mov r9, qword ptr [rbp - 0x40]
    r9 = v8909;

    // 0x14290fb35: add r12, rsi
    r12 = v10247;

    // 0x14290fb38: sub rcx, rsi
    rcx = v10205;

    // 0x14290fb3b: sub rbx, rsi
    rbx = v10237;

    // 0x14290fb43: add r12, rcx
    r12 = v10275;

    // 0x14290fb46: sub rbx, rcx
    rbx = v10267;

    // 0x14290fb49: imul rbx, r10
    rbx = t88;

    // 0x14290fb4d: add rbx, r12
    rbx = v10295;

    // 0x14290fb57: mov r10, rdx
    r10 = v10051;

    // 0x14290fb64: mov rax, qword ptr [rbp - 0xf0]
    rax = v5403;

    // 0x14290fb6b: mov rdi, rax
    rdi = v10322;

    // 0x14290fb6e: xor rdi, rsi
    rdi = v10320;

    // 0x14290fb75: mov rcx, rdi
    rcx = v10333;

    // 0x14290fb7c: mov rbx, rdi
    rbx = v10333;

    // 0x14290fba9: mov rdi, rax
    rdi = v10322;

    // 0x14290fbac: xor rdi, rsi
    rdi = v10379;

    // 0x14290fbb3: mov rcx, rdi
    rcx = v10390;

    // 0x14290fbb6: mov r14, rdi
    r14 = v10390;

    // 0x14290fc01: mov rax, qword ptr [rbp - 0x1b0]
    rax = v5017;

    // 0x14290fc08: sub rax, rbx
    rax = v10474;

    // 0x14290fc22: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5677;

    // 0x14290fc2a: sub rdi, r13
    rdi = t89;

    // 0x14290fc37: add rcx, rdi
    rcx = t90;

    // 0x14290fc3e: mov r14, r9
    r14 = v10245;

    // 0x14290fc41: sub r15, r13
    r15 = t91;

    // 0x14290fc44: sub r15, rcx
    r15 = v10526;

    // 0x14290fc47: mov r12, qword ptr [rbp - 0x38]
    r12 = v9098;

    // 0x14290fc4f: sub r8, rcx
    r8 = v9948;

    // 0x14290fc52: sub r8, r15
    r8 = v10548;

    // 0x14290fc5f: add rdi, r8
    rdi = t92;

    // 0x14290fc62: mov rax, qword ptr [rbp - 0x118]
    rax = v4842;

    // 0x14290fc69: imul rdi, rax
    rdi = t93;

    // 0x14290fc6d: or rax, r12
    rax = v10574;

    // 0x14290fc70: imul rsi, rax
    rsi = t94;

    // 0x14290fc7b: add r11, rbx
    r11 = v10591;

    // 0x14290fc8b: add rax, rsi
    rax = t95;

    // 0x14290fc8e: mov r9, r10
    r9 = v10318;

    // 0x14290fc98: mov rax, qword ptr [rbp - 0x1c0]
    rax = v4983;

    // 0x14290fcb4: add r13, rax
    r13 = t96;

    // 0x14290fcb7: add r13, rcx
    r13 = v10657;

    // 0x14290fcba: add r13, r15
    r13 = v10665;

    // 0x14290fcc7: add rax, r13
    rax = t97;

    // 0x14290fcca: add rax, rdi
    rax = t98;

    // 0x14290fce2: mov r10, qword ptr [rbp - 0x18]
    r10 = v5208;

    // 0x14290fcea: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8436;

    // 0x14290fcee: sub rdx, rcx
    rdx = v10726;

    // 0x14290fcfe: mov r11, qword ptr [rbp - 0x10]
    r11 = v5252;

    // 0x14290fd06: add rax, rcx
    rax = v10722;

    // 0x14290fd09: mov rcx, rax
    rcx = v10752;

    // 0x14290fd0f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3730;

    // 0x14290fd17: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8553;

    // 0x14290fd1b: sub rdx, rax
    rdx = v10776;

    // 0x14290fd1e: sub rdx, rcx
    rdx = v10778;

    // 0x14290fd21: mov rsi, rdx
    rsi = v10786;

    // 0x14290fd31: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4571;

    // 0x14290fd3c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8662;

    // 0x14290fd43: sub rsi, rax
    rsi = v10812;

    // 0x14290fd46: sub rsi, rcx
    rsi = v10814;

    // 0x14290fd49: sub rsi, rdx
    rsi = v10822;

    // 0x14290fd4c: mov rdi, rsi
    rdi = v10830;

    // 0x14290fd60: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9116;

    // 0x14290fd64: sub rdi, rax
    rdi = v10854;

    // 0x14290fd67: sub rdi, rcx
    rdi = v10856;

    // 0x14290fd6a: sub rdi, rdx
    rdi = v10864;

    // 0x14290fd6d: sub rdi, rsi
    rdi = v10872;

    // 0x14290fd70: mov r15, rdi
    r15 = v10880;

    // 0x14290fd80: add rax, qword ptr [rbp - 0x98]
    rax = v5651;

    // 0x14290fd87: add rax, rcx
    rax = v10900;

    // 0x14290fd8a: add rax, rdx
    rax = v10908;

    // 0x14290fd8d: add rax, rsi
    rax = v10916;

    // 0x14290fda1: add rcx, rdi
    rcx = v10934;

    // 0x14290fdd1: add rcx, rdx
    rcx = v10977;

    // 0x14290fdd8: sub rdx, rcx
    rdx = v10973;

    // 0x14290fddb: mov rsi, rdx
    rsi = v10991;

    // 0x14290fde2: sub rdx, rsi
    rdx = v10991;

    // 0x14290fdef: add rdi, rdx
    rdi = v11013;

    // 0x14290fdf6: sub rdx, rdi
    rdx = v11005;

    // 0x14290fe03: add r8, rdx
    r8 = v11035;

    // 0x14290fe0a: sub rdx, r8
    rdx = v11027;

    // 0x14290fe0d: mov r10, rdx
    r10 = v11049;

    // 0x14290fe14: sub rdx, r10
    rdx = v11049;

    // 0x14290fe21: add r11, rdx
    r11 = v11071;

    // 0x14290fe24: imul r11, qword ptr [rbp - 0x120]
    r11 = v11073;

    // 0x14290fe3c: imul rbx, qword ptr [rbp - 0x128]
    rbx = t99;

    // 0x14290fe44: add rax, qword ptr [rbp - 0x58]
    rax = v5677;

    // 0x14290fe48: add rax, rcx
    rax = v11107;

    // 0x14290fe4b: add rax, rsi
    rax = v11115;

    // 0x14290fe4e: add rax, rdi
    rax = v11123;

    // 0x14290fe51: add rax, r8
    rax = v11131;

    // 0x14290fe54: add rax, r10
    rax = v11139;

    // 0x14290fe5a: add rax, rbx
    rax = t100;

    // 0x14290fe5d: add rax, qword ptr [rbp - 0x68]
    rax = t101;

    // 0x14290fe6b: add rcx, rax
    rcx = t102;

    // 0x14290fe6e: mov r12, r9
    r12 = v10625;

    // 0x14290fe78: pop rbp
    rbp = v2057;

    // 0x140478fb9: mov rsp, r12
    rsp = v11189;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9605;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9849;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9980;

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
    r9 = v10032;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10299;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10617;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10638;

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
    rdx = v10691;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140478fc9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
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
    *(uint8_t*)0x7fff001fee77 = t110;
    *(uint8_t*)0x7fff001fee76 = t111;
    *(uint8_t*)0x7fff001fee75 = t112;
    *(uint8_t*)0x7fff001fee74 = t113;
    *(uint8_t*)0x7fff001fee73 = t114;
    *(uint8_t*)0x7fff001fee72 = t115;
    *(uint8_t*)0x7fff001fee71 = t116;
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
    *(uint8_t*)0x7fff001fee97 = t117;
    *(uint8_t*)0x7fff001fee96 = t118;
    *(uint8_t*)0x7fff001fee95 = t119;
    *(uint8_t*)0x7fff001fee94 = t120;
    *(uint8_t*)0x7fff001fee93 = t121;
    *(uint8_t*)0x7fff001fee92 = t122;
    *(uint8_t*)0x7fff001fee91 = t123;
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
    *(uint8_t*)0x7fff001feecf = t124;
    *(uint8_t*)0x7fff001feece = t125;
    *(uint8_t*)0x7fff001feecd = t126;
    *(uint8_t*)0x7fff001feecc = t127;
    *(uint8_t*)0x7fff001feecb = t128;
    *(uint8_t*)0x7fff001feeca = t129;
    *(uint8_t*)0x7fff001feec9 = t130;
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
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001fef2f = t138;
    *(uint8_t*)0x7fff001fef2e = t139;
    *(uint8_t*)0x7fff001fef2d = t140;
    *(uint8_t*)0x7fff001fef2c = t141;
    *(uint8_t*)0x7fff001fef2b = t142;
    *(uint8_t*)0x7fff001fef2a = t143;
    *(uint8_t*)0x7fff001fef29 = t144;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t145;
    *(uint8_t*)0x7fff001fef3e = t146;
    *(uint8_t*)0x7fff001fef3d = t147;
    *(uint8_t*)0x7fff001fef3c = t148;
    *(uint8_t*)0x7fff001fef3b = t149;
    *(uint8_t*)0x7fff001fef3a = t150;
    *(uint8_t*)0x7fff001fef39 = t151;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t152;
    *(uint8_t*)0x7fff001fef46 = t153;
    *(uint8_t*)0x7fff001fef45 = t154;
    *(uint8_t*)0x7fff001fef44 = t155;
    *(uint8_t*)0x7fff001fef43 = t156;
    *(uint8_t*)0x7fff001fef42 = t157;
    *(uint8_t*)0x7fff001fef41 = t158;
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
    *(uint8_t*)0x7fff001fef67 = t159;
    *(uint8_t*)0x7fff001fef66 = t160;
    *(uint8_t*)0x7fff001fef65 = t161;
    *(uint8_t*)0x7fff001fef64 = t162;
    *(uint8_t*)0x7fff001fef63 = t163;
    *(uint8_t*)0x7fff001fef62 = t164;
    *(uint8_t*)0x7fff001fef61 = t165;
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
    *(uint8_t*)0x7fff001fef97 = t166;
    *(uint8_t*)0x7fff001fef96 = t167;
    *(uint8_t*)0x7fff001fef95 = t168;
    *(uint8_t*)0x7fff001fef94 = t169;
    *(uint8_t*)0x7fff001fef93 = t170;
    *(uint8_t*)0x7fff001fef92 = t171;
    *(uint8_t*)0x7fff001fef91 = t172;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t173;
    *(uint8_t*)0x7fff001fef9e = t174;
    *(uint8_t*)0x7fff001fef9d = t175;
    *(uint8_t*)0x7fff001fef9c = t176;
    *(uint8_t*)0x7fff001fef9b = t177;
    *(uint8_t*)0x7fff001fef9a = t178;
    *(uint8_t*)0x7fff001fef99 = t179;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t180;
    *(uint8_t*)0x7fff001fefb6 = t181;
    *(uint8_t*)0x7fff001fefb5 = t182;
    *(uint8_t*)0x7fff001fefb4 = t183;
    *(uint8_t*)0x7fff001fefb3 = t184;
    *(uint8_t*)0x7fff001fefb2 = t185;
    *(uint8_t*)0x7fff001fefb1 = t186;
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

    // 0x1403ba9fc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016f0e6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016f0f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14290e3c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t159;
    *(uint8_t*)0x7fff001fee36 = t160;
    *(uint8_t*)0x7fff001fee35 = t161;
    *(uint8_t*)0x7fff001fee34 = t162;
    *(uint8_t*)0x7fff001fee33 = t163;
    *(uint8_t*)0x7fff001fee32 = t164;
    *(uint8_t*)0x7fff001fee31 = t165;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14290e3cf: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14290e3ee: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xce;
    *(uint8_t*)0x7fff001fedc6 = 0x3a;
    *(uint8_t*)0x7fff001fedc5 = 0x3a;
    *(uint8_t*)0x7fff001fedc4 = 0x3d;
    *(uint8_t*)0x7fff001fedc3 = 0x6d;
    *(uint8_t*)0x7fff001fedc2 = 0x37;
    *(uint8_t*)0x7fff001fedc1 = 0x2f;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x14290e474: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2946;

    // 0x14290e4a0: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3006;

    // 0x14290e4be: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x1a;
    *(uint8_t*)0x7fff001feca6 = 0x7f;
    *(uint8_t*)0x7fff001feca5 = 0x2;
    *(uint8_t*)0x7fff001feca4 = 0x65;
    *(uint8_t*)0x7fff001feca3 = 0x87;
    *(uint8_t*)0x7fff001feca2 = 0xf4;
    *(uint8_t*)0x7fff001feca1 = 0x2f;
    *(uint64_t*)0x7fff001feca0 = v2884;

    // 0x14290e4d7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3082;

    // 0x14290e517: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3155;

    // 0x14290e529: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3194;

    // 0x14290e5c7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x8a;
    *(uint8_t*)0x7fff001fecbe = 0x48;
    *(uint8_t*)0x7fff001fecbd = 0xce;
    *(uint8_t*)0x7fff001fecbc = 0x9d;
    *(uint8_t*)0x7fff001fecbb = 0xf2;
    *(uint8_t*)0x7fff001fecba = 0x7d;
    *(uint8_t*)0x7fff001fecb9 = 0x32;
    *(uint64_t*)0x7fff001fecb8 = v3307;

    // 0x14290e609: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3449;

    // 0x14290e62c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3501;

    // 0x14290e63b: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3528;

    // 0x14290e665: cmp si, bx
    *(bytes<0>*)<sym> = 0x800b;

    // 0x14290e66e: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3543;

    // 0x14290e683: cmp si, bx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x14290e6a2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14290e6b4: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3730;

    // 0x14290e6bb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3752;

    // 0x14290e6d7: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x868d038813eac0ea;

    // 0x14290e6e1: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3795;

    // 0x14290e6ec: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2803;

    // 0x14290e6f6: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3823;

    // 0x14290e710: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3878;

    // 0x14290e7d9: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xc3;
    *(uint8_t*)0x7fff001fece6 = 0x7a;
    *(uint8_t*)0x7fff001fece5 = 0x7a;
    *(uint8_t*)0x7fff001fece4 = 0x5a;
    *(uint8_t*)0x7fff001fece3 = 0x53;
    *(uint8_t*)0x7fff001fece2 = 0x44;
    *(uint8_t*)0x7fff001fece1 = 0xf8;
    *(uint64_t*)0x7fff001fece0 = v3995;

    // 0x14290e7f7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe44c797261812fb4;

    // 0x14290e7fe: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x14290e81e: mov dword ptr [rbp - 0xe0], esi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x1;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x14290e836: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x14290e87e: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4306;

    // 0x14290e8c8: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t187;
    *(uint8_t*)0x7fff001fecd6 = t188;
    *(uint8_t*)0x7fff001fecd5 = t189;
    *(uint8_t*)0x7fff001fecd4 = t190;
    *(uint8_t*)0x7fff001fecd3 = t191;
    *(uint8_t*)0x7fff001fecd2 = t192;
    *(uint8_t*)0x7fff001fecd1 = t193;
    *(uint64_t*)0x7fff001fecd0 = v4264;

    // 0x14290e8fb: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t194;
    *(uint8_t*)0x7fff001fecce = t195;
    *(uint8_t*)0x7fff001feccd = t196;
    *(uint8_t*)0x7fff001feccc = t197;
    *(uint8_t*)0x7fff001feccb = t198;
    *(uint8_t*)0x7fff001fecca = t199;
    *(uint8_t*)0x7fff001fecc9 = t200;
    *(uint64_t*)0x7fff001fecc8 = v4395;

    // 0x14290e956: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4571;

    // 0x14290e9dc: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0xd2;
    *(uint8_t*)0x7fff001fec6e = 0xdd;
    *(uint8_t*)0x7fff001fec6d = 0xf1;
    *(uint8_t*)0x7fff001fec6c = 0x66;
    *(uint8_t*)0x7fff001fec6b = 0x7d;
    *(uint8_t*)0x7fff001fec6a = 0x39;
    *(uint8_t*)0x7fff001fec69 = 0xcc;
    *(uint64_t*)0x7fff001fec68 = v4727;

    // 0x14290ea22: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0xb;
    *(uint8_t*)0x7fff001fec7e = 0xf4;
    *(uint8_t*)0x7fff001fec7d = 0xb0;
    *(uint8_t*)0x7fff001fec7c = 0x98;
    *(uint8_t*)0x7fff001fec7b = 0xef;
    *(uint8_t*)0x7fff001fec7a = 0xb4;
    *(uint8_t*)0x7fff001fec79 = 0x98;
    *(uint64_t*)0x7fff001fec78 = v4793;

    // 0x14290ea29: and r14d, r15d
    *(bytes<0>*)<sym> = t201;

    // 0x14290ea2c: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t202;
    *(uint8_t*)0x7fff001fed0e = t203;
    *(uint8_t*)0x7fff001fed0d = t204;
    *(uint8_t*)0x7fff001fed0c = t205;
    *(uint8_t*)0x7fff001fed0b = t206;
    *(uint8_t*)0x7fff001fed0a = t207;
    *(uint8_t*)0x7fff001fed09 = t208;
    *(uint64_t*)0x7fff001fed08 = v4811;

    // 0x14290ea36: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4829;

    // 0x14290ea40: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t209;
    *(uint8_t*)0x7fff001fed1e = t210;
    *(uint8_t*)0x7fff001fed1d = t211;
    *(uint8_t*)0x7fff001fed1c = t212;
    *(uint8_t*)0x7fff001fed1b = t213;
    *(uint8_t*)0x7fff001fed1a = t214;
    *(uint8_t*)0x7fff001fed19 = t215;
    *(uint64_t*)0x7fff001fed18 = v4842;

    // 0x14290ea75: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t216;
    *(uint8_t*)0x7fff001fecde = t217;
    *(uint8_t*)0x7fff001fecdd = t218;
    *(uint8_t*)0x7fff001fecdc = t219;
    *(uint8_t*)0x7fff001fecdb = t220;
    *(uint8_t*)0x7fff001fecda = t221;
    *(uint8_t*)0x7fff001fecd9 = t222;
    *(uint64_t*)0x7fff001fecd8 = v4880;

    // 0x14290ea8c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t223;
    *(uint8_t*)0x7fff001fecc6 = t224;
    *(uint8_t*)0x7fff001fecc5 = t225;
    *(uint8_t*)0x7fff001fecc4 = t226;
    *(uint8_t*)0x7fff001fecc3 = t227;
    *(uint8_t*)0x7fff001fecc2 = t228;
    *(uint8_t*)0x7fff001fecc1 = t229;
    *(uint64_t*)0x7fff001fecc0 = v4897;

    // 0x14290eab1: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4927;

    // 0x14290eac8: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0x3e;
    *(uint8_t*)0x7fff001fec8e = 0xb;
    *(uint8_t*)0x7fff001fec8d = 0x54;
    *(uint8_t*)0x7fff001fec8c = 0x70;
    *(uint8_t*)0x7fff001fec8b = 0x6f;
    *(uint8_t*)0x7fff001fec8a = 0xc1;
    *(uint8_t*)0x7fff001fec89 = 0x11;
    *(uint64_t*)0x7fff001fec88 = v4964;

    // 0x14290ead8: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4983;

    // 0x14290eaf2: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t230;
    *(uint8_t*)0x7fff001fec9e = t231;
    *(uint8_t*)0x7fff001fec9d = t232;
    *(uint8_t*)0x7fff001fec9c = t233;
    *(uint8_t*)0x7fff001fec9b = t234;
    *(uint8_t*)0x7fff001fec9a = t235;
    *(uint8_t*)0x7fff001fec99 = t236;
    *(uint64_t*)0x7fff001fec98 = v5000;

    // 0x14290eb04: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x3e;
    *(uint8_t*)0x7fff001fec86 = 0xb;
    *(uint8_t*)0x7fff001fec85 = 0x54;
    *(uint8_t*)0x7fff001fec84 = 0x70;
    *(uint8_t*)0x7fff001fec83 = 0x6f;
    *(uint8_t*)0x7fff001fec82 = 0xc1;
    *(uint8_t*)0x7fff001fec81 = 0x11;
    *(uint64_t*)0x7fff001fec80 = v5017;

    // 0x14290eb25: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5047;

    // 0x14290eb2f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xf4;
    *(uint8_t*)0x7fff001fecf6 = 0xfb;
    *(uint8_t*)0x7fff001fecf5 = 0x6a;
    *(uint8_t*)0x7fff001fecf4 = 0xe5;
    *(uint8_t*)0x7fff001fecf3 = 0x1d;
    *(uint8_t*)0x7fff001fecf2 = 0x5a;
    *(uint8_t*)0x7fff001fecf1 = 0x29;
    *(uint64_t*)0x7fff001fecf0 = v5066;

    // 0x14290eb63: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5121;

    // 0x14290eb7a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xe1;
    *(uint8_t*)0x7fff001fed3e = 0x16;
    *(uint8_t*)0x7fff001fed3d = 0x9c;
    *(uint8_t*)0x7fff001fed3c = 0x4c;
    *(uint8_t*)0x7fff001fed3b = 0xbd;
    *(uint8_t*)0x7fff001fed3a = 0x2b;
    *(uint8_t*)0x7fff001fed39 = 0x83;
    *(uint64_t*)0x7fff001fed38 = v5150;

    // 0x14290eb8e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xdb;
    *(uint8_t*)0x7fff001fed36 = 0xd4;
    *(uint8_t*)0x7fff001fed35 = 0xcf;
    *(uint8_t*)0x7fff001fed34 = 0x1f;
    *(uint8_t*)0x7fff001fed33 = 0x9e;
    *(uint8_t*)0x7fff001fed32 = 0x1a;
    *(uint8_t*)0x7fff001fed31 = 0xe5;
    *(uint64_t*)0x7fff001fed30 = v5170;

    // 0x14290eb97: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v3449;

    // 0x14290eba8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5208;

    // 0x14290ebc8: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5252;

    // 0x14290ebd9: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x2;
    *(uint8_t*)0x7fff001fed06 = 0xcb;
    *(uint8_t*)0x7fff001fed05 = 0xd;
    *(uint8_t*)0x7fff001fed04 = 0x8d;
    *(uint8_t*)0x7fff001fed03 = 0x7a;
    *(uint8_t*)0x7fff001fed02 = 0x4f;
    *(uint8_t*)0x7fff001fed01 = 0x74;
    *(uint64_t*)0x7fff001fed00 = v5272;

    // 0x14290ebe4: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x2;
    *(uint8_t*)0x7fff001fecfe = 0xcb;
    *(uint8_t*)0x7fff001fecfd = 0x8d;
    *(uint8_t*)0x7fff001fecfc = 0x8c;
    *(uint8_t*)0x7fff001fecfb = 0x7a;
    *(uint8_t*)0x7fff001fecfa = 0x6f;
    *(uint8_t*)0x7fff001fecf9 = 0x64;
    *(uint64_t*)0x7fff001fecf8 = v5290;

    // 0x14290ebfb: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v5313;

    // 0x14290ec7f: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x1;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x14290ec92: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5403;

    // 0x14290ecbb: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0xa9;
    *(uint8_t*)0x7fff001fecee = 0xf8;
    *(uint8_t*)0x7fff001feced = 0x3c;
    *(uint8_t*)0x7fff001fecec = 0x2a;
    *(uint8_t*)0x7fff001feceb = 0xd3;
    *(uint8_t*)0x7fff001fecea = 0x29;
    *(uint8_t*)0x7fff001fece9 = 0xdf;
    *(uint64_t*)0x7fff001fece8 = v5443;

    // 0x14290ecd6: mov dword ptr [rbp - 0xd4], r11d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x14290ed0f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x57;
    *(uint8_t*)0x7fff001fed9e = 0x90;
    *(uint8_t*)0x7fff001fed9d = 0x6d;
    *(uint8_t*)0x7fff001fed9c = 0x8e;
    *(uint8_t*)0x7fff001fed9b = 0x46;
    *(uint8_t*)0x7fff001fed9a = 0x23;
    *(uint8_t*)0x7fff001fed99 = 0x86;
    *(uint64_t*)0x7fff001fed98 = v5651;

    // 0x14290ed1a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t237;
    *(uint8_t*)0x7fff001fecb6 = t238;
    *(uint8_t*)0x7fff001fecb5 = t239;
    *(uint8_t*)0x7fff001fecb4 = t240;
    *(uint8_t*)0x7fff001fecb3 = t241;
    *(uint8_t*)0x7fff001fecb2 = t242;
    *(uint8_t*)0x7fff001fecb1 = t243;
    *(uint64_t*)0x7fff001fecb0 = v5664;

    // 0x14290ed28: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v5677;

    // 0x14290ed33: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t244;
    *(uint8_t*)0x7fff001fecae = t245;
    *(uint8_t*)0x7fff001fecad = t246;
    *(uint8_t*)0x7fff001fecac = t247;
    *(uint8_t*)0x7fff001fecab = t248;
    *(uint8_t*)0x7fff001fecaa = t249;
    *(uint8_t*)0x7fff001feca9 = t250;
    *(uint64_t*)0x7fff001feca8 = v5690;

    // 0x14290ed4b: mov word ptr [rcx + r10], di
    *(uint16_t*)0x7fff001fed60 = 0x1e36;

    // 0x14290ed57: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fed60 = v5714;

    // 0x14290ed71: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7943b62e31191485;

    // 0x14290ed77: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x14290ed85: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5775;

    // 0x14290ed94: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5795;

    // 0x14290edac: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5829;

    // 0x14290edda: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5894;

    // 0x14290ee1e: mov qword ptr [rax + rcx], r8
    *(uint64_t*)0x7fff001fed60 = v5958;

    // 0x14290ee58: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v6022;

    // 0x14290eeaa: mov qword ptr [rdi + rdx], rsi
    *(uint64_t*)0x7fff001fed60 = v6147;

    // 0x14290ef56: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xdb;
    *(uint8_t*)0x7fff001fedae = 0xd4;
    *(uint8_t*)0x7fff001fedad = 0xcf;
    *(uint8_t*)0x7fff001fedac = 0x1f;
    *(uint8_t*)0x7fff001fedab = 0x9e;
    *(uint8_t*)0x7fff001fedaa = 0x1a;
    *(uint8_t*)0x7fff001feda9 = 0xe5;
    *(uint64_t*)0x7fff001feda8 = v6348;

    // 0x14290efb5: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xffffe5ba;

    // 0x14290efbc: cmp di, si
    *(bytes<0>*)<sym> = 0xb5dc;

    // 0x14290efee: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x3c36;

    // 0x14290eff9: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x3c36;

    // 0x14290f00a: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x2fb5;

    // 0x14290f016: cmp bx, si
    *(bytes<0>*)<sym> = 0xafb5;

    // 0x14290f05d: cmp edx, edi
    *(bytes<0>*)<sym> = 0x4;

    // 0x14290f073: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290f0e6: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x4;

    // 0x14290f0fa: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290f119: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7034;

    // 0x14290f12a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7067;

    // 0x14290f17c: cmp bx, r11w
    *(bytes<0>*)<sym> = 0xefc0;

    // 0x14290f184: cmp r11w, si
    *(bytes<0>*)<sym> = 0xc36;

    // 0x14290f1ad: cmp r11w, cx
    *(bytes<0>*)<sym> = 0xfbe0;

    // 0x14290f1c6: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x4b16;

    // 0x14290f24d: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v7489;

    // 0x14290f2e2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x9b;
    *(uint8_t*)0x7fff001fed8e = 0xcb;
    *(uint8_t*)0x7fff001fed8d = 0x4e;
    *(uint8_t*)0x7fff001fed8c = 0xa2;
    *(uint8_t*)0x7fff001fed8b = 0xde;
    *(uint8_t*)0x7fff001fed8a = 0x19;
    *(uint8_t*)0x7fff001fed89 = 0x1;
    *(uint64_t*)0x7fff001fed88 = v7655;

    // 0x14290f34f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v7792;

    // 0x14290f39a: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v7869;

    // 0x14290f3bc: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x1;
    *(uint64_t*)0x7fff001fed80 = v7900;

    // 0x14290f415: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290f41c: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x3cf9ceb;

    // 0x14290f455: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290f46e: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x2372145;

    // 0x14290f481: mov dword ptr [rcx + rax], esi
    *(uint32_t*)0x7fff001fed60 = 0x2ee3049f;

    // 0x14290f4ba: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8291;

    // 0x14290f523: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x8f;
    *(uint8_t*)0x7fff001fee0e = 0xb;
    *(uint8_t*)0x7fff001fee0d = 0x6e;
    *(uint8_t*)0x7fff001fee0c = 0xd7;
    *(uint8_t*)0x7fff001fee0b = 0x4f;
    *(uint8_t*)0x7fff001fee0a = 0x5e;
    *(uint8_t*)0x7fff001fee09 = 0x3e;
    *(uint64_t*)0x7fff001fee08 = v8407;

    // 0x14290f535: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x5d;
    *(uint8_t*)0x7fff001fedd6 = 0x88;
    *(uint8_t*)0x7fff001fedd5 = 0x48;
    *(uint8_t*)0x7fff001fedd4 = 0x91;
    *(uint8_t*)0x7fff001fedd3 = 0xed;
    *(uint8_t*)0x7fff001fedd2 = 0x2f;
    *(uint8_t*)0x7fff001fedd1 = 0x41;
    *(uint64_t*)0x7fff001fedd0 = v8436;

    // 0x14290f59c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xab;
    *(uint8_t*)0x7fff001fede6 = 0xed;
    *(uint8_t*)0x7fff001fede5 = 0xc3;
    *(uint8_t*)0x7fff001fede4 = 0xf1;
    *(uint8_t*)0x7fff001fede3 = 0xd7;
    *(uint8_t*)0x7fff001fede2 = 0x19;
    *(uint8_t*)0x7fff001fede1 = 0x64;
    *(uint64_t*)0x7fff001fede0 = v8553;

    // 0x14290f5f0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x39;
    *(uint8_t*)0x7fff001feda6 = 0xce;
    *(uint8_t*)0x7fff001feda5 = 0x22;
    *(uint8_t*)0x7fff001feda4 = 0xb1;
    *(uint8_t*)0x7fff001feda3 = 0x97;
    *(uint8_t*)0x7fff001feda2 = 0x22;
    *(uint8_t*)0x7fff001feda1 = 0x1d;
    *(uint64_t*)0x7fff001feda0 = v8662;

    // 0x14290f6ca: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8909;

    // 0x14290f713: mov qword ptr [r15 + rcx], r10
    *(uint8_t*)0x7fff001fed67 = 0x9b;
    *(uint8_t*)0x7fff001fed66 = 0xcb;
    *(uint8_t*)0x7fff001fed65 = 0x4e;
    *(uint8_t*)0x7fff001fed64 = 0xa2;
    *(uint8_t*)0x7fff001fed63 = 0xde;
    *(uint8_t*)0x7fff001fed62 = 0x19;
    *(uint8_t*)0x7fff001fed61 = 0x1;
    *(uint64_t*)0x7fff001fed60 = v8989;

    // 0x14290f726: mov qword ptr [r10 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0xdc;
    *(uint8_t*)0x7fff001ff00c = 0x85;
    *(uint8_t*)0x7fff001ff00b = 0x17;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x9c;
    *(uint64_t*)0x7fff001ff008 = v9008;

    // 0x14290f741: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6b51a664e50733d9;

    // 0x14290f77a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x7;
    *(uint8_t*)0x7fff001fee06 = 0x93;
    *(uint8_t*)0x7fff001fee05 = 0xd4;
    *(uint8_t*)0x7fff001fee04 = 0xc1;
    *(uint8_t*)0x7fff001fee03 = 0xcf;
    *(uint8_t*)0x7fff001fee02 = 0x5d;
    *(uint8_t*)0x7fff001fee01 = 0x5f;
    *(uint64_t*)0x7fff001fee00 = v9116;

    // 0x14290f845: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t251;
    *(uint8_t*)0x7fff001fedce = t252;
    *(uint8_t*)0x7fff001fedcd = t253;
    *(uint8_t*)0x7fff001fedcc = t254;
    *(uint8_t*)0x7fff001fedcb = t255;
    *(uint8_t*)0x7fff001fedca = t256;
    *(uint8_t*)0x7fff001fedc9 = t257;
    *(uint64_t*)0x7fff001fedc8 = v9386;

    // 0x14290f8b3: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9098;

    // 0x14290f905: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t258;
    *(uint8_t*)0x7fff001fee46 = t259;
    *(uint8_t*)0x7fff001fee45 = t260;
    *(uint8_t*)0x7fff001fee44 = t261;
    *(uint8_t*)0x7fff001fee43 = t262;
    *(uint8_t*)0x7fff001fee42 = t263;
    *(uint8_t*)0x7fff001fee41 = t264;
    *(uint64_t*)0x7fff001fee40 = v9394;

    // 0x14290f908: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
    *(uint64_t*)0x7fff001fee48 = v9605;

    // 0x14290f927: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9651;

    // 0x14290f9e6: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
    *(uint64_t*)0x7fff001fee70 = v9849;

    // 0x14290fa6a: mov qword ptr [rdi + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
    *(uint64_t*)0x7fff001fee90 = v9980;

    // 0x14290fa9a: mov qword ptr [rdi + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t286;
    *(uint8_t*)0x7fff001fef2e = t287;
    *(uint8_t*)0x7fff001fef2d = t288;
    *(uint8_t*)0x7fff001fef2c = t289;
    *(uint8_t*)0x7fff001fef2b = t290;
    *(uint8_t*)0x7fff001fef2a = t291;
    *(uint8_t*)0x7fff001fef29 = t292;
    *(uint64_t*)0x7fff001fef28 = v10032;

    // 0x14290fb50: mov qword ptr [rdx + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t293;
    *(uint8_t*)0x7fff001fef36 = t294;
    *(uint8_t*)0x7fff001fef35 = t295;
    *(uint8_t*)0x7fff001fef34 = t296;
    *(uint8_t*)0x7fff001fef33 = t297;
    *(uint8_t*)0x7fff001fef32 = t298;
    *(uint8_t*)0x7fff001fef31 = t299;
    *(uint64_t*)0x7fff001fef30 = v10299;

    // 0x14290fc91: mov qword ptr [r10 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = t300;
    *(uint8_t*)0x7fff001fef4e = t301;
    *(uint8_t*)0x7fff001fef4d = t302;
    *(uint8_t*)0x7fff001fef4c = t303;
    *(uint8_t*)0x7fff001fef4b = t304;
    *(uint8_t*)0x7fff001fef4a = t305;
    *(uint8_t*)0x7fff001fef49 = t306;
    *(uint64_t*)0x7fff001fef48 = v10617;

    // 0x14290fc9f: mov qword ptr [r10 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10638;

    // 0x14290fccd: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
    *(uint64_t*)0x7fff001fefb0 = v10691;

    // 0x14290fda4: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf6;
    *(uint8_t*)0x7fff001fefde = 0x81;
    *(uint8_t*)0x7fff001fefdd = 0x32;
    *(uint8_t*)0x7fff001fefdc = 0x55;
    *(uint8_t*)0x7fff001fefdb = 0xd9;
    *(uint8_t*)0x7fff001fefda = 0x75;
    *(uint8_t*)0x7fff001fefd9 = 0xb7;
    *(uint64_t*)0x7fff001fefd8 = v10946;

    // 0x140478fbc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x140478fc1;

    // 0x140478fc9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x140478fcd;

    // 0x1c18dc8517cf9ceb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t314;
    *(uint8_t*)0x1c18dc8517cf9ceb = t314;

    // 0x1c18dc8517cf9ced: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t315;
    *(uint8_t*)0x1c18dc8517cf9ceb = t315;

    // 0x1c18dc8517cf9cef: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t316;
    *(uint8_t*)0x1c18dc8517cf9ceb = t316;

    // 0x1c18dc8517cf9cf1: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t317;
    *(uint8_t*)0x1c18dc8517cf9ceb = t317;

    // 0x1c18dc8517cf9cf3: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t318;
    *(uint8_t*)0x1c18dc8517cf9ceb = t318;

    // 0x1c18dc8517cf9cf5: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t319;
    *(uint8_t*)0x1c18dc8517cf9ceb = t319;

    // 0x1c18dc8517cf9cf7: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t320;
    *(uint8_t*)0x1c18dc8517cf9ceb = t320;

    // 0x1c18dc8517cf9cf9: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t321;
    *(uint8_t*)0x1c18dc8517cf9ceb = t321;

    // 0x1c18dc8517cf9cfb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t322;
    *(uint8_t*)0x1c18dc8517cf9ceb = t322;

    // 0x1c18dc8517cf9cfd: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t323;
    *(uint8_t*)0x1c18dc8517cf9ceb = t323;

    // 0x1c18dc8517cf9cff: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t324;
    *(uint8_t*)0x1c18dc8517cf9ceb = t324;

    // 0x1c18dc8517cf9d01: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t325;
    *(uint8_t*)0x1c18dc8517cf9ceb = t325;

    // 0x1c18dc8517cf9d03: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t326;
    *(uint8_t*)0x1c18dc8517cf9ceb = t326;

    // 0x1c18dc8517cf9d05: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t327;
    *(uint8_t*)0x1c18dc8517cf9ceb = t327;

    // 0x1c18dc8517cf9d07: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t328;
    *(uint8_t*)0x1c18dc8517cf9ceb = t328;

    // 0x1c18dc8517cf9d09: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t329;
    *(uint8_t*)0x1c18dc8517cf9ceb = t329;

    // 0x1c18dc8517cf9d0b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t330;
    *(uint8_t*)0x1c18dc8517cf9ceb = t330;

    // 0x1c18dc8517cf9d0d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t331;
    *(uint8_t*)0x1c18dc8517cf9ceb = t331;

    // 0x1c18dc8517cf9d0f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t332;
    *(uint8_t*)0x1c18dc8517cf9ceb = t332;

    // 0x1c18dc8517cf9d11: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t333;
    *(uint8_t*)0x1c18dc8517cf9ceb = t333;

    // 0x1c18dc8517cf9d13: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t334;
    *(uint8_t*)0x1c18dc8517cf9ceb = t334;

    // 0x1c18dc8517cf9d15: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t335;
    *(uint8_t*)0x1c18dc8517cf9ceb = t335;

    // 0x1c18dc8517cf9d17: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t336;
    *(uint8_t*)0x1c18dc8517cf9ceb = t336;

    // 0x1c18dc8517cf9d19: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t337;
    *(uint8_t*)0x1c18dc8517cf9ceb = t337;

    // 0x1c18dc8517cf9d1b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t338;
    *(uint8_t*)0x1c18dc8517cf9ceb = t338;

    // 0x1c18dc8517cf9d1d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t339;
    *(uint8_t*)0x1c18dc8517cf9ceb = t339;

    // 0x1c18dc8517cf9d1f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t340;
    *(uint8_t*)0x1c18dc8517cf9ceb = t340;

    // 0x1c18dc8517cf9d21: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t341;
    *(uint8_t*)0x1c18dc8517cf9ceb = t341;

    // 0x1c18dc8517cf9d23: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t342;
    *(uint8_t*)0x1c18dc8517cf9ceb = t342;

    // 0x1c18dc8517cf9d25: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t343;
    *(uint8_t*)0x1c18dc8517cf9ceb = t343;

    // 0x1c18dc8517cf9d27: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t344;
    *(uint8_t*)0x1c18dc8517cf9ceb = t344;

    // 0x1c18dc8517cf9d29: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t345;
    *(uint8_t*)0x1c18dc8517cf9ceb = t345;

    // 0x1c18dc8517cf9d2b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t346;
    *(uint8_t*)0x1c18dc8517cf9ceb = t346;

    // 0x1c18dc8517cf9d2d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t347;
    *(uint8_t*)0x1c18dc8517cf9ceb = t347;

    // 0x1c18dc8517cf9d2f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t348;
    *(uint8_t*)0x1c18dc8517cf9ceb = t348;

    // 0x1c18dc8517cf9d31: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t349;
    *(uint8_t*)0x1c18dc8517cf9ceb = t349;

    // 0x1c18dc8517cf9d33: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t350;
    *(uint8_t*)0x1c18dc8517cf9ceb = t350;

    // 0x1c18dc8517cf9d35: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t351;
    *(uint8_t*)0x1c18dc8517cf9ceb = t351;

    // 0x1c18dc8517cf9d37: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t352;
    *(uint8_t*)0x1c18dc8517cf9ceb = t352;

    // 0x1c18dc8517cf9d39: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t353;
    *(uint8_t*)0x1c18dc8517cf9ceb = t353;

    // 0x1c18dc8517cf9d3b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t354;
    *(uint8_t*)0x1c18dc8517cf9ceb = t354;
```
