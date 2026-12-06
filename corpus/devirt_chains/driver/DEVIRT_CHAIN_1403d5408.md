# Devirtualized pseudocode — chain driver_1403d5408

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d5408` |
| seed | `0xee289c966bbc98fc` |
| insns_emulated | `3792` |
| expected_insns | `1352` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f32726b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1237 |
| raw mem_writes | 6096 |
| stmts after lifting | 2661 |
| constant-only writes before fold | 1849 |
| constant-only writes after fold  | 1849 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 1081 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.01 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f32726d
```

## CSE common sub-expressions

```
    t1 = (v3823 - v3960)
    t2 = (v3962 + v3953)
    t3 = (v3978 + v3970)
    t4 = (v4374 ^ v4372)
    t5 = (v4376 * v4372)
    t6 = (v4387 >> 0x3c)
    t7 = (v4396 >> 0x20)
    t8 = (v4398 >> (zext<64>(extract<7:0>(v4389)) & 0x3f))
    t9 = (v4405 ^ v4383)
   t10 = (v4421 ^ v4419)
   t11 = (v4423 * v4419)
   t12 = (v4434 >> 0x3c)
   t13 = (v4443 >> 0x20)
   t14 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
   t15 = (v4412 * v4372)
   t16 = (v4452 ^ v4430)
   t17 = (v4463 * v4419)
   t18 = (v4459 ^ v4470)
   t19 = (v4483 ^ v4481)
   t20 = (v4485 * v4481)
   t21 = (v4496 >> 0x3c)
   t22 = (v4505 >> 0x20)
   t23 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
   t24 = (v4521 + v4474)
   t25 = (v4514 ^ v4492)
   t26 = (v4531 * v4481)
   t27 = (v4538 ^ v4470)
   t28 = (v4549 ^ v4542)
   t29 = (v4560 ^ v4558)
   t30 = (v4562 * v4558)
   t31 = (v4573 >> 0x3c)
   t32 = (v4582 >> 0x20)
   t33 = (v4584 >> (zext<64>(extract<7:0>(v4575)) & 0x3f))
   t34 = (v4591 ^ v4569)
   t35 = (v4598 * v4558)
   t36 = (v4605 ^ v4470)
   t37 = (v4616 ^ v4609)
   t38 = (v4618 | v4551)
   t39 = concat(0x0, ((v4641 == 1) ? 0x1 : 0x0))
   t40 = (v3782 ^ v4645)
   t41 = (v4647 * v4645)
   t42 = (v4658 >> 0x3c)
   t43 = (v4667 >> 0x20)
   t44 = (v4669 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t45 = (v4676 ^ v4654)
   t46 = (v4683 * v4645)
   t47 = (v4690 ^ v4470)
   t48 = concat(0x0, ((v4709 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4715)
   t50 = (v4523 * v4723)
   t51 = (v4883 - v4842)
   t52 = (v5210 - v5202)
   t53 = (v5262 + v5212)
   t54 = (v5633 - v5625)
   t55 = (v5643 + v5635)
   t56 = (v5674 - v5657)
   t57 = (v5701 - v5657)
   t58 = (v6887 - v5657)
   t59 = (v6929 + v6921)
   t60 = (v5657 + v3743)
   t61 = (v6963 + v6955)
   t62 = (v7061 * v4716)
   t63 = -(v7067)
   t64 = (v7053 - v7063)
   t65 = (v7144 - v7063)
   t66 = (v7311 - v7309)
   t67 = (v7309 + v7328)
   t68 = concat(extract<63:8>(v7642), 0x0)
   t69 = (v7313 - v7328)
   t70 = (v7704 - v7332)
   t71 = (v7687 - v7332)
   t72 = -(v7902)
   t73 = (v7985 * v7987)
   t74 = (v8004 * v7987)
   t75 = (v8028 * v8045)
   t76 = (v8043 + v8053)
   t77 = -(v8069)
   t78 = (v8061 - v8053)
   t79 = (v8045 - v8113)
   t80 = (v8343 - v7103)
   t81 = (v8353 + v8345)
   t82 = (v8370 + v8057)
   t83 = (v9144 - v9118)
   t84 = (v9680 + v9682)
   t85 = (v9704 + v9696)
   t86 = (v9726 + v9718)
   t87 = (v9748 + v9740)
   t88 = (v9762 + v3784)
   t89 = (v9796 + v7015)
   t90 = (v9812 + v9804)
   t91 = extract<63:56>(v2048)
   t92 = extract<55:48>(v2048)
   t93 = extract<47:40>(v2048)
   t94 = extract<39:32>(v2048)
   t95 = extract<31:24>(v2048)
   t96 = extract<23:16>(v2048)
   t97 = extract<15:8>(v2048)
   t98 = extract<63:56>(v2050)
   t99 = extract<55:48>(v2050)
  t100 = extract<47:40>(v2050)
  t101 = extract<39:32>(v2050)
  t102 = extract<31:24>(v2050)
  t103 = extract<23:16>(v2050)
  t104 = extract<15:8>(v2050)
  t105 = extract<63:56>(v2054)
  t106 = extract<55:48>(v2054)
  t107 = extract<47:40>(v2054)
  t108 = extract<39:32>(v2054)
  t109 = extract<31:24>(v2054)
  t110 = extract<23:16>(v2054)
  t111 = extract<15:8>(v2054)
  t112 = extract<63:56>(v2058)
  t113 = extract<55:48>(v2058)
  t114 = extract<47:40>(v2058)
  t115 = extract<39:32>(v2058)
  t116 = extract<31:24>(v2058)
  t117 = extract<23:16>(v2058)
  t118 = extract<15:8>(v2058)
  t119 = extract<63:56>(v2056)
  t120 = extract<55:48>(v2056)
  t121 = extract<47:40>(v2056)
  t122 = extract<39:32>(v2056)
  t123 = extract<31:24>(v2056)
  t124 = extract<23:16>(v2056)
  t125 = extract<15:8>(v2056)
  t126 = extract<63:56>(v2051)
  t127 = extract<55:48>(v2051)
  t128 = extract<47:40>(v2051)
  t129 = extract<39:32>(v2051)
  t130 = extract<31:24>(v2051)
  t131 = extract<23:16>(v2051)
  t132 = extract<15:8>(v2051)
  t133 = extract<63:56>(v2053)
  t134 = extract<55:48>(v2053)
  t135 = extract<47:40>(v2053)
  t136 = extract<39:32>(v2053)
  t137 = extract<31:24>(v2053)
  t138 = extract<23:16>(v2053)
  t139 = extract<15:8>(v2053)
  t140 = extract<63:56>(v2055)
  t141 = extract<55:48>(v2055)
  t142 = extract<47:40>(v2055)
  t143 = extract<39:32>(v2055)
  t144 = extract<31:24>(v2055)
  t145 = extract<23:16>(v2055)
  t146 = extract<15:8>(v2055)
  t147 = extract<63:56>(v2057)
  t148 = extract<55:48>(v2057)
  t149 = extract<47:40>(v2057)
  t150 = extract<39:32>(v2057)
  t151 = extract<31:24>(v2057)
  t152 = extract<23:16>(v2057)
  t153 = extract<15:8>(v2057)
  t154 = extract<63:56>(v2403)
  t155 = extract<55:48>(v2403)
  t156 = extract<47:40>(v2403)
  t157 = extract<39:32>(v2403)
  t158 = extract<31:24>(v2403)
  t159 = extract<23:16>(v2403)
  t160 = extract<15:8>(v2403)
  t161 = extract<63:56>(v2059)
  t162 = extract<55:48>(v2059)
  t163 = extract<47:40>(v2059)
  t164 = extract<39:32>(v2059)
  t165 = extract<31:24>(v2059)
  t166 = extract<23:16>(v2059)
  t167 = extract<15:8>(v2059)
  t168 = extract<63:56>(v2049)
  t169 = extract<55:48>(v2049)
  t170 = extract<47:40>(v2049)
  t171 = extract<39:32>(v2049)
  t172 = extract<31:24>(v2049)
  t173 = extract<23:16>(v2049)
  t174 = extract<15:8>(v2049)
  t175 = extract<63:56>(v3756)
  t176 = extract<55:48>(v3756)
  t177 = extract<47:40>(v3756)
  t178 = extract<39:32>(v3756)
  t179 = extract<31:24>(v3756)
  t180 = extract<23:16>(v3756)
  t181 = extract<15:8>(v3756)
  t182 = extract<63:56>(v3769)
  t183 = extract<55:48>(v3769)
  t184 = extract<47:40>(v3769)
  t185 = extract<39:32>(v3769)
  t186 = extract<31:24>(v3769)
  t187 = extract<23:16>(v3769)
  t188 = extract<15:8>(v3769)
  t189 = extract<63:56>(v3797)
  t190 = extract<55:48>(v3797)
  t191 = extract<47:40>(v3797)
  t192 = extract<39:32>(v3797)
  t193 = extract<31:24>(v3797)
  t194 = extract<23:16>(v3797)
  t195 = extract<15:8>(v3797)
  t196 = extract<63:56>(v3838)
  t197 = extract<55:48>(v3838)
  t198 = extract<47:40>(v3838)
  t199 = extract<39:32>(v3838)
  t200 = extract<31:24>(v3838)
  t201 = extract<23:16>(v3838)
  t202 = extract<15:8>(v3838)
  t203 = extract<63:56>(v3851)
  t204 = extract<55:48>(v3851)
  t205 = extract<47:40>(v3851)
  t206 = extract<39:32>(v3851)
  t207 = extract<31:24>(v3851)
  t208 = extract<23:16>(v3851)
  t209 = extract<15:8>(v3851)
  t210 = (v4694 - v4701)
  t211 = (extract<31:0>(v4713) & extract<31:0>(v4643))
  t212 = extract<63:56>(v4716)
  t213 = extract<55:48>(v4716)
  t214 = extract<47:40>(v4716)
  t215 = extract<39:32>(v4716)
  t216 = extract<31:24>(v4715)
  t217 = extract<23:16>(v4715)
  t218 = extract<15:8>(v4715)
  t219 = extract<63:56>(v7015)
  t220 = extract<55:48>(v7015)
  t221 = extract<47:40>(v7015)
  t222 = extract<39:32>(v7015)
  t223 = extract<31:24>(v7015)
  t224 = extract<23:16>(v7015)
  t225 = extract<15:8>(v7015)
  t226 = extract<63:56>(v7642)
  t227 = extract<55:48>(v7642)
  t228 = extract<47:40>(v7642)
  t229 = extract<39:32>(v7642)
  t230 = extract<31:24>(v7642)
  t231 = extract<23:16>(v7642)
  t232 = extract<15:8>(v7642)
  t233 = extract<63:56>(v7274)
  t234 = extract<55:48>(v7274)
  t235 = extract<47:40>(v7274)
  t236 = extract<39:32>(v7274)
  t237 = extract<31:24>(v7274)
  t238 = extract<23:16>(v7274)
  t239 = extract<15:8>(v7274)
  t240 = extract<63:56>(v7780)
  t241 = extract<55:48>(v7780)
  t242 = extract<47:40>(v7780)
  t243 = extract<39:32>(v7780)
  t244 = extract<31:24>(v7780)
  t245 = extract<23:16>(v7780)
  t246 = extract<15:8>(v7780)
  t247 = extract<63:56>(v7966)
  t248 = extract<55:48>(v7966)
  t249 = extract<47:40>(v7966)
  t250 = extract<39:32>(v7966)
  t251 = extract<31:24>(v7966)
  t252 = extract<23:16>(v7966)
  t253 = extract<15:8>(v7966)
  t254 = extract<63:56>(v7989)
  t255 = extract<55:48>(v7989)
  t256 = extract<47:40>(v7989)
  t257 = extract<39:32>(v7989)
  t258 = extract<31:24>(v7989)
  t259 = extract<23:16>(v7989)
  t260 = extract<15:8>(v7989)
  t261 = extract<63:56>(v8006)
  t262 = extract<55:48>(v8006)
  t263 = extract<47:40>(v8006)
  t264 = extract<39:32>(v8006)
  t265 = extract<31:24>(v8006)
  t266 = extract<23:16>(v8006)
  t267 = extract<15:8>(v8006)
  t268 = extract<63:56>(v8153)
  t269 = extract<55:48>(v8153)
  t270 = extract<47:40>(v8153)
  t271 = extract<39:32>(v8153)
  t272 = extract<31:24>(v8153)
  t273 = extract<23:16>(v8153)
  t274 = extract<15:8>(v8153)
  t275 = extract<63:56>(v8374)
  t276 = extract<55:48>(v8374)
  t277 = extract<47:40>(v8374)
  t278 = extract<39:32>(v8374)
  t279 = extract<31:24>(v8374)
  t280 = extract<23:16>(v8374)
  t281 = extract<15:8>(v8374)
  t282 = extract<63:56>(v9186)
  t283 = extract<55:48>(v9186)
  t284 = extract<47:40>(v9186)
  t285 = extract<39:32>(v9186)
  t286 = extract<31:24>(v9186)
  t287 = extract<23:16>(v9186)
  t288 = extract<15:8>(v9186)
  t289 = extract<7:0>(v9880)
  t290 = (0x2 * extract<7:0>(v9880))
  t291 = (0x3 * extract<7:0>(v9880))
  t292 = (0x4 * extract<7:0>(v9880))
  t293 = (0x5 * extract<7:0>(v9880))
  t294 = (0x6 * extract<7:0>(v9880))
  t295 = (0x7 * extract<7:0>(v9880))
  t296 = (0x8 * extract<7:0>(v9880))
  t297 = (0x9 * extract<7:0>(v9880))
  t298 = (0xa * extract<7:0>(v9880))
  t299 = (0xb * extract<7:0>(v9880))
  t300 = (0xc * extract<7:0>(v9880))
  t301 = (0xd * extract<7:0>(v9880))
  t302 = (0xe * extract<7:0>(v9880))
  t303 = (0xf * extract<7:0>(v9880))
  t304 = (0x10 * extract<7:0>(v9880))
  t305 = (0x11 * extract<7:0>(v9880))
  t306 = (0x12 * extract<7:0>(v9880))
  t307 = (0x13 * extract<7:0>(v9880))
  t308 = (0x14 * extract<7:0>(v9880))
  t309 = (0x15 * extract<7:0>(v9880))
  t310 = (0x16 * extract<7:0>(v9880))
  t311 = (0x17 * extract<7:0>(v9880))
  t312 = (0x18 * extract<7:0>(v9880))
  t313 = (0x19 * extract<7:0>(v9880))
  t314 = (0x1a * extract<7:0>(v9880))
  t315 = (0x1b * extract<7:0>(v9880))
  t316 = (0x1c * extract<7:0>(v9880))
  t317 = (0x1d * extract<7:0>(v9880))
  t318 = (0x1e * extract<7:0>(v9880))
  t319 = (0x1f * extract<7:0>(v9880))
  t320 = (0x20 * extract<7:0>(v9880))
  t321 = (0x21 * extract<7:0>(v9880))
  t322 = (0x22 * extract<7:0>(v9880))
  t323 = (0x23 * extract<7:0>(v9880))
  t324 = (0x24 * extract<7:0>(v9880))
  t325 = (0x25 * extract<7:0>(v9880))
  t326 = (0x26 * extract<7:0>(v9880))
  t327 = (0x27 * extract<7:0>(v9880))
  t328 = (0x28 * extract<7:0>(v9880))
  t329 = (0x29 * extract<7:0>(v9880))
  t330 = (0x2a * extract<7:0>(v9880))
  t331 = (0x2b * extract<7:0>(v9880))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14282c6df: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f8a3c2: mov rbp, rsp
    rbp = v2803;

    // 0x140f8a3cc: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140f8a3db: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140f8a3e3: mov r8, qword ptr [r12 + 0x1ac]
    r8 = v2764;

    // 0x140f8a429: mov rax, rsi
    rax = v2909;

    // 0x140f8a44e: add rcx, rdx
    rcx = v2924;

    // 0x140f8a45e: mov rbx, r14
    rbx = v2838;

    // 0x140f8a46b: mov r8, rdi
    r8 = v2997;

    // 0x140f8a480: mov rsi, r11
    rsi = v3024;

    // 0x140f8a492: add rsi, rax
    rsi = v3037;

    // 0x140f8a495: mov r9, rsi
    r9 = v3052;

    // 0x140f8a498: add rsi, r8
    rsi = v3003;

    // 0x140f8a4d7: mov r8, r10
    r8 = v3079;

    // 0x140f8a525: add r14, rbx
    r14 = v3258;

    // 0x140f8a52c: add r11, r14
    r11 = v3266;

    // 0x140f8a52f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2838;

    // 0x140f8a542: add rdi, rbx
    rdi = v3298;

    // 0x140f8a545: add rdi, r11
    rdi = v3281;

    // 0x140f8a54e: mov r11, r10
    r11 = v3079;

    // 0x140f8a56a: mov r14, rbx
    r14 = v3384;

    // 0x140f8a582: mov rdi, r10
    rdi = v3079;

    // 0x140f8a5d4: mov rax, rcx
    rax = v3553;

    // 0x140f8a5e5: mov r13, qword ptr [rbp - 0x10]
    r13 = v2840;

    // 0x140f8a636: btr rax, 0x3f
    rax = v3560;

    // 0x140f8a63e: mov r8, rax
    r8 = v3721;

    // 0x140f8a648: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x140f8a64c: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x140f8a653: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140f8a65e: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140f8a669: mov rsi, qword ptr [rax + 0x88]
    rsi = v2058;

    // 0x140f8a670: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x140f8a67e: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x140f8a69a: mov rdx, qword ptr [rax + 0x120]
    rdx = v2057;

    // 0x140f8a6af: mov rdi, qword ptr [rax + 0x150]
    rdi = v2403;

    // 0x140f8a6bd: mov rdi, qword ptr [rax + 0x170]
    rdi = v2049;

    // 0x140f8a6d5: mov rdi, qword ptr [rax + 0x19c]
    rdi = v2736;

    // 0x140f8a6e3: mov rax, qword ptr [rax + 0x1a4]
    rax = v2749;

    // 0x140f8a6f8: mov rax, qword ptr [rbp - 0x30]
    rax = v2956;

    // 0x140f8a73a: sub rdx, rdi
    rdx = t1;

    // 0x140f8a73d: add rdx, rcx
    rdx = t2;

    // 0x140f8a74a: add rcx, rdx
    rcx = t3;

    // 0x140f8a766: mov rcx, rdi
    rcx = v3992;

    // 0x140f8a769: mov r10, rdi
    r10 = v3992;

    // 0x140f8a785: or rdx, r8
    rdx = v4007;

    // 0x140f8a791: mov r9, r10
    r9 = v4016;

    // 0x140f8a794: mov r13, r10
    r13 = v4016;

    // 0x140f8a7c5: or rdx, r8
    rdx = v4128;

    // 0x140f8a7cb: mov r11, r13
    r11 = v4079;

    // 0x140f8a7eb: btr rdx, 0x3f
    rdx = v4135;

    // 0x140f8a7fa: add rdx, r8
    rdx = v4200;

    // 0x140f8a81e: or r8, rcx
    r8 = v4235;

    // 0x140f8a834: or r8, r9
    r8 = v4306;

    // 0x140f8a84a: btr r8, 0x3f
    r8 = v4313;

    // 0x140f8a852: add r8, rcx
    r8 = v4356;

    // 0x140f8a85f: mov r9, rsi
    r9 = v3782;

    // 0x140f8a862: xor r9, rdi
    r9 = t4;

    // 0x140f8a865: imul r9, rdi
    r9 = t5;

    // 0x140f8a869: mov rcx, r9
    rcx = v4383;

    // 0x140f8a86c: shr rcx, 0x3c
    rcx = t6;

    // 0x140f8a870: mov r10, r9
    r10 = v4383;

    // 0x140f8a873: shr r10, 0x20
    r10 = t7;

    // 0x140f8a877: shr r10, cl
    r10 = t8;

    // 0x140f8a87a: xor r10, r9
    r10 = t9;

    // 0x140f8a887: mov rbx, rsi
    rbx = v3782;

    // 0x140f8a88a: xor rbx, r11
    rbx = t10;

    // 0x140f8a88d: imul rbx, r11
    rbx = t11;

    // 0x140f8a891: mov rcx, rbx
    rcx = v4430;

    // 0x140f8a894: shr rcx, 0x3c
    rcx = t12;

    // 0x140f8a898: mov r9, rbx
    r9 = v4430;

    // 0x140f8a89b: shr r9, 0x20
    r9 = t13;

    // 0x140f8a89f: shr r9, cl
    r9 = t14;

    // 0x140f8a8a2: imul r10, rdi
    r10 = t15;

    // 0x140f8a8a6: xor r9, rbx
    r9 = t16;

    // 0x140f8a8a9: imul r9, r11
    r9 = t17;

    // 0x140f8a8ad: xor r10, r9
    r10 = t18;

    // 0x140f8a8ba: mov rbx, rsi
    rbx = v3782;

    // 0x140f8a8bd: xor rbx, r11
    rbx = t19;

    // 0x140f8a8c0: imul rbx, r11
    rbx = t20;

    // 0x140f8a8c4: mov rcx, rbx
    rcx = v4492;

    // 0x140f8a8c7: shr rcx, 0x3c
    rcx = t21;

    // 0x140f8a8cb: mov r15, rbx
    r15 = v4492;

    // 0x140f8a8ce: shr r15, 0x20
    r15 = t22;

    // 0x140f8a8d2: shr r15, cl
    r15 = t23;

    // 0x140f8a8df: add rdi, r10
    rdi = t24;

    // 0x140f8a8e2: xor r15, rbx
    r15 = t25;

    // 0x140f8a8e5: imul r15, r11
    r15 = t26;

    // 0x140f8a8e9: xor r15, r9
    r15 = t27;

    // 0x140f8a8f6: xor r10, r15
    r10 = t28;

    // 0x140f8a903: mov rbx, rsi
    rbx = v3782;

    // 0x140f8a906: xor rbx, r11
    rbx = t29;

    // 0x140f8a909: imul rbx, r11
    rbx = t30;

    // 0x140f8a90d: mov rcx, rbx
    rcx = v4569;

    // 0x140f8a910: shr rcx, 0x3c
    rcx = t31;

    // 0x140f8a914: mov r15, rbx
    r15 = v4569;

    // 0x140f8a917: shr r15, 0x20
    r15 = t32;

    // 0x140f8a91b: shr r15, cl
    r15 = t33;

    // 0x140f8a91e: xor r15, rbx
    r15 = t34;

    // 0x140f8a921: imul r15, r11
    r15 = t35;

    // 0x140f8a925: xor r15, r9
    r15 = t36;

    // 0x140f8a932: xor rcx, r15
    rcx = t37;

    // 0x140f8a93b: or rcx, r10
    rcx = t38;

    // 0x140f8a93e: sete bl
    rbx = t39;

    // 0x140f8a94b: xor rsi, r10
    rsi = t40;

    // 0x140f8a94e: imul rsi, r10
    rsi = t41;

    // 0x140f8a952: mov rcx, rsi
    rcx = v4654;

    // 0x140f8a955: shr rcx, 0x3c
    rcx = t42;

    // 0x140f8a959: mov r11, rsi
    r11 = v4654;

    // 0x140f8a95c: shr r11, 0x20
    r11 = t43;

    // 0x140f8a960: shr r11, cl
    r11 = t44;

    // 0x140f8a963: xor r11, rsi
    r11 = t45;

    // 0x140f8a966: imul r11, r10
    r11 = t46;

    // 0x140f8a96a: xor r11, r9
    r11 = t47;

    // 0x140f8a97f: sete al
    rax = t48;

    // 0x140f8a982: and eax, ebx
    rax = t49;

    // 0x140f8a984: mov r15, rax
    r15 = v4716;

    // 0x140f8a995: mov rax, qword ptr [rbp - 0x18]
    rax = v3890;

    // 0x140f8a999: mov r9, rax
    r9 = v4738;

    // 0x140f8a9a3: mov rcx, r9
    rcx = v4749;

    // 0x140f8a9aa: mov r10, r9
    r10 = v4749;

    // 0x140f8a9c1: mov rbx, rax
    rbx = v4738;

    // 0x140f8a9c4: mov r12, rax
    r12 = v4738;

    // 0x140f8a9ce: mov rcx, rbx
    rcx = v4798;

    // 0x140f8a9d5: mov r9, rbx
    r9 = v4798;

    // 0x140f8a9ea: imul rdi, r15
    rdi = t50;

    // 0x140f8a9ee: mov rax, qword ptr [rbp - 0x10]
    rax = v2840;

    // 0x140f8a9fc: mov rax, qword ptr [rbp - 0x60]
    rax = v2909;

    // 0x140f8aa13: sub rsi, rdi
    rsi = t51;

    // 0x140f8aa3f: mov r11, r12
    r11 = v4789;

    // 0x140f8aa49: mov rcx, r11
    rcx = v4941;

    // 0x140f8aa50: mov r15, r11
    r15 = v4941;

    // 0x140f8aa8e: mov r11, r12
    r11 = v4789;

    // 0x140f8aa98: mov rcx, r11
    rcx = v5034;

    // 0x140f8aa9f: mov r15, r11
    r15 = v5034;

    // 0x140f8aad4: mov r14, r10
    r14 = v5104;

    // 0x140f8aae1: mov r11, r12
    r11 = v4789;

    // 0x140f8aaeb: mov rcx, r11
    rcx = v5124;

    // 0x140f8aaf2: mov r15, r11
    r15 = v5124;

    // 0x140f8aaff: mov r12, r14
    r12 = v5153;

    // 0x140f8ab17: add rsi, rdi
    rsi = v4842;

    // 0x140f8ab1a: mov r9, r15
    r9 = v5184;

    // 0x140f8ab1d: sub r9, rsi
    r9 = t52;

    // 0x140f8ab2a: mov r14, qword ptr [rbp - 0x38]
    r14 = v3864;

    // 0x140f8ab2e: mov rbx, r14
    rbx = v5222;

    // 0x140f8ab38: mov rcx, rbx
    rcx = v5233;

    // 0x140f8ab3f: mov r11, rbx
    r11 = v5233;

    // 0x140f8ab53: add rdi, r9
    rdi = t53;

    // 0x140f8ab67: mov rbx, r14
    rbx = v5222;

    // 0x140f8ab71: mov rcx, rbx
    rcx = v5294;

    // 0x140f8ab78: mov r9, rbx
    r9 = v5294;

    // 0x140f8abae: mov rbx, r14
    rbx = v5222;

    // 0x140f8abb8: mov rcx, rbx
    rcx = v5375;

    // 0x140f8abbf: mov r15, rbx
    r15 = v5375;

    // 0x140f8abf4: mov r15, r14
    r15 = v5222;

    // 0x140f8abfe: mov rcx, r15
    rcx = v5459;

    // 0x140f8ac05: mov r12, r15
    r12 = v5459;

    // 0x140f8ac45: mov r8, r14
    r8 = v5222;

    // 0x140f8ac4f: mov rcx, r8
    rcx = v5542;

    // 0x140f8ac56: mov rdx, r8
    rdx = v5542;

    // 0x140f8ac7b: add rdi, rsi
    rdi = v5202;

    // 0x140f8ac7e: mov rax, rdx
    rax = v5607;

    // 0x140f8ac81: sub rax, rdi
    rax = t54;

    // 0x140f8ac8e: add r10, rax
    r10 = t55;

    // 0x140f8ac95: add r10, rdi
    r10 = v5625;

    // 0x140f8ac98: mov rax, qword ptr [rbp - 0x30]
    rax = v3949;

    // 0x140f8aca9: sub r9, r10
    r9 = t56;

    // 0x140f8acc4: sub r11, r10
    r11 = t57;

    // 0x140f8acc7: sub r11, r9
    r11 = v5703;

    // 0x140f8ad07: mov r14, rax
    r14 = v5805;

    // 0x140f8ad7c: mov rax, r8
    rax = v5972;

    // 0x140f8ad7f: xor rax, r13
    rax = v6016;

    // 0x140f8ad86: mov rcx, rax
    rcx = v6027;

    // 0x140f8ad8d: mov rsi, rax
    rsi = v6027;

    // 0x140f8adab: mov r13, r8
    r13 = v5972;

    // 0x140f8adae: xor r13, rax
    r13 = v6074;

    // 0x140f8adb5: mov rcx, r13
    rcx = v6085;

    // 0x140f8adbc: mov rdi, r13
    rdi = v6085;

    // 0x140f8ade7: mov rdx, r8
    rdx = v5972;

    // 0x140f8adea: xor rdx, rax
    rdx = v6141;

    // 0x140f8adf1: mov rcx, rdx
    rcx = v6152;

    // 0x140f8adf8: mov rsi, rdx
    rsi = v6152;

    // 0x140f8ae23: xor r8, rdx
    r8 = v6208;

    // 0x140f8ae2a: mov rcx, r8
    rcx = v6217;

    // 0x140f8ae31: mov rsi, r8
    rsi = v6217;

    // 0x140f8ae6c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5732;

    // 0x140f8ae83: mov rsi, rdx
    rsi = v6333;

    // 0x140f8af00: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2838;

    // 0x140f8af04: mov r8, rdi
    r8 = v6523;

    // 0x140f8af07: xor r8, rdx
    r8 = v6521;

    // 0x140f8af0e: mov rcx, r8
    rcx = v6534;

    // 0x140f8af15: mov rax, r8
    rax = v6534;

    // 0x140f8af2c: mov r15, rdi
    r15 = v6523;

    // 0x140f8af2f: xor r15, r8
    r15 = v6570;

    // 0x140f8af36: mov rcx, r15
    rcx = v6581;

    // 0x140f8af3d: mov r12, r15
    r12 = v6581;

    // 0x140f8af5f: mov r15, qword ptr [rbp - 0x30]
    r15 = v3949;

    // 0x140f8af93: mov rdx, rdi
    rdx = v6523;

    // 0x140f8af96: xor rdx, rax
    rdx = v6688;

    // 0x140f8af9d: mov rcx, rdx
    rcx = v6699;

    // 0x140f8afa4: mov r8, rdx
    r8 = v6699;

    // 0x140f8afd7: mov rdx, rdi
    rdx = v6523;

    // 0x140f8afda: xor rdx, rax
    rdx = v6762;

    // 0x140f8afe1: mov rcx, rdx
    rcx = v6773;

    // 0x140f8afe8: mov r8, rdx
    r8 = v6773;

    // 0x140f8b019: mov rax, rdi
    rax = v6523;

    // 0x140f8b01c: xor rax, r8
    rax = v6836;

    // 0x140f8b023: mov rcx, rax
    rcx = v6847;

    // 0x140f8b02a: mov rdx, rax
    rdx = v6847;

    // 0x140f8b045: sub rdx, r10
    rdx = t58;

    // 0x140f8b048: sub rdx, r9
    rdx = v6905;

    // 0x140f8b04b: sub rdx, r11
    rdx = v6913;

    // 0x140f8b058: add rcx, rdx
    rcx = t59;

    // 0x140f8b05b: add r10, qword ptr [rbp - 0x70]
    r10 = t60;

    // 0x140f8b05f: add r10, r9
    r10 = v6939;

    // 0x140f8b062: add r10, r11
    r10 = v6947;

    // 0x140f8b06f: add rdx, r10
    rdx = t61;

    // 0x140f8b084: mov r10, rax
    r10 = v6991;

    // 0x140f8b08e: add rdx, rcx
    rdx = v6965;

    // 0x140f8b098: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3394;

    // 0x140f8b0a3: add rdx, qword ptr [rbp - 0x50]
    rdx = v3079;

    // 0x140f8b0a7: mov r12, qword ptr [rbp - 0x88]
    r12 = v3756;

    // 0x140f8b0ae: sub r12, rdx
    r12 = v7051;

    // 0x140f8b0b1: mov rax, r12
    rax = v7053;

    // 0x140f8b0b4: imul rax, qword ptr [rbp - 0x68]
    rax = t62;

    // 0x140f8b0b9: lea rcx, [rax + rdx]
    rcx = v7063;

    // 0x140f8b0bd: mov r9, rdx
    r9 = v7043;

    // 0x140f8b0c0: mov rdx, rdi
    rdx = v6523;

    // 0x140f8b0c3: sub rdx, rcx
    rdx = t63;

    // 0x140f8b0ce: sub r12, rax
    r12 = t64;

    // 0x140f8b0d1: sub r12, rdx
    r12 = v7085;

    // 0x140f8b0fa: mov r8, rdi
    r8 = v7123;

    // 0x140f8b0fd: sub r8, r9
    r8 = v7142;

    // 0x140f8b100: sub r8, rax
    r8 = t65;

    // 0x140f8b103: add rcx, rdx
    rcx = v7067;

    // 0x140f8b106: sub r8, rdx
    r8 = v7152;

    // 0x140f8b109: mov rax, qword ptr [rbp - 0x20]
    rax = v5153;

    // 0x140f8b10d: or rax, qword ptr [rbp - 0x58]
    rax = v5578;

    // 0x140f8b111: mov rdx, rax
    rdx = v7178;

    // 0x140f8b114: mov rdi, rax
    rdi = v7178;

    // 0x140f8b11b: or rdx, qword ptr [rbp - 0xe0]
    rdx = v5684;

    // 0x140f8b129: mov rax, rdx
    rax = v7200;

    // 0x140f8b130: add rcx, rax
    rcx = v7160;

    // 0x140f8b133: sub r8, rax
    r8 = v7168;

    // 0x140f8b136: sub r12, rax
    r12 = v7093;

    // 0x140f8b139: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6643;

    // 0x140f8b144: add rcx, r8
    rcx = v7224;

    // 0x140f8b147: sub r12, r8
    r12 = v7240;

    // 0x140f8b14e: add r12, rcx
    r12 = v7254;

    // 0x140f8b15e: or r14, qword ptr [rbp - 0x158]
    r14 = v2879;

    // 0x140f8b165: mov r11, qword ptr [rbp - 0x38]
    r11 = v3864;

    // 0x140f8b169: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3769;

    // 0x140f8b170: sub rcx, r11
    rcx = t66;

    // 0x140f8b173: or r14, rdi
    r14 = v7302;

    // 0x140f8b176: imul r14, rcx
    r14 = v7313;

    // 0x140f8b17a: add r11, r14
    r11 = t67;

    // 0x140f8b1b0: mov rdx, rax
    rdx = v7398;

    // 0x140f8b1b7: or rsi, rdx
    rsi = v7351;

    // 0x140f8b1bf: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6333;

    // 0x140f8b1cb: mov rdx, rdi
    rdx = v7434;

    // 0x140f8b227: mov r10, r15
    r10 = v7562;

    // 0x140f8b22e: or rsi, r10
    rsi = v7572;

    // 0x140f8b246: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x140f8b24a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7015;

    // 0x140f8b254: seta dl
    rdx = t68;

    // 0x140f8b25b: or dl, al
    rdx = t68;

    // 0x140f8b264: btr rsi, 0x3f
    rsi = v7588;

    // 0x140f8b269: or rsi, rax
    rsi = v7685;

    // 0x140f8b26c: sub rcx, r14
    rcx = t69;

    // 0x140f8b27d: sub rax, r11
    rax = t70;

    // 0x140f8b280: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5684;

    // 0x140f8b28b: sub rsi, r11
    rsi = t71;

    // 0x140f8b28e: add r11, rax
    r11 = v7332;

    // 0x140f8b291: sub rsi, rax
    rsi = v7722;

    // 0x140f8b294: sub rcx, rax
    rcx = v7694;

    // 0x140f8b29b: add r11, rsi
    r11 = v7730;

    // 0x140f8b29e: sub rcx, rsi
    rcx = v7746;

    // 0x140f8b2a1: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6991;

    // 0x140f8b2ac: add rcx, r11
    rcx = v7758;

    // 0x140f8b2b3: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5805;

    // 0x140f8b2c7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2840;

    // 0x140f8b2f4: mov rbx, rcx
    rbx = v7801;

    // 0x140f8b319: mov r8, qword ptr [rbp - 0x98]
    r8 = v3797;

    // 0x140f8b320: sub rdi, r8
    rdi = t72;

    // 0x140f8b323: mov rcx, r9
    rcx = v7716;

    // 0x140f8b32a: sub rsi, r8
    rsi = t72;

    // 0x140f8b32d: sub rsi, rdi
    rsi = v7918;

    // 0x140f8b334: add rsi, rdi
    rsi = v7914;

    // 0x140f8b337: add r8, rsi
    r8 = v7902;

    // 0x140f8b341: add rsi, r8
    rsi = v7946;

    // 0x140f8b355: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4716;

    // 0x140f8b359: imul rdi, rsi
    rdi = t73;

    // 0x140f8b36b: imul rdi, rsi
    rdi = t74;

    // 0x140f8b376: or rsi, qword ptr [rbp - 0xe8]
    rsi = v7987;

    // 0x140f8b37d: or rsi, qword ptr [rbp - 0x20]
    rsi = v8021;

    // 0x140f8b38b: mov r8, qword ptr [rbp - 0x28]
    r8 = v2838;

    // 0x140f8b393: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3721;

    // 0x140f8b39d: imul rsi, r8
    rsi = t75;

    // 0x140f8b3a1: mov r14, qword ptr [rbp - 0x50]
    r14 = v7123;

    // 0x140f8b3a5: mov r9, r14
    r9 = v8057;

    // 0x140f8b3ab: add r10, rsi
    r10 = t76;

    // 0x140f8b3ae: sub rdi, r10
    rdi = t77;

    // 0x140f8b3b5: add r10, rdi
    r10 = v8069;

    // 0x140f8b3b8: sub r9, rsi
    r9 = t78;

    // 0x140f8b3bb: sub r9, rdi
    r9 = v8097;

    // 0x140f8b3be: add rdi, rsi
    rdi = v8053;

    // 0x140f8b3c1: sub r8, rdi
    r8 = t79;

    // 0x140f8b3c8: add r10, r9
    r10 = v8089;

    // 0x140f8b3cb: sub r8, r9
    r8 = v8121;

    // 0x140f8b3d2: add r8, r10
    r8 = v8133;

    // 0x140f8b3e6: mov r8, rbx
    r8 = v7858;

    // 0x140f8b3ed: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3810;

    // 0x140f8b3f4: sub rsi, rdi
    rsi = v8176;

    // 0x140f8b3fb: sub r8, rdi
    r8 = v8174;

    // 0x140f8b3fe: sub r8, rsi
    r8 = v8194;

    // 0x140f8b405: add r8, rsi
    r8 = v8190;

    // 0x140f8b408: add rdi, r8
    rdi = v8214;

    // 0x140f8b412: add r8, rdi
    r8 = v8222;

    // 0x140f8b422: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7282;

    // 0x140f8b43c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3825;

    // 0x140f8b443: mov r8, qword ptr [rbp - 0x168]
    r8 = v4079;

    // 0x140f8b44a: sub rdi, r8
    rdi = v8299;

    // 0x140f8b450: or rcx, r12
    rcx = v8311;

    // 0x140f8b457: add rcx, r8
    rcx = v8301;

    // 0x140f8b461: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3838;

    // 0x140f8b468: sub rdi, qword ptr [rbp - 0x88]
    rdi = t80;

    // 0x140f8b479: add rcx, rdi
    rcx = t81;

    // 0x140f8b47c: or rsi, r12
    rsi = v8288;

    // 0x140f8b47f: imul rsi, rcx
    rsi = v8355;

    // 0x140f8b483: add rsi, r14
    rsi = t82;

    // 0x140f8b4e6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3784;

    // 0x140f8b4ff: mov r13, rax
    r13 = v8521;

    // 0x140f8b512: mov r10, rax
    r10 = v8552;

    // 0x140f8b515: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3743;

    // 0x140f8b53e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3890;

    // 0x140f8b54d: mov r8, qword ptr [rbp - 0x58]
    r8 = v5578;

    // 0x140f8b565: mov rcx, rsi
    rcx = v8562;

    // 0x140f8b579: mov rsi, rdx
    rsi = v8673;

    // 0x140f8b5ae: mov rax, qword ptr [rbp - 0x38]
    rax = v3864;

    // 0x140f8b5b5: mov rcx, r8
    rcx = v8636;

    // 0x140f8b5bb: mov r8, rax
    r8 = v8761;

    // 0x140f8b5c2: mov rax, qword ptr [rbp - 0xf8]
    rax = v3877;

    // 0x140f8b5e3: mov rdx, r13
    rdx = v8529;

    // 0x140f8b5f2: mov r13, rax
    r13 = v8844;

    // 0x140f8b63c: mov rax, qword ptr [rbp - 0xe0]
    rax = v5684;

    // 0x140f8b66e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8880;

    // 0x140f8b6af: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3851;

    // 0x140f8b6d6: add rcx, rdx
    rcx = v9118;

    // 0x140f8b6d9: mov rax, qword ptr [rbp - 0x50]
    rax = v7123;

    // 0x140f8b6dd: sub rax, rdx
    rax = t83;

    // 0x140f8b6e0: add rax, r9
    rax = v9146;

    // 0x140f8b6eb: add rcx, rax
    rcx = v9136;

    // 0x140f8b6ee: sub r9, rax
    r9 = v9132;

    // 0x140f8b6f9: add r9, rcx
    r9 = v9166;

    // 0x140f8b6fc: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x140f8b74c: mov r12, qword ptr [rbp - 0x38]
    r12 = v8761;

    // 0x140f8b760: mov r12, qword ptr [rbp - 0xd0]
    r12 = v6643;

    // 0x140f8b775: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x140f8b783: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8479;

    // 0x140f8b792: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8801;

    // 0x140f8b7a3: mov rdx, r12
    rdx = v9330;

    // 0x140f8b7be: mov r12, rcx
    r12 = v9364;

    // 0x140f8b7cb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8564;

    // 0x140f8b809: mov rsi, rdx
    rsi = v9435;

    // 0x140f8b834: mov rax, qword ptr [rbp - 0xc8]
    rax = v8909;

    // 0x140f8b853: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8006;

    // 0x140f8b85a: add rax, rdi
    rax = t84;

    // 0x140f8b865: sub rdi, rax
    rdi = v9682;

    // 0x140f8b872: add rcx, rdi
    rcx = t85;

    // 0x140f8b87d: sub rdi, rcx
    rdi = v9696;

    // 0x140f8b88a: add rdx, rdi
    rdx = t86;

    // 0x140f8b891: sub rdi, rdx
    rdi = v9718;

    // 0x140f8b89e: add rsi, rdi
    rsi = t87;

    // 0x140f8b8a9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7989;

    // 0x140f8b8ad: add rdi, qword ptr [rbp - 0xf0]
    rdi = t88;

    // 0x140f8b8b4: add rdi, rax
    rdi = v9764;

    // 0x140f8b8b7: add rdi, rcx
    rdi = v9772;

    // 0x140f8b8ba: add rdi, rdx
    rdi = v9780;

    // 0x140f8b8bd: add rdi, rsi
    rdi = v9788;

    // 0x140f8b8c0: add rdi, qword ptr [rbp - 0x128]
    rdi = t89;

    // 0x140f8b8d1: add rax, rdi
    rax = t90;

    // 0x140f8b8db: pop rbp
    rbp = v2057;

    // 0x1403a1996: mov rsp, r12
    rsp = v9488;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7274;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7780;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v7966;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8153;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8242;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8324;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8374;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9186;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a19a6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t91;
    *(uint8_t*)0x7fff001fee4e = t92;
    *(uint8_t*)0x7fff001fee4d = t93;
    *(uint8_t*)0x7fff001fee4c = t94;
    *(uint8_t*)0x7fff001fee4b = t95;
    *(uint8_t*)0x7fff001fee4a = t96;
    *(uint8_t*)0x7fff001fee49 = t97;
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
    *(uint8_t*)0x7fff001fee77 = t98;
    *(uint8_t*)0x7fff001fee76 = t99;
    *(uint8_t*)0x7fff001fee75 = t100;
    *(uint8_t*)0x7fff001fee74 = t101;
    *(uint8_t*)0x7fff001fee73 = t102;
    *(uint8_t*)0x7fff001fee72 = t103;
    *(uint8_t*)0x7fff001fee71 = t104;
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
    *(uint8_t*)0x7fff001fee97 = t105;
    *(uint8_t*)0x7fff001fee96 = t106;
    *(uint8_t*)0x7fff001fee95 = t107;
    *(uint8_t*)0x7fff001fee94 = t108;
    *(uint8_t*)0x7fff001fee93 = t109;
    *(uint8_t*)0x7fff001fee92 = t110;
    *(uint8_t*)0x7fff001fee91 = t111;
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
    *(uint8_t*)0x7fff001feecf = t112;
    *(uint8_t*)0x7fff001feece = t113;
    *(uint8_t*)0x7fff001feecd = t114;
    *(uint8_t*)0x7fff001feecc = t115;
    *(uint8_t*)0x7fff001feecb = t116;
    *(uint8_t*)0x7fff001feeca = t117;
    *(uint8_t*)0x7fff001feec9 = t118;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t119;
    *(uint8_t*)0x7fff001fee26 = t120;
    *(uint8_t*)0x7fff001fee25 = t121;
    *(uint8_t*)0x7fff001fee24 = t122;
    *(uint8_t*)0x7fff001fee23 = t123;
    *(uint8_t*)0x7fff001fee22 = t124;
    *(uint8_t*)0x7fff001fee21 = t125;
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
    *(uint8_t*)0x7fff001fef2f = t126;
    *(uint8_t*)0x7fff001fef2e = t127;
    *(uint8_t*)0x7fff001fef2d = t128;
    *(uint8_t*)0x7fff001fef2c = t129;
    *(uint8_t*)0x7fff001fef2b = t130;
    *(uint8_t*)0x7fff001fef2a = t131;
    *(uint8_t*)0x7fff001fef29 = t132;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t133;
    *(uint8_t*)0x7fff001fef3e = t134;
    *(uint8_t*)0x7fff001fef3d = t135;
    *(uint8_t*)0x7fff001fef3c = t136;
    *(uint8_t*)0x7fff001fef3b = t137;
    *(uint8_t*)0x7fff001fef3a = t138;
    *(uint8_t*)0x7fff001fef39 = t139;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t140;
    *(uint8_t*)0x7fff001fef46 = t141;
    *(uint8_t*)0x7fff001fef45 = t142;
    *(uint8_t*)0x7fff001fef44 = t143;
    *(uint8_t*)0x7fff001fef43 = t144;
    *(uint8_t*)0x7fff001fef42 = t145;
    *(uint8_t*)0x7fff001fef41 = t146;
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
    *(uint8_t*)0x7fff001fef67 = t147;
    *(uint8_t*)0x7fff001fef66 = t148;
    *(uint8_t*)0x7fff001fef65 = t149;
    *(uint8_t*)0x7fff001fef64 = t150;
    *(uint8_t*)0x7fff001fef63 = t151;
    *(uint8_t*)0x7fff001fef62 = t152;
    *(uint8_t*)0x7fff001fef61 = t153;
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
    *(uint8_t*)0x7fff001fef97 = t154;
    *(uint8_t*)0x7fff001fef96 = t155;
    *(uint8_t*)0x7fff001fef95 = t156;
    *(uint8_t*)0x7fff001fef94 = t157;
    *(uint8_t*)0x7fff001fef93 = t158;
    *(uint8_t*)0x7fff001fef92 = t159;
    *(uint8_t*)0x7fff001fef91 = t160;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t161;
    *(uint8_t*)0x7fff001fef9e = t162;
    *(uint8_t*)0x7fff001fef9d = t163;
    *(uint8_t*)0x7fff001fef9c = t164;
    *(uint8_t*)0x7fff001fef9b = t165;
    *(uint8_t*)0x7fff001fef9a = t166;
    *(uint8_t*)0x7fff001fef99 = t167;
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
    *(uint8_t*)0x7fff001fefb7 = t168;
    *(uint8_t*)0x7fff001fefb6 = t169;
    *(uint8_t*)0x7fff001fefb5 = t170;
    *(uint8_t*)0x7fff001fefb4 = t171;
    *(uint8_t*)0x7fff001fefb3 = t172;
    *(uint8_t*)0x7fff001fefb2 = t173;
    *(uint8_t*)0x7fff001fefb1 = t174;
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

    // 0x1403d541f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14282c6f0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14282c70a: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x14282c71c: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x14282c731: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x140f8a3c1: push rbp
    *(uint8_t*)0x7fff001fee37 = t147;
    *(uint8_t*)0x7fff001fee36 = t148;
    *(uint8_t*)0x7fff001fee35 = t149;
    *(uint8_t*)0x7fff001fee34 = t150;
    *(uint8_t*)0x7fff001fee33 = t151;
    *(uint8_t*)0x7fff001fee32 = t152;
    *(uint8_t*)0x7fff001fee31 = t153;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f8a3d4: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v2825;

    // 0x140f8a3eb: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2840;

    // 0x140f8a408: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe8e57ea3e45fd121;

    // 0x140f8a40f: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2879;

    // 0x140f8a422: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe8e57ea3e45fd122;

    // 0x140f8a42c: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2909;

    // 0x140f8a451: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2956;

    // 0x140f8a45a: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2838;

    // 0x140f8a48e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3037;

    // 0x140f8a4de: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140f8a4f4: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8a4fa: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x125fd7;

    // 0x140f8a557: cmp qword ptr [rbp - 0x18], r9
    *(bytes<0>*)<sym> = v3037;

    // 0x140f8a55e: cmp r10, r9
    *(bytes<0>*)<sym> = v3079;

    // 0x140f8a561: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3079;

    // 0x140f8a578: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x32179;

    // 0x140f8a5aa: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8a5d7: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v3394;

    // 0x140f8a601: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffe52d30;

    // 0x140f8a60a: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8a61d: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8a641: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xeb;
    *(uint8_t*)0x7fff001fed96 = 0x4b;
    *(uint8_t*)0x7fff001fed95 = 0x40;
    *(uint8_t*)0x7fff001fed94 = 0x64;
    *(uint64_t*)0x7fff001fed90 = v3721;

    // 0x140f8a64f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xc2;
    *(uint8_t*)0x7fff001fedc6 = 0x8f;
    *(uint8_t*)0x7fff001fedc5 = 0xf8;
    *(uint8_t*)0x7fff001fedc4 = 0xd7;
    *(uint64_t*)0x7fff001fedc0 = v3743;

    // 0x140f8a657: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t175;
    *(uint8_t*)0x7fff001fedae = t176;
    *(uint8_t*)0x7fff001fedad = t177;
    *(uint8_t*)0x7fff001fedac = t178;
    *(uint8_t*)0x7fff001fedab = t179;
    *(uint8_t*)0x7fff001fedaa = t180;
    *(uint8_t*)0x7fff001feda9 = t181;
    *(uint64_t*)0x7fff001feda8 = v3756;

    // 0x140f8a662: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t182;
    *(uint8_t*)0x7fff001fecee = t183;
    *(uint8_t*)0x7fff001feced = t184;
    *(uint8_t*)0x7fff001fecec = t185;
    *(uint8_t*)0x7fff001feceb = t186;
    *(uint8_t*)0x7fff001fecea = t187;
    *(uint8_t*)0x7fff001fece9 = t188;
    *(uint64_t*)0x7fff001fece8 = v3769;

    // 0x140f8a677: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3784;

    // 0x140f8a685: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t189;
    *(uint8_t*)0x7fff001fed9e = t190;
    *(uint8_t*)0x7fff001fed9d = t191;
    *(uint8_t*)0x7fff001fed9c = t192;
    *(uint8_t*)0x7fff001fed9b = t193;
    *(uint8_t*)0x7fff001fed9a = t194;
    *(uint8_t*)0x7fff001fed99 = t195;
    *(uint64_t*)0x7fff001fed98 = v3797;

    // 0x140f8a693: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3810;

    // 0x140f8a6a8: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3825;

    // 0x140f8a6b6: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t196;
    *(uint8_t*)0x7fff001fed76 = t197;
    *(uint8_t*)0x7fff001fed75 = t198;
    *(uint8_t*)0x7fff001fed74 = t199;
    *(uint8_t*)0x7fff001fed73 = t200;
    *(uint8_t*)0x7fff001fed72 = t201;
    *(uint8_t*)0x7fff001fed71 = t202;
    *(uint64_t*)0x7fff001fed70 = v3838;

    // 0x140f8a6c4: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t203;
    *(uint8_t*)0x7fff001fecc6 = t204;
    *(uint8_t*)0x7fff001fecc5 = t205;
    *(uint8_t*)0x7fff001fecc4 = t206;
    *(uint8_t*)0x7fff001fecc3 = t207;
    *(uint8_t*)0x7fff001fecc2 = t208;
    *(uint8_t*)0x7fff001fecc1 = t209;
    *(uint64_t*)0x7fff001fecc0 = v3851;

    // 0x140f8a6d1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3864;

    // 0x140f8a6dc: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v3877;

    // 0x140f8a6ea: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3890;

    // 0x140f8a6fc: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v3728;

    // 0x140f8a70a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x425aac9f2aed6bd1;

    // 0x140f8a720: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x425aac9f2aed6bd2;

    // 0x140f8a775: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x16;

    // 0x140f8a7a7: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8a7ce: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4079;

    // 0x140f8a7d9: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8a801: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3949;

    // 0x140f8a812: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xa;

    // 0x140f8a824: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8a83a: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8a977: cmp r11, rcx
    *(bytes<0>*)<sym> = t210;

    // 0x140f8a982: and eax, ebx
    *(bytes<0>*)<sym> = t211;

    // 0x140f8a987: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t212;
    *(uint8_t*)0x7fff001fedce = t213;
    *(uint8_t*)0x7fff001fedcd = t214;
    *(uint8_t*)0x7fff001fedcc = t215;
    *(uint8_t*)0x7fff001fedcb = t216;
    *(uint8_t*)0x7fff001fedca = t217;
    *(uint8_t*)0x7fff001fedc9 = t218;
    *(uint64_t*)0x7fff001fedc8 = v4716;

    // 0x140f8aa02: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4865;

    // 0x140f8aa29: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x198b48de24bbe4ef;

    // 0x140f8aa2f: mov dword ptr [rbp - 0x11c], ebx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x140f8aa73: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3d4a3b4e9c509baa;

    // 0x140f8aa7d: mov dword ptr [rbp - 0x114], r10d
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x140f8aabd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe4ab49dc10b43ad3;

    // 0x140f8aac8: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140f8ab02: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5153;

    // 0x140f8ab10: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x3;
    *(uint8_t*)0x7fff001fecd6 = 0x6d;
    *(uint8_t*)0x7fff001fecd5 = 0x23;
    *(uint8_t*)0x7fff001fecd4 = 0x1b;
    *(uint8_t*)0x7fff001fecd3 = 0xa4;
    *(uint8_t*)0x7fff001fecd2 = 0x3;
    *(uint8_t*)0x7fff001fecd1 = 0x3c;
    *(uint64_t*)0x7fff001fecd0 = v5184;

    // 0x140f8ab9d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3e827bad2be87512;

    // 0x140f8abe3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6850e0399c9bc44c;

    // 0x140f8ac26: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x17c49a90926895b0;

    // 0x140f8ac66: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5578;

    // 0x140f8ac74: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xa4;
    *(uint8_t*)0x7fff001fece6 = 0x7e;
    *(uint8_t*)0x7fff001fece5 = 0xf5;
    *(uint8_t*)0x7fff001fece4 = 0xf5;
    *(uint8_t*)0x7fff001fece3 = 0xfb;
    *(uint8_t*)0x7fff001fece2 = 0x65;
    *(uint8_t*)0x7fff001fece1 = 0xa2;
    *(uint64_t*)0x7fff001fece0 = v5607;

    // 0x140f8acaf: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5684;

    // 0x140f8acdc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5732;

    // 0x140f8acf1: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8acfd: mov dword ptr [rbp - 0x10c], r15d
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x140f8ad0a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5805;

    // 0x140f8ad22: cmp ebx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140f8ad2a: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140f8ad38: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8ad4d: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8ae69: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x140f8ae86: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0x80;
    *(uint64_t*)0x7fff001fed00 = v6333;

    // 0x140f8ae9c: mov dword ptr [rbp - 0x104], ebx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x21;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x23;
    *(uint32_t*)0x7fff001fed2c = 0x210023;

    // 0x140f8aeb1: mov dword ptr [rbp - 0x108], edi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x63;
    *(uint32_t*)0x7fff001fed28 = 0x63;

    // 0x140f8aed4: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x140f8aede: test eax, eax
    *(bytes<0>*)<sym> = 0x3ffc0;

    // 0x140f8aee4: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x63;

    // 0x140f8aeeb: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xfffc0101;

    // 0x140f8af59: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140f8af66: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6643;

    // 0x140f8af7e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf015aaa91e16c158;

    // 0x140f8af85: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140f8afc2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x463d3e91f2fbfee1;

    // 0x140f8afc9: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140f8b006: cmp r8, rax
    *(bytes<0>*)<sym> = 0x76c17abcff0f70cd;

    // 0x140f8b00c: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140f8b03e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x7e;
    *(uint8_t*)0x7fff001fecf6 = 0x4e;
    *(uint8_t*)0x7fff001fecf5 = 0xab;
    *(uint8_t*)0x7fff001fecf4 = 0xcf;
    *(uint8_t*)0x7fff001fecf3 = 0xde;
    *(uint8_t*)0x7fff001fecf2 = 0x84;
    *(uint8_t*)0x7fff001fecf1 = 0x1d;
    *(uint64_t*)0x7fff001fecf0 = v6887;

    // 0x140f8b087: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6991;

    // 0x140f8b091: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t219;
    *(uint8_t*)0x7fff001fed0e = t220;
    *(uint8_t*)0x7fff001fed0d = t221;
    *(uint8_t*)0x7fff001fed0c = t222;
    *(uint8_t*)0x7fff001fed0b = t223;
    *(uint8_t*)0x7fff001fed0a = t224;
    *(uint8_t*)0x7fff001fed09 = t225;
    *(uint64_t*)0x7fff001fed08 = v7015;

    // 0x140f8b0e2: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x40;
    *(uint8_t*)0x7fff001fedae = 0x82;
    *(uint8_t*)0x7fff001fedad = 0x6e;
    *(uint8_t*)0x7fff001fedac = 0xa6;
    *(uint8_t*)0x7fff001fedab = 0x5;
    *(uint8_t*)0x7fff001fedaa = 0xc5;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v7103;

    // 0x140f8b0f6: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x8a;
    *(uint8_t*)0x7fff001fede6 = 0xab;
    *(uint8_t*)0x7fff001fede5 = 0xd;
    *(uint8_t*)0x7fff001fede4 = 0x81;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x54;
    *(uint8_t*)0x7fff001fede1 = 0xbf;
    *(uint64_t*)0x7fff001fede0 = v7123;

    // 0x140f8b117: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7178;

    // 0x140f8b122: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7200;

    // 0x140f8b156: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7282;

    // 0x140f8b19b: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xffff0040;

    // 0x140f8b1a4: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x140f8b1db: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x63;

    // 0x140f8b1eb: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8b1f6: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8b23a: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8b243: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8b251: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = t226;
    *(uint8_t*)0x7fff001fee46 = t227;
    *(uint8_t*)0x7fff001fee45 = t228;
    *(uint8_t*)0x7fff001fee44 = t229;
    *(uint8_t*)0x7fff001fee43 = t230;
    *(uint8_t*)0x7fff001fee42 = t231;
    *(uint8_t*)0x7fff001fee41 = t232;
    *(uint64_t*)0x7fff001fee40 = v7642;

    // 0x140f8b257: mov qword ptr [r15 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
    *(uint64_t*)0x7fff001fee48 = v7274;

    // 0x140f8b2af: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t240;
    *(uint8_t*)0x7fff001fee76 = t241;
    *(uint8_t*)0x7fff001fee75 = t242;
    *(uint8_t*)0x7fff001fee74 = t243;
    *(uint8_t*)0x7fff001fee73 = t244;
    *(uint8_t*)0x7fff001fee72 = t245;
    *(uint8_t*)0x7fff001fee71 = t246;
    *(uint64_t*)0x7fff001fee70 = v7780;

    // 0x140f8b2db: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xe;
    *(uint8_t*)0x7fff001fedf6 = 0x9f;
    *(uint8_t*)0x7fff001fedf5 = 0xe4;
    *(uint8_t*)0x7fff001fedf4 = 0x9d;
    *(uint8_t*)0x7fff001fedf3 = 0x89;
    *(uint8_t*)0x7fff001fedf2 = 0x16;
    *(uint8_t*)0x7fff001fedf1 = 0x65;
    *(uint64_t*)0x7fff001fedf0 = v7822;

    // 0x140f8b344: mov qword ptr [r15 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v7966;

    // 0x140f8b35d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t254;
    *(uint8_t*)0x7fff001fedee = t255;
    *(uint8_t*)0x7fff001feded = t256;
    *(uint8_t*)0x7fff001fedec = t257;
    *(uint8_t*)0x7fff001fedeb = t258;
    *(uint8_t*)0x7fff001fedea = t259;
    *(uint8_t*)0x7fff001fede9 = t260;
    *(uint64_t*)0x7fff001fede8 = v7989;

    // 0x140f8b36f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t261;
    *(uint8_t*)0x7fff001fed9e = t262;
    *(uint8_t*)0x7fff001fed9d = t263;
    *(uint8_t*)0x7fff001fed9c = t264;
    *(uint8_t*)0x7fff001fed9b = t265;
    *(uint8_t*)0x7fff001fed9a = t266;
    *(uint8_t*)0x7fff001fed99 = t267;
    *(uint64_t*)0x7fff001fed98 = v8006;

    // 0x140f8b3d5: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t268;
    *(uint8_t*)0x7fff001fef36 = t269;
    *(uint8_t*)0x7fff001fef35 = t270;
    *(uint8_t*)0x7fff001fef34 = t271;
    *(uint8_t*)0x7fff001fef33 = t272;
    *(uint8_t*)0x7fff001fef32 = t273;
    *(uint8_t*)0x7fff001fef31 = t274;
    *(uint64_t*)0x7fff001fef30 = v8153;

    // 0x140f8b415: mov qword ptr [r15 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8242;

    // 0x140f8b45a: mov qword ptr [r15 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8324;

    // 0x140f8b486: mov qword ptr [r15 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t275;
    *(uint8_t*)0x7fff001fef96 = t276;
    *(uint8_t*)0x7fff001fef95 = t277;
    *(uint8_t*)0x7fff001fef94 = t278;
    *(uint8_t*)0x7fff001fef93 = t279;
    *(uint8_t*)0x7fff001fef92 = t280;
    *(uint8_t*)0x7fff001fef91 = t281;
    *(uint64_t*)0x7fff001fef90 = v8374;

    // 0x140f8b51d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xc2;
    *(uint8_t*)0x7fff001fee26 = 0x8f;
    *(uint8_t*)0x7fff001fee25 = 0xf8;
    *(uint8_t*)0x7fff001fee24 = 0xd8;
    *(uint8_t*)0x7fff001fee23 = 0x43;
    *(uint8_t*)0x7fff001fee22 = 0x95;
    *(uint8_t*)0x7fff001fee21 = 0x54;
    *(uint64_t*)0x7fff001fee20 = v8564;

    // 0x140f8b557: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x42;
    *(uint8_t*)0x7fff001fee19 = 0xe8;
    *(uint64_t*)0x7fff001fee18 = v8642;

    // 0x140f8b59d: mov dword ptr [rbp - 0x28], r11d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x140f8b5be: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8761;

    // 0x140f8b5cb: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x3f;
    *(uint8_t*)0x7fff001fed8a = 0xf0;
    *(uint8_t*)0x7fff001fed89 = 0x5c;
    *(uint64_t*)0x7fff001fed88 = v8479;

    // 0x140f8b5d8: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8801;

    // 0x140f8b5e6: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xe8;
    *(uint8_t*)0x7fff001fed72 = 0xd8;
    *(uint8_t*)0x7fff001fed71 = 0x1f;
    *(uint64_t*)0x7fff001fed70 = v8529;

    // 0x140f8b5f5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8844;

    // 0x140f8b5fc: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0xd;
    *(uint8_t*)0x7fff001fedd1 = 0x64;
    *(uint64_t*)0x7fff001fedd0 = v8560;

    // 0x140f8b607: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8880;

    // 0x140f8b620: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x55;
    *(uint8_t*)0x7fff001fed6a = 0xb2;
    *(uint8_t*)0x7fff001fed69 = 0x62;
    *(uint64_t*)0x7fff001fed68 = v8909;

    // 0x140f8b62f: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x3b;
    *(uint8_t*)0x7fff001fed92 = 0xf6;
    *(uint8_t*)0x7fff001fed91 = 0x8e;
    *(uint32_t*)0x7fff001fed90 = 0x3bf68eb0;

    // 0x140f8b64a: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x3f;
    *(uint8_t*)0x7fff001fed7a = 0xf0;
    *(uint8_t*)0x7fff001fed79 = 0x5c;
    *(uint32_t*)0x7fff001fed78 = 0x3ff05c0b;

    // 0x140f8b65e: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0xe8;
    *(uint8_t*)0x7fff001fedda = 0xd8;
    *(uint8_t*)0x7fff001fedd9 = 0x1f;
    *(uint32_t*)0x7fff001fedd8 = 0xe8d81ff8;

    // 0x140f8b675: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0xd;
    *(uint8_t*)0x7fff001fedc1 = 0x64;
    *(uint32_t*)0x7fff001fedc0 = 0x400d640c;

    // 0x140f8b690: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140f8b700: mov qword ptr [rax + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
    *(uint64_t*)0x7fff001fefb0 = v9186;

    // 0x140f8b779: mov dword ptr [rcx + 0x198], edi
    *(uint8_t*)0x7fff001fefdb = 0x3b;
    *(uint8_t*)0x7fff001fefda = 0xf6;
    *(uint8_t*)0x7fff001fefd9 = 0x8e;
    *(uint8_t*)0x7fff001fefd8 = 0xb0;
    *(uint32_t*)0x7fff001fefd8 = 0x3bf68eb0;

    // 0x140f8b7b8: mov dword ptr [rcx + 0x19c], ebx
    *(uint8_t*)0x7fff001fefdf = 0x3f;
    *(uint8_t*)0x7fff001fefde = 0xf0;
    *(uint8_t*)0x7fff001fefdd = 0x5c;
    *(uint32_t*)0x7fff001fefdc = 0x3ff05c0b;

    // 0x140f8b7ed: mov dword ptr [r12 + 0x1a0], r8d
    *(uint8_t*)0x7fff001fefe3 = 0xe8;
    *(uint8_t*)0x7fff001fefe2 = 0xd8;
    *(uint8_t*)0x7fff001fefe1 = 0x1f;
    *(uint8_t*)0x7fff001fefe0 = 0xf8;
    *(uint32_t*)0x7fff001fefe0 = 0xe8d81ff8;

    // 0x140f8b80f: mov dword ptr [r12 + 0x1a4], r10d
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0xd;
    *(uint8_t*)0x7fff001fefe5 = 0x64;
    *(uint32_t*)0x7fff001fefe4 = 0x400d640c;

    // 0x140f8b81d: mov dword ptr [r12 + 0x1a8], eax
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x42;
    *(uint8_t*)0x7fff001fefe9 = 0xe8;
    *(uint8_t*)0x7fff001fefe8 = 0x8b;
    *(uint32_t*)0x7fff001fefe8 = 0x4042e88b;

    // 0x140f8b82c: mov dword ptr [r12 + 0x1ac], r14d
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint32_t*)0x7fff001fefec = 0x1;

    // 0x140f8b841: mov dword ptr [r12 + 0x1b0], r11d
    *(uint8_t*)0x7fff001feff3 = 0x55;
    *(uint8_t*)0x7fff001feff2 = 0xb2;
    *(uint8_t*)0x7fff001feff1 = 0x62;
    *(uint8_t*)0x7fff001feff0 = 0x59;
    *(uint32_t*)0x7fff001feff0 = 0x55b26259;

    // 0x1403a1999: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1403a199e;

    // 0x1403a19a6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1403a19aa;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t289;
    *(uint8_t*)0xeb4b40642f325fd7 = t289;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t290;
    *(uint8_t*)0xeb4b40642f325fd7 = t290;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t291;
    *(uint8_t*)0xeb4b40642f325fd7 = t291;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t292;
    *(uint8_t*)0xeb4b40642f325fd7 = t292;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t293;
    *(uint8_t*)0xeb4b40642f325fd7 = t293;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t294;
    *(uint8_t*)0xeb4b40642f325fd7 = t294;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t295;
    *(uint8_t*)0xeb4b40642f325fd7 = t295;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t296;
    *(uint8_t*)0xeb4b40642f325fd7 = t296;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t297;
    *(uint8_t*)0xeb4b40642f325fd7 = t297;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t298;
    *(uint8_t*)0xeb4b40642f325fd7 = t298;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t299;
    *(uint8_t*)0xeb4b40642f325fd7 = t299;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t300;
    *(uint8_t*)0xeb4b40642f325fd7 = t300;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t301;
    *(uint8_t*)0xeb4b40642f325fd7 = t301;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t302;
    *(uint8_t*)0xeb4b40642f325fd7 = t302;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t303;
    *(uint8_t*)0xeb4b40642f325fd7 = t303;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t304;
    *(uint8_t*)0xeb4b40642f325fd7 = t304;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t305;
    *(uint8_t*)0xeb4b40642f325fd7 = t305;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t306;
    *(uint8_t*)0xeb4b40642f325fd7 = t306;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t307;
    *(uint8_t*)0xeb4b40642f325fd7 = t307;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t308;
    *(uint8_t*)0xeb4b40642f325fd7 = t308;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t309;
    *(uint8_t*)0xeb4b40642f325fd7 = t309;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t310;
    *(uint8_t*)0xeb4b40642f325fd7 = t310;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t311;
    *(uint8_t*)0xeb4b40642f325fd7 = t311;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t312;
    *(uint8_t*)0xeb4b40642f325fd7 = t312;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t313;
    *(uint8_t*)0xeb4b40642f325fd7 = t313;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t314;
    *(uint8_t*)0xeb4b40642f325fd7 = t314;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t315;
    *(uint8_t*)0xeb4b40642f325fd7 = t315;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t316;
    *(uint8_t*)0xeb4b40642f325fd7 = t316;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t317;
    *(uint8_t*)0xeb4b40642f325fd7 = t317;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t318;
    *(uint8_t*)0xeb4b40642f325fd7 = t318;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t319;
    *(uint8_t*)0xeb4b40642f325fd7 = t319;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t320;
    *(uint8_t*)0xeb4b40642f325fd7 = t320;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t321;
    *(uint8_t*)0xeb4b40642f325fd7 = t321;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t322;
    *(uint8_t*)0xeb4b40642f325fd7 = t322;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t323;
    *(uint8_t*)0xeb4b40642f325fd7 = t323;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t324;
    *(uint8_t*)0xeb4b40642f325fd7 = t324;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t325;
    *(uint8_t*)0xeb4b40642f325fd7 = t325;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t326;
    *(uint8_t*)0xeb4b40642f325fd7 = t326;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t327;
    *(uint8_t*)0xeb4b40642f325fd7 = t327;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t328;
    *(uint8_t*)0xeb4b40642f325fd7 = t328;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t329;
    *(uint8_t*)0xeb4b40642f325fd7 = t329;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t330;
    *(uint8_t*)0xeb4b40642f325fd7 = t330;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t331;
    *(uint8_t*)0xeb4b40642f325fd7 = t331;
```
